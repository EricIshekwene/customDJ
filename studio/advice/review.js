// Physical capabilities come from measured source types and connector IDs.
// Playback capabilities come exclusively from assigned V3 roles.
import {
  recipe,
  compile,
  validate,
  mapping,
  validRoles,
  addPart,
  editPart,
  roles,
  prefix,
  sides,
  tag,
} from '../lab/project.js'
import { checkLayout, nearestFree } from '../catalog/fit.js'
import { verticalPanels } from '../catalog/panels.js'
import { openings } from '../lab/plate.js'

export const intents = {
  controller: 'Controller',
  player: 'Player',
  mixer: 'Mixer',
  turntable: 'Turntable',
  standalone: 'All-in-one',
  addon: 'Add-on',
}
const hasRecord = (a) => a.some((p) => p.type === 'turntable_platter' || p.type === 'tonearm')
const playerRole = (r) => /^deck_(?:left|right|c|d)\.(?:start_stop|jog|pitch_fader)$/.test(r)
const channelRole = (r) => /^mixer\.(?:fader_ch[1-4]|ch[1-4]_(?:low|mid|high|level|fx))$/.test(r)
const deckName = (s) => 'Deck ' + tag(s)
const realDisplay = (p) => p.type === 'display' && p.w >= 50 && p.d >= 35
const storage = (p) => p.type === 'socket' && /^(usb_a|sd|micro_sd)(?:\b|_)/.test(p.style)
const output = (p) =>
  p.type === 'socket' && /(?:\.|_)(?:master|main|audio_out|line_out|digital_out)/.test(p.src.id)
const phones = (p) => p.type === 'socket' && /(?:headphones?|phones|hp_out)/.test(p.src.id)
const unique = (list) => Array.from(new Set(list))
const pickKeys = (a) => a.map((p) => p.id)
const normalParts = (d) => d.parts.filter((p) => p.face === 'top')
const automatic = (db, d, parts) => {
  if (!d.custom) return d.kind
  if (
    (hasRecord(parts) ||
      parts.some(
        (p) => p.role.endsWith('.jog') && db.devices.get(p.src.device)?.kind === 'turntable',
      )) &&
    !parts.some((p) => channelRole(p.role))
  )
    return 'turntable'
  const transport = parts.filter((p) => playerRole(p.role))
  const mix = parts.some((p) => channelRole(p.role) || p.role === 'mixer.crossfader')
  if (transport.length) {
    const count = new Set(transport.map((p) => p.role.split('.')[0])).size
    return count > 1 || mix ? 'controller' : 'player'
  }
  return mix ? 'mixer' : 'addon'
}

function unresolved(d) {
  const top = openings(d)
  return new Set([top, ...top.auxiliary, ...verticalPanels(d)].flatMap((p) => p.skipped))
}
// Reject any action that introduces a collision, makes a new aperture
// unresolved, or changes the source data outside a validated recipe.
function guard(db, c, d) {
  let baseline
  return (label, mutate) => {
    const next = structuredClone(c)
    try {
      const id = mutate(next)
      if (!id || JSON.stringify(next) === JSON.stringify(c)) return null
      const clean = validate(db, next),
        after = compile(db, clean)
      if (!checkLayout(after).ok) return null
      baseline ??= unresolved(d)
      if ([...unresolved(after)].some((id) => !baseline.has(id))) return null
      return { label, id, next: clean }
    } catch {
      return null
    }
  }
}

export function review(
  db,
  document,
  { intent = 'auto', onboard = false, available = () => true, fixes = true } = {},
) {
  const c = validate(db, document),
    d = compile(db, c)
  const top = normalParts(d),
    fit = checkLayout(d),
    checklist = [],
    issues = []
  const original = d.custom ? null : compile(db, recipe(c.base))
  const initial = original ? normalParts(original) : []
  const detected = automatic(db, d, top)
  const kind = intent === 'auto' ? detected : intent
  if (!Object.hasOwn(intents, kind)) throw Error('Choose an instrument type.')
  const reference = !d.custom && kind === detected
  const inspected = { intent: kind, detected, reference, checklist, issues }
  const seen = new Set()
  function record(ruleId, key, title, detail, severity, parts = [], getFix = null) {
    const id = key ? ruleId + ':' + key : ruleId
    if (seen.has(id)) return
    seen.add(id)
    const fix = fixes && getFix ? getFix() : null
    issues.push({ ruleId, id, title, detail, severity, ids: pickKeys(parts), fix })
  }
  function check(label, ok) {
    checklist.push({ label, ok: !!ok })
  }
  function finish() {
    const order = ['error', 'warning', 'info']
    issues.sort((a, b) => order.indexOf(a.severity) - order.indexOf(b.severity))
    const counts = { error: 0, warning: 0, info: 0 }
    for (const x of issues) counts[x.severity]++
    return { ...inspected, counts }
  }
  const safe = guard(db, c, d)
  const has = (r) => top.some((p) => p.role === r)
  const had = (r) => initial.some((p) => p.role === r)
  const originalRoles = new Map([
    ...initial.map((p) => [p.id, p.role]),
    ...c.extra.map((p) => [p.uid, p.role]),
  ])
  function restore(filter, label) {
    for (const p of original?.parts ?? []) {
      if (!c.edits[p.id]?.removed || !filter(p)) continue
      const fix = safe(label, (next) => {
        editPart(next, p.id, { removed: undefined, role: undefined })
        return p.id
      })
      if (fix) return fix
    }
    return null
  }
  function existing(role) {
    const label = roles[role]
    for (const p of top) {
      if (
        p.role ||
        (originalRoles.get(p.id) || mapping(p.src, db.devices.get(p.src.device))) !== role ||
        !validRoles(p).some(([r]) => r === role)
      )
        continue
      const fix = safe('Reconnect ' + label, (next) => {
        editPart(next, p.id, { role })
        return p.id
      })
      if (fix) return fix
    }
    return restore((p) => p.role === role, 'Restore ' + label)
  }
  const donorIds = unique([
    ...top.map((p) => p.src.device),
    'rane-performer',
    'rane-four',
    'ddj-flx4',
    'ddj-400',
    'cdj-3000',
    'djm-s11',
    'ddj-flx2',
  ])
  const donors = donorIds
    .filter((id) => available(id) && db.devices.has(id))
    .map((id) => db.devices.get(id))
  const home = (side, u, v) => [d.width * (side === 'R' || side === 'D' ? 1 - u : u), d.depth * v]
  function add(role, types, point, side, overrideLabel) {
    if (!fit.ok || c.extra.length >= 400 || has(role)) return null
    const prior = existing(role)
    if (prior) return prior
    const candidates = []
    for (const donor of donors) {
      const part = donor.parts.find(
        (p) =>
          p.face === 'top' &&
          types.includes(p.type) &&
          (!role.endsWith('.screen') || realDisplay(p)) &&
          mapping(p, donor, side) === role &&
          validRoles(p).some(([r]) => r === role),
      )
      if (part) candidates.push(part)
    }
    for (const q of candidates) {
      const pos = nearestFree(d, { ...q, id: 'next' }, ...point)
      if (!pos) continue
      const fix = safe(overrideLabel || 'Add ' + roles[role], (next) =>
        addPart(next, q, pos.x, pos.y, role),
      )
      if (fix) {
        fix.donor = q.device
        fix.position = pos
        return fix
      }
    }
    return null
  }
  function addWall(device, id, u, z, label) {
    const donor = db.devices.get(device)?.byId.get(id)
    if (!d.custom || !donor || !available(device) || !fit.ok) return null
    const at = nearestFree(d, { ...donor, id: 'next' }, u, z)
    if (!at) return null
    const fix = safe(label, (next) => addPart(next, donor, at.x, at.y, '', '', '', at.z))
    if (fix) {
      fix.donor = device
      fix.position = at
      return fix
    }
    return null
  }
  const play = (side) => add(prefix(side) + 'start_stop', ['button'], home(side, 0.13, 0.85), side)
  const fader = (i) =>
    add('mixer.fader_ch' + i, ['channel_fader'], [d.width * (i % 2 ? 0.44 : 0.56), d.depth * 0.65])
  const cross = () => add('mixer.crossfader', ['crossfader'], [d.width / 2, d.depth * 0.9])
  const master = () => add('mixer.main_level', ['knob', 'encoder'], [d.width * 0.6, d.depth * 0.1])
  const pad = (side) => add(prefix(side) + 'pad_1', ['performance_pad'], home(side, 0.23, 0.83), side)
  if (!d.parts.length) {
    check('Controls on the panel', false)
    record(
      'build.empty',
      '',
      'Start with a control',
      'Pick a preset or add your first working control. Change the instrument choice above to guide the review.',
      'warning',
      [],
      () => {
        if (kind === 'turntable') return null
        return kind === 'mixer' ? fader(1) : kind === 'addon' ? pad('L') : play('L')
      },
    )
    return finish()
  }
  check('Panel spacing', fit.ok)
  if (!fit.ok) {
    const first = fit.issues.find((x) => x.severity === 'error')
    const affected = first.ids.map((id) => d.parts.find((p) => p.id === id)).filter(Boolean)
    record(
      'fit.layout',
      first.code,
      'Resolve panel spacing first',
      first.message,
      'error',
      affected,
      () => {
        for (const p of affected.sort(
          (a, b) => Number(!!b.moved || b.extra) - Number(!!a.moved || a.extra),
        )) {
          if (!d.custom && p.face !== 'top') continue
          const pos = nearestFree(d, p)
          if (!pos) continue
          const fix = safe('Move to a free spot', (next) => {
            editPart(next, p.id, pos)
            return p.id
          })
          if (fix) return { ...fix, position: pos }
        }
        return null
      },
    )
    return finish()
  }
  // Two identical player sections can both default to the first deck. Preserve
  // their geometry while reassigning an entire coherent transport group at once.
  const playGroups = new Map()
  for (const p of top)
    if (p.group && playerRole(p.role)) {
      if (!playGroups.has(p.group)) playGroups.set(p.group, new Set())
      playGroups.get(p.group).add(p.role.split('.')[0] + '.')
    }
  const grouped = Array.from(playGroups).filter(
    ([key, set]) =>
      set.size === 1 &&
      top.some((p) => p.group === key && p.role.endsWith('.start_stop')) &&
      top.some((p) => p.group === key && p.role.endsWith('.jog')),
  )
  const occupied = new Set(top.map((p) => p.role.split('.')[0] + '.'))
  for (const s of sides) {
    const matches = grouped.filter(([, set]) => set.has(prefix(s)))
    if (matches.length < 2) continue
    const key = matches[1][0],
      group = top.filter((p) => p.group === key && p.role.startsWith(prefix(s)))
    const target = sides.find((k) => !occupied.has(prefix(k)))
    record(
      'deck.duplicate',
      s,
      'Two sections control ' + deckName(s),
      'Both sets of player controls act on the same track. Keep this for mirrored controls or route one section to a different deck.',
      'warning',
      group,
      () =>
        target
          ? safe('Route section to ' + deckName(target), (next) => {
              for (const p of group)
                editPart(next, p.id, { role: p.role.replace(prefix(s), prefix(target)) })
              return group[0].id
            })
          : null,
    )
  }
  const routed = (s) => top.filter((p) => p.role.startsWith(prefix(s)))
  const digital = ['controller', 'player', 'standalone'].includes(kind)
  const duties = sides.filter(
    (s) =>
      routed(s).some((p) => playerRole(p.role)) ||
      initial.some((p) => p.role.startsWith(prefix(s)) && playerRole(p.role)),
  )
  if (digital && duties.length === 0) {
    check('Deck transport', false)
    record(
      'controller.needs-deck',
      '',
      'Give the panel a transport',
      'Add a play button to control a track from this panel, or choose an add-on for pads and shortcuts only.',
      'warning',
      top.slice(0, 1),
      () => play('L'),
    )
  }
  for (const s of digital ? duties : []) {
    const r = prefix(s),
      name = deckName(s),
      parts = routed(s)
    const playRole = r + 'start_stop',
      jog = r + 'jog',
      tempo = r + 'pitch_fader',
      cue = r + 'cue'
    const recordDeck = parts.some((p) => p.type === 'turntable_platter')
    const nudge = has(jog) || (has(r + 'pitch_bend_minus') && has(r + 'pitch_bend_plus'))
    const playable = has(playRole)
    check(name + ' transport', playable && (recordDeck || has(cue) || (reference && !had(cue))))
    if (!playable)
      record(
        'deck.play',
        s,
        name + ' needs a play button',
        'Assign Play to a button or add a transport control. You can still use the on-screen transport.',
        'warning',
        parts,
        () => play(s),
      )
    if (recordDeck) continue
    if (playable && !has(cue) && (!reference || had(cue)))
      record(
        'deck.cue',
        s,
        'Add a return cue on ' + name,
        'A cue button returns to your saved start position without using the mouse.',
        'warning',
        parts,
        () => add(cue, ['button'], home(s, 0.12, 0.73), s),
      )
    if (!nudge && (!reference || had(jog)))
      record(
        'deck.nudge',
        s,
        'Give ' + name + ' a timing control',
        'Use a jog wheel or a pair of pitch bend buttons to adjust timing by hand.',
        'info',
        parts,
        () => add(jog, ['jog_wheel', 'jog'], home(s, 0.21, 0.39), s),
      )
    else if (!has(tempo) && (!reference || had(tempo)))
      record(
        'deck.tempo',
        s,
        'Add tempo control for ' + name,
        'A tempo fader lets you match speed independently of the Sync button.',
        'info',
        parts,
        () => add(tempo, ['pitch_fader'], home(s, 0.06, 0.46), s),
      )
    if (
      kind === 'controller' &&
      !parts.some((p) => /\.pad_/.test(p.role)) &&
      (!reference || had(r + 'pad_1'))
    )
      record(
        'deck.hotcues',
        s,
        'Add a hot cue for ' + name,
        'A pad can store and recall a point in the track.',
        'info',
        parts,
        () => pad(s),
      )
  }
  const channels = [1, 2, 3, 4].filter(
    (i) => has('mixer.fader_ch' + i) || top.some((p) => p.role.startsWith('mixer.ch' + i + '_')),
  )
  const levels = channels.filter((i) => has('mixer.fader_ch' + i))
  const mixing =
    kind === 'mixer' || ((kind === 'controller' || kind === 'standalone') && duties.length >= 2)
  if (mixing) {
    const blend = has('mixer.crossfader') || levels.length >= 2
    if (kind === 'mixer' && !channels.length) {
      check('Mixer channels', false)
      record(
        'mixer.channels',
        '',
        'Start a mixer channel',
        'A channel level gives you direct control over an input. Add a second channel when you want to blend.',
        'warning',
        [],
        () => fader(1),
      )
    } else if (kind === 'mixer' && channels.length === 1) {
      check('Mixer channels', true)
      record(
        'mixer.channels',
        'second',
        'Consider a second channel',
        'A single-input mixer can be useful. Add a second level to mix independently.',
        'info',
        top.filter((p) => channelRole(p.role)),
        () => fader(channels[0] === 1 ? 2 : 1),
      )
    } else {
      check('Blend controls', blend)
      if (!blend)
        record(
          'mix.blend',
          '',
          'Add a way to blend channels',
          'Use a crossfader or separate levels for two channels.',
          'warning',
          top.filter((p) => channelRole(p.role)),
          () => cross() || fader(levels[0] === 1 ? 2 : 1),
        )
      else if (kind === 'mixer' && !has('mixer.crossfader') && (!reference || had('mixer.crossfader')))
        record(
          'mixer.no-crossfader',
          '',
          'Consider a crossfader',
          'Your channel levels already work for blending. A crossfader also enables quick cuts.',
          'info',
          [],
          cross,
        )
    }
    if (!has('mixer.main_level') && (!reference || had('mixer.main_level'))) {
      record(
        'mix.master-level',
        '',
        'Add a master level',
        'A master knob lets you change the output without disturbing your channel balance.',
        'info',
        [],
        master,
      )
    }
    if (kind === 'mixer') {
      const missing = channels.filter(
        (i) => !has('mixer.ch' + i + '_level') && (!reference || had('mixer.ch' + i + '_level')),
      )
      if (missing.length) {
        const i = missing[0],
          ch = sides[i - 1]
        record(
          'mixer.trim',
          ch,
          'Add trim on channel ' + tag(ch),
          'A trim knob matches the input level before the fader.',
          'info',
          top.filter((p) => p.role === 'mixer.fader_ch' + i),
          () =>
            add('mixer.ch' + i + '_level', ['knob'], [d.width * (i % 2 ? 0.44 : 0.56), d.depth * 0.12]),
        )
      }
    }
  }
  if (kind === 'turntable') {
    const platter = top.filter((p) => p.type === 'turntable_platter'),
      arms = top.filter((p) => p.type === 'tonearm')
    const vinyl = hasRecord(top) || hasRecord(initial)
    const decks = unique(
      [...platter, ...arms, ...initial.filter((p) => hasRecord([p]))].map((p) => p.group || 'base'),
    )
    if (vinyl) {
      for (const group of decks) {
        const members = top.filter((p) => (p.group || 'base') === group)
        const flag = (type) => members.some((p) => p.type === type)
        const ok = flag('turntable_platter') && flag('tonearm')
        check(
          decks.length === 1 ? 'Record hardware' : 'Record hardware ' + (decks.indexOf(group) + 1),
          ok,
        )
        if (!ok) {
          const type = flag('tonearm') ? 'turntable_platter' : 'tonearm'
          const item = type === 'tonearm' ? 'tonearm' : 'platter'
          record(
            'tt.' + (item === 'tonearm' ? 'tonearm' : 'platter'),
            group,
            'Check the record ' + item,
            'A physical record deck needs a platter and a tonearm together. Match the donor assembly before mounting.',
            'warning',
            members.filter((p) => hasRecord([p])),
            () => restore((p) => p.type === type, 'Restore ' + item),
          )
        }
      }
    }
    const jog = top.some((p) => p.role.endsWith('.jog'))
    if (!vinyl && !jog)
      record(
        'tt.platter',
        '',
        'Add a platter or digital record deck',
        'Use a record deck section or add a jog for a digital performance setup.',
        'warning',
        [],
        () => add('deck_left.jog', ['jog_wheel'], home('L', 0.4, 0.45), 'L'),
      )
    if ((vinyl || jog) && !top.some((p) => p.role.endsWith('.start_stop')))
      record(
        'tt.start',
        '',
        'Choose a start control',
        'Assign Play to start and stop the virtual record.',
        'warning',
        platter,
        () => play('L'),
      )
  }
  if (kind === 'addon') {
    const controls = top.filter((p) =>
      /button|fader|pad|knob|switch|encoder|jog|paddle|lever|touch_strip/.test(p.type),
    )
    check('Hands-on control', !!controls.length)
    if (!controls.length)
      record(
        'addon.control',
        '',
        'Give the add-on a control',
        'A performance pad can trigger a track in the host without a full transport.',
        'warning',
        [],
        () => pad('L'),
      )
    else if (!controls.some((p) => p.role))
      record(
        'addon.role',
        '',
        'Assign a playback function',
        'Choose a control and assign a playback action before using MIDI Learn. A visual-only panel is also valid.',
        'info',
        controls,
        () => pad('L'),
      )
  }
  const fx = top.filter((p) => /^mixer\.(?:main_fx_|fx_select|fx_depth|fx_paddle_|fx_on)/.test(p.role))
  if (fx.length && (!reference || initial.some((p) => /^mixer\.(?:fx_on|fx_paddle_)/.test(p.role)))) {
    const trigger = fx.some((p) => /^mixer\.(?:fx_paddle_|fx_on)/.test(p.role))
    if (!trigger)
      record(
        'fx.trigger',
        '',
        'Give the effect a trigger',
        'An effect selector changes the treatment. Add an on/off button or use a paddle to hear it.',
        'info',
        fx,
        () => add('mixer.fx_paddle_left', ['paddle_lever'], home('L', 0.45, 0.52)),
      )
    if (trigger && !has('mixer.fx_depth') && (!reference || had('mixer.fx_depth')))
      record(
        'fx.depth',
        '',
        'Consider a depth knob',
        'Control the effect mix without opening the Play panel.',
        'info',
        fx,
        () => add('mixer.fx_depth', ['knob'], home('R', 0.44, 0.45)),
      )
  }
  if (kind === 'standalone') {
    const display = d.parts.some(realDisplay),
      media = d.parts.some(storage)
    check('Screen and media access', display && media)
    if (!display && (!reference || original.parts.some(realDisplay))) {
      record(
        'standalone.display',
        '',
        'Include a playback display',
        'A track display gives you time and waveform feedback on the unit.',
        'warning',
        [],
        () =>
          restore(realDisplay, 'Restore the display') ||
          add('deck_left.screen', ['display'], [d.width / 2, d.depth * 0.18], 'L'),
      )
    }
    if (!media && (!reference || original.parts.some(storage))) {
      record(
        'standalone.media',
        '',
        'Plan how tracks reach the unit',
        'Include USB media or a card reader. These are physical openings only. The preview plays files through this browser.',
        'warning',
        [],
        () =>
          restore(storage, 'Restore the media input') ||
          addWall('prime-2', 'rear.usb_a2', d.width * 0.18, -d.height * 0.4, 'Add USB media port'),
      )
    }
  }
  if (onboard || kind === 'standalone') {
    const out = d.parts.filter(output)
    const mono = out.length === 1 && /(?:_r|_l|_left|_right)$/.test(out[0].src.id)
    const expected = onboard || !reference || original.parts.some(output)
    if (expected) check('Output connectors', out.length && !mono)
    if (mono) {
      const q = out[0],
        key = q.src.id.replace(
          /_(r|l|left|right)$/,
          (_, s) => '_' + { r: 'l', l: 'r', left: 'right', right: 'left' }[s],
        )
      const other = db.devices.get(q.src.device)?.byId.get(key)
      record(
        'system.master-out',
        'pair',
        'Check the stereo pair',
        'Only one side of a stereo output is present. Add its partner or plan for mono output.',
        'info',
        out,
        () =>
          restore((p) => p.src.id === key, 'Restore the matching output') ||
          (other
            ? addWall(q.src.device, key, q.x + other.x - q.src.x, q.z, 'Add the matching output')
            : null),
      )
    } else if (!out.length && expected) {
      record(
        'system.master-out',
        '',
        'Plan a main output',
        'An onboard audio interface needs a path to your speakers. A pair of rear output openings reserves the space.',
        'warning',
        [],
        () => {
          const restored = restore(output, 'Restore an output')
          if (restored) return restored
          if (!d.custom || !available('rane-four') || !db.devices.has('rane-four')) return null
          const pair = ['rear.main_xlr_l', 'rear.main_xlr_r'].map((id) =>
            db.devices.get('rane-four').byId.get(id),
          )
          if (pair.some((p) => !p)) return null
          const at = nearestFree(
            d,
            { ...pair[0], id: 'pair', w: 64, shape: 'rect' },
            d.width * 0.6,
            -d.height * 0.44,
          )
          if (!at) return null
          const fix = safe('Add a stereo XLR pair', (next) => {
            const ids = pair.map((p, i) =>
              addPart(next, p, at.x + (i ? 18 : -18), at.y, '', '', '', at.z),
            )
            return ids[0]
          })
          return fix ? { ...fix, donor: 'rane-four', position: at } : null
        },
      )
    }
    if (mixing && !d.parts.some(phones) && (!reference || original.parts.some(phones)))
      record(
        'mix.headphones',
        '',
        'Allow room for headphones',
        'A front headphone socket leaves the rear panel free for speaker cables.',
        'info',
        [],
        () =>
          restore(phones, 'Restore the headphone socket') ||
          addWall(
            'rane-four',
            'front.phones_quarter',
            d.width * 0.8,
            -d.height * 0.43,
            'Add headphone socket',
          ),
      )
  }
  return finish()
}
