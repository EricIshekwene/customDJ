"""Build xdj-az/dossier.json from the measurements taken on the maker's dimension drawing
(raw/manuals/XDJ-AZ_dimensions_drawing_addendum.pdf p.1: top, front, rear, left and right views, all vector, 1:1 in pt)
and the maker's orthographic top render. Numbers were read with tools/features.py, tools/circles.py, tools/near.py and
tools/tile.py (10 mm grid over the drawing) on work/dim.json.
Scale: 25.4/72 mm per pt (the drawing is 1:1). Check: the 895 dimension line spans 2537.007 pt = 895.00 mm.
Origin: rear-left corner of the top face (x 717.166 pt, y 1037.476 pt). Front view z = (3004.72 - pt) k, rear view
z = (pt - 175.74) k, right view z = (3965.669 - pt) k (desk = the feet's lowest line in each view).
usage: python3 -I tools/build_dossier.py   (run from the device folder; writes dossier.json)"""
import json, math, os, datetime, collections

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIM = 'raw/manuals/XDJ-AZ_dimensions_drawing_addendum.pdf#page=1'
MAN = 'raw/manuals/XDJ-AZ_DRI1936C_manual_EN.pdf'
HTML = 'raw/pages/alphatheta_html-manual_en_all-chapters.txt'
PARTS = 'raw/pages/alphatheta_html-manual_en_Part_names.txt'
SPEC = 'raw/pages/alphatheta_html-manual_en_Specifications.txt'
PROD = 'raw/pages/alphatheta_product_xdj-az.txt'
NEWS = 'raw/pages/alphatheta_news_meet-the-xdj-az.txt'
TOPR = 'raw/photos-official/alphatheta_XDJ-AZ_CGI_Top_3300x1990.webp'
BON = 'raw/pages/review_bonedo.txt'

W, D = 895.0, 443.0          # top face incl. its rounded edge band (drw: 895 and 443 dimensions)
TOP = 87.4                   # top face above the desk (drw: right view 87.4 dimension; front view 87.40)
DX = 590.0                   # right deck = left deck moved right by this (drw: every right-deck centre is +590.00)
TILT = 13.995                # screen glass tilt (drw, right view: front edge y 123.49 z 89.35, top edge y -51.52 z 132.97)
tT = math.tan(math.radians(TILT)); cT = math.cos(math.radians(TILT))
def glass_z(y): return 89.35 + (123.49 - y) * tT      # height of the sloped housing top above the desk at plan y

def T(v, c, src=None, note=None):
    d = {'v': v, 'c': c, 'src': src}
    if note: d['note'] = note
    return d

def conf(pos='drw', size='drw', h='est', tp=0.3, ts=0.3, th=1.5):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}

C = []
def add(id, section, type, name, x, y, src=DIM, cf=None, **kw):
    c = {'id': id, 'section': section, 'type': type, 'name': name, 'x': round(x, 2), 'y': round(y, 2)}
    c.update(kw); c['surface'] = 'top'; c['conf'] = cf or conf(); c['src'] = src; C.append(c); return c

# heights read on the right view (drw): strip knobs (MIC / MASTER) stand 17.7 mm, mixer knobs 20.4 mm, the jog top 18.15 mm
HK_STRIP, HK_MIX = 17.7, 20.4

# ------------------------------------------------------------------ MIC section (manual: MIC section, rear-left strip)
for n, y in [(1, 26.0), (2, 54.5)]:
    add(f'mic.on_{n}', 'mic', 'button', f'MIC {n} ON button', 76.75, y, dia=10.0, hole_dia=11.3, h=3.0, shape='round', style='round_ring_lit', light='#1260dd',
        ring_light={'inner_dia': 8.0, 'outer_dia': 10.6, 'color': '#1260dd'}, cap_text='ON', cap_color='#0b0b0c',
        manual_ref='MIC 1', function=f'MIC {n} on / off; MIC 1 ON held: push to talk', cf=conf(size='drw'))
    add(f'mic.clip_{n}', 'mic', 'led_meter', f'MIC {n} CLIP indicator', 120.05, y - 2.15, w=1.6, d=1.6, style='indicator',
        leds={'count': 1, 'pitch': 1, 'dia': 1.6, 'colors': ['#ff4b4b'], 'lit': 0}, light='#ff4b4b', manual_ref='MIC 3', function='lights when the mic input clips',
        cf=conf(size='drw', th=0.3))
    add(f'mic.signal_{n}', 'mic', 'led_meter', f'MIC {n} SIGNAL indicator', 120.05, y + 2.15, w=1.6, d=1.6, style='indicator',
        leds={'count': 1, 'pitch': 1, 'dia': 1.6, 'colors': ['#5ee86a'], 'lit': 1}, light='#5ee86a', manual_ref='MIC 3', function='lights with mic signal',
        cf=conf(size='drw', th=0.3))
    add(f'mic.level_{n}', 'mic', 'knob', f'MIC {n} LEVEL knob', 141.0, y, dia=11.0, skirt_dia=14.0, h=HK_STRIP, shape='round', style='knob_pointer_grey_cap',
        label='LEVEL', side_labels=['-∞', '0'], scale={'dots': 11}, manual_ref='MIC 4', function=f'MIC {n} level', cf=conf(h='drw', th=0.6))
    for band, x in [('LOW', 174.4), ('MID', 205.7), ('HI', 237.0)]:
        add(f'mic.{band.lower()}_{n}', 'mic', 'knob', f'MIC {n} EQ {band} knob', x, y, dia=13.8, skirt_dia=16.0, h=HK_STRIP, shape='round', style='knob_pointer',
            label=band, side_labels=['-12', '+12'], scale={'dots': 11, 'centre_mark': True}, manual_ref='MIC 5',
            function=f'MIC {n} {band} EQ, -12 to +12 dB', cf=conf(h='drw', th=0.6))
add('mic.talk_over', 'mic', 'button', 'TALK OVER button', 104.55, 40.25, dia=8.0, hole_dia=9.1, h=2.5, shape='round', style='round_unlit_led_dot', light='#f9615c',
    led_dot={'dia': 3.0, 'color': '#f9615c'}, legend='TALK OVER (printed)', manual_ref='MIC 2',
    function='talk over: lowers the other channels while the mic is used')
add('mic.quantize', 'deck_global', 'button', 'QUANTIZE (WAKE UP) button', 280.5, 40.25, dia=8.0, hole_dia=9.1, h=2.5, shape='round', style='round_unlit_led_dot', light='#fc6455',
    led_dot={'dia': 3.0, 'color': '#fc6455'}, label='QUANTIZE', shift_fn='WAKE UP', manual_ref='deck 15', function='quantize for the decks; wakes the unit from standby')

# ------------------------------------------------------------------ decks (manual: Deck section p.68, Jog wheel section p.74, Pads p.94)
PAD_TOP = ['#db6562', '#41c1cc', '#bfdf27', '#9585f1']; PAD_BOT = ['#58bf88', '#d8935f', '#4d89e4', '#c5bb41']   # maker top render, lit
def deck(n):
    s = f'deck_{"left" if n == 1 else "right"}'; ox = 0 if n == 1 else DX
    def a(id, name, x, y, **kw): return add(f'{s}.{id}', s, kw.pop('type', 'button'), name, x + ox, y, **kw)
    for id, nm, x, lab, sub, ref in [('in_cue', 'IN / CUE (IN ADJUST) button', 20.75, 'IN / CUE', 'IN ADJUST', 'deck 1'),
                                     ('out', 'OUT (OUT ADJUST) button', 46.25, 'OUT', 'OUT ADJUST', 'deck 2')]:
        a(id, nm, x, 98.0, dia=18.0, hole_dia=19.5, h=3.5, shape='round', style='round_ring_lit', light='#df8714', cap_color='#0b0b0c',
          ring_light={'inner_dia': 11.8, 'outer_dia': 16.8, 'color': '#f0901a'}, label=lab, shift_fn=sub, manual_ref=ref,
          function='set the loop in point / cue' if id == 'in_cue' else 'set the loop out point', cf=conf(size='drw', h='est', th=1.0))
    a('reloop_exit', 'RELOOP / EXIT button', 76.75, 98.0, dia=11.3, hole_dia=14.0, h=2.5, shape='round', style='round_unlit_led_dot', light='#ffb238',
      led_dot={'dia': 3.1, 'color': '#ffb238'}, label='RELOOP / EXIT', manual_ref='deck 3', function='return to the loop / leave it')
    for k, (x, lab) in enumerate([(136.0, '3' if n == 1 else '2'), (169.0, '1' if n == 1 else '4')]):
        a(f'deck_select_{lab}', f'DECK SELECT {lab} button', x, 98.0, w=13.65, d=8.15, hole={'w': 16.7, 'd': 11.2}, h=2.5, shape='rounded_rect', style='framed',
          light='#1a62e6', cap_text=lab, corner_r=1.0,
          manual_ref='deck 4', function=f'this deck section controls deck {lab}')
    a('call_prev', 'CUE / LOOP CALL ◄ button', 216.0, 98.0, dia=8.45, hole_dia=9.6, h=2.5, shape='round', style='round_icon', cap_icon='arrow_left',
      manual_ref='deck 5', function='call the previous cue / loop point')
    a('call_next', 'CUE / LOOP CALL ► button', 237.0, 98.0, dia=8.45, hole_dia=9.6, h=2.5, shape='round', style='round_icon', cap_icon='arrow_right',
      manual_ref='deck 5', function='call the next cue / loop point')
    a('delete', 'DELETE button', 260.5, 98.0, dia=10.9, hole_dia=13.8, h=2.5, shape='round', style='round_unlit', label='DELETE', manual_ref='deck 16',
      function='delete the called cue / loop point')
    a('memory', 'MEMORY button', 280.5, 98.0, dia=8.45, hole_dia=9.6, h=2.5, shape='round', style='round_unlit', label='MEMORY', manual_ref='deck 17',
      function='store a cue / loop point')
    a('beat_loop_4', '4 BEAT LOOP (1/2X) button', 20.75, 125.0, dia=12.5, hole_dia=14.0, h=2.5, shape='round', style='round_text', cap_text='4', shift_fn='1/2X', manual_ref='deck 6', function='4-beat auto loop; in a loop: halve it')
    a('beat_loop_8', '8 BEAT LOOP (2X) button', 46.25, 125.0, dia=12.5, hole_dia=14.0, h=2.5, shape='round', style='round_text', cap_text='8', shift_fn='2X', manual_ref='deck 6', function='8-beat auto loop; in a loop: double it')
    a('vinyl_speed_adjust', 'VINYL SPEED ADJUST button', 280.5, 125.0, dia=8.27, hole_dia=9.6, h=2.5, shape='round', style='round_unlit_led_dot', light='#fc6255',
      led_dot={'dia': 3.1, 'color': '#fc6255'}, manual_ref='jog 4', function='touch / release speed in vinyl mode on / off')
    a('jog_feel', 'JOG FEEL knob', 243.5, 139.7, type='knob', dia=13.0, h=12.0, shape='round', style='knob_pointer_fluted', label='JOG FEEL',
      side_labels=['LIGHT', 'HEAVY'], scale={'dots': 11}, manual_ref='jog 3', function='jog wheel weight', cf=conf(size='drw', h='est', tp=0.5, th=2.0))
    a('beat_jump_back', 'BEAT JUMP ◄ button', 20.75, 152.0, w=14.0, d=8.4, hole={'w': 15.5, 'd': 9.9}, h=2.5, shape='rounded_rect', style='plain_icon',
      cap_icon='arrow_left', cap_color='#2a2a2d', corner_r=1.0, manual_ref='deck 7', function='jump back by the set beat count')
    a('beat_jump_fwd', 'BEAT JUMP ► button', 46.25, 152.0, w=14.0, d=8.4, hole={'w': 15.5, 'd': 9.9}, h=2.5, shape='rounded_rect', style='plain_icon',
      cap_icon='arrow_right', cap_color='#2a2a2d', corner_r=1.0, manual_ref='deck 7', function='jump forward by the set beat count')
    a('jog_mode', 'VINYL (JOG MODE) button', 280.5, 152.0, w=15.5, d=7.5, hole={'w': 22.3, 'd': 14.3}, h=2.5, shape='rounded_rect', style='framed', light='#1459cf',
      cap_text='VINYL', label='JOG MODE', corner_r=1.0, manual_ref='jog 5', function='vinyl (scratch) or CDJ jog mode')
    a('slip', 'SLIP button', 20.75, 191.0, dia=8.27, hole_dia=9.6, h=2.5, shape='round', style='round_unlit_led_dot', light='#fe6356',
      led_dot={'dia': 3.1, 'color': '#fe6356'}, label='SLIP', manual_ref='deck 8', function='slip mode')
    a('beat_sync', 'BEAT SYNC (INST.DOUBLES) button', 272.5, 179.0, w=8.38, d=8.38, hole={'w': 10.6, 'd': 10.6}, h=2.5, shape='rounded_rect', style='framed',
      light='#e8e8ee', cap_text='BEAT\nSYNC', corner_r=0.8, manual_ref='deck 18', function='beat sync; with SHIFT instant doubles')
    a('master', 'MASTER button', 288.5, 179.0, w=8.38, d=8.38, hole={'w': 10.6, 'd': 10.6}, h=2.5, shape='rounded_rect', style='framed', light='#ffa302',
      cap_text='MASTER', corner_r=0.8, manual_ref='deck 19', function='make this deck the sync master')
    a('key_sync', 'KEY SYNC button', 280.5, 197.0, w=18.0, d=6.0, hole={'w': 19.65, 'd': 7.65}, h=2.5, shape='rounded_rect', style='framed', light='#1a60da',
      cap_text='KEY SYNC', corner_r=0.8, manual_ref='deck 20', function='match the key to the master deck', cf=conf(size='drw', ts=0.5))
    a('slip_rev', 'SLIP REV (REV) button', 20.75, 226.0, w=15.5, d=7.5, hole={'w': 22.3, 'd': 14.3}, h=2.5, shape='rounded_rect', style='framed', light='#e0413e',
      cap_text='SLIP REV', shift_fn='REV', corner_r=1.0, manual_ref='deck 9', function='slip reverse; with SHIFT plain reverse')
    a('tempo_range', 'TEMPO ±6 / ±10 / ±16 / WIDE button', 280.5, 261.5, dia=8.27, hole_dia=9.6, h=2.5, shape='round', style='round_unlit', manual_ref='deck 21', function='tempo slider range')
    a('master_tempo', 'MASTER TEMPO button', 280.5, 284.0, dia=8.27, hole_dia=9.6, h=2.5, shape='round', style='round_unlit_led_dot', light='#fa605a',
      led_dot={'dia': 3.1, 'color': '#fa605a'}, manual_ref='deck 22', function='key lock')
    a('shift', 'SHIFT (PAD INFO DISPLAY) button', 33.5, 277.0, w=14.0, d=6.0, hole={'w': 15.5, 'd': 7.5}, frame={'w': 22.3, 'd': 14.3}, h=2.5, shape='rounded_rect',
      style='framed', light='#c9c9cc', cap_text='SHIFT', corner_r=0.8, label='•• PAD INFO DISPLAY', manual_ref='deck 10 / pads 1',
      function='second functions; press twice: pad info on the jog display')
    for id, nm, x, y, ic, lab in [('track_search_prev', 'TRACK SEARCH |◄◄ button', 25.5, 305.0, 'arrow_left', 'TRACK SEARCH'),
                                  ('track_search_next', 'TRACK SEARCH ►►| button', 41.5, 305.0, 'arrow_right', None),
                                  ('search_rev', 'SEARCH ◄◄ button', 25.5, 329.0, 'arrow_left', 'SEARCH'), ('search_fwd', 'SEARCH ►► button', 41.5, 329.0, 'arrow_right', None)]:
        a(id, nm, x, y, dia=10.0, hole_dia=11.5, h=2.5, shape='round', style='round_icon', cap_icon=ic,
          manual_ref='deck 11' if 'track' in id else 'deck 12', function='previous / next track' if 'track' in id else 'fast search')
    a('cue', 'CUE button', 33.5, 366.0, dia=35.1, hole_dia=36.3, h=4.0, shape='round', style='transport_metal_cap', light='#ffb222', cap_color='#8d8e92', cap_text='CUE',
      ring_light={'inner_dia': 26.84, 'outer_dia': 31.6, 'color': '#ffa313'}, manual_ref='deck 13', function='cue', cf=conf(size='drw', h='est', th=1.5))
    a('play', 'PLAY / PAUSE button', 33.5, 412.0, dia=35.1, hole_dia=36.3, h=4.0, shape='round', style='transport_metal_cap', light='#42f371', cap_color='#8d8e92',
      cap_icon='play_pause', ring_light={'inner_dia': 26.84, 'outer_dia': 31.6, 'color': '#3ff06e'}, manual_ref='deck 14', function='play / pause',
      cf=conf(size='drw', h='est', th=1.5))
    a('tempo_reset', 'TEMPO RESET button', 246.5, 363.0, dia=10.9, hole_dia=13.8, h=2.5, shape='round', style='round_unlit',
      manual_ref='deck 23', function='return the tempo to 0 % regardless of the slider')
    a('tempo_reset_ind', 'Tempo Reset indicator', 259.5, 363.0, type='led_meter', w=4.85, d=1.45, style='indicator',
      leds={'count': 1, 'pitch': 1, 'shape': 'rect', 'w': 4.85, 'd': 1.45, 'colors': ['#4afe77'], 'lit': 1}, light='#4afe77', manual_ref='deck 23',
      function='lights while tempo reset is on', cf=conf(size='drw', th=0.3))
    a('tempo', 'TEMPO slider', 280.5, 363.0, type='pitch_fader', slot={'x': 280.5 + ox, 'y0': 309.8, 'y1': 416.2, 'w': 2.0},
      cap={'w': 18.0, 'd': 19.45, 'h': 15.0, 'color': '#77787c', 'finish': 'satin metal-look grey with dark grip grooves and a white centre line', 'line_color': '#f2f2f4'},
      well={'rect': [268.15 + ox, 298.65, 292.85 + ox, 427.35], 'r': 3.0},
      scale={'x0': 264.25 + ox, 'x1': 266.75 + ox, 'y0': 312.84, 'y1': 414.25, 'dot_count': 26, 'pitch_mm': 4.06, 'legends': ['−', '0', '+'], 'style': 'dots', 'dot_mm': 0.9},
      travel_mm=None, h=15.0, shape='slot', style='pitch_100', orientation='vertical',
      travel_note='slot 106.4 mm long (drw); the printed dot scale spans 101.4 mm; travel is not published', manual_ref='deck 24',
      function='tempo; minus at the rear, plus toward the DJ', cf=conf(h='est', th=2.0))
    for k, (lab, sub, col) in enumerate([('HOT CUE', 'GATE CUE', '#f5f3ff'), ('BEAT LOOP', 'BEAT LOOP 2', '#f6a732'), ('SLIP LOOP', 'KEY SHIFT', '#1c67e7'),
                                         ('BEAT JUMP', 'BEAT JUMP 2', '#e74a4b')]):
        a('pad_mode_' + lab.lower().replace(' ', '_'), f'{lab} ({sub}) pad mode button', 104.5 + 32 * k, 351.0, w=25.5, d=5.5, hole={'w': 27.5, 'd': 7.5}, h=2.0,
          shape='rounded_rect', style='framed', light=col, cap_text=lab, shift_fn=sub, corner_r=0.8, label='– CALL' if k == 0 else None, manual_ref='pads 2', function=f'pad mode: {lab.lower()}; press again: {sub.lower()}')
    for r, (y, cols) in enumerate([(380.0, PAD_TOP), (412.0, PAD_BOT)]):
        for k in range(4):
            a(f'pad{r * 4 + k + 1}', f'Performance pad {r * 4 + k + 1}', 104.5 + 32 * k, y, type='performance_pad', w=25.9, d=25.9, h=3.0, hole={'w': 27.6, 'd': 27.6},
              top={'w': 23.46, 'd': 23.46}, corner_r=1.6, shape='rounded_rect', style='pad_rgb_edge_lit', light='RGB', photo_color=cols[k], top_color='#111112',
              rim_mm=1.2, manual_ref='pads 3', function='performance pad (function set by the pad mode)', cf=conf(size='drw', h='est', th=1.0))
    a('jog', 'Jog wheel with jog display', 152.5, 226.0, type='jog_wheel', dia=205.8, top_dia=172.0, recess_dia=220.0, h=18.15, hub_dia=71.5, display_dia=50.0,
      shape='round', style='jog_scalloped_display', scallops=24, scallop_len_mm=17.7, scallop_ring_r=94.7, top_finish='grooved', top_color='#0b0b0c',
      rim_color='#2e2e30', ring_count=48, hub_color='#060607', display_accent='#2b8cff', chrome_ring={'inner_dia': 172.0, 'outer_dia': 174.3},
      profile={'wall': {'r': 102.9, 'z0': 0, 'z1': 8.5}, 'scallop_ring': {'r0': 102.9, 'z0': 8.5, 'r1': 88.8, 'z1': 15.0},
               'top': {'r': 86.0, 'z': 18.15}, 'c': 'drw', 'src': DIM,
               'note': 'front and right views: vertical wall to z 95.9, sloped ring with 24 oval finger scallops (r 94.7) up to z 102.4 at r 88.8, '
                       'then a chrome edge ring and the flat grooved top (dia 172) at z 105.55 above the desk'},
      top_print={'legends_upper': ['SLIP', 'MODE', 'VINYL'], 'legends_lower': ['SYNC', 'BEAT SYNC', 'MASTER'], 'ring_outer_dia': 71.5, 'ring_inner_dia': 50.0,
                 'band_d': 28.0, 'note': 'black printed ring round the jog display, legends in white; the display shows a horizontal band (drw)'},
      dia_check=T(206, 'pub', PROD, 'Jog Wheel 206 mm; the drawing gives 205.8 mm (-0.1 %)'),
      touch='touch-sensitive top', manual_ref='jog 1-2', function='scratch / bend / search; the jog display shows the playhead and mode',
      cf={'pos': 'drw', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 0.3, 'size': 0.5, 'h': 0.8}})
deck(1); deck(2)

# ------------------------------------------------------------------ mixer (manual: Channel / Master section p.104, Headphones p.109, Sound Color FX p.116, Beat FX p.120)
def mx(id, name, x, y, **kw): return add('mixer.' + id, 'mixer', kw.pop('type', 'knob'), name, x, y, **kw)
STRIPS = [(3, 369.5), (1, 412.5), (2, 455.5), (4, 498.5)]
METER_COLS = ['#ff3b3b', '#ffb02a', '#ffb02a', '#ffd23a', '#ffd23a'] + ['#3fe05a'] * 10
for ch, x in STRIPS:
    mx(f'trim_{ch}', f'CH{ch} TRIM knob', x, 150.0, dia=11.0, skirt_dia=14.0, h=HK_MIX, shape='round', style='knob_pointer_grey_cap', cap_color='#8a8a8d',
       label='TRIM', side_labels=['-∞', '+9'], scale={'dots': 11}, manual_ref='mixer 1', function=f'channel {ch} input gain', cf=conf(h='drw', th=0.8))
    for band, y in [('HI', 179.6), ('MID', 210.1), ('LOW', 240.6)]:
        mx(f'eq_{band.lower()}_{ch}', f'CH{ch} EQ/ISO {band} knob', x, y, dia=13.8, skirt_dia=16.0, h=HK_MIX, shape='round', style='knob_pointer_ring',
           label=band, side_labels=['-26', '+6'], scale={'dots': 11, 'centre_mark': True}, manual_ref='mixer 4', function=f'channel {ch} {band} EQ / isolator, -26 to +6 dB',
           cf=conf(h='drw', th=0.8))
    mx(f'color_{ch}', f'CH{ch} COLOR knob (Sound Color FX)', x, 279.15, dia=17.0, skirt_dia=19.4, h=HK_MIX, shape='round', style='knob_pointer_ring',
       label='COLOR', side_labels=['LOW', 'HI'], scale={'arc': True, 'arc_r': 12.4, 'centre_mark': True}, manual_ref='mixer 5 / sound color fx 3',
       function='Sound Color FX amount for this channel', cf=conf(size='photo', h='drw', ts=1.0, th=0.8), src=TOPR)
    mx(f'cue_{ch}', f'CH{ch} CUE button', x, 304.1, type='button', w=19.41, d=8.41, hole={'w': 20.6, 'd': 9.6}, h=2.5, shape='rounded_rect', style='lit_full',
       light='#fe9607', cap_text='CUE', corner_r=1.0, manual_ref='mixer 6', function=f'headphone cue for channel {ch}')
    mx(f'meter_{ch}', f'CH{ch} level indicator', x - 18.0, 210.1, type='led_meter', w=4.0, d=76.4, orientation='vertical', style='led_bar',
       leds={'count': 15, 'pitch': 5.0, 'y0': 175.1, 'shape': 'rect', 'w': 2.2, 'd': 3.6, 'colors': METER_COLS, 'lit': 9},
       window={'rect': [x - 20.0, 171.9, x - 16.0, 248.3], 'color': '#060607'}, manual_ref='mixer 3', function=f'channel {ch} level (pre-fader)',
       cf=conf(size='drw', pos='drw', h='est', th=0.5), led_note='15 segments read off the maker top render (red top, 4 amber, 10 green); window from the drawing')
    mx(f'fader_{ch}', f'CH{ch} channel fader', x, 355.6, type='channel_fader', slot={'x': x, 'y0': 330.1, 'y1': 381.1, 'w': 3.0},
       travel_mm=44.0, travel_conf=T(44.0, 'drw', DIM, 'printed scale 10..0 spans 44.0 mm (4.40 mm pitch); travel not published'),
       cap={'w': 20.8, 'd': 9.0, 'h': 14.0, 'color': '#1d1d1f', 'finish': 'black with a white centre line', 'line_color': '#f2f2f4'},
       scale={'x0': x - 13.0, 'x1': x + 13.0, 'y0': 333.6, 'y1': 377.6, 'tick_count': 11, 'pitch_mm': 4.40, 'legends': ['10', '9', '8', '7', '6', '5', '4', '3', '2', '1', '0']},
       h=14.0, shape='slot', style='fader_flat', label=None, orientation='vertical', manual_ref='mixer 7', function=f'channel {ch} level',
       cap_position_note='drawn at mid travel (the drawing shows 0, the render about 5)', cf=conf(h='est', th=2.0))
mx('mixer_settings', 'MIXER SETTINGS button', 324.5, 157.5, type='button', w=13.0, d=6.65, hole={'w': 15.5, 'd': 9.15}, h=2.5, shape='rounded_rect', style='framed',
   light='#d8d8dc', cap_symbol='gear', corner_r=0.8, manual_ref='mixer 2', function='open the mixer settings screen')
for lab, x, y in [('SPACE', 314.8, 209.6), ('DUB ECHO', 334.2, 209.6), ('CRUSH', 314.8, 230.1), ('SWEEP', 334.2, 230.1), ('NOISE', 314.8, 250.6), ('FILTER', 334.2, 250.6)]:
    mx('scfx_' + lab.lower().replace(' ', '_'), f'SOUND COLOR FX {lab} button', x, y, type='button', w=13.0, d=6.65, hole={'w': 15.5, 'd': 9.15}, h=2.5,
       shape='rounded_rect', style='framed', light='#e8e8f2', cap_text=lab.replace(' ', '\n'), corner_r=0.8, manual_ref='sound color fx 1', function=f'Sound Color FX: {lab.lower()}')
mx('scfx_parameter', 'Sound Color FX PARAMETER knob', 324.5, 279.1, dia=13.5, skirt_dia=16.0, h=HK_MIX, shape='round', style='knob_pointer', label='PARAMETER',
   side_labels=['MIN', 'MAX'], scale={'dots': 11}, manual_ref='sound color fx 2', function='Sound Color FX parameter', cf=conf(h='drw', th=0.8))
mx('hp_link_cue', 'LINK CUE button', 324.5, 313.35, type='button', w=13.0, d=6.65, hole={'w': 15.5, 'd': 9.15}, h=2.5, shape='rounded_rect', style='framed',
   light='#de8a1e', cap_text='LINK\nCUE', corner_r=0.8, manual_ref='headphones 1', function='link cue')
mx('hp_mix', 'Headphones MIX knob', 324.5, 339.0, dia=13.8, skirt_dia=16.0, h=HK_MIX, shape='round', style='knob_pointer', label='MIX', side_labels=['CUE', 'MASTER'],
   scale={'dots': 11}, manual_ref='headphones 2', function='cue / master balance in the headphones', cf=conf(h='est', th=1.5))
mx('hp_level', 'Headphones LEVEL knob', 324.5, 374.0, dia=13.8, skirt_dia=16.0, h=HK_MIX, shape='round', style='knob_pointer', label='LEVEL', side_labels=['-∞', '0'],
   scale={'dots': 11}, manual_ref='headphones 3', function='headphone level', cf=conf(h='est', th=1.5))
mx('crossfader', 'Crossfader', 434.0, 417.5, type='crossfader', slot={'y': 417.5, 'x0': 406.4, 'x1': 461.6, 'w': 3.0}, slot_length_mm=55.2,
   travel_conf=T(43.4, 'drw', DIM, 'slot 55.2 mm minus the 11.8 mm cap; travel not published'),
   cap={'w': 11.8, 'd': 18.8, 'h': 14.0, 'color': '#b9bbc0', 'finish': 'chrome-look grey with dark grip lines', 'line_color': '#2a2a2c'}, h=14.0, shape='slot',
   style='fader_flat', orientation='horizontal', end_legends=['‹A', 'B›'], manual_ref='mixer 8', function='crossfade between A and B',
   cap_position_note='drawn at the centre (the drawing shows it at A)', cf=conf(h='est', th=2.0))
# Beat FX
mx('xpad', 'X-PAD touch strip', 558.0, 157.5, type='touch_strip', w=64.3, d=9.5, frame={'w': 65.5, 'd': 10.7}, style='touch_strip_segments', light='#3a6ff0',
   leds={'count': 6}, manual_ref='beat fx 1', function='touch to set the Beat FX beat value and switch it on',
   segment_x=[534.25, 543.75, 553.25, 562.75, 572.25, 581.75], cf=conf(size='drw', h='est', th=0.5))
mx('beat_left', 'BEAT ◄ button', 540.8, 181.8, type='button', w=15.6, d=6.6, hole={'w': 17.2, 'd': 8.2}, h=2.5, shape='rounded_rect', style='plain_icon',
   cap_icon='arrow_left', cap_color='#2a2a2d', corner_r=0.8, manual_ref='beat fx 2', function='Beat FX beat value down')
mx('beat_right', 'BEAT ► button', 575.2, 181.8, type='button', w=15.6, d=6.6, hole={'w': 17.2, 'd': 8.2}, h=2.5, shape='rounded_rect', style='plain_icon',
   cap_icon='arrow_right', cap_color='#2a2a2d', corner_r=0.8, manual_ref='beat fx 2', function='Beat FX beat value up')
mx('auto_tap', 'AUTO / TAP button', 538.6, 201.8, type='button', dia=7.47, hole_dia=9.4, h=2.5, shape='round', style='round_unlit',
   manual_ref='beat fx 3', function='switch the BPM measuring mode (auto / tap)')
mx('tap', 'TAP button', 558.02, 199.22, type='button', dia=13.0, hole_dia=16.3, h=3.0, shape='round', style='round_ring_lit', light='#1dab3e', cap_color='#0b0b0c',
   cap_text='TAP', ring_light={'inner_dia': 10.6, 'outer_dia': 13.0, 'color': '#2ad152'}, manual_ref='beat fx 4', function='tap the BPM')
mx('fx_quantize', 'FX QUANTIZE button', 577.4, 201.8, type='button', dia=7.47, hole_dia=9.4, h=2.5, shape='round', style='round_unlit_led_dot', light='#ff5a52',
   led_dot={'dia': 4.94, 'color': '#ff5a52'}, manual_ref='beat fx 11', function='quantize for Beat FX')
for k, (lab, x) in enumerate([('LOW', 538.5), ('MID', 558.0), ('HI', 577.5)]):
    mx(f'fx_freq_{lab.lower()}', f'FX FREQUENCY {lab} button', x, 224.2, type='button', w=12.6, d=7.8, hole={'w': 14.7, 'd': 10.0}, h=2.5, shape='rounded_rect',
       style='framed', light='#0e5fed', cap_text=lab, corner_r=0.8, manual_ref='beat fx 5',
       function=f'Beat FX frequency band {lab} on / off', cf=conf(size='drw', ts=0.6))
mx('beat_fx_select', 'BEAT FX selector', 558.0, 259.6, type='rotary_switch', dia=13.5, skirt_dia=16.0, h=HK_MIX, shape='round', style='selector_pointer',
   positions=['DELAY', 'ECHO', 'PING PONG', 'SPIRAL', 'HELIX', 'REVERB', 'FLANGER', 'PHASER', 'FILTER', 'TRIPLET FILTER', 'TRANS', 'ROLL', 'TRIPLET ROLL', 'MOBIUS'],
   manual_ref='beat fx 6', function='choose one of 14 Beat FX', cf=conf(h='est', th=1.5))
for k, (lab, x) in enumerate([('3', 534.0), ('1', 550.0), ('2', 566.0), ('4', 582.0)]):
    mx(f'ch_select_{lab}', f'CH SELECT {lab} button', x, 294.85, type='button', w=10.0, d=6.0, hole={'w': 11.5, 'd': 7.5}, h=2.5, shape='rounded_rect',
       style='framed', light='#0e59e3', cap_text=lab, corner_r=0.8, manual_ref='beat fx 7', function=f'apply Beat FX to channel {lab}')
for k, (lab, x) in enumerate([('MIC', 534.0), ('CF.A', 550.0), ('CF.B', 566.0), ('MST', 582.0)]):
    mx(f'ch_select_{lab.lower().replace(".", "")}', f'CH SELECT {lab} button', x, 313.35, type='button', w=10.0, d=6.0, hole={'w': 11.5, 'd': 7.5}, h=2.5,
       shape='rounded_rect', style='framed', light='#0d5be2', cap_text=lab, corner_r=0.8, manual_ref='beat fx 7',
       function=f'apply Beat FX to {lab}')
mx('fx_time', 'Beat FX TIME knob', 558.0, 339.0, dia=13.5, skirt_dia=16.0, h=HK_MIX, shape='round', style='knob_knurled_no_pointer', label='TIME',
   manual_ref='beat fx 8', function='Beat FX time', cf=conf(h='est', th=1.5))
mx('fx_level_depth', 'Beat FX LEVEL / DEPTH knob', 558.0, 374.0, dia=13.8, skirt_dia=16.0, h=HK_MIX, shape='round', style='knob_pointer', label='LEVEL / DEPTH',
   side_labels=['MIN', 'MAX'], scale={'dots': 11}, manual_ref='beat fx 9', function='Beat FX level / depth', cf=conf(h='est', th=1.5))
mx('fx_on_off', 'Beat FX ON / OFF button', 558.0, 412.0, type='button', dia=22.5, hole_dia=24.0, h=3.0, shape='round', style='round_ring_lit', light='#0961f2',
   cap_color='#0b0b0c', ring_light={'inner_dia': 15.4, 'outer_dia': 18.3, 'color': '#1a6dff'}, label='ON / OFF', manual_ref='beat fx 10', function='Beat FX on / off')

# ------------------------------------------------------------------ master, booth, USB (rear-right strip)
def ms(id, name, x, y, **kw): return add(id, kw.pop('section', 'master'), kw.pop('type', 'knob'), name, x, y, **kw)
ms('master.level', 'MASTER LEVEL knob', 659.0, 26.0, dia=11.0, skirt_dia=14.0, h=HK_STRIP, shape='round', style='knob_pointer_grey_cap', label='LEVEL', side_labels=['-∞', '+5dB'],
   scale={'dots': 11}, manual_ref='mixer 9', function='master output level', cf=conf(h='drw', th=0.6))
for lab, yy in [('L', 19.94), ('R', 32.05)]:
    ms(f'master.meter_{lab.lower()}', f'Master level indicator {lab}', 719.26, yy, type='led_meter', w=74.35, d=1.3, orientation='horizontal', style='led_bar',
       leds={'count': 11, 'pitch': 7.0, 'shape': 'rect', 'w': 4.35, 'd': 1.3, 'colors': ['#3fe05a'] * 7 + ['#ffb02a'] * 3 + ['#ff3b3b'], 'lit': 8,
             'scale_db': [-24, -18, -15, -12, -9, -6, -3, 0, 3, 6, 9]}, manual_ref='mixer 10 / 11', function=f'master {lab} level',
       leds_note='11 LEDs from x 684.26 to 754.26 (7.0 mm pitch), centred on x; window 91.8 x 19.8 at (720.25, 26.0) is a print', cf=conf(size='drw', h='est', th=0.5))
ms('master.cue', 'MASTER CUE button', 659.0, 54.5, type='button', w=19.4, d=8.4, hole={'w': 20.6, 'd': 9.6}, h=2.5, shape='rounded_rect', style='lit_full', light='#ff9a0a',
   cap_text='CUE', corner_r=1.0, manual_ref='mixer 6', function='headphone cue for the master')
for band, x in [('LOW', 689.0), ('MID', 719.0), ('HI', 749.0)]:
    ms(f'master.eq_{band.lower()}', f'Master EQ {band} knob', x, 54.5, dia=13.8, skirt_dia=16.0, h=HK_STRIP, shape='round', style='knob_pointer', label=band,
       side_labels=['-26', '+6'], scale={'dots': 11, 'centre_mark': True}, manual_ref='mixer 12', function=f'master {band} EQ, -26 to +6 dB', cf=conf(h='drw', th=0.6))
ms('booth.level', 'BOOTH LEVEL knob', 784.0, 54.5, section='booth', dia=11.0, skirt_dia=14.0, h=HK_STRIP, shape='round', style='knob_pointer_grey_cap',
   side_labels=['-∞', '0'], scale={'dots': 11}, manual_ref='booth 1', function='booth output level', cf=conf(h='drw', th=0.6))
for k, x in enumerate([819.0, 862.5]):
    ms(f'usb.port_{k + 1}', f'USB {k + 1} port (USB-A, storage)', x, 25.39, section='usb', type='socket', w=17.84, d=13.62, style='usb_a', opening={'w': 12.5, 'hgt': 5.1},
       well={'w': 17.84, 'd': 13.62}, legend=f'USB {k + 1} / 5 V ⎓ 1 A (printed)', manual_ref='USB 1', function='USB storage device (5 V / 1 A)',
       cf=conf(size='drw', h='est'))
    ms(f'usb.indicator_{k + 1}', f'USB {k + 1} indicator', x, 41.0, section='usb', type='led_meter', w=9.61, d=1.61, style='indicator',
       leds={'count': 1, 'pitch': 1, 'shape': 'rect', 'w': 9.61, 'd': 1.61, 'colors': ['#ff6055'], 'lit': 1}, light='#ff6055', manual_ref='USB 2',
       function='lights / blinks while the USB device is in use', cf=conf(size='drw', th=0.3))
    ms(f'usb.stop_{k + 1}', f'USB {k + 1} STOP button', x, 54.5, section='usb', type='button', dia=7.95, hole_dia=9.2, h=2.5, shape='round', style='round_unlit',
       manual_ref='USB 3', function=f'stop using USB {k + 1} before removing the device')

# ------------------------------------------------------------------ touchscreen and browse section on the sloped housing top (manual: Browse section)
# The housing top is one plane tilted 14.0 deg toward the DJ: front edge y 123.49 at z 89.35, top edge y -51.52 at z 132.97 (right view).
# Controls on it carry base_z (plane height at their plan y minus the top face height) and tilt_deg; x, y are plan positions.
gl_front, gl_rear = 123.49, -31.58               # glass panel in plan (drw): x 311.93..555.72
d_slope = (gl_front - gl_rear) / cT; y_disp = gl_front - d_slope / 2
act = (-18.62, 113.5)                             # active area in plan (drw): x 325.27..542.65
s_front = (gl_front - act[1]) / cT; s_rear = (gl_front - act[0]) / cT; s_d = s_rear - s_front; s_y = gl_front - (s_front + s_rear) / 2
add('screen.display', 'screen', 'display', '10.1-inch capacitive touchscreen', 433.82, round(y_disp, 2), w=243.8, d=round(d_slope, 2),
    plan={'x0': 311.93, 'x1': 555.72, 'y0': gl_rear, 'y1': gl_front, 'note': 'glass panel seen from above (drw)'},
    screen={'x': 433.96, 'y': round(s_y, 2), 'w': 217.38, 'd': round(s_d, 2), 'plan_y0': act[0], 'plan_y1': act[1], 'plan_d': round(act[1] - act[0], 2)},
    tilt_deg=TILT, raise_mm=round(89.35 - TOP, 2), housing={'w': 292.0, 'd': 191.07, 'color': '#0c0c0d', 'plan_x0': 302.0, 'plan_x1': 594.0, 'plan_y0': -60.07, 'plan_y1': 131.0},
    style='lcd_touch_tilted', accent='#2f8cff', label=None, diagonal_in=T(10.1, 'pub', PROD), touch=T('capacitive', 'pub', PROD),
    resolution=T('not published; the GUI screenshots are 1280 x 800', 'est', 'raw/photos-official/alphatheta_XDJ-AZ_GUI_Main-screen_WAVEFORM_1280x800.jpg'),
    notes='y and d are along the tilted glass (the engine pivots the glass about its front edge, plan y 123.49, z 89.35). Active area in plan x 325.27..542.65, '
          'y -18.62..113.5: 217.38 x 132.12 mm in plan, 217.38 x 136.16 along the slope; a 10.1-inch 16:10 panel is 217.5 x 135.9 mm. '
          'The screen cannot be tilted (bonedo).', manual_ref='browse 1 (touchscreen)', function='browse, waveforms, settings; touch',
    cf=conf(h='drw', tp=0.3, ts=0.3, th=0.5))
def on_glass(id, name, x, y, lift=0.4, **kw):
    return add('browse.' + id, 'browse', kw.pop('type', 'button'), name, x, y, base_z=round(glass_z(y) - TOP + lift, 2), tilt_deg=TILT, on_glass=True, **kw)
for k, (lab, x) in enumerate([('SOURCE', 344.0), ('BROWSE', 380.0), ('TAG LIST', 416.0), ('PLAYLIST', 452.0), ('SEARCH', 488.0), ('MENU', 524.0)]):
    on_glass(lab.lower().replace(' ', '_'), f'{lab} button', x, -38.53, w=27.0, d=7.0, h=1.6, shape='rounded_rect', style='plain_text', cap_text=lab,
             cap_color='#2c2c30', corner_r=1.0, manual_ref=f'browse {k + 2}', function={'SOURCE': 'source screen', 'BROWSE': 'track browser', 'TAG LIST': 'tag list',
             'PLAYLIST': 'playlists', 'SEARCH': 'search screen', 'MENU': 'menu / utility'}[lab], cf=conf(h='drw', ts=0.3, th=0.5))
on_glass('back', 'BACK button', 567.3, -5.8, w=15.4, d=16.0, h=2.0, shape='ring_sector', style='plain_text', cap_text='BACK', cap_color='#2a2a2d', corner_r=1.5,
         manual_ref='browse 8', function='back one level', cf=conf(size='drw', ts=1.0, h='est'))
on_glass('tag_track', 'TAG TRACK / REMOVE button', 583.5, -5.8, w=15.4, d=16.0, h=2.0, shape='ring_sector', style='plain_text', cap_text='TAG TRACK\n/ REMOVE',
         cap_color='#2a2a2d', corner_r=1.5, manual_ref='browse 9', function='add the track to the tag list; with SHIFT remove it', cf=conf(size='drw', ts=1.0, h='est'))
on_glass('rotary_selector', 'Rotary selector (push)', 575.32, 24.13, type='encoder', dia=15.0, ring_dia=27.0, h=14.3, shape='round', style='encoder_large_ring',
         ring={'dia': 27.0, 'finish': 'dished black ring'}, manual_ref='browse 10', function='turn: scroll; push: enter / load',
         notes='base centre at plan y 24.13 (centre of the 27.0 mm ring); the knob top shows 3.45 mm toward the DJ in the top view (y 27.58), '
               'so it stands 14.3 mm off the 14 deg glass plane', cf=conf(h='drw', th=1.0))
on_glass('track_filter', 'TRACK FILTER / EDIT button', 567.1, 52.0, w=14.5, d=15.5, h=2.0, shape='ring_sector', style='plain_text', cap_text='TRACK\nFILTER',
         shift_fn='EDIT', cap_color='#2a2a2d', corner_r=1.5, manual_ref='browse 12', function='track filter; with SHIFT edit it', cf=conf(size='drw', ts=1.0, h='est'))
on_glass('shortcut', 'SHORTCUT button', 583.5, 52.0, w=14.5, d=15.5, h=2.0, shape='ring_sector', style='plain_text', cap_text='SHORT\nCUT', cap_color='#2a2a2d',
         corner_r=1.5, manual_ref='browse 11', function='shortcut screen', cf=conf(size='drw', ts=1.0, h='est'))
for k, (x, y) in enumerate([(567.72, 88.68), (582.92, 88.68), (567.72, 108.18), (582.92, 108.18)]):
    on_glass(f'load_{k + 1}', f'LOAD {k + 1} button', x, y, w=9.4, d=8.3, hole={'w': 11.31, 'd': 10.0}, h=2.0, shape='rounded_rect', style='framed', light='#2466d8',
             cap_text=str(k + 1), corner_r=0.8, glass_legend={'above': 'LOAD', 'below': '•• INST.DOUBLES'} if k == 0 else None, manual_ref='browse 13',
             function=f'load the selected track to deck {k + 1}; press twice: instant doubles')

for c in C:
    if c['type'] == 'button' and c.get('hole_dia') and c.get('dia'):
        g = round((c['hole_dia'] - c['dia']) / 2 + 2.0, 2); c['label_gap_mm'] = g; c['sublabel_gap_mm'] = g
    elif c['type'] in ('button', 'performance_pad') and isinstance(c.get('hole'), dict) and c.get('d'):
        g = round((c.get('frame', c['hole'])['d'] - c['d']) / 2 + 2.0, 2); c['label_gap_mm'] = g; c['sublabel_gap_mm'] = g
C[:] = [{k: v for k, v in c.items() if v is not None} for c in C]

# ------------------------------------------------------------------ printed layer (our own redraw from the drawing; brand marks left blank)
PR = []
def P(id, kind, c='drw', src=DIM, **kw):
    p = {'id': id, 'kind': kind}; p.update(kw); p['c'] = c; p['src'] = src; PR.append(p); return p
def txt(id, rect, text, size=None, color='#e6e7ea', **kw):
    q = dict(rect=[round(v, 2) for v in rect], text=text, color=color); q.update(kw)
    if size: q['text_size'] = size
    return P(id, 'printed_text', **q)
def line(id, rect, color='#c9c9cc'): return P(id, 'printed_line', rect=[round(v, 2) for v in rect], color=color)
def frame(id, rect, color='#8f8f93', r=1.0, **kw): return P(id, 'printed_frame', rect=[round(v, 2) for v in rect], color=color, r=r, line_mm=0.4, **kw)
def well(id, rect, r=1.5, edge='#5c5c60'):  # black recessed well with a grey rim, as on the maker render
    P(id + '_fill', 'printed_fill', rect=[round(v, 2) for v in rect], color='#0c0c0d', r=r); frame(id, rect, edge, r)
def tag(id, cx, cy, w, h, text, style='fill', size=1.9):  # small boxed legend (second function)
    R4 = [round(cx - w / 2, 2), round(cy - h / 2, 2), round(cx + w / 2, 2), round(cy + h / 2, 2)]
    if style == 'fill': P(id, 'printed_box', rect=R4, color='#8e8f93', text=text, text_color='#151517', text_size=size, r=0.5)
    elif style == 'dark': P(id, 'printed_box', rect=R4, color='#4e4f53', text=text, text_color='#f0f0f2', text_size=size, r=0.5)
    else: frame(id + '_frame', R4, '#c9c9cc', 0.5); txt(id, R4, text, size)

P('brand.maker_logo', 'brand_mark', rect=[16.0, 28.0, 52.0, 60.0], note='maker logo and name (rear-left): never drawn')
P('brand.partner_logos', 'brand_mark', rect=[596.0, 28.0, 646.0, 54.0], note='two software-partner logos (rear-right): never drawn')
P('brand.model_name', 'brand_mark', rect=[306.0, 419.0, 345.0, 433.0], note='model name printed on the mixer (front-left): never drawn')
P('brand.housing_logo', 'brand_mark', rect=[436.0, -58.0, 460.0, -53.5], note='maker symbol on the top edge of the screen housing: never drawn')
P('mic.power_icon', 'printed_icon', rect=[37.0, 9.8, 41.0, 13.3], icon='power', color='#e6e7ea', note='power symbol above the rear power key')
# MIC strip
line('mic.header_l', [70.0, 8.47, 152.75, 8.97], '#d6d7da'); line('mic.header_r', [167.5, 8.47, 250.4, 8.97], '#d6d7da')
txt('mic.header_text', [153, 6.6, 167, 10.9], 'MIC', 3.2)
for n, y in [(1, 26.0), (2, 54.5)]:
    txt(f'mic.number_{n}', [86.5, y - 4.4, 94.0, y + 4.4], str(n), 8.0)
    for x0, x1 in [(98.7, 114.8), (124.9, 129.9), (152.0, 162.2), (185.6, 194.5), (216.9, 225.8)]: line(f'mic.link_{n}_{x0:.0f}', [x0, y - 0.15, x1, y + 0.15], '#d6d7da')
    txt(f'mic.clip_text_{n}', [116, y - 6.1, 124, y - 4.1], 'CLIP', 1.7); txt(f'mic.signal_text_{n}', [114, y + 4.3, 126, y + 6.3], 'SIGNAL', 1.7)
txt('mic.push_to_talk', [69.0, 35.6, 84.5, 44.6], ['– PUSH', 'TO TALK'], 2.0); txt('mic.talk_over_text', [99.0, 34.0, 110.0, 38.4], ['TALK', 'OVER'], 1.9)
line('mic.on_link_1', [76.6, 32.6, 76.9, 35.9], '#d6d7da'); line('mic.on_link_2', [76.6, 44.6, 76.9, 47.9], '#d6d7da')
line('mic.divider', [260.35, 8.4, 260.65, 66.4], '#d6d7da')
# MASTER strip
line('master.header_l', [646.0, 8.47, 695.7, 8.97], '#d6d7da'); line('master.header_r', [719.3, 8.47, 768.9, 8.97], '#d6d7da')
txt('master.header_text', [697, 6.6, 718, 10.9], 'MASTER', 3.2)
for k, t in enumerate(['-24', '-18', '-15', '-12', '-9', '-6', '-3', '0', '3', '6', '9']):
    txt(f'master.meter_db_{k}', [684.26 + 7 * k - 3, 24.9, 684.26 + 7 * k + 3, 27.1], t, 1.7)
txt('master.meter_l', [676.0, 18.9, 679.0, 21.0], 'L', 1.6); txt('master.meter_r', [676.0, 31.0, 679.0, 33.1], 'R', 1.6)
txt('master.meter_db', [674.5, 24.9, 679.0, 27.1], 'dB', 1.6); txt('master.clip_text', [758.6, 24.9, 765.6, 27.1], 'CLIP', 1.7)
line('master.divider_1', [771.07, 8.4, 771.37, 66.4], '#d6d7da'); line('master.divider_2', [796.63, 8.4, 796.93, 66.4], '#d6d7da')
for k, x in enumerate([819.0, 862.5]):
    txt(f'usb.title_{k + 1}', [x - 10, 7.0, x + 10, 11.2], f'USB {k + 1}', 2.8); txt(f'usb.rating_{k + 1}', [x - 8, 11.8, x + 8, 14.6], '5 V ⎓ 1 A', 2.0)
    txt(f'usb.stop_text_{k + 1}', [x - 11, 45.3, x + 11, 48.7], '– USB STOP', 2.4)
# deck prints
for n, ox in [(1, 0), (2, DX)]:
    s = 'deck_left' if n == 1 else 'deck_right'
    P(f'{s}.jog_recess', 'recess_ring', centre=[152.5 + ox, 226.0], r0=102.9, r1=110.8, color='#0e0e0f', note='dark ring between the jog and the panel (220-221.6 mm circles)')
    well(f'{s}.deck_select_well', [125.0 + ox, 89.75, 180.0 + ox, 106.25], 1.5)
    well(f'{s}.track_search_well', [17.7 + ox, 297.6, 49.3 + ox, 312.4], 7.4)
    well(f'{s}.search_well', [17.7 + ox, 321.6, 49.3 + ox, 336.4], 7.4)
    well(f'{s}.inst_doubles_well', [265.8 + ox, 170.5, 295.2 + ox, 203.4], 2.0)
    for nm, cy in [('jog_mode', 152.0), ('shift', 277.0), ('slip_rev', 226.0)]: well(f'{s}.{nm}_well', [(280.5 if nm == 'jog_mode' else (33.5 if nm == 'shift' else 20.75)) + ox - 11.15, cy - 7.15, (280.5 if nm == 'jog_mode' else (33.5 if nm == 'shift' else 20.75)) + ox + 11.15, cy + 7.15], 1.5)
    txt(f'{s}.deck_select_text', [135.0 + ox, 83.6, 170.0 + ox, 87.4], 'DECK SELECT', 2.4)
    txt(f'{s}.call_text', [209.0 + ox, 82.4, 244.0 + ox, 91.4], ['CUE / LOOP', 'CALL'], 2.3)
    txt(f'{s}.vinyl_speed_text', [265.0 + ox, 111.4, 296.0 + ox, 119.4], ['VINYL', 'SPEED ADJUST'], 2.2)
    txt(f'{s}.tempo_range_text', [264.0 + ox, 249.4, 297.0 + ox, 256.4], ['TEMPO', '±6/±10/±16/WIDE'], 2.1)
    txt(f'{s}.master_tempo_text', [268.0 + ox, 272.4, 293.0 + ox, 279.4], ['MASTER', 'TEMPO'], 2.2)
    txt(f'{s}.tempo_reset_text', [236.0 + ox, 350.0, 257.0 + ox, 357.0], ['TEMPO', 'RESET'], 2.2)
    txt(f'{s}.track_search_text', [18.0 + ox, 291.6, 49.0 + ox, 295.2], 'TRACK SEARCH', 2.2)
    txt(f'{s}.search_text', [18.0 + ox, 315.6, 49.0 + ox, 319.2], 'SEARCH', 2.2)
    tag(f'{s}.in_adjust_tag', 20.75 + ox, 110.1, 15.2, 3.0, 'IN ADJUST', 'fill', 1.7); tag(f'{s}.out_adjust_tag', 46.25 + ox, 110.1, 16.4, 3.0, 'OUT ADJUST', 'fill', 1.7)
    tag(f'{s}.half_tag', 20.75 + ox, 134.4, 8.0, 3.0, '1/2X', 'dark', 1.7); tag(f'{s}.double_tag', 46.25 + ox, 134.4, 6.6, 3.0, '2X', 'dark', 1.7)
    tag(f'{s}.rev_tag', 20.75 + ox, 236.6, 8.0, 3.0, 'REV', 'outline', 1.7)
    for k, t in enumerate(['GATE CUE', 'BEAT LOOP 2', 'KEY SHIFT', 'BEAT JUMP 2']): tag(f'{s}.pad_mode_tag_{k + 1}', 104.5 + 32 * k + ox, 359.2, 25.0, 3.0, t, 'outline', 1.7)
    txt(f'{s}.inst_doubles_text', [266.0 + ox, 164.2, 297.0 + ox, 167.6], '– INST. DOUBLES', 2.1)
    txt(f'{s}.beat_loop_text', [28.5 + ox, 121.0, 38.5 + ox, 129.0], ['BEAT', 'LOOP'], 2.1)
    txt(f'{s}.beat_jump_text', [28.5 + ox, 148.0, 38.5 + ox, 156.0], ['BEAT', 'JUMP'], 2.1)
    tag(f'{s}.beat_jump_value', 33.6 + ox, 161.2, 12.4, 3.2, 'VALUE', 'outline', 1.8)
    line(f'{s}.pad_mode_line_l', [90.5 + ox, 341.0, 139.5 + ox, 341.35], '#d6d7da'); line(f'{s}.pad_mode_line_r', [167.0 + ox, 341.0, 214.5 + ox, 341.35], '#d6d7da')
    txt(f'{s}.pad_mode_text', [140.0 + ox, 339.0, 166.5 + ox, 343.4], 'PAD MODE', 2.6)
    P(f'{s}.pad_bracket', 'printed_line', rect=[90.5 + ox, 430.4, 214.5 + ox, 430.75], color='#d6d7da')
    P(f'{s}.pad_bottom_gap', 'printed_fill', rect=[132.0 + ox, 428.0, 175.0 + ox, 433.2], color='#121214')
    txt(f'{s}.pad_bottom_text', [133.0 + ox, 428.8, 152.5 + ox, 432.4], 'HOT CUE', 2.3, align='right'); tag(f'{s}.delete_tag', 163.5 + ox, 430.6, 15.0, 3.4, 'DELETE', 'outline', 2.0)
    txt(f'{s}.tempo_minus', [263.0 + ox, 309.0, 268.0 + ox, 313.0], '–', 2.6); txt(f'{s}.tempo_zero', [263.5 + ox, 361.0, 267.5 + ox, 365.0], '0', 2.4)
    txt(f'{s}.tempo_plus', [263.0 + ox, 413.5, 268.0 + ox, 417.5], '+', 2.6)
    P(f'{s}.tempo_dots', 'printed_lines', y_list=[round(312.84 + 4.06 * i, 2) for i in range(26) if i != 12], x=[265.2 + ox, 265.8 + ox], line_mm=0.6, color='#d6d7da',
      note='dotted tempo scale (drw); the centre is the 0 mark')
# mixer prints
for ch, x in STRIPS:
    txt(f'mixer.ch_number_{ch}', [x - 5, 314.0, x + 5, 322.6], str(ch), 7.5)
    P(f'mixer.meter_window_{ch}', 'printed_fill', rect=[x - 20.0, 171.9, x - 16.0, 248.3], color='#060607', r=1.0)
    for k, t in enumerate(['12', '9', '6', '3', '0', '-3', '-6', '-9', '-12', '-15', '-24']):
        txt(f'mixer.meter_db_{ch}_{k}', [x - 15.7, 174.5 + k * 6.55 - 1.2, x - 10.2, 174.5 + k * 6.55 + 1.2], t, 1.8, align='left')
    txt(f'mixer.eq_iso_{ch}', [x - 16.0, 164.2, x - 8.0, 170.0], ['EQ/', 'ISO'], 2.1)
    P(f'mixer.color_arc_l_{ch}', 'printed_arc', centre=[x, 279.15], r=11.6, from_deg=112, to_deg=238, color='#0b0b0c', line_mm=1.6)
    P(f'mixer.color_arc_r_{ch}', 'printed_arc', centre=[x, 279.15], r=11.6, from_deg=-58, to_deg=68, color='#0b0b0c', line_mm=1.6)
    for k in range(11):
        yy = 333.6 + 4.4 * k
        P(f'mixer.fader_ticks_{ch}_{k}', 'printed_line', rect=[x - 13.0, yy - 0.15, x - 2.5, yy + 0.15], color='#c9c9cc')
        P(f'mixer.fader_ticks_r_{ch}_{k}', 'printed_line', rect=[x + 2.5, yy - 0.15, x + 13.0, yy + 0.15], color='#c9c9cc')
for k, x in enumerate([391.0, 434.0, 477.0]):
    for j, t in enumerate(['10', '9', '8', '7', '6', '5', '4', '3', '2', '1', '0']):
        txt(f'mixer.fader_num_{k}_{j}', [x - 2.2, 333.6 + 4.4 * j - 1.2, x + 2.2, 333.6 + 4.4 * j + 1.2], t, 1.9)
for x in [347.77, 520.23]: line(f'mixer.strip_edge_{x:.0f}', [x - 0.5, 141.5, x + 0.5, 402.0], '#e6e7ea')
for x in [391.0, 434.0, 477.0]:
    line(f'mixer.strip_div_up_{x:.0f}', [x - 0.4, 141.5, x + 0.4, 257.0], '#e6e7ea'); line(f'mixer.strip_div_mid_{x:.0f}', [x - 0.4, 260.0, x + 0.4, 296.0], '#e6e7ea')
    line(f'mixer.strip_div_lo_{x:.0f}', [x - 0.4, 299.5, x + 0.4, 327.0], '#e6e7ea'); line(f'mixer.strip_div_ft_{x:.0f}', [x - 0.4, 383.0, x + 0.4, 394.0], '#e6e7ea')
line('mixer.eq_bottom_line', [347.5, 256.6, 520.5, 257.3], '#e6e7ea'); line('mixer.color_bottom_line', [300.5, 296.2, 520.5, 296.9], '#e6e7ea')
txt('mixer.mixer_settings_text', [312.0, 137.5, 337.0, 147.5], ['MIXER', 'SETTINGS'], 3.0)
frame('mixer.scfx_frame', [302.0, 182.0, 348.0, 297.0], '#e6e7ea', 1.5); txt('mixer.scfx_text', [304.0, 186.0, 346.0, 191.0], 'SOUND COLOR FX', 3.2)
txt('mixer.headphones_text', [306.0, 299.3, 343.0, 303.8], 'HEADPHONES', 3.2)
txt('mixer.xf_a', [389.0, 415.0, 397.0, 420.0], '‹A', 3.0); txt('mixer.xf_b', [471.0, 415.0, 479.0, 420.0], 'B›', 3.0)
P('mixer.xf_ticks', 'printed_lines', x=[412.0, 415.6, 421.6, 425.6, 429.6, 437.6, 442.6, 447.6, 452.2, 456.6], y=[405.5, 429.5], line_mm=0.5, color='#d6d7da')
P('mixer.beat_fx_panel', 'printed_fill', rect=[521.0, 133.0, 593.0, 213.0], color='#141416', r=1.5); frame('mixer.beat_fx_frame', [521.0, 133.0, 593.0, 213.0], '#55565a', 1.5)
well('mixer.beat_keys_well', [531.0, 176.2, 585.0, 187.4], 1.0); well('mixer.xpad_well', [524.6, 150.9, 591.4, 164.1], 1.0)
well('mixer.ch_select_well_1', [526.5, 289.85, 589.5, 299.85], 1.0); well('mixer.ch_select_well_2', [526.5, 308.35, 589.5, 318.35], 1.0)
well('mixer.fx_freq_well', [529.5, 218.2, 586.5, 230.2], 1.0)
P('master.meter_window', 'printed_fill', rect=[674.35, 16.1, 766.15, 35.9], color='#060607', r=1.0)
tag('mic.wake_up', 280.5, 48.9, 14.0, 2.8, 'WAKE UP', 'fill', 1.6)
txt('mixer.beat_fx_text', [540.0, 137.0, 576.0, 142.0], 'BEAT FX', 3.2); txt('mixer.xpad_text', [546.0, 143.5, 570.0, 147.0], 'X-PAD', 2.3)
txt('mixer.beat_text', [552.0, 179.6, 564.0, 183.8], 'BEAT', 2.4); line('mixer.beat_line', [551.5, 177.0, 564.5, 177.3], '#d6d7da')
txt('mixer.fx_quantize_text', [570.0, 192.4, 586.0, 195.0], 'FX QUANTIZE', 2.0); txt('mixer.auto_tap_text', [531.0, 192.4, 546.5, 195.0], 'AUTO/TAP', 2.0)
txt('mixer.fx_frequency_text', [540.0, 213.7, 576.0, 217.4], 'FX FREQUENCY', 2.6)
txt('mixer.ch_select_text', [546.0, 302.0, 570.0, 305.4], 'CH SELECT', 2.4)
P('mixer.xpad_window', 'printed_fill', rect=[525.85, 152.15, 590.15, 162.85], color='#0d0f14', r=1.0)
for i, (t, xr, yy, al) in enumerate([('FLANGER', 553.5, 244.1, 'right'), ('REVERB', 547.0, 247.6, 'right'), ('HELIX', 544.0, 252.2, 'right'), ('SPIRAL', 543.0, 256.8, 'right'),
                                     ('PING PONG', 543.5, 261.6, 'right'), ('ECHO', 545.0, 266.2, 'right'), ('DELAY', 549.0, 270.8, 'right'),
                                     ('PHASER', 562.5, 244.1, 'left'), ('FILTER', 567.5, 247.6, 'left'), ('TRIPLET FILTER', 570.5, 252.2, 'left'), ('TRANS', 571.5, 256.8, 'left'),
                                     ('ROLL', 571.5, 261.6, 'left'), ('TRIPLET ROLL', 570.5, 266.2, 'left'), ('MOBIUS', 566.5, 270.8, 'left')]):
    txt(f'mixer.beat_fx_name_{i}', ([xr - 22, yy - 1.3, xr, yy + 1.3] if al == 'right' else [xr, yy - 1.3, xr + 22, yy + 1.3]), t, 1.9, align=al,
        note='Beat FX selector position names (drw); the names match the product page list')
# browse prints on the glass are drawn by model/extra.js from the controls (LOAD / INST.DOUBLES)
# knob end legends become prints (7 and 5 o'clock), as on the drawing
for c in C:
    sl = c.get('side_labels')
    if c['type'] in ('knob', 'rotary_switch') and isinstance(sl, list) and len(sl) == 2:
        rs = (c.get('skirt_dia') or c['dia']) / 2
        for k, (t, sx) in enumerate(zip(sl, (-1, 1))):
            cx, cy = c['x'] + sx * 0.78 * rs, c['y'] + rs + 2.6
            PR.append({'id': f"{c['id']}.end_label_{k + 1}", 'kind': 'printed_text', 'rect': [round(cx - 6, 2), round(cy - 1.3, 2), round(cx + 6, 2), round(cy + 1.3, 2)],
                       'text': t, 'text_size': 2.0, 'color': '#d6d7da', 'c': 'drw', 'src': DIM, 'note': f"scale end legend of {c['id']}"})
        c['scale_end_labels'] = c.pop('side_labels')
WELLS = [{'id': f"{c['id']}.well", 'rect': c['well']['rect'], 'r': c['well']['r'], 'c': 'drw', 'src': DIM} for c in C if c['type'] == 'pitch_fader']

# ------------------------------------------------------------------ faces
RV = DIM + ' (rear view)'; FV = DIM + ' (front view)'
def rear(id, name, x, z, **kw):
    c = {'id': 'rear.' + id, 'name': name, 'type': kw.pop('type', 'socket'), 'x': round(x, 2), 'x_rear_view': round(W - x, 2), 'z': round(z, 2)}
    c.update(kw); c['surface'] = 'rear'; c['conf'] = {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.5, 'size': 0.5}}; c['src'] = RV
    c['in_bay'] = z < 58.5; return c
RC = [rear('power', 'Power button', 39.0, 71.4, type='button', w=12.6, hgt=10.0, d=10.0, protrude=4.0, frame={'w': 17.6, 'hgt': 13.0}, style='rubber',
           label='power icon', manual_ref='rear 11', function='power on / off', note='stands 4.0 mm out of the rear face (top view "4" dimension)'),
      rear('ac_in', 'AC IN (IEC C14 inlet)', 114.0, 28.3, w=27.0, hgt=19.5, flange_w=47.0, style='iec', manual_ref='rear 10', note='flange screws at x 94 and 134'),
      rear('mic1', 'MIC 1 (XLR / 1/4 in TRS combo)', 288.0, 28.3, dia=26.2, style='combo', label='MIC 1', manual_ref='rear 9'),
      rear('mic2', 'MIC 2 (XLR / 1/4 in TRS combo)', 326.0, 28.3, dia=26.2, style='combo', label='MIC 2', manual_ref='rear 9'),
      rear('ch3_r', 'CH3 LINE/PHONO R (RCA)', 356.0, 19.8, dia=12.6, style='rca_red', manual_ref='rear 8'), rear('ch3_l', 'CH3 LINE/PHONO L (RCA)', 356.0, 33.8, dia=12.6, style='rca_white', manual_ref='rear 8'),
      rear('ch4_r', 'CH4 LINE/PHONO R (RCA)', 380.0, 19.8, dia=12.6, style='rca_red', manual_ref='rear 8'), rear('ch4_l', 'CH4 LINE/PHONO L (RCA)', 380.0, 33.8, dia=12.6, style='rca_white', manual_ref='rear 8'),
      rear('signal_gnd', 'SIGNAL GND terminal', 434.0, 35.8, dia=10.0, protrude=7.0, style='ground', manual_ref='rear 7'),
      rear('booth_l', 'BOOTH L (1/4 in TRS, balanced)', 470.0, 19.8, dia=13.6, style='jack_6_35', manual_ref='rear 6'),
      rear('booth_r', 'BOOTH R (1/4 in TRS, balanced)', 489.0, 19.8, dia=13.6, style='jack_6_35', manual_ref='rear 6'),
      rear('master2_r', 'MASTER 2 R (RCA)', 517.0, 19.8, dia=12.6, style='rca_red', manual_ref='rear 5'), rear('master2_l', 'MASTER 2 L (RCA)', 517.0, 33.8, dia=12.6, style='rca_white', manual_ref='rear 5'),
      rear('master1_l', 'MASTER 1 L (XLR, balanced)', 545.0, 25.4, dia=22.0, style='xlr_male', manual_ref='rear 4'),
      rear('master1_r', 'MASTER 1 R (XLR, balanced)', 571.0, 25.4, dia=22.0, style='xlr_male', manual_ref='rear 4'),
      rear('link', 'LINK port (RJ45, PRO DJ LINK)', 724.5, 20.0, w=17.0, hgt=14.0, style='rj45', manual_ref='rear 3'),
      rear('usb_c', 'USB port (USB Type-C, to PC / Mac)', 769.5, 24.5, w=13.0, hgt=5.5, opening={'w': 9.0, 'hgt': 3.3}, style='usb_c', manual_ref='rear 2'),
      rear('kensington', 'Kensington security slot', 795.0, 35.5, w=3.5, hgt=8.0, style='kensington', manual_ref='rear 1')]
def rp(text, x, z, size=2.2): return {'kind': 'printed_text', 'text': text, 'x': round(x, 2), 'x_rear_view': round(W - x, 2), 'z': z, 'size': size, 'c': 'drw', 'src': RV,
                                      'note': 'legend placed from the rear view; our own text'}
REAR_PRINTS = [rp('AC IN', 114.0, 46.0), rp('MIC 1', 288.0, 48.0), rp('MIC 2', 326.0, 48.0), rp('CH3', 356.0, 48.0), rp('CH4', 380.0, 48.0),
               rp('BALANCED', 288.0, 9.0, 1.8), rp('BALANCED', 326.0, 9.0, 1.8), rp('LINE/PHONO', 356.0, 9.0, 1.6), rp('LINE/PHONO', 380.0, 9.0, 1.6),
               rp('SIGNAL GND', 434.0, 46.0, 1.8), rp('BOOTH', 479.5, 48.0), rp('BALANCED', 479.5, 9.0, 1.8), rp('MASTER 2', 517.0, 48.0), rp('MASTER 1', 558.0, 48.0),
               rp('LINK', 724.5, 33.5), rp('USB', 769.5, 47.5),
               {'kind': 'recess', 'id': 'rear.connector_bay', 'rect_xz': [85.5, 6.0, 809.5, 58.1], 'depth_mm': T(4.7, 'drw', DIM + ' (right view)', 'lower box rear face at y 4.7; the slab overhangs it'),
                'note': 'connector plate x 85.5..809.5, z 6.0..58.1 (rear view), set 4.7 mm in from the slab rear face; screws at z 53.7', 'c': 'drw', 'src': RV},
               {'kind': 'label_boxes', 'id': 'rear.section_boxes', 'boxes_x': [[270.5, 307.0], [307.0, 344.0], [344.0, 368.0], [368.0, 392.0], [456.0, 503.0], [503.0, 530.0],
                                                                                [530.0, 586.0], [712.0, 737.0], [750.0, 789.0]], 'z': [3.2, 50.4],
                'note': 'black-headed legend boxes round each socket group (rear view)', 'c': 'drw', 'src': RV},
               {'kind': 'screws', 'id': 'rear.plate_screws', 'x': [101.0, 205.0, 258.0, 312.5, 366.5, 416.5, 447.5, 478.5, 528.5, 583.5, 655.5, 707.75, 760.0], 'z': 53.7, 'dia': 6.1,
                'c': 'drw', 'src': RV}]
FRONT = {'size_mm': [W, TOP], 'controls': [
    {'id': 'front.soniclink_ind', 'name': 'SonicLink headphones indicator', 'type': 'led', 'x': 192.0, 'z': 63.9, 'dia': 1.9, 'style': 'indicator', 'light': '#3a8cff',
     'surface': 'front', 'manual_ref': 'front 1', 'conf': {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.3, 'size': 0.3}}, 'src': FV},
    {'id': 'front.pairing', 'name': 'PAIRING button (SonicLink)', 'type': 'button', 'x': 208.0, 'z': 63.9, 'dia': 8.4, 'bezel_dia': 11.8, 'protrude': 1.0, 'style': 'round_unlit',
     'label': '– PAIRING', 'surface': 'front', 'manual_ref': 'front 2', 'conf': {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.3, 'size': 0.3}}, 'src': FV},
    {'id': 'front.phones_quarter', 'name': 'PHONES 1/4 in stereo jack', 'type': 'socket', 'x': 245.0, 'z': 63.9, 'dia': 11.2, 'style': 'jack_6_35', 'surface': 'front',
     'manual_ref': 'front 3', 'conf': {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.3, 'size': 0.3}}, 'src': FV},
    {'id': 'front.phones_mini', 'name': 'PHONES 3.5 mm stereo mini jack', 'type': 'socket', 'x': 270.0, 'z': 63.9, 'dia': 7.3, 'style': 'jack_3_5', 'protrude': 0.8, 'surface': 'front',
     'manual_ref': 'front 3', 'conf': {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.3, 'size': 0.3}}, 'src': FV}],
    'prints': [{'kind': 'printed_text', 'id': 'front.phones_text', 'text': 'PHONES', 'x': 230.0, 'z': 76.2, 'size': 2.6, 'c': 'drw', 'src': FV},
               {'kind': 'printed_line', 'id': 'front.phones_line_l', 'rect_xz': [180.0, 76.0, 218.0, 76.4], 'c': 'drw', 'src': FV},
               {'kind': 'printed_line', 'id': 'front.phones_line_r', 'rect_xz': [242.0, 76.0, 280.0, 76.4], 'c': 'drw', 'src': FV},
               {'kind': 'printed_text', 'id': 'front.pairing_text', 'text': '– PAIRING', 'x': 208.0, 'z': 70.5, 'size': 1.8, 'c': 'drw', 'src': FV},
               {'kind': 'brand_mark', 'id': 'front.soniclink_logo', 'rect_xz': [188.0, 49.0, 226.0, 55.5], 'note': 'wireless-feature logo under the PAIRING key: never drawn', 'c': 'drw', 'src': FV}],
    'note': 'Plain slab front face (z 44.4..87.4) with the PHONES group at the left; the top edge is rounded (5.6 mm band in the top view).'}
LEFT = {'size_mm': [D, TOP], 'controls': [], 'prints': [], 'note': 'no I/O on the left end (left view): plain slab end, the feet and the lower box below'}
RIGHT = {'size_mm': [D, TOP], 'controls': [], 'prints': [], 'note': 'no I/O on the right end (right view)'}

# ------------------------------------------------------------------ body
SV = DIM + ' (right view)'
FEET = [{'x': 40.0, 'y': 38.5}, {'x': 855.0, 'y': 38.5}, {'x': 40.0, 'y': 404.5}, {'x': 855.0, 'y': 404.5}]
body = {
  'published': {'width_mm': T(895.0, 'pub', SPEC), 'depth_mm': T(504.1, 'pub', SPEC, '"Max. external dimensions"'), 'height_mm': T(133.4, 'pub', SPEC),
                'weight_kg': T(13.5, 'pub', SPEC),
                'conflicts': ['Depth: 504.1 mm (maker, max.) runs from the screen housing rear (60.07 mm behind the top face) to a point 1.0 mm in front of the top face '
                              '(drawing extension line; the part is not labelled, probably a front-panel protrusion); the drawing also gives 503.1 (housing rear to the top-face '
                              'front edge) and 443 (top face only). All three are maker numbers for different levels, not a conflict.',
                              'Height: 133.4 mm is the top of the screen housing; the top face is 87.4 mm above the desk (drawing).',
                              'Rounded figures: gearnews 89.5 x 50.4 x 13.3 cm; bonedo prose 89.5 x 50.4 x 13.5 cm (its spec box says 133.4 mm); Digital DJ Tips 35.2 x 19.9 x 5.3 in.',
                              'Weight: 13.5 kg / 29.8 lb (maker); 29.7 lb (Digital DJ Tips, Crossfader: truncated conversion); about 13 kg (Melodica) and about 15 kg '
                              '(Internet Tattoo) are wrong; 18 kg (bonedo, Musikhaus Korn) is the packed weight.',
                              'Jog: 206 mm (maker) vs 205.8 mm rotating part on the drawing (-0.1 %).']},
  'measured': {
    'top_face_width_mm': T(895.0, 'drw', DIM, 'the drawing is 1:1: the 895 dimension spans 2537.007 pt = 895.00 mm at 25.4/72 mm per pt'),
    'top_face_depth_mm': T(443.0, 'drw', DIM, 'the 443 dimension: rear edge of the top face to its front edge (5.6 mm rounded band included)'),
    'flat_top_mm': {'x0': 5.6, 'x1': 889.4, 'y0': 5.6, 'y1': 437.4, 'c': 'drw', 'src': DIM, 'note': 'inside the 5.6 mm rounded edge band'},
    'screen_housing_behind_top_mm': T(60.07, 'drw', DIM, 'housing rear at plan y -60.07: 503.1 - 443 = 60.1'),
    'overall_depth_mm': T(504.07, 'drw', DIM, 'published 504.1; housing rear to 1.0 mm in front of the top face'),
    'top_face_above_desk_mm': T(TOP, 'drw', SV, 'right view 87.4 dimension; front view 87.40'),
    'slab_mm': {'z0': 44.4, 'z1': TOP, 'c': 'drw', 'src': SV, 'note': 'one 43 mm slab; top edge rounded about 5.6 mm (top-view band); plan corners r 5.6'},
    'lower_box_mm': {'x0': 79.9, 'x1': 815.1, 'z0': 2.7, 'z1': 44.4, 'y0': 4.7, 'y1': 364.8, 'front_lean_mm': 7.2, 'c': 'drw', 'src': SV,
                     'note': 'right view: rear face y 4.7, front face from y 357.6 at the desk to 364.8 at the slab; x from the rear view (frame 79.9..815.1); '
                             'front-view facets at x 183.7 and 684.3'},
    'rear_bay_mm': {'x0': 85.5, 'x1': 809.5, 'z0': 6.0, 'z1': 58.1, 'depth': T(4.7, 'drw', SV), 'c': 'drw', 'src': RV},
    'screen_housing_mm': {'x0': 302.0, 'x1': 594.0, 'profile_yz': [[131.0, 87.4], [131.0, 88.0], [126.8, 88.6], [123.49, 89.35], [-51.52, 132.97], [-54.5, 133.38],
                          [-58.5, 132.1], [-60.07, 129.0], [-60.07, 106.6], [-58.2, 106.09], [0.3, 89.72], [0.3, 87.4]], 'tilt_deg': TILT, 'c': 'drw', 'src': SV,
                          'note': 'side profile of the housing (plan y, height above the desk): a slab about 28 mm thick leaning back 14.0 deg, its top edge at the '
                                  'published 133.4 mm height, overhanging the body by 60.07 mm; fixed (bonedo: cannot be tilted)'},
    'tallest_part_above_desk_mm': T(133.38, 'drw', SV, 'housing top edge = published 133.4'),
    'scale_checks': [
      'Drawing scale: 1:1. The 895 dimension line is 2537.007 pt = 895.00 mm; the 815 foot pitch line measures 814.75 mm; the 40 mm foot offset 40.00 mm.',
      'Depth: 443 (top face) and 504.07 (housing rear to the feet front) dimension lines measure 443.00 and 504.07 mm (published 504.1, -0.01 %).',
      'Height: the 133.4 dimension measures 133.38 mm (-0.02 %); top face 87.4 (right view) and 87.40 (front view, desk at the foot nub).',
      'Jog: rotating part 205.8 mm on the drawing vs 206 mm published (-0.1 %).',
      'Screen: active area 217.38 mm wide and 136.16 mm along the 14.0 deg slope vs 217.5 x 135.9 mm for a 10.1-inch 16:10 panel (-0.06 % / +0.2 %).',
      'Maker top render (3300 x 1990, alpha cut-out): body 3000 px wide = 3.352 px per mm; top face rear edge at 351 px, front at 1835 px: 442.7 mm (443, -0.07 %); '
      'housing rear at 150 px: 60.0 mm behind the top face (drawing 60.07).']},
  'silhouette_top': {'shape': 'rounded rectangle; the screen housing stands 60.07 mm out behind the rear edge between x 302 and 594', 'corner_radius_mm': T(5.6, 'drw', DIM),
                     'outline_mm': [[0, 0], [302.0, 0], [302.0, -60.07], [594.0, -60.07], [594.0, 0], [W, 0], [W, D], [0, D]],
                     'extras': 'the rear power key stands 4.0 mm out of the rear face at x 30.2..47.8 (top view "4" dimension)'},
  'modules': [
    {'id': 'mic', 'rect': [0, 0, 302.0, 72.5], 'color': '#111113', 'note': 'MIC strip, rear-left (render #363636)'},
    {'id': 'master', 'rect': [594.0, 0, W, 72.5], 'color': '#111113', 'note': 'MASTER / BOOTH / USB strip, rear-right'},
    {'id': 'deck_left', 'rect': [1.0, 73.0, 300.5, 437.0], 'color': '#121214', 'note': 'deck plate (drw rect 1.0..300.5 x 73.0..437.0)'},
    {'id': 'mixer', 'rect': [301.5, 132.0, 594.5, 437.0], 'color': '#0b0b0d', 'note': 'near-black mixer plate (render #1c1c1e)'},
    {'id': 'deck_right', 'rect': [595.5, 73.0, 894.0, 437.0], 'color': '#121214', 'note': 'the right deck is the left deck moved 590.0 mm right, not mirrored'},
    {'id': 'screen', 'rect': [302.0, -60.07, 594.0, 131.0], 'note': 'tilted screen housing with the browse keys on its right; drawn by model/extra.js'}],
  'seams': [{'x': 301.0, 'y0': 73.0, 'y1': 437.0, 'width_mm': 1.0, 'c': 'drw', 'src': DIM, 'note': 'deck / mixer joint (plates 1.0 mm apart)'},
            {'x': 595.0, 'y0': 73.0, 'y1': 437.0, 'width_mm': 1.0, 'c': 'drw', 'src': DIM},
            {'y': 72.5, 'x0': 1.0, 'x1': 300.5, 'width_mm': 1.0, 'c': 'drw', 'src': DIM, 'note': 'MIC strip / deck plate'},
            {'y': 72.5, 'x0': 595.5, 'x1': 894.0, 'width_mm': 1.0, 'c': 'drw', 'src': DIM, 'note': 'MASTER strip / deck plate'},
            {'y': 131.5, 'x0': 302.0, 'x1': 594.0, 'width_mm': 1.0, 'c': 'drw', 'src': DIM, 'note': 'screen housing front / mixer plate'}],
  'end_caps': None,
  'front_fascia': {'print': 'plain front face; PHONES group (SonicLink LED, PAIRING key, 1/4 in and 3.5 mm jacks) at the left', 'controls': [c['id'] for c in FRONT['controls']]},
  'feet': {'count': 4, 'shape': 'round: a satin metal cylinder (dia 67.0, z 7.0..31.0) on a rubber base (dia 48.0 to 35.6, z 0..7, with a 0.8 mm nub) under a dark tapered neck (dia 57.7 to 67.2, z 31.0..44.1)',
           'diameter_mm': T(67.0, 'drw', FV), 'height_mm': T(44.1, 'drw', FV, 'desk to the slab underside / lower box'),
           'stack_mm': [{'part': 'rubber base', 'z0': 0, 'z1': 7.0, 'dia0': 35.6, 'dia1': 48.0, 'color': '#0e0e0f'}, {'part': 'metal cylinder', 'z0': 7.0, 'z1': 31.0, 'dia': 67.0, 'color': '#8c8d91'},
                        {'part': 'neck', 'z0': 31.0, 'z1': 44.1, 'dia0': 57.7, 'dia1': 67.2, 'color': '#1a1a1b'}],
           'centres_mm': FEET, 'conf': {'pos': 'drw', 'tol_mm': {'pos': 0.5}, 'note': 'x from the front view (40 and 815 dimensions), y from the right view (38.5 and 366 dimensions)'},
           'src': DIM},
  'underside': {'source': 'raw/photos-other/bonedo_08_AlphaTheta_XDJ-AZ.jpg', 'note': 'real underside photo: flat black base plate with screws and the four round feet; '
                'no maker underside view; the service manual has no chassis exploded view'},
  'top_plate_finish': 'deck plates and the rear strips are dark grey metal-look; the mixer plate is near-black; the screen housing is gloss black',
  'engine': {'body_color': '#141415', 'face_color': '#141415', 'top_color': '#111113', 'legend_color': '#e6e7ea', 'legend_dim_color': '#a4a4a8',
             'profile_yz': [[0, 44.4], [0, TOP], [D, TOP], [D, 44.4]], 'edge_round_mm': 0, 'skip_face_prints': True,
             'top_roughness': 0.88, 'top_metalness': 0.0, 'body_roughness': 0.55, 'body_metalness': 0.1,
             'colour_note': 'module and top colours here are darker than the sampled plate colours (materials) because the viewer lighting lifts flat dark surfaces about 1.9x; tuned so the orthographic top render matches the maker render (model/comparisons)',
             'note': 'model/extra.js replaces the extruded profile with a rounded slab, the lower box, the rear connector bay, the metal feet and the screen housing'}}

materials = [
  {'part': 'deck plates and rear strips', 'material': T('metal-look plate, dark grey', 'photo', TOPR), 'finish': 'satin dark grey', 'color': '#363636', 'color_src': TOPR},
  {'part': 'mixer plate', 'material': T('plate, near-black', 'photo', TOPR), 'finish': 'satin black', 'color': '#1c1c1e', 'color_src': TOPR},
  {'part': 'chassis / slab sides', 'material': T('black housing', 'photo', 'raw/photos-other/bonedo_06_AlphaTheta_XDJ-AZ.jpg'), 'finish': 'matte black', 'color': '#141415'},
  {'part': 'screen housing', 'material': T('gloss black glass top over a black housing', 'photo', 'raw/photos-official/alphatheta_XDJ-AZ_CGI_Angle_3300x2034.webp'), 'finish': 'gloss black', 'color': '#0c0c0d'},
  {'part': 'feet', 'material': T('metal-look cylinder on a rubber base', 'photo', 'raw/photos-other/bonedo_06_AlphaTheta_XDJ-AZ.jpg'), 'finish': 'satin silver', 'color': '#8c8d91'},
  {'part': 'knobs', 'material': T('black ribbed knobs with a white pointer; grey caps on TRIM; a bright ring under the EQ and COLOR knobs', 'photo', TOPR), 'finish': 'black', 'color': '#18191b'},
  {'part': 'jog wheel', 'material': T('black grooved top with a chrome edge ring; black sloped ring with 24 oval scallops', 'photo', TOPR), 'finish': 'satin black', 'color': '#252525'},
  {'part': 'performance pads', 'material': T('rubber pads, edge-lit RGB', 'photo', TOPR), 'finish': 'dark top, lit rim', 'color': '#1a1a1a'},
  {'part': 'transport and loop keys', 'material': T('black caps inside lit rings (CUE amber, PLAY green, IN/OUT amber)', 'photo', TOPR), 'finish': 'black', 'color': '#121214'}]

S151 = MAN + '#page=151'
specs = {
  'release': T('2024-10 (announced)', '3p', 'raw/pages/retailer_amazon.txt', 'Amazon "Date First Available October 11, 2024"; maker news "Meet the XDJ-AZ"'),
  'price_usd': T(3449, '3p', 'raw/pages/retailer_zzounds.txt', 'also $3,449.00 at Guitar Center; Digital DJ Tech Tools gives $3,199 (raw/pages/review_djtt.txt)'),
  'category': 'four-channel all-in-one DJ system (USB / network / cloud player + mixer)', 'decks': 4, 'channels': 4,
  'software': [T('rekordbox (USB export, Link Export, CloudDirectPlay)', 'pub', PROD), T('Serato DJ Pro (from December 2024)', 'pub', 'raw/pages/alphatheta_news_serato-support.txt'),
               T('StreamingDirectPlay: Apple Music, Beatport Streaming, Spotify, Tidal (subscriptions needed)', 'pub', PROD)],
  'screen': {'size': T('10.1 inch capacitive touchscreen', 'pub', PROD), 'resolution': T('not published (GUI screenshots are 1280 x 800)', 'est'), 'tilt': T('fixed, 14.0 deg', 'drw', SV)},
  'jog': {'diameter_mm': T(206, 'pub', PROD), 'diameter_drw_mm': T(205.8, 'drw', DIM), 'display': T('colour jog display in the centre of each jog', 'pub', PARTS),
          'feeling_adjust': T('JOG FEEL knob', 'pub', HTML)},
  'pads': T('8 per deck, RGB; HOT CUE / BEAT LOOP / SLIP LOOP / BEAT JUMP with second modes GATE CUE / BEAT LOOP 2 / KEY SHIFT / BEAT JUMP 2', 'pub', HTML),
  'fx': {'beat_fx': T(14, 'pub', PROD, 'DELAY, ECHO, PING PONG, SPIRAL, HELIX, REVERB, FLANGER, PHASER, FILTER, TRIPLET FILTER, TRANS, ROLL, TRIPLET ROLL, MOBIUS'),
         'sound_color_fx': T(6, 'pub', PROD, 'SPACE, DUB ECHO, CRUSH, SWEEP, NOISE, FILTER')},
  'faders': {'channel_scale_mm': T(44.0, 'drw', DIM), 'crossfader_slot_mm': T(55.2, 'drw', DIM), 'tempo_slot_mm': T(106.4, 'drw', DIM),
             'tempo_ranges': T('±6 / ±10 / ±16 / WIDE', 'pub', HTML), 'note': 'fader lengths are not published'},
  'audio': {'sampling_rate_khz': T(44.1, 'pub', SPEC), 'master_da_bits': T(32, 'pub', SPEC), 'other_converters_bits': T(24, 'pub', SPEC),
            'frequency_response': T('20 Hz - 20 kHz (USB, LINE, MIC 1, MIC 2)', 'pub', SPEC),
            'sn_db': {'USB': 115, 'LINE': 96, 'PHONO': 85, 'MIC': 79, 'c': 'pub', 'src': SPEC}, 'thd_pct': {'USB': 0.0018, 'LINE': 0.005, 'c': 'pub', 'src': SPEC},
            'input': {'LINE': '-12 dBu / 47 kΩ', 'PHONO': '-52 dBu / 47 kΩ', 'MIC': '-57 dBu / 3 kΩ', 'c': 'pub', 'src': SPEC},
            'output': {'MASTER 1': '+6 dBu / 10 kΩ / 360 Ω or less; rated +25 dBu', 'MASTER 2': '+2 dBu / 10 kΩ / 700 Ω or less; rated +21 dBu',
                       'BOOTH': '+6 dBu / 10 kΩ / 700 Ω or less', 'PHONES': '+8 dBu / 32 Ω / 1 Ω or less', 'c': 'pub', 'src': SPEC},
            'crosstalk_db': {'LINE': 84, 'c': 'pub', 'src': SPEC},
            'channel_eq': T('HI / MID / LOW: -26 to +6 dB (10 kHz / 1 kHz / 20 Hz); master EQ the same', 'pub', SPEC),
            'mic_eq': T('HI / MID / LOW: -12 to +12 dB (10 kHz / 2.5 kHz / 100 Hz)', 'pub', SPEC)},
  'power': {'supply': T('AC 110-240 V, 50/60 Hz, internal supply, IEC inlet', 'pub', SPEC), 'consumption_w': T(60, 'pub', SPEC), 'standby_w': T(0.3, 'pub', SPEC)},
  'operating': {'temperature': T('+5 to +35 °C', 'pub', SPEC), 'humidity': T('5-85 %, no condensation', 'pub', SPEC)},
  'usb': {'storage_ports': T('2 x USB Type-A (5 V / 1 A)', 'pub', SPEC), 'computer_port': T('1 x USB Type-C', 'pub', SPEC), 'link': T('LINK port, 100BASE-TX (PRO DJ LINK)', 'pub', SPEC)},
  'wireless': {'wifi': T('IEEE 802.11 a/b/g/n/ac, 2.4 / 5 GHz', 'pub', SPEC), 'bluetooth': T('5.3, SBC / AAC, about 20 m', 'pub', SPEC),
               'soniclink': T('2.4 GHz, about 5 m, for compatible wireless headphones', 'pub', SPEC), 'fcc_id': T('2AM73-0001', 'pub', 'raw/pages/fccid_2AM73-0001.txt')},
  'box_contents': T('see the operating instructions (raw/manuals/XDJ-AZ_DRI1936C_manual_EN.pdf, What\'s in the box)', 'pub', MAN)}

io = [{'panel': 'rear', 'id': c['id'], 'type': c['style'], 'role': c['name'], 'count': 1} for c in RC]
io += [{'panel': 'front', 'id': c['id'], 'type': c['style'], 'role': c['name'], 'count': 1} for c in FRONT['controls']]
io += [{'panel': 'top', 'id': c['id'], 'type': c['style'], 'role': c['name'], 'count': 1} for c in C if c['type'] == 'socket']

SM = 'raw/internals/XDJ-AZ_SM_service_manual_R2R.pdf'
internals = {
  'known': ['Official right-to-repair service manual DRT2024 (21 pages): specifications, connection and diagnosis checks, disassembly of knobs and fader caps (p.16-17, '
            'with a vector control-panel line drawing on p.17), firmware update, packing exploded view and parts list (p.20) and a knob exploded view (p.21).',
            'D/A converter for MASTER: 32 bit (maker); Guitar Center names ESS Technology (3p, raw/pages/retailer_guitarcenter.txt).',
            'Radio: Wi-Fi, Bluetooth 5.3 and SonicLink share FCC ID 2AM73-0001 (grant 2024-08-08).'],
  'sources': [SM, 'raw/internals/', 'raw/pages/alphatheta_right-to-repair.txt', 'raw/pages/fccid_2AM73-0001.txt'],
  'not_known': ['board set, part numbers and chip set (no chassis or PCB exploded view in the service manual; FCC internal photos were blocked)', 'LCD panel and touch controller',
                'fader part numbers', 'jog sensor and bearing', 'power supply board'],
  'note': 'See raw/NOT-FOUND.md section 4 for what was tried.'}

models_3d = {'exact': None, 'nearest': [{'name': 'Pioneer XDJ RX3 (3D model)', 'url': 'https://sketchfab.com/3d-models/93084c9866e34df2adece3324dd1cc25', 'owner': 'Sketchfab user',
             'use': 'reference only (sibling model); never imported, converted or traced'},
             {'name': 'CDJ-3000X style', 'url': 'https://sketchfab.com/3d-models/b136dcdc6e494199ab835c54c5a33eb3', 'use': 'jog reference only; not downloaded'}],
             'searched': ['Sketchfab API (no XDJ-AZ model)', 'GrabCAD (no results)', 'Thingiverse (no XDJ-AZ)', 'CGTrader / TurboSquid / Printables (blocked)'],
             'technique_refs': 'see /mnt/project-files/gear-builder/refs3d/TECHNIQUES.md'}

srcs = json.load(open(os.path.join(HERE, 'raw/sources.json')))
reference_files = [{k: e.get(k) for k in ['file', 'url', 'page_url', 'kind', 'view', 'source_type', 'owner', 'pixels', 'notes']} for e in srcs if e.get('file')]
for e in reference_files: e['file'] = 'raw/' + e['file'] if not e['file'].startswith('raw/') else e['file']
reference_links = [{k: e.get(k) for k in ['url', 'page_url', 'kind', 'owner', 'notes']} for e in srcs if not e.get('file')]

gaps = ['No maker side or underside render; the side profile comes from the dimension drawing\'s left and right views (to scale), the underside from one real photo (bonedo 08).',
        'Button, pad and fader-cap heights are estimates (the drawing\'s side views show knobs, the jog and the housing in silhouette, but buttons hide behind them).',
        'Lit colours are as rendered by the maker; pad colours are set by software. The model shows the unit powered and lit, as in the maker renders.',
        'No board-level internals: the service manual has no chassis or PCB view and the FCC internal photos were blocked.',
        'The touchscreen and jog displays show our own generic drawing, not the maker UI.',
        'Printed legends are our own text placed from the drawing; small scale numbers and the jog-ring legends are simplified.',
        'Fader travel and pad sizes are not published; they are read from the drawing.',
        'The FCC external photos (true straight-on views) were blocked; straight end views exist only as drawing views.']

variants = [{'model': 'XDJ-AZ-N (gold edition)', 'difference': 'gold colourway, limited to 1,500 units in the US (Guitar Center / Musician\'s Friend exclusive); '
             'the saved spec page lists the same specification and the maker renders show the same panel', 'c': '3p',
             'src': 'raw/pages/retailer_musiciansfriend_xdj-az-n-gold.txt; raw/pages/alphatheta_product_xdj-az-gold.txt'}]

d = {'schema_version': '1.1', 'id': 'xdj-az', 'generated': datetime.date.today().isoformat(),
     'identity': {'brand': 'AlphaTheta', 'model': 'XDJ-AZ', 'maker': 'AlphaTheta Corporation, Japan', 'category': 'all-in-one DJ system', 'decks': 4, 'mixer_channels': 4,
                  'year_released': T(2024, 'pub', NEWS, 'announced October 2024'), 'item_no': None, 'library_id': 'alphatheta-xdj-az',
                  'naming': 'Show as "in the style of a 4-channel all-in-one DJ system"; never as the maker\'s or as affiliated.',
                  'sibling': 'XDJ-XZ (predecessor, 7-inch screen); XDJ-RX3 and DDJ-FLX10 share parts and style',
                  'variants': variants},
     'coordinate_system': {'units': 'mm', 'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ. The screen housing stands out behind the rear edge, so its parts have negative y.',
                           'front': 'x as on top, z up from the desk', 'rear': 'x in the unit frame; x_rear_view from the viewer\'s left when looking at the back; z up from the desk',
                           'left_panel': 'y as on top, z up from the desk', 'right_panel': 'y as on top, z up from the desk',
                           'heights': f'h is height above the top face; the top face is {TOP} mm above the desk. Controls on the sloped screen housing carry base_z (height of their seat above the top face) and tilt_deg; their x, y are plan positions.',
                           'note': 'Right deck = left deck moved 590.0 mm right (not mirrored).'},
     'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party (in the saved page text)',
                         'drw': 'measured on the maker\'s 1:1 vector dimension drawing (raw/manuals/XDJ-AZ_dimensions_drawing_addendum.pdf: top, front, rear, left and right views; 25.4/72 mm per pt, checked against the 895 / 443 / 504.1 / 133.4 / 815 / 40 dimensions)',
                         'photo': 'measured on the maker\'s orthographic top render (3300 x 1990, 3.352 px per mm) or a photo', 'est': 'estimate', 'mem': 'model memory, not checked'},
     'body': body, 'materials': materials, 'specs': specs, 'io': io,
     'top_panel': {'size_mm': [W, D], 'print_source': 'legends, frames and lines are our own text and shapes placed from the drawing; brand marks left blank',
                   'controls': C, 'panels_and_prints': PR, 'wells': WELLS},
     'left_panel': LEFT, 'right_panel': RIGHT, 'front_panel': FRONT,
     'rear_panel': {'size_mm': [W, TOP], 'controls': RC, 'prints': REAR_PRINTS,
                    'note': 'All rear I/O except the power key sits on the connector plate under the slab (in_bay: true), set 4.7 mm in; the power key is on the slab rear face at the left.'},
     'internals': internals, 'models_3d': models_3d, 'reference_files': reference_files, 'reference_links': reference_links, 'gaps': gaps}
json.dump(d, open(os.path.join(HERE, 'dossier.json'), 'w'), indent=1, ensure_ascii=False)
cnt = collections.Counter(c['type'] for c in C)
print('top controls', len(C), dict(cnt))
print('by section', dict(collections.Counter(c['section'] for c in C)))
print('pos tags', dict(collections.Counter(c['conf']['pos'] for c in C)), 'size tags', dict(collections.Counter(c['conf']['size'] for c in C)), 'h tags', dict(collections.Counter(c['conf']['h'] for c in C)))
print('rear', len(RC), 'front', len(FRONT['controls']), 'prints', len(PR), 'refs', len(reference_files), len(reference_links))
