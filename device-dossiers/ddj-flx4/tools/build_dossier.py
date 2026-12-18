"""Build the ddj-flx4 dossier.json from values measured on the maker's to-scale vector drawings
(instruction manual DRI1804A, English: top panel p.11, rear p.34, front p.36), cross-checked on the maker's
orthographic top render (Coolblue copy, 2048 x 1158; the zZounds copy was removed) and real photos.

usage: python3 -I tools/build_dossier.py raw/sources.json .        (run from the device folder)

Scales: top drawing p.11, body outline 384.515 pt = published width 482 mm (1.25353 mm/pt);
rear p.34, body 423.993 pt = 482 mm (1.13681 mm/pt); front p.36, body 423.122 pt = 482 mm (1.13915 mm/pt).
Measuring scripts: tools/measure/*.py. Every number below is read off those paths unless tagged otherwise.
"""
import json, sys, datetime, copy

MAN = 'raw/manuals/DDJ_FLX4_DRI1804A_manual_EN.pdf'
TOPD = MAN + '#page=11'
REAR = MAN + '#page=34'
FRONT = MAN + '#page=36'
SPEC = MAN + '#page=159'
ZZ = 'raw/photos-retailer/coolblue_1864541.jpg'  # was the zZounds copy, removed 2026-12-18 (fetched past a block)
W, D = 482.0, 267.30          # top face; the published 272.8 mm depth includes the rear sockets and knob
DX = 314.70                    # right deck = left deck moved right (not mirrored); see body.measured.scale_checks
TOPZ = 39.98                   # top face above the desk (rear and front elevations agree within 0.01 mm)

LEG = '#e3e4e6'    # main legends
DIM = '#a4a6aa'    # scale text and frames
LINE = '#c9cacd'   # fader scale lines
DARK = '#0c0c0d'   # dark printed rules
ORANGE = '#ff8f2e'
GREEN = '#c6f03a'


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


def FRAME(pid, text, x, y, w, d, color=DIM, size=1.75):
    P(id=pid + '_frame', kind='printed_frame', rect=[round(x - w / 2, 2), round(y - d / 2, 2), round(x + w / 2, 2), round(y + d / 2, 2)], color=color, r=0.4, line_mm=0.3)
    if text: T(pid + '_text', text, x, y + 0.05, size, color, w - 1.0)


def BOX(pid, text, x, y, w, d):
    P(id=pid, kind='printed_box', rect=[round(x - w / 2, 2), round(y - d / 2, 2), round(x + w / 2, 2), round(y + d / 2, 2)], color='#b5b7ba', r=0.5,
      text=text, text_color='#1b1b1d', text_size=1.75)


def LINES(pid, x0, x1, ys, lw, color=LINE):
    P(id=pid, kind='printed_lines', x=[x0, x1], y=[0, 0], y_list=ys, line_mm=lw, color=color,
      note='horizontal rules from x0 to x1 (y [0,0] keeps the engine from drawing end posts)')


# =============================== decks ===============================
DECK_SRC_NOTE = 'right deck: the left deck values moved +%.2f mm' % DX
for side, dx, n in (('deck_left', 0.0, 1), ('deck_right', DX, 2)):
    X = lambda x: round(x + dx, 2)
    tagR = None if n == 1 else DECK_SRC_NOTE
    # --- loop row ---
    for cid, nm, x, ref, lab, ly, fn, sh in (('loop_in', 'Loop in (IN)', 22.89, '1', 'IN', 15.4, 'set the loop in point; with a loop: adjust in point with the jog', 'IN ADJ'),
                                             ('loop_out', 'Loop out (OUT)', 48.36, '2', 'OUT', 15.3, 'set the loop out point and start the loop; reloop/exit', 'OUT ADJ')):
        add(id=f'{side}.{cid}', section=side, type='button', name=nm, manual_ref='deck ' + ref, x=X(x), y=27.40, dia=13.42, hole_dia=16.95, h=1.97,
            shape='round', style='round_dome_lit', light=ORANGE, label=lab, label_gap_mm=gap(27.40, 6.71, ly), legend_mm=2.5,
            function=fn, shift_fn=sh, note=tagR, conf=conf(h='drw', th=0.3))
    add(id=f'{side}.beat_loop', section=side, type='button', name='4 BEAT / EXIT', manual_ref='deck 3', x=X(73.79), y=27.40, dia=9.23, hole_dia=12.16, h=1.51,
        shape='round', style='round_rubber unlit', light=None, label='4 BEAT/EXIT', label_gap_mm=gap(27.40, 4.615, 17.5), legend_mm=2.5,
        function='4-beat auto loop; during a loop: exit', shift_fn='ACTIVE (loop active on/off)', note=tagR)
    for cid, nm, x, icon, ref, sh in (('cue_loop_call_back', 'CUE/LOOP CALL back', 99.28, 'arrow_left', '4', 'DEL (delete memory cue/loop); during a loop: 1/2X'),
                                       ('cue_loop_call_fwd', 'CUE/LOOP CALL forward', 120.24, 'arrow_right', '5', 'MEMORY (store cue/loop); during a loop: 2X')):
        add(id=f'{side}.{cid}', section=side, type='button', name=nm, manual_ref='deck ' + ref, x=X(x), y=27.40, dia=7.70, hole_dia=9.24, h=1.51,
            shape='round', style='round_icon', light='#e8e8ea', cap_icon=icon, function='call the previous/next memory cue or loop', shift_fn=sh, note=tagR)
    add(id=f'{side}.beat_sync', section=side, type='button', name='BEAT SYNC', manual_ref='deck 6', x=X(144.41), y=27.47, dia=11.67, hole_dia=14.73, h=1.58,
        shape='round', style='transport round_ring', light=ORANGE, cap_text='BEAT\nSYNC', label='\u2013 MASTER', label_gap_mm=gap(27.47, 5.835, 17.5), legend_mm=2.5,
        face={'dia': 8.49}, function='sync tempo and beat to the other deck', shift_fn='TEMPO RANGE; hold: set this deck as master', note=tagR)
    # --- jog ---
    add(id=f'{side}.jog', section=side, type='jog_wheel', name='Jog wheel (touch top, outer ring)', manual_ref='deck 16', x=X(83.65), y=112.21,
        dia=132.25, top_dia=116.6, recess_dia=142.31, h=14.70, hub_dia=56.0, hub_color='#262729', top_color='#333437', top_finish='satin', rim_color='#2a2b2e',
        scallops=18, scallop_len_mm=14.9, scallop={'count': 18, 'w_mm': 14.93, 'd_mm': 6.29, 'r_mm': 62.7, 'note': 'oval finger dimples on the rim slope (top-view size); drawn by model/extra.js as dished ovals following the slope'}, shape='round', style='jog_compact_scalloped',
        centre_print={'tick_ring': {'r0': 22.2, 'r1': 24.4, 'count': 120, 'tick_w_mm': 0.45, 'color': '#b9babc'},
                      'silver_ring': {'inner_dia': 32.94, 'outer_dia': 37.70, 'color': '#a9abae'}, 'logo_dia': 9.0, 'logo': 'brand_mark (not drawn)',
                      'note': 'drawn by model/extra.js on the glossy 56 mm centre disc'},
        top_plate_dia=112.2, top_edge_dias=[116.61, 118.57], platter_outer_dia_at_panel=134.28,
        light=None, touch='top is touch-sensitive (manual: "turn the top when Vinyl mode is on")', top_surface='matte grey plate, glossy dark centre disc with a white tick ring and a silver ring',
        profile='front elevation: 132.25 mm at the panel, sloping to 124.4 mm at 10.47 mm, shoulder 118.5 mm at 14.25 mm, flat top 116.6 mm at 14.70 mm; 18 oval finger scallops (14.9 x 6.3 mm) on the slope; sits in a 142.3 mm well',
        function='top: scratch (vinyl mode) / pitch bend; outer ring: pitch bend', shift_fn='SEARCH (fast search)', note=tagR,
        conf=conf(h='drw', th=0.3, ts=0.5))
    # --- shift, cue, play ---
    add(id=f'{side}.shift', section=side, type='button', name='SHIFT', manual_ref='deck 15', x=X(22.85), y=181.90, w=6.96, d=7.21, h=1.6, corner_r=0.8,
        hole={'w': 12.67, 'd': 10.27}, shape='rounded_rect', style='rubber unlit', light=None, function='second function of the other controls', note=tagR,
        conf=conf(h='est', th=0.8))
    for cid, nm, y, txt, icon, col, ref, fn, sh in (('cue', 'CUE', 208.89, 'CUE', None, ORANGE, '14', 'cue: set, return to and preview the cue point', 'return to track start'),
                                                     ('play', 'PLAY/PAUSE', 236.87, None, 'play_pause', GREEN, '13', 'play / pause', 'stutter from the cue point')):
        c = add(id=f'{side}.{cid}', section=side, type='button', name=nm, manual_ref='deck ' + ref, x=X(22.91), y=y, dia=21.96 if cid == 'cue' else 21.48,
                hole_dia=24.4, h=1.44, shape='round', style='transport cap_lit metal_spun', light=col, face={'dia': 19.19 if cid == 'cue' else 18.76},
                bezel_ring_dia=26.38, function=fn, shift_fn=sh, note=tagR,
                cap_face={'dia': 19.19 if cid == 'cue' else 18.76, 'finish': 'spun_black', 'text': txt, 'text_color': col, 'text_mm': 3.4,
                          'icon': icon, 'icon_color': col, 'icon_mm': 5.2, 'note': 'drawn by model/extra.js (legend size and spun finish)'})
        if txt: c['cap_text'] = txt
        if icon: c['cap_icon'] = icon
    # --- pad mode keys and pads ---
    for i, (txt, sub) in enumerate((('HOT CUE', 'KEYBOARD'), ('PAD FX1', 'PAD FX2'), ('BEAT JUMP', 'BEAT LOOP'), ('SAMPLER', 'KEY SHIFT'))):
        x = (50.38, 72.58, 94.78, 116.98)[i]
        add(id=f'{side}.mode_{txt.lower().replace(" ", "_")}', section=side, type='button', name=f'Pad mode: {txt}', manual_ref=f'deck {8 + i}', x=X(x), y=197.05,
            w=17.37, d=6.01, h=1.58, corner_r=0.9, hole={'w': 18.41, 'd': 7.05}, shape='rounded_rect', style='framed', light=ORANGE, cap_text=txt,
            function=f'pad mode {txt}', shift_fn=f'pad mode {sub}', note=tagR)
        FRAME(f'{side}.mode_sub_{i + 1}', sub, X(x + (-0.02 if i else 0.0)), 203.57, 16.05, 3.22)
    for r, y in enumerate((219.84, 242.06)):
        for k, x in enumerate((50.36, 72.56, 94.76, 116.96)):
            idx = r * 4 + k + 1
            add(id=f'{side}.pad{idx}', section=side, type='performance_pad', name=f'Performance pad {idx}', manual_ref='deck 12', x=X(x), y=y,
                w=17.26, d=17.26, h=2.0, corner_r=1.6, hole={'w': 20.18, 'd': 20.18}, top={'w': 15.39, 'd': 15.39, 'color': '#19191b'},
                outer={'w': 18.30, 'd': 18.30}, shape='rounded_rect', style='pad_rgb lit_edge', light=ORANGE, photo_color=ORANGE,
                function=f'pad {idx} in the selected mode (hot cue, pad FX, beat jump, sampler ...)',
                note='lit as on the maker render: an orange edge round a dark top (the dark top is drawn by model/extra.js)' + ('' if n == 1 else '; ' + DECK_SRC_NOTE),
                conf=conf(h='est', th=0.6))
            P(id=f'{side}.pad{idx}_hole_edge', kind='printed_frame', rect=[round(X(x) - 10.45, 2), round(y - 10.45, 2), round(X(x) + 10.45, 2), round(y + 10.45, 2)],
              color='#57595d', r=2.4, line_mm=0.35, note='light edge round the pad opening')
    P(id=f'{side}.shift_hole_edge', kind='printed_frame', rect=[X(22.85 - 6.6), 181.90 - 5.4, X(22.85 + 6.6), 181.90 + 5.4], color='#57595d', r=1.0, line_mm=0.35)
    # --- tempo ---
    add(id=f'{side}.tempo', section=side, type='pitch_fader', name='TEMPO slider', manual_ref='deck 7', x=X(144.33), y=211.89,
        slot={'x': X(144.32), 'y0': 178.30, 'y1': 245.91, 'w': 3.81}, travel_mm=60.0, travel_note='est: printed scale spans 59.95 mm, slot 67.6 mm; travel not published',
        cap={'w': 17.71, 'd': 19.74, 'h': 11.95, 'color': '#1b1b1d', 'finish': 'black, stepped top, white centre line'},
        scale={'x0': X(135.33), 'x1': X(153.49), 'y0': 181.91, 'y1': 241.86, 'tick_count': 13, 'pitch_mm': 5.0, 'majors_y': [181.91, 211.89, 241.86],
               'labels': ['\u2013', '0', '+'], 'drawn_as': 'printed_lines (full-width rules, as on the unit)'},
        h=12.85, shape='slot', style='pitch_60', light=None, orientation='vertical', centre_detent=V(True, 'est', None, 'centre "0" mark; detent not confirmed'),
        function='tempo; minus at the top, plus toward the DJ', note='cap drawn at the centre (0) as on the maker render' + ('' if n == 1 else '; ' + DECK_SRC_NOTE),
        conf=conf(h='drw', th=0.5))
    LINES(f'{side}.tempo_scale_minor', X(135.32), X(153.49), [186.91, 191.90, 196.90, 201.90, 206.89, 216.88, 221.88, 226.88, 231.87, 236.87], 0.28)
    LINES(f'{side}.tempo_scale_major', X(135.33), X(153.49), [181.91, 211.89, 241.86], 1.0)
    T(f'{side}.tempo_minus', '\u2013', X(131.19), 181.91, 2.5)
    T(f'{side}.tempo_zero', '0', X(131.19), 211.89, 2.5)
    T(f'{side}.tempo_plus', '+', X(131.19), 241.86, 2.5)
    T(f'{side}.tempo_label', 'TEMPO', X(144.4), 253.0, 2.6)
    T(f'{side}.play_label', 'PLAY/PAUSE', X(22.4), 253.0, 2.5)
    # --- loop row prints ---
    BOX(f'{side}.in_adj', 'IN ADJ', X(22.91), 40.03, 9.64, 3.60)
    BOX(f'{side}.out_adj', 'OUT ADJ', X(48.39), 40.23, 13.59, 4.00)
    BOX(f'{side}.loop_box', 'LOOP', X(109.85), 33.14, 9.92, 3.91)
    FRAME(f'{side}.active', 'ACTIVE', X(73.87), 37.74, 11.44, 3.22)
    FRAME(f'{side}.del', 'DEL', X(99.35), 37.74, 9.04, 3.22)
    FRAME(f'{side}.memory', 'MEMORY', X(120.24), 37.74, 11.44, 3.22)
    FRAME(f'{side}.tempo_range', 'TEMPO RANGE', X(144.41), 37.74, 17.23, 3.22)
    FRAME(f'{side}.shift_label', 'SHIFT', X(22.91), 173.04, 12.06, 3.62, LEG, 2.0)
    T(f'{side}.half_x', '1/2X', X(100.6), 33.9, 1.9)
    T(f'{side}.two_x', '2X', X(120.3), 34.0, 1.9)
    T(f'{side}.cue_loop', 'CUE/LOOP', X(109.8), 17.5, 2.6)
    T(f'{side}.call', 'CALL', X(109.8), 22.4, 2.6)
    for i, (a, b) in enumerate(((31.06, 40.14), (56.68, 68.02), (103.53, 115.89))):
        P(id=f'{side}.loop_rule_{i + 1}', kind='printed_line', rect=[X(a), 27.15, X(b), 27.70], color=DARK, note='dark rule joining the loop keys')
    # --- jog surround ---
    P(id=f'{side}.jog_well', kind='recess_ring', centre=[X(83.65), 112.21], r0=66.0, r1=71.15, color='#0b0b0c')
    P(id=f'{side}.jog_logo', kind='brand_mark', centre=[X(83.65), 112.21], r=4.6, note='maker mark in the centre of the jog')
    P(id=f'{side}.search', kind='printed_text_rotated', centre=[X(31.35), 59.86], rotate_deg=-45.0, text='\u2013 SEARCH +', text_size=1.9, color=DIM,
      frame={'w': 15.2, 'd': 3.1, 'r': 0.5}, note='legend in a frame on the jog surround at 10 o\'clock, along the jog edge; drawn by model/extra.js')
    for cid, y in (('cue', 208.89), ('play', 236.87)):
        P(id=f'{side}.{cid}_bezel', kind='printed_arc', centre=[X(22.91), y], r=13.0, from_deg=0, to_deg=360, color='#8b8d91', line_mm=0.45,
          note='light bezel ring 26.38 mm round the CUE / PLAY key')

# =============================== mixer ===============================
M = 'mixer'
KN = dict(dia=12.4, skirt_dia=15.2, h=18.75, shape='round', style='knob_pointer fluted', light=None, legend_mm=2.5)
KC = conf(h='drw', th=0.4)
add(id='mixer.browse', section=M, type='encoder', name='Rotary selector (browse, push)', manual_ref='browse 2', x=240.97, y=13.92, dia=12.89, ring_dia=15.65,
    top_dia=9.22, h=12.02, shape='round', style='encoder_large knurled', light=None, function='turn: move the cursor in the library; push: open/close folders',
    shift_fn='BACK', conf=conf(h='drw', th=0.4))
P(id='mixer.browse_well', kind='recess_ring', centre=[240.97, 13.92], r0=7.4, r1=9.8, color='#111113')
FRAME('mixer.back', 'BACK', 241.03, 25.95, 10.94, 3.22)
for n, x, sub in ((1, 208.55, None), (2, 273.53, 'VIEW')):
    add(id=f'mixer.load_{n}', section=M, type='button', name=f'LOAD deck {n}', manual_ref='browse 1', x=x, y=17.41, w=13.99, d=6.0, h=1.58, corner_r=0.6,
        hole={'w': 15.14, 'd': 7.14}, shape='rounded_rect', style='rubber unlit', light=None, label='LOAD', label_gap_mm=gap(17.41, 3.0, 10.7), legend_mm=2.5,
        function=f'load the selected track to deck {n}', shift_fn='sort / related tracks' if n == 1 else 'VIEW (change the library view)')
FRAME('mixer.load_1_sub', None, 208.69, 24.38, 10.65, 4.5)
P(id='mixer.load_1_sub_icon', kind='printed_line', rect=[206.2, 24.2, 211.2, 24.55], color=DIM, note='simplified: the real frame holds a small diagonal "related tracks" icon')
FRAME('mixer.load_2_sub', 'VIEW', 273.51, 24.38, 10.38, 3.22)
for n, x in ((1, 221.03), (2, 260.94)):
    add(id=f'mixer.trim_{n}', section=M, type='knob', name=f'TRIM, channel {n}', manual_ref='mixer 1', x=x, y=38.16, dia=9.95, skirt_dia=14.65, h=18.75,
        shape='round', style='knob_pointer fluted', light=None, label='TRIM', label_gap_mm=gap(38.16, 7.325, 28.5), legend_mm=2.5, top_dia=7.09,
        scale={'ticks': 2, 'gap_mm': 1.1}, function='channel gain', conf=KC)
    T(f'mixer.trim_{n}_min', '\u2212\u221e', x - 6.9, 46.1, 2.0, DIM); T(f'mixer.trim_{n}_max', '+9', x + 7.0, 46.2, 2.0, DIM)
    for k, (band, y, ly, ref) in enumerate((('HI', 62.62, 49.9, '6'), ('MID', 87.11, 74.4, '6'), ('LOW', 111.61, 99.0, '6'))):
        add(id=f'mixer.eq_{band.lower()}_{n}', section=M, type='knob', name=f'EQ {band}, channel {n}', manual_ref='mixer ' + ref, x=round(x + 0.11, 2), y=y,
            label=band, label_gap_mm=gap(y, 7.6, ly), scale={'arc': True, 'ticks': 2, 'centre_mark': True, 'gap_mm': 2.25}, top_dia=9.05,
            function=f'{band.lower()} band, -26 dB to +6 dB', conf=KC, **KN)
        T(f'mixer.eq_{band.lower()}_{n}_min', '\u221226', x + 0.11 - 7.9, y + 9.2, 2.0, DIM); T(f'mixer.eq_{band.lower()}_{n}_max', '+6', x + 0.11 + 8.2, y + 9.2, 2.0, DIM)
    add(id=f'mixer.cfx_{n}', section=M, type='knob', name=f'CFX (colour FX), channel {n}', manual_ref='mixer 8', x=round(x + 0.11, 2), y=136.10,
        label='CFX', label_gap_mm=gap(136.10, 7.6, 124.5), top_dia=9.05, scale={'ticks': 0, 'gap_mm': 2.4, 'arcs': 'thick arcs drawn as printed_arc'},
        function='colour effect (filter by default); with SMART CFX on: the smart effect level', conf=KC, **KN)
    for a0, a1, sfx in ((128, 262, 'l'), (278, 412, 'r')):
        P(id=f'mixer.cfx_{n}_arc_{sfx}', kind='printed_arc', centre=[round(x + 0.11, 2), 136.10], r=9.9, from_deg=a0, to_deg=a1, color='#9a9ca0', line_mm=0.75,
          note='thick scale arc each side of the CFX knob (on the unit it widens toward the ends)')
    T(f'mixer.cfx_{n}_low', 'LOW', x - 8.8, 146.7, 2.0, DIM); T(f'mixer.cfx_{n}_hi', 'HI', x + 9.0, 146.7, 2.0, DIM)
    add(id=f'mixer.cue_{n}', section=M, type='button', name=f'Headphones CUE, channel {n}', manual_ref='mixer 10', x=round(x - 0.10, 2), y=161.15, w=14.05, d=6.05, h=1.58,
        corner_r=0.6, hole={'w': 15.73, 'd': 7.72}, shape='rounded_rect', style='framed', light=ORANGE, cap_text='CUE', function='send channel to the headphones',
        shift_fn='tap tempo (rekordbox)')
    T(f'mixer.ch_number_{n}', str(n), (220.66, 261.01)[n - 1], 170.6, 4.4, LEG)
    sx = (221.04, 260.91)[n - 1]
    add(id=f'mixer.channel_fader_{n}', section=M, type='channel_fader', name=f'Channel fader {n}', manual_ref='mixer 14', x=round(sx + 0.10, 2), y=201.43,
        slot={'x': sx, 'y0': 178.75, 'y1': 225.59, 'w': 3.78}, travel_mm=43.0, travel_note='est: slot 46.84 mm, printed scale 38.97 mm; travel not published',
        cap={'w': 21.19, 'd': 9.58, 'h': 16.28, 'color': '#1b1b1d', 'finish': 'black, flat top with a front and rear step, white index line'},
        scale={'x0': round(sx - 11.61, 2), 'x1': round(sx + 11.65, 2), 'y0': 181.95, 'y1': 220.92, 'tick_count': 11, 'majors_y': [181.95, 220.92],
               'drawn_as': 'printed_lines (full-width rules)'},
        h=16.28, shape='slot', style='channel_45 flat', light=None, orientation='vertical', function='channel volume',
        note='cap drawn at mid travel as on the maker render (the manual drawing shows it at the bottom)', conf=conf(h='drw', th=0.4))
    LINES(f'mixer.ch{n}_scale_minor', round(sx - 11.61, 2), round(sx + 11.65, 2), [185.85, 189.74, 193.64, 197.54, 201.43, 205.33, 209.23, 213.13, 217.02], 0.28)
    LINES(f'mixer.ch{n}_scale_major', round(sx - 11.61, 2), round(sx + 11.65, 2), [181.95, 220.92], 1.0)
# meters and indicator
add(id='mixer.level_meters', section=M, type='led_meter', name='Channel level indicators (1 and 2)', manual_ref='mixer 5', x=240.99, y=87.19, w=12.0, d=42.0,
    leds={'count': 5, 'pitch': 8.48, 'y0': 70.23, 'dia': 1.76, 'shape': 'rect', 'w': 1.76, 'd': 6.26, 'columns': [236.53, 245.45],
          'colors': ['#ff3b30', '#ff9a2e', '#ff9a2e', '#9be33a', '#9be33a'], 'lit': 5},
    orientation='vertical', light='multi', function='channel level before the fader, 5 segments', conf=conf(h='est', th=0.5))
for col in (236.53, 245.45):
    for i in range(5):
        y = 70.23 + i * 8.48
        P(id=f'mixer.meter_well_{col:.0f}_{i + 1}', kind='recess', rect=[round(col - 1.5, 2), round(y - 3.86, 2), round(col + 1.5, 2), round(y + 3.86, 2)], r=0.5, color='#0e0e10')
add(id='mixer.bt_midi', section=M, type='led_meter', name='Bluetooth MIDI indicator', manual_ref='mixer 4', x=241.04, y=54.40, w=5.27, d=1.76,
    leds={'count': 1, 'pitch': 0, 'y0': 54.40, 'shape': 'rect', 'w': 5.27, 'd': 1.76, 'colors': [GREEN], 'lit': 1}, orientation='horizontal', light=GREEN,
    function='lights when a Bluetooth MIDI device is connected', conf=conf(h='est', th=0.5))
P(id='mixer.bt_midi_well', kind='recess', rect=[237.68, 52.9, 244.41, 55.9], r=0.6, color='#0e0e10')
T('mixer.midi_text', 'MIDI', 240.7, 50.5, 1.8)
P(id='mixer.bt_icon', kind='printed_text', rect=[239.6, 44.0, 242.4, 47.2], text='*', text_size=2.6, color=DIM, note='stand-in for the small Bluetooth rune above MIDI')
# left strip: mic, smart, headphones
add(id='mixer.mic_level', section=M, type='knob', name='MIC LEVEL', manual_ref='mixer 7', x=184.02, y=87.14, label='MIC LEVEL', label_gap_mm=gap(87.14, 7.6, 74.3),
    top_dia=9.05, scale={'ticks': 2, 'gap_mm': 1.4}, function='microphone level (after the rear ATT. knob)', conf=KC, **KN)
T('mixer.mic_min', '\u2212\u221e', 176.5, 96.3, 2.0, DIM); T('mixer.mic_max', '0', 191.1, 96.3, 2.0, DIM)
for cid, nm, y, sub, ref in (('smart_cfx', 'SMART CFX', 136.15, 'FX SELECT', '9'), ('smart_fader', 'SMART FADER', 220.90, None, '13')):
    add(id=f'mixer.{cid}', section=M, type='button', name=nm, manual_ref='mixer ' + ref, x=184.10, y=y, dia=9.87, hole_dia=11.54, h=1.58, shape='round',
        style='round_lit_face', light=ORANGE, cap_color=ORANGE, cap_text=nm.replace(' ', '\n'), cap_text_lit=False, face={'dia': 8.19}, bezel_ring_dia=14.59,
        cap_face={'dia': 9.6, 'bg': ORANGE, 'text': nm.replace(' ', '\n'), 'text_color': '#1d1d1f', 'text_mm': 1.45, 'lit': True, 'note': 'orange lit face with dark text, drawn by model/extra.js'},
        function='SMART CFX: the CFX knobs drive combined smart effects' if cid == 'smart_cfx' else 'SMART FADER: the channel faders / crossfader mix with automatic tempo and EQ',
        shift_fn='FX SELECT (choose the smart CFX effect)' if sub else None,
        note='lit face as on the maker render (orange with dark text, drawn by model/extra.js)', conf=conf(h='est', th=0.6))
    P(id=f'mixer.{cid}_bezel', kind='printed_arc', centre=[184.10, y], r=7.2, from_deg=0, to_deg=360, color='#55575b', line_mm=0.35)
FRAME('mixer.smart_cfx_sub', 'FX SELECT', 184.08, 146.45, 13.98, 3.22)
for i, (a, b) in enumerate(((193.23, 200.97), (204.04, 209.82), (232.14, 249.92))):
    P(id=f'mixer.cfx_rule_{i + 1}', kind='printed_line', rect=[a, 135.9, b, 136.4], color=DARK)
add(id='mixer.hp_mix', section=M, type='knob', name='Headphones MIX (cue / master)', manual_ref='mixer 11', x=184.02, y=166.01, top_dia=9.05,
    scale={'ticks': 2, 'centre_mark': True, 'gap_mm': 1.4}, function='headphone balance between cue and master', conf=KC, **KN)
P(id='mixer.hp_mix_icon', kind='printed_icon', icon='headphones', rect=[178.0, 151.3, 181.0, 154.3], color=LEG)
T('mixer.hp_mix_label', 'MIX', 185.6, 152.8, 2.5)
T('mixer.hp_mix_cue', 'CUE', 175.3, 175.2, 1.8, DIM); T('mixer.hp_mix_mst', 'MST', 192.7, 175.2, 1.8, DIM)
add(id='mixer.hp_level', section=M, type='knob', name='Headphones LEVEL', manual_ref='mixer 12', x=184.02, y=192.03, top_dia=9.05,
    scale={'ticks': 2, 'gap_mm': 1.4}, function='headphone volume', conf=KC, **KN)
P(id='mixer.hp_level_icon', kind='printed_icon', icon='headphones', rect=[176.9, 179.6, 179.9, 182.6], color=LEG)
T('mixer.hp_level_label', 'LEVEL', 185.4, 181.1, 2.5)
T('mixer.hp_min', '\u2212\u221e', 176.5, 201.2, 2.0, DIM); T('mixer.hp_max', '0', 191.1, 201.2, 2.0, DIM)
T('mixer.performance', 'PERFORMANCE', 183.5, 32.6, 2.1, '#b8babd')
T('mixer.dj_controller', 'DJ CONTROLLER', 184.0, 36.1, 2.1, '#b8babd')
P(id='mixer.model_name', kind='brand_mark', rect=[171.7, 40.1, 195.5, 43.6], note='model name; leave blank')
P(id='mixer.software_logo_1', kind='brand_mark', rect=[169.1, 49.6, 197.1, 53.8], note='software partner logo; leave blank')
P(id='mixer.software_logo_2', kind='brand_mark', rect=[175.4, 57.7, 191.5, 61.7], note='software partner logo; leave blank')
P(id='mixer.maker_logo', kind='brand_mark', rect=[221.5, 228.9, 260.6, 234.0], note='maker logo above the crossfader; leave blank')
# master and FX strip
add(id='mixer.master_level', section=M, type='knob', name='MASTER LEVEL', manual_ref='mixer 2', x=297.99, y=38.14, label='MASTER LEVEL',
    label_gap_mm=gap(38.14, 7.6, 25.7), top_dia=9.06, scale={'ticks': 2, 'gap_mm': 1.4}, function='master output level', conf=KC, **KN)
P(id='mixer.master_arc', kind='printed_arc', centre=[297.99, 38.14], r=9.8, from_deg=282, to_deg=405, color='#9a9ca0', line_mm=0.6,
  note='scale arc on the right half only, widening toward 0')
T('mixer.master_min', '\u2212\u221e', 290.4, 47.3, 2.0, DIM); T('mixer.master_max', '0', 305.0, 47.3, 2.0, DIM)
P(id='mixer.master_rule', kind='printed_line', rect=[297.74, 48.0, 298.24, 57.0], color=DARK)
add(id='mixer.master_cue', section=M, type='button', name='Headphones CUE (master)', manual_ref='mixer 3', x=297.89, y=62.80, w=14.05, d=6.05, h=1.58, corner_r=0.6,
    hole={'w': 15.73, 'd': 7.72}, shape='rounded_rect', style='framed', light=ORANGE, cap_text='CUE', function='monitor the master output in the headphones')
T('mixer.beat_fx', 'BEAT FX', 297.9, 87.2, 3.0)
add(id='mixer.fx_ch_select', section=M, type='switch', name='BEAT FX CH SELECT (1 / 2 / 1&2)', manual_ref='fx 1', x=297.89, y=111.69, w=5.6, d=12.0, h=4.0,
    rotation_deg=90, position=1, positions=3, position_x=[295.0, 298.0, 301.0], window={'w': 10.08, 'd': 6.61}, lever={'w': 3.83, 'd': 4.78},
    shape='slide', style='slide_3pos horizontal', light=None, function='choose the channel the beat FX acts on: 1, 2 or both',
    note='3-position horizontal slide (lever stops at x 295.0 / 298.0 / 301.0). The engine slide part has two end positions only; drawn at "1", as in real photos (the maker render shows "2").',
    conf=conf(h='est', th=1.0))
P(id='mixer.fx_ch_select_recess', kind='recess', rect=[288.93, 107.70, 307.20, 115.62], r=1.2, color='#0f0f11')
T('mixer.fx_ch_1', '1', 293.6, 103.6, 2.4); T('mixer.fx_ch_2', '2', 298.0, 103.6, 2.4); T('mixer.fx_ch_12', '1&2', 304.1, 103.6, 2.4)
for i, x in enumerate((295.01, 298.01, 301.01)):
    P(id=f'mixer.fx_ch_dot_{i + 1}', kind='printed_box', rect=[round(x - 0.6, 2), 105.93, round(x + 0.6, 2), 107.13], r=0.6, color=LEG)
add(id='mixer.fx_select', section=M, type='button', name='BEAT FX SELECT', manual_ref='fx 2', x=297.89, y=136.17, w=14.05, d=6.05, h=1.58, corner_r=0.6,
    hole={'w': 15.73, 'd': 7.72}, shape='rounded_rect', style='icon', light='#e8e8ea', cap_icon='arrow_down', label='FX SELECT', label_gap_mm=gap(136.17, 3.025, 129.7),
    legend_mm=2.1, function='next beat effect', shift_fn='previous beat effect')
FRAME('mixer.fx_select_sub', None, 297.99, 143.17, 9.04, 3.22)
P(id='mixer.fx_select_sub_icon', kind='printed_icon', icon='arrow_up', rect=[296.9, 142.2, 299.1, 144.2], color=DIM)
for cid, x, icon, sub, ref in (('beat_left', 290.65, 'arrow_left', 'AUTO', '3'), ('beat_right', 305.18, 'arrow_right', 'TAP', '4')):
    add(id=f'mixer.{cid}', section=M, type='button', name='BEAT ' + ('left' if cid == 'beat_left' else 'right'), manual_ref='fx ' + ref, x=x, y=161.15, w=9.83, d=6.44, h=1.58,
        corner_r=0.6, hole={'w': 11.11, 'd': 7.72}, shape='rounded_rect', style='icon', light='#e8e8ea', cap_icon=icon,
        function='halve / double the beat FX length', shift_fn='AUTO (beat FX auto/tap mode)' if sub == 'AUTO' else 'TAP (tap the beat FX tempo)')
    FRAME(f'mixer.{cid}_sub', sub, x + 0.08, 167.62, 9.05, 3.22)
T('mixer.beat_label', 'BEAT', 298.0, 154.5, 2.5)
add(id='mixer.fx_level', section=M, type='knob', name='BEAT FX LEVEL/DEPTH', manual_ref='fx 5', x=298.11, y=192.03, label='LEVEL/DEPTH', label_gap_mm=gap(192.03, 7.6, 179.8),
    top_dia=9.05, scale={'arc': True, 'ticks': 2, 'gap_mm': 2.25}, function='beat FX amount', conf=KC, **KN)
T('mixer.fx_min', 'MIN', 288.4, 201.2, 2.0, DIM); T('mixer.fx_max', 'MAX', 307.8, 201.2, 2.0, DIM)
add(id='mixer.fx_on', section=M, type='button', name='BEAT FX ON/OFF', manual_ref='fx 6', x=298.01, y=220.92, dia=13.42, hole_dia=16.95, h=1.97, shape='round',
    style='round_dome_lit', light=ORANGE, label='ON/OFF', label_gap_mm=gap(220.92, 6.71, 209.3), legend_mm=2.5, function='beat FX on/off', shift_fn='RELEASE FX')
FRAME('mixer.release_fx', 'RELEASE FX', 298.01, 232.78, 19.05, 3.22)
# crossfader
add(id='mixer.crossfader', section=M, type='crossfader', name='Crossfader', manual_ref='mixer 15', x=241.05, y=248.79,
    slot={'y': 248.89, 'x0': 216.94, 'x1': 265.18, 'w': 3.78}, travel_mm=44.0, travel_note='est: slot 48.25 mm less the cap stem; travel not published',
    cap={'w': 9.58, 'd': 21.19, 'h': 16.25, 'color': '#1b1b1d', 'finish': 'black, white index line'},
    h=16.25, shape='slot', style='crossfader flat', light=None, orientation='horizontal', function='blend channels 1 and 2',
    service_part=V(None, 'est', None, 'a service part (crossfader PCB assembly DWX4854) was read from AVL Gear listings that were fetched past a block and removed on 2026-12-18; not found in any other saved source'), conf=conf(h='drw', th=0.4))
P(id='mixer.xf_marks', kind='printed_lines', x=[221.55, 241.03, 260.52], y=[237.6, 260.1], line_mm=1.0, color=LINE, note='three vertical marks across the crossfader slot')
# channel strip rules and seams
for x in (202.53, 279.45):
    P(id=f'mixer.strip_rule_{x:.0f}', kind='printed_line', rect=[round(x - 0.38, 2), 31.6, round(x + 0.38, 2), 232.9], color=DARK)

# right deck jog prints for the right side are made in the loop above; the rear/front prints live on their panels.

# =============================== rear and front faces ===============================
R_SRC = REAR
rc = {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.4, 'size': 0.4}}
rear_controls = [
    {'id': 'rear.kensington', 'name': 'Kensington security slot', 'type': 'socket', 'manual_ref': 'rear 7', 'x': 94.18, 'z': 16.13, 'w': 2.96, 'hgt': 7.03, 'style': 'kensington', 'label': 'lock icon'},
    {'id': 'rear.mic_att', 'name': 'MIC ATT. knob', 'type': 'knob', 'manual_ref': 'rear 6', 'x': 117.65, 'z': 15.97, 'dia': 8.07, 'protrude': 4.8, 'style': 'knob_pointer', 'label': 'ATT.',
     'note': 'stands about 4.8 mm proud of the rear face (top drawing: rear parts reach 4.81 mm behind the body)'},
    {'id': 'rear.mic_in', 'name': 'MIC input, 1/4" TS jack (unbalanced)', 'type': 'socket', 'manual_ref': 'rear 5', 'x': 132.71, 'z': 15.89, 'dia': 12.63, 'hole_dia': 6.49, 'style': 'jack_6_35 black', 'label': 'MIC'},
    {'id': 'rear.master_l', 'name': 'MASTER out L (RCA, white)', 'type': 'socket', 'manual_ref': 'rear 4', 'x': 166.68, 'z': 16.02, 'dia': 11.99, 'sleeve_dia': 7.32, 'protrude': 3.0, 'style': 'rca_white', 'label': 'MASTER'},
    {'id': 'rear.master_r', 'name': 'MASTER out R (RCA, red)', 'type': 'socket', 'manual_ref': 'rear 4', 'x': 180.69, 'z': 16.02, 'dia': 11.99, 'sleeve_dia': 7.32, 'protrude': 3.0, 'style': 'rca_red', 'label': 'MASTER'},
    {'id': 'rear.android_switch', 'name': 'Android MONO / STEREO switch', 'type': 'switch', 'manual_ref': 'rear 3', 'x': 273.50, 'z': 14.40, 'w': 6.63, 'hgt': 5.49, 'protrude': 1.2,
     'shape': 'slide', 'positions': 2, 'position': 1, 'style': 'slide_2pos', 'label': 'Android', 'note': 'lever 2.31 x 3.12 mm; default STEREO'},
    {'id': 'rear.usb_device', 'name': 'USB-C port (device connection: computer / iOS / Android)', 'type': 'socket', 'manual_ref': 'rear 2', 'x': 298.03, 'z': 11.03, 'opening': {'w': 8.55, 'hgt': 2.41},
     'w': 9.59, 'hgt': 3.44, 'style': 'usb_c', 'label': 'laptop / phone icons; 5V 3A (Output)'},
    {'id': 'rear.usb_power', 'name': 'USB-C port (power supply)', 'type': 'socket', 'manual_ref': 'rear 1', 'x': 317.98, 'z': 11.03, 'opening': {'w': 8.55, 'hgt': 2.41},
     'w': 9.58, 'hgt': 3.44, 'style': 'usb_c', 'label': 'plug icon'},
]
for c in rear_controls:
    c['x_rear_view'] = round(W - c['x'], 2); c['surface'] = 'rear'; c['conf'] = rc; c['src'] = R_SRC
rear_prints = [
    {'kind': 'printed_icon', 'icon': 'lock', 'x': 94.18, 'z': 29.59, 'size': 3.91},
    {'kind': 'printed_text', 'text': 'ATT.', 'x': 117.9, 'z': 25.23, 'size': 2.18},
    {'kind': 'printed_text', 'text': '\u2212\u221e', 'x': 122.56, 'z': 9.42, 'size': 2.07, 'note': 'ATT. scale: minus infinity on the viewer\'s left, 0 on the right'},
    {'kind': 'printed_text', 'text': '0', 'x': 113.22, 'z': 9.40, 'size': 2.07},
    {'kind': 'printed_arc', 'x': 117.68, 'z': 15.97, 'r': 5.9, 'from_deg': 140, 'to_deg': 400, 'line_mm': 0.3},
    {'kind': 'printed_text', 'text': 'MIC', 'x': 125.5, 'z': 30.68, 'size': 2.88},
    {'kind': 'printed_text', 'text': 'UNBALANCED', 'x': 132.7, 'z': 25.23, 'size': 2.18},
    {'kind': 'printed_text', 'text': 'MASTER', 'x': 173.6, 'z': 30.68, 'size': 2.88},
    {'kind': 'printed_text', 'text': 'L', 'x': 162.75, 'z': 25.24, 'size': 2.18},
    {'kind': 'printed_text', 'text': 'R', 'x': 184.80, 'z': 25.24, 'size': 2.18},
    {'kind': 'printed_frame', 'rect_xz': [159.32, 8.66, 188.05, 26.48], 'r': 1.5, 'line_mm': 0.3, 'color': '#1a1b1d', 'note': 'edge of a shallow recess round the RCA pair (hardly visible on the maker render)'},
    {'kind': 'recess_circle', 'x': 173.68, 'z': 23.05, 'r': 2.4, 'color': '#0d0d0f', 'note': 'dark round mark between the RCA jacks (6.0 mm circle on the drawing)'},
    {'kind': 'printed_text', 'text': 'Android', 'x': 273.1, 'z': 25.55, 'size': 2.88},
    {'kind': 'printed_text', 'text': 'MONO   STEREO (Default)', 'x': 267.2, 'z': 20.96, 'size': 2.18},
    {'kind': 'recess', 'rect_xz': [267.35, 9.39, 278.87, 18.83], 'r': 1.0, 'note': 'recess round the Android switch'},
    {'kind': 'printed_icon', 'icon': 'phone', 'x': 293.85, 'z': 17.15, 'size': 4.60},
    {'kind': 'printed_icon', 'icon': 'laptop', 'x': 300.66, 'z': 17.2, 'size': 5.52},
    {'kind': 'printed_text', 'text': '5V\u23933A (Output)', 'x': 297.7, 'z': 6.0, 'size': 2.07},
    {'kind': 'printed_icon', 'icon': 'plug', 'x': 317.98, 'z': 18.93, 'size': 6.90},
    {'kind': 'brand_mark', 'rect_xz': [358.4, 15.3, 438.6, 26.8], 'note': 'maker logo on the rear; leave blank'},
]
for p in rear_prints:
    if 'x' in p: p['x_rear_view'] = round(W - p['x'], 2)
front_controls = [
    {'id': 'front.headphones', 'name': 'Headphones output, 3.5 mm stereo mini jack', 'type': 'socket', 'manual_ref': 'front 1', 'x': 183.87, 'z': 21.81, 'dia': 7.55, 'hole_dia': 3.88,
     'protrude': 0.4, 'style': 'jack_3_5', 'label': 'headphones icon', 'surface': 'front', 'conf': rc, 'src': FRONT},
]
front_prints = [{'kind': 'printed_icon', 'icon': 'headphones', 'x': 183.87, 'z': 30.6, 'size': 3.0}]

# =============================== assemble ===============================
def main(sources_path, out):
    sources = json.load(open(sources_path))
    keep = ('file', 'url', 'page_url', 'kind', 'view', 'source_type', 'owner', 'pixels', 'notes')
    ref_files = [{k: s.get(k) for k in keep} for s in sources if s.get('file')]
    ref_links = [{k: s.get(k) for k in ('url', 'page_url', 'kind', 'owner', 'notes')} for s in sources if not s.get('file')]
    ref_links.append({'url': 'raw/pages/review_bonedo_ddj-flx4-test.txt', 'page_url': None, 'kind': 'page text', 'owner': 'bonedo',
                      'notes': 'confirmed (saved text): the CFX / SMART FADER keys and the top MIC LEVEL knob are new against the DDJ-400; 2.1 kg; 16/24 bit'})
    PAGES = 'raw/pages/'
    d = {
        'schema_version': '1.1', 'id': 'ddj-flx4', 'generated': datetime.date.today().isoformat(),
        'identity': {
            'brand': 'Pioneer DJ', 'model': 'DDJ-FLX4', 'maker': 'Pioneer DJ (AlphaTheta Corporation, Japan)', 'category': 'controller', 'decks': 2, 'mixer_channels': 2,
            'year_released': V(2022, 'pub', PAGES + 'pioneerdj_press-release_2022-11-08.txt', 'press release dated 2022-11-08'),
            'item_no': None, 'library_id': 'pioneer-dj-ddj-flx4', 'status': 'current',
            'naming': 'Show as "in the style of a 2-deck DJ controller"; never as the maker\'s or as affiliated.',
            'colours': [V('black (graphite top) DDJ-FLX4', 'pub', PAGES + 'pioneerdj_ddj-flx4_product.txt'), V('white DDJ-FLX4-W', 'pub', PAGES + 'pioneerdj_ddj-flx4-w_product.txt'),
                        V('black / gold DDJ-FLX4-N', 'photo', 'raw/photos-official/pioneerdj_ddj-flx4-n_gold_top_1792x1316_wayback.png', 'maker top render of the -N gold edition (old pioneerdj.com media path, via Wayback); the retailer listing first cited was removed (fetched past a block)')],
            'variants': [{
                'model': 'DDJ-400', 'year': V(2018, 'pub', PAGES + 'sibling-ddj-400/pioneerdj_ddj-400_product.txt', 'maker news item dated 26 June 2018 on the DDJ-400 page'),
                'relation': 'the earlier unit on a similar chassis; the DDJ-FLX4 replaced it',
                'size_mm': V([482, 272.4, 59.2], 'pub', PAGES + 'sibling-ddj-400/pioneerdj_ddj-400_product.txt', 'W x D x H; weight 2.1 kg / 4.63 lbs'),
                'differs': [
                    V('black finish; the FLX4 is dark grey', '3p', PAGES + 'review_digitaldjtips_ddj-flx4.txt'),
                    V('casing corners less rounded (the FLX4 corners "are now rounded")', '3p', PAGES + 'review_digitaldjtips_ddj-flx4.txt'),
                    V('glossy jogs and mixer that showed fingerprints; the FLX4 has matte jogs and a matte faceplate', '3p', PAGES + 'review_homedjstudio_ddj-flx4.txt'),
                    V('no SMART CFX / SMART FADER keys and no top-panel MIC LEVEL knob (new on the FLX4)', '3p', PAGES + 'review_bonedo_ddj-flx4-test.txt'),
                    V('USB-B instead of the FLX4\'s two USB-C ports', '3p', PAGES + 'review_crossfader_ddj-flx4.txt'),
                    V('mic not sent over USB', '3p', PAGES + 'review_digitaldjtips_ddj-flx4.txt'),
                    V('rekordbox only (no Serato); no Bluetooth', '3p', PAGES + 'review_homedjstudio_ddj-flx4.txt', 'Home DJ Studio: "the DDJ-400 was an exclusively Rekordbox controller"; Bluetooth is new on the FLX4 per the maker press release (raw/pages/pioneerdj_press-release_2022-11-08.txt)'),
                    V('depth 272.4 mm against 272.8 mm', 'pub', PAGES + 'sibling-ddj-400/pioneerdj_ddj-400_product.txt')],
                'same': V('layout "nearly identical" / "the same as the DDJ-400 in nearly every physical aspect"', '3p', PAGES + 'review_homedjstudio_ddj-flx4.txt'),
                'unknown': 'exact control positions, jog and fader sizes of the DDJ-400 were not measured (no DDJ-400 drawing in this dossier)'}],
            'sibling': 'DDJ-400 (2018, predecessor); DDJ-FLX4-W (white) and DDJ-FLX4-N (black/gold) are colour versions of this unit'},
        'coordinate_system': {
            'units': 'mm', 'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ',
            'front_panel': 'x as on top, z up from the desk', 'rear_panel': 'x in the unit frame (mirrored in a rear view); x_rear_view from the viewer\'s left; z up from the desk',
            'left_panel': 'plain end face (no I/O)', 'right_panel': 'plain end face (no I/O)',
            'heights': f'h is height above the top face; the top face is {TOPZ} mm above the desk',
            'note': 'I/O sits on the rear face (USB-C x2, RCA, mic, ATT., Android switch, Kensington) and the front face (headphones). The ends are plain.'},
        'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party', 'drw': 'measured on the maker\'s to-scale vector drawing in the manual, scaled by the published width 482 mm',
                            'photo': 'measured on a maker render or photo scaled by a published size', 'est': 'estimate', 'mem': 'model memory, not checked'},
        'body': {
            'published': {
                'width_mm': V(482, 'pub', SPEC), 'depth_mm': V(272.8, 'pub', SPEC, 'max. dimensions: includes the rear sockets and the ATT. knob'),
                'height_mm': V(59.2, 'pub', SPEC, 'max. dimensions: to the knob tops'),
                'weight_kg': V(2.1, 'pub', SPEC, 'manual: 2.1 kg (4.6 lbs.); product page: 2.1 kg / 4.63 lbs.'),
                'conflicts': [
                    'Size: 482 x 272.8 x 59.2 mm (manual, product page, press release); DJTT rounds to 482 x 273 x 59 mm; Coolblue 48 x 27 x 6 cm; bonedo prints "48 x 59 x 27 cm" (order swapped).',
                    'Weight: 2.1 kg / 4.6 lbs (manual, press release), 2.1 kg / 4.63 lbs (product page), 4.9 lb (spec sheet PDF, Crossfader), 2 kg / 5 lb (DJTT).',
                    'Jog: no maker figure. Serato says "5-inch" (127 mm); Home DJ Studio says 111.6 mm (4.4 in). The drawing gives a 112.2 mm top plate, 116.6 mm flat top and 132.25 mm at the panel: Home DJ Studio\'s figure is the top plate.']},
            'measured': {
                'top_face_width_mm': V(482.0, 'pub', TOPD, 'the drawing is scaled so the body is the published width'),
                'top_face_depth_mm': V(D, 'drw', TOPD, 'body outline 213.24 pt x 1.25353 mm/pt'),
                'overall_depth_with_rear_parts_mm': V(272.12, 'drw', TOPD, 'rear sockets and ATT. knob reach 4.81 mm behind the body'),
                'top_face_above_desk_mm': V(TOPZ, 'drw', REAR, 'rear and front elevations, each scaled by the width 482 mm'),
                'body_bottom_above_desk_mm': V(1.71, 'drw', REAR, 'the feet lift the body 1.71 mm'),
                'tallest_part_above_top_mm': V(19.28, 'drw', REAR, 'knob pointer ridge; knob bodies 18.75 mm'),
                'overall_height_mm': V(59.26, 'drw', REAR, '39.98 + 19.28'),
                'top_plate_lip_mm': {'z0': 6.7, 'z1': TOPZ, 'c': 'drw', 'note': 'the walls are vertical from the top face down to about 6.7 to 7.1 mm above the desk; top edge rounded about 0.5 mm'},
                'wall_draft_mm': {'at_z': [6.7, 3.2, 1.71], 'inset': [0.0, 7.28, 12.88], 'c': 'drw',
                                  'note': 'below 6.7 mm the walls chamfer in to 7.3 mm at 3.2 mm, then curve in to 12.9 mm at the underside (front and rear elevations show the same profile at the ends; taken as all round)'},
                'scale_checks': [
                    'Top drawing scaled by width 482 mm: body depth 267.30 mm; with the rear sockets and knob 272.12 mm against the published 272.8 mm (-0.68 mm, -0.25 %).',
                    'Rear elevation (own scale, width 482 mm): top face 39.98 mm, tallest knob +19.28 mm = 59.26 mm against the published 59.2 mm (+0.06 mm, +0.1 %). Front elevation gives the same top face (38.26 vs 38.27 mm body).',
                    "Maker top render (Coolblue copy, 2048 x 1158) scaled by width (4.249 px/mm): top face depth 267.7 mm against the drawing's 267.30 mm (0.15 %); rear parts 4.85 vs 4.81 mm; lit keys and pads sit within 0.26 mm median, 0.57 mm max of the dossier (re-checked 2026-12-18 after the zZounds copy was removed).",
                    'Jog top plate 112.2 mm on the drawing against Home DJ Studio\'s 111.6 mm (+0.5 %); jog at the panel 132.1 to 134.3 mm on the top drawing against 132.25 mm on the front elevation.',
                    'Right deck: the drawing repeats the left deck at +314.27 to +314.88 mm (pads +313.78); the render puts every right-deck key at +314.6 to +314.7 mm and the drawing\'s jogs are +314.70 apart, so the right deck uses one offset, +314.70 mm (tolerance 0.5 mm).',
                    'Cross-check only (third party): the Mixxx manual SVG (raw/diagrams/mixxx_pioneer_ddj_flx4.svg) has the same body outline, 402.53 x 222.86 units with 8.09-unit corners; scaled to 482 mm wide that is 266.86 mm deep (-0.44 mm, -0.16 % against the drawing) with 9.69 mm corners (drawing 10.17 mm).']},
            'silhouette_top': {'shape': 'rounded rectangle', 'corner_radius_mm': V(10.17, 'drw', TOPD), 'outline_mm': [[0, 0], [W, 0], [W, D], [0, D]],
                               'extras': 'no handles or cheeks; the rear sockets, RCA jacks and the ATT. knob stand up to 4.8 mm behind the body.'},
            'modules': [
                {'id': 'deck_left', 'rect': [0, 0, 164.18, D], 'color': '#2e2f31', 'note': 'graphite deck plate'},
                {'id': 'mixer', 'rect': [164.18, 0, 317.67, D], 'color': '#252628', 'note': 'mixer plate, a shade darker and finely textured'},
                {'id': 'deck_right', 'rect': [317.67, 0, W, D], 'color': '#2e2f31', 'note': 'the right deck is the left deck moved +314.70 mm, not mirrored'}],
            'seams': [{'x': 164.18, 'y0': 1.85, 'y1': 265.6, 'width_mm': 0.6, 'c': 'drw', 'note': 'deck / mixer plate joint (1.0 mm line on the drawing)'},
                      {'x': 317.67, 'y0': 1.85, 'y1': 265.6, 'width_mm': 0.6, 'c': 'drw'},
                      {'note': 'the shell has no visible horizontal parting line on the front or rear renders', 'c': 'photo'}],
            'end_caps': None,
            'front_fascia': {'print': 'headphones icon above the jack; otherwise plain (front elevation p.36 and maker front render (Coolblue copy))', 'controls': ['front.headphones']},
            'feet': {'count': V(4, 'est', REAR, 'the rear elevation shows two feet (x 22.6 and 459.6) and a small centre bump (x 241, 0.6 mm); the front elevation draws none; no underside photo'),
                     'shape': 'round rubber pads (est)', 'diameter_mm': V(9.65, 'drw', REAR, 'width in the rear elevation'), 'height_mm': V(1.71, 'drw', REAR),
                     'centres_mm': [{'x': 22.6, 'y': 30.0}, {'x': 459.6, 'y': 30.0}, {'x': 22.6, 'y': 237.0}, {'x': 459.6, 'y': 237.0}],
                     'conf': {'pos': 'est', 'tol_mm': {'pos': 15.0}}, 'src': REAR, 'note': 'x from the drawing; y estimated'},
            'underside': {'screws': None, 'label': None, 'finish': 'not seen: no underside photo was found (raw/NOT-FOUND.md)'},
            'side_insets': [],
            'top_plate_finish': 'matte graphite deck plates and a slightly darker textured mixer plate; legends white and mid grey, frames grey, a few filled grey boxes with dark text',
            'engine': {'body_color': '#37383b', 'face_color': '#37383b', 'top_color': '#2e2f31', 'legend_color': LEG, 'legend_dim_color': DIM,
                       'top_roughness': 0.86, 'body_roughness': 0.75,
                       'note': 'engine hints only; the drafted shell hides the engine face prints, so model/extra.js draws the rear and front legends'}},
        'materials': [
            {'part': 'housing (shell and top plates)', 'material': V('plastic', 'est', None), 'finish': 'matte graphite, mixer plate finely textured', 'color': '#2e2f31',
             'color_src': 'set between the maker render (#242424 to #373737) and real-unit photos; the daylight photo first used (#4a4744) was removed (fetched past a block); the bonedo studio photo raw/photos-other/bonedo_09_Pioneer_DJ_DDJ-FLX4_Review_Test-50214.JPG reads #17171b to #323036 under flash'},
            {'part': 'jog top', 'material': V('plastic, touch-sensing top', 'pub', MAN + '#page=19', 'manual: "turn the top when Vinyl mode is on"'), 'finish': 'matte mid grey ("matt finish" per DJTT and Crossfader)',
             'color': '#3e4043'},
            {'part': 'jog centre disc', 'material': V('glossy plastic', 'photo', ZZ), 'finish': 'glossy dark grey with a white tick ring and a silver ring', 'color': '#232426'},
            {'part': 'jog rim', 'material': V('plastic', 'est', None), 'finish': 'black, 18 glossy finger scallops', 'color': '#1b1b1d'},
            {'part': 'knobs', 'material': V('plastic', 'est', None), 'finish': 'black, fluted grip, white pointer line', 'color': '#141416',
             'part_no': V(None, 'est', None, 'a part number (DAA1476 (trim knob)) was read from AVL Gear listings that were fetched past a block and removed on 2026-12-18; not found in any other saved source')},
            {'part': 'performance pads', 'material': V('rubber ("one-colour clicky rubberised" pads)', '3p', PAGES + 'review_digitaldjtips_ddj-flx4.txt'),
             'finish': 'dark top, translucent edge lit orange (render); grey when unlit (real photo)', 'color': '#19191b',
             'part_no': V(None, 'est', None, 'a part number (DEB2101 (pad rubber, 8 pads + 4 mode keys)) was read from AVL Gear listings that were fetched past a block and removed on 2026-12-18; not found in any other saved source')},
            {'part': 'fader caps', 'material': V('plastic, P-LOCK caps', 'pub', PAGES + 'alphatheta_support_fader-knob-hard-to-pull.txt'), 'finish': 'black, white index line', 'color': '#1b1b1d'},
            {'part': 'CUE / PLAY keys', 'material': V('plastic, spun-metal look top', 'photo', ZZ), 'finish': 'black with a light grey bezel ring', 'color': '#1d1d1f',
             'part_no': V(None, 'est', None, 'a part number (DAC3418) was read from AVL Gear listings that were fetched past a block and removed on 2026-12-18; not found in any other saved source')}],
        'specs': {
            'release': V('announced 2022-11-08', 'pub', PAGES + 'pioneerdj_press-release_2022-11-08.txt'),
            'software': [V('rekordbox (Mac / Windows; iOS / Android)', 'pub', PAGES + 'pioneerdj_ddj-flx4_product.txt'), V('Serato DJ Lite (Serato DJ Pro with a paid licence)', 'pub', PAGES + 'pioneerdj_ddj-flx4_product.txt'),
                         V('djay (iOS / Android)', 'pub', PAGES + 'alphatheta_support_djay.txt'), V('Traktor Play', 'pub', PAGES + 'alphatheta_support_traktor-play.txt'),
                         V('VirtualDJ and Mixxx mappings exist', '3p', PAGES + 'virtualdj_manual_index.txt')],
            'decks': 2, 'channels': 2,
            'pads': V('16 rubber pads (8 per deck), single-colour backlight; modes HOT CUE, PAD FX1, BEAT JUMP, SAMPLER; with SHIFT: KEYBOARD, PAD FX2, BEAT LOOP, KEY SHIFT', 'pub', MAN + '#page=15'),
            'jog': {'touch': V('touch-sensitive top; outer ring for pitch bend', 'pub', MAN + '#page=19'), 'display': V('none (no jog display or lights)', '3p', PAGES + 'review_digitaldjtips_ddj-flx4.txt'),
                    'diameter_mm': [V(132.25, 'drw', FRONT, 'at the panel'), V(116.6, 'drw', TOPD, 'flat top'), V(112.2, 'drw', TOPD, 'top plate'),
                                    V(111.6, '3p', PAGES + 'review_homedjstudio_ddj-flx4.txt', '"At 111.6mm (4.4 inches)"'), V(127, '3p', PAGES + 'serato_hardware_pioneer-ddj-flx4.txt', '"5\u201d capacitive-touch jog wheels"')]},
            'faders': {'channel_mm': V(None, 'pub', None, 'not published; slot 46.84 mm, scale 38.97 mm on the drawing'), 'crossfader_mm': V(None, 'pub', None, 'not published; slot 48.25 mm'),
                       'tempo_mm': V(None, 'pub', None, 'not published; slot 67.61 mm, printed scale 59.95 mm'), 'caps': V('P-LOCK fader caps', 'pub', PAGES + 'alphatheta_support_fader-knob-hard-to-pull.txt')},
            'fx': V('BEAT FX (select, beat left/right, level/depth, on/off, channel 1 / 2 / 1&2), CFX per channel, SMART CFX, SMART FADER, PAD FX', 'pub', MAN + '#page=31'),
            'mic': V('1/4" TS mic input on the rear with ATT. knob, MIC LEVEL on top; mic audio also sent over USB', 'pub', MAN + '#page=34'),
            'audio': {'sampling_rate': V('44.1 kHz / 48 kHz', 'pub', SPEC), 'converters': V('16 bit / 24 bit A/D, D/A', 'pub', SPEC),
                      'frequency_response': V('20 Hz - 20 kHz (USB, MIC)', 'pub', SPEC), 'snr_db': V(103, 'pub', SPEC, 'USB, rated output, A-weighted'),
                      'thd': V('0.005 % (USB, 20 Hz - 20 kHz BW)', 'pub', SPEC), 'mic_input_impedance': V('3 kohm or more', 'pub', SPEC),
                      'master_output_impedance': V('1 kohm or less', 'pub', SPEC), 'headphones_output_impedance': V('10 ohm or less', 'pub', SPEC),
                      'master_rated_output': V('2.1 Vrms / 10 kohm', 'pub', SPEC), 'headphones_note': V('use headphones of 32 ohm or more', 'pub', FRONT)},
            'power': {'adapter': V('DC 9 V, 3 A over USB-C (USB power adapter)', 'pub', SPEC), 'bus_power': V('DC 5 V, 500 mA', 'pub', SPEC),
                      'pass_through': V('device port marked "5V 3A (Output)" charges a phone or tablet', 'drw', REAR)},
            'wireless': V('Bluetooth Low Energy (MIDI from iOS / Android), about 10 m, 2.4 GHz, FH-SS', 'pub', MAN + '#page=160'),
            'environment': V('+5 to +35 degC, 5 to 85 % humidity (no condensation)', 'pub', SPEC),
            'midi': V('MIDI message list published by the maker', 'pub', 'raw/manuals/DDJ-FLX4_MIDI_message_List_E1.pdf'),
            'firmware': V('change history up to Ver. 1.07 saved', 'pub', 'raw/manuals/DDJ-FLX4-Firmware-Change-History-Ver107_en.pdf'),
            'price': [V('$299 (Magnetic review, at time of writing)', '3p', PAGES + 'review_magneticmag_ddj-flx4.txt'), V('319 EUR RRP at launch (bonedo)', '3p', PAGES + 'review_bonedo_ddj-flx4-test.txt')]},
        'io': [
            {'panel': 'rear', 'id': 'rear.usb_power', 'type': 'USB-C', 'role': 'power supply (USB power adapter)', 'count': 1},
            {'panel': 'rear', 'id': 'rear.usb_device', 'type': 'USB-C', 'role': 'computer / iOS / Android; 5 V 3 A output', 'count': 1},
            {'panel': 'rear', 'id': 'rear.master_l / rear.master_r', 'type': 'RCA pair', 'role': 'MASTER out (unbalanced)', 'count': 1},
            {'panel': 'rear', 'id': 'rear.mic_in', 'type': '1/4" TS jack', 'role': 'MIC in (unbalanced), with ATT. knob', 'count': 1},
            {'panel': 'rear', 'id': 'rear.android_switch', 'type': 'slide switch', 'role': 'Android MONO / STEREO', 'count': 1},
            {'panel': 'rear', 'id': 'rear.kensington', 'type': 'security slot', 'role': 'Kensington lock', 'count': 1},
            {'panel': 'front', 'id': 'front.headphones', 'type': '3.5 mm stereo mini jack', 'role': 'headphones', 'count': 1},
            {'panel': 'none', 'id': 'bluetooth', 'type': 'Bluetooth LE', 'role': 'MIDI link to iOS / Android', 'count': 1}],
        'top_panel': {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': prints,
                      'print_source': 'every legend, frame, box, rule and scale is redrawn from the positions measured on the manual drawing (tools/build_dossier.py); brand_mark zones stay blank'},
        'left_panel': {'size_mm': [D, TOPZ], 'controls': [], 'prints': [], 'note': 'plain end'},
        'right_panel': {'size_mm': [D, TOPZ], 'controls': [], 'prints': [], 'note': 'plain end'},
        'front_panel': {'controls': front_controls, 'prints': front_prints},
        'rear_panel': {'controls': rear_controls, 'prints': rear_prints},
        'internals': {
            'known': [
                'USB audio: 16/24 bit, 44.1/48 kHz; one stereo master pair, headphones, mic in (manual).',
                'Bluetooth LE radio for MIDI to mobile devices (manual).',
                'Two USB-C ports: power in, and device connection with 5 V 3 A output (manual, rear drawing).'],
            'not_known': ['service part numbers: the AVL Gear listings and photos that gave them were fetched past a block and removed on 2026-12-18', 'board layout and chip set', 'fader and pot part numbers and travel', 'jog bearing and touch sensor design', 'Bluetooth module and FCC ID', 'screw count and underside layout'],
            'note': 'No teardown, service manual, schematic or FCC photos were found (raw/NOT-FOUND.md).'},
        'models_3d': {'exact': None, 'nearest': [], 'searched': ['Sketchfab (paid or non-downloadable models only; none used)', 'GrabCAD', 'Thingiverse', 'Printables'],
                      'note': 'nothing downloaded or traced; the model is procedural from this dossier'},
        'reference_files': ref_files, 'reference_links': ref_links,
        'gaps': [
            'No underside photo: feet y positions, screws and label unknown (feet x from the rear elevation).',
            'No straight end (left / right) views; the end profile is taken from the front and rear elevations.',
            'Fader lengths and travel are not published (only slot and scale lengths from the drawing).',
            'Jog diameter is not published by the maker; third-party figures disagree (111.6 mm, "5 inch").',
            'Pad and key lit colours follow the maker render (orange); the real unit shows them unlit grey / white in daylight photos.',
            'Knob grip: the real knobs have a fluted (star) grip; the model uses the engine\'s ribbed knob.',
            'No teardown, schematic, service manual or FCC photos: internals are part numbers and functions only.',
            'BEAT FX CH SELECT is a 3-position slide; the model shows it at "1" (the engine slide has two positions).',
            'DDJ-400 differences come from saved reviews only; its layout was not measured.']}
    for c in controls + rear_controls + front_controls:
        for k in [k for k, v in c.items() if v is None]: del c[k]
    json.dump(d, open(f'{out}/dossier.json', 'w'), indent=1, ensure_ascii=False)
    from collections import Counter
    print('top', len(controls), Counter(c['section'] for c in controls), 'prints', len(prints), 'rear', len(rear_controls), 'front', len(front_controls),
          'refs', len(ref_files), len(ref_links))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
