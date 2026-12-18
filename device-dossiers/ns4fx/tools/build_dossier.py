"""Build the NS4FX dossier.json from values measured on the maker's to-scale vector drawings
(User Guide v1.3: p.4 top panel, p.7 front and rear panels), cross-checked on maker renders and real photos.

usage: python3 -I build_dossier.py <device dir>
Top: tools/measure_top.py, tools/vector_groups.py, tools/legend_boxes.py on work/p4_nocall.json. Scale: the body outline
on p.4 (outer line centres x 32.16-366.00 pt) is the published 597 mm, so 1.788282 mm per pt; origin (32.16, 84.51) pt.
Faces: p.7, body outline 29.01-366.69 pt = 597 mm, 1.767946 mm per pt; z from the line under the feet.
Values written in pt below are converted here, so every number can be found again on the drawing.
"""
import json, sys, os, datetime

MAN = 'raw/manuals/NS4FX_User_Guide_v1.3.pdf'
P4, P5, P6, P7, P42 = MAN + '#page=4', MAN + '#page=5', MAN + '#page=6', MAN + '#page=7', MAN + '#page=42'
SER_T = 'raw/photos-official/serato_ns4fx_top-down-flat-xl.jpg'
SER_F = 'raw/photos-official/serato_ns4fx_front-xl.jpg'
NUM_T = 'raw/photos-official/numark_NS4FX-Side-Top-Web.jpg'
NUM_L = 'raw/photos-official/numark_NS4FX-Side-Left-Web.jpg'
NUM_B = 'raw/photos-official/numark_NS4FX-Side-Back-Web.jpg'
DDT_B = 'raw/photos-other/ddt_NS4FX_back.jpg'
BON9 = 'raw/photos-other/bonedo_09_Numark_NS4FX.jpg'
BON12 = 'raw/photos-other/bonedo_12_Numark_NS4FX.jpg'
NUMP = 'raw/pages/numark_product_ns4fx.txt'
FAQ = 'raw/pages/numark_support_ns4fx_faq.txt'
BON = 'raw/pages/review_bonedo_p1.txt'
DDT = 'raw/pages/review_digitaldjtips.txt'

S = 597.0 / (366.00 - 32.16)      # mm per pt on p.4
S7 = 597.0 / (366.69 - 29.01)     # mm per pt on p.7
PX = lambda x: round((x - 32.16) * S, 2)
PY = lambda y: round((y - 84.51) * S, 2)
PL = lambda v: round(v * S, 2)    # a length in pt -> mm
W, D = 597.0, 256.49
DX = round(218.88 * S, 2)         # right deck = left deck moved right (391.42 mm), not mirrored
TOPZ = 40.95                      # top face above the desk (p.7 front and rear; Serato front render 40.9)
FOOT = 2.0
RED = '#ff2a2a'
SHIFT_RED = '#ff3b30'
WHITE = '#f2f2f2'
LEG = '#e9e9ec'

def V(v, c, src=None, note=None):
    d = {'v': v, 'c': c, 'src': src}
    if note: d['note'] = note
    return d

def conf(pos='drw', size='drw', h='photo', tp=0.3, ts=0.3, th=1.0):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}

controls = []
def add(**c):
    hz = 'drw' if c.get('type') in ('knob', 'encoder') else 'est' if c.get('type') in ('channel_fader', 'crossfader', 'pitch_fader', 'led_meter') else 'photo'
    c.setdefault('surface', 'top'); c.setdefault('conf', conf(h=hz)); c.setdefault('src', P4)
    controls.append(c); return c

KNOB_H = 17.2     # knob tops above the top face (p.7 front elevation: tops at 62.28 pt; Serato front render reads 16.6)
SMALL = dict(dia=7.3, hole_dia=9.4, h=1.5)   # small round keys: cap 4.08 pt, hole 5.28 pt

# ---------------- decks ----------------
for side, dx, n in (('deck_left', 0.0, 1), ('deck_right', DX, 2)):
    X = lambda x: round(x + dx, 2)
    layers = '1 or 3' if n == 1 else '2 or 4'
    jx, jy = X(PX(84.57)), PY(144.54)
    add(id=f'{side}.jog', section=side, type='jog_wheel', name=f'Jog wheel, deck {"A" if n == 1 else "B"} (capacitive top, round display in the centre)', manual_ref='20, 21',
        x=jx, y=jy, dia=152.5, top_dia=137.9, recess_dia=163.8, h=16.65, display_dia=68.5,
        shape='round', style='jog_scalloped_display', scallops=27, scallop_len_mm=9.0, scallop_r_mm=73.1, scallop_first_deg=180,
        top_ring={'inner_dia': 128.8, 'outer_dia': 132.3, 'color': '#c4c6c9'}, top_finish='grooved', top_color='#141416', ring_count=40, rim_color='#2a2b2e',
        display_accent=RED, light=None, touch='capacitive top', label=None, sublabel=None,
        profile='crown 152.5 mm across at the panel (85.3 pt; 6 in published) rising 16.65 mm (p.7 front elevation); its sloped side carries 27 tear-drop finger grooves '
                '(13.33 deg apart, centres 73.1 mm from the axis); flat top 137.9 mm (77.1 pt): silver ring 128.8-132.3 mm, black record-groove platter '
                'inside 127.5 mm, round display 68.5 mm (38.3 pt) in the centre; sits in a 163.8 mm recess (91.62 pt)',
        function='touch and move: scratch (Scratch on) or pitch bend; non-touch outer ring: pitch bend', shift_fn='fast search',
        display={'type': 'round segment display, red and white', 'shows': ['active deck', 'platter position', 'BPM', 'key lock', 'pitch range', 'pitch',
                 'pitch adjust arrows', 'time remaining', 'time bars'], 'src': P6},
        conf=conf(h='drw', th=0.8))
    add(id=f'{side}.pitch', section=side, type='pitch_fader', name=f'Pitch fader, deck {"A" if n == 1 else "B"}', manual_ref='24', x=X(PX(136.6)), y=PY(147.35),
        slot={'x': X(PX(136.6)), 'y0': PY(120.72), 'y1': PY(174.06), 'w': 2.3},
        travel_mm=100, travel_source=V(100, '3p', BON, '"zehn cm langem Pitchfader"; the printed scale spans 99.95 mm (19 ticks, 119.34-175.23 pt)'),
        cap={'w': 19.5, 'd': 17.2, 'h': 9.8, 'color': '#1d1e21', 'finish': 'black, stepped top, white centre line'},
        scale={'x0': X(PX(131.5)), 'x1': X(PX(141.7)), 'y0': PY(119.34), 'y1': PY(175.23), 'ticks': 19, 'pitch_mm': 5.55, 'centre_y': PY(147.29),
               'major': [PY(119.34), PY(147.29), PY(175.23)]},
        h=9.8, shape='slot', style='pitch_100', light=None, label=None, sublabel=None, orientation='vertical', centre_detent=True,
        function='tempo: minus at the top, plus toward the DJ', notes='cap drawn at the centre on the drawing (10.86 x 9.6 pt); the visible slot is 95.4 mm (120.72-174.06 pt); cap height from the sister model',
        conf=conf(h='est', th=1.5))
    add(id=f'{side}.pitch_bend_down', section=side, type='button', name='Pitch bend down', manual_ref='25', x=X(PX(132.72)), y=PY(189.18), **SMALL,
        shape='round', style='transport', light=WHITE, cap_text='-', label=None, sublabel=None,
        function='slow down while held', shift_fn='pitch range', conf=conf(h='est'))
    add(id=f'{side}.pitch_bend_up', section=side, type='button', name='Pitch bend up', manual_ref='26', x=X(PX(140.55)), y=PY(189.18), **SMALL,
        shape='round', style='transport', light=WHITE, cap_text='+', label=None, sublabel=None,
        function='speed up while held', shift_fn='key lock', conf=conf(h='est'))
    for key, ref, xp, yp, fn in (('layer', '19', 47.25, 103.77, f'this hardware deck controls software layer {layers}'), ('shift', '22', 46.68, 182.82, 'second layer of functions')):
        add(id=f'{side}.{key}', section=side, type='button', name=key.title(), manual_ref=ref, x=X(PX(xp)), y=PY(yp), dia=14.8, hole_dia=18.9, ring_outer_dia=21.1, h=2.5,
            shape='round', style='grey_dome', cap_color='#9a9ca0', light=SHIFT_RED, cap_text=key.upper(), label=None, sublabel=None,
            function=fn, notes='silver-grey domed key, red legend, in a dark ring (cap 8.28 pt, hole 10.56 pt, ring 11.82 pt)', conf=conf(h='est', th=1.0))
    add(id=f'{side}.scratch', section=side, type='button', name='Scratch', manual_ref='23', x=X(PX(122.49)), y=PY(182.82), dia=14.8, hole_dia=18.9, ring_outer_dia=21.1, h=2.5,
        shape='round', style='transport metal_bezel', light=WHITE, cap_text='SCRATCH', label=None, sublabel=None,
        function='jog scratch mode on / off', notes='dark key with a white legend inside a silver bezel', conf=conf(h='est', th=1.0))
    TW, TX = PL(10.2), X(PX(43.86))
    add(id=f'{side}.sync', section=side, type='button', name='Sync', manual_ref='27', x=TX, y=PY(195.465), w=TW, d=PL(4.47), hole={'w': TW + 2.4, 'd': PL(4.47) + 2.4}, h=2.0,
        shape='rounded_rect', style='legend_lit', cap_color='#141416', light=RED, cap_text='SYNC', label=None, sublabel='SYNC OFF', sublabel_color=SHIFT_RED, sublabel_gap_mm=1.3, legend_mm=1.9,
        function='match tempo to the other deck', shift_fn='sync off', conf=conf(h='est'))
    add(id=f'{side}.cue', section=side, type='button', name='Cue (transport)', manual_ref='28', x=TX, y=PY(205.965), w=TW, d=PL(7.83), hole={'w': TW + 2.4, 'd': PL(7.83) + 2.4}, h=2.0,
        shape='rounded_rect', style='legend_lit', cap_color='#141416', light=RED, cap_text='CUE', label=None, sublabel=None,
        function='set / recall the main cue point; hold for temporary play', shift_fn='return to the track start', conf=conf(h='est'))
    add(id=f'{side}.play', section=side, type='button', name='Play / Pause', manual_ref='29', x=TX, y=PY(218.16), w=TW, d=PL(7.86), hole={'w': TW + 2.4, 'd': PL(7.86) + 2.4}, h=2.0,
        shape='rounded_rect', style='legend_lit', cap_color='#141416', light='#8ee03a', cap_icon='play_pause', label=None, sublabel=None,
        function='start / pause playback', notes='black rubber keys; legends light red, the play icon green', conf=conf(h='est'))
    KX = [PX(v) for v in (61.89, 77.01, 92.16, 107.25)]
    MODES = (('CUE', '31', 'hot cues; press again: Pitch Play', 'PITCH PLAY', 'PNT'), ('AUTO LOOP', '32', 'auto loops; press again: Roll (Pro)', 'ROLL', 'PRO'),
             ('FADER CUTS', '33', 'fader cuts; press again: Slicer (Pro)', 'SLICER', 'PRO'), ('SAMPLE', '34', 'sampler; press again: Scratch Banks (Pro)', 'SCRATCH BANKS', 'PRO'))
    for i, (txt, ref, fn, sub, tag) in enumerate(MODES):
        add(id=f'{side}.mode_{txt.lower().replace(" ", "_")}', section=side, type='button', name=f'Pad mode: {txt.title()}', manual_ref=ref, x=X(KX[i]), y=PY(195.315),
            w=PL(11.34), d=PL(4.35), hole={'w': PL(11.34) + 1.6, 'd': PL(4.35) + 1.6}, h=1.6, shape='rounded_rect', style='framed', light=WHITE, cap_text=txt,
            label=None, sublabel=None, second_mode=sub, second_mode_tag=tag, function='pad mode: ' + fn, conf=conf(h='est'))
    BOTTOM = [('STUTTER', None, 'stutter'), (None, 'skip_back', 'previous track'), (None, 'search_back', 'search backward'), (None, 'search_fwd', 'search forward')]
    for r, yp in enumerate((205.74, 217.92)):
        for k in range(4):
            p = r * 4 + k
            c = add(id=f'{side}.pad{p+1}', section=side, type='performance_pad', name=f'Performance pad {p+1}', manual_ref='30', x=X(KX[k]), y=PY(yp),
                    w=PL(12.45), d=PL(8.4), hole={'w': PL(12.45) + 1.4, 'd': PL(8.4) + 1.4}, h=2.8, corner_r=1.0, shape='rounded_rect', style='rubber_grey lit_rim',
                    cap_color='#1c1c1e', rim_color='#e8e9ec', centre={'w': PL(11.28), 'd': PL(7.32)}, light=WHITE, label=None, sublabel=None,
                    function=f'pad {p+1}: depends on the pad mode' + (f'; with Serato DJ Lite: {BOTTOM[k][2]}' if r == 1 else ''),
                    notes='translucent rim lit white round a dark rubber centre (rim 12.45 x 8.4 pt, centre 11.28 x 7.32 pt)', conf=conf(h='est'))
            if r == 1:
                if BOTTOM[k][0]: c['cap_text'] = BOTTOM[k][0]
                if BOTTOM[k][1]: c['cap_icon'] = BOTTOM[k][1]
                c['cap_legend_pos'] = 'bottom'
    add(id=f'{side}.loop', section=side, type='button', name='Loop on / off', manual_ref='35', x=X(PX(131.37)), y=PY(210.42), w=PL(15.24), d=PL(4.44),
        hole={'w': PL(15.24) + 1.6, 'd': PL(4.44) + 1.6}, h=1.6, shape='rounded_rect', style='framed', light=WHITE, cap_text='LOOP', label=None,
        sublabel='RELOOP', sublabel_color=SHIFT_RED, sublabel_gap_mm=2.4, legend_mm=1.7, function='auto loop on / off', shift_fn='reloop', conf=conf(h='est'))
    for key, ref, xp, txt, sub, fn, sfn in (('loop_half', '36', 125.73, '1/2', 'IN', 'halve the loop', 'loop in'), ('loop_double', '37', 136.95, 'x2', 'OUT', 'double the loop', 'loop out')):
        add(id=f'{side}.{key}', section=side, type='button', name=f'Loop {txt}', manual_ref=ref, x=X(PX(xp)), y=PY(219.84), w=PL(5.76), d=PL(3.6),
            hole={'w': PL(5.76) + 1.6, 'd': PL(3.6) + 1.6}, h=1.6, shape='rounded_rect', style='framed', light=WHITE, cap_text=txt, label=None,
            sublabel=sub, sublabel_color=SHIFT_RED, sublabel_gap_mm=3.0, legend_mm=1.7, function=fn, shift_fn=sfn, conf=conf(h='est'))

# deck-specific knobs and switch (top outer corners)
for key, ref, xp, nm, sub, scl, fn in (('mic1_level', '39', 123.54, 'Mic 1 / Line level', 'LEVEL', ['MIN', 'MAX'], 'level of the Mic 1 or Aux input'),
                                       ('mic1_tone', '40', 136.44, 'Mic 1 / Line tone', 'TONE', ['LOW', 'HIGH'], 'tone of the Mic 1 or Aux input: left more low, right more high')):
    add(id=f'deck_left.{key}', section='deck_left', type='knob', name=nm, manual_ref=ref, x=PX(xp), y=PY(93.78), dia=11.5, skirt_dia=13.7, top_dia=7.0, h=KNOB_H,
        shape='round', style='knob_pointer', light=None, label=None, sublabel=sub, sublabel_gap_mm=4.6, legend_mm=2.3, scale={'ticks': 2, 'gap_mm': 0.4, 'centre_mark': key.endswith('tone')},
        scale_labels=scl, function=fn)
add(id='deck_left.mic1_line_switch', section='deck_left', type='switch', name='Mic 1 / Line switch', manual_ref='38', x=PX(115.47), y=PY(93.8), w=PL(3.48), d=PL(4.9), h=6.0,
    shape='bat', style='toggle_bat', positions=['MIC 1 (rear)', 'LINE (Aux RCA)'], position=0, light=None, label=None, sublabel=None,
    function='selects the Mic 1 input or the Aux RCA input for the Mic 1 / Line channel', notes='small silver lever; "MIC 1" printed above, "LINE" below',
    conf=conf(size='drw', h='est', ts=0.6, th=2.0))
for key, ref, xp, nm, sub, fn in (('booth', '41', 342.42, 'Booth volume', 'BOOTH', 'level of the booth RCA output'), ('main', '42', 355.32, 'Main volume', 'MAIN', 'level of the main XLR output')):
    add(id=f'deck_right.{key}', section='deck_right', type='knob', name=nm, manual_ref=ref, x=PX(xp), y=PY(93.81), dia=11.5, skirt_dia=13.7, top_dia=7.0, h=KNOB_H,
        shape='round', style='knob_pointer', light=None, label=None, sublabel=None, scale={'ticks': 2, 'gap_mm': 0.4}, scale_labels=['MIN', 'MAX'],
        function=fn, notes=f'"{sub}" printed in the filled bar at the bottom of the frame')

# ---------------- mixer (4 channels: 3 1 2 4 from the left) ----------------
COLX = {3: 154.17, 1: 172.11, 2: 226.08, 4: 243.99}
EQX = {3: 154.17, 1: 172.11, 2: 225.87, 4: 243.81}
FLX = {3: 154.23, 1: 172.14, 2: 225.90, 4: 244.02}
CUX = {3: 154.20, 1: 172.11, 2: 226.11, 4: 243.99}
for ch in (3, 1, 2, 4):
    for nm, yp, ref, lab, kind in (('level', 93.78, '3', 'LEVEL', 'Level (pre-fader, pre-EQ)'), ('treble', 107.73, '4', 'TREBLE', 'Treble EQ'),
                                   ('mid', 121.77, '5', 'MID', 'Mid EQ'), ('bass', 135.78, '6', 'BASS', 'Bass EQ')):
        eq = nm != 'level'
        add(id=f'mixer.{nm}_{ch}', section='mixer', type='knob', name=f'{kind}, channel {ch}', manual_ref=ref, x=PX((EQX if eq else COLX)[ch]), y=PY(yp),
            dia=11.5, skirt_dia=13.6, top_dia=7.0, h=KNOB_H, shape='round', style='knob_pointer', light=None, label=None, sublabel=lab,
            sublabel_gap_mm=4.75 if eq else 4.6, legend_mm=2.3, scale={'ticks': 2, 'gap_mm': 0.4, 'centre_mark': eq}, scale_labels=['-inf', '+6dB'] if eq else ['MIN', 'MAX'],
            function='channel input level' if not eq else f'{kind.lower()} of the channel',
            notes='knob circles on the drawing: 7.62 pt skirt, 6.84 / 5.76 pt body, 3.9 pt top')
    add(id=f'mixer.filter_{ch}', section='mixer', type='knob', name=f'Filter, channel {ch}', manual_ref='7', x=PX(FLX[ch]), y=PY(153.18), dia=15.45, skirt_dia=18.3, h=17.0,
        ring_outer_dia=19.7, shape='round', style='knob_pointer', light=None, label=None, sublabel='FILTER', sublabel_gap_mm=6.35, legend_mm=2.3,
        scale={'ticks': 41, 'gap_mm': 0.1}, scale_labels=['LO', 'HI'], function='left: low-pass, right: high-pass, off at centre',
        notes='larger black knob with a white pointer (the maker renders give it a brighter top), inside a printed tick ring (11.04 pt)', conf=conf(h='est', th=2.0))
    add(id=f'mixer.cue_{ch}', section='mixer', type='button', name=f'Headphone cue, channel {ch}', manual_ref='8', x=PX(CUX[ch]), y=PY(166.71), **SMALL,
        shape='round', style='transport', light=WHITE, cap_icon='headphones', label=None, sublabel='CUE', sublabel_gap_mm=3.3, legend_mm=2.1,
        function='send the channel (pre-fader) to the headphones', conf=conf(h='est'))
    fx = PX(COLX[ch])
    add(id=f'mixer.channel_fader_{ch}', section='mixer', type='channel_fader', name=f'Channel {ch} fader', manual_ref='9', x=fx, y=PY(176.16),
        slot={'x': fx, 'y0': PY(174.66), 'y1': PY(203.04), 'w': 2.36}, travel_mm=45.1,
        travel_source=V(45.1, 'drw', P4, 'cap centre at the top stop 176.25 pt, bottom tick 201.45 pt; not published'),
        cap={'w': 19.5, 'd': 9.0, 'h': 15.0, 'color': '#1d1e21', 'finish': 'black fin cap, white index line', 'shape': 'fin'},
        scale={'x0': round(fx + (148.0 - 154.17) * S, 2), 'x1': round(fx + (160.4 - 154.17) * S, 2), 'y0': PY(176.25), 'y1': PY(201.45), 'ticks': 10},
        h=15.0, shape='slot', style='channel_45', light=None, label=None, sublabel=None, orientation='vertical', function='channel volume',
        notes='cap drawn at the top stop (148.7-159.6 x 173.64-178.68 pt); the top tick is under it')

add(id='mixer.browse', section='mixer', type='encoder', name='Browse knob (push)', manual_ref='1', x=PX(199.11), y=PY(96.03), dia=19.4, ring_dia=21.35, top_dia=13.4, h=18.9,
    shape='round', style='encoder_large', light=None, label=None, sublabel=None, function='turn: scroll; push: crates / library', shift_fn='fast scroll',
    notes='circles 11.94 / 10.86 / 9.36 / 7.5 pt; top 61.32 pt on the p.7 front elevation', conf=conf(h='drw', th=0.6))
for n, xp, letter in ((1, 185.64, 'L'), (2, 212.55, 'R')):
    add(id=f'mixer.load_{letter.lower()}', section='mixer', type='button', name=f'Load {"left" if n == 1 else "right"}', manual_ref='2', x=PX(xp), y=PY(95.82), **SMALL,
        shape='round', style='transport', light=WHITE, cap_text=letter, label=None, sublabel=None,
        function='load the selected track to the active left / right deck; double-press: instant doubles', conf=conf(h='est'))
add(id='mixer.fx_wet_dry', section='mixer', type='knob', name='FX wet / dry', manual_ref='14', x=PX(188.88), y=PY(113.67), dia=11.5, skirt_dia=13.6, top_dia=7.0, h=KNOB_H,
    shape='round', style='knob_pointer', light=None, label=None, sublabel=None, scale={'ticks': 2, 'gap_mm': 0.4}, scale_labels=['DRY', 'WET'], function='effect wet / dry mix')
add(id='mixer.fx_beats', section='mixer', type='encoder', name='Beats multiplier', manual_ref='15', x=PX(209.28), y=PY(113.67), dia=11.5, skirt_dia=13.6, h=KNOB_H,
    shape='round', style='encoder_small', light=None, label=None, sublabel=None, function='effect rate / time division', notes='endless, no pointer')
add(id='mixer.tap', section='mixer', type='button', name='Tap BPM', manual_ref='16', x=PX(199.11), y=PY(125.07), w=PL(5.76), d=PL(4.47), hole={'w': PL(5.76) + 1.6, 'd': PL(4.47) + 1.6},
    h=1.6, shape='rounded_rect', style='framed', light=WHITE, cap_text='TAP', label=None, sublabel=None, function='tap a tempo (4+ presses)', shift_fn='reset to the track BPM',
    conf=conf(h='est'))
for txt, xp, yp in (('HPF', 189.00, 133.9), ('LPF', 199.08, 133.9), ('FLANGER', 209.19, 133.9), ('ECHO', 189.00, 140.5), ('REVERB', 199.08, 140.5), ('PHASER', 209.19, 140.5)):
    c = add(id=f'mixer.fx_{txt.lower()}', section='mixer', type='button', name=f'FX select: {txt.title()}', manual_ref='17', x=PX(xp), y=PY(yp), w=PL(6.87), d=PL(4.65),
            hole={'w': PL(6.87) + 1.4, 'd': PL(4.65) + 1.4}, h=1.6, shape='rounded_rect', style='framed', light=WHITE, cap_text=txt, label=None, sublabel=None,
            function=f'select the {txt.lower()} software effect', conf=conf(h='est'))
    if txt in ('LPF', 'REVERB'):
        c['conf'] = conf(pos='drw', size='drw', h='est', tp=0.6); c['notes'] = 'under callout 17 on the drawing: placed by the row and column of its neighbours'
for n, x0, x1 in ((1, 183.72, 194.88), (2, 203.3, 214.4)):
    add(id=f'mixer.fx_paddle_{n}', section='mixer', type='paddle_lever', name=f'FX on / off / hold paddle, {"left" if n == 1 else "right"}', manual_ref='18',
        x=PX((x0 + x1) / 2), y=PY((151.2 + 168.84) / 2), w=PL(6.84), d=11.4, h=14.5, well={'w': PL(x1 - x0), 'd': PL(168.84 - 151.2)},
        cap={'color': '#3a3b3f', 'finish': 'dark grey lever in a black well (real photo; the software partner top render shows it lighter)'}, positions=['up: latch on', 'centre: off', 'down: momentary'],
        shape='paddle', style='paddle_3pos', light=None, label=None, sublabel=None, function='three-position FX switch', conf=conf(size='drw', h='est', ts=0.8, th=2.0))
add(id='mixer.cue_gain', section='mixer', type='knob', name='Cue gain (headphone volume)', manual_ref='12', x=PX(199.08), y=PY(180.12), dia=11.5, skirt_dia=13.6, top_dia=7.0, h=KNOB_H,
    shape='round', style='knob_pointer', light=None, label=None, sublabel='CUE GAIN', sublabel_gap_mm=3.4, legend_mm=2.2, scale={'ticks': 2, 'gap_mm': 0.4}, scale_labels=['MIN', 'MAX'],
    function='headphone volume')
add(id='mixer.cue_mix', section='mixer', type='knob', name='Cue mix', manual_ref='13', x=PX(199.08), y=PY(193.68), dia=11.5, skirt_dia=13.6, top_dia=7.0, h=KNOB_H,
    shape='round', style='knob_pointer', light=None, label=None, sublabel='CUE MIX', sublabel_gap_mm=3.4, legend_mm=2.2, scale={'ticks': 2, 'gap_mm': 0.4}, scale_labels=['CUE', 'PGM'],
    function='headphones: cue to program blend')
for side_, x0, x1 in (('l', 184.74, 187.41), ('r', 210.78, 213.48)):
    mx = PX((x0 + x1) / 2)
    add(id=f'mixer.meter_{side_}', section='mixer', type='led_meter', name=f'Main output meter, {"left" if side_ == "l" else "right"}', manual_ref='10',
        x=mx, y=PY((180.18 + 200.16) / 2), w=PL(x1 - x0), d=PL(200.16 - 180.18), h=0.4, orientation='vertical',
        leds={'count': 5, 'pitch': PL(3.9), 'y0': PY(182.37), 'w': PL(1.2), 'd': PL(2.82), 'shape': 'rect', 'colors': [WHITE, RED, RED, RED, RED], 'lit': 5},
        light='5 segments: top white, four red (software partner top render)', label=None, sublabel=None, function='level of the main output', conf=conf(h='est'))
XF = PX(199.17)
add(id='mixer.crossfader', section='mixer', type='crossfader', name='Crossfader', manual_ref='11', x=PX(186.51), y=PY(214.8),
    slot={'y': PY(214.8), 'x0': PX(185.1), 'x1': PX(213.2), 'w': 2.36}, travel_mm=45.3, travel_source=V(45.3, 'drw', P4, 'printed end marks 186.51 and 211.83 pt, centre 199.17 pt; not published'),
    cap={'w': 9.0, 'd': 19.5, 'h': 15.0, 'color': '#1d1e21', 'finish': 'black fin cap, white index line', 'shape': 'fin'},
    h=15.0, shape='slot', style='crossfader_45', light=None, label=None, sublabel=None, orientation='horizontal',
    function='blend the A and B sides (channels are assigned on the front face)', notes='cap placed at the left stop, as on the drawing and the maker renders')

# ---------------- printed layer ----------------
prints = [
    {'id': 'mixer.plate_l', 'kind': 'printed_line', 'rect': [PX(145.77) - 0.25, 1.4, PX(145.77) + 0.25, D - 1.4], 'color': '#0c0c0d', 'note': 'seam where the mixer plate meets the left deck plate'},
    {'id': 'mixer.plate_r', 'kind': 'printed_line', 'rect': [PX(252.42) - 0.25, 1.4, PX(252.42) + 0.25, D - 1.4], 'color': '#0c0c0d'},
    {'id': 'mixer.instant_doubles_l', 'kind': 'printed_text', 'rect': [268.1, 7.4, 281.3, 13.8], 'text': ['\u2022\u2022 INSTANT', 'DOUBLES'], 'color': LEG, 'text_size': 1.6, 'src': SER_T, 'c': 'photo'},
    {'id': 'mixer.instant_doubles_r', 'kind': 'printed_text', 'rect': [315.8, 7.4, 329.0, 13.8], 'text': ['\u2022\u2022 INSTANT', 'DOUBLES'], 'color': LEG, 'text_size': 1.6, 'src': SER_T, 'c': 'photo'},
    {'id': 'mixer.load_l_text', 'kind': 'printed_text', 'rect': [269.42, 25.91, 278.33, 28.59], 'text': '\u2022 LOAD', 'color': LEG, 'text_size': 2.0},
    {'id': 'mixer.load_r_text', 'kind': 'printed_text', 'rect': [317.49, 25.91, 326.29, 28.59], 'text': '\u2022 LOAD', 'color': LEG, 'text_size': 2.0},
    {'id': 'mixer.browse_text', 'kind': 'printed_text', 'rect': [291.2, 31.81, 305.8, 34.93], 'text': 'BROWSE', 'color': LEG, 'text_size': 2.6},
    {'id': 'mixer.browse_rule', 'kind': 'printed_line', 'rect': [269.9, 37.2, 328.2, 37.55], 'color': LEG, 'note': 'rule under BROWSE that dips in the middle (drawn straight here)', 'src': SER_T, 'c': 'photo'},
    {'id': 'mixer.fx_title', 'kind': 'printed_text', 'rect': [295.82, 49.3, 301.4, 53.59], 'text': 'FX', 'color': LEG, 'text_size': 3.6},
    {'id': 'mixer.beats_text', 'kind': 'printed_text', 'rect': [312.77, 61.53, 320.71, 63.9], 'text': 'BEATS', 'color': LEG, 'text_size': 2.1},
    {'id': 'mixer.fx_select', 'kind': 'printed_text', 'rect': [291.63, 107.03, 305.26, 109.39], 'text': 'FX SELECT', 'color': LEG, 'text_size': 2.0},
    {'id': 'mixer.fx_select_bracket_l', 'kind': 'printed_line', 'rect': [271.5, 108.0, 290.2, 108.35], 'color': LEG},
    {'id': 'mixer.fx_select_bracket_r', 'kind': 'printed_line', 'rect': [306.8, 108.0, 325.5, 108.35], 'color': LEG},
    {'id': 'mixer.fx_select_tick_l', 'kind': 'printed_line', 'rect': [271.5, 105.8, 271.85, 108.35], 'color': LEG},
    {'id': 'mixer.fx_select_tick_r', 'kind': 'printed_line', 'rect': [325.15, 105.8, 325.5, 108.35], 'color': LEG},
    {'id': 'mixer.paddle_hold', 'kind': 'printed_text', 'rect': [295.28, 122.37, 301.83, 124.73], 'text': 'HOLD', 'color': LEG, 'text_size': 2.0},
    {'id': 'mixer.paddle_on', 'kind': 'printed_text', 'rect': [296.3, 145.4, 300.8, 147.6], 'text': 'ON', 'color': LEG, 'text_size': 2.0, 'src': SER_T, 'c': 'photo'},
    {'id': 'mixer.meter_window_l', 'kind': 'recess', 'rect': [PX(184.74), PY(180.18), PX(187.41), PY(200.16)], 'r': 0.6, 'color': '#09090a'},
    {'id': 'mixer.meter_window_r', 'kind': 'recess', 'rect': [PX(210.78), PY(180.18), PX(213.48), PY(200.16)], 'r': 0.6, 'color': '#09090a'},
    {'id': 'mixer.xfader_lines', 'kind': 'printed_lines', 'x': [PX(186.51), XF, PX(211.83)], 'y': [PY(209.2), PY(220.4)], 'color': LEG, 'line_mm': 0.4},
    {'id': 'mixer.partner_logo', 'kind': 'brand_mark', 'rect': [PX(199.14 - 9.24), PY(172.47 - 2.19), PX(199.14 + 9.24), PY(172.47 + 2.19)], 'note': 'software partner wordmark; leave blank'},
    {'id': 'deck_left.maker_logo', 'kind': 'brand_mark', 'rect': [PX(65.76), PY(88.62), PX(104.64), PY(95.34)], 'note': 'maker wordmark at the top of the left deck; leave blank'},
    {'id': 'deck_left.mic_frame', 'kind': 'printed_frame', 'rect': [PX(112.26), PY(88.8), PX(142.8), PY(102.0)], 'r': 1.4, 'color': LEG, 'line_mm': 0.35},
    {'id': 'deck_left.mic1_text', 'kind': 'printed_text', 'rect': [145.4, 8.9, 152.5, 10.9], 'text': 'MIC 1', 'color': LEG, 'text_size': 1.7, 'src': SER_T, 'c': 'photo'},
    {'id': 'deck_left.line_text', 'kind': 'printed_text', 'rect': [146.14, 22.48, 151.61, 24.73], 'text': 'LINE', 'color': LEG, 'text_size': 1.8},
    {'id': 'deck_right.booth_main_frame', 'kind': 'printed_frame', 'rect': [PX(335.46), PY(88.8), PX(361.98), PY(102.06)], 'r': 1.4, 'color': LEG, 'line_mm': 0.35},
    {'id': 'deck_right.booth_main_bar', 'kind': 'printed_box', 'rect': [PX(348.69 - 13.17), PY(100.89 - 1.05), PX(348.69 + 13.17), PY(100.89 + 1.05)], 'r': 0.6, 'color': LEG},
    {'id': 'deck_right.booth_text', 'kind': 'printed_text', 'rect': [550.3, 27.6, 559.4, 31.0], 'text': 'BOOTH', 'color': '#1c1c1e', 'text_size': 2.0},
    {'id': 'deck_right.main_text', 'kind': 'printed_text', 'rect': [574.0, 27.6, 581.8, 31.0], 'text': 'MAIN', 'color': '#1c1c1e', 'text_size': 2.0},
    {'id': 'deck_right.four_deck', 'kind': 'printed_text', 'rect': [438.52, 14.0, 531.98, 17.97], 'text': 'FOUR DECK PROFESSIONAL DJ CONTROLLER', 'color': LEG, 'text_size': 3.0},
    {'id': 'deck_right.model_name', 'kind': 'brand_mark', 'rect': [554.7, 198.4, 581.4, 214.9], 'note': 'model name above the LOOP key; leave blank', 'src': SER_T, 'c': 'photo'},
]
# channel number boxes under the faders: 3 1 2 4
for ch, xp in ((3, 154.17), (1, 172.23), (2, 226.41), (4, 244.02)):
    h2 = PL(4.26) / 2; cx, cy = PX(xp), PY(214.77)
    prints.append({'id': f'mixer.channel_{ch}_box', 'kind': 'printed_frame', 'rect': [round(cx - h2, 2), round(cy - h2, 2), round(cx + h2, 2), round(cy + h2, 2)], 'r': 0.8, 'color': LEG, 'line_mm': 0.45})
    prints.append({'id': f'mixer.channel_{ch}_num', 'kind': 'printed_text', 'rect': [round(cx - h2, 2), round(cy - h2, 2), round(cx + h2, 2), round(cy + h2, 2)], 'text': str(ch), 'color': LEG, 'text_size': 3.4})
deck_prints = [
    {'id': 'deck_left.jog_recess', 'kind': 'recess_ring', 'centre': [PX(84.57), PY(144.54)], 'r0': 76.3, 'r1': 81.9, 'color': '#121213'},
    {'id': 'deck_left.pitch_minus', 'kind': 'printed_text', 'rect': [168.6, 60.3, 173.6, 62.0], 'text': '-%', 'color': LEG, 'text_size': 1.7, 'src': SER_T, 'c': 'photo'},
    {'id': 'deck_left.pitch_plus', 'kind': 'printed_text', 'rect': [168.6, 160.8, 173.6, 162.5], 'text': '+%', 'color': LEG, 'text_size': 1.7, 'src': SER_T, 'c': 'photo'},
    {'id': 'deck_left.pitch_bend', 'kind': 'printed_text', 'rect': [179.08, 178.7, 194.53, 181.06], 'text': 'PITCH BEND', 'color': LEG, 'text_size': 2.0},
    {'id': 'deck_left.pitch_range', 'kind': 'printed_text', 'rect': [PX(132.72) - 4.5, 192.6, PX(132.72) + 4.5, 198.2], 'text': ['PITCH', 'RANGE'], 'color': SHIFT_RED, 'text_size': 1.5, 'src': SER_T, 'c': 'photo'},
    {'id': 'deck_left.key_lock', 'kind': 'printed_text', 'rect': [PX(140.55) - 4.5, 192.6, PX(140.55) + 4.5, 198.2], 'text': ['KEY', 'LOCK'], 'color': SHIFT_RED, 'text_size': 1.5, 'src': SER_T, 'c': 'photo'},
]
for i, (sub, tag) in enumerate((('PITCH PLAY', 'PNT'), ('ROLL', 'PRO'), ('SLICER', 'PRO'), ('SCRATCH BANKS', 'PRO'))):
    kx = PX((61.89, 77.01, 92.16, 107.25)[i]); wt = round(len(sub) * 1.05, 2); tot = wt + 0.6 + 4.4; x0 = round(kx - tot / 2, 2); y = PY(199.02)
    deck_prints.append({'id': f'deck_left.mode_sub_{i+1}', 'kind': 'printed_text', 'rect': [x0, round(y - 0.9, 2), round(x0 + wt, 2), round(y + 0.9, 2)], 'text': sub, 'color': SHIFT_RED, 'text_size': 1.5})
    deck_prints.append({'id': f'deck_left.mode_tag_{i+1}', 'kind': 'printed_box', 'rect': [round(x0 + wt + 0.6, 2), round(y - 1.1, 2), round(x0 + tot, 2), round(y + 1.1, 2)], 'r': 0.3,
                        'color': SHIFT_RED, 'text': tag, 'text_color': '#ffffff', 'text_size': 1.4})
for p in deck_prints:
    prints.append(p)
    q = json.loads(json.dumps(p)); q['id'] = p['id'].replace('deck_left', 'deck_right')
    if 'rect' in q: q['rect'] = [round(q['rect'][0] + DX, 2), q['rect'][1], round(q['rect'][2] + DX, 2), q['rect'][3]]
    if 'centre' in q: q['centre'] = [round(q['centre'][0] + DX, 2), q['centre'][1]]
    prints.append(q)
# knob scale end labels, measured on the drawing (offsets from each knob centre, in mm)
SCALE_TXT = []
def scale_pair(cx, cy, a, b, dxa=-5.8, dxb=6.85, dy=8.85, wa=3.6, wb=4.2):
    SCALE_TXT.append(([round(cx + dxa - wa / 2, 2), round(cy + dy - 0.8, 2), round(cx + dxa + wa / 2, 2), round(cy + dy + 0.8, 2)], a))
    SCALE_TXT.append(([round(cx + dxb - wb / 2, 2), round(cy + dy - 0.8, 2), round(cx + dxb + wb / 2, 2), round(cy + dy + 0.8, 2)], b))
for c in controls:
    if c['type'] == 'knob' and c.get('scale_labels') and not c['id'].startswith('mixer.filter'):
        a, b = c['scale_labels']
        a = '-\u221e' if a == '-inf' else a
        if c['id'].startswith('deck_right.') or c['id'].startswith('deck_left.'):
            scale_pair(c['x'], c['y'], a, b, dxa=-6.7, dxb=6.7, dy=9.3)
        elif a == '-\u221e':
            scale_pair(c['x'], c['y'], a, b, dxa=-5.7, dxb=6.5, dy=8.7, wa=2.7, wb=4.9)
        elif c['id'] in ('mixer.cue_gain', 'mixer.cue_mix', 'mixer.fx_wet_dry'):
            scale_pair(c['x'], c['y'], a, b, dxa=-6.4, dxb=6.4, dy=7.2 if c['id'] != 'mixer.fx_wet_dry' else 8.95)
        else:
            scale_pair(c['x'], c['y'], a, b)
    if c['id'].startswith('mixer.filter'):
        scale_pair(c['x'], c['y'], 'LO', 'HI', dxa=-7.0, dxb=7.0, dy=10.0, wa=2.4, wb=2.0)
for i, (r, t) in enumerate(SCALE_TXT):
    prints.append({'id': f'scale_text_{i+1}', 'kind': 'printed_text', 'rect': r, 'text': t, 'color': LEG, 'text_size': 1.35})

# ---------------- faces (p.7) ----------------
FX7 = lambda pt: round((pt - 29.01) * S7, 2)
FACE_CONF = {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.6, 'size': 0.5}}
front_panel = [
    {'id': 'front.phones_6_35', 'name': 'Headphone output, 1/4 in (6.35 mm) TRS', 'type': 'socket', 'manual_ref': 'front 1', 'x': 57.8, 'z': 17.0, 'dia': 10.6,
     'style': 'jack_6_35', 'label': 'headphones icon', 'print_label': False},
    {'id': 'front.phones_3_5', 'name': 'Headphone output, 1/8 in (3.5 mm) TRS', 'type': 'socket', 'manual_ref': 'front 1', 'x': 73.1, 'z': 16.9, 'dia': 7.4,
     'protrude': 0.6, 'style': 'jack_3_5', 'label': 'headphones icon', 'print_label': False},
]
for ch, x in ((3, 218.1), (1, 250.2), (2, 346.8), (4, 378.9)):
    front_panel.append({'id': f'front.xfader_assign_{ch}', 'name': f'Crossfader assign, channel {ch} (A / OFF / B)', 'type': 'switch', 'manual_ref': 'front 2', 'x': x, 'z': 30.1,
                        'w': 12.4, 'hgt': 8.5, 'protrude': 3.0, 'shape': 'slide', 'style': 'slide_3pos', 'position': 0,
                        'positions': ['A (left side of the crossfader)', 'OFF (bypass, straight to the program mix)', 'B (right side)'],
                        'label': 'A OFF B', 'print_label': False, 'notes': 'slide switch in a rounded bezel 7.02 x 4.8 pt; sits under its channel strip'})
front_panel += [
    {'id': 'front.mic2_in', 'name': 'Mic 2 input, 1/4 in (6.35 mm) TS', 'type': 'socket', 'manual_ref': 'front 3', 'x': 494.0, 'z': 16.1, 'dia': 10.8, 'style': 'jack_6_35',
     'label': 'MIC 2', 'print_label': False},
    {'id': 'front.mic2_level', 'name': 'Mic 2 level', 'type': 'knob', 'manual_ref': 'front 4', 'x': 516.3, 'z': 17.0, 'dia': 11.2, 'protrude': 8.8, 'style': 'knob_pointer',
     'label': 'LEVEL', 'print_label': False, 'notes': 'front knobs reach 232.86 pt on the top drawing: 8.8 mm in front of the face'},
    {'id': 'front.mic2_tone', 'name': 'Mic 2 tone', 'type': 'knob', 'manual_ref': 'front 5', 'x': 539.3, 'z': 17.0, 'dia': 11.2, 'protrude': 8.8, 'style': 'knob_pointer',
     'label': 'TONE', 'print_label': False},
]
rear_panel = [
    {'id': 'rear.power', 'name': 'Power button', 'type': 'button', 'manual_ref': 'rear 1', 'x_rear_view': 54.6, 'z': 17.0, 'dia': 7.5, 'bezel_dia': 12.3, 'protrude': 2.0,
     'style': 'metal_bezel rubber', 'label': 'POWER', 'print_label': False, 'notes': 'grey push button in a round bezel'},
    {'id': 'rear.dc_in', 'name': 'Power input, 12 V DC 2 A centre-positive', 'type': 'socket', 'manual_ref': 'rear 2', 'x_rear_view': 68.9, 'z': 17.0, 'dia': 9.3, 'hgt': 11.4,
     'style': 'dc_in', 'label': 'DC IN 12V 2.0A', 'print_label': False},
    {'id': 'rear.cable_restraint', 'name': 'Cable restraint (knurled post for the adapter cable)', 'type': 'terminal', 'manual_ref': 'rear 3', 'x_rear_view': 83.2, 'z': 16.6,
     'dia': 8.0, 'protrude': 9.5, 'style': 'cable_restraint', 'print_label': False,
     'notes': 'stands 9.5 mm out of the rear face on the top drawing (79.08-84.4 pt); light grey in the maker rear render'},
    {'id': 'rear.usb_b', 'name': 'USB-B (MIDI and audio)', 'type': 'socket', 'manual_ref': 'rear 4', 'x_rear_view': 100.3, 'z': 17.0, 'w': 12.8, 'hgt': 11.35,
     'opening': {'w': 8.45, 'hgt': 7.78}, 'style': 'usb_b', 'label': 'USB', 'print_label': False},
    {'id': 'rear.main_out_r', 'name': 'Main output R, XLR balanced', 'type': 'socket', 'manual_ref': 'rear 5', 'x_rear_view': 123.3, 'z': 24.0, 'dia': 22.4, 'socket_dia': 16.4,
     'style': 'xlr_male', 'label': 'RIGHT', 'print_label': False, 'notes': 'flange screws on the diagonal'},
    {'id': 'rear.main_out_l', 'name': 'Main output L, XLR balanced', 'type': 'socket', 'manual_ref': 'rear 5', 'x_rear_view': 153.6, 'z': 24.0, 'dia': 22.4, 'socket_dia': 16.4,
     'style': 'xlr_male', 'label': 'LEFT', 'print_label': False},
    {'id': 'rear.booth_r', 'name': 'Booth output R (RCA, red)', 'type': 'socket', 'manual_ref': 'rear 6', 'x_rear_view': 186.4, 'z': 19.3, 'dia': 8.2, 'protrude': 1.5,
     'style': 'rca_red', 'label': 'BOOTH', 'print_label': False},
    {'id': 'rear.booth_l', 'name': 'Booth output L (RCA, white)', 'type': 'socket', 'manual_ref': 'rear 6', 'x_rear_view': 201.5, 'z': 19.3, 'dia': 8.2, 'protrude': 1.5,
     'style': 'rca_white', 'label': 'BOOTH', 'print_label': False},
    {'id': 'rear.aux_r', 'name': 'Aux input R (RCA, red)', 'type': 'socket', 'manual_ref': 'rear 7', 'x_rear_view': 513.5, 'z': 27.9, 'dia': 8.2, 'protrude': 1.5,
     'style': 'rca_red', 'label': 'AUX', 'print_label': False},
    {'id': 'rear.aux_l', 'name': 'Aux input L (RCA, white)', 'type': 'socket', 'manual_ref': 'rear 7', 'x_rear_view': 528.6, 'z': 27.9, 'dia': 8.2, 'protrude': 1.5,
     'style': 'rca_white', 'label': 'AUX', 'print_label': False},
    {'id': 'rear.mic1_in', 'name': 'Mic 1 input, 1/4 in (6.35 mm) TS', 'type': 'socket', 'manual_ref': 'rear 8', 'x_rear_view': 547.6, 'z': 25.8, 'dia': 10.7,
     'style': 'jack_6_35', 'label': 'MIC 1', 'print_label': False},
]
for c in front_panel + rear_panel:
    c['surface'] = c['id'].split('.')[0]; c['conf'] = FACE_CONF; c['src'] = P7
    if c['surface'] == 'rear': c['x'] = round(W - c['x_rear_view'], 2)
REAR_RENDER_Z = {'rear.booth_r': 17.8, 'rear.booth_l': 17.8, 'rear.aux_r': 26.3, 'rear.aux_l': 26.3, 'rear.mic1_in': 27.6}
for c in rear_panel:
    if c['id'] in REAR_RENDER_Z:
        c['z_conflict'] = {'v': REAR_RENDER_Z[c['id']], 'c': 'photo', 'src': 'raw/photos-official/numark_NS4FX-Side-Back-Web.jpg',
                           'note': 'centre height on the maker rear elevation (orthographic fit 1.5719 px/mm, 9 points, 1.95 px rms); '
                                   'kept the p.7 vector value, recorded side by side'}
front_prints = [
    {'kind': 'brand_mark', 'rect_xz': [FX7(85.98), round((95.16 - 86.52) * S7, 2), FX7(138.3), round((95.16 - 77.52) * S7, 2)], 'note': 'maker wordmark left of centre; leave blank', 'src': P7},
    {'kind': 'brand_mark', 'rect_xz': [FX7(260.46), round((95.16 - 86.46) * S7, 2), FX7(296.04), round((95.16 - 78.06) * S7, 2)], 'note': 'software partner wordmark; leave blank', 'src': P7},
    {'kind': 'printed_line', 'rect_xz': [52.0, 25.85, 61.5, 26.2], 'color': LEG, 'note': 'bracket over the two headphone jacks with a headphone icon in the gap (icon not drawn)', 'src': P7},
    {'kind': 'printed_line', 'rect_xz': [70.0, 25.85, 79.0, 26.2], 'color': LEG, 'src': P7},
    {'kind': 'printed_text', 'x': 494.0, 'z': 26.1, 'text': 'MIC 2', 'size': 1.8, 'src': P7},
    {'kind': 'printed_text', 'x': 516.3, 'z': 26.1, 'text': 'LEVEL', 'size': 1.8, 'src': P7},
    {'kind': 'printed_text', 'x': 539.3, 'z': 26.1, 'text': 'TONE', 'size': 1.8, 'src': P7},
    {'kind': 'printed_text', 'x': 512.0, 'z': 10.3, 'text': 'MIN', 'size': 1.4, 'src': P7},
    {'kind': 'printed_text', 'x': 520.6, 'z': 10.3, 'text': 'MAX', 'size': 1.4, 'src': P7},
    {'kind': 'printed_text', 'x': 535.0, 'z': 10.3, 'text': 'LOW', 'size': 1.4, 'src': P7},
    {'kind': 'printed_text', 'x': 543.6, 'z': 10.3, 'text': 'HIGH', 'size': 1.4, 'src': P7},
]
for x in (218.1, 250.2, 346.8, 378.9):
    front_prints.append({'kind': 'printed_text', 'x': x, 'z': 24.1, 'text': 'A   OFF   B', 'size': 1.5, 'src': P7})
rv = lambda xr, z, t, s=1.8: {'kind': 'printed_text', 'x': round(W - xr, 2), 'x_rear_view': xr, 'z': z, 'text': t, 'size': s, 'src': P7}
rear_prints = [
    {'kind': 'recess', 'rect_xz_rear_view': [179.2, 12.05, 208.7, 26.55], 'r': 2.0, 'color': '#141416', 'note': 'recessed plate round the booth RCA pair (29.5 x 14.5 mm)', 'src': P7},
    {'kind': 'recess', 'rect_xz_rear_view': [506.4, 20.7, 535.7, 35.1], 'r': 2.0, 'color': '#141416', 'note': 'recessed plate round the aux RCA pair', 'src': P7},
    rv(54.6, 26.6, 'POWER'), rv(68.9, 33.8, 'DC IN'), rv(68.9, 30.2, '12V \u2393 2.0A', 1.4), rv(100.3, 27.4, 'USB'), rv(134.5, 33.8, 'RIGHT'), rv(159.7, 33.8, 'LEFT'),
    rv(138.5, 8.8, 'BALANCED OUTPUT', 1.6), rv(194.0, 28.7, 'BOOTH'), rv(521.0, 36.8, 'AUX'), rv(547.6, 36.8, 'MIC 1'),
    {'kind': 'brand_mark', 'rect_xz_rear_view': [round((166.56 - 28.95) * S7, 2), round((281.46 - 273.9) * S7, 2), round((229.08 - 28.95) * S7, 2), round((281.46 - 263.1) * S7, 2)],
     'note': 'maker wordmark, large, centre of the rear face; leave blank', 'src': P7},
    {'kind': 'brand_mark', 'rect_xz_rear_view': [round((267.48 - 28.95) * S7, 2), round((281.46 - 273.96) * S7, 2), round((309.96 - 28.95) * S7, 2), round((281.46 - 263.82) * S7, 2)],
     'note': 'software partner wordmark; leave blank', 'src': P7},
]
end_prints = lambda: [{'kind': 'brand_mark', 'rect_yz': [95.0, 24.0, 160.0, 34.0], 'note': 'maker wordmark on the end cheek (maker side render, about 5 mm)', 'src': NUM_L}]


def refs(raw):
    s = json.load(open(os.path.join(raw, 'sources.json')))
    rf = []
    for e in s:
        if not e.get('file'): continue
        d = {k: e.get(k) for k in ('file', 'url', 'page_url', 'kind', 'view', 'source_type', 'owner', 'pixels', 'notes')}
        d['file'] = 'raw/' + e['file']; rf.append(d)
    rl = [{k: e.get(k) for k in ('url', 'page_url', 'kind', 'owner', 'notes')} for e in s if not e.get('file')]
    return rf, rl


def main(dev):
    rf, rl = refs(os.path.join(dev, 'raw'))
    rl += [{'url': 'https://www.numark.com/product/ns4fx', 'kind': 'page', 'owner': 'Numark',
            'notes': 'saved as raw/pages/numark_product_ns4fx.txt; confirmed 59.7 x 27.4 x 6.1 cm, 3.0 kg, 6 FX with paddles, Serato DJ Lite included'}]
    d = {
        'schema_version': '1.1', 'id': 'ns4fx', 'generated': datetime.date.today().isoformat(),
        'identity': {
            'brand': 'Numark', 'model': 'NS4FX', 'library_id': 'numark-ns4fx', 'item_no': V('NS4FX', 'pub', 'raw/pages/retailer_gear4music_new.txt', 'Product Code: NS4FX; the manual writes "NS4 FX"'),
            'maker': 'Numark (inMusic Brands)', 'category': 'controller', 'status': 'current', 'decks': 4,
            'deck_layers': '2 hardware decks; the Layer key switches deck A between software layers 1 / 3 and deck B between 2 / 4', 'mixer_channels': 4,
            'channel_order': 'mixer strips from the left: 3, 1, 2, 4 (printed number boxes under the faders)',
            'year_released': V(2022, '3p', 'raw/pages/news_getinthemix.txt', '22 April 2022 "Numark has just released"; reviews dated 21 April 2022 (Digital DJ Tips, Crossfader) and 25.04.2022 (bonedo)'),
            'naming': 'Show as "in the style of a 4-deck DJ controller"; never as the maker\'s or as affiliated.',
            'variants': [],
            'relatives': [V('Mixtrack Platinum FX: "a bigger take on" it, with the same kind of jogs, faders, FX paddles and loop keys; lighter grey and white-lit pads on the NS4FX',
                            '3p', DDT, '"essentially a bigger take on the popular Mixtrack Platinum FX"; "the NS4FX is lighter grey, and the pads glow white, not red"')]},
        'coordinate_system': {
            'units': 'mm', 'top': 'origin at the rear-left corner of the body outline seen from above, DJ at the bottom; x right, y toward the DJ',
            'front': 'x as on top, z up from the desk', 'rear': 'x in the top frame; x_rear_view = 597 - x is from the viewer\'s left looking at the back; z up from the desk',
            'left_panel': 'y as on top (from the rear edge), z up from the desk', 'right_panel': 'y as on top (from the rear edge), z up from the desk',
            'heights': f'h is height above the top face; the top face is {TOPZ} mm above the desk'},
        'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party (saved page in raw/pages)',
                            'drw': 'measured on the maker\'s to-scale vector drawings (User Guide v1.3 p.4 top, p.7 front and rear), scaled so the body width is the published 597 mm',
                            'photo': 'measured on a maker render or photo scaled by a published size', 'est': 'estimate', 'mem': 'model memory, not checked'},
        'body': {
            'published': {
                'width_mm': V(597, 'pub', P42), 'depth_mm': V(274, 'pub', P42), 'height_mm': V(61, 'pub', P42, '23.5 x 10.8 x 2.4 in / 59.7 x 27.4 x 6.1 cm'),
                'weight_kg': V(3.0, 'pub', P42, '6.6 lb'),
                'conflicts': [
                    'Depth 274 mm is the overall depth: body outline 256.5 mm on the drawing, plus the rear cable restraint (9.7 mm behind) and the front Mic 2 knobs (8.8 mm in front) = 275.0 mm.',
                    'Height 61 mm: top face 40.95 mm + browse knob 18.9 mm = 59.8 mm on the p.7 front elevation (59.7 on the maker front render); 1.2 mm short of the published 61 mm.',
                    'Digital DJ Tips rounds to 60 x 27 x 6 cm and 3 kg; DJ Life says "around 23 inches wide" and "just over 6.5 pounds"; none conflict with the maker figures.',
                    'Guitar Center 26.25 x 17 x 4.5 in (search snippet only, not saved) is the packed size; ignored (raw/NOT-FOUND.md).']},
            'measured': {
                'top_face_width_mm': V(597.0, 'pub', P4, 'the drawing is scaled so the outline width equals the published width (333.84 pt)'),
                'body_outline_depth_mm': V(D, 'drw', P4, '143.43 pt x 1.788282 mm/pt (84.51-227.94 pt)'),
                'depth_overall_mm': V(275.0, 'drw', P4, 'cable restraint top at 79.08 pt to the front Mic 2 knobs at 232.86 pt'),
                'top_face_above_desk_mm': V(TOPZ, 'drw', P7, 'front and rear elevations agree; Serato front render 40.9'),
                'top_face_inset_mm': V(3.7, 'drw', P7, 'the top face line (31.14-364.62 pt on p.7) is 3.7 mm inside the end cheeks on each side; on p.4 the top plate inner lines sit 1.4-2.8 mm inside the outline'),
                'upper_shell_mm': {'z0': 18.2, 'z1': TOPZ, 'c': 'drw', 'src': P7, 'note': 'full-width upper shell; its ends (cheeks) run from z 18.25 to 39.46 and stand about 3.7 mm proud of the top face edge'},
                'lower_body_mm': {'z0': FOOT, 'z1': 18.2, 'c': 'drw', 'src': P7,
                                  'end_sweep_x_by_z': [[18.2, 4.3], [16.0, 6.5], [13.0, 10.5], [10.0, 16.0], [7.0, 23.5], [4.5, 32.0], [2.1, 45.6]],
                                  'note': 'the lower body sweeps in at both ends along a curve (p.7 front and rear agree: 31.44,84.84 to 54.78,93.96 pt); the front and rear faces run straight down to the feet line'},
                'feet_height_mm': V(FOOT, 'drw', P7, '1.14 pt; Serato front render 2.3'), 'tallest_part_above_top_mm': V(18.9, 'drw', P7, 'browse knob (61.32 pt); other knobs 17.2 (62.28 pt), jog top 16.65 (62.58 pt); the Serato front render reads 18.8 / 16.6 / 15.1'),
                'corner_radius_mm': V(4.3, 'drw', P4, 'about 2.4 pt'),
                'scale_checks': [
                    'Pitch fader printed scale: 119.34-175.23 pt = 99.95 mm; bonedo "zehn cm" (100 mm), 0.05 %.',
                    'Overall depth: cable restraint (79.08 pt) to front Mic 2 knobs (232.86 pt) = 274.9 mm; published 274 mm, 0.3 %.',
                    'Jog crown 85.3-85.8 pt = 152.5-153.4 mm; published 6 in (152.4 mm).',
                    'Jog flat top: 77.1 pt on p.4 = 137.9 mm; 77.88 pt on p.7 (own scale) = 137.7 mm: the two pages agree at 0.15 %.',
                    'Aspect ratio of the body outline: 2.3260 on the drawing, 2.3264 on the maker orthographic top render, 2.3325 on the Serato top-down render.',
                    'Front face: the crossfader-assign switches (p.7) sit at x 218.1 / 250.2 / 346.8 / 378.9 mm, the channel strips (p.4) at 218.2 / 250.3 / 346.8 / 378.8 mm.',
                    'Circles on the drawing are round (91.62 x 91.68 pt): no x/y stretch.',
                    'Right deck = left deck moved 218.88 pt (391.42 mm) to the right: a translation, not a mirror.',
                    'Heights on the p.7 front elevation: top face 40.95, knob tops 58.13, browse 59.83, jog 57.60 mm above the desk.']},
            'silhouette_top': {'shape': 'rounded rectangle', 'corner_radius_mm': V(4.3, 'drw', P4), 'outline_mm': [[0, 0], [W, 0], [W, D], [0, D]],
                               'edge_bevel_mm': V(2.1, 'drw', P4, 'inner lines of the top edge at 1.4-2.8 mm'),
                               'extras': 'rear: cable restraint 9.5 mm, RCA jacks about 5 mm, mic 1 jack; front: Mic 2 knobs 8.8 mm'},
            'modules': [
                {'id': 'deck_left', 'rect': [0, 0, PX(145.77), D], 'color': '#4f4b47', 'note': 'brushed warm grey deck plate (colour sampled on the real photo bonedo_12)'},
                {'id': 'mixer', 'rect': [PX(145.77), 0, PX(252.42), D], 'color': '#54504c', 'note': 'separate mixer plate between seams at 145.77 and 252.42 pt'},
                {'id': 'deck_right', 'rect': [PX(252.42), 0, W, D], 'color': '#4f4b47', 'note': 'the right deck is the left deck moved 391.42 mm to the right, not mirrored'}],
            'seams': [{'x': PX(145.77), 'y0': 1.4, 'y1': D - 1.4, 'width_mm': 0.5, 'c': 'drw', 'note': 'mixer plate meets the deck plate'},
                      {'x': PX(252.42), 'y0': 1.4, 'y1': D - 1.4, 'width_mm': 0.5, 'c': 'drw'},
                      {'note': 'upper shell meets the lower body at z = 18.2 mm', 'c': 'drw', 'src': P7}],
            'end_caps': {'note': 'no separate end caps: the upper shell ends in cheeks 3.7 mm proud of the top face, from z 18.25 to 39.46', 'c': 'drw', 'src': P7},
            'feet': {'count': 6, 'shape': 'square rubber pads', 'size_mm': V([26.5, 26.5], 'photo', BON9, 'underside photo, homography on the body corners; p.7 shows 26-27 mm wide'),
                     'height_mm': V(FOOT, 'drw', P7),
                     'centres_mm': [{'x': 70.0, 'y': 25.3}, {'x': 298.5, 'y': 25.3}, {'x': 527.0, 'y': 25.3}, {'x': 70.0, 'y': 230.6}, {'x': 298.5, 'y': 230.6}, {'x': 527.0, 'y': 230.6}],
                     'conf': {'pos': 'photo', 'tol_mm': {'pos': 3.0}}, 'src': P7 + '; ' + BON9,
                     'note': 'x: average of p.7 (73.4 / 298.5 / 523.7) and the underside photo (67 / 297 / 531); y from the underside photo'},
            'underside': {'c': 'photo', 'src': BON9, 'note': 'about 20 screws, a central rating label (FCC / CE / UKCA, 12 V 2.0 A, made in China), an embossed maker logo, '
                          'two angled ends where the lower body sweeps in; not modelled beyond the feet'},
            'top_plate_finish': 'grey brushed plates (lighter grey than the sister 2-deck family), slightly lighter mixer plate; legends white, shift functions red',
            'engine': {'body_color': '#151517', 'face_color': '#18181a', 'top_color': '#4f4b47', 'legend_color': LEG, 'legend_dim_color': '#b4b6ba',
                       'top_roughness': 0.6, 'top_metalness': 0.2, 'body_roughness': 0.78}},
        'materials': [
            {'part': 'housing (upper shell and lower body)', 'material': V('plastic', '3p', BON, '"besteht komplett aus schwarzem Hartplastik"'),
             'finish': 'matte black, fine texture', 'color': '#151517'},
            {'part': 'deck and mixer plates', 'material': V('plastic with a brushed-metal look', '3p', 'raw/pages/review_djlife.txt', '"construction is predominantly plastic"'),
             'finish': 'brushed warm grey', 'color': '#4f4b47', 'note': 'reviewers call it lighter grey than the Mixtracks (Digital DJ Tips, Recordcase, MusicalAdvice)'},
            {'part': 'jog wheels', 'material': V('plastic crown, capacitive top', 'pub', P5), 'finish': 'dark crown with 27 tear-drop grooves, silver ring, black record-groove top, round display',
             'color': '#2a2b2e', 'note': 'Digital DJ Tips calls them weighted jogs'},
            {'part': 'performance pads', 'material': V('rubber', 'est', None), 'finish': 'dark centre, translucent rim lit white', 'color': '#1c1c1e', 'rim_color': '#e8e9ec',
             'light': V('white only, not RGB', '3p', DDT, '"the pads glow white, not red"')},
            {'part': 'transport keys (sync, cue, play)', 'material': V('rubber', 'photo', BON12), 'finish': 'black with coloured legends (red, green play icon)', 'color': '#141416'},
            {'part': 'layer and shift keys', 'material': V('plastic, silver-grey dome', 'photo', SER_T), 'finish': 'satin silver with red legends', 'color': '#9a9ca0'},
            {'part': 'knobs', 'material': V('hard plastic', '3p', BON, '"Die Potikappen sind aus festem Plastik"'), 'finish': 'black ribbed, white pointer; filter knobs with a silver top',
             'color': '#1a1a1b'},
            {'part': 'fader caps', 'material': V('plastic', 'est', None), 'finish': 'black, white index line', 'color': '#1d1e21'},
            {'part': 'FX paddles', 'material': V('plastic', 'photo', BON12), 'finish': 'dark grey levers in black wells (lighter grey in the Serato render)', 'color': '#3a3b3f'},
            {'part': 'feet', 'material': V('rubber', 'photo', BON9), 'finish': 'black', 'color': '#0f0f10'}],
        'specs': {
            'software': [V('Serato DJ Lite (included)', 'pub', NUMP), V('Serato DJ Pro (paid upgrade, unlocked)', 'pub', NUMP),
                         V('VirtualDJ (documented mapping)', '3p', 'raw/pages/virtualdj_ns4fx_ns4fx.txt'), V('djay Pro AI (listed hardware)', '3p', 'raw/pages/djay_hardware_page_algoriddim.txt'),
                         V('Mixxx (community mapping)', '3p', 'raw/pages/mixxx_manual_ns4fx.txt')],
            'decks': 4, 'channels': 4,
            'pads': V('16 rubber pads, 8 per deck in 2 rows of 4, lit white only', 'pub', P5),
            'pad_size_mm': V([round(PL(12.45), 1), round(PL(8.4), 1)], 'drw', P4, 'outer rim; dark centre 20.2 x 13.1 mm'),
            'pad_modes': V('Cue / Pitch Play, Auto Loop / Roll, Fader Cuts / Slicer, Sampler / Scratch Banks (second modes need Serato DJ Pro); with DJ Lite the bottom row is Stutter, previous track, search back, search forward', 'pub', P5),
            'jog': {'touch': 'capacitive top', 'diameter_mm': [V(152.4, 'pub', NUMP, '6-inch'), V(152.5, 'drw', P4, 'crown at the panel; flat top 137.9 mm')],
                    'display': V('round display in the centre of each jog: deck, BPM, pitch, key lock, time and position', 'pub', P6)},
            'faders': {'pitch_mm': V(100, '3p', BON, '"zehn cm langem Pitchfader"; 99.95 mm printed scale'), 'pitch_ranges': V('8 / 16 / 50 %', '3p', BON),
                       'channel_mm': V(45.1, 'drw', P4, 'not published'), 'crossfader_mm': V(45.3, 'drw', P4, 'not published')},
            'fx': V('6 software effects on keys (HPF, LPF, Flanger, Echo, Reverb, Phaser), wet/dry knob, beats multiplier, tap, two 3-position paddles', 'pub', P5),
            'audio': {'resolution': V('24-bit / 44.1 kHz', 'pub', P42),
                      'outputs': V(['main: 2 XLR balanced', 'booth: 1 stereo RCA pair', 'headphones: 1/4 in (6.35 mm) TRS and 1/8 in (3.5 mm) TRS'], 'pub', P42),
                      'inputs': V(['aux: 1 stereo RCA pair (shares the Mic 1 / Line channel)', 'microphones: 2 x 1/4 in (6.35 mm) TS (Mic 1 rear, Mic 2 front)'], 'pub', P42),
                      'frequency_response': None, 'snr_db': None},
            'power': V('external adapter, 12 V DC 2.0 A, centre-positive; not bus powered', 'pub', P7),
            'midi': V('USB MIDI; no published MIDI chart', 'pub', P7),
            'price': [V('$433 / EUR 425 / GBP 485', '3p', DDT), V('EUR 599 list, EUR 409 deal', '3p', BON), V('from GBP 414.99 at launch', '3p', 'raw/pages/news_mixmag.txt'),
                      V('$699 CDN', '3p', 'raw/pages/retailer_longmcquade.txt'), V('EUR 398 (no longer available)', '3p', 'raw/pages/review_recordcase.txt'),
                      V('typical $549', '3p', 'raw/pages/review_djtechreviews.txt')]},
        'io': [{'panel': c['surface'], 'id': c['id'], 'type': c['style'], 'role': c['name'], 'count': 1} for c in front_panel + rear_panel if c['type'] in ('socket', 'terminal')],
        'top_panel': {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': prints,
                      'wells': [{'id': f'mixer.paddle_well_{n}', 'rect': [PX(x0), PY(151.2), PX(x1), PY(168.84)], 'r': 1.5} for n, x0, x1 in ((1, 183.72, 194.88), (2, 203.3, 214.4))],
                      'print_source': 'legends placed from the drawing\'s printed layer (tools/legend_boxes.py, work/top_legend_boxes.json) or, where the drawing\'s word boxes break up, '
                                      'from the Serato top-down render (tagged photo); brand_mark zones left blank'},
        'left_panel': {'size_mm': [D, TOPZ - FOOT], 'controls': [], 'prints': end_prints(), 'note': 'plain end: cheek z 18.25-39.46 with a maker wordmark; the lower body sweeps in below it'},
        'right_panel': {'size_mm': [D, TOPZ - FOOT], 'controls': [], 'prints': end_prints(), 'note': 'plain end, as the left'},
        'front_panel': {'controls': front_panel, 'prints': front_prints},
        'rear_panel': {'controls': rear_panel, 'prints': rear_prints},
        'internals': {
            'known': ['External 12 V 2 A adapter; 24-bit / 44.1 kHz USB audio; two XLR main outputs, RCA booth output, two headphone jacks, two mic inputs and an RCA aux input (manual).',
                      'The Mic and Aux inputs go straight to the main output and are not sent to the computer (VirtualDJ manual, raw/pages/virtualdj_ns4fx_frontrear.txt).',
                      'Jogs: capacitive touch top; the non-touch outer ring bends pitch (manual).'],
            'not_known': ['board count, chips', 'fader and pot part numbers', 'jog sensor and bearing', 'display part'],
            'note': 'No teardown or parts photos found. A service manual (v1.0, 2022) exists only as a third-party ManualsLib copy marked confidential: link recorded, not downloaded.'},
        'models_3d': {'exact': None, 'nearest': [], 'searched': ['Sketchfab API (0 results)', 'GrabCAD', 'CGTrader', 'Thingiverse', 'Printables'],
                      'technique_refs': 'see /mnt/project-files/gear-builder/refs3d/TECHNIQUES.md'},
        'reference_files': rf, 'reference_links': rl,
        'gaps': [
            'No teardown, parts photos or schematic: internals are the manual\'s I/O list only.',
            'Underside layout beyond the feet (screws, label) is noted from one photo, not measured.',
            'Knob, browse and jog heights come from the p.7 front elevation; fader cap, key and pad heights (1.5-15 mm) are estimates taken from the sister model.',
            'Channel fader and crossfader travel are not published; measured on the drawing (45 mm).',
            'Some legends (INSTANT DOUBLES, ON, MIC 1, the pitch % marks, PITCH RANGE / KEY LOCK) are placed from the Serato render because the drawing\'s glyph boxes break up there.',
            'The headphone icon on the front face and the dip in the BROWSE rule are not drawn.',
            'The jog display content in the model is our own generic drawing.',
            'Lit colours follow the Serato render and the reviews (white pads and frames, red transport legends, red / white meters).']}
    for c in controls + front_panel + rear_panel:
        for k in [k for k, v in c.items() if v is None]: del c[k]
    json.dump(d, open(os.path.join(dev, 'dossier.json'), 'w'), indent=1, ensure_ascii=False)
    sec = {}
    for c in controls: sec.setdefault(c['section'], 0); sec[c['section']] += 1
    print('top', len(controls), sec, 'front', len(front_panel), 'rear', len(rear_panel), 'prints', len(prints), 'refs', len(rf), len(rl))


if __name__ == '__main__': main(sys.argv[1])
