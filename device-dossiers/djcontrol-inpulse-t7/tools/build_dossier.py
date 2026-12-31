# Builds dossier.json for the 2-deck motorised-platter controller from our own measurements
# (work/top_mm.json, written by tools/measure_top.py) and the facts read from the saved pages.
# Run from the device folder:  python3 -I tools/build_dossier.py
import json, math, os, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
DEV = os.path.dirname(HERE)
M = json.load(open(os.path.join(DEV, 'work', 'top_mm.json')))
SRC = json.load(open(os.path.join(DEV, 'raw', 'sources.json')))

TOPIMG = 'raw/photos-official/serato_t7-gallery-top-down-flat-xl.jpg'
FRONTIMG = 'raw/photos-official/serato_t7-gallery-front-xl.jpg'
BACKIMG = 'raw/photos-official/serato_t7-gallery-back-xl.jpg'
REARDRW = 'raw/diagrams/extracted_manual_connectors_p44_0_1918x406.png'
GUIDE = 'raw/manuals/serato_t7_serato-dj-pro_quickstart_153691.pdf'
MANUAL = 'raw/manuals/coolblue_nl_mirror_hercules-djcontrol-inpulse-t7-zwart.pdf'
THOMANN = 'raw/pages/thomann_co_uk_t7.txt'
GC = 'raw/pages/guitarcenter_t7_white_limited.txt'
DJH = 'raw/pages/djhookup_t7.txt'
DTR = 'raw/pages/djtechreviews_t7_review.txt'
DDJT = 'raw/pages/digitaldjtips_t7_review.txt'
MAG = 'raw/pages/magneticmag_t7_review.txt'
G4M = 'raw/pages/gear4music_us_t7.txt'
TT = 'raw/pages/djtechtools_t7_review.txt'
DEX = 'raw/pages/onthedex_t7_review.txt'
HOL = 'raw/pages/hollywood_t7.txt'

W, D = 652.0, 317.06          # top face: published width, depth measured on the top render
FOOT = 33.3                   # fold-out legs: base bottom above the desk
BASE_H = 32.8                 # lower base box
BAND_H = 27.0                 # upper shell band (top plates sit on it)
TOP = round(FOOT + BASE_H + BAND_H, 1)   # 93.1
BASE_X0, BASE_X1 = 16.0, W - 16.0       # base is narrower than the shell (the overhang is the carry handle)
PITCH = M['_deck_pitch_mm']   # deck 2 = deck 1 moved right by this (pad pitch, measured)

def r2(v): return round(v, 2)
def v(val, c, src=None, note=None):
    o = {'v': val, 'c': c, 'src': src}
    if note: o['note'] = note
    return o
def m(key): return M[key]

CONF_READ = {'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.6, 'size': 0.8, 'h': 2.0}}
CONF_BLOB = {'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.4, 'size': 0.8, 'h': 1.0}}
CONF_COPY = {'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 1.0, 'size': 0.8, 'h': 2.0},
             'note': 'deck 2 copy of deck 1 moved by the measured 389.15 mm pad pitch; checked by the overlay'}

def conf_for(key):
    e = M[key]; how = e.get('how', '')
    if how == 'blob': return dict(CONF_BLOB)
    if how.startswith('deck 1 +'): return dict(CONF_COPY)
    return dict(CONF_READ)

ctrls = []
prints = []
wells = []

def add(c, key=None):
    c.setdefault('surface', 'top')
    c.setdefault('src', TOPIMG)
    if key and 'conf' not in c: c['conf'] = conf_for(key)
    ctrls.append(c); return c

def pr(p): prints.append(p); return p

def key_button(sec, name, key, label_cap, ref, function, shift_fn=None, h=3.0, cap_color='#2b2b2b', sub=None,
               corner_mark=True, icon=None, light=None, extra=None):
    e = m(key)
    c = {'id': key, 'section': sec, 'type': 'button', 'name': name, 'manual_ref': ref,
         'x': r2(e['x']), 'y': r2(e['y']), 'w': r2(e['w']), 'd': r2(e['d']), 'h': h,
         'hole': {'w': r2(e['w'] + 0.8), 'd': r2(e['d'] + 0.8)}, 'corner_r': 1.0, 'shape': 'rounded_rect',
         'style': 'cap_text', 'cap_color': cap_color, 'light': light}
    if icon: c['cap_icon'] = icon
    elif label_cap is not None: c['cap_text'] = label_cap
    if sub: c['sublabel'] = sub; c['sublabel_gap_mm'] = 2.0; c['legend_mm'] = 1.7
    if corner_mark: c['corner_mark'] = {'corner': 'bottom_right', 'size_mm': 2.2, 'color': '#e8e8e8',
                                        'note': 'small white triangle printed in the key corner: the key has a Shift function'}
    c['function'] = function
    if shift_fn: c['shift_fn'] = shift_fn
    if extra: c.update(extra)
    return add(c, key)

# ------------------------------------------------------------------------------------------------ decks
PAD_COLORS = ['#3f8ff7', '#39e3fb', '#3ff0a6', '#8ef59a', '#fb5f73', '#e486fb', '#fbb784', '#fbef8e']
PLATTER_FIT = {'deck_left': (116.02, 114.63), 'deck_right': (506.15, 114.71)}

for sec, n in (('deck_left', 1), ('deck_right', 2)):
    dx = 0.0 if sec == 'deck_left' else PITCH
    # browse encoder with lit ring
    e = m(sec + '.browse')
    add({'id': sec + '.browse', 'section': sec, 'type': 'encoder', 'name': 'Browser encoder (push to load), lit ring',
         'manual_ref': 'serato p3 #1', 'x': r2(e['x']), 'y': r2(e['y']), 'dia': 20.4, 'skirt_dia': 21.2, 'h': 19.0,
         'shape': 'round', 'style': 'encoder large', 'light': '#e8475f',
         'light_ring': {'inner_dia': 21.2, 'outer_dia': r2(e['dia']), 'h': 1.6, 'color': '#e8475f', 'lit': True,
                        'note': 'translucent ring round the knob; red in the maker renders (manual: red on the first beat, otherwise blue); unlit grey in the retailer photos'},
         'cap': {'dia': 14.0, 'color': '#8d8f92', 'finish': 'brushed metal-look top'},
         'function': 'turn: scroll the library; push: load the selected track to this deck', 'shift_fn': 'fast library scroll',
         'conf': {'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.6, 'size': 1.0, 'h': 3.0},
                  'note': 'centre and ring from the red ring edge on 6x crops of the top render (panel level)'}})
    key_button(sec, 'Assist / Prep', sec + '.assist_prep', 'assist/prep', 'serato p3 #7', 'add the selected track to the Prepare crate',
               'open the Prepare panel')
    key_button(sec, 'Back', sec + '.back', 'back', 'serato p3 #8', 'toggle between crates and tracks', corner_mark=False)
    key_button(sec, 'Range / Keylock', sec + '.range', 'range', 'serato p3 #9', 'cycle the tempo range', 'keylock', sub='keylock')
    # pitch fader
    well = m(sec + '.pitch_well'); sc = m(sec + '.pitch_scale'); cap = m(sec + '.pitch_cap')
    sx = r2((well['x'] + sc['x']) / 2)
    add({'id': sec + '.pitch', 'section': sec, 'type': 'pitch_fader', 'name': 'Tempo fader (100 mm)', 'manual_ref': 'serato p3 #10',
         'x': sx, 'y': r2(cap['y']), 'slot': {'x': sx, 'y0': r2(sc['rect'][1] - 3.5), 'y1': r2(sc['rect'][3] + 3.5), 'w': 1.9},
         'travel_mm': v(100, '3p', THOMANN, '"100 mm pitch fader"; DJ Hookup and Guitar Center: 3.9 in / 10 cm'),
         'cap': {'w': r2(cap['w']), 'd': r2(cap['d']), 'h': 10.0, 'color': '#4a4b4d', 'finish': 'dark grey cap, white index line'},
         'scale': {'x0': r2(sc['rect'][0]), 'x1': r2(sc['rect'][2]), 'y0': r2(sc['rect'][1]), 'y1': r2(sc['rect'][3]), 'ticks': 25,
                   'major_every': 12, 'color': '#d9d9d9', 'labels': []},
         'h': 10.0, 'shape': 'slot', 'style': 'pitch_100', 'orientation': 'vertical', 'centre_detent': False,
         'function': 'tempo; minus toward the rear, plus toward the DJ', 'shift_fn': 'move without changing the tempo',
         'notes': 'printed scale %.1f mm long (published 100 mm, 0.8 %% short); the cap stands at the centre (=) in the render' % (sc['d']),
         'conf': conf_for(sec + '.pitch_cap')}, None)
    pr({'id': sec + '.pitch_well', 'kind': 'printed_fill', 'rect': [r2(x) for x in well['rect']], 'r': 1.0, 'color': '#3c3c3c',
        'note': 'darker recessed panel round the tempo fader (photo colour)'})
    for k, icon in (('tempo_up_led', 'arrow_up'), ('tempo_down_led', 'arrow_down')):
        e = m(sec + '.' + k)
        pr({'id': sec + '.' + k, 'kind': 'printed_icon', 'rect': [r2(e['x'] - 1.6), r2(e['y'] - 1.8), r2(e['x'] + 1.6), r2(e['y'] + 1.8)],
            'icon': icon, 'color': '#d7d7d7', 'note': 'tempo-match guide LED (lights when the fader must move this way)'})
    e = m(sec + '.tempo_ok_led')
    pr({'id': sec + '.tempo_ok_led', 'kind': 'printed_box', 'rect': [r2(e['x'] - 1.6), r2(e['y'] - 0.7), r2(e['x'] + 1.6), r2(e['y'] + 0.7)],
        'color': '#e6e6e6', 'note': 'tempo-match LED (=), lit white in the render'})
    for k, t in (('tempo_minus_print', '\u2013'), ('tempo_plus_print', '+')):
        e = m(sec + '.' + k)
        pr({'id': sec + '.' + k, 'kind': 'printed_text', 'rect': [r2(e['x'] - 2), r2(e['y'] - 2), r2(e['x'] + 2), r2(e['y'] + 2)], 'text': t,
            'color': '#d0d0d0'})
    # platter
    pcx, pcy = PLATTER_FIT[sec]
    add({'id': sec + '.platter', 'section': sec, 'type': 'jog_wheel', 'name': 'Motorised 7-inch platter (belt drive) with replica record',
         'manual_ref': 'serato p4 #29', 'x': pcx, 'y': pcy, 'dia': 202.6, 'top_dia': 181.0, 'vinyl_dia': 177.8, 'h': 14.5,
         'shape': 'round', 'style': 'platter', 'platter_color': '#1e1e1e', 'slipmat_color': '#161616', 'label_color': '#3a3a3a',
         'strobe_dots': False,
         'platter': {
             'outer_dia': 202.6,
             'strobe_band': {'r_bottom': 101.3, 'r_top': 90.5, 'h0': 0.4, 'h1': 11.5, 'color': '#6c6c6e', 'finish': 'brushed metal-look',
                             'rows': [{'r': 93.1, 'count': 120, 'tri_mm': 2.3, 'phase': 0.0},
                                      {'r': 96.7, 'count': 130, 'tri_mm': 2.5, 'phase': 0.0},
                                      {'r': 100.0, 'count': 140, 'tri_mm': 2.6, 'phase': 0.0}],
                             'dot_shape': 'triangle, apex toward the centre', 'dot_color': '#d6d6d6',
                             'note': 'conical outer band of the metal platter with three rows of strobe triangles (photo: rings fitted on the top render, counts by FFT along each row: 120, 130, 140)'},
             'top_ring': {'r0': 88.9, 'r1': 90.5, 'color': '#262626', 'note': 'flat top edge of the platter round the record (photo)'},
             'slipmat': {'dia': 176.0, 'h': 1.5, 'color': '#161616', 'note': 'felt slipmat (box contents); hidden under the record'},
             'record': {'dia': v(177.8, 'pub', MANUAL, '7 in / 17.8 cm replica record (box contents; DJ Hookup and Thomann the same)'),
                        'thickness': 1.5, 'color': '#0b0b0b', 'groove_r0': 41.5, 'groove_r1': 86.0, 'smooth_edge_r': 88.9,
                        'label': {'dia': 80.0, 'color': '#585858', 'dot_ring': {'r': 35.5, 'count': 60, 'dot_mm': 1.1, 'color': '#c9c9c9'},
                                  'note': 'grey label with a ring of small strobe marks and the maker logo (brand_mark, not drawn)'},
                        'cue_line': {'r0': 4.5, 'r1': 41.0, 'w': 1.1, 'angle_deg': 322 if sec == 'deck_left' else 270, 'color': '#f0f0f0',
                                     'note': 'white line from the spindle; the records sit at different angles in the render (deck 1 toward 1-2 o\'clock, deck 2 at 12 o\'clock); angle clockwise from +x on the top view'}},
             'spindle': {'dia': v(7.0, '3p', DJH, '"0.286-inch / 0.7-cm central axis"'), 'top_above_panel': 28.0, 'finish': 'chrome'},
             'recess': {'r0': 101.3, 'r1': 104.3, 'color': '#0d0d0d'},
             'profile': 'band base 202.6 mm at the plate, cone up to 181 mm at 11.5 mm, record top 14.5 mm, spindle tip 28 mm (rear drawing p44 and the front render)'},
         'function': 'motorised platter: scratch, nudge, touch-sensitive record', 'shift_fn': 'fast waveform scroll',
         'conf': {'pos': 'photo', 'size': 'photo', 'h': 'drw', 'tol_mm': {'pos': 0.6, 'size': 1.0, 'h': 1.5},
                  'note': 'centre from three strobe-row circle fits (rows agree within 1.5 px); heights from the manual rear drawing (raster) and the front render'}})
    pr({'id': sec + '.platter_recess', 'kind': 'recess_ring', 'centre': [pcx, pcy], 'r0': 101.3, 'r1': 104.3, 'color': '#0d0d0d'})
    # platter tick marks on the plate
    tr = 107.0
    pr({'id': sec + '.tick_12', 'kind': 'printed_line', 'rect': [r2(pcx - 0.35), r2(pcy - tr - 2.0), r2(pcx + 0.35), r2(pcy - tr + 2.0)], 'color': '#dcdcdc',
        'note': 'white tick at 12 o\'clock of the platter (photo)'})
    a = math.radians(46.0); tx, ty = pcx + 107.8 * math.sin(a), pcy - 107.8 * math.cos(a)
    pr({'id': sec + '.tick_130', 'kind': 'printed_line', 'rect': [r2(tx - 0.35), r2(ty - 2.0), r2(tx + 0.35), r2(ty + 2.0)], 'rot_deg': 46.0,
        'color': '#dcdcdc', 'note': 'second white tick about 46 deg clockwise from 12 o\'clock (photo)'})
    # octagon raised plate (decorative)
    e = m(sec + '.octagon')
    pr({'id': sec + '.octagon', 'kind': 'raised_inset', 'shape': 'octagon', 'rect': [r2(x) for x in e['rect']], 'chamfer_mm': 10.5, 'h': 1.2,
        'color': '#212121', 'top_color': '#5a5a5a',
        'note': 'raised brushed octagonal plate (no function in the manual; the belt/motor access cover per Digital DJ Tips "top-left of each platter" is unconfirmed). The engine fill is in the plate colour; extra.js draws the octagon.'})
    # deck strip
    e = m(sec + '.deck_strip'); R = e['rect']
    pr({'id': sec + '.deck_strip', 'kind': 'printed_fill', 'rect': [r2(x) for x in R], 'color': '#080808',
        'note': 'black band across the deck: deck number, beat-align LEDs, tempo text'})
    pr({'id': sec + '.deck_name', 'kind': 'printed_text', 'rect': [r2(R[0] + 11.6), r2(R[1] + 2.4), r2(R[0] + 31.2), r2(R[3] - 2.0)], 'text': 'deck %d' % n,
        'color': '#ececec', 'text_size': 3.4, 'align': 'left'})
    bl, brt = m(sec + '.beat_align_left'), m(sec + '.beat_align_right')
    for kk, ee, icon in (('beat_align_left', bl, 'arrow_left'), ('beat_align_right', brt, 'arrow_right')):
        pr({'id': sec + '.' + kk, 'kind': 'printed_icon', 'rect': [r2(ee['x'] - 2.6), r2(ee['y'] - 1.6), r2(ee['x'] + 2.6), r2(ee['y'] + 1.6)],
            'icon': icon, 'color': '#c9c9c9', 'note': 'beat-align guide LED (photo)'})
    bc = (bl['x'] + brt['x']) / 2
    pr({'id': sec + '.beat_align_text', 'kind': 'printed_text', 'rect': [r2(bc - 9), r2(R[1] + 2.6), r2(bc + 9), r2(R[3] - 2.6)], 'text': 'beat align',
        'color': '#3ddc8a', 'text_size': 1.9, 'note': 'lit green when the beatgrids line up'})
    tx = 235.0 + dx
    pr({'id': sec + '.tempo_text', 'kind': 'printed_text', 'rect': [r2(tx - 6), r2(R[1] + 2.6), r2(tx + 6), r2(R[3] - 2.6)], 'text': 'tempo',
        'color': '#3ddc8a', 'text_size': 1.9, 'note': 'lit green when the tempos match'})
    pr({'id': sec + '.lower_plate', 'kind': 'printed_fill', 'rect': [6.2 + dx, r2(R[3]), r2(256.1 + dx), 314.2], 'color': '#1a1a1a',
        'note': 'matt lower deck plate under the strip (keys, pads)'})
    # transport, shift, sync, modes
    key_button(sec, 'Shift', sec + '.shift', 'shift', 'serato p4 #27', 'shift modifier', corner_mark=False)
    key_button(sec, 'Sync', sec + '.sync', 'sync', 'serato p4 #28', 'sync on', 'sync off')
    for kk, cap_t, sub, nm, ref in (('mode_hotcue', 'hot cue 1', 'mode 5', 'Pad mode 1 Hot Cue / mode 5', 'serato p5'),
                                   ('mode_loop', 'loop 2', 'mode 6', 'Pad mode 2 Loop / mode 6', 'serato p5'),
                                   ('mode_stems', 'stems 3', 'mode 7', 'Pad mode 3 Stems / mode 7', 'serato p5'),
                                   ('mode_sampler', 'sampler 4', 'mode 8', 'Pad mode 4 Sampler / mode 8', 'serato p5')):
        key_button(sec, nm, sec + '.' + kk, cap_t, ref, 'select pad mode ' + cap_t[-1], 'select ' + sub, sub=sub)
    for kk, nm, txt, icon, col, ref, fn, sfn in (('cue', 'Cue', 'cue', None, '#ff2b1f', 'serato p4 #26', 'cue from / set the temporary cue point', 'load the previous track'),
                                               ('play', 'Play / Pause', None, 'play_pause', '#2fdc4a', 'serato p4 #25', 'play / pause', 'stutter play')):
        e = m(sec + '.' + kk); R = e['rect']
        c = {'id': sec + '.' + kk, 'section': sec, 'type': 'button', 'name': nm, 'manual_ref': ref,
             'x': r2(e['x']), 'y': r2(e['y']), 'w': r2(e['w'] - 3.0), 'd': r2(e['d'] - 3.0), 'h': 3.5,
             'hole': {'w': r2(e['w'] - 2.2), 'd': r2(e['d'] - 2.2)}, 'corner_r': 1.0, 'shape': 'rounded_rect',
             'style': 'cap_lit_text', 'cap_color': '#0c0c0c', 'light': col, 'function': fn, 'shift_fn': sfn,
             'bezel': {'w': r2(e['w']), 'd': r2(e['d']), 'color': '#6a6a6a', 'note': 'silver-grey frame round the key (photo)'}}
        if txt: c['cap_text'] = txt
        if icon: c['cap_icon'] = icon
        add(c, sec + '.' + kk)
        pr({'id': sec + '.' + kk + '_bezel', 'kind': 'printed_fill', 'rect': [r2(x) for x in R], 'r': 1.6, 'color': '#6a6a6a',
            'note': 'grey frame round the key'})
    # pads
    for i in range(1, 9):
        e = m('%s.pad%d' % (sec, i))
        add({'id': '%s.pad%d' % (sec, i), 'section': sec, 'type': 'performance_pad', 'name': 'Performance pad %d' % i,
             'manual_ref': 'serato p4 #16', 'x': r2(e['x']), 'y': r2(e['y']), 'w': 23.0, 'd': 22.0, 'h': 3.0,
             'hole': {'w': 24.0, 'd': 23.0}, 'corner_r': 1.4, 'shape': 'rounded_rect', 'style': 'pad_rgb', 'light': 'RGB',
             'photo_color': PAD_COLORS[i - 1], 'corner_number': str(i),
             'function': 'pad %d; function set by the pad mode' % i,
             'conf': {'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.4, 'size': 1.0, 'h': 1.0},
                      'note': 'centre = lit blob centre (Otsu); the blob (%.1f x %.1f) includes about 0.5 mm of glow, so the pad is taken as 23 x 22' % (e['w'], e['d'])}},
            None)
    # autoloop, loop, stems, pitch bend
    e = m(sec + '.autoloop')
    add({'id': sec + '.autoloop', 'section': sec, 'type': 'encoder', 'name': 'Autoloop encoder (push: loop on/off; turn: halve/double)',
         'manual_ref': 'serato p4 #13', 'x': r2(e['x']), 'y': r2(e['y']), 'dia': r2(e['dia']), 'h': 11.0, 'shape': 'round',
         'style': 'encoder small metal', 'cap': {'dia': 7.0, 'color': '#1c1c1c'}, 'sublabel': 'autoloop', 'sublabel_gap_mm': 2.2, 'legend_mm': 1.7,
         'function': 'push: autoloop on/off; turn: halve or double the loop',
         'conf': {'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.6, 'size': 0.6, 'h': 2.0}}}, None)
    key_button(sec, 'Loop In / 4 beat', sec + '.loop_in', 'in', 'serato p4 #24', 'set or edit the loop in point', '4 beat loop', sub='4beat')
    key_button(sec, 'Loop Out', sec + '.loop_out', 'out', 'serato p4 #22', 'set or edit the loop out point')
    key_button(sec, 'Instrumental / Slip', sec + '.instrumental', 'instrumental', 'serato p4 #15', 'instrumental stem (mutes vocals)', 'slip mode')
    key_button(sec, 'Vocal / Quantize', sec + '.vocal', 'vocal', 'serato p4 #14', 'acapella stem (isolates vocals)', 'quantize')
    key_button(sec, 'Pitch bend \u2013 / parameter <', sec + '.pitch_bend_minus', '\u25c0\u25c0', 'serato p4 #23', 'pitch bend down', 'parameter 2 <', corner_mark=False)
    key_button(sec, 'Pitch bend + / parameter >', sec + '.pitch_bend_plus', '\u25b6\u25b6', 'serato p4 #23', 'pitch bend up', 'parameter 2 >', corner_mark=False)
    pm, pp = m(sec + '.pitch_bend_minus'), m(sec + '.pitch_bend_plus')
    cx = (pm['x'] + pp['x']) / 2
    pr({'id': sec + '.parameter_text', 'kind': 'printed_text', 'rect': [r2(cx - 12), 306.8, r2(cx + 12), 310.2], 'text': '< parameter >', 'color': '#d8d8d8',
        'text_size': 1.6})
    # end-cap and lip bands are body prints (below); model name top-left of deck 1 is a brand mark
    if sec == 'deck_left':
        pr({'id': 'deck_left.model_name', 'kind': 'brand_mark', 'rect': [9.6, 6.0, 81.9, 12.8], 'note': 'printed model name; leave blank'})

# ------------------------------------------------------------------------------------------------ mixer
def knob(key, name, ref, dia_override=None, h=17.0, style='knob_pointer', label=None, dots=11, dot_r=None, extra=None, fn=''):
    e = m(key); dia = dia_override or e['dia']
    c = {'id': key, 'section': 'mixer', 'type': 'knob', 'name': name, 'manual_ref': ref, 'x': r2(e['x']), 'y': r2(e['y']),
         'dia': r2(dia), 'h': h, 'shape': 'round', 'style': style, 'function': fn}
    if label: c['sublabel'] = label; c['sublabel_gap_mm'] = 2.4 if dot_r else 1.6; c['legend_mm'] = 1.7
    if dots:
        c['scale_print'] = {'dots': dots, 'r': dot_r or r2(dia / 2 + 2.3), 'from_deg': 120, 'to_deg': 420, 'skip_deg': [270], 'centre_mark': True,
                            'color': '#e2e2e2', 'dot_dia': 0.9,
                            'note': 'white dots every 30 deg from 7 to 5 o\'clock, a short line instead of the dot at 12 o\'clock (photo); angles clockwise from +x on the top view'}
    if extra: c.update(extra)
    return add(c, key)

knob('mixer.mic_vol', 'Mic volume (lit ring)', 'serato p3 #3', h=17.0, label='mic vol', dots=0,
     style='knob_pointer fx_led_ring', extra={'ring_dia': 19.5, 'light': '#62db48', 'light_ring_note': 'ring lights green or red (manual: off / green / red with level)'},
     fn='microphone level')
knob('mixer.master', 'Master volume', 'serato p3 #6', h=17.0, label='master', dot_r=9.0, fn='master output level')
knob('mixer.cue_mix', 'Headphone cue / mix', 'serato p3 #2', h=17.0, label=None, dot_r=9.0, fn='headphone blend between cue and master')
knob('mixer.phones_vol', 'Headphone volume', 'serato p3 #2', h=17.0, label=None, dot_r=9.0, fn='headphone level')
for ch, cx in ((1, 'mixer.gain_1'), (2, 'mixer.gain_2')):
    knob('mixer.gain_%d' % ch, 'Channel %d gain' % ch, 'serato p3 #5', h=17.0, label='gain', dot_r=8.8, fn='channel gain')
    knob('mixer.high_%d' % ch, 'Channel %d EQ high' % ch, 'serato p3 #5', h=17.0, label='high', dot_r=8.8, fn='EQ high')
    knob('mixer.mid_%d' % ch, 'Channel %d EQ mid' % ch, 'serato p3 #5', h=17.0, label='mid', dot_r=8.8, fn='EQ mid')
    knob('mixer.low_%d' % ch, 'Channel %d EQ low' % ch, 'serato p3 #5', h=17.0, label='low', dot_r=8.8, fn='EQ low')
    knob('mixer.filter_%d' % ch, 'Channel %d filter' % ch, 'serato p3 #5', h=18.0, label='filter', dot_r=10.6, style='knob_pointer ring',
         fn='low-pass / high-pass filter, off at 12 o\'clock')
knob('mixer.fx_depth', 'FX depth', 'serato p3 #4', h=14.0, label='depth', dot_r=7.8, fn='effect depth / dry-wet')

# VU meters
VU9 = ['#f2f2f2', '#ff8f80', '#ff8f80', '#72e276', '#72e276', '#72e276', '#72e276', '#72e276', '#72e276']
VU5 = ['#f2f2f2', '#ff8f80', '#72e276', '#72e276', '#72e276']
for key, nm, cols in (('mixer.vu_1', 'Channel 1 level meter (9 LEDs)', VU9), ('mixer.vu_2', 'Channel 2 level meter (9 LEDs)', VU9),
                      ('mixer.master_vu_l', 'Master meter left (5 LEDs)', VU5), ('mixer.master_vu_r', 'Master meter right (5 LEDs)', VU5)):
    e = m(key); ys = e['y']; n = len(ys); pitch = (ys[-1] - ys[0]) / (n - 1)
    add({'id': key, 'section': 'mixer', 'type': 'led_meter', 'name': nm, 'manual_ref': 'serato p3 #5/#6',
         'x': r2(e['x']), 'y': r2((ys[0] + ys[-1]) / 2), 'w': 3.2, 'd': r2(ys[-1] - ys[0] + 3.0),
         'leds': {'count': n, 'pitch': r2(pitch), 'y0': r2(ys[0]), 'dia': 2.6, 'shape': 'rect', 'w': 2.9, 'd': 2.3, 'colors': cols, 'lit': n},
         'style': 'led_%d' % n, 'orientation': 'vertical', 'function': 'level meter; clip at the top (toward the rear)',
         'conf': {'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.3, 'size': 0.5, 'h': 0.5}, 'note': 'LED centres from lit blobs'}}, None)
    pr({'id': key + '_strip', 'kind': 'printed_fill', 'rect': [r2(e['x'] - 2.6), r2(ys[0] - 2.8), r2(e['x'] + 2.6), r2(ys[-1] + 2.8)], 'r': 0.8,
        'color': '#1c1c1c', 'note': 'dark strip behind the LEDs'})

# keys in the mixer
key_button('mixer', 'Master cue (headphones)', 'mixer.master_cue', None, 'serato p3 #6', 'monitor the master in the headphones', icon='headphones',
           corner_mark=False, cap_color='#363636')
key_button('mixer', 'Channel 1 cue / tap', 'mixer.cue_1', None, 'serato p4 #17', 'monitor channel 1 in the headphones', 'tap tempo', icon='headphones',
           corner_mark=False, cap_color='#363636')
key_button('mixer', 'Channel 2 cue / tap', 'mixer.cue_2', None, 'serato p4 #17', 'monitor channel 2 in the headphones', 'tap tempo', icon='headphones',
           corner_mark=False, cap_color='#363636')
key_button('mixer', 'Beatmatch guide', 'mixer.beatmatch_guide', '\u25e2   \u25e3', 'serato p4 #19', 'turn the beat-align and tempo guides on or off',
           corner_mark=False, cap_color='#363636', light='#ff2a2a', sub='beatmatch guide')
key_button('mixer', 'FX beat \u2013', 'mixer.fx_minus', '\u2013', 'serato p3 #4', 'halve the effect beat length', corner_mark=False, cap_color='#2e2e2e')
key_button('mixer', 'FX beat +', 'mixer.fx_plus', '+', 'serato p3 #4', 'double the effect beat length', corner_mark=False, cap_color='#2e2e2e')
for g in (1, 2):
    for i in (1, 2, 3):
        key_button('mixer', 'FX %d slot %d' % (g, i), 'mixer.fx%d_%d' % (g, i), str(i), 'serato p3 #4', 'select effect %d for FX unit %d' % (i, g),
                   corner_mark=False, cap_color='#2e2e2e', extra={'lit_bar': {'w': 4.4, 'd': 0.7, 'dy': 2.6, 'color': '#f2f2f2',
                                                                             'note': 'white lit bar under the digit (photo)'}})

# FX paddles in their wells
for i, key in ((1, 'mixer.fx_paddle_1'), (2, 'mixer.fx_paddle_2')):
    e = m(key)
    add({'id': key, 'section': 'mixer', 'type': 'paddle_lever', 'name': 'FX paddle %d (hold / off / on)' % i, 'manual_ref': 'serato p3 #4',
         'x': r2(e['x']), 'y': r2(e['y']), 'w': 19.0, 'd': 20.0, 'h': 8.0, 'cap': {'color': '#5e5e5e', 'ridges': 3},
         'positions': 3, 'label': 'hold', 'label_gap_mm': 1.6, 'sublabel': 'on', 'sublabel_gap_mm': 1.4, 'legend_mm': 1.6,
         'function': 'push away: latch the effect on; pull toward you: momentary (hold); centre: off',
         'conf': {'pos': 'photo', 'size': 'est', 'h': 'est', 'tol_mm': {'pos': 0.6, 'size': 2.0, 'h': 3.0}}}, None)
    wells.append({'id': key + '_well', 'rect': [r2(x) for x in e['rect']], 'r': 2.0})
    pr({'id': key + '_frame', 'kind': 'printed_fill', 'rect': [r2(e['rect'][0] - 0.9), r2(e['rect'][1] - 0.9), r2(e['rect'][2] + 0.9), r2(e['rect'][3] + 0.9)],
        'r': 2.6, 'color': '#3a3a3a', 'note': 'grey frame round the paddle well'})

# curve switch
e = m('mixer.xf_curve')
add({'id': 'mixer.xf_curve', 'section': 'mixer', 'type': 'switch', 'name': 'Crossfader curve (mix / scratch / off)', 'manual_ref': 'serato p4 #21',
     'x': r2(e['x']), 'y': r2(e['y']), 'w': 7.0, 'd': 12.0, 'h': 4.0, 'rotation_deg': 90, 'shape': 'slide', 'positions': 3, 'position': 1,
     'style': 'slide_3pos', 'function': 'crossfader curve: mix, scratch or off (left to right)',
     'conf': {'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.6, 'size': 0.8, 'h': 1.5}}}, None)
for k, dxx in enumerate((-3.8, 0.0, 3.8)):
    pr({'id': 'mixer.curve_icon_%d' % (k + 1), 'kind': 'printed_icon', 'rect': [r2(e['x'] + dxx - 1.2), 225.9, r2(e['x'] + dxx + 1.2), 227.7], 'color': '#d0d0d0',
        'note': 'curve icons above the switch (drawn as small frames)'})

# faders
for ch in (1, 2):
    s, c_, sc = m('mixer.channel_fader_%d_slot' % ch), m('mixer.channel_fader_%d_cap' % ch), m('mixer.channel_fader_%d_scale' % ch)
    add({'id': 'mixer.channel_fader_%d' % ch, 'section': 'mixer', 'type': 'channel_fader', 'name': 'Channel %d fader' % ch, 'manual_ref': 'serato p4 #18',
         'x': r2(s['x']), 'y': r2(c_['y']), 'slot': {'x': r2(s['x']), 'y0': r2(s['rect'][1]), 'y1': r2(s['rect'][3]), 'w': 1.9},
         'travel_mm': v(r2(s['d'] - 4.0), 'est', TOPIMG, 'slot length minus about 4 mm; no published travel'),
         'cap': {'w': r2(c_['w']), 'd': r2(c_['d']), 'h': 11.0, 'color': '#3b3c3e', 'finish': 'wide grey cap with a chrome-look top and white index line'},
         'scale': {'x0': r2(sc['rect'][0]), 'x1': r2(sc['rect'][2]), 'y0': r2(sc['rect'][1]), 'y1': r2(sc['rect'][3]), 'ticks': 9, 'color': '#d9d9d9'},
         'h': 11.0, 'shape': 'slot', 'style': 'channel_short', 'orientation': 'vertical', 'function': 'channel volume', 'shift_fn': 'fader start',
         'notes': 'tick scale %.1f mm; the render shows the caps at about the 8th of 9 ticks' % sc['d'],
         'conf': {'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.5, 'size': 0.8, 'h': 2.0}}}, None)
s, c_, sc = m('mixer.crossfader_slot'), m('mixer.crossfader_cap'), m('mixer.crossfader_scale')
xc = (sc['rect'][0] + sc['rect'][2]) / 2; half = s['rect'][2] - xc
add({'id': 'mixer.crossfader', 'section': 'mixer', 'type': 'crossfader', 'name': 'Crossfader', 'manual_ref': 'serato p4 #20',
     'x': r2(c_['x']), 'y': r2(s['y']), 'slot': {'y': r2(s['y']), 'x0': r2(xc - half), 'x1': r2(s['rect'][2]), 'w': 1.9},
     'travel_mm': v(r2(2 * half - 4.0), 'est', TOPIMG, 'slot length minus about 4 mm'),
     'cap': {'w': r2(c_['w']), 'd': r2(c_['d']), 'h': 11.0, 'color': '#3b3c3e', 'finish': 'grey cap, white index line'},
     'scale': {'x0': r2(sc['rect'][0]), 'x1': r2(sc['rect'][2]), 'y0': r2(sc['rect'][1]), 'y1': r2(sc['rect'][3]), 'ticks': 9, 'color': '#d9d9d9'},
     'h': 11.0, 'shape': 'slot', 'style': 'crossfader_short', 'orientation': 'horizontal', 'function': 'blend deck 1 and deck 2', 'shift_fn': 'crossfader start',
     'notes': 'the cap is at the far left in the maker render and is placed there; the slot is symmetric about the mixer centre %.2f' % xc,
     'conf': {'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.6, 'size': 0.8, 'h': 2.0}}}, None)

# ------------------------------------------------------------------------------------------------ mixer prints
def txt(id_, x, y, t, size=1.8, color='#e4e4e4', w=None, align=None):
    w = w or max(4.0, len(t) * size * 0.75)
    p = {'id': id_, 'kind': 'printed_text', 'rect': [r2(x - w / 2), r2(y - size * 0.8), r2(x + w / 2), r2(y + size * 0.8)], 'text': t, 'color': color, 'text_size': size}
    if align: p['align'] = align
    return pr(p)
txt('mixer.mic_title', 272.3, 14.9, 'MIC', 2.0)
pr({'id': 'mixer.mic_hatch', 'kind': 'printed_pattern', 'rect': [258.5, 13.3, 267.6, 16.5], 'step_mm': 0.9, 'dot_mm': 0.4, 'color': '#c8c8c8'})
txt('mixer.master_title', 381.4, 14.9, 'MASTER', 2.0)
pr({'id': 'mixer.master_hatch', 'kind': 'printed_pattern', 'rect': [388.6, 13.3, 393.6, 16.5], 'step_mm': 0.9, 'dot_mm': 0.4, 'color': '#c8c8c8'})
txt('mixer.phones_title', 270.6, 69.7, 'HEADPHONES', 1.9)
pr({'id': 'mixer.phones_hatch_l', 'kind': 'printed_pattern', 'rect': [258.0, 68.1, 260.5, 71.3], 'step_mm': 0.9, 'dot_mm': 0.4, 'color': '#c8c8c8'})
pr({'id': 'mixer.phones_hatch_r', 'kind': 'printed_pattern', 'rect': [280.8, 68.1, 283.4, 71.3], 'step_mm': 0.9, 'dot_mm': 0.4, 'color': '#c8c8c8'})
pr({'id': 'mixer.phones_line', 'kind': 'printed_line', 'rect': [258.5, 64.7, 282.6, 65.05], 'color': '#c8c8c8'})
for xx in (285.3, 366.4):
    pr({'id': 'mixer.column_line_%d' % round(xx), 'kind': 'printed_line', 'rect': [r2(xx - 0.2), 3.6, r2(xx + 0.2), 154.0], 'color': '#bdbdbd',
        'note': 'thin printed line between the mic/headphone, channel and master columns'})
cm = m('mixer.cue_mix'); pv = m('mixer.phones_vol')
txt('mixer.cue_text', cm['x'] - 6.2, cm['y'] + 9.4, 'cue', 1.7)
txt('mixer.mix_text', cm['x'] + 6.2, cm['y'] + 9.4, 'mix', 1.7)
pr({'id': 'mixer.cue_mix_icon', 'kind': 'printed_icon', 'rect': [r2(cm['x'] - 1.6), r2(cm['y'] + 7.8), r2(cm['x'] + 1.6), r2(cm['y'] + 11.0)], 'icon': 'headphones', 'color': '#e4e4e4'})
pr({'id': 'mixer.vol_icon', 'kind': 'printed_icon', 'rect': [r2(pv['x'] - 4.6), r2(pv['y'] + 7.8), r2(pv['x'] - 1.4), r2(pv['y'] + 11.0)], 'icon': 'headphones', 'color': '#e4e4e4'})
txt('mixer.vol_text', pv['x'] + 2.2, pv['y'] + 9.4, 'vol', 1.7)
v1, v2 = m('mixer.vu_1'), m('mixer.vu_2')
for i, t in enumerate(['clip', '6', '3', '0', '-3', '-6', '-9', '-12', '-24']):
    txt('mixer.vu_scale_%d' % i, (v1['x'] + v2['x']) / 2, (v1['y'][i] + v2['y'][i]) / 2, t, 1.6, w=7.0)
ml, mr = m('mixer.master_vu_l'), m('mixer.master_vu_r')
for i, t in enumerate(['clip', '6', '0', '-6', '-12']):
    txt('mixer.master_scale_%d' % i, (ml['x'] + mr['x']) / 2, (ml['y'][i] + mr['y'][i]) / 2, t, 1.6, w=7.0)
for g, (xl, xt, xr) in ((1, (288.5, 305.5, 323.8)), (2, (329.2, 346.5, 364.5))):
    txt('mixer.fx%d_text' % g, xt, 190.6, 'fx%d' % g, 1.7, w=5.0)
    pr({'id': 'mixer.fx%d_line_l' % g, 'kind': 'printed_line', 'rect': [xl, 190.45, r2(xt - 3.1), 190.8], 'color': '#bdbdbd'})
    pr({'id': 'mixer.fx%d_line_r' % g, 'kind': 'printed_line', 'rect': [r2(xt + 3.1), 190.45, xr, 190.8], 'color': '#bdbdbd'})
for i, (sx_, sy_) in enumerate([(262.07, 6.73), (389.95, 6.73), (262.07, 149.25), (389.95, 149.25), (262.4, 198.24), (390.3, 198.24), (262.4, 308.26), (390.3, 308.26)]):
    pr({'id': 'mixer.screw_%d' % (i + 1), 'kind': 'recess_ring', 'centre': [sx_, sy_], 'r0': 0.9, 'r1': 1.9, 'color': '#0a0a0a',
        'note': 'black plate screw (photo)'})
pr({'id': 'mixer.maker_logo', 'kind': 'brand_mark', 'rect': [310.7, 247.6, 341.9, 266.3], 'note': 'maker logo between the channel faders; leave blank'})
pr({'id': 'mixer.software_logo_1', 'kind': 'brand_mark', 'rect': [278.6, 291.2, 298.3, 297.5], 'note': 'software partner logo left of the crossfader; leave blank'})
pr({'id': 'mixer.software_logo_2', 'kind': 'brand_mark', 'rect': [353.3, 291.2, 366.8, 296.4], 'note': 'software partner logo right of the crossfader; leave blank'})
for sec in ('deck_left', 'deck_right'):
    pr({'id': sec + '.record_logo', 'kind': 'brand_mark', 'centre': list(PLATTER_FIT[sec]), 'r': 40.0,
        'note': 'maker logo and slogan on the record label; the label is drawn plain'})

# body bands on the top face
pr({'id': 'body.rear_lip', 'kind': 'printed_fill', 'rect': [0, 0, W, 3.1], 'color': '#3a3a3a', 'note': 'rear edge of the shell seen from above (photo)'})
pr({'id': 'body.front_lip', 'kind': 'printed_fill', 'rect': [0, 314.2, W, D], 'color': '#1a1a1a', 'note': 'front edge of the shell'})
pr({'id': 'body.end_cap_l', 'kind': 'printed_fill', 'rect': [0, 0, 6.2, D], 'color': '#2a2a2a', 'note': 'end cap / carry handle edge'})
pr({'id': 'body.end_cap_r', 'kind': 'printed_fill', 'rect': [W - 6.2, 0, W, D], 'color': '#2a2a2a'})

# ------------------------------------------------------------------------------------------------ faces
FC = {'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 1.0, 'size': 1.0}}
front_ctrls = [
    {'id': 'front.phones_6_35', 'name': 'Headphones 6.35 mm (1/4 in) stereo jack', 'type': 'socket', 'surface': 'front', 'manual_ref': 'serato p2 #7',
     'x': 373.3, 'z': 49.9, 'dia': 13.0, 'style': 'jack 6_35 nickel', 'protrude': 1.2, 'conf': FC, 'src': FRONTIMG,
     'note': 'x from the front render and the Thomann front photo (373.2); the manual drawing p44 puts it at 366.2'},
    {'id': 'front.phones_3_5', 'name': 'Headphones 3.5 mm (1/8 in) stereo mini jack', 'type': 'socket', 'surface': 'front', 'manual_ref': 'serato p2 #7',
     'x': 390.9, 'z': 49.9, 'dia': 6.0, 'style': 'jack 3_5 mini', 'protrude': 0.8, 'conf': FC, 'src': FRONTIMG},
]
front_prints = [
    {'id': 'front.base', 'kind': 'printed_box', 'rect_xz': [BASE_X0, FOOT, BASE_X1, r2(FOOT + BASE_H)], 'color': '#252525',
     'note': 'lower base box (lighter than the shell band in the renders); it is 16 mm shorter at each end'},
    {'id': 'front.base_top_shadow', 'kind': 'printed_line', 'rect_xz': [BASE_X0, r2(FOOT + BASE_H - 0.6), BASE_X1, r2(FOOT + BASE_H)], 'color': '#080808'},
    {'id': 'front.mixer_block', 'kind': 'printed_box', 'rect_xz': [256.1, r2(FOOT + BASE_H), 396.2, TOP], 'color': '#151515',
     'note': 'front of the mixer module, between the deck modules'},
    {'id': 'front.seam_l', 'kind': 'printed_line', 'rect_xz': [255.8, r2(FOOT + BASE_H), 256.4, TOP], 'color': '#030303'},
    {'id': 'front.seam_r', 'kind': 'printed_line', 'rect_xz': [395.9, r2(FOOT + BASE_H), 396.5, TOP], 'color': '#030303'},
    {'id': 'front.top_edge', 'kind': 'printed_line', 'rect_xz': [0, r2(TOP - 0.8), W, TOP], 'color': '#2c2c2c', 'note': 'top plate edge'},
    {'id': 'front.jack_panel', 'kind': 'recess', 'rect_xz': [362.8, 36.6, 400.4, r2(FOOT + BASE_H - 0.3)], 'r': 1.5, 'color': '#141414',
     'note': 'dark recessed panel holding the two headphone jacks'},
    {'id': 'front.phones_text', 'kind': 'printed_text', 'x': 371.3, 'z': 69.4, 'text': 'headphones out', 'size': 1.5, 'color': '#cfcfcf'},
    {'id': 'front.maker_logo', 'kind': 'brand_mark', 'rect_xz': [300.2, 70.0, 345.5, 90.5], 'note': 'maker logo on the mixer front; leave blank'},
]
RC = {'pos': 'photo', 'size': 'drw', 'tol_mm': {'pos': 1.0, 'size': 1.0}}
def rear(id_, name, xrv, z, extra):
    c = {'id': id_, 'name': name, 'surface': 'rear', 'x': r2(W - xrv), 'x_rear_view': xrv, 'z': z, 'conf': RC, 'src': BACKIMG}
    c.update(extra); return c
rear_ctrls = [
    rear('rear.lock_slot', 'Security slot (keyhole)', 35.6, 52.9, {'type': 'socket', 'style': 'kensington', 'w': 15.0, 'hgt': 5.5,
         'note': 'keyhole-shaped slot on the base; render x 35.6, manual drawing 29.7 (the drawing puts the whole base end 4 mm further out)'}),
    rear('rear.xlr_out_r', 'Master out right (XLR male)', 274.3, 51.8, {'type': 'socket', 'style': 'xlr_male', 'dia': 21.0, 'flange': {'w': 25.6, 'hgt': 25.6},
         'manual_ref': 'serato p2 #1', 'label': None}),
    rear('rear.xlr_out_l', 'Master out left (XLR male)', 304.1, 51.8, {'type': 'socket', 'style': 'xlr_male', 'dia': 21.0, 'manual_ref': 'serato p2 #1'}),
    rear('rear.rca_out_r', 'Master out right (RCA, red)', 336.4, 50.8, {'type': 'socket', 'style': 'rca_red', 'dia': 9.0, 'protrude': 2.0, 'manual_ref': 'serato p2 #2'}),
    rear('rear.rca_out_l', 'Master out left (RCA, white)', 351.4, 50.8, {'type': 'socket', 'style': 'rca_white', 'dia': 9.0, 'protrude': 2.0, 'manual_ref': 'serato p2 #2'}),
    rear('rear.mic_in', 'Mic in (6.35 mm balanced jack)', 377.5, 51.8, {'type': 'socket', 'style': 'jack 6_35 nickel', 'dia': 12.0, 'manual_ref': 'serato p2 #3'}),
    rear('rear.usb', 'USB-B (to computer)', 415.4, 50.4, {'type': 'socket', 'style': 'usb_b', 'opening': {'w': 8.5, 'hgt': 7.8}, 'manual_ref': 'serato p2 #4'}),
    rear('rear.power', 'Power on/off (push button)', 453.0, 49.7, {'type': 'button', 'style': 'rubber', 'w': 14.0, 'd': 10.5, 'protrude': 1.2, 'corner_r': 0.8,
         'manual_ref': 'serato p2 #5'}),
    rear('rear.dc_in', 'DC in 18.5 V 2.5 A (centre positive)', 484.6, 50.4, {'type': 'socket', 'style': 'dc', 'dia': 7.8, 'manual_ref': 'serato p2 #6'}),
]
BT = r2(FOOT + BASE_H)
rear_prints = [
    {'id': 'rear.base', 'kind': 'printed_box', 'rect_xz': [BASE_X0, FOOT, BASE_X1, BT], 'color': '#252525', 'note': 'lower base box'},
    {'id': 'rear.base_top_shadow', 'kind': 'printed_line', 'rect_xz': [BASE_X0, r2(BT - 0.6), BASE_X1, BT], 'color': '#080808'},
    {'id': 'rear.mixer_block', 'kind': 'printed_box', 'rect_xz_rear_view': [255.6, FOOT, 395.6, TOP], 'color': '#161616',
     'note': 'rear of the mixer module: one block from the bottom of the base to the top'},
    {'id': 'rear.module_seams', 'kind': 'printed_lines', 'x_rear_view': [255.6, 395.6], 'z': [FOOT, TOP], 'color': '#030303'},
    {'id': 'rear.top_edge', 'kind': 'printed_line', 'rect_xz_rear_view': [0, r2(TOP - 0.8), W, TOP], 'color': '#2c2c2c'},
    {'id': 'rear.io_panel_r', 'kind': 'recess', 'rect_xz_rear_view': [397.5, 37.5, 505.0, r2(BT - 1.0)], 'r': 2.0, 'color': '#202020',
     'note': 'shallow recessed I/O area in the right deck base (photo)'},
    {'id': 'rear.rca_plate', 'kind': 'printed_box', 'rect_xz_rear_view': [324.5, 39.3, 362.3, 62.3], 'r': 9.0, 'color': '#121212', 'note': 'raised oval RCA plate'},
    {'id': 'rear.power_frame', 'kind': 'recess', 'rect_xz_rear_view': [443.3, 42.0, 462.7, 57.3], 'r': 1.0, 'color': '#0e0e0e'},
    {'id': 'rear.usb_frame', 'kind': 'recess', 'rect_xz_rear_view': [408.8, 44.5, 422.1, 56.4], 'r': 1.0, 'color': '#0e0e0e'},
    {'id': 'rear.dc_frame', 'kind': 'recess', 'rect_xz_rear_view': [480.0, 45.3, 489.2, 55.5], 'r': 0.8, 'color': '#0e0e0e'},
    {'id': 'rear.lbl_xlr', 'kind': 'printed_text', 'x_rear_view': 289.2, 'x': r2(W - 289.2), 'z': 71.6, 'text': 'XLR master out', 'size': 1.6, 'color': '#d0d0d0'},
    {'id': 'rear.lbl_xlr2', 'kind': 'printed_text', 'x_rear_view': 289.2, 'x': r2(W - 289.2), 'z': 68.9, 'text': '(right/left)', 'size': 1.3, 'color': '#d0d0d0'},
    {'id': 'rear.lbl_rca', 'kind': 'printed_text', 'x_rear_view': 343.9, 'x': r2(W - 343.9), 'z': 71.6, 'text': 'RCA master out', 'size': 1.6, 'color': '#d0d0d0'},
    {'id': 'rear.lbl_rca2', 'kind': 'printed_text', 'x_rear_view': 343.9, 'x': r2(W - 343.9), 'z': 68.9, 'text': '(right/left)', 'size': 1.3, 'color': '#d0d0d0'},
    {'id': 'rear.lbl_mic', 'kind': 'printed_text', 'x_rear_view': 377.5, 'x': r2(W - 377.5), 'z': 71.0, 'text': 'mic in', 'size': 1.6, 'color': '#d0d0d0'},
    {'id': 'rear.lbl_usb', 'kind': 'printed_text', 'x_rear_view': 415.4, 'x': r2(W - 415.4), 'z': 71.0, 'text': 'usb', 'size': 1.6, 'color': '#d0d0d0'},
    {'id': 'rear.lbl_power', 'kind': 'printed_text', 'x_rear_view': 453.0, 'x': r2(W - 453.0), 'z': 71.0, 'text': 'power', 'size': 1.6, 'color': '#d0d0d0'},
    {'id': 'rear.lbl_dc', 'kind': 'printed_text', 'x_rear_view': 484.6, 'x': r2(W - 484.6), 'z': 71.6, 'text': 'dc in \u2296-\u25cf-\u2295', 'size': 1.6, 'color': '#d0d0d0'},
    {'id': 'rear.lbl_dc2', 'kind': 'printed_text', 'x_rear_view': 484.6, 'x': r2(W - 484.6), 'z': 68.9, 'text': '18.5V - 2.5A', 'size': 1.3, 'color': '#d0d0d0'},
    {'id': 'rear.dividers', 'kind': 'printed_lines', 'x_rear_view': [366.4, 434.8], 'z': [67.6, 73.4], 'color': '#bdbdbd'},
    {'id': 'rear.logo_software_1', 'kind': 'brand_mark', 'rect_xz_rear_view': [53.3, 73.9, 89.5, 85.4], 'note': 'software logo; leave blank'},
    {'id': 'rear.logo_software_2', 'kind': 'brand_mark', 'rect_xz_rear_view': [177.7, 74.5, 213.4, 84.5], 'note': 'software logo; leave blank'},
    {'id': 'rear.logo_maker', 'kind': 'brand_mark', 'rect_xz_rear_view': [517.0, 66.5, 553.9, 87.5], 'note': 'maker logo; leave blank'},
]

# ------------------------------------------------------------------------------------------------ sources
ref_files, ref_links = [], []
for e in SRC:
    e2 = dict(e)
    if e2.get('file'):
        e2['file'] = 'raw/' + e2['file']; ref_files.append(e2)
    else:
        e2.pop('file', None); ref_links.append(e2)
ref_links.append({'url': 'device-dossiers/rane-one-mkii/model/extra.js', 'kind': 'technique', 'owner': 'this project',
                  'notes': 'platter builder adapted for model/extra.js (strobe band, record, spindle)'})

# ------------------------------------------------------------------------------------------------ dossier
dossier = {
    'schema_version': '1.1',
    'id': 'djcontrol-inpulse-t7',
    'generated': datetime.date(2026, 12, 18).isoformat(),
    'identity': {
        'brand': 'Hercules', 'model': 'DJControl Inpulse T7', 'maker': 'Hercules (Guillemot Corporation)', 'category': 'controller',
        'decks': 2, 'mixer_channels': 2,
        'year_released': v(2023, '3p', DTR, 'unveiled at NAMM 13 April 2023, pre-orders 21 June, worldwide availability 12 September 2023; Digital DJ Tips: "Launched: June 2023"; Thomann: "Available since September 2023"'),
        'item_no': {'thomann': v('566514', '3p', THOMANN), 'upc': v('663296423566', '3p', HOL), 'mpn': v('AMS-DJC-INPULSE-T7', '3p', HOL)},
        'naming': 'Show as "in the style of a 2-channel DJ controller with motorised platters"; never as the maker\'s or as affiliated.',
        'sibling': 'DJControl Inpulse 500 (same maker; dossier device-dossiers/inpulse-500): the fold-out feet come from it (Digital DJ Tips)',
        'variants': [
            {'name': 'Limited-Edition White', 'year': v(None, '3p', GC, 'Guitar Center listing, sold out; no date on the page'),
             'differences': {'v': ['white top plates, shell and base', 'white replica records', 'FX strip and some panels stay dark', 'extra print under the model name',
                                   'octagon plate drawn as an outline', 'same controls, size (25.7 x 13.8 x 3.5 in) and weight (11 lb)'],
                             'c': 'photo', 'src': 'raw/photos-retailer/guitarcenter_white_M18188000000001-00-2000x2000.jpg'},
             'price': v('$749.99', '3p', GC), 'files': 'raw/photos-retailer/guitarcenter_white_*.jpg, raw/pages/guitarcenter_t7_white_limited.txt',
             'note': 'same chassis; colours only'},
            {'name': 'Premium Edition', 'year': v(2023, '3p', DTR, '"sold alongside it"'),
             'differences': {'v': ['Premium Fader Module with double-rail faders', 'two scratch slipmats', 'travel bag', 'gold accents'], 'c': '3p', 'src': DTR},
             'price': v('\u00a3549', '3p', THOMANN, 'Thomann UK related-item listing'),
             'files': 'none (separate Thomann page not fetched)', 'note': 'same chassis; the fader module is also sold alone (Thomann \u00a364)'},
        ],
    },
    'coordinate_system': {
        'units': 'mm',
        'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ. A control\'s x,y is its centre.',
        'front': 'x as on top (from the unit\'s left); z up from the desk.',
        'rear': 'x in the same unit frame as the top (so the rear view is mirrored); x_rear_view is the distance from the viewer\'s left when looking at the back; z up from the desk.',
        'left_panel': 'the left end face: y as on top (from the rear edge), z up from the desk',
        'right_panel': 'the right end face: y as on top (from the rear edge), z up from the desk',
        'heights': 'h is height above the top face; the top face is %.1f mm above the desk with the legs folded out (%.1f mm legs + %.1f mm base + %.1f mm shell band).' % (TOP, FOOT, BASE_H, BAND_H),
        'note': 'No vector drawing exists (manual p14 and Serato guide p3 are rasters). The top was measured on the Serato straight top render (1800 x 1200), scaled so the body width 1570.45 px = the published 652 mm (2.4087 px/mm); parts that stand above the plate were moved toward the image centre for perspective (camera about 1200 mm above). Front and rear on the Serato front/back renders (2.437 px/mm).',
    },
    'confidence_tags': {'pub': 'published by the maker', '3p': 'third party (retailer, review), in the saved page text', 'drw': 'measured on the maker\'s drawing',
                        'photo': 'measured or read on a photo or render', 'est': 'estimated', 'mem': 'from memory, not checked'},
    'body': {
        'published': {
            'width_mm': [v(652, '3p', THOMANN, '"Dimensions: 652 x 350 x 90 mm"'), v(652.8, '3p', GC, '25.7 in'), v(625, '3p', G4M, '"62.5 x 35 x 9 cm": likely a typo; the top render scales to 652 with every other check')],
            'depth_mm': [v(350, '3p', THOMANN), v(350.5, '3p', GC, '13.8 in')],
            'height_mm': [v(90, '3p', THOMANN), v(90, '3p', DTR, '"65.2 x 35 x 9 cm with the feet extended"'), v(89, '3p', DJH, '"3.5 in / 9 cm tall with its feet extended"'),
                          v(88.9, '3p', MAG, '"Height: 3.5 in (feet retracted)"')],
            'weight_kg': [v(5.0, '3p', THOMANN), v(4.99, '3p', GC, '11 lb'), v(4.99, '3p', MAG, '"exactly 11 pounds"')],
            'conflicts': [
                'Height: 90 mm / 3.5 in "with the feet extended" (Thomann, DJ Tech Reviews, DJ Hookup) vs 3.5 in "feet retracted" (Magnetic Mag). Measured: top face 93.1 mm above the desk with the legs out (front render, rear render, Thomann front photo), spindle tips about 121 mm. With the legs folded the body is about 60 mm and the spindle tip about 88 mm, so 90 mm fits "legs folded" better.',
                'Depth: 350 mm published vs 317.1 mm top face (top render scaled by the width; the underside photo aspect agrees). The published figure likely includes the rear sockets, front jacks and leg feet.',
                'Width: 652 mm (Thomann, DJ Tech Reviews 65.2 cm, Guitar Center 25.7 in) vs 62.5 cm (Gear4music US).',
                'Digital DJ Tips "Size: 31.9 x 16.1 x 6.3 in" is about the shipping box (not used).',
            ],
        },
        'measured': {
            'top_face_width_mm': v(652.0, '3p', THOMANN, 'the top render is scaled so the body equals this width'),
            'top_face_depth_mm': v(317.06, 'photo', TOPIMG, '763.7 px / 2.4087 px per mm; underside photo aspect 2.035 vs top 2.055 (within 1 %)'),
            'top_face_above_desk_mm': v(TOP, 'photo', FRONTIMG, 'legs %.1f + base %.1f + shell band %.1f (front and rear renders at 2.437 px/mm; manual rear drawing: band 26.9, base 33.9)' % (FOOT, BASE_H, BAND_H)),
            'shell_band_mm': v(BAND_H, 'photo', FRONTIMG, 'front render 27.1, manual rear drawing 26.9, Thomann front photo 28.6'),
            'base_height_mm': v(BASE_H, 'photo', BACKIMG, 'rear render 32.8, front render 32.0, Thomann photo 32.9, manual drawing 33.9'),
            'base_width_mm': v(BASE_X1 - BASE_X0, 'photo', FRONTIMG, 'front and rear renders 1507 px = 618-620 mm; the manual rear drawing gives about 627 mm'),
            'foot_height_mm': v(FOOT, 'photo', FRONTIMG, 'legs folded out: base bottom 33.3 mm above the desk (Thomann front photo 33.3, front render 32.8-33.6)'),
            'tallest_part_above_top_mm': v(28.0, 'photo', REARDRW, 'spindle tips (manual rear drawing p44, raster; front render agrees)'),
            'scale_checks': [
                'Tempo fader printed scale 99.2 mm vs published 100 mm (Thomann "100 mm pitch fader", DJ Hookup 10 cm): 0.8 % short.',
                'Pad pitch 27.5 mm (x) and 26.5 mm (y) on both decks; deck 2 pads sit 389.15 mm right of deck 1 (mean of 8 pads, spread 0.3 mm).',
                'Platter strobe band base 202.6 mm (top render ring fit) vs 202.6 mm on the manual rear drawing scaled by the body width.',
                'Record 177.8 mm (7 in, published) vs the smooth outer edge of the record at r = 89 mm on the render (perspective corrected): within 1 mm.',
                'Mixer module 140.1 mm wide, centre 326.15 = 652/2 + 0.15.',
                'Rear sockets: render vs manual drawing within 0.8 mm (XLR 274.3/273.5, mic 377.5/377.3, USB 415.4/415.3, DC 484.6/485.2).',
            ],
        },
        'silhouette_top': {'shape': 'rectangle', 'corner_radius_mm': v(2.0, 'photo', TOPIMG), 'outline_mm': [[0, 0], [W, 0], [W, D], [0, D]],
                           'extras': 'two-tier body: a black shell band carrying the top plates over a narrower grey base (16 mm shorter at each end: the overhang is the carry handle), on four fold-out legs'},
        'modules': [
            {'id': 'deck_left', 'rect': [6.2, 3.1, 256.1, 314.2], 'color': '#212121', 'note': 'brushed dark metal-look plate (upper), matt lower plate under the deck strip'},
            {'id': 'mixer_upper', 'rect': [256.1, 3.1, 396.2, 156.1], 'color': '#585858', 'note': 'grey brushed mixer plate (photo #5e5e5e-#696969 under studio light)'},
            {'id': 'mixer_fx', 'rect': [256.1, 156.1, 396.2, 193.5], 'color': '#4e4e4e', 'note': 'FX strip (lighter grey, photo #5c5c5c)'},
            {'id': 'mixer_lower', 'rect': [256.1, 193.5, 396.2, 314.2], 'color': '#272727', 'note': 'dark lower mixer plate: cue keys, faders'},
            {'id': 'deck_right', 'rect': [396.2, 3.1, 645.8, 314.2], 'color': '#212121', 'note': 'the right deck is the left deck moved 389.15 mm, not mirrored'},
        ],
        'seams': [
            {'x': 256.1, 'width_mm': 0.7, 'c': 'photo', 'note': 'deck / mixer module joint'},
            {'x': 396.2, 'width_mm': 0.7, 'c': 'photo'},
            {'y': 156.1, 'x0': 256.1, 'x1': 396.2, 'width_mm': 0.5, 'c': 'photo', 'note': 'FX strip edges'},
            {'y': 193.5, 'x0': 256.1, 'x1': 396.2, 'width_mm': 0.5, 'c': 'photo'},
        ],
        'end_caps': {'note': 'the shell band overhangs the base by 16 mm at each end (carry handles); each end face shows two screws near the rear and two near the front, one above the other (photo, Thomann 3/4); no I/O on the ends',
                     'screws_yz': [[8.0, 86.0], [8.0, 76.0], [309.0, 86.0], [309.0, 76.0]], 'c': 'photo', 'src': 'raw/photos-retailer/thomann_566514_18451962_800.jpg'},
        'front_fascia': {'print': 'black shell band with the maker logo on the mixer front (brand_mark); grey base below with a recessed headphone panel',
                         'controls': ['front.phones_6_35', 'front.phones_3_5']},
        'feet': {'count': 4, 'shape': 'fold-out angled legs: a slanted strut with a chevron foot and a ribbed face; they fold flat into recesses under the base',
                 'size_mm': [18.0, 40.0], 'height_mm': v(FOOT, 'photo', FRONTIMG, 'base bottom above the desk with the legs out'),
                 'centres_mm': [{'x': 66.0, 'y': 52.0}, {'x': W - 66.0, 'y': 52.0}, {'x': 66.0, 'y': 265.0}, {'x': W - 66.0, 'y': 265.0}],
                 'leg_profile_xz': [[57.4, 0.0], [75.1, 0.0], [60.1, 19.1], [72.4, 25.2], [61.5, 32.7], [44.6, 33.3], [41.7, 30.6]],
                 'leg_profile_note': 'front view of the left legs: x from the unit\'s left end, z DOWN from the base bottom (0 = base bottom, 33.3 = desk); right legs mirrored',
                 'conf': {'pos': 'photo', 'tol_mm': {'pos': 5.0}}, 'src': FRONTIMG,
                 'note': 'x from the front render (leg top 57-75 mm, foot 42-72 mm from each end); y from the underside photo recesses (24-75 and 233-285 mm); legs fold under for a flat-on-the-desk position (Digital DJ Tips: "four fold-out feet")'},
        'underside': {'note': 'two leg recesses at each end, screws, a central label and a round foot; the base sits flat on the desk with the legs folded', 'c': 'photo',
                      'src': 'raw/photos-retailer/thomann_566514_18451972_800.jpg'},
        'side_insets': [],
        'top_plate_finish': 'deck plates dark brushed (horizontal brushing), matt black lower deck plates, grey brushed mixer plate, lighter grey FX strip; white and green legends',
        'engine': {'body_color': '#111111', 'face_color': '#111111', 'top_color': '#212121', 'legend_color': '#e4e4e4', 'legend_dim_color': '#d0d0d0',
                   'top_roughness': 0.55, 'top_metalness': 0.15, 'body_roughness': 0.55,
                   'base_color': '#232323', 'base_x0': BASE_X0, 'base_x1': BASE_X1, 'base_h': BASE_H, 'band_h': BAND_H,
                   'note': 'base_* and band_h are read by model/extra.js (two-tier body, legs)'},
    },
    'materials': [
        {'part': 'top plates', 'material': v('metal-look brushed plates (deck), plastic or aluminium not confirmed', 'est', None, 'Digital DJ Tips: "reather plasticky"; OnTheDex: "plastic chassis"'), 'finish': 'dark brushed', 'color': '#1b1b1b'},
        {'part': 'shell and base', 'material': v('plastic', '3p', DEX, '"Despite its plastic chassis, it feels robust"'), 'finish': 'black satin (shell), dark grey (base)', 'color': '#111111'},
        {'part': 'platters', 'material': v('metal', '3p', GC, '"motorized metal platters"; DJ Hookup "metal platter"'), 'finish': 'black band with white strobe triangles', 'color': '#1d1d1d'},
        {'part': 'records', 'material': v('replica vinyl, 7 in', '3p', THOMANN, '"a pair of 7" (17.8cm) replica vinyl records"'), 'finish': 'black, grey label', 'color': '#0c0c0c'},
        {'part': 'slipmats', 'material': v('felt', '3p', THOMANN, '"two felt slipmats"'), 'finish': 'black', 'color': '#161616'},
        {'part': 'knobs', 'material': v('plastic', 'est'), 'finish': 'black ribbed, white pointer; filter knobs with a metal-look skirt; autoloop knob chrome-look', 'color': '#18191b'},
        {'part': 'keys', 'material': v('rubber or plastic caps', 'est'), 'finish': 'dark grey caps with white printed legends; small white corner triangles mark Shift functions', 'color': '#2b2b2b'},
        {'part': 'pads', 'material': v('silicone, RGB backlit', 'est'), 'finish': 'translucent, colours by mode', 'color': '#3f8ff7'},
        {'part': 'legs', 'material': v('plastic', 'est'), 'finish': 'black, ribbed face', 'color': '#101010'},
    ],
    'specs': {
        'release': {'announced': v('2023-04-13 (NAMM)', '3p', DTR), 'availability': v('2023-09-12', '3p', DTR, 'pre-orders 21 June 2023'),
                    'thomann_since': v('September 2023', '3p', THOMANN)},
        'price': [v('$699 / \u20ac689 / \u00a3599 (launch)', '3p', DDJT), v('$700', '3p', TT), v('\u00a3419 (Thomann UK, Dec 2026)', '3p', THOMANN),
                  v('$699.99 sale / $849.99 regular', '3p', HOL), v('$849.99 sale / $1,099 regular', '3p', DJH), v('$749.99 White Limited Edition', '3p', GC)],
        'software': [v('Serato DJ Lite (unlocked), Serato DJ Pro (paid upgrade)', 'pub', GUIDE), v('DJUCED (included)', '3p', THOMANN), v('VirtualDJ (mapping, Pro licence)', '3p', 'raw/pages/virtualdj_inpulset7_setup.txt')],
        'decks': 2, 'channels': 2,
        'platters': {'v': '2 motorised metal platters, belt drive, 0 to 33 1/3 rpm in 0.1 s (45 rpm in Serato DJ Pro), touch detection, 7 in replica record on a felt slipmat held by the centre spindle',
                     'c': '3p', 'src': GC, 'note': 'belt drive: Thomann, DJ Tech Reviews, DJ TechTools, Digital DJ Tips; spindle 0.7 cm: DJ Hookup'},
        'pads': v('16 RGB pads (8 per deck), 8 modes: Hot Cue, Loop, Stems, Sampler; with Shift: Pitch Play, Loop Roll, Manual Loop, Scratch Bank (Serato)', 'pub', GUIDE),
        'faders': {'tempo': v('100 mm', '3p', THOMANN), 'channel': v('2 channel faders (length not published)', 'pub', GUIDE), 'crossfader': v('crossfader with curve switch mix / scratch / off', 'pub', GUIDE)},
        'mixer': v('per channel: gain, 3-band EQ, filter, 9-LED meter, cue; master volume with 2 x 5-LED meter and master cue; mic volume; headphone cue/mix and volume', 'pub', GUIDE),
        'fx': v('2 FX paddles (hold / on), 2 x 3 FX keys, depth knob, beat - / + keys', 'pub', GUIDE),
        'guides': v('Beatmatch Guide: tempo arrows by each tempo fader, beat-align arrows on each deck strip, green "tempo" and "beat align" text when matched', 'pub', GUIDE),
        'audio': {'interface': v('44.1 kHz / 24-bit', '3p', THOMANN), 'master_out': v('2 x XLR + 2 x RCA', '3p', THOMANN),
                  'phones': v('6.35 mm and 3.5 mm stereo jacks (front)', '3p', THOMANN), 'mic_in': v('6.35 mm balanced jack (rear)', '3p', THOMANN),
                  'levels': v('RCA 7 dBu at 1 kOhm, XLR 13 dBu, headphones 5 dBu at 32 Ohm (manual)', 'pub', MANUAL)},
        'power': {'adapter': v('external adapter A481-1852590D, 100-240 V in, 18.5 V DC 2.6 A, 47.9 W (manual table); the rear print says 18.5V - 2.5A', 'pub', MANUAL),
                  'switch': v('rear push button', 'pub', GUIDE)},
        'box_contents': v(['controller', '2 x 7 in replica records', '2 felt slipmats', 'braided USB cable', 'power adapter with removable cable', 'quick-start / manual', 'warranty leaflet'], 'pub', MANUAL),
        'feet': v('four fold-out feet lift the unit to turntable height', '3p', DDJT, 'Thomann: "same height as the classic Technics 1200 turntables"'),
    },
    'io': [
        {'panel': 'front', 'id': 'front.phones_6_35', 'type': 'jack_6_35', 'role': 'Headphones 6.35 mm stereo', 'count': 1},
        {'panel': 'front', 'id': 'front.phones_3_5', 'type': 'jack_3_5', 'role': 'Headphones 3.5 mm stereo', 'count': 1},
        {'panel': 'rear', 'id': 'rear.xlr_out_r', 'type': 'xlr_male', 'role': 'Master out right (balanced)', 'count': 1},
        {'panel': 'rear', 'id': 'rear.xlr_out_l', 'type': 'xlr_male', 'role': 'Master out left (balanced)', 'count': 1},
        {'panel': 'rear', 'id': 'rear.rca_out_r', 'type': 'rca_red', 'role': 'Master out right (unbalanced)', 'count': 1},
        {'panel': 'rear', 'id': 'rear.rca_out_l', 'type': 'rca_white', 'role': 'Master out left (unbalanced)', 'count': 1},
        {'panel': 'rear', 'id': 'rear.mic_in', 'type': 'jack_6_35', 'role': 'Microphone in (balanced)', 'count': 1},
        {'panel': 'rear', 'id': 'rear.usb', 'type': 'usb_b', 'role': 'USB to computer (MIDI + audio)', 'count': 1},
        {'panel': 'rear', 'id': 'rear.power', 'type': 'push_switch', 'role': 'Power on/off', 'count': 1},
        {'panel': 'rear', 'id': 'rear.dc_in', 'type': 'dc_barrel', 'role': 'DC in 18.5 V', 'count': 1},
        {'panel': 'rear', 'id': 'rear.lock_slot', 'type': 'security_slot', 'role': 'Security slot (keyhole)', 'count': 1},
    ],
    'top_panel': {'size_mm': [W, D], 'controls': ctrls, 'panels_and_prints': prints, 'wells': wells,
                  'print_source': 'legends and panels are drawn by the engine and model/extra.js from these records; brand_mark zones are left blank'},
    'left_panel': {'size_mm': [D, TOP], 'controls': [], 'prints': [],
                   'note': 'black end of the shell band (two screws near the front, drawn by model/extra.js) over the shorter base end; no I/O',
                   'src': 'raw/photos-retailer/thomann_566514_18451962_800.jpg'},
    'right_panel': {'size_mm': [D, TOP], 'controls': [], 'prints': [],
                    'note': 'same as the left end (maker top-left 3/4 render)', 'src': 'raw/photos-official/serato_t7-gallery-top-left-angle-xl.jpg'},
    'front_panel': {'controls': front_ctrls, 'prints': front_prints, 'src': FRONTIMG},
    'rear_panel': {'controls': rear_ctrls, 'prints': rear_prints, 'src': BACKIMG},
    'internals': {
        'known': ['Two belt-driven platter motors (Thomann, DJ Tech Reviews, DJ TechTools); belts are user-replaceable and adjustable (DJ TechTools); replacement belts from maker support (DJ Tech Reviews).',
                  'Touch detection on the record (DJ Tech Reviews, Guitar Center).',
                  'USB audio interface 44.1 kHz / 24-bit with 2 stereo outputs (master, headphones) (Thomann).',
                  'External 18.5 V DC adapter (manual).'],
        'not_known': ['board layout and chip set (no teardown, no FCC filing: the unit has no radio)', 'motor type and belt size', 'fader parts and travel', 'what is under the octagon plate'],
        'src': [THOMANN, DTR, TT],
    },
    'models_3d': {'exact': None, 'nearest': [], 'searched': ['Sketchfab API and site search', 'GrabCAD', 'Thingiverse', 'CGTrader (403)', 'TurboSquid (403)', 'Printables (challenge)'],
                  'technique_refs': 'device-dossiers/rane-one-mkii/model/extra.js (platter); /mnt/project-files/gear-builder/refs3d/TECHNIQUES.md'},
    'reference_files': ref_files,
    'reference_links': ref_links,
    'gaps': [
        'No vector drawing of any face: top, front and rear are measured on maker renders (tag photo), heights partly on the manual\'s raster rear drawing.',
        'No published depth of the top face, base or leg geometry: legs are traced from the front render (about 5 mm).',
        'Channel fader and crossfader travel are not published (slot lengths measured, travel estimated).',
        'Key and knob heights are estimates checked against the front and rear renders.',
        'No straight left/right end views or underside view from the maker; ends from the maker 3/4 render and a retailer photo.',
        'No teardown or service information; internals are function-level only.',
        'Strobe triangle counts (120/130/140) come from an FFT along each row on one render.',
        'Function of the raised octagon plates is not documented.',
        'Pad numbers, the small key corner triangles and the knob dot scales are drawn by model/extra.js from these records.',
    ],
}

out = os.path.join(DEV, 'dossier.json')
json.dump(dossier, open(out, 'w'), indent=1, ensure_ascii=False)
print('controls', len(ctrls), 'prints', len(prints), 'front', len(front_ctrls), 'rear', len(rear_ctrls), 'TOP', TOP)
