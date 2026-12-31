"""Write dossier.json for the 2-deck standalone unit (sc-live-2) from the measurements in this file.

usage: python3 -I tools/build_dossier.py            (run from anywhere; writes next to raw/)

Every top-panel number was read by our own scripts (tools/vec_shapes.py, tools/blobs.py, tools/clean_render.py,
tools/clean_crop.py, tools/text_blocks.py, tools/ellipses.py) off the maker's vector top drawing in the v5.4.0 user guide,
page 28. That drawing is placed with a slightly different x and y scale (every circle is 0.566 % taller than wide), so it is
read with SY = 1.288028 mm/pt (overall depth = the published 15.4 in, 391.2 mm) and SX = SY * 1.00566; origin pt (41.22, 150.78).
Front, rear and heights come from the zZounds maker elevations (about 6.4 px per mm). Raw files are only read, never run.
"""
import json, math, os, datetime

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GUIDE = 'raw/manuals/engine-os-user-guide-prime-sclive-v5.4.0.pdf'
DRW = GUIDE + '#page=28'
FEAT = GUIDE + '#page=29'
REARP = GUIDE + '#page=32'
SPEC = GUIDE + '#page=109'
ZZT = 'raw/photos-retailer/zzounds_SCLIVE2_Top_Web_852913.jpg'
ZZF = 'raw/photos-retailer/zzounds_SCLIVE2_Front_Web_852913.jpg'
ZZB = 'raw/photos-retailer/zzounds_SCLIVE2_Back_Web_852913.jpg'
ZZL = 'raw/photos-retailer/zzounds_SCLIVE2_Left-Angle_Web_852913.jpg'
ZZR = 'raw/photos-retailer/zzounds_SCLIVE2_Right-Angle_Web_852913.jpg'
UNDER = 'raw/photos-retailer/thomann_17688703_800.jpg'
TH_TOP = 'raw/photos-retailer/thomann_17688743_800.jpg'
TH_POD = 'raw/photos-retailer/thomann_17688718_800.jpg'
SIDE = 'raw/photos-other/reverb_75325762_4.jpg'
PP = 'raw/pages/denondj_sclive2_product-page.txt'
GC = 'raw/pages/guitarcenter_sclive2.txt'
TH = 'raw/pages/thomann_de_sclive2_wayback-20240205.txt'
LM = 'raw/pages/longmcquade_sc-live-2.txt'
BON = 'raw/pages/review_bonedo_sc-live-2-test.txt'
IP = 'raw/pages/instrumentalparts_sc-live-2_part-pages-summary.txt'
DJTT = 'raw/pages/press_djtechtools_sc-live-2-sc-live-4.txt'
EB = 'raw/pages/equipboard_denon-sc-live-2-2-deck.txt'

W, D = 651.67, 334.2      # top face: width from the drawing, depth of the main body (the pod overhangs 57.0 mm behind it)
TOPZ = 55.0               # top face above the desk (front and rear elevations)
SHELL = 22.3              # bottom of the upper shell
BASE = 4.4                # bottom of the lower base box
TILT = 19.7
T = math.tan(math.radians(TILT))
POD_FRONT_Y, POD_FRONT_H = 72.0, 1.0
POD_REAR_TOP_Y, POD_REAR_Y = -48.4, -57.0
RDX = 401.2  # the right deck is the left deck moved right by this much (not mirrored)

def r2(v): return round(v, 2)
def podh(y):  # height of the tilted pod surface above the top face at plan position y
    return r2(POD_FRONT_H + (POD_FRONT_Y - y) * T)
def true_d(d_plan): return r2(d_plan / math.cos(math.radians(TILT)))

controls, prints = [], []

def conf(pos='drw', size='drw', h='est', tp=0.3, ts=0.3, th=1.5):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}

def C(cid, section, typ, name, x, y, ref=None, src=DRW, cf=None, **kw):
    c = {'id': cid, 'section': section, 'surface': 'top', 'type': typ, 'name': name}
    if ref: c['manual_ref'] = str(ref)
    c['x'] = r2(x); c['y'] = r2(y)
    c.update(kw)
    c['conf'] = cf or conf()
    c['src'] = src
    controls.append(c)
    return c

def PR(kind, rect=None, section=None, **kw):
    p = {'kind': kind}
    if rect is not None: p['rect'] = [r2(v) for v in rect]
    if section: p['section'] = section
    p.update(kw)
    p.setdefault('c', 'drw'); p.setdefault('src', DRW)
    prints.append(p)
    return p

def box_text(rect, text, section):
    return PR('printed_box', rect, section, text=text, color='#d9d9db', text_color='#121214', r=0.4)

def frame_text(rect, t, section, size=1.7):
    PR('printed_frame', rect, section, r=0.4, color='#d9d9db', line_mm=0.3)
    return PR('printed_text', rect, section, text=t, text_size=size)

def text(x, y, w, h, t, section, size=None, color=None, align=None):
    kw = {'text': t}
    if size: kw['text_size'] = size
    if color: kw['color'] = color
    if align: kw['align'] = align
    return PR('printed_text', [x - w / 2, y - h / 2, x + w / 2, y + h / 2], section, **kw)

def gap(y_label, y, half=7.5, size=2.0):  # sublabel_gap_mm that puts the engine's sublabel centre at y_label
    return r2(y_label - y - half)

KNOB_SCALE = {'dots': 11, 'gap_mm': 1.75, 'note': 'printed dot scale, 11 dots at 30 deg from 7 to 5 o\'clock (drawing); the engine spaces them over 270 deg'}
KN = dict(dia=13.5, skirt_dia=15.0, h=17.0, shape='round')
KCF = conf(h='photo', th=1.5)

# ---------------------------------------------------------------- decks
def deck(side):
    dx = 0.0 if side == 'left' else RDX; sec = 'deck_' + side
    X = lambda x: x + dx
    def K(name): return f'{sec}.{name}'
    C(K('auto_loop'), sec, 'encoder', 'Auto Loop / Loop Move (push encoder)', X(23.6), 95.73, 51,
      dia=20.0, ring_dia=24.3, skirt_dia=24.3, top_dia=14.0, h=18.5, shape='round', style='encoder',
      label='\u25cf AUTO LOOP', label_gap_mm=r2(95.73 - 79.5 - 12.15), sublabel='SIZE', sublabel_gap_mm=r2(110.36 - 95.73 - 12.15),
      function='turn: auto loop size; press: loop on/off; Shift-turn: loop move', note='inner rings at 16.5 and 13.8 mm (drawing)',
      cf=conf(h='photo', th=2.0))
    box_text([X(12.6), 112.8, X(34.4), 116.0], 'MOVE', sec)
    for a0, a1 in ((108, 142), (38, 72)):
        PR('printed_arc', None, sec, centre=[r2(X(23.6)), 95.73], r=14.8, from_deg=a0, to_deg=a1, line_mm=0.5, color='#d9d9db',
           note='curved arrow beside the encoder (arrow head not drawn)')
    for nm, x, t in (('loop_in', 14.85, 'IN'), ('loop_out', 32.45, 'OUT')):
        C(K(nm), sec, 'button', f'Loop {t}', X(x), 125.7, 52, w=12.9, d=8.9, face={'w': 10.6, 'd': 6.5}, h=3.0,
          shape='rounded_rect', style='legend', cap_text=t, cap_color='#2a2a2c', light='#ececee', corner_r=1.4)
    PR('printed_frame', [X(23.65 - 16.55), 125.7 - 5.8, X(23.65 + 16.55), 125.7 + 5.8], sec, r=1.6, color='#55565a', line_mm=0.4, note='raised bezel round the loop pair')
    text(X(22.4), 134.2, 26, 2.4, 'MANUAL LOOP', sec, 1.9)
    C(K('censor'), sec, 'button', 'Censor / Reverse', X(23.6), 149.65, 43, w=23.5, d=13.6, face={'w': 21.4, 'd': 11.5}, h=3.0,
      shape='rounded_rect', style='legend', cap_text='CENSOR', cap_color='#2a2a2c', light='#ececee', corner_r=1.6)
    box_text([X(12.6), 158.1, X(34.4), 161.4], 'REVERSE', sec)
    for nm, x, ic, ref in (('track_skip_back', 14.15, 'arrow_left', 32), ('track_skip_fwd', 33.15, 'arrow_right', 33)):
        C(K(nm), sec, 'button', 'Track skip ' + ('back' if 'back' in nm else 'forward') + ' / search', X(x), 214.85, ref,
          dia=9.0, hole_dia=11.0, h=3.0, shape='round', style='round_legend', cap_icon=ic, light='#ececee',
          note='cap shows |<< and >>| (drawn as arrows)')
    PR('printed_frame', [X(23.65 - 16.45), 214.85 - 7.05, X(23.65 + 16.45), 214.85 + 7.05], sec, r=7.0, color='#55565a', line_mm=0.4, note='stadium bezel round the pair')
    text(X(23.6), 205.0, 22, 2.4, 'TRACK SKIP', sec, 1.9)
    box_text([X(11.2), 223.5, X(35.9), 226.8], 'SEARCH', sec)
    for nm, x, ic in (('beat_jump_back', 14.15, 'arrow_left'), ('beat_jump_fwd', 33.15, 'arrow_right')):
        C(K(nm), sec, 'button', 'Beat jump ' + ('back' if 'back' in nm else 'forward'), X(x), 239.8, 34,
          dia=9.0, hole_dia=11.0, h=3.0, shape='round', style='round_legend', cap_icon=ic, light='#ececee',
          note='cap shows a curved arrow (drawn as a plain arrow)')
    PR('printed_frame', [X(23.65 - 16.45), 239.8 - 7.05, X(23.65 + 16.45), 239.8 + 7.05], sec, r=7.0, color='#55565a', line_mm=0.4, note='stadium bezel round the pair')
    text(X(23.6), 230.1, 22, 2.4, 'BEAT JUMP', sec, 1.9)
    box_text([X(11.0), 248.5, X(36.1), 251.8], 'SIZE', sec)
    C(K('cue'), sec, 'button', 'Cue', X(23.6), 274.5, 35, w=27.6, d=22.6, hole={'w': 30.0, 'd': 25.0}, h=3.5,
      shape='rounded_rect', style='framed', cap_text='CUE', light='#f4f4f6', corner_r=1.8)
    box_text([X(11.0), 289.3, X(36.1), 292.6], '|\u25c0', sec)
    C(K('play_pause'), sec, 'button', 'Play / Pause', X(23.6), 310.95, 36, w=27.6, d=22.6, hole={'w': 30.0, 'd': 25.0}, h=3.5,
      shape='rounded_rect', style='framed_icon', cap_icon='play_pause', light='#22d36a', corner_r=1.8)
    # pad-mode row
    for nm, x, cap, ref in (('shift', 74.95, 'SHIFT', 44), ('pad_mode_hot_cue', 91.7, 'CUE', 46), ('pad_mode_loop', 108.5, 'LOOP', 47),
                            ('pad_mode_roll', 125.35, 'ROLL', 48), ('bank', 142.15, 'BANK', 49),
                            ('param_left', 159.05, '\u25c0', 50), ('param_right', 175.8, '\u25b6', 50)):
        st = 'framed' if nm == 'shift' else 'legend'
        names = {'shift': 'Shift', 'bank': 'Bank (pads 5-8)', 'param_left': 'Parameter left', 'param_right': 'Parameter right',
                 'pad_mode_hot_cue': 'Pad mode: Hot Cue / Stems'}
        c = C(K(nm), sec, 'button', names.get(nm, f'Pad mode: {cap.title()}'), X(x), 291.05, ref, w=12.9, d=8.9, face={'w': 10.5, 'd': 6.5},
              h=3.0, shape='rounded_rect', style=st, cap_text=cap, light='#3d7bff' if nm == 'bank' else '#f4f4f6', corner_r=1.3)
        if st == 'legend': c['cap_color'] = '#252527'
        if nm.startswith('param'): c.pop('cap_text'); c['cap_icon'] = 'arrow_left' if nm.endswith('left') else 'arrow_right'
        if nm == 'bank': c['note'] = 'legend printed blue in the maker render'
    PR('printed_frame', [X(67.2), 285.3, X(82.4), 296.8], sec, r=1.4, color='#d9d9db', line_mm=0.5, note='white frame round Shift')
    # pads: one row of four
    for i, x in enumerate([80.75, 110.45, 140.25, 170.05]):
        C(K(f'pad_{i + 1}'), sec, 'performance_pad', f'Performance pad {i + 1} (and {i + 5} with Bank)', X(x), 313.15, 45,
          w=23.8, d=19.8, top={'w': 22.1, 'd': 18.1}, h=3.5, shape='rounded_rect', style='unlit', cap_color='#232325', corner_r=1.6,
          light='RGB', photo_color='#2f6df2',
          light_bar={'w': 16.3, 'd': 2.0, 'dy': -6.34, 'note': 'only a bar near the rear edge of each pad lights (drawing outline; maker render and real photos)'},
          cf=conf(h='est', th=1.0))
    # vinyl, sync, key sync
    C(K('vinyl'), sec, 'button', 'Vinyl mode', X(227.05), 107.25, 37, w=23.5, d=13.5, face={'w': 21.5, 'd': 11.5}, h=3.0,
      shape='rounded_rect', style='framed', cap_text='VINYL', light='#3d62ff', corner_r=1.5)
    PR('printed_frame', [X(211.0), 97.5, X(243.1), 117.0], sec, r=1.6, color='#55565a', line_mm=0.45, note='raised bezel round the Vinyl key')
    C(K('sync'), sec, 'button', 'Sync / Sync off', X(218.25), 137.2, 38, w=12.9, d=9.0, h=3.0, shape='rounded_rect', style='legend',
      cap_text='SYNC', cap_color='#3c3c3f', light='#f4f4f6', corner_r=1.3)
    C(K('key_sync'), sec, 'button', 'Key sync / Key reset', X(235.9), 137.2, 39, w=12.9, d=9.0, h=3.0, shape='rounded_rect',
      style='framed_icon', cap_icon='note', light='#3d7bff', corner_r=1.3)
    PR('printed_frame', [X(227.07 - 16.6), 137.2 - 5.8, X(227.07 + 16.6), 137.2 + 5.8], sec, r=1.6, color='#55565a', line_mm=0.4, note='pair bezel')
    box_text([X(211.9), 144.6, X(224.4), 147.8], 'OFF', sec)
    box_text([X(229.7), 144.6, X(242.1), 147.8], 'RESET', sec)
    text(X(234.6), 150.9, 16.2, 2.2, '\u2014 KEY SYNC', sec, 1.6)
    # pitch fader
    tk = [r2(174.15 + i * (274.04 - 174.15) / 22) for i in range(23)]
    C(K('pitch'), sec, 'pitch_fader', 'Pitch fader', X(227.05), 224.1, 40, orientation='vertical',
      slot={'x': r2(X(227.05)), 'y0': 168.8, 'y1': 279.4, 'w': 2.0}, travel_mm=99.9,
      travel_conf={'c': 'drw', 'src': DRW, 'note': 'no published figure; the printed scale spans 99.9 mm'},
      cap={'w': 18.0, 'd': 19.5, 'h': 15.0, 'color': '#1a1a1c', 'finish': 'black plastic, white centre line', 'shape': 'pitch'},
      cap_position_note='the drawing shows the cap at the top, middle and bottom; the model puts it at the centre detent as in the maker top render',
      scale={'x0': r2(X(217.2)), 'x1': r2(X(236.9)), 'y0': 174.15, 'y1': 274.04, 'ticks': 23, 'major_every': 11},
      cf=conf(h='est', th=2.5))
    PR('printed_fill', [X(215.7), 160.8, X(238.4), 287.4], sec, color='#0c0c0d', r=2.2, note='black pitch-fader plate')
    for a, b in ((217.2, 225.5), (228.6, 236.9)):
        PR('printed_lines', [X(a), 174.15, X(b), 274.04], sec, y_list=tk[1:-1], line_mm=0.22, color='#9a9ca1', note='pitch scale ticks, 8.3 mm long each side')
        PR('printed_lines', [X(a), 174.15, X(b), 274.04], sec, y_list=[tk[0], tk[-1]], line_mm=0.8, color='#9a9ca1', note='scale end bars')
    PR('printed_line', [X(207.5), 223.13, X(212.5), 225.03], sec, color='#ececee', note='centre (0 %) marker')
    text(X(212.0), 174.2, 4, 3, '\u2212', sec, 2.6)
    text(X(212.0), 274.0, 4, 3, '+', sec, 2.6)
    for nm, x, t in (('pitch_bend_down', 218.25, '\u2212'), ('pitch_bend_up', 235.9, '+')):
        C(K(nm), sec, 'button', 'Pitch bend ' + ('down' if 'down' in nm else 'up'), X(x), 311.0, 41, w=12.9, d=8.9, h=3.0,
          shape='rounded_rect', style='legend', cap_text=t, cap_color='#252527', light='#f4f4f6', corner_r=1.3)
    PR('printed_frame', [X(227.07 - 16.6), 311.0 - 5.8, X(227.07 + 16.6), 311.0 + 5.8], sec, r=1.6, color='#55565a', line_mm=0.4, note='pair bezel')
    text(X(227.0), 302.4, 22, 2.4, 'PITCH BEND', sec, 1.9)
    box_text([X(212.3), 318.4, X(241.7), 321.6], 'RANGE', sec)
    C(K('slip'), sec, 'button', 'Slip / Grid edit', X(195.9), 256.8, 42, dia=11.8, hole_dia=13.0, h=3.0, shape='round',
      style='round_legend', cap_text='SLIP', light='#ececee', note='face 10.8 mm, ring 13.0 mm')
    text(X(197.9), 267.2, 18, 2.2, '\u2014 GRID EDIT', sec, 1.6)
    # jog
    jx, jy = X(125.26), 184.86
    C(K('jog'), sec, 'jog_wheel', 'Platter (capacitive touch)', jx, jy, 31,
      dia=152.8, top_dia=142.7, h=17.3, recess_dia=165.8, hub_dia=0, display_dia=0,
      top_ring={'inner_dia': 136.7, 'outer_dia': 139.0, 'color': '#b4b7bc', 'note': 'thin bright metal ring near the platter edge'},
      centre_graphics={'ring_dia': 71.0, 'ring_line_mm': 0.6, 'ring_color': '#9b9ea4',
                       'segments': {'count': 48, 'inner_dia': 39.0, 'outer_dia': 52.0, 'color': '#c9cbd0', 'fade_to': '#5d5f63'},
                       'inner_circle_dia': 39.0, 'logo': 'brand_mark (software logo, not drawn)',
                       'c': 'photo', 'src': ZZT, 'note': 'printed on the platter top: a thin silver ring, a ring of 48 short bars fading from white to grey, and a logo; no display (bonedo line 477); drawn by extra.js'},
      rim_color='#161617', top_finish='satin', top_color='#121213', style='jog',
      side_grip={'teeth': 32, 'note': 'about 32 angled fins round the platter side, a turbine look (drawing band between the 155 and 164 mm rings; front and 3/4 renders)'},
      display=None, rings_drawn_mm=[164.2, 155.2, 141.3],
      profile='low platter, flat satin-black top with a thin bright ring near the edge, printed centre graphics, angled fins round the side',
      cf=conf(h='photo', th=1.5))
    PR('recess_ring', None, sec, centre=[r2(jx), jy], r0=76.4, r1=82.9, color='#111112', note='dark well round the platter (rings at 152.8 to 165.8 mm)')
    PR('printed_arc', None, sec, centre=[r2(jx), jy], r=86.4, from_deg=124, to_deg=150, line_mm=0.7, color='#d9d9db', note='REV arrow (head not drawn)')
    PR('printed_arc', None, sec, centre=[r2(jx), jy], r=86.4, from_deg=30, to_deg=56, line_mm=0.7, color='#d9d9db', note='FWD arrow (head not drawn)')
    text(X(81.96), 262.06, 8, 2.4, 'REV', sec, 1.8)
    text(X(81.8), 259.2, 3, 2.0, '\u2212', sec, 1.8)
    text(X(168.73), 262.06, 8, 2.4, 'FWD', sec, 1.8)
    text(X(168.5), 258.9, 3, 2.0, '+', sec, 1.8)
    PR('brand_mark', [X(83.6), 84.2, X(166.9), 90.3], sec, note='maker logo (left) / model logo (right) on the deck plate; not drawn')

deck('left'); deck('right')

# ---------------------------------------------------------------- mixer
M = 'mixer'
PR('printed_frame', [251.5, 73.4, 292.2, 107.6], M, r=1.5, color='#8a8b8f', line_mm=0.35)
text(271.5, 77.0, 16, 2.4, 'SPEAKER', M, 1.9)
C('mixer.speaker_level', M, 'knob', 'Speaker level', 263.25, 93.5, 18, **KN, cf=KCF, style='knob_pointer', sublabel='LEVEL',
  sublabel_gap_mm=gap(105.3, 93.5), scale=KNOB_SCALE)
text(256.3, 101.8, 5, 1.8, '\u2212\u221e', M, 1.3); text(271.3, 102.0, 4, 1.8, '+10', M, 1.3)
C('mixer.speaker_switch', M, 'switch', 'Internal speakers on/off', 282.45, 93.5, 17, w=7.1, d=9.2, frame={'w': 10.0, 'd': 17.0}, lever={'w': 5.4, 'd': 6.4},
  h=4.0, shape='slide', style='slide', position=0, note='vertical slide: up (rear) = ON, down = OFF; drawn at ON as in the maker render')
box_text([277.0, 81.0, 287.8, 83.5], 'ON', M)
box_text([276.8, 103.5, 287.9, 106.0], 'OFF', M)
PR('printed_frame', [282.45 - 5.0, 93.5 - 8.5, 282.45 + 5.0, 93.5 + 8.5], M, r=1.0, color='#55565a', line_mm=0.35, note='switch frame')
text(271.0, 114.65, 27, 2.6, 'MICROPHONE', M, 2.0)
C('mixer.mic_level', M, 'knob', 'Microphone level', 271.0, 129.95, 20, **KN, cf=KCF, style='grey cap', cap_color='#7d7e82',
  sublabel='LEVEL', sublabel_gap_mm=gap(141.4, 129.95), scale=KNOB_SCALE)
text(262.8, 138.5, 4, 1.6, '\u2212\u221e', M, 1.3); text(276.6, 138.3, 4, 1.6, '+20', M, 1.3)
C('mixer.mic_peak', M, 'led_meter', 'Microphone peak light', 279.55, 121.45, 20, dia=2.0,
  leds={'count': 1, 'dia': 2.0, 'pitch': 0, 'y0': 121.45, 'colors': ['#ff2a2a'], 'lit': 1}, style='single_led', note='red in the maker render')
C('mixer.talkover', M, 'button', 'Talkover on/off', 271.05, 156.43, 19, dia=9.0, hole_dia=11.0, h=3.0, shape='round', style='round_legend',
  cap_text='ON', light='#ececee')
box_text([262.2, 164.5, 279.6, 167.8], 'TALKOVER', M)
for nm, x, y, t in (('filter', 261.4, 186.88, 'FILTER'), ('noise', 280.58, 186.88, 'NOISE'), ('echo', 261.4, 207.35, 'ECHO'), ('wash', 280.58, 207.35, 'WASH OUT')):
    C(f'mixer.sweep_fx_{nm}', M, 'button', f'Sweep FX select: {t.title()}', x, y, 24, dia=9.0, hole_dia=11.0, h=3.0, shape='round',
      style='transport ring_lit unlit', light='#f2f2f4', note='white lit ring round a dark cap (only the ring lights)')
for t, x, y in (('FILTER', 261.37, 178.13), ('NOISE', 280.52, 178.13), ('ECHO', 261.29, 216.0), ('WASH', 280.52, 216.0)):
    text(x, y, 10, 2.0, t, M, 1.5)
PR('printed_frame', [253.3, 174.4, 288.7, 219.8], M, r=1.5, color='#8a8b8f', line_mm=0.35)
frame_text([258.3, 194.8, 283.6, 199.4], 'SWEEP FX', M, 2.0)
C('mixer.cue_mix', M, 'knob', 'Cue mix', 271.0, 233.8, 21, **KN, cf=KCF, style='knob_pointer', sublabel='CUE MIX', sublabel_gap_mm=gap(245.2, 233.8),
  scale=dict(KNOB_SCALE, centre_mark=True))
text(262.7, 241.7, 4, 1.4, 'CUE', M, 1.2); text(279.3, 241.7, 5, 1.4, 'MAIN', M, 1.2)
C('mixer.headphone_level', M, 'knob', 'Headphones level', 271.0, 259.8, 22, **KN, cf=KCF, style='knob_pointer', sublabel='LEVEL',
  sublabel_gap_mm=gap(271.1, 259.8), scale=KNOB_SCALE)
text(262.7, 268.75, 4, 1.4, 'MIN', M, 1.2); text(279.3, 268.75, 4, 1.4, 'MAX', M, 1.2)
C('mixer.split_cue', M, 'switch', 'Split cue', 271.0, 284.85, 23, w=7.1, d=9.5, frame={'w': 17.0, 'd': 10.1}, h=4.0, shape='slide',
  style='slide', position=1, rotation_deg=90, note='horizontal slide: OFF left, ON right; drawn at OFF as in the maker render')
PR('printed_frame', [271.0 - 8.5, 284.85 - 5.05, 271.0 + 8.5, 284.85 + 5.05], M, r=1.0, color='#55565a', line_mm=0.35, note='switch frame')
text(271.0, 277.7, 18, 2.0, 'OFF \u2192 \u2190 ON', M, 1.4)
text(269.5, 292.55, 16, 2.4, 'SPLIT CUE', M, 1.8)
text(271.0, 302.3, 28, 2.6, 'HEADPHONES', M, 2.0)
PR('printed_line', [291.0, 109.0, 292.0, 303.0], M, color='#55565a', note='thick separator')
PR('printed_line', [359.1, 74.0, 360.1, 303.5], M, color='#55565a', note='thick separator')
PR('printed_line', [325.7, 73.0, 326.1, 222.0], M, color='#3a3b3e', note='thin channel separator')

for ch, x, mx in (('1', 308.95, 321.91), ('2', 342.93, 329.88)):
    s = f'mixer.ch{ch}'
    C(f'{s}.level', M, 'knob', f'Channel {ch} level (trim)', x, 87.0, 9, **KN, cf=KCF, style='grey cap', cap_color='#7d7e82',
      sublabel='LEVEL', sublabel_gap_mm=gap(98.6, 87.0), scale=KNOB_SCALE)
    text(x - 8.3, 96.0, 4, 1.3, 'MIN', M, 1.1); text(x + 8.3, 96.0, 4, 1.3, 'MAX', M, 1.1)
    for nm, y, ly in (('high', 114.47, 126.1), ('mid', 141.95, 153.6), ('low', 169.42, 181.03)):
        C(f'{s}.eq_{nm}', M, 'knob', f'Channel {ch} EQ {nm}', x, y, 11, **KN, cf=KCF, style='knob_pointer',
          sublabel=nm.upper(), sublabel_gap_mm=gap(ly, y), scale=dict(KNOB_SCALE, centre_mark=True))
    C(f'{s}.sweep_fx', M, 'knob', f'Channel {ch} Sweep FX amount', x, 196.87, 25, **KN, cf=KCF, style='grey cap', cap_color='#7d7e82',
      centre_detent=True, note='thick printed arcs on both sides of the knob, gap at the top')
    PR('printed_arc', None, M, centre=[x, 196.87], r=10.4, from_deg=105, to_deg=255, line_mm=0.9, color='#e4e4e6')
    PR('printed_arc', None, M, centre=[x, 196.87], r=10.4, from_deg=-75, to_deg=75, line_mm=0.9, color='#e4e4e6')
    frame_text([x - 10.7, 207.7, x + 10.7, 211.8], 'SWEEP FX', M)
    C(f'{s}.cue', M, 'button', f'Channel {ch} cue', x, 218.9, 12, w=18.5, d=9.1, face={'w': 16.0, 'd': 6.6}, h=3.0, shape='rounded_rect',
      style='framed', cap_text='CUE', light='#f4f4f6', corner_r=1.2)
    text(x, 230.8, 6, 4.4, ch, M, 3.4)
    C(f'{s}.meter', M, 'led_meter', f'Channel {ch} level meter', mx, 128.2, 10, orientation='vertical',
      leds={'count': 6, 'pitch': 7.19, 'y0': 110.2, 'shape': 'rect', 'w': 1.6, 'd': 5.1, 'lit': 6,
            'colors': ['#ff7a1a', '#2f6df2', '#f2f2f4', '#f2f2f4', '#f2f2f4', '#f2f2f4']}, note='all six lit in the maker render')
    ftk = [r2(242.8 + i * 4.49) for i in range(11)]
    C(f'{s}.fader', M, 'channel_fader', f'Channel {ch} fader', x, 265.25, 13, orientation='vertical',
      slot={'x': x, 'y0': 234.95, 'y1': 288.35, 'w': 3.4}, travel_mm=44.9, travel_conf={'c': 'drw', 'src': DRW, 'note': 'no published figure; printed scale 44.9 mm'},
      cap={'w': 18.4, 'd': 9.6, 'h': 15.0, 'color': '#19191b', 'finish': 'black plastic, white line'},
      cap_position_note='the drawing shows the cap at the top (it hides the top two ticks); the model uses mid travel as in the maker top render',
      scale={'x0': r2(x - 13.65), 'x1': r2(x + 13.45), 'y0': ftk[0], 'y1': ftk[-1], 'ticks': 11}, cf=conf(h='photo', th=1.5))
    for a, b in ((x - 13.65, x - 2.55), (x + 2.35, x + 13.45)):
        PR('printed_lines', [a, ftk[0], b, ftk[-1]], M, y_list=ftk[:-1], line_mm=0.22, color='#9a9ca1', note='fader scale ticks, 11.1 mm long each side')
        PR('printed_lines', [a, ftk[0], b, ftk[-1]], M, y_list=[ftk[-1]], line_mm=0.78, color='#9a9ca1', note='bottom end bar')
xtk = [303.41, 307.88, 312.36, 316.86, 334.81, 339.36, 343.87, 348.34]
C('mixer.crossfader', M, 'crossfader', 'Crossfader', 325.85, 315.2, 14, orientation='horizontal',
  slot={'y': 315.2, 'x0': 299.15, 'x1': 352.55, 'w': 3.0}, travel_mm=44.9, travel_conf={'c': 'drw', 'src': DRW, 'note': 'no published figure; printed scale 44.9 mm'},
  cap={'w': 9.1, 'd': 18.4, 'h': 15.0, 'color': '#19191b', 'finish': 'black plastic, white line'},
  cap_position_note='centred, as in the drawing and the maker top render',
  scale={'x0': 303.41, 'x1': 348.34, 'y0': 303.8, 'y1': 326.6, 'ticks': 0, 'note': 'eight long ticks (4 each side of the centre; the middle three are under the cap); printed_lines carry them'},
  cf=conf(h='photo', th=1.5))
for y0, y1 in ((303.8, 312.8), (317.6, 326.6)):
    PR('printed_lines', [303.0, y0, 348.7, y1], M, x=xtk[1:-1], y=[y0, y1], line_mm=0.22, color='#9a9ca1', note='crossfader scale ticks')
    PR('printed_lines', [303.0, y0, 348.7, y1], M, x=[xtk[0], xtk[-1]], y=[y0, y1], line_mm=0.78, color='#9a9ca1', note='crossfader end bars')
C('mixer.main_volume', M, 'knob', 'Main volume', 380.85, 87.0, 15, **KN, cf=KCF, style='knob_pointer', sublabel='MAIN VOL',
  sublabel_gap_mm=gap(98.6, 87.0), scale=KNOB_SCALE)
text(374.0, 95.3, 4, 1.5, '\u2212\u221e', M, 1.2); text(388.9, 95.5, 4, 1.5, '+10', M, 1.2)
for side, x in (('l', 374.1), ('r', 387.55)):
    C(f'mixer.main_meter_{side}', M, 'led_meter', f'Main level meter {side.upper()}', x, 128.2, 16, orientation='vertical',
      leds={'count': 6, 'pitch': 7.19, 'y0': 110.2, 'shape': 'rect', 'w': 1.6, 'd': 5.1, 'lit': 6,
            'colors': ['#ff7a1a', '#2f6df2', '#f2f2f4', '#f2f2f4', '#f2f2f4', '#f2f2f4']})
    text(x, 104.44, 3, 2.4, side.upper(), M, 1.9)
for i, t in enumerate(['PK', '+3', '0', '\u22123', '\u221210', '\u221230']):
    text(368.7, 110.24 + i * 7.196, 5, 1.8, t, M, 1.3)
    text(393.0, 110.24 + i * 7.196, 5, 1.8, t, M, 1.3)
text(380.8, 127.3, 5, 2.0, 'dB', M, 1.3)
frame_text([363.5, 157.7, 398.2, 162.2], 'BPM FX', M, 2.0)
C('mixer.bpm_fx_select', M, 'encoder', 'BPM FX select', 380.85, 173.35, 26, dia=13.3, skirt_dia=14.9, top_dia=7.8, h=15.0, shape='round', style='encoder smooth',
  sublabel='SELECT', sublabel_gap_mm=gap(183.5, 173.35, 7.45), note='smooth round top (drawing shows a 7.8 mm flat)')
C('mixer.bpm_fx_assign', M, 'switch', 'BPM FX assign (1 / M / 2)', 380.85, 198.4, 27, w=11.3, d=7.0, frame={'w': 19.1, 'd': 10.0}, h=4.0,
  shape='slide', style='slide three_position', position='centre', rotation_deg=90, positions=['1', 'M', '2'],
  note='horizontal 3-position slide; drawn at M (centre) as in the drawing and render')
PR('printed_frame', [380.85 - 9.55, 198.4 - 5.0, 380.85 + 9.55, 198.4 + 5.0], M, r=1.0, color='#55565a', line_mm=0.35, note='switch frame')
text(369.8, 190.5, 3, 2.4, '1', M, 1.9); text(380.8, 188.8, 3, 2.4, 'M', M, 1.9); text(391.8, 190.5, 3, 2.4, '2', M, 1.9)
PR('printed_line', [371.5, 191.5, 390.2, 191.8], M, color='#9a9ca1', note='dotted rule under 1 / M / 2 (drawn solid)')
text(381.9, 206.0, 12, 2.4, 'ASSIGN', M, 1.8)
C('mixer.bpm_fx_time_param', M, 'encoder', 'BPM FX time / parameter', 380.85, 223.5, 28, dia=13.3, skirt_dia=14.9, top_dia=7.8, h=15.0, shape='round',
  style='encoder smooth')
text(380.8, 234.0, 12, 2.4, 'TIME /', M, 1.8); text(380.9, 237.2, 22, 2.2, 'PARAMETER', M, 1.8)
C('mixer.bpm_fx_amount', M, 'knob', 'BPM FX amount (wet/dry)', 380.85, 253.45, 29, **KN, cf=KCF, style='knob_pointer', sublabel='AMOUNT',
  sublabel_gap_mm=gap(265.1, 253.45), scale=KNOB_SCALE)
text(372.0, 261.6, 4, 1.4, 'MIN', M, 1.2); text(389.7, 261.6, 4, 1.4, 'MAX', M, 1.2)
C('mixer.bpm_fx_on', M, 'button', 'BPM FX on / off', 380.9, 286.9, 30, dia=21.0, hole_dia=24.9, h=3.5, shape='round', style='cap_lit',
  light='#2f7bff', sublabel='FX ON/OFF', sublabel_gap_mm=gap(302.4, 286.9, 12.45), note='large round key lit blue over its whole face')

# ---------------------------------------------------------------- screen pod (tilted 19.7 degrees toward the DJ)
P = 'screen_pod'
def podc(cid, typ, name, x, y, ref, **kw):
    c = C(cid, P, typ, name, x, y, ref, surface='screen_pod', base_z=podh(y), tilt_deg=TILT, **kw)
    c['pos_note'] = 'x, y are plan positions of the control base on the tilted pod; base_z is the pod surface height there; sizes are true (unforeshortened)'
    return c
GLASS_Y = r2(64.2 - true_d(103.6) / 2)  # the engine tilts the glass about y + d/2, so y is set to put that at the glass front edge (plan 64.2)
C('screen_pod.touchscreen', P, 'display', '7 in multi-touch screen', 326.0, GLASS_Y, 1,
  w=175.2, d=true_d(103.6), h=0.6, tilt_deg=TILT, raise_mm=podh(64.2),
  screen={'x': 325.9, 'y': GLASS_Y, 'w': 151.2, 'd': true_d(89.0)},
  plan_centre={'x': 326.0, 'y': 12.4, 'note': 'glass plan centre; the LCD window plan centre is (325.9, 12.4), so along the slope it sits centred in the glass'},
  housing={'w': 257.8, 'd': true_d(POD_FRONT_Y - POD_REAR_TOP_Y), 'color': '#101011', 'rear_y': POD_REAR_Y, 'rear_top_y': POD_REAR_TOP_Y, 'rear_top_h': podh(POD_REAR_TOP_Y),
           'note': 'a 25 mm thick tilted slab: top from y 72 (front) to -48.4 (rear top edge), rear face square to the top down to y -57.0, z 75.1; '
                   'underside parallel to the top, meeting the body rear top edge; extra.js draws it'},
  style='lcd touch glass', accent='#2f8cff', size_in={'v': 7, 'c': 'pub', 'src': PP}, bezel_mm=10.0,
  note=f'glass 175.2 x 103.6 mm in plan ({true_d(103.6)} mm along the slope); LCD window 151.2 x 89.0 mm in plan ({true_d(89.0)} true); '
       f'pod top tilted {TILT} deg (round keys drawn with d/w 0.938-0.944, 19.2-20.4 deg)',
  cf=conf(h='drw', th=1.5))
podc('screen_pod.view', 'button', 'View / Layout', 217.47, -12.47, 6, dia=10.8, ring_outer_dia=15.0, hole_dia=11.7, h=2.5, shape='round',
     style='round_legend', cap_text='VIEW', light='#ececee', note='set in a 17.0 mm round bezel; cap top drawn 0.76 mm nearer the DJ than its base (h about 2.3 mm)')
podc('screen_pod.menu', 'button', 'Menu / Wi-Fi (Control Center)', 217.55, 12.95, 7, w=21.5, d=11.6, h=3.0, shape='rounded_rect', style='legend',
     cap_text='MENU', cap_color='#262628', light='#ececee', corner_r=1.6, note='face 21.3 x 10.7 mm in plan')
podc('screen_pod.lighting', 'button', 'Lighting', 217.55, 39.65, 8, w=21.5, d=11.6, h=3.0, shape='rounded_rect', style='legend',
     cap_text='LIGHTING', cap_color='#262628', light='#ececee', corner_r=1.6)
podc('screen_pod.browse', 'encoder', 'Browse (push encoder)', 434.27, 12.5, 2, dia=20.0, ring_dia=25.0, skirt_dia=26.4, top_dia=14.0, h=18.0,
     shape='round', style='encoder large lit_ring', light='#f2f2f4', note='white lit ring at the base; cap top drawn 6.2 mm nearer the DJ than its base (h about 18 mm)',
     cf=conf(h='drw', th=1.5))
for nm, x, t, ref in (('back', 427.4, 'BACK', 3), ('fwd', 441.1, 'FWD', 4)):
    podc(f'screen_pod.{nm}', 'button', t.title() if nm == 'back' else 'Forward', x, -10.0, ref, w=12.0, d=true_d(19.4), h=3.0, shape='rounded_rect',
         style='legend', cap_color='#262628', light='#ececee', corner_r=1.4, note='the edge next to the Browse knob is curved round it')
for nm, x, ic in (('load_left', 427.4, 'arrow_left'), ('load_right', 441.1, 'arrow_right')):
    podc(f'screen_pod.{nm}', 'button', 'Load to deck ' + ('1' if 'left' in nm else '2'), x, 33.8, 5, w=12.0, d=true_d(19.5), h=3.0,
         shape='rounded_rect', style='legend', cap_color='#262628', light='#ececee', corner_r=1.4,
         note='edge next to the Browse knob is curved; legend \u25c0 LOAD \u25b6 printed below')
POD_PRINTS = [
    {'kind': 'printed_box', 'rect': [207.0, -2.9, 227.9, 0.4], 'text': 'LAYOUT', 'color': '#d9d9db', 'text_color': '#121214'},
    {'kind': 'printed_text', 'rect': [210.5, 20.9, 224.3, 24.0], 'text': 'WIFI'},
    {'kind': 'printed_text', 'rect': [419.0, -23.4, 449.5, -20.8], 'text': 'BACK      FWD'},
    {'kind': 'printed_text', 'rect': [419.4, 45.5, 449.0, 48.1], 'text': '\u25c0  LOAD  \u25b6'},
    {'kind': 'printed_text', 'rect': [417.0, 51.6, 451.4, 54.2], 'text': '\u25cf\u25cf INST. DOUBLES \u25cf\u25cf'},
    {'kind': 'printed_frame', 'rect': [238.4, -39.4, 413.6, 64.2], 'color': '#2a2a2c', 'note': 'glass edge'},
    {'kind': 'printed_frame', 'rect': [217.47 - 8.5, -12.47 - 8.5, 217.47 + 8.5, -12.47 + 8.5], 'color': '#2a2a2c', 'round': True, 'note': 'round bezel of the View key'},
    {'kind': 'brand_mark', 'rect': [201.2, -39.7, 232.3, -35.1], 'note': 'software logo at the top left of the pod; not drawn'},
]
for p in POD_PRINTS:
    p.update({'surface': 'screen_pod', 'section': P, 'c': 'drw', 'src': DRW}); p['rect'] = [r2(v) for v in p['rect']]
    prints.append(p)

# ---------------------------------------------------------------- top-face grilles
GRILLES = (('speaker_left', [1.55, 0.7, 195.5, 72.1], [4.3, 4.5, 193.9, 70.9]),
           ('speaker_right', [r2(W - 195.5), 0.7, r2(W - 1.55), 72.1], [r2(W - 193.9), 4.5, r2(W - 4.3), 70.9]))
for nm, R, Rp in GRILLES:
    PR('printed_fill', R, 'body', color='#0b0b0c', r=1.2, note=f'{nm.replace("_", " ")} grille (perforated metal)')
    PR('printed_pattern', Rp, 'body', step_mm=1.7, dot_mm=1.0, color='#040404',
       note='about 1.0 mm holes at 1.7 mm pitch (maker render; the drawing hatches the area)', c='photo', src=ZZT)
    PR('printed_frame', R, 'body', color='#2c2c2e', r=1.2, line_mm=0.6)

# ---------------------------------------------------------------- front, rear, ends
FC = conf('photo', 'photo', 'est', 0.6, 0.8, 0.5)
front = {
    'size_mm': [W, r2(TOPZ - SHELL)], 'z_range': [SHELL, TOPZ],
    'note': f'the front fascia runs from z {SHELL} (bottom of the upper shell) to the top face; below it the base is set back about 45 mm, except a block under the mixer that comes forward',
    'controls': [
        {'id': 'front.headphones_3_5', 'name': 'Headphones 1/8 in (3.5 mm)', 'type': 'socket', 'manual_ref': '1', 'x': 34.3, 'z': 33.5,
         'dia': 6.5, 'protrude': 0.8, 'style': 'mini_3_5', 'surface': 'front', 'conf': FC, 'src': ZZF},
        {'id': 'front.headphones_6_35', 'name': 'Headphones 1/4 in (6.35 mm)', 'type': 'socket', 'manual_ref': '1', 'x': 53.7, 'z': 37.4,
         'dia': 13.5, 'protrude': 0.8, 'style': 'trs_1_4 black', 'surface': 'front', 'conf': FC, 'src': ZZF, 'note': 'inner opening about 9 mm'},
    ],
    'prints': [
        {'kind': 'printed_box', 'rect_xz': [1.5, SHELL + 0.3, 250.0, TOPZ - 0.4], 'color': '#343437', 'note': 'left deck front, brushed dark grey', 'c': 'photo', 'src': ZZF},
        {'kind': 'printed_box', 'rect_xz': [401.8, SHELL + 0.3, W - 1.5, TOPZ - 0.4], 'color': '#343437', 'note': 'right deck front, brushed dark grey', 'c': 'photo', 'src': ZZF},
        {'kind': 'printed_box', 'rect_xz': [250.0, SHELL + 0.3, 401.8, TOPZ - 0.4], 'color': '#29292b', 'note': 'mixer front, smooth mid-dark grey; about 0.75 of the deck fronts\' brightness in the maker front image (median 57 against 76)', 'c': 'photo', 'src': ZZF},
        {'kind': 'printed_line', 'rect_xz': [28.0, 47.3, 60.0, 47.7], 'color': '#bfc0c4', 'note': 'bracket line over the two jacks with a headphone icon at x 43.8', 'c': 'photo', 'src': ZZF},
        {'kind': 'brand_mark', 'rect_xz': [262.0, 32.0, 392.0, 45.0], 'note': 'maker logo on the mixer front; not drawn', 'c': 'photo', 'src': ZZF},
    ],
}
REAR = [  # (id, name, type, x_rear_view, z, dia or (w,h), style, manual_ref, label)
    ('rear.mic', 'Microphone input (1/4 in)', 'socket', 225.5, 21.5, 12.5, 'trs_1_4 black', 9, 'MICROPHONE'),
    ('rear.main_xlr_r', 'Main out R (XLR, balanced)', 'socket', 257.0, 24.5, 22.0, 'xlr_male', 8, None),
    ('rear.main_xlr_l', 'Main out L (XLR, balanced)', 'socket', 284.0, 24.5, 22.0, 'xlr_male', 8, 'MAIN OUT'),
    ('rear.main_rca_l', 'Main out L (RCA, white)', 'socket', 308.0, 31.5, 8.0, 'rca_white', 7, None),
    ('rear.main_rca_r', 'Main out R (RCA, red)', 'socket', 308.0, 20.0, 8.0, 'rca_red', 7, None),
    ('rear.sd', 'SD card slot', 'socket', 340.0, 15.0, (22.5, 3.4), 'sd', 6, 'SD'),
    ('rear.usb_a1', 'USB-A drive port 1', 'socket', 366.0, 19.5, (7.0, 15.0), 'usb_a', 5, None),
    ('rear.usb_a2', 'USB-A drive port 2', 'socket', 378.0, 19.5, (7.0, 15.0), 'usb_a', 5, 'USB'),
    ('rear.usb_b', 'USB-B computer port', 'socket', 392.5, 20.5, (12.0, 11.0), 'usb_b_orange', 4, None),
    ('rear.dc_in', 'Power input (12 V DC)', 'socket', 408.5, 21.0, 8.0, 'dc', 2, None),
    ('rear.cable_hook', 'Power cable support (hook)', 'terminal', 410.5, 45.5, (8.0, 9.0), 'cable_hook', 3, None),
    ('rear.power', 'Power button', 'button', 421.0, 20.5, 8.0, 'metal_bezel unlit', 1, 'POWER'),
]
rear_controls = []
for cid, name, typ, xr, z, sz, st, ref, lab in REAR:
    c = {'id': cid, 'name': name, 'type': typ, 'manual_ref': str(ref), 'x': r2(W - xr), 'x_rear_view': xr, 'z': z}
    if isinstance(sz, tuple):
        c['w'], c['hgt'] = sz
        if st.startswith('usb'): c['opening'] = {'w': r2(sz[0] - 2.4), 'hgt': r2(sz[1] - 2.4)}
    else: c['dia'] = sz
    c['style'] = st; c['surface'] = 'rear'
    if typ == 'socket': c['protrude'] = 1.6
    if typ == 'button': c['protrude'] = 2.0; c['light'] = None
    if lab: c['label'] = lab; c['print_label'] = False
    if cid in ('rear.usb_a1', 'rear.usb_a2'): c['orientation'] = 'vertical'
    if cid == 'rear.dc_in': c['note'] = 'round socket in a square bezel about 8 x 10 mm'
    c['conf'] = conf('photo', 'photo', 'est', 0.8, 1.0, 0.5); c['src'] = ZZB
    rear_controls.append(c)
rear = {
    'size_mm': [W, r2(TOPZ - BASE)], 'z_range': [BASE, TOPZ],
    'note': f'the rear face runs from z {BASE} to the top face; the base is flush with it at the rear, its corners cut back where the corner feet sit. '
            'I/O order matches the guide page 32 drawing (raster).',
    'controls': rear_controls,
    'prints': [
        {'kind': 'printed_line', 'rect_xz_rear_view': [212.0, 10.5, 416.0, 10.8], 'color': '#d9d9db', 'note': 'label strip top rule', 'c': 'photo', 'src': ZZB},
        {'kind': 'label_strip', 'z': [7.5, 10.5], 'groups': [
            {'text': 'MICROPHONE', 'x_rear_view': [212.0, 237.8]}, {'text': 'MAIN OUT', 'x_rear_view': [239.6, 319.5]},
            {'text': 'SD', 'x_rear_view': [320.5, 356.0]}, {'text': 'USB', 'x_rear_view': [358.0, 400.0]},
            {'text': '12.0V \u2393 3.0A', 'x_rear_view': [402.0, 416.0], 'plain': True}],
         'note': 'white legend strip under the I/O, split into groups (drawn by extra.js on the base)', 'c': 'photo', 'src': ZZB},
        {'kind': 'printed_lines', 'x_rear_view': [238.7, 321.0, 357.5], 'z': [12.0, 30.0], 'color': '#55565a', 'note': 'thin separator lines between the I/O groups', 'c': 'photo', 'src': ZZB},
        {'kind': 'printed_pattern', 'rect_xz_rear_view': [327.0, 39.0, 405.0, 49.0], 'rows': 3, 'note': 'vent slots, 3 rows at z 40.5 / 44 / 47.5', 'c': 'photo', 'src': ZZB},
        {'kind': 'brand_mark', 'rect_xz_rear_view': [15.0, 28.0, 118.0, 44.0], 'note': 'software logo, viewer\'s left; not drawn', 'c': 'photo', 'src': ZZB},
        {'kind': 'brand_mark', 'rect_xz_rear_view': [515.0, 28.0, 635.0, 43.0], 'note': 'model logo, viewer\'s right; not drawn', 'c': 'photo', 'src': ZZB},
    ],
    'screen_pod_rear': {
        'note': 'rear face of the screen pod: a 25.5 mm band square to the 19.7 deg top, from the rear top edge (y -48.4, z 99.1) down and back to y -57.0, z 75.1; '
                'the pod underside runs forward from there, parallel to the top, to the body rear top edge',
        'screws': {'count': 4, 'where': 'pod underside, about y -44', 'x': [224.0, 288.0, 363.0, 440.0], 'y': -44.0, 'c': 'photo', 'src': UNDER, 'note': 'underside photo at about 1.13 px/mm; tol 3 mm'},
        'prints': [{'kind': 'brand_mark', 'rect_xz_rear_view': [245.0, 82.0, 410.0, 97.0], 'note': 'maker logo on the pod back; not drawn'}],
        'c': 'photo', 'src': ZZB},
}
left_panel = {'size_mm': [D, TOPZ], 'controls': [], 'prints': [
    {'kind': 'brand_mark', 'rect_yz': [110.0, 30.0, 230.0, 46.0], 'note': 'maker lettering on the end face (seen only through a clear cover); position estimated; not drawn', 'c': 'est', 'src': SIDE}],
    'note': f'plain end face: upper shell z {SHELL} to {TOPZ}, base set back about 47 mm below it'}
right_panel = {'size_mm': [D, TOPZ], 'controls': [], 'prints': [
    {'kind': 'brand_mark', 'rect_yz': [105.0, 30.0, 225.0, 46.0], 'note': 'model lettering on the end face; position estimated; not drawn', 'c': 'est', 'src': ZZR}],
    'note': 'plain end face'}

# ---------------------------------------------------------------- body
V = lambda v, c, src, note=None, **kw: dict({'v': v, 'c': c, 'src': src}, **({'note': note} if note else {}), **kw)
body = {
    'published': {
        'width_mm': [V(678.2, 'pub', PP, '26.7 in, maker product page line 130 (also Guitar Center line 180, Long & McQuade line 180 "67.82 cm", Thomann line 166 "678 mm"; devices.json uses this)'),
                     V(652.8, 'pub', SPEC, '25.7 in, user guide v5.4.0 p.109 technical data; metric line 65.2 cm')],
        'depth_mm': V(391.2, 'pub', PP, '15.4 in (maker page line 130 and guide p.109 "39.1 cm"; Thomann 391 mm)'),
        'height_mm': [V(99.1, 'pub', PP, '3.9 in (maker page and guide); Thomann 99 mm'), V(98.0, 'pub', SPEC, 'guide metric line 9.8 cm')],
        'weight_kg': [V(4.58, 'pub', PP, '10.1 lb, maker page line 131'), V(4.8, 'pub', SPEC, '10.6 lb / 4.8 kg, guide p.109'),
                      V(4.6, '3p', GC, '10.14 lb (Guitar Center line 181, Long & McQuade line 181 "4.6 kg (10.14 lb)", Thomann line 167, bonedo line 342)')],
        'conflicts': [
            'Width: the maker product page (and the retailers that copy it) say 26.7 in / 678.2 mm; the maker user guide says 25.7 in / 65.2 cm. '
            'Both kept. Our measurements agree with the guide: the to-scale drawing, scaled only by the published depth, gives 651.7 mm (-0.17 % against 25.7 in, -3.9 % against 26.7 in); '
            'the published 6 in jog measures 152.8 mm on the same scale (+0.26 %; at 678.2 mm wide it would be 159 mm); bonedo measured "65 x 40 cm" with a folding rule (line 342). '
            '26.7 in is most likely a typo for 25.7 in. The model uses 651.7 mm.',
            'Weight: 10.1 lb (maker page) / 10.6 lb, 4.8 kg (guide) / 10.14 lb, 4.6 kg (Guitar Center, Long & McQuade, Thomann, bonedo). Not resolved.',
            'Height: 3.9 in (99.1 mm) and 9.8 cm in the same guide table; the elevations give 98.3 to 98.6 mm at the pod top (tol about 1 mm).',
        ],
    },
    'measured': {
        'top_face_width_mm': V(W, 'drw', DRW, 'drawing x scale SX = 1.295319 mm/pt; body 41.22 to 544.32 pt'),
        'top_face_depth_mm': V(D, 'drw', DRW, 'main body only, rear edge to front edge; the screen pod overhangs 57.0 mm behind it'),
        'overall_depth_mm': V(391.2, 'drw', DRW, 'pod rear to front edge; this is the published depth, used to set the drawing y scale (SY = 1.288028 mm/pt)'),
        'drawing_anisotropy': V(1.00566, 'drw', DRW, 'every circle on page 28 is 0.566 % taller than wide (28 jog rings 1.0054-1.0062; corrected callout bubbles 0.997-1.000); the page-23 drawing of the 4-deck sibling is isotropic'),
        'top_face_above_desk_mm': V(TOPZ, 'photo', ZZF, 'maker front and rear elevations, about 6.37-6.41 px per mm, nearly level camera; tol 1.0 mm'),
        'upper_shell_bottom_mm': V(SHELL, 'photo', ZZF, f'the upper shell (z {SHELL} to {TOPZ}) carries the top plate and the front fascia'),
        'base_mm': {'z0': BASE, 'z1': SHELL, 'inset_sides': 47.0, 'inset_front': 44.0, 'inset_rear': 0.0, 'corner_chamfer_mm': 6.0, 'c': 'photo', 'src': UNDER,
                    'note': 'a lower base box, set back about 45-49 mm at the ends and 42-48 mm at the front, flush at the rear (underside photo at about 1.13 px/mm plus front and rear elevations)'},
        'pod_rear_top_above_desk_mm': V(99.1, 'pub', PP, 'the published 3.9 in height is the pod top; the front elevation gives 98.3-98.6 mm'),
        'pod_tilt_deg': V(TILT, 'drw', DRW, 'round pod keys drawn with d/w 0.938-0.944 (19.2-20.4 deg, mean 19.9) and the LCD 89.0 mm deep in plan (19.1 deg if it is the 94.2 mm window of the sibling); 19.7 deg puts the rear top edge at the published 99.1 mm'),
        'pod_front_above_top_mm': V(POD_FRONT_H, 'est', DRW, 'from the tilt and the 44.1 mm rear height'),
        'pod_profile_yz': {'points': [[72.0, TOPZ], [72.0, TOPZ + POD_FRONT_H], [POD_REAR_TOP_Y, r2(TOPZ + podh(POD_REAR_TOP_Y))],
                                      [POD_REAR_Y, 75.1], [0.0, r2(75.1 - 57.0 * T)]], 'thickness_mm': 25.5,
                           'c': 'drw', 'src': DRW, 'note': 'plan lines at y -57.0 (rear), -48.4 (rear top edge), -45.9 (edge round); rear and slab shape from the rear elevation and the rear pod photo (Thomann 17688718)'},
        'tallest_part_above_top_mm': V(r2(podh(POD_REAR_TOP_Y)), 'drw', DRW, 'screen pod rear top edge'),
        'scale_checks': [
            'Width: the drawing scaled by the published 391.2 mm depth gives 651.67 mm, against the guide\'s 25.7 in / 65.2 cm (-0.17 % / -0.05 %) and the product page\'s 26.7 in (-3.9 %).',
            'Jog platter: 152.8 mm against the published 6 in (152.4 mm, Equipboard line 108), +0.26 %. Recess 165.8 and top 142.7 mm match the 4-deck sibling (165.7 / 142.5).',
            'Body depth: 334.2 mm in the drawing against 333.7 mm in the maker top render scaled the same way (0.15 %); width / body depth 1.950 in both.',
            'Maker top render (zZounds 4004 x 2469): body 3880 px wide, 5.954 px per mm at 651.67 mm, the same render scale as the sibling\'s 5.952; at 678.2 mm it would be 5.72.',
            'Height: front elevation scaled by 651.7 mm gives the pod top at 98.3-98.6 mm (published 99.1); scaled by 678.2 mm it would be about 102.6 mm.',
            'bonedo review: "Der Zollstock misst 65 x 40 cm" (line 342).',
            'Screen: LCD window 151.2 mm wide against 150.8 mm active width of a 7 in 16:10 panel (+0.3 %).',
            'Fader scales: channel 44.9 mm, crossfader 44.9 mm, pitch 99.9 mm (no published travel; consistent with 45 / 45 / 100 mm parts).',
        ],
    },
    'silhouette_top': {'shape': 'rectangle with a raised screen pod overhanging the rear centre', 'corner_radius_mm': V(4.0, 'est', ZZT),
                       'pod': {'x0': 196.9, 'x1': 454.7, 'y0': POD_REAR_Y, 'y1': POD_FRONT_Y, 'c': 'drw', 'src': DRW}},
    'modules': [
        {'id': 'speaker_left', 'rect': [1.55, 0.7, 195.5, 72.1], 'note': 'left speaker grille over a 2.25 in driver', 'pcb': None},
        {'id': 'speaker_right', 'rect': [r2(W - 195.5), 0.7, r2(W - 1.55), 72.1], 'note': 'right speaker grille', 'pcb': None},
        {'id': 'deck_left', 'rect': [1.5, 72.3, 249.7, 332.7], 'color': '#222224', 'note': 'brushed dark-grey deck plate', 'pcb': 'top left PCB TWPC20C01602 (3p)'},
        {'id': 'mixer', 'rect': [250.3, 72.3, 401.5, 332.7], 'color': '#151516', 'note': 'black mixer plate', 'pcb': 'mixer top right PCB TWPC20C01701 (3p)'},
        {'id': 'deck_right', 'rect': [402.1, 72.3, r2(W - 1.5), 332.7], 'color': '#222224', 'note': 'the right deck is the left deck moved 401.2 mm to the right, not mirrored'},
        {'id': 'screen_pod', 'rect': [196.9, POD_REAR_Y, 454.7, POD_FRONT_Y], 'note': f'tilted {TILT} deg; 7 in touch screen, view/menu/lighting keys left, browse section right'},
    ],
    'seams': [{'x': 250.0, 'y0': 72.3, 'y1': 333.0, 'width_mm': 0.6}, {'x': 401.8, 'y0': 72.3, 'y1': 333.0, 'width_mm': 0.6},
              {'y': 72.3, 'x0': 1.5, 'x1': 196.9, 'width_mm': 0.6}, {'y': 72.3, 'x0': 454.7, 'x1': r2(W - 1.5), 'width_mm': 0.6}],
    'end_caps': None,
    'front_fascia': {'z0': SHELL, 'z1': TOPZ, 'note': 'brushed dark-grey fronts under the decks, black front under the mixer with the maker logo', 'c': 'photo', 'src': ZZF},
    'mixer_front_lip': {'x0': 255.0, 'x1': 396.8, 'z0': BASE, 'z1': SHELL, 'depth_mm': 47.0, 'setback_mm': 1.5, 'chamfer_mm': 5.0,
                        'screws_x': [280.9, 370.9], 'screw_z': 18.5, 'c': 'photo', 'src': UNDER,
                        'note': 'under the mixer the base comes forward almost to the front, with two screws and cut lower corners (underside photo: x 257-399 at 1.13 px/mm, set symmetric about the mixer centre 325.9; front elevation: screws at x 279.5 / 369.5, set symmetric); drawn by extra.js'},
    'feet': {
        'count': 6, 'shape': 'four tall round corner pucks plus two short round pads under the centre of the base',
        'diameter_mm': V(56.0, 'photo', UNDER, 'corner pucks; 55.5 mm in the front elevation'), 'height_mm': V(SHELL, 'photo', ZZF, 'corner pucks reach from the desk to the upper shell'),
        'centres_mm': [{'x': 36.5, 'y': 35.5}, {'x': r2(W - 36.5), 'y': 35.5}, {'x': 36.5, 'y': 303.6}, {'x': r2(W - 36.5), 'y': 303.6}],
        'centre_pads': {'diameter_mm': 40.0, 'height_mm': BASE, 'centres_mm': [{'x': 325.8, 'y': 42.6}, {'x': 325.8, 'y': 261.5}],
                        'c': 'photo', 'src': UNDER, 'note': 'under the base; drawn by extra.js'},
        'conf': {'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 4.0, 'size': 4.0}}, 'src': UNDER,
        'part': {'v': 'rubber foot RU0730609', 'c': '3p', 'src': IP},
    },
    'underside': {'note': 'flat base with vents and a label (unreadable at 800 px); six feet; four screws under the pod overhang', 'c': 'photo', 'src': UNDER},
    'side_insets': [],
    'top_plate_finish': {'decks': 'brushed dark-grey metal look (fine horizontal streaks; extra.js adds them to the printed top)', 'mixer': 'matte black',
                         'speakers': 'black perforated grilles', 'pod': 'matte black with a glass screen', 'c': 'photo', 'src': ZZT},
    'engine': {'body_color': '#151516', 'top_color': '#141415', 'face_color': '#161617', 'legend_color': '#e8e8ea', 'legend_dim_color': '#a2a3a7',
               'top_roughness': 0.7, 'body_roughness': 0.65,
               'note': 'renderer hints only; extra.js adds the base, mixer block, centre pads, pod slab, pod-key tilt, pod print, pad light bars, jog fins and centre graphics, deck brushing and the rear strip'},
}

materials = [
    {'part': 'housing (upper shell and base)', 'material': {'v': 'plastic', 'c': 'est', 'src': ZZT}, 'finish': 'matte black', 'color': '#19191a'},
    {'part': 'deck plates', 'material': {'v': 'brushed-look plate (metal or printed, not confirmed)', 'c': 'photo', 'src': ZZT}, 'finish': 'fine horizontal brushing', 'color': '#2d2d2f'},
    {'part': 'mixer plate', 'material': {'v': 'not confirmed', 'c': 'est', 'src': ZZT}, 'finish': 'matte black', 'color': '#1b1b1c'},
    {'part': 'speaker grilles', 'material': {'v': 'perforated metal', 'c': 'photo', 'src': TH_TOP}, 'finish': 'black', 'color': '#101011'},
    {'part': 'platters', 'material': {'v': 'plastic top with a metal-look ring', 'c': 'photo', 'src': ZZT}, 'finish': 'satin black, bright thin ring, printed centre', 'color': '#131314'},
    {'part': 'knobs', 'material': {'v': 'rubberised plastic', 'c': 'est', 'src': ZZT}, 'finish': 'black, ribbed; grey caps on the channel level, mic level and sweep FX knobs (spare parts list KNOB(GRAY) PT11106800)', 'color': '#1e1e20'},
    {'part': 'pads', 'material': {'v': 'rubber (dual-layer pads, maker page line 66)', 'c': 'pub', 'src': PP}, 'finish': 'dark grey with an RGB light bar near the rear edge', 'color': '#232325'},
    {'part': 'fader caps', 'material': {'v': 'plastic', 'c': 'est', 'src': ZZT}, 'finish': 'black with a white line', 'color': '#19191b'},
    {'part': 'screen pod', 'material': {'v': 'plastic with glass touch screen', 'c': 'photo', 'src': ZZT}, 'finish': 'matte black', 'color': '#141415'},
]

S_ = lambda v, src=SPEC, c='pub', note=None: V(v, c, src, note)
specs = {
    'release': {'announced': S_('2022-11-02', DJTT, '3p', 'DJTechTools post dated 2022-11-02; bonedo test dated 2022-11-03; Thomann "erhaeltlich seit November 2022" (line 173-174)'),
                'note': 'devices.json gives 2023; the unit was announced and on sale in November 2022'},
    'price': [S_('$1,099.00', GC, '3p', 'Guitar Center line 123'), S_('999 EUR', TH, '3p', 'Thomann line 224 (2024 snapshot)'),
              S_('1,099 EUR street price on 2022-11-05; 1,319.99 EUR RRP', BON, '3p', 'bonedo lines 559 and 577')],
    'software': [S_('Engine DJ OS (standalone)', PP), S_('Serato DJ Pro (licence included)', 'raw/pages/serato_hardware_sclive2.txt', '3p'),
                 S_('VirtualDJ (licence required)', 'raw/pages/virtualdj_manual_sclive2_index.txt', '3p')],
    'decks': 2, 'channels': 2,
    'pads': S_('4 dual-layer performance pads per deck; Bank opens slots 5-8; Hot Cue, Auto Loop, Manual Loop, Roll (maker page line 68); Slicer and Slicer Loop too (Guitar Center line 142)', PP),
    'jog': {'diameter_in': S_(6, EB, '3p', 'Equipboard line 108 "Dual 6-inch jog wheels"'), 'touch': 'capacitive (guide p.30 item 31)',
            'display': S_('none: "beim kleinen SC Live 2 zwar auf integrierte Displays verzichten muss"', BON, '3p', 'bonedo line 477; djcity.com.au line 62 says the jogs show deck info, which copies the 4-deck text and is wrong for this unit'),
            'measured_mm': V(152.8, 'drw', DRW)},
    'displays': {'main': S_('7 in multi-gesture touchscreen', PP, note='maker page line 36')},
    'faders': {'channel_mm': V(44.9, 'drw', DRW, 'printed scale; no published travel'), 'crossfader_mm': V(44.9, 'drw', DRW), 'pitch_mm': V(99.9, 'drw', DRW)},
    'fx': [S_('4 Sweep FX: Filter, Noise, Echo, Wash Out', FEAT, note='guide p.29 item 24'), S_('13 assignable BPM FX', PP, note='maker page line 64')],
    'speakers': {'frequency_response': S_('20 Hz - 20 kHz, +/- 1 dB', PP, note='maker page line 118'),
                 'driver': V('2.25 in, 10 W, 8 ohm full range (spare part SPK2R20100801) plus a 2.25 in passive radiator (SPK-PASSIVE010)', '3p', IP)},
    'audio': {
        'bit_depth': S_('24 bit, 44.1 kHz'), 'frequency_response': S_('20 Hz - 20 kHz, +/- 0.5 dB'), 'dynamic_range': S_('> 110 dB (1 kHz, 0 dBFS, A-weighted)'),
        'snr': S_('> 92 dB (A-weighted)'), 'channel_separation': S_('106 dB (1 kHz, unity)'), 'thd_mic': S_('0.0035 % (1 kHz, unity)'),
        'mic_input': [S_('110 mVrms'), S_('-40 dBV (unity), -60 dBV (minimum)', PP, note='maker page lines 113-114')],
        'main_balanced': S_('+18 dBu maximum'), 'main_unbalanced': S_('+15 dBu maximum'), 'headphones': S_('452 mW @ 32 ohm, 25 mW @ 590 ohm')},
    'network': {'wifi': S_('2.4 / 5 GHz 802.11a/b/g/n/ac, +17 dBm'), 'bluetooth': S_('5.0; audio in and out (maker page line 48)')},
    'power': {'input': S_('12 V DC 3 A, centre positive, external adapter', PP, note='maker page line 128'), 'adapter_mains': S_('100-240 VAC, 50/60 Hz', PP)},
    'media': S_('SD / SDHC / SDXC card, 2 USB-A mass-storage ports; exFAT, FAT32'),
    'box_contents': [S_('quick start guide, DC power supply, USB cable, display cleaning cloth, safety and warranty manual', GC, '3p', 'Guitar Center lines 198-203'),
                     S_('power adapter, USB cable, display cleaning cloth', TH, '3p', 'Thomann line 168')],
    'variants': 'none found',
}
io = [
    {'panel': 'front', 'id': 'front.headphones_3_5', 'type': 'trs_3_5', 'role': 'headphones', 'count': 1},
    {'panel': 'front', 'id': 'front.headphones_6_35', 'type': 'trs_6_35', 'role': 'headphones', 'count': 1},
    {'panel': 'rear', 'id': 'rear.mic', 'type': 'trs_6_35', 'role': 'microphone input', 'count': 1},
    {'panel': 'rear', 'id': 'rear.main_xlr', 'type': 'xlr_male', 'role': 'main out, balanced', 'count': 2},
    {'panel': 'rear', 'id': 'rear.main_rca', 'type': 'rca_pair', 'role': 'main out, unbalanced', 'count': 1},
    {'panel': 'rear', 'id': 'rear.sd', 'type': 'sd', 'role': 'SD / SDHC / SDXC music source', 'count': 1},
    {'panel': 'rear', 'id': 'rear.usb_a', 'type': 'usb_a', 'role': 'USB drives', 'count': 2},
    {'panel': 'rear', 'id': 'rear.usb_b', 'type': 'usb_b', 'role': 'computer (controller mode)', 'count': 1},
    {'panel': 'rear', 'id': 'rear.dc_in', 'type': 'dc_barrel', 'role': '12 V 3 A power', 'count': 1},
    {'panel': 'rear', 'id': 'rear.power', 'type': 'push_button', 'role': 'power', 'count': 1},
]
internals = {
    'known': [
        {'v': '7 in CTP + TFT assembly OTUMOH9522MD-T (same part as the 4-deck sibling)', 'c': '3p', 'src': IP},
        {'v': 'main PCB integration assembly TWPC21C01401 (board photo marked INM-JP20); top left PCB TWPC20C01602; mixer top right PCB TWPC20C01701; antenna PCB OTDB1EM60-I0300', 'c': '3p', 'src': IP},
        {'v': 'speaker 2.25 in 10 W 8 ohm SPK2R20100801; passive radiator SPK-PASSIVE010', 'c': '3p', 'src': IP},
        {'v': 'knobs: KNOB(GRAY) PT11106800, KNOB(BLACK) PT11106799, PT11106786, PT11106821, PT1110678201, small PT1110678002', 'c': '3p', 'src': IP},
        {'v': 'printed key caps (IN/OUT, CENSOR, CUE, LIGHTING, MENU, ON, <<, ...), pad rubber RU1110622203, power button PT1110680501', 'c': '3p', 'src': IP},
        {'v': 'rubber foot RU0730609; adapter SPSAFSP036RHBN3', 'c': '3p', 'src': IP},
    ],
    'under_fader_plate': 'not known for this unit (no teardown found)',
    'not_known': ['FCC ID (the download run guessed Y4O-JP20 from the board marking; not confirmed)', 'processor and RAM', 'screw count and positions',
                  'speaker and radiator positions under the grilles (assumed one driver and one radiator under each)'],
}
models_3d = {'exact': None, 'nearest': [], 'searched': ['Sketchfab API ("sc live 2": 1 unrelated hit; "denon sc live", "sclive2": 0)', 'CGTrader (403)', 'TurboSquid (403)', 'GrabCAD (no results)', 'Thingiverse (no results)', 'web search for SC Live 2 3D model / STL (nothing relevant)'], 'searched_src': 'raw/NOT-FOUND.md section 6 (download run, 2026-12-17/18)', 'note': 'no model of this unit exists in any source the download run searched; nothing was downloaded, imported or traced (brief rule)',
             'technique_refs': 'engine display part with tilt_deg / raise_mm; model/extra.js for the pod slab, base and jog details (adapted from the sibling sc-live-4)'}

# reference files from raw/sources.json (all kept, data only)
src = json.load(open(os.path.join(HERE, 'raw', 'sources.json')))
reference_files = []
for e in src:
    if not e.get('file'): continue
    r = {k: e.get(k) for k in ('file', 'url', 'page_url', 'kind', 'view', 'source_type', 'owner', 'pixels', 'notes') if e.get(k) is not None}
    r['file'] = 'raw/' + r['file'] if not r['file'].startswith('raw/') else r['file']
    reference_files.append(r)
used = {GUIDE: 'measuring source: page 28 vector top drawing (11,624 paths), pages 28-31 feature text, page 32 rear (raster), p.109 specs',
        ZZT: 'best straight-on top; verification overlay; camera solve', ZZF: 'front elevation: heights, headphone jacks, mixer block', ZZB: 'rear elevation: every rear socket',
        UNDER: 'feet and base', TH_TOP: 'real-photo check of colours and layout; camera solve', TH_POD: 'pod slab profile and underside screws', SIDE: 'only side view (through a clear cover)'}
for r in reference_files:
    if r['file'] in used: r['used_for'] = used[r['file']]
reference_links = [
    {'url': e.get('url') or e.get('page_url'), 'kind': e.get('kind'), 'owner': e.get('owner'), 'notes': e.get('notes')}
    for e in src if not e.get('file') and (e.get('url') or e.get('page_url'))
]
gaps = [
    'Width conflict 678.2 mm (product page 26.7 in) against 652.8 mm (guide 25.7 in): measurements back the guide; not confirmed by the maker.',
    'No published fader travel: 45 / 45 / 100 mm are from the drawing scales.',
    'Knob, key and fader-cap heights are read off the front elevation with about 1.5 mm uncertainty (the camera looks slightly down); jog 17.3 mm and pod 44.1 mm are measured.',
    'Pod tilt (19.7 deg) comes from foreshortening in the drawing plus the published height, not a published figure.',
    'Base inset (45-49 mm), the mixer block and the six feet are read off one 800 px underside photo; tol about 4 mm.',
    'End faces: only one side view exists, through a clear dust cover; the lettering positions are estimates.',
    'Weight conflict 10.1 / 10.14 / 10.6 lb not resolved.',
    'Speaker and radiator positions under the grilles, PCB outlines and base screw positions are not known (the four pod-underside screws are read off the 800 px underside photo).',
    'Rear socket sizes are photo estimates (tol about 1 mm); the guide page 32 rear drawing is raster only.',
    'Jog centre graphics (silver ring, 48-bar ring) are read off the maker render; whether the bar ring is printed or lit is not confirmed.',
    'Pad light-bar colours are the render defaults (all blue), not a fixed scheme.',
]

dossier = {
    'schema_version': '1.1', 'id': 'sc-live-2', 'generated': datetime.date.today().isoformat(),
    'identity': {'brand': 'Denon DJ', 'model': 'SC LIVE 2', 'maker': 'inMusic Brands (Denon DJ)', 'category': 'standalone DJ system', 'decks': 2, 'mixer_channels': 2,
                 'year_released': V(2022, '3p', DJTT, 'announced 2022-11-02; devices.json says 2023'),
                 'item_no': None,
                 'naming': 'Show as "in the style of a 2-deck standalone DJ system with speakers"; never as the maker\'s or as affiliated.',
                 'sibling': 'SC LIVE 4 (4-deck version, same platform; dossier sc-live-4)',
                 'variants': []},
    'coordinate_system': {'units': 'mm', 'top': 'origin at the rear-left corner of the main top face seen from above, DJ at the bottom; x right, y toward the DJ. The screen pod overhangs the rear, so its y values are negative.',
                          'screen_pod': f'pod controls give plan x, y of their base; base_z is the tilted pod surface height above the top face at that point; tilt {TILT} deg toward the DJ',
                          'front': 'x as on top, z up from the desk', 'rear': 'x in the unit frame; x_rear_view from the viewer\'s left looking at the back; z up from the desk',
                          'left_panel': 'y as on top, z up from the desk', 'right_panel': 'y as on top, z up from the desk',
                          'heights': f'h is height above the top face; the top face is {TOPZ} mm above the desk'},
    'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party (in the saved page text)',
                        'drw': 'measured on the maker\'s to-scale vector drawing (guide v5.4.0 p.28), scaled so the overall depth is the published 15.4 in, with the drawing\'s 0.566 % x/y difference corrected',
                        'photo': 'measured on a maker render or photo scaled by the drawing', 'est': 'estimate', 'mem': 'model memory, not checked'},
    'body': body, 'materials': materials, 'specs': specs, 'io': io,
    'top_panel': {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': prints,
                  'print_source': 'legends and frames re-set as text and shapes from the drawing positions; brand_mark zones left blank'},
    'left_panel': left_panel, 'right_panel': right_panel, 'front_panel': front, 'rear_panel': rear,
    'internals': internals, 'models_3d': models_3d, 'reference_files': reference_files, 'reference_links': reference_links, 'gaps': gaps,
}
json.dump(dossier, open(os.path.join(HERE, 'dossier.json'), 'w'), indent=1, ensure_ascii=False)
print('controls', len(controls), 'prints', len(prints), 'rear', len(rear_controls), 'files', len(reference_files), 'links', len(reference_links))
