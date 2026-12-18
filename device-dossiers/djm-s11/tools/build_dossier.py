"""Write dossier.json for djm-s11 from the measured values (manual DRI1653B p.10 top, p.11 front, p.12 rear vectors;
maker top render for colours and legend positions). usage: python3 -I tools/build_dossier.py <device folder>
All top positions are mm from the rear-left corner of the top face (x right, y toward the DJ)."""
import json, sys, os, datetime

DEV = sys.argv[1] if len(sys.argv) > 1 else '.'
MAN = 'raw/manuals/DJM_S11_DRI1653B_manual_EN.pdf'
P10, P11, P12, P119 = MAN + '#page=10', MAN + '#page=11', MAN + '#page=12', MAN + '#page=119'
TOPR = 'raw/photos-official/djm-s11_prm_top_200828.png'
SIDEP = 'raw/photos-other/bonedo_05_Pioneer_DJ_DJM-S11_Seite.jpg'
BACKP = 'raw/photos-other/djtechtools_back-scaled.jpg'
SPECS = 'raw/pages/pioneerdj_djm-s11_specs.txt'
NEWS = 'raw/pages/pioneerdj_news_launch.txt'
AVL = 'raw/pages/avlgear_djm-s11_parts-list.txt'
BON = 'raw/pages/bonedo_test.txt'
W, D = 267.0, 423.93           # top face (plate) from the p.10 outline, scaled to the published width
TOP, FOOT = 87.48, 4.0         # top plate surface and underside above the desk (p.11 front elevation)
UP, POD = 2.3, 2.99            # raised glossy upper panel and screen pod above the plate
DX = 208.88                    # right deck section = left + 208.88 mm
MX = 267.0                     # mixer channel 2 = 267 - x of channel 1

def V(v, c, src=None, note=None):
    o = {'v': v, 'c': c, 'src': src}
    if note: o['note'] = note
    return o

def conf(pos='drw', size='drw', h='drw', tp=0.3, ts=0.3, th=0.8):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}

def C(id, section, type, name, ref, x, y, src=P10, cf=None, **kw):
    o = {'id': id, 'section': section, 'type': type, 'name': name, 'manual_ref': ref, 'x': round(x, 2), 'y': round(y, 2)}
    o.update(kw); o['surface'] = 'top'; o['conf'] = cf or conf(); o['src'] = src
    return o

def gap(cy, half, ly):  # label_gap_mm so the engine's label lands on the render's legend line
    return round(cy - half - ly, 2)

ORANGE, BLUE, RED, WHITE = '#ffa500', '#0079ff', '#de2d2d', '#e8e8ea'
GREYCAP = '#4a4a4c'
KEYS_UP = {'base_z': UP}

# ------------------------------------------------------------------ deck sections (browse / loop / FX select / pads)
def deck(n):
    s = 'deck_left' if n == 1 else 'deck_right'; dx = 0.0 if n == 1 else DX
    k = lambda id: '%s.%s' % (s, id)
    c = []
    c.append(C(k('input_select'), s, 'rotary_switch', 'Input selector, channel %d (A / LINE / PHONO / B)' % n, 'p38 (channel section)', 28.37 + dx, 19.5,
               dia=12.0, skirt_dia=14.3, h=13.0, base_z=UP, angle_deg=-40, positions=4, style='knob_pointer', shape='round',
               function='source: PC A (USB), LINE, PHONO (rear RCA), PC B (USB); turning it disconnects CDJ/CONTROLLER devices (manual p.13)',
               cf=conf(h='est', th=3.0), notes='pseudo-3D drawing: top circle 14.3 mm at y 18.7, base at y 20.3; Hough fit on the render 11.9-13.0 mm; pointer at LINE as in the render'))
    c.append(C(k('browse'), s, 'encoder', 'Rotary selector BROWSE (push), deck %d' % n, 'p34 #1', 29.0 + dx, 54.45, dia=14.67, ring_dia=19.67, h=18.3, base_z=UP,
               style='encoder_large', bezel={'inner_dia': 16.06, 'outer_dia': 19.67, 'color': '#d9d9db', 'h': 1.8},
               label='BROWSE', label_gap_mm=gap(54.45, 19.67 / 2, 39.8), function='turn: browse; push: load / open', cf=conf(h='drw', th=1.0),
               notes='black knurled knob (knurl 16.06) in a white-silver ring 19.67; the tallest part in the front elevation: 108.07 mm above the desk = 18.3 above the glossy panel'))
    c.append(C(k('back'), s, 'button', 'BACK (VIEW)', 'p34 #2', 18.02 + dx, 80.21, w=11.44, d=8.15, h=1.8, hole={'w': 12.71, 'd': 9.40}, corner_r=1.0,
               shape='rounded_rect', style='dark_text', cap_color=GREYCAP, light=WHITE, cap_text='BACK', base_z=UP, cf=conf(h='est', th=1.0)))
    c.append(C(k('load'), s, 'button', 'LOAD (PREPARE, double press: INST. DOUBLES)', 'p34 #3', 36.94 + dx, 80.24, w=17.75, d=14.71, h=2.0, hole={'w': 19.01, 'd': 15.96},
               face={'w': 16.30, 'd': 13.26}, corner_r=1.2, shape='rounded_rect', style='dark_text', cap_color='#3e3e40', light=WHITE, cap_text='LOAD', base_z=UP,
               label='•• INST. DOUBLES', label_gap_mm=gap(80.24, 14.71 / 2, 69.8), legend_mm=1.7, cf=conf(h='est', th=1.0)))
    c.append(C(k('auto_loop'), s, 'button', 'AUTO LOOP (ACTIVE)', 'p71 #1', 29.04 + dx, 104.51, w=33.43, d=8.15, h=1.8, hole={'w': 34.70, 'd': 9.40},
               face={'w': 31.99, 'd': 6.70}, corner_r=1.0, shape='rounded_rect', style='framed', light=ORANGE, cap_color='#140c02', cap_text='AUTO LOOP', base_z=UP,
               label='LOOP', label_gap_mm=gap(104.51, 8.15 / 2, 97.0), cf=conf(h='est', th=1.0)))
    for nm, lab, xx, sub in (('loop_half', '1/2X', 19.04, 'IN'), ('loop_double', '2X', 39.03, 'OUT')):
        c.append(C(k(nm), s, 'button', '%s (loop %s)' % (lab, sub), 'p71 #2', xx + dx, 121.29, w=13.47, d=8.13, h=1.8, hole={'w': 13.47 + 1.27, 'd': 9.39},
                   face={'w': 12.02, 'd': 6.69}, corner_r=1.0, shape='rounded_rect', style='framed', light=ORANGE, cap_color='#140c02', cap_text=lab, base_z=UP,
                   cf=conf(h='est', th=1.0), notes='pair shares one 34.69 x 9.39 opening with a dark bridge between the caps'))
    fx = (['ECHO', 'BACK\nSPIN', 'FLANGER', 'REVERB', 'VINYL\nBRAKE', 'PHASER'] if n == 1 else ['FX1\n1', 'FX1\n2', 'FX1\n3', 'FX2\n1', 'FX2\n2', 'FX2\n3'])
    xs = [13.04, 29.03, 45.03] if n == 1 else [221.98, 237.97, 253.97]
    for i, t in enumerate(fx):
        r, col = divmod(i, 3)
        c.append(C(k('fx_select_%d' % (i + 1)), s, 'button', ('BEAT FX SELECT %s' if n == 1 else 'SOFTWARE FX SELECT %s') % t.replace('\n', ' '), 'p53 (FX section)',
                   xs[col], (150.89, 171.88)[r], w=12.44, d=9.46, h=1.8, hole={'w': 13.71, 'd': 10.71}, face={'w': 10.0, 'd': 7.0}, corner_r=1.0,
                   shape='rounded_rect', style='framed', light=BLUE, cap_color='#03122e', cap_text=t, base_z=UP, cf=conf(h='est', th=1.0),
                   part_no=V('DAC3529 (Echo/Back Spin/Flanger) and DAC3530 (Reverb/Vinyl Brake/Phaser)' if n == 1 else 'DAC3531 (FX1 1/2/3) and DAC3532 (FX2 1/2/3)', '3p', AVL)))
    px = (23.43, 43.38) if n == 1 else (223.67, 243.62)
    for j, (nm, ic) in enumerate((('param_left', 'arrow_left'), ('param_right', 'arrow_right'))):
        c.append(C(k(nm), s, 'button', 'PARAMETER 1 %s (PARAMETER 2 %s), deck %d' % (('<', '<', n) if j == 0 else ('>', '>', n)), 'p73 (pad section)',
                   px[j], 199.19, w=13.49, d=8.13, h=1.8, hole={'w': 14.76, 'd': 9.39}, face={'w': 10.96, 'd': 5.61}, corner_r=1.0, shape='rounded_rect',
                   style='framed', light=RED, cap_color='#2a0606', cap_icon=ic, cf=conf(h='est', th=1.0), part_no=V('DAC3094 (Parameter < >)', '3p', AVL),
                   notes='on the lower (matte) panel; pair shares one opening with a dark bridge'))
    mx0 = 23.89 if n == 1 else 153.15
    modes = [('hot_cue', 'HOT CUE', '#fffd00', 'PITCH PLAY'), ('roll', 'ROLL', '#54ff00', 'SLICER LOOP'),
             ('saved_loop', 'SAVED LOOP', '#0064ff', 'SAVED FLIP'), ('sampler', 'SAMPLER', '#dc1b1b', 'SCRATCH BANK')]
    for i, (nm, lab, col, sub) in enumerate(modes):
        c.append(C(k('mode_' + nm), s, 'button', '%s pad mode (SHIFT: %s), deck %d' % (lab, sub, n), 'p73 (pad section)', mx0 + i * 29.97, 217.13,
                   w=24.02, d=6.43, h=1.8, hole={'w': 24.91, 'd': 7.32}, face={'w': 22.58, 'd': 4.99}, corner_r=0.8, shape='rounded_rect', style='framed',
                   light=col, cap_color='#0a0a0b', cap_text=lab, cf=conf(h='est', th=1.0), part_no=V('DAC3535 (Hot Cue/Roll/Saved Loop/Sampler)', '3p', AVL)))
    pad_cols = ['#ef6d62', '#f59e60', '#41a3ff', '#f3c864', '#52d97f', '#e295ff', '#34d7e2', '#a092ff']
    for r, yy in enumerate((241.15, 267.15)):
        for i in range(4):
            c.append(C(k('pad%d' % (r * 4 + i + 1)), s, 'performance_pad', 'Performance pad %d, deck %d' % (r * 4 + i + 1, n), 'p73 (pad section)',
                       mx0 - 0.04 + i * 30.0, yy, w=24.96, d=20.95, h=2.5, hole={'w': 27.25, 'd': 23.30}, corner_r=1.6, shape='rounded_rect',
                       style='pad_rgb', light='RGB', photo_color=pad_cols[r * 4 + i], cf=conf(h='est', th=1.0),
                       part_no=V('DEB2079 (button pad)', '3p', AVL), notes='lit colour as in the maker top render (software sets the colours); rubber, white when unlit'))
    return c

# ------------------------------------------------------------------ mixer
def mixer():
    s = 'mixer'; c = []
    for ch in (1, 2):
        m = (lambda x: x) if ch == 1 else (lambda x: round(MX - x, 2))
        k = lambda id: 'mixer.%s_%d' % (id, ch)
        cx = m(74.0)
        c.append(C(k('trim'), s, 'knob', 'TRIM, channel %d' % ch, 'p38 (channel section)', cx, 19.8, dia=13.5, skirt_dia=14.09, h=17.6, base_z=UP,
                   style='knob_pointer grey cap', cap_color='#b2b2b2', label='TRIM', label_gap_mm=gap(19.8, 14.09 / 2, 6.8), scale={'dots': 11},
                   cf=conf(h='drw', th=1.5), notes='grey-silver cap; the channel column tops out at 107.37 mm above the desk (front elevation), 17.6 above the glossy panel'))
        for nm, yy, lab, ly in (('eq_hi', 47.4, 'HI', 34.5), ('eq_mid', 75.8, 'MID', 62.8), ('eq_low', 104.3, 'LOW', 91.3)):
            c.append(C(k(nm), s, 'knob', '%s EQ / ISO, channel %d' % (lab, ch), 'p38 (channel section)', cx, yy, dia=13.5, skirt_dia=16.1, h=17.6, base_z=UP,
                       style='knob_pointer', label=lab, label_gap_mm=gap(yy, 16.1 / 2, ly), scale={'dots': 11}, cf=conf(h='drw', th=1.5),
                       notes='body 13.5 with a 16.1 skirt; EQ -26 to +6 dB, ISO -inf to +6 dB (manual p.120)'))
        c.append(C(k('filter'), s, 'knob', 'FILTER, channel %d' % ch, 'p50 #1', cx, 133.8, dia=12.0, skirt_dia=13.0, h=17.6, base_z=UP,
                   style='knob_pointer chrome metal', label='FILTER', label_gap_mm=gap(133.8, 13.0 / 2, 121.0), scale={'arc': True, 'centre_mark': True, 'gap_mm': 2.4},
                   part_no=V('DAA1320 (knob, shared with DDJ-REV7)', '3p', AVL), cf=conf(size='photo', h='est', th=2.0),
                   notes='chrome knurled cap (Hough fit 11.6 mm on the render); white arc LPF - HPF around it'))
        c.append(C(k('channel_fader'), s, 'channel_fader', 'Channel fader %d' % ch, 'p38 (channel section)', m(92.01) if ch == 1 else 175.04, 333.39,
                   slot={'x': m(92.01) if ch == 1 else 175.04, 'y0': 308.28, 'y1': 358.50, 'w': 3.40}, travel_mm=45,
                   cap={'w': 20.80, 'd': 11.80, 'h': 16.19, 'color': '#c4c6ca', 'finish': 'chrome', 'shape': 'flat', 'line_color': '#3a3a3a'},
                   scale={'x0': 78.73 if ch == 1 else 161.88, 'x1': 104.85 if ch == 1 else 188.1, 'y0': 313.76, 'y1': 352.13, 'lines': 11, 'pitch_mm': 3.837},
                   h=16.19, shape='slot', style='channel_fader', orientation='vertical', function='channel volume',
                   part_no=V('DAC3233 (knob fader, shared with DDJ-REV7 / DJM-S9)', '3p', AVL), cf=conf(h='drw', th=0.8),
                   notes='cap top 103.67 mm above the desk (front elevation); slot 50.22 mm long; 11 scale lines every 3.84 mm'))
        lx = m(85.52)
        c.append(C(k('fx_lever'), s, 'paddle_lever', 'Effect lever, channel %d (LOCK ON / off / ON)' % ch, 'p53 (FX section)', lx, 178.99,
                   w=23.93, d=6.72, h=13.0, base_z=UP, cap={'color': '#1c1c1e'}, light='#007aff',
                   housing={'rect': [70.57, 165.34, 100.46, 190.03] if ch == 1 else [166.54, 165.34, 196.44, 190.03], 'r': 4.0, 'bezel_color': '#e7e7e8', 'bezel_h': 2.0},
                   shape='paddle', style='paddle_lever', function='up: effect locked on; centre: off; down (toward the DJ): momentary on',
                   part_no=V('DAC3081 (knob lever effect, shared with DDJ-REV7)', '3p', AVL), cf=conf(h='est', th=3.0),
                   notes='paddle 23.93 x 6.72 drawn; height hidden in both elevations (estimate); black cap with a lit blue bar; chrome bezel frame 29.9 x 24.7'))
    for id, nm, x, lab, ly, sides in (('booth_level', 'BOOTH LEVEL', 113.98, 'BOOTH LEVEL', 6.8, ('-∞', '0')), ('master_level', 'MASTER LEVEL', 153.06, 'MASTER LEVEL', 6.8, ('-∞', '+5dB'))):
        c.append(C('mixer.' + id, s, 'knob', nm, 'p45 #1' if 'booth' in id else 'p38 (master section)', x, 19.9, dia=14.0, skirt_dia=16.1, h=13.2, base_z=POD,
                   style='knob_pointer ring', ring_outer_dia=18.39, label=lab, label_gap_mm=gap(19.9, 16.1 / 2, ly), scale={'dots': 11},
                   cf=conf(h='drw', th=1.0), notes='on the screen pod; ribbed rings 17.39 / 18.39; top 103.67 mm above the desk (front elevation)'))
    c.append(C('mixer.touch_screen', s, 'display', '4.3-inch touch screen', 'p14 (touch screen)', 133.5, 84.78, w=65.42, d=104.96, h=0.6, base_z=POD,
               screen={'x': 133.51, 'y': 84.33, 'w': 53.13, 'd': 95.09, 'size_in': V(4.3, 'pub', SPECS)}, style='lcd touch portrait', accent='#2f8cff',
               bezel_mm=3.0, cf=conf(size='drw', h='est', th=0.5), part_no=V('DWX4434 (LCD) and DSX1149 (touch screen)', '3p', AVL),
               notes='bezel 65.42 x 104.96, window 53.13 x 95.09 (diagonal 108.9 mm = 4.29 in). Our own generic screen content.'))
    for id, nm, x, w_, hole, ic, txt in (('beat_left', 'Beat < (BANK <)', 112.90, 13.56, 14.71, 'arrow_left', None), ('tap', 'TAP (AUTO BPM)', 133.5, 19.44, 20.60, None, 'TAP'),
                                         ('beat_right', 'Beat > (BANK >)', 154.09, 13.56, 14.71, 'arrow_right', None)):
        o = C('mixer.' + id, s, 'button', nm, 'p53 (FX section)', x, 149.79, w=w_, d=8.15, h=1.8, hole={'w': hole, 'd': 9.40}, corner_r=1.0, shape='rounded_rect',
              style='dark_text', cap_color=GREYCAP, light=WHITE, base_z=UP, cf=conf(h='est', th=1.0), part_no=V('DAC3533 (< Tap >)', '3p', AVL))
        if ic: o['cap_icon'] = ic
        else: o['cap_text'] = txt
        c.append(o)
    c.append(C('mixer.level_depth', s, 'knob', 'LEVEL/DEPTH', 'p53 (FX section)', 133.5, 178.1, dia=13.0, skirt_dia=16.1, h=13.2, base_z=UP,
               style='knob_pointer', label='LEVEL/DEPTH', label_gap_mm=gap(178.1, 16.1 / 2, 164.0), scale={'dots': 11}, cf=conf(h='est', th=2.0),
               notes='hidden behind the pod in the front elevation; height taken as BOOTH / MASTER'))
    c.append(C('mixer.shift', s, 'button', 'SHIFT', 'p73 (pad section)', 133.5, 199.18, w=19.44, d=8.15, h=1.8, hole={'w': 20.60, 'd': 9.40}, corner_r=1.0,
               shape='rounded_rect', style='dark_text', cap_color=GREYCAP, light=WHITE, cap_text='SHIFT', base_z=UP, cf=conf(h='est', th=1.0),
               part_no=V('DAC3537 (Shift)', '3p', AVL), notes='legend sits in a light grey print box on the cap (render)'))
    c.append(C('mixer.sampler_volume', s, 'knob', 'SAMPLER VOLUME', 'p78, p92', 21.6, 298.8, dia=9.0, skirt_dia=13.08, h=13.7, style='knob_pointer', scale={'dots': 7},
               cf=conf(h='drw', th=1.0), notes='body about 9 mm with a 13.08 skirt; top 101.18 mm above the desk'))
    c.append(C('mixer.smooth_echo', s, 'button', 'SMOOTH ECHO ON (SHIFT: SAMPLER FX, WAKE UP)', 'p68 #1', 21.58, 319.75, w=12.20, d=7.80, h=1.8, hole={'w': 13.47, 'd': 9.07},
               face={'w': 9.78, 'd': 5.38}, corner_r=1.0, shape='rounded_rect', style='framed', light=BLUE, cap_color='#03122e', cap_text='ON',
               label='SMOOTH ECHO', label_gap_mm=gap(319.75, 7.8 / 2, 312.5), cf=conf(h='est', th=1.0), part_no=V('DAC3536 (Smooth Echo)', '3p', AVL)))
    c.append(C('mixer.hp_level', s, 'knob', 'Headphones LEVEL', 'p44 #1', 228.5, 298.8, dia=9.0, skirt_dia=13.08, h=13.7, style='knob_pointer', scale={'dots': 7},
               cf=conf(h='drw', th=1.0)))
    c.append(C('mixer.hp_mixing', s, 'knob', 'Headphones MIXING (CUE - MASTER)', 'p44 #2', 252.5, 298.8, dia=9.0, skirt_dia=13.08, h=13.7, style='knob_pointer', scale={'dots': 7},
               cf=conf(h='drw', th=1.0)))
    c.append(C('mixer.hp_cue_fader', s, 'crossfader', 'Headphones cue fader (CH1 / CH2)', 'p44 #3', 240.51, 319.63,
               slot={'y': 319.63, 'x0': 228.06, 'x1': 252.96, 'w': 2.91}, travel_mm=20,
               cap={'w': 6.95, 'd': 10.40, 'h': 10.1, 'color': '#b9bbbf', 'finish': 'chrome', 'shape': 'flat', 'line_color': '#3a3a3a'},
               h=10.1, shape='slot', style='mini_fader', orientation='horizontal', cf=conf(h='drw', th=1.5),
               part_no=V('DAC3088 (knob cue fader)', '3p', AVL), notes='cap top about 97.6 mm above the desk (front elevation, partly hidden)'))
    c.append(C('mixer.level_meter', s, 'led_meter', 'Level indicator (CH1, MASTER L/R, CH2)', 'p38 (channel section)', 133.5, 329.62,
               w=30.99, d=61.98, window={'rect': [118.0, 298.63, 149.0, 360.61], 'color': '#020203'},
               leds={'count': 9, 'pitch': 5.445, 'y0': 310.55, 'w': 3.05, 'd': 1.1, 'shape': 'rect', 'columns': [123.42, 131.70, 135.30, 143.71],
                     'colors': ['#e73131', '#eea643', '#eea643', '#eea643', '#eea643', '#c5ff3c', '#c5ff3c', '#c5ff3c', '#c5ff3c'], 'lit': 9,
                     'scale_db': [12, 9, 6, 3, 0, -3, -6, -15, -24]},
               style='led_meter', orientation='vertical', cf=conf(h='est', th=0.3), notes='red 1, orange 4, green 4 as in the render; all lit as in the maker render'))
    c.append(C('mixer.crossfader', s, 'crossfader', 'Crossfader (magnetic, MAGVEL FADER PRO)', 'p42', 133.55, 395.93,
               slot={'y': 395.93, 'x0': 106.0, 'x1': 161.09, 'w': 3.40}, travel_mm=44,
               cap={'w': 11.78, 'd': 20.76, 'h': 16.19, 'color': '#c4c6ca', 'finish': 'chrome', 'shape': 'flat', 'line_color': '#3a3a3a'},
               scale={'x_list': [111.55, 133.5, 155.47], 'y0': 382.6, 'y1': 409.3},
               h=16.19, shape='slot', style='crossfader', orientation='horizontal', mechanism='magnetic, contact-free (maker: MAGVEL FADER PRO, 30 % more vertical rigidity)', mechanism_src=V('MAGVEL FADER PRO', 'pub', SPECS),
               part_no=V('DEA1107 slider / DNH3211 lever', '3p', AVL), cf=conf(h='est', th=1.5),
               notes='cap drawn in the centre; height taken as the channel fader caps (same part family); slot 55.09 mm'))
    return c

# ------------------------------------------------------------------ prints on the top
def prints():
    P = []
    def box(id, cx, cy, w, h, text, src=P10, **kw):
        o = {'id': id, 'kind': 'printed_box', 'rect': [round(cx - w / 2, 2), round(cy - h / 2, 2), round(cx + w / 2, 2), round(cy + h / 2, 2)],
             'color': '#8a8888', 'text': text, 'text_color': '#141416', 'text_size': 2.0, 'src': src}
        o.update(kw); P.append(o)
    def txt(id, cx, cy, text, size=2.0, w=None, color=None, src=TOPR, **kw):
        n = len(text) if isinstance(text, list) else 1; ww = w or max(4.0, size * 0.7 * max(len(t) for t in (text if isinstance(text, list) else [text])))
        o = {'id': id, 'kind': 'printed_text', 'rect': [round(cx - ww / 2, 2), round(cy - size * 0.75 * n, 2), round(cx + ww / 2, 2), round(cy + size * 0.75 * n, 2)],
             'text': text, 'text_size': size, 'src': src}
        if color: o['color'] = color
        o.update(kw); P.append(o)
    def rec(id, rect, r=1.0, color='#060607', **kw):
        o = {'id': id, 'kind': 'recess', 'rect': [round(v, 2) for v in rect], 'r': r, 'color': color, 'src': P10}; o.update(kw); P.append(o)
    for n, dx in ((1, 0.0), (2, DX)):
        s = 'deck_left' if n == 1 else 'deck_right'
        # input selector legends
        txt(s + '.sel_line', 25.8 + dx, 7.0, 'LINE', 1.7); txt(s + '.sel_phono', 35.8 + dx, 7.0, 'PHONO', 1.7)
        txt(s + '.sel_a', 19.2 + dx, 13.0, 'A', 1.9); txt(s + '.sel_b', 43.0 + dx, 13.0, 'B', 1.9)
        for nm, xx in (('a', 15.7), ('b', 39.5)):
            P.append({'id': '%s.sel_pc_%s' % (s, nm), 'kind': 'printed_icon', 'rect': [xx - 1.5 + dx, 11.9, xx + 1.5 + dx, 13.9], 'r': 0.2, 'line_mm': 0.3, 'src': TOPR, 'note': 'computer (laptop) icon'})
        box(s + '.view', 17.96 + dx, 88.16, 10.95, 3.5, 'VIEW')
        box(s + '.prepare', 36.90 + dx, 91.46, 17.35, 3.5, 'PREPARE')
        box(s + '.active', 29.03 + dx, 112.45, 33.09, 3.5, 'ACTIVE')
        box(s + '.in', 19.0 + dx, 129.25, 13.03, 3.5, 'IN')
        box(s + '.out', 39.03 + dx, 129.25, 13.10, 3.5, 'OUT')
        rec(s + '.loop_pair', [29.03 + dx - 17.35, 121.29 - 4.7, 29.03 + dx + 17.35, 121.29 + 4.7], note='shared opening of 1/2X and 2X')
        P.append({'id': s + '.loop_bridge', 'kind': 'printed_fill', 'rect': [26.2 + dx, 117.6, 31.9 + dx, 125.0], 'r': 0.5, 'color': '#2b2b2d', 'src': TOPR, 'note': 'dark bridge between the two loop keys'})
        P.append({'id': s + '.browse_ring', 'kind': 'recess_ring', 'centre': [29.0 + dx, 54.45], 'r0': 8.03, 'r1': 9.84, 'color': '#d9d9db', 'src': P10, 'note': 'white-silver ring around BROWSE'})
        fxlab = 'BEAT FX SELECT' if n == 1 else 'SOFTWARE FX SELECT'
        txt(s + '.fx_select', 29.3 if n == 1 else 238.3, 161.8, fxlab, 2.1)
    # PARAMETER rows (lower panel)
    for n, xs in ((1, (23.43, 43.38)), (2, (223.67, 243.62))):
        s = 'deck_left' if n == 1 else 'deck_right'; cx = (xs[0] + xs[1]) / 2
        txt(s + '.param1', cx, 191.5, 'PARAMETER 1', 2.1)
        box(s + '.param2', cx, 206.93, 32.29, 3.5, '◄  PARAMETER 2  ►')
        rec(s + '.param_pair', [cx - 17.35, 199.19 - 4.7, cx + 17.35, 199.19 + 4.7])
        P.append({'id': s + '.param_bridge', 'kind': 'printed_fill', 'rect': [cx - 2.9, 195.5, cx + 2.9, 202.9], 'r': 0.5, 'color': '#2b2b2d', 'src': TOPR})
        x0 = 23.89 if n == 1 else 153.15
        for i, sub in enumerate(['PITCH PLAY', 'SLICER LOOP', 'SAVED FLIP', 'SCRATCH BANK']):
            box('%s.mode_sub_%d' % (s, i + 1), x0 + i * 29.97, 224.02, 22.89, 3.5, sub)
    # channel scales
    for ch, m in ((1, lambda x: x), (2, lambda x: round(MX - x, 2))):
        cx = m(74.0)
        txt('mixer.trim_min_%d' % ch, cx - 10.0, 29.5, '-∞', 1.9); txt('mixer.trim_max_%d' % ch, cx + 10.0, 29.5, '+9', 1.9)
        for nm, yy in (('hi', 58.0), ('mid', 86.6), ('low', 115.1)):
            txt('mixer.%s_min_%d' % (nm, ch), cx - 10.0, yy, '-∞', 1.9); txt('mixer.%s_max_%d' % (nm, ch), cx + 10.0, yy, '+6', 1.9)
        txt('mixer.lpf_%d' % ch, cx - 8.5, 144.2, 'LPF', 1.7); txt('mixer.hpf_%d' % ch, cx + 8.5, 144.2, 'HPF', 1.7)
        lx = 63.5 if ch == 1 else 203.5
        txt('mixer.lock_on_%d' % ch, lx, 169.3, ['LOCK', 'ON'], 2.1); txt('mixer.on_%d' % ch, lx, 187.8, 'ON', 2.1)
        P.append({'id': 'mixer.ch%d_scale' % ch, 'kind': 'printed_lines', 'rect': [78.73 if ch == 1 else 161.88, 313.76, 104.85 if ch == 1 else 188.1, 352.13],
                  'y_list': [round(313.76 + 3.837 * i, 2) for i in range(11)], 'color': '#d0d0d3', 'line_mm': 0.35, 'src': P10})
        P.append({'id': 'mixer.lever_well_%d' % ch, 'kind': 'recess', 'rect': [70.57, 165.34, 100.46, 190.03] if ch == 1 else [166.54, 165.34, 196.44, 190.03], 'r': 4.0,
                  'color': '#d6d6d8', 'src': P10, 'note': 'chrome bezel of the effect lever (raised frame drawn by model/extra.js)'})
        P.append({'id': 'mixer.lever_slot_%d' % ch, 'kind': 'recess', 'rect': [73.0, 168.0, 98.0, 187.4] if ch == 1 else [169.0, 168.0, 194.0, 187.4], 'r': 2.8, 'color': '#070708', 'src': P10})
    # pod (screen) area
    txt('mixer.booth_min', 105.8, 30.5, '-∞', 1.9); txt('mixer.booth_max', 120.8, 30.5, '0', 1.9)
    txt('mixer.master_min', 145.3, 30.5, '-∞', 1.9); txt('mixer.master_max', 162.5, 30.5, '+5dB', 1.8)
    txt('mixer.master_0db', 163.0, 11.6, '0dB', 1.5)
    box('mixer.bank_l', 112.90, 157.74, 13.10, 3.5, '◄BANK'); box('mixer.auto_bpm', 133.5, 157.74, 19.0, 3.5, 'AUTO BPM'); box('mixer.bank_r', 154.09, 157.74, 13.10, 3.5, 'BANK►')
    txt('mixer.depth_min', 126.0, 189.0, 'MIN', 1.8); txt('mixer.depth_max', 141.3, 189.0, 'MAX', 1.8)
    P.append({'id': 'mixer.shift_box', 'kind': 'printed_box', 'rect': [128.6, 197.6, 138.4, 200.8], 'color': '#8a8888', 'src': TOPR, 'note': 'grey box behind the SHIFT legend (on the cap in reality)'})
    # sampler / smooth echo / headphones
    txt('mixer.sampler_volume_lab', 20.75, 287.6, ['SAMPLER', 'VOLUME'], 2.1)
    txt('mixer.sv_min', 13.75, 306.3, '-∞', 1.8); txt('mixer.sv_max', 27.5, 306.3, '0', 1.8)
    box('mixer.sampler_fx', 21.5, 327.0, 13.4, 2.9, 'SAMPLER FX', text_size=1.7)
    P.append({'id': 'mixer.wake_up', 'kind': 'printed_frame', 'rect': [16.0, 330.4, 27.0, 333.2], 'r': 0.4, 'color': '#8a8888', 'line_mm': 0.3, 'src': TOPR})
    txt('mixer.wake_up_t', 21.5, 331.8, 'WAKE UP', 1.5)
    P.append({'id': 'mixer.hp_icon_l', 'kind': 'printed_icon', 'icon': 'headphones', 'rect': [220.4, 285.9, 223.6, 289.1], 'src': TOPR})
    txt('mixer.hp_level_lab', 229.0, 287.5, 'LEVEL', 2.1)
    P.append({'id': 'mixer.hp_icon_r', 'kind': 'printed_icon', 'icon': 'headphones', 'rect': [244.3, 285.9, 247.5, 289.1], 'src': TOPR})
    txt('mixer.hp_mixing_lab', 253.0, 287.5, 'MIXING', 2.1)
    txt('mixer.hp_min', 222.5, 307.5, '-∞', 1.8); txt('mixer.hp_max', 233.3, 307.5, '0', 1.8)
    txt('mixer.hp_cue', 248.0, 307.5, 'CUE', 1.6); txt('mixer.hp_master', 258.6, 307.5, 'MASTER', 1.6)
    txt('mixer.hp_ch1', 231.25, 327.6, 'CH 1', 1.7); txt('mixer.hp_ch2', 249.25, 327.6, 'CH 2', 1.7)
    P.append({'id': 'mixer.hp_cue_lines', 'kind': 'printed_lines', 'x': [231.5, 240.41, 249.25], 'y': [314.0, 325.4], 'color': '#d0d0d3', 'line_mm': 0.35, 'src': TOPR})
    P.append({'id': 'mixer.xf_lines', 'kind': 'printed_lines', 'x': [111.55, 133.5, 155.47], 'y': [382.6, 409.3], 'color': '#d0d0d3', 'line_mm': 0.4, 'src': P10})
    # level meter window and legends
    P.append({'id': 'mixer.meter_window', 'kind': 'recess', 'rect': [118.0, 298.63, 149.0, 360.61], 'r': 0.8, 'color': '#030304', 'src': P10})
    P.append({'id': 'mixer.meter_frame', 'kind': 'printed_frame', 'rect': [118.0, 298.63, 149.0, 360.61], 'r': 0.8, 'color': '#4a4a4c', 'line_mm': 0.3, 'src': P10})
    txt('mixer.meter_head', 133.5, 301.6, 'CH1  MASTER  CH2', 1.6, w=29.0)
    txt('mixer.meter_clip', 133.5, 305.6, 'CLIP', 1.6, color='#ff3a3a')
    for i, db in enumerate([12, 9, 6, 3, 0, -3, -6, -15, -24]):
        yy = round(310.55 + i * 5.445, 2)
        txt('mixer.meter_db_l%d' % i, 127.55, yy, str(db), 1.45, w=4.0); txt('mixer.meter_db_r%d' % i, 139.5, yy, str(db), 1.45, w=4.0)
    txt('mixer.meter_db_foot_l', 127.55, 358.1, 'dB', 1.45); txt('mixer.meter_db_foot_r', 139.5, 358.1, 'dB', 1.45)
    # panel screws (render)
    P.append({'id': 'body.panel_screws', 'kind': 'screws', 'src': TOPR,
              'screws': [[7.5, 194.6], [259.3, 194.6], [7.5, 337.2], [259.3, 337.2], [7.5, 413.0], [259.3, 413.0]], 'note': 'six screws holding the lower (fader) panel'})
    # brand marks (never drawn)
    for id, r, note in (('mixer.maker_logo', [106.5, 284.5, 160.5, 293.5], 'maker wordmark above the level meter'),
                        ('mixer.model_name', [222.0, 406.5, 257.0, 419.0], 'model name and "PROFESSIONAL MIXER" descriptor at the lower right'),
                        ('mixer.fader_logo', [110.5, 373.4, 156.0, 377.6], 'crossfader trade name above the crossfader')):
        P.append({'id': id, 'kind': 'brand_mark', 'rect': r, 'note': note + '; leave blank', 'src': TOPR})
    return P

controls = deck(1) + deck(2) + mixer()
top_prints = prints()

# ------------------------------------------------------------------ faces
def F(id, type, name, ref, x, z, src=P11, cf=None, **kw):
    o = {'id': id, 'name': name, 'type': type, 'manual_ref': ref, 'x': round(x, 2), 'z': round(z, 2)}
    o.update(kw); o['conf'] = cf or {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.4, 'size': 0.4}}; o['src'] = src
    return o

front = []
fk = lambda id, nm, ref, x, z, lab: F('front.' + id, 'knob', nm, ref, x, z, dia=11.6, skirt_dia=13.16, protrude=7.4, style='knob_pointer', label=lab, print_label=False,
                                    scale={'dots': 11}, surface='front', cf={'pos': 'drw', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 0.4, 'size': 0.4, 'h': 0.8}},
                                    notes='knurled 13.16 mm in the drawing; protrudes about 7.4 mm (top view: front knobs reach 7.4 mm past the front face)')
front.append(F('front.mic_on_off', 'switch', 'MIC ON / OFF lever switch', 'p46 #1', 37.53, 55.91, w=4.2, hgt=24.49, protrude=5.0, shape='slide', style='slide', position=1,
               frame={'w': 6.6, 'hgt': 24.49}, legend='ON / OFF', surface='front', part_no=V('DSK1055 (switch, mic on/off)', '3p', AVL),
               notes='a lever that slides up (ON) and down (OFF) in a 6.6 x 24.5 mm slot'))
front.append(F('front.mic_indicator', 'button', 'MIC ON indicator', 'p46', 47.6, 68.0, dia=2.2, protrude=0.3, style='unlit', surface='front', light='#ff2a2a',
               notes='red LED (front render)'))
front.append(F('front.mic_echo_on', 'switch', 'MIC ECHO ON / OFF switch', 'p46', 60.52, 55.57, w=3.4, hgt=5.0, protrude=2.0, shape='slide', style='slide', frame={'w': 6.4, 'hgt': 10.8},
               legend='ECHO ON / OFF', surface='front'))
front.append(fk('mic_eq_hi', 'MIC EQ HI', 'p46', 81.51, 57.62, 'EQ HI'))
front.append(fk('mic_echo', 'MIC ECHO level', 'p46', 107.41, 57.62, 'ECHO'))
front.append(fk('mic_level', 'MIC LEVEL', 'p46', 55.50, 27.52, 'LEVEL'))
front.append(fk('mic_eq_low', 'MIC EQ LOW', 'p46', 81.51, 27.90, 'EQ LOW'))
front.append(fk('aux_level', 'AUX LEVEL', 'p49', 107.55, 27.52, 'LEVEL'))
front.append(fk('xf_feeling', 'Crossfader FEELING ADJUST', 'p42', 133.66, 57.87, 'FEELING ADJUST'))
front.append(fk('xf_curve', 'Crossfader CURVE', 'p42', 185.34, 57.87, 'CURVE'))
front.append(fk('ch1_curve', 'CH 1 CURVE', 'p41', 133.53, 27.90, None))
front.append(fk('ch2_curve', 'CH 2 CURVE', 'p41', 185.48, 27.90, None))
for id, nm, ref, x, z in (('xf_reverse', 'Crossfader REVERSE (ON / OFF)', 'p42', 159.50, 57.17), ('ch1_reverse', 'CH 1 REVERSE (ON / OFF)', 'p41', 153.40, 27.29),
                          ('ch2_reverse', 'CH 2 REVERSE (ON / OFF)', 'p41', 165.39, 27.29)):
    front.append(F('front.' + id, 'switch', nm, ref, x, z, w=3.4, hgt=5.0, protrude=2.0, shape='slide', style='slide', frame={'w': 6.2, 'hgt': 8.7}, surface='front',
                   legend='ON / OFF', notes='small vertical slide switch in a frame (front render)'))
front.append(F('front.phones_6_35', 'socket', 'PHONES 1/4" (6.35 mm) stereo', 'p44', 214.3, 57.4, dia=11.0, style='jack_6_35 gold', surface='front', label='PHONES', print_label=False))
front.append(F('front.phones_3_5', 'socket', 'PHONES 3.5 mm stereo mini', 'p44', 214.6, 33.4, dia=7.0, protrude=1.0, style='jack_3_5', surface='front'))

front_prints = []
def ftxt(x, z, t, size=2.0): front_prints.append({'kind': 'printed_text', 'x': x, 'z': z, 'text': t, 'size': size})
def fbar(x0, x1, z0, z1, title):
    front_prints.append({'kind': 'printed_box', 'rect_xz': [x0, z0, x1, z1], 'color': '#b9b9bb', 'text': title, 'text_color': '#111112'})
    for xx in (x0, x1 - 0.45):  # short bracket lines down from both ends of the bar
        front_prints.append({'kind': 'printed_line', 'rect_xz': [xx, z0 - 5.5, xx + 0.45, z0], 'color': '#b9b9bb'})
for x0, x1, z0, z1, t in ((29.7, 117.6, 76.2, 79.6, 'MIC'), (120.8, 197.5, 76.6, 79.6, 'CROSSFADER'), (97.2, 118.6, 42.0, 45.4, 'AUX'),
                          (120.8, 158.3, 42.0, 45.4, 'CH 1 CURVE'), (160.8, 197.5, 42.0, 45.4, 'CH 2 CURVE')):
    fbar(x0, x1, z0, z1, t)
for x, z, t, s in ((37.5, 70.3, 'ON', 1.8), (37.5, 43.5, 'OFF', 1.8), (60.5, 70.0, 'ECHO', 1.8), (60.5, 66.6, 'ON', 1.8), (60.5, 47.0, 'OFF', 1.8),
                   (81.5, 68.6, 'EQ HI', 1.9), (107.5, 68.6, 'ECHO', 1.9), (74.0, 47.5, '-12', 1.5), (88.5, 47.5, '+12', 1.5), (102.5, 50.6, 'MIN', 1.5), (113.0, 50.6, 'MAX', 1.5),
                   (55.5, 39.0, 'LEVEL', 1.9), (48.5, 17.8, '-∞', 1.5), (62.0, 17.8, '0', 1.5), (81.5, 39.0, 'EQ LOW', 1.9), (74.0, 17.8, '-12', 1.5), (88.5, 17.8, '+12', 1.5),
                   (107.5, 39.0, 'LEVEL', 1.9), (100.5, 17.8, '-∞', 1.5), (114.0, 17.8, '0', 1.5),
                   (133.5, 72.6, 'FEELING', 1.8), (133.5, 69.0, 'ADJUST', 1.8), (127.0, 47.8, 'LIGHT', 1.4), (140.0, 47.8, 'HEAVY', 1.4),
                   (159.5, 68.6, 'REVERSE', 1.8), (159.5, 64.0, 'ON', 1.6), (159.5, 50.0, 'OFF', 1.6), (185.5, 68.6, 'CURVE', 1.9),
                   (150.5, 39.0, 'REVERSE', 1.7), (153.4, 34.6, 'ON', 1.5), (153.4, 20.4, 'OFF', 1.5), (175.0, 39.0, 'REVERSE', 1.7), (165.4, 34.6, 'ON', 1.5), (165.4, 20.4, 'OFF', 1.5),
                   (214.5, 68.2, 'PHONES', 2.1)):
    ftxt(x, z, t, s)
front_prints.append({'kind': 'printed_line', 'rect_xz': [214.35, 39.0, 214.85, 51.0]})
front_prints.append({'kind': 'printed_line', 'rect_xz': [42.0, 71.4, 47.0, 71.8], 'note': 'line from ON to the indicator'})

rear = []
def R(id, type, name, ref, xrv, z, **kw):
    kw.setdefault('src', P12)
    o = F(id, type, name, ref, MX - xrv, z, **kw); o['x_rear_view'] = round(xrv, 2); o['surface'] = 'rear'; o.setdefault('print_label', False)
    return o
rear.append(R('rear.power', 'button', 'Power switch (rocker, OFF / ON)', 'p12 #1', 36.02, 51.99, w=16.04, d=11.82, protrude=2.5, frame={'w': 23.99, 'hgt': 21.62}, style='rubber'))
rear.append(R('rear.ac_in', 'socket', 'AC IN (IEC C14 inlet)', 'p13 #9', 36.02, 23.50, w=23.99, hgt=16.0, flange_w=49.72, style='iec', notes='flange 49.72 x 22.49 mm'))
rear.append(R('rear.signal_gnd_2', 'terminal', 'SIGNAL GND (CH 2 side)', 'p12 #2', 61.52, 68.48, dia=12.0, protrude=12.56, style='ground',
              notes='knurled thumb nut; protrudes 12.56 mm behind the rear face (top drawing)'))
rear.append(R('rear.signal_gnd_1', 'terminal', 'SIGNAL GND (CH 1 side)', 'p12 #2', 168.49, 68.48, dia=12.0, protrude=12.56, style='ground'))
for ch, xp, xl in ((2, 76.3, 90.27), (1, 183.44, 197.43)):
    for kind, xx in (('phono', xp), ('line', xl)):
        rear.append(R('rear.ch%d_%s_l' % (ch, kind), 'socket', 'CH %d %s L (RCA)' % (ch, kind.upper()), 'p12 #3' if kind == 'phono' else 'p12 #4', xx, 56.54, dia=11.5, style='rca_white', label='L'))
        rear.append(R('rear.ch%d_%s_r' % (ch, kind), 'socket', 'CH %d %s R (RCA)' % (ch, kind.upper()), 'p12 #3' if kind == 'phono' else 'p12 #4', xx, 42.54, dia=11.5, style='rca_red', label='R'))
rear.append(R('rear.master2_r', 'socket', 'MASTER 2 R (RCA)', 'p13 #10', 76.28, 20.62, dia=11.5, style='rca_red', label='R'))
rear.append(R('rear.master2_l', 'socket', 'MASTER 2 L (RCA)', 'p13 #10', 90.28, 20.62, dia=11.5, style='rca_white', label='L'))
rear.append(R('rear.cdj_usb_2', 'socket', 'CDJ/CONTROLLER 2 (USB-A, 5 V 500 mA)', 'p12 #5', 114.05, 53.54, w=12.1, hgt=19.69, opening={'w': 13.0, 'hgt': 5.6}, style='usb_a vertical', label='2', notes='port stands vertical; model/extra.js turns the landscape part 90 degrees'))
rear.append(R('rear.cdj_usb_1', 'socket', 'CDJ/CONTROLLER 1 (USB-A, 5 V 500 mA)', 'p12 #5', 139.75, 53.54, w=12.1, hgt=19.69, opening={'w': 13.0, 'hgt': 5.6}, style='usb_a vertical', label='1'))
rear.append(R('rear.master1_r', 'socket', 'MASTER 1 R (XLR balanced)', 'p13 #11', 114.20, 26.60, dia=22.0, style='xlr_male', label='R', flange={'w': 17.04, 'hgt': 17.75}))
rear.append(R('rear.master1_l', 'socket', 'MASTER 1 L (XLR balanced)', 'p13 #11', 140.20, 26.60, dia=22.0, style='xlr_male', label='L', flange={'w': 17.04, 'hgt': 17.75}))
rear.append(R('rear.kensington', 'socket', 'Kensington security slot', 'p13 #6', 163.0, 48.6, w=3.0, hgt=7.0, style='kensington'))
rear.append(R('rear.booth_r', 'socket', 'BOOTH R (1/4" TRS balanced)', 'p13 #12', 168.16, 20.61, dia=17.0, style='jack_6_35 hex', label='R'))
rear.append(R('rear.booth_l', 'socket', 'BOOTH L (1/4" TRS balanced)', 'p13 #12', 187.18, 20.61, dia=17.0, style='jack_6_35 hex', label='L'))
rear.append(R('rear.mic', 'socket', 'MIC (XLR / 1/4" TRS combo)', 'p13 #7', 221.78, 50.99, dia=21.4, style='combo'))
rear.append(R('rear.aux_l', 'socket', 'AUX L (RCA)', 'p13 #8', 245.18, 56.54, dia=11.5, style='rca_white', label='L'))
rear.append(R('rear.aux_r', 'socket', 'AUX R (RCA)', 'p13 #8', 245.18, 42.54, dia=11.5, style='rca_red', label='R'))
rear.append(R('rear.usb_b', 'socket', 'USB port B (USB-B)', 'p13 #13', 210.78, 19.79, w=12.0, hgt=11.0, opening={'w': 9.05, 'hgt': 8.38}, style='usb_b', label='B'))
rear.append(R('rear.usb_a', 'socket', 'USB port A (USB-B)', 'p13 #13', 238.37, 19.79, w=12.0, hgt=11.0, opening={'w': 9.05, 'hgt': 8.38}, style='usb_b', label='A',
              notes='both computer ports are USB type B (manual p.121), labelled A and B'))
rear_prints = []
def rtxt(xrv, z, t, size=1.9): rear_prints.append({'kind': 'printed_text', 'x': round(MX - xrv, 2), 'x_rear_view': xrv, 'z': z, 'text': t, 'size': size})
def rbar(x0, x1, z0, z1, t): rear_prints.append({'kind': 'printed_box', 'rect_xz_rear_view': [x0, z0, x1, z1], 'color': '#c4c4c6', 'text': t, 'text_color': '#111112'})
def rframe(x0, x1, z0, z1): rear_prints.append({'kind': 'printed_frame', 'rect_xz_rear_view': [x0, z0, x1, z1], 'r': 1.0, 'color': '#c4c4c6'})
for x0, x1, z0, z1, t in ((68.5, 98.0, 67.6, 70.2, 'CH 2'), (100.0, 154.5, 67.6, 70.2, 'CDJ/CONTROLLER'), (176.0, 205.5, 67.6, 70.2, 'CH 1'), (207.5, 231.5, 67.6, 70.2, 'MIC'),
                          (237.0, 253.0, 67.6, 70.2, 'AUX'), (69.0, 99.0, 32.0, 34.6, 'MASTER 2'), (100.0, 155.0, 37.6, 40.2, 'MASTER 1'), (157.5, 199.0, 32.0, 34.6, 'BOOTH'),
                          (203.5, 254.0, 32.0, 34.6, 'USB')):
    rbar(x0, x1, z0, z1, t)
for x0, x1, z0, z1 in ((68.5, 98.0, 34.8, 70.2), (100.0, 154.5, 41.0, 70.2), (176.0, 205.5, 34.8, 70.2), (207.5, 231.5, 34.8, 70.2), (237.0, 253.0, 34.8, 70.2),
                       (69.0, 99.0, 10.0, 34.6), (100.0, 155.0, 10.0, 40.2), (157.5, 199.0, 10.0, 34.6), (203.5, 254.0, 10.0, 34.6)):
    rframe(x0, x1, z0, z1)
for xrv, z, t, s in ((51.0, 74.6, 'SIGNAL', 1.7), (51.0, 72.2, 'GND', 1.7), (158.0, 74.6, 'SIGNAL', 1.7), (158.0, 72.2, 'GND', 1.7), (36.0, 66.6, '⏻', 2.2),
                     (22.0, 64.4, 'OFF', 1.6), (22.0, 60.6, 'ON', 1.6), (16.5, 35.0, 'AC IN', 2.0), (76.3, 64.0, 'PHONO', 1.7), (90.27, 64.0, 'LINE', 1.7),
                     (183.44, 64.0, 'PHONO', 1.7), (197.43, 64.0, 'LINE', 1.7), (83.3, 56.5, 'L', 1.5), (83.3, 42.5, 'R', 1.5), (190.4, 56.5, 'L', 1.5), (190.4, 42.5, 'R', 1.5),
                     (239.5, 56.5, 'L', 1.5), (239.5, 42.5, 'R', 1.5), (76.3, 28.5, 'R', 1.6), (90.3, 28.5, 'L', 1.6), (122.5, 33.5, 'R', 1.6), (131.5, 33.5, 'L', 1.6),
                     (114.05, 65.0, '2', 1.8), (139.75, 65.0, '1', 1.8), (127.0, 49.5, '5V ⎓', 1.5), (127.0, 46.8, '500mA', 1.5), (177.7, 28.0, 'R', 1.6), (196.5, 28.0, 'L', 1.6),
                     (178.0, 11.8, 'BALANCED', 1.7), (219.5, 19.8, 'B', 1.7), (229.5, 19.8, 'A', 1.7), (158.5, 48.6, 'K', 1.8)):
    rtxt(xrv, z, t, s)

# ------------------------------------------------------------------ dossier
pub = lambda v, note=None: V(v, 'pub', SPECS, note)
src_urls = {e['file']: e.get('url') for e in json.load(open(os.path.join(DEV, 'raw/sources.json'))) if e.get('file')}
def link(f, kind, owner, notes):
    return {'url': src_urls.get(f), 'kind': kind, 'owner': owner, 'saved_as': 'raw/' + f, 'notes': notes}

upper_outline = [[2.79, 2.98], [264.22, 2.98], [264.22, 185.79], [216.26, 185.79], [214.09, 186.72], [194.77, 207.09], [192.59, 208.03],
                 [74.42, 208.03], [72.24, 207.09], [52.92, 186.72], [50.74, 185.79], [2.79, 185.79]]
dossier = {
    'schema_version': '1.1', 'id': 'djm-s11', 'generated': datetime.date.today().isoformat(),
    'identity': {
        'brand': 'Pioneer DJ', 'model': 'DJM-S11', 'maker': 'AlphaTheta Corporation (Pioneer DJ brand), Yokohama, Japan',
        'category': 'mixer', 'decks': 4, 'mixer_channels': 2,
        'year_released': V(2020, 'pub', NEWS, 'maker news item "Turn it up to 11: Meet the DJM-S11", 15 October 2020'),
        'item_no': None,
        'naming': 'Show as "in the style of a 2-channel battle mixer"; never as the maker\'s or as affiliated.',
        'variants': [{'model': 'DJM-S11-SE', 'note': 'special edition, same chassis, controls and specifications (the maker\'s spec table is headed "DJM-S11 / DJM-S11-SE"); '
                      'a face plate styled after the 2004 DJM-909 (bonedo: grey-black metallic face plate; Crossfader: special faceplate and an old-school orange boot screen). '
                      'The task brief calls it a white/gold Serato edition; no saved page states those colours (bonedo says grey-black metallic), so the colour is left unconfirmed. Recorded only, not modelled.',
                      'c': 'pub', 'src': NEWS, 'also': [V('limited edition in the classic DJM-909 design with a grey-black metallic face plate', '3p', BON),
                                                        V('special faceplate paying homage to the DJM-909, old school boot screen, costs GBP 90 more', '3p', 'raw/pages/wearecrossfader_review.txt'),
                                                        V('special edition with design cues from the 2004 DJM-909, GBP 1,899 vs GBP 1,809', '3p', 'raw/pages/musicradar_news.txt')]}],
        'sibling': 'DJM-S9 (same width and height, about 5 cm shallower; manual in raw/manuals/SIBLING_DJM-S9_DRI1310A_manual_EN.pdf); DDJ-REV7 shares the effect lever, filter knob and fader knob parts',
        'layout': 'battle mixer: two channel strips either side of a 4.3-inch touch screen, deck-control sections (browse, loop, FX select, pads) at the outside, faders and crossfader at the front',
    },
    'coordinate_system': {
        'units': 'mm', 'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ',
        'front_panel': 'the face toward the DJ: x as on top (from the left end), z up from the desk',
        'rear_panel': 'x as on top; x_rear_view = 267 - x is measured from the left as seen from behind; z up from the desk',
        'left_panel': 'the left end face: y as on top, z up from the desk', 'right_panel': 'the right end face: y as on top, z up from the desk',
        'heights': 'h is height above the surface a control stands on; base_z lifts controls on the raised glossy upper panel (2.3 mm) and the screen pod (3.0 mm) above the 87.48 mm top plate',
        'note': 'Top face is 267.0 x 423.93 mm; the published depth 452.2 mm includes the front guards (10.7 mm) and the rear SIGNAL GND nuts (12.56 mm); the drawing sums to 447.2 mm.',
    },
    'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party', 'drw': 'measured on the maker\'s to-scale vector drawing in the manual (DRI1653B p.10 top, p.11 front, p.12 rear; scaled so the width is the published 267.0 mm)',
                        'photo': 'measured on a maker render or photo scaled by a published size', 'est': 'estimate', 'mem': 'model memory, not checked'},
    'body': {
        'published': {'width_mm': pub(267.0), 'depth_mm': pub(452.2), 'height_mm': pub(107.9), 'weight_kg': pub(5.2, '11.46 lbs'),
                      'also': [V('267 x 452.2 x 107.9 mm, 5.2 kg / 11.46 lbs', 'pub', NEWS), V('267 x 452.2 x 107.9 mm, 5.2 kg (11.5 lbs); 10.5 x 17.8 x 4.2 in', 'pub', P119),
                               V('452,2 mm deep, 267 mm wide, 107,9 mm high, 5,2 kg', '3p', BON)],
                      'conflicts': ['Depth: published 452.2 mm; the top drawing (p.10) scaled to 267 mm gives 447.2 mm from the front guards to the rear SIGNAL GND nuts (-1.1 %). The front and rear elevations agree with the published height to 0.16 %, so the drawing is not mis-scaled; the 5 mm is probably a cable or the power switch guard not drawn, or a rounded figure. Recorded side by side.',
                                    'Height in inches: 4.25 in (maker web) vs 4.2 in (manual p.119, rounded); Equipboard 4.24 in; Digital DJ Tips 107 mm.',
                                    'Weight: 11.46 lbs (maker web) vs 11.5 lbs (manual, rounded); Equipboard 11.4 lbs.',
                                    'Pads: bonedo writes "220 mm high and 260 mm wide" (22 x 26 mm meant); the drawing gives caps 24.96 x 20.95 mm in 27.25 x 23.30 mm openings.']},
        'measured': {
            'top_face_width_mm': V(267.0, 'drw', P10, 'outline 184.26 pt; scale 1.44904 mm/pt from the published width'),
            'top_face_depth_mm': V(423.93, 'drw', P10, 'outline 292.55 pt x 1.44904; maker top render gives 423.95 (6.7154 px/mm)'),
            'overall_depth_mm': V(447.2, 'drw', P10, 'front guards (10.7) + top face + rear SIGNAL GND nuts (12.56); published 452.2'),
            'top_face_above_desk_mm': V(TOP, 'drw', P11, 'top plate z 85.48-87.48 in the front elevation'),
            'upper_panel_above_desk_mm': V(89.78, 'drw', P11, 'glossy upper panel'),
            'pod_above_desk_mm': V(90.47, 'drw', P11, 'screen pod'),
            'overall_height_mm': V(108.07, 'drw', P11, 'front outline 419.545 pt wide scaled to 267 mm: 108.07 mm to the BROWSE knob tops (published 107.9, +0.16 %)'),
            'underside_above_desk_mm': V(FOOT, 'drw', P11, 'feet z 0-4'),
            'tallest_part_above_top_mm': V(20.59, 'drw', P11, 'BROWSE knobs (18.3 above the glossy panel)'),
            'end_chamfer': {'vertical_to_z': 13.9, 'bottom_inset_mm': 9.6, 'at_z': FOOT, 'wall_inset_mm': 1.04, 'wall_top_z': 85.48, 'c': 'drw', 'src': P11,
                            'note': 'end walls stand 1.04 mm inside the top plate edge, run vertical down to z 13.9, then chamfer in to 9.6 mm at the underside (front and rear elevations)'},
            'scale_checks': ['Drawing p.10 scaled to 267.0 mm wide gives a 423.93 mm deep top face; the orthographic maker top render (6.7154 px/mm from the width) gives 423.95 mm.',
                             'Front elevation p.11 scaled to 267.0 mm gives 108.07 mm height (published 107.9, +0.16 %); rear p.12 the same within 0.01 mm.',
                             'Screen window 53.13 x 95.09 mm: diagonal 108.9 mm = 4.29 in (published 4.3 in).',
                             'Mixer channel 2 = 267 - x of channel 1 (TRIM 193.0 vs 193.0); right deck section = left + 208.88 mm (input selector 237.25 vs 237.25).',
                             'Hough circle fit on the render: knob centres within 0.3 mm of the drawing (e.g. TRIM 73.79/19.58 vs 74.0/19.8, BOOTH 113.84/19.58 vs 113.98/19.9).',
                             'Overall depth 447.2 mm vs published 452.2 mm (-1.1 %): see conflicts.']},
        'silhouette_top': {'shape': 'rectangle', 'corner_radius_mm': V(3.0, 'drw', P10), 'outline_mm': [[0, 0], [267.0, 0], [267.0, 423.93], [0, 423.93]],
                           'extras': 'front guards stand 10.7 mm proud of the front face at both ends; rear SIGNAL GND nuts 12.56 mm behind the rear face'},
        'modules': [
            {'id': 'lower_panel', 'rect': [0.0, 0.0, 267.0, 423.93], 'color': '#121213', 'note': 'replaceable matte black aluminium fader panel (bonedo; AVLGEAR DNB1278 fader panel) = the top plate'},
            {'id': 'upper_panel', 'rect': [2.79, 2.98, 264.22, 208.03], 'color': None, 'outline_ref': 'upper_panel_outline', 'raise_mm': UP,
             'note': 'gloss black "glass look" upper panel (bonedo), raised 2.3 mm; polygon in upper_panel_outline; drawn by model/extra.js'},
            {'id': 'screen_pod', 'rect': [92.21, 2.98, 174.79, 140.9], 'r': 4.0, 'color': None, 'raise_mm': POD, 'edge_chamfer_mm': 0.81, 'edge_color': '#8c8c8f',
             'note': 'screen housing with BOOTH / MASTER on top; grey chamfered edge in the render; drawn by model/extra.js'}],
        'upper_panel_outline': {'c': 'drw', 'src': P10, 'points': upper_outline, 'seam_offset_mm': 0.5, 'color': '#09090a', 'finish': 'gloss'},
        'seams': [],
        'end_caps': None,
        'front_guards': [{'side': 'left', 'x0': 10.65, 'x1': 24.96, 'tip_w': 8.1, 'protrude': 10.7, 'z0': 13.0, 'z1': 80.0, 'color': '#1a1a1b', 'c': 'drw', 'src': P11,
                          'note': 'rubber-look guards protecting the front panel; "do not stand the unit on the guards" (manual p.11)'},
                         {'side': 'right', 'x0': 242.04, 'x1': 256.35, 'tip_w': 8.1, 'protrude': 10.7, 'z0': 13.0, 'z1': 80.0, 'color': '#1a1a1b', 'c': 'drw', 'src': P11}],
        'side_grooves': [{'face': f, 'y0': 14.2, 'y1': 410.5, 'z0': z0, 'z1': z1, 'depth_mm': 0.6, 'c': 'photo', 'src': SIDEP} for f in ('left', 'right') for z0, z1 in ((49.5, 64.3), (23.0, 36.3))],
        'side_screws': [{'face': f, 'y': y, 'z': 56.9, 'dia': 4.5, 'c': 'photo', 'src': SIDEP} for f in ('left', 'right') for y in (97.4, 234.5, 351.3)],
        'feet': {'count': 4, 'shape': 'square rubber feet on bosses', 'size_mm': V([20.0, 20.0], 'est', P11, 'width 20 mm along x from the front and rear elevations; depth unknown'),
                 'height_mm': V(FOOT, 'drw', P11), 'centres_mm': [{'x': 33.5, 'y': 30.0}, {'x': 233.5, 'y': 30.0}, {'x': 33.5, 'y': 394.0}, {'x': 233.5, 'y': 394.0}],
                 'conf': {'pos': 'est', 'tol_mm': {'pos': 15.0}}, 'src': P11, 'note': 'x from the elevations (x 23.5-43.5 and 223.5-243.5); y positions are a guess (no underside photo found)'},
        'underside': None,
        'side_insets': [],
        'top_plate_finish': 'gloss black upper panel, matte black aluminium lower (fader) panel, screen pod with a grey chamfered edge; white legends; grey print boxes with dark text',
        'engine': {'body_color': '#151516', 'face_color': '#1a1a1b', 'top_color': '#121213', 'legend_color': '#ececee', 'legend_dim_color': '#b4b4b8',
                   'top_roughness': 0.62, 'top_metalness': 0.2, 'body_roughness': 0.78, 'top_plate_mm': 2.0, 'top_plate_color': '#141415'},
    },
    'materials': [
        {'part': 'housing', 'material': V('screwed-on plastic body over the chassis', '3p', BON, '"angeschraubter Plastikbody"'), 'finish': 'matte black, two racetrack grooves on each end', 'color': '#151516'},
        {'part': 'upper panel', 'material': V('high-gloss "glass look" panel', '3p', BON), 'finish': 'gloss black', 'color': '#09090a'},
        {'part': 'lower panel', 'material': V('replaceable matte black aluminium plate', '3p', BON), 'finish': 'matte black', 'color': '#121213'},
        {'part': 'screen pod', 'material': V('plastic housing', 'est'), 'finish': 'gloss black top, grey chamfered edge (render)', 'color': '#0c0c0d'},
        {'part': 'knobs', 'material': V('plastic, knurled', 'photo', TOPR), 'finish': 'black with white pointer; TRIM grey cap; FILTER chrome', 'color': '#151517'},
        {'part': 'fader caps', 'material': V('chrome-plated plastic', 'photo', TOPR), 'finish': 'chrome', 'color': '#c4c6ca'},
        {'part': 'pads', 'material': V('rubber, RGB lit', 'pub', SPECS, '8 pads per side, "bigger"'), 'finish': 'translucent; white when unlit', 'color': 'RGB'},
        {'part': 'keys', 'material': V('rubber or plastic caps with lit frames', 'photo', TOPR), 'finish': 'dark faces with coloured lit frames and legends; grey unlit caps for BACK / LOAD / TAP / SHIFT', 'color': '#141416'},
        {'part': 'front guards', 'material': V('plastic or rubber', 'est'), 'finish': 'matte black', 'color': '#1a1a1b'},
    ],
    'specs': {
        'software': [V('Serato DJ Pro (hardware unlock)', 'pub', SPECS), V('rekordbox (hardware unlock)', 'pub', SPECS)],
        'decks': V('4 (deck 3/4 control from the touch screen)', 'pub', NEWS), 'channels': 2,
        'screen': V('4.3-inch touch screen', 'pub', SPECS),
        'pads': V('16 RGB performance pads, 8 per side, bigger than the predecessor', 'pub', SPECS),
        'faders': {'crossfader': V('MAGVEL FADER PRO (magnetic), 30 % more vertical rigidity', 'pub', SPECS), 'channel_scale_mm': V(38.4, 'drw', P10, '11 printed lines over 38.37 mm; slot 50.22 mm'),
                   'crossfader_scale_mm': V(43.9, 'drw', P10), 'cue_fader': V('headphones cue fader CH1 / CH2', 'drw', P10)},
        'fx': V('22 Beat FX, SMOOTH ECHO, 6 BEAT FX SELECT + 6 SOFTWARE FX SELECT keys, 2 effect levers, LEVEL/DEPTH', 'pub', SPECS),
        'usb': V('dual USB-A hub (CDJ/CONTROLLER 1/2, 5 V 500 mA) and 2 USB-B ports for two computers', 'pub', MAN + '#page=121'),
        'audio': {'sample_rate': V('48 kHz', 'pub', P119), 'master_da': V('32 bit', 'pub', P119), 'ad': V('24 bit', 'pub', P119), 'mixing': V('64-bit', 'pub', SPECS),
                  'frequency_response': V('20 Hz to 20 kHz (USB, LINE, MIC, AUX)', 'pub', P119),
                  'snr_db': V('USB 115, LINE 105, PHONO 90, MIC 80, AUX 90', 'pub', P119), 'thd': V('USB 0.003 %, LINE 0.005 %', 'pub', P119),
                  'inputs': V('LINE -12 dBu / 47 kohm; PHONO -52 dBu / 47 kohm; MIC -57 dBu / 3.3 kohm; AUX -12 dBu / 47 kohm', 'pub', P119),
                  'outputs': V('MASTER 1 +25 dBu rated / 10 kohm; MASTER 2 +21 dBu; BOOTH +6 dBu (+25 rated); PHONES +8 dBu / 32 ohm', 'pub', MAN + '#page=120'),
                  'crosstalk_db': V('LINE 82', 'pub', MAN + '#page=120'),
                  'eq': V('ISO -inf to +6 dB, EQ -26 to +6 dB at 20 kHz / 1 kHz / 20 Hz', 'pub', MAN + '#page=120'), 'mic_eq': V('HI / LOW -12 to +12 dB at 10 kHz / 100 Hz', 'pub', MAN + '#page=120')},
        'power': {'spec': V('AC 100 V 50/60 Hz (region), 30 W', 'pub', NEWS)},
        'price': V('USD 2,269', 'pub', SPECS),
    },
    'io': [{'panel': c.get('surface'), 'id': c['id'], 'type': c['style'] if c['type'] in ('socket', 'terminal') else c['type'], 'role': c['name'], 'count': 1}
           for c in front + rear if c['type'] in ('socket', 'terminal', 'switch')],
    'top_panel': {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': top_prints,
                  'wells': [],
                  'print_source': 'legends from the maker top render text and the drawing\'s print boxes, redrawn as our own type; brand_mark zones left blank'},
    'left_panel': {'size_mm': [D, TOP], 'controls': [], 'prints': [], 'note': 'plain end wall with two racetrack grooves and three screws (body.side_grooves, body.side_screws)'},
    'right_panel': {'size_mm': [D, TOP], 'controls': [], 'prints': [], 'note': 'as the left end'},
    'front_panel': {'size_mm': [W, TOP], 'controls': front, 'prints': front_prints},
    'rear_panel': {'size_mm': [W, TOP], 'controls': rear, 'prints': rear_prints},
    'internals': {
        'known': ['Parts list (AVLGEAR, compiled from listings): MAIN DWX4616, LCD DWX4434, touch screen DSX1149, LCDB DWX4420, PADB DWX4419, LVMT (level meter) DWX4423, INPUT DWX4428, USBA DWX4421, SPVR DWX4422, HPAMP DWX4429, HPJK DWX4426, FRVR DWX4425, C1FD DWX4416, C2FD DWX4417, CRFD DWX4418, HPFD DWX4427, MCSW DWX4432, PNLB DWX4424, PNLL DWX4431, PNLR DWX4430, TAPB DWX4433; top panel (mixer) DEA1105; fader panel DNB1278; crossfader slider DEA1107; crossfader lever DNH3211.',
                  'Flex cables named: MAIN-LCDB 60-pin DDD1976, MAIN-INPUT 29-pin DDD1974, PNLB-PADB 31-pin DDD1701, PADB-LVMT 23-pin DDD1975, MAIN-MOUT 23-pin DDD1694, MAIN-PNLA 39-pin DDD1803.',
                  'Bop DJ spares pages carry service exploded-view line drawings of the MAIN (DWX4616) and PNLB (DWX4424) boards (raw/internals).',
                  'Manual pp.113-116 show the crossfader bumper replacement with the aluminium fader panel removed.'],
        'not_known': ['chassis material and wall thickness', 'screw count and underside layout', 'feet positions in y', 'board outlines and positions'],
        'src': [AVL, 'raw/pages/bopdj_part_DWX4616_Main-Assy-PCB.txt', 'raw/pages/bopdj_part_DWX4424_PNLB-PCB.txt', MAN],
        'photos': ['raw/internals/bopdj_part_DWX4616_Main-Assy-PCB.jpg', 'raw/internals/bopdj_part_DWX4424_PNLB-PCB.png', 'raw/internals/avlgear_part_DEA1107.jpg', 'raw/internals/avlgear_part_DWX4432.jpg'],
    },
    'models_3d': {'exact': None, 'nearest': [{'name': 'Pioneer DJM-S11 Mixer (Sketchfab, by DDman1000)', 'downloadable': False, 'used': False, 'note': 'recorded only; never imported, converted or traced'}],
                  'searched': ['Sketchfab, GrabCAD, Thingiverse (collecting run); CGTrader and TurboSquid blocked'], 'technique_refs': 'see /mnt/project-files/gear-builder/refs3d/TECHNIQUES.md'},
    'reference_files': json.load(open(os.path.join(DEV, 'raw/sources.json'))),
    'reference_links': [
        link('pages/pioneerdj_djm-s11_specs.txt', 'page', 'maker', '267 W x 107.9 H x 452.2 D mm, 5.2 kg / 11.46 lbs; 4.3-inch touch screen; 22 Beat FX; 8 pads per side; MAGVEL FADER PRO; dual USB-A hub; 32-bit DAC, 64-bit mixing; USD 2,269'),
        link('pages/pioneerdj_news_launch.txt', 'news', 'maker', '15 October 2020 launch; spec table "DJM-S11 / DJM-S11-SE"; SE inherits style elements from the 2004 DJM-909; 267 x 452.2 x 107.9 mm'),
        link('pages/bonedo_test.txt', 'review', 'bonedo', '452,2 x 267 x 107,9 mm, 5,2 kg; matte black replaceable aluminium mixer plate; glass-look upper half; screwed-on plastic body; pads "220 x 260 mm" (22 x 26 meant); SE with grey-black metallic face plate'),
        link('pages/wearecrossfader_review.txt', 'review', 'Crossfader', 'DJM-S11 SE: special faceplate after the DJM-909, old-school orange boot screen'),
        link('pages/avlgear_djm-s11_parts-list.txt', 'parts', 'AVLGEAR', 'service part numbers (boards, knobs, buttons, panels, flex cables)'),
        link('pages/djtechtools_review.txt', 'review', 'DJ TechTools', 'real-unit photos (rear, screen, pads, FX section)'),
        link('pages/serato_hardware_pioneer-djm-s11.txt', 'page', 'Serato', 'hardware page; top, front and rear photos'),
    ],
    'gaps': ['No underside photo or drawing: feet y positions and depth are estimates; feet x come from the elevations.',
             'No end (side) drawing: end-wall grooves and screws are placed from one real side photo (bonedo, about 3 mm).',
             'Effect lever, input selector and LEVEL/DEPTH heights are hidden in both elevations (estimated).',
             'Crossfader cap height is not visible in any elevation (taken as the channel fader caps).',
             'Depth: drawing 447.2 mm vs published 452.2 mm (-1.1 %), not resolved.',
             'Pad, key, meter and screen colours are as rendered by the maker (software sets them); the screen content is our own.',
             'No service manual (exploded view behind a download form), no teardown, no FCC filing.',
             'No 3D model was used.'],
}

out = os.path.join(DEV, 'dossier.json')
json.dump(dossier, open(out, 'w'), indent=1, ensure_ascii=False)
n = {'top': len(controls), 'front': len(front), 'rear': len(rear), 'prints': len(top_prints)}
print('wrote', out, n)
