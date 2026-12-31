"""Build the Mixstream Pro+ dossier.json from values measured on the maker's to-scale vector drawing
(User Guide v5.4.0, page 6 top, page 9 front and rear), cross-checked on the maker's top render and real photos.

usage: python3 -I build_dossier.py <device dir>
Measurements: tools/vector_layers.py + tools/measure_top.py (scale 487.95 pt = 566 mm, 1.159955 mm per pt);
face sockets from the zZounds front/rear edge renders (8.316 / 8.314 px per mm, checked on the p.9 drawing);
feet from the Thomann underside photo; colours sampled on Thomann's real-unit photos.
"""
import json, sys, os, datetime

G = 'raw/manuals/mixstream-pro-proplus-progo_user-guide_v5.4.0.pdf'
MAN = G + '#page=6'
MAN7 = G + '#page=7'
MAN8 = G + '#page=8'
MAN9 = G + '#page=9'
SPEC = G + '#page=45'
SPEC44 = G + '#page=44'
SIBG = 'raw/manuals/sibling-mixstream-pro_user-guide_v2.1.0.pdf#page=6'
ZZT = 'raw/photos-retailer/zzounds_MixstreamProPlus_RESIZED-1.jpg'
ZZR = 'raw/photos-retailer/zzounds_MixstreamProPlus_RESIZED-3.jpg'
ZZF = 'raw/photos-retailer/zzounds_MixstreamProPlus_RESIZED-4.jpg'
THT = 'raw/photos-retailer/thomann_17970142_800.jpg'
THU = 'raw/photos-retailer/thomann_17970132_800.jpg'
TH34 = 'raw/photos-retailer/thomann_17970167_800.jpg'
SIBL = 'raw/photos-retailer/sibling-mixstream-pro_zzounds_Mixstream_Left_High_Res.jpg'
NUM = 'raw/pages/numark-com_product-page_mixstream-pro-plus.txt'
THP = 'raw/pages/retailer_thomann_mixstream-pro-plus_559714.txt'
HSRC = MAN9 + ' (front elevation) and ' + ZZF + ' / ' + ZZR
W, D = 566.0, 283.1
DX = 369.5       # right deck = left deck moved right, not mirrored
CX = 283.05      # centre line of the top face
TOPZ = 56.0      # top face above the desk
FOOT = 1.8
RED = '#ff2a2a'
GREEN = '#7ad13b'
LEG = '#e9e9ec'

def V(v, c, src=None, note=None):
    d = {'v': v, 'c': c, 'src': src}
    if note: d['note'] = note
    return d

def conf(pos='drw', size='drw', h='drw', tp=0.3, ts=0.3, th=1.0):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}

controls = []
def add(**c):
    c.setdefault('surface', 'top'); c.setdefault('conf', conf()); c.setdefault('src', MAN)
    controls.append(c); return c

KNOB_H = 16.6     # small knob tops above the top face (p.9 front elevation)
SMALL = dict(dia=8.7, skirt_dia=11.7, top_dia=6.6, h=KNOB_H, shape='round')

# ---------------- decks ----------------
for side, dx, n in (('deck_left', 0.0, 1), ('deck_right', DX, 2)):
    X = lambda x: round(x + dx, 2)
    add(id=f'{side}.jog', section=side, type='jog_wheel', name=f'Platter {n} (6 in capacitive touch)', manual_ref='21',
        x=X(98.3), y=100.85, dia=152.2, top_dia=136.5, recess_dia=160.2, h=14.2, hub_dia=6.3, centre_cap_dia=40.1,
        shape='round', style='jog_scalloped', scallops=27, scallop_len_mm=8.1, scallop_w_mm=5.7, scallop_r_mm=71.65, scallop_first_deg=180,
        top_ring={'inner_dia': 131.6, 'outer_dia': 136.5, 'color': '#d6d8db'}, top_finish='satin', top_color='#0b0b0d', rim_color='#1d1e22',
        centre_ring={'inner_dia': 56.6, 'outer_dia': 58.0, 'tick_ring_dia': [44.0, 54.0], 'note': 'thin silver ring with a ring of short radial ticks inside it (maker render)'},
        under_glow=V(RED, 'photo', ZZT, 'red light shows through the front scallops in the maker render'),
        light=None, touch='capacitive top', label=None, sublabel=None,
        profile='platter 152.2 mm across at the panel rising 14.2 mm; its sloped side (152.2 to 136.5 mm) carries 27 oval finger scallops '
                '(8.1 x 5.7 mm, centres on a 143.3 mm circle); flat top: silver ring 131.6-136.5 mm, black gloss touch surface inside 127 mm, '
                'centre ring 56.6-58.0 mm with ticks, maker emblem disc 40 mm (brand mark, left blank); sits in a 160.2 mm recess ring',
        function='touch and move: scratch or nudge depending on Scratch Mode', shift_fn='jog mode (Shift + Scratch Mode)',
        conf=conf(h='drw', th=0.8))
    add(id=f'{side}.pitch', section=side, type='pitch_fader', name=f'Pitch fader, deck {n}', manual_ref='26', x=X(173.7), y=195.0,
        slot={'x': X(173.7), 'y0': 170.7, 'y1': 219.2, 'w': 2.0}, travel_mm=45.5, travel_source=V(45.5, 'drw', MAN, 'cap index line 172.2 to 217.7 mm on the drawing; not published'),
        cap={'w': 19.2, 'd': 15.8, 'h': 11.6, 'color': '#1b1c1f', 'finish': 'black, grey centre line', 'line_color': '#9a9ca0'},
        scale={'x0': X(164.9), 'x1': X(182.5), 'y0': 172.2, 'y1': 217.7, 'ticks': 9, 'major_every': 4},
        h=11.6, shape='slot', style='pitch_45', light=None, label=None, sublabel=None, orientation='vertical', centre_detent=True,
        function='tempo: minus at the top, plus toward the DJ', notes='drawn at both ends in the manual; set to the centre here as in the maker render',
        conf=conf(h='drw', th=1.0))
    for nm, x, txt, ref in (('pitch_bend_down', 134.75, '\u2212', '27'), ('pitch_bend_up', 148.75, '+', '27')):
        add(id=f'{side}.{nm}', section=side, type='button', name='Pitch bend ' + ('down' if 'down' in nm else 'up'), manual_ref=ref, x=X(x), y=185.0 if 'down' in nm else 185.25,
            dia=6.9, hole_dia=9.3, h=2.4, shape='round', style='round_icon', light='#f2f2f2', cap_text=txt, label=None, sublabel=None,
            function='slow down / speed up while held', shift_fn='pitch fader range', conf=conf(h='est'))
    add(id=f'{side}.shift', section=side, type='button', name='Shift', manual_ref='9', x=X(54.8), y=185.2, w=17.0, d=7.0, hole={'w': 18.4, 'd': 8.4}, h=2.0,
        shape='rounded_rect', style='grey_key', cap_color='#a2a4a8', light='#e8262b', cap_text='SHIFT', label=None, sublabel=None,
        function='second layer', conf=conf(h='est'))
    add(id=f'{side}.scratch', section=side, type='button', name='Scratch Mode', manual_ref='22', x=X(22.8), y=159.25, dia=13.2, hole_dia=16.3, ring_outer_dia=17.8, h=3.1,
        shape='round', style='transport', light=RED, cap_text='SCRATCH', label=None, sublabel=None,
        function='Smart Scratch on / off (vinyl mode when off); hold: grid edit', shift_fn='jog mode',
        notes='the key reads SCRATCH on the drawing and the real unit; one zZounds render shows WHEEL', conf=conf(h='photo', th=1.0))
    add(id=f'{side}.sync', section=side, type='button', name='Sync / Sync Off', manual_ref='23', x=X(22.8), y=178.0, w=20.0, d=8.2, hole={'w': 21.1, 'd': 9.2}, h=3.5,
        shape='rounded_rect', style='silver_cap', cap_color='#cfd0d2', light=RED, cap_text='SYNC', label=None, sublabel='SYNC OFF', sublabel_color='#e8262b',
        function='sync on / off', shift_fn='sync off', conf=conf(h='photo'))
    add(id=f'{side}.cue', section=side, type='button', name='Cue (transport)', manual_ref='24', x=X(22.75), y=196.7, w=20.1, d=14.3, hole={'w': 21.3, 'd': 15.2}, h=3.9,
        shape='rounded_rect', style='silver_cap', cap_color='#cfd0d2', light=RED, cap_text='CUE', label=None, sublabel=None,
        function='temporary cue', shift_fn='return to the track start', conf=conf(h='photo'))
    add(id=f'{side}.play', section=side, type='button', name='Play / Pause', manual_ref='25', x=X(22.75), y=218.4, w=20.1, d=14.3, hole={'w': 21.3, 'd': 15.2}, h=3.9,
        shape='rounded_rect', style='silver_cap', cap_color='#cfd0d2', light=GREEN, cap_icon='play_pause', label=None, sublabel='STUTTER', sublabel_color='#e8262b',
        function='start / pause playback', shift_fn='stutter play', conf=conf(h='photo'))
    for i, (txt, ref, fn) in enumerate((('CUE', '29', 'pad mode: hot cues (Shift: stems)'), ('SAVED LOOP', '30', 'pad mode: saved loops'),
                                        ('AUTO LOOP', '31', 'pad mode: auto loops'), ('ROLL', '32', 'pad mode: loop roll (Shift: sampler)'))):
        x = (54.8, 83.85, 112.85, 141.8)[i]
        add(id=f'{side}.mode_{txt.lower().replace(" ", "_")}', section=side, type='button', name=f'Pad mode: {txt.title()}', manual_ref=ref, x=X(x), y=202.0,
            w=23.2, d=6.4, hole={'w': 24.8, 'd': 7.8}, h=2.0, shape='rounded_rect', style='framed', light=RED, cap_text=txt, label=None, sublabel=None,
            function=fn, conf=conf(h='est'))
        add(id=f'{side}.pad{i+1}', section=side, type='performance_pad', name=f'Performance pad {i+1}', manual_ref='28', x=X(x), y=218.4,
            w=23.2, d=15.2, hole={'w': 24.8, 'd': 16.8}, h=3.0, corner_r=1.0, shape='rounded_rect', style='rubber_grey lit_rim',
            cap_color='#16171a', rim_color=RED, light=RED, label=None, sublabel=None,
            function=f'pad {i+1}: depends on the pad mode (two banks per mode)', conf=conf(h='est'))

# deck corner knobs and the two upper deck buttons
add(id='deck_left.headphone_mix', section='deck_left', type='knob', name='Headphone mix (cue / main)', manual_ref='19', x=18.2, y=17.5, **SMALL,
    style='knob_pointer', label=None, sublabel='MIX', sublabel_gap_mm=1.8, scale={'ticks': 2, 'gap_mm': 0.4}, scale_labels=['(headphones)', 'MAIN'],
    function='blend of cue and main in the headphones')
add(id='deck_left.headphone_volume', section='deck_left', type='knob', name='Headphone volume', manual_ref='20', x=43.2, y=17.5, **SMALL,
    style='knob_pointer', label=None, sublabel='VOLUME', sublabel_gap_mm=1.8, scale={'ticks': 2, 'gap_mm': 0.4}, scale_labels=['MIN', 'MAX'],
    function='headphone volume')
add(id='deck_right.main_level', section='deck_right', type='knob', name='Main level', manual_ref='34', x=523.0, y=17.5, **SMALL,
    style='knob_pointer', label=None, sublabel='MAIN', sublabel_gap_mm=2.5, scale={'ticks': 2, 'gap_mm': 0.4}, scale_labels=['MIN', 'MAX'],
    function='main output level (XLR and RCA)')
add(id='deck_right.speaker_level', section='deck_right', type='knob', name='Speaker level', manual_ref='35', x=548.0, y=17.5, **SMALL,
    style='knob_pointer', label=None, sublabel='SPEAKER', sublabel_gap_mm=2.5, scale={'ticks': 2, 'gap_mm': 0.4}, scale_labels=['MIN', 'MAX'],
    function='built-in speaker level')
for n, x, side in ((1, 180.45, 'deck_left'), (2, 385.65, 'deck_right')):
    add(id=f'{side}.filter', section=side, type='knob', name=f'Filter, channel {n}', manual_ref='12', x=x, y=20.0, dia=12.5, skirt_dia=15.5, h=16.7,
        shape='round', style='knob_pointer', label=None, sublabel='FILTER', sublabel_gap_mm=5.3,
        scale={'ticks': 41, 'arc': 300, 'gap_mm': 1.6}, scale_labels=['LO', 'HI'], function='left: low-pass, right: high-pass, off at centre',
        notes='printed tick ring about 22 mm across round the knob', conf=conf(h='drw', th=1.0))
add(id='deck_left.lighting', section='deck_left', type='button', name='Lighting', manual_ref='7', x=180.45, y=51.3, dia=10.7, hole_dia=13.3, h=2.5,
    shape='round', style='round_icon', light='#f2f2f2', cap_text='\u25cf', label=None, sublabel='LIGHTING', sublabel_gap_mm=3.6,
    function='open the Engine Lighting menu', notes='the sibling Mixstream Pro drawing labels this key SOURCE / EJECT', conf=conf(h='est'))
add(id='deck_right.control_center', section='deck_right', type='button', name='Control Center', manual_ref='8', x=385.6, y=51.3, dia=10.7, hole_dia=13.3, h=2.5,
    shape='round', style='round_icon gear_icon', light='#f2f2f2', cap_text=' ', label=None, sublabel=None,
    function='open the Control Center menu', notes='gear icon on the cap; a Wi-Fi icon and WIFI are printed below it', conf=conf(h='est'))

# ---------------- mixer ----------------
add(id='mixer.screen', section='mixer', type='display', name='Touchscreen 7 in (multi-touch)', manual_ref='1', x=CX, y=58.8, w=175.9, d=110.4, h=0.6,
    screen={'x': CX, 'y': 58.75, 'w': 151.5, 'd': 94.5}, bezel_mm=0, style='lcd', accent='#2f8cff', label=None, sublabel=None,
    diagonal_mm=V(178, 'pub', SPEC, '7 in / 178 mm diagonal; the drawing gives 151.5 x 94.5 mm = 178.6 mm'),
    housing_note='flush black glass panel 175.9 x 110.4 mm (x 195.1-371.0, y 3.6-114.0) in the top face, not a raised pod',
    function='Engine DJ OS touch interface', notes='the model shows our own generic screen drawing', conf=conf(h='est'))
for n, x in ((1, 208.6), (2, 357.55)):
    for nm, y, ref, lab, kind in (('level', 128.5, '10', 'LEVEL', 'Channel level (pre-fader, pre-EQ)'), ('treble', 156.45, '11', 'TREBLE', 'High EQ'),
                                  ('mid', 184.3, '11', 'MID', 'Mid EQ'), ('bass', 212.3, '11', 'BASS', 'Low EQ')):
        eq = nm != 'level'
        add(id=f'mixer.{nm}_{n}', section='mixer', type='knob', name=f'{kind}, channel {n}', manual_ref=ref, x=x, y=y, **SMALL,
            style='knob_pointer cap' if eq else 'knob_pointer', cap_color='#7c7e83' if eq else None, label=None, sublabel=lab, sublabel_gap_mm=2.6,
            scale={'ticks': 2, 'gap_mm': 0.4, 'centre_mark': eq}, scale_labels=['-\u221e', '+6dB'] if eq else ['MIN', 'MAX'],
            function='channel level' if not eq else f'{kind.lower()} band, kill to +6 dB',
            notes='EQ knobs have a grey metallic top; the level knob is all black' if eq else None)
    add(id=f'mixer.cue_{n}', section='mixer', type='button', name=f'Headphone preview, channel {n}', manual_ref='18', x=270.5 if n == 1 else 295.6, y=185.85,
        dia=6.9, hole_dia=8.8, h=2.4, shape='round', style='round_icon', light=RED, cap_icon='headphones', label=None, sublabel=None,
        function='send the channel to the headphones', conf=conf(h='est'))
    add(id=f'mixer.channel_fader_{n}', section='mixer', type='channel_fader', name=f'Channel {n} fader', manual_ref='15', x=246.55 if n == 1 else 319.55, y=188.2,
        slot={'x': 246.55 if n == 1 else 319.55, 'y0': 186.0, 'y1': 235.5, 'w': 2.0}, travel_mm=44.8, travel_source=V(44.8, 'drw', MAN, 'cap index top 188.2, last scale tick 233.0; not published'),
        cap={'w': 19.1, 'd': 9.2, 'h': 14.8, 'color': '#1b1c1f', 'finish': 'black, grey index line', 'shape': 'flat', 'line_color': '#9a9ca0'},
        scale={'x0': 236.5 if n == 1 else 309.5, 'x1': 256.6 if n == 1 else 329.6, 'y0': 188.2, 'y1': 233.0, 'ticks': 10},
        h=14.8, shape='slot', style='channel_45', light=None, label=None, sublabel=None, orientation='vertical', function='channel volume',
        notes='set at the top (full) as drawn', conf=conf(h='photo', th=1.5))
    add(id=f'mixer.load_{n}', section='mixer', type='button', name=f'Load {n}', manual_ref='3' if n == 1 else '4', x=262.25 if n == 1 else 303.9, y=124.75,
        dia=6.9, hole_dia=9.3, h=2.4, shape='round', style='round_icon', light='#f2f2f2', cap_text=str(n), label=None, sublabel='LOAD', sublabel_gap_mm=2.6,
        function=f'load the selected track to deck {n}; double press: instant double', shift_fn='unload', conf=conf(h='drw'))
    add(id=f'mixer.meter_{"l" if n == 1 else "r"}', section='mixer', type='led_meter', name=f'Main level meter, {"left" if n == 1 else "right"}', manual_ref='17',
        x=270.5 if n == 1 else 295.6, y=213.2, w=5.2, d=36.0, h=0.4, orientation='vertical',
        leds={'count': 5, 'pitch': 7.2, 'y0': 198.8, 'w': 3.2, 'd': 5.6, 'shape': 'rect', 'colors': ['#f4f4f4', RED, RED, RED, RED], 'lit': 5},
        light='top LED white, four red (maker render)', label=None, sublabel=None, function='main output level', conf=conf(h='est'))
    add(id=f'mixer.fx_toggle_{n}', section='mixer', type='paddle_lever', name=f'Effects toggle, channel {n}', manual_ref='14', x=246.55 if n == 1 else 319.55, y=157.4,
        w=13.0, d=10.0, h=16.4, well={'w': 21.5, 'd': 31.9, 'inner': {'w': 18.0, 'd': 27.2}}, cap={'color': '#c9cbcf', 'finish': 'chrome lever in a black well'},
        positions=['away: latch on', 'centre: off', 'toward the DJ: momentary'], shape='paddle', style='paddle_3pos chrome', light=None, label=None, sublabel=None,
        function='three-position FX on / momentary', conf=conf(size='drw', h='drw', ts=0.8, th=1.5))
add(id='mixer.browse', section='mixer', type='encoder', name='Browse knob (push)', manual_ref='2', x=CX, y=124.85, dia=12.3, ring_dia=13.7, h=16.7,
    shape='round', style='encoder', light=None, label=None, sublabel='BROWSE', sublabel_gap_mm=3.0, function='turn: scroll; push: select / load',
    shift_fn='add to the Prepare list', conf=conf(h='drw', th=1.0))
for nm, x, ref, fn in (('back', 238.15, '5', 'move back in the touchscreen'), ('view', 327.95, '6', 'Library / Performance view; hold: Control Center')):
    add(id=f'mixer.{nm}', section='mixer', type='button', name=nm.title(), manual_ref=ref, x=x, y=124.8, w=17.8, d=7.9, hole={'w': 19.3, 'd': 9.2}, h=1.9,
        shape='rounded_rect', style='plain', cap_color='#18191b', light='#ececee', cap_text=nm.upper(), label=None, sublabel=None, function=fn)
for txt, x, y, eff in (('ECHO', 275.1, 151.25, 'echo'), ('FLNGR', 291.1, 151.25, 'flanger'), ('DELAY', 275.1, 163.2, 'delay'), ('PHSR', 291.1, 163.2, 'phaser')):
    add(id=f'mixer.fx_{eff}', section='mixer', type='button', name=f'FX select: {eff.title()}', manual_ref='13', x=x, y=y, w=10.2, d=6.1, hole={'w': 12.8, 'd': 8.7}, h=2.4,
        shape='rounded_rect', style='framed', light=RED, cap_text=txt, label=None, sublabel=None, function=f'select the {eff} effect', conf=conf(h='drw'))
add(id='mixer.crossfader', section='mixer', type='crossfader', name='Crossfader', manual_ref='16', x=283.1, y=259.4,
    slot={'y': 259.4, 'x0': 260.6, 'x1': 305.6, 'w': 2.0}, travel_mm=45, travel_source=V(45.0, 'drw', MAN, 'slot ends 260.6-305.6 mm; not published'),
    cap={'w': 9.2, 'd': 20.9, 'h': 14.8, 'color': '#1b1c1f', 'finish': 'black, grey index line', 'shape': 'flat', 'line_color': '#9a9ca0'},
    h=14.8, shape='slot', style='crossfader_45', light=None, label=None, sublabel=None, orientation='horizontal', function='blend deck 1 and deck 2',
    conf=conf(h='photo', th=1.5))

# ---------------- printed layer ----------------
prints = [
    {'id': 'mixer.screen_glass', 'kind': 'printed_box', 'rect': [195.1, 3.6, 371.0, 114.0], 'r': 1.0, 'color': '#121316', 'note': 'black glass round the screen, flush with the top'},
    {'id': 'mixer.instant_line_l', 'kind': 'printed_line', 'rect': [195.1, 114.0, 195.4, 283.1], 'color': '#101113', 'note': 'edge of the brushed mixer plate'},
    {'id': 'mixer.instant_line_r', 'kind': 'printed_line', 'rect': [370.7, 114.0, 371.0, 283.1], 'color': '#101113'},
    {'id': 'mixer.fx_select', 'kind': 'printed_text', 'rect': [276.0, 169.4, 290.2, 171.6], 'text': 'FX SELECT', 'color': LEG, 'text_size': 1.9},
    {'id': 'mixer.fx_select_rule_l', 'kind': 'printed_line', 'rect': [268.8, 170.4, 273.6, 170.7], 'color': LEG},
    {'id': 'mixer.fx_select_rule_r', 'kind': 'printed_line', 'rect': [292.6, 170.4, 297.4, 170.7], 'color': LEG},
    {'id': 'mixer.hold_1', 'kind': 'printed_text', 'rect': [229.0, 143.9, 235.0, 146.1], 'text': 'HOLD', 'color': LEG, 'text_size': 1.9},
    {'id': 'mixer.on_1', 'kind': 'printed_text', 'rect': [230.5, 167.4, 234.5, 169.6], 'text': 'ON', 'color': LEG, 'text_size': 1.9},
    {'id': 'mixer.hold_2', 'kind': 'printed_text', 'rect': [331.5, 143.9, 337.5, 146.1], 'text': 'HOLD', 'color': LEG, 'text_size': 1.9},
    {'id': 'mixer.on_2', 'kind': 'printed_text', 'rect': [332.5, 167.4, 336.5, 169.6], 'text': 'ON', 'color': LEG, 'text_size': 1.9},
    {'id': 'mixer.meter_window_l', 'kind': 'recess', 'rect': [267.9, 195.2, 273.1, 231.2], 'r': 0.5, 'color': '#09090a'},
    {'id': 'mixer.meter_window_r', 'kind': 'recess', 'rect': [293.0, 195.2, 298.2, 231.2], 'r': 0.5, 'color': '#09090a'},
    {'id': 'mixer.channel_1_box', 'kind': 'printed_frame', 'rect': [242.7, 240.0, 250.3, 247.6], 'r': 0.8, 'color': LEG, 'line_mm': 0.45},
    {'id': 'mixer.channel_1_num', 'kind': 'printed_text', 'rect': [242.7, 240.0, 250.3, 247.6], 'text': '1', 'color': LEG, 'text_size': 3.6},
    {'id': 'mixer.channel_2_box', 'kind': 'printed_frame', 'rect': [315.75, 240.0, 323.35, 247.6], 'r': 0.8, 'color': LEG, 'line_mm': 0.45},
    {'id': 'mixer.channel_2_num', 'kind': 'printed_text', 'rect': [315.75, 240.0, 323.35, 247.6], 'text': '2', 'color': LEG, 'text_size': 3.6},
    {'id': 'mixer.xfader_lines', 'kind': 'printed_lines', 'x': [260.6, 283.1, 305.55], 'y': [248.0, 271.0], 'color': LEG, 'line_mm': 0.4},
    {'id': 'mixer.lighting_text', 'kind': 'printed_text', 'rect': [331.0, 271.7, 370.0, 274.5], 'text': 'SMART LIGHTING CONTROL', 'color': LEG, 'text_size': 2.1, 'align': 'left',
     'note': 'plain words; the partner icon to their left is a brand mark'},
    {'id': 'deck_left.headphone_icon', 'kind': 'printed_icon', 'rect': [28.6, 15.4, 32.8, 19.6], 'icon': 'headphones', 'color': LEG},
    {'id': 'deck_left.headphone_rule_l', 'kind': 'printed_line', 'rect': [25.5, 17.4, 27.6, 17.7], 'color': LEG},
    {'id': 'deck_left.headphone_rule_r', 'kind': 'printed_line', 'rect': [33.8, 17.4, 35.9, 17.7], 'color': LEG},
    {'id': 'deck_right.wifi_dot', 'kind': 'printed_box', 'rect': [385.0, 61.4, 386.2, 62.6], 'r': 0.6, 'color': LEG},
    {'id': 'deck_right.wifi_text', 'kind': 'printed_text', 'rect': [380.6, 64.9, 390.6, 67.3], 'text': 'WIFI', 'color': LEG, 'text_size': 2.2},
    {'id': 'deck_left.maker_logo', 'kind': 'brand_mark', 'rect': [73.5, 7.0, 128.5, 18.0], 'note': 'maker wordmark at the top of the left deck; leave blank'},
    {'id': 'deck_right.model_name', 'kind': 'brand_mark', 'rect': [425.0, 7.0, 516.0, 17.5], 'note': 'model name at the top of the right deck; leave blank'},
    {'id': 'mixer.software_logo', 'kind': 'brand_mark', 'rect': [196.0, 269.5, 237.0, 276.0], 'note': 'software partner wordmark; leave blank'},
    {'id': 'mixer.lighting_logo', 'kind': 'brand_mark', 'rect': [326.0, 268.5, 330.5, 277.0], 'note': 'lighting partner icon; leave blank'},
]
for i, r in enumerate((1.2, 2.3, 3.4)):
    prints.append({'id': f'deck_right.wifi_arc_{i+1}', 'kind': 'printed_arc', 'centre': [385.6, 62.0], 'r': r, 'from_deg': -135, 'to_deg': -45, 'color': LEG, 'line_mm': 0.45})
deck_prints = [
    {'id': 'deck_left.jog_recess', 'kind': 'recess_ring', 'centre': [98.3, 100.85], 'r0': 76.1, 'r1': 80.1, 'color': '#0f1012'},
    {'id': 'deck_left.jog_logo', 'kind': 'brand_mark', 'centre': [98.3, 100.85], 'rect': [78.25, 80.8, 118.35, 120.9], 'note': 'maker emblem in the platter centre; drawn as a plain disc'},
    {'id': 'deck_left.scratch_mode', 'kind': 'printed_text', 'rect': [8.0, 144.6, 22.0, 146.6], 'text': 'SCRATCH MODE', 'color': LEG, 'align': 'left', 'text_size': 1.6},
    {'id': 'deck_left.scratch_smart', 'kind': 'printed_text', 'rect': [11.6, 147.2, 20.0, 149.2], 'text': 'SMART', 'color': LEG, 'align': 'left', 'text_size': 1.6},
    {'id': 'deck_left.scratch_normal', 'kind': 'printed_text', 'rect': [11.6, 149.7, 20.5, 151.7], 'text': 'NORMAL', 'color': LEG, 'align': 'left', 'text_size': 1.6},
    {'id': 'deck_left.scratch_dot', 'kind': 'printed_box', 'rect': [8.6, 147.6, 9.9, 148.9], 'r': 0.65, 'color': LEG},
    {'id': 'deck_left.scratch_ring', 'kind': 'printed_frame', 'rect': [8.6, 150.0, 9.9, 151.3], 'r': 0.65, 'color': LEG, 'line_mm': 0.25},
    {'id': 'deck_left.scratch_tick', 'kind': 'printed_line', 'rect': [30.6, 149.4, 31.0, 153.0], 'color': LEG, 'rot_deg': 45},
    {'id': 'deck_left.cue_skip', 'kind': 'printed_icon', 'rect': [20.6, 204.4, 25.0, 206.8], 'icon': 'arrow_left', 'color': '#e8262b', 'note': 'return-to-start mark under CUE (Shift function)'},
    {'id': 'deck_left.pitch_minus', 'kind': 'printed_text', 'rect': [157.4, 171.6, 162.2, 173.6], 'text': '\u2212%', 'color': LEG, 'text_size': 1.8},
    {'id': 'deck_left.pitch_plus', 'kind': 'printed_text', 'rect': [157.4, 216.5, 162.2, 218.5], 'text': '+%', 'color': LEG, 'text_size': 1.8},
    {'id': 'deck_left.pitch_bend', 'kind': 'printed_text', 'rect': [133.0, 177.9, 150.5, 180.1], 'text': 'PITCH BEND', 'color': LEG, 'text_size': 1.9},
    {'id': 'deck_left.pitch_range', 'kind': 'printed_text', 'rect': [132.0, 190.0, 151.5, 192.2], 'text': 'PITCH RANGE', 'color': '#e8262b', 'text_size': 1.9},
    {'id': 'deck_left.grille_frame', 'kind': 'printed_frame', 'rect': [6.6, 232.9, 194.5, 279.3], 'r': 1.6, 'color': '#121315', 'line_mm': 0.6},
    {'id': 'deck_left.grille', 'kind': 'printed_fill', 'rect': [7.6, 233.9, 193.5, 278.3], 'r': 1.2, 'color': '#2a2a2e',
     'note': 'perforated speaker grille flush in the top plate (speaker 33); the engine has no perforation for this, extra.js draws it', 'c': 'drw', 'src': MAN},
]
for p in deck_prints:
    prints.append(p)
    q = json.loads(json.dumps(p)); q['id'] = p['id'].replace('deck_left', 'deck_right')
    if 'rect' in q: q['rect'] = [round(q['rect'][0] + DX, 2), q['rect'][1], round(q['rect'][2] + DX, 2), q['rect'][3]]
    if 'centre' in q: q['centre'] = [round(q['centre'][0] + DX, 2), q['centre'][1]]
    if q['id'] == 'deck_right.grille_frame': q['rect'] = [371.6, 232.9, 559.4, 279.3]
    if q['id'] == 'deck_right.grille': q['rect'] = [372.6, 233.9, 558.4, 278.3]
    prints.append(q)
# knob scale end labels (drawing positions)
SCALE_TXT = [((14.0, 22.3, 16.6, 24.5), 'headphones_icon'), ((24.3, 22.3, 29.0, 24.5), 'MAIN'), ((32.4, 22.3, 36.6, 24.5), 'MIN'), ((48.0, 22.3, 52.6, 24.5), 'MAX'),
             ((512.0, 22.9, 516.2, 25.1), 'MIN'), ((527.9, 22.9, 532.4, 25.1), 'MAX'), ((537.0, 22.9, 541.2, 25.1), 'MIN'), ((552.9, 22.9, 557.4, 25.1), 'MAX')]
for x0 in (201.9, 350.85):
    SCALE_TXT += [((x0, 134.6, x0 + 4.1, 136.6), 'MIN'), ((x0 + 10.4, 134.6, x0 + 14.8, 136.6), 'MAX')]
    for y in (162.5, 190.4, 218.4):
        SCALE_TXT += [((x0 - 0.6, y, x0 + 2.8, y + 2.0), '-\u221e'), ((x0 + 9.4, y, x0 + 14.6, y + 2.0), '+6dB')]
for x0 in (174.4, 379.6):
    SCALE_TXT += [((x0, 29.9, x0 + 2.6, 31.9), 'LO'), ((x0 + 9.6, 29.9, x0 + 12.0, 31.9), 'HI')]
for i, (r, t) in enumerate(SCALE_TXT):
    if t == 'headphones_icon':
        prints.append({'id': f'scale_text_{i+1}', 'kind': 'printed_icon', 'rect': list(r), 'icon': 'headphones', 'color': LEG})
    else:
        prints.append({'id': f'scale_text_{i+1}', 'kind': 'printed_text', 'rect': list(r), 'text': t, 'color': LEG, 'text_size': 1.5})

# ---------------- faces ----------------
FACE_CONF = {'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 0.8, 'size': 0.8}}
front_panel = [
    {'id': 'front.phones_6_35', 'name': 'Headphone output, 1/4 in (6.35 mm)', 'type': 'socket', 'manual_ref': 'front 1', 'x': 217.2, 'z': 30.1, 'dia': 10.6,
     'style': 'jack_6_35', 'label': 'headphones icon', 'print_label': False, 'check': 'drawing p.9 gives x 215.4, z 29.9'},
    {'id': 'front.phones_3_5', 'name': 'Headphone output, 1/8 in (3.5 mm)', 'type': 'socket', 'manual_ref': 'front 1', 'x': 232.9, 'z': 28.1, 'dia': 6.4,
     'protrude': 0.5, 'style': 'jack_3_5', 'label': 'headphones icon', 'print_label': False},
    {'id': 'front.mic_in', 'name': 'Microphone input, 1/4 in (6.35 mm)', 'type': 'socket', 'manual_ref': 'front 2', 'x': 323.0, 'z': 30.1, 'dia': 10.6,
     'style': 'jack_6_35', 'label': 'MIC', 'print_label': False},
    {'id': 'front.mic_level', 'name': 'Mic level', 'type': 'knob', 'manual_ref': 'front 3', 'x': 348.2, 'z': 29.7, 'dia': 11.6, 'protrude': 9.0,
     'style': 'knob_pointer', 'label': 'MIC', 'print_label': False, 'scale_labels': ['MIN', 'MAX']},
]
REAR_CONF = {'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 0.8, 'size': 1.0}}
def rear(id, name, ref, x, z, **k):
    c = {'id': id, 'name': name, 'type': k.pop('type', 'socket'), 'manual_ref': ref, 'x': x, 'x_rear_view': round(W - x, 1), 'z': z}; c.update(k); return c
rear_panel = [
    rear('rear.main_xlr_r', 'Main output R (XLR, balanced)', 'rear 1', 284.8, 23.1, dia=21.5, style='xlr_male', label='R', print_label=False),
    rear('rear.main_xlr_l', 'Main output L (XLR, balanced)', 'rear 1', 257.1, 23.1, dia=21.5, style='xlr_male', label='L', print_label=False),
    rear('rear.main_rca_r', 'Main output R (RCA, unbalanced)', 'rear 2', 228.6, 19.1, dia=9.0, sleeve_dia=7.2, protrude=3.0, style='rca_red', label='R', print_label=False),
    rear('rear.main_rca_l', 'Main output L (RCA, unbalanced)', 'rear 2', 213.6, 19.1, dia=9.0, sleeve_dia=7.2, protrude=3.0, style='rca_white', label='L', print_label=False),
    rear('rear.sd', 'SD card slot', 'rear 3', 186.5, 12.5, w=28.9, hgt=3.6, style='sd', label='SD', print_label=False),
    rear('rear.usb_a_1', 'USB-A port (drives)', 'rear 4', 157.3, 14.7, w=14.4, hgt=7.0, style='usb_a', label='USB', print_label=False),
    rear('rear.usb_a_2', 'USB-A port (drives)', 'rear 4', 132.6, 14.7, w=14.4, hgt=7.0, style='usb_a', label='USB', print_label=False),
    rear('rear.usb_b', 'USB-B port (to computer)', 'rear 5', 109.4, 15.9, w=11.5, hgt=10.5, style='usb_b', label='USB', print_label=False),
    rear('rear.cable_restraint', 'Power adapter restraint (post)', 'rear 6', 87.8, 17.6, dia=8.4, protrude=6.0, type='terminal', style='ground',
         notes='a knurled post the adapter cable wraps round'),
    rear('rear.dc_in', 'Power input 12 V DC, centre positive', 'rear 7', 75.7, 16.7, dia=9.0, style='dc', label='DC IN', print_label=False),
    rear('rear.power', 'Power button', 'rear 8', 59.6, 16.2, dia=8.4, protrude=2.0, type='button', style='power', label='POWER', print_label=False),
    rear('rear.blank_plug', 'Round blank (charging LED position on the Pro Go)', 'rear 10 (Pro Go only)', 40.0, 14.7, dia=4.8, protrude=0.3, type='button',
         style='rubber', notes='a small dark round blank where the Pro Go has its charging LED (guide p.9 #10)'),
]
for c in front_panel:
    c['surface'] = 'front'; c['conf'] = FACE_CONF; c['src'] = ZZF
for c in rear_panel:
    c['surface'] = 'rear'; c['conf'] = REAR_CONF; c['src'] = ZZR
front_prints = [
    {'kind': 'brand_mark', 'rect_xz': [253.6, 25.3, 310.5, 34.9], 'note': 'maker wordmark centred on the front panel', 'src': ZZF},
    {'kind': 'printed_line', 'rect_xz': [217.8, 36.7, 233.9, 37.1], 'note': 'bracket over the headphone jacks with a headphone icon in the middle', 'src': ZZF},
    {'kind': 'printed_line', 'rect_xz': [217.8, 34.1, 218.2, 37.1]}, {'kind': 'printed_line', 'rect_xz': [233.5, 32.2, 233.9, 37.1]},
    {'kind': 'printed_line', 'rect_xz': [322.6, 37.3, 347.4, 37.7], 'note': 'bracket over the mic jack and knob with MIC in the middle', 'src': ZZF},
    {'kind': 'printed_line', 'rect_xz': [322.6, 34.6, 323.0, 37.7]}, {'kind': 'printed_line', 'rect_xz': [347.0, 34.6, 347.4, 37.7]},
    {'kind': 'printed_box', 'rect_xz': [331.6, 36.3, 338.6, 38.7], 'color': '#323338', 'text': 'MIC', 'text_color': LEG},
    {'kind': 'printed_box', 'rect_xz': [223.6, 36.0, 228.0, 38.8], 'color': '#323338'},
    {'text': 'MIN', 'x': 340.1, 'z': 23.1, 'size': 1.3}, {'text': 'MAX', 'x': 355.7, 'z': 23.1, 'size': 1.3},
]
rear_prints = [
    {'kind': 'printed_frame', 'rect_xz_rear_view': [260.5, 4.2, 360.0, 44.1], 'r': 1.0, 'note': 'OUTPUTS frame round the XLR and RCA pairs', 'src': ZZR},
    {'kind': 'printed_box', 'rect_xz_rear_view': [260.5, 40.6, 329.6, 44.1], 'r': 0.5, 'text': 'MAIN (BALANCED)', 'text_color': '#1c1c1e'},
    {'kind': 'printed_frame', 'rect_xz_rear_view': [329.6, 8.4, 360.0, 34.5], 'r': 0.5},
    {'kind': 'printed_box', 'rect_xz_rear_view': [329.6, 31.2, 360.0, 34.5], 'r': 0.5, 'text': 'MAIN', 'text_color': '#1c1c1e'},
    {'kind': 'printed_line', 'rect_xz_rear_view': [260.5, 8.2, 360.0, 8.6]},
    {'text': 'OUTPUTS', 'x_rear_view': 310.0, 'z': 5.9, 'size': 1.8},
    {'kind': 'printed_frame', 'rect_xz_rear_view': [361.8, 4.2, 445.7, 34.5], 'r': 1.0, 'note': 'SOURCES frame round the SD slot and the USB-A ports', 'src': ZZR},
    {'kind': 'printed_line', 'rect_xz_rear_view': [361.8, 8.0, 445.7, 8.4]},
    {'kind': 'printed_box', 'rect_xz_rear_view': [361.8, 31.2, 396.1, 34.5], 'r': 0.5, 'text': 'SD', 'text_color': '#1c1c1e'},
    {'kind': 'printed_box', 'rect_xz_rear_view': [396.7, 31.2, 420.6, 34.5], 'r': 0.5, 'text': 'USB', 'text_color': '#1c1c1e'},
    {'kind': 'printed_box', 'rect_xz_rear_view': [421.0, 31.2, 445.7, 34.5], 'r': 0.5, 'text': 'USB', 'text_color': '#1c1c1e'},
    {'kind': 'printed_line', 'rect_xz_rear_view': [396.2, 8.4, 396.6, 34.5]}, {'kind': 'printed_line', 'rect_xz_rear_view': [420.6, 8.4, 421.0, 34.5]},
    {'text': 'SOURCES', 'x_rear_view': 404.0, 'z': 5.9, 'size': 1.8},
    {'kind': 'printed_frame', 'rect_xz_rear_view': [448.2, 4.2, 466.1, 34.5], 'r': 1.0, 'note': 'USB-B frame', 'src': ZZR},
    {'kind': 'printed_box', 'rect_xz_rear_view': [448.2, 31.2, 466.1, 34.5], 'r': 0.5, 'text': 'USB', 'text_color': '#1c1c1e'},
    {'text': 'DC IN', 'x_rear_view': 490.3, 'z': 29.3, 'size': 1.6}, {'text': '12.0V 3.0A', 'x_rear_view': 490.3, 'z': 8.1, 'size': 1.4},
    {'text': 'POWER', 'x_rear_view': 506.4, 'z': 24.9, 'size': 1.6},
    {'kind': 'brand_mark', 'rect_xz_rear_view': [13.0, 23.5, 102.0, 39.4], 'note': 'maker wordmark at the left of the rear face', 'src': ZZR},
    {'kind': 'brand_mark', 'rect_xz_rear_view': [110.7, 18.0, 226.4, 33.5], 'note': 'model name and software wordmark', 'src': ZZR},
]
end_prints = lambda: [{'kind': 'brand_mark', 'rect_yz': [93.5, 31.4, 190.6, 49.0], 'note': 'maker wordmark centred on the end face (sibling end render)', 'src': SIBL}]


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
    d = {
        'schema_version': '1.1', 'id': 'mixstream-pro-plus', 'generated': datetime.date.today().isoformat(),
        'identity': {
            'brand': 'Numark', 'model': 'Mixstream Pro+', 'item_no': V('MIXSTREAMPRO+', '3p', 'raw/pages/retailer_amazon_B0BT14Y83Q_mixstream-pro-plus.txt',
                                                                       'Amazon "Item model number"; zZounds MPN MIXSTREAMPRO+XUS, Gear4music MIXSTREAMPRO+XUK'),
            'maker': 'Numark (inMusic Brands)', 'category': 'standalone', 'decks': 2, 'mixer_channels': 2,
            'year_released': V(2023, '3p', 'raw/pages/news_djtechtools_mixstream-pro-plus-launch.txt', 'launch news dated 2023-01-31 (DJ TechTools URL); bonedo news 02.02.2023'),
            'regulatory': V('FCC ID Y4O-NH08', 'photo', THU, 'read on the underside rating label (800 px photo); NH08 matches the Engine OS firmware path'),
            'naming': 'Show as "in the style of a 2-deck standalone DJ system with speakers"; never as the maker\'s or as affiliated.',
            'variants': [
                {'name': 'Mixstream Pro (2021)', 'relation': 'predecessor, same chassis, layout and published size and weight',
                 'differences': [
                     V('"Practically identical to the original Mixstream Pro (aesthetically and spec-wise)"; the Pro+ adds Serato DJ compatibility and Amazon Music', '3p',
                       'raw/pages/news_digitaldjtips_mixstream-pro-plus-launch.txt'),
                     V('"funktional identisch mit dem Mixstream Pro" apart from Serato support and Amazon Music', '3p', 'raw/pages/news_bonedo_mixstream-pro-plus-launch.txt'),
                     V('top print: the Pro drawing labels key 7 SOURCE / EJECT where the Pro+ guide says LIGHTING, and prints BUILT-IN WiFi where the Pro+ prints SMART LIGHTING CONTROL; '
                       'the software wordmark under the left fader differs (older Engine OS mark)', 'drw', SIBG),
                     V('model print on the right deck reads MIXSTREAM PRO without the plus (the shared guide drawing also shows it without the plus)', 'photo', 'raw/photos-retailer/sibling-mixstream-pro_zzounds_Mixstream_Top_High_Res.jpg'),
                     V('$499 / GBP 553 / EUR 649, launched October 2021; 57 x 28 x 7 cm, 3.7 kg', '3p', 'raw/pages/review_ddjt.txt')],
                 'not_known': 'whether the internal boards differ (Digital DJ Tips mentions "an update internally" without detail)'},
                {'name': 'Mixstream Pro Go (2023)', 'relation': 'same shell with a built-in battery',
                 'differences': [V('19 V 3.42 A adapter instead of 12 V 3.0 A', 'pub', SPEC), V('charging LED on the rear (p.9 #10)', 'pub', MAN9),
                                 V('grey / blue finish', 'photo', 'raw/photos-official/sibling-mixstream-pro-go_numark_Mixstream-Pro-Go-Top-Ortho-Web.jpg')],
                 'not_known': 'Pro Go weight is outside this dossier (see raw/NOT-FOUND.md)'}],
            'predecessor': V('Mixstream Pro (2021)', '3p', 'raw/pages/review_ddjt.txt')},
        'coordinate_system': {
            'units': 'mm', 'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ',
            'front': 'x as on top, z up from the desk', 'rear': 'x in the top frame; x_rear_view = 566 - x is from the viewer\'s left looking at the back; z up from the desk',
            'left_panel': 'y as on top (from the rear edge), z up from the desk', 'right_panel': 'y as on top (from the rear edge), z up from the desk',
            'heights': f'h is height above the top face; the top face is {TOPZ} mm above the desk'},
        'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party (saved page in raw/pages)',
                            'drw': 'measured on the maker\'s to-scale vector drawing (User Guide v5.4.0 p.6 top, p.9 front and rear), scaled so the body width is the published 566 mm',
                            'photo': 'measured on a maker render or real photo scaled by a published size', 'est': 'estimate', 'mem': 'model memory, not checked'},
        'body': {
            'published': {
                'width_mm': V(566, 'pub', SPEC), 'depth_mm': V(284, 'pub', SPEC), 'height_mm': V(74, 'pub', SPEC, '22.3 x 11.2 x 2.9 in / 566 x 284 x 74 mm'),
                'weight_kg': [V(3.68, 'pub', SPEC, '8.11 lb, User Guide v5.4.0 p.45 and numark.com'), V(3.7, '3p', THP, 'Thomann'),
                              V(3.70, '3p', 'raw/pages/retailer_amazon_B0BT14Y83Q_mixstream-pro-plus.txt', 'Amazon "8.16 pounds"')],
                'conflicts': [
                    'Weight: 3.68 kg / 8.11 lb (maker) against 3.7 kg (Thomann, bonedo) and 8.16 lb (Amazon); zZounds lists shipping weights of 11.75 lb and 12.7 lb (with headphones).',
                    'Amazon\'s product-dimensions field (11.7 x 22.2 x 2.95 in = 297 x 564 x 75 mm) disagrees slightly with the maker\'s 566 x 284 x 74 mm; kept as a third-party figure only.',
                    'Digital DJ Tips\' review of the Mixstream Pro rounds to 57 x 28 x 7 cm.',
                    'Depth 284 mm against 283.1 mm on the drawing (top face rear edge to front edge, -0.3 %); nothing protrudes enough to explain the 0.9 mm.',
                    'Height 74 mm: top face 56.0 mm + small knobs 16.6 mm = 72.6 mm; feet and the tallest knobs (filter, browse 16.7) reach about 73 mm.']},
            'measured': {
                'top_face_width_mm': V(566.0, 'pub', MAN, 'the drawing is scaled so this equals the published width'),
                'top_face_depth_mm': V(D, 'drw', MAN, '244.05 pt x 1.159955 mm/pt'),
                'top_face_above_desk_mm': V(TOPZ, 'drw', MAN9, 'front elevation 56.0 mm; the edge renders give 55.8 (front) and 56.3 (rear): the top is flat, not tilted'),
                'top_plate_band_mm': {'z0': 53.8, 'z1': TOPZ, 'c': 'drw', 'src': MAN9, 'note': 'a thin rim band at the top of every face'},
                'lower_body_mm': {'z0': FOOT, 'z1': 17.3, 'c': 'drw', 'src': MAN9 + '; ' + ZZF,
                                  'end_sweep_x_by_z': [[17.3, 0.0], [15.3, 1.9], [13.7, 5.1], [11.3, 8.5], [8.5, 11.2], [5.8, 12.9], [2.5, 13.9], [FOOT, 14.0]],
                                  'note': 'the bottom of both end blocks sweeps inward along the whole depth (front elevation; the front render gives z 10.8: 6.3, 6.0: 10.6, 1.2: 13.1 mm); '
                                          'the front and rear faces stay vertical'},
                'feet_height_mm': V(FOOT, 'drw', MAN9, 'desk line 1.5 pt below the body bottom: 1.6-2.0 mm'),
                'tallest_part_above_top_mm': V(16.7, 'drw', MAN9, 'filter and browse knobs'),
                'scale_checks': [
                    'Platter: 152.2 mm across on the drawing against 6 in (152.4 mm) published, -0.13 %.',
                    'Screen: active area 151.5 x 94.5 mm, diagonal 178.6 mm, against 7 in / 178 mm published, +0.3 %.',
                    'Depth: 283.1 mm against 284 mm published, -0.3 %.',
                    'Fader travel: channel 44.8, crossfader 45.0, pitch 45.5 mm (none published; all near the usual 45 mm).',
                    'Front elevation (p.9): width 516.85 pt = 566 mm gives a top face 56.0 mm above the desk; the zZounds front and rear edge renders give 55.8 and 56.3 mm.',
                    'Right deck = left deck moved 369.5 mm (jog, transport, pads, pitch); the filter knobs, upper buttons, grilles and corner knobs are mirrored about x = 283.05.']},
            'silhouette_top': {'shape': 'rounded rectangle', 'corner_radius_mm': V(3.0, 'drw', MAN), 'outline_mm': [[0, 0], [W, 0], [W, D], [0, D]],
                               'extras': 'nothing protrudes in plan except the front mic knob (about 9 mm) and the rear restraint post (about 6 mm)'},
            'modules': [
                {'id': 'deck_left', 'rect': [0, 0, 195.1, D], 'color': '#212328', 'note': 'dark grey deck plate (photo #2a2d33; darkened for the viewer lighting)'},
                {'id': 'mixer', 'rect': [195.1, 0, 371.0, D], 'color': '#28282c', 'note': 'brushed dark metal-look mixer plate; the screen glass covers its upper part'},
                {'id': 'deck_right', 'rect': [371.0, 0, W, D], 'color': '#212328', 'note': 'the right deck is the left deck moved 369.5 mm, not mirrored'}],
            'seams': [{'x': 195.1, 'y0': 114.0, 'y1': D, 'width_mm': 0.5, 'c': 'drw', 'note': 'edge of the mixer plate'},
                      {'x': 371.0, 'y0': 114.0, 'y1': D, 'width_mm': 0.5, 'c': 'drw'}],
            'end_caps': None,
            'front_fascia': {'print': 'two perforated speaker grilles on the end blocks (x 1.6-193.5 and 372.5-564.4, z 7.6-53.8), a brushed middle panel (x 195-371) '
                                      'with the jacks and the maker wordmark, a plain base band below the grilles (z 0-7.6)',
                             'controls': ['front.phones_6_35', 'front.phones_3_5', 'front.mic_in', 'front.mic_level'],
                             'grilles': [{'rect_xz': [1.6, 7.6, 193.5, 53.8]}, {'rect_xz': [372.5, 7.6, 564.4, 53.8]}],
                             'middle_rect_xz': [195.0, 1.8, 371.0, 55.3], 'c': 'drw', 'src': MAN9 + '; ' + ZZF},
            'feet': {'count': 6, 'shape': 'square rubber pads', 'size_mm': V([26.7, 26.7], 'photo', THU, 'underside photo, 2.138 px/mm'),
                     'height_mm': V(FOOT, 'drw', MAN9),
                     'centres_mm': [{'x': 36.5, 'y': 22.9}, {'x': 283.0, 'y': 22.9}, {'x': 529.5, 'y': 22.9}, {'x': 36.5, 'y': 259.8}, {'x': 283.0, 'y': 259.8}, {'x': 529.5, 'y': 259.8}],
                     'conf': {'pos': 'photo', 'tol_mm': {'pos': 2.0}}, 'src': THU, 'note': 'the underside photo is seen from below (mirrored left-right); positions are given in the top frame'},
            'underside': {'c': 'photo', 'src': THU, 'items': ['six square feet', 'about 12 screws', 'large moulded maker wordmark (brand mark)', 'rating label with FCC ID Y4O-NH08 and "Made in Taiwan"',
                                                            'barcode label', 'ribbed handle recesses at both ends']},
            'side_insets': [{'face': 'left', 'y0': 101.6, 'y1': 184.4, 'z0': FOOT, 'z1': 11.0, 'r_top': 1.5, 'depth_mm': 40, 'c': 'photo', 'src': SIBL + '; ' + THU,
                             'note': 'carry-handle recess under the end, vertical ribs inside, about 40 mm deep'},
                            {'face': 'right', 'y0': 101.6, 'y1': 184.4, 'z0': FOOT, 'z1': 11.0, 'r_top': 1.5, 'depth_mm': 40, 'c': 'photo', 'src': SIBL + '; ' + THU}],
            'rear_vents': {'count': 26, 'x0': 16.2, 'x1': 179.4, 'pitch_mm': 6.53, 'z0': 40.2, 'z1': 48.2, 'w_mm': 1.6, 'c': 'photo', 'src': ZZR, 'manual_ref': 'rear 9'},
            'top_plate_finish': 'dark grey deck plates, brushed mixer plate, black glass screen surround, perforated speaker grilles flush in the top; legends white, Shift functions red',
            'engine': {'body_color': '#26272b', 'face_color': '#2b2d31', 'top_color': '#212328', 'render_note': 'render colours are the photo colours darkened to match the photo under the viewer lighting (compared region by region on the Thomann top and 3/4 photos)', 'legend_color': LEG, 'legend_dim_color': '#cfd1d5',
                       'top_roughness': 0.6, 'top_metalness': 0.15, 'body_roughness': 0.7,
                       'front_grille_color': '#262628', 'front_middle_color': '#323338', 'base_band_color': '#3e3e40',
                       'front_grilles': [[1.6, 7.6, 193.5, 53.8], [372.5, 7.6, 564.4, 53.8]], 'front_middle_rect_xz': [195.0, 1.8, 371.0, 55.3],
                       'grille_hole_mm': 1.1, 'grille_pitch_mm': 1.8}},
        'materials': [
            {'part': 'housing', 'material': V('plastic', 'est', None, 'no source states the housing material'), 'finish': 'matte black-grey', 'color': '#2e3035'},
            {'part': 'deck plates', 'material': V('printed top plate', 'photo', THT), 'finish': 'smooth dark grey', 'color': '#2a2d33', 'note': 'colour sampled on the real top photo'},
            {'part': 'mixer plate', 'material': V('brushed metal look', 'photo', THT), 'finish': 'brushed, horizontal grain', 'color': '#39393e'},
            {'part': 'screen surround', 'material': V('glass over the 7 in touch panel', 'photo', THT), 'finish': 'gloss black', 'color': '#18181c',
             'part_no': V('OTUMOH9522MD-T (7 Inch CTP+TFT Assembly), listed for the Pro Go and the Prime Go+', '3p', 'raw/pages/instrumentalparts_numark-mixstream-pro-go-spare-parts.txt')},
            {'part': 'speaker grilles (top and front)', 'material': V('perforated metal', 'photo', ZZF, 'round holes about 1.1 mm at about 1.8 mm pitch'), 'finish': 'black', 'color': '#262628'},
            {'part': 'platters', 'material': V('plastic platter with a capacitive touch top', 'pub', NUM, '"6\\" capacitive-touch scratch wheels"'),
             'finish': 'black gloss top, silver ring, dark side with 27 finger scallops', 'color': '#1d1e22',
             'part_no': V('NP311MAR280 (wheel plate; fits Mixstream Pro and Pro Go)', '3p', 'raw/pages/instrumentalparts_part_wheel-plate-numark-np311mar280.txt')},
            {'part': 'performance pads', 'material': V('rubber', 'est', None), 'finish': 'dark with a red lit rim (maker render)', 'color': '#16171a', 'rim_color': RED},
            {'part': 'transport keys (sync, cue, play)', 'material': V('rubber with a silver finish', 'photo', ZZT), 'finish': 'silver caps with red / green legends', 'color': '#cfd0d2'},
            {'part': 'knobs', 'material': V('plastic', 'est', None), 'finish': 'black ribbed, white pointer; EQ knobs have a grey metallic top', 'color': '#1a1a1b',
             'part_no': V('PT1110659301 (knob, painting; fits Mixstream Pro, Mixtrack Platinum FX, Mixtrack Pro FX, NS4FX); PT11106794 (VR knob, Mixstream Pro list)', '3p', 'raw/pages/instrumentalparts_part_knob-painting-numark-pt1110659301.txt')},
            {'part': 'fader caps', 'material': V('plastic', 'est', None), 'finish': 'black, grey index line', 'color': '#1b1c1f'},
            {'part': 'FX toggles', 'material': V('chrome-finish lever', 'photo', ZZT), 'finish': 'chrome paddles in black wells', 'color': '#c9cbcf'},
            {'part': 'feet', 'material': V('rubber', 'photo', THU), 'finish': 'black', 'color': '#121214'}],
        'specs': {
            'software': [V('Engine DJ OS (standalone)', 'pub', NUM), V('Serato DJ Lite (free) and Serato DJ Pro (paid licence)', '3p', 'raw/pages/news_digitaldjtips_mixstream-pro-plus-launch.txt'),
                         V('VirtualDJ (paid licence)', '3p', 'raw/pages/news_digitaldjtips_mixstream-pro-plus-launch.txt')],
            'streaming': V('Amazon Music Unlimited, TIDAL, Beatport, Beatsource, SoundCloud Go+, Dropbox; the maker page also names Apple Music', 'pub', NUM),
            'lighting': V('Philips Hue and Nanoleaf over Wi-Fi; SoundSwitch DMX', 'pub', NUM),
            'decks': 2, 'channels': 2,
            'pads': V('8 dual-layer pads, 4 per deck in one row, with 4 pad-mode keys above them (Cue, Saved Loop, Auto Loop, Roll)', 'pub', NUM),
            'pad_size_mm': V([24.8, 16.8], 'drw', MAN, 'outer opening; cap about 23.2 x 15.2'),
            'jog': {'touch': 'capacitive top', 'diameter_mm': [V(152.4, 'pub', NUM, '6"'), V(152.2, 'drw', MAN, 'platter at the panel; flat top 136.5 mm')]},
            'faders': {'pitch_mm': V(45.5, 'drw', MAN), 'channel_mm': V(44.8, 'drw', MAN), 'crossfader_mm': V(45.0, 'drw', MAN),
                       'pitch_ranges': V('4, 8, 10, 20, 50, 100 %', 'pub', MAN8)},
            'fx': V('4 effects on keys (Echo, Delay, Flanger, Phaser) with two 3-position toggles', 'pub', MAN7),
            'display': V('7 in / 178 mm full-colour LED-backlit multi-touch display', 'pub', SPEC),
            'wifi': V('2.4 / 5 GHz, 802.11a/b/g/n/ac, +17 dBm', 'pub', SPEC), 'bluetooth': V('5.0, 2402-2480 MHz, +6 dBm', 'pub', SPEC),
            'audio': {'frequency_response': V('20 Hz - 20 kHz +/- 1 dB', 'pub', SPEC44), 'dynamic_range_db': V('> 114 (A-weighted)', 'pub', SPEC44),
                      'snr_db': V('> 94 (A-weighted)', 'pub', SPEC44), 'headroom_db': V('> 16', 'pub', SPEC44), 'channel_separation_db': V('< -110 (1 kHz, unity)', 'pub', SPEC44),
                      'thd': V('line < 0.01 %, mic < 0.05 % (1 kHz, unity)', 'pub', SPEC44),
                      'speakers_frequency_response': V('20 Hz - 20 kHz +/- 1 dB', 'pub', SPEC44, 'as printed; implausible for small built-in speakers'),
                      'mic_input': V('-40 dBu unity, -60 dBu minimum', 'pub', SPEC44),
                      'outputs_level': V('balanced +20 dBu max / +4 unity; unbalanced +16 dBu max / 0 unity', 'pub', SPEC44),
                      'headphone_power': [V('< 30 mW', 'pub', SPEC44), V('Less than 30mW', '3p', 'raw/pages/retailer_guitarcenter_mixstream-pro-plus.txt')],
                      'outputs': V(['2 XLR main (balanced)', '1 RCA main pair (unbalanced)', 'headphones 1/4 in and 1/8 in'], 'pub', SPEC),
                      'inputs': V('microphone 1/4 in', 'pub', SPEC)},
            'media': V('SD / SDHC / SDXC, USB mass storage; exFAT or FAT32; AAC/M4A, AIFF, ALAC, FLAC, MP3, MP4, Ogg Vorbis, WAV', 'pub', SPEC44),
            'power': V('DC 12.0 V 3.0 A, centre positive', 'pub', SPEC),
            'price': [V('$699 at launch', '3p', 'raw/pages/news_djtechtools_mixstream-pro-plus-launch.txt'), V('$699', '3p', 'raw/pages/news_digitaldjtips_mixstream-pro-plus-launch.txt'),
                      V('EUR 899 UVP at launch', '3p', 'raw/pages/news_bonedo_mixstream-pro-plus-launch.txt'), V('$699.00 (zZounds, saved 2026-12-17)', '3p', 'raw/pages/retailer_zzounds_mixstream-pro-plus.txt'),
                      V('$699.00 (Guitar Center)', '3p', 'raw/pages/retailer_guitarcenter_mixstream-pro-plus.txt'), V('EUR 659.00 (bonedo test, 11/2023)', '3p', 'raw/pages/review_bonedo_numark-mixstream-pro-test.txt')]},
        'io': [{'panel': c['surface'], 'id': c['id'], 'type': c['style'], 'role': c['name'], 'count': 1} for c in front_panel + rear_panel],
        'top_panel': {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': prints,
                      'wells': [{'id': 'mixer.fx_well_1', 'rect': [235.8, 141.45, 257.3, 173.35], 'r': 1.5}, {'id': 'mixer.fx_well_2', 'rect': [308.8, 141.45, 330.3, 173.35], 'r': 1.5}],
                      'print_source': 'legends placed from the drawing (tools/measure_top.py, work/top_contours.json) and redrawn as text; brand_mark zones left out'},
        'left_panel': {'size_mm': [D, TOPZ], 'controls': [], 'prints': end_prints(),
                       'note': 'plain end face with a maker wordmark; the lower body sweeps in below z 17.3 and a ribbed carry recess sits in the middle of the bottom edge'},
        'right_panel': {'size_mm': [D, TOPZ], 'controls': [], 'prints': end_prints(), 'note': 'as the left end'},
        'front_panel': {'controls': front_panel, 'prints': front_prints},
        'rear_panel': {'controls': rear_panel, 'prints': rear_prints,
                       'extras': [{'id': 'rear.xlr_screws', 'note': 'two screws on each XLR flange (diagonal)', 'c': 'photo', 'src': ZZR}]},
        'internals': {
            'known': [
                'No spare-parts list names the Pro+ itself; these parts are listed for the same-chassis Mixstream Pro or Pro Go (Instrumental Parts pages in raw/pages).',
                'Mixstream Pro list: wheel plate NP311MAR280 (fits Mixstream Pro and Pro Go; two photos in raw/internals), PCB top left TWPC19C03301, VR knob PT11106794; '
                'PCB top right TWPC19C03401 is titled "Numark Mixstream Pro".',
                'Mixstream Pro Go list: 7 in CTP+TFT touchscreen assembly OTUMOH9522MD-T (also listed for the Denon DJ Prime Go+), rear PCB TWPC20C02501, top PCBs TWPC20C03301 / '
                'TWPC20C03401, headphone-cue button PT1110680802, scratch button PT1110619673, antenna PCB OTDB1EM60-I0195 (Denon DJ part), 19 V 3.42 A supply.',
                'Knob PT1110659301 (painting) fits the Mixstream Pro, Mixtrack Platinum FX, Mixtrack Pro FX and NS4FX: the small knobs are shared with the Mixtrack family.',
                'FCC ID Y4O-NH08 on the underside label; "Made in Taiwan" (photo, 800 px).',
                'Two built-in speakers in the end blocks behind the front and top grilles (manual callout 33; sibling exploded renders).'],
            'not_known': ['processor and memory', 'speaker driver size and amplifier', 'fader and pot part numbers', 'jog sensor and bearing', 'FCC internal photos (fccid.io blocked)'],
            'note': 'No service manual, schematic or written teardown was found; part numbers come from a spare-parts dealer.'},
        'models_3d': {'exact': None, 'nearest': [],
                      'searched': ['Sketchfab API ("numark mixstream", "mixstream pro", "mixstream": nothing relevant)', 'CGTrader, TurboSquid, GrabCAD, Thingiverse, Printables (web search: none)'],
                      'technique_refs': 'see /mnt/project-files/gear-builder/refs3d/TECHNIQUES.md'},
        'reference_files': rf, 'reference_links': rl,
        'gaps': [
            'No straight-on end view of the Pro+ itself: the end shape and the carry recess come from the sibling Mixstream Pro renders (same chassis).',
            'Underside only at 800 px: feet size and positions about +/- 2 mm; screw positions not recorded.',
            'No FCC internal photos (blocked), no service manual or schematic: internals are part numbers only.',
            'Speaker driver size, amplifier power and enclosure volume are not published.',
            'Key, pad and button heights (2.0-3.9 mm) are partly estimates; knob, jog and paddle heights are from the p.9 front elevation.',
            'Fader travel is measured on the drawing (not published).',
            'Lit colours are as seen in the maker renders (red pad rims and frames, white/red meters, red platter glow).',
            'The screen in the model shows our own generic drawing, not the Engine DJ interface.',
            'The 0.9 mm between the drawing depth (283.1) and the published 284 mm is not explained.']}
    for c in controls + front_panel + rear_panel:
        for k in [k for k, v in c.items() if v is None]: del c[k]
    json.dump(d, open(os.path.join(dev, 'dossier.json'), 'w'), indent=1, ensure_ascii=False)
    sec = {}
    for c in controls: sec.setdefault(c['section'], 0); sec[c['section']] += 1
    print('top', len(controls), sec, 'front', len(front_panel), 'rear', len(rear_panel), 'prints', len(prints), 'refs', len(rf), len(rl))


if __name__ == '__main__': main(sys.argv[1])
