"""Build the ddj-flx2 dossier.json from values measured on the maker's to-scale vector drawings
(instruction manual DRI1917A, English: top panel p.12, rear p.24, left side p.25), cross-checked on the maker's
orthographic top render (alphatheta.com Top 3500 x 2045), the Serato flat top render and real photos (bonedo).

usage: python3 -I tools/build_dossier.py raw/sources.json .        (run from the device folder)

Scales: top drawing p.12, silhouette (body plus the left-end knobs) 389.82 pt = published width 383.2 mm (0.983017 mm/pt);
the body outline alone is 384.47 pt = 377.94 mm. Rear p.24: 424.508 pt = 383.2 mm (0.90269 mm/pt).
Side p.25: body depth 265.642 pt = 207.91 mm (0.78267 mm/pt).
Measuring scripts: tools/measure/*.py. Every number below is read off those paths unless tagged otherwise.
"""
import json, sys, datetime, math

MAN = 'raw/manuals/DDJ_FLX2_DRI1917A_manual.pdf'
TOPD = MAN + '#page=12'
REAR = MAN + '#page=24'
SIDE = MAN + '#page=25'
SPEC = MAN + '#page=141'
SM = 'raw/manuals/SM_DDJ_FLX2_SM_manual.pdf'
PAGES = 'raw/pages/'
MTOP = 'raw/photos-official/alphatheta_DDJ-FLX2_WEB_Product-image_Top_3500x2045.webp'
MREAR = 'raw/photos-official/alphatheta_DDJ-FLX2_WEB_Product-image_Rear_3500x718.webp'
REAL = 'raw/photos-other/bonedo_12_AlphaTheta-DDJ-FLX2-DJ-Controller-Test.jpg'
W, D = 377.94, 207.91          # top face (body outline); the published 383.2 mm width includes the left-end knobs
DX = 235.234                   # right deck keys, pads and tempo = left deck moved right (not mirrored)
DXJ = 235.34                   # right jog = left jog moved right
TOPZ = 29.40                   # top face above the desk

LEG = '#e3e4e6'    # main legends
DIM = '#a4a6aa'    # frames and secondary text
LINE = '#c9cacd'   # fader scale lines
ARC = '#a9abae'    # CFX scale arcs
ORANGE = '#f49224'
GREEN = '#2fbf2a'
LIME = '#c2e218'


def V(v, c, src=None, note=None):
    d = {'v': v, 'c': c, 'src': src}
    if note: d['note'] = note
    return d


def conf(pos='drw', size='drw', h='drw', tp=0.3, ts=0.3, th=0.5):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}


def gap(cy, half, label_y):
    """label_gap_mm so the engine's label (drawn at cy - half - gap) lands on the measured legend centre."""
    return round(cy - half - label_y, 2)


controls = []


def add(**c):
    c.setdefault('surface', 'top'); c.setdefault('conf', conf()); c.setdefault('src', TOPD)
    controls.append(c); return c


prints = []


def P(**p):
    prints.append(p); return p


def T(pid, text, x, y, size=2.0, color=LEG, w=None):
    """centred printed text"""
    w = w or max(len(text) * size * 0.72, size * 1.3)
    return P(id=pid, kind='printed_text', rect=[round(x - w / 2, 2), round(y - size / 2, 2), round(x + w / 2, 2), round(y + size / 2, 2)],
             text=text, text_size=size, color=color)


def FRAME(pid, text, x, y, w, d, color=DIM, size=2.0):
    P(id=pid + '_frame', kind='printed_frame', rect=[round(x - w / 2, 2), round(y - d / 2, 2), round(x + w / 2, 2), round(y + d / 2, 2)], color=color, r=0.5, line_mm=0.3)
    if text: T(pid + '_text', text, x, y + 0.05, size, color, w - 1.2)


def LINE_(pid, x0, y0, x1, y1, color=LINE, **kw):
    P(id=pid, kind='printed_line', rect=[round(x0, 2), round(y0, 2), round(x1, 2), round(y1, 2)], color=color, **kw)


def TICK(pid, cx, cy, ang, r0, r1, w=0.9, color=LEG):
    """radial tick from r0 to r1 at canvas angle ang (deg, y down), drawn as a rotated printed_line"""
    rm = (r0 + r1) / 2; L = r1 - r0; x = cx + rm * math.cos(math.radians(ang)); y = cy + rm * math.sin(math.radians(ang))
    P(id=pid, kind='printed_line', rect=[round(x - L / 2, 2), round(y - w / 2, 2), round(x + L / 2, 2), round(y + w / 2, 2)], rot_deg=round(ang, 1), color=color)


# =============================== decks ===============================
DECK_SRC_NOTE = 'right deck: the left deck values moved +%.3f mm' % DX
for side, dx, n in (('deck_left', 0.0, 1), ('deck_right', DX, 2)):
    X = lambda x: round(x + dx, 3)
    tagR = None if n == 1 else DECK_SRC_NOTE
    # --- jog ---
    jx = round(70.993 + (0.0 if n == 1 else DXJ), 3)
    add(id=f'{side}.jog', section=side, type='jog_wheel', name='Jog wheel (touch top, outer section)', manual_ref='deck 1', x=jx, y=66.099,
        dia=106.27, top_dia=92.64, recess_dia=112.94, h=12.0, top_color='#232527', top_finish='satin', rim_color='#161718',
        scallops=18, scallop_len_mm=12.2,
        scallop={'count': 18, 'w_mm': 12.2, 'd_mm': 4.7, 'r_mm': 49.9, 'phase_deg': -93.4, 'dots_between': 3,
                 'note': 'oval finger dimples on the rim slope (top-view size 12.2 x 4.7 mm at r 49.9, 20 deg pitch, one at -93.4 deg canvas angle); small dots between them; drawn by model/extra.js'},
        centre_print={'ring': {'r_in': 19.39, 'r_out': 20.58, 'gap_deg': [-141.0, -129.0], 'color': '#d4d5d7'},
                      'ticks': {'count': 60, 'r_mid': 14.8, 'len_mm': 3.75, 'w_mm': 0.5, 'slant_deg': 28.0, 'color': '#c9cacc'},
                      'note': 'thin white ring (40 mm, a 12 deg gap at 10:30) round a ring of 60 slanted ticks; drawn by model/extra.js'},
        top_edge_dias=[92.64, 94.50], rim_dias=[104.94, 106.27], shape='round', style='jog_compact_scalloped', light=None,
        touch=V('touch top: scratch; outer section: pitch bend', 'pub', MAN + '#page=13'),
        top_surface='matte dark grey plate, flat; printed white ring and slanted tick ring in the centre',
        profile='rear elevation: 104.77 mm wide at the top face, sloping (convex) up to a flat top 93.4 mm wide at +12.0 mm; the top view shows the platter edge 106.27 mm, top edge 92.64 mm and a 112.94 mm well',
        function='top: scratch / pitch bend (vinyl mode off); outer section: pitch bend', shift_fn='fast search (SHIFT + turn the top)', note=tagR,
        conf=conf(h='drw', th=0.4, ts=0.4))
    # --- shift, sync ---
    add(id=f'{side}.shift', section=side, type='button', name='SHIFT', manual_ref='deck 3', x=X(18.568), y=129.314, w=13.51, d=5.45, h=1.5, corner_r=0.5,
        hole={'w': 16.6, 'd': 8.4}, shape='rounded_rect', style='framed', light='#c9cacd', cap_text='SHIFT',
        cap_frame={'w': 10.86, 'd': 3.89, 'note': 'grey frame printed on the key round the word SHIFT'},
        function='hold for the second function of the other controls', note=(tagR or '') + ('; ' if tagR else '') + 'unlit key with a printed grey frame and legend; hole size est. from the maker render',
        conf=conf(h='est', th=0.6))
    add(id=f'{side}.beat_sync', section=side, type='button', name='BEAT SYNC', manual_ref='deck 6', x=X(100.721), y=129.405, dia=11.58, hole_dia=11.98, h=1.5,
        shape='round', style='round_ring_lit cap_lit', light=ORANGE, cap_text='BEAT\nSYNC',
        cap_face={'dia': 10.54, 'ring': {'inner_dia': 10.54, 'outer_dia': 11.58, 'color': ORANGE}, 'bg': '#141416', 'text': 'BEAT\nSYNC', 'text_color': ORANGE, 'text_mm': 1.85,
                  'note': 'dark face with orange text inside a lit orange ring (maker render); drawn by model/extra.js'},
        function='sync tempo and beat grid to the master deck; hold 1 s: set as master (rekordbox) / reset tempo (djay) / cancel sync (Serato)',
        shift_fn='pad mode selection (pads 1-4); both BEAT SYNC held 1 s: cancel the Bluetooth link', note=tagR, conf=conf(h='est', th=0.6))
    P(id=f'{side}.beat_sync_bezel', kind='recess_ring', centre=[X(100.721), 129.405], r0=5.95, r1=7.05, color='#111113', note='dark bezel round the key (maker render, est)')
    FRAME(f'{side}.pad_mode', 'PAD MODE', X(100.932), 139.779, 15.85, 3.89)
    # --- cue, play ---
    for cid, nm, y, txt, icon, col, ref, fn, sh in (('cue', 'CUE', 157.912, 'CUE', None, ORANGE, '4', 'cue: set, return to and preview the cue point', 'return to the track start'),
                                                     ('play', 'PLAY/PAUSE', 184.722, None, 'play_pause', GREEN, '5', 'play / pause', 'stutter from the temporary cue (Serato)')):
        c = add(id=f'{side}.{cid}', section=side, type='button', name=nm, manual_ref='deck ' + ref, x=X(18.609), y=y, dia=18.32, hole_dia=18.71, h=1.5,
                shape='round', style='transport cap_lit', light=col, function=fn, shift_fn=sh, note=tagR,
                cap_face={'dia': 16.35, 'ring': {'inner_dia': 16.35, 'outer_dia': 18.32, 'color': col}, 'bg': '#141416', 'text': txt, 'text_color': col, 'text_mm': 2.8,
                          'icon': icon, 'icon_color': col, 'icon_mm': 4.4, 'note': 'dark face with a lit ring and a lit legend (maker render); drawn by model/extra.js'},
                conf=conf(h='est', th=0.6))
        if txt: c['cap_text'] = txt
        if icon: c['cap_icon'] = icon
        P(id=f'{side}.{cid}_bezel', kind='recess_ring', centre=[X(18.609), y], r0=9.3, r1=10.8, color='#111113', note='dark bezel round the key (maker render, est)')
    # --- pads ---
    for r, y in enumerate((159.910, 184.826)):
        for k, x in enumerate((41.55, 61.28, 81.02, 100.75)):
            idx = r * 4 + k + 1
            add(id=f'{side}.pad{idx}', section=side, type='performance_pad', name=f'Performance pad {idx}', manual_ref='deck 2', x=X(x), y=y,
                w=14.74, d=14.74, h=1.5, corner_r=0.95, hole={'w': 15.9, 'd': 15.9}, top={'w': 12.96, 'd': 12.96, 'color': '#19191b'},
                shape='rounded_rect', style='pad_rgb lit_edge', light=ORANGE, photo_color=ORANGE,
                function=f'pad {idx} in the selected mode (hot cue, pad FX, beat loop, sampler)' + ('; in pad mode selection: ' + ('HOT CUE', 'PAD FX', 'BEAT LOOP', 'SAMPLER')[k] if r == 0 else ''),
                note='lit as on the maker render: an orange edge round a dark top (the dark top is drawn by model/extra.js)' + ('' if n == 1 else '; ' + DECK_SRC_NOTE),
                conf=conf(h='est', th=0.6))
    for k, (txt, x) in enumerate((('HOT CUE', 41.78), ('PAD FX', 62.1), ('LOOP', 81.28), ('SAMPLER', 100.91))):
        T(f'{side}.pad_mode_{k + 1}', txt, X(x), 148.88, 2.0)
    T(f'{side}.performance_pads', 'PERFORMANCE PADS', X(71.24), 172.26, 2.5)
    # --- tempo ---
    add(id=f'{side}.tempo', section=side, type='pitch_fader', name='TEMPO slider', manual_ref='deck 7', x=X(126.375), y=153.74,
        slot={'x': X(126.375), 'y0': 120.30, 'y1': 187.105, 'w': 2.86}, travel_mm=V(60, '3p', PAGES + 'review_bonedo.txt', 'bonedo: "mit 60 mm"; the printed scale spans 59.80 mm, the slot 66.8 mm'),
        cap={'w': 16.45, 'd': 18.64, 'h': 12.5, 'color': '#1b1b1d', 'finish': 'black, ribbed dark top with a front and rear step and a white centre line', 'shape': 'pitch'},
        scale={'x0': X(116.78), 'x1': X(136.08), 'y0': 123.781, 'y1': 183.579, 'tick_count': 3, 'majors_y': [123.781, 153.680, 183.579], 'labels': ['\u2013', '0', '+'],
               'drawn_as': 'printed_lines: three full-width rules, minus at the top, plus toward the DJ'},
        h=12.5, shape='slot', style='pitch_60', light=None, orientation='vertical', part_no=V('DNK6839 (tempo knob, black)', 'pub', SM + '#page=7'),
        function='tempo; minus at the top, plus toward the DJ', note='cap drawn at the centre (0) as on the maker render' + ('' if n == 1 else '; ' + DECK_SRC_NOTE),
        conf=conf(h='drw', th=0.5))
    P(id=f'{side}.tempo_scale', kind='printed_lines', x=[X(116.78), X(136.08)], y_list=[123.781, 153.680, 183.579], line_mm=0.55, color=LINE,
      note='three rules, 19.30 mm long, under the slot; the centre one shows as two short dashes beside the cap')
    T(f'{side}.tempo_minus', '\u2013', X(113.62), 123.78, 2.3); T(f'{side}.tempo_zero', '0', X(113.62), 153.68, 2.25); T(f'{side}.tempo_plus', '+', X(113.62), 183.58, 2.25)
    T(f'{side}.tempo_label', 'TEMPO', X(126.66), 191.51, 2.5)

# deck-specific prints (not a plain copy): deck numbers and SEARCH legends sit on the outer / inner side
T('deck_left.deck_number', '1', 125.5, 21.3, 8.86, LEG); T('deck_right.deck_number', '2', 249.3, 20.2, 9.0, LEG)
for side, (x, y, a) in (('deck_left', (20.3, 104.6, 52.8)), ('deck_right', (356.1, 105.9, -51.4))):
    P(id=f'{side}.search', kind='printed_text_rotated', centre=[x, y], rotate_deg=a, text='+ SEARCH \u2013', text_size=1.75, color=DIM,
      frame={'w': 18.8, 'd': 2.6, 'pointed': True}, note='legend in a pointed frame on the jog surround, along the jog edge; drawn by model/extra.js (positive angle = clockwise seen from above)')

# =============================== mixer ===============================
M = 'mixer'
KN = dict(dia=13.9, skirt_dia=14.85, top_dia=10.6, h=18.74, shape='round', style='knob_pointer', light=None, legend_mm=2.5,
          part_no=V('DAA1501 (knob, black with a white line), 8 used', 'pub', SM + '#page=7'))
KC = conf(h='drw', th=0.4)
for n, x in ((1, 162.794), (2, 214.510)):
    for band, y, ly in (('HI', 17.326, 4.50), ('MID', 42.930, 29.92), ('LOW', 68.390, 55.34)):
        add(id=f'mixer.eq_{band.lower()}_{n}', section=M, type='knob', name=f'EQ {band}, channel {n}', manual_ref='mixer 2', x=x, y=y,
            label=band, label_gap_mm=gap(y, 7.425, ly), function=f'{band.lower()} band boost / cut', conf=KC, **KN)
        for k, a in enumerate((-90.0, 60.3, 119.7)):
            TICK(f'mixer.eq_{band.lower()}_{n}_tick_{k + 1}', x, y, a, 7.5, 10.1, 0.9, LEG)
    add(id=f'mixer.cfx_{n}', section=M, type='knob', name=f'CFX (colour FX), channel {n}', manual_ref='mixer 3', x=x, y=93.638,
        label='CFX', label_gap_mm=gap(93.638, 7.425, 81.73), function='colour effect (filter by default); with SMART CFX on: the smart effect level', conf=KC, **KN)
    # tapered scale arcs: thin at 12 o'clock, 1.5 mm wide at the lower end (drawn as four segments of growing width)
    for k, (a0, a1, lw, rr) in enumerate(((-88, -52, 0.45, 9.35), (-52, -16, 0.75, 9.45), (-16, 22, 1.05, 9.55), (22, 58, 1.4, 9.7))):
        P(id=f'mixer.cfx_{n}_arc_r{k + 1}', kind='printed_arc', centre=[x, 93.638], r=rr, from_deg=a0, to_deg=a1, color=ARC, line_mm=lw)
        P(id=f'mixer.cfx_{n}_arc_l{k + 1}', kind='printed_arc', centre=[x, 93.638], r=rr, from_deg=180 - a1, to_deg=180 - a0, color=ARC, line_mm=lw)
    sx = (162.788, 214.712)[n - 1]
    add(id=f'mixer.channel_fader_{n}', section=M, type='channel_fader', name=f'Channel fader {n}', manual_ref='mixer 5', x=sx, y=141.22,
        slot={'x': sx, 'y0': 118.366, 'y1': 164.109, 'w': 2.70}, travel_mm=V(None, 'pub', None, 'not published; slot 45.74 mm, printed scale 38.8 mm'),
        cap={'w': 20.28, 'd': 8.65, 'h': 16.3, 'color': '#1b1b1d', 'finish': 'black, flat top with a front and rear step, white index line'},
        scale={'x0': round(sx - 11.51, 2), 'x1': round(sx + 11.51, 2), 'y0': 122.0, 'y1': 160.8, 'tick_count': 11, 'drawn_as': 'printed_line rules, tapering from 23.0 to 13.1 mm'},
        h=16.3, shape='slot', style='channel_45 flat', light=None, orientation='vertical', part_no=V('DAC3440 (fader knob, black), 3 used', 'pub', SM + '#page=7'),
        function='channel volume', shift_fn='fader start', note='cap drawn where the manual drawing and the maker render show it (mid travel)', conf=conf(h='drw', th=0.4))
    sc_x = (162.5, 214.4)[n - 1]
    for i, (y, wd) in enumerate(((122.0, 23.02), (125.9, 21.77), (129.8, 20.77), (133.6, 19.78), (137.5, 18.78), (141.4, 17.78), (145.3, 16.79), (149.2, 15.79), (153.1, 14.79), (157.0, 13.80), (160.8, 13.05))):
        lw = 0.55 if i in (0, 10) else 0.30
        LINE_(f'mixer.ch{n}_scale_{i + 1}', sc_x - wd / 2, y - lw / 2, sc_x + wd / 2, y + lw / 2)
T('mixer.eq_label_1', 'EQ', 149.56, 42.69, 2.5); T('mixer.eq_label_2', 'EQ', 228.0, 42.69, 2.5)
# centre strip
add(id='mixer.bt_midi', section=M, type='led_meter', name='Bluetooth MIDI indicator', manual_ref='mixer (indicator)', x=188.741, y=17.308, w=4.63, d=1.44,
    leds={'count': 1, 'pitch': 0, 'y0': 17.308, 'shape': 'rect', 'w': 4.63, 'd': 1.44, 'colors': [LIME], 'lit': 1}, orientation='horizontal', light=LIME,
    function='flashing: not connected over Bluetooth; solid: connected; off: DJ software found over USB', conf=conf(h='est', th=0.5))
P(id='mixer.bt_phone_icon', kind='printed_frame', rect=[187.1, 9.61, 190.3, 14.39], r=0.6, line_mm=0.35, color=LEG, note='phone outline (3.19 x 4.78 mm)')
P(id='mixer.bt_wave_1', kind='printed_arc', centre=[188.68, 9.6], r=1.5, from_deg=-140, to_deg=-40, color=LEG, line_mm=0.35, note='two signal arcs above the phone')
P(id='mixer.bt_wave_2', kind='printed_arc', centre=[188.68, 9.6], r=2.55, from_deg=-135, to_deg=-45, color=LEG, line_mm=0.35)
P(id='mixer.model_name', kind='brand_mark', rect=[177.86, 41.02, 199.92, 44.58], note='model name; leave blank')
add(id='mixer.master_cue', section=M, type='button', name='MASTER CUE', manual_ref='mixer 1', x=188.646, y=59.269, w=13.51, d=5.45, h=1.5, corner_r=0.5,
    hole={'w': 16.0, 'd': 8.0}, shape='rounded_rect', style='framed', light=ORANGE, cap_text='MASTER',
    function='send the master output to the headphones', shift_fn='Sound Color FX on/off (SMART CFX on/off except rekordbox for iOS/Android)', conf=conf(h='est', th=0.6))
FRAME('mixer.smart_cfx', 'SMART CFX', 188.7, 66.1, 16.25, 3.89)
T('mixer.headphones', 'HEADPHONES', 188.68, 72.94, 2.5)
for n, x in ((1, 181.214), (2, 196.115)):
    add(id=f'mixer.hp_cue_{n}', section=M, type='button', name=f'Headphones CUE, channel {n}', manual_ref='mixer 4', x=x, y=81.371, w=6.34, d=6.34, h=1.5, corner_r=0.5,
        hole={'w': 8.6, 'd': 8.6}, shape='rounded_rect', style='framed', light=ORANGE, cap_text=str(n),
        function=f'send channel {n} to the headphones', shift_fn='change the SMART CFX preset', conf=conf(h='est', th=0.6))
FRAME('mixer.fx_select', 'FX SELECT', 188.7, 88.8, 20.23, 3.89)
P(id='mixer.fx_select_left', kind='printed_text', rect=[179.6, 87.75, 181.4, 89.75], text='\u25c0', text_size=1.6, color=DIM)
P(id='mixer.fx_select_right', kind='printed_text', rect=[196.0, 87.75, 197.8, 89.75], text='\u25b6', text_size=1.6, color=DIM)
P(id='mixer.maker_logo', kind='brand_mark', rect=[181.4, 101.4, 196.4, 114.4], note='maker logo and name above the faders; leave blank')
add(id='mixer.smart_fader', section=M, type='button', name='SMART FADER', manual_ref='mixer 6', x=188.739, y=158.245, dia=11.58, hole_dia=11.98, h=1.5, shape='round',
    style='round_ring_lit cap_lit', light=ORANGE, cap_text='SMART\nFADER',
    cap_face={'dia': 10.54, 'ring': {'inner_dia': 10.54, 'outer_dia': 11.58, 'color': ORANGE}, 'bg': '#141416', 'text': 'SMART\nFADER', 'text_color': ORANGE, 'text_mm': 1.7,
              'note': 'dark face with orange text inside a lit orange ring (maker render); drawn by model/extra.js'},
    function='SMART FADER on/off (djay: Crossfader Fusion)', note='flashes when the USB power is abnormal (service manual)', conf=conf(h='est', th=0.6))
P(id='mixer.smart_fader_bezel', kind='recess_ring', centre=[188.739, 158.245], r0=5.95, r1=7.05, color='#111113')
add(id='mixer.crossfader', section=M, type='crossfader', name='Crossfader', manual_ref='mixer 7', x=188.745, y=188.507,
    slot={'y': 188.652, 'x0': 164.69, 'x1': 212.80, 'w': 2.70}, travel_mm=V(None, 'pub', None, 'not published; slot 48.11 mm'),
    cap={'w': 8.23, 'd': 20.28, 'h': 16.3, 'color': '#1b1b1d', 'finish': 'black, white index line'},
    h=16.3, shape='slot', style='crossfader flat', light=None, orientation='horizontal', part_no=V('DAC3440 (fader knob, black)', 'pub', SM + '#page=7'),
    function='blend channels 1 and 2', shift_fn='fader start', conf=conf(h='drw', th=0.4))
P(id='mixer.xf_marks', kind='printed_lines', x=[168.7, 188.6, 208.6], y=[177.11, 199.69], line_mm=0.55, color=LINE, note='three vertical marks across the crossfader slot, 22.58 mm tall')
# left end of the top face: output icons above the side jacks
P(id='deck_left.master_out_icon', kind='printed_icon_x', icon='speaker', rect=[3.75, 26.5, 8.65, 30.12], color=LEG, note='speaker icon next to the master output on the left end; drawn by model/extra.js')
P(id='deck_left.headphones_out_icon', kind='printed_icon', icon='headphones', rect=[4.5, 75.8, 7.7, 79.0], color=LEG, note='headphones icon next to the headphones output')

# =============================== rear, left faces ===============================
rc = {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.4, 'size': 0.4}}
rear_controls = [
    {'id': 'rear.kensington', 'name': 'Kensington security slot', 'type': 'socket', 'manual_ref': 'rear 2', 'x': 100.44, 'z': 18.24, 'w': 3.03, 'hgt': 7.03, 'style': 'kensington', 'label': 'lock icon'},
    {'id': 'rear.usb', 'name': 'USB-C port (power and computer / iOS / Android connection)', 'type': 'socket', 'manual_ref': 'rear 1', 'x': 117.93, 'z': 14.12,
     'opening': {'w': 8.27, 'hgt': 2.62}, 'w': 8.82, 'hgt': 3.17, 'style': 'usb_c', 'label': 'phone / laptop icons',
     'note': 'opening 7.87 x 2.22 mm inside an 8.82 x 3.17 mm shell; engine opening = inner + 0.4 mm'},
]
for c in rear_controls:
    c['x_rear_view'] = round(W - c['x'], 2); c['surface'] = 'rear'; c['conf'] = rc; c['src'] = REAR
rear_prints = [
    {'kind': 'printed_icon', 'icon': 'lock', 'x': 93.1, 'z': 18.7, 'size': 3.4},
    {'kind': 'printed_icon', 'icon': 'phone', 'x': 114.0, 'z': 20.2, 'size': 3.6},
    {'kind': 'printed_icon', 'icon': 'laptop', 'x': 120.9, 'z': 20.2, 'size': 4.2},
]
for p in rear_prints:
    p['x_rear_view'] = round(W - p['x'], 2)
lc = {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.5, 'size': 0.4}}
left_controls = [
    {'id': 'left.master_out', 'name': 'Master output, 3.5 mm stereo mini jack', 'type': 'socket', 'manual_ref': 'side 1', 'y': 20.17, 'z': 19.08, 'dia': 7.46, 'hole_dia': 4.06,
     'rings_dia': [7.46, 6.61, 5.85], 'protrude': 0.5, 'style': 'jack_3_5', 'label': 'speaker icon (on the top face)'},
    {'id': 'left.master_level', 'name': 'Master level knob', 'type': 'knob', 'manual_ref': 'side 2', 'y': 35.05, 'z': 19.0, 'dia': 6.2, 'protrude': 5.2, 'style': 'knob_pointer',
     'scale_ring_dia': 10.9, 'note': 'small knurled knob standing 5.1 to 5.3 mm proud of the end face (top drawing: the knobs are the 5.26 mm beyond the body)'},
    {'id': 'left.headphones_out', 'name': 'Headphones output, 3.5 mm stereo mini jack (32 ohm or more)', 'type': 'socket', 'manual_ref': 'side 3', 'y': 67.87, 'z': 19.08, 'dia': 7.46,
     'hole_dia': 4.06, 'protrude': 0.5, 'style': 'jack_3_5', 'label': 'headphones icon (on the top face)'},
    {'id': 'left.headphones_level', 'name': 'Headphones level knob', 'type': 'knob', 'manual_ref': 'side 4', 'y': 82.75, 'z': 19.0, 'dia': 6.2, 'protrude': 5.2, 'style': 'knob_pointer',
     'scale_ring_dia': 10.9},
]
for c in left_controls:
    c['surface'] = 'left'; c['conf'] = lc; c['src'] = SIDE
left_prints = [{'kind': 'printed_arc', 'y': 35.05, 'z': 19.0, 'r': 5.45, 'from_deg': 0, 'to_deg': 360, 'line_mm': 0.3, 'color': '#6d6f73', 'note': 'ring round the knob (10.9 mm)'},
               {'kind': 'printed_arc', 'y': 82.75, 'z': 19.0, 'r': 5.45, 'from_deg': 0, 'to_deg': 360, 'line_mm': 0.3, 'color': '#6d6f73'}]


# =============================== assemble ===============================
def main(sources_path, out):
    sources = json.load(open(sources_path))
    keep = ('file', 'url', 'page_url', 'kind', 'view', 'source_type', 'owner', 'pixels', 'notes')
    ref_files = [{k: s.get(k) for k in keep} for s in sources if s.get('file')]
    ref_links = [{k: s.get(k) for k in ('url', 'page_url', 'kind', 'owner', 'notes')} for s in sources if not s.get('file')]
    d = {
        'schema_version': '1.1', 'id': 'ddj-flx2', 'generated': datetime.date.today().isoformat(),
        'identity': {
            'brand': 'AlphaTheta', 'model': 'DDJ-FLX2', 'maker': 'AlphaTheta Corporation (Japan)', 'category': 'controller', 'decks': 2, 'mixer_channels': 2,
            'year_released': V(2024, 'pub', PAGES + 'press_alphatheta_introducing-ddj-flx2.txt', 'maker news item dated October 29, 2024'),
            'item_no': None, 'library_id': 'alphatheta-ddj-flx2', 'status': 'current',
            'naming': 'Show as "in the style of a compact 2-channel DJ controller"; never as the maker\'s or as affiliated.',
            'colours': [V('black', 'pub', PAGES + 'alphatheta_product_ddj-flx2.txt', 'the product page shows one black version (image "black-main")')],
            'variants': [],
            'variants_note': 'No colour, region or bundle variants were found in the saved pages. The DDJ-200 (Pioneer DJ; bonedo: released "knapp 5 Jahre" before the FLX2) is the predecessor, a different unit, not a variant: '
                             'MusicRadar calls the FLX2 "the successor to Pioneer DJ\'s DDJ-200"; DJTips says it "looks very similar to the DDJ-200" but adds the built-in audio interface the DDJ-200 lacked; bonedo calls it the "designierte Nachfolger". The DDJ-200 was not measured.',
            'predecessor': {'model': 'DDJ-200', 'relation': V('predecessor ("successor to Pioneer DJ\'s DDJ-200")', '3p', PAGES + 'press_musicradar.txt'),
                            'differs': [V('no built-in audio interface on the DDJ-200 (no master / headphones outputs)', '3p', PAGES + 'review_digitaldjtips.txt')],
                            'same': V('"looks very similar to the DDJ-200 ... a small black plastic box"', '3p', PAGES + 'review_digitaldjtips.txt')},
            'sibling': 'DDJ-FLX4 (larger 2-channel controller of the same family, measured in ../ddj-flx4/)'},
        'coordinate_system': {
            'units': 'mm', 'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ',
            'front_panel': 'plain', 'rear_panel': 'x in the unit frame (mirrored in a rear view); x_rear_view from the viewer\'s left; z up from the desk',
            'left_panel': 'y from the rear edge (as on top), z up from the desk', 'right_panel': 'plain end face (no I/O)',
            'heights': f'h is height above the top face; the top face is {TOPZ} mm above the desk',
            'note': 'I/O: USB-C and Kensington slot on the rear; master out, master level, headphones out and headphones level on the left end. The front and the right end are plain.'},
        'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party', 'drw': 'measured on the maker\'s to-scale vector drawing in the manual, scaled by the published width 383.2 mm',
                            'photo': 'measured on a maker render or photo scaled by a published size', 'est': 'estimate', 'mem': 'model memory, not checked'},
        'body': {
            'published': {
                'width_mm': V(383.2, 'pub', SPEC, 'max. dimensions: includes the two small knobs on the left end'), 'depth_mm': V(208, 'pub', SPEC),
                'height_mm': V(48.2, 'pub', SPEC, 'max. dimensions'),
                'weight_kg': V(1.2, 'pub', SPEC, '1.2 kg (2.6 lbs)'),
                'conflicts': [
                    'Height: the maker publishes 48.2 mm. The manual\'s rear and side elevations give 48.6 mm from the desk to the knob pointer ridge on the outline centre-lines (49.0 mm to the outside of the drawn outline); the maker\'s rear render (alpha mask, 8.305 px/mm) gives 48.0 mm. All three are recorded; the model follows the drawing (top face 29.4 + knob 19.2).',
                    'Size: 383.2 x 208 x 48.2 mm (manual, product page, press page, DJTips, bonedo spec box "383,2 x 48,2 x 208 mm"); bonedo\'s prose says "38 x 48 x 21 cm" (garbled).',
                    'Jog: no maker figure. bonedo says "100-mm-Jogwheels"; the drawing gives a 92.6 mm flat top, 94.5 mm top edge and 106.3 mm platter edge, so the 100 mm is between the two.',
                    'Tempo: bonedo says the tempo fader is 60 mm; the printed scale spans 59.80 mm, the slot 66.8 mm.',
                    'Master rated output: manual "1 Vrms / 10 kohm", service manual "1 Vrms / 10 ohm" (typo in one of them).',
                    'Pad modes: the top print and the manual say HOT CUE, PAD FX, (BEAT) LOOP, SAMPLER; the Serato page lists "Hot Cue, Pad FX, Beat Jump and Sampler".']},
            'measured': {
                'top_face_width_mm': V(W, 'drw', TOPD, 'body outline 384.47 pt x 0.983017 mm/pt; with the left-end knobs 383.20 mm (the scale)'),
                'top_face_depth_mm': V(D, 'drw', TOPD, 'body outline 211.50 pt x 0.983017 mm/pt'),
                'left_knobs_beyond_body_mm': V(5.26, 'drw', TOPD, 'the side knobs stand 5.26 mm out of the left end'),
                'top_face_above_desk_mm': V(TOPZ, 'drw', REAR, 'rear elevation 29.40 mm; side elevation 29.4 mm; maker rear render 29.3 to 29.8 mm'),
                'body_bottom_above_desk_mm': V(2.55, 'drw', REAR, 'the feet lift the body 2.51 to 2.57 mm'),
                'tallest_part_above_top_mm': V(19.2, 'drw', REAR, 'EQ / CFX knob pointer ridge (+19.19 mm), knob top +18.74 mm; fader caps +16.3 mm'),
                'overall_height_mm': V(48.6, 'drw', REAR, 'outline centre-lines of the rear and side elevations (49.0 mm to the outside of the drawn outline); maker rear render 48.0 mm; the maker publishes 48.2 mm'),
                'top_plate_lip_mm': {'z0': 7.45, 'z1': TOPZ, 'c': 'drw', 'note': 'the walls are vertical from the top face down to about 7.45 mm above the desk'},
                'wall_draft_mm': {'at_z': [7.45, 3.7, 2.55], 'inset': [0.0, 8.0, 13.5], 'c': 'drw',
                                  'note': 'ends (rear elevation) and front (side elevation): a chamfer in to 8.0 mm at 3.7 mm, then a curve in to 13.5 to 14 mm at the underside. The rear wall goes straight down to the underside (side elevation); the engine shell drafts all round, so model/extra.js fills the rear back in.',
                                  'rear_wall_vertical': True},
                'parting_line_z_mm': V(6.2, 'drw', SIDE, 'a line at 6.0 to 6.5 mm on the end and front elevations (bottom pan joint)'),
                'scale_checks': [
                    'Top drawing scaled by the published width 383.2 mm over the silhouette (body plus left-end knobs): body depth 207.91 mm against the published 208 mm (-0.09 mm, -0.04 %). Circles measure round (x = y), so the drawing has one scale.',
                    'Tempo scale on the drawing 59.80 mm against bonedo\'s 60 mm tempo fader (3p): -0.33 %.',
                    'Maker top render (alphatheta.com 3500 x 2045): body aspect 1.813 against the drawing\'s 1.818 (-0.27 %); Serato flat top render 1571 x 865 px: 1.816.',
                    'Rear elevation p.24 on its own scale (383.2 mm over the body plus knobs): body 377.60 mm against the top drawing\'s 377.94 mm (-0.09 %).',
                    'Right deck: keys, pads and tempo repeat the left deck at +235.234 mm (spread under 0.05 mm); the jogs are 235.34 mm apart.']},
            'silhouette_top': {'shape': 'rounded rectangle', 'corner_radius_mm': V(7.84, 'drw', TOPD), 'outline_mm': [[0, 0], [W, 0], [W, D], [0, D]],
                               'extras': 'no handles or cheeks; two small knobs stand 5.26 mm out of the left end; nothing sticks out at the rear.'},
            'modules': [
                {'id': 'deck_left', 'rect': [0, 0, 142.297, D], 'note': 'deck 1'},
                {'id': 'mixer', 'rect': [142.297, 0, 235.2, D], 'note': 'mixer'},
                {'id': 'deck_right', 'rect': [235.2, 0, W, D], 'note': 'deck 2: the left deck moved +235.234 mm, not mirrored (deck number and SEARCH legend are placed per side)'}],
            'seams': [{'x': 142.297, 'y0': 3.77, 'y1': 200.61, 'width_mm': 0.7, 'c': 'drw', 'note': 'thin groove between the deck and mixer areas (0.70 mm line on the drawing)'},
                      {'x': 235.2, 'y0': 3.77, 'y1': 200.61, 'width_mm': 0.7, 'c': 'drw'},
                      {'note': 'a horizontal parting line runs round the shell about 6.2 mm above the desk (end and front elevations)', 'c': 'drw'}],
            'end_caps': None,
            'front_fascia': {'print': 'plain (side elevation p.25 and maker front-angle render)', 'controls': []},
            'feet': {'count': V(4, 'est', REAR, 'the rear elevation shows two feet (x 29.4 and 348.3) and the side elevation two (y 15.66 and 183.75); 4 assumed, one near each corner'),
                     'shape': 'round rubber pads (est)', 'diameter_mm': V(10.5, 'drw', REAR, 'about 10.5 mm wide in both elevations'), 'height_mm': V(2.55, 'drw', REAR, '2.1 to 2.57 mm'),
                     'centres_mm': [{'x': 29.4, 'y': 15.66}, {'x': 348.3, 'y': 15.66}, {'x': 29.4, 'y': 183.75}, {'x': 348.3, 'y': 183.75}],
                     'conf': {'pos': 'drw', 'tol_mm': {'pos': 1.5}}, 'src': SIDE, 'note': 'x from the rear elevation (converted to the unit frame), y from the side elevation'},
            'underside': {'screws': None, 'label': None,
                          'finish': 'not seen: the only underside photos (a Reverb listing) were fetched past a block and removed in Step 0; the service manual exploded view (p.14) shows the top only'},
            'side_insets': [],
            'top_plate_finish': 'matte black plastic, one piece over decks and mixer, with two thin grooves; legends white, frames and secondary text grey',
            'engine': {'body_color': '#1e1f1f', 'face_color': '#1e1f1f', 'top_color': '#1d1e1e', 'legend_color': LEG, 'legend_dim_color': DIM,
                       'top_roughness': 0.86, 'body_roughness': 0.78, 'skip_face_prints': True,
                       'note': 'engine hints only; the drafted shell\'s steep low chamfer makes the engine lean face prints the wrong way, so model/extra.js draws the rear and left-end legends'}},
        'materials': [
            {'part': 'housing (shell and top)', 'material': V('plastic', '3p', PAGES + 'review_bonedo.txt', '"Das Geraet besteht aus Kunststoff"'), 'finish': 'matte black', 'color': '#2a2b2b',
             'color_src': 'sampled on the real photo ' + REAL + ' (about #2b2d2c unlit) and the maker render (#252525); the engine hint #1d1e1e is darker because the viewer lighting lifts it (checked on the solved-camera comparisons)'},
            {'part': 'jog top', 'material': V('plastic, touch-sensing top', 'pub', MAN + '#page=13'), 'finish': 'matte dark grey, printed ring and ticks', 'color': '#37393b',
             'part_no': V('jog plate DAH3457', '3p', PAGES + 'retailer_avlgear_DAH3457.txt')},
            {'part': 'jog rim', 'material': V('plastic', 'est', None), 'finish': 'black, 18 oval finger dimples and dotted lines between them', 'color': '#1c1d1e'},
            {'part': 'knobs (EQ, CFX)', 'material': V('plastic', 'est', None), 'finish': 'black, ribbed grip, white pointer line', 'color': '#1b1c1b',
             'part_no': V('DAA1501 x 8', 'pub', SM + '#page=7')},
            {'part': 'performance pads', 'material': V('rubber pads with single-colour backlight', '3p', PAGES + 'review_digitaldjtips.txt', '"single-colour performance pads"'),
             'finish': 'dark top, lit orange edge (maker render); grey when unlit (real photos)', 'color': '#19191b'},
            {'part': 'fader caps', 'material': V('plastic', 'est', None), 'finish': 'black, white index line', 'color': '#1b1b1d', 'part_no': V('DAC3440 x 3', 'pub', SM + '#page=7')},
            {'part': 'tempo caps', 'material': V('plastic', 'est', None), 'finish': 'black, ribbed top', 'color': '#1b1b1d', 'part_no': V('DNK6839 x 2', 'pub', SM + '#page=7')},
            {'part': 'CUE / PLAY / BEAT SYNC / SMART FADER keys', 'material': V('plastic key with a light-guide ring', 'est', None), 'finish': 'dark face, lit ring and legend', 'color': '#141416'}],
        'specs': {
            'release': V('announced 2024-10-29', 'pub', PAGES + 'press_alphatheta_introducing-ddj-flx2.txt'),
            'software': [V('rekordbox for Mac/Windows and iOS/Android', 'pub', PAGES + 'alphatheta_product_ddj-flx2.txt'), V('djay Pro for Mac/Windows, djay for iOS/Android', 'pub', PAGES + 'alphatheta_product_ddj-flx2.txt'),
                         V('Serato DJ Lite; Serato DJ Pro with a licence', 'pub', PAGES + 'alphatheta_product_ddj-flx2.txt'), V('Traktor Play', 'pub', PAGES + 'alphatheta_product_ddj-flx2.txt'),
                         V('VirtualDJ mapping documented', '3p', PAGES + 'virtualdj_manual_alphatheta_ddjflx2.txt')],
            'decks': 2, 'channels': 2,
            'controls_count': V('5 faders, 8 knobs and 28 buttons on top, plus two jog wheels', '3p', PAGES + 'review_bonedo.txt', 'matches the drawing: 2 x (SHIFT, SYNC, CUE, PLAY, 8 pads) + MASTER CUE, 2 HP CUE, SMART FADER'),
            'pads': V('16 pads (8 per deck), single-colour backlight; modes Hot Cue, Pad FX, Beat Loop, Sampler (chosen with SHIFT + BEAT SYNC, then pads 1-4)', 'pub', MAN + '#page=43'),
            'jog': {'touch': V('touch top; outer section for pitch bend', 'pub', MAN + '#page=13'), 'display': V('none', 'drw', TOPD),
                    'diameter_mm': [V(106.27, 'drw', TOPD, 'platter edge at the top face'), V(92.64, 'drw', TOPD, 'flat top'), V(100, '3p', PAGES + 'review_bonedo.txt', '"Die 100-mm-Jogwheels"')]},
            'faders': {'channel_mm': V(None, 'pub', None, 'not published; slot 45.74 mm'), 'crossfader_mm': V(None, 'pub', None, 'not published; slot 48.11 mm'),
                       'tempo_mm': V(60, '3p', PAGES + 'review_bonedo.txt', '"mit 60 mm"; printed scale 59.80 mm')},
            'fx': V('CFX per channel (Sound Color FX / filter), SMART CFX (SHIFT + MASTER CUE), SMART FADER, PAD FX; no beat FX', 'pub', MAN + '#page=20'),
            'mic': V('no microphone input', '3p', PAGES + 'review_digitaldjtips.txt'),
            'meters': V('no level meters, no gain knobs', '3p', PAGES + 'review_digitaldjtips.txt'),
            'audio': {'sampling_rate': V('44.1 kHz / 48 kHz', 'pub', SPEC), 'converters': V('16 bit / 24 bit D/A', 'pub', SPEC),
                      'frequency_response': V('20 Hz - 20 kHz (USB)', 'pub', SPEC), 'snr_db': V(102, 'pub', SPEC), 'thd': V('0.006 %', 'pub', SPEC),
                      'master_output_impedance': V('1 kohm or less', 'pub', SPEC), 'headphones_output_impedance': V('10 ohm or less', 'pub', SPEC),
                      'master_rated_output': [V('1 Vrms / 10 kohm', 'pub', SPEC), V('1 Vrms / 10 ohm', 'pub', SM + '#page=3', 'service manual spec table; probably a typo')],
                      'headphones_note': V('use headphones of 32 ohm or more', 'pub', SIDE)},
            'power': {'bus_power': V('DC 5 V, 500 mA over USB-C', 'pub', SPEC), 'adapter': V('USB power adapter or mobile battery, 5 V 500 mA or more (not supplied)', 'pub', REAR)},
            'wireless': V('Bluetooth Low Energy (MIDI only), about 10 m, 2.4 GHz, FH-SS', 'pub', PAGES + 'press_alphatheta_introducing-ddj-flx2.txt'),
            'environment': V('+5 to +35 degC, 5 to 85 % humidity (no condensation)', 'pub', SPEC),
            'accessories': V('USB-C to USB-C cable (DDE1158), quick start guide, precautions, warranty (some regions)', 'pub', SM + '#page=3'),
            'midi': V('MIDI message list published by the maker', 'pub', 'raw/manuals/DDJ-FLX2_MIDI_Message_List_E1.pdf'),
            'price': [V('$179 / GBP 159', '3p', PAGES + 'press_musicradar.txt'), V('$179 / GBP 159 / EUR 189', '3p', PAGES + 'review_digitaldjtips.txt')]},
        'io': [
            {'panel': 'rear', 'id': 'rear.usb', 'type': 'USB-C', 'role': 'power (bus power or USB adapter) and computer / iOS / Android connection', 'count': 1},
            {'panel': 'rear', 'id': 'rear.kensington', 'type': 'security slot', 'role': 'Kensington lock', 'count': 1},
            {'panel': 'left', 'id': 'left.master_out', 'type': '3.5 mm stereo mini jack', 'role': 'master output', 'count': 1},
            {'panel': 'left', 'id': 'left.master_level', 'type': 'knob', 'role': 'master level', 'count': 1},
            {'panel': 'left', 'id': 'left.headphones_out', 'type': '3.5 mm stereo mini jack', 'role': 'headphones (32 ohm or more)', 'count': 1},
            {'panel': 'left', 'id': 'left.headphones_level', 'type': 'knob', 'role': 'headphones level', 'count': 1},
            {'panel': 'none', 'id': 'bluetooth', 'type': 'Bluetooth LE', 'role': 'MIDI link to iOS / Android', 'count': 1}],
        'top_panel': {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': prints,
                      'print_source': 'every legend, frame, rule and scale is redrawn from the positions measured on the manual drawing (tools/build_dossier.py); brand_mark zones stay blank'},
        'left_panel': {'size_mm': [D, TOPZ], 'controls': left_controls, 'prints': left_prints, 'note': 'master and headphones outputs with their level knobs'},
        'right_panel': {'size_mm': [D, TOPZ], 'controls': [], 'prints': [], 'note': 'plain end'},
        'front_panel': {'controls': [], 'prints': [], 'note': 'plain'},
        'rear_panel': {'controls': rear_controls, 'prints': rear_prints},
        'internals': {
            'known': [
                'Service manual DRT2026 (maker, 14 pp.) saved: knob parts DAA1501 x 8 (EQ / CFX, black with a white line), DNK6839 x 2 (tempo, black), DAC3440 x 3 (channel and crossfader, black); 13 knobs come off first in disassembly (p.7).',
                'Knob fitting specs (p.7): fader / tempo knob overlap 1.35 +/- 0.8 mm, EQ knob 1.0 +/- 0.8 mm; channel faders set to the rear, tempo centre-aligned on reassembly.',
                'Power check: SMART FADER flashes when the USB VBUS voltage is outside 4.2 to 6 V (p.6); the unit goes into demo mode after 10 minutes idle.',
                'Firmware update over USB (USB VID 2B73, PID 004D / 0055 / 0056 / 0057) or from rekordbox for iOS/Android over Bluetooth (pp.8-12).',
                'Exterior parts list (p.14) and packing (p.13): USB cable DDE1158.',
                'Jog plate service part DAH3457 (AVL Gear listing, 3p).',
                'USB audio: 16/24 bit, 44.1/48 kHz; master and headphones outputs only, no inputs (manual).',
                'Bluetooth LE radio for MIDI to mobile devices; audio over Bluetooth is not supported (DJTips, manual).'],
            'not_known': ['board layout and chip set', 'fader and pot part numbers and travel', 'jog sensor design', 'Bluetooth module and FCC ID', 'screw count and underside layout'],
            'note': 'No teardown, schematic or board photos were found; the service manual covers checks, knobs, firmware and the exterior parts only (raw/NOT-FOUND.md).'},
        'models_3d': {'exact': None, 'nearest': [], 'searched': ['CGTrader and TurboSquid (paid models, links only, nothing downloaded)'],
                      'note': 'nothing downloaded or traced; the model is procedural from this dossier'},
        'reference_files': ref_files, 'reference_links': ref_links,
        'gaps': [
            'No underside view: feet are placed from the rear and side elevations; screws and label unknown (the Reverb underside photos were removed in Step 0).',
            'Overall height: drawing 48.6 mm, maker rear render 48.0 mm, published 48.2 mm (recorded side by side).',
            'Fader travel is not published (only slot and scale lengths from the drawing; tempo 60 mm from bonedo).',
            'Pad and key lit colours follow the maker render (orange, PLAY green); the real unit shows grey pads and rings when idle.',
            'Knob grip: the real EQ / CFX knobs have a fine ribbed grip with a skirt; the model uses the engine\'s ribbed knob.',
            'No teardown or board photos: internals are part numbers, checks and functions only.',
            'The rear wall is vertical down to the underside; the engine\'s drafted shell is filled back in by model/extra.js.']}
    for c in controls + rear_controls + left_controls:
        for k in [k for k, v in c.items() if v is None]: del c[k]
    json.dump(d, open(f'{out}/dossier.json', 'w'), indent=1, ensure_ascii=False)
    from collections import Counter
    print('top', len(controls), Counter(c['section'] for c in controls), 'prints', len(prints), 'rear', len(rear_controls), 'left', len(left_controls),
          'refs', len(ref_files), len(ref_links))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
