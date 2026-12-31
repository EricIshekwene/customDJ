"""Write dossier.json for the portable 2-deck standalone unit (prime-go-plus) from the measurements in this file.

usage: python3 -I tools/build_dossier.py            (run from the device folder)

Every top-panel number below was read by our own scripts (tools/vec_shapes.py, tools/blobs.py, tools/clean_render.py)
off the maker's vector top drawing in the GO+ quickstart guide v1.1, page 4, scaled so the outer width equals the
published 411 mm: 1.328292 mm per pt, origin pt (44.34, 97.92). The depth then comes out 274.32 mm against the
published 274 mm. Legend positions not in the drawing text were read off the maker top render (16.75 px per mm).
Front, rear, ends and heights come from the zZounds-hosted maker elevations (about 21 px per mm) and the rear vector
drawing on quickstart page 9. Raw files are only read, never run.
"""
import json, math, os, datetime

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QS = 'raw/manuals/prime-go-plus_quickstart-guide_v1.1_thomann-600218.pdf'
DRW = QS + '#page=4'
FDRW = QS + '#page=8'
RDRW = QS + '#page=9'
GUIDE = 'raw/manuals/engine-os-user-guide-prime-sclive-v5.4.0.pdf'
SPEC = GUIDE + '#page=105'
SPEC2 = GUIDE + '#page=106'
PP = 'raw/pages/denondj_prime-go-plus_product-page.txt'
FAQ = 'raw/pages/denondj-support_69000860918-denon-dj-prime-go-frequently-asked-questions.txt'
BON = 'raw/pages/bonedo_prime-go-plus-test_de.txt'
ZZP = 'raw/pages/zzounds_prime-go-plus.txt'
THP = 'raw/pages/thomann-uk_prime-go-plus_600218.txt'
MAG = 'raw/pages/magneticmag_prime-go-plus-review.txt'
IP = 'raw/pages/instrumentalparts_prime-go-plus_spare-parts-list.txt'
ZZT = 'raw/photos-official/zzounds-hosted_PrimeGo-Top-Down-HiRes.jpg'
ZZF = 'raw/photos-official/zzounds-hosted_PrimeGo-Front-HiRes.jpg'
ZZB = 'raw/photos-official/zzounds-hosted_PrimeGo-Rear-HiRes.jpg'
ZZL = 'raw/photos-official/zzounds-hosted_PrimeGo-Left-HiRes.jpg'
ZZR = 'raw/photos-official/zzounds-hosted_PrimeGo-Right-HiRes.jpg'
ZZH = 'raw/photos-official/zzounds-hosted_PrimeGo-Angle-Front-Hero-HiRes.jpg'
UNDER = 'raw/photos-retailer/thomann_600218_19557250_800.jpg'
TH_TOP = 'raw/photos-retailer/thomann_600218_19557255_800.jpg'
TH_34 = 'raw/photos-retailer/thomann_600218_19557215_800.jpg'
W, D = 411.0, 274.0
TOPZ = 52.6
FOOT_H = 1.0
RDX = 281.2    # deck 2 is deck 1 moved right by this much (not mirrored)
UDX = 292.75   # the right upper panel's EQ row is the left one moved right by this much
XC = 205.55    # mixer centre line

def r2(v): return round(v, 2)

controls, prints = [], []

def conf(pos='drw', size='drw', h='est', tp=0.3, ts=0.3, th=2.0):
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

LEG = '#1c1c1e'      # legends on the silver and grey plates are black
def text(x, y, w, h, t, section, size=None, color=None, align=None, **kw):
    kw2 = {'text': t}
    if size: kw2['text_size'] = size
    if color: kw2['color'] = color
    if align: kw2['align'] = align
    kw2.update(kw)
    return PR('printed_text', [x - w / 2, y - h / 2, x + w / 2, y + h / 2], section, **kw2)

def box_text(x, y, w, h, t, section, size=1.7):
    return PR('printed_box', [x - w / 2, y - h / 2, x + w / 2, y + h / 2], section, text=t, color='#151517', text_color='#f2f2f4', r=0.5, text_size=size)

KS = {'dots': 11, 'gap_mm': 1.3, 'note': 'printed dot scale from 7 to 5 o\'clock (drawing)'}
H_KNOB = 17.5   # 13.2 mm knobs, top above the top face
H_BIG = 18.0    # 16.2 mm knobs
KCF = conf(h='photo', th=2.0)

def knob(cid, sec, name, x, y, ref, big=False, scale=True, **kw):
    d = dict(dia=16.2 if big else 13.2, skirt_dia=17.7 if big else 14.6, h=H_BIG if big else H_KNOB, shape='round', style='knob_pointer')
    d.update(kw)
    if scale: d['scale'] = dict(KS, gap_mm=2.0) if d.get('ring_dia') else KS   # same dot radius as the other knobs
    return C(cid, sec, 'knob', name, x, y, ref, cf=conf(h='photo', th=2.0), **d)

def knob_legends(x, y, lo, hi, name, sec, big=False, name_dy=13.3, val_dy=10.0, dx=None):
    dx = dx or ((8.6, 8.6) if big else (6.9, 7.1))
    text(x - dx[0], y + val_dy, 6, 2.0, lo, sec, 1.7, LEG)
    text(x + dx[1], y + val_dy, 6, 2.0, hi, sec, 1.7, LEG)
    if name: text(x, y + name_dy, 16, 2.4, name, sec, 2.1, LEG)

# ---------------------------------------------------------------- upper left panel: FX and deck 1 EQ
S = 'fx_eq_left'
C('fx.select', S, 'encoder', 'FX select (push encoder)', 16.82, 36.44, 31, dia=13.2, skirt_dia=14.3, top_dia=7.7, h=H_KNOB, shape='round',
  style='encoder', note='ribbed black encoder, no pointer; drawing shows a 10 mm inner ring', cf=KCF)
C('fx.time_param', S, 'encoder', 'FX time / parameter (push encoder)', 44.4, 36.44, 32, dia=13.2, skirt_dia=14.3, top_dia=7.7, h=H_KNOB, shape='round',
  style='encoder', cf=KCF)
knob('fx.wet_dry', S, 'FX wet / dry', 71.9, 36.5, 33, big=True)
text(16.3, 25.0, 6, 3.0, 'FX', S, 3.0, LEG)
text(16.3, 46.8, 18, 2.2, 'FX SELECT', S, 2.0, LEG)
text(43.3, 46.8, 18, 2.2, 'FX TIME/', S, 2.0, LEG)
text(43.3, 50.0, 18, 2.2, 'PARAMETER', S, 2.0, LEG)
text(63.2, 46.8, 6, 2.0, 'MIN', S, 1.8, LEG)
text(81.2, 46.8, 6, 2.0, 'MAX', S, 1.8, LEG)
text(71.8, 50.5, 16, 2.4, 'WET/DRY', S, 2.2, LEG)
for nm, y, t in (('assign_1', 28.0, '1'), ('assign_2', 45.05, '2')):
    C(f'fx.{nm}', S, 'button', f'FX assign deck {t}', 99.45, y, 34, w=12.2, d=7.7, face={'w': 10.3, 'd': 6.4}, hole={'w': 12.8, 'd': 8.3}, h=2.5,
      shape='rounded_rect', style='legend', cap_text=t, cap_color='#18181a', light='#7f9cff', corner_r=1.2,
      note='dark key, legend lit blue-white when assigned (maker top render)')
text(99.3, 36.5, 14, 2.0, 'ASSIGN', S, 1.8, LEG)
C('fx.on', S, 'button', 'FX on / off', 16.9, 56.5, 35, w=18.2, d=8.2, face={'w': 15.8, 'd': 5.8}, hole={'w': 18.8, 'd': 8.8}, h=2.5,
  shape='rounded_rect', style='legend', cap_text='ON', cap_color='#18181a', light='#a7a9ff', corner_r=1.3)
C('fx.battery_led', S, 'led_meter', 'Battery charging indicator', 99.5, 12.0, None, w=6.0, d=3.1,
  leds={'count': 1, 'pitch': 0, 'y0': 12.0, 'shape': 'rect', 'w': 6.0, 'd': 3.1, 'colors': ['#5ad84a'], 'lit': 1}, style='single_led',
  note='battery-with-bolt icon, lit green while charging (maker top render)')
PR('brand_mark', [26.0, 9.5, 87.0, 14.2], S, note='maker logo on the upper left panel; not drawn')
PR('printed_pattern', [8.5, 66.8, 109.5, 68.0], S, step_mm=0.85, dot_mm=0.42, color='#3a3b3e', note='dotted divider strip')
for nm, x, ref, lo, hi, name, cap in (('level', 16.9, 36, 'MIN', 'MAX', 'LEVEL', 'grey'), ('eq_low', 44.4, 37, '\u2212\u221e', '+6', 'LOW', None),
                                       ('eq_mid', 71.9, 37, '\u2212\u221e', '+10', 'MID', None), ('eq_high', 99.4, 37, '\u2212\u221e', '+10', 'HIGH', None)):
    for deck, dx, sec in ((1, 0.0, S), (2, UDX, 'mic_eq_right')):
        kw = {}
        if nm.startswith('eq'):
            kw = dict(ring_dia=15.8, skirt_dia=13.2, style='knob_pointer', note='GO+ EQ knob: glossy white ring at the base for low light (FAQ: "upgraded EQ knobs for better visibility"); ring outer 15.8 mm from a radial profile of the maker top image, no separate skirt')
        if nm == 'level': kw = dict(body_color='#85878c', note='grey knob (maker 3/4 render and the real Thomann photos; the maker top render shows it dark)')
        knob(f'ch{deck}.{nm}', sec, f'Channel {deck} ' + ('level (gain)' if nm == 'level' else f'EQ {nm[3:]}'), x + dx, 82.5, ref, **kw)
        knob_legends(x + dx, 82.5, lo, hi, name, sec)
text(59.5, 109.0, 22, 3.6, 'DECK 1', S, 3.2, LEG)

# ---------------------------------------------------------------- upper right panel: mics, booth, main, eject, deck 2 EQ
R = 'mic_eq_right'
C('media.eject', R, 'button', 'Media eject', 392.1, 13.95, 42, dia=8.8, hole_dia=12.3, h=2.5, shape='round', style='round_icon',
  cap_icon='arrow_up', light='#f2f2f4', note='eject icon (drawn as an up arrow); dark round bezel 12.3 / 14.1 mm')
PR('recess_ring', None, R, centre=[392.1, 13.95], r0=6.15, r1=7.05, color='#2a2b2e', note='bezel ring round the eject key')
PR('brand_mark', [283.0, 9.5, 382.0, 16.5], R, note='model logo on the upper right panel; not drawn')
knob('mic.mic1_level', R, 'Mic 1 level', 309.6, 36.5, 38, body_color='#85878c', note='grey knob (maker 3/4 render, real photos)')
knob('mic.mic2_level', R, 'Mic 2 level', 337.1, 36.5, 38, body_color='#85878c', note='grey knob (maker 3/4 render, real photos)')
knob('mic.booth_level', R, 'Booth level', 364.6, 36.5, 39)
knob('mixer.main_level', R, 'Main level', 392.15, 36.5, 40, big=True)
for x, t in ((309.6, 'MIC 1'), (337.1, 'MIC 2'), (364.6, 'BOOTH')):
    text(x, 24.0, 14, 2.6, t, R, 2.3, LEG)
for x, hi in ((309.6, '+20'), (337.1, '+20'), (364.6, '+10')):
    knob_legends(x, 36.5, '\u2212\u221e', hi, 'LEVEL', R, name_dy=13.2, val_dy=9.8, dx=(6.1, 6.4))
text(392.15, 23.5, 10, 2.6, 'MAIN', R, 2.3, LEG)
text(385.0, 49.0, 5, 2.0, '\u2212\u221e', R, 1.7, LEG)
text(400.0, 49.0, 5, 2.0, '+10', R, 1.7, LEG)
text(392.15, 51.5, 12, 2.4, 'LEVEL', R, 2.1, LEG)
for seg in ([379.3, 23.3, 386.3, 23.65], [398.0, 23.3, 405.3, 23.65], [379.3, 23.3, 379.65, 49.5], [404.95, 23.3, 405.3, 49.5],
            [379.3, 49.15, 383.0, 49.5], [402.0, 49.15, 405.3, 49.5]):
    PR('printed_line', seg, R, color=LEG, note='bracket frame round the Main knob (gaps for MAIN and LEVEL)')
for i, x in enumerate((318.3, 345.8)):
    C(f'mic.mic{i + 1}_peak', R, 'led_meter', f'Mic {i + 1} peak light', x, 28.0, 38, dia=2.0,
      leds={'count': 1, 'dia': 2.0, 'pitch': 0, 'y0': 28.0, 'colors': ['#ff2a2a'], 'lit': 0}, style='single_led', note='drawn unlit, as in the maker render')
for i, x in enumerate((309.6, 337.1)):
    C(f'mic.mic{i + 1}_on', R, 'button', f'Mic {i + 1} on', x, 56.5, 41, w=18.2, d=8.2, face={'w': 15.8, 'd': 5.8}, hole={'w': 18.8, 'd': 8.8}, h=2.5,
      shape='rounded_rect', style='legend', cap_text='ON', cap_color='#18181a', light='#f2f2f4', corner_r=1.3,
      note='mic 1 ON doubles as talkover (TALKOVER legend below)' if i == 0 else None)
box_text(308.0, 63.2, 13.0, 2.5, 'TALKOVER', R, 1.6)
PR('printed_pattern', [301.0, 66.8, 402.0, 68.0], R, step_mm=0.85, dot_mm=0.42, color='#3a3b3e', note='dotted divider strip')
text(352.0, 109.0, 22, 3.6, 'DECK 2', R, 3.2, LEG)

# ---------------------------------------------------------------- screen
C('screen.touchscreen', 'screen', 'display', '7 in multi-touch screen', 205.6, 59.85, 1,
  w=175.2, d=110.1, h=0.6, screen={'x': 205.55, 'y': 59.85, 'w': 151.3, 'd': 94.7}, bezel_mm=12.0, style='lcd touch glass', accent='#2f8cff',
  size_in={'v': 7, 'c': 'pub', 'src': SPEC2}, note='flush black glass 175.2 x 110.1 mm; LCD window 151.3 x 94.7 mm (7 in 16:10 active area 150.7 x 94.2 mm)',
  cf=conf(h='est', th=0.5))

# ---------------------------------------------------------------- decks
PAD_COLS = ['#f2d43a', '#f39a3c', '#b083f0', '#f2683a']

def deck(n):
    dx = 0.0 if n == 1 else RDX; sec = f'deck_{n}'
    X = lambda x: x + dx
    K = lambda s: f'deck{n}.{s}'
    for nm, x, cap, light, st in (('pad_mode_hot_cue', 15.65, 'HOT CUE', '#8fb0ff', 'legend'), ('pad_mode_loop', 38.35, 'LOOP', '#c4d6cc', 'legend'),
                                   ('pad_mode_roll', 61.1, 'ROLL', '#c4d6cc', 'legend'), ('pad_mode_bank', 83.8, 'BANK', '#f4e2ae', 'framed')):
        c = C(K(nm), sec, 'button', f'Pad mode: {cap.title()}', X(x), 126.75, 16 + [15.65, 38.35, 61.1, 83.8].index(x),
              w=17.9, d=7.9, face={'w': 15.7, 'd': 5.7}, hole={'w': 18.5, 'd': 8.5}, h=2.5, shape='rounded_rect', style=st, cap_text=cap,
              light=light, corner_r=1.3)
        if st == 'legend': c['cap_color'] = '#18181a'
        if nm.endswith('bank'): c['note'] = 'double outline in the drawing: a lit frame (beige-white in the maker render)'
    PR('printed_line', [X(7.4), 133.0, X(92.6), 133.4], sec, color=LEG, note='rule between the mode keys and the pads')
    for i, x in enumerate((15.65, 38.35, 61.1, 83.8)):
        C(K(f'pad_{i + 1}'), sec, 'performance_pad', f'Performance pad {i + 1}', X(x), 145.25, 20,
          w=17.9, d=18.1, top={'w': 15.7, 'd': 15.7}, h=3.0, shape='rounded_rect', style='unlit', cap_color='#121213', corner_r=1.4,
          light='RGB', photo_color=PAD_COLS[i],
          light_bar={'w': 12.6, 'd': 0.7, 'dy': -5.95, 'note': 'only a thin bar near the rear edge lights (maker render); colour depends on the mode'},
          cf=conf(h='est', th=1.0))
    C(K('auto_loop'), sec, 'encoder', 'Auto loop / loop move / beat jump (push encoder)', X(111.0), 140.2, 21,
      dia=11.3, skirt_dia=11.3, top_dia=9.5, h=14.0, shape='round', style='encoder', light='#f4f4f6',
      lit_ring={'inner_dia': 11.6, 'outer_dia': 16.6, 'color': '#f4f4f6', 'note': 'wide white lit ring round the knob, black bezel to 18.9 mm (drawing, maker render)'},
      cf=conf(h='photo', th=3.0))
    PR('recess_ring', None, sec, centre=[r2(X(111.0)), 140.2], r0=8.3, r1=9.45, color='#0c0c0d', note='black bezel 16.6 to 18.9 mm')
    text(X(111.0), 128.2, 20, 2.4, 'AUTO LOOP', sec, 2.1, LEG)
    box_text(X(111.0), 153.2, 20.7, 3.25, 'JUMP | MOVE', sec, 1.8)
    C(K('sync'), sec, 'button', 'Sync / key sync', X(111.0), 164.75, 22, w=13.1, d=8.9, face={'w': 10.4, 'd': 6.3}, hole={'w': 13.7, 'd': 9.5}, h=2.5,
      shape='rounded_rect', style='legend', cap_text='SYNC', cap_color='#18181a', light='#86ef6a', corner_r=1.4)
    text(X(111.6), 171.3, 16, 2.0, '\u2014 KEY SYNC', sec, 1.7, LEG)
    C(K('jog'), sec, 'jog_wheel', 'Jog wheel (capacitive touch)', X(49.75), 198.25, 25,
      dia=80.1, top_dia=66.7, h=6.7, rim_color='#151516', rim_ribs=110, top_finish='satin', top_color='#2b2c30',
      knurl={'inner_dia': 71.6, 'outer_dia': 80.1, 'teeth': 110, 'note': 'knurled black ring round the touch plate (top and side)'},
      inner_ring={'inner_dia': 66.7, 'outer_dia': 71.6, 'color': '#121213', 'note': 'smooth black ring between the touch plate and the knurl; line at 69.7 mm'},
      spun_top=True, style='jog satin spun_metal',
      profile='low jog: spun dark-metal touch plate 66.7 mm, smooth black ring, knurled rim to 80.1 mm',
      cf=conf(h='photo', th=1.0))
    PR('recess_ring', None, sec, centre=[r2(X(49.75)), 198.25], r0=40.05, r1=41.0, color='#18181a', note='shadow gap round the jog')
    C(K('vinyl'), sec, 'button', 'Vinyl mode / slip', X(88.1), 233.1, 26, dia=6.6, hole_dia=7.7, h=2.0, shape='round', style='transport',
      light='#5a5cff', note='black cap 4.6 mm inside a blue lit ring, outer 7.7 mm')
    text(X(88.1), 226.3, 10, 2.0, 'VINYL', sec, 1.8, LEG)
    box_text(X(88.1), 240.1, 7.0, 3.0, 'SLIP', sec, 1.7)
    # pitch fader on a black plate with white lines
    PR('printed_fill', [X(110.98 - 10.64), 210.2 - 29.93, X(110.98 + 10.64), 210.2 + 29.93], sec, color='#0b0b0c', r=1.8, note='black pitch-fader plate 21.28 x 59.85 mm')
    ys = [r2(187.5 + i * (232.95 - 187.5) / 16) for i in range(17)]
    PR('printed_lines', None, sec, x=[r2(X(102.0)), r2(X(109.4))], y_list=[v for i, v in enumerate(ys) if i not in (0, 8, 16)], line_mm=0.3, color='#d9d9db', note='pitch scale, left of the slot')
    PR('printed_lines', None, sec, x=[r2(X(112.6)), r2(X(120.0))], y_list=[v for i, v in enumerate(ys) if i not in (0, 8, 16)], line_mm=0.3, color='#d9d9db', note='pitch scale, right of the slot')
    PR('printed_lines', None, sec, x=[r2(X(102.0)), r2(X(120.0))], y_list=[ys[0], ys[8], ys[16]], line_mm=0.6, color='#d9d9db', note='end and centre lines (thicker)')
    C(K('pitch'), sec, 'pitch_fader', 'Pitch fader', X(110.94), 210.2, 27, orientation='vertical',
      slot={'x': r2(X(110.94)), 'y0': 183.94, 'y1': 236.44, 'w': 2.71}, travel_mm=45.0,
      travel_conf={'c': 'drw', 'src': DRW, 'note': 'slot travel 45.0 mm; bonedo gives 45 mm (3p, line 525)'},
      cap={'w': 16.4, 'd': 11.0, 'h': 12.0, 'color': '#141415', 'finish': 'black plastic, white centre line', 'shape': 'pitch'},
      cap_position_note='drawing shows the cap at both ends of its travel; the model puts it at the centre as in the maker top render',
      scale={'x0': r2(X(102.0)), 'x1': r2(X(120.0)), 'y0': 187.5, 'y1': 232.95, 'ticks': 17, 'major_every': 8, 'color': '#d9d9db'},
      cf=conf(h='photo', th=2.5))
    PR('printed_line', [X(98.12), 184.8, X(98.48), 235.6], sec, color=LEG, note='pitch range line beside the plate')
    PR('printed_line', [X(96.6), 210.0, X(100.0), 210.4], sec, color=LEG, note='centre mark')
    text(X(96.6), 183.4, 6, 2.6, '\u2212\u25b2', sec, 2.2, LEG)
    text(X(96.6), 237.2, 6, 2.6, '+\u25bc', sec, 2.2, LEG)
    for nm, x, t in (('cue', 29.3, 'CUE'), ('play_pause', 70.1, None)):
        kw = dict(cap_text=t) if t else dict(cap_icon='play_pause')
        C(K(nm), sec, 'button', 'Cue' if t else 'Play / pause', X(x), 255.8, 28 if t else 29, w=27.2, d=16.2, face={'w': 26.0, 'd': 14.9},
          hole={'w': 29.2, 'd': 18.2}, h=2.5, shape='rounded_rect', style='framed' if t else 'framed_icon', light='#f4f4f6' if t else '#5cf05a',
          corner_r=1.6, bezel={'w': 33.0, 'd': 21.6, 'color': '#3a3b3e'}, **kw)
        PR('printed_fill', [X(x - 16.5), 255.8 - 10.8, X(x + 16.5), 255.8 + 10.8], sec, color='#3a3b3e', r=2.4, note='dark grey bezel round the transport key')
    for nm, x, t in (('pitch_bend_down', 99.0, '\u2212'), ('pitch_bend_up', 116.75, '+')):
        C(K(nm), sec, 'button', 'Pitch bend ' + ('down' if 'down' in nm else 'up'), X(x), 255.75, 30, w=12.2, d=7.7, face={'w': 10.2, 'd': 6.3},
          hole={'w': 12.8, 'd': 8.3}, h=2.5, shape='rounded_rect', style='legend', cap_text=t, cap_color='#18181a', light='#f4f4f6', corner_r=1.2)
    text(X(108.0), 248.5, 22, 2.4, 'PITCH BEND', sec, 2.1, LEG)
    box_text(X(108.0), 263.6, 10.5, 3.0, 'RANGE', sec, 1.7)

deck(1); deck(2)

# ---------------------------------------------------------------- mixer
M = 'mixer'
for ch, x, d in ((1, 152.5, -1), (2, 258.6, 1)):
    s = f'ch{ch}'
    knob(f'{s}.sweep_fx', M, f'Channel {ch} Sweep FX', x, 130.6, 10, big=True, scale=False, centre_detent=True,
         note='thick printed arcs left and right of the knob, gap at the top')
    PR('printed_arc', None, M, centre=[x, 130.6], r=10.5, from_deg=125, to_deg=265, line_mm=1.0, color='#151517')
    PR('printed_arc', None, M, centre=[x, 130.6], r=10.5, from_deg=-85, to_deg=55, line_mm=1.0, color='#151517')
    text(x, 142.5, 16, 2.2, 'SWEEP FX', M, 1.9, LEG)
    for k, (t, xx) in enumerate((('A', x - 10.0 if ch == 1 else 248.6), ('B', x + 10.05 if ch == 1 else 268.65))):
        xx = (142.55, 162.55)[k] if ch == 1 else (248.6, 268.65)[k]
        C(f'{s}.sweep_{t.lower()}', M, 'button', f'Channel {ch} Sweep FX select {t}', xx, 149.5, 11, dia=6.7, hole_dia=7.7, h=2.0, shape='round',
          style='round_legend', cap_text=t, light='#7be37a' if t == 'A' else '#b9bcc0', note='A lit green in the maker render, B unlit grey')
    PR('printed_line', [x - 16.4, 156.5, x + 16.4, 156.9], M, color=LEG, note='rule under the A/B keys')
    C(f'{s}.cue', M, 'button', f'Channel {ch} headphone cue', x if ch == 2 else 152.55, 164.7, 12, w=18.1, d=8.0, face={'w': 15.9, 'd': 5.8},
      hole={'w': 18.7, 'd': 8.6}, h=2.5, shape='rounded_rect', style='legend', cap_text='CUE', cap_color='#18181a', light='#f4f4f6', corner_r=1.3)
    fx = 152.43 if ch == 1 else 258.5
    C(f'{s}.fader', M, 'channel_fader', f'Channel {ch} fader', fx, 210.2, 13, orientation='vertical',
      slot={'x': fx, 'y0': 183.94, 'y1': 236.46, 'w': 2.63}, travel_mm=45.0,
      travel_conf={'c': 'drw', 'src': DRW, 'note': 'slot travel 45.0 mm; bonedo gives 45 mm (3p, line 511)'},
      cap={'w': 18.57, 'd': 9.01, 'h': 15.5, 'color': '#141415', 'finish': 'black plastic, white line'},
      cap_position_note='model puts the cap at mid travel as in the maker top render',
      scale={'x0': r2(fx - 13.3), 'x1': r2(fx + 13.55), 'y0': 187.7, 'y1': 232.8, 'ticks': 11}, cf=conf(h='photo', th=2.5))
    ys = [r2(187.7 + i * (232.8 - 187.7) / 10) for i in range(11)]
    for (a, b) in ((fx - 13.3, fx - 2.3), (fx + 2.45, fx + 13.55)):
        PR('printed_lines', None, M, x=[r2(a), r2(b)], y_list=[v for i, v in enumerate(ys) if i not in (0, 5, 10)], line_mm=0.35, color=LEG, note='fader scale')
        PR('printed_lines', None, M, x=[r2(a), r2(b)], y_list=[ys[0], ys[5], ys[10]], line_mm=0.8, color=LEG, note='fader scale, end and centre lines (thicker)')
PR('printed_pattern', [172.2, 122.0, 173.0, 243.0], M, step_mm=0.85, dot_mm=0.42, color='#2a2b2e', note='dotted separator')
PR('printed_pattern', [238.0, 122.0, 238.8, 243.0], M, step_mm=0.85, dot_mm=0.42, color='#2a2b2e', note='dotted separator')
# browse cluster
PR('printed_fill', [180.1, 121.7, 231.1, 163.75], M, color='#101011', r=2.6, note='black browse-key plate; the four keys sit in it, split by a 2.5 mm grey cross')
PR('printed_fill', [180.1, 141.5, 231.1, 144.0], M, color='#6c6d70', note='grey cross gap (horizontal)')
PR('printed_fill', [204.3, 121.7, 206.8, 163.75], M, color='#6c6d70', note='grey cross gap (vertical)')
PR('recess_ring', None, M, centre=[205.6, 142.75], r0=12.4, r1=17.5, color='#6c6d70', note='grey ring round the knob well, the key corners are cut on r 17.5')
C('browse.encoder', M, 'encoder', 'Browse / load (push encoder)', 205.6, 142.75, 2, dia=13.6, skirt_dia=19.6, top_dia=10.0, h=18.0, shape='round',
  style='encoder large', light='#f4f4f6', lit_ring={'inner_dia': 19.8, 'outer_dia': 24.8, 'color': '#f4f4f6', 'note': 'wide white lit ring (maker render); dark edge to 26.1 mm'},
  note='black knob with a grey ribbed skirt', cf=conf(h='photo', th=2.5))
PR('recess_ring', None, M, centre=[205.6, 142.75], r0=12.4, r1=13.05, color='#0c0c0d', note='dark edge of the ring cut-out')
for nm, x, y, t, ref in (('back', 191.7, 131.1, 'BACK', 3), ('fwd', 219.4, 131.1, 'FWD', 4), ('load_left', 191.7, 154.35, '\u25c0\nLOAD', 5), ('load_right', 219.45, 154.35, '\u25b6\nLOAD', 6)):
    C(f'browse.{nm}', M, 'button', {'back': 'Back', 'fwd': 'Forward', 'load_left': 'Load to deck 1', 'load_right': 'Load to deck 2'}[nm], x, y, ref,
      w=21.0, d=16.5, h=2.5, shape='quadrant_key', style='legend', cap_text=t, cap_color='#121213', light='#c9b48c', corner_r=1.6,
      cut_circle={'x': 205.6, 'y': 142.75, 'r': 17.5}, legend_pos='outer corner',
      note='key in one quadrant of the browse plate; the corner next to the knob is cut on a 17.5 mm radius (extra.js builds the shape)')
C('mixer.view', M, 'button', 'View / menu', XC + 0.05, 173.7, 7, w=18.1, d=8.0, face={'w': 15.8, 'd': 5.8}, hole={'w': 18.7, 'd': 8.6}, h=2.5,
  shape='rounded_rect', style='legend', cap_text='VIEW', cap_color='#18181a', light='#f4f4f6', corner_r=1.3)
text(XC + 0.05, 180.5, 14, 2.0, '\u2014 MENU', M, 1.8, LEG)
C('mixer.shift', M, 'button', 'Shift', 205.65, 192.3, 8, w=18.17, d=8.21, face={'w': 15.9, 'd': 5.9}, hole={'w': 18.8, 'd': 8.8}, h=2.5,
  shape='rounded_rect', style='framed', cap_text='SHIFT', light='#f4f4f6', corner_r=1.3)
text(205.5, 199.5, 10, 2.0, 'MAIN', M, 1.8, LEG)
text(192.6, 199.5, 3, 2.0, 'L', M, 1.6, LEG)
text(218.0, 199.5, 3, 2.0, 'R', M, 1.6, LEG)
LED_Y = [208.1, 215.2, 222.2, 229.2, 236.4]
for side, x, fr in (('l', 198.97, [196.06, 203.15, 201.87, 241.24]), ('r', 211.99, [209.13, 203.15, 214.86, 241.24])):
    C(f'mixer.main_meter_{side}', M, 'led_meter', f'Main / channel level meter {side.upper()}', x, 222.2, 9, orientation='vertical',
      leds={'count': 5, 'pitch': 7.07, 'y0': 208.1, 'shape': 'rect', 'w': 2.2, 'd': 5.2, 'lit': 5,
            'colors': ['#5b5cff', '#f4f4f6', '#6be35a', '#6be35a', '#6be35a']},
      note='PEAK blue, 0 white, -6 / -10 / -20 green (maker render); shows Main or channel level per the VU Meter Mode setting (guide p.75)')
    PR('printed_fill', fr, M, color='#2a2b2e', r=0.6, note='dark meter window')
for t, y in zip(['PEAK', '0', '\u22126', '\u221210', '\u221220'], LED_Y):
    text(192.3, y, 6, 2.0, t, M, 1.5, LEG, align='right', rect_note='right-aligned to x 194.8')
    prints[-1]['rect'] = [189.8, r2(y - 1.0), 194.8, r2(y + 1.0)]
    text(218.6, y, 6, 2.0, t, M, 1.5, LEG, align='left')
    prints[-1]['rect'] = [216.0, r2(y - 1.0), 221.0, r2(y + 1.0)]
text(205.5, 222.2, 4, 2.0, 'dB', M, 1.6, LEG)
C('mixer.crossfader', M, 'crossfader', 'Crossfader', 205.5, 255.6, 15, orientation='horizontal',
  slot={'y': 255.6, 'x0': 179.25, 'x1': 231.75, 'w': 2.4}, travel_mm=45.0,
  travel_conf={'c': 'drw', 'src': DRW, 'note': 'slot travel 45.0 mm; bonedo gives 45 mm (3p, line 511)'},
  cap={'w': 8.93, 'd': 18.57, 'h': 15.5, 'color': '#141415', 'finish': 'black plastic, white line'},
  cap_position_note='model centres the cap as in the maker top render',
  scale={'x0': 183.05, 'x1': 228.05, 'y0': 244.4, 'y1': 267.1, 'ticks': 11}, cf=conf(h='photo', th=2.5))
xs = [r2(183.05 + i * 4.5) for i in range(11)]
PR('printed_lines', None, M, x=[v for i, v in enumerate(xs) if i not in (0, 5, 10)], y=[244.4, 267.1], line_mm=0.35, color=LEG, note='crossfader scale')
PR('printed_lines', None, M, x=[xs[0], xs[5], xs[10]], y=[244.4, 267.1], line_mm=0.8, color=LEG, note='crossfader scale, end and centre lines')
PR('brand_mark', [132.2, 262.9, 170.5, 268.75], M, note='software logo at the bottom left of the mixer; not drawn')
text(252.5, 266.0, 10, 2.4, 'WIFI', M, 1.9, LEG, note='a Wi-Fi fan icon sits left of the word (generic, not drawn)')
PR('brand_mark', [261.8, 263.6, 279.8, 268.6], M, note='Bluetooth word mark; not drawn')

# ---------------------------------------------------------------- front, rear, ends
FCF = conf('photo', 'photo', 'est', 1.0, 1.0, 1.0)
front = {
    'size_mm': [W, TOPZ - FOOT_H], 'z_range': [FOOT_H, TOPZ],
    'note': 'flat gun-metal front face from the feet to the top face; three knobs, two headphone jacks and the SD slot at the left, maker lettering at the right',
    'controls': [
        {'id': 'front.headphones_6_35', 'name': 'Headphones 1/4 in (6.35 mm)', 'type': 'socket', 'manual_ref': '43', 'x': 18.0, 'z': 25.8, 'dia': 13.0,
         'protrude': 1.5, 'style': 'jack_6_35 hex', 'surface': 'front', 'conf': FCF, 'src': ZZF, 'note': 'chrome hex nut about 13 mm across'},
        {'id': 'front.headphones_3_5', 'name': 'Headphones 1/8 in (3.5 mm)', 'type': 'socket', 'manual_ref': '43', 'x': 39.3, 'z': 22.1, 'dia': 6.5,
         'protrude': 0.8, 'style': 'jack_3_5', 'surface': 'front', 'conf': FCF, 'src': ZZF},
        {'id': 'front.cue_mix', 'name': 'Headphone cue mix', 'type': 'knob', 'manual_ref': '44', 'x': 67.3, 'z': 25.7, 'dia': 13.0, 'skirt_dia': 17.0,
         'protrude': 13.0, 'style': 'knob_pointer', 'surface': 'front', 'conf': conf('photo', 'photo', 'photo', 1.0, 1.0, 2.0), 'src': ZZF},
        {'id': 'front.phones_level', 'name': 'Headphone level', 'type': 'knob', 'manual_ref': '45', 'x': 95.6, 'z': 25.7, 'dia': 13.0, 'skirt_dia': 17.0,
         'protrude': 13.0, 'style': 'knob_pointer', 'surface': 'front', 'conf': conf('photo', 'photo', 'photo', 1.0, 1.0, 2.0), 'src': ZZF},
        {'id': 'front.aux_level', 'name': 'Aux input level', 'type': 'knob', 'manual_ref': '46', 'x': 123.9, 'z': 25.7, 'dia': 13.0, 'skirt_dia': 17.0,
         'protrude': 13.0, 'style': 'knob_pointer', 'surface': 'front', 'conf': conf('photo', 'photo', 'photo', 1.0, 1.0, 2.0), 'src': ZZF},
        {'id': 'front.sd', 'name': 'SD card slot', 'type': 'socket', 'manual_ref': '47', 'x': 156.3, 'z': 20.6, 'w': 28.0, 'hgt': 5.8,
         'opening': {'w': 26.5, 'hgt': 4.4}, 'protrude': 0.6, 'style': 'sd', 'surface': 'front', 'conf': FCF, 'src': ZZF},
    ],
    'prints': [
        {'kind': 'printed_text', 'text': 'HEADPHONES', 'x': 29.2, 'z': 39.1, 'size': 1.9, 'color': '#141415', 'c': 'photo', 'src': ZZF},
        {'kind': 'printed_line', 'rect_xz': [18.6, 36.0, 39.2, 36.3], 'color': '#141415', 'note': 'dotted bracket over the two jacks (drawn solid)', 'c': 'photo', 'src': ZZF},
        {'kind': 'printed_line', 'rect_xz': [18.6, 33.8, 18.9, 36.3], 'color': '#141415', 'c': 'photo', 'src': ZZF},
        {'kind': 'printed_line', 'rect_xz': [38.9, 27.0, 39.2, 36.3], 'color': '#141415', 'c': 'photo', 'src': ZZF},
        {'kind': 'printed_text', 'text': 'CUE MIX', 'x': 67.3, 'z': 38.5, 'size': 1.9, 'color': '#141415', 'c': 'photo', 'src': ZZF},
        {'kind': 'printed_text', 'text': 'CUE', 'x': 61.0, 'z': 15.0, 'size': 1.6, 'color': '#141415', 'c': 'photo', 'src': ZZF},
        {'kind': 'printed_text', 'text': 'MASTER', 'x': 77.1, 'z': 15.0, 'size': 1.6, 'color': '#141415', 'c': 'photo', 'src': ZZF},
        {'kind': 'printed_text', 'text': 'LEVEL', 'x': 95.6, 'z': 38.5, 'size': 1.9, 'color': '#141415', 'c': 'photo', 'src': ZZF},
        {'kind': 'printed_text', 'text': '\u2212\u221e', 'x': 89.3, 'z': 15.0, 'size': 1.6, 'color': '#141415', 'c': 'photo', 'src': ZZF},
        {'kind': 'printed_text', 'text': '+10', 'x': 102.8, 'z': 15.0, 'size': 1.6, 'color': '#141415', 'c': 'photo', 'src': ZZF},
        {'kind': 'printed_text', 'text': 'AUX', 'x': 123.9, 'z': 38.5, 'size': 1.9, 'color': '#141415', 'c': 'photo', 'src': ZZF},
        {'kind': 'printed_text', 'text': '\u2212\u221e', 'x': 117.5, 'z': 15.0, 'size': 1.6, 'color': '#141415', 'c': 'photo', 'src': ZZF},
        {'kind': 'printed_text', 'text': '+10', 'x': 131.1, 'z': 15.0, 'size': 1.6, 'color': '#141415', 'c': 'photo', 'src': ZZF},
        {'kind': 'printed_text', 'text': 'SD', 'x': 158.5, 'z': 27.3, 'size': 1.8, 'color': '#141415', 'c': 'photo', 'src': ZZF},
        {'kind': 'screw', 'x': 55.1, 'z': 26.0, 'dia': 5.3, 'note': 'Phillips screw head left of each knob (maker front render)', 'c': 'photo', 'src': ZZF},
        {'kind': 'screw', 'x': 83.4, 'z': 26.0, 'dia': 5.3, 'c': 'photo', 'src': ZZF},
        {'kind': 'screw', 'x': 111.7, 'z': 26.0, 'dia': 5.3, 'c': 'photo', 'src': ZZF},
        {'kind': 'brand_mark', 'rect_xz': [281.0, 22.5, 391.0, 30.3], 'note': 'maker lettering on the front; not drawn', 'c': 'photo', 'src': ZZF},
    ],
}
REAR = [  # (id, name, type, x_rear_view, z, dia or (w,h), style, manual_ref, label)
    ('rear.kensington', 'Kensington lock slot', 'socket', 37.26, 20.0, (4.4, 11.0), 'kensington', 59, None),
    ('rear.main_xlr_r', 'Main out R (XLR, balanced)', 'socket', 61.0, 20.0, 22.3, 'xlr_male', 58, 'R'),
    ('rear.main_xlr_l', 'Main out L (XLR, balanced)', 'socket', 88.8, 20.0, 22.3, 'xlr_male', 58, 'L'),
    ('rear.stereo_mono', 'Main out stereo / mono switch', 'switch', 109.5, 15.0, (4.0, 8.0), 'slide', 57, None),
    ('rear.main_rca_l', 'Main out L (RCA, unbalanced)', 'socket', 123.2, 28.0, 9.5, 'rca_white', 56, None),
    ('rear.main_rca_r', 'Main out R (RCA, unbalanced)', 'socket', 123.2, 14.0, 9.5, 'rca_red', 56, None),
    ('rear.booth_l', 'Booth out L (1/4 in TRS, balanced)', 'socket', 144.4, 33.5, 17.2, 'jack_6_35 hex', 55, None),
    ('rear.booth_r', 'Booth out R (1/4 in TRS, balanced)', 'socket', 144.4, 14.0, 17.2, 'jack_6_35 hex', 55, None),
    ('rear.aux_in_l', 'Aux in L (RCA)', 'socket', 170.2, 28.0, 9.5, 'rca_white', 54, None),
    ('rear.aux_in_r', 'Aux in R (RCA)', 'socket', 170.2, 14.0, 9.5, 'rca_red', 54, None),
    ('rear.mic2', 'Mic 2 input (XLR / 1/4 in combo)', 'socket', 199.0, 22.5, 24.3, 'combo', 53, None),
    ('rear.mic1', 'Mic 1 input (XLR / 1/4 in combo)', 'socket', 237.4, 22.5, 24.3, 'combo', 53, None),
    ('rear.usb_b', 'USB-B computer port', 'socket', 310.7, 13.1, (11.2, 9.4), 'usb_b orange', 52, None),
    ('rear.usb_a', 'USB-A media port', 'socket', 329.1, 11.35, (13.6, 6.3), 'usb_a', 51, None),
    ('rear.dc_in', 'Power input (19 V DC)', 'socket', 366.5, 14.0, 6.3, 'dc', 50, None),
    ('rear.power', 'Power button', 'button', 379.3, 13.0, 10.6, 'metal_bezel', 49, None),
    ('rear.cable_clamp', 'Power-cable clamp (thumbscrew)', 'terminal', 382.0, 38.1, (9.2, 4.5), 'cable_clamp', 48, None),
]
rear_controls = []
for cid, name, typ, xr, z, sz, st, ref, lab in REAR:
    c = {'id': cid, 'name': name, 'type': typ, 'manual_ref': str(ref), 'x': r2(W - xr), 'x_rear_view': xr, 'z': z}
    if isinstance(sz, tuple):
        c['w'], c['hgt'] = sz
        if st.startswith('usb'): c['opening'] = {'w': r2(sz[0] - 2.4), 'hgt': r2(sz[1] - 2.4)}
        if typ == 'switch': c.update({'d': sz[1], 'shape': 'slide', 'protrude': 2.0, 'position': 0})
    else: c['dia'] = sz
    c['style'] = st; c['surface'] = 'rear'
    if typ == 'socket': c['protrude'] = 1.6
    if typ == 'button': c['protrude'] = 1.5; c['light'] = None; c['cap_icon'] = 'power'
    if cid == 'rear.cable_clamp': c['protrude'] = 9.0; c['note'] = 'thumbscrew clamp that holds the adapter cable; it shows above the rear edge in the maker top render'
    if lab: c['label'] = lab; c['print_label'] = False
    c['conf'] = conf('drw', 'drw', 'est', 0.8, 0.8, 1.0); c['src'] = RDRW
    c['pos_check'] = {'c': 'photo', 'src': ZZB, 'note': 'rear vector drawing scaled to the inset plate of the rear render (16.0 to 394.0 mm): 1.2327 mm per pt'}
    rear_controls.append(c)
RS = ZZB
def rt(t, xr, z, size=1.6, **kw):
    return dict({'kind': 'printed_text', 'text': t, 'x_rear_view': xr, 'x': r2(W - xr), 'z': z, 'size': size, 'color': '#d9d9db', 'c': 'photo', 'src': RS}, **kw)
rear = {
    'size_mm': [W, TOPZ - FOOT_H], 'z_range': [FOOT_H, TOPZ],
    'note': 'a black inset plate (x_rear 16 to 394, z 0.3 to 46.7) carries every socket; the gun-metal shell frames it at the ends and along the top',
    'controls': rear_controls,
    'prints': [
        {'kind': 'printed_box', 'rect_xz_rear_view': [16.0, 0.3, 394.0, 46.7], 'color': '#121213', 'r': 1.5, 'note': 'black inset plate', 'c': 'photo', 'src': RS},
        rt('R', 61.0, 34.5), rt('L', 88.8, 34.5), rt('MAIN OUT', 110.8, 38.7, 1.9), rt('(BALANCED)', 76.0, 2.8, 1.4),
        rt('STEREO', 110.8, 19.6, 1.3), rt('MONO', 110.8, 8.3, 1.3), rt('(UNBALANCED)', 123.7, 2.8, 1.4),
        rt('L', 132.2, 27.5), rt('R', 132.2, 13.6), rt('BOOTH', 145.1, 43.4, 1.9), rt('L', 156.3, 32.9), rt('R', 156.3, 13.6),
        rt('AUX', 171.0, 38.7, 1.9), rt('L', 179.3, 27.5), rt('R', 179.3, 13.6), rt('MIC 2', 200.5, 38.7, 1.9), rt('MIC 1', 238.0, 38.7, 1.9),
        rt('USB B', 310.2, 19.6, 1.6), rt('USB', 327.6, 21.6, 1.6), rt('MEDIA', 327.6, 18.9, 1.6), rt('\u2212 \u25cf +', 365.1, 20.8, 1.6),
        rt('19V \u2393 3.42A', 366.4, 5.3, 1.3),
        {'kind': 'printed_lines', 'x_rear_view': [134.9, 159.5, 185.2, 252.7], 'z': [2.0, 46.0], 'color': '#bfc0c4', 'note': 'dotted group separators (drawn solid, thin)', 'c': 'photo', 'src': RS},
        {'kind': 'printed_pattern', 'rect_xz_rear_view': [275.0, 33.5, 376.0, 43.5], 'hole_dia': 2.2, 'rows': 5, 'pitch_mm': 4.0, 'staggered': True,
         'note': 'vent holes, 5 staggered rows (drawn by extra.js)', 'c': 'photo', 'src': RS},
        {'kind': 'brand_mark', 'rect_xz_rear_view': [20.0, 37.5, 62.0, 45.5], 'note': 'maker logo on the rear plate; not drawn', 'c': 'photo', 'src': RS},
    ] + [{'kind': 'screw', 'x_rear_view': xr, 'x': r2(W - xr), 'z': z, 'dia': 6.06, 'c': 'drw', 'src': RDRW} for xr, z in
         ((32.2, 35.8), (51.0, 30.0), (71.0, 10.1), (78.8, 30.0), (98.8, 10.1), (129.7, 21.0), (176.8, 21.0), (188.9, 34.1), (209.0, 11.0), (217.2, 39.8), (227.3, 34.1), (247.5, 11.0))],
}
END = {'seam_upper_z': 38.6, 'seam_lower_z': 14.9, 'step_y0_from_rear': 117.5, 'step_y1_from_rear': 131.0,
       'vents': {'count': 10, 'y0_from_rear': 12.5, 'y1_from_rear': 119.0, 'z0': 15.2, 'z1': 30.9, 'slot_w': 4.3, 'lean_mm': 8.5,
                 'note': 'slanted slots; the top of each slot leans toward the rear (both ends)'}}
left_panel = {'size_mm': [D, TOPZ], 'controls': [], 'end_features': dict(END, c='photo', src=ZZL), 'prints': [
    {'kind': 'printed_line', 'rect_yz': [0.0, 38.45, 117.5, 38.75], 'color': '#2a2b2e', 'note': 'panel seam, rear part (extra.js adds the diagonal step)', 'c': 'photo', 'src': ZZL},
    {'kind': 'printed_line', 'rect_yz': [131.0, 14.75, 274.0, 15.05], 'color': '#2a2b2e', 'note': 'panel seam, front part', 'c': 'photo', 'src': ZZL},
    {'kind': 'brand_mark', 'rect_yz': [146.0, 25.4, 240.0, 33.3], 'note': 'maker lettering on the end; not drawn', 'c': 'photo', 'src': ZZL}],
    'note': 'gun-metal end with 10 slanted vent slots near the rear (bonedo: vents raised about 2 cm off the floor) and a stepped panel seam'}
right_panel = {'size_mm': [D, TOPZ], 'controls': [], 'end_features': dict(END, c='photo', src=ZZR), 'prints': [
    {'kind': 'printed_line', 'rect_yz': [0.0, 38.45, 118.4, 38.75], 'color': '#2a2b2e', 'c': 'photo', 'src': ZZR},
    {'kind': 'printed_line', 'rect_yz': [131.7, 15.45, 274.0, 15.75], 'color': '#2a2b2e', 'c': 'photo', 'src': ZZR},
    {'kind': 'brand_mark', 'rect_yz': [147.6, 25.5, 241.0, 33.0], 'note': 'maker lettering on the end; not drawn', 'c': 'photo', 'src': ZZR}],
    'note': 'mirror of the left end: vents near the rear, lettering toward the front'}

# ---------------------------------------------------------------- body
V = lambda v, c, src, note=None, **kw: dict({'v': v, 'c': c, 'src': src}, **({'note': note} if note else {}), **kw)
body = {
    'published': {
        'width_mm': V(411, 'pub', PP, '16.2 in / 411 mm (product page lines 325-327; guide p.106)'),
        'depth_mm': V(274, 'pub', PP, '10.8 in / 274 mm'),
        'height_mm': V(53, 'pub', PP, '2.1 in / 53 mm; the slab height without the knobs (elevations give 52.1 to 53.2 mm to the top face)'),
        'weight_kg': V(3.68, 'pub', PP, '8.11 lb / 3.68 kg (product page lines 329-331; guide p.106)'),
        'shipping_weight_kg': V(5.11, 'pub', PP, '11.27 lb / 5.11 kg, box 535 x 390 x 169 mm (product page lines 335-341)'),
        'conflicts': [
            'Weight: 3.68 kg / 8.11 lb (maker page and guide; zZounds line 429) against 3.7 kg (Thomann line 187; bonedo lines 475 and 993). Same within rounding; both kept.',
            'Shipping weight: 11.27 lb (maker page line 339) against 11.13 lb (zZounds line 434). Both kept.',
            'Recharge time: up to 2 h (guide p.106) against up to 3 h (bonedo test line 541). Both kept.',
            'Serato DJ: the maker page tiles list Serato DJ and VirtualDJ compatibility; the support article 69000814470 lists VirtualDJ only for PRIME GO+. Both kept (see specs.software).',
        ],
    },
    'measured': {
        'top_face_width_mm': V(411.0, 'drw', DRW, 'the drawing is scaled so the outer width equals the published 411 mm'),
        'top_face_depth_mm': V(274.32, 'drw', DRW, 'drawing depth at that scale; published 274 mm (+0.12 %); the model uses 274.0'),
        'top_face_above_desk_mm': V(TOPZ, 'photo', ZZF, 'front render 52.64 mm, left 53.2 mm, rear 52.1 mm (about 21 / 5.9 / 21 px per mm); the published 53 mm is the slab'),
        'tallest_part_above_top_mm': V(18.0, 'photo', ZZB, 'knob tops: 17.3-17.65 mm in the rear render and 14.5 mm in the front render for the same row; a 1 m camera distance fits both and gives about 18 mm'),
        'scale_checks': [
            'Depth: drawing scaled by the published width gives 274.32 mm against the published 274 mm (+0.12 %).',
            'Jog: knurl ring 80.1 mm across against the 80 mm jog wheel in the bonedo test (3p, line 523).',
            'Fader travel: channel 45.0, crossfader 45.0, pitch 44.99 mm against 45 mm for each in the bonedo test (3p, lines 511 and 525).',
            'Screen: LCD window 151.3 x 94.7 mm against the 150.7 x 94.2 mm active area of a 7 in 16:10 panel (+0.4 %).',
            'Maker top render (zZounds 7120 x 5061): body outline 6885 x 4586 px, ratio 1.5013 against 411 / 274 = 1.5000; at 16.75 px per mm the controls land within about 0.7 mm of the drawing (verification/).',
        ],
    },
    'silhouette_top': {'shape': 'rectangle, slightly rounded corners', 'corner_radius_mm': V(2.0, 'est', ZZT)},
    'modules': [
        {'id': 'fx_eq_left', 'rect': [3.3, 3.2, 115.1, 114.9], 'r': 1.2, 'color': '#8f9092', 'note': 'light silver upper-left plate: FX and channel 1 EQ'},
        {'id': 'screen', 'rect': [118.0, 4.8, 293.2, 114.9], 'r': 1.0, 'color': '#0b0b0c', 'note': 'black glass over the 7 in screen'},
        {'id': 'mic_eq_right', 'rect': [296.1, 3.2, 407.8, 114.9], 'r': 1.2, 'color': '#8f9092', 'note': 'light silver upper-right plate: mics, booth, main, channel 2 EQ'},
        {'id': 'deck_1', 'rect': [3.3, 117.8, 126.6, 271.1], 'r': 1.2, 'color': '#656669', 'note': 'grey brushed metal deck plate (magneticmag: jog surround is metal)', 'pcb': None},
        {'id': 'mixer', 'rect': [129.5, 117.8, 281.7, 271.1], 'r': 1.2, 'color': '#68696c', 'note': 'grey mixer plate'},
        {'id': 'deck_2', 'rect': [284.5, 117.8, 407.8, 271.1], 'r': 1.2, 'color': '#656669', 'note': 'deck 2 is deck 1 moved 281.2 mm to the right, not mirrored'},
    ],
    'seams': [],
    'seam_note': 'the plates are separated by about 2.9 mm of the darker shell (top_color); no separate groove is drawn',
    'feet': {
        'count': 4, 'shape': 'square rubber pads glued to the base (bonedo line 471: "vier Gummiplaettchen")',
        'size_mm': V([24.0, 26.0], 'photo', UNDER, '800 px underside photo, about 1.85 px per mm'), 'height_mm': V(FOOT_H, 'est', ZZR, 'thin pads; the end renders show only a hairline under the body'),
        'centres_mm': [{'x': 30.7, 'y': 28.7}, {'x': 380.3, 'y': 28.7}, {'x': 30.7, 'y': 244.0}, {'x': 380.3, 'y': 244.0}],
        'conf': {'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 3.0, 'size': 3.0}}, 'src': UNDER,
        'note': 'the underside photo is mirrored left to right (its image left is the unit right); positions are given in the unit frame',
    },
    'underside': {'note': 'flat base, about 30 screws, a central rating label (unreadable at 800 px), four square feet', 'c': 'photo', 'src': UNDER},
    'side_insets': [],
    'top_plate_finish': {'upper_plates': 'light silver, fine texture', 'decks_and_mixer': 'grey brushed metal look (horizontal brushing; extra.js adds streaks)',
                         'screen': 'black glass', 'shell': 'gun-metal grey with a fine sparkle', 'c': 'photo', 'src': ZZT},
    'engine': {'body_color': '#7c7e83', 'face_color': '#84868b', 'top_color': '#505155', 'legend_color': '#1c1c1e', 'legend_dim_color': '#2a2b2e',
               'top_roughness': 0.55, 'top_metalness': 0.25, 'body_roughness': 0.5, 'body_metalness': 0.35,
               'note': 'renderer hints only; extra.js adds the end vents and seam step, the rear vents and clamp, face screws, pad light bars, the jog knurl and spun top, the browse keys and lit rings, and plate brushing'},
}

materials = [
    {'part': 'housing (shell)', 'material': {'v': 'reinforced plastic', 'c': '3p', 'src': MAG, 'note': 'magneticmag line 187: "primarily plastic (jog wheels and surrounding faceplate are metal)"; bonedo line 471: chassis of plastic'},
     'finish': 'gun-metal grey', 'color': '#84868b', 'color_src': {'v': 'gun metal colour scheme', 'c': 'pub', 'src': FAQ, 'note': 'FAQ line 111'}},
    {'part': 'deck plates (jog surround)', 'material': {'v': 'metal', 'c': '3p', 'src': MAG, 'note': 'line 187'}, 'finish': 'grey, horizontal brushing', 'color': '#8f9092'},
    {'part': 'upper plates (FX / mic)', 'material': {'v': 'not confirmed', 'c': 'est', 'src': ZZT}, 'finish': 'light silver', 'color': '#b4b5b7'},
    {'part': 'mixer plate', 'material': {'v': 'not confirmed', 'c': 'est', 'src': ZZT}, 'finish': 'grey', 'color': '#949597'},
    {'part': 'screen', 'material': {'v': 'glass over a 7 in capacitive touch TFT (spare part OTUMOH9522MD-T)', 'c': '3p', 'src': 'raw/pages/instrumentalparts_7-inch-ctp-tft-assembly-lcd-display-otumoh9522md-t.txt'}, 'finish': 'black gloss', 'color': '#0b0b0c'},
    {'part': 'jog wheels', 'material': {'v': 'metal touch plate with a plastic knurled rim', 'c': '3p', 'src': MAG}, 'finish': 'dark spun metal top, black knurl', 'color': '#2b2c30'},
    {'part': 'knobs', 'material': {'v': 'plastic', 'c': 'est', 'src': ZZT}, 'finish': 'black, ribbed, white pointer; EQ knobs with a white base ring', 'color': '#18191b'},
    {'part': 'keys and pads', 'material': {'v': 'rubber / plastic', 'c': 'est', 'src': ZZT}, 'finish': 'black with lit legends; pads black with a lit bar', 'color': '#121213'},
    {'part': 'fader caps', 'material': {'v': 'plastic', 'c': 'est', 'src': ZZT}, 'finish': 'black with a white line', 'color': '#141415'},
]

S_ = lambda v, src=SPEC, c='pub', note=None: V(v, c, src, note)
specs = {
    'release': {'announced': S_('2024-10-17', 'raw/pages/news_magnetic-news.txt', '3p', 'line 126: "available worldwide starting October 17, 2024"; gearnews line 85, bonedo news line 387'),
                'press_release': S_('2024-10-17', 'raw/manuals/press-release_denon-prime-go-plus_2024-10-17.pdf', 'pub')},
    'price': [S_('$999 USD at launch', 'raw/pages/news_magnetic-news.txt', '3p', 'line 126'), S_('1.099,00 EUR', 'raw/pages/bonedo_prime-go-plus-news_de.txt', '3p', 'line 411'),
              S_('GBP 811', THP, '3p', 'line 213 (page capture 2026-12-17)')],
    'software': [S_('Engine DJ OS (standalone)', SPEC), S_('Serato DJ Pro (compatible per the maker page tile)', PP),
                 S_('VirtualDJ', 'raw/pages/denondj-support_69000814470-virtual-dj-serato-compatibility-for-engine-hardware.txt', 'pub', 'support article lists VirtualDJ for PRIME GO+')],
    'decks': 2, 'channels': 2,
    'pads': S_('4 dual-layer performance pads per deck: Hot Cue, Loop, Saved Loop, Roll, Sampler (Bank)', PP, note='product page line 128'),
    'jog': {'diameter_mm': S_(80, BON, '3p', 'bonedo test line 523'), 'touch': S_('touch-capacitive', PP), 'measured_mm': V(80.1, 'drw', DRW)},
    'display': S_('7 in / 178 mm full colour LED-backlit touch display', SPEC2),
    'faders': {'channel_mm': S_(45, BON, '3p', 'line 511'), 'crossfader_mm': S_(45, BON, '3p', 'line 511'), 'pitch_mm': S_(45, BON, '3p', 'line 525'),
               'measured': V('45.0 / 45.0 / 44.99 mm', 'drw', DRW)},
    'fx': [S_('26 Main FX, 2 knob-controlled Sweep FX, Fader Echo FX, 10 Touch FX', FAQ, note='FAQ line 117')],
    'audio': {
        'bit_depth': S_('24-bit, 44.1 kHz'), 'frequency_response': S_('20 Hz - 20 kHz +/- 1 dB'), 'dynamic_range': S_('> 109 dB (A-weighted)'),
        'snr': S_('> 92 dB (A-weighted)'), 'channel_separation': S_('< -88 dB (1 kHz, unity)'), 'headroom': S_('aux > 15 dB, mic > 20 dB, outputs > 15 dB'),
        'thd': S_('aux < 0.01 %, mic < 0.02 % (1 kHz, unity)'), 'aux_input': S_('+15 dBV max, 0 dBV unity'), 'mic_input': S_('-40 dBu unity, -54 dBu minimum'),
        'main_balanced': S_('+18 dBu max, +4 dBu unity'), 'main_unbalanced': S_('+15 dBu max, 0 dBu unity'), 'booth': S_('+18 dBu max, +4 dBu unity'),
        'headphones': S_('< 40 mW'),
        'media': S_('SD/SDHC/SDXC, USB mass storage; exFAT, FAT32; AAC/M4A, AIFF, ALAC, FLAC, MP3, MP4, Ogg Vorbis, WAV')},
    'network': {'wifi': S_('2.4 / 5 GHz 802.11a/b/g/n/ac, +17 dBm', SPEC2), 'bluetooth': S_('4.2, 5.0', SPEC2), 'ethernet': S_('none (Ethernet port on the original PRIME GO only)', SPEC)},
    'battery': {'type': S_('built-in rechargeable lithium-ion', SPEC2), 'life': S_('up to 4 hours', SPEC2), 'recharge': S_('up to 2 hours', SPEC2),
                'recharge_3p': S_('up to 3 hours', BON, '3p', 'bonedo test line 541'), 'vs_original': S_('25 % longer than the original PRIME GO', FAQ, note='FAQ lines 111 and 133'),
                'pack': S_('14.8 V 3350 mAh 4S 18650 Li cell (spare part BTSB-DUPS-168; listed for PRIME GO)', 'raw/pages/instrumentalparts_li-cell-14-8v-3350mah-4s-18650-prime-go-btsb-dups-168.txt', '3p')},
    'power': {'input': S_('DC, centre positive, 19 V 3.42 A', SPEC2), 'consumption': S_('30 W maximum', SPEC2),
              'adapter': S_('switching power assembly 19 V 3.42 A SPSAFSP065RBBN3', 'raw/pages/instrumentalparts_switching-power-assembly-19v-3-42a-uc-eu-uk-denon-spsafsp065rbbn3.txt', '3p')},
    'box_contents': S_('PRIME GO+, power adapter, USB cable, Engine DJ download card, display cleaning cloth, quickstart guide, safety & warranty manual', QS + '#page=2'),
    'variants': 'original PRIME GO (2020), black, with an Ethernet (Link) port; see identity.variants',
}
io = [
    {'panel': 'front', 'id': 'front.headphones_6_35', 'type': 'trs_6_35', 'role': 'headphones', 'count': 1},
    {'panel': 'front', 'id': 'front.headphones_3_5', 'type': 'trs_3_5', 'role': 'headphones', 'count': 1},
    {'panel': 'front', 'id': 'front.sd', 'type': 'sd', 'role': 'SD / SDHC / SDXC music source', 'count': 1},
    {'panel': 'rear', 'id': 'rear.main_xlr', 'type': 'xlr_male', 'role': 'main out, balanced', 'count': 2},
    {'panel': 'rear', 'id': 'rear.stereo_mono', 'type': 'slide_2pos', 'role': 'main out stereo / mono', 'count': 1},
    {'panel': 'rear', 'id': 'rear.main_rca', 'type': 'rca_pair', 'role': 'main out, unbalanced', 'count': 1},
    {'panel': 'rear', 'id': 'rear.booth', 'type': 'trs_6_35', 'role': 'booth out, balanced', 'count': 2},
    {'panel': 'rear', 'id': 'rear.aux_in', 'type': 'rca_pair', 'role': 'aux line input', 'count': 1},
    {'panel': 'rear', 'id': 'rear.mic', 'type': 'xlr_trs_combo', 'role': 'mic 1 and mic 2 inputs', 'count': 2},
    {'panel': 'rear', 'id': 'rear.usb_b', 'type': 'usb_b', 'role': 'computer (controller mode); USB-Ethernet adapters also supported here (ddjt news line 95)', 'count': 1},
    {'panel': 'rear', 'id': 'rear.usb_a', 'type': 'usb_a', 'role': 'USB drive', 'count': 1},
    {'panel': 'rear', 'id': 'rear.dc_in', 'type': 'dc_barrel', 'role': '19 V 3.42 A power, centre positive', 'count': 1},
    {'panel': 'rear', 'id': 'rear.power', 'type': 'push_button', 'role': 'power', 'count': 1},
    {'panel': 'rear', 'id': 'rear.kensington', 'type': 'kensington', 'role': 'security slot', 'count': 1},
    {'panel': 'rear', 'id': 'rear.cable_clamp', 'type': 'cable_clamp', 'role': 'adapter cable strain relief', 'count': 1},
]
internals = {
    'known': [
        {'v': '7 in CTP + TFT assembly OTUMOH9522MD-T', 'c': '3p', 'src': IP},
        {'v': 'wheel plate NP311DAM76; wheel PT11107104; jog wheel knob PT11106782', 'c': '3p', 'src': IP},
        {'v': 'Li cell 14.8 V 3350 mAh BTSB-DUPS-168 (Numark BT4-YH001L listed as the same cell)', 'c': '3p', 'src': 'raw/pages/instrumentalparts_li-cell-14-8v-3350mah-numark-bt4-yh001l.txt'},
        {'v': 'power adapter SPSAFSP065RBBN3 (19 V 3.42 A)', 'c': '3p', 'src': 'raw/pages/instrumentalparts_switching-power-assembly-19v-3-42a-uc-eu-uk-denon-spsafsp065rbbn3.txt'},
        {'v': 'DRM chip and secure boot (Amazon Music support); more efficient processor than the original', 'c': 'pub', 'src': FAQ},
        {'v': 'battery swap on the original PRIME GO: base off, pack under the base (community thread with photos)', 'c': '3p', 'src': 'raw/pages/enginedj-community_prime-go-battery-replacement_56268.txt'},
    ],
    'not_known': ['FCC ID of the GO+ (the original is Y4O-JP11; not confirmed for the GO+)', 'processor and RAM', 'PCB outlines', 'exact screw positions on the base (about 30, photo only)'],
}
models_3d = {'exact': None, 'nearest': [], 'searched': [], 'note': 'no 3D model searched for or downloaded in this run (brief: never import or trace one)',
             'technique_refs': 'engine display part for the flush screen; model/extra.js for vents, knurl, browse keys'}

src = json.load(open(os.path.join(HERE, 'raw', 'sources.json')))
reference_files = []
for e in src:
    if not e.get('file'): continue
    r = {k: e.get(k) for k in ('file', 'url', 'page_url', 'kind', 'view', 'source_type', 'owner', 'pixels', 'notes') if e.get(k) is not None}
    r['file'] = 'raw/' + r['file'] if not r['file'].startswith('raw/') else r['file']
    reference_files.append(r)
used = {QS: 'measuring source: page 4 vector top drawing (13,296 paths, GO+ legends); page 8 front and page 9 rear drawings; page 2 box contents',
        GUIDE: 'p.105-106 technical specifications; p.18 and p.22 GO / GO+ drawings (original-GO legends on p.18)',
        ZZT: 'maker top render: colours, legends, verification overlay, camera solve', ZZF: 'front elevation: heights, front controls', ZZB: 'rear elevation: heights, plate, labels',
        ZZL: 'left end: vents, seam, lettering', ZZR: 'right end', ZZH: 'maker 3/4 render: camera solve', UNDER: 'feet and base', TH_TOP: 'second top image for the verification overlay',
        TH_34: 'real-photo camera solve'}
for r in reference_files:
    if r['file'] in used: r['used_for'] = used[r['file']]
reference_links = [
    {'url': e.get('url') or e.get('page_url'), 'kind': e.get('kind'), 'owner': e.get('owner'), 'notes': e.get('notes')}
    for e in src if not e.get('file') and (e.get('url') or e.get('page_url'))
]
reference_links.insert(0, {'url': 'https://www.denondj.com/prime-go-plus', 'kind': 'product_page', 'owner': 'maker', 'notes': 'known link from batch-03 devices.json; saved text in raw/pages/denondj_prime-go-plus_product-page.txt'})
gaps = [
    'Knob, key and fader-cap heights are photo estimates from perspective elevations (tol 2-3 mm); the jog (6.7 mm) and the slab (52.6 mm) are better measured.',
    'Feet height (about 1 mm) is an estimate; feet size and positions come from one 800 px underside photo (tol about 3 mm).',
    'The browse-key legends and the eject icon are approximations (the engine has no eject icon).',
    'Front-panel positions come from the maker render (tol 1 mm); the page 8 front drawing is not to scale in height.',
    'Rear socket sizes are taken from the page 9 vector drawing scaled to the rear render plate (tol about 0.8 mm).',
    'No published fader travel from the maker; 45 mm comes from bonedo (3p) and the drawing.',
    'Pad light-bar colours are the render defaults (they follow the pad mode).',
    'Recharge time conflict (2 h maker, 3 h bonedo) and the Serato compatibility conflict are not resolved.',
    'No PCB, processor or GO+ FCC data in the saved sources.',
]

dossier = {
    'schema_version': '1.1', 'id': 'prime-go-plus', 'generated': datetime.date.today().isoformat(),
    'identity': {'brand': 'Denon DJ', 'model': 'PRIME GO+', 'maker': 'inMusic Brands (Denon DJ)', 'category': 'all-in-one portable standalone DJ system', 'decks': 2, 'mixer_channels': 2,
                 'library_id': 'denon-dj-prime-go-plus', 'status': 'current',
                 'year_released': V(2024, '3p', 'raw/pages/news_magnetic-news.txt', 'available worldwide from 2024-10-17 (line 126)'),
                 'item_no': None,
                 'naming': 'Show as "in the style of a portable 2-deck standalone DJ system"; never as the maker\'s or as affiliated.',
                 'sibling': 'PRIME GO (2020), the original battery-powered version',
                 'variants': [
                     {'name': 'PRIME GO (original, 2020)', 'v': 'black finish instead of gun-metal grey', 'c': 'pub', 'src': FAQ, 'note': 'FAQ line 111: "all new gun metal color scheme"; magneticmag line 77 calls the GO+ silver'},
                     {'name': 'PRIME GO (original, 2020)', 'v': 'has a rear Ethernet (Link) port; the GO+ has none (USB-Ethernet adapters supported)', 'c': 'pub', 'src': SPEC,
                      'note': 'guide p.105 "1 Ethernet port (PRIME GO only)"; FAQ line 111; guide p.22 note'},
                     {'name': 'PRIME GO (original, 2020)', 'v': 'older EQ knobs; the GO+ EQ knobs are "upgraded for better visibility in low light" (white base ring)', 'c': 'pub', 'src': FAQ},
                     {'name': 'PRIME GO (original, 2020)', 'v': 'about 25 % shorter battery life; no secure boot / DRM chip (no Amazon Music)', 'c': 'pub', 'src': FAQ, 'note': 'FAQ lines 111 and 133'},
                     {'name': 'PRIME GO (original, 2020)', 'v': 'legends differ in the drawings: MASTER instead of MAIN, 1 / 2 instead of A / B on the Sweep FX keys, no TALKOVER or SLIP prints', 'c': 'drw',
                      'src': GUIDE + '#page=18', 'note': 'guide p.18 shows the original art; quickstart p.4 the GO+ art'},
                 ]},
    'coordinate_system': {'units': 'mm', 'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ',
                          'front': 'x as on top, z up from the desk', 'rear': 'x in the unit frame; x_rear_view from the viewer\'s left looking at the back; z up from the desk',
                          'left_panel': 'y as on top, z up from the desk', 'right_panel': 'y as on top, z up from the desk',
                          'heights': f'h is height above the top face; the top face is {TOPZ} mm above the desk'},
    'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party (in the saved page text)',
                        'drw': 'measured on the maker\'s to-scale vector drawing (GO+ quickstart v1.1 p.4 top, p.9 rear), scaled so the width is the published 411 mm',
                        'photo': 'measured on a maker render or photo scaled by a published size', 'est': 'estimate', 'mem': 'model memory, not checked'},
    'body': body, 'materials': materials, 'specs': specs, 'io': io,
    'top_panel': {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': prints,
                  'print_source': 'legends and frames re-set as text and shapes from the drawing positions (render for a few); brand_mark zones left blank'},
    'left_panel': left_panel, 'right_panel': right_panel, 'front_panel': front, 'rear_panel': rear,
    'internals': internals, 'models_3d': models_3d, 'reference_files': reference_files, 'reference_links': reference_links, 'gaps': gaps,
}
json.dump(dossier, open(os.path.join(HERE, 'dossier.json'), 'w'), indent=1, ensure_ascii=False)
print('controls', len(controls), 'prints', len(prints), 'front', len(front['controls']), 'rear', len(rear_controls), 'files', len(reference_files), 'links', len(reference_links))
