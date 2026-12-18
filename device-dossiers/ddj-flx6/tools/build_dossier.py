"""Build the ddj-flx6 dossier.json from values measured on the maker's to-scale vector drawing of the top panel
(quick start guide DRH1607A, page 3: a fully vector drawing, 6913 paths and no images), cross-checked on the maker's
orthographic renders (top 3300 x 1833, front 3300 x 604, rear 3300 x 605) and real photos.

usage: python3 -I tools/build_dossier.py raw/sources.json .        (run from the device folder)

Scale: the body top-face outline is 455.353 pt wide = published width 676.0 mm, so 1.484562 mm/pt (tools/qs3.py).
Every top-panel number is read off those paths (work/qs3.json via tools/qs3.py and tools/words.py) unless tagged otherwise.
Heights and the front / rear faces come from the maker's front and rear orthographic renders scaled by the width
(body 3000 px = 676 mm, 4.4379 px/mm).
"""
import json, sys, datetime

QS = 'raw/manuals/DDJ-FLX6-GT_DRH1607A_quickstart_multi.pdf'
TOPD = QS + '#page=3'
MAN = 'raw/manuals/DDJ-FLX6_DRI1673B_manual_EN.pdf'
SPEC = MAN + '#page=116'
PO = 'raw/photos-official/'
TOPR = PO + 'pioneerdj_news_4740134C-B66D-4C29-A48E-941AE04EF943.png'     # maker top render, 3300 x 1833
FRONTR = PO + 'pioneerdj_news_B8D73AFC-3F6C-4591-BA26-A971323B7514.png'   # maker front render, 3300 x 604
REARR = PO + 'pioneerdj_news_EF71BB81-54D3-4FD9-9AA3-AADA5B972E0C.png'    # maker rear render, 3300 x 605
REAL = 'raw/photos-other/bonedo_07_Pioneer_DJ_DDJ-FLX6.jpg'
PAGES = 'raw/pages/'
PROD = PAGES + 'pioneerdj_ddj-flx6_product.txt'

W, D = 676.0, 333.18          # top face; the published 345.7 mm depth includes the rear sockets and the front knobs
DX = 426.77                   # right deck = left deck moved right (not mirrored)
TOPZ = 49.7                   # top face above the desk (front and rear renders agree, 49.5 to 49.7 mm)

LEG = '#e4e5e8'; DIM = '#a3a5a9'; LINE = '#b9bbbf'; DARK = '#0c0c0d'
AMBER = '#ffb83a'; BLUE = '#2f8dff'; RED = '#ff3b30'; GREEN = '#46e06a'; WHITE = '#e8e8ea'
BOXC = '#b3b5b8'; BOXT = '#1b1b1d'


def V(v, c, src=None, note=None):
    d = {'v': v, 'c': c, 'src': src}
    if note: d['note'] = note
    return d


def conf(pos='drw', size='drw', h='photo', tp=0.3, ts=0.3, th=0.8):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}


def gap(cy, half, label_y):
    return round(cy - half - label_y, 2)


controls, prints = [], []


def add(**c):
    c.setdefault('surface', 'top'); c.setdefault('conf', conf()); c.setdefault('src', TOPD)
    controls.append(c); return c


def P(**p):
    prints.append(p); return p


def T(pid, text, x, y, size=2.4, color=LEG, w=None, **kw):
    w = w or max(len(text) * size * 0.72, size * 1.3)
    return P(id=pid, kind='printed_text', rect=[round(x - w / 2, 2), round(y - size / 2, 2), round(x + w / 2, 2), round(y + size / 2, 2)],
             text=text, text_size=size, color=color, **kw)


def FRAME(pid, text, x, y, w, d, color=DIM, size=1.9):
    P(id=pid + '_frame', kind='printed_frame', rect=[round(x - w / 2, 2), round(y - d / 2, 2), round(x + w / 2, 2), round(y + d / 2, 2)], color=color, r=0.5, line_mm=0.3)
    if text: T(pid + '_text', text, x, y + 0.05, size, color, w - 1.2)


def BOX(pid, text, x, y, w, d, size=1.9):
    P(id=pid, kind='printed_box', rect=[round(x - w / 2, 2), round(y - d / 2, 2), round(x + w / 2, 2), round(y + d / 2, 2)], color=BOXC, r=0.5,
      text=text, text_color=BOXT, text_size=size)


def LINE_(pid, x0, y0, x1, y1, color=LINE, note=None):
    p = P(id=pid, kind='printed_line', rect=[round(x0, 2), round(y0, 2), round(x1, 2), round(y1, 2)], color=color)
    if note: p['note'] = note


def LINES(pid, x0, x1, ys, lw, color=LINE):
    P(id=pid, kind='printed_lines', x=[x0, x1], y=[0, 0], y_list=[round(v, 2) for v in ys], line_mm=lw, color=color,
      note='horizontal rules from x0 to x1 (y [0,0] keeps the engine from drawing end posts)')


# =============================== decks ===============================
DECK_NOTE = 'right deck: the left deck values moved +%.2f mm (drawing repeats the deck at +426.70 to +426.80)' % DX
for side, dx, n in (('deck_left', 0.0, 1), ('deck_right', DX, 2)):
    X = lambda x: round(x + dx, 2)
    tagR = None if n == 1 else DECK_NOTE
    decks = '1 / 3' if n == 1 else '2 / 4'
    # --- loop row (y 20.07) ---
    for cid, nm, x, lab, ref, fn, sh in (('loop_in', 'Loop in (IN / 4BEAT)', 21.71, None, '1', 'set the loop in point; during a loop: IN ADJUST', '4-beat auto loop'),
                                          ('loop_out', 'Loop out (OUT)', 47.26, 'OUT', '2', 'set the loop out point and start the loop; during a loop: OUT ADJUST', None)):
        add(id=f'{side}.{cid}', section=side, type='button', name=nm, manual_ref='deck ' + ref, x=X(x), y=20.07, dia=12.91, hole_dia=16.16, h=2.2,
            shape='round', style='round_dome_lit', light=AMBER, label=lab, label_gap_mm=gap(20.07, 6.455, 7.61) if lab else None, legend_mm=2.6,
            function=fn, shift_fn=sh, note=tagR)
    T(f'{side}.in_label', '\u2022 IN / \u2013 4 BEAT', X(21.7), 7.61, 2.6, LEG, 25.0)
    add(id=f'{side}.reloop_exit', section=side, type='button', name='RELOOP/EXIT', manual_ref='deck 3', x=X(72.61), y=20.07, dia=9.23, hole_dia=12.0, h=1.6,
        shape='round', style='round_rubber unlit', label='RELOOP/EXIT', label_gap_mm=gap(20.07, 4.615, 9.98), legend_mm=2.5,
        function='return to the loop and play it / exit the loop', shift_fn='ACTIVE LOOP', note=tagR)
    for cid, nm, x, icon, ref, sh in (('cue_loop_call_back', 'CUE/LOOP CALL back', 103.57, 'arrow_left', '4', '1/2X (halve the loop)'),
                                       ('cue_loop_call_fwd', 'CUE/LOOP CALL forward', 124.61, 'arrow_right', '5', '2X (double the loop)')):
        add(id=f'{side}.{cid}', section=side, type='button', name=nm, manual_ref='deck ' + ref, x=X(x), y=20.07, dia=7.39, hole_dia=9.12, h=1.4,
            shape='round', style='round_icon', light=WHITE, cap_icon=icon, function='call the previous / next memory cue or loop', shift_fn=sh, note=tagR)
    add(id=f'{side}.memory', section=side, type='button', name='MEMORY', manual_ref='deck 6', x=X(145.65), y=20.07, dia=7.39, hole_dia=9.12, h=1.4,
        shape='round', style='round_rubber unlit', label='MEMORY', label_gap_mm=gap(20.07, 3.695, 11.3), legend_mm=2.5,
        function='store a memory cue or loop', shift_fn='DELETE (delete the memory cue or loop)', note=tagR)
    T(f'{side}.cue_loop', 'CUE/LOOP', X(114.0), 11.3, 2.5, LEG, 18.0)
    T(f'{side}.call', 'CALL', X(113.99), 16.12, 2.5, LEG, 8.7)
    T(f'{side}.half_x', '1/2X', X(103.49), 28.62, 1.95, DIM)
    T(f'{side}.two_x', '2X', X(124.5), 28.67, 1.95, DIM)
    BOX(f'{side}.loop_box', 'LOOP', X(113.99), 28.61, 9.93, 3.91)
    BOX(f'{side}.in_adjust', 'IN ADJUST', X(21.66), 32.99, 16.13, 4.0)
    BOX(f'{side}.out_adjust', 'OUT ADJUST', X(47.16), 32.99, 19.61, 4.0)
    FRAME(f'{side}.active_loop', 'ACTIVE LOOP', X(72.67), 30.24, 19.06, 3.22)
    FRAME(f'{side}.delete', 'DELETE', X(145.95), 28.61, 13.85, 3.22)
    for i, (a, w_) in enumerate(((34.57, 9.48), (60.97, 11.37), (114.03, 12.08), (135.22, 11.95))):
        if i == 2: continue  # the LOOP box sits on this rule
        LINE_(f'{side}.loop_rule_{i + 1}', X(a - w_ / 2), 19.82, X(a + w_ / 2), 20.32, LINE, 'thin rule joining the loop keys')
    # --- jog cutter, deck select, shift ---
    add(id=f'{side}.jog_cutter', section=side, type='button', name='JOG CUTTER', manual_ref='deck 22', x=X(47.16), y=48.82, dia=11.39, hole_dia=14.45, h=1.6,
        shape='round', style='transport round_ring', light=BLUE, cap_icon='record', face={'dia': 8.7},
        function='JOG CUTTER: cut between the two tracks with the jog (6 sections)', shift_fn='VINYL (vinyl mode on/off)', note=tagR)
    T(f'{side}.jog_cutter_label', 'JOG CUTTER', X(27.93), 46.21, 2.6, LEG, 17.0)
    FRAME(f'{side}.vinyl', 'VINYL', X(28.83), 51.13, 11.86, 3.22)
    LINE_(f'{side}.jog_cutter_lead', X(51.0), 52.6, X(55.5), 53.0, DIM, 'short lead from the key toward the jog (simplified)')
    add(id=f'{side}.deck_select', section=side, type='button', name=f'DECK select ({decks})', manual_ref='deck 21', x=X(21.68), y=76.49, dia=11.39, hole_dia=14.45, h=1.6,
        shape='round', style='transport round_ring', light=RED, cap_text='3' if n == 1 else '4', face={'dia': 8.65},
        label='DECK', label_gap_mm=gap(76.49, 5.695, 65.83), legend_mm=2.6, function=f'switch this deck between decks {decks}', shift_fn='DUAL (dual deck mode)', note=tagR)
    FRAME(f'{side}.dual', 'DUAL', X(21.65), 87.17, 9.85, 3.22)
    add(id=f'{side}.shift', section=side, type='button', name='SHIFT', manual_ref='deck 19', x=X(21.68), y=227.35, dia=11.39, hole_dia=14.45, h=1.6,
        shape='round', style='round_rubber unlit', function='second function of the other controls', note=tagR)
    FRAME(f'{side}.shift_label', 'SHIFT', X(37.11), 227.45, 10.40, 3.40, DIM, 2.0)
    # --- jog ---
    add(id=f'{side}.jog', section=side, type='jog_wheel', name='Jog wheel (touch top, outer ring, on-jog display)', manual_ref='deck 20', x=X(124.41), y=145.83,
        dia=206.65, top_dia=166.17, platter_edge_dia=173.85, recess_dia=215.91, h=17.1, shape='round', style='jog_cone_pockets',
        top_color='#0b0b0c', rim_color='#141416', top_finish='gloss',
        edge_ring={'bright_outer_dia': 168.74, 'color': '#8d9096', 'note': 'thin light bevel at the platter edge (rings 166.17 / 168.74 / 171.35 / 173.85 mm on the drawing)'},
        profile_rh=[[0, 17.1], [78.0, 17.05], [82.4, 16.4], [84.4, 14.2], [86.4, 12.6], [88.4, 10.4], [90.4, 8.3], [92.4, 6.1], [94.4, 4.0], [96.4, 2.2], [98.4, 1.6], [102.4, 1.3], [103.33, 0.0]],
        profile_note='radius, height above the top face: measured on the maker front and rear renders (silhouette); 45 degree cone from the platter edge to a low flange',
        pockets={'count': 24, 'pitch_deg': 15, 'first_deg': 0, 'r_mm': 94.5, 'tangential_mm': 21.0, 'radial_mm': 12.85, 'r_range_mm': [88.4, 101.3], 'c': 'drw',
                 'cavity_scale': V(0.8, 'photo', TOPR, 'the dark cavity is about 17 mm wide inside the 21 mm drawn outline on the top render'),
                 'note': 'recessed finger pockets cut into the cone (drawing: 24 at 15 degree pitch, one at 3 o\'clock); drawn by model/extra.js'},
        centre_print={'disc_dia': 80.2, 'graphic_dia': 65.56, 'tick_ring': {'r0': 19.6, 'r1': 32.6, 'count': 120, 'color': '#9a9ca0', 'bright_deg': -110, 'note': 'ticks are brightest at the top left and fade round to the bottom right (maker top render)'},
                      'marker': {'deg': -118, 'color': '#ff3b30', 'note': 'red position marker (11 o\'clock on the render)'},
                      'dash_rings': [{'r': 15.2, 'w': 1.3, 'gaps': 4, 'color': '#b5b7bb'}, {'r': 12.4, 'w': 0.9, 'gaps': 4, 'color': '#6c6e72'}],
                      'hub_dia': 17.0, 'note': 'On Jog Display (product page); our own drawing of the idle graphic, drawn by model/extra.js'},
        light=None, touch=V('touch-sensitive top', 'pub', MAN + '#page=20'),
        function='top: scratch (vinyl mode) / pitch bend; outer ring: pitch bend; centre: on-jog display', shift_fn='SEARCH (fast search)', note=tagR,
        conf=conf(h='photo', th=0.6, ts=0.4))
    P(id=f'{side}.jog_well', kind='recess_ring', centre=[X(124.41), 145.83], r0=103.3, r1=107.95, color='#09090a', note='gap round the jog (215.91 mm opening)')
    P(id=f'{side}.search_arc', kind='printed_arc', centre=[X(124.41), 145.83], r=111.2, from_deg=-80, to_deg=-50, color=DIM, line_mm=0.3,
      note='"- SEARCH +" arc legend with arrow ends at about 1 o\'clock round the jog')
    T(f'{side}.search', '\u2013 SEARCH +', X(124.41 + 113.6 * 0.4226), 145.83 - 113.6 * 0.9063, 2.2, LEG, 15.0, rot_deg=25.0)
    # --- CUE, PLAY ---
    for cid, nm, y, ref, fn, sh in (('cue', 'CUE', 267.66, '18', 'set, return to and preview the cue point', 'return to the track start'),
                                     ('play', 'PLAY/PAUSE', 307.5, '17', 'play / pause', 'stutter from the cue point')):
        c = add(id=f'{side}.{cid}', section=side, type='button', name=nm, manual_ref='deck ' + ref, x=X(31.03), y=y, dia=26.37, hole_dia=31.16, h=2.0,
                shape='round', style='transport cap_lit', light=AMBER if cid == 'cue' else GREEN,
                bezel_ring={'inner_dia': 23.26, 'outer_dia': 26.37, 'color': '#55585d', 'note': 'dark spun metal-look ring round the dark face (drawn by model/extra.js)'},
                cap_face={'dia': 23.26, 'finish': 'spun_black', 'text': 'CUE' if cid == 'cue' else None, 'text_color': AMBER, 'text_mm': 3.6,
                          'icon': 'play_pause' if cid == 'play' else None, 'icon_color': GREEN, 'icon_mm': 5.6},
                function=fn, shift_fn=sh, note=tagR, conf=conf(h='photo', th=0.6))
        if cid == 'cue': c['cap_text'] = 'CUE'
        else: c['cap_icon'] = 'play_pause'
    T(f'{side}.play_label', 'PLAY/PAUSE', X(30.96), 288.69, 2.6, LEG, 21.6)
    # --- pad mode keys and pads ---
    for i, (txt, sub, ref) in enumerate((('HOT CUE', 'KEYBOARD', '12'), ('PAD FX', 'KEY SHIFT', '13'), ('BEAT JUMP', 'BEAT LOOP', '14'), ('SAMPLER', 'SP. SCRATCH', '15'))):
        x = (83.94, 110.88, 137.82, 164.76)[i]
        add(id=f'{side}.mode_{txt.lower().replace(" ", "_")}', section=side, type='button', name=f'Pad mode: {txt}', manual_ref='deck ' + ref, x=X(x), y=268.01,
            w=20.8, d=5.15, h=1.6, corner_r=0.8, hole={'w': 22.44, 'd': 6.8}, lit_frame={'w': 19.28, 'd': 4.17}, shape='rounded_rect', style='framed', light=BLUE, cap_text=txt,
            function=f'pad mode {txt}', shift_fn=f'pad mode {sub}', note=tagR)
        FRAME(f'{side}.mode_sub_{i + 1}', sub, X((83.92, 110.93, 137.94, 164.94)[i]), 274.04, 21.61, 3.40, DIM, 1.9)
    T(f'{side}.pad_mode', 'PAD MODE', X(124.7), 261.04, 2.5, LEG, 17.0)
    LINE_(f'{side}.pad_mode_rule_l', X(73.6), 260.89, X(114.2), 261.19, DIM)
    LINE_(f'{side}.pad_mode_rule_r', X(135.2), 260.89, X(175.2), 261.19, DIM)
    for r, y in enumerate((286.4, 310.39)):
        for k, x in enumerate((83.94, 110.88, 137.82, 164.76)):
            idx = r * 4 + k + 1
            add(id=f'{side}.pad{idx}', section=side, type='performance_pad', name=f'Performance pad {idx}', manual_ref='deck 16', x=X(x), y=y,
                w=20.8, d=17.62, h=2.0, corner_r=1.2, hole={'w': 22.44, 'd': 19.26}, top={'w': 19.68, 'd': 16.69, 'color': '#0f0f10'},
                shape='rounded_rect', style='pad_rgb lit_edge', light=BLUE, photo_color=BLUE,
                function=f'pad {idx} in the selected mode (hot cue, pad FX, beat jump, sampler ...)',
                note='lit as on the maker render: a thin blue edge round a dark top (dark top drawn by model/extra.js); grey when unlit (real photo)' + ('' if n == 1 else '; ' + DECK_NOTE),
                conf=conf(h='photo', th=0.5))
    # --- beat sync, master, tempo ---
    for cid, nm, x, col, txt, ref, sh in (('beat_sync', 'BEAT SYNC', 216.0, WHITE, 'BEAT\nSYNC', '9', 'TEMPO RANGE'), ('master', 'MASTER', 232.16, AMBER, 'MASTER', '10', None)):
        add(id=f'{side}.{cid}', section=side, type='button', name=nm, manual_ref='deck ' + ref, x=X(x), y=227.48, dia=9.77, hole_dia=11.67, h=1.6,
            shape='round', style='transport round_ring', light=col, cap_text=txt, face={'dia': 8.46},
            function='sync tempo and beat to the master deck' if cid == 'beat_sync' else 'set this deck as the sync master', shift_fn=sh, note=tagR)
    P(id=f'{side}.sync_frame', kind='printed_frame', rect=[X(224.08 - 15.47), 227.48 - 7.385, X(224.08 + 15.47), 227.48 + 7.385], color='#4a4b4f', r=7.0, line_mm=0.4,
      note='pill-shaped surround of BEAT SYNC and MASTER (30.94 x 14.77 mm)')
    FRAME(f'{side}.tempo_range', 'TEMPO RANGE', X(225.48), 238.2, 22.0, 3.0, DIM, 1.9)
    add(id=f'{side}.tempo', section=side, type='pitch_fader', name='TEMPO slider', manual_ref='deck 11', x=X(224.02), y=283.04,
        slot={'x': X(224.02), 'y0': 249.71, 'y1': 316.37, 'w': 3.38}, travel_mm=60.0, travel_note='est: printed scale spans 59.98 mm (252.84 to 312.82), slot 66.66 mm; travel not published',
        cap={'w': 17.09, 'd': 19.08, 'h': 12.0, 'color': '#1b1b1d', 'finish': 'black with a silver top band and a white centre line (render)'},
        cap_y=282.78, h=12.0, shape='slot', style='pitch_60', light=None, orientation='vertical',
        function='tempo; minus at the top, plus toward the DJ', note='cap drawn at the centre (0) as on the drawing and the render' + ('' if n == 1 else '; ' + DECK_NOTE),
        conf=conf(h='est', th=2.0))
    P(id=f'{side}.tempo_frame', kind='printed_frame', rect=[X(223.94 - 12.35), 282.88 - 41.685, X(223.94 + 12.35), 282.88 + 41.685], color='#46474b', r=2.0, line_mm=0.45,
      note='frame round the tempo slider (24.7 x 83.37 mm)')
    ys = [252.84 + 5.0 * i for i in range(13)]
    LINES(f'{side}.tempo_ticks_l', X(215.6), X(219.1), ys, 0.3)
    LINES(f'{side}.tempo_ticks_r', X(228.8), X(232.3), ys, 0.3)
    for i, y in enumerate(ys):
        if y in (252.84, 312.84) or abs(y - 282.84) < 0.1: continue
        P(id=f'{side}.tempo_dot_{i}', kind='printed_box', rect=[X(207.42), round(y - 0.3, 2), X(208.02), round(y + 0.3, 2)], color=DIM, r=0.3)
    T(f'{side}.tempo_minus', '\u2013', X(207.72), 252.84, 2.5)
    T(f'{side}.tempo_zero', '0', X(207.72), 282.82, 2.5)
    T(f'{side}.tempo_plus', '+', X(207.72), 312.82, 2.5)
    T(f'{side}.tempo_label', 'TEMPO', X(222.61), 320.11, 2.5, LEG, 9.5)
    # --- merge FX pod ---
    P(id=f'{side}.merge_pod', kind='printed_fill', rect=[X(195.29), 3.14, X(245.2), 70.54], r=6.0, color='#18181a',
      note='glossy black pod round the MERGE FX controls (49.91 x 67.39 mm)')
    P(id=f'{side}.merge_pod_edge', kind='printed_frame', rect=[X(195.29), 3.14, X(245.2), 70.54], r=6.0, color='#55565a', line_mm=0.35)
    T(f'{side}.merge_label', 'MERGE FX', X(209.5), 7.83, 2.9, LEG, 17.5)
    add(id=f'{side}.merge_fx_select', section=side, type='button', name='MERGE FX select', manual_ref='deck 7', x=X(204.72), y=14.61, w=9.75, d=3.41, h=1.2, corner_r=1.6,
        hole={'w': 11.29, 'd': 4.95}, shape='rounded_rect', style='rubber unlit', function='choose the merge FX (1 to 4, shown by the lit numbers)',
        shift_fn='merge FX preset', note=tagR)
    for k, (x, t) in enumerate(((219.38, '1'), (225.47, '2'), (231.59, '3'), (237.40, '4'))):
        T(f'{side}.merge_led_{t}', t, X(x), 14.39, 2.4, RED, 2.0, note='indicator: lit red numeral (selected merge FX)')
    add(id=f'{side}.merge_fx', section=side, type='knob', name='MERGE FX knob', manual_ref='deck 8', x=X(220.23), y=45.6, dia=25.01, skirt_dia=27.64, top_dia=21.86,
        ring_dia=34.17, lit_ring={'inner_dia': 29.9, 'outer_dia': 34.17, 'color': BLUE, 'note': 'blue lit ring (render); drawn by model/extra.js'},
        pod_ring_dia=39.85, h=16.9, shape='round', style='no_pointer fx_led_ring smooth', light=BLUE,
        function='turn: build up the merge effect; press: release it and play the drop sample', note=tagR, conf=conf(h='photo', th=0.6))
    P(id=f'{side}.merge_well', kind='recess_ring', centre=[X(220.23), 45.6], r0=17.1, r1=19.9, color='#0b0b0c')

# =============================== mixer ===============================
M = 'mixer'
CH = {3: 265.96, 1: 301.99, 2: 338.02, 4: 374.05}
KN_T = dict(dia=13.09, skirt_dia=15.06, top_dia=9.48, h=18.2, shape='round', style='knob_pointer', light=None)
KN_E = dict(dia=14.95, skirt_dia=17.2, top_dia=10.83, h=18.2, shape='round', style='knob_pointer', light=None)
KC = conf(h='photo', th=0.6)
# browser
add(id='mixer.browse', section=M, type='encoder', name='Rotary selector (browse, push)', manual_ref='browser 3', x=320.13, y=23.83, dia=19.47, ring_dia=21.06,
    top_dia=15.24, h=15.6, shape='round', style='encoder_large knurled', light=None, function='turn: move the cursor in the library; push: open folders / load',
    shift_fn='fast scroll', conf=conf(h='photo', th=0.8))
P(id='mixer.browse_well', kind='recess_ring', centre=[320.13, 23.83], r0=10.53, r1=11.83, color='#0b0b0c')
add(id='mixer.back', section=M, type='button', name='BACK (library back)', manual_ref='browser 2', x=291.67, y=23.63, w=9.56, d=6.09, h=1.4, corner_r=0.8,
    hole={'w': 11.02, 'd': 7.55}, shape='rounded_rect', style='icon', light=WHITE, cap_color='#3a3b3f', cap_icon='arrow_left',
    function='move up one level in the library', shift_fn='tree view / list view (icon below)')
FRAME('mixer.back_sub', None, 291.68, 30.97, 9.5, 4.5)
LINES('mixer.back_sub_icon', 290.1, 293.3, [29.97, 30.97, 31.97], 0.5, DIM)
add(id='mixer.view', section=M, type='button', name='VIEW', manual_ref='browser 4', x=348.22, y=23.63, w=9.56, d=6.09, h=1.4, corner_r=0.8,
    hole={'w': 11.02, 'd': 7.55}, shape='rounded_rect', style='icon', light=WHITE, cap_color='#3a3b3f', cap_text='VIEW',
    function='change the library view', shift_fn='TAG TRACK (add to the tag list)')
T('mixer.tag_track_1', '\u2013 TAG', 346.3, 14.84, 2.0, LEG, 6.5); T('mixer.tag_track_2', 'TRACK', 347.3, 17.64, 2.0, LEG, 6.5)
FRAME('mixer.view_sub', None, 348.29, 30.97, 9.5, 4.5)
P(id='mixer.view_sub_icon', kind='printed_line', rect=[346.6, 30.7, 350.0, 31.2], color=DIM, rot_deg=-40, note='simplified expand-arrow icon')
add(id='mixer.deck4_sampler', section=M, type='switch', name='DECK 4 / SAMPLER selector', manual_ref='browser 5', x=374.14, y=23.63, w=7.55, d=15.3, h=4.0,
    rotation_deg=90, position=0, positions=2, window={'w': 15.3, 'd': 7.55}, lever={'w': 9.55, 'd': 6.09, 'x': 372.7}, shape='slide', style='slide_2pos horizontal',
    function='channel 4 plays deck 4 or the sampler', note='horizontal 2-position slide; drawn at DECK 4 (lever at x 372.7, as on the drawing and render)',
    conf=conf(h='est', th=1.0))
T('mixer.deck4_label', 'DECK 4', 368.0, 14.84, 2.0, LEG, 7.0); T('mixer.sampler_label', 'SAMPLER', 381.0, 14.84, 2.0, LEG, 10.3)
T('mixer.performance', 'PERFORMANCE', 266.4, 22.14, 2.0, '#b8babd', 17.0)
T('mixer.dj_controller', 'DJ CONTROLLER', 266.0, 25.67, 2.0, '#b8babd', 18.0)
P(id='mixer.model_name', kind='brand_mark', rect=[254.2, 13.8, 277.7, 17.5], note='model name; leave blank')
# INST. DOUBLES bracket
T('mixer.inst_doubles', '\u2022 \u2022 INST. DOUBLES', 320.0, 45.74, 2.1, LEG, 22.0)
LINE_('mixer.inst_rule_l', 252.4, 45.6, 307.0, 45.9)
LINE_('mixer.inst_rule_r', 333.0, 45.6, 387.6, 45.9)
LINE_('mixer.inst_post_l', 252.4, 45.6, 252.7, 48.4)
LINE_('mixer.inst_post_r', 387.3, 45.6, 387.6, 48.4)
for x in (283.97, 319.98, 355.99):
    LINE_(f'mixer.strip_rule_{x:.0f}', x - 0.15, 50.07, x + 0.15, 233.40, LINE, 'channel divider')
    LINE_(f'mixer.strip_rule_low_{x:.0f}', x - 0.15, 279.33, x + 0.15, 289.33, LINE)
for ch, x in CH.items():
    add(id=f'mixer.load_{ch}', section=M, type='button', name=f'LOAD deck {ch}', manual_ref='browser 1', x=round(x + 0.04, 2), y=53.14, w=17.8, d=5.46, h=1.4, corner_r=0.8,
        hole={'w': 19.6, 'd': 7.25}, shape='rounded_rect', style='icon', light=WHITE, cap_color='#3a3b3f', cap_text='LOAD',
        function=f'load the selected track to deck {ch}', shift_fn='sort the library' if ch in (1, 2) else 'sort / instant doubles')
    add(id=f'mixer.trim_{ch}', section=M, type='knob', name=f'TRIM, channel {ch}', manual_ref='mixer 1', x=x, y=76.34, label='TRIM', label_gap_mm=gap(76.34, 7.53, 63.78),
        legend_mm=2.5, scale={'arc': True, 'ticks': 0, 'gap_mm': 1.3}, function='channel gain', conf=KC, **KN_T)
    T(f'mixer.trim_{ch}_min', '\u2212\u221e', x - 8.66, 85.77, 2.0, DIM); T(f'mixer.trim_{ch}_max', '+9', x + 8.1, 85.79, 2.0, DIM)
    for band, y, ly in (('HI', 103.03, 89.81), ('MID', 129.73, 116.33), ('LOW', 156.42, 143.49)):
        add(id=f'mixer.eq_{band.lower()}_{ch}', section=M, type='knob', name=f'EQ {band}, channel {ch}', manual_ref='mixer 6', x=x, y=y, label=band,
            label_gap_mm=gap(y, 8.6, ly), legend_mm=2.5, scale={'dots': 11, 'gap_mm': 2.0, 'centre_mark': False}, function=f'{band.lower()} band, -26 dB to +6 dB', conf=KC, **KN_E)
        T(f'mixer.eq_{band.lower()}_{ch}_min', '\u221226', x - 8.96, y + 9.35, 2.0, DIM); T(f'mixer.eq_{band.lower()}_{ch}_max', '+6', x + 8.12, y + 9.37, 2.0, DIM)
    LINE_(f'mixer.eq_bracket_{ch}', x + 13.8, 99.5, x + 14.1, 160.0, DIM, 'EQ bracket right of the HI / MID / LOW knobs')
    T(f'mixer.eq_label_{ch}', 'EQ', x + 14.19, 129.62, 2.6, LEG, 4.6)
    add(id=f'mixer.filter_{ch}', section=M, type='knob', name=f'FILTER, channel {ch}', manual_ref='mixer 7', x=x, y=184.11, label='FILTER', label_gap_mm=gap(184.11, 8.6, 172.44),
        legend_mm=2.5, scale={'arc': True, 'ticks': 0, 'gap_mm': 0.9, 'color': '#d6d7da'}, function='low-pass (left) / high-pass (right) filter', conf=KC, **KN_E)
    P(id=f'mixer.filter_{ch}_arc', kind='printed_arc', centre=[x, 184.11], r=9.9, from_deg=135, to_deg=405, color='#d6d7da', line_mm=0.9, note='thick white scale arc round the FILTER knob')
    T(f'mixer.filter_{ch}_lpf', 'LPF', x - 9.29, 194.78, 1.95, LEG); T(f'mixer.filter_{ch}_hpf', 'HPF', x + 9.04, 194.78, 1.95, LEG)
    T(f'mixer.ch_number_{ch}', str(ch), x, 203.9, 4.9, LEG, 3.5)
    add(id=f'mixer.level_meter_{ch}', section=M, type='led_meter', name=f'Channel level indicator {ch}', manual_ref='mixer 5', x=round(x - 14.2, 2), y=108.85, w=1.75, d=40.1,
        leds={'count': 5, 'pitch': 8.51, 'y0': 91.82, 'dia': 1.75, 'shape': 'rect', 'w': 1.75, 'd': 6.05, 'columns': [round(x - 14.2, 2)],
              'colors': [RED, '#ff9a2e', '#ff9a2e', '#b6ef3a', '#58e04a'], 'lit': 5},
        orientation='vertical', light='multi', function='channel level before the fader, 5 segments', conf=conf(h='est', th=0.5))
    add(id=f'mixer.cue_{ch}', section=M, type='button', name=f'Headphones CUE, channel {ch}', manual_ref='mixer 8', x=round(x + 0.11, 2), y=216.27, w=17.8, d=5.46, h=1.5,
        corner_r=0.7, hole={'w': 19.6, 'd': 7.25}, lit_frame={'w': 16.3, 'd': 4.37}, shape='rounded_rect', style='framed', light=AMBER, cap_text='CUE',
        function='send channel to the headphones', shift_fn='tap tempo / beat grid (software)')
    sx = round(x + 0.06, 2)
    add(id=f'mixer.channel_fader_{ch}', section=M, type='channel_fader', name=f'Channel fader {ch}', manual_ref='mixer 9', x=sx, y=256.07,
        slot={'x': sx, 'y0': 233.2, 'y1': 278.94, 'w': 3.39}, travel_mm=39.7, travel_note='est: slot 45.74 mm, printed scale 38.98 mm; travel not published',
        cap={'w': 20.7, 'd': 9.06, 'h': 12.0, 'color': '#1b1b1d', 'finish': 'black, silver-grey top band and white index line (render)'},
        h=12.0, shape='slot', style='channel_45 flat', light=None, orientation='vertical', function='channel volume',
        note='cap drawn at mid travel as on the maker render (the drawing shows it at the bottom)', conf=conf(h='est', th=2.0))
    LINES(f'mixer.ch{ch}_scale_l', round(x - 11.42, 2), round(x - 5.81, 2), [236.85 + 3.898 * i for i in range(11)], 0.3)
    LINES(f'mixer.ch{ch}_scale_r', round(x + 5.89, 2), round(x + 11.5, 2), [236.85 + 3.898 * i for i in range(11)], 0.3)
for xc in (283.94, 319.95, 355.96):
    for i, t in enumerate(['10', '9', '8', '7', '6', '5', '4', '3', '2', '1', '0']):
        T(f'mixer.fader_num_{xc:.0f}_{t}', t, xc, round(236.9 + 3.893 * i, 2), 1.95, DIM, 2.8)
# crossfader
add(id='mixer.crossfader', section=M, type='crossfader', name='Crossfader', manual_ref='mixer 10', x=320.2, y=313.33,
    slot={'y': 313.33, 'x0': 296.96, 'x1': 343.44, 'w': 3.38}, travel_mm=40.5, travel_note='est: slot 46.48 mm less the cap stem; travel not published',
    cap={'w': 9.07, 'd': 20.69, 'h': 12.4, 'color': '#1b1b1d', 'finish': 'black, silver-grey top band, white index line'},
    h=12.4, shape='slot', style='crossfader flat', light=None, orientation='horizontal', function='blend the channels assigned to the crossfader',
    note='cap drawn at the centre as on the maker render (the drawing shows it at the left end)', conf=conf(h='photo', th=1.5))
P(id='mixer.xf_marks', kind='printed_lines', x=[299.98, 319.98, 339.99], y=[301.95, 324.49], line_mm=0.5, color=LINE, note='three vertical marks across the crossfader slot')
P(id='mixer.maker_logo', kind='brand_mark', rect=[300.5, 292.6, 345.0, 299.2], note='maker logo above the crossfader; leave blank')
P(id='mixer.seam_lip', kind='printed_line', rect=[241.48, 3.14, 241.98, 331.96], color='#4b4c50', note='light edge of the deck / mixer gap')

# =============================== master / FX column ===============================
F = 'fx_column'
P(id='fx.column', kind='printed_fill', rect=[391.7, 1.4, 430.66, 332.02], r=3.0, color='#121213', note='glossy black master / beat FX column (38.96 x 330.62 mm)')
P(id='fx.column_edge', kind='printed_frame', rect=[391.7, 1.4, 430.66, 332.02], r=3.0, color='#6a6c70', line_mm=0.35, note='light edge round the column')
T('fx.master', 'MASTER', 411.01, 7.83, 3.0, LEG, 17.0)
add(id='fx.master_level', section=F, type='knob', name='MASTER LEVEL', manual_ref='mixer 3', x=411.09, y=28.38, label='LEVEL', label_gap_mm=gap(28.38, 7.53, 14.94),
    legend_mm=2.5, scale={'dots': 11, 'gap_mm': 2.0}, function='master output level', conf=KC, **KN_T)
T('fx.master_min', '\u2212\u221e', 402.14, 37.54, 2.0, DIM); T('fx.master_max', '+5dB', 419.37, 37.57, 2.0, DIM); T('fx.master_0db', '0dB', 422.37, 21.64, 1.9, DIM)
add(id='fx.master_cue', section=F, type='button', name='Headphones CUE (master)', manual_ref='mixer 2', x=411.34, y=53.12, w=17.8, d=5.46, h=1.5, corner_r=0.7,
    hole={'w': 19.6, 'd': 7.25}, lit_frame={'w': 16.3, 'd': 4.37}, shape='rounded_rect', style='framed', light=AMBER, cap_text='CUE', function='monitor the master output in the headphones')
add(id='fx.booth_level', section=F, type='knob', name='BOOTH LEVEL', manual_ref='mixer 4', x=411.02, y=76.34, label='BOOTH LEVEL', label_gap_mm=gap(76.34, 7.53, 63.77),
    legend_mm=2.5, scale={'arc': True, 'ticks': 0, 'gap_mm': 1.3}, function='booth output level', conf=KC, **KN_T)
T('fx.booth_min', '\u2212\u221e', 402.36, 86.56, 2.0, DIM); T('fx.booth_max', '0', 417.99, 86.62, 2.0, DIM)
T('fx.beat_fx', 'BEAT FX', 411.0, 98.81, 3.0, LEG, 17.0)
T('fx.fx_select_label', 'FX SELECT', 411.13, 111.09, 2.5, LEG, 18.0)
for row, y in (('1', 118.68), ('2', 125.62)):
    T(f'fx.fx{row}_label', 'FX ' + row, 401.6, y, 2.1, LEG, 6.0)
    for t, x in (('1', 410.89), ('2', 417.22), ('3', 423.59)):
        T(f'fx.fx{row}_led_{t}', t, x, y, 2.0, RED, 1.6, note='indicator: lit red numeral (selected beat FX)')
add(id='fx.beat_fx_select', section=F, type='button', name='BEAT FX SELECT', manual_ref='effects 1', x=410.99, y=137.31, dia=7.61, hole_dia=9.31, h=1.5,
    shape='round', style='round_rubber unlit', function='choose the beat effect (FX1 / FX2 numbers light)')
T('fx.ch_select_label', 'CH SELECT', 411.0, 153.42, 2.5, LEG, 18.0)
for t, x in (('3', 399.02), ('1', 404.85), ('2', 410.93), ('4', 416.78), ('MST', 423.31)):
    T(f'fx.ch_led_{t}', t, x, 160.79, 2.0, RED, 4.5 if t == 'MST' else 1.6, note='indicator: lit red legend (beat FX channel)')
add(id='fx.ch_select', section=F, type='button', name='BEAT FX CH SELECT', manual_ref='effects 2', x=410.99, y=172.69, dia=7.61, hole_dia=9.31, h=1.5,
    shape='round', style='round_rubber unlit', function='choose the channel for the beat effect (3, 1, 2, 4, master)')
T('fx.beat_label', 'BEAT', 411.08, 189.25, 2.5, LEG, 8.7)
for t, x in (('1/4', 401.62), ('1/2', 407.98), ('3/4', 414.24), ('1', 420.32)):
    T(f'fx.beat_led_{t.replace("/", "_")}', t, x, 196.83, 1.95, RED, 4.0, note='indicator: lit red legend (beat length)')
for t, x in (('4', 401.82), ('8', 408.17), ('16', 414.20), ('32', 420.41)):
    T(f'fx.beat_led_{t}', t, x, 203.03, 1.95, RED, 3.0, note='indicator: lit red legend (beat length)')
for cid, x, icon, sub, ref in (('beat_left', 403.9, 'arrow_left', 'AUTO', '3'), ('beat_right', 418.25, 'arrow_right', 'TAP', '4')):
    add(id=f'fx.{cid}', section=F, type='button', name='BEAT ' + ('left' if cid == 'beat_left' else 'right'), manual_ref='effects ' + ref, x=x, y=216.03, w=9.56, d=6.09, h=1.4,
        corner_r=0.7, hole={'w': 11.02, 'd': 7.55}, shape='rounded_rect', style='icon', light=WHITE, cap_color='#3a3b3f', cap_icon=icon,
        function='halve / double the beat FX length', shift_fn='AUTO (beat FX auto mode)' if sub == 'AUTO' else 'TAP (tap the beat FX tempo)')
    FRAME(f'fx.{cid}_sub', sub, (403.76, 418.26)[cid == 'beat_right'], 223.54, 9.5, 3.6, DIM, 1.9)
add(id='fx.level_depth', section=F, type='knob', name='BEAT FX LEVEL/DEPTH', manual_ref='effects 5', x=411.02, y=247.61, label='LEVEL/DEPTH',
    label_gap_mm=gap(247.61, 8.6, 235.12), legend_mm=2.5, scale={'arc': True, 'ticks': 0, 'gap_mm': 1.1}, function='beat FX amount', conf=KC, **KN_E)
T('fx.level_min', 'MIN', 402.27, 258.27, 1.95, LEG); T('fx.level_max', 'MAX', 420.30, 258.27, 1.95, LEG)
add(id='fx.on_off', section=F, type='button', name='BEAT FX ON/OFF', manual_ref='effects 6', x=410.99, y=283.04, dia=18.34, hole_dia=22.39, h=2.0, shape='round',
    style='round_dome_lit', light=BLUE, face={'dia': 16.18}, label='ON/OFF', label_gap_mm=gap(283.04, 9.17, 268.29), legend_mm=2.6,
    function='beat FX on / off', shift_fn='RELEASE FX')
FRAME('fx.release_fx', 'RELEASE FX', 411.02, 297.76, 19.9, 3.29, DIM, 2.0)

# =============================== rear and front faces ===============================
rc = {'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 0.6, 'size': 0.6}}
rear_controls = [
    {'id': 'rear.master_l', 'name': 'MASTER out L (RCA, white)', 'type': 'socket', 'manual_ref': 'rear 1', 'x': 403.08, 'z': 20.5, 'dia': 11.6, 'protrude': 3.2, 'style': 'rca_white', 'label': 'MASTER',
     'note': 'x from the top drawing (rear protrusion 403.08); z from the rear render'},
    {'id': 'rear.master_r', 'name': 'MASTER out R (RCA, red)', 'type': 'socket', 'manual_ref': 'rear 1', 'x': 417.09, 'z': 20.5, 'dia': 11.6, 'protrude': 3.2, 'style': 'rca_red', 'label': 'MASTER'},
    {'id': 'rear.booth_l', 'name': 'BOOTH out L (RCA, white)', 'type': 'socket', 'manual_ref': 'rear 2', 'x': 367.32, 'z': 20.5, 'dia': 11.6, 'protrude': 3.2, 'style': 'rca_white', 'label': 'BOOTH'},
    {'id': 'rear.booth_r', 'name': 'BOOTH out R (RCA, red)', 'type': 'socket', 'manual_ref': 'rear 2', 'x': 381.33, 'z': 20.5, 'dia': 11.6, 'protrude': 3.2, 'style': 'rca_red', 'label': 'BOOTH'},
    {'id': 'rear.mic_att', 'name': 'MIC ATT. knob', 'type': 'knob', 'manual_ref': 'rear 3', 'x': 302.4, 'z': 22.0, 'dia': 6.3, 'protrude': 4.1, 'style': 'knob_pointer', 'label': 'ATT.',
     'note': 'x: top drawing 302.77, rear render 301.9; stands about 4.1 mm proud (top drawing)'},
    {'id': 'rear.mic_in', 'name': 'MIC input, 1/4" TRS jack (balanced)', 'type': 'socket', 'manual_ref': 'rear 4', 'x': 280.11, 'z': 21.3, 'dia': 10.8, 'style': 'jack_6_35 gold', 'label': 'MIC',
     'note': 'gold-ringed jack (render); "BALANCED" printed above'},
    {'id': 'rear.usb', 'name': 'USB-B port', 'type': 'socket', 'manual_ref': 'rear 5', 'x': 248.0, 'z': 19.7, 'opening': {'w': 8.5, 'hgt': 7.6}, 'w': 11.3, 'hgt': 13.0, 'style': 'usb_b',
     'label': 'laptop icon, USB'},
    {'id': 'rear.kensington', 'name': 'Kensington security slot', 'type': 'socket', 'manual_ref': 'rear 6', 'x': 210.0, 'z': 24.7, 'w': 2.7, 'hgt': 6.8, 'style': 'kensington', 'label': 'lock icon'},
]
for c in rear_controls:
    c['x_rear_view'] = round(W - c['x'], 2); c['surface'] = 'rear'; c['conf'] = rc; c['src'] = REARR
rear_prints = [
    {'kind': 'printed_text', 'text': 'MASTER', 'x': 410.1, 'z': 34.6, 'size': 2.7}, {'kind': 'printed_text', 'text': 'BOOTH', 'x': 374.3, 'z': 34.6, 'size': 2.7},
    {'kind': 'printed_text', 'text': 'R', 'x': 422.6, 'z': 29.4, 'size': 2.0}, {'kind': 'printed_text', 'text': 'L', 'x': 397.4, 'z': 29.4, 'size': 2.0},
    {'kind': 'printed_text', 'text': 'R', 'x': 386.9, 'z': 29.4, 'size': 2.0}, {'kind': 'printed_text', 'text': 'L', 'x': 361.8, 'z': 29.4, 'size': 2.0},
    {'kind': 'recess', 'rect_xz': [395.6, 13.6, 424.6, 31.0], 'r': 4.0, 'color': '#202023', 'note': 'shallow raised plate round the MASTER pair (render)'},
    {'kind': 'recess', 'rect_xz': [359.8, 13.6, 388.8, 31.0], 'r': 4.0, 'color': '#202023', 'note': 'plate round the BOOTH pair'},
    {'kind': 'recess_circle', 'x': 410.1, 'z': 27.0, 'r': 2.0, 'color': '#0c0c0d', 'note': 'screw between the MASTER jacks'},
    {'kind': 'recess_circle', 'x': 374.3, 'z': 27.0, 'r': 2.0, 'color': '#0c0c0d', 'note': 'screw between the BOOTH jacks'},
    {'kind': 'recess_circle', 'x': 440.1, 'z': 20.8, 'r': 2.4, 'color': '#0c0c0d', 'note': 'chassis screw'},
    {'kind': 'recess_circle', 'x': 225.8, 'z': 20.8, 'r': 2.4, 'color': '#0c0c0d', 'note': 'chassis screw'},
    {'kind': 'printed_text', 'text': 'MIC', 'x': 291.0, 'z': 34.6, 'size': 2.7},
    {'kind': 'printed_line', 'rect_xz': [298.0, 34.5, 315.0, 34.8]}, {'kind': 'printed_line', 'rect_xz': [266.0, 34.5, 284.0, 34.8]},
    {'kind': 'printed_text', 'text': 'ATT.', 'x': 302.4, 'z': 29.6, 'size': 2.1}, {'kind': 'printed_text', 'text': 'BALANCED', 'x': 280.1, 'z': 30.0, 'size': 2.1},
    {'kind': 'printed_text', 'text': '\u2212\u221e', 'x': 306.6, 'z': 13.0, 'size': 2.1}, {'kind': 'printed_text', 'text': '0', 'x': 297.6, 'z': 13.0, 'size': 2.1},
    {'kind': 'printed_arc', 'x': 302.4, 'z': 22.0, 'r': 4.6, 'from_deg': 140, 'to_deg': 400, 'line_mm': 0.3},
    {'kind': 'printed_icon', 'icon': 'laptop', 'x': 251.0, 'z': 30.0, 'size': 3.0}, {'kind': 'printed_text', 'text': 'USB', 'x': 245.5, 'z': 30.0, 'size': 2.7},
    {'kind': 'recess', 'rect_xz': [241.9, 12.6, 254.1, 26.9], 'r': 1.5, 'color': '#55575c', 'note': 'grey plate round the USB-B port (render)'},
    {'kind': 'printed_icon', 'icon': 'lock', 'x': 210.0, 'z': 32.0, 'size': 3.2},
    {'kind': 'brand_mark', 'rect_xz': [516.0, 16.5, 586.0, 30.5], 'note': 'software partner logo on the rear (viewer\'s left); leave blank'},
    {'kind': 'brand_mark', 'rect_xz': [65.0, 16.5, 185.0, 30.5], 'note': 'software partner logo on the rear (viewer\'s right); leave blank'},
]
for p in rear_prints:
    if 'x' in p: p['x_rear_view'] = round(W - p['x'], 2)
fc = {'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 0.6, 'size': 0.8}}
front_controls = [
    {'id': 'front.phones_635', 'name': 'PHONES output, 1/4" stereo jack', 'type': 'socket', 'manual_ref': 'front 1', 'x': 124.4, 'z': 22.9, 'dia': 10.8, 'style': 'jack_6_35 gold',
     'label': 'headphones icon', 'note': 'x: top drawing 124.44 (front protrusion), front render 124.4'},
    {'id': 'front.phones_35', 'name': 'PHONES output, 3.5 mm stereo mini jack', 'type': 'socket', 'manual_ref': 'front 1', 'x': 151.3, 'z': 23.2, 'dia': 7.4, 'protrude': 0.6,
     'style': 'jack_3_5', 'label': 'headphones icon'},
    {'id': 'front.hp_level', 'name': 'Headphones LEVEL', 'type': 'knob', 'manual_ref': 'front 2', 'x': 186.4, 'z': 22.8, 'dia': 12.8, 'skirt_dia': 16.0, 'protrude': 8.0,
     'style': 'knob_pointer', 'label': 'LEVEL', 'note': 'dia: top drawing 12.81 mm (protrusion), front render 16.0 mm (with the skirt); protrudes about 8 mm (drawing silhouette)'},
    {'id': 'front.hp_mix', 'name': 'Headphones MIX (cue / master)', 'type': 'knob', 'manual_ref': 'front 3', 'x': 212.4, 'z': 22.8, 'dia': 12.8, 'skirt_dia': 16.0, 'protrude': 8.0,
     'style': 'knob_pointer', 'label': 'MIX'},
    {'id': 'front.mic_level', 'name': 'MIC LEVEL', 'type': 'knob', 'manual_ref': 'front 4', 'x': 245.4, 'z': 22.8, 'dia': 12.8, 'skirt_dia': 16.0, 'protrude': 8.0,
     'style': 'knob_pointer', 'label': 'LEVEL'},
]
for c in front_controls:
    c['surface'] = 'front'; c['conf'] = fc; c['src'] = FRONTR
front_prints = [
    {'kind': 'printed_text', 'text': 'HEADPHONES', 'x': 170.5, 'z': 43.6, 'size': 2.8},
    {'kind': 'printed_line', 'rect_xz': [118.7, 43.45, 155.8, 43.75]}, {'kind': 'printed_line', 'rect_xz': [184.6, 43.45, 220.0, 43.75]},
    {'kind': 'printed_text', 'text': 'MIC', 'x': 244.3, 'z': 43.6, 'size': 2.8},
    {'kind': 'printed_line', 'rect_xz': [230.2, 43.45, 239.6, 43.75]}, {'kind': 'printed_line', 'rect_xz': [249.0, 43.45, 257.2, 43.75]},
    {'kind': 'printed_icon', 'icon': 'headphones', 'x': 139.0, 'z': 34.9, 'size': 3.4},
    {'kind': 'printed_line', 'rect_xz': [131.6, 22.75, 145.5, 23.05], 'note': 'rule joining the two headphone jacks'},
    {'kind': 'printed_text', 'text': 'LEVEL', 'x': 186.4, 'z': 36.0, 'size': 2.4}, {'kind': 'printed_text', 'text': 'MIX', 'x': 212.4, 'z': 36.0, 'size': 2.4},
    {'kind': 'printed_text', 'text': 'LEVEL', 'x': 245.4, 'z': 36.0, 'size': 2.4},
    {'kind': 'printed_text', 'text': '\u2212\u221e', 'x': 177.9, 'z': 14.1, 'size': 2.1}, {'kind': 'printed_text', 'text': '0', 'x': 193.7, 'z': 14.1, 'size': 2.1},
    {'kind': 'printed_text', 'text': 'CUE', 'x': 203.2, 'z': 14.1, 'size': 2.0}, {'kind': 'printed_text', 'text': 'MASTER', 'x': 224.6, 'z': 14.1, 'size': 2.0},
    {'kind': 'printed_text', 'text': '\u2212\u221e', 'x': 235.8, 'z': 14.1, 'size': 2.1}, {'kind': 'printed_text', 'text': '0', 'x': 252.7, 'z': 14.1, 'size': 2.1},
    {'kind': 'brand_mark', 'rect_xz': [40.0, 13.0, 110.0, 30.0], 'note': 'software partner logo on the front (left); leave blank'},
    {'kind': 'brand_mark', 'rect_xz': [470.0, 13.0, 615.0, 30.0], 'note': 'software partner logo on the front (right); leave blank'},
]
for xk in (186.4, 212.4, 245.4):
    front_prints.append({'kind': 'printed_dots', 'x': xk, 'z': 22.8, 'r': 10.2, 'count': 11, 'from_deg': 135, 'to_deg': 405, 'dot_mm': 0.75,
                         'note': 'scale dots round the front knob (render), 7 o\'clock to 5 o\'clock'})
end_prints = lambda: []
P(id='deck_left.edge_logo', kind='brand_mark', rect=[4.0, 195.0, 16.0, 275.0], c='photo', src=REAL,
  note='maker logo printed along the left edge beside the jog (real photo bonedo_07; not on the maker top render); leave blank')
P(id='deck_right.edge_logo', kind='brand_mark', rect=[660.0, 195.0, 672.0, 275.0], c='photo', src=PO + 'pioneerdj_news_2B429AE4-FBB0-4DF5-9C11-2ADA29973EA4.png',
  note='maker logo along the right edge beside the jog (maker 3/4 render); leave blank')


# =============================== assemble ===============================
def main(sources_path, out):
    sources = json.load(open(sources_path))
    keep = ('file', 'url', 'page_url', 'kind', 'view', 'source_type', 'owner', 'pixels', 'notes')
    ref_files = [{k: s.get(k) for k in keep} for s in sources if s.get('file')]
    ref_links = [{k: s.get(k) for k in ('url', 'page_url', 'kind', 'owner', 'notes')} for s in sources if not s.get('file')]
    GTP = PAGES + 'pioneerdj_ddj-flx6-gt_product.txt'; WP = PAGES + 'pioneerdj_ddj-flx6-w_product.txt'
    d = {
        'schema_version': '1.1', 'id': 'ddj-flx6', 'generated': datetime.date.today().isoformat(),
        'identity': {
            'brand': 'Pioneer DJ', 'model': 'DDJ-FLX6', 'maker': 'Pioneer DJ (AlphaTheta Corporation, Japan)', 'category': 'controller', 'decks': 4, 'mixer_channels': 4,
            'year_released': V(2020, 'pub', PAGES + 'pioneerdj_news_2020_ddj-flx6.txt', 'maker news item dated 17 November 2020; the batch list says 2021 (first full sales year)'),
            'item_no': None, 'library_id': 'pioneer-dj-ddj-flx6', 'status': 'discontinued (replaced by the DDJ-FLX6-GT)',
            'naming': 'Show as "in the style of a 4-channel DJ controller"; never as the maker\'s or as affiliated.',
            'colours': [V('dark grey, matte ("high-quality dark-gray matte finish")', 'pub', PROD)],
            'variants': [
                {'model': 'DDJ-FLX6-GT', 'relation': 'successor on the same chassis',
                 'same': V('"The layout of the controls on the DDJ-FLX6-GT is the same as its predecessor"', 'pub', GTP),
                 'differs': [V('jog wheels in a graphite colour with a metallic texture on top and a rubberised coating on the outer ring', 'pub', GTP),
                             V('"a new matt grey body"', 'pub', GTP), V('adds VirtualDJ support (licence sold separately)', 'pub', GTP)],
                 'size_mm': V([676, 345.7, 68.7], 'pub', GTP, 'W x D x H, 3.8 kg / 8.38 lbs, the same as the DDJ-FLX6'),
                 'note': 'the quick start guide used for measuring (DRH1607A) is the GT\'s; its top drawing was checked against the DDJ-FLX6 maker top render (every control within 0.5 mm)'},
                {'model': 'DDJ-FLX6-W', 'relation': 'white version',
                 'differs': [V('white body ("distinctive white controller", "unmistakable white body")', 'pub', WP)],
                 'size_mm': V([676, 345.7, 68.7], 'pub', WP, '3.8 kg / 8.38 lbs'),
                 'note': 'the saved W page repeats the GT layout sentence; the white unit was not measured separately'}],
            'sibling': 'DDJ-FLX6-GT (successor, same layout), DDJ-FLX6-W (white); the DDJ-FLX10 and DDJ-FLX4 are the larger and smaller relatives'},
        'coordinate_system': {
            'units': 'mm', 'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ',
            'front_panel': 'x as on top, z up from the desk', 'rear_panel': 'x in the unit frame (mirrored in a rear view); x_rear_view from the viewer\'s left; z up from the desk',
            'left_panel': 'plain end face', 'right_panel': 'plain end face',
            'heights': f'h is height above the top face; the top face is {TOPZ} mm above the desk',
            'note': 'I/O sits on the rear face (RCA master and booth, mic, ATT., USB-B, Kensington) and the front face (two headphone jacks, three knobs). The ends are plain.'},
        'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party', 'drw': 'measured on the maker\'s to-scale vector drawing (quick start DRH1607A p.3), scaled by the published width 676 mm',
                            'photo': 'measured on a maker orthographic render scaled by the published width (4.4379 px/mm)', 'est': 'estimate', 'mem': 'model memory, not checked'},
        'body': {
            'published': {
                'width_mm': V(676.0, 'pub', SPEC), 'depth_mm': V(345.7, 'pub', SPEC, 'max. dimensions: includes the rear sockets and the front knobs'),
                'height_mm': V(68.7, 'pub', SPEC, 'max. dimensions: to the knob tops'), 'weight_kg': V(3.8, 'pub', SPEC, 'manual 3.8 kg (8.4 lbs); product page 3.8 kg / 8.38 lbs'),
                'conflicts': [
                    'Size: 676.0 x 345.7 x 68.7 mm (manual p.116, product page); bonedo "68 x 35 x 6,9 cm und 3,8 kg"; Recordcase "676 x 346 x 69 mm".',
                    'Weight: 3.8 kg / 8.4 lbs (manual), 3.8 kg / 8.38 lbs (product page), 3.8 kg (bonedo, Product London).',
                    'Year: maker news item 17 November 2020; the batch list gives 2021.',
                    'Front knobs: 12.81 mm wide in the top drawing (protrusion), 16.0 mm on the front render (with the skirt).']},
            'measured': {
                'top_face_width_mm': V(676.0, 'pub', TOPD, 'the drawing is scaled so the body is the published width'),
                'top_face_depth_mm': V(D, 'drw', TOPD, 'body outline 224.427 pt x 1.484562 mm/pt'),
                'overall_depth_with_parts_mm': V(345.53, 'drw', TOPD, 'rear jacks reach 4.35 mm behind and the front knobs 8.0 mm in front of the body'),
                'top_face_above_desk_mm': V(TOPZ, 'photo', FRONTR, 'front and rear renders scaled by the width: 49.5 to 49.7 mm, flat'),
                'tallest_part_above_top_mm': V(18.7, 'photo', FRONTR, 'knob pointer ridge (68.4 mm above the desk)'),
                'overall_height_mm': V(68.4, 'photo', FRONTR, 'against 68.7 published'),
                'base_chamfer_mm': {
                    'profile_z_inset_xy': [[20.4, 0.0, 0.0], [20.2, 8.0, 0.0], [10.2, 22.9, 0.0], [2.4, 34.5, 7.8]], 'c': 'photo',
                    'front_rear_wall_bottom_z': 10.2, 'end_wall_bottom_z': 20.4,
                    'note': 'z above the desk, inset from the end faces (x) and from the front / rear faces (y). Ends: vertical to 20.4 mm, a short flat underside 8 mm in, then a 34 degree chamfer to the base at 34.5 mm in. Front / rear: vertical to 10.2 mm, then a dark sloped band to the base (inset 7.8 mm est, like the DDJ-FLX10). Read from the silhouettes of the front and rear renders; no side view exists.'},
                'scale_checks': [
                    'Top drawing scaled by width 676 mm: jog outer 206.65 mm (maker: "same size as the CDJ-3000", no figure; bonedo and DJGear2K: 206 mm, +0.3 %); drawn circles round to 0.07 % (jog 206.65 x 206.51).',
                    'Top drawing: depth with the rear jacks and the front knobs 345.53 mm against the published 345.7 mm (-0.05 %).',
                    'Maker top render (3300 x 1833, body 3000 px = 676 mm, 4.4379 px/mm): top face 333.94 mm deep against the drawing\'s 333.18 mm (+0.23 %); controls fall within 0.5 mm of the drawing (verification/).',
                    'Front and rear renders (same scale): top face 49.5 to 49.7 mm; knob tops 68.2 to 68.5 mm against the published 68.7 mm (-0.4 %).',
                    'Right deck: the drawing repeats the left deck at +426.70 to +426.80 mm (IN, jog, CUE, merge FX, tempo, pads), so the right deck uses one offset, +426.77 mm.',
                    'Rear sockets: x from the top drawing\'s rear protrusions agree with the rear render to 0.1 mm (MASTER 403.08 / 417.09 vs 403.0 / 417.0; BOOTH 367.32 / 381.33 vs 367.3 / 381.3; MIC 280.11 vs 280.1).']},
            'silhouette_top': {'shape': 'rounded rectangle', 'corner_radius_mm': V(4.3, 'photo', TOPR), 'outline_mm': [[0, 0], [W, 0], [W, D], [0, D]],
                               'extras': 'no handles or cheeks; the rear jacks stand up to 4.35 mm behind the body and the front knobs about 8 mm in front.'},
            'modules': [
                {'id': 'deck_left', 'rect': [0, 0, 241.48, D], 'color': '#2d2d32', 'note': 'matte dark grey deck plate (render: lighter toward the rear)'},
                {'id': 'mixer', 'rect': [246.06, 0, 391.7, D], 'color': '#1b1b1e', 'note': 'mixer plate, darker'},
                {'id': 'fx_column', 'rect': [391.7, 1.4, 430.66, 332.02], 'color': '#121213', 'note': 'glossy black master / beat FX column with a light edge'},
                {'id': 'deck_right', 'rect': [430.66, 0, W, D], 'color': '#2d2d32', 'note': 'the right deck is the left deck moved +426.77 mm, not mirrored'}],
            'seams': [{'x': 243.77, 'y0': 3.14, 'y1': 331.96, 'width_mm': 4.58, 'c': 'drw', 'note': 'gap between the left deck and the mixer (4.58 mm, dark)'}],
            'end_caps': None,
            'front_fascia': {'print': 'HEADPHONES and MIC headings with rules, a headphones icon, knob scales; software partner logos left and right (blank)',
                             'controls': [c['id'] for c in front_controls]},
            'feet': {'count': V(3, 'photo', FRONTR, 'front and rear renders show two 40 mm feet near the ends (x 44.5-84.5 and 591.5-631.5) and a centre support (x 318-358); no underside view'),
                     'shape': 'rubber strips (est)', 'size_mm': V([40.0, 20.0], 'est', FRONTR, 'width from the renders; depth estimated (DDJ-FLX10 uses 41 x 21 mm)'),
                     'height_mm': V(2.4, 'photo', FRONTR),
                     'centres_mm': [{'x': 64.5, 'y': 40.0}, {'x': 611.5, 'y': 40.0}, {'x': 64.5, 'y': 293.0}, {'x': 611.5, 'y': 293.0}, {'x': 338.0, 'y': 166.6}],
                     'conf': {'pos': 'est', 'tol_mm': {'pos': 20.0}}, 'src': FRONTR, 'note': 'x from the renders; y estimated (front and rear pairs assumed); centre support drawn at mid depth'},
            'underside': {'screws': None, 'label': None, 'finish': 'not seen: no underside photo was found (raw/NOT-FOUND.md)'},
            'side_insets': [],
            'top_plate_finish': 'matte dark grey deck plates, darker mixer plate, glossy black FX column and merge FX pods; legends white and grey, a few filled grey boxes with dark text, red lit numerals',
            'engine': {'body_color': '#2e2e33', 'face_color': '#333338', 'top_color': '#2d2d32', 'legend_color': LEG, 'legend_dim_color': DIM,
                       'top_roughness': 0.8, 'body_roughness': 0.75, 'skip_face_prints': True, 'base_band_color': '#09090a',
                       'note': 'engine hints only. skip_face_prints: model/extra.js draws the front and rear legends itself (dots, arcs, icons) and builds the chamfered base.'}},
        'materials': [
            {'part': 'housing (shell and top plates)', 'material': V('plastic', '3p', PAGES + 'review_crossfader_ddj-flx6.txt', 'Crossfader: the build "feels cheap" / plastic'), 'finish': 'matte dark grey ("dark-gray matte finish", product page)',
             'color': '#2d2d32', 'color_src': 'maker top render (deck #36363b to #414146, mixer #2a2a2d) and real photo ' + REAL + '; set so our render matches the maker render under the viewer lights'},
            {'part': 'jog platter', 'material': V('plastic, touch-sensing top', 'pub', MAN + '#page=20'), 'finish': 'glossy black with a thin light bevel ring', 'color': '#121214'},
            {'part': 'jog centre', 'material': V('on-jog display under a clear cover', 'pub', PROD), 'finish': 'grey radial ticks, dashed rings and a red marker (idle graphic, render)', 'color': '#1a1a1c'},
            {'part': 'jog rim', 'material': V('plastic', 'est', None), 'finish': 'black cone with 24 recessed finger pockets', 'color': '#141416'},
            {'part': 'knobs', 'material': V('plastic', 'est', None), 'finish': 'black, ribbed, white pointer', 'color': '#141416'},
            {'part': 'performance pads', 'material': V('rubber', 'est', None), 'finish': 'dark top, blue lit edge (render); grey when unlit (real photo)', 'color': '#0f0f10'},
            {'part': 'CUE / PLAY keys', 'material': V('plastic', 'est', None), 'finish': 'dark face, spun metal-look ring; amber CUE and green play legends', 'color': '#1c1c1c'},
            {'part': 'fader caps', 'material': V('plastic', 'est', None), 'finish': 'black with a silver-grey top band and white index line', 'color': '#1b1b1d'},
            {'part': 'FX column and merge FX pods', 'material': V('glossy plastic', 'photo', TOPR), 'finish': 'glossy black with a light edge', 'color': '#1d1d1f'}],
        'specs': {
            'release': V('announced 17 November 2020', 'pub', PAGES + 'pioneerdj_news_2020_ddj-flx6.txt'),
            'software': [V('rekordbox (hardware unlock) and Serato DJ Pro (unlocked)', 'pub', PAGES + 'pioneerdj_news_2020_ddj-flx6.txt'),
                         V('TRAKTOR PRO 3 by mapping; VirtualDJ', '3p', PAGES + 'virtualdj_manual_index.txt')],
            'decks': 4, 'channels': 4,
            'pads': V('16 rubber pads (8 per deck); modes HOT CUE, PAD FX, BEAT JUMP, SAMPLER; with SHIFT: KEYBOARD, KEY SHIFT, BEAT LOOP, SAMPLE SCRATCH', 'pub', MAN + '#page=17'),
            'jog': {'touch': V('touch-sensitive top', 'pub', MAN + '#page=20'), 'display': V('On Jog Display', 'pub', PROD),
                    'size': V('same size as the CDJ-3000 jog (no figure given)', 'pub', PROD),
                    'diameter_mm': [V(206, '3p', 'raw/pages/review_bonedo_ddj-flx6.txt', 'bonedo: "Handräder mit 206 mm Durchmesser"; DJGear2K (raw/pages/review_djgear2k_ddj-flx6.txt) also says 206 mm'), V(206.65, 'drw', TOPD, 'outer, at the panel'), V(166.17, 'drw', TOPD, 'platter top'), V(80.2, 'drw', TOPD, 'centre display disc')],
                    'jog_cutter': V('JOG CUTTER with 6 sections', 'pub', PROD)},
            'faders': {'channel_mm': V(None, 'pub', None, 'not published; slot 45.74 mm, printed scale 38.98 mm on the drawing'),
                       'crossfader_mm': V(None, 'pub', None, 'not published; slot 46.48 mm'), 'tempo_mm': V(None, 'pub', None, 'not published; slot 66.66 mm, printed scale 59.98 mm')},
            'fx': V('MERGE FX per deck (build FX, build sample, release FX, drop sample; 41 effect types, over 9,000 patterns), BEAT FX, FILTER per channel, PAD FX', 'pub', PROD),
            'mic': V('1/4" TRS balanced mic input on the rear with ATT.; MIC LEVEL on the front', 'pub', MAN + '#page=25'),
            'audio': {'sampling_rate': V('44.1 kHz', 'pub', SPEC), 'converters': V('24 bit', 'pub', SPEC), 'frequency_response': V('20 Hz - 20 kHz', 'pub', SPEC),
                      'snr_db': V(104, 'pub', SPEC), 'thd': V('0.004 %', 'pub', SPEC), 'mic_input_impedance': V('3 kohm', 'pub', SPEC),
                      'master_output_impedance': V('1 kohm or less (MASTER, BOOTH)', 'pub', SPEC), 'headphones_output_impedance': V('10 ohm or less', 'pub', SPEC),
                      'rated_output': V('2.1 Vrms / 10 kohm', 'pub', SPEC)},
            'power': {'bus_power': V('DC 5 V, 500 mA (USB bus power)', 'pub', SPEC)},
            'midi': V('MIDI message list published by the maker', 'pub', 'raw/manuals/DDJ-FLX6_MIDI_message_List_E1.pdf'),
            'firmware': V('GT firmware change history up to Ver. 1.12 saved', 'pub', 'raw/manuals/DDJ-FLX6-GT-Firmware-Change-History-Ver112-en.pdf'),
            'price': [V('$599 / 599 EUR / 530 GBP RRP', '3p', PAGES + 'review_crossfader_ddj-flx6.txt'), V('$599', '3p', PAGES + 'news_engadget_ddj-flx6.txt')]},
        'io': [
            {'panel': 'rear', 'id': 'rear.master_l / rear.master_r', 'type': 'RCA pair', 'role': 'MASTER out', 'count': 1},
            {'panel': 'rear', 'id': 'rear.booth_l / rear.booth_r', 'type': 'RCA pair', 'role': 'BOOTH out', 'count': 1},
            {'panel': 'rear', 'id': 'rear.mic_in', 'type': '1/4" TRS jack', 'role': 'MIC in (balanced), with ATT. knob', 'count': 1},
            {'panel': 'rear', 'id': 'rear.usb', 'type': 'USB-B', 'role': 'computer (audio, MIDI and bus power)', 'count': 1},
            {'panel': 'rear', 'id': 'rear.kensington', 'type': 'security slot', 'role': 'Kensington lock', 'count': 1},
            {'panel': 'front', 'id': 'front.phones_635', 'type': '1/4" stereo jack', 'role': 'headphones', 'count': 1},
            {'panel': 'front', 'id': 'front.phones_35', 'type': '3.5 mm stereo mini jack', 'role': 'headphones', 'count': 1}],
        'top_panel': {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': prints,
                      'print_source': 'every legend, frame, box, rule and scale is redrawn from the positions measured on the quick start drawing (tools/build_dossier.py); brand_mark zones stay blank'},
        'left_panel': {'size_mm': [D, TOPZ], 'controls': [], 'prints': end_prints(), 'note': 'plain end (no I/O); no straight end view exists, the real 3/4 photo shows no print'},
        'right_panel': {'size_mm': [D, TOPZ], 'controls': [], 'prints': end_prints(), 'note': 'plain end (no I/O)'},
        'front_panel': {'controls': front_controls, 'prints': front_prints},
        'rear_panel': {'controls': rear_controls, 'prints': rear_prints},
        'internals': {
            'known': ['USB audio interface: 24 bit / 44.1 kHz; outputs MASTER, BOOTH and headphones; MIC input (manual p.116).',
                      'USB bus powered from the computer (DC 5 V, 500 mA); no power adapter socket (manual).',
                      'Jog wheels with a touch-sensing top and an on-jog display (manual, product page).'],
            'not_known': ['board layout and chip set', 'fader and pot part numbers', 'jog sensor and display design', 'screw count and underside layout'],
            'note': 'No teardown, service manual, schematic or FCC photos were found (raw/NOT-FOUND.md); the service-part listings were removed in Step 0 (fetched past a block).'},
        'models_3d': {'exact': None, 'nearest': [], 'searched': ['Sketchfab (no free downloadable model used)', 'GrabCAD', 'Thingiverse', 'Printables'],
                      'note': 'nothing downloaded or traced; the model is procedural from this dossier'},
        'reference_files': ref_files, 'reference_links': ref_links,
        'gaps': [
            'No underside photo or side (end) view: feet y positions, screws and label unknown; the end chamfer is read from the front / rear render silhouettes.',
            'Fader lengths and travel are not published (only slot and scale lengths from the drawing).',
            'The maker gives no jog diameter (only "same size as the CDJ-3000"); two reviews (bonedo, DJGear2K) say 206 mm; the drawing gives 206.65 mm.',
            'Pad, key and indicator lit colours follow the maker render; the real unit shows them unlit grey in daylight photos.',
            'Channel fader, tempo and crossfader cap heights are hidden behind the knobs in the front / rear renders (estimated).',
            'The jog centre display shows our own idle graphic; real screen content varies.',
            'No teardown, schematic, service manual or FCC photos: internals are functions only.']}
    for c in controls + rear_controls + front_controls:
        for k in [k for k, v in c.items() if v is None]: del c[k]
    json.dump(d, open(f'{out}/dossier.json', 'w'), indent=1, ensure_ascii=False)
    from collections import Counter
    print('top', len(controls), Counter(c['section'] for c in controls), 'prints', len(prints), 'rear', len(rear_controls), 'front', len(front_controls),
          'refs', len(ref_files), len(ref_links))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
