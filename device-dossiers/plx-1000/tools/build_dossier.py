"""Build dossier.json for plx-1000 from the measurements in this script (all measured by our own scripts in tools/).
usage: python3 -I tools/build_dossier.py  (run from the device folder)
Measuring source: the maker's vector top drawing in the manual (DRC1694F p9), scaled so the body outline is the published
453 x 353 mm (1.39899 mm/pt in both axes). Heights: vector rear elevation (p10, 1.0000 mm/pt) and vector left-end elevation (p11, 1.64315 mm/pt)."""
import json, math, os, datetime

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAN = 'raw/manuals/PLX-1000_DRC1694F_manual.pdf'
P7, P9, P10, P11, P18 = (MAN + '#page=%d' % p for p in (7, 9, 10, 11, 18))
TOPR = 'raw/photos-official/pioneerdj_plx-1000_1.png'      # maker top render 3882x3023, 8.5563 px/mm (perspective, camera ~1 m up)
LAUNCH = 'raw/photos-official/microcms_68D4F155-77D5-4F3D-9612-EA3EBDAAB54C.png'  # launch top render 4000x3159
ANG = 'raw/photos-official/pioneerdj_plx-1000_2.png'       # maker 3/4 render
REARR = 'raw/photos-official/pioneerdj_plx-1000_3.png'     # maker rear render 3098x970, 6.832 px/mm
SPEC_TXT = 'raw/pages/manual_DRC1694F_specifications_p18-19.txt'
WAYBACK = 'raw/pages/wayback_20230204_pioneerdj_plx-1000_black_specifications.txt'
FAQ_DIM = 'raw/pages/alphatheta_faq_dimensions_weight.txt'
BROCH = 'raw/manuals/PLX-1000_fullcompass_brochure_21676.pdf'
GOLD = 'raw/pages/reverb_listing_102052394_gold_limited.txt'
TEAR_IMG = 'raw/internals/djtt_forum_post_image_12a5f27d.jpeg'
TEAR_TXT = 'raw/pages/djtechtools_forum_teardown_thread_70140.txt'

W, D = 453.0, 353.0
TOP = 89.67          # top face above the desk (p10 rear elevation and p11 end elevation agree: 89.67 / 89.75)
LG = '#e6e7ea'; DIM = '#bfc1c5'


def V(v, c, src=None, note=None):
    o = {'v': v, 'c': c, 'src': src}
    if note: o['note'] = note
    return o


# ---------------- tone arm geometry (measured on p9; heights from p10/p11) ----------------
PIVOT = (379.0, 91.5)
SPINDLE = (181.5, 176.5)
HS_AXIS_DEG = -33.6           # head shell axis, degrees from +y (toward the DJ), negative = toward -x
ax = (math.sin(math.radians(HS_AXIS_DEG)), math.cos(math.radians(HS_AXIS_DEG)))
STYLUS = (332.7, 316.8)       # stylus point at rest (p9: cartridge outline and head shell slots)
HS_ROOT = (360.5, 274.9)      # where the head shell plate leaves the locking nut
eff = math.hypot(STYLUS[0] - PIVOT[0], STYLUS[1] - PIVOT[1])
pv_sp = math.hypot(SPINDLE[0] - PIVOT[0], SPINDLE[1] - PIVOT[1])
line_deg = math.degrees(math.atan2(STYLUS[0] - PIVOT[0], STYLUS[1] - PIVOT[1]))
TUBE_END = (round(HS_ROOT[0] - 13 * ax[0], 1), round(HS_ROOT[1] - 13 * ax[1], 1))
TUBE_PATH = [list(PIVOT), [377.8, 119.8], [377.3, 141.0], [380.5, 165.0], [385.0, 190.0], [387.6, 205.0], [388.3, 215.5], [387.7, 224.3],
             [385.8, 232.8], [382.7, 241.0], [378.4, 248.6], list(TUBE_END)]
CW_C = (385.0, 46.4)          # counterweight centre: x from the rear elevation (end circle), y from the end elevation (u 291.5-321.8)
REAR_DIR = ((CW_C[0] - PIVOT[0]) / math.hypot(CW_C[0] - PIVOT[0], CW_C[1] - PIVOT[1]), (CW_C[1] - PIVOT[1]) / math.hypot(CW_C[0] - PIVOT[0], CW_C[1] - PIVOT[1]))
CW_BEHIND = math.hypot(CW_C[0] - PIVOT[0], CW_C[1] - PIVOT[1])
ARM_H = 32.6                  # arm axis above the top face

tonearm = {
    'kind': V('universal S-shaped tone arm, gimbal-supported bearing, static balance, detachable head shell', 'pub', P18),
    'pivot': {'x': PIVOT[0], 'y': PIVOT[1], 'c': 'drw', 'src': P9, 'note': 'centre of the concentric arm-base circles (122.6, 81.4, 72.6, 61.1, 32.4 mm) in the vector top drawing'},
    'effective_length_mm': V(230, 'pub', P18), 'overhang_mm': V(15, 'pub', P18), 'offset_angle_deg': V(22.0, 'drw', P9, 'head shell axis minus the pivot-stylus line; not stated in the specifications'),
    'pivot_to_spindle_mm': {'measured': round(pv_sp, 2), 'published_derived': 215.0, 'c': 'drw', 'src': P9,
                            'note': 'effective length 230 minus overhang 15 = 215 mm; the drawing gives %.2f mm' % pv_sp},
    'rest_stylus': {'x': STYLUS[0], 'y': STYLUS[1], 'c': 'drw', 'src': P9, 'note': 'stylus point at rest, %.1f mm from the pivot (published effective length 230)' % eff},
    'pivot_to_stylus_line_deg': round(line_deg, 2),
    'headshell_axis_deg': {'v': HS_AXIS_DEG, 'c': 'drw', 'src': P9, 'note': 'degrees from +y (toward the DJ), from the head shell outline and its two slots'},
    'arm_axis_h_mm': V(ARM_H, 'drw', P11, 'tube axis 32.1 above the top face in the end elevation (p11), counterweight axis 32.2 (p11) and 33.2 (rear elevation p10); 32.6 used'),
    'top_h_mm': V(53.5, 'drw', P11, 'gimbal top 143.4 mm above the desk (p11); 52-53 in the rear elevation'),
    'tube_dia_mm': V(9.5, 'drw', P11, 'tube 117.08-126.60 mm above the desk in the end elevation; 9.45 mm wide in the top drawing'),
    'tube_path_rest_xy': {'points': TUBE_PATH, 'c': 'drw', 'src': P9, 'note': 'centre line of the S tube at rest from the pivot to the locking nut, deck mm, from the two tube outlines in the top drawing'},
    'rear_stub': {'dir_xy': [round(REAR_DIR[0], 4), round(REAR_DIR[1], 4)], 'length_mm': 66.0, 'dia_mm': 11.0, 'c': 'drw', 'src': P10,
                  'note': 'direction from the pivot to the counterweight centre (x 385.0 rear elevation, y 46.4 end elevation)'},
    'counterweight': {'centre_behind_pivot_mm': V(round(CW_BEHIND, 1), 'drw', P10),
                      'dia_mm': V(30.0, 'drw', P10, 'end circle 29.94 mm (rear elevation); 30.0 high in the end elevation'),
                      'length_mm': V(31.0, 'drw', P11, 'u 291.5-321.8 in the end elevation incl. the end cap; 30 in the top drawing'),
                      'end_cap': {'dia_mm': 26.95, 'len_mm': 4.0, 'c': 'drw', 'src': P10},
                      'pressure_ring': {'dia_mm': 31.0, 'len_mm': 7.0, 'scale': '0 - 4.0 g, 0.1 g per division; numbers 0, 0.5 ... 3.5 (manual p11 close-up)', 'c': 'drw', 'src': P11},
                      'finish': 'silver (bright machined), knurled bands at both ends (maker renders)'},
    'gimbal_yoke': {'len_mm': 57.0, 'w_mm': 10.0, 'bottom_h_mm': 20.0, 'yaw_deg': 35.0, 'top_h_mm': 53.5, 'centre_offset_xy': [-5.5, 5.0], 'screws_local_x': [], 'c': 'drw', 'src': P9,
                    'note': 'black gimbal bracket across the pivot: a 57 mm bar at 35 deg in the top drawing (from about (350, 80) to (397, 113)); arched U in the end elevation'},
    'turret': {'dia_mm': 61.1, 'h_mm': 16.5, 'c': 'drw', 'src': P10, 'note': 'black column; turret top 106.2 mm above the desk (rear elevation)'},
    'base_well': {'dia_mm': V(122.6, 'drw', P9), 'depth_mm': V(1.5, 'est'), 'rings_dia_mm': [72.6, 81.4, 122.0]},
    'height_ring': {'dia_mm': V(80.4, 'drw', P9, 'HEIGHT ADJUST dial; 81.4 outer bezel'), 'h_mm': V(6.8, 'drw', P10, 'top 96.2-96.7 mm above the desk'),
                    'scale': '0 1 2 3 4 5 6 mm printed on the dial top, "HEIGHT ADJUST"', 'range_mm': V('6', 'pub', P18)},
    'headshell': {'root_xy': list(HS_ROOT), 'plate_len_mm': 50.0, 'plate_w_mm': 18.5, 'plate_t_mm': 2.0, 'nut_dia_mm': 11.5, 'nut_len_mm': 13.0,
                  'finger_lift_len_mm': 22.0, 'color': '#c8c9cb', 'c': 'drw', 'src': P9,
                  'note': 'silver head shell with a bent finger lift on the right; cartridge mounted in the maker renders (not part of the unit spec)'},
    'arm_rest': {'x': 377.3, 'y': 146.0, 'h_mm': ARM_H - 5.0, 'c': 'drw', 'src': P9, 'note': 'post with a cradle under the tube; clamp rises to 45.6 mm (p11)'},
    'arm_lift': {'x': 361.5, 'y': 115.0, 'dia_mm': 6.6, 'h_mm': ARM_H - 6.0, 'c': 'drw', 'src': P9, 'note': 'lifter post (circles 6.6 and 5.0 mm) with a cross bar under the tube'},
    'reusable_note': 'model/extra.js draws the arm from these parameters only (pivot, rest stylus, heights, tube path, parts); adapted from the sl-1200mk7 builder.',
}

# ---------------- top controls ----------------
C = []


def ctrl(**k):
    k.setdefault('surface', 'top'); C.append(k); return k


TOL = lambda p=0.3, s=0.3: {'pos': p, 'size': s}
ctrl(id='deck.platter', section='deck', type='turntable_platter', name='Turntable platter', manual_ref='-', x=SPINDLE[0], y=SPINDLE[1], dia=332.0, h=11.52,
     rim={'bottom_r': 166.0, 'bottom_h': 1.0, 'lip_r': 164.0, 'cone_bottom_h': 1.7, 'cone_top_r': 150.8, 'cone_top_h': 9.9, 'chamfer_top_r': 149.0, 'top_h': 11.52,
          'c': 'drw', 'src': P10, 'note': 'top drawing circles 332.0 / 328.0 / 301.6 / 298.0 mm; rear elevation: top 11.52 mm above the top face, cone top 9.9, lip 0.8-1.7'},
     strobe={'rows': [{'r_top_view': 152.66, 'count': 168, 'dot_mm': 2.47, 'reads': '+7.2 %'},
                      {'r_top_view': 155.52, 'count': 174, 'dot_mm': 2.47, 'reads': '+3.3 %'},
                      {'r_top_view': 158.89, 'count': 180, 'dot_mm': 3.63, 'reads': '0 %'},
                      {'r_top_view': 162.25, 'count': 186, 'dot_mm': 2.47, 'reads': '-3.3 %'}],
             'c': 'drw', 'src': P9, 'note': 'dots counted on the vector drawing; ratios to 180 give +7.1 / +3.4 / 0 / -3.2 % against the printed legend +7.2 / 3.3 / 0 / -3.3. The maker top render draws the rows 1.5-2.3 mm further out (CGI platter)'},
     slipmat={'dia': 298.0, 'top_h': 14.0, 'thickness': 2.5, 'color': '#1f1f21', 'ring_r': 140.2, 'ring_w': 1.6, 'ring_color': '#8a8d90',
              'c': 'photo', 'src': TOPR, 'note': 'felt slipmat with a thin light ring at r 139.4-141.0 (render); thickness estimated; the maker logo on the mat is a brand_mark and is not drawn'},
     rubber_sheet={'dia': 282.4, 'note': 'rubber sheet under the slipmat (circle 282.4 / 284 in the drawing)'},
     holes=[{'x': 181.5, 'y': 64.5, 'dia': 25.5}, {'x': 181.5, 'y': 288.5, 'dia': 25.5}],
     platter_color='#161618', dot_color='#d6d7da', chamfer_color='#efeff1',
     material=V('aluminium die-cast, dia 332 mm', 'pub', P18), conf={'pos': 'drw', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 0.3, 'size': 0.3, 'h': 0.5}}, src=P9,
     note='the two 25.5 mm holes are in the platter top (seen with the mat off in real photos)')
ctrl(id='deck.spindle', section='deck', type='spindle', name='Center spindle', manual_ref='-', x=SPINDLE[0], y=SPINDLE[1], dia=7.15, h=26.05,
     conf={'pos': 'drw', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 0.3, 'h': 0.6}}, src=P10, note='top 115.72 mm above the desk (rear elevation); 7.15 mm shaft in a 10.0 mm collar')
ctrl(id='tonearm.arm', section='tonearm', type='tonearm', name='Tone arm (S-shaped, static balance)', manual_ref='a', x=PIVOT[0], y=PIVOT[1], dia=122.6, h=53.5,
     tonearm=tonearm, conf={'pos': 'drw', 'size': 'pub', 'h': 'drw', 'tol_mm': {'pos': 0.5, 'h': 1.0}}, src=P9)
ctrl(id='tonearm.balance_weight', section='tonearm', type='counterweight', name='Balance weight', manual_ref='k', x=CW_C[0], y=CW_C[1], dia=30.0, h=round(ARM_H + 15, 1),
     part_of='tonearm.arm', conf={'pos': 'drw', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 1.5}}, src=P10, note='turns on the rear shaft to balance the arm and set the stylus pressure')
ctrl(id='tonearm.stylus_pressure', section='tonearm', type='stylus_pressure_ring', name='Stylus pressure adjustment ring', manual_ref='l',
     x=round(PIVOT[0] + (CW_BEHIND - 12.5) * REAR_DIR[0], 1), y=round(PIVOT[1] + (CW_BEHIND - 12.5) * REAR_DIR[1], 1), dia=31.0, h=round(ARM_H + 15.5, 1),
     part_of='tonearm.arm', conf={'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 2.0}}, src=P11, note='front ring of the balance weight, 0-4.0 g in 0.1 g steps')
ctrl(id='tonearm.headshell', section='tonearm', type='headshell', name='Headshell', manual_ref='6', x=round(HS_ROOT[0] + 25 * ax[0], 1), y=round(HS_ROOT[1] + 25 * ax[1], 1),
     w=18.5, d=50.0, h=round(ARM_H + 3, 1), rotation_deg=HS_AXIS_DEG, part_of='tonearm.arm', conf={'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 1.0}}, src=P9)
ctrl(id='tonearm.locking_nut', section='tonearm', type='locking_nut', name='Locking nut (head shell)', manual_ref='6', x=round(HS_ROOT[0] - 6.5 * ax[0], 1), y=round(HS_ROOT[1] - 6.5 * ax[1], 1),
     dia=11.5, h=round(ARM_H + 5.8, 1), part_of='tonearm.arm', conf={'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 1.0}}, src=P9)
ctrl(id='tonearm.height_ring', section='tonearm', type='arm_height_ring', name='HEIGHT ADJUST dial', manual_ref='j', x=PIVOT[0], y=PIVOT[1], dia=80.4, h=6.8,
     scale='0-6 mm', conf={'pos': 'drw', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 0.3, 'size': 0.4, 'h': 0.5}}, src=P9)
ctrl(id='tonearm.height_lock', section='tonearm', type='tonearm_lock', name='HEIGHT ADJUST lock', manual_ref='i', x=399.0, y=80.0, dia=10.0, h=14.5, base_z=6.8,
     conf={'pos': 'drw', 'size': 'drw', 'h': 'est', 'tol_mm': {'pos': 0.3, 'size': 0.3, 'h': 3}}, src=P9, note='knob with a keyhole lever reaching to y 66')
ctrl(id='tonearm.anti_skating', section='tonearm', type='tonearm_dial', name='ANTI SKATING dial', manual_ref='h', x=418.79, y=96.5, dia=22.73, h=18.3, base_z=12.1,
     legend='ANTI-SKATING, 0 1 2 3 4 scale, triangle index on the left', conf={'pos': 'drw', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 0.3, 'size': 0.3, 'h': 0.8}}, src=P10,
     note='dial top 108.0 mm above the desk, plinth 97.5-101.8 (rear elevation)')
ctrl(id='tonearm.lifter_lever', section='tonearm', type='cue_lever', name='Lifter lever', manual_ref='f', x=399.0, y=112.0, tip={'x': 411.0, 'y': 150.0}, w=12.0, d=19.0, h=26.5,
     conf={'pos': 'drw', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 1.5, 'h': 1.5}}, src=P9, note='lever from the turret toward the front right with a flat handle (x 405-417, y 133-152); handle top 116.2 mm above the desk (rear elevation)')
ctrl(id='tonearm.arm_lifter', section='tonearm', type='arm_lift', name='Arm lifter', manual_ref='g', x=361.5, y=115.0, dia=6.6, h=round(ARM_H - 6, 1),
     conf={'pos': 'drw', 'size': 'drw', 'h': 'est', 'tol_mm': {'pos': 1.5}}, src=P9)
ctrl(id='tonearm.arm_rest', section='tonearm', type='arm_rest', name='Arm rest', manual_ref='e', x=377.3, y=146.0, dia=9.0, h=round(ARM_H - 5, 1),
     conf={'pos': 'drw', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 1.0}}, src=P9)
ctrl(id='tonearm.arm_clamper', section='tonearm', type='arm_clamp', name='Arm clamper', manual_ref='d', x=380.0, y=144.5, w=16.0, d=4.0, h=45.6, part_of='tonearm.arm_rest',
     conf={'pos': 'drw', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 1.5}}, src=P11, note='hook over the tube, top 135.3 mm above the desk (end elevation)')
ctrl(id='deck.headshell_stand', section='deck', type='headshell_stand', name='Headshell stand', manual_ref='m', x=312.5, y=29.5, dia=9.0, h=0.6, hole_dia=4.0,
     slot={'w': 1.47, 'y0': 23.4, 'y1': 35.6}, conf={'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.3}}, src=P9, note='socket with a keyhole slot for a spare head shell')
ctrl(id='deck.ep_adaptor', section='deck', type='ep_adaptor', name='Adapter for EP record', manual_ref='n', x=35.3, y=35.3, dia=38.0, seat_dia=45.85, hole_dia=7.9, h=1.0,
     conf={'pos': 'drw', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 0.3, 'size': 0.3, 'h': 0.5}}, src=P9, note='polished aluminium disc in a 45.85 mm seat; top about 1 mm above the plate (rear elevation)')
ctrl(id='deck.power', section='deck', type='power_switch_knob', name='POWER switch', manual_ref='1', x=26.35, y=279.34, dia=27.95, top_dia=25.53, face_dia=22.92, h=19.3,
     legend='OFF -> ON arc and POWER on the knob top', conf={'pos': 'drw', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 0.3, 'size': 0.3, 'h': 0.8}}, src=P9,
     note='rotary knob: silver body, black serrated crown, black printed top (render); top 109.0 mm above the desk (rear elevation)')
ctrl(id='deck.strobe_light', section='deck', type='strobe_light', name='Strobe illuminator', manual_ref='1', x=39.0, y=275.0, w=4.0, d=16.0, h=4.0,
     arc={'centre': [26.35, 279.34], 'r': 14.4, 'from_deg': -42, 'to_deg': 12}, light='#4bc2e0',
     conf={'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 1.0}}, src=TOPR, note='blue lens in the power-knob base facing the strobe dots; lights when the power is on (manual p9)')
ctrl(id='deck.start_stop', section='deck', type='button', name='START/STOP button', manual_ref='2', x=30.5, y=325.5, dia=30.0, h=4.0, style='unlit metal_top', hole_dia=31.36,
     bezel_dia=35.7, ring={'inner_dia': 30.0, 'outer_dia': 31.36, 'light': '#3fb4e8'}, cap_text='START/ STOP', light='#3fb4e8',
     conf={'pos': 'drw', 'size': 'drw', 'h': 'est', 'tol_mm': {'pos': 0.3, 'size': 0.3, 'h': 1.5}}, src=P9, note='brushed metal cap in a lit blue ring (render); legend drawn by extra.js')
ctrl(id='deck.speed_33', section='deck', type='button', name='Speed change button 33', manual_ref='3', x=64.5, y=339.5, w=19.46, d=4.47, h=3.5, corner_r=0.8, style='unlit',
     hole={'w': 22.0, 'd': 7.0}, cap_text='33', legend_x=58.3, lit=True, light='#5ab8ff',
     conf={'pos': 'drw', 'size': 'drw', 'h': 'est', 'tol_mm': {'pos': 0.3, 'size': 0.3}}, src=P9, note='dark key, legend lights blue when selected (33 lit in the renders)')
ctrl(id='deck.speed_45', section='deck', type='button', name='Speed change button 45', manual_ref='3', x=89.2, y=339.5, w=19.46, d=4.47, h=3.5, corner_r=0.8, style='unlit',
     hole={'w': 22.0, 'd': 7.0}, cap_text='45', legend_x=83.3, lit=False, light='#5ab8ff',
     conf={'pos': 'drw', 'size': 'drw', 'h': 'est', 'tol_mm': {'pos': 0.3, 'size': 0.3}}, src=P9)
ctrl(id='deck.stylus_light', section='deck', type='target_light', name='Stylus illuminator', manual_ref='4', x=265.0, y=335.5, dia=11.6, body_dia=10.5, h=1.0, h_up=26.6,
     light='#f4f6ff', raised=True, conf={'pos': 'drw', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 0.3, 'size': 0.3, 'h': 0.5}}, src=P11,
     note='rises and lights white when its switch is pressed (manual p9); raised 26.6 mm in the end and rear elevations and lit in both maker renders: model shows it raised (?light=down lowers it)')
ctrl(id='deck.stylus_light_switch', section='deck', type='button', name='Stylus illuminator switch', manual_ref='5', x=278.0, y=335.5, dia=10.15, h=1.5, style='unlit', hole_dia=12.21,
     conf={'pos': 'drw', 'size': 'drw', 'h': 'est', 'tol_mm': {'pos': 0.3, 'size': 0.3}}, src=P9, note='shares a pill-shaped recess with the illuminator (258.1-284.9 x 328.6-342.4)')
ctrl(id='pitch.reset', section='pitch', type='button', name='RESET button', manual_ref='7', x=388.5, y=269.5, dia=12.5, h=2.5, style='unlit', hole_dia=13.5, bezel_dia=17.5,
     sublabel='RESET', conf={'pos': 'drw', 'size': 'drw', 'h': 'est', 'tol_mm': {'pos': 0.3, 'size': 0.3}}, src=P9, note='black round cap in a ring')
ctrl(id='pitch.reset_led', section='pitch', type='led', name='RESET indicator', manual_ref='8', x=404.0, y=269.5, w=7.6, d=2.4, h=0.3, light='#e8f07a', lit=True,
     conf={'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.3}}, src=P9, note='lit yellow-green in the renders; on while tempo reset is active')
ctrl(id='pitch.fader', section='pitch', type='pitch_fader', name='TEMPO slider', manual_ref='9', x=426.5, y=269.5, base_z=0.0,
     slot={'x': 426.5, 'y0': 214.5, 'y1': 324.5, 'w': 3.0}, travel_mm=V(100.0, 'drw', P9, 'printed -8..+8 scale spans 100.0 mm (12.5 mm per 2 %); slot 110 mm'),
     cap={'w': 18.0, 'd': 20.0, 'h': 10.0, 'color': '#a9aaad', 'finish': 'brushed aluminium', 'line': True, 'line_color': '#18181a', 'shape': 'stepped_metal'},
     escutcheon={'rect': [413.6, 204.5, 439.5, 334.5], 'inner': [416.7, 207.7, 436.3, 331.3], 'r': 2.9, 'h': 1.2, 'color': '#2c2c2f'},
     range=V('+-8 %, +-16 %, +-50 %', 'pub', P18), conf={'pos': 'drw', 'size': 'drw', 'h': 'est', 'tol_mm': {'pos': 0.3, 'size': 0.3, 'h': 2.5}}, src=P9,
     note='cap drawn at the centre (0) position as in the drawing and renders; minus at the rear end of the scale')
ctrl(id='pitch.range', section='pitch', type='button', name='TEMPO RANGE button', manual_ref='b', x=426.5, y=188.5, w=15.9, d=7.7, h=1.8, corner_r=0.8, style='unlit',
     hole={'w': 17.6, 'd': 9.4}, cap_text=['TEMPO', 'RANGE'], conf={'pos': 'drw', 'size': 'drw', 'h': 'est', 'tol_mm': {'pos': 0.3, 'size': 0.3}}, src=P9)
for i, (t, y, lit) in enumerate([('±50', 158.55, False), ('±16', 166.5, True), ('±8', 174.4, False)]):
    ctrl(id='pitch.range_%s' % t[1:], section='pitch', type='led', name='TEMPO RANGE indicator %s %%' % t, manual_ref='c', x=426.5, y=y, w=19.1, d=3.93, h=0.4,
         window_text=t, light='#bfe6f5', lit=lit, conf={'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.3, 'size': 0.3}}, src=P9,
         note='lit window with the range printed in it; the selected range lights blue (+-16 lit in the renders)')

# ---------------- top prints ----------------
PR = []
PR.append({'id': 'platter.gap', 'kind': 'recess_ring', 'centre': list(SPINDLE), 'r0': 165.6, 'r1': 168.25, 'color': '#030304', 'note': 'gap between the platter and the 336.5 mm plate cut-out (drw)'})
PR.append({'id': 'tonearm.well', 'kind': 'recess_ring', 'centre': list(PIVOT), 'r0': 0.0, 'r1': 61.3, 'color': '#0a0a0b', 'note': 'arm-base well, 122.6 mm (drw); rings drawn by extra.js'})
PR.append({'id': 'deck.start_stop_bezel', 'kind': 'recess_ring', 'centre': [30.5, 325.5], 'r0': 15.7, 'r1': 17.85, 'color': '#2a2a2d', 'note': 'outer bezel ring 35.7 mm (drw)'})
PR.append({'id': 'deck.speed_33_frame', 'kind': 'printed_frame', 'rect': [53.5, 336.0, 75.5, 343.0], 'r': 1.4, 'line_mm': 0.5, 'color': '#3a3a3d'})
PR.append({'id': 'deck.speed_45_frame', 'kind': 'printed_frame', 'rect': [78.2, 336.0, 100.2, 343.0], 'r': 1.4, 'line_mm': 0.5, 'color': '#3a3a3d'})
PR.append({'id': 'deck.stylus_light_recess', 'kind': 'recess', 'rect': [258.1, 328.6, 284.9, 342.4], 'r': 6.9, 'color': '#1a1a1c', 'note': 'pill-shaped recess (drw)'})
PR.append({'id': 'pitch.range_frame', 'kind': 'printed_frame', 'rect': [417.7, 183.8, 435.3, 193.2], 'r': 1.4, 'line_mm': 0.45, 'color': '#3a3a3d'})
PR.append({'id': 'pitch.reset_bezel', 'kind': 'recess_ring', 'centre': [388.5, 269.5], 'r0': 6.7, 'r1': 8.75, 'color': '#232326', 'note': 'ring 17.5 / 16.5 mm (drw)'})
PR.append({'id': 'pitch.reset_label', 'kind': 'printed_text', 'rect': [382.0, 281.1, 395.5, 283.8], 'text': 'RESET', 'text_size': 2.4, 'color': LG})
# strobe legend (drw: dots at x 40.34, texts right-aligned to 49)
for t, y, big in [('+7.2', 291.72, False), ('3.3', 294.76, False), ('0', 298.06, True), ('−3.3', 301.25, False)]:
    PR.append({'id': 'deck.strobe_legend_%s' % t.replace('−', 'm'), 'kind': 'printed_text', 'rect': [41.6, y - 1.3, 48.3, y + 1.3], 'text': t, 'align': 'right', 'text_size': 2.3, 'color': LG})
    d0 = 0.98 if big else 0.5
    PR.append({'id': 'deck.strobe_legend_dot_%s' % t.replace('−', 'm'), 'kind': 'printed_box', 'rect': [40.34 - d0, y - d0, 40.34 + d0, y + d0], 'r': d0, 'color': LG})
PR.append({'id': 'deck.strobe_legend_bracket_a', 'kind': 'printed_line', 'rect': [51.0, 291.6, 51.35, 295.8], 'color': LG})
PR.append({'id': 'deck.strobe_legend_bracket_at', 'kind': 'printed_line', 'rect': [49.4, 291.6, 51.35, 291.95], 'color': LG})
PR.append({'id': 'deck.strobe_legend_bracket_b', 'kind': 'printed_line', 'rect': [51.0, 300.06, 51.35, 301.32], 'color': LG})
PR.append({'id': 'deck.strobe_legend_bracket_bb', 'kind': 'printed_line', 'rect': [49.4, 300.97, 51.35, 301.32], 'color': LG})
PR.append({'id': 'deck.strobe_legend_pct', 'kind': 'printed_text', 'rect': [49.9, 296.6, 52.5, 299.3], 'text': '%', 'text_size': 2.3, 'color': LG})
# tempo scale (left of the slider): spine, ticks every 1 % (6.25 mm), majors every 2 %
PR.append({'id': 'pitch.scale_spine', 'kind': 'printed_line', 'rect': [411.9, 219.5, 412.3, 319.5], 'color': LG})
majors = [('8', 219.5), ('6', 232.0), ('4', 244.5), ('2', 257.0), (None, 269.5), ('2', 282.0), ('4', 294.5), ('6', 307.0), ('8', 319.5)]
for i, (t, y) in enumerate(majors):
    PR.append({'id': 'pitch.scale_major_%d' % i, 'kind': 'printed_line', 'rect': [409.8, y - 0.38, 412.3, y + 0.38], 'color': LG})
    if t: PR.append({'id': 'pitch.scale_lab_%d' % i, 'kind': 'printed_text', 'rect': [405.6, y - 1.35, 408.7, y + 1.35], 'text': t, 'align': 'right', 'text_size': 2.4, 'color': LG})
PR.append({'id': 'pitch.scale_minor', 'kind': 'printed_lines', 'rect': [410.7, 0, 412.3, 1], 'y_list': [round(219.5 + 6.25 * k, 2) for k in range(1, 16, 2)], 'line_mm': 0.3, 'color': LG})
PR.append({'id': 'pitch.scale_minus', 'kind': 'printed_line', 'rect': [402.47, 219.25, 404.97, 219.65], 'color': LG})
PR.append({'id': 'pitch.scale_plus_h', 'kind': 'printed_line', 'rect': [402.47, 319.2, 404.97, 319.6], 'color': LG})
PR.append({'id': 'pitch.scale_plus_v', 'kind': 'printed_line', 'rect': [403.52, 318.16, 403.92, 320.63], 'color': LG})
PR.append({'id': 'pitch.label', 'kind': 'printed_text', 'rect': [419.0, 326.6, 434.4, 329.4], 'text': 'TEMPO', 'text_size': 2.5, 'color': LG, 'note': 'printed inside the escutcheon below the slot; drawn again by extra.js on the well floor'})
PR.append({'id': 'tonearm.anti_skating_index', 'kind': 'printed_icon', 'rect': [403.2, 95.3, 405.8, 97.7], 'icon': 'arrow_right', 'color': LG, 'note': 'index triangle left of the dial (drw)'})
PR.append({'id': 'brand.plate_logo', 'kind': 'brand_mark', 'rect': [293.0, 338.1, 327.5, 343.1], 'note': 'maker logo on the top plate (never drawn)'})
PR.append({'id': 'brand.model_line', 'kind': 'brand_mark', 'rect': [335.7, 338.4, 407.0, 342.0], 'note': 'product line and model name printed on the plate (never drawn)'})
PR.append({'id': 'brand.slipmat_logo', 'kind': 'brand_mark', 'rect': [62.0, 168.0, 158.0, 186.0], 'note': 'maker logo printed on the slipmat (render; never drawn)'})
PR.append({'id': 'brand.headshell_logo', 'kind': 'brand_mark', 'rect': [318.0, 312.0, 340.0, 330.0], 'note': 'maker logo on the head shell (never drawn)'})

# ---------------- rear panel (p10 rear elevation, 1.0000 mm/pt, x_rear = x_pt - 38.53, z = 300.06 - y_pt) ----------------
def ux(xr): return round(W - xr, 2)   # rear view x (from the viewer's left) -> unit x


REAR = {
    'size_mm': [W, TOP], 'view': "seen from behind; x_rear_view runs from the viewer's left (= unit right end)",
    'recess': {'x_rear0': 110.47, 'x_rear1': 336.55, 'x0': ux(336.55), 'x1': ux(110.47), 'z0': 26.05, 'z1': 66.13, 'depth_mm': V(14.0, 'est', REARR),
               'c': 'drw', 'src': P10, 'note': 'one wide bay open at the bottom; I/O plate and AC plate at its back'},
    'io_plate': {'x_rear0': 130.6, 'x_rear1': 248.42, 'x0': ux(248.42), 'x1': ux(130.6), 'z0': 34.07, 'z1': 64.3, 'c': 'drw', 'src': P10},
    'ac_plate': {'x_rear0': 276.05, 'x_rear1': 326.95, 'x0': ux(326.95), 'x1': ux(276.05), 'z0': 34.07, 'z1': 64.3, 'c': 'drw', 'src': P10},
    'controls': [
        {'id': 'rear.phono_out_r', 'name': 'PHONO OUT R (RCA, red)', 'type': 'socket', 'style': 'rca_red', 'manual_ref': 'p13', 'x': ux(150.5), 'x_rear_view': 150.5, 'z': 51.1,
         'dia': 14.5, 'insert_dia': 8.31, 'protrude': 9.0, 'label': 'R', 'surface': 'rear', 'conf': {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.3}}, 'src': P10, 'note': 'gold-plated (render, retailer text)'},
        {'id': 'rear.phono_out_l', 'name': 'PHONO OUT L (RCA, white)', 'type': 'socket', 'style': 'rca_white', 'manual_ref': 'p13', 'x': ux(180.5), 'x_rear_view': 180.5, 'z': 51.1,
         'dia': 14.5, 'insert_dia': 8.31, 'protrude': 9.0, 'label': 'L', 'surface': 'rear', 'conf': {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.3}}, 'src': P10},
        {'id': 'rear.signal_gnd', 'name': 'SIGNAL GND terminal (screw)', 'type': 'terminal', 'style': 'ground', 'manual_ref': 'p13', 'x': ux(210.5), 'x_rear_view': 210.5, 'z': 49.6,
         'dia': 8.0, 'protrude': 5.0, 'label': 'SIGNAL GND', 'surface': 'rear', 'conf': {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.3}}, 'src': P10},
        {'id': 'rear.kensington', 'name': 'Kensington security slot', 'type': 'socket', 'style': 'kensington', 'manual_ref': 'rear 1', 'x': ux(239.0), 'x_rear_view': 239.0, 'z': 51.2,
         'w': 3.16, 'hgt': 7.2, 'surface': 'rear', 'conf': {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.3}}, 'src': P10},
        {'id': 'rear.ac_in', 'name': 'AC IN (IEC C14 inlet)', 'type': 'socket', 'style': 'iec c14', 'manual_ref': 'p13', 'x': ux(301.5), 'x_rear_view': 301.5, 'z': 49.6,
         'w': 24.0, 'hgt': 17.0, 'flange_w': 31.0, 'panel': {'w': 31.0, 'hgt': 23.05}, 'label': 'AC IN', 'surface': 'rear',
         'conf': {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.3, 'size': 0.5}}, 'src': P10, 'note': 'three pins (drw); outer 286.0-317.0 x z 38.07-61.12, r 5'},
    ],
    'prints': [
        {'id': 'rear.phono_out_box', 'kind': 'printed_frame', 'rect_xz_rear_view': [134.0, 36.07, 199.5, 64.29], 'text': 'PHONO OUT', 'note': 'frame with a light label band at the bottom'},
        {'id': 'rear.signal_gnd_box', 'kind': 'printed_frame', 'rect_xz_rear_view': [200.5, 36.07, 221.5, 61.99], 'text': 'SIGNAL GND'},
        {'id': 'rear.lbl_r', 'kind': 'printed_text', 'x_rear_view': 155.5, 'z': 44.0, 'text': 'R'},
        {'id': 'rear.lbl_l', 'kind': 'printed_text', 'x_rear_view': 185.5, 'z': 44.0, 'text': 'L'},
        {'id': 'rear.lbl_ac', 'kind': 'printed_text', 'x_rear_view': 301.5, 'z': 64.0, 'text': 'AC IN'},
        {'id': 'rear.ground_symbol', 'kind': 'printed_icon', 'x_rear_view': 217.5, 'z': 49.5, 'icon': 'ground'},
        {'id': 'rear.lock_icon', 'kind': 'printed_icon', 'x_rear_view': 239.0, 'z': 42.0, 'icon': 'lock (K)'},
    ],
}

# ---------------- body ----------------
body = {
    'published': {
        'width_mm': V(453, 'pub', P18), 'depth_mm': V(353, 'pub', P18),
        'height_mm': V(159, 'pub', P18, '"max. dimensions"; what it includes is not stated. The deck is 89.7 mm to the top face (drw) and the arm gimbal reaches 143.4 mm (drw); 159 likely includes the dust cover'),
        'weight_kg': V(14.6, 'pub', P18),
        'conflicts': [
            'Weight: 14.6 kg / 32.2 lb (manual p18, Wayback spec page) vs 28.88 lb = 13.1 kg (Full Compass brochure); packed 17.5 kg (FAQ).',
            'Height 159 mm (manual "max. dimensions"): not explained; our drawings give 89.7 mm to the top face and 143.4 mm to the top of the gimbal (no dust cover).',
            'Strobe dot rows: the vector drawing puts them at r 152.7-162.3 mm; the maker top render draws them 1.5-2.3 mm further out (r 155.0-163.8). Drawing used.',
            'Power knob x: 26.35 (drawing) vs about 22.5 at the top of the knob in the maker top render; the render is a perspective view (camera about 1 m up), which moves tall parts away from the image centre.',
            'Arm axis height: 32.1-32.2 mm above the top face (end elevation p11) vs 33.2 (rear elevation p10); 32.6 used.',
            'Bottom cover lowest point: 9.7 mm above the desk in the end elevation vs 12.4 mm in the rear elevation; the model uses the rear-elevation slope (lowest 12.4) with the end-elevation side slopes.',
        ],
    },
    'measured': {
        'top_face_width_mm': V(453.0, 'pub', P18, 'scale reference for the drawing'),
        'top_face_depth_mm': V(353.0, 'drw', P9, '252.326 pt x 1.39899 mm/pt = 353.0; the published depth agrees to 0.002 %'),
        'top_face_above_desk_mm': V(TOP, 'drw', P10, 'rear elevation 89.67, end elevation 89.75 (insulators at factory height)'),
        'top_plate_band_mm': V(15.03, 'drw', P10, 'die-cast top plate band z 74.64-89.67, with a 2 mm bright chamfer at the top edge (inset 3.3 mm at the top face, 1.2 mm at z 87.67)'),
        'top_plate': {'z0': 74.64, 'z1': 87.67, 'inset_z0': 0.3, 'inset_z1': 1.18, 'chamfer': {'z0': 87.67, 'z1': TOP, 'inset0': 1.18, 'inset1': 3.3, 'color': '#d9dadc'}, 'c': 'drw', 'src': P10},
        'lower_body': {'z0': 41.08, 'z1': 74.15, 'inset_top_mm': 1.0, 'inset_bottom_mm': 1.8, 'bottom_chamfer': {'z0': 41.08, 'z1': 43.08, 'inset0': 2.8, 'inset1': 1.8},
                       'c': 'drw', 'src': P10, 'note': 'cabinet below the top plate (seam z 74.15-74.64), slight inward draft and a 2 mm chamfer at the bottom'},
        'base': {'slab': {'z0': 31.46, 'z1': 41.08, 'inset_mm': 3.3}, 'plate': {'z0': 26.05, 'z1': 31.46, 'x0': 56.1, 'x1': 396.9, 'y0': 53.1, 'y1': 297.2, 'end_r': 14.0},
                 'bottom_cover': {'top_z': 26.05, 'end_view': {'y_top': [54.7, 298.3], 'y_bottom': [102.2, 250.8], 'z_bottom': 9.68},
                                  'rear_view': {'x_high': 237.3, 'z_high': 21.4, 'x_low': 124.6, 'z_low': 12.4},
                                  'c': 'drw', 'src': P11, 'note': 'motor cover under the platter: a trapezoid seen from the end, a slope seen from behind (also in the maker rear render)'},
                 'c': 'drw', 'src': P10},
        'tallest_part_above_top_mm': V(53.8, 'drw', P11, 'tone arm gimbal'),
        'scale_checks': [
            'Top drawing (p9, vector): body 323.805 x 252.326 pt; 453 mm wide gives 1.398990 mm/pt and 353 mm deep gives 1.398984 mm/pt (0.0004 % apart).',
            'Platter lip circle 332.00 mm (published 332).',
            'Pivot to spindle 215.01 mm (published effective length 230 minus overhang 15 = 215).',
            'Stylus at rest 230.0 mm from the pivot (published effective length 230).',
            'Strobe dot counts 168/174/180/186: ratios +7.1/+3.4/0/-3.2 % vs printed +7.2/3.3/0/-3.3.',
            'Rear elevation (p10): body 453.02 pt wide = 1.0000 mm/pt; top face 89.67 mm; RCA 14.5 mm.',
            'End elevation (p11): body 214.83 pt deep = 353 mm gives 1.64315 mm/pt; top face 89.75 mm (rear 89.67); feet at 35.1 mm from front and rear (rear elevation: 35.5 from each end).',
            'Maker top render: alpha extents 3875 x 3021 px; width 453 gives 8.5563 px/mm and depth 353.19 mm (+0.05 %). Launch render 3873 x 3016 px: depth 352.76 mm (-0.07 %).',
            'Maker rear render: body 3095 px = 6.832 px/mm; top plate edge 89.4 mm above the desk (drawing 89.67).',
        ],
    },
    'silhouette_top': {'shape': 'rectangle with very small corner radius', 'corner_radius_mm': V(1.0, 'drw', P9, 'about 0.5-1 mm'),
                       'outline_mm': [[0, 0], [W, 0], [W, D], [0, D]], 'extras': 'no bumpers; platter, arm, power knob and stylus illuminator stand above the plate'},
    'modules': [],
    'feet': {'count': 4, 'shape': 'height-adjustable insulators: rubber pad, knurled ring, smooth cap band, domed top under the body',
             'diameter_mm': V(65.0, 'drw', P11, 'knurled ring 64.3 (rear elevation) to 65.7 (end elevation)'), 'height_mm': V(26.05, 'drw', P10, 'body underside (bottom plate) above the desk; the insulator dome reaches 30.1'),
             'pad': {'z0': 0.0, 'z1': 1.51, 'dia': 59.2}, 'ring': {'z0': 1.51, 'z1': 17.95, 'dia': 65.0}, 'cap': {'z0': 17.95, 'z1': 25.45, 'dia': 65.0}, 'dome': {'z0': 25.45, 'z1': 30.06, 'dia': 40.0},
             'centres_mm': [{'x': 35.5, 'y': 35.1}, {'x': 417.5, 'y': 35.1}, {'x': 35.5, 'y': 317.9}, {'x': 417.5, 'y': 317.9}],
             'conf': {'pos': 'drw', 'tol_mm': {'pos': 0.5}}, 'src': P11, 'note': 'x from the rear elevation (35.5 from each end), y from the end elevation (35.1 from front and rear)'},
    'underside': {'finish': 'not seen in any image; outline from the rear and end elevations only', 'c': 'drw', 'src': P11},
    'side_insets': [],
    'top_plate_finish': 'black hairline-brushed aluminium die-cast with a bright diamond-cut edge (renders)',
    'dust_cover': {'type': V('supplied (stylus cover/dust cover handling in the manual); shape not measured', 'est'), 'model': 'not modelled'},
    'engine': {'body_color': '#141416', 'top_color': '#151517', 'face_color': '#141416', 'legend_color': LG, 'legend_dim_color': DIM, 'skip_face_prints': True,
               'top_roughness': 0.5, 'body_roughness': 0.6, 'note': 'model/extra.js replaces the body box with the measured shell, brushes the top and draws the turntable parts'},
}

materials = [
    {'part': 'top plate', 'material': V('aluminium die-cast', 'est', TOPR, 'brushed metal look in the renders; the material of the plate is not stated'), 'finish': 'black hairline brushed, bright chamfered edge', 'color': '#151517'},
    {'part': 'lower cabinet and base', 'material': V('not stated', 'est'), 'finish': 'matte black', 'color': '#111113'},
    {'part': 'platter', 'material': V('aluminium die-cast', 'pub', P18), 'finish': 'black rim with four rows of bright strobe dots and a bright chamfer', 'color': '#161618'},
    {'part': 'slipmat', 'material': V('felt', 'est', TOPR), 'finish': 'dark grey with a light ring and logo', 'color': '#1c1c1e'},
    {'part': 'tone arm tube, head shell, counterweight', 'material': V('aluminium', 'est'), 'finish': 'silver', 'color': '#c8c9cb'},
    {'part': 'arm base, gimbal, turret', 'material': V('not stated', 'est'), 'finish': 'black', 'color': '#1e1e20'},
    {'part': 'TEMPO slider cap, START/STOP cap, EP adaptor', 'material': V('aluminium', 'est'), 'finish': 'brushed / polished silver', 'color': '#a9aaad'},
    {'part': 'insulators', 'material': V('not stated', 'est'), 'finish': 'black, square-knurled ring', 'color': '#18181a'},
    {'part': 'LEDs', 'material': V('LED', 'pub', P9), 'finish': 'blue strobe, START/STOP ring, speed and range legends; white stylus illuminator; yellow-green RESET', 'color': '#4bc2e0'},
]

specs = {
    'type': V('servo direct-drive turntable', 'pub', P18),
    'motor': V('3-phase brushless DC motor', 'pub', P18),
    'braking': V('electronic brake', 'pub', P18),
    'platter': V('aluminium die-cast, dia 332 mm', 'pub', P18),
    'speeds_rpm': V('33 1/3, 45', 'pub', P18),
    'pitch_range': V('+-8 %, +-16 %, +-50 %', 'pub', P18),
    'wow_flutter': V('0.1 % or less WRMS (JIS WTD)', 'pub', P18),
    'sn_ratio': V('70 dB (DIN-B)', 'pub', P18),
    'starting_torque': V('4.5 kg-cm or more', 'pub', P18),
    'start_time': V('0.3 s (at 33 1/3 rpm)', 'pub', P18),
    'tonearm': V('universal S-shape, gimbal bearing, static balance; effective length 230 mm, overhang 15 mm, tracking error within 3 deg, height adjustment 6 mm, stylus pressure 0-4.0 g (0.1 g per division)', 'pub', P18),
    'cartridge_weight': V('2.5-12 g (shell weight 2.5-5.5 g; balance weight only 5-9 g; sub weight 8.5-12 g)', 'pub', P18),
    'outputs': V('PHONO OUT RCA L/R, SIGNAL GND', 'pub', P10),
    'power_supply': V('AC 110-120 V or 220-240 V, 50/60 Hz', 'pub', P18),
    'power_consumption': V('9 W', 'pub', P18),
    'dimensions': V('453 x 159 x 353 mm (W x H x D, max.)', 'pub', P18),
    'mass': [V(14.6, 'pub', P18, 'kg (32.2 lb)'), V(13.1, 'pub', BROCH, '28.88 lb in the Full Compass brochure')],
    'packed': V('outer carton 563 x 275 x 466 mm, 17.5 kg', 'pub', FAQ_DIM),
    'operating': V('+5 to +35 deg C, 5-85 % RH', 'pub', P18),
}

io = [
    {'panel': 'rear', 'id': 'rear.phono_out_r', 'type': 'rca_red', 'role': 'PHONO OUT R', 'count': 1},
    {'panel': 'rear', 'id': 'rear.phono_out_l', 'type': 'rca_white', 'role': 'PHONO OUT L', 'count': 1},
    {'panel': 'rear', 'id': 'rear.signal_gnd', 'type': 'ground_screw', 'role': 'SIGNAL GND terminal', 'count': 1},
    {'panel': 'rear', 'id': 'rear.kensington', 'type': 'kensington', 'role': 'security slot', 'count': 1},
    {'panel': 'rear', 'id': 'rear.ac_in', 'type': 'iec_c14', 'role': 'AC power inlet', 'count': 1},
]

internals = {
    'known': [
        'Teardown frame (DJ TechTools forum, video still): top plate removed - drive PCB, motor board, power transformer marked 411-PLX-912, platter underside ring.',
        'Service manual RRV4511 exists (third-party copies and an official CD) - links only, not downloaded.',
        'Spare platter part number 702-PNTT-075 (dealer listing link only).',
    ],
    'src': [TEAR_IMG, TEAR_TXT],
}

models_3d = {'exact': None, 'nearest': [], 'searched': ['Sketchfab hit recorded as a link only (raw/NOT-FOUND.md); nothing downloaded or imported (rule)'],
             'note': 'never import, convert or trace a downloaded 3D model; this model is built from the measurements here'}

identity = {
    'brand': 'Pioneer DJ', 'model': 'PLX-1000', 'maker': 'Pioneer DJ (now AlphaTheta)', 'category': 'turntable', 'decks': 1, 'mixer_channels': 0,
    'year_released': V(2014, 'pub', 'raw/pages/pioneerdj_news_2014_plx-1000.txt'),
    'naming': 'Show as "in the style of a direct-drive DJ turntable"; never as the maker\'s or as affiliated.',
    'variants': [
        {'model': 'PLX-1000 gold Limited Edition (PLX-1000-N)', 'note': 'gold-finished top plate and arm parts with a numbered plaque; same chassis, controls and specifications (maker gold spec page link; Reverb listing text and photos)', 'src': GOLD},
        {'model': 'regional power versions', 'note': 'AC 110-120 V or 220-240 V (manual p18)'},
    ],
    'look_modelled': 'black unit, powered on as in the maker renders: blue strobe light and START/STOP ring, 33 and +-16 % lit, RESET indicator yellow-green, stylus illuminator raised and lit, felt slipmat on',
}

coordinate_system = {
    'units': 'mm',
    'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ',
    'rear_panel': "x as on top (x_rear_view = 453 - x from the viewer's left when seen from behind), z up from the desk",
    'heights': 'h is height above the top face; the top face is 89.67 mm above the desk (insulators at factory height)',
    'note': 'front, left and right faces are plain; all I/O is in the rear bay',
}

confidence_tags = {'pub': 'stated by the maker', '3p': 'stated by a third party (saved page text in raw/pages)',
                   'drw': "measured on the maker's vector drawings in the manual (top p9, rear p10, left end p11), scaled by the published 453 x 353 mm",
                   'photo': 'measured on a maker render scaled by a published size', 'est': 'estimate', 'mem': 'model memory, not checked'}

src = json.load(open(os.path.join(HERE, 'raw/sources.json')))
ref_files, ref_links = [], []
for s in src:
    f = s.get('file')
    if f and os.path.exists(os.path.join(HERE, 'raw', f)):
        ref_files.append({k: s.get(k) for k in ['file', 'url', 'page_url', 'kind', 'view', 'source_type', 'owner', 'pixels', 'notes']})
    else:
        ref_links.append({k: s.get(k) for k in ['url', 'page_url', 'kind', 'owner', 'notes'] if k in s})
ref_links.append({'url': None, 'page_url': None, 'kind': 'check', 'owner': 'own measurement',
                  'notes': 'vector scan of every manual page (work/vector-scan.txt): p9 top view (measuring source), p10 rear elevation, p11 left-end elevation and arm close-ups, p7 overhang scale - all vector'})

gaps = [
    'No underside view: the bottom (base plate, motor cover, insulator mounts) is built from the rear and end elevations only.',
    'No right-end view; the right end is taken as the mirror of the left (end elevation p11).',
    'Rear bay depth (14 mm) is an estimate.',
    'Heights of the keys, TEMPO cap (10 mm), RESET, HEIGHT ADJUST lock and lifter details are estimates where no elevation shows them.',
    'Slipmat thickness (2.5 mm) and the dust cover shape are not measured; the dust cover is not modelled.',
    'Gold Limited Edition colours are not measured (photos only).',
]

top_panel = {'size_mm': [W, D], 'controls': C, 'panels_and_prints': PR,
             'print_source': 'measured on the vector top drawing (manual p9) at 1.39899 mm/pt; colours sampled on the maker top render; no maker image is used in the model'}

d = {
    'schema_version': '1.1', 'id': 'plx-1000', 'generated': datetime.date.today().isoformat(),
    'identity': identity, 'coordinate_system': coordinate_system, 'confidence_tags': confidence_tags,
    'body': body, 'materials': materials, 'specs': specs, 'io': io,
    'top_panel': top_panel,
    'left_panel': {'size_mm': [D, TOP], 'controls': [], 'prints': [], 'note': 'plain; insulators at y 35.1 and 317.9 (end elevation p11)'},
    'right_panel': {'size_mm': [D, TOP], 'controls': [], 'prints': [], 'note': 'plain (mirror of the left end assumed)'},
    'front_panel': {'size_mm': [W, TOP], 'controls': [], 'prints': [], 'note': 'plain (no controls or print on the front face)'},
    'rear_panel': REAR,
    'internals': internals, 'models_3d': models_3d,
    'reference_files': ref_files, 'reference_links': ref_links, 'gaps': gaps,
}
json.dump(d, open(os.path.join(HERE, 'dossier.json'), 'w'), indent=1, ensure_ascii=False)
print('controls', len(C), 'prints', len(PR), 'rear', len(REAR['controls']), 'eff', round(eff, 2), 'pv_sp', round(pv_sp, 2), 'line', round(line_deg, 2),
      'offset', round(HS_AXIS_DEG - line_deg, 2), 'tube_end', TUBE_END, 'rear_dir', [round(v, 4) for v in REAR_DIR], 'cw_behind', round(CW_BEHIND, 1))
print('files', len(ref_files), 'links', len(ref_links))
