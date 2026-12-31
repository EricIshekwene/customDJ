"""Write dossier.json for the 4-deck standalone unit with a 10.1 in screen (prime-4-plus) from the measurements in this file.

usage: python3 -I tools/build_dossier.py            (run from anywhere; writes ../dossier.json)

Top panel: every number was read by our own scripts (tools/vec_shapes.py, tools/blobs.py, tools/near.py, tools/region.py,
tools/photo_region.py) off the maker's vector top drawing in the Engine OS user guide v5.4.0, page 6. That artwork is
placed with a non-uniform scale (all 482 circles are 1.0161x wider than tall), so x and y have their own factors:
1.566248 mm/pt across (outer width = published 728.47 mm) and 1.591465 mm/pt down; origin pt (64.729, 212.153).
The drawing is labelled for the original model; every control was checked against the Prime 4+ press top render
(5000 x 3000, 5.977 px/mm, origin px 306, 290), which overlays it within about 0.5 mm. Labels, colours and finishes
are taken from that render. Front: Amazon front render (3.332 px/mm); rear: press rear render (6.371 px/mm).
Raw files are only read, never run.
"""
import json, math, os, datetime

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GUIDE = 'raw/manuals/engine-os-user-guide-prime-sclive-v5.4.0.pdf'
DRW = GUIDE + '#page=6'
FRP = GUIDE + '#page=11'
SPEC = GUIDE + '#page=101'
SPEC2 = GUIDE + '#page=102'
TOPR = 'raw/photos-official/crossfader-hosted_PRIME4-TopView_230522-Screen2_JPG.jpg'
REAR = 'raw/photos-official/crossfader-hosted_PRIME4-RearOrtho_230522-1_JPG_Bright.jpg'
FOLD = 'raw/photos-official/crossfader-hosted_PRIME-4FrontHero_Fold_230522-Screen.jpg'
FRONT = 'raw/photos-retailer/amazon_617+1hw4D-L.jpg'
UNDER = 'raw/photos-retailer/amazon_71eoM9muVsL.jpg'
SIDE_SD = 'raw/photos-retailer/sibling-prime4_zzounds-DENPRIME4_DDJ-Prime-4-Left-SD-WR.jpg'
SIDE_SU = 'raw/photos-retailer/sibling-prime4_zzounds-DENPRIME4_DDJ-Prime-4-Left-SU-WR.jpg'
REAL = 'raw/photos-other/bonedo_09_Denon_DJ_Prime_4_plus-95367.jpg'
PP = 'raw/pages/denondj_prime-4-plus_product-page.txt'
DDJT = 'raw/pages/news_digitaldjtips_prime-4-plus.txt'
CROSS = 'raw/pages/review_crossfader_prime-4-plus.txt'
IP = 'raw/pages/instrumentalparts_denon-prime-4-plus-spare-parts.txt'
IP4 = 'raw/pages/sibling-prime4_instrumentalparts_denon-dj-prime-4-spare-parts.txt'
W, D = 728.47, 427.78
TOPZ = 83.5
FOOT_H = 39.5
RDX = 487.81  # the right deck and the FX 2 / media module are the left ones moved right by this much (not mirrored)
SCREEN_TILT = 32.0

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

def text(x, y, w, h, t, section, size=None, color=None, align=None, **kw):
    kw2 = {'text': t}
    if size: kw2['text_size'] = size
    if color: kw2['color'] = color
    if align: kw2['align'] = align
    kw2.update(kw)
    return PR('printed_text', [x - w / 2, y - h / 2, x + w / 2, y + h / 2], section, **kw2)

def box_text(rect, t, section, light=True, size=None):
    kw = {'text_size': size} if size else {}
    if light: return PR('printed_box', rect, section, text=t, color='#d6d7da', text_color='#151517', r=0.4, **kw)
    return PR('printed_box', rect, section, text=t, color='#141416', text_color='#c9cacd', r=0.4, **kw)

WHITE, BLUE, GREEN, ORANGE = '#f2f2f4', '#2f6dff', '#32d39a', '#ff9a3c'
KEY = '#262628'  # cap colour of the dark rubber keys
DOTS = {'dots': 11, 'gap_mm': 1.6, 'note': 'printed dot scale from MIN to MAX (drawing and render)'}
DOTS_C = dict(DOTS, centre_mark=True)

def rkey(cid, sec, name, x, y, ref, w, d, cap=None, light=WHITE, style='legend', face=None, icon=None, cf=None, **kw):
    c = C(cid, sec, 'button', name, x, y, ref, w=w, d=d, h=3.0, shape='rounded_rect', style=style, light=light, corner_r=1.3, cf=cf, **kw)
    if face: c['face'] = {'w': face[0], 'd': face[1]}
    if cap: c['cap_text'] = cap
    if icon: c['cap_icon'] = icon
    if style == 'legend': c['cap_color'] = KEY
    return c

def round_key(cid, sec, name, x, y, ref, dia, ring, cap=None, light=WHITE, icon=None, style='round_legend', **kw):
    if light: kw['light'] = light
    c = C(cid, sec, 'button', name, x, y, ref, dia=dia, ring_outer_dia=ring, hole_dia=r2(dia + 0.8), h=3.0, shape='round', style=style, **kw)
    if cap: c['cap_text'] = cap
    if icon: c['cap_icon'] = icon
    return c

def knob(cid, sec, name, x, y, ref, grey=False, dia=13.45, skirt=14.95, scale=DOTS, **kw):
    kw.setdefault('h', 18.0)
    c = C(cid, sec, 'knob', name, x, y, ref, dia=dia, skirt_dia=skirt, shape='round',
          style='grey cap' if grey else 'knob_pointer', cf=conf(h='photo', th=2.0), **kw)
    if grey: c['cap_color'] = '#55565a'; c['body_color'] = '#7a7b80'; c['note_colour'] = 'grey knob body, slightly darker top (3/4 and top renders)'
    if scale: c['scale'] = scale
    return c

# ---------------------------------------------------------------- mic / FX 1 and media / FX 2 modules (rear corners)
def fx_unit(n, dx, sec):
    X = lambda v: v + dx
    C(f'{sec}.fx{n}_display', sec, 'display', f'FX {n} OLED displays (4 x 128 x 32 px)', X(120.25), 79.3, 48, w=218.9, d=14.6, h=0.4,
      style='oled', accent='#f2f2f4', bezel_mm=0.6,
      oleds=[{'x': r2(X(xx)), 'y': 79.8, 'w': 23.5, 'd': 6.8} for xx in (46.65, 95.74, 144.91, 194.08)],
      note='black glass band 218.9 x 14.6 mm (render) holding four OLED windows; the band was a separate black module on the original',
      cf=conf('photo', 'drw', 'est', 0.5, 0.5, 0.5), src=TOPR)
    text(X(22.0), 79.3, 14, 4.0, f'FX {n}', sec, 3.2, '#9c9da1')
    names = (('select', 'FX select (push encoder)', 'SELECT', 48, 'encoder'), ('parameter', 'FX parameter knob (encoder)', 'PARAMETER', 50, 'encoder'),
             ('frequency', 'FX frequency', 'FREQUENCY', 52, 'knob'), ('wet_dry', 'FX wet / dry', 'WET/DRY', 53, 'knob'))
    for (k, nm, lab, ref, typ), xx in zip(names, (46.57, 95.74, 144.91, 194.08)):
        if typ == 'encoder':
            C(f'{sec}.fx{n}_{k}', sec, 'encoder', f'FX {n}: {nm}', X(xx), 96.67, ref, dia=13.45, skirt_dia=14.95, h=17.0, shape='round', style='encoder smooth',
              cf=conf(h='photo', th=2.0))
        else:
            C(f'{sec}.fx{n}_{k}', sec, 'knob', f'FX {n}: {nm}', X(xx), 96.67, ref, dia=13.45, skirt_dia=14.95, h=17.0, shape='round', style='knob smooth no_pointer',
              centre_detent=(k == 'frequency'), note='plain black cap with no pointer line on this model (render)', cf=conf(h='photo', th=2.0))
        box_text([X(xx) - 11.9, 105.5, X(xx) + 11.9, 109.6], lab, sec, light=False, size=2.0)
    for k, nm, cap, xx, ref in (('on', 'FX on', 'FX ON', 46.65, 47), ('param', 'FX parameter reset', 'PARAM', 95.74, 49), ('reset', 'FX reset', 'RESET', 144.91, 51)):
        rkey(f'{sec}.fx{n}_{k}', sec, f'FX {n}: {nm}', X(xx), 117.13, ref, 18.7, 8.7, cap=cap, face=(17.0, 7.2), light='#c9cacd')
    for k, nm, xx, ic in (('beats_down', 'FX beats down', 185.35, 'arrow_left'), ('beats_up', 'FX beats up', 203.0, 'arrow_right')):
        rkey(f'{sec}.fx{n}_{k}', sec, f'FX {n}: {nm}', X(xx), 117.15, 54, 13.1, 9.1, icon=ic, face=(11.4, 7.4))
    box_text([X(185.5), 122.5, X(202.8), 126.2], 'BEATS', sec, light=False, size=2.0)
    PR('printed_line', [X(15.5), 68.4, X(225.0), 69.0], sec, color='#a9aaae', note='rule over the FX row')

M1 = 'mic_fx1'
for i, y in ((1, 18.63), (2, 51.92)):
    round_key(f'{M1}.mic{i}_on', M1, f'Mic {i} on / off', 52.17, y, 55, 7.0, 9.0, light=None, sublabel='ON/OFF', style='round_legend unlit', light_when_on=WHITE,
              note='dark round key with a grey ring, lights white when on (render shows it off)')
    knob(f'{M1}.mic{i}_level', M1, f'Mic {i} level', 79.38, y, 56, grey=True, sublabel='LEVEL', side_labels=None)
    text(72.9, y + 10.6, 6, 2.4, '\u2212\u221e', M1, 1.8); text(86.3, y + 10.6, 6, 2.4, '+20', M1, 1.8)
    C(f'{M1}.mic{i}_peak', M1, 'led_meter', f'Mic {i} peak light', 87.85, y - 8.47, 56, dia=2.5,
      leds={'count': 1, 'dia': 2.5, 'pitch': 0, 'y0': r2(y - 8.47), 'colors': [ORANGE], 'lit': 1}, style='single_led',
      note='green / amber / red by level (guide p.10); amber in the render; a printed ring sits left of it', cf=conf('drw', 'drw', 'est', 0.3, 0.3, 0.3))
    PR('printed_arc', None, M1, centre=[84.1, r2(y - 8.47)], r=0.8, from_deg=0, to_deg=360, line_mm=0.25, color='#c9cacd')
    text(23.5, y, 16, 5.0, f'MIC {i}', M1, 3.6, '#f2f2f4')
    PR('printed_box', [14.7, y - 3.1, 33.6, y + 3.1], M1, color='#141416', r=0.4, note='dark label box behind the MIC name')
    round_key(f'{M1}.mic{i}_echo_on', M1, f'Mic {i} echo on / off', 204.07, y, 58, 7.0, 9.0, label=f'MIC {i}', sublabel='ECHO ON/OFF', light=None, style='round_legend unlit', light_when_on=WHITE)
for nm, x, y, lab in (('mic1_eq_low', 111.87, 18.63, 'LOW'), ('mic1_eq_mid', 144.36, 18.63, 'MID'), ('mic1_eq_high', 176.86, 18.63, 'HIGH'),
                      ('mic2_eq_low', 111.87, 51.92, 'LOW'), ('mic2_eq_high', 144.36, 51.92, 'HIGH')):
    knob(f'{M1}.{nm}', M1, f'Mic {nm[3]} EQ {lab.lower()}', x, y, 57, sublabel=lab, scale=DOTS_C, centre_detent=True)
    text(x - 6.5, y + 10.6, 6, 2.4, '\u221215', M1, 1.8); text(x + 6.5, y + 10.6, 6, 2.4, '+15', M1, 1.8)
knob(f'{M1}.mic_echo_level', M1, 'Mic echo level', 176.86, 51.92, 59, sublabel='ECHO LEVEL')
rkey(f'{M1}.talkover', M1, 'Talkover', 24.55, 35.3, 60, 18.7, 8.7, cap='TALKOVER', face=(17.7, 7.7), light='#c9cacd')
for a, b in ((57.5, 65.0), (92.0, 99.0), (124.0, 131.5), (157.0, 164.0), (189.0, 196.0)):
    PR('printed_line', [a, 18.4, b, 18.85], M1, color='#a9aaae', note='dash joining the mic 1 controls')
for a, b in ((57.5, 65.0), (92.0, 99.0), (124.0, 131.5), (189.0, 196.0)):
    PR('printed_line', [a, 51.7, b, 52.15], M1, color='#a9aaae')
PR('printed_line', [161.0, 43.0, 161.45, 61.0], M1, color='#a9aaae', note='rule before the echo level knob')
PR('printed_line', [191.4, 9.5, 191.85, 25.5], M1, color='#a9aaae')
PR('printed_frame', [205.0, 17.6, 215.4, 51.4], M1, r=1.2, color='#c9cacd', line_mm=0.35, note='bracket joining the two echo keys (right half only in the render)')
fx_unit(1, 0.0, M1)

M2 = 'media_fx2'
knob(f'{M2}.main_level', M2, 'Main level', 511.76, 36.17, 61, grey=True, dia=16.44, skirt=17.94, sublabel='LEVEL')
box_text([502.4, 18.3, 521.2, 22.9], 'MAIN', M2, light=False, size=2.6)
text(505.0, 47.8, 6, 2.4, '\u2212\u221e', M2, 1.8); text(518.6, 47.8, 6, 2.4, '+10', M2, 1.8)
round_key(f'{M2}.zone_assign', M2, 'Zone playlist assign (Playlist to Zone)', 543.15, 19.73, 62, 7.0, 9.07, sublabel='PLAYLIST TO ZONE', light=None, style='round_legend unlit', light_when_on=WHITE,
          note='labelled CHANNEL ASSIGN on the original; PLAYLIST TO ZONE on this model (render)')
box_text([533.9, 7.6, 552.4, 12.0], 'ZONE', M2, light=False, size=2.6)
box_text([533.4, 48.0, 553.0, 52.4], 'BOOTH', M2, light=False, size=2.6)
for row, y, ref_l, ref_eq in (('zone', 19.73, 63, 64), ('booth', 50.62, 65, 66)):
    knob(f'{M2}.{row}_level', M2, f'{row.title()} level', 569.06, y, ref_l, grey=True, sublabel='LEVEL')
    knob(f'{M2}.{row}_low', M2, f'{row.title()} EQ low', 601.96, y, ref_eq, sublabel='LOW', scale=DOTS_C, centre_detent=True)
    knob(f'{M2}.{row}_high', M2, f'{row.title()} EQ high', 634.85, y, ref_eq, sublabel='HIGH', scale=DOTS_C, centre_detent=True)
    for a, b in ((556.0, 562.0), (580.0, 590.0), (612.5, 623.5)):
        PR('printed_line', [a, y - 0.22, b, y + 0.22], M2, color='#a9aaae')
PR('printed_line', [530.6, 13.0, 531.05, 59.0], M2, color='#a9aaae'); PR('printed_line', [649.3, 13.0, 649.75, 59.0], M2, color='#a9aaae')
PR('printed_fill', [659.5, 9.5, 675.5, 53.5], M2, color='#0f0f10', r=2.5, note='SD door / slot surround (render)', c='photo', src=TOPR)
PR('printed_fill', [655.3, 24.0, 679.7, 40.5], M2, color='#0b0b0c', r=8.0, note='round finger recess beside the SD slot', c='drw')
C(f'{M2}.sd_slot', M2, 'socket', 'SD card slot', 667.5, 31.5, 67, w=2.8, d=25.0, hgt=25.0, style='sd', protrude=0.6,
  note='slot under a hinged dark door in the render; the opening is drawn as a dark slit', cf=conf('photo', 'est', 'est', 1.0, 2.0, 0.5), src=TOPR)
C(f'{M2}.sd_led', M2, 'led_meter', 'SD activity light', 667.6, 57.3, 67, w=5.0, d=2.2,
  leds={'count': 1, 'pitch': 0, 'y0': 57.3, 'shape': 'rect', 'w': 5.0, 'd': 2.2, 'colors': ['#c8c9cc'], 'lit': 0}, style='single_led', sublabel='\u25b7 SD',
  cf=conf('photo', 'photo', 'est', 0.5, 0.5, 0.3), src=TOPR)
for i, x in ((1, 688.66), (2, 707.79)):
    C(f'{M2}.usb{i}', M2, 'socket', f'USB drive port {i}', x, 22.33, 68, w=13.16, d=24.92, style='usb_a', opening={'w': 12.0, 'hgt': 4.6}, protrude=0.6,
      dust_cover={'w': 10.6, 'd': 20.0, 'color': '#141415', 'note': 'rubber dust flap over the port with a pull tab at the front (render; spare part PT1130134)'},
      note='frame 13.16 x 24.92 mm (drawing); the port is covered by a dark rubber flap in the render', cf=conf('drw', 'drw', 'est', 0.3, 0.5, 0.5))
    C(f'{M2}.usb{i}_led', M2, 'led_meter', f'USB {i} activity light', x, 37.5, 68, w=5.0, d=2.0,
      leds={'count': 1, 'pitch': 0, 'y0': 37.5, 'shape': 'rect', 'w': 5.0, 'd': 2.0, 'colors': ['#c8c9cc'], 'lit': 0}, style='single_led', sublabel=f'USB {i}',
      cf=conf('photo', 'photo', 'est', 0.5, 0.5, 0.3), src=TOPR)
round_key(f'{M2}.eject', M2, 'Eject / source menu', 698.22, 52.96, 69, 12.6, 14.95, cap='\u23cf', note='black round key with a white eject icon')
text(661.0, 6.4, 16, 2.6, 'POWER \u2510', M2, 1.9, note='points to the power button on the rear')
fx_unit(2, RDX, M2)

# ---------------------------------------------------------------- touch screen (folds into a well at the rear centre)
S_ = 'screen'
C(f'{S_}.touchscreen', S_, 'display', '10.1 in multi-touch screen (tilting)', 364.24, 30.26, 1,
  w=239.8, d=158.7, h=13.0, style='lcd touch glass', accent='#2f8cff', bezel_mm=2.0,
  screen={'x': 364.24, 'y': 30.26, 'w': 216.0, 'd': 139.0, 'c': 'pub', 'src': SPEC2, 'note': 'active area 216 x 139 mm (guide); assumed centred on the glass'},
  size_in={'v': 10.1, 'c': 'pub', 'src': SPEC2},
  housing={'x0': 241.6, 'x1': 486.9, 'y0': -53.3, 'y1': 128.0, 'thickness_mm': 13.0, 'color': '#121213',
           'note': 'housing 245.3 x 181.3 mm in plan when folded flat (drawing); 13 mm thick (sibling side render, est)'},
  hinge={'y': 108.0, 'z_above_top': 0.0, 'front_overhang_mm': 20.0, 'tilt_deg': SCREEN_TILT, 'c': 'photo', 'src': REAR,
         'note': 'the screen pivots near the bottom edge of the glass (y 108; that edge sits at y 108 both folded in the drawing and raised in the top render). '
                 'Raised, the rear-top corner is 170 mm above the desk in the rear render and about 35 mm behind the body in the top render: '
                 'both fit a tilt of about 32 deg from horizontal (the sibling side render shows 34 deg). Not published.',
         'settings': {'v': 'adjustable: the stand has more than one angle', 'c': 'pub', 'src': 'raw/pages/denondj-support_prime-4-faq.txt',
                      'note': 'FAQ line 235 "adjustable 10.1 in touch screen"; Amazon line 205 "adjustable angle"; sibling review raw/pages/sibling-prime4_review_digitaldjtips_prime-4.txt line 76 "one of the available angles using the clip-out wire stand". '
                              'The real review photo (bonedo 09), with its camera solved from 23 top points, fits about 12 deg: a lower stand setting. The model page takes ?screen=<deg> (0 = folded).'},
         'tilt_in_real_photo_deg': {'v': 12, 'c': 'photo', 'src': REAL, 'tol': 2, 'note': 'screen top edge 146 px against 144.6 px projected at 12 deg with the solved camera; 32 deg would put it at 99 px'}},
  kickstand={'note': 'U-shaped wire stand behind the screen with two hinge blocks (rear render); drawn by extra.js'},
  pos_note='x, y, w, d give the glass with the screen folded flat (drawing plan); extra.js raises it about the hinge',
  note='the drawing shows the glass unforeshortened (folded flat): glass 239.8 x 158.7 mm; the press renders show it raised',
  cf=conf('drw', 'drw', 'photo', 0.5, 0.5, 3.0))
PR('brand_mark', [300.0, -53.0, 430.0, -45.0], S_, note='maker logo on the screen top edge / back; not drawn', c='photo', src=REAR)

# ---------------------------------------------------------------- mixer
MX = 'mixer'
C(f'{MX}.browse', MX, 'encoder', 'Browse knob (push encoder)', 364.3, 157.0, 2, dia=19.6, ring_dia=23.6, skirt_dia=27.6, top_dia=13.6, h=17.0,
  shape='round', style='encoder large lit_ring', light='#f2f2f4', lit_band={'inner_dia': 19.4, 'outer_dia': 27.2, 'src': TOPR, 'note': 'white lit band r 9.7 to 13.6 mm round the knob (top render)'},
  note='white lit ring round the knob base (render)', cf=conf(h='photo', th=2.0))
for nm, x, y, cap, ref, lt in (('back', 350.3, 145.7, 'BACK', 3, WHITE), ('fwd', 378.3, 145.7, 'FWD', 4, WHITE)):
    rkey(f'{MX}.{nm}', MX, 'Back' if nm == 'back' else 'Forward', x, y, ref, 22.6, 18.2, cap=cap, light=lt,
         note='quadrant key: the corner next to the Browse knob is cut on a 16.6 mm radius round it')
for nm, x, y, ic, ref in (('load_left', 350.3, 168.3, 'arrow_left', 5), ('load_right', 378.3, 168.3, 'arrow_right', 6)):
    rkey(f'{MX}.{nm}', MX, 'Load to deck 1 / 3' if 'left' in nm else 'Load to deck 2 / 4', x, y, ref, 22.6, 18.2, cap='LOAD', light=BLUE,
         note='quadrant key; blue arrow and LOAD legend (render); the corner next to the Browse knob is cut round it', arrow=ic)
PR('printed_fill', [338.9, 136.1, 389.7, 178.0], MX, color='#0d0d0e', r=2.0, note='dark surround of the browse cluster')
rkey(f'{MX}.view', MX, 'View (double-press: menu)', 364.3, 189.3, 7, 13.2, 9.2, cap='VIEW', label='\u2014 MENU')
CHS = (('3', 264.56, 247.7), ('1', 314.4, 297.2), ('2', 414.07, 431.0), ('4', 463.91, 480.8))
METER = {'count': 11, 'pitch': 7.15, 'y0': 204.5, 'shape': 'rect', 'w': 2.4, 'd': 5.0, 'lit': 6,
         'colors': ['#ff6a1a', BLUE, BLUE, BLUE, WHITE, WHITE, WHITE, WHITE, WHITE, WHITE, WHITE]}
for ch, x, mx in CHS:
    s = f'{MX}.ch{ch}'
    for k, dx in (('1', -8.8), ('2', 8.8)):
        rkey(f'{s}.fx{k}', MX, f'Channel {ch} FX {k} assign', x + dx, 140.4, 8, 13.2, 9.2, cap=k, light=WHITE)
    text(x, 133.2, 8, 2.8, 'FX', MX, 2.2)
    knob(f'{s}.level', MX, f'Channel {ch} level (trim)', x, 160.04, 9, grey=True, sublabel='LEVEL')
    text(x - 7.5, 167.1, 6, 2.2, 'MIN', MX, 1.6); text(x + 7.5, 167.1, 6, 2.2, 'MAX', MX, 1.6)
    for nm, y, top in (('high', 190.74, '+10'), ('mid', 221.94, '+10'), ('low', 253.14, '+6')):
        knob(f'{s}.eq_{nm}', MX, f'Channel {ch} EQ {nm}', x, y, 11, sublabel=nm.upper(), scale=DOTS_C, centre_detent=True)
        text(x - 7.5, y + 7.8, 6, 2.2, '\u2212\u221e', MX, 1.7); text(x + 7.8, y + 7.8, 6, 2.2, top, MX, 1.7)
    C(f'{s}.meter', MX, 'led_meter', f'Channel {ch} level meter', mx, 238.0, 10, orientation='vertical', w=6.0, d=74.8, leds=dict(METER),
      note='11 segments: orange PK, three blue, seven white (render)')
    text(mx + (-6.0 if ch in '24' else 6.0), 190.0, 7, 6, ch, MX, 6.0)
    C(f'{s}.sweep_fx', MX, 'knob', f'Channel {ch} Sweep FX', x, 283.54, 12, dia=16.44, skirt_dia=17.94, h=18.0, shape='round', style='knob_pointer',
      centre_detent=True, note='thick printed arcs either side of the knob, gap at the top', cf=conf(h='photo', th=2.0))
    PR('printed_arc', None, MX, centre=[x, 283.54], r=11.0, from_deg=100, to_deg=230, line_mm=0.9, color='#e4e4e6')
    PR('printed_arc', None, MX, centre=[x, 283.54], r=11.0, from_deg=-50, to_deg=80, line_mm=0.9, color='#e4e4e6')
    PR('printed_frame', [x - 12.0, 294.7, x + 12.0, 298.5], MX, r=0.6, color='#e4e4e6', line_mm=0.3)
    text(x, 296.6, 22, 3.0, 'SWEEP FX', MX, 2.2)
    rkey(f'{s}.cue', MX, f'Channel {ch} cue', x, 308.45, 13, 18.7, 8.7, cap='CUE', face=(16.4, 6.6))
    C(f'{s}.fader', MX, 'channel_fader', f'Channel {ch} fader', x, 348.65, 14, orientation='vertical',
      slot={'x': x, 'y0': 322.5, 'y1': 374.8, 'w': 2.7}, travel_mm=45.0, travel_conf={'c': 'drw', 'src': DRW, 'note': 'printed scale 45.0 mm; no published travel'},
      cap={'w': 19.0, 'd': 9.2, 'h': 15.0, 'color': '#19191b', 'finish': 'black plastic, white line'},
      cap_position_note='the model puts the cap at mid travel as in the press top render',
      scale={'x0': r2(x - 13.6), 'x1': r2(x + 13.6), 'y0': 326.5, 'y1': 371.5, 'ticks': 11, 'color': '#d9d9db'}, cf=conf(h='est', th=2.0))
    C(f'{s}.xf_assign', MX, 'switch', f'Channel {ch} crossfader assign (L / Thru / R)', x, 387.5, 15, w=4.3, d=5.3, frame={'w': 12.7, 'd': 8.5},
      h=5.0, shape='slide', style='slide three_position', position='centre', rotation_deg=90, sublabel='THRU', sublabel_gap_mm=4.2)
    text(x, 393.3, 14, 2.2, 'L \u2022 \u2022 \u2022 R', MX, 1.6)
for nm, x in (('l', 356.65), ('r', 372.0)):
    C(f'{MX}.main_meter_{nm}', MX, 'led_meter', f'Main level meter {nm.upper()}', x, 238.0, 17, orientation='vertical', w=6.0, d=74.8, leds=dict(METER))
text(347.0, 197.0, 5, 3, 'L', MX, 2.6); text(364.3, 197.0, 14, 3, 'MAIN', MX, 2.6); text(381.6, 197.0, 5, 3, 'R', MX, 2.6)
for i, t in enumerate(['PEAK', '+10', '+6', '0', '\u22124', '\u22126', '\u221210', '\u221220', '\u221230', '\u221240']):
    text(348.5, 204.5 + i * 7.15, 8, 2.4, t, MX, 1.7)
    text(380.3, 204.5 + i * 7.15, 8, 2.4, t, MX, 1.7)
text(364.3, 240.4, 6, 2.6, 'dB', MX, 1.9)
for ch, x, mx in CHS:  # small scale beside each channel meter
    side = 1 if ch in '31' else -1
    for i, t in enumerate(['PK', '+10', '+6', '0', '\u22124', '\u22126', '\u221210', '\u221220', '\u221230', '\u221240']):
        text(mx + side * 5.3, 204.5 + i * 7.15, 6, 2.0, t, MX, 1.4)
PR('printed_line', [345.0, 277.05, 357.0, 277.45], MX, color='#e4e4e6'); PR('printed_line', [371.5, 277.05, 386.0, 277.45], MX, color='#e4e4e6')
text(364.3, 277.2, 16, 3.0, 'PHONES', MX, 2.6)
knob(f'{MX}.phones_mix', MX, 'Phones mix (cue / main)', 364.23, 289.42, 18, sublabel='MIX', scale=DOTS_C, centre_detent=True)
text(355.3, 297.2, 7, 2.2, 'CUE', MX, 1.7); text(373.4, 297.2, 8, 2.2, 'MAIN', MX, 1.7)
knob(f'{MX}.phones_level', MX, 'Phones level', 364.23, 317.63, 19, sublabel='LEVEL')
text(355.8, 325.6, 6, 2.2, '\u2212\u221e', MX, 1.7); text(372.8, 325.6, 6, 2.2, '+10', MX, 1.7)
rkey(f'{MX}.split_cue', MX, 'Split cue', 364.3, 341.85, 20, 18.6, 8.7, cap='SPLIT', face=(16.4, 6.6))
for nm, x, y, t in (('filter', 355.5, 365.6, 'FILTER'), ('echo', 373.15, 365.6, 'ECHO'), ('wash', 355.5, 381.6, 'WASH'), ('noise', 373.15, 381.6, 'NOISE')):
    rkey(f'{MX}.sweep_fx_{nm}', MX, f'Sweep FX select: {t.title()}', x, y, 21, 13.2, 9.2, cap=t, light=BLUE, face=(11.4, 7.4))
PR('printed_frame', [341.6, 358.5, 386.9, 388.4], MX, r=1.6, color='#e4e4e6', line_mm=0.35)
PR('printed_frame', [350.0, 371.9, 378.6, 375.2], MX, r=0.4, color='#e4e4e6', line_mm=0.3); text(364.3, 373.55, 26, 3.0, 'SWEEP FX', MX, 2.3)
C(f'{MX}.crossfader', MX, 'crossfader', 'Crossfader', 364.3, 408.55, 16, orientation='horizontal',
  slot={'y': 408.55, 'x0': 336.3, 'x1': 392.3, 'w': 3.0}, travel_mm=45.0, travel_conf={'c': 'drw', 'src': DRW, 'note': 'printed scale 45.0 mm; no published travel'},
  cap={'w': 8.9, 'd': 19.9, 'h': 15.0, 'color': '#19191b', 'finish': 'black plastic, white line'},
  scale={'x0': 341.75, 'x1': 386.7, 'y0': 401.0, 'y1': 416.5, 'ticks': 11, 'color': '#e4e4e6'}, cf=conf(h='est', th=2.0))
PR('printed_fill', [312.3, 397.6, 416.5, 419.8], MX, color='#121213', r=3.5, note='crossfader plate held by four hex screws')
PR('printed_frame', [312.3, 397.6, 416.5, 419.8], MX, r=3.5, color='#2c2c2e', line_mm=0.5)
PR('screws', None, MX, screws_dark=[[317.9, 408.5], [331.8, 408.5], [396.7, 408.5], [410.6, 408.5]], dia_mm=6.3, color='#1a1a1b',
   note='hex screws on the crossfader plate; drawn by extra.js')
for x in (289.4, 439.2):
    PR('printed_line', [x - 0.3, 134.0, x + 0.3, 388.5], MX, color='#d9d9db', note='white channel separator')
for x in (339.3, 389.2):
    PR('printed_line', [x - 0.3, 181.0, x + 0.3, 390.0], MX, color='#d9d9db', note='white separator either side of the master column')
text(460.0, 413.7, 50, 6.0, ['4-DECK STAND-ALONE', 'PROFESSIONAL DJ CONSOLE'], MX, 2.2, '#d9d9db')
PR('brand_mark', [244.0, 407.0, 298.0, 421.0], MX, note='software logo at the front left of the mixer; not drawn', c='photo', src=TOPR)
PR('screws', None, MX, screws_dark=[[250.5, 152.6], [333.7, 152.6], [395.9, 152.6], [478.1, 152.6], [333.7, 222.0], [395.9, 222.0], [281.0, 246.0], [447.6, 246.0],
                                     [364.3, 262.7], [364.3, 355.0], [250.5, 312.0], [478.1, 312.0], [250.5, 401.5], [478.1, 401.5], [333.7, 393.5], [395.9, 393.5]],
   dia_mm=3.6, color='#1a1a1b', note='black hex-socket screws on the mixer plate (render); drawn by extra.js', c='photo', src=TOPR)

# ---------------------------------------------------------------- decks
PAD_COLS = [['#f5c518', '#f0842a', '#8a3df0', '#e8394c'], ['#8ccf2a', '#2fe07a', '#35d8d0', '#6a4af0']]

def deck(side):
    dx = 0.0 if side == 'left' else RDX; sec = 'deck_' + side; n1, n2 = ('1', '3') if side == 'left' else ('2', '4')
    X = lambda x: x + dx
    def K(name): return f'{sec}.{name}'
    C(K('jog'), sec, 'jog_wheel', 'Platter (capacitive touch) with 2.2 in colour display', X(120.33), 239.11, 22,
      dia=160.0, top_dia=140.0, h=16.0, hub_dia=68.0, display_dia=40.0, recess_dia=163.0,
      top_ring={'inner_dia': 132.0, 'outer_dia': 139.0, 'color': '#4371fb', 'lit': True, 'note': 'lit ring at the platter edge, white on the inside to blue on the outside (render)'},
      led_ring={'dia': 45.0, 'count': 48, 'color': '#f2f2f4', 'led_w': 1.6, 'led_d': 3.0, 'z': 16.8, 'note': 'segmented white ring round the jog display, r 21 to 24 mm (render)'},
      rim_color='#0b0b0c', top_finish='satin', top_color='#1b1b1c', style='jog display_centre', display_accent='#3aa0ff', hub_color='#0b0b0c',
      side_profile={'collar_dia': 160.0, 'collar_h': 3.0, 'fin_base_dia': 158.0, 'fin_top_dia': 142.0, 'fins': 24, 'fin_color': '#5a5c61', 'top_plate_dia': 140.0, 'top_plate_t': 2.5, 'edge_color': '#a7aab0',
                    'note': 'touch plate 140 mm with a bright metal edge sits on a cone of angled turbine fins that flares to 158 mm over a 160 mm dark collar (3/4 render); drawn by extra.js'},
      display={'size_in': {'v': 2.2, 'c': 'pub', 'src': SPEC2}, 'type': 'colour LCD', 'manual_ref': '23'},
      profile='flat satin-black touch top 140 mm across with a blue-white lit ring at its edge, black glossy display bezel 68 mm with a white segment ring, turbine fins round the side, dark rim 160 mm',
      note='the touch top is about 10 % larger than on the original (third-party reviews); radial profile read off the render', cf=conf('drw', 'photo', 'photo', 0.3, 1.0, 1.5))
    PR('recess_ring', None, sec, centre=[r2(X(120.33)), 239.11], r0=80.0, r1=81.6, color='#0c0c0d', note='dark gap round the platter')
    PR('printed_arc', None, sec, centre=[r2(X(120.33)), 239.11], r=84.0, from_deg=128, to_deg=148, line_mm=0.5, text='REV', color='#d9d9db')
    PR('printed_arc', None, sec, centre=[r2(X(120.33)), 239.11], r=84.0, from_deg=32, to_deg=52, line_mm=0.5, text='FWD', color='#d9d9db')
    C(K('auto_loop'), sec, 'encoder', 'Auto Loop / Loop Move (push encoder)', X(28.28), 156.29, 45, dia=13.45, skirt_dia=14.95, h=17.0, shape='round',
      style='encoder smooth', label='\u25cf AUTO LOOP', sublabel='SIZE', cf=conf(h='photo', th=2.0))
    box_text([X(19.5), 167.0, X(37.0), 170.4], 'MOVE', sec)
    for nm, x, t in (('loop_in', 19.55, 'IN'), ('loop_out', 37.15, 'OUT')):
        rkey(K(nm), sec, f'Loop {t.lower()}', X(x), 179.9, 46, 13.1, 9.2, cap=t, face=(9.7, 5.7))
    text(X(28.3), 186.6, 30, 3.0, 'MANUAL LOOP', sec, 2.3)
    rkey(K('censor'), sec, 'Censor / Reverse', X(19.55), 201.45, 38, 18.6, 8.7, cap='CENSOR', light=BLUE, face=(16.4, 6.6))
    box_text([X(11.3), 206.9, X(27.8), 210.2], 'REVERSE', sec)
    round_key(K('deck_upper'), sec, f'Deck {n1} select', X(19.45), 228.86, 24, 9.0, 11.46, cap=n1, light=BLUE)
    round_key(K('deck_lower'), sec, f'Deck {n2} select', X(19.45), 249.39, 24, 9.0, 11.46, cap=n2, light=ORANGE)
    PR('printed_frame', [X(11.4), 221.2, X(27.5), 257.2], sec, r=1.6, color='#d9d9db', line_mm=0.35)
    text(X(19.45), 238.6, 14, 3.0, 'DECK', sec, 2.3)
    for nm, x, ic in (('track_skip_back', 17.9, 'arrow_left'), ('track_skip_fwd', 39.33, 'arrow_right')):
        round_key(K(nm), sec, 'Track skip ' + ('back' if 'back' in nm else 'forward'), X(x), 293.65, 25, 12.5, 14.74, icon=ic,
                  note='cap shows |<< and >>| (drawn as arrows)')
    for nm, x, ic in (('beat_jump_back', 17.91, 'arrow_left'), ('beat_jump_fwd', 39.34, 'arrow_right')):
        round_key(K(nm), sec, 'Beat jump ' + ('back' if 'back' in nm else 'forward'), X(x), 317.07, 26, 12.5, 14.74, icon=ic,
                  note='cap shows a curved arrow (drawn as a plain arrow)')
    for y in (293.65, 317.07):
        PR('printed_fill', [X(8.7), y - 9.2, X(48.6), y + 9.2], sec, color='#101011', r=8.5, note='dark rounded surround of the key pair')
    text(X(28.6), 282.3, 30, 3.0, 'TRACK SKIP', sec, 2.3); text(X(28.6), 305.6, 30, 3.0, 'BEAT JUMP', sec, 2.3)
    box_text([X(15.0), 328.4, X(42.3), 331.6], 'SIZE', sec)
    rkey(K('sync'), sec, 'Sync / Sync off', X(28.8), 344.35, 27, 30.0, 9.1, cap='SYNC', light=BLUE, face=(27.6, 7.0))
    box_text([X(16.0), 351.6, X(41.6), 355.0], 'OFF', sec)
    C(K('cue'), sec, 'button', 'Cue', X(28.65), 373.0, 28, w=29.1, d=24.0, face={'w': 26.7, 'd': 21.6}, hole={'w': 33.6, 'd': 28.6}, h=3.5,
      shape='rounded_rect', style='framed', cap_text='CUE', light=WHITE, corner_r=1.8, finish='rubber (this model; plastic on the original)')
    C(K('play_pause'), sec, 'button', 'Play / Pause', X(28.65), 403.9, 29, w=29.1, d=24.0, face={'w': 26.7, 'd': 21.6}, hole={'w': 33.6, 'd': 28.6}, h=3.5,
      shape='rounded_rect', style='framed_icon', cap_icon='play_pause', light=GREEN, corner_r=1.8, finish='rubber')
    box_text([X(16.0), 420.0, X(41.6), 423.4], 'STUTTER', sec)
    round_key(K('vinyl'), sec, 'Vinyl mode', X(188.3), 156.29, 30, 11.0, 12.96, cap='VINYL', light=BLUE)
    rkey(K('key_lock'), sec, 'Key Lock / Key Sync', X(219.7), 156.29, 31, 12.96, 8.97, icon='note', light=BLUE, label='KEY LOCK', style='framed_icon')
    box_text([X(212.3), 161.6, X(227.2), 165.1], 'RESET', sec)
    text(X(220.0), 167.8, 18, 2.4, '\u2014 KEY SYNC', sec, 1.9)
    C(K('pitch'), sec, 'pitch_fader', 'Pitch fader', X(219.8), 239.1, 32, orientation='vertical',
      slot={'x': r2(X(219.7)), 'y0': 184.0, 'y1': 294.0, 'w': 2.5}, travel_mm=99.4, travel_conf={'c': 'drw', 'src': DRW, 'note': 'printed scale 99.4 mm; no published travel'},
      cap={'w': 18.1, 'd': 18.5, 'h': 15.0, 'color': '#1a1a1c', 'finish': 'black plastic, white centre line', 'shape': 'pitch'},
      scale={'x0': r2(X(211.0)), 'x1': r2(X(228.5)), 'y0': 189.4, 'y1': 288.75, 'ticks': 23, 'major_every': 11, 'color': '#d9d9db'},
      cap_position_note='cap at the centre detent as in the press top render', cf=conf(h='est', th=2.0))
    PR('printed_fill', [X(207.8), 175.25, X(231.8), 302.9], sec, color='#0d0d0e', r=2.0, note='black pitch-fader plate')
    C(K('pitch_centre_led'), sec, 'led_meter', 'Pitch centre light', X(204.75), 239.12, 32, dia=2.5,
      leds={'count': 1, 'dia': 2.5, 'pitch': 0, 'y0': 239.12, 'colors': ['#f2f2f4'], 'lit': 1}, style='single_led', note='white when the pitch is at 0 %')
    PR('printed_line', [X(204.6), 180.0, X(204.9), 298.5], sec, color='#d9d9db', note='thin rule along the pitch scale')
    PR('printed_icon', [X(202.9), 175.9, X(206.6), 179.4], sec, icon='arrow_up', color='#36c9b0'); PR('printed_icon', [X(202.9), 299.0, X(206.6), 302.5], sec, icon='arrow_down', color='#36c9b0')
    text(X(200.6), 177.6, 3, 3, '\u2212', sec, 2.4); text(X(200.6), 300.6, 3, 3, '+', sec, 2.4)
    for nm, x, t in (('pitch_bend_down', 211.73, '\u2212'), ('pitch_bend_up', 227.67, '+')):
        round_key(K(nm), sec, 'Pitch bend ' + ('down' if 'down' in nm else 'up'), X(x), 316.47, 33, 7.0, 8.97, cap=t)
    PR('printed_frame', [X(205.0), 310.0, X(234.4), 322.9], sec, r=6.4, color='#d9d9db', line_mm=0.35)
    text(X(219.7), 306.5, 26, 3.0, 'PITCH BEND', sec, 2.3); box_text([X(212.3), 325.0, X(227.2), 328.4], 'RANGE', sec)
    round_key(K('slip'), sec, 'Slip', X(59.52), 156.29, 37, 11.0, 12.96, cap='SLIP')
    C(K('shift'), sec, 'button', 'Shift', X(212.1), 344.35, 34, w=30.0, d=9.1, face={'w': 27.6, 'd': 7.0}, hole={'w': 33.4, 'd': 12.4}, h=3.0,
      shape='rounded_rect', style='framed', cap_text='SHIFT', light=WHITE, corner_r=1.3, note='white frame round the key and a white rectangle on the cap (render)')
    PR('printed_frame', [X(195.7), 382.5 - 20.9, X(228.0), 382.5 + 20.9], sec, r=1.2, color='#d9d9db', line_mm=0.35, title='BEAT GRID', bg='#2b2b2d')
    rkey(K('edit_grid'), sec, 'Edit grid', X(212.1), 370.65, 35, 30.0, 9.1, cap='-EDIT GRID', light=BLUE, face=(27.6, 7.0))
    box_text([X(200.0), 376.4, X(224.2), 379.6], 'RESET', sec)
    for nm, x, t in (('grid_marker_back', 203.21, '\u2193<'), ('grid_marker_fwd', 220.85, '>\u2193')):
        rkey(K(nm), sec, 'Grid marker ' + ('back' if 'back' in nm else 'forward') + ' (Shift: halve / double BPM)', X(x), 391.94, 36, 12.96, 8.97,
             icon='arrow_left' if 'back' in nm else 'arrow_right', light=BLUE, note='blue |< and >| marker icons (render), drawn as arrows')
    box_text([X(198.0), 397.0, X(208.4), 400.0], '/2', sec); box_text([X(215.6), 397.0, X(226.0), 400.0], 'X2', sec)
    for nm, x, ic in (('param_left', 203.2, 'arrow_left'), ('param_right', 220.85, 'arrow_right')):
        rkey(K(nm), sec, 'Parameter ' + ('left' if 'left' in nm else 'right'), X(x), 411.87, 44, 12.96, 8.97, icon=ic, light=WHITE)
    text(X(212.0), 419.7, 26, 3.0, 'PARAMETER', sec, 2.3)
    xs = [73.97, 104.88, 135.77, 166.67]
    for nm, x, cap, ref, sub in zip(('hot_cue', 'loop', 'roll', 'slicer'), xs, ('HOT CUE', 'LOOP', 'ROLL', 'SLICER'), (40, 41, 42, 43), (None, 'AUTOLOOP', 'SAMPLER', 'SLICER LOOP')):
        c = rkey(K('pad_mode_' + nm), sec, f'Pad mode: {cap.title()}' + (f' / {sub.title()}' if sub else ''), X(x), 344.4, ref, 25.1, 9.2, cap=cap,
                 light=BLUE if nm == 'hot_cue' else WHITE, face=(22.7, 7.0))
        if sub: c['sublabel'] = sub; c['sublabel_gap_mm'] = 2.6
    text(X(83.3), 333.5, 44, 3.4, 'PERFORMANCE MODES', sec, 2.9, c='photo', src=TOPR, note='position and width from the top render: the guide artwork (original model) has it further left and smaller')
    PR('printed_line', [X(107.3), 333.3, X(179.2), 333.6], sec, color='#d9d9db', c='photo', src=TOPR)
    PR('printed_line', [X(61.5), 352.2, X(117.0), 352.5], sec, color='#d9d9db'); PR('printed_line', [X(123.5), 352.2, X(171.0), 352.5], sec, color='#d9d9db')
    for r, y in enumerate((372.99, 403.89)):
        for i, x in enumerate(xs):
            C(K(f'pad_{r * 4 + i + 1}'), sec, 'performance_pad', f'Performance pad {r * 4 + i + 1}', X(x), y, 39,
              w=24.92, d=24.92, top={'w': 21.93, 'd': 21.93}, h=3.5, shape='rounded_rect', style='unlit', cap_color='#262628', corner_r=1.6,
              light='RGB', photo_color=PAD_COLS[r][i],
              light_bar={'w': 16.3, 'd': 1.3, 'dy': -8.8, 'note': 'only a bar near the rear edge of each pad lights (press render, real photos)'},
              cf=conf(h='est', th=1.0))
    PR('brand_mark', [X(74.0), 139.5, X(166.0), 147.5], sec, note=('maker logo' if side == 'left' else 'model logo') + ' on the deck plate; not drawn', c='photo', src=TOPR)
    PR('screws', None, sec, screws_dark=[[r2(X(x)), y] for x, y in ((120.3, 133.4), (50.0, 181.5), (190.5, 181.5), (66.3, 317.2), (174.3, 317.2), (120.3, 354.85),
                                                                   (5.3, 135.2), (231.8, 135.2), (5.3, 266.0), (231.8, 266.0), (5.3, 392.0), (231.8, 417.8))],
       dia_mm=3.6, color='#1a1a1b', note='black screws on the deck plate (render, positions within 1 mm)', c='photo', src=TOPR)

deck('left'); deck('right')

# ---------------------------------------------------------------- front, rear, ends
def fc(cid, name, typ, x, z, ref, **kw):
    c = {'id': cid, 'name': name, 'type': typ, 'manual_ref': str(ref), 'x': x, 'z': z}
    c.update(kw); c['surface'] = 'front'
    c.setdefault('conf', conf('photo', 'photo', 'est', 1.0, 1.0, 0.5)); c.setdefault('src', FRONT)
    return c
FSRC = FRONT
front = {
    'size_mm': [W, TOPZ - FOOT_H], 'z_range': [FOOT_H, TOPZ],
    'note': 'the front fascia (z 39.5 to the top face) is three plates: brushed dark grey under each deck, black under the mixer; '
            'below it the base box is set back about 13 mm between the two front feet. Positions from the Amazon front render (3.33 px/mm, slight perspective).',
    'controls': [
        fc('front.headphones_6_35', 'Headphones 1/4 in (6.35 mm)', 'socket', 50.0, 57.0, 1, dia=15.0, protrude=5.0, style='trs_1_4', label='HEADPHONES', print_label=False),
        fc('front.headphones_3_5', 'Headphones 1/8 in (3.5 mm)', 'socket', 71.6, 53.6, 1, dia=6.0, protrude=0.8, style='mini_3_5'),
        fc('front.input_ch3', 'Channel 3 input selector (Engine/USB / Line 3)', 'switch', 267.8, 56.7, 2, w=8.3, hgt=7.5, d=7.5, shape='slide', protrude=3.0, label='3', print_label=False),
        fc('front.input_ch1', 'Channel 1 input selector (Engine/USB / Line 1)', 'switch', 312.2, 56.7, 2, w=8.3, hgt=7.5, d=7.5, shape='slide', protrude=3.0, label='1', print_label=False),
        fc('front.input_ch2', 'Channel 2 input selector (Engine/USB / Line 2)', 'switch', 415.8, 56.7, 2, w=8.3, hgt=7.5, d=7.5, shape='slide', protrude=3.0, label='2', print_label=False),
        fc('front.input_ch4', 'Channel 4 input selector (Engine/USB / Line 4)', 'switch', 461.3, 56.7, 2, w=8.3, hgt=7.5, d=7.5, shape='slide', protrude=3.0, label='4', print_label=False),
        fc('front.fader_start_left', 'Fader start left (off / on)', 'switch', 510.0, 56.7, 3, w=8.0, hgt=7.5, d=7.5, shape='slide', protrude=3.0),
        fc('front.xfader_contour', 'Crossfader contour', 'knob', 542.5, 61.7, 4, dia=10.5, skirt_dia=11.5, protrude=12.0, style='knob_pointer',
           conf=conf('photo', 'photo', 'photo', 1.0, 1.0, 2.0), note='printed dot scale round it; smooth (X) to sharp cut icons below'),
        fc('front.fader_start_right', 'Fader start right (off / on)', 'switch', 572.5, 56.7, 3, w=8.0, hgt=7.5, d=7.5, shape='slide', protrude=3.0),
    ],
    'prints': [
        {'kind': 'printed_box', 'rect_xz': [0.6, FOOT_H + 0.4, 238.3, TOPZ - 3.0], 'color': '#2b2b2d', 'note': 'left deck front, brushed dark grey', 'c': 'photo', 'src': FSRC},
        {'kind': 'printed_box', 'rect_xz': [490.5, FOOT_H + 0.4, 727.9, TOPZ - 3.0], 'color': '#2b2b2d', 'note': 'right deck front, brushed dark grey', 'c': 'photo', 'src': FSRC},
        {'kind': 'printed_box', 'rect_xz': [238.3, FOOT_H + 0.4, 490.5, TOPZ - 3.0], 'color': '#1a1a1b', 'note': 'mixer front, black', 'c': 'photo', 'src': FSRC},
        {'kind': 'printed_line', 'rect_xz': [52.5, 69.9, 73.5, 70.2], 'color': '#d9d9db', 'note': 'bracket over the two headphone jacks', 'c': 'photo', 'src': FSRC},
        {'kind': 'printed_text', 'x': 61.6, 'z': 73.0, 'text': 'HEADPHONES', 'c': 'photo', 'src': FSRC},
        {'kind': 'printed_text', 'x': 267.8, 'z': 71.5, 'text': '3', 'c': 'photo', 'src': FSRC}, {'kind': 'printed_text', 'x': 312.2, 'z': 71.5, 'text': '1', 'c': 'photo', 'src': FSRC},
        {'kind': 'printed_text', 'x': 415.8, 'z': 71.5, 'text': '2', 'c': 'photo', 'src': FSRC}, {'kind': 'printed_text', 'x': 461.3, 'z': 71.5, 'text': '4', 'c': 'photo', 'src': FSRC},
        {'kind': 'printed_text', 'x': 267.8, 'z': 65.0, 'text': 'USB \u2022  \u2022 LN3', 'c': 'photo', 'src': FSRC}, {'kind': 'printed_text', 'x': 312.2, 'z': 65.0, 'text': 'USB \u2022  \u2022 LN1', 'c': 'photo', 'src': FSRC},
        {'kind': 'printed_text', 'x': 415.8, 'z': 65.0, 'text': 'USB \u2022  \u2022 LN2', 'c': 'photo', 'src': FSRC}, {'kind': 'printed_text', 'x': 461.3, 'z': 65.0, 'text': 'USB \u2022  \u2022 LN4', 'c': 'photo', 'src': FSRC},
        {'kind': 'printed_text', 'x': 510.0, 'z': 71.0, 'text': 'FADER START L', 'c': 'photo', 'src': FSRC}, {'kind': 'printed_text', 'x': 542.5, 'z': 72.5, 'text': 'X FADER CONTOUR', 'c': 'photo', 'src': FSRC},
        {'kind': 'printed_text', 'x': 572.5, 'z': 71.0, 'text': 'FADER START R', 'c': 'photo', 'src': FSRC},
        {'kind': 'printed_text', 'x': 510.0, 'z': 49.8, 'text': 'OFF \u2022 \u2022 ON', 'c': 'photo', 'src': FSRC}, {'kind': 'printed_text', 'x': 572.5, 'z': 49.8, 'text': 'OFF \u2022 \u2022 ON', 'c': 'photo', 'src': FSRC},
        {'kind': 'brand_mark', 'rect_xz': [100.0, 57.0, 200.0, 68.0], 'note': 'maker logo on the left deck front; not drawn', 'c': 'photo', 'src': FSRC},
        {'kind': 'brand_mark', 'rect_xz': [615.0, 56.0, 700.0, 70.0], 'note': 'software logo on the right deck front; not drawn', 'c': 'photo', 'src': FSRC},
        {'kind': 'screws', 'x_list': [9.6, 120.6, 231.2, 246.7, 364.5, 482.0, 496.7, 596.4, 719.0], 'z': 49.5, 'c': 'photo', 'src': FSRC, 'note': 'drawn by extra.js'},
    ],
}
RR = [  # (id, name, type, x_rear_view, z, dia or (w,h), style, manual_ref, label)
    ('rear.kensington', 'Kensington lock slot', 'socket', 40.0, 58.8, (6.7, 3.0), 'kensington', 16, None),
    ('rear.power', 'Power button', 'button', 72.0, 59.7, 12.0, 'metal_bezel unlit', 2, 'POWER'),
    ('rear.ac_in', 'Power input (IEC C14, 100-240 V)', 'socket', 123.9, 29.5, (24.0, 17.0), 'iec ac_in', 1, None),
    ('rear.usb3', 'USB drive port 3', 'socket', 162.8, 32.2, (13.4, 6.2), 'usb_a blue', 3, 'USB'),
    ('rear.usb4', 'USB drive port 4', 'socket', 162.8, 23.6, (13.4, 6.2), 'usb_a blue', 3, None),
    ('rear.usb_b', 'USB-B computer port', 'socket', 182.2, 25.2, (12.0, 11.0), 'usb_b blue', 4, 'USB B'),
    ('rear.link', 'Link port (Ethernet RJ45)', 'socket', 220.3, 25.6, (16.0, 14.0), 'rj45 link', 5, 'LINK'),
    ('rear.zone_r', 'Zone out R (XLR, balanced)', 'socket', 282.8, 23.6, 22.0, 'xlr_male', 6, None),
    ('rear.zone_l', 'Zone out L (XLR, balanced)', 'socket', 310.5, 23.6, 22.0, 'xlr_male', 6, 'ZONE OUT'),
    ('rear.booth_r', 'Booth out R (XLR, balanced)', 'socket', 337.8, 23.6, 22.0, 'xlr_male', 7, None),
    ('rear.booth_l', 'Booth out L (XLR, balanced)', 'socket', 365.3, 23.6, 22.0, 'xlr_male', 7, 'BOOTH OUT'),
    ('rear.main_xlr_r', 'Main out R (XLR, balanced)', 'socket', 392.8, 23.6, 22.0, 'xlr_male', 8, None),
    ('rear.main_xlr_l', 'Main out L (XLR, balanced)', 'socket', 420.3, 23.6, 22.0, 'xlr_male', 8, 'MAIN OUT'),
    ('rear.stereo_mono', 'Stereo / Mono switch', 'switch', 440.2, 17.8, (4.6, 8.0), 'slide', 10, None),
    ('rear.main_rca_l', 'Main out L (RCA, unbalanced)', 'socket', 453.75, 31.9, 9.5, 'rca_white', 9, None),
    ('rear.main_rca_r', 'Main out R (RCA, unbalanced)', 'socket', 453.75, 17.3, 9.5, 'rca_red', 9, None),
    ('rear.line4_l', 'Line 4 in L (RCA, phono / line)', 'socket', 474.4, 31.9, 9.5, 'rca_white', 12, 'LINE 4'),
    ('rear.line4_r', 'Line 4 in R (RCA, phono / line)', 'socket', 474.4, 17.3, 9.5, 'rca_red', 12, None),
    ('rear.line4_phono', 'Line 4 phono / line switch', 'switch', 490.6, 17.8, (4.6, 8.0), 'slide', 13, None),
    ('rear.line2_l', 'Line 2 in L (RCA)', 'socket', 504.2, 31.9, 9.5, 'rca_white', 11, 'LINE 2'),
    ('rear.line2_r', 'Line 2 in R (RCA)', 'socket', 504.2, 17.3, 9.5, 'rca_red', 11, None),
    ('rear.line1_l', 'Line 1 in L (RCA)', 'socket', 525.3, 31.9, 9.5, 'rca_white', 11, 'LINE 1'),
    ('rear.line1_r', 'Line 1 in R (RCA)', 'socket', 525.3, 17.3, 9.5, 'rca_red', 11, None),
    ('rear.line3_l', 'Line 3 in L (RCA, phono / line)', 'socket', 546.25, 31.9, 9.5, 'rca_white', 12, 'LINE 3'),
    ('rear.line3_r', 'Line 3 in R (RCA, phono / line)', 'socket', 546.25, 17.3, 9.5, 'rca_red', 12, None),
    ('rear.ground', 'Grounding terminal', 'terminal', 562.8, 40.5, 6.5, 'ground', 14, None),
    ('rear.line3_phono', 'Line 3 phono / line switch', 'switch', 562.0, 17.8, (4.6, 8.0), 'slide', 13, None),
    ('rear.mic2', 'Mic 2 input (XLR / 1/4 in combo)', 'socket', 586.25, 25.6, 24.0, 'combo', 15, '2'),
    ('rear.mic1', 'Mic 1 input (XLR / 1/4 in combo)', 'socket', 613.9, 25.6, 24.0, 'combo', 15, '1'),
]
rear_controls = []
for cid, name, typ, xr, z, sz, st, ref, lab in RR:
    c = {'id': cid, 'name': name, 'type': typ, 'manual_ref': str(ref), 'x': r2(W - xr), 'x_rear_view': xr, 'z': z}
    if isinstance(sz, tuple):
        c['w'], c['hgt'] = sz
        if st.startswith('usb_a'): c['opening'] = {'w': 12.0, 'hgt': 4.6}
        if st.startswith('usb_b'): c['opening'] = {'w': 8.5, 'hgt': 7.8}
        if typ == 'switch': c.update({'d': sz[1], 'shape': 'slide', 'protrude': 3.0, 'orientation': 'vertical'})
    else: c['dia'] = sz
    c['style'] = st; c['surface'] = 'rear'
    if typ in ('socket', 'terminal'): c['protrude'] = 1.6
    if typ == 'terminal': c['protrude'] = 8.0
    if typ == 'button': c['protrude'] = 2.5; c['light'] = None; c['ring_outer_dia'] = 18.0
    if lab: c['label'] = lab; c['print_label'] = False
    c['conf'] = conf('photo', 'photo', 'est', 0.8, 1.0, 0.5); c['src'] = REAR
    rear_controls.append(c)
RV = lambda a, z0, b, z1: [a, z0, b, z1]
rear = {
    'size_mm': [W, TOPZ - 5.0], 'z_range': [5.0, TOPZ],
    'note': 'the upper shell rear face runs from z 50 to the top face across the I/O bay and from z 39.5 at the ends (chamfered between); '
            'the I/O panel below it (z 5 to 50, rear-view x 89 to 642) is flush with the shell. Behind the screen well the shell top drops to z 64.5. '
            'Positions from the press rear render (6.37 px/mm); the guide page 11 rear drawing gives the same order.',
    'controls': rear_controls,
    'io_panel': {'x_rear_view': [80.5, 650.3], 'z': [5.0, 50.0], 'chamfer_mm': 9.0, 'color': '#38383b', 'c': 'photo', 'src': REAR,
                 'note': 'lighter grey I/O panel; the shell above it ends at z 50 and steps down to z 39.5 over the end feet with 9 mm chamfers'},
    'prints': [
        {'kind': 'printed_text', 'x_rear_view': 72.0, 'z': 72.0, 'text': 'POWER', 'c': 'photo', 'src': REAR},
        {'kind': 'printed_pattern', 'rect_xz_rear_view': [116.7, 56.4, 229.0, 75.6], 'rows': 3, 'cols': 19, 'slot_mm': [2.6, 5.0],
         'note': 'vent: 19 columns x 3 rows of rounded slots, 6.0 mm pitch (render)', 'c': 'photo', 'src': REAR},
        {'kind': 'printed_text', 'x_rear_view': 123.9, 'z': 15.2, 'text': ['AC IN  100V-240V', '50/60Hz  1.5A'], 'c': 'photo', 'src': REAR},
        {'kind': 'label_groups', 'z': 38.0, 'size': 2.7, 'groups': [
            {'text': 'USB', 'x_rear_view': 162.8}, {'text': 'USB B', 'x_rear_view': 182.2}, {'text': 'LINK', 'x_rear_view': 220.3},
            {'text': '(BALANCED)', 'x_rear_view': 406.4, 'z': 38.6}, {'text': '(UNBALANCED)', 'x_rear_view': 439.7, 'z': 38.6},
            {'text': 'LINE 4', 'x_rear_view': 483.0}, {'text': 'LINE 2', 'x_rear_view': 512.8}, {'text': 'LINE 1', 'x_rear_view': 533.1}, {'text': 'LINE 3', 'x_rear_view': 554.2}],
         'note': 'legends above the sockets', 'c': 'photo', 'src': REAR},
        {'kind': 'label_groups', 'z': 8.0, 'size': 3.4, 'groups': [
            {'text': 'ZONE OUT', 'x_rear_view': 296.6}, {'text': 'BOOTH OUT', 'x_rear_view': 351.9}, {'text': 'MAIN OUT', 'x_rear_view': 421.0},
            {'text': 'INPUT', 'x_rear_view': 515.8}, {'text': 'MICROPHONE', 'x_rear_view': 600.0}],
         'note': 'group legends under the sockets', 'c': 'photo', 'src': REAR},
        {'kind': 'label_groups', 'z': 34.2, 'size': 2.6, 'groups': [
            {'text': 'R', 'x_rear_view': 292.8}, {'text': 'L', 'x_rear_view': 320.2}, {'text': 'R', 'x_rear_view': 347.8}, {'text': 'L', 'x_rear_view': 375.3},
            {'text': 'R', 'x_rear_view': 402.8}, {'text': 'L', 'x_rear_view': 430.3},
            {'text': 'L', 'x_rear_view': 461.6, 'z': 31.9}, {'text': 'R', 'x_rear_view': 461.6, 'z': 17.3}, {'text': 'L', 'x_rear_view': 482.5, 'z': 31.9}, {'text': 'R', 'x_rear_view': 482.5, 'z': 17.3},
            {'text': 'L', 'x_rear_view': 512.0, 'z': 31.9}, {'text': 'R', 'x_rear_view': 512.0, 'z': 17.3}, {'text': 'L', 'x_rear_view': 533.1, 'z': 31.9}, {'text': 'R', 'x_rear_view': 533.1, 'z': 17.3},
            {'text': 'L', 'x_rear_view': 554.1, 'z': 31.9}, {'text': 'R', 'x_rear_view': 554.1, 'z': 17.3},
            {'text': '3', 'x_rear_view': 172.7, 'z': 32.2}, {'text': '4', 'x_rear_view': 172.7, 'z': 23.6}, {'text': '2', 'x_rear_view': 597.5, 'z': 36.1}, {'text': '1', 'x_rear_view': 624.8, 'z': 36.1},
            {'text': 'STEREO', 'x_rear_view': 440.2, 'z': 24.1}, {'text': 'MONO', 'x_rear_view': 440.2, 'z': 11.6},
            {'text': 'LINE', 'x_rear_view': 489.7, 'z': 24.1}, {'text': 'PHONO', 'x_rear_view': 487.5, 'z': 11.6},
            {'text': 'LINE', 'x_rear_view': 561.4, 'z': 24.1}, {'text': 'PHONO', 'x_rear_view': 559.2, 'z': 11.6}],
         'note': 'channel and switch-position legends', 'c': 'photo', 'src': REAR},
        {'kind': 'printed_lines', 'x_rear_view': [147.2, 196.9, 267.8, 324.1, 379.1, 465.9, 495.2, 516.25, 538.75, 568.0], 'z': [9.5, 41.0],
         'note': 'dotted separators between socket groups', 'c': 'photo', 'src': REAR},
        {'kind': 'brand_mark', 'rect_xz_rear_view': [570.0, 64.0, 720.0, 78.0], 'note': 'maker logo on the shell rear; not drawn', 'c': 'photo', 'src': REAR},
        {'kind': 'brand_mark', 'rect_xz_rear_view': [653.0, 49.0, 720.0, 56.0], 'note': 'model logo on the shell rear; not drawn', 'c': 'photo', 'src': REAR},
        {'kind': 'screws', 'x_rear_view_list': [[102.5, 18.6], [150.8, 27.2], [260.3, 27.2]], 'note': 'drawn by extra.js', 'c': 'photo', 'src': REAR},
    ],
    'screen_rear': {'note': 'back of the raised screen: flat black, maker logo near the top edge, two hinge blocks at the bottom (x 252-296 and 431-474, z 66-83) and a U-shaped wire kickstand',
                    'hinge_blocks_x': [[252.0, 296.0], [431.0, 474.0]], 'kickstand_x': [297.0, 428.0], 'c': 'photo', 'src': REAR},
}
END_NOTE = ('upper shell z 39.5 to the top face over the full depth; below it a corner foot at each end (z 0 to 39.5) and, between them, '
            'the end wing of the base box (y 84 to 347, z 6 to 39.5, sloped ends) with slanted vent slots (y 99 to 234, z 10 to 25; sibling side render)')
left_panel = {'size_mm': [D, TOPZ], 'controls': [], 'note': END_NOTE, 'prints': [
    {'kind': 'brand_mark', 'rect_yz': [150.0, 52.0, 280.0, 70.0], 'note': 'maker lettering on the end face (sibling side render; also seen on this model in the fold render); not drawn', 'c': 'photo', 'src': SIDE_SD}]}
right_panel = {'size_mm': [D, TOPZ], 'controls': [], 'note': END_NOTE, 'prints': [
    {'kind': 'brand_mark', 'rect_yz': [150.0, 52.0, 280.0, 70.0], 'note': 'maker lettering on the end face (sibling render); not drawn', 'c': 'photo', 'src': 'raw/photos-retailer/sibling-prime4_zzounds-DENPRIME4_DDJ-Prime-4-Right-SU-WR.jpg'}]}

# ---------------------------------------------------------------- body
V = lambda v, c, src, note=None, **kw: dict({'v': v, 'c': c, 'src': src}, **({'note': note} if note else {}), **kw)
AMZ = 'raw/pages/amazon_B0C85GXWZV.txt'
body = {
    'published': {
        'width_mm': V(728.47, 'pub', SPEC2, '28.68 in; guide technical data'),
        'depth_mm': V(496.82, 'pub', SPEC2, '19.56 in; see conflicts: the body itself measures about 428 mm'),
        'height_mm': V(103.63, 'pub', SPEC2, '4.08 in; matches the knob tops with the screen folded (top face 83.5 + about 19 mm knobs)'),
        'weight_kg': V(9.7, 'pub', SPEC2, '21.34 lb / 9.7 kg'),
        'conflicts': [
            'Depth: the guide gives 496.82 mm (19.56 in) but the body measures 427.8 mm on the drawing (scaled by the published width), 429.6 mm on the press top render '
            '(width/depth 0.5898) and about 428 mm on the sibling side renders. With the screen folded flat its housing reaches 53 to 55 mm behind the body '
            '(drawing and underside render), giving about 483 mm. The remaining 14 mm is not explained; both figures are kept.',
            'Height: 4.08 in / 103.63 mm (guide), 4.11 in (Amazon, raw/pages/amazon_B0C85GXWZV.txt lines 199-200), 4.1 in (Perfect Circuit lines 47-48), '
            '104 mm (bonedo, review line 347). The raised screen reaches about 170 mm above the desk (rear render); the published height excludes it.',
            'Weight: 21.34 lb / 9.7 kg (guide, Musician\'s Friend lines 140-141, Perfect Circuit, Equipboard lines 172-175) against 21.8 lb (Amazon line 199-200). '
            'The Prime 4 G2 FAQ gives 9.9 kg for the later model (not this one).',
        ],
    },
    'measured': {
        'top_face_width_mm': V(728.47, 'drw', DRW, 'the drawing is scaled so the outer width equals the published 28.68 in'),
        'top_face_depth_mm': V(427.78, 'drw', DRW, 'rear edge to front edge of the body (outer drawing line), with the y factor 1.591465 mm/pt; '
                                                   'press top render 429.6 mm; sibling side renders about 428 mm'),
        'top_face_above_desk_mm': V(TOPZ, 'photo', REAR, 'rear render 82.5 mm, Amazon front render 83, sibling side renders 83.4 to 83.7; tol 1.5 mm'),
        'upper_shell_bottom_mm': V(FOOT_H, 'photo', FRONT, 'front fascia and end walls stop at z 39.5 to 40; the feet reach up to it'),
        'screen_well': {'x0': 239.0, 'x1': 489.46, 'y0': 0.0, 'y1': 129.32, 'floor_z': 64.5, 'c': 'drw', 'src': DRW,
                        'note': 'pocket the screen folds into, open at the rear; floor height from the rear render (photo)'},
        'base_mm': {'z0': 6.0, 'z1': FOOT_H, 'main': {'x0': 60.0, 'x1': 668.5, 'y0': 0.5, 'y1': 414.5},
                    'wings': {'y0': 84.0, 'y1': 347.0, 'x_out': 10.0, 'slope_mm': 9.0, 'vents': {'y0': 99.0, 'y1': 234.0, 'z0': 10.0, 'z1': 25.0, 'pitch_mm': 13.4, 'slant_deg': 45}},
                    'c': 'photo', 'src': UNDER,
                    'note': 'base box under the shell: the rear I/O panel is its flush rear face; set back about 13 mm at the front (side and front renders); '
                            'end wings with slanted vents between the feet (sibling side render, underside render). Tol about 4 mm.'},
        'screen_tilt_deg': V(SCREEN_TILT, 'photo', REAR, 'raised screen: rear-top 170 mm above the desk (rear render) and about 35 mm behind the body (top render); sibling side render 34 deg; not published'),
        'screen_top_above_desk_mm': V(170.0, 'photo', REAR),
        'scale_checks': [
            'Drawing: all circles are 1.0161x wider than tall (non-uniform placement); with x scaled to the published width and y by the same circle ratio, every round key and knob measures round.',
            'Depth: 427.8 mm on the drawing against 429.6 mm on the press top render (0.4 %) and about 428 mm on the sibling side renders.',
            'Press top render (5000 x 3000, 5.977 px/mm) overlays the drawing within about 0.5 mm over the whole top (verification/).',
            'Fader scales: channel 45.0 mm, crossfader 45.0 mm, pitch 99.4 mm (consistent with 45 / 45 / 100 mm parts; no published travel).',
            'Screen: glass 239.8 x 158.7 mm against a 10.1 in 216 x 139 mm active area (guide): 12 mm border at the sides, 10 to 20 mm at top and bottom.',
            'Jog display: 40 mm image window inside a 68 mm bezel; published 2.2 in (56 mm) diagonal display (the round glass shows only part of it).',
            'Platter: 160 mm outer rim, 140 mm touch top (render radial profile); third-party reviews say the touch top is about 10 % larger than the original.',
        ],
    },
    'silhouette_top': {'shape': 'rectangle with a screen well open at the rear centre', 'corner_radius_mm': V(5.3, 'drw', DRW),
                       'screen_when_folded': {'x0': 241.6, 'x1': 486.9, 'y0': -53.3, 'y1': 128.0, 'c': 'drw', 'src': DRW}},
    'modules': [
        {'id': 'mic_fx1', 'rect': [3.67, 5.98, 236.95, 129.3], 'color': '#323234', 'r': 2.0, 'note': 'mid-grey textured plate: mic channels and FX 1'},
        {'id': 'screen_well', 'rect': [239.0, 0.99, 489.46, 129.32], 'color': '#0c0c0d', 'note': 'screen well (a pocket, see body.measured.screen_well)'},
        {'id': 'media_fx2', 'rect': [491.48, 5.98, 724.76, 129.3], 'color': '#323234', 'r': 2.0, 'note': 'main / zone / booth, SD and USB 1-2, FX 2'},
        {'id': 'deck_left', 'rect': [3.65, 130.57, 236.96, 423.66], 'color': '#2b2b2d', 'note': 'brushed dark-grey deck plate', 'pcb': 'top left PCB TWPC16A02702 (3p)'},
        {'id': 'mixer', 'rect': [239.0, 130.57, 489.46, 423.66], 'color': '#111112', 'note': 'black mixer plate', 'pcb': 'mixer PCB TWPC16A02802 (3p)'},
        {'id': 'deck_right', 'rect': [491.46, 130.57, 724.77, 423.66], 'color': '#2b2b2d', 'note': 'the right deck is the left deck moved 487.81 mm right, not mirrored', 'pcb': 'top right PCB TWPC16A02602 (3p)'},
    ],
    'seams': [{'x': 237.98, 'y0': 0.0, 'y1': 427.78, 'width_mm': 1.4}, {'x': 490.47, 'y0': 0.0, 'y1': 427.78, 'width_mm': 1.4},
              {'y': 129.95, 'x0': 0.0, 'x1': 237.98, 'width_mm': 1.2}, {'y': 129.95, 'x0': 490.47, 'x1': W, 'width_mm': 1.2}],
    'end_caps': None,
    'front_fascia': {'z0': FOOT_H, 'z1': TOPZ, 'note': 'brushed dark-grey fronts under the decks, black front under the mixer', 'c': 'photo', 'src': FRONT},
    'feet': {
        'count': 4, 'shape': 'four tall round two-tier pucks at the corners; groove at z 28',
        'diameter_mm': V(69.0, 'photo', FRONT, 'front render 68.8, rear render 70, side render 68 to 70'),
        'height_mm': V(FOOT_H, 'photo', SIDE_SD, 'from the desk to the shell (sibling side render 38.3 to 39; this model front render 40)'),
        'groove_z_mm': 28.0,
        'centres_mm': [{'x': 50.0, 'y': 47.5}, {'x': 678.47, 'y': 47.5}, {'x': 50.0, 'y': 381.0}, {'x': 678.47, 'y': 381.0}],
        'conf': {'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 3.0, 'size': 2.0}}, 'src': FRONT,
        'finish': 'matte black (this model; silver on the original per DJ TechTools-style review, raw/pages/news_digitaldjtips_prime-4-plus.txt line 35)',
    },
    'underside': {'note': 'flat base plate with vents on the end wings, a rating label in the centre, a removable 2.5 in SATA drive cover (about 122 x 91 mm at x 505-627, y 213-304) '
                          'and two round embossed areas (about 44 mm) on the centre line at y 90 and 307 (not feet: nothing shows below the base in the front render)', 'c': 'photo', 'src': UNDER},
    'side_insets': [],
    'top_plate_finish': {'decks': 'brushed dark-grey (fine horizontal streaks; extra.js adds them)', 'mixer': 'matte black', 'mic_fx_modules': 'mid-grey textured with a black glass FX band',
                         'screen_well': 'black', 'c': 'photo', 'src': TOPR},
    'engine': {'body_color': '#161617', 'top_color': '#161617', 'face_color': '#1a1a1b', 'legend_color': '#e8e8ea', 'legend_dim_color': '#a2a3a7',
               'top_roughness': 0.72, 'body_roughness': 0.65,
               'note': 'renderer hints only; extra.js adds the base box and wings, the screen well, the hinged screen with its kickstand, the rear I/O panel, '
                       'foot grooves, pad light bars, jog fins, brushed deck streaks, dark screws, USB dust flaps and centred 3-position switches'},
}

materials = [
    {'part': 'housing (upper shell and base)', 'material': {'v': 'metal chassis with plastic shell (not confirmed)', 'c': 'est', 'src': TOPR}, 'finish': 'matte black', 'color': '#111112'},
    {'part': 'deck plates', 'material': {'v': 'brushed-look plate', 'c': 'photo', 'src': TOPR}, 'finish': 'fine horizontal brushing, dark grey', 'color': '#2b2b2d'},
    {'part': 'mic / FX modules', 'material': {'v': 'not confirmed', 'c': 'est', 'src': TOPR}, 'finish': 'mid-grey fine texture', 'color': '#323234'},
    {'part': 'mixer plate', 'material': {'v': 'not confirmed', 'c': 'est', 'src': TOPR}, 'finish': 'matte black', 'color': '#111112'},
    {'part': 'platters', 'material': {'v': 'plastic touch top, lit ring', 'c': 'photo', 'src': TOPR}, 'finish': 'satin black, blue-white lit edge ring', 'color': '#1b1b1c'},
    {'part': 'knobs', 'material': {'v': 'rubberised plastic', 'c': 'est', 'src': TOPR}, 'finish': 'black, ribbed; grey caps on level / main / zone / booth', 'color': '#1e1e20'},
    {'part': 'pads', 'material': {'v': 'rubber', 'c': 'est', 'src': TOPR}, 'finish': 'dark grey with an RGB light bar near the rear edge', 'color': '#262628'},
    {'part': 'cue / play keys', 'material': {'v': 'rubber (plastic on the original)', 'c': '3p', 'src': DDJT, 'note': 'line 39; spare parts TWRU0710623001 / 003 "Rubber Button"'}, 'finish': 'black with lit frame', 'color': '#262628'},
    {'part': 'feet', 'material': {'v': 'not confirmed', 'c': 'est', 'src': FRONT}, 'finish': 'matte black (silver on the original)', 'color': '#1a1a1b'},
    {'part': 'screen', 'material': {'v': 'glass touch screen in a plastic housing', 'c': 'photo', 'src': TOPR}, 'finish': 'gloss glass, matte black housing', 'color': '#121213'},
]

S = lambda v, src=SPEC, c='pub', note=None: V(v, c, src, note)
specs = {
    'release': {'announced': S('2023-06-14', CROSS, '3p', 'crossfader.co.uk launch article dated 14th June 2023 (line 21); djhookup lists "Released: Jun 15, 2023" (line 31)'),
                'on_sale': S('2023-06-29', DDJT, '3p', 'available from 29 June (line 79)')},
    'price': [S('$2199 / EUR 2599 / GBP 2299', DDJT, '3p', 'launch prices, line 79; DJ Mag line 50 gives the same'),
              S('$2,199.99', 'raw/pages/review_djhookup_prime-4-plus.txt', '3p', 'line 30'),
              S('2.035,00 EUR', 'raw/pages/review_bonedo_prime-4-plus-test.txt', '3p', 'street price on the review, line 336')],
    'software': [S('Engine DJ OS (standalone)', SPEC), S('Serato DJ Pro (unlocked in computer mode)', PP, note='product page line 84'),
                 S('VirtualDJ (paid licence)', PP, note='product page line 84'),
                 S('Algoriddim djay: not confirmed', 'raw/pages/enginedj_engine-os_release-notes_all-versions.txt', '3p',
                   'only Engine OS "OmniSource support for djay" libraries (release notes line 77); no controller support for djay in the saved pages')],
    'decks': 4, 'channels': 4,
    'pads': S('8 per deck: Hot Cue, Loop / Auto Loop, Roll / Sampler, Slicer / Slicer Loop', GUIDE + '#page=9', note='guide items 39-43; sublabels from the render'),
    'jog': {'touch': 'capacitive', 'display_in': S(2.2, SPEC2), 'measured_mm': V(160.0, 'drw', DRW, 'outer rim; touch top 140 mm (render)'),
            'change': V('about 10 % more touch surface than the original', '3p', CROSS, 'line 85; bonedo review line 351 "10 % größere Jogwheels"')},
    'displays': {'main': S('10.1 in / 257 mm LED-backlit colour touch screen, 216 x 139 mm', SPEC2), 'jog': S('2.2 in / 56 mm colour display in each platter', SPEC2),
                 'fx': S('black & white OLED, 128 x 32 px', SPEC2)},
    'faders': {'channel_mm': V(45.0, 'drw', DRW, 'printed scale; no published travel'), 'crossfader_mm': V(45.0, 'drw', DRW), 'pitch_mm': V(99.4, 'drw', DRW)},
    'fx': [S('Sweep FX: Filter, Echo, Wash, Noise', GUIDE + '#page=7', note='item 21'), S('two BPM FX units (FX 1 / FX 2) with OLED displays', GUIDE + '#page=10', note='items 47-54')],
    'audio': {
        'bit_depth': S('24 bit, 44.1 kHz'), 'frequency_response': S('20 Hz - 20 kHz (+/- 1 dB)'), 'dynamic_range': S('> 117 dB (A-weighted)'),
        'snr': S('> 93 dB (A-weighted)'), 'headroom': S('line > 15 dB, mic > 20 dB, outputs > 20 dB'), 'channel_separation': S('< -90 dB (1 kHz, unity)'),
        'thd': S('line / phono < 0.01 %, mic < 0.02 % (1 kHz, unity)'), 'mic_input': S('-40 dBu unity, -60 dBu minimum'),
        'line_input': S('+15 dBV (minimum) / 0 dBV (maximum), as printed in the guide'),
        'main_balanced': S('+24 dBu max, +4 dBu unity'), 'main_unbalanced': S('+20 dBu max, 0 dBu unity'), 'zone': S('+24 dBu max, +4 dBu unity'),
        'booth': S('+24 dBu max, +4 dBu unity'), 'headphones': S('< 150 mW @ 40 ohm')},
    'media': S('SD/SDHC/SDXC, USB mass storage, 2.5 in internal SATA bay; exFAT, FAT32'),
    'network': {'wifi': S('2.4 / 5 GHz 802.11a/b/g/n/ac, +17 dBm', SPEC2), 'bluetooth': S('4.0, 4.2, 5.0', SPEC2),
                'streaming': V('Amazon Music Unlimited added on this model via an on-board security chip; also Beatport, Beatsource, TIDAL, SoundCloud Go+, Dropbox', '3p', CROSS, 'lines 75-77')},
    'power': {'input': S('IEC, 100-240 VAC 50/60 Hz, 38-39 W', SPEC2), 'rear_label': V('AC IN 100V-240V 50/60Hz 1.5A', 'photo', REAR)},
    'box_contents': {'v': 'not checked', 'c': 'est', 'src': None},
    'variants': 'PRIME 4+ WHITE (announced 2024-05-02): same unit in a white finish',
}
io = [
    {'panel': 'front', 'id': 'front.headphones_6_35', 'type': 'trs_6_35', 'role': 'headphones', 'count': 1},
    {'panel': 'front', 'id': 'front.headphones_3_5', 'type': 'trs_3_5', 'role': 'headphones', 'count': 1},
    {'panel': 'front', 'id': 'front.input_ch*', 'type': 'slide_2pos', 'role': 'channel input selectors (Engine/USB or Line)', 'count': 4},
    {'panel': 'front', 'id': 'front.fader_start_*', 'type': 'slide_2pos', 'role': 'fader start left / right', 'count': 2},
    {'panel': 'front', 'id': 'front.xfader_contour', 'type': 'pot', 'role': 'crossfader curve', 'count': 1},
    {'panel': 'rear', 'id': 'rear.ac_in', 'type': 'iec_c14', 'role': 'mains power', 'count': 1},
    {'panel': 'rear', 'id': 'rear.power', 'type': 'push_button', 'role': 'power', 'count': 1},
    {'panel': 'rear', 'id': 'rear.kensington', 'type': 'kensington', 'role': 'security slot', 'count': 1},
    {'panel': 'rear', 'id': 'rear.usb3/usb4', 'type': 'usb_a', 'role': 'USB drives / LC6000 controllers', 'count': 2},
    {'panel': 'rear', 'id': 'rear.usb_b', 'type': 'usb_b', 'role': 'computer (MIDI)', 'count': 1},
    {'panel': 'rear', 'id': 'rear.link', 'type': 'rj45', 'role': 'Ethernet / StageLinQ', 'count': 1},
    {'panel': 'rear', 'id': 'rear.zone_*', 'type': 'xlr_male', 'role': 'zone out, balanced', 'count': 2},
    {'panel': 'rear', 'id': 'rear.booth_*', 'type': 'xlr_male', 'role': 'booth out, balanced', 'count': 2},
    {'panel': 'rear', 'id': 'rear.main_xlr_*', 'type': 'xlr_male', 'role': 'main out, balanced', 'count': 2},
    {'panel': 'rear', 'id': 'rear.main_rca_*', 'type': 'rca_pair', 'role': 'main out, unbalanced', 'count': 1},
    {'panel': 'rear', 'id': 'rear.stereo_mono', 'type': 'slide_2pos', 'role': 'main stereo / mono', 'count': 1},
    {'panel': 'rear', 'id': 'rear.line1/2', 'type': 'rca_pair', 'role': 'line inputs', 'count': 2},
    {'panel': 'rear', 'id': 'rear.line3/4', 'type': 'rca_pair', 'role': 'phono / line inputs', 'count': 2},
    {'panel': 'rear', 'id': 'rear.line3/4_phono', 'type': 'slide_2pos', 'role': 'phono / line select', 'count': 2},
    {'panel': 'rear', 'id': 'rear.ground', 'type': 'ground_post', 'role': 'turntable ground', 'count': 1},
    {'panel': 'rear', 'id': 'rear.mic1/mic2', 'type': 'xlr_trs_combo', 'role': 'microphone inputs', 'count': 2},
    {'panel': 'top', 'id': 'media_fx2.usb1/usb2', 'type': 'usb_a', 'role': 'USB drives (with dust flaps)', 'count': 2},
    {'panel': 'top', 'id': 'media_fx2.sd_slot', 'type': 'sd', 'role': 'SD / SDHC / SDXC', 'count': 1},
    {'panel': 'bottom', 'id': 'underside.sata_bay', 'type': 'sata_2_5', 'role': '2.5 in internal drive bay (cover on the underside)', 'count': 1},
]
internals = {
    'known': [
        {'v': '10.1 in CTP screen assembly TWOT9138MD-8T; display 10.1 in CTP+TFT TWOT9569MD-T', 'c': '3p', 'src': IP, 'note': 'lines 5 and 13'},
        {'v': 'front PCB TWPC22C00501; rear PCB TWPC20C02401; mixer PCB TWPC16A02802; top left PCB TWPC16A02702; top right PCB TWPC16A02602', 'c': '3p', 'src': IP, 'note': 'lines 6, 10, 14, 17, 18'},
        {'v': 'wheel base PT1110801; wheel lamp PT11107118; wheel frame (painted) PT1110710803; wheel plate (display) NP311DAM121; wheel LCD TFTVT035A-KN03', 'c': '3p', 'src': IP, 'note': 'lines 12, 15, 19-21'},
        {'v': 'rubber PLAY / CUE button assemblies TWRU0710623003 / TWRU0710623001; channel cue rubber button PT1110625672; USB dust cover PT1130134; display plate NP211DAM71', 'c': '3p', 'src': IP, 'note': 'lines 7, 8, 11, 16, 24'},
        {'v': 'mains cord PW63200UC01', 'c': '3p', 'src': IP, 'note': 'line 4'},
        {'v': 'original model: power supply SPSEP10651900, rubber foot RU0730609, fader and pot parts (see the sibling spare-parts page)', 'c': '3p', 'src': IP4},
        {'v': 'processor: the community thread on the original model points to a Rockchip RK3288 quad-core module (not confirmed for this model)', 'c': '3p',
         'src': 'raw/pages/enginedj-community_23985_prime-4-multicore-processor-specs.txt', 'note': 'lines 28 and 47'},
        {'v': 'an on-board security chip was added for Amazon Music streaming', 'c': '3p', 'src': CROSS, 'note': 'line 77'},
    ],
    'under_fader_plate': 'channel faders sit on the mixer PCB under the black mixer plate; the crossfader under its own screwed plate (four hex screws on top)',
    'not_known': ['FCC ID and label text (underside label unreadable at 2560 px)', 'RAM and storage size', 'exact screw count inside', 'fader part numbers for this model'],
}
models_3d = {'exact': None, 'nearest': [
    {'v': 'a user-made model of the original 4-deck unit exists on a 3D-model sharing site (recorded in the download run, not opened)', 'c': '3p', 'src': 'raw/NOT-FOUND.md'}],
    'note': 'no 3D model was downloaded, imported or traced (brief)', 'technique_refs': 'engine display part; model/extra.js for the hinged screen, the well and the base'}

src = json.load(open(os.path.join(HERE, 'raw', 'sources.json')))
reference_files = []
for e in src:
    if not e.get('file'): continue
    r = {k: e.get(k) for k in ('file', 'url', 'page_url', 'kind', 'view', 'source_type', 'owner', 'pixels', 'notes') if e.get(k) is not None}
    r['file'] = 'raw/' + r['file'] if not r['file'].startswith('raw/') else r['file']
    reference_files.append(r)
used = {GUIDE: 'measuring source: page 6 vector top drawing (23,438 paths), pages 6-10 control list, page 11 front/rear list, pages 101-102 specs',
        TOPR: 'best straight-on top of this model: labels, colours, verification overlay, camera solve', REAR: 'rear: every socket, heights, screen height',
        FRONT: 'front: headphone jacks, switches, contour knob, feet', UNDER: 'feet, base, SATA cover', FOLD: '3/4 maker view (screen folded): camera solve',
        SIDE_SD: 'sibling side view: feet, base wings, vents, heights', SIDE_SU: 'sibling side view with screen up: screen tilt and thickness', REAL: 'real photo: camera solve'}
for r in reference_files:
    if r['file'] in used: r['used_for'] = used[r['file']]
reference_links = [
    {'url': e.get('url') or e.get('page_url'), 'kind': e.get('kind'), 'owner': e.get('owner'), 'notes': e.get('notes')}
    for e in src if not e.get('file') and (e.get('url') or e.get('page_url'))
]
gaps = [
    'Published depth 496.82 mm does not match the 428 mm body or the 483 mm with the screen folded; not resolved.',
    'Screen tilt (32 deg in the maker renders, about 12 deg in the real review photo: the stand has several settings), hinge position and housing thickness (13 mm) are fitted to renders, not published.',
    'No straight side view of this model: ends, feet and base wings come from the original model\'s side renders (same chassis per the guide and reviews).',
    'The drawing artwork is labelled for the original model; positions were all checked on this model\'s top render, labels and colours taken from it.',
    'Knob, key and fader-cap heights are estimates (knob tops about 100 mm above the desk in the rear render).',
    'Base box inset, wing outline and vent positions are read from a perspective underside render and a sibling side render (tol about 4 mm).',
    'Front socket and switch positions come from a front render with slight perspective (tol about 1 mm).',
    'Pad light-bar colours are the render defaults, not a fixed scheme.',
    'Jog fin count (24), twist and depth are estimated from the 3/4 render.',
]

dossier = {
    'schema_version': '1.1', 'id': 'prime-4-plus', 'generated': datetime.date.today().isoformat(),
    'identity': {'brand': 'Denon DJ', 'model': 'PRIME 4+', 'maker': 'inMusic Brands (Denon DJ)', 'category': 'standalone DJ system (all-in-one)', 'decks': 4, 'mixer_channels': 4,
                 'year_released': V(2023, '3p', DDJT, 'announced June 2023, on sale 29 June 2023 (line 79)'),
                 'item_no': None,
                 'naming': 'Show as "in the style of a 4-deck standalone DJ system"; never as the maker\'s or as affiliated.',
                 'sibling': 'PRIME 4 (2019): same chassis, size and weight per the guide (one drawing for both)',
                 'variants': [
                     {'name': 'PRIME 4 (original, 2019)', 'c': '3p', 'src': DDJT,
                      'v': 'same physical design and size; differences on this model: blue-white platter light ring and a touch top about 10 % larger over the finned skirt, '
                           'black feet and black / grey knobs where the original had silver, matte where it was glossy, white / blue / orange lighting instead of green and blue, '
                           'rubber Cue and Play keys, a black glass band behind the FX OLEDs, grey caps on the level knobs, pads lit only by a bar near the top edge, '
                           'legends MAIN (was MASTER), PLAYLIST TO ZONE (was CHANNEL ASSIGN) and SAMPLER under ROLL; Amazon Music support via a security chip',
                      'note': 'digitaldjtips lines 35-39, crossfader lines 77-85; legend changes read off the two drawings / renders'},
                     {'name': 'PRIME 4+ WHITE', 'v': 'same unit in a white finish, announced 2024-05-02', 'c': '3p', 'src': 'raw/pages/news_rekkerd_prime-4-plus-white.txt', 'note': 'lines 22-37'},
                     {'name': 'PRIME 4 G2', 'v': 'later model (not covered here)', 'c': '3p', 'src': 'raw/pages/sibling-prime4-g2_news_enginedj.txt'}]},
    'coordinate_system': {'units': 'mm', 'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ. The folded screen overhangs the rear, so its y values are negative.',
                          'front': 'x as on top, z up from the desk', 'rear': 'x in the unit frame; x_rear_view from the viewer\'s left looking at the back; z up from the desk',
                          'left_panel': 'y as on top, z up from the desk', 'right_panel': 'y as on top, z up from the desk',
                          'heights': f'h is height above the top face; the top face is {TOPZ} mm above the desk',
                          'screen': 'the touchscreen gives its folded-flat plan position; it is raised about a hinge at y 108 by screen_tilt_deg'},
    'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party (in the saved page text)',
                        'drw': 'measured on the maker\'s vector drawing (guide v5.4.0 p.6), x scaled to the published 28.68 in width, y by the drawing\'s own 1.0161 aspect',
                        'photo': 'measured on a maker render or photo scaled by a published size', 'est': 'estimate', 'mem': 'model memory, not checked'},
    'body': body, 'materials': materials, 'specs': specs, 'io': io,
    'top_panel': {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': prints,
                  'print_source': 'legends, boxes and frames re-set as text and shapes at the drawing / render positions; brand_mark zones left blank'},
    'left_panel': left_panel, 'right_panel': right_panel, 'front_panel': front, 'rear_panel': rear,
    'internals': internals, 'models_3d': models_3d, 'reference_files': reference_files, 'reference_links': reference_links, 'gaps': gaps,
}
json.dump(dossier, open(os.path.join(HERE, 'dossier.json'), 'w'), indent=1, ensure_ascii=False)
from collections import Counter
print('controls', len(controls), 'prints', len(prints), 'front', len(front['controls']), 'rear', len(rear_controls), 'files', len(reference_files), 'links', len(reference_links))
print(Counter(c['section'] for c in controls)); print(Counter(c['type'] for c in controls)); print(Counter(c['conf']['pos'] for c in controls))
