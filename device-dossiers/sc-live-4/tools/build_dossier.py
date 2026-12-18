"""Write dossier.json for the 4-deck standalone unit (sc-live-4) from the measurements in this file.

usage: python3 -I tools/build_dossier.py            (run from the device folder)

Every number below was read by our own scripts (tools/vec_shapes.py, tools/blobs.py, tools/clean_render.py,
tools/region.py) off the maker's vector top drawing in the v5.4.0 user guide, page 23, scaled so the outer
width equals the published 28.3 in (718.8 mm): 1.405938 mm per pt, origin pt (44.28, 148.26). Front, rear and
heights come from the zZounds maker elevations (about 5.96 px per mm). Raw files are only read, never run.
"""
import json, math, os, datetime

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GUIDE = 'raw/manuals/engine-os-user-guide-prime-sclive-v5.4.0.pdf'
DRW = GUIDE + '#page=23'
FR = GUIDE + '#page=27'
SPEC = GUIDE + '#page=107'
SPEC2 = GUIDE + '#page=108'
ZZT = 'raw/photos-retailer/zzounds_SCLIVE4_Top_Web_852909.jpg'
ZZF = 'raw/photos-retailer/zzounds_SCLIVE4_Front_Web_852909.jpg'
ZZB = 'raw/photos-retailer/zzounds_SCLIVE4_Back_Web_852909.jpg'
UNDER = 'raw/photos-retailer/thomann_17668453_800.jpg'
TH_TOP = 'raw/photos-retailer/thomann_17691208_800.jpg'
PP = 'raw/pages/denondj_sclive4_product-page.txt'
W, D = 718.8, 345.4
TOPZ = 56.0
TILT = 19.0
T = math.tan(math.radians(TILT))
POD_FRONT_Y, POD_FRONT_H = 70.85, 2.0
RDX = 468.7  # the right deck is the left deck moved right by this much (not mirrored)

def r2(v): return round(v, 2)
def podh(y):  # height of the tilted screen-pod surface above the top face at plan position y
    return r2(POD_FRONT_H + (POD_FRONT_Y - y) * T)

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

def box_text(rect, text, section, dark=True):
    return PR('printed_box', rect, section, text=text, color='#d9d9db' if dark else '#ffffff', text_color='#121214', r=0.4)

def frame_text(rect, t, section, size=1.7):
    PR('printed_frame', rect, section, r=0.4, color='#d9d9db', line_mm=0.3)
    return PR('printed_text', rect, section, text=t, text_size=size)

def text(x, y, w, h, t, section, size=None, color=None, align=None):
    kw = {'text': t}
    if size: kw['text_size'] = size
    if color: kw['color'] = color
    if align: kw['align'] = align
    return PR('printed_text', [x - w / 2, y - h / 2, x + w / 2, y + h / 2], section, **kw)

KNOB_SCALE = {'dots': 11, 'gap_mm': 1.4, 'note': 'printed dot scale from MIN to MAX (drawing)'}

# ---------------------------------------------------------------- decks
PAD_COLS = {
    'left': [['#2f6df2', '#9a45f0', '#2f6df2', '#ef3434'], ['#9a45f0', '#f0782a', '#1fb9bf', '#9a45f0']],
    'right': [['#ef3434', '#2f6df2', '#9a45f0', '#2f6df2'], ['#9a45f0', '#1fb9bf', '#f0782a', '#9a45f0']],
}

def deck(side):
    dx = 0.0 if side == 'left' else RDX; sec = 'deck_' + side; n1, n2 = ('1', '3') if side == 'left' else ('2', '4')
    X = lambda x: x + dx
    def K(name): return f'{sec}.{name}'
    C(K('auto_loop'), sec, 'encoder', 'Auto Loop / Loop Move (push encoder)', X(23.43), 93.94, 54,
      dia=20.0, ring_dia=24.3, skirt_dia=24.3, top_dia=14.0, h=21.0, shape='round', style='encoder',
      label='\u25cf AUTO LOOP', sublabel='SIZE', function='turn: auto loop size; press: loop on/off; Shift-turn: loop move',
      cf=conf(h='photo', th=2.0))
    box_text([X(12.6), 110.9, X(34.4), 114.1], 'MOVE', sec)
    for nm, x, t in (('loop_in', 14.6, 'IN'), ('loop_out', 32.33, 'OUT')):
        C(K(nm), sec, 'button', f'Loop {t}', X(x), 123.93, 55, w=12.7, d=8.7, face={'w': 10.4, 'd': 6.3}, h=3.0,
          shape='rounded_rect', style='legend', cap_text=t, cap_color='#2a2a2c', light='#ececee', corner_r=1.4)
    text(X(23.45), 132.6, 26, 2.4, 'MANUAL LOOP', sec, 1.9)
    C(K('censor'), sec, 'button', 'Censor / Reverse', X(23.43), 147.9, 46, w=23.5, d=13.5, face={'w': 21.1, 'd': 11.2}, h=3.0,
      shape='rounded_rect', style='legend', cap_text='CENSOR', cap_color='#2a2a2c', light='#ececee', corner_r=1.6)
    box_text([X(12.6), 156.2, X(34.4), 159.5], 'REVERSE', sec)
    C(K('deck_select'), sec, 'button', f'Deck {n1}/{n2} select', X(23.43), 188.32, 34, dia=12.9, ring_outer_dia=17.0, hole_dia=13.8,
      h=3.0, shape='round', style='round_legend', cap_text='DECK', light='#ececee')
    PR('printed_frame', [X(11.4), 173.4 + 2.5, X(35.5), 203.4 - 2.5], sec, r=1.5, color='#d9d9db', line_mm=0.35)
    text(X(23.3), 173.3, 5, 3.4, n1, sec, 3.0)
    text(X(23.3), 203.0, 5, 3.4, n2, sec, 3.0)
    for nm, x, ic, ref in (('track_skip_back', 13.96, 'arrow_left', 35), ('track_skip_fwd', 32.89, 'arrow_right', 36)):
        C(K(nm), sec, 'button', 'Track skip ' + ('back' if 'back' in nm else 'forward') + ' / search', X(x), 226.03, ref,
          dia=10.0, hole_dia=10.9, h=3.0, shape='round', style='round_legend', cap_icon=ic, light='#ececee',
          note='cap shows |<< and >>| (drawn as arrows)')
    text(X(23.45), 217.4, 26, 2.4, 'TRACK SKIP', sec, 1.9)
    box_text([X(11.1), 234.8, X(35.7), 238.0], 'SEARCH', sec)
    for nm, x, ic in (('beat_jump_back', 13.96, 'arrow_left'), ('beat_jump_fwd', 32.89, 'arrow_right')):
        C(K(nm), sec, 'button', 'Beat jump ' + ('back' if 'back' in nm else 'forward'), X(x), 250.98, 37,
          dia=10.0, hole_dia=10.9, h=3.0, shape='round', style='round_legend', cap_icon=ic, light='#ececee',
          note='cap shows a curved arrow (drawn as a plain arrow)')
    text(X(23.45), 242.3, 26, 2.4, 'BEAT JUMP', sec, 1.9)
    box_text([X(10.9), 259.6, X(35.9), 262.9], 'SIZE', sec)
    C(K('cue'), sec, 'button', 'Cue', X(23.45), 285.7, 38, w=26.5, d=21.6, hole={'w': 29.8, 'd': 24.9}, h=3.5,
      shape='rounded_rect', style='framed', cap_text='CUE', light='#f4f4f6', corner_r=1.8)
    box_text([X(10.9), 300.5, X(35.9), 303.7], '|\u25c0', sec)
    C(K('play_pause'), sec, 'button', 'Play / Pause', X(23.45), 322.16, 39, w=26.5, d=21.6, hole={'w': 29.8, 'd': 24.9}, h=3.5,
      shape='rounded_rect', style='framed_icon', cap_icon='play_pause', light='#22d36a', corner_r=1.8)
    # pad-mode row
    for nm, x, cap, ref in (('shift', 74.65, 'SHIFT', 47), ('pad_mode_cue', 91.45, 'CUE', 49), ('pad_mode_loop', 108.3, 'LOOP', 50),
                            ('pad_mode_roll', 125.12, 'ROLL', 51), ('pad_mode_slicer', 141.9, 'SLICER', 52),
                            ('param_left', 158.7, '\u25c0', 53), ('param_right', 175.55, '\u25b6', 53)):
        st = 'framed' if nm == 'shift' else 'legend'
        c = C(K(nm), sec, 'button', {'shift': 'Shift', 'param_left': 'Parameter left', 'param_right': 'Parameter right'}.get(nm, f'Pad mode: {cap.title()}'),
              X(x), 276.2, ref, w=12.7, d=8.7, face={'w': 10.3, 'd': 6.4}, h=3.0, shape='rounded_rect', style=st, cap_text=cap,
              light='#f4f4f6', corner_r=1.3)
        if st == 'legend': c['cap_color'] = '#252527'
        if nm.startswith('param'): c.pop('cap_text'); c['cap_icon'] = 'arrow_left' if nm.endswith('left') else 'arrow_right'
    # pads
    xs = [80.45, 110.2, 139.95, 169.68]; ys = [298.3, 324.03]
    for r, y in enumerate(ys):
        for i, x in enumerate(xs):
            C(K(f'pad_{r * 4 + i + 1}'), sec, 'performance_pad', f'Performance pad {r * 4 + i + 1}', X(x), y, 48,
              w=23.6, d=19.6, top={'w': 21.9, 'd': 17.8}, h=3.5, shape='rounded_rect', style='unlit', cap_color='#232325', corner_r=1.6,
              light='RGB', photo_color=PAD_COLS[side][r][i],
              light_bar={'w': 16.3, 'd': 2.0, 'dy': -6.3, 'note': 'only a bar near the rear edge of each pad lights (maker render, real photos)'},
              cf=conf(h='est', th=1.0))
    # vinyl, sync, key sync
    C(K('vinyl'), sec, 'button', 'Vinyl mode', X(226.73), 105.48, 40, w=23.3, d=13.3, face={'w': 21.1, 'd': 11.2}, h=3.0,
      shape='rounded_rect', style='framed', cap_text='VINYL', light='#3d62ff', corner_r=1.5)
    PR('printed_frame', [X(226.73 - 16.05), 105.48 - 9.75, X(226.73 + 16.05), 105.48 + 9.75], sec, r=1.6, color='#55565a', line_mm=0.45,
       note='raised bezel around the Vinyl key')
    C(K('sync'), sec, 'button', 'Sync / Sync off', X(217.88), 138.45, 41, w=12.7, d=8.7, h=3.0, shape='rounded_rect', style='legend',
      cap_text='SYNC', cap_color='#3c3c3f', light='#f4f4f6', corner_r=1.3)
    C(K('key_sync'), sec, 'button', 'Key sync / Key reset', X(235.6), 138.45, 42, w=12.7, d=8.7, h=3.0, shape='rounded_rect',
      style='framed_icon', cap_icon='note', light='#3d7bff', corner_r=1.3)
    box_text([X(211.6), 145.8, X(224.0), 149.1], 'OFF', sec)
    box_text([X(229.3), 145.8, X(241.7), 149.1], 'RESET', sec)
    text(X(235.5), 152.6, 16, 2.2, '\u2014 KEY SYNC', sec, 1.6)
    # pitch fader
    C(K('pitch'), sec, 'pitch_fader', 'Pitch fader', X(226.62), 230.3, 43, orientation='vertical',
      slot={'x': r2(X(226.62)), 'y0': 175.1, 'y1': 285.5, 'w': 2.94}, travel_mm=99.9, travel_conf={'c': 'drw', 'src': DRW, 'note': 'no published figure; the printed scale spans 99.9 mm'},
      cap={'w': 18.0, 'd': 20.0, 'h': 15.0, 'color': '#1a1a1c', 'finish': 'black plastic, white centre line', 'shape': 'pitch'},
      cap_position_note='drawing shows the cap at the top end (y 180.4); the model puts it at the centre detent as in the maker top render',
      scale={'x0': r2(X(216.8)), 'x1': r2(X(236.54)), 'y0': 180.36, 'y1': 280.23, 'ticks': 23, 'major_every': 11},
      cf=conf(h='photo', th=2.0))
    PR('printed_fill', [X(215.28), 167.02, X(237.97), 293.56], sec, color='#0c0c0d', r=1.86, note='black pitch-fader plate')
    PR('printed_line', [X(207.18), 229.28, X(212.24), 231.22], sec, color='#ececee', note='centre (0 %) marker')
    text(X(209.7), 176.0, 4, 3, '\u2212', sec, 2.6)
    text(X(209.7), 285.0, 4, 3, '+', sec, 2.6)
    for nm, x, t in (('pitch_bend_down', 217.9, '\u2212'), ('pitch_bend_up', 235.6, '+')):
        C(K(nm), sec, 'button', 'Pitch bend ' + ('down' if 'down' in nm else 'up'), X(x), 322.18, 44, w=12.7, d=8.7, h=3.0,
          shape='rounded_rect', style='legend', cap_text=t, cap_color='#252527', light='#f4f4f6', corner_r=1.3)
    text(X(226.75), 313.6, 22, 2.4, 'PITCH BEND', sec, 1.9)
    box_text([X(212.1), 329.6, X(241.3), 332.9], 'RANGE', sec)
    C(K('slip'), sec, 'button', 'Slip / Grid edit', X(195.53), 254.98, 45, dia=12.0, hole_dia=12.9, h=3.0, shape='round',
      style='round_legend', cap_text='SLIP', light='#ececee')
    text(X(199.6), 264.4, 16, 2.2, '\u2014 GRID EDIT', sec, 1.6)
    # jog
    C(K('jog'), sec, 'jog_wheel', 'Platter (capacitive touch) with jog display', X(125.04), 183.08, 32,
      dia=152.68, top_dia=142.5, h=17.3, hub_dia=68.0, display_dia=56.0, recess_dia=165.7,
      top_ring={'inner_dia': 137.0, 'outer_dia': 140.0, 'color': '#a9adb3', 'note': 'thin bright metal ring near the platter edge'},
      led_ring={'dia': 54.0, 'count': 48, 'color': '#eef2ff', 'led_w': 2.0, 'led_d': 5.0, 'z': 18.25,
                'note': 'segmented white ring drawn on the outer part of the jog display (maker render), r 24.5 to 29.5 mm'},
      rim_color='#161617', top_finish='satin', top_color='#151516', style='jog display_centre', display_accent='#4aa3ff',
      side_grip={'teeth': 30, 'note': 'about 30 angled ribs on the platter side, a turbine look (front and 3/4 renders)'},
      display={'size_in': {'v': 2.2, 'c': 'pub', 'src': SPEC}, 'type': 'colour LCD'},
      profile='low platter, flat satin-black top with a thin bright ring near the edge, glossy black display bezel in the centre, angled ribs round the side',
      cf=conf(h='photo', th=1.5))
    PR('recess_ring', None, sec, centre=[r2(X(125.04)), 183.08], r0=76.4, r1=82.85, color='#111112',
       note='dark well round the platter (rings at 152.7 to 165.7 mm)')
    PR('printed_arc', None, sec, centre=[r2(X(125.04)), 183.08], r=86.0, from_deg=112, to_deg=150, line_mm=0.6, text='REV', color='#d9d9db')
    PR('printed_arc', None, sec, centre=[r2(X(125.04)), 183.08], r=86.0, from_deg=30, to_deg=68, line_mm=0.6, text='FWD', color='#d9d9db')
    PR('brand_mark', [X(86.5), 90.5, X(165.5), 96.5], sec, note='maker logo (left) / model logo (right) on the deck plate; not drawn')

deck('left'); deck('right')

# ---------------------------------------------------------------- mixer
M = 'mixer'
C('mixer.speaker_booth_level', M, 'knob', 'Speaker / Booth level', 262.85, 91.72, 19, dia=13.2, skirt_dia=15.0, h=20.0, shape='round', cf=conf(h='photo', th=2.0),
  style='knob_pointer', label='SPEAKER/BOOTH', sublabel='LEVEL', scale=KNOB_SCALE)
C('mixer.speaker_switch', M, 'switch', 'Internal speakers on/off', 282.0, 91.75, 18, w=6.9, d=9.2, frame={'w': 9.8, 'd': 16.7}, h=4.0,
  shape='slide', style='slide', position=0, note='vertical slide: up = ON, down = OFF')
box_text([276.6, 80.6, 287.4, 83.4], 'SPEAKER ON', M)
box_text([277.2, 100.0, 286.8, 102.8], 'OFF', M)
PR('printed_frame', [251.47, 73.05, 291.7, 107.13], M, r=1.5, color='#8a8b8f', line_mm=0.35)
C('mixer.mic1_level', M, 'knob', 'Mic 1 level', 262.85, 125.2, 21, dia=13.2, skirt_dia=15.0, h=20.0, shape='round', cf=conf(h='photo', th=2.0), style='grey cap',
  cap_color='#7d7e82', label='MIC 1', sublabel='LEVEL', scale=KNOB_SCALE)
C('mixer.mic1_talkover', M, 'button', 'Mic 1 talkover on', 282.02, 125.2, 20, dia=10.0, hole_dia=10.9, h=3.0, shape='round', style='round_legend',
  cap_text='ON', light='#ececee')
box_text([274.4, 133.7, 289.6, 137.0], 'TALKOVER', M)
C('mixer.mic2_aux_level', M, 'knob', 'Aux / Mic 2 level', 262.85, 155.15, 21, dia=13.2, skirt_dia=15.0, h=20.0, shape='round', cf=conf(h='photo', th=2.0), style='grey cap',
  cap_color='#7d7e82', label='AUX/MIC 2', sublabel='LEVEL', scale=KNOB_SCALE)
C('mixer.mic2_talkover', M, 'button', 'Aux / Mic 2 talkover on', 282.05, 155.15, 20, dia=10.0, hole_dia=10.9, h=3.0, shape='round', style='round_legend',
  cap_text='ON', light='#ececee')
for i, y in enumerate((116.66, 146.61)):
    C(f'mixer.mic{i + 1}_peak', M, 'led_meter', f'Mic {i + 1} peak light', 271.29, y, 21, dia=2.5,
      leds={'count': 1, 'dia': 2.5, 'pitch': 0, 'y0': y, 'colors': ['#ff2a2a'], 'lit': 1}, style='single_led',
      note='green / amber / red by level (guide); red as drawn in the render')
for nm, x, y, t in (('filter', 261.0, 185.6, 'FILTER'), ('noise', 280.15, 185.6, 'NOISE'), ('echo', 261.0, 206.6, 'ECHO'), ('wash', 280.15, 206.6, 'WASH')):
    c = C(f'mixer.sweep_fx_{nm}', M, 'button', f'Sweep FX select: {t.title()}', x, y, 25, dia=10.0, hole_dia=10.9, h=3.0, shape='round',
          style='transport ring_lit', light='#f2f2f4', note='white lit ring round a dark cap')
    c['label' if y < 190 else 'sublabel'] = t
PR('printed_frame', [252.48, 173.18, 288.58, 218.99], M, r=1.5, color='#8a8b8f', line_mm=0.35)
frame_text([259.0, 194.4, 282.2, 197.8], 'SWEEP FX', M)
C('mixer.cue_mix', M, 'knob', 'Cue mix', 270.6, 232.05, 22, dia=13.2, skirt_dia=15.0, h=20.0, shape='round', cf=conf(h='photo', th=2.0), style='knob_pointer',
  sublabel='CUE MIX', scale=KNOB_SCALE)
C('mixer.headphone_level', M, 'knob', 'Headphones level', 270.6, 258.0, 23, dia=13.2, skirt_dia=15.0, h=20.0, shape='round', cf=conf(h='photo', th=2.0),
  style='knob_pointer', sublabel='LEVEL', scale=KNOB_SCALE)
C('mixer.split_cue', M, 'switch', 'Split cue', 270.65, 283.05, 24, w=7.0, d=9.3, frame={'w': 16.7, 'd': 9.7}, h=4.0, shape='slide',
  style='slide', position=0, rotation_deg=90, sublabel='SPLIT CUE', note='horizontal slide: OFF left, ON right')
text(270.65, 276.2, 16, 2.2, 'OFF \u2014 ON', M, 1.6)
text(270.65, 300.3, 30, 2.6, 'HEADPHONES', M, 2.0)
PR('printed_line', [291.0, 109.4, 292.0, 337.8], M, color='#55565a', note='thick separator')
PR('printed_line', [426.7, 73.0, 427.7, 337.8], M, color='#55565a', note='thick separator')
for x in (325.45, 359.4, 393.27):
    PR('printed_line', [x - 0.2, 73.05, x + 0.2, 221.86], M, color='#3a3b3e', note='thin channel separator')

for ch, x in (('3', 308.5), ('1', 342.43), ('2', 376.33), ('4', 410.25)):
    s = f'mixer.ch{ch}'
    C(f'{s}.level', M, 'knob', f'Channel {ch} level (trim)', x, 85.25, 9, dia=13.2, skirt_dia=15.0, h=20.0, shape='round', cf=conf(h='photo', th=2.0), style='grey cap',
      cap_color='#7d7e82', sublabel='LEVEL', scale=KNOB_SCALE)
    for nm, y in (('high', 112.72), ('mid', 140.18), ('low', 167.65)):
        C(f'{s}.eq_{nm}', M, 'knob', f'Channel {ch} EQ {nm}', x, y, 11, dia=13.2, skirt_dia=15.0, h=20.0, shape='round', cf=conf(h='photo', th=2.0), style='knob_pointer',
          sublabel=nm.upper(), scale=KNOB_SCALE)
    C(f'{s}.sweep_fx', M, 'knob', f'Channel {ch} Sweep FX amount', x, 195.1, 26, dia=13.2, skirt_dia=15.0, h=20.0, shape='round', cf=conf(h='photo', th=2.0), style='grey cap',
      cap_color='#7d7e82', centre_detent=True, note='thick printed arcs on both sides of the knob, gap at the top')
    PR('printed_arc', None, M, centre=[x, 195.1], r=10.4, from_deg=105, to_deg=255, line_mm=0.9, color='#e4e4e6')
    PR('printed_arc', None, M, centre=[x, 195.1], r=10.4, from_deg=-75, to_deg=75, line_mm=0.9, color='#e4e4e6')
    frame_text([x - 10.7, 205.9, x + 10.7, 209.9], 'SWEEP FX', M)
    C(f'{s}.cue', M, 'button', f'Channel {ch} cue', x, 217.05, 12, w=17.9, d=8.6, face={'w': 15.9, 'd': 6.3}, h=3.0, shape='rounded_rect',
      style='framed', cap_text='CUE', light='#f4f4f6', corner_r=1.2)
    text(x, 227.5, 6, 3.6, ch, M, 3.0)
    C(f'{s}.meter', M, 'led_meter', f'Channel {ch} level meter', x - 12.95, 126.45, 10, orientation='vertical',
      leds={'count': 6, 'pitch': 7.18, 'y0': 108.5, 'shape': 'rect', 'w': 1.9, 'd': 5.3, 'lit': 4,
            'colors': ['#ff7a1a', '#2f6df2', '#f2f2f4', '#f2f2f4', '#f2f2f4', '#f2f2f4']})
    C(f'{s}.fader', M, 'channel_fader', f'Channel {ch} fader', x, 263.5, 13, orientation='vertical',
      slot={'x': x, 'y0': 236.8, 'y1': 290.2, 'w': 3.3}, travel_mm=44.9, travel_conf={'c': 'drw', 'src': DRW, 'note': 'no published figure'},
      cap={'w': 18.6, 'd': 8.9, 'h': 17.5, 'color': '#19191b', 'finish': 'black plastic, white line'},
      cap_position_note='drawing shows the cap at the bottom (y 285.9); the model uses mid travel as in the maker top render',
      scale={'x0': r2(x - 13.5), 'x1': r2(x + 13.4), 'y0': 241.05, 'y1': 285.93, 'ticks': 11}, cf=conf(h='photo', th=2.0))
    C(f'{s}.xf_assign', M, 'switch', f'Channel {ch} crossfader assign (A / Thru / B)', x, 306.5, 14, w=4.0, d=6.8, frame={'w': 11.1, 'd': 6.8},
      h=5.0, shape='slide', style='slide three_position', position='centre', rotation_deg=90, label='THRU')
    text(x, 302.0, 14, 2.0, 'A \u2014 \u2022 \u2014 B', M, 1.4)
C('mixer.crossfader', M, 'crossfader', 'Crossfader', 359.4, 326.4, 15, orientation='horizontal',
  slot={'y': 326.4, 'x0': 333.2, 'x1': 385.6, 'w': 3.4}, travel_mm=44.9, travel_conf={'c': 'drw', 'src': DRW, 'note': 'no published figure'},
  cap={'w': 8.9, 'd': 18.6, 'h': 17.5, 'color': '#19191b', 'finish': 'black plastic, white line'},
  cap_position_note='drawing shows the cap at the right end; the model centres it as in the maker top render',
  scale={'x0': 336.96, 'x1': 381.84, 'y0': 315.0, 'y1': 337.76, 'ticks': 11}, cf=conf(h='photo', th=2.0))
text(326.2, 326.4, 4, 3, 'A', M, 2.2)
text(392.2, 326.4, 4, 3, 'B', M, 2.2)
C('mixer.main_volume', M, 'knob', 'Main volume', 448.2, 85.25, 16, dia=13.2, skirt_dia=15.0, h=20.0, shape='round', cf=conf(h='photo', th=2.0), style='knob_pointer',
  sublabel='MAIN VOL', scale=KNOB_SCALE)
for side, x in (('l', 441.5), ('r', 454.95)):
    C(f'mixer.main_meter_{side}', M, 'led_meter', f'Main level meter {side.upper()}', x, 126.45, 17, orientation='vertical', label=side.upper(),
      leds={'count': 6, 'pitch': 7.18, 'y0': 108.5, 'shape': 'rect', 'w': 1.9, 'd': 5.3, 'lit': 4,
            'colors': ['#ff7a1a', '#2f6df2', '#f2f2f4', '#f2f2f4', '#f2f2f4', '#f2f2f4']})
for i, t in enumerate(['PK', '+3', '0', '\u22123', '\u221210', '\u221230']):
    text(434.6, 108.5 + i * 7.18, 5, 2.4, t, M, 1.4)
    text(461.9, 108.5 + i * 7.18, 5, 2.4, t, M, 1.4)
text(448.2, 126.45, 5, 2.4, 'dB', M, 1.4)
frame_text([430.81, 155.89, 465.48, 160.53], 'BPM FX', M, 2.0)
C('mixer.bpm_fx_select', M, 'encoder', 'BPM FX select', 448.2, 171.55, 27, dia=13.2, skirt_dia=15.0, h=18.0, shape='round', style='encoder smooth',
  sublabel='SELECT')
C('mixer.bpm_fx_channel_assign', M, 'rotary_switch', 'BPM FX channel assign (1 / 2 / 3 / 4 / M)', 448.2, 201.52, 28, dia=12.5, skirt_dia=14.0,
  h=14.0, shape='round', style='selector_pointer', sublabel='CHANNEL ASSIGN', angle_deg=-90,
  positions=['1', '2', '3', '4', 'M'], note='position numbers printed round the upper left; bar pointer, drawn pointing at 3')
for t, a, rr in (('3', 178, 12.4), ('1', 209, 11.8), ('2', 240, 12.8), ('4', 270, 12.4), ('M', 313, 14.9)):
    text(448.2 + rr * math.cos(math.radians(a)), 201.52 + rr * math.sin(math.radians(a)), 4, 3, t, M, 1.9)
C('mixer.bpm_fx_time_param', M, 'encoder', 'BPM FX time / parameter (push)', 448.2, 231.48, 29, dia=13.2, skirt_dia=15.0, h=18.0, shape='round',
  style='encoder smooth', sublabel='TIME / PARAMETER')
C('mixer.bpm_fx_amount', M, 'knob', 'BPM FX amount (wet/dry)', 448.2, 261.45, 30, dia=13.2, skirt_dia=15.0, h=20.0, shape='round', cf=conf(h='photo', th=2.0), style='knob_pointer',
  sublabel='AMOUNT', scale=KNOB_SCALE)
C('mixer.bpm_fx_on', M, 'button', 'BPM FX on / off', 448.2, 294.9, 31, dia=21.0, hole_dia=24.9, h=3.5, shape='round', style='cap_lit',
  light='#2f7bff', sublabel='FX ON/OFF', note='large round key lit blue over its whole face')

# ---------------------------------------------------------------- screen pod (tilted 19 degrees toward the DJ)
P = 'screen_pod'
def podc(cid, typ, name, x, y, ref, **kw):
    c = C(cid, P, typ, name, x, y, ref, surface='screen_pod', base_z=podh(y), tilt_deg=TILT, **kw)
    c['pos_note'] = 'x, y are plan positions on the tilted pod; base_z is the pod surface height there; sizes are true (unforeshortened)'
    return c
C('screen_pod.touchscreen', P, 'display', '7 in multi-touch screen', 359.3, 7.61, 1,
  w=172.8, d=r2(103.6 / math.cos(math.radians(TILT))), h=0.6, tilt_deg=TILT, raise_mm=podh(62.4),
  screen={'x': 359.3, 'y': r2(7.61 - 1.0), 'w': 151.2, 'd': 94.2},
  housing={'w': 260.5, 'd': 126.5, 'color': '#101011', 'rear_y': -58.7, 'rear_top_h': 43.1,
           'note': 'the pod runs from y -58.7 (its rear foot, 58.7 mm behind the body) to the front edge at y 70.85; the engine wedge is centred on the glass, extra.js adds the true profile'},
  style='lcd touch glass', accent='#2f8cff', size_in={'v': 7, 'c': 'pub', 'src': SPEC}, bezel_mm=10.0,
  note='glass 172.8 x 103.6 mm in plan (109.6 mm along the slope); LCD window 151.2 x 94.2 mm; pod surface tilted 19 deg (drawing: round keys and the LCD both foreshortened by cos 19)',
  cf=conf(h='drw', th=1.5))
podc('screen_pod.view', 'button', 'View / Layout', 251.15, -13.6, 6, dia=10.5, ring_outer_dia=14.6, hole_dia=11.5, h=3.0, shape='round',
     style='round_legend', cap_text='VIEW', light='#ececee', sublabel='LAYOUT', note='set in a 16.6 mm round bezel')
podc('screen_pod.menu', 'button', 'Menu / Wi-Fi (Control Center)', 251.1, 11.3, 7, w=21.6, d=11.4, h=3.0, shape='rounded_rect', style='legend',
     cap_text='MENU', cap_color='#262628', light='#ececee', corner_r=1.6, sublabel='WIFI')
podc('screen_pod.lighting', 'button', 'Lighting', 251.1, 38.0, 8, w=21.6, d=11.4, h=3.0, shape='rounded_rect', style='legend',
     cap_text='LIGHTING', cap_color='#262628', light='#ececee', corner_r=1.6)
podc('screen_pod.browse', 'encoder', 'Browse (push encoder)', 467.75, 11.45, 2, dia=20.5, ring_dia=23.5, skirt_dia=27.6, top_dia=16.9, h=18.0,
     shape='round', style='encoder large lit_ring', light='#f2f2f4', note='white lit ring at the base; 27.6 mm bezel', cf=conf(h='drw', th=2.0))
for nm, x, y, t, ref in (('back', 461.6, -11.85, 'BACK', 3), ('fwd', 473.7, -11.85, 'FWD', 4)):
    podc(f'screen_pod.{nm}', 'button', t.title() if nm == 'back' else 'Forward', x, y, ref, w=11.9, d=19.4, h=3.0, shape='rounded_rect',
         style='legend', cap_color='#262628', light='#ececee', corner_r=1.4, label=t, note='the edge next to the Browse knob is curved round it')
for nm, x, ic in (('load_left', 461.6, 'arrow_left'), ('load_right', 473.7, 'arrow_right')):
    podc(f'screen_pod.{nm}', 'button', 'Load to ' + ('deck 1/3' if 'left' in nm else 'deck 2/4'), x, 32.0, 5, w=11.9, d=20.1, h=3.0,
         shape='rounded_rect', style='legend', cap_color='#262628', light='#ececee', corner_r=1.4,
         note='edge next to the Browse knob is curved; legend \u25c0 LOAD \u25b6 printed below')
POD_PRINTS = [
    {'kind': 'printed_box', 'rect': [240.7, -4.5, 261.5, -1.2], 'text': 'LAYOUT', 'color': '#d9d9db', 'text_color': '#121214'},
    {'kind': 'printed_text', 'rect': [242.0, 18.4, 260.2, 21.0], 'text': 'WIFI'},
    {'kind': 'printed_text', 'rect': [452.0, -26.2, 483.0, -23.0], 'text': 'BACK      FWD'},
    {'kind': 'printed_text', 'rect': [452.0, 43.6, 483.0, 46.4], 'text': '\u25c0  LOAD  \u25b6'},
    {'kind': 'printed_text', 'rect': [449.0, 48.6, 486.0, 51.0], 'text': '\u25cf\u25cf INST. DOUBLES \u25cf\u25cf'},
    {'kind': 'printed_frame', 'rect': [272.9, -41.2, 445.6, 62.4], 'color': '#2a2a2c', 'note': 'glass edge'},
    {'kind': 'brand_mark', 'rect': [233.0, -43.0, 258.0, -37.0], 'note': 'software logo at the top left of the pod; not drawn'},
]
for p in POD_PRINTS:
    p.update({'surface': 'screen_pod', 'section': P, 'c': 'drw', 'src': DRW}); p['rect'] = [r2(v) for v in p['rect']]
    prints.append(p)

# ---------------------------------------------------------------- top-face plates and grilles
for nm, R in (('speaker_left', [2.95, 1.69, 229.28, 69.85]), ('speaker_right', [489.9, 1.69, 715.2, 69.85])):
    PR('printed_fill', R, 'body', color='#0b0b0c', r=1.2, note=f'{nm.replace("_", " ")} grille (perforated metal)')
    PR('printed_pattern', [R[0] + 1.2, R[1] + 1.0, R[2] - 1.2, R[3] - 0.8], 'body', step_mm=1.7, dot_mm=1.0, color='#050505',
       note='about 1.0 mm holes at 1.7 mm pitch (drawing hatch and maker render)', c='photo', src=ZZT)
    PR('printed_frame', R, 'body', color='#2c2c2e', r=1.2, line_mm=0.6)

# ---------------------------------------------------------------- front, rear, ends
front = {
    'size_mm': [W, TOPZ - 24.5], 'z_range': [24.5, TOPZ],
    'note': 'the front fascia runs from z 24.5 (bottom of the upper shell) to the top face; below it the base is set back about 45 mm',
    'controls': [
        {'id': 'front.headphones_3_5', 'name': 'Headphones 1/8 in (3.5 mm)', 'type': 'socket', 'manual_ref': '1', 'x': 32.2, 'z': 35.2,
         'dia': 6.5, 'protrude': 0.8, 'style': 'mini_3_5', 'surface': 'front', 'conf': conf('photo', 'photo', 'est', 0.6, 0.8, 0.5), 'src': ZZF},
        {'id': 'front.headphones_6_35', 'name': 'Headphones 1/4 in (6.35 mm)', 'type': 'socket', 'manual_ref': '1', 'x': 52.0, 'z': 35.2,
         'dia': 11.5, 'protrude': 0.8, 'style': 'trs_1_4 black', 'surface': 'front', 'conf': conf('photo', 'photo', 'est', 0.6, 0.8, 0.5), 'src': ZZF},
    ],
    'prints': [
        {'kind': 'printed_box', 'rect_xz': [1.5, 24.8, 249.1, 55.6], 'color': '#2c2c2e', 'note': 'left deck front, brushed dark grey', 'c': 'photo', 'src': ZZF},
        {'kind': 'printed_box', 'rect_xz': [469.6, 24.8, 717.3, 55.6], 'color': '#2c2c2e', 'note': 'right deck front, brushed dark grey', 'c': 'photo', 'src': ZZF},
        {'kind': 'printed_box', 'rect_xz': [249.1, 24.8, 469.6, 55.6], 'color': '#161617', 'note': 'mixer front, black', 'c': 'photo', 'src': ZZF},
        {'kind': 'printed_line', 'rect_xz': [24.0, 41.0, 64.0, 41.4], 'color': '#bfc0c4', 'note': 'bracket line over the two jacks with a headphone icon', 'c': 'photo', 'src': ZZF},
        {'kind': 'brand_mark', 'rect_xz': [300.0, 32.0, 418.0, 46.0], 'note': 'maker logo on the mixer front; not drawn', 'c': 'photo', 'src': ZZF},
    ],
}
REAR = [  # (id, name, type, x_rear_view, z, dia or (w,h), style, manual_ref, label)
    ('rear.mic1', 'Mic 1 input (XLR / 1/4 in combo)', 'socket', 224.3, 29.8, 23.0, 'combo', 12, 'MICROPHONE'),
    ('rear.mic2', 'Mic 2 input (1/4 in TRS)', 'socket', 249.5, 21.1, 12.6, 'trs_1_4 black', 13, None),
    ('rear.mic2_aux_switch', 'Mic 2 / Aux select', 'switch', 270.4, 19.4, (6.7, 5.9), 'slide', 11, None),
    ('rear.aux_in_l', 'Aux in L (RCA, white)', 'socket', 290.6, 34.8, 9.2, 'rca_white', 10, 'AUX IN'),
    ('rear.aux_in_r', 'Aux in R (RCA, red)', 'socket', 290.6, 21.1, 9.2, 'rca_red', 10, None),
    ('rear.main_xlr_r', 'Main out R (XLR, balanced)', 'socket', 314.8, 27.3, 23.0, 'xlr_male', 9, None),
    ('rear.main_xlr_l', 'Main out L (XLR, balanced)', 'socket', 342.5, 27.3, 23.0, 'xlr_male', 9, 'MAIN OUT'),
    ('rear.main_rca_l', 'Main out L (RCA)', 'socket', 367.7, 34.8, 9.2, 'rca_white', 8, None),
    ('rear.main_rca_r', 'Main out R (RCA)', 'socket', 367.7, 21.1, 9.2, 'rca_red', 8, None),
    ('rear.booth_l', 'Booth out L (1/4 in TRS)', 'socket', 389.0, 37.4, 12.6, 'trs_1_4 black', 7, 'BOOTH'),
    ('rear.booth_r', 'Booth out R (1/4 in TRS)', 'socket', 389.0, 21.1, 12.6, 'trs_1_4 black', 7, None),
    ('rear.sd', 'SD card slot', 'socket', 416.6, 15.5, (26.9, 3.7), 'sd', 6, 'SD'),
    ('rear.usb_a1', 'USB-A drive port 1', 'socket', 440.9, 21.4, (7.6, 14.3), 'usb_a', 5, None),
    ('rear.usb_a2', 'USB-A drive port 2', 'socket', 453.0, 21.4, (7.6, 14.3), 'usb_a', 5, 'USB'),
    ('rear.usb_b', 'USB-B computer port', 'socket', 469.0, 19.7, (12.6, 10.9), 'usb_b_orange', 4, None),
    ('rear.cable_hook', 'Power cable support (hook)', 'terminal', 486.2, 39.0, (18.5, 10.0), 'cable_hook', 3, None),
    ('rear.dc_in', 'Power input (12 V DC)', 'socket', 486.2, 20.1, 10.0, 'dc', 2, None),
    ('rear.power', 'Power button', 'button', 500.0, 19.9, 9.2, 'metal_bezel unlit', 1, 'POWER'),
]
rear_controls = []
for cid, name, typ, xr, z, sz, st, ref, lab in REAR:
    c = {'id': cid, 'name': name, 'type': typ, 'manual_ref': str(ref), 'x': r2(W - xr), 'x_rear_view': xr, 'z': z}
    if isinstance(sz, tuple):
        c['w'], c['hgt'] = sz
        if st.startswith('usb'): c['opening'] = {'w': sz[0] - 2.4, 'hgt': sz[1] - 2.4}
        if typ == 'switch': c.update({'d': sz[1], 'shape': 'slide', 'protrude': 3.0})
    else: c['dia'] = sz
    c['style'] = st; c['surface'] = 'rear'
    if typ == 'socket': c['protrude'] = 1.6
    if typ == 'button': c['protrude'] = 2.0; c['light'] = None
    if lab: c['label'] = lab; c['print_label'] = False
    if cid == 'rear.usb_a1' or cid == 'rear.usb_a2': c['orientation'] = 'vertical'
    c['conf'] = conf('photo', 'photo', 'est', 0.8, 1.0, 0.5); c['src'] = ZZB
    rear_controls.append(c)
rear = {
    'size_mm': [W, TOPZ - 4.5], 'z_range': [4.5, TOPZ],
    'note': 'the rear face runs from z 4.5 to the top face; the base is flush with it at the rear. I/O order matches the guide page 27 drawing (raster).',
    'controls': rear_controls,
    'prints': [
        {'kind': 'printed_line', 'rect_xz_rear_view': [213.4, 11.0, 477.9, 11.3], 'color': '#d9d9db', 'note': 'label strip top rule', 'c': 'photo', 'src': ZZB},
        {'kind': 'label_strip', 'z': [7.6, 11.3], 'groups': [
            {'text': 'MICROPHONE', 'x_rear_view': [213.4, 279.7]}, {'text': 'AUX IN', 'x_rear_view': [281.3, 299.8]},
            {'text': 'MAIN OUT', 'x_rear_view': [302.3, 378.4]}, {'text': 'BOOTH', 'x_rear_view': [380.3, 398.8]},
            {'text': 'SD', 'x_rear_view': [400.6, 432.5]}, {'text': 'USB', 'x_rear_view': [434.2, 477.9]}],
         'note': 'white legend strip under the I/O, split into groups (drawn by extra.js on the base)', 'c': 'photo', 'src': ZZB},
        {'kind': 'printed_pattern', 'rect_xz_rear_view': [400.6, 39.0, 474.5, 49.0], 'note': 'vent slots, 4 rows', 'c': 'photo', 'src': ZZB},
        {'kind': 'brand_mark', 'rect_xz_rear_view': [10.0, 28.0, 140.0, 44.0], 'note': 'software logo, viewer\'s left; not drawn', 'c': 'photo', 'src': ZZB},
        {'kind': 'brand_mark', 'rect_xz_rear_view': [580.0, 28.0, 705.0, 44.0], 'note': 'model logo, viewer\'s right; not drawn', 'c': 'photo', 'src': ZZB},
        {'kind': 'screw', 'x_rear_view': 511.6, 'z': 19.9, 'c': 'photo', 'src': ZZB},
    ],
    'screen_pod_rear': {
        'note': 'rear face of the screen pod, 58.7 mm behind the body rear, from the top face (z 56) to z 99.1; leans back about 11 deg toward its foot',
        'upper_band_mm': 24.0, 'lower_band_mm': 20.0, 'screws': 4,
        'prints': [{'kind': 'brand_mark', 'rect_xz_rear_view': [262.0, 80.0, 456.0, 94.0], 'note': 'maker logo on the pod back; not drawn'}],
        'c': 'photo', 'src': ZZB},
}
left_panel = {'size_mm': [D, TOPZ], 'controls': [], 'prints': [
    {'kind': 'brand_mark', 'rect_yz': [120.0, 30.0, 240.0, 48.0], 'note': 'maker lettering on the end face; not drawn', 'c': 'photo', 'src': 'raw/photos-retailer/zzounds_SCLIVE4_Left-Angle_Web_852909.jpg'}],
    'note': 'plain end face: upper shell z 24.5 to 56, base set back about 45 mm below it'}
right_panel = {'size_mm': [D, TOPZ], 'controls': [], 'prints': [
    {'kind': 'brand_mark', 'rect_yz': [105.0, 30.0, 225.0, 48.0], 'note': 'maker lettering on the end face; not drawn', 'c': 'photo', 'src': 'raw/photos-retailer/zzounds_SCLIVE4_Right-Angle_Web_852909.jpg'}],
    'note': 'plain end face'}

# ---------------------------------------------------------------- body
V = lambda v, c, src, note=None, **kw: dict({'v': v, 'c': c, 'src': src}, **({'note': note} if note else {}), **kw)
body = {
    'published': {
        'width_mm': V(718.8, 'pub', PP, '28.3 in (maker page and guide); 71.9 cm in the guide metric line'),
        'depth_mm': V(403.9, 'pub', PP, '15.9 in; 40.4 cm in the guide metric line'),
        'height_mm': V(99.1, 'pub', PP, '3.9 in; 9.9 cm in the guide metric line; the screen pod is the tallest part of the body'),
        'weight_kg': V(5.8, 'pub', SPEC2, '12.8 lb / 5.8 kg (guide technical data, maker page)'),
        'conflicts': [
            'Weight: 12.8 lb / 5.8 kg (maker guide p.108 and product page; Guitar Center line 326; Reverb line 236; Thomann 5.8 kg line 97) '
            'against 13.6 lb (Amazon listing "Item Weight", raw/pages/amazon_B0BKT9XK4H.txt line 274). Both kept; 13.6 lb may be a shipping or rounding figure, not checked.',
            'Size: 719 x 99 x 404 mm (Thomann line 96) against 28.3 x 15.9 x 3.9 in = 718.8 x 403.9 x 99.1 mm (maker). Same within rounding.',
        ],
    },
    'measured': {
        'top_face_width_mm': V(718.8, 'drw', DRW, 'the drawing is scaled so the outer width equals the published 28.3 in'),
        'top_face_depth_mm': V(345.4, 'drw', DRW, 'main body only, rear edge to front edge; the screen pod overhangs 58.7 mm behind it'),
        'overall_depth_mm': V(404.07, 'drw', DRW, 'pod rear foot to front edge; published 403.9 mm (+0.04 %)'),
        'top_face_above_desk_mm': V(56.0, 'photo', ZZF, 'maker front and rear elevations, about 5.96 px per mm, nearly level camera; tol 1.5 mm'),
        'upper_shell_bottom_mm': V(24.5, 'photo', ZZF, 'the upper shell (z 24.5 to 56) carries the top plate and the front fascia'),
        'base_mm': {'z0': 4.5, 'z1': 24.5, 'inset_sides': 45.0, 'inset_front': 45.0, 'inset_rear': 0.0, 'c': 'photo', 'src': UNDER,
                    'note': 'a lower base box, set back about 45 mm at the ends and front, flush at the rear (underside photo plus front and rear elevations)'},
        'pod_rear_top_above_desk_mm': V(99.1, 'pub', PP, 'the published 3.9 in height is the pod top; the elevations agree within 1 mm'),
        'pod_tilt_deg': V(TILT, 'drw', DRW, 'round pod keys drawn with d/w = 0.945 (18.9 deg) and the LCD 89.2 mm deep in plan against 94.2 mm (18.7 deg)'),
        'pod_front_above_top_mm': V(POD_FRONT_H, 'est', DRW, 'from the tilt and the 43.1 mm rear height'),
        'tallest_part_above_top_mm': V(43.1, 'pub', PP, 'screen pod rear edge (99.1 - 56.0)'),
        'scale_checks': [
            'Depth: drawing scaled by the published width gives 404.07 mm overall against the published 403.9 mm (+0.04 %); width/depth 1.7789 against 1.7796.',
            'Jog platter: 152.68 mm at the panel against the published 6 in (152.4 mm), +0.2 % (Thomann line 81, Guitar Center line 279).',
            'Screen: LCD window 151.2 mm wide against the 150.8 mm active width of a 7 in 16:10 panel (0.3 %).',
            'Jog display bezel 68.0 mm and display 56 mm against the published 2.2 in (55.9 mm) display.',
            'Fader scales: channel 44.9 mm, crossfader 44.9 mm, pitch 99.9 mm (no published travel; consistent with 45 / 45 / 100 mm parts).',
            'Maker top render (zZounds 4432 x 2558): 5.952 px per mm gives the same 718.8 mm width and puts the controls within 0.5 mm of the drawing (verification/).',
        ],
    },
    'silhouette_top': {'shape': 'rectangle with a raised screen pod overhanging the rear centre', 'corner_radius_mm': V(4.0, 'est', ZZT),
                       'pod': {'x0': 229.1, 'x1': 489.6, 'y0': -58.7, 'y1': 70.85, 'c': 'drw', 'src': DRW}},
    'modules': [
        {'id': 'speaker_left', 'rect': [2.95, 1.69, 229.28, 69.85], 'note': 'left speaker grille over a 2.25 in driver', 'pcb': None},
        {'id': 'speaker_right', 'rect': [489.9, 1.69, 715.2, 69.85], 'note': 'right speaker grille', 'pcb': None},
        {'id': 'deck_left', 'rect': [3.12, 70.85, 248.5, 343.33], 'color': '#222224', 'note': 'brushed dark-grey deck plate', 'pcb': 'top left PCB TWPC20C02101 (3p)'},
        {'id': 'mixer', 'rect': [249.6, 70.85, 469.1, 343.33], 'color': '#151516', 'note': 'black mixer plate', 'pcb': 'mixer top right PCB TWPC20C02001 (3p)'},
        {'id': 'deck_right', 'rect': [470.1, 70.85, 715.6, 343.33], 'color': '#222224', 'note': 'the right deck is the left deck moved 468.7 mm to the right, not mirrored'},
        {'id': 'screen_pod', 'rect': [229.1, -58.7, 489.6, 70.85], 'note': 'tilted 19 deg; 7 in touch screen, view/menu/lighting keys left, browse section right'},
    ],
    'seams': [{'x': 249.1, 'y0': 70.85, 'y1': 343.33, 'width_mm': 0.6}, {'x': 469.6, 'y0': 70.85, 'y1': 343.33, 'width_mm': 0.6},
              {'y': 70.6, 'x0': 3.0, 'x1': 229.1, 'width_mm': 0.6}, {'y': 70.6, 'x0': 489.6, 'x1': 715.8, 'width_mm': 0.6}],
    'end_caps': None,
    'front_fascia': {'z0': 24.5, 'z1': TOPZ, 'note': 'brushed dark-grey fronts under the decks, black front under the mixer with the maker logo', 'c': 'photo', 'src': ZZF},
    'mixer_front_lip': {'x0': 249.1, 'x1': 469.6, 'z0': 11.5, 'z1': 24.5, 'depth_mm': 40.0, 'setback_mm': 8.0, 'screws_x': [306.9, 411.4], 'screw_z': 21.0, 'c': 'photo', 'src': ZZF,
                        'note': 'under the mixer a lower block reaches down to about z 11.5 with two screws (front elevation); the maker 3/4 render shows it set back behind the mixer front, about 8 mm (est); drawn by extra.js'},
    'feet': {
        'count': 6, 'shape': 'four tall round corner pucks plus two short round pads under the centre of the base',
        'diameter_mm': V(55.0, 'photo', UNDER, 'corner pucks'), 'height_mm': V(24.5, 'photo', ZZF, 'corner pucks reach from the desk to the upper shell'),
        'centres_mm': [{'x': 33.4, 'y': 31.0}, {'x': 685.4, 'y': 31.0}, {'x': 33.4, 'y': 311.4}, {'x': 685.4, 'y': 311.4}],
        'centre_pads': {'diameter_mm': 45.0, 'height_mm': 4.5, 'centres_mm': [{'x': 359.4, 'y': 40.5}, {'x': 359.4, 'y': 283.2}],
                        'c': 'photo', 'src': UNDER, 'note': 'under the base; drawn by extra.js'},
        'conf': {'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 4.0, 'size': 4.0}}, 'src': UNDER,
        'part': {'v': 'rubber foot RU0730609', 'c': '3p', 'src': 'raw/pages/instrumentalparts_denon-sc-live-4-spare-parts.txt'},
    },
    'underside': {'note': 'flat base with vents and a label (unreadable at 800 px); six feet', 'c': 'photo', 'src': UNDER},
    'side_insets': [],
    'top_plate_finish': {'decks': 'brushed dark-grey metal look (fine horizontal streaks; extra.js adds them to the printed top)', 'mixer': 'matte black', 'speakers': 'black perforated grilles', 'pod': 'matte black with a glass screen',
                         'c': 'photo', 'src': ZZT},
    'engine': {'body_color': '#151516', 'top_color': '#141415', 'face_color': '#161617', 'legend_color': '#e8e8ea', 'legend_dim_color': '#a2a3a7',
               'top_roughness': 0.7, 'body_roughness': 0.65,
               'note': 'renderer hints only; extra.js adds the base, centre pads, pod profile, pod-key tilt, pad light bars and jog ribs'},
}

materials = [
    {'part': 'housing (upper shell and base)', 'material': {'v': 'plastic', 'c': 'est', 'src': ZZT}, 'finish': 'matte black', 'color': '#19191a'},
    {'part': 'deck plates', 'material': {'v': 'brushed-look plate (metal or printed, not confirmed)', 'c': 'photo', 'src': ZZT}, 'finish': 'fine horizontal brushing', 'color': '#2d2d2f'},
    {'part': 'mixer plate', 'material': {'v': 'not confirmed', 'c': 'est', 'src': ZZT}, 'finish': 'matte black', 'color': '#1b1b1c'},
    {'part': 'speaker grilles', 'material': {'v': 'perforated metal', 'c': 'photo', 'src': TH_TOP}, 'finish': 'black', 'color': '#101011'},
    {'part': 'platters', 'material': {'v': 'plastic top with a metal-look ring', 'c': 'photo', 'src': ZZT}, 'finish': 'satin black, bright thin ring', 'color': '#151516'},
    {'part': 'knobs', 'material': {'v': 'rubberised plastic', 'c': 'est', 'src': ZZT}, 'finish': 'black, ribbed, grey caps on level / mic / sweep knobs', 'color': '#1e1e20'},
    {'part': 'pads', 'material': {'v': 'rubber', 'c': 'est', 'src': ZZT}, 'finish': 'dark grey with an RGB light bar near the rear edge', 'color': '#232325'},
    {'part': 'fader caps', 'material': {'v': 'plastic', 'c': 'est', 'src': ZZT}, 'finish': 'black with a white line', 'color': '#19191b'},
    {'part': 'screen pod', 'material': {'v': 'plastic with glass touch screen', 'c': 'photo', 'src': ZZT}, 'finish': 'matte black', 'color': '#141415'},
]

S_ = lambda v, src=SPEC, c='pub', note=None: V(v, c, src, note)
specs = {
    'release': {'announced': S_('2022-11-02', 'raw/pages/press_djtechtools_sc-live-2-sc-live-4.txt', '3p', 'DJTechTools and Serato "The Drop" posts dated 2022-11-02')},
    'price': [S_('$1,299.00', 'raw/pages/guitarcenter_denon-dj-sc-live-4.txt', '3p', 'Guitar Center line 58'),
              S_('$1,188', 'raw/pages/thomann_denon-dj-sc-live-4.txt', '3p', 'Thomann line 108'),
              S_('1.299,00 EUR', 'raw/pages/review_bonedo_sc-live-4-test.txt', '3p', 'bonedo line 330')],
    'software': [S_('Engine DJ OS (standalone)'), S_('Serato DJ Pro (licence included)', PP), S_('VirtualDJ (licence required)', 'raw/pages/virtualdj_sclive4_index.txt', '3p')],
    'decks': 4, 'channels': 4,
    'pads': S_('8 illuminated performance pads per deck: Hot Cue, Auto Loop, Manual Loop, Roll, Slicer, Slicer Loop', 'raw/pages/guitarcenter_denon-dj-sc-live-4.txt', '3p', 'line 237; Stems mode per the guide p.26'),
    'jog': {'diameter_in': S_(6, 'raw/pages/thomann_denon-dj-sc-live-4.txt', '3p', 'Thomann line 81, Guitar Center line 279'), 'touch': 'capacitive',
            'display_in': S_(2.2), 'measured_mm': V(152.68, 'drw', DRW)},
    'displays': {'main': S_('7 in LED-backlit multi-touch colour screen'), 'jog': S_('2.2 in colour LCD in each platter')},
    'faders': {'channel_mm': V(44.9, 'drw', DRW, 'printed scale; no published travel'), 'crossfader_mm': V(44.9, 'drw', DRW), 'pitch_mm': V(99.9, 'drw', DRW),
               'parts': {'channel': 'VRS50304533', 'pitch': 'VRS10310013', 'c': '3p', 'src': 'raw/pages/instrumentalparts_denon-sc-live-4-spare-parts.txt'}},
    'fx': [S_('4 Sweep FX: Filter, Noise, Echo, Wash Out', GUIDE + '#page=24'), S_('13 assignable BPM FX', PP, note='product page line 70')],
    'speakers': {'frequency_response': S_('20 Hz - 20 kHz, +/- 1 dB', PP), 'driver': V('2.25 in, 10 W, 8 ohm full range (spare part SPK2R20100801) plus a passive radiator', '3p', 'raw/pages/instrumentalparts_denon-sc-live-4-spare-parts.txt')},
    'audio': {
        'bit_depth': S_('24 bit, 44.1 kHz', PP), 'frequency_response': S_('20 Hz - 20 kHz, +/- 0.5 dB', PP), 'dynamic_range': S_('> 110 dB (1 kHz, 0 dBFS, A-weighted)', PP),
        'snr': S_('> 92 dB', PP), 'channel_separation': S_('107 dB (1 kHz, 0 dBFS)', PP), 'thd_mic': S_('< 0.0033 %', PP), 'thd_aux': S_('< 0.0048 %', PP),
        'mic_input': S_('110 mVrms (-60 dBu minimum)', PP), 'aux_input': S_('+15 dBV maximum', PP), 'main_balanced': S_('+18 dBu maximum', PP),
        'main_unbalanced': S_('+15 dBu maximum', PP), 'booth': S_('+18 dBu maximum', PP), 'headphones': S_('< 452 mW @ 32 ohm, 25 mW @ 590 ohm', PP)},
    'network': {'wifi': S_('2.4 / 5 GHz 802.11a/b/g/n/ac', SPEC2, note='guide technical data'), 'bluetooth': S_('5.0, audio in and out', SPEC2, note='guide technical data; product page line 46 confirms Bluetooth audio in and out')},
    'power': {'input': S_('12 V DC 3.0 A, centre positive, external adapter', PP), 'adapter_mains': S_('100-240 VAC, 50/60 Hz', PP)},
    'box_contents': {'v': 'unit, power adapter, USB cable, quickstart (guide p.4 lists the box contents)', 'c': 'mem', 'src': None, 'note': 'not checked line by line'},
    'variants': 'SC LIVE 4 WHITE (2025-06-04): same unit in a white finish',
}
io = [
    {'panel': 'front', 'id': 'front.headphones_3_5', 'type': 'trs_3_5', 'role': 'headphones', 'count': 1},
    {'panel': 'front', 'id': 'front.headphones_6_35', 'type': 'trs_6_35', 'role': 'headphones', 'count': 1},
    {'panel': 'rear', 'id': 'rear.mic1', 'type': 'xlr_trs_combo', 'role': 'mic 1 input', 'count': 1},
    {'panel': 'rear', 'id': 'rear.mic2', 'type': 'trs_6_35', 'role': 'mic 2 input (switchable with aux)', 'count': 1},
    {'panel': 'rear', 'id': 'rear.mic2_aux_switch', 'type': 'slide_2pos', 'role': 'mic 2 / aux select', 'count': 1},
    {'panel': 'rear', 'id': 'rear.aux_in', 'type': 'rca_pair', 'role': 'aux line input', 'count': 1},
    {'panel': 'rear', 'id': 'rear.main_xlr', 'type': 'xlr_male', 'role': 'main out, balanced', 'count': 2},
    {'panel': 'rear', 'id': 'rear.main_rca', 'type': 'rca_pair', 'role': 'main out, unbalanced', 'count': 1},
    {'panel': 'rear', 'id': 'rear.booth', 'type': 'trs_6_35', 'role': 'booth out', 'count': 2},
    {'panel': 'rear', 'id': 'rear.sd', 'type': 'sd', 'role': 'SD / SDHC / SDXC music source', 'count': 1},
    {'panel': 'rear', 'id': 'rear.usb_a', 'type': 'usb_a', 'role': 'USB drives', 'count': 2},
    {'panel': 'rear', 'id': 'rear.usb_b', 'type': 'usb_b', 'role': 'computer (controller mode)', 'count': 1},
    {'panel': 'rear', 'id': 'rear.dc_in', 'type': 'dc_barrel', 'role': '12 V 3 A power', 'count': 1},
    {'panel': 'rear', 'id': 'rear.power', 'type': 'push_button', 'role': 'power', 'count': 1},
]
IP = 'raw/pages/instrumentalparts_denon-sc-live-4-spare-parts.txt'
internals = {
    'known': [
        {'v': '7 in CTP + TFT assembly OTUMOH9522MD-T', 'c': '3p', 'src': IP},
        {'v': 'main PCB TWPC20C01901; mixer top right PCB TWPC20C02001; top left PCB TWPC20C02101', 'c': '3p', 'src': IP},
        {'v': 'speaker 2.25 in 10 W 8 ohm SPK2R20100801; passive radiator SPK-PASSIVE010; antenna PCB OTDB1EM60-I0300', 'c': '3p', 'src': IP},
        {'v': 'channel fader pot VRS50304533; pitch slide pot VRS10310013; slide cap PT1110664302', 'c': '3p', 'src': IP},
        {'v': 'knobs: channel PT1110664202, rotary PT0710631301, small PT1110678002', 'c': '3p', 'src': IP},
        {'v': 'rubber foot RU0730609; display plate NP211DAM71; wheel plate NP311DAM129; 31-pin FFC OT7459135110; adapter SPSAFSP036RHBN3', 'c': '3p', 'src': IP},
        {'v': 'channel-fader swap needs the back cover, main PCB and mixer PCB out; a user fitted an NS6II VRS10304535', 'c': '3p', 'src': 'raw/pages/enginedj-community_54878_fader-replacement-for-denon-sc-live-4.txt'},
    ],
    'under_fader_plate': 'the faders sit on the mixer PCB under the mixer plate (community thread)',
    'not_known': ['FCC ID (not on the saved label photo; fccid sites walled)', 'processor and RAM', 'screw count and positions', 'speaker positions under the grilles (assumed one driver under each)'],
}
models_3d = {'exact': None, 'nearest': [], 'searched': [], 'note': 'no 3D model searched for or downloaded in this run (brief: never import or trace one)',
             'technique_refs': 'engine display part with tilt_deg / raise_mm; model/extra.js for the pod profile'}

# reference files from raw/sources.json (all kept, data only)
src = json.load(open(os.path.join(HERE, 'raw', 'sources.json')))
reference_files = []
for e in src:
    if not e.get('file'): continue
    r = {k: e.get(k) for k in ('file', 'url', 'page_url', 'kind', 'view', 'source_type', 'owner', 'pixels', 'notes') if e.get(k) is not None}
    r['file'] = 'raw/' + r['file'] if not r['file'].startswith('raw/') else r['file']
    reference_files.append(r)
used = {DRW.split('#')[0]: 'measuring source: page 23 vector top drawing (15,359 paths), pages 23-27 feature text, page 27 front/rear (raster), p.107-108 specs',
        ZZT: 'best straight-on top; verification overlay; camera solve', ZZF: 'front elevation: heights, headphone jacks', ZZB: 'rear elevation: every rear socket',
        UNDER: 'feet and base', TH_TOP: 'real-photo check of colours and layout'}
for r in reference_files:
    if r['file'] in used: r['used_for'] = used[r['file']]
reference_links = [
    {'url': e.get('url') or e.get('page_url'), 'kind': e.get('kind'), 'owner': e.get('owner'), 'notes': e.get('notes')}
    for e in src if not e.get('file') and (e.get('url') or e.get('page_url'))
]
gaps = [
    'No published fader travel: 45 / 45 / 100 mm are from the drawing scales.',
    'Knob, key and fader-cap heights are estimates (the maker elevations are slightly from above); jog 17.3 mm and pod 43.1 mm are measured.',
    'Pod tilt (19 deg) comes from foreshortening in the drawing, not a published figure.',
    'Base inset (45 mm) and the six feet are read off one 800 px underside photo; tol about 4 mm.',
    'Weight conflict 12.8 lb (maker) against 13.6 lb (Amazon) not resolved.',
    'Speaker driver positions under the grilles, PCB outlines and screw positions are not known.',
    'Rear socket sizes are photo estimates (tol about 1 mm); the guide page 27 rear drawing is raster only.',
    'Pad light-bar colours are the render defaults, not a fixed scheme; the jog side ribs are counted (about 30) but their exact angle is estimated.',
]

dossier = {
    'schema_version': '1.1', 'id': 'sc-live-4', 'generated': datetime.date.today().isoformat(),
    'identity': {'brand': 'Denon DJ', 'model': 'SC LIVE 4', 'maker': 'inMusic Brands (Denon DJ)', 'category': 'standalone DJ system', 'decks': 4, 'mixer_channels': 4,
                 'year_released': V(2022, '3p', 'raw/pages/press_djtechtools_sc-live-2-sc-live-4.txt', 'announced 2022-11-02'),
                 'item_no': None,
                 'naming': 'Show as "in the style of a 4-deck standalone DJ system"; never as the maker\'s or as affiliated.',
                 'sibling': 'SC LIVE 2 (2-deck version, same platform)',
                 'variants': [{'name': 'SC LIVE 4 WHITE', 'v': 'same unit in a white finish, announced 2025-06-04', 'c': '3p', 'src': 'raw/pages/press_mixdown_sc-live-4-white.txt'}]},
    'coordinate_system': {'units': 'mm', 'top': 'origin at the rear-left corner of the main top face seen from above, DJ at the bottom; x right, y toward the DJ. The screen pod overhangs the rear, so its y values are negative.',
                          'screen_pod': 'pod controls give plan x, y; base_z is the tilted pod surface height above the top face at that point; tilt 19 deg toward the DJ',
                          'front': 'x as on top, z up from the desk', 'rear': 'x in the unit frame; x_rear_view from the viewer\'s left looking at the back; z up from the desk',
                          'left_panel': 'y as on top, z up from the desk', 'right_panel': 'y as on top, z up from the desk',
                          'heights': f'h is height above the top face; the top face is {TOPZ} mm above the desk'},
    'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party (in the saved page text)', 'drw': 'measured on the maker\'s to-scale vector drawing (guide v5.4.0 p.23), scaled so the width is the published 28.3 in',
                        'photo': 'measured on a maker render or photo scaled by a published size', 'est': 'estimate', 'mem': 'model memory, not checked'},
    'body': body, 'materials': materials, 'specs': specs, 'io': io,
    'top_panel': {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': prints,
                  'print_source': 'legends and frames re-set as text and shapes from the drawing positions; brand_mark zones left blank'},
    'left_panel': left_panel, 'right_panel': right_panel, 'front_panel': front, 'rear_panel': rear,
    'internals': internals, 'models_3d': models_3d, 'reference_files': reference_files, 'reference_links': reference_links, 'gaps': gaps,
}
json.dump(dossier, open(os.path.join(HERE, 'dossier.json'), 'w'), indent=1, ensure_ascii=False)
print('controls', len(controls), 'prints', len(prints), 'rear', len(rear_controls), 'files', len(reference_files), 'links', len(reference_links))
