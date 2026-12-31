"""Build xdj-xz/dossier.json from the measurements taken on the manual's vector drawings (DRI1625B p.29 top view,
p.23 rear view and front inset) and the maker's orthographic top render. All numbers were read with tools/features.py,
tools/near.py and tools/circles.py on the p.29 top drawing (k = 878.0 / 326.558 = 2.688649 mm per pt) and on the p.23 rear
drawing (k = 878.0 / 368.519 = 2.38251 mm per pt). Colours were sampled from the maker top render (5.1777 px per mm).
usage: python3 -I tools/build_dossier.py  (writes dossier.json next to tools/)"""
import json, math, os, datetime, collections

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAN = 'raw/manuals/XDJ_XZ_DRI1625B_manual_EN.pdf'
M29, M23 = MAN + '#page=29', MAN + '#page=23'
QS = 'raw/manuals/XDJ_XZ_DRH1642B_quickstart_manual_EN.pdf'; S20 = QS + '#page=20'
ZT = 'raw/photos-retailer/zzounds_XDJ-XZ_prm_top_191011_809495.jpg'
ZA = 'raw/photos-retailer/zzounds_XDJ-XZ_prm_angle_191011_809495.jpg'
ZF = 'raw/photos-retailer/zzounds_XDJ-XZ_prm_frontangle_191011_809495.jpg'
PROD = 'raw/pages/pioneerdj_product_xdj-xz.txt'; SPEC = 'raw/pages/wayback_pioneerdj_specifications_2021.txt'
NEWS = 'raw/pages/pioneerdj_news_2019_xdj-xz-launch.txt'
GOLD = 'raw/pages/pioneerdj_news_2020_gold-xdj-xz-n.txt'; WHITE = 'raw/pages/pioneerdj_news_2022_white-xdj-xz-w.txt'

W, D = 878.0, 443.01          # main top face (drw; width = published width; depth = top face only, the housing stands out behind)
TOP = 86.7                    # top face above the desk (drw, rear view)
DX = 578.0                    # right deck = left deck moved right by this (drw)
# ---- screen housing: a tilted block across x 298.5..579.5 standing 23.1 mm out behind the rear edge
HX0, HX1 = 298.5, 579.5
HY_F, HY_RT, HY_RB = 109.99, -14.8, -23.08   # plan y: top front edge, rear top edge, foot of the slanted rear face
HZ_R = 117.6                  # rear top edge above the desk (drw, rear view; published max. height 118.4)
HZ_F = TOP + 1.5              # front edge (drw, front inset: the glass window reaches down to the top face; est +-1.5)
HTAN = (HZ_R - HZ_F) / (HY_F - HY_RT); HT = round(math.degrees(math.atan(HTAN)), 2)
def hz(y): return HZ_F + (HY_F - y) * HTAN          # housing top plane, height above the desk

def T(v, c, src=None, note=None):
    d = {'v': v, 'c': c, 'src': src}
    if note: d['note'] = note
    return d

def conf(pos='drw', size='drw', h='est', tp=0.3, ts=0.3, th=1.5):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}

C = []
def add(id, section, type, name, x, y, src=M29, cf=None, **kw):
    c = {'id': id, 'section': section, 'type': type, 'name': name, 'x': round(x, 2), 'y': round(y, 2)}
    c.update(kw); c['surface'] = 'top'; c['conf'] = cf or conf(); c['src'] = src; C.append(c); return c
KN = dict(shape='round', style='knob_pointer')

# ------------------------------------------------------------------ MIC strip (rear-left; manual mixer/effect section items 1-6, p.92-93)
for n, y in [(1, 29.0), (2, 63.5)]:
    add(f'mic.mic{n}_switch', 'mic', 'switch', f'MIC {n} OFF / ON switch', 87.0, y, w=21.5, d=7.9, h=5.0, shape='slide', style='slide_2pos', orientation='horizontal',
        lever={'w': 7.0, 'd': 6.4, 'h': 4.0, 'position': 0, 'c': 'photo', 'src': ZT, 'note': 'lever size from the top render; h est'}, frame={'w': 21.5, 'd': 12.4},
        positions=['OFF', 'ON'], manual_ref='mixer 1 (p.92)', function=f'microphone {n} on / off', cf=conf(h='est', th=2.0))
    add(f'mic.mic{n}_indicator', 'mic', 'led_meter', f'MIC {n} ON indicator', 91.15, y - 14.33, w=4.0, d=1.3, style='indicator',
        leds={'count': 1, 'pitch': 1, 'shape': 'rect', 'w': 4.0, 'd': 1.3, 'colors': ['#f23b3b'], 'lit': 1}, light='#f23b3b', manual_ref='mixer 1 (p.92)',
        function='lights when the mic is on', cf=conf(h='est', th=0.5))
    add(f'mic.level_{n}', 'mic', 'knob', f'MIC {n} LEVEL knob', 141.0, y + 0.01, dia=11.5, skirt_dia=13.85, h=18.2, shape='round', style='knob_pointer_grey_cap',
        body_color='#8d8d90', cap_color='#b3b3b6', label='LEVEL', scale={'dots': 11}, side_labels=['-∞', '0'], manual_ref='mixer 3 (p.93)',
        function=f'MIC {n} input level', cf=conf(h='drw', th=1.0), h_note='rear view silhouette (drw)')
    for band, x in [('LOW', 171.0), ('MID', 201.0), ('HI', 231.0)]:
        add(f'mic.eq_{band.lower()}_{n}', 'mic', 'knob', f'MIC {n} EQ {band} knob', x, y + 0.01, dia=13.0, skirt_dia=16.0, h=17.0, **KN, label=band,
            scale={'dots': 11, 'centre_mark': True}, side_labels=['-12', '+12'], manual_ref='mixer 4 (p.93)', function=f'MIC {n} {band} EQ, -12 to +12 dB',
            cf=conf(h='drw', th=1.0))
add('mic.talk_over', 'mic', 'button', 'MIC TALK OVER button', 108.51, 46.01, dia=11.31, hole_dia=13.0, h=3.0, shape='round', style='round_unlit_led_dot',
    led_dot={'dia': 4.0, 'color': '#f2323a'}, light='#f2323a', side_label=[None, 'TALK OVER'], manual_ref='mixer 2 (p.93)',
    function='talk-over: other channels drop by 18 dB (default) while the mic is used')
add('mic.fbr_mode', 'mic', 'switch', 'FEEDBACK REDUCER LIGHT / HEAVY switch', 266.0, 41.5, w=21.5, d=7.9, h=5.0, shape='slide', style='slide_2pos', orientation='horizontal',
    lever={'w': 7.0, 'd': 6.4, 'h': 4.0, 'position': 1, 'c': 'photo', 'src': ZT, 'note': 'shown at HEAVY as in the render'}, frame={'w': 21.5, 'd': 12.4},
    positions=['LIGHT', 'HEAVY'], manual_ref='mixer 6 (p.93)', function='narrow (LIGHT) or wide (HEAVY) notch filter', cf=conf(h='est', th=2.0))
add('mic.fbr_on', 'mic', 'button', 'FEEDBACK REDUCER (ON) button', 266.0, 63.51, w=18.7, d=7.11, hole={'w': 21.1, 'd': 9.51}, h=2.5, shape='rounded_rect',
    style='lit_full', light='#3fe01c', cap_text='ON', manual_ref='mixer 5 (p.93)', function='feedback reducer on / off')

# ------------------------------------------------------------------ MASTER / BOOTH / USB strip (rear-right; mixer items 33-36, USB section p.30)
add('master.level', 'master', 'knob', 'MASTER LEVEL knob', 612.08, 32.01, dia=11.5, skirt_dia=13.84, h=18.2, **KN, label='LEVEL', scale={'dots': 11},
    side_labels=['-∞', '0'], manual_ref='mixer 33 (p.96)', function='MASTER 1 / 2 output level', cf=conf(h='drw', th=1.0))
add('master.cue', 'master', 'button', 'MASTER CUE button', 612.0, 63.58, w=17.7, d=7.1, hole={'w': 20.4, 'd': 9.4}, h=2.5, shape='rounded_rect', style='lit_full',
    light='#ffa21a', cap_text='CUE', manual_ref='mixer 18 (p.94)', function='headphone cue for the master')
MM_COLS = ['#acff0d'] * 5 + ['#fea007'] * 4 + ['#ff2a1a'] * 2
for ch, y in [('L', 26.01), ('R', 38.0)]:
    add(f'master.meter_{ch.lower()}', 'master', 'led_meter', f'Master level indicator {ch}', 672.0, y, w=74.3, d=1.3, orientation='horizontal', style='led_bar',
        leds={'count': 11, 'pitch': 7.0, 'shape': 'rect', 'w': 4.34, 'd': 1.3, 'colors': MM_COLS, 'lit': 11,
              'scale_db': [-24, -15, -9, -6, -3, 0, 3, 6, 9, 12, 15]}, manual_ref='mixer 34 (p.96)', function='master level; CLIP flashes above 15',
        notes='11 LEDs per row, x 637..707 at 7.0 mm pitch (drw); colours from the maker render (all lit)', cf=conf(h='est', th=0.5))
for band, x in [('LOW', 642.0), ('MID', 672.0), ('HI', 702.0)]:
    add(f'master.eq_{band.lower()}', 'master', 'knob', f'Master EQ {band} knob', x, 63.51, dia=13.0, skirt_dia=16.0, h=17.0, **KN, label=band,
        scale={'dots': 11, 'centre_mark': True}, side_labels=['-26', '+6'], manual_ref='mixer 35 (p.97)', function=f'master {band} EQ', cf=conf(h='drw', th=1.0))
add('master.booth_level', 'master', 'knob', 'BOOTH LEVEL knob', 737.01, 63.58, dia=11.5, skirt_dia=13.85, h=17.0, **KN, label='BOOTH LEVEL', label_lines=['BOOTH', 'LEVEL'],
    scale={'dots': 11}, side_labels=['-∞', '0'], manual_ref='mixer 36 (p.97)', function='booth output level', cf=conf(h='drw', th=1.0))
for k, x in enumerate([777.01, 820.51]):
    add(f'usb.port_{k + 1}', 'usb', 'socket', f'USB {k + 1} slot (USB-A, storage)', x, 35.0, w=21.1, d=17.6, style='usb_a', opening={'w': 12.5, 'hgt': 5.1},
        well={'w': 21.1, 'd': 17.6, 'rect': [x - 10.55, 26.2, x + 10.55, 43.81]}, label=f'USB {k + 1}', sublabel_top='5V ⎓ 1A', manual_ref='USB 3 (p.30)',
        function='USB storage device (5 V / 1 A)', cf=conf(size='drw', h='est'))
    add(f'usb.indicator_{k + 1}', 'usb', 'led_meter', f'USB {k + 1} indicator', [777.02, 820.75][k], 49.97, w=12.99, d=1.51, style='indicator',
        leds={'count': 1, 'pitch': 1, 'shape': 'rect', 'w': 12.99, 'd': 1.51, 'colors': ['#fe1a1a'], 'lit': 1}, light='#fe1a1a', manual_ref='USB 2 (p.30)',
        function='lights / flashes while the unit talks to the USB device', cf=conf(h='est', th=0.5))
    add(f'usb.stop_{k + 1}', 'usb', 'button', f'USB {k + 1} STOP button', x, 63.51, dia=7.5, hole_dia=9.29, h=2.5, shape='round', style='round_unlit',
        label='— USB STOP', manual_ref='USB 1 (p.30)', function=f'press for 2 s before removing the USB {k + 1} device')
add('usb.master_rec', 'usb', 'button', 'MASTER REC (WAKE UP) button', 855.51, 35.01, dia=7.39, hole_dia=9.28, h=2.5, shape='round', style='round_unlit_led_dot',
    led_dot={'dia': 3.1, 'color': '#e8262c'}, light='#e8262c', label='MASTER REC', sublabel='WAKE UP', sublabel_boxed=True, manual_ref='USB 4 (p.30)',
    function='record the master to the USB 2 device; wake from standby')
add('usb.track_mark', 'usb', 'button', 'TRACK MARK button', 855.51, 63.51, dia=7.5, hole_dia=9.29, h=2.5, shape='round', style='round_unlit', label='TRACK MARK',
    manual_ref='USB 5 (p.30)', function='split the recording into a new file')

# ------------------------------------------------------------------ screen housing: 7-inch touch screen and the browse keys (browse section p.66-68)
cT = math.cos(math.radians(HT))
GL = (10.54, 109.46); AC = (16.38, 100.28)          # glass window and active area, plan y (drw)
d_slope = (GL[1] - GL[0]) / cT; y_slope = GL[1] - d_slope / 2
s_front = (GL[1] - AC[1]) / cT; s_rear = (GL[1] - AC[0]) / cT; s_d = s_rear - s_front; s_y = y_slope + d_slope / 2 - (s_front + s_rear) / 2
add('screen.display', 'screen', 'display', '7-inch colour LCD touch screen', 439.0, y_slope, w=165.51, d=round(d_slope, 2),
    plan={'x0': 356.24, 'x1': 521.75, 'y0': GL[0], 'y1': GL[1], 'note': 'glass window seen from above (drw)'},
    screen={'x': 439.0, 'y': round(s_y, 2), 'w': 155.5, 'd': round(s_d, 2), 'plan_y0': AC[0], 'plan_y1': AC[1], 'plan_d': round(AC[1] - AC[0], 2)},
    tilt_deg=HT, raise_mm=round(hz(GL[1]) - TOP, 2), housing={'w': HX1 - HX0, 'd': round(HY_F - HY_RT, 2), 'color': '#0a0a0b', 'plan_x0': HX0, 'plan_x1': HX1},
    style='lcd_touch_tilted', accent='#2f8cff', bezel_mm=0.5, diagonal_in=T(7, 'pub', PROD, '"7-inch LCD touch screen"'),
    resolution=T(None, 'est', None, 'not published in the saved sources; reviews only say "low resolution" (raw/pages/review_digitaldjtips_review.txt)'),
    notes=f'y and d are along the tilted glass (the engine pivots the glass about its front edge, plan y {GL[1]}). In plan the glass window spans x 356.24..521.75, '
          f'y {GL[0]}..{GL[1]}; the active area x 361.25..516.75, y {AC[0]}..{AC[1]} (155.5 x 83.9 mm in plan, {155.5:.1f} x {(AC[1] - AC[0]) / cT:.1f} along the slope; '
          f'a 7-inch 15:9 panel is about 154.2 x 92.5, a 7-inch 16:9 panel 155.0 x 87.2).',
    manual_ref='browse 15 (main display, p.68)', function='browse, waveforms, settings; touch', cf=conf(h='drw', tp=0.4, ts=0.5, th=1.5))
def hk(id, name, x, y, **kw):
    kw.setdefault('type', 'button')
    return add('screen.' + id, 'screen', kw.pop('type'), name, x, y, base_z=round(hz(y) - TOP, 2), tilt_deg=HT, on_housing=True, **kw)
for lab, y, col, ref in [('rekordbox', 14.47, '#d8d8de', 'browse 5'), ('LINK', 30.11, '#1f8cff', 'browse 4'), ('USB 1', 45.52, '#c8f000', 'browse 3'), ('USB 2', 61.04, '#c8f000', 'browse 3')]:
    hk(lab.lower().replace(' ', ''), f'{lab} button', 327.2, y, w=18.31, d=6.12, hole={'w': 21.2, 'd': 8.93}, h=2.2, shape='rounded_rect', style='framed', light=col,
       cap_text=lab, manual_ref=ref + ' (p.66-67)', function={'rekordbox': 'rekordbox (LINK Export) source', 'LINK': 'DJ software (PC / Mac) mode',
                                                             'USB 1': 'browse the USB 1 device', 'USB 2': 'browse the USB 2 device'}[lab], cf=conf(h='est', th=1.0))
hk('time_mode', 'TIME MODE (AUTO CUE) button', 327.2, 80.79, dia=8.25, hole_dia=9.6, h=2.5, shape='round', style='round_unlit', manual_ref='browse 2 (p.66)',
   function='elapsed / remaining time; hold: auto cue', legend_note='TIME MODE / AUTO CUE legends are in body.screen_housing.prints')
hk('deck_quantize', 'DECK QUANTIZE button', 327.2, 98.26, dia=8.25, hole_dia=9.6, h=2.5, shape='round', style='round_unlit_led_dot', led_dot={'dia': 3.0, 'color': '#e8262c'},
   light='#e8262c', manual_ref='browse 1 (p.66)', function='quantize on / off for the deck')
for lab, x, ref in [('BROWSE', 385.6, 'browse 6'), ('TAG LIST', 421.18, 'browse 7'), ('INFO', 456.82, 'browse 8'), ('MENU', 492.42, 'browse 9')]:
    hk(lab.lower().replace(' ', '_'), f'{lab} button', x, 0.7, w=26.9, d=5.23, hole={'w': 29.77, 'd': 8.04}, h=2.2, shape='rounded_rect', style='framed', light='#d4fd00',
       cap_text=lab, manual_ref=ref + ' (p.67)', function={'BROWSE': 'browse screen; hold: SEARCH', 'TAG LIST': 'tag list', 'INFO': 'track information',
                                                          'MENU': 'menu; hold: UTILITY'}[lab], cf=conf(h='est', th=1.0))
for lab, x, y, ref in [('BACK', 543.5, 19.87, 'browse 10'), ('TAG TRACK / REMOVE', 558.1, 19.87, 'browse 11'), ('TRACK FILTER / EDIT', 543.5, 64.83, 'browse 14'),
                       ('SHORT CUT', 558.1, 64.83, 'browse 13')]:
    hk(lab.split(' /')[0].lower().replace(' ', '_'), f'{lab} button', x, y, w=12.18, d=16.32, h=2.0, shape='rounded_rect', style='unlit_grey', corner_r=1.5,
       manual_ref=ref + ' (p.68)', function=lab.lower(), notes='dark grey keys round the browse encoder; their legends are housing prints', cf=conf(h='est', th=1.0))
hk('encoder', 'Rotary selector (browse encoder, push)', 550.8, 45.1, type='encoder', dia=15.02, ring_dia=38.0, h=13.0, shape='round', style='encoder_large_ring',
   ring={'centre': [550.8, 42.56], 'dia': 38.0, 'inner_dia': 30.84, 'collar_dia': 25.0, 'finish': 'dished black ring with a white inner collar'},
   manual_ref='browse 12 (p.68)', function='turn: scroll; push: enter / load', notes='ring centred at y 42.56; the knob top reads 2.5 mm nearer the DJ in plan because the housing is tilted',
   cf=conf(h='est', th=2.0))
for k, x in enumerate([539.2, 562.3]):
    hk(f'load_{k + 1}', f'LOAD {k + 1} button', x, 94.22, w=12.38, d=5.87, hole={'w': 15.46, 'd': 8.83}, h=2.2, shape='rounded_rect', style='framed', light='#e8e8ea',
       cap_text=str(k + 1), manual_ref='browse 16 (p.68)', function=f'load the selected track to deck {k + 1}', cf=conf(h='est', th=1.0))

# ------------------------------------------------------------------ decks (deck section, manual p.32-35; jog display p.36)
PADC = ['#cc2027', '#17c0fa', '#c5eb01', '#383ef9', '#26da68', '#e6771a', '#2b68f9', '#dbcd2d']
def deck(n):
    s = f'deck_{"left" if n == 1 else "right"}'; ox = 0 if n == 1 else DX
    def a(id, name, x, y, **kw): return add(f'{s}.{id}', s, kw.pop('type', 'button'), name, x + ox, y, **kw)
    a('loop_in', 'LOOP IN/CUE (IN ADJUST) button', 25.0, 103.0, dia=16.57, hole_dia=19.5, h=4.0, shape='round', style='round_lit_metal_bezel', light='#ffae04',
      label='IN/CUE', sublabel='IN ADJUST', sublabel_boxed=True, manual_ref='deck 2 (p.32)', function='loop in point; in a loop: adjust it', cf=conf(h='est', th=1.0))
    a('loop_out', 'LOOP OUT (OUT ADJUST) button', 50.52, 103.0, dia=16.57, hole_dia=19.5, h=4.0, shape='round', style='round_lit_metal_bezel', light='#ffae04',
      label='OUT', sublabel='OUT ADJUST', sublabel_boxed=True, manual_ref='deck 1 (p.32)', function='loop out point; in a loop: adjust it', cf=conf(h='est', th=1.0))
    a('reloop', 'RELOOP/EXIT button', 81.0, 103.0, dia=11.3, hole_dia=13.0, h=3.0, shape='round', style='round_unlit_led_dot', light='#ff9a1a',
      led_dot={'dia': 3.6, 'color': '#ff9a1a'}, label='RELOOP/EXIT', manual_ref='deck 3 (p.32)', function='reloop / exit the loop')
    a('loop_cutter', '4/8BEAT (LOOP CUTTER) button', 25.0, 133.0, dia=9.0, hole_dia=11.2, h=2.5, shape='round', style='round_unlit', manual_ref='deck 4 (p.32)',
      function='4-beat auto loop (hold: 8 beats); in a loop: halve it', legend_note='4/8BEAT and LOOP CUTTER legends are prints to the right')
    a('slip', 'SLIP button', 25.0, 163.01, dia=11.3, hole_dia=13.0, h=3.0, shape='round', style='round_unlit_led_dot', light='#f0283a', led_dot={'dia': 3.6, 'color': '#f0283a'},
      side_label=[None, 'SLIP'], manual_ref='deck section (p.33)', function='slip mode')
    for id, nm, x, ic, sub in [('call_prev', 'CUE/LOOP CALL ◄ (LOOP 1/2X) button', 178.0, 'arrow_left', '1/2X'), ('call_next', 'CUE/LOOP CALL ► (LOOP 2X) button', 199.05, 'arrow_right', '2X')]:
        a(id, nm, x, 103.01, dia=8.45, hole_dia=9.6, h=2.5, shape='round', style='round_icon', cap_icon=ic, sublabel=sub, manual_ref='deck 14 (p.33)',
          function='call the previous / next stored cue or loop; in a loop: halve / double it')
    a('delete', 'DELETE button', 222.5, 103.01, dia=9.09, hole_dia=13.8, h=2.8, shape='round', style='round_unlit_metal_bezel', label='DELETE', manual_ref='deck 15 (p.34)',
      function='delete the called cue / loop', bezel_dia=12.37)
    a('memory', 'MEMORY button', 242.49, 103.01, dia=7.5, hole_dia=9.3, h=2.5, shape='round', style='round_unlit', label='MEMORY', manual_ref='deck 16 (p.34)',
      function='store a cue / loop point')
    a('vinyl_speed_adjust', 'VINYL SPEED ADJUST knob', 277.49, 103.01, type='knob', dia=10.5, skirt_dia=15.0, h=19.2, **KN, label='VINYL SPEED ADJUST',
      label_lines=['VINYL', 'SPEED ADJUST'], scale={'dots': 7}, manual_ref='deck 17 (p.34)', function='touch / release speed in vinyl mode',
      notes='end symbols (slow and fast ramps) printed below; rear-view silhouette h 19.2', cf=conf(h='drw', th=1.0))
    a('jog_mode', 'JOG MODE (VINYL) button', 277.5, 133.01, w=14.8, d=8.7, hole={'w': 21.6, 'd': 13.6}, h=2.5, shape='rounded_rect', style='framed', light='#0aabff',
      cap_text='VINYL', label='JOG MODE', manual_ref='deck 18 (p.34)', function='vinyl (scratch) or CDJ jog mode')
    a('jog_adjust', 'JOG ADJUST knob', 255.02, 159.0, type='knob', dia=10.43, skirt_dia=16.0, h=8.0, shape='round', style='knob_pointer', label='JOG ADJUST',
      scale={'dots': 7}, side_labels=['LIGHT', 'HEAVY'], manual_ref='deck 19 (p.34)', function='jog wheel weight', cf=conf(h='drw', th=1.5))
    a('direction', 'DIRECTION (REV) button', 25.01, 205.51, w=14.8, d=8.7, hole={'w': 21.6, 'd': 13.6}, h=2.5, shape='rounded_rect', style='lit_full', light='#e01b1b',
      cap_text='REV', label='DIRECTION', manual_ref='deck section (p.33)', function='reverse playback')
    a('sync', 'BEAT SYNC (INST. DOUBLES) button', 269.51, 202.51, dia=11.5, h=2.5, shape='round', style='round_lit_ring', light='#e8e8ee', cap_text='SYNC',
      group_label=None, manual_ref='deck 20 (p.34)', function='beat sync; with SHIFT instant doubles')
    a('master', 'MASTER button', 285.5, 202.51, dia=11.5, h=2.5, shape='round', style='round_lit_ring', light='#fc9d06', cap_text='MASTER', manual_ref='deck 21 (p.34)',
      function='make this deck the sync master')
    a('tempo_range', 'TEMPO ±6/±10/±16/WIDE button', 274.0, 261.6, dia=8.0, hole_dia=9.6, h=2.5, shape='round', style='round_unlit', label='TEMPO',
      label_lines=['TEMPO', '±6/±10/±16/WIDE'], manual_ref='deck 22 (p.34)', function='tempo slider range')
    a('master_tempo', 'MASTER TEMPO button', 274.0, 284.1, dia=8.0, hole_dia=9.6, h=2.5, shape='round', style='round_unlit_led_dot', light='#f0283a',
      led_dot={'dia': 3.0, 'color': '#f0283a'}, label='MASTER TEMPO', label_lines=['MASTER', 'TEMPO'], manual_ref='deck 23 (p.35)', function='key lock')
    a('shift', 'SHIFT button', 25.0, 276.01, w=14.8, d=8.7, hole={'w': 21.6, 'd': 13.6}, h=2.5, shape='rounded_rect', style='framed', light='#c9c9cc', cap_text='SHIFT',
      manual_ref='deck section (p.33)', function='second functions')
    for id, nm, x, y, ic, ref in [('track_search_prev', 'TRACK SEARCH |◄◄ button', 30.01, 305.01, 'arrow_left', 'deck 10'), ('track_search_next', 'TRACK SEARCH ►►| button', 46.0, 305.01, 'arrow_right', 'deck 10'),
                                  ('search_rev', 'SEARCH ◄◄ button', 30.01, 329.0, 'arrow_left', 'deck 11'), ('search_fwd', 'SEARCH ►► button', 46.01, 329.0, 'arrow_right', 'deck 11')]:
        a(id, nm, x, y, dia=9.0, hole_dia=11.5, h=2.5, shape='round', style='round_icon', cap_icon=ic, manual_ref=ref + ' (p.33)',
          function='previous / next track' if 'track' in id else 'fast search')
    a('cue', 'CUE button', 38.01, 366.0, dia=36.3, h=4.0, shape='round', style='transport_metal_cap', light='#ff9108', cap_color='#373737', cap_text='CUE',
      ring_width_mm=3.6, manual_ref='deck 12 (p.33)', function='cue', cf=conf(h='est', th=1.5))
    a('play', 'PLAY/PAUSE button', 38.0, 412.0, dia=36.3, h=4.0, shape='round', style='transport_metal_cap', light='#3dca3f', cap_color='#373737', cap_icon='play_pause',
      label='PLAY / PAUSE', ring_width_mm=3.6, manual_ref='deck 13 (p.33)', function='play / pause', cf=conf(h='est', th=1.5))
    for k, (lab, col, ref) in enumerate([('HOT CUE', '#e8e8f0', 'deck 25'), ('BEAT LOOP', '#ff9f03', 'deck 26'), ('SLIP LOOP', '#06c3fe', 'deck 27'), ('BEAT JUMP', '#e6181a', 'deck 28')]):
        a('pad_mode_' + lab.lower().replace(' ', '_'), f'{lab} pad mode button', 102.0 + 32 * k, 351.01, w=26.31, d=6.32, hole={'w': 27.5, 'd': 7.5}, h=2.0,
          shape='rounded_rect', style='framed', light=col, cap_text=lab, sublabel='CALL' if k == 0 else None, sublabel_boxed=k == 0,
          manual_ref=ref + ' (p.35)', function=f'pad mode: {lab.lower()}' + ('; CALL: call hot cues' if k == 0 else ''))
    for r, y in enumerate([380.01, 412.06]):
        for k in range(4):
            a(f'pad{r * 4 + k + 1}', f'Performance pad {r * 4 + k + 1}', [102.06, 134.06, 166.05, 198.05][k], y, type='performance_pad', w=23.26, d=23.26, h=3.0,
              hole={'w': 24.2, 'd': 24.2}, corner_r=1.4, shape='rounded_rect', style='pad_rgb_edge_lit', light='RGB', photo_color=PADC[r * 4 + k], top_color='#1a1a1b',
              rim_mm=1.4, manual_ref='deck 29 (p.35)', function='performance pad (function set by the pad mode)', cf=conf(size='drw', h='est', th=1.0))
    a('tempo_reset', 'TEMPO RESET button', 240.0, 363.0, dia=9.09, hole_dia=13.81, h=2.8, shape='round', style='round_unlit_metal_bezel', bezel_dia=12.37,
      label='TEMPO RESET', label_lines=['TEMPO', 'RESET'], manual_ref='deck 30 (p.35)', function='play at the track\'s original tempo')
    a('tempo_reset_indicator', 'TEMPO RESET indicator', 253.0, 363.0, type='led_meter', w=4.45, d=1.05, style='indicator',
      leds={'count': 1, 'pitch': 1, 'shape': 'rect', 'w': 4.45, 'd': 1.05, 'colors': ['#b4f00c'], 'lit': 1}, light='#b4f00c', manual_ref='deck 30 (p.35)',
      function='lights while tempo reset is on', cf=conf(h='est', th=0.5))
    a('tempo', 'TEMPO slider', 274.0, 363.0, type='pitch_fader', slot={'x': 274.0 + ox, 'y0': 309.8, 'y1': 416.2, 'w': 2.0},
      travel_conf=T(None, 'est', None, 'not published in the saved sources; slot 106.4 mm, printed scale 100.0 mm (drw)'),
      cap={'w': 18.0, 'd': 19.0, 'h': 15.0, 'color': '#1c1c1e', 'finish': 'black with a chrome centre band', 'line_color': '#d9d9dc'},
      scale={'x0': 263.4 + ox, 'x1': 284.6 + ox, 'y0': 313.0, 'y1': 413.0, 'ticks': 51, 'pitch_mm': 2.0, 'major_every': 5},
      well={'rect': [261.65 + ox, 301.4, 286.35 + ox, 424.6], 'r': 3.0}, h=15.0, shape='slot', style='pitch_100', orientation='vertical',
      manual_ref='deck 24 (p.35)', function='tempo; minus at the rear, plus toward the DJ', cf=conf(h='est', th=2.0))
    a('jog', 'Jog wheel with On Jog Display', 150.0, 226.01, type='jog_wheel', dia=205.8, top_dia=172.2, recess_dia=218.1, h=13.6, hub_dia=80.1, display_dia=66.6,
      shape='round', style='jog_scalloped_display', scallops=24, scallop_len_mm=14.5, scallop_w_mm=8.5, top_finish='satin', top_color='#121213',
      rim_color='#38383b', ring_count=0, hub_color='#0b0b0c', display_accent='#e85a2a', top_ring={'inner_dia': 172.16, 'outer_dia': 174.29, 'color': '#c9cacd'},
      rim_dots={'count': 24, 'dia': 2.2, 'note': 'small dots between the scallops (drw)'}, touch='touch-sensitive top',
      centre_print={'legends': ['MODE', 'SLIP', 'VINYL', 'SYNC', 'BEAT SYNC', 'MASTER'], 'note': 'printed round the on-jog display (render)'},
      profile='rotating part 205.8 mm in a 218.1 mm recess; black top 172.2 mm with a thin silver ring at 172.2..174.3; 24 oval finger scallops on the sloped rim '
              'with small dots between them; an 80.1 mm black centre ring round the 66.6 mm colour On Jog Display; top 13.6 mm above the panel (rear view)',
      manual_ref='deck section / jog display (p.33, p.36)', function='scratch / bend / search; the On Jog Display shows the playhead, cue and mode',
      dia_check='drawing 205.8 mm vs published "Jog Wheel 206 mm" (-0.1 %)', cf={'pos': 'drw', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 0.3, 'size': 0.5, 'h': 1.0}})
deck(1); deck(2)

# ------------------------------------------------------------------ mixer (mixer/effect section items 7-32, p.93-96)
def mx(id, name, x, y, **kw): return add('mixer.' + id, 'mixer', kw.pop('type', 'knob'), name, x, y, **kw)
for ch, x in [(3, 326.5), (4, 551.5)]:
    mx(f'input_ch{ch}', f'CH{ch} input selector (USB / LINE / PHONO)', x, 130.0, type='switch', w=17.0, d=7.79, h=5.0, shape='slide', style='slide_3pos', orientation='horizontal',
       lever={'w': 7.0, 'd': 6.0, 'h': 3.5, 'position': 0, 'c': 'photo', 'src': ZT, 'note': 'h est'}, positions=['USB (computer icon)', 'LINE', 'PHONO'],
       label=f'CH {ch} INPUT', manual_ref='mixer 13 (p.94)', function=f'channel {ch} source', cf=conf(h='est', th=2.0))
mx('aux_switch', 'AUX OFF / LINE / PORTABLE selector', 326.51, 172.49, type='switch', w=16.99, d=7.8, h=5.0, shape='slide', style='slide_3pos', orientation='horizontal',
   lever={'w': 7.0, 'd': 6.0, 'h': 3.5, 'position': 0, 'c': 'photo', 'src': ZT, 'note': 'h est'}, positions=['OFF', 'LINE', 'PORTABLE'], manual_ref='mixer 12 (p.94)',
   function='AUX source', cf=conf(h='est', th=2.0))
mx('aux_trim', 'AUX TRIM knob', 326.5, 202.51, dia=13.0, skirt_dia=16.0, h=17.0, **KN, label='TRIM', scale={'dots': 11}, side_labels=['-∞', '+9'], manual_ref='mixer 11 (p.94)',
   function='AUX input level', cf=conf(h='drw', th=1.0))
for lab, x, y in [('SPACE', 309.5, 241.0), ('DUB ECHO', 326.5, 241.0), ('SWEEP', 343.5, 241.0), ('NOISE', 309.5, 261.0), ('CRUSH', 326.5, 261.0), ('FILTER', 343.5, 261.0)]:
    mx('scfx_' + lab.lower().replace(' ', '_'), f'SOUND COLOR FX {lab} button', x, y, type='button', w=9.5, d=6.49, hole={'w': 12.4, 'd': 9.4}, h=2.2,
       shape='rounded_rect', style='framed', light='#e8e8ee', cap_text=lab.replace(' ', '\n'), manual_ref='mixer 10 (p.94)', function=f'Sound Color FX: {lab.lower()}')
mx('parameter', 'SOUND COLOR FX PARAMETER knob', 326.5, 291.01, dia=13.0, skirt_dia=16.0, h=17.0, **KN, label='PARAMETER', scale={'dots': 11}, side_labels=['MIN', 'MAX'],
   manual_ref='mixer 9 (p.94)', function='Sound Color FX parameter', cf=conf(h='drw', th=1.0))
mx('hp_mix', 'HEADPHONES MIX knob', 326.49, 337.91, dia=13.0, skirt_dia=16.0, h=17.0, **KN, label='MIX', scale={'dots': 11, 'centre_mark': True}, side_labels=['CUE', 'MASTER'],
   manual_ref='mixer 8 (p.93)', function='cue / master balance in the headphones', cf=conf(h='drw', th=1.0))
mx('hp_level', 'HEADPHONES LEVEL knob', 326.5, 373.0, dia=13.0, skirt_dia=16.0, h=17.0, **KN, label='LEVEL', scale={'dots': 11}, side_labels=['-∞', '0'],
   manual_ref='mixer 7 (p.93)', function='headphone level', cf=conf(h='drw', th=1.0))
CHX = {3: 374.5, 1: 417.5, 2: 460.5, 4: 503.5}
CH_COLS = ['#ea4040', '#e44040'] + ['#eaa640'] * 4 + ['#9dea01'] * 5
for ch, x in CHX.items():
    mx(f'trim_{ch}', f'CH{ch} TRIM knob', x, 130.08, dia=11.5, skirt_dia=13.85, h=17.0, shape='round', style='knob_pointer_grey_cap', body_color='#8d8d90', cap_color='#a9a9ac',
       label='TRIM', scale={'dots': 11}, side_labels=['-∞', '+9'], manual_ref='mixer 14 (p.94)', function=f'channel {ch} input gain', cf=conf(h='drw', th=1.0))
    for band, y in [('HI', 159.0), ('MID', 188.01), ('LOW', 217.01)]:
        mx(f'eq_{band.lower()}_{ch}', f'CH{ch} EQ/ISO {band} knob', x, y, dia=13.0, skirt_dia=16.0, h=17.0, **KN, label=band, scale={'dots': 11, 'centre_mark': True},
           side_labels=['-26/-∞', '+6'], manual_ref='mixer 16 (p.94)', function=f'channel {ch} {band} EQ (or isolator)', cf=conf(h='drw', th=1.0))
    mx(f'color_{ch}', f'CH{ch} COLOR knob (Sound Color FX)', x, 251.34, dia=14.82, skirt_dia=17.5, h=21.0, shape='round', style='knob_pointer_metal_skirt',
       label='COLOR', scale={'arc': True, 'centre_mark': True}, side_labels=['LOW', 'HI'], manual_ref='mixer 17 (p.94)', function='Sound Color FX amount for this channel',
       cf=conf(h='drw', th=1.5))
    mx(f'cue_{ch}', f'CH{ch} CUE button', x, 276.01, type='button', w=17.7, d=7.1, hole={'w': 20.4, 'd': 9.4}, h=2.5, shape='rounded_rect', style='lit_full', light='#fbbb02',
       cap_text='CUE', manual_ref='mixer 18 (p.94)', function=f'headphone cue for channel {ch}')
    mx(f'meter_{ch}', f'CH{ch} level indicator', x - 18.01, 188.01, type='led_meter', w=1.3, d=65.0, orientation='vertical', style='led_bar',
       leds={'count': 11, 'pitch': 6.5, 'y0': 155.51, 'shape': 'rect', 'w': 1.3, 'd': 4.35, 'colors': CH_COLS, 'lit': 11, 'scale_db': [15, 12, 9, 6, 3, 0, -3, -6, -9, -15, -24]},
       window={'rect': [x - 20.11, 150.25, x - 15.91, 225.75], 'color': '#050506'}, manual_ref='mixer 15 (p.94)', function=f'channel {ch} level',
       notes='11 LEDs, 2 red, 4 orange, 5 green (render: all lit)', cf=conf(h='est', th=0.5))
    mx(f'fader_{ch}', f'CH{ch} channel fader', x, 327.5, type='channel_fader', slot={'x': x, 'y0': 302.0, 'y1': 353.0, 'w': 3.0},
       travel_conf=T(None, 'est', None, 'not published in the saved sources; slot 51 mm, printed scale 44.0 mm (0-10, 4.40 mm pitch)'),
       cap={'w': 20.8, 'd': 9.0, 'h': 14.0, 'color': '#141415', 'finish': 'black with a white centre line', 'line_color': '#f4f4f4'},
       h=14.0, shape='slot', style='fader_flat', orientation='vertical', manual_ref='mixer 19 (p.95)', function=f'channel {ch} level',
       notes='cap drawn at the position shown in the maker top render (about 5)', cf=conf(pos='photo', h='est', tp=1.0, th=2.0))
    mx(f'xf_assign_{ch}', f'CH{ch} CROSSFADER ASSIGN (A / THRU / B) switch', x, 380.0, type='switch', w=12.0, d=6.0, frame={'w': 26.5, 'd': 8.9}, h=5.0, shape='slide',
       style='slide_3pos', orientation='horizontal', lever={'w': 5.4, 'd': 6.0, 'h': 3.5, 'position': 1, 'c': 'photo', 'src': ZT, 'note': 'shown at THRU as in the render'},
       positions=['A', 'THRU', 'B'], manual_ref='mixer 20 (p.95)', function=f'assign channel {ch} to side A or B of the crossfader', cf=conf(h='est', th=2.0))
mx('crossfader', 'Crossfader', 439.0, 417.5, type='crossfader', slot={'y': 417.5, 'x0': 411.4, 'x1': 466.6, 'w': 3.0}, slot_length_mm=55.2,
   travel_conf=T(None, 'est', None, 'not published; slot 55.2 mm on the drawing'),
   cap={'w': 11.8, 'd': 20.81, 'h': 14.0, 'color': '#1d1d1f', 'finish': 'dark grey with a light centre line (maker renders)', 'line_color': '#d4d4d6'}, h=14.0, shape='slot',
   style='fader_flat', orientation='horizontal', manual_ref='mixer 32 (p.96)', function='crossfade between A and B', cf=conf(h='est', th=2.0))
# BEAT FX column
mx('x_pad', 'X-PAD (Beat FX touch strip)', 553.2, 173.5, type='touch_strip', w=47.0, d=25.5, style='touch_xpad', light='#e8e8ee',
   segments=['1/16', '1/8', '1/4', '1/2', '3/4', '1', '2', '4'], segment_cols=[535.4, 547.0, 558.7, 570.3], segment_rows=[167.0, 180.0],
   manual_ref='mixer 21 (p.95)', function='touch to run Beat FX; position sets the beat / parameter', cf=conf(h='est', th=0.5))
for id, ic, x in [('beat_down', 'arrow_left', 537.02), ('beat_up', 'arrow_right', 565.97)]:
    mx(id, f'BEAT {"◄" if "down" in id else "►"} button', x, 202.54, type='button', w=12.54, d=6.44, hole={'w': 14.95, 'd': 8.85}, h=2.2, shape='rounded_rect', style='framed',
       light='#e8e8ee', cap_icon=ic, manual_ref='mixer 22 (p.95)', function='Beat FX beat count down / up')
mx('auto_tap', 'AUTO/TAP button', 534.0, 225.01, type='button', dia=7.97, hole_dia=9.4, h=2.5, shape='round', style='round_unlit', label='AUTO', label_lines=['AUTO', '/TAP'],
   manual_ref='mixer 23 (p.95)', function='BPM measurement: auto or tap')
mx('tap', 'TAP button', 551.51, 222.01, type='button', dia=17.5, hole_dia=19.0, h=3.0, shape='round', style='round_lit_ring', light='#46c30a', cap_text='TAP',
   manual_ref='mixer 24 (p.95)', function='tap the BPM')
mx('fx_quantize', 'FX QUANTIZE button', 569.0, 225.01, type='button', dia=5.83, hole_dia=7.79, h=2.5, shape='round', style='round_unlit_led_dot', light='#ff3b3b',
   led_dot={'dia': 2.6, 'color': '#ff3b3b'}, label='FX QUANTIZE', label_lines=['FX QUAN-', 'TIZE'], manual_ref='mixer 25 (p.95)', function='quantize Beat FX')
for band, x in [('LOW', 534.5), ('MID', 551.59), ('HI', 568.5)]:
    mx('fx_freq_' + band.lower(), f'FX FREQUENCY {band} button', x, 251.01, type='button', w=9.5, d=6.49, hole={'w': 12.4, 'd': 9.4}, h=2.2, shape='rounded_rect', style='framed',
       light='#1a8cff', cap_text=band, manual_ref='mixer 26 (p.96)', function=f'apply Beat FX to the {band} band')
mx('beat_fx_select', 'BEAT FX selector', 551.62, 276.0, type='rotary_switch', dia=14.5, skirt_dia=18.06, h=17.0, shape='round', style='selector_pointer',
   positions=['DELAY', 'ECHO', 'PING PONG', 'SPIRAL', 'REVERB', 'TRANS', 'FILTER', 'FLANGER', 'PHASER', 'PITCH', 'SLIP ROLL', 'ROLL', 'VINYL BRAKE', 'HELIX'],
   manual_ref='mixer 27 (p.96)', function='choose one of 14 Beat FX', cf=conf(h='drw', th=1.0))
mx('fx_channel_select', 'BEAT FX channel selector', 551.74, 306.0, type='rotary_switch', dia=14.0, skirt_dia=17.31, h=17.0, shape='round', style='selector_pointer',
   positions=['CROSS FADER A', 'CROSS FADER B', 'MIC 1', 'MIC 2', 'MIC 1/2', 'AUX', '1', '2', '3', '4', 'MASTER'], manual_ref='mixer 28 (p.96)',
   function='channel the Beat FX applies to', cf=conf(h='drw', th=1.0))
mx('fx_time', 'BEAT FX TIME knob', 551.5, 338.0, dia=13.5, skirt_dia=16.0, h=17.0, shape='round', style='knob_knurled_no_pointer', label='TIME', manual_ref='mixer 29 (p.96)',
   function='Beat FX time', cf=conf(h='drw', th=1.0))
mx('fx_level_depth', 'BEAT FX LEVEL/DEPTH knob', 551.64, 372.99, dia=13.0, skirt_dia=16.0, h=17.0, **KN, label='LEVEL / DEPTH', scale={'dots': 11}, side_labels=['MIN', 'MAX'],
   manual_ref='mixer 30 (p.96)', function='Beat FX level / depth', cf=conf(h='drw', th=1.0))
mx('fx_on_off', 'BEAT FX ON/OFF button', 551.5, 412.0, type='button', dia=18.3, hole_dia=24.0, h=3.5, shape='round', style='round_lit_metal_bezel', light='#5a9ef8',
   bezel_dia=22.57, label='ON/OFF', manual_ref='mixer 31 (p.96)', function='Beat FX on / off (flashes while on)', cf=conf(h='est', th=1.5))

# multi-line labels and boxed sublabels become prints (the engine prints one line above and one below)
EXTRA_PR = []
BOXES = {'loop_in': (25.02, 116.76, 19.12, 4.5), 'loop_out': (50.5, 116.76, 22.49, 4.5), 'pad_mode_hot_cue': (102.0, 358.0, 12.71, 3.6)}
for c in C:
    if c.get('label_lines'):
        L = c.pop('label_lines'); c.pop('label', None); top = c['y'] - (c.get('skirt_dia') or c.get('hole_dia') or c.get('dia') or c.get('d', 8)) / 2 - (c.get('label_gap_mm') or 2.2)
        EXTRA_PR.append({'id': c['id'] + '.label', 'kind': 'printed_text', 'rect': [round(c['x'] - 14, 2), round(top - 3.0 * len(L), 2), round(c['x'] + 14, 2), round(top, 2)],
                         'text': L, 'text_size': 2.0, 'color': '#e6e7ea', 'c': 'photo', 'src': ZT, 'note': 'two-line legend above ' + c['id']})
    if c.pop('sublabel_boxed', False):
        key = c['id'].split('.', 1)[1]; t = c.pop('sublabel', None)
        if key in BOXES and t:
            bx_, by_, bw_, bd_ = BOXES[key]; ox_ = DX if c['id'].startswith('deck_right') else 0
            EXTRA_PR.append({'id': c['id'] + '.sublabel_box', 'kind': 'printed_box', 'rect': [round(bx_ + ox_ - bw_ / 2, 2), round(by_ - bd_ / 2, 2), round(bx_ + ox_ + bw_ / 2, 2), round(by_ + bd_ / 2, 2)],
                             'color': '#cfd0d3', 'text': t, 'text_color': '#111112', 'text_size': 1.8, 'r': 0.6, 'c': 'drw', 'src': M29})
for c in C:
    if c['type'] == 'button' and c.get('hole_dia') and c.get('dia'):
        g = round((c['hole_dia'] - c['dia']) / 2 + 2.0, 2); c['label_gap_mm'] = g; c['sublabel_gap_mm'] = g
    elif c['type'] in ('button', 'performance_pad') and isinstance(c.get('hole'), dict) and c.get('d'):
        g = round((c['hole']['d'] - c['d']) / 2 + 2.0, 2); c['label_gap_mm'] = g; c['sublabel_gap_mm'] = g
    if isinstance(c.get('side_label'), list) and c['side_label'][0] is None:   # one legend on the right only
        c['side_label_right'] = c.pop('side_label')[1]
C[:] = [{k: v for k, v in c.items() if v is not None} for c in C]

# ------------------------------------------------------------------ printed layer (our own redraw: text, lines, frames; brand marks left blank)
LC, DIM, GRID = '#e6e7ea', '#a9aaae', '#7a7b7f'
def tx(id, rect, text, size=None, col=LC, src=ZT, c='photo', **kw):
    p = {'id': id, 'kind': 'printed_text', 'rect': [round(v, 2) for v in rect], 'text': text, 'color': col, 'c': c, 'src': src}
    if size: p['text_size'] = size
    p.update(kw); return p
def ln(id, rect, col=GRID, src=ZT, c='photo'): return {'id': id, 'kind': 'printed_line', 'rect': [round(v, 2) for v in rect], 'color': col, 'c': c, 'src': src}
def fr(id, rect, col=GRID, r=1.0, src=M29, c='drw', **kw):
    p = {'id': id, 'kind': 'printed_frame', 'rect': [round(v, 2) for v in rect], 'color': col, 'r': r, 'line_mm': 0.35, 'c': c, 'src': src}; p.update(kw); return p
def bx(id, rect, text, col='#d0d1d4', tcol='#111112', src=ZT, c='photo', size=None):
    p = {'id': id, 'kind': 'printed_box', 'rect': [round(v, 2) for v in rect], 'color': col, 'text': text, 'text_color': tcol, 'r': 0.6, 'c': c, 'src': src}
    if size: p['text_size'] = size
    return p
def band(id, rect, text):  # dark dotted header band with a white title (AUX, HEADPHONES, BEAT FX)
    return [{'id': id + '_band', 'kind': 'printed_pattern', 'rect': rect, 'color': '#3a3a3d', 'step_mm': 0.7, 'dot_mm': 0.35, 'c': 'drw', 'src': M29},
            tx(id + '_text', [rect[0], rect[1] + 0.6, rect[2], rect[3] - 0.6], text, 2.4)]
PR = list(EXTRA_PR)
# ---- plates (seams) and front edge band
PR += [{'id': 'top.front_band', 'kind': 'printed_pattern', 'rect': [3.0, 437.6, 875.0, 442.5], 'color': '#3c3c3e', 'step_mm': 0.6, 'dot_mm': 0.3, 'c': 'drw', 'src': M29,
        'note': 'the 5.4 mm front lip seen from above (textured grey in the render)'}]
# ---- MIC strip
PR += [tx('mic.section_text', [140, 7.3, 152, 11.3], 'MIC', 2.6), ln('mic.section_line_l', [76.0, 9.2, 139.0, 9.55], LC), ln('mic.section_line_r', [153.0, 9.2, 282.4, 9.55], LC),
       {'id': 'mic.power_icon', 'kind': 'printed_icon', 'icon': 'power', 'rect': [37.2, 3.0, 40.8, 6.6], 'color': LC, 'c': 'photo', 'src': ZT, 'note': 'legend for the power switch on the rear face behind it'}]
for n, y in [(1, 29.0), (2, 63.5)]:
    PR += [tx(f'mic.off_{n}', [76.5, y - 13.9, 84.5, y - 11.1], 'OFF', 1.9), tx(f'mic.on_{n}', [88.0, y - 13.9, 95.0, y - 11.1], 'ON', 1.9),
           *[{'id': f'mic.switch_dot_{n}_{k}', 'kind': 'printed_fill', 'rect': [xd - 0.4, y - 10.4, xd + 0.4, y - 9.6], 'r': 0.4, 'color': LC, 'c': 'photo', 'src': ZT} for k, xd in enumerate([85.0, 89.0])],
           tx(f'mic.number_{n}', [102, y - 4.0, 112, y + 4.0], str(n), 6.0), tx(f'mic.clip_{n}', [117.0, y - 4.9, 126.0, y - 2.2], 'CLIP', 1.8, '#f03c40'),
           tx(f'mic.signal_{n}', [117.0, y + 2.3, 127.0, y + 5.0], 'SIGNAL', 1.7, '#b9fb31'),
           ln(f'mic.clip_tick_{n}', [114.0, y - 3.7, 116.6, y - 3.4], '#f03c40'), ln(f'mic.signal_tick_{n}', [114.0, y + 3.5, 116.6, y + 3.8], '#b9fb31'),
           ln(f'mic.level_eq_line_{n}', [149.5, y - 0.15, 161.5, y + 0.15]), ln(f'mic.eq_line_a_{n}', [180.5, y - 0.15, 191.5, y + 0.15]), ln(f'mic.eq_line_b_{n}', [210.5, y - 0.15, 221.5, y + 0.15]),
           tx(f'mic.eq_text_{n}', [196, y - 19.6, 206, y - 16.4], 'EQ', 2.2), ln(f'mic.eq_bracket_{n}', [171.0, y - 18.2, 194.0, y - 17.85], LC),
           ln(f'mic.eq_bracket_r_{n}', [208.0, y - 18.2, 231.0, y - 17.85], LC), ln(f'mic.eq_bracket_tl_{n}', [171.0, y - 18.2, 171.35, y - 16.2], LC),
           ln(f'mic.eq_bracket_tr_{n}', [230.65, y - 18.2, 231.0, y - 16.2], LC)]
PR += [fr('mic.fbr_frame', [249.7, 11.7, 282.3, 75.4], '#9a9b9f', 1.0), tx('mic.fbr_title', [252, 14.5, 280, 21.5], ['FEEDBACK', 'REDUCER'], 2.0),
       tx('mic.fbr_light', [252.5, 26.6, 263.0, 29.4], 'LIGHT', 1.8), tx('mic.fbr_heavy', [267.5, 26.6, 279.5, 29.4], 'HEAVY', 1.8),
       *[{'id': f'mic.fbr_dot_{k}', 'kind': 'printed_fill', 'rect': [xd - 0.4, 31.0, xd + 0.4, 31.8], 'r': 0.4, 'color': LC, 'c': 'photo', 'src': ZT} for k, xd in enumerate([264.0, 268.0])],
       {'id': 'brand.mic_logo', 'kind': 'brand_mark', 'rect': [8.0, 40.0, 69.0, 48.5], 'note': 'maker logo on the MIC strip: not drawn', 'c': 'photo', 'src': ZT}]
# ---- MASTER / USB strip
PR += [tx('master.section_text', [640, 6.3, 662, 10.3], 'MASTER', 2.6), ln('master.section_line_l', [596.0, 8.2, 638.5, 8.55], LC), ln('master.section_line_r', [663.5, 8.2, 718.0, 8.55], LC),
       {'id': 'master.computer_icon', 'kind': 'printed_icon', 'rect': [612.5, 1.2, 617.5, 5.0], 'color': LC, 'r': 0.3, 'c': 'photo', 'src': ZT, 'note': 'computer icon (USB-B / PC master)'},
       tx('master.meter_db', [627, 30.4, 633, 33.6], 'dB', 1.6), tx('master.meter_l', [628, 24.6, 633, 27.4], 'L', 1.6), tx('master.meter_r', [628, 36.6, 633, 39.4], 'R', 1.6),
       *[tx(f'master.meter_db_{i}', [x - 3.2, 30.4, x + 3.2, 33.6], t, 1.6) for i, (t, x) in enumerate(zip(['-24', '-15', '-9', '-6', '-3', '0', '3', '6', '9', '12', '15'], [637 + 7 * k for k in range(11)]))],
       tx('master.meter_clip', [710, 30.4, 718, 33.6], 'CLIP', 1.6, '#f03c40'),
       tx('master.eq_text', [667, 43.6, 677, 47.0], 'EQ', 2.2), ln('master.eq_bracket_l', [642.0, 45.2, 665.0, 45.55], LC), ln('master.eq_bracket_r', [679.0, 45.2, 702.0, 45.55], LC),
       ln('master.eq_bracket_tl', [642.0, 45.2, 642.35, 47.4], LC), ln('master.eq_bracket_tr', [701.65, 45.2, 702.0, 47.4], LC),
       ln('master.booth_line_l', [724.05, 12.2, 724.4, 76.05], '#6a6b6f', M29, 'drw'), ln('master.booth_line_r', [749.6, 12.2, 749.95, 76.05], '#6a6b6f', M29, 'drw'),
       *[tx(f'usb.vbus_{k + 1}', [x - 6, 21.4, x + 6, 24.4], '5V ⎓ 1A', 1.6) for k, x in enumerate([777.01, 820.51])],
       ln('usb.rec_line_h', [819.6 + 12.0, 35.0, 850.0, 35.35], LC), ln('usb.rec_line_v', [855.35, 46.5, 855.7, 57.5], LC),
       bx('usb.wake_up_box', [849.3, 41.6, 861.7, 44.7], 'WAKE UP', size=1.7),
       tx('usb.formats', [836, 74.0, 874, 77.4], 'MP3/AAC/WAV/AIFF', 1.8, LC, slant=True),
       {'id': 'brand.partner_logos', 'kind': 'brand_mark', 'rect': [794.0, 4.5, 869.0, 13.0], 'note': 'software partner logos: not drawn', 'c': 'photo', 'src': ZT}]
# ---- decks
for n, ox in [(1, 0), (2, DX)]:
    s = 'deck_left' if n == 1 else 'deck_right'
    PR += [ln(f'{s}.loop_line_a', [34.8 + ox, 102.85, 40.8 + ox, 103.15], LC), ln(f'{s}.loop_line_b', [60.3 + ox, 102.85, 74.5 + ox, 103.15], LC),
           ln(f'{s}.loop_line_c', [87.5 + ox, 102.85, 100.0 + ox, 103.15], LC), tx(f'{s}.loop_text', [101.0 + ox, 101.4, 111.0 + ox, 104.6], 'LOOP', 2.0, align='left'),
           tx(f'{s}.cue_loop_text', [138.0 + ox, 101.4, 160.0 + ox, 104.6], 'CUE/LOOP', 2.2, align='right'), ln(f'{s}.call_line_a', [161.0 + ox, 102.85, 173.5 + ox, 103.15], LC),
           ln(f'{s}.call_line_b', [182.4 + ox, 102.85, 194.6 + ox, 103.15], LC), ln(f'{s}.call_line_c', [203.5 + ox, 102.85, 215.5 + ox, 103.15], LC),
           ln(f'{s}.call_line_d', [229.5 + ox, 102.85, 238.5 + ox, 103.15], LC), tx(f'{s}.call_text', [180 + ox, 93.4, 197 + ox, 96.8], 'CALL', 2.2),
           bx(f'{s}.loop_box', [182.9 + ox, 108.1, 194.15 + ox, 112.6], 'LOOP', size=1.8),
           tx(f'{s}.beat_text', [33.0 + ox, 129.0, 62.0 + ox, 132.0], '• 4 / ▬ 8BEAT', 1.9, align='left'), bx(f'{s}.loop_cutter_box', [38.13 + ox, 133.18, 62.87 + ox, 137.68], 'LOOP CUTTER', size=1.8),
           ln(f'{s}.loop_cutter_line', [30.5 + ox, 133.0, 36.0 + ox, 133.3], LC),
           tx(f'{s}.vsa_l', [268.0 + ox, 112.0, 272.0 + ox, 115.0], '⌐', 1.8), tx(f'{s}.vsa_r', [283.0 + ox, 112.0, 287.0 + ox, 115.0], '¬', 1.8),
           fr(f'{s}.track_search_frame', [21.4 + ox, 296.4, 54.6 + ox, 313.6], '#77787c', 8.6), fr(f'{s}.search_frame', [21.4 + ox, 320.4, 54.6 + ox, 337.6], '#77787c', 8.6),
           tx(f'{s}.track_search_text', [24 + ox, 291.2, 52 + ox, 294.4], 'TRACK SEARCH', 2.0), tx(f'{s}.search_text', [28 + ox, 315.2, 48 + ox, 318.4], 'SEARCH', 2.0),
           fr(f'{s}.beat_sync_frame', [261.5 + ox, 194.5, 293.5 + ox, 210.5], '#b9babd', 8.0, src=M29), tx(f'{s}.beat_sync_text', [264 + ox, 189.0, 291 + ox, 192.4], 'BEAT SYNC', 2.2),
           ln(f'{s}.inst_doubles_v', [264.5 + ox, 210.5, 264.85 + ox, 215.6], LC), ln(f'{s}.inst_doubles_h', [264.5 + ox, 215.25, 267.5 + ox, 215.6], LC),
           tx(f'{s}.inst_doubles_text', [268 + ox, 213.9, 292 + ox, 217.0], 'INST. DOUBLES', 1.8, align='left'),
           tx(f'{s}.rev_text', [81 + ox, 326.0, 90 + ox, 329.4], 'REV', 1.9), tx(f'{s}.rev_sign', [81 + ox, 322.6, 90 + ox, 325.6], '–', 1.9),
           tx(f'{s}.fwd_text', [210 + ox, 326.0, 220 + ox, 329.4], 'FWD', 1.9), tx(f'{s}.fwd_sign', [210 + ox, 322.6, 220 + ox, 325.6], '+', 1.9),
           {'id': f'{s}.rev_arc', 'kind': 'printed_arc', 'centre': [150.0 + ox, 226.01], 'r': 112.0, 'from_deg': 112, 'to_deg': 126, 'color': '#cfcfd2', 'line_mm': 0.4, 'c': 'photo', 'src': ZT},
           {'id': f'{s}.fwd_arc', 'kind': 'printed_arc', 'centre': [150.0 + ox, 226.01], 'r': 112.0, 'from_deg': 54, 'to_deg': 68, 'color': '#cfcfd2', 'line_mm': 0.4, 'c': 'photo', 'src': ZT},
           {'id': f'{s}.jog_recess', 'kind': 'recess_ring', 'centre': [150.0 + ox, 226.01], 'r0': 102.9, 'r1': 109.05, 'color': '#0b0b0c', 'c': 'drw', 'src': M29},
           ln(f'{s}.pad_mode_line_l', [88.5 + ox, 342.15, 141.0 + ox, 342.5], LC), ln(f'{s}.pad_mode_line_r', [159.0 + ox, 342.15, 211.0 + ox, 342.5], LC),
           tx(f'{s}.pad_mode_text', [141.0 + ox, 340.6, 159.0 + ox, 344.0], 'PAD MODE', 2.0),
           ln(f'{s}.hot_cue_line_l', [88.5 + ox, 429.6, 133.0 + ox, 429.95], LC), ln(f'{s}.hot_cue_line_r', [168.0 + ox, 429.6, 211.0 + ox, 429.95], LC),
           ln(f'{s}.hot_cue_tick_l', [88.5 + ox, 427.6, 88.85 + ox, 429.95], LC), ln(f'{s}.hot_cue_tick_r', [210.65 + ox, 427.6, 211.0 + ox, 429.95], LC),
           tx(f'{s}.hot_cue_text', [134.0 + ox, 428.2, 151.0 + ox, 431.4], 'HOT CUE', 2.0), bx(f'{s}.delete_box', [151.5 + ox, 427.95, 166.5 + ox, 431.65], 'DELETE', size=1.8),
           tx(f'{s}.tempo_minus', [256.6 + ox, 311.4, 260.2 + ox, 314.6], '–', 1.9), tx(f'{s}.tempo_zero', [256.6 + ox, 361.4, 260.2 + ox, 364.6], '0', 1.9),
           tx(f'{s}.tempo_plus', [256.6 + ox, 411.4, 260.2 + ox, 414.6], '+', 1.9),
           {'id': f'{s}.tempo_dots', 'kind': 'printed_pattern', 'rect': [257.9 + ox, 316.0, 258.9 + ox, 410.0], 'color': '#9a9b9f', 'step_mm': 2.0, 'dot_mm': 0.35, 'c': 'photo', 'src': ZT},
           tx(f'{s}.tempo_text', [264 + ox, 419.6, 284 + ox, 423.2], 'TEMPO', 2.1)]
# ---- mixer
PR += [*band('mixer.aux_header', [300.95, 144.55, 351.05, 150.65], 'AUX'), *band('mixer.hp_header', [300.95, 313.71, 351.05, 319.81], 'HEADPHONES'),
       *band('mixer.beat_fx_header', [527.0, 144.55, 577.05, 150.65], 'BEAT FX'), tx('mixer.x_pad_text', [540, 153.2, 566, 156.6], 'X-PAD', 2.0),
       fr('mixer.x_pad_frame', [528.2, 158.9, 578.2, 188.1], '#a9aaae', 1.6), tx('mixer.aux_off', [309.5, 166.8, 317.5, 169.6], 'OFF', 1.8),
       tx('mixer.aux_line', [321.0, 163.4, 331.0, 166.2], 'LINE', 1.8), tx('mixer.aux_portable', [329.5, 166.8, 345.5, 169.6], 'PORTABLE', 1.8),
       {'id': 'mixer.scfx_box', 'kind': 'printed_pattern', 'rect': [300.95, 232.45, 351.25, 305.85], 'color': '#2c2c2f', 'step_mm': 0.7, 'dot_mm': 0.35, 'c': 'drw', 'src': M29},
       tx('mixer.scfx_text', [302, 249.4, 350, 253.2], 'SOUND COLOR FX', 2.4),
       ln('mixer.section_div_l', [352.62, 144.6, 352.97, 427.3], '#505155', M29, 'drw'), ln('mixer.section_div_r', [525.02, 144.6, 525.37, 427.3], '#505155', M29, 'drw'),
       *[ln(f'mixer.strip_div_{k}', [x - 0.35, 114.6, x + 0.35, 300.0], '#d0d1d4', M29, 'drw') for k, x in enumerate([396.0, 439.0, 482.0])],
       *[ln(f'mixer.strip_div_low_{k}', [x - 0.35, 355.0, x + 0.35, 388.0], '#d0d1d4', M29, 'drw') for k, x in enumerate([396.0, 439.0, 482.0])],
       tx('mixer.xf_assign_text', [415, 390.4, 463, 393.6], 'CROSSFADER ASSIGN', 2.0), ln('mixer.xf_assign_line_l', [362.0, 391.85, 414.0, 392.2], LC),
       ln('mixer.xf_assign_line_r', [464.0, 391.85, 516.0, 392.2], LC), ln('mixer.xf_assign_tick_l', [362.0, 389.0, 362.35, 392.2], LC), ln('mixer.xf_assign_tick_r', [515.65, 389.0, 516.0, 392.2], LC),
       tx('mixer.xf_a', [395, 415.8, 403, 419.4], '‹A', 2.4), tx('mixer.xf_b', [475, 415.8, 483, 419.4], 'B›', 2.4),
       {'id': 'mixer.xf_ticks', 'kind': 'printed_lines', 'x': [417.0 + 4.4 * k for k in range(11)], 'y': [410.4, 424.6], 'line_mm': 0.35, 'color': '#c9c9cc', 'c': 'drw', 'src': M29},
       tx('mixer.beat_text', [544, 200.8, 559, 204.3], 'BEAT', 2.0), tx('mixer.fx_freq_text', [535, 242.4, 568, 245.6], 'FX FREQUENCY', 2.0),
       {'id': 'brand.model_name', 'kind': 'brand_mark', 'rect': [303.0, 408.0, 349.0, 425.0], 'note': 'product line and model name print: not drawn', 'c': 'photo', 'src': ZT}]
for ch, x in CHX.items():
    PR += [tx(f'mixer.ch{ch}_number', [x - 5, 286.6, x + 5, 294.8], str(ch), 6.0),
           {'id': f'mixer.color_box_{ch}', 'kind': 'printed_pattern', 'rect': [x - 20.03, 232.44, x + 20.03, 268.05], 'color': '#2c2c2f', 'step_mm': 0.7, 'dot_mm': 0.35, 'c': 'drw', 'src': M29},
           tx(f'mixer.eq_iso_{ch}', [x + 10.0, 183.6, x + 20.0, 192.4], ['EQ/', 'ISO'], 2.0), ln(f'mixer.eq_bracket_{ch}', [x + 9.2, 159.0, x + 9.55, 217.0], LC),
           tx(f'mixer.xf_assign_{ch}_text', [x - 9, 371.4, x + 9, 374.6], 'A THRU B', 1.8),
           *[{'id': f'mixer.xf_assign_{ch}_dot_{k}', 'kind': 'printed_fill', 'rect': [x + dx - 0.35, 375.0, x + dx + 0.35, 375.7], 'r': 0.35, 'color': LC, 'c': 'photo', 'src': ZT} for k, dx in enumerate([-3.0, -1.0, 1.0, 3.0])],
           {'id': f'mixer.fader_{ch}_lines', 'kind': 'printed_lines', 'rect': [x - 13.95, 305.52, x + 13.95, 349.52], 'y_list': [round(305.52 + 4.4 * i, 2) for i in range(11)],
            'line_mm': 0.3, 'color': '#c9c9cc', 'c': 'drw', 'src': M29, 'note': 'scale lines 10..0, 44.0 mm'},
           *[tx(f'mixer.meter_db_{ch}_{i}', [x - 25.6, 155.51 + 6.5 * i - 1.2, x - 20.9, 155.51 + 6.5 * i + 1.2], t, 1.5, DIM)
             for i, t in enumerate(['15', '12', '9', '6', '3', '0', '-3', '-6', '-9', '-15', '-24'])]]
for k, xc in enumerate([396.0, 439.0, 482.0]):
    PR += [tx(f'mixer.fader_numbers_{k}_{i}', [xc - 2.4, 305.52 + 4.4 * i - 1.2, xc + 2.4, 305.52 + 4.4 * i + 1.2], str(10 - i), 1.7) for i in range(11)]
for i, (t, xr, yy, al) in enumerate([('FILTER', 549.0, 263.0, 'right'), ('TRANS', 544.0, 265.8, 'right'), ('REVERB', 541.4, 268.6, 'right'), ('SPIRAL', 540.4, 271.4, 'right'),
                                     ('PING PONG', 540.4, 274.4, 'right'), ('ECHO', 541.4, 277.4, 'right'), ('DELAY', 543.4, 280.4, 'right'), ('FLANGER', 553.6, 263.0, 'left'),
                                     ('PHASER', 558.6, 265.8, 'left'), ('PITCH', 561.4, 268.6, 'left'), ('SLIP ROLL', 562.6, 271.4, 'left'), ('ROLL', 563.0, 274.4, 'left'),
                                     ('VINYL BRAKE', 561.8, 277.4, 'left'), ('HELIX', 559.8, 280.4, 'left')]):
    PR.append(tx(f'mixer.beat_fx_name_{i}', [xr - 16, yy - 1.2, xr, yy + 1.2] if al == 'right' else [xr, yy - 1.2, xr + 16, yy + 1.2], t, 1.6, align=al,
                 note='BEAT FX selector names read off the maker top render'))
for i, (t, xc, yy) in enumerate([('MIC 1/2', 545.0, 294.0), ('MIC 2', 539.0, 296.8), ('MIC 1', 537.4, 299.6), ('CROSS', 533.8, 302.4), ('FADER', 533.8, 305.0), ('B', 540.4, 302.6),
                                  ('A', 540.0, 305.6), ('AUX', 556.6, 293.6), ('3', 560.0, 296.8), ('1', 562.6, 300.4), ('2', 563.6, 303.4), ('4', 563.4, 306.6), ('MASTER', 563.6, 310.0)]):
    PR.append(tx(f'mixer.fx_ch_name_{i}', [xc - 5, yy - 1.2, xc + 5, yy + 1.2], t, 1.6, note='FX channel selector names read off the maker top render'))
WELLS = [{'id': f'{s}.tempo_well', 'rect': [261.65 + ox, 301.4, 286.35 + ox, 424.6], 'r': 3.0, 'c': 'drw', 'src': M29} for s, ox in [('deck_left', 0), ('deck_right', DX)]]
WELLS += [{'id': f'usb.port_{k + 1}_well', 'rect': [x - 10.55, 26.2, x + 10.55, 43.81], 'r': 2.0, 'c': 'drw', 'src': M29} for k, x in enumerate([777.01, 820.51])]
WELLS += [{'id': f'{c["id"]}_frame', 'rect': [round(c['x'] - c['frame']['w'] / 2, 2), round(c['y'] - c['frame']['d'] / 2, 2), round(c['x'] + c['frame']['w'] / 2, 2),
                                                  round(c['y'] + c['frame']['d'] / 2, 2)], 'r': 2.0, 'c': 'drw', 'src': M29} for c in C if c['type'] == 'switch' and c.get('frame')]

# knob end legends: printed below-left and below-right of the knob (7 and 5 o'clock), as on the unit
for c in C:
    sl = c.get('side_labels')
    if c['type'] == 'knob' and isinstance(sl, list) and len(sl) == 2:
        rs = (c.get('skirt_dia') or c['dia']) / 2
        for k, (t, sx) in enumerate(zip(sl, (-1, 1))):
            cx, cy = c['x'] + sx * 0.95 * rs, c['y'] + rs + 2.6
            PR.append({'id': f"{c['id']}.end_label_{k + 1}", 'kind': 'printed_text', 'rect': [round(cx - 6, 2), round(cy - 1.4, 2), round(cx + 6, 2), round(cy + 1.4, 2)],
                       'text': t, 'text_size': 1.8, 'color': LC, 'c': 'photo', 'src': ZT, 'note': f"scale end legend of {c['id']}"})
        c['scale_end_labels'] = c.pop('side_labels')

# ------------------------------------------------------------------ faces
def rear(id, name, xr, z, **kw):
    c = {'id': 'rear.' + id, 'name': name, 'type': kw.pop('type', 'socket'), 'x': round(W - xr, 2), 'x_rear_view': xr, 'z': z}
    c.update(kw); c['surface'] = 'rear'; c.setdefault('conf', {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.6, 'size': 0.6}}); c['src'] = M23
    c['in_bay'] = z < 57; return c
RC = [rear('power', 'Power switch', 839.0, 70.8, type='button', w=15.8, hgt=11.0, d=11.0, protrude=4.0, style='rubber', label='power icon', manual_ref='power 1 (p.29)',
           function='power on / off', notes='stands 4 mm out of the slab rear face (top view, x 31.1..46.9)'),
      rear('kensington', 'Kensington security slot', 104.0, 36.4, w=3.0, hgt=7.0, style='kensington', manual_ref='rear 2 (p.23)'),
      rear('link_extension', 'LINK EXTENSION (RJ45, 100BASE-TX)', 134.0, 25.3, w=15.75, hgt=13.35, style='rj45', label='EXTENSION', manual_ref='rear 3 (p.23)'),
      rear('link_ch4', 'LINK CH4 (RJ45, PRO DJ LINK)', 164.0, 25.3, w=15.75, hgt=13.35, style='rj45', label='CH 4', manual_ref='rear 4 (p.23)'),
      rear('link_ch3', 'LINK CH3 (RJ45, PRO DJ LINK)', 194.0, 25.3, w=15.75, hgt=13.35, style='rj45', label='CH 3', manual_ref='rear 4 (p.23)'),
      rear('usb_b', 'USB port (USB-B, to PC / Mac)', 259.0, 24.3, w=14.0, hgt=13.0, opening={'w': 8.45, 'hgt': 7.78}, style='usb_b', label='USB', manual_ref='rear 5 (p.23)'),
      rear('booth_r', 'BOOTH R (1/4 in TRS, balanced)', 313.0, 19.1, dia=13.6, style='jack_6_35', label='R', manual_ref='rear 6 (p.23)'),
      rear('booth_l', 'BOOTH L (1/4 in TRS, balanced)', 332.0, 19.1, dia=13.6, style='jack_6_35', label='L', manual_ref='rear 6 (p.23)'),
      rear('master1_r', 'MASTER 1 R (XLR, balanced)', 360.0, 25.1, dia=22.0, style='xlr_male', label='R', manual_ref='rear 7 (p.23)'),
      rear('master1_l', 'MASTER 1 L (XLR, balanced)', 386.0, 25.1, dia=22.0, style='xlr_male', label='L', manual_ref='rear 7 (p.23)'),
      rear('master2_l', 'MASTER 2 L (RCA)', 414.0, 33.1, dia=10.2, style='rca_white', label='L', manual_ref='rear 8 (p.23)'),
      rear('master2_r', 'MASTER 2 R (RCA)', 414.0, 19.1, dia=10.2, style='rca_red', label='R', manual_ref='rear 8 (p.23)'),
      rear('send_r', 'SEND R (1/4 in TS, unbalanced)', 434.0, 19.1, dia=13.6, style='jack_6_35', label='R', manual_ref='rear 9 (p.23)'),
      rear('send_l', 'SEND L (1/4 in TS, unbalanced)', 453.0, 19.1, dia=13.6, style='jack_6_35', label='L', manual_ref='rear 9 (p.23)'),
      rear('signal_gnd', 'SIGNAL GND terminal', 483.0, 35.1, dia=9.0, protrude=6.0, style='ground', manual_ref='rear 10 (p.23)'),
      *[rear(f'{nm}_{s}', f'{lab} {s.upper()} (RCA)', xr, z, dia=11.0, style='rca_white' if s == 'l' else 'rca_red', manual_ref=ref)
        for nm, lab, xr, ref in [('ch4_phono', 'CH4 PHONO', 513.0, 'rear 11 (p.23)'), ('ch4_line', 'CH4 LINE', 527.0, 'rear 12 (p.23)'), ('ch3_phono', 'CH3 PHONO', 551.0, 'rear 11 (p.23)'),
                                 ('ch3_line', 'CH3 LINE', 565.0, 'rear 12 (p.23)'), ('aux', 'AUX IN', 589.0, 'rear 13 (p.23)')] for s, z in [('l', 33.1), ('r', 19.1)]],
      rear('mic2', 'MIC 2 (XLR / 1/4 in TRS combo, balanced)', 652.0, 27.6, dia=26.2, style='combo', label='MIC 2', manual_ref='rear 14 (p.23)'),
      rear('mic1', 'MIC 1 (XLR / 1/4 in TRS combo, balanced)', 690.0, 27.6, dia=26.2, style='combo', label='MIC 1', manual_ref='rear 15 (p.23)'),
      rear('ac_in', 'AC IN (IEC C14 inlet)', 764.0, 27.6, w=24.0, hgt=16.0, flange_w=52.0, style='iec', manual_ref='rear 16 (p.23)')]
def rp(text, xr, z, size=1.9, c='drw'): return {'kind': 'printed_text', 'text': text, 'x': round(W - xr, 2), 'x_rear_view': xr, 'z': z, 'size': size, 'c': c, 'src': M23,
                                               'note': 'legend placed from the rear drawing; our own text'}
REAR_PRINTS = [rp('EXTENSION', 134.0, 36.2, 1.6), rp('CH 4', 164.0, 36.2, 1.6), rp('CH 3', 194.0, 36.2, 1.6), rp('LINK', 164.0, 9.6, 1.8), rp('USB', 259.0, 9.6, 1.8),
               rp('BALANCED', 322.5, 44.8, 1.6), rp('R', 313.0, 38.6, 1.5), rp('L', 332.0, 38.6, 1.5), rp('BOOTH', 322.5, 9.6, 1.8), rp('1 GND  2 HOT  3 COLD', 373.0, 46.6, 1.5),
               rp('R', 360.0, 40.0, 1.5), rp('L', 386.0, 40.0, 1.5), rp('MASTER 1', 373.0, 9.6, 1.8), rp('MASTER 2', 414.0, 9.6, 1.8), rp('UNBALANCED', 443.5, 44.8, 1.6),
               rp('SEND', 443.5, 9.6, 1.8), rp('SIGNAL GND', 483.0, 20.0, 1.6), rp('PHONO', 513.0, 42.0, 1.5), rp('LINE', 527.0, 42.0, 1.5), rp('CH 4', 520.0, 9.6, 1.8),
               rp('PHONO', 551.0, 42.0, 1.5), rp('LINE', 565.0, 42.0, 1.5), rp('CH 3', 558.0, 9.6, 1.8), rp('AUX', 589.0, 9.6, 1.8), rp('BALANCED', 652.0, 44.8, 1.6),
               rp('MIC 2', 652.0, 9.6, 1.8), rp('BALANCED', 690.0, 44.8, 1.6), rp('MIC 1', 690.0, 9.6, 1.8), rp('AC IN', 736.0, 24.0, 1.8),
               {'kind': 'recess', 'id': 'rear.connector_bay', 'rect_xz': [85.0, 3.5, 793.0, 57.5], 'depth_mm': T(16.0, 'est', None, 'not visible on any drawing; by eye from the rear photos'),
                'note': 'recessed connector plate under the slab, x_rear 85..793 (unit x 85..793), z 3.5..57.5; the slab rear face above it spans z 57.5..86.7', 'c': 'drw', 'src': M23},
               {'kind': 'screws', 'id': 'rear.plate_screws', 'x_rear_view': [148, 200, 270, 314, 364, 414, 464, 514, 564, 618, 671, 735], 'z': 53.0, 'dia': 8.2, 'c': 'drw', 'src': M23,
                'note': 'cross-head screws along the top of the connector plate'},
               {'kind': 'brand_mark', 'id': 'rear.housing_logo', 'rect_xz': [342.0, 88.0, 532.0, 112.0], 'note': 'maker logo on the rear face of the screen housing: not drawn', 'c': 'drw', 'src': M23}]
FRONT = {'size_mm': [W, TOP], 'controls': [
    {'id': 'front.phones_quarter', 'name': 'PHONES 1/4 in (6.3 mm) stereo jack', 'type': 'socket', 'x': 327.1, 'z': 56.1, 'dia': 11.4, 'style': 'jack_6_35', 'protrude': 0.5,
     'label': 'PHONES', 'surface': 'front', 'manual_ref': 'front 1 (p.23)', 'conf': {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 1.0, 'size': 1.0}}, 'src': M23},
    {'id': 'front.phones_mini', 'name': 'PHONES 3.5 mm stereo mini jack', 'type': 'socket', 'x': 352.6, 'z': 56.1, 'dia': 7.2, 'style': 'jack_3_5', 'protrude': 0.5, 'surface': 'front',
     'manual_ref': 'front 1 (p.23)', 'conf': {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 1.0, 'size': 1.0}}, 'src': M23}],
    'prints': [{'kind': 'printed_text', 'id': 'front.phones_text', 'text': 'PHONES', 'x': 339.8, 'z': 65.0, 'size': 2.4, 'c': 'drw', 'src': M23},
               {'kind': 'printed_line', 'id': 'front.phones_link', 'rect_xz': [334.0, 55.9, 347.8, 56.3], 'c': 'drw', 'src': M23},
               {'kind': 'brand_mark', 'id': 'front.mixer_logo', 'rect_xz': [380.0, 44.0, 560.0, 70.0], 'note': 'large maker logo on the mixer front: not drawn', 'c': 'photo', 'src': ZF}],
    'note': 'Slab front faces z 36.7..82.7 under a 4 mm textured lip (z 82.7..86.7, the 5.4 mm front band in the top view); PHONES jacks on the mixer front at the left. '
            'Under the mixer a lower front facet (x 298..580, z 5..35.5, slanted ends; p.23 front inset) stands a little forward of the lower box under the decks; both are hidden under the slab in the maker 3/4 renders.'}
GP = 'raw/photos-retailer/gear4music_used67T8_1040680.jpg'
LEFT = {'size_mm': [D, TOP], 'controls': [], 'prints': [{'kind': 'brand_mark', 'id': 'left.logo', 'rect_yz': [118, 54, 254, 79],
                                                    'note': 'maker logo on the left end face, y 126..250, z 57..77 back-projected with the solved photo camera: not drawn', 'c': 'photo', 'src': GP}],
        'note': 'no I/O on the left end; plain black slab end with the maker logo, over the lower box and foot'}
RIGHT = {'size_mm': [D, TOP], 'controls': [], 'prints': [{'kind': 'brand_mark', 'id': 'right.logo', 'rect_yz': [118, 54, 254, 79],
                                                     'note': 'maker logo on the right end face, y 121..251, z 57..77 back-projected with the solved 3/4 camera: not drawn', 'c': 'photo', 'src': ZA}], 'note': 'no I/O on the right end'}

# ------------------------------------------------------------------ body
FEET = [{'x': 36.9, 'y': 37.0}, {'x': 841.1, 'y': 37.0}, {'x': 36.9, 'y': 406.0}, {'x': 841.1, 'y': 406.0}]
SCREEN_HOUSING = {'plan': {'x0': HX0, 'x1': HX1, 'y_front': HY_F, 'y_rear_top': HY_RT, 'y_rear_foot': HY_RB, 'front_face_y1': 111.04, 'corner_r': 5.0, 'c': 'drw', 'src': M29},
                  'z': {'rear_top': T(HZ_R, 'drw', M23, 'rear view, scaled by the width; the front inset (scale assumed from the 86.7 mm side height) gives 118.3'),
                        'front': T(round(HZ_F, 2), 'est', M23, 'front inset: the glass window reaches down to the top face; 1.5 mm assumed'),
                        'rear_face_foot': T(59.0, 'drw', M23, 'the slanted rear face runs down to just above the connector plate')},
                  'tilt_deg': T(HT, 'drw', M23, 'from the rear top edge and the front edge; the front inset puts the glass window rear edge at z 112.0 and the key tops at 116.5, which fits'),
                  'prints': [], 'note': 'one tilted block; its top carries the 7-inch screen, the source and browse keys and the browse encoder; drawn by model/extra.js'}
HP = SCREEN_HOUSING['prints']
def hp(id, x, y, text, size=1.8, col=LC, **kw): p = {'id': id, 'kind': 'printed_text', 'x': x, 'y': y, 'text': text, 'size': size, 'color': col, 'c': 'photo', 'src': ZT}; p.update(kw); HP.append(p)
hp('screen.search_text', 385.6, -4.6, '— SEARCH', 2.2); hp('screen.utility_text', 492.4, -4.6, '— UTILITY', 2.2)
hp('screen.time_mode_text', 318.6, 80.8, 'TIME\nMODE', 1.8); hp('screen.auto_cue_text', 336.0, 80.8, '—\nAUTO\nCUE', 1.8); hp('screen.deck_quantize_text', 327.2, 91.2, 'DECK QUANTIZE', 1.8)
hp('screen.back_text', 543.5, 7.6, 'BACK', 1.9); hp('screen.tag_track_text', 559.0, 6.4, 'TAG TRACK\n/ REMOVE', 1.8)
hp('screen.track_filter_text', 542.0, 77.6, '• TRACK FILTER\n— EDIT', 1.8); hp('screen.short_cut_text', 559.0, 77.6, 'SHORT\nCUT', 1.8); hp('screen.load_text', 550.8, 86.4, 'LOAD', 2.2)
body = {
  'published': {'width_mm': T(878.0, 'pub', S20), 'height_mm': T(118.4, 'pub', S20, 'max. external dimensions'), 'depth_mm': T(466.1, 'pub', S20),
                'weight_kg': T(13.0, 'pub', S20), 'also': T('878 x 118.4 x 466.1 mm, 13 kg', 'pub', SPEC),
                'conflicts': ['Height: 118.4 mm published (max.) vs 117.6 mm on the rear drawing scaled by the width (-0.7 %) vs 118.3 mm on the front inset (scale assumed). Not forced: the model uses the drawing.',
                              'Depth: 466.1 mm published vs 491 mm (Home DJ Studio, raw/pages/review_homedjstudio_review.txt) - see raw/NOT-FOUND.md; the drawing gives 466.09 mm.',
                              'Weight: 13.0 kg published vs 18.6 kg shipping weight (Korn retailer page) - different quantities.',
                              'Jog: 206 mm published (spec page) vs "8 inch" (Equipboard, 3p); drawing 205.8 mm.']},
  'measured': {
    'top_face_width_mm': T(878.0, 'drw', M29, 'the top drawing is scaled so the top face width equals the published width (k = 2.688649 mm per pt)'),
    'top_face_depth_mm': T(D, 'drw', M29, 'main top face, rear edge to front edge'),
    'screen_housing_behind_top_mm': T(23.08, 'drw', M29, 'foot of the slanted rear face; the housing top edge is 14.8 mm behind'),
    'overall_depth_mm': T(466.09, 'drw', M29, 'published 466.1 (0.00 %)'),
    'top_face_above_desk_mm': T(TOP, 'drw', M23, 'rear view, same width scale (2.38251 mm per pt)'),
    'slab_mm': {'z0': 36.7, 'z1': TOP, 'chamfer': 1.0, 'c': 'drw', 'src': M23, 'note': 'one thick slab; 1 mm chamfers; a 4 mm textured lip along the front (z 82.7..86.7)'},
    'lower_box_mm': {'x0': 59.8, 'x1': 818.2, 'z0': 2.0, 'z1': 36.7, 'y1': T(395.0, 'est', None, 'front edge under the decks; no underside view'), 'c': 'drw', 'src': M23,
                     'note': 'dark box under the slab between the feet; its rear face is the recessed connector plate'},
    'mixer_front_facet_mm': {'x0': 298.0, 'x1': 580.0, 'z0': 5.1, 'z1': 35.5, 'y_front': T(400.0, 'est', ZA, 'seen in the p.23 front view; hidden under the slab in both maker 3/4 renders, so at least ~34 mm behind the slab front'),
                             'c': 'drw', 'src': M23, 'note': 'front inset p.23: a lower face under the mixer with slanted ends'},
    'rear_bay_mm': {'x0': 85.0, 'x1': 793.0, 'z0': 3.5, 'z1': 57.5, 'ceiling_z': 57.5, 'depth': T(16.0, 'est', None), 'c': 'drw', 'src': M23},
    'screen_housing': SCREEN_HOUSING,
    'heights_above_top_mm': {'jog_top': T(13.6, 'drw', M23), 'standard_knobs': T(17.0, 'drw', M23, '16.7..17.2 in the rear silhouette'),
                             'mic_and_master_level': T(18.2, 'drw', M23), 'vinyl_speed_adjust': T(19.2, 'drw', M23), 'color_knobs': T(21.0, 'drw', M23, '20..22'),
                             'jog_adjust': T(8.0, 'drw', M23, '7..9'), 'buttons': T('2.0..4.0', 'est')},
    'tallest_part_above_desk_mm': T(HZ_R, 'drw', M23, 'screen housing rear top edge'),
    'scale_checks': [
      'Width: top drawing scaled by the published 878.0 mm; its depth then comes out at 466.09 mm vs published 466.1 (0.00 %).',
      'Jog: 205.8 mm on the drawing vs "Jog Wheel 206 mm" on the maker spec page (-0.1 %).',
      'Height: rear drawing scaled by the same width (2.38251 mm per pt) is 117.6 mm tall vs published 118.4 (-0.7 %); conflict recorded, not forced.',
      'Maker top render (zZounds 4546 x 2417): 5.1777 px per mm from the width and 5.1777 from the depth (466.1 mm = 2413 px); the main rear edge falls at 23.0 mm (drawing 23.08).']},
  'silhouette_top': {'shape': 'rounded rectangle with the screen housing standing out behind the middle of the rear edge', 'corner_radius_mm': T(3.0, 'drw', M29),
                     'outline_mm': [[0, 0], [HX0, 0], [HX0, HY_RB], [HX1, HY_RB], [HX1, 0], [W, 0], [W, D], [0, D]],
                     'extras': 'power switch stands 4 mm out of the rear face at x 31.1..46.9; front notches at the deck / mixer seams (x 296.9..298.1, 579.9..581.1)'},
  'modules': [
    {'id': 'mic', 'rect': [1.0, 1.01, 296.96, 80.97], 'color': '#040405', 'note': 'gloss black MIC strip (render #040404)'},
    {'id': 'master_usb', 'rect': [581.3, 1.31, 876.7, 80.71], 'color': '#040405', 'note': 'gloss black MASTER / USB strip'},
    {'id': 'deck_left', 'rect': [1.03, 82.04, 296.97, 436.37], 'color': '#19191a', 'note': 'brushed dark grey deck plate (render #181818..#2d2d2d)'},
    {'id': 'mixer', 'rect': [298.8, 111.8, 579.2, 435.6], 'color': '#0c0c0d', 'note': 'near-black mixer plate (render #0f0f0f..#131313)'},
    {'id': 'deck_right', 'rect': [579.03, 82.04, 874.97, 436.37], 'color': '#19191a', 'note': 'the right deck is the left deck moved 578.0 mm right, not mirrored'},
    {'id': 'screen', 'rect': [HX0, HY_RB, HX1, 111.04], 'note': 'tilted screen housing; drawn by model/extra.js'}],
  'seams': [{'x': 297.5, 'y0': 81.0, 'y1': 443.0, 'width_mm': 1.0, 'c': 'drw', 'src': M29, 'note': 'deck / mixer joint'},
            {'x': 580.5, 'y0': 81.0, 'y1': 443.0, 'width_mm': 1.0, 'c': 'drw', 'src': M29},
            {'y': 81.5, 'x0': 1.0, 'x1': 297.0, 'width_mm': 1.0, 'c': 'drw', 'src': M29, 'note': 'MIC strip / deck plate joint'},
            {'y': 81.5, 'x0': 581.0, 'x1': 877.0, 'width_mm': 1.0, 'c': 'drw', 'src': M29, 'note': 'MASTER strip / deck plate joint'}],
  'end_caps': None,
  'front_fascia': {'print': 'plain front faces; PHONES jacks and the large maker logo on the mixer front', 'controls': ['front.phones_quarter', 'front.phones_mini']},
  'feet': {'count': 4, 'shape': 'round: a satin metal cylinder (dia 60.8, z 6.2..30.2) on a black rubber cone (dia 29.4 to 41.8, z 0..6.2) under a dark neck (z 30.2..36.7, dia 51.2 to 58.8)',
           'diameter_mm': T(60.8, 'drw', M23), 'height_mm': T(36.7, 'drw', M23, 'desk to the slab underside'),
           'stack_mm': [{'part': 'rubber base', 'z0': 0, 'z1': 6.2, 'dia0': 29.4, 'dia1': 41.8, 'color': '#0e0e0f'}, {'part': 'metal cylinder', 'z0': 6.2, 'z1': 30.2, 'dia': 60.8, 'color': '#a4a5a9'},
                        {'part': 'neck', 'z0': 30.2, 'z1': 36.7, 'dia0': 51.2, 'dia1': 58.8, 'color': '#1a1a1b'}],
           'centres_mm': FEET, 'conf': {'pos': 'est', 'tol_mm': {'pos': 10.0}, 'note': 'x from the rear view (drw). Front y 406 measured (photo): silhouettes of both front feet in the solved 3/4 maker render give y 405..407.5 (x 38.9 / 837.6). Rear y 37 est: mirrors the 37 mm front inset; no underside photo'}, 'src': M23},
  'underside': {'source': None, 'parts': [], 'note': 'no underside photo or drawing found'},
  'top_plate_finish': 'deck plates brushed dark grey; MIC and MASTER strips gloss black; mixer plate near-black satin; screen housing gloss black',
  'engine': {'body_color': '#141415', 'face_color': '#141415', 'top_color': '#19191a', 'legend_color': LC, 'legend_dim_color': DIM,
             'profile_yz': [[0, 57.5], [0, TOP], [D, TOP], [D, 36.7], [16.0, 36.7], [16.0, 57.5]], 'edge_round_mm': 0, 'skip_face_prints': True,
             'top_roughness': 0.72, 'top_metalness': 0.05, 'body_roughness': 0.55, 'body_metalness': 0.1,
             'note': 'model/extra.js replaces the extruded profile with the slab, the lower box, the rear bay, the metal feet and the screen housing'}}

materials = [
  {'part': 'deck plates', 'material': T('metal-look brushed finish', 'photo', ZT), 'finish': 'brushed dark grey', 'color': '#222223', 'color_src': ZT},
  {'part': 'MIC and MASTER / USB strips', 'material': T('gloss black panel', 'photo', ZT), 'finish': 'gloss black', 'color': '#060607', 'color_src': ZT},
  {'part': 'mixer plate', 'material': T('plate, near-black', 'photo', ZT), 'finish': 'satin black', 'color': '#111112', 'color_src': ZT},
  {'part': 'chassis / slab sides', 'material': T('black housing', 'photo', ZA), 'finish': 'matte black', 'color': '#141415'},
  {'part': 'screen housing', 'material': T('gloss black plastic', 'photo', ZA), 'finish': 'gloss black', 'color': '#0a0a0b'},
  {'part': 'feet', 'material': T('metal-look cylinder on a rubber base', 'photo', ZA), 'finish': 'satin silver', 'color': '#a4a5a9'},
  {'part': 'knobs', 'material': T('black plastic, ribbed, white pointer; grey TRIM and MIC LEVEL knobs; chrome COLOR knobs', 'photo', ZT), 'finish': 'black', 'color': '#18191b'},
  {'part': 'CUE / PLAY caps', 'material': T('dark metallic caps inside lit rings', 'photo', ZT), 'finish': 'brushed dark grey', 'color': '#373737'},
  {'part': 'performance pads', 'material': T('rubber pads, edge-lit RGB', 'photo', ZT), 'finish': 'dark centre, lit coloured rim', 'color': '#1a1a1b'},
  {'part': 'jog wheel', 'material': T('black top with a thin silver ring, scalloped rim', 'photo', ZT), 'finish': 'satin black', 'color': '#121213'}]

specs = {
  'release': T('2019-11-12 (announced)', 'pub', NEWS), 'price_usd': T(2124, 'pub', PROD, 'current maker page; launch price not in the saved pages'),
  'category': 'four-channel all-in-one DJ system (USB / network player with two decks + 4-channel mixer)', 'decks': 2, 'channels': 4,
  'software': [T('rekordbox (export / USB, LINK Export, PERFORMANCE mode)', 'pub', NEWS), T('Serato DJ Pro (hardware unlock, from early 2020)', 'pub', NEWS)],
  'screen': {'size': T('7-inch LCD touch screen', 'pub', PROD), 'resolution': T(None, 'est', None, 'not found')},
  'jog': {'diameter_mm': T(206, 'pub', SPEC, '"Jog Wheel 206 mm"'), 'drawing_mm': T(205.8, 'drw', M29), 'display': T('colour On Jog Display in the centre of each jog', 'pub', PROD)},
  'pads': T('16 multicolour Performance Pads (8 per deck); modes HOT CUE / BEAT LOOP / SLIP LOOP / BEAT JUMP', 'pub', GOLD),
  'fx': {'beat_fx': T(['DELAY', 'ECHO', 'PING PONG', 'SPIRAL', 'REVERB', 'TRANS', 'FILTER', 'FLANGER', 'PHASER', 'PITCH', 'SLIP ROLL', 'ROLL', 'VINYL BRAKE', 'HELIX'], 'pub', MAN + '#page=102'),
         'sound_color_fx': T(['SPACE', 'DUB ECHO', 'SWEEP', 'NOISE', 'CRUSH', 'FILTER'], 'pub', MAN + '#page=108')},
  'faders': {'channel_scale_mm': T(44.0, 'drw', M29), 'tempo_scale_mm': T(100.0, 'drw', M29), 'crossfader_slot_mm': T(55.2, 'drw', M29)},
  'audio': {'sampling_rate_khz': T(44.1, 'pub', S20), 'frequency_response': T('20 Hz - 20 kHz', 'pub', S20),
            'sn_db': {'USB': 111, 'LINE': 96, 'PHONO': 83, 'AUX LINE': 96, 'AUX PORTABLE': 90, 'MIC': 81, 'c': 'pub', 'src': S20},
            'thd_pct': {'USB': 0.003, 'LINE': 0.005, 'PHONO': 0.021, 'c': 'pub', 'src': S20},
            'input': {'LINE / AUX LINE': '-12 dBu / 47 kΩ', 'PHONO': '-52 dBu / 47 kΩ', 'AUX PORTABLE': '-24 dBu / 47 kΩ', 'MIC': '-57 dBu / 3 kΩ', 'c': 'pub', 'src': S20},
            'output': {'MASTER1': '+6 dBu / 10 kΩ, 390 Ω or less; rated +24 dBu', 'MASTER2': '+2 dBu / 10 kΩ, 1 kΩ or less; rated +20 dBu', 'BOOTH': '+6 dBu / 10 kΩ, 470 Ω or less; rated +24 dBu',
                       'SEND': '-12 dBu / 10 kΩ, 680 Ω or less; rated +11 dBu', 'PHONES': '+8 dBu / 32 Ω', 'c': 'pub', 'src': S20},
            'crosstalk_db': {'LINE': 92, 'PHONO': 75, 'c': 'pub', 'src': S20},
            'channel_eq': T('-26 dB to +6 dB (HI 20 kHz, MID 1 kHz, LOW 20 Hz)', 'pub', S20), 'mic_eq': T('±12 dB (HI 10 kHz, MID 2.5 kHz, LOW 100 Hz)', 'pub', MAN + '#page=100'),
            'master_eq': T('-26 dB to +6 dB', 'pub', S20)},
  'power': {'supply': T('AC 120 V, 60 Hz (this regional guide); internal supply, IEC inlet', 'pub', S20), 'consumption_w': T(55, 'pub', S20), 'standby_w': T(0.3, 'pub', S20)},
  'operating': {'temperature': T('+5 to +35 °C', 'pub', S20), 'humidity': T('5-85 %, no condensation', 'pub', S20)},
  'terminals': T('2 PHONO, 2 LINE, 2 MIC (XLR / TRS combo), AUX (RCA), MASTER 1 (XLR), MASTER 2 (RCA), BOOTH (TRS), SEND (TS), PHONES (1/4 in + 3.5 mm), '
                 '2 USB-A (5 V / 1 A), 1 USB-B, 3 LAN (100BASE-TX: LINK CH3, CH4, EXTENSION)', 'pub', S20),
  'file_formats': T('MP3, AAC, WAV, AIFF, FLAC', 'pub', GOLD),
  'box_contents': T(['power cord', 'USB cable', 'operating instructions (quick start guide)', 'software licence notice'], 'pub', QS + '#page=6')}

io = [{'panel': 'rear', 'id': c['id'], 'type': c['style'], 'role': c['name'], 'count': 1} for c in RC]
io += [{'panel': 'front', 'id': c['id'], 'type': c['style'], 'role': c['name'], 'count': 1} for c in FRONT['controls']]
io += [{'panel': 'top', 'id': c['id'], 'type': c['style'], 'role': c['name'], 'count': 1} for c in C if c['type'] == 'socket']

internals = {
  'known': ['Parts listed by a dealer parts site (Instrumental Parts, 3p): LCDB Assy DWX4622 (screen board), fader knob stopper DNK5888, top panel for the white edition DEA1127; '
            'a service manual SM-XDJXZ is sold there and was not obtained.'],
  'sources': ['raw/pages/instrumentalparts_xdj-xz-spare-parts-category.txt', 'raw/pages/instrumentalparts_SM-XDJXZ.txt', 'raw/pages/instrumentalparts_DEA1127_xdj-xz-w-panel.txt', 'raw/internals/'],
  'not_known': ['board layout and chip set (no teardown found)', 'LCD panel part number, resolution and touch controller', 'fader and jog sensor parts', 'power supply board'],
  'note': 'Part numbers come from a dealer parts site (3p); none was checked against the unit.'}

models_3d = {'exact': None, 'nearest': [
    {'name': 'DJ Mixer (Sketchfab, by yadavdk)', 'url': 'https://sketchfab.com/3d-models/9abf2f7b39324af1b2370be600f94f58', 'licence': 'not downloadable', 'use': 'reference only; never imported, converted or traced'},
    {'name': 'Pioneer DJ console (Sketchfab, by TwoPixels)', 'url': 'https://sketchfab.com/3d-models/0ba527fa6b164c34aa050dcecbaa2ffb', 'licence': 'CC BY 4.0', 'use': 'reference only; never imported, converted or traced'}],
    'searched': 'see raw/NOT-FOUND.md and raw/sources.json', 'technique_refs': 'see /mnt/project-files/gear-builder/refs3d/TECHNIQUES.md'}

srcs = json.load(open(os.path.join(HERE, 'raw/sources.json')))
if isinstance(srcs, dict): srcs = srcs.get('sources') or srcs.get('items') or list(srcs.values())
reference_files = [{k: e.get(k) for k in ['file', 'url', 'page_url', 'kind', 'view', 'source_type', 'owner', 'pixels', 'notes']} for e in srcs if isinstance(e, dict) and e.get('file')]
for e in reference_files: e['file'] = 'raw/' + e['file'] if not e['file'].startswith('raw/') else e['file']
reference_links = [{k: e.get(k) for k in ['url', 'page_url', 'kind', 'owner', 'notes']} for e in srcs if isinstance(e, dict) and not e.get('file')]

gaps = ['No underside photo or drawing: the rear feet y, the lower box front edge and the mixer front facet depth are estimates (the front feet y was measured on the solved 3/4 render).',
        'Rear connector bay depth (about 16 mm) is an estimate; no drawing shows it.',
        'No maker side elevation: the screen housing tilt comes from the rear and front-inset heights and from the camera solve on the maker angle render.',
        'Button, pad and fader heights are estimates; knob and jog heights come from the rear-view silhouette.',
        'Screen resolution not found in the saved sources; the screen shows our own generic drawing, not the maker UI; the On Jog Display likewise.',
        'Lit colours are as rendered by the maker (all LEDs lit); pad colours are set by software.',
        'No teardown; the service manual (SM-XDJXZ) is sold and was not used.',
        'Printed legends are our own text placed from the drawing and render, in a condensed face sized to the measured 2.5 mm cap height (so they run narrower than the maker text); small scale numbers are simplified.',
        'Height disagrees by 0.8 mm between the rear drawing (117.6) and the maker figure (118.4).']

# ---- legend size. The maker legends measure about 2.5 mm cap height on the top render (DIRECTION 2.5, TRACK SEARCH 2.4, TRIM 2.5 mm);
# the engine's condensed face has 0.7 em caps, so top legends are drawn 1.6x the engine default (2.0 mm -> 3.2 mm em, 2.24 mm caps); small scale text 1.3x.
TS = 1.6
for p_ in PR:
    if p_.get('kind') == 'printed_text':
        h_ = p_['rect'][3] - p_['rect'][1]; ts_ = p_.get('text_size') or min(2.4, h_ * 0.7); p_['text_size'] = round(ts_ * (TS if ts_ >= 2.0 else 1.3), 2)  # small scale legends grow less
for q_ in SCREEN_HOUSING.get('prints', []): q_['size'] = round((q_.get('size') or 1.8) * TS, 2)
for c in C:
    hw_ = (c.get('w') or c.get('dia') or 0) / 2
    if any(k in c for k in ('label', 'sublabel', 'side_label', 'side_labels', 'group_label', 'side_label_right')):
        c['legend_mm'] = round((c.get('legend_mm') or (2.4 if hw_ > 18 else 2.0)) * TS, 2)
    if 'side_label_right' in c:   # one legend on the right only: drawn as a print (the engine draws side labels in pairs)
        s_ = round(c['legend_mm'] * 0.85, 2); t_ = c.pop('side_label_right'); x0_ = c['x'] + hw_ + 1.6
        PR.append({'id': c['id'] + '.side_label', 'kind': 'printed_text', 'rect': [round(x0_, 2), round(c['y'] - s_ * 0.6, 2), round(x0_ + len(t_) * s_ * 0.55, 2), round(c['y'] + s_ * 0.6, 2)],
                   'text': t_, 'text_size': s_, 'align': 'left', 'color': LC, 'c': 'photo', 'src': ZT})

d = {'schema_version': '1.1', 'id': 'xdj-xz', 'generated': datetime.date.today().isoformat(),
     'identity': {'brand': 'Pioneer DJ', 'model': 'XDJ-XZ', 'maker': 'AlphaTheta Corporation (Pioneer DJ brand), Japan', 'category': 'all-in-one DJ system', 'decks': 2, 'mixer_channels': 4,
                  'year_released': T(2019, 'pub', NEWS, 'announced 12 November 2019'), 'item_no': None,
                  'naming': 'Show as "in the style of a 4-channel all-in-one DJ system"; never as the maker\'s or as affiliated.',
                  'sibling': 'xdj-rx3 (2-channel, 10.1-inch screen; same parts family)',
                  'variants': [{'model': 'XDJ-XZ-N', 'year': T(2020, 'pub', GOLD, 'announced 6 August 2020, limited edition, MAP $2,299, not sold in EMEA'),
                                'differences': T('gold-coloured parts: aluminium jog wheels and the MIC and master output sections finished in gold; functions unchanged', 'pub', GOLD)},
                               {'model': 'XDJ-XZ-W', 'year': T(2022, 'pub', WHITE, 'announced 17 May 2022, limited edition, not sold in EMEA'),
                                'differences': T('brilliant-white finish and aluminium jog wheels with a hairline finish; functions unchanged', 'pub', WHITE)}]},
     'coordinate_system': {'units': 'mm', 'top': 'origin at the rear-left corner of the main top face seen from above, DJ at the bottom; x right, y toward the DJ. '
                                                 'The screen housing stands out behind the rear edge, so its rear part has negative y.',
                           'front': 'x as on top, z up from the desk', 'rear': 'x in the unit frame; x_rear_view from the viewer\'s left when looking at the back; z up from the desk',
                           'left_panel': 'y as on top, z up from the desk', 'right_panel': 'y as on top, z up from the desk',
                           'heights': f'h is height above the top face; the top face is {TOP} mm above the desk. Controls on the screen housing carry base_z (height of their seat above '
                                      f'the top face) and tilt_deg ({HT}).',
                           'note': 'Right deck = left deck moved 578.0 mm right (not mirrored).'},
     'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party (in the saved page text)',
                         'drw': 'measured on the maker\'s vector drawings in the operating instructions DRI1625B (p.29 top view scaled to the published 878.0 mm width; '
                                'p.23 rear view scaled the same way; p.23 front inset scaled from the 86.7 mm side height)',
                         'photo': 'measured on the maker\'s orthographic top render (zZounds 4546 x 2417, 5.1777 px per mm) or another photo / render',
                         'est': 'estimate', 'mem': 'model memory, not checked'},
     'body': body, 'materials': materials, 'specs': specs, 'io': io,
     'top_panel': {'size_mm': [W, D], 'print_source': 'legends, frames and lines are our own text and shapes placed from the drawing and render; brand marks left blank',
                   'controls': C, 'panels_and_prints': PR, 'wells': WELLS},
     'left_panel': LEFT, 'right_panel': RIGHT, 'front_panel': FRONT,
     'rear_panel': {'size_mm': [W, TOP], 'controls': RC, 'prints': REAR_PRINTS,
                    'note': 'All rear I/O except the power switch sits on a recessed plate under the slab (in_bay: true); the power switch is on the slab rear face at the unit\'s left.'},
     'internals': internals, 'models_3d': models_3d, 'reference_files': reference_files, 'reference_links': reference_links, 'gaps': gaps}
json.dump(d, open(os.path.join(HERE, 'dossier.json'), 'w'), indent=1, ensure_ascii=False)
print('top controls', len(C), dict(collections.Counter(c['type'] for c in C)))
print('by section', dict(collections.Counter(c['section'] for c in C)))
print('rear', len(RC), 'front', len(FRONT['controls']), 'prints', len(PR), 'housing prints', len(HP), 'refs', len(reference_files), len(reference_links))
print('housing tilt', HT, 'front z', round(HZ_F, 2), 'display raise', round(hz(GL[1]) - TOP, 2))
