"""Write dossier.json for ddj-rev5 from the measured values (manual DRI1872B p.7 top drawing, p.37 front and rear
elevations, service manual DRT2007 p.10/16 knob parts; maker top render for colours).
usage: python3 -I tools/build_dossier.py <device folder>
Top positions are mm from the rear-left corner of the body outline seen from above (x right, y toward the DJ)."""
import json, sys, os, datetime

DEV = sys.argv[1] if len(sys.argv) > 1 else '.'
MAN = 'raw/manuals/DDJ-REV5_DRI1872B_manual_EN.pdf'
P7, P37, P36 = MAN + '#page=7', MAN + '#page=37', MAN + '#page=36'
PSPEC = MAN + '#page=133'
SM = 'raw/manuals/DDJ-REV5_SM_DRT2007_service-manual.pdf'
SM10, SM16, SM3, SM15 = SM + '#page=10', SM + '#page=16', SM + '#page=3', SM + '#page=15'
TOPR = 'raw/photos-retailer/shopify_ddj-rev5_cgi_top_3300x1836.png'
FRONTR = 'raw/photos-official/pioneerdj_wayback20230807124256_pc-cgi_front_1792x1316.png'
ANGLER = 'raw/photos-official/pioneerdj_wayback20230807150318_pc-cgi_angle_1792x1316.png'
SPEC = 'raw/pages/pioneerdj_ddj-rev5_specifications.txt'
NEWS = 'raw/pages/pioneerdj_news_2023_ddj-rev5-launch.txt'
LM = 'raw/pages/retailer_longmcquade.txt'
W, D, TOP, FOOT = 736.0, 362.0, 53.0, 2.0
UP = 1.5          # mixer upper plate stands 1.5 mm above the deck plates (front elevation)
DX = 477.11       # right deck = left deck moved 477.11 mm (tempo, rotary, KEY LOCK, SELECT, BPM start)
MX = 736.0        # mixer channel 2 = 736 - x of channel 1

def V(v, c, src=None, note=None):
    o = {'v': v, 'c': c, 'src': src}
    if note: o['note'] = note
    return o

def conf(pos='drw', size='drw', h='drw', tp=0.3, ts=0.3, th=0.8):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}

def C(id, section, type, name, ref, x, y, src=P7, cf=None, **kw):
    o = {'id': id, 'section': section, 'type': type, 'name': name, 'manual_ref': ref, 'x': round(x, 2), 'y': round(y, 2)}
    o.update(kw); o['surface'] = 'top'; o['conf'] = cf or conf(h='est', th=0.8); o['src'] = src
    return o

KEYH = 1.5  # key caps stand about 1.5 mm proud (elevations show keys at z 54.3-55.0 behind larger parts)
ORANGE, RED, BLUE, WHITE, GREEN = '#f39a2c', '#ef3e3a', '#2f8cff', '#eef0f4', '#3ce07a'
BLUECAP = '#0b2f66'

# ------------------------------------------------------------------ decks (right deck copied +477.11 mm)
def deck(n):
    s = 'deck_left' if n == 1 else 'deck_right'
    k = lambda id: '%s.%s' % (s, id)
    c = []
    c.append(C(k('tempo'), s, 'pitch_fader', 'Tempo slider, deck %d (horizontal)' % n, 'p10 #11', 83.0, 26.75,
               slot={'y': 26.75, 'x0': 29.81, 'x1': 136.21, 'w': 2.4}, travel_mm=100,
               cap={'w': 20.0, 'd': 18.0, 'h': 8.1, 'color': '#1c1c1e', 'finish': 'black plastic, white centre line', 'shape': 'flat', 'line_color': '#e8e8ea'},
               scale={'x0': 32.75, 'x1': 133.25, 'y0': 39.32, 'y1': 43.5, 'ticks': 21, 'labels': ['-', '+']},
               frame={'outer': [20.16, 15.9, 145.86, 37.6], 'inner': [20.91, 16.65, 145.11, 36.85], 'note': 'dark recess around the slot'},
               h=8.1, shape='slot', style='pitch_horizontal', orientation='horizontal',
               function='tempo; minus at the left, plus at the right (battle layout: slider turned 90 degrees and moved to the rear)',
               part_no=V('DNK6629 (knob, tempo slider; black with white line)', 'pub', SM10),
               cf=conf(h='drw', th=1.0), notes='cap height 8.1 mm from the rear elevation p.37 (cap top 61.1 mm above the desk, plate 53.0); printed scale 100.5 mm; cap drawn in the centre'))
    c.append(C(k('rotary'), s, 'encoder', 'Rotary selector (push), deck %d' % n, 'p16 #1', 222.81, 26.75, dia=19.0, ring_dia=22.6, h=12.7,
               shape='round', style='encoder_large', bezel={'inner_dia': 20.6, 'outer_dia': 25.2, 'color': '#3a3b3e'},
               function='turn: browse; push: switch list; SHIFT + push: prepare', part_no=V('DAA1246 (dial knob, black)', 'pub', SM10),
               cf=conf(h='drw', th=0.8), notes='knob top 65.7 mm above the desk in the rear elevation; top face 15.05 mm; rings 25.2 / 22.6 / 20.6 drawn'))
    c.append(C(k('back'), s, 'button', 'BACK (VIEW)', 'p16 #2', 211.76, 55.75, w=11.04, d=7.73, h=KEYH, hole={'w': 12.39, 'd': 9.09},
               shape='rounded_rect', style='dark_text', light=WHITE, cap_text='BACK', label='- UTILITY', function='back; SHIFT: view'))
    c.append(C(k('load'), s, 'button', 'LOAD (DECK MOVE)', 'p16 #3', 230.66, 55.75, w=16.3, d=14.3, h=KEYH, hole={'w': 18.65, 'd': 15.65},
               shape='rounded_rect', style='dark_text', light=WHITE, cap_text='LOAD', label='.. INST. DOUBLES', function='load track; double-press: instant doubles; SHIFT: deck move'))
    c.append(C(k('range'), s, 'button', 'RANGE (tempo range; RESET)', 'p8 #3', 24.51, 55.16, dia=9.0, hole_dia=11.6, h=KEYH, shape='round',
               style='round metal_bezel unlit', cap_color='#2a2b2e', label='RANGE', function='tempo range; SHIFT: tempo reset'))
    c.append(C(k('key_lock'), s, 'button', 'KEY LOCK (VINYL)', 'p8 #2', 46.51, 55.25, dia=8.4, hole_dia=11.58, h=KEYH, shape='round',
               style='transport', light=RED, cap_icon='lock', label='KEY LOCK', function='key lock (red ring); SHIFT: vinyl mode'))
    c.append(C(k('sync'), s, 'button', 'SYNC (SYNC OFF)', 'p8 #1', 68.51, 55.25, dia=8.4, hole_dia=11.58, h=KEYH, shape='round',
               style='transport', light=WHITE, cap_icon='record', label='SYNC', function='beat sync; SHIFT: sync off',
               notes='white lit ring with a 3.5 mm centre dot (drawing, render)'))
    c.append(C(k('bpm_indicator'), s, 'indicator', 'Auto BPM Transition length indicator (1 / 2 / 4 / 8 BAR)', 'p11 #12-13', 104.84, 55.5, w=32.0, d=4.0, h=0.0,
               leds=[{'x': 92.82, 'text': '1'}, {'x': 100.96, 'text': '2'}, {'x': 108.79, 'text': '4'}, {'x': 116.85, 'text': '8'}], light='#ff3b30', style='lit_numerals',
               notes='red lit numerals in a black 88.7 x 13.7 mm window (window, numerals and BAR box drawn as prints); SELECT and start keys sit in the same window',
               cf=conf(h='drw')))
    c.append(C(k('bpm_select'), s, 'button', 'SELECT (Auto BPM Transition length)', 'p11 #12', 138.96, 55.25, w=18.0, d=6.0, h=KEYH, hole={'w': 19.2, 'd': 7.2},
               shape='rounded_rect', style='dark_text', light=WHITE, cap_text='SELECT'))
    c.append(C(k('bpm_start'), s, 'button', 'Auto BPM Transition start', 'p11 #13', 166.81, 55.25, dia=9.35, hole_dia=12.8, h=KEYH, shape='round',
               style='transport', light=RED, cap_icon='play', function='starts Auto BPM Transition (red ring)'))
    c.append(C(k('auto_loop'), s, 'button', 'AUTO LOOP (ACTIVE)', 'p9 #6', 36.01, 82.25, w=32.0, d=7.4, h=KEYH, hole={'w': 34.4, 'd': 9.8},
               shape='rounded_rect', style='dark_text', light=ORANGE, cap_text='AUTO LOOP'))
    c.append(C(k('loop_half'), s, 'button', '1/2X (loop IN)', 'p9 #5', 87.61, 82.25, w=13.0, d=7.4, h=KEYH, hole={'w': 15.4, 'd': 9.8},
               shape='rounded_rect', style='dark_text', light=ORANGE, cap_text='1/2X'))
    c.append(C(k('loop_double'), s, 'button', '2X (loop OUT)', 'p9 #4', 106.62, 82.25, w=13.0, d=7.4, h=KEYH, hole={'w': 15.4, 'd': 9.8},
               shape='rounded_rect', style='dark_text', light=ORANGE, cap_text='2X'))
    c.append(C(k('slip'), s, 'button', 'SLIP (WAKE UP)', 'p11 #14', 152.08, 82.25, w=13.0, d=7.4, h=KEYH, hole={'w': 15.4, 'd': 9.8},
               shape='rounded_rect', style='dark_text', light=RED, cap_text='-', label='SLIP'))
    c.append(C(k('censor'), s, 'button', 'CENSOR (REVERSE)', 'p11 #15', 171.0, 82.25, w=13.0, d=7.4, h=KEYH, hole={'w': 15.4, 'd': 9.8},
               shape='rounded_rect', style='dark_icon', light=RED, cap_icon='loop', label='CENSOR'))
    c.append(C(k('key_minus'), s, 'button', 'KEY - (KEY SYNC)', 'p11 #16', 213.35, 82.25, w=13.0, d=7.4, h=KEYH, hole={'w': 15.4, 'd': 9.8},
               shape='rounded_rect', style='dark_text', light=RED, cap_text='-'))
    c.append(C(k('key_plus'), s, 'button', 'KEY + (KEY RESET)', 'p11 #16', 232.28, 82.25, w=13.0, d=7.4, h=KEYH, hole={'w': 15.4, 'd': 9.8},
               shape='rounded_rect', style='dark_text', light=RED, cap_text='+'))
    c.append(C(k('stems'), s, 'button', 'STEMS (STEMS SOLO)', 'p9 #7', 36.01, 103.9, w=32.0, d=7.4, h=KEYH, hole={'w': 34.4, 'd': 9.8},
               shape='rounded_rect', style='framed', light=BLUE, cap_color=BLUECAP, cap_text='STEMS'))
    for i, (xx, nm) in enumerate(zip([90.45, 116.35, 142.22, 168.12], ['VOCAL', 'MELODY', 'BASS', 'DRUMS'])):
        c.append(C(k('stem_%s' % nm.lower()), s, 'button', '%s stem / PAD %d' % (nm, i + 1), 'p9 #8', xx, 103.85, w=18.7, d=8.4, h=KEYH,
                   hole={'w': 21.35, 'd': 10.0}, shape='rounded_rect', style='framed', light=BLUE, cap_color='#141416', label=nm,
                   notes='line-shaped key with an 18.0 x 2.5 mm lit blue bar (drawing, render); PAD %d printed below' % (i + 1)))
    c.append(C(k('hot_cue'), s, 'button', 'HOT CUE (SAVED LOOP), deck pad mode', 'p11 #17', 213.36, 103.84, w=13.0, d=7.4, h=KEYH, hole={'w': 15.4, 'd': 9.8},
               shape='rounded_rect', style='framed', light=BLUE, cap_color=BLUECAP, cap_text='HOT CUE'))
    c.append(C(k('scratch_bank'), s, 'button', 'SCRATCH BANK (SAMPLER), deck pad mode', 'p11 #17', 232.28, 103.84, w=13.0, d=7.4, h=KEYH, hole={'w': 15.4, 'd': 9.8},
               shape='rounded_rect', style='framed', light=BLUE, cap_color=BLUECAP, cap_text='SCRATCH\nBANK'))
    c.append(C(k('stems_solo_led'), s, 'button', 'STEMS SOLO indicator', 'p9 #7', 24.91, 112.5, w=5.2, d=1.8, h=0.3, shape='rect',
               style='lit_full', light=RED, function='lit while Stems solo is on', notes='5.2 x 1.8 mm lamp (drawing), red in the render'))
    c.append(C(k('deck_select'), s, 'button', 'DECK %d/%d (DUAL)' % (n, n + 2), 'p10 #9', 24.56, 162.25, dia=9.0, hole_dia=11.5, h=KEYH, shape='round',
               style='transport', light=RED, cap_text=str(n + 2), label='DECK', function='switch deck %d / %d; SHIFT: dual deck' % (n, n + 2),
               notes='rings 9.0 / 11.5 / 14.5 drawn; red ring in the render'))
    c.append(C(k('jog'), s, 'jog_wheel', 'Jog wheel with On Jog Display, deck %d' % n, 'p10 #10', 129.31, 229.25,
               dia=204.98, top_dia=167.9, h=19.1, shape='round', style='jog_static_display scalloped', scallops=24, scallop_len_mm=17.96,
               rim_color='#2b2b2d', display_dia=73.6, display_accent='#ff3b30', top_finish='gloss black, vinyl-like grooves',
               profile_rz=[[102.49, 0.0], [102.0, 1.2], [101.2, 1.9], [90.5, 12.35], [86.9, 16.1], [85.3, 16.1], [85.3, 17.8], [83.95, 19.1]],
               dimples={'count': 24, 'r': 94.8, 'outer_mm': [17.96, 12.73], 'inner_mm': [11.99, 8.48], 'start_deg': 0,
                        'dots': {'count': 24, 'r': 90.0, 'offset_deg': 7.5, 'note': 'small round dots between the dimples'}},
               rings_dia=[171.98, 170.6, 168.29, 166.2], grooves={'dia0': 96.13, 'dia1': 162.13, 'pitch_dia_mm': 2.0},
               fixed_ring={'outer_dia': 216.0, 'inner_dia': 208.0, 'z_above_plate': 1.5, 'color': '#c8c9cc', 'note': 'silver ring on the plate around the jog; does not turn'},
               centre={'dia': 73.6, 'knurl': True, 'ticks_r': [12.8, 28.6], 'ring_dia': 28.0, 'marker': {'r': 22.0, 'angle_deg': 140, 'color': '#ff3b30'},
                       'text': [str(n), 'DECK', str(n + 2)], 'note': 'On Jog Display: playhead position marker on a tick ring; deck number in the middle'},
               function='scratch / pitch bend; touch-sensitive top', cf=conf(pos='drw', size='drw', h='drw', tp=0.3, ts=0.5, th=0.5),
               notes='front elevation p.37: rim rises at about 45 degrees from r 101.2 (z 54.9) to r 86.9 (z 69.1), a step at r 85.3, flat top r <= 83.9 at z 72.1 (19.1 mm above the plate); 24 oval dimples on the slope at r 94.8 every 15 degrees, 24 dots at r 90.0; grooves every 2 mm (dia) from 96.13 to 162.13'))
    c.append(C(k('jog_feel'), s, 'knob', 'JOG FEEL', 'p11 #18', 234.31, 162.25, dia=12.7, skirt_dia=16.0, h=6.3, shape='round',
               style='knob_pointer', label='JOG FEEL', side_label=['LIGHT', 'HEAVY'], scale={'dots': 11},
               part_no=V('DAA1406', 'pub', SM10), cf=conf(h='drw', th=0.5), notes='top 59.3 mm, pointer ridge 59.8 mm above the desk (rear elevation)'))
    c.append(C(k('cue'), s, 'button', 'CUE', 'p11 #19', 235.8, 296.75, dia=11.6, hole_dia=14.4, h=KEYH, shape='round',
               style='transport metal_bezel', light=ORANGE, cap_text='CUE', notes='rings 11.6 / 14.4 / 17.4 drawn; orange text in the render'))
    c.append(C(k('play'), s, 'button', 'PLAY/PAUSE', 'p12 #20', 227.8, 329.75, dia=25.0, hole_dia=28.2, h=KEYH, shape='round',
               style='round metal_bezel unlit', light=GREEN, cap_color='#151517', icon={'kind': 'play_pause', 'color': GREEN, 'size_mm': 8.0}, rings={'cap': 25.0, 'opening': 28.2, 'bezel': 32.2},
               notes='chrome bezel 32.2 mm, green play/pause icon (render)'))
    if n == 2:
        for o in c:
            o['x'] = round(o['x'] + DX, 2)
            if 'slot' in o and 'x0' in o['slot']: o['slot']['x0'] = round(o['slot']['x0'] + DX, 2); o['slot']['x1'] = round(o['slot']['x1'] + DX, 2)
            if isinstance(o.get('scale'), dict) and 'x0' in o['scale']: o['scale']['x0'] = round(o['scale']['x0'] + DX, 2); o['scale']['x1'] = round(o['scale']['x1'] + DX, 2)
            if 'frame' in o: o['frame']['outer'] = [round(v + DX * (i % 2 == 0), 2) for i, v in enumerate(o['frame']['outer'])]; o['frame']['inner'] = [round(v + DX * (i % 2 == 0), 2) for i, v in enumerate(o['frame']['inner'])]
            if 'leds' in o: o['leds'] = [{**l, 'x': round(l['x'] + DX, 2)} for l in o['leds']]
            o['notes'] = (o.get('notes', '') + '; right deck = left deck moved %.2f mm (checked on tempo, rotary, KEY LOCK, SELECT, BPM start)' % DX).lstrip('; ')
    return c

# ------------------------------------------------------------------ mixer
def mixer():
    s = 'mixer'; c = []
    pad_cols = ['#f16f61', '#f59f60', '#41a2fd', '#f3c764', '#52da7e', '#e395fe', '#31d6e2', '#a091ff']
    for ch in (1, 2):
        m = (lambda x: round(x, 2)) if ch == 1 else (lambda x: round(MX - x, 2))
        k = lambda id: 'mixer.%s_%d' % (id, ch)
        c.append(C(k('input_select'), s, 'switch', 'Input selector, channel %d (USB A / USB B)' % ch, 'p19 #8', m(270.56), 24.75,
                   w=4.6, d=6.2, h=2.5, base_z=UP, rotation_deg=90, position=0, positions=2, frame={'w': 15.0, 'd': 7.6}, shape='slide', style='slide',
                   side_label=['A', 'B'], function='PC/Mac on USB A or USB B', cf=conf(h='drw', th=1.0),
                   notes='lever window 9.6 x 6.2 mm in a 15.0 x 7.6 mm frame; lever top 57.0 mm above the desk (rear elevation)'))
        c.append(C(k('trim'), s, 'knob', 'TRIM, channel %d' % ch, 'p18 #1', m(270.54), 49.24, dia=12.8, skirt_dia=14.3, h=16.2, base_z=UP, shape='round',
                   style='knob_pointer grey', body_color='#8d8e92', label='TRIM', side_label=['MIN', 'MAX'], scale={'dots': 11},
                   part_no=V('DAA1477 (grey, white line)', 'pub', SM10), cf=conf(h='drw', th=0.6),
                   notes='top 70.7 mm (pointer ridge 71.2) above the desk in the rear elevation'))
        c.append(C(k('filter'), s, 'knob', 'FILTER, channel %d' % ch, 'p18 #2', m(270.54), 73.48, dia=12.8, skirt_dia=14.3, h=16.2, base_z=UP, shape='round',
                   style='knob_pointer', label='FILTER', side_label=['LPF', 'HPF'], scale={'arc': True, 'centre_mark': True, 'gap_mm': 2.2},
                   part_no=V('DAA1366 (black, white line)', 'pub', SM10), cf=conf(h='drw', th=0.6),
                   notes='base 14.3, top 12.8 mm; top 70.7 mm (ridge 71.2) above the desk in the front elevation'))
        for nm, yy, lab, sub in (('eq_hi', 24.77, 'HI', 'VOCAL'), ('eq_mid', 49.25, 'MID', 'BASS MELODY'), ('eq_low', 73.75, 'LOW', 'DRUMS')):
            c.append(C(k(nm), s, 'knob', '%s EQ (%s stem level), channel %d' % (lab, sub.title(), ch), 'p19 #9', m(310.06), yy, dia=13.5, skirt_dia=16.0, h=18.4, base_z=UP,
                       shape='round', style='knob_pointer rubber', label=lab, side_label=['MIN', 'MAX'], scale={'dots': 11},
                       part_no=V('DAA1433 (black rubber)', 'pub', SM10), cf=conf(h='drw', th=0.5),
                       notes='skirt 16.0, body 13.5 tapering to 11.3; tallest parts: 72.9 mm, pointer ridge 73.4 mm above the desk = published height; stem name printed beside'))
        bx = [264.01, 278.2, 292.39] if ch == 1 else [m(292.39), m(278.2), m(264.01)]
        for i, xx in enumerate(bx):
            c.append(C(k('fx_select_%d' % (i + 1)), s, 'button', 'FX%d-%d (effect select)' % (ch, i + 1), 'p22 #1', xx, 104.05, w=9.0, d=9.0, h=KEYH, base_z=UP,
                       hole={'w': 11.4, 'd': 11.4}, shape='rounded_rect', style='framed', light=BLUE, cap_color=BLUECAP, cap_text='FX%d\n%d' % (ch, i + 1)))
        c.append(C(k('fx_lever'), s, 'paddle_lever', 'Effect lever, channel %d (LOCK ON / off / ON)' % ch, 'p22 #3', m(323.49), 115.85,
                   w=21.5, d=7.7, h=12.8, base_z=UP, cap={'color': '#d9dadc'}, light=None,
                   housing={'rect': [m(323.49) - 13.1, 102.45, m(323.49) + 13.1, 129.25], 'wells_mm': [[26.2, 22.8], [24.8, 21.4], [23.0, 19.4]]},
                   shape='paddle', style='paddle_lever', function='up: effect locked on; centre: off; down (toward the DJ): momentary on',
                   cf=conf(h='drw', th=1.2), notes='paddle 21.5 x 7.7 mm with a 13.5 x 2.0 mm dark slot (drawing); lever top 67.3 mm above the desk (rear elevation); silver cap in the render'))
        px = (263.75, 278.24) if ch == 1 else (m(278.24), m(263.75))
        c.append(C(k('param_left'), s, 'button', 'PARAMETER 1 < (PARAMETER 2 <), deck %d' % ch, 'p18 #3', px[0], 138.07, w=7.9, d=4.4, h=KEYH,
                   hole={'w': 8.5, 'd': 6.0}, shape='rounded_rect', style='framed', light=RED, cap_color='#2a0a0a', cap_icon='arrow_left'))
        c.append(C(k('param_right'), s, 'button', 'PARAMETER 1 > (PARAMETER 2 >), deck %d' % ch, 'p18 #3', px[1], 138.07, w=7.9, d=4.4, h=KEYH,
                   hole={'w': 8.5, 'd': 6.0}, shape='rounded_rect', style='framed', light=RED, cap_color='#2a0a0a', cap_icon='arrow_right'))
        x0 = 270.0 if ch == 1 else 384.99
        for i, (nm, lab) in enumerate([('hot_cue', 'HOT CUE'), ('roll', 'ROLL'), ('saved_loop', 'SAVED LOOP'), ('sampler', 'SAMPLER')]):
            c.append(C(k('mode_' + nm), s, 'button', '%s pad mode, deck %d' % (lab, ch), 'p18 #4', x0 + i * 27.0, 163.15, w=21.0, d=5.0, h=KEYH,
                       hole={'w': 23.4, 'd': 7.4}, shape='rounded_rect', style='framed', light=BLUE, cap_color=BLUECAP, cap_text=lab))
        for r, yy in enumerate((187.25, 210.45)):
            for i in range(4):
                c.append(C(k('pad%d' % (r * 4 + i + 1)), s, 'performance_pad', 'Performance pad %d, deck %d' % (r * 4 + i + 1, ch), 'p19 #12',
                           x0 + i * 27.0, yy, w=21.0, d=17.2, h=2.0, hole={'w': 23.4, 'd': 19.6}, corner_r=1.0, shape='rounded_rect',
                           style='pad_rgb', light='RGB', photo_color=pad_cols[r * 4 + i], cf=conf(h='drw', th=0.4),
                           notes='lit colour sampled from the maker top render (software sets the colours); top 55.0 mm above the desk (front elevation)'))
        c.append(C(k('channel_fader'), s, 'channel_fader', 'Channel fader %d' % ch, 'p19 #6', m(326.51), 269.15,
                   slot={'x': m(326.51), 'y0': 246.15, 'y1': 292.15, 'w': 3.0}, travel_mm=39,
                   cap={'w': 20.8, 'd': 9.0, 'h': 16.2, 'color': '#d8d9dc', 'finish': 'white / silver', 'shape': 'flat', 'line_color': '#3a3a3a'},
                   scale={'x0': m(339.6) if ch == 2 else 313.39, 'x1': m(313.39) if ch == 2 else 339.6, 'y0': 249.77, 'y1': 288.77, 'ticks': 11, 'lines': True},
                   h=16.2, shape='slot', style='channel_fader', orientation='vertical', function='channel volume',
                   part_no=V('DAC2685 + DAC3540 + DNK6009 (channel fader knob)', 'pub', SM10), cf=conf(h='drw', th=0.5),
                   notes='cap top 69.2 mm above the desk (front elevation); 11 scale lines 3.9 mm apart (39 mm)'))
    c.append(C('mixer.master_level', s, 'knob', 'MASTER LEVEL', 'p19 #10', 368.0, 24.69, dia=13.5, skirt_dia=16.0, h=14.7, base_z=UP, shape='round',
               style='knob_pointer rubber', label='MASTER LEVEL', side_label=['-inf', '+5dB'], scale={'dots': 11},
               part_no=V('DAA1432 (black rubber)', 'pub', SM10), cf=conf(h='drw', th=0.5), notes='top 69.2 mm (ridge 69.7) above the desk in the rear elevation; 0 dB mark at the top'))
    c.append(C('mixer.booth_level', s, 'knob', 'BOOTH LEVEL', 'p19 #11', 368.0, 51.25, dia=13.5, skirt_dia=16.0, h=14.7, base_z=UP, shape='round',
               style='knob_pointer rubber', label='BOOTH LEVEL', side_label=['-inf', '0'], scale={'dots': 11}, part_no=V('DAA1432', 'pub', SM10)))
    c.append(C('mixer.beat_left', s, 'button', 'BEAT < (AUTO BPM)', 'p22 #2', 350.05, 85.75, w=13.0, d=7.4, h=KEYH, base_z=UP, hole={'w': 15.4, 'd': 9.8},
               shape='rounded_rect', style='dark_icon', light=WHITE, cap_icon='arrow_left'))
    c.append(C('mixer.beat_right', s, 'button', 'BEAT > (TAP)', 'p22 #2', 385.95, 85.75, w=13.0, d=7.4, h=KEYH, base_z=UP, hole={'w': 15.4, 'd': 9.8},
               shape='rounded_rect', style='dark_icon', light=WHITE, cap_icon='arrow_right'))
    c.append(C('mixer.level_depth', s, 'knob', 'LEVEL/DEPTH', 'p23 #5', 368.0, 116.25, dia=13.5, skirt_dia=16.0, h=14.7, base_z=UP, shape='round',
               style='knob_pointer rubber', label='LEVEL / DEPTH', side_label=['MIN', 'MAX'], scale={'dots': 11}, part_no=V('DAA1432', 'pub', SM10),
               cf=conf(h='drw', th=0.5), notes='top 69.2 mm above the desk in the front elevation'))
    c.append(C('mixer.shift', s, 'button', 'SHIFT', 'p23 #4', 367.99, 140.35, w=11.4, d=3.4, h=KEYH, base_z=UP, hole={'w': 15.4, 'd': 7.4},
               shape='rounded_rect', style='dark_text', light=WHITE, cap_text='SHIFT'))
    c.append(C('mixer.sampler_volume', s, 'knob', 'SAMPLER VOLUME', 'p18 #5', 270.01, 241.03, dia=11.0, skirt_dia=13.0, h=14.3, shape='round',
               style='knob_pointer', label='SAMPLER VOLUME', side_label=['-inf', '0'], scale={'dots': 11},
               part_no=V('DAA1262 (rotary knob S, black, white line)', 'pub', SM10), cf=conf(h='drw', th=0.6),
               notes='drawn outline 14.85 includes the scale; knob top 67.3 mm above the desk (front elevation)'))
    c.append(C('mixer.level_meter', s, 'led_meter', 'Channel and master level indicators (CH1, MASTER L/R, CH2)', 'p19 #7, #15', 368.0, 269.27,
               w=31.1, d=62.2, window={'rect': [352.45, 238.17, 383.55, 300.37], 'color': '#030304'},
               leds={'count': 9, 'pitch': 5.45, 'y0': 250.26, 'w': 3.06, 'd': 1.1, 'shape': 'rect', 'columns': [357.92, 366.2, 369.85, 378.13],
                     'colors': ['#ff2a2a', '#ff2a2a', '#ff9a1a', '#ff9a1a', '#ff9a1a', '#6cff2a', '#6cff2a', '#6cff2a', '#6cff2a'], 'lit': 9,
                     'scale_db': [12, 9, 6, 3, 0, -3, -6, -15, -24]},
               style='led_meter', orientation='vertical', cf=conf(h='est', th=0.3), notes='LED bars 1.10 x 3.06 mm, 9 rows 5.45 mm apart (drawing); colours as in the render'))
    c.append(C('mixer.cue_1', s, 'button', 'CUE CH1 (headphones cue / STEMS LEVEL)', 'p19 #14', 457.75, 241.05, w=8.0, d=4.4, h=1.8, hole={'w': 10.9, 'd': 7.4},
               shape='rounded_rect', style='framed', light=ORANGE, cap_color='#2a1a08', cap_text='CH 1', cf=conf(pos='drw', size='drw', h='drw', tp=0.5, ts=0.5, th=0.6)))
    c.append(C('mixer.cue_2', s, 'button', 'CUE CH2 (headphones cue / STEMS LEVEL)', 'p19 #14', 472.25, 241.05, w=8.0, d=4.4, h=1.8, hole={'w': 10.9, 'd': 7.4},
               shape='rounded_rect', style='framed', light=ORANGE, cap_color='#2a1a08', cap_text='CH 2', cf=conf(pos='drw', size='drw', h='drw', tp=0.5, ts=0.5, th=0.6)))
    c.append(C('mixer.crossfader', s, 'crossfader', 'Crossfader (magnetic)', 'p20 #16', 367.96, 330.28,
               slot={'y': 330.26, 'x0': 340.4, 'x1': 395.6, 'w': 3.4}, travel_mm=44,
               cap={'w': 11.8, 'd': 20.8, 'h': 15.2, 'color': '#d4d5d8', 'finish': 'silver', 'shape': 'flat', 'line_color': '#3a3a3a'},
               scale={'x0': 346.02, 'x1': 389.97, 'y0': 317.26, 'y1': 343.48, 'ticks': 3, 'lines': True},
               h=15.2, shape='slot', style='crossfader', orientation='horizontal', mechanism='magnetic (maker: MAGVEL FADER)',
               part_no=V('DAC2685 + DAC3437 + DNK6440 (crossfader knob, grey stopper)', 'pub', SM10), cf=conf(h='drw', th=1.0),
               notes='cap top about 68.2 mm above the desk (inner lines of the front elevation, behind the LEVEL/DEPTH knob outline); 44 mm between the outer marks'))
    return c

# ------------------------------------------------------------------ prints on the top
def prints():
    P = []
    def box(id, cx, cy, w, h, text, color='#8e8f93', src=P7, outline=False):
        o = {'id': id, 'kind': 'printed_box', 'rect': [round(cx - w / 2, 2), round(cy - h / 2, 2), round(cx + w / 2, 2), round(cy + h / 2, 2)],
             'color': color, 'text': text, 'text_color': '#141416', 'src': src}
        if outline: o.update({'kind': 'printed_frame', 'title': text, 'color': '#8e8f93'}); o.pop('text_color')
        P.append(o)
    def txt(id, x0, y0, x1, y1, text, color=None, **kw):
        o = {'id': id, 'kind': 'printed_text', 'rect': [round(x0, 2), round(y0, 2), round(x1, 2), round(y1, 2)], 'text': text}
        if color: o['color'] = color
        o.update(kw); P.append(o)
    def line(id, x0, y0, x1, y1, color='#9a9b9f'):
        P.append({'id': id, 'kind': 'printed_line', 'rect': [round(x0, 2), round(y0, 2), round(x1, 2), round(y1, 2)], 'color': color})
    for n, dx in ((1, 0.0), (2, DX)):
        s = 'deck_left' if n == 1 else 'deck_right'
        P.append({'id': s + '.tempo_frame', 'kind': 'recess', 'rect': [20.16 + dx, 15.9, 145.86 + dx, 37.6], 'r': 1.5, 'color': '#0c0c0d', 'note': 'dark recess around the tempo slot (drawing frame, render)'})
        P.append({'id': s + '.tempo_frame_in', 'kind': 'recess', 'rect': [20.91 + dx, 16.65, 145.11 + dx, 36.85], 'r': 1.2, 'color': '#070708'})
        P.append({'id': s + '.rotary_bezel', 'kind': 'recess_ring', 'centre': [222.81 + dx, 26.75], 'r0': 10.3, 'r1': 12.6, 'color': '#3a3b3e'})
        box(s + '.prepare', 222.8 + dx, 41.97, 24.35, 3.0, 'PUSH  PREPARE')
        box(s + '.view', 211.67 + dx, 63.42, 10.95, 3.0, 'VIEW')
        box(s + '.deck_move', 230.62 + dx, 67.9, 17.35, 5.8, 'DECK MOVE')
        box(s + '.reset', 24.5 + dx, 64.08, 10.0, 3.0, 'RESET')
        box(s + '.vinyl', 46.5 + dx, 64.17, 10.0, 3.0, 'VINYL')
        box(s + '.sync_off', 68.5 + dx, 64.17, 10.0, 3.0, 'OFF')
        P.append({'id': s + '.bpm_window', 'kind': 'recess', 'rect': [84.96 + dx, 48.4, 173.66 + dx, 62.1], 'r': 2.5, 'color': '#050506', 'note': 'Auto BPM Transition window'})
        for i, (xx, t) in enumerate(zip([92.82, 100.96, 108.79, 116.85], ['1', '2', '4', '8'])):
            txt(s + '.bpm_%s' % t, xx - 2.0 + dx, 53.5, xx + 2.0 + dx, 57.5, t, color='#ff3b30', text_size=2.6)
        box(s + '.bar', 124.75 + dx, 55.25, 6.4, 2.66, 'BAR', color='#6a6b6f')
        txt(s + '.auto_bpm', 100.0 + dx, 64.5, 160.0 + dx, 68.0, 'AUTO BPM TRANSITION')
        box(s + '.active', 35.99 + dx, 89.97, 33.0, 3.0, 'ACTIVE')
        box(s + '.in', 87.61 + dx, 90.27, 14.0, 3.0, 'IN')
        box(s + '.out', 106.62 + dx, 90.27, 14.0, 3.0, 'OUT')
        P.append({'id': s + '.loop_pair', 'kind': 'recess', 'rect': [79.91 + dx, 77.35, 114.31 + dx, 87.15], 'r': 1.0, 'color': '#0a0a0b', 'note': 'shared frame of 1/2X and 2X'})
        line(s + '.loop_link', 53.5 + dx, 82.25, 78.5 + dx, 82.25)
        box(s + '.wake_up', 152.08 + dx, 90.27, 14.0, 3.0, 'WAKE UP', outline=True)
        box(s + '.reverse', 171.0 + dx, 90.27, 14.0, 3.0, 'REVERSE')
        box(s + '.key_sync', 213.35 + dx, 90.27, 14.0, 3.0, 'KEY SYNC')
        box(s + '.key_reset', 232.28 + dx, 90.27, 14.0, 3.0, 'KEY RESET')
        txt(s + '.key', 216.0 + dx, 72.5, 229.5 + dx, 76.0, 'KEY')
        txt(s + '.stems_separate', 54.5 + dx, 100.5, 78.5 + dx, 103.3, 'STEMS SEPARATE', text_size=1.6)
        line(s + '.stems_link', 54.5 + dx, 103.9, 78.5 + dx, 103.9)
        line(s + '.stems_link_r', 180.5 + dx, 103.9, 204.5 + dx, 103.9)
        for i, xx in enumerate([90.45, 116.35, 142.22, 168.12]):
            txt(s + '.pad%d' % (i + 1), xx - 8 + dx, 110.4, xx + 8 + dx, 113.4, 'PAD %d' % (i + 1), text_size=1.6)
        txt(s + '.stems_solo', 28.5 + dx, 111.0, 48.0 + dx, 114.0, '.. STEMS SOLO', text_size=1.6, align='left')
        box(s + '.saved_loop', 213.36 + dx, 111.87, 14.0, 3.0, 'SAVED LOOP')
        box(s + '.sampler', 232.28 + dx, 111.87, 14.0, 3.0, 'SAMPLER')
        box(s + '.dual', 24.55 + dx, 172.67, 9.2, 3.1, 'DUAL')
        P.append({'id': s + '.jog_ring', 'kind': 'recess_ring', 'centre': [129.31 + dx, 229.25], 'r0': 104.0, 'r1': 108.0, 'color': '#c8c9cc',
                  'note': 'fixed silver ring around the jog (raised 1.5 mm by model/extra.js)'})
        P.append({'id': s + '.jog_skip', 'kind': 'printed_arc', 'centre': [129.31 + dx, 229.25], 'r': 106.0, 'from_deg': -139.5, 'to_deg': -130.5,
                  'color': '#2a2a2c', 'line_mm': 2.6, 'text': 'JOG SKIP', 'note': '"< JOG SKIP >" printed on the silver ring at 10:30 (drawing 15.8 mm long)'})
        P.append({'id': s + '.cue_ring', 'kind': 'recess_ring', 'centre': [235.8 + dx, 296.75], 'r0': 7.2, 'r1': 8.7, 'color': '#2a2b2e'})
    P.append({'id': 'deck_left.power_icon', 'kind': 'printed_icon', 'icon': 'power', 'rect': [115.0, 8.5, 123.0, 13.5], 'color': '#bdbec2', 'note': 'locator for the rear power button (drawing)'})
    # mixer
    for ch, m in ((1, lambda x: round(x, 2)), (2, lambda x: round(MX - x, 2))):
        for i, sub in enumerate(['PITCH PLAY', 'PIANO PLAY', 'STEMS', 'SCRATCH BANK']):
            x0 = 270.0 if ch == 1 else 384.99
            box('mixer.mode_sub_%d_%d' % (ch, i + 1), x0 + i * 27.0, 169.87, 22.4, 3.1, sub)
        txt('mixer.fx_select_%d' % ch, m(278.2) - 12, 95.0, m(278.2) + 12, 98.2, 'FX SELECT')
        lx = m(323.49)
        txt('mixer.lock_on_%d' % ch, lx - 8, 99.0, lx + 8, 102.0, 'LOCK ON')
        txt('mixer.on_%d' % ch, lx - 5, 129.8, lx + 5, 132.8, 'ON')
        P.append({'id': 'mixer.lever_well_%d' % ch, 'kind': 'recess', 'rect': [round(lx - 13.1, 2), 104.45, round(lx + 13.1, 2), 127.25], 'r': 2.0, 'color': '#0b0b0c'})
        gx = 271.0 if ch == 1 else 465.0
        txt('mixer.param1_%d' % ch, gx - 13, 130.5, gx + 13, 133.5, 'PARAMETER 1')
        P.append({'id': 'mixer.param_pair_%d' % ch, 'kind': 'printed_frame', 'rect': [gx - 12.7, 134.25, gx + 12.7, 141.65], 'r': 0.8, 'color': '#d24040'})
        box('mixer.param2_%d' % ch, gx if ch == 1 else 465.01, 144.82, 24.0, 3.0, '<  PARAMETER 2  >')
        for t, yy, sub in (('HI', 24.77, 'VOCAL'), ('MID', 49.25, 'BASS\nMELODY'), ('LOW', 73.75, 'DRUMS')):
            sx = 323.0 if ch == 1 else 413.0
            txt('mixer.eq_%s_%d' % (t.lower(), ch), sx - 4, yy - 3.2, sx + 4, yy - 0.4, t)
            txt('mixer.stem_%s_%d' % (t.lower(), ch), sx - 6, yy - 0.2, sx + 6, yy + 3.4, sub.split('\n'), text_size=1.4)
        sx0, sx1 = (313.39, 339.6) if ch == 1 else (396.4, 422.61)
        P.append({'id': 'mixer.ch%d_scale' % ch, 'kind': 'printed_lines', 'x': [sx0, sx1], 'y': [0, 0], 'y_list': [round(249.77 + 3.9 * i, 2) for i in range(11)], 'color': '#c9cacd', 'line_mm': 0.35})
    box('mixer.auto_bpm', 350.05, 93.87, 14.0, 3.1, 'AUTO BPM')
    box('mixer.tap', 385.95, 93.87, 14.0, 3.1, 'TAP')
    txt('mixer.beat', 359.0, 84.0, 377.0, 87.5, 'BEAT')
    box('mixer.bank_a', MX - 278.2, 111.9, 10.5, 3.0, 'BANK A')
    box('mixer.bank_b', MX - 264.01, 111.9, 10.5, 3.0, 'BANK B')
    txt('mixer.descriptor', 343.0, 62.0, 393.0, 64.8, 'PERFORMANCE DJ CONTROLLER', text_size=1.6)
    txt('mixer.input_a_1', 262.0, 18.4, 279.0, 21.0, 'A  ..  B', text_size=1.5)
    txt('mixer.input_a_2', MX - 279.0, 18.4, MX - 262.0, 21.0, 'A  ..  B', text_size=1.5)
    txt('mixer.cue_head', 455.0, 233.5, 475.0, 236.8, 'CUE')
    box('mixer.stems_level', 464.99, 248.67, 25.38, 3.3, 'STEMS LEVEL')
    P.append({'id': 'mixer.xf_lines', 'kind': 'printed_lines', 'x': [346.02, 367.99, 389.97], 'y': [317.26, 343.48], 'color': '#c9cacd', 'line_mm': 0.35})
    P.append({'id': 'mixer.meter_window', 'kind': 'recess', 'rect': [352.45, 238.17, 383.55, 300.37], 'r': 0.8, 'color': '#030304'})
    txt('mixer.meter_head', 353.0, 239.6, 383.0, 242.6, 'CH1  MASTER  CH2', text_size=1.5)
    txt('mixer.meter_clip', 362.0, 243.4, 374.0, 246.4, 'CLIP', color='#ff3030', text_size=1.5)
    for i, db in enumerate([12, 9, 6, 3, 0, -3, -6, -15, -24]):
        yy = 250.26 + i * 5.45
        txt('mixer.meter_db_l%d' % i, 360.2, yy - 1.3, 363.9, yy + 1.3, str(db), text_size=1.4)
        txt('mixer.meter_db_r%d' % i, 372.1, yy - 1.3, 375.8, yy + 1.3, str(db), text_size=1.4)
    txt('mixer.meter_db_foot', 353.0, 296.0, 383.0, 299.0, 'dB           dB', text_size=1.3)
    # brand marks (never drawn)
    for id, r, note in (('deck_left.software_logo', [21.13, 332.7, 56.13, 341.03], 'software partner wordmark, lower left of the left deck (drawing 35.0 x 8.33)'),
                        ('deck_right.software_logo', [495.0, 335.0, 548.0, 346.0], 'second software partner wordmark, lower left of the right deck (render)'),
                        ('deck_right.partner_badge', [634.5, 12.5, 653.8, 38.5], 'software partner wordmark and round feature badge (13.05 mm) with its name line, between the right tempo slider and rotary selector'),
                        ('mixer.maker_logo', [343.0, 226.5, 393.0, 232.5], 'maker wordmark above the level meter'),
                        ('mixer.model_name', [345.0, 65.0, 391.0, 71.5], 'model name under the descriptor line'),
                        ('mixer.fader_logo', [345.0, 308.5, 391.0, 313.5], 'crossfader trade name above the crossfader')):
        P.append({'id': id, 'kind': 'brand_mark', 'rect': r, 'note': note + '; leave blank'})
    return P

controls = deck(1) + deck(2) + mixer()
top_prints = prints()

# ------------------------------------------------------------------ faces
def F(id, type, name, ref, x, z, src=P37, cf=None, **kw):
    o = {'id': id, 'name': name, 'type': type, 'manual_ref': ref, 'x': round(x, 2), 'z': round(z, 2)}
    o.update(kw); o['conf'] = cf or {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.4, 'size': 0.4}}; o['src'] = src
    return o

KN = {'pos': 'drw', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 0.4, 'size': 0.4, 'h': 0.6}}
front = []
front.append(F('front.mic_switch', 'switch', 'MIC OFF / ON / TALKOVER switch', 'p24 #1', 53.0, 23.0, w=4.86, hgt=5.2, protrude=3.0, shape='slide', style='slide',
               frame={'w': 17.0, 'hgt': 7.8}, legend='OFF  ON  TALKOVER', positions=3, surface='front', notes='slot 17.0 x 7.8 in a 22.0 x 12.8 mm frame'))
front.append(F('front.mic_indicator', 'button', 'MIC indicator', 'p24 #2', 66.01, 35.0, dia=3.13, protrude=0.3, style='unlit', surface='front'))
for id, nm, x, col, lab, sl in (('mic1_level', 'MIC LEVEL 1', 93.01, 'grey', '1', ['-inf', '0']), ('mic2_level', 'MIC LEVEL 2', 119.0, 'grey', '2', ['-inf', '0']),
                                ('mic_eq_low', 'MIC EQ LOW', 145.01, 'black', 'LOW', ['-12', '+12']), ('mic_eq_hi', 'MIC EQ HI', 171.0, 'black', 'HI', ['-12', '+12']),
                                ('xf_curve', 'Crossfader CURVE', 288.0, 'black', 'CURVE', ['', '']), ('hp_level', 'Headphones LEVEL', 501.01, 'black', 'LEVEL', ['-inf', '0']),
                                ('hp_mix', 'Headphones MIX', 527.0, 'black', 'MIX', ['CUE', 'MASTER']), ('aux_level', 'AUX LEVEL', 594.7, 'black', 'LEVEL', ['-inf', '0'])):
    ref = 'p25 #3' if 'level' in id and 'mic' in id else 'p25 #4' if 'eq' in id else 'p25 #2' if 'curve' in id else 'p26' if 'hp' in id else 'p27 #2'
    front.append(F('front.' + id, 'knob', nm, ref, x, 23.28, dia=11.3, skirt_dia=13.16, protrude=10.73,
                   style='knob_pointer metal grey' if col == 'grey' else 'knob_pointer', body_color='#8d8e92' if col == 'grey' else None, marking={'label': lab, 'range': sl},
                   scale={'dots': 11}, surface='front', cf=KN,
                   part_no=V('DAA1468 (grey)' if col == 'grey' else 'DAA1467 (black)', 'pub', SM10),
                   notes='outline 13.16 mm, top face 4.86 mm with pointer (front elevation); stands 10.73 mm proud (front knobs reach y = 372.73 in the top drawing); %s in the maker front render' % col))
front.append(F('front.xf_reverse', 'switch', 'Crossfader REVERSE switch', 'p25 #1', 262.0, 23.0, w=5.46, hgt=8.8, protrude=2.5, shape='slide', style='slide', position=0,
               frame={'w': 7.6, 'hgt': 14.6}, legend='REVERSE / OFF', positions=2, orientation='vertical', surface='front', notes='lever drawn in the lower (OFF) position'))
front.append(F('front.phones_6_35', 'socket', 'PHONES 1/4" (6.35 mm) stereo', 'p26 #1', 449.0, 23.0, dia=10.91, style='jack_6_35 gold', surface='front', notes='gold ring in the maker front render'))
front.append(F('front.phones_3_5', 'socket', 'PHONES 3.5 mm stereo', 'p26 #1', 474.0, 23.0, dia=7.16, style='jack_3_5', surface='front'))
front.append(F('front.aux_switch', 'switch', 'AUX OFF / LINE / PORTABLE switch', 'p27 #1', 565.7, 23.0, w=4.87, hgt=5.2, protrude=3.0, shape='slide', style='slide',
               frame={'w': 17.0, 'hgt': 7.8}, legend='OFF  LINE  PORTABLE', positions=3, surface='front', notes='slot 17.0 x 7.8 in a 22.0 x 12.8 mm frame'))
front = [{k: v for k, v in o.items() if v is not None} for o in front]
front_prints = []
def ftxt(x, z, t, size=2.0): front_prints.append({'kind': 'printed_text', 'x': x, 'z': z, 'text': t, 'size': size})
def fline(x0, x1, z): front_prints.append({'kind': 'printed_line', 'rect_xz': [x0, z - 0.35, x1, z + 0.35]})
for x, z, t in ((105.9, 41.35, 'MIC'), (275.8, 41.35, 'CROSSFADER'), (493.0, 41.35, 'HEADPHONES'), (578.2, 41.35, 'AUX')):
    ftxt(x, z, t, 2.6)
for x0, x1 in ((41.34, 99.68), (112.14, 180.49), (252.51, 259.2), (292.48, 299.16), (443.39, 476.29), (509.79, 542.68), (551.04, 571.4), (585.0, 605.37)):
    fline(x0, x1, 41.35)
for x, t in ((93.01, '1'), (106.0, 'LEVEL'), (119.0, '2'), (145.01, 'LOW'), (158.0, 'EQ'), (171.0, 'HI'), (262.0, 'REVERSE'), (288.0, 'CURVE'),
             (501.01, 'LEVEL'), (527.0, 'MIX'), (594.7, 'LEVEL')):
    ftxt(x, 34.2, t, 2.0)
for x, z, t in ((45.5, 31.4, 'OFF'), (51.5, 31.4, 'ON'), (59.3, 31.4, 'OVER'), (59.3, 33.4, 'TALK'), (565.7 - 7.5, 31.4, 'OFF'), (565.7, 31.4, 'LINE'), (565.7 + 8.5, 31.4, 'PORTABLE')):
    ftxt(x, z, t, 1.5)
ftxt(262.0, 13.4, 'OFF', 1.8)
fline(99.6, 112.4, 23.0); fline(151.6, 164.4, 23.0); fline(456.7, 467.9, 23.0)  # links between paired knobs / jacks
for x, (a, b) in ((93.01, ('-inf', '0')), (119.0, ('-inf', '0')), (145.01, ('-12', '+12')), (171.0, ('-12', '+12')), (501.01, ('-inf', '0')), (527.0, ('CUE', 'MASTER')), (594.7, ('-inf', '0'))):
    ftxt(x - 6.5, 13.4, a, 1.6); ftxt(x + 6.5, 13.4, b, 1.6)
for id, (x, z, w, h) in (('mic_switch', (53.0, 23.0, 22.0, 12.8)), ('aux_switch', (565.7, 23.0, 22.0, 12.8)), ('xf_rev', (262.0, 23.0, 7.6, 14.6))):
    front_prints.append({'kind': 'printed_frame', 'rect_xz': [x - w / 2, z - h / 2, x + w / 2, z + h / 2], 'r': 1.2, 'color': '#3a3b3e'})

rear = []
def R(id, type, name, ref, xrv, z, **kw):
    o = F(id, type, name, ref, MX - xrv, z, **kw); o['x_rear_view'] = round(xrv, 2); o['surface'] = 'rear'
    return o
rear.append(R('rear.kensington', 'socket', 'Kensington security slot', 'p27 #1', 33.0, 25.0, w=3.1, hgt=7.4, style='kensington'))
rear.append(R('rear.master1_r', 'socket', 'MASTER 1 R (XLR balanced out)', 'p27 #2', 65.5, 25.8, dia=22.0, style='xlr_male', marking='R', notes='22.0 mm square flange, 16.26 mm shell (drawing)'))
rear.append(R('rear.master1_l', 'socket', 'MASTER 1 L (XLR balanced out)', 'p27 #2', 91.5, 25.8, dia=22.0, style='xlr_male', marking='L'))
rear.append(R('rear.master2_r', 'socket', 'MASTER 2 R (RCA)', 'p28 #3', 125.5, 19.82, dia=8.29, style='rca_red', marking='R'))
rear.append(R('rear.master2_l', 'socket', 'MASTER 2 L (RCA)', 'p28 #3', 139.5, 19.86, dia=8.29, style='rca_white', marking='L'))
rear.append(R('rear.booth_r', 'socket', 'BOOTH R (1/4" TRS balanced)', 'p28 #4', 163.51, 19.8, dia=13.22, style='jack_6_35 hex', marking='R'))
rear.append(R('rear.booth_l', 'socket', 'BOOTH L (1/4" TRS balanced)', 'p28 #4', 184.0, 19.8, dia=13.22, style='jack_6_35 hex', marking='L'))
rear.append(R('rear.usb_b', 'socket', 'USB B (USB-C, PC/Mac 2)', 'p28 #5', 269.2, 14.88, w=9.3, hgt=3.3, style='usb_c', marking='B'))
rear.append(R('rear.usb_a', 'socket', 'USB A (USB-C, PC/Mac 1)', 'p28 #5', 292.0, 14.88, w=9.3, hgt=3.3, style='usb_c', marking='A',
              notes='both computer ports are USB Type-C (maker: USB Type-C x 3, PC/Mac x 2 and power x 1)'))
rear.append(R('rear.aux_r', 'socket', 'AUX R (RCA)', 'p28 #6', 441.0, 19.82, dia=8.29, style='rca_red', marking='R'))
rear.append(R('rear.aux_l', 'socket', 'AUX L (RCA)', 'p28 #6', 455.0, 19.86, dia=8.29, style='rca_white', marking='L'))
rear.append(R('rear.mic2', 'socket', 'MIC 2 (1/4" TRS, balanced)', 'p28 #7', 506.0, 19.8, dia=13.22, style='jack_6_35 hex', marking='BALANCED'))
rear.append(R('rear.mic2_att', 'knob', 'MIC 2 ATT.', 'p28 #8', 523.0, 19.8, dia=8.0, protrude=5.0, style='knob_pointer', marking='ATT.', cf=KN,
              notes='knob 8.0 mm in a 12.7 x 10.0 mm guard (drawing); protrusion estimated'))
rear.append(R('rear.mic1', 'socket', 'MIC 1 (XLR / 1/4" TRS combo, balanced)', 'p28 #9', 552.99, 28.3, dia=23.4, style='combo', marking='BALANCED'))
rear.append(R('rear.mic1_att', 'knob', 'MIC 1 ATT.', 'p28 #8', 583.0, 19.8, dia=8.0, protrude=5.0, style='knob_pointer', marking='ATT.', cf=KN))
rear.append(R('rear.power', 'button', 'Power button (on / off)', 'p28 #10', 623.0, 18.8, w=16.2, d=12.0, protrude=2.0, frame={'w': 21.0, 'hgt': 14.6}, style='rubber',
              notes='16.2 x 12.0 mm push button between 2.0 mm posts (drawing)'))
rear.append(R('rear.dc_in', 'socket', 'DC IN (USB-C, power)', 'p28 #11', 648.0, 14.88, w=9.3, hgt=3.3, style='usb_c', marking='plug icon',
              notes='USB Type-C power input with a plug icon; 5 V 3 A from the supplied USB PD adapter'))
rear_prints = []
for xrv, z, t, sz in ((76.4, 45.69, 'MASTER 1', 2.4), (132.5, 45.69, 'MASTER 2', 2.4), (173.75, 45.69, 'BOOTH', 2.4), (281.0, 45.65, 'USB', 2.4), (448.0, 45.7, 'AUX', 2.4),
                      (513.7, 45.69, 'MIC 2', 2.4), (564.0, 45.63, 'MIC 1', 2.4), (65.5, 37.0, 'R', 1.8), (91.5, 37.0, 'L', 1.8), (125.5, 30.0, 'R', 1.8), (139.5, 30.0, 'L', 1.8),
                      (163.5, 30.0, 'R', 1.8), (184.0, 30.0, 'L', 1.8), (173.75, 36.6, 'BALANCED', 1.6), (269.2, 30.87, 'B', 2.0), (292.0, 30.87, 'A', 2.0),
                      (441.0, 30.5, 'R', 1.8), (455.0, 30.5, 'L', 1.8), (506.0, 30.5, 'BALANCED', 1.6), (523.0, 30.5, 'ATT.', 1.8), (583.0, 30.5, 'ATT.', 1.8),
                      (553.0, 12.5, 'BALANCED', 1.6), (48.26, 9.5, '1 GND  2 HOT  3 COLD', 1.3)):
    rear_prints.append({'kind': 'printed_text', 'x': round(MX - xrv, 2), 'x_rear_view': xrv, 'z': z, 'text': t, 'size': sz})
for xrv in (517.0, 577.0):
    rear_prints.append({'kind': 'printed_text', 'x': round(MX - xrv, 2), 'x_rear_view': xrv, 'z': 13.2, 'text': '-inf', 'size': 1.4})
    rear_prints.append({'kind': 'printed_text', 'x': round(MX - xrv - 12, 2), 'x_rear_view': xrv + 12, 'z': 13.2, 'text': '0', 'size': 1.4})
for x0, x1 in ((47.64, 64.07), (88.75, 104.17), (157.62, 164.14), (183.36, 189.88), (261.05, 270.89), (290.21, 300.05), (433.9, 441.19), (454.81, 462.1),
               (498.74, 505.71), (521.71, 528.66), (540.47, 556.31), (571.6, 588.66)):
    rear_prints.append({'kind': 'printed_line', 'rect_xz_rear_view': [x0, 45.33, x1, 46.03]})
rear_prints.append({'kind': 'printed_icon', 'icon': 'power', 'x': round(MX - 623.47, 2), 'x_rear_view': 623.47, 'z': 32.49, 'size': 3.5})
rear_prints.append({'kind': 'printed_icon', 'icon': 'lock', 'x': round(MX - 33.0, 2), 'x_rear_view': 33.0, 'z': 43.5, 'size': 3.5})
rear_prints.append({'kind': 'printed_frame', 'rect_xz_rear_view': [612.5, 11.5, 633.5, 26.1], 'r': 1.0, 'color': '#3a3b3e'})
for r, note in (([655.0, 28.0, 706.7, 34.5], 'maker wordmark'), ([670.2, 18.1, 695.5, 24.2], 'software partner wordmark')):
    rear_prints.append({'kind': 'brand_mark', 'rect_xz_rear_view': r, 'note': note + ' on the rear right (seen from behind); leave blank'})

# ------------------------------------------------------------------ dossier
pub = lambda v, note=None: V(v, 'pub', PSPEC, note)
dossier = {
    'schema_version': '1.1', 'id': 'ddj-rev5', 'generated': datetime.date.today().isoformat(),
    'identity': {
        'brand': 'Pioneer DJ', 'model': 'DDJ-REV5', 'maker': 'AlphaTheta Corporation (Pioneer DJ brand), Yokohama, Japan',
        'category': 'controller', 'decks': 2, 'mixer_channels': 2,
        'year_released': V(2023, 'pub', NEWS, 'maker news item, 7 August 2023'),
        'item_no': None,
        'naming': 'Show as "in the style of a battle-style 2-channel DJ controller"; never as the maker\'s or as affiliated.',
        'variants': [{'model': None, 'note': 'no colour or limited variants known (only black found on the maker and retailer pages); unknown', 'c': 'est', 'src': SPEC}],
        'sibling': 'DDJ-REV7 (same battle layout, motorised platters) and DDJ-REV1',
        'layout': 'battle style: mixer in the centre, tempo sliders turned horizontal and moved to the rear of each deck; pads in the mixer',
        'manual_revisions': ['DRI1872A', 'DRI1872B (used)'],
    },
    'coordinate_system': {
        'units': 'mm', 'top': 'origin at the rear-left corner of the body outline seen from above, DJ at the bottom; x right, y toward the DJ',
        'front_panel': 'the face toward the DJ: x as on top (from the left end), z up from the desk',
        'rear_panel': 'x as on top; x_rear_view = 736 - x is measured from the left as seen from behind; z up from the desk',
        'left_panel': 'the left end face: y as on top, z up from the desk', 'right_panel': 'the right end face: y as on top, z up from the desk',
        'heights': 'h is height above the top face (z 53.0) or, with base_z, above the raised mixer plate (z 54.5)',
        'note': 'Body outline 736.0 x 362.0 mm (published width = body). The top face is a 720 x 352 mm plate inset 8 mm at the ends and 5 mm front and rear with chamfers down to the walls. The published depth 377.2 mm includes the front knobs (10.73 mm) and the rear terminals (4.6 mm).',
    },
    'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party', 'drw': 'measured on the maker\'s to-scale vector drawings in the manual (DRI1872B p.7 top, p.37 front and rear; scaled so the body width is the published 736 mm)',
                        'photo': 'measured on a maker render or photo scaled by a published size', 'est': 'estimate', 'mem': 'model memory, not checked'},
    'body': {
        'published': {'width_mm': pub(736.0), 'depth_mm': pub(377.2), 'height_mm': pub(73.4), 'weight_kg': pub(6.2, '13.7 lbs'),
                      'also': [V('736 x 377.2 x 73.4 mm, 6.2 kg', 'pub', SPEC), V('736 x 377.2 x 73.4 mm, 6.2 kg', 'pub', SM3)],
                      'conflicts': ['Jog size: "Jog Wheel (Maximum Dimensions): 206 mm" (Long & McQuade page) vs 204.98 mm turning jog in the drawing; the fixed silver ring around it is 216 mm. The manual gives no jog diameter.',
                                    'MIC EQ LOW: manual p.25 says "-12 dB to +12 dB (100 kHz)"; the spec page and the HI band (10 kHz) make 100 Hz the evident value (typo in the manual).',
                                    'Weight: 6.2 kg / 13.7 lb (maker); retailer shipping weights are larger and were not used.',
                                    'Tempo knob: reads chrome in the Serato top render (raw/diagrams/serato_ddj-rev5_top-down-flat-xl.jpg) vs black with a white line in the service manual (DNK6629), the maker top CGI and the bonedo photos; black used.',
                                    'Fader-section (lower mixer) plate: near black in the maker CGI vs mid-grey metal in the bonedo photos (01, 04, 09); the model follows the real unit.']},
        'measured': {
            'body_width_mm': V(736.0, 'drw', P7, 'outline 374.192 pt; scale 1.966905 mm/pt from the published width'),
            'body_depth_mm': V(362.0, 'drw', P7, 'outline 184.04 pt x 1.966905'),
            'top_face_mm': V([720.0, 352.0], 'drw', P7, 'plate outline inset 8.0 mm at the ends and 5.0 mm front and rear'),
            'overall_depth_mm': V(377.3, 'drw', P7, 'front knobs (y 372.73) to rear terminals (y -4.6); published 377.2 (+0.03 %)'),
            'top_face_above_desk_mm': V(53.0, 'drw', P37, 'deck plates and the mixer lower plate; front and rear elevations'),
            'mixer_upper_plate_above_desk_mm': V(54.5, 'drw', P37, 'the mixer upper plate (with the tongue round SHIFT) stands 1.5 mm higher'),
            'overall_height_mm': V(73.4, 'drw', P37, 'EQ knob pointer ridge; front 37.882 pt x 1.93757 = 73.40, rear likewise; = published'),
            'feet_height_mm': V(2.0, 'drw', P37),
            'tallest_part_above_top_mm': V(20.4, 'drw', P37, 'EQ knobs: 18.4 above the raised mixer plate, 20.4 above the deck plates'),
            'jog_top_above_plate_mm': V(19.1, 'drw', P37),
            'end_profile_uz': {'points': [[16.2, 2.0], [11.83, 3.59], [0.0, 10.19], [0.0, 49.67], [0.3, 50.13], [7.0, 52.8], [8.0, 53.0]], 'c': 'drw', 'src': P37,
                               'note': 'end wall seen from the front (u = inset from the end): bottom chamfer 11.8 mm in at z 3.6 and 16.2 mm at z 2.0; vertical 10.2-49.7; top chamfer to the 8 mm inset plate edge'},
            'front_profile_yz': {'points': [[1.0, 2.0], [0.0, 3.0], [0.0, 49.69], [4.0, 52.6], [5.0, 53.0]], 'c': 'est', 'src': FRONTR,
                                 'note': 'front and rear walls: top chamfer from z 49.69 to the plate edge 5 mm in (edge-break line at y 4.0 / 358.0 on the drawing); lower edge nearly vertical in the maker front render; no side view to measure'},
            'plan_corner_chamfer_mm': V([19.0, 17.0], 'drw', P7, 'outer body corners cut at about 45 degrees, 19 mm along x and 17 mm along y including the arcs'),
            'top_face_corner_chamfer_mm': V(10.5, 'drw', P7),
            'scale_checks': ['Drawing p.7 scaled to 736.0 mm wide gives a 362.0 mm deep body, a 720.0 x 352.0 mm top face and 377.3 mm overall depth (published 377.2).',
                             'Front elevation p.37 scaled to 736.0 mm gives 73.40 mm height (published 73.4); rear elevation likewise 73.40 mm.',
                             'Right deck = left deck + 477.11 mm on 5 controls (RANGE +477.05); mixer channel 2 = 736 - x of channel 1.',
                             'Control centres land on 0.01 mm CAD values (83.00, 26.75, 129.31, 229.25 ...), so the drawing is CAD output.',
                             'Maker top render (3300 x 1836 px) is orthographic: body 2999 x 1535 px = 736 x 376.6 mm at 4.0761 px/mm (the render includes the rear terminals and front knobs).']},
        'silhouette_top': {'shape': 'rectangle with chamfered corners', 'corner_radius_mm': V(2.0, 'est', P7, 'engine face planes only; the corner chamfers are drawn by model/extra.js'),
                           'outline_mm': [[19.0, 0], [717.0, 0], [736.0, 17.0], [736.0, 345.0], [717.0, 362.0], [19.0, 362.0], [0, 345.0], [0, 17.0]],
                           'extras': 'front knobs stand 10.73 mm proud of the front face; rear terminals 4.6 mm behind the rear face; end walls have a 3 mm hand-grip recess from y 115 to y 247'},
        'modules': [
            {'id': 'deck_left_upper', 'rect': [9.0, 6.0, 249.0, 115.85], 'color': '#262628', 'note': 'brushed dark metal plate (render)'},
            {'id': 'deck_left_lower', 'rect': [9.0, 116.85, 249.0, 356.0], 'color': '#121213', 'note': 'matte black plate around the jog'},
            {'id': 'mixer_upper', 'rect': [250.0, 6.0, 486.0, 115.85], 'color': '#1f1f21', 'note': 'brushed; raised 1.5 mm; its lower edge steps down to y 148.55 between x 291 and 445 around SHIFT (mixer_upper_outline)'},
            {'id': 'mixer_lower', 'rect': [250.0, 116.85, 486.0, 356.0], 'color': '#2a2b2f', 'note': 'metal fader panel (maker: "protected by a tough metal panel"); mid-grey metal in the real photos (bonedo_01, _04, _09: about twice as bright as the deck plates), near black in the maker CGI; we follow the real unit'},
            {'id': 'deck_right_upper', 'rect': [487.0, 6.0, 727.0, 115.85], 'color': '#262628'},
            {'id': 'deck_right_lower', 'rect': [487.0, 116.85, 727.0, 356.0], 'color': '#121213'}],
        'mixer_upper_outline': {'c': 'drw', 'src': P7, 'points': [[250.0, 6.0], [250.0, 115.85], [291.04, 115.85], [292.85, 117.1], [322.1, 147.93], [323.56, 148.55],
                                                                    [412.44, 148.55], [413.89, 147.93], [443.14, 117.1], [444.95, 115.85], [486.0, 115.85], [486.0, 6.0]]},
        'seams': [{'x': 249.5, 'y0': 6.0, 'y1': 356.0, 'width_mm': 1.0, 'c': 'drw'}, {'x': 486.5, 'y0': 6.0, 'y1': 356.0, 'width_mm': 1.0, 'c': 'drw'},
                  {'y': 116.35, 'x0': 9.0, 'x1': 249.0, 'width_mm': 1.0, 'c': 'drw'}, {'y': 116.35, 'x0': 487.0, 'x1': 727.0, 'width_mm': 1.0, 'c': 'drw'},
                  {'note': 'mixer upper/lower seam follows mixer_upper_outline (drawn by model/extra.js)', 'c': 'drw'}],
        'end_caps': None,
        'feet': {'count': 4, 'shape': 'rectangular rubber strips', 'size_mm': V([40.0, 16.0], 'est', P37, 'length 40 mm along x from the rear elevation (37 mm in the front view); width unknown'),
                 'height_mm': V(2.0, 'drw', P37), 'centres_mm': [{'x': 58.0, 'y': 30.0}, {'x': 678.0, 'y': 30.0}, {'x': 58.0, 'y': 332.0}, {'x': 678.0, 'y': 332.0}],
                 'centre_pad': {'x0': 348.0, 'x1': 386.5, 'z0': 0.5, 'z1': 2.0, 'c': 'drw', 'note': 'a pad under the middle that stops 0.5 mm above the desk'},
                 'conf': {'pos': 'est', 'tol_mm': {'pos': 15.0}}, 'src': P37, 'note': 'x from the elevations; y positions are a guess (no underside photo found)'},
        'underside': None,
        'side_insets': [{'face': 'left', 'y0': 115.0, 'y1': 247.0, 'z0': 10.2, 'z1': 47.0, 'depth_mm': 3.0, 'r_top': 2.0, 'c': 'drw', 'src': P7,
                         'holds': [], 'note': 'hand-grip recess: y and depth from the 3.0 mm step in the top drawing; height from the maker angle render (est)'},
                        {'face': 'right', 'y0': 115.0, 'y1': 247.0, 'z0': 10.2, 'z1': 47.0, 'depth_mm': 3.0, 'r_top': 2.0, 'c': 'drw', 'src': P7, 'holds': []}],
        'top_plate_finish': 'brushed dark metal upper plates (decks and mixer top), matte black lower deck plates, dark metal fader panel; white and grey legends; grey print boxes with dark text',
        'engine': {'body_color': '#1b1b1c', 'face_color': '#1e1e20', 'top_color': '#1f1f21', 'legend_color': '#e4e5e8', 'legend_dim_color': '#a8a9ad',
                   'top_roughness': 0.6, 'top_metalness': 0.15, 'body_roughness': 0.85},
    },
    'materials': [
        {'part': 'housing', 'material': V('plastic shell with metal top plates', 'est', None, '6.2 kg; not stated'), 'finish': 'matte black, fine texture (render)', 'color': '#1b1b1c'},
        {'part': 'upper top plates', 'material': V('brushed metal look', 'photo', TOPR), 'finish': 'dark brushed, horizontal grain', 'color': '#262628'},
        {'part': 'fader section panel', 'material': V('metal panel', 'pub', NEWS, '"the fader section is protected by a tough metal panel"'), 'finish': 'mid-grey metal, lighter than the black upper plates (real photos bonedo_01/_04/_09); the maker CGI shows it near black', 'color': '#2a2b2f'},
        {'part': 'jog wheel', 'material': V('plastic with a vinyl-record texture on the top', 'pub', NEWS, '"The texture of the top panel on each jog wheel feels like a vinyl record"'),
         'finish': 'gloss black grooved top, dark grey sloped rim with 24 oval dimples, fixed silver outer ring', 'color': '#111112'},
        {'part': 'knobs', 'material': V('plastic; EQ and level knobs rubber', 'pub', SM10), 'finish': 'black with white pointer; TRIM and MIC LEVEL grey', 'color': '#161618'},
        {'part': 'fader caps', 'material': V('plastic', 'est'), 'finish': 'white / silver channel caps, silver crossfader cap (render, SM p.10)', 'color': '#d8d9dc'},
        {'part': 'pads', 'material': V('rubber, RGB lit', 'pub', SPEC), 'finish': 'translucent', 'color': 'RGB'},
        {'part': 'keys', 'material': V('rubber or plastic caps with lit legends', 'photo', TOPR), 'finish': 'dark caps, lit legends; blue framed keys for stems and pad modes', 'color': '#141416'},
    ],
    'specs': {
        'software': [V('Serato DJ Pro (unlocked)', 'pub', SPEC), V('rekordbox (unlocked)', 'pub', SPEC)],
        'decks': 2, 'channels': 2,
        'jog': {'diameter_mm': [V(204.98, 'drw', P7, 'turning part'), V(206, 'pub', LM, 'maker spec on the retailer page: "Jog Wheel (Maximum Dimensions): 206 mm"')],
                'on_jog_display': V('display with playhead position in each jog', 'pub', NEWS), 'jog_feel': V('adjustable weight (JOG FEEL knob)', 'pub', NEWS)},
        'pads': V('16 RGB performance pads, 8 per deck', 'pub', SPEC),
        'faders': {'channel_scale_mm': V(39, 'drw', P7, 'printed scale 11 lines, 3.9 mm apart; travel not published'), 'crossfader': V('MAGVEL FADER (magnetic)', 'pub', NEWS),
                   'crossfader_scale_mm': V(43.95, 'drw', P7), 'tempo_scale_mm': V(100.5, 'drw', P7, 'printed scale; slot 106.4 mm')},
        'fx': V('6 FX SELECT buttons, BEAT < >, 2 effect levers, LEVEL/DEPTH', 'pub', MAN + '#page=22'),
        'stems': V('dedicated STEMS keys: STEMS, VOCAL, MELODY, BASS, DRUMS per deck', 'pub', NEWS),
        'audio': {'sample_rate': pub('48 kHz'), 'bit_depth': pub('24 bit'), 'frequency_response': pub('20 Hz - 20 kHz'),
                  'snr_db': pub('USB 110, AUX LINE 95, AUX PORTABLE 89, MIC 81'), 'thd': pub('USB 0.003 %'),
                  'inputs': pub('AUX -12 dBu (LINE) / -24 dBu (PORTABLE), 47 kohm; MIC -57 dBu, 3 kohm'),
                  'outputs': pub('MASTER 1 +6 dBu (rated +24) 450 ohm; MASTER 2 +2 dBu (+20) 820 ohm; BOOTH +6 dBu (+24) 900 ohm; PHONES +8 dBu, 32 ohm'),
                  'mic_eq': pub('HI +-12 dB (10 kHz), LOW +-12 dB (100 Hz)')},
        'power': {'spec': pub('DC 5 V 3.0 A over USB-C; 0.3 W when off'), 'adapter': V('USB PD adapter FSP045-A2CR3, 5/9/12/15/20 V', 'pub', SM15)},
        'usb': V('USB Type-C x 3 (PC/Mac x 2, power x 1)', 'pub', NEWS),
    },
    'io': [{'panel': c.get('surface'), 'id': c['id'], 'type': c['style'] if c['type'] in ('socket', 'terminal') else c['type'], 'role': c['name'], 'count': 1}
           for c in front + rear if c['type'] in ('socket', 'terminal', 'switch')],
    'top_panel': {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': top_prints,
                  'wells': [{'rect': [310.39, 104.45, 336.59, 127.25], 'r': 2.0, 'note': 'effect lever housing ch1 (26.2 x 22.8)'},
                            {'rect': [399.41, 104.45, 425.61, 127.25], 'r': 2.0, 'note': 'effect lever housing ch2'}],
                  'print_source': 'legends from the drawing\'s print boxes and the maker top render text, redrawn as our own type; brand_mark zones left blank'},
    'left_panel': {'size_mm': [D, TOP], 'controls': [], 'prints': [], 'note': 'plain end wall with a hand-grip recess (body.side_insets)'},
    'right_panel': {'size_mm': [D, TOP], 'controls': [], 'prints': [], 'note': 'plain end wall with a hand-grip recess (body.side_insets)'},
    'front_panel': {'size_mm': [W, TOP], 'controls': front, 'prints': front_prints},
    'rear_panel': {'size_mm': [W, TOP], 'controls': rear, 'prints': rear_prints},
    'internals': {
        'known': ['Exploded view of the exterior (service manual DRT2007 p.16): knob parts A-L as listed in the controls (DAA1262 SAMPLER VOLUME, DAA1406 JOG FEEL, DNK6629 tempo knob, DAA1246 rotary, DAA1477 TRIM, DAA1366 FILTER, DAA1433 EQ, DAA1432 MASTER/BOOTH/LEVEL, DAA1468 and DAA1467 front knobs, DAC2685/DAC3540/DNK6009 channel fader knobs, DAC2685/DAC3437/DNK6440 crossfader knob).',
                  'Knob removal and disassembly steps on SM p.10-11.',
                  'Packing (SM p.15): AC adapter, power cord, USB-C cable, Quick Start Guide DRH1756, addendum DRH1758, leaflet DRH1781, Pitch \'n Time voucher, plate DRM1434.',
                  'Power: USB PD adapter FSP045-A2CR3; unit takes DC 5 V 3.0 A on its USB-C DC IN.'],
        'not_known': ['chassis material and wall thickness', 'jog sensor and bearing layout', 'screw count and underside layout', 'feet positions in y'],
        'src': [SM, MAN],
        'photos': ['raw/internals/extracted_service-manual_p15_exploded-view_1700x2200.png', 'raw/internals/extracted_service-manual_p16_exploded-view_1700x2200.png'],
    },
    'models_3d': {'exact': None, 'nearest': [{'name': 'Ddj Rev5 Mixer (Sketchfab, not downloadable)', 'downloadable': False, 'used': False, 'note': 'recorded only; never imported, converted or traced'},
                                             {'name': 'Ddj Rev5 - Mixer (BlenderKit listing)', 'downloadable': None, 'used': False, 'note': 'recorded only'}],
                  'searched': ['Sketchfab', 'BlenderKit', 'GrabCAD', 'Thingiverse', 'CGTrader', 'TurboSquid (collecting run)'], 'technique_refs': 'see /mnt/project-files/gear-builder/refs3d/TECHNIQUES.md'},
    'reference_files': json.load(open(os.path.join(DEV, 'raw/sources.json'))),
    'reference_links': [
        {'url': 'https://www.pioneerdj.com/en/product/controller/ddj-rev5/black/specifications/', 'kind': 'page', 'owner': 'maker', 'notes': 'saved as raw/pages/pioneerdj_ddj-rev5_specifications.txt: 736 x 73.4 x 377.2 mm, 6.2 kg'},
        {'url': 'https://www.pioneerdj.com/en-us/news/2023/introducing-the-ddj-rev5/', 'kind': 'news', 'owner': 'maker', 'notes': 'saved as raw/pages/pioneerdj_news_2023_ddj-rev5-launch.txt: jog display with playhead, vinyl-like jog top, metal fader panel, USB Type-C x 3'},
        {'url': 'https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-REV5/DDJ-REV5_SM_manual.pdf', 'kind': 'service_manual', 'owner': 'maker', 'notes': 'saved as raw/manuals/DDJ-REV5_SM_DRT2007_service-manual.pdf: knob parts and colours, exploded views'},
        {'url': 'https://www.long-mcquade.com/', 'kind': 'retailer', 'owner': 'Long & McQuade', 'notes': 'saved as raw/pages/retailer_longmcquade.txt: "Jog Wheel (Maximum Dimensions): 206 mm"'},
    ],
    'gaps': ['No underside photo: feet y positions and size are estimates; the 4 feet and the centre pad x come from the elevations.',
             'No end (side) view: the front and rear wall profile below the top chamfer is estimated from the maker front render; the grip recess height is estimated.',
             'Key cap heights (about 1.5 mm) are estimates; most keys hide behind knobs and jogs in both elevations.',
             'Rear knobs (MIC ATT.) protrusion estimated.',
             'Fader travel is not published; channel 39 mm and crossfader 44 mm are the printed scales.',
             'Pad, key and display colours are as rendered by the maker (software sets them); the real unit photographed unpowered shows white pads.',
             'The software partner badge on the right deck and all wordmarks are left blank (brand_mark).',
             'No 3D model was used.'],
}

out = os.path.join(DEV, 'dossier.json')
json.dump(dossier, open(out, 'w'), indent=1, ensure_ascii=False)
n = {'top': len(controls), 'front': len(front), 'rear': len(rear), 'top_prints': len(top_prints)}
print('wrote', out, n)
