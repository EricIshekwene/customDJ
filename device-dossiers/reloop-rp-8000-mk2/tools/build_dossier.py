"""Build dossier.json for reloop-rp-8000-mk2 from the measurements in this script.
All top and rear positions come from the manual's vector drawing (p9 EN, same art on p3/p15/p21), read with
tools/p9_list.py: deck mm = (pt - origin) * 458 / 467.532 (body width = published 458 mm). Heights and finishes come
from the maker renders and real photos (see the notes on each value).
usage: python3 -I tools/build_dossier.py   (run from the device folder)"""
import json, math, os, datetime

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAN = 'raw/manuals/reloop_RP-8000-MK2_operating-instructions_238668_IM.pdf'
P9 = MAN + '#page=9'
P12 = MAN + '#page=12'
P10 = MAN + '#page=10'
WEB = 'raw/pages/reloop_product-page_rp-8000-mk2.txt'
SER = 'raw/diagrams/serato_top-down-flat-xl.jpg'          # Serato top-down-flat render, 2.834 px/mm
GC00 = 'raw/photos-retailer/guitarcenter_L47617000000000-00-2000.jpg'   # maker top render (same art as TP), 4.319 px/mm
TP = 'raw/photos-official/reloop_238668_TP.jpg'
BA = 'raw/photos-official/reloop_238668_BA.jpg'
FR = 'raw/photos-official/reloop_238668_FR.jpg'
AB1 = 'raw/photos-official/reloop_238668_AB1.jpg'
AB6 = 'raw/photos-official/reloop_238668_AB6.jpg'
AB7 = 'raw/photos-official/reloop_238668_AB7.jpg'
AB8 = 'raw/photos-official/reloop_238668_AB8.jpg'
BON04 = 'raw/photos-other/bonedo_0420Reloop_RP8000MK2_Seitenansicht-1085910.jpg'
BON08 = 'raw/photos-other/bonedo_0820Reloop_RP8000MK2_Pitch-Control-1085919.jpg'
BON09 = 'raw/photos-other/bonedo_0920Reloop_RP8000MK2_Tonarmbasis-1085922.jpg'
BON12 = 'raw/photos-other/bonedo_12_Reloop_RP8000MK2_Rueckansicht.jpg'
UNDER = 'raw/photos-retailer/thomann_459792_13958021_800.jpg'
BONEDO = 'raw/pages/bonedo_review.txt'

W, D = 458.0, 353.0          # drawn body: 467.532 x 360.347 pt -> 458.0 x 353.0 mm
TOP = 86.0                   # top face above the desk (rear elevation, feet bottom z 0)
K = 458 / 467.532            # mm per pt


def V(v, c, src=None, note=None):
    o = {'v': v, 'c': c, 'src': src}
    if note: o['note'] = note
    return o


def conf(pos='drw', size='drw', h='est', tp=0.3, ts=0.3, th=1.5):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}


# ---------------- tone arm (parameters drawn by model/extra.js) ----------------
PIVOT = (398.5, 90.5)
SPINDLE = (201.0, 175.5)
pv_sp = math.hypot(PIVOT[0] - SPINDLE[0], PIVOT[1] - SPINDLE[1])
NUT_AXIS_DEG = -33.6            # SME collar axis, degrees from +y (negative = toward -x), from the drawn collar edges
LINE_DEG = NUT_AXIS_DEG + 22.0  # pivot-stylus line if a head shell with the published 22 deg offset is fitted
STYLUS = (round(PIVOT[0] + 230 * math.sin(math.radians(LINE_DEG)), 1), round(PIVOT[1] + 230 * math.cos(math.radians(LINE_DEG)), 1))
TUBE = [[398.5, 90.5], [398.5, 119.0], [396.8, 146.4], [401.9, 175.2], [407.0, 204.0], [409.6, 219.2], [406.4, 234.8], [397.9, 247.6], [389.9, 259.7]]
COLLAR_END = (382.65, 270.6)

tonearm = {
    'kind': V('universal static-balanced S-shaped tone arm with SME bayonet (head shell not included), hydraulic lift, anti-skating', 'pub', WEB,
              'manual p9: "Headshell (Not included in scope of delivery)"; spec page: "universal, static balanced, S-shaped"'),
    'pivot': {'x': PIVOT[0], 'y': PIVOT[1], 'c': 'drw', 'src': P9, 'note': 'common centre of the arm-base circles (97.8, 95, 94, 72.5, 70.5, 31.7, 28, 11.4 mm)'},
    'effective_length_mm': V(230, 'pub', WEB), 'overhang_mm': V(15, 'pub', WEB), 'offset_angle_deg': V(22, 'pub', WEB),
    'pivot_to_spindle_mm': {'measured': round(pv_sp, 2), 'published_derived': 215.0, 'c': 'drw', 'src': P9,
                            'note': 'effective length 230 minus overhang 15 = 215 mm; the drawing gives %.2f mm' % pv_sp},
    'tube_dia_mm': V(9.0, 'drw', P9, 'outline pairs 9.2 mm apart across the straight run'),
    'tube_path_rest_xy': {'points': TUBE, 'c': 'drw', 'src': P9,
                          'note': 'centre line of the S tube at rest, from the pivot to the SME collar, midpoints of the drawn tube outline (hidden under the gimbal above y 119)'},
    'sme_collar': {'start_xy': TUBE[-1], 'end_xy': list(COLLAR_END), 'dia_mm': 13.0, 'len_mm': 13.0, 'axis_deg': NUT_AXIS_DEG, 'c': 'drw', 'src': P9,
                   'note': 'knurled locking collar of the SME bayonet; the head shell plugs in here (not supplied, not drawn in the maker renders)'},
    'stylus_if_fitted': {'x': STYLUS[0], 'y': STYLUS[1], 'c': 'est', 'src': P9,
                         'note': 'derived: 230 mm from the pivot on the line 22 deg off the collar axis (%.1f deg from +y); a head shell would reach about 55 mm past the collar' % LINE_DEG},
    'collar_axis_deg': V(NUT_AXIS_DEG, 'drw', P9, 'degrees from +y (toward the DJ), negative toward -x'),
    'arm_axis_h_mm': V(38.0, 'est', BA, 'tube axis above the top face at the pivot; rear render (nearly level) and maker 3/4 views'),
    'top_h_mm': V(58.6, 'pub', P12, 'published height 144.6 mm minus the 86.0 mm top face (drw): the highest fixed part, the gimbal and counterweight'),
    'rear_stub': {'dir_xy': [0.094, -0.996], 'length_mm': 62.0, 'dia_mm': 10.0, 'c': 'drw', 'src': P9,
                  'note': 'counterweight axis drawn from x 402 (front) to 404.5 (rear end) behind the pivot at x 398.5'},
    'counterweight': {'centre_behind_pivot_mm': V(46.5, 'drw', P9, 'body y 31.5..55.9, scale ring 55.9..62'),
                      'dia_mm': V(30.2, 'drw', P9, 'drawn body width 30.2-30.8 mm'),
                      'length_mm': V(24.5, 'drw', P9),
                      'end_cap': {'dia_mm': 24.0, 'len_mm': 4.0, 'c': 'drw', 'src': P9},
                      'grip_rows': {'from_end_mm': [3.5, 10.5], 'c': 'drw', 'src': P9, 'note': 'two knurled bands near the rear end'},
                      'pressure_ring': {'dia_mm': 29.5, 'len_mm': 6.0, 'scale': '0 .. 3.5 g (0.5 steps), read against a line on the stub; 0-4 g range (spec)', 'c': 'drw', 'src': P9},
                      'finish': 'black anodised, knurled bands, white numerals (blue-grey in renders)'},
    'gimbal': {'housing_dia_mm': 31.7, 'yoke_len_mm': 58.0, 'yoke_w_mm': 11.0, 'yaw_deg': 33.0, 'centre_offset_xy': [-4.0, -1.3], 'top_h_mm': 58.6, 'bottom_h_mm': 26.0, 'pivot_screw_dia_mm': 11.4,
               'c': 'drw', 'src': P9, 'note': 'tall black yoke over the housing, drawn as a 58 mm bar at 33 deg from +x toward the front (rear-left to front-right), centred 4 mm left of the pivot; chrome pivot screw at the centre; heights est from the rear render'},
    'base': {'height_ring_dia_mm': V(97.8, 'drw', P9, 'knurled height (VTA) ring 92-98 mm with HEIGHT ADJ. 0..6 scale'),
             'platform_dia_mm': V(72.5, 'drw', P9, 'raised platform 70.5-72.5 mm carrying the lock, lift and anti-skating block'),
             'ring_h_mm': V(10.5, 'est', BA), 'platform_h_mm': V(15.0, 'est', BA),
             'scale': '0 1 2 3 4 5 6 (mm) printed on the ring top, HEIGHT ADJ. legend', 'range_mm': V('0 - 6', 'pub', WEB)},
    'anti_skating': {'x': 438.3, 'y': 95.5, 'dia_mm': 24.6, 'knurl_dia_mm': 23.0, 'cap_dia_mm': 7.7, 'c': 'drw', 'src': P9, 'range': V('0 - 3 g', 'pub', WEB)},
    'lock': {'x': 418.5, 'y': 79.0, 'dia_mm': 10.0, 'c': 'drw', 'src': P9, 'note': 'tone arm ring locking lever (LOCK)'},
    'cue_lever': {'x': 419.4, 'y0': 111.0, 'y1': 136.1, 'tip': [419.4, 141.4], 'tip_w': 6.0, 'tip_d': 11.0, 'c': 'drw', 'src': P9},
    'arm_rest': {'x': 398.5, 'y': 144.7, 'w': 18.2, 'd': 6.1, 'c': 'drw', 'src': P9, 'note': 'rest post with the tube clamp'},
    'arm_lift': {'x': 413.8, 'y': 110.1, 'w': 21.5, 'd': 8.8, 'c': 'drw', 'src': P9, 'note': 'hydraulic lift bar under the tube'},
    'reusable_note': 'model/extra.js draws the arm from these parameters only; adapted from the sl-1200mk7 arm builder (no head shell here).',
}

# ---------------- platter ----------------
platter = {
    'id': 'deck.platter', 'section': 'deck', 'type': 'turntable_platter', 'name': 'Turntable (platter)', 'manual_ref': '1',
    'x': SPINDLE[0], 'y': SPINDLE[1], 'dia': 332.0, 'h': 19.8,
    'rim': {'bottom_r': 166.0, 'lip_r': 164.53, 'cone_top_r': 151.7, 'chamfer_top_r': 149.38, 'bottom_h': 5.9, 'lip_top_h': 7.9, 'cone_top_h': 15.9, 'top_h': 18.2,
            'c': 'drw', 'src': P9, 'h_c': 'est', 'note': 'heights: src raw/photos-official/reloop_238668_BA.jpg. Radii from the drawn circles 332.0 / 329.06 / 303.4 / 298.75 mm (drw); heights est from the nearly level rear render at 3.716 px/mm: turned lip 5.9-7.9, dotted cone 7.9-15.9, bright chamfer to 18.2 mm above the top face'},
    'strobe': {'rows': [{'r_top_view': 153.7, 'count': 168, 'dot_mm': 2.8, 'reads': '+7.2 %'},
                        {'r_top_view': 156.4, 'count': 174, 'dot_mm': 2.8, 'reads': '+3.3 %'},
                        {'r_top_view': 159.6, 'count': 180, 'dot_mm': 4.0, 'reads': '0 %'},
                        {'r_top_view': 162.9, 'count': 186, 'dot_mm': 2.8, 'reads': '-3.3 %'}],
               'c': 'drw', 'src': P9,
               'note': 'every dot is a drawn circle pair; counts from the angular spacing (2.143, 2.069, 2.000, 1.936 deg). Ratios 180/n: +7.1 / +3.4 / 0 / -3.2 %, printed legend +7.2 / +3.3 / 0 / -3.3 %'},
    'slipmat': {'dia': 295.0, 'top_h': 19.8, 'thickness': 1.6, 'color': '#1c1d20', 'ring_r0': 138.7, 'ring_r1': 141.3, 'ring_color': '#8e9094',
                'c': 'photo', 'src': GC00,
                'note': 'felt mat 295 mm (drawn circle); the light ring sits at r 138.7-141.3 in all three maker top renders (the manual drawing shows a ring at r 135.7-137.9 on its mat art); the large mat logo is a brand_mark'},
    'platter_color': '#141518', 'dot_color': '#d6d8dc', 'chamfer_color': '#c9cbcf',
    'weight': V('approx. 1.5 kg', 'pub', WEB), 'material': V('die-cast aluminium, lined with vibration-reducing rubber', 'pub', WEB),
    'illumination': {'from': 'deck.platter_light', 'note': 'white LED in the motor knob base lights the strobe dots (manual: turntable illumination)'},
    'conf': conf('drw', 'drw', 'est', 0.3, 0.3, 1.5), 'src': P9, 'surface': 'top',
}

controls = [platter]
C = controls.append
C({'id': 'deck.spindle', 'section': 'deck', 'type': 'spindle', 'name': 'Hub (centre spindle)', 'manual_ref': '2', 'x': SPINDLE[0], 'y': SPINDLE[1],
   'dia': 7.15, 'h': 34.5, 'conf': conf('drw', 'drw', 'est', 0.3, 0.2, 1.5), 'src': P9, 'note': 'chrome spindle; tip 34.5 mm above the top face from the solved maker 3/4 (FR) and bonedo cameras (both 34.5-35)', 'surface': 'top'})
C({'id': 'deck.motor', 'section': 'deck', 'type': 'power_switch_knob', 'name': 'Motor ON/OFF knob (with turntable illumination)', 'manual_ref': '3',
   'x': 48.5, 'y': 280.0, 'dia': 24.8, 'base_dia': 29.22, 'ring_dia': 26.96, 'h': 22.0,
   'legend': 'OFF (left) / MOTOR (front) / ON (right) printed on the knob top ring', 'cap_texts': [{'text': 'OFF', 'x': 39.0, 'y': 277.5}, {'text': 'ON', 'x': 58.0, 'y': 278.0}, {'text': 'MOTOR', 'x': 48.6, 'y': 289.2}],
   'conf': conf('drw', 'drw', 'est', 0.3, 0.3, 3.0), 'src': P9, 'note': 'rotary on/off; tall black cylinder with a knurled upper band (renders, bonedo 07); height est from the maker front render', 'surface': 'top'})
C({'id': 'deck.platter_light', 'section': 'deck', 'type': 'strobe_light', 'name': 'Turntable illumination (strobe light)', 'manual_ref': '3',
   'x': 60.6, 'y': 271.7, 'w': 4.0, 'd': 10.0, 'h': 6.0, 'light': '#e8f0ff', 'arc': {'centre': [48.5, 280.0], 'r': 14.6, 'from_deg': -50, 'to_deg': -18},
   'conf': conf('photo', 'est', 'est', 1.5, 2.0, 2.0), 'src': SER, 'note': 'white LED in the knob base facing the strobe dots; lit glow at (61-67, 267-272) in the Serato render', 'surface': 'top'})
C({'id': 'deck.start_stop', 'section': 'deck', 'type': 'button', 'name': 'START/STOP button', 'manual_ref': '4', 'x': 33.5, 'y': 324.5,
   'w': 37.76, 'd': 27.76, 'h': 4.0, 'corner_r': 1.0, 'style': 'rubber unlit', 'hole': {'w': 39.98, 'd': 29.98}, 'cap_text': 'START/STOP', 'cap_color': '#16171a',
   'bezel': {'w': 44.0, 'd': 34.0, 'h': 1.2},
   'conf': conf('drw', 'drw', 'est', 0.2, 0.2, 1.5), 'src': P9, 'note': 'large flat key in a raised square frame', 'surface': 'top'})
C({'id': 'deck.reverse', 'section': 'deck', 'type': 'button', 'name': 'Reverse switch', 'manual_ref': '9', 'x': 74.43, 'y': 312.33,
   'w': 23.18, 'd': 7.18, 'face': {'w': 22.0, 'd': 6.0}, 'h': 3.0, 'corner_r': 0.6, 'style': 'rubber unlit', 'cap_text': 'REVERSE', 'cap_color': '#16171a',
   'led': 'LED lit while reverse is on (manual p10)', 'bezel': {'w': 26.35, 'd': 10.35},
   'conf': conf('drw', 'drw', 'est', 0.2, 0.2, 1.0), 'src': P9, 'surface': 'top'})
C({'id': 'deck.speed_33', 'section': 'deck', 'type': 'button', 'name': '33 speed button (pitch bend down in Platter Play)', 'manual_ref': '5', 'x': 74.43, 'y': 336.52,
   'w': 23.18, 'd': 7.18, 'face': {'w': 22.0, 'd': 6.0}, 'h': 3.0, 'corner_r': 0.6, 'style': 'rubber unlit', 'cap_text': '33', 'cap_color': '#16171a',
   'led': 'LED lit at the selected speed (33+45 together = 78)', 'conf': conf('drw', 'drw', 'est', 0.2, 0.2, 1.0), 'src': P9, 'surface': 'top'})
C({'id': 'deck.speed_45', 'section': 'deck', 'type': 'button', 'name': '45 speed button (pitch bend up in Platter Play)', 'manual_ref': '5', 'x': 101.43, 'y': 336.52,
   'w': 23.18, 'd': 7.18, 'face': {'w': 22.0, 'd': 6.0}, 'h': 3.0, 'corner_r': 0.6, 'style': 'rubber unlit', 'cap_text': '45', 'cap_color': '#16171a',
   'conf': conf('drw', 'drw', 'est', 0.2, 0.2, 1.0), 'src': P9, 'surface': 'top'})
C({'id': 'deck.stylus_light', 'section': 'deck', 'type': 'target_light', 'name': 'Stylus illumination (LED needle light) and its socket', 'manual_ref': '6',
   'x': 280.5, 'y': 334.0, 'dia': 11.5, 'post_dia': 9.0, 'h': 36.0, 'light': '#f4f6ff',
   'conf': conf('drw', 'drw', 'est', 0.3, 0.3, 4.0), 'src': P9,
   'note': 'removable aluminium LED post, turns 360 deg (spec page, manual p10); socket 11.5 mm drawn; post 36 mm tall from the solved maker 3/4 (FR) and bonedo cameras; black post with a chrome foot in the photos; included in the box', 'surface': 'top'})
# performance section
PADC = ['#ff6f7f', '#f2e27c', '#5aa8ec', '#d4f07a', '#6fe07a', '#b99af0', '#6fe0e8', '#8f5fe0']
for i in range(8):
    C({'id': f'pads.pad{i + 1}', 'section': 'performance', 'type': 'performance_pad', 'name': f'Trigger drum pad {i + 1}', 'manual_ref': '25',
       'x': 20.5, 'y': round(86.5 + 24 * i, 2), 'w': 14.0, 'd': 20.0, 'h': 3.0, 'corner_r': 1.2, 'style': 'pad_rgb', 'light': PADC[i], 'photo_color': PADC[i],
       'hole': {'w': 15.2, 'd': 21.2},
       'conf': conf('drw', 'drw', 'est', 0.2, 0.2, 1.0), 'src': P9,
       'note': 'lit colours as in the maker top render (cue-point colours, sampled at the pad edge and saturated); unpowered they are milky white (bonedo 04)', 'surface': 'top'})
for (pid, name, x, y, t, sub, lit) in [('perf.loop_roll', 'LOOP / ROLL (SLICE) mode button', 23.5, 21.0, 'LOOP|ROLL', 'SLICE', None),
                                       ('perf.cue_saved', 'CUE / SAVED (USER1) mode button', 43.5, 21.0, 'CUE|SAVED', 'USER1', '#ff4a5a'),
                                       ('perf.shift', 'SHIFT button', 23.5, 36.0, 'SHIFT', None, None),
                                       ('perf.smpl_pitch', 'SMPL / PITCH (USER2) mode button', 43.5, 36.0, 'SMPL|PITCH', 'USER2', None)]:
    C({'id': pid, 'section': 'performance', 'type': 'button', 'name': name, 'manual_ref': '24', 'x': x, 'y': y, 'w': 15.0, 'd': 10.0, 'h': 3.0, 'corner_r': 1.0,
       'style': 'rubber framed', 'hole': {'w': 16.01, 'd': 11.0}, 'cap_text': t.replace('|', ' '), 'cap_lines': t.split('|'), 'cap_box_text': sub, 'legend_rot_deg': 90,
       'light': lit, 'cap_color': '#2a2b2f',
       'conf': conf('drw', 'drw', 'est', 0.2, 0.2, 1.0), 'src': P9,
       'note': 'legends run along y (read with the deck turned 90 deg, battle style); the boxed second-layer word is printed on the cap; CUE is lit red in the renders', 'surface': 'top'})
C({'id': 'perf.nav', 'section': 'performance', 'type': 'encoder', 'name': 'Navigation push encoder (NAV / LOAD / BACK / INST.DOUBLE)', 'manual_ref': '26',
   'x': 50.5, 'y': 68.0, 'dia': 22.7, 'skirt_dia': 25.0, 'h': 14.0, 'style': 'metal knurled_side', 'push': True,
   'conf': conf('drw', 'drw', 'est', 0.2, 0.2, 2.0), 'src': P9, 'note': 'black knurled knob with a brushed top (AB6); 25.0 / 23.7 / 22.7 mm drawn circles', 'surface': 'top'})
# tone arm
C({'id': 'tonearm.arm', 'section': 'tonearm', 'type': 'tonearm', 'name': 'Tone arm (S-shaped, static balance, SME bayonet)', 'manual_ref': '15',
   'x': PIVOT[0], 'y': PIVOT[1], 'dia': 97.8, 'h': 58.6, 'tonearm': tonearm, 'conf': conf('drw', 'drw', 'est', 0.3, 0.3, 3.0), 'src': P9, 'surface': 'top'})
C({'id': 'tonearm.counterweight', 'section': 'tonearm', 'type': 'counterweight', 'name': 'Counterweight', 'manual_ref': '22', 'x': 403.6, 'y': 43.7, 'dia': 30.2, 'h': 55.0,
   'part_of': 'tonearm.arm', 'conf': conf('drw', 'drw', 'est', 0.5, 0.5, 3.0), 'src': P9, 'surface': 'top'})
C({'id': 'tonearm.pressure_scale', 'section': 'tonearm', 'type': 'stylus_pressure_ring', 'name': 'Counterweight scale', 'manual_ref': '21', 'x': 402.0, 'y': 59.0, 'dia': 29.5, 'h': 53.0,
   'part_of': 'tonearm.arm', 'conf': conf('drw', 'drw', 'est', 0.5, 0.5, 3.0), 'src': P9, 'note': 'must face the DJ (manual p10)', 'surface': 'top'})
C({'id': 'tonearm.height_ring', 'section': 'tonearm', 'type': 'arm_height_ring', 'name': 'Tone arm ring (height / VTA)', 'manual_ref': '16', 'x': PIVOT[0], 'y': PIVOT[1],
   'dia': 97.8, 'h': 9.0, 'part_of': 'tonearm.arm', 'conf': conf('drw', 'drw', 'est', 0.3, 0.3, 2.0), 'src': P9, 'surface': 'top'})
C({'id': 'tonearm.ring_lock', 'section': 'tonearm', 'type': 'tonearm_lock', 'name': 'Tone arm ring locking mechanism (LOCK)', 'manual_ref': '20', 'x': 418.5, 'y': 79.0, 'dia': 10.0, 'h': 20.0,
   'part_of': 'tonearm.arm', 'conf': conf('drw', 'drw', 'est', 0.3, 0.3, 3.0), 'src': P9, 'surface': 'top'})
C({'id': 'tonearm.anti_skating', 'section': 'tonearm', 'type': 'tonearm_dial', 'name': 'Anti-skating wheel', 'manual_ref': '19', 'x': 438.3, 'y': 95.5, 'dia': 24.6, 'h': 23.5,
   'part_of': 'tonearm.arm', 'scale': '0 1 2 3 (g) around the knurled wheel, ANTI-SKATING legend on its top', 'conf': conf('drw', 'drw', 'est', 0.3, 0.3, 3.0), 'src': P9,
   'note': 'wheel stands on edge? no: flat wheel on the side block, axis vertical in the drawing; height est (renders show it beside the yoke, about level with the arm)', 'surface': 'top'})
C({'id': 'tonearm.lift', 'section': 'tonearm', 'type': 'cue_lever', 'name': 'Tone arm lift (cue lever)', 'manual_ref': '18', 'x': 419.4, 'y': 123.5, 'w': 2.6, 'd': 25.0, 'h': 24.0,
   'tip': {'x': 419.4, 'y': 141.4}, 'part_of': 'tonearm.arm', 'conf': conf('drw', 'drw', 'est', 0.3, 0.3, 3.0), 'src': P9, 'surface': 'top'})
C({'id': 'tonearm.rest', 'section': 'tonearm', 'type': 'arm_rest', 'name': 'Tone arm rest (with clamp)', 'manual_ref': '17', 'x': 398.5, 'y': 144.7, 'w': 18.2, 'd': 6.1, 'h': 34.0,
   'part_of': 'tonearm.arm', 'conf': conf('drw', 'drw', 'est', 0.3, 0.3, 3.0), 'src': P9, 'surface': 'top'})
# pitch / motor section
for (pid, name, ref, x, lab, lo, hi) in [('motor.torque', 'Dial for torque', '8', 412.0, 'TORQUE', 'CLASSIC', 'TURBO'), ('motor.brake', 'Dial for stop speed (BRAKE ADJUST)', '7', 435.5, 'BRAKE ADJUST', 'MIN', '6 SEC.')]:
    C({'id': pid, 'section': 'pitch', 'type': 'knob', 'name': name, 'manual_ref': ref, 'x': x, 'y': 161.0, 'dia': 9.5, 'skirt_dia': 11.7, 'h': 11.0, 'style': 'rubber ribbed',
       'legend_text': lab, 'scale': {'dots': 11, 'r': 7.3, 'from_deg': -135, 'to_deg': 135, 'end_dots_mm': 2.2, 'dot_mm': 0.7, 'min_text': lo, 'max_text': hi},
       'conf': conf('drw', 'drw', 'est', 0.2, 0.2, 2.0), 'src': P9, 'note': 'small black knob, 9.5 mm cap, 11.7 mm collar; drawn dot scale; torque 2.8-4.5 kg/cm, brake 0.2-6 s (spec)', 'surface': 'top'})
C({'id': 'pitch.lcd', 'section': 'pitch', 'type': 'display', 'name': 'Pitch LCD (4-digit)', 'manual_ref': '23', 'x': 423.75, 'y': 179.88, 'w': 45.7, 'd': 21.05,
   'style': 'segment', 'screen': {'x': 423.75, 'y': 179.88, 'w': 42.5, 'd': 17.0}, 'digits': {'count': 4, 'pitch_mm': 10.16, 'h_mm': 9.9, 'w_mm': 7.7, 'x0': 408.55, 'y': 179.85, 'color': '#f2f6ff', 'shows': '0.00'},
   'conf': conf('drw', 'drw', 'est', 0.2, 0.3, 0.5), 'src': P9, 'note': 'dark window, white 7-segment digits (renders show "0.00", DJTT photo "120.5")', 'surface': 'top'})
C({'id': 'pitch.range_8', 'section': 'pitch', 'type': 'button', 'name': 'Pitch range +/-8 button', 'manual_ref': '10', 'x': 412.0, 'y': 197.0, 'w': 19.18, 'd': 10.18,
   'face': {'w': 18.0, 'd': 9.0}, 'h': 3.0, 'corner_r': 0.6, 'style': 'rubber unlit', 'cap_text': '+/-8', 'cap_color': '#16171a', 'led': 'LED lit for the active range (both = +/-50 ULTRA)',
   'conf': conf('drw', 'drw', 'est', 0.2, 0.2, 1.0), 'src': P9, 'surface': 'top'})
C({'id': 'pitch.range_16', 'section': 'pitch', 'type': 'button', 'name': 'Pitch range +/-16 button', 'manual_ref': '10', 'x': 435.5, 'y': 197.0, 'w': 19.18, 'd': 10.18,
   'face': {'w': 18.0, 'd': 9.0}, 'h': 3.0, 'corner_r': 0.6, 'style': 'rubber unlit', 'cap_text': '+/-16', 'cap_color': '#16171a',
   'conf': conf('drw', 'drw', 'est', 0.2, 0.2, 1.0), 'src': P9, 'surface': 'top'})
C({'id': 'pitch.reset', 'section': 'pitch', 'type': 'button', 'name': 'Pitch reset switch (PLATTER PLAY with shift)', 'manual_ref': '11', 'x': 398.5, 'y': 270.5, 'w': 23.18, 'd': 7.18,
   'face': {'w': 22.0, 'd': 6.0}, 'h': 3.0, 'corner_r': 0.6, 'style': 'rubber unlit', 'cap_text': 'RESET', 'cap_color': '#16171a', 'bezel': {'w': 26.2, 'd': 10.2},
   'conf': conf('drw', 'drw', 'est', 0.2, 0.2, 1.0), 'src': P9, 'surface': 'top'})
C({'id': 'pitch.reset_led', 'section': 'pitch', 'type': 'led', 'name': 'Pitch reset LED', 'manual_ref': '12', 'x': 421.5, 'y': 270.5, 'w': 5.3, 'd': 2.3, 'h': 0.3,
   'light': '#5ee05a', 'lit': True, 'conf': conf('drw', 'drw', 'est', 0.2, 0.2, 0.3), 'src': P9, 'note': 'green, lit in the maker renders', 'surface': 'top'})
C({'id': 'pitch.fader', 'section': 'pitch', 'type': 'pitch_fader', 'name': 'Pitch fader', 'manual_ref': '13', 'x': 435.5, 'y': 270.5, 'base_z': 1.2,
   'slot': {'x': 435.5, 'y0': 215.1, 'y1': 325.9, 'w': 2.7}, 'orientation': 'vertical',
   'travel_mm': V(100.0, 'drw', P9, 'printed -8..+8 scale spans 100.0 mm (12.5 mm per 2 %); bonedo: "10 cm lange Bahn"'),
   'cap': {'w': 17.7, 'd': 19.4, 'h': 12.0, 'color': '#141416', 'line': True, 'line_color': '#1fa8e0', 'shape': 'flat_ridge', 'c': 'photo', 'src': SER},
   'escutcheon': {'rect': [426.24, 209.65, 444.6, 331.35], 'h': 1.2, 'color': '#141517', 'note': 'raised slot plate 18.37 x 121.7 mm'},
   'frame': {'rect': [414.7, 207.8, 446.45, 333.2], 'color': '#0c0c0e', 'note': 'recessed fader well 31.75 x 125.4 mm'},
   'scale': {'x0': 416.8, 'x1': 425.65, 'y0': 220.5, 'y1': 320.5, 'ticks': 17, 'labels': ['-8', '6', '4', '2', '', '2', '4', '6', '+8'], 'major_every': 2},
   'range': V('+/-8 %, +/-16 %, +/-50 % (ULTRA)', 'pub', WEB), 'resolution': V('0.02 %', 'pub', WEB),
   'conf': conf('drw', 'drw', 'est', 0.2, 0.3, 2.0), 'src': P9, 'note': 'cap drawn at 0 (render); cap size from the Serato render; blue line on the cap', 'surface': 'top'})

# ---------------- prints on the top ----------------
L, LD, CY = '#e8e9ec', '#bfc1c6', '#1fa8e0'
def T(i, rect, text, size=2.2, color=L, align='center', rot=None, **k):
    o = {'id': i, 'kind': 'printed_text', 'rect': [round(v, 2) for v in rect], 'text': text, 'text_size': size, 'color': color, 'align': align}
    if rot is not None: o['rot_deg'] = rot
    o.update(k); return o
prints = [
    {'id': 'platter.gap', 'kind': 'recess_ring', 'centre': list(SPINDLE), 'r0': 166.0, 'r1': 167.6, 'color': '#050506', 'note': 'dark gap around the platter (renders)'},
    {'id': 'tonearm.well', 'kind': 'recess_ring', 'centre': list(PIVOT), 'r0': 0.0, 'r1': 49.4, 'color': '#0b0b0d', 'note': 'under the arm base; base, rings and gimbal drawn by extra.js'},
    {'id': 'perf.frame', 'kind': 'printed_box', 'rect': [11.4, 11.4, 55.4, 45.4], 'r': 2.0, 'color': '#0b0b0d', 'note': '44 x 34 mm raised frame around the four mode buttons (drw); inner lines 41.6 x 31.6 and 38.6 x 28.6'},
    {'id': 'pads.frame', 'kind': 'printed_box', 'rect': [5.04, 69.54, 35.96, 271.46], 'r': 3.0, 'color': '#0b0b0d', 'note': 'pad surround 30.93 x 201.93 mm, inner 26.5 x 197.5 (drw)'},
    {'id': 'deck.start_stop_bezel', 'kind': 'printed_box', 'rect': [11.5, 307.5, 55.5, 341.5], 'r': 1.5, 'color': '#0b0b0d'},
    {'id': 'deck.reverse_bezel', 'kind': 'printed_box', 'rect': [61.25, 307.15, 87.6, 317.5], 'r': 1.0, 'color': '#0b0b0d'},
    {'id': 'deck.speed_bezel', 'kind': 'printed_box', 'rect': [61.26, 331.35, 114.61, 341.7], 'r': 1.0, 'color': '#0b0b0d'},
    {'id': 'pitch.range_bezel', 'kind': 'printed_box', 'rect': [400.9, 190.4, 446.6, 203.6], 'r': 1.0, 'color': '#0b0b0d'},
    {'id': 'pitch.lcd_bezel', 'kind': 'printed_box', 'rect': [400.9, 169.35, 446.6, 190.4], 'r': 1.0, 'color': '#09090a'},
    {'id': 'pitch.reset_bezel', 'kind': 'printed_box', 'rect': [385.4, 265.4, 411.6, 275.6], 'r': 1.0, 'color': '#0b0b0d'},
    {'id': 'pitch.fader_well', 'kind': 'printed_box', 'rect': [414.7, 207.8, 446.45, 333.2], 'r': 1.5, 'color': '#0c0c0e'},
    {'id': 'pitch.scale_spine', 'kind': 'printed_line', 'rect': [425.65, 209.65, 426.23, 331.35], 'color': LD},
    {'id': 'pitch.ticks_major', 'kind': 'printed_lines', 'y_list': [220.5 + 12.5 * i for i in range(9)], 'x': [420.9, 424.6], 'color': L, 'width': 0.6},
    {'id': 'pitch.ticks_minor', 'kind': 'printed_lines', 'y_list': [226.75 + 12.5 * i for i in range(8)], 'x': [422.1, 424.6], 'color': LD, 'width': 0.3},
    {'id': 'platter_play.box', 'kind': 'printed_box', 'rect': [385.45, 276.33, 411.55, 279.77], 'r': 0.3, 'color': CY, 'text': 'PLATTER PLAY', 'text_color': '#e6f6ff', 'text_size': 2.2,
     'note': 'cyan box under RESET (renders); white box in the manual drawing'},
    {'id': 'pitch.display_tag', 'kind': 'printed_box', 'rect': [447.73, 190.49, 450.41, 203.51], 'r': 0.2, 'color': '#9a9ca1', 'text': 'DISPLAY', 'text_color': '#141416', 'text_size': 1.7, 'rot_deg': 90},
    T('pitch.lbl_torque', [405.4, 149.9, 418.6, 152.5], 'TORQUE', 2.3), T('pitch.lbl_brake', [423.6, 149.9, 447.4, 152.3], 'BRAKE ADJUST', 2.3),
    T('pitch.lbl_classic', [401.7, 166.0, 410.6, 168.4], 'CLASSIC', 1.6), T('pitch.lbl_turbo', [414.2, 166.0, 421.5, 168.4], 'TURBO', 1.6),
    T('pitch.lbl_min', [428.6, 166.0, 432.3, 168.4], 'MIN', 1.6), T('pitch.lbl_6sec', [438.0, 166.0, 444.4, 168.4], '6 SEC.', 1.6),
    T('pitch.lbl_scale', [396.8, 192.5, 401.2, 201.5], 'SCALE', 1.9, CY, rot=-90),
    {'id': 'pitch.scale_bracket', 'kind': 'printed_lines', 'x': [400.6, 400.6], 'y': [192.5, 205.4], 'color': CY, 'width': 0.35, 'note': 'SCALE bracket'},
    T('pitch.lbl_ultra', [414.9, 204.5, 432.6, 206.9], 'ULTRA+/-50', 1.9),
    {'id': 'pitch.ultra_bracket', 'kind': 'printed_lines', 'y_list': [205.5], 'x': [405.8, 441.7], 'color': L, 'width': 0.3},
    T('pitch.ultra_arrow', [442.0, 204.4, 445.2, 206.6], '\u25b6', 2.0, CY),
    T('pitch.n_m8', [416.6, 219.5, 420.4, 221.5], '-8', 1.9), T('pitch.n_6a', [417.6, 232.0, 420.4, 234.0], '6', 1.9), T('pitch.n_4a', [417.6, 244.5, 420.4, 246.5], '4', 1.9),
    T('pitch.n_2a', [417.6, 257.0, 420.4, 259.0], '2', 1.9), T('pitch.n_2b', [417.6, 282.0, 420.4, 284.0], '2', 1.9), T('pitch.n_4b', [417.6, 294.5, 420.4, 296.5], '4', 1.9),
    T('pitch.n_6b', [417.6, 307.0, 420.4, 309.0], '6', 1.9), T('pitch.n_p8', [416.0, 319.5, 420.4, 321.5], '+8', 1.9),
    T('deck.lbl_speed', [82.9, 324.2, 93.1, 326.6], 'SPEED', 2.2), T('deck.lbl_78', [86.3, 327.7, 89.7, 330.0], '78', 2.0),
    {'id': 'deck.speed_bracket', 'kind': 'printed_lines', 'y_list': [329.6], 'x': [75.0, 101.0], 'color': L, 'width': 0.3, 'note': 'bracket over 33 and 45 joining at 78'},
    T('deck.lbl_pitch_bend', [73.5, 343.3, 102.5, 345.6], '\u25c0  PITCH BEND  \u25b6', 2.0, CY),
    T('deck.strobe_legend', [62.4, 289.9, 73.6, 302.1], ['\u2022 +7.2', '\u2022 +3.3', '\u25cf  0', '\u2022 -3.3'], 1.75, L, 'left',
      note='strobe row legend with a % bracket (drw; renders)'),
    T('pads.arrows_top', [9.0, 94.9, 11.6, 102.1], ['\u25b2', '\u25bc'], 1.8), T('pads.arrows_bottom', [9.0, 238.9, 11.6, 246.1], ['\u25b2', '\u25bc'], 1.8),
    {'id': 'perf.box_slice', 'kind': 'printed_box', 'rect': [17.9, 18.0, 19.3, 24.0], 'r': 0.2, 'color': L, 'note': 'boxed second-layer word on the LOOP/ROLL cap (drawn by extra.js on the cap)'},
    T('nav.lbl_back', [41.2, 51.3, 55.4, 56.8], 'BACK', 1.9, '#141416', rot=None, box_color=L, note='white box with dark text above the encoder'),
    T('nav.lbl_nav', [60.0, 55.9, 66.5, 80.1], 'NAV', 2.2, L, rot=90, note='with curved arrows on the right of the encoder'),
    T('nav.lbl_instdouble', [34.5, 56.0, 41.0, 70.0], 'INST.DOUBLE', 1.6, L, rot=-60),
    T('nav.lbl_load', [36.9, 76.0, 46.0, 83.3], 'LOAD', 1.7, L, rot=-30), T('nav.lbl_octave', [45.5, 79.0, 56.0, 83.5], 'OCTAVE', 1.6, CY),
    {'id': 'brand.serato_top', 'kind': 'brand_mark', 'rect': [61.3, 13.0, 68.6, 43.8], 'note': 'software partner logo (rotated) beside the mode buttons; never drawn'},
    {'id': 'brand.model_line', 'kind': 'brand_mark', 'rect': [314.5, 329.5, 387.0, 341.0], 'note': 'maker logo, model name and tagline; never drawn'},
    {'id': 'brand.slipmat_logo', 'kind': 'brand_mark', 'rect': [194.1, 47.3, 208.0, 152.5], 'note': 'maker logo on the slipmat (drawing; the renders show it right of the spindle); never drawn'},
]

# ---------------- body ----------------
body = {
    'published': {
        'width_mm': V(458, 'pub', P12), 'depth_mm': V(354, 'pub', P12), 'height_mm': V(144.6, 'pub', P12, 'includes the feet and the tone arm (top face 86.0 mm + 58.6 mm)'),
        'weight_kg': V(11.8, 'pub', P12),
        'conflicts': [
            'Dimension order: manual p12 "458 x 144.6 x 354 mm (w/h/d)", maker page "458 x 144,6 x 354", Thomann/DDT/Product London "458 x 354 x 144.6": same three numbers, W x D x H = 458 x 354 x 144.6.',
            'Depth: published 354 mm; the vector drawing scaled by the 458 mm width gives 353.0 mm (-0.28 %); the maker top renders scaled the same way give 351.6-352.2 mm. The drawing value is used.',
            'Height 144.6 mm is to the top of the tone arm with the feet: the top face is 86.0 mm above the desk (drw) and the feet are 28.0 mm tall.',
            'Motor: manual p12 "brushless DC motor"; maker page "16-pole, 3-phase, brushless motor".',
            'Torque: maker 2.8-4.5 kg/cm (manual 2800-4500 gf-cm), bonedo and dj-lab the same; Product London says 1.6-4.5 kg (not used, it quotes the RP-4000 MK2 figure on the same page).',
            'Strobe legend: printed +7.2 / +3.3 / 0 / -3.3 %; the drawn dot counts 168/174/180/186 give +7.1 / +3.4 / 0 / -3.2 %.',
            'Slipmat ring: r 135.7-137.9 mm in the manual drawing, r 138.7-141.3 mm in all three maker top renders (the renders are used for the model).',
            'Connections: maker page lists "1x Phono/1x Line out, 1x GND, 1x USB (type B)"; the rear also has a USB-A TT LINK port (manual p9, renders).',
        ]},
    'measured': {
        'top_face_width_mm': V(458.0, 'pub', P12, 'scale reference: drawn body 467.532 pt = 458 mm (0.979612 mm/pt)'),
        'top_face_depth_mm': V(353.0, 'drw', P9, 'drawn 360.347 pt; published 354'),
        'top_face_above_desk_mm': V(86.0, 'drw', P9, 'rear elevation: top face 87.79 pt above the foot pads'),
        'top_plate_band_mm': V(15.0, 'drw', P9, 'top plate z 71.0-86.0 with a rounded top edge (about 1.8 mm); the lower body starts 0.5 mm inside it'),
        'top_plate_lip_mm': {'z0': 71.0, 'z1': 86.0, 'c': 'drw', 'src': P9},
        'wall_draft_mm': {'at_z': [71.0, 39.1, 28.0], 'inset': [0.5, 2.7, 8.4], 'c': 'drw', 'src': P9,
                          'note': 'lower body ends lean in 2.2 mm from z 71 to 39.1, then a rounded bottom edge to 8.4 mm in at the bottom (z 28.0); the same draft is assumed on the front and rear (front render)'},
        'lower_body': {'z0': 28.0, 'z1': 71.0, 'c': 'drw', 'src': P9},
        'tallest_part_above_top_mm': V(58.6, 'pub', P12, 'tone arm (published height minus the top face)'),
        'scale_checks': [
            'Vector drawing p9 (EN): body 467.532 x 360.347 pt; width 458 gives 0.979612 mm/pt and depth 353.0 mm (published 354, -0.28 %).',
            'Platter outer circle 338.91 pt = 332.0 mm (published 332 mm, 0.0 %).',
            'Tone arm pivot to spindle 215.0 mm (published effective length 230 - overhang 15 = 215 mm, 0.0 %).',
            'Pitch scale -8..+8 spans 100.0 mm (bonedo: "10 cm lange Bahn"; slot 110.8 mm).',
            'Drawn parts fall on round CAD sizes at this scale: pads 14.0 x 20.0 on a 24.0 mm pitch, mode keys 15.0 x 10.0, START/STOP frame 44.0 x 34.0, NAV 25.0, height ring 97.8, rear RCA pitch 14.0 mm, feet 67.0 mm, top face 86.0 mm.',
            'Circles are round (338.91 x 338.91 pt): no x/y scale difference in the drawing.',
            'Maker top renders scaled by the width: Serato 2.834 px/mm (depth 352.2), TP 3.572 px/mm (351.6), Guitar Center 00 4.319 px/mm (351.7); they are perspective shots from about 1.7 m, so raised parts read 0.5-1 % large.',
            'Strobe rows: 168 / 174 / 180 / 186 dots (0 % row 180 = 100 Hz light at 33 1/3 rpm).',
        ]},
    'silhouette_top': {'shape': 'rounded rectangle', 'corner_radius_mm': V(2.4, 'drw', P9, 'top face corners in the drawing (about 2.4 mm)'),
                       'outline_mm': [[0, 0], [W, 0], [W, D], [0, D]], 'extras': 'no bumpers; platter, tone arm, knobs and the needle light stand above the plate'},
    'modules': [],
    'seams': [],
    'end_caps': None,
    'front_fascia': 'plain black front: 15 mm top plate band, a groove, then the lower body (FR render); no controls',
    'feet': {
        'count': 4, 'shape': 'shock-absorbing round feet: rubber pad, 67 mm damper ring, 48 mm neck, 65-67 mm upper cup under the body',
        'diameter_mm': V(67.0, 'drw', P9), 'height_mm': V(28.0, 'drw', P9, 'body bottom 28.0 mm above the desk'),
        'profile_z_r': [[0.0, 20.4], [1.5, 20.4], [1.5, 31.5], [3.0, 33.5], [3.6, 34.0], [11.6, 34.0], [12.2, 33.5], [13.7, 24.2], [18.0, 24.2], [18.0, 32.5], [26.0, 33.4], [28.0, 32.2]],
        'centres_mm': [{'x': 45.5, 'y': 44.5}, {'x': 412.5, 'y': 44.5}, {'x': 45.5, 'y': 308.5}, {'x': 412.5, 'y': 308.5}],
        'conf': {'pos': 'drw', 'tol_mm': {'pos': 4.0}}, 'src': P9,
        'note': 'x 45.5 / 412.5 from the rear elevation (drw); y 44.5 from the rear and front edges from the underside photo (est, tol 4 mm, perspective-corrected); published "shock-absorbing feet" (maker page); bonedo: "vier gummigelagerten, hoehenverstellbaren Fuessen" (four rubber-mounted, height-adjustable feet; 3p, raw/pages/bonedo_review.txt)'},
    'underside': {'finish': 'black, four feet, centre bottom plate, square damper pad with a 4 x 4 bump grid, side vents, rating label', 'c': 'photo', 'src': UNDER, 'geometry': 'body.bottom_parts'},
    'bottom_parts': {'bottom_plate': {'x0': 95.0, 'x1': 340.0, 'y0': 30.0, 'y1': 286.0, 'z0': 23.0, 'z1': 28.0, 'c': 'drw', 'src': P9, 'note': 'x and z from the rear elevation, y from the underside photo (est)'},
                  'damper_pad': {'x0': 69.0, 'x1': 147.0, 'y0': 108.0, 'y1': 190.0, 'z0': 9.5, 'z1': 28.0, 'r': 8.0, 'c': 'drw', 'src': P9, 'note': 'x and z from the rear elevation, y from the underside photo (est)'}},
    'side_insets': [{'face': 'rear', 'y0': 130.0, 'y1': 328.0, 'z0': 28.0, 'z1': 60.9, 'r_top': 3.0, 'depth_mm': V(25.0, 'est', UNDER, 'recessed rear connection panel (maker page); depth from the underside photo'),
                     'holds': ['AC IN', 'POWER', 'USB TO PC', 'TT LINK', 'LINE OUT', 'PHONO OUT', 'ground screw'],
                     'note': 'y0/y1 here are u along the rear face from the viewer\'s left (engine convention); open at the bottom; drawn by extra.js'}],
    'rear_pockets': [{'id': 'rear.cover_mount_r', 'u0': 62.2, 'u1': 115.8, 'z0': 42.0, 'z1': 71.0, 'depth_mm': 10.0}, {'id': 'rear.cover_mount_l', 'u0': 342.2, 'u1': 395.8, 'z0': 42.0, 'z1': 71.0, 'depth_mm': 10.0},
                     ],
    'rear_pockets_note': 'turntable cover (dust cover hinge) mounts 32: dark plates with 4 screws in shallow pockets under the top plate; u from the viewer\'s left at the rear; depth est',
    'embossed_logos': {'faces': ['left', 'right'], 'kind': 'brand_mark', 'note': 'raised logo panels on the left and right end faces (bonedo 04, 0820, Thomann 071): brand marks, not drawn'},
    'top_plate_finish': 'scratch-resistant deep black metallic finish (maker page)',
    'dust_cover': {'included': V(False, 'pub', WEB, 'box contents list no cover; "Dust Cover RP-7000/8000 + MK2" is a separate accessory on the maker page'), 'mounts': 'two rear cover mounts (32)'},
    'engine': {'body_color': '#222326', 'top_color': '#151619', 'face_color': '#222326', 'legend_color': L, 'legend_dim_color': LD,
               'top_roughness': 0.5, 'top_metalness': 0.2, 'body_roughness': 0.55, 'body_metalness': 0.2, 'skip_face_prints': False},
}

materials = [
    {'part': 'housing and top plate', 'material': V('metal, rubber and synthetic materials (reinforced housing)', 'pub', WEB), 'finish': 'deep black metallic, scratch resistant', 'color': '#222326',
     'note': 'colour between the renders (#1d2122) and bonedo daylight photos (#333431)'},
    {'part': 'platter', 'material': V('die-cast aluminium, rubber lined', 'pub', WEB), 'finish': 'black with a bright chamfer ring and four rows of mirror strobe dots', 'color': '#141518'},
    {'part': 'slipmat', 'material': V('felt', 'est', TP), 'finish': 'black felt, light grey ring, maker logo', 'color': '#1c1d20'},
    {'part': 'tone arm', 'material': V('satin aluminium (lightweight and rigid)', 'pub', WEB), 'finish': 'black', 'color': '#121315'},
    {'part': 'pads', 'material': V('silicone rubber, RGB backlit', 'est', AB6), 'finish': 'translucent; milky white when off', 'color': '#e9e9e6'},
    {'part': 'keys', 'material': V('rubber', 'est', AB6), 'finish': 'black with white legends', 'color': '#16171a'},
    {'part': 'feet', 'material': V('shock-absorbing rubber feet', 'pub', WEB), 'finish': 'black', 'color': '#101012'},
]

specs = {
    'type': V('quartz-driven upper-torque hybrid direct-drive turntable with MIDI control (Serato DJ Pro)', 'pub', P12),
    'motor': [V('16-pole, 3-phase, brushless motor', 'pub', WEB), V('brushless DC motor', 'pub', P12)],
    'speeds_rpm': V('33 1/3, 45, 78 (78 = 33 + 45 together)', 'pub', P12),
    'starting_torque': V('2.8 - 4.5 kg/cm adjustable (torque dial)', 'pub', WEB),
    'start_up_time': V('less than 0.2 s (33 rpm)', 'pub', P12),
    'brake': V('electronic brake, stop time 0.2 - 6 s (brake dial)', 'pub', P12),
    'pitch_range': V('+/-8 %, +/-16 %, +/-50 % (ULTRA)', 'pub', P12), 'pitch_resolution': V('0.02 %', 'pub', WEB),
    'wow_flutter': V('0.01 % WRMS', 'pub', P12), 'sn_ratio': V('> 55 dB (DIN-B)', 'pub', WEB),
    'platter': V('die-cast aluminium, 332 mm, approx. 1.5 kg', 'pub', WEB),
    'tonearm': V('universal static balanced S-shaped; effective length 230 mm, overhang 15 mm, offset 22 deg, stylus pressure 0-4 g, VTA 0-6 mm, anti-skating 0-3 g, effective mass 12.8 g (with ~10 g head shell); hydraulic lift; SME connection', 'pub', WEB),
    'cartridge_weight': V('3.5 - 8.5 g (13 - 18 g with head shell)', 'pub', P12),
    'pads': V('8 RGB performance pads; modes cue, sampler, saved loops, pitch play, loop, loop roll, slicer, 2 user modes; Platter Play (22 scales, 34 notes, 9 user scales)', 'pub', WEB),
    'display': V('4-digit LC display: pitch, BPM, scale/key, deck assignment, time, firmware settings', 'pub', WEB),
    'midi': V('class-compliant USB MIDI (Windows 7/8/10, macOS 10.10+); TT LINK chains up to 4 units on one USB cable', 'pub', MAN + '#page=11'),
    'outputs': V('1 x phono, 1 x line out (gold-plated RCA), ground terminal; USB-B to computer; USB-A TT LINK (5 V 0.2 A)', 'pub', P9),
    'power_supply': V('AC 115/230 V, 60/50 Hz (EU/US), AC 100 V 50/60 Hz (JP); voltage selector under the platter', 'pub', P12),
    'power_consumption': V('17 W', 'pub', P12),
    'dimensions': V('458 x 354 x 144.6 mm (W x D x H)', 'pub', P12), 'mass': V('11.8 kg', 'pub', P12),
    'release': V('January 2019 (DDT "Launched: January 2019"; DJTT 2019-01-08: "Availability: End of January 2019")', '3p', 'raw/pages/digitaldjtips_review.txt'),
    'price_launch': V('599.99 EUR / 699.99 USD / 525 GBP', '3p', 'raw/pages/djtechtools_2019-01-08_elite-rp8000mk2.txt'),
    'software': V('Serato DJ Pro (official accessory, plug and play); MIDI for other software; VirtualDJ mapping exists', 'pub', WEB),
    'box_contents': V('turntable, slipmat, LED needle light, counterweight, phono RCA cable with ground, USB cable, power cord, manual (no head shell, no cartridge, no dust cover)', 'pub', WEB),
}

# ---------------- rear panel (drw, x in the unit frame) ----------------
def R(i, name, typ, style, x, z, extra):
    o = {'id': i, 'name': name, 'type': typ, 'style': style, 'x': x, 'x_rear_view': round(W - x, 2), 'z': z, 'surface': 'rear',
         'conf': {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.4}}, 'src': P9, 'depth_mm': 25.0}
    o.update(extra); return o
rear = [
    R('rear.phono_out_r', 'PHONO OUT R (RCA, red)', 'socket', 'rca_red', 309.0, 47.3, {'dia': 11.5, 'insert_dia': 6.5, 'protrude': 9.0, 'label': 'R', 'manual_ref': '27'}),
    R('rear.phono_out_l', 'PHONO OUT L (RCA, white)', 'socket', 'rca_white', 295.0, 47.3, {'dia': 11.5, 'insert_dia': 6.5, 'protrude': 9.0, 'label': 'L', 'manual_ref': '27'}),
    R('rear.line_out_r', 'LINE OUT R (RCA, red)', 'socket', 'rca_red', 279.0, 47.3, {'dia': 11.5, 'insert_dia': 6.5, 'protrude': 9.0, 'label': 'R', 'manual_ref': '27'}),
    R('rear.line_out_l', 'LINE OUT L (RCA, white)', 'socket', 'rca_white', 265.0, 47.3, {'dia': 11.5, 'insert_dia': 6.5, 'protrude': 9.0, 'label': 'L', 'manual_ref': '27'}),
    R('rear.ground', 'Ground screw (GND)', 'terminal', 'ground', 287.0, 35.3, {'dia': 8.0, 'protrude': 8.0, 'manual_ref': '27'}),
    R('rear.tt_link', 'TT LINK (USB-A, 5 V 0.2 A)', 'socket', 'usb_a', 247.0, 44.8, {'w': 15.3, 'hgt': 7.8, 'manual_ref': '29'}),
    R('rear.usb', 'USB TO PC (USB-B)', 'socket', 'usb_b', 229.0, 46.8, {'w': 12.5, 'hgt': 11.5, 'manual_ref': '28'}),
    R('rear.power', 'POWER switch (rocker, OFF / ON)', 'switch', 'rocker', 200.0, 49.0, {'w': 21.0, 'hgt': 15.0, 'rocker': {'w': 11.6, 'h': 10.5, 'x': 201.7}, 'manual_ref': '33'}),
    R('rear.ac_in', 'AC IN (figure-8 inlet)', 'socket', 'iec c8', 154.0, 48.0, {'w': 20.8, 'hgt': 13.2, 'insert': {'w': 17.0, 'h': 8.5}, 'manual_ref': '31'}),
]
rear_prints = [
    {'id': 'rear.lbl_phono', 'kind': 'printed_text', 'x': 302.0, 'z': 38.4, 'text': 'PHONO OUT'}, {'id': 'rear.lbl_line', 'kind': 'printed_text', 'x': 272.0, 'z': 38.4, 'text': 'LINE OUT'},
    {'id': 'rear.lbl_ttlink', 'kind': 'printed_text', 'x': 247.0, 'z': 38.5, 'text': 'TT LINK'}, {'id': 'rear.lbl_usb', 'kind': 'printed_text', 'x': 229.0, 'z': 38.5, 'text': 'USB TO PC'},
    {'id': 'rear.lbl_power', 'kind': 'printed_text', 'x': 200.0, 'z': 37.4, 'text': 'OFF  POWER  ON'}, {'id': 'rear.lbl_ac', 'kind': 'printed_text', 'x': 154.0, 'z': 38.4, 'text': 'AC IN ~'},
    {'id': 'rear.lbl_5v', 'kind': 'printed_text', 'x': 247.0, 'z': 50.6, 'text': '5V 0.2A'},
    {'id': 'rear.screws', 'kind': 'screws', 'points_xz': [[272.0, 54.3], [302.0, 54.3], [140.5, 48.0], [167.5, 48.0], [181.0, 45.4], [219.3, 46.3]], 'dia': 3.0},
    {'id': 'rear.weee', 'kind': 'printed_icon', 'x': 175.1, 'z': 45.7, 'icon': 'weee', 'size_mm': 9.0},
    {'id': 'brand.rear_partner', 'kind': 'brand_mark', 'rect_xz': [196.0, 62.9, 233.6, 67.6], 'note': 'software partner logo and "Official Accessory"'},
    {'id': 'brand.rear_midi', 'kind': 'brand_mark', 'rect_xz': [234.0, 63.9, 253.0, 68.5], 'note': 'MIDI / USB logos over the USB ports'},
    {'id': 'brand.rear_label', 'kind': 'brand_mark', 'rect_xz': [420.0, 44.0, 456.0, 70.0], 'note': 'series name, maker logo, model and address block at the rear left (viewer)'},
    {'id': 'rear.compliance', 'kind': 'brand_mark', 'rect_xz': [3.0, 44.0, 42.0, 70.0], 'note': 'FCC text and compliance marks (EAC, PSE, UKCA, CE) at the rear right (viewer)'},
    {'id': 'rear.rcm', 'kind': 'brand_mark', 'rect_xz': [150.0, 62.9, 158.3, 69.1], 'note': 'RCM mark above AC IN'},
]

doc = {
    'schema_version': '1.1', 'id': 'reloop-rp-8000-mk2', 'generated': '2026-12-18',
    'identity': {'brand': 'Reloop', 'model': 'RP-8000 MK2', 'maker': 'Reloop (Global Distribution GmbH, Germany)', 'category': 'turntable', 'decks': 1, 'mixer_channels': 0,
                 'subtitle': V('Upper Torque Hybrid Turntable Instrument', 'pub', P9),
                 'year_released': V(2019, '3p', 'raw/pages/digitaldjtips_review.txt', 'DDT: "Launched: January 2019"; DJTT launch article 2019-01-08'),
                 'naming': 'Show as "in the style of a hybrid DJ turntable with performance pads"; never as the maker\'s or as affiliated.',
                 'variants': [{'model': 'RP-8000 (MK1)', 'note': 'predecessor (manual saved for reference only): same chassis family; its control set differs (no LC display, different pad and mode section). Not modelled.'},
                              {'model': 'other variants', 'note': 'none found in the saved sources (no silver or regional body variants listed; power supply differs by region)'}],
                 'look_modelled': 'black unit, powered on as in the maker renders: RGB pads in cue colours, CUE mode key lit red, green reset LED, white LCD "0.00", white platter light; no head shell (not supplied, not in the renders)'},
    'coordinate_system': {'units': 'mm', 'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ',
                          'rear_panel': "x as on top (x_rear_view = 458 - x from the viewer's left when seen from behind), z up from the desk",
                          'heights': 'h is height above the top face; the top face is 86.0 mm above the desk (feet 28.0 mm)',
                          'note': 'all I/O is in the recessed rear well; front, left and right faces carry no controls'},
    'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party (saved page text in raw/pages)',
                        'drw': "measured on the maker's vector drawing in the manual (p9 EN: top view and rear elevation), scaled so the body is the published 458 mm wide",
                        'photo': 'measured on a maker render or photo scaled by a published size', 'est': 'estimate', 'mem': 'model memory, not checked'},
    'body': body, 'materials': materials, 'specs': specs,
    'io': [{'panel': 'rear', 'id': c['id'], 'type': c['style'], 'role': c['name'], 'count': 1} for c in rear],
    'top_panel': {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': prints, 'wells': [],
                  'print_source': 'measured on the manual vector drawing (p9) at 0.979612 mm/pt; legend text from the renders; no maker image is used in the model'},
    'left_panel': {'size_mm': [D, TOP], 'controls': [], 'prints': [{'id': 'brand.left_emboss', 'kind': 'brand_mark', 'rect_yz': [117.0, 42.0, 237.0, 58.0], 'note': 'raised maker logo panel (bonedo 04); est position'}], 'note': 'no controls'},
    'right_panel': {'size_mm': [D, TOP], 'controls': [], 'prints': [{'id': 'brand.right_emboss', 'kind': 'brand_mark', 'rect_yz': [117.0, 42.0, 237.0, 58.0], 'note': 'raised maker logo panel (bonedo 0820, Thomann 071); est position'}], 'note': 'no controls'},
    'front_panel': {'size_mm': [W, TOP], 'controls': [], 'prints': [], 'note': 'plain'},
    'rear_panel': {'size_mm': [W, TOP], 'view': 'seen from behind; x_rear_view from the viewer\'s left', 'well': {'x0': 130.0, 'x1': 328.0, 'z0': 28.0, 'z1': 60.9, 'depth_mm': 25.0, 'ledge_z': [31.0, 33.0]},
                   'controls': rear, 'prints': rear_prints},
    'internals': {'known': ['Voltage selector switch (30) under the platter at (289.0, 153.0), 6.5 x 15 mm slide, 115/230 V (manual p9, drawn dashed).',
                            'Platter underside: magnet ring of the direct-drive rotor (bonedo photo 10); spindle bearing (bonedo 11).',
                            'Housing reinforced with metal, rubber and moulding compound; rubber-lined platter (maker page).',
                            'bonedo: the rubber-damped platter is driven by its magnet ring and twelve coils in the chassis (3p, saved review text).'],
                  'src': [P9, 'raw/photos-other/bonedo_10_Reloop_RP-8000MK2_Plattenteller_unten.jpg', WEB, BONEDO],
                  'not_known': ['board set and part numbers', 'service manual', 'teardown photos', 'FCC internal photos (no radio, no filing)']},
    'models_3d': {'exact': None, 'nearest': [], 'searched': ['Sketchfab has a user model of this unit (link recorded in raw/NOT-FOUND.md); not downloaded, not used'],
                  'note': 'never import, convert or trace a downloaded 3D model; this model is built from the measurements here'},
    'reference_files': [], 'reference_links': [], 'gaps': [],
}

src = json.load(open(os.path.join(HERE, 'raw/sources.json')))
for e in src:
    if e.get('file'): doc['reference_files'].append({k: e.get(k) for k in ('file', 'url', 'page_url', 'kind', 'view', 'source_type', 'owner', 'pixels', 'notes')})
    else: doc['reference_links'].append({'url': e.get('url'), 'page_url': e.get('page_url'), 'kind': e.get('kind'), 'owner': e.get('owner'), 'notes': e.get('notes')})
doc['gaps'] = [
    'No side elevation and no dimensioned height drawing: control and tone-arm heights are estimates from the maker rear render and 3/4 views (the rear elevation gives the body, top plate and feet).',
    'Head shell not supplied and not drawn by the maker: the model ends the arm at the SME collar.',
    'Feet y positions and the underside plate/damper pad y extents come from one angled underside photo (est, about 4 mm).',
    'Rear well and cover-mount pocket depths are estimates (25 and 10 mm).',
    'Embossed logo panels on the end faces: positions estimated; brand marks are not drawn.',
    'No board-level internals, service manual or teardown found.',
    'Pad colours are the maker-render cue colours, saturated for display; real units show whatever the software sends.',
]
json.dump(doc, open(os.path.join(HERE, 'dossier.json'), 'w'), indent=1, ensure_ascii=False)
print('controls', len(controls), 'prints', len(prints), 'rear', len(rear), 'files', len(doc['reference_files']), 'links', len(doc['reference_links']))
