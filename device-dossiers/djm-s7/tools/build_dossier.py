"""Write dossier.json for djm-s7 from the measured values (manual DRI1682B p.9 top, p.10 front, p.11 rear vectors;
maker top render for colours, screws and a scale check). usage: python3 -I tools/build_dossier.py <device folder>
All top positions are mm from the rear-left corner of the top face (x right, y toward the DJ).
Measuring tools: tools/vec.py, meas.py, find_rects.py, glyphs.py (top); elev.py, elev_shapes.py, face_shapes.py, glyphs_face.py (faces)."""
import json, sys, os, datetime

DEV = sys.argv[1] if len(sys.argv) > 1 else '.'
MAN = 'raw/manuals/DJM-S7_DRI1682B_manual_EN.pdf'
P9, P10, P11 = MAN + '#page=9', MAN + '#page=10', MAN + '#page=11'
P98, P99, P100 = MAN + '#page=98', MAN + '#page=99', MAN + '#page=100'
QS = 'raw/manuals/DJM-S7_DRH1613A_quickstart_manual.pdf#page=2'
TOPR = 'raw/photos-other/crossfader_DJM-S7_prm_top_201214.jpg'
FRONTR = 'raw/photos-other/crossfader_DJM-S7_prm_front_201214.jpg'
REARR = 'raw/photos-other/crossfader_DJM-S7_prm_rear_2012140.jpg'
REALTOP = 'raw/photos-other/djtt_IMG_6018.jpeg'
REALREAR = 'raw/photos-other/djtt_IMG_6019-2048x646.jpeg'
SPECS = 'raw/pages/pio-spec-us.txt'
NEWS = 'raw/pages/pio-news.txt'
DJTT = 'raw/pages/djtt-review.txt'
DDJT = 'raw/pages/ddjt-review.txt'
XFR = 'raw/pages/crossfader.txt'
HOOK = 'raw/pages/hookup.txt'
AVL1, AVL2 = 'raw/pages/avl1.txt', 'raw/pages/avl2.txt'
W, D = 267.0, 378.95           # top face from the p.9 outline, scaled to the published width
TOP, FOOT = 87.34, 3.85        # top plate surface and underside above the desk (p.10 front elevation)
POD = 2.3                      # raised centre pod (MASTER / BOOTH / PANEL-UTILITY / SHIFT), estimate from the front silhouette
KEY_H, PAD_H = 2.3, 2.3        # key and pad caps above the plate (front elevation: 89.64)

def V(v, c, src=None, note=None):
    o = {'v': v, 'c': c, 'src': src}
    if note: o['note'] = note
    return o

def conf(pos='drw', size='drw', h='drw', tp=0.3, ts=0.3, th=0.8):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}

def C(id, section, type, name, ref, x, y, src=P9, cf=None, **kw):
    o = {'id': id, 'section': section, 'type': type, 'name': name, 'manual_ref': ref, 'x': round(x, 2), 'y': round(y, 2)}
    o.update(kw); o['surface'] = 'top'; o['conf'] = cf or conf(); o['src'] = src
    return o

def gap(cy, half, ly):  # label_gap_mm so the engine's label lands on the drawing's legend line
    return round(cy - half - ly, 2)

ORANGE, RED, WHITE = '#ff9a1a', '#f0484b', '#e8e8ea'
FXCOL = ['#1679ff', '#1fe3ea', '#52f02a']   # FX SELECT frames as rendered: blue, cyan, green (both sides)
GREYCAP = '#3c3c3f'
KEYCF = conf(h='drw', th=0.5)

# ------------------------------------------------------------------ deck sections (browse / loop / FX select / pads)
def deck(n):
    s = 'deck_left' if n == 1 else 'deck_right'
    k = lambda id: '%s.%s' % (s, id)
    c = []
    bx = 23.23 if n == 1 else 243.28; dx = 0.0 if n == 1 else 219.92   # browse / loop column: right = left + 219.92
    c.append(C(k('browse'), s, 'encoder', 'Rotary selector BROWSE (push), deck %d' % n, 'p9 #1, p30', bx, 19.73, dia=16.06, h=19.96,
               style='encoder_large', bezel={'inner_dia': 18.0, 'outer_dia': 21.27, 'color': '#dcdcde', 'h': 1.2},
               label='BROWSE', label_gap_mm=gap(19.73, 16.06 / 2, 6.9), function='turn: browse; push: load / open',
               cf=conf(h='drw', th=1.0), notes='black knurled knob 16.06 in a white-silver ring (outer 21.27 drawn; inner 18.0 from the render; drawn as a print, top_panel browse_ring); top 107.3 mm above the desk (front elevation)'))
    c.append(C(k('back'), s, 'button', 'BACK (SHIFT: VIEW)', 'p9 #1, p30', 12.12 + dx, 45.49, w=11.49, d=8.19, h=KEY_H, hole={'w': 12.29, 'd': 9.00},
               face={'w': 9.99, 'd': 6.70}, corner_r=1.0, shape='rounded_rect', style='dark_text', cap_color=GREYCAP, light=WHITE, cap_text='BACK', cf=KEYCF))
    c.append(C(k('load'), s, 'button', 'LOAD (SHIFT: PREPARE; press twice: INST. DOUBLES)', 'p9 #1, p30', 31.22 + dx, 45.49, w=17.79, d=14.78, h=KEY_H,
               hole={'w': 18.59, 'd': 15.59}, face={'w': 16.29, 'd': 13.30}, corner_r=1.2, shape='rounded_rect', style='dark_text', cap_color=GREYCAP, light=WHITE,
               cap_text='LOAD', label='•• INST. DOUBLES', label_gap_mm=gap(45.49, 14.78 / 2, 35.47), legend_mm=1.7, cf=KEYCF))
    c.append(C(k('auto_loop'), s, 'button', 'AUTO LOOP (SHIFT: ACTIVE)', 'p9 #2, p65', 23.32 + dx, 71.78, w=33.48, d=10.49, h=KEY_H, hole={'w': 34.29, 'd': 11.70},
               face={'w': 31.99, 'd': 9.00}, corner_r=1.0, shape='rounded_rect', style='framed', light=ORANGE, cap_color='#140c02', cap_text='AUTO LOOP',
               label='LOOP', label_gap_mm=gap(71.78, 10.49 / 2, 63.32), cf=KEYCF))
    for nm, lab, xx, sub in (('loop_half', '1/2X', 13.32, 'IN'), ('loop_double', '2X', 33.32, 'OUT')):
        c.append(C(k(nm), s, 'button', '%s (SHIFT: loop %s)' % (lab, sub), 'p9 #2, p65', xx + dx, 89.78, w=13.48, d=8.19, h=KEY_H, hole={'w': 14.29, 'd': 9.00},
                   face={'w': 12.0, 'd': 6.70}, corner_r=1.0, shape='rounded_rect', style='framed', light=ORANGE, cap_color='#140c02', cap_text=lab,
                   cf=KEYCF, notes='pair shares one 34.29 x 9.00 opening with a dark 8.0 x 7.05 bridge between the caps'))
    fx = ['ECHO', 'BACK\nSPIN', 'FLANGER'] if n == 1 else ['REVERB', 'VINYL\nBRAKE', 'PHASER']
    xs = [12.82, 28.82, 44.83] if n == 1 else [221.78, 237.77, 253.79]
    for i, t in enumerate(fx):
        c.append(C(k('fx_select_%d' % (i + 1)), s, 'button', 'FX SELECT %s (SHIFT: %s)' % (t.replace('\n', ' '), (['BEAT FX', 'SERATO FX', 'MIDI 1'] if n == 1 else ['MIDI 2', 'BANK A', 'BANK B'])[i]),
                   'p9 #3, p50', xs[i], 120.87, w=12.49, d=12.48, h=KEY_H, hole={'w': 13.29, 'd': 13.30}, face={'w': 11.0, 'd': 11.0}, corner_r=1.0,
                   shape='rounded_rect', style='framed', light=FXCOL[i], cap_color='#03122e', cap_text=t, cf=KEYCF,
                   notes='frame colour as in the maker render; the six FX SELECT keys can be reassigned (maker page)'))
    px = (23.32, 43.32) if n == 1 else (223.27, 243.27)
    for j, (nm, ic) in enumerate((('param_left', 'arrow_left'), ('param_right', 'arrow_right'))):
        c.append(C(k(nm), s, 'button', 'PARAMETER 1 %s (SHIFT: PARAMETER 2 %s), deck %d' % (('<', '<', n) if j == 0 else ('>', '>', n)), 'p9 #4, p67',
                   px[j], 147.71, w=13.49, d=8.19, h=KEY_H, hole={'w': 14.29, 'd': 9.00}, face={'w': 12.0, 'd': 6.70}, corner_r=1.0, shape='rounded_rect',
                   style='framed', light=RED, cap_color='#2a0606', cap_icon=ic, cf=KEYCF, notes='on the lower (matte) panel; pair shares one 34.29 x 9.00 opening with a dark bridge'))
    mx0 = 24.32 if n == 1 else 152.30
    modes = [('hot_cue', 'HOT CUE', '#f0f03b', 'PITCH PLAY'), ('roll', 'ROLL', '#32dd13', 'SLICER LOOP'),
             ('saved_loop', 'SAVED LOOP', '#147efd', 'SAVED FLIP'), ('sampler', 'SAMPLER', '#f05a5d', 'SCRATCH BANK')]
    mxs = [24.32, 54.33, 84.30, 114.30] if n == 1 else [152.30, 182.29, 212.27, 242.27]
    for i, (nm, lab, col, sub) in enumerate(modes):
        c.append(C(k('mode_' + nm), s, 'button', '%s pad mode (SHIFT: %s), deck %d' % (lab, sub, n), 'p9 #4, p67', mxs[i], 167.96,
                   w=24.09, d=6.49, h=KEY_H, hole={'w': 24.89, 'd': 7.30}, face={'w': 22.59, 'd': 5.00}, corner_r=0.8, shape='rounded_rect', style='framed',
                   light=col, cap_color='#0a0a0b', cap_text=lab, cf=KEYCF))
    pad_cols = ['#f26a5c', '#f8a160', '#3a9cf8', '#f6cc55', '#4fdc6c', '#e690f6', '#2fd5e4', '#9a8ef8']
    pxs = [24.32, 54.32, 84.31, 114.31] if n == 1 else [152.30, 182.30, 212.28, 242.28]
    for r, yy in enumerate((192.45, 218.25)):
        for i in range(4):
            c.append(C(k('pad%d' % (r * 4 + i + 1)), s, 'performance_pad', 'Performance pad %d, deck %d' % (r * 4 + i + 1, n), 'p9 #4, p67',
                       pxs[i], yy, w=24.0, d=19.8, h=PAD_H, hole={'w': 26.0, 'd': 21.8}, corner_r=1.6, shape='rounded_rect',
                       style='pad_rgb', light='RGB', photo_color=pad_cols[r * 4 + i], cf=KEYCF,
                       notes='lit colour as in the maker top render (software sets the colours); white rubber when unlit (real photo); top face 23.5 x 19.3'))
    return c

# ------------------------------------------------------------------ mixer
def mixer():
    s = 'mixer'; c = []
    for ch in (1, 2):
        k = lambda id: 'mixer.%s_%d' % (id, ch)
        sx = 66.81 if ch == 1 else 199.86; ex = 99.87 if ch == 1 else 166.83
        c.append(C(k('input_select'), s, 'switch', 'Input selector, channel %d (PC A / LINE / PHONO / PC B, 4-position slide)' % ch, 'p9 #7, p33',
                   sx, 19.69, w=16.5, d=7.3, h=5.0, shape='slide', style='slide horizontal', position=0, positions=4,
                   slider={'w': 9.59, 'd': 6.19, 'x': 63.85 if ch == 1 else 196.92}, frame={'w': 16.50, 'd': 7.30},
                   function='source: PC A (USB A), LINE, PHONO (rear RCA), PC B (USB B)', cf=conf(h='est', th=3.0),
                   notes='horizontal slide switch, frame 16.50 x 7.30 drawn; slider (9.59 x 6.19) drawn at the left (PC A) end; model/extra.js moves the engine lever along x to it; height estimated'))
        c.append(C(k('trim'), s, 'knob', 'TRIM, channel %d' % ch, 'p9 #7, p33', sx, 48.21, dia=11.84, skirt_dia=13.96, h=18.0,
                   style='knob_pointer grey cap', cap_color='#8e8e91', label='TRIM', label_gap_mm=gap(48.21, 13.96 / 2, 35.24), scale={'dots': 11},
                   part_no=V('100-058-2944 (knob, Trim CH1/CH2)', '3p', AVL1), cf=conf(h='drw', th=1.5),
                   notes='grey-silver cap (render 0xb8b8b8); top about 105.3 mm above the desk (front elevation)'))
        for nm, yy, lab, ly in (('eq_hi', 19.69, 'HI', 6.89), ('eq_mid', 48.19, 'MID', 35.24), ('eq_low', 76.68, 'LOW', 63.84)):
            c.append(C(k(nm), s, 'knob', '%s EQ, channel %d' % (lab, ch), 'p9 #7, p33', ex, yy, dia=14.0, skirt_dia=16.04, h=20.2,
                       style='knob_pointer', label=lab, label_gap_mm=gap(yy, 16.04 / 2, ly), scale={'dots': 11}, cf=conf(h='drw', th=1.0),
                       notes='skirt 16.04; the tallest parts: 107.54 mm above the desk (front elevation); EQ -inf to +6 dB (manual p.99)'))
        c.append(C(k('filter'), s, 'knob', 'FILTER, channel %d' % ch, 'p9 #8, p47', 66.88 if ch == 1 else 199.86, 77.36, dia=12.62, skirt_dia=13.59, h=18.0,
                   style='knob_pointer chrome metal', label='FILTER', label_gap_mm=gap(77.36, 13.59 / 2, 63.84), scale={'arc': True, 'centre_mark': True, 'gap_mm': 2.4},
                   cf=conf(h='drw', th=1.5), notes='chrome knurled cap 12.62 in the drawing; white LPF - HPF arc (15.56 wide) around it'))
        c.append(C(k('channel_fader'), s, 'channel_fader', 'Channel fader %d' % ch, 'p9 #7, p33', 91.81 if ch == 1 else 174.84, 285.83,
                   slot={'x': 91.81 if ch == 1 else 174.84, 'y0': 259.72, 'y1': 311.87, 'w': 3.10}, travel_mm=45,
                   cap={'w': 20.80, 'd': 11.80, 'h': 16.2, 'color': '#c4c6ca', 'finish': 'chrome', 'shape': 'flat', 'line_color': '#3a3a3a'},
                   scale={'x0': 78.71 if ch == 1 else 161.80, 'x1': 104.90 if ch == 1 else 187.99, 'y0': 263.33, 'y1': 308.33, 'lines': 11, 'pitch_mm': 4.5},
                   h=16.2, shape='slot', style='channel_fader', orientation='vertical', function='channel volume',
                   part_no=V('100-058-3525 (knob, fader channel); 100-058-3537 (stopper, channel)', '3p', AVL1), cf=conf(h='drw', th=0.8),
                   notes='cap top 103.53 mm above the desk (front elevation); slot 52.15 mm; 11 scale lines every 4.5 mm'))
        lx = 85.19 if ch == 1 else 181.29
        c.append(C(k('fx_lever'), s, 'paddle_lever', 'Effect lever, channel %d (LOCK ON / off / ON)' % ch, 'p9 #3, p50', lx, 130.22,
                   w=22.37, d=8.28, h=15.0, cap={'color': '#1c1c1e'}, light='#00f0f0', boot={'w': 23.99, 'd': 19.78, 'y': 128.96},
                   housing={'rect': [70.24, 116.57, 100.13, 141.26] if ch == 1 else [166.35, 116.57, 196.24, 141.26], 'r': 4.0, 'bezel_color': '#e7e7e8', 'bezel_h': 2.0},
                   shape='paddle', style='paddle_lever', function='up (away from the DJ): effect locked on; centre: off; down: momentary on',
                   part_no=V('100-058-3530 (knob, Lock on-off)', '3p', AVL1), cf=conf(h='drw', th=2.0),
                   notes='a tall dark block that tilts in the 23.99 x 19.78 slot (renders); top face 22.37 x 8.28 drawn with a 17.6 x 2.5 lit bar (cyan in the render); frame 29.9 x 24.7; top about 102.3 mm above the desk (front silhouette); model/extra.js draws the block'))
    for id, nm, y, lab, ly in (('master_level', 'MASTER LEVEL', 19.57, 'MASTER LEVEL', 6.83), ('booth_level', 'BOOTH LEVEL', 48.22, 'BOOTH LEVEL', 35.17)):
        c.append(C('mixer.' + id, s, 'knob', nm, 'p9 #6, p33' if 'master' in id else 'p9 #9, p40', 133.34, y, dia=14.0, skirt_dia=16.04, h=14.4, base_z=POD,
                   style='knob_pointer', label=lab, label_gap_mm=gap(y, 16.04 / 2, ly), scale={'dots': 11},
                   cf=conf(h='drw', th=1.0), notes='on the raised centre pod; top 104.03 mm above the desk (front elevation)'))
    c.append(C('mixer.panel_utility', s, 'button', 'PANEL / UTILITY (press: panel select, hold: UTILITY; SHIFT: WAKE UP)', 'p9 #10, p94', 133.30, 70.68,
               w=10.9, d=4.49, h=0.8, hole={'w': 11.7, 'd': 5.29}, corner_r=2.2, shape='capsule', style='framed', light='#f76163', cap_color='#121214', base_z=POD,
               cf=conf(h='est', th=1.0), notes='capsule key with a red lit bar 3.8 x 1.2 (drawing and render)'))
    c.append(C('mixer.shift', s, 'button', 'SHIFT', 'p9 #6, p33', 133.30, 84.17, w=19.49, d=8.19, h=0.8, hole={'w': 20.29, 'd': 8.99}, face={'w': 18.0, 'd': 6.7},
               corner_r=1.0, shape='rounded_rect', style='dark_text', cap_color=GREYCAP, light=WHITE, cap_text='SHIFT', base_z=POD, cf=conf(h='est', th=1.0),
               notes='on the pod; legend in an 11.01 x 3.53 box; the front silhouette leaves no room for a tall cap'))
    c.append(C('mixer.fx_display', s, 'display', 'OLED display (effect name and beat)', 'p9 #3, p50', 133.30, 105.71, w=23.80, d=12.60, h=0.3,
               screen={'x': 133.30, 'y': 105.71, 'w': 21.73, 'd': 10.86}, style='oled', accent='#e8e8ea', cf=conf(size='drw', h='est', th=0.5),
               notes='bezel 23.80 x 12.60, window 21.73 x 10.86; maker: "keep an eye on the name and beat value ... by glancing at the OLED display". Our own generic screen content.'))
    for id, nm, x, ic in (('beat_left', 'PARAMETER < (beat, SHIFT: ...)', 108.30, 'arrow_left'), ('beat_right', 'PARAMETER > (beat)', 158.29, 'arrow_right')):
        c.append(C('mixer.' + id, s, 'button', nm, 'p9 #3, p50', x, 105.62, w=13.48, d=8.19, h=KEY_H, hole={'w': 14.50, 'd': 9.20}, face={'w': 11.99, 'd': 6.7},
                   corner_r=1.0, shape='rounded_rect', style='dark_text', cap_color=GREYCAP, light=WHITE, cap_icon=ic, cf=KEYCF))
    c.append(C('mixer.level_depth', s, 'knob', 'LEVEL/DEPTH', 'p9 #3, p50', 133.34, 128.62, dia=14.0, skirt_dia=16.04, h=16.7,
               style='knob_pointer', label='LEVEL/DEPTH', label_gap_mm=gap(128.62, 16.04 / 2, 115.72), scale={'dots': 11}, cf=conf(h='drw', th=1.0),
               notes='top 104.03 mm above the desk (front elevation, same as MASTER / BOOTH)'))
    c.append(C('mixer.tap', s, 'button', 'TAP (SHIFT: AUTO BPM)', 'p9 #3, p50', 133.30, 149.66, w=19.48, d=8.19, h=KEY_H, hole={'w': 20.69, 'd': 9.20},
               face={'w': 18.0, 'd': 6.7}, corner_r=1.0, shape='rounded_rect', style='dark_text', cap_color=GREYCAP, light=WHITE, cap_text='TAP', cf=KEYCF))
    c.append(C('mixer.sampler_volume', s, 'knob', 'SAMPLER VOLUME', 'p9 #5, p72', 21.33, 248.84, dia=9.94, skirt_dia=13.06, h=14.2, style='knob_pointer', scale={'dots': 7},
               cf=conf(h='drw', th=1.0), notes='body 9.94 with a 13.06 skirt; top 101.53 mm above the desk'))
    c.append(C('mixer.hp_level', s, 'knob', 'Headphones LEVEL', 'p9 #11, p39', 228.28, 248.84, dia=9.94, skirt_dia=13.06, h=14.2, style='knob_pointer', scale={'dots': 7},
               cf=conf(h='drw', th=1.0)))
    c.append(C('mixer.hp_mixing', s, 'knob', 'Headphones MIXING (CUE - MASTER)', 'p9 #11, p39', 252.27, 248.84, dia=9.94, skirt_dia=13.06, h=14.2, style='knob_pointer',
               scale={'dots': 7}, cf=conf(h='drw', th=1.0)))
    c.append(C('mixer.hp_cue_fader', s, 'crossfader', 'Headphones cue fader (CH1 / CH2)', 'p9 #11, p39', 240.27, 269.85,
               slot={'y': 269.88, 'x0': 227.66, 'x1': 252.82, 'w': 3.0}, travel_mm=20,
               cap={'w': 6.95, 'd': 10.40, 'h': 12.3, 'color': '#b9bbbf', 'finish': 'chrome', 'shape': 'flat', 'line_color': '#3a3a3a'},
               h=12.3, shape='slot', style='mini_fader', orientation='horizontal', cf=conf(h='est', th=2.0),
               part_no=V('100-058-3535 (knob, fader insert; listed for DJM-S5 / DJM-S7, use not stated)', '3p', AVL1),
               notes='cap height estimated (hidden in both elevations)'))
    c.append(C('mixer.level_meter', s, 'led_meter', 'Level indicator (CH1, MASTER L/R, CH2)', 'p9 #7, p33', 133.30, 279.84,
               w=31.19, d=62.33, window={'rect': [117.70, 248.67, 148.89, 311.00], 'color': '#020203'},
               leds={'count': 9, 'pitch': 5.449, 'y0': 260.76, 'w': 1.1, 'd': 3.05, 'shape': 'rect', 'columns': [123.21, 131.50, 135.09, 143.50],
                     'colors': ['#e73131', '#eea643', '#eea643', '#eea643', '#eea643', '#a8f03c', '#a8f03c', '#a8f03c', '#a8f03c'], 'lit': 9,
                     'scale_db': [12, 9, 6, 3, 0, -3, -6, -15, -24]},
               style='led_meter', orientation='vertical', cf=conf(h='est', th=0.3), notes='red 1, orange 4, green 4 as in the render; all lit as in the maker render'))
    c.append(C('mixer.crossfader', s, 'crossfader', 'Crossfader (magnetic, MAGVEL FADER PRO)', 'p9 #7, p37', 133.32, 350.80,
               slot={'y': 350.79, 'x0': 105.78, 'x1': 160.96, 'w': 3.40}, travel_mm=44,
               cap={'w': 11.80, 'd': 20.80, 'h': 15.7, 'color': '#c4c6ca', 'finish': 'chrome', 'shape': 'flat', 'line_color': '#3a3a3a'},
               h=15.7, shape='slot', style='crossfader', orientation='horizontal', mechanism='magnetic, contact-free (maker: Magvel Fader Pro, 30 % more vertical rigidity of the knob shaft)',
               mechanism_src=V('Magvel Fader Pro', 'pub', SPECS), part_no=V('100-058-3534 (knob, fader cross); 100-058-3536 (stopper, cross)', '3p', AVL1),
               cf=conf(h='drw', th=1.0), notes='cap drawn in the centre; top about 103.0 mm above the desk (front silhouette); slot 55.18 mm'))
    return c

# ------------------------------------------------------------------ prints on the top
def prints():
    P = []
    def box(id, cx, cy, w, h, text, src=P9, **kw):
        o = {'id': id, 'kind': 'printed_box', 'rect': [round(cx - w / 2, 2), round(cy - h / 2, 2), round(cx + w / 2, 2), round(cy + h / 2, 2)],
             'color': '#8a8888', 'text': text, 'text_color': '#141416', 'text_size': 2.0, 'src': src}
        o.update(kw); P.append(o)
    def txt(id, cx, cy, text, size=2.0, w=None, color=None, src=P9, **kw):
        n = len(text) if isinstance(text, list) else 1; ww = w or max(4.0, size * 0.7 * max(len(t) for t in (text if isinstance(text, list) else [text])))
        o = {'id': id, 'kind': 'printed_text', 'rect': [round(cx - ww / 2, 2), round(cy - size * 0.75 * n, 2), round(cx + ww / 2, 2), round(cy + size * 0.75 * n, 2)],
             'text': text, 'text_size': size, 'src': src}
        if color: o['color'] = color
        o.update(kw); P.append(o)
    def rec(id, rect, r=1.0, color='#060607', **kw):
        o = {'id': id, 'kind': 'recess', 'rect': [round(v, 2) for v in rect], 'r': r, 'color': color, 'src': P9}; o.update(kw); P.append(o)
    for n in (1, 2):
        s = 'deck_left' if n == 1 else 'deck_right'; dx = 0.0 if n == 1 else 219.92; mx = 0.0 if n == 1 else 133.05
        bx = 23.3 if n == 1 else 243.25
        P.append({'id': s + '.browse_ring', 'kind': 'recess_ring', 'centre': [bx, 19.86], 'r0': 9.0, 'r1': 10.64, 'color': '#dcdcde', 'src': P9, 'note': 'white-silver ring around BROWSE (outer 21.27 drawn; inner from the render)'})
        box(s + '.view', 12.24 + dx, 53.23, 10.96, 3.5, 'VIEW')
        box(s + '.prepare', 31.28 + dx, 56.53, 17.11, 3.5, 'PREPARE')
        box(s + '.active', 23.33 + dx, 80.88, 32.69, 3.5, 'ACTIVE')
        box(s + '.in', 13.31 + dx, 97.52, 12.7, 3.5, 'IN')
        box(s + '.out', 33.32 + dx, 97.52, 12.7, 3.5, 'OUT')
        rec(s + '.loop_pair', [23.32 + dx - 17.15, 89.78 - 4.5, 23.32 + dx + 17.15, 89.78 + 4.5], note='shared opening of 1/2X and 2X')
        P.append({'id': s + '.loop_bridge', 'kind': 'printed_fill', 'rect': [19.32 + dx, 86.26, 27.32 + dx, 93.31], 'r': 0.5, 'color': '#2b2b2d', 'src': P9, 'note': 'dark bridge between the two loop keys'})
        fxx = 28.81 if n == 1 else 237.78
        txt(s + '.fx_select', fxx, 109.81, 'FX SELECT', 2.2)
        subs = ['BEAT FX', 'SERATO FX', '↻MIDI 1'] if n == 1 else ['↻MIDI 2', 'BANK A', 'BANK B']
        for i, (xx, t) in enumerate(zip([12.82, 28.82, 44.83] if n == 1 else [221.78, 237.77, 253.79], subs)):
            box('%s.fx_sub_%d' % (s, i + 1), xx, 130.77, 13.56, 3.5, t, text_size=1.8)
        cx = 33.32 if n == 1 else 233.27
        txt(s + '.param1', cx - 0.24, 140.02, 'PARAMETER 1', 2.2)
        box(s + '.param2', cx, 155.44, 32.29, 3.5, '◄  PARAMETER 2  ►')
        rec(s + '.param_pair', [cx - 17.15, 147.71 - 4.5, cx + 17.15, 147.71 + 4.5])
        P.append({'id': s + '.param_bridge', 'kind': 'printed_fill', 'rect': [cx - 4.0, 144.19, cx + 4.0, 151.24], 'r': 0.5, 'color': '#2b2b2d', 'src': P9})
        for i, (xx, sub) in enumerate(zip([24.32, 54.33, 84.30, 114.30] if n == 1 else [152.30, 182.29, 212.27, 242.27], ['PITCH PLAY', 'SLICER LOOP', 'SAVED FLIP', 'SCRATCH BANK'])):
            box('%s.mode_sub_%d' % (s, i + 1), xx, 174.86, 24.19, 3.5, sub, text_size=1.9)
    # mixer channel legends (channel 2 = mirror about 133.33)
    for ch in (1, 2):
        m = (lambda x: x) if ch == 1 else (lambda x: round(266.66 - x, 2))
        sx = m(66.81)
        txt('mixer.sel_line_%d' % ch, m(60.59) if ch == 1 else 193.63, 8.59, 'LINE', 1.8); txt('mixer.sel_phono_%d' % ch, 74.72 if ch == 1 else 207.77, 8.59, 'PHONO', 1.8)
        ax, bx = (58.02, 75.81) if ch == 1 else (191.06, 208.84)
        txt('mixer.sel_a_%d' % ch, ax + 1.6, 13.0, 'A', 2.0); txt('mixer.sel_b_%d' % ch, bx + 1.6, 13.0, 'B', 2.0)
        for nm, xx in (('a', ax - 1.9), ('b', bx - 1.9)):
            P.append({'id': 'mixer.sel_pc_%s_%d' % (nm, ch), 'kind': 'printed_icon', 'rect': [round(xx - 1.6, 2), 12.0, round(xx + 1.6, 2), 14.1], 'r': 0.2, 'line_mm': 0.3, 'src': P9, 'note': 'computer (laptop) icon'})
        P.append({'id': 'mixer.sel_dots_%d' % ch, 'kind': 'printed_pattern', 'rect': [round(sx - 3.5, 2), 13.9, round(sx + 3.5, 2), 14.6], 'step_mm': 1.6, 'dot_mm': 0.6, 'src': P9, 'note': 'four position dots'})
        rec('mixer.sel_slot_%d' % ch, [sx - 8.25, 19.69 - 3.65, sx + 8.25, 19.69 + 3.65], r=0.8, color='#050506', note='slide-switch frame 16.50 x 7.30')
        ex = 99.87 if ch == 1 else 166.83
        for yy, mn, mxl in ((30.95, '-∞', '+6'), (59.45, '-∞', '+6'), (87.91, '-∞', '+6')):
            txt('mixer.eq_min_%d_%d' % (ch, int(yy)), ex - 8.1, yy, mn, 1.9); txt('mixer.eq_max_%d_%d' % (ch, int(yy)), ex + 7.4, yy, mxl, 1.9)
        txt('mixer.trim_min_%d' % ch, sx - 7.75, 58.43, '-∞', 1.9); txt('mixer.trim_max_%d' % ch, sx + 7.16, 58.43, '+9', 1.9)
        fx_ = 66.88 if ch == 1 else 199.86
        txt('mixer.lpf_%d' % ch, fx_ - 8.6, 87.28, 'LPF', 1.8); txt('mixer.hpf_%d' % ch, fx_ + 7.84, 87.28, 'HPF', 1.8)
        lx = 64.2 if ch == 1 else 202.3
        txt('mixer.lock_on_%d' % ch, lx, 118.3, ['LOCK', 'ON'], 2.2); txt('mixer.on_%d' % ch, 65.10 if ch == 1 else 201.26, 140.65, 'ON', 2.2)
        P.append({'id': 'mixer.ch%d_scale' % ch, 'kind': 'printed_lines', 'rect': [78.71 if ch == 1 else 161.80, 263.33, 104.90 if ch == 1 else 187.99, 308.33],
                  'y_list': [round(263.33 + 4.5 * i, 2) for i in range(11)], 'x': [78.71 if ch == 1 else 161.80, 104.90 if ch == 1 else 187.99],
                  'color': '#d0d0d3', 'line_mm': 0.35, 'src': P9})
        P.append({'id': 'mixer.lever_well_%d' % ch, 'kind': 'recess', 'rect': [70.24, 116.57, 100.13, 141.26] if ch == 1 else [166.35, 116.57, 196.24, 141.26], 'r': 4.0,
                  'color': '#d6d6d8', 'src': P9, 'note': 'chrome frame of the effect lever (raised frame drawn by model/extra.js)'})
        P.append({'id': 'mixer.lever_slot_%d' % ch, 'kind': 'recess', 'rect': [73.19, 119.07, 97.18, 138.85] if ch == 1 else [169.30, 119.07, 193.29, 138.85], 'r': 2.8, 'color': '#070708', 'src': P9})
    # centre column
    txt('mixer.master_min', 124.99, 30.91, '-∞', 1.9); txt('mixer.master_max', 141.97, 30.95, '+5dB', 1.8)
    txt('mixer.master_0db', 146.0, 13.30, '0dB', 1.5); P.append({'id': 'mixer.master_0db_dot', 'kind': 'printed_icon', 'icon': 'dot', 'rect': [141.2, 14.3, 142.2, 15.3], 'src': P9})
    txt('mixer.booth_min', 125.10, 59.45, '-∞', 1.9); txt('mixer.booth_max', 139.94, 59.42, '0', 1.9)
    txt('mixer.panel_utility_lab', 133.24, 65.55, '• PANEL / – UTILITY', 2.0, w=29.4)
    box('mixer.wake_up', 133.35, 76.47, 11.0, 3.0, 'WAKE UP', text_size=1.7)
    box('mixer.param_l', 108.31, 113.47, 18.5, 3.5, '◄PARAMETER', text_size=1.8); box('mixer.param_r', 158.27, 113.46, 18.5, 3.5, 'PARAMETER►', text_size=1.8)
    txt('mixer.depth_min', 125.81, 139.44, 'MIN', 1.9); txt('mixer.depth_max', 141.29, 139.44, 'MAX', 1.9)
    box('mixer.auto_bpm', 133.29, 157.01, 18.76, 3.5, 'AUTO BPM')
    P.append({'id': 'mixer.fx_display_bezel', 'kind': 'recess', 'rect': [121.40, 99.41, 145.20, 112.01], 'r': 0.6, 'color': '#0b0b0c', 'src': P9, 'note': 'display bezel 23.80 x 12.60'})
    # sampler / headphones
    txt('mixer.sampler_volume_lab', 21.3, 238.08, ['SAMPLER', 'VOLUME'], 2.2)
    txt('mixer.sv_min', 15.37, 257.82, '-∞', 1.9); txt('mixer.sv_max', 26.20, 257.78, '0', 1.9)
    P.append({'id': 'mixer.hp_icon_l', 'kind': 'printed_icon', 'icon': 'headphones', 'rect': [221.2, 236.0, 224.4, 239.2], 'src': P9})
    txt('mixer.hp_level_lab', 230.0, 237.72, 'LEVEL', 2.2)
    P.append({'id': 'mixer.hp_icon_r', 'kind': 'printed_icon', 'icon': 'headphones', 'rect': [244.3, 235.9, 247.5, 239.1], 'src': P9})
    txt('mixer.hp_mixing_lab', 254.4, 237.53, 'MIXING', 2.2)
    txt('mixer.hp_min', 222.32, 257.82, '-∞', 1.9); txt('mixer.hp_max', 233.15, 257.78, '0', 1.9)
    txt('mixer.hp_cue', 247.6, 257.91, 'CUE', 1.7); txt('mixer.hp_master', 258.6, 257.91, 'MASTER', 1.6)
    txt('mixer.hp_ch1', 230.11, 277.85, 'CH 1', 1.9); txt('mixer.hp_ch2', 250.32, 277.85, 'CH 2', 1.9)
    P.append({'id': 'mixer.hp_cue_lines', 'kind': 'printed_lines', 'x': [230.28, 250.27], 'y': [263.8, 275.8], 'color': '#d0d0d3', 'line_mm': 0.35, 'src': P9})
    P.append({'id': 'mixer.xf_lines', 'kind': 'printed_lines', 'x': [111.33, 133.32, 155.32], 'y': [337.5, 364.1], 'color': '#d0d0d3', 'line_mm': 0.4, 'src': P9})
    # level meter window and legends
    P.append({'id': 'mixer.meter_window', 'kind': 'recess', 'rect': [117.70, 248.67, 148.89, 311.00], 'r': 0.8, 'color': '#030304', 'src': P9})
    P.append({'id': 'mixer.meter_frame', 'kind': 'printed_frame', 'rect': [117.70, 248.67, 148.89, 311.00], 'r': 0.8, 'color': '#6a6a6c', 'line_mm': 0.3, 'src': P9})
    txt('mixer.meter_head', 133.41, 251.78, 'CH1  MASTER  CH2', 1.7, w=26.0)
    txt('mixer.meter_clip', 133.28, 255.92, 'CLIP', 1.7, color='#ff3a3a')
    for i, db in enumerate([12, 9, 6, 3, 0, -3, -6, -15, -24]):
        yy = round(260.73 + i * 5.449, 2)
        txt('mixer.meter_db_l%d' % i, 127.55, yy, str(db), 1.5, w=4.0); txt('mixer.meter_db_r%d' % i, 139.47, yy, str(db), 1.5, w=4.0)
    txt('mixer.meter_db_foot_l', 127.52, 308.22, 'dB', 1.5); txt('mixer.meter_db_foot_r', 139.44, 308.22, 'dB', 1.5)
    # panel screws (render)
    P.append({'id': 'body.panel_screws', 'kind': 'screws', 'src': TOPR, 'dia': 4.6,
              'screws': [[7.2, 143.0], [259.8, 143.0], [7.2, 287.9], [259.8, 287.9], [7.2, 367.9], [259.8, 367.9]],
              'note': 'six screws holding the lower (fader) panel; centroids on the maker render (7.552 px/mm), not drawn in the manual'})
    # brand marks (never drawn)
    for id, r, note in (('mixer.maker_logo', [106.0, 234.5, 162.5, 245.5], 'maker wordmark above the level meter'),
                        ('mixer.model_name', [222.0, 362.0, 254.0, 374.0], 'model name and "PERFORMANCE MIXER" descriptor at the lower right'),
                        ('deck_left.partner_logo', [14.7, 363.3, 44.2, 370.4], 'DJ-software partner logo at the lower left'),
                        ('mixer.fader_logo', [111.0, 331.6, 155.0, 335.6], 'crossfader trade name above the crossfader')):
        P.append({'id': id, 'kind': 'brand_mark', 'rect': r, 'note': note + '; leave blank', 'src': P9})
    return P

controls = deck(1) + deck(2) + mixer()
top_prints = prints()

# ------------------------------------------------------------------ faces
def F(id, type, name, ref, x, z, src=P10, cf=None, **kw):
    o = {'id': id, 'name': name, 'type': type, 'manual_ref': ref, 'x': round(x, 2), 'z': round(z, 2)}
    o.update(kw); o['conf'] = cf or {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.4, 'size': 0.4}}; o['src'] = src
    return o

front = []
fk = lambda id, nm, ref, x, z, lab: F('front.' + id, 'knob', nm, ref, x, z, dia=11.4, skirt_dia=13.23, protrude=9.7, style='knob_pointer', label=lab, print_label=False,
                                    scale={'dots': 11}, surface='front', cf={'pos': 'drw', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 0.4, 'size': 0.4, 'h': 0.8}},
                                    notes='knurled 13.23 mm in the front drawing; protrudes 9.7 mm past the front face (top drawing: 388.64 vs 378.95)')
front.append(F('front.mic_switch', 'switch', 'MIC OFF / ON / TALK OVER slide switch', 'p10 MIC section, p41', 49.32, 57.2, w=11.4, hgt=7.3, protrude=3.0, shape='slide', slider={'x': 47.3, 'w': 4.6, 'hgt': 5.8},
               style='slide horizontal', position=0, positions=3, frame={'w': 11.4, 'hgt': 7.3}, legend='OFF / ON / TALK OVER', surface='front',
               notes='horizontal 3-position slide; slider drawn at the left (OFF); protrudes 3.0 mm (top drawing); model/extra.js moves the engine lever along x to the slider'))
front.append(F('front.mic_indicator', 'button', 'MIC indicator', 'p10 MIC section, p41', 64.0, 61.0, dia=2.0, protrude=0.3, style='unlit', surface='front', light='#ff2a2a',
               notes='red LED (front render)'))
front.append(fk('mic_level', 'MIC LEVEL', 'p10 MIC section, p41', 81.57, 57.80, 'LEVEL'))
front.append(fk('mic_tone', 'MIC TONE (LOW - HI)', 'p10 MIC section, p41', 107.51, 57.56, 'TONE'))
front.append(F('front.bt_pairing', 'button', 'BLUETOOTH PAIRING button', 'p10 Bluetooth section, p44', 55.51, 27.35, dia=8.5, hole_dia=11.49, protrude=1.5, style='rubber', surface='front',
               notes='round key 8.5 in an 11.49 ring (drawing); the Bluetooth rune on the cap is not drawn (the engine has no such icon); protrusion estimated', cf={'pos': 'drw', 'size': 'drw', 'h': 'est', 'tol_mm': {'pos': 0.4, 'size': 0.4, 'h': 1.0}}))
front.append(F('front.bt_indicator', 'button', 'BLUETOOTH indicator', 'p10 Bluetooth section, p44', 64.0, 32.0, dia=2.0, protrude=0.3, style='unlit', surface='front', light='#2a7bff',
               notes='blue LED (front render)'))
front.append(fk('bt_level', 'BLUETOOTH LEVEL', 'p10 Bluetooth section, p44', 81.44, 27.65, 'LEVEL'))
front.append(fk('aux_level', 'AUX LEVEL', 'p10 AUX section, p43', 107.51, 27.65, 'LEVEL'))
front.append(fk('xf_feeling', 'Crossfader FEELING ADJUST (LIGHT - HEAVY)', 'p10 Crossfader section, p37', 133.63, 57.80, 'FEELING ADJUST'))
front.append(fk('xf_curve', 'Crossfader CURVE', 'p10 Crossfader section, p37', 185.32, 57.80, 'CURVE'))
front.append(fk('ch1_curve', 'CH 1 fader CURVE', 'p10 CH Curve section, p36', 133.50, 27.66, None))
front.append(fk('ch2_curve', 'CH 2 fader CURVE', 'p10 CH Curve section, p36', 185.45, 27.66, None))
for id, nm, x, z in (('xf_reverse', 'Crossfader REVERSE (ON / OFF)', 159.47, 57.18), ('ch1_reverse', 'CH 1 fader REVERSE (ON / OFF)', 153.47, 27.33),
                     ('ch2_reverse', 'CH 2 fader REVERSE (ON / OFF)', 165.46, 27.33)):
    front.append(F('front.' + id, 'switch', nm, 'p10 Crossfader / CH Curve sections, pp36-37', x, z, w=3.6, hgt=6.0, protrude=2.0, shape='slide', style='slide', position=1, frame={'w': 5.82, 'hgt': 8.5}, surface='front',
                   legend='ON / OFF', notes='small vertical slide switch in a 5.82 x 8.5 frame; slider shown at OFF (down) as in the drawing',
                   cf={'pos': 'drw', 'size': 'drw', 'h': 'est', 'tol_mm': {'pos': 0.4, 'size': 0.4, 'h': 1.0}}))
front.append(F('front.phones_6_35', 'socket', 'PHONES 1/4" (6.35 mm) stereo', 'p10 PHONES terminals, p39', 216.38, 57.23, dia=11.6, style='jack_6_35 gold', surface='front', label='PHONES', print_label=False))
front.append(F('front.phones_3_5', 'socket', 'PHONES 3.5 mm stereo mini', 'p10 PHONES terminals, p39', 216.38, 33.23, dia=7.6, protrude=1.0, style='jack_3_5', surface='front'))

front_prints = []
def ftxt(x, z, t, size=2.0): front_prints.append({'kind': 'printed_text', 'x': x, 'z': z, 'text': t, 'size': size})
def fbar(x0, x1, z0, z1, title):
    front_prints.append({'kind': 'printed_box', 'rect_xz': [x0, z0, x1, z1], 'color': '#b9b9bb', 'text': title, 'text_color': '#111112'})
    for xx in (x0, x1 - 0.45):  # short bracket lines down from both ends of the bar
        front_prints.append({'kind': 'printed_line', 'rect_xz': [xx, z0 - 3.6, xx + 0.45, z0], 'color': '#b9b9bb'})
for x0, x1, z0, z1, t in ((36.0, 118.06, 76.2, 79.65, 'MIC'), (120.7, 198.05, 76.2, 79.65, 'CROSSFADER'), (36.0, 94.1, 42.3, 45.7, 'BLUETOOTH'),
                          (96.8, 118.06, 42.3, 45.7, 'AUX'), (120.7, 157.95, 42.3, 45.7, 'CH 1 CURVE'), (160.8, 198.05, 42.3, 45.7, 'CH 2 CURVE')):
    fbar(x0, x1, z0, z1, t)
for x, z, t, s in ((41.0, 65.6, 'OFF', 1.9), (46.6, 65.6, 'ON', 1.9), (58.4, 68.3, 'TALK', 1.9), (58.4, 65.1, 'OVER', 1.9), (45.25, 62.4, '└•─•─•┘', 1.2),
                   (81.5, 70.08, 'LEVEL', 2.0), (107.5, 70.08, 'TONE', 2.0), (74.39, 47.55, '-∞', 1.7), (87.69, 47.57, '0', 1.7), (100.8, 47.56, 'LOW', 1.7), (112.87, 47.56, 'HI', 1.7),
                   (133.5, 72.73, 'FEELING', 2.0), (133.45, 69.21, 'ADJUST', 2.0), (125.55, 47.67, 'LIGHT', 1.6), (141.52, 47.67, 'HEAVY', 1.6),
                   (159.46, 70.08, 'REVERSE', 2.0), (159.43, 64.39, 'ON', 1.8), (159.5, 49.87, 'OFF', 1.8), (185.48, 70.08, 'CURVE', 2.0),
                   (216.41, 70.29, 'PHONES', 2.3), (54.72, 36.07, '– PAIRING', 2.0), (81.5, 38.77, 'LEVEL', 2.0), (107.52, 38.77, 'LEVEL', 2.0),
                   (74.39, 17.66, '-∞', 1.7), (87.69, 17.68, '0', 1.7), (100.39, 17.77, '-∞', 1.7), (113.69, 17.79, '0', 1.7),
                   (148.17, 38.82, 'REVERSE', 2.0), (153.43, 34.54, 'ON', 1.8), (153.51, 20.02, 'OFF', 1.8),
                   (170.65, 38.82, 'REVERSE', 2.0), (165.42, 34.54, 'ON', 1.8), (165.49, 20.02, 'OFF', 1.8)):
    ftxt(x, z, t, s)
front_prints.append({'kind': 'printed_line', 'rect_xz': [216.13, 39.5, 216.63, 50.5], 'note': 'line between the two PHONES jacks'})

rear = []
def R(id, type, name, ref, xrv, z, **kw):
    kw.setdefault('src', P11)
    o = F(id, type, name, ref, W - xrv, z, **kw); o['x_rear_view'] = round(xrv, 2); o['surface'] = 'rear'; o.setdefault('print_label', False)
    return o
rear.append(R('rear.power', 'button', 'POWER button (OFF / ON)', 'p11 #1', 36.07, 51.85, w=16.0, d=11.8, protrude=2.5, frame={'w': 22.99, 'hgt': 17.51}, style='rubber',
              notes='rocker in a 22.99 x 17.51 frame'))
rear.append(R('rear.ac_in', 'socket', 'AC IN (IEC C14 inlet)', 'p11-12', 35.94, 23.36, w=24.0, hgt=16.0, flange_w=52.03, style='iec', notes='flange 52.03 x 22.5 mm'))
rear.append(R('rear.signal_gnd_2', 'terminal', 'SIGNAL GND (CH 2 side)', 'p11-12', 57.57, 69.77, dia=12.0, protrude=7.57, style='ground',
              notes='knurled thumb nut; reaches 7.57 mm behind the rear face (top drawing)'))
rear.append(R('rear.signal_gnd_1', 'terminal', 'SIGNAL GND (CH 1 side)', 'p11-12', 157.51, 69.77, dia=12.0, protrude=7.57, style='ground'))
for ch, xp, xl in ((2, 76.32, 90.31), (1, 183.50, 197.50)):
    for kind, xx in (('phono', xp), ('line', xl)):
        rear.append(R('rear.ch%d_%s_l' % (ch, kind), 'socket', 'CH %d %s L (RCA)' % (ch, kind.upper()), 'p11-12', xx, 56.35, dia=11.5, style='rca_white', label='L'))
        rear.append(R('rear.ch%d_%s_r' % (ch, kind), 'socket', 'CH %d %s R (RCA)' % (ch, kind.upper()), 'p11-12', xx, 42.35, dia=11.5, style='rca_red', label='R'))
rear.append(R('rear.master2_r', 'socket', 'MASTER 2 R (RCA)', 'p11-12', 76.32, 20.45, dia=11.5, style='rca_red', label='R'))
rear.append(R('rear.master2_l', 'socket', 'MASTER 2 L (RCA)', 'p11-12', 90.32, 20.45, dia=11.5, style='rca_white', label='L'))
rear.append(R('rear.cdj_usb_2', 'socket', 'CDJ/CONTROLLER 2 (USB-A, 5 V 500 mA)', 'p11-12', 113.92, 53.59, w=12.1, hgt=19.69, opening={'w': 14.17, 'hgt': 5.80}, style='usb_a vertical', label='2',
              notes='port stands vertical (5.80 x 14.17 opening); model/extra.js turns the landscape part 90 degrees'))
rear.append(R('rear.cdj_usb_1', 'socket', 'CDJ/CONTROLLER 1 (USB-A, 5 V 500 mA)', 'p11-12', 139.78, 53.59, w=12.1, hgt=19.69, opening={'w': 14.17, 'hgt': 5.80}, style='usb_a vertical', label='1'))
rear.append(R('rear.master1_r', 'socket', 'MASTER 1 R (XLR balanced)', 'p11-12', 114.33, 27.16, dia=22.0, style='xlr_male', label='R', flange={'w': 18.0, 'hgt': 18.0}))
rear.append(R('rear.master1_l', 'socket', 'MASTER 1 L (XLR balanced)', 'p11-12', 140.33, 27.16, dia=22.0, style='xlr_male', label='L', flange={'w': 18.0, 'hgt': 18.0}))
rear.append(R('rear.kensington', 'socket', 'Kensington security slot', 'p11-12', 163.49, 48.57, w=3.08, hgt=7.06, style='kensington'))
rear.append(R('rear.booth_r', 'socket', 'BOOTH R (1/4" TRS balanced)', 'p11-12', 168.23, 20.66, dia=17.99, style='jack_6_35 hex', label='R'))
rear.append(R('rear.booth_l', 'socket', 'BOOTH L (1/4" TRS balanced)', 'p11-12', 187.23, 20.66, dia=17.99, style='jack_6_35 hex', label='L'))
rear.append(R('rear.mic', 'socket', 'MIC (XLR / 1/4" TRS combo)', 'p11-12', 221.78, 50.87, dia=23.4, style='combo'))
rear.append(R('rear.aux_l', 'socket', 'AUX L (RCA)', 'p11-12', 245.29, 56.35, dia=11.5, style='rca_white', label='L'))
rear.append(R('rear.aux_r', 'socket', 'AUX R (RCA)', 'p11-12', 245.29, 42.35, dia=11.5, style='rca_red', label='R'))
rear.append(R('rear.usb_b', 'socket', 'USB port B (USB-B)', 'p11-12', 210.80, 19.65, w=12.0, hgt=11.0, opening={'w': 9.40, 'hgt': 8.71}, style='usb_b', label='B'))
rear.append(R('rear.usb_a', 'socket', 'USB port A (USB-B)', 'p11-12', 238.34, 19.65, w=12.0, hgt=11.0, opening={'w': 9.40, 'hgt': 8.71}, style='usb_b', label='A',
              notes='both computer ports are USB type B (manual p.99), labelled A and B'))
rear_prints = []
def rtxt(xrv, z, t, size=1.9): rear_prints.append({'kind': 'printed_text', 'x': round(W - xrv, 2), 'x_rear_view': xrv, 'z': z, 'text': t, 'size': size})
def rbar(x0, x1, z0, z1, t): rear_prints.append({'kind': 'printed_box', 'rect_xz_rear_view': [x0, z0, x1, z1], 'color': '#c4c4c6', 'text': t, 'text_color': '#111112'})
def rframe(x0, x1, z0, z1): rear_prints.append({'kind': 'printed_frame', 'rect_xz_rear_view': [x0, z0, x1, z1], 'r': 1.0, 'color': '#c4c4c6'})
for x0, x1, z0, z1, t in ((68.37, 98.39, 66.6, 69.7, 'CH 2'), (99.56, 150.0, 66.6, 69.7, 'CDJ/CONTROLLER'), (175.59, 205.61, 66.6, 69.7, 'CH 1'), (206.76, 235.81, 66.6, 69.7, 'MIC'),
                          (236.88, 253.23, 66.6, 69.7, 'AUX'), (68.37, 98.39, 31.2, 34.27, 'MASTER 2'), (99.56, 155.04, 40.8, 44.03, 'MASTER 1'), (156.8, 199.04, 31.0, 34.27, 'BOOTH'),
                          (202.94, 246.16, 31.0, 34.27, 'USB')):
    rbar(x0, x1, z0, z1, t)
for x0, x1, z0, z1 in ((68.37, 98.39, 35.7, 70.4), (99.56, 150.0, 44.79, 70.23), (175.59, 205.61, 35.7, 70.4), (206.76, 235.81, 35.7, 70.4), (236.88, 253.23, 35.7, 70.4),
                       (68.37, 98.39, 9.91, 34.27), (99.56, 155.04, 9.91, 44.03), (156.8, 199.04, 9.91, 34.27), (202.94, 246.16, 9.91, 34.27)):
    rframe(x0, x1, z0, z1)
for xrv, z, t, s in ((44.0, 74.6, 'SIGNAL', 1.8), (44.0, 72.0, 'GND', 1.8), (171.5, 74.6, 'SIGNAL', 1.8), (171.5, 72.0, 'GND', 1.8), (31.5, 65.6, 'POWER', 2.4),
                     (18.0, 62.65, 'OFF', 1.8), (17.3, 58.1, 'ON', 1.8), (16.17, 36.58, 'AC IN', 2.2), (76.32, 64.05, 'PHONO', 1.7), (90.31, 64.05, 'LINE', 1.7),
                     (183.50, 64.05, 'PHONO', 1.7), (197.50, 64.05, 'LINE', 1.7), (83.3, 56.4, 'L', 1.6), (83.3, 42.4, 'R', 1.6), (190.5, 56.4, 'L', 1.6), (190.5, 42.4, 'R', 1.6),
                     (239.05, 63.33, 'L', 1.6), (239.24, 48.58, 'R', 1.6), (76.39, 28.5, 'R', 1.7), (90.42, 28.5, 'L', 1.7), (125.31, 35.53, 'R', 1.7), (151.36, 35.53, 'L', 1.7),
                     (113.92, 63.8, '2', 2.0), (139.78, 63.8, '1', 2.0), (127.0, 57.0, '5V ⎓', 1.6), (127.0, 54.4, '500mA', 1.6), (176.55, 28.1, 'R', 1.7), (195.58, 28.1, 'L', 1.7),
                     (177.74, 10.28, 'BALANCED', 1.9), (221.6, 19.65, 'B', 1.9), (227.4, 19.65, 'A', 1.9), (135.27, 12.51, '1 GND', 1.3), (146.6, 12.53, '2 HOT', 1.3), (147.12, 9.94, '3 COLD', 1.3)):
    rtxt(xrv, z, t, s)
rear_prints.append({'kind': 'printed_icon', 'icon': 'lock', 'x': round(W - 158.6, 2), 'x_rear_view': 158.6, 'z': 48.8, 'size': 2.4, 'note': 'Kensington lock icon'})

# ------------------------------------------------------------------ dossier
pub = lambda v, note=None: V(v, 'pub', SPECS, note)
src_urls = {e['file']: e.get('url') for e in json.load(open(os.path.join(DEV, 'raw/sources.json'))) if e.get('file')}
def link(f, kind, owner, notes):
    return {'url': src_urls.get(f), 'kind': kind, 'owner': owner, 'saved_as': 'raw/' + f, 'notes': notes}

upper_outline = [[2.32, 2.9], [264.27, 2.9], [264.27, 135.36], [215.91, 135.36], [213.65, 136.39], [194.45, 158.33], [192.19, 159.36],
                 [74.4, 159.36], [72.14, 158.33], [52.94, 136.39], [50.68, 135.36], [2.32, 135.36]]
dossier = {
    'schema_version': '1.1', 'id': 'djm-s7', 'generated': datetime.date.today().isoformat(),
    'identity': {
        'brand': 'Pioneer DJ', 'model': 'DJM-S7', 'maker': 'AlphaTheta Corporation (Pioneer DJ brand), Yokohama, Japan',
        'category': 'mixer', 'decks': 2, 'mixer_channels': 2,
        'year_released': V(2021, 'pub', NEWS, 'maker news item "TURNTABLI7M: Meet the DJM-S7", 19 January 2021'),
        'item_no': None,
        'naming': 'Show as "in the style of a 2-channel battle mixer with a screen"; never as the maker\'s or as affiliated.',
        'variants': 'unknown: the saved pages name only one finish (maker spec URL path ".../djm-s7/black/"); no other colour or edition is stated in the saved sources.',
        'sibling': 'DJM-S11 (same width and height, 54.8 mm deeper, 4.3-inch touch screen; the maker says the S7 inherits its layout, pads, buttons and 22 Beat FX); '
                   'DJM-S5 shares the fader stoppers and insert knob (AVLGEAR part listings)',
        'layout': 'battle mixer: two channel strips either side of a raised centre pod (MASTER / BOOTH), a small OLED FX screen between two effect levers, '
                  'deck-control sections (browse, loop, FX select, 8 pads each) at the outside, faders and crossfader at the front',
    },
    'coordinate_system': {
        'units': 'mm', 'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ',
        'front_panel': 'the face toward the DJ: x as on top (from the left end), z up from the desk',
        'rear_panel': 'x as on top; x_rear_view = 267 - x is measured from the left as seen from behind; z up from the desk',
        'left_panel': 'the left end face: y as on top, z up from the desk', 'right_panel': 'the right end face: y as on top, z up from the desk',
        'heights': 'h is height above the surface a control stands on; base_z lifts the pod controls 2.3 mm above the 87.34 mm top plate; the gloss upper panel is flush (front elevation)',
        'note': 'Top face is 267.0 x 378.95 mm; the published depth 397.4 mm includes the front guards (10.70 mm) and the rear SIGNAL GND nuts (7.57 mm): the drawing sums to 397.2 mm.',
    },
    'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party', 'drw': 'measured on the maker\'s to-scale vector drawing in the manual (DRI1682B p.9 top, p.10 front, p.11 rear; scaled so the width is the published 267.0 mm)',
                        'photo': 'measured on a maker render or photo scaled by a published size', 'est': 'estimate', 'mem': 'model memory, not checked'},
    'body': {
        'published': {'width_mm': pub(267.0), 'depth_mm': pub(397.4), 'height_mm': pub(107.9), 'weight_kg': pub(4.5, '9.92 lbs on the spec page; 9.9 lbs in the manual and news item'),
                      'also': [V('267.0 x 397.4 x 107.9 mm, 4.5 kg / 9.9 lbs', 'pub', NEWS), V('maximum dimensions 267 x 397.4 x 107.9 mm, 4.5 kg', 'pub', P98),
                               V('267 x 397.4 x 107.9 mm, 4.5 kg', '3p', 'raw/pages/gc.txt'), V('267 x 397.4 x 107.9 mm, 4.5 kg', '3p', 'raw/pages/musikprod.txt'),
                               V('267 x 397 x 107 mm / 10.5 x 15.6 x 4.3 in, 4.5 kg', '3p', DDJT), V('267 x 397 x 108 mm, 4.5 kg', '3p', 'raw/pages/sonovente.txt')],
                      'conflicts': ['Depth: the batch list (batches/batch-06/devices.json, published_size_mm) gives 452.2 mm; no saved S7 source has that figure. 452.2 mm is the published depth of the DJM-S11 '
                                    '(djm-s11/dossier.json), so the batch value looks copied from the S11. Every saved S7 source (maker spec page, maker news, manual p.98, 6 retailer and review pages) gives 397.4 mm (some round to 397), '
                                    'and the top drawing scaled to 267 mm sums to 397.2 mm. 397.4 is used.',
                                    'Height: 107.9 mm published; Digital DJ Tips 107 mm; Sonovente 108 mm (rounded); front elevation 107.54 mm (-0.33 %).',
                                    'Weight: 9.92 lbs (maker spec page) vs 9.9 lbs (news item, manual, rounded).',
                                    'Mic EQ (manual p.99): LOW 10 kHz and HI 100 Hz as printed; probably swapped in print (recorded as printed in specs).']},
        'measured': {
            'top_face_width_mm': V(267.0, 'drw', P9, 'outline 207.284 pt; scale 1.28809 mm/pt from the published width'),
            'top_face_depth_mm': V(378.95, 'drw', P9, 'outline 294.192 pt x 1.28809; maker top render gives 379.1 (2016.5 px wide = 7.552 px/mm; 2863 px deep)'),
            'overall_depth_mm': V(397.22, 'drw', P9, 'rear SIGNAL GND nuts (7.57) + top face (378.95) + front guards (10.70); published 397.4 (-0.05 %)'),
            'top_face_above_desk_mm': V(TOP, 'drw', P10, 'top plate z 85.34-87.34 in the front elevation (outline 419.53 pt = 267 mm, 0.63643 mm/pt)'),
            'upper_panel_above_desk_mm': V(TOP, 'drw', P10, 'gloss upper panel is flush with the lower panel: the silhouette steps at x 6.8 / 260.0 are the outer key caps (89.64), not a raised panel'),
            'pod_above_desk_mm': V(89.64, 'est', P10, 'the front silhouette is continuous at 89.63 over x 108-125.4 (pod top or key caps); pod rise of 2.3 mm assumed'),
            'overall_height_mm': V(107.54, 'drw', P10, 'front elevation to the EQ knob tops (published 107.9, -0.33 %); rear elevation 107.55'),
            'underside_above_desk_mm': V(FOOT, 'drw', P10, 'feet z 0-0.85 (rubber) on bosses to 3.85; bottom panel line at z 2.85 from x 73.5 to 193.5'),
            'tallest_part_above_top_mm': V(20.2, 'drw', P10, 'EQ knobs (top 107.54); BROWSE 107.3'),
            'end_chamfer': {'vertical_to_z': 16.99, 'bottom_inset_mm': 9.1, 'at_z': 5.13, 'wall_inset_mm': 1.0, 'wall_top_z': 85.04, 'c': 'drw', 'src': P10,
                            'note': 'end walls stand 1.0 mm inside the top plate edge, run vertical down to z 16.99, then chamfer in to 9.1 mm at z 5.13 and round onto the underside at z 3.85 (front and rear elevations)'},
            'scale_checks': ['Drawing p.9 scaled to 267.0 mm wide gives a 378.95 mm deep top face; the maker top render (7.552 px/mm from its 2016.5 px width) gives 379.1 mm (+0.04 %).',
                             'Overall depth from the same drawing: 7.57 (GND nuts) + 378.95 + 10.70 (front guards) = 397.2 mm vs published 397.4 mm (-0.05 %).',
                             'Front elevation p.10 scaled to 267.0 mm gives 107.54 mm height (published 107.9, -0.33 %); rear p.11 107.55.',
                             'Mixer channel 2 = 266.66 - x of channel 1 (TRIM 199.85 vs 199.85; EQ 166.83 vs 166.79); pad pitch 30.0 mm; pads 24.0 x 19.8 mm.',
                             'Overlay of the layout on the maker top render (verification/overlay_maker-top-render.jpg), on the manual p.9 drawing (verification/overlay_manual-p9.jpg) and on the real top photo (verification/overlay_real-photo_djtt-top.jpg).']},
        'silhouette_top': {'shape': 'rectangle', 'corner_radius_mm': V(1.35, 'drw', P9), 'outline_mm': [[0, 0], [267.0, 0], [267.0, 378.95], [0, 378.95]],
                           'extras': 'front guards stand 10.70 mm proud of the front face at both ends; front knobs 9.7 mm; rear SIGNAL GND nuts 7.57 mm, rear sockets 3-4.6 mm behind the rear face'},
        'modules': [
            {'id': 'lower_panel', 'rect': [0.0, 0.0, 267.0, 378.95], 'color': '#0f0f12', 'note': 'matte black metal face plate (Crossfader review: "metal faceplate"); the top plate'},
            {'id': 'upper_panel', 'rect': [2.32, 2.9, 264.27, 159.36], 'color': None, 'outline_ref': 'upper_panel_outline', 'raise_mm': 0.0,
             'note': 'mirror-finish (gloss) upper panel (DJ TechTools: "mirrored finish on the top panel"), flush with the plate; polygon in upper_panel_outline; tinted by model/extra.js'},
            {'id': 'centre_pod', 'rect': [115.80, 2.90, 150.79, 95.87], 'r': 3.0, 'color': None, 'raise_mm': POD, 'edge_chamfer_mm': 0.35, 'edge_color': '#3a3a3c',
             'note': 'raised pod with MASTER / BOOTH / PANEL-UTILITY / SHIFT; outline 34.99 x 92.97 drawn, top face 33.61 x 92.09 (0.35-0.7 mm chamfer); rise estimated; drawn by model/extra.js'}],
        'upper_panel_outline': {'c': 'drw', 'src': P9, 'points': upper_outline, 'seam_offset_mm': 0.5, 'color': '#171517', 'finish': 'gloss', 'raise_mm': 0.0},
        'seams': [{'id': 'upper_lower_seam', 'polyline_ref': 'upper_panel_outline', 'offset_mm': 0.5, 'c': 'drw', 'src': P9, 'note': 'two lines 0.5 mm apart along the upper panel edge'}],
        'end_caps': None,
        'front_guards': [{'side': 'left', 'x0': 10.64, 'x1': 24.96, 'tip_w': 7.07, 'tip_x0': 13.06, 'protrude': 10.69, 'z0': 13.99, 'z1': 77.21, 'color': '#141415', 'c': 'drw', 'src': P9,
                          'note': 'hard plastic guards (DJ TechTools: "no longer rubber but hard plastic") protecting the front panel; plan from p.9, height from p.10 (inner face 12.3-20.9, z 20.84-70.35)'},
                         {'side': 'right', 'x0': 242.04, 'x1': 256.36, 'tip_w': 7.07, 'tip_x0': 246.87, 'protrude': 10.69, 'z0': 13.99, 'z1': 77.21, 'color': '#141415', 'c': 'drw', 'src': P9}],
        'side_grooves': [{'face': f, 'y0': 14.2, 'y1': 365.5, 'z0': z0, 'z1': z1, 'depth_mm': 1.2, 'c': 'est', 'src': 'raw/photos-retailer/djhookup-shop_djm-s7_prm_angle.png',
                          'note': 'two racetrack grooves seen on the right end in the maker 3/4 renders; no end view, so heights and length are taken from the DJM-S11 end photo (same body family) and checked by projecting them with the solved 3/4 camera'}
                         for f in ('left', 'right') for z0, z1 in ((49.5, 64.3), (23.0, 36.3))],
        'side_screws': [],
        'feet': {'count': 4, 'shape': 'rubber feet on trapezoid bosses', 'size_mm': V([20.0, 20.0], 'est', P10, 'width 20 mm along x from the front and rear elevations (bosses 26.5 mm); depth unknown'),
                 'height_mm': V(FOOT, 'drw', P10), 'centres_mm': [{'x': 33.5, 'y': 30.0}, {'x': 233.5, 'y': 30.0}, {'x': 33.5, 'y': 349.0}, {'x': 233.5, 'y': 349.0}],
                 'conf': {'pos': 'est', 'tol_mm': {'pos': 15.0}}, 'src': P10, 'note': 'x from the elevations (x 23.5-43.5 and 223.5-243.5); y positions are a guess (no underside photo or drawing found)'},
        'underside': None,
        'side_insets': [],
        'rear_plate': {'rect_xz_rear_view': [6.0, 8.0, 261.0, 77.0], 'c': 'photo', 'src': REARR, 'note': 'the rear connectors sit on a screwed plate (many screws in the rear render); screws not modelled'},
        'top_plate_finish': 'mirror-gloss black upper panel, matte black metal lower (fader) panel, raised centre pod; white legends; grey print boxes with dark text',
        'engine': {'body_color': '#141415', 'face_color': '#161617', 'top_color': '#0f0f12', 'legend_color': '#ececee', 'legend_dim_color': '#b4b4b8',
                   'top_roughness': 0.6, 'top_metalness': 0.25, 'body_roughness': 0.78, 'top_plate_mm': 2.0, 'top_plate_color': '#2c2c2f', 'top_plate_metal': True},
    },
    'materials': [
        {'part': 'housing', 'material': V('mainly plastic', '3p', DJTT, '"While it mainly uses plastic, it has a solid feel"; Digital DJ Tips: "same plastic body" as the DJM-S9'), 'finish': 'matte black; the back panel finish scratches easily (DJ TechTools)', 'color': '#141415'},
        {'part': 'upper panel', 'material': V('mirrored (gloss) finish panel', '3p', DJTT, '"The mirrored finish on the top panel also attracts its fair share of smudges"'), 'finish': 'gloss black', 'color': '#141214'},
        {'part': 'face plate', 'material': V('metal faceplate', '3p', XFR, '"metal faceplate and performance pads from the DJM-S11"'), 'finish': 'matte black', 'color': '#0f0f12'},
        {'part': 'knobs', 'material': V('plastic, knurled; metal pot stems', '3p', DJTT, '"Metal stems"'), 'finish': 'black with white pointer; TRIM grey cap; FILTER chrome', 'color': '#151517'},
        {'part': 'fader caps', 'material': V('chrome-plated plastic', 'photo', TOPR), 'finish': 'chrome', 'color': '#c4c6ca'},
        {'part': 'pads', 'material': V('rubber, RGB lit, from the DJM-S11', '3p', XFR), 'finish': 'translucent; white when unlit (real top photo)', 'color': 'RGB'},
        {'part': 'keys', 'material': V('rubber or plastic caps with lit frames', 'photo', TOPR), 'finish': 'dark faces with coloured lit frames and legends; dark grey caps for BACK / LOAD / TAP / SHIFT / PARAMETER', 'color': '#141416'},
        {'part': 'effect levers', 'material': V('plastic paddles', '3p', HOOK, '"the plasticky ones"'), 'finish': 'black with a lit bar, chrome-look frame', 'color': '#1c1c1e'},
        {'part': 'front guards', 'material': V('hard plastic', '3p', DJTT, '"The bumpers at the front are no longer rubber but hard plastic"'), 'finish': 'matte black', 'color': '#141415'},
    ],
    'specs': {
        'software': [V('Serato DJ Pro (free use)', 'pub', SPECS), V('rekordbox (hardware unlock, performance features incl. DVS)', 'pub', SPECS)],
        'decks': V(2, 'pub', NEWS), 'channels': 2,
        'screen': V('OLED display showing the effect name and beat value', 'pub', SPECS),
        'pads': V('16 large Performance Pads, 8 per channel, independent pad modes', 'pub', NEWS),
        'faders': {'crossfader': V('Magvel Fader Pro, knob shaft 30 % more rigid vertically', 'pub', SPECS), 'channel_scale_mm': V(45.0, 'drw', P9, '11 printed lines every 4.5 mm; slot 52.15 mm'),
                   'crossfader_scale_mm': V(44.0, 'drw', P9, 'tick lines at 111.33 / 133.32 / 155.32'), 'cue_fader': V('headphones cue fader CH1 / CH2', 'drw', P9)},
        'fx': V('22 Beat FX (from the DJM-S11), 6 FX SELECT keys, 2 effect levers, LEVEL/DEPTH, Loop MIDI, filter knob with 5 assignable effects', 'pub', SPECS),
        'bluetooth': V('Bluetooth 5.0, SBC / AAC / aptX / aptX Low Latency, about 10 m', 'pub', NEWS),
        'usb': V('2 x USB-A (CDJ/CONTROLLER, 5 V 500 mA) and 2 x USB-B for two computers', 'pub', NEWS),
        'audio': {'sample_rate': V('48 kHz', 'pub', P98), 'da_ad': V('24 bit', 'pub', P98),
                  'frequency_response': V('20 Hz to 20 kHz', 'pub', NEWS),
                  'snr_db': V('USB 110, LINE 103, PHONO 88, MIC 80, AUX 103', 'pub', NEWS), 'thd': V('USB 0.003 %, LINE 0.005 %', 'pub', NEWS),
                  'inputs': V('LINE -12 dBu / 47 kohm; PHONO -52 dBu / 47 kohm; MIC -57 dBu / 3.3 kohm; AUX -12 dBu / 47 kohm', 'pub', P98),
                  'outputs': V('MASTER 1 +6 dBu / 10 kohm (+24 dBu rated); MASTER 2 +2 dBu (+20 rated); BOOTH +6 dBu (+24 rated); PHONES +8 dBu / 32 ohm', 'pub', P99),
                  'crosstalk_db': V('LINE 82', 'pub', P99),
                  'eq': V('HI / MID / LOW -inf to +6 dB at 20 kHz / 1 kHz / 20 Hz', 'pub', P99), 'mic_eq': V('0 to -12 dB, printed LOW 10 kHz / HI 100 Hz', 'pub', P99)},
        'connectors': V('LINE x 2, PHONO x 2 (RCA); MIC x 1 (XLR & 1/4-inch TRS); AUX x 1 (RCA); MASTER x 2 (XLR, RCA); BOOTH x 1 (1/4-inch TRS); headphones 1/4-inch and 3.5 mm', 'pub', NEWS),
        'power': {'spec': V('AC 100-240 V, 50/60 Hz, 24 W', 'pub', NEWS)},
        'price': [V('USD 1,399 MSRP', '3p', DJTT), V('USD 1,399 release price', '3p', HOOK), V('USD 1,449 / GBP 1,399 / EUR 1,549', '3p', DDJT)],
    },
    'io': [{'panel': c.get('surface'), 'id': c['id'], 'type': c['style'] if c['type'] in ('socket', 'terminal') else c['type'], 'role': c['name'], 'count': 1}
           for c in front + rear if c['type'] in ('socket', 'terminal', 'switch')],
    'top_panel': {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': top_prints,
                  'wells': [],
                  'print_source': 'legends from the manual drawing (p.9 glyph positions) and the maker top render, redrawn as our own type; brand_mark zones left blank'},
    'left_panel': {'size_mm': [D, TOP], 'controls': [], 'prints': [], 'note': 'end wall with two racetrack grooves (body.side_grooves, estimated); no side photo or drawing found'},
    'right_panel': {'size_mm': [D, TOP], 'controls': [], 'prints': [], 'note': 'as the left end'},
    'front_panel': {'size_mm': [W, TOP], 'controls': front, 'prints': front_prints},
    'rear_panel': {'size_mm': [W, TOP], 'controls': rear, 'prints': rear_prints},
    'internals': {
        'known': ['Spare knobs (AVLGEAR listings): 100-058-3534 knob fader (cross), 100-058-3525 knob fader (channel), 100-058-3536 stopper (cross, also DJM-S5), '
                  '100-058-3537 stopper (channel, also DJM-S5), 100-058-3535 knob fader (insert, also DJM-S5), 100-058-3530 knob lock on-off (effect lever), 100-058-2944 knob trim CH1/CH2.',
                  'Reviews: metal pot stems; "many of the components seem the same as the S11 ... like the pads and buttons" (DJ TechTools).'],
        'not_known': ['chassis material and wall thickness', 'screw count and underside layout', 'feet positions in y', 'board outlines and positions'],
        'src': [AVL1, AVL2, DJTT],
        'photos': [],
    },
    'models_3d': {'exact': None, 'nearest': [{'name': 'Pioneer DJ DJM-S7 mixer and turntable bundle (CGTrader, paid)', 'downloadable': False, 'used': False, 'src': 'raw/pages/cgtrader.txt',
                                              'note': 'recorded only; never imported, converted or traced'}],
                  'searched': ['CGTrader page saved by the collecting run; nothing downloaded'], 'technique_refs': 'see /mnt/project-files/gear-builder/refs3d/TECHNIQUES.md'},
    'reference_files': json.load(open(os.path.join(DEV, 'raw/sources.json'))),
    'reference_links': [
        link('pages/pio-spec-us.txt', 'page', 'maker', 'Width 267.0 mm, Height 107.9 mm, Depth 397.4 mm, Weight 4.5 kg / 9.92 lbs; OLED display; 22 Beat FX; Magvel Fader Pro; Bluetooth; Loop MIDI; USB hub'),
        link('pages/pio-news.txt', 'news', 'maker', '19 January 2021 launch; spec table 267.0 x 397.4 x 107.9 mm, 4.5 kg / 9.9 lbs; 24 W; Bluetooth 5.0'),
        link('manuals/DJM-S7_DRI1682B_manual_EN.pdf', 'manual', 'maker', 'p.9 top, p.10 front, p.11 rear vector drawings (measuring source); pp.98-100 specifications'),
        link('manuals/DJM-S7_DRH1613A_quickstart_manual.pdf', 'manual', 'maker', 'quick start; p.2 top drawing (same art as the manual)'),
        link('pages/djtt-review.txt', 'review', 'DJ TechTools', 'mainly plastic; mirrored top panel finish; front bumpers hard plastic; metal pot stems; MSRP USD 1,399; real-unit photos'),
        link('pages/crossfader.txt', 'review', 'Crossfader', 'metal faceplate and pads from the DJM-S11; maker press renders (top, front, rear)'),
        link('pages/ddjt-review.txt', 'review', 'Digital DJ Tips', 'same plastic body as the DJM-S9; 267 x 397 x 107 mm, 4.5 kg; USD 1,449 / GBP 1,399 / EUR 1,549'),
        link('pages/hookup.txt', 'review', 'The DJ Hookup', 'release price USD 1,399; plasticky paddles'),
        link('pages/avl1.txt', 'parts', 'AVLGEAR', 'spare knob part numbers (crossfader, channel fader, stoppers, insert, lock on-off, trim)'),
        link('pages/avl2.txt', 'parts', 'AVLGEAR', '100-058-3536 stopper (cross) for DJM-S5 / DJM-S7'),
        link('pages/serato-hw.txt', 'page', 'Serato', 'hardware page; maker renders (top flat, top angle)'),
        link('pages/cgtrader.txt', 'page', 'CGTrader', 'paid 3D model listing; recorded only, not used'),
    ],
    'gaps': ['No underside photo or drawing: feet y positions and depth are estimates; feet x come from the elevations.',
             'No end (side) photo or drawing: the end profile comes from the front and rear elevations; the two end grooves are seen only at a grazing angle in the maker 3/4 renders (size estimated).',
             'Pod rise (2.3 mm), input selector slide height, cue fader cap and PANEL/UTILITY / SHIFT cap heights are estimates.',
             'Pad, key, meter and OLED colours are as rendered by the maker (software sets them); the screen content is our own.',
             'Panel screw positions come from the maker render (the manual drawing does not show them).',
             'Rear plate screws (about 20 in the rear render) are not modelled.',
             'No service manual, teardown, FCC internal photos or board pictures were saved.',
             'No 3D model was used.'],
}

out = os.path.join(DEV, 'dossier.json')
json.dump(dossier, open(out, 'w'), indent=1, ensure_ascii=False)
n = {'top': len(controls), 'front': len(front), 'rear': len(rear), 'prints': len(top_prints)}
print('wrote', out, n)
