/**
 * Round 8: one search field for everything that can be edited (owner: "i also need a search feature to be able to
 * edit something directly").
 *
 *   const index = buildSearchIndex(build);             // once per build change (about a millisecond)
 *   const hits = searchBuild(index, 'deck 2 pads');    // per keystroke, pure, well under 5 ms on a full build
 *   // real gear names are optional and lazy:
 *   const withGear = await attachGear(index);          // loads the library list once, then searchBuild includes kind 'gear'
 *
 * Every hit carries what the UI needs to jump: `chapter` ('body' | 'finish' | 'engraving' | 'parts' | 'connect' |
 * 'review'), `moduleId` (a part, or an engraving id on chapter 'engraving') and `param` (the ParamDef key, or a body
 * setting written with its owner: 'chassis.tilt', 'look.accent', 'system.power'). An action carries `run`, plain
 * data: pass it to `runSearchAction` (it calls the store, or hands back a request only the UI can fulfil).
 *
 * Ranking: a whole word beats the start of a word beats a match inside a word; one typo is forgiven in words of five
 * letters or more; words in the title count more than keywords; parts on the board beat settings, settings beat
 * actions, actions beat catalog parts, real gear comes last. Every word of the query must match something.
 */
import { BASE_WORD, SURFACE_LABEL, surfaceId, surfaceInfo, surfaceOf } from './defaults';
import { allModuleDefs, getModuleDef } from './registry';
import { useBuilder } from './store';
import type { Build, ModuleDef, PlacedModule } from './types';

export type SearchKind = 'part' | 'setting' | 'action' | 'catalog' | 'gear';
export type SearchChapter = 'body' | 'finish' | 'engraving' | 'parts' | 'connect' | 'review';

/** what an action does, as data. `runSearchAction` runs the store ones; the rest come back as a request for the UI */
export type SearchRun =
  | { action: 'autoArrange' } | { action: 'fitBody' } | { action: 'undo' } | { action: 'redo' }
  | { action: 'darkMode' } | { action: 'play' } | { action: 'savePicture' } | { action: 'startOver' }
  | { action: 'addEngraving' }
  | { action: 'addPart'; type: string }
  | { action: 'loadGear'; gearId: string };

export interface SearchResult {
  kind: SearchKind;
  /** unique within one index */
  id: string;
  title: string;
  subtitle: string;
  chapter?: SearchChapter;
  moduleId?: string;
  param?: string;
  run?: SearchRun;
  /** match quality, higher is better (for tests and tie-breaks; do not show) */
  score: number;
}

interface Entry extends Omit<SearchResult, 'score'> { order: number; titleNorm: string }

/** a unit of the real-gear library, as much as search needs */
export interface GearEntry { id: string; brand: string; model: string; category?: string; hidden?: boolean }

export interface SearchIndex {
  entries: Entry[];
  /** word -> the entries that carry it, with how much the word counts there (title 1, subtitle 0.7, keyword 0.6) */
  vocab: Map<string, Array<[number, number]>>;
  /** real gear, when attached (see attachGear) */
  gear?: { list: GearEntry[]; search(list: GearEntry[], query: string): GearEntry[] };
}

/** lower case, accents off, anything that is not a letter or a digit becomes a space */
export function normalizeQuery(s: string): string {
  return String(s ?? '').normalize('NFKD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
}
const wordsOf = (s: string): string[] => { const n = normalizeQuery(s); return n ? n.split(' ') : []; };

/** other words people type for a part: matched against the part's type and name */
const PART_SYNONYMS: Array<[RegExp, string]> = [
  [/jog|platter/, 'platter jog wheel jogwheel turntable scratch vinyl disc'],
  [/tempo|pitch/, 'pitch tempo speed bpm slider fader'],
  [/pad/, 'pads drum hot cue hotcue sampler performance trigger'],
  [/crossfader|xfader/, 'crossfader cross fader xfader cut'],
  [/channel|strip/, 'channel strip eq mixer volume fader line'],
  [/fader/, 'fader slider volume level'],
  [/transport|play/, 'play pause cue start stop transport sync'],
  [/loop/, 'loop loops roll'],
  [/fx|effect/, 'fx effects effect echo reverb filter'],
  [/browse|load/, 'browse library load scroll track select'],
  [/display|screen/, 'screen display lcd waveform monitor'],
  [/meter/, 'meter level vu leds'],
  [/knob|encoder/, 'knob knobs dial rotary encoder'],
  [/mic/, 'mic microphone talk'],
  [/phones|headphone/, 'headphones phones cue monitor'],
  [/master|booth/, 'master booth volume output level'],
  [/tonearm/, 'tonearm arm needle stylus cartridge'],
  [/xy/, 'xy touch pad effects'],
  [/button|grid/, 'button buttons key keys'],
  [/stem/, 'stems vocals drums'],
];

function synonymsFor(def: ModuleDef): string {
  const hay = `${def.type} ${def.name.toLowerCase()}`;
  return PART_SYNONYMS.filter(([re]) => re.test(hay)).map(([, w]) => w).join(' ');
}

interface SettingSeed { id: string; title: string; chapter: SearchChapter; param: string; subtitle: string; words: string }
const S = (chapter: SearchChapter, subtitle: string, param: string, title: string, words = ''): SettingSeed => ({ id: `set:${param}`, title, chapter, param, subtitle, words });

/** every body, finish, lighting, engraving and connection setting, with the words people use for it */
export const SETTINGS: SettingSeed[] = [
  S('body', 'Body', 'chassis.width', 'Width', 'size wide wider narrow body chassis'),
  S('body', 'Body', 'chassis.depth', 'Depth', 'size deep deeper shallow body chassis'),
  S('body', 'Body', 'chassis.height', 'Height', 'size tall thick thickness thin body chassis'),
  S('body', 'Body', 'chassis.slim', 'How slim', 'slim slimness thin thick chunky thickness profile height'),
  S('body', 'Body', 'chassis.tilt', 'Tilt', 'slope slant slanted angle angled incline lean raise'),
  S('body', 'Body', 'chassis.rearLegs', 'Rear legs', 'legs leg stand wedge prop tilt support back'),
  S('body', 'Body', 'chassis.feet', 'Feet', 'feet foot legs rubber stand style'),
  S('body', 'Body', 'chassis.feetHeight', 'Feet height', 'feet foot legs taller lift height'),
  S('body', 'Body', 'chassis.rearRise', 'Raised rear', 'raised rear back hump step screen riser'),
  S('body', 'Body', 'chassis.endCaps', 'End caps', 'rails handles ends sides caps grab carry'),
  S('body', 'Body', 'chassis.sideCheeks', 'Side cheeks', 'cheeks wood sides panels ends aluminum'),
  S('body', 'Body', 'chassis.corner', 'Corner radius', 'corners round rounded sharp radius'),
  S('body', 'Body', 'chassis.bevel', 'Edge bevel', 'bevel chamfer edge edges'),
  S('body', 'Body', 'chassis.sections', 'Panels', 'panels sections seams recess recessed raised plates three'),
  S('finish', 'Finish', 'chassis.color', 'Body colour', 'color colour paint body shell chassis'),
  S('finish', 'Finish', 'chassis.faceColor', 'Faceplate colour', 'color colour top plate faceplate panel'),
  S('finish', 'Finish', 'chassis.material', 'Body material', 'material plastic metal aluminum steel abs'),
  S('finish', 'Finish', 'chassis.finish', 'Body finish', 'finish matte gloss satin brushed anodized shiny'),
  S('finish', 'Finish', 'chassis.faceMaterial', 'Faceplate material', 'material plastic metal aluminum steel top plate'),
  S('finish', 'Finish', 'chassis.faceFinish', 'Faceplate finish', 'finish matte gloss satin brushed anodized top plate'),
  S('finish', 'Finish', 'chassis.trayColor', 'Bottom tray colour', 'tray bottom two tone colour color underside'),
  S('finish', 'Finish', 'chassis.cheekColor', 'Cheek colour', 'cheeks sides colour color wood'),
  S('finish', 'Finish', 'skin.pattern', 'Skin pattern', 'skin pattern wrap carbon camo stripe wood gradient speckle grid decal'),
  S('finish', 'Finish', 'skin.colorA', 'Skin colour 1', 'skin pattern colour color'),
  S('finish', 'Finish', 'skin.colorB', 'Skin colour 2', 'skin pattern colour color'),
  S('finish', 'Finish', 'skin.scale', 'Pattern scale', 'skin pattern size scale'),
  S('finish', 'Finish', 'look.capColor', 'Knob and fader cap colour', 'knobs caps faders colour color'),
  S('finish', 'Finish', 'look.buttonColor', 'Button colour', 'buttons keys colour color'),
  S('finish', 'Finish', 'look.padColor', 'Pad colour', 'pads colour color'),
  S('finish', 'Finish', 'look.legendColor', 'Label colour', 'legend legends labels text print colour color'),
  S('finish', 'Finish', 'look.legends', 'Printed labels', 'legend legends labels text print names show hide'),
  S('finish', 'Lighting', 'look.accent', 'Light colour', 'led leds lighting light lights glow accent rgb colour color'),
  S('finish', 'Lighting', 'look.glow', 'Glow', 'led leds lighting light lights glow brightness bright dim'),
  S('engraving', 'Engraving', 'engraving.surface', 'Engraving surface', 'engrave engraving surface side wall top front back where place'),
  S('engraving', 'Engraving', 'engraving.text', 'Engraving text', 'engrave engraving name text logo words'),
  S('engraving', 'Engraving', 'engraving.font', 'Engraving font', 'engrave engraving font letters typeface'),
  S('engraving', 'Engraving', 'engraving.style', 'Engraving style', 'engrave engraving engraved printed inlay ink'),
  S('engraving', 'Engraving', 'engraving.size', 'Engraving size', 'engrave engraving size bigger smaller'),
  S('connect', 'Connect', 'system.mode', 'Works with a laptop or on its own', 'standalone laptop computer controller hybrid mode usb'),
  S('connect', 'Connect', 'system.audio', 'Sound card', 'audio sound card interface outputs'),
  S('connect', 'Connect', 'system.power', 'Power', 'power battery adapter mains usb plug rechargeable'),
  S('connect', 'Connect', 'system.masterOut', 'Master outputs', 'master out output speakers xlr rca trs sockets'),
  S('connect', 'Connect', 'system.boothOut', 'Booth output', 'booth monitor out output speakers'),
  S('connect', 'Connect', 'system.headphones', 'Headphone sockets', 'headphones phones jack socket'),
  S('connect', 'Connect', 'system.micInputs', 'Microphone inputs', 'mic microphone input sockets'),
  S('connect', 'Connect', 'system.lineInputs', 'Line inputs', 'line input aux players sockets'),
  S('connect', 'Connect', 'system.phonoInputs', 'Turntable inputs', 'phono turntable record input sockets'),
  S('connect', 'Connect', 'system.mediaSlots', 'USB stick and SD slots', 'usb stick sd card media slots'),
  S('connect', 'Connect', 'system.usbPorts', 'USB ports', 'usb ports computer laptop'),
  S('connect', 'Connect', 'system.link', 'Network link', 'link network ethernet sync players'),
  S('connect', 'Connect', 'system.midiPorts', 'MIDI sockets', 'midi din sockets'),
  S('connect', 'Connect', 'system.software', 'Software', 'software app program dj'),
];

interface ActionSeed { id: string; title: string; subtitle: string; run: SearchRun; words: string; chapter?: SearchChapter }
export const ACTIONS: ActionSeed[] = [
  { id: 'act:autoArrange', title: 'Auto arrange', subtitle: 'Tidy every part into a clean layout', run: { action: 'autoArrange' }, words: 'arrange tidy layout organise organize sort clean align' },
  { id: 'act:fitBody', title: 'Fit body to parts', subtitle: 'Trim the body to what the parts need', run: { action: 'fitBody' }, words: 'fit shrink trim body size resize chassis' },
  { id: 'act:darkMode', title: 'Dark mode', subtitle: 'Dim the room and let the lights glow', run: { action: 'darkMode' }, words: 'dark night club light mode theme glow leds' },
  { id: 'act:play', title: 'Play', subtitle: 'Try the controls', run: { action: 'play' }, words: 'play try test demo perform music' },
  { id: 'act:savePicture', title: 'Save picture', subtitle: 'Download a picture of the build', run: { action: 'savePicture' }, words: 'save picture image photo screenshot download export png' },
  { id: 'act:startOver', title: 'Start over', subtitle: 'Pick a new starting point', run: { action: 'startOver' }, words: 'start over new reset restart clear begin again', chapter: 'review' },
  { id: 'act:undo', title: 'Undo', subtitle: 'Take back the last change', run: { action: 'undo' }, words: 'undo back revert' },
  { id: 'act:redo', title: 'Redo', subtitle: 'Bring back what was undone', run: { action: 'redo' }, words: 'redo again forward' },
  { id: 'act:addEngraving', title: 'Add an engraving', subtitle: 'Your name or a line of text on any surface', run: { action: 'addEngraving' }, words: 'engrave engraving name text logo add new', chapter: 'engraving' },
];

const KIND_BONUS: Record<SearchKind, number> = { part: 24, setting: 14, action: 10, catalog: 0, gear: -10 };

const where = (def: ModuleDef, m: PlacedModule): string => (def.scope === 'deck' ? `Deck ${m.deck ?? 1}` : def.scope === 'channel' ? `Channel ${m.channel ?? 1}` : '');

/** The searchable index of one build: its parts, every setting of every part, body / finish / engraving / connect settings, actions and the catalog. */
export function buildSearchIndex(build: Build): SearchIndex {
  const entries: Entry[] = [];
  const vocab: SearchIndex['vocab'] = new Map();
  const add = (e: Omit<Entry, 'order' | 'titleNorm'>, subtitleWords: string, keywords: string): void => {
    const i = entries.length;
    entries.push({ ...e, order: i, titleNorm: normalizeQuery(e.title) });
    const seen = new Map<string, number>();
    const put = (text: string, weight: number): void => { for (const w of wordsOf(text)) if ((seen.get(w) ?? 0) < weight) seen.set(w, weight); };
    put(keywords, 0.6); put(subtitleWords, 0.7); put(e.title, 1);
    for (const [w, weight] of seen) { const list = vocab.get(w); if (list) list.push([i, weight]); else vocab.set(w, [[i, weight]]); }
  };

  // 1. the parts on the board, then every setting of each
  const settings: Array<() => void> = [];
  for (const m of build.modules ?? []) {
    const def = getModuleDef(m.type);
    if (!def) continue;
    const at = where(def, m);
    const name = at ? `${def.name}, ${at.toLowerCase()}` : def.name;
    const wall = m.face === 'front' ? 'front wall' : m.face === 'rear' ? 'back wall rear' : '';
    add({ kind: 'part', id: `part:${m.id}`, title: name, subtitle: 'On your board', chapter: 'parts', moduleId: m.id },
      `${at} ${def.category}`, `${def.type} ${synonymsFor(def)} ${wall} part`);
    settings.push(() => {
      for (const p of def.params) {
        // a setting that is hidden by another setting's value cannot be jumped to
        if (p.visibleIf) { const cur = m.params[p.visibleIf.key] ?? def.params.find((x) => x.key === p.visibleIf!.key)?.default; if (cur !== undefined && !p.visibleIf.in.includes(cur)) continue; }
        add({ kind: 'setting', id: `param:${m.id}:${p.key}`, title: p.label, subtitle: name, chapter: 'parts', moduleId: m.id, param: p.key },
          `${def.name} ${at}`, `${p.key} ${p.group} ${(p.options ?? []).map((o) => o.label).join(' ')} ${def.type}`);
      }
    });
  }
  for (const fn of settings) fn();

  // 2. body, finish, lighting, engraving and connection settings
  for (const s of SETTINGS) add({ kind: 'setting', id: s.id, title: s.title, subtitle: s.subtitle, chapter: s.chapter, param: s.param }, s.subtitle, s.words);
  for (const e of build.engravings ?? []) {
    const info = surfaceInfo(build, surfaceOf(e));
    const on = info?.label ?? SURFACE_LABEL.top;
    add({ kind: 'setting', id: `engraving:${e.id}`, title: e.text.trim() ? `Engraving "${e.text.trim().slice(0, 24)}"` : 'Engraving (empty)', subtitle: on, chapter: 'engraving', moduleId: e.id, param: 'engraving.text' },
      on, `engrave engraving text name ${surfaceId(surfaceOf(e))}`);
  }

  // 3. actions
  for (const a of ACTIONS) add({ kind: 'action', id: a.id, title: a.title, subtitle: a.subtitle, run: a.run, ...(a.chapter ? { chapter: a.chapter } : {}) }, '', a.words);

  // 4. the catalog: "Add <part>" for every part there is
  const base = BASE_WORD[build.base] ?? 'build';
  for (const def of allModuleDefs()) {
    add({ kind: 'catalog', id: `add:${def.type}`, title: `Add ${def.name.charAt(0).toLowerCase() === def.name.charAt(0) ? def.name : lowerFirst(def.name)}`, subtitle: `Add this part to your ${base}`, chapter: 'parts', run: { action: 'addPart', type: def.type } },
      def.category, `${def.type} ${synonymsFor(def)} add new part catalog`);
  }
  return { entries, vocab };
}

/** "Jog wheel" -> "jog wheel", but "XY touch pad" and "FX unit" keep their capitals */
function lowerFirst(name: string): string {
  const first = name.split(' ')[0];
  return first.length > 1 && first === first.toUpperCase() ? name : name.charAt(0).toLowerCase() + name.slice(1);
}

/** true when two words differ by at most one typo: one letter changed, added, dropped, or two neighbours swapped */
export function oneTypo(a: string, b: string): boolean {
  if (a === b) return true;
  const la = a.length; const lb = b.length;
  if (Math.abs(la - lb) > 1) return false;
  let i = 0;
  while (i < la && i < lb && a.charCodeAt(i) === b.charCodeAt(i)) i++;
  if (la === lb) {
    // one letter changed, or two neighbours swapped
    if (a.slice(i + 1) === b.slice(i + 1)) return true;
    return i + 1 < la && a.charCodeAt(i) === b.charCodeAt(i + 1) && a.charCodeAt(i + 1) === b.charCodeAt(i) && a.slice(i + 2) === b.slice(i + 2);
  }
  return la < lb ? a.slice(i) === b.slice(i + 1) : a.slice(i + 1) === b.slice(i);
}

/** how well a typed word matches a word of the index: 100 whole word, 60 start of the word, 30 inside it, 16 one typo, 0 none */
function grade(token: string, word: string): number {
  if (word === token) return 100;
  if (word.startsWith(token)) return 60;
  // a single letter or digit only ever matches whole words or word starts ("2" is deck 2, not 12)
  if (token.length >= 3 && word.includes(token)) return 30;
  if (token.length >= 5 && /[a-z]/.test(token)) {
    if (oneTypo(token, word)) return 16;
    // a typo in the start of a longer word ("platers" for "platter")
    if (word.length > token.length + 1 && oneTypo(token, word.slice(0, token.length))) return 12;
  }
  return 0;
}

const flats = new WeakMap<SearchIndex['vocab'], { words: string[]; lists: Array<Array<[number, number]>> }>();
/** the vocabulary as two arrays (made once per index), for a tight loop */
function flatVocab(index: SearchIndex): { words: string[]; lists: Array<Array<[number, number]>> } {
  let f = flats.get(index.vocab);
  if (!f) { f = { words: [...index.vocab.keys()], lists: [...index.vocab.values()] }; flats.set(index.vocab, f); }
  return f;
}

/**
 * Ranked results for a query (best first, at most `limit`, default 12). An empty query returns nothing.
 * Every word typed must match something in a result. Pure and fast: the index does the heavy lifting.
 */
export function searchBuild(index: SearchIndex, query: string, limit = 12): SearchResult[] {
  const q = normalizeQuery(query);
  if (!q) return [];
  const tokens = [...new Set(q.split(' '))];
  const n = index.entries.length;
  const total = new Float32Array(n);
  const hits = new Uint8Array(n);
  const best = new Float32Array(n);
  const { words, lists } = flatVocab(index);
  for (let t = 0; t < tokens.length; t++) {
    best.fill(0);
    const token = tokens[t];
    for (let w = 0; w < words.length; w++) {
      const g = grade(token, words[w]);
      if (g === 0) continue;
      const list = lists[w];
      for (let k = 0; k < list.length; k++) { const s = g * list[k][1]; if (s > best[list[k][0]]) best[list[k][0]] = s; }
    }
    for (let i = 0; i < n; i++) if (best[i] > 0) { total[i] += best[i]; hits[i] += 1; }
  }
  // score every entry that matched all the words, then build result objects for the best few only
  const matched: number[] = [];
  for (let i = 0; i < n; i++) {
    if (hits[i] !== tokens.length) continue;
    const e = index.entries[i];
    let score = total[i] / tokens.length + KIND_BONUS[e.kind];
    if (e.titleNorm === q) score += 200;
    else if (e.titleNorm.startsWith(q)) score += 80;
    else if (e.titleNorm.includes(q)) score += 30;
    total[i] = Math.round(score * 10) / 10;
    matched.push(i);
  }
  const entries = index.entries;
  matched.sort((a, b) => total[b] - total[a] || entries[a].title.length - entries[b].title.length || a - b);
  const out: SearchResult[] = matched.slice(0, limit).map((i) => {
    const { order: _o, titleNorm: _t, ...rest } = entries[i];
    return { ...rest, score: Math.round(total[i] * 10) / 10 };
  });
  // real gear names, when the list is attached: after everything of this build, at most five (three when the list is full)
  let units: GearEntry[] = [];
  if (index.gear) { try { units = index.gear.search(index.gear.list, query).filter((u) => !u.hidden).slice(0, 5); } catch { units = []; } }
  const top = out.slice(0, Math.max(0, limit - Math.min(units.length, 3)));
  for (const u of units.slice(0, limit - top.length)) {
    top.push({ kind: 'gear', id: `gear:${u.id}`, title: `${u.brand} ${u.model}`, subtitle: 'Start from a build in the style of this unit', chapter: 'review', run: { action: 'loadGear', gearId: u.id }, score: KIND_BONUS.gear });
  }
  return top;
}

/** The same index with the real-gear list attached (pure). `search` is `searchLibrary` from core/library. */
export function withGear(index: SearchIndex, list: GearEntry[], search: (list: GearEntry[], query: string) => GearEntry[]): SearchIndex {
  return { ...index, gear: { list, search } };
}

let gearCache: SearchIndex['gear'] | null = null;
/** Load the real-gear list once (lazily, the library is a separate chunk) and attach it. On any failure the index comes back as it was. */
export async function attachGear(index: SearchIndex): Promise<SearchIndex> {
  if (!gearCache) {
    try {
      const lib = await import('./library');
      const list = await lib.loadLibrary();
      gearCache = { list, search: (l, q) => (normalizeQuery(q) ? lib.searchLibrary(l as Parameters<typeof lib.searchLibrary>[0], q) : []) };
    } catch { return index; }
  }
  return { ...index, gear: gearCache };
}

/** what the UI must do itself after an action (it owns dark mode, the play mode, pictures, dialogs and the catalog sheet) */
export type SearchRequest = { request: 'darkMode' | 'play' | 'savePicture' | 'startOver' } | { request: 'loadGear'; gearId: string };

/**
 * Run a search action. Store actions run here (and return `{ done: true, moduleId? }`); everything the UI owns comes
 * back as `{ done: false, request }` for the palette to fulfil.
 */
export function runSearchAction(run: SearchRun): { done: true; moduleId?: string; engravingId?: string; message?: string } | ({ done: false } & SearchRequest) {
  const s = useBuilder.getState();
  switch (run.action) {
    case 'autoArrange': return { done: true, message: s.autoArrange().message };
    case 'fitBody': return { done: true, message: s.fitChassis().message };
    case 'undo': s.undo(); return { done: true };
    case 'redo': s.redo(); return { done: true };
    case 'addEngraving': return { done: true, engravingId: s.addEngraving() };
    case 'addPart': { const id = s.addModule(run.type); return id ? { done: true, moduleId: id } : { done: true, message: useBuilder.getState().lastLayout?.message ?? '' }; }
    case 'loadGear': return { done: false, request: 'loadGear', gearId: run.gearId };
    default: return { done: false, request: run.action };
  }
}
