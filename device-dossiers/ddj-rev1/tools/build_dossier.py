"""Write dossier.json for ddj-rev1 from the measured values.
Measuring source: quick start DRH1667A p.3 vector top drawing (scaled so the body is the published 526.0 mm wide);
heights from the maker rear/front edge renders (pioneerdj_ddj-rev1_4/5.png, 3.0989 px/mm); faces from manual p.19/p.20
vectors plus the edge renders. usage: python3 -I tools/build_dossier.py <device folder>
Top positions are mm from the rear-left corner of the top face (x right, y toward the DJ)."""
import json, sys, os, datetime

DEV = sys.argv[1] if len(sys.argv) > 1 else '.'
QS = 'raw/manuals/DDJ_REV1_DRH1667A_quickstart_manual.pdf#page=3'
QS1 = 'raw/manuals/DDJ_REV1_DRH1667A_quickstart_manual.pdf#page=1'
MAN = 'raw/manuals/DDJ_REV1_DRI1744B_manual_EN.pdf'
P7, P19, P20, P55 = MAN + '#page=7', MAN + '#page=19', MAN + '#page=20', MAN + '#page=55'
TOPR = 'raw/diagrams/extracted_hardwarediagram_serato_E1_p1_top-render_3008x1470.png'
LITR = 'raw/photos-official/pioneerdj_ddj-rev1_3.png'
ANGR = 'raw/photos-official/pioneerdj_ddj-rev1_1.png'
REARR = 'raw/photos-official/pioneerdj_ddj-rev1_4.png'
FRONTR = 'raw/photos-official/pioneerdj_ddj-rev1_5.png'
PAGE = 'raw/pages/pioneerdj_ddj-rev1_product_page.txt'
SPECS = 'raw/pages/wayback_pioneerdj_rev1_specs_2022.txt'
BONEDO = 'raw/pages/bonedo_de_ddj-rev1_test.txt'
W, D, TOP = 526.0, 250.65, 39.69
MIX = 526.52  # mixer channel 2 = 526.52 - x of channel 1 (checked on TRIM, HI, MID, LOW, FILTER, LOAD)

ORANGE, GREEN, RED, AMBER = '#fe9d07', '#62d321', '#e0262c', '#ff8a1a'
KEYDARK = '#18181a'

def V(v, c, src=None, note=None):
    o = {'v': v, 'c': c, 'src': src}
    if note: o['note'] = note
    return o

def conf(pos='drw', size='drw', h='photo', tp=0.3, ts=0.3, th=1.0):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}

def C(id, section, type, name, ref, x, y, src=QS, cf=None, **kw):
    o = {'id': id, 'section': section, 'type': type, 'name': name, 'manual_ref': ref, 'x': round(x, 2), 'y': round(y, 2)}
    o.update(kw); o['surface'] = 'top'; o['conf'] = cf or conf(); o['src'] = src
    return o

KNOB = dict(dia=15.48, skirt_dia=17.22, h=19.0, shape='round', style='knob cap', cap_color='#1c1d1f',
            top_dia=9.78, grip={'outer_dia': 15.48, 'inner_dia': 13.69, 'note': 'scalloped grip ring in the drawing'})
DOTS = {'count': 9, 'r_mm': 9.75, 'dot_mm': 0.99, 'from_deg': 150, 'to_deg': 390, 'note': 'dots every 30 deg from 7 to 5 o\'clock (drawing); engine scale not used because its arc is fixed at 270 deg'}

def knob(id, section, name, ref, x, y, label=None, minmax=('MIN', 'MAX'), **kw):
    o = C(id, section, 'knob', name, ref, x, y, **{**KNOB, **kw})
    o['scale_dots'] = dict(DOTS)
    if label: o['label'] = label; o['label_gap_mm'] = 3.8
    if minmax: o['minmax_print'] = {'text': list(minmax), 'dx_mm': 9.0, 'dy_mm': 9.4}
    o['notes'] = 'knob height 19.0 mm from the maker edge renders (tops 58.2 to 59.2 mm above the desk); top dia 9.78 mm, grip 15.48 mm, skirt 17.22 mm (drawing)'
    return o

# ------------------------------------------------------------------ decks (right deck: explicit drawing values)
def deck(n):
    s = 'deck_left' if n == 1 else 'deck_right'
    k = lambda id: '%s.%s' % (s, id)
    L = n == 1
    v = (lambda l, r: l if L else r)
    c = []
    tx, tick0, tick1, tcen = v(89.03, 437.62), v(59.13, 407.16), v(119.49, 467.52), v(89.31, 437.34)
    sx = v(88.95, 437.7)
    c.append(C(k('tempo'), s, 'pitch_fader', 'Tempo slider, deck %d (horizontal)' % n, 'p10 #4', tx, 18.05,
               slot={'y': 18.05, 'x0': round(sx - 34.03, 2), 'x1': round(sx + 34.03, 2), 'w': 3.89}, slot_line={'len': 65.66, 'w': 0.4},
               cap={'w': 19.93, 'd': 17.89, 'h': 11.0, 'color': '#2a2b2e', 'finish': 'dark grey, ribbed ends, white centre line', 'shape': 'flat', 'line_color': '#e8e8ea'},
               scale={'x0': tick0, 'x1': tick1, 'ticks': 13, 'centre': tcen, 'pitch_mm': 5.03},
               recess={'outer': [round(tx - 44.27, 2), 7.31, round(tx + 44.27, 2), 29.09], 'inner': [round(tx - 43.5, 2), 8.08, round(tx + 43.5, 2), 28.32]},
               h=11.0, shape='slot', style='pitch_horizontal', orientation='horizontal', travel_mm=60.4, travel_src=V(60.4, 'drw', QS, 'outer ticks 60.36 mm apart; slot frame 68.05 mm'),
               function='tempo; minus at the left, plus at the right (battle layout, slider turned 90 degrees and moved to the rear)',
               cf=conf(h='est', th=2.0), notes='cap 19.93 x 17.89 mm (drawing); cap height hidden behind the jog in both edge renders (< 15.6 mm), 11 mm estimated'))
    dx = v(23.24, 503.45)
    c.append(C(k('deck_select'), s, 'button', 'DECK %d (deck select; SHIFT: TEMPO RANGE, VINYL)' % (3 if L else 4), 'p9 #1', dx, 45.27, dia=9.02, ring_dia=10.71, hole_dia=11.67, h=2.0,
               shape='round', style='round', light=ORANGE, cap_text='3' if L else '4',
               function='switch the deck between %s; SHIFT + press: tempo range 8/16/50 %%; SHIFT + DECK: vinyl mode' % ('1 and 3' if L else '2 and 4')))
    for id, nm, ref, x, w, dd, hw, hd, st, extra in (
            ('auto_loop', 'AUTO LOOP (RELOOP/EXIT)', 'p9 #2', v(59.1, 407.36), 14.4, 6.74, 15.37, 7.71, 'lit_full', {'cap_text': '\u2014', 'label': 'AUTO LOOP'}),
            ('loop_half', 'Loop 1/2X (IN)', 'p10 #3', v(81.54, 429.81), 7.45, 7.16, 8.49, 8.2, 'rubber', {'label': '1/2X'}),
            ('loop_double', 'Loop 2X (OUT)', 'p10 #5', v(96.41, 444.68), 7.45, 7.16, 8.49, 8.2, 'rubber', {'label': '2X'}),
            ('sync', 'SYNC (OFF)', 'p10 #6', v(118.86, 467.12), 14.4, 6.74, 15.37, 7.71, 'lit_full', {'cap_text': '\u2014', 'label': 'SYNC'})):
        y = 45.37 if w > 10 else 45.19
        o = C(k(id), s, 'button', nm, ref, x, y, w=w, d=dd, h=2.0, hole={'w': hw, 'd': hd}, corner_r=0.8, shape='rounded_rect', style=st, **extra)
        if st == 'lit_full': o['light'] = ORANGE; o['lit_bar'] = {'w': 5.83, 'd': 1.01, 'note': 'bar on the cap (drawing)'}
        else: o['cap_color'] = KEYDARK
        o['label_gap_mm'] = 2.2; o['legend_mm'] = 2.2
        c.append(o)
    px = v(158.15, 506.16)
    c.append(C(k('play'), s, 'button', 'Play/pause', 'p11 #7', px, 228.24, dia=18.42, ring_dia=21.13, hole_dia=24.69, h=2.5, shape='round',
               style='transport metal_bezel', light=GREEN, cap_icon='play_pause', cf=conf(h='est', th=1.0),
               notes='dark cap with a green lit play/pause icon and a silver ring (renders)'))
    cx = v(126.01, 474.03)
    c.append(C(k('cue'), s, 'button', 'CUE', 'p11 #8', cx, 235.04, w=14.62, d=7.16, h=2.0, hole={'w': 15.66, 'd': 8.2}, corner_r=0.8, shape='rounded_rect',
               style='framed', light=ORANGE, cap_text='CUE', frame_inner={'w': 12.71, 'd': 4.6}))
    jx = v(88.85, 437.23)
    c.append(C(k('jog'), s, 'jog_wheel', 'Jog wheel, deck %d' % n, 'p11 #9', jx, 144.47, dia=156.36, top_dia=132.26, h=15.6, shape='round',
               style='jog scalloped', scallops=20,
               rev1_jog={'panel_ring': {'inner_dia': 156.36, 'outer_dia': 163.15, 'color': '#c9cbce', 'note': 'silver ring on the panel round the jog; drawn 0.47 mm off centre in the drawing, taken as concentric'},
                         'skirt_dia': 152.99, 'slope_top_dia': 132.26, 'bevel': {'inner_dia': 125.99, 'outer_dia': 132.26, 'color': '#c6c8cb'},
                         'top_ring_dia': 121.7, 'grooves': {'from_dia': 116.9, 'to_dia': 80.99, 'count': 10, 'pitch_mm': 3.99},
                         'centre_disc_dia': 61.82, 'centre_dot_dia': 5.42, 'indicator': {'x0': -25.65, 'x1': -5.56, 'w': 2.62, 'color': '#e6e7e9'},
                         'dimples': {'count': 20, 'r_mm': 71.6, 'w_mm': 14.71, 'd_mm': 9.74, 'inner_w_mm': 9.35, 'inner_d_mm': 6.27, 'start_deg': 0},
                         'small_dimples': {'count': 20, 'r_mm': 69.0, 'w_mm': 4.29, 'd_mm': 3.02, 'start_deg': 9},
                         'profile_note': 'skirt 156.36 at the panel, slope from 152.99 up to 132.26, silver bevel 132.26 to 125.99, flat grooved top; top 15.6 mm above the panel (edge renders: 55.3 mm above the desk)'},
               size_pub=V(154, 'pub', PAGE, 'maker comparison table "Jog wheel size 154 mm (6.06 inch)"; drawing: 156.36 at the base, 152.99 at the foot of the slope'),
               cf=conf(h='photo', th=0.6)))
    return c

# ------------------------------------------------------------------ mixer, browse, FX, pads
def mixer():
    c = []
    S = 'mixer'
    m = lambda x: round(MIX - x, 2)
    c.append(knob('mixer.hp_level', S, 'Headphones LEVEL', 'p13 #1', 23.25, 18.04, label=None))
    c.append(knob('mixer.master_level', S, 'MASTER LEVEL', 'p13 #4', 503.4, 18.04, label=None, minmax=('\u2013\u221e', '0')))
    for ch, f in ((1, lambda x: x), (2, m)):
        c.append(knob('mixer.trim_%d' % ch, S, 'TRIM, channel %d' % ch, 'p13 #2', f(159.16), 18.04, label='TRIM'))
        c.append(knob('mixer.hi_%d' % ch, S, 'EQ HI, channel %d' % ch, 'p13 #3', f(189.38), 18.04, label='HI'))
        c.append(knob('mixer.mid_%d' % ch, S, 'EQ MID, channel %d' % ch, 'p13 #3', f(189.38), 45.13, label='MID'))
        c.append(knob('mixer.low_%d' % ch, S, 'EQ LOW, channel %d' % ch, 'p13 #3', f(189.38), 72.21, label='LOW'))
        o = knob('mixer.filter_%d' % ch, S, 'FILTER, channel %d' % ch, 'p13 #5', f(159.16), 45.13, label='FILTER', minmax=None)
        o.pop('scale_dots')
        o['filter_arcs'] = {'r_mm': 10.3, 'line_mm': 1.2, 'lpf_deg': [141, 266], 'hpf_deg': [274, 399], 'labels': {'LPF': [-12.3, 9.5], 'HPF': [10.7, 9.5]},
                            'note': 'two thick printed arcs instead of dots (drawing: arcs 10.07 x 17.74 mm, outer radius 10.9 mm)'}
        c.append(o)
        lx = f(226.18)
        c.append(C('mixer.load_%d' % ch, 'browse', 'button', 'LOAD, deck %d' % ch, 'p8 #1', lx, 18.28, w=14.41, d=6.74, h=2.0, hole={'w': 15.37, 'd': 7.71},
                   corner_r=0.8, shape='rounded_rect', style='rubber', cap_color=KEYDARK, side_label=['', 'LOAD'] if ch == 1 else ['LOAD', '']))
        px = 226.14 if ch == 1 else 300.38
        c.append(C('mixer.fx_lever_%d' % ch, 'fx', 'paddle_lever', 'Effect lever, FX %d (LOCK ON / ON)' % ch, 'p17 #1', px, 45.15, w=15.96, d=8.4, h=16.3,
                   cap={'color': '#232426', 'inner': {'w': 12.6, 'd': 5.65}, 'slot': {'w': 9.36, 'd': 2.17}},
                   bezel={'outer': [20.75, 22.79], 'inner': [18.4, 19.48], 'opening': [16.89, 15.22]}, positions=['LOCK ON (up)', 'off (centre)', 'ON (down, momentary)'],
                   notes='paddle top 56.0 mm above the desk (edge renders), so 16.3 mm above the top face'))
        bx = [212.31, 226.35, 240.38] if ch == 1 else [286.39, 300.43, 314.46]
        for i, x in enumerate(bx):
            c.append(C('mixer.fx%d_%d' % (ch, i + 1), 'fx', 'button', 'FX %d button %d%s' % (ch, i + 1, ' (SELECT)' if i == 0 else ' (BEAT -)' if i == 1 else ' (BEAT +)'),
                       'p17 #%d' % (i + 3), x, 79.22, w=8.62, d=7.16, h=2.0, hole={'w': 9.66, 'd': 8.2}, corner_r=0.8, shape='rounded_rect', style='lit_full', light=ORANGE, cap_text=str(i + 1)))
        mx = [189.38, 209.34, 229.3, 249.25] if ch == 1 else [276.95, 296.9, 316.86, 336.82]
        sec = 'pads_%d' % ch
        for i, (nm, sub) in enumerate((('HOT CUE', 'BEAT JUMP'), ('AUTO LOOP', 'ROLL'), ('TRACKING', 'TRANS'), ('SAMPLER', 'SCRATCH BANK'))):
            c.append(C('%s.mode_%d' % (sec, i + 1), sec, 'button', '%s mode (SHIFT: %s), deck %d' % (nm, sub, ch), 'p14 #%d' % (6 + i), mx[i], 99.26, w=15.65, d=6.41, h=2.0,
                       hole={'w': 16.69, 'd': 7.45}, corner_r=0.8, shape='rounded_rect', style='lit_full', light=ORANGE, cap_text=nm))
        for r, yy in enumerate((116.35, 136.14)):
            for i, x in enumerate(mx):
                c.append(C('%s.pad_%d' % (sec, r * 4 + i + 1), sec, 'performance_pad', 'Performance pad %d, deck %d' % (r * 4 + i + 1, ch), 'p15 #10', x, yy, w=15.65, d=14.99, h=2.0,
                           hole={'w': 16.69, 'd': 16.04}, corner_r=1.2, style='pad lit_edge', photo_color=ORANGE, top={'w': 13.85, 'd': 13.01, 'color': '#1a1a1c'},
                           notes='lit look: orange sides and edge, dark top face, light grey bezel (maker renders); unlit they read light grey (bonedo_07)'))
        fx = 221.55 if ch == 1 else 304.66
        c.append(C('mixer.ch%d_fader' % ch, S, 'channel_fader', 'Channel fader %d' % ch, 'p16 #14', fx, 183.1, slot={'x': fx, 'y0': 160.7, 'y1': 206.8, 'w': 3.84},
                   cap={'w': 20.64, 'd': 9.04, 'h': 13.0, 'color': '#1c1d1f', 'shape': 'flat', 'line_color': '#d8d9db'}, h=13.0,
                   scale={'x0': round(fx - 13.01, 2), 'x1': round(fx + 13.01, 2), 'y0': 164.56, 'y1': 203.45, 'ticks': 11},
                   travel_mm=38.9, travel_src=V(38.9, 'drw', QS, 'printed scale 164.56 to 203.45'), travel_3p=V(45, '3p', BONEDO, '"45 mm Channelfader"'),
                   cf=conf(h='est', th=2.0), notes='cap drawn at the bottom of travel in the drawing; placed at y 183.1 as in the maker top render'))
        mtx = 240.13 if ch == 1 else 286.07
        c.append(C('mixer.ch%d_meter' % ch, S, 'led_meter', 'Channel level indicator %d' % ch, 'p16 #13', mtx, 184.29,
                   leds={'count': 5, 'pitch': 8.58, 'y0': 167.12, 'w': 2.55, 'd': 7.53, 'shape': 'rect', 'colors': [RED, AMBER, AMBER, GREEN, GREEN], 'lit': 5},
                   frame={'w': 3.01, 'd': 7.99}, orientation='vertical', h=0.4, cf=conf(h='est')))
        cx = 255.89 if ch == 1 else 270.63
        c.append(C('mixer.cue_%d' % ch, S, 'button', 'Headphones CUE %d' % ch, 'p16 #12', cx, 193.9, w=7.45, d=7.16, h=2.0, hole={'w': 8.49, 'd': 8.2}, corner_r=0.8,
                   shape='rounded_rect', style='lit_full', light=ORANGE, cap_text=str(ch)))
    c.append(C('browse.rotary', 'browse', 'encoder', 'Rotary selector (BACK)', 'p8 #2', 263.12, 18.28, dia=19.95, ring_dia=23.83, h=12.5, shape='round', style='encoder large',
               top_disc_dia=15.16, rings=[23.83, 21.23, 19.95, 17.89, 15.45], cf=conf(h='photo', th=1.5),
               notes='height bounded by the rear edge render: nothing wider than 16 mm rises above 52.8 mm at x 255 to 270, so <= 13.1 mm; 12.5 mm used'))
    c.append(knob('mixer.level_depth', 'fx', 'LEVEL/DEPTH', 'p17 #2', 263.28, 53.14, label='LEVEL/DEPTH'))
    c.append(C('fx.shift', 'fx', 'button', 'SHIFT', 'p18 #6', 263.14, 79.22, w=14.62, d=7.16, h=2.0, hole={'w': 15.66, 'd': 8.2}, corner_r=0.8, shape='rounded_rect',
               style='rubber', cap_color=KEYDARK))
    c.append(C('mixer.master_cue', 'mixer', 'button', 'MASTER cue', 'p16 #11', 263.24, 172.25, w=14.41, d=6.74, h=2.0, hole={'w': 15.37, 'd': 7.71}, corner_r=0.8,
               shape='rounded_rect', style='lit_full', light=ORANGE, cap_text='MASTER'))
    c.append(C('mixer.crossfader', 'mixer', 'crossfader', 'Crossfader', 'p16 #15', 263.24, 232.21, slot={'y': 232.21, 'x0': 239.68, 'x1': 287.22, 'w': 3.84},
               cap={'w': 9.04, 'd': 20.64, 'h': 13.0, 'color': '#1c1d1f', 'shape': 'flat', 'line_color': '#e6e7e9'}, h=13.0, orientation='horizontal',
               travel_mm=39.9, travel_src=V(39.9, 'drw', QS, 'end marks 243.29 to 283.18'), travel_3p=V(30, '3p', BONEDO, '"30 mm Crossfader"'),
               cf=conf(h='est', th=2.0), notes='cap drawn at the left end in the drawing; placed in the centre as in the maker renders'))
    return c

# ------------------------------------------------------------------ prints on the top
GREY_BOX = '#8e8f93'
def prints():
    P = []
    def box(id, cx, cy, w, h, text, color=GREY_BOX, tcol='#121214', src=QS):
        P.append({'id': id, 'kind': 'printed_box', 'rect': [round(cx - w / 2, 2), round(cy - h / 2, 2), round(cx + w / 2, 2), round(cy + h / 2, 2)],
                  'color': color, 'text': text, 'text_color': tcol, 'r': 0.3, 'src': src})
    def line(id, x0, y0, x1, y1, color='#bfc0c3', src=QS):
        P.append({'id': id, 'kind': 'printed_line', 'rect': [round(x0, 2), round(y0, 2), round(x1, 2), round(y1, 2)], 'color': color, 'src': src})
    def txt(id, cx, cy, text, size=2.0, w=None, color=None, **kw):
        w = w or max(4.0, len(text) * size * 0.9)
        o = {'id': id, 'kind': 'printed_text', 'rect': [round(cx - w / 2, 2), round(cy - size * 0.75, 2), round(cx + w / 2, 2), round(cy + size * 0.75, 2)], 'text': text, 'text_size': size, 'src': QS}
        if color: o['color'] = color
        o.update(kw); P.append(o)
    # upper plate outline (brushed) and the seam that bounds it
    P.append({'id': 'upper_plate', 'kind': 'brushed_plate', 'c': 'drw', 'src': QS,
              'points': [[2.1, 2.1], [523.9, 2.1], [523.9, 57.08], [389.0, 57.08], [384.6, 58.8], [352.2, 90.3], [348.9, 91.57], [177.09, 91.57], [172.85, 89.8], [141.4, 58.8], [137.16, 57.08], [2.1, 57.08]],
              'note': 'brushed dark plate behind the seam (0.8 mm groove) that runs y 57.08 at the decks and dips to y 91.57 round the mixer; drawn by model/extra.js'})
    for n, L in ((1, True), (2, False)):
        s = 'deck_left' if L else 'deck_right'
        v = (lambda l, r: l if L else r)
        tx = v(89.03, 437.62)
        P.append({'id': s + '.tempo_recess', 'kind': 'recess', 'rect': [round(tx - 44.27, 2), 7.31, round(tx + 44.27, 2), 29.09], 'r': 1.6, 'color': '#0b0b0c', 'src': QS})
        P.append({'id': s + '.tempo_frame', 'kind': 'printed_frame', 'rect': [round(tx - 43.9, 2), 7.7, round(tx + 43.9, 2), 28.7], 'r': 1.4, 'color': '#5b5c60', 'line_mm': 0.4, 'src': QS})
        t0 = v(59.13, 407.16)
        xs = [round(t0 + 5.03 * i, 2) for i in range(13)]
        P.append({'id': s + '.tempo_ticks_up', 'kind': 'printed_lines', 'x': xs, 'y': [9.3, 15.6], 'color': '#8d8e92', 'line_mm': 0.3, 'src': QS})
        P.append({'id': s + '.tempo_ticks_dn', 'kind': 'printed_lines', 'x': xs, 'y': [20.5, 26.9], 'color': '#8d8e92', 'line_mm': 0.3, 'src': QS})
        for i, xx in enumerate(xs):
            t = '\u2013' if i == 0 else '+' if i == 12 else '0' if i == 6 else '\u00b7'
            txt('%s.tempo_scale_%d' % (s, i), xx, 32.4, t, size=2.4 if t in '\u2013+0' else 2.0, w=3.0)
        dx = v(23.24, 503.45)
        tr = v(11.5, 515.19)
        txt(s + '.tempo_minus', tr, 41.6, '\u2013', 1.8, 3)
        txt(s + '.tempo_range', tr, 44.0, 'TEMPO', 1.7, 8); txt(s + '.tempo_range2', tr, 47.1, 'RANGE', 1.7, 8)
        dk = v(36.25, 490.44)
        txt(s + '.deck', dk, 43.4, 'DECK', 2.4, 9)
        box(s + '.vinyl', dk, 47.8, 9.5, 2.4, 'VINYL')
        box(s + '.reloop', v(59.02, 407.42), 51.99, 15.78, 3.5, 'RELOOP/EXIT')
        box(s + '.in', v(81.37, 429.77), 51.99, 7.0, 3.5, 'IN')
        box(s + '.out', v(96.28, 444.68), 51.99, 7.0, 3.5, 'OUT')
        box(s + '.off', v(118.93, 466.87), 51.92, 14.26, 3.5, 'OFF')
        line(s + '.loop_link_1', v(66.76, 415.02), 45.06, v(77.32, 425.58), 45.72)
        line(s + '.loop_link_2', v(85.58, 433.84), 45.06, v(92.3, 440.56), 45.72)
        # jog SEARCH legend on the upper-left of the ring (both decks)
        jx = v(88.85, 437.23)
        P.append({'id': s + '.search', 'kind': 'printed_text', 'rect': [round(jx - 60.1 - 9, 2), 83.0, round(jx - 60.1 + 9, 2), 86.0], 'text': '\u25c4 \u2013 SEARCH + \u25ba', 'text_size': 1.6,
                  'rot_deg': -45, 'centre': [round(jx - 59.4, 2), 85.1], 'src': TOPR, 'note': 'arc legend at 225 deg, 84 mm from the jog centre, drawn straight here'})
    # headphones LEVEL and MASTER LEVEL strip
    line('deck_left.hp_bracket_v', 40.58, 7.45, 41.23, 33.67)
    line('deck_left.hp_bracket_h', 30.4, 33.0, 41.23, 33.67)
    line('deck_right.master_bracket_v', 486.63, 8.09, 487.29, 33.75)
    P.append({'id': 'mixer.hp_icon', 'kind': 'printed_icon', 'icon': 'headphones', 'rect': [16.4, 31.0, 19.8, 34.4], 'color': '#e4e5e8', 'src': QS})
    txt('mixer.hp_level_text', 26.0, 32.7, 'LEVEL', 2.4, 10)
    txt('mixer.master_level_text', 503.4, 31.5, 'MASTER LEVEL', 2.2, 18, src=TOPR)
    # mixer legends
    for ch, f in ((1, lambda x: x), (2, lambda x: round(MIX - x, 2))):
        txt('mixer.lock_on_%d' % ch, f(226.2), 30.1, 'LOCK ON', 2.4, 14)
        txt('mixer.on_%d' % ch, f(226.4), 62.5, 'ON', 2.4, 6)
        txt('mixer.fx_label_%d' % ch, f(226.25), 72.25, 'FX %d' % ch, 2.2, 8)
        box('mixer.select_%d' % ch, 212.35 if ch == 1 else 286.4, 86.0, 11.5, 3.0, 'SELECT')
        box('mixer.beat_%d' % ch, 233.37 if ch == 1 else 307.45, 86.0, 21.75, 3.0, '\u25c4   BEAT   \u25ba')
        mx = [189.38, 209.34, 229.3, 249.25] if ch == 1 else [276.95, 296.9, 316.86, 336.82]
        for i, (sub, w) in enumerate((('BEAT JUMP', 15.27), ('ROLL', 14.83), ('TRANS', 14.82), ('SCRATCH BANK', 16.97))):
            box('pads_%d.sub_%d' % (ch, i + 1), mx[i], 105.02, w, 3.0, sub)
        fx = 221.55 if ch == 1 else 304.66
        P.append({'id': 'mixer.ch%d_scale' % ch, 'kind': 'printed_lines', 'x': [round(fx - 13.01, 2), round(fx + 13.01, 2)], 'y_list': [round(164.56 + 3.889 * i, 2) for i in range(11)],
                  'color': '#9c9da1', 'line_mm': 0.35, 'src': QS})
        mtx = 240.13 if ch == 1 else 286.07
        P.append({'id': 'mixer.ch%d_meter_frame' % ch, 'kind': 'recess', 'rect': [round(mtx - 2.0, 2), 162.4, round(mtx + 2.0, 2), 206.2], 'r': 0.6, 'color': '#0a0a0b', 'src': QS})
    box('mixer.shift_box', 263.2, 72.35, 11.5, 2.75, 'SHIFT')
    P.append({'id': 'mixer.cue_icon', 'kind': 'printed_icon', 'icon': 'headphones', 'rect': [256.6, 181.7, 259.8, 184.9], 'color': '#e4e5e8', 'src': QS})
    txt('mixer.cue_text', 265.0, 183.4, 'CUE', 2.4, 8)
    P.append({'id': 'mixer.xf_lines', 'kind': 'printed_lines', 'x': [243.29, 263.24, 283.18], 'y': [220.97, 243.46], 'color': '#c9cacd', 'line_mm': 0.4, 'src': QS})
    line('lower.line_left', 188.8, 155.78, 189.42, 239.62, '#4a4b4f')
    line('lower.line_right', 336.58, 155.78, 337.2, 239.62, '#4a4b4f')
    # brand marks (never drawn)
    for id, r, note in (('lower.model_name', [19.0, 231.0, 64.0, 238.5], 'model name and product descriptor, lower left'),
                        ('mixer.maker_logo', [239.2, 150.2, 286.6, 156.4], 'maker wordmark above the channel faders'),
                        ('lower.software_logo', [357.5, 230.5, 383.2, 237.2], 'software partner wordmark, lower right')):
        P.append({'id': id, 'kind': 'brand_mark', 'rect': r, 'src': TOPR, 'note': note + '; leave blank'})
    return P

controls = deck(1) + deck(2) + mixer()
top_prints = prints()

# ------------------------------------------------------------------ faces
def F(id, type, name, ref, x, z, src=REARR, cf=None, **kw):
    o = {'id': id, 'name': name, 'type': type, 'manual_ref': ref, 'x': round(x, 2), 'z': round(z, 2)}
    o.update(kw); o['conf'] = cf or {'pos': 'drw', 'size': 'drw', 'z': 'photo', 'tol_mm': {'pos': 0.6, 'size': 0.5, 'z': 0.8}}; o['src'] = src
    return o

front = [F('front.phones', 'socket', 'Headphones output (3.5 mm stereo mini-jack)', 'p20 #1', 34.8, 17.9, src=[P20, FRONTR], dia=8.2, hole_dia=5.02, style='jack_3_5', protrude=0.8,
           surface='front', print_label=False, notes='x from p.20 (34.72) and the front render (34.87); z from the front render (p.20 heights are compressed)')]
front_prints = [{'kind': 'printed_icon', 'icon': 'headphones', 'x': 34.8, 'z': 27.2, 'size': 3.0, 'src': FRONTR},
                {'kind': 'brand_mark', 'rect_xz': [59.1, 14.0, 132.6, 31.0], 'note': 'software partner wordmark, large, front face left; leave blank', 'src': FRONTR},
                {'kind': 'brand_mark', 'rect_xz': [382.4, 12.4, 491.1, 31.0], 'note': 'maker wordmark, large, front face right; leave blank', 'src': FRONTR}]

rear = []
def R(id, type, name, ref, x, z, **kw):
    o = F(id, type, name, ref, x, z, **kw); o['x_rear_view'] = round(W - x, 2); o['surface'] = 'rear'
    return o
rear.append(R('rear.usb', 'socket', 'USB port (USB-B)', 'p19 #1', 175.3, 16.0, w=12.12, hgt=14.42, opening={'w': 8.5, 'hgt': 7.8}, style='usb_b', label='USB', print_label=False))
rear.append(R('rear.usb_boss', 'button', 'Round boss above the USB port', None, 175.3, 23.6, dia=5.45, protrude=2.0, style='rubber', print_label=False,
              cf={'pos': 'drw', 'size': 'drw', 'z': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.6, 'size': 0.5, 'z': 0.8, 'h': 1.5}},
              notes='not named in the manual (p.19 draws a 5.45 mm circle); dark dome in the rear render'))
rear.append(R('rear.master_r', 'socket', 'MASTER output R (RCA)', 'p19 #2', 147.3, 15.2, dia=11.15, style='rca_red', protrude=4.5, label='R', print_label=False))
rear.append(R('rear.master_l', 'socket', 'MASTER output L (RCA)', 'p19 #2', 133.5, 15.2, dia=11.15, style='rca_white', protrude=4.5, label='L', print_label=False))
rear.append(R('rear.rca_boss', 'button', 'Round boss between the RCA jacks', None, 140.6, 22.6, dia=5.2, protrude=2.0, style='rubber', print_label=False,
              cf={'pos': 'drw', 'size': 'drw', 'z': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.6, 'size': 0.5, 'z': 0.8, 'h': 1.5}},
              notes='not named in the manual (p.19 draws a 5.2 mm circle); dark dome in the rear render'))
rear.append(R('rear.mic', 'socket', 'MIC input (1/4" TS jack, unbalanced)', 'p19 #3', 98.3, 15.2, dia=12.81, hole_dia=9.9, style='jack_6_35', ring_color='#c9a03a', protrude=1.2,
              label='UNBALANCED', print_label=False, notes='gold ring in the rear render'))
rear.append(R('rear.mic_level', 'knob', 'MIC LEVEL knob', 'p19 #4', 83.4, 15.4, dia=7.55, protrude=5.2, style='knob_pointer', label='LEVEL', print_label=False,
              notes='protrudes 5.2 mm behind the rear face (top drawing); dots -inf to 0 printed round it'))
rear.append(R('rear.kensington', 'socket', 'Kensington security slot', 'p19 #5', 59.7, 15.5, w=2.84, hgt=6.74, style='kensington'))
rear_prints = []
for x, z, t, sz in ((174.6, 30.3, 'USB', 2.4), (140.4, 30.3, 'MASTER', 2.4), (150.9, 24.7, 'R', 2.0), (129.4, 24.7, 'L', 2.0), (91.2, 30.3, 'MIC', 2.4),
                    (98.1, 24.7, 'UNBALANCED', 1.8), (83.4, 24.7, 'LEVEL', 1.8), (89.1, 11.0, '\u2013\u221e', 1.8), (78.3, 11.0, '0', 1.8)):
    rear_prints.append({'kind': 'printed_text', 'x': x, 'x_rear_view': round(W - x, 2), 'z': z, 'text': t, 'size': sz, 'src': REARR})
rear_prints.append({'kind': 'printed_icon', 'icon': 'laptop', 'x': 179.6, 'x_rear_view': round(W - 179.6, 2), 'z': 30.3, 'size': 3.0, 'src': REARR})
rear_prints.append({'kind': 'printed_icon', 'icon': 'lock', 'x': 59.7, 'x_rear_view': round(W - 59.7, 2), 'z': 29.5, 'size': 3.0, 'src': REARR})
rear_prints.append({'kind': 'knob_dots', 'x': 83.4, 'z': 15.4, 'r_mm': 6.2, 'count': 9, 'dot_mm': 0.7, 'src': REARR})

# ------------------------------------------------------------------ dossier
pub = lambda v, note=None, src=P55: V(v, 'pub', src, note)
io = [{'panel': c.get('surface'), 'id': c['id'], 'type': c['style'], 'role': c['name'], 'count': 1} for c in front + rear if c['type'] in ('socket', 'terminal')]
dossier = {
    'schema_version': '1.1', 'id': 'ddj-rev1', 'generated': datetime.date.today().isoformat(),
    'identity': {
        'brand': 'Pioneer DJ', 'model': 'DDJ-REV1', 'maker': 'AlphaTheta Corporation (Pioneer DJ brand), Yokohama, Japan',
        'library_id': 'pioneer-dj-ddj-rev1', 'category': 'controller', 'decks': 2, 'deck_layers': 4, 'mixer_channels': 2,
        'year_released': V(2022, 'pub', 'raw/pages/pioneerdj_news_2022_ddj-rev1_launch.txt', 'launched 13 January 2022; quick start dated 2021'),
        'status': 'current',
        'naming': 'Show as "in the style of a battle-style 2-channel DJ controller"; never as the maker\'s or as affiliated.',
        'variants': [{'model': 'DDJ-REV1-N', 'note': 'limited-edition gold: same chassis, controls and layout; gold jog centre plates and jog rings, gold legends and key frames (maker renders pioneerdj_ddj-rev1-n_1..5.png; Guitar Center gold listing)',
                      'c': 'pub', 'src': ['raw/photos-official/pioneerdj_ddj-rev1-n_3.png', 'raw/pages/pioneerdj_ddj-rev1-n_product_page.txt', 'raw/pages/guitarcenter_ddj-rev1-n_gold_limited.txt']}],
        'sibling': 'DDJ-REV5 and DDJ-REV7 (same battle layout); replaces the DDJ-SB3 / DDJ-SP3 class (Turntable Lab)',
        'layout': 'battle style: mixer in the centre, tempo sliders horizontal at the rear of each deck, FX paddles in the mixer, pads below the mixer',
        'software': [V('Serato DJ Lite (included)', 'pub', PAGE), V('Serato DJ Pro (paid upgrade)', 'pub', PAGE)],
    },
    'coordinate_system': {
        'units': 'mm', 'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ',
        'front_panel': 'the face toward the DJ: x as on top (from the left end), z up from the desk',
        'rear_panel': 'x as on top; x_rear_view = 526 - x is measured from the left as seen from behind; z up from the desk',
        'left_panel': 'the left end face: y as on top, z up from the desk', 'right_panel': 'the right end face: y as on top, z up from the desk',
        'heights': 'h is height above the top face; the top face is 39.69 mm above the desk',
        'note': 'Top face 526.0 x 250.65 mm; the published depth 255.5 mm includes the rear MIC LEVEL knob and jacks (5.19 mm behind the rear face in the drawing).',
    },
    'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party (in the saved page text)',
                        'drw': 'measured on the maker\'s to-scale vector drawing (quick start DRH1667A p.3 top view, 1.15670 mm/pt from the published 526.0 mm width; manual p.19/p.20 for face x positions)',
                        'photo': 'measured on a maker render scaled by the published width', 'est': 'estimate', 'mem': 'model memory, not checked'},
    'body': {
        'published': {'width_mm': pub(526.0), 'depth_mm': pub(255.5), 'height_mm': pub(59.2), 'weight_kg': pub(2.1),
                      'also': [V('526.0 x 255.5 x 59.2 mm', 'pub', PAGE), V('Width 526 mm, Height 59.2 mm, Depth 255.5 mm, Weight 2.1 kg', 'pub', SPECS),
                               V('526 x 59 x 256 mm, 2.1 kg (also "20.1 x 2.3 x 10.1 inches")', '3p', 'raw/pages/turntablelab.products_pioneer_ddj_rev1_dj_controller.txt'),
                               V('2.08 kg (4.6 lbs)', '3p', 'raw/pages/homedjstudio.pioneer_ddj_rev1_review_.txt'),
                               V('2,1 kg; plastic top instead of painted sheet metal', '3p', BONEDO)],
                      'conflicts': ['Depth: the batch list gives 254.8 mm; every maker source (product page, spec page, manual p.55) gives 255.5 mm. 254.8 was not found in any saved page.',
                                    'Weight: maker 2.1 kg; Home DJ Studio 2.08 kg.',
                                    'Jog: maker 154 mm; the drawing gives 156.36 mm at the base of the jog skirt and 152.99 mm at the foot of the slope.',
                                    'Channel fader: bonedo 45 mm; printed scale on the drawing 38.9 mm (slot 46.1 mm). Crossfader: bonedo 30 mm; end marks on the drawing 39.9 mm apart (slot 47.5 mm).',
                                    'Turntable Lab "20.1 inches" does not match its own 526 mm (20.7 in).']},
        'measured': {
            'top_face_width_mm': V(526.0, 'drw', QS, 'outline 454.743 pt, scale 1.15670 mm/pt from the published width'),
            'top_face_depth_mm': V(250.65, 'drw', QS, 'outline 216.693 pt x 1.15670'),
            'overall_depth_mm': V(255.84, 'drw', QS, 'rear face to the back of the MIC LEVEL knob (5.19 mm); published 255.5 (+0.34 mm, +0.13 %)'),
            'top_face_above_desk_mm': V(39.69, 'photo', [REARR, FRONTR], 'flat top; mode of the body silhouette in both edge renders (3.0989 px/mm)'),
            'overall_height_mm': V(59.2, 'photo', [REARR, FRONTR], 'knob tops 58.2 to 59.2 mm in the edge renders; = published 59.2'),
            'feet_height_mm': V(2.26, 'photo', FRONTR),
            'tallest_part_above_top_mm': V(19.0, 'photo', REARR, 'mixer knobs'),
            'top_edge_chamfer_mm': V(2.1, 'drw', QS, 'inner outline 522.38 x 247.03 mm inside the 526.0 x 250.65 mm outline'),
            'end_undercut': {'points_inset_z': [[14.0, 2.26], [12.5, 2.6], [10.5, 3.2], [8.5, 3.9], [6.5, 5.2], [4.5, 6.8], [2.5, 8.4], [0.5, 10.0], [0.0, 11.0]],
                             'c': 'photo', 'src': [FRONTR, REARR], 'note': 'the end walls curve in under the unit: inset from the end (mm) at height z above the desk; same in the front and rear renders, so constant along the depth'},
            'scale_checks': ['Quick start p.3 scaled to 526.0 mm wide: top face 250.65 mm deep; with the rear MIC LEVEL knob 255.84 mm (published 255.5, +0.34 mm).',
                             'Circles are round on both axes (jog 141.046 x 141.046 pt), so one scale serves x and y.',
                             'Quick start p.1 (separate drawing, 358.481 pt wide) scaled the same way: depth 250.73 mm (+0.08), jog ring 163.18 mm (+0.03), jog centres 89.33 / 437.67 (vs 89.32 / 437.65).',
                             'Manual p.7 (third drawing): depth 250.34 mm (-0.31), jog 153.14 / 156.50 mm (+0.14), jog centres 348.77 mm apart (vs 348.38, +0.11 %).',
                             'Maker top render (Serato hardware diagram, 3008 x 1470 px): 5.7053 px/mm in x, y squashed 0.31 %; jog ring 163.4 mm (drawing 163.15), jog centres 347.9 mm apart (drawing 348.38).',
                             'Rear protrusions in the top view (MIC LEVEL 83.08, MIC jack 98.1, RCA 133.18 / 147.15) agree with manual p.19 (83.62, 98.57, 133.69, 147.51) and the rear render (97.4, 147.1) within 0.6 mm.',
                             'Manual p.19/p.20 elevations are 55.5 mm tall where the unit is 59.2 mm, so their heights were not used.']},
        'silhouette_top': {'shape': 'rectangle', 'corner_radius_mm': V(7.6, 'drw', QS, 'outer outline corner'), 'outline_mm': [[0, 0], [W, 0], [W, D], [0, D]],
                           'extras': 'rear jacks and the MIC LEVEL knob stand up to 5.19 mm behind the rear face'},
        'modules': [{'id': 'upper_plate', 'rect': [2.1, 2.1, 523.9, 57.08], 'color': '#1d1d1f', 'note': 'brushed dark plate; outline polygon in top_panel.panels_and_prints upper_plate (dips to y 91.57 round the mixer)'}],
        'seams': [{'note': 'groove 0.8 mm along the upper_plate outline (y 57.08 at the decks, 91.57 at the mixer), drawn by model/extra.js', 'width_mm': 0.8, 'c': 'drw', 'src': QS}],
        'end_caps': None,
        'feet': {'count': 6, 'shape': 'round rubber feet', 'diameter_mm': V(10.0, 'est', P20, 'width 9.4 to 10.7 mm in the front elevation'),
                 'height_mm': V(2.26, 'photo', FRONTR), 'centres_mm': [{'x': x, 'y': y} for y in (22.0, 228.0) for x in (25.4, 262.9, 500.6)],
                 'conf': {'pos': 'est', 'tol_mm': {'pos': 15.0}}, 'src': P20, 'note': 'x from the front elevation (3 feet); rear row assumed the same; y positions guessed (no underside photo)'},
        'underside': None,
        'side_insets': [],
        'top_plate_finish': 'brushed dark upper plate behind the seam, matte black elsewhere; white legends, grey print boxes with dark text',
        'engine': {'body_color': '#141416', 'face_color': '#161618', 'top_color': '#0f0f11', 'legend_color': '#e4e5e8', 'legend_dim_color': '#a2a3a7',
                   'top_roughness': 0.75, 'top_metalness': 0.05, 'body_roughness': 0.75,
                   'note': 'model/extra.js replaces the body with a loft that has the 2.1 mm top chamfer and the end under-curve (body.measured.end_undercut)'},
    },
    'materials': [
        {'part': 'housing', 'material': V('plastic', '3p', BONEDO, '"besteht aus Kunststoff statt lackiertem Blech"'), 'finish': 'matte black', 'color': '#1c1c1e'},
        {'part': 'upper plate', 'material': V('brushed metal look', 'photo', TOPR), 'finish': 'dark, horizontal hairline', 'color': '#2a2a2c'},
        {'part': 'jog wheels', 'material': V('plastic with a silver bevel and panel ring', 'photo', ANGR), 'finish': 'dark grooved top, dimpled sloped rim, silver rings', 'color': '#141416'},
        {'part': 'knobs', 'material': V('plastic, scalloped grip', 'photo', ANGR), 'finish': 'black with white pointer', 'color': '#18191b'},
        {'part': 'fader caps', 'material': V('plastic', 'photo', LITR), 'finish': 'black with white line', 'color': '#1c1d1f'},
        {'part': 'pads', 'material': V('rubber', 'mem', None, 'not stated by the maker'), 'finish': 'orange lit edge, dark top, grey bezel', 'color': ORANGE},
        {'part': 'keys', 'material': V('rubber', 'mem'), 'finish': 'orange lit keys with dark legends (pad modes, FX, AUTO LOOP, SYNC, CUE, MASTER, CUE 1/2); dark keys for SHIFT, LOAD, 1/2X, 2X', 'color': ORANGE},
    ],
    'specs': {
        'software': [V('Serato DJ Lite (included); Serato DJ Pro (paid upgrade)', 'pub', PAGE)],
        'decks': 2, 'deck_layers': 4, 'channels': 2,
        'jog_wheel_mm': V(154, 'pub', PAGE),
        'pads': V('16 performance pads (8 per deck); modes Hot Cue, Auto Loop, Tracking Scratch, Sampler; SHIFT: Beat Jump, Roll, Trans, Scratch Bank', 'pub', MAN + '#page=14'),
        'fx': V('2 effect levers (LOCK ON / ON), LEVEL/DEPTH, 3 effect buttons per side', 'pub', MAN + '#page=17'),
        'tempo_range': V('+-8 / 16 / 50 %', 'pub', MAN + '#page=9'),
        'faders': {'channel_mm': [V(38.9, 'drw', QS, 'printed scale'), V(45, '3p', BONEDO)], 'crossfader_mm': [V(39.9, 'drw', QS, 'end marks'), V(30, '3p', BONEDO)],
                   'tempo_mm': V(60.4, 'drw', QS, 'outer ticks')},
        'audio': {'sample_rate': pub('48 kHz'), 'bit_depth': pub('24 bit'), 'frequency_response': pub('20 Hz - 20 kHz'), 'snr_db': pub('103 dB (USB)'), 'thd': pub('0.005 %'),
                  'mic_input': pub('1/4" jack, >= 3 kohm (spec page says TR jack; p.19 says TS, unbalanced)'), 'master_out': pub('RCA, 2.1 Vrms, 10 kohm load, <= 1 kohm'),
                  'headphones_out': pub('3.5 mm stereo mini-jack, <= 10 ohm, for 32 ohm or more')},
        'power': {'spec': pub('USB bus power, DC 5 V 500 mA'), 'usb': pub('USB Type-B')},
    },
    'io': io,
    'top_panel': {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': top_prints,
                  'wells': [{'rect': [round(x - 8.45, 2), round(45.15 - 7.61, 2), round(x + 8.45, 2), round(45.15 + 7.61, 2)], 'r': 1.2, 'note': 'effect lever opening 16.89 x 15.22 mm'} for x in (226.14, 300.38)],
                  'print_source': 'legends from the drawing and the maker top render text, redrawn as our own type; brand_mark zones left blank'},
    'left_panel': {'size_mm': [D, TOP], 'controls': [], 'prints': [], 'note': 'plain end wall that curves in under the unit (body.measured.end_undercut); no side photo exists'},
    'right_panel': {'size_mm': [D, TOP], 'controls': [], 'prints': [], 'note': 'plain end wall that curves in under the unit (body.measured.end_undercut); no side photo exists'},
    'front_panel': {'size_mm': [W, TOP], 'controls': front, 'prints': front_prints},
    'rear_panel': {'size_mm': [W, TOP], 'controls': rear, 'prints': rear_prints},
    'internals': {'known': ['USB bus powered (5 V 500 mA); 48 kHz / 24-bit sound card (manual p.55).'],
                  'not_known': ['chassis construction and screw positions', 'underside layout and feet y positions', 'fader and jog part numbers (a replacement jog listing exists: avlgear DNK7044)'],
                  'src': [P55, 'raw/pages/avlgear_dnk7044_replacement_jog_wheel.txt'], 'photos': []},
    'models_3d': {'exact': None, 'nearest': [], 'searched': ['Sketchfab API "ddj-rev1", "pioneer ddj rev1" (collecting run: none)', 'GrabCAD, Thingiverse, CGTrader, TurboSquid (web search: none)'],
                  'used': False, 'technique_refs': 'see /mnt/project-files/gear-builder/refs3d/TECHNIQUES.md'},
    'reference_files': json.load(open(os.path.join(DEV, 'raw/sources.json'))),
    'reference_links': [
        {'url': 'https://www.pioneerdj.com/en/product/controller/ddj-rev1/black/overview/', 'kind': 'page', 'owner': 'maker', 'notes': 'saved as raw/pages/pioneerdj_ddj-rev1_product_page.txt: 526.0 x 255.5 x 59.2 mm; jog wheel 154 mm'},
        {'url': 'https://web.archive.org/ (pioneerdj.com DDJ-REV1 specifications, 2022)', 'kind': 'page', 'owner': 'maker (archived)', 'notes': 'saved as raw/pages/wayback_pioneerdj_rev1_specs_2022.txt: 526 / 59.2 / 255.5 mm, 2.1 kg, jog 154 mm'},
        {'url': 'https://www.bonedo.de/artikel/pioneer-dj-ddj-rev1-test/', 'kind': 'review', 'owner': 'bonedo', 'notes': 'saved as raw/pages/bonedo_de_ddj-rev1_test.txt: plastic top, 2.1 kg, 45 mm channel faders, 30 mm crossfader, jogs 154 mm'},
        {'url': 'https://support.alphatheta.com/en-US/articles/4414649176217', 'kind': 'support', 'owner': 'maker', 'notes': 'manual downloads (EN manual DRI1744B, quick start DRH1667A, Serato hardware diagram E1)'},
    ],
    'gaps': ['No side (end) photo or drawing: the end under-curve comes from the front and rear edge render silhouettes, assumed constant along the depth.',
             'No underside photo: feet y positions and size are estimates; x from the front elevation.',
             'Fader cap heights (tempo, channel, crossfader) are hidden in both edge renders (estimated 11 and 13 mm).',
             'Browse encoder height bounded (<= 13.1 mm) by the rear edge render, 12.5 mm used.',
             'Rear face heights (z) come from the rear render; manual elevations are vertically compressed.',
             'Two round bosses on the rear face are not named in the manual.',
             'Key and pad colours are the maker\'s lit look (software and firmware set them).',
             'No 3D model was used.'],
}

out = os.path.join(DEV, 'dossier.json')
json.dump(dossier, open(out, 'w'), indent=1, ensure_ascii=False)
from collections import Counter
print('wrote', out, {'top': len(controls), 'front': len(front), 'rear': len(rear)}, Counter(c['type'] for c in controls))
