"""Write dossier.json for ddj-rev7 from the measured values (manual DRI1713D p.12 top, p.13 front/rear vectors,
maker top render for colours). usage: python3 -I tools/build_dossier.py <device folder>
All top positions are mm from the rear-left corner of the top face (x right, y toward the DJ)."""
import json, sys, os, copy, datetime

DEV = sys.argv[1] if len(sys.argv) > 1 else '.'
MAN = 'raw/manuals/DDJ_REV7_DRI1713D_manual_en.pdf'
P12, P13, P106 = MAN + '#page=12', MAN + '#page=13', MAN + '#page=106'
TOPR = 'raw/photos-official/pioneerdj_ddj-rev7_4.png'  # zZounds press-render copies removed 2026-12-18 (fetched past a block)
REARR = 'raw/photos-official/crossfader_DDJ-REV7_prm_rear_211206.png'
FRONTR = 'raw/photos-official/pioneerdj_ddj-rev7_7.png'
SIDEP = 'raw/photos-other/bonedo_04_Pioneer_DJ_Rev7_Seite.jpg'
PAGE = 'raw/pages/pioneerdj_product_ddj-rev7.txt'
W, D, TOP = 732.0, 362.0, 62.0
DX = 490.0  # right deck = left deck moved 490.0 mm right (checked on 6 controls)
MX = 732.0  # mixer channel 2 = 732 - x of channel 1

def V(v, c, src=None, note=None):
    o = {'v': v, 'c': c, 'src': src}
    if note: o['note'] = note
    return o

def conf(pos='drw', size='drw', h='drw', tp=0.3, ts=0.3, th=0.8):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}

def C(id, section, type, name, ref, x, y, src=P12, cf=None, **kw):
    o = {'id': id, 'section': section, 'type': type, 'name': name, 'manual_ref': ref, 'x': round(x, 2), 'y': round(y, 2)}
    o.update(kw); o['surface'] = 'top'; o['conf'] = cf or conf(); o['src'] = src
    return o

# ------------------------------------------------------------------ left deck (right deck copied +490 mm)
ORANGE, RED, BLUE, WHITE = '#f0a81e', '#e23b3b', '#2a8cff', '#e8e8ec'
BLUECAP = '#0a3b86'
def deck(n):
    s = 'deck_left' if n == 1 else 'deck_right'
    c = []
    k = lambda id: '%s.%s' % (s, id)
    c.append(C(k('tempo'), s, 'pitch_fader', 'TEMPO slider, deck %d (horizontal)' % n, 'p40 #1', 81.5, 24.0,
               slot={'y': 24.0, 'x0': 28.3, 'x1': 134.7, 'w': 2.4}, travel_mm=100,
               cap={'w': 20.0, 'd': 18.0, 'h': 8.0, 'color': '#a9abaf', 'finish': 'chrome, ribbed sides', 'shape': 'flat', 'line_color': '#6a6a6a'},
               scale={'x0': 31.25, 'x1': 131.75, 'y0': 37.42, 'y1': 41.59, 'ticks': 11, 'labels': ['-', '+']},
               frame={'outer': [16.95, 11.45, 146.05, 36.55], 'inner': [20.9, 13.9, 142.1, 34.1], 'note': 'dark recessed frame around the slot'},
               h=8.0, shape='slot', style='pitch_horizontal', orientation='horizontal',
               function='tempo; minus at the left, plus at the right (battle layout, slider turned 90 degrees and moved to the rear)',
               part_no=V(None, 'est', None, 'a part number (DNK6682 (knob tempo, shared with DDJ-1000SRT)) was read from an AVL Gear parts list that was fetched past a block and removed on 2026-12-18; not found in any other saved source'),
               cf=conf(h='photo', th=1.0), notes='cap height 8.0 mm from the maker rear render (6.21 px/mm); travel about 100 mm from the printed scale (100.5 mm)'))
    c.append(C(k('tempo_range'), s, 'button', 'TEMPO RANGE', 'p41 #6', 23.5, 52.0, dia=9.0, hole_dia=11.58, h=1.5, shape='round',
               style='round metal_bezel unlit', cap_color='#1a1a1c', side_label=['', 'TEMPO RANGE'], function='tempo range 6/10/16 %/WIDE'))
    c.append(C(k('reset'), s, 'button', 'RESET (tempo reset)', 'p41 #5', 81.5, 52.0, dia=7.39, hole_dia=9.5, h=1.5, shape='round',
               style='round_icon', light='#b4d910', cap_icon='record', side_label=['RESET', ''], function='tempo back to the original speed; green when reset'))
    c.append(C(k('key_lock'), s, 'button', 'KEY LOCK', 'p40 #2', 109.5, 52.0, dia=8.4, hole_dia=11.58, h=1.5, shape='round',
               style='transport', light='#d73d3e', cap_icon='lock', side_label=['KEY LOCK', ''], function='master tempo on/off (red ring)'))
    c.append(C(k('sync'), s, 'button', 'SYNC', 'p41 #3', 139.5, 52.0, dia=8.4, hole_dia=11.58, h=1.5, shape='round',
               style='transport', light='#d8d8e0', cap_icon='record', side_label=['SYNC', ''], function='beat sync; SHIFT + SYNC = sync off'))
    c.append(C(k('rotary'), s, 'encoder', 'Rotary selector (push), deck %d' % n, 'p38 #1', 205.5, 21.0, dia=18.9, ring_dia=22.2, h=12.4,
               shape='round', style='encoder_large', bezel={'inner_dia': 22.2, 'outer_dia': 26.3, 'color': '#cfd0d3'},
               function='turn: browse the library; push: enter', cf=conf(h='photo', th=1.0),
               notes='black knurled knob in a chrome ring; height 12.4 mm from the maker rear render'))
    c.append(C(k('back'), s, 'button', 'BACK (VIEW)', 'p38 #2', 194.6, 50.0, w=10.0, d=6.7, h=1.5, hole={'w': 12.6, 'd': 9.3},
               shape='rounded_rect', style='dark_text', light=WHITE, cap_text='BACK', label='- UTILITY', function='back; SHIFT: view'))
    c.append(C(k('load'), s, 'button', 'LOAD (PREPARE)', 'p39 #3', 213.5, 50.0, w=16.3, d=13.3, h=1.5, hole={'w': 18.9, 'd': 15.9},
               shape='rounded_rect', style='dark_text', light=WHITE, cap_text='LOAD', label='.. INST. DOUBLES', function='load track; double-press: instant doubles; SHIFT: prepare'))
    c.append(C(k('auto_loop'), s, 'button', 'AUTO LOOP (ACTIVE)', 'p46 #1', 36.5, 78.0, w=32.0, d=7.4, h=1.5, hole={'w': 34.6, 'd': 10.0},
               shape='rounded_rect', style='dark_text', light=ORANGE, cap_text='AUTO LOOP'))
    c.append(C(k('loop_half'), s, 'button', '1/2X (loop IN)', 'p46 #2', 79.3, 78.0, w=13.0, d=7.4, h=1.5, hole={'w': 15.5, 'd': 9.9},
               shape='rounded_rect', style='dark_text', light=ORANGE, cap_text='1/2X'))
    c.append(C(k('loop_double'), s, 'button', '2X (loop OUT)', 'p46 #2', 98.3, 78.0, w=13.0, d=7.4, h=1.5, hole={'w': 15.5, 'd': 9.9},
               shape='rounded_rect', style='dark_text', light=ORANGE, cap_text='2X'))
    c.append(C(k('slip'), s, 'button', 'SLIP (WAKE UP)', 'p41 #4', 143.72, 78.0, w=13.0, d=7.4, h=1.5, hole={'w': 15.5, 'd': 9.9},
               shape='rounded_rect', style='dark_text', light=RED, cap_text='-', label='SLIP'))
    c.append(C(k('censor'), s, 'button', 'CENSOR (REVERSE)', 'p41 #15', 162.65, 78.0, w=13.0, d=7.4, h=1.5, hole={'w': 15.5, 'd': 9.9},
               shape='rounded_rect', style='dark_icon', light=RED, cap_icon='loop', label='CENSOR'))
    c.append(C(k('key_minus'), s, 'button', 'KEY - (KEY SYNC)', 'p41 #14', 196.0, 78.0, w=13.0, d=7.4, h=1.5, hole={'w': 15.5, 'd': 9.9},
               shape='rounded_rect', style='dark_text', light=RED, cap_text='-'))
    c.append(C(k('key_plus'), s, 'button', 'KEY + (KEY RESET)', 'p41 #14', 215.0, 78.0, w=13.0, d=7.4, h=1.5, hole={'w': 15.5, 'd': 9.9},
               shape='rounded_rect', style='dark_text', light=RED, cap_text='+'))
    c.append(C(k('instant_scratch'), s, 'button', 'INSTANT SCRATCH', 'p66 #1', 36.5, 103.0, w=32.0, d=7.4, h=1.5, hole={'w': 34.6, 'd': 10.0},
               shape='rounded_rect', style='framed', light=BLUE, cap_color=BLUECAP, cap_text='INSTANT SCRATCH'))
    for i, xx in enumerate([82.15, 108.05, 133.93, 159.83]):
        c.append(C(k('slot%d' % (i + 1)), s, 'button', 'SLOT %d / PAD %d' % (i + 1, i + 1), 'p60 #1', xx, 103.0, w=18.1, d=7.1, h=1.5,
                   hole={'w': 21.35, 'd': 9.75}, shape='rounded_rect', style='framed', light=BLUE, cap_color=BLUECAP,
                   cap_text='SLOT %d  PAD %d' % (i + 1, i + 1), notes='cap split on the diagonal: lit blue lower-right half, dark upper-left half (render)'))
    c.append(C(k('hot_cue'), s, 'button', 'HOT CUE (SAVED LOOP)', 'p60 #2', 196.0, 103.0, w=13.0, d=7.4, h=1.5, hole={'w': 15.5, 'd': 9.9},
               shape='rounded_rect', style='framed', light=BLUE, cap_color=BLUECAP, cap_text='HOT CUE'))
    c.append(C(k('scratch_bank'), s, 'button', 'SCRATCH BANK (SAMPLER)', 'p60 #3', 215.0, 103.0, w=13.0, d=7.4, h=1.5, hole={'w': 15.5, 'd': 9.9},
               shape='rounded_rect', style='framed', light=BLUE, cap_color=BLUECAP, cap_text='SCRATCH\nBANK'))
    c.append(C(k('platter'), s, 'jog_wheel', 'Motorised jog platter with On Jog Display, deck %d' % n, 'p41 #7, #8', 121.0, 231.0,
               dia=207.0, top_dia=176.0, vinyl_dia=176.0, h=16.5, shape='round', style='jog_platter_motorized',
               platter_color='#1b1b1d', strobe_dots=True, label_color='#0c0c0d',
               profile_rz=[[103.5, 0.1], [103.5, 1.7], [103.0, 2.2], [99.0, 5.9], [95.0, 10.1], [91.0, 13.5], [89.0, 15.0], [88.0, 16.5]],
               rings={'outer_bevel': {'r0': 99.0, 'r1': 103.5, 'color': '#d8d8da'},
                      'dot_band': {'r0': 89.6, 'r1': 99.0, 'color': '#202022', 'rows_r': [92.0, 94.6, 97.2, 99.8], 'rows_count': [100, 103, 106, 110],
                                   'dot_mm': [2.77, 1.96], 'dot_color': '#e8e8ea', 'note': 'strobe-style oval dots on the sloped rim (no strobe lamp)'},
                      'inner_ring': {'r0': 88.0, 'r1': 89.6, 'color': '#b4b5b8'}},
               top_plate={'dia': 176.0, 'material': 'acrylic with a vinyl-like groove texture', 'groove_pitch_mm': 2.0, 'groove_r': [47.0, 84.0], 'color': '#0b0b0c'},
               centre={'knurl_ring_dia': 74.0, 'knurl_ring_color': '#151517', 'window': {'w': 52.96, 'd': 74.2, 'side_x': 23.0, 'shape': 'portrait, straight sides, arc top and bottom'},
                       'screen': {'w': 47.0, 'd': 66.0, 'size_in': 3.5, 'c': 'pub', 'src': PAGE}},
               marker={'r': 112.2, 'angle_deg': -90, 'w': 4.0, 'd': 5.32, 'color': '#f2f2f2', 'note': 'white notch on the plate at 12 o\'clock'},
               touch='capacitive top plate', motor='servo direct drive, 3-phase brushless DC (manual p.107)',
               function='scratch / pitch bend; 33 1/3 or 45 rpm; screen in the centre does not turn',
               cf=conf(pos='drw', size='drw', h='drw', tp=0.3, ts=1.0, th=0.8),
               notes='drawing circles: 238.65 (shadow), 209.0, 203.57, 181.37, 178.4, 176.24, 173.0; grooves every 2 mm from 94.13 to 168.13 dia; front view: base 207 wide at z 62.1-63.7, ~45 deg slope to a flat top 16.5 mm above the face for r <= 88'))
    c.append(C(k('stop_time'), s, 'knob', 'STOP TIME', 'p41 #13', 205.63, 136.46, dia=12.0, skirt_dia=13.2, h=11.0, shape='round',
               style='knob_pointer', label='STOP TIME', scale={'dots': 7}, cf=conf(h='est', th=3.0),
               function='brake / start time of the platter', part_no=V(None, 'est', None, 'a part number (DAA1463) was read from an AVL Gear parts list that was fetched past a block and removed on 2026-12-18; not found in any other saved source')))
    c.append(C(k('pitch_bend_minus'), s, 'button', 'PITCH BEND - (WAVEFORM ZOOM -)', 'p41 #9', 27.04, 342.99, w=12.41, d=5.01, h=1.5,
               hole={'w': 13.0, 'd': 7.63}, shape='rounded_rect', style='dark_text', light=WHITE, cap_text='-'))
    c.append(C(k('pitch_bend_plus'), s, 'button', 'PITCH BEND + (WAVEFORM ZOOM +)', 'p41 #9', 46.04, 342.99, w=12.41, d=5.01, h=1.5,
               hole={'w': 13.0, 'd': 7.63}, shape='rounded_rect', style='dark_text', light=WHITE, cap_text='+'))
    c.append(C(k('speed_33'), s, 'button', '33 (DISPLAY MODE <)', 'p41 #10', 161.02, 342.99, w=12.41, d=5.01, h=1.5,
               hole={'w': 13.0, 'd': 7.63}, shape='rounded_rect', style='dark_text', light='#2f6dff', cap_text='33'))
    c.append(C(k('speed_45'), s, 'button', '45 (DISPLAY MODE >)', 'p41 #11', 180.02, 342.99, w=12.41, d=5.01, h=1.5,
               hole={'w': 13.0, 'd': 7.63}, shape='rounded_rect', style='dark_text', light='#2f6dff', cap_text='45'))
    c.append(C(k('start_stop'), s, 'button', 'START/STOP', 'p41 #12', 210.0, 333.0, dia=31.6, hole_dia=35.11, h=2.0, shape='round',
               style='transport metal_bezel', light='#1060f0', cap_text='START/STOP', cap_color='#7d7f84',
               rings={'bezel': 36.6, 'opening': 35.11, 'lit_ring_outer': 31.6, 'lit_ring_inner': 29.06, 'centre': 26.85},
               function='play / pause the platter (motor start / brake)', cf=conf(h='est', th=1.0),
               notes='brushed-metal dome centre with a blue lit ring and a chrome bezel (render)'))
    if n == 2:
        for o in c:
            o['x'] = round(o['x'] + DX, 2)
            if 'slot' in o and 'x0' in o['slot']: o['slot']['x0'] = round(o['slot']['x0'] + DX, 2); o['slot']['x1'] = round(o['slot']['x1'] + DX, 2)
            if 'scale' in o and isinstance(o['scale'], dict) and 'x0' in o['scale']: o['scale']['x0'] = round(o['scale']['x0'] + DX, 2); o['scale']['x1'] = round(o['scale']['x1'] + DX, 2)
            if 'frame' in o: o['frame']['outer'] = [o['frame']['outer'][0] + DX, o['frame']['outer'][1], o['frame']['outer'][2] + DX, o['frame']['outer'][3]]; o['frame']['inner'] = [o['frame']['inner'][0] + DX, o['frame']['inner'][1], o['frame']['inner'][2] + DX, o['frame']['inner'][3]]
            o['name'] = o['name'].replace('deck 1', 'deck 2')
            o['notes'] = (o.get('notes', '') + '; right deck = left deck moved %.1f mm (checked on rotary, TEMPO RANGE, platter, START/STOP, STOP TIME)' % DX).lstrip('; ')
    return c

# ------------------------------------------------------------------ mixer
def mixer():
    s = 'mixer'; c = []
    pal_mode = [('hot_cue', 'HOT CUE', '#f1f00e', 'PITCH PLAY'), ('roll', 'ROLL', '#00ea00', 'SLICER LOOP'),
                ('saved_loop', 'SAVED LOOP', '#0087ff', 'SAVED FLIP'), ('sampler', 'SAMPLER', '#de4245', 'SCRATCH BANK')]
    pad_cols = ['#e04c48', '#e78440', '#3385fd', '#f7cd67', '#38c776', '#cc7cff', '#2accd9', '#8b78ff']
    for ch in (1, 2):
        m = (lambda x: x) if ch == 1 else (lambda x: round(MX - x, 2))
        k = lambda id: 'mixer.%s_%d' % (id, ch)
        c.append(C(k('input_select'), s, 'switch', 'Input selector, channel %d (A / PHONO-LINE / B)' % ch, 'p69 #1', m(263.0), 22.0,
                   w=6.2, d=9.6, h=5.0, rotation_deg=90, position=0, positions=3, frame={'w': 17.6, 'd': 7.6}, shape='slide', style='slide',
                   label='PHONO/LINE', side_label=['A', 'B'], function='source: PC A (USB), PHONO/LINE (rear RCA), PC B (USB)',
                   cf=conf(h='est', th=2.0), notes='3-position slide switch, travel across x; lever drawn at the left (drawing) but rests in the middle in the render'))
        c.append(C(k('trim'), s, 'knob', 'TRIM, channel %d' % ch, 'p69 #3', m(263.0), 46.5, dia=13.11, h=15.5, shape='round',
                   style='knob_pointer metal', body_color='#707175', label='TRIM', side_label=['-inf', '+9'], scale={'dots': 11},
                   part_no=V(None, 'est', None, 'a part number (DAA1464) was read from an AVL Gear parts list that was fetched past a block and removed on 2026-12-18; not found in any other saved source'), cf=conf(h='est', th=2.5)))
        c.append(C(k('filter'), s, 'knob', 'FILTER, channel %d' % ch, 'p81 #1', m(263.0), 70.7, dia=14.4, skirt_dia=15.0, h=18.2, shape='round',
                   style='knob_pointer chrome metal', label='FILTER', side_label=['LPF', 'HPF'], scale={'arc': True, 'centre_mark': True, 'gap_mm': 2.4},
                   part_no=V(None, 'est', None, 'a part number (DAA1320 (shared with DJM-900SRT / DJM-S11)) was read from an AVL Gear parts list that was fetched past a block and removed on 2026-12-18; not found in any other saved source'),
                   cf=conf(h='drw', th=0.8), notes='chrome knurled cap; tallest of the trim/filter column in the front view (80.2 mm above the desk)'))
        for nm, yy, lab in (('eq_hi', 22.0, 'HI'), ('eq_mid', 46.5, 'MID'), ('eq_low', 71.0, 'LOW')):
            c.append(C(k(nm), s, 'knob', '%s EQ, channel %d' % (lab, ch), 'p69 #2', m(303.0), yy, dia=14.6, skirt_dia=16.0, h=20.4, shape='round',
                       style='knob_pointer', label=lab, side_label=['-inf', '+6'], scale={'dots': 11},
                       notes='EQ knobs are the tallest parts: 82.4 mm above the desk = published height'))
        c.append(C(k('fx_select_a'), s, 'button', 'FX SELECT %s' % ('ECHO (BEAT FX)' if ch == 1 else 'DUCK DOWN (BANK B)'), 'p84 #2', m(248.5), 104.0, w=7.9, d=6.4, h=1.5,
                   hole={'w': 11.0, 'd': 9.5}, shape='rounded_rect', style='framed', light=BLUE, cap_color=BLUECAP, cap_text='ECHO' if ch == 1 else 'DUCK\nDOWN'))
        c.append(C(k('fx_select_b'), s, 'button', 'FX SELECT %s' % ('SPIN (SOFTWARE FX)' if ch == 1 else 'BRAKE (BANK A)'), 'p84 #2', m(263.0), 104.0, w=7.9, d=6.4, h=1.5,
                   hole={'w': 11.0, 'd': 9.5}, shape='rounded_rect', style='framed', light=BLUE, cap_color=BLUECAP, cap_text='SPIN' if ch == 1 else 'BRAKE'))
        c.append(C(k('fx_select_c'), s, 'button', 'FX SELECT %s' % ('FLANGER' if ch == 1 else 'REVERB'), 'p84 #2', m(277.5), 104.0, w=7.9, d=6.4, h=1.5,
                   hole={'w': 11.0, 'd': 9.5}, shape='rounded_rect', style='framed', light=BLUE, cap_color=BLUECAP, cap_text='FLANGER' if ch == 1 else 'REVERB'))
        c.append(C(k('fx_lever'), s, 'paddle_lever', 'Effect lever, channel %d (LOCK ON / off / ON)' % ch, 'p84 #3', m(316.0), 115.35,
                   w=23.9, d=6.7, h=14.7, cap={'color': '#3a3b3e'}, light='#0080ff', housing={'rect': [m(303.0) if ch == 1 else m(329.0), 104.2, m(329.0) if ch == 1 else m(303.0), 124.0]},
                   shape='paddle', style='paddle_lever', function='up: effect locked on; centre: off; down (toward the DJ): momentary on',
                   part_no=V(None, 'est', None, 'a part number (DAC3081 (knob lever effect, shared with DJM-S11)) was read from an AVL Gear parts list that was fetched past a block and removed on 2026-12-18; not found in any other saved source'),
                   cf=conf(h='drw', th=1.0), notes='front view: lever cap top 76.7 mm above the desk; housing frame 26.0 x 19.8 mm'))
        c.append(C(k('param1_left'), s, 'button', 'PARAMETER 1 < (PARAMETER 2 <), deck %d' % ch, 'p49 #1', m(248.5) if ch == 1 else 469.0, 137.0, w=8.5, d=6.4, h=1.5,
                   hole={'w': 10.8, 'd': 7.0}, shape='rounded_rect', style='dark_icon', light=ORANGE, cap_icon='arrow_left'))
        c.append(C(k('param1_right'), s, 'button', 'PARAMETER 1 > (PARAMETER 2 >), deck %d' % ch, 'p49 #1', m(263.0) if ch == 1 else 483.5, 137.0, w=8.5, d=6.4, h=1.5,
                   hole={'w': 10.8, 'd': 7.0}, shape='rounded_rect', style='dark_icon', light=ORANGE, cap_icon='arrow_right'))
        c.append(C(k('silent_cue'), s, 'button', 'SILENT CUE, deck %d' % ch, 'p69 #4', m(280.1), 137.0, dia=6.5, hole_dia=9.6, h=1.5, shape='round',
                   style='transport', light='#d83a3b', label='SILENT CUE', function='mutes the deck while the platter speeds up'))
        x0 = 256.7 if ch == 1 else 385.6
        for i, (nm, lab, col, sub) in enumerate(pal_mode):
            c.append(C(k('mode_' + nm), s, 'button', '%s pad mode (%s), deck %d' % (lab, sub, ch), 'p49 #2', x0 + i * 29.9, 158.0, w=23.9, d=5.0, h=1.5,
                       hole={'w': 26.45, 'd': 7.55}, shape='rounded_rect', style='lit_full', light=col, cap_text=lab))
        for r, yy in enumerate((182.74, 208.24)):
            for i in range(4):
                c.append(C(k('pad%d' % (r * 4 + i + 1)), s, 'performance_pad', 'Performance pad %d, deck %d' % (r * 4 + i + 1, ch), 'p49 #5',
                           x0 + i * 29.9, yy, w=23.87, d=19.37, h=2.0, hole={'w': 26.4, 'd': 21.9}, corner_r=1.6, shape='rounded_rect',
                           style='pad_rgb', light='RGB', photo_color=pad_cols[r * 4 + i], cf=conf(h='drw', th=0.5),
                           notes='lit colour as in the maker top render (software sets the colours)'))
        c.append(C(k('channel_fader'), s, 'channel_fader', 'Channel fader %d' % ch, 'p69 #5', m(324.37), 270.0,
                   slot={'x': m(324.37), 'y0': 244.61, 'y1': 295.0, 'w': 3.41}, travel_mm=40,
                   cap={'w': 20.87, 'd': 11.84, 'h': 16.2, 'color': '#b4b6ba', 'finish': 'chrome', 'shape': 'flat', 'line_color': '#3a3a3a'},
                   scale={'x0': m(337.61) if ch == 2 else 311.39, 'x1': m(311.39) if ch == 2 else 337.61, 'y0': 250.0, 'y1': 290.0, 'ticks': 11, 'lines': True},
                   h=16.2, shape='slot', style='channel_fader', orientation='vertical', function='channel volume',
                   part_no=V(None, 'est', None, 'a part number (DAC3233 (knob fader, shared with DJM-S11 / S9)) was read from an AVL Gear parts list that was fetched past a block and removed on 2026-12-18; not found in any other saved source'),
                   notes='cap drawn at the bottom (y 290.22) in the manual drawing; placed at y 270 as in the maker top render; scale lines every 4 mm (40 mm)'))
    c.append(C('mixer.booth_level', s, 'knob', 'BOOTH LEVEL', 'p75 #1', 346.0, 22.0, dia=14.7, skirt_dia=18.27, h=16.5, shape='round',
               style='knob_pointer', label='BOOTH LEVEL', side_label=['-inf', '0'], scale={'dots': 11}))
    c.append(C('mixer.master_level', s, 'knob', 'MASTER LEVEL', 'p69 #8', 386.0, 22.0, dia=14.7, skirt_dia=18.27, h=16.5, shape='round',
               style='knob_pointer', label='MASTER LEVEL', side_label=['-inf', '+5dB'], scale={'dots': 11},
               part_no=V(None, 'est', None, 'a part number (DAA1435) was read from an AVL Gear parts list that was fetched past a block and removed on 2026-12-18; not found in any other saved source')))
    c.append(C('mixer.fx_display', s, 'display', 'Effect section display (OLED)', 'p84 #1', 366.0, 61.15, w=38.1, d=15.8, h=0.6,
               screen={'x': 366.0, 'y': 61.15, 'w': 33.5, 'd': 11.5}, style='oled', accent='#e8e8ec',
               cf=conf(size='drw', h='est'), notes='frame 38.1 x 15.8 mm drawn; the lit area (33.5 x 11.5) is an estimate from the render. Our own generic content.',
               part_no=V(None, 'est', None, 'a part number (DWX4595 (oled assembly)) was read from an AVL Gear parts list that was fetched past a block and removed on 2026-12-18; not found in any other saved source')))
    c.append(C('mixer.beat_left', s, 'button', 'Beat < (PARAMETER <)', 'p85 #6', 346.6, 81.25, w=13.0, d=7.4, h=1.5, hole={'w': 15.65, 'd': 9.3},
               shape='rounded_rect', style='dark_icon', light=WHITE, cap_icon='arrow_left'))
    c.append(C('mixer.tap', s, 'button', 'TAP (AUTO BPM)', 'p85 #7', 366.0, 81.25, w=13.0, d=7.4, h=1.5, hole={'w': 15.65, 'd': 9.3},
               shape='rounded_rect', style='dark_text', light=WHITE, cap_text='TAP'))
    c.append(C('mixer.beat_right', s, 'button', 'Beat > (PARAMETER >)', 'p85 #6', 385.4, 81.25, w=13.0, d=7.4, h=1.5, hole={'w': 15.65, 'd': 9.3},
               shape='rounded_rect', style='dark_icon', light=WHITE, cap_icon='arrow_right'))
    c.append(C('mixer.level_depth', s, 'knob', 'LEVEL/DEPTH', 'p85 #5', 366.0, 114.0, dia=14.7, skirt_dia=16.0, h=16.5, shape='round',
               style='knob_pointer', label='LEVEL / DEPTH', side_label=['MIN', 'MAX'], scale={'dots': 11}))
    c.append(C('mixer.shift', s, 'button', 'SHIFT', 'p49 #3', 366.0, 139.0, w=13.81, d=5.0, h=1.5, hole={'w': 21.65, 'd': 9.65},
               shape='rounded_rect', style='lit_full', light='#b8b8bc', cap_text='SHIFT', part_no=V(None, 'est', None, 'a part number (DAC3602) was read from an AVL Gear parts list that was fetched past a block and removed on 2026-12-18; not found in any other saved source')))
    c.append(C('mixer.sampler_volume', s, 'knob', 'SAMPLER VOLUME', 'p49 #4', 254.01, 239.02, dia=12.0, skirt_dia=13.52, h=14.2, shape='round',
               style='knob_pointer', label='SAMPLER VOLUME', side_label=['-inf', '0'], scale={'dots': 7}))
    c.append(C('mixer.smooth_echo', s, 'button', 'SMOOTH ECHO ON (SAMPLER FX)', 'p95 #1', 254.0, 263.6, w=10.2, d=5.8, h=1.5, hole={'w': 13.2, 'd': 8.8},
               shape='rounded_rect', style='framed', light=BLUE, cap_color=BLUECAP, cap_text='ON', label='SMOOTH ECHO'))
    c.append(C('mixer.level_meter', s, 'led_meter', 'Channel and master level indicators (CH1, MASTER L/R, CH2)', 'p69 #6, #9', 366.0, 269.92,
               w=31.1, d=62.2, window={'rect': [350.45, 236.03, 381.55, 298.23], 'color': '#020203'},
               leds={'count': 9, 'pitch': 5.45, 'y0': 248.12, 'w': 3.06, 'd': 1.1, 'shape': 'rect', 'columns': [355.92, 364.2, 367.85, 376.13],
                     'colors': ['#ff2a2a', '#ff2a2a', '#ff9a1a', '#ff9a1a', '#ff9a1a', '#6cff2a', '#6cff2a', '#6cff2a', '#6cff2a'], 'lit': 9,
                     'scale_db': [12, 9, 6, 3, 0, -3, -6, -15, -24]},
               style='led_meter', orientation='vertical', cf=conf(h='est', th=0.3), notes='red 2, orange 3, green 4 as in the render; all lit as in the maker render'))
    c.append(C('mixer.crossfader', s, 'crossfader', 'Crossfader (magnetic)', 'p69 #7', 366.0, 332.95,
               slot={'y': 332.95, 'x0': 338.52, 'x1': 393.72, 'w': 3.4}, travel_mm=44,
               cap={'w': 11.8, 'd': 20.8, 'h': 16.2, 'color': '#b4b6ba', 'finish': 'chrome', 'shape': 'flat', 'line_color': '#3a3a3a'},
               scale={'x0': 344.03, 'x1': 387.97, 'y0': 319.88, 'y1': 346.11, 'ticks': 3, 'lines': True},
               h=16.2, shape='slot', style='crossfader', orientation='horizontal', mechanism='magnetic, contact-free (maker: MAGVEL FADER PRO)',
               part_no=V(None, 'est', None, 'a part number (DEA1095 slider / DNH3211 lever) was read from an AVL Gear parts list that was fetched past a block and removed on 2026-12-18; not found in any other saved source'),
               cf=conf(h='est', th=1.5), notes='cap drawn at the left end; placed in the centre as in the maker render; cap height taken as the channel fader caps; travel ~44 mm between the outer scale lines'))
    c.append(C('mixer.hp_level', s, 'knob', 'Headphones LEVEL', 'p74 #1', 453.99, 239.02, dia=12.0, skirt_dia=13.09, h=14.2, shape='round',
               style='knob_pointer', label='LEVEL', side_label=['-inf', '0'], scale={'dots': 7},
               part_no=V(None, 'est', None, 'a part number (DAA1346) was read from an AVL Gear parts list that was fetched past a block and removed on 2026-12-18; not found in any other saved source')))
    c.append(C('mixer.hp_mix', s, 'knob', 'Headphones MIX', 'p74 #2', 478.0, 239.02, dia=12.0, skirt_dia=13.09, h=14.2, shape='round',
               style='knob_pointer', label='MIX', side_label=['CUE', 'MASTER'], scale={'dots': 7}, notes='drawn outline 14.84 includes the scale'))
    c.append(C('mixer.hp_cue_fader', s, 'crossfader', 'Headphones cue fader (CH1 / CH2)', 'p74 #3', 478.0, 260.08,
               slot={'y': 260.08, 'x0': 465.5, 'x1': 490.5, 'w': 2.92}, travel_mm=22,
               cap={'w': 6.98, 'd': 10.44, 'h': 10.0, 'color': '#a9abaf', 'finish': 'chrome', 'shape': 'flat', 'line_color': '#3a3a3a'},
               scale={'x0': 466.4, 'x1': 489.6, 'y0': 255.0, 'y1': 265.2, 'ticks': 3, 'lines': True},
               h=10.0, shape='slot', style='mini_fader', orientation='horizontal', cf=conf(h='est', th=3.0),
               part_no=V(None, 'est', None, 'a part number (DCV1014 control / DAC3088 knob) was read from an AVL Gear parts list that was fetched past a block and removed on 2026-12-18; not found in any other saved source')))
    return [o for o in c if o]

# ------------------------------------------------------------------ prints on the top
def prints():
    P = []
    def box(id, cx, cy, w, h, text, src=P12):
        P.append({'id': id, 'kind': 'printed_box', 'rect': [round(cx - w / 2, 2), round(cy - h / 2, 2), round(cx + w / 2, 2), round(cy + h / 2, 2)],
                  'color': '#9a9b9f', 'text': text, 'text_color': '#141416', 'src': src})
    def line(id, x0, y0, x1, y1, color='#bdbec2'):
        P.append({'id': id, 'kind': 'printed_line', 'rect': [x0, y0, x1, y1], 'color': color})
    def txt(id, x0, y0, x1, y1, text, color=None, **kw):
        o = {'id': id, 'kind': 'printed_text', 'rect': [round(x0, 2), round(y0, 2), round(x1, 2), round(y1, 2)], 'text': text}
        if color: o['color'] = color
        o.update(kw); P.append(o)
    for n, dx in ((1, 0.0), (2, DX)):
        s = 'deck_left' if n == 1 else 'deck_right'
        box(s + '.sync_off', 127.09 + dx, 53.83, 9.63, 3.0, 'OFF')
        box(s + '.view', 194.53 + dx, 57.65, 10.95, 3.0, 'VIEW')
        box(s + '.prepare', 213.48 + dx, 60.95, 17.35, 3.0, 'PREPARE')
        box(s + '.active', 36.5 + dx, 86.0, 33.0, 3.0, 'ACTIVE')
        box(s + '.in', 79.19 + dx, 86.0, 13.0, 3.0, 'IN')
        box(s + '.out', 98.18 + dx, 86.0, 13.0, 3.0, 'OUT')
        box(s + '.wake_up', 143.66 + dx, 86.0, 13.0, 3.0, 'WAKE UP')
        box(s + '.reverse', 162.7 + dx, 86.0, 13.0, 3.0, 'REVERSE')
        box(s + '.key_sync', 196.0 + dx, 86.0, 13.0, 3.0, 'KEY SYNC')
        box(s + '.key_reset', 215.0 + dx, 86.0, 13.0, 3.0, 'KEY RESET')
        box(s + '.saved_loop', 196.0 + dx, 111.7, 14.0, 3.0, 'SAVED LOOP')
        box(s + '.sampler', 215.0 + dx, 111.7, 14.0, 3.0, 'SAMPLER')
        box(s + '.waveform_zoom', 36.5 + dx, 349.81, 33.0, 3.0, '-  WAVEFORM ZOOM  +')
        box(s + '.display_mode', 170.52 + dx, 349.81, 33.0, 3.0, '<  DISPLAY MODE  >')
        line(s + '.loop_link', 56.75 + dx, 77.8, 68.45 + dx, 78.2)
        line(s + '.slot_link_l', 56.75 + dx, 102.8, 68.45 + dx, 103.2)
        line(s + '.slot_link_r', 173.55 + dx, 102.8, 185.25 + dx, 103.2)
        P.append({'id': s + '.loop_pair', 'kind': 'recess', 'rect': [71.5 + dx, 73.0, 106.1 + dx, 83.0], 'r': 1.2, 'color': '#0a0a0b', 'note': 'shared opening of 1/2X and 2X'})
        P.append({'id': s + '.key_pair', 'kind': 'recess', 'rect': [188.2 + dx, 73.0, 222.8 + dx, 83.0], 'r': 1.2, 'color': '#0a0a0b'})
        P.append({'id': s + '.cue_pair', 'kind': 'recess', 'rect': [188.2 + dx, 98.0, 222.8 + dx, 108.0], 'r': 1.2, 'color': '#0a0a0b'})
        P.append({'id': s + '.bend_pair', 'kind': 'recess', 'rect': [19.2 + dx, 339.17, 53.87 + dx, 346.82], 'r': 1.0, 'color': '#0a0a0b'})
        P.append({'id': s + '.speed_pair', 'kind': 'recess', 'rect': [153.2 + dx, 339.17, 187.85 + dx, 346.82], 'r': 1.0, 'color': '#0a0a0b'})
        P.append({'id': s + '.tempo_frame', 'kind': 'recess', 'rect': [16.95 + dx, 11.45, 146.05 + dx, 36.55], 'r': 3.0, 'color': '#141415', 'note': 'outer frame of the tempo slider recess'})
        P.append({'id': s + '.tempo_frame_in', 'kind': 'recess', 'rect': [20.9 + dx, 13.9, 142.1 + dx, 34.1], 'r': 2.0, 'color': '#09090a'})
        P.append({'id': s + '.rotary_bezel', 'kind': 'recess_ring', 'centre': [205.5 + dx, 21.0], 'r0': 11.1, 'r1': 13.15, 'color': '#cfd0d3', 'note': 'chrome ring around the rotary selector'})
        P.append({'id': s + '.platter_notch', 'kind': 'printed_fill', 'rect': [119.0 + dx, 116.6, 123.0 + dx, 121.9], 'r': 1.5, 'color': '#e6e6e8', 'note': '12 o\'clock marker on the lower plate'})
        P.append({'id': s + '.teardrop', 'kind': 'printed_fill', 'rect': [204.26 + dx, 156.31, 209.54 + dx, 161.59], 'r': 2.64, 'color': '#e6e6e8', 'note': 'white teardrop mark under STOP TIME'})
        P.append({'id': s + '.jog_skip', 'kind': 'printed_arc', 'centre': [121.0 + dx, 231.0], 'r': 108.6, 'from_deg': -152, 'to_deg': -137, 'color': '#333336', 'line_mm': 3.2, 'text': 'JOG SKIP',
                  'note': 'dark label frame "- JOG SKIP +" around 10 o\'clock (drawn 15.9 mm wide at 46.2, 156.2)'})
        txt(s + '.pitch_bend', 21.0 + dx, 333.5, 52.0 + dx, 337.0, 'PITCH BEND')
        txt(s + '.digital_marker', 152.0 + dx, 333.5, 189.0 + dx, 337.0, '.. DIGITAL MARKER ON/OFF', text_size=1.7)
        txt(s + '.slip', 136.0 + dx, 69.0, 151.5 + dx, 72.5, 'SLIP')
        txt(s + '.censor', 154.0 + dx, 69.0, 171.5 + dx, 72.5, 'CENSOR')
        txt(s + '.key', 197.0 + dx, 69.0, 214.0 + dx, 72.5, 'KEY')
        txt(s + '.minus', 29.0 + dx, 41.5, 33.5 + dx, 45.0, '-')
        txt(s + '.plus', 129.5 + dx, 41.5, 134.0 + dx, 45.0, '+')
    P.append({'id': 'deck_left.power_icon', 'kind': 'printed_icon', 'icon': 'power', 'rect': [113.0, 4.2, 118.5, 9.2], 'color': '#bdbec2', 'note': 'power-switch locator (render); not in the drawing'})
    # mixer
    for ch, m in ((1, lambda x: x), (2, lambda x: round(MX - x, 2))):
        txt('mixer.fx_select_%d' % ch, m(263.0) - 14, 96.0, m(263.0) + 14, 99.0, 'FX SELECT')
        if ch == 1:
            box('mixer.beat_fx', 248.5, 111.74, 9.5, 3.0, 'BEAT FX'); box('mixer.software_fx', 263.0, 111.74, 14.7, 3.0, 'SOFTWARE FX')
        else:
            box('mixer.bank_a', 469.0, 111.74, 9.5, 3.0, 'BANK A'); box('mixer.bank_b', 483.5, 111.74, 9.5, 3.0, 'BANK B')
        lx = 293.5 if ch == 1 else 438.5
        txt('mixer.lock_on_%d' % ch, lx - 6, 103.5, lx + 6, 109.0, ['LOCK', 'ON'])
        txt('mixer.on_%d' % ch, lx - 6, 120.0, lx + 6, 123.5, 'ON')
        gx = 255.75 if ch == 1 else 476.25
        txt('mixer.param1_%d' % ch, gx - 13, 128.0, gx + 13, 131.5, 'PARAMETER 1')
        box('mixer.param2_%d' % ch, gx, 144.74, 24.0, 3.0, '<  PARAMETER 2  >')
        P.append({'id': 'mixer.param_pair_%d' % ch, 'kind': 'recess', 'rect': [gx - 12.75, 132.25, gx + 12.75, 141.75], 'r': 1.0, 'color': '#0a0a0b'})
        x0 = 256.7 if ch == 1 else 385.6
        for i, sub in enumerate(['PITCH PLAY', 'SLICER LOOP', 'SAVED FLIP', 'SCRATCH BANK']):
            box('mixer.mode_sub_%d_%d' % (ch, i + 1), x0 + i * 29.9, 164.77, 24.6, 3.0, sub)
        # fader scale lines
        sx0, sx1 = (311.39, 337.61) if ch == 1 else (394.39, 420.61)
        P.append({'id': 'mixer.ch%d_scale' % ch, 'kind': 'printed_lines', 'x': [sx0, sx1], 'y': [0, 0], 'y_list': [250.0 + 4 * i for i in range(11)], 'color': '#c9cacd', 'line_mm': 0.35})
    box('mixer.param_l', 346.6, 88.89, 14.0, 3.0, '< PARAMETER'); box('mixer.auto_bpm', 366.0, 88.89, 14.0, 3.0, 'AUTO BPM'); box('mixer.param_r', 385.4, 88.89, 14.0, 3.0, 'PARAMETER >')
    box('mixer.sampler_fx', 254.0, 270.99, 17.63, 3.0, 'SAMPLER FX')
    P.append({'id': 'mixer.xf_lines', 'kind': 'printed_lines', 'x': [344.03, 366.0, 387.97], 'y': [319.88, 346.11], 'color': '#c9cacd', 'line_mm': 0.35})
    P.append({'id': 'mixer.hp_cue_lines', 'kind': 'printed_lines', 'x': [466.4, 478.0, 489.6], 'y': [255.0, 265.2], 'color': '#c9cacd', 'line_mm': 0.35, 'src': TOPR})
    txt('mixer.hp_ch1', 461.0, 266.5, 472.0, 269.5, 'CH1'); txt('mixer.hp_ch2', 484.0, 266.5, 495.0, 269.5, 'CH2')
    P.append({'id': 'mixer.meter_window', 'kind': 'recess', 'rect': [350.45, 236.03, 381.55, 298.23], 'r': 0.8, 'color': '#030304'})
    txt('mixer.meter_head', 351.0, 237.6, 381.0, 240.8, 'CH1  MASTER  CH2', text_size=1.6)
    txt('mixer.meter_clip', 360.0, 241.6, 372.0, 244.6, 'CLIP', color='#ff3030', text_size=1.6)
    for i, db in enumerate([12, 9, 6, 3, 0, -3, -6, -15, -24]):
        yy = 248.12 + i * 5.45
        txt('mixer.meter_db_l%d' % i, 358.2, yy - 1.4, 362.0, yy + 1.4, str(db), text_size=1.5)
        txt('mixer.meter_db_r%d' % i, 370.0, yy - 1.4, 373.8, yy + 1.4, str(db), text_size=1.5)
    txt('mixer.meter_db_foot', 351.0, 293.5, 381.0, 296.5, 'dB          dB', text_size=1.4)
    # brand marks (never drawn)
    for id, r, note in (('mixer.maker_logo', [341.6, 224.8, 391.6, 231.9], 'maker wordmark above the meter'),
                        ('mixer.model_name', [345.0, 34.5, 387.0, 50.5], 'product descriptor and model name under BOOTH / MASTER'),
                        ('mixer.software_logo', [245.19, 339.57, 273.19, 346.23], 'software partner wordmark, lower left of the mixer'),
                        ('mixer.fader_logo', [342.8, 311.2, 389.2, 316.0], 'crossfader trade name above the crossfader'),
                        ('deck_right.partner_logo', [643.0, 13.0, 662.5, 35.0], 'software partner mark and its device-name line between the right tempo slider and rotary selector')):
        P.append({'id': id, 'kind': 'brand_mark', 'rect': r, 'note': note + '; leave blank'})
    return P

controls = deck(1) + deck(2) + mixer()
top_prints = prints()

# ------------------------------------------------------------------ faces
def F(id, type, name, ref, x, z, src=P13, cf=None, **kw):
    o = {'id': id, 'name': name, 'type': type, 'manual_ref': ref, 'x': round(x, 2), 'z': round(z, 2)}
    o.update(kw); o['conf'] = cf or {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.4, 'size': 0.4}}; o['src'] = src
    return o

front = []
front.append(F('front.mic_switch', 'switch', 'MIC OFF / ON / TALKOVER switch', 'p77 #1', 65.0, 25.86, w=9.61, hgt=7.8, protrude=4.0, shape='slide', style='slide', frame={'w': 17.0, 'hgt': 7.8},
               legend='OFF  ON  TALKOVER', positions=3, surface='front'))
front.append(F('front.mic_indicator', 'button', 'MIC indicator', 'p77 #2', 78.0, 37.86, dia=3.13, protrude=0.3, style='unlit', surface='front'))
for id, nm, x, z, col, lab in (('mic1_level', 'MIC 1 LEVEL', 95.14, 26.1, 'silver', 'MIC 1'), ('mic2_level', 'MIC 2 LEVEL', 121.15, 26.37, 'silver', 'MIC 2'),
                               ('mic_eq_low', 'MIC EQ LOW', 146.95, 26.12, 'black', 'LOW'), ('mic_eq_hi', 'MIC EQ HI', 173.13, 26.12, 'black', 'HI'),
                               ('mic_echo', 'MIC ECHO', 199.2, 26.37, 'silver', 'ECHO'), ('ch1_curve', 'CH 1 CURVE', 304.95, 32.15, 'black', None),
                               ('xf_feeling', 'Crossfader FEELING ADJUST', 365.88, 32.15, 'silver', 'ADJUST'), ('xf_curve', 'Crossfader CURVE', 391.88, 32.4, 'black', 'CURVE'),
                               ('ch2_curve', 'CH 2 CURVE', 452.95, 32.15, 'black', None), ('aux_level', 'AUX LEVEL', 627.18, 26.38, 'black', 'LEVEL')):
    o = F('front.' + id, 'knob', nm, 'p77' if 'mic' in id else 'p71' if 'curve' in id and 'xf' not in id else 'p72' if 'xf' in id else 'p80 #2', x, z, dia=11.6, skirt_dia=13.2,
          protrude=10.7, style='knob_pointer chrome metal' if col == 'silver' else 'knob_pointer', label=lab, scale={'dots': 11}, surface='front',
          cf={'pos': 'drw', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 0.4, 'size': 0.4, 'h': 0.5}},
          notes='protrudes 10.7 mm (top drawing: front knobs reach y = 372.70); %s cap in the maker front render' % col)
    front.append(o)
for id, nm, x in (('ch1_reverse', 'CH 1 REVERSE switch', 279.0), ('xf_reverse', 'Crossfader REVERSE switch', 339.93), ('ch2_reverse', 'CH 2 REVERSE switch', 427.0)):
    front.append(F('front.' + id, 'switch', nm, 'p71 #1' if 'ch' in id else 'p72 #1', x, 31.85, w=7.6, hgt=14.6, protrude=3.5, shape='slide', style='slide', position=0,
                   frame={'w': 13.2, 'hgt': 20.2}, print_label=False, legend='REVERSE ON / OFF', surface='front'))
front.append(F('front.phones_6_35', 'socket', 'PHONES 1/4" (6.35 mm) stereo', 'p13 #4', 508.0, 31.83, dia=11.2, style='jack_6_35 gold', surface='front', label='PHONES'))
front.append(F('front.phones_3_5', 'socket', 'PHONES 3.5 mm stereo', 'p13 #4', 533.0, 31.98, dia=7.3, style='jack_3_5', surface='front'))
front.append(F('front.aux_switch', 'switch', 'AUX OFF / LINE / PORTABLE switch', 'p80 #1', 598.0, 25.86, w=9.61, hgt=7.8, protrude=4.0, shape='slide', style='slide', frame={'w': 17.0, 'hgt': 7.8},
               legend='OFF  LINE  PORTABLE', positions=3, surface='front'))
front_prints = []
def ftxt(x, z, t, size=2.2): front_prints.append({'kind': 'printed_text', 'x': x, 'z': z, 'text': t, 'size': size})
def fline(x0, x1, z): front_prints.append({'kind': 'printed_line', 'rect_xz': [x0, z - 0.2, x1, z + 0.2]})
for x, z, t in ((148.0, 54.0, 'MIC'), (108.0, 47.5, 'LEVEL'), (160.0, 47.5, 'EQ'), (292.0, 52.5, 'CH 1 CURVE'), (365.9, 52.5, 'CROSSFADER'),
                (440.0, 52.5, 'CH 2 CURVE'), (520.5, 49.0, 'PHONES'), (612.6, 48.5, 'AUX')):
    ftxt(x, z, t, 2.4 if t in ('MIC', 'AUX') else 2.1)
for x0, x1, z in ((53.0, 140.0, 54.0), (156.0, 243.0, 54.0), (85.0, 100.0, 47.5), (116.0, 131.0, 47.5), (137.0, 156.0, 47.5), (164.0, 183.0, 47.5),
                  (274.0, 280.0, 52.5), (304.0, 311.0, 52.5), (330.0, 351.0, 52.5), (381.0, 402.0, 52.5), (421.0, 427.0, 52.5), (453.0, 459.0, 52.5),
                  (583.0, 605.0, 48.5), (620.0, 642.0, 48.5), (513.5, 527.5, 31.9)):
    fline(x0, x1, z)
for x, z, t in ((365.88, 44.0, 'FEELING'), (279.0, 45.5, 'REVERSE'), (279.0, 42.6, 'ON'), (279.0, 19.0, 'OFF'),
                (339.93, 45.5, 'REVERSE'), (339.93, 42.6, 'ON'), (339.93, 19.0, 'OFF'), (427.0, 45.5, 'REVERSE'), (427.0, 42.6, 'ON'), (427.0, 19.0, 'OFF'),
                (58.0, 33.5, 'OFF'), (65.0, 33.5, 'ON'), (72.0, 35.5, 'TALK'), (72.0, 33.0, 'OVER'), (591.0, 33.0, 'OFF'), (598.0, 35.0, 'LINE'), (608.0, 33.0, 'PORTABLE')):
    ftxt(x, z, t, 1.7)
for id, (x, z, w, h) in (('mic_switch', (65.0, 25.86, 17.0, 7.8)), ('aux_switch', (598.0, 25.86, 17.0, 7.8)), ('ch1_rev', (279.0, 31.85, 13.2, 20.2)),
                         ('xf_rev', (339.93, 31.85, 13.2, 20.2)), ('ch2_rev', (427.0, 31.85, 13.2, 20.2))):
    front_prints.append({'kind': 'printed_frame', 'rect_xz': [x - w / 2, z - h / 2, x + w / 2, z + h / 2], 'r': 1.2, 'color': '#5a5b5e'})

rear = []
def R(id, type, name, ref, xrv, z, **kw):
    o = F(id, type, name, ref, MX - xrv, z, **kw); o['x_rear_view'] = round(xrv, 2); o['surface'] = 'rear'
    return o
rear.append(R('rear.kensington', 'socket', 'Kensington security slot', 'p13 #1', 56.0, 25.9, w=3.1, hgt=7.4, style='kensington'))
rear.append(R('rear.master1_r', 'socket', 'MASTER 1 R (XLR balanced)', 'p13 #2', 103.0, 25.9, dia=22.0, style='xlr_male', label='R'))
rear.append(R('rear.master1_l', 'socket', 'MASTER 1 L (XLR balanced)', 'p13 #2', 129.0, 25.9, dia=22.0, style='xlr_male', label='L'))
rear.append(R('rear.master2_r', 'socket', 'MASTER 2 R (RCA)', 'p14 #3', 163.0, 19.9, dia=10.0, style='rca_red', label='R'))
rear.append(R('rear.master2_l', 'socket', 'MASTER 2 L (RCA)', 'p14 #3', 177.0, 19.9, dia=10.0, style='rca_white', label='L'))
rear.append(R('rear.booth_r', 'socket', 'BOOTH R (1/4" TRS balanced)', 'p14 #4', 200.96, 19.9, dia=17.5, style='jack_6_35 hex', label='R'))
rear.append(R('rear.booth_l', 'socket', 'BOOTH L (1/4" TRS balanced)', 'p14 #4', 221.5, 19.9, dia=17.5, style='jack_6_35 hex', label='L'))
rear.append(R('rear.usb_b', 'socket', 'USB port B (USB-B)', 'p14 #5', 266.2, 19.09, w=12.0, hgt=11.0, opening={'w': 9.05, 'hgt': 8.38}, style='usb_b', label='B'))
rear.append(R('rear.usb_a', 'socket', 'USB port A (USB-B)', 'p14 #5', 290.0, 19.09, w=12.0, hgt=11.0, opening={'w': 9.05, 'hgt': 8.38}, style='usb_b', label='A',
              notes='both USB ports are type B (manual p.108: USB B port x 2); labelled A and B for two computers'))
rear.append(R('rear.ch2_r', 'socket', 'CH 2 R (RCA, LINE/PHONO)', 'p14 #6', 317.5, 19.9, dia=10.0, style='rca_red', label='R'))
rear.append(R('rear.ch2_l', 'socket', 'CH 2 L (RCA, LINE/PHONO)', 'p14 #6', 331.5, 19.9, dia=10.0, style='rca_white', label='L'))
rear.append(R('rear.ch2_line_phono', 'switch', 'CH 2 LINE/PHONO selector', 'p14 #7', 347.5, 18.0, w=4.0, hgt=6.4, protrude=3.0, frame={'w': 10.0, 'hgt': 6.4}, shape='slide', style='slide'))
rear.append(R('rear.signal_gnd', 'terminal', 'SIGNAL GND terminal', 'p14 #8', 366.0, 31.4, dia=15.0, protrude=8.0, style='ground'))
rear.append(R('rear.ch1_line_phono', 'switch', 'CH 1 LINE/PHONO selector', 'p14 #7', 384.5, 18.0, w=4.0, hgt=6.4, protrude=3.0, frame={'w': 10.0, 'hgt': 6.4}, shape='slide', style='slide'))
rear.append(R('rear.ch1_r', 'socket', 'CH 1 R (RCA, LINE/PHONO)', 'p14 #9', 400.5, 19.9, dia=10.0, style='rca_red', label='R'))
rear.append(R('rear.ch1_l', 'socket', 'CH 1 L (RCA, LINE/PHONO)', 'p14 #9', 414.5, 19.9, dia=10.0, style='rca_white', label='L'))
rear.append(R('rear.aux_r', 'socket', 'AUX R (RCA)', 'p14 #10', 439.0, 19.9, dia=10.0, style='rca_red', label='R'))
rear.append(R('rear.aux_l', 'socket', 'AUX L (RCA)', 'p14 #10', 453.0, 19.9, dia=10.0, style='rca_white', label='L'))
rear.append(R('rear.mic2', 'socket', 'MIC 2 (1/4" TRS, balanced)', 'p14 #11', 516.0, 19.9, dia=17.5, style='jack_6_35 hex', label='BALANCED'))
rear.append(R('rear.mic2_att', 'knob', 'MIC 2 ATT.', 'p14 #12', 533.0, 19.9, dia=8.0, protrude=6.0, style='knob_pointer', label='ATT.'))
rear.append(R('rear.mic1', 'socket', 'MIC 1 (XLR / 1/4" TRS combo, balanced)', 'p14 #13', 563.0, 28.39, dia=23.4, style='combo', label='BALANCED'))
rear.append(R('rear.mic1_att', 'knob', 'MIC 1 ATT.', 'p14 #12', 593.0, 19.9, dia=8.0, protrude=6.0, style='knob_pointer', label='ATT.'))
rear.append(R('rear.power', 'button', 'Power switch (STANDBY / ON)', 'p14 #14', 621.0, 18.9, w=12.0, d=9.0, protrude=2.0, frame={'w': 17.0, 'hgt': 12.8}, style='rubber'))
rear.append(R('rear.dc_in', 'socket', 'DC IN 24 V', 'p14 #15', 646.0, 19.91, dia=14.2, style='dc', label='DC IN'))
rear.append(R('rear.cord_hook', 'terminal', 'Cord hook', 'p14 #16', 681.0, 12.4, w=17.6, hgt=8.2, protrude=9.58, style='hook',
              notes='protrudes 9.58 mm behind the rear face (top drawing)'))
rear_prints = []
for xrv, z, t in ((116.0, 47.0, 'MASTER 1'), (170.0, 47.0, 'MASTER 2'), (211.2, 47.0, 'BOOTH'), (211.2, 43.5, '(BALANCED)'), (278.1, 47.0, 'USB'),
                  (324.5, 47.0, 'CH 2'), (407.5, 47.0, 'CH 1'), (446.0, 47.0, 'AUX'), (524.5, 47.0, 'MIC 2'), (578.0, 47.0, 'MIC 1'), (646.0, 34.5, 'DC IN'),
                  (621.0, 34.5, 'STANDBY / ON'), (533.0, 31.0, 'ATT.'), (593.0, 31.0, 'ATT.'), (266.2, 28.5, 'B'), (290.0, 28.5, 'A'), (366.0, 45.0, 'SIGNAL GND'),
                  (347.5, 26.0, 'LINE  PHONO'), (384.5, 26.0, 'LINE  PHONO')):
    rear_prints.append({'kind': 'printed_text', 'x': round(MX - xrv, 2), 'x_rear_view': xrv, 'z': z, 'text': t, 'size': 2.1 if z == 47.0 else 1.7})

# ------------------------------------------------------------------ dossier
pub = lambda v, note=None: V(v, 'pub', P106, note)
dossier = {
    'schema_version': '1.1', 'id': 'ddj-rev7', 'generated': datetime.date.today().isoformat(),
    'identity': {
        'brand': 'Pioneer DJ', 'model': 'DDJ-REV7', 'maker': 'AlphaTheta Corporation (Pioneer DJ brand), Yokohama, Japan',
        'category': 'controller', 'decks': 2, 'mixer_channels': 2,
        'year_released': V(2022, '3p', 'raw/pages/pioneerdj_news_2022_introducing-ddj-rev7.txt', 'maker news item "Introducing the DDJ-REV7", 2022; press renders are dated 211206'),
        'item_no': None,
        'naming': 'Show as "in the style of a battle-style DJ controller with motorised platters"; never as the maker\'s or as affiliated.',
        'variants': [{'model': 'DDJ-REV7-N', 'note': 'limited gold edition: same body, controls and layout; gold top panel and gold accents (maker renders pioneerdj_gold-N_*.png, maker page pioneerdj_product_ddj-rev7-n_gold.txt with identical specifications)',
                      'c': 'pub', 'src': 'raw/pages/pioneerdj_product_ddj-rev7-n_gold.txt'}],
        'sibling': 'DDJ-REV5 and DDJ-REV1 (same battle layout, static jog wheels; manuals in raw/manuals/sibling-*)',
        'layout': 'battle style: mixer in the centre, tempo sliders turned horizontal and moved to the rear of each deck',
    },
    'coordinate_system': {
        'units': 'mm', 'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ',
        'front_panel': 'the face toward the DJ: x as on top (from the left end), z up from the desk',
        'rear_panel': 'x as on top; x_rear_view = 732 - x is measured from the left as seen from behind; z up from the desk',
        'left_panel': 'the left end face: y as on top, z up from the desk', 'right_panel': 'the right end face: y as on top, z up from the desk',
        'heights': 'h is height above the top face; the top face is 62.0 mm above the desk',
        'note': 'Top face is 732.0 x 362.0 mm; the published depth 382.2 mm includes the front knobs (10.7 mm) and the rear terminals / cord hook (9.58 mm).',
    },
    'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party', 'drw': 'measured on the maker\'s to-scale vector drawing in the manual (DRI1713D p.12 top, p.13 front and rear; scaled so the width is the published 732.0 mm)',
                        'photo': 'measured on a maker render or photo scaled by a published size', 'est': 'estimate', 'mem': 'model memory, not checked'},
    'body': {
        'published': {'width_mm': pub(732.0), 'depth_mm': pub(382.2), 'height_mm': pub(82.4), 'weight_kg': pub(10.7, '23.6 lbs'),
                      'also': [V('732.0 x 382.2 x 82.4 mm, 10.7 kg', 'pub', PAGE), V('732 x 382 mm, depth (height) 82 mm, 10.7 kg', '3p', 'raw/pages/bonedo_test_de.txt')],
                      'conflicts': ['Jog size: "7-inch" (maker) is the platter top; the die-cast platter is 207 mm (manual p.107) and the slip sheets 174 mm (manual p.104) or 175 mm (maker support page).',
                                    'Tempo slider length: 60 mm (thedjshop) vs about 100 mm (printed scale 100.5 mm on the drawing; slot 106.4 mm). The drawing is CAD-exact, so 60 mm looks wrong.',
                                    'Pads: bonedo writes "250 x 200 mm" (clearly 25 x 20 mm meant); the drawing gives caps 23.87 x 19.37 mm in 26.4 x 21.9 mm openings.',
                                    'FX display: bonedo writes "350 x 100 mm" (35 x 10 mm meant); the drawing gives a 38.1 x 15.8 mm frame.',
                                    'Dimensions 731 x 81.3 x 381 mm attributed to homedjstudio by the collecting run are not in the saved page text and were dropped.',
                                    'djtechtools: the platters "seemed a lot bigger than the advertised seven inches" (no number given).']},
        'measured': {
            'top_face_width_mm': V(732.0, 'drw', P12, 'outline 374.19 pt; scale 1.95623 mm/pt from the published width'),
            'top_face_depth_mm': V(362.0, 'drw', P12, 'outline 185.05 pt x 1.95623'),
            'overall_depth_mm': V(382.28, 'drw', P12, 'front knobs to rear cord hook; published 382.2 (+0.08 mm)'),
            'top_face_above_desk_mm': V(62.0, 'drw', P13, 'front and rear elevations; flat top'),
            'overall_height_mm': V(82.4, 'drw', P13, 'front outline 42.889 pt x 1.92119 = 82.40; rear 43.94 pt x 1.87526 = 82.40; = published'),
            'feet_height_mm': V(1.7, 'drw', P13),
            'tallest_part_above_top_mm': V(20.4, 'drw', P13, 'EQ knobs'),
            'end_chamfer': {'vertical_to_z': 13.0, 'bottom_inset_mm': 11.6, 'at_z': 1.7, 'c': 'drw', 'src': P13, 'note': 'both end walls run vertical down to z 13.0, then a 45-degree chamfer in to 11.6 mm at the underside (front and rear elevations)'},
            'scale_checks': ['Drawing p.12 scaled to 732.0 mm wide gives a 362.0 mm deep top face and 382.28 mm overall depth (published 382.2).',
                             'Front elevation p.13 scaled to 732.0 mm gives 82.40 mm height (published 82.4); rear elevation likewise 82.40 mm.',
                             'Platter base in the front elevation spans 207 mm (published die-cast platter 207 mm).',
                             'Right deck = left deck + 490.0 mm on 6 controls; mixer channel 2 = 732 - x of channel 1 (EQ 429.11 vs 429.0).',
                             'Maker top render (4546 x 2372 px) is orthographic: body 4544 x 2247 px = 732.0 x 362.0 mm at 6.2072 px/mm on both axes.',
                             'Control centres land on 0.5 mm values (205.50, 81.50, 52.00, 103.00 ...), so the drawing is CAD output, not a sketch.']},
        'silhouette_top': {'shape': 'rectangle', 'corner_radius_mm': V(5.0, 'drw', P12, '2.56 pt'), 'outline_mm': [[0, 0], [732.0, 0], [732.0, 362.0], [0, 362.0]],
                           'extras': 'front knobs stand 10.7 mm proud of the front face; rear terminals and the cord hook 9.58 mm behind the rear face'},
        'modules': [
            {'id': 'deck_left_upper', 'rect': [3.0, 3.0, 236.6, 116.1], 'color': '#1f1f21', 'note': 'brushed dark metal plate (render)'},
            {'id': 'deck_left_lower', 'rect': [3.01, 117.1, 236.61, 359.0], 'color': '#0e0e0f', 'note': 'matte black plate around the platter'},
            {'id': 'mixer_upper', 'rect': [237.8, 3.0, 494.2, 116.1], 'color': '#1f1f21', 'note': 'brushed; its lower edge steps down to y 147.8 between x 286.8 and 445.2 around SHIFT (polygon in mixer_upper_outline)'},
            {'id': 'mixer_lower', 'rect': [237.8, 117.1, 494.2, 359.0], 'color': '#0e0e0f'},
            {'id': 'deck_right_upper', 'rect': [495.4, 3.0, 729.0, 116.1], 'color': '#1f1f21'},
            {'id': 'deck_right_lower', 'rect': [495.4, 117.1, 729.0, 359.0], 'color': '#0e0e0f'}],
        'mixer_upper_outline': {'c': 'drw', 'src': P12, 'points': [[237.8, 3.0], [237.8, 116.1], [283.9, 116.1], [286.8, 117.3], [315.1, 147.2], [316.6, 147.8], [415.4, 147.8],
                                                                     [416.9, 147.2], [445.2, 117.3], [448.1, 116.1], [494.2, 116.1], [494.2, 3.0]]},
        'seams': [{'x': 237.2, 'y0': 3.0, 'y1': 359.0, 'width_mm': 0.9, 'c': 'drw'}, {'x': 494.8, 'y0': 3.0, 'y1': 359.0, 'width_mm': 0.9, 'c': 'drw'},
                  {'y': 116.6, 'x0': 3.0, 'x1': 236.6, 'width_mm': 0.9, 'c': 'drw'}, {'y': 116.6, 'x0': 495.4, 'x1': 729.0, 'width_mm': 0.9, 'c': 'drw'},
                  {'x': 2.7, 'y0': 3.0, 'y1': 359.0, 'width_mm': 0.5, 'c': 'drw'}, {'x': 729.3, 'y0': 3.0, 'y1': 359.0, 'width_mm': 0.5, 'c': 'drw'},
                  {'y': 2.7, 'x0': 3.0, 'x1': 729.0, 'width_mm': 0.5, 'c': 'drw'}, {'y': 359.3, 'x0': 3.0, 'x1': 729.0, 'width_mm': 0.5, 'c': 'drw'},
                  {'note': 'mixer upper/lower seam follows mixer_upper_outline (drawn by model/extra.js)', 'c': 'drw'}],
        'end_caps': None,
        'feet': {'count': 4, 'shape': 'rectangular rubber strips', 'size_mm': V([40.0, 16.0], 'est', P13, 'length 40 mm along x from the front and rear elevations; width unknown'),
                 'height_mm': V(1.7, 'drw', P13), 'centres_mm': [{'x': 51.0, 'y': 30.0}, {'x': 681.0, 'y': 30.0}, {'x': 51.0, 'y': 332.0}, {'x': 681.0, 'y': 332.0}],
                 'centre_pad': {'x0': 346.0, 'x1': 386.0, 'z0': 0.7, 'z1': 1.7, 'c': 'drw', 'note': 'a pad under the middle that stops 0.7 mm above the desk'},
                 'conf': {'pos': 'est', 'tol_mm': {'pos': 15.0}}, 'src': P13, 'note': 'x from the drawings; y positions are a guess (no underside photo found)'},
        'underside': None,
        'side_insets': [{'face': 'left', 'y0': 136.0, 'y1': 291.0, 'z0': 1.7, 'z1': 56.0, 'r_top': 3.0, 'c': 'photo', 'src': SIDEP, 'holds': [], 'note': 'hand-grip recess under the top lip (y from the x = 3 line on the top drawing, height from the bonedo side photo)'},
                        {'face': 'right', 'y0': 136.0, 'y1': 291.0, 'z0': 1.7, 'z1': 56.0, 'r_top': 3.0, 'c': 'photo', 'src': SIDEP, 'holds': []}],
        'top_plate_finish': 'brushed dark metal upper plates (decks and mixer top), matte black lower plates; white and grey legends; grey print boxes with dark text',
        'engine': {'body_color': '#1d1d1f', 'face_color': '#222224', 'top_color': '#1f1f21', 'legend_color': '#e4e5e8', 'legend_dim_color': '#a8a9ad',
                   'top_roughness': 0.62, 'top_metalness': 0.15, 'body_roughness': 0.8},
    },
    'materials': [
        {'part': 'housing', 'material': V('metal top plates on a plastic and metal chassis', 'est', None, 'weight 10.7 kg; not stated'), 'finish': 'matte black textured sides (render)', 'color': '#1d1d1f'},
        {'part': 'upper top plates', 'material': V('brushed metal look', 'photo', TOPR), 'finish': 'dark brushed, horizontal grain', 'color': '#333335'},
        {'part': 'lower top plates', 'material': V('painted metal or plastic', 'est'), 'finish': 'matte black', 'color': '#0e0e0f'},
        {'part': 'platter', 'material': V('aluminium die-cast, 207 mm', 'pub', P106), 'finish': 'silver bevel, dark sloped band with white oval strobe dots, thin silver inner ring', 'color': '#d8d8da'},
        {'part': 'platter top plate', 'material': V('acrylic with a vinyl-like texture', 'pub', PAGE, '"The acrylic top plate is finished with a vinyl-like texture"'), 'finish': 'gloss black with fine grooves', 'color': '#0b0b0c'},
        {'part': 'slip sheets', 'material': V('2 sheets under the top plate, OD 174 ID 135 < 1.6 mm total', 'pub', MAN + '#page=104'), 'finish': 'hidden', 'color': None},
        {'part': 'knobs', 'material': V('plastic, knurled', 'photo', TOPR), 'finish': 'black with white pointer; FILTER chrome; TRIM grey metallic', 'color': '#161618'},
        {'part': 'fader caps', 'material': V('chrome-plated plastic', 'photo', TOPR), 'finish': 'chrome', 'color': '#b4b6ba'},
        {'part': 'pads', 'material': V('rubber', 'pub', PAGE), 'finish': 'translucent, RGB lit', 'color': 'RGB'},
        {'part': 'keys', 'material': V('rubber or plastic caps with lit legends', 'photo', TOPR), 'finish': 'dark caps, lit legends; blue framed keys for the scratch/slot row and FX select', 'color': '#141416'},
    ],
    'specs': {
        'software': [V('Serato DJ Pro (included)', 'pub', PAGE), V('rekordbox (supported)', 'pub', PAGE)],
        'decks': 2, 'channels': 2,
        'turntable': {'drive': pub('servo direct drive, 3-phase brushless DC motor'), 'brake': pub('electronic brake'), 'speeds_rpm': pub('33 1/3, 45'),
                      'pitch_range': pub('+-8, +-16, +-50 %'), 'platter': pub('aluminium die-cast, 207 mm'), 'starting_torque': pub('0.18 N m'), 'start_time': pub('0.7 s (33 1/3 rpm)'),
                      'top_plate': V('7 inch, acrylic, vinyl-like texture', 'pub', PAGE), 'torque_modes': V('low / high', 'pub', PAGE)},
        'on_jog_display': V('3.5 inch colour LCD in each platter centre', 'pub', PAGE),
        'pads': V('16 RGB rubber performance pads, 8 per deck', 'pub', PAGE),
        'faders': {'channel_mm': V(40, 'drw', P12, 'printed scale 40 mm; travel not published'), 'crossfader': V('MAGVEL FADER PRO (magnetic)', 'pub', PAGE),
                   'crossfader_scale_mm': V(43.9, 'drw', P12), 'tempo_mm': [V(100, 'drw', P12, 'printed scale 100.5 mm'), V(60, '3p', 'raw/pages/retailer_thedjshop.txt', '"tempo sliders (60mm in length)"; conflicts with the drawing')]},
        'fx': V('Beat FX (Serato), 6 FX SELECT buttons, 2 effect levers, LEVEL/DEPTH, OLED display', 'pub', MAN + '#page=84'),
        'audio': {'sample_rate': pub('48 kHz'), 'bit_depth': pub('24 bit'),
                  'snr_db': pub('USB 110, LINE 95, PHONO 84, AUX LINE 95, AUX PORTABLE 89, MIC 81'), 'thd': pub('USB 0.003 %'),
                  'inputs': pub('LINE -12 dBu / 47 kohm; PHONO -52 dBu; AUX -12 / -24 dBu; MIC -57 dBu / 3 kohm'),
                  'outputs': pub('MASTER 1 +6 dBu (rated +24); MASTER 2 +2 dBu (+20); BOOTH +6 dBu (+24); PHONES +8 dBu / 32 ohm'),
                  'crosstalk_db': pub('LINE 89, PHONO 78'), 'eq': pub('HI/MID/LOW -inf to +6 dB at 20 kHz / 1 kHz / 20 Hz'), 'mic_eq': pub('HI/LOW +-12 dB at 10 kHz / 100 Hz')},
        'power': {'spec': pub('DC 24 V 1000 mA; AC adapter DC 24 V 3.75 A (UNI390-2437); 0.3 W when off')},
    },
    'io': [{'panel': c.get('surface'), 'id': c['id'], 'type': c['style'] if c['type'] in ('socket', 'terminal') else c['type'], 'role': c['name'], 'count': 1}
           for c in front + rear if c['type'] in ('socket', 'terminal', 'switch')],
    'top_panel': {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': top_prints,
                  'wells': [{'rect': [303.0, 104.2, 329.0, 124.0], 'r': 3.0, 'note': 'effect lever housing ch1'}, {'rect': [403.0, 104.2, 429.0, 124.0], 'r': 3.0, 'note': 'effect lever housing ch2'}],
                  'print_source': 'legends from the maker top render text and the drawing\'s print boxes, redrawn as our own type; brand_mark zones left blank'},
    'left_panel': {'size_mm': [D, TOP], 'controls': [], 'prints': [], 'note': 'plain end wall with a hand-grip recess (body.side_insets)'},
    'right_panel': {'size_mm': [D, TOP], 'controls': [], 'prints': [], 'note': 'plain end wall with a hand-grip recess (body.side_insets)'},
    'front_panel': {'size_mm': [W, TOP], 'controls': front, 'prints': front_prints},
    'rear_panel': {'size_mm': [W, TOP], 'controls': rear, 'prints': rear_prints},
    'internals': {
        'known': ['Motor: servo direct drive, 3-phase brushless DC, electronic brake, starting torque 0.18 N m (manual p.107).',
                  'Platter: aluminium die-cast, 207 mm; only the outer ring turns, the screen in the centre is fixed; a plastic ring under the top plate carries the position tooth (djtechtools).',
                  'Top plate: removable acrylic with groove texture over 2 slip sheets (OD 174 / ID 135 mm, < 1.6 mm, manual p.104; support page says OD 175).',
                  'Strobe-style dots on the platter rim, no strobe lamp (bonedo).'],
        'not_known': ['service part numbers and board names: the AVL Gear parts list that gave them was fetched past a block and removed on 2026-12-18', 'chassis material and wall thickness', 'motor and bearing dimensions', 'screw count and underside layout', 'feet positions in y'],
        'src': ['raw/pages/djtechtools_2022_launch-article.txt', 'raw/pages/bonedo_test_de.txt', MAN],
        'photos': ['raw/internals/digitaldjtips_slipsheets_top-plate-removed.jpg', 'raw/internals/djtechtools_IMG_6984_top-plate-removed.jpeg'],
    },
    'models_3d': {'exact': None, 'nearest': [{'name': 'Pioneer Rev 7 Controller (Sketchfab, by DDman1000)', 'downloadable': False, 'used': False, 'note': 'recorded only; never imported, converted or traced'}],
                  'searched': ['Sketchfab (collecting run)'], 'technique_refs': 'see /mnt/project-files/gear-builder/refs3d/TECHNIQUES.md'},
    'reference_files': json.load(open(os.path.join(DEV, 'raw/sources.json'))),
    'reference_links': [
        {'url': 'https://www.pioneerdj.com/en/product/controller/ddj-rev7/black/overview/', 'kind': 'page', 'owner': 'maker', 'notes': 'saved as raw/pages/pioneerdj_product_ddj-rev7.txt: 732.0 x 382.2 x 82.4 mm, 10.7 kg; 3.5-inch LCD; acrylic top plate with vinyl-like texture'},
        {'url': 'https://www.bonedo.de/artikel/pioneer-dj-ddj-rev7-test/', 'kind': 'review', 'owner': 'bonedo', 'notes': 'saved as raw/pages/bonedo_test_de.txt: 732 x 382 x 82 mm, 10.7 kg, removable acrylic top with groove texture, strobe dots on the rim without lamp, 3.5 inch displays'},
        {'url': 'https://support.alphatheta.com/', 'kind': 'support', 'owner': 'maker', 'notes': 'saved as raw/pages/alphatheta_support_how-to-replace-slip-sheets.txt: slip sheet OD 175, ID 135, < 1.6 mm, 2 sheets'},
    ],
    'gaps': ['No underside photo: feet y positions and size are estimates; the 4 feet and the centre pad x come from the elevations.',
             'No end (side) drawing: the end-wall hand-grip recess is sized from one real side photo.',
             'Knob heights of the deck controls (rotary selector, STOP TIME, TEMPO cap) are hidden behind the platters in both elevations; rotary and tempo cap from the maker rear render, STOP TIME estimated.',
             'Crossfader and headphone cue fader cap heights are not visible in any elevation (estimated).',
             'Fader travel is not published; channel 40 mm and crossfader 44 mm are the printed scales.',
             'Pad, key and screen colours are as rendered by the maker (software sets them).',
             'Platter rim profile from the front elevation silhouette only (about 0.5 mm); the dot rows and counts from the top drawing.',
             'No 3D model was used.'],
}

out = os.path.join(DEV, 'dossier.json')
json.dump(dossier, open(out, 'w'), indent=1, ensure_ascii=False)
n = {'top': len(controls), 'front': len(front), 'rear': len(rear)}
print('wrote', out, n)
