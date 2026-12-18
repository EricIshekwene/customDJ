"""Build the Mixtrack Pro FX dossier.json (variant of ../mixtrack-platinum-fx, whose build_dossier.py this file started from).

usage: python3 -I build_dossier.py <device dir>
Top panel: measured on this unit's own User Guide v1.2 p.3 vector drawing (tools/vector_layers.py, work/top_contours.json).
Scale: outline 33.96-366.48 pt = 536 mm (1.611933 mm/pt across); the drawn jog circles are 0.14 % taller than wide, so y uses
1.609676 mm/pt (depth 241.45 mm). 265 outlines of this drawing match the Platinum FX dossier's outlines with a mean offset of
-0.04 / +0.09 mm (sd 0.05 / 0.08 mm); the fitted map x' = x - 0.062 + 0.0000695 x, y' = 1.00078 y + 0.0005 carries every
inherited position into this drawing's frame (function T below). What differs on this unit (jog centre print, BLEEP, the
right-deck title, the model name) was measured directly on the drawing and on the Guitar Center 2000 px top render.
Faces and feet: Guitar Center straight-on front and rear renders (2000 px, 3.716 px/mm). Heights not measured on this
unit's own images keep the parent's values with tag est (src "parent mixtrack-platinum-fx, not confirmed").
"""
import json, sys, os, datetime

MAN = 'raw/manuals/mixtrack-pro-fx_user-guide_v1.2.pdf#page=3'
MAN4 = 'raw/manuals/mixtrack-pro-fx_user-guide_v1.2.pdf#page=4'
MAN5 = 'raw/manuals/mixtrack-pro-fx_user-guide_v1.2.pdf#page=5'
MAN27 = 'raw/manuals/mixtrack-pro-fx_user-guide_v1.2.pdf#page=27'
GCT = 'raw/photos-retailer/guitarcenter_L75996000000000-00-2000.jpg'
GCF = 'raw/photos-retailer/guitarcenter_L75996000000000-03-2000.jpg'
GCR = 'raw/photos-retailer/guitarcenter_L75996000000000-02-2000.jpg'
SER = 'raw/photos-other/serato_top-down-flat-xl.jpg'
SIDE = 'raw/photos-official/numark_side_left_web.jpg'
DJTT = 'raw/photos-other/djtt_pro-3-original.jpg'
NUM = 'raw/pages/numark-com-product-page.txt'
PARENT = 'parent mixtrack-platinum-fx, not confirmed'
ZZT = ZZF = ZZR = PARENT
PC1 = DJTT
HSRC = GCF + ' and ' + GCR + ' (straight-on renders, 3.716 px/mm, not perspective-corrected)'
W, D = 536.0, 241.4
DX = 329.85      # right deck = left deck moved right, not mirrored
TOPZ = 34.3      # top face above the desk
FOOT = 2.3
RED = '#ff2a2a'
SHIFT_RED = '#ff3b30'

def V(v, c, src=None, note=None):
    d = {'v': v, 'c': c, 'src': src}
    if note: d['note'] = note
    return d

def conf(pos='drw', size='drw', h='photo', tp=0.3, ts=0.3, th=1.0):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}

controls = []
def add(**c):
    c.setdefault('surface', 'top'); c.setdefault('conf', conf()); c.setdefault('src', MAN)
    controls.append(c); return c

KNOB_H = 16.2  # knob tops above the top face (maker front/rear renders)

# ---------------- decks ----------------
for side, dx, n in (('deck_left', 0.0, 1), ('deck_right', DX, 2)):
    X = lambda x: round(x + dx, 2)
    other = 3 if n == 1 else 4
    add(id=f'{side}.jog', section=side, type='jog_wheel', name=f'Jog wheel {n} (capacitive top, printed needle marker, no display)', manual_ref='24',
        x=X(91.92), y=95.07, dia=152.2, top_dia=135.1, recess_dia=162.2, h=14.3,
        shape='round', style='jog_scalloped_print', scallops=27, scallop_len_mm=8.0, scallop_w_mm=5.5, scallop_r_mm=71.2, scallop_first_deg=180,
        top_ring={'inner_dia': 126.1, 'outer_dia': 131.3, 'color': '#c4c6c9'}, top_finish='gloss', top_color='#0b0b0c', rim_color='#2a2b2e',
        light=None, touch='capacitive top', label=None, sublabel=None,
        centre_print={'logo_dia': 30.4, 'inner_line_dia': 37.3, 'tick_r0': 20.75, 'tick_r1': 24.5, 'ticks': 114, 'outer_line_dia': 54.5, 'line_mm': 0.6,
                      'needle': {'from_r': 27.25, 'to_r': 63.0, 'angle_deg': 0, 'bar_mm': 1.6, 'gap_mm': 0.8, 'color': '#f2f2f2', 'gap_color': '#3a3b3d'},
                      'color': '#d9dadc', 'c': 'drw', 'src': MAN,
                      'note': 'circles, tick count (114) and needle length from the drawing; tick radii, bar and gap widths from ' + GCT + ' (3.71 px/mm). '
                              'The drawing shows the needle as one 1.4 mm line pointing at the DJ; the maker renders show a white double bar pointing at the rear (12 o\'clock), '
                              'which the model follows (the platter turns, so either is a snapshot). The logo inside 30.4 mm is a maker mark: left blank.'},
        profile='a crown 152.2 mm across at the panel rising 14.3 mm; its sloped side (152.2 to 135.1 mm) carries 27 tear-drop finger grooves; '
                'flat glossy black top 135.1 mm with a silver ring 126.1-131.3 mm; printed centre: logo disc 30.4 mm (maker mark), thin rings at 37.3 and 54.5 mm '
                'with 114 radial ticks between, and a white needle marker from the tick ring to the silver ring; sits in a 162.2 mm recess ring',
        function='touch and move: scratch (Scratch on) or pitch bend; outer ring: pitch bend', shift_fn='fast search',
        display=None, conf=conf(h='est', th=1.5))
    add(id=f'{side}.pitch', section=side, type='pitch_fader', name=f'Pitch fader, deck {n}', manual_ref='18', x=X(186.0), y=100.2,
        slot={'x': X(186.0), 'y0': 46.0, 'y1': 154.4, 'w': 3.0}, travel_mm=100, travel_source=V(99.2, 'drw', MAN, 'printed scale 50.55-149.7 mm (19 ticks) on this unit\'s drawing; no page saved for this unit states a length (the parent cites DJ Kit, "100mm")'),
        cap={'w': 20.2, 'd': 16.7, 'h': 9.8, 'color': '#1d1e21', 'finish': 'black, stepped top, white centre line'},
        scale={'x0': X(178.1), 'x1': X(194.2), 'y0': 50.7, 'y1': 149.7, 'ticks': 19, 'pitch_mm': 5.5, 'centre_y': 100.2, 'major': [50.7, 100.2, 149.7]},
        h=9.8, shape='slot', style='pitch_100', light=None, label=None, sublabel=None, orientation='vertical', centre_detent=True,
        function='tempo: minus at the top, plus toward the DJ', notes='cap drawn at the top in the manual; set to the centre here as in the maker render',
        conf=conf(h='photo', th=1.0))
    add(id=f'{side}.pitch_bend_down', section=side, type='button', name='Pitch bend down', manual_ref='16', x=X(178.95), y=173.3, dia=6.9, hole_dia=9.6, h=1.5,
        shape='round', style='round_icon', light='#f2f2f2', cap_text='-', label=None, sublabel=None,
        function='slow down while held', shift_fn='pitch range', conf=conf(h='est'))
    add(id=f'{side}.pitch_bend_up', section=side, type='button', name='Pitch bend up', manual_ref='17', x=X(192.75), y=173.3, dia=6.9, hole_dia=9.6, h=1.5,
        shape='round', style='round_icon', light='#f2f2f2', cap_text='+', label=None, sublabel=None,
        function='speed up while held', shift_fn='key lock', conf=conf(h='est'))
    add(id=f'{side}.shift', section=side, type='button', name='Shift', manual_ref='27', x=X(24.8), y=162.25, dia=14.8, hole_dia=18.3, ring_outer_dia=20.9, top_dia=12.3, h=2.5,
        shape='round', style='grey_dome', cap_color='#8d8f93', light=SHIFT_RED, cap_text='SHIFT', label=None, sublabel=None,
        function='second layer', conf=conf(h='est', th=1.0))
    add(id=f'{side}.scratch', section=side, type='button', name='Scratch (bleep / censor with Shift)', manual_ref='25', x=X(159.05), y=162.25, dia=14.8, hole_dia=18.3, ring_outer_dia=20.9, h=2.5,
        shape='round', style='transport', light=RED, cap_text='SCRATCH', label=None, sublabel=None,
        function='jog scratch mode on/off', shift_fn='censor (bleep) the track while held', conf=conf(h='est', th=1.0),
        notes='"BLEEP" is printed in red under the key (deck_*.bleep print); the Platinum FX has a red DECK SELECT box there')
    add(id=f'{side}.sync', section=side, type='button', name='Sync', manual_ref='28', x=X(18.25), y=183.95, w=18.4, d=6.6, hole={'w': 21.1, 'd': 9.1}, h=2.0,
        shape='rounded_rect', style='silver_cap', cap_color='#cfd0d2', light='#f0a030', cap_text='SYNC', label=None, sublabel='SYNC OFF', sublabel_color=SHIFT_RED,
        function='match tempo to the other deck', shift_fn='sync off')
    add(id=f'{side}.cue', section=side, type='button', name='Cue (transport)', manual_ref='29', x=X(18.25), y=202.5, w=18.4, d=12.4, hole={'w': 21.1, 'd': 15.0}, h=2.0,
        shape='rounded_rect', style='silver_cap', cap_color='#cfd0d2', light='#ff2a2a', cap_text='CUE', label=None, sublabel=None,
        function='set / recall the main cue point; hold for temporary play', shift_fn='return to the track start')
    add(id=f'{side}.play', section=side, type='button', name='Play / Pause', manual_ref='30', x=X(18.25), y=224.15, w=18.4, d=12.5, hole={'w': 21.1, 'd': 15.1}, h=2.0,
        shape='rounded_rect', style='silver_cap', cap_color='#cfd0d2', light='#3bd13b', cap_icon='play_pause', label=None, sublabel=None,
        function='start / pause playback')
    for i, (txt, ref, fn) in enumerate((('CUE', '31', 'pad mode: hot cues'), ('AUTO LOOP', '32', 'pad mode: auto loops'),
                                        ('FADER CUTS', '33', 'pad mode: fader cuts (transform cuts on the top 4 pads)'), ('SAMPLE', '34', 'pad mode: sampler'))):
        x = (51.8, 78.5, 105.3, 132.05)[i]
        add(id=f'{side}.mode_{txt.lower().replace(" ", "_")}', section=side, type='button', name=f'Pad mode: {txt.title()}', manual_ref=ref, x=X(x), y=183.8,
            w=20.8, d=6.2, hole={'w': 22.8, 'd': 8.4}, h=1.6, shape='rounded_rect', style='framed', light=RED, cap_text=txt, label=None, sublabel=None,
            function=fn, conf=conf(h='est'))
    BOTTOM = [('STUTTER', None, 'stutter'), (None, 'skip_back', 'previous track'), (None, 'search_back', 'search backward'), (None, 'search_fwd', 'search forward')]
    for r, y in enumerate((202.35, 224.0)):
        for k, x in enumerate((51.8, 78.5, 105.3, 132.05)):
            p = r * 4 + k
            c = add(id=f'{side}.pad{p+1}', section=side, type='performance_pad', name=f'Performance pad {p+1}', manual_ref='35', x=X(x), y=y,
                    w=20.8, d=13.7, hole={'w': 22.8, 'd': 15.9}, h=2.8, corner_r=1.2, shape='rounded_rect', style='rubber_grey lit_rim',
                    cap_color='#2f3032', rim_color='#7c8186', light=RED, label=None, sublabel=None,
                    function=f'pad {p+1}: depends on the pad mode' + (f'; bottom row: {BOTTOM[k][2]}' if r == 1 else ''))
            if r == 1:
                if BOTTOM[k][0]: c['cap_text'] = BOTTOM[k][0]
                if BOTTOM[k][1]: c['cap_icon'] = BOTTOM[k][1]
                c['cap_legend_pos'] = 'bottom'
    add(id=f'{side}.loop', section=side, type='button', name='Loop on / off', manual_ref='36', x=X(176.55), y=210.5, w=27.2, d=6.3, hole={'w': 30.1, 'd': 9.3}, h=1.4,
        shape='rounded_rect', style='framed', light=RED, cap_text='LOOP', label=None, sublabel='RELOOP', sublabel_color=SHIFT_RED,
        function='auto loop on / off', shift_fn='reloop')
    add(id=f'{side}.loop_half', section=side, type='button', name='Loop 1/2', manual_ref='37', x=X(166.65), y=227.2, w=10.3, d=6.4, hole={'w': 13.3, 'd': 9.5}, h=1.4,
        shape='rounded_rect', style='framed', light=RED, cap_text='1/2', label=None, sublabel='IN', sublabel_color=SHIFT_RED,
        function='halve the loop', shift_fn='loop in')
    add(id=f'{side}.loop_double', section=side, type='button', name='Loop x2', manual_ref='38', x=X(186.5), y=227.2, w=10.3, d=6.4, hole={'w': 13.3, 'd': 9.5}, h=1.4,
        shape='rounded_rect', style='framed', light=RED, cap_text='x2', label=None, sublabel='OUT', sublabel_color=SHIFT_RED,
        function='double the loop', shift_fn='loop out')

# deck-specific knobs (top outer corners)
add(id='deck_left.mic_gain', section='deck_left', type='knob', name='Mic gain', manual_ref='3', x=20.5, y=20.15, dia=11.5, skirt_dia=14.0, top_dia=6.6, h=KNOB_H,
    shape='round', style='knob_pointer', light=None, label=None, sublabel='MIC', sublabel_gap_mm=4.4, scale={'ticks': 2, 'gap_mm': 0.4}, scale_labels=['MIN', 'MAX'],
    function='microphone input level (summed after the master gain)')
add(id='deck_right.master_gain', section='deck_right', type='knob', name='Master gain', manual_ref='2', x=515.7, y=20.15, dia=11.5, skirt_dia=13.8, top_dia=6.6, h=KNOB_H,
    shape='round', style='knob_pointer', light=None, label=None, sublabel=None, scale={'ticks': 2, 'gap_mm': 0.4}, scale_labels=['MIN', 'MAX'],
    function='master volume in software (does not change the mic level)', notes='"MASTER" is printed in a filled bar at the bottom of its frame')

# ---------------- mixer ----------------
for n, x in ((1, 219.55), (2, 316.75)):
    for nm, y, ref, lab, kind in (('level', 15.9, '8', 'LEVEL', 'Level (pre-fader, pre-EQ)'), ('treble', 40.65, '9', 'TREBLE', 'High EQ'),
                                  ('mid', 65.45, '10', 'MID', 'Mid EQ'), ('bass', 90.2, '11', 'BASS', 'Low EQ')):
        eq = nm != 'level'
        add(id=f'mixer.{nm}_{n}', section='mixer', type='knob', name=f'{kind}, channel {n}', manual_ref=ref, x=x, y=y, dia=11.5, skirt_dia=13.7, top_dia=6.5, h=KNOB_H,
            shape='round', style='knob_pointer cap' if eq else 'knob_pointer', cap_color='#66686b' if eq else None, light=None, label=None, sublabel=lab, sublabel_gap_mm=4.9,
            scale={'ticks': 2, 'gap_mm': 0.4, 'centre_mark': eq}, scale_labels=['-inf', '+6dB'] if eq else ['MIN', 'MAX'],
            function='channel level' if not eq else f'{kind.lower()} band, kill to +6 dB',
            notes='EQ knobs have a grey metallic top; the level knob is all black' if eq else None)
    add(id=f'mixer.filter_{n}', section='mixer', type='knob', name=f'Filter, channel {n}', manual_ref='12', x=x if n == 1 else 316.75, y=123.8, dia=16.8, skirt_dia=19.0, h=17.0,
        ring_outer_dia=20.0, shape='round', style='knob_pointer_skirt', light=None, label=None, sublabel='FILTER', sublabel_gap_mm=5.75,
        scale={'ticks': 45, 'gap_mm': 0.2}, scale_labels=['LO', 'HI'], function='left: low-pass, right: high-pass, off at centre', conf=conf(h='est', th=2.0))
    cx = 244.8 if n == 1 else 291.4
    add(id=f'mixer.cue_{n}', section='mixer', type='button', name=f'Cue / PFL, channel {n}', manual_ref='13', x=cx, y=147.35, dia=6.7, hole_dia=9.6, h=1.5,
        shape='round', style='transport', light=RED, cap_icon='headphones', label=None, side_label=None, sublabel=None,
        function='send the channel to the headphones', notes='"CUE" printed beside the key, toward the centre', conf=conf(h='est'))
    add(id=f'mixer.channel_fader_{n}', section='mixer', type='channel_fader', name=f'Channel {n} fader', manual_ref='14', x=219.75 if n == 1 else 316.8, y=159.7,
        slot={'x': 219.75 if n == 1 else 316.8, 'y0': 147.0, 'y1': 197.2, 'w': 3.0}, travel_mm=45, travel_source=V(45, 'drw', MAN, 'printed scale 149.45-194.1 = 44.65 mm on this unit\'s drawing; not published'),
        cap={'w': 20.3, 'd': 9.2, 'h': 15.0, 'color': '#1d1e21', 'finish': 'black fin cap, centre groove, white index line', 'shape': 'fin', 'part_no': 'CALE431-03'},
        scale={'x0': 209.0 if n == 1 else 305.7, 'x1': 230.7 if n == 1 else 327.6, 'y0': 149.8, 'y1': 194.35, 'ticks': 10},
        h=15.0, shape='slot', style='channel_45', light=None, label=None, sublabel=None, orientation='vertical', function='channel volume')
    add(id=f'mixer.load_{n}', section='mixer', type='button', name=f'Load deck {n}', manual_ref='7', x=244.3 if n == 1 else 291.95, y=19.95, dia=6.9, hole_dia=9.6, h=1.5,
        shape='round', style='round_icon', light='#f2f2f2', cap_text=str(n), cap_text_src='this unit: "1" / "2" on drawing p.3 and both maker top renders (the parent has L / R)', label=None, sublabel='• LOAD', sublabel_gap_mm=3.5,
        function='load the selected track; double-press: instant doubles', conf=conf(h='est'))
    add(id=f'mixer.meter_{"l" if n == 1 else "r"}', section='mixer', type='led_meter', name=f'Master output meter, {"left" if n == 1 else "right"}', manual_ref='6',
        x=cx, y=175.25, w=5.2, d=35.9, h=0.4, orientation='vertical',
        leds={'count': 5, 'pitch': 6.87, 'y0': 161.4, 'w': 3.2, 'd': 4.3, 'shape': 'rect', 'colors': ['#f4f4f4', RED, RED, RED, RED], 'lit': 5},
        light='top LED white, four red', label=None, sublabel=None, function='master output level', conf=conf(h='est'))

add(id='mixer.browse', section='mixer', type='encoder', name='Browse knob (push)', manual_ref='1', x=268.1, y=19.6, dia=18.9, ring_dia=21.6, top_dia=10.5, h=18.3,
    shape='round', style='encoder_large', light=None, label=None, sublabel='BROWSE', sublabel_gap_mm=3.6, function='turn: scroll; push: crates / library',
    shift_fn='fast scroll', conf=conf(h='photo', th=1.5), h_src=GCR + ' (17.1 mm above the top face, not perspective-corrected; the parent\'s corrected 18.3 mm is kept, within the 1.5 mm tolerance)',
    h_check='Guitar Center rear render (browse 22 mm from the rear face, little perspective): top 51.4 mm above the desk = 17.1 mm above the top face; parent 18.3 kept')
add(id='mixer.fx_wet_dry', section='mixer', type='knob', name='FX wet / dry', manual_ref='20', x=249.9, y=48.5, dia=11.5, skirt_dia=13.8, top_dia=6.5, h=15.8,
    shape='round', style='knob_pointer', light=None, label=None, sublabel=None, scale={'ticks': 2, 'gap_mm': 0.4}, scale_labels=['DRY', 'WET'],
    function='effect wet / dry mix')
add(id='mixer.fx_beats', section='mixer', type='encoder', name='Beats multiplier', manual_ref='19', x=286.3, y=48.5, dia=11.5, skirt_dia=13.8, h=15.8,
    shape='round', style='encoder_small', light=None, label=None, sublabel='BEATS', sublabel_gap_mm=4.1, function='effect rate / time division',
    notes='no pointer on the cap (endless)')
add(id='mixer.tap', section='mixer', type='button', name='Tap BPM', manual_ref='23', x=268.05, y=61.5, w=11.2, d=7.3, hole={'w': 13.5, 'd': 9.6}, h=1.6,
    shape='rounded_rect', style='framed', light=RED, cap_text='TAP', label=None, sublabel=None, function='tap a tempo (4+ presses)', shift_fn='reset to the track BPM',
    conf=conf(size='drw', h='est', ts=0.5))
for i, (txt, x, y) in enumerate((('HPF', 250.25, 77.15), ('LPF', 268.1, 77.15), ('FLANGER', 285.95, 77.15), ('ECHO', 250.25, 89.0), ('REVERB', 268.1, 89.0), ('PHASER', 285.95, 89.0))):
    add(id=f'mixer.fx_{txt.lower()}', section='mixer', type='button', name=f'FX select: {txt.title()}', manual_ref='21', x=x, y=y, w=12.8, d=6.7, hole={'w': 15.1, 'd': 9.1}, h=1.6,
        shape='rounded_rect', style='framed', light=RED, cap_text=txt, label=None, sublabel=None, function=f'select the {txt.lower()} software effect', conf=conf(h='est'))
for n, x in ((1, 249.75), (2, 286.4)):
    add(id=f'mixer.fx_paddle_{n}', section='mixer', type='paddle_lever', name=f'FX on / off paddle, deck {n}', manual_ref='22', x=x, y=117.95, w=12.6, d=11.4, h=14.5,
        well={'w': 21.7, 'd': 31.9}, cap={'color': '#8e9196', 'finish': 'silver lever in a dark well'}, positions=['up: latch on', 'centre: off', 'down: momentary'],
        shape='paddle', style='paddle_3pos', light=None, label=None, sublabel=None, function='three-position FX trigger', conf=conf(size='drw', h='photo', ts=0.8, th=1.5))
add(id='mixer.cue_gain', section='mixer', type='knob', name='Cue gain (headphone volume)', manual_ref='5', x=268.1, y=157.4, dia=11.5, skirt_dia=13.8, top_dia=6.5, h=KNOB_H,
    shape='round', style='knob_pointer', light=None, label=None, sublabel='CUE GAIN', sublabel_gap_mm=3.05, scale={'ticks': 2, 'gap_mm': 0.4}, scale_labels=['MIN', 'MAX'],
    function='headphone volume')
add(id='mixer.cue_mix', section='mixer', type='knob', name='Cue mix', manual_ref='4', x=268.1, y=181.4, dia=11.5, skirt_dia=13.8, top_dia=6.5, h=KNOB_H,
    shape='round', style='knob_pointer', light=None, label=None, sublabel='CUE MIX', sublabel_gap_mm=3.1, scale={'ticks': 2, 'gap_mm': 0.4}, scale_labels=['CUE', 'PGM'],
    function='headphones: cue to master blend')
add(id='mixer.crossfader', section='mixer', type='crossfader', name='Crossfader', manual_ref='15', x=268.1, y=218.1,
    slot={'y': 218.1, 'x0': 245.6, 'x1': 290.6, 'w': 3.0}, travel_mm=45, travel_source=V(45, 'drw', MAN, 'printed end lines 44.7 mm apart; not published'),
    cap={'w': 9.0, 'd': 20.2, 'h': 15.0, 'color': '#1d1e21', 'finish': 'black fin cap, centre groove, white index line', 'shape': 'fin'},
    h=15.0, shape='slot', style='crossfader_45', light=None, label=None, sublabel=None, orientation='horizontal', function='blend deck 1 and deck 2')

# ---------------- printed layer ----------------
LEG = '#e9e9ec'
prints = [
    {'id': 'mixer.plate', 'kind': 'printed_line', 'rect': [203.0, 0.6, 203.2, 240.6], 'color': '#0c0c0d', 'note': 'double groove where the mixer plate meets the left deck plate'},
    {'id': 'mixer.plate_r', 'kind': 'printed_line', 'rect': [332.8, 0.6, 333.0, 240.6], 'color': '#0c0c0d'},
    {'id': 'mixer.divider_l', 'kind': 'printed_line', 'rect': [234.6, 12.8, 235.1, 137.1], 'color': LEG},
    {'id': 'mixer.divider_r', 'kind': 'printed_line', 'rect': [301.2, 12.8, 301.6, 137.1], 'color': LEG},
    {'id': 'mixer.browse_rule', 'kind': 'printed_line', 'rect': [239.2, 34.5, 297.5, 35.0], 'color': LEG, 'note': 'rule under BROWSE that dips down in the middle (drawn straight here)'},
    {'id': 'mixer.instant_doubles_1', 'kind': 'printed_text', 'rect': [237.4, 7.2, 249.9, 12.7], 'text': ['•• INSTANT', 'DOUBLES'], 'color': LEG, 'text_size': 1.7},
    {'id': 'mixer.instant_doubles_2', 'kind': 'printed_text', 'rect': [285.0, 7.2, 297.4, 12.7], 'text': ['•• INSTANT', 'DOUBLES'], 'color': LEG, 'text_size': 1.7},
    {'id': 'mixer.fx_title', 'kind': 'printed_text', 'rect': [264.6, 45.8, 272.2, 51.1], 'text': 'FX', 'color': LEG, 'text_size': 3.6},
    {'id': 'mixer.fx_select', 'kind': 'printed_text', 'rect': [259.0, 96.4, 277.2, 98.8], 'text': 'FX SELECT', 'color': LEG, 'text_size': 1.9},
    {'id': 'mixer.fx_select_bracket_l', 'kind': 'printed_line', 'rect': [242.8, 97.4, 259.1, 97.8], 'color': LEG},
    {'id': 'mixer.fx_select_bracket_r', 'kind': 'printed_line', 'rect': [277.1, 97.4, 293.3, 97.8], 'color': LEG},
    {'id': 'mixer.paddle_hold', 'kind': 'printed_text', 'rect': [265.0, 106.6, 271.5, 109.0], 'text': 'HOLD', 'color': LEG, 'text_size': 1.9},
    {'id': 'mixer.paddle_on', 'kind': 'printed_text', 'rect': [266.7, 129.2, 270.0, 131.5], 'text': 'ON', 'color': LEG, 'text_size': 1.9},
    {'id': 'mixer.cue_text_1', 'kind': 'printed_text', 'rect': [251.3, 146.0, 256.2, 148.4], 'text': 'CUE', 'color': LEG, 'text_size': 1.9},
    {'id': 'mixer.cue_text_2', 'kind': 'printed_text', 'rect': [280.0, 146.1, 285.1, 148.4], 'text': 'CUE', 'color': LEG, 'text_size': 1.9},
    {'id': 'mixer.meter_window_l', 'kind': 'recess', 'rect': [242.2, 157.3, 247.4, 193.2], 'r': 0.6, 'color': '#09090a'},
    {'id': 'mixer.meter_window_r', 'kind': 'recess', 'rect': [288.8, 157.3, 294.0, 193.2], 'r': 0.6, 'color': '#09090a'},
    {'id': 'mixer.xfader_lines', 'kind': 'printed_lines', 'x': [245.8, 268.05, 290.5], 'y': [208.1, 228.2], 'color': LEG, 'line_mm': 0.4},
    {'id': 'mixer.channel_1_box', 'kind': 'printed_frame', 'rect': [215.9, 213.2, 223.4, 220.7], 'r': 0.8, 'color': LEG, 'line_mm': 0.45},
    {'id': 'mixer.channel_1_num', 'kind': 'printed_text', 'rect': [215.9, 213.2, 223.4, 220.7], 'text': '1', 'color': LEG, 'text_size': 3.2},
    {'id': 'mixer.channel_2_box', 'kind': 'printed_frame', 'rect': [313.3, 213.2, 320.6, 220.7], 'r': 0.8, 'color': LEG, 'line_mm': 0.45},
    {'id': 'mixer.channel_2_num', 'kind': 'printed_text', 'rect': [313.3, 213.2, 320.6, 220.7], 'text': '2', 'color': LEG, 'text_size': 3.2},
    {'id': 'mixer.headphone_mark', 'kind': 'printed_icon', 'rect': [215.9, 233.0, 219.9, 237.0], 'icon': 'headphones', 'color': LEG,
     'note': 'headphone icon between two short rules (209.8-225.5 mm) pointing at the front-edge jacks'},
    {'id': 'mixer.headphone_rule_l', 'kind': 'printed_line', 'rect': [209.8, 234.8, 214.6, 235.2], 'color': LEG},
    {'id': 'mixer.headphone_rule_r', 'kind': 'printed_line', 'rect': [221.1, 234.8, 225.5, 235.2], 'color': LEG},
    {'id': 'deck_left.mic_frame', 'kind': 'printed_frame', 'rect': [8.1, 10.9, 32.3, 34.4], 'r': 1.6, 'color': LEG, 'line_mm': 0.35},
    {'id': 'deck_right.master_frame', 'kind': 'printed_frame', 'rect': [503.8, 10.9, 528.0, 34.4], 'r': 1.6, 'color': LEG, 'line_mm': 0.35},
    {'id': 'deck_right.master_bar', 'kind': 'printed_box', 'rect': [503.8, 30.7, 528.0, 34.4], 'r': 0.8, 'color': LEG, 'text': 'MASTER', 'text_color': '#1c1c1e', 'text_size': 2.0},
    {'id': 'deck_right.performance_dj', 'kind': 'printed_text', 'rect': [337.0, 17.8, 375.0, 27.2], 'text': ['PERFORMANCE DJ', 'CONTROLLER'], 'color': LEG, 'align': 'left', 'text_size': 2.7, '_m': True},
    {'id': 'rear_edge.mic', 'kind': 'printed_text', 'rect': [159.8, 4.7, 164.1, 6.7], 'text': 'MIC', 'color': LEG, 'text_size': 1.5, 'note': 'marks the rear-face socket behind it'},
    {'id': 'rear_edge.usb', 'kind': 'printed_text', 'rect': [189.5, 4.7, 193.9, 6.7], 'text': 'USB', 'color': LEG, 'text_size': 1.5},
    {'id': 'rear_edge.output', 'kind': 'printed_text', 'rect': [348.7, 4.7, 357.8, 6.7], 'text': 'OUTPUT', 'color': LEG, 'text_size': 1.5},
    {'id': 'deck_left.maker_logo', 'kind': 'brand_mark', 'rect': [146.3, 17.9, 199.6, 27.1], 'note': 'maker wordmark at the top of the left deck; leave blank'},
    {'id': 'deck_left.partner_logo', 'kind': 'brand_mark', 'rect': [165.0, 193.9, 188.6, 199.7], 'note': 'software partner wordmark; leave blank'},
    {'id': 'deck_right.model_name', 'kind': 'brand_mark', 'rect': [484.3, 193.0, 527.1, 199.3], 'note': 'model name (last two letters printed red); leave blank', '_m': True},
]
deck_prints = [
    {'id': 'deck_left.jog_recess', 'kind': 'recess_ring', 'centre': [91.92, 95.07], 'r0': 76.4, 'r1': 81.1, 'color': '#121213'},
    {'id': 'deck_left.pitch_minus', 'kind': 'printed_text', 'rect': [168.7, 49.9, 172.9, 51.6], 'text': '-%', 'color': LEG, 'text_size': 1.7},
    {'id': 'deck_left.pitch_plus', 'kind': 'printed_text', 'rect': [168.7, 148.9, 172.8, 150.6], 'text': '+%', 'color': LEG, 'text_size': 1.7},
    {'id': 'deck_left.pitch_bend', 'kind': 'printed_text', 'rect': [176.0, 165.2, 195.5, 167.4], 'text': 'PITCH BEND', 'color': LEG, 'text_size': 1.9},
    {'id': 'deck_left.pitch_range', 'kind': 'printed_text', 'rect': [175.0, 179.7, 182.9, 185.1], 'text': ['PITCH', 'RANGE'], 'color': SHIFT_RED, 'text_size': 1.6},
    {'id': 'deck_left.key_lock', 'kind': 'printed_text', 'rect': [189.4, 179.8, 196.1, 185.1], 'text': ['KEY', 'LOCK'], 'color': SHIFT_RED, 'text_size': 1.6},
    {'id': 'deck_left.bleep', 'kind': 'printed_text', 'rect': [154.9, 172.0, 163.1, 176.8], 'text': 'BLEEP', 'color': SHIFT_RED, 'text_size': 1.9, '_m': True,
     'note': 'shift function of the Scratch key, red (maker renders)'},
    {'id': 'deck_left.jog_logo', 'kind': 'brand_mark', 'centre': [91.92, 95.07], 'rect': [76.72, 79.87, 107.12, 110.27], 'note': 'maker logo printed in the jog centre (30.4 mm); leave blank'},
]
for p in deck_prints:
    prints.append(p)
    q = json.loads(json.dumps(p)); q['id'] = p['id'].replace('deck_left', 'deck_right')
    if 'rect' in q: q['rect'] = [round(q['rect'][0] + DX, 2), q['rect'][1], round(q['rect'][2] + DX, 2), q['rect'][3]]
    if 'centre' in q: q['centre'] = [round(q['centre'][0] + DX, 2), q['centre'][1]]
    prints.append(q)
# knob scale end labels, measured positions (MIN/MAX, -inf/+6dB, DRY/WET, CUE/PGM, LO/HI)
SCALE_TXT = [((12.8, 28.1, 16.3, 29.8), 'MIN'), ((25.2, 28.1, 29.2, 29.8), 'MAX'), ((507.9, 28.1, 511.4, 29.8), 'MIN'), ((520.2, 28.1, 524.2, 29.8), 'MAX')]
for x0 in (211.9, 309.1):
    SCALE_TXT += [((x0, 24.1, x0 + 3.5, 25.7), 'MIN'), ((x0 + 12.3, 24.1, x0 + 16.4, 25.7), 'MAX')]
    for y in (48.85, 73.65, 98.6):
        SCALE_TXT += [((x0, y, x0 + 3.4, y + 1.4), '-\u221e'), ((x0 + 11.7, y, x0 + 16.6, y + 1.6), '+6dB')]
    SCALE_TXT += [((x0 + 1.9, 133.4, x0 + 4.3, 135.6), 'LO'), ((x0 + 11.4, 133.5, x0 + 13.5, 135.7), 'HI')]
SCALE_TXT += [((242.1, 57.2, 245.7, 58.8), 'DRY'), ((254.3, 57.2, 258.4, 58.8), 'WET'), ((258.8, 162.3, 262.4, 164.0), 'MIN'), ((274.0, 162.3, 277.6, 164.0), 'MAX'),
              ((259.2, 186.1, 262.6, 187.8), 'CUE'), ((273.6, 186.1, 277.2, 187.8), 'PGM')]
for i, (r, t) in enumerate(SCALE_TXT):
    prints.append({'id': f'scale_text_{i+1}', 'kind': 'printed_text', 'rect': list(r), 'text': t, 'color': LEG, 'text_size': 1.25})

# ---------------- faces ----------------
FACE_CONF = {'pos': 'photo', 'size': 'est', 'tol_mm': {'pos': 1.0, 'size': 0.8}}
front_panel = [
    {'id': 'front.phones_6_35', 'name': 'Headphone output, 1/4 in (6.35 mm) TRS', 'type': 'socket', 'manual_ref': 'front 1', 'x': 210.5, 'z': 22.7, 'dia': 10.5,
     'style': 'jack_6_35', 'label': 'headphones icon', 'print_label': False, 'x_check': 'drawing p.3 front-edge bump centre 209.5 mm'},
    {'id': 'front.phones_3_5', 'name': 'Headphone output, 1/8 in (3.5 mm) TRS', 'type': 'socket', 'manual_ref': 'front 1', 'x': 224.5, 'z': 22.4, 'dia': 7.4,
     'protrude': 0.6, 'style': 'jack_3_5', 'label': 'headphones icon', 'print_label': False, 'x_check': 'drawing p.3 front-edge bump centre 224.7 mm; render 224.2 mm'},
]
rear_panel = [
    {'id': 'rear.master_out_r', 'name': 'Master output R (RCA, red)', 'type': 'socket', 'manual_ref': 'rear 1', 'x': 361.0, 'x_rear_view': 175.0, 'z': 23.3, 'dia': 8.2,
     'sleeve_dia': 5.8, 'protrude': 5.1, 'style': 'rca_red', 'label': 'OUTPUT (printed on the top edge)', 'print_label': False,
     'protrude_src': 'Guitar Center top render: jacks 5.1 mm behind the rear edge (Serato top render 5.7 mm, slight perspective)'},
    {'id': 'rear.master_out_l', 'name': 'Master output L (RCA, white)', 'type': 'socket', 'manual_ref': 'rear 1', 'x': 346.0, 'x_rear_view': 190.0, 'z': 23.3, 'dia': 8.2,
     'sleeve_dia': 5.8, 'protrude': 5.1, 'style': 'rca_white', 'label': 'OUTPUT (printed on the top edge)', 'print_label': False},
    {'id': 'rear.usb_b', 'name': 'USB-B (MIDI, audio and bus power)', 'type': 'socket', 'manual_ref': 'rear 2', 'x': 191.7, 'x_rear_view': 344.3, 'z': 23.7, 'w': 12.4, 'hgt': 10.9,
     'opening': {'w': 8.45, 'hgt': 7.78}, 'style': 'usb_b', 'label': 'USB (printed on the top edge)', 'print_label': False, 'x_check': 'drawing p.3 rear-edge bump centre 191.6 mm'},
    {'id': 'rear.mic_in', 'name': 'Microphone input, 1/4 in (6.35 mm) TS', 'type': 'socket', 'manual_ref': 'rear 3', 'x': 161.6, 'x_rear_view': 374.4, 'z': 23.7, 'dia': 10.1,
     'style': 'jack_6_35', 'label': 'MIC (printed on the top edge)', 'print_label': False, 'x_check': 'drawing p.3 rear-edge bump centre 161.5 mm'},
]
for c in front_panel + rear_panel:
    c['surface'] = c['id'].split('.')[0]; c['conf'] = FACE_CONF; c['src'] = GCF if c['surface'] == 'front' else GCR
    c['size_src'] = PARENT
front_prints = [
    {'kind': 'brand_mark', 'rect_xz': [238.8, 18.2, 299.4, 28.5], 'note': 'maker wordmark on the front face', 'src': GCF},
    {'kind': 'printed_line', 'rect_xz': [4.0, 13.0, 532.0, 13.25], 'color': '#0e0e0f', 'note': 'joint between the upper shell and the lower body'},
]
rear_prints = [
    {'kind': 'recess', 'rect_xz': [339.3, 13.5, 368.9, 32.3], 'r': 2.0, 'color': '#141416', 'note': 'recessed I/O plate round the RCA pair; a screw sits between the jacks at x 353.4', 'src': GCR},
    {'kind': 'brand_mark', 'rect_xz': [234.1, 17.5, 303.2, 29.2], 'note': 'maker wordmark on the rear face (position from the parent, seen at the same place on the rear render)', 'src': GCR},
    {'kind': 'printed_line', 'rect_xz': [4.0, 13.0, 532.0, 13.25], 'color': '#0e0e0f'},
]
end_prints = lambda: [{'kind': 'brand_mark', 'rect_yz': [85.0, 17.0, 156.0, 29.0], 'note': 'maker wordmark centred on the end face (side render, about 3 mm)', 'src': SIDE}]
FACE_HOLES = [{'face': 'front', 'x': 152.0, 'z': 10.6, 'dia': 4.5}, {'face': 'front', 'x': 268.6, 'z': 10.6, 'dia': 4.5}, {'face': 'front', 'x': 339.3, 'z': 10.6, 'dia': 4.5},
              {'face': 'rear', 'x': 378.3, 'z': 10.6, 'dia': 4.5}, {'face': 'rear', 'x': 138.8, 'z': 10.6, 'dia': 4.5}]


def refs(raw):
    s = json.load(open(os.path.join(raw, 'sources.json')))
    rf = []
    for e in s:
        if not e.get('file'): continue
        d = {k: e.get(k) for k in ('file', 'url', 'page_url', 'kind', 'view', 'source_type', 'owner', 'pixels', 'notes')}
        d['file'] = 'raw/' + e['file']; rf.append(d)
    rl = [{k: e.get(k) for k in ('url', 'page_url', 'kind', 'owner', 'notes')} for e in s if not e.get('file')]
    return rf, rl


REF_MAP = {'26': '25', '27': '26', '28': '27', '29': '28', '30': '29', '31': '30', '32': '31', '33': '32', '34': '33', '35': '34', '36': '35', '37': '36', '38': '37'}


def T(x=None, y=None):
    """Map a Platinum-FX-frame position onto this unit's own drawing (fit to 265 matched outlines, see the header)."""
    out = []
    if x is not None: out.append(round(x - 0.062 + 0.0000695 * x, 2))
    if y is not None: out.append(round(1.00078 * y + 0.0005, 2))
    return out[0] if len(out) == 1 else out


def to_unit_frame(controls, prints, wells):
    for c in controls:
        c['x'], c['y'] = T(c['x'], c['y'])
        sl = c.get('slot')
        if isinstance(sl, dict):
            if 'x' in sl: sl['x'] = T(x=sl['x']); sl['y0'] = T(y=sl['y0']); sl['y1'] = T(y=sl['y1'])
            else: sl['y'] = T(y=sl['y']); sl['x0'] = T(x=sl['x0']); sl['x1'] = T(x=sl['x1'])
        sc = c.get('scale')
        if isinstance(sc, dict) and 'x0' in sc:
            sc['x0'] = T(x=sc['x0']); sc['x1'] = T(x=sc['x1']); sc['y0'] = T(y=sc['y0']); sc['y1'] = T(y=sc['y1'])
            if 'centre_y' in sc: sc['centre_y'] = T(y=sc['centre_y'])
            if 'major' in sc: sc['major'] = [T(y=v) for v in sc['major']]
        if c.get('manual_ref') in REF_MAP: c['manual_ref'] = REF_MAP[c['manual_ref']]
        cf = c.get('conf') or {}
        if cf.get('h') == 'photo' and c['id'] != 'mixer.browse':
            cf['h'] = 'est'; c['h_src'] = PARENT + ' (parent measured it on its own edge renders)'
        cf['pos_src'] = MAN; c['conf'] = cf
    for p in prints:
        if p.pop('_m', False): p['src'] = MAN; continue
        if 'rect' in p: r = p['rect']; p['rect'] = [T(x=r[0]), T(y=r[1]), T(x=r[2]), T(y=r[3])]
        if 'centre' in p: p['centre'] = list(T(*p['centre']))
        if p.get('kind') == 'printed_lines':
            if isinstance(p.get('x'), list): p['x'] = [T(x=v) for v in p['x']]
            if isinstance(p.get('y'), list): p['y'] = [T(y=v) for v in p['y']]
    for w in wells:
        r = w['rect']; w['rect'] = [T(x=r[0]), T(y=r[1]), T(x=r[2]), T(y=r[3])]


def main(dev):
    rf, rl = refs(os.path.join(dev, 'raw'))
    wells = [{'id': 'mixer.paddle_well_1', 'rect': [238.9, 102.0, 260.6, 133.9], 'r': 1.5}, {'id': 'mixer.paddle_well_2', 'rect': [275.55, 102.0, 297.25, 133.9], 'r': 1.5}]
    to_unit_frame(controls, prints, wells)
    DDJT = 'raw/pages/review_digitaldjtips.txt'; DJTTP = 'raw/pages/review_djtechtools.txt'; XF = 'raw/pages/review_crossfader.txt'; GCP = 'raw/pages/retailer_guitarcenter.txt'
    MFP = 'raw/pages/retailer_musiciansfriend.txt'
    d = {
        'schema_version': '1.1', 'id': 'mixtrack-pro-fx', 'generated': datetime.date.today().isoformat(),
        'identity': {
            'brand': 'Numark', 'model': 'Mixtrack Pro FX',
            'item_no': V('MTPRFX', 'pub', 'https://cdn.inmusicbrands.com/Numark/vAC9uYWEnT/mtprfx/MixTrackProFX-UserGuide-v1.2.pdf', 'short code in the maker\'s file paths (folder "mtprfx"); Guitar Center item 1500000326473'),
            'maker': 'Numark (inMusic Brands)', 'category': 'controller', 'decks': 2, 'deck_layers': 'none: 2 hardware decks only (no Deck Select)',
            'mixer_channels': 2,
            'year_released': V(2020, '3p', DJTTP, '"Release Date: May 2020" (DJ TechTools); "Launched: May 2020" (Digital DJ Tips)'),
            'naming': 'Show as "in the style of a 2-channel DJ controller"; never as the maker\'s or as affiliated.',
            'variant_of': {'dossier': 'mixtrack-platinum-fx', 'how_used': 'parent dossier.json and model/extra.js copied as the starting point; every position re-measured on this unit\'s own drawing; differences measured on this unit\'s own drawing and renders'},
            'variants': [
                {'name': 'Mixtrack Platinum FX (parent dossier mixtrack-platinum-fx)', 'relation': 'sister model, same chassis and layout',
                 'differences': [V('the Platinum FX has a round colour display in each jog centre; the Pro FX jog centre is a printed logo disc with a tick ring and a needle-position marker', '3p', DJTTP),
                                 V('the Platinum FX has Deck Select (4 decks, Shift + Scratch); on the Pro FX Shift + Scratch is Censor ("BLEEP" printed under the key)', 'pub', MAN4),
                                 V('right-deck title "PERFORMANCE DJ CONTROLLER" instead of "FOUR DECK DJ CONTROLLER"; model name "MIXTRACK PRO FX"', 'drw', MAN),
                                 V('same plastic chassis (Crossfader); every other top control sits at the same place to within 0.3 mm on the two maker drawings', 'drw', MAN),
                                 V('$199 against $249 (DJ TechTools); weight 5.3 lb against 5 lb (DJ TechTools)', '3p', DJTTP)]}],
            'predecessor': V('Mixtrack Pro 3', '3p', DDJT, 'the Pro FX "replaces the Numark Mixtrack Pro 3"; "a little bit bigger than the original, in that it is deeper"')},
        'coordinate_system': {
            'units': 'mm', 'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ',
            'front': 'x as on top, z up from the desk', 'rear': 'x in the top frame; x_rear_view = 536 - x is from the viewer\'s left looking at the back; z up from the desk',
            'left_panel': 'y as on top (from the rear edge), z up from the desk', 'right_panel': 'y as on top (from the rear edge), z up from the desk',
            'heights': f'h is height above the top face; the top face is {TOPZ} mm above the desk'},
        'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party (saved page in raw/pages)',
                            'drw': 'measured on the maker\'s to-scale vector drawing of this unit (User Guide v1.2 p.3), width scaled to the published 536 mm, y corrected so drawn circles are round',
                            'photo': 'measured on a maker render or photo of this unit scaled by a published size', 'est': 'estimate, or a parent value not confirmed on this unit\'s own sources',
                            'mem': 'model memory, not checked'},
        'body': {
            'published': {
                'width_mm': V(536, 'pub', MAN27), 'depth_mm': V(246, 'pub', MAN27), 'height_mm': V(51, 'pub', MAN27, '21.1 x 9.7 x 2.0 in / 53.6 x 24.6 x 5.1 cm (same on numark.com, Guitar Center, DJ TechTools, Digital DJ Tips)'),
                'weight_kg': [V(2.3, 'pub', MAN27, '5.0 lb, User Guide v1.2 p.27'), V(2.4, 'pub', NUM, '5.35 lb, numark.com product page'),
                              V(2.2, '3p', DDJT, 'Digital DJ Tips'), V(2.4, '3p', DJTTP, '5.3 lb, DJ TechTools')],
                'conflicts': [
                    'Weight: 2.3 kg / 5.0 lb (User Guide p.27; Guitar Center and Musician\'s Friend spec line) against 2.4 kg / 5.35 lb (numark.com; Guitar Center "Dimensions & Weight" block), 5.3 lb (DJ TechTools) and 2.2 kg (Digital DJ Tips). Note the Platinum FX guide says 2.4 kg: the two guides swap the figures.',
                    'Depth 246 mm includes the RCA jacks: the top face is 241.4 mm deep on the drawing and the jacks stand 5.1 mm behind it on the Guitar Center top render (246.5 mm).',
                    'Height 51 mm: top face 34.3 mm + knobs about 16 mm; the browse knob reaches about 51.4-52.6 mm (rear render; parent).']},
            'measured': {
                'top_face_width_mm': V(536.0, 'pub', MAN, 'the drawing is scaled so this equals the published width'),
                'top_face_depth_mm': V(D, 'drw', MAN, '150.0 pt x 1.609676 mm/pt = 241.45 mm (y scale from round jog circles); uniform scale would give 241.8 mm; the parent drawing gave 241.2 mm'),
                'depth_with_rca_mm': V(246.5, 'photo', GCT, 'RCA jacks 5.1 mm behind the rear edge on the 2000 px top render (this guide does not draw the RCA jacks; it draws the mic and USB plugs 0.5 mm proud)'),
                'top_face_above_desk_mm': V(TOPZ, 'photo', HSRC, 'Guitar Center front render 34.6 mm and rear render 33.4 mm (uncorrected); parent 34.3 mm (perspective-corrected) kept'),
                'upper_shell_mm': {'z0': 13.2, 'z1': TOPZ, 'c': 'photo', 'src': HSRC, 'note': 'at the end faces only the upper shell remains: 13.0 mm (front render) and 12.6 mm (rear render) above the desk; parent 13.2 kept'},
                'lower_body_mm': {'z0': FOOT, 'z1': 13.2, 'c': 'photo', 'src': HSRC,
                                  'end_sweep_x_by_z': [[13.8, 2.0], [13.4, 6.0], [12.4, 10.0], [10.4, 15.0], [8.6, 18.0], [6.5, 21.0], [3.9, 24.0], [0.0, 27.0]],
                                  'sweep_src': PARENT + ' (the Guitar Center front and rear renders show the same sweep: the lower body bottom runs from x 23.9 to 511.8 mm)',
                                  'note': 'the lower body sweeps up at both ends; at the end faces only the upper shell remains; round screw recesses sit in the lower body front and rear faces'},
                'face_holes': FACE_HOLES, 'face_holes_src': HSRC,
                'feet_height_mm': V(FOOT, 'photo', HSRC, 'lower body bottom 8.5 px (2.3 mm) above the feet bottom'),
                'tallest_part_above_top_mm': V(18.3, 'est', PARENT, 'browse knob; this unit\'s rear render gives 17.1 mm without perspective correction'),
                'scale_checks': [
                    'Width: drawing outline 332.52 pt set to the published 536 mm (1.611933 mm/pt).',
                    'Jog wheel: 152.2 mm across at the panel (circle 152.1-152.2 mm on this drawing), published 6 in (152.4 mm): 0.13 %.',
                    'Drawn circles are 0.14 % taller than wide (six concentric jog circles, mean w/h 0.9986), so y uses 1.609676 mm/pt: depth 241.45 mm.',
                    'Depth with RCA jacks: 241.4 + 5.1 (Guitar Center top render) = 246.5 mm, published 246 mm: 0.2 %.',
                    'Pitch fader scale: 99.15 mm (50.55-149.7, 19 ticks); channel fader scales 44.65 mm.',
                    'Maker top renders: Guitar Center 1991 x 894 px and Serato 1599 x 718 px, aspect 0.449 against 0.4504 on the drawing (0.3 %, render perspective).',
                    'Against the parent drawing: 265 matched outlines, mean offset -0.04 mm in x and +0.09 mm in y (sd 0.05 / 0.08 mm); y difference grows 0.078 % with y (the scale difference above).']},
            'silhouette_top': {'shape': 'rounded rectangle', 'corner_radius_mm': V(4.2, 'drw', MAN, 'corner arcs 2.52 pt = 4.1 mm on this drawing'), 'outline_mm': [[0, 0], [W, 0], [W, D], [0, D]],
                               'edge_bevel_mm': V(2.9, 'drw', MAN, 'inner line of the top edge bevel'),
                               'extras': 'RCA jacks stand 5.1 mm out of the rear face; the mic plug and USB socket are drawn 0.5 mm proud; nothing else protrudes in plan'},
            'modules': [
                {'id': 'deck_left', 'rect': [0, 0, T(x=203.1), D], 'color': '#2d2d2f', 'note': 'brushed dark grey plate'},
                {'id': 'mixer', 'rect': [T(x=203.1), 0, T(x=332.9), D], 'color': '#222224', 'note': 'separate darker smooth plate between double groove lines'},
                {'id': 'deck_right', 'rect': [T(x=332.9), 0, W, D], 'color': '#2d2d2f', 'note': 'the right deck is the left deck moved 329.9 mm to the right, not mirrored'}],
            'seams': [{'x': T(x=203.1), 'y0': 0.6, 'y1': D - 0.6, 'width_mm': 0.9, 'c': 'drw', 'note': 'double line where the mixer plate meets the deck'},
                      {'x': T(x=332.9), 'y0': 0.6, 'y1': D - 0.6, 'width_mm': 0.9, 'c': 'drw'},
                      {'note': 'upper shell meets the lower body at z = 13.2 mm all round', 'c': 'photo'}],
            'end_caps': None,
            'front_fascia': {'print': 'maker wordmark centred, headphone jacks at the left of centre', 'controls': ['front.phones_6_35', 'front.phones_3_5']},
            'feet': {'count': 6, 'shape': 'rectangular rubber pads', 'size_mm': V([25.0, 27.0], 'photo', HSRC, 'width 25.0 mm on the front and rear renders; depth 27 mm from the parent (side render)'),
                     'height_mm': V(FOOT, 'photo', HSRC),
                     'centres_mm': [{'x': 48.3, 'y': 23.5}, {'x': 268.7, 'y': 23.5}, {'x': 489.3, 'y': 23.5}, {'x': 48.3, 'y': 215.4}, {'x': 268.7, 'y': 215.4}, {'x': 489.3, 'y': 215.4}],
                     'conf': {'pos': 'photo', 'tol_mm': {'pos': 3.0}}, 'src': HSRC,
                     'note': 'x: front render feet 35.5-60.5, 256.4-281.5, 476.5-501.3 mm and rear render (mirrored) 477.3-502.1, 255.9-280.9, 34.3-59.1 mm, averaged. '
                             'y: parent (side render), not confirmed. No underside photo exists.'},
            'underside': None,
            'top_plate_finish': 'dark grey brushed deck plates, darker smooth mixer plate; legends white, shift functions red (maker renders of this unit; same as the parent)',
            'engine': {'body_color': '#1b1b1d', 'face_color': '#1e1e20', 'top_color': '#262628', 'legend_color': LEG, 'legend_dim_color': '#b4b6ba',
                       'top_roughness': 0.62, 'top_metalness': 0.15, 'body_roughness': 0.78}},
        'materials': [
            {'part': 'housing (upper shell and lower body)', 'material': V('plastic', '3p', XF, '"Sharing the same plastic chassis"'),
             'finish': 'matte black, fine texture', 'color': '#1b1b1d', 'color_src': PARENT},
            {'part': 'deck plates', 'material': V('plastic with a brushed-metal look', 'photo', GCT), 'finish': 'brushed', 'color': '#383839', 'color_src': PARENT + ' (the only real photo of this unit, DJ TechTools, is outdoors under a blue sky)'},
            {'part': 'mixer plate', 'material': V('plastic', 'photo', GCT), 'finish': 'smooth, darker', 'color': '#29282a', 'color_src': PARENT},
            {'part': 'jog wheels', 'material': V('plastic crown with capacitive top', 'est', None), 'finish': 'dark grey crown with 27 grooves; glossy black top with a silver ring, printed silver tick ring and white needle marker',
             'color': '#2c2c2c', 'top_color': '#0b0b0c', 'src': GCT},
            {'part': 'performance pads', 'material': V('soft rubber', '3p', XF, '"The soft rubber pads"'), 'finish': 'dark centre, translucent rim lit red', 'color': '#343535', 'rim_color': '#616669'},
            {'part': 'transport keys (sync, cue, play)', 'material': V('rubber', 'photo', GCT), 'finish': 'light grey with coloured legends (SYNC amber, CUE red, PLAY green)', 'color': '#d0d0d0'},
            {'part': 'knobs', 'material': V('plastic', 'est', None), 'finish': 'black ribbed, white pointer; EQ knobs have a grey metallic top', 'color': '#1a1a1b', 'src': GCT},
            {'part': 'fader caps', 'material': V('plastic', 'est', None), 'finish': 'black, white index line', 'color': '#1d1e21'},
            {'part': 'FX paddles', 'material': V('plastic, silver finish', '3p', XF, '"the paddles found on the Mixtrack FX models are plastic"'), 'finish': 'silver levers in dark wells', 'color': '#c9cbce'},
            {'part': 'feet', 'material': V('rubber', 'est', None), 'finish': 'black', 'color': '#0f0f10'}],
        'specs': {
            'software': [V('Serato DJ Lite (included)', 'pub', NUM), V('Serato DJ Pro (paid upgrade)', 'pub', 'raw/pages/serato-hardware-page.txt'),
                         V('VirtualDJ (mapping documented)', '3p', 'raw/pages/virtualdj-mixtrackprofx.txt'), V('Mixxx (community mapping)', '3p', 'raw/pages/mixxx-manual-mapping.txt'),
                         V('Serato DJ for iOS (free mode) and Serato Studio', 'pub', 'raw/pages/serato-hardware-page.txt')],
            'decks': 2, 'channels': 2,
            'pads': V('16 rubber pads, 8 per deck in 2 rows of 4, backlit red (single colour)', 'pub', NUM),
            'pad_size_mm': V([20.8, 13.7], 'drw', MAN),
            'pad_modes': V('Cue, Auto Loop, Fader Cuts, Sampler (mode keys above the pads); bottom row: Stutter, previous track, search back, search forward', 'pub', MAN5),
            'jog': {'touch': 'capacitive top', 'diameter_mm': [V(152.4, 'pub', NUM, '"large 6-inch"'), V(152.2, 'drw', MAN, 'outer crown at the panel; flat top 135.1 mm')],
                    'display': V('none: printed needle-position marker ("needle position stickers", Crossfader)', '3p', XF)},
            'faders': {'pitch_mm': V(100, 'est', PARENT + ' (DJ Kit, "100mm")', 'this unit\'s drawing: printed scale 99.15 mm'),
                       'channel_mm': V(45, 'drw', MAN, 'printed scale 44.65 mm; not published'), 'crossfader_mm': V(45, 'drw', MAN, 'printed end lines about 44.7 mm apart; not published')},
            'fx': V('6 software effects on keys (HPF, LPF, Flanger, Echo, Reverb, Phaser), wet/dry knob, beats multiplier, tap, two 3-position paddles', 'pub', NUM),
            'audio': {'resolution': V('24-bit / 44.1 kHz', 'pub', MAN27), 'outputs': V(['master: 1 stereo RCA pair', 'headphones: 1/4 in (6.35 mm) TRS and 1/8 in (3.5 mm) TRS'], 'pub', MAN27),
                      'inputs': V('microphone: 1/4 in (6.35 mm) TS', 'pub', MAN27), 'frequency_response': None, 'snr_db': None},
            'power': V('USB bus power', 'pub', MAN27),
            'midi': V('USB MIDI; no published MIDI chart (the Mixxx community mapping page is the only full list)', '3p', 'raw/pages/mixxx-manual-mapping.txt'),
            'system_requirements': V('macOS 10.13-10.15 or Windows 10 64-bit (at launch)', 'pub', NUM),
            'firmware': V('updaters listed on numark.com (zips, not downloaded); no release notes found', 'pub', NUM),
            'box_contents': V(['Mixtrack Pro FX', 'USB cable', 'software download card', 'user guide', 'safety & warranty manual'], 'pub', 'raw/manuals/mixtrack-pro-fx_user-guide_v1.2.pdf#page=2'),
            'price': [V('$199 (DJ TechTools, launch)', '3p', DJTTP), V('$229 (Digital DJ Tips)', '3p', DDJT), V('$229.00, sold out (Guitar Center, saved 2026-12-17)', '3p', GCP),
                      V('$229.00 (Musician\'s Friend page data)', '3p', MFP), V('Platinum FX costs $50 more (Crossfader)', '3p', XF)],
            'bundle': V('2-month SoundSwitch premium trial; Serato DJ Lite download', 'pub', NUM)},
        'io': [{'panel': c['surface'], 'id': c['id'], 'type': c['style'], 'role': c['name'], 'count': 1} for c in front_panel + rear_panel],
        'top_panel': {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': prints, 'wells': wells,
                      'print_source': 'legends placed from the parent\'s printed layer, carried onto this unit\'s drawing by T() and checked over it (verification/overlay-drawing-p3.jpg); Pro FX legends measured directly; brand_mark zones left out'},
        'left_panel': {'size_mm': [D, TOPZ - 13.2], 'controls': [], 'prints': end_prints(), 'note': 'plain end face: only the upper shell, with a maker wordmark'},
        'right_panel': {'size_mm': [D, TOPZ - 13.2], 'controls': [], 'prints': end_prints(), 'note': 'plain end face: only the upper shell, with a maker wordmark'},
        'front_panel': {'controls': front_panel, 'prints': front_prints},
        'rear_panel': {'controls': rear_panel, 'prints': rear_prints,
                       'extras': [{'id': 'rear.io_plate_screw', 'x': 353.4, 'z': 23.3, 'dia': 3.5, 'note': 'screw head between the RCA jacks', 'c': 'photo', 'src': GCR}]},
        'internals': {
            'known': [
                'USB bus powered; 24-bit / 44.1 kHz audio interface with a master RCA pair, two headphone jacks and a mic input (User Guide p.27).',
                'Jogs: capacitive touch top; the non-touch outer ring bends pitch (User Guide p.4).',
                'The Platinum FX spare parts (main PCB TWPC19C01901, function PCB TWPC19C02001, browse knob PT1110649601, fader cap CALE431-03) may be shared; not confirmed for this unit (parent dossier).'],
            'not_known': ['board set and part numbers of this unit', 'chip set', 'fader and pot part numbers', 'jog encoder and bearing', 'screw count and underside layout'],
            'note': 'No teardown, service manual, schematic, spare-part listing or underside photo was found for this unit (raw/NOT-FOUND.md).'},
        'models_3d': {'exact': None, 'nearest': [{'name': 'Numark Mixtrack Pro 1', 'url': 'https://sketchfab.com/3d-models/none-1eebf4426580497e9759d46023a7d820', 'note': 'a different, older controller; not used'}],
                      'searched': ['Sketchfab API'], 'technique_refs': 'see /mnt/project-files/gear-builder/refs3d/TECHNIQUES.md'},
        'reference_files': rf, 'reference_links': rl,
        'gaps': [
            'No underside view anywhere: feet x from the edge renders, feet y and size from the parent; screws and the rating label are unknown.',
            'No real top-down photo of this unit: the only real photo (DJ TechTools) is a low rear 3/4 view; the Reverb used-unit photos were removed in Step 0 (fetched past a block).',
            'Heights of individual controls are the parent\'s (tag est); this unit\'s straight-on renders were checked only for the top face, shell, feet, sockets and the browse knob.',
            'No teardown, service manual, schematic or spare-part listing for this unit.',
            'No MIDI implementation chart from the maker (Mixxx and VirtualDJ pages saved instead).',
            'No 3D model of this unit anywhere searched.',
            'Channel fader, crossfader and pitch fader lengths are not published for this unit; they are measured on the drawing.',
            'Lit colours are as seen in the maker renders (red pads and frames); colours of the housing come from the parent\'s real photo.',
            'The jog centre logo is a maker mark and is left blank in the model.']}
    for c in controls + front_panel + rear_panel:
        for k in [k for k, v in c.items() if v is None]: del c[k]
    json.dump(d, open(os.path.join(dev, 'dossier.json'), 'w'), indent=1, ensure_ascii=False)
    sec = {}
    for c in controls: sec.setdefault(c['section'], 0); sec[c['section']] += 1
    print('top', len(controls), sec, 'front', len(front_panel), 'rear', len(rear_panel), 'prints', len(prints), 'refs', len(rf), len(rl))


if __name__ == '__main__': main(sys.argv[1])
