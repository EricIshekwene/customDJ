"""Write dossier.json for the standalone media player (sc6000-prime) from the measurements in this file.

usage: python3 -I tools/build_dossier.py            (run from anywhere; writes next to this folder's parent)

Top: our scripts (tools/vec_shapes.py, tools/near.py, tools/grid_crop.py) read the maker's vector top drawing in the
v5.4.0 user guide, page 11, scaled so the outer width equals the published 319.5 mm: 1.458105 mm per pt, origin pt
(312.84, 173.94). The depth then comes out at 463.15 mm against the published 463.3 mm.
Front and rear: the vector elevations on page 14, 1.3968 mm per pt, x from the outer silhouette (pt 312.51), z up from
the desk (front view bottom pt 209.22, rear view bottom pt 384.0). That scale makes the pad pitch, the glass edges and
the LCD window land on the page-11 values to 0.1 mm and the rear view 151.19 mm tall (published 151.17 mm).
Raw files are only read, never run.
"""
import json, math, os, datetime

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GUIDE = 'raw/manuals/sc6000-sc5000_user-guide_v5.4.0.pdf'
DRW = GUIDE + '#page=11'
FR = GUIDE + '#page=14'
FEAT = GUIDE + '#page=11-13'
SPEC = GUIDE + '#page=66'
SPEC2 = GUIDE + '#page=67'
SIB = GUIDE + '#page=15-17'
PP = 'raw/pages/denondj_sc6000-prime_product-page.txt'
PPM = 'raw/pages/denondj_sc6000m-prime_product-page_sibling.txt'
ZZT = 'raw/photos-retailer/zzounds_SC6000_top_highres_812035.jpg'
ZZA = 'raw/photos-retailer/zzounds_SC6000_angle_812035.jpg'
ZZR = 'raw/photos-retailer/zzounds_SC6000_Rear_hires_812035.jpg'
SFRONT = 'raw/diagrams/serato_denon-dj-sc6000-front-xl.jpg'
UNDER = 'raw/internals/enginedj-community-62613_6e88a6b652544518.jpeg'
IP = 'raw/pages/instrumentalparts_denon-sc6000-sc6000m-spare-parts.txt'

W, D = 319.5, 463.15
TOPZ = 87.21                      # deck top above the desk (front elevation)
TAN = 0.33166                     # screen-panel slope: glass edges z 146.8 / 93.9 over plan y 12.42 / 171.91
TILT = round(math.degrees(math.atan(TAN)), 2)   # 18.35 deg
COS = math.cos(math.radians(TILT))
def zp(y): return 150.92 - TAN * y   # tilted screen-panel surface above the desk at plan y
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

def box_text(cx, cy, w, h, t, section, **kw):
    return PR('printed_box', [cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], section, text=t, color='#d9d9db', text_color='#121214', r=0.4, **kw)

def text(x, y, w, h, t, section, size=None, **kw):
    if size: kw['text_size'] = size
    return PR('printed_text', [x - w / 2, y - h / 2, x + w / 2, y + h / 2], section, text=t, **kw)

KEY = '#252528'   # key cap grey (maker render)
WHITE = '#f2f2f4'
GREEN = '#2fe3a6'  # green-teal key legends (maker render)
BLUE = '#3d7bff'

# ---------------------------------------------------------------- screen panel (tilted 18.35 deg toward the DJ)
SP = 'screen_panel'
def spc(cid, typ, name, x, y, ref, **kw):
    c = C(cid, SP, typ, name, x, y, ref, surface='screen_panel', base_z=r2(zp(y) - TOPZ), tilt_deg=TILT, **kw)
    c['pos_note'] = 'x, y are plan positions; base_z is the tilted panel surface above the deck there; sizes are true sizes (the drawing shows the round keys round)'
    return c
def spp(p):
    p['surface'] = 'screen_panel'; return p

C('screen_panel.touchscreen', SP, 'display', '10.1 in multi-touch screen', 159.75, 92.17, 1,
  w=240.76, d=r2(159.49 / COS), h=r2(151.19 - TOPZ), tilt_deg=TILT, raise_mm=6.35,
  screen={'x': 159.79, 'y': 92.17, 'w': 217.75, 'd': r2(136.57 / COS), 'note': 'y and d along the slope from the glass centre'},
  housing={'w': W, 'd': 174.45, 'color': '#16181b',
           'note': 'the whole rear of the unit is the tilted screen panel: rear top 151.19 mm, front edge 92.3 mm at y 174.45; extra.js draws it from body.engine.profile_yz'},
  style='lcd touch glass', accent='#2f8cff', bezel_mm=11.46,
  size_in={'v': 10.1, 'c': 'pub', 'src': PP},
  glass_plan={'x0': 39.37, 'x1': 280.13, 'y0': 12.42, 'y1': 171.91}, window_plan={'x0': 50.92, 'x1': 268.67, 'y0': 23.88, 'y1': 160.45},
  note='glass 240.76 x 159.49 mm in plan (168.0 mm along the slope); LCD window 217.75 x 136.57 mm in plan (143.9 mm along the slope); '
       'glass edges at z 146.8 and 93.9 in the front elevation give the 18.35 deg tilt. The pivot (front edge) is at plan y 171.91, z 93.9.',
  cf=conf(h='drw', th=1.0))
for i, (nm, x, col) in enumerate((('usb', 13.43, '#2ee68a'), ('sd', 21.43, '#f4f4f4'), ('link', 29.44, '#8fd0ff'))):
    spc(f'screen_panel.media_led_{nm}', 'led_meter', f'Media selection light: {nm.upper()}', x, 9.27, 2, dia=2.3,
        leds={'count': 1, 'dia': 2.3, 'pitch': 0, 'y0': 9.27, 'colors': [col], 'lit': 1}, style='single_led',
        photo_color=col, note='colour as lit in the maker render', cf=conf(h='est', th=0.5))
    prints.append(spp({'kind': 'printed_text', 'rect': [x - 4, 11.6, x + 4, 14.0], 'text': nm.upper(), 'text_size': 1.5, 'c': 'drw', 'src': DRW, 'section': SP}))
spc('screen_panel.media_eject', 'button', 'Media eject', 21.43, 31.23, 4, dia=12.42, ring_outer_dia=14.35, hole_dia=13.4, h=3.0, shape='round',
    style='round_legend metal_bezel', cap_icon='arrow_up', light=WHITE, note='cap shows the eject symbol (drawn as an up arrow); 14.35 mm bezel ring')
spc('screen_panel.view', 'button', 'View / Preferences / Utility', 21.48, 65.3, 8, dia=14.0, hole_dia=14.79, h=3.0, shape='round',
    style='round_legend', cap_text='VIEW', light=WHITE)
spc('screen_panel.source', 'button', 'Source', 21.48, 93.26, 3, w=23.36, d=13.47, face={'w': 20.47, 'd': 12.5}, h=3.0, shape='rounded_rect',
    style='legend', cap_text='SOURCE', cap_color=KEY, light=GREEN, corner_r=1.6)
spc('screen_panel.shortcuts', 'button', 'Shortcuts', 21.48, 121.30, 9, w=23.36, d=13.39, face={'w': 20.47, 'd': 12.4}, h=3.0, shape='rounded_rect',
    style='legend', cap_text='SHORTCUTS', cap_color=KEY, light=GREEN, corner_r=1.6)
spc('screen_panel.layer', 'button', 'Layer', 21.48, 149.34, 10, dia=13.9, hole_dia=14.74, h=3.0, shape='round', style='round_legend',
    cap_text='LAYER', light=GREEN)
spc('screen_panel.back', 'button', 'Back', 291.9, 74.5, 5, w=10.94, d=18.65, h=3.0, shape='rounded_rect', style='legend', cap_color=KEY,
    light=WHITE, corner_r=1.2, label='BACK', note='keys x 286.43-297.37, y 65.35-84; the edge next to the Browse knob is curved round it')
spc('screen_panel.fwd', 'button', 'Forward', 304.2, 74.5, 6, w=11.02, d=18.65, h=3.0, shape='rounded_rect', style='legend', cap_color=KEY,
    light=WHITE, corner_r=1.2, label='FWD', note='keys x 298.68-309.7')
spc('screen_panel.browse', 'encoder', 'Select / Load (Browse) / Zoom (push encoder)', 298.07, 96.8, 7, dia=16.5, ring_dia=26.6, skirt_dia=26.6,
    top_dia=14.0, h=17.9, shape='round', style='encoder large lit_ring', light=WHITE,
    note='white lit ring round the knob base (maker render); h from the front elevation (knob top z 138.0)', cf=conf(h='drw', th=1.5))
SP_PRINTS = [
    {'kind': 'printed_text', 'rect': [12.0, 39.9, 31.0, 42.9], 'text': 'MEDIA', 'text_size': 1.9},
    {'kind': 'printed_text', 'rect': [12.0, 43.7, 31.0, 46.7], 'text': 'EJECT', 'text_size': 1.9},
    {'kind': 'printed_text', 'rect': [8.0, 74.8, 35.0, 77.6], 'text': '\u2014PREFERENCES', 'text_size': 1.7},
    {'kind': 'printed_text', 'rect': [8.0, 78.6, 35.0, 81.4], 'text': '/UTILITY', 'text_size': 1.7},
    {'kind': 'printed_text', 'rect': [284.0, 59.9, 300.0, 63.1], 'text': 'BACK', 'text_size': 2.0},
    {'kind': 'printed_text', 'rect': [297.0, 59.9, 312.0, 63.1], 'text': 'FWD', 'text_size': 2.0},
    {'kind': 'printed_text', 'rect': [283.0, 112.4, 313.0, 115.6], 'text': 'SELECT / ZOOM', 'text_size': 2.1},
    {'kind': 'printed_text', 'rect': [286.0, 117.7, 312.0, 120.3], 'text': '\u25cf      LOAD', 'text_size': 1.5, 'align': 'left'},
    {'kind': 'printed_text', 'rect': [286.0, 120.7, 312.0, 123.3], 'text': '\u25cf\u25cf  INST. DOUBLES', 'text_size': 1.5, 'align': 'left'},
    {'kind': 'printed_text', 'rect': [286.0, 123.7, 312.0, 126.3], 'text': '\u25ac    GRID ADJ.', 'text_size': 1.5, 'align': 'left'},
    {'kind': 'printed_frame', 'rect': [282.41, 65.09, 312.41, 112.51], 'r': 2.0, 'color': '#0a0a0b', 'line_mm': 0.6, 'note': 'recess round the Back / Fwd keys and the Browse knob'},
    {'kind': 'printed_icon', 'rect': [104.4, 7.8, 108.2, 11.4], 'icon': 'power', 'note': 'power-state icon above the screen'},
    {'kind': 'printed_frame', 'rect': [39.37, 12.42, 280.13, 171.91], 'r': 2.3, 'color': '#2a2c30', 'line_mm': 0.5, 'note': 'glass edge'},
    {'kind': 'brand_mark', 'rect': [285.0, 144.0, 311.0, 156.0], 'note': 'software logo and "MEDIA PLAYER" under it; not drawn'},
]
for p in SP_PRINTS:
    p.update({'surface': 'screen_panel', 'section': SP, 'c': 'drw', 'src': DRW}); p['rect'] = [r2(v) for v in p['rect']]
    prints.append(p)

# ---------------------------------------------------------------- left column of the deck: loop, censor, skip, jump, cue, play
T = 'transport'
C('deck.auto_loop', T, 'encoder', 'Auto Loop / Loop Move (push encoder)', 26.25, 208.7, 34, dia=16.45, ring_dia=27.4, skirt_dia=27.4, top_dia=14.0,
  h=22.25, shape='round', style='encoder large lit_ring', light=WHITE, label='AUTO LOOP',
  function='turn: auto loop size; press: loop on/off; Shift-turn: loop move', note='white lit ring round the knob (maker render); h from the front elevation',
  cf=conf(h='drw', th=1.0))
box_text(26.2, 225.5, 21.96, 3.24, 'LOOP MOVE', T)
PR('printed_fill', [10.85, 232.0, 43.22, 244.35], T, color='#141416', r=1.6, note='raised bezel round the Loop In / Out keys')
for nm, x, w, t in (('loop_in', 18.5, 10.6, 'IN'), ('loop_out', 35.0, 11.6, 'OUT')):
    C(f'deck.{nm}', T, 'button', f'Loop {t.title()}', x, 238.5, 33, w=w, d=9.6, h=3.4, shape='rounded_rect', style='legend', cap_text=t,
      cap_color=KEY, light=WHITE, corner_r=1.2)
text(26.2, 247.3, 26, 2.6, 'MANUAL LOOP', T, 1.9)
C('deck.censor', T, 'button', 'Censor / Reverse', 26.16, 279.9, 26, w=23.27, d=11.64, h=3.4, shape='rounded_rect', style='legend',
  cap_text='CENSOR', cap_color=KEY, light=GREEN, corner_r=1.6)
box_text(26.2, 290.45, 16.88, 3.32, 'REVERSE', T)
for grp, y, ref, nm2, (il, ir), lab in (('track_skip', 328.77, 18, 'Track skip', ('arrow_left', 'arrow_right'), 'TRACK SKIP'),
                                        ('beat_jump', 360.79, 35, 'Beat jump', ('arrow_left', 'arrow_right'), 'BEAT JUMP')):
    PR('printed_fill', [6.04, y - 9.36, 46.37, y + 9.36], T, color='#141416', r=9.3, note=f'{nm2.lower()} housing (stadium)')
    for side, x, ic in (('back', 15.49, il), ('fwd', 37.01, ir)):
        C(f'deck.{grp}_{side}', T, 'button', f'{nm2} ' + ('back' if side == 'back' else 'forward'), x, y, ref, dia=13.6, hole_dia=14.7, h=3.4,
          shape='round', style='round_icon', cap_icon=ic, light=WHITE,
          note='cap shows |<< and >>|' if grp == 'track_skip' else 'cap shows a curved arrow (drawn as a plain arrow)')
    text(26.2, y - 12.0, 26, 2.6, lab, T, 1.9)
box_text(26.2, 373.35, 16.88, 3.24, 'SEARCH', T)
for nm, y, ref, kw in (('cue', 400.77, 17, dict(style='framed', cap_text='CUE', light=WHITE)),
                       ('play_pause', 437.34, 16, dict(style='framed_icon', cap_icon='play_pause', light='#22d36a'))):
    PR('printed_fill', [26.25 - 16.89, y - 14.35, 26.25 + 16.89, y + 14.35], T, color='#141416', r=1.8, note=f'{nm} housing 33.77 x 28.7')
    C(f'deck.{nm}', T, 'button', 'Cue' if nm == 'cue' else 'Play / Pause', 26.25, y, ref, w=29.5, d=26.0, hole={'w': 30.5, 'd': 27.0}, h=3.4,
      shape='rounded_rect', corner_r=1.8, cap_color='#151517', top={'w': 27.0}, **kw)

# ---------------------------------------------------------------- platter
J = 'jog'
C('deck.platter', J, 'jog_wheel', 'Platter (capacitive touch) with centre display', 159.75, 298.75, '11, 12',
  dia=212.3, top_dia=191.0, h=22.65, hub_dia=78.5, display_dia=56.0, recess_dia=221.17,
  led_ring={'inner_dia': 189.8, 'outer_dia': 196.3, 'color': '#6fb8fe', 'z': 22.7,
            'note': 'light-blue lit ring at the platter top edge (maker render; colour is user-set)'},
  top_finish='grooved', top_color='#121212', ring_count=36, rim_color='#1d1e20', hub_color='#0b0b0c',
  style='jog display_centre vinyl_top', display_accent='#e8eef5',
  side_fins={'count': 24, 'z0': 2.0, 'z1': 20.7, 'outer_dia': 212.3, 'lean_rad': 0.55,
             'note': '24 angled fins round the platter side (FFT of the maker top render; front elevation shows them from z 92.5 to 108)'},
  top_rim={'dia': 196.4, 'z': 21.4, 'note': 'rim edge of the platter top (front elevation)'},
  display={'size_in': {'v': 2.2, 'c': 'pub', 'src': PP}, 'type': 'colour LCD, round'},
  diameter_published={'v': 216, 'c': 'pub', 'src': PP, 'note': '8.5 in / 216 mm'},
  profile='low platter: vinyl-look black top with grooves, light-blue ring at the edge, glossy black centre bezel with a round screen, 24 angled fins round the side',
  note='published 8.5 in / 216 mm; drawing: fin collar 212.3 mm (front elevation), panel rings 213.9 and 221.2 mm (top drawing), top 191 to 196 mm',
  cf=conf(size='drw', h='drw', ts=1.0, th=1.0))
PR('recess_ring', None, J, centre=[159.75, 298.75], r0=106.9, r1=110.6, color='#0b0b0c', note='dark gap ring round the platter (213.86 to 221.17 mm)')
PR('printed_arc', None, J, centre=[159.75, 298.75], r=114.5, from_deg=132, to_deg=164, line_mm=0.5, color='#d9d9db', note='REV arrow')
PR('printed_arc', None, J, centre=[159.75, 298.75], r=114.5, from_deg=16, to_deg=48, line_mm=0.5, color='#d9d9db', note='FWD arrow')
text(57.0, 368.0, 16, 2.6, '\u2212  REV', J, 1.8)
text(262.0, 371.5, 16, 2.6, 'FWD  +', J, 1.8)
PR('brand_mark', [47.5, 186.8, 110.5, 193.8], J, note='maker logo on the deck behind the platter; not drawn')

# ---------------------------------------------------------------- right column: wheel adjust, stop time, vinyl, sync, key lock, pitch
R = 'pitch'
C('deck.wheel_adjust', R, 'knob', 'Wheel Adjust (platter tension)', 252.27, 199.16, 13, dia=12.34, skirt_dia=13.74, h=21.8, shape='round',
  style='knob_pointer', cap_color='#1b1b1d', scale={'dots': 7, 'gap_mm': 1.6, 'arc': [-140, 140]},
  note='narrow ribbed knob with a white pointer; h estimated like Stop Time', cf=conf(h='est', th=2.5))
text(247.0, 189.5, 22, 2.4, 'LIGHT  \u2022  \u2022  \u2022  HEAVY', R, 1.5)
text(250.4, 210.8, 16, 2.8, 'WHEEL', R, 2.0)
text(250.4, 214.3, 16, 2.8, 'ADJUST', R, 2.0)
C('deck.stop_time', R, 'knob', 'Stop Time', 294.3, 199.16, 14, dia=13.5, skirt_dia=15.05, top_dia=8.4, h=21.76, shape='round', style='knob_pointer',
  cap_color='#1b1b1d', scale={'dots': 9, 'gap_mm': 1.6, 'arc': [-140, 140]}, label='STOP TIME',
  note='h from the front elevation (knob top z 108.97)', cf=conf(h='drw', th=1.0))
text(289.0, 210.8, 8, 2.6, 'FAST', R, 1.6)
text(300.0, 210.8, 8, 2.6, 'SLOW', R, 1.6)
PR('printed_fill', [276.4, 214.25, 312.1, 237.09], R, color='#151517', r=2.0, note='raised bezel round the Vinyl key')
C('deck.vinyl', R, 'button', 'Vinyl mode', 294.3, 225.7, 15, w=23.6, d=13.6, h=3.4, shape='rounded_rect', style='legend', cap_text='VINYL',
  cap_color=KEY, light=BLUE, corner_r=1.6)
PR('printed_fill', [294.26 - 17.0, 254.24 - 6.21, 294.26 + 17.0, 254.24 + 6.21], R, color='#141416', r=1.4, note='Sync / Master housing')
C('deck.sync', R, 'button', 'Sync / Sync off', 285.47, 254.19, 22, w=13.1, d=9.0, h=3.4, shape='rounded_rect', style='legend', cap_text='SYNC',
  cap_color=KEY, light=GREEN, corner_r=1.2)
C('deck.master', R, 'button', 'Master (sync lead)', 303.14, 254.19, 23, w=13.1, d=9.0, h=3.4, shape='rounded_rect', style='legend', cap_text='MASTER',
  cap_color=KEY, light=WHITE, corner_r=1.2)
box_text(285.42, 263.55, 7.79, 3.24, 'OFF', R)
C('deck.key_lock', R, 'button', 'Key Lock / Reset', 294.26, 278.56, 21, w=12.7, d=8.4, h=3.4, shape='rounded_rect', style='framed_icon',
  cap_icon='note', light=GREEN, corner_r=1.2, cap_color='#151517')
box_text(294.3, 286.21, 12.42, 3.24, 'RESET', R)
PR('printed_fill', [281.88, 293.34, 306.64, 422.21], R, color='#0b0b0c', r=1.6, note='black pitch-fader plate')
C('deck.pitch', R, 'pitch_fader', 'Pitch fader', 294.26, 357.73, 19, orientation='vertical',
  slot={'x': 294.26, 'y0': 302.35, 'y1': 413.1, 'w': 2.54}, travel_mm={'v': 100.0, 'c': 'drw', 'src': DRW, 'note': 'printed scale 307.78 to 407.77; no published travel'},
  cap={'w': 16.6, 'd': 22.2, 'h': 15.9, 'color': '#1a1a1c', 'finish': 'black plastic, white centre line', 'shape': 'pitch'},
  cap_position_note='drawing shows the cap at the bottom end (397.8 to 420); the model puts it at the centre (0 %) as in the maker renders',
  scale={'x0': 284.33, 'x1': 304.1, 'y0': 307.78, 'y1': 407.77, 'ticks': 27, 'major_every': 13},
  cf=conf(h='drw', th=1.0))
PR('printed_line', [276.0, 308.0, 276.56, 407.5], R, color='#d9d9db', note='vertical rule beside the fader with arrow heads')
PR('printed_icon', [274.2, 300.8, 278.4, 305.2], R, icon='arrow_up', color='#d9d9db')
PR('printed_icon', [274.2, 403.8, 278.4, 408.2], R, icon='arrow_down', color='#d9d9db')
box_text(276.25, 357.33, 5.5, 3.24, '0', R)
text(276.3, 298.4, 4, 3, '\u2212', R, 2.4)
text(276.3, 411.8, 4, 3, '+', R, 2.4)
C('deck.slip', R, 'button', 'Slip / Grid edit', 257.3, 393.3, 25, dia=12.1, hole_dia=13.0, h=3.4, shape='round', style='round_legend',
  cap_text='SLIP', light=WHITE)
PR('brand_mark', [228.0, 398.0, 252.0, 411.0], R, note='model logo next to Slip; not drawn')
PR('printed_fill', [294.26 - 17.0, 440.36 - 6.17, 294.26 + 17.0, 440.36 + 6.17], R, color='#141416', r=1.4, note='Pitch bend housing')
for nm, x, t in (('pitch_bend_down', 285.47, '\u2212'), ('pitch_bend_up', 303.14, '+')):
    C(f'deck.{nm}', R, 'button', 'Pitch bend ' + ('down' if 'down' in nm else 'up'), x, 440.32, 20, w=13.1, d=9.1, h=3.4, shape='rounded_rect',
      style='legend', cap_text=t, cap_color=KEY, light=WHITE, corner_r=1.2)
text(294.3, 431.8, 26, 2.8, 'PITCH BEND', R, 2.0)
box_text(294.35, 449.68, 15.14, 3.32, 'RANGE', R)

# ---------------------------------------------------------------- pad-mode row and pads
PF = 'performance'
for nm, x, w, cap, ref, col in (('shift', 78.78, 49.08, 'SHIFT', 24, WHITE), ('hot_cue', 119.24, 22.05, 'HOT CUE', 28, '#5cc8ff'),
                                ('loop', 146.28, 22.05, 'LOOP', 29, WHITE), ('roll', 173.22, 22.05, 'ROLL', 30, WHITE),
                                ('slicer', 200.26, 22.05, 'SLICER', 31, WHITE), ('param_left', 227.27, 22.05, None, 32, WHITE),
                                ('param_right', 254.30, 22.05, None, 32, WHITE)):
    nmx = {'shift': 'Shift', 'param_left': 'Parameter left', 'param_right': 'Parameter right'}.get(nm, f'Pad mode: {(cap or "").title()}')
    c = C(f'deck.{nm}', PF, 'button', nmx, x, 420.33, ref, w=w, d=10.76, h=3.4, shape='rounded_rect',
          style='framed' if nm == 'shift' else 'legend', cap_color=KEY, light=col, corner_r=1.2)
    if cap: c['cap_text'] = cap
    else: c['cap_icon'] = 'arrow_left' if nm.endswith('left') else 'arrow_right'
PAD_COLS = ['#f040e8', '#f44448', '#18e8d8', '#5040f8', '#f040e8', '#30e8f0', '#18e8d8', '#30e8f0']
for i, x in enumerate((65.22, 92.21, 119.20, 146.28, 173.31, 200.30, 227.29, 254.28)):
    C(f'deck.pad_{i + 1}', PF, 'performance_pad', f'Performance pad {i + 1}', x, 440.32, 27, w=22.05, d=17.67, top={'w': 19.3, 'd': 15.4},
      h=4.85, shape='rounded_rect', style='unlit', cap_color='#1e1e20', corner_r=1.6, light='RGB', photo_color=PAD_COLS[i],
      light_bar={'w': 16.3, 'd': 1.14, 'dy': -5.38, 'note': 'only a thin bar near the rear edge of each pad lights (drawing and maker renders)'},
      cf=conf(h='drw', th=0.8))
text(131.0, 452.4, 10, 2.6, 'SD \u25bc', PF, 1.6)
text(193.0, 452.4, 12, 2.6, 'USB 1 \u25bc', PF, 1.6)

# deck screws seen in the maker top render (none are in the drawing)
for (x, y) in ((4.8, 194.0), (4.8, 300.5), (314.7, 194.0), (314.7, 300.5), (47.0, 318.0), (272.6, 318.0)):
    PR('printed_icon', [x - 1.4, y - 1.4, x + 1.4, y + 1.4], 'body', icon='screw', color='#0b0b0c', c='photo', src=ZZT,
       note='screw head (maker top render), position about 1.5 mm')

# ---------------------------------------------------------------- front and rear faces
front = {
    'size_mm': [W, TOPZ - 57.7], 'z_range': [57.7, TOPZ],
    'note': 'the slab front runs from z 61.06 to the deck (bottom lip z 57.7 to 61.06); below it a recessed chin (z 16.3 to 57.7) carries the SD slot and USB 1; '
            'it is set back about 22 mm (est) with angled cheeks; drawn by extra.js',
    'controls': [
        {'id': 'front.sd', 'name': 'SD card slot', 'type': 'socket', 'manual_ref': '2', 'x': 132.83, 'z': 34.8, 'w': 24.3, 'hgt': 2.9, 'style': 'sd',
         'face': 'chin', 'face_setback_mm': 22.0, 'surface': 'front', 'conf': conf('drw', 'drw', 'drw', 0.3, 0.3, 0.3), 'src': FR},
        {'id': 'front.usb_1', 'name': 'USB 1 (USB-A, front)', 'type': 'socket', 'manual_ref': '1', 'x': 186.81, 'z': 37.15, 'w': 15.6, 'hgt': 9.8,
         'opening': {'w': 12.3, 'hgt': 5.0}, 'style': 'usb_a', 'face': 'chin', 'face_setback_mm': 22.0, 'surface': 'front',
         'conf': conf('drw', 'drw', 'drw', 0.3, 0.3, 0.3), 'src': FR},
    ],
    'prints': [
        {'kind': 'printed_text', 'x': 132.83, 'z': 27.1, 'text': '\u25a1 SD', 'face': 'chin', 'c': 'drw', 'src': FR},
        {'kind': 'printed_text', 'x': 186.81, 'z': 27.1, 'text': 'USB 1', 'face': 'chin', 'c': 'drw', 'src': FR},
        {'kind': 'light_strip', 'rect_xz': [97.2, 54.8, 222.4, 56.8], 'color': '#ffd9a8', 'face': 'chin',
         'note': 'warm light strip along the top of the chin, under the slab (maker front photo)', 'c': 'photo', 'src': SFRONT},
        {'kind': 'brand_mark', 'rect_xz': [75.0, 66.0, 245.0, 80.0], 'note': 'maker logo across the slab front; not drawn', 'c': 'photo', 'src': SFRONT},
        {'kind': 'screw', 'x': 23.6, 'z': 65.5, 'c': 'photo', 'src': SFRONT}, {'kind': 'screw', 'x': 159.75, 'z': 65.5, 'c': 'photo', 'src': SFRONT},
        {'kind': 'screw', 'x': 295.9, 'z': 65.5, 'c': 'photo', 'src': SFRONT},
    ],
}
REAR = [  # (id, name, type, x_rear_view, z, dia or (w, h), style, manual_ref, label)
    ('rear.layer_a_l', 'Layer A line out L (RCA)', 'socket', 60.8, 64.7, 12.0, 'rca_white', 6, None),
    ('rear.layer_a_r', 'Layer A line out R (RCA)', 'socket', 60.8, 50.7, 12.0, 'rca_red', 6, None),
    ('rear.layer_b_l', 'Layer B line out L (RCA)', 'socket', 75.8, 64.7, 12.0, 'rca_white', 6, None),
    ('rear.layer_b_r', 'Layer B line out R (RCA)', 'socket', 75.8, 50.7, 12.0, 'rca_red', 6, None),
    ('rear.digital_a', 'Digital out A (coaxial RCA)', 'socket', 90.8, 64.7, 12.0, 'rca_yellow', 7, None),
    ('rear.digital_b', 'Digital out B (coaxial RCA)', 'socket', 90.8, 50.7, 12.0, 'rca_yellow', 7, None),
    ('rear.remote', 'Remote start input (3.5 mm)', 'socket', 107.8, 68.8, 6.5, 'jack_3_5 mini', 8, 'REMOTE'),
    ('rear.usb_2', 'USB 2 (USB-A, USB 3.0)', 'socket', 124.8, 64.9, (14.0, 6.2), 'usb_a blue', 5, None),
    ('rear.usb_3', 'USB 3 (USB-A, USB 3.0)', 'socket', 124.8, 55.2, (14.0, 6.2), 'usb_a blue', 5, None),
    ('rear.usb_b', 'USB-B computer port', 'socket', 144.1, 58.6, (13.1, 13.3), 'usb_b blue', 4, None),
    ('rear.link', 'Link port (RJ45 Ethernet)', 'socket', 182.2, 58.5, (16.3, 14.1), 'rj45', 3, 'LINK'),
    ('rear.power', 'Power button', 'button', 211.8, 57.2, 18.4, 'metal_bezel round_icon', 2, 'POWER'),
    ('rear.kensington', 'Kensington lock slot', 'socket', 225.3, 74.8, (7.0, 3.0), 'kensington', 9, None),
    ('rear.ac_in', 'Locking IEC power input', 'socket', 251.8, 57.2, (24.1, 16.0), 'iec', 1, None),
]
rear_controls = []
for cid, name, typ, xr, z, sz, st, ref, lab in REAR:
    c = {'id': cid, 'name': name, 'type': typ, 'manual_ref': str(ref), 'x': r2(W - xr), 'x_rear_view': xr, 'z': z}
    if isinstance(sz, tuple):
        c['w'], c['hgt'] = sz
        if st.startswith('usb_a'): c['opening'] = {'w': 12.0, 'hgt': 5.4}
        if st.startswith('usb_b'): c['opening'] = {'w': 9.3, 'hgt': 9.6}
        if st == 'iec': c['flange_w'] = 44.0
    else: c['dia'] = sz
    c['style'] = st; c['surface'] = 'rear'; c['face'] = 'io_plate'; c['face_setback_mm'] = 75.0
    if typ == 'socket': c['protrude'] = 1.6
    if typ == 'button': c['protrude'] = 2.5; c['cap_icon'] = 'power'; c['light'] = None
    if lab: c['label'] = lab; c['print_label'] = False
    c['conf'] = conf('drw', 'drw', 'drw', 0.3, 0.5, 0.3); c['src'] = FR
    rear_controls.append(c)
RT = lambda u, z, t, size=1.7, **kw: dict({'kind': 'printed_text', 'x_rear_view': u, 'z': z, 'text': t, 'size': size, 'face': 'io_plate', 'c': 'drw', 'src': FR}, **kw)
rear = {
    'size_mm': [W, 151.19], 'z_range': [0, 151.19],
    'note': 'from behind: the lid rear band (z 124.2 to 151.19) across the full width; under it the sloped lid underside; the I/O plate '
            '(x_rear_view 33.8 to 285.3, z 36.6 to 92.5, top lip to 99.2) sits about 75 mm in from the lid rear edge (underside photo and lid clearance), '
            'between the two tall rear feet. Drawn by extra.js.',
    'controls': rear_controls,
    'io_plate': {'x_rear_view': [33.8, 285.3], 'z': [36.6, 92.5], 'inner_x_rear_view': [41.3, 278.3], 'inner_z': [39.2, 92.4],
                 'lip_x_rear_view': [41.0, 278.7], 'lip_z': [92.5, 99.2], 'y_from_rear_mm': 75.0, 'c': 'drw', 'src': FR,
                 'y_conf': {'c': 'photo', 'src': UNDER, 'note': 'about 81 mm from a hand-held underside photo; 75 mm keeps the top lip under the sloped lid', 'tol_mm': 8}},
    'prints': [
        RT(68.3, 79.0, 'LINE OUT', 1.8), RT(60.8, 75.3, 'LAYER A', 1.5), RT(75.8, 75.3, 'LAYER B', 1.5),
        RT(90.8, 79.0, 'DIGITAL', 1.8), RT(90.8, 75.9, 'OUT', 1.8), RT(68.3, 64.7, 'L', 1.6), RT(68.3, 50.7, 'R', 1.6),
        RT(83.3, 64.7, 'L', 1.6), RT(83.3, 50.7, 'R', 1.6), RT(98.3, 64.7, 'A', 1.6), RT(98.3, 50.7, 'B', 1.6),
        RT(107.8, 75.0, 'REMOTE', 1.8), RT(124.8, 72.3, 'USB', 1.8), RT(116.2, 64.9, '2', 1.6), RT(116.2, 55.2, '3', 1.6),
        RT(144.1, 72.3, 'USB', 1.8), RT(182.2, 70.6, 'LINK', 1.8), RT(211.8, 71.4, 'POWER', 1.8),
        RT(258.0, 78.6, 'LOCKING', 1.8), RT(258.0, 75.6, 'CONNECTOR', 1.8), RT(271.5, 72.5, '\u23da', 2.2),
        RT(251.8, 42.0, 'AC IN: 100V\u2013240V~', 1.5), RT(251.8, 39.6, '50/60 Hz 1.5A', 1.5),
        {'kind': 'vent_holes', 'face': 'io_plate', 'blocks_x_rear_view': [[100.5, 157.0], [163.0, 222.0]], 'rows_z': [81.2, 84.0, 86.8],
         'hole_dia': 1.7, 'pitch_mm': 2.45, 'note': 'two blocks of round vent holes above the jacks, 3 offset rows', 'c': 'drw', 'src': FR},
        {'kind': 'screw', 'x_rear_view': 231.9, 'z': 57.2, 'face': 'io_plate', 'c': 'drw', 'src': FR},
        {'kind': 'screw', 'x_rear_view': 271.7, 'z': 57.2, 'face': 'io_plate', 'c': 'drw', 'src': FR},
        {'kind': 'brand_mark', 'rect_xz_rear_view': [65.0, 129.0, 255.0, 146.0], 'face': 'lid_band', 'note': 'maker logo on the lid rear band; not drawn', 'c': 'photo', 'src': ZZR},
        {'kind': 'screw', 'x_rear_view': 21.0, 'z': 131.8, 'face': 'lid_band', 'c': 'photo', 'src': ZZR},
        {'kind': 'screw', 'x_rear_view': 159.75, 'z': 137.6, 'face': 'lid_band', 'c': 'photo', 'src': ZZR},
        {'kind': 'screw', 'x_rear_view': 298.5, 'z': 131.8, 'face': 'lid_band', 'c': 'photo', 'src': ZZR},
    ],
}
left_panel = {'size_mm': [D, 151.19], 'controls': [], 'prints': [
    {'kind': 'brand_mark', 'rect_yz': [300.0, 64.0, 440.0, 82.0], 'note': 'maker lettering on the slab side; not drawn', 'c': 'photo', 'src': ZZA},
    {'kind': 'fan_grille', 'face': 'base_side', 'y': 200.5, 'z': 35.0, 'dia': 37.0, 'x_face': 12.0, 'c': 'photo', 'src': 'raw/photos-other/bonedo_10_Denon_DJ_SC6000.jpg',
     'note': 'round fan grille on the left side of the base box, below the slab; centre and size back-projected through the solved camera of this photo onto the base side plane (x 12), +-3 mm'}],
    'note': 'no side view was found: the side profile is the tilted lid over the deck slab (body.engine.profile_yz) with the feet below; built from the front and rear elevations and the 3/4 renders'}
right_panel = {'size_mm': [D, 151.19], 'controls': [], 'prints': [
    {'kind': 'brand_mark', 'rect_yz': [23.0, 64.0, 163.0, 82.0], 'note': 'maker lettering on the slab side (maker 3/4 render); not drawn', 'c': 'photo', 'src': ZZA}],
    'note': 'plain side; see left_panel'}

# ---------------------------------------------------------------- body
V = lambda v, c, src, note=None, **kw: dict({'v': v, 'c': c, 'src': src}, **({'note': note} if note else {}), **kw)
OUTLINE = [[0.0, 124.2], [3.0, 148.9], [3.67, 151.19], [6.5, 148.76], [171.91, 93.9], [174.45, 92.3], [178.5, 90.8], [182.9, TOPZ],
           [461.6, TOPZ], [463.15, 85.6], [463.15, 57.7], [200.5, 57.7]]   # measured side outline (y, z), clockwise; rear band leans back to its foot (p.11 lines y 0 / 3.67, rear view line z 148.9)
EDGE = 1.0          # engine edge_round_mm; its extrude bevel pushes the side walls out by EDGE / 2
def inset(poly, k):  # offset a clockwise (y right, z up) polygon inward by k so the bevelled skin lands on the outline
    n = len(poly); lines = []
    for i in range(n):
        (a, b), (c, d) = poly[i], poly[(i + 1) % n]; L = math.hypot(c - a, d - b); ny, nz = (d - b) / L, -(c - a) / L
        lines.append(((a + k * ny, b + k * nz), (c - a, d - b)))
    out = []
    for i in range(n):
        (p1, d1), (p2, d2) = lines[i - 1], lines[i]; den = d1[0] * d2[1] - d1[1] * d2[0]
        if abs(den) < 1e-9: out.append([r2(p2[0]), r2(p2[1])]); continue
        t = ((p2[0] - p1[0]) * d2[1] - (p2[1] - p1[1]) * d2[0]) / den
        out.append([r2(p1[0] + t * d1[0]), r2(p1[1] + t * d1[1])])
    return out
PROFILE = inset(OUTLINE, EDGE / 2)
body = {
    'published': {
        'width_mm': V(319.5, 'pub', PP, '319.5 mm / 12.6 in (maker page); 32.0 cm in the guide'),
        'depth_mm': V(463.3, 'pub', PP, '463.3 mm / 18.2 in (maker page); 46.2 cm in the guide'),
        'height_mm': V(151.17, 'pub', PP, '151.17 mm / 6 in (maker page); 15.2 cm in the guide; the rear top of the tilted screen panel'),
        'weight_kg': V(5.8, 'pub', PP, '5.8 kg / 12.76 lb without USB and power cable (maker page)'),
        'conflicts': [
            'Size: 319.5 x 463.3 x 151.17 mm (maker page, zZounds line 385) against 32.0 x 46.2 x 15.2 cm (guide v5.4.0 p.67). Same within rounding.',
            'Weight: 5.8 kg / 12.76 lb (maker page, zZounds line 387) against 5.75 kg / 12.67 lb (guide p.67). Both kept.',
            'Platter: 8.5 in / 216 mm published; the drawings give a 212.3 mm fin collar and 213.9 / 221.2 mm panel rings. Kept side by side.',
            'Main display: 10.1 in / 257 mm diagonal on the maker page against 256 mm in some guides; the page also gives 257 x 175 mm (W x H), which is not a 16:10 10.1 in panel. Kept as published.',
            'Platter display: 2.2 in / 56 mm in the v5.x guides and the maker page; 3.5 in in guide v1.x and 2.0 in in v2.3 to v4.3 (raw/NOT-FOUND.md). The spare-parts list has a 3.5 in 320x240 TFT.',
        ],
    },
    'measured': {
        'top_face_width_mm': V(319.5, 'drw', DRW, 'the top drawing is scaled so the outer width equals the published 319.5 mm'),
        'top_face_depth_mm': V(463.15, 'drw', DRW, 'published 463.3 mm (-0.03 %)'),
        'top_face_above_desk_mm': V(TOPZ, 'drw', FR, 'deck top in the front elevation (pt 146.76)'),
        'overall_height_mm': V(151.19, 'drw', FR, 'rear elevation, desk to the lid top; published 151.17 mm (+0.01 %)'),
        'screen_panel_tilt_deg': V(TILT, 'drw', FR, 'glass top and bottom edges at z 146.8 and 93.9 (front elevation) over plan y 12.42 and 171.91 (top drawing)'),
        'screen_panel_surface': {'z_at_y0': 150.92, 'slope': -TAN, 'c': 'drw', 'src': FR, 'note': 'z = 150.92 - 0.33166 y (mm above the desk, plan y)'},
        'screen_panel_front_edge': {'y': 174.45, 'z': 92.3, 'c': 'drw', 'src': FR, 'note': 'a short nose and step (y 174.45 to 182.9) lead down to the deck'},
        'lid_underside': {'z_at_y0': 124.2, 'slope': -TAN, 'meets_slab_bottom_y': 200.5, 'c': 'est', 'src': ZZR,
                          'note': 'rear band bottom z 124.2 (rear elevation); assumed parallel to the top; open below it at the rear'},
        'slab': {'z0': 57.7, 'z1': TOPZ, 'front_face_z0': 61.06, 'c': 'drw', 'src': FR, 'note': 'deck slab; a slightly wider bottom lip z 57.7 to 61.06'},
        'side_bands_mm': V(3.3, 'drw', FR, 'rounded side edges, 3.2 to 3.4 mm wide in both drawings'),
        'base_mm': {'z0': 16.3, 'z1': 57.7, 'x0': 72.9, 'x1': 246.7, 'side_inset_mm': 12.0, 'chin': {'x0': 97.2, 'x1': 222.4, 'top_x0': 78.7, 'top_x1': 241.0, 'y': 441.0},
                    'c': 'drw', 'src': FR, 'y_conf': {'c': 'est', 'src': SFRONT, 'note': 'chin set back about 22 mm; not in the drawings'},
                    'side_inset_note': 'the base plate looks as wide as the slab in the hand-held underside photo, but it is about 40 mm nearer the camera; corrected for that it is set in about 12 mm a side (est)',
                    'note': 'base box under the slab between the feet; the front chin carries SD and USB 1 with angled cheeks'},
        'rear_block': {'x_rear_view': [33.8, 285.3], 'z0': 16.3, 'y_face': 75.0, 'c': 'photo', 'src': UNDER,
                       'note': 'block under the lid that carries the I/O plate; joins the base box'},
        'scale_checks': [
            'Depth: top drawing scaled by the published width gives 463.15 mm against the published 463.3 mm (-0.03 %).',
            'Height: rear elevation at 1.3968 mm/pt gives 151.19 mm against the published 151.17 mm (+0.01 %).',
            'Elevation scale: the pad gaps, the glass side edges (x 39.3) and the LCD window (x 50.8 to 268.7) in the front elevation land on the top-drawing values (39.37; 50.92 to 268.67) within 0.15 mm.',
            'Screen: LCD window 217.75 mm wide against the 216.96 mm active width of a 10.1 in 16:10 panel (+0.4 %).',
            'Platter display: centre display about 56 mm (maker render) against the published 2.2 in / 56 mm.',
            'Pitch fader: printed scale 100.0 mm (27 ticks at 3.846 mm).',
            'Open point: the top drawing draws the round keys on the tilted panel as circles; a true plan would show them 5 % short. '
            'Read as a developed view the panel would be 9.5 mm shorter in plan and the unit 453.6 mm deep, against the published 463.3; the model keeps the true-plan reading.',
        ],
    },
    'silhouette_top': {'shape': 'rectangle; tilted screen panel over the rear 174 mm, deck slab in front', 'corner_radius_mm': V(2.0, 'est', ZZT)},
    'modules': [
        {'id': 'screen_panel', 'rect': [0.0, 0.0, W, 174.45], 'color': '#1d2024', 'note': 'tilted 18.35 deg; 10.1 in touch screen; media keys left, browse right; brushed dark grey', 'pcb': None},
        {'id': 'deck_left', 'rect': [3.3, 182.9, 52.0, 463.15], 'color': '#242527', 'note': 'brushed dark-grey deck plate (whole deck is one plate)'},
        {'id': 'deck_right', 'rect': [267.5, 182.9, 316.2, 463.15], 'color': '#242527', 'note': 'brushed dark-grey deck plate'},
    ],
    'seams': [{'y': 182.9, 'x0': 0.0, 'x1': W, 'width_mm': 0.6}],
    'end_caps': None,
    'front_fascia': {'z0': 57.7, 'z1': TOPZ, 'note': 'slab front, brushed black with the maker logo and three screws', 'c': 'photo', 'src': SFRONT},
    'feet': {
        'count': 4, 'shape': 'large round feet at the corners: a rubber puck (dia 70.5, z 1.3 to 29.3, 39.8 mm pad under it) and an upper body up to the slab (front) or the lid underside (rear)',
        'diameter_mm': V(70.5, 'drw', FR, 'rubber puck; upper body 66.6 mm'), 'height_mm': V(29.3, 'drw', FR, 'rubber puck top; upper bodies drawn by extra.js'),
        'centres_mm': [{'x': 37.75, 'y': 132.0}, {'x': 281.75, 'y': 132.0}, {'x': 37.75, 'y': 427.0}, {'x': 281.75, 'y': 427.0}],
        'upper_front': {'dia': 66.6, 'z0': 30.8, 'z1': 57.7, 'round_inner_top_r': 15.0, 'c': 'drw', 'src': FR},
        'upper_rear': {'dia': 66.6, 'z0': 30.8, 'z1': 92.4, 'round_outer_top_r': 12.0, 'c': 'drw', 'src': FR},
        'bottom_pad': {'dia': 39.8, 'z1': 1.3, 'c': 'drw', 'src': FR},
        'conf': {'pos': 'photo', 'size': 'drw', 'tol_mm': {'pos': 10.0, 'size': 1.0}}, 'src': UNDER,
        'pos_note': 'x from the front and rear elevations; y from a hand-held underside photo (feet 295 to 300 mm apart front to back), tol about 10 mm',
        'part': {'v': 'rubber foot RU0730609', 'c': '3p', 'src': IP},
    },
    'underside': {'note': 'flat base plate with a 2.5 in SATA bay cover (four screws), a label and the rear I/O block; four large feet', 'c': 'photo', 'src': UNDER},
    'side_insets': [],
    'top_plate_finish': {'deck': 'brushed dark-grey metal look (fine horizontal streaks)', 'screen_panel': 'brushed dark grey, a shade lighter than the deck',
                         'platter': 'vinyl-look black top, light-blue ring, black angled fins', 'c': 'photo', 'src': ZZT},
    'engine': {'body_color': '#121315', 'top_color': '#242527', 'face_color': '#101112', 'legend_color': '#e8e8ea', 'legend_dim_color': '#a2a3a7',
               'top_roughness': 0.62, 'body_roughness': 0.6, 'profile_yz': PROFILE, 'profile_outline_yz': OUTLINE, 'edge_round_mm': EDGE, 'skip_face_prints': True,
               'profile_note': 'profile_yz is the measured outline (profile_outline_yz) moved in by half the edge rounding, because the extrude bevel pushes the walls out by that much',
               'note': 'renderer hints only; extra.js adds the tilted panel print, the base box and chin, the rear I/O block, the feet upper bodies, '
                       'the platter fins, pad light bars and brushed streaks, and moves the face sockets onto the set-back faces'},
}

materials = [
    {'part': 'housing (lid, slab sides, base)', 'material': {'v': 'metal and plastic (not confirmed)', 'c': 'est', 'src': ZZA}, 'finish': 'matte black', 'color': '#121315'},
    {'part': 'deck plate', 'material': {'v': 'brushed-look plate (metal or printed, not confirmed)', 'c': 'photo', 'src': ZZT}, 'finish': 'fine horizontal brushing', 'color': '#242527'},
    {'part': 'screen panel', 'material': {'v': 'brushed-look plate with a glass touch screen', 'c': 'photo', 'src': ZZT}, 'finish': 'dark grey brushed', 'color': '#262a2e'},
    {'part': 'platter', 'material': {'v': 'metal construction with display and touch circuitry', 'c': 'pub', 'src': PP}, 'finish': 'vinyl-look black top, black fins', 'color': '#121212'},
    {'part': 'keys', 'material': {'v': 'rubber', 'c': '3p', 'src': IP, 'note': 'rubber keypads listed as spare parts'}, 'finish': 'dark grey, lit legends', 'color': '#252528'},
    {'part': 'pads', 'material': {'v': 'rubber', 'c': 'pub', 'src': 'raw/pages/zzounds_denon-dj-sc6000-prime.txt', 'note': '"rubber button ... trigger pads" (zZounds line 330)'},
     'finish': 'dark grey with an RGB light bar near the rear edge', 'color': '#1e1e20'},
    {'part': 'feet', 'material': {'v': 'rubber puck under a black body', 'c': '3p', 'src': IP}, 'finish': 'black', 'color': '#101011'},
]

S_ = lambda v, src=PP, c='pub', note=None: V(v, c, src, note)
specs = {
    'release': {'announced': S_('2020-01-09', 'raw/pages/press_djtechtools_announcement-sc6000.txt', '3p', 'DJTechTools post dated 2020-01-09 (URL); Digital DJ Tips 11 January 2020 (line 87)'),
                'availability': S_('Q2 2020', 'raw/pages/press_digitaldjtips_announcement-sc6000-x1850.txt', '3p', 'line 136')},
    'price': [S_('US$1,499 at launch', 'raw/pages/press_digitaldjtips_announcement-sc6000-x1850.txt', '3p', 'line 136'),
              S_('$1,499 (preorder)', 'raw/pages/press_djtechtools_announcement-sc6000.txt', '3p', 'line 179')],
    'software': [S_('Engine DJ OS (standalone)'), S_('Serato DJ Pro', 'raw/pages/serato_hardware_denon-dj-sc6000-prime.txt', '3p'),
                 S_('VirtualDJ', 'raw/pages/virtualdj_sc6000_index.txt', '3p'), S_('Algoriddim djay', 'raw/pages/algoriddim_djay_hardware-list.txt', '3p')],
    'layers': S_(2, PP, 'pub', 'dual-layer: two tracks at once'),
    'pads': S_('8 performance pads; modes Hot Cue / Stems, Manual and Auto Loop, Roll / Sampler, Slicer / Slicer Loop', FEAT, 'pub', 'guide p.13 items 27 to 31'),
    'platter': {'diameter': S_('8.5 in / 216 mm'), 'material': S_('metal construction with display and touch-capacitive circuitry'),
                'display': S_('2.2 in / 56 mm full-colour LED-backlit'), 'tension': S_('Wheel Adjust knob (brake)', FEAT)},
    'displays': {'main': S_('10.1 in / 257 mm diagonal, full-colour LED-backlit, multi-touch'), 'main_w_x_h': S_('257 x 175 mm', PP, 'pub', 'as printed on the maker page')},
    'audio': {'analog_out': S_('2.0 Vrms'), 'snr': S_('116 dB'), 'thd_n': S_('< 0.0015 %'), 'frequency_range': S_('22 to 22,000 Hz'),
              'digital_out': S_('96 kHz / 24-bit coaxial')},
    'connections': S_('2 RCA pairs (layer A / B), 2 coaxial digital, 3.5 mm remote start, 3 USB-A (2 rear USB 3.0, 1 front), USB-B, SD, Ethernet link, locking IEC, internal 2.5 in SATA bay'),
    'usb_power': S_('rear 900 mA for USB 3.0 devices, 500 mA for USB 2.0; front 500 mA USB 2.0 only'),
    'wireless': S_('Wi-Fi 2.4 / 5 GHz 802.11a/b/g/n/ac (+17 dBm), Bluetooth 5.0', SPEC2, 'pub', 'guide p.67'),
    'power': S_('110 to 240 VAC, 50/60 Hz, 75 W', SPEC2, 'pub', 'guide p.67; maker page gives the voltage only'),
    'media': S_('SD/SDHC, USB mass storage, 2.5 in SATA; exFAT, FAT32; AAC/M4A, AIFF, ALAC, FLAC, MP3, MP4, Ogg Vorbis, WAV'),
}

io = [
    {'panel': 'front', 'id': 'front.usb_1', 'type': 'usb_a', 'role': 'USB drive (500 mA, USB 2.0)', 'count': 1},
    {'panel': 'front', 'id': 'front.sd', 'type': 'sd', 'role': 'SD / SDHC card', 'count': 1},
    {'panel': 'rear', 'id': 'rear.layer_a', 'type': 'rca_pair', 'role': 'layer A line out', 'count': 1},
    {'panel': 'rear', 'id': 'rear.layer_b', 'type': 'rca_pair', 'role': 'layer B line out', 'count': 1},
    {'panel': 'rear', 'id': 'rear.digital', 'type': 'rca_coax', 'role': 'digital out A / B (24-bit / 96 kHz)', 'count': 2},
    {'panel': 'rear', 'id': 'rear.remote', 'type': 'trs_3_5', 'role': 'remote start input', 'count': 1},
    {'panel': 'rear', 'id': 'rear.usb_2_3', 'type': 'usb_a', 'role': 'USB drives (USB 3.0)', 'count': 2},
    {'panel': 'rear', 'id': 'rear.usb_b', 'type': 'usb_b', 'role': 'computer (MIDI / controller mode)', 'count': 1},
    {'panel': 'rear', 'id': 'rear.link', 'type': 'rj45', 'role': 'link network / Ethernet', 'count': 1},
    {'panel': 'rear', 'id': 'rear.power', 'type': 'push_button', 'role': 'power', 'count': 1},
    {'panel': 'rear', 'id': 'rear.kensington', 'type': 'kensington', 'role': 'security slot', 'count': 1},
    {'panel': 'rear', 'id': 'rear.ac_in', 'type': 'iec_c14_locking', 'role': 'mains in', 'count': 1},
]
internals = {
    'known': [
        {'v': '10.1 in CTP + TFT assembly OTUMO-9399MD-T', 'c': '3p', 'src': IP},
        {'v': 'PCBs: audio TWPC19C00201, function TWPC19C00301, carrier TWAZ01B-S-1, super-cap TWPC19C01201, switching power SPSFSP065-1P02, antenna OTDB1EM60-I0300, 3.5 in PCB AL9-79-076305', 'c': '3p', 'src': IP},
        {'v': 'platter-centre TFT 3.5 in VT035A1-KN03-C01B 320x240; base wheel MT070449701; counter weight MT0704499; roller assembly TWPT0730805; wheel service parts TWPT0710635001S; velvet carpet NM1106138', 'c': '3p', 'src': IP},
        {'v': 'knobs: jog wheel main PT11106782, axis turn PT07106314, rotary PT0710631301, SMLV PT07106326, lamp PT07106293; buttons: eject PT1110611415, vinyl RU0710622602; power button PT11106151 with cap MT1310601', 'c': '3p', 'src': IP},
        {'v': 'lid PT11106307; name plates NP207DAM33 (pitch) and NP607DAM36; expansion (SATA bay) cover MT150446201; rubber foot RU0730609', 'c': '3p', 'src': IP},
        {'v': 'function PCB carries an STM32F401 (board marked TWPC19C003A01)', 'c': '3p', 'src': 'raw/pages/enginedj-community_55408_stm32f401-function-pcb.txt'},
        {'v': 'front cover plate removal and the Play/Pause switch under the main board', 'c': '3p', 'src': 'raw/pages/enginedj-community_49961_removing-front-cover-plate.txt'},
    ],
    'not_known': ['main processor and RAM', 'FCC ID label (exhibits not reachable)', 'screw count under the base plate', 'exact platter internals and sensor layout'],
}
models_3d = {'exact': None, 'nearest': [], 'searched': [], 'note': 'no 3D model searched for or downloaded in this run (brief: never import or trace one)',
             'technique_refs': 'engine display part with tilt_deg / raise_mm; profile_yz shell; model/extra.js for the tilted panel print, base, feet and platter fins'}

src = json.load(open(os.path.join(HERE, 'raw', 'sources.json')))
reference_files = []
for e in src:
    if not e.get('file'): continue
    r = {k: e.get(k) for k in ('file', 'url', 'page_url', 'kind', 'view', 'source_type', 'owner', 'pixels', 'notes') if e.get(k) is not None}
    r['file'] = 'raw/' + r['file'] if not r['file'].startswith('raw/') else r['file']
    reference_files.append(r)
used = {GUIDE: 'measuring source: page 11 vector top drawing, pages 11 to 13 control list, page 14 vector front and rear elevations, pages 66 to 67 specs',
        ZZT: 'best straight-on top; verification overlay; camera solve; colours', ZZA: 'maker 3/4 render: camera solve, platter fins, side lettering',
        ZZR: 'rear render: socket colours, lid band screws', SFRONT: 'front photo: chin, feet, front light strip, slab screws',
        UNDER: 'underside: feet and I/O block positions', PP: 'published size, weight, specs'}
for r in reference_files:
    if r['file'] in used: r['used_for'] = used[r['file']]
reference_links = [
    {'url': e.get('url') or e.get('page_url'), 'kind': e.get('kind'), 'owner': e.get('owner'), 'notes': e.get('notes')}
    for e in src if not e.get('file') and (e.get('url') or e.get('page_url'))
]
gaps = [
    'No side view: the side profile (lid underside slope, where it meets the slab, the rear I/O block depth) is built from the front and rear elevations, renders and one underside photo.',
    'Feet front-to-back positions come from a hand-held underside photo (tol about 10 mm); their x and heights are from the elevations.',
    'The chin set-back (22 mm) and the I/O plate set-back (75 mm) are estimates.',
    'The top drawing draws the tilted-panel keys round; whether its screen-panel band is a true plan or a developed view is not settled (see scale_checks).',
    'Knob and key heights: knobs, pads, keys and pitch cap from the front elevation; Wheel Adjust estimated like Stop Time.',
    'Platter: 216 mm published against 212.3 / 213.9 / 221.2 mm in the drawings; fin count (24) from the maker top render, fin angle estimated.',
    'Pad light-bar colours are the render defaults, not a fixed scheme.',
    'Screws on the deck are from the maker render only (about 1.5 mm).',
    'Left-side fan grille (base box, about 37 mm round) is placed from one review photo through its solved camera (about 3 mm); the right side of the base box was not seen in any photo.',
]

dossier = {
    'schema_version': '1.1', 'id': 'sc6000-prime', 'generated': datetime.date.today().isoformat(),
    'identity': {'brand': 'Denon DJ', 'model': 'SC6000 PRIME', 'maker': 'inMusic Brands (Denon DJ)', 'category': 'media-player', 'decks': 1, 'layers': 2, 'mixer_channels': 0,
                 'year_released': V(2020, '3p', 'raw/pages/press_digitaldjtips_announcement-sc6000-x1850.txt', 'announced January 2020 (NAMM), available Q2 2020'),
                 'item_no': None,
                 'naming': 'Show as "in the style of a standalone media player"; never as the maker\'s or as affiliated.',
                 'sibling': 'SC6000M PRIME (motorised platter version, same chassis)',
                 'variants': [
                     {'name': 'SC6000M PRIME', 'v': 'same chassis and screen; 8.5 in motorised aluminium platter with slipmat and 7 in control vinyl, '
                      'a Torque Adjust rotary switch in place of Wheel Adjust and a Motor key in place of Vinyl; 7.08 kg (guide p.67) / 7.01 kg (maker page)',
                      'c': 'pub', 'src': SIB, 'also': [PPM, SPEC2]},
                     {'name': 'SC6000 PRIME firmware / manual revisions', 'v': 'guides v1.2 to v5.4.0 cover the same hardware; platter display size given as 3.5, 2.0 and 2.2 in across revisions',
                      'c': 'pub', 'src': 'raw/NOT-FOUND.md'}]},
    'coordinate_system': {'units': 'mm', 'top': 'origin at the rear-left corner seen from above, DJ at the bottom; x right, y toward the DJ (plan positions)',
                          'screen_panel': 'controls give plan x, y; base_z is the tilted panel surface height above the deck at that point; tilt 18.35 deg toward the DJ',
                          'front': 'x as on top, z up from the desk; face "chin" is set back face_setback_mm', 'rear': 'x in the unit frame; x_rear_view from the viewer\'s left looking at the back; z up from the desk; face "io_plate" is set back face_setback_mm',
                          'left_panel': 'y as on top, z up from the desk', 'right_panel': 'y as on top, z up from the desk',
                          'heights': f'h is height above the top face; the deck top is {TOPZ} mm above the desk'},
    'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party (in the saved page text)',
                        'drw': 'measured on the maker\'s vector drawings (guide v5.4.0 p.11 top, p.14 front and rear) scaled by the published width',
                        'photo': 'measured on a maker render or photo', 'est': 'estimate', 'mem': 'model memory, not checked'},
    'body': body, 'materials': materials, 'specs': specs, 'io': io,
    'top_panel': {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': prints,
                  'print_source': 'legends and frames re-set as text and shapes from the drawing and maker-render positions; brand_mark zones left blank'},
    'left_panel': left_panel, 'right_panel': right_panel, 'front_panel': front, 'rear_panel': rear,
    'internals': internals, 'models_3d': models_3d, 'reference_files': reference_files, 'reference_links': reference_links, 'gaps': gaps,
}
json.dump(dossier, open(os.path.join(HERE, 'dossier.json'), 'w'), indent=1, ensure_ascii=False)
print('controls', len(controls), 'prints', len(prints), 'front', len(front['controls']), 'rear', len(rear_controls), 'files', len(reference_files), 'links', len(reference_links))
