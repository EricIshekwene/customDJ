"""Build dossier.json for the club media player (cdj-3000) from our own measurements.
All top-panel numbers come from the manual's vector drawing (p.1, scaled so the top face is the published 329 mm wide,
k = 1.4404553 mm per pt; see tools/features.py) unless tagged otherwise. Heights come from the maker's front and rear
renders (alpha silhouettes, 9.119 px per mm). usage: python3 -I tools/build_dossier.py dossier.json"""
import json, sys, math, datetime

MAN = 'raw/manuals/CDJ_3000_DRI1586A_manual_en.pdf'
P1, P14, P15, P16, P17, P83 = (f'{MAN}#page={n}' for n in (1, 14, 15, 16, 17, 83))
TOP = 'raw/photos-official/pioneerdj_CDJ-3000_top.webp'
FRONT = 'raw/photos-official/pioneerdj_CDJ-3000_front.webp'
REAR = 'raw/photos-official/pioneerdj_CDJ-3000_rear.webp'
ANGLE = 'raw/photos-official/pioneerdj_CDJ-3000_angle.webp'
FANG = 'raw/photos-official/pioneerdj_CDJ-3000_frontangle.webp'
PROD = 'raw/pages/pioneerdj_product_cdj-3000_black.txt'
NEWS = 'raw/pages/pioneerdj_news_2020_launch.txt'
W, D = 329.0, 424.1
TOPZ = 87.5                       # top face above the desk (front and rear renders)
TILT = 11.7                       # hood glass tilt (front render; checked by the solved cameras)
TAN = math.tan(math.radians(TILT))
def glass_z(y):                   # hood glass height above the desk at plan y (top edge y -21.0 at z 117.5)
    return 117.5 - (y + 21.0) * TAN
def wing_z(y):                    # browse wing top: about 2 mm under the glass plane
    return glass_z(y) - 2.0
r2 = lambda v: round(v, 2)

def conf(pos='drw', size='drw', h='est', tp=0.3, ts=0.3, th=1.0):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}

C = []
def ctl(id, type, name, x, y, ref, fn, src=P1, cf=None, **k):
    c = {'id': id, 'section': id.split('.')[0], 'type': type, 'name': name, 'x': r2(x), 'y': r2(y)}
    lab_y = k.pop('label_y', None); sub_y = k.pop('sublabel_y', None)
    c.update(k)
    half = (c.get('skirt_dia') or c.get('dia') or 0) / 2 if c.get('dia') else (c.get('d') or 0) / 2
    if lab_y is not None: c['label_gap_mm'] = r2(y - half - lab_y)
    if sub_y is not None: c['sublabel_gap_mm'] = r2(sub_y - y - half)
    c['manual_ref'] = ref; c['function'] = fn; c['surface'] = 'top'; c['conf'] = cf or conf(); c['src'] = src
    C.append(c); return c

# ---------------- hood: touch display, its keys and the source indicator ----------------
gl_front, gl_rear = 117.3, -21.0
slope = (gl_front - gl_rear) / math.cos(math.radians(TILT))
act_y0, act_y1 = 5.8, 114.6
s_front = (gl_front - act_y1) / math.cos(math.radians(TILT)); s_len = (act_y1 - act_y0) / math.cos(math.radians(TILT))
ctl('hood.display', 'display', '9-inch colour touch display (1280 x 720)', 164.55, gl_front - slope / 2, '21',
    'browse, waveforms, hot cue and loop info, settings; single touch', w=226.1, d=r2(slope),
    plan={'x0': 51.5, 'x1': 277.6, 'y0': gl_rear, 'y1': gl_front, 'note': 'glass outline seen from above (drw); the key strip y -21.0..1.0 and the screen bezel y 1.0..117.3 lie on one tilted glossy plane'},
    screen={'x': 164.55, 'y': r2(gl_front - s_front - s_len / 2), 'w': 199.5, 'd': r2(s_len), 'plan_y0': act_y0, 'plan_y1': act_y1, 'plan_d': 108.8},
    tilt_deg=TILT, raise_mm=r2(glass_z(gl_front) - TOPZ),
    housing={'w': 230.1, 'd': 153.9, 'color': '#0c0c0d', 'plan_x0': 49.4, 'plan_x1': 279.5, 'plan_y0': -29.2, 'plan_y1': 124.7},
    style='lcd_touch_tilted', accent='#2f8cff',
    diagonal_in={'v': 9, 'c': 'pub', 'src': P83},
    resolution={'v': '1280 x 720', 'c': '3p', 'src': 'raw/pages/review_digitaldjtips.txt'},
    touch={'v': 'touch, not multi-touch', 'c': '3p', 'src': 'raw/pages/review_digitaldjtips.txt'},
    notes=('y and d run along the tilted glass; the engine pivots the glass about its front edge (y 117.3). Active area in plan '
           'x 64.8..264.3, y 5.8..114.6 (199.5 x 108.8 mm; 199.5 x 111.1 along the slope; a 9-inch 16:9 panel is 199.2 x 112.1). '
           'Glass front edge z 89.0, rear top edge z 117.5 (published height 118).'),
    cf=conf('drw', 'drw', 'photo', 0.4, 0.5, 1.0))
for i, (key, txt, col, ref) in enumerate([('source', 'SOURCE', '#d9d9dc', '22'), ('browse', 'BROWSE', '#3aa3ff', '23'), ('tag_list', 'TAG LIST', '#3aa3ff', '24'),
                                          ('playlist', 'PLAY LIST', '#3aa3ff', '26'), ('search', 'SEARCH', '#3aa3ff', '27'), ('menu', 'MENU', '#e6e7ea', '28')]):
    y = -7.36
    ctl('hood.' + key, 'button', txt.title() + (' / UTILITY' if key == 'menu' else '') + ' button', 74.47 + 36.01 * i, y, ref,
        {'source': 'source screen', 'browse': 'browse screen', 'tag_list': 'tag list screen', 'playlist': 'playlist screen', 'search': 'search screen', 'menu': 'menu; hold: UTILITY'}[key],
        w=28.51, d=7.8, h=1.6, corner_r=1.0, shape='rounded_rect', style='text', cap_text=txt, light=col, cap_color='#2a2a2d' if key != 'source' else '#5d5e62',
        base_z=r2(glass_z(y) - TOPZ), tilt_deg=TILT, on_glass=True, hole={'w': 29.5, 'd': 8.8},
        note='drawing outline 28.51 x 7.80 (inner face 27.0 x 6.4); legend colours from the maker render (blue = lit page keys)',
        cf=conf('drw', 'drw', 'photo', 0.3, 0.3, 0.8))
ctl('hood.source_indicator', 'led_meter', 'SOURCE indicator', 164.53, -18.97, '25', 'lights in the colour set for the storage device in use, or in standby',
    w=43.38, d=1.76, style='indicator_strip', leds={'count': 1, 'pitch': 1, 'shape': 'rect', 'w': 43.38, 'd': 1.76, 'colors': ['#20b4ff'], 'lit': 1}, light='#20b4ff',
    base_z=r2(glass_z(-18.97) - TOPZ), tilt_deg=TILT, on_glass=True, cf=conf('drw', 'drw', 'photo', 0.3, 0.3, 0.8))

# ---------------- browse wing (right of the hood) ----------------
for key, txt, x, y, d, ref, fn in [('back', 'BACK', 286.4, 27.6, 13.5, '29', 'back one level; hold: top level'),
                                    ('tag_track', 'TAG TRACK|/ REMOVE', 302.7, 27.6, 13.5, '30', 'add the track to the tag list / remove it'),
                                    ('track_filter', 'TRACK|FILTER|- EDIT', 286.4, 88.0, 16.5, '32', 'track filter; hold: edit'),
                                    ('shortcut', 'SHORT|CUT', 302.7, 88.0, 16.5, '33', 'shortcut screen')]:
    ctl('wing.' + key, 'button', txt.replace('|', ' ').title() + ' button', x, y, ref, fn, w=14.2, d=d, h=2.2, corner_r=1.2, shape='rounded_rect', style='text',
        cap_text=txt.replace('|', '\n'), cap_color='#232326', base_z=r2(wing_z(y) - TOPZ), tilt_deg=TILT, on_wing=True,
        note='key outline read off the maker top render and the drawing (photo)', cf=conf('photo', 'photo', 'photo', 0.6, 0.6, 1.0), src=TOP)
ctl('wing.rotary_selector', 'encoder', 'Rotary selector (push)', 294.56, 57.62, '31', 'turn: scroll the list; push: enter / load',
    dia=17.5, ring_dia=49.82, h=r2(110.6 - wing_z(57.62)), style='encoder_large_ring knurled', base_z=r2(wing_z(57.62) - TOPZ), tilt_deg=TILT, on_wing=True,
    ring={'dia': 49.82, 'inner_dia': 46.02, 'collar_dia': 31.0, 'collar_inner_dia': 25.01, 'finish': 'dished black ring with a silver collar round the knob'},
    knob_top_dia=15.03, knob_top_offset_y=2.11,
    notes='drawing rings 49.82 / 46.02 / 31.00 / 25.01 mm round (294.56, 57.62); the knurled knob top (15.03 mm) shows 2.1 mm nearer the DJ in plan because the wing is tilted; knob top z 110.3..110.9 in the front render',
    cf=conf('drw', 'drw', 'photo', 0.3, 0.3, 1.0))

# ---------------- media column (left) ----------------
ctl('media.usb_port', 'socket', 'USB port (USB-A, storage)', 17.25, 16.19, '19', 'USB storage device, 5 V / 1 A', w=21.51, d=20.01, style='usb_a',
    opening={'w': 14.81, 'hgt': 7.65}, well={'w': 18.89, 'd': 13.35, 'x': 17.25, 'y': 15.67}, surround={'w': 21.51, 'd': 20.01, 'x': 17.25, 'y': 15.67})
ctl('media.usb_indicator', 'led_meter', 'USB indicator (lit frame round the port)', 17.25, 15.67, '20', 'blinks while the unit talks to the USB device',
    w=21.51, d=20.01, style='indicator_frame', frame_mm=1.3, leds={'count': 1, 'pitch': 1, 'shape': 'rect', 'w': 21.51, 'd': 20.01, 'colors': ['#11ccf3'], 'lit': 1}, light='#11ccf3',
    cf=conf('drw', 'drw', 'est', 0.3, 0.3, 0.5), note='the lit frame is the port surround; colour from the maker render')
ctl('media.usb_stop', 'button', 'USB STOP button', 36.96, 29.62, '18', 'stop using the USB device before removing it', dia=9.0, bezel_dia=13.2, hole_dia=13.2, h=2.0,
    shape='round', style='chrome_cap', legend_note='USB STOP legend is a print (media.usb_stop_text)', cf=conf('drw', 'drw', 'photo', 0.3, 0.3, 1.0))
ctl('media.sd_slot', 'socket', 'SD memory card slot', 24.75, 52.53, '17', 'SD memory card (SD, SDHC; up to 32 GB)', w=29.41, hgt=4.0, d=8.0, style='sd',
    surround={'w': 37.62, 'd': 22.81, 'x': 24.75, 'y': 54.13}, recess={'w': 35.01, 'd': 20.21}, note='slit about y 50.5..54.5 inside a 29.4 x 8.0 recess')
ctl('media.sd_indicator', 'led_meter', 'SD memory card indicator', 24.1, 60.0, '16', 'blinks while the unit talks to the SD card', w=24.0, d=1.2, style='indicator_bar',
    leds={'count': 1, 'pitch': 1, 'shape': 'rect', 'w': 24.0, 'd': 1.2, 'colors': ['#11a8f3'], 'lit': 1}, light='#11a8f3', cf=conf('photo', 'photo', 'est', 0.5, 0.5, 0.5), src=TOP)
ctl('media.time_mode', 'button', 'TIME MODE / AUTO CUE button', 24.75, 87.64, '15', 'elapsed / remaining time; hold: auto cue', dia=8.13, bezel_dia=9.5, hole_dia=9.5, h=2.0,
    shape='round', style='chrome_cap', legend_note='TIME MODE / AUTO CUE legends are prints', cf=conf('drw', 'drw', 'photo', 0.3, 0.3, 1.0))
ctl('media.slip', 'button', 'SLIP button', 14.75, 107.76, '13', 'slip mode on / off', w=15.51, d=8.5, h=2.5, corner_r=1.0, shape='rounded_rect', style='rect',
    cap_text='SLIP', light='#f0474a', hole={'w': 13.0, 'd': 6.0})
ctl('media.quantize', 'button', 'QUANTIZE button', 34.75, 107.76, '14', 'quantize on / off', w=15.51, d=8.5, h=2.5, corner_r=1.0, shape='rounded_rect', style='text',
    cap_text='QUANTIZE', light='#e4494b', cap_color='#1a1a1c')

# ---------------- hot cues ----------------
ctl('hotcue.call_delete', 'button', 'HOT CUE CALL / DELETE button', 18.75, 139.27, '12', 'call the hot cues saved on the track; hold: delete', w=23.01, d=13.0, h=2.5,
    corner_r=1.2, shape='rounded_rect', style='rubber chrome_inset', inset={'w': 9.0, 'd': 7.5, 'finish': 'chrome square with a bevel'}, cap_color='#1b1b1d')
HC = [('a', '#fc6161'), ('b', '#66f8f6'), ('c', '#cffa00'), ('d', '#d8a8fd'), ('e', '#54ff00'), ('f', '#fcb600'), ('g', '#00a5ff'), ('h', '#f2f343')]
for k, (L, col) in enumerate(HC):
    ctl('hotcue.' + L, 'button', f'HOT CUE {L.upper()} button', 60.16 + 29.81 * k, 139.27, '12', f'set / play hot cue {L.upper()}', w=22.51, d=13.51, h=2.5, corner_r=1.2,
        shape='rounded_rect', style='hot_cue', light=col, cap_color='#1b1b1d', face={'w': 20.01, 'd': 10.5},
        letter={'text': L.upper(), 'x': r2(53.12 + 29.81 * k), 'y': 136.59, 'h': 2.4}, bar={'x0': r2(51.96 + 29.81 * k), 'x1': r2(68.33 + 29.81 * k), 'y0': 142.37, 'y1': 143.17},
        photo_color=col, note='dark key; lit letter at the top left and a lit colour bar (16.4 x 0.8) near the front edge; colours as the maker render shows them (user-assignable)')

# ---------------- loop and beat jump ----------------
ctl('loop.in', 'button', 'LOOP IN / CUE (IN ADJUST) button', 17.15, 163.88, '9', 'loop in point / cue; hold: adjust', dia=14.21, bezel_dia=18.21, hole_dia=16.21, h=3.0,
    shape='round', style='lit_dome', light='#ffb01e', label='IN/CUE', label_y=151.96, cf=conf('drw', 'drw', 'est', 0.3, 0.3, 1.0))
ctl('loop.out', 'button', 'LOOP OUT (OUT ADJUST) button', 42.66, 163.88, '10', 'loop out point; hold: adjust', dia=14.21, bezel_dia=18.21, hole_dia=16.21, h=3.0,
    shape='round', style='lit_dome', light='#ffb01e', label='OUT', label_y=151.98)
ctl('loop.reloop', 'button', 'RELOOP / EXIT button', 73.17, 163.88, '11', 'reloop / exit the loop', dia=10.79, bezel_dia=17.01, hole_dia=13.0, h=2.5, shape='round',
    style='dark_dome', led_dot={'dia': 4.0, 'color': '#ffad00'}, label='RELOOP/EXIT', label_y=151.98)
ctl('loop.beat4', 'button', '4 BEAT LOOP (1/2X) button', 17.15, 190.39, '7', '4-beat loop; during a loop: halve', dia=10.79, bezel_dia=12.0, hole_dia=12.0, h=2.5, shape='round',
    style='round_text', cap_text='4', light='#f5a300', cap_color='#151517')
ctl('loop.beat8', 'button', '8 BEAT LOOP (2X) button', 42.66, 190.39, '8', '8-beat loop; during a loop: double', dia=10.79, bezel_dia=12.0, hole_dia=12.0, h=2.5, shape='round',
    style='round_text', cap_text='8', light='#f5a300', cap_color='#151517')
ctl('beatjump.back', 'button', 'BEAT JUMP back button', 17.15, 214.20, '6', 'jump back by the set beats', w=15.51, d=13.0, h=2.5, corner_r=1.2, shape='rounded_rect',
    style='icon', cap_icon='arrow_left', cap_color='#1b1b1d', hole={'w': 12.0, 'd': 10.5})
ctl('beatjump.fwd', 'button', 'BEAT JUMP forward button', 42.66, 214.20, '6', 'jump forward by the set beats', w=15.51, d=13.0, h=2.5, corner_r=1.2, shape='rounded_rect',
    style='icon', cap_icon='arrow_right', cap_color='#1b1b1d', hole={'w': 12.0, 'd': 10.5})

# ---------------- direction, search, transport ----------------
ctl('transport.direction', 'paddle_lever', 'DIRECTION FWD / REV / SLIP REV lever', 19.0, 246.6, '5', 'forward / reverse / slip reverse playback',
    w=12.9, d=13.0, h=13.5, cap={'color': '#2a2a2d'}, frame={'w': 38.82, 'd': 23.61, 'x': 27.15, 'y': 248.21}, housing={'x0': 11.25, 'x1': 25.65, 'y0': 236.8, 'y1': 259.6},
    positions=['SLIP REV', 'FWD', 'REV'], position=1, light='#f0474a', style='direction_lever',
    notes='lever cap 12.9 mm wide and 13.5 mm above the top face in the front render; shown at FWD as in the render',
    cf=conf('drw', 'photo', 'photo', 0.6, 0.6, 1.0))
for key, x, y, icon, ref, fn in [('track_search_back', 17.15, 285.23, 'prev', '4', 'previous track'), ('track_search_fwd', 37.16, 285.23, 'next', '4', 'next track'),
                                  ('search_back', 17.15, 312.04, 'rew', '3', 'search backward'), ('search_fwd', 37.16, 312.04, 'ffw', '3', 'search forward')]:
    ctl('transport.' + key, 'button', key.replace('_', ' ').upper().replace('BACK', '(back)').replace('FWD', '(forward)') + ' button', x, y, ref, fn,
        dia=12.53, bezel_dia=15.41, hole_dia=14.01, h=2.5, shape='round', style='chrome_cap', cap_icon=icon, icon_color='#f5a300')
ctl('transport.cue', 'button', 'CUE button', 27.15, 350.37, '2', 'cue', dia=36.21, h=2.0, shape='round', style='transport_metal_cap', light='#ffa21a', cap_color='#7e7e80',
    cap_text='CUE', ring_width_mm=3.0, ring_dia=36.21, cap_dia=29.91, hole_dia=31.61, cf=conf('drw', 'drw', 'photo', 0.3, 0.3, 1.0))
ctl('transport.play', 'button', 'PLAY / PAUSE button', 27.15, 396.38, '1', 'play / pause', dia=36.21, h=2.0, shape='round', style='transport_metal_cap', light='#2ee23a',
    cap_color='#7e7e80', cap_icon='play_pause', ring_width_mm=3.0, ring_dia=36.21, cap_dia=29.91, hole_dia=31.61, label='PLAY / PAUSE', label_y=374.8,
    cf=conf('drw', 'drw', 'photo', 0.3, 0.3, 1.0))

# ---------------- right column ----------------
ctl('right.vinyl_speed', 'knob', 'VINYL SPEED ADJ. TOUCH / BRAKE knob', 301.86, 139.5, '34', 'how fast playback stops and starts when the jog is touched / released',
    dia=11.0, skirt_dia=12.0, h=13.0, style='knob chrome_top pointer', scale={'dots': 9, 'gap_mm': 2.9}, angle_deg=0, legend_note='VINYL SPEED ADJ. / TOUCH / BRAKE legends are prints',
    cf=conf('drw', 'drw', 'est', 0.4, 0.6, 2.0))
ctl('right.cue_loop_call_back', 'button', 'CUE / LOOP CALL back button', 210.73, 163.88, '35', 'call the previous saved cue / loop', dia=8.17, bezel_dia=9.4, hole_dia=9.4, h=2.0,
    shape='round', style='chrome_cap', cap_icon='arrow_left', icon_color='#f5a300')
ctl('right.cue_loop_call_fwd', 'button', 'CUE / LOOP CALL forward button', 228.73, 163.88, '35', 'call the next saved cue / loop', dia=8.17, bezel_dia=9.4, hole_dia=9.4, h=2.0,
    shape='round', style='chrome_cap', cap_icon='arrow_right', icon_color='#f5a300')
ctl('right.delete', 'button', 'DELETE button', 250.25, 163.88, '36', 'delete the called cue / loop', dia=11.0, bezel_dia=15.01, hole_dia=13.0, h=2.0, shape='round', style='dark_dome',
    label='DELETE', label_y=151.97)
ctl('right.memory', 'button', 'MEMORY button', 268.25, 163.88, '37', 'save a cue / loop point', dia=8.18, bezel_dia=9.5, hole_dia=9.5, h=2.0, shape='round', style='dark_dome',
    label='MEMORY', label_y=151.97)
ctl('right.vinyl_cdj_indicator', 'led_meter', 'VINYL / CDJ indicator', 294.3, 163.88, '39', 'shows the jog mode: VINYL (blue) or CDJ (green)', w=19.0, d=12.7,
    style='indicator_words', words=[{'text': 'VINYL', 'color': '#2fa8ff', 'y': 161.0}, {'text': 'CDJ', 'color': '#a8e22d', 'y': 166.9}],
    leds={'count': 2, 'pitch': 5.9, 'shape': 'rect', 'w': 12.0, 'd': 2.4, 'colors': ['#2fa8ff', '#a8e22d'], 'lit': 2}, light='#2fa8ff',
    frame={'w': 38.22, 'd': 15.71, 'x': 301.86, 'y': 163.88, 'inner_w': 35.21, 'inner_d': 12.7, 'divider_x': 305.06}, cf=conf('drw', 'drw', 'est', 0.4, 0.4, 0.5))
ctl('right.jog_mode', 'button', 'JOG MODE button', 311.87, 163.88, '38', 'VINYL / CDJ jog mode', w=12.0, d=9.5, h=2.5, corner_r=1.0, shape='rounded_rect', style='text',
    cap_text='JOG\nMODE', cap_color='#1b1b1d', hole={'w': 13.0, 'd': 10.5})
ctl('right.jog_adjust', 'knob', 'JOG ADJUST knob', 255.55, 193.89, '40', 'jog weight, LIGHT to HEAVY', dia=10.3, skirt_dia=11.31, h=12.0, style='knob chrome_top pointer',
    scale={'dots': 9, 'gap_mm': 2.6}, label='JOG ADJUST', label_y=181.17, cf=conf('drw', 'drw', 'est', 0.3, 0.3, 2.0))
ctl('right.beat_sync', 'button', 'BEAT SYNC / INST.DOUBLES button', 291.86, 193.09, '43', 'beat sync; hold: instant doubles', w=12.0, d=9.5, h=2.5, corner_r=1.0,
    shape='rounded_rect', style='text', cap_text='BEAT\nSYNC', cap_color='#1b1b1d', hole={'w': 13.0, 'd': 10.5})
ctl('right.master', 'button', 'MASTER button', 311.87, 193.09, '41', 'make this player the tempo master', w=12.0, d=9.5, h=2.5, corner_r=1.0, shape='rounded_rect', style='text',
    cap_text='MASTER', light='#f5a300', cap_color='#1b1b1d', hole={'w': 13.0, 'd': 10.5})
ctl('right.key_sync', 'button', 'KEY SYNC button', 301.86, 209.5, '42', 'match the key of the master', w=18.0, d=5.0, h=2.5, corner_r=1.0, shape='rounded_rect', style='text',
    cap_text='KEY SYNC', light='#2f9bff', cap_color='#1b1b1d', hole={'w': 19.0, 'd': 6.0})
ctl('right.tempo_range', 'button', 'TEMPO +-6 / +-10 / +-16 / WIDE button', 301.87, 242.71, '44', 'tempo range', dia=8.04, bezel_dia=9.3, hole_dia=9.3, h=2.0, shape='round',
    style='chrome_cap')
ctl('right.master_tempo', 'button', 'MASTER TEMPO button', 301.87, 266.72, '45', 'master tempo (key lock) on / off', dia=8.04, bezel_dia=9.3, hole_dia=9.3, h=2.0, shape='round',
    style='chrome_cap', led_dot={'dia': 3.0, 'color': '#ef484a'}, light='#ef484a')
ctl('right.tempo', 'pitch_fader', 'TEMPO slider', 301.87, 342.96, '46', 'tempo; minus at the rear, plus toward the DJ', slot={'x': 301.87, 'y0': 289.73, 'y1': 396.18, 'w': 2.0},
    travel_mm=100, cap={'w': 17.5, 'd': 20.0, 'h': 10.1, 'color': '#1c1c1e', 'finish': 'black, ribbed, with a white centre line', 'line_color': '#d9d9dc'},
    scale={'x0': 292.86, 'x1': 310.86, 'y0': 292.96, 'y1': 392.96, 'ticks': 51, 'pitch_mm': 2.0, 'labels': [], 'major_every': 5},
    well={'rect': [289.52, 278.48, 314.23, 407.44], 'r': 2.5}, h=10.1, shape='slot', style='pitch_100', legend_note='TEMPO legend below the slider is a print', orientation='vertical',
    cf=conf('drw', 'drw', 'photo', 0.3, 0.3, 1.0), note='housing 24.71 x 128.96 mm; scale 51 ticks at 2.00 mm (every 5th long) on both sides of the slot; "-", "0", "+" and a dotted column at x 287.36')
ctl('right.tempo_reset_indicator', 'led_meter', 'TEMPO RESET indicator', 282.76, 342.95, '47', 'lights when tempo reset is on', w=5.0, d=1.6, style='indicator_bar',
    leds={'count': 1, 'pitch': 1, 'shape': 'rect', 'w': 5.0, 'd': 1.6, 'colors': ['#a1ea24'], 'lit': 1}, light='#a1ea24')
ctl('right.tempo_reset', 'button', 'TEMPO RESET button', 270.95, 342.95, '48', 'return the tempo to 0 % whatever the slider says', dia=7.61, bezel_dia=13.61, hole_dia=9.0, h=2.0,
    shape='round', style='chrome_cap')

# ---------------- jog ----------------
ctl('jog.wheel', 'jog_wheel', 'Jog wheel with centre display and ring illumination', 164.51, 280.93, '49, 50', 'scratch / pitch bend / search; touch-sensitive top',
    dia=208.09, top_dia=174.37, h=17.8, display_dia=50.5, recess_dia=221.69, style='jog_scalloped_display', scallops=24, scallop_len_mm=17.2,
    scallop={'count': 24, 'len_mm': 17.2, 'wid_mm': 13.0, 'r_mm': 94.75, 'first_deg': 8.0, 'step_deg': 15.0, 'orientation': 'long axis tangential'},
    bumps={'count': 72, 'w_mm': 3.5, 'd_mm': 2.5, 'rings': [{'r': 89.7, 'da': -1.5}, {'r': 94.8, 'da': 0.0}, {'r': 99.95, 'da': 1.67}], 'first_deg': 0.5, 'step_deg': 15.0,
           'note': 'three small bumps in each gap between two scallops'},
    bevel_ring={'outer_dia': 221.69, 'inner_dia': 208.09, 'color': '#a1a1a1', 'finish': 'polished silver bevel set into the top plate'},
    rim={'cone_r0': 104.0, 'cone_r1': 87.2, 'cone_h': 14.8, 'band_h0': 14.8, 'band_h1': 17.8, 'band_color': '#bdbec2', 'cone_color': '#393939',
         'note': 'conical ring with the finger scallops from the panel (r 104) up to r 87.2 at 14.8 mm; a vertical metal band 14.8..17.8 mm; platter top at 17.8 mm'},
    top_finish='gloss', top_color='#141416', ring_count=60, top_material='acrylic, slightly grooved (3p)',
    display_window={'round_dia': 50.5, 'band_w': 70.6, 'band_d': 29.0, 'legend_ring_r': 30.4, 'dark_disc_dia': 74.0},
    centre_print={'legends': [{'text': 'MODE', 'deg': -90, 'color': '#a9a9ad'}, {'text': 'SLIP', 'deg': -138, 'color': '#e8413c'}, {'text': 'VINYL', 'deg': -42, 'color': '#2d9be0'},
                              {'text': 'SYNC', 'deg': 138, 'color': '#f2f2f4'}, {'text': 'BEAT SYNC', 'deg': 90, 'color': '#a9a9ad'}, {'text': 'MASTER', 'deg': 42, 'color': '#f39c1e'}],
                  'r': 30.4, 'note': 'printed round the centre display on the platter'},
    display_accent='#1e8fe0', led_ring={'inner_dia': 172.6, 'outer_dia': 174.37, 'color': '#1c74ff', 'note': 'jog ring illumination (platter edge), colour settable'},
    touch='touch-sensitive top', jog_dia_pub={'v': 206, 'unit': 'mm', 'c': '3p', 'src': 'raw/pages/review_bonedo_test_de.txt', 'note': 'drawing: 208.1 mm (+1.0 %)'},
    display_size_3p={'v': '3.5 in', 'c': '3p', 'src': 'raw/pages/review_digitaldjtips.txt', 'note': 'the window we measure is a 50.5 mm round part plus a 70.6 x 29.0 band'},
    profile='rotating part 208.1 mm at the panel inside a 221.7 mm silver bevel ring; a conical scallop ring (24 oval scallops, 72 small bumps) rises to a 174.4 mm platter 17.8 mm above the panel, with a thin metal edge band 14.8..17.8 mm',
    cf=conf('drw', 'drw', 'photo', 0.3, 0.5, 1.0))

# ---------------- printed layer ----------------
PP = []
def pr(id, kind, src=P1, c='drw', **k):
    p = {'id': id, 'kind': kind}; p.update(k); p['c'] = c; p['src'] = src; PP.append(p); return p
def txt(id, text, rect, size=None, color=None, align=None, **k):
    kw = {'rect': [r2(v) for v in rect], 'text': text}
    if size: kw['text_size'] = size
    if color: kw['color'] = color
    if align: kw['align'] = align
    kw.update(k); return pr(id, 'printed_text', **kw)
LG, DIM = '#e6e7ea', '#a4a4a8'
# media
pr('media.usb_surround', 'printed_fill', rect=[6.5, 5.66, 28.0, 25.67], r=1.6, color='#3a3a3d')
pr('media.sd_surround', 'printed_fill', rect=[5.94, 42.73, 43.56, 65.54], r=1.8, color='#121213')
pr('media.sd_recess', 'printed_fill', rect=[10.05, 48.53, 39.46, 56.53], r=0.8, color='#070708')
txt('media.usb_5v', '5V \u2393 1A', [11.84, 27.38, 22.65, 29.43], 1.9)
txt('media.usb_stop_text', ['USB', 'STOP'], [32.5, 15.06, 41.61, 21.18], 2.3)
pr('media.usb_stop_dash', 'printed_line', rect=[35.46, 12.81, 38.46, 13.61])
pr('media.laptop_icon', 'printed_frame', rect=[34.4, 6.3, 39.4, 9.0], r=0.3, line_mm=0.35, note='laptop pictogram drawn as its screen outline')
pr('media.laptop_base', 'printed_line', rect=[33.6, 9.2, 40.2, 9.6])
txt('media.sd_text', 'SD', [26.35, 69.1, 30.91, 71.72], 2.4)
pr('media.sd_icon', 'printed_frame', rect=[19.32, 67.54, 23.97, 73.3], r=0.5, line_mm=0.35, note='SD card pictogram drawn as its outline')
txt('media.time_mode_text', ['TIME', 'MODE'], [10.19, 86.21, 18.35, 91.23], 1.95)
txt('media.auto_cue_text', ['AUTO', 'CUE'], [31.18, 86.17, 38.84, 91.22], 1.95)
pr('media.time_mode_dot', 'printed_fill', rect=[13.87, 83.51, 14.67, 84.31], color=LG)
pr('media.auto_cue_dash', 'printed_fill', rect=[33.51, 83.52, 36.51, 84.32], color=LG)
# hot cue
txt('hotcue.call_text', '\u2022 CALL /', [7.26, 128.36, 17.23, 130.47], 2.0)
pr('hotcue.delete_box', 'printed_frame', rect=[18.4, 127.75, 29.55, 131.1], r=0.8, line_mm=0.3)
txt('hotcue.delete_text', 'DELETE', [18.82, 128.41, 29.13, 130.42], 1.95)
txt('hotcue.title', 'HOT CUE', [156.63, 128.15, 172.36, 130.77], 2.5)
pr('hotcue.line_left', 'printed_line', rect=[49.46, 129.11, 154.13, 129.81], color='#c9c9cc')
pr('hotcue.line_right', 'printed_line', rect=[174.84, 129.11, 279.55, 129.81], color='#c9c9cc')
pr('hotcue.call_link', 'printed_line', rect=[33.75, 139.09, 45.41, 139.49], color='#c9c9cc')
# loop
for i, (x0, x1) in enumerate([(27.45, 32.35), (52.96, 63.06), (82.47, 97.44)]): pr(f'loop.link_{i + 1}', 'printed_line', rect=[x0, 163.68, x1, 164.08], color='#c9c9cc')
txt('loop.title', 'LOOP', [99.44, 162.57, 108.73, 165.19], 2.5)
pr('loop.in_adjust', 'printed_box', rect=[8.65, 174.48, 25.66, 178.48], r=1.0, color='#d8d8db', text='IN ADJUST', text_color='#121214', text_size=1.8)
pr('loop.out_adjust', 'printed_box', rect=[32.66, 174.48, 52.67, 178.48], r=1.0, color='#d8d8db', text='OUT ADJUST', text_color='#121214', text_size=1.8)
for i, (x0, x1) in enumerate([(24.35, 35.45), (49.86, 61.38)]): pr(f'loop.beat_link_{i + 1}', 'printed_line', rect=[x0, 190.19, x1, 190.59], color='#c9c9cc')
txt('loop.beat_loop_title', 'BEAT LOOP', [63.38, 189.08, 82.86, 191.7], 2.5)
pr('loop.half_box', 'printed_box', rect=[13.15, 197.89, 21.15, 201.89], r=1.0, color='#d8d8db', text='1/2X', text_color='#121214', text_size=1.8)
pr('loop.double_box', 'printed_box', rect=[38.66, 197.89, 46.66, 201.89], r=1.0, color='#d8d8db', text='2X', text_color='#121214', text_size=1.8)
txt('beatjump.title', ['BEAT', 'JUMP'], [25.58, 211.11, 34.3, 217.42], 2.4)
# direction, search, transport
txt('transport.direction_title', 'DIRECTION', [18.04, 231.35, 36.46, 233.97], 2.5)
pr('transport.direction_frame', 'printed_fill', rect=[7.74, 236.4, 46.56, 260.02], r=2.0, color='#111112', note='dark frame of the lever (38.82 x 23.61)')
pr('transport.direction_window', 'printed_fill', rect=[27.85, 237.9, 45.3, 258.6], r=1.0, color='#1d1d1f')
txt('transport.slip_rev', 'SLIP REV', [29.69, 241.06, 43.11, 243.36], 2.2)
txt('transport.fwd', 'FWD', [32.8, 246.94, 40.32, 249.44], 2.4)
txt('transport.rev', 'REV', [32.9, 252.4, 40.1, 254.9], 2.4, color='#f0474a', c='photo', src=TOP)
txt('transport.track_search_title', 'TRACK SEARCH', [13.91, 271.52, 40.38, 274.08], 2.5)
txt('transport.search_title', 'SEARCH', [20.0, 298.23, 34.29, 300.9], 2.6)
pr('transport.track_search_frame', 'printed_fill', rect=[7.94, 276.03, 46.36, 294.44], r=9.2, color='#0e0e0f', note='capsule frame 38.42 x 18.41')
pr('transport.search_frame', 'printed_fill', rect=[7.94, 302.84, 46.36, 321.25], r=9.2, color='#0e0e0f')
# right column
txt('right.vinyl_speed_title', 'VINYL SPEED ADJ.', [286.8, 122.55, 315.91, 125.11], 2.5)
txt('right.touch_brake', 'TOUCH / BRAKE', [291.23, 126.76, 312.49, 128.81], 2.0)
pr('right.vinyl_speed_step_l', 'printed_lines', x=[292.1, 296.6], y=[148.1, 151.1], line_mm=0.35, color=LG, note='step pictograms either side of the knob (simplified)')
pr('right.vinyl_speed_step_r', 'printed_lines', x=[306.8, 312.8], y=[148.1, 151.1], line_mm=0.35, color=LG)
txt('right.cue_loop_call_title', ['CUE/LOOP', 'CALL'], [210.33, 150.65, 228.84, 157.3], 2.5)
for i, (x0, x1) in enumerate([(216.63, 222.83), (234.64, 241.54), (258.95, 262.3)]): pr(f'right.call_link_{i + 1}', 'printed_line', rect=[x0, 163.68, x1, 164.08], color='#c9c9cc')
pr('right.vinyl_cdj_frame', 'printed_fill', rect=[282.75, 156.03, 320.97, 171.74], r=2.0, color='#0f0f10', note='frame round the VINYL/CDJ window and JOG MODE (38.22 x 15.71)')
pr('right.inst_doubles_frame', 'printed_fill', rect=[282.75, 182.99, 320.97, 217.41], r=2.5, color='#0f0f10', note='frame round BEAT SYNC, MASTER and KEY SYNC (38.22 x 34.42)')
txt('right.inst_doubles_title', '\u2014 INST. DOUBLES', [286.0, 179.05, 317.43, 181.98], 2.4)
pr('right.inst_doubles_mark', 'printed_fill', rect=[288.9, 179.89, 291.77, 182.2], color=LG)
txt('right.light', 'LIGHT', [245.83, 202.37, 251.54, 203.87], 1.5)
txt('right.heavy', 'HEAVY', [259.9, 202.4, 266.37, 203.84], 1.5)
txt('right.tempo_title', 'TEMPO', [296.01, 230.34, 308.23, 232.95], 2.6)
txt('right.tempo_ranges', '\u00b16 / \u00b110 / \u00b116 / WIDE', [289.15, 234.05, 314.58, 236.15], 2.0)
txt('right.master_tempo_title', ['MASTER', 'TEMPO'], [294.97, 254.12, 308.75, 260.18], 2.55)
txt('right.tempo_reset_text', ['TEMPO', 'RESET'], [265.87, 351.71, 275.72, 356.82], 2.1)
txt('right.tempo_minus', '\u2212', [286.24, 291.5, 288.48, 294.5], 2.0)
txt('right.tempo_zero', '0', [286.49, 341.7, 288.24, 344.3], 2.4)
txt('right.tempo_plus', '+', [286.17, 391.82, 288.55, 394.22], 2.4)
pr('right.tempo_dots', 'printed_lines', x=[287.36], y=[296.0, 390.0], line_mm=0.6, color=DIM, note='dotted column beside the scale drawn as a faint line (simplified)', c='drw')
txt('right.tempo_label', 'TEMPO', [295.0, 400.5, 308.7, 403.5], 2.6, c='photo', src=TOP)
# jog
pr('jog.rev_arc', 'printed_arc', centre=[164.51, 280.93], r=116.5, from_deg=123, to_deg=141, color='#c9c9cc', line_mm=0.5, c='photo', src=TOP)
pr('jog.fwd_arc', 'printed_arc', centre=[164.51, 280.93], r=116.5, from_deg=39, to_deg=57, color='#c9c9cc', line_mm=0.5, c='photo', src=TOP)
txt('jog.rev_text', ['\u2212', 'REV'], [79.61, 367.5, 86.41, 373.6], 2.4)
txt('jog.fwd_text', ['+', 'FWD'], [242.31, 367.5, 249.87, 373.6], 2.4)
# brand marks (never drawn)
pr('brand.top_logo', 'brand_mark', rect=[126.5, 397.5, 204.5, 409.5], c='drw', note='maker logo below the jog: not drawn')
pr('brand.model_plate', 'brand_mark', rect=[264.5, 410.0, 322.5, 415.8], c='drw', note='category and model name print at the front right: not drawn')
pr('brand.software_logo', 'brand_mark', rect=[60.1, -17.5, 89.2, -13.5], c='drw', note='partner software logo on the hood key strip: not drawn')
pr('brand.hood_rear', 'brand_mark', rect=[49.4, -29.2, 279.5, -21.0], c='photo', src=TOP, note='maker logo on the leaning rear face of the hood (seen mirrored from above): not drawn')
txt('hood.utility_text', '\u2014 UTILITY', [246.15, -15.61, 262.94, -13.03], 2.2, on_glass=True, note='printed on the hood key strip; drawn by model/extra.js on the tilted glass')
pr('hood.power_icon', 'printed_icon', icon='power', rect=[295.6, 4.6, 300.4, 9.6], note='power pictogram on the top face behind the wing (the power key is on the rear)')
txt('wing.mp3', 'MP3/AAC/WAV/', [287.68, 105.57, 316.83, 108.76], 2.9, italic=True)
txt('wing.flac', 'AIFF/FLAC/ALAC', [287.38, 110.27, 315.26, 113.44], 2.9, italic=True)

wells = [{'id': 'right.tempo_well', 'rect': [289.52, 278.48, 314.23, 407.44], 'r': 2.5, 'c': 'drw', 'src': P1, 'note': 'slider housing 24.71 x 128.96'}]

# ---------------- rear panel (rear render, 9.119 px per mm; manual p.17 for names) ----------------
def rear(id, type, name, xr, z, ref, fn, **k):
    c = {'id': id, 'name': name, 'type': type, 'x': r2(W - xr), 'x_rear_view': r2(xr), 'z': r2(z)}; c.update(k)
    c.update({'manual_ref': ref, 'function': fn, 'surface': 'rear', 'conf': {'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 0.6, 'size': 0.6}}, 'src': REAR}); return c
RC = [
    rear('rear.power', 'button', 'Power button', 31.0, 49.1, 'rear 1', 'power on / off', w=15.9, hgt=11.3, d=11.3, protrude=2.0, style='rubber', frame={'w': 19.6, 'hgt': 15.3}, label='power icon', in_notch=True),
    rear('rear.audio_out_r', 'socket', 'AUDIO OUT R (RCA)', 69.6, 50.0, 'rear 2', 'analog output, right', dia=12.5, style='rca_red', in_bay=True),
    rear('rear.audio_out_l', 'socket', 'AUDIO OUT L (RCA)', 83.6, 50.0, 'rear 2', 'analog output, left', dia=12.5, style='rca_white', in_bay=True),
    rear('rear.digital_out', 'socket', 'DIGITAL OUT (RCA coaxial)', 105.3, 50.0, 'rear 3', 'S/PDIF coaxial output', dia=12.5, style='rca_orange', in_bay=True),
    rear('rear.ac_in', 'socket', 'AC IN (IEC C14 inlet, V-lock)', 103.1, 19.7, 'rear 4', 'mains input', w=24.0, hgt=16.5, flange_w=48.0, style='iec blue_vlock', in_bay=True),
    rear('rear.link', 'socket', 'LINK (RJ45, PRO DJ LINK 1000BASE-T)', 162.4, 50.5, 'rear 5', 'network to mixer / other players / computer', w=15.9, hgt=14.5, style='rj45', in_bay=True),
    rear('rear.usb_b', 'socket', 'USB port (USB-B, to PC / Mac)', 233.5, 50.6, 'rear 6', 'computer connection (HID / audio)', opening={'w': 10.6, 'hgt': 12.0}, style='usb_b blue', in_bay=True),
    rear('rear.kensington', 'socket', 'Kensington security slot', 238.3, 21.3, 'rear 7', 'cable lock', w=3.0, hgt=7.0, style='kensington', in_bay=True),
]
RP = [
    {'kind': 'printed_frame', 'id': 'rear.audio_out_frame', 'rect_xz_rear_view': [58.7, 36.1, 94.5, 65.5], 'r': 1.0, 'color': '#d6d6d8', 'c': 'photo', 'src': REAR},
    {'kind': 'printed_box', 'id': 'rear.audio_out_label', 'rect_xz_rear_view': [58.7, 36.1, 94.5, 40.0], 'text': 'AUDIO OUT', 'color': '#d6d6d8', 'text_color': '#111112', 'c': 'photo', 'src': REAR},
    {'kind': 'printed_frame', 'id': 'rear.digital_out_frame', 'rect_xz_rear_view': [94.5, 36.1, 118.1, 65.5], 'r': 1.0, 'color': '#d6d6d8', 'c': 'photo', 'src': REAR},
    {'kind': 'printed_box', 'id': 'rear.digital_out_label', 'rect_xz_rear_view': [94.5, 36.1, 118.1, 40.0], 'text': 'DIGITAL OUT', 'color': '#d6d6d8', 'text_color': '#111112', 'c': 'photo', 'src': REAR},
    {'kind': 'printed_frame', 'id': 'rear.link_frame', 'rect_xz_rear_view': [150.6, 36.1, 174.2, 65.5], 'r': 1.0, 'color': '#d6d6d8', 'c': 'photo', 'src': REAR},
    {'kind': 'printed_box', 'id': 'rear.link_label', 'rect_xz_rear_view': [150.6, 36.1, 174.2, 40.0], 'text': 'LINK', 'color': '#d6d6d8', 'text_color': '#111112', 'c': 'photo', 'src': REAR},
    {'kind': 'printed_frame', 'id': 'rear.usb_frame', 'rect_xz_rear_view': [226.7, 36.1, 240.4, 65.5], 'r': 1.0, 'color': '#d6d6d8', 'c': 'photo', 'src': REAR},
    {'kind': 'printed_box', 'id': 'rear.usb_label', 'rect_xz_rear_view': [226.7, 36.1, 240.4, 40.0], 'text': 'USB', 'color': '#d6d6d8', 'text_color': '#111112', 'c': 'photo', 'src': REAR},
    {'kind': 'recess', 'id': 'rear.usb_plate', 'rect_xz_rear_view': [211.6, 34.5, 255.2, 72.6], 'r': 1.0, 'color': '#1d1d1f', 'note': 'raised dark sub-plate with five screws round the USB-B port', 'c': 'photo', 'src': REAR},
    {'kind': 'recess', 'id': 'rear.vent', 'rect_xz_rear_view': [161.5, 13.6, 226.2, 33.9], 'r': 1.0, 'color': '#050506', 'pattern': 'hexagon grille', 'c': 'photo', 'src': REAR},
    {'kind': 'printed_text', 'id': 'rear.r', 'text': 'R', 'x_rear_view': 64.4, 'x': r2(W - 64.4), 'z': 59.7, 'size': 1.9, 'c': 'photo', 'src': REAR},
    {'kind': 'printed_text', 'id': 'rear.l', 'text': 'L', 'x_rear_view': 88.6, 'x': r2(W - 88.6), 'z': 59.7, 'size': 1.9, 'c': 'photo', 'src': REAR},
    {'kind': 'printed_text', 'id': 'rear.ac_in_text', 'text': 'AC IN', 'x_rear_view': 79.7, 'x': r2(W - 79.7), 'z': 30.6, 'size': 2.2, 'c': 'photo', 'src': REAR},
    {'kind': 'brand_mark', 'id': 'rear.hood_logo', 'rect_xz_rear_view': [50.0, 92.0, 280.0, 113.0], 'note': 'maker logo on the leaning hood rear face: not drawn', 'c': 'photo', 'src': REAR},
    {'kind': 'brand_mark', 'id': 'rear.model_label', 'rect_xz_rear_view': [176.0, 42.0, 210.0, 64.0], 'note': 'maker and model print on the rear plate (real units): not drawn', 'c': 'photo', 'src': 'raw/photos-retailer/gc-used_121507207-03.jpg'},
]

# ---------------- assemble ----------------
d = {
    'schema_version': '1.1', 'id': 'cdj-3000', 'generated': datetime.date(2026, 12, 18).isoformat(),
    'identity': {
        'brand': 'Pioneer DJ', 'model': 'CDJ-3000', 'maker': 'AlphaTheta Corporation (Pioneer DJ brand), Japan', 'category': 'professional DJ multi player (club media player)',
        'decks': 1, 'year_released': {'v': 2020, 'c': 'pub', 'src': NEWS, 'note': 'announced 10 September 2020'},
        'naming': 'Show as "in the style of a club media player"; never as the maker\'s or as affiliated.',
        'variants': [
            {'model': 'CDJ-3000-W', 'note': 'white finish; same body and the same published 329 x 453 x 118 mm, 5.5 kg', 'c': 'pub', 'src': 'raw/pages/pioneerdj_product_cdj-3000-w_white.txt'},
            {'model': 'CDJ-3000X', 'note': 'later sibling with a different body (344.6 x 490.4 x 130.1 mm, 6.0 kg); not mixed into this dossier', 'c': 'pub', 'src': 'raw/pages/sibling-cdj-3000x_alphatheta_product.txt'}],
    },
    'coordinate_system': {
        'units': 'mm', 'top': 'origin at the rear-left corner of the MAIN top face seen from above, DJ at the bottom; x right, y toward the DJ. The screen hood stands out 29.2 mm behind the rear edge, so its keys have negative y.',
        'front': 'x as on top, z up from the desk', 'rear': 'x in the unit frame; x_rear_view from the viewer\'s left when looking at the back; z up from the desk',
        'left_panel': 'y as on top, z up from the desk', 'right_panel': 'y as on top, z up from the desk',
        'heights': 'h is height above the top face; the top face is 87.5 mm above the desk. Keys on the hood glass and the browse wing carry base_z (height of their seat above the top face) and tilt_deg.'},
    'confidence_tags': {
        'pub': 'stated by the maker', '3p': 'stated by a third party (in the saved page text)',
        'drw': 'measured on the maker\'s vector drawing in the operating instructions DRI1586-A (p.1 top view, scaled to the published 329 mm width, k = 1.44046 mm per pt; p.14 is the same drawing with callouts)',
        'photo': 'measured on the maker\'s orthographic renders (top 2478 x 3300 at 6.62 px per mm; front and rear 3300 px wide at 9.119 px per mm) or on a photo',
        'est': 'estimate', 'mem': 'model memory, not checked'},
}

d['body'] = {
    'published': {'width_mm': {'v': 329, 'c': 'pub', 'src': PROD}, 'depth_mm': {'v': 453, 'c': 'pub', 'src': PROD}, 'height_mm': {'v': 118, 'c': 'pub', 'src': PROD},
                  'weight_kg': {'v': 5.5, 'c': 'pub', 'src': P83, 'note': 'product page: 5.5 kg / 12.13 lb; manual: 12.1 lbs'}},
    'measured': {
        'top_face_width_mm': {'v': 329.0, 'c': 'drw', 'src': P1, 'note': 'scale reference (drawing 228.40 pt wide)'},
        'top_face_depth_mm': {'v': 424.1, 'c': 'drw', 'src': P1},
        'hood_behind_top_mm': {'v': 29.2, 'c': 'drw', 'src': P1, 'note': 'hood rear face foot; its top edge is 21.0 mm behind the rear edge'},
        'overall_depth_mm': {'v': 453.3, 'c': 'drw', 'src': P1, 'note': 'published 453 (+0.07 %)'},
        'top_face_above_desk_mm': {'v': TOPZ, 'c': 'photo', 'src': FRONT, 'note': 'front 87.5, rear 87.2..87.9; the top face is flat (no tilt)'},
        'slab_mm': {'z0': 40.0, 'z1': TOPZ, 'c': 'photo', 'src': FRONT, 'note': 'one thick slab; its front lower edge rises to about z 44 in the middle'},
        'front_chamfer_mm': {'ends': {'y0': 418.39, 'dz': 4.7}, 'middle': {'x0': 78.45, 'x1': 250.56, 'y0': 414.36, 'dz': 6.6}, 'transition_x': [[64.28, 74.47], [254.54, 264.73]], 'c': 'drw', 'src': P1,
                             'note': 'front top edge chamfer: plan lines from the drawing; heights from the front render (photo)'},
        'lower_box_mm': {'x0': 70.2, 'x1': 258.8, 'z0': 3.1, 'z1': 40.0, 'y0': {'v': 3.0, 'c': 'est', 'src': REAR}, 'y1': {'v': 405.0, 'c': 'est', 'src': 'raw/photos-retailer/gc-used_121720836-05.jpg'}, 'c': 'photo', 'src': FRONT,
                         'note': 'dark box under the slab between the feet; its rear face carries AC IN, the vent and the Kensington slot'},
        'rear_plate_mm': {'x_rear_view': [49.3, 279.6], 'z0': 40.0, 'z1': 78.3, 'recess': {'v': 3.0, 'c': 'est', 'src': 'raw/photos-retailer/gc-used_121507207-03.jpg'}, 'c': 'photo', 'src': REAR,
                          'note': 'connector plate between the end blocks, set slightly in; notches x_rear_view 17..49 and 280..312 below z 66 (the power key sits in the right one seen from the rear)'},
        'end_blocks_mm': {'x_rear_view': [[0, 49.3], [279.6, 329]], 'z': [40.0, TOPZ], 'notch_z1': 66.0, 'notch_inner_x_rear_view': [17.0, 312.0], 'c': 'photo', 'src': REAR},
        'screen_hood_mm': {
            'plan': {'x0': 49.4, 'x1': 279.5, 'y_rear': -29.2, 'y_front': 124.7}, 'glass': {'x0': 51.5, 'x1': 277.6, 'y0': gl_rear, 'y1': gl_front},
            'glass_z': {'rear_edge': 117.5, 'front_edge': r2(glass_z(gl_front)), 'tilt_deg': TILT},
            'rear_face': {'z0': 85.6, 'z1': 117.5, 'y0': -29.2, 'y1': -21.0, 'lean_deg': 14.4, 'finish': 'gloss black, carries the logo'},
            'underside_z_behind_top': 78.3, 'front_lip': {'y0': 117.3, 'y1': 124.7, 'z': 88.8},
            'c': 'drw', 'src': P1,
            'note': 'plan from the drawing; heights from the front and rear renders (photo): top edge z 117.5 (rear render 117.4; published height 118), SOURCE key row at y -7.4 sits at z 114.7 (front render 114.5)'},
        'browse_wing_mm': {'plan': {'x0': 279.5, 'x1': 311.6, 'y0': 11.0, 'y1': 99.0}, 'ring_bulge': {'x': 294.56, 'y': 57.62, 'dia': 49.82}, 'z_at_y11': r2(wing_z(11)), 'z_at_y99': r2(wing_z(99)),
                           'tilt_deg': TILT, 'c': 'photo', 'src': FRONT, 'note': 'top about 2 mm under the glass plane (est); BACK / TAG TRACK tops z 106..108, TRACK FILTER z 92..95 in the front render'},
        'tallest_part_above_desk_mm': {'v': 117.5, 'c': 'photo', 'src': REAR, 'note': 'hood rear top edge; published 118 (-0.4 %)'},
        'scale_checks': [
            'Width: drawing scaled by the published 329 mm (k = 1.44046 mm per pt).',
            'Depth: top face 424.1 + hood 29.2 = 453.3 mm vs published 453 (+0.07 %).',
            'Jog: 208.1 mm rotating part vs 206 mm in the bonedo review (+1.0 %).',
            'Tempo scale: 51 ticks over 100.0 mm (the 100 mm slider).',
            'Active screen area 199.5 x 111.1 mm along the slope vs 199.2 x 112.1 for a 9-inch 16:9 panel.',
            'Maker top render scaled by the same width (6.62 px per mm) registers on the drawing: hood plan x 49.4..279.5 (drawing) vs 49.3..279.9 (rear render).',
            'Height: hood top edge 117.4..117.5 mm in the rear render vs published 118 (-0.4 %).',
            'Feet: 256.2 mm left-right between centres vs 10 1/8 in (257.2 mm) in the maker community answer.']},
    'silhouette_top': {'outline': 'rectangle 329 x 424.1 with the hood (230.1 wide) standing 29.2 mm out behind the rear edge between x 49.4 and 279.5',
                       'corner_radius_mm': {'v': 3.0, 'c': 'drw', 'src': P1}},
    'modules': [
        {'id': 'top_plate', 'rect': [0, 0, W, D], 'what': 'one brushed aluminium top plate over the whole top (3p: "a metal plate covering the whole of the top")', 'pcb_below': 'PNLB panel board, JOGB, SLDB tempo slider board, SDCB, USBA', 'c': '3p', 'src': 'raw/pages/review_digitaldjtips.txt'},
        {'id': 'screen_hood', 'rect': [49.4, -29.2, 279.5, 124.7], 'what': 'tilted gloss housing for the 9-inch touch display and the browse keys', 'pcb_below': 'MLCB / LCD and touch panel (DWX4227, DSX1145)', 'c': 'drw', 'src': P1},
        {'id': 'browse_wing', 'rect': [279.5, 11.0, 311.6, 99.0], 'what': 'raised tilted block with BACK, TAG TRACK, rotary selector, TRACK FILTER, SHORTCUT', 'pcb_below': 'ENCB encoder board', 'c': 'photo', 'src': TOP}],
    'seams': [],
    'end_caps': None,
    'front_fascia': {'note': 'plain black front face z 40..82.8 under the chamfer; nothing on it', 'c': 'photo', 'src': FRONT},
    'feet': {
        'count': 4, 'shape': 'round: a brushed metal cylinder (dia 67.4, z 2.7..30.7) on a thin black rubber base (dia 62, z 0..2.7) under a dark neck (z 30.7..40)',
        'diameter_mm': {'v': 67.4, 'c': 'photo', 'src': FRONT}, 'height_mm': {'v': 40.0, 'c': 'photo', 'src': FRONT, 'note': 'desk to the slab underside'},
        'stack_mm': [{'part': 'rubber base', 'z0': 0, 'z1': 2.7, 'dia0': 62.0, 'dia1': 62.0, 'color': '#0e0e0f'}, {'part': 'metal cylinder', 'z0': 2.7, 'z1': 30.7, 'dia': 67.4, 'color': '#9a9ba0'},
                     {'part': 'neck', 'z0': 30.7, 'z1': 40.0, 'dia0': 60.0, 'dia1': 64.0, 'color': '#141415'}],
        'centres_mm': [{'x': 36.4, 'y': 35.9}, {'x': 292.6, 'y': 35.9}, {'x': 36.4, 'y': 388.3}, {'x': 292.6, 'y': 388.3}],
        'centres_conf': {'x': {'c': 'photo', 'src': FRONT, 'note': '36.4 mm in from each end: 256.2 mm apart (community answer 10 1/8 in = 257.2 mm)'},
                         'y': {'c': '3p', 'src': 'raw/pages/pioneer-community_fit-nxs2-stand.txt', 'note': '13 7/8 in = 352.4 mm front to back, placed symmetrically on the top face (est); the underside photo gc-used_121507207-02 agrees within a few mm'}},
        'part_no': {'v': 'DNK6852', 'c': '3p', 'src': 'raw/pages/avlgear_cdj-3000_parts-list.txt'}},
    'underside': {'note': 'flat black slab bottom (z 40) with a lower box between the feet; vent grille near the rear and the rating label on the box bottom (used-unit photos)', 'c': 'photo',
                  'src': ['raw/photos-retailer/gc-used_121720836-05.jpg', 'raw/photos-retailer/gc-used_122493903-02.jpg', 'raw/photos-other/bonedo_4_Pioneer_CDJ-3000_Test.jpg']},
    'top_plate_finish': {'v': 'brushed dark aluminium (fine lines along y)', 'c': 'photo', 'src': TOP},
    'engine': {'body_color': '#121213', 'face_color': '#121213', 'top_color': '#141416', 'legend_color': '#e6e7ea', 'legend_dim_color': '#a4a4a8',
               'profile_yz': [[0, 40.0], [0, TOPZ], [418.4, TOPZ], [424.1, 82.8], [424.1, 40.0]], 'edge_round_mm': 0, 'skip_face_prints': True,
               'top_roughness': 0.55, 'top_metalness': 0.1, 'body_roughness': 0.55, 'body_metalness': 0.1,
               'note': 'model/extra.js replaces the extruded profile with the slab (front chamfer, end blocks, recessed rear plate), the lower box, the metal feet, the screen hood and the browse wing'},
}
d['materials'] = [
    {'part': 'top plate', 'material': {'v': 'aluminium, brushed and dark anodised', 'c': 'pub', 'src': PROD}, 'finish': 'brushed dark grey', 'color': '#262628', 'color_src': TOP},
    {'part': 'chassis / slab sides', 'material': {'v': 'black housing', 'c': 'photo', 'src': ANGLE}, 'finish': 'satin black', 'color': '#121213', 'color_src': FRONT},
    {'part': 'screen hood and wing', 'material': {'v': 'gloss black plastic; smoked glossy rear face', 'c': 'photo', 'src': 'raw/photos-retailer/gc-used_121507207-03.jpg'}, 'finish': 'gloss black', 'color': '#0c0c0d'},
    {'part': 'feet', 'material': {'v': 'metal-look cylinder on a rubber base (part DNK6852)', 'c': 'photo', 'src': FRONT}, 'finish': 'brushed silver', 'color': '#9a9ba0'},
    {'part': 'jog platter', 'material': {'v': 'acrylic top, slightly grooved', 'c': '3p', 'src': 'raw/pages/review_digitaldjtips.txt'}, 'finish': 'gloss black', 'color': '#141416'},
    {'part': 'jog scallop ring', 'material': {'v': 'dark grey plastic with scallops and bumps', 'c': 'photo', 'src': TOP}, 'finish': 'satin dark grey', 'color': '#393939'},
    {'part': 'jog bevel ring and edge band', 'material': {'v': 'polished metal-look ring', 'c': 'photo', 'src': TOP}, 'finish': 'silver', 'color': '#a1a1a1'},
    {'part': 'CUE / PLAY caps', 'material': {'v': 'brushed metal caps in lit rings', 'c': 'photo', 'src': TOP}, 'finish': 'brushed grey', 'color': '#7e7e80'},
    {'part': 'small round keys', 'material': {'v': 'chrome domed caps in black collars', 'c': 'photo', 'src': TOP}, 'finish': 'chrome', 'color': '#c9cacd'},
    {'part': 'rectangular keys', 'material': {'v': 'black rubber / plastic with printed or lit legends', 'c': 'photo', 'src': TOP}, 'finish': 'black', 'color': '#1b1b1d'},
]
d['specs'] = {
    'release': {'v': '2020-09-10', 'c': 'pub', 'src': NEWS},
    'price_usd': {'v': 2549, 'c': 'pub', 'src': PROD, 'note': 'product page at download time; launch reviews quote about $2,300 (djtechtools) and GBP 2,169 (attack)'},
    'category': 'single-deck DJ media player (USB / SD / network / computer control)',
    'software': {'v': ['standalone USB / SD (rekordbox export)', 'rekordbox (Link Export, Performance mode)', 'Serato DJ Pro', 'TRAKTOR PRO'], 'c': 'pub',
                 'src': ['raw/pages/pioneerdj_news_2021_serato-support.txt', 'raw/pages/pioneerdj_news_2021_traktor-support.txt', NEWS]},
    'playable_media': {'v': ['SD memory card (up to 32 GB)', 'USB storage (FAT16, FAT32, HFS+)', 'PC/Mac', 'iPhone'], 'c': 'pub', 'src': NEWS},
    'file_formats': {'v': 'WAV, AIFF, FLAC, ALAC (44.1-96 kHz, 16/24 bit); MP3, AAC (44.1/48 kHz)', 'c': 'pub', 'src': NEWS},
    'screen': {'size_in': {'v': 9, 'c': 'pub', 'src': P83}, 'resolution': {'v': '1280 x 720', 'c': '3p', 'src': 'raw/pages/review_digitaldjtips.txt'}, 'touch': {'v': True, 'c': 'pub', 'src': PROD}},
    'jog': {'diameter_mm': [{'v': 208.1, 'c': 'drw', 'src': P1}, {'v': 206, 'c': '3p', 'src': 'raw/pages/review_bonedo_test_de.txt'}],
            'display': {'v': 'colour on-jog display', 'c': 'pub', 'src': P14, 'note': 'digitaldjtips: 3.5 in, as on the DDJ-1000'}, 'adjust': 'mechanical JOG ADJUST knob', 'modes': 'VINYL / CDJ'},
    'hot_cues': {'v': 8, 'c': 'pub', 'src': PROD},
    'tempo': {'ranges': '+-6 / +-10 / +-16 / WIDE', 'slider_travel_mm': {'v': 100, 'c': 'drw', 'src': P1}},
    'processing': {'v': 'MPU; 96 kHz / 32-bit floating point audio processing', 'c': 'pub', 'src': PROD},
    'audio': {'analog_out': {'v': 'RCA, 2.0 Vrms (1 kHz)', 'c': 'pub', 'src': P83}, 'frequency_response': {'v': '4 Hz - 40 kHz', 'c': 'pub', 'src': P83},
              'snr_db': {'v': 115, 'c': 'pub', 'src': P83}, 'thd_pct': {'v': 0.0018, 'c': 'pub', 'src': P83},
              'digital_out': {'v': 'coaxial S/PDIF, 0.5 Vp-p (75 ohm), 96 kHz / 24 bit', 'c': 'pub', 'src': P83}},
    'network': {'v': 'PRO DJ LINK, 1000BASE-T', 'c': 'pub', 'src': P83},
    'usb': {'down': {'v': 'Type A, 5 V / 1 A or less', 'c': 'pub', 'src': P83}, 'up': {'v': 'Type B', 'c': 'pub', 'src': P83}},
    'power': {'v': 'AC 100-240 V, 50/60 Hz; 40 W', 'c': 'pub', 'src': NEWS},
    'operating': {'v': '+5 to +35 C, 5-85 % RH (no condensation)', 'c': 'pub', 'src': P83},
    'box_contents': {'v': ['power cord (V-lock, not in some regions)', 'digital audio cable', 'analog audio cable', 'LAN cable', 'Quick Start Guide', 'Precautions for Use'], 'c': 'pub', 'src': NEWS},
}
io = [{'panel': 'rear', 'id': c['id'], 'type': c['style'].split()[0], 'role': c['name'], 'count': 1} for c in RC]
io += [{'panel': 'top', 'id': 'media.usb_port', 'type': 'usb_a', 'role': 'USB port (USB-A, storage)', 'count': 1},
       {'panel': 'top', 'id': 'media.sd_slot', 'type': 'sd', 'role': 'SD memory card slot', 'count': 1}]
d['io'] = io
d['top_panel'] = {'size_mm': [W, D], 'print_source': 'legends, frames and lines are our own text and shapes placed from the drawing and render; brand marks left blank',
                  'controls': C, 'panels_and_prints': PP, 'wells': wells}
d['left_panel'] = {'size_mm': [D, TOPZ], 'controls': [], 'prints': [{'kind': 'brand_mark', 'id': 'left.logo', 'rect_yz': [110.0, 50.0, 330.0, 78.0], 'note': 'maker logo on the end face: not drawn', 'c': 'photo', 'src': 'raw/photos-retailer/gc-used_121720836-02.jpg'}],
                   'note': 'no I/O on the left end; plain black slab end with a logo'}
d['right_panel'] = {'size_mm': [D, TOPZ], 'controls': [], 'prints': [{'kind': 'brand_mark', 'id': 'right.logo', 'rect_yz': [110.0, 50.0, 330.0, 78.0], 'note': 'maker logo on the end face: not drawn', 'c': 'photo', 'src': ANGLE}],
                    'note': 'no I/O on the right end; plain black slab end with a logo'}
d['front_panel'] = {'size_mm': [W, 82.8], 'controls': [], 'prints': [], 'note': 'plain front face under the chamfer (front render)'}
d['rear_panel'] = {'size_mm': [W, 117.5], 'controls': RC, 'prints': RP,
                   'note': 'positions from the maker rear render (orthographic, 9.119 px per mm, desk at y 1221 px); names from manual p.17. The hood rear face leans back 14 degrees above z 85.6.'}
d['internals'] = {
    'known': [
        {'assembly': a, 'c': '3p', 'src': 'raw/pages/avlgear_cdj-3000_parts-list.txt'} for a in
        ['MAIN', 'AUDB', 'PNLB', 'MLCB', 'JOGB', 'JLCD (jog LCD)', 'ENCB', 'SDCB', 'USBA', 'FANB', 'KSWB', 'CONB', 'SLDB', 'SUB1', 'SUB2', 'ILMB', 'JILM1-4 (jog illumination)', 'COIL1/2', 'SSK1-3']] + [
        {'part': 'DAH3258 top panel', 'c': '3p', 'src': 'raw/pages/avlgear_cdj-3000_parts-list.txt'}, {'part': 'DAH3206 jog window', 'c': '3p', 'src': 'raw/pages/avlgear_cdj-3000_parts-list.txt'},
        {'part': 'DNK6778 jog dial', 'c': '3p', 'src': 'raw/pages/avlgear_cdj-3000_parts-list.txt'}, {'part': 'DEA1122 jog LCD', 'c': '3p', 'src': 'raw/pages/avlgear_cdj-3000_parts-list.txt'},
        {'part': 'DWX4227 main LCD, DSX1145 touch screen', 'c': '3p', 'src': 'raw/pages/avlgear_cdj-3000_parts-list.txt'}, {'part': 'DCV1032 tempo fader (VR8701)', 'c': '3p', 'src': 'raw/pages/avlgear_cdj-3000_parts-list.txt'},
        {'part': 'DAA1405 vinyl speed knob, DAA1444 jog adjust knob, DAC3097 direction lever knob', 'c': '3p', 'src': 'raw/pages/avlgear_cdj-3000_parts-list.txt'},
        {'part': 'DNK6852 foot', 'c': '3p', 'src': 'raw/pages/avlgear_cdj-3000_parts-list.txt'}, {'part': 'DWR1589 power supply', 'c': '3p', 'src': 'raw/pages/avlgear_cdj-3000_parts-list.txt'}],
    'sources': ['raw/pages/avlgear_cdj-3000_parts-list.txt', 'raw/internals/'],
    'not_known': ['board outlines and positions under the top plate', 'fan position (FANB is listed; the rear hex vent is the likely outlet)', 'how the hood is fixed to the chassis'],
    'note': 'part names from a parts dealer listing; no service manual was found'}
d['models_3d'] = {
    'exact': None,
    'nearest': [
        {'name': 'Pioneer Cdj 3000 (Sketchfab, thetiot.maxime, CC BY, 21k faces)', 'url': 'https://sketchfab.com/3d-models/7a33aaa799044e0db082f3b2b038c328', 'use': 'recorded only; never downloaded, imported, converted or traced'},
        {'name': 'Pioneer CDJ 3000 Pioneer DJM A9 (Sketchfab, thetiot.maxime, CC BY)', 'url': 'https://sketchfab.com/3d-models/de807aa8a5e146bb866b95b58d0c531b', 'use': 'recorded only; never downloaded, imported, converted or traced'},
        {'name': 'CDJ 3000 (Sketchfab, DrTheZero, low poly, not downloadable)', 'url': 'https://sketchfab.com/3d-models/b30cae125913456492949736a081d5dd', 'use': 'recorded only'},
        {'name': 'Pioneer CDJ-3000 (GrabCAD, kim S H, 2022, STEP/IGES, login needed)', 'url': 'https://grabcad.com/library/pioneer-cdj-3000-1', 'use': 'recorded only; never downloaded, imported, converted or traced'}],
    'not_this_unit': ['https://sketchfab.com/3d-models/da95ca1c38b4461cbea3d564e561fba6 (sibling CDJ-3000X)', 'https://sketchfab.com/3d-models/b136dcdc6e494199ab835c54c5a33eb3 (sibling-style)'],
    'searched': 'see raw/sources.json and raw/pages/3d_grabcad_search.txt', 'technique_refs': 'see /mnt/project-files/gear-builder/refs3d/TECHNIQUES.md'}
S = json.load(open('raw/sources.json'))
d['reference_files'] = [{k: e.get(k) for k in ('file', 'url', 'page_url', 'kind', 'view', 'source_type', 'owner', 'pixels', 'notes')} for e in S if e.get('file')]
d['reference_links'] = [{k: e.get(k) for k in ('url', 'page_url', 'kind', 'owner', 'notes')} for e in S if not e.get('file')]
d['reference_links'] += [
    {'url': 'https://www.pioneerdj.com/en/product/player/cdj-3000/black/specs/', 'kind': 'confirmed', 'owner': 'Pioneer DJ', 'notes': 'saved text raw/pages/pioneerdj_product_cdj-3000_black.txt confirms 329 x 453 x 118 mm, 5.5 kg, 9-inch touch screen, aluminium top plate, 8 hot cues, $2,549'},
    {'url': 'https://musicradar.com/reviews/pioneer-dj-cdj-3000-review', 'kind': 'confirmed', 'owner': 'MusicRadar', 'notes': 'saved text raw/pages/review_musicradar.txt (review; no dimension used from it)'}]
d['gaps'] = [
    'No side (end) view exists: the hood rear-face lean (14 degrees) and the front chamfer come from the front and rear renders and photos.',
    'Glass tilt 11.7 degrees and the wing height (2 mm under the glass) come from the front render silhouette; the solved cameras check them (REPORT.md).',
    'Lower box depth (y 3..405) and the rear plate recess (3 mm) are estimates from used-unit photos.',
    'Foot y positions are placed symmetrically from the 13 7/8 in community figure (est.).',
    'Key heights are estimates (most keys 2-3 mm); the DIRECTION lever, tempo cap, knobs and the jog come from the front render.',
    'Small pictograms (USB trident, step icons by VINYL SPEED ADJ., the dotted tempo column) are simplified or left out.',
    'Hot cue and lit colours are as the maker render shows them; on the unit they are user-settable.',
    'Screen and jog display content is our own generic drawing.']

out = sys.argv[1] if len(sys.argv) > 1 else 'dossier.json'
json.dump(d, open(out, 'w'), indent=1, ensure_ascii=False)
print('wrote', out, len(C), 'top controls,', len(PP), 'prints,', len(RC), 'rear controls')
