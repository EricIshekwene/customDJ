"""Build rane-performer/dossier.json from the measurements taken on the user guide's vector pages (p6 deck, p19 mixer,
p22 front, p23 rear), joined and checked on the straight-on top render, plus the saved pages.
usage: python3 -I tools/build_dossier.py   (run from the rane-performer folder)
Starts from a copy of ../rane-four/dossier.json and replaces everything that differs. Every number below was measured
for the Performer (tools/shapes.py, tools/inkbox.py, tools/mmcrop.py on the redrawn pages; see REPORT.md)."""
import json, copy, os

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
four = json.load(open(os.path.join(HERE, '..', 'rane-four', 'dossier.json')))
src_json = json.load(open(os.path.join(HERE, 'raw', 'sources.json')))
d = copy.deepcopy(four)

GUIDE = 'raw/manuals/performer-user-guide-v1.5.pdf'
P6, P19, P22, P23, P50 = GUIDE + '#page=6', GUIDE + '#page=19', GUIDE + '#page=22', GUIDE + '#page=23', GUIDE + '#page=50'
TOPR = 'raw/photos-official/serato-top-down-flat-xl.jpg'
FRONTR = 'raw/photos-official/serato-front-xl.jpg'
W, D = 783.3, 376.9          # top face (D: deck front edge; the mixer lip adds 7.4 mm, end-cap bumpers 14.4 mm)
TOP = 90.5                   # top face above the desk
FOOT = 23.3
DR = 505.05                  # right-deck translation (left deck plate repeated, not mirrored)
MX = 278.25                  # mixer plate left edge (unit frame)
BLUE, WHITE, GREEN, PALEGRN, LILAC, PINK, RED = '#4b8ee8', '#e4e6ee', '#2fe39a', '#b8f7d2', '#d4cdf0', '#f0c8cf', '#e0453c'
SHIFT = '#e0503c'            # shift-function legends are printed red

def T(v, c, src=None, note=None):
    o = {'v': v, 'c': c, 'src': src}
    if note: o['note'] = note
    return o

def conf(pos='drw', size='drw', h='est', tp=0.6, ts=0.5, th=1.0):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}

# ------------------------------------------------------------------ deck (one plate, drawn on p6; mm from its rear-left)
DECK = [
 # id, type, x, y, size, h, style, light, label, sublabel, ref, extra
 ('beat_jump_back', 'button', 28.21, 20.62, (13.1, 13.1), 2.5, 'rect', WHITE, None, 'DISPLAY MODE', 'deck 9', {'name': 'Beat Jump back', 'group_label': 'BEAT JUMP', 'cap_icon': None}),
 ('beat_jump_fwd', 'button', 52.49, 20.62, (13.1, 13.1), 2.5, 'rect', WHITE, None, None, 'deck 9', {'name': 'Beat Jump forward'}),
 ('beat_jump_length', 'encoder', 77.50, 20.62, 12.0, 15.0, 'encoder_small', None, 'BEAT JUMP LENGTH', 'SEARCH', 'deck 10', {'name': 'Beat Jump Length encoder (push + turn = search)', 'skirt_dia': 13.7}),
 ('slip', 'button', 168.78, 20.62, (13.2, 13.1), 2.5, 'rect', BLUE, 'SLIP', 'MOTOR', 'deck 12', {'name': 'Slip (Shift: motor on/off)'}),
 ('censor', 'button', 193.03, 20.62, (13.2, 13.1), 2.5, 'rect', LILAC, 'CENSOR / SILENT CUE', 'REVERSE', 'deck 13', {'name': 'Censor / Silent Cue (Shift: reverse)'}),
 ('back', 'button', 222.24, 23.08, (13.2, 8.1), 2.5, 'rect', WHITE, 'BACK', 'LOAD PREP', 'deck 3', {'name': 'Back (Shift: load prepare)'}),
 ('scroll_load', 'encoder', 248.39, 18.61, 18.0, 15.0, 'encoder_large', None, None, 'SCROLL / LOAD', 'deck 2', {'name': 'Scroll / Load encoder (push = load, double push = instant double)', 'skirt_dia': 19.3}),
 ('stop_time', 'knob', 23.40, 54.43, 14.4, 15.0, 'knob_small_pointer', None, None, 'STOP TIME', 'deck 11', {'name': 'Stop Time (platter start/stop speed)', 'scale': {'dots': 9, 'gap_mm': 1.4}, 'cap_color': '#2b2c30'}),
 ('stem_split', 'button', 248.39, 49.10, (13.2, 8.1), 2.5, 'rect', BLUE, None, 'STEM-SPLIT', 'deck 18', {'name': 'Stem Split'}),
 ('deck_layer_a', 'button', 248.39, 75.24, (13.2, 13.2), 2.5, 'rect', PALEGRN, None, None, 'deck 1', {'name': 'Deck layer 1 (left) / 2 (right)', 'side_label': [None, '1']}),
 ('deck_layer_b', 'button', 248.39, 98.26, (13.2, 13.1), 2.5, 'rect', GREEN, None, None, 'deck 1', {'name': 'Deck layer 3 (left) / 4 (right)', 'side_label': [None, '3'], 'label': 'DECK', 'label_gap_mm': 2.2}),
 ('range', 'button', 248.39, 124.4, (13.2, 8.1), 2.5, 'rect', BLUE, 'RANGE', 'KEYLOCK', 'deck 6', {'name': 'Pitch Range (Shift: Keylock)'}),
 ('shift', 'button', 28.21, 248.5, (13.1, 13.1), 2.5, 'rect', WHITE, 'SHIFT', None, 'deck 14', {'name': 'Shift'}),
 ('sync', 'button', 28.54, 280.6, (34.8, 14.7), 2.5, 'framed', BLUE, None, 'OFF', 'deck 17', {'name': 'Sync (Shift: sync off)', 'cap_text': 'SYNC'}),
 ('cue', 'button', 28.54, 304.85, (34.8, 14.5), 2.5, 'framed', WHITE, None, None, 'deck 16', {'name': 'Cue (Shift: return to start)', 'cap_text': 'CUE'}),
 ('start_stop', 'button', 28.21, 342.7, (35.8, 35.4), 3.0, 'framed', '#21d25c', None, None, 'deck 15', {'name': 'Start / Stop (play / pause with platter brake)', 'cap_text': 'START\u2022STOP'}),
 ('pad_mode_1', 'button', 71.63, 280.82, (28.4, 10.5), 2.5, 'rect', WHITE, 'HOT CUE', 'PITCH PLAY', 'deck 19', {'name': 'Pad mode Hot Cue (Shift: Pitch Play)'}),
 ('pad_mode_2', 'button', 104.45, 280.82, (28.4, 10.5), 2.5, 'rect', WHITE, 'ROLL', 'SAVED LOOPS', 'deck 19', {'name': 'Pad mode Roll (Shift: Saved Loops)'}),
 ('pad_mode_3', 'button', 137.33, 280.82, (28.3, 10.5), 2.5, 'rect', WHITE, 'SAMPLER', 'SCRATCH BANK', 'deck 19', {'name': 'Pad mode Sampler (Shift: Scratch Bank)'}),
 ('pad_mode_4', 'button', 170.21, 280.82, (28.4, 10.5), 2.5, 'rect', WHITE, None, 'SLICER', 'deck 19', {'name': 'Pad mode Stems (Shift: Slicer)'}),
 ('param_left', 'button', 198.70, 280.82, (13.1, 8.1), 2.5, 'rect', WHITE, None, None, 'deck 20', {'name': 'Parameter left', 'group_label': None}),
 ('param_right', 'button', 217.31, 280.82, (13.2, 8.1), 2.5, 'rect', WHITE, None, None, 'deck 20', {'name': 'Parameter right'}),
 ('pitch_bend_minus', 'button', 239.05, 280.82, (13.2, 8.1), 2.5, 'rect', WHITE, None, '33 RPM', 'deck 5', {'name': 'Pitch Bend - (Shift: 33 RPM)'}),
 ('pitch_bend_plus', 'button', 257.73, 280.82, (13.2, 8.1), 2.5, 'rect', WHITE, None, '45 RPM', 'deck 5', {'name': 'Pitch Bend + (Shift: 45 RPM)'}),
 ('key_down', 'button', 239.05, 306.43, (13.2, 8.1), 2.5, 'rect', BLUE, None, 'KEY SYNC', 'deck 21', {'name': 'Key Adjust down (Shift: Key Sync)'}),
 ('key_up', 'button', 257.73, 306.43, (13.2, 8.1), 2.5, 'rect', BLUE, None, 'RESET', 'deck 21', {'name': 'Key Adjust up (Shift: Key Reset)'}),
 ('loop_on', 'button', 207.97, 326.71, (33.0, 10.5), 2.5, 'rect', PINK, 'LOOP ON/OFF', 'RELOOP', 'deck 22', {'name': 'Loop On/Off (Shift: Reloop)'}),
 ('loop_half', 'button', 198.70, 349.45, (13.1, 8.3), 2.5, 'rect', PINK, 'x1/2', 'LOOP IN', 'deck 22', {'name': 'Loop halve (Shift: Loop In)'}),
 ('loop_double', 'button', 217.31, 349.45, (13.2, 8.3), 2.5, 'rect', PINK, 'x2', 'LOOP OUT', 'deck 22', {'name': 'Loop double (Shift: Loop Out)'}),
 ('acapella', 'button', 248.39, 326.71, (33.0, 10.5), 2.5, 'rect', '#7f86ee', None, 'STEM FX', 'deck 23', {'name': 'Acapella (Shift: Stem FX)', 'cap_legend': 'ACAPELLA'}),
 ('instrumental', 'button', 248.39, 349.45, (33.0, 10.4), 2.5, 'rect', '#7f86ee', None, 'STEM FX', 'deck 23', {'name': 'Instrumental (Shift: Stem FX)', 'cap_legend': 'INSTRUMENTAL'}),
]
PAD_X, PAD_Y = [71.63, 104.45, 137.33, 170.21], [323.4, 349.45]
PAD_COL = {'deck_left': ['#f0646e', '#f2a254', '#5c8ff0', '#e9d257', '#42d97a', '#d474ea', '#52d2ea', '#a684f2'],
           'deck_right': ['#f0646e', '#f2a254', '#5c8ff0', '#e9d257', '#42d97a', '#d474ea', '#52d2ea', '#a684f2']}

def deck_controls(sec, dx):
    out = []
    for (i, t, x, y, sz, h, st, li, lab, sub, ref, ex) in DECK:
        c = {'id': f'{sec}.{i}', 'section': sec, 'surface': 'top', 'type': t, 'name': ex.get('name', i), 'manual_ref': ref, 'x': round(x + dx, 2), 'y': y}
        if isinstance(sz, tuple): c.update({'w': sz[0], 'd': sz[1], 'shape': 'rounded_rect', 'corner_r': 1.2})
        else: c.update({'dia': sz, 'shape': 'round'})
        c.update({'h': h, 'style': st, 'light': li, 'label': lab if 'label' not in ex else ex['label'], 'sublabel': sub})
        for k, v in ex.items():
            if k not in ('name', 'label') and v is not None: c[k] = v
        if sub and t == 'button' and sub not in ('STEM-SPLIT', 'DISPLAY MODE'): c['sublabel_color'] = SHIFT
        c['conf'] = conf(h='est'); c['src'] = P6
        out.append(c)
    if sec == 'deck_right':
        for c in out:
            if c['id'].endswith('deck_layer_a'): c['side_label'] = [None, '2']; c['name'] = 'Deck layer 2'
            if c['id'].endswith('deck_layer_b'): c['side_label'] = [None, '4']; c['name'] = 'Deck layer 4'
    else:
        for c in out:
            if c['id'].endswith('deck_layer_a'): c['name'] = 'Deck layer 1'
            if c['id'].endswith('deck_layer_b'): c['name'] = 'Deck layer 3'
    # pitch fader: 23 ticks over 100.2 mm, cap drawn at the centre detent
    out.append({'id': f'{sec}.pitch_fader', 'section': sec, 'surface': 'top', 'type': 'pitch_fader', 'name': 'Pitch fader (centre detent)', 'manual_ref': 'deck 4',
                'x': round(248.35 + dx, 2), 'y': 200.97, 'h': 15.0, 'style': 'pitch_long', 'light': None, 'label': None, 'sublabel': None,
                'slot': {'x': round(248.33 + dx, 2), 'y0': 145.9, 'y1': 256.03, 'w': 2.6}, 'travel_mm': 100,
                'cap': {'w': 17.0, 'd': 20.0, 'h': 15.0, 'color': '#b7babf', 'finish': 'satin silver metal-look, ribbed top, centre line'},
                'scale': {'x0': round(237.19 + dx, 2), 'x1': round(259.44 + dx, 2), 'y0': 150.87, 'y1': 251.06, 'ticks': 23, 'major_every': 11},
                'orientation': 'vertical', 'conf': conf(h='photo'), 'src': P6, 'note': 'scale spans 100.2 mm (bonedo: 10 cm pitch fader); slot 145.9..256.0 mm'})
    # platter
    out.append({'id': f'{sec}.platter', 'section': sec, 'surface': 'top', 'type': 'jog_wheel', 'name': 'Motorised platter with 7 in acrylic vinyl disc and 3.5 in screen', 'manual_ref': 'deck 7, 8',
                'x': round(122.24 + dx, 2), 'y': 146.80, 'dia': 217.2, 'top_dia': 177.0, 'h': 17.4, 'style': 'platter_motorized vinyl_screen',
                'vinyl_dia': 177.0, 'platter_color': '#2b2c2f', 'rim_color': '#c9ccd1', 'slipmat_color': '#101012',
                'strobe_dots': False, 'dot_ring': {'inner_dia': 192.3, 'outer_dia': 217.2, 'rows': 3, 'dot_dia': 2.6, 'color': '#b9bcc1'},
                'bevel_ring': {'inner_dia': 178.0, 'outer_dia': 192.3, 'color': '#d6d8dc'},
                'hub_dia': 93.0, 'screen': {'x': round(121.4 + dx, 2), 'y': 146.2, 'w': 52.7, 'd': 70.2, 'orientation': 'portrait'},
                'groove_band_dia': [105.7, 176.9], 'recess_dia': 220.0, 'light': 'colour LCD 320 x 240 (portrait)', 'label': None, 'sublabel': None,
                'profile': 'die-cast aluminium platter 217 mm across, its top carries a three-row ring of silver dots between 192 and 217 mm and a bright bevel ring inside it; a 177 mm black acrylic disc with grooves from 106 to 177 mm sits on top; fixed black hub with a portrait 52.7 x 70.2 mm colour screen; disc top 17.4 mm above the panel',
                'conf': conf(h='photo', ts=0.8), 'src': P6,
                'note': 'drawing: outer 217.2 mm (bonedo 8.5 in = 215.9 mm, +0.6 %), grooved disc 176.9 mm (7 in = 177.8 mm, -0.5 %), screen 52.7 x 70.2 mm (3.5 in 4:3 = 53.3 x 71.1 mm, -1.2 %)'})
    # pads and the pad display strip
    for r in range(2):
        for k in range(4):
            n = r * 4 + k
            out.append({'id': f'{sec}.pad_{n + 1}', 'section': sec, 'surface': 'top', 'type': 'performance_pad', 'name': f'Performance pad {n + 1}', 'manual_ref': 'deck 25',
                        'x': round(PAD_X[k] + dx, 2), 'y': PAD_Y[r], 'w': 28.6, 'd': 21.8, 'h': 3.0, 'corner_r': 1.6, 'shape': 'rounded_rect', 'style': 'pad_rgb',
                        'light': 'RGB backlit, whole face', 'photo_color': PAD_COL[sec][n], 'label': None, 'sublabel': None,
                        'conf': conf(), 'src': P6, 'note': 'colour from the maker top render (hot-cue colours, set by software)'})
    out.append({'id': f'{sec}.pad_display', 'section': sec, 'surface': 'top', 'type': 'display', 'name': 'Pad OLED strip (4 x 128 x 32 OLED)', 'manual_ref': 'deck 24',
                'x': round(124.59 + dx, 2), 'y': 297.49, 'w': 125.3, 'd': 15.1, 'h': 0.3, 'style': 'oled_strip', 'light': 'white monochrome OLED', 'label': None, 'sublabel': None,
                'oleds': [{'x': round(px + dx, 2), 'y': 297.5, 'w': 22.4, 'd': 5.6} for px in PAD_X], 'conf': conf(), 'src': P6})
    return out

# ------------------------------------------------------------------ mixer (drawn on p19; mm from the mixer plate's rear-left)
CH = {'ch3': 60.08, 'ch1': 95.76, 'ch2': 131.42, 'ch4': 167.09}
ROWS = {'level': 41.68, 'high': 67.61, 'mid': 93.55, 'low': 119.47}
def M(i, t, x, y, sz, h, st, li, lab, sub, ref, **ex):
    c = {'id': f'mixer.{i}', 'section': 'mixer', 'surface': 'top', 'type': t, 'name': ex.pop('name', i), 'manual_ref': ref, 'x': round(MX + x, 2), 'y': y}
    if isinstance(sz, tuple): c.update({'w': sz[0], 'd': sz[1], 'shape': 'rounded_rect', 'corner_r': 1.2})
    elif sz is not None: c.update({'dia': sz, 'shape': 'round'})
    c.update({'h': h, 'style': st, 'light': li, 'label': lab, 'sublabel': sub}); c.update(ex)
    c.setdefault('conf', conf()); c.setdefault('src', P19); return c

def mixer_controls():
    o = []
    o.append(M('mic1_on', 'button', 24.44, 17.6, (13.1, 8.1), 2.5, 'rect', GREEN, 'MIC 1 ON', 'TALKOVER', 'mixer 17', name='Mic 1 On (Shift: talkover)', sublabel_color=SHIFT))
    o.append(M('usb_line_3', 'switch', 46.02, 20.86, (4.9, 9.2), 6.0, 'mini_toggle', None, 'USB', 'LINE', 'mixer 2', name='Deck 3 USB / Line source switch', position=0))
    o.append(M('source_left', 'rotary_switch', 77.91, 20.86, 13.5, 15.0, 'selector_pointer', None, None, 'SOURCE', 'mixer 1', name='Deck 1/3 source USB A / USB B', angle_deg=-20, side_labels=['A', 'B']))
    o.append(M('source_right', 'rotary_switch', 149.25, 20.86, 13.5, 15.0, 'selector_pointer', None, None, 'SOURCE', 'mixer 1', name='Deck 2/4 source USB A / USB B', angle_deg=-20, side_labels=['A', 'B']))
    o.append(M('usb_line_4', 'switch', 181.14, 20.86, (4.9, 9.2), 6.0, 'mini_toggle', None, 'USB', 'LINE', 'mixer 2', name='Deck 4 USB / Line source switch', position=0))
    o.append(M('quantize', 'button', 202.75, 17.58, (13.1, 8.1), 2.5, 'rect', WHITE, 'QUANTIZE', None, 'mixer 9', name='Quantize'))
    sc = {'dots': 11, 'gap_mm': 1.3}
    o.append(M('mic1_level', 'knob', 24.44, 41.71, 14.5, 15.5, 'grey_cap', None, None, 'LEVEL', 'mixer 18', name='Mic 1 level', scale=sc, cap_color='#7d8188'))
    o.append(M('mic1_high', 'knob', 24.44, 67.61, 14.5, 15.5, 'white_cap', None, None, 'HIGH', 'mixer 19', name='Mic 1 high EQ', scale=sc))
    o.append(M('mic1_low', 'knob', 24.44, 93.51, 14.5, 15.5, 'white_cap', None, None, 'LOW', 'mixer 20', name='Mic 1 low EQ', scale=sc))
    o.append(M('mic1_fx', 'knob', 24.44, 119.46, 14.5, 15.5, 'lit', '#2a6ff0', None, 'MIC 1 FX', 'mixer 21', name='Mic 1 FX amount (echo)', scale=sc))
    o.append(M('mic1_fx_on', 'switch', 9.1, 119.2, (4.5, 9.0), 7.0, 'mini_toggle', None, 'ON', 'OFF', 'mixer 22', name='Mic 1 FX on/off', position=1))
    for ch, x in CH.items():
        n = ch[-1]
        o.append(M(f'{ch}_level', 'knob', x, ROWS['level'], 15.0, 15.5, 'grey_cap_ring', None, None, 'LEVEL', 'mixer 3', name=f'Channel {n} level (trim)', scale=sc, cap_color='#7d8188'))
        o.append(M(f'{ch}_high', 'knob', x, ROWS['high'], 15.0, 15.5, 'white_cap_ring', None, None, 'HIGH / VOCAL', 'mixer 4', name=f'Channel {n} high EQ / vocal stem', scale=sc))
        o.append(M(f'{ch}_mid', 'knob', x, ROWS['mid'], 15.0, 15.5, 'white_cap_ring', None, None, 'MID / MELODY', 'mixer 5', name=f'Channel {n} mid EQ / melody stem', scale=sc))
        o.append(M(f'{ch}_low', 'knob', x, ROWS['low'], 15.0, 15.5, 'white_cap_ring', None, None, 'LOW / DRUMS', 'mixer 6', name=f'Channel {n} low EQ / drums stem', scale=sc))
        o.append(M(f'{ch}_fx', 'knob', x, 152.13, 15.9, 15.5, 'fx_led_ring lit', BLUE, None, None, 'mixer 7', name=f'Channel {n} Channel FX amount', ring_dia=18.0, side_labels=[None, n]))
        o.append(M(f'{ch}_meter', 'led_meter', x + 14.84, 80.53, (4.2, 39.4), 0.2, 'led_8', '8 LEDs, red / amber / amber / 5 green from the top', None, None, 'mixer 3',
                   name=f'Channel {n} level meter', leds={'count': 8, 'pitch': 5.02, 'y0': 62.94, 'dia': 2.26, 'lit': 0,
                   'colors': ['#e03a3a', '#f29b0f', '#f29b0f', '#22c55e', '#22c55e', '#22c55e', '#22c55e', '#22c55e']}))
    o.append(M('main_level', 'knob', 202.75, 41.71, 14.5, 15.5, 'grey_cap', None, None, 'MAIN', 'mixer 13', name='Main level', scale=sc, cap_color='#7d8188'))
    o.append(M('main_meter', 'led_meter', 202.75, 80.53, (10.3, 39.4), 0.2, 'led_8x2', '2 x 8 LEDs', 'dB', None, 'mixer 13', name='Main level meter L/R',
               leds={'count': 8, 'pitch': 5.02, 'y0': 62.94, 'dia': 2.26, 'columns': [round(MX + 199.7, 2), round(MX + 205.7, 2)], 'lit': 0,
                     'colors': ['#e03a3a', '#f29b0f', '#f29b0f', '#22c55e', '#22c55e', '#22c55e', '#22c55e', '#22c55e'], 'scale': ['0', '-12', '-15', '-18', '-21', '-24', '-30', '-36']}))
    o.append(M('booth_level', 'knob', 202.75, 113.53, 14.5, 15.5, 'grey_cap', None, None, 'BOOTH / ZONE', 'mixer 14', name='Booth / Zone level', scale=sc, cap_color='#7d8188'))
    o.append(M('sampler_level', 'knob', 202.75, 139.45, 14.5, 15.5, 'grey_cap', None, None, 'SAMPLER LEVEL', 'mixer 15', name='Sampler level', scale=sc, cap_color='#7d8188'))
    o.append(M('sampler_to_ch4', 'button', 202.75, 161.6, (13.1, 8.1), 2.5, 'rect', WHITE, 'ASSIGN TO 4', None, 'mixer 16', name='Sampler assign to channel 4'))
    for i, (nm, x, y) in enumerate([('FILTER', 15.07, 144.78), ('FILTER ROLL', 33.76, 144.78), ('NOISE', 15.07, 159.44), ('FLANGER', 33.76, 159.44)]):
        o.append(M(f'chfx_sel_{i + 1}', 'button', x, y, (13.1, 8.1), 2.5, 'rect', '#cfe0ff' if i == 0 else BLUE, nm, None, 'mixer 8', name=f'Channel FX select {nm.title()}'))
    for i, (nm, x, sub) in enumerate([('ECHO', 44.40, None), ('RECYCLER', 63.34, None), ('SCALE DN', 82.03, None), ('REVERB', 145.11, None), ('MATRIX', 163.80, None), ('ECHO OUT', 182.49, None)]):
        o.append(M(f'main_fx_{i + 1}', 'button', x, 178.04, (13.1, 8.0), 2.5, 'rect', BLUE, nm, sub, 'mixer 24', name=f'Main FX select {nm.title()}'))
    o.append(M('fx_display', 'display', 113.57, 181.0, (30.0, 10.5), 0.3, 'oled_single', 'white monochrome OLED', None, None, 'mixer 23', name='Main FX OLED (128 x 32)',
               oleds=[{'x': round(MX + 113.57, 2), 'y': 179.56, 'w': 22.3, 'd': 5.6}], group_label='MAIN FX', label_gap_mm=4.2, housing={'w': 43.5, 'd': 20.8, 'x': round(MX + 113.57, 2), 'y': 181.57, 'color': '#101012'},
               note='window 30 x 10.5 mm is an estimate from the drawing; housing 43.5 x 20.8 mm measured'))
    o.append(M('fx_parameter', 'encoder', 24.39, 183.6, 13.0, 15.0, 'encoder_small', None, 'PARAMETER', 'FX SELECT', 'mixer 25', name='FX Parameter encoder (push: FX select)'))
    o.append(M('fx_beat', 'joystick', 202.75, 183.58, 8.0, 11.0, 'mini_joystick', None, 'BEAT', 'BEAT', 'mixer 26', name='FX Beat / BPM joystick', side_labels=['BPM', 'BPM']))
    for nm, x, y in [('fx_assign_ch1', 24.44, 204.13), ('fx_assign_ch3', 24.44, 218.85), ('fx_assign_ch2', 202.75, 204.13), ('fx_assign_ch4', 202.75, 218.85)]:
        o.append(M(nm, 'button', x, y, (13.1, 8.0), 2.5, 'rect', BLUE, None, None, 'mixer 27', name='FX assign ' + nm[-3:].upper()))
    o.append(M('hw_sw_fx', 'button', 100.72, 200.70, (13.1, 8.0), 2.5, 'rect', BLUE, 'HW / SW FX', 'MENU', 'mixer 28', name='HW / SW FX (Shift: menu)', sublabel_color=SHIFT))
    o.append(M('tap', 'button', 126.47, 200.70, (13.1, 8.0), 2.5, 'rect', WHITE, 'TAP', 'AUTO', 'mixer 29', name='Tap tempo (Shift: auto)'))
    o.append(M('fx_depth', 'knob', 113.57, 219.54, 15.0, 15.5, 'fx_led_ring lit', '#2a6ff0', None, 'DEPTH', 'mixer 30', ring_dia=17.8, name='FX depth (wet/dry)', scale={'dots': 11, 'gap_mm': 1.3}))
    for nm, x in [('fx_paddle_left', 67.31), ('fx_paddle_right', 159.83)]:
        o.append(M(nm, 'paddle_lever', x, 209.97, (22.5, 8.3), 12.0, 'paddle_alu_led', '#3c7cff', None, 'FX ON', 'mixer 31', name='FX on paddle (up: latch, down: momentary)',
                   cap={'color': '#c3c6cb', 'finish': 'silver paddle with a blue light bar'}, well={'w': 33.75, 'd': 33.65, 'inner': 25.4}))
    for ch, x in [('ch3', 44.35), ('ch1', 90.41), ('ch2', 136.62), ('ch4', 182.88)]:
        n = ch[-1]
        o.append(M(f'cue_{ch}', 'button', x, 242.59, (13.1, 8.0), 2.5, 'rect', '#f2b6c0', None, 'STEM LEVEL', 'mixer 10', name=f'Channel {n} cue (Shift: stem level mode)', sublabel_color=SHIFT))
        # channel fader: caps shown where the maker render has them
        cy = {'ch3': 312.3, 'ch1': 272.4, 'ch2': 272.4, 'ch4': 312.3}[ch]
        o.append(M(f'fader_{ch}', 'channel_fader', x + 0.15, cy, None, 14.5, 'channel_precision_feel', None, n, None, 'mixer 11', name=f'Channel {n} fader (Precision Feel)',
                   slot={'x': round(MX + x + 0.15, 2), 'y0': 265.5, 'y1': 320.8, 'w': 2.0}, travel_mm=45,
                   cap={'w': 22.1, 'd': 11.8, 'h': 14.5, 'color': '#1f2023', 'finish': 'black cap with a grip groove and white index line'},
                   scale={'x0': round(MX + x - 12.1, 2), 'x1': round(MX + x + 12.2, 2), 'y0': 278.34, 'y1': 318.82, 'ticks': 10}, orientation='vertical',
                   note='printed scale 40.5 mm (10 ticks); slot opening seen 277.7..318.8 mm; travel 45 mm is an estimate (bonedo: 50 mm faders); cap position copied from the maker render'))
    o.append(M('crossfader', 'crossfader', 113.49, 354.75, None, 14.5, 'crossfader_mag', None, None, None, 'mixer 12', name='MAG FOUR crossfader (tension adjustable)',
               slot={'y': 354.75, 'x0': round(MX + 86.96, 2), 'x1': round(MX + 140.01, 2), 'w': 2.8}, travel_mm=45,
               cap={'w': 8.6, 'd': 20.8, 'h': 14.5, 'color': '#1f2023', 'finish': 'black fin cap, white index line', 'shape': 'fin'},
               scale={'x0': round(MX + 93.9, 2), 'x1': round(MX + 133.2, 2), 'y0': 342.6, 'y1': 367.0, 'ticks': 11}, orientation='horizontal',
               note='printed ticks span 39.3 mm; slot 53.1 mm long'))
    return o

controls = deck_controls('deck_left', 0.0) + mixer_controls() + deck_controls('deck_right', DR)
# headroom corrections found while overlaying (see verification/): none needed beyond the 0.6 mm tolerance

# ------------------------------------------------------------------ printed layer
def R(x0, y0, x1, y1, dx=0.0): return [round(x0 + dx, 2), y0, round(x1 + dx, 2), y1]
prints = []
for sec, dx, owner in [('deck_left', 0.0, 'maker logo'), ('deck_right', DR, 'software partner logo')]:
    prints += [
        {'id': f'{sec}.logo', 'kind': 'brand_mark', 'rect': R(102.25, 6.61, 144.0, 21.55, dx), 'note': owner + ', white print. Never reproduce.', 'section': sec, 'src': P6},
        {'id': f'{sec}.platter_index', 'kind': 'printed_box', 'rect': R(121.6, 26.6, 124.7, 33.0, dx), 'r': 1.2, 'color': '#eef0f4', 'note': 'white 12 o\'clock index mark above the platter', 'section': sec, 'src': P6},
        {'id': f'{sec}.stop_time_inset', 'kind': 'raised_inset', 'rect': R(11.13, 41.83, 35.68, 71.31, dx), 'r': 2.5, 'color': '#323438', 'section': sec, 'src': P6},
        {'id': f'{sec}.browse_inset', 'kind': 'raised_inset', 'rect': R(210.3, 5.1, 267.0, 37.9, dx), 'r': 2.5, 'color': '#323438', 'section': sec, 'src': P6},
        {'id': f'{sec}.stem_split_frame', 'kind': 'printed_frame', 'rect': R(239.4, 42.5, 257.4, 59.8, dx), 'r': 1.5, 'color': BLUE, 'section': sec, 'src': P6},
        {'id': f'{sec}.stem_link', 'kind': 'printed_line', 'rect': R(265.5, 59.8, 265.85, 94.6, dx), 'color': BLUE, 'section': sec, 'src': P6},
        {'id': f'{sec}.stem_link_top', 'kind': 'printed_line', 'rect': R(257.4, 59.6, 265.85, 59.95, dx), 'color': BLUE, 'section': sec, 'src': P6},
        {'id': f'{sec}.stem_icon_vocal', 'kind': 'printed_icon', 'rect': R(261.9, 71.4, 269.4, 78.9, dx), 'icon': 'mic', 'r': 0.8, 'color': BLUE, 'section': sec, 'src': P6},
        {'id': f'{sec}.stem_icon_inst', 'kind': 'printed_icon', 'rect': R(261.9, 94.5, 269.4, 102.0, dx), 'r': 0.8, 'color': BLUE, 'note': 'keyboard / instrument icon box', 'section': sec, 'src': P6},
        {'id': f'{sec}.pitch_up', 'kind': 'printed_icon', 'rect': R(258.9, 147.9, 263.4, 153.9, dx), 'icon': 'arrow_up', 'color': '#c9ccd2', 'section': sec, 'src': P6},
        {'id': f'{sec}.pitch_down', 'kind': 'printed_icon', 'rect': R(258.9, 247.3, 263.4, 253.3, dx), 'icon': 'arrow_down', 'color': '#c9ccd2', 'section': sec, 'src': P6},
        {'id': f'{sec}.pitch_zero', 'kind': 'printed_icon', 'rect': R(231.5, 197.6, 236.2, 203.6, dx), 'color': '#c9ccd2', 'section': sec, 'src': P6},
        {'id': f'{sec}.stems_box', 'kind': 'printed_box', 'rect': R(156.4, 270.1, 183.9, 274.1, dx), 'r': 0.6, 'color': BLUE, 'text': 'STEMS', 'text_color': '#ffffff', 'section': sec, 'src': P6},
        {'id': f'{sec}.param_title', 'kind': 'printed_text', 'rect': R(190.0, 270.0, 226.0, 274.4, dx), 'text': '\u25c0  PARAMETER  \u25b6', 'section': sec, 'src': P6},
        {'id': f'{sec}.pitch_bend_inset', 'kind': 'raised_inset', 'rect': R(229.78, 270.34, 267.0, 292.76, dx), 'r': 2.5, 'color': '#323438', 'section': sec, 'src': P6},
        {'id': f'{sec}.pitch_bend_title', 'kind': 'printed_text', 'rect': R(231.0, 271.0, 266.0, 275.0, dx), 'text': '\u2013  PITCH BEND  +', 'section': sec, 'src': P6},
        {'id': f'{sec}.key_title', 'kind': 'printed_text', 'rect': R(230.0, 296.0, 267.0, 300.4, dx), 'text': '\u25c0  KEY ADJUST  \u25b6', 'section': sec, 'src': P6},
        {'id': f'{sec}.loop_inset', 'kind': 'raised_inset', 'rect': R(189.22, 316.37, 226.71, 362.13, dx), 'r': 2.5, 'color': '#323438', 'section': sec, 'src': P6},
        {'id': f'{sec}.stems_frame', 'kind': 'printed_frame', 'rect': R(229.64, 317.97, 267.13, 362.13, dx), 'r': 2.0, 'color': BLUE, 'title': 'STEMS', 'bg': '#26272a', 'section': sec, 'src': P6},
        {'id': f'{sec}.platter_gap', 'kind': 'recess_ring', 'centre': [round(122.24 + dx, 2), 146.8], 'r0': 108.6, 'r1': 110.0, 'color': '#09090a', 'section': sec, 'src': P6},
    ]
mp = lambda x0, y0, x1, y1: [round(MX + x0, 2), y0, round(MX + x1, 2), y1]
prints += [
    {'id': 'mixer.chfx_frame', 'kind': 'printed_frame', 'rect': mp(5.52, 134.95, 186.69, 166.36), 'r': 2.5, 'color': '#8d9096', 'title': 'CHANNEL FX', 'bg': '#26272a', 'section': 'mixer', 'src': P19},
    {'id': 'mixer.sampler_frame', 'kind': 'printed_frame', 'rect': mp(190.83, 128.29, 214.77, 167.73), 'r': 2.5, 'color': '#8d9096', 'section': 'mixer', 'src': P19},
    {'id': 'mixer.fx_assign_frame_l', 'kind': 'printed_frame', 'rect': mp(15.31, 197.56, 33.57, 225.42), 'r': 2.0, 'color': '#8d9096', 'section': 'mixer', 'src': P19},
    {'id': 'mixer.fx_assign_frame_r', 'kind': 'printed_frame', 'rect': mp(193.57, 197.56, 211.93, 225.42), 'r': 2.0, 'color': '#8d9096', 'section': 'mixer', 'src': P19},
    {'id': 'mixer.fx_housing', 'kind': 'printed_fill', 'rect': mp(91.84, 171.17, 135.30, 191.97), 'r': 2.0, 'color': '#101012', 'section': 'mixer', 'src': P19, 'note': 'black frame around the Main FX OLED'},
    {'id': 'mixer.fx_paddle_plate_l', 'kind': 'printed_fill', 'rect': mp(54.6, 197.3, 80.0, 222.7), 'r': 1.5, 'color': '#0c0c0d', 'section': 'mixer', 'src': P19},
    {'id': 'mixer.fx_paddle_plate_r', 'kind': 'printed_fill', 'rect': mp(147.1, 197.3, 172.5, 222.7), 'r': 1.5, 'color': '#0c0c0d', 'section': 'mixer', 'src': P19},
    {'id': 'mixer.assign_line_left', 'kind': 'printed_line', 'rect': mp(49.3, 258.3, 84.9, 258.7), 'color': '#d9dbe0', 'section': 'mixer', 'src': P19, 'note': '3 ---- 1 channel order line'},
    {'id': 'mixer.assign_line_right', 'kind': 'printed_line', 'rect': mp(141.5, 258.3, 177.0, 258.7), 'color': '#d9dbe0', 'section': 'mixer', 'src': P19},
    {'id': 'mixer.ch_numbers', 'kind': 'printed_text', 'rect': mp(40.0, 254.0, 49.0, 260.0), 'text': '3', 'text_size': 3.0, 'section': 'mixer', 'src': P19},
    {'id': 'mixer.ch_numbers_1', 'kind': 'printed_text', 'rect': mp(86.0, 254.0, 95.0, 260.0), 'text': '1', 'text_size': 3.0, 'section': 'mixer', 'src': P19},
    {'id': 'mixer.ch_numbers_2', 'kind': 'printed_text', 'rect': mp(132.0, 254.0, 141.0, 260.0), 'text': '2', 'text_size': 3.0, 'section': 'mixer', 'src': P19},
    {'id': 'mixer.ch_numbers_4', 'kind': 'printed_text', 'rect': mp(178.4, 254.0, 187.4, 260.0), 'text': '4', 'text_size': 3.0, 'section': 'mixer', 'src': P19},
    {'id': 'mixer.fader_badge', 'kind': 'brand_mark', 'rect': mp(96.0, 252.0, 131.5, 263.0), 'note': 'fader product badge (two-line italic mark). Never reproduce.', 'section': 'mixer', 'src': P19},
    {'id': 'mixer.crossfader_badge', 'kind': 'brand_mark', 'rect': mp(20.0, 359.0, 62.0, 373.0), 'note': 'crossfader product badge. Never reproduce.', 'section': 'mixer', 'src': P19},
    {'id': 'mixer.model_name', 'kind': 'brand_mark', 'rect': mp(165.0, 359.0, 212.0, 371.0), 'note': 'model name print. Never reproduce.', 'section': 'mixer', 'src': P19},
]
for ch, x in [('ch3', 44.20), ('ch1', 90.41), ('ch2', 136.62), ('ch4', 182.88)]:
    prints.append({'id': f'mixer.stem_icon_{ch}', 'kind': 'printed_icon', 'rect': mp(x - 4.36, 322.06, x + 4.36, 330.78), 'r': 1.0, 'color': BLUE, 'icon': 'mic' if ch in ('ch1', 'ch2') else None, 'section': 'mixer', 'src': P19})
for nm, x in [('l', 67.3), ('r', 159.75)]:
    prints.append({'id': f'mixer.stem_split_box_{nm}', 'kind': 'printed_box', 'rect': mp(x - 10.0, 324.4, x + 10.0, 328.4), 'r': 1.0, 'color': BLUE, 'text': 'STEM-SPLIT', 'text_color': '#ffffff', 'section': 'mixer', 'src': P19})
    prints.append({'id': f'mixer.stem_split_line_{nm}', 'kind': 'printed_line', 'rect': mp(x - 18.7, 326.25, x + 18.7, 326.6), 'color': BLUE, 'section': 'mixer', 'src': P19})
for ch, x in CH.items():
    for k, (a0, a1) in enumerate([(122, 263), (274, 418)]):
        prints.append({'id': f'mixer.{ch}_fx_arc_{k + 1}', 'kind': 'printed_arc', 'centre': [round(MX + x, 2), 152.13], 'r': 11.3, 'from_deg': a0, 'to_deg': a1, 'line_mm': 1.1, 'color': '#c9cad6', 'section': 'mixer', 'src': P19,
                       'note': 'light grey arc around each Channel FX knob, open at the bottom with a small gap at the top (drawing p19 + top render)'})
# fader scales: long printed lines (the engine's own scale draws short end ticks only)
def ticks(y0, y1, n): return [round(y0 + i * (y1 - y0) / (n - 1), 2) for i in range(n)]
for sec, dx in [('deck_left', 0.0), ('deck_right', DR)]:
    for k, (a, b) in enumerate([(237.2, 246.2), (250.4, 259.4)]):
        prints.append({'id': f'{sec}.pitch_ticks_{k + 1}', 'kind': 'printed_lines', 'x': [round(a + dx, 2), round(b + dx, 2)], 'y': [150.87, 150.87], 'y_list': ticks(150.87, 251.06, 23), 'line_mm': 0.4, 'color': '#80838a', 'section': sec, 'src': P6})
for ch, x in [('ch3', 44.5), ('ch1', 90.56), ('ch2', 136.77), ('ch4', 183.03)]:
    for k, (a, b) in enumerate([(x - 12.1, x - 1.6), (x + 1.6, x + 12.2)]):
        prints.append({'id': f'mixer.fader_{ch}_ticks_{k + 1}', 'kind': 'printed_lines', 'x': [round(MX + a, 2), round(MX + b, 2)], 'y': [278.34, 278.34], 'y_list': ticks(278.34, 318.82, 10), 'line_mm': 0.4, 'color': '#80838a', 'section': 'mixer', 'src': P19})
prints.append({'id': 'mixer.crossfader_ticks', 'kind': 'printed_lines', 'x': [round(MX + 93.9 + i * 3.93, 2) for i in range(11)], 'y': [342.6, 367.0], 'line_mm': 0.4, 'color': '#80838a', 'section': 'mixer', 'src': P19})
prints.append({'id': 'mixer.fader_plate', 'kind': 'removable_plate', 'rect': [MX + 0.5, 233.4, round(MX + 226.06, 2), D], 'color': '#242528', 'section': 'mixer', 'src': TOPR,
               'screw_positions': [[287.2, 241.3], [391.8, 241.3], [494.6, 241.3], [287.2, 365.8], [494.6, 365.8]], 'note': 'fader plate, five visible screws (top render)'})
for i, t in enumerate(['0', '-12', '-15', '-18', '-21', '-24', '-30', '-36']):
    y = 62.94 + i * 5.02
    prints.append({'id': f'mixer.db_{i}_l', 'kind': 'printed_text', 'rect': mp(191.5, y - 1.4, 197.4, y + 1.4), 'text': t, 'text_size': 1.6, 'align': 'right', 'color': '#b9bcc2', 'section': 'mixer', 'src': P19})
    prints.append({'id': f'mixer.db_{i}_r', 'kind': 'printed_text', 'rect': mp(208.0, y - 1.4, 214.0, y + 1.4), 'text': t, 'text_size': 1.6, 'align': 'left', 'color': '#b9bcc2', 'section': 'mixer', 'src': P19})
for n, x in [('3', 74.9), ('1', 110.5), ('2', 146.2), ('4', 181.9)]:
    prints.append({'id': f'mixer.ch_label_{n}', 'kind': 'printed_text', 'rect': mp(x - 3, 47.0, x + 3, 54.0), 'text': n, 'text_size': 3.4, 'section': 'mixer', 'src': P19})

wells = [{'id': 'mixer.fx_paddle_well_l', 'rect': mp(50.43, 193.14, 84.19, 226.79), 'r': 2.5}, {'id': 'mixer.fx_paddle_well_r', 'rect': mp(142.95, 193.14, 176.71, 226.79), 'r': 2.5}]

# ------------------------------------------------------------------ faces
def fc(i, t, x, z, ref, src=P22, **k):
    c = {'id': f'front.{i}', 'type': t, 'surface': 'front', 'x': x, 'z': z, 'manual_ref': ref}; c.update(k)
    c.setdefault('conf', {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.8, 'size': 0.8}}); c['src'] = src; return c
front = {'face_mm': {'width': W, 'z0': FOOT, 'z1': TOP}, 'controls': [
    fc('mic2_on', 'switch', 45.82, 55.3, 'front 1', name='Mic 2 Off / On', style='mini_bat_toggle', w=4.5, hgt=7.3, protrude=9, label='MIC ON', positions=2),
    fc('mic2_level', 'knob', 73.24, 59.1, 'front 2', name='Mic 2 level', dia=12.2, protrude=12, style='small_pointer', label='LEVEL'),
    fc('mic2_high', 'knob', 103.26, 59.1, 'front 3', name='Mic 2 high EQ', dia=12.2, protrude=12, style='small_pointer', label='HIGH'),
    fc('mic2_low', 'knob', 133.13, 59.1, 'front 4', name='Mic 2 low EQ', dia=12.2, protrude=12, style='small_pointer', label='LOW'),
    fc('xf_tension', 'knob', 391.61, 75.8, 'front 5', name='Crossfader tension adjust (inside the recess under the fader-plate lip)', dia=10.8, protrude=6, style='alu smooth no_pointer', label=None, note='silver knob (front photo)'),
    fc('xf_assign_ch3', 'switch', 305.71, 38.1, 'front 6', name='Crossfader assign CH 3 (L / THRU / R)', shape='slide', style='slide_3pos', w=10.7, hgt=7.2, protrude=3, label='CH 3', positions=3),
    fc('xf_assign_ch1', 'switch', 350.17, 38.1, 'front 6', name='Crossfader assign CH 1', shape='slide', style='slide_3pos', w=10.7, hgt=7.2, protrude=3, label='CH 1', positions=3),
    fc('xf_contour', 'knob', 391.61, 43.1, 'front 7', name='Crossfader contour (slow .. fast)', dia=12.2, protrude=12, style='small_pointer', label='CROSSFADER CONTOUR'),
    fc('xf_assign_ch2', 'switch', 433.05, 38.1, 'front 6', name='Crossfader assign CH 2', shape='slide', style='slide_3pos', w=10.7, hgt=7.2, protrude=3, label='CH 2', positions=3),
    fc('xf_assign_ch4', 'switch', 477.51, 38.1, 'front 6', name='Crossfader assign CH 4', shape='slide', style='slide_3pos', w=10.7, hgt=7.2, protrude=3, label='CH 4', positions=3),
    fc('cue_mix', 'knob', 632.56, 59.1, 'front 8', name='Headphone cue mix (cue .. main)', dia=12.2, protrude=12, style='small_pointer', label='MIX'),
    fc('cue_level', 'knob', 662.57, 59.1, 'front 10', name='Headphone level', dia=12.2, protrude=12, style='small_pointer', label='LEVEL'),
    fc('split_cue', 'switch', 690.55, 54.1, 'front 9', name='Split cue on / off', shape='slide', style='slide_2pos', w=8.7, hgt=7.2, protrude=3, label='SPLIT CUE', positions=2),
    fc('phones_quarter', 'socket', 715.52, 55.6, 'front 11', name='Headphones 1/4 in (6.35 mm) TRS', dia=16.3, style='jack_6_35_metal_nut', label=None),
    fc('phones_mini', 'socket', 734.45, 51.6, 'front 11', name='Headphones 1/8 in (3.5 mm) TRS', dia=7.3, style='jack_3_5', label=None),
], 'prints': [
    {'id': 'front.mic2_frame', 'kind': 'printed_frame', 'rect_xz': [36.0, 37.6, 148.9, 74.8], 'r': 2, 'title': 'MIC 2', 'color': '#d8dadf', 'src': P22},
    {'id': 'front.headphones_frame', 'kind': 'printed_frame', 'rect_xz': [617.2, 37.6, 747.5, 74.8], 'r': 2, 'title': 'HEADPHONES', 'color': '#d8dadf', 'src': P22},
    {'id': 'front.lip_recess', 'kind': 'recess', 'rect_xz': [297.6, 63.1, 485.5, 88.4], 'r': 1.5, 'color': '#0b0b0c', 'src': P22, 'note': 'recess under the fader-plate lip; the tension knob sits in it'},
    {'id': 'front.brand_mark_left', 'kind': 'brand_mark', 'rect_xz': [187.9, 46.4, 242.3, 65.9], 'note': 'maker logo, white print. Never reproduce.', 'src': P22},
    {'id': 'front.brand_mark_right', 'kind': 'brand_mark', 'rect_xz': [555.0, 48.0, 620.0, 66.0], 'note': 'software partner logo, white print. Never reproduce.', 'src': P22},
    {'id': 'front.thru_marks', 'kind': 'note', 'text': 'L | | | R scales and THRU legends above each assign switch', 'src': P22},
]}
for x, t in [(305.71, 'CH 3'), (350.17, 'CH 1'), (433.05, 'CH 2'), (477.51, 'CH 4')]:
    front['prints'].append({'id': f'front.thru_{t[-1]}', 'kind': 'printed_text', 'x': x, 'z': 46.6, 'text': 'L  THRU  R', 'size': 1.5, 'src': P22})
front['prints'].append({'id': 'front.contour_scale', 'kind': 'printed_text', 'x': 391.61, 'z': 33.4, 'text': 'SLOW        FAST', 'size': 1.5, 'src': P22})

def rc(i, t, xr, z, ref, **k):
    c = {'id': f'rear.{i}', 'type': t, 'surface': 'rear', 'x': round(W - xr, 2), 'x_rear_view': xr, 'z': z, 'manual_ref': ref}; c.update(k)
    c.setdefault('conf', {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.8, 'size': 0.8}}); c['src'] = P23; return c
rear = {'face_mm': {'width': W, 'z0': FOOT, 'z1': TOP}, 'controls': [
    rc('power', 'button', 30.01, 50.7, 'rear 11', name='Power button', dia=16.2, style='round_push_metal_bezel', label='POWER', protrude=2),
    rc('ac_in', 'socket', 72.52, 50.7, 'rear 10', name='AC inlet IEC C14', w=23.8, hgt=15.7, flange_w=30.9, style='iec_c14', label='AC IN', print='100-240V~ 50/60Hz 150W'),
    rc('fan', 'socket', 120.73, 53.5, None, name='Cooling fan grille (40 mm)', dia=39.4, style='fan_grille', label=None, note='round grille with four spokes; not in the manual callouts'),
    rc('usb_b', 'socket', 249.89, 48.2, 'rear 9', name='USB port B (Type-B socket)', w=12.0, hgt=11.0, style='usb_b_orange_insert', label='USB B'),
    rc('usb_a', 'socket', 267.88, 48.2, 'rear 9', name='USB port A (Type-B socket)', w=12.0, hgt=11.0, style='usb_b_orange_insert', label='USB A'),
    rc('main_xlr_l', 'socket', 329.58, 54.9, 'rear 6', name='Main out XLR L (male)', dia=23.3, style='xlr_male_black', label='MAIN OUT'),
    rc('main_xlr_r', 'socket', 357.12, 54.9, 'rear 6', name='Main out XLR R (male)', dia=23.3, style='xlr_male_black', label=None),
    rc('stereo_mono', 'switch', 387.90, 49.1, 'rear 8', name='Main stereo / mono switch', shape='slide', style='slide_2pos_vertical', w=4.5, hgt=7.3, protrude=3, label=None, positions=2),
    rc('main_rca_l', 'socket', 401.32, 62.9, 'rear 5', name='Main out RCA L', dia=9.0, style='rca_white', label='MAIN OUT'),
    rc('main_rca_r', 'socket', 401.32, 49.0, 'rear 5', name='Main out RCA R', dia=9.0, style='rca_red', label=None),
    rc('booth_l', 'socket', 422.97, 68.0, 'rear 7', name='Booth / Zone 1/4 in TRS L', dia=14.2, style='jack_6_35_metal_hex_nut', label='BOOTH / ZONE'),
    rc('booth_r', 'socket', 422.97, 48.9, 'rear 7', name='Booth / Zone 1/4 in TRS R', dia=14.2, style='jack_6_35_metal_hex_nut', label=None),
    rc('line_phono_4', 'switch', 448.83, 49.1, 'rear 3', name='CH 4 line / phono switch', shape='slide', style='slide_2pos_vertical', w=4.5, hgt=7.3, protrude=3, label=None, positions=2),
    rc('ch4_rca_l', 'socket', 464.85, 62.9, 'rear 2', name='CH 4 input RCA L', dia=9.0, style='rca_white', label='CH 4'),
    rc('ch4_rca_r', 'socket', 464.85, 49.0, 'rear 2', name='CH 4 input RCA R', dia=9.0, style='rca_red', label=None),
    rc('ch3_rca_l', 'socket', 480.80, 62.9, 'rear 2', name='CH 3 input RCA L', dia=9.0, style='rca_white', label='CH 3'),
    rc('ch3_rca_r', 'socket', 480.80, 49.0, 'rear 2', name='CH 3 input RCA R', dia=9.0, style='rca_red', label=None),
    rc('ground', 'terminal', 495.56, 72.7, 'rear 4', name='Phono ground post', dia=8.4, protrude=9, style='ground', label=None),
    rc('line_phono_3', 'switch', 496.19, 49.1, 'rear 3', name='CH 3 line / phono switch', shape='slide', style='slide_2pos_vertical', w=4.5, hgt=7.3, protrude=3, label=None, positions=2),
    rc('mic2_in', 'socket', 526.48, 57.5, 'rear 1', name='Mic 2 input XLR / 1/4 in combo', dia=21.6, style='combo_black', label='MIC 2'),
    rc('mic1_in', 'socket', 553.95, 57.5, 'rear 1', name='Mic 1 input XLR / 1/4 in combo', dia=21.6, style='combo_black', label='MIC 1'),
], 'prints': [
    {'id': 'rear.brand_mark_partner', 'kind': 'brand_mark', 'rect_xz_rear_view': [155.4, 49.5, 228.2, 67.0], 'note': 'software partner logo. Never reproduce.', 'src': P23},
    {'id': 'rear.brand_mark_maker', 'kind': 'brand_mark', 'rect_xz_rear_view': [600.0, 44.7, 700.0, 68.1], 'note': 'maker logo and model name. Never reproduce.', 'src': P23},
    {'id': 'rear.power_print', 'kind': 'printed_text', 'x': W - 72.5, 'x_rear_view': 72.5, 'z': 37.5, 'text': '100-240V~ 50/60Hz 150W', 'size': 1.4, 'src': P23},
]}

# ------------------------------------------------------------------ assemble
d['schema_version'] = '1.1'; d['id'] = 'rane-performer'; d['generated'] = '2026-12-18'
d['identity'] = {'brand': 'RANE', 'model': 'PERFORMER', 'maker': 'inMusic Brands (RANE); made in Taiwan per the underside label (photo)', 'category': 'controller',
                 'decks': 4, 'platters': 2, 'mixer_channels': 4,
                 'year_released': T(2024, '3p', 'raw/pages/review-djhookup-rane-performer.txt', 'batch devices.json gives 2024; reviews in raw/pages are 2024'),
                 'naming': 'Show as "in the style of a 4-channel DJ controller with motorised platters"; never as the maker\'s or as affiliated.',
                 'use_rule': 'Show only as "in the style of". Never ship the maker\'s or partner\'s logos; brand_mark zones are listed so a renderer can leave them blank.',
                 'sibling': 'RANE FOUR (same body family: same width, deck plate width within 1.3 mm, same mixer plan; fixed jogs instead of motorised platters)',
                 'variants': []}
d['coordinate_system']['heights'] = f'h = height above the top face. The top face is {TOP} mm above the desk.'
d['coordinate_system']['joins'] = 'deck plate measured on manual p.6 (one deck, 2.9645 mm/pt); the right deck is the same plate moved 505.05 mm right; mixer on p.19 (2.1802 mm/pt) starts at x = 278.25 mm. Joins checked on the straight-on top render.'
d['confidence_tags'] = {'pub': 'stated by the maker', '3p': 'stated by a third party (review, dealer listing)', 'drw': 'measured on the maker\'s to-scale vector drawing (user guide), scaled by one published or render-measured size',
                        'photo': 'measured by us on an orthographic maker render that was scaled by a published dimension', 'est': 'estimate', 'mem': 'model memory, unchecked'}

B = d['body']
B['published'] = {
    'width_mm': T(783.3, 'pub', P50, '30.84 in; the guide also rounds to 783 mm'),
    'depth_mm': T(402.3, 'pub', P50, '15.84 in; guide 402 mm'),
    'height_mm': T(109.7, 'pub', P50, '4.32 in; guide 110 mm'),
    'weight_kg': T(12.8, 'pub', P50, '"including platters"; rane.com 12.79 kg / 28.20 lb'),
    'conflicts': ['Thomann lists 780 x 394 x 109 mm, Gear4music 780.2 x 402.3 x 103.6 mm, bonedo 783 x 402 x 109 mm, Digital DJ Tips 783 x 393 x 109 mm, Musician\'s Friend 783.3 x 402.3 x 109.7 mm (listed W x H x D); recorded, not forced.',
                  'Published depth 402.3 mm = 376.9 mm top face + 14.4 mm end-cap bumpers in front + about 11 mm of rear connectors and ground post (render).',
                  'Published height 109.7 mm = 90.5 mm top face + about 17.4 mm platter disc + feet tolerance (front render gives 107.9 mm to the disc top).']}
B['measured'] = {
    'top_face_width_mm': T(W, 'pub', TOPR, 'the top render is scaled so its body (end caps included) equals the published width: 1573.1 px, 2.0083 px per mm'),
    'top_face_depth_mm': T(D, 'photo', TOPR, 'rear edge to the deck front edge, 757.0 px; the deck drawing gives 377.0 mm at the width scale (0.03 % apart)'),
    'mixer_depth_with_lip_mm': T(384.3, 'drw', P19, 'fader plate lip reaches 7.4 mm past the deck front (render 383.9 mm)'),
    'deck_plate_width_mm': T(278.25, 'photo', TOPR, 'left edge to seam centre; FOUR 279.5'),
    'mixer_plate_width_mm': T(226.56, 'photo', TOPR, 'seam to seam; FOUR 224.7'),
    'top_face_above_desk_mm': T(TOP, 'photo', FRONTR, 'front render 91.0 mm to the front top edge; front drawing face 66.6 mm + 23.3 mm feet = 89.9 mm; mean used'),
    'foot_height_mm': T(FOOT, 'photo', FRONTR),
    'chassis_height_mm': T(round(TOP - FOOT, 1), 'photo', FRONTR),
    'overall_height_to_disc_top_mm': T(107.9, 'photo', FRONTR),
    'scale_checks': ['Deck drawing (p6) scaled by the render deck width 278.25 mm gives a depth of 377.0 mm against the render 376.9 mm (0.03 %).',
                     'Mixer drawing (p19) scaled by the render mixer width 226.56 mm gives 384.3 mm to the lip against the render 383.9 mm (0.1 %), and the deck front line at 376.95 mm (render 376.93).',
                     'Pitch scale 100.2 mm against bonedo\'s 10 cm pitch fader (0.2 %).',
                     'Platter 217.2 mm against bonedo\'s 8.5 in (215.9 mm, +0.6 %); grooved disc 176.9 mm against 7 in (177.8 mm, -0.5 %).',
                     'Platter screen 52.7 x 70.2 mm against a 3.5 in 4:3 panel (53.3 x 71.1 mm, -1.2 %).',
                     'Pads 28.6 x 21.8 mm outside, 25.5 x 18.7 mm face; no pad size is published in the saved pages (the first run\'s bonedo 27 x 20 mm is not in the saved text and is dropped).',
                     'Channel-fader scale 40.5 mm printed against bonedo\'s 50 mm faders (travel kept as a 45 mm estimate).',
                     'Crossfader to platter: bonedo says about 21 cm without saying between which points; the dossier gives 340 mm centre to centre and 232 mm to the platter edge, so it is not used as a check.',
                     'Maker top render vs dossier on 87 lit key and pad centres: mean 0.57 mm, median 0.47 mm, worst 1.6 mm; right deck sits 0.26 mm further right in the render than the left deck (verification/join-check.json).']}
B['silhouette_top'] = {'shape': 'rectangle with a trapezoid lip at the mixer front and two corner bumpers', 'corner_radius_mm': T(2.0, 'est', None),
    'outline_mm': [[0, 0], [W, 0], [W, D], [MX + 226.56 - 17.2, D], [MX + 226.56 - 25.8, D + 7.4], [MX + 25.8, D + 7.4], [MX + 17.2, D], [0, D]],
    'extras': 'end-cap bumpers stand 14.4 mm in front of the deck fronts at both outer corners, about 15 mm wide, set 4 mm in from the end (top render)'}
B['modules'] = [
    {'id': 'deck_left', 'rect': [0, 0, MX, D], 'color': '#28292c', 'note': 'one-piece black deck plate (Left Platter PCB TWPC23C00501 below)'},
    {'id': 'mixer_upper', 'rect': [MX, 0, MX + 226.56, 232.9], 'color': '#28292c', 'note': 'mixer plate down to the plate seam at y 232.9 mm (Top Mixer PCB TWPC23C00401)'},
    {'id': 'mixer_fader_plate', 'rect': [MX, 232.9, MX + 226.56, D], 'color': '#242528', 'note': 'removable fader plate with the faders; its front lip overhangs the front recess'},
    {'id': 'deck_right', 'rect': [MX + 226.56, 0, W, D], 'color': '#28292c', 'note': 'same layout as the left deck moved 505.05 mm right, not mirrored (Right Platter PCB TWPC23C00601)'}]
B['seams'] = [{'x': MX, 'y0': 0, 'y1': D, 'width_mm': 1.0, 'c': 'photo'}, {'x': round(MX + 226.56, 2), 'y0': 0, 'y1': D, 'width_mm': 1.0, 'c': 'photo'},
              {'y': 232.9, 'x0': MX, 'x1': round(MX + 226.56, 2), 'width_mm': 0.8, 'c': 'drw', 'note': 'mixer plate / fader plate seam'},
              {'front_face_x': 278.8, 'c': 'drw'}, {'front_face_x': 505.1, 'c': 'drw'}]
B['end_caps'] = {'count': 2, 'width_mm': T(20.1, 'drw', P22, 'end-cap face on the front drawing: four vertical bands over 20 mm'),
                 'front_projection_mm': T(14.4, 'photo', TOPR), 'bumper_width_mm': T(15.0, 'photo', TOPR),
                 'description': 'black end plates along each short side with four horizontal grooves; at the front each carries a vertical post (bumper) that stands 14.4 mm proud of the front face; maker logo large on the side (brand mark, not drawn)',
                 'material': T('moulded plastic or painted metal, satin black', 'est', None)}
B['front_fascia'] = {'height_mm': T(66.6, 'drw', P22), 'sections': 3,
                     'note': 'three flat panels; the mixer section has a 27 mm tall dark recess under the fader-plate lip (x 297.6..485.5) holding the crossfader tension knob; MIC 2 panel on the left deck front, HEADPHONES on the right'}
B['front_lip'] = {'polygon_xy_mm': [[MX, D], [MX + 17.2, D], [MX + 25.8, D + 7.4], [MX + 226.56 - 25.8, D + 7.4], [MX + 226.56 - 17.2, D], [MX + 226.56, D]],
                  'thickness_mm': T(2.5, 'photo', FRONTR), 'c': 'drw', 'src': P19, 'note': 'the fader plate extends 7.4 mm forward with 45-degree chamfered corners'}
B['feet'] = {'count': 4, 'diameter_mm': T(69.0, 'photo', FRONTR), 'height_mm': T(FOOT, 'photo', FRONTR),
             'shape': 'large round rubber isolation foot with a centre screw recess', 'material': T('rubber', 'est', None),
             'centres_mm': [{'x': 61.5, 'y': 52.5}, {'x': 721.8, 'y': 52.5}, {'x': 61.5, 'y': 322.0}, {'x': 721.8, 'y': 322.0}],
             'conf': {'x': 'photo', 'y': 'photo', 'note': 'x from the front render and the rear photo (61.5 / 721.8 mm); y from the perspective underside photo (thomann-19122819), +-4 mm'}}
B['underside'] = {'description': 'flat black plate with about 40 screws, a central compliance label, a vent grille near the front right; four large round feet (raw/photos-retailer/thomann-19122819_800.jpg)', 'c': 'photo'}
B['top_plate_finish'] = 'fine-texture matte black powder coat; white silk-screen legends, red shift legends, blue for stems; lighter grey raised insets around the browse, stop-time, pitch-bend and loop groups'
B.pop('side_insets', None)
B['engine'] = {'body_color': '#1d1e20', 'face_color': '#26272a', 'top_color': '#28292c', 'legend_color': '#e6e7ea', 'legend_dim_color': '#a3a6ac',
               'cheeks': {'thickness_mm': 4.0, 'color': '#18191b', 'ribs': 4, 'rib_h_mm': 1.4, 'rib_pitch_mm': 13.0, 'rib_z0_mm': 12.0, 'front_projection_mm': 0, 'overlap_mm': 4.0},
               'note': 'front bumpers, platters and the fader-plate lip are drawn by model/extra.js',
               'top_roughness': 0.78, 'body_roughness': 0.7}
d['materials'] = [
    {'part': 'chassis and top plates', 'material': T('metal chassis', 'pub', 'raw/pages/rane-com-performer-product-page-rendered.txt', '"From the metal chassis to the faders and platters..."'), 'finish': 'matte black, fine texture', 'color_hex': T('#28292c', 'photo', 'raw/photos-other/bonedo-performer-top.jpg')},
    {'part': 'end caps and bumpers', 'material': T('unknown', 'est', None), 'finish': 'satin black, four grooves', 'color_hex': T('#18191b', 'photo', 'raw/photos-eric/eric-3q-front-left.png')},
    {'part': 'platter', 'material': T('die-cast aluminium', 'pub', 'raw/pages/rane-com-performer-product-page-rendered.txt'), 'finish': 'dark top with a ring of silver dots, bright turned bevel ring', 'color_hex': T('#2b2c2f', 'photo', TOPR)},
    {'part': 'control disc', 'material': T('acrylic, magnetically held', 'pub', 'raw/pages/rane-com-performer-product-page-rendered.txt'), 'finish': 'gloss black with grooves', 'color_hex': T('#111113', 'photo', TOPR)},
    {'part': 'EQ knobs', 'material': T('plastic', 'est', None), 'finish': 'black body, white cap, white skirt ring', 'color_hex': T('#ecedf0', 'photo', TOPR)},
    {'part': 'trim and master knobs', 'material': T('plastic', 'est', None), 'finish': 'black body, grey cap', 'color_hex': T('#7d8188', 'photo', TOPR), 'note': 'spare part "Knob(EQ)(gray) PT121067703" (instrumentalparts)'},
    {'part': 'keys', 'material': T('translucent silicone/plastic caps, backlit', 'est', None), 'finish': 'white, blue, green, pink, lilac lit', 'color_hex': T('#e4e6ee', 'photo', TOPR)},
    {'part': 'pads', 'material': T('backlit rubber', 'est', None), 'finish': 'RGB lit', 'color_hex': T('#d0d4e0', 'photo', TOPR)},
    {'part': 'pitch fader caps', 'material': T('plastic, metal-look', 'est', None), 'finish': 'satin silver', 'color_hex': T('#b7babf', 'photo', TOPR)},
    {'part': 'channel and cross fader caps', 'material': T('plastic', 'est', None), 'finish': 'black', 'color_hex': T('#1f2023', 'photo', TOPR)},
    {'part': 'feet', 'material': T('rubber', 'est', None), 'finish': 'black', 'color_hex': T('#151516', 'photo', FRONTR)}]

S = d['specs']
S.update({
    'released': T('2024', '3p', 'raw/pages/review-djhookup-rane-performer.txt', 'DJ Hookup review dated July 2, 2024'),
    'launch_price_usd': T(1999, '3p', 'raw/pages/review-djhookup-rane-performer.txt', 'release price USD 1,999 (DJ Hookup, bonedo news: USD 1999 MAP); Crossfader GBP 1,999 / USD 1,999 / EUR 2,299; Digital DJ Tips USD 1999 / GBP 1999 / EUR 2095; bonedo test EUR 2,298; later street prices USD 1,899 (zZounds, Guitar Center, Musician\'s Friend) and USD 1,699 (gearnews affiliate box, Thomann bundles)'),
    'status': T('current', 'pub', 'raw/pages/rane-com-performer-product-page-rendered.txt'),
    'software': T(['Serato DJ Pro', 'VirtualDJ'], 'pub', 'raw/pages/serato-hardware-rane-performer.txt'),
    'decks': 4, 'mixer_channels': 4, 'standalone_mixer_inputs': 'channels 3 and 4 (line/phono RCA) and two mics',
    'jog': {'type': T('motorised high-torque die-cast aluminium platter with a magnetic acrylic disc', 'pub', 'raw/pages/rane-com-performer-product-page-rendered.txt'),
            'disc_in': T(7, 'pub', 'raw/pages/rane-com-performer-product-page-rendered.txt'),
            'platter_in': T(8.5, '3p', 'raw/pages/review-bonedo-rane-performer-test.txt', 'bonedo: 8.5 in platter carrying a 7 in disc; drawing 217.2 mm'),
            'display': T('3.5 in 320 x 240 colour LCD in the centre (portrait)', 'pub', GUIDE + '#page=49', 'guide p.6 still says "2 inch" (left over from the FOUR)'),
            'motor': T('Dual Shaft DD Motor MDDD2AYAH01 (spare part)', '3p', 'raw/pages/internals-instrumentalparts-rane-performer-parts.txt'),
            'torque': T('HIGH / LOW menu setting, no hardware control', 'pub', 'raw/pages/rane-support-rane-performer-adjusting-motor-torque.txt'),
            'speeds_rpm': T([33, 45], 'pub', P6, 'Shift + Pitch Bend -/+')},
    'pads': T('16 multi-colour backlit pads, 8 per deck, 9 modes each', 'pub', GUIDE + '#page=49'),
    'displays': T('2 x 320 x 240 colour LCD (platters); 9 x 128 x 32 monochrome OLED', 'pub', GUIDE + '#page=49'),
    'faders': T('1 MagFour tension-adjustable crossfader with contour; 4 Precision Feel channel faders with internal tension adjust; 2 pitch faders', 'pub', GUIDE + '#page=49'),
    'power': {'connection': T('IEC', 'pub', P50), 'voltage': T('100-240 V, 50/60 Hz', 'pub', P50), 'consumption_w': T(150, 'pub', P50)},
    'weight_kg': T(12.8, 'pub', P50)})
P48 = GUIDE + '#page=48'
for k in S['audio']: S['audio'][k]['src'] = P48
S['audio']['booth_out']['note'] = 'spec table lists max 8 Vrms, THD+N 0.004 %'
S['fx'] = T('29 Main FX (hardware FX engine), 4 knob-controlled Channel FX (Filter, Filter Roll, Noise, Flanger) per channel, plus Serato DJ software FX', 'pub', 'raw/pages/rane-com-performer-product-page-rendered.txt')
S['box_contents'] = T(['PERFORMER', 'USB cable', 'IEC power cable (region-specific)', '(2) clear plastic slip rings (pre-installed)', '(2) white felt slip rings (pre-installed)', 'Find Your Feel slip ring pack: (2) clear plastic and (2) black felt', 'display / vinyl cleaning cloth', 'sticker sheet', 'DeoxIT fader lube (2 mL)', 'Serato Pitch n Time DJ expansion pack voucher', 'poster', 'Quickstart Guide', 'safety and warranty pamphlet'], 'pub', GUIDE + '#page=4')
S['audio']['booth_outputs_note'] = 'spec table heads them "Booth Outputs (XLR)" on p.48, but the connector list (p.49), rear drawing and photos show 1/4 in TRS'
S.pop('jog_note', None)
d['io'] = [
    {'panel': 'rear', 'type': 'XLR male (balanced)', 'count': 2, 'role': 'Main out L/R'}, {'panel': 'rear', 'type': 'RCA pair', 'count': 1, 'role': 'Main out'},
    {'panel': 'rear', 'type': '1/4 in TRS (balanced)', 'count': 2, 'role': 'Booth / Zone L/R'}, {'panel': 'rear', 'type': 'RCA pair, line/phono switchable', 'count': 2, 'role': 'CH 3 and CH 4 inputs'},
    {'panel': 'rear', 'type': 'ground post', 'count': 1, 'role': 'Phono ground'}, {'panel': 'rear', 'type': 'XLR / 1/4 in combo', 'count': 2, 'role': 'Mic 1, Mic 2'},
    {'panel': 'rear', 'type': 'USB Type-B', 'count': 2, 'role': 'Computer A and B'}, {'panel': 'rear', 'type': 'IEC C14', 'count': 1, 'role': 'Mains'},
    {'panel': 'rear', 'type': 'push button', 'count': 1, 'role': 'Power'}, {'panel': 'rear', 'type': 'fan grille', 'count': 1, 'role': 'Cooling fan (motor drives)'},
    {'panel': 'front', 'type': '1/4 in TRS', 'count': 1, 'role': 'Headphones'}, {'panel': 'front', 'type': '1/8 in TRS', 'count': 1, 'role': 'Headphones'}]
IP = 'raw/pages/internals-instrumentalparts-rane-performer-parts.txt'
d['internals'] = {'summary': 'No teardown, service manual, schematic or exploded view is public. Board and part numbers come from the Instrumental Parts "Rane DJ Performer Spare Parts" category; photos saved for some parts.',
    'board_set': [{'name': n, 'part': p, 'c': '3p', 'src': IP, 'note': nt} for n, p, nt in [
        ('Top mixer PCB integration assembly', 'TWPC23C00401', 'photo saved (2891 px)'), ('Left platter PCB integration assembly', 'TWPC23C00501', 'photo saved'),
        ('Right platter PCB integration assembly', 'TWPC23C00601', 'no photo'), ('Rear PCB integration assembly', 'TWPC23C00301', 'photo saved'),
        ('3.5 in PCB integration assembly, left / right', 'TWPC23C00801 / TWPC23C00802', 'platter screen boards; no photo'), ('Pad PCB integration assembly', 'TWPC23C00701', 'no photo')]],
    'mechanical_parts': [{'name': n, 'part': p, 'c': '3p', 'src': IP, 'note': nt} for n, p, nt in [
        ('Dual shaft DD motor', 'MDDD2AYAH01', 'direct-drive platter motor; no photo'), ('Platter module [PERFORMER]', 'TWPT120290601', 'no photo'),
        ('Acrylic disc', 'NP612RAN229', 'photo saved'), ('Slip ring', 'TWNP612RAN156S', 'photo saved; glossy NP612RAN156 and black felt NM1204412 also sold'),
        ('TFT 3.5 in WJ35B6TWACDNN0 320*240 IPS', 'TFTWJ35B6TWACDN', 'platter screen panel; photo saved'), ('Start-Stop button', 'PT1210658', 'photo saved'),
        ('Small button / square button', 'PT1210667 / PT1210665', 'no photo'), ('Joystick', 'PT1210640', 'FX beat joystick'), ('EQ knob (grey)', 'PT121067703', 'no photo')]],
    'under_fader_plate': {'v': 'channel fader boards and the MAG FOUR crossfader module; maker support photo with the plate removed', 'c': 'pub', 'src': 'raw/internals/performer-fader-plate-removed-69162801254.png'},
    'not_known': ['main board position', 'motor driver board', 'power supply', 'wiring', 'bracing', 'platter bearing and sensor', 'fan size and position (rear grille only)']}
d['models_3d'] = {'exact_model': None,
    'note': 'One Sketchfab model of this unit exists ("Rane Performer Controller" by DDman1000, 120,474 faces, view-only, no licence). Not downloaded or used, per the rules.',
    'nearest': [{'url': 'https://sketchfab.com/3d-models/rane-performer-controller-efa12f65a76448b4b054e15243233f7d', 'owner': 'Sketchfab / DDman1000', 'notes': 'view-only, not downloadable, not used'}],
    'searched': ['Sketchfab', 'GrabCAD', 'Thingiverse', 'CGTrader (403)', 'TurboSquid (403)'],
    'technique_refs': 'built with the shared device engine plus model/extra.js (platter, screen, lip)'}
USED = {'manuals/performer-user-guide-v1.5.pdf': 'measuring source: vector drawings p6 (deck), p19 (mixer), p22 (front), p23 (rear); specs p48-50; box contents p4',
        'photos-official/serato-top-down-flat-xl.jpg': 'join and scale of deck + mixer drawings (2.0083 px/mm), colours, solved camera maker-top',
        'photos-official/serato-top-left-angle-xl.jpg': 'solved camera maker-34', 'photos-official/serato-front-xl.jpg': 'heights: top face, feet, platter top',
        'photos-other/bonedo-performer-top.jpg': 'solved camera photo-bonedo-top (real photo)', 'photos-eric/eric-3q-front-left.png': 'solved camera eric-34',
        'photos-eric/eric-top.png': 'solved camera eric-top', 'photos-eric/eric-front.png': 'solved camera eric-front', 'photos-eric/eric-rear.png': 'rear check, feet x',
        'photos-retailer/thomann-19122819_800.jpg': 'feet y positions (underside)'}
def clean(e):
    e = dict(e); n = e.get('notes') or ''
    if '[copied from rane-four dossier]' in n:
        n = n.replace(' [copied from rane-four dossier]', '').replace('SISTER UNIT ', '').replace(', for chassis comparison', '') + ' (entry first collected for the rane-four dossier)'
    e['notes'] = n
    if e.get('file') in USED: e['used_for'] = USED[e['file']]
    return e
src_json = [clean(e) for e in src_json]
have = {e.get('file') for e in src_json}
for f, view in [('photos-eric/eric-top.png', 'top'), ('photos-eric/eric-3q-front-left.png', '3/4 front-left'), ('photos-eric/eric-front.png', 'front'), ('photos-eric/eric-rear.png', 'rear')]:
    if f not in have:
        from PIL import Image
        im = Image.open(os.path.join(HERE, 'raw', f))
        src_json.append(clean({'file': f, 'url': None, 'page_url': None, 'kind': 'photo', 'view': view, 'source_type': 'user', 'owner': 'sent by Eric in the project (2026-12-17); product images, private',
                               'pixels': f'{im.width}x{im.height}', 'bytes': os.path.getsize(os.path.join(HERE, 'raw', f)), 'notes': 'likeness reference from Eric'}))
d['reference_files'] = [e for e in src_json if e.get('file')]
d['reference_links'] = [e for e in src_json if not e.get('file')]
d['gaps'] = [
    'No service manual, schematic, exploded view or teardown; internals are a part list only.',
    'No straight-on left or right end view; end-cap shape comes from the top render, the front drawing and two 3/4 photos.',
    'No published sizes for keys, knobs, pads or faders; all are read off the maker\'s vector drawings (about 0.3 mm on the page, 0.6 mm after the join).',
    'Channel fader travel (45 mm) is an estimate: the printed scale spans 40.5 mm and bonedo says 50 mm faders.',
    'Key, knob and cap heights are estimates read from the front render (+-1.5 mm).',
    'Foot positions front-to-back are +-4 mm (perspective underside photo).',
    'Lit colours are set by software; the model uses the maker render\'s colours.',
    'Platter screen content is our own generic drawing; the real unit shows the partner software\'s UI.',
    'Exact alloy, paint and plastics are not published.']

tp = d['top_panel']
tp['size_mm'] = [W, D]; tp['deck_translation_mm'] = DR; tp['controls'] = controls; tp['panels_and_prints'] = prints; tp['wells'] = wells
from collections import Counter
tp['counts'] = dict(Counter(c['type'] for c in controls)); tp['channel_order_left_to_right'] = [3, 1, 2, 4]
tp['print_source'] = 'legends and frames read from the user guide p.6 and p.19 vector pages; colours from the maker top render'
d['front_panel'] = front; d['rear_panel'] = rear
for side in ('left', 'right'):
    d[side + '_panel'] = {'size_mm': [round(D + 14.4, 1), round(TOP - FOOT, 1)], 'controls': [], 'prints': [
        {'id': f'{side}.end_cap', 'kind': 'note', 'text': 'satin black end cap, four horizontal grooves along its length, a front bumper post 15 mm wide standing 14.4 mm proud; no controls or connectors', 'src': 'raw/photos-eric/eric-3q-front-left.png'},
        {'id': f'{side}.logo', 'kind': 'brand_mark', 'rect_yz': [120.0, 40.0, 260.0, 75.0], 'note': 'large maker logo on the end cap (3/4 renders). Never reproduce.', 'src': 'raw/photos-official/serato-top-left-angle-xl.jpg'}],
        'note': 'y from the rear edge, z up from the desk. No straight-on end view exists; read from 3/4 renders and photos.'}
order = ['schema_version', 'id', 'generated', 'identity', 'coordinate_system', 'confidence_tags', 'body', 'materials', 'specs', 'io', 'top_panel', 'left_panel', 'right_panel', 'front_panel', 'rear_panel', 'internals', 'models_3d', 'reference_files', 'reference_links', 'gaps']
out = {k: d[k] for k in order}
json.dump(out, open(os.path.join(HERE, 'dossier.json'), 'w'), indent=1, ensure_ascii=False)
print('controls', len(controls), dict(Counter(c['section'] for c in controls)), 'front', len(front['controls']), 'rear', len(rear['controls']))
