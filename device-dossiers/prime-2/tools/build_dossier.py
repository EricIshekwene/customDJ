"""Write dossier.json for the 2-deck standalone unit (prime-2) from the measurements in this file.

usage: python3 -I tools/build_dossier.py            (run from the device folder)

Every top-panel number below was read by our own scripts (tools/vec_shapes.py, tools/blobs.py, tools/clean_render.py,
tools/region.py, tools/near.py) off the maker's vector top drawing in the Engine OS user guide v5.4.0, page 13, scaled so
the body width equals the published 644.8 mm: 1.314641 mm per pt, origin pt (53.273, 133.92). Front, rear and heights come
from the vector front / rear elevations on page 17 (tools/elev_region.py, 1.375957 mm per pt, same width). Raw files are
only read, never run.
"""
import json, math, os, datetime

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GUIDE = 'raw/manuals/engine-os-user-guide-prime-sclive-v5.4.0.pdf'
DRW = GUIDE + '#page=13'
FR = GUIDE + '#page=17'
FEAT = GUIDE + '#page=14'
UG = 'raw/manuals/prime-2-user-guide-v1.6.pdf'
SPEC = UG + '#page=32'
SPEC2 = UG + '#page=33'
BOX = UG + '#page=5'
ZZT = 'raw/photos-retailer/zzounds_Prime2_top_media_8x10_812112.jpg'
ZZF = 'raw/photos-retailer/zzounds_Prime2_Front_web_812107.jpg'
ZZB = 'raw/photos-retailer/zzounds_Prime2_Back_web_812108.jpg'
ZZH = 'raw/photos-retailer/zzounds_Prime2_Hero_web_812106.jpg'
UNDER = 'raw/photos-retailer/thomann_482965_15062090_800.jpg'
END = 'raw/photos-retailer/gear4music_678784.jpg'
REAR34 = 'raw/photos-other/bonedo_10_Denon_DJ_Prime_2.jpg'
LABEL = 'raw/photos-other/bonedo_47_Denon_DJ_Prime_2_Test.jpg'
PP = 'raw/pages/denondj_prime-2_product-page.txt'
W, D = 644.8, 356.0
TOPZ = 88.7          # top face above the desk (front elevation)
FOOT = 41.9          # underside of the upper shell = top of the four feet (front elevation)
TILT = 19.8          # screen slab tilt toward the DJ
T = math.tan(math.radians(TILT))
RDX = 396.38         # the right deck is the left deck moved right by this much (not mirrored)
POD = {'x0': 232.5, 'x1': 412.2, 'y0': -35.47, 'y1': 77.06}
POD_FRONT_Z, POD_REAR_Z = 89.1, 129.5

def r2(v): return round(v, 2)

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

def box_text(cx, cy, w, h, text, section, **kw):
    return PR('printed_box', [cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], section, text=text, color='#d9d9db', text_color='#121214', r=0.4, **kw)

def text(x, y, w, h, t, section, size=None, color=None, align=None, **kw):
    k = {'text': t}
    if size: k['text_size'] = size
    if color: k['color'] = color
    if align: k['align'] = align
    k.update(kw)
    return PR('printed_text', [x - w / 2, y - h / 2, x + w / 2, y + h / 2], section, **k)

def line(x0, y0, x1, y1, section, color='#d9d9db', **kw):
    return PR('printed_line', [x0, y0, x1, y1], section, color=color, **kw)

def ring(cx, cy, r0, r1, section, color, **kw):
    return PR('recess_ring', None, section, centre=[r2(cx), r2(cy)], r0=r0, r1=r1, color=color, **kw)

DOTS = {'dots': 11, 'gap_mm': 1.3, 'note': 'printed dot scale from 7 to 5 o\'clock (maker render); the drawing has no scale'}
DIM = '#a2a3a7'
WHITE = '#f4f4f6'; BLUE = '#35a8ff'; GREEN = '#22d36a'
H_KNOB = 21.0; H_KEY = 2.0

def knob(cid, sec, name, x, y, ref, dia=13.2, skirt=16.0, style='knob_pointer', h=H_KNOB, **kw):
    kw.setdefault('scale', DOTS)
    return C(cid, sec, 'knob', name, x, y, ref, dia=dia, skirt_dia=skirt, h=h, shape='round', style=style,
             cf=conf(h='drw', th=1.5), **kw)

def rkey(cid, sec, name, x, y, ref, w, d, face=None, hole=None, style='framed', light=WHITE, cap_text=None, cap_icon=None,
         corner_r=1.2, h=H_KEY, src=DRW, cf=None, **kw):
    c = C(cid, sec, 'button', name, x, y, ref, src=src, cf=cf or conf(h='drw', th=1.0), w=w, d=d, h=h, shape='rounded_rect', style=style,
          light=light, corner_r=corner_r, **kw)
    if face: c['face'] = {'w': face[0], 'd': face[1]}
    if hole: c['hole'] = {'w': hole[0], 'd': hole[1]}
    if cap_text: c['cap_text'] = cap_text
    if cap_icon: c['cap_icon'] = cap_icon
    return c

# small framed key used all over (cap 16.1 x 6.08 in a 18.7 x 8.6 opening)
SK = dict(w=18.6, d=8.5, face=(16.1, 6.08), hole=(18.7, 8.6))

# ---------------------------------------------------------------- decks
PAD_COLS = {  # pad outline colours as lit in the maker top render (sampled)
    'left': [['#e044d8', '#a35cf2', '#29c4d6', '#29c4d6'], ['#2f9bff', '#29c4d6', '#ff4d6d', '#29c4d6']],
    'right': [['#e044d8', '#29c4d6', '#e044d8', '#29c4d6'], ['#29c4d6', '#29c4d6', '#29c4d6', '#ff4d6d']],
}

DECK_SCREWS = [(8.4, 83.3), (120.7, 83.3), (240.6, 83.3), (61.0, 129.6), (195.2, 147.1), (8.0, 169.0), (195.2, 243.3), (7.8, 251.3),
               (241.0, 257.9), (60.8, 260.7), (52.3, 343.0), (120.5, 343.0), (239.4, 343.0)]

def deck(side):
    dx = 0.0 if side == 'left' else RDX; sec = 'deck_' + side
    X = lambda x: x + dx
    def K(name): return f'{sec}.{name}'
    # loop section
    C(K('auto_loop'), sec, 'encoder', 'Auto Loop / Loop Move (push encoder)', X(28.42), 103.52, 40,
      dia=13.46, ring_dia=14.97, skirt_dia=14.97, top_dia=8.0, h=21.3, shape='round', style='encoder chrome_cap',
      function='turn: loop size; press: auto loop on/off; Shift-turn: loop move', cf=conf(h='drw', th=1.5))
    PR('printed_line', [X(9.35), 88.96, X(47.6), 89.3], sec, color='#d9d9db', note='loop frame top')
    PR('printed_line', [X(9.35), 88.96, X(9.7), 136.88], sec, color='#d9d9db', note='loop frame left')
    PR('printed_line', [X(47.25), 88.96, X(47.6), 136.88], sec, color='#d9d9db', note='loop frame right')
    PR('printed_line', [X(9.35), 136.54, X(20.6), 136.88], sec, color='#d9d9db', note='loop frame bottom, broken by LOOP')
    PR('printed_line', [X(36.4), 136.54, X(47.6), 136.88], sec, color='#d9d9db')
    text(X(28.5), 136.7, 14, 2.6, 'LOOP', sec, 2.0)
    text(X(28.45), 93.2, 12, 2.4, 'AUTO', sec, 1.9, c='photo', src=ZZT)
    box_text(X(28.51), 113.67, 13.97, 3.38, 'MOVE', sec)
    text(X(28.5), 117.7, 16, 2.4, 'MANUAL', sec, 1.9)
    for nm, x, t in (('loop_in', 19.56, 'IN'), ('loop_out', 37.26, 'OUT')):
        rkey(K(nm), sec, f'Loop {t}', X(x), 127.0, 41, 11.0, 8.4, face=(9.8, 5.78), hole=(11.63, 9.52), cap_text=t, corner_r=1.0)
    # stop time, vinyl, sync
    knob(K('stop_time'), sec, 'Stop time', X(224.7), 98.64, 25, dia=13.2, skirt=14.98, scale=None)
    PR('printed_arc', None, sec, centre=[r2(X(224.7)), 98.64], r=9.4, from_deg=135, to_deg=405, line_mm=1.1, color='#d9d9db', note='thick arc, FAST to SLOW')
    text(X(215.0), 109.5, 7, 2.2, 'FAST', sec, 1.5); text(X(234.0), 109.5, 7, 2.2, 'SLOW', sec, 1.5)
    text(X(224.7), 113.4, 16, 2.4, 'STOP TIME', sec, 1.9)
    rkey(K('vinyl'), sec, 'Vinyl mode', X(224.63), 123.77, 26, 19.05, 9.01, face=(15.79, 5.79), cap_text='VINYL', light=BLUE)
    PR('printed_frame', [X(224.63 - 11.32), 123.77 - 6.29, X(224.63 + 11.32), 123.77 + 6.29], sec, r=1.6, color='#55565a', line_mm=0.45, note='raised bezel round the key')
    rkey(K('sync'), sec, 'Sync / Sync off', X(215.83), 141.5, 27, 11.0, 8.4, face=(10.0, 5.97), hole=(11.6, 9.52), cap_text='SYNC', light=GREEN, corner_r=1.0)
    rkey(K('key_sync'), sec, 'Key lock / Key sync', X(233.53), 141.5, 28, 11.0, 8.4, face=(10.0, 5.97), hole=(11.6, 9.52), style='framed_icon', cap_icon='note', light=BLUE, corner_r=1.0)
    PR('printed_frame', [X(206.5), 134.0, X(243.5), 147.0], sec, r=1.0, color='#3a3b3e', line_mm=0.3, note='frame round the two keys')
    box_text(X(215.9), 149.05, 8.0, 3.0, 'OFF', sec)
    text(X(234.0), 149.0, 17, 2.2, '\u2014 KEY SYNC', sec, 1.5)
    # pitch
    C(K('pitch'), sec, 'pitch_fader', 'Pitch fader', X(224.70), 219.0, 29, orientation='vertical',
      slot={'x': r2(X(224.70)), 'y0': 164.03, 'y1': 274.04, 'w': 2.7}, travel_mm=99.5,
      travel_conf={'c': 'drw', 'src': DRW, 'note': 'no published figure; the printed scale spans 99.5 mm'},
      cap={'w': 17.52, 'd': 19.52, 'h': 14.5, 'color': '#c9cbcf', 'finish': 'silver metal-look cap, dark centre line', 'shape': 'pitch'},
      cap_position_note='drawn at the centre detent as in the maker top render',
      scale={'x0': r2(X(214.92)), 'x1': r2(X(234.64)), 'y0': 169.18, 'y1': 268.67, 'ticks': 27, 'major_every': 13},
      cf=conf(h='drw', th=1.5))
    PR('printed_fill', [X(224.71 - 10.44), 219.01 - 62.21, X(224.71 + 10.44), 219.01 + 62.21], sec, color='#0c0c0d', r=1.14, note='black pitch-fader plate')
    text(X(209.2), 159.1, 4, 3, '\u2212', sec, 2.8); text(X(209.2), 278.9, 4, 3, '+', sec, 2.8)
    line(X(209.05), 161.3, X(209.35), 216.6, sec); line(X(209.05), 221.6, X(209.35), 276.8, sec)
    C(K('pitch_centre_led'), sec, 'led_meter', 'Pitch centre light', X(209.11), 219.0, 29, dia=2.5,
      leds={'count': 1, 'dia': 2.2, 'pitch': 0, 'y0': 219.0, 'colors': [GREEN], 'lit': 0}, style='single_led',
      note='small round light on the pitch line at 0 % (drawing: rings 2.2 / 2.5 mm); colour not confirmed')
    # slip, censor
    C(K('slip'), sec, 'button', 'Slip / Grid edit', X(191.41), 274.74, 32, dia=10.79, hole_dia=11.97, ring_outer_dia=12.97, h=H_KEY,
      shape='round', style='transport', cap_text='SLIP', light=GREEN, cf=conf(h='drw', th=1.0))
    text(X(191.4), 283.0, 16, 2.2, '\u2014 GRID EDIT', sec, 1.5)
    rkey(K('censor'), sec, 'Censor / Reverse', X(19.52), 186.22, 33, 19.05, 9.01, face=(16.1, 6.07), cap_text='CENSOR', light=GREEN)
    PR('printed_frame', [X(19.52 - 11.32), 186.22 - 6.29, X(19.52 + 11.32), 186.22 + 6.29], sec, r=1.6, color='#55565a', line_mm=0.45, note='raised bezel round the key')
    box_text(X(19.52), 196.83, 16.9, 3.24, 'REVERSE', sec)
    # track skip / beat jump
    for nm, x, ic, ref in (('track_skip_back', 18.02, 'arrow_left', 21), ('track_skip_fwd', 39.51, 'arrow_right', 21)):
        C(K(nm), sec, 'button', 'Track skip ' + ('back' if 'back' in nm else 'forward'), X(x), 240.63, ref, dia=11.5, hole_dia=12.3,
          ring_outer_dia=14.79, h=H_KEY, shape='round', style='round_legend', cap_icon=ic, light=WHITE,
          note='cap shows |<< and >>| (drawn as arrows)', cf=conf(h='drw', th=1.0))
        ring(X(x), 240.63, 7.05, 7.4, sec, '#d9d9db', note='white ring round the key')
    PR('printed_frame', [X(28.72 - 19.99), 240.6 - 9.2, X(28.72 + 19.99), 240.6 + 9.2], sec, r=9.2, color='#8d8f94', line_mm=0.35, note='pill frame')
    text(X(28.7), 229.0, 22, 2.4, 'TRACK SKIP', sec, 1.9)
    for nm, x, ic in (('beat_jump_back', 18.02, 'arrow_left'), ('beat_jump_fwd', 39.51, 'arrow_right')):
        C(K(nm), sec, 'button', 'Beat jump ' + ('back' if 'back' in nm else 'forward'), X(x), 264.03, 22, dia=11.5, hole_dia=12.3,
          ring_outer_dia=14.79, h=H_KEY, shape='round', style='round_legend', cap_icon=ic, light=WHITE,
          note='cap shows a curved arrow (drawn as a plain arrow)', cf=conf(h='drw', th=1.0))
        ring(X(x), 264.03, 7.05, 7.4, sec, '#d9d9db')
    PR('printed_frame', [X(28.72 - 19.99), 264.0 - 9.2, X(28.72 + 19.99), 264.0 + 9.2], sec, r=9.2, color='#8d8f94', line_mm=0.35, note='pill frame')
    text(X(28.7), 252.4, 22, 2.4, 'BEAT JUMP', sec, 1.9)
    box_text(X(28.84), 276.26, 17.67, 3.24, 'SEARCH', sec)
    # cue, play
    rkey(K('cue'), sec, 'Cue', X(28.72), 297.75, 23, 29.9, 24.69, face=(26.49, 21.4), hole=(33.57, 28.34), cap_text='CUE', light=WHITE, corner_r=1.4)
    PR('printed_frame', [X(28.72 - 16.79), 297.75 - 14.17, X(28.72 + 16.79), 297.75 + 14.17], sec, r=2.7, color='#7c7e83', line_mm=0.9, note='grey bezel round the opening')
    rkey(K('play_pause'), sec, 'Play / Pause', X(28.72), 328.61, 24, 29.9, 24.69, face=(26.49, 21.4), hole=(33.57, 28.34), style='framed_icon',
         cap_icon='play_pause', light=GREEN, corner_r=1.4)
    PR('printed_frame', [X(28.72 - 16.79), 328.61 - 14.17, X(28.72 + 16.79), 328.61 + 14.17], sec, r=2.7, color='#7c7e83', line_mm=0.9)
    box_text(X(28.82), 345.68, 16.0, 2.99, 'STUTTER', sec)
    # pad modes
    for nm, x, cap, ref in (('pad_mode_hot_cue', 80.08, 'HOT CUE', 35), ('pad_mode_loop', 107.08, 'LOOP', 36),
                            ('pad_mode_roll', 134.09, 'ROLL', 37), ('pad_mode_slicer', 161.09, 'SLICER', 38)):
        rkey(K(nm), sec, f'Pad mode: {cap.title()}', X(x), 290.22, ref, 22.29, 8.56, face=(19.69, 6.09), cap_text=cap,
             light=BLUE if nm.endswith('hot_cue') else WHITE, corner_r=1.3)
    text(X(107.1), 296.3, 18, 2.0, 'AUTOLOOP', sec, 1.5); text(X(161.1), 296.3, 20, 2.0, 'SLICER LOOP', sec, 1.5)
    text(X(68.6 + 18), 281.0, 36, 2.4, 'PERFORMANCE MODES', sec, 1.7, align='left')
    line(X(100.0), 279.35, X(172.0), 279.65, sec)
    ring(X(120.58), 297.85, 0.0, 3.05, sec, '#070708', note='plate screw (hex socket)')
    # pads
    xs = [80.17, 107.17, 134.17, 161.17]; ys = [310.12, 332.52]
    for r, y in enumerate(ys):
        for i, x in enumerate(xs):
            C(K(f'pad_{r * 4 + i + 1}'), sec, 'performance_pad', f'Performance pad {r * 4 + i + 1}', X(x), y, 34,
              w=19.69, d=15.71, top={'w': 18.34, 'd': 14.63}, h=2.5, shape='rounded_rect', style='unlit edge_lit', cap_color='#1c1d1f',
              corner_r=1.2, light='RGB', photo_color=PAD_COLS[side][r][i],
              edge_light={'line_mm': 0.65, 'note': 'only the pad edge lights (RGB), the dark top stays unlit (maker render, real photos)'},
              cf=conf(h='est', th=1.0))
    # parameter, pitch bend, shift
    rkey(K('param_right'), sec, 'Parameter right', X(191.57), 310.12, 39, **SK, style='framed_icon', cap_icon='arrow_right')
    rkey(K('param_left'), sec, 'Parameter left', X(191.57), 332.53, 39, **SK, style='framed_icon', cap_icon='arrow_left')
    text(X(191.6), 321.3, 20, 2.2, 'PARAMETER', sec, 1.6, c='photo', src=ZZT)
    for nm, x, t in (('pitch_bend_down', 215.93, '\u2212'), ('pitch_bend_up', 233.63, '+')):
        rkey(K(nm), sec, 'Pitch bend ' + ('down' if 'down' in nm else 'up'), X(x), 298.29, 30, 11.0, 8.4, face=(10.0, 5.98), hole=(11.61, 9.52),
             cap_text=t, light=GREEN, corner_r=1.0)
    text(X(224.7), 289.4, 20, 2.4, 'PITCH BEND', sec, 1.8)
    PR('printed_frame', [X(206.5), 292.0, X(243.5), 304.0], sec, r=1.0, color='#3a3b3e', line_mm=0.3)
    box_text(X(224.74), 307.36, 15.09, 3.24, 'RANGE', sec)
    rkey(K('shift'), sec, 'Shift', X(224.74), 322.62, 31, 19.07, 9.03, face=(14.53, 4.02), cap_text='SHIFT', light=WHITE)
    PR('printed_frame', [X(224.74 - 11.33), 322.62 - 6.29, X(224.74 + 11.33), 322.62 + 6.29], sec, r=1.6, color='#55565a', line_mm=0.45)
    # jog
    C(K('jog'), sec, 'jog_wheel', 'Platter (capacitive touch) with platter display', X(120.61), 191.45, 19,
      dia=152.65, top_dia=131.81, h=16.0, hub_dia=68.1, display_dia=56.0, recess_dia=155.2,
      top_ring={'inner_dia': 126.7, 'outer_dia': 131.5, 'color': '#b9bcc1', 'note': 'bright metal ring at the edge of the top disc'},
      rim_color='#26272a', top_finish='grooved', top_color='#1d1e21', ring_count=22, style='jog cone display_centre', display_accent='#4aa3ff',
      cone={'top_dia': 135.6, 'top_h': 14.8, 'fins': 30, 'fin_color': '#7d8086', 'note': 'dark cone skirt from the 152.65 mm base up to 135.6 mm, about 30 angled fins (turbine look)'},
      display={'size_in': {'v': 2.2, 'c': 'pub', 'src': SPEC2}, 'type': 'full-colour LED-backlit display'},
      profile='low platter: finned dark cone skirt, bright metal ring at the top edge, grooved vinyl-look top, glossy black bezel and round colour display in the centre',
      cf=conf(h='drw', th=1.0))
    ring(X(120.61), 191.45, 77.6, 80.37, sec, '#a6a9ae', note='bright ring on the plate round the platter well (rings 155.2 to 160.7 mm)')
    PR('printed_arc', None, sec, centre=[r2(X(120.61)), 191.45], r=88.5, from_deg=112, to_deg=145, line_mm=0.5, color='#d9d9db', note='REV arrow arc')
    PR('printed_arc', None, sec, centre=[r2(X(120.61)), 191.45], r=88.5, from_deg=35, to_deg=68, line_mm=0.5, color='#d9d9db', note='FWD arrow arc')
    text(X(75.0), 272.0, 8, 2.4, 'REV', sec, 1.6); text(X(166.0), 272.0, 8, 2.4, 'FWD', sec, 1.6)
    text(X(69.5), 268.6, 3, 2.4, '\u2212', sec, 2.0); text(X(171.5), 268.6, 3, 2.4, '+', sec, 2.0)
    for x, y in DECK_SCREWS:
        ring(X(x), y, 0.0, 2.6, sec, '#070708', c='photo', src=ZZT, note='plate screw: dark disc found by circle fit on the maker top render (both decks pooled, about 1 mm)')
    PR('brand_mark', [X(85.0), 92.0, X(156.0), 99.0] if side == 'left' else [X(91.6), 92.0, X(148.6), 99.0], sec,
       note='maker logo (left deck) / model name (right deck) on the deck plate; not drawn')

deck('left'); deck('right')

# ---------------------------------------------------------------- top band: mic, FX 1 (left) and master, FX 2, media (right)
L = 'top_left'
for i, y in ((1, 17.26), (2, 47.53)):
    rkey(f'{L}.mic{i}_on', L, f'Mic {i} on/off', 32.93, y, 46, **SK, cap_text='ON', light=WHITE)
    text(14.5, y + 0.05, 5, 4, str(i), L, 3.2)
text(31.0, 32.2, 10, 3.2, 'MIC', L, 2.6)
for i, y in ((1, 17.51), (2, 47.77)):
    knob(f'{L}.mic{i}_level', L, f'Mic {i} level', 63.14, y, 47, style='grey cap', cap_color='#a7a9ad', body_color='#8a8c91', sublabel='LEVEL')
    text(55.6, y + 8.4, 5, 2.2, '\u2212\u221e', L, 1.5); text(70.6, y + 8.4, 5, 2.2, '+20', L, 1.5)
    C(f'{L}.mic{i}_peak', L, 'led_meter', f'Mic {i} signal light', 71.85, y - 8.45, 47, dia=2.4,
      leds={'count': 1, 'dia': 2.2, 'pitch': 0, 'y0': r2(y - 8.45), 'colors': [GREEN], 'lit': 1}, style='single_led')
    ring(67.5, y - 8.2, 0.8, 1.1, L, '#d9d9db', note='printed ring legend next to the light')
line(70.0, 17.35, 88.0, 17.65, L); line(70.0, 47.62, 88.0, 47.92, L); line(87.85, 17.35, 88.15, 47.92, L); line(88.0, 30.77, 91.0, 31.07, L)
for nm, x in (('low', 99.01), ('mid', 134.51), ('high', 170.01)):
    knob(f'{L}.mic_eq_{nm}', L, f'Mic EQ {nm}', x, 30.92, 48, sublabel=nm.upper())
    text(x - 8.0, 39.5, 5, 2.2, '\u221215', L, 1.5); text(x + 8.0, 39.5, 5, 2.2, '+15', L, 1.5)
line(107.0, 30.77, 126.5, 31.07, L); line(142.5, 30.77, 162.0, 31.07, L)
C(f'{L}.talkover', L, 'button', 'Talkover', 198.89, 32.87, 49, dia=9.0, hole_dia=9.26, h=H_KEY, shape='round', style='transport', cap_text=' ',
  light=GREEN, note='small dark key in a green lit ring (cap 6.0 mm, ring 9.0 mm)', cf=conf(h='drw', th=1.0))
text(198.9, 23.5, 20, 2.4, 'TALKOVER', L, 1.8)
line(88.3, 50.05, 211.7, 50.35, L, note='divider between the mic and FX rows')
C(f'{L}.fx1_select', L, 'encoder', 'FX 1 select', 98.94, 63.07, 43, dia=13.46, ring_dia=15.04, skirt_dia=15.04, top_dia=8.0, h=H_KNOB,
  shape='round', style='encoder', sublabel='FX SELECT', cf=conf(h='drw', th=1.5))
C(f'{L}.fx1_time', L, 'encoder', 'FX 1 time / parameter', 134.56, 63.07, 44, dia=13.46, ring_dia=15.04, skirt_dia=15.04, top_dia=8.0, h=H_KNOB,
  shape='round', style='encoder', sublabel='FX TIME', cf=conf(h='drw', th=1.5))
knob(f'{L}.fx1_wet_dry', L, 'FX 1 wet/dry', 170.0, 63.07, 45, sublabel='WET/DRY')
text(163.0, 71.0, 6, 2.0, 'MIN', L, 1.4); text(177.0, 71.0, 6, 2.0, 'MAX', L, 1.4)
PR('printed_pattern', [106.0, 60.5, 127.0, 65.6], L, step_mm=1.0, dot_mm=0.42, color='#6b6d72', note='dotted band between the FX knobs')
PR('printed_pattern', [142.0, 60.5, 162.0, 65.6], L, step_mm=1.0, dot_mm=0.42, color='#6b6d72')
rkey(f'{L}.fx1_on', L, 'FX 1 on/off', 199.68, 64.63, 42, **SK, cap_text='ON', light=BLUE)
text(199.5, 57.5, 10, 3.2, 'FX 1', L, 2.6)
text(14.7 + 20, 74.0, 40, 2.4, 'SMART DJ CONSOLE', L, 1.6, align='left',
     note='as on the v5.4.0 drawing; the 2020 maker render prints "2-DECK STAND-ALONE / PROFESSIONAL DJ CONSOLE" here')

R = 'top_right'
knob(f'{R}.master', R, 'Master level', 451.89, 30.95, 50, dia=16.5, skirt=18.9, style='grey cap', cap_color='#a7a9ad', body_color='#8a8c91', label='MASTER', sublabel='LEVEL')
knob(f'{R}.booth', R, 'Booth level', 487.61, 30.95, 51, style='grey cap', cap_color='#a7a9ad', body_color='#8a8c91', label='BOOTH', sublabel='LEVEL')
knob(f'{R}.aux', R, 'Aux level', 522.77, 30.95, 52, style='grey cap', cap_color='#a7a9ad', body_color='#8a8c91', label='AUX', sublabel='LEVEL')
for x in (451.89, 487.61, 522.77):
    text(x - 8.0, 41.5, 5, 2.2, '\u2212\u221e', R, 1.5); text(x + 8.0, 41.5, 5, 2.2, '+10', R, 1.5)
C(f'{R}.aux_peak', R, 'led_meter', 'Aux signal light', 531.48, 22.49, 52, dia=2.4,
  leds={'count': 1, 'dia': 2.2, 'pitch': 0, 'y0': 22.49, 'colors': [GREEN], 'lit': 1}, style='single_led')
ring(527.2, 22.3, 0.8, 1.1, R, '#d9d9db'); ring(493.0, 20.0, 0.8, 1.1, R, '#d9d9db', note='printed ring legend')
line(468.85, 16.0, 469.15, 44.0, R); line(504.85, 16.0, 505.15, 44.0, R)
rkey(f'{R}.aux_cue', R, 'Aux cue', 552.86, 30.75, 53, **SK, cap_text='CUE', light=WHITE)
line(531.5, 30.6, 543.0, 30.9, R)
line(433.3, 50.05, 569.7, 50.35, R)
C(f'{R}.fx2_select', R, 'encoder', 'FX 2 select', 451.87, 63.11, 43, dia=13.46, ring_dia=15.04, skirt_dia=15.04, top_dia=8.0, h=H_KNOB,
  shape='round', style='encoder', sublabel='FX SELECT', cf=conf(h='drw', th=1.5))
C(f'{R}.fx2_time', R, 'encoder', 'FX 2 time / parameter', 487.48, 63.11, 44, dia=13.46, ring_dia=15.04, skirt_dia=15.04, top_dia=8.0, h=H_KNOB,
  shape='round', style='encoder', sublabel='FX TIME', cf=conf(h='drw', th=1.5))
knob(f'{R}.fx2_wet_dry', R, 'FX 2 wet/dry', 522.89, 63.07, 45, sublabel='WET/DRY')
text(515.9, 71.0, 6, 2.0, 'MIN', R, 1.4); text(529.9, 71.0, 6, 2.0, 'MAX', R, 1.4)
PR('printed_pattern', [458.9, 60.5, 479.9, 65.6], R, step_mm=1.0, dot_mm=0.42, color='#6b6d72')
PR('printed_pattern', [494.9, 60.5, 514.9, 65.6], R, step_mm=1.0, dot_mm=0.42, color='#6b6d72')
rkey(f'{R}.fx2_on', R, 'FX 2 on/off', 552.92, 64.63, 42, **SK, cap_text='ON', light=BLUE)
text(553.0, 57.5, 10, 3.2, 'FX 2', R, 2.6)
# media
PR('printed_fill', [592.15 - 5.55, 29.95 - 17.65, 592.15 + 5.55, 29.95 + 17.65], R, color='#0b0b0c', r=1.2, note='SD slot surround')
PR('recess', [578.7, 22.0, 584.5, 38.0], R, color='#070708', r=2.9, note='thumb recess beside the card slot')
C(f'{R}.sd_slot', R, 'socket', 'SD card slot', 592.1, 29.4, 54, w=1.8, d=22.6, hgt=22.6, style='sd', note='card goes in vertically, label toward the DJ')
C(f'{R}.sd_led', R, 'led_meter', 'SD light', 593.18, 59.41, 54, leds={'count': 1, 'shape': 'rect', 'w': 4.8, 'd': 1.84, 'pitch': 0, 'y0': 59.41, 'colors': [GREEN], 'lit': 1},
  style='single_led')
PR('printed_fill', [613.99 - 5.08, 22.9 - 10.93, 613.99 + 5.08, 22.9 + 10.93], R, color='#2c2d30', r=1.59, note='USB 1 bezel')
C(f'{R}.usb1', R, 'socket', 'USB 1 port (USB-A)', 613.99, 22.9, 55, w=10.17, d=21.87, hgt=21.87, opening={'w': 12.5, 'hgt': 5.1}, rotation_deg=90, style='usb_a',
  note='vertical USB-A socket')
C(f'{R}.usb1_led', R, 'led_meter', 'USB 1 light', 614.07, 38.44, 55, leds={'count': 1, 'shape': 'rect', 'w': 4.8, 'd': 1.84, 'pitch': 0, 'y0': 38.44, 'colors': [GREEN], 'lit': 0},
  style='single_led')
text(592.2, 8.0, 8, 2.2, 'SD', R, 1.6, c='photo', src=ZZT); text(614.0, 8.0, 10, 2.2, 'USB 1', R, 1.6, c='photo', src=ZZT)
C(f'{R}.eject', R, 'button', 'Eject / Source', 623.58, 53.55, 56, dia=8.7, hole_dia=11.0, ring_outer_dia=14.45, h=H_KEY, shape='round', style='round_legend',
  cap_icon='arrow_up', light=WHITE, cf=conf(h='drw', th=1.0))
ring(623.58, 53.55, 6.55, 7.2, R, '#d9d9db', note='bezel ring')
text(573.0, 5.6, 14, 2.4, 'POWER', R, 1.6)
line(580.5, 5.45, 586.0, 5.75, R); line(585.7, 0.5, 586.0, 5.75, R)
PR('brand_mark', [577.0, 69.0, 612.0, 75.0], R, note='software logo; not drawn')

# ---------------------------------------------------------------- mixer
M = 'mixer'
C('mixer.browse', M, 'encoder', 'Browse (push encoder)', 322.4, 104.12, 2, dia=19.7, ring_dia=24.97, skirt_dia=24.97, h=17.8,
  shape='round', style='encoder large chrome_cap', light=None, note='chrome dome cap; white bezel ring 27.4 mm; top at z 106.5 on the front elevation', cf=conf(h='drw', th=1.5))
ring(322.4, 104.12, 12.5, 13.7, M, '#d0d2d6', note='bright bezel ring round the browse knob')
PR('recess', [322.45 - 25.05, 104.15 - 20.45, 322.45 + 25.05, 104.15 + 20.45], M, color='#070708', r=3.0, note='well under the four browse keys')
for nm, x, y, t, ref, ic in (('back', 308.56, 92.6, 'BACK', 3, None), ('fwd', 336.26, 92.6, 'FWD', 4, None),
                             ('load_left', 308.56, 115.7, 'LOAD', 5, 'arrow_left'), ('load_right', 336.26, 115.7, 'LOAD', 6, 'arrow_right')):
    c = rkey(f'mixer.{nm}', M, {'back': 'Back', 'fwd': 'Forward', 'load_left': 'Load to deck 1', 'load_right': 'Load to deck 2'}[nm], x, y, ref,
             21.3, 16.73, style='framed', cap_text=t, light=WHITE, corner_r=1.6, shape_note='quarter key: the inner corner is cut by a 14.2 mm radius round the browse knob')
    c['shape'] = 'quarter_key'; c['cutout'] = {'centre': [322.4, 104.12], 'r': 14.2}
    if ic: c['cap_icon_extra'] = ic
rkey('mixer.view', M, 'View', 322.44, 135.44, 7, 17.6, 7.9, face=(15.29, 5.42), cap_text='VIEW', light=WHITE)
text(322.4, 128.6, 14, 2.2, '\u2014 MENU', M, 1.6)
line(294.15, 78.0, 294.45, 304.0, M, note='white rule left of the master section')
line(350.15, 78.0, 350.45, 304.0, M, note='white rule right of the master section')
LED_COLS = ['#2f7bff', '#f2f2f4', '#f2f2f4', '#f2f2f4', GREEN, GREEN, GREEN, GREEN, GREEN, GREEN]
for ch, x, mx in (('1', 276.45, 259.1), ('2', 368.4, 385.7)):
    s = f'mixer.ch{ch}'
    knob(f'{s}.level', M, f'Channel {ch} level', x, 95.9, 8, skirt=14.7, style='grey cap', cap_color='#a7a9ad', body_color='#8a8c91', sublabel='LEVEL')
    text(x - 7.5, 102.6, 5, 2.0, 'MIN', M, 1.4); text(x + 7.5, 102.6, 5, 2.0, 'MAX', M, 1.4)
    for nm, y, hi in (('high', 124.7, '+10'), ('mid', 153.85, '+10'), ('low', 183.0, '+6')):
        knob(f'{s}.eq_{nm}', M, f'Channel {ch} EQ {nm}', x, y, 10, skirt=14.7, sublabel=nm.upper())
        text(x - 7.5, y + 6.6, 5, 2.0, '\u2212\u221e', M, 1.4); text(x + 7.5, y + 6.6, 5, 2.0, hi, M, 1.4)
    knob(f'{s}.filter', M, f'Channel {ch} filter', x, 212.15, 11, dia=16.2, skirt=17.7, style='grey cap', cap_color='#a7a9ad', body_color='#8a8c91', sublabel='FILTER',
         centre_detent=True, scale={'arc': True, 'centre_mark': True, 'gap_mm': 1.35, 'note': 'thin arc under thick white arcs either side (render)'})
    PR('printed_arc', None, M, centre=[x, 212.15], r=10.2, from_deg=120, to_deg=255, line_mm=1.5, color='#e4e4e6', note='LPF arc')
    PR('printed_arc', None, M, centre=[x, 212.15], r=10.2, from_deg=285, to_deg=420, line_mm=1.5, color='#e4e4e6', note='HPF arc')
    text(x - 8.0, 220.4, 5, 2.0, 'LPF', M, 1.4); text(x + 8.0, 220.4, 5, 2.0, 'HPF', M, 1.4)
    C(f'{s}.meter', M, 'led_meter', f'Channel {ch} level meter', mx, 185.6, 9, orientation='vertical',
      leds={'count': 10, 'pitch': 7.167, 'y0': 153.35, 'shape': 'rect', 'w': 2.0, 'd': 4.98, 'lit': 8, 'colors': LED_COLS})
    PR('printed_fill', [mx - 2.3, 185.51 - 36.64, mx + 2.3, 185.51 + 36.64], M, color='#050506', r=0.8, note='meter window')
    text(mx, 141.0, 5, 4.4, ch, M, 3.8)
    rkey(f'{s}.cue', M, f'Channel {ch} cue', x, 234.57, 12, **SK, cap_text='CUE', light=BLUE)
    C(f'{s}.fader', M, 'channel_fader', f'Channel {ch} fader', x, 274.05, 13, orientation='vertical',
      slot={'x': x, 'y0': 247.89, 'y1': 300.16, 'w': 2.7}, travel_mm=44.8, travel_conf={'c': 'drw', 'src': DRW, 'note': 'printed scale; no published figure'},
      cap={'w': 19.69, 'd': 8.93, 'h': 13.0, 'color': '#161618', 'finish': 'black plastic, white line (real photos; the maker renders show silver caps)'},
      cap_position_note='drawn at y 274.05 as in the drawing (mid travel)',
      scale={'x0': r2(x - 10.87), 'x1': r2(x + 11.18), 'y0': 251.86, 'y1': 296.65, 'ticks': 11}, cf=conf(h='est', th=2.0))
for side, x in (('l', 311.75), ('r', 333.05)):
    C(f'mixer.master_meter_{side}', M, 'led_meter', f'Master level meter {side.upper()}', x, 185.6, 15, orientation='vertical',
      leds={'count': 10, 'pitch': 7.167, 'y0': 153.35, 'shape': 'rect', 'w': 2.0, 'd': 4.98, 'lit': 8, 'colors': LED_COLS})
    PR('printed_fill', [x - 2.88, 185.51 - 37.21, x + 2.88, 185.51 + 37.21], M, color='#050506', r=0.8)
    text(x, 147.3, 4, 2.4, side.upper(), M, 1.6)
text(322.4, 147.3, 16, 2.6, 'MASTER', M, 1.9)
for i, t in enumerate(['PEAK', '+10', '+6', '0', '\u22124', '\u22126', '\u221210', '\u221220', '\u221230', '\u221240']):
    y = 153.35 + i * 7.167
    text(302.6, y, 7, 2.2, t, M, 1.4, c='photo', src=ZZT); text(342.2, y, 7, 2.2, t, M, 1.4, c='photo', src=ZZT)
text(322.4, 189.0, 5, 2.2, 'dB', M, 1.4)
ring(322.4, 185.0, 0.0, 2.6, M, '#0a0a0b', note='small dark dot above dB (render)')
PR('printed_frame', [304.6, 228.0, 340.6, 304.0], M, r=2.0, color='#e4e4e6', line_mm=0.35, title='PHONES', bg='#141416')
knob('mixer.phones_mix', M, 'Phones cue / master mix', 322.4, 243.35, 16, dia=13.46, skirt=14.98, sublabel='MIX')
text(315.0, 250.9, 6, 2.0, 'CUE', M, 1.4); text(330.3, 250.9, 10, 2.0, 'MASTER', M, 1.4)
knob('mixer.phones_level', M, 'Phones level', 322.4, 271.53, 17, dia=13.46, skirt=14.98, style='grey cap', cap_color='#a7a9ad', body_color='#8a8c91', sublabel='LEVEL')
text(315.0, 279.0, 5, 2.0, '\u2212\u221e', M, 1.4); text(330.0, 279.0, 5, 2.0, '+10', M, 1.4)
rkey('mixer.split_cue', M, 'Split cue', 322.48, 295.74, 18, **SK, cap_text='SPLIT', light=GREEN)
C('mixer.crossfader', M, 'crossfader', 'Crossfader', 322.39, 333.34, 14, orientation='horizontal',
  slot={'y': 333.34, 'x0': 294.39, 'x1': 350.39, 'w': 3.38}, travel_mm=45.0, travel_conf={'c': 'drw', 'src': DRW, 'note': 'printed scale; no published figure'},
  cap={'w': 8.75, 'd': 19.6, 'h': 13.0, 'color': '#161618', 'finish': 'black plastic, white line (real photos; the maker renders show a silver cap)'},
  cap_position_note='drawn centred', scale={'x0': 299.64, 'x1': 344.64, 'y0': 323.61, 'y1': 342.84, 'ticks': 11}, cf=conf(h='est', th=2.0))
PR('printed_fill', [270.8, 322.8, 374.0, 344.0], M, color='#0e0e10', r=2.0, note='removable crossfader plate (4 screws; community thread: the fader is changed from the top)')
PR('printed_frame', [270.8, 322.8, 374.0, 344.0], M, r=2.0, color='#3a3b3e', line_mm=0.5)
for x in (275.9, 289.9, 354.9, 368.9):
    ring(x, 333.33, 0.0, 3.0, M, '#161618', note='plate screw'); ring(x, 333.33, 0.0, 1.2, M, '#050506')
# mixer plate screws seen in the maker render (not on the drawing)
for x, y in ((256.9, 83.5), (256.3, 129.1), (254.1, 255.7), (256.4, 331.2), (388.2, 83.5), (388.7, 129.0), (390.5, 255.9), (387.8, 331.4)):
    ring(x, y, 0.0, 2.6, M, '#070708', c='photo', src=ZZT, note='plate screw: dark disc found by circle fit on the maker top render (about 1 mm)')

# ---------------------------------------------------------------- screen (tilted slab on a wedge stand behind the mixer)
P = 'screen'
GL_FRONT = 74.9
d_slope = r2(102.9 / math.cos(math.radians(TILT)))
C('screen.touchscreen', P, 'display', '7 in multi-touch colour screen', 322.45, r2(GL_FRONT - d_slope / 2), 1,
  w=175.3, d=d_slope, h=0.6, tilt_deg=TILT, raise_mm=2.0,
  screen={'x': 322.4, 'y': r2(GL_FRONT - d_slope / 2 + 0.6), 'w': 151.2, 'd': 94.2},
  housing={'w': 179.7, 'd': 112.5, 'color': '#121214', 'note': 'extra.js draws the true slab and wedge stand and hides the engine wedge'},
  plan_centre=[322.45, 23.45], plan_size=[175.3, 102.9],
  style='lcd touch glass', accent='#3aa0ff', size_in={'v': 7, 'c': 'pub', 'src': SPEC2}, bezel_mm=2.2,
  note=f'glass 175.3 x 102.9 mm in plan ({d_slope} mm along the slope); LCD window 151.2 x 88.6 mm in plan = 151.2 x 94.2 mm true (16:10 7 in); '
       f'tilt {TILT} deg from the LCD foreshortening (88.6 / 94.2) and the slab heights (front z 89.1, rear z 129.5). y is the flat centre the engine tilts about the front edge (plan glass y -28.0 to 74.9).',
  cf=conf(h='drw', th=1.5))
PR('brand_mark', [262.0, -35.47, 383.0, -33.0], P, note='maker logo on the slab rear end face (rear view); not drawn', c='photo', src=REAR34)

# ---------------------------------------------------------------- front, rear, ends
fc = lambda: conf('drw', 'drw', 'drw', 0.4, 0.4, 1.0)
front = {
    'size_mm': [W, TOPZ - FOOT], 'z_range': [FOOT, TOPZ],
    'note': 'the front face of the upper shell runs from z 41.9 to the top face (88.7); a line at z 84.0 marks the top-plate edge. Below it the four feet stand at the corners and the base box is set back about 74 mm.',
    'controls': [
        {'id': 'front.headphones_6_35', 'name': 'Headphones 1/4 in (6.35 mm)', 'type': 'socket', 'manual_ref': '1', 'x': 58.52, 'z': 61.81,
         'dia': 15.75, 'protrude': 8.5, 'style': 'jack_6_35 hex', 'surface': 'front', 'note': 'hex nut 15.75 mm; the drawing shows the jack collar standing 8.5 mm proud of the face (plan y 364.5)',
         'conf': fc(), 'src': FR},
        {'id': 'front.headphones_3_5', 'name': 'Headphones 1/8 in (3.5 mm)', 'type': 'socket', 'manual_ref': '1', 'x': 78.78, 'z': 57.62,
         'dia': 6.4, 'protrude': 1.0, 'style': 'mini_3_5', 'surface': 'front', 'conf': fc(), 'src': FR},
        {'id': 'front.xf_assign_1', 'name': 'Crossfader assign, channel 1 (A / Thru / B)', 'type': 'switch', 'manual_ref': '2', 'x': 275.06, 'z': 64.0,
         'w': 8.3, 'hgt': 7.8, 'protrude': 3.0, 'shape': 'slide', 'style': 'slide three_position', 'position': 'centre', 'surface': 'front', 'conf': fc(), 'src': FR},
        {'id': 'front.xf_assign_2', 'name': 'Crossfader assign, channel 2 (A / Thru / B)', 'type': 'switch', 'manual_ref': '2', 'x': 368.39, 'z': 64.0,
         'w': 8.3, 'hgt': 7.8, 'protrude': 3.0, 'shape': 'slide', 'style': 'slide three_position', 'position': 'centre', 'surface': 'front', 'conf': fc(), 'src': FR},
        {'id': 'front.xf_contour', 'name': 'Crossfader contour', 'type': 'knob', 'manual_ref': '3', 'x': 454.91, 'z': 61.83,
         'dia': 16.3, 'protrude': 17.3, 'style': 'knob_pointer', 'surface': 'front', 'note': 'stands 17.3 mm out of the face (plan y 373.3)', 'conf': fc(), 'src': FR},
    ],
    'prints': [
        {'kind': 'printed_line', 'rect_xz': [1.0, 83.9, 643.8, 84.15], 'color': '#2a2b2e', 'note': 'top-plate edge line', 'c': 'drw', 'src': FR},
        {'kind': 'printed_line', 'rect_xz': [245.6, 42.5, 247.7, 88.7], 'color': '#060607', 'note': 'seam between deck and mixer fronts', 'c': 'drw', 'src': FR},
        {'kind': 'printed_line', 'rect_xz': [397.1, 42.5, 399.2, 88.7], 'color': '#060607', 'c': 'drw', 'src': FR},
        {'kind': 'printed_text', 'x': 68.6, 'z': 76.7, 'text': 'HEADPHONES', 'c': 'drw', 'src': FR},
        {'kind': 'printed_line', 'rect_xz': [50.0, 73.6, 88.0, 73.85], 'color': '#bfc0c4', 'note': 'bracket line over the two jacks (dashed on the drawing)', 'c': 'drw', 'src': FR},
        {'kind': 'printed_text', 'x': 275.06, 'z': 69.4, 'text': '1', 'c': 'drw', 'src': FR},
        {'kind': 'printed_text', 'x': 368.39, 'z': 69.4, 'text': '2', 'c': 'drw', 'src': FR},
        {'kind': 'printed_text', 'x': 275.06, 'z': 55.4, 'text': 'A  THRU  B', 'c': 'drw', 'src': FR},
        {'kind': 'printed_text', 'x': 368.39, 'z': 55.4, 'text': 'A  THRU  B', 'c': 'drw', 'src': FR},
        {'kind': 'printed_text', 'x': 454.91, 'z': 49.6, 'text': '\u2715      \u2293', 'note': 'contour icons (cut / smooth)', 'c': 'drw', 'src': FR},
        {'kind': 'brand_mark', 'rect_xz': [117.0, 61.0, 206.0, 68.0], 'note': 'maker logo; not drawn', 'c': 'drw', 'src': FR},
        {'kind': 'brand_mark', 'rect_xz': [520.0, 59.0, 600.0, 68.0], 'note': 'software logo; not drawn', 'c': 'drw', 'src': FR},
    ],
}
RE = [  # (id, name, type, x_rear_view, z, dia or (w,h), style, manual_ref, extra)
    ('rear.kensington', 'Kensington lock slot', 'socket', 35.0, 64.7, (6.0, 2.4), 'kensington', 12, {}),
    ('rear.power', 'Power button', 'button', 65.29, 64.76, 14.3, 'round_legend metal_bezel', 2, {'cap_icon': 'power', 'light': '#ececee', 'bezel_dia': 18.5}),
    ('rear.ground', 'Ground terminal', 'terminal', 108.08, 25.97, 6.5, 'ground', None, {'protrude': 4.0, 'note': 'not in the guide list; drawn on the rear elevation with a ground symbol'}),
    ('rear.power_in', 'Power input (IEC C14)', 'socket', 130.1, 36.9, (24.0, 16.0), 'iec', 1, {'flange_w': 30.25, 'note': 'plate 30.25 x 23.25 mm'}),
    ('rear.usb_a2', 'USB port 2 (USB-A)', 'socket', 168.4, 39.4, (14.4, 7.5), 'usb_a blue', 3, {'opening': {'w': 12.5, 'hgt': 5.1}}),
    ('rear.usb_a3', 'USB port 3 (USB-A, 5 V 1 A charging)', 'socket', 168.4, 31.0, (14.4, 7.5), 'usb_a blue', 3, {'opening': {'w': 12.5, 'hgt': 5.1}}),
    ('rear.usb_b', 'USB-B computer port', 'socket', 188.0, 32.5, (12.8, 13.0), 'usb_b blue', 4, {'opening': {'w': 10.4, 'hgt': 10.6}}),
    ('rear.link', 'Link port (Ethernet RJ45)', 'socket', 226.05, 32.9, (15.9, 13.75), 'rj45', 5, {}),
    ('rear.booth_r', 'Booth out R (XLR, balanced)', 'socket', 289.31, 31.44, 23.9, 'xlr_male', 6, {}),
    ('rear.booth_l', 'Booth out L (XLR, balanced)', 'socket', 316.81, 31.44, 23.9, 'xlr_male', 6, {}),
    ('rear.master_xlr_r', 'Master out R (XLR, balanced)', 'socket', 344.31, 31.44, 23.9, 'xlr_male', 7, {}),
    ('rear.master_xlr_l', 'Master out L (XLR, balanced)', 'socket', 371.81, 31.44, 23.9, 'xlr_male', 7, {}),
    ('rear.stereo_mono', 'Stereo / mono switch', 'switch', 390.95, 24.79, (4.8, 7.49), 'slide', 9, {}),
    ('rear.master_rca_l', 'Master out L (RCA, unbalanced)', 'socket', 404.35, 38.73, 11.8, 'rca_white', 8, {}),
    ('rear.master_rca_r', 'Master out R (RCA, unbalanced)', 'socket', 404.35, 24.74, 11.8, 'rca_red', 8, {}),
    ('rear.aux_l', 'Aux in L (RCA)', 'socket', 425.35, 38.79, 11.8, 'rca_white', 10, {}),
    ('rear.aux_r', 'Aux in R (RCA)', 'socket', 425.35, 24.8, 11.8, 'rca_red', 10, {}),
    ('rear.mic2', 'Mic 2 input (XLR / 1/4 in combo)', 'socket', 477.06, 33.23, 24.0, 'combo', 11, {}),
    ('rear.mic1', 'Mic 1 input (XLR / 1/4 in combo)', 'socket', 504.62, 33.23, 24.0, 'combo', 11, {}),
]
rear_controls = []
for cid, name, typ, xr, z, sz, st, ref, extra in RE:
    c = {'id': cid, 'name': name, 'type': typ}
    if ref: c['manual_ref'] = str(ref)
    c.update({'x': r2(W - xr), 'x_rear_view': xr, 'z': z})
    if isinstance(sz, tuple):
        c['w'], c['hgt'] = sz
        if typ == 'switch': c.update({'d': sz[1], 'shape': 'slide', 'protrude': 3.0})
    else: c['dia'] = sz
    c['style'] = st; c['surface'] = 'rear'
    if typ == 'socket': c['protrude'] = 1.6
    if typ == 'button': c['protrude'] = 2.5
    c.update(extra)
    c['conf'] = conf('drw', 'drw', 'est', 0.4, 0.4, 0.5); c['src'] = FR
    rear_controls.append(c)
SCREWS = [(278.62, 40.93), (298.62, 20.94), (306.12, 40.93), (326.11, 20.94), (333.61, 40.93), (353.61, 20.94), (361.11, 40.93), (381.11, 20.94),
          (411.36, 31.74), (432.36, 31.79), (467.06, 44.73), (487.06, 21.74), (494.62, 44.73), (514.62, 21.74)]
rear = {
    'size_mm': [W, TOPZ - 9.5], 'z_range': [9.5, TOPZ],
    'note': ('upper shell rear face z 59.7 to 88.7 across the width (ends down to about z 45 over the feet); below it, between the feet, a lighter '
             'grey I/O panel (trapezoid: x_rear_view 105 to 540 at z 9.5, 92 to 555 at z 59.7) on the front of the base box, set in under the shell. '
             'Recess depth not measured: 10 mm used (est, rear 3/4 photo). extra.js draws the panel, its legends, the vents and the screws.'),
    'io_panel': {'trapezoid_x_rear_view': {'bottom': [105.0, 540.0], 'top': [92.0, 555.0]}, 'z': [9.5, 59.7], 'recess_mm': {'v': 10.0, 'c': 'est', 'src': REAR34},
                 'color': '#4b4d52', 'c': 'drw', 'src': FR},
    'controls': rear_controls,
    'prints': [
        {'kind': 'printed_text', 'x_rear_view': 65.0, 'x': r2(W - 65.0), 'z': 78.0, 'text': 'POWER', 'c': 'drw', 'src': FR},
        {'kind': 'printed_icon', 'x_rear_view': 33.0, 'z': 76.0, 'icon': 'lock', 'c': 'drw', 'src': FR},
        {'kind': 'vents', 'rect_xz_rear_view': [104.8, 67.5, 204.8, 82.5], 'slots': 17, 'slot_w_mm': 2.4, 'note': 'vertical vent slots in the upper shell', 'c': 'drw', 'src': FR},
        {'kind': 'io_label', 'x_rear_view': 130.1, 'z': 19.6, 'text': 'AC IN 100-240V~ 50/60Hz', 'c': 'photo', 'src': REAR34},
        {'kind': 'io_label', 'x_rear_view': 168.4, 'z': 50.0, 'text': 'USB', 'c': 'photo', 'src': REAR34},
        {'kind': 'io_label', 'x_rear_view': 188.0, 'z': 43.0, 'text': 'USB B', 'c': 'photo', 'src': REAR34},
        {'kind': 'io_label', 'x_rear_view': 226.05, 'z': 44.0, 'text': 'LINK', 'c': 'photo', 'src': REAR34},
        {'kind': 'io_label', 'x_rear_view': 303.06, 'z': 15.0, 'text': 'BOOTH OUT', 'c': 'photo', 'src': REAR34},
        {'kind': 'io_label', 'x_rear_view': 358.06, 'z': 15.0, 'text': 'MASTER OUT', 'c': 'photo', 'src': REAR34},
        {'kind': 'io_label', 'x_rear_view': 358.06, 'z': 47.0, 'text': '(BALANCED)', 'c': 'photo', 'src': REAR34},
        {'kind': 'io_label', 'x_rear_view': 404.35, 'z': 48.5, 'text': '(UNBALANCED)', 'c': 'photo', 'src': REAR34},
        {'kind': 'io_label', 'x_rear_view': 390.95, 'z': 31.0, 'text': 'STEREO', 'c': 'photo', 'src': REAR34},
        {'kind': 'io_label', 'x_rear_view': 390.95, 'z': 17.8, 'text': 'MONO', 'c': 'photo', 'src': REAR34},
        {'kind': 'io_label', 'x_rear_view': 425.35, 'z': 15.0, 'text': 'AUX', 'c': 'photo', 'src': REAR34},
        {'kind': 'io_label', 'x_rear_view': 490.84, 'z': 15.0, 'text': 'MICROPHONE', 'c': 'photo', 'src': REAR34},
        {'kind': 'io_label', 'x_rear_view': 477.06, 'z': 49.0, 'text': '2', 'c': 'photo', 'src': REAR34},
        {'kind': 'io_label', 'x_rear_view': 504.62, 'z': 49.0, 'text': '1', 'c': 'photo', 'src': REAR34},
        {'kind': 'io_rule', 'x_rear_view_list': [152.4, 205.4, 270.0, 336.5, 384.0, 415.0, 440.0, 455.0], 'z': [12.0, 55.0], 'note': 'dotted group dividers (152.4 and 205.4 on the drawing; the rest from the photo, est)', 'c': 'photo', 'src': REAR34},
        {'kind': 'screws', 'points_x_rear_view_z': [list(s) for s in SCREWS], 'dia': 6.0, 'note': 'socket screws', 'c': 'drw', 'src': FR},
        {'kind': 'brand_mark', 'rect_xz_rear_view': [520.0, 66.0, 620.0, 82.0], 'note': 'maker logo; not drawn', 'c': 'drw', 'src': FR},
        {'kind': 'brand_mark', 'rect_xz_rear_view': [560.0, 52.0, 620.0, 60.0], 'note': 'model name; not drawn', 'c': 'drw', 'src': FR},
    ],
    'screen_rear': {
        'note': 'the screen slab ends 35.5 mm behind the body: a flat end face from z 118.6 to 129.0 (x_rear_view 231.5 to 413) over a wedge stand whose back slopes about 39 deg down to the top face, with chamfered sides and 2 screws',
        'slab_end_z': [118.6, 129.0], 'stand_back_slope_deg': {'v': 39.0, 'c': 'drw', 'src': FR, 'note': 'screw ellipses on the stand back drawn at 0.62 aspect'},
        'stand_bottom_x_rear_view': [250.0, 395.0], 'screws_x_rear_view': [300.0, 345.0],
        'prints': [{'kind': 'brand_mark', 'rect_xz_rear_view': [262.0, 120.0, 383.0, 128.0], 'note': 'maker logo on the slab end; not drawn'}],
        'c': 'drw', 'src': FR},
}
left_panel = {'size_mm': [D, TOPZ - FOOT], 'controls': [], 'prints': [
    {'kind': 'brand_mark', 'rect_yz': [118.0, 58.0, 238.0, 72.0], 'note': 'maker lettering on the end face; not drawn', 'c': 'photo', 'src': END}],
    'note': 'plain end face z 41.9 to 88.7 over two round feet; the base box is set in about 79 mm from the ends'}
right_panel = {'size_mm': [D, TOPZ - FOOT], 'controls': [], 'prints': [
    {'kind': 'brand_mark', 'rect_yz': [118.0, 58.0, 238.0, 72.0], 'note': 'maker lettering on the end face (gear4music photo, which shows the right end); not drawn', 'c': 'photo', 'src': END}],
    'note': 'plain end face, same as the left'}

# ---------------------------------------------------------------- body
V = lambda v, c, src, note=None, **kw: dict({'v': v, 'c': c, 'src': src}, **({'note': note} if note else {}), **kw)
body = {
    'published': {
        'width_mm': V(644.8, 'pub', SPEC2, '25.39 in / 644.8 mm (guide v1.6 technical specifications; product page)'),
        'depth_mm': V(410.1, 'pub', SPEC2, '16.15 in / 410.1 mm'),
        'height_mm': V(120.2, 'pub', SPEC2, '4.73 in / 120.2 mm'),
        'weight_kg': V(7.2, 'pub', SPEC2, '15.9 lb / 7.2 kg'),
        'conflicts': [
            'Height: published 120.2 mm (4.73 in) against 129.5 mm on the maker\'s own to-scale front and rear elevations (guide v5.4.0 p.17, '
            'scaled by the published width; sockets there measure round to 0.1 %). The zZounds front and back renders are cut off at the top of the screen at about 127.5 mm, so they only show the unit is taller than that. '
            'Both kept; the model uses the drawing. Not explained (the published figure may leave out the feet or the screen).',
            'Depth: published 410.1 mm against 408.8 mm on the drawing (screen slab rear to the front of the crossfader-contour knob, -0.3 %).',
        ],
    },
    'measured': {
        'top_face_width_mm': V(644.8, 'drw', DRW, 'the drawing is scaled so the body width equals the published 644.8 mm'),
        'top_face_depth_mm': V(356.0, 'drw', DRW, 'rear edge to the front edge of the top face (deck plates end at 351.6, mixer lip at 356.1)'),
        'overall_depth_mm': V(408.8, 'drw', DRW, 'screen slab rear (y -35.47) to the front of the contour knob (y 373.3); published 410.1 (-0.3 %)'),
        'top_face_above_desk_mm': V(TOPZ, 'drw', FR, 'front elevation, 1.375957 mm per pt; the rear edge line is at 89.7 with a bevel at 88.7'),
        'upper_shell_bottom_mm': V(FOOT, 'drw', FR, 'the upper shell (z 41.9 to 88.7) carries the top plates and the front face'),
        'base_mm': {'z0': 4.7, 'z1': FOOT, 'x0': 79.2, 'x1': 565.8, 'y0': 10.0, 'y1': 282.0, 'c': 'drw', 'src': FR,
                    'note': 'a lower base box between the feet: x and z from the front elevation; front set back to y 282 (underside photo, est 5 mm); rear 10 mm in under the I/O panel (est)'},
        'screen_slab': {'x0': POD['x0'], 'x1': POD['x1'], 'y0': POD['y0'], 'y1': POD['y1'], 'front_top_z': POD_FRONT_Z, 'rear_top_z': POD_REAR_Z,
                        'rear_end_z': [118.6, 129.0], 'stand': {'back_top': [-35.47, 118.6], 'back_foot_y': 0.0, 'bottom_x': [249.8, 394.8]},
                        'c': 'drw', 'src': FR, 'note': 'side profile from the front and rear elevations; plan from the top drawing'},
        'screen_top_above_desk_mm': V(POD_REAR_Z, 'drw', FR, 'rear top edge of the screen slab: 129.5 front view, 128.9 rear view; the tallest part'),
        'screen_tilt_deg': V(TILT, 'drw', DRW, 'LCD 88.6 mm deep in plan against 94.2 mm true (19.9 deg); slab heights give 19.75 deg'),
        'feet_mm': {'body_dia': 68.8, 'boss_dia': 75.4, 'pad_dia': 40.0, 'pad_h': 2.6, 'boss_z0': 36.4, 'c': 'drw', 'src': FR},
        'scale_checks': [
            'Width: the drawing is scaled by the published 644.8 mm (1.314641 mm per pt).',
            'Jog platter: 152.65 mm at the panel against the published 6 in (152.4 mm), +0.16 % (product page).',
            'Screen: LCD window 151.2 mm wide against the 150.7 mm active width of a 7 in 16:10 panel (+0.3 %); published 7 in / 178 mm diagonal.',
            'Jog display bezel 68.1 mm, display 56 mm = published 2.2 in / 56 mm.',
            'Depth: 408.8 mm overall against the published 410.1 mm (-0.3 %).',
            'Front / rear elevations: round sockets measure 0.999 high/wide, so the vertical scale equals the horizontal one; jog centres land at x 120.62 / 516.99 (top drawing 120.61 / 516.98).',
            'Fader scales: channel 44.8 mm, crossfader 45.0 mm, pitch 99.5 mm (no published travel; consistent with 45 / 45 / 100 mm parts).',
            'Height: 129.5 mm on the drawing against the published 120.2 mm (+7.7 %), see published.conflicts.',
        ],
    },
    'silhouette_top': {'shape': 'rectangle with a tilted screen slab overhanging the rear centre', 'corner_radius_mm': V(4.0, 'drw', DRW, 'rear corners about 6.6 mm, front corners about 1 mm; 4 mm used'),
                       'pod': dict(POD, c='drw', src=DRW)},
    'modules': [
        {'id': 'band_left', 'rect': [3.92, 0.6, 232.0, 75.0], 'color': '#1d1e21', 'note': 'mic and FX 1 plate (brushed dark grey)', 'pcb': None},
        {'id': 'band_right', 'rect': [412.7, 0.6, 640.88, 75.0], 'color': '#1d1e21', 'note': 'master / booth / aux, FX 2 and media plate', 'pcb': None},
        {'id': 'deck_left', 'rect': [3.92, 75.0, 245.4, 351.6], 'color': '#202124', 'note': 'brushed dark-grey deck plate', 'pcb': None},
        {'id': 'mixer', 'rect': [247.89, 75.0, 396.88, 356.0], 'color': '#141416', 'note': 'black mixer plate, runs to the front edge', 'pcb': None},
        {'id': 'deck_right', 'rect': [399.39, 75.0, 640.88, 351.6], 'color': '#202124', 'note': 'the right deck is the left deck moved 396.38 mm to the right, not mirrored', 'pcb': None},
        {'id': 'screen', 'rect': [POD['x0'], POD['y0'], POD['x1'], POD['y1']], 'note': f'tilted {TILT} deg; 7 in touch screen in a slab on a wedge stand'},
    ],
    'seams': [{'x': 246.65, 'y0': 75.0, 'y1': 356.0, 'width_mm': 2.4}, {'x': 398.13, 'y0': 75.0, 'y1': 356.0, 'width_mm': 2.4},
              {'y': 75.0, 'x0': 3.9, 'x1': 640.9, 'width_mm': 0.8}],
    'end_caps': None,
    'front_fascia': {'z0': FOOT, 'z1': TOPZ, 'note': 'black front face, seams under the deck/mixer gaps, top-plate edge line at z 84.0', 'c': 'drw', 'src': FR},
    'feet': {
        'count': 4, 'shape': 'four tall round feet at the corners: a 68.8 mm body, a 75.4 mm boss at the top, a 40 mm rubber pad under it',
        'diameter_mm': V(68.8, 'drw', FR, 'foot body; boss 75.4 mm'), 'height_mm': V(FOOT, 'drw', FR, 'feet reach from the desk to the upper shell'),
        'centres_mm': [{'x': 42.9, 'y': 39.5}, {'x': 601.9, 'y': 39.5}, {'x': 42.9, 'y': 318.4}, {'x': 601.9, 'y': 318.4}],
        'conf': {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 3.0, 'size': 1.0}}, 'src': FR,
        'note': 'x from the front elevation (centre 42.9 mm from each end); y from the 800 px underside photo (centres about 39.5 mm from the rear and 37.6 mm from the front, tol 3 mm)',
    },
    'underside': {'note': 'flat base box between the feet with a label (FCC ID readable on a review photo); 800 px underside only', 'c': 'photo', 'src': UNDER},
    'side_insets': [],
    'top_plate_finish': {'decks': 'brushed dark-grey metal-look plates (fine horizontal brushing)', 'mixer': 'matte black', 'band': 'brushed dark grey', 'screen': 'black slab, glass front',
                         'c': 'photo', 'src': ZZT},
    'engine': {'body_color': '#161618', 'top_color': '#1a1b1d', 'face_color': '#161618', 'legend_color': '#e8e8ea', 'legend_dim_color': '#a2a3a7',
               'top_roughness': 0.62, 'body_roughness': 0.6,
               'note': 'renderer hints only; extra.js replaces the shell (I/O recess at the rear), adds the base box, feet, the screen slab and stand, browse quarter keys, pad edge light, jog fins, rear panel legends, vents and screws'},
}

materials = [
    {'part': 'housing (upper shell, base box, feet)', 'material': {'v': 'plastic', 'c': 'est', 'src': ZZT}, 'finish': 'matte black', 'color': '#161618'},
    {'part': 'deck and top-band plates', 'material': {'v': 'brushed-look plate (metal or printed, not confirmed)', 'c': 'photo', 'src': ZZT}, 'finish': 'fine horizontal brushing', 'color': '#252629'},
    {'part': 'mixer plate', 'material': {'v': 'not confirmed', 'c': 'est', 'src': ZZT}, 'finish': 'matte black', 'color': '#141416'},
    {'part': 'rear I/O panel', 'material': {'v': 'not confirmed', 'c': 'est', 'src': REAR34}, 'finish': 'dark grey, lighter than the shell', 'color': '#3a3b3f'},
    {'part': 'platters', 'material': {'v': 'plastic, metal-look ring', 'c': 'photo', 'src': ZZT}, 'finish': 'grooved dark-grey top, bright ring at the edge, finned black skirt', 'color': '#2a2b2e'},
    {'part': 'knobs', 'material': {'v': 'rubberised plastic', 'c': 'est', 'src': ZZT}, 'finish': 'black, ribbed; light grey caps on level / filter / master / booth / aux / mic level', 'color': '#1c1d1f'},
    {'part': 'pads', 'material': {'v': 'rubber', 'c': 'est', 'src': ZZT}, 'finish': 'dark grey top, RGB lit edge', 'color': '#1c1d1f'},
    {'part': 'fader caps', 'material': {'v': 'plastic', 'c': 'photo', 'src': 'raw/photos-other/bonedo_09_Denon_DJ_Prime_2.jpg'}, 'finish': 'channel and crossfader caps black with a white line (real photos; silver in the maker renders); pitch caps silver', 'color': '#161618'},
    {'part': 'browse knob', 'material': {'v': 'chrome-look cap', 'c': 'photo', 'src': ZZT}, 'finish': 'polished', 'color': '#d4d6da'},
    {'part': 'screen slab', 'material': {'v': 'plastic with a glass touch screen', 'c': 'photo', 'src': END}, 'finish': 'black', 'color': '#121214'},
]

S_ = lambda v, src=SPEC, c='pub', note=None: V(v, c, src, note)
specs = {
    'release': {'announced': S_('2020-01 (NAMM 2020)', 'raw/pages/news_digitaldjtips_launch.txt', '3p', 'launch article line 40; DJ Mag news line 60'),
                'status': S_('discontinued (download-run status); still supported by Engine DJ OS 5.x', 'raw/pages/enginedj_hardware.txt', '3p')},
    'price': [S_('$1,499 / GBP 1,299 / EUR 1,499 at launch', 'raw/pages/review_digitaldjtips_hands-on.txt', '3p', 'line 91'),
              S_('1,499 EUR street price; 1,398.00 EUR listed', 'raw/pages/review_bonedo.txt', '3p', 'lines 331 and 327'),
              S_('GBP 1,299', 'raw/pages/thomann_gb_wayback-2022.txt', '3p', 'Wayback 2022, lines 286 / 492')],
    'software': [S_('Engine DJ OS (standalone)', PP), S_('VirtualDJ (controller mode)', 'raw/pages/virtualdj_prime2_index.txt', '3p'),
                 S_('Serato DJ: not supported', 'raw/pages/denondj-support_69000814470-virtual-dj-serato-compatibility-for-engine-hardware.txt', 'pub',
                    'maker support article; corrected in the download run')],
    'decks': 2, 'channels': 2,
    'pads': S_('8 RGB performance pads per deck: Hot Cue, Loop (Auto Loop), Roll, Slicer (Slicer Loop)', FEAT),
    'jog': {'diameter_in': S_(6, PP), 'touch': 'capacitive', 'display_in': S_(2.2, SPEC2), 'measured_mm': V(152.65, 'drw', DRW)},
    'displays': {'main': S_('7 in / 178 mm full-colour LED-backlit display with touch interface', SPEC2), 'jog': S_('2.2 in / 56 mm full-colour LED-backlit display', SPEC2)},
    'faders': {'channel_mm': V(44.8, 'drw', DRW, 'printed scale; no published travel'), 'crossfader_mm': V(45.0, 'drw', DRW), 'pitch_mm': V(99.5, 'drw', DRW),
               'crossfader_note': V('crossfader plate held by 4 screws; the fader can be changed from the top', '3p',
                                    'raw/pages/enginedj-community_63419_replacing-the-crossfader-with-mini-innofader-plus-on-prime-2.txt', 'lines 25-28')},
    'fx': [S_('FX 1 and FX 2 sections: select, time / parameter, wet/dry, on', FEAT)],
    'audio': {
        'bit_depth': S_('24-bit'), 'sample_rate': S_('44.1 kHz'), 'frequency_response': S_('20 Hz - 20 kHz, +/- 1 dB'), 'dynamic_range': S_('> 112 dB'),
        'snr': S_('> 92 dB'), 'headroom': S_('aux > 15 dB, mic > 20 dB, outputs > 20 dB'), 'channel_separation': S_('< -85 dB'),
        'thd_aux': S_('< 0.01 %'), 'thd_mic': S_('< 0.02 %'), 'aux_input': S_('+15 dBV maximum, 0 dBV unity'), 'mic_input': S_('-40 dBu unity, -60 dBu minimum'),
        'master_balanced': S_('+24 dBu maximum, +4 dBu nominal'), 'master_unbalanced': S_('+20 dBu maximum, 0 dBu nominal'), 'booth': S_('+24 dBu maximum, +4 dBu nominal'),
        'headphones': S_('< 150 mW @ 40 ohm')},
    'media': {'types': S_('SD / SDHC / SDXC card, USB mass storage, 2.5 in internal SATA drive bay'), 'file_systems': S_('exFAT, FAT32'),
              'formats': S_('AAC / M4A, AIFF, ALAC, FLAC, MP3, MP4, Ogg Vorbis, WAV')},
    'network': {'wifi': S_('Wi-Fi streaming services', PP), 'link': S_('Ethernet link port', FEAT)},
    'power': {'input': S_('IEC, 100-240 VAC, 50/60 Hz', SPEC2), 'consumption': S_('34 W with USB charging, 32 W without', SPEC2, note='the guide writes "USB4"; the product page says the USB 3 port charges')},
    'box_contents': S_('unit, display protective cover, cleaning cloth, IEC power cable, USB 3.0 cable, hard-drive mounting screws, software download card, quickstart guide, safety and warranty manual', BOX),
    'variants': 'none known',
}
io = [
    {'panel': 'front', 'id': 'front.headphones_6_35', 'type': 'trs_6_35', 'role': 'headphones', 'count': 1},
    {'panel': 'front', 'id': 'front.headphones_3_5', 'type': 'trs_3_5', 'role': 'headphones', 'count': 1},
    {'panel': 'front', 'id': 'front.xf_assign', 'type': 'slide_3pos', 'role': 'crossfader assign per channel', 'count': 2},
    {'panel': 'front', 'id': 'front.xf_contour', 'type': 'knob', 'role': 'crossfader curve', 'count': 1},
    {'panel': 'top', 'id': 'top_right.sd_slot', 'type': 'sd', 'role': 'SD / SDHC / SDXC music source', 'count': 1},
    {'panel': 'top', 'id': 'top_right.usb1', 'type': 'usb_a', 'role': 'USB drive (port 1)', 'count': 1},
    {'panel': 'rear', 'id': 'rear.power_in', 'type': 'iec_c14', 'role': 'mains power', 'count': 1},
    {'panel': 'rear', 'id': 'rear.power', 'type': 'push_button', 'role': 'power', 'count': 1},
    {'panel': 'rear', 'id': 'rear.ground', 'type': 'ground_terminal', 'role': 'ground', 'count': 1},
    {'panel': 'rear', 'id': 'rear.usb_a', 'type': 'usb_a', 'role': 'USB drives (ports 2 and 3; port 3 charges 5 V 1 A)', 'count': 2},
    {'panel': 'rear', 'id': 'rear.usb_b', 'type': 'usb_b', 'role': 'computer (controller mode)', 'count': 1},
    {'panel': 'rear', 'id': 'rear.link', 'type': 'rj45', 'role': 'Engine link / network', 'count': 1},
    {'panel': 'rear', 'id': 'rear.booth', 'type': 'xlr_male', 'role': 'booth out, balanced', 'count': 2},
    {'panel': 'rear', 'id': 'rear.master_xlr', 'type': 'xlr_male', 'role': 'master out, balanced', 'count': 2},
    {'panel': 'rear', 'id': 'rear.master_rca', 'type': 'rca_pair', 'role': 'master out, unbalanced', 'count': 1},
    {'panel': 'rear', 'id': 'rear.stereo_mono', 'type': 'slide_2pos', 'role': 'master stereo / mono', 'count': 1},
    {'panel': 'rear', 'id': 'rear.aux', 'type': 'rca_pair', 'role': 'aux line input', 'count': 1},
    {'panel': 'rear', 'id': 'rear.mic', 'type': 'xlr_trs_combo', 'role': 'mic inputs 1 and 2', 'count': 2},
    {'panel': 'rear', 'id': 'rear.kensington', 'type': 'kensington', 'role': 'security slot', 'count': 1},
    {'panel': 'internal', 'id': 'internal.sata_bay', 'type': 'sata_2_5', 'role': '2.5 in drive bay (underside)', 'count': 1},
]
internals = {
    'known': [
        {'v': 'FCC ID Y4O-JC16, IC 11215A-JC16, Japan radio R 201-190403, CAN ICES-3(B)/NMB-3(B)', 'c': 'photo', 'src': LABEL,
         'note': 'read on the underside label in a review photo (crop x 1330-1500, y 390-500); not checked against the FCC database'},
        {'v': '2.5 in SATA drive bay with mounting screws in the box', 'c': 'pub', 'src': SPEC},
        {'v': 'crossfader plate held by 4 screws; the crossfader can be swapped from the top; a Mini Innofader Plus reported as the fitting upgrade', 'c': '3p',
         'src': 'raw/pages/enginedj-community_63419_replacing-the-crossfader-with-mini-innofader-plus-on-prime-2.txt'},
        {'v': 'channel fader maintenance article (cleaning, no part numbers)', 'c': 'pub', 'src': 'raw/pages/denondj-support_69000867691-denon-dj-channel-fader-maintenance.txt'},
    ],
    'under_fader_plate': 'crossfader under its own 4-screw plate (community thread); channel and pitch faders under the main plates (not confirmed)',
    'not_known': ['board set and part numbers (no teardown or parts list found)', 'processor and RAM', 'screw count and positions under the plates',
                  'drive-bay door position on the underside (800 px photo only)'],
}
models_3d = {'exact': None, 'nearest': [],
             'searched': [{'site': 'Sketchfab (API)', 'result': '0 results for this unit; only an unrelated media player and a generic controller'},
                          {'site': 'GrabCAD', 'result': 'no models'}, {'site': 'Thingiverse', 'result': 'nothing relevant'},
                          {'site': 'CGTrader', 'result': '403 on one load'}, {'site': 'TurboSquid', 'result': '403 on one load'},
                          {'site': 'Printables', 'result': 'bot check, not loaded'}],
             'src': 'raw/NOT-FOUND.md', 'note': 'searched in the download run only; nothing was downloaded, imported or traced (brief rule). This model is built from the dossier alone.',
             'technique_refs': 'engine display part with tilt_deg / raise_mm; model/extra.js for the slab, stand, shell recess and base'}

src = json.load(open(os.path.join(HERE, 'raw', 'sources.json')))
reference_files = []
for e in src:
    if not e.get('file'): continue
    r = {k: e.get(k) for k in ('file', 'url', 'page_url', 'kind', 'view', 'source_type', 'owner', 'pixels', 'notes') if e.get(k) is not None}
    r['file'] = 'raw/' + r['file'] if not r['file'].startswith('raw/') else r['file']
    if r['file'] == END: r['view_corrected'] = 'right end (not left): the near deck carries the model name, FX 2 and the media slots'
    reference_files.append(r)
used = {GUIDE: 'measuring source: page 13 vector top drawing, page 17 vector front and rear elevations, pages 14-16 feature text',
        UG: 'technical specifications p.32-33, box contents p.5',
        ZZT: 'best straight-on top; verification overlay; colours; camera solve', ZZF: 'front check', ZZB: 'rear check', ZZH: 'maker 3/4 camera solve',
        UNDER: 'feet y positions and base box', END: 'screen slab and end face (right end)', REAR34: 'rear I/O panel, legends, recess', LABEL: 'FCC ID on the underside label'}
for r in reference_files:
    if r['file'] in used: r['used_for'] = used[r['file']]
reference_links = [
    {'url': e.get('url') or e.get('page_url'), 'kind': e.get('kind'), 'owner': e.get('owner'), 'notes': e.get('notes')}
    for e in src if not e.get('file') and (e.get('url') or e.get('page_url'))
]
gaps = [
    'Height conflict: published 120.2 mm against 129.5 mm on the maker\'s elevations; the model uses the drawing.',
    'No published fader travel: 45 / 45 / 100 mm are from the drawing scales.',
    'Key, pad and fader-cap heights are estimates or read off the elevation silhouettes (tol 1-2 mm); the browse knob height is an estimate.',
    'Rear I/O recess depth (10 mm) and the base box front set-back (y 282) are estimates.',
    'Rear legend positions are read off a real 3/4 photo, not the drawing.',
    'Mixer plate screw positions come from the render (not on the drawing), positions estimated.',
    'No board set, part numbers or teardown found; FCC ID read off a photo label only.',
    'Underside only at 800 px: drive-bay door and label positions not measured.',
    'Pad colours are the maker render defaults, not a fixed scheme.',
]

dossier = {
    'schema_version': '1.1', 'id': 'prime-2', 'generated': datetime.date.today().isoformat(),
    'identity': {'brand': 'Denon DJ', 'model': 'PRIME 2', 'maker': 'inMusic Brands (Denon DJ)', 'category': 'standalone DJ system (all-in-one)', 'decks': 2, 'mixer_channels': 2,
                 'year_released': V(2020, '3p', 'raw/pages/news_digitaldjtips_launch.txt', 'announced at NAMM, January 2020'),
                 'item_no': None, 'library_id': 'denon-dj-prime-2',
                 'naming': 'Show as "in the style of a 2-deck standalone DJ system"; never as the maker\'s or as affiliated.',
                 'sibling': 'PRIME 4 (4-deck), PRIME GO (compact, battery); same Engine OS platform and screen style as the SC LIVE units',
                 'variants': [], 'variants_note': 'none known; the same top layout appears in the 2020 maker render and the 2024 guide drawing (one legend differs, see top_left)'},
    'coordinate_system': {'units': 'mm', 'top': 'origin at the rear-left corner of the main top face seen from above, DJ at the bottom; x right, y toward the DJ. The screen slab overhangs the rear, so its y values are negative.',
                          'screen': f'the display record gives the flat centre that the engine tilts {TILT} deg about the glass front edge (plan y 74.9); plan_centre gives the tilted glass centre in plan',
                          'front': 'x as on top, z up from the desk', 'rear': 'x in the unit frame; x_rear_view from the viewer\'s left looking at the back; z up from the desk',
                          'left_panel': 'y as on top, z up from the desk', 'right_panel': 'y as on top, z up from the desk',
                          'heights': f'h is height above the top face; the top face is {TOPZ} mm above the desk'},
    'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party (in the saved page text)',
                        'drw': 'measured on the maker\'s to-scale vector drawings (Engine OS guide v5.4.0 p.13 top, p.17 front and rear), scaled so the width is the published 644.8 mm',
                        'photo': 'measured on a maker render or photo scaled by a published size', 'est': 'estimate', 'mem': 'model memory, not checked'},
    'body': body, 'materials': materials, 'specs': specs, 'io': io,
    'top_panel': {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': prints,
                  'print_source': 'legends and frames re-set as text and shapes from the drawing positions; brand_mark zones left blank'},
    'left_panel': left_panel, 'right_panel': right_panel, 'front_panel': front, 'rear_panel': rear,
    'internals': internals, 'models_3d': models_3d, 'reference_files': reference_files, 'reference_links': reference_links, 'gaps': gaps,
}
json.dump(dossier, open(os.path.join(HERE, 'dossier.json'), 'w'), indent=1, ensure_ascii=False)
from collections import Counter
print('controls', len(controls), 'prints', len(prints), 'front', len(front['controls']), 'rear', len(rear_controls), 'files', len(reference_files), 'links', len(reference_links))
print('by section', dict(Counter(c['section'] for c in controls)))
