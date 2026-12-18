"""Build dossier.json for audio-technica-at-lp140xp from the measurements in this script.
All numbers were measured by our own scripts in tools/ (p5_region.py on the vector top view, the p6 front/rear
elevations, ringfit/gapfit/strobe_count on the maker top render, Hough fits on the underside photo).
usage: python3 -I tools/build_dossier.py  (run from the device folder)"""
import json, math, os, datetime

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAN = 'raw/manuals/at_lp140xp_um_162501390_v1_en_web_190413.pdf'
P4, P5, P6, P7, P13, P15, P16 = (MAN + '#page=%d' % i for i in (4, 5, 6, 7, 13, 15, 16))
MK = 'raw/photos-official/at_us_at-lp140xp_02.png'           # maker top render, 2000x2000, 3.766 px/mm (perspective, mild)
GC = 'raw/photos-retailer/guitarcenter_L47541000001000-02-2000x2000.jpg'
SPEC = 'raw/pages/at_us_specifications.txt'
TTL = 'raw/pages/turntablelab_at-lp140xp-bk.txt'
BON = 'raw/pages/review_bonedo_de.txt'
UNDER = 'raw/photos-retailer/thomann_462955_14035392.jpg'
REARPH = 'raw/photos-retailer/thomann_462955_14035397.jpg'
AUD_AC = 'raw/photos-other/audiophileman_Screenshot-2019-09-18-at-12.18.16.jpg'
AUD_RCA = 'raw/photos-other/audiophileman_Screenshot-2019-09-18-at-12.18.33.jpg'
GRIP = 'raw/photos-other/bonedo_16_Audio-Technica_AT-LP140XP.jpg'

W, D = 452.0, 352.0
TOP = 89.0          # top face above the desk (drw: p6 front elevation 88.9, rear elevation 89.4)


def V(v, c, src=None, note=None):
    o = {'v': v, 'c': c, 'src': src}
    if note: o['note'] = note
    return o


# ---------------- tone arm geometry (all drw from the p5 vector top view unless noted) ----------------
PIVOT = (379.1, 95.2)                 # centre of the concentric arm-base circles 100.56 / 96.91 / 80.74 / 35.72
SPINDLE = (180.0, 175.0)              # centre of the platter circles
HS_AXIS_DEG = -32.0                   # head shell axis, degrees from +y (toward the DJ); negative = toward -x
ax = (math.sin(math.radians(HS_AXIS_DEG)), math.cos(math.radians(HS_AXIS_DEG)))
HS_SCREWS = [(335.8, 309.0), (346.6, 315.7)]
HS_MID = ((HS_SCREWS[0][0] + HS_SCREWS[1][0]) / 2, (HS_SCREWS[0][1] + HS_SCREWS[1][1]) / 2)
HS_ROOT = (361.9, 278.4)              # rear end of the head-shell plate (front face of the locking ring)
EFF = 230.5
# stylus: on the head-shell axis through the cartridge screws, at the published effective length from the pivot
mx, my = HS_MID[0] - PIVOT[0], HS_MID[1] - PIVOT[1]
b = 2 * (mx * ax[0] + my * ax[1]); c = mx * mx + my * my - EFF * EFF
t = (-b + math.sqrt(b * b - 4 * c)) / 2
STYLUS = (round(HS_MID[0] + t * ax[0], 1), round(HS_MID[1] + t * ax[1], 1))
pv_sp = math.hypot(SPINDLE[0] - PIVOT[0], SPINDLE[1] - PIVOT[1])
line_deg = math.degrees(math.atan2(STYLUS[0] - PIVOT[0], STYLUS[1] - PIVOT[1]))
offset_deg = line_deg - HS_AXIS_DEG
TUBE_PATH = [list(PIVOT), [377.6, 112.0], [376.8, 125.0], [377.1, 146.0], [388.8, 211.0], [391.0, 223.0], [388.6, 235.8], [382.2, 246.3], [370.5, 264.9]]
REAR_DIR = (0.077, -0.997)            # pivot -> counterweight block centre (382.9, 46.3)
H_ARM = 33.5                          # tube axis above the top face (drw p6: head shell top 35.5, stylus 16.7 above the top)

tonearm = {
    'kind': V('balanced (static) S-shaped tone arm with detachable head shell (AT-HS6), hydraulically damped lift, height adjustment and lockable rest', 'pub', SPEC),
    'pivot': {'x': PIVOT[0], 'y': PIVOT[1], 'c': 'drw', 'src': P5, 'note': 'centre of the concentric arm-base circles (100.56, 96.91, 80.74, 35.72, 34.28 mm) in the vector top view'},
    'effective_length_mm': V(EFF, 'pub', SPEC), 'overhang_mm': V(16, 'pub', SPEC),
    'offset_angle_deg': V(round(offset_deg, 1), 'drw', P5, 'not published; head-shell axis (from the cartridge-screw line) minus the pivot-stylus line'),
    'pivot_to_spindle_mm': {'measured': round(pv_sp, 1), 'published_derived': round(EFF - 16, 1), 'c': 'drw', 'src': P5,
                            'note': 'effective length 230.5 minus overhang 16 = 214.5 mm; the drawing gives %.1f mm' % pv_sp},
    'rest_stylus': {'x': STYLUS[0], 'y': STYLUS[1], 'c': 'drw', 'src': P5,
                    'note': 'on the head-shell axis through the midpoint of the two cartridge screws (%.1f, %.1f), %.1f mm ahead of them, where the distance from the pivot equals the published 230.5 mm' % (HS_MID[0], HS_MID[1], t)},
    'pivot_to_stylus_line_deg': round(line_deg, 2),
    'headshell_axis_deg': {'v': HS_AXIS_DEG, 'c': 'drw', 'src': P5, 'note': 'perpendicular to the cartridge-screw line (-31.8 deg); plate edges -30.5 / -32.1 deg; locking ring -32.5 deg'},
    'arm_axis_h_mm': V(H_ARM, 'drw', P6, 'front elevation: head shell top 124.5 mm and stylus about 105.7 mm above the desk; top face 89.0'),
    'top_h_mm': V(48.6, 'drw', P6, 'highest fixed part of the deck (137.5-138 mm above the desk): the arm bearing yoke seen from the front, x 347-384'),
    'tube_dia_mm': V(9.0, 'drw', P5, 'tube outline 9.4 mm wide across x at y 146 (9.25 perpendicular)'),
    'tube_path_rest_xy': {'points': TUBE_PATH, 'c': 'drw', 'src': P5,
                          'note': 'centre line of the S tube at rest, from the pivot to the locking ring; midpoints of the two tube outlines at y 125, 146, 211, 223, 236, 246, 265'},
    'rear_stub': {'dir_xy': list(REAR_DIR), 'length_mm': 78.0, 'dia_mm': 10.0, 'c': 'drw', 'src': P5, 'note': 'direction pivot -> counterweight block centre; stub end at y about 18'},
    'counterweight': {'centre_behind_pivot_mm': V(53.6, 'drw', P5, 'counterweight y 24.2-59.1 at rest'),
                      'dia_mm': V(31.4, 'drw', P5, 'block x 367.2-398.6 in the top view; about 31.6 in the maker render'),
                      'length_mm': V(34.9, 'drw', P5), 'end_cap': {'dia_mm': 24.0, 'len_mm': 6.0, 'c': 'photo', 'src': MK},
                      'pressure_ring': {'dia_mm': 33.0, 'len_mm': 6.0, 'scale': 'tracking force gauge ring, printed 3.5 0 0.5 (0-4 g)', 'c': 'drw', 'src': P5},
                      'finish': 'brushed metal body with black end cap and a black gauge ring with white numerals (maker render)'},
    'gimbal_yoke': {'len_mm': 52.0, 'w_mm': 11.0, 'bottom_h_mm': 28.0, 'yaw_deg': 25.0, 'top_h_mm': 48.6, 'centre_offset_xy': [-8.6, -4.2], 'screws_local_x': [8.6], 'c': 'drw', 'src': P5,
                    'note': 'black bar across the pivot at 25 deg (outline x 344-397, y 75-107), one screw over the pivot; top height from the front elevation; bottom height est'},
    'turret': {'dia_mm': 35.7, 'h_mm': 26.0, 'c': 'drw', 'src': P5, 'note': 'diameter drw (35.72 circle); height est'},
    'base_well': {'dia_mm': V(120.5, 'drw', P5, 'outer edge of the height adjustment dial: arc through x 322.4-442.1, clipped by the platter well'),
                  'depth_mm': V(0.0, 'est'), 'rings_dia_mm': [80.74, 96.91, 100.56]},
    'height_ring': {'dia_mm': V(120.5, 'drw', P5), 'inner_dia_mm': V(100.56, 'drw', P5), 'h_mm': V(5.0, 'est', None, 'raised ring; no side view'),
                    'scale': 'HEIGHT ADJUST 0 1 2 4 6mm (printed on the dial)', 'range_mm': V('0 - 6', 'drw', P5, 'scale printed on the dial; range not stated in the text')},
    'headshell': {'root_xy': list(HS_ROOT), 'plate_len_mm': 50.0, 'plate_w_mm': 19.0, 'plate_t_mm': 2.5, 'nut_dia_mm': 12.0, 'nut_len_mm': 16.0,
                  'finger_lift_len_mm': 18.0, 'screws_xy': [list(p) for p in HS_SCREWS], 'weight_g': V(9, 'pub', 'raw/pages/datasheet_text.txt', 'AT-HS6'),
                  'cartridge': V('AT-XP3 (dual moving magnet), replacement stylus ATN-XP3', 'pub', SPEC), 'c': 'drw', 'src': P5,
                  'note': 'black head shell with two cartridge slots and a finger lift; cartridge mounted (the maker render shows the cartridge logo: brand_mark)'},
    'arm_rest': {'x': 377.0, 'y': 145.6, 'w_mm': 18.5, 'd_mm': 7.0, 'rot_deg': -9.7, 'h_mm': H_ARM - 4.5, 'c': 'drw', 'src': P7,
                 'note': '"tonearm rest with clamp" (p7 item 4): rotated 18.5 x 7 mm block under the tube at y 145.6 (outline x 366.4-385.8)'},
    'arm_lift': {'arc_centre': list(PIVOT), 'r_mm': 37.0, 'from_deg': 80.0, 'to_deg': 156.0, 'w_mm': 4.5, 'c': 'drw', 'src': P7,
                 'note': '"tonearm lift" (p7 item 3) is a curved bar under the tube from (342, 108) to (388, 134), about 37 mm from the pivot; height est just under the tube'},
    'reusable_note': 'model/extra.js draws the arm from these parameters only; another turntable can reuse it by giving its own values.',
}

# ---------------- top controls ----------------
C = []


def ctrl(**k):
    k.setdefault('surface', 'top'); C.append(k); return k


ctrl(id='deck.platter', section='deck', type='turntable_platter', name='Platter', manual_ref='4.4', x=SPINDLE[0], y=SPINDLE[1],
     dia=331.4, h=15.6,
     rim={'bottom_r': 165.7, 'edge_h': [0.1, 1.7], 'chamfer_r': 164.3, 'chamfer_h': 2.6, 'cone_top_r': 152.4, 'cone_top_h': 10.8, 'top_r': 150.6, 'top_h': 11.2,
          'c': 'drw', 'src': P6,
          'note': 'front elevation profile: vertical edge r 165.7 (z 89.1-90.7), chamfer to r 164.3, cone (dot band, about 34 deg) up to r 152.0-152.4 at h 10.8, flat bright rim to h 11.2. '
                  'Maker render: bright outer edge r 164.9-166.1, dot band 153.5-164.9, bright flat ring 150.7-153.2 (photo)'},
     strobe={'rows': [{'r_top_view': 156.1, 'count': 168, 'dot_mm': 1.6, 'reads': '+7.8 % (printed); count ratio gives +7.1 %'},
                      {'r_top_view': 158.5, 'count': 174, 'dot_mm': 1.6, 'reads': '+3.3 %'},
                      {'r_top_view': 161.4, 'count': 180, 'dot_mm': 2.7, 'reads': '0 %'},
                      {'r_top_view': 164.4, 'count': 186, 'dot_mm': 1.6, 'reads': '-3.3 %'}],
             'c': 'photo', 'src': MK,
             'note': 'four rows (bonedo: "vier Stroboskop-Ringe"); counts by Fourier analysis of the rows in the maker top render: 168 / 174 / 180 / 186 (each peak at least twice its neighbours). '
                     'Count ratios give +7.1 / +3.4 / 0 / -3.2 %. The printed legend says +7.8 for the inner row, which would need 167 dots: recorded, not forced. '
                     'The manual drawing shows three schematic rows of 177 dots (not count-accurate)'},
     slipmat={'dia': 300.75, 'top_h': 15.6, 'thickness': 3.0, 'color': '#1f1f21', 'inner_ring_dia': 295.1,
              'c': 'drw', 'src': P5, 'note': 'felt mat 300.75 mm (drw; 301 in the render); top 15.6 above the top face (p6); thickness est; branded mat (bonedo): the logo is a brand_mark and is not drawn'},
     platter_color='#151517', dot_color='#d4d5d8', chamfer_color='#c8c9cc',
     weight=V('about 1250 g', '3p', BON, 'bonedo: "Mit ca. 1250 g"'), material=V('die-cast aluminium', 'pub', SPEC),
     conf={'pos': 'drw', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 0.4, 'size': 0.6, 'h': 0.6}}, src=P5,
     note='platter edge 331.4 mm from the front elevation (r 165.7) and the render (331); the top view circle of 328.8 is simplified. Gap ring 336.2 (drw)')
ctrl(id='deck.spindle', section='deck', type='spindle', name='Spindle', manual_ref='4.3', x=SPINDLE[0], y=SPINDLE[1], dia=7.2, h=27.3,
     conf={'pos': 'drw', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 0.3, 'h': 0.8}}, src=P6,
     note='dia 7.3 (top view) / 7.1 (front elevation); top 116.3 mm above the desk; pointed tip; bonedo: 1.8 cm above the mat (3p)')
ctrl(id='tonearm.arm', section='tonearm', type='tonearm', name='Tonearm (S-shaped, static balance)', manual_ref='4.15, 6', x=PIVOT[0], y=PIVOT[1],
     dia=120.5, h=48.6, tonearm=tonearm, conf={'pos': 'drw', 'size': 'pub', 'h': 'drw', 'tol_mm': {'pos': 0.5, 'h': 1.5}}, src=P5)
cw_c = (round(PIVOT[0] + 53.6 * REAR_DIR[0], 1), round(PIVOT[1] + 53.6 * REAR_DIR[1], 1))
ctrl(id='tonearm.counterweight', section='tonearm', type='counterweight', name='Counterweight', manual_ref='6.1', x=cw_c[0], y=cw_c[1],
     dia=31.4, h=H_ARM + 15.7, part_of='tonearm.arm', conf={'pos': 'drw', 'size': 'drw', 'h': 'est', 'tol_mm': {'pos': 1.5}}, src=P5)
ctrl(id='tonearm.tracking_force_ring', section='tonearm', type='stylus_pressure_ring', name='Tracking force gauge ring', manual_ref='6.2',
     x=round(PIVOT[0] + 33.1 * REAR_DIR[0], 1), y=round(PIVOT[1] + 33.1 * REAR_DIR[1], 1), dia=33.0, h=H_ARM + 16.5, part_of='tonearm.arm',
     conf={'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 2.0}}, src=P5, note='ring at the front of the counterweight, scale "3.5 0 0.5" visible in the top view (y 56-66)')
ctrl(id='tonearm.headshell', section='tonearm', type='headshell', name='Headshell (AT-HS6) with cartridge (AT-XP3)', manual_ref='6.10',
     x=round(HS_ROOT[0] + 25 * ax[0], 1), y=round(HS_ROOT[1] + 25 * ax[1], 1), w=19.0, d=50.0, h=35.5, rotation_deg=HS_AXIS_DEG, part_of='tonearm.arm',
     conf={'pos': 'drw', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 1.0}}, src=P5)
ctrl(id='tonearm.locking_ring', section='tonearm', type='locking_nut', name='Locking ring', manual_ref='6.9', x=round(HS_ROOT[0] - 8 * ax[0], 1), y=round(HS_ROOT[1] - 8 * ax[1], 1),
     dia=12.0, h=H_ARM + 6.0, part_of='tonearm.arm', conf={'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 1.0}}, src=P5)
ctrl(id='tonearm.height_adjust', section='tonearm', type='arm_height_ring', name='Tonearm height adjustment dial', manual_ref='6.5', x=PIVOT[0], y=PIVOT[1], dia=120.5, h=5.0,
     scale='HEIGHT ADJUST 0 1 2 4 6mm', scale_print='printed on the dial top: 6mm at the upper left, 0 at the lower right next to "HEIGHT ADJUST" (drw); drawn by extra.js', conf={'pos': 'drw', 'size': 'drw', 'h': 'est', 'tol_mm': {'pos': 0.5, 'size': 1.0}}, src=P5)
ctrl(id='tonearm.height_lock', section='tonearm', type='tonearm_lock', name='Tonearm height lock', manual_ref='6.6', x=396.9, y=78.7, dia=10.0, h=14.0, base_z=7.0,
     legend='LOCK', conf={'pos': 'drw', 'size': 'drw', 'h': 'est', 'tol_mm': {'pos': 0.4, 'h': 4}}, src=P5)
ctrl(id='tonearm.anti_skate', section='tonearm', type='tonearm_dial', name='Anti-skate control dial', manual_ref='6.7', x=419.0, y=101.3, dia=18.4, h=13.0, base_z=7.0,
     legend='ANTI-SKATING, 0-7 scale on the dial top', range=V('0 - 4 g', 'pub', SPEC),
     conf={'pos': 'drw', 'size': 'drw', 'h': 'est', 'tol_mm': {'pos': 0.4, 'size': 0.4, 'h': 3}}, src=P5)
ctrl(id='tonearm.lift_lever', section='tonearm', type='cue_lever', name='Tonearm lift control lever', manual_ref='6.8', x=397.1, y=115.0, tip={'x': 400.0, 'y': 138.0}, w=6.1, d=26.0, h=18.0,
     legend='lift up / down symbols printed beside it', conf={'pos': 'drw', 'size': 'drw', 'h': 'est', 'tol_mm': {'pos': 1.5, 'h': 4}}, src=P5)
ctrl(id='tonearm.rest', section='tonearm', type='arm_rest', name='Tonearm rest with clamp', manual_ref='6.4', x=377.0, y=145.6, w=18.5, d=7.0, h=H_ARM + 4.0, rotation_deg=-9.7,
     conf={'pos': 'drw', 'size': 'drw', 'h': 'est', 'tol_mm': {'pos': 1.0}}, src=P7)
ctrl(id='tonearm.lift', section='tonearm', type='arm_lift', name='Tonearm lift (curved bar)', manual_ref='6.3', x=361.0, y=127.0, w=46.0, d=30.0, h=H_ARM - 5.5,
     conf={'pos': 'drw', 'size': 'drw', 'h': 'est', 'tol_mm': {'pos': 1.5}}, src=P7, note='arc r 37 mm about the pivot from 80 to 156 deg (see tonearm.arm_lift); bbox centre given here')
ctrl(id='deck.headshell_receptacle', section='deck', type='headshell_stand', name='Headshell receptacle', manual_ref='4.16', x=317.35, y=27.85, dia=12.5, h=0.6, hole_dia=8.5,
     conf={'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.3}}, src=P5, note='storage for a spare head shell (not included); C-shaped opening 8.5 x 12.5')
ctrl(id='deck.adapter_45', section='deck', type='ep_adaptor', name='45-RPM adapter (in its receptacle)', manual_ref='4.1', x=36.85, y=36.3, dia=39.0, seat_dia=42.5, hole_dia=7.5, h=4.5,
     ridge={'y0': 30.3, 'y1': 33.9}, conf={'pos': 'drw', 'size': 'drw', 'h': 'est', 'tol_mm': {'pos': 0.3, 'size': 0.4, 'h': 1.5}}, src=P5,
     note='silver disc 39.0 in a 42.5 receptacle; a grip ridge across it (lines at y 30.3 and 33.9)')
ctrl(id='deck.power', section='deck', type='power_switch_knob', name='Power dial', manual_ref='4.6', x=27.15, y=279.85, dia=27.9, top_dia=25.6, h=21.8,
     knurl_dia=30.5, base_dia=33.0, legend='off / on (arc arrow) / Power printed on the top',
     conf={'pos': 'drw', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 0.3, 'size': 0.4, 'h': 0.6}}, src=P5,
     note='knurled (sawtooth) edge 30.5, body 27.9, top 25.6 (drw); top 110.7 mm above the desk (p6). Rotary; the stroboscopic light sits under it (manual p4)')
ctrl(id='deck.strobe_light', section='deck', type='strobe_light', name='Stroboscopic light (under the power dial)', manual_ref='4.2', x=43.0, y=272.0, w=4.0, d=18.0, h=5.0,
     arc={'centre': [27.15, 279.85], 'r': 16.0, 'from_deg': -60, 'to_deg': 10}, light='#3c6cff',
     second_glow={'x': 251.9, 'y': 313.6, 'c': 'photo', 'src': MK + ', ' + GC, 'note': 'both maker top renders show a second blue glow on the platter edge next to the target light; its source is not stated (probably the target light LED); drawn as seen'},
     conf={'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 2.0}}, src=MK, note='blue glow from the base of the power dial toward the platter in the maker renders; lights with the speed selector (manual p10)')
ctrl(id='deck.start_stop', section='deck', type='button', name='START/STOP button', manual_ref='4.7', x=29.45, y=323.7, dia=29.5, h=5.2, hole_dia=35.5,
     style='unlit dome', legend='START over a rule over STOP', cap_color='#141416',
     conf={'pos': 'drw', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 0.3, 'size': 0.4, 'h': 0.6}}, src=P5,
     note='round dome key 29.5 in a 35.5 bezel ring; legend START over a line over STOP (y 320.5-326.9) drawn by extra.js')
ctrl(id='deck.speed_33', section='deck', type='button', name='Platter speed button 33', manual_ref='4.8', x=73.45, y=335.6, w=21.7, d=6.2, h=2.6, corner_r=0.8,
     style='unlit', cap_text='33', led={'x0': 78.8, 'x1': 82.8, 'y0': 334.9, 'y1': 336.4, 'lit': True}, light='#3c6cff',
     conf={'pos': 'drw', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 0.3, 'size': 0.3, 'h': 0.6}}, src=P5,
     note='both keys share one bezel x 61.1-109.6, y 331.0-340.2; 78 rpm = both pressed ("78" bracket); 33 LED lit blue in the maker render')
ctrl(id='deck.speed_45', section='deck', type='button', name='Platter speed button 45', manual_ref='4.8', x=97.2, y=335.6, w=21.8, d=6.2, h=2.6, corner_r=0.8,
     style='unlit', cap_text='45', led={'x0': 102.4, 'x1': 106.4, 'y0': 334.9, 'y1': 336.4, 'lit': False}, light='#3c6cff',
     conf={'pos': 'drw', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 0.3, 'size': 0.3}}, src=P5)
ctrl(id='deck.target_light', section='deck', type='target_light', name='Stylus target light', manual_ref='4.9', x=260.05, y=334.05, dia=11.1, h=1.0, h_up=28.7,
     light='#f4f4ff', conf={'pos': 'drw', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 0.3, 'size': 0.3, 'h': 0.8}}, src=P5,
     note='push to raise; raised it stands 28.7 mm above the top (p6 front elevation, x 254.7-265.5); the maker render shows it retracted with a blue-tinted lens. Model: retracted (?light=up raises it)')
ctrl(id='deck.target_light_post', section='deck', type='post', name='Round part beside the target light (function not stated)', x=274.0, y=334.05, dia=10.0, h=5.0, ring_dia=12.0, inner_dia=5.5,
     conf={'pos': 'drw', 'size': 'drw', 'h': 'est', 'tol_mm': {'pos': 0.3}}, src=P5, note='rings 12.0 / 10.0 and a 5.5 centre in the same pill bezel as the light (x 252.5-281.2, y 326.9-341.2); the manual does not name it')
ctrl(id='pitch.reverse', section='pitch', type='button', name='Reverse control button', manual_ref='4.14', x=414.0, y=180.05, dia=12.8, h=2.5, hole_dia=18.0, style='unlit lit_white',
     sublabel='REVERSE', sublabel_gap_mm=1.2, legend_mm=2.3, light='#dfe6ff',
     conf={'pos': 'drw', 'size': 'drw', 'h': 'est', 'tol_mm': {'pos': 0.3, 'size': 0.3, 'h': 1.5}}, src=P5, note='illuminates while reverse is on (manual p10); grey-white cap in the render')
ctrl(id='pitch.fader', section='pitch', type='pitch_fader', name='Pitch adjust slide control', manual_ref='4.13', x=414.05, y=257.8, base_z=0.0,
     slot={'x': 414.05, 'y0': 202.5, 'y1': 313.2, 'w': 2.9}, travel_mm=V(99.8, 'drw', P5, 'printed scale ends y 207.9-307.7; slot 110.7 mm'),
     cap={'w': 16.3, 'd': 19.8, 'h': 8.9, 'color': '#141416', 'line': True, 'line_color': '#e8e8ea', 'shape': 'flat_ridge'},
     escutcheon={'rect': [402.4, 194.5, 425.7, 321.2], 'inner': [404.3, 196.3, 423.9, 319.3], 'h': 0.8, 'recess_mm': 2.0, 'color': '#1a1b1e'},
     mechanism='slide with centre detent; quartz lock active at the detent (manual p4)', range=V('+-8 %, +-16 %, +-24 %', 'pub', SPEC),
     conf={'pos': 'drw', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 0.3, 'size': 0.3, 'h': 0.8}}, src=P5,
     note='cap at the centre detent (y 257.8); "-" at the rear end, "+" at the front; the fader sits in a recessed well (bonedo: "in die Oberflaeche abgesenkt", 3p)')
ctrl(id='pitch.indicator', section='pitch', type='led', name='Pitch selection indicator', manual_ref='4.12', x=391.55, y=257.85, w=5.9, d=2.5, h=0.3, light='#3c6cff', lit=True,
     conf={'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.3}}, src=P5, note='"shows blue for standard or locked RPM setting" (manual p4); lit in the maker render')
ctrl(id='pitch.quartz', section='pitch', type='button', name='Quartz button', manual_ref='4.10', x=379.05, y=302.7, dia=11.5, h=2.5, hole_dia=18.0, style='unlit',
     sublabel='QUARTZ', sublabel_gap_mm=1.2, legend_mm=2.3,
     conf={'pos': 'drw', 'size': 'drw', 'h': 'est', 'tol_mm': {'pos': 0.3, 'size': 0.3, 'h': 1.5}}, src=P5, note='rings 18.0 / 13.5, cap 11.5 (drw)')
ctrl(id='pitch.range_8', section='pitch', type='button', name='Tempo range button +-8 %', manual_ref='4.11', x=402.05, y=335.6, w=21.7, d=6.2, h=2.6, corner_r=0.8,
     style='unlit', cap_text='±8', led={'x0': 407.4, 'x1': 411.4, 'y0': 334.9, 'y1': 336.4, 'lit': True}, light='#3c6cff',
     conf={'pos': 'drw', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 0.3, 'size': 0.3}}, src=P5,
     note='keys share one bezel x 389.7-438.2, y 331.0-340.2; +-24 % = both pressed ("±24%" bracket); +-8 LED lit blue in the render')
ctrl(id='pitch.range_16', section='pitch', type='button', name='Tempo range button +-16 %', manual_ref='4.11', x=425.85, y=335.6, w=21.7, d=6.2, h=2.6, corner_r=0.8,
     style='unlit', cap_text='±16', led={'x0': 431.0, 'x1': 435.0, 'y0': 334.9, 'y1': 336.4, 'lit': False}, light='#3c6cff',
     conf={'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.3, 'size': 0.3}}, src=P5)

# ---------------- top prints ----------------
LG = '#e4e5e8'; DIM = '#c9cbcf'
PR = []
PR.append({'id': 'platter.gap', 'kind': 'recess_ring', 'centre': list(SPINDLE), 'r0': 165.9, 'r1': 168.1, 'color': '#050506', 'note': 'gap circle 336.18 (drw); render 336.6'})
PR.append({'id': 'deck.speed_bezel', 'kind': 'printed_box', 'rect': [61.1, 331.0, 109.6, 340.2], 'r': 1.0, 'color': '#0b0b0c', 'note': 'raised 1.1 mm (drw); drawn raised by extra.js'})
PR.append({'id': 'pitch.range_bezel', 'kind': 'printed_box', 'rect': [389.7, 331.0, 438.2, 340.2], 'r': 1.0, 'color': '#0b0b0c'})
PR.append({'id': 'deck.target_light_bezel', 'kind': 'printed_box', 'rect': [252.5, 326.9, 281.2, 341.2], 'r': 7.1, 'color': '#0b0b0c'})
# strobe legend (diagonal row of dots, labels rotated 45 deg)
for tx, (dx, dy), (lx0, ly0, lx1, ly1), dd in [('+7.8', (51.9, 294.1), (53.4, 295.6, 57.6, 299.8), 1.8), ('+3.3', (49.1, 296.9), (50.6, 298.4, 54.8, 302.6), 1.8),
                                                ('0', (46.35, 299.65), (47.6, 300.9, 49.2, 302.5), 2.8), ('−3.3', (43.35, 302.6), (44.6, 303.9, 49.0, 308.3), 1.8)]:
    key = tx.replace('+', 'p').replace('−', 'm').replace('.', '_')
    PR.append({'id': 'deck.strobe_dot_%s' % key, 'kind': 'printed_box', 'rect': [round(dx - dd / 2, 2), round(dy - dd / 2, 2), round(dx + dd / 2, 2), round(dy + dd / 2, 2)], 'r': dd / 2, 'color': LG})
    cx, cy = (lx0 + lx1) / 2, (ly0 + ly1) / 2; L = 1.05 * len(tx)
    PR.append({'id': 'deck.strobe_lbl_%s' % key, 'kind': 'printed_text', 'rect': [round(cx - L / 2 - 0.4, 2), round(cy - 1.0, 2), round(cx + L / 2 + 0.4, 2), round(cy + 1.0, 2)],
               'text': tx, 'text_size': 1.6, 'rot_deg': 45, 'color': LG})
PR.append({'id': 'deck.strobe_pct', 'kind': 'printed_text', 'rect': [53.9, 304.1, 55.9, 306.5], 'text': '%', 'text_size': 2.0, 'rot_deg': 45, 'color': LG})
PR.append({'id': 'deck.strobe_bracket', 'kind': 'printed_line', 'rect': [47.1, 304.75, 61.5, 305.05], 'rot_deg': -45, 'color': LG,
           'note': 'bracket parallel to the dot row, ends at (59.4, 299.8) and (49.2, 310.0) with short legs toward the labels (legs not drawn)'})
# 78 and +-24 % brackets
PR.append({'id': 'deck.speed_78', 'kind': 'printed_text', 'rect': [82.8, 324.0, 87.6, 327.3], 'text': '78', 'text_size': 2.9, 'color': LG})
for i, r in enumerate([[73.25, 325.45, 82.4, 325.75], [88.0, 325.45, 97.45, 325.75], [73.25, 325.45, 73.55, 330.4], [97.15, 325.45, 97.45, 330.4]]):
    PR.append({'id': 'deck.speed_78_bracket_%d' % i, 'kind': 'printed_line', 'rect': r, 'color': LG})
PR.append({'id': 'pitch.range_24', 'kind': 'printed_text', 'rect': [408.5, 325.4, 419.5, 328.4], 'text': '±24%', 'text_size': 2.5, 'color': LG})
for i, r in enumerate([[402.0, 326.8, 408.0, 327.05], [420.0, 326.8, 426.0, 327.05], [402.0, 326.8, 402.25, 331.0], [425.75, 326.8, 426.0, 331.0]]):
    PR.append({'id': 'pitch.range_24_bracket_%d' % i, 'kind': 'printed_line', 'rect': r, 'color': LG})
# START/STOP legend is on the cap (extra.js); REVERSE / QUARTZ are sublabels
PR.append({'id': 'deck.start_stop_legend', 'kind': 'printed_text', 'rect': [23.4, 320.5, 35.4, 326.9], 'text': ['START', 'STOP'], 'text_size': 2.3, 'color': LG, 'on_cap': True,
           'note': 'on the cap; a rule between the words (y 323.5-323.9); drawn by extra.js on the dome'})
# pitch scale
PR.append({'id': 'pitch.scale_long', 'kind': 'printed_lines', 'x': [395.5, 404.3], 'y_list': [round(207.9 + 10 * i, 2) for i in range(11)], 'line_mm': 0.6, 'color': LG})
PR.append({'id': 'pitch.scale_short', 'kind': 'printed_lines', 'x': [398.0, 404.3], 'y_list': [round(212.9 + 10 * i, 2) for i in range(10)], 'line_mm': 0.45, 'color': DIM})
PR.append({'id': 'pitch.minus_ring', 'kind': 'printed_arc', 'centre': [393.4, 207.95], 'r': 2.15, 'from_deg': 0, 'to_deg': 360, 'line_mm': 0.35, 'color': LG, 'note': 'minus in a circle at the rear end of the scale'})
PR.append({'id': 'pitch.minus_bar', 'kind': 'printed_line', 'rect': [392.2, 207.8, 394.6, 208.1], 'color': LG})
PR.append({'id': 'pitch.plus_ring', 'kind': 'printed_arc', 'centre': [393.4, 307.75], 'r': 2.15, 'from_deg': 0, 'to_deg': 360, 'line_mm': 0.35, 'color': LG, 'note': 'plus in a circle at the front end'})
PR.append({'id': 'pitch.plus_bar_h', 'kind': 'printed_line', 'rect': [392.2, 307.6, 394.6, 307.9], 'color': LG})
PR.append({'id': 'pitch.plus_bar_v', 'kind': 'printed_line', 'rect': [393.25, 306.55, 393.55, 308.95], 'color': LG})
# arm base prints (drawn by extra.js on the dial and well)
PR.append({'id': 'tonearm.lift_sym_1', 'kind': 'printed_icon', 'rect': [400.1, 114.3, 402.1, 116.8], 'icon': 'arrow_down', 'color': LG, 'note': 'lift symbols beside the lever (outlined triangles with a bar in the drawing)'})
PR.append({'id': 'tonearm.lift_sym_1_bar', 'kind': 'printed_line', 'rect': [400.1, 117.8, 402.1, 118.3], 'color': LG})
PR.append({'id': 'tonearm.lift_sym_2', 'kind': 'printed_icon', 'rect': [400.1, 121.3, 402.1, 123.8], 'icon': 'arrow_down', 'color': LG})
PR.append({'id': 'tonearm.lift_sym_2_bar', 'kind': 'printed_line', 'rect': [400.1, 123.8, 402.1, 124.3], 'color': LG})
# brand marks (never drawn)
PR.append({'id': 'brand.plate_logo', 'kind': 'brand_mark', 'rect': [303.8, 331.4, 352.2, 340.1], 'note': 'maker symbol and name on the top plate (never drawn)'})
PR.append({'id': 'brand.model_name', 'kind': 'brand_mark', 'rect': [355.8, 334.8, 367.3, 337.9], 'note': 'model name text on the top plate (never drawn)'})
PR.append({'id': 'brand.slipmat_logo', 'kind': 'brand_mark', 'rect': [80.0, 75.0, 280.0, 275.0], 'note': 'branded felt mat (bonedo: "die gebrandete Slipmat"); never drawn'})
PR.append({'id': 'brand.headshell_logo', 'kind': 'brand_mark', 'rect': [330.0, 290.0, 356.0, 325.0], 'note': 'maker symbol on the cartridge / head shell (never drawn)'})

# ---------------- rear panel (p6 rear elevation, vector; unit x, z up from the desk) ----------------
REAR = {
    'size_mm': [W, TOP], 'view': 'seen from behind; x is the unit x (from the left end seen from the front); x_rear_view = 452 - x runs from the viewer\'s left',
    'bay': {'x0': 122.1, 'x1': 330.3, 'z0': 22.2, 'z1': 60.9, 'r_top': 4.0, 'depth_mm': V(12.0, 'est', REARPH), 'c': 'drw', 'src': P6,
            'note': 'one recessed bay with rounded top corners in the lower cabinet; holds the AC plate (left part seen from the front) and the RCA/GND plate'},
    'plates': [{'id': 'rear.ac_plate', 'x0': 129.8, 'x1': 188.2, 'z0': 25.6, 'z1': 58.0, 'c': 'drw', 'src': P6, 'note': 'top est'},
               {'id': 'rear.io_plate', 'x0': 225.6, 'x1': 330.2, 'z0': 24.6, 'z1': 58.0, 'c': 'drw', 'src': P6, 'note': 'top est; channel x 188-225 between the plates'}],
    'hinge_holders': [{'id': 'rear.hinge_holder_l', 'x0': 62.9, 'x1': 109.9, 'flange_x0': 59.5, 'flange_x1': 112.5, 'z0': 44.3, 'z1': 75.9, 'protrude_mm': 14.1,
                       'slot': {'w': 19.6, 'h': 22.8}, 'screws': [{'dx': -16.5, 'z': 57.3}, {'dx': 16.5, 'z': 57.3}, {'dx': -16.5, 'z': 69.8}, {'dx': 16.5, 'z': 69.8}], 'c': 'drw', 'src': P6 + ', ' + P5},
                      {'id': 'rear.hinge_holder_r', 'x0': 342.5, 'x1': 389.6, 'flange_x0': 339.5, 'flange_x1': 392.5, 'z0': 44.3, 'z1': 75.9, 'protrude_mm': 14.1,
                       'slot': {'w': 19.6, 'h': 22.8}, 'screws': [{'dx': -16.5, 'z': 57.3}, {'dx': 16.5, 'z': 57.3}, {'dx': -16.5, 'z': 69.8}, {'dx': 16.5, 'z': 69.8}], 'c': 'drw', 'src': P6 + ', ' + P5}],
    'controls': [
        {'id': 'rear.out_r', 'name': 'Stereo output terminal R (RCA, red, gold-plated)', 'type': 'socket', 'style': 'rca_red', 'manual_ref': '5.3', 'x': 288.0, 'x_rear_view': round(W - 288.0, 1),
         'z': 46.3, 'dia': 12.0, 'insert_dia': 8.3, 'protrude': 9.0, 'label': 'R', 'surface': 'rear', 'conf': {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.4}}, 'src': P6,
         'note': 'rings 12.0 / 10.0 / 8.3 / 6.0, pin 3.3 (drw); gold-plated (bonedo); red = right (manual p5)'},
        {'id': 'rear.out_l', 'name': 'Stereo output terminal L (RCA, white, gold-plated)', 'type': 'socket', 'style': 'rca_white', 'manual_ref': '5.3', 'x': 274.0, 'x_rear_view': round(W - 274.0, 1),
         'z': 46.3, 'dia': 12.0, 'insert_dia': 8.3, 'protrude': 9.0, 'label': 'L', 'surface': 'rear', 'conf': {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.4}}, 'src': P6},
        {'id': 'rear.gnd', 'name': 'Ground (earth) terminal', 'type': 'terminal', 'style': 'ground', 'manual_ref': '5.4', 'x': 253.0, 'x_rear_view': round(W - 253.0, 1),
         'z': 44.4, 'dia': 8.0, 'screw_dia': 8.0, 'protrude': 7.0, 'label': 'GND', 'surface': 'rear', 'conf': {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.4}}, 'src': P6},
        {'id': 'rear.ac_in', 'name': 'AC inlet (IEC, 3-pin)', 'type': 'socket', 'style': 'iec c14', 'manual_ref': '5.5', 'x': 159.0, 'x_rear_view': round(W - 159.0, 1), 'z': 41.8,
         'w': 31.0, 'hgt': 22.5, 'label': 'AC IN ~', 'surface': 'rear', 'conf': {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.4, 'size': 0.6}}, 'src': P6,
         'note': 'rounded outline 31 x 22.5 (drw); 3-pin C14-style inlet in the close-up (photo, ' + AUD_AC + '); bonedo: "Kaltgeraete-Netzanschluss" (3p); fixing screws at x 139 and 179'},
    ],
    'prints': [
        {'id': 'rear.lbl_r', 'kind': 'printed_text', 'x': 288.0, 'z': 37.5, 'text': 'R'},
        {'id': 'rear.lbl_l', 'kind': 'printed_text', 'x': 274.0, 'z': 37.5, 'text': 'L'},
        {'id': 'rear.lbl_gnd', 'kind': 'printed_text', 'x': 253.0, 'z': 36.0, 'text': 'GND'},
        {'id': 'rear.lbl_ac', 'kind': 'printed_text', 'x': 159.0, 'z': 27.5, 'text': 'AC IN ~'},
        {'id': 'rear.screws', 'kind': 'printed_icon', 'icon': 'screw heads', 'points_xz': [[281.0, 53.3], [322.5, 44.4], [139.0, 41.8], [179.0, 41.8]], 'dia': 6.2},
        {'id': 'rear.caution_label', 'kind': 'printed_box', 'x0': 395.0, 'x1': 430.0, 'z0': 50.0, 'z1': 72.0, 'color': '#d8d8d4', 'c': 'photo', 'src': REARPH,
         'note': 'caution label at the unit right end (left seen from behind); size and position est from the 800 px photo; text not reproduced'},
        {'id': 'rear.rating_label', 'kind': 'printed_box', 'x0': 22.0, 'x1': 56.0, 'z0': 50.0, 'z1': 72.0, 'color': '#c9c9c6', 'c': 'photo', 'src': REARPH,
         'note': 'rating label with serial number near the unit left end (right seen from behind); est; text not reproduced'},
    ],
}

# ---------------- body ----------------
FEET = [{'x': 38.45, 'y': 41.6}, {'x': 413.55, 'y': 41.6}, {'x': 38.45, 'y': 315.7}, {'x': 413.55, 'y': 315.7}]
body = {
    'published': {
        'width_mm': V(452.0, 'pub', SPEC), 'depth_mm': V(352.0, 'pub', SPEC),
        'height_mm': V(158.6, 'pub', SPEC, 'desk to the top of the closed dust cover (p15/p6: the 158.6 dimension line ends at the cover top)'),
        'weight_kg': V(10.0, 'pub', SPEC, 'without dust cover'),
        'conflicts': [
            'Height: 158.6 mm (maker, Guitar Center) vs 5.5 in / 139.7 mm (Turntable Lab). 158.6 runs from the desk to the top of the closed dust cover (manual p15 dimension drawing). '
            'Turntable Lab does not say what 139.7 includes; it matches the tallest fixed part without the cover (arm yoke 137.5-138 mm in the p6 front elevation) and is probably the deck without the cover. Both kept.',
            'Wow and flutter: "<0.2 % (WTD) @ 3 kHz (JIS)" (maker page) vs "<0.2 % WRMS (33 RPM) at 3 kHz" (manual p16): same figure, different wording.',
            'Strobe legend: the inner row is printed +7.8 %, but its 168 dots against 180 at 0 % give +7.1 % (167 dots would give +7.8). The render count may be the artist\'s, the legend the maker\'s; kept side by side.',
            'Platter diameter: 331.4 mm in the front elevation and the render; the top-view circle is 328.8 mm (simplified line drawing).',
            'Drawing scale: the p5 top view is 0.27 % anisotropic (452 mm = 267.32 pt across, 352 mm = 208.75 pt deep); x and y are scaled separately; drawn circles stay round in pt.',
        ],
    },
    'measured': {
        'top_face_width_mm': V(452.0, 'pub', SPEC, 'scale reference for the p5 top view and the renders'),
        'top_face_depth_mm': V(352.0, 'pub', SPEC, 'p5 y scale; the maker render gives W/D 1.2816 (352.7), GC 1.2825 (352.4), drawing 1.2806'),
        'top_face_above_desk_mm': V(TOP, 'drw', P6, 'front elevation 88.9, rear elevation 89.4 (scaled so the cover top is 158.6); bonedo: top edge at 9 cm (3p)'),
        'top_plate_band_mm': V(5.6, 'drw', P6, 'a line 5.6 mm (front) / 5.0 mm (rear) below the top: the top plate edge band; slightly rounded at the sides (bonedo)'),
        'upper_shell': {'z0': 43.5, 'z1': TOP, 'wall_lean_mm': 0.9, 'c': 'drw', 'src': P6, 'note': 'full-width cabinet z 43.5-89.0; walls lean in 0.9 mm at top and bottom'},
        'lower_body': {'skirt': {'inset_mm': 5.2, 'z0': 35.3, 'z1': 43.5}, 'corner_pods': {'x0': 6.8, 'x1': 69.1, 'inset_mm': 6.8, 'z0': 28.9, 'z1': 43.5},
                       'belly': {'x0': 71.8, 'x1': 380.0, 'y0': 45.0, 'y1': 307.0, 'z0': 15.8, 'z1': 35.3, 'low_part': {'x0': 71.8, 'x1': 129.0, 'z0': 11.5}},
                       'c': 'drw', 'src': P6, 'note': 'front elevation: inset skirt between the feet down to z 35.3, corner pods over the feet down to 28.9 (x 6.8-69.1 and mirrored), '
                                                       'a belly x 71.8-380 down to 15.6-16.2 (11.4 near x 71-129); belly y extent est from the underside photo'},
        'grips': {'note': 'ribbed finger-grip channels under the left and right ends (bonedo: "geriffelte Griffmulden"); depth est 8 mm', 'c': '3p', 'src': BON, 'photo': GRIP},
        'tallest_part_above_top_mm': V(48.6, 'drw', P6, 'tone arm yoke; spindle tip 27.3; raised target light 28.7'),
        'scale_checks': [
            'p5 vector top view: body outline 267.32 x 208.75 pt; 452 x 352 mm gives 1.69085 / 1.68623 mm/pt (0.27 % anisotropic; the p15 dimension drawing has the same W/D ratio 1.28059 and its 452.0 / 352.0 extension lines span exactly the body outline).',
            'p6 front elevation: 452 mm = 198.723 pt (2.27452 mm/pt); height 158.6 = 69.553 pt (2.28028 mm/pt): the same 0.25 % anisotropy.',
            'Pivot to spindle 214.5 mm (drw) = published effective length 230.5 minus overhang 16 = 214.5.',
            'Platter gap ring 336.18 (drw) vs 336.6 (maker render, gap-centroid circle fit, rms 0.25 px); felt mat 300.75 (drw) vs 301 (render).',
            'Maker top render: body 148.4-1850.6 x 340.3-1668.6 px, 3.766 px/mm, W/D 1.2816 (published 1.2841).',
            'Feet: Hough radius 51 px on the underside photo = 65.7 mm vs 66.0 (drw).',
            'Strobe counts 168 / 174 / 180 / 186: ratios +7.1 / +3.4 / 0 / -3.2 % vs the printed +7.8 / +3.3 / 0 / -3.3.',
        ],
    },
    'silhouette_top': {'shape': 'rounded rectangle', 'corner_radius_mm': V(2.0, 'photo', MK, 'small radius; top edge slightly rounded (bonedo)'),
                       'outline_mm': [[0, 0], [W, 0], [W, D], [0, D]], 'extras': 'two dust-cover hinge holders protrude 14.1 mm behind the rear edge (x 62.9-109.9 and 342.5-389.6, drw p5)'},
    'modules': [],
    'feet': {'count': 4, 'shape': 'height-adjustable round plastic feet with a rubber pad and a domed neck into the corner pod',
             'diameter_mm': V(66.0, 'drw', P6), 'height_mm': V(22.9, 'drw', P6, 'foot body z 0-22.9, dome neck to 28.9'),
             'ring': {'z0': 2.3, 'z1': 22.9, 'dia': 66.0}, 'pad': {'z0': 0.0, 'z1': 2.3, 'dia': 39.5}, 'neck': {'z0': 22.9, 'z1': 28.9, 'dia_bottom': 38.5, 'dia_top': 17.7},
             'centres_mm': FEET, 'conf': {'pos': 'drw', 'tol_mm': {'pos': 3.0}}, 'src': P6,
             'note': 'x 38.45 / 413.55 (drw, front elevation); y 41.6 from the rear and 36.3 from the front from the underside photo with a perspective factor of 1.037 checked on the drawing x (photo, tol 3 mm)',
             'internals': V('adjustable plastic feet, well damped', '3p', BON)},
    'underside': {'finish': 'black plastic, four round feet, belly, label', 'src': UNDER, 'c': 'photo'},
    'side_insets': [{'face': 'rear', 'y0': round(W - 330.3, 1), 'y1': round(W - 122.1, 1), 'z0': 22.2, 'z1': 60.9, 'r_top': 4.0,
                     'holds': ['AC inlet', 'RCA R/L', 'GND'], 'note': 'y0/y1 here are u along the rear face from the viewer\'s left (engine convention for side_insets)'}],
    'top_plate_finish': 'matte black (BK) or silver (SV) plastic top surface (bonedo: "Kunststoffoberflaeche")',
    'dust_cover': {'type': V('hinged, removable; plug-in hinges into two holders on the rear', 'pub', P4, 'hinges plug in, not screwed (bonedo)'),
                   'footprint_mm': V([3.2, 447.6], 'drw', P6, 'x extent in the front elevation; depth est 1.5-350.5'),
                   'height_above_top_mm': V(round(158.6 - TOP, 1), 'drw', P6, 'cover top 158.6 above the desk; flat top, no bubble (bonedo)'),
                   'top_thickness_mm': V(3.9, 'drw', P6, 'inner top line at 154.7'),
                   'finish': 'smoked transparent', 'model': 'off by default; ?cover=1 shows it closed'},
    'engine': {'body_color': '#1c1d20', 'top_color': '#212225', 'face_color': '#1c1d20', 'top_plate_mm': 5.6, 'top_plate_color': '#212225',
               'legend_color': LG, 'legend_dim_color': DIM, 'skip_face_prints': True, 'top_roughness': 0.6, 'body_roughness': 0.72,
               'note': 'colours sampled on the maker top render (top #1e1e1e-#303132 under its light gradient) and Thomann photos; the engine body box is replaced by extra.js'},
}

materials = [
    {'part': 'top surface and cabinet', 'material': V('plastic', '3p', BON, '"Die Kunststoffoberflaeche ... leicht abgerundet"; underside "plastikmaessig"'), 'finish': 'matte black', 'color': '#1c1d20'},
    {'part': 'platter', 'material': V('die-cast aluminium with a thick rubber coating underneath', 'pub', SPEC, 'rubber coating: bonedo (3p)'), 'finish': 'black, bright edge, four rows of bright strobe dots', 'color': '#151517'},
    {'part': 'felt mat', 'material': V('felt', 'pub', P4), 'finish': 'black felt with maker print', 'color': '#1f1f21'},
    {'part': 'tone arm', 'material': V('metal (aluminium est)', 'est'), 'finish': 'black; brushed counterweight body', 'color': '#141416'},
    {'part': 'RCA terminals', 'material': V('gold-plated', '3p', BON), 'finish': 'gold', 'color': '#c9a55a'},
    {'part': 'feet', 'material': V('plastic, damped, height adjustable', '3p', BON), 'finish': 'black', 'color': '#141416'},
    {'part': 'LEDs (speed, tempo range, pitch indicator, strobe light)', 'material': V('LED', 'photo', MK), 'finish': 'blue', 'color': '#3c6cff'},
]

specs = {
    'type': V('3-speed, fully manual operation', 'pub', SPEC), 'motor': V('high-torque DC motor', 'pub', SPEC), 'drive': V('direct drive', 'pub', SPEC),
    'speeds_rpm': V('33-1/3, 45, 78 (78: press 33 and 45 together)', 'pub', SPEC, '78 by both keys: manual p4'),
    'platter': V('die-cast aluminium', 'pub', SPEC), 'starting_torque': V('>2.2 kgf.cm', 'pub', SPEC),
    'wow_flutter': [V('<0.2 % (WTD) @ 3 kHz (JIS)', 'pub', SPEC), V('<0.2 % WRMS (33 RPM) at 3 kHz', 'pub', P16)],
    'sn_ratio': V('>50 dB', 'pub', SPEC), 'output': V('5.5 mV nominal at 1 kHz, 5 cm/sec', 'pub', SPEC),
    'pitch_range': V('+-8 %, +-16 %, +-24 % (24: press both range keys)', 'pub', SPEC), 'quartz_lock': V('yes (button; also at the centre detent)', 'pub', P4),
    'reverse': V('yes', 'pub', P4), 'braking': V('electronic brake', 'pub', P16),
    'tonearm': V('balanced S-shaped, detachable head shell, effective length 230.5 mm, overhang 16 mm, tracking error <3 deg, cartridge 3.5-8.5 g, anti-skate 0-4 g', 'pub', SPEC),
    'cartridge': V('AT-XP3 on AT-HS6 head shell; replacement stylus ATN-XP3', 'pub', SPEC),
    'power': V('115/230 V AC, 60/50 Hz', 'pub', SPEC, 'voltage switch under the platter (bonedo)'), 'power_consumption': V('6 W', 'pub', P16),
    'dimensions': V('452.0 W x 352.0 D x 158.6 H mm', 'pub', SPEC), 'weight': V('10.0 kg without dust cover', 'pub', SPEC),
    'accessories': V('AT-XP3 cartridge, AT-HS6 head shell, RCA cable with ground wire, counterweight, felt mat, dust cover, 45 RPM adapter', 'pub', SPEC),
    'outputs': V('RCA stereo out (phono level), ground terminal', 'pub', P4),
}

io = [
    {'panel': 'rear', 'id': 'rear.out_l', 'type': 'rca_white', 'role': 'stereo out L (phono level)', 'count': 1},
    {'panel': 'rear', 'id': 'rear.out_r', 'type': 'rca_red', 'role': 'stereo out R (phono level)', 'count': 1},
    {'panel': 'rear', 'id': 'rear.gnd', 'type': 'ground_screw', 'role': 'ground (earth) terminal', 'count': 1},
    {'panel': 'rear', 'id': 'rear.ac_in', 'type': 'iec', 'role': 'AC inlet', 'count': 1},
    {'panel': 'rear', 'id': 'rear.hinge_holder_l', 'type': 'mount', 'role': 'dust cover hinge holder', 'count': 2},
]

internals = {
    'known': [
        'Voltage selector 115/230 V under the platter (bonedo, 3p).',
        'Platter: die-cast aluminium with a thick rubber coating underneath, about 1250 g (bonedo, 3p).',
        'Drive: probably a Hanpin OEM direct-drive motor unit - bonedo writes "wahrscheinlich" (probably): a guess, not a fact.',
        'Owner modification blog (blekenbleu) shows the feet, springs and foam under the chassis of this family (photos in raw/internals/, partly the AT-LP140BX).',
        'No service manual, parts list or FCC internal photos published (raw/NOT-FOUND.md).',
    ],
    'src': [BON, 'raw/pages/blekenbleu_owner_blog.txt'],
}

models_3d = {'exact': None, 'nearest': [], 'searched': ['recorded in raw/NOT-FOUND.md (Sketchfab, GrabCAD, Thingiverse, CGTrader, TurboSquid); nothing downloaded or imported (rule)'],
             'note': 'never import, convert or trace a downloaded 3D model; the model is built from the measurements here'}

identity = {
    'brand': 'Audio-Technica', 'model': 'AT-LP140XP', 'maker': 'Audio-Technica Corporation', 'category': 'turntable',
    'decks': 1, 'mixer_channels': 0,
    'year_released': V(2019, 'pub', 'raw/pages/at_us_product_page_visible.txt', 'batch entry; manual and QSG dated 2019-04-13'),
    'naming': 'Show as "in the style of a direct-drive DJ turntable"; never as the maker\'s or as affiliated.',
    'variants': [
        {'model': 'AT-LP140XP-BK', 'note': 'black finish (modelled)'},
        {'model': 'AT-LP140XP-SV', 'note': 'silver finish; same body, controls and specs; differs only in finish (maker pages; silver photos from Andertons, Gear4music, Richer Sounds and the bonedo test unit)'},
    ],
    'look_modelled': 'black (BK) unit, powered on as in the maker renders: strobe light, 33 LED, +-8 LED and pitch indicator lit blue; target light retracted; dust cover off',
}

coordinate_system = {
    'units': 'mm',
    'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ',
    'rear_panel': 'x as on top (x_rear_view = 452 - x from the viewer\'s left when seen from behind), z up from the desk',
    'heights': 'h is height above the top face; the top face is 89.0 mm above the desk (feet at factory height)',
    'note': 'front face plain; ends plain above ribbed finger grips; all I/O in the rear bay',
}

confidence_tags = {'pub': 'stated by the maker', '3p': 'stated by a third party (saved page text in raw/pages)',
                   'drw': 'measured on the maker\'s vector drawings in the user manual (p5 top view, p6 front and rear elevations, p7 tone arm), scaled by the published 452 x 352 mm and 158.6 mm',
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
                  'notes': 'manual p5 (top), p6 (front and rear elevations), p7 (tone arm) and p15 (dimension drawing) are vector: all positions measured from the paths with PyMuPDF (tools/p5_region.py)'})

gaps = [
    'No side elevation anywhere: heights of the keys, dials and arm parts come from the p6 front/rear elevations; side-profile details (grip channel depth, belly depth) are est.',
    'Underside: one perspective photo (Thomann); feet y positions tol 3 mm; belly y extent est.',
    'Rear bay depth, plate tops and label sizes are est; the AC inlet type is from close-up photos (3-pin C14 style).',
    'The round part beside the target light is not named in the manual.',
    'Strobe: the inner row legend (+7.8) and its dot count (168, +7.1 %) disagree; the counts come from the maker render (no real top photo sharp enough).',
    'Tone arm: offset angle not published (21 deg measured); counterweight, yoke and turret heights est apart from the yoke top.',
    'Dust cover depth and hinge shape est; the model shows the cover closed only (?cover=1).',
]

top_panel = {'size_mm': [W, D], 'controls': C, 'panels_and_prints': PR,
             'print_source': 'measured on the manual p5 vector top view (glyph and line paths) at 1.69085 x 1.68623 mm/pt; colours and lit states from the maker top render; no maker image is used in the model'}

d = {
    'schema_version': '1.1', 'id': 'audio-technica-at-lp140xp', 'generated': datetime.date.today().isoformat(),
    'identity': identity, 'coordinate_system': coordinate_system, 'confidence_tags': confidence_tags,
    'body': body, 'materials': materials, 'specs': specs, 'io': io,
    'top_panel': top_panel,
    'left_panel': {'size_mm': [D, TOP], 'controls': [], 'prints': [], 'note': 'plain end; ribbed finger-grip channel underneath (bonedo photo 16)'},
    'right_panel': {'size_mm': [D, TOP], 'controls': [], 'prints': [], 'note': 'plain end; ribbed finger-grip channel underneath'},
    'front_panel': {'size_mm': [W, TOP], 'controls': [], 'prints': [], 'note': 'plain (no print on the front face; bonedo photo 17)'},
    'rear_panel': REAR,
    'internals': internals, 'models_3d': models_3d,
    'reference_files': ref_files, 'reference_links': ref_links, 'gaps': gaps,
}
json.dump(d, open(os.path.join(HERE, 'dossier.json'), 'w'), indent=1, ensure_ascii=False)
print('controls', len(C), 'prints', len(PR), 'rear', len(REAR['controls']), 'pv_sp', round(pv_sp, 2), 'stylus', STYLUS, 't', round(t, 2), 'line', round(line_deg, 2), 'offset', round(offset_deg, 2))
print('files', len(ref_files), 'links', len(ref_links))
