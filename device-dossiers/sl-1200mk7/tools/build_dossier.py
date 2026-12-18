"""Build dossier.json for sl-1200mk7 from the measurements in this script (all measured by our own scripts in tools/).
usage: python3 -I tools/build_dossier.py  (run from the device folder)"""
import json, math, os, datetime

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GC = 'raw/photos-retailer/perfectcircuit_Technics_SL-1200MK7Black_01.jpg'   # maker black top render (orthographic), Perfect Circuit copy, 2.2440 px/mm, top face from px (166.5, 105.5).
# First measured on the Guitar Center copy (2000 px, 4.3861 px/mm), removed 2026-12-18 as fetched past a block; re-checked on this copy.
SIL = 'raw/photos-official/stereonet_direct_drive_turntable_system_sl_1200mk7s_03__large_full.jpg'  # silver top render, 2.3322 px/mm
GC_FRONT = 'raw/photos-retailer/perfectcircuit_Technics_SL-1200MK7Black_04.jpg'   # maker front elevation, Perfect Circuit copy (the Guitar Center copy was removed)
MAN = 'raw/manuals/SL1200MK7_TQBM0410_ENG_FRE.pdf'
P8 = MAN + '#page=8'
P23 = MAN + '#page=23'
SPEC = 'raw/manuals/SL1200MK7_Specifications_US_1.pdf'
REAR_PHOTO = 'raw/photos-other/bonedo_10_Technics_SL-1210_MK7_Anschlussmulde.jpg'
ARM_PHOTO = 'raw/photos-other/bonedo_08_Technics_SL-1210_MK7_Tonarmbasis.jpg'
FOOT_PHOTO = 'raw/photos-other/bonedo_05_Technics_SL-1210_MK7_Fuss.jpg'

W, D = 453.0, 353.0
TOP = 86.6          # top face above desk (drw: rear elevation p8 scaled to the published width)
MMPT = 453 / 306.55  # mm per pt on the p8 rear elevation


def V(v, c, src=None, note=None):
    o = {'v': v, 'c': c, 'src': src}
    if note: o['note'] = note
    return o


def rear_x(xpt): return round(W - (xpt - 111.08) * MMPT, 1)   # rear view is mirrored
def rear_z(ypt): return round((636.37 - ypt) * MMPT, 1)


# ---------------- tonearm geometry (shared parameters, drawn by model/extra.js) ----------------
PIVOT = (377.5, 89.0)
SPINDLE = (179.2, 174.9)
HS_AXIS_DEG = -30.55          # headshell axis, degrees from +y (toward the DJ), negative = toward -x
ax = (math.sin(math.radians(HS_AXIS_DEG)), math.cos(math.radians(HS_AXIS_DEG)))
HS_ROOT = (369.5, 271.5)      # where the headshell plate leaves the locking nut (photo)
STYLUS = (round(HS_ROOT[0] + 52 * ax[0], 1), round(HS_ROOT[1] + 52 * ax[1], 1))
eff = math.hypot(STYLUS[0] - PIVOT[0], STYLUS[1] - PIVOT[1])
pv_sp = math.hypot(SPINDLE[0] - PIVOT[0], SPINDLE[1] - PIVOT[1])
line_deg = math.degrees(math.atan2(STYLUS[0] - PIVOT[0], STYLUS[1] - PIVOT[1]))
TUBE_END = (round(HS_ROOT[0] - 12 * ax[0], 1), round(HS_ROOT[1] - 12 * ax[1], 1))
TUBE_PATH = [list(PIVOT), [377.6, 125.0], [380.0, 160.0], [381.6, 195.0], [380.6, 222.0], [378.2, 245.0], list(TUBE_END)]
REAR_DIR = (0.046, -0.999)    # rear stub direction at rest: counterweight centre x 379.6 in the rear elevation (drw)

tonearm = {
    'kind': V('static-balance universal S-shaped tonearm with detachable head shell (4-pin, 1.2 mm), gimbal suspension', 'pub', SPEC,
              'maker sheet: "Universal Static Balance"; manual: "Static Balance"; gimbal from the photos'),
    'pivot': {'x': PIVOT[0], 'y': PIVOT[1], 'c': 'photo', 'src': GC,
              'note': 'centre of the concentric arm-base circles (72, 81.8, 111, ~120 mm) in both maker top renders; the rear elevation puts the arm-height ring centre at x 377.0 (drw)'},
    'effective_length_mm': V(230, 'pub', P23), 'overhang_mm': V(15, 'pub', P23), 'offset_angle_deg': V(22, 'pub', P23),
    'pivot_to_spindle_mm': {'measured': round(pv_sp, 1), 'published_derived': 215.0, 'c': 'photo', 'src': GC,
                            'note': 'effective length 230 minus overhang 15 = 215 mm; the measured pivot gives %.1f mm (+0.5%%)' % pv_sp},
    'rest_stylus': {'x': STYLUS[0], 'y': STYLUS[1], 'c': 'photo', 'src': GC,
                    'note': 'stylus point under the head shell at rest; %.1f mm from the pivot (published effective length 230)' % eff},
    'pivot_to_stylus_line_deg': round(line_deg, 2),
    'headshell_axis_deg': {'v': HS_AXIS_DEG, 'c': 'photo', 'src': GC, 'note': 'degrees from +y (toward the DJ); = pivot-stylus line %.2f deg minus the published 22 deg offset' % line_deg},
    'arm_axis_h_mm': V(33.4, 'drw', P8, 'counterweight axis 120.0 mm above the desk in the rear elevation, minus the 86.6 mm top face'),
    'top_h_mm': V(52.5, 'drw', P8, 'highest point of the arm (gimbal yoke) above the top face'),
    'tube_dia_mm': V(8.5, 'photo', GC, 'tube width in the top render; 8.0-9.0'),
    'tube_path_rest_xy': {'points': TUBE_PATH, 'c': 'photo', 'src': GC,
                          'note': 'centre line of the S tube at rest from the pivot to the locking nut, deck mm. The render draws the rear half of the tube about 5-7 mm further right; we keep the tube over the pivot (see conflicts)'},
    'rear_stub': {'dir_xy': list(REAR_DIR), 'length_mm': 72.0, 'dia_mm': 10.0, 'c': 'est', 'note': 'direction from the rear elevation (counterweight centre x 379.6 at rest); length from the top render'},
    'counterweight': {'centre_behind_pivot_mm': V(45.5, 'photo', GC, 'counterweight body y 25..62 at rest'),
                      'dia_mm': V(31.6, 'drw', P8, 'end circle in the rear elevation; 30.0 in the top render'),
                      'length_mm': V(37.0, 'photo', GC), 'end_cap': {'dia_mm': 26.0, 'len_mm': 8.0, 'c': 'photo', 'src': GC},
                      'pressure_ring': {'dia_mm': 34.0, 'len_mm': 5.0, 'scale': '0-4 g direct reading (manual), printed 0..3.5 and 0.5 steps visible', 'c': 'photo', 'src': ARM_PHOTO},
                      'finish': 'black anodised, knurled stylus-pressure ring with white numerals'},
    'gimbal_yoke': {'len_mm': 55.0, 'w_mm': 11.0, 'bottom_h_mm': 28.0, 'yaw_deg': 36.0, 'top_h_mm': 52.5, 'centre_offset_xy': [-2.9, -10.0], 'screws_local_x': [5.6, -18.0], 'c': 'photo', 'src': GC,
                    'note': 'black bearing block the tube passes through: a 55 x 11 mm bar at about 36 deg in the top render (centre 2.9 mm left and 10 mm behind the tube crossing), a tall block from the turret top to 52.5 mm in the rear elevation; screws on top'},
    'turret': {'dia_mm': 42.0, 'h_mm': 28.0, 'c': 'est', 'src': ARM_PHOTO, 'note': 'dark column under the yoke; D-shaped platform carries the lock, cue lever and anti-skating dial'},
    'base_well': {'dia_mm': V(120.0, 'photo', GC, '118-123 in the top render'), 'depth_mm': V(3.0, 'est'), 'rings_dia_mm': [72.0, 81.8, 111.0]},
    'height_ring': {'dia_mm': V(81.8, 'drw', P8), 'h_mm': V(6.0, 'est'), 'scale': '0 1 2 3 4 5 6 mm (printed on the ring)', 'range_mm': V('0 - 6', 'pub', P23)},
    'headshell': {'root_xy': list(HS_ROOT), 'plate_len_mm': 52.0, 'plate_w_mm': 19.0, 'plate_t_mm': 2.5, 'nut_dia_mm': 11.0, 'nut_len_mm': 12.0,
                  'finger_lift_len_mm': 20.0, 'weight_g': V(7.6, 'pub', P23), 'c': 'photo', 'src': GC,
                  'note': 'black head shell with two cartridge slots and three round lightening holes; sold without a cartridge'},
    'arm_rest': {'x': 378.2, 'y': 135.5, 'h_mm': 29.0, 'c': 'photo', 'src': GC, 'note': 'post with a cradle and the hinged arm clamp; x set under our tube (render shows the clamp body at x 377-392)'},
    'arm_lift': {'x': 365.0, 'y': 112.0, 'dia_mm': 9.0, 'h_mm': 22.0, 'c': 'photo', 'src': GC, 'note': 'cue platform with its height screw (factory 8-13 mm lift, manual p17)'},
    'reusable_note': 'model/extra.js draws the arm from these parameters only (pivot, rest stylus, offset, heights, tube path, parts); another turntable can reuse it by giving its own values.',
}

# ---------------- top controls ----------------
C = []


def ctrl(**k):
    k.setdefault('surface', 'top'); C.append(k); return k


ctrl(id='deck.platter', section='deck', type='turntable_platter', name='Turntable platter', manual_ref='10', x=SPINDLE[0], y=SPINDLE[1],
     dia=332.0, h=11.85,
     rim={'bottom_r': 166.6, 'bottom_h': 0.86, 'cone_top_r': 153.5, 'cone_top_h': 8.9, 'chamfer_top_r': 151.7, 'top_h': 11.0,
          'c': 'drw', 'src': P8, 'note': 'rear elevation: bottom edge r 166.6 (published dia 332), conical dot band 28-39 deg, bright diamond-cut chamfer to the top edge r 151.7'},
     strobe={'rows': [{'r_top_view': 154.9, 'count': 171, 'dot_mm': 1.6, 'reads': '+6.4 %'},
                      {'r_top_view': 157.4, 'count': 176, 'dot_mm': 1.6, 'reads': '+3.3 %'},
                      {'r_top_view': 160.4, 'count': 182, 'dot_mm': 3.2, 'reads': '0 %'},
                      {'r_top_view': 163.4, 'count': 188, 'dot_mm': 1.6, 'reads': '-3.3 %'}],
             'c': 'photo', 'src': GC, 'note': 'counts by Fourier analysis of the dot rows in both maker top renders (same counts; 171/176/182/188 again on the Perfect Circuit copy of the black one); their ratios match the printed legend +6.4 / +3.3 / 0 / -3.3 %; manual p20: four rows of strobe mirrors'},
     slipmat={'dia': 302.0, 'top_h': 11.85, 'thickness': 2.0, 'color': '#26272a', 'ring_r': 143.8, 'ring_color': '#55575c',
              'c': 'photo', 'src': GC, 'note': 'felt slipmat with a printed grey ring; the large maker logo on the mat is a brand_mark and is not drawn'},
     platter_color='#121214', dot_color='#d9dadd', chamfer_color='#c4c5c8',
     weight=V('about 1.8 kg including slipmat and slip sheet', 'pub', P23), material=V('aluminium die-cast', 'pub', P23),
     conf={'pos': 'photo', 'size': 'pub', 'h': 'drw', 'tol_mm': {'pos': 0.6, 'size': 0.5, 'h': 0.8}}, src=GC)
ctrl(id='deck.spindle', section='deck', type='spindle', name='Center spindle', manual_ref='10', x=SPINDLE[0], y=SPINDLE[1], dia=7.2, h=22.4,
     conf={'pos': 'photo', 'size': 'est', 'h': 'drw', 'tol_mm': {'pos': 0.6, 'h': 1.5}}, src=P8, note='height above the top face from the rear elevation (approx.); 7.2 mm standard spindle (est)')
ctrl(id='tonearm.arm', section='tonearm', type='tonearm', name='Tone arm (S-shaped, static balance)', manual_ref='9, 11', x=PIVOT[0], y=PIVOT[1],
     dia=120.0, h=52.5, tonearm=tonearm, conf={'pos': 'photo', 'size': 'pub', 'h': 'drw', 'tol_mm': {'pos': 1.5, 'h': 1.5}}, src=GC)
cw_c = (round(PIVOT[0] + 45.5 * REAR_DIR[0], 1), round(PIVOT[1] + 45.5 * REAR_DIR[1], 1))
ctrl(id='tonearm.balance_weight', section='tonearm', type='counterweight', name='Balance weight (counterweight)', manual_ref='11', x=cw_c[0], y=cw_c[1],
     dia=31.6, h=49.2, part_of='tonearm.arm', conf={'pos': 'photo', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 3.0}}, src=P8,
     note='turns on the rear stub to balance the arm; position along the rear stub axis (render shows it at x 386.3)')
ctrl(id='tonearm.stylus_pressure', section='tonearm', type='stylus_pressure_ring', name='Stylus pressure control', manual_ref='14',
     x=round(PIVOT[0] + 27.0 * REAR_DIR[0], 1), y=round(PIVOT[1] + 27.0 * REAR_DIR[1], 1), dia=34.0, h=50.4, part_of='tonearm.arm',
     conf={'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 3.0}}, src=GC, note='knurled ring at the front of the balance weight, 0-4 g direct reading')
ctrl(id='tonearm.headshell', section='tonearm', type='headshell', name='Head shell', manual_ref='9', x=round(HS_ROOT[0] + 26 * ax[0], 1), y=round(HS_ROOT[1] + 26 * ax[1], 1),
     w=19.0, d=52.0, h=35.0, rotation_deg=HS_AXIS_DEG, part_of='tonearm.arm', conf={'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 2.0}}, src=GC)
ctrl(id='tonearm.locking_nut', section='tonearm', type='locking_nut', name='Locking nut (head shell)', manual_ref='9', x=round(HS_ROOT[0] - 6 * ax[0], 1), y=round(HS_ROOT[1] - 6 * ax[1], 1),
     dia=11.0, h=39.0, part_of='tonearm.arm', conf={'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 2.0}}, src=GC)
ctrl(id='tonearm.height_ring', section='tonearm', type='arm_height_ring', name='Arm-height control ring', manual_ref='16', x=PIVOT[0], y=PIVOT[1], dia=81.8, h=6.0,
     scale='0-6 mm', conf={'pos': 'photo', 'size': 'drw', 'h': 'est', 'tol_mm': {'pos': 0.8, 'size': 0.6}}, src=P8)
ctrl(id='tonearm.anti_skating', section='tonearm', type='tonearm_dial', name='Anti-skating control', manual_ref='15', x=420.4, y=92.9, dia=22.0, h=13.0, base_z=6.0,
     legend='ANTI-SKATING, 0 1 2 3 scale on the dial', conf={'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.8, 'size': 0.8, 'h': 3}}, src=GC)
ctrl(id='tonearm.arm_lock', section='tonearm', type='tonearm_lock', name='Arm lock', manual_ref='16', x=398.5, y=77.2, dia=11.0, h=18.0, base_z=12.0,
     legend='LOCK (arrow)', conf={'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 1.0, 'h': 4}}, src=GC)
ctrl(id='tonearm.cue_lever', section='tonearm', type='cue_lever', name='Cue lever', manual_ref='14', x=404.0, y=108.0, tip={'x': 415.0, 'y': 150.0}, w=6.0, d=44.0, h=20.0,
     conf={'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 2.0, 'h': 4}}, src=GC, note='lever from the turret toward the front right, flat paddle end')
ctrl(id='tonearm.arm_rest', section='tonearm', type='arm_rest', name='Arm rest', manual_ref='14', x=378.2, y=135.5, dia=10.0, h=29.0,
     conf={'pos': 'photo', 'size': 'est', 'h': 'est', 'tol_mm': {'pos': 3.0}}, src=GC)
ctrl(id='tonearm.arm_clamp', section='tonearm', type='arm_clamp', name='Arm clamp', manual_ref='14', x=384.5, y=135.0, w=15.0, d=5.0, h=36.0, part_of='tonearm.arm_rest',
     conf={'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 2.0}}, src=GC)
ctrl(id='tonearm.arm_lift', section='tonearm', type='arm_lift', name='Arm lift (cue platform) with height screw', manual_ref='17', x=365.0, y=112.0, dia=9.0, h=22.0,
     conf={'pos': 'photo', 'size': 'est', 'h': 'est', 'tol_mm': {'pos': 3.0}}, src=GC)
ctrl(id='deck.headshell_stand', section='deck', type='headshell_stand', name='Head shell stand', manual_ref='9', x=322.3, y=31.2, dia=10.0, h=0.6, hole_dia=8.0,
     conf={'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 0.8}}, src=GC, note='socket for a spare head shell; bezel ring with a keyhole opening')
ctrl(id='deck.ep_adaptor', section='deck', type='ep_adaptor', name='EP record adaptor', manual_ref='18', x=35.6, y=34.3, dia=37.0, seat_dia=40.5, hole_dia=8.0, h=4.5,
     conf={'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.6, 'size': 0.8, 'h': 1.5}}, src=GC, note='polished aluminium disc in a shallow seat')
ctrl(id='deck.power', section='deck', type='power_switch_knob', name='ON/OFF (power) knob', manual_ref='18', x=23.6, y=280.4, dia=28.0, top_dia=25.1, h=18.6,
     knurl_dia=25.0, base_dia=38.0, legend='OFF / ON (arrow) printed on the knurled ring',
     conf={'pos': 'photo', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 1.2, 'size': 0.4, 'h': 0.5}}, src=P8,
     note='x: rear elevation 24.9 (drw), top renders 23.6 (black, Perfect Circuit copy; 22.6 on the removed Guitar Center copy) and 23.4 (silver); y 280.4 (photo). Rotary push-free knob; the strobe light sits in its base')
ctrl(id='deck.strobe_light', section='deck', type='strobe_light', name='Strobe light', manual_ref='20', x=44.5, y=277.0, w=4.0, d=18.0, h=6.0,
     arc={'centre': [23.6, 280.4], 'r': 21.5, 'from_deg': -30, 'to_deg': 18}, light='#ff2a1f',
     conf={'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 1.5}}, src=GC, note='red (factory) or blue lens in the power-knob base facing the strobe dots; lit in the maker renders')
ctrl(id='deck.start_stop', section='deck', type='button', name='START-STOP button', manual_ref='18', x=31.65, y=324.15, w=38.7, d=31.3, h=4.0, corner_r=1.2,
     style='unlit', hole={'w': 42.7, 'd': 35.0}, cap_text='START · STOP', cap_text_color='#e8e8ea', cap_color='#2a2b30',
     conf={'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.5, 'size': 0.5, 'h': 1.5}}, src=GC, note='flat key in a dark bezel; the legend is drawn by extra.js on the cap')
ctrl(id='deck.speed_33', section='deck', type='button', name='Speed select 33', manual_ref='18', x=68.9, y=337.25, w=20.6, d=8.5, h=2.2, corner_r=1.0,
     style='unlit', hole={'w': 24.6, 'd': 12.5}, cap_text='33', led={'x0': 71.6, 'x1': 77.2, 'y0': 336.5, 'y1': 338.3, 'lit': True}, light='#ff2a1f',
     conf={'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.4, 'size': 0.4}}, src=GC, note='the two keys share one bezel (x 56.6-105.3, y 331.0-343.5); 33 LED lit in the render')
ctrl(id='deck.speed_45', section='deck', type='button', name='Speed select 45', manual_ref='18', x=92.3, y=337.25, w=21.4, d=8.5, h=2.2, corner_r=1.0,
     style='unlit', hole={'w': 25.4, 'd': 12.5}, cap_text='45', led={'x0': 95.0, 'x1': 100.8, 'y0': 336.5, 'y1': 338.3, 'lit': False}, light='#ff2a1f',
     conf={'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.4, 'size': 0.4}}, src=GC)
ctrl(id='deck.stylus_light', section='deck', type='target_light', name='Stylus light (pop-up target light)', manual_ref='19', x=260.4, y=334.5, dia=11.8, h=0.8, h_up=24.7,
     light='#f4f4ff', conf={'pos': 'photo', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 1.2, 'size': 0.6}}, src=P8,
     note='white LED that rises when pressed (manual p19); retracted in the top renders, raised (24.7 mm) in the rear elevation; model shows it retracted (?light=up raises it)')
ctrl(id='pitch.range_x2', section='pitch', type='button', name='Pitch range select (x2) button', manual_ref='20', x=420.0, y=168.75, w=19.3, d=7.5, h=2.0, corner_r=1.0,
     style='unlit', hole={'w': 20.5, 'd': 8.7}, cap_text='×2', led={'x0': 421.3, 'x1': 427.8, 'y0': 167.8, 'y1': 170.0, 'lit': False}, light='#ff2a1f',
     conf={'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.4, 'size': 0.4}}, src=GC, note='switches +-8 % / +-16 %; LED lights in x2 mode')
ctrl(id='pitch.fader', section='pitch', type='pitch_fader', name='PITCH ADJ control', manual_ref='20', x=419.25, y=247.6, base_z=1.6,
     slot={'x': 419.25, 'y0': 192.0, 'y1': 301.0, 'w': 3.6}, travel_mm=V(100.0, 'photo', GC, 'printed -8..+8 squares 99.9 mm apart on the Perfect Circuit copy and 100.2 mm on the StereoNET silver render (101.1 first read on the removed Guitar Center copy); slot 109 mm. The drawn scale prints still span 101.1 mm, within 1.2 mm of the squares'),
     cap={'w': 17.6, 'd': 19.0, 'h': 9.0, 'color': '#141416', 'line': True, 'line_color': '#e8e8ea', 'shape': 'flat_ridge'},
     escutcheon={'rect': [410.0, 186.0, 430.2, 310.0], 'h': 1.6, 'color': '#1e1f22'},
     mechanism='contactless digital pitch control (coreless motor drive); centre 0 detent not stated', range=V('+-8 %, +-16 % (x2)', 'pub', P23),
     conf={'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.4, 'size': 0.5, 'h': 2.0}}, src=GC, note='cap drawn at the 0 position (render)')
ctrl(id='pitch.reset', section='pitch', type='button', name='RESET button', manual_ref='19', x=386.7, y=284.1, dia=14.1, h=2.5, style='unlit metal_top', hole_dia=15.0,
     sublabel='RESET', sublabel_gap_mm=4.6, legend_mm=1.9,
     conf={'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.4, 'size': 0.4}}, src=GC, note='brushed metal top; sets pitch to 0 % regardless of the fader')
ctrl(id='pitch.reset_led', section='pitch', type='led', name='RESET LED lamp', manual_ref='19', x=402.7, y=247.7, w=3.8, d=2.2, h=0.3, light='#ff2a1f', lit=True,
     conf={'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 0.3}}, src=GC, note='lit while pitch reset is on (lit in the render)')

# ---------------- top prints ----------------
LG = '#e6e7ea'; DIM = '#cfd1d5'
PR = []
PR.append({'id': 'platter.gap', 'kind': 'recess_ring', 'centre': list(SPINDLE), 'r0': 166.3, 'r1': 169.8, 'color': '#050506', 'note': 'dark gap around the platter (photo)'})
PR.append({'id': 'tonearm.well', 'kind': 'recess_ring', 'centre': list(PIVOT), 'r0': 0.0, 'r1': 60.0, 'color': '#0d0d0f', 'note': 'arm-base well (photo); turret and rings drawn by extra.js'})
PR.append({'id': 'deck.start_stop_bezel', 'kind': 'printed_box', 'rect': [10.3, 306.5, 53.0, 341.5], 'r': 2.0, 'color': '#0a0a0b'})
PR.append({'id': 'deck.speed_bezel', 'kind': 'printed_box', 'rect': [56.6, 331.0, 105.3, 343.5], 'r': 1.6, 'color': '#0a0a0b'})
PR.append({'id': 'pitch.x2_bezel', 'kind': 'printed_box', 'rect': [409.6, 164.3, 430.3, 173.2], 'r': 1.2, 'color': '#0a0a0b'})
# strobe legend
for t, y, big in [('+6.4', 290.6, False), ('3.3', 293.0, False), ('0', 295.5, True), ('-3.3', 298.0, False)]:
    PR.append({'id': 'deck.strobe_legend_%s' % t, 'kind': 'printed_text', 'rect': [38.5, y - 1.2, 44.6, y + 1.2], 'text': t.replace('-', '−'), 'align': 'right', 'text_size': 2.1, 'color': LG})
    d0 = 0.9 if big else 0.55
    PR.append({'id': 'deck.strobe_legend_dot_%s' % t, 'kind': 'printed_box', 'rect': [36.6 - d0, y - d0, 36.6 + d0, y + d0], 'r': d0, 'color': LG})
PR.append({'id': 'deck.strobe_legend_bracket', 'kind': 'printed_lines', 'x': [47.2], 'y': [290.6, 298.0], 'line_mm': 0.35, 'color': LG})
PR.append({'id': 'deck.strobe_legend_bracket_t', 'kind': 'printed_line', 'rect': [45.6, 290.45, 47.3, 290.75], 'color': LG})
PR.append({'id': 'deck.strobe_legend_bracket_b', 'kind': 'printed_line', 'rect': [45.6, 297.85, 47.3, 298.15], 'color': LG})
PR.append({'id': 'deck.strobe_legend_pct', 'kind': 'printed_text', 'rect': [47.6, 293.0, 51.0, 296.5], 'text': '%', 'text_size': 2.2, 'color': LG})
# pitch scale (left of the fader)
majors = [('−8', 196.5), ('6', 208.3), ('4', 221.0), ('2', 233.7), (None, 247.6), ('2', 259.9), ('4', 272.6), ('6', 285.0), ('+8', 297.6)]
PR.append({'id': 'pitch.scale_spine', 'kind': 'printed_line', 'rect': [407.35, 196.5, 407.7, 297.6], 'color': DIM})
for i, (t, y) in enumerate(majors):
    if t is None: continue
    PR.append({'id': 'pitch.scale_sq_%d' % i, 'kind': 'printed_box', 'rect': [405.9, y - 0.8, 407.6, y + 0.8], 'color': LG})
    PR.append({'id': 'pitch.scale_lab_%d' % i, 'kind': 'printed_text', 'rect': [399.0, y - 1.3, 404.9, y + 1.3], 'text': t, 'align': 'right', 'text_size': 2.2, 'color': LG})
mins = [(majors[i][1] + majors[i + 1][1]) / 2 for i in range(len(majors) - 1)]
PR.append({'id': 'pitch.scale_minor', 'kind': 'printed_lines', 'rect': [405.6, 0, 407.6, 1], 'y_list': [round(v, 2) for v in mins], 'line_mm': 0.3, 'color': DIM, 'x': None})
PR.append({'id': 'pitch.reset_line_h', 'kind': 'printed_line', 'rect': [386.65, 247.5, 399.6, 247.85], 'color': LG})
PR.append({'id': 'pitch.reset_line_v', 'kind': 'printed_line', 'rect': [386.55, 247.5, 386.9, 275.5], 'color': LG})
PR.append({'id': 'pitch.label', 'kind': 'printed_text', 'rect': [410.0, 312.8, 430.4, 316.2], 'text': 'PITCH ADJ', 'text_size': 2.1, 'color': LG})
PR.append({'id': 'pitch.x2_label', 'kind': 'printed_text', 'rect': [411.0, 167.0, 419.0, 170.5], 'text': '×2', 'text_size': 2.3, 'color': LG, 'note': 'printed on the cap in the unit; drawn on the cap by extra.js', 'on_cap': True})
PR.append({'id': 'brand.plate_logo', 'kind': 'brand_mark', 'rect': [298.0, 327.9, 334.5, 332.9], 'note': 'maker logo on the top plate (never drawn)'})
PR.append({'id': 'brand.model_line', 'kind': 'brand_mark', 'rect': [298.0, 334.5, 366.0, 338.0], 'note': 'maker product line and model name (never drawn)'})
PR.append({'id': 'brand.slipmat_logo', 'kind': 'brand_mark', 'rect': [60.0, 80.0, 300.0, 270.0], 'note': 'large maker logo printed on the slipmat (never drawn)'})
PR.append({'id': 'brand.headshell_logo', 'kind': 'brand_mark', 'rect': [330.0, 300.0, 352.0, 325.0], 'note': 'maker logo on the head shell (never drawn)'})
PR.append({'id': 'brand.platter_edge', 'kind': 'brand_mark', 'rect': [0, 0, 0, 0], 'note': 'none: the platter edge carries strobe dots only'})
PR = [p for p in PR if not (p['kind'] == 'brand_mark' and p['rect'] == [0, 0, 0, 0])]
for p in PR:
    if p.get('x', 1) is None: p.pop('x')

# ---------------- rear panel (from the p8 rear elevation, vector paths) ----------------
well = {'x0': rear_x(330.18), 'x1': rear_x(199.21), 'z0': rear_z(629.55), 'z1': rear_z(591.93)}
plate = {'x0': rear_x(282.75), 'x1': rear_x(207.68), 'z0': rear_z(620.43), 'z1': rear_z(593.09)}
rca_x = rear_x(229.47)
REAR = {
    'size_mm': [W, TOP], 'view': 'seen from behind; x_rear_view runs from the viewer\'s left (= unit right end)',
    'well': {'x0': well['x0'], 'x1': well['x1'], 'z0': well['z0'], 'z1': well['z1'], 'depth_mm': V(22.0, 'est', REAR_PHOTO), 'c': 'drw', 'src': P8,
             'note': 'one recessed bay holds the terminal plate (earth, PHONO OUT) and, behind a partition at its left end (seen from behind: right), the AC inlet; a curved cable notch in the lower lip'},
    'terminal_plate': {**plate, 'c': 'drw', 'src': P8},
    'partition': {'x0': rear_x(317.93), 'x1': rear_x(297.84), 'z0': well['z0'], 'z1': well['z1'], 'c': 'drw', 'src': P8},
    'cable_notch': {'x0': rear_x(274.66), 'x1': rear_x(201.5), 'z0': rear_z(629.7), 'z1': rear_z(621.82), 'c': 'drw', 'src': P8},
    'controls': [
        {'id': 'rear.phono_out_l', 'name': 'PHONO OUT L (RCA, white)', 'type': 'socket', 'style': 'rca_white', 'manual_ref': '12', 'x': rca_x, 'x_rear_view': round(W - rca_x, 1),
         'z': rear_z(601.73), 'dia': 12.2, 'insert_dia': 8.6, 'protrude': 9.0, 'label': 'L', 'surface': 'rear', 'conf': {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.6}}, 'src': P8},
        {'id': 'rear.phono_out_r', 'name': 'PHONO OUT R (RCA, red)', 'type': 'socket', 'style': 'rca_red', 'manual_ref': '12', 'x': rca_x, 'x_rear_view': round(W - rca_x, 1),
         'z': rear_z(611.26), 'dia': 12.2, 'insert_dia': 8.6, 'protrude': 9.0, 'label': 'R', 'surface': 'rear', 'conf': {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.6}}, 'src': P8},
        {'id': 'rear.phono_earth', 'name': 'PHONO EARTH terminal (screw)', 'type': 'terminal', 'style': 'ground', 'manual_ref': '12', 'x': rear_x(216.0), 'x_rear_view': round(W - rear_x(216.0), 1),
         'z': rear_z(611.25), 'w': 10.4, 'hgt': 12.6, 'screw_dia': 8.6, 'protrude': 6.0, 'label': 'PHONO EARTH', 'surface': 'rear', 'conf': {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.6}}, 'src': P8},
        {'id': 'rear.ac_in', 'name': 'AC IN (IEC inlet)', 'type': 'socket', 'style': 'iec c14', 'manual_ref': '12', 'x': 139.0, 'x_rear_view': round(W - 139.0, 1), 'z': 44.0,
         'w': 24.0, 'hgt': 19.0, 'panel': {'w': 30.0, 'hgt': 40.5}, 'label': 'AC IN ~', 'surface': 'rear', 'depth_mm': 26.0,
         'conf': {'pos': 'drw', 'size': 'photo', 'tol_mm': {'pos': 3.0, 'size': 2.0}}, 'src': P8,
         'note': 'behind the partition, partly hidden in a straight rear view (the drawing shows a 12.6 mm sliver at x 133.5-146.2, z 23.5-64.0); the EU unit photo shows a 3-pin C14-style inlet; the North American unit type is not confirmed'},
    ],
    'prints': [
        {'id': 'rear.well', 'kind': 'well', 'rect_xz': [well['x0'], well['z0'], well['x1'], well['z1']]},
        {'id': 'rear.lbl_earth', 'kind': 'printed_text', 'x': round(rear_x(216.0), 1), 'z': 57.5, 'text': 'PHONO EARTH', 'note': 'two lines on the plate'},
        {'id': 'rear.lbl_out', 'kind': 'printed_text', 'x': rca_x, 'z': 28.0, 'text': 'PHONO OUT'},
        {'id': 'rear.lbl_ac', 'kind': 'printed_text', 'x': 139.0, 'z': 27.0, 'text': 'AC IN ~'},
        {'id': 'rear.earth_symbol', 'kind': 'printed_icon', 'x': rear_x(224.76), 'z': rear_z(606.47), 'dia': 5.7, 'icon': 'ground (circle with cross)'},
    ],
}

# ---------------- body ----------------
body = {
    'published': {
        'width_mm': V(453, 'pub', P23), 'depth_mm': V(353, 'pub', P23),
        'height_mm': V(169, 'pub', P23, 'includes the closed dust cover: the deck with feet is 86.6 mm (drw) and the tallest fixed part (tone arm) reaches 139 mm above the desk'),
        'weight_kg': V(9.6, 'pub', P23),
        'conflicts': [
            'Weight: approx. 9.6 kg (maker manual and spec sheet), 9.4 kg (bonedo comparison test).',
            'Power supply: AC 120 V 60 Hz (North American manual p23) vs "AC 110 - 240 V, 60 Hz" (US spec sheet); regional units differ.',
            'Height 169 mm (maker) is with the dust cover closed; bonedo calls 453 x 169 x 353 the "Chassis". The body alone is 86.6 mm (drw).',
            'Tone arm pivot: concentric arm-base circles at (377.5, 89.0) give 216.1 mm pivot-to-spindle (published geometry 230 - 15 = 215 mm); the maker top render draws the rear half of the arm tube and the counterweight 5-9 mm further right (x 385-386, which would be 223 mm). The rear elevation (vector) puts the counterweight at x 379.6. We use the circle centre.',
            'Power knob x: 24.9 (rear elevation) vs 23.6 / 23.4 (black and silver top renders): 23.6 used.',
            'Dust cover: the task brief mentions dust-cover hinges; the MK7 has none (lift-off cover, StereoNET, Positive Feedback, bonedo, manual p13).',
        ],
    },
    'measured': {
        'top_face_width_mm': V(453.0, 'pub', P23, 'scale reference for the drawing and renders'),
        'top_face_depth_mm': V(352.9, 'photo', GC, 'maker top render scaled by the width: 352.9 (black, Perfect Circuit copy; 352.8 on the removed Guitar Center copy), 352.3 (silver, StereoNET), 353.2 (silver, DJ Box); published 353 used'),
        'top_face_above_desk_mm': V(TOP, 'drw', P8, 'rear elevation: top plate top 86.6 mm above the insulator bottoms (feet at factory height)'),
        'top_plate_band_mm': V(10.46, 'drw', P8, 'aluminium die-cast top plate band z 76.15-86.62'),
        'lower_body': {'z0': 9.6, 'z1': 76.15, 'inset_per_side_mm': 0.77, 'c': 'drw', 'src': P8, 'note': 'ABS + 20 % glass-fibre lower cabinet, slightly inset under the top plate',
                       'plinth': {'inset_mm': 7.0, 'z_top': 25.2, 'chamfer_top_z': 40.1, 'c': 'photo', 'src': GC_FRONT, 'note': 'maker front elevation: plain face 42.8 mm below the top, a lighter inward chamfer 13.7 mm, then a dark set-back plinth 14.3 mm to the bottom; heights scaled to the drawing body height, inset estimated. Re-checked on the Perfect Circuit copy: 42.4-43.1, 13.7-13.9 and 14.7-14.9 mm'}},
        'corner_pockets': {'ceiling_z': 42.6, 'notch_top_mm': 44.2, 'notch_bottom_mm': 63.7, 'c': 'drw', 'src': P8,
                           'note': 'each corner of the lower body is cut away above the insulator: ceiling 42.6 mm above the desk, slanted inner walls from 44.2 mm (top) to 63.7 mm (bottom) from the end; the same depth from the front/rear is assumed (est)'},
        'tallest_part_above_top_mm': V(52.5, 'drw', P8, 'tone arm yoke; counterweight top 49.2'),
        'scale_checks': [
            'Rear elevation (p8, vector): top plate 306.55 pt wide = 453 mm gives 1.4777 mm/pt; platter bottom edge then measures 333.2 mm (published 332, +0.4 %).',
            'Maker top render (black), Perfect Circuit copy (1350x1003): body 1016.5 x 791.9 px; width 453 gives 2.2440 px/mm and depth 352.9 mm (published 353, -0.03 %); platter outer lip 333.1 mm (published 332). Circle fits put the platter, spindle, EP adaptor, power knob, RESET, head shell stand and arm well within 1.0 mm of the layout; the keys, LEDs, pitch fader and tone-arm parts sit on their outlines by eye. (First measured on the Guitar Center copy, 2000 px, at 4.3861 px/mm; that copy was removed 2026-12-18.)',
            'Silver top render, DJ Box copy (1530x1203): 3.323 px/mm, depth 353.2 mm; EP adaptor, power knob, RESET, head shell stand and arm well within 1.0 mm of the layout.',
            'Silver top render (1600x1106): 2.3322 px/mm, depth 352.3 mm (-0.2 %); spindle at (178.7, 174.8) vs (179.2, 174.9) on the black render.',
            'Arm-height ring: 81.8 mm in the rear elevation, about 82-83 mm in the top renders.',
            'Pivot to spindle 216.1 mm (measured) vs 215 mm (published effective length 230 minus overhang 15).',
            'Strobe dot counts 171/176/182/188: ratios +6.4/+3.3/0/-3.2 % match the printed legend +6.4/3.3/0/-3.3.',
            'Insulator: knurled ring 54.4 mm (drawing); 55-56 mm on the maker front render (Perfect Circuit copy, at the front-face scale; 54.7 on the removed Guitar Center copy).',
            'Power knob 28.0 mm (drawing) vs 24.9-25.4 mm knurled top in the renders (the 28 mm housing has a smaller top cap, 25.1 mm in the drawing).',
        ],
    },
    'silhouette_top': {'shape': 'rounded rectangle', 'corner_radius_mm': V(3.0, 'est', None, 'small radius on the die-cast top plate corners; read on the 2000 px Guitar Center copy of the top render, which was removed 2026-12-18; the kept 1350 px copy is too coarse to confirm it (1-3 mm)'),
                       'outline_mm': [[0, 0], [W, 0], [W, D], [0, D]], 'extras': 'no bumpers; platter, tone arm and power knob stand above the plate; corner pockets above the four insulators'},
    'modules': [],
    'feet': {'count': 4, 'shape': 'height-adjustable insulators: knurled 54.4 mm ring, rubber base pad, spring and rubber inside, conical cup under a corner pocket',
             'diameter_mm': V(54.4, 'drw', P8), 'height_mm': V(9.6, 'drw', P8, 'body underside above the desk; the insulator itself is about 21 mm tall plus its cup, which rises into the corner pocket'),
             'ring': {'z0': 1.7, 'z1': 21.0, 'dia': 54.4}, 'pad': {'z0': 0.0, 'z1': 2.2, 'dia': 44.0}, 'cup': {'z0': 21.0, 'z1': 42.6, 'dia_bottom': 54.0, 'dia_top': 38.0},
             'centres_mm': [{'x': 32.0, 'y': 34.0}, {'x': 421.0, 'y': 34.0}, {'x': 32.0, 'y': 319.0}, {'x': 421.0, 'y': 319.0}],
             'conf': {'pos': 'drw', 'tol_mm': {'pos': 3.0}}, 'src': P8,
             'note': 'x 32.0 from each end (drw, both ends symmetric); y 34 from the front and rear edges estimated from the underside photo (thomann_518616_16383454) - tol 3 mm',
             'internals': V('spring and rubber construction', '3p', 'raw/pages/review_avwatch-1174581.txt')},
    'underside': {'finish': 'black textured cabinet, four insulators, screws, label', 'src': 'raw/photos-retailer/thomann_518616_16383454_800.jpg', 'c': 'photo'},
    'side_insets': [{'face': 'rear', 'y0': round(W - well['x1'], 1), 'y1': round(W - well['x0'], 1), 'z0': well['z0'], 'z1': well['z1'], 'r_top': 2.0,
                     'holds': ['phono earth', 'phono out L/R', 'AC inlet'], 'note': 'y0/y1 here are u along the rear face from the viewer\'s left (engine convention for side_insets)'}],
    'top_plate_finish': 'matte black (K) or silver (S) painted aluminium die-cast',
    'dust_cover': {'type': V('lift-off, no hinges; placed by aligning its four corners with the unit', 'pub', MAN + '#page=13'),
                   'footprint_mm': V([453, 353], 'est', None, 'sits on the top plate corner to corner (manual p13)'),
                   'height_above_top_mm': V(82.4, 'pub', P23, '169 published height minus the 86.6 mm deck (derived): the top of the cover with its raised area over the tone arm'),
                   'main_height_mm': V(60.0, 'est', None, 'lower main box; a raised bubble over the tone arm reaches the full height. Estimated on a zZounds photo of the unit with its cover, removed 2026-12-18 (fetched past a block); no other saved image shows the cover'),
                   'bubble_rect_mm': V([318, 8, 447, 190], 'est', None, 'estimated on the removed zZounds photo; not re-checked'),
                   'finish': 'smoked transparent', 'model': 'off by default; ?cover=1 shows it'},
    'engine': {'body_color': '#232427', 'top_color': '#1f2023', 'face_color': '#232427', 'top_plate_mm': 10.46, 'top_plate_color': '#232427',
               'legend_color': LG, 'legend_dim_color': DIM, 'skip_face_prints': True, 'top_roughness': 0.62, 'body_roughness': 0.7},
}

materials = [
    {'part': 'top plate and upper chassis', 'material': V('aluminium die-cast', '3p', 'raw/pages/review_phileweb-20670.txt', 'two-layer chassis: aluminium die-cast bonded with ABS + 20 % glass fibre'), 'finish': 'matte black paint', 'color': '#28292c'},
    {'part': 'lower cabinet', 'material': V('ABS with 20 % glass fibre', '3p', 'raw/pages/review_phileweb-20670.txt'), 'finish': 'matte black', 'color': '#28292c'},
    {'part': 'platter', 'material': V('aluminium die-cast', 'pub', P23), 'finish': 'black with a diamond-cut bright chamfer and four rows of mirror strobe dots', 'color': '#121214'},
    {'part': 'slipmat', 'material': V('felt', 'pub', P23), 'finish': 'dark grey felt, grey printed ring and logo', 'color': '#26272a'},
    {'part': 'tone arm', 'material': V('aluminium', 'est'), 'finish': 'black anodised; black head shell; black counterweight', 'color': '#141416'},
    {'part': 'EP adaptor', 'material': V('aluminium', 'est'), 'finish': 'polished, concentric turning marks', 'color': '#c9cacd'},
    {'part': 'insulators', 'material': V('metal ring, rubber pad, spring and rubber inside', '3p', 'raw/pages/review_avwatch-1174581.txt'), 'finish': 'black, square-knurled ring', 'color': '#18181a'},
    {'part': 'LEDs (strobe, speed keys, x2, RESET)', 'material': V('LED', 'pub', P8), 'finish': 'red (factory) or blue, DIP switch 1', 'color': '#ff2a1f'},
]

specs = {
    'type': V('direct drive manual turntable', 'pub', P23),
    'motor': V('brushless DC motor (coreless)', 'pub', P23, 'coreless: maker press release'),
    'platter': V('aluminium die-cast, dia 332 mm, about 1.8 kg incl. slipmat and slip sheet', 'pub', P23),
    'speeds_rpm': V('33-1/3, 45 (78 with DIP switch 4)', 'pub', P23),
    'pitch_range': V('+-8 %, +-16 %', 'pub', P23),
    'starting_torque': V('1.8 kg-cm', 'pub', P23),
    'build_up': V('0.7 s from standstill to 33-1/3 rpm', 'pub', P23),
    'braking': V('electronic brake', 'pub', P23),
    'wow_flutter': V('0.025 % WRMS', 'pub', P23),
    'reverse_play': V('yes (DIP switch 3)', 'pub', MAN + '#page=17'),
    'dip_switches': V('1 LED colour red/blue, 3 reverse, 4 78 rpm, 5-6 start torque (4 levels), 7-8 brake (4 levels)', 'pub', MAN + '#page=17'),
    'tonearm': V('static balance, effective length 230 mm, overhang 15 mm, offset 22 deg, tracking error within 2deg32\' (outer) / 0deg32\' (inner), arm height 0-6 mm, stylus pressure 0-4 g direct reading', 'pub', P23),
    'headshell': V('approx. 7.6 g, 1.2 mm 4-pin terminal; cartridge 5.6-12.0 g (14.3-20.7 g with shell)', 'pub', P23),
    'outputs': V('PHONO (pin jack) x1, PHONO earth x1', 'pub', P23),
    'power_supply': [V('AC 120 V, 60 Hz', 'pub', P23, 'North American manual'), V('AC 110 - 240 V, 60 Hz', 'pub', SPEC, 'US spec sheet wording')],
    'power_consumption': V('8.0 W (on), approx. 0.2 W (off)', 'pub', P23),
    'dimensions': V('453 x 169 x 353 mm (W x H x D, with dust cover)', 'pub', P23),
    'mass': V('approx. 9.6 kg', 'pub', P23),
    'operating': V('0 to 40 deg C, 35 to 80 % RH', 'pub', P23),
    'accessories': V('slipmat, slip sheet, dust cover, EP adaptor, balance weight, head shell, screw set, PHONO cable, earth lead, AC cord, manual', 'pub', MAN),
}

io = [
    {'panel': 'rear', 'id': 'rear.phono_out_l', 'type': 'rca_white', 'role': 'PHONO OUT L', 'count': 1},
    {'panel': 'rear', 'id': 'rear.phono_out_r', 'type': 'rca_red', 'role': 'PHONO OUT R', 'count': 1},
    {'panel': 'rear', 'id': 'rear.phono_earth', 'type': 'ground_screw', 'role': 'PHONO earth terminal', 'count': 1},
    {'panel': 'rear', 'id': 'rear.ac_in', 'type': 'iec', 'role': 'AC power inlet', 'count': 1},
]

internals = {
    'known': [
        'Coreless direct-drive motor with single-rotor design; rotary encoder speed control (maker press release).',
        'Two-layer chassis: aluminium die-cast top bonded to ABS + 20 % glass fibre (phileweb).',
        'Insulators with spring and rubber (AV Watch).',
        'DIP switches under a cover beneath the platter: LED colour, reverse, 78 rpm, torque, brake (manual p17).',
        'Spare-parts list (Parts Warehouse page): tone arm TXP0100, platter TYL0333, motor L6YZYJ000004, balance weight TYL0295, head shell TYL0331, EP adaptor TPH0339, insulator TYL0296, top panel TZTKF01AH9U, bottom cabinet TZTKF02AH9U, slipmat TYL0330-A, PCBs TNPA7005/7007/7008/7009/7010/7014/7015/7145.',
    ],
    'src': ['raw/pages/review_phileweb-20670.txt', 'raw/pages/review_avwatch-1174581.txt', 'raw/pages/partswarehouse_sl1200mk7_parts-list.txt', MAN + '#page=17'],
}

models_3d = {'exact': None, 'nearest': [], 'searched': ['recorded in raw/NOT-FOUND.md; nothing downloaded or imported (rule)'],
             'note': 'never import, convert or trace a downloaded 3D model; the model is built from the measurements here'}

identity = {
    'brand': 'Technics', 'model': 'SL-1200MK7', 'maker': 'Panasonic Corporation (Technics brand)', 'category': 'turntable',
    'decks': 1, 'mixer_channels': 0,
    'year_released': V(2019, 'pub', 'raw/manuals/panasonic-news-global_press_en190108-5.pdf', 'announced at CES, January 2019'),
    'naming': 'Show as "in the style of a direct-drive DJ turntable"; never as the maker\'s or as affiliated.',
    'variants': [
        {'model': 'SL-1210MK7', 'note': 'same unit under the name used in Europe and the UK; identical body and controls (bonedo tests the SL-1210MK7)'},
        {'model': 'SL-1200MK7-S', 'note': 'silver finish, released 2021; same body (silver top render used as the second top image)'},
        {'model': 'regional suffixes (PP, EG, EB, EE, GD, GK)', 'note': 'power supply and plug differ; manuals in raw/manuals'},
    ],
    'look_modelled': 'black (K) unit, powered on: strobe light, 33 LED and RESET LED lit red as in the maker renders',
}

coordinate_system = {
    'units': 'mm',
    'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ',
    'rear_panel': 'x as on top (x_rear_view = 453 - x from the viewer\'s left when seen from behind), z up from the desk',
    'heights': 'h is height above the top face; the top face is 86.6 mm above the desk (insulators at factory height)',
    'note': 'front, left and right faces are plain; all I/O is in the rear well',
}

confidence_tags = {'pub': 'stated by the maker', '3p': 'stated by a third party (saved page text in raw/pages)',
                   'drw': 'measured on the maker\'s vector rear elevation in the manual (p8), scaled so the top plate is the published 453 mm',
                   'photo': 'measured on a maker render or photo scaled by a published size', 'est': 'estimate', 'mem': 'model memory, not checked'}

# reference files and links from raw/sources.json
src = json.load(open(os.path.join(HERE, 'raw/sources.json')))
ref_files, ref_links = [], []
for s in src:
    f = s.get('file')
    if f and os.path.exists(os.path.join(HERE, 'raw', f)):
        ref_files.append({k: s.get(k) for k in ['file', 'url', 'page_url', 'kind', 'view', 'source_type', 'owner', 'pixels', 'notes']})
    else:
        ref_links.append({k: s.get(k) for k in ['url', 'page_url', 'kind', 'owner', 'notes'] if k in s})
ref_links.append({'url': None, 'page_url': None, 'kind': 'check', 'owner': 'own measurement',
                  'notes': 'vector scan of every manual, catalog and spec sheet (work/vector-scan.txt): no straight-on top view or dimension drawing exists; p8 has a 3/4 view and a straight rear elevation (vector)'})

gaps = [
    'No straight-on top drawing and no dimensioned drawing anywhere: the top is measured on the maker top render (orthographic), checked against the vector rear elevation and the silver render.',
    'No side elevation and no tone-arm drawing with dimensions: arm heights come from the rear elevation, plan positions from the top render; tube shape, head shell and counterweight lengths are photo/est.',
    'Tone arm pivot vs the rendered arm line differ by 5-9 mm (see body.published.conflicts).',
    'Insulator y position (34 mm from front/rear) is estimated from a perspective underside photo.',
    'Rear well depth, AC inlet type on the North American unit, and the dust-cover shape are estimates.',
    'Heights of the keys, pitch cap, anti-skating dial and lock knob are estimates (no side view).',
]

top_panel = {'size_mm': [W, D], 'controls': C, 'panels_and_prints': PR,
             'print_source': 'measured on the maker top render (orthographic; Guitar Center copy at 4.3861 px/mm, removed 2026-12-18); checked on the silver render and re-checked on the Perfect Circuit copy of the black render (ink boxes 0.7 mm median from the layout; the pitch-scale squares within 1.2 mm); no maker image is used in the model'}

d = {
    'schema_version': '1.1', 'id': 'sl-1200mk7', 'generated': datetime.date.today().isoformat(),
    'identity': identity, 'coordinate_system': coordinate_system, 'confidence_tags': confidence_tags,
    'body': body, 'materials': materials, 'specs': specs, 'io': io,
    'top_panel': top_panel,
    'left_panel': {'size_mm': [D, TOP], 'controls': [], 'prints': [], 'note': 'plain; corner pockets over the insulators at both ends'},
    'right_panel': {'size_mm': [D, TOP], 'controls': [], 'prints': [], 'note': 'plain; corner pockets over the insulators at both ends'},
    'front_panel': {'size_mm': [W, TOP], 'controls': [], 'prints': [], 'note': 'plain (no print on the front face)'},
    'rear_panel': REAR,
    'internals': internals, 'models_3d': models_3d,
    'reference_files': ref_files, 'reference_links': ref_links, 'gaps': gaps,
}
json.dump(d, open(os.path.join(HERE, 'dossier.json'), 'w'), indent=1, ensure_ascii=False)
print('controls', len(C), 'prints', len(PR), 'rear', len(REAR['controls']), 'eff', round(eff, 2), 'pv_sp', round(pv_sp, 2), 'stylus', STYLUS, 'tube_end', TUBE_END, 'line', round(line_deg, 2))
print('well', well, 'plate', plate, 'rca_x', rca_x, 'files', len(ref_files), 'links', len(ref_links))
