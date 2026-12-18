"""Write dossier.json for this device from the measurements taken on the maker's vector drawings and renders.
usage: python3 -I make_dossier.py <out dossier.json> <raw/sources.json>
All top positions: manual DRI1842B p15 vector top view, 1.503025 mm/pt, origin pt (131.408, 150.897) = rear-left corner of the
outer outline (234.860 x 301.392 pt = 353 x 453 mm). Front/rear heights: p16/p17 vector elevations, 0.84377 mm/pt (body 418.36 pt = 353 mm),
floor = insulator bottoms. Left end: p18 for positions along the end (1.09957 mm/pt), maker side render for heights (p18 is stretched vertically)."""
import json, sys

OUT, SRC = sys.argv[1], sys.argv[2]
MAN = 'raw/manuals/PLX_CRSS12_DRI1842B_manual.pdf'
M = lambda p: f'{MAN}#page={p}'
G = lambda n: f'raw/photos-official/pioneerdj_product-gallery_plx-crss12_{n}.png'
SPEC = 'raw/pages/manual-DRI1842B-specifications-p61-62.txt'
LAUNCH = 'raw/pages/pioneerdj-news-2023-launch-page.txt'
def V(v, c, src, note=None):
    d = {'v': v, 'c': c, 'src': src}
    if note: d['note'] = note
    return d
def conf(pos='drw', size='drw', h='est', tp=0.3, ts=0.3, th=1.5):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}
W, D, TOP = 353.0, 453.0, 88.25
C = []
def add(**k):
    k.setdefault('surface', 'top'); k.setdefault('src', M(15)); C.append(k); return k

# ---------------- pitch / play section (manual p31-32) ----------------
for cid, x, txt, ref in [('pitch.step_pitch', 159.5, 'STEP\nPITCH', '31-1'), ('pitch.tempo_range', 185.5, 'TEMPO\nRANGE', '32-3')]:
    add(id=cid, section='pitch', type='button', name=txt.replace('\n', ' ') + ' button', manual_ref=ref, x=x, y=26.5, w=17.1, d=9.1, h=3.0,
        corner_r=0.8, hole={'w': 19.0, 'd': 11.0}, style='plain', cap_text=txt, cap_color='#2b2c30', cap_text_lit=False, light='#e8e8ea',
        conf=conf(), note='cap 17.1 x 9.1 in a 19.0 x 11.0 bezel (three nested outlines in the drawing); dark cap, white legend (maker top render)')
add(id='pitch.tempo_slider', section='pitch', type='pitch_fader', name='Tempo slider', manual_ref='32-4', x=269.5, y=26.5, orientation='horizontal', base_z=1.0,
    slot={'x0': 215.5, 'x1': 323.5, 'y': 26.5, 'w': 3.0},
    travel_mm=V(100.0, 'drw', M(15), 'printed -8..+8 scale spans 100.0 mm (dots x 219.5-319.5); slot 108 mm (x 215.5-323.5), inner slot 3.0 mm, outer edge 5.6 mm'),
    cap={'w': 20.0, 'd': 18.0, 'h': 11.0, 'color': '#1e1f22', 'line': True, 'line_color': '#e8e8ea', 'shape': 'flat_ridge', 'ridge_x': [266.3, 273.4]},
    escutcheon={'rect': [204.51, 13.5, 334.51, 39.5], 'r': 2.25, 'h': 2.0, 'color': '#141416', 'inner_inset': 1.65},
    range=V('+-8 %, +-16 %, +-50 % (TEMPO RANGE button)', 'pub', SPEC), scale={'ticks': 0, 'note': 'printed dots and numerals -8 6 4 2 0 2 4 6 +8 below the housing (panels_and_prints)'},
    conf=conf(h='est'), note='horizontal slider in a raised rounded housing 130 x 26 mm (corner r 2.25); cap 20 x 18 with a centre ridge x 266.3-273.4; drawn at 0')
add(id='pitch.reset', section='pitch', type='button', name='RESET button / RESET indicator', manual_ref='32-5', x=269.5, y=54.0, dia=13.5, h=2.5, hole_dia=14.6,
    style='unlit', bezel_dia=18.2, conf=conf(), note='round cap 13.5 (outer rings 18.2 / 17.3 / 14.6 in the drawing); the 3.5 mm centre indicator lights white (maker render)')
add(id='pitch.reset_led', section='pitch', type='led', name='RESET indicator', manual_ref='32-5', x=269.5, y=54.0, dia=3.5, h=2.6, light='#f2f2f4', lit=True,
    conf=conf(h='est'), note='centre dot of the RESET cap; drawn by model/extra.js')
add(id='deck.needle_mode', section='deck', type='button', name='NEEDLE MODE button', manual_ref='15-4', x=294.0, y=79.2, w=17.1, d=9.1, h=3.0, corner_r=0.8,
    hole={'w': 19.0, 'd': 11.0}, style='plain', cap_text='NEEDLE\nMODE', cap_color='#2b2c30', cap_text_lit=False, light='#e8e8ea', conf=conf(),
    note='switches Analog / Digital Vinyl mode; the two mode names are printed to its right')
add(id='deck.application', section='deck', type='button', name='APPLICATION button', manual_ref='15-5', x=216.9, y=72.8, dia=6.5, h=2.0, hole_dia=8.1, style='unlit',
    conf=conf(), note='round, in an 8.1 mm ring; legend APPLICATION to the right')
add(id='deck.deck_utility', section='deck', type='button', name='DECK/UTILITY button', manual_ref='15-6', x=216.9, y=85.6, dia=6.55, h=2.0, hole_dia=8.4, style='unlit',
    conf=conf(), note='round, in an 8.4 mm ring; legend DECK / -UTILITY to the right')
add(id='display.oled', section='display', type='display', name='OLED display', manual_ref='15-7', x=186.5, y=80.0, w=38.9, d=19.6, style='oled', bezel_mm=0.6,
    conf=conf(h='est'), note='rectangle x 167.05-205.95, y 70.2-89.8 (top edge hidden under the arm in the drawing); sits in the gloss-black display strip')
add(id='deck.target_illuminator_switch', section='deck', type='button', name='Target illuminator switch', manual_ref='32-8', x=335.2, y=175.0, dia=4.0, h=1.6,
    hole_dia=10.7, style='unlit', cup_dia=12.9, conf=conf(), note='small dome (3.8-4.0 mm) in a 10.7/12.9 mm cup; the cup and the lower light share a capsule surround 13.8 x 27.8 mm')
add(id='deck.target_illuminator', section='deck', type='target_illuminator', name='Target illuminator (strobe blue / stylus white)', manual_ref='32-9', x=335.3, y=187.7,
    dia=11.2, bezel_dia=12.5, h=26.9, h_down=1.5, rod_dia=10.4, light='#5b5cff', stylus_light='#ffffff',
    conf={'pos': 'drw', 'size': 'drw', 'h': 'photo', 'tol_mm': {'pos': 0.3, 'size': 0.3, 'h': 1.0}}, src=M(15),
    note='brushed metal top; rises when the switch is pressed. Raised: a ribbed post 10.4 mm wide whose top is 26.9 mm above the top face (maker front render, gallery 4: 132 px at 4.904 px/mm, body 1731 px = 353 mm) with a small LED window near the top facing the platter. Modelled raised; ?light=down lowers it (h_down est; the top render and the real top-down photo show the flush brushed top). Drawn by model/extra.js')
for cid, y, txt in [('deck.speed_45', 363.5, '45'), ('deck.speed_33', 388.5, '33')]:
    add(id=cid, section='deck', type='button', name=f'Speed change button {txt}', manual_ref='32-10', x=338.5, y=y, w=7.0, d=20.0, h=2.5, corner_r=1.2,
        hole={'w': 9.6, 'd': 22.6}, style='plain', cap_text=txt, cap_color='#2b2c30', cap_text_lit=False, light='#e8e8ea', conf=conf(),
        note='vertical key; bezel 9.6 x 22.6 (r 2), cap 6.25-7 x 19.25; legend at the top of the cap in the render (drawn centred here)')
add(id='deck.start_stop', section='deck', type='button', name='START/STOP button', manual_ref='32-11', x=325.6, y=422.4, dia=30.4, h=5.0, hole_dia=31.6,
    style='unlit transport cap_lit', cap_text='START/\nSTOP', light='#e8e8ea', lit_ring={'inner_dia': 31.6, 'outer_dia': 36.0, 'color': '#ece9ff'},
    conf=conf(), note='circles 36.0 / 31.6 / 30.4 / 27.5 in the drawing; the 31.6-36.0 ring is lit white in the maker render (drawn by extra.js)')
add(id='deck.motor_off', section='deck', type='button', name='MOTOR OFF button', manual_ref='32-12', x=281.5, y=426.4, dia=17.2, h=3.0, hole_dia=19.7, style='unlit',
    conf=conf(), note='round cap 17.2 in a 19.7 ring; 4.9 mm white centre dot; legend MOTOR OFF below')
add(id='deck.motor_off_led', section='deck', type='led', name='MOTOR OFF centre dot', manual_ref='32-12', x=281.5, y=426.4, dia=4.9, h=3.1, light='#f2f2f4', lit=True,
    conf=conf(), note='drawn by model/extra.js')

# ---------------- performance pad section (manual p39-40) ----------------
for cid, x, y, w, d, txt, ref in [('pads.shift', 19.81, 394.8, 11.8, 8.2, 'SHIFT', '39-2'), ('pads.five_eight', 37.81, 394.8, 11.8, 8.2, '5-8', '39-1'),
                                  ('pads.hot_cue', 21.06, 412.8, 14.8, 7.2, 'HOT CUE', '39-3'), ('pads.sampler', 41.56, 412.8, 14.7, 7.2, 'SAMPLER', '39-3')]:
    add(id=cid, section='pads', type='button', name=f'{txt} button', manual_ref=ref, x=x, y=y, w=w, d=d, h=2.5, corner_r=1.0, hole={'w': w + 1.2, 'd': d + 1.2},
        style='plain', cap_text=txt, cap_color='#242528', cap_text_lit=False, light='#e8e8ea', conf=conf(),
        note={'pads.shift': 'legend printed reversed (dark on a white box) on the cap: extra.js adds the box', 'pads.five_eight': 'legend in a printed white frame (extra.js)'}.get(cid, 'white legend'))
PADC = [('#ff3b3b', 'red'), ('#ff9a2a', 'orange'), ('#2f6dff', 'blue'), ('#f2e32a', 'yellow')]
for i, x in enumerate([21.56, 42.11, 62.53, 83.08]):
    add(id=f'pads.pad_{i + 1}', section='pads', type='performance_pad', name=f'Performance Pad {i + 1}', manual_ref='40-4', x=x, y=434.2, w=15.5, d=10.0, h=2.5,
        corner_r=1.0, style='unlit', cap_color='#1c1c1e', light=PADC[i][0], rim={'outer': [14.5, 9.0], 'inner': [12.9, 7.4]},
        conf=conf(), note=f'rubber pad with a lit rim (outline lit {PADC[i][1]} in the maker render, Hot Cue colours); rim drawn by extra.js')

# ---------------- tone arm section (manual p20-21) ----------------
TA = {
    'kind': V('universal S-shaped tone arm, gimbal-supported bearing, static balance', 'pub', SPEC),
    'pivot': {'x': 91.5, 'y': 74.0, 'c': 'drw', 'src': M(15), 'note': 'common centre of the arm-base circles D 122.7, 120.3, 116.5, 85.9, 84.4, 81.5, 80.5, 72.8 (least-squares fits, max residual < 0.1 mm)'},
    'effective_length_mm': V(230, 'pub', SPEC), 'overhang_mm': V(15, 'pub', SPEC),
    'offset_angle_deg': V(22.0, 'drw', M(15), 'not published: head shell axis 33.5 deg minus the pivot-stylus line 11.5 deg (standard 22 deg for this arm length)'),
    'pivot_to_spindle_mm': {'measured': 215.0, 'published_derived': 215.0, 'c': 'drw', 'src': M(15), 'note': 'effective length 230 minus overhang 15; the drawing gives 215.0'},
    'rest_stylus': {'x': 316.9, 'y': 119.8, 'c': 'drw', 'src': M(15), 'note': 'point on the head shell axis 230 mm from the pivot, 1.9 mm behind the shell front edge; no cartridge is supplied or drawn'},
    'pivot_to_stylus_line_deg': 11.5,
    'headshell_axis_deg': V(56.5, 'drw', M(15), 'degrees from +y (toward the DJ) toward +x; the shell points front-right at rest (33.5 deg below +x)'),
    'arm_axis_h_mm': V(32.1, 'drw', M(16), 'tube 115.6-125.1 mm above the desk in the front elevation = axis 120.35, top face 88.25'),
    'top_h_mm': V(54.0, 'drw', M(16), 'gimbal yoke top 142.25 mm above the desk (front elevation): the tallest fixed part'),
    'tube_dia_mm': V(9.5, 'drw', M(16), 'front elevation 9.5; top view 9.4'),
    'tube_path_rest_xy': {'points': [[91.5, 74.0], [105.0, 75.0], [120.0, 75.9], [143.0, 76.6], [150.0, 75.2], [176.1, 70.65], [205.0, 65.55], [214.5, 64.6],
                                     [222.8, 65.05], [230.9, 66.6], [238.8, 69.4], [244.0, 71.6], [248.6, 74.6], [261.0, 82.8]],
                          'c': 'drw', 'src': M(15), 'note': 'tube centre line from its two edges in the top view; straight run x 147-205 at -10 deg, S-bend x 205-249, then straight into the shell nut at 33.5 deg'},
    'rear_stub': {'dir_xy': [-0.9945, -0.1045], 'length_mm': 64.0, 'dia_mm': 12.0, 'c': 'drw', 'src': M(15), 'note': 'counterweight axis (edges of the weight) passes through the pivot at 6.0 deg; diameter est'},
    'counterweight': {'centre_behind_pivot_mm': V(44.85, 'drw', M(15)), 'dia_mm': V(29.7, 'drw', M(15), 'body; knurled rings 30-33 (front elevation 30)'), 'length_mm': V(29.4, 'drw', M(15)),
                      'end_cap': {'dia_mm': 31.0, 'len_mm': 7.6, 'c': 'drw', 'src': M(15), 'note': 'knurled rear ring of the balance weight'},
                      'pressure_ring': {'dia_mm': 31.0, 'len_mm': 7.8, 'scale': '0-4 g, 1 scale 0.1 g (spec)', 'c': 'drw', 'src': M(15)},
                      'finish': 'black, knurled rings'},
    'gimbal_yoke': {'len_mm': 54.0, 'w_mm': 11.0, 'bottom_h_mm': 26.0, 'yaw_deg': -47.0, 'top_h_mm': 54.0, 'centre_offset_xy': [0.0, 0.0], 'screws_local_x': [0.0],
                    'c': 'photo', 'src': G(3), 'note': 'arch over the bearing seen in the top render as a bar from (68, 96.5) to (105, 56.8); top height drw'},
    'turret': {'dia_mm': 30.0, 'h_mm': 24.0, 'c': 'est', 'src': M(16), 'note': 'bearing housing x 82-122, z 104-133 in the front elevation'},
    'base_well': {'dia_mm': V(122.7, 'drw', M(15)), 'depth_mm': V(1.0, 'est', G(3)), 'rings_dia_mm': [72.8, 81.5, 116.5], 'lip_dia_mm': [116.5, 120.3, 122.7]},
    'height_ring': {'dia_mm': V(85.9, 'drw', M(15)), 'h_mm': V(9.5, 'est', M(16)), 'scale': '0 1 2 3 4 5 6mm (printed: 6mm, 5, 3, 2, 1, 0 visible)', 'range_mm': V('6 mm', 'pub', SPEC)},
    'headshell': {'root_xy': [272.0, 90.1], 'plate_len_mm': 51.0, 'plate_w_mm': 20.0, 'plate_t_mm': 2.5, 'nut_dia_mm': 12.5, 'nut_len_mm': 13.1, 'finger_lift_len_mm': 22.0,
                  'c': 'drw', 'src': M(15), 'note': 'nut x 261.0-272.0; shell front end about (318.5, 120.8); plate 21.4 wide at the front; finger lift toward the rear-right'},
    'arm_rest': {'x': 146.5, 'y': 76.0, 'h_mm': 27.0, 'c': 'drw', 'src': M(15), 'note': 'rest post with the arm clamper (p21 items 8 and 9) across the tube, 55 mm from the pivot'},
    'arm_lift': {'x': 118.0, 'y': 76.5, 'dia_mm': 9.0, 'h_mm': 22.0, 'c': 'est', 'src': M(15), 'note': 'lift bar under the tube beside the bearing housing'},
    'reusable_note': 'model/extra.js draws the arm from these parameters only (same builder as the sl-1200mk7 dossier).'}
add(id='tonearm.arm', section='tonearm', type='tonearm', name='Tone arm (S-shaped, static balance, gimbal)', manual_ref='20, 61', x=91.5, y=74.0, dia=122.7, h=54.0,
    tonearm=TA, conf=conf(h='drw'), note='drawn by model/extra.js')
add(id='tonearm.balance_weight', section='tonearm', type='counterweight', name='Balance weight', manual_ref='20-2', x=46.9, y=69.3, dia=29.7, h=33.25,
    conf=conf(h='drw'), note='axis 121.5 mm above the desk (front elevation); length 29.4')
add(id='tonearm.pressure_ring', section='tonearm', type='stylus_pressure_ring', name='Stylus pressure adjustment ring', manual_ref='20-3', x=57.7, y=70.4, dia=31.0, h=33.25,
    conf=conf(h='drw'), note='front knurled ring of the weight, x 53.8-61.6')
add(id='tonearm.height_dial', section='tonearm', type='arm_height_ring', name='Height adjustment dial', manual_ref='20-1', x=91.5, y=74.0, dia=85.9, h=9.5,
    conf=conf(h='est'), note='knurled ring around the arm base; printed scale 0-6mm')
add(id='tonearm.height_lock', section='tonearm', type='tonearm_lock', name='Height adjustment lock', manual_ref='20-5', x=79.8, y=54.2, dia=10.6, h=15.5,
    conf=conf(h='est'), note='round knob with a lever tab toward the rear-left (x 67-75)')
add(id='tonearm.anti_skating', section='tonearm', type='tonearm_dial', name='Anti skating dial', manual_ref='20-6', x=96.5, y=34.2, dia=22.8, h=22.1, base_z=16.8,
    conf=conf(h='drw'), src=M(15), note='knurled dial (22.3/22.8) with an 8.2 mm centre; front elevation z 105.0-110.3; triangle index below it at (96.5, 47)')
add(id='tonearm.lifter_lever', section='tonearm', type='cue_lever', name='Lifter lever', manual_ref='20-7', x=113.0, y=53.0, tip={'x': 150.5, 'y': 37.5}, h=25.0,
    conf=conf(h='drw'), note='lever from a U-slot base at (113, 53) to a capsule knob (140-158, 33-42); rises toward the knob (front elevation)')
add(id='tonearm.arm_rest', section='tonearm', type='arm_rest', name='Arm rest', manual_ref='21-8', x=146.5, y=76.0, h=27.0, conf=conf(h='drw'), note='post x 142.6-150.5')
add(id='tonearm.arm_clamper', section='tonearm', type='arm_clamp', name='Arm clamper', manual_ref='21-9', x=146.5, y=76.0, h=45.0, conf=conf(h='drw'),
    note='clip over the tube on the rest; top 133.5 mm above the desk (front elevation)')
add(id='tonearm.headshell', section='tonearm', type='headshell', name='Headshell', manual_ref='21-10', x=295.0, y=105.4, w=55.7, d=21.4, h=36.0,
    conf=conf(h='drw'), note='axis at 33.5 deg; head shell 100-127 mm above the desk in the front elevation; no cartridge supplied')
add(id='deck.magvel_storage', section='deck', type='clamp_storage', name='Magvel Clamp storage', manual_ref='20-4', x=37.5, y=126.5, dia=15.1, post_dia=5.8, h=6.0,
    conf=conf(h='est'), note='round seat (15.1 / 14.1 / 13.5) with a 5.8 mm post')

# ---------------- platter ----------------
add(id='deck.platter', section='deck', type='turntable_platter', name='Turntable platter (with slip mat)', manual_ref='15, 61', x=176.5, y=271.5, dia=332.0, h=13.2,
    rim={'bottom_r': 166.0, 'bottom_h': 0.85, 'cone_top_r': 151.0, 'cone_top_h': 9.9, 'chamfer_top_r': 149.2, 'top_h': 11.6, 'c': 'drw', 'src': M(16),
         'note': 'outer circle 332.02 mm (top view; published 332); front elevation: rim bottom 89.1, dot cone to 98.15 (D 302), platter top 99.86 (D 298.3), mat top 101.46 above the desk'},
    strobe={'rows': [{'r_top_view': 153.0, 'count': 168, 'dot_mm': 1.4, 'reads': '+7.2 %'}, {'r_top_view': 156.0, 'count': 174, 'dot_mm': 1.4, 'reads': '+3.3 %'},
                     {'r_top_view': 159.25, 'count': 180, 'dot_mm': 2.6, 'reads': '0 %'}, {'r_top_view': 162.5, 'count': 186, 'dot_mm': 1.4, 'reads': '-3.3 %'}],
            'c': 'photo', 'src': G(3), 'note': 'counts by Fourier analysis along each row of the maker top render; 180/168 = +7.1 %, 180/174 = +3.4 %, 180/186 = -3.2 % match the printed legend +7.2 / 3.3 / 0 / -3.3 %'},
    slipmat={'dia': 295.8, 'top_h': 13.2, 'thickness': 1.6, 'color': '#323234', 'ring_r': 141.0, 'ring_color': '#4a4b50', 'c': 'drw', 'src': M(16),
             'note': 'felt slip mat (supplied); two software logos printed on it are brand marks and are not drawn'},
    platter_color='#121214', dot_color='#d9dadd', chamfer_color='#c4c5c8',
    material=V('aluminium die-cast, diameter 332 mm', 'pub', SPEC), conf=conf(h='drw'), note='drawn by model/extra.js')
add(id='deck.spindle', section='deck', type='spindle', name='Center spindle', manual_ref='15', x=176.5, y=271.5, dia=7.2, h=18.75, top_dia=4.0, top_h=30.35,
    conf=conf(h='drw', size='drw'), src=M(16), note='front elevation: 7.2 mm shaft to 107.0, a 4.0 mm top to 118.6 mm above the desk (seat for the Magvel Clamp); top view circle 7.6')
add(id='deck.magvel_clamp', section='deck', type='record_clamp', name='Magvel Clamp (on the spindle)', manual_ref='5, 20', x=176.5, y=271.5, dia=60.0, h=35.25,
    profile_rh=[[30.0, 14.05], [30.0, 16.55], [17.75, 16.55], [17.75, 21.35], [19.75, 21.35], [19.75, 26.25], [22.0, 26.25], [22.0, 27.25], [14.25, 27.25], [14.25, 33.25], [6.0, 35.25], [0.0, 35.25]],
    conf={'pos': 'drw', 'size': 'photo', 'h': 'photo', 'tol_mm': {'pos': 0.3, 'size': 1.5, 'h': 1.5}}, src=G(4),
    note='supplied clamp shown on the spindle in all maker renders; profile (radius, height above the top face) read on the straight front render scaled by the body width; drawn by extra.js')

# ---------------- top prints ----------------
P = []
def pr(**k): P.append(k); return k
pr(id='platter.gap', kind='recess_ring', centre=[176.5, 271.5], r0=166.0, r1=168.3, color='#050506')
pr(id='tonearm.well', kind='recess_ring', centre=[91.5, 74.0], r0=0.0, r1=61.35, color='#101013')
pr(id='tonearm.well_lip', kind='recess_ring', centre=[91.5, 74.0], r0=58.25, r1=61.35, color='#2a2b2f')
pr(id='display.strip', kind='printed_fill', rect=[155.0, 64.45, 343.71, 93.95], r=1.2, color='#0a0a0b', note='gloss-black strip holding the display, APPLICATION, DECK/UTILITY and NEEDLE MODE')
pr(id='deck.illuminator_surround', kind='recess', rect=[328.6, 167.6, 342.4, 195.4], r=6.9, color='#0e0e10')
for i in range(17):
    x = 219.5 + 6.25 * i
    if i == 8: continue
    s = 1.9 if i % 4 == 0 else 1.52 if i % 2 == 0 else 1.03
    pr(id=f'pitch.scale_dot_{i}', kind='printed_box', rect=[round(x - s / 2, 3), round(41.72 - s / 2, 3), round(x + s / 2, 3), round(41.72 + s / 2, 3)], r=s / 2, color='#e6e7ea')
for t, x in [('\u22128', 219.7), ('6', 232.0), ('4', 244.5), ('2', 257.0), ('2', 282.0), ('4', 294.5), ('6', 307.0), ('+8', 319.7)]:
    pr(id=f'pitch.scale_label_{x}', kind='printed_text', rect=[x - 3, 44.6, x + 3, 47.2], text=t, text_size=2.6, color='#e6e7ea')
pr(id='pitch.scale_label_0', kind='printed_text', rect=[266.5, 40.4, 272.5, 43.0], text='0', text_size=2.6, color='#e6e7ea')
pr(id='pitch.reset_label', kind='printed_text', rect=[281.2, 52.9, 293.2, 55.5], text='RESET', text_size=2.5, align='left', color='#e6e7ea')
pr(id='deck.application_label', kind='printed_text', rect=[222.6, 71.4, 248.0, 74.2], text='APPLICATION', text_size=2.3, align='left', color='#e6e7ea')
pr(id='deck.deck_label', kind='printed_text', rect=[222.6, 83.6, 236.0, 86.2], text='DECK', text_size=2.3, align='left', color='#e6e7ea')
pr(id='deck.utility_label', kind='printed_text', rect=[222.3, 87.0, 236.0, 89.2], text='-UTILITY', text_size=1.7, align='left', color='#e6e7ea')
pr(id='deck.needle_label_dvs', kind='printed_text', rect=[310.3, 73.7, 340.0, 76.3], text='DIGITAL VINYL', text_size=2.6, align='left', color='#e6e7ea')
pr(id='deck.needle_label_analog', kind='printed_text', rect=[310.3, 82.0, 332.0, 84.7], text='ANALOG', text_size=2.6, align='left', color='#e6e7ea')
for t, y, s in [('+7.2', 153.2, 1.1), ('3.3', 156.25, 1.1), ('0', 159.75, 1.9), ('\u22123.3', 162.9, 1.1)]:
    pr(id=f'deck.strobe_legend_{t}', kind='printed_text', rect=[331.0, y - 1.3, 338.4, y + 1.3], text=t, align='right', text_size=2.3, color='#e6e7ea')
    pr(id=f'deck.strobe_legend_dot_{t}', kind='printed_box', rect=[330.4 - s / 2, y - s / 2, 330.4 + s / 2, y + s / 2], r=s / 2, color='#e6e7ea')
pr(id='deck.strobe_legend_pct', kind='printed_text', rect=[340.2, 158.5, 343.6, 161.0], text='%', text_size=2.3, color='#e6e7ea')
for i, r in enumerate([[339.3, 153.0, 341.4, 153.35], [341.05, 153.0, 341.4, 157.2], [341.05, 161.4, 341.4, 163.1], [339.3, 162.75, 341.4, 163.1]]):
    pr(id=f'deck.strobe_legend_bracket_{i}', kind='printed_line', rect=r, color='#e6e7ea')
pr(id='deck.mark_strobe', kind='printed_box', rect=[313.3, 166.1, 318.7, 171.15], r=1.8, color='#d8d9dc', note='white D-shaped mark next to the platter (render)')
pr(id='deck.mark_rear', kind='printed_box', rect=[174.5, 96.35, 178.5, 100.65], r=1.6, color='#d8d9dc', note='white D-shaped mark behind the platter, in line with the spindle')
pr(id='deck.motor_off_label', kind='printed_text', rect=[270.5, 439.0, 292.5, 441.6], text='MOTOR OFF', text_size=2.4, color='#e6e7ea')
for nm, outer, inner in [('pads.shift_frame', [7.85, 387.25, 49.76, 402.35], [9.53, 388.83, 48.07, 400.77]), ('pads.mode_frame', [7.85, 405.8, 54.76, 419.8], [9.43, 407.48, 53.07, 418.12]),
                         ('pads.pad_frame', [7.85, 423.25, 96.75, 445.15], [9.3, 424.7, 95.3, 443.7])]:
    pr(id=nm + '_fill', kind='printed_fill', rect=inner, r=0.8, color='#121214')
    pr(id=nm, kind='printed_frame', rect=outer, r=1.2, color='#3a3b3f', line_mm=0.45)
for nm, r, t in [('pads.inst_doubles', [29.66, 402.99, 45.94, 405.23], 'INST.DOUBLES'), ('pads.stems', [16.83, 420.35, 25.28, 422.59], 'STEMS'),
                 ('pads.scratch_bank', [33.06, 420.37, 50.04, 422.61], 'SCRATCH BANK')]:
    pr(id=nm, kind='printed_box', rect=r, r=0.2, color='#b9babd', text=t, text_color='#151517', text_size=1.75)
for nm, r, t in [('pads.parameter_1', [19.81, 445.56, 43.79, 448.3], '\u25c4 PARAMETER 1 \u25ba'), ('pads.parameter_2', [60.82, 445.56, 84.8, 448.3], '\u25c4 PARAMETER 2 \u25ba')]:
    pr(id=nm + '_frame', kind='printed_frame', rect=r, r=0.2, color='#b9babd', line_mm=0.35)
    pr(id=nm, kind='printed_text', rect=r, text=t, text_size=1.75, color='#b9babd')
pr(id='brand.maker_logo', kind='brand_mark', rect=[9.4, 6.0, 57.1, 12.8], note='maker logo: not drawn')
pr(id='deck.product_line', kind='printed_text', rect=[62.6, 8.4, 111.3, 11.2], text='PROFESSIONAL TURNTABLE', text_size=2.5, color='#e6e7ea')
pr(id='brand.model_name', kind='brand_mark', rect=[116.0, 7.4, 147.1, 11.1], note='model name: not drawn')
pr(id='brand.mat_logo_left', kind='brand_mark', rect=[68.0, 265.0, 121.0, 277.0], note='DJ software logo on the slip mat: not drawn')
pr(id='brand.mat_logo_right', kind='brand_mark', rect=[214.0, 264.0, 306.0, 278.0], note='DJ software logo on the slip mat: not drawn')
pr(id='rear_marks.usb', kind='printed_text', rect=[225.0, 6.1, 232.2, 8.5], text='USB', text_size=2.2, color='#e6e7ea', note='marks the rear USB port position')
pr(id='rear_marks.usb_tick', kind='printed_line', rect=[228.26, 4.18, 228.76, 5.38], color='#e6e7ea')
pr(id='rear_marks.power', kind='printed_icon', rect=[251.2, 6.45, 253.8, 8.95], icon='power', color='#e6e7ea', note='marks the rear power button')
pr(id='rear_marks.power_tick', kind='printed_line', rect=[252.26, 4.18, 252.76, 5.38], color='#e6e7ea')
pr(id='tonearm.anti_skating_index', kind='printed_box', rect=[95.6, 46.2, 97.4, 48.0], r=0.3, color='#e6e7ea')

# ---------------- faces ----------------
front = {'size_mm': [W, TOP], 'view': 'seen from the front (DJ side); x as on top', 'src': M(16),
         'controls': [{'id': 'front.brake', 'name': 'Brake adjusting switch (3 positions)', 'type': 'switch', 'style': 'slide_3pos', 'manual_ref': '16-1', 'x': 223.5, 'z': 67.2,
                       'w': 7.6, 'hgt': 4.4, 'protrude': 2.0, 'recess': {'x0': 213.8, 'x1': 233.2, 'z0': 61.6, 'z1': 72.7}, 'surface': 'front',
                       'conf': {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.6}}, 'src': M(16), 'note': 'slider in a 19.4 x 11.1 recess; brake symbols (short / mid / long) and BRAKE printed below; drawn at the centre position'}],
         'prints': [{'id': 'front.brake_recess', 'kind': 'recess', 'rect_xz': [213.8, 61.6, 233.2, 72.7], 'r': 1.0, 'color': '#0b0b0c'},
                    {'id': 'front.brake_label', 'kind': 'printed_text', 'x': 223.5, 'z': 56.8, 'text': 'BRAKE', 'size': 2.2}],
         'note': 'parting line between the top plate and the body at z 73.2'}
rear = {'size_mm': [W, TOP], 'view': "seen from behind; x_rear_view runs from the viewer's left (= unit right end)", 'src': M(17),
        'well': {'x0': 142.4, 'x1': 275.8, 'z0': 18.0, 'z1': 52.0, 'x_rear_view': [77.2, 210.6], 'depth_mm': V(4.0, 'est', G(5)), 'c': 'drw', 'src': M(17),
                 'note': 'one recessed bay with four framed boxes (power, USB, SIGNAL GND, PHONO OUT); each box has a black label band at its foot'},
        'controls': [
            {'id': 'rear.power', 'name': 'Power button', 'type': 'button', 'style': 'unlit grey', 'manual_ref': '17-1', 'x': 252.8, 'x_rear_view': 100.2, 'z': 41.0, 'w': 17.8, 'd': 13.8,
             'protrude': 2.5, 'frame': {'w': 21.1, 'hgt': 17.6}, 'surface': 'rear', 'conf': {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.5}}, 'src': M(17), 'note': 'rocker-style push key in a black frame; standby mark below'},
            {'id': 'rear.usb', 'name': 'USB port (Type-C)', 'type': 'socket', 'style': 'usb_c', 'manual_ref': '17-2', 'x': 228.6, 'x_rear_view': 124.4, 'z': 43.3,
             'opening': {'w': 8.6, 'hgt': 2.7}, 'surface': 'rear', 'conf': {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.5}}, 'src': M(17)},
            {'id': 'rear.signal_gnd', 'name': 'SIGNAL GND terminal', 'type': 'terminal', 'style': 'ground', 'manual_ref': '17-3', 'x': 206.3, 'x_rear_view': 146.7, 'z': 37.0, 'dia': 12.8,
             'protrude': 5.0, 'protrude_note': 'est: from the floor of the 4 mm well; the maker top render shows nothing past the top plate edge', 'surface': 'rear', 'conf': {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.5}}, 'src': M(17), 'note': 'knurled grey knob 12.7-13.0'},
            {'id': 'rear.phono_out_r', 'name': 'PHONO OUT R (RCA)', 'type': 'socket', 'style': 'rca_red', 'manual_ref': '17-4', 'x': 181.5, 'x_rear_view': 171.5, 'z': 36.9, 'dia': 14.5,
             'protrude': 5.0, 'protrude_note': 'est: from the floor of the 4 mm well; the maker top render shows nothing past the top plate edge', 'label': 'R', 'print_label': False, 'surface': 'rear', 'conf': {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.5}}, 'src': M(17), 'note': 'red ring in the maker rear render'},
            {'id': 'rear.phono_out_l', 'name': 'PHONO OUT L (RCA)', 'type': 'socket', 'style': 'rca_white', 'manual_ref': '17-4', 'x': 156.5, 'x_rear_view': 196.5, 'z': 36.9, 'dia': 14.5,
             'protrude': 5.0, 'protrude_note': 'est: from the floor of the 4 mm well; the maker top render shows nothing past the top plate edge', 'label': 'L', 'print_label': False, 'surface': 'rear', 'conf': {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.5}}, 'src': M(17)}],
        'prints': [
            {'id': 'rear.box_power', 'kind': 'printed_frame', 'rect_xz_rear_view': [88.6, 19.6, 111.8, 50.4], 'r': 1.0},
            {'id': 'rear.box_usb', 'kind': 'printed_frame', 'rect_xz_rear_view': [117.2, 19.6, 131.6, 50.4], 'r': 1.0},
            {'id': 'rear.band_usb', 'kind': 'printed_box', 'rect_xz_rear_view': [117.2, 19.6, 131.6, 23.2], 'color': '#0b0b0c', 'text': 'USB'},
            {'id': 'rear.box_gnd', 'kind': 'printed_frame', 'rect_xz_rear_view': [133.2, 19.6, 159.6, 50.4], 'r': 1.0},
            {'id': 'rear.band_gnd', 'kind': 'printed_box', 'rect_xz_rear_view': [133.2, 19.6, 159.6, 23.2], 'color': '#0b0b0c', 'text': 'SIGNAL GND'},
            {'id': 'rear.box_phono', 'kind': 'printed_frame', 'rect_xz_rear_view': [162.2, 19.6, 205.9, 50.4], 'r': 1.0},
            {'id': 'rear.band_phono', 'kind': 'printed_box', 'rect_xz_rear_view': [162.2, 19.6, 205.9, 23.2], 'color': '#0b0b0c', 'text': 'PHONO OUT'},
            {'id': 'rear.label_r', 'kind': 'printed_text', 'x': 181.5, 'x_rear_view': 173.5, 'z': 27.5, 'text': 'R'},
            {'id': 'rear.label_l', 'kind': 'printed_text', 'x': 156.5, 'x_rear_view': 197.5, 'z': 27.5, 'text': 'L'},
            {'id': 'rear.brand_left', 'kind': 'brand_mark', 'rect_xz_rear_view': [13.0, 65.5, 53.5, 73.5], 'note': 'DJ software logo: not drawn'},
            {'id': 'rear.brand_right', 'kind': 'brand_mark', 'rect_xz_rear_view': [268.0, 65.5, 337.5, 74.0], 'note': 'DJ software logo: not drawn'}]}
left = {'size_mm': [D, TOP], 'view': "seen from the left end; y from the viewer's left (= rear)", 'src': M(18),
        'recess': {'y0': 147.0, 'y1': 329.0, 'z0': 29.8, 'z1': 66.0, 'plate': {'y0': 221.0, 'y1': 319.2}, 'depth_mm': V(4.7, 'est', G(6), 'floor taken flush with the set-back lower body face (inset 6.0 from the top plate edge)'), 'c': 'drw', 'src': M(18),
                   'note': 'y from the side drawing p18 (1.09957 mm/pt); heights from the maker side render (p18 is stretched about 7 % vertically); the inlet plate y 221-319.2 is lighter than the recess'},
        'controls': [
            {'id': 'left.kensington', 'name': 'Kensington security slot', 'type': 'socket', 'style': 'kensington', 'manual_ref': '18-1', 'y': 245.0, 'z': 49.4, 'w': 3.1, 'hgt': 7.0,
             'surface': 'left', 'conf': {'pos': 'drw', 'size': 'drw', 'h': 'photo', 'tol_mm': {'pos': 1.0}}, 'src': M(18)},
            {'id': 'left.ac_in', 'name': 'AC IN (IEC C14 inlet)', 'type': 'socket', 'style': 'iec c14', 'manual_ref': '18-2', 'y': 290.1, 'z': 49.4, 'w': 25.3, 'hgt': 18.9,
             'flange_w': 29.7, 'surface': 'left', 'conf': {'pos': 'drw', 'size': 'drw', 'h': 'photo', 'tol_mm': {'pos': 1.0}}, 'src': M(18), 'note': 'outer 29.7 x 23.6, opening 25.3 x 18.9; two fixing screws either side (render)'}],
        'prints': [{'id': 'left.lock_icon', 'kind': 'printed_icon', 'y': 245.0, 'z': 41.0, 'icon': 'lock'}, {'id': 'left.ac_label', 'kind': 'printed_text', 'y': 290.1, 'z': 34.6, 'text': 'AC IN'}]}
right = {'size_mm': [D, TOP], 'controls': [], 'prints': [], 'note': 'plain: no drawing or maker render of this end; the maker 3/4 renders show it plain'}

body = {
    'published': {'width_mm': V(453, 'pub', SPEC, "maker 'W' = the long side; the unit is used portrait (battle layout), so 453 is our depth (y)"),
                  'depth_mm': V(353, 'pub', SPEC, "maker 'D' = the short side = our width (x)"),
                  'height_mm': V(159, 'pub', SPEC, 'max. external height; see conflicts'), 'weight_kg': V(12.2, 'pub', SPEC),
                  'conflicts': ["Maker gives 453 x 353 x 159 mm as W x D x H; in use (DJ at the short edge with the pads and START/STOP) the 353 mm side faces the DJ, so this dossier's top is 353 wide (x) by 453 deep (y). Same numbers, axes swapped.",
                                'Height 159 mm (maker max. external) vs 142.3 mm for the tallest fixed part (gimbal yoke) in the front elevation; the raised target illuminator reaches about 115.2 mm and the clamp about 123.5 mm. The 16.7 mm difference is not explained (dust cover? feet at full extension?); the drawing value is used for the model.',
                                'Standby power 0.3 W (manual p61) vs 0.5 W (maker launch page).',
                                'Manual p18 side elevation is about 7 % taller than the front/rear elevations and the maker side render for the same parts; p18 is used only for positions along the end.']},
    'measured': {'top_face_width_mm': V(353.0, 'pub', SPEC, 'scale reference of the top drawing (outer outline 234.860 pt)'),
                 'top_face_depth_mm': V(453.0, 'drw', M(15), '301.392 pt x 1.503025 = 453.0 (published 453: 0.00 %)'),
                 'top_face_above_desk_mm': V(88.25, 'drw', M(16), 'front and rear elevations: top surface 88.25 mm above the insulator bottoms (feet at factory height); maker front render 89.3'),
                 'top_plate_band_mm': V(15.05, 'drw', M(16), 'parting line at z 73.2 in the front elevation; top edge rounded to 1.0 mm inset'),
                 'body_layers': {'top_plate': {'z0': 73.2, 'z1': 88.25, 'edge_inset_top': 1.0}, 'main_body': {'z0': 41.8, 'z1': 73.2, 'inset': 1.3},
                                 'tray': {'z0': 30.0, 'z1': 41.8, 'inset': 6.0}, 'plinth': {'x0': 71.6, 'x1': 281.2, 'z0': 7.0, 'z1': 41.8, 'inset_y': 1.3, 'bottom_chamfer': {'z': 12.0, 'inset': 7.3}},
                                 'c': 'drw', 'src': M(16), 'note': 'front elevation: face lines at z 88.25 / 86.25 / 73.2 / 41.8; plinth x 71.6-281.2 narrowing to 78.9-274.0 at z 8.2, bottom 6.1-8.2; set-back dark band z 30-41.8 over the insulators in the front and side renders (tray inset est)'},
                 'tallest_part_above_top_mm': V(54.0, 'drw', M(16)),
                 'scale_checks': ['Top drawing p15 (vector): outer outline 234.860 x 301.392 pt; 353 mm / width = 1.503023 mm/pt and 453 mm / depth = 1.503026 mm/pt (0.0002 % apart): isotropic, used 1.503025.',
                                  'Platter outer circle 220.903 pt = 332.02 mm (published 332, +0.006 %); spindle centre (176.5, 271.5) = exactly on the centre line of the 353 mm width.',
                                  'Pivot to spindle 215.0 mm (published effective length 230 minus overhang 15 = 215). Head shell offset angle 22.0 deg (standard).',
                                  'Maker top render (1792x1390): body 1036 x 1330 px, aspect 1.2838 vs 453/353 = 1.2833 (0.04 %); platter about 333 mm, strobe rows at r 153 / 156 / 159.25 / 162.5.',
                                  'Front elevation p16 (vector): body 418.36 pt = 353 mm gives 0.84377 mm/pt; top 88.25 mm; maker straight front render gives 89.3 mm (1.2 %), maker side render 88.2 mm.',
                                  'Rear elevation p17: same 418.36 pt width (same scale), top 88.25 mm again; the USB and power marks printed on the top rear edge (x 228.5 / 252.5) line up with the rear USB (228.6) and power button (252.8).',
                                  'Side drawing p18 depth 411.98 pt = 453 mm (1.09957 mm/pt): AC IN and the Kensington slot at y 290.1 / 245.0 agree with the maker side render (290.1 / 245.1).',
                                  'Insulators 64.8 mm in the front elevation and about 65 in the side elevation.']},
    'silhouette_top': {'shape': 'rounded rectangle', 'corner_radius_mm': V(2.0, 'drw', M(15)), 'outline_mm': [[0, 0], [W, 0], [W, D], [0, D]],
                       'extras': 'platter, tone arm, clamp, illuminator and keys stand above the plate; insulators under the four corners'},
    'modules': [],
    'feet': {'count': 4, 'shape': 'insulators: knurled 64.8 mm ring, rubber pad, cup under the body', 'diameter_mm': V(64.8, 'drw', M(16)), 'height_mm': V(30.0, 'drw', M(16), 'insulator bottom to the body underside over the feet'),
             'ring': {'z0': 1.5, 'z1': 24.6, 'dia': 64.8}, 'pad': {'z0': 0.0, 'z1': 1.5, 'dia': 58.0}, 'cup': {'z0': 24.6, 'z1': 30.0, 'dia_bottom': 60.0, 'dia_top': 52.0},
             'centres_mm': [{'x': 34.9, 'y': 34.9}, {'x': 318.1, 'y': 34.9}, {'x': 34.9, 'y': 418.1}, {'x': 318.1, 'y': 418.1}],
             'conf': {'pos': 'drw', 'tol_mm': {'pos': 3.0}}, 'note': 'x from the front elevation (2.5-67.3 and 285.3-350.1); y assumed the same inset, the side elevation agrees within about 2 mm'},
    'underside': {'finish': 'not seen: no underside image exists (NOT-FOUND)', 'c': 'est'},
    'side_insets': [{'face': 'rear', 'y0': 77.2, 'y1': 210.6, 'z0': 18.0, 'z1': 52.0, 'r_top': 1.0, 'holds': ['power', 'USB-C', 'SIGNAL GND', 'PHONO OUT R/L'], 'note': 'y0/y1 are x_rear_view'},
                    {'face': 'left', 'y0': 147.0, 'y1': 329.0, 'z0': 29.8, 'z1': 66.0, 'r_top': 1.0, 'holds': ['Kensington slot', 'AC IN']}],
    'top_plate_finish': 'matte black',
    'dust_cover': {'included': V('dust cover in the box', 'pub', M(5)), 'model': 'not modelled'},
    'engine': {'body_color': '#1d1e21', 'top_color': '#18191c', 'face_color': '#1d1e21', 'legend_color': '#e6e7ea', 'legend_dim_color': '#b9babd',
               'skip_face_prints': True, 'top_roughness': 0.7, 'body_roughness': 0.72},
}

srcs = json.load(open(SRC))
ref_files = [{k: s.get(k) for k in ['file', 'url', 'page_url', 'kind', 'view', 'source_type', 'owner', 'pixels', 'notes']} for s in srcs if s.get('file')]
ref_links = [{k: s.get(k) for k in ['url', 'page_url', 'kind', 'owner', 'notes']} for s in srcs if not s.get('file')]

d = {
    'schema_version': '1.1', 'id': 'plx-crss12', 'generated': '2026-12-18',
    'identity': {'brand': 'Pioneer DJ', 'model': 'PLX-CRSS12', 'maker': 'AlphaTheta Corporation (Pioneer DJ brand)', 'category': 'turntable', 'decks': 1, 'mixer_channels': 0,
                 'year_released': V(2023, 'pub', LAUNCH, 'announced 1 August 2023'),
                 'price': V('USD 1,599', 'pub', 'raw/pages/pioneer-us.txt'),
                 'naming': 'Show as "in the style of a hybrid direct-drive DJ turntable"; never as the maker\'s or as affiliated.',
                 'variants': [{'model': 'none', 'note': 'one colour (matte black); no variant parent or regional body differences found (manual covers all regions)'}],
                 'look_modelled': 'powered on, Digital Vinyl mode: pads outline-lit in Hot Cue colours, RESET and MOTOR OFF dots and the START/STOP ring lit, strobe lit blue at the illuminator, Magvel Clamp on the spindle (as in the maker top render)'},
    'coordinate_system': {'units': 'mm', 'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom (pads / START-STOP edge); x right, y toward the DJ',
                          'front_panel': 'x as on top, z up from the desk', 'rear_panel': 'x as on top (x_rear_view = 353 - x from the viewer\'s left when seen from behind), z up from the desk',
                          'left_panel': "y as on top (from the viewer's left = rear), z up", 'heights': 'h is height above the top face; the top face is 88.25 mm above the desk (insulators at factory height)'},
    'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party (saved page text in raw/pages)',
                        'drw': 'measured on the maker\'s vector drawings in the manual (p15 top at 1.503025 mm/pt; p16/p17 elevations at 0.84377 mm/pt; p18 along the end)',
                        'photo': 'measured on a maker render scaled by a published size', 'est': 'estimate', 'mem': 'model memory, not checked'},
    'body': body,
    'materials': [{'part': 'top plate and body', 'material': V('not published', 'est', SPEC), 'finish': V('matte black with special coatings on the tone arm and metal parts', 'pub', LAUNCH), 'color': '#1d1e21'},
                  {'part': 'platter', 'material': V('aluminium die-cast', 'pub', SPEC), 'finish': 'black with a bright diamond-cut chamfer and four rows of strobe dots', 'color': '#121214'},
                  {'part': 'slip mat', 'material': V('felt (supplied slip mat)', 'pub', M(5)), 'finish': 'dark grey felt', 'color': '#323234'},
                  {'part': 'keys', 'material': V('not published', 'est', G(3)), 'finish': 'dark grey caps with white legends', 'color': '#2b2c30'},
                  {'part': 'performance pads', 'material': V('rubber (assumed)', 'est', G(3)), 'finish': 'dark pads with a lit coloured rim', 'color': '#1c1c1e'}],
    'specs': {'type': V('servo type direct drive turntable, analog playback and tone-arm-free DVS control (Digital Vinyl mode)', 'pub', SPEC),
              'motor': V('3-phase brushless DC motor', 'pub', SPEC), 'braking': V('electronic brake; BRAKE switch: 3.5 / 1.0 / 0.5 s', 'pub', SPEC),
              'platter': V('aluminium die-cast, diameter 332 mm', 'pub', SPEC), 'speeds_rpm': V('33 1/3, 45', 'pub', SPEC), 'pitch_range': V('+-8 %, +-16 %, +-50 %', 'pub', SPEC),
              'starting_torque': V('High 0.45 N-m (4.5 kgf-cm) or more, Mid 0.32 N-m, Low 0.2 N-m', 'pub', SPEC), 'start_time': V('0.3 s at 33 1/3 rpm', 'pub', SPEC),
              'wow_flutter': V('0.15 % or less WRMS (JIS WTD)', 'pub', SPEC), 'sn_ratio': V('65 dB (DIN-B)', 'pub', SPEC),
              'tonearm': V('universal S-shape, gimbal bearing, static balance; effective length 230 mm, overhang 15 mm, tracking error within 3 deg, height range 6 mm, stylus pressure 0-4.0 g', 'pub', SPEC),
              'cartridge_weight': V('2.5-12 g (shell weight 2.5-5.5, balance weight only 5-9, sub weight 8.5-12)', 'pub', SPEC),
              'outputs': V('PHONO out RCA x1 set (with SIGNAL GND); USB Type-C x1', 'pub', SPEC), 'performance_pads': V('4 MIDI-mappable pads, modes Hot Cue / Sampler / Stems / Scratch Bank / Roll / Saved Loop (Serato), Hot Cue / Sampler / Track Separation / Sample Scratch / Pad FX1 / Beat Jump (rekordbox)', 'pub', LAUNCH),
              'software': V('Serato DJ Pro, rekordbox (DVS)', 'pub', LAUNCH), 'display': V('OLED (tempo range, key, BPM, deck, software, utility)', 'pub', LAUNCH),
              'power_supply': V('AC 110-240 V, 50/60 Hz (switching supply)', 'pub', SPEC), 'power_consumption': V('8 W; standby 0.3 W (manual) / 0.5 W (launch page)', 'pub', SPEC),
              'dimensions': V('453 x 353 x 159 mm (W x D x H, max.)', 'pub', SPEC), 'mass': V('12.2 kg', 'pub', SPEC),
              'operating': V('+5 to +35 C, 5-85 % RH', 'pub', SPEC),
              'accessories': V('platter, 6 platter screws, screwdriver, Magvel Clamp, slip mat, slip sheet, dust cover, balance weight, sub weight, headshell, shell weight, power cord, audio cable with ground wire, USB cable, quick start guide (no cartridge)', 'pub', M(5))},
    'io': [{'panel': 'rear', 'id': 'rear.power', 'type': 'power_button', 'role': 'power on/standby', 'count': 1},
           {'panel': 'rear', 'id': 'rear.usb', 'type': 'usb_c', 'role': 'USB to PC/Mac or DJ mixer (pads, DVS)', 'count': 1},
           {'panel': 'rear', 'id': 'rear.signal_gnd', 'type': 'ground_terminal', 'role': 'SIGNAL GND', 'count': 1},
           {'panel': 'rear', 'id': 'rear.phono_out_r', 'type': 'rca_red', 'role': 'PHONO OUT R', 'count': 1},
           {'panel': 'rear', 'id': 'rear.phono_out_l', 'type': 'rca_white', 'role': 'PHONO OUT L', 'count': 1},
           {'panel': 'left', 'id': 'left.ac_in', 'type': 'iec_c14', 'role': 'AC IN', 'count': 1},
           {'panel': 'left', 'id': 'left.kensington', 'type': 'kensington', 'role': 'security slot', 'count': 1}],
    'top_panel': {'size_mm': [W, D], 'controls': C, 'panels_and_prints': P,
                  'print_source': 'all positions from the manual p15 vector top view at 1.503025 mm/pt; legend look checked on the maker top render (2.935 px/mm); no maker image is used in the model'},
    'left_panel': left, 'right_panel': right, 'front_panel': front, 'rear_panel': rear,
    'internals': {'known': ['Switching power supply (no transformer) to cut vibration and flux leakage (maker launch page).',
                            'Components upgraded from the PLX-1000 for analog sound (maker launch page, no list).',
                            'Magvel Clamp: magnetic clamp; a dial on top changes how heavy the record feels (maker launch page).'],
                  'not_known': ['No teardown, service manual or parts list found (raw/NOT-FOUND.md).', 'Motor, sensor and board layout unknown.']},
    'models_3d': {'exact': None, 'nearest': [], 'searched': ['recorded in raw/NOT-FOUND.md (Sketchfab, GrabCAD, CGTrader, Thingiverse): none found; nothing downloaded or imported'],
                  'note': 'never import, convert or trace a downloaded 3D model; the model is built from the measurements here'},
    'reference_files': ref_files, 'reference_links': ref_links,
    'gaps': ['No underside image anywhere: plinth and insulator layout under the body are from the elevations and estimated in y.',
             'No drawing or maker render of the right end (assumed plain; the 3/4 renders show no parts there).',
             'Tone arm bearing housing, gimbal yoke and lift mechanism are simplified (yoke from the top render, heights from the front elevation).',
             'Key, pad and dial heights above the top face are estimates (the elevations show them only as thin steps).',
             'The arm-base well has a tail toward the Magvel storage (top view) that is not modelled.',
             'Published height 159 mm is 16.7 mm more than the tallest part in the drawings.'],
}
json.dump(d, open(OUT, 'w'), indent=1, ensure_ascii=False)
print('controls', len(C), 'prints', len(P), 'files', len(ref_files), 'links', len(ref_links))
