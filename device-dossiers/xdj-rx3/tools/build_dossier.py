"""Build xdj-rx3/dossier.json from the measurements taken on the manual's vector drawings (p.19 top, p.20 front/rear)
and the maker's orthographic top render. All numbers here were read with tools/features.py, tools/near.py and
tools/circles.py (top drawing, k = 728.1 / 376.135 mm per pt) and with the front/rear drawing (k = 1.73543 mm per pt).
usage: python3 -I tools/build_dossier.py  (run from the device folder; writes dossier.json)"""
import json, math, os, datetime

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M19 = 'raw/manuals/XDJ-RX3_DRI1702C_manual_EN.pdf#page=19'
M20 = 'raw/manuals/XDJ-RX3_DRI1702C_manual_EN.pdf#page=20'
MAN = 'raw/manuals/XDJ-RX3_DRI1702C_manual_EN.pdf'
ZT = 'raw/photos-retailer/longmcquade_d05011da2afabe50ddfe6e0381344a4f.webp'   # maker top render, Long & McQuade copy (the zZounds 2300 px copy first used was removed 2026-12-18)
PROD = 'raw/pages/pioneerdj_product_xdj-rx3.txt'
NEWS = 'raw/pages/pioneerdj_news_2021_xdj-rx3-new-2-channel-performance-all-in-one-dj-system.txt'
BON = 'raw/pages/review_bonedo.txt'

W, D = 728.1, 377.97          # main top face (drw; width = published width)
TOP = 77.5                    # top face above the desk (drw, front view)
DX = 468.01                   # right deck = left deck moved right by this (drw)
SCREEN_T = 12.8               # screen glass tilt, degrees (drw: front edge z 79.0 at y 85.27, rear edge z 118.4 at y -88.45)
WING_T = 13.0                 # browse wing tilt (drw: LOAD keys z 84.5 at y 48.18, BACK keys z 102.9 at y -31.36)
tS, tW = math.tan(math.radians(SCREEN_T)), math.tan(math.radians(WING_T))
def glass_z(y): return 79.0 + (85.27 - y) * tS          # screen glass plane, height above the desk
def wing_z(y): return 84.5 + (48.18 - y) * tW           # browse wing top plane

def T(v, c, src=None, note=None):
    d = {'v': v, 'c': c, 'src': src}
    if note: d['note'] = note
    return d

def conf(pos='drw', size='drw', h='est', tp=0.3, ts=0.3, th=1.5):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}

C = []
def add(id, section, type, name, x, y, src=M19, cf=None, **kw):
    c = {'id': id, 'section': section, 'type': type, 'name': name, 'x': round(x, 2), 'y': round(y, 2)}
    c.update(kw); c['surface'] = 'top'; c['conf'] = cf or conf(); c['src'] = src; C.append(c); return c

# ------------------------------------------------------------------ MIC section (manual section 1, page 92)
add('mic.mic_switch', 'mic', 'switch', 'MIC OFF / ON / TALK OVER selector', 52.56, 38.06, w=14.8, d=7.6, h=6.0, shape='slide', style='slide_3pos', lever={'w': 8.3, 'd': 6.4, 'h': 4.5, 'position': 0, 'c': 'drw', 'src': M19, 'note': 'lever size from the maker top render; shown at OFF as in the drawing; h est'},
    frame={'w': 25.49, 'd': 15.5}, positions=['OFF', 'ON', 'TALK OVER'], orientation='horizontal', label=None, legend_note='OFF / ON / TALK OVER legends are prints (mic.switch_*)',
    manual_ref='MIC 1', function='microphone off / on / talk-over (-24 dB on other channels at -10 dB mic input)', cf=conf(h='est', th=2.0))
add('mic.mic_indicator', 'mic', 'led_meter', 'MIC indicator', 66.37, 24.25, w=1.33, d=3.0, style='indicator', leds={'count': 1, 'pitch': 1, 'shape': 'rect', 'w': 1.33, 'd': 3.0, 'colors': ['#f28686'], 'lit': 1},
    light='#f28686', manual_ref='MIC 2', function='off: mic off; lit: on; blinking: talk-over', cf=conf(size='drw', h='est', th=0.5))
for k, (nm, x, lab) in enumerate([('EQ LOW', 100.04, 'LOW'), ('EQ HI', 130.03, 'HI')]):
    add('mic.eq_' + lab.lower(), 'mic', 'knob', 'MIC ' + nm + ' knob', x, 38.06, dia=12.73, skirt_dia=15.1, h=19.2, shape='round', style='knob_pointer',
        label=lab, scale={'dots': 11, 'centre_mark': True}, side_labels=['-12', '+12'], manual_ref='MIC 3', function=f'mic {lab} EQ, -12 to +12 dB', cf=conf(h='drw', th=0.8))
for k, x in enumerate([160.15, 190.14]):
    add(f'mic.level_{k + 1}', 'mic', 'knob', f'MIC {k + 1} LEVEL knob', x, 38.05, dia=12.91, skirt_dia=17.1, h=19.2, shape='round', style='knob_pointer',
        label=f'MIC {k + 1}', scale={'dots': 11}, side_labels=['-∞', '0'], manual_ref='MIC 4', function=f'MIC {k + 1} input level', cf=conf(h='drw', th=0.8))

# ------------------------------------------------------------------ USB section (manual section 3, page 33)
for k, x in enumerate([619.04, 662.55]):
    add(f'usb.port_{k + 1}', 'usb', 'socket', f'USB {k + 1} port (USB-A, storage)', x, 26.06, w=21.1, d=19.5, style='usb_a', opening={'w': 12.5, 'hgt': 5.1},
        well={'w': 21.1, 'd': 19.5}, label=f'USB {k + 1}', manual_ref='USB 1', function='USB storage device (5 V / 1 A)', cf=conf(size='drw', h='est'))
    add(f'usb.indicator_{k + 1}', 'usb', 'led_meter', f'USB {k + 1} indicator', x, 41.2, w=9.0, d=0.8, style='indicator',
        leds={'count': 1, 'pitch': 1, 'shape': 'rect', 'w': 9.0, 'd': 0.8, 'colors': ['#e9686c'], 'lit': 1}, light='#e9686c', manual_ref='USB 3',
        function='blinks while the unit talks to the USB device', cf=conf(pos='photo', size='photo', tp=0.6, ts=0.4), src=ZT)
    add(f'usb.stop_{k + 1}', 'usb', 'button', f'USB {k + 1} STOP button', x, 54.55, dia=9.3, h=2.5, shape='round', style='round_unlit',
        label='STOP' if True else None, manual_ref='USB 5', function=f'stop using USB {k + 1} before removing the device')
add('usb.master_rec', 'usb', 'button', 'MASTER REC (WAKE UP) button', 700.04, 26.06, dia=9.3, h=2.5, shape='round', style='round_unlit_led_dot', light='#ec5251',
    led_dot={'dia': 2.2, 'color': '#ec5251'}, label='MASTER REC', sublabel='WAKE UP', manual_ref='USB 2', function='record the master output to USB; wake from standby')
add('usb.track_mark', 'usb', 'button', 'TRACK MARK button', 700.04, 54.55, dia=9.3, h=2.5, shape='round', style='round_unlit', label='TRACK MARK', manual_ref='USB 4',
    function='split the recording into a new track')

# ------------------------------------------------------------------ screen and its six keys (manual section 2, pages 22 and 35)
# The glass is a plane tilted 12.8 deg toward the DJ: front edge y 85.27 at z 79.0, rear edge y -88.45 at z 118.4 (published height).
# The engine's display part pivots the glass about its front edge, so y and d describe the glass along its slope:
# along-slope depth = plan depth / cos(tilt); y = front edge - along-slope depth / 2.
cS = math.cos(math.radians(SCREEN_T))
glass_plan = (-88.45, 85.27); d_slope = (glass_plan[1] - glass_plan[0]) / cS; y_slope = glass_plan[1] - d_slope / 2
act_plan = (-58.01, 76.79)  # active area in plan (drw)
s_front = (glass_plan[1] - act_plan[1]) / cS; s_rear = (glass_plan[1] - act_plan[0]) / cS
s_d = s_rear - s_front; s_y = y_slope + (d_slope / 2 - (s_front + s_rear) / 2)
add('screen.display', 'screen', 'display', '10.1-inch colour touch screen (1280 x 800)', 363.95, y_slope, w=247.3, d=round(d_slope, 2),
    plan={'x0': 240.28, 'x1': 487.56, 'y0': glass_plan[0], 'y1': glass_plan[1], 'note': 'glass outline seen from above (drw)'},
    screen={'x': 363.92, 'y': round(s_y, 2), 'w': 216.2, 'd': round(s_d, 2), 'plan_y0': act_plan[0], 'plan_y1': act_plan[1], 'plan_d': round(act_plan[1] - act_plan[0], 2)},
    tilt_deg=SCREEN_T, raise_mm=1.5, housing={'w': 251.7, 'd': round(glass_plan[1] - glass_plan[0], 2), 'color': '#0b0b0c', 'plan_x0': 237.87, 'plan_x1': 489.6},
    style='lcd_touch_tilted', accent='#2f8cff', label=None, diagonal_in=T(10.1, 'pub', PROD), resolution=T('1280 x 800 (WXGA)', 'pub', NEWS),
    touch=T('resistive', '3p', 'raw/pages/review_crossfader.txt'),
    notes='y and d are along the tilted glass (the engine pivots the glass about its front edge, y 85.27). In plan the glass spans y -88.45..85.27 '
          'and x 240.28..487.56; the active area spans x 255.82..472.02, y -58.01..76.79 (216.2 x 134.8 mm in plan, about 216.2 x 138.2 along the slope; '
          'a 10.1-inch 16:10 panel is about 217.0 x 135.6). Glass front edge z 79.0, rear edge z 118.4 = the published height.',
    manual_ref='2 (touch screen, page 22)', function='browse, waveforms, settings; touch', cf=conf(h='drw', tp=0.4, ts=0.5, th=0.8))
for k, (lab, x) in enumerate([('SOURCE', 273.92), ('BROWSE', 309.92), ('TAG LIST', 345.92), ('PLAYLIST', 381.92), ('SEARCH', 417.92), ('MENU', 453.92)]):
    add('screen.' + lab.lower().replace(' ', '_'), 'screen', 'button', f'{lab} button', x, -72.51, w=28.4, d=8.4, h=2.2, shape='rounded_rect', style='plain_text',
        cap_text=lab if lab != 'MENU' else 'MENU', sublabel='UTILITY' if lab == 'MENU' else None, cap_color='#3c3c3f', corner_r=1.2,
        base_z=round(glass_z(-72.51) - TOP + 0.6, 2), tilt_deg=SCREEN_T, on_glass=True,
        notes='on the tilted glass above the screen; base_z = glass height at this y minus the top face height',
        manual_ref='2 (browse section, page 35)', function={'SOURCE': 'choose the source device', 'BROWSE': 'track browser', 'TAG LIST': 'tag list',
        'PLAYLIST': 'playlists', 'SEARCH': 'search screen', 'MENU': 'menu; hold for UTILITY'}[lab], cf=conf(h='drw', th=0.5))

# ------------------------------------------------------------------ browse wing (right of the screen, tilted 13 deg)
def wing(id, name, x, y, **kw):
    return add('browse.' + id, 'browse', kw.pop('type', 'button'), name, x, y, base_z=round(wing_z(y) - TOP, 2), tilt_deg=WING_T, on_wing=True, **kw)
wing('back', 'BACK button', 495.26, -31.36, w=15.37, d=22.9, h=2.5, shape='rounded_rect', style='plain_text', cap_text='BACK', cap_color='#2c2c2f',
     manual_ref='2 (page 35)', function='back one level in the browser')
wing('tag_track', 'TAG TRACK / REMOVE button', 511.6, -31.36, w=15.37, d=22.9, h=2.5, shape='rounded_rect', style='plain_text', cap_text='TAG TRACK\n/ REMOVE',
     cap_color='#2c2c2f', manual_ref='2 (page 35)', function='add the track to the tag list; with SHIFT remove it')
wing('encoder', 'Rotary selector (browse encoder, push)', 503.42, -3.31, type='encoder', dia=16.26, ring_dia=52.45, h=12.8, shape='round', style='encoder_large_ring',
     ring={'dia': 52.45, 'finish': 'dished black ring with a silver inner collar'}, manual_ref='2 (page 35)', function='turn: scroll; push: enter / load',
     notes='base centre at y -3.31 (centre of the dished ring); the knurled top leans 2.9 mm toward the DJ in the top view (y -0.44) because the wing is tilted',
     cf=conf(h='drw', th=1.0))
wing('track_filter', 'TRACK FILTER / EDIT button', 495.26, 24.8, w=15.37, d=13.5, h=2.5, shape='rounded_rect', style='plain_text', cap_text='TRACK\nFILTER',
     sublabel='EDIT', cap_color='#2c2c2f', manual_ref='2 (page 35)', function='track filter; with SHIFT edit the filter', cf=conf(size='photo', ts=1.0))
wing('shortcut', 'SHORT CUT button', 511.6, 24.8, w=15.37, d=13.5, h=2.5, shape='rounded_rect', style='plain_text', cap_text='SHORT\nCUT', cap_color='#2c2c2f',
     manual_ref='2 (page 35)', function='shortcut screen', cf=conf(size='photo', ts=1.0))
for k, x in enumerate([495.82, 511.02]):
    wing(f'load_{k + 1}', f'LOAD {k + 1} button', x, 48.18, w=11.7, d=10.3, h=2.5, shape='rounded_rect', style='framed_text', cap_text=str(k + 1), cap_color='#161618',
         light='#e8e8ea', light_note='legend colour only: dark caps with white numerals and a light grey rim (maker top render); the manual does not say they light', label='LOAD' if k == 0 else None, sublabel='INST.DOUBLES' if k == 0 else None, manual_ref='2 (page 35)',
         function=f'load the selected track to deck {k + 1}; press twice for instant doubles')

# ------------------------------------------------------------------ decks (manual sections 4, 5, 6: pages 52, 76, 58)
PAD_TOP = ['#f55e57', '#6aedff', '#bde900', '#717bff']; PAD_BOT = ['#45f276', '#ffab49', '#4593ff', '#daca2d']
def deck(n):
    s = f'deck_{"left" if n == 1 else "right"}'; ox = 0 if n == 1 else DX
    def a(id, name, x, y, **kw): return add(f'{s}.{id}', s, kw.pop('type', 'button'), name, x + ox, y, **kw)
    a('loop_in', 'LOOP IN / 4 BEAT (IN ADJUST) button', 49.05, 85.75, dia=15.42, hole_dia=19.2, h=4.0, shape='round', style='round_lit_metal_bezel', light='#ff9120',
      label='IN / 4BEAT', sublabel='IN ADJUST', manual_ref='deck 1', function='loop in point; hold: 4-beat auto loop', shift_fn='adjust the loop in point',
      cf=conf(h='est', th=1.0))
    a('loop_out', 'LOOP OUT (OUT ADJUST) button', 74.54, 85.76, dia=15.42, hole_dia=19.2, h=4.0, shape='round', style='round_lit_metal_bezel', light='#ff9120',
      label='OUT', sublabel='OUT ADJUST', manual_ref='deck 2', function='loop out point', shift_fn='adjust the loop out point', cf=conf(h='est', th=1.0))
    a('reloop', 'RELOOP / EXIT button', 105.04, 85.75, dia=11.0, hole_dia=13.7, h=3.0, shape='round', style='round_unlit_led_dot', light='#ff7510',
      led_dot={'dia': 3.2, 'color': '#ff7510'}, label='RELOOP / EXIT', side_label='LOOP', manual_ref='deck 3', function='return to the loop / leave it', cf=conf(size='drw'))
    a('call_prev', 'CUE / LOOP CALL ◄ (LOOP 1/2X) button', 149.04, 85.75, dia=9.6, h=2.5, shape='round', style='round_icon', cap_icon='arrow_left', group_label='CUE / LOOP',
      label='CALL', sublabel='1/2X', manual_ref='deck 4', function='call the previous cue / loop; in a loop: halve it')
    a('call_next', 'CUE / LOOP CALL ► (LOOP 2X) button', 170.04, 85.75, dia=9.6, h=2.5, shape='round', style='round_icon', cap_icon='arrow_right', sublabel='2X',
      manual_ref='deck 4', function='call the next cue / loop; in a loop: double it')
    a('delete', 'DELETE button', 193.54, 85.75, dia=10.27, hole_dia=13.7, h=3.0, shape='round', style='round_unlit', label='DELETE', manual_ref='deck 5',
      function='delete the called cue / loop point')
    a('memory', 'MEMORY button', 213.54, 85.75, dia=9.6, h=2.5, shape='round', style='round_unlit', label='MEMORY', manual_ref='deck 6', function='store a cue / loop point')
    for id, nm, x, y, ref in [('slip', 'SLIP button', 28.05, 117.86, 'deck 8'), ('quantize', 'QUANTIZE button', 54.45, 117.86, 'deck 7'),
                              ('vinyl_speed_adj', 'VINYL SPEED ADJ. ON / OFF button', 232.06, 117.86, 'jog 4')]:
        a(id, nm, x, y, dia=11.0, hole_dia=13.7, h=3.0, shape='round', style='round_unlit_led_dot', light='#fd686a', led_dot={'dia': 2.4, 'color': '#fd686a'},
          label={'slip': 'SLIP', 'quantize': 'QUANTIZE', 'vinyl_speed_adj': 'VINYL SPEED ADJ.'}[id], sublabel=None if id != 'vinyl_speed_adj' else None,
          side_label=None, manual_ref=ref, function={'slip': 'slip mode', 'quantize': 'quantize cue / loop / hot cue', 'vinyl_speed_adj': 'touch / release speed in vinyl mode on/off'}[id],
          cf=conf(size='drw'))
    a('jog_adjust', 'JOG ADJUST knob', 194.95, 118.06, type='knob', dia=13.58, skirt_dia=16.1, h=12.0, shape='round', style='knob_pointer_metal', cap_color='#9a9a9a',
      label='JOG ADJUST', side_labels=['LIGHT', 'HEAVY'], scale={'dots': 7}, manual_ref='jog 3', function='jog wheel weight', cf=conf(h='est', th=2.0))
    a('direction', 'DIRECTION (REV) button', 28.05, 144.36, w=15.0, d=9.5, hole={'w': 22.5, 'd': 15.5}, h=2.5, shape='rounded_rect', style='lit_full', light='#ff7573',
      cap_text='REV', label='DIRECTION', manual_ref='deck 9', function='reverse playback', cf=conf(size='photo', ts=0.8))
    a('jog_mode', 'JOG MODE (VINYL) button', 232.05, 144.36, w=15.0, d=9.5, hole={'w': 22.5, 'd': 15.5}, h=2.5, shape='rounded_rect', style='framed', light='#1f3dff',
      cap_text='VINYL', label='JOG MODE', manual_ref='jog 5', function='vinyl (scratch) or CDJ jog mode', cf=conf(size='photo', ts=0.8))
    for id, nm, x, y, ic, lab in [('track_search_prev', 'TRACK SEARCH |◄◄ button', 19.55, 180.05, 'arrow_left', 'TRACK SEARCH'),
                                  ('track_search_next', 'TRACK SEARCH ►►| button', 36.55, 180.05, 'arrow_right', None),
                                  ('search_rev', 'SEARCH ◄◄ button', 19.55, 210.06, 'arrow_left', 'SEARCH'), ('search_fwd', 'SEARCH ►► button', 36.55, 210.06, 'arrow_right', None)]:
        a(id, nm, x, y, dia=11.6, h=3.0, shape='round', style='round_icon_metal', cap_icon=ic, group_label=lab, manual_ref='deck 10' if 'track' in id else 'deck 11',
          function='previous / next track' if 'track' in id else 'fast search', cf=conf(size='drw'))
    a('sync', 'BEAT SYNC (INST.DOUBLES) button', 224.05, 171.86, w=8.38, d=8.38, hole={'w': 11.4, 'd': 11.4}, h=2.5, shape='rounded_rect', style='framed', light='#e8e8ee',
      cap_text='SYNC', group_label='BEAT SYNC', sublabel='INST.DOUBLES', manual_ref='deck 15', function='beat sync; with SHIFT instant doubles')
    a('master', 'MASTER button', 240.05, 171.86, w=8.38, d=8.38, hole={'w': 11.4, 'd': 11.4}, h=2.5, shape='rounded_rect', style='framed', light='#ffa302',
      cap_text='MASTER', manual_ref='deck 16', function='make this deck the sync master')
    a('tempo_range', 'TEMPO ±6 / ±10 / ±16 / WIDE button', 232.05, 202.55, dia=9.6, h=2.5, shape='round', style='round_unlit', label='TEMPO',
      sublabel=None, side_label=None, manual_ref='deck 17', function='tempo fader range')
    a('master_tempo', 'MASTER TEMPO button', 232.05, 225.05, dia=9.6, h=2.5, shape='round', style='round_unlit_led_dot', light='#fd686a', led_dot={'dia': 2.2, 'color': '#fd686a'},
      label='MASTER TEMPO', manual_ref='deck 18', function='key lock')
    a('shift', 'SHIFT button', 28.05, 247.05, w=15.0, d=7.6, hole={'w': 21.5, 'd': 13.51}, h=2.5, shape='rounded_rect', style='framed', light='#c9c9cc', cap_text='SHIFT',
      manual_ref='pads 2', function='second functions', cf=conf(size='photo', ts=0.8))
    a('tempo', 'TEMPO slider', 232.05, 300.55, type='pitch_fader', slot={'x': 232.05 + ox, 'y0': 247.35, 'y1': 353.75, 'w': 2.0}, travel_mm=100, travel_conf=T(100, '3p', BON, 'bonedo: 100 mm pitch fader; the printed scale spans 100.0 mm on the drawing'),
      cap={'w': 18.0, 'd': 20.0, 'h': 15.0, 'color': '#1c1c1e', 'finish': 'black with a chrome centre stripe', 'line_color': '#d9d9dc'},
      scale={'x0': 220.4 + ox, 'x1': 243.7 + ox, 'y0': 250.55, 'y1': 350.55, 'ticks': 51, 'pitch_mm': 2.0, 'labels': ['-', '0', '+'], 'major_every': 25},
      well={'rect': [219.67 + ox, 236.17, 244.43 + ox, 364.93], 'r': 3.0}, h=15.0, shape='slot', style='pitch_100', label='TEMPO', orientation='vertical', centre_detent=None,
      manual_ref='deck 19', function='tempo; minus at the rear, plus toward the DJ', cf=conf(h='drw', th=0.8))
    a('cue', 'CUE button', 34.56, 297.05, dia=35.6, h=4.0, shape='round', style='transport_metal_cap', light='#ff790d', cap_color='#7e7e7e', cap_text='CUE',
      ring_width_mm=3.4, manual_ref='deck 13', function='cue', cf=conf(h='est', th=1.5))
    a('play', 'PLAY / PAUSE button', 34.55, 343.05, dia=35.6, h=4.0, shape='round', style='transport_metal_cap', light='#2cda19', cap_color='#7e7e7e', cap_icon='play_pause',
      label='PLAY / PAUSE', ring_width_mm=3.4, manual_ref='deck 14', function='play / pause', cf=conf(h='est', th=1.5))
    for k, (lab, sub, col) in enumerate([('HOT CUE', 'GATE CUE', '#f4f3f9'), ('BEAT LOOP', 'BEAT LOOP 2', '#ff9a04'), ('SLIP LOOP', 'RELEASE FX', '#0267ff'),
                                         ('BEAT JUMP', 'BEAT JUMP 2', '#fe6867')]):
        a('pad_mode_' + lab.lower().replace(' ', '_'), f'{lab} ({sub}) pad mode button', 85.06 + 30 * k, 294.86, w=19.5, d=6.0, hole={'w': 25.4, 'd': 7.6}, h=2.0,
          shape='rounded_rect', style='framed', light=col, cap_text=lab, sublabel=sub, label='— CALL' if k == 0 else None, group_label='PAD MODE' if k == 1 else None,
          manual_ref='pads 1', function=f'pad mode: {lab.lower()}; press again: {sub.lower()}', cf=conf(size='photo', ts=0.8))
    for r, (y, cols) in enumerate([(321.85, PAD_TOP), (351.85, PAD_BOT)]):
        for k in range(4):
            a(f'pad{r * 4 + k + 1}', f'Performance pad {r * 4 + k + 1}', 85.06 + 30 * k, y, type='performance_pad', w=23.7, d=23.7, h=3.0, hole={'w': 25.4, 'd': 25.4},
              top={'w': 21.31, 'd': 21.31}, corner_r=1.6, shape='rounded_rect', style='pad_rgb_edge_lit', light='RGB', photo_color=cols[k], top_color='#1a1a1b',
              rim_mm=1.6, velocity=None, manual_ref='pads 3', function='performance pad (function set by the pad mode)', cf=conf(size='drw', h='est', th=1.0))
    a('jog', 'Jog wheel with on-jog display', 130.05, 195.06, type='jog_wheel', dia=152.5, top_dia=136.0, recess_dia=166.9, h=15.0, hub_dia=57.96, display_dia=40.0,
      shape='round', style='jog_scalloped_display', scallops=20, scallop_len_mm=12.0, top_finish='grooved', top_color='#232325', rim_color='#2e2e30', ring_count=26,
      hub_color='#0d0d0e', display_accent='#e23b3b', touch='touch-sensitive top (manual: sensor built into the top)',
      centre_print={'legends': ['MODE', 'SLIP', 'VINYL', 'SYNC', 'BEAT SYNC', 'MASTER'], 'note': 'printed round the on-jog display'},
      profile='rotating part 152.5 mm at the panel in a 166.9 mm recess ring; flat grooved top about 136 mm, 15.0 mm above the panel; 20 oval finger scallops on the sloped rim; '
              'a 58 mm black centre ring around the colour on-jog display', side_labels=None,
      manual_ref='jog 1-2', function='scratch / bend / search; the on-jog display shows the playhead, cue and mode',
      cf={'pos': 'drw', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 0.3, 'size': 1.0, 'h': 0.8}},
      dia_note='drawing: 152.5 mm rotating part, 166.9 mm recess; published by a third party: 154 mm (bonedo); recorded side by side in specs.jog')
deck(1); deck(2)

# ------------------------------------------------------------------ mixer (manual sections 7-12: pages 85, 90, 91, 94, 96, 100)
def mx(id, name, x, y, **kw): return add('mixer.' + id, 'mixer', kw.pop('type', 'knob'), name, x, y, **kw)
KN = dict(shape='round', style='knob_pointer')
for ch, xs, x in [(1, 284.03, 329.08), (2, 444.01, 399.1)]:
    mx(f'input_ch{ch}', f'CH{ch} input selector (DECK{ch} / LINE / PHONO)', xs, 106.35, type='switch', w=17.0, d=7.8, h=5.0, shape='slide', style='slide_3pos', lever={'w': 9.0, 'd': 6.0, 'h': 3.0, 'position': 0, 'c': 'photo', 'src': ZT, 'note': 'h est'},
       orientation='horizontal', positions=[f'DECK{ch}', 'LINE', 'PHONO'], label=f'DECK{ch}  LINE  PHONO', manual_ref='mixer 1', function=f'channel {ch} source',
       cf=conf(h='est', th=2.0))
    mx(f'trim_{ch}', f'CH{ch} TRIM knob', x, 106.36, dia=11.98, skirt_dia=15.97, h=16.7, style='knob_pointer_grey_cap', shape='round', cap_color='#8f8f8f',
       label='TRIM', side_labels=['-∞', '+9'], scale={'dots': 11}, manual_ref='mixer 2', function=f'channel {ch} input gain', cf=conf(h='drw', th=0.8))
    for band, y in [('HI', 133.08), ('MID', 161.05), ('LOW', 189.1)]:
        mx(f'eq_{band.lower()}_{ch}', f'CH{ch} EQ/ISO {band} knob', x if ch == 2 else 329.05, y, dia=13.6, skirt_dia=16.11, h=16.7, **KN, label=band,
           side_labels=['-26', '+6'], scale={'dots': 11, 'centre_mark': True}, manual_ref='mixer 3', function=f'channel {ch} {band} EQ, -∞ to +6 dB',
           cf=conf(h='drw', th=0.8))
    mx(f'color_{ch}', f'CH{ch} COLOR knob (Sound Color FX)', x, 220.57, dia=14.2, skirt_dia=16.8, h=20.4, shape='round', style='knob_pointer_ring',
       label='COLOR', side_labels=['LOW', 'HI'], scale={'arc': True, 'centre_mark': True}, manual_ref='sound color fx 4', function='Sound Color FX amount for this channel',
       cf=conf(h='drw', th=0.8))
    mx(f'cue_{ch}', f'CH{ch} CUE button', x if ch == 2 else 329.05, 243.75, type='button', w=17.8, d=7.3, hole={'w': 20.7, 'd': 9.69}, h=2.5, shape='rounded_rect',
       style='lit_full', light='#ffa306', cap_text='CUE', manual_ref='mixer 6', function=f'headphone cue for channel {ch}', cf=conf(size='drw'))
    sx = 329.02 if ch == 1 else 398.91
    mx(f'fader_{ch}', f'CH{ch} channel fader', sx, 293.07, type='channel_fader', slot={'x': sx, 'y0': 267.32, 'y1': 318.82, 'w': 3.03},
       travel_mm=45, travel_conf=T(45, '3p', BON, 'bonedo: 45 mm channel faders; the printed scale spans 44.0 mm (0-10, 4.40 mm pitch)'),
       cap={'w': 20.8, 'd': 9.0, 'h': 14.0, 'color': '#202022', 'finish': 'black with a white centre stripe', 'line_color': '#f4f4f4'},
       scale={'x0': sx - 12.9, 'x1': sx + 12.9, 'y0': 270.85, 'y1': 314.86, 'ticks': 11, 'pitch_mm': 4.40, 'labels': ['10', '5', '0']},
       h=14.0, shape='slot', style='fader_flat', label=str(ch), orientation='vertical', manual_ref='mixer 8', function=f'channel {ch} level',
       cf=conf(h='est', th=2.0))
mx('master_level', 'MASTER LEVEL knob', 364.05, 106.36, dia=15.0, skirt_dia=18.28, h=16.7, **KN, label='MASTER LEVEL', side_labels=['-∞', '+5dB'], scale={'dots': 11},
   manual_ref='mixer 10', function='master output level', cf=conf(h='drw', th=0.8))
mx('booth_monitor', 'BOOTH MONITOR knob', 444.05, 129.06, dia=15.0, skirt_dia=18.29, h=16.7, **KN, label='BOOTH MONITOR', side_labels=['-∞', '0'], scale={'dots': 11},
   manual_ref='booth 1', function='booth output level', cf=conf(h='drw', th=0.8))
mx('master_cue', 'MASTER CUE button', 364.05, 243.75, type='button', w=17.8, d=7.3, hole={'w': 20.7, 'd': 9.69}, h=2.5, shape='rounded_rect', style='lit_full',
   light='#ffa306', cap_text='CUE', sublabel='MASTER', manual_ref='mixer 6', function='headphone cue for the master', cf=conf(size='drw'))
mx('crossfader', 'Crossfader', 364.05, 354.75, type='crossfader', slot={'y': 354.75, 'x0': 336.45, 'x1': 391.65, 'w': 3.0}, slot_length_mm=55.2, travel_conf=T(None, 'est', None, 'travel not published; the slot is 55.2 mm long on the drawing (crossfader travel is usually the slot length minus about 7 mm)'),
   cap={'w': 11.8, 'd': 20.81, 'h': 14.0, 'color': '#202022', 'finish': 'black with a chrome / white centre stripe', 'line_color': '#e8e8ea'}, h=14.0, shape='slot',
   style='fader_flat', orientation='horizontal', side_labels=['A', 'B'], manual_ref='mixer 9', function='crossfade between A and B', cf=conf(h='est', th=2.0))
mx('crossfader_curve', 'CROSSFADER CURVE switch', 364.05, 292.85, type='switch', w=14.0, d=6.0, frame={'w': 26.4, 'd': 15.4}, h=5.0, shape='slide', style='slide_3pos', lever={'w': 5.1, 'd': 6.0, 'h': 4.0, 'position': 1, 'stripe': '#f2f2f4', 'c': 'photo', 'src': ZT, 'note': 'white centre stripe; h est'},
   orientation='horizontal', positions=['THRU', 'sharp', 'cut'], label='CROSSFADER CURVE', manual_ref='mixer 7', function='crossfader curve', cf=conf(size='drw', h='est', th=2.0))
mx('meter', 'Channel and master level indicators', 364.05, 172.46, type='led_meter', w=26.4, d=72.8, orientation='vertical', style='led_bar_4col',
   leds={'count': 11, 'pitch': 6.8, 'y0': 138.46, 'columns': [350.85, 362.75, 365.35, 377.24], 'shape': 'rect', 'w': 1.3, 'd': 4.81,
         'colors': ['#ea5050', '#e73b3b', '#f2b059', '#f1b056', '#f1af59', '#f2b05a', '#64cb3e', '#55c72a', '#5cca33', '#55c72a', '#64cb3c'], 'lit': 8,
         'scale_db': [15, 12, 9, 6, 3, 0, -3, -6, -9, -15, -24]},
   window={'rect': [346.06, 87.76, 382.05, 219.26], 'color': '#050506'}, label=None, manual_ref='mixer 4 / 11 / 12', function='CH1, master L/R, CH2 levels; CLIP above the master pair',
   cf=conf(size='drw', h='est', th=0.5))
mx('aux_switch', 'AUX OFF / LINE / PORTABLE switch', 284.03, 132.99, type='switch', w=17.0, d=7.8, h=5.0, shape='slide', style='slide_3pos', orientation='horizontal', lever={'w': 9.0, 'd': 6.0, 'h': 3.0, 'position': 0, 'c': 'photo', 'src': ZT, 'note': 'h est'},
   positions=['OFF', 'LINE', 'PORTABLE'], label='OFF  LINE  PORTABLE', manual_ref='aux 1', function='AUX source', cf=conf(h='est', th=2.0))
mx('aux_trim', 'AUX TRIM knob', 284.05, 161.09, dia=15.03, skirt_dia=18.28, h=16.7, **KN, label='TRIM', side_labels=['-∞', '+9'], scale={'dots': 11},
   manual_ref='aux 3', function='AUX input level', cf=conf(h='drw', th=0.8))
mx('aux_signal', 'AUX SIGNAL indicator', 264.06, 151.06, type='led_meter', w=5.2, d=1.5, style='indicator', leds={'count': 1, 'pitch': 1, 'shape': 'rect', 'w': 5.2, 'd': 1.5,
   'colors': ['#c6e23a'], 'lit': 1}, light='#c6e23a', manual_ref='aux 2', function='lights with AUX input', cf=conf(size='drw', h='est', th=0.5))
for lab, x, y in [('SPACE', 267.05, 210.1), ('DUB ECHO', 284.05, 210.1), ('SWEEP', 301.05, 210.1), ('NOISE', 267.05, 230.1), ('CRUSH', 284.05, 230.1), ('FILTER', 301.05, 230.1)]:
    mx('scfx_' + lab.lower().replace(' ', '_'), f'SOUND COLOR FX {lab} button', x, y, type='button', w=10.4, d=7.4, hole={'w': 12.7, 'd': 9.7}, h=2.5,
       shape='rounded_rect', style='framed', light='#e8e8ee', cap_text=lab.replace(' ', '\n'), group_label='SOUND COLOR FX' if lab == 'CRUSH' else None,
       manual_ref='sound color fx 2', function=f'Sound Color FX: {lab.lower()}', cf=conf(size='drw'))
mx('parameter', 'Sound Color FX PARAMETER knob', 284.05, 253.78, dia=13.6, skirt_dia=16.01, h=16.7, **KN, label='PARAMETER', side_labels=['MIN', 'MAX'], scale={'dots': 11},
   manual_ref='sound color fx 3', function='Sound Color FX parameter', cf=conf(h='drw', th=0.8))
mx('hp_cue_link', 'Headphones CUE (LINK) button', 266.55, 279.76, type='button', w=10.4, d=7.4, hole={'w': 12.69, 'd': 9.7}, h=2.5, shape='rounded_rect', style='framed',
   light='#ff7a1b', cap_text='CUE', sublabel='LINK', manual_ref='headphones 1', function='cue the master / link cue', cf=conf(size='drw'))
mx('hp_mixing', 'Headphones MIXING knob', 284.05, 296.34, dia=13.6, skirt_dia=16.04, h=16.7, **KN, label='MIXING', side_labels=['CUE', 'MASTER'], scale={'dots': 11},
   manual_ref='headphones 2', function='cue / master balance in the headphones', cf=conf(h='drw', th=0.8))
mx('hp_level', 'Headphones LEVEL knob', 284.05, 324.86, dia=15.03, skirt_dia=18.28, h=16.7, **KN, label='LEVEL', side_labels=['-∞', '0'], scale={'dots': 11},
   manual_ref='headphones 3', function='headphone level', cf=conf(h='drw', th=0.8))
for id, ic, x in [('beat_down', 'arrow_left', 435.75), ('beat_up', 'arrow_right', 452.33)]:
    mx(id, f'BEAT {"◄" if "down" in id else "►"} button', x, 159.05, type='button', w=13.2, d=9.25, h=2.5, shape='rounded_rect', style='plain_icon', cap_icon=ic,
       cap_color='#2a2a2d', manual_ref='beat fx 1', function='Beat FX beat count down / up', cf=conf(size='drw'))
mx('tap', 'TAP (AUTO) button', 444.03, 178.16, type='button', dia=18.6, h=3.0, shape='round', style='round_lit_ring', light='#3fd24a', cap_text='TAP', sublabel='AUTO',
   manual_ref='beat fx 2', function='tap the BPM; hold: auto BPM', cf=conf(size='drw'))
mx('beat_fx_select', 'Beat FX selector', 443.65, 207.69, type='rotary_switch', dia=15.5, skirt_dia=16.2, h=20.4, shape='round', style='selector_pointer',
   skirt_note='the drawing shows a 19.1 mm outer circle here, but the maker top render shows no skirt wider than about 16 mm (the FX names start 7.7 mm from the centre); 16.2 is used so the names stay clear (est)',
   positions=['DELAY', 'ECHO', 'PING PONG', 'SPIRAL', 'REVERB', 'TRANS', 'FILTER', 'FLANGER', 'PHASER', 'PITCH', 'SLIP ROLL', 'ROLL', 'VINYL BRAKE', 'HELIX'],
   manual_ref='beat fx 3', function='choose one of 14 Beat FX', cf=conf(h='drw', th=0.8))
mx('fx_channel_select', 'Beat FX channel selector', 444.61, 235.99, type='rotary_switch', dia=15.0, skirt_dia=18.3, h=16.7, shape='round', style='selector_pointer',
   positions=['A', 'B', 'CROSSFADER', 'MIC', 'AUX', '1', '2', 'MASTER'], manual_ref='beat fx 4', function='channel the Beat FX applies to', cf=conf(size='photo', h='drw', ts=0.8, th=1.0))
mx('fx_time', 'Beat FX TIME knob', 444.01, 266.19, dia=14.0, skirt_dia=16.06, h=16.7, shape='round', style='knob_knurled_no_pointer', label='TIME', manual_ref='beat fx 5',
   function='Beat FX time', cf=conf(h='drw', th=0.8))
mx('fx_level_depth', 'Beat FX LEVEL / DEPTH knob', 444.03, 300.21, dia=13.6, skirt_dia=16.04, h=16.7, **KN, label='LEVEL / DEPTH', side_labels=['MIN', 'MAX'], scale={'dots': 11},
   manual_ref='beat fx 6', function='Beat FX level / depth', cf=conf(h='drw', th=0.8))
mx('fx_on_off', 'Beat FX ON / OFF button', 444.05, 332.55, type='button', dia=19.6, hole_dia=23.6, h=3.0, shape='round', style='round_lit_metal_bezel', light='#7fb3ff',
   label='ON / OFF', manual_ref='beat fx 7', function='Beat FX on / off', cf=conf(size='drw'))
for c in C:
    if c['type'] == 'button' and c.get('hole_dia') and c.get('dia'):
        g = round((c['hole_dia'] - c['dia']) / 2 + 2.0, 2); c['label_gap_mm'] = g; c['sublabel_gap_mm'] = g
    elif c['type'] in ('button', 'performance_pad') and isinstance(c.get('hole'), dict) and c.get('d'):
        g = round((c['hole']['d'] - c['d']) / 2 + 2.0, 2); c['label_gap_mm'] = g; c['sublabel_gap_mm'] = g
C[:] = [{k: v for k, v in c.items() if v is not None} for c in C]

# ------------------------------------------------------------------ printed layer of the top (our own redraw from the drawing / render)
def frame(id, rect, col, r=1.0, title=None, src=M19, c='drw'):
    p = {'id': id, 'kind': 'printed_frame', 'rect': [round(v, 2) for v in rect], 'color': col, 'r': r, 'line_mm': 0.4, 'c': c, 'src': src}
    if title: p['title'] = title
    return p
PR = []
for n, ox in [(1, 0), (2, DX)]:
    s = 'deck_left' if n == 1 else 'deck_right'
    PR += [frame(f'{s}.track_search_frame', [10.6 + ox, 171.1, 45.5 + ox, 189.0], '#5b5b5f', 8.9),
           frame(f'{s}.search_frame', [10.6 + ox, 201.11, 45.5 + ox, 219.01], '#5b5b5f', 8.9),
           frame(f'{s}.beat_sync_frame', [216.6 + ox, 164.4, 247.5 + ox, 179.3], '#9a9a9e', 1.0, src=ZT, c='photo'),
           {'id': f'{s}.pad_mode_line', 'kind': 'printed_line', 'rect': [68.1 + ox, 284.6, 191.5 + ox, 284.95], 'color': '#9a9a9e', 'c': 'photo', 'src': ZT},
           {'id': f'{s}.pad_bottom_line', 'kind': 'printed_line', 'rect': [68.1 + ox, 369.1, 191.5 + ox, 369.45], 'color': '#9a9a9e', 'c': 'photo', 'src': ZT},
           {'id': f'{s}.pad_bottom_text', 'kind': 'printed_text', 'rect': [105 + ox, 367.0, 152 + ox, 371.6], 'text': 'HOT CUE  DELETE', 'color': '#e6e7ea', 'bg': '#232325', 'c': 'photo', 'src': ZT},
           {'id': f'{s}.rev_arc', 'kind': 'printed_arc', 'centre': [130.05 + ox, 195.06], 'r': 89.0, 'from_deg': 123, 'to_deg': 137, 'text': '- REV', 'color': '#cfcfd2', 'line_mm': 0.5, 'c': 'photo', 'src': ZT},
           {'id': f'{s}.fwd_arc', 'kind': 'printed_arc', 'centre': [130.05 + ox, 195.06], 'r': 89.0, 'from_deg': 43, 'to_deg': 57, 'text': '+ FWD', 'color': '#cfcfd2', 'line_mm': 0.5, 'c': 'photo', 'src': ZT},
           {'id': f'{s}.jog_recess', 'kind': 'recess_ring', 'centre': [130.05 + ox, 195.06], 'r0': 76.25, 'r1': 83.45, 'color': '#0c0c0d', 'c': 'drw', 'src': M19}]
PR += [frame('top.bevel_edge', [3.06, 3.06, 725.04, 375.05], '#3b3b3e', 3.0),
       {'id': 'mixer.meter_window', 'kind': 'printed_fill', 'rect': [346.06, 87.76, 382.05, 219.26], 'color': '#050506', 'r': 1.0, 'c': 'drw', 'src': M19},
       {'id': 'mixer.meter_db_text', 'kind': 'printed_text', 'rect': [350, 212.5, 378, 216.5], 'text': 'dB          dB', 'color': '#bdbdc0', 'c': 'photo', 'src': ZT},
       {'id': 'mixer.clip_text', 'kind': 'printed_text', 'rect': [358, 131.0, 370, 134.4], 'text': 'CLIP', 'color': '#e04848', 'c': 'photo', 'src': ZT},
       {'id': 'mixer.meter_heads', 'kind': 'printed_text', 'rect': [347, 126.0, 381, 129.6], 'text': 'CH1   MASTER   CH2', 'color': '#e6e7ea', 'c': 'photo', 'src': ZT},
       {'id': 'mixer.ch1_number', 'kind': 'printed_text', 'rect': [322, 257.0, 336, 265.5], 'text': '1', 'text_size': 7.0, 'color': '#e6e7ea', 'c': 'photo', 'src': ZT},
       {'id': 'mixer.ch2_number', 'kind': 'printed_text', 'rect': [392, 257.0, 406, 265.5], 'text': '2', 'text_size': 7.0, 'color': '#e6e7ea', 'c': 'photo', 'src': ZT},
       {'id': 'mixer.master_text', 'kind': 'printed_text', 'rect': [350, 259.0, 378, 263.5], 'text': 'MASTER', 'color': '#e6e7ea', 'c': 'photo', 'src': ZT},
       {'id': 'mixer.left_column_line', 'kind': 'printed_line', 'rect': [308.6, 106.9, 308.95, 266.8], 'color': '#6a6a6e', 'c': 'photo', 'src': ZT},
       {'id': 'mixer.right_column_line', 'kind': 'printed_line', 'rect': [419.45, 106.9, 419.8, 266.8], 'color': '#6a6a6e', 'c': 'photo', 'src': ZT},
       {'id': 'mixer.aux_header_line', 'kind': 'printed_line', 'rect': [260.7, 112.45, 307.2, 112.8], 'color': '#6a6a6e', 'c': 'photo', 'src': ZT},
       {'id': 'mixer.booth_header_line', 'kind': 'printed_line', 'rect': [421.2, 112.45, 467.6, 112.8], 'color': '#6a6a6e', 'c': 'photo', 'src': ZT},
       {'id': 'mixer.beatfx_header_line', 'kind': 'printed_line', 'rect': [421.2, 144.1, 467.6, 144.45], 'color': '#6a6a6e', 'c': 'photo', 'src': ZT},
       frame('mixer.sound_color_fx_frame', [260.7, 199.0, 308.8, 266.8], '#6a6a6e', 0.5, src=ZT, c='photo'),
       {'id': 'mixer.headphones_text', 'kind': 'printed_text', 'rect': [262, 268.6, 306, 273.0], 'text': 'HEADPHONES', 'color': '#e6e7ea', 'c': 'photo', 'src': ZT},
       {'id': 'mixer.beat_fx_text', 'kind': 'printed_text', 'rect': [425, 145.4, 463, 149.4], 'text': 'BEAT FX', 'color': '#e6e7ea', 'c': 'photo', 'src': ZT},
       *[{'id': f'mixer.beat_fx_name_{i}', 'kind': 'printed_text', 'rect': ([xr - 16, yy - 1.5, xr, yy + 1.5] if al == 'right' else [xr, yy - 1.5, xr + 16, yy + 1.5]),
          'text': t, 'align': al, 'text_size': 1.75, 'color': '#d6d7da', 'c': 'photo', 'src': ZT,
          'note': 'BEAT FX selector position names, read off the maker top render (names match the manual list)'}
         for i, (t, xr, yy, al) in enumerate([('FILTER', 442.37, 196.17, 'right'), ('TRANS', 438.81, 199.65, 'right'), ('REVERB', 435.41, 202.9, 'right'),
                                              ('SPIRAL', 434.46, 206.38, 'right'), ('PING PONG', 435.0, 209.78, 'right'), ('ECHO', 436.36, 213.19, 'right'),
                                              ('DELAY', 438.42, 216.59, 'right'), ('FLANGER', 446.25, 196.17, 'left'), ('PHASER', 449.66, 199.65, 'left'),
                                              ('PITCH', 453.06, 202.9, 'left'), ('SLIP ROLL', 454.0, 206.38, 'left'), ('ROLL', 453.53, 209.78, 'left'),
                                              ('VINYL BRAKE', 452.19, 213.19, 'left'), ('HELIX', 450.05, 216.59, 'left')])],
       *[{'id': f'mixer.fx_ch_name_{i}', 'kind': 'printed_text', 'rect': [xc - 7, yy - 1.5, xc + 7, yy + 1.5], 'text': t, 'text_size': 1.75, 'color': '#d6d7da', 'c': 'photo', 'src': ZT,
          'note': 'FX channel selector position names, read off the maker top render'}
         for i, (t, xc, yy) in enumerate([('A', 431.93, 239.22), ('B', 432.09, 233.37), ('CROSS', 425.52, 234.95), ('FADER', 425.52, 237.72), ('MIC', 433.51, 228.14),
                                          ('AUX', 438.73, 224.03), ('1', 447.28, 224.03), ('2', 453.06, 228.14), ('MASTER', 460.73, 233.29)])],
       {'id': 'mixer.aux_text', 'kind': 'printed_text', 'rect': [272, 114.4, 296, 118.6], 'text': 'AUX', 'color': '#e6e7ea', 'c': 'photo', 'src': ZT},
       {'id': 'mixer.signal_text', 'kind': 'printed_text', 'rect': [267.4, 149.6, 280, 152.6], 'text': 'SIGNAL', 'align': 'left', 'color': '#e6e7ea', 'c': 'photo', 'src': ZT},
       {'id': 'mixer.xf_a', 'kind': 'printed_text', 'rect': [326, 352.0, 334, 357.5], 'text': '‹A', 'color': '#e6e7ea', 'c': 'photo', 'src': ZT},
       {'id': 'mixer.xf_b', 'kind': 'printed_text', 'rect': [394, 352.0, 402, 357.5], 'text': 'B›', 'color': '#e6e7ea', 'c': 'photo', 'src': ZT},
       {'id': 'mixer.xf_ticks', 'kind': 'printed_lines', 'x': [341.0, 344.4, 347.8, 351.2, 354.6, 373.5, 376.9, 380.3, 383.7, 387.1], 'y': [345.6, 363.9], 'line_mm': 0.35, 'color': '#c9c9cc', 'c': 'photo', 'src': ZT},
       {'id': 'front.phones_text', 'kind': 'printed_text', 'rect': [40.0, 369.6, 60.0, 374.4], 'text': 'PHONES', 'color': '#e6e7ea', 'c': 'photo', 'src': ZT},
       # MIC strip legends, re-measured on the p.19 drawing (2.87 px/mm at 400 dpi): header at y 15.5, EQ bracket at y 21.4, switch legends at y 23..29
       {'id': 'mic.section_text', 'kind': 'printed_text', 'rect': [111, 13.6, 128, 17.4], 'text': 'MIC', 'color': '#e6e7ea', 'c': 'drw', 'src': M19},
       {'id': 'mic.section_line_l', 'kind': 'printed_line', 'rect': [36.8, 15.35, 112.0, 15.7], 'color': '#9a9a9e', 'c': 'drw', 'src': M19},
       {'id': 'mic.section_line_r', 'kind': 'printed_line', 'rect': [127.0, 15.35, 202.3, 15.7], 'color': '#9a9a9e', 'c': 'drw', 'src': M19},
       {'id': 'mic.eq_text', 'kind': 'printed_text', 'rect': [112.4, 19.6, 122.4, 23.2], 'text': 'EQ', 'color': '#e6e7ea', 'c': 'drw', 'src': M19},
       {'id': 'mic.eq_bracket_l', 'kind': 'printed_line', 'rect': [88.2, 21.25, 113.9, 21.6], 'color': '#9a9a9e', 'c': 'drw', 'src': M19},
       {'id': 'mic.eq_bracket_r', 'kind': 'printed_line', 'rect': [120.9, 21.25, 141.7, 21.6], 'color': '#9a9a9e', 'c': 'drw', 'src': M19},
       {'id': 'mic.eq_bracket_tick_l', 'kind': 'printed_line', 'rect': [88.2, 21.25, 88.55, 25.4], 'color': '#9a9a9e', 'c': 'drw', 'src': M19},
       {'id': 'mic.eq_bracket_tick_r', 'kind': 'printed_line', 'rect': [141.35, 21.25, 141.7, 25.4], 'color': '#9a9a9e', 'c': 'drw', 'src': M19},
       {'id': 'mic.level_text', 'kind': 'printed_text', 'rect': [164.9, 20.3, 184.9, 23.9], 'text': 'LEVEL', 'color': '#e6e7ea', 'c': 'drw', 'src': M19},
       {'id': 'mic.switch_off', 'kind': 'printed_text', 'rect': [38.5, 24.4, 46.5, 27.4], 'text': 'OFF', 'text_size': 1.7, 'color': '#e6e7ea', 'c': 'drw', 'src': M19},
       {'id': 'mic.switch_on', 'kind': 'printed_text', 'rect': [48.6, 24.4, 56.6, 27.4], 'text': 'ON', 'text_size': 1.7, 'color': '#e6e7ea', 'c': 'drw', 'src': M19},
       {'id': 'mic.switch_talk', 'kind': 'printed_text', 'rect': [56.7, 21.6, 64.7, 24.6], 'text': 'TALK', 'text_size': 1.7, 'color': '#e6e7ea', 'c': 'drw', 'src': M19},
       {'id': 'mic.switch_over', 'kind': 'printed_text', 'rect': [56.7, 24.4, 64.7, 27.4], 'text': 'OVER', 'text_size': 1.7, 'color': '#e6e7ea', 'c': 'drw', 'src': M19},
       {'id': 'mic.switch_bracket', 'kind': 'printed_line', 'rect': [40.6, 28.75, 64.3, 29.1], 'color': '#9a9a9e', 'c': 'drw', 'src': M19},
       {'id': 'mic.switch_bracket_tick_l', 'kind': 'printed_line', 'rect': [40.6, 27.5, 40.95, 29.1], 'color': '#9a9a9e', 'c': 'drw', 'src': M19},
       {'id': 'mic.switch_bracket_tick_r', 'kind': 'printed_line', 'rect': [63.95, 27.5, 64.3, 29.1], 'color': '#9a9a9e', 'c': 'drw', 'src': M19},
       *[{'id': f'mic.switch_dot_{k}', 'kind': 'printed_fill', 'rect': [xd - 0.45, 28.47, xd + 0.45, 29.37], 'r': 0.45, 'color': '#e6e7ea', 'c': 'drw', 'src': M19} for k, xd in enumerate([49.5, 52.6, 55.7])],
       {'id': 'mic.power_icon', 'kind': 'printed_icon', 'icon': 'power', 'rect': [104.9, 5.8, 108.1, 9.0], 'color': '#e6e7ea', 'c': 'drw', 'src': M19, 'note': 'legend for the power button on the rear face below it'},
       {'id': 'mic.power_bracket_h', 'kind': 'printed_line', 'rect': [109.4, 7.45, 115.0, 7.8], 'color': '#e6e7ea', 'c': 'drw', 'src': M19},
       {'id': 'mic.power_bracket_v', 'kind': 'printed_line', 'rect': [114.65, 4.5, 115.0, 7.8], 'color': '#e6e7ea', 'c': 'drw', 'src': M19},
       {'id': 'mixer.beat_text', 'kind': 'printed_text', 'rect': [436, 150.4, 452, 153.6], 'text': 'BEAT', 'color': '#e6e7ea', 'c': 'photo', 'src': ZT},
       {'id': 'brand.mixer_logo', 'kind': 'brand_mark', 'rect': [336.7, 326.9, 391.8, 334.8], 'note': 'maker logo above the crossfader: not drawn', 'c': 'photo', 'src': ZT},
       {'id': 'brand.model_name', 'kind': 'brand_mark', 'rect': [427.5, 357.9, 460.8, 368.1], 'note': 'model name and "ALL-IN-ONE DJ SYSTEM": not drawn', 'c': 'photo', 'src': ZT},
       {'id': 'brand.software_logos', 'kind': 'brand_mark', 'rect': [530.0, 4.0, 605.0, 64.0], 'note': 'software partner logos and the file-format line: not drawn', 'c': 'photo', 'src': ZT}]
for ch, sx in [(1, 329.02), (2, 398.91)]:
    PR.append({'id': f'mixer.fader_{ch}_lines', 'kind': 'printed_lines', 'x': [sx - 12.9, sx + 12.9], 'y': [270.85, 270.85], 'y_list': [round(270.85 + 4.4011 * i, 2) for i in range(11)],
               'line_mm': 0.3, 'color': '#c9c9cc', 'c': 'drw', 'src': M19, 'note': 'full-width scale lines 0-10, 44.0 mm'})
WELLS = [{'id': f'{s}.tempo_well', 'rect': [219.67 + ox, 236.17, 244.43 + ox, 364.93], 'r': 3.0, 'c': 'drw', 'src': M19} for s, ox in [('deck_left', 0), ('deck_right', DX)]]
WELLS += [{'id': f'usb.port_{k + 1}_well', 'rect': [x - 10.55, 16.31, x + 10.55, 35.81], 'r': 2.0, 'c': 'drw', 'src': M19} for k, x in enumerate([619.04, 662.55])]
WELLS += [{'id': 'mic.switch_frame', 'rect': [39.82, 30.31, 65.31, 45.81], 'r': 2.0, 'c': 'drw', 'src': M19},
          {'id': 'mixer.xf_curve_frame', 'rect': [350.85, 285.15, 377.25, 300.55], 'r': 2.0, 'c': 'drw', 'src': M19}]

# ------------------------------------------------------------------ faces
def rear(id, name, xr, z, **kw):
    c = {'id': 'rear.' + id, 'name': name, 'type': kw.pop('type', 'socket'), 'x': round(W - xr, 2), 'x_rear_view': xr, 'z': z}
    c.update(kw); c['surface'] = 'rear'; c.setdefault('conf', {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.6, 'size': 0.6}}); c['src'] = M20
    c['in_bay'] = z < 51; return c
RC = [rear('power', 'Power button', 612.9, 68.0, type='button', w=17.6, hgt=11.3, d=11.3, protrude=2.0, style='rubber', label='power icon', manual_ref='rear 1', function='power on / off'),
      rear('master1_r', 'MASTER 1 R (XLR, balanced)', 106.0, 26.0, dia=22.0, style='xlr_male', label='MASTER 1 R', manual_ref='rear 2'),
      rear('master1_l', 'MASTER 1 L (XLR, balanced)', 132.0, 26.0, dia=22.0, style='xlr_male', label='MASTER 1 L', manual_ref='rear 2'),
      rear('master2_l', 'MASTER 2 L (RCA)', 160.0, 34.0, dia=11.0, style='rca_white', label='L', manual_ref='rear 3'),
      rear('master2_r', 'MASTER 2 R (RCA)', 160.0, 20.0, dia=11.0, style='rca_red', label='R', manual_ref='rear 3'),
      rear('booth_r', 'BOOTH R (1/4 in TRS, balanced)', 180.0, 20.0, dia=13.6, style='jack_6_35', label='R', manual_ref='rear 4'),
      rear('booth_l', 'BOOTH L (1/4 in TRS, balanced)', 199.0, 20.0, dia=13.6, style='jack_6_35', label='L', manual_ref='rear 4'),
      rear('kensington', 'Kensington security slot', 221.0, 33.0, w=3.0, hgt=7.0, style='kensington', manual_ref='rear 5'),
      rear('usb_b', 'USB port (USB-B, to PC / Mac)', 244.0, 19.5, w=12.0, hgt=11.0, opening={'w': 8.45, 'hgt': 7.78}, style='usb_b', label='USB', manual_ref='rear 6'),
      rear('ch2_phono_l', 'CH2 PHONO L (RCA)', 284.5, 34.5, dia=11.0, style='rca_white', manual_ref='rear 7'), rear('ch2_phono_r', 'CH2 PHONO R (RCA)', 284.5, 19.5, dia=11.0, style='rca_red', manual_ref='rear 7'),
      rear('ch2_line_l', 'CH2 LINE L (RCA)', 299.5, 34.5, dia=11.0, style='rca_white', manual_ref='rear 8'), rear('ch2_line_r', 'CH2 LINE R (RCA)', 299.5, 19.5, dia=11.0, style='rca_red', manual_ref='rear 8'),
      rear('ch1_phono_l', 'CH1 PHONO L (RCA)', 338.5, 34.5, dia=11.0, style='rca_white', manual_ref='rear 7'), rear('ch1_phono_r', 'CH1 PHONO R (RCA)', 338.5, 19.5, dia=11.0, style='rca_red', manual_ref='rear 7'),
      rear('ch1_line_l', 'CH1 LINE L (RCA)', 353.5, 34.5, dia=11.0, style='rca_white', manual_ref='rear 8'), rear('ch1_line_r', 'CH1 LINE R (RCA)', 353.5, 19.5, dia=11.0, style='rca_red', manual_ref='rear 8'),
      rear('aux_line_l', 'AUX LINE L (RCA)', 373.0, 34.5, dia=11.0, style='rca_white', manual_ref='rear 9'), rear('aux_line_r', 'AUX LINE R (RCA)', 373.0, 19.5, dia=11.0, style='rca_red', manual_ref='rear 9'),
      rear('aux_portable', 'AUX PORTABLE (3.5 mm stereo mini jack)', 393.0, 20.0, dia=7.0, style='jack_3_5', manual_ref='rear 10'),
      rear('signal_gnd', 'SIGNAL GND terminal', 420.7, 37.6, dia=9.0, protrude=7.0, style='ground', manual_ref='rear 11'),
      rear('mic2', 'MIC 2 (XLR / 1/4 in TRS combo)', 477.0, 28.0, dia=26.2, style='combo', label='MIC 2', manual_ref='rear 12'),
      rear('mic1', 'MIC 1 (XLR / 1/4 in TRS combo)', 515.0, 28.0, dia=26.2, style='combo', label='MIC 1', manual_ref='rear 12'),
      rear('ac_in', 'AC IN (IEC C14 inlet)', 613.0, 28.0, w=30.0, hgt=19.5, flange_w=52.0, style='iec', manual_ref='rear 13')]
def rp(text, xr, z, size=1.9): return {'kind': 'printed_text', 'text': text, 'x': round(W - xr, 2), 'x_rear_view': xr, 'z': z, 'size': size, 'c': 'est', 'src': M20,
                                      'note': 'label placed from the rear drawing (positions est.); legends are our own text'}
REAR_PRINTS = [rp('MASTER 1', 119.0, 43.5), rp('MASTER 2', 160.0, 43.5), rp('BOOTH', 189.5, 43.5), rp('USB', 244.0, 30.0), rp('PHONO   LINE', 292.0, 43.5),
               rp('CH 2', 292.0, 46.6, 1.7), rp('PHONO   LINE', 346.0, 43.5), rp('CH 1', 346.0, 46.6, 1.7), rp('AUX LINE', 373.0, 43.5), rp('PORTABLE', 393.0, 30.0, 1.6),
               rp('SIGNAL GND', 420.7, 45.5, 1.6), rp('MIC 2', 477.0, 45.5), rp('MIC 1', 515.0, 45.5), rp('AC IN', 613.0, 43.5),
               {'kind': 'recess', 'id': 'rear.connector_bay', 'rect_xz': [82.7, 6.8, 643.7, 50.0], 'depth_mm': T(16.0, 'est', 'raw/photos-other/bonedo_12_Pioneer_XDJ-RX3.jpg', 'about 15-16 mm by eye on the bonedo rear 3/4 photo (the Reverb photo first used was removed)'),
                'note': 'recessed connector plate under the slab, x_rear 82.7..643.7 (unit x 84.4..645.4), z 6.8..50.0; the slab rear face above it spans z 51..77.5', 'c': 'drw', 'src': M20},
               {'kind': 'label_area', 'id': 'rear.rating_label', 'rect_xz': [560, 6.8, 640, 18], 'note': 'rating block (model, 110-240 V 50/60 Hz 54 W, AlphaTheta Corporation, made in Malaysia) printed on the connector plate just left of AC IN seen from behind (real unit, photo bonedo_12); rectangle not re-measured after the Reverb photo first used was removed: not drawn', 'c': 'est',
                'src': 'raw/photos-other/bonedo_12_Pioneer_XDJ-RX3.jpg'}]
FRONT = {'size_mm': [W, TOP], 'controls': [
    {'id': 'front.phones_mini', 'name': 'PHONES 3.5 mm stereo mini jack', 'type': 'socket', 'x': 48.56, 'z': 51.5, 'dia': 7.72, 'style': 'jack_3_5', 'protrude': 1.0, 'label': 'PHONES',
     'surface': 'front', 'manual_ref': 'front 1', 'conf': {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.5, 'size': 0.5}}, 'src': M20},
    {'id': 'front.phones_quarter', 'name': 'PHONES 1/4 in (6.35 mm) stereo jack', 'type': 'socket', 'x': 73.56, 'z': 51.5, 'dia': 11.33, 'style': 'jack_6_35', 'surface': 'front',
     'manual_ref': 'front 1', 'conf': {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.5, 'size': 0.5}}, 'src': M20}],
    'prints': [{'kind': 'recess', 'id': 'front.phones_recess', 'rect_xz': [32.7, 38.8, 90.0, 67.3], 'depth_mm': T(1.35, 'drw', M19, 'front edge notch in the top view'), 'c': 'drw', 'src': M20},
               {'kind': 'printed_line', 'id': 'front.phones_link', 'rect_xz': [53.4, 51.3, 67.0, 51.7], 'c': 'drw', 'src': M20}],
    'note': 'Plain slab front face (z 38..77.5) with the PHONES recess at the left; the lower box under the slab is set back and dark.'}
LEFT = {'size_mm': [D, TOP], 'controls': [], 'prints': [], 'note': 'no I/O on the left end; a maker logo is printed on the left end face (real unit, photo bonedo_06): not drawn'}
RIGHT = {'size_mm': [D, TOP], 'controls': [], 'prints': [{'kind': 'brand_mark', 'id': 'right.logo', 'rect_yz': [200, 52, 330, 70], 'note': 'maker logo printed on the right end face (maker 3/4 render pioneer_mc_51c2c77024; the zone projected through the solved camera covers it): not drawn',
                                                     'c': 'photo', 'src': 'raw/photos-official/pioneer_mc_51c2c77024.png'}], 'note': 'no I/O on the right end'}

# ------------------------------------------------------------------ body
S122 = MAN + '#page=122'; S123 = MAN + '#page=123'
FEET = [{'x': 39.9, 'y': 40.0}, {'x': 688.2, 'y': 40.0}, {'x': 39.9, 'y': 338.0}, {'x': 688.2, 'y': 338.0}]
body = {
  'published': {'width_mm': T(728.1, 'pub', S122), 'height_mm': T(118.4, 'pub', S122), 'depth_mm': T(469.5, 'pub', S122, '"Max. external dimensions"'),
                'weight_kg': T(9.3, 'pub', S122),
                'conflicts': ['Depth: 469.5 mm (maker, max. external) vs 466.4 mm from the manual drawing (top face 377.97 + screen housing 88.45 behind it, measured at the glass top edge) '
                              'vs about 470.0 mm from the maker top render (377.97 + 92.0: the render also shows the slanted rear face of the housing, whose bottom edge sits about 3.5 mm further back).',
                              'Size: bonedo gives 728 x 118 x 469 mm (rounded); Digital DJ Tips 73 x 47 x 12 cm.',
                              'Weight: 9.3 kg / 20.5 lb (maker) vs "knapp 9 kg" (bonedo). DJ TechTools: 20.5 lb (RX2: 20.05 lb).',
                              'Screen resolution: 1280 x 800 WXGA (maker news, written "1280:800") vs "1200:800" (bonedo, likely a typo).',
                              'Jog: 152.5 mm rotating part at the panel and 166.9 mm recess (drawing) vs 154 mm (bonedo, 3p). The maker gives no jog size.']},
  'measured': {
    'top_face_width_mm': T(728.1, 'drw', M19, 'the drawing is scaled so the top face width equals the published width (k = 1.935741 mm per pt)'),
    'top_face_depth_mm': T(377.97, 'drw', M19),
    'screen_housing_behind_top_mm': T(88.45, 'drw', M19, 'glass top edge; about 92.0 mm at the foot of the slanted rear face in the maker render (photo)'),
    'overall_depth_mm': T(466.4, 'drw', M19, 'published 469.5 (-0.66 %)'),
    'top_face_above_desk_mm': T(TOP, 'drw', M20, 'front view; slab z 38.0..77.5'),
    'slab_mm': {'z0': 38.0, 'z1': 77.5, 'c': 'drw', 'src': M20, 'note': 'one thick slab; the end faces lean in about 2 mm toward the bottom; vertical corners round about 5 mm'},
    'lower_box_mm': {'x0': 59.7, 'x1': 668.4, 'z0': 2.8, 'z1': 38.0, 'y0': 16.0, 'y1': T(350.0, 'est', 'raw/photos-other/bonedo_12_Pioneer_XDJ-RX3.jpg', 'by eye; the Reverb photo first used was removed (fetched past a block); the bonedo rear 3/4 photos show the box under the slab but no straight side view'), 'c': 'drw', 'src': M20,
                     'note': 'dark box under the slab between the feet; its rear face is the recessed connector plate (x 84.4..645.4, z 6.8..50.0); a shallow trapezoid facet at x 233..495 on its front'},
    'rear_bay_mm': {'x0': 84.4, 'x1': 645.4, 'z0': 6.8, 'z1': 50.0, 'ceiling_z': 51.0, 'depth': T(16.0, 'est', 'raw/photos-other/bonedo_12_Pioneer_XDJ-RX3.jpg', 'about 15-16 mm by eye on the bonedo rear 3/4 photo (the Reverb photo first used was removed)'), 'c': 'drw', 'src': M20},
    'screen_glass_z_mm': {'front': 79.0, 'rear': 118.4, 'tilt_deg': SCREEN_T, 'c': 'drw', 'src': M20, 'note': 'rear top edge 118.4 = published height'},
    'browse_wing_z_mm': {'at_load_keys_y48': 84.5, 'at_back_keys_y-31': 102.9, 'tilt_deg': WING_T, 'c': 'drw', 'src': M20},
    'tallest_part_above_desk_mm': T(118.4, 'drw', M20, 'screen housing rear top edge; the screen keys stand at 117.1'),
    'scale_checks': [
      'Width: drawing scaled by the published 728.1 mm. Front view, scaled the same way (1.73543 mm per pt), is 118.41 mm tall: published 118.4 mm (0.0 %).',
      'Depth: top face 377.97 + housing 88.45 = 466.4 mm vs published 469.5 (-0.66 %); the render adds the housing rear slope (92.0) = 470.0 (+0.1 %).',
      'Tempo scale: 51 ticks at 2.00 mm over 100.0 mm; bonedo says 100 mm pitch faders (0.0 %).',
      'Channel fader scale: 11 lines over 44.0 mm; bonedo says 45 mm channel faders (-2.2 %, scale vs travel).',
      'Screen active area 216.2 mm wide: a 10.1-inch 16:10 panel is about 217.0 mm (-0.4 %).',
      'Maker top render (Long & McQuade copy, 1750 x 1180; the zZounds 2300 px copy first used was removed): 35 lit keys and pads fit at 2.2414 px per mm with 0.26 mm median residual (p90 0.89); its top face depth comes out at 378.0 mm, the drawing says 377.97; the housing stands 91.8 mm behind the top face (render total 469.8 mm).']},
  'silhouette_top': {'shape': 'rounded rectangle with the screen housing standing out behind the rear edge', 'corner_radius_mm': T(5.0, 'drw', M19),
                     'outline_mm': [[0, 0], [237.87, 0], [237.87, -88.45], [489.6, -88.45], [489.6, -51.9], [528.27, -51.9], [528.27, 0], [W, 0], [W, D], [0, D]],
                     'extras': 'power button stands 1.9 mm out of the rear face at x 104.8..125.6; PHONES recess notch 1.35 mm deep at the front-left (x 32.7..90.0)'},
  'modules': [
    {'id': 'mic', 'rect': [0, 0, 237.9, 67.06], 'color': '#1b1b1d', 'note': 'MIC strip, rear-left'},
    {'id': 'usb', 'rect': [490.2, 0, W, 67.06], 'color': '#1b1b1d', 'note': 'USB strip, rear-right'},
    {'id': 'deck_left', 'rect': [0, 68.06, 254.05, D], 'color': '#1d1d1f', 'note': 'brushed dark grey deck plate (photo #282828)'},
    {'id': 'mixer', 'rect': [255.06, 86.55, 473.05, D], 'color': '#0a0a0b', 'note': 'near-black mixer plate (photo #0b0b0b)'},
    {'id': 'deck_right', 'rect': [474.05, 68.06, W, D], 'color': '#1d1d1f', 'note': 'the right deck is the left deck moved 468.01 mm right, not mirrored'},
    {'id': 'screen', 'rect': [237.87, -88.45, 528.27, 85.27], 'note': 'tilted screen housing with the browse wing on its right; drawn by model/extra.js'}],
  'seams': [{'x': 254.55, 'y0': 87.06, 'y1': 375.06, 'width_mm': 1.0, 'c': 'drw', 'src': M19, 'note': 'deck / mixer joint (double line 254.05 / 255.06)'},
            {'x': 473.55, 'y0': 87.06, 'y1': 375.06, 'width_mm': 1.0, 'c': 'drw', 'src': M19},
            {'y': 67.56, 'x0': 3.56, 'x1': 237.9, 'width_mm': 1.0, 'c': 'drw', 'src': M19, 'note': 'MIC strip / deck plate joint'},
            {'y': 67.56, 'x0': 490.2, 'x1': 724.5, 'width_mm': 1.0, 'c': 'drw', 'src': M19, 'note': 'USB strip / deck plate joint'},
            {'y': 86.05, 'x0': 238.06, 'x1': 490.04, 'width_mm': 1.0, 'c': 'drw', 'src': M19, 'note': 'screen housing front / mixer plate'}],
  'end_caps': None,
  'front_fascia': {'print': 'plain front face; PHONES jacks in a shallow recess at the left', 'controls': ['front.phones_mini', 'front.phones_quarter']},
  'feet': {'count': 4, 'shape': 'round: a silver metal cylinder (dia 67, z 7..31) on a black rubber base (dia 48 to 34, z 0..7) under a dark neck (z 31..38)',
           'diameter_mm': T(67.0, 'drw', M20, 'front view; the neck is 58..66 mm'), 'height_mm': T(38.0, 'drw', M20, 'desk to the slab underside'),
           'stack_mm': [{'part': 'rubber base', 'z0': 0, 'z1': 7.0, 'dia0': 48.0, 'dia1': 34.0, 'color': '#0e0e0f'}, {'part': 'metal cylinder', 'z0': 7.0, 'z1': 31.0, 'dia': 67.0, 'color': '#8c8d91'},
                        {'part': 'neck', 'z0': 31.0, 'z1': 38.0, 'dia0': 58.0, 'dia1': 66.0, 'color': '#1a1a1b'}],
           'centres_mm': FEET, 'conf': {'pos': 'est', 'tol_mm': {'pos': 10.0}, 'note': 'x from the front view (drw); y estimated from the corner photos; no underside photo'},
           'src': 'raw/photos-other/bonedo_06_Pioneer_XDJ-RX3.jpg (real unit, front-left 3/4) and raw/photos-official/pioneer_mc_51c2c77024.png'},
  'underside': {'source': 'raw/internals/instrumentalparts_xdj-rx3_-_9.2_bottom_section.png', 'parts': ['4 rubber feet (VEB1349)', 'chassis DNK6704', 'base DNK6708', 'rear panels DAH3358 / DAH3361'],
                'note': 'no underside photo found; layout from the service exploded view only'},
  'top_plate_finish': 'deck plates and the MIC/USB strips are brushed dark grey metal-look; the mixer plate is near-black; the screen housing and wing are gloss black',
  'engine': {'body_color': '#151516', 'face_color': '#151516', 'top_color': '#232325', 'legend_color': '#e6e7ea', 'legend_dim_color': '#a4a4a8',
             'profile_yz': [[0, 51.0], [0, TOP], [D, TOP], [D, 38.0], [16.0, 38.0], [16.0, 51.0]], 'edge_round_mm': 0, 'skip_face_prints': True,
             'top_roughness': 0.74, 'top_metalness': 0.0, 'body_roughness': 0.55, 'body_metalness': 0.1,
             'note': 'model/extra.js replaces the extruded profile with rounded slabs, the lower box, the rear bay, the metal feet and the screen housing'}}

materials = [
  {'part': 'top plates (decks, MIC and USB strips)', 'material': T('metal-look brushed finish (likely painted / printed aluminium or plastic)', 'est'), 'finish': 'brushed dark grey', 'color': '#282828', 'color_src': ZT},
  {'part': 'mixer plate', 'material': T('plate, near-black', 'est'), 'finish': 'satin black', 'color': '#0b0b0b', 'color_src': ZT},
  {'part': 'chassis / slab sides', 'material': T('black housing (chassis DNK6704 and base DNK6708 are listed as separate parts)', 'pub', 'raw/pages/instrumentalparts_bottom-section.txt'), 'finish': 'matte black', 'color': '#151516', 'color_src': 'raw/photos-other/bonedo_06_Pioneer_XDJ-RX3.jpg'},
  {'part': 'screen housing and browse wing', 'material': T('gloss black plastic', 'photo', 'raw/photos-official/pioneer_mc_51c2c77024.png'), 'finish': 'gloss black', 'color': '#0b0b0c'},
  {'part': 'feet', 'material': T('metal-look cylinder on a rubber base (rubber foot VEB1349)', 'photo', 'raw/photos-other/bonedo_06_Pioneer_XDJ-RX3.jpg'), 'finish': 'satin silver', 'color': '#8c8d91'},
  {'part': 'knobs', 'material': T('black plastic, ribbed, white pointer; grey caps on TRIM; chrome ring on COLOR', 'photo', ZT), 'finish': 'black', 'color': '#18191b'},
  {'part': 'CUE / PLAY caps', 'material': T('metallic grey caps inside lit rings', 'photo', ZT), 'finish': 'brushed grey', 'color': '#7e7e7e'},
  {'part': 'performance pads', 'material': T('rubber pads, edge-lit RGB', 'photo', ZT), 'finish': 'dark centre, lit coloured rim', 'color': '#1a1a1b'},
  {'part': 'jog wheel', 'material': T('black top with fine rings, scalloped rim', 'photo', ZT), 'finish': 'satin black', 'color': '#252525'}]

specs = {
  'release': T('2021-11-09 (announced)', 'pub', NEWS), 'price_usd': T(2269, 'pub', PROD),
  'category': 'two-channel all-in-one DJ system (USB storage player + mixer)', 'decks': 2, 'channels': 2,
  'software': [T('rekordbox (export / USB, Link Export)', 'pub', PROD), T('Serato DJ Pro (hardware unlock)', 'pub', 'raw/pages/pioneerdj_news_2022_xdj-rx3-supports-serato-dj-pro.txt')],
  'screen': {'size': T('10.1 inch touch screen', 'pub', NEWS), 'resolution': T('1280 x 800 WXGA', 'pub', NEWS), 'touch': T('resistive', '3p', 'raw/pages/review_crossfader.txt')},
  'jog': {'diameter_mm': T(152.5, 'drw', M19, 'rotating part at the panel; recess 166.9; top about 136'), 'display': T('Color On Jog Display (LCD in the centre of each jog)', 'pub', NEWS),
          'feeling_adjust': T('JOG ADJUST knob sets the weight', 'pub', NEWS),
          'diameter_published_3p': [T(154, '3p', BON, '"das 154 mm grosse Jogwheel"')]},
  'pads': T('8 per deck, RGB, 4 pad modes (HOT CUE / BEAT LOOP / SLIP LOOP / BEAT JUMP) plus second modes (GATE CUE, BEAT LOOP 2, RELEASE FX, BEAT JUMP 2)', 'pub', MAN + '#page=76'),
  'fx': {'beat_fx': T(14, 'pub', NEWS), 'sound_color_fx': T(6, 'pub', NEWS), 'release_fx': T('8 types', 'pub', NEWS)},
  'faders': {'tempo_mm': T(100, '3p', BON), 'channel_mm': T(45, '3p', BON), 'crossfader_slot_mm': T(55.2, 'drw', M19), 'tempo_ranges': T('±6 / ±10 / ±16 / WIDE', 'pub', MAN + '#page=53')},
  'audio': {'sampling_rate_khz': T(44.1, 'pub', S122), 'converter_bits': T(24, 'pub', S122), 'frequency_response': T('20 Hz - 20 kHz', 'pub', S122),
            'sn_db': {'USB': 110, 'LINE': 94, 'PHONO': 83, 'AUX LINE': 94, 'AUX PORTABLE': 88, 'MIC': 81, 'c': 'pub', 'src': S122},
            'thd_pct': {'USB': 0.003, 'LINE': 0.006, 'PHONO': 0.020, 'c': 'pub', 'src': S122},
            'input_dbu': {'LINE': '-12 dBu / 47 kΩ', 'PHONO': '-52 dBu / 47 kΩ', 'AUX LINE': '-12 dBu / 47 kΩ', 'AUX PORTABLE': '-24 dBu / 47 kΩ', 'MIC': '-57 dBu / 3 kΩ', 'c': 'pub', 'src': S122},
            'output': {'MASTER1': '+6 dBu / 10 kΩ / 450 Ω or less; rated +25 dBu', 'MASTER2': '+2 dBu / 10 kΩ / 1 kΩ or less; rated +21 dBu', 'BOOTH': '+6 dBu / 10 kΩ / 530 Ω or less',
                       'PHONES': '+8 dBu / 32 Ω', 'c': 'pub', 'src': S122 + ', ' + S123},
            'crosstalk_db': {'LINE': 87, 'PHONO': 74, 'c': 'pub', 'src': S123},
            'channel_eq': T('HI / MID / LOW: -∞ to +6 dB (20 kHz / 1 kHz / 20 Hz)', 'pub', S123), 'mic_eq': T('HI / LOW: ±12 dB (10 kHz / 100 Hz)', 'pub', S123)},
  'power': {'supply': T('AC 110-240 V, 50/60 Hz, internal supply, IEC inlet', 'pub', S122), 'consumption_w': T(54, 'pub', S122), 'standby_w': T(0.3, 'pub', S122)},
  'operating': {'temperature': T('+5 to +35 °C', 'pub', S122), 'humidity': T('5-85 %, no condensation', 'pub', S122)},
  'usb': {'storage_ports': T('2 x USB-A (5 V / 1 A)', 'pub', S123), 'computer_port': T('1 x USB-B', 'pub', S123)},
  'box_contents': T(['power cord', 'USB cable', 'quick start guide', 'software licence notice', 'precautions for use', 'warranty (Europe only; elsewhere inside Precautions for Use)'], 'pub', MAN + '#page=7', 'operating instructions, What\'s in the box')}

io = [{'panel': 'rear', 'id': c['id'], 'type': c['style'], 'role': c['name'], 'count': 1} for c in RC]
io += [{'panel': 'front', 'id': c['id'], 'type': c['style'], 'role': c['name'], 'count': 1} for c in FRONT['controls']]
io += [{'panel': 'top', 'id': c['id'], 'type': c['style'], 'role': c['name'], 'count': 1} for c in C if c['type'] == 'socket']

internals = {
  'known': ['Assemblies from the service parts lists (Instrumental Parts): MAIN Assy DWX4531 (or DWX4707), SUBP DWX4540, AOUT DWX4543, MCJK DWX4544, UCOM DWX4542, HPJK DWX4549, '
            'JHDL / JHDR DWX4562 / DWX4563, PAD1 / PAD2 DWX4533 / DWX4534, LVMB DWX4539, MXRB DWX4547, DCK1 / DCK2 DWX4550 / DWX4555, TMP1 / TMP2 DWX4551 / DWX4558, '
            'PLAY1 / PLAY2 DWX4552 / DWX4559, CHF1 / CHF2 DWX4553 / DWX4554, CRFD DWX4536, USBA DWX4535, MTRM DWX4548, DKHD DWX4560, HPHD DWX4561, MUHD DWX4684.',
            'Mechanical: chassis DNK6704, base DNK6708, rear panels DAH3358 / DAH3361, rubber foot VEB1349, gasket / jog DEC3562, slider base DNK5851, shaft holder DNK5852, '
            'fader knob stopper DNK5888, crossfader knob DAA1326 (Knob/CFC), slider knobs DAC2685, power knob DAC2306.',
            'An LCD section (9.9) is referenced on the bottom section diagram but not published; service manual SM-XDJRX3 is sold (USB) and was not obtained.'],
  'sources': ['raw/pages/instrumentalparts_xdj-rx3-chassis-section.txt', 'raw/pages/instrumentalparts_bottom-section.txt', 'raw/pages/instrumentalparts_xdj-rx3-control-panel-section-1-3.txt',
              'raw/pages/instrumentalparts_xdj-rx3-control-panel-section-2-3.txt', 'raw/internals/'],
  'not_known': ['board layout and chip set (no teardown found)', 'LCD panel part number and touch controller', 'fader part numbers for this unit (CCW1024 is listed for the RX2)', 'jog sensor and bearing',
                'power supply board details'],
  'note': 'Part numbers come from a dealer parts site (3p); none was checked against the unit.'}

models_3d = {'exact': None, 'nearest': [{'name': 'Pioneer XDJ RX3 (3D scan)', 'url': 'https://sketchfab.com/3d-models/pioneer-xdj-rx3-93084c9866e34df2adece3324dd1cc25', 'owner': 'astens_ (Sketchfab)',
             'licence': 'CC BY 4.0', 'use': 'reference only; never imported, converted or traced'}],
             'searched': ['Sketchfab', 'GrabCAD (no results)', 'Thingiverse (error page)', 'CGTrader / TurboSquid / Printables / Free3D (403)'],
             'technique_refs': 'see /mnt/project-files/gear-builder/refs3d/TECHNIQUES.md'}

srcs = json.load(open(os.path.join(HERE, 'raw/sources.json')))
reference_files = [{k: e.get(k) for k in ['file', 'url', 'page_url', 'kind', 'view', 'source_type', 'owner', 'pixels', 'notes']} for e in srcs if e.get('file')]
for e in reference_files: e['file'] = 'raw/' + e['file'] if not e['file'].startswith('raw/') else e['file']
reference_links = [{k: e.get(k) for k in ['url', 'page_url', 'kind', 'owner', 'notes']} for e in srcs if not e.get('file')]

gaps = ['No underside photo: foot y positions are estimates (±10 mm); the lower box front edge (y 350) is an estimate.',
        'Rear connector bay depth (about 16 mm) is an estimate; the plan drawing hides it.',
        'No side (end) drawing or straight-on side photo: end-face lean (about 2 mm) and the housing rear slope come from the front/rear views and photos.',
        'Button and pad heights are estimates (the front view shows only knobs, faders, the jog and the screen housing in silhouette).',
        'Lit colours are as rendered by the maker; pad colours are set by software.',
        'No teardown and no service manual (SM-XDJRX3 is paid); internals are part numbers only.',
        'The screen shows our own generic drawing, not the maker UI; the on-jog display likewise.',
        'Printed legends are our own text placed from the drawing and render; the small scale numbers round the knobs and beside the faders are simplified.',
        'Exact depth disagrees by up to 3.1 mm between the drawing (466.4), the render (470.0) and the maker figure (469.5).']

# knob end legends: the unit prints them below-left and below-right of the knob (7 and 5 o'clock), not at its sides, so they become
# prints placed from the maker top render (offsets measured on the CH1 TRIM and MIC EQ knobs: about 0.95 r sideways, r + 2.4 mm down)
for c in C:
    sl = c.get('side_labels')
    if c['type'] == 'knob' and isinstance(sl, list) and len(sl) == 2:
        rs = (c.get('skirt_dia') or c['dia']) / 2; mic = c['section'] == 'mic'   # MIC strip: measured on the p.19 drawing (-12 at dx -8.2, dy +11.7)
        for k, (t, sx) in enumerate(zip(sl, (-1, 1))):
            cx, cy = c['x'] + sx * (1.0 if mic else 0.95) * rs, c['y'] + rs + (4.0 if mic else 2.4)
            PR.append({'id': f"{c['id']}.end_label_{k + 1}", 'kind': 'printed_text', 'rect': [round(cx - 6, 2), round(cy - 1.5, 2), round(cx + 6, 2), round(cy + 1.5, 2)],
                       'text': t, 'text_size': 1.6, 'color': '#d6d7da', 'c': 'drw' if mic else 'photo', 'src': M19 if mic else ZT, 'note': f"scale end legend of {c['id']}"})
        c['scale_end_labels'] = c.pop('side_labels')

d = {'schema_version': '1.1', 'id': 'xdj-rx3', 'generated': datetime.date.today().isoformat(),
     'identity': {'brand': 'Pioneer DJ', 'model': 'XDJ-RX3', 'maker': 'AlphaTheta Corporation (Pioneer DJ brand), Japan', 'category': 'all-in-one DJ system', 'decks': 2, 'mixer_channels': 2,
                  'year_released': T(2021, 'pub', NEWS, 'announced 9 November 2021'), 'item_no': None,
                  'naming': 'Show as "in the style of a 2-channel all-in-one DJ system"; never as the maker\'s or as affiliated.',
                  'sibling': 'XDJ-RX2 (predecessor, 7-inch screen)',
                  'variants': [{'note': 'No variant models were listed for this task. Regional power cords and labels differ (AXJ / SYXJ / CUXJ codes on the service diagram); the panel is the same as far as the saved sources show.',
                                'c': 'pub', 'src': 'raw/internals/instrumentalparts_xdj-rx3_-_9.2_bottom_section.png'}]},
     'coordinate_system': {'units': 'mm', 'top': 'origin at the rear-left corner of the main top face seen from above, DJ at the bottom; x right, y toward the DJ. The screen housing stands out behind the rear edge, so its controls have negative y.',
                           'front': 'x as on top, z up from the desk', 'rear': 'x in the unit frame; x_rear_view from the viewer\'s left when looking at the back; z up from the desk',
                           'left_panel': 'y as on top, z up from the desk', 'right_panel': 'y as on top, z up from the desk',
                           'heights': f'h is height above the top face; the top face is {TOP} mm above the desk. Controls on the screen glass and the browse wing carry base_z (height of their seat above the top face) and tilt_deg.',
                           'note': 'Right deck = left deck moved 468.01 mm right (not mirrored).'},
     'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party (in the saved page text)',
                         'drw': 'measured on the maker\'s vector drawings in the operating instructions rev C (p.19 top view scaled to the published 728.1 mm width; p.20 front and rear views, same scale check: height 118.4 mm)',
                         'photo': 'measured on the maker\'s orthographic top render (first on the zZounds 2300 x 1485 copy at 3.1589 px per mm, removed 2026-12-18; re-checked on the Long & McQuade 1750 x 1180 copy at 2.2414 px per mm) or a photo', 'est': 'estimate', 'mem': 'model memory, not checked'},
     'body': body, 'materials': materials, 'specs': specs, 'io': io,
     'top_panel': {'size_mm': [W, D], 'print_source': 'legends, frames and lines are our own text and shapes placed from the drawing and render; brand marks left blank',
                   'controls': C, 'panels_and_prints': PR, 'wells': WELLS},
     'left_panel': LEFT, 'right_panel': RIGHT, 'front_panel': FRONT,
     'rear_panel': {'size_mm': [W, TOP], 'controls': RC, 'prints': REAR_PRINTS,
                    'note': 'All rear I/O except the power button sits on a recessed plate under the slab (in_bay: true); the power button is on the slab rear face above the AC inlet.'},
     'internals': internals, 'models_3d': models_3d, 'reference_files': reference_files, 'reference_links': reference_links, 'gaps': gaps}
json.dump(d, open(os.path.join(HERE, 'dossier.json'), 'w'), indent=1, ensure_ascii=False)
import collections
print('top controls', len(C), dict(collections.Counter(c['type'] for c in C)))
print('rear', len(RC), 'front', len(FRONT['controls']), 'prints', len(PR), 'refs', len(reference_files), len(reference_links))
