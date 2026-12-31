"""Build the ddj-400 dossier.json from values measured on the maker's to-scale vector drawings in the English
operating instructions DRI1551B (top panel p.5, rear and front elevations p.10), cross-checked on the maker's
orthographic renders (top 3117 x 1794, front and rear 3000 x 366) and real photos.

Started from the parent dossier's builder (ddj-flx4/tools/build_dossier.py, copied, not imported) and rewritten with
this unit's own measurements. Values not confirmed on this unit's sources keep tag est with src "parent ddj-flx4, not confirmed".

usage: python3 -I tools/build_dossier.py raw/sources.json .        (run from the device folder)

Scales: top drawing p.5, body outline 306.143 pt = published width 482 mm (1.5744276 mm/pt); the drawing is a 1:1
CAD export (holes and caps land on round 0.1 mm values). Rear / front elevations p.10, body 453.544 pt = 482 mm
(1.062744 mm/pt). Measuring scripts: tools/measure/*.py (shapes.py, list.py, words.py, elev.py, elev_mask.py).
"""
import json, sys, datetime, math

MAN = 'raw/manuals/DDJ-400_DRI1551B_manual_EN.pdf'
TOPD = MAN + '#page=5'
ELEV = MAN + '#page=10'           # rear (top half) and front (bottom half) elevations
REAR = ELEV
FRONT = ELEV
PAGES = 'raw/pages/'
SPEC_B = PAGES + 'wayback_pioneerdj_ddj-400_black_specs.txt'
SPEC_S = PAGES + 'wayback_pioneerdj_ddj-400_silver_specs.txt'
PROD = PAGES + 'pioneerdj_product_ddj-400_current.txt'
NEWS = PAGES + 'pioneerdj_news_2018_en.txt'
MAIN = 'raw/photos-official/pioneerdj-wayback_ddj-400_ddj-400-main.png'
FRONT_R = 'raw/photos-official/pioneerdj_news2018_B6214D9E-8FF0-4349-B344-8D815EFB7B8A.png'   # front render (sources.json says "rear": swapped)
REAR_R = 'raw/photos-official/pioneerdj_news2018_C31BFDFC-46F2-44E6-9E0F-A9D001D77940.png'    # rear render (sources.json says "front": swapped)
REAL = 'raw/photos-other/bonedo_01_Teaser.jpg'
PARENT = 'parent ddj-flx4, not confirmed'

W, D = 482.0, 267.0      # top face (plan silhouette); 272.2 mm with the rear jacks and the MIC LEVEL knob
DX = 315.0               # right deck = left deck moved right (140 matching shapes on the drawing, all at +315.00)
TOPZ = 39.85             # top face above the desk (maker front and rear renders; the drawing leaves out the feet)
FOOT = 1.85              # drawing z + FOOT = height above the desk (the elevations start at the underside, no feet)

LEG = '#e6e7e9'    # main legends (white)
DIM = '#b4b6b9'    # scale text, frames
LINE = '#d6d7d9'   # fader / tempo scale lines
RULE = '#8e9094'   # thin light-grey printed rules and brackets on the mixer
AMBER = '#ffb347'  # IN / OUT keys, RELOOP ring (render #ffc864)
RED = '#ff3434'    # BEAT SYNC face, pad edges, pad-mode keys (render pad edge #d84545)
CUEC = '#ffae1a'   # CUE legend and mixer CUE keys (orange)
GREEN = '#c6f03a'  # PLAY legend
BLUE = '#2ab8ff'   # BEAT FX ON/OFF (render #16e2ff)


def V(v, c, src=None, note=None):
    d = {'v': v, 'c': c, 'src': src}
    if note: d['note'] = note
    return d


def conf(pos='drw', size='drw', h='drw', tp=0.2, ts=0.2, th=0.4):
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


def T(pid, text, x, y, size=2.5, color=LEG, w=None):
    """centred printed text; size = cap height measured on the drawing"""
    w = w or max(len(text) * size * 0.72, size * 1.3)
    return P(id=pid, kind='printed_text', rect=[round(x - w / 2, 2), round(y - size / 2, 2), round(x + w / 2, 2), round(y + size / 2, 2)],
             text=text, text_size=size, color=color)


def FRAME(pid, text, x, y, w, d, color=DIM, size=1.95, tcolor=None):
    """outlined box with a legend inside (the drawing's white-on-dark boxes are frames on the unit, see the maker render)"""
    P(id=pid + '_frame', kind='printed_frame', rect=[round(x - w / 2, 2), round(y - d / 2, 2), round(x + w / 2, 2), round(y + d / 2, 2)], color=color, r=0.3, line_mm=0.3)
    if text: T(pid + '_text', text, x, y + 0.05, size, tcolor or color, w - 1.0)


def BOX(pid, text, x, y, w, d, size=1.95):
    """filled light box with dark text (IN ADJUST, OUT ADJUST, LOOP on the maker render)"""
    P(id=pid, kind='printed_box', rect=[round(x - w / 2, 2), round(y - d / 2, 2), round(x + w / 2, 2), round(y + d / 2, 2)], color='#c9cacc', r=0.3,
      text=text, text_color='#151517', text_size=size)


def LINES(pid, x0, x1, ys, lw, color=LINE):
    P(id=pid, kind='printed_lines', x=[x0, x1], y=[0, 0], y_list=[round(v, 2) for v in ys], line_mm=lw, color=color,
      note='horizontal rules from x0 to x1 (y [0,0] keeps the engine from drawing end posts)')


def LINE_(pid, x0, y0, x1, y1, color=RULE, note=None):
    p = P(id=pid, kind='printed_line', rect=[round(x0, 2), round(y0, 2), round(x1, 2), round(y1, 2)], color=color)
    if note: p['note'] = note
    return p


def DOT(pid, x, y, d=1.0, color=DIM):
    return P(id=pid, kind='printed_box', rect=[round(x - d / 2, 2), round(y - d / 2, 2), round(x + d / 2, 2), round(y + d / 2, 2)], r=round(d / 2, 2), color=color)


def KSCALE(pid, cx, cy, r=9.75, angles=(150, 180, 210, 240, 300, 330, 0, 30), d=1.0, centre_line=False, end_ticks=(), color=DIM):
    """knob scale as printed on the unit: dots every 30 deg on radius r (angles clockwise from +x, y down);
    optional centre line at 12 o'clock and short end ticks. Positions read off the drawing p.5."""
    for a in angles:
        DOT(f'{pid}_dot{a}', cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)), d, color)
    if centre_line:
        LINE_(f'{pid}_centre', cx - 0.26, cy - 10.47, cx + 0.26, cy - 7.75, color, 'centre mark at 12 o\'clock (0.52 x 5.49 mm on the drawing, inner part under the knob skirt)')
    for a in end_ticks:
        rm = (r + 7.7) / 2 + 0.2; L = r - 7.7 + 0.8
        P(id=f'{pid}_end{a}', kind='printed_line', rect=[round(cx + rm * math.cos(math.radians(a)) - L / 2, 2), round(cy + rm * math.sin(math.radians(a)) - 0.3, 2),
                                                        round(cx + rm * math.cos(math.radians(a)) + L / 2, 2), round(cy + rm * math.sin(math.radians(a)) + 0.3, 2)],
          rot_deg=a, color=color, note='short radial end mark')


# =============================== decks ===============================
DECK_SRC_NOTE = 'right deck: the left deck values moved +%.2f mm' % DX
for side, dx, n in (('deck_left', 0.0, 1), ('deck_right', DX, 2)):
    X = lambda x: round(x + dx, 2)
    tagR = None if n == 1 else DECK_SRC_NOTE
    # --- loop row (y 27.20) ---
    for cid, nm, x, ref, lab, ly, fn, sub in (
            ('loop_in', 'IN/4BEAT', 22.70, '6', '\u25aa IN / \u2014 4BEAT', 15.30, 'press: set the loop in point; during a loop: adjust the in point with the jog; hold 1 s: 4-beat auto loop', 'IN ADJUST'),
            ('loop_out', 'OUT', 48.20, '5', 'OUT', 15.30, 'press: set the loop out point and start the loop; during a loop: adjust the out point with the jog', 'OUT ADJUST')):
        add(id=f'{side}.{cid}', section=side, type='button', name=nm, manual_ref='deck ' + ref, x=X(x), y=27.20, dia=13.40, hole_dia=16.60, h=2.0,
            face={'dia': 11.76}, shape='round', style='round_dome_lit', light=AMBER, label=lab, label_gap_mm=gap(27.20, 6.70, ly), legend_mm=2.5,
            function=fn, loop_fn=sub, note=tagR, conf=conf(h='drw', th=0.2))
        BOX(f'{side}.{cid}_adjust', sub, X(x - 0.09 if cid == 'loop_in' else x - 0.11), 39.96, 15.34 if cid == 'loop_in' else 18.47, 2.96)
        P(id=f'{side}.{cid}_bezel', kind='printed_arc', centre=[X(x), 27.20], r=8.0, from_deg=0, to_deg=360, color='#a3a5a9', line_mm=0.7,
          note='chrome bezel ring round the key (16.6 mm on the drawing)')
    add(id=f'{side}.reloop_exit', section=side, type='button', name='RELOOP/EXIT', manual_ref='deck 4', x=X(73.70), y=27.20, dia=9.20, hole_dia=12.00, h=1.5,
        shape='round', style='round_ring unlit', light=AMBER, label='RELOOP/EXIT', label_gap_mm=gap(27.20, 4.60, 17.06), legend_mm=2.5,
        cap_face={'dia': 9.0, 'bg': '#141416', 'icon': 'ring_dot', 'icon_color': AMBER, 'ring_dia': 6.5, 'dot_dia': 2.6,
                  'note': 'black cap with a lit ring and centre dot (maker render); drawn by model/extra.js'},
        function='return to the loop in point and loop again; during a loop: exit the loop', shift_fn='ACTIVE LOOP (loop saved in the track on/off)', note=tagR,
        conf=conf(h='drw', th=0.2))
    P(id=f'{side}.reloop_bezel', kind='printed_arc', centre=[X(73.70), 27.20], r=5.7, from_deg=0, to_deg=360, color='#a3a5a9', line_mm=0.6)
    FRAME(f'{side}.active_loop', 'ACTIVE LOOP', X(73.70), 37.85, 18.78, 2.96)
    for cid, nm, x, icon, ref, fn, sh in (('cue_loop_call_back', 'CUE/LOOP CALL \u25c4', 99.20, 'arrow_left', '3', 'call the previous memory cue / loop; during a loop: halve the loop (1/2X)', 'DELETE (delete the called cue / loop)'),
                                           ('cue_loop_call_fwd', 'CUE/LOOP CALL \u25ba', 120.20, 'arrow_right', '2', 'call the next memory cue / loop; during a loop: double the loop (2X)', 'MEMORY (save the cue / loop)')):
        add(id=f'{side}.{cid}', section=side, type='button', name=nm, manual_ref='deck ' + ref, x=X(x), y=27.20, dia=7.50, hole_dia=9.20, h=1.5,
            shape='round', style='round_icon', light='#e8e8ea', cap_icon=icon, function=fn, shift_fn=sh, note=tagR, conf=conf(h='drw', th=0.2))
        P(id=f'{side}.{cid}_bezel', kind='printed_arc', centre=[X(x), 27.20], r=4.45, from_deg=0, to_deg=360, color='#a3a5a9', line_mm=0.5)
    FRAME(f'{side}.delete', 'DELETE', X(99.21), 37.85, 13.78, 2.96)
    FRAME(f'{side}.memory', 'MEMORY', X(120.21), 37.85, 13.78, 2.96)
    add(id=f'{side}.beat_sync', section=side, type='button', name='BEAT SYNC', manual_ref='deck 1', x=X(144.30), y=27.20, dia=11.40, hole_dia=14.40, h=1.5,
        shape='round', style='round_lit_face', light=RED, label='\u2014 MASTER', label_gap_mm=gap(27.20, 5.70, 17.01), legend_mm=2.5, face={'dia': 8.40},
        cap_face={'dia': 9.2, 'bg': '#e82020', 'text': 'BEAT\nSYNC', 'text_color': '#ffe3e3', 'text_mm': 1.45, 'lit': True,
                  'note': 'red lit face with light legend (maker render); drawn by model/extra.js'},
        function='sync tempo and beat grid to the master deck; hold 1 s: make this deck the sync master', shift_fn='TEMPO RANGE (+-6 / 10 / 16 % / WIDE)', note=tagR,
        conf=conf(h='drw', th=0.2))
    P(id=f'{side}.beat_sync_bezel', kind='printed_arc', centre=[X(144.30), 27.20], r=6.6, from_deg=0, to_deg=360, color='#a3a5a9', line_mm=0.9)
    FRAME(f'{side}.tempo_range', 'TEMPO RANGE', X(144.30), 37.85, 21.37, 2.96)
    T(f'{side}.cue_loop', 'CUE/LOOP', X(109.70), 17.01, 2.5)
    T(f'{side}.call', 'CALL', X(109.70), 24.30, 2.5)
    T(f'{side}.loop_word', 'LOOP', X(62.34), 24.36, 2.5)
    T(f'{side}.half_x', '1/2X \u2014', X(100.27), 34.10, 2.0)
    T(f'{side}.two_x', '\u2014 2X', X(120.20), 34.14, 2.0)
    BOX(f'{side}.loop_box', 'LOOP', X(109.70), 34.10, 9.40, 2.96)
    LINE_(f'{side}.rule_in_out', X(35.34 - 2.64), 26.95, X(35.34 + 2.64), 27.45, RULE, 'rule between IN and OUT')
    LINE_(f'{side}.rule_loop', X(56.2), 26.95, X(66.4), 27.45, RULE, 'rule from OUT to the LOOP word')
    LINE_(f'{side}.rule_call', X(104.9), 26.95, X(114.5), 27.45, RULE, 'rule between the CALL keys')
    # --- jog ---
    add(id=f'{side}.jog', section=side, type='jog_wheel', name='Jog wheel (touch top, outer ring)', manual_ref='deck 7', x=X(83.50), y=112.00,
        style='jog_compact_scalloped', dia=132.0, top_dia=117.07, recess_dia=142.0, h=14.6, hub_dia=52.25, hub_color='#050506', top_color='#09090a', top_finish='gloss', rim_color='#3a3b3e',
        top_ring={'inner_dia': 115.9, 'outer_dia': 117.07, 'color': '#c9cbce', 'note': 'thin silver ring at the top edge (maker render)'},
        scallops=18, scallop_len_mm=14.8,
        scallop={'count': 18, 'w_mm': 14.8, 'd_mm': 4.65, 'r_mm': 62.9, 'phase_deg': 10.0,
                 'note': 'oval finger dimples on the rubber rim slope, centred at 10 + 20k deg (top-view size 14.8 x 4.65 mm, r 60.56 to 65.21); drawn by model/extra.js'},
        rim_dots={'rings': [{'r_mm': 61.0, 'count': 18, 'phase_deg': 0.0}, {'r_mm': 65.0, 'count': 36, 'phase_deg': 5.0}], 'dia_mm': 1.1,
                  'note': 'small round dimples between the scallops (drawing p.5); drawn by model/extra.js'},
        centre_print={'tick_ring': {'r0': 16.7, 'r1': 21.3, 'count': 120, 'tick_w_mm': 0.35, 'color': '#c4c6c9'},
                      'silver_ring': {'inner_dia': 51.3, 'outer_dia': 52.25, 'color': '#b7b9bc'}, 'logo_dia': 21.4, 'logo': 'brand_mark (not drawn)',
                      'note': 'drawn by model/extra.js on the glossy 52.25 mm centre disc'},
        platter_outer_dia_at_panel=132.16, top_edge_dias=[117.07, 118.61], ring_dias_top_view=[142.0, 134.0, 132.16, 118.61],
        profile_rz=[[66.0, 0.06], [65.17, 3.44], [63.98, 6.73], [62.9, 8.91], [59.3, 14.25], [58.53, 14.6]],
        light=None, touch='top is touch-sensitive (manual: "Turn top when the VINYL mode is on: Enables the scratch operation")',
        top_surface='glossy black top with a thin silver edge ring; glossy black centre disc with a white 120-tick ring and a silver ring',
        profile='front elevation: 132.0 mm at the panel, slope through (65.17, 3.44) (63.98, 6.73) (62.9, 8.91) (59.3, 14.25) to a flat top 117.07 mm at 14.6 mm; 18 oval finger scallops on the slope; sits in a 142 mm well',
        function='top: scratch (VINYL mode) / pitch bend; outer ring: pitch bend', shift_fn='search (fast move through the track)', note=tagR,
        conf=conf(h='drw', th=0.2, ts=0.3))
    P(id=f'{side}.jog_well', kind='recess_ring', centre=[X(83.50), 112.00], r0=66.0, r1=71.0, color='#0b0b0c')
    P(id=f'{side}.jog_logo', kind='brand_mark', centre=[X(83.50), 112.00], r=10.7, note='maker mark in the centre of the jog; leave blank')
    P(id=f'{side}.search', kind='printed_text', rect=[X(29.6 - 9.0), 60.2 - 1.2, X(29.6 + 9.0), 60.2 + 1.2], rot_deg=-45.0, text='\u2013 SEARCH +', text_size=2.0, color=LEG,
      note='legend along the jog edge at 10:30, rising to the right (glyphs from (23.6, 66.4) to (35.6, 54.0))')
    for k, r in enumerate((67.6, 73.4)):
        P(id=f'{side}.search_band_{k + 1}', kind='printed_arc', centre=[X(83.50), 112.00], r=r, from_deg=211, to_deg=238, color=DIM, line_mm=0.35,
          note='arrow band round the SEARCH legend (dark band 27.75 x 28.77 mm on the drawing)')
    for cid, a0, a1, tx, ty, txt, icon, ax, ay, rot in (('rev', 110, 125, 48.43, 184.35, '\u2013 REV', 'arrow_right', 58.67, 180.22, 20),
                                                       ('fwd', 55, 70, 118.94, 184.26, '+ FWD', 'arrow_left', 108.33, 180.22, -20)):
        P(id=f'{side}.{cid}_arc', kind='printed_arc', centre=[X(83.50), 112.00], r=72.6, from_deg=a0, to_deg=a1, color=LEG, line_mm=0.55,
          note='curved arrow along the jog edge (filled arrow 17.4 x 8.6 mm on the drawing)')
        P(id=f'{side}.{cid}_head', kind='printed_icon', icon=icon, rect=[X(ax - 1.3), ay - 1.3, X(ax + 1.3), ay + 1.3], rot_deg=rot, color=LEG)
        T(f'{side}.{cid}_text', txt, X(tx), ty, 2.5)
    # --- shift, cue, play ---
    add(id=f'{side}.shift', section=side, type='button', name='SHIFT', manual_ref='deck 16', x=X(22.70), y=181.80, w=7.18, d=7.18, h=1.6, corner_r=0.6,
        hole={'w': 12.50, 'd': 9.80}, shape='rounded_rect', style='rubber grey unlit', light=None, function='hold for the second function of the other controls', note=tagR,
        conf=conf(h='est', th=0.8))
    P(id=f'{side}.shift_hole_edge', kind='printed_frame', rect=[X(22.70 - 6.25), 181.80 - 4.9, X(22.70 + 6.25), 181.80 + 4.9], color='#5d5f63', r=1.0, line_mm=0.35)
    FRAME(f'{side}.shift_label', 'SHIFT', X(22.70), 172.92, 11.80, 3.36, LEG, 2.2)
    for cid, nm, y, txt, icon, col, ref, fn, sh in (('cue', 'CUE', 208.80, 'CUE', 'cue_return', CUEC, '15', 'set, return to and preview the cue point (back cue, cue sampler)', 'return to the track start'),
                                                     ('play', 'PLAY/PAUSE', 236.80, None, 'play_pause', GREEN, '14', 'play / pause', None)):
        c = add(id=f'{side}.{cid}', section=side, type='button', name=nm, manual_ref='deck ' + ref, x=X(22.70), y=y, dia=21.50, hole_dia=26.06, h=1.54,
                shape='round', style='transport cap_lit metal_spun', light=col, face={'dia': 18.32}, bezel_ring_dia=26.06, function=fn, shift_fn=sh, note=tagR,
                cap_face={'dia': 18.32, 'finish': 'spun_black', 'text': txt, 'text_color': col, 'text_mm': 2.9, 'icon': icon, 'icon_color': col if cid == 'play' else '#d9dadc',
                          'icon_mm': 4.4 if cid == 'play' else 2.6, 'note': 'drawn by model/extra.js (spun black face, legend size and colour from the maker render)'},
                conf=conf(h='drw', th=0.2))
        if txt: c['cap_text'] = txt
        if icon == 'play_pause': c['cap_icon'] = icon
        P(id=f'{side}.{cid}_bezel', kind='printed_arc', centre=[X(22.70), y], r=12.4, from_deg=0, to_deg=360, color='#b4b6ba', line_mm=1.2,
          note='chrome bezel ring round the key (26.06 mm on the drawing)')
    T(f'{side}.play_label', 'PLAY/PAUSE', X(22.75), 252.69, 2.5)
    # --- pad mode keys and pads ---
    for i, (txt, sub, ref) in enumerate((('HOT CUE', 'KEYBOARD', '8'), ('BEAT LOOP', 'PAD FX1', '9'), ('BEAT JUMP', 'PAD FX2', '10'), ('SAMPLER', 'KEY SHIFT', '11'))):
        x = (50.20, 72.40, 94.60, 116.80)[i]
        add(id=f'{side}.mode_{txt.lower().replace(" ", "_")}', section=side, type='button', name=f'Pad mode: {txt}', manual_ref=f'deck {ref}', x=X(x), y=197.00,
            w=16.20, d=5.00, h=1.6, corner_r=0.6, hole={'w': 18.20, 'd': 7.00}, shape='rounded_rect', style='framed', light=RED, cap_color='#3a1212', cap_text=txt,
            function=f'pads to {txt} mode', shift_fn=f'pads to {sub} mode', note=tagR, conf=conf(h='est', th=0.6))
        FRAME(f'{side}.mode_sub_{i + 1}', sub, X(x), 204.28, 15.80, 2.96)
    for r, y in enumerate((219.80, 242.00)):
        for k, x in enumerate((50.20, 72.40, 94.60, 116.80)):
            idx = r * 4 + k + 1
            add(id=f'{side}.pad{idx}', section=side, type='performance_pad', name=f'Performance pad {idx}', manual_ref='deck 13', x=X(x), y=y,
                w=17.22, d=17.22, h=2.05, corner_r=1.4, hole={'w': 18.20, 'd': 18.20}, top={'w': 16.20, 'd': 16.20, 'color': '#0d0d0e'},
                shape='rounded_rect', style='pad_rgb lit_edge', light=RED, photo_color=RED,
                function=f'pad {idx} in the selected mode (hot cue, beat loop, beat jump, sampler, keyboard, pad FX, key shift)',
                note='lit as on the maker render: a red edge round a dark top (the dark top is drawn by model/extra.js)' + ('' if n == 1 else '; ' + DECK_SRC_NOTE),
                conf=conf(h='drw', th=0.3))
            P(id=f'{side}.pad{idx}_hole_edge', kind='printed_frame', rect=[round(X(x) - 9.75, 2), round(y - 9.75, 2), round(X(x) + 9.75, 2), round(y + 9.75, 2)],
              color='#5d5f63', r=1.8, line_mm=0.4, note='light edge round the pad opening (maker render)')
    # --- tempo ---
    P(id=f'{side}.tempo_well', kind='recess', rect=[X(144.04 - 10.7), 213.00 - 44.2, X(144.04 + 10.7), 213.00 + 44.2], r=2.4, color='#1e1e20',
      note='dark recessed frame round the tempo slider, 21.4 x 88.4 mm (inner 20.0 x 87.0)')
    P(id=f'{side}.tempo_well_edge', kind='printed_frame', rect=[X(144.04 - 10.7), 213.00 - 44.2, X(144.04 + 10.7), 213.00 + 44.2], r=2.4, color='#45464a', line_mm=0.5)
    add(id=f'{side}.tempo', section=side, type='pitch_fader', name='TEMPO slider', manual_ref='deck 12', x=X(144.04), y=211.80,
        slot={'x': X(144.04), 'y0': 180.80, 'y1': 242.80, 'w': 3.40}, travel_mm=60.0, travel_note='est: printed scale spans 60.0 mm, slot 62.0 mm; travel not published',
        cap={'w': 16.00, 'd': 18.00, 'h': 10.88, 'color': '#1a1a1c', 'finish': 'black, stepped top, white index line 13.48 x 0.81 mm'},
        scale={'x0': X(135.22), 'x1': X(153.38), 'y0': 181.80, 'y1': 241.80, 'tick_count': 13, 'pitch_mm': 5.0, 'majors_y': [181.80, 211.80, 241.80],
               'labels': ['\u2013', '0', '+'], 'drawn_as': 'printed_lines (full-width rules, as on the unit)'},
        h=10.88, shape='slot', style='pitch_60', light=None, orientation='vertical',
        centre_detent=V(None, 'est', None, 'centre "0" mark printed; detent not confirmed'),
        function='tempo; minus at the top, plus toward the DJ', note='cap drawn at the centre (0) as on the maker render' + ('' if n == 1 else '; ' + DECK_SRC_NOTE),
        conf=conf(h='drw', th=0.3))
    LINES(f'{side}.tempo_scale_minor', X(135.22), X(153.38), [186.8, 191.8, 196.8, 201.8, 206.8, 216.8, 221.8, 226.8, 231.8, 236.8], 0.28)
    LINES(f'{side}.tempo_scale_major', X(135.22), X(153.38), [181.80, 211.80, 241.80], 1.0)
    T(f'{side}.tempo_minus', '\u2013', X(131.06), 181.80, 2.5)
    T(f'{side}.tempo_zero', '0', X(131.06), 211.80, 2.5)
    T(f'{side}.tempo_plus', '+', X(131.06), 241.80, 2.5)
    for yy in (186.8, 191.8, 196.8, 201.8, 206.8, 216.8, 221.8, 226.8, 231.8, 236.8):
        DOT(f'{side}.tempo_dot_{yy:.0f}', X(131.06), yy, 0.6, LEG)
    T(f'{side}.tempo_label', 'TEMPO', X(144.25), 252.69, 2.5)

# =============================== mixer ===============================
M = 'mixer'
KN = dict(dia=12.3, skirt_dia=15.0, top_dia=9.99, h=19.2, base_gap_mm=1.2, shape='round', style='knob_pointer fluted', light=None, legend_mm=2.5)
KC = conf(h='drw', th=0.3)
# browser
add(id='mixer.browse', section=M, type='encoder', name='Rotary selector (turn, push)', manual_ref='browser 2', x=241.00, y=13.59, dia=12.29, ring_dia=13.58,
    h=16.2, shape='round', style='encoder_large knurled', light=None, function='turn: move the cursor; push: tree view / track list, open a folder',
    shift_fn='turn: zoom the waveform; push: close a folder (BACK)', conf=conf(h='drw', th=0.3))
P(id='mixer.browse_well', kind='recess_ring', centre=[241.00, 13.59], r0=6.8, r1=8.59, color='#101012', note='well 17.18 mm round the selector')
FRAME('mixer.back', 'BACK', 241.00, 25.68, 10.69, 2.96)
for n, x, lab_x, sub in ((1, 208.50, 210.5, 'RELATED TRACKS'), (2, 273.50, 275.5, 'VIEW')):
    add(id=f'mixer.load_{n}', section=M, type='button', name=f'LOAD deck {n}', manual_ref='browser 1', x=x, y=17.12, w=13.13, d=5.17, h=1.5, corner_r=0.6,
        hole={'w': 14.63, 'd': 6.65}, shape='rounded_rect', style='rubber grey unlit', light=None,
        function=f'load the selected track to deck {n}; press twice: instant doubles',
        shift_fn='move the cursor to Related Tracks' if n == 1 else 'VIEW (enlarge the browse section)', conf=conf(h='drw', th=0.2))
    T(f'mixer.load_{n}_inst', '\u25aa\u25aa INST. DOUBLES', lab_x, 6.38, 2.5)
    T(f'mixer.load_{n}_load', '\u25aa LOAD', x + 0.97, 10.16, 2.5)
    LINE_(f'mixer.load_{n}_rule', (224.53 if n == 1 else 257.53) - 5.8, 13.96, (224.53 if n == 1 else 257.53) + 5.8, 14.46, RULE, 'rule from the LOAD key to the selector')
P(id='mixer.related_tracks_frame', kind='printed_frame', rect=[208.50 - 5.88, 25.55 - 2.72, 208.50 + 5.88, 25.55 + 2.72], color=DIM, r=0.3, line_mm=0.3)
P(id='mixer.related_tracks_text', kind='printed_text', rect=[203.1, 23.2, 213.9, 27.9], text=['RELATED', 'TRACKS'], text_size=1.95, color=DIM)
FRAME('mixer.view', 'VIEW', 273.50, 24.31, 10.69, 2.96)
# channel strips
for n, x in ((1, 221.0), (2, 261.0)):
    tx = (221.06, 261.01)[n - 1]
    add(id=f'mixer.trim_{n}', section=M, type='knob', name=f'TRIM, channel {n}', manual_ref='mixer 1', x=tx, y=37.96, dia=12.3, skirt_dia=15.0, h=19.2,
        top_dia=9.99, cap_color='#bcbdbf', shape='round', style='knob_pointer fluted cap', light=None, label='TRIM', label_gap_mm=gap(37.96, 7.5, 26.94), legend_mm=2.5,
        scale_marks={'dots_deg': [30, 150, 180, 210, 240, 270, 300, 330, 0], 'r_mm': 7.84, 'end_ticks_deg': [60, 120], 'drawn_as': 'printed dots in panels_and_prints'},
        function='channel gain', note='silver cap on a black knob (maker render)', conf=KC)
    KSCALE(f'mixer.trim_{n}_scale', tx, 37.96, 7.84, (30, 150, 180, 210, 240, 270, 300, 330, 0), 1.15)
    for a in (60, 120):
        DOT(f'mixer.trim_{n}_scale_end{a}', tx + 9.97 * math.cos(math.radians(a)), 37.96 + 9.97 * math.sin(math.radians(a)), 1.5)
    T(f'mixer.trim_{n}_min', '\u2212\u221e', tx - 7.02, 45.90, 2.0); T(f'mixer.trim_{n}_max', '+9', tx + 6.92, 45.94, 2.0)
    for band, y, ly in (('HI', 62.37, 49.73), ('MID', 86.97, 74.16), ('LOW', 111.41, 99.22)):
        add(id=f'mixer.eq_{band.lower()}_{n}', section=M, type='knob', name=f'EQ {band}, channel {n}', manual_ref='mixer 4', x=x, y=y,
            label=band, label_gap_mm=gap(y, 7.5, ly), scale_marks={'dots_deg': [150, 180, 210, 240, 300, 330, 0, 30], 'r_mm': 9.75, 'centre_line': True, 'end_ticks_deg': [60, 120]},
            function=f'{band.lower()} band of channel {n}', conf=KC, **KN)
        KSCALE(f'mixer.eq_{band.lower()}_{n}_scale', x, y, 9.75, centre_line=True, end_ticks=(60, 120))
        T(f'mixer.eq_{band.lower()}_{n}_min', '\u221226', x - 7.89, y + 9.19, 2.0); T(f'mixer.eq_{band.lower()}_{n}_max', '+6', x + 8.30, y + 9.21, 2.0)
    add(id=f'mixer.filter_{n}', section=M, type='knob', name=f'FILTER, channel {n}', manual_ref='mixer 7', x=x, y=135.97,
        label='FILTER', label_gap_mm=gap(135.97, 7.5, 124.37), scale_marks={'arcs': 'thick arcs each side, widening toward LPF / HPF'},
        function='low-pass (left) / high-pass (right) filter; centre: off', conf=KC, **KN)
    P(id=f'mixer.filter_{n}_arc_l', kind='printed_arc', centre=[x, 135.97], r=9.0, from_deg=98, to_deg=262, color=LEG, line_mm=0.9,
      note='thick scale arc on the left (10.07 x 17.90 mm on the drawing; widens toward the bottom on the unit)')
    P(id=f'mixer.filter_{n}_arc_r', kind='printed_arc', centre=[x, 135.97], r=9.0, from_deg=278, to_deg=442, color=LEG, line_mm=0.9)
    T(f'mixer.filter_{n}_lpf', 'LPF', x - 9.31, 146.53, 2.0); T(f'mixer.filter_{n}_hpf', 'HPF', x + 9.13, 146.53, 2.0)
    add(id=f'mixer.cue_{n}', section=M, type='button', name=f'Headphone CUE, channel {n}', manual_ref='mixer 9', x=round(x - 0.04, 2), y=161.13, w=12.99, d=5.00, h=1.15,
        corner_r=0.5, hole={'w': 14.99, 'd': 7.00}, shape='rounded_rect', style='framed', light=CUEC, cap_text='CUE', function='send the channel to the headphones',
        shift_fn='tap tempo', conf=conf(h='drw', th=0.3))
    T(f'mixer.ch_number_{n}', str(n), (220.61, 260.99)[n - 1], 170.47, 4.7, LEG)
    sx = (220.92, 261.02)[n - 1]
    add(id=f'mixer.channel_fader_{n}', section=M, type='channel_fader', name=f'Channel fader {n}', manual_ref='mixer 10', x=sx, y=201.19,
        slot={'x': sx, 'y0': 178.30, 'y1': 224.16, 'w': 3.06}, travel_mm=39.0, travel_note='est: slot 45.86 mm, printed scale 38.93 mm; travel not published',
        cap={'w': 21.08, 'd': 8.53, 'h': 16.25, 'color': '#1a1a1c', 'finish': 'black, flat top, white index line'},
        scale={'x0': round(sx - 11.53, 2), 'x1': round(sx + 11.57, 2), 'y0': 181.75, 'y1': 220.68, 'tick_count': 11, 'majors_y': [181.75, 220.68],
               'numbers': '10 to 0', 'drawn_as': 'printed_lines (full-width rules)'},
        h=16.25, shape='slot', style='channel_45 flat', light=None, orientation='vertical', function='channel level',
        note='cap drawn at mid travel as on the maker render', conf=conf(h='drw', th=0.3))
    ys = [181.75 + i * 3.893 for i in range(11)]
    LINES(f'mixer.ch{n}_scale_minor', round(sx - 11.53, 2), round(sx + 11.57, 2), ys[1:-1], 0.30)
    LINES(f'mixer.ch{n}_scale_major', round(sx - 11.53, 2), round(sx + 11.57, 2), [181.75, 220.68], 1.0)
    for i, yy in enumerate(ys):
        T(f'mixer.ch{n}_num_{10 - i}', str(10 - i), (235.85, 246.04)[n - 1], round(yy, 2), 2.0, LEG)
# meter
add(id='mixer.level_meters', section=M, type='led_meter', name='CHANNEL LEVEL indicators (1 and 2)', manual_ref='mixer 5', x=241.00, y=87.00, w=13.2, d=48.4,
    leds={'count': 5, 'pitch': 9.0, 'y0': 69.0, 'shape': 'rect', 'w': 1.6, 'd': 6.0, 'columns': [238.6, 243.4],
          'colors': ['#ff2626', '#ffab26', '#ffab26', '#b0ff00', '#b0ff00'], 'lit': 5},
    orientation='vertical', light='multi', function='channel level before the fader, 5 segments per channel', conf=conf(h='est', th=0.5))
P(id='mixer.meter_window', kind='recess', rect=[241.0 - 6.6, 87.0 - 24.2, 241.0 + 6.6, 87.0 + 24.2], r=0.8, color='#0c0c0d', note='dark window 13.2 x 48.4 mm')
P(id='mixer.meter_window_edge', kind='printed_frame', rect=[241.0 - 6.6, 87.0 - 24.2, 241.0 + 6.6, 87.0 + 24.2], r=0.8, color='#3b3c40', line_mm=0.4)
P(id='mixer.channel_level', kind='printed_text', rect=[232.8, 52.2, 249.2, 58.8], text=['CHANNEL', 'LEVEL'], text_size=2.5, color=LEG)
# EQ brackets and strip rules (thin light-grey printed lines on the unit)
for xb, sgn in ((207.96, 1), (274.37, -1)):
    for y0, y1 in ((62.27, 84.45), (89.51, 111.70)):
        LINE_(f'mixer.eq_bracket_{xb:.0f}_{y0:.0f}', xb - 0.15, y0, xb + 0.15, y1, RULE)
        LINE_(f'mixer.eq_bracket_{xb:.0f}_{y0:.0f}_end', min(xb, xb + sgn * 1.2), (y0 if y0 < 80 else y1) - 0.15, max(xb, xb + sgn * 1.2), (y0 if y0 < 80 else y1) + 0.15, RULE)
T('mixer.eq_left', 'EQ', 209.6, 86.96, 2.4); T('mixer.eq_right', 'EQ', 272.4, 86.96, 2.4)
for xr in (204.64, 277.50):
    LINE_(f'mixer.strip_rule_{xr:.0f}', xr - 0.16, 31.3, xr + 0.16, 221.2, RULE, 'thin rule down each side of the channel strips (0.64 mm on the drawing)')
# headphones block
P(id='mixer.hp_band', kind='printed_pattern', rect=[169.9, 99.7, 202.1, 104.4], step_mm=0.55, dot_mm=0.28, color='#7d7f83', note='stippled heading band')
T('mixer.hp_band_text', 'HEADPHONES', 185.98, 102.05, 2.6)
add(id='mixer.hp_mixing', section=M, type='knob', name='HEADPHONES MIXING (cue / master)', manual_ref='mixer 6', x=186.0, y=123.72, label='MIXING',
    label_gap_mm=gap(123.72, 7.5, 110.70), scale_marks={'dots_deg': [150, 180, 210, 240, 300, 330, 0, 30], 'r_mm': 9.75, 'centre_line': True},
    function='headphone balance between cue and master', conf=KC, **KN)
KSCALE('mixer.hp_mixing_scale', 186.0, 123.72, centre_line=True)
T('mixer.hp_mix_cue', 'CUE', 177.26, 132.83, 2.0); T('mixer.hp_mix_master', 'MASTER', 196.99, 132.83, 2.0)
add(id='mixer.hp_level', section=M, type='knob', name='HEADPHONES LEVEL', manual_ref='mixer 8', x=186.0, y=160.92, label='LEVEL',
    label_gap_mm=gap(160.92, 7.5, 148.38), scale_marks={'dots_deg': [150, 180, 210, 240, 270, 300, 330, 0, 30], 'r_mm': 9.75},
    function='headphone volume', conf=KC, **KN)
KSCALE('mixer.hp_level_scale', 186.0, 160.92, angles=(150, 180, 210, 240, 270, 300, 330, 0, 30))
T('mixer.hp_min', '\u2212\u221e', 178.38, 170.09, 2.0); T('mixer.hp_max', '0', 193.03, 170.08, 2.0)
T('mixer.performance', 'PERFORMANCE', 185.94, 32.47, 2.1)
T('mixer.dj_controller', 'DJ CONTROLLER', 185.94, 35.90, 2.1)
P(id='mixer.model_name', kind='brand_mark', rect=[174.0, 39.4, 198.0, 43.9], note='model name; leave blank')
P(id='mixer.software_logo', kind='brand_mark', rect=[172.0, 53.2, 200.0, 58.0], note='software partner logo; leave blank')
P(id='mixer.maker_logo', kind='brand_mark', rect=[224.2, 229.3, 264.7, 234.3], note='maker logo above the crossfader; leave blank')
# master block
P(id='mixer.master_band', kind='printed_pattern', rect=[283.1, 15.0, 308.7, 19.4], step_mm=0.55, dot_mm=0.28, color='#7d7f83', note='stippled heading band')
T('mixer.master_band_text', 'MASTER', 295.93, 17.09, 2.6)
add(id='mixer.master_level', section=M, type='knob', name='MASTER LEVEL', manual_ref='mixer 2', x=296.0, y=37.91, label='LEVEL', label_gap_mm=gap(37.91, 7.5, 24.86),
    scale_marks={'dots_deg': [150, 180, 210, 240, 270, 300], 'r_mm': 9.75, 'arc': 'thick arc on the right, -35 to +35 deg, widening toward 0'},
    function='master output level', conf=KC, **KN)
KSCALE('mixer.master_scale', 296.0, 37.91, angles=(150, 180, 210, 240, 270, 300))
P(id='mixer.master_arc', kind='printed_arc', centre=[296.0, 37.91], r=9.6, from_deg=-36, to_deg=36, color=LEG, line_mm=0.9, note='thick arc (path 2.9 x 11.1 mm on the drawing)')
T('mixer.master_min', '\u2212\u221e', 288.38, 47.09, 2.0); T('mixer.master_max', '0', 303.03, 47.08, 2.0)
LINE_('mixer.master_rule', 295.85, 47.9, 296.15, 56.5, RULE)
add(id='mixer.master_cue', section=M, type='button', name='Headphone CUE (MASTER)', manual_ref='mixer 3', x=295.94, y=62.48, w=12.99, d=5.00, h=1.15, corner_r=0.5,
    hole={'w': 14.99, 'd': 7.00}, shape='rounded_rect', style='framed', light=CUEC, cap_text='CUE', function='monitor the master output in the headphones',
    shift_fn='show / hide the rekordbox dj panels (FX, SAMPLER, MIXER, REC)', conf=conf(h='drw', th=0.3))
# beat FX block
P(id='mixer.fx_band', kind='printed_pattern', rect=[282.1, 70.4, 309.9, 75.1], step_mm=0.55, dot_mm=0.28, color='#7d7f83', note='stippled heading band')
T('mixer.fx_band_text', 'BEAT FX', 296.03, 72.77, 2.6)
T('mixer.beat_label', 'BEAT', 296.01, 80.07, 2.5)
P(id='mixer.beat_keys_hole', kind='recess', rect=[296.0 - 12.39, 87.0 - 3.39, 296.0 + 12.39, 87.0 + 3.39], r=0.6, color='#070708', note='one opening 24.78 x 6.77 for both BEAT keys')
for cid, x, icon, sub, ref, fn, sh in (('beat_left', 288.71, 'arrow_left', 'AUTO', '1', 'shorter beat fraction for the beat FX', 'AUTO (BPM auto mode)'),
                                       ('beat_right', 303.28, 'arrow_right', 'TAP', '2', 'longer beat fraction for the beat FX', 'TAP (BPM tap mode)')):
    add(id=f'mixer.{cid}', section=M, type='button', name='BEAT ' + ('\u25c4' if cid == 'beat_left' else '\u25ba'), manual_ref='fx ' + ref, x=x, y=87.00, w=9.55, d=5.87, h=1.5,
        corner_r=0.5, hole={'w': 11.0, 'd': 6.77}, shape='rounded_rect', style='icon', light='#e8e8ea', cap_color='#3a3b3e', cap_icon=icon, function=fn, shift_fn=sh,
        conf=conf(h='drw', th=0.2))
    FRAME(f'mixer.{cid}_sub', sub, round(x + 0.04 if sub == 'AUTO' else x - 0.03, 2), 94.16 if sub == 'TAP' else 94.09, 9.37, 2.96)
T('mixer.fx_select_label', 'FX SELECT', 296.01, 104.53, 2.6)
add(id='mixer.fx_select', section=M, type='button', name='BEAT FX SELECT', manual_ref='fx 3', x=296.02, y=111.48, w=13.13, d=5.17, h=1.5, corner_r=0.6,
    hole={'w': 14.63, 'd': 6.65}, shape='rounded_rect', style='icon', light='#e8e8ea', cap_color='#3a3b3e', cap_icon='arrow_down', function='next beat effect (down the menu)',
    shift_fn='previous beat effect (up the menu)', conf=conf(h='est', th=0.5))
FRAME('mixer.fx_select_sub', None, 295.97, 118.68, 9.40, 2.96)
P(id='mixer.fx_select_sub_icon', kind='printed_icon', icon='arrow_up', rect=[294.97, 117.68, 296.97, 119.68], color=DIM)
T('mixer.fx_ch_1', '1', 288.18, 127.1, 2.5); T('mixer.fx_ch_2', '2', 296.02, 127.1, 2.5); T('mixer.fx_ch_master', 'MASTER', 306.60, 127.1, 2.5)
for i, x in enumerate((293.02, 296.02, 299.02)):
    DOT(f'mixer.fx_ch_dot_{i + 1}', x, 130.06, 1.2, LEG)
LINE_('mixer.fx_ch_line_l', 288.4, 129.4, 291.7, 129.9, LEG, 'bracket line toward "1"'); LINE_('mixer.fx_ch_line_r', 300.4, 129.4, 303.7, 129.9, LEG, 'bracket line toward MASTER')
add(id='mixer.fx_ch_select', section=M, type='switch', name='BEAT FX CH SELECT (1 / 2 / MASTER)', manual_ref='fx 4', x=296.00, y=136.00, w=6.2, d=9.6, h=4.0,
    rotation_deg=90, position=2, positions=3, position_x=[293.0, 296.0, 299.0], window={'w': 17.6, 'd': 7.6}, lever={'w': 9.6, 'd': 6.2, 'ridge_mm': 1.0},
    shape='slide', style='slide_3pos horizontal', light=None, function='choose where the beat FX acts: channel 1, channel 2 or the master',
    note='3-position horizontal slide; lever stops 3.0 mm apart (printed dots at x 293.0 / 296.0 / 299.0). Drawn at "2" (centre) as on the drawing and the maker render; model/extra.js draws the lever (the engine slide has two end positions).',
    conf=conf(h='est', th=1.0))
P(id='mixer.fx_ch_select_window', kind='recess', rect=[296.0 - 8.8, 136.0 - 3.8, 296.0 + 8.8, 136.0 + 3.8], r=1.0, color='#070708')
T('mixer.fx_level_label', 'LEVEL/DEPTH', 296.00, 147.69, 2.6)
add(id='mixer.fx_level', section=M, type='knob', name='BEAT FX LEVEL/DEPTH', manual_ref='fx 5', x=296.0, y=160.91,
    scale_marks={'dots_deg': [150, 180, 210, 240, 300, 330, 0, 30], 'r_mm': 9.75, 'centre_line': True}, function='beat FX level and depth', conf=KC, **KN)
KSCALE('mixer.fx_level_scale', 296.0, 160.91, centre_line=True)
T('mixer.fx_min', 'MIN', 286.9, 170.08, 2.0); T('mixer.fx_max', 'MAX', 305.81, 170.08, 2.0)
T('mixer.fx_on_label', 'ON/OFF', 296.01, 188.96, 2.6)
add(id='mixer.fx_on', section=M, type='button', name='BEAT FX ON/OFF', manual_ref='fx 6', x=296.00, y=201.30, dia=13.40, hole_dia=16.60, h=2.0, shape='round',
    style='round_dome_lit', light=BLUE, face={'dia': 11.76}, function='beat FX on / off', shift_fn='release FX', conf=conf(h='drw', th=0.3))
P(id='mixer.fx_on_bezel', kind='printed_arc', centre=[296.0, 201.30], r=8.0, from_deg=0, to_deg=360, color='#a3a5a9', line_mm=0.7)
FRAME('mixer.release_fx', 'RELEASE FX', 296.01, 213.50, 19.32, 2.96)
# crossfader
add(id='mixer.crossfader', section=M, type='crossfader', name='Crossfader', manual_ref='mixer 11', x=240.96, y=248.81,
    slot={'y': 248.81, 'x0': 217.67, 'x1': 264.32, 'w': 3.06}, travel_mm=40.0, travel_note='est: slot 46.65 mm less the cap stem; scale 40.0 mm; travel not published',
    cap={'w': 8.53, 'd': 20.18, 'h': 16.25, 'color': '#1a1a1c', 'finish': 'black, white index line'},
    h=16.25, shape='slot', style='crossfader flat', light=None, orientation='horizontal', function='blend channels 1 and 2',
    service_part=V('fader knob DAC3539 (channel and cross fader caps)', '3p', PAGES + 'avlgear_DAC3539_fader-knob.txt'), conf=conf(h='drw', th=0.3))
P(id='mixer.xf_marks_major', kind='printed_lines', x=[221.0, 261.0], y=[237.53, 260.11], line_mm=1.0, color=LINE, note='end marks across the crossfader slot')
P(id='mixer.xf_marks_minor', kind='printed_lines', x=[225.0, 229.0, 233.0, 237.0, 245.0, 249.0, 253.0, 257.0], y=[237.53, 260.11], line_mm=0.3, color=LINE)
P(id='mixer.xf_centre', kind='printed_lines', x=[241.0], y=[237.52, 260.09], line_mm=1.0, color=LINE, note='centre mark 1.0 x 22.57 mm')
T('mixer.xf_left', '\u2039', 208.68, 248.75, 2.6); T('mixer.xf_right', '\u203a', 273.15, 248.75, 2.6)

# =============================== rear and front faces ===============================
rc = {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.3, 'size': 0.3}}
Z = lambda z: round(z + FOOT, 2)   # drawing z (from the underside) -> height above the desk
rear_controls = [
    {'id': 'rear.kensington', 'name': 'Kensington security slot', 'type': 'socket', 'manual_ref': 'rear 1', 'x': 158.10, 'z': Z(14.00), 'w': 3.10, 'hgt': 7.10, 'style': 'kensington',
     'label': 'lock icon'},
    {'id': 'rear.usb', 'name': 'USB port (Type B)', 'type': 'socket', 'manual_ref': 'rear 2', 'x': 140.60, 'z': Z(13.19), 'opening': {'w': 9.05, 'hgt': 8.38}, 'w': 12.50, 'hgt': 16.50,
     'style': 'usb_b', 'label': 'USB with a laptop icon', 'note': 'grey surround plate 12.5 x 16.5 mm (z 9.8 to 26.3) with a round cable-hook knob above the socket'},
    {'id': 'rear.master_r', 'name': 'MASTER out R (RCA, red)', 'type': 'socket', 'manual_ref': 'rear 3', 'x': 110.60, 'z': Z(14.00), 'dia': 8.30, 'sleeve_dia': 6.70, 'hole_dia': 3.40,
     'protrude': 4.2, 'style': 'rca_red', 'label': 'R', 'note': 'reaches 4.2 mm behind the body (top drawing)'},
    {'id': 'rear.master_l', 'name': 'MASTER out L (RCA, white)', 'type': 'socket', 'manual_ref': 'rear 3', 'x': 96.60, 'z': Z(14.00), 'dia': 8.30, 'sleeve_dia': 6.70, 'hole_dia': 3.40,
     'protrude': 4.2, 'style': 'rca_white', 'label': 'L'},
    {'id': 'rear.mic_in', 'name': 'MIC input, 1/4" TS jack (unbalanced)', 'type': 'socket', 'manual_ref': 'rear 4', 'x': 62.60, 'z': Z(14.00), 'dia': 12.80, 'nut_dia': 10.60,
     'hole_dia': 6.43, 'protrude': 2.4, 'style': 'jack_6_35 gold hex', 'label': 'UNBALANCED', 'note': 'gold nut (maker rear render); nut 10.6 mm across, reaches 2.4 mm behind the body'},
    {'id': 'rear.mic_level', 'name': 'MIC LEVEL knob', 'type': 'knob', 'manual_ref': 'rear 5', 'x': 47.60, 'z': Z(14.00), 'dia': 6.00, 'skirt_dia': 8.00, 'protrude': 5.2,
     'style': 'knob_pointer', 'label': 'LEVEL', 'note': 'black knob, 6.0 mm cap on an 8.0 mm base; stands 5.2 mm proud of the rear face (top drawing)'},
]
for c in rear_controls:
    c['x_rear_view'] = round(W - c['x'], 2); c['surface'] = 'rear'; c['conf'] = rc; c['src'] = REAR
rear_prints = [
    {'kind': 'printed_icon', 'icon': 'lock', 'x': 158.22, 'z': Z(26.51), 'size': 3.6, 'note': 'padlock with a K'},
    {'kind': 'printed_text', 'text': 'USB', 'x': 138.10, 'z': Z(27.49), 'size': 2.5},
    {'kind': 'printed_icon', 'icon': 'laptop', 'x': 144.67, 'z': Z(27.70), 'size': 3.6},
    {'kind': 'printed_frame', 'rect_xz': [134.35, Z(7.95), 146.85, Z(24.45)], 'r': 1.0, 'line_mm': 0.5, 'color': '#55575b', 'note': 'grey surround plate of the USB socket'},
    {'kind': 'recess_circle', 'x': 140.60, 'z': Z(21.19), 'r': 2.3, 'color': '#2a2b2e', 'note': 'round cable-hook knob above the USB socket (2.6 mm hole on the drawing; a small black dome on the render)'},
    {'kind': 'printed_frame', 'rect_xz': [86.09, Z(5.42), 121.79, Z(30.86)], 'r': 1.5, 'line_mm': 0.5, 'color': '#9a9ca0', 'header_mm': 3.3, 'header_text': 'MASTER',
     'note': 'printed frame with a grey header bar, dark MASTER text'},
    {'kind': 'printed_text', 'text': 'R', 'x': 114.67, 'z': Z(24.03), 'size': 2.0},
    {'kind': 'printed_text', 'text': 'L', 'x': 92.64, 'z': Z(24.03), 'size': 2.0},
    {'kind': 'recess', 'rect_xz': [87.35, Z(4.60), 119.85, Z(23.29)], 'r': 8.0, 'color': '#0c0c0d', 'note': 'dark recess round the RCA pair'},
    {'kind': 'printed_ring', 'x': 103.60, 'z': Z(21.00), 'r': 2.0, 'color': '#5b5d61', 'note': 'screw head between the RCA jacks (7.17 mm boss)'},
    {'kind': 'printed_frame', 'rect_xz': [38.07, Z(5.42), 72.97, Z(30.86)], 'r': 1.5, 'line_mm': 0.5, 'color': '#9a9ca0', 'header_mm': 3.3, 'header_text': 'MIC'},
    {'kind': 'printed_text', 'text': 'UNBALANCED', 'x': 62.60, 'z': Z(24.03), 'size': 2.0},
    {'kind': 'printed_text', 'text': 'LEVEL', 'x': 47.70, 'z': Z(21.18), 'size': 2.0},
    {'kind': 'printed_text', 'text': '\u2212\u221e', 'x': 53.23, 'z': Z(8.39), 'size': 1.8, 'note': 'minus infinity on the viewer\'s left'},
    {'kind': 'printed_text', 'text': '0', 'x': 42.90, 'z': Z(8.41), 'size': 1.8},
    {'kind': 'printed_arc', 'x': 47.60, 'z': Z(14.00), 'r': 5.6, 'from_deg': 125, 'to_deg': 415, 'line_mm': 0.35, 'dotted': True, 'note': 'dotted scale round the MIC LEVEL knob'},
    {'kind': 'brand_mark', 'rect_xz': [183.2, Z(10.0), 295.8, Z(25.6)], 'note': 'maker logo on the mixer block rear; leave blank'},
]
for p in rear_prints:
    if 'x' in p: p['x_rear_view'] = round(W - p['x'], 2)
front_controls = [
    {'id': 'front.phones', 'name': 'PHONES, 3.5 mm stereo mini jack', 'type': 'socket', 'manual_ref': 'front 1', 'x': 186.00, 'z': Z(15.90), 'dia': 7.60, 'ring_dia': 6.00,
     'hole_dia': 3.60, 'protrude': 0.4, 'style': 'jack_3_5', 'label': 'PHONES', 'surface': 'front', 'conf': rc, 'src': FRONT},
]
front_prints = [{'kind': 'printed_text', 'text': 'PHONES', 'x': 186.03, 'z': Z(22.90), 'size': 2.5},
                {'kind': 'brand_mark', 'rect_xz': [32.7, Z(10.49), 132.0, Z(27.43)], 'note': 'software partner logo on the left deck front; leave blank'},
                {'kind': 'brand_mark', 'rect_xz': [344.9, Z(10.01), 454.4, Z(25.56)], 'note': 'maker logo on the right deck front; leave blank'}]


# =============================== assemble ===============================
def main(sources_path, out):
    sources = json.load(open(sources_path))
    keep = ('file', 'url', 'page_url', 'kind', 'view', 'source_type', 'owner', 'pixels', 'notes')
    ref_files = []
    for s in sources:
        if not s.get('file'): continue
        r = {k: s.get(k) for k in keep}
        if 'B6214D9E' in s['file']: r['view'] = 'front'; r['notes'] = (r.get('notes') or '') + ' [corrected: this is the FRONT elevation render; the download run labelled it rear]'
        if 'C31BFDFC' in s['file']: r['view'] = 'rear'; r['notes'] = (r.get('notes') or '') + ' [corrected: this is the REAR elevation render; the download run labelled it front]'
        ref_files.append(r)
    ref_links = [{k: s.get(k) for k in ('url', 'page_url', 'kind', 'owner', 'notes')} for s in sources if not s.get('file')]
    d = {
        'schema_version': '1.1', 'id': 'ddj-400', 'generated': datetime.date.today().isoformat(),
        'identity': {
            'brand': 'Pioneer DJ', 'model': 'DDJ-400', 'maker': 'Pioneer DJ (later AlphaTheta Corporation, Japan)', 'category': 'controller', 'decks': 2, 'mixer_channels': 2,
            'year_released': V(2018, 'pub', NEWS, 'maker news item 2018 "Master the basics with the new DDJ-400 controller for rekordbox dj"'),
            'item_no': None, 'library_id': 'pioneer-dj-ddj-400', 'status': 'discontinued',
            'status_note': V('product page marked "Archived"; replaced by the DDJ-FLX4', 'pub', PROD),
            'naming': 'Show as "in the style of a 2-channel DJ controller"; never as the maker\'s or as affiliated.',
            'variant_of': {'dossier': 'ddj-flx4', 'relation': 'this unit is the predecessor; the DDJ-FLX4 (2022) replaced it on a similar layout',
                           'started_from': 'parent dossier.json values and model/extra.js, then re-measured on this unit\'s own drawing and renders; every top, rear and front value here is from the DDJ-400 sources'},
            'colours': [V('black DDJ-400', 'pub', SPEC_B), V('silver DDJ-400-S (limited)', 'pub', PAGES + 'pioneerdj_product_ddj-400-s.txt'),
                        V('black / gold DDJ-400-N (limited)', 'pub', PAGES + 'pioneerdj_product_ddj-400-n_gold.txt'),
                        V('Happy Around! colours DDJ-400-HA (limited)', 'pub', PAGES + 'pioneerdj_product_ddj-400_ja.txt')],
            'variants': [
                {'model': 'DDJ-400-S', 'finish': 'silver', 'year': V(2019, 'pub', PAGES + 'pioneerdj_news_2019_djay.txt', 'news 2019-09-05: limited silver model on sale early October 2019, marking djay / djay Pro support'),
                 'size_mm': V([482, 272.4, 59.2], 'pub', SPEC_S, 'W x D x H; 2.1 kg; spec page also gives "Jog Wheel 132 mm"'),
                 'differs': [V('silver finish', 'pub', PAGES + 'pioneerdj_news_2019_djay.txt'), V('height listed as 59.2 mm (black spec page: 58.5 mm)', 'pub', SPEC_S)],
                 'same': V('same body and controls on the maker renders (photos-official/*ddj-400-s*)', 'photo', 'raw/photos-official/pioneerdj-wayback_ddj-400_ddj-400-s-main.png'),
                 'unknown': 'other hardware differences not stated'},
                {'model': 'DDJ-400-N', 'finish': 'black body with gold colouring', 'year': V(2020, 'pub', PAGES + 'pioneerdj_news_2020_gold-ddj-400-n.txt', 'news 2020-07-16: limited model, on sale mid-July 2020'),
                 'size_mm': V([482, 272.4, 58.5], 'pub', PAGES + 'wayback_pioneerdj_ddj-400_gold_specs.txt', 'W x D x H; 2.1 kg'),
                 'differs': [V('gold colouring on a black body', 'pub', PAGES + 'pioneerdj_news_2020_gold-ddj-400-n.txt'),
                             V('own jog plate part DAH3320 (DDJ-400: DAH3327)', '3p', PAGES + 'avlgear_search_ddj-400.txt')],
                 'same': V('same body and controls on the maker renders', 'photo', 'raw/photos-official/pioneerdj-wayback_ddj-400-n-sxa_ddj-400-n_cgi_top_1792x1316.jpg'),
                 'unknown': 'other hardware differences not stated'},
                {'model': 'DDJ-400-HA', 'finish': 'colours of the "Happy Around!" unit (D4DJ)', 'year': V(2020, 'pub', PAGES + 'pioneerdj_product_ddj-400_ja.txt', 'Japanese product page news line: limited release; renders dated 201130'),
                 'size_mm': None,
                 'differs': [V('limited colour scheme', 'pub', PAGES + 'pioneerdj_product_ddj-400_ja.txt')],
                 'same': V('same body and controls on the maker renders', 'photo', 'raw/photos-official/pioneerdj-wayback_ddj-400_ddj-400-ha_prm_top_201130.png'),
                 'unknown': 'size, weight and any hardware differences not stated in the saved sources'}],
            'sibling': 'DDJ-FLX4 (2022, successor, dossier ddj-flx4): similar layout, adds SMART CFX / SMART FADER, a top MIC LEVEL knob, USB-C and Bluetooth MIDI'},
        'coordinate_system': {
            'units': 'mm', 'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ',
            'front_panel': 'x as on top, z up from the desk', 'rear_panel': 'x in the unit frame (mirrored in a rear view); x_rear_view from the viewer\'s left; z up from the desk',
            'left_panel': 'plain end face (no I/O)', 'right_panel': 'plain end face with a moulded maker logo (brand_mark)',
            'heights': f'h is height above the top face; the top face is {TOPZ} mm above the desk',
            'note': 'I/O sits on the rear face of the left deck (Kensington, USB-B, MASTER RCA, MIC jack and MIC LEVEL) and the front face of the mixer block (PHONES).'},
        'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party', 'drw': 'measured on the maker\'s to-scale vector drawing in the manual, scaled by the published width 482 mm',
                            'photo': 'measured on a maker render or photo scaled by a published size', 'est': 'estimate', 'mem': 'model memory, not checked'},
        'body': {
            'published': {
                'width_mm': V(482, 'pub', SPEC_B), 'depth_mm': V(272.4, 'pub', SPEC_B, 'max. dimensions: includes the rear jacks and the MIC LEVEL knob'),
                'height_mm': [V(58.5, 'pub', SPEC_B, 'black spec page (2020 snapshot) and the 2018 news item "Maximum Dimensions 482.0 x 272.4 x 58.5 mm"'),
                              V(59.2, 'pub', PROD, 'current product page and the silver spec page')],
                'weight_kg': V(2.1, 'pub', SPEC_B, 'product page: 2.1 kg / 4.63 lbs'),
                'conflicts': [
                    'Height: 58.5 mm (2018 news, black and gold spec pages) vs 59.2 mm / 2.33 in (current product page, silver spec page). The drawing gives 57.2 mm without feet; the renders give 58.8 to 59.0 mm with feet. Both kept.',
                    'Depth: 272.4 mm (all maker pages); Equipboard 10.74 in (272.8 mm). Width 482 mm everywhere.',
                    'Jog: 132 mm (silver spec page, maker) vs "2 x 4.39 in" (111.5 mm, Equipboard). The drawing gives 132.16 mm at the panel and 117.07 mm across the flat top.']},
            'measured': {
                'top_face_width_mm': V(482.0, 'pub', TOPD, 'the drawing is scaled so the body is the published width'),
                'top_face_depth_mm': V(D, 'drw', TOPD, 'body outline 169.59 pt x 1.5744 mm/pt; includes the rounded front edge'),
                'overall_depth_with_rear_parts_mm': V(272.2, 'drw', TOPD, 'MIC LEVEL knob reaches 5.2 mm behind the body, RCA jacks 4.2, MIC nut 2.4'),
                'top_face_above_desk_mm': V(TOPZ, 'photo', FRONT_R, 'maker front and rear renders scaled by the width 482 mm (6.224 px/mm) agree; the drawing, which leaves out the feet, has the top face at 38.0 mm above the underside'),
                'body_bottom_above_desk_mm': V(FOOT, 'photo', FRONT_R, 'base tray underside; the end overhangs start at 4.35 mm'),
                'tallest_part_above_top_mm': V(19.2, 'drw', ELEV, 'mixer knob tops (knob bodies 15.0 mm wide, 18.0 mm tall on a 1.2 mm collar)'),
                'overall_height_mm': V(round(TOPZ + 19.2, 2), 'photo', FRONT_R, '39.85 + 19.2; the renders give 58.8 to 59.0 mm; published 58.5 and 59.2 mm'),
                'front_edge': {'rounded_depth_mm': 4.58, 'drop_mm': 2.86, 'c': 'drw', 'src': TOPD, 'note': 'rounded front top edge: plan y 262.43 to 267.0; front elevation line 2.86 mm below the top face'},
                'rear_edge_bevel_mm': V([0.5, 0.66], 'drw', ELEV, 'small bevel at the rear top edge (width, height)'),
                'blocks': [{'id': 'deck_left', 'x': [0.0, 164.7]}, {'id': 'mixer', 'x': [165.5, 316.5]}, {'id': 'deck_right', 'x': [317.3, 482.0]},
                           {'c': 'drw', 'note': 'three separate block mouldings with 0.8 mm gaps (rear elevation 164.7 to 165.5 and 316.5 to 317.3; top drawing seam lines 2.0 to 264.0)'}],
                'end_overhang': {'z0': 4.35, 'tray_x': [12.5, 469.5], 'c': 'drw', 'src': ELEV,
                                 'note': 'the blocks stop 4.35 mm above the desk; under them a base tray runs from x 12.5 to 469.5 (2.5 mm tall on the drawing), so each end overhangs 12.5 mm: the "easy grab handles" of the product page (pub)'},
                'scale_checks': [
                    'Top drawing p.5 scaled by width 482 mm (1.5744 mm/pt): body depth 267.0 mm; with the MIC LEVEL knob 272.2 mm against the published 272.4 mm (-0.2 mm, -0.07 %).',
                    'The drawing is a 1:1 CAD export: holes and caps land on round 0.1 mm values (pads 18.20, IN/OUT 16.60, TEMPO frame 21.40 x 88.40, deck offset 315.00).',
                    'Jog at the panel 132.16 mm on the drawing against the maker\'s "Jog Wheel 132 mm" (silver spec page): +0.12 %.',
                    'Rear and front elevations p.10 (own scale, width 482 mm): body 38.0 mm tall without feet; knob tops +19.2 mm = 57.2 mm. Maker front and rear renders (width-scaled): top face 39.85 mm, knob tops 58.8 to 59.0 mm: between the published 58.5 and 59.2 mm.',
                    'Maker top render (3117 x 1794, 6.224 px/mm by width): body depth 1662 px = 267.0 mm (drawing 267.0 mm); rear parts 32 px = 5.1 mm (drawing 5.2 mm).',
                    'Right deck: 140 shapes of the right deck match the left deck at exactly +315.00 mm (next best offset 23 shapes), so one offset is used.']},
            'silhouette_top': {'shape': 'rectangle of three blocks with small corners', 'corner_radius_mm': V(1.2, 'drw', TOPD, 'rear corners about 1.2 mm, front corners about 2.3 mm in plan'),
                               'outline_mm': [[0, 0], [W, 0], [W, D], [0, D]],
                               'extras': 'rear jacks and the MIC LEVEL knob stand up to 5.2 mm behind the left deck; a base tray (x 12.5 to 469.5) under the blocks.'},
            'modules': [
                {'id': 'deck_left', 'rect': [0, 0, 164.7, D], 'color': '#29292b', 'note': 'dark brushed-metal look deck plate (light to dark gradient on the render)'},
                {'id': 'mixer', 'rect': [165.5, 0, 316.5, D], 'color': '#0b0b0c', 'note': 'glossy black mixer plate'},
                {'id': 'deck_right', 'rect': [317.3, 0, W, D], 'color': '#29292b', 'note': 'the right deck is the left deck moved +315.00 mm, not mirrored'}],
            'seams': [{'x': 165.1, 'y0': 0.0, 'y1': D, 'width_mm': 0.8, 'c': 'drw', 'note': 'gap between the left deck and mixer blocks (x 164.7 to 165.5)'},
                      {'x': 316.9, 'y0': 0.0, 'y1': D, 'width_mm': 0.8, 'c': 'drw', 'note': 'gap between the mixer and right deck blocks (x 316.5 to 317.3)'}],
            'end_caps': None,
            'front_fascia': {'print': 'PHONES legend above the jack on the mixer block; large partner logo on the left deck front and maker logo on the right deck front (brand_mark, not drawn)',
                             'controls': ['front.phones']},
            'feet': {'count': V(6, 'est', FRONT_R, 'three feet show in each elevation render (x 47.1, 240.9, 434.7); front and rear rows assumed'),
                     'shape': 'round rubber pads (est)', 'diameter_mm': V(9.2, 'photo', FRONT_R, 'width in the front render'), 'height_mm': V(FOOT, 'photo', FRONT_R),
                     'centres_mm': [{'x': 47.1, 'y': 25.0}, {'x': 240.9, 'y': 25.0}, {'x': 434.7, 'y': 25.0}, {'x': 47.1, 'y': 242.0}, {'x': 240.9, 'y': 242.0}, {'x': 434.7, 'y': 242.0}],
                     'conf': {'pos': 'est', 'tol_mm': {'pos': 15.0}}, 'src': FRONT_R, 'note': 'x from the renders; y estimated (no underside view)'},
            'base_tray': {'x': [12.5, 469.5], 'z': [FOOT, 4.35], 'inset_y_mm': V(3.0, 'est', None, 'set back from the front and rear faces; depth not measured'), 'end_chamfer_mm': V(2.5, 'photo', FRONT_R, '45 degree ends on the front render'),
                          'c': 'drw', 'src': ELEV, 'note': 'drawn by model/extra.js'},
            'underside': {'screws': V('about 60 screws, numbered for the assembly order', '3p', PAGES + 'hackaday_ddj-400_disassembly.txt'), 'label': None,
                          'finish': 'not seen: no underside photo was found (raw/NOT-FOUND.md)'},
            'side_insets': [],
            'top_plate_finish': 'deck plates: dark brushed (hairline) metal look; mixer plate: glossy black; walls matte black; legends white, scale text light grey, three stippled heading bands; filled light boxes for IN ADJUST / OUT ADJUST / LOOP, outlined frames for the other sub-functions',
            'engine': {'body_color': '#141415', 'face_color': '#141415', 'top_color': '#29292b', 'legend_color': LEG, 'legend_dim_color': DIM,
                       'top_roughness': 0.55, 'body_roughness': 0.8, 'skip_face_prints': True,
                       'profile_yz': [[0.3, 4.35], [0.3, 38.89], [0.8, TOPZ - 0.3], [262.43, TOPZ - 0.3], [264.7, TOPZ - 0.55], [266.0, TOPZ - 1.25], [266.55, TOPZ - 2.0], [266.7, TOPZ - 2.86], [266.7, 4.35]],
                       'edge_round_mm': 0.6,
                       'note': 'engine hints only. profile_yz is the side section (rear edge at y 0, z above the desk), shrunk by the 0.3 mm bevel the engine adds; model/extra.js draws the base tray, the block gaps on the faces, the front-edge roll of the top print and the face legends'}},
        'materials': [
            {'part': 'housing (blocks and base tray)', 'material': V('plastic ("the bulk of the controller is still plastic")', '3p', PAGES + 'review_homedjstudio_ddj-400.txt'),
             'finish': 'matte black walls', 'color': '#141415', 'color_src': 'maker front / rear renders (#151515 to #1e1e1e)'},
            {'part': 'deck top plates', 'material': V('plastic with a brushed-metal look print (est)', 'est', None), 'finish': 'dark brushed hairline, light to dark with the light', 'color': '#29292b',
             'color_src': 'maker top render: #cfcfcf (reflection, rear) to #323232 (middle) to #1b1b1b (front); set at the middle value'},
            {'part': 'mixer top plate', 'material': V('plastic', 'est', None), 'finish': 'glossy black ("glossy jogs and mixer that showed fingerprints", FLX4 reviews)', 'color': '#0b0b0c',
             'color_src': 'maker top render #070505'},
            {'part': 'jog top', 'material': V('plastic, touch-sensing glossy top', '3p', PAGES + 'review_digitaldjtips_ddj-400.txt', '"they have a glossy top"'), 'finish': 'glossy black, silver edge ring',
             'color': '#09090a', 'part_no': V('jog plate DAH3327', '3p', PAGES + 'avlgear_DAH3327_jog-plate.txt')},
            {'part': 'jog rim', 'material': V('rubber ("a rubber rim like those found on a CDJ")', '3p', PAGES + 'review_digitaldjtips_ddj-400.txt'), 'finish': 'dark grey, 18 oval finger dimples and small round dimples',
             'color': '#3a3b3e', 'part_no': V('jog wheel DNK6763; jog gasket DEC3539', '3p', PAGES + 'avlgear_DNK6763_jog-wheel.txt')},
            {'part': 'knobs', 'material': V('plastic', 'est', None), 'finish': 'black, knurled skirt, fluted grip, white pointer; TRIM with a silver cap', 'color': '#141416',
             'part_no': V('TRIM knob DAA1390; browse knob DAA1273; filter knob DAA1324', '3p', PAGES + 'avlgear_search_ddj-400.txt')},
            {'part': 'performance pads and mode keys', 'material': V('rubber, single-colour backlight (3 mm LEDs)', '3p', PAGES + 'hackaday_ddj-400_led-mod.txt'),
             'finish': 'dark top, red lit edge (render); "not very bright" in daylight', 'color': '#0d0d0e'},
            {'part': 'fader caps', 'material': V('plastic', 'est', None), 'finish': 'black, white index line', 'color': '#1a1a1c',
             'part_no': V('fader knob DAC3539 (shared with DDJ-800 / FLX4 / 1000); stopper DNK6009', '3p', PAGES + 'avlgear_DAC3539_fader-knob.txt')},
            {'part': 'CUE / PLAY keys', 'material': V('plastic, spun-metal look top', 'photo', MAIN), 'finish': 'black spun face with a chrome bezel', 'color': '#1d1d1f',
             'part_no': V('CUE button DAC3380; PLAY/CUE DAC3417', '3p', PAGES + 'avlgear_search_ddj-400.txt')}],
        'specs': {
            'release': V('2018 (news item "Master the basics with the new DDJ-400 controller for rekordbox dj")', 'pub', NEWS),
            'software': [V('rekordbox dj (licence key in the box)', 'pub', NEWS), V('djay (iOS) and djay Pro (Mac / Windows), from 2019-09-05', 'pub', PAGES + 'pioneerdj_news_2019_djay.txt'),
                         V('Serato DJ Lite / Pro support page', 'pub', PAGES + 'serato_hardware_pioneer-ddj-400.txt'), V('VirtualDJ and Mixxx mappings exist', '3p', PAGES + 'mixxx_pioneer_ddj-400.txt')],
            'decks': 2, 'channels': 2,
            'pads': V('16 rubber pads (8 per deck); modes HOT CUE, BEAT LOOP, BEAT JUMP, SAMPLER; with SHIFT: KEYBOARD, PAD FX1, PAD FX2, KEY SHIFT', 'pub', MAN + '#page=7'),
            'sampler': V('16 slots x 4 banks', 'pub', SPEC_B), 'hot_cues': V(8, 'pub', SPEC_B),
            'jog': {'touch': V('touch-sensitive top; outer section for pitch bend', 'pub', MAN + '#page=7'), 'display': V('none', 'photo', MAIN),
                    'diameter_mm': [V(132, 'pub', SPEC_S, '"Jog Wheel 132 mm"'), V(132.16, 'drw', TOPD, 'at the panel'), V(117.07, 'drw', ELEV, 'flat top'),
                                    V(111.5, '3p', PAGES + 'equipboard_ddj-400.txt', '"2 x 4.39\\" Jog Wheels"')]},
            'faders': {'channel_mm': V(None, 'pub', None, 'not published; slot 45.86 mm, scale 38.93 mm on the drawing'), 'crossfader_mm': V(None, 'pub', None, 'not published; slot 46.65 mm'),
                       'tempo_mm': V(None, 'pub', None, 'not published; slot 62.0 mm, printed scale 60.0 mm'), 'fader_start': V(True, 'pub', SPEC_B),
                       'crossfader_curve_adjust': V(True, 'pub', SPEC_B)},
            'fx': V('BEAT FX (beat left / right, FX select, CH select 1 / 2 / MASTER, level/depth, on/off, release FX), FILTER per channel, PAD FX', 'pub', MAN + '#page=9'),
            'mic': V('1/4" TS mic input on the rear with a MIC LEVEL knob beside it', 'pub', MAN + '#page=10'),
            'audio': {'soundcard': V('24 bit / 44.1 kHz', 'pub', SPEC_B), 'frequency_response': V('20 Hz - 20 kHz', 'pub', NEWS), 'snr_db': V(103, 'pub', NEWS, 'USB'),
                      'thd': V('0.005 % (USB)', 'pub', NEWS), 'headphones_note': V('headphones of 32 ohm or more', 'pub', MAN + '#page=10')},
            'power': {'bus_power': V('USB bus powered', 'pub', SPEC_B), 'adapter': V('none', 'pub', SPEC_B, 'no power socket; power through the USB port')},
            'midi': V('MIDI message list published by the maker', 'pub', 'raw/manuals/wayback_ddj-400_midi_message_list_e1.pdf'),
            'firmware': V('change history up to Ver. 1.03 saved', 'pub', 'raw/manuals/DDJ-400-Firmware-Change-History-ver103_en.pdf'),
            'price': [V('$259 / \u00a3279 / \u20ac329 at launch (Digital DJ Tips)', '3p', PAGES + 'review_digitaldjtips_ddj-400.txt')]},
        'io': [
            {'panel': 'rear', 'id': 'rear.usb', 'type': 'USB Type B', 'role': 'computer connection and bus power', 'count': 1},
            {'panel': 'rear', 'id': 'rear.master_l / rear.master_r', 'type': 'RCA pair', 'role': 'MASTER out (unbalanced)', 'count': 1},
            {'panel': 'rear', 'id': 'rear.mic_in', 'type': '1/4" TS jack', 'role': 'MIC in (unbalanced), level knob beside it', 'count': 1},
            {'panel': 'rear', 'id': 'rear.kensington', 'type': 'security slot', 'role': 'Kensington lock', 'count': 1},
            {'panel': 'front', 'id': 'front.phones', 'type': '3.5 mm stereo mini jack', 'role': 'headphones', 'count': 1}],
        'top_panel': {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': prints,
                      'print_source': 'every legend, frame, box, rule, scale dot and arc is redrawn from positions measured on the manual drawing p.5 (tools/build_dossier.py); fill / frame style and colours from the maker top render; brand_mark zones stay blank'},
        'left_panel': {'size_mm': [D, TOPZ], 'controls': [], 'prints': [], 'note': 'plain end; the end overhangs the base tray by 12.5 mm (grab handle)'},
        'right_panel': {'size_mm': [D, TOPZ], 'controls': [], 'prints': [{'kind': 'brand_mark', 'rect_yz': [60.0, 12.0, 210.0, 30.0], 'note': 'moulded maker logo on the right end (maker 3/4 render); leave blank; position est'}],
                        'note': 'end overhangs the base tray by 12.5 mm (grab handle)'},
        'front_panel': {'controls': front_controls, 'prints': front_prints},
        'rear_panel': {'controls': rear_controls, 'prints': rear_prints},
        'internals': {
            'known': [
                'Two main control PCBs: a smaller left-deck board and a larger board holding the right deck and the mixer; both connect to a separate main logic board by flat flex cables; a separate headphone-jack board (Hackaday.io project 183348, 3p).',
                'Single-sided PCBs with through-hole parts and jumper wires; every key backlit by standard 3 mm LEDs; keys act as levers onto the switches with depth stops; about 60 (one log says 70+) numbered screws (Hackaday.io, 3p).',
                'LED resistors are 0603 SMD parts reachable from the rear cover (PLAY 270 ohm, CUE 150 ohm per the mod log, 3p).',
                'Service parts listed by AVL Gear (3p): jog plate DAH3327 (DAH3320 for the gold DDJ-400-N), jog wheel DNK6763, jog gasket DEC3539, fader knob DAC3539, fader knob stopper DNK6009, TRIM knob DAA1390, browse knob DAA1273, CFX/filter knob DAA1324, SHIFT key DAC2663, RELOOP/EXIT key DAC2875, CALL 1/2X-2X key DAC3020, INST. DOUBLES / LOAD key DAC3151, CUE key DAC3380, PLAY/CUE keys DAC3417, FX SELECT key DAC3416.',
                'USB bus powered; 24 bit / 44.1 kHz sound card (maker).'],
            'photos': ['raw/internals/hackaday_*.jpg (17 teardown and PCB photos)', 'raw/internals/avlgear_DAC3539_fader-knob.jpg'],
            'not_known': ['main logic board chip set (not legible in the saved photos)', 'fader and pot part numbers and travel', 'jog touch sensor design', 'FCC ID'],
            'note': 'From the Hackaday.io project logs and photos and the AVL Gear part listings recorded in raw/sources.json; no service manual or schematic was found.'},
        'models_3d': {'exact': None, 'nearest': [], 'searched': ['Sketchfab (4 listings: 2 not downloadable, 2 CC-BY downloadable; none downloaded)', 'CGTrader (paid)', 'RenderHub (paid)', 'STLFinder'],
                      'note': 'nothing downloaded or traced; the model is procedural from this dossier'},
        'reference_files': ref_files, 'reference_links': ref_links,
        'gaps': [
            'No underside view: feet y positions, screw layout and label unknown (feet x from the renders).',
            'No straight end views; end overhang height from the front / rear elevations; right-end logo position estimated.',
            'Height: published 58.5 mm and 59.2 mm both kept; the drawing has no feet, the 1.85 mm foot height comes from the renders.',
            'Fader lengths and travel are not published (only slot and scale lengths from the drawing).',
            'Heights of SHIFT, the pad-mode keys, the meter LEDs, FX SELECT and the slide switch are estimates (hidden in the elevations).',
            'Lit colours follow the powered maker render; daylight photos show the pads dim (Hackaday: "barely visible in strong daylight").',
            'Base tray depth (set-back from the front and rear faces) is an estimate.',
            'DDJ-400-HA size and differences are not in the saved sources.']}
    for c in controls + rear_controls + front_controls:
        for k in [k for k, v in c.items() if v is None]: del c[k]
    json.dump(d, open(f'{out}/dossier.json', 'w'), indent=1, ensure_ascii=False)
    from collections import Counter
    print('top', len(controls), Counter(c['section'] for c in controls), 'prints', len(prints), 'rear', len(rear_controls), 'front', len(front_controls),
          'refs', len(ref_files), len(ref_links))
    print('top by type', Counter(c['type'] for c in controls))
    print('tags', Counter(c['conf']['pos'] for c in controls), Counter(c['conf']['h'] for c in controls))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
