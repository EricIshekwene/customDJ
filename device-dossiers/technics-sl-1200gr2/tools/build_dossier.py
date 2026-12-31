"""Build dossier.json for technics-sl-1200gr2 (variant of sl-1200mk7) from the measurements in this script.
Started from the sl-1200mk7 build script (copy in work/parent-build_dossier.py); every value below was measured again on this
unit's own images unless its src says "parent sl-1200mk7, not confirmed".
usage: python3 -I tools/build_dossier.py  (run from the device folder)"""
import json, math, os, datetime

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOPR = 'raw/photos-retailer/longmcquade_371162_2_xl.webp'      # silver maker top render, 1800x1440, 3.7106 px/mm (measuring source)
G8 = 'raw/photos-official/jp-technics_gr2_gallery_g8_l.jpg'    # black maker top render, 2.144 px/mm (second top image)
G3 = 'raw/photos-official/jp-technics_gr2_gallery_g3_l.jpg'    # silver maker front elevation render
MAN = 'raw/manuals/SL1200GR2_SL1210GR2_TQBM0909_ENG_FRE.pdf'
P10, P11, P17, P20, P22, P27 = (MAN + '#page=%d' % p for p in (10, 11, 17, 20, 22, 27))
JPSPEC = 'raw/pages/jp-technics_1200gr2_spec.txt'
NASPEC = 'raw/pages/panasonic-na_features-specs_sl-1200gr2.txt'
REAR_PHOTO = 'raw/photos-other/hifinews_GR2_rear.jpg'
PARENT = 'parent sl-1200mk7, not confirmed'

W, D = 453.0, 351.5
TOP = 91.6          # top face above desk (drw: p11 rear elevation scaled to the published width)
MMPT = 453 / (446.08 - 63.25)  # 1.18329 mm per pt on the p11 rear elevation


def V(v, c, src=None, note=None):
    o = {'v': v, 'c': c, 'src': src}
    if note: o['note'] = note
    return o


def rear_x(xpt): return round(W - (xpt - 63.25) * MMPT, 1)   # rear view is mirrored
def rear_z(ypt): return round((450.2 - ypt) * MMPT, 1)


# ---------------- tone arm (parametric, drawn by model/extra.js) ----------------
PIVOT = (377.1, 89.3)
SPINDLE = (179.16, 174.15)
HS_AXIS_DEG = -29.9                     # head shell axis, degrees from +y (toward the user), negative = toward -x (render)
ax = (math.sin(math.radians(HS_AXIS_DEG)), math.cos(math.radians(HS_AXIS_DEG)))
HS_ROOT = (362.1, 272.4)                # head shell root at the locking nut (render, perspective-corrected)
bx, by = HS_ROOT[0] - PIVOT[0], HS_ROOT[1] - PIVOT[1]   # stylus on the head shell axis at the published 230 mm
b = bx * ax[0] + by * ax[1]; c = bx * bx + by * by - 230.0 ** 2
t_st = -b + math.sqrt(b * b - c)
STYLUS = (round(HS_ROOT[0] + t_st * ax[0], 1), round(HS_ROOT[1] + t_st * ax[1], 1))
eff = math.hypot(STYLUS[0] - PIVOT[0], STYLUS[1] - PIVOT[1])
pv_sp = math.hypot(SPINDLE[0] - PIVOT[0], SPINDLE[1] - PIVOT[1])
line_deg = math.degrees(math.atan2(STYLUS[0] - PIVOT[0], STYLUS[1] - PIVOT[1]))
offset_meas = line_deg - HS_AXIS_DEG
TUBE_END = (round(HS_ROOT[0] - 10 * ax[0], 1), round(HS_ROOT[1] - 10 * ax[1], 1))
TUBE_PATH = [list(PIVOT), [376.3, 122.0], [377.0, 150.7], [379.9, 175.0], [382.6, 199.3], [382.9, 218.8], [379.2, 238.2], [372.1, 252.8], list(TUBE_END)]
rdl = math.hypot(0.049, 0.999); REAR_DIR = (round(0.049 / rdl, 4), round(-0.999 / rdl, 4))
H_AXIS = 33.3

tonearm = {
    'kind': V('static-balance universal S-shaped tone arm with detachable head shell (4-pin, 1.2 mm), gimbal suspension', 'pub', P27,
              'manual: "Static balance"; gimbal bearing visible in the maker renders and the tone-arm feature images'),
    'pivot': {'x': PIVOT[0], 'y': PIVOT[1], 'c': 'photo', 'src': TOPR,
              'note': 'centre of the arm-base well circle (dia 120.6) and its concentric rings in both maker top renders (silver and black agree within 0.2 mm); the horizontal bearing screw on the gimbal bar, corrected for perspective, lands on the same point. The rear elevation puts the counterweight axis at x 379.6-379.8 (drw).'},
    'effective_length_mm': V(230, 'pub', P27), 'overhang_mm': V(15, 'pub', P27), 'offset_angle_deg': V(22, 'pub', P27),
    'pivot_to_spindle_mm': {'measured': round(pv_sp, 1), 'published_derived': 215.0, 'c': 'photo', 'src': TOPR,
                            'note': 'effective length 230 minus overhang 15 = 215 mm; the measured pivot gives %.1f mm (+%.1f%%)' % (pv_sp, (pv_sp / 215 - 1) * 100)},
    'rest_stylus': {'x': STYLUS[0], 'y': STYLUS[1], 'c': 'photo', 'src': TOPR,
                    'note': 'stylus point on the measured head shell axis at the published 230 mm from the pivot'},
    'pivot_to_stylus_line_deg': round(line_deg, 2),
    'headshell_axis_deg': {'v': HS_AXIS_DEG, 'c': 'photo', 'src': TOPR,
                           'note': 'measured on the perspective-corrected top render; with the pivot-stylus line at %.2f deg this gives an offset of %.1f deg against the published 22 deg (kept for likeness; see conflicts)' % (line_deg, offset_meas)},
    'arm_axis_h_mm': V(H_AXIS, 'drw', P11, 'counterweight end disc centre 124.9 mm above the desk in the rear elevation, minus the 91.6 mm top face'),
    'top_h_mm': V(54.4, 'drw', P11, 'highest point of the arm (gimbal housing) above the top face'),
    'tube_dia_mm': V(8.5, 'photo', TOPR, 'tube width in the top render, 8.2-8.9 after perspective correction'),
    'tube_path_rest_xy': {'points': TUBE_PATH, 'c': 'photo', 'src': TOPR,
                          'note': 'centre line of the S tube at rest, deck mm, corrected for perspective (camera solved 1000.6 mm above the top face; points at the arm height move 3-7 mm toward the image centre)'},
    'rear_stub': {'dir_xy': list(REAR_DIR), 'length_mm': 62.0, 'dia_mm': 10.0, 'c': 'photo', 'src': TOPR,
                  'note': 'direction from the corrected counterweight axis (x 379.0-379.6); length to the end cap (y 33)'},
    'counterweight': {'centre_behind_pivot_mm': V(40.3, 'photo', TOPR, 'counterweight y 33-65 at rest (corrected)'),
                      'dia_mm': V(30.8, 'drw', P11, 'end disc in the rear elevation; 29-31 in the corrected top render'),
                      'length_mm': V(32.0, 'photo', TOPR), 'end_cap': {'dia_mm': 13.7, 'len_mm': 7.0, 'c': 'photo', 'src': TOPR},
                      'pressure_ring': {'dia_mm': 31.0, 'len_mm': 5.0, 'scale': '0-4 g direct reading (manual p10/p27)', 'c': 'photo', 'src': TOPR},
                      'finish': 'silver aluminium (S) / black (K), knurled stylus-pressure ring with black numerals on the silver unit',
                      'aux_weight': 'auxiliary weight screws onto the rear of the balance weight (manual p10 "Auxiliary weight mounting location"); supplied, not fitted in the renders'},
    'gimbal_yoke': {'len_mm': 65.8, 'w_mm': 11.0, 'bottom_h_mm': 23.0, 'window': {'inset_x_mm': 7.0, 'z0': 27.5, 'z1': 47.0}, 'yaw_deg': 31.4, 'top_h_mm': 54.4, 'centre_offset_xy': [-9.1, -3.7], 'screws_local_x': [9.1], 'c': 'photo', 'src': TOPR,
                    'note': 'silver bearing bar across the tube at 31.4 deg (rear-left to front-right) in the top render, 65.8 mm long, its centre 9.1 mm left and 3.7 mm behind the pivot; seen from the side it is a closed rectangular frame the tube passes through (3/4 renders g1/g2); the horizontal bearing screw sits over the pivot; top height from the rear elevation (drw)'},
    'turret': {'dia_mm': 44.0, 'h_mm': 22.0, 'c': 'est', 'src': 'raw/photos-official/jp-technics_gr2_feature_TA_p12.jpg', 'note': 'silver column under the bearing; platform carries the lock, cue lever and anti-skating dial'},
    'base_well': {'dia_mm': V(120.6, 'photo', TOPR, 'same in both top renders'), 'depth_mm': V(3.0, 'est', PARENT),
                  'rings_dia_mm': [71.0, 82.0, 112.0], 'bowl': {'r0': 42.0, 'r1': 56.0, 'note': 'bright polished bowl between the height ring and the well edge'}},
    'height_ring': {'dia_mm': V(82.0, 'photo', TOPR, '81.1 mm (outer rings) in the rear elevation'), 'h_mm': V(6.2, 'drw', P11), 'scale': '0-6 mm arc printed on the ring (front side)', 'range_mm': V('0 - 6', 'pub', P27),
                    'knurl_dia_mm': V(77.1, 'drw', P11)},
    'headshell': {'root_xy': list(HS_ROOT), 'plate_len_mm': 52.7, 'plate_w_mm': 21.5, 'plate_root_w_mm': 14.0, 'plate_t_mm': 2.5, 'nut_dia_mm': 11.0, 'nut_len_mm': 12.0,
                  'finger_lift_len_mm': 22.0, 'weight_g': V(7.6, 'pub', P27), 'c': 'photo', 'src': TOPR,
                  'note': 'black head shell with two cartridge slots; supplied without a cartridge (no cartridge drawn)'},
    'arm_rest': {'x': 374.0, 'y': 136.9, 'h_mm': 29.0, 'c': 'photo', 'src': TOPR, 'note': 'black rest with the arm clamp across the tube'},
    'arm_lift': {'x': 362.0, 'y': 107.9, 'dia_mm': 9.0, 'h_mm': 24.0, 'c': 'photo', 'src': TOPR, 'note': 'white roller cue platform with its height screw (factory 8-13 mm lift, manual p20)'},
    'reusable_note': 'model/extra.js draws the arm from these parameters only (pivot, rest stylus, offset, heights, tube path, parts).',
}

# ---------------- top controls ----------------
C = []


def ctrl(**k):
    k.setdefault('surface', 'top'); C.append(k); return k


MAT_GROOVES = [24.8, 27.8, 31.0, 34.2, 38.0, 43.0, 48.5, 55.2, 64.5, 74.8, 86.0, 98.0, 119.8]
ctrl(id='deck.platter', section='deck', type='turntable_platter', name='Turntable platter with rubber sheet', manual_ref='10', x=SPINDLE[0], y=SPINDLE[1],
     dia=332.0, h=12.2,
     rim={'bottom_r': 166.1, 'bottom_h': 0.9, 'cone_top_r': 151.7, 'cone_top_h': 9.1, 'chamfer_top_r': 148.2, 'top_h': 12.0,
          'c': 'drw', 'src': P11, 'note': 'rear elevation: bottom edge r 167.0 (top render lip r 166.1 = published 332 used), conical strobe band to r 151.7 at 9.1 mm, bright chamfer to r 148.2 at 12.0 mm'},
     strobe={'rows': [{'r_top_view': 154.0, 'count': 171, 'dot_mm': 1.5, 'reads': '+6.4 %'},
                      {'r_top_view': 156.5, 'count': 176, 'dot_mm': 1.5, 'reads': '+3.3 %'},
                      {'r_top_view': 159.3, 'count': 182, 'dot_mm': 3.0, 'reads': '0 %'},
                      {'r_top_view': 162.4, 'count': 188, 'dot_mm': 1.5, 'reads': '-3.3 %'}],
             'c': 'photo', 'src': TOPR, 'note': 'counts by Fourier analysis of the dot rows in both maker top renders (same counts, same as the parent); ratios match the printed legend'},
     mat={'kind': 'rubber sheet', 'dia': 295.4, 'top_h': 12.2, 'thickness': 2.7, 'color': '#1d1e21', 'groove_r': MAT_GROOVES, 'groove_w_mm': 0.8,
          'c': 'photo', 'src': TOPR, 'note': 'black rubber sheet (published "rubber sheet", platter 2.5 kg incl. sheet) with concentric grooves, spacing widening outward; groove radii from the dark rings in both top renders (inner fine grooves r 8-22 not resolved); top height at the spindle collar in the rear elevation (drw); thickness est'},
     platter_color='#141416', dot_color='#d9dadd', chamfer_color='#c4c5c8',
     weight=V('about 2.5 kg including the rubber sheet', 'pub', P27), material=V('aluminium die-cast, rubber damped underside', 'pub', P27),
     conf={'pos': 'photo', 'size': 'pub', 'h': 'drw', 'tol_mm': {'pos': 0.5, 'size': 0.5, 'h': 0.8}}, src=TOPR)
ctrl(id='deck.spindle', section='deck', type='spindle', name='Center spindle', manual_ref='10', x=SPINDLE[0], y=SPINDLE[1], dia=6.7, h=25.1,
     conf={'pos': 'photo', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 0.5, 'size': 0.5, 'h': 0.8}}, src=P11)
ctrl(id='tonearm.arm', section='tonearm', type='tonearm', name='Tone arm (S-shaped, static balance)', manual_ref='10', x=PIVOT[0], y=PIVOT[1],
     dia=120.6, h=54.4, tonearm=tonearm, conf={'pos': 'photo', 'size': 'pub', 'h': 'drw', 'tol_mm': {'pos': 1.5, 'h': 1.0}}, src=TOPR)
cw_c = (round(PIVOT[0] + 40.3 * REAR_DIR[0], 1), round(PIVOT[1] + 40.3 * REAR_DIR[1], 1))
ctrl(id='tonearm.balance_weight', section='tonearm', type='counterweight', name='Balance weight (counterweight)', manual_ref='10', x=cw_c[0], y=cw_c[1],
     dia=30.8, h=round(H_AXIS + 15.4, 1), part_of='tonearm.arm', conf={'pos': 'photo', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 2.0}}, src=TOPR)
ctrl(id='tonearm.stylus_pressure', section='tonearm', type='stylus_pressure_ring', name='Stylus pressure control', manual_ref='10',
     x=round(PIVOT[0] + 26.8 * REAR_DIR[0], 1), y=round(PIVOT[1] + 26.8 * REAR_DIR[1], 1), dia=31.0, h=round(H_AXIS + 15.5, 1), part_of='tonearm.arm',
     conf={'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 2.0}}, src=TOPR, note='knurled ring at the front of the balance weight, 0-4 g direct reading')
ctrl(id='tonearm.aux_weight_mount', section='tonearm', type='aux_weight_mount', name='Auxiliary weight mounting location', manual_ref='10',
     x=round(PIVOT[0] + 56.3 * REAR_DIR[0], 1), y=round(PIVOT[1] + 56.3 * REAR_DIR[1], 1), dia=13.7, h=round(H_AXIS + 6.9, 1), part_of='tonearm.arm',
     conf={'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 2.0}}, src=P10, note='threaded end of the balance weight (end cap in the renders); the supplied auxiliary weight is not fitted')
ctrl(id='tonearm.headshell', section='tonearm', type='headshell', name='Head shell', manual_ref='10', x=round(HS_ROOT[0] + 26 * ax[0], 1), y=round(HS_ROOT[1] + 26 * ax[1], 1),
     w=21.5, d=52.7, h=H_AXIS, rotation_deg=HS_AXIS_DEG, part_of='tonearm.arm', conf={'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 2.0}}, src=TOPR)
ctrl(id='tonearm.locking_nut', section='tonearm', type='locking_nut', name='Locking nut (head shell)', manual_ref='10', x=round(HS_ROOT[0] - 6 * ax[0], 1), y=round(HS_ROOT[1] - 6 * ax[1], 1),
     dia=11.0, h=round(H_AXIS + 5.5, 1), part_of='tonearm.arm', conf={'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 2.0}}, src=TOPR)
ctrl(id='tonearm.height_ring', section='tonearm', type='arm_height_ring', name='Arm-height control ring', manual_ref='10', x=PIVOT[0], y=PIVOT[1], dia=82.0, h=6.2,
     scale='0-6 mm', conf={'pos': 'photo', 'size': 'photo', 'h': 'drw', 'tol_mm': {'pos': 0.8, 'size': 1.0}}, src=TOPR)
ctrl(id='tonearm.anti_skating', section='tonearm', type='tonearm_dial', name='Anti-skating control', manual_ref='10', x=416.4, y=95.0, dia=21.9, h=14.0, base_z=7.0,
     legend='ANTI-SKATING, 0 1 2 3 scale on the dial', conf={'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 1.0, 'size': 0.8, 'h': 3}}, src=TOPR,
     note='silver knurled dial; position corrected for perspective (apparent 418.6, 93.7)')
ctrl(id='tonearm.arm_lock', section='tonearm', type='tonearm_lock', name='Arm lock', manual_ref='10', x=396.0, y=78.9, dia=12.0, h=18.0, base_z=12.0,
     legend='LOCK (arrow)', conf={'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 1.5, 'h': 4}}, src=TOPR, note='black rotary knob with a tab')
ctrl(id='tonearm.cue_lever', section='tonearm', type='cue_lever', name='Cue lever', manual_ref='10', x=396.9, y=109.4, tip={'x': 407.7, 'y': 150.5}, w=6.0, d=42.0, h=20.0,
     conf={'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 2.0, 'h': 4}}, src=TOPR, note='black post, silver lever toward the front right with a flat paddle end')
ctrl(id='tonearm.arm_rest', section='tonearm', type='arm_rest', name='Arm rest', manual_ref='10', x=374.0, y=136.9, dia=10.0, h=29.0,
     conf={'pos': 'photo', 'size': 'est', 'h': 'est', 'tol_mm': {'pos': 2.5}}, src=TOPR)
ctrl(id='tonearm.arm_clamp', section='tonearm', type='arm_clamp', name='Arm clamp', manual_ref='10', x=377.5, y=136.9, w=15.0, d=5.0, h=37.0, part_of='tonearm.arm_rest',
     conf={'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 2.0}}, src=TOPR)
ctrl(id='tonearm.arm_lift', section='tonearm', type='arm_lift', name='Arm lift (cue platform) with height screw', manual_ref='20', x=362.0, y=107.9, dia=9.0, h=24.0,
     conf={'pos': 'photo', 'size': 'est', 'h': 'est', 'tol_mm': {'pos': 2.5}}, src=TOPR)
ctrl(id='deck.ep_adaptor', section='deck', type='ep_adaptor', name='EP record adaptor', manual_ref='10', x=36.6, y=34.2, dia=37.7, seat_dia=39.5, hole_dia=7.5, h=4.5,
     conf={'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.6, 'size': 0.8, 'h': 1.5}}, src=TOPR, note='polished aluminium disc in a shallow dark seat ring')
ctrl(id='deck.power', section='deck', type='power_switch_knob', name='ON/OFF (power) knob with strobe light', manual_ref='10', x=25.1, y=280.2, dia=25.1, top_dia=20.0, h=18.8,
     knurl_dia=25.1, base_dia=28.0, legend='OFF ▶ ON (arrow) printed on the top',
     conf={'pos': 'drw', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 0.8, 'size': 0.4, 'h': 0.5}}, src=P11,
     note='x and size from the rear elevation (drw); y 280.2 from the top render (photo). The top render draws the knob top 3.8 mm left of its base (perspective)')
ctrl(id='deck.strobe_light', section='deck', type='strobe_light', name='Strobe light', manual_ref='10', x=37.0, y=276.0, w=3.0, d=22.0, h=5.0,
     arc={'centre': [25.1, 280.2], 'r': 13.6, 'from_deg': -65, 'to_deg': 50}, light='#3aa0ff',
     conf={'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 1.5}}, src=TOPR, note='blue light in the base ring of the power knob, facing the strobe dots; lit in the maker renders')
ctrl(id='deck.start_stop', section='deck', type='button', name='START-STOP button', manual_ref='10', x=32.35, y=323.35, w=38.9, d=30.3, h=3.5, corner_r=1.2,
     style='unlit', hole={'w': 43.7, 'd': 34.6}, cap_text='START · STOP', cap_text_color='#2a2b2e', cap_color='#c4c5c8',
     conf={'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.5, 'size': 0.5, 'h': 1.5}}, src=TOPR, note='flat silver-grey key in a dark bezel; legend drawn on the cap by extra.js')
ctrl(id='deck.speed_33', section='deck', type='button', name='Speed select 33', manual_ref='10', x=71.4, y=336.0, w=24.2, d=6.1, h=2.0, corner_r=0.8,
     style='unlit', hole={'w': 25.4, 'd': 7.3}, cap_text='33', led={'x0': 72.1, 'x1': 79.4, 'y0': 335.5, 'y1': 337.0, 'lit': True}, light='#3aa0ff',
     conf={'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.4, 'size': 0.4}}, src=TOPR, note='the two keys share one bezel (x 57.8-107.8, y 331.5-340.3); pressing both selects 78 ("78" bracket printed above); 33 LED lit blue in the render')
ctrl(id='deck.speed_45', section='deck', type='button', name='Speed select 45', manual_ref='10', x=95.6, y=336.0, w=21.2, d=6.1, h=2.0, corner_r=0.8,
     style='unlit', hole={'w': 22.4, 'd': 7.3}, cap_text='45', led={'x0': 100.0, 'x1': 104.7, 'y0': 335.5, 'y1': 337.0, 'lit': False}, light='#3aa0ff',
     conf={'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.4, 'size': 0.4}}, src=TOPR)
ctrl(id='deck.stylus_light', section='deck', type='target_light', name='Stylus light', manual_ref='10, 22', x=259.65, y=332.1, dia=11.0, post_dia=7.8, h=0.8, h_up=25.5,
     light='#f4f4ff', conf={'pos': 'photo', 'size': 'photo', 'h': 'drw', 'tol_mm': {'pos': 0.8, 'size': 0.6}}, src=P11,
     note='silver post in a bezel; raised (25.5 mm, drw) in the rear elevation, the renders and the review photos; model shows it raised (?light=down lowers it). Post 7.8 mm in the drawing, bezel 11.0 mm in the top render')
ctrl(id='deck.stylus_light_switch', section='deck', type='button', name='Stylus light switch', manual_ref='10, 22', x=272.6, y=332.0, dia=4.5, h=0.8, style='unlit metal_top', hole_dia=9.0,
     conf={'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.5, 'size': 0.5}}, src=TOPR, note='small round push button in a dark ring right of the stylus light (the parent has no separate switch)')
ctrl(id='pitch.range_x2', section='pitch', type='button', name='Pitch range select (×2) button', manual_ref='10', x=420.2, y=168.0, w=19.5, d=6.5, h=2.0, corner_r=0.8,
     style='unlit', hole={'w': 21.5, 'd': 7.8}, cap_text='×2', led={'x0': 422.7, 'x1': 429.1, 'y0': 167.4, 'y1': 169.2, 'lit': True}, light='#3aa0ff',
     conf={'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.4, 'size': 0.4}}, src=TOPR, note='switches +-8 % / +-16 %; LED lit blue in the render')
ctrl(id='pitch.fader', section='pitch', type='pitch_fader', name='PITCH ADJ control', manual_ref='10', x=420.0, y=246.6, base_z=1.6,
     slot={'x': 420.0, 'y0': 192.2, 'y1': 300.8, 'w': 4.0}, travel_mm=V(100.0, 'photo', TOPR, 'printed -8..+8 scale spans 100.0 mm (12.5 mm per 2 %); slot 108.6 mm'),
     cap={'w': 17.2, 'd': 20.0, 'h': 9.0, 'color': '#c8c9cc', 'line': True, 'line_color': '#3a3b3e', 'shape': 'flat_ridge'},
     escutcheon={'rect': [410.3, 185.6, 429.8, 307.0], 'h': 1.6, 'color': '#c6c7ca'},
     mechanism='contactless pitch control; centre detent not stated', range=V('+-8 %, +-16 % (x2)', 'pub', P27),
     conf={'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.4, 'size': 0.5, 'h': 2.0}}, src=TOPR, note='silver cap drawn at the 0 position (render); raised silver frame around the slot')
ctrl(id='pitch.reset', section='pitch', type='button', name='RESET button', manual_ref='10, 22', x=387.4, y=283.1, dia=14.0, h=2.5, style='unlit metal_top', hole_dia=15.6,
     sublabel='RESET', sublabel_gap_mm=4.4, legend_mm=1.9,
     conf={'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.5, 'size': 0.5}}, src=TOPR, note='brushed metal top in a dark ring; sets pitch to 0 % regardless of the fader')
ctrl(id='pitch.reset_led', section='pitch', type='led', name='Pitch control LED (RESET on)', manual_ref='22', x=403.5, y=246.6, w=5.3, d=1.8, h=0.3, light='#3aa0ff', lit=True,
     conf={'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 0.3}}, src=TOPR, note='blue pill at the 0 mark of the pitch scale; lit while RESET is on (manual p22: "pitch control blue LED lamp")')

# ---------------- top prints ----------------
LG = '#2c2d30'; DIM = '#55575b'      # dark print on the silver plate
PR = []
PR.append({'id': 'platter.gap', 'kind': 'recess_ring', 'centre': list(SPINDLE), 'r0': 166.1, 'r1': 168.1, 'color': '#0a0a0b', 'note': 'dark gap around the platter (photo)'})
PR.append({'id': 'tonearm.well', 'kind': 'recess_ring', 'centre': list(PIVOT), 'r0': 0.0, 'r1': 60.3, 'color': '#9d9b97', 'note': 'arm-base well (photo); bowl, rings and turret drawn by extra.js'})
PR.append({'id': 'deck.start_stop_bezel', 'kind': 'printed_box', 'rect': [10.7, 305.7, 54.4, 340.3], 'r': 1.6, 'color': '#2b2b29'})
PR.append({'id': 'deck.speed_bezel', 'kind': 'printed_box', 'rect': [57.8, 331.5, 107.8, 340.3], 'r': 1.2, 'color': '#2b2b29'})
PR.append({'id': 'pitch.x2_bezel', 'kind': 'printed_box', 'rect': [409.4, 164.1, 430.9, 171.9], 'r': 1.2, 'color': '#2b2b29'})
PR.append({'id': 'deck.speed_78_bracket', 'kind': 'printed_lines', 'x': [70.6, 95.6], 'y': [329.2, 331.0], 'line_mm': 0.3, 'color': LG})
PR.append({'id': 'deck.speed_78_bracket_top', 'kind': 'printed_line', 'rect': [70.6, 329.05, 95.6, 329.35], 'color': LG})
PR.append({'id': 'deck.speed_78', 'kind': 'printed_text', 'rect': [80.6, 326.4, 85.6, 328.8], 'text': '78', 'text_size': 2.0, 'color': LG})
for t, y, big in [('+6.4', 288.8, False), ('3.3', 291.6, False), ('0', 294.4, True), ('−3.3', 297.3, False)]:
    k = t.replace('−', '-')
    PR.append({'id': 'deck.strobe_legend_%s' % k, 'kind': 'printed_text', 'rect': [39.4, y - 1.2, 45.5, y + 1.2], 'text': t, 'align': 'right', 'text_size': 2.0, 'color': LG})
    d0 = 0.85 if big else 0.5
    PR.append({'id': 'deck.strobe_legend_dot_%s' % k, 'kind': 'printed_box', 'rect': [37.6 - d0, y - d0, 37.6 + d0, y + d0], 'r': d0, 'color': LG})
PR.append({'id': 'deck.strobe_legend_bracket', 'kind': 'printed_lines', 'x': [47.0], 'y': [288.8, 297.3], 'line_mm': 0.3, 'color': LG})
PR.append({'id': 'deck.strobe_legend_pct', 'kind': 'printed_text', 'rect': [47.4, 292.6, 50.4, 296.0], 'text': '%', 'text_size': 2.0, 'color': LG})
majors = [('−8', 196.4), ('6', 209.1), ('4', 221.6), ('2', 233.9), (None, 246.6), ('2', 258.9), ('4', 271.4), ('6', 283.9), ('+8', 296.4)]
PR.append({'id': 'pitch.scale_spine', 'kind': 'printed_line', 'rect': [407.35, 196.4, 407.65, 296.4], 'color': DIM})
for i, (t, y) in enumerate(majors):
    if t is None: continue
    PR.append({'id': 'pitch.scale_sq_%d' % i, 'kind': 'printed_box', 'rect': [405.6, y - 0.75, 407.1, y + 0.75], 'color': LG})
    PR.append({'id': 'pitch.scale_lab_%d' % i, 'kind': 'printed_text', 'rect': [399.0, y - 1.2, 405.0, y + 1.2], 'text': t, 'align': 'right', 'text_size': 2.1, 'color': LG})
mins = [(majors[i][1] + majors[i + 1][1]) / 2 for i in range(len(majors) - 1)]
PR.append({'id': 'pitch.scale_minor', 'kind': 'printed_lines', 'rect': [405.4, 0, 407.5, 1], 'y_list': [round(v, 2) for v in mins], 'line_mm': 0.25, 'color': DIM})
PR.append({'id': 'pitch.reset_line_h', 'kind': 'printed_line', 'rect': [386.0, 246.45, 399.8, 246.75], 'color': DIM})
PR.append({'id': 'pitch.reset_line_v', 'kind': 'printed_line', 'rect': [385.95, 246.45, 386.25, 273.4], 'color': DIM})
PR.append({'id': 'pitch.label', 'kind': 'printed_text', 'rect': [410.0, 310.5, 429.6, 313.5], 'text': 'PITCH ADJ', 'text_size': 2.0, 'color': LG})
PR.append({'id': 'brand.plate_logo', 'kind': 'brand_mark', 'rect': [298.2, 326.5, 333.6, 331.5], 'note': 'maker logo on the top plate (never drawn)'})
PR.append({'id': 'brand.model_line', 'kind': 'brand_mark', 'rect': [298.0, 334.7, 367.0, 337.5], 'note': 'product line and model name (never drawn)'})
PR.append({'id': 'brand.headshell_logo', 'kind': 'brand_mark', 'rect': [328.0, 296.0, 352.0, 322.0], 'note': 'maker logo on the head shell (never drawn)'})

# ---------------- rear panel (p11 rear elevation, vector) ----------------
rca_r, rca_l = rear_x(122.55), rear_x(133.2)
HINGE = [{'id': 'rear.cover_hinge_l', 'x': rear_x(372.57), 'name': 'Dust cover fitting part (left, seen from the front)'},
         {'id': 'rear.cover_hinge_r', 'x': rear_x(136.83), 'name': 'Dust cover fitting part (right, seen from the front)'}]
REAR = {
    'size_mm': [W, TOP], 'view': "seen from behind; x_rear_view runs from the viewer's left (= unit right end)",
    'terminal_bracket': {'x0': 345.8, 'x1': 401.3, 'z0': 14.8, 'z1': 40.7, 'c': 'drw', 'src': P11,
                         'note': 'small bracket under the body near the right-rear insulator carrying PHONO OUT L/R and the earth screw (seen from behind it is at the lower left)'},
    'ac_recess': {'x0': 176.0, 'x1': 281.0, 'z0': 26.0, 'z1': 62.0, 'depth_mm': V(20.0, 'est'), 'c': 'drw', 'src': P11,
                  'note': 'cable recess in the lower rear wall behind the platter; the AC inlet sits in it, "AC IN ~" printed above it on the rear face (photo)'},
    'controls': [
        {'id': 'rear.phono_out_l', 'name': 'PHONO OUT L (RCA, white)', 'type': 'socket', 'style': 'rca_white', 'manual_ref': '10, 16', 'x': rca_l, 'x_rear_view': round(W - rca_l, 1),
         'z': 30.2, 'dia': 9.6, 'insert_dia': 7.0, 'protrude': 8.0, 'label': 'L', 'surface': 'rear', 'conf': {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.8}}, 'src': P11},
        {'id': 'rear.phono_out_r', 'name': 'PHONO OUT R (RCA, red)', 'type': 'socket', 'style': 'rca_red', 'manual_ref': '10, 16', 'x': rca_r, 'x_rear_view': round(W - rca_r, 1),
         'z': 30.2, 'dia': 9.6, 'insert_dia': 7.0, 'protrude': 8.0, 'label': 'R', 'surface': 'rear', 'conf': {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.8}}, 'src': P11},
        {'id': 'rear.phono_earth', 'name': 'PHONO EARTH terminal (knurled thumb screw)', 'type': 'terminal', 'style': 'ground', 'manual_ref': '10, 16', 'x': 359.5, 'x_rear_view': round(W - 359.5, 1),
         'z': 31.0, 'w': 7.0, 'hgt': 7.0, 'screw_dia': 6.5, 'protrude': 6.0, 'label': 'EARTH', 'surface': 'rear', 'conf': {'pos': 'drw', 'size': 'est', 'tol_mm': {'pos': 1.5}}, 'src': P11},
        {'id': 'rear.ac_in', 'name': 'AC IN (inlet)', 'type': 'socket', 'style': 'ac inlet (type not confirmed)', 'manual_ref': '10, 16', 'x': 181.4, 'x_rear_view': round(W - 181.4, 1), 'z': 40.0,
         'w': 14.0, 'hgt': 8.0, 'label': 'AC IN ~', 'surface': 'rear', 'depth_mm': 18.0,
         'conf': {'pos': 'drw', 'size': 'est', 'tol_mm': {'pos': 4.0, 'size': 3.0}}, 'src': P11,
         'note': 'inside the rear cable recess, not visible in a straight rear view (pointer only); inlet type not confirmed (est)'},
    ] + [{'id': h['id'], 'name': h['name'], 'type': 'hinge_block', 'manual_ref': '11, 17', 'x': h['x'], 'x_rear_view': round(W - h['x'], 1), 'z': 76.0,
          'w': 56.8, 'hgt': 28.1, 'z0': 62.0, 'z1': 90.1, 'recess': {'w': 64.7, 'z0': 57.6, 'z1': 81.2}, 'protrude': V(0.6, 'est', None, 'the top renders show nothing beyond the plate edge; the published 372 mm depth includes the fitted dust-cover hinges'), 'slot_w': 19.0, 'screws_dx': [-16.2, 16.2],
          'surface': 'rear', 'conf': {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.6}}, 'src': P11,
          'note': 'black block with two screws and a centre slot that takes the hinged dust cover; its top notches into the silver plate band'} for h in HINGE],
    'prints': [
        {'id': 'rear.lbl_ac', 'kind': 'printed_text', 'x': 226.0, 'z': 66.0, 'text': 'AC IN ~', 'src': REAR_PHOTO, 'c': 'photo'},
        {'id': 'rear.rating_label', 'kind': 'label_patch', 'x0': 95.0, 'x1': 150.0, 'z0': 52.0, 'z1': 70.0, 'src': REAR_PHOTO, 'c': 'photo', 'note': 'rating label right of the left hinge block (seen from behind); text not drawn'},
        {'id': 'rear.warning_text', 'kind': 'label_patch', 'x0': 268.0, 'x1': 330.0, 'z0': 50.0, 'z1': 68.0, 'src': REAR_PHOTO, 'c': 'photo', 'note': 'printed warning text block; not drawn'},
    ],
    'brand_marks': [{'id': 'brand.rear_label', 'kind': 'brand_mark', 'note': 'maker name on the rating label (never drawn; a plain label patch is drawn)'}],
}

# ---------------- body ----------------
body = {
    'published': {
        'width_mm': V(453, 'pub', P27), 'depth_mm': V(372, 'pub', P27, 'includes the dust cover fitting parts / hinges at the rear: the top plate itself measures 351.5 mm (photo)'),
        'height_mm': V(173, 'pub', P27, 'with the dust cover closed; the deck on its insulators is 91.6 mm (drw), the tone arm reaches 146 mm'),
        'weight_kg': V(11.5, 'pub', P27),
        'conflicts': [
            'Depth: 372 mm published (manual, JP spec page, retailers) vs 351.5 mm top plate in all four top renders (351.8 black, 351.1 silver, 350.8 and 350.6 retailer renders, each scaled by the 453 mm width). The difference (about 20 mm) is taken as the dust-cover fitting parts / hinges at the rear; the download hint "unit 989x811" (ratio 1.22) did not reproduce.',
            'Top face height: 91.6 mm in the rear elevation (drw) vs about 88 mm in the maker front render g3 (insulators are height adjustable).',
            'Platter: 332 mm published; top render lip 332.2 mm; rear elevation bottom edge 334.0 mm (+0.6 %).',
            'Tone arm pivot: well-circle centre x 377.1 (both top renders) vs counterweight axis x 379.6-379.8 in the rear elevation.',
            'Head shell offset: the measured head shell axis (-29.9 deg) and the published 230 mm effective length give %.1f deg against the published 22 deg.' % offset_meas,
            'Standby power: 0.2 W (manual, JP spec page) vs 0.3 W (Panasonic NA features page).',
        ],
    },
    'measured': {
        'top_face_width_mm': V(453.0, 'pub', P27, 'scale reference for the drawing and renders'),
        'top_face_depth_mm': V(351.5, 'photo', TOPR, 'top renders scaled by the width: 351.1 (silver), 351.8 (black), 350.8, 350.6'),
        'top_face_above_desk_mm': V(TOP, 'drw', P11, 'rear elevation: top plate top 91.6 mm above the insulator bottoms'),
        'top_plate_band_mm': V(10.4, 'drw', P11, 'silver (S) or black (K) aluminium die-cast top plate band z 81.2-91.6; 10.2 in the front render'),
        'upper_wall': {'z0': 48.6, 'z1': 81.2, 'inset_mm': 0.9, 'c': 'drw', 'src': P11, 'note': 'black vertical wall under the plate'},
        'lower_body': {'z0': 33.5, 'z1': 48.6, 'inset_bottom_mm': 5.0, 'c': 'drw', 'src': P11,
                       'note': 'chamfered lower band (lighter in the renders) narrowing to the flat underside at 33.5 mm; inset at the bottom est from the front render g3'},
        'under_dome': {'x': SPINDLE[0], 'y': SPINDLE[1], 'r_top': 122.0, 'z_top': 33.5, 'r_bottom': 70.0, 'z_bottom': 20.2, 'c': 'drw', 'src': P11,
                       'note': 'round underside cover below the platter: flat bottom 20.2 mm above the desk, unit x 109-249 flat in the rear elevation; plan shape assumed round (est)'},
        'foot_boss': {'dia_top': 64.0, 'dia_bottom': 48.0, 'z_top': 48.6, 'z_bottom': 22.2, 'c': 'photo', 'src': G3, 'note': 'conical bosses that carry the insulators at the four corners (front render and rear elevation curves)'},
        'tallest_part_above_top_mm': V(54.4, 'drw', P11, 'gimbal housing; counterweight top 48.7'),
        'scale_checks': [
            'Rear elevation (p11, vector): top plate 382.83 pt wide = 453 mm gives 1.1833 mm/pt; platter bottom edge then measures 334.0 mm (published 332, +0.6 %); insulator ring 54.4 mm.',
            'Silver top render (1800x1440): plate corners fitted on four edges, 3.7106 px/mm, depth 351.1 mm; platter lip 332.2 mm (published 332, +0.07 %).',
            'Black top render (gallery g8): 2.144 px/mm, depth 351.8 mm; platter centre and arm-well centre within 0.2 mm of the silver render.',
            'Pivot to spindle %.1f mm (measured) vs 215 mm (published effective length 230 minus overhang 15).' % pv_sp,
            'Strobe dot counts 171/176/182/188: ratios match the printed legend +6.4/3.3/0/-3.3.',
            'Pitch scale: -8..+8 marks at 12.5 mm per 2 %, slot 108.6 mm.',
            'Camera solved on the silver top render: 1000.6 mm above the top face (fov 21.96 deg), reprojection 0.94 px; parts above the plate were corrected for this perspective.',
        ],
    },
    'silhouette_top': {'shape': 'rounded rectangle', 'corner_radius_mm': V(1.5, 'photo', TOPR, 'small radius on the die-cast top plate corners'),
                       'outline_mm': [[0, 0], [W, 0], [W, D], [0, D]], 'extras': 'two dust-cover fitting blocks at the rear; insulators under conical corner bosses'},
    'modules': [],
    'feet': {'count': 4, 'shape': 'height-adjustable insulators: square-knurled ring, rubber pad, under conical corner bosses',
             'diameter_mm': V(54.4, 'drw', P11), 'height_mm': V(22.2, 'drw', P11, 'ring top above the desk; the boss above it reaches the lower body'),
             'ring': {'z0': 2.0, 'z1': 22.2, 'dia': 54.4}, 'pad': {'z0': 0.0, 'z1': 2.0, 'dia': 44.7},
             'centres_mm': [{'x': 32.0, 'y': 36.0}, {'x': 421.0, 'y': 36.0}, {'x': 32.0, 'y': 315.5}, {'x': 421.0, 'y': 315.5}],
             'conf': {'pos': 'drw', 'tol_mm': {'pos': 3.0}}, 'src': P11,
             'note': 'x 32.0 / 421.0 from the rear elevation (drw); y 36 from the front and rear edges estimated from the 3/4 renders (tol 3 mm)',
             'internals': V('silicone rubber with high damping', '3p', 'raw/pages/review_hifinews.txt')},
    'underside': {'finish': 'black, round under-platter cover, four insulators', 'src': G3, 'c': 'photo'},
    'side_insets': [],
    'top_plate_finish': 'silver hairline (S) or black (K) painted aluminium die-cast',
    'dust_cover': {'type': V('hinged: inserted into the two dust cover fitting parts at the rear', 'pub', P17),
                   'footprint_mm': V([453, 351.5], 'est', None),
                   'height_above_top_mm': V(81.4, 'pub', P27, '173 published height minus the 91.6 mm deck (derived)'),
                   'finish': 'smoked transparent', 'model': 'off by default; ?cover=1 shows it closed'},
    'engine': {'body_color': '#26282c', 'top_color': '#b9babd', 'face_color': '#1c1d20', 'top_plate_mm': 10.4, 'top_plate_color': '#b4b5b8', 'top_plate_metal': True,
               'legend_color': LG, 'legend_dim_color': DIM, 'skip_face_prints': True, 'top_roughness': 0.42, 'top_metalness': 0.35, 'body_roughness': 0.6},
}

materials = [
    {'part': 'top plate', 'material': V('aluminium die-cast', '3p', 'raw/pages/review_stereophile.txt', 'two-layer cabinet: aluminium die-cast top bonded to BMC'), 'finish': 'silver hairline (S) / matte black (K)', 'color': '#d3cec6'},
    {'part': 'lower cabinet', 'material': V('BMC (bulk moulding compound)', '3p', 'raw/pages/review_stereophile.txt'), 'finish': 'black, satin', 'color': '#1c1d20'},
    {'part': 'platter', 'material': V('aluminium die-cast, rubber damped', 'pub', P27), 'finish': 'black with a bright diamond-cut chamfer and four rows of mirror strobe dots', 'color': '#141416'},
    {'part': 'turntable sheet', 'material': V('rubber', 'pub', P27), 'finish': 'black rubber with concentric grooves', 'color': '#1d1e21'},
    {'part': 'tone arm, balance weight, gimbal, anti-skating dial, power knob, EP adaptor, RESET, pitch cap', 'material': V('aluminium', 'est'), 'finish': 'silver on the S unit, black on the K unit', 'color': '#c9cacd'},
    {'part': 'head shell, arm lock knob, cue post, arm rest', 'material': V('plastic / metal', 'est'), 'finish': 'black', 'color': '#18181a'},
    {'part': 'insulators', 'material': V('metal ring over silicone rubber', '3p', 'raw/pages/review_hifinews.txt'), 'finish': 'black, square-knurled ring', 'color': '#18181a'},
    {'part': 'LEDs (strobe, 33/45, ×2, pitch 0)', 'material': V('LED', 'pub', P22), 'finish': 'blue', 'color': '#3aa0ff'},
]

specs = {
    'type': V('direct drive turntable', 'pub', P27),
    'motor': V('brushless DC motor (coreless)', 'pub', P27),
    'platter': V('aluminium die-cast, dia 332 mm, about 2.5 kg incl. rubber sheet', 'pub', P27),
    'speeds_rpm': V('33-1/3, 45, 78', 'pub', P27),
    'pitch_range': V('+-8 %, +-16 %', 'pub', P27),
    'starting_torque': V('2.2 kg-cm', 'pub', P27),
    'build_up': V('0.7 s from standstill to 33-1/3 rpm', 'pub', P27),
    'braking': V('electronic brake', 'pub', P27),
    'startup_brake_settings': V('start-up torque 3 levels (L/H buttons), brake 5 levels (S/F buttons) under the platter', 'pub', P20),
    'wow_flutter': V('0.025 % WRMS', 'pub', P27),
    'tonearm': V("static balance, effective length 230 mm, overhang 15 mm, offset 22 deg, tracking error within 2deg32' (outer) / 0deg32' (inner), arm height 0-6 mm, stylus pressure 0-4 g direct reading", 'pub', P27),
    'headshell': V('approx. 7.6 g, 1.2 mm 4-pin terminal; cartridge 5.6-12.0 g (3.1-9.5 g with spacer; with auxiliary weight 10.0-16.4 g)', 'pub', P27),
    'outputs': V('PHONO (pin jack) x1, PHONO earth x1', 'pub', P27),
    'power_supply': [V('AC 120 V, 60 Hz', 'pub', P27, 'North American manual'), V('AC 100 V, 50/60 Hz', 'pub', JPSPEC, 'Japan')],
    'power_consumption': [V('11 W (on), 0.2 W (off)', 'pub', P27), V('11 W, approx. 0.3 W (standby)', 'pub', NASPEC)],
    'dimensions': V('453 x 173 x 372 mm (W x H x D, with dust cover)', 'pub', P27),
    'mass': V('approx. 11.5 kg', 'pub', P27),
    'release': V('late October 2023 (Japan), 250,000 yen', 'pub', JPSPEC),
    'accessories': V('turntable, rubber sheet, dust cover, EP adaptor, balance weight, auxiliary weight, head shell, overhang gauge, cartridge screws, cartridge spacer, PHONO cable, earth lead, power cord', 'pub', JPSPEC),
}

io = [
    {'panel': 'rear', 'id': 'rear.phono_out_l', 'type': 'rca_white', 'role': 'PHONO OUT L', 'count': 1},
    {'panel': 'rear', 'id': 'rear.phono_out_r', 'type': 'rca_red', 'role': 'PHONO OUT R', 'count': 1},
    {'panel': 'rear', 'id': 'rear.phono_earth', 'type': 'ground_screw', 'role': 'PHONO earth terminal', 'count': 1},
    {'panel': 'rear', 'id': 'rear.ac_in', 'type': 'ac_inlet', 'role': 'AC power inlet', 'count': 1},
]

internals = {
    'known': [
        'Coreless direct-drive motor (single rotor) with switching power supply and noise-reducing circuits (maker feature images DDM/DE).',
        'Two-layer cabinet: aluminium die-cast top bonded to BMC; platter with rubber damping on its underside (Stereophile, Analog Planet).',
        'Under the platter: start-up torque buttons L/H (3 levels), brake buttons S/F (5 levels) and a confirmation lamp (manual p20). Not visible with the platter fitted; not modelled.',
        'Insulators with silicone rubber (Hi-Fi News).',
        'Maker feature images show the bare chassis, PCBs, motor and an insulator cut-away (raw/photos-official/jp-technics_gr2_feature_*).',
    ],
    'hidden_controls': [{'id': 'under.torque_l', 'name': 'Torque L'}, {'id': 'under.torque_h', 'name': 'Torque H'}, {'id': 'under.brake_s', 'name': 'Brake S'},
                        {'id': 'under.brake_f', 'name': 'Brake F'}, {'id': 'under.confirm_lamp', 'name': 'Confirmation lamp'}],
    'src': ['raw/pages/review_stereophile.txt', 'raw/pages/review_analogplanet.txt', 'raw/pages/review_hifinews.txt', P20, 'raw/photos-official/jp-technics_gr2_feature_DDM_p1.jpg'],
}

models_3d = {'exact': None, 'nearest': [], 'searched': ['recorded in raw/NOT-FOUND.md; nothing downloaded or imported (rule)'],
             'note': 'never import, convert or trace a downloaded 3D model; the model is built from the measurements here'}

identity = {
    'brand': 'Technics', 'model': 'SL-1200GR2', 'maker': 'Panasonic Corporation (Technics brand)', 'category': 'turntable',
    'decks': 1, 'mixer_channels': 0,
    'year_released': V(2023, 'pub', JPSPEC, 'Japan release late October 2023'),
    'naming': 'Show as "in the style of a direct-drive turntable"; never as the maker\'s or as affiliated.',
    'parent': {'id': 'sl-1200mk7', 'relation': 'variant of the finished sl-1200mk7 dossier: same layout family; different platter (rubber sheet, heavier), silver arm and parts, blue lighting, stylus light with a separate switch, no head shell stand, hinged dust cover, different lower body and rear connections'},
    'variants': [
        {'model': 'SL-1200GR2-S', 'note': 'silver finish (this model): silver top plate, arm, balance weight, gimbal, knob, EP adaptor; black body, head shell and rubber sheet'},
        {'model': 'SL-1210GR2-K', 'note': 'black finish, same body and controls; sold as SL-1210GR2 outside Japan (Stereophile, Mixmag, Long & McQuade); in Japan SL-1200GR2-K'},
        {'model': 'regional suffixes (EB, EG, PP, Q, F/GD)', 'note': 'power supply and plug differ; manuals in raw/manuals'},
    ],
    'look_modelled': 'silver (S) unit, powered on: strobe light, 33 LED, ×2 LED and pitch-0 LED lit blue as in the maker renders; stylus light raised',
}

coordinate_system = {
    'units': 'mm',
    'top': 'origin at the rear-left corner of the top face seen from above, user at the bottom; x right, y toward the user',
    'rear_panel': "x as on top (x_rear_view = 453 - x from the viewer's left when seen from behind), z up from the desk",
    'heights': 'h is height above the top face; the top face is 91.6 mm above the desk (insulators as drawn)',
    'note': 'front, left and right faces are plain; connections are under the rear right corner and in the rear cable recess',
}

confidence_tags = {'pub': 'stated by the maker', '3p': 'stated by a third party (saved page text in raw/pages)',
                   'drw': "measured on the maker's vector rear elevation in the manual (p11), scaled so the top plate is the published 453 mm",
                   'photo': 'measured on a maker render or photo scaled by a published size', 'est': 'estimate', 'mem': 'model memory, not checked'}

src = json.load(open(os.path.join(HERE, 'raw/sources.json')))
ref_files, ref_links = [], []
for s in src:
    f = s.get('file')
    if f and os.path.exists(os.path.join(HERE, 'raw', f)):
        ref_files.append({k: s.get(k) for k in ['file', 'url', 'page_url', 'kind', 'view', 'source_type', 'owner', 'pixels', 'notes']})
    else:
        ref_links.append({k: s.get(k) for k in ['url', 'page_url', 'kind', 'owner', 'notes'] if k in s})
ref_links.append({'url': None, 'page_url': None, 'kind': 'check', 'owner': 'own measurement',
                  'notes': 'vector scan of the manuals and catalog (work/vector-scan.txt): no straight-on top view or dimension drawing; p10 is a 3/4 parts view and p11 a straight rear elevation (vector)'})

gaps = [
    'No straight-on top drawing and no dimensioned drawing: the top is measured on the silver maker top render (perspective, camera solved), checked on the black render and the vector rear elevation.',
    'No side elevation and no tone-arm drawing: arm heights from the rear elevation, plan positions from the corrected top render; tube shape, head shell and counterweight lengths are photo/est.',
    'Insulator y position (36 mm from front/rear) is estimated from 3/4 renders.',
    'AC inlet type and the exact plan shape of the round under-platter cover are not visible in any image.',
    'Heights of keys, pitch cap, anti-skating dial and lock knob are estimates (no side view).',
    'Dust cover shape: only its height (derived) and the hinge blocks are known.',
]

top_panel = {'size_mm': [W, D], 'controls': C, 'panels_and_prints': PR,
             'print_source': 'measured on the silver maker top render (camera-corrected) at 3.7106 px/mm; checked on the black render; no maker image is used in the model'}

d = {
    'schema_version': '1.1', 'id': 'technics-sl-1200gr2', 'generated': datetime.date.today().isoformat(),
    'identity': identity, 'coordinate_system': coordinate_system, 'confidence_tags': confidence_tags,
    'body': body, 'materials': materials, 'specs': specs, 'io': io,
    'top_panel': top_panel,
    'left_panel': {'size_mm': [D, TOP], 'controls': [], 'prints': [], 'note': 'plain; conical insulator bosses at both ends'},
    'right_panel': {'size_mm': [D, TOP], 'controls': [], 'prints': [], 'note': 'plain; the PHONO bracket shows under the rear end'},
    'front_panel': {'size_mm': [W, TOP], 'controls': [], 'prints': [], 'note': 'plain (no print on the front face)'},
    'rear_panel': REAR,
    'internals': internals, 'models_3d': models_3d,
    'reference_files': ref_files, 'reference_links': ref_links, 'gaps': gaps,
}
json.dump(d, open(os.path.join(HERE, 'dossier.json'), 'w'), indent=1, ensure_ascii=False)
print('controls', len(C), 'prints', len(PR), 'rear', len(REAR['controls']), 'eff', round(eff, 2), 'pv_sp', round(pv_sp, 2),
      'stylus', STYLUS, 'tube_end', TUBE_END, 'line', round(line_deg, 2), 'offset', round(offset_meas, 2))
print('rca', rca_l, rca_r, 'hinges', [h['x'] for h in HINGE], 'files', len(ref_files), 'links', len(ref_links))
