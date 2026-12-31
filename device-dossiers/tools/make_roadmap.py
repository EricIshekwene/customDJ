"""Builds the dossier roadmap: every device in the controller library, in batches of about 10.
Usage: python3 make_roadmap.py <controllers.json> <out_dir>
Order = hand-ranked themes (popular and current first), then every remaining device grouped by family.
A device marked variant_of shares its parent's chassis: its dossier starts from the parent's and only the
differences are re-measured, so it is cheap and is scheduled after its parent."""
import json, sys, collections

lib = {c['id']: c for c in json.load(open(sys.argv[1]))['controllers']}
OUT = sys.argv[2]

DONE = {'rane-four': 'rane-four', 'reloop-ready': 'reloop-ready'}
DUPLICATE = {'korg-kaoss-dj--turntables-scratch': 'korg-kaoss-dj'}
# Not a whole device a DJ stands at: modelled as parts, last.
PARTS_ONLY = {'audio-innovate-innofader-pro-2', 'audio-innovate-mini-innofader-innobender', 'ortofon-concorde-mkii',
              'jesse-dean-jddx2rs', 'yaeltex-custom', 'intech-studio-grid', 'teenage-engineering-tp-7'}

# variant -> parent (same chassis or near-identical layout; delta dossier)
VARIANT = {
 'rane-performer': 'rane-four', 'reloop-buddy': 'reloop-ready',
 'pioneer-dj-ddj-400': 'pioneer-dj-ddj-flx4', 'pioneer-dj-ddj-flx6-gt': 'pioneer-dj-ddj-flx6',
 'pioneer-dj-ddj-1000srt': 'pioneer-dj-ddj-1000', 'pioneer-dj-djm-v10-lf': 'pioneer-dj-djm-v10',
 'pioneer-dj-ddj-sz': 'pioneer-dj-ddj-sz2', 'pioneer-dj-ddj-sx2': 'pioneer-dj-ddj-sx3', 'pioneer-dj-ddj-sx': 'pioneer-dj-ddj-sx2',
 'pioneer-dj-ddj-rx': 'pioneer-dj-ddj-sx2', 'pioneer-dj-ddj-sr': 'pioneer-dj-ddj-sr2', 'pioneer-dj-ddj-rr': 'pioneer-dj-ddj-sr2',
 'pioneer-dj-ddj-sb2': 'pioneer-dj-ddj-sb3', 'pioneer-dj-ddj-sb': 'pioneer-dj-ddj-sb2', 'pioneer-dj-ddj-rb': 'pioneer-dj-ddj-sb2',
 'pioneer-dj-ddj-rz': 'pioneer-dj-ddj-sz2', 'pioneer-dj-ddj-xp1': 'pioneer-dj-ddj-xp2',
 'pioneer-dj-xdj-rx': 'pioneer-dj-xdj-rx2', 'pioneer-dj-cdj-2000nxs': 'pioneer-dj-cdj-2000nxs2', 'pioneer-dj-cdj-2000': 'pioneer-dj-cdj-2000nxs',
 'pioneer-dj-cdj-tour1': 'pioneer-dj-cdj-2000nxs2', 'pioneer-dj-xdj-1000': 'pioneer-dj-xdj-1000mk2', 'alphatheta-cdj-3000x': 'pioneer-dj-cdj-3000',
 'pioneer-dj-djm-tour1': 'pioneer-dj-djm-900nxs2',
 'hercules-djcontrol-inpulse-t7-premium': 'hercules-djcontrol-inpulse-t7', 'hercules-djcontrol-inpulse-500-silver-edition': 'hercules-djcontrol-inpulse-500',
 'hercules-djcontrol-inpulse-300': 'hercules-djcontrol-inpulse-300-mk2', 'hercules-djcontrol-inpulse-200': 'hercules-djcontrol-inpulse-200-mk2',
 'hercules-djcontrol-inpulse-200-mk3': 'hercules-djcontrol-inpulse-200-mk2', 'hercules-djcontrol-starlight': 'hercules-djcontrol-mix',
 'numark-mixstream-pro': 'numark-mixstream-pro-plus', 'numark-mixstream-pro-go': 'numark-mixstream-pro-plus',
 'numark-mixtrack-pro-fx': 'numark-mixtrack-platinum-fx', 'numark-mixtrack-3': 'numark-mixtrack-pro-3', 'numark-mixtrack-platinum': 'numark-mixtrack-pro-3',
 'numark-party-mix-ii': 'numark-party-mix-live', 'numark-party-mix': 'numark-party-mix-ii', 'numark-dj2go2': 'numark-dj2go2-touch', 'numark-nv': 'numark-nv-ii',
 'numark-ns7ii': 'numark-ns7iii',
 'rane-one': 'rane-one-mkii', 'rane-twelve': 'rane-twelve-mkii', 'rane-seventy-a-trak': 'rane-seventy', 'rane-seventy-two': 'rane-seventy-two-mkii',
 'rane-ttm57sl': 'rane-ttm57mkii',
 'denon-dj-prime-4': 'denon-dj-prime-4-plus', 'denon-dj-prime-go': 'denon-dj-prime-go-plus', 'denon-dj-sc6000m-prime': 'denon-dj-sc6000-prime',
 'denon-dj-sc5000m-prime': 'denon-dj-sc5000-prime', 'denon-dj-x1800-prime': 'denon-dj-x1850-prime',
 'reloop-rp-7000-mk2': 'reloop-rp-8000-mk2', 'reloop-rp-2000-mk4': 'reloop-rp-5000-mk4', 'reloop-mixon-4': 'reloop-mixon-8-pro',
 'reloop-rp-2000-mk2': 'reloop-rp-2000-mk4', 'reloop-rp-4000-mk2': 'reloop-rp-2000-mk2', 'reloop-tape': 'reloop-tape-2',
 'reloop-beatmix-2-mk2': 'reloop-beatmix-4-mk2', 'reloop-rmx-90-dvs': 'reloop-rmx-95', 'reloop-rmx-22i': 'reloop-rmx-33i',
 'native-instruments-traktor-kontrol-s4-mk2': 'native-instruments-traktor-kontrol-s4-mk1', 'native-instruments-traktor-kontrol-s2-mk2': 'native-instruments-traktor-kontrol-s2-mk1',
 'native-instruments-traktor-kontrol-x1-mk2': 'native-instruments-traktor-kontrol-x1-mk1',
 'technics-sl-1200gr2': 'technics-sl-1200mk7', 'technics-sl-1200mk5-m5g': 'technics-sl-1200mk2',
 'allen-heath-xone-92': 'allen-heath-xone-92-mk2', 'allen-heath-xone-43c': 'allen-heath-xone-43', 'allen-heath-xone-23': 'allen-heath-xone-23c',
 'allen-heath-xone-24c': 'allen-heath-xone-24', 'allen-heath-xone-k2': 'allen-heath-xone-k3', 'allen-heath-xone-k1': 'allen-heath-xone-k2',
 'allen-heath-xone-db2': 'allen-heath-xone-db4',
 'mastersounds-linear-4v': 'mastersounds-radius-4v', 'playdifferently-model-1-4': 'playdifferently-model-1',
 'varia-instruments-rdm20': 'varia-instruments-rdm40', 'vestax-pmc-05pro-iv': 'vestax-pmc-05pro-iii', 'vestax-pdx-2000': 'vestax-pdx-3000',
 'stanton-st-150-m2': 'stanton-str8-150-m2', 'mixars-sta': 'mixars-lta', 'omnitronic-trm-422': 'omnitronic-trm-402',
 'novation-launchpad-mini-mk3': 'novation-launchpad-x', 'akai-mpc-live-ii': 'akai-mpc-one',
 'djtechtools-midi-fighter-spectra': 'djtechtools-midi-fighter-3d', 'native-instruments-maschine-mikro-mk3': 'native-instruments-maschine-mk3',
}

THEMES = [
 ('Popular current controllers', 'The units most people start from today.', [
  'pioneer-dj-ddj-flx4', 'pioneer-dj-ddj-flx10', 'pioneer-dj-ddj-rev7', 'rane-performer', 'rane-one-mkii',
  'numark-mixtrack-platinum-fx', 'hercules-djcontrol-inpulse-500', 'denon-dj-sc-live-4',
  'native-instruments-traktor-kontrol-s4-mk3', 'pioneer-dj-xdj-rx3']),
 ('Club standard', 'The booth: players, club and battle mixers, turntables.', [
  'pioneer-dj-cdj-3000', 'pioneer-dj-djm-a9', 'pioneer-dj-djm-900nxs2', 'technics-sl-1200mk7', 'pioneer-dj-djm-s11',
  'rane-seventy-two-mkii', 'rane-twelve-mkii', 'allen-heath-xone-96', 'denon-dj-sc6000-prime', 'denon-dj-x1850-prime']),
 ('All-in-one and standalone', 'Self-contained systems with screens.', [
  'denon-dj-prime-4-plus', 'denon-dj-prime-go-plus', 'alphatheta-xdj-az', 'pioneer-dj-opus-quad', 'alphatheta-omnis-duo',
  'numark-mixstream-pro-plus', 'rane-system-one', 'pioneer-dj-xdj-xz', 'denon-dj-prime-2', 'denon-dj-sc-live-2']),
 ('More current controllers', 'Mid-range and newer 2- and 4-deck units.', [
  'pioneer-dj-ddj-flx6', 'alphatheta-ddj-grv6', 'alphatheta-ddj-flx2', 'pioneer-dj-ddj-rev5', 'pioneer-dj-ddj-rev1',
  'hercules-djcontrol-inpulse-t7', 'hercules-djcontrol-inpulse-300-mk2', 'hercules-djcontrol-inpulse-200-mk2',
  'numark-ns4fx', 'native-instruments-traktor-mx2']),
 ('Cheap variants of finished units, plus Traktor and Roland', 'Same chassis as a finished parent: delta dossiers.', [
  'reloop-buddy', 'pioneer-dj-ddj-400', 'rane-one', 'numark-mixtrack-pro-fx', 'hercules-djcontrol-inpulse-500-silver-edition',
  'native-instruments-traktor-kontrol-s3', 'native-instruments-traktor-kontrol-s2-mk3', 'roland-dj-808', 'reloop-mixon-8-pro', 'reloop-mixtour-pro']),
 ('Battle mixers and turntables', 'Scratch setups.', [
  'pioneer-dj-djm-s7', 'pioneer-dj-djm-s5', 'rane-seventy', 'reloop-elite', 'numark-scratch',
  'pioneer-dj-plx-1000', 'pioneer-dj-plx-crss12', 'reloop-rp-8000-mk2', 'audio-technica-at-lp140xp', 'technics-sl-1200gr2']),
 ('Club and rotary mixers', 'Current mixers people put in booths.', [
  'pioneer-dj-djm-v10', 'pioneer-dj-djm-750mk2', 'pioneer-dj-djm-450', 'pioneer-dj-djm-250mk2', 'alphatheta-euphonia',
  'alphatheta-djm-a7', 'allen-heath-xone-92-mk2', 'allen-heath-xone-px5', 'allen-heath-xone-23c', 'playdifferently-model-1']),
 ('Media players', 'CDJ-style players and their rivals.', [
  'alphatheta-cdj-3000x', 'pioneer-dj-cdj-2000nxs2', 'pioneer-dj-xdj-1000mk2', 'pioneer-dj-xdj-700', 'denon-dj-sc6000m-prime',
  'denon-dj-lc6000-prime', 'denon-dj-sc5000-prime', 'numark-ndx500', 'pioneer-dj-djs-1000', 'denon-dj-prime-4']),
 ('Starter controllers', 'Small and cheap units.', [
  'pioneer-dj-ddj-200', 'pioneer-dj-ddj-sb3', 'numark-party-mix-live', 'numark-party-mix-ii', 'numark-dj2go2-touch',
  'hercules-djcontrol-mix-ultra', 'hercules-djcontrol-mix', 'hercules-djcontrol-inpulse-200-mk3', 'hercules-djcontrol-starlight', 'hercules-djcontrol-t10']),
 ('Pads and grooveboxes', 'Pad grids and production controllers DJs add.', [
  'ableton-push-3', 'akai-mpc-one', 'akai-apc40-mkii', 'novation-launchpad-pro-mk3', 'native-instruments-maschine-mk3',
  'akai-force', 'novation-launchpad-x', 'akai-apc-mini-mk2', 'novation-launch-control-xl-3', 'djtechtools-midi-fighter-twister']),
]

order, seen = [], set(DONE)
def push(i, theme):
    if i in seen or i in DUPLICATE or i not in lib: return
    seen.add(i); order.append((i, theme))
for name, why, ids in THEMES:
    for i in ids: push(i, name)

# Everything else: current before discontinued, parents before their variants, grouped by brand and family.
def root(i):
    while i in VARIANT: i = VARIANT[i]
    return i
rest = [i for i in lib if i not in seen and i not in DUPLICATE and i not in PARTS_ONLY]
CAT = {'controller': 0, 'all-in-one': 1, 'mixer': 2, 'media-player': 3, 'turntable': 4, 'pad-controller': 5, 'modular': 6, 'fx-unit': 7, 'other': 8}
def key(i):
    c = lib[i]; r = root(i); rc = lib.get(r, c)
    depth = 0; j = i
    while j in VARIANT: j = VARIANT[j]; depth += 1
    return (0 if rc.get('status') == 'current' else 1, CAT.get(rc['category'], 9), rc['brand'], r, depth, -(c.get('year_released') or 0))
rest.sort(key=key)
LATE = {0: 'Remaining current units', 1: 'Discontinued but well known'}
for i in rest:
    c = lib[root(i)]
    push(i, LATE[0 if c.get('status') == 'current' else 1] + ' (' + c['category'] + ')')
for i in sorted(PARTS_ONLY): push(i, 'Parts and odd units (modelled as parts)')

rows = []
for n, (i, theme) in enumerate(order):
    c = lib[i]; b = c.get('body', {})
    size = [(b.get(k) or {}).get('v') for k in ('width_mm', 'depth_mm', 'height_mm')]
    rows.append({'rank': n + 1, 'batch': n // 10 + 1, 'id': i, 'brand': c['brand'], 'model': c['model'], 'category': c['category'],
                 'status': c.get('status'), 'year': c.get('year_released'), 'decks': c.get('decks'), 'channels': c.get('mixer_channels'),
                 'size_mm': size, 'theme': theme, 'variant_of': VARIANT.get(i), 'family_root': root(i) if root(i) != i else None,
                 'library_components': len(c.get('components', []))})
json.dump({'generated': '2026-12-18', 'done': list(DONE), 'duplicates': DUPLICATE, 'total_to_build': len(rows),
           'batches': rows[-1]['batch'], 'devices': rows}, open(OUT + '/roadmap.json', 'w'), indent=1)

# Markdown
def short_brand(b):
    b = b.replace(' (now sold as AlphaTheta)', '').replace('Native Instruments', 'NI').replace('Akai Professional', 'Akai').replace('American Audio (ADJ)', 'American Audio')
    return b.replace('Pioneer DJ', 'Pioneer').replace('Denon DJ', 'Denon')
bt = collections.defaultdict(list)
for r in rows: bt[r['batch']].append(r)
L = ['# Device dossier roadmap', '',
     f'Every device in the controller library gets a full dossier and a 3D model at the Rane Four / Reloop Ready bar. '
     f'{len(rows)} devices to build in {len(bt)} batches of about 10. Done: Rane Four, Reloop Ready. '
     f'The Korg KAOSS DJ appears twice in the library and is built once.', '',
     'Order: the most popular current controllers first, then the club booth, all-in-ones, more controllers, battle gear, '
     'mixers, players, starter units and pad controllers. After batch 10 the rest follow by family: current before '
     'discontinued, and a parent before the units that share its chassis ("variant of"), which only need the differences '
     'measured. Odd units (a crossfader module, a cartridge, a field recorder, modular grids) come last and are modelled as parts.', '',
     '| Batch | Theme | Devices |', '| --- | --- | --- |']
for b in sorted(bt):
    themes = []
    for r in bt[b]:
        if r['theme'] not in themes: themes.append(r['theme'])
    devs = ', '.join(f"{short_brand(r['brand'])} {r['model']}" + (' (variant)' if r['variant_of'] else '') for r in bt[b])
    L.append(f"| {b} | {' / '.join(themes)} | {devs} |")
L += ['', 'Machine-readable list with sizes, categories and families: `roadmap.json`.', '',
      'Names are for identification only. Every model is shown in the builder as "in the style of", never as an affiliated part.']
open(OUT + '/ROADMAP.md', 'w').write('\n'.join(L) + '\n')
print(len(rows), 'devices,', len(bt), 'batches')
cats = collections.Counter(r['category'] for r in rows); print(cats)
print(sum(1 for r in rows if r['variant_of']), 'variants')
