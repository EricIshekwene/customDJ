"""Build dossier.json for xone-96 from the measured values (W&D vector drawing, maker renders, saved page text).
usage: python3 -I tools/build_dossier.py   (writes ../dossier.json; reads work/knob_angles.json when present)
All top positions are in mm from the rear-left corner of the top face (x right, y toward the DJ); they were
measured on raw/manuals/XONE_96-WEIGHTS-AND-DIMS.pdf p1 (tools/wd_circles.py, wd_paths.py, wd_vents.py)."""
import json, os, math, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
W, D = 336.0, 390.0
TOP_Z = 91.94
WD = 'raw/manuals/XONE_96-WEIGHTS-AND-DIMS.pdf#page=1'
UG = 'raw/manuals/wayback_AP11645_2_XONE_96_USER_GUIDE.pdf'
UGT = 'raw/pages/ah-support_43053562464017_Xone-96-User-Guide.txt'
RENDER = 'raw/diagrams/extracted_userguide-TopPanelOverview-svg_embedded_0.jpg'
REAR_RENDER = 'raw/diagrams/extracted_userguide-RearPanelOverview-svg_embedded_0.jpg'
AHP = 'raw/pages/wayback_ah-ahproducts-xone96_20180614.txt'
ABI3 = 'raw/internals/wayback_AH-M0830_W_X96_BSRR_ABI3.pdf'
ABI2 = 'raw/internals/wayback_AH-M0829_W_X96_REAR_ABI2.pdf'
LOWFRONT = 'raw/photos-official/96-Low-Front-2800.jpg'

ANG = {}
p = os.path.join(ROOT, 'work', 'knob_angles.json')
if os.path.exists(p): ANG = json.load(open(p))


def conf(h='drw', pos='drw', size='drw', tp=0.3, ts=0.3, th=0.6):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}


def r2(v): return round(v, 2)


CH_X = [0, 35.05, 70.10, 105.15]   # channel pitch on the drawing (1-4); A to B is 35.05 too
controls = []


def add(c):
    c.setdefault('surface', 'top'); c.setdefault('src', WD)
    if c['id'] in ANG and c['type'] in ('knob', 'rotary_switch'): c['angle_deg'] = ANG[c['id']]
    controls.append(c); return c


# ---------------- knob families (sizes from the drawing; heights from the front and side elevations) ----------------
KN = {
    'small': dict(dia=11.0, skirt_dia=12.45, h=17.3),
    'medium': dict(dia=11.2, skirt_dia=14.0, h=17.0),
    'eq': dict(dia=12.68, skirt_dia=16.28, h=17.0),
    'big': dict(dia=14.11, skirt_dia=18.27, h=17.3),
    'low': dict(dia=11.2, skirt_dia=13.75, h=11.2),
}
KSTYLE = 'knob_pointer rubber'


def knob(id_, sec, name, x, y, fam, ref, func, scale=None, skirt=None, **kw):
    k = KN[fam]; c = {'id': id_, 'section': sec, 'type': 'knob', 'name': name, 'manual_ref': ref, 'x': r2(x), 'y': r2(y),
                      'dia': k['dia'], 'skirt_dia': skirt or k['skirt_dia'], 'h': k['h'], 'shape': 'round', 'style': KSTYLE,
                      'family': fam, 'function': func}
    if scale: c['scale'] = scale
    c.update(kw)
    c['conf'] = conf(h='drw', th=0.6); c['size_note'] = 'skirt from the drawing circle; grip diameter from the front and side elevations'
    return add(c)


def button(id_, sec, name, x, y, kind, ref, func, light=None, lit=False, **kw):
    if kind == 'big':
        c = {'dia': 13.0, 'hole_dia': 16.51, 'h': 2.5, 'style': 'round unlit', 'ring_light': {'inner_dia': 13.2, 'outer_dia': 16.2, 'color': light or '#3a3a3c', 'lit': lit, 'unlit_color': '#141416'}}
    elif kind == 'ring':
        c = {'dia': 11.94, 'hole_dia': 14.48, 'h': 3.5, 'style': 'round unlit', 'ring_light': {'inner_dia': 12.1, 'outer_dia': 14.2, 'color': '#3a3a3c', 'lit': False, 'unlit_color': '#141416'}}
    else:
        c = {'dia': 5.84, 'hole_dia': 6.6, 'h': 2.5, 'style': 'round unlit grey', 'cap_color': '#2a2a2c'}
    c.update({'id': id_, 'section': sec, 'type': 'button', 'name': name, 'manual_ref': ref, 'x': r2(x), 'y': r2(y), 'shape': 'round', 'function': func})
    if light: c['light'] = light
    c.update(kw); c['conf'] = conf(h='est', th=1.0)
    return add(c)


def led(id_, sec, name, x, y, color, lit, ref, func, dia=3.3, **kw):
    c = {'id': id_, 'section': sec, 'type': 'led_meter', 'name': name, 'manual_ref': ref, 'x': r2(x), 'y': r2(y), 'dia': dia,
         'leds': {'count': 1, 'dia': dia, 'pitch': 0, 'y0': r2(y), 'colors': [color], 'lit': 1 if lit else 0}, 'style': 'single_led', 'function': func}
    c.update(kw); c['conf'] = conf(h='est', th=0.5); return add(c)


def toggle(id_, sec, name, x, y, pos, positions, ref, func, **kw):
    c = {'id': id_, 'section': sec, 'type': 'switch', 'name': name, 'manual_ref': ref, 'x': r2(x), 'y': r2(y), 'w': 6.35, 'd': 6.35, 'h': 6.85,
         'shape': 'toggle', 'style': 'toggle bat', 'rotation_deg': -90, 'positions': positions,
         'position': {'left': 0, 'right': 1, 'centre': 'centre'}[pos], 'lever_side': pos,
         'note': 'three-position bat toggle thrown left / centre / right; rotation_deg -90 turns the engine lever so 0 leans left and 1 right; extra.js stands centre levers upright',
         'function': func}
    c.update(kw); c['conf'] = conf(h='drw', th=0.8); return add(c)


def meter(id_, sec, name, x, ys, labels, colors, lit, ref, func, columns=None):
    n = len(ys); pitch = (ys[-1] - ys[0]) / (n - 1)
    c = {'id': id_, 'section': sec, 'type': 'led_meter', 'name': name, 'manual_ref': ref, 'x': r2(x), 'y': r2((ys[0] + ys[-1]) / 2), 'orientation': 'vertical',
         'leds': {'count': n, 'pitch': round(pitch, 4), 'y0': r2(ys[0]), 'dia': 3.3, 'colors': colors, 'lit': lit}, 'labels': labels,
         'style': 'led_column', 'function': func}
    if columns: c['leds']['columns'] = columns
    c['conf'] = conf(h='est', th=0.5); c['lit_note'] = 'lit count as in the maker top render (powered look)'; return add(c)


GREEN, BLUE, RED, AMBER = '#45d445', '#2aa8ff', '#ff2a2a', '#ffb020'

# ---------------- input channels A and B ----------------
for i, L in enumerate('ab'):
    dx = 35.05 * i; sec = 'ch_' + L; U = L.upper()
    knob(f'{sec}.send1', sec, f'Channel {U} SEND 1', 30.09 + dx, 25.52, 'small', 'UG p.8', 'level to SND 1 (pre or post fader) and USB 9/10', scale={'ticks': 5}, scale_labels=['∞', '+6'])
    knob(f'{sec}.send2', sec, f'Channel {U} SEND 2', 30.04 + dx, 50.63, 'medium', 'UG p.8', 'post-fader level to SND 2 (and USB 11/12)', scale={'ticks': 5}, skirt=13.84, scale_labels=['∞', '+6'])
    button(f'{sec}.pre', sec, f'Channel {U} SEND 1 PRE', 26.54 + dx, 37.97, 'small', 'UG p.8', 'SEND 1 pre / post fader')
    add({'id': f'{sec}.input_select', 'section': sec, 'type': 'rotary_switch', 'name': f'Channel {U} input select', 'manual_ref': 'UG p.8',
         'x': r2(26.80 + dx), 'y': 73.27, 'dia': 11.43, 'skirt_dia': 11.43, 'h': 11.7, 'shape': 'chicken_head', 'style': 'chicken_head smooth no_pointer',
         'positions': ['USB 1', 'MIC ' + U, 'RTN ' + U, 'USB 2'], 'bar': {'len': 16.5, 'w': 5.6, 'h': 4.5, 'stripe_color': '#e0281e'},
         'function': 'source: USB 1 / MIC / RTN / USB 2 (sends MIDI note on/off)', 'conf': conf(h='drw', th=0.8)})
    led(f'{sec}.peak', sec, f'Channel {U} PK! LED', 14.86 + dx, 86.98, RED, False, 'UG p.8', 'peak warning')
    knob(f'{sec}.gain', sec, f'Channel {U} GAIN', 26.54 + dx, 96.63, 'small', 'UG p.8', 'input gain -inf to +10 dB', scale={'ticks': 5, 'centre_mark': True}, scale_labels=['∞', '+10'])
    knob(f'{sec}.eq_hi', sec, f'Channel {U} HI', 26.53 + dx, 117.46, 'big', 'UG p.8', 'HI 3 kHz, kill to +6 dB', scale={'ticks': 5, 'centre_mark': True}, scale_labels=['∞', '+6'])
    knob(f'{sec}.mid_freq', sec, f'Channel {U} parametric MID FREQ', 26.54 + dx, 143.11, 'medium', 'UG p.8', 'MID sweep 190 Hz to 2.75 kHz', scale={'ticks': 3}, skirt=14.22, scale_labels=['190Hz', '2.75k'])
    knob(f'{sec}.eq_mid', sec, f'Channel {U} MID', 26.53 + dx, 168.51, 'big', 'UG p.8', 'MID -24 to +10 dB', scale={'ticks': 5, 'centre_mark': True}, scale_labels=['-24', '+10'])
    knob(f'{sec}.eq_lo', sec, f'Channel {U} LO', 26.53 + dx, 194.16, 'big', 'UG p.8', 'LO 180 Hz, kill to +6 dB', scale={'ticks': 5, 'centre_mark': True}, scale_labels=['∞', '+6'])
    toggle(f'{sec}.filter_assign', sec, f'Channel {U} FILTER assign', 26.29 + dx, 210.41, 'centre', ['1', 'OFF', '2'], 'UG p.8', 'route to FILTER 1 / none / FILTER 2')
    button(f'{sec}.cue', sec, f'Channel {U} CUE', 28.06 + dx, 232.51, 'big', 'UG p.8', 'cue (red when on)', light=RED, lit=(L == 'a'))
    meter(f'{sec}.meter', sec, f'Channel {U} meter', 14.86 + dx, [260.44 + 5.524 * k for k in range(9)],
          ['+10', '+6', '+3', '0', '-3', '-6', '-10', '-15', '-20'], [RED, RED, BLUE, BLUE, GREEN, GREEN, GREEN, GREEN, GREEN], 0, 'UG p.8', '9-segment input meter')
    sx = 29.59 + dx
    add({'id': f'{sec}.fader', 'section': sec, 'type': 'channel_fader', 'name': f'Channel {U} fader', 'manual_ref': 'UG p.8', 'x': r2(sx), 'y': [276.0, 299.5][i],
         'orientation': 'vertical', 'slot': {'x': r2(sx), 'y0': 252.95, 'y1': 325.08, 'w': 3.81},
         'travel_mm': 60, 'travel_conf': {'c': 'pub', 'src': UG + '#page=36', 'note': '60 mm VCA faders (spec); the slot is 72.1 mm long on the drawing'},
         'cap': {'w': 11.43, 'd': 25.4, 'h': 15.7, 'color': '#151517', 'finish': 'black plastic, long cap with a white line'},
         'cap_position_note': 'drawing shows the cap at mid travel (y 289.0); the model uses the cap positions of the maker top render',
         'scale': {'x0': r2(21.0 + dx), 'x1': r2(24.2 + dx), 'y0': 256.6, 'y1': 321.2, 'ticks': 15, 'note': 'ticks on the left of the slot only; x1 = x0 + 3.2 makes the engine draw one-sided ticks'},
         'function': 'channel level (analogue fader, not MIDI)', 'conf': conf(h='est', th=2.0)})

# ---------------- input channels 1-4 ----------------
SEND_X = [136.00, 171.05, 206.10, 240.89]; EQX = [132.44, 167.49, 202.54, 237.59]; GX = [132.42, 167.46, 202.51, 237.56]
SELX = [132.70, 167.75, 202.80, 237.85]; LEDX = [120.76, 155.81, 190.86, 225.90]; FTX = [132.44, 167.24, 202.29, 237.33]
CUEX = [133.97, 169.02, 204.06, 239.11]; SLX = [135.62, 170.665, 205.585, 240.51]; SLW = [4.06, 4.07, 3.81, 4.06]
CUE_LIT = [False, False, False, True]; MLIT = [4, 7, 5, 4]
FILT_POS = ['left', 'left', 'right', 'right']
for n in range(4):
    sec = f'ch{n + 1}'; N = n + 1
    knob(f'{sec}.send1', sec, f'Channel {N} SEND 1', SEND_X[n], 25.52, 'small', 'UG p.10', 'level to SND 1 (pre or post fader) and USB 9/10', scale={'ticks': 5}, scale_labels=['∞', '+6'])
    knob(f'{sec}.send2', sec, f'Channel {N} SEND 2', SEND_X[n], 50.67, 'small', 'UG p.10', 'post-fader level to SND 2 (and USB 11/12)', scale={'ticks': 5}, scale_labels=['∞', '+6'])
    button(f'{sec}.pre', sec, f'Channel {N} SEND 1 PRE', EQX[n], 37.97, 'small', 'UG p.10', 'SEND 1 pre / post fader')
    add({'id': f'{sec}.input_select', 'section': sec, 'type': 'rotary_switch', 'name': f'Channel {N} input select', 'manual_ref': 'UG p.10',
         'x': SELX[n], 'y': 73.27, 'dia': 11.43, 'skirt_dia': 11.43, 'h': 11.7, 'shape': 'chicken_head', 'style': 'chicken_head smooth no_pointer',
         'positions': ['USB 1', 'PH', 'LN', 'USB 2'], 'bar': {'len': 16.5, 'w': 5.6, 'h': 4.5, 'stripe_color': '#e0281e'},
         'function': 'source: USB 1 / PHONO / LINE / USB 2', 'conf': conf(h='drw', th=0.8)})
    led(f'{sec}.peak', sec, f'Channel {N} PK! LED', LEDX[n], 86.98, RED, False, 'UG p.10', 'peak warning')
    knob(f'{sec}.gain', sec, f'Channel {N} GAIN', GX[n], 96.64, 'medium', 'UG p.10', 'input gain -inf to +10 dB', scale={'ticks': 5, 'centre_mark': True}, skirt=14.17, scale_labels=['∞', '+10'])
    for k, (key, nm, yy, lab, fn) in enumerate([('eq_hi', 'HI', 117.46, ['∞', '+6'], 'HI 3 kHz, kill to +6 dB'), ('eq_hi_mid', 'HI MID', 142.60, ['-27', '+10'], 'HI MID 1.1 kHz, -27 to +10 dB'),
                                                 ('eq_lo_mid', 'LO MID', 167.49, ['-27', '+10'], 'LO MID 350 Hz, -27 to +10 dB'), ('eq_lo', 'LO', 192.64, ['∞', '+6'], 'LO 180 Hz, kill to +6 dB')]):
        knob(f'{sec}.{key}', sec, f'Channel {N} {nm}', EQX[n], yy, 'eq', 'UG p.10', fn, scale={'ticks': 5, 'centre_mark': True}, scale_labels=lab)
    toggle(f'{sec}.filter_assign', sec, f'Channel {N} FILTER assign', FTX[n], 210.41, FILT_POS[n], ['1', 'OFF', '2'], 'UG p.10', 'route to FILTER 1 / none / FILTER 2')
    toggle(f'{sec}.xfader_assign', sec, f'Channel {N} XFADER assign', FTX[n], 221.08, 'centre', ['X', 'OFF', 'Y'], 'UG p.10', 'assign to crossfader side X / none / Y')
    button(f'{sec}.cue', sec, f'Channel {N} CUE', CUEX[n], 242.41, 'big', 'UG p.10', 'cue (red when on)', light=RED, lit=CUE_LIT[n])
    meter(f'{sec}.meter', sec, f'Channel {N} meter', LEDX[n], [270.60 + 5.4925 * k for k in range(9)],
          ['+10', '+6', '+3', '0', '-3', '-6', '-10', '-15', '-20'], [RED, RED, BLUE, BLUE, GREEN, GREEN, GREEN, GREEN, GREEN], MLIT[n], 'UG p.10', '9-segment input meter (post gain/EQ, pre fader)')
    x0 = 126.0 + 35.05 * n
    add({'id': f'{sec}.fader', 'section': sec, 'type': 'channel_fader', 'name': f'Channel {N} fader', 'manual_ref': 'UG p.10', 'x': SLX[n], 'y': 280.5,
         'orientation': 'vertical', 'slot': {'x': SLX[n], 'y0': 263.11, 'y1': 334.98, 'w': SLW[n]},
         'travel_mm': 60, 'travel_conf': {'c': 'pub', 'src': UG + '#page=36', 'note': '60 mm VCA, user replaceable; slot 71.9 mm on the drawing'},
         'cap': {'w': 19.81, 'd': 9.5, 'h': 15.7, 'color': '#151517', 'finish': 'black plastic, white line'},
         'cap_position_note': 'drawing shows the caps at mid travel (y 299.05); the model uses the maker top render (y 280.5)',
         'scale': {'x0': r2(x0), 'x1': r2(x0 + 3.2), 'y0': 267.1, 'y1': 331.0, 'ticks': 15, 'note': 'ticks on the left of the slot only'},
         'function': 'channel level (VCA, sends MIDI CC)', 'conf': conf(h='drw', th=1.0)})

# ---------------- aux returns C and D ----------------
for i, L in enumerate('cd'):
    dy = 71.87 * i; sec = 'rtn_' + L; U = L.upper()
    b = button(f'{sec}.on', sec, f'RTN {U} ON/OFF', 96.63, 29.59 + dy, 'ring', 'UG p.15', 'route RTN to the mix (MIDI enabled)')
    b['cap_marks'] = [{'kind': 'ring', 'dia': 7.4, 'w': 0.9, 'color': '#f4f4f4'}] + ([{'kind': 'dot', 'dia': 3.4, 'color': '#59e35c', 'lit': True}] if L == 'c' else [])
    led(f'{sec}.sig', sec, f'RTN {U} SIG LED', 84.70, [41.52, 113.65][i], GREEN, False, 'UG p.15', 'signal present (green) / overload (red); bicolour')
    knob(f'{sec}.level', sec, f'RTN {U} LEVEL', 96.63, [51.94, 124.06][i], 'small', 'UG p.15', 'return level, off to +10 dBu', scale={'ticks': 5, 'centre_mark': True}, scale_labels=['∞', '+10'])
    button(f'{sec}.cue', sec, f'RTN {U} CUE', 97.90, [77.08, 148.95][i], 'big', 'UG p.15', 'cue (red when on)', light=RED, lit=(L == 'c'))

# ---------------- filters ----------------
FL = {1: dict(x=96.63, bx=97.90, led=84.70, lit={'hpf': ('#ffb21e', True), 'bpf': (None, False), 'lpf': (None, False)}),
      2: dict(x=273.40, bx=274.92, led=261.71, lit={'hpf': (None, False), 'bpf': (None, False), 'lpf': ('#ffb21e', True)})}
for f, F in FL.items():
    sec = f'filter{f}'
    led(f'{sec}.crunch_led', sec, f'FILTER {f} CRUNCH LED', F['led'], 168.00, RED, True, 'UG p.13', 'lights red as CRUNCH is turned up')
    knob(f'{sec}.crunch', sec, f'FILTER {f} CRUNCH', F['x'], 181.97, 'small', 'UG p.13', 'harmonic distortion before the filter, 0 to 10', scale_numbers=[str(k) for k in range(11)])
    knob(f'{sec}.res', sec, f'FILTER {f} RES', F['x'] - (0.01 if f == 2 else 0), 208.63, 'big', 'UG p.13', 'resonance MILD to WILD', scale={'ticks': 5}, scale_labels=['MILD', 'WILD'])
    for key, yy in (('hpf', 237.59), ('bpf', 260.44), ('lpf', 283.55)):
        col, lt = F['lit'][key]
        button(f'{sec}.{key}', sec, f'FILTER {f} {key.upper()}', F['bx'], yy, 'big', 'UG p.13', f'{key.upper()} type select (lit when selected)', light=col or '#ffb21e', lit=lt)
    knob(f'{sec}.freq', sec, f'FILTER {f} FREQ', F['x'] - (0.01 if f == 2 else 0), 314.54, 'big', 'UG p.13', 'cut-off sweep 20 Hz to 20 kHz', scale_dots_growing=True)
    button(f'{sec}.on', sec, f'FILTER {f} ON/OFF', F['bx'], 345.52, 'big', 'UG p.13', 'filter on (blue)', light='#2a8cff', lit=True)

# ---------------- master, USB, booth ----------------
sec = 'master'
led('master.usb1_active', sec, 'USB 1 ACTIVE LED', 261.71, 28.57, BLUE, False, 'UG p.15', 'blue when a computer is connected to USB 1')
led('master.usb2_active', sec, 'USB 2 ACTIVE LED', 281.52, 28.57, BLUE, False, 'UG p.15', 'blue when a computer is connected to USB 2')
for k, xx in ((1, 261.71), (2, 281.52)):
    b = button(f'master.midi{k}', sec, f'MIDI {k}', xx, 43.05, 'ring', 'UG p.15', f'local MIDI out to USB {k} on/off')
    b['cap_marks'] = [{'kind': 'dot', 'dia': 8.2, 'color': '#c9f3c9', 'lit': True}, {'kind': 'text', 'text': str(k), 'size': 4.6, 'color': '#6fae6f'}]
meter('master.meter', sec, 'Main L/R meter', 271.6, [86.48 + 5.511 * k for k in range(11)], ['PK!', '+6', '+3', '0', '-3', '-6', '-10', '-15', '-20', '-25', '-35'],
      [RED, RED, BLUE, BLUE, GREEN, GREEN, GREEN, GREEN, GREEN, GREEN, GREEN], 6, 'UG p.15', 'L/R mix or cue level (SPLIT: CUE / PRG)', columns=[261.71, 281.52])
knob('master.level1', sec, 'MASTER 1', 312.00, 29.59, 'small', 'UG p.15', 'MST 1 (XLR) level', scale_numbers=[str(k) for k in range(11)])
knob('master.level2', sec, 'MASTER 2', 312.00, 54.48, 'small', 'UG p.15', 'MST 2 (1/4 in) level', scale_numbers=[str(k) for k in range(11)])
button('master.usb11_12_source', sec, 'USB 11/12 source MST / SEND 2', 308.44, 77.08, 'small', 'UG p.16', 'USB 11/12 input: main mix or SEND 2')
sec = 'booth'
button('booth.stereo_mono', sec, 'BOOTH STEREO/MONO', 308.44, 93.08, 'small', 'UG p.17', 'sum booth to mono')
for key, nm, yy in (('hi', 'HI', 111.11), ('mid', 'MID', 130.16), ('lo', 'LO', 148.95)):
    knob(f'booth.eq_{key}', sec, f'BOOTH {nm}', 312.00, yy, 'medium', 'UG p.17', f'booth EQ {nm}', scale={'ticks': 5, 'centre_mark': True}, skirt=13.99, scale_labels=['-8', '+8'])
knob('booth.level', sec, 'BOOTH level', 312.00, 172.06, 'medium', 'UG p.17', 'booth output level', skirt=14.22, scale_numbers=[str(k) for k in range(11)])
b = button('booth.mute', sec, 'BOOTH MUTE', 308.44, 192.13, 'ring', 'UG p.17', 'mute booth (red when on)')
b['cap_marks'] = [{'kind': 'ring', 'dia': 7.4, 'w': 0.9, 'color': '#f4f4f4'}]
sec = 'fader_curves'
toggle('fader_curves.channel', sec, 'CHANNEL FADER curve', 308.44, 210.41, 'left', ['constant power', 'dipped', 'fast cut'], 'UG p.12', 'curve for channel faders 1-4')
toggle('fader_curves.xfader', sec, 'XFADER curve', 308.44, 224.63, 'right', ['constant power', 'transition', 'fast cut'], 'UG p.12', 'crossfader curve')
sec = 'monitor'
led('monitor.cue_active', sec, 'Cue ACTIVE LED', 302.35, 238.10, RED, True, 'UG p.17', 'red when any CUE is on', dia=5.33)
button('monitor.post_eq', sec, 'POST EQ', 308.44, 251.05, 'small', 'UG p.17', 'cue source pre / post EQ')
button('monitor.split_cue', sec, 'SPLIT CUE', 308.44, 264.00, 'small', 'UG p.17', 'cue left, mix right')
knob('monitor.cue_mst', sec, 'MONITOR CUE/MST', 312.00, 281.02, 'small', 'UG p.17', 'blend cue and main mix in the phones', scale={'ticks': 5}, scale_labels=['CUE', 'MST'])
knob('monitor.level', sec, 'MONITOR level', 312.00, 308.95, 'small', 'UG p.17', 'phones level', scale_numbers=[str(k) for k in range(12)])
add({'id': 'monitor.phones_6_35', 'section': sec, 'type': 'socket', 'name': 'MONITOR phones 1/4 in jack', 'manual_ref': 'UG p.17', 'x': 309.97, 'y': 336.13,
     'dia': 11.43, 'h': 1.6, 'protrude': 1.6, 'style': 'jack_6_35 hex black', 'function': 'headphones, stereo 6.35 mm', 'conf': conf(h='est', th=0.8)})
add({'id': 'monitor.phones_3_5', 'section': sec, 'type': 'socket', 'name': 'MONITOR phones 3.5 mm jack', 'manual_ref': 'UG p.17', 'x': 304.63, 'y': 355.43,
     'dia': 6.35, 'h': 1.0, 'protrude': 1.0, 'style': 'jack_3_5', 'function': 'headphones, stereo 3.5 mm', 'conf': conf(h='est', th=0.8)})
sec = 'phones2'
add({'id': 'phones2.source', 'section': sec, 'type': 'rotary_switch', 'name': 'PHONES 2 source select (9-way)', 'manual_ref': 'UG p.16', 'x': 23.75, 'y': 368.64,
     'dia': 11.43, 'skirt_dia': 11.43, 'h': 11.7, 'shape': 'chicken_head', 'style': 'chicken_head smooth no_pointer',
     'positions': ['MST', '1', '2', '3', '4', 'A', 'B', 'C', 'D'], 'bar': {'len': 16.5, 'w': 5.6, 'h': 4.5, 'stripe_color': '#e0281e'},
     'function': 'PHONES 2 cue source', 'conf': conf(h='drw', th=0.8)})
knob('phones2.cue_mst', sec, 'PHONES 2 CUE/MST', 46.54, 368.64, 'low', 'UG p.16', 'blend cue and mix', skirt=13.78, scale={'ticks': 5}, scale_labels=['CUE', 'MST'])
knob('phones2.level', sec, 'PHONES 2 level', 69.39, 368.73, 'low', 'UG p.16', 'PHONES 2 level', skirt=13.69, scale_numbers=[str(k) for k in range(12)])
sec = 'crossfader'
add({'id': 'crossfader', 'section': sec, 'type': 'crossfader', 'name': 'Crossfader (mini innoFADER)', 'manual_ref': 'UG p.12', 'x': 188.06, 'y': 364.95,
     'orientation': 'horizontal', 'slot': {'y': 364.95, 'x0': 158.98, 'x1': 217.14, 'w': 3.05},
     'travel_mm': 45, 'travel_conf': {'c': 'pub', 'src': UG + '#page=36', 'note': 'innoFADER MINI, 45 mm linear VCA; slot 58.2 mm on the drawing'},
     'cap': {'w': 9.5, 'd': 20.06, 'h': 15.2, 'color': '#151517', 'finish': 'black plastic, white line', 'shape': 'fin'},
     'cap_position_note': 'drawing shows the cap at x 191.6; the model centres it as in the maker top render',
     'function': 'X / Y crossfade (VCA, sends MIDI CC)', 'conf': conf(h='drw', th=1.0)})

# ---------------- top prints ----------------
P = []
LEG = '#18181a'; DIM = '#2a2a2c'


def txt(x, y, s, size=2.0, align='center', **kw):
    size = round(size * 1.15, 2) if size < 3.5 else size  # the maker render sets legends about 15 % larger than first read
    w = max(len(s) * size * 0.8, 2.0); x0 = x if align == 'left' else x - w if align == 'right' else x - w / 2
    d = {'kind': 'printed_text', 'rect': [r2(x0), r2(y - size * 0.6), r2(x0 + w), r2(y + size * 0.6)], 'text': s, 'text_size': size, 'align': align, 'c': 'photo', 'src': RENDER}
    d.update(kw); P.append(d); return d


def line(x0, y0, x1, y1, lw=0.6, **kw):
    d = {'kind': 'printed_line', 'rect': [r2(x0), r2(y0), r2(x1), r2(y1)], 'line_mm': lw, 'c': 'photo', 'src': RENDER}
    if x1 - x0 < lw: d['rect'] = [r2(x0 - lw / 2), r2(y0), r2(x0 + lw / 2), r2(y1)]
    if y1 - y0 < lw: d['rect'] = [r2(x0), r2(y0 - lw / 2), r2(x1), r2(y0 + lw / 2)]
    d.update(kw); P.append(d); return d


# channel strip divider lines (long printed lines measured on the render, tools/render_lines.py)
for x, segs in ((9.75, [(20.27, 128.90), (182.22, 253.28)]), (44.78, [(20.27, 127.9), (133.5, 177.5), (183.3, 208.9), (213.4, 253.28)]),
                (79.6, [(20.16, 76.46), (91.88, 148.62)]), (80.2, [(169.22, 195.66), (197.86, 309.79), (320.26, 358.16)]),
                (257.02, [(169.22, 195.66), (197.75, 309.90), (320.15, 358.27)]), (293.43, [(19.39, 199.07)]),
                (324.28, [(94.19, 136.39), (150.27, 192.02), (239.07, 277.51), (294.70, 334.58), (336.56, 355.07)])):
    for a, b in segs: line(x, a, x, b, 0.75)
for k, x in enumerate([114.4, 149.4, 184.4, 219.4]):
    line(x, 20.3, x, 103.12, 0.75); line(x, 108.52, x, 202.16, 0.75)
    line(x, 208.33 if k % 2 == 0 else 225.40, x, 263.30, 0.75)
# channel letter / number tabs
for lab, x0, y0 in (('A', 9.7, 19.3), ('B', 44.8, 19.3), ('C', 79.7, 19.3), ('D', 79.7, 91.4), ('1', 114.4, 19.4), ('2', 149.45, 19.4), ('3', 184.5, 19.4), ('4', 219.55, 19.4)):
    P.append({'kind': 'printed_frame', 'rect': [x0, y0, r2(x0 + 5.6), r2(y0 + 5.6)], 'r': 1.0, 'line_mm': 0.4, 'color': LEG, 'c': 'photo', 'src': RENDER, 'note': 'channel tab'})
    txt(x0 + 2.8, y0 + 3.0, lab, 3.0, weight=700)
# A/B and 1-4 knob legends
for i, L in enumerate('AB'):
    dx = 35.05 * i
    txt(19.5 + dx, 20.3, 'SEND', 1.8); txt(19.5 + dx, 23.6, '1', 1.8); txt(19.5 + dx, 44.8, 'SEND', 1.8); txt(19.5 + dx, 48.0, '2', 1.8)
    line(19.6 + dx, 25.6, 19.6 + dx, 38.6, 0.35); line(19.6 + dx, 38.6, 22.6 + dx, 38.6, 0.35)
    txt(30.0 + dx, 38.9, 'PRE', 1.8, align='left')
    for s, yy in (('USB 1', 67.9), ('MIC ' + L, 71.9), ('RTN ' + L, 75.9), ('USB 2', 79.9)): txt(43.6 + dx, yy, s, 2.0, align='right')
    txt(15.0 + dx, 76.4, ['9 - 10', '11 - 12'][i], 2.2, weight=700)
    txt(18.5 + dx, 87.3, 'PK!', 1.8, align='left'); txt(34.7 + dx, 87.6, 'GAIN', 2.6, weight=700)
    txt(14.7 + dx, 110.0, 'HI', 2.6, weight=700)
    P.append({'kind': 'printed_box', 'rect': [r2(11.6 + dx), 131.6, r2(21.0 + dx), 136.4], 'color': LEG, 'text': 'FREQ', 'text_color': '#e8e8e8', 'text_size': 2.4, 'c': 'photo', 'src': RENDER})
    txt(26.5 + dx, 132.0, '650Hz', 1.7)
    P.append({'kind': 'printed_box', 'rect': [r2(11.6 + dx), 156.4, r2(20.0 + dx), 161.4], 'color': LEG, 'text': 'MID', 'text_color': '#e8e8e8', 'text_size': 2.4, 'c': 'photo', 'src': RENDER})
    txt(14.5 + dx, 185.5, 'LO', 2.6, weight=700)
    txt(18.0 + dx, 222.6, 'CUE', 2.4, weight=700)
    txt(19.6 + dx, 210.0, '1', 1.6); txt(32.6 + dx, 210.0, '2', 1.6); txt(26.3 + dx, 216.2, 'OFF', 1.6)
    txt(14.5 + dx, 317.0, L, 4.2, weight=700); txt(21.5 + dx, 326.3, '∞', 2.2)
txt(44.8, 210.6, 'FILTER', 2.2, weight=700)
txt(10.2, 154.0, 'PARAMETRIC EQ', 2.0, rotate=True, rect=[8.9, 131.0, 11.5, 177.0])
line(12.2, 129.0, 12.2, 179.0, 0.5)
for n in range(4):
    dx = 35.05 * n
    txt(128.5 + dx, 20.3, 'SEND', 1.8); txt(128.5 + dx, 23.6, '1', 1.8); txt(128.5 + dx, 44.8, 'SEND', 1.8); txt(128.5 + dx, 48.0, '2', 1.8)
    line(125.6 + dx, 25.6, 125.6 + dx, 38.6, 0.35); line(125.6 + dx, 38.6, 128.6 + dx, 38.6, 0.35)
    txt(136.0 + dx, 38.9, 'PRE', 1.8, align='left')
    for s, yy in (('USB 1', 67.9), ('PH', 71.9), ('LN', 75.9), ('USB 2', 79.9)): txt(148.8 + dx, yy, s, 2.0, align='right')
    txt(119.8 + dx, 76.0, ['1 - 2', '3 - 4', '5 - 6', '7 - 8'][n], 2.2, weight=700)
    txt(124.0 + dx, 87.3, 'PK!', 1.8, align='left'); txt(141.2 + dx, 87.6, 'GAIN', 2.6, weight=700)
    txt(117.6 + dx, 110.0, 'HI', 2.6, weight=700); txt(118.5 + dx, 132.8, 'HI', 2.6, weight=700); txt(119.0 + dx, 136.3, 'MID', 2.6, weight=700)
    txt(118.5 + dx, 157.7, 'LO', 2.6, weight=700); txt(119.0 + dx, 161.2, 'MID', 2.6, weight=700); txt(117.6 + dx, 182.5, 'LO', 2.6, weight=700)
    txt(127.6 + dx, 210.0, '1', 1.6); txt(137.6 + dx, 210.0, '2', 1.6); txt(132.4 + dx, 215.6, 'OFF', 1.6)
    txt(127.2 + dx, 221.4, 'X', 1.6); txt(137.9 + dx, 221.4, 'Y', 1.6); txt(132.4 + dx, 226.6, 'OFF', 1.6)
    txt(124.0 + dx, 232.6, 'CUE', 2.4, weight=700)
    txt(119.5 + dx, 327.0, str(n + 1), 4.0, weight=700); txt(127.6 + dx, 334.6, '∞', 2.2)
for x in (150.0, 219.6): txt(x, 210.6, 'FILTER', 2.2, weight=700); txt(x, 222.2, 'XFADER', 2.2, weight=700)
# meter scale labels
for c in controls:
    if c['type'] == 'led_meter' and c['leds']['count'] > 1:
        L = c['leds']
        for k, lab in enumerate(c['labels']):
            yy = L['y0'] + k * L['pitch']
            if 'columns' in L:
                txt(271.6, yy, lab, 1.7); line(265.0, yy, 268.2, yy, 0.25); line(275.0, yy, 278.2, yy, 0.25)
            else:
                txt(c['x'] - 2.3, yy, lab, 1.65, align='right')
# knob scale end labels, number scales and growing dot scale
for c in controls:
    if c['type'] != 'knob': continue
    r = c['skirt_dia'] / 2
    if c.get('scale_labels'):
        a, b = c['scale_labels']; ox, oy = r * 0.95 + 1.2, r * 0.95 + 1.6
        txt(c['x'] - ox, c['y'] + oy, a, 1.75, align='right'); txt(c['x'] + ox, c['y'] + oy, b, 1.75, align='left')
    if c.get('scale_numbers'):
        labs = c['scale_numbers']; R = r + 3.0
        for k, s in enumerate(labs):
            ang = math.radians(-135 + 270 * k / (len(labs) - 1))
            txt(c['x'] + R * math.sin(ang), c['y'] - R * math.cos(ang), s, 1.55)
    if c.get('scale_dots_growing'):
        R = r + 2.2
        for k in range(7):
            ang = math.radians(-135 + 270 * k / 6); rr = 0.55 + 0.33 * k
            cx, cy = c['x'] + (R + rr) * math.sin(ang), c['y'] - (R + rr) * math.cos(ang)
            P.append({'kind': 'recess_ring', 'centre': [r2(cx), r2(cy)], 'r0': 0, 'r1': round(rr, 2), 'color': LEG, 'c': 'photo', 'src': RENDER, 'note': 'FREQ scale dot'})
# aux returns C / D
for i in range(2):
    dy = 71.87 * i
    txt(96.6, 20.4 + dy, 'ON/OFF', 2.0); txt(87.5, 42.2 + [0, 72.13][i], 'SIG', 1.8, align='left'); txt(105.0, 42.6 + [0, 72.0][i], 'LEVEL', 2.4, weight=700)
    txt(85.6, [68.6, 140.5][i], 'CUE', 2.6, weight=700)
    line(80.2, [71.2, 143.1][i], 80.2, [76.6, 148.4][i], 0.6); line(80.2, [76.6, 148.4][i], 86.3, [76.6, 148.4][i], 0.6)
# filters
for f, F in FL.items():
    bx = F['bx']; ox = 0 if f == 1 else 176.82
    txt(101.6 + ox, 169.6, 'CRUNCH', 2.9, weight=700)
    txt(107.2 + ox, 203.6, 'RES', 2.0)
    line(81.0 + ox, 197.8, 95.0 + ox, 197.8, 0.6)
    txt(85.2 + ox, 222.9, 'HPF', 2.5, weight=700); txt(85.2 + ox, 249.6, 'BPF', 2.5, weight=700); txt(90.0 + ox, 272.9, 'LPF', 2.5, weight=700)
    txt(96.0 + ox, 302.5, 'FREQ', 2.5, weight=700)
    line(80.2 + ox, 358.2, 88.6 + ox, 358.2, 0.75); txt(99.0 + ox, 358.7, f'FILTER {f}', 2.6, weight=700)
    line(bx, 252.3, bx, 254.6, 0.5); line(bx, 274.6, bx, 277.0, 0.5)
# master section
for x, s in ((261.71, 'USB 1'), (281.52, 'USB 2')):
    txt(x, 12.6, s, 1.9, rotate=True, rect=[r2(x - 1.2), 8.6, r2(x + 1.2), 17.2]); P.append({'kind': 'printed_icon', 'icon': 'arrow_up', 'rect': [r2(x - 1.2), 5.8, r2(x + 1.2), 8.0], 'c': 'photo', 'src': RENDER})
txt(271.6, 23.0, 'ACTIVE', 2.2, weight=700); txt(271.6, 34.3, 'MIDI', 2.2, weight=700)
for yy in (23.0, 34.3):
    line(262.0, yy, 266.0, yy, 0.4); line(277.2, yy, 281.2, yy, 0.4); line(262.0, yy, 262.0, yy + 1.4, 0.4); line(281.2, yy, 281.2, yy + 1.4, 0.4)
txt(312.0, 19.6, 'MASTER 1', 2.4, weight=700); txt(312.0, 44.5, 'MASTER 2', 2.4, weight=700)
txt(308.5, 68.6, 'USB', 1.9); txt(308.5, 72.0, '11/12', 1.9); txt(306.6, 82.6, 'MST/SEND2', 1.8); txt(306.6, 98.6, 'STEREO/MONO', 1.8)
txt(305.0, 110.2, 'HI', 2.4, weight=700); txt(303.6, 129.2, 'MID', 2.4, weight=700); txt(303.4, 147.8, 'LO', 2.4, weight=700)
txt(324.6, 145.0, 'BOOTH', 2.4, rotate=True, rect=[323.2, 137.5, 326.0, 150.0])
txt(316.6, 193.6, 'MUTE', 2.0); line(316.8, 192.0, 324.28, 192.0, 0.6)
line(316.0, 94.2, 324.28, 94.2, 0.6)
txt(262.0, 146.2, 'L', 1.9, weight=700); txt(271.6, 146.2, 'MIX', 1.8); txt(281.6, 146.2, 'R', 1.9, weight=700)
txt(263.2, 151.0, 'CUE', 1.9, weight=700); txt(271.6, 151.0, 'SPLIT', 1.8); txt(282.2, 151.0, 'PRG', 1.9, weight=700)
txt(308.5, 217.6, 'CHANNEL FADER', 2.0); txt(308.5, 231.6, 'XFADER', 2.0)
txt(301.0, 243.4, 'ACTIVE', 2.0); line(306.0, 238.1, 316.0, 238.1, 0.6); line(316.6, 238.6, 324.28, 238.6, 0.6)
txt(312.4, 251.2, 'POST', 1.9, align='left'); txt(312.4, 254.6, 'EQ', 1.9, align='left')
txt(312.4, 262.6, 'SPLIT', 1.9, align='left'); txt(312.4, 266.0, 'CUE', 1.9, align='left')
txt(324.6, 285.8, 'MONITOR', 2.4, rotate=True, rect=[323.2, 278.6, 326.0, 293.0])
P.append({'kind': 'printed_icon', 'icon': 'headphones', 'rect': [312.4, 346.0, 320.4, 354.0], 'color': LEG, 'c': 'photo', 'src': RENDER})
line(320.0, 336.6, 324.28, 336.6, 0.6); line(310.8, 355.0, 324.28, 355.0, 0.6)
# phones 2
for k, s in enumerate(['MST', '1', '2', '3', '4', 'A', 'B', 'C', 'D']):
    ang = math.radians(-135 + 270 * k / 8 * 0.83); R = 9.2
    txt(23.75 + R * math.sin(ang), 368.64 - R * math.cos(ang), s, 1.7)
line(20.0, 377.6, 64.0, 377.6, 0.45); line(20.0, 374.0, 20.0, 377.6, 0.45); line(64.0, 374.0, 64.0, 377.6, 0.45)
P.append({'kind': 'printed_icon', 'icon': 'headphones', 'rect': [44.2, 379.0, 48.8, 383.0], 'color': LEG, 'c': 'photo', 'src': RENDER})
txt(46.5, 384.9, 'PHONES 2', 2.0, weight=700); P.append({'kind': 'printed_icon', 'icon': 'arrow_down', 'rect': [45.4, 386.4, 47.6, 388.6], 'color': LEG, 'c': 'photo', 'src': RENDER})
# crossfader
txt(153.6, 364.6, 'X', 3.0, weight=700); txt(222.6, 364.6, 'Y', 3.0, weight=700); line(188.5, 351.6, 188.5, 354.8, 0.6)
# brand marks (never drawn)
for rect, note in (([137.5, 5.5, 199.5, 13.5], 'maker name across the rear edge'), ([258.0, 61.0, 289.0, 73.0], 'model number ":96" next to the master meter'),
                   ([4.0, 333.0, 74.0, 357.0], 'series logo with its icon above PHONES 2')):
    P.append({'kind': 'brand_mark', 'rect': rect, 'note': note + '; not drawn', 'c': 'photo', 'src': RENDER})
# screws (black countersunk heads): perimeter and fader fixing screws
SCREWS = [(64.38, 5.97), (271.62, 5.97), (5.97, 75.05), (330.03, 75.05), (5.97, 315.05), (330.03, 315.05), (64.38, 384.13), (271.62, 384.13),
          (29.59, 249.02), (29.59, 329.02), (64.63, 249.02), (64.63, 329.02)]
SCREWS += [(x, y) for x in (135.49, 170.54, 205.59, 240.63) for y in (258.92, 338.92)] + [(155.56, 365.08), (220.57, 365.08)]
for x, y in SCREWS:
    P.append({'kind': 'recess_ring', 'centre': [x, y], 'r0': 0, 'r1': 3.17, 'color': '#141416', 'c': 'drw', 'src': WD, 'note': 'black screw head, 6.35 mm'})
    P.append({'kind': 'recess_ring', 'centre': [x, y], 'r0': 0, 'r1': 0.7, 'color': '#050506', 'c': 'est', 'src': RENDER, 'note': 'screw drive recess'})
P.append({'kind': 'note', 'text': '21 hollow 5.33 mm circles on the drawing (e.g. (111.62, 77.08), (108.57, 33.14), (280.00, 57.52)) are not visible on the render or on real photos; left out',
          'c': 'drw', 'src': WD})

# ---------------- faces ----------------
def fsock(id_, name, x, z, dia, style, ref, src=WD, **kw):
    c = {'id': id_, 'name': name, 'type': 'socket', 'manual_ref': ref, 'x': r2(x), 'z': r2(z), 'dia': dia, 'style': style, 'protrude': kw.pop('protrude', 1.5), 'src': src}
    c.update(kw); c.setdefault('conf', conf(h='est', th=0.8)); return c


rear = []
JR = [('rear.snd1', 'SND 1', 17.65), ('rear.snd2', 'SND 2', 47.62), ('rear.rtn_a', 'RTN A', 66.67), ('rear.rtn_b', 'RTN B', 84.70), ('rear.rtn_c', 'RTN C', 103.49),
      ('rear.rtn_d', 'RTN D', 121.52), ('rear.booth', 'BOOTH', 140.57), ('rear.mst2', 'MST 2', 158.60), ('rear.insert_snd', 'INSERT SND', 176.63), ('rear.insert_rtn', 'INSERT RTN', 194.67)]
for id_, nm, x in JR:
    for side, z in (('l', 38.48), ('r', 21.46)):
        rear.append(fsock(f'{id_}_{side}', f'{nm} {side.upper()}{"/M" if side == "l" else ""} (1/4 in jack)', x, z, 10.92, 'jack_6_35 hex', 'UG p.21-22', label=f'{nm} {side.upper()}', print_label=False))
rear.append(fsock('rear.mst1_l', 'MST 1 L (XLR male)', 244.70, 27.30, 22.61, 'xlr_male', 'UG p.22', protrude=1.6))
rear.append(fsock('rear.mst1_r', 'MST 1 R (XLR male)', 216.51, 27.30, 22.61, 'xlr_male', 'UG p.22', protrude=1.6))
rear.append(fsock('rear.mic_a', 'MIC A (XLR female)', 31.11, 68.95, 22.61, 'xlr_female', 'UG p.22', protrude=1.6))
rear.append(fsock('rear.mic_b', 'MIC B (XLR female)', 66.16, 68.95, 22.61, 'xlr_female', 'UG p.22', protrude=1.6))
for k, (ph, ln) in enumerate(((104.00, 117.97), (138.79, 153.02), (173.84, 187.81), (208.89, 222.86))):
    for kind, x in (('phono', ph), ('line', ln)):
        rear.append(fsock(f'rear.ch{k + 1}_{kind}_l', f'CH {k + 1} {kind.upper()} L (RCA)', x, 78.35, 10.92, 'rca_black', 'UG p.21', colour_note='black RCA sockets on CH 1-4 (maker rear render); only RECORD is white / red'))
        rear.append(fsock(f'rear.ch{k + 1}_{kind}_r', f'CH {k + 1} {kind.upper()} R (RCA)', x, 64.38, 10.92, 'rca_black', 'UG p.21'))
    rear.append({'id': f'rear.ch{k + 1}_usb_ln_ph', 'name': f'CH {k + 1} USB LN / PH switch', 'type': 'button', 'manual_ref': 'UG p.21', 'x': r2(117.84 + 35.05 * k), 'z': 52.8,
                 'w': 6.1, 'd': 6.1, 'hgt': 6.1, 'protrude': 2.5, 'style': 'rect unlit', 'cap_color': '#d8d8da', 'src': WD, 'conf': conf(h='est', th=1.0),
                 'function': 'USB source of the channel at line or phono level'})
rear.append(fsock('rear.record_l', 'RECORD L (RCA)', 242.67, 78.35, 10.92, 'rca_white', 'UG p.21'))
rear.append(fsock('rear.record_r', 'RECORD R (RCA)', 242.67, 64.38, 10.92, 'rca_red', 'UG p.21'))
rear.append({'id': 'rear.line_hiz', 'name': 'SND 1 / RTN A Line / Hi-Z switch', 'type': 'button', 'manual_ref': 'UG p.22', 'x': 32.5, 'z': 27.0, 'w': 6.6, 'd': 6.6, 'hgt': 6.6,
             'protrude': 2.5, 'style': 'rect unlit', 'cap_color': '#d8d8da', 'src': WD, 'conf': conf(pos='drw', h='est', tp=0.6, th=1.0)})
rear.append(fsock('rear.k_slot', 'Kensington K-slot', 32.5, 45.2, 7.0, 'kensington', 'UG p.22', w=3.0, hgt=7.0, protrude=0.4, conf=conf(pos='drw', h='est', tp=0.8, th=0.5)))
rear.append(fsock('rear.ground_1', 'Earth terminal 1', 88.00, 56.00, 11.94, 'ground', 'UG p.21', protrude=17.5, function='turntable ground (terminal post AL8106 with M4 knurled screw)'))
rear.append(fsock('rear.ground_2', 'Earth terminal 2', 235.56, 48.63, 11.94, 'ground', 'UG p.21', protrude=17.5))
rear.append(fsock('rear.audio_sync_out', 'AUDIO SYNC OUT (3.5 mm)', 85.71, 71.49, 6.35, 'jack_3_5', 'UG p.21', protrude=1.0))
rear.append(fsock('rear.usb2', 'USB 2 (USB-B)', 279.24, 74.9, 11.2, 'usb_b', 'UG p.21', opening={'w': 11.2, 'hgt': 10.2}))
rear.append(fsock('rear.usb1', 'USB 1 (USB-B)', 261.30, 74.9, 11.2, 'usb_b', 'UG p.21', opening={'w': 11.2, 'hgt': 10.2}))
rear.append(fsock('rear.midi_out', 'MIDI OUT (5-pin DIN)', 298.54, 70.73, 17.02, 'din', 'UG p.21'))
rear.append(fsock('rear.xlink', 'X:LINK (RJ45)', 318.98, 74.7, 16.8, 'rj45', 'UG p.21', w=16.8, hgt=12.7))
rear.append(fsock('rear.ac_in', 'AC mains inlet (IEC C14)', 285.46, 30.86, 23.1, 'iec', 'UG p.22', w=20.3, hgt=23.1, flange_w=31.0, protrude=1.4))
rear.append({'id': 'rear.power', 'name': 'Power ON/OFF push button', 'type': 'button', 'manual_ref': 'UG p.22', 'x': 319.62, 'z': 29.59, 'dia': 10.41, 'protrude': 4.0,
             'style': 'round unlit', 'src': WD, 'conf': conf(h='est', th=1.5), 'part': {'v': 'PUSH BTN TALL WH 15X5 [AJ11370]', 'c': 'pub', 'src': ABI2 + '#page=4'}})
for c in rear: c['x_rear_view'] = r2(W - c['x']); c['surface'] = 'rear'
rear_prints = [
    {'kind': 'brand_mark', 'rect_xz_rear_view': [3.0, 52.0, 72.0, 64.0], 'note': 'series and model logo at the left of the rear (seen from behind); not drawn', 'c': 'photo', 'src': REAR_RENDER},
    {'kind': 'printed_box', 'rect_xz': [132.6, 12.0, 148.6, 49.5], 'r': 0.8, 'color': '#c9c9cb', 'note': 'light panel behind the BOOTH jacks', 'c': 'photo', 'src': REAR_RENDER},
    {'kind': 'note', 'text': 'IEC screws at x 265.52 and 305.40, z 30.86', 'c': 'drw', 'src': WD}]
for x, s in ((17.65, 'SND 1'), (47.62, 'SND 2'), (66.67, 'RTN A'), (84.70, 'RTN B'), (103.49, 'RTN C'), (121.52, 'RTN D'), (140.57, 'BOOTH'), (158.60, 'MST 2'),
             (176.63, 'SND'), (194.67, 'RTN'), (230.6, 'MST 1'), (261.30, 'USB 1'), (279.24, 'USB 2'), (298.54, 'MIDI OUT'), (318.98, 'X:LINK'), (31.11, 'MIC A'), (66.16, 'MIC B'),
             (242.67, 'RECORD'), (285.46, 'AC IN'), (319.62, 'ON/OFF')):
    z = {'MIC A': 82.5, 'MIC B': 82.5, 'RECORD': 85.6, 'USB 1': 83.4, 'USB 2': 83.4, 'MIDI OUT': 83.4, 'X:LINK': 83.4, 'AC IN': 45.6, 'ON/OFF': 38.0, 'MST 1': 42.6}.get(s, 47.0)
    rear_prints.append({'kind': 'printed_text', 'x': x, 'z': z, 'text': s, 'color': '#18181a' if s == 'BOOTH' else '#e6e6e8', 'c': 'photo', 'src': REAR_RENDER})
for k in range(4):
    rear_prints.append({'kind': 'printed_text', 'x': r2(110.98 + 35.05 * k), 'z': 85.6, 'text': f'CH {k + 1}', 'color': '#e6e6e8', 'c': 'photo', 'src': REAR_RENDER})

front = [fsock('front.phones2_6_35', 'PHONES 2 1/4 in jack', 23.49, 30.10, 11.94, 'jack_6_35 hex', 'UG p.16', protrude=2.0, surface='front'),
         fsock('front.phones2_3_5', 'PHONES 2 3.5 mm jack', 40.76, 35.68, 6.35, 'jack_3_5', 'UG p.16', protrude=1.0, surface='front')]
FRONT_VENTS = []
# vent slots read off the front view (tools/wd_vents.py front): 2 groups x 3 clusters x 6 slots; slot 2.6 wide with round ends
_front_slots = [(56.38, 25.14, 60.70, 21.33), (59.43, 28.70, 68.19, 21.33), (62.60, 32.51, 75.68, 21.33), (68.32, 33.78, 81.52, 22.86), (75.81, 33.78, 84.57, 26.41), (83.30, 33.78, 87.75, 30.22)]
for cx in (0.0, 33.94, 67.94):
    for a in _front_slots: FRONT_VENTS.append([r2(a[0] + cx), a[1], r2(a[2] + cx), a[3]])
for s in list(FRONT_VENTS): FRONT_VENTS.append([r2(W - s[2]), s[3], r2(W - s[0]), s[1]])
front_prints = [
    {'kind': 'brand_mark', 'rect_xz': [100.0, 46.0, 236.0, 64.0], 'note': 'series and model logo across the front; not drawn', 'c': 'photo', 'src': LOWFRONT},
    {'kind': 'recess', 'rect_xz': [48.26, 29.21, 54.61, 35.56], 'r': 3.17, 'color': '#0f0f10', 'note': 'screw head', 'c': 'drw', 'src': WD},
    {'kind': 'printed_text', 'x': 30.0, 'z': 44.8, 'text': 'PHONES 2', 'color': '#e6e6e8', 'c': 'photo', 'src': LOWFRONT},
    {'kind': 'printed_line', 'rect_xz': [22.0, 46.6, 38.0, 46.9], 'color': '#e6e6e8', 'c': 'photo', 'src': LOWFRONT}]
for c in front: c['surface'] = 'front'

SIDE_SCREWS = [(19.94, 81.40, 6.35), (369.90, 81.40, 6.35), (19.94, 17.40, 6.35), (369.90, 17.40, 6.35), (65.14, 73.78, 7.87), (194.92, 73.78, 7.87), (324.95, 73.78, 7.87)]
RIGHT_EXTRA_SCREWS = [(212.95, 67.94, 6.35), (285.59, 67.94, 6.35), (357.97, 67.94, 6.35)]
SIDE_VENTS = []
_side = [(189.46, 32.76, 193.65, 29.21), (192.38, 36.19, 200.76, 29.21), (195.30, 39.75, 207.87, 29.21), (202.54, 39.75, 215.11, 29.21), (209.65, 39.75, 218.03, 32.76), (216.76, 39.75, 220.95, 36.19)]
for k in range(4):
    for a in _side: SIDE_VENTS.append([r2(a[0] + 37.97 * k), a[1], r2(a[2] + 37.97 * k), a[3]])
_side_up = [(205.46, 51.81, 209.65, 48.25), (208.38, 55.37, 216.89, 48.25), (211.43, 58.92, 224.00, 48.25), (218.54, 58.92, 231.11, 48.25), (225.65, 58.92, 234.03, 51.81), (232.89, 58.92, 237.08, 55.37)]
for k in range(4):
    for a in _side_up: SIDE_VENTS.append([r2(a[0] + 37.97 * k), a[1], r2(a[2] + 37.97 * k), a[3]])


def side_prints(face, extra):
    pr = []
    for u, z, dd in SIDE_SCREWS + extra:
        y = r2(D - u)
        pr.append({'kind': 'recess', 'rect_yz': [r2(y - dd / 2), r2(z - dd / 2), r2(y + dd / 2), r2(z + dd / 2)], 'r': r2(dd / 2), 'color': '#0d0d0e',
                   'note': 'screw head', 'c': 'drw' if face == 'right' else 'est', 'src': WD})
    return pr


right_prints = side_prints('right', RIGHT_EXTRA_SCREWS) + [{'kind': 'brand_mark', 'rect_yz': [215.0, 40.0, 340.0, 58.0], 'note': 'maker name on the front half of the right end; not drawn', 'c': 'photo', 'src': 'raw/photos-official/96-Right-2800.jpg'}]
left_prints = side_prints('left', []) + [{'kind': 'brand_mark', 'rect_yz': [120.0, 40.0, 270.0, 58.0], 'note': 'maker name centred on the left end; not drawn', 'c': 'photo', 'src': 'raw/photos-official/96-Left-2800.jpg'}]
# side_prints uses u from the front on the right view; on the left end the same pattern is mirrored (y = u), est
for p_ in left_prints:
    if 'rect_yz' in p_ and p_['kind'] == 'recess':
        y0, z0, y1, z1 = p_['rect_yz']; p_['rect_yz'] = [r2(D - y1), z0, r2(D - y0), z1]

# ---------------- dossier ----------------
src_list = json.load(open(os.path.join(ROOT, 'raw', 'sources.json')))
ref_files = []; ref_links = []
for s in src_list:
    e = {k: s.get(k) for k in ('file', 'url', 'page_url', 'kind', 'view', 'source_type', 'owner', 'notes')}
    if s.get('file'): e['file'] = 'raw/' + s['file']; ref_files.append(e)
    else: e.pop('file'); ref_links.append(e)

dossier = {
    'schema_version': '1.1', 'id': 'xone-96', 'generated': datetime.date.today().isoformat(),
    'identity': {'brand': 'Allen & Heath', 'model': 'Xone:96', 'maker': 'Allen & Heath Ltd (Penryn, Cornwall, UK)', 'category': 'DJ mixer (analogue club mixer)',
                 'decks': 0, 'mixer_channels': 6,
                 'year_released': {'v': 2018, 'c': '3p', 'src': 'raw/pages/thedjhookup_allen-heath-xone-96-review.txt', 'note': '"Released: June 2018"; the maker product page was live on 2018-06-14 (wayback)'},
                 'item_no': None,
                 'naming': 'Show as "in the style of a 6-channel analogue club mixer"; never as the maker\'s or as affiliated.',
                 'sibling': 'Xone:92 (predecessor, analogue 4+2 channel)'},
    'coordinate_system': {'units': 'mm', 'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ',
                          'front': 'x as on top, z up from the desk', 'rear': 'x in the unit frame; x_rear_view = 336 - x, from the viewer\'s left looking at the back; z up from the desk',
                          'left_panel': 'y as on top (from the rear edge), z up from the desk', 'right_panel': 'y as on top (from the rear edge), z up from the desk',
                          'heights': 'h is height above the top face; the top face is 91.94 mm above the desk (feet 7.5 mm)'},
    'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party (in the saved page text)',
                        'drw': 'measured on the maker\'s to-scale vector drawing (XONE_96-WEIGHTS-AND-DIMS.pdf p.1, 1:4), scaled so the top-face width is 336.00 mm (1.4109 mm per pt)',
                        'photo': 'measured on a maker render or photo scaled by the drawing', 'est': 'estimate', 'mem': 'model memory, not checked'},
    'body': {
        'published': {
            'width_mm': [{'v': 336, 'c': 'pub', 'src': AHP, 'note': '109 x 336 x 410 mm (H x W x D); the W&D sheet and the current product page agree'},
                         {'v': 339, 'c': 'pub', 'src': UG + '#page=37', 'note': 'user guide issue 2 p.37 "339 mm W"; the dimensioned drawing says 336.00'}],
            'depth_mm': {'v': 410, 'c': 'pub', 'src': AHP, 'note': 'overall, rear earth posts to front jack nut; top face 390, body 392 incl. the front jack nut (drawing dimensions)'},
            'height_mm': {'v': 109, 'c': 'pub', 'src': AHP, 'note': 'to the knob tops; top face 92 mm incl. 7.5 mm feet (drawing dimensions)'},
            'weight_kg': {'v': 7.0, 'c': 'pub', 'src': AHP},
            'packed_mm': [{'v': [480, 535, 215], 'c': 'pub', 'src': WD, 'note': 'W&D sheet, 8.9 kg'}, {'v': [450, 530, 190], 'c': 'pub', 'src': UG + '#page=37', 'note': 'user guide, 8.9 kg'}],
            'conflicts': ['Width 336 mm (W&D sheet, product pages, drawing dimension 336.00) against 339 mm (user guide p.37). The model uses 336.00; 339 may include the side screw heads.',
                          'Packed size 480 x 535 x 215 mm (W&D sheet) against 450 x 530 x 190 mm (user guide p.37); both 8.9 kg.',
                          'Depth 410 mm is overall (earth posts and front jack nut); the drawing dimensions the body at 390 (top face) and 392 mm.']},
        'measured': {
            'top_face_width_mm': {'v': 336.0, 'c': 'drw', 'src': WD, 'note': 'drawing scale set by this width; the sheet is 1:4 (1.4111 mm per pt, 0.01 % from ours)'},
            'top_face_depth_mm': {'v': 390.0, 'c': 'drw', 'src': WD, 'note': '390.09 measured; drawing dimension 390'},
            'body_depth_incl_front_jack_mm': {'v': 392.13, 'c': 'drw', 'src': WD, 'note': 'drawing dimension 392'},
            'overall_depth_mm': {'v': 409.65, 'c': 'drw', 'src': WD, 'note': 'from the earth posts (17.5 mm behind the rear face) to the front jack nut; published 410 (-0.09 %)'},
            'overall_height_mm': {'v': 109.21, 'c': 'drw', 'src': WD, 'note': 'knob tops; published 109 (+0.2 %)'},
            'top_face_above_desk_mm': {'v': TOP_Z, 'c': 'drw', 'src': WD, 'note': 'drawing dimension 92 incl. feet'},
            'top_plate_mm': {'v': 2.04, 'c': 'drw', 'src': WD, 'note': 'aluminium top plate z 89.90 to 91.94 over the whole footprint (front and side views)'},
            'chassis_z_mm': {'v': [7.5, 89.9], 'c': 'drw', 'src': WD, 'note': 'black steel chassis below the plate'},
            'side_plate_mm': {'v': 4.57, 'c': 'drw', 'src': WD, 'note': 'end plates with an inset border (inner rectangle u 10.16 to 379.94, z 10.16 to 87.11 on the side view)'},
            'profile': {'v': 'flat box: the side view shows a level top face at 91.94 mm from the rear edge to the front edge, no wedge or lip', 'c': 'drw', 'src': WD}},
        'silhouette_top': {'shape': 'rectangle', 'corner_radius_mm': {'v': 4.5, 'c': 'drw', 'src': WD, 'note': '4.44 to 4.57 mm at the four corners'}},
        'feet': {'count': 4, 'shape': 'round rubber pucks (FEET FAST 40DIA SHOCK/VIB [AK8830], snap rivets AB8831)',
                 'diameter_mm': {'v': 40.0, 'c': 'drw', 'src': WD, 'note': '39.9 to 40.1 measured; 30 mm at the bottom; part name says 40 dia (' + ABI3 + '#page=5)'},
                 'height_mm': {'v': 7.5, 'c': 'drw', 'src': WD, 'note': 'drawing dimension 7.50'},
                 'centres_mm': [{'x': 40.0, 'y': 40.0}, {'x': 296.0, 'y': 40.0}, {'x': 40.0, 'y': 350.0}, {'x': 296.0, 'y': 350.0}],
                 'note': 'centres 256.0 x 309.97 mm apart (drawing dimensions 256 / 310)'},
        'side_insets': [{'face': f, 'y0': r2(D - 26.16), 'y1': r2(D - 15.75), 'z0': 30.22, 'z1': 67.05, 'r_top': 5.2, 'note': 'hand slot near the front', 'c': 'drw', 'src': WD} for f in ('left', 'right')]
                       + [{'face': f, 'y0': 15.75, 'y1': 26.16, 'z0': 30.22, 'z1': 67.05, 'r_top': 5.2, 'note': 'hand slot near the rear (symmetric, est)', 'c': 'est', 'src': WD} for f in ('left', 'right')],
        'vents': {'front': {'slots_xz': FRONT_VENTS, 'width_mm': 2.6, 'c': 'drw', 'src': WD, 'note': 'two mirrored groups of three 6-slot clusters, slots at about 40 deg (tools/wd_vents.py)'},
                  'right': {'slots_uz_from_front': SIDE_VENTS, 'width_mm': 2.6, 'c': 'drw', 'src': WD, 'note': 'two bands of 24 slots on the rear half of the right end; u from the front edge (y = 390 - u)'},
                  'left': {'slots': [], 'c': 'photo', 'src': 'raw/photos-official/96-Left-2800.jpg', 'note': 'no vents on the left end'}},
        'engine': {'body_color': '#2a2a2c', 'face_color': '#313133', 'top_color': '#979799', 'legend_color': LEG, 'legend_dim_color': DIM,
                   'top_plate_mm': 2.04, 'top_plate_color': '#a3a4a6', 'top_plate_metal': True, 'top_roughness': 0.62, 'top_metalness': 0.15, 'body_roughness': 0.55,
                   'note': 'renderer hints; the side view is a flat box so no profile_yz is needed. extra.js adds vents, chicken-head selectors, button ring lights, cap marks and centred toggle levers'}},
    'materials': [
        {'part': 'top panel', 'material': {'v': 'aluminium, thinner gauge for heat dissipation', 'c': '3p', 'src': 'raw/pages/djworx_hands-on-xone96-production-sample.txt'}, 'finish': 'silver-grey paint, dark printed legends', 'color': '#bdbdbe'},
        {'part': 'chassis (front, rear, ends, base)', 'material': {'v': 'all-metal chassis (Vollmetall-Chassis)', 'c': '3p', 'src': 'raw/pages/bonedo_allen-heath-xone96-test_p1.txt'}, 'finish': 'black', 'color': '#1c1c1e'},
        {'part': 'knobs', 'material': {'v': 'soft-touch rubberised plastic', 'c': 'pub', 'src': UG + '#page=14', 'note': '"large soft touch controls" (VCF reference)'}, 'finish': 'black, white pointer line', 'color': '#18181a'},
        {'part': 'fader caps', 'material': {'v': 'plastic', 'c': 'est', 'src': RENDER}, 'finish': 'black, white line', 'color': '#151517'},
        {'part': 'feet', 'material': {'v': 'rubber shock / vibration feet 40 mm', 'c': 'pub', 'src': ABI3 + '#page=5'}, 'finish': 'black', 'color': '#111112'}],
    'specs': {
        'release': {'released': {'v': '2018-06', 'c': '3p', 'src': 'raw/pages/thedjhookup_allen-heath-xone-96-review.txt'}},
        'price': [{'v': '£1,599 / €1,799 / $1,999 street', 'c': '3p', 'src': 'raw/pages/djworx_hands-on-xone96-production-sample.txt', 'note': 'line 151'},
                  {'v': '$1,999 release price', 'c': '3p', 'src': 'raw/pages/thedjhookup_allen-heath-xone-96-review.txt', 'note': 'line 25'},
                  {'v': 'about 1,795 EUR', 'c': '3p', 'src': 'raw/pages/bonedo_allen-heath-xone96-test_p1.txt', 'note': 'line 434'},
                  {'v': '£1,599', 'c': '3p', 'src': 'raw/pages/attackmagazine_review_allen-heath-xone96.txt', 'note': 'line 226'}],
        'software': [{'v': 'Traktor Scratch (certified)', 'c': 'pub', 'src': UGT}, {'v': 'any DVS via the dual USB soundcards (class compliant on macOS, ASIO on Windows)', 'c': 'pub', 'src': UG + '#page=36'}],
        'type': {'v': 'analogue', 'c': 'pub', 'src': UG + '#page=36'}, 'channels': {'v': '6 + 2 (CH 1-4, CH A-B, returns C-D)', 'c': 'pub', 'src': UG + '#page=36'},
        'eq': {'v': '4-band on CH 1-4 (HI 3 kHz, HI MID 1.1 kHz, LO MID 350 Hz, LO 180 Hz); 3-band with parametric MID 190 Hz-2.75 kHz on CH A-B', 'c': 'pub', 'src': UG + '#page=8'},
        'usb': {'v': '2 x 24-channel (12 in / 12 out) USB 2.0 soundcards, 32-bit / 96 kHz, MIDI over USB', 'c': 'pub', 'src': UG + '#page=36'},
        'filters': {'v': '2 analogue VCFs: HPF / BPF / LPF, FREQ, RES, CRUNCH', 'c': 'pub', 'src': UG + '#page=36'},
        'faders': {'channel_mm': {'v': 60, 'c': 'pub', 'src': UG + '#page=36', 'note': 'linear VCA, CH 1-4 user replaceable'},
                   'crossfader_mm': {'v': 45, 'c': 'pub', 'src': UG + '#page=36', 'note': 'innoFADER MINI, VCA, user replaceable'},
                   'curves': {'v': '3 channel fader curves, 3 crossfader curves', 'c': 'pub', 'src': UG + '#page=36'}},
        'meters': {'v': '9-segment channel meters; 11-segment main L/R', 'c': 'pub', 'src': UG + '#page=36', 'note': 'main meter count from the drawing'},
        'headroom_db': {'v': 20, 'c': 'pub', 'src': AHP},
        'power': {'v': '100-240 V AC 50/60 Hz, 45 W max, IEC inlet, internal SMPS', 'c': 'pub', 'src': UG + '#page=36'},
        'weight_kg': {'v': 7.0, 'c': 'pub', 'src': AHP}},
    'io': ([{'panel': 'rear', 'id': c['id'], 'type': c['style'].split()[0] if c['type'] == 'socket' else c['type'], 'role': c['name'], 'count': 1} for c in rear]
           + [{'panel': 'front', 'id': c['id'], 'type': c['style'].split()[0], 'role': c['name'], 'count': 1} for c in front]
           + [{'panel': 'top', 'id': c['id'], 'type': c['style'].split()[0], 'role': c['name'], 'count': 1} for c in controls if c['type'] == 'socket']),
    'top_panel': {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': P,
                  'print_source': 'legends re-set as text, lines and frames at positions read off the maker top render scaled onto the drawing (9.077 px/mm, origin 73,85); brand_mark zones left blank'},
    'left_panel': {'size_mm': [D, TOP_Z], 'controls': [], 'prints': left_prints, 'note': 'black end plate with two hand slots and screws; maker name (brand_mark); no vents (maker photo)'},
    'right_panel': {'size_mm': [D, TOP_Z], 'controls': [], 'prints': right_prints, 'note': 'black end plate: hand slots, screws, two bands of diagonal vent slots on the rear half (body.vents.right), maker name on the front half'},
    'front_panel': {'size_mm': [W, TOP_Z], 'z_range': [7.5, TOP_Z], 'controls': front, 'prints': front_prints, 'note': 'black front with PHONES 2 jacks at the left and two vent groups (body.vents.front)'},
    'rear_panel': {'size_mm': [W, TOP_Z], 'z_range': [7.5, TOP_Z], 'controls': rear, 'prints': rear_prints,
                   'note': 'positions from the drawing rear view (drawn upside down above the top view); labels from the maker rear render'},
    'internals': {'known': [
        {'v': 'base panel AA11221; PCBA PSU & inlet 004-989X; insulation film AA11226', 'c': 'pub', 'src': ABI3 + '#page=3'},
        {'v': 'rear panel AA11223; connector PCBA 004-970X; earth terminal posts AL8106; power push button PUSH BTN TALL WH 15X5 AJ11370', 'c': 'pub', 'src': ABI2 + '#page=3'},
        {'v': 'feet AK8830 (40 dia shock / vibration) on snap rivets AB8831', 'c': 'pub', 'src': ABI3 + '#page=5'},
        {'v': 'earth terminal replacement: AL8106 terminal post 2BA nickel, AB8418 M4x10 knurled screw', 'c': '3p', 'src': 'raw/pages/ah-support_4403375023377_Xone-Replacement-Ground-Terminal-Screw-Nut.txt', 'note': 'maker support site'},
        {'v': 'phono shorting plugs AL4396; X:Link blanking plugs AL8797', 'c': 'pub', 'src': 'raw/pages/ah-support_4403375263889_Xone-Phono-Shorting-Plugs.txt'}],
        'photos': 'factory assembly instructions (rear panel, base / PSU) in raw/internals; no teardown photos of the top board'},
    'models_3d': {'exact': None, 'nearest': [], 'searched': ['Sketchfab (3 models, none downloadable, no licence)', 'GrabCAD', 'CGTrader', 'TurboSquid', 'Thingiverse'],
                  'note': 'recorded only (raw/NOT-FOUND.md); nothing imported, converted or traced'},
    'reference_files': ref_files, 'reference_links': ref_links,
    'gaps': ['Knob grip diameters and fader cap heights come from the elevations (knob tops) and are +/- 0.6 mm; A/B fader cap height is an estimate.',
             'Rear hand slot and left-end screws are assumed to mirror the drawn right end.',
             'LED colours of unlit segments (+6/+10) are estimates; the render shows them dark.',
             'Toggle lever colour and exact selector (chicken-head) outline are from renders, not dimensioned.',
             '21 hollow circles on the drawing top view are not visible on any photo and are left out.'],
}
dossier['top_panel']['controls_count'] = len(controls)
out = os.path.join(ROOT, 'dossier.json')
json.dump(dossier, open(out, 'w'), indent=1, ensure_ascii=False)
print('wrote', out, len(controls), 'top controls,', len(P), 'prints,', len(rear), 'rear,', len(front), 'front')
