"""Build omnis-duo/dossier.json from measurements on the manual's vector drawings.
Top: the cover drawing of the operating instructions DRI1882B (p.1, the same vector drawing as p.25 without the callouts),
scaled so its outer outline is the published 500.0 mm wide (k = 500 / 419.545 = 1.191767 mm per pt; origin 48.167, 128.287 pt).
Front / rear: p.27 at the same k (front: x0 50.672 pt, desk 168.651 pt; rear: x_rear_view 0 at 50.675 pt, desk 415.768 pt).
All numbers were read with tools/features.py, tools/near.py, tools/words.py and tools/grid.py.
usage: python3 -I tools/build_dossier.py  (run from the device folder; writes dossier.json)"""
import json, math, os, datetime, collections

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAN = 'raw/manuals/OMNIS_DUO_DRI1882B_manual_EN.pdf'
M1, M25, M27 = MAN + '#page=1', MAN + '#page=25', MAN + '#page=27'
S126, S127 = MAN + '#page=126', MAN + '#page=127'
CGI_TOP = 'raw/photos-official/alphatheta_OMNIS-DUO-CGI-top-3500x2994.webp'
CGI_ANG = 'raw/photos-official/alphatheta_OMNIS-DUO-CGI-angle-3500x2994.webp'
CGI_REAR = 'raw/photos-official/alphatheta_OMNIS-DUO-CGI-rear-3500x2994.webp'
B06 = 'raw/photos-other/bonedo_06_alphatheta_omnis_duo-108248.jpg'
B07 = 'raw/photos-other/bonedo_07_alphatheta_omnis_duo-108287.jpg'
B10 = 'raw/photos-other/bonedo_10_alphatheta_omnis_duo-108260.jpg'
PROD = 'raw/pages/alphatheta_omnis-duo_product-page_specs-expanded.txt'
LAND = 'raw/pages/alphatheta_landing_omnis-duo.txt'
NEWS = 'raw/pages/alphatheta_news_introducing-omnis-duo_2024-01-25.txt'
BON = 'raw/pages/bonedo.de_bonedo.txt'
DDT = 'raw/pages/digitaldjtips.com_ddt_review.txt'
AVL = 'raw/pages/avlgear_omnis-duo_parts-list.txt'

W, D = 500.0, 307.0          # top plate outline (drw = published W x D)
TOP = 57.0                   # top face above the desk (drw, front view)
DX = 326.4                   # right deck = left deck moved right by this (drw; decks are not mirrored)
LEG = '#d9dee6'              # legend colour (maker top render, light grey)
DIM = '#a9b4c2'              # scale dots / ticks

def T(v, c, src=None, note=None):
    d = {'v': v, 'c': c, 'src': src}
    if note: d['note'] = note
    return d

def conf(pos='drw', size='drw', h='drw', tp=0.2, ts=0.2, th=0.5):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}

C = []
def add(id, section, type, name, x, y, src=M1, cf=None, **kw):
    c = {'id': id, 'section': section, 'type': type, 'name': name, 'x': round(x, 2), 'y': round(y, 2)}
    c.update(kw); c['surface'] = 'top'; c['conf'] = cf or conf(); c['src'] = src; C.append(c); return c

PR = []
def ptext(id, cx, cy, text, size=2.8, w=None, c='drw', src=M1, col=LEG, tw=None, **kw):
    if w and tw is None: tw = w
    w = w or max(4.0, len(text) * size * 0.9)
    if tw: kw['text_w_mm'] = round(tw, 2)
    p = {'id': id, 'kind': 'printed_text', 'rect': [round(cx - w / 2, 2), round(cy - size * 0.75, 2), round(cx + w / 2, 2), round(cy + size * 0.75, 2)],
         'text': text, 'text_size': size, 'color': col, 'c': c, 'src': src}
    p.update(kw); PR.append(p); return p
PILL_W = {'TALKOVER': 15.23, 'VALUE': 9.04, 'RELOOP': 11.42, 'BACK': 7.94, 'AUTO': 6.85, 'TAP': 4.59}   # measured legend widths (words.py)
def pill(id, cx, cy, w, d, text, size=2.0, src=M1):
    PR.append({'id': id + '_frame', 'kind': 'printed_frame', 'rect': [round(cx - w / 2, 2), round(cy - d / 2, 2), round(cx + w / 2, 2), round(cy + d / 2, 2)],
               'r': round(d / 2, 2), 'line_mm': 0.35, 'color': LEG, 'c': 'drw', 'src': src, 'note': 'rounded frame round a shifted-function legend'})
    ptext(id, cx, cy, text, size, w=w - 1.6, src=src, tw=PILL_W.get(text))
def dot(id, cx, cy, dia=0.78, col=DIM, c='drw', src=M1):
    r = dia / 2; PR.append({'id': id, 'kind': 'printed_fill', 'rect': [round(cx - r, 3), round(cy - r, 3), round(cx + r, 3), round(cy + r, 3)], 'r': round(r, 3), 'color': col, 'c': c, 'src': src})

# ---- knobs: 13.0 mm knurled base, flat top with a white dot pointer; printed scale of dots at 7.6 mm radius, -120..+120 deg every 30 deg
KN = dict(dia=13.0, top_dia=12.0, h=14.0, shape='round', body_color='#14273d', cap_color='#1b3048', legend_mm=2.8)
def knob(id, section, name, x, y, label, kind='level', **kw):
    top = 8.93 if kind == 'level' else 10.93
    c = add(id, section, 'knob', name, x, y, style='knob_knurled_dot_no_pointer', top_face_dia=top, label=label,
            pointer={'kind': 'dot', 'dia': 1.1, 'r_mm': round(top / 2 - 1.0, 2), 'color': '#f2f4f7', 'c': 'photo', 'src': CGI_TOP},
            angle_deg=0, angle_note='pointer at 12 o\'clock as in the maker top render (the drawing shows level knobs at minimum)',
            scale_marks={'dots': 0 if kind == 'color' else (8 if kind == 'eq' else 9), 'from_deg': -120, 'to_deg': 120, 'step_deg': 30, 'r_mm': 7.6, 'dot_dia': 0.78,
                         'centre_tick': kind == 'eq', 'drawn_as': 'prints (panels_and_prints, id ...scale_dot_N)'},
            cf=conf(h='drw', th=0.4), **KN, **kw)
    if kind != 'color':
        for k, a in enumerate(range(-120, 121, 30)):
            if kind == 'eq' and a == 0: continue
            t = math.radians(a); dot(f'{id}.scale_dot_{k}', x + 7.6 * math.sin(t), y - 7.6 * math.cos(t))
        if kind == 'eq':
            PR.append({'id': f'{id}.centre_tick', 'kind': 'printed_line', 'rect': [round(x - 0.2, 2), round(y - 8.25, 2), round(x + 0.2, 2), round(y - 6.9, 2)],
                       'color': DIM, 'c': 'drw', 'src': M1, 'note': 'centre mark at 12 o\'clock (0.39 mm line in the drawing)'})
    return c
def gap_for(c, label_y):
    half = (c.get('skirt_dia') or c.get('ring_outer_dia') or c.get('dia') or c.get('d')) / 2
    c['label_gap_mm'] = round(c['y'] - half - label_y, 2)

# ---- round keys: navy caps in a dark ring, white legend or icon
def rkey(id, section, name, x, y, dia, top, hole, h=0.5, hc='drw', **kw):
    kw.setdefault('style', 'round_navy_cap')
    return add(id, section, 'button', name, x, y, dia=dia, top_dia=top, hole_dia=hole, h=h, shape='round', cap_color='#1b3048',
               cf=conf(size='drw', h=hc, th=0.3 if hc == 'drw' else 0.8), **kw)

# ================================================================== MIC section (manual p.94)
for k, x in enumerate([26.01, 56.00]):
    c = knob(f'mic.mic_{k + 1}', 'mic', f'MIC {k + 1} knob (level)', x, 34.99, f'MIC {k + 1}', manual_ref='p.94 MIC 1', function=f'MIC {k + 1} input level')
    gap_for(c, 23.49)
rkey('mic.on', 'mic', 'ON button (mic on / TALKOVER)', 41.0, 62.0, 9.02, 8.47, 10.1, cap_text='ON', light='#ffffff',
     manual_ref='p.94 MIC 2', function='lit: mic on; press with SHIFT: talkover (blinks)', shift_fn='TALKOVER')
pill('mic.talkover', 41.26, 71.32, 18.7, 3.7, 'TALKOVER')

# ================================================================== Bluetooth input section (manual p.116)
ptext('bt.header', 113.23, 23.76, 'BLUETOOTH', w=23.72)
rkey('bt.pairing', 'bluetooth', 'Bluetooth -PAIRING button', 79.55, 45.0, 9.02, 8.47, 10.1, cap_icon='bluetooth', light='#3d8bff',
     icon_note='Bluetooth rune, lit blue in the maker render; drawn by model/extra.js', manual_ref='p.116 1', function='hold: pair with a Bluetooth device')
rkey('bt.headphones', 'bluetooth', 'Bluetooth headphones button', 94.05, 45.0, 9.02, 8.47, 10.1, cap_icon='headphones', manual_ref='p.116 2',
     function='send the Bluetooth sound to the headphones')
rkey('bt.rev', 'bluetooth', 'Bluetooth REV (previous) button', 116.01, 45.16, 9.0, 8.5, 10.45, cap_icon='skip_back', manual_ref='p.116 4', function='fast rewind / previous track')
rkey('bt.play_pause', 'bluetooth', 'Bluetooth PLAY/PAUSE button', 131.58, 45.02, 11.2, 10.61, 13.24, cap_icon='play_pause', manual_ref='p.116 3', function='play or pause the Bluetooth sound')
rkey('bt.fwd', 'bluetooth', 'Bluetooth FWD (next) button', 147.42, 45.16, 9.0, 8.5, 10.45, cap_icon='skip_fwd', manual_ref='p.116 4', function='fast forward / next track')
ptext('bt.pairing_text', 80.39, 35.39, '–PAIRING', 1.55, w=8.53)
ptext('bt.rev_text', 117.08, 35.41, '–REV', 1.55, w=4.25)
ptext('bt.fwd_text', 148.69, 35.41, '–FWD', 1.55, w=4.75)

# ================================================================== beat sections (manual p.74): BEAT JUMP keys and BEAT LOOP knob, left and right
for side, ox in [('left', 0.0), ('right', 326.33)]:
    s = f'beat_{side}'
    for k, (nm, x, ic) in enumerate([('◄', 76.75, 'arrow_left'), ('►', 96.85, 'arrow_right')]):
        add(f'{s}.beat_jump_{"back" if k == 0 else "fwd"}', s, 'button', f'BEAT JUMP {nm} button ({side} deck)', x + ox, 70.8, w=14.2, d=8.46, h=0.5,
            shape='d_key', round_end='left' if k == 0 else 'right', hole={'w': 15.7, 'd': 10.1}, corner_r=0.5, style='d_key_navy', cap_icon=ic, cap_color='#1b3048',
            notes='key with one fully round outer end (hole R 5.05, face R 4.23) and r 0.5 inner corners; drawn by model/extra.js',
            manual_ref='p.74 1', function='jump back / forward by the set number of beats', shift_fn='VALUE (set the number of beats)', cf=conf(h='est', th=0.8))
    ptext(f'{s}.beat_jump_text', 86.87 + ox, 60.93, 'BEAT JUMP', w=19.78)
    pill(f'{s}.value', 86.8 + ox, 80.12, 12.7, 3.7, 'VALUE')
    c = add(f'{s}.beat_loop', s, 'encoder', f'BEAT LOOP knob ({side} deck)', 131.78 + ox, 70.67, dia=13.0, top_dia=11.39, h=14.0, shape='round', style='encoder_knurled_navy',
            body_color='#14273d', label='BEAT LOOP', legend_mm=2.6, manual_ref='p.74 2', function='turn: number of loop beats; press: loop on / off', shift_fn='RELOOP',
            cf=conf(h='est', th=1.5))
    gap_for(c, 60.9)
    pill(f'{s}.reloop', 131.9 + ox, 81.54, 15.2, 3.7, 'RELOOP')

# ================================================================== browse section (manual p.43) and master / booth / power
c = add('browse.rotary_selector', 'browse', 'encoder', 'Rotary selector (BROWSE, push)', 359.53, 34.87, dia=13.0, top_dia=11.39, h=14.0, shape='round', style='encoder_knurled_navy',
        body_color='#14273d', label='BROWSE', legend_mm=2.8, manual_ref='p.43 1', function='turn: scroll; press: enter', shift_fn='BACK', cf=conf(h='est', th=1.5))
gap_for(c, 23.49)
pill('browse.back', 359.65, 45.74, 11.7, 3.7, 'BACK')
ptext('browse.load_text', 360.14, 53.68, 'LOAD', 2.6, w=9.27)
for k, x in enumerate([352.22, 366.73]):
    rkey(f'browse.load_{k + 1}', 'browse', f'LOAD {k + 1} button', x, 62.16, 9.0, 8.5, 10.45, cap_text=str(k + 1), manual_ref='p.43 2', function=f'load the selected track to deck {k + 1}')
c = knob('master.booth_level', 'master', 'BOOTH LEVEL knob', 409.99, 34.99, 'BOOTH', manual_ref='p.93', function='booth output level'); gap_for(c, 23.49)
c = knob('master.master_level', 'master', 'MASTER LEVEL knob', 445.03, 34.99, 'MASTER', manual_ref='p.87 7', function='master output level'); gap_for(c, 23.49)
rkey('power.button', 'power', 'Power button', 474.0, 35.0, 15.52, 15.02, 16.0, cap_icon='power', style='round_navy_cap_ring', ring={'inner_dia': 18.0, 'outer_dia': 19.6},
     manual_ref='p.25 1', function='hold: on; press: off; blinks red when the battery is too low', h=0.8, hc='est')
PR.append({'id': 'power.outer_ring', 'kind': 'recess_ring', 'centre': [474.0, 35.0], 'r0': 8.98, 'r1': 9.8, 'color': '#0a1422', 'c': 'drw', 'src': M1, 'note': 'outer groove 18.0..19.6 mm round the power key'})
add('power.charge_led', 'power', 'led_meter', 'Battery charging indicator', 474.0, 20.2, dia=2.6, style='indicator', ring_outer_dia=3.2,
    leds={'count': 1, 'pitch': 1, 'dia': 2.6, 'colors': ['#ff8a3d'], 'lit': 0}, light='#ff8a3d', light_note='colour not stated by the maker; shown unlit (est)',
    manual_ref='p.25 2', function='lit while charging, off when charged', cf=conf(h='est', th=0.3))

# ================================================================== screen (manual p.29)
add('screen.display', 'screen', 'display', '7-inch capacitive touch screen', 250.2, 60.2, w=176.62, d=111.79, h=0.6, style='lcd_touch_flush',
    screen={'x': 250.0, 'y': 60.07, 'w': 153.66, 'd': 88.56}, accent='#2f8cff', diagonal_in=T(7, 'pub', LAND, '"7-inch capacitive touchscreen"'),
    touch=T('capacitive', 'pub', LAND), active_diag_drw_in=round(math.hypot(153.66, 88.56) / 25.4, 2),
    notes='black glass x 161.88..338.51, y 4.3..116.09; active area x 173.17..326.83, y 15.79..104.35 (153.66 x 88.56 mm = 6.98 in). The glass sits in a separate inset '
          'module (x 159.04..340.96, rear edge to y 118.63, r 3.15) framed by a groove; flush or nearly so (maker renders).',
    manual_ref='p.26 6 (page 29)', function='touch screen: browse, waveforms, settings', cf=conf(h='est', th=0.5))

# ================================================================== decks (manual p.55, jog p.62)
def deck(n):
    s = f'deck_{"left" if n == 1 else "right"}'; ox = 0 if n == 1 else DX; side = 'left' if n == 1 else 'right'
    def a(id, name, x, y, **kw): return add(f'{s}.{id}', s, kw.pop('type', 'button'), name, x + ox, y, **kw)
    a('jog', f'Jog wheel ({side})', 86.78 - (0 if n == 1 else 0.06), 155.80, type='jog', dia=134.52, top_dia=113.6, h=14.0, style='jog_cone_knurled_led_ring',
      panel_ring_dia=138.04, base_ring_dia=136.61, knurl_band={'outer_dia': 134.52, 'inner_dia': 112.47, 'pattern': 'diamond knurl, convex', 'c': 'photo', 'src': CGI_ANG},
      led_ring={'inner_dia': 44.6, 'outer_dia': 47.0, 'color': '#1f78d1', 'c': 'photo', 'src': CGI_ANG, 'note': 'lit ring on the touch top (maker render #1468a9 core)'},
      rim_color='#162a41', top_color='#1d3249', top_finish='satin', touch_top=T('sensor in the top of the jog (touch)', 'pub', MAN + '#page=26'),
      heights={'base_ring_z': 57.5, 'band_bottom_z': 58.7, 'top_z': 71.0, 'c': 'drw', 'src': M27},
      band_profile=[T('slightly convex cone from about 134.5 at the base to the 113.6 top disc, about 12 mm tall', 'photo', 'raw/photos-other/bonedo_09_alphatheta_omnis_duo-108317.jpg', 'also bonedo_08 and the maker 3/4 render; the model follows this'),
                    T('outer lines 134.4 at z 58.7 to 131.6 at z 71.0 (near-vertical)', 'drw', M27, 'how the front view reads; conflicts with the photos, recorded side by side')],
      manual_ref='p.26 10 (page 62)', function='pitch bend, scratch (vinyl mode), frame search', cf=conf(h='drw', ts=0.3, th=0.4))
    a('shift', f'SHIFT button ({side})', 26.0, 227.82, w=18.04, d=7.6, h=0.5, shape='pill', corner_r=3.8, hole={'w': 20.4, 'd': 9.62}, style='pill_navy_framed',
      cap_text='SHIFT', inner_frame={'w': 15.44, 'd': 5.48, 'color': '#aeb8c6'}, cap_color='#1b3048', manual_ref='p.55 1', function='hold for the second function of other keys',
      cf=conf(h='est', th=0.8))
    a('cue', f'CUE button ({side})', 26.0, 254.9, dia=22.02, top_dia=21.4, hole_dia=23.1, h=0.5, shape='round', style='round_navy_cap', cap_text='CUE', cap_icon='cue_return',
      cap_color='#1b3048', manual_ref='p.55 2 (page 64)', function='cue', cf=conf(h='drw', th=0.3))
    a('play', f'PLAY/PAUSE button ({side})', 26.0, 282.9, dia=22.02, top_dia=21.4, hole_dia=23.1, h=0.5, shape='round', style='round_navy_cap', cap_icon='play_pause',
      cap_color='#1b3048', manual_ref='p.55 3', function='play / pause', cf=conf(h='drw', th=0.3))
    for r, yy in enumerate([257.8, 280.0]):
        for k, xx in enumerate([53.5, 75.7, 97.9, 120.1]):
            L = 'ABCDEFGH'[r * 4 + k]
            a(f'pad_{L.lower()}', f'Hot Cue {L} pad ({side})', xx, yy, type='performance_pad', w=17.2, d=17.2, h=2.0, corner_r=1.0, hole={'w': 18.8, 'd': 18.8},
              style='pad_unlit_navy_letter', cap_color='#21354d', pad_letter={'text': L, 'corner': 'top-left', 'size_mm': 2.8, 'offset_mm': [2.7, 2.5], 'color': '#e9edf2', 'c': 'photo', 'src': CGI_TOP},
              manual_ref='p.55 4 (page 72)', function=f'hot cue {L}', cf=conf(h='drw', th=0.3))
    px = 147.6 if n == 1 else 473.99
    a('tempo', f'TEMPO slider ({side})', px - ox, 257.8, type='fader', slot={'x': px, 'y0': 224.3, 'y1': 291.3, 'w': 3.0}, travel_mm=T(60.0, 'drw', M1, 'printed scale 60.0 mm; bonedo: "6 cm langer Pitchfader" (3p)'),
      orientation='vertical', style='pitch', cap={'w': 17.93, 'd': 8.0, 'h': 14.0, 'top_w': 17.2, 'color': '#1b3048', 'line_color': '#c9ced6', 'shape': 'flat'},
      scale={'ticks': 7, 'y0': 227.83, 'y1': 287.83, 'drawn_as': 'printed_lines'}, h=14.0, manual_ref='p.55 5 (page 57)', function='playback speed (tempo)',
      cf=conf(h='drw', th=0.4))
for n in (1, 2): deck(n)
for s, jx in [('deck_left', 86.78), ('deck_right', 413.12)]:
    PR.append({'id': f'{s}.jog_gap', 'kind': 'recess_ring', 'centre': [jx, 155.8], 'r0': 67.26, 'r1': 69.02, 'color': '#0a1524', 'c': 'drw', 'src': M1,
               'note': 'dark gap between the rotating jog (134.52) and the panel ring (138.04)'})
for side, px in [('left', 147.6), ('right', 473.99)]:
    s = f'deck_{side}'
    PR.append({'id': f'{s}.tempo_ticks', 'kind': 'printed_lines', 'x': [round(px - 9.93, 2), round(px + 10.32, 2)], 'y_list': [227.83, 238.17, 248.0, 257.83, 268.17, 278.0, 287.83],
               'line_mm': 0.25, 'color': DIM, 'c': 'drw', 'src': M1, 'note': '7 full-width scale lines across the slot'})
    ptext(f'{s}.tempo_minus', px - 12.81, 227.88, '–', 2.4, w=2.5, tw=False)
    ptext(f'{s}.tempo_plus', px - 12.81, 287.88, '+', 2.4, w=2.5, tw=False)
    dot(f'{s}.tempo_centre_dot', px - 12.81, 257.88, 0.9, LEG)

# ================================================================== mixer (manual p.87-88), headphones (p.91), beat FX (p.100)
for ch, x, xe in [(1, 194.31, 230.12), (2, 305.65, 269.98)]:
    c = knob(f'mixer.trim_{ch}', 'mixer', f'TRIM knob CH{ch}', x, 132.98, 'TRIM', manual_ref='p.87 2', function=f'CH{ch} input gain'); gap_for(c, 121.97)
    for band, yy, ly in [('hi', 133.09, 121.97), ('mid', 159.50, 148.48), ('low', 186.06, 174.94)]:
        c = knob(f'mixer.eq_{band}_{ch}', 'mixer', f'EQ/ISO {band.upper()} knob CH{ch}', xe, yy, band.upper(), kind='eq', manual_ref='p.87 4',
                 function=f'CH{ch} {band.upper()} EQ, -26 to +6 dB (EQ) or -∞ to +6 dB (ISO)'); gap_for(c, ly)
    c = knob(f'mixer.color_{ch}', 'mixer', f'COLOR knob CH{ch}', x if ch == 1 else 305.65, 159.50, 'COLOR', kind='color', manual_ref='p.87 3 (page 96)',
             function=f'CH{ch} Sound Color FX amount'); gap_for(c, 148.47)
    c['legend_mm'] = 2.9
# COLOR arcs: two tapering arcs (thick at the lower ends, thin at the top), outer radius 8.9 mm
for ch, cx in [(1, 194.30), (2, 305.65)]:
    for k, (a0, a1, lw, r) in enumerate([(124, 170, 1.2, 8.3), (170, 220, 0.85, 8.47), (220, 264, 0.5, 8.65)]):
        PR.append({'id': f'mixer.color_{ch}.arc_l{k}', 'kind': 'printed_arc', 'centre': [cx, 159.5], 'r': r, 'from_deg': a0, 'to_deg': a1, 'line_mm': lw, 'color': '#9aa6b5', 'c': 'drw', 'src': M1})
        PR.append({'id': f'mixer.color_{ch}.arc_r{k}', 'kind': 'printed_arc', 'centre': [cx, 159.5], 'r': r, 'from_deg': 180 - a1, 'to_deg': 180 - a0, 'line_mm': lw, 'color': '#9aa6b5', 'c': 'drw', 'src': M1})
add('mixer.level_meter', 'mixer', 'led_meter', 'Channel level indicators CH1 / CH2', 250.0, 159.5, w=12.2, d=42.2, style='round_leds',
    leds={'count': 7, 'pitch': 6.5, 'y0': 140.0, 'columns': [245.5, 254.5], 'dia': 3.2, 'colors': ['#ff705f', '#ffc536', '#ffc536', '#ffc536', '#f7f7fc', '#f7f7fc', '#f7f7fc'],
          'lit': 7, 'colors_src': CGI_TOP, 'lit_note': 'all lit as in the maker render'}, manual_ref='p.87 1', function='channel levels', cf=conf(h='est', th=0.3))
for ch, x in [(1, 230.01), (2, 269.99)]:
    add(f'mixer.ch{ch}_fader', 'mixer', 'fader', f'Channel fader CH{ch}', x, 256.02, slot={'x': x, 'y0': 209.05, 'y1': 259.0, 'w': 3.0}, orientation='vertical',
        travel_mm=T(44.0, 'drw', M1, 'scale 212.02..256.02'), cap={'w': 17.93, 'd': 8.0, 'h': 14.0, 'top_w': 17.2, 'color': '#1b3048', 'line_color': '#c9ced6', 'shape': 'flat'},
        h=14.0, style='channel', position='bottom (closed), as drawn', manual_ref='p.88 6', function=f'CH{ch} level', cf=conf(h='drw', th=0.4))
    PR.append({'id': f'mixer.ch{ch}_fader_ticks', 'kind': 'printed_lines', 'x': [round(x - 10.125, 2), round(x + 10.125, 2)], 'y_list': [212.02, 223.02, 234.02, 245.02, 256.02],
               'line_mm': 0.25, 'color': DIM, 'c': 'drw', 'src': M1})
add('mixer.crossfader', 'mixer', 'fader', 'Crossfader', 228.0, 281.51, slot={'x0': 222.4, 'x1': 277.6, 'y': 281.51, 'w': 3.0}, orientation='horizontal',
    travel_mm=T(44.0, 'drw', M1, 'scale 228.0..272.0'), cap={'w': 8.0, 'd': 17.93, 'h': 14.0, 'color': '#1b3048', 'line_color': '#c9ced6', 'shape': 'flat'},
    h=14.0, style='cross', position='left end, as drawn', manual_ref='p.88 5', function='crossfade CH1 / CH2', cf=conf(h='drw', th=0.4))
PR.append({'id': 'mixer.crossfader_ticks', 'kind': 'printed_lines', 'x': [228.0, 239.49, 249.99, 260.49, 272.0], 'y': [271.38, 291.63], 'line_mm': 0.25, 'color': DIM, 'c': 'drw', 'src': M1})
# headphones (p.91)
ptext('headphones.header', 194.36, 179.94, 'HEADPHONES', w=26.95)
for k, x in enumerate([187.05, 201.55]):
    rkey(f'headphones.cue_{k + 1}', 'headphones', f'HEADPHONES {k + 1} button', x, 190.5, 9.02, 8.47, 10.1, cap_text=str(k + 1), light='#ffffff',
         manual_ref='p.91 1', function=f'send channel {k + 1} to the headphones (cue)')
c = knob('headphones.cue_master', 'headphones', 'CUE/MASTER knob', 194.31, 220.74, 'CUE/MASTER', manual_ref='p.91 2', function='headphone balance between cue and master')
gap_for(c, 210.03); c['legend_mm'] = 2.35
c = knob('headphones.level', 'headphones', 'Headphones LEVEL knob', 194.31, 247.27, 'LEVEL', manual_ref='p.91 3', function='headphone level'); gap_for(c, 236.23)
# beat FX (p.100)
ptext('beat_fx.header', 305.85, 179.97, 'BEAT FX', w=15.65)
for k, (x, ic, sh) in enumerate([(298.22, 'arrow_left', 'AUTO'), (312.72, 'arrow_right', 'TAP')]):
    rkey(f'beat_fx.beat_{"left" if k == 0 else "right"}', 'beat_fx', f'BEAT {"◄" if k == 0 else "►"} button', x, 190.64, 9.0, 8.5, 10.45, cap_icon=ic, shift_fn=sh,
         manual_ref='p.100 1', function='halve / double the beat fraction of the effect')
pill('beat_fx.auto', 298.45, 199.57, 10.2, 3.2, 'AUTO', 1.8)
pill('beat_fx.tap', 312.95, 199.57, 10.2, 3.2, 'TAP', 1.8)
c = knob('beat_fx.level_depth', 'beat_fx', 'Beat FX LEVEL/DEPTH knob', 305.65, 220.79, 'LEVEL/DEPTH', kind='eq', manual_ref='p.100 2', function='effect level / depth')
gap_for(c, 210.01); c['legend_mm'] = 2.35
c = rkey('beat_fx.on_off', 'beat_fx', 'Beat FX ON/OFF button', 305.7, 247.25, 12.52, 11.97, 13.6, cap_icon='dot', light='#ffffff', label='ON/OFF', legend_mm=2.8,
         manual_ref='p.100 3', function='effect on / off (blinks while on)')
c['label_gap_mm'] = round(247.25 - 12.52 / 2 - 236.36, 2)

# measured legend widths on the drawing (tools/words.py), used to print the legends at their true width
LABEL_W = {'MIC 1': 9.87, 'MIC 2': 10.43, 'BROWSE': 16.84, 'BOOTH': 13.35, 'MASTER': 15.88, 'BEAT LOOP': 19.44, 'TRIM': 9.52, 'HI': 3.49, 'COLOR': 13.56,
           'MID': 7.12, 'LOW': 8.54, 'CUE/MASTER': 22.35, 'LEVEL': 11.74, 'LEVEL/DEPTH': 22.08, 'ON/OFF': 15.5}
for c in C:
    if c.get('label') in LABEL_W: c['label_w_mm'] = LABEL_W[c['label']]
# ---- printed layer
PR.append({'id': 'top.edge_line', 'kind': 'printed_frame', 'rect': [3.38, 3.38, 496.62, 303.62], 'r': 6.8, 'line_mm': 0.45, 'color': '#12233a', 'c': 'drw', 'src': M1,
           'note': 'inner edge of the rounded top-plate rim (drawing lines at 2.97 and 3.8 mm inside the outline)'})
PR += [{'id': 'brand.top_logo', 'kind': 'brand_mark', 'rect': [18.0, 10.3, 60.3, 15.7], 'note': 'model name logo at the rear-left: not drawn', 'c': 'drw', 'src': M1}]
WELLS = []

# ------------------------------------------------------------------ faces
def fc(id, name, x, z, **kw):
    c = {'id': 'front.' + id, 'name': name, 'type': kw.pop('type', 'socket'), 'x': x, 'z': z}; c.update(kw); c['surface'] = 'front'
    c.setdefault('conf', {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.3, 'size': 0.3}}); c['src'] = M27; c['print_label'] = False; return c
FRONT = {'size_mm': [W, TOP], 'controls': [
    fc('phones_quarter', 'PHONES 1/4 in stereo jack', 44.0, 29.5, dia=11.19, opening_dia=5.2, style='jack_6_35_gold', protrude=0.3, manual_ref='p.27 front 1',
       note='flat round flange with a gold-coloured insert (photo bonedo_07)'),
    fc('phones_mini', 'PHONES 3.5 mm stereo mini jack', 68.8, 30.0, dia=7.3, style='jack_3_5', protrude=0.3, manual_ref='p.27 front 1')],
    'prints': [], 'note': 'Plain front face; no printed legends seen on the drawing or the photos. The face is z 2..53.7 under the 3.3 mm top-plate lip.'}

def rear(id, name, xr, z, **kw):
    c = {'id': 'rear.' + id, 'name': name, 'type': kw.pop('type', 'socket'), 'x': round(W - xr, 2), 'x_rear_view': xr, 'z': z}
    c.update(kw); c['surface'] = 'rear'; c.setdefault('conf', {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.3, 'size': 0.4}}); c['src'] = M27; c['print_label'] = False; return c
RC = [rear('usb_c_power', 'USB-C port (power input, USB PD 45 W)', 60.0, 24.72, w=8.7, hgt=2.7, housing={'w': 15.0, 'hgt': 10.6}, style='usb_c', cable_hook=T('loop below the port to z 14.8 (cable retainer)', 'drw', M27),
           manual_ref='p.27 rear 1', function='power from the supplied 45 W AC adapter'),
      rear('sd_slot', 'SD memory card slot', 94.44, 24.9, w=24.16, hgt=2.3, bezel={'w': 28.0, 'hgt': 5.8}, notch_dia=11.86, style='sd', manual_ref='p.27 rear 2'),
      rear('usb_a', 'USB-A port (USB storage, 5 V / 1 A)', 135.0, 22.17, w=16.22, hgt=8.63, opening={'w': 12.6, 'hgt': 5.1}, style='usb_a', manual_ref='p.27 rear 3'),
      rear('usb_c_pc', 'USB-C port (to PC / Mac)', 166.5, 24.72, w=8.7, hgt=2.7, style='usb_c', manual_ref='p.28 rear 4'),
      rear('kensington', 'Kensington security slot', 254.9, 21.8, w=7.1, hgt=3.1, style='kensington', manual_ref='p.28 rear 5'),
      rear('master1_r', 'MASTER 1 R (XLR male, balanced)', 300.64, 31.17, dia=22.0, insert_dia=15.0, style='xlr_male', manual_ref='p.28 rear 6'),
      rear('master1_l', 'MASTER 1 L (XLR male, balanced)', 326.60, 31.17, dia=22.0, insert_dia=15.0, style='xlr_male', manual_ref='p.28 rear 6'),
      rear('master2_r', 'BOOTH / MASTER 2 R (RCA)', 358.60, 25.21, dia=11.0, style='rca_red', manual_ref='p.28 rear 7'),
      rear('master2_l', 'BOOTH / MASTER 2 L (RCA)', 372.64, 25.21, dia=11.0, style='rca_white', manual_ref='p.28 rear 7'),
      rear('mic2', 'MIC 2 input (XLR / 1/4 in TRS combo, balanced)', 401.59, 33.70, dia=23.8, style='combo', manual_ref='p.28 rear 8'),
      rear('mic2_att', 'MIC 2 ATT knob', 425.53, 25.16, type='knob', dia=8.0, protrude=3.5, protrude_src=T(3.5, 'drw', M1, 'stands about 3.5 mm out of the rear face in the top view'), style='knob_pointer',
           scale_labels=['-∞', '0'], manual_ref='p.28 rear 9', function='MIC 2 input attenuator'),
      rear('mic1', 'MIC 1 input (1/4 in TRS jack, balanced)', 446.0, 25.2, dia=13.2, hole_dia=5.9, ring_dia=8.0, style='jack_6_35', manual_ref='p.28 rear 10', note='hex nut 13.2 mm across'),
      rear('mic1_att', 'MIC 1 ATT knob', 461.01, 25.17, type='knob', dia=8.0, protrude=3.5, protrude_src=T(3.5, 'drw', M1), style='knob_pointer', scale_labels=['-∞', '0'],
           manual_ref='p.28 rear 9', function='MIC 1 input attenuator')]
def rp(text, xr, z, size=1.9, c='drw', **kw):
    p = {'kind': 'printed_text', 'text': text, 'x': round(W - xr, 2), 'x_rear_view': xr, 'z': z, 'size': size, 'c': c, 'src': M27}; p.update(kw); return p
REAR_PRINTS = [rp('SOURCE', 131.0, 48.9, 2.2), {'kind': 'printed_line', 'id': 'rear.source_line_l', 'rect_xz_rear_view': [79.1, 48.75, 118.8, 49.05], 'c': 'drw', 'src': M27},
               {'kind': 'printed_line', 'id': 'rear.source_line_r', 'rect_xz_rear_view': [143.2, 48.75, 182.9, 49.05], 'c': 'drw', 'src': M27},
               rp('SD', 94.44, 39.9), rp('USB', 135.0, 39.9), rp('5V ⎓ 1A', 135.0, 15.7, 1.5), rp('MASTER 1', 313.62, 48.9, 2.0),
               rp('R', 300.64, 45.0, 1.7, 'est'), rp('L', 326.60, 45.0, 1.7, 'est'), rp('1 GND  2 HOT  3 COLD', 320.6, 17.4, 1.3, 'est'),
               rp('BOOTH / MASTER 2', 365.6, 40.5, 1.6, 'est'), rp('R', 358.6, 33.0, 1.5, 'est'), rp('L', 372.64, 33.0, 1.5, 'est'),
               rp('MIC 2', 413.5, 48.9, 2.0, 'est'), rp('BALANCED', 401.59, 18.0, 1.3, 'est'), rp('MIC 1', 453.5, 48.9, 2.0, 'est'), rp('BALANCED', 446.0, 16.5, 1.3, 'est'),
               rp('ATT', 425.53, 32.5, 1.4, 'est'), rp('ATT', 461.01, 32.5, 1.4, 'est'),
               {'kind': 'icon_area', 'id': 'rear.icons', 'note': 'plug icon above the USB-C power port (z 34.5), laptop icon above the PC port (z 34), lock icon under the Kensington slot (z 16.5): not drawn (no face icons in the engine)', 'c': 'drw', 'src': M27},
               {'kind': 'brand_mark', 'id': 'rear.logo', 'rect_xz_rear_view': [10.0, 22.0, 45.0, 43.0], 'note': 'maker logo at the left of the rear face: not drawn', 'c': 'drw', 'src': M27}]
LEFT = {'size_mm': [D, TOP], 'controls': [], 'prints': [], 'note': 'no I/O on the left end (photos bonedo_13, bonedo_14); no side drawing exists'}
RIGHT = {'size_mm': [D, TOP], 'controls': [], 'prints': [], 'note': 'no I/O on the right end (maker renders); no side drawing exists'}

# ------------------------------------------------------------------ body
FEET = [{'x': 40.0, 'y': 31.0}, {'x': 460.0, 'y': 31.0}, {'x': 40.0, 'y': 271.0}, {'x': 460.0, 'y': 271.0}, {'x': 250.0, 'y': 152.3}]
body = {
  'published': {'width_mm': T(500, 'pub', PROD), 'depth_mm': T(307, 'pub', PROD), 'height_mm': T(71, 'pub', PROD, '"Maximum Dimensions (W × D × H) 500 × 307 × 71 mm"; also manual p.126'),
                'weight_kg': T(4.6, 'pub', PROD),
                'third_party': [T('50 × 30,7 × 7,1 cm, 4,6 kg', '3p', BON)],
                'conflicts': ['None on size or weight: maker page, manual and bonedo agree (500 x 307 x 71 mm, 4.6 kg).',
                              'A body of 498 x 57 x 306 mm (without knobs) appeared only in a search snippet, not in any saved page; the drawing gives 498.0 wide below the lip and 57.0 to the top face, so those are drw here.']},
  'measured': {
    'top_face_width_mm': T(500.0, 'drw', M1, 'outer outline 419.545 x 257.602 pt = 500.0 x 307.0 mm at k = 1.191767'),
    'top_face_depth_mm': T(307.0, 'drw', M1),
    'top_face_above_desk_mm': T(TOP, 'drw', M27, 'front view'),
    'top_plate_lip_mm': {'z0': 53.7, 'z1': 57.0, 'c': 'drw', 'src': M27, 'note': 'top plate 3.3 mm thick at full 500 x 307 size; a small step at z 53.2 under it'},
    'wall_draft_mm': {'at_z': [53.7, 14.0, 2.0], 'inset': [0.25, 1.0, 3.0], 'c': 'drw', 'src': M27,
                      'note': 'walls 1.0 mm inside the lip (498.0 wide); the ends round off into the bottom with R about 12 (x 1->13, z 2->14, front and rear views); '
                              'the front and rear walls only with a small radius (about 3 mm, photo bonedo_07). The engine loft takes one inset for all sides, so model/extra.js draws the shell.'},
    'body_width_below_lip_mm': T(498.0, 'drw', M27, '417.868 pt'),
    'body_depth_below_lip_mm': T(305.0, 'est', M1, 'assumes the same 1.0 mm step as at the ends'),
    'bottom_z_mm': T(2.0, 'drw', M27, 'underside of the shell, on 2.0 mm feet'),
    'end_bottom_radius_mm': T(12.0, 'drw', M27),
    'plan_corner_radius_mm': T(10.2, 'drw', M1),
    'top_edge_bands_mm': T([2.97, 3.8], 'drw', M1, 'two lines inside the outline: the rounded edge of the top plate'),
    'tallest_part_above_desk_mm': T(71.03, 'drw', M27, 'jog top, knob tops and fader caps; published height 71'),
    'scale_checks': [
      'Width: outer outline 419.545 pt -> 500.0 mm with k = 1.191767; depth 257.602 pt -> 307.0 mm = published 307 (0.0 %).',
      'Height: front view (same k) desk to the jog, knob and fader tops = 71.03 mm vs published 71 (+0.04 %).',
      'Tempo scale: 7 lines over 60.0 mm vs bonedo "6 cm langer Pitchfader" (0.0 %).',
      'Screen active area 153.66 x 88.56 mm = 6.98 in diagonal vs published 7 inch (-0.3 %).',
      'Front-view lip is also 419.545 pt wide, so the front and rear views share the top view scale.',
      'Maker top render (3500 x 2994): outline corners fitted with a homography; controls land within about 1 mm (verification/).']},
  'silhouette_top': {'shape': 'rounded rectangle', 'corner_radius_mm': T(10.2, 'drw', M1),
                     'outline_mm': [[0, 0], [W, 0], [W, D], [0, D]],
                     'extras': 'rear ATT knobs stand about 3.5 mm behind the rear edge, the MIC 1 jack nut and the RCA jacks about 2 mm, the combo jack about 1.5 mm'},
  'modules': [
    {'id': 'left_plate', 'rect': [0, 0, 159.04, D], 'note': 'one top plate; the screen module is a separate inset piece'},
    {'id': 'screen_module', 'rect': [159.04, 0, 340.96, 118.63], 'r': 3.15, 'note': 'inset screen module framed by a groove (drw lines x 159.04/160.84, 339.17/340.96, y 116.08..118.63)'},
    {'id': 'right_plate', 'rect': [340.96, 0, W, D]}],
  'seams': [{'x': 159.94, 'y0': 0.0, 'y1': 117.73, 'width_mm': 1.6, 'c': 'drw', 'src': M1, 'note': 'groove left of the screen module'},
            {'x': 340.06, 'y0': 0.0, 'y1': 117.73, 'width_mm': 1.6, 'c': 'drw', 'src': M1},
            {'y': 117.73, 'x0': 159.14, 'x1': 340.86, 'width_mm': 1.6, 'c': 'drw', 'src': M1, 'note': 'groove under the screen module'}],
  'end_caps': None,
  'front_fascia': {'print': 'plain; PHONES jacks at the left', 'controls': ['front.phones_quarter', 'front.phones_mini']},
  'feet': {'count': T(5, 'photo', B10, 'four corner feet and one centre foot; the parts list has foot DEC4134'), 'shape': 'round rubber feet',
           'diameter_mm': T(20.0, 'drw', M27, 'front view: 20 mm wide; underside photo about 20-23'), 'height_mm': T(2.0, 'drw', M27),
           'centres_mm': FEET, 'conf': {'pos': 'photo', 'tol_mm': {'pos': 3.0}, 'note': 'x of the corner feet from the front view (40 / 460, drw); y and the centre foot from the underside photo '
                                                                                   'rectified to 500 x 307 (photo); which edge of the photo is the rear is assumed (the layout is almost symmetric)'},
           'src': B10},
  'underside': {'source': B10, 'parts': ['5 rubber feet', 'rating label', 'battery cover'], 'note': 'one real underside photo (bonedo); no drawing'},
  'top_plate_finish': 'matte indigo / navy paint on the whole shell and plate (maker colour name "indigo", landing page); knobs, keys and pads in a matching darker navy',
  'engine': {'body_color': '#1a2d44', 'face_color': '#1a2d44', 'top_color': '#203651', 'legend_color': LEG, 'legend_dim_color': DIM,
             'top_roughness': 0.78, 'top_metalness': 0.0, 'body_roughness': 0.7, 'body_metalness': 0.05, 'skip_face_prints': True,
             'note': 'model/extra.js redraws the shell (end rounding), the round keys, D keys, SHIFT pills, jog wheels, pad letters, knob dots and rear legends'}}

materials = [
  {'part': 'top plate and shell', 'material': T('painted plastic / metal shell, matte', 'est'), 'finish': 'matte indigo', 'color': '#203a56', 'color_src': CGI_TOP,
   'photo_color': T('#4b5d6b in a bright studio photo; #163240 on the shaded front face', 'photo', B06)},
  {'part': 'knobs and encoders', 'material': T('plastic, knurled, navy, white dot pointer', 'photo', CGI_TOP), 'finish': 'satin navy', 'color': '#0a1a2d', 'color_src': CGI_ANG},
  {'part': 'keys', 'material': T('rubber / plastic caps, navy, white legends', 'photo', CGI_TOP), 'finish': 'satin navy', 'color': '#1d3149'},
  {'part': 'performance pads', 'material': T('rubber pads, navy, letters A-H', 'photo', CGI_TOP), 'finish': 'matte', 'color': '#2c3e56', 'photo_color': T('#586a78', 'photo', B06)},
  {'part': 'jog wheels', 'material': T('smooth touch top, diamond-knurled side band, lit ring', 'photo', CGI_ANG), 'finish': 'satin navy', 'color': '#223952',
   'photo_color': T('#365067', 'photo', B06)},
  {'part': 'screen', 'material': T('glass, black', 'photo', CGI_TOP), 'finish': 'gloss black', 'color': '#06080b'},
  {'part': 'feet', 'material': T('rubber', 'photo', B10), 'finish': 'matte', 'color': '#1a1c20'}]

specs = {
  'release': T('2024-01-25 (announced)', 'pub', NEWS), 'price': [T('$1,499 / £1,369 / €1,549 at launch', '3p', DDT), T('1.499 Euro', '3p', BON), T('$1,599 typical (2025-26 retail)', '3p', 'raw/pages/chucklevins.com_chucklevins.txt')],
  'category': 'portable battery-powered two-channel all-in-one DJ system', 'decks': 2, 'channels': 2, 'colour_name': T('indigo', 'pub', 'raw/pages/alphatheta_omnis-duo_product-page_indigo.txt'),
  'screen': {'size': T('7 inch', 'pub', LAND), 'size_third_party': [T('7,1 Zoll', '3p', 'raw/pages/bonedo.de_bonedo.txt')], 'size_drawing': T('6.98 inch (active area 153.66 x 88.56 mm)', 'drw', M1), 'conflicts': ['Maker 7 inch, bonedo 7.1 inch, drawing 6.98 inch active area; recorded side by side, the model uses the drawing.'], 'touch': T('capacitive', 'pub', LAND)},
  'battery': {'capacity': T('47.52 Wh built-in lithium-ion', 'pub', PROD), 'play_time': T('approx. 5 hours', 'pub', PROD), 'charge_time': T('approx. 3 hours', 'pub', PROD)},
  'power': {'input': T('USB-C, USB PD 45 W (supplied AC adapter)', 'pub', PROD), 'note': 'unit ratings DC 5 / 9 / 15 / 20 V, 3 A (manual p.126)', 'src': S126},
  'jog': {'diameter_mm': T(134.52, 'drw', M1, 'rotating part; smooth top 113.6; panel ring 138.04'), 'published': None, 'touch': T('sensor in the jog top', 'pub', MAN + '#page=26')},
  'pads': T('8 per deck (A-H): Hot Cue and other pad modes', 'pub', MAN + '#page=55'),
  'fx': {'beat_fx': T(['DELAY', 'ECHO', 'SPIRAL', 'REVERB', 'TRANS', 'FLANGER', 'PITCH', 'ROLL'], 'pub', PROD), 'sound_color_fx': T(['SPACE', 'DUB ECHO', 'SWEEP', 'NOISE', 'CRUSH', 'FILTER'], 'pub', PROD)},
  'faders': {'tempo_scale_mm': T(60.0, 'drw', M1), 'tempo_3p': T('6 cm', '3p', BON), 'channel_scale_mm': T(44.0, 'drw', M1), 'crossfader_scale_mm': T(44.0, 'drw', M1)},
  'audio': {'frequency_response': T('20 Hz - 20 kHz', 'pub', PROD), 'sn_db': T('112 dB (USB, SD)', 'pub', PROD), 'thd': T('<0.003 % (USB, SD)', 'pub', PROD),
            'manual_specs': 'sampling 44.1 kHz, 24 bit; MIC S/N 82 dB; MIC input -57 dBu / 3.3 kΩ; MASTER 1 +6 dBu / 10 kΩ (rated +25 dBu); MASTER 2 / BOOTH +2 dBu (rated +21 dBu); '
                            'PHONES +8 dBu / 32 Ω; EQ HI / MID / LOW -26 to +6 dB (EQ) or -∞ to +6 dB (ISO); MIC EQ ±12 dB', 'src': S126 + ', ' + S127},
  'io': T('MIC x2 (XLR & 1/4 in TRS combo, 1/4 in TRS); MASTER XLR, MASTER RCA (shared with BOOTH); PHONES 1/4 in and 3.5 mm; USB-A (5 V / 1 A); SD; USB-C to PC/Mac; USB-C PD 45 W power', 'pub', PROD),
  'wireless': {'wifi': T('IEEE 802.11 a/b/g/n/ac, 2.4 / 5 GHz', 'pub', PROD), 'bluetooth': T('Ver. 5.2, SBC / AAC, in or out (not both)', 'pub', PROD),
               'module': T('contains FCC ID N6C-SDMAX (Silex WLAN module)', '3p', 'raw/pages/fccid.io_N6C-SDMAX_silex-wlan-module.txt')},
  'operating': {'temperature': T('+5 to +35 °C', 'pub', S126), 'humidity': T('5-85 %, no condensation', 'pub', S126)}}

io = [{'panel': 'rear', 'id': c['id'], 'type': c['style'], 'role': c['name'], 'count': 1} for c in RC]
io += [{'panel': 'front', 'id': c['id'], 'type': c['style'], 'role': c['name'], 'count': 1} for c in FRONT['controls']]
io += [{'panel': 'wireless', 'id': 'bluetooth', 'type': 'bluetooth_5.2', 'role': 'Bluetooth audio in or out', 'count': 1},
       {'panel': 'wireless', 'id': 'wifi', 'type': 'wifi_802.11ac', 'role': 'streaming / cloud', 'count': 1}]

internals = {
  'known': ['Parts from a dealer parts list (AVLGEAR, 3p): battery DXF1017, LCD DEA1175, top panel DEA1174, jog DNK7179, PCB assemblies DWX4902 / DWX4969-4973 / DWX4981-4983, '
            'knob DAA1484, keys DAC3725, antenna DSD1005, AC adapter DWR1613, foot DEC4134.',
            'Wireless: FCC ID N6C-SDMAX (Silex module) inside, per FCC listing (3p).', 'Battery 47.52 Wh lithium-ion (pub).'],
  'sources': [AVL, 'raw/internals/', 'raw/pages/fccid.io_N6C-SDMAX_silex-wlan-module.txt', 'raw/pages/alphatheta-helpcenter_44177811247001_What-is-the-capacity-of-the-lithium-ion-battery-installed-in-the-produ.txt'],
  'not_known': ['board layout and chip set (no teardown found)', 'LCD panel model and touch controller', 'fader part numbers', 'jog sensor details', 'battery cell arrangement'],
  'note': 'Part numbers come from a dealer parts list (3p); none was checked against the unit.'}

models_3d = {'exact': None, 'nearest': [], 'searched': 'see raw/NOT-FOUND.md (no downloadable model of this unit was found; none was used)',
             'technique_refs': 'see /mnt/project-files/gear-builder/refs3d/TECHNIQUES.md'}

srcs = json.load(open(os.path.join(HERE, 'raw/sources.json')))
reference_files = [{k: e.get(k) for k in ['file', 'url', 'page_url', 'kind', 'view', 'source_type', 'owner', 'pixels', 'notes']} for e in srcs if e.get('file')]
for e in reference_files: e['file'] = 'raw/' + e['file'] if not e['file'].startswith('raw/') else e['file']
reference_links = [{k: e.get(k) for k in ['url', 'page_url', 'kind', 'owner', 'notes']} for e in srcs if not e.get('file')]

gaps = ['No side (end) drawing and no straight side photo: the end shape comes from the front / rear views (R 12 bottom rounding) and photos.',
        'Key heights other than CUE / PLAY, HEADPHONES and BEAT FX keys (0.5 mm, front view) are estimates; pads (2.0) and knobs / jog / faders (14.0) are drw.',
        'Foot y positions and the centre foot come from one underside photo (±3 mm); which edge is the rear in that photo is assumed.',
        'The maker gives no jog size; 134.52 mm is from the drawing only.',
        'Lit colours (jog ring, meter, Bluetooth key) are as rendered by the maker; the charging LED colour is not stated.',
        'Rear legends other than SOURCE / SD / USB / MASTER 1 are placed by eye on the rear drawing (est); rear icons are not drawn.',
        'No teardown and no service manual: internals are part numbers only (3p).',
        'The screen shows our own generic drawing, not the maker UI.']

d = {'schema_version': '1.1', 'id': 'omnis-duo', 'generated': datetime.date.today().isoformat(),
     'identity': {'brand': 'AlphaTheta', 'model': 'OMNIS-DUO', 'maker': 'AlphaTheta Corporation, Japan', 'category': 'portable all-in-one DJ system', 'decks': 2, 'mixer_channels': 2,
                  'year_released': T(2024, 'pub', NEWS, 'announced 25 January 2024'), 'item_no': None,
                  'naming': 'Show as "in the style of a portable 2-channel all-in-one DJ system"; never as the maker\'s or as affiliated.',
                  'variants': [{'note': 'No variants were listed for this task. Only one colour (indigo) is sold as far as the saved pages show; regional manuals (EN / RU / ZH-CN) show the same panel.',
                                'c': 'pub', 'src': 'raw/pages/alphatheta_omnis-duo_product-page_indigo.txt'}]},
     'coordinate_system': {'units': 'mm', 'top': 'origin at the rear-left corner of the top plate seen from above, DJ at the bottom; x right, y toward the DJ',
                           'front': 'x as on top, z up from the desk', 'rear': 'x in the unit frame; x_rear_view from the viewer\'s left when looking at the back; z up from the desk',
                           'left_panel': 'y as on top, z up from the desk', 'right_panel': 'y as on top, z up from the desk',
                           'heights': f'h is height above the top face; the top face is {TOP} mm above the desk.',
                           'note': 'Right deck = left deck moved 326.4 mm right (beat section 326.33); not mirrored.'},
     'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party (in the saved page text)',
                         'drw': 'measured on the maker\'s vector drawings in the operating instructions DRI1882B (cover p.1 = p.25 top view, scaled to the published 500 mm width; p.27 front and rear views at the same scale)',
                         'photo': 'measured on the maker\'s renders (3500 x 2994) or a photo', 'est': 'estimate', 'mem': 'model memory, not checked'},
     'body': body, 'materials': materials, 'specs': specs, 'io': io,
     'top_panel': {'size_mm': [W, D], 'print_source': 'legends, frames, scale dots and lines are our own text and shapes placed from the drawing; the logo is left blank',
                   'controls': [{k: v for k, v in c.items() if v is not None} for c in C], 'panels_and_prints': PR, 'wells': WELLS},
     'left_panel': LEFT, 'right_panel': RIGHT, 'front_panel': FRONT,
     'rear_panel': {'size_mm': [W, TOP], 'controls': RC, 'prints': REAR_PRINTS, 'note': 'All rear I/O sits on the plain rear wall under the lip.'},
     'internals': internals, 'models_3d': models_3d, 'reference_files': reference_files, 'reference_links': reference_links, 'gaps': gaps}
json.dump(d, open(os.path.join(HERE, 'dossier.json'), 'w'), indent=1, ensure_ascii=False)
print('top controls', len(C), dict(collections.Counter(c['type'] for c in C)))
print('tags pos', dict(collections.Counter(c['conf']['pos'] for c in C)), 'h', dict(collections.Counter(c['conf']['h'] for c in C)))
print('rear', len(RC), 'front', len(FRONT['controls']), 'prints', len(PR), 'refs', len(reference_files), len(reference_links))
