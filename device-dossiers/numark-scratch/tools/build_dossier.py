"""Write dossier.json for numark-scratch from the measured values.
Measuring source: User Guide v1.2 p.5 top drawing (vector), p.7 front and p.8 rear elevations (vector); maker renders for colours, legends,
screws, rear prints; real photos for feet and underside.  usage: python3 -I tools/build_dossier.py <device folder>
Top positions are mm from the rear-left corner of the top face (x right, y toward the DJ)."""
import json, sys, os, datetime, math

DEV = sys.argv[1] if len(sys.argv) > 1 else '.'
MAN = 'raw/manuals/Scratch_-_User_Guide_-_v1.2.pdf'
P5, P6, P7, P8, P49 = (MAN + '#page=%d' % n for n in (5, 6, 7, 8, 49))
GC00 = 'raw/photos-retailer/guitarcenter_L59093000000000-00-2000x2000.jpg'
ORTHO = 'raw/photos-official/numark_SCRATCH_ortho_2400x1500.jpg'
FRONTR = 'raw/photos-official/numark_SCRATCH_front_2400x1500.jpg'
REARR = 'raw/photos-official/numark_SCRATCH_rear_2400x1500.jpg'
UNDER = 'raw/photos-retailer/thomann_468036_09_14232348_800.jpg'
THFRONT = 'raw/photos-retailer/thomann_468036_11_14232358_800.jpg'
B09 = 'raw/photos-other/bonedo_09_Numark_Scratch.jpg'
HATCH = 'raw/internals/bonedo_18_Numark_Scratch_underside-hatch.jpg'
PROD = 'raw/pages/numark_product_page.txt'
PRESS = 'raw/pages/numark_press-release_2019-06-13.txt'
BON = 'raw/pages/bonedo_test_de.txt'
MF = 'raw/pages/musiciansfriend_product.txt'
DDJT = 'raw/pages/digitaldjtips_review.txt'
THO = 'raw/pages/thomann_uk_product.txt'
MANTXT = 'raw/pages/manual_v1.2_fulltext.txt'
CAL = 'raw/pages/numark-support_crossfader-calibration.txt'
SER = 'raw/pages/serato_hardware_page.txt'

K = 0.849304                     # mm per pt on p.5 (body outline 287.40 pt = published width 244.09 mm)
X0, Y0 = 54.24, 114.6            # top-left corner of the body outline on p.5 (pt)
W, D = 244.09, 306.21            # top face from p.5
TOP, FOOT = 87.93, 3.53          # top plate surface and underside above the desk (p.7 / p.8 elevations)
CX = 122.05                      # centre line; channel 2 mirrors channel 1 about it
px = lambda x: round((x - X0) * K, 2)
py = lambda y: round((y - Y0) * K, 2)

def V(v, c, src=None, note=None):
    o = {'v': v, 'c': c, 'src': src}
    if note: o['note'] = note
    return o

def conf(pos='drw', size='drw', h='drw', tp=0.3, ts=0.3, th=0.8):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}

def C(id, section, type, name, ref, x, y, src=P5, cf=None, **kw):
    o = {'id': id, 'section': section, 'type': type, 'name': name, 'manual_ref': ref, 'x': round(x, 2), 'y': round(y, 2)}
    o.update(kw); o['surface'] = 'top'; o['conf'] = cf or conf(); o['src'] = src
    return o

RED, REDCAP, WHITE = '#ff4b4e', '#2a0b0b', '#f2f2f4'
KH, KH_M, FH = 20.9, 20.35, 21.2      # knob heights above the plate (p.7): channel / mic / headphone columns, master row and FX, FILTER
KNOTE = 'black rubberised knob with a white pointer (bonedo: all knobs rubberised except FILTER, metal shafts); skirt 12.33 mm, body 10.40, cap 8.2 (p.5 circles)'

def knob(id, sec, name, ref, xpt, ypt, h=KH, grey=False, **kw):
    st = 'knob_pointer cap' if grey else 'knob_pointer'
    extra = {'body_color': '#5d5d60', 'cap_color': '#8e8e91'} if grey else {}
    extra.update(kw)
    return C(id, sec, 'knob', name, ref, px(xpt), py(ypt), dia=10.4, skirt_dia=12.33, h=h, style=st, angle_deg=0,
             cf=conf(h='drw', th=1.0), notes=KNOTE + ('; EQ knobs are grey (render and real photos)' if grey else ''), **extra)

controls = []
# ------------------------------------------------------------------ master / mic / headphones row
controls.append(knob('master.booth', 'master', 'Booth level', 'p6 #2', 179.07, 153.36, h=KH_M))
controls.append(knob('master.master', 'master', 'Master level', 'p6 #1', 216.81, 153.36, h=KH_M))
controls.append(knob('mic.tone', 'mic', 'Mic TONE (LO - HI)', 'p6 #18', 100.71, 168.06))
controls.append(knob('mic.level', 'mic', 'Mic level', 'p6 #17', 100.71, 197.58))
controls.append(knob('headphones.mix', 'headphones', 'Cue MIX (CUE - PGM)', 'p6 #16', 295.17, 168.06))
controls.append(knob('headphones.gain', 'headphones', 'Cue GAIN (headphone level)', 'p6 #15', 295.17, 197.58))

# ------------------------------------------------------------------ channel strips (2 = mirror of 1 about x 197.94 pt)
for ch, xs, xe in ((1, 141.57, (141.57, 141.57, 141.63)), (2, 254.25, (254.19, 254.19, 254.25))):
    s = 'channel_%d' % ch; k = lambda id: '%s.%s' % (s, id)
    sel_x = 122.76 if ch == 1 else 273.09
    controls.append(C(k('input_select'), s, 'switch', 'Deck input selector, channel %d (LINE/PHONO - PC)' % ch, 'p6 #3', px(sel_x), py(153.24),
                      w=4.4, d=8.97, h=1.6, shape='slide', style='slide', position=0, ball={'dia': 4.4, 'color': '#d6d6d8'},
                      slot={'w': 6.42, 'd': 8.97}, function='up: LINE/PHONO (rear RCA); down: PC (USB channel)',
                      cf=conf(h='est', th=1.0), notes='recessed 2-position slide with a light ball-shaped lever in a 6.42 x 8.97 mm oval (bonedo: "versenkter Schalter"); '
                      'the drawing shows it at PC, the maker render at LINE/PHONO (render state used)'))
    controls.append(knob(k('gain'), s, 'GAIN, channel %d' % ch, 'p6 #4', xs, 153.36))
    controls.append(knob(k('eq_treble'), s, 'EQ TREBLE, channel %d' % ch, 'p6 #5', xe[0], 182.82, grey=True))
    controls.append(knob(k('eq_mid'), s, 'EQ MID, channel %d' % ch, 'p6 #6', xe[1], 212.22, grey=True))
    controls.append(knob(k('eq_bass'), s, 'EQ BASS, channel %d' % ch, 'p6 #7', xe[2], 241.74, grey=True))
    fx_ = 100.71 if ch == 1 else 295.17
    controls.append(C(k('filter'), s, 'knob', 'FILTER, channel %d (LO - HI)' % ch, 'p6 #8', px(fx_), py(241.89), dia=15.8, skirt_dia=18.8, h=FH,
                      style='knob_pointer chrome', cap_color='#a4a4a8', angle_deg=0, cf=conf(h='drw', th=1.0),
                      notes='large knob: brushed metal top (15.8) in a black knurled skirt (18.8) (p.5 circles 22.14 / 18.6 pt); the only knob that is not rubberised (bonedo); '
                      'top 21.2 mm above the plate in the front elevation (p.7)'))
    controls.append(C(k('loop'), s, 'encoder', 'LOOP knob, channel %d (push: auto-loop; SHIFT: browse / load)' % ch, 'p7 #26', px(fx_), py(288.69),
                      dia=10.1, skirt_dia=12.03, h=17.0, style='encoder', cf=conf(h='est', th=3.0),
                      notes='endless push encoder, black knurled with a plain top (no pointer); 12.03 / 10.1 mm circles on p.5; hidden behind FILTER in both elevations: height estimated from photos'))
    hx0, hx1 = (129.24, 153.9) if ch == 1 else (241.98, 266.64)
    controls.append(C(k('fx_paddle'), s, 'paddle_lever', 'Effects toggle (paddle), channel %d (HOLD / off / ON)' % ch, 'p7 #24', px((hx0 + hx1) / 2), py(275.82),
                      w=14.98, d=9.99, h=12.0, cap={'color': '#c9c9cc'}, shape='paddle', style='paddle_lever',
                      housing={'rect': [px(hx0), py(265.98), px(hx1), py(302.88)], 'inner': [px(hx0 + 1.98), py(268.56), px(hx1 - 1.92), py(300.36)],
                               'frame_h': 2.5, 'frame_color': '#141416', 'well_color': '#2a2a2d'},
                      function='up: latched (HOLD); centre: off; pulled down (toward the DJ): momentary ON, springs back (manual p.7)',
                      cf=conf(h='est', th=4.0), notes='chrome lever face 14.98 x 9.99 mm drawn at the rear half of the housing (p.5); raised black frame 20.94 x 31.34 '
                      'around an opening 17.63 x 27.01; lever height hidden behind the channel fader cap in the front elevation (<= 17.3): 12 mm estimated from photos'))
    controls.append(C(k('cue'), s, 'button', 'PFL / CUE, channel %d' % ch, 'p6 #14', px(100.65 if ch == 1 else 295.11), py(360.54),
                      dia=6.27, h=2.5, style='round', cap_color='#1a0707', cap_icon='headphones', light=RED, ring={'outer_dia': 9.02, 'inner_dia': 6.6, 'color': RED},
                      cf=conf(h='est', th=1.0), notes='red lit ring 9.02 mm (p.5 circle 10.62 pt) round a 6.27 mm cap with a headphone icon'))
    fxc = 141.63 if ch == 1 else 254.25
    controls.append(C(k('fader'), s, 'channel_fader', 'Channel fader %d' % ch, 'p6 #9', px(fxc), 229.5,
                      slot={'x': px(fxc), 'y0': 205.2, 'y1': 257.23, 'w': 3.0}, travel_mm=45,
                      cap={'w': 19.26, 'd': 8.97, 'h': 17.26, 'color': '#121214', 'finish': 'satin', 'shape': 'flat', 'line': False,
                           'top_plate': {'w': 15.0, 'd': 7.6, 'color': '#8e8e92'}},
                      h=17.26, shape='slot', style='channel_fader', orientation='vertical', function='channel volume',
                      cf=conf(pos='photo', h='drw', tp=1.0, th=0.8),
                      notes='cap 19.26 x 8.97 (p.5) on a stem, cap underside 2.1 mm and top 17.26 mm above the plate (p.7 front elevation); black with a chrome top (render, photos); '
                      'drawn at the top of its travel on p.5, placed at mid travel as in the maker render; slot 3.0 mm wide, 52 mm long; 45 mm travel (bonedo)'))
# ------------------------------------------------------------------ meter
controls.append(C('master.level_meter', 'master', 'led_meter', 'VU meters (channel 1, master L / R, channel 2)', 'p6 #13', 122.05, py(203.85),
                  w=40.0, d=36.0, leds={'count': 5, 'pitch': 7.0, 'y0': py(187.38), 'w': 2.12, 'd': 5.1, 'shape': 'rect',
                                        'columns': [px(177.33), px(189.06), px(206.79), px(218.55)],
                                        'colors': [WHITE, RED, RED, RED, RED], 'lit': 5, 'scale_db': [0, -3, -6, -12, -24]},
                  style='led_meter', orientation='vertical', cf=conf(h='est', th=0.3),
                  notes='4 columns of 5 LEDs (2.1 x 5.1 mm, pitch 7.0) in grey-framed windows 5.0 x 36.0 mm; top LED white, others red, all lit as in the maker render'))

# ------------------------------------------------------------------ FX section
controls.append(C('fx.mix', 'fx', 'knob', 'FX MIX (DRY - WET)', 'p7 #25', px(197.94), py(252.09), dia=10.4, skirt_dia=12.33, h=KH_M, style='knob_pointer',
                  angle_deg=0, cf=conf(h='drw', th=1.0), notes=KNOTE + '; thick printed arc DRY - WET round it'))
for i, (t, nm) in enumerate((('ECHO', 'Echo'), ('DELAY', 'Delay'), ('FLANGER', 'Flanger'), ('REVERB', 'Reverb'), ('V. ECHO', 'Version Echo'), ('PHASER', 'Phaser'))):
    r, c = divmod(i, 3)
    controls.append(C('fx.select_%d' % (i + 1), 'fx', 'button', 'Software FX select: %s' % nm, 'p7 #23', px((176.73, 197.94, 219.15)[c]), py((281.7, 295.8)[r]),
                      w=14.63, d=8.66, h=2.5, hole={'w': 15.2, 'd': 9.2}, corner_r=1.2, shape='rounded_rect', style='framed', light='#ff5a52', cap_color=REDCAP,
                      cap_text=t, cf=conf(h='est', th=1.0), notes='red-framed lit key (outer 14.63 x 8.66, cap 12.18 x 6.17 on p.5); MIDI only (bonedo); dim when not selected (manual)'))

# ------------------------------------------------------------------ pads and pad section
for i, xx in enumerate((87.78, 114.87, 141.99, 169.05, 226.77, 253.89, 281.01, 308.10)):
    side = 1 if i < 4 else 2
    controls.append(C('pads.pad_%d_%d' % (side, i % 4 + 1), 'pads', 'performance_pad', 'Performance pad %d, deck %d' % (i % 4 + 1, side), 'p6 #19', px(xx), py(326.43),
                      w=18.80, d=16.87, h=2.5, corner_r=1.3, style='pad_rgb', light=RED, photo_color='#ff5f62', hole={'w': 19.4, 'd': 17.4},
                      cf=conf(h='drw', th=0.6), notes='rubber pad 18.80 x 16.87 (top 17.0 x 14.0) on p.5; 2.5 mm high (p.7); lit red as in the maker render (white when unlit)'))
controls.append(C('pads.mode_leds', 'pads', 'led_meter', 'Pad mode indicators (CUE / SAMPLE / ROLL)', 'p7 #21', 122.05, py(318.72), w=23.85, d=5.2,
                  leds={'count': 1, 'pitch': 1.0, 'y0': py(318.72), 'w': 4.84, 'd': 1.83, 'shape': 'rect', 'columns': [px(189.69), px(197.91), px(206.16)],
                        'colors': ['#ff3b30'], 'lit': 1}, style='led_meter', orientation='vertical', cf=conf(h='est', th=0.3),
                  notes='three LED windows 4.84 x 1.83 in a dark frame 23.85 x 5.2 mm; the lit one shows the mode (all three lit in the render)'))
controls.append(C('pads.pad_mode', 'pads', 'button', 'PAD MODE', 'p7 #20', px(197.91), py(332.91), w=12.79, d=8.82, h=2.5, hole={'w': 13.4, 'd': 9.4}, corner_r=1.2,
                  shape='rounded_rect', style='framed', light='#ff5a52', cap_color=REDCAP, cap_text='PAD\nMODE', cf=conf(h='est', th=1.0)))
controls.append(C('pads.shift', 'pads', 'button', 'SHIFT', 'p7 #22', px(197.91), py(360.57), w=12.79, d=8.82, h=2.5, hole={'w': 13.4, 'd': 9.4}, corner_r=1.2,
                  shape='rounded_rect', style='framed', light='#ff5a52', cap_color=REDCAP, cap_text='SHIFT', cf=conf(h='est', th=1.0)))

# ------------------------------------------------------------------ crossfader section
controls.append(C('crossfader.reverse', 'crossfader', 'switch', 'X-FADER REVERSE (OFF - ON)', 'p6 #12', px(197.91), py(390.36), w=4.4, d=7.6, h=1.6,
                  shape='slide', style='slide', position=1, rotation_deg=90, ball={'dia': 4.43, 'color': '#d6d6d8'}, slot={'w': 5.4, 'd': 7.6},
                  cf=conf(h='est', th=1.0), notes='horizontal 2-position slide with a ball lever; drawn at OFF (left)'))
controls.append(C('crossfader.slope', 'crossfader', 'switch', 'Crossfader SLOPE (smooth - sharp)', 'p6 #11', px(197.91), py(408.03), w=4.4, d=7.6, h=1.6,
                  shape='slide', style='slide', position=1, rotation_deg=90, ball={'dia': 4.43, 'color': '#d6d6d8'}, slot={'w': 5.4, 'd': 7.6},
                  cf=conf(h='est', th=1.0), notes='left: smooth fade (mixing); right: sharp cut (scratching) (manual p.6); drawn at the left'))
controls.append(C('crossfader.crossfader', 'crossfader', 'crossfader', 'Crossfader (mini Innofader)', 'p6 #10', 122.05, 282.79,
                  slot={'y': 282.77, 'x0': 93.98, 'x1': 150.03, 'w': 3.36}, travel_mm=40,
                  cap={'w': 8.97, 'd': 20.03, 'h': 17.0, 'color': '#141416', 'finish': 'satin', 'shape': 'flat', 'line_color': '#f2f2f4'},
                  h=17.0, shape='slot', style='crossfader', orientation='horizontal',
                  mechanism='mini Innofader (replaceable through an underside hatch)', mechanism_src=V('integrierter Mini-Innofader, Service-Klappe mit vier Schrauben', '3p', BON),
                  cf=conf(h='est', th=1.5), notes='cap 8.97 x 20.03 (p.5), black with a white line; height hidden behind the FX knob in the front elevation; '
                  '17.0 mm taken from the real front photo (same height as the channel caps); slot 56.05 mm; end marks 41.5 mm apart (bonedo: 40 mm travel)'))

# ------------------------------------------------------------------ prints on the top
def prints():
    P = []
    def txt(id, cx, cy, text, size=2.0, w=None, color=None, src=P5, **kw):
        ww = w or max(3.0, size * 0.72 * len(text))
        o = {'id': id, 'kind': 'printed_text', 'rect': [round(cx - ww / 2, 2), round(cy - size * 0.8, 2), round(cx + ww / 2, 2), round(cy + size * 0.8, 2)],
             'text': text, 'text_size': size, 'src': src}
        if color: o['color'] = color
        o.update(kw); P.append(o)
    def line(id, x0, y0, x1, y1, t=0.71, src=P5, **kw):  # straight line of thickness t between two points
        L = math.hypot(x1 - x0, y1 - y0); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; a = math.degrees(math.atan2(y1 - y0, x1 - x0))
        o = {'id': id, 'kind': 'printed_line', 'rect': [round(cx - L / 2, 2), round(cy - t / 2, 2), round(cx + L / 2, 2), round(cy + t / 2, 2)], 'src': src}
        if abs(a) > 0.01: o['rot_deg'] = round(a, 2)
        o.update(kw); P.append(o)
    def tick(id, cx, cy, a_deg, r_in, L, t=0.55, src=P5):  # radial tick at canvas angle a (0 = right, 90 = toward the DJ)
        a = math.radians(a_deg); rm = r_in + L / 2; x, y = cx + rm * math.cos(a), cy + rm * math.sin(a)
        P.append({'id': id, 'kind': 'printed_line', 'rect': [round(x - t / 2, 2), round(y - L / 2, 2), round(x + t / 2, 2), round(y + L / 2, 2)], 'rot_deg': round(a_deg - 90, 2), 'src': src})

    # knob end ticks (7 and 5 o'clock, 2.4 mm) and 12 o'clock marks
    for c in controls:
        if c['type'] != 'knob' or c['id'].endswith('filter') or c['id'] == 'fx.mix': continue
        for sgn, nm in ((-1, 'l'), (1, 'r')):
            tick(c['id'] + '.tick_' + nm, c['x'], c['y'], 90 - sgn * 30.4, 5.4, 2.4, 0.5)
        if any(s in c['id'] for s in ('eq_', 'tone')):
            line(c['id'] + '.centre_mark', c['x'], c['y'] - 9.0, c['x'], c['y'] - 6.6, 0.55)
    # legends (word centres from the p.5 glyph clusters)
    T = [('ch1.sel_lp', 58.2, 25.5, 'LINE/PHONO', 2.2, 16.3), ('ch2.sel_lp', 185.9, 25.5, 'LINE/PHONO', 2.2, 16.3), ('ch1.sel_pc', 58.2, 39.9, 'PC', 2.2, None),
         ('ch2.sel_pc', 185.9, 39.9, 'PC', 2.2, None),
         ('ch1.gain', 74.2, 43.9, 'GAIN', 2.3, None), ('booth', 106.0, 43.9, 'BOOTH', 2.3, None), ('master', 138.1, 43.9, 'MASTER', 2.3, None), ('ch2.gain', 169.9, 43.9, 'GAIN', 2.3, None),
         ('tone', 39.4, 56.4, 'TONE', 2.3, None), ('mix', 204.7, 56.3, 'MIX', 2.3, None), ('mic', 39.5, 81.2, 'MIC', 2.3, None), ('hp_gain', 204.6, 81.2, 'GAIN', 2.3, None),
         ('ch1.treble', 74.2, 68.8, 'TREBLE', 2.3, None), ('ch2.treble', 169.8, 68.8, 'TREBLE', 2.3, None), ('ch1.mid', 74.2, 93.7, 'MID', 2.3, None),
         ('ch2.mid', 169.9, 93.7, 'MID', 2.3, None), ('ch1.bass', 74.2, 118.7, 'BASS', 2.3, None), ('ch2.bass', 169.9, 118.7, 'BASS', 2.3, None),
         ('ch1.filter', 39.6, 123.0, 'FILTER', 2.3, None), ('ch2.filter', 204.6, 123.0, 'FILTER', 2.3, None), ('fx', 122.1, 103.7, 'FX', 2.3, None),
         ('fx_select', 122.1, 132.9, 'FX SELECT', 2.3, 13.5), ('ch1.hold', 57.3, 135.0, 'HOLD', 2.3, None), ('ch2.hold', 186.8, 135.0, 'HOLD', 2.3, None),
         ('ch1.on', 58.9, 153.5, 'ON', 2.3, None), ('ch2.on', 185.1, 153.5, 'ON', 2.3, None), ('ch1.loop', 39.5, 157.6, 'LOOP', 2.2, None),
         ('ch2.loop', 204.6, 157.6, 'LOOP', 2.2, None), ('ch1.cue', 39.4, 217.0, 'CUE', 2.3, None), ('ch2.cue', 204.6, 217.0, 'CUE', 2.3, None),
         ('xf_reverse_title', 122.0, 228.0, 'X-FADER', 2.2, None), ('xf_reverse', 122.0, 241.4, 'REVERSE', 2.2, None), ('xf_slope', 122.0, 256.3, 'SLOPE', 2.2, None),
         ('meter_ch1', 104.4, 96.6, '1', 2.3, None), ('meter_master', 122.1, 96.6, 'MASTER', 2.2, None), ('meter_ch2', 139.5, 96.6, '2', 2.3, None)]
    for id, x, y, t, s, w in T: txt('legend.' + id, x, y, t, s, w)
    S = [('ch1.gain_min', 68.2, 41.3, 'MIN'), ('ch1.gain_max', 80.9, 41.3, 'MAX'), ('booth_min', 100.0, 41.3, 'MIN'), ('booth_max', 112.7, 41.3, 'MAX'),
         ('master_min', 132.0, 41.3, 'MIN'), ('master_max', 144.7, 41.3, 'MAX'), ('ch2.gain_min', 163.9, 41.3, 'MIN'), ('ch2.gain_max', 176.5, 41.3, 'MAX'),
         ('tone_lo', 33.5, 53.8, 'LO'), ('tone_hi', 46.1, 53.8, 'HI'), ('mix_cue', 198.3, 53.7, 'CUE'), ('mix_pgm', 210.9, 53.7, 'PGM'),
         ('mic_min', 33.5, 78.6, 'MIN'), ('mic_max', 46.2, 78.6, 'MAX'), ('hp_min', 198.6, 78.6, 'MIN'), ('hp_max', 211.3, 78.6, 'MAX'),
         ('ch1.filter_lo', 30.6, 122.4, 'LO'), ('ch1.filter_hi', 48.4, 122.4, 'HI'), ('ch2.filter_lo', 195.7, 122.4, 'LO'), ('ch2.filter_hi', 213.5, 122.4, 'HI'),
         ('fx_dry', 115.4, 127.3, 'DRY'), ('fx_wet', 129.0, 127.3, 'WET'), ('mode_cue', 115.0, 168.0, 'CUE'), ('mode_sample', 122.1, 168.0, 'SAMPLE'),
         ('mode_roll', 129.4, 168.0, 'ROLL'), ('xf_off', 115.9, 238.2, 'OFF'), ('xf_on', 128.2, 238.2, 'ON')]
    for eq, yy in (('treble', 66.0), ('mid', 91.0), ('bass', 115.9)):
        S += [('ch1.%s_min' % eq, 68.4, yy, '-∞'), ('ch1.%s_max' % eq, 80.7, yy, '+6dB'), ('ch2.%s_min' % eq, 164.0, yy, '-∞'), ('ch2.%s_max' % eq, 176.4, yy, '+6dB')]
    for id, x, y, t in S: txt('legend.' + id, x, y, t, 1.6)
    for i, (db, yy) in enumerate(zip(('0', '-3', '-6', '-12', '-24'), (61.7, 68.8, 75.9, 82.9, 89.9))): txt('legend.meter_db_%d' % i, 122.1, yy, db, 2.0)
    for ch, cx in ((1, 39.47), (2, 204.63)):
        txt('legend.ch%d.loop_minus' % ch, cx - 6.2, 154.5, '–', 2.6); txt('legend.ch%d.loop_plus' % ch, cx + 6.3, 154.5, '+', 2.6)
        P.append({'id': 'legend.ch%d.loop_arc' % ch, 'kind': 'printed_arc', 'centre': [cx, 147.85], 'r': 8.2, 'from_deg': 152.9, 'to_deg': 387.1, 'line_mm': 0.5, 'src': P5,
                  'note': 'thin arc over the LOOP encoder, - and + at its ends'})
    # FX mix arc (thick, DRY to WET)
    P.append({'id': 'legend.fx_arc', 'kind': 'printed_arc', 'centre': [122.05, 116.39], 'r': 9.6, 'from_deg': 119.2, 'to_deg': 420.8, 'line_mm': 0.9, 'src': P5,
              'note': 'thick arc 20.08 mm outer diameter round the FX knob (p.5 filled path)'})
    # filter scales: 28 radial ticks a side, short at the top, long at the bottom, gap at 12 o'clock
    for ch, (cx, cy) in ((1, (39.46, 108.11)), (2, (204.63, 108.11))):
        n = 28
        for i in range(n):
            f = i / (n - 1)  # 0 at the bottom end, 1 near the top
            L = 0.6 + 2.4 * (1 - f) ** 1.5
            for side, a in (('l', 125.0 + f * 140.0), ('r', 55.0 - f * 140.0)):
                tick('legend.ch%d.filter_tick_%s%02d' % (ch, side, i), cx, cy, a, 11.65, round(L, 2), 0.6, src=P5)
    # lines: section dividers, filter bars, stepped line over the pads
    line('line.divider_l', 92.29, 27.98, 92.29, 133.97); line('line.divider_r', 151.80, 27.98, 151.80, 133.97)
    line('line.filter_bar_l', 28.13, 88.31, 50.81, 88.31); line('line.filter_bar_r', 193.28, 88.31, 215.96, 88.31)
    pts = [(18.70, 167.24), (85.33, 167.24), (92.31, 162.61), (151.78, 162.61), (158.71, 167.24), (225.39, 167.24)]
    for i in range(len(pts) - 1): line('line.pads_%d' % i, *pts[i], *pts[i + 1])
    # FX SELECT brackets (thin slanted outlines either side of the title)
    for id, x0, x1 in (('l', 96.36, 113.03), ('r', 131.07, 147.73)):
        P.append({'id': 'line.fx_select_' + id, 'kind': 'printed_frame', 'rect': [x0, 131.93, x1, 133.77], 'r': 0.0, 'line_mm': 0.3, 'src': P5,
                  'note': 'parallelogram outline in the drawing, drawn as a thin rectangle'})
    # channel fader scales: 10 lines each side of the slot, two thicker (0 dB marks)
    ys = [209.18, 214.20, 219.22, 224.24, 229.28, 234.23, 239.22, 244.27, 249.21, 254.23]
    for ch, (a0, a1, b0, b1) in ((1, (63.19, 72.72, 75.72, 85.25)), (2, (158.83, 168.36, 171.37, 180.90))):
        for j, y in enumerate(ys):
            t = 0.71 if y in (219.22, 254.23) else 0.36
            line('line.ch%d.fader_scale_%da' % (ch, j), a0, y, a1, y, t); line('line.ch%d.fader_scale_%db' % (ch, j), b0, y, b1, y, t)
        cx = 74.21 if ch == 1 else 169.89
        P.append({'id': 'legend.ch%d.fader_number' % ch, 'kind': 'printed_frame', 'rect': [cx - 3.72, 262.38, cx + 3.72, 269.82], 'r': 0.6, 'line_mm': 0.45, 'src': P5})
        txt('legend.ch%d.fader_number_text' % ch, cx, 266.1, str(ch), 3.0)
    # crossfader end marks (split around the slot)
    for id, x in (('l', 101.31), ('r', 142.81)):
        line('line.xf_end_%s_a' % id, x, 272.27, x, 280.6, 0.36); line('line.xf_end_%s_b' % id, x, 284.95, x, 293.27, 0.36)
    # switch brackets and slope icons
    for yb in (234.1, 249.1):
        line('line.sw_bracket_l_%d' % yb, 115.7, yb, 115.7, yb + 2.4, 0.3); line('line.sw_bracket_lt_%d' % yb, 115.7, yb, 117.5, yb, 0.3)
        line('line.sw_bracket_r_%d' % yb, 128.4, yb, 128.4, yb + 2.4, 0.3); line('line.sw_bracket_rt_%d' % yb, 126.6, yb, 128.4, yb, 0.3)
    P.append({'id': 'icon.slope_smooth', 'kind': 'printed_icon', 'rect': [113.8, 252.25, 117.8, 254.15], 'r': 0.9, 'line_mm': 0.3, 'src': P5, 'note': 'smooth curve icon'})
    P.append({'id': 'icon.slope_sharp', 'kind': 'printed_icon', 'rect': [126.2, 252.25, 130.2, 254.15], 'r': 0.15, 'line_mm': 0.3, 'src': P5, 'note': 'sharp cut icon'})
    # headphone icon and bar beside the cue MIX / GAIN knobs
    P.append({'id': 'icon.headphones', 'kind': 'printed_icon', 'icon': 'headphones', 'rect': [213.5, 58.9, 216.9, 62.3], 'src': GC00})
    line('line.hp_bar', 204.6, 59.35, 204.6, 61.65, 0.45)
    # meter windows, frames and dividers
    for i, x in enumerate((104.54, 114.50, 129.56, 139.55)):
        P.append({'id': 'meter.window_%d' % i, 'kind': 'recess', 'rect': [x - 2.5, 57.79, x + 2.5, 93.81], 'r': 0.4, 'color': '#09090a', 'src': P5})
        P.append({'id': 'meter.frame_%d' % i, 'kind': 'printed_frame', 'rect': [x - 2.5, 57.79, x + 2.5, 93.81], 'r': 0.4, 'color': '#8d8d90', 'line_mm': 0.35, 'src': GC00})
    line('line.meter_div_l', 109.51, 56.47, 109.51, 95.14, 0.4); line('line.meter_div_r', 134.53, 56.47, 134.53, 95.14, 0.4)
    # input selector slots, switch slots, pad mode frame
    for c in controls:
        if c['type'] == 'switch':
            sw, sd = c['slot']['w'], c['slot']['d']
            if c.get('rotation_deg') == 90: sw, sd = sd, sw
            P.append({'id': c['id'] + '.slot', 'kind': 'recess', 'rect': [round(c['x'] - sw / 2, 2), round(c['y'] - sd / 2, 2), round(c['x'] + sw / 2, 2), round(c['y'] + sd / 2, 2)],
                      'r': round(min(sw, sd) / 2, 2), 'color': '#060607', 'src': P5})
    P.append({'id': 'pads.mode_frame', 'kind': 'recess', 'rect': [110.11, 170.76, 133.96, 175.96], 'r': 0.4, 'color': '#070708', 'src': P5})
    P.append({'id': 'pads.mode_frame_line', 'kind': 'printed_frame', 'rect': [110.11, 170.76, 133.96, 175.96], 'r': 0.4, 'color': '#5a5a5d', 'line_mm': 0.3, 'src': GC00})
    # brand marks (never drawn)
    for id, r, note in (('brand.top_logo', [97.5, 6.5, 147.0, 25.0], 'maker wordmark and model name at the top centre'),
                        ('brand.software_logo', [22.5, 277.0, 57.0, 287.5], 'software partner wordmark at the lower left'),
                        ('brand.fader_logo', [182.5, 277.5, 223.5, 287.0], 'crossfader trade name on a black badge at the lower right')):
        P.append({'id': id, 'kind': 'brand_mark', 'rect': r, 'note': note + '; leave blank', 'src': GC00})
    return P

top_prints = prints()
top_screws = [[26.6, 4.34], [121.8, 4.34], [217.05, 4.34], [4.43, 27.0], [39.12, 27.0], [204.52, 27.0], [239.67, 27.0], [121.8, 32.1], [66.9, 96.35], [176.9, 96.35],
              [21.6, 147.4], [222.0, 147.4], [4.43, 152.7], [239.67, 152.7], [53.25, 208.6], [190.4, 208.6], [121.8, 221.6], [53.4, 254.4], [190.4, 254.4],
              [4.6, 278.1], [239.5, 278.1], [26.6, 301.1], [217.05, 301.1]]

# ------------------------------------------------------------------ faces
FX0, FKX, FKZ, FPT = 79.26, 1.02788, 1.01638, 454.38           # p.7 front: x0 pt, mm/pt across, mm/pt up, plate-top pt
RX0, RKX, RKZ, RPT = 64.68, 0.91239, 0.9200, 97.02             # p.8 rear (drawn upside down: plate top at the top of the page)
fz = lambda ypt: round(TOP - (ypt - FPT) * FKZ, 2)
rx = lambda xpt: round((xpt - RX0) * RKX, 2)
rz = lambda ypt: round(TOP - (ypt - RPT) * RKZ, 2)

def F(id, type, name, ref, x, z, src=P7, cf=None, **kw):
    o = {'id': id, 'name': name, 'type': type, 'manual_ref': ref, 'x': round(x, 2), 'z': round(z, 2)}
    o.update(kw); o['conf'] = cf or {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.5, 'size': 0.5}}; o['src'] = src
    return o

front = [F('front.phones_6_35', 'socket', 'Headphones 1/4" (6.35 mm) TRS', 'p7 #1', 40.27, 37.25, dia=15.66, style='jack_6_35 black', surface='front',
           notes='knurled black nut 15.66 mm; bonedo: the 6.3 mm socket is rock solid'),
         F('front.phones_3_5', 'socket', 'Headphones 1/8" (3.5 mm) TRS', 'p7 #1', 36.24, 58.32, dia=6.35, protrude=0.6, style='jack_3_5', surface='front',
           notes='chrome ring 6.35 mm; bonedo: slight sideways play')]
front_prints = [{'kind': 'printed_line', 'rect_xz': [25.3, 52.6, 25.75, 58.03]}, {'kind': 'printed_line', 'rect_xz': [25.3, 37.29, 25.75, 43.0]},
                {'kind': 'printed_line', 'rect_xz': [25.3, 57.6, 31.9, 58.05]}, {'kind': 'printed_line', 'rect_xz': [25.3, 37.27, 31.9, 37.72]},
                {'kind': 'brand_mark', 'rect_xz': [78.0, 39.5, 168.0, 55.0], 'note': 'maker wordmark across the middle of the front; leave blank'}]
front_icon = {'icon': 'headphones', 'x': 25.5, 'z': 47.8, 'size_mm': 4.4, 'c': 'drw', 'src': P7, 'note': 'headphone icon between the bracket ends; drawn by model/extra.js'}
front_screws = [[38.5, 69.25], [5.9, 58.26], [237.9, 58.26], [38.5, 24.18], [71.4, 7.3], [172.3, 7.3]]

def R(id, type, name, ref, xrv, z, **kw):
    kw.setdefault('src', P8)
    o = F(id, type, name, ref, W - xrv, z, **kw); o['x_rear_view'] = round(xrv, 2); o['surface'] = 'rear'; o.setdefault('print_label', False)
    return o

rear = [R('rear.power', 'button', 'Power switch (rocker)', 'p8 #1', rx(92.76), rz(124.86), w=12.5, d=9.0, protrude=3.0, frame={'w': 21.1, 'hgt': 15.0}, style='rubber',
          notes='black rocker in a 21.1 x 15.0 mm frame'),
        R('rear.ac_in', 'socket', 'Power input (IEC C14, 100-240 V)', 'p8 #2', rx(92.76), rz(157.56), w=24.1, hgt=16.1, flange_w=28.0, style='iec'),
        R('rear.usb', 'socket', 'USB port (type B)', 'p8 #3', rx(119.16), rz(163.2), w=12.0, hgt=11.0, opening={'w': 9.2, 'hgt': 8.4}, style='usb_b'),
        R('rear.master_xlr_r', 'socket', 'Master out R (XLR balanced)', 'p8 #4', rx(143.94), rz(155.49), dia=22.1, style='xlr_male', label='R'),
        R('rear.master_xlr_l', 'socket', 'Master out L (XLR balanced)', 'p8 #4', rx(170.91), rz(155.49), dia=22.1, style='xlr_male', label='L')]
for nm, xpt, ref, title in (('master_rca', 195.12, 'p8 #5', 'Master out'), ('booth', 212.76, 'p8 #6', 'Booth out'), ('ch2_in', 246.9, 'p8 #7', 'CH 2 line/phono in'),
                            ('ch1_in', 264.54, 'p8 #7', 'CH 1 line/phono in')):
    rear.append(R('rear.%s_l' % nm, 'socket', '%s L (RCA)' % title, ref, rx(xpt), rz(146.76), dia=11.2, style='rca_white', label='L', notes='gold ring, white insert'))
    rear.append(R('rear.%s_r' % nm, 'socket', '%s R (RCA)' % title, ref, rx(xpt), rz(162.06), dia=11.2, style='rca_red', label='R', notes='gold ring, red insert'))
rear.append(R('rear.gnd', 'terminal', 'Phono ground (knurled thumb screw)', 'p8 #9', rx(230.52), rz(145.29), dia=13.0, protrude=6.0, style='ground',
              notes='knurled nickel thumb screw 13 mm ("Rändelschraube", bonedo)'))
for ch, xpt in ((2, 230.40), (1, 282.72)):
    rear.append(R('rear.ch%d_line_phono' % ch, 'switch', 'Line / Phono selector, channel %d' % ch, 'p8 #8', rx(xpt), rz(160.83), w=5.2, hgt=11.6, protrude=3.0,
                  shape='slide', style='slide', position=0, frame={'w': 7.1, 'hgt': 11.6},
                  notes='rounded slide knob in a black frame, LINE up / PHONO down; at LINE in the maker render. Manual p.8 leader lines for 7 and 8 look swapped'))
rear.append(R('rear.mic', 'socket', 'Mic input (XLR / 1/4" combo, balanced)', 'p8 #10', rx(307.41), rz(152.85), dia=23.9, style='combo'))

rear_prints = []
def rtxt(xrv, z, t, size=1.9): rear_prints.append({'kind': 'printed_text', 'x': round(W - xrv, 2), 'x_rear_view': xrv, 'z': z, 'text': t, 'size': size})
def rbar(x0, x1, z0, z1, t): rear_prints.append({'kind': 'printed_box', 'rect_xz_rear_view': [x0, z0, x1, z1], 'color': '#bcbcbf', 'text': t, 'text_color': '#121214'})
def rframe(x0, x1, z0, z1): rear_prints.append({'kind': 'printed_frame', 'rect_xz_rear_view': [x0, z0, x1, z1], 'r': 0.8, 'color': '#bcbcbf'})
for x0, x1, t in ((41.6, 57.6, 'USB'), (58.9, 111.1, 'MASTER'), (111.3, 127.1, 'MASTER'), (127.7, 143.6, 'BOOTH'), (144.9, 158.1, 'GND'), (158.3, 174.2, 'CH 2'),
                  (174.9, 205.2, 'CH 1')):
    rbar(x0, x1, 50.2, 53.2, t)
rbar(205.6, 238.8, 53.2, 56.1, 'MICROPHONE')
for x0, x1, z0, z1 in ((41.6, 57.6, 12.8, 53.2), (58.9, 143.6, 12.8, 53.2), (144.9, 158.1, 37.3, 53.2), (144.9, 205.2, 12.8, 53.2), (205.6, 238.8, 17.0, 56.1)):
    rframe(x0, x1, z0, z1)
for xrv, z, t, s in ((25.4, 51.5, 'POWER', 1.9), (25.4, 16.6, 'AC IN: 100V-240V~', 1.8), (25.4, 13.8, '50/60 Hz 0.4A', 1.8), (72.3, 47.4, 'R', 1.9), (96.9, 47.4, 'L', 1.9),
                     (84.6, 19.2, '(BALANCED)', 1.9), (222.0, 19.2, '(BALANCED)', 1.9), (100.7, 14.8, 'OUTPUTS', 1.9), (192.1, 14.8, 'INPUTS', 1.9),
                     (127.1, 41.9, 'L', 1.8), (127.1, 27.7, 'R', 1.8), (174.2, 41.9, 'L', 1.8), (174.2, 27.7, 'R', 1.8),
                     (151.4, 35.1, 'LINE', 1.7), (151.4, 20.6, 'PHONO', 1.7), (199.4, 35.1, 'LINE', 1.7), (199.4, 20.6, 'PHONO', 1.7)):
    rtxt(xrv, z, t, s)
for r, note in (([11.0, 75.1, 51.0, 80.3], 'model name'), ([91.1, 72.6, 152.9, 83.5], 'maker wordmark'), ([201.3, 74.5, 233.6, 81.6], 'software partner wordmark')):
    rear_prints.append({'kind': 'brand_mark', 'rect_xz_rear_view': r, 'note': note + '; leave blank'})
rear_screws = [[5.8, 58.4], [62.4, 44.5], [86.9, 44.5], [82.3, 23.9], [106.8, 23.9], [71.7, 8.0], [125.8, 35.1], [141.6, 35.1], [172.9, 35.1], [189.1, 35.1],
               [211.4, 48.4], [231.7, 25.4], [238.2, 59.0], [172.3, 7.7]]
rear_vent = {'c': 'photo', 'src': REARR, 'hole_dia_mm': 1.9, 'pitch_x_mm': 4.07, 'pitch_z_mm': 3.2, 'stagger_mm': 2.03,
             'rows': [{'z': 69.3, 'spans_xrv': [[52.9, 77.3], [165.8, 191.0]]}, {'z': 66.1, 'spans_xrv': [[52.3, 191.7]]}, {'z': 62.9, 'spans_xrv': [[54.3, 191.7]]},
                      {'z': 59.9, 'spans_xrv': [[52.3, 191.7]]}, {'z': 56.7, 'spans_xrv': [[54.3, 191.7]]}],
             'note': 'perforated vent across the rear top (the only vents; bonedo: none in the base plate)'}

# ------------------------------------------------------------------ dossier
src_urls = {e['file']: e.get('url') for e in json.load(open(os.path.join(DEV, 'raw/sources.json'))) if e.get('file')}
def link(f, kind, owner, notes):
    return {'url': src_urls.get(f), 'kind': kind, 'owner': owner, 'saved_as': 'raw/' + f, 'notes': notes}

io = [{'panel': c.get('surface'), 'id': c['id'], 'type': c['style'] if c['type'] in ('socket', 'terminal') else c['type'], 'role': c['name'], 'count': 1}
      for c in front + rear]
dossier = {
    'schema_version': '1.1', 'id': 'numark-scratch', 'generated': datetime.date.today().isoformat(),
    'identity': {
        'brand': 'Numark', 'model': 'Scratch', 'maker': 'inMusic Brands, Inc. (Numark brand) (manual p.50 trademark notice)',
        'category': 'mixer', 'decks': 2, 'mixer_channels': 2,
        'year_released': V(2019, 'pub', PRESS, 'press release dated June 13, 2019: "available now for $499 U.S. retail"'),
        'item_no': None,
        'naming': 'Show as "in the style of a 2-channel battle mixer"; never as the maker\'s or as affiliated.',
        'variants': [], 'variants_note': 'none known: one product, one colour; the User Guide exists only as v1.2',
        'layout': 'battle mixer: mic (left) and headphone (right) columns at the outside, two channel strips with grey EQ knobs, meters and FX in the middle; '
                  'filter knobs, effect paddles, loop encoders, 8 pads across, then channel faders and a mini crossfader at the front',
    },
    'coordinate_system': {
        'units': 'mm', 'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ',
        'front_panel': 'the face toward the DJ: x as on top (from the left end), z up from the desk',
        'rear_panel': 'x as on top; x_rear_view = 244.09 - x is measured from the left as seen from behind; z up from the desk',
        'left_panel': 'the left end face: y as on top, z up from the desk', 'right_panel': 'the right end face: y as on top, z up from the desk',
        'heights': 'h is height above the top plate (87.93 mm above the desk)',
        'note': 'Top face 244.09 x 306.21 mm from the p.5 drawing scaled by the published width (9.61 in); published depth 12.05 in = 306.07 mm (+0.05 %).',
    },
    'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party', 'drw': 'measured on the maker\'s vector drawing in the User Guide v1.2 (p.5 top, p.7 front, p.8 rear; scaled so the width is the published 244.09 mm)',
                        'photo': 'measured on a maker render or photo scaled by a published size', 'est': 'estimate', 'mem': 'model memory, not checked'},
    'body': {
        'published': {'width_mm': V(244.09, 'pub', PROD, '9.61" (W)'), 'depth_mm': V(306.07, 'pub', PROD, '12.05" (L)'), 'height_mm': V(84.33, 'pub', PROD, '3.32" (H)'),
                      'weight_kg': None,
                      'also': [V('9.61" x 3.32" x 12.05" (W x H x D), 10.14 lb (4.6 kg)', '3p', MF), V('305 x 243 x 84 mm, 4.6 kg', '3p', DDJT),
                               V('320 x 245 x 108 mm, 2.15 kg', '3p', THO), V('320 x 245 x 108 mm, 2.15 kg ("ein 320 x 245 x 108 mm großer und 2,15 kg schwerer ... Battlemixer")', '3p', BON)],
                      'conflicts': ['Weight: 4.6 kg / 10.14 lb (Musician\'s Friend, Digital DJ Tips) vs 2.15 kg (Thomann, bonedo); the maker states none. bonedo attaches 320 x 245 x 108 mm and 2.15 kg to the mixer in the box. Not resolved; recorded side by side.',
                                    'Height: published 3.32 in = 84.3 mm is the body without feet and controls (p.7: plate top to underside 84.40 mm); the overall height to the knob tops is 108.6 mm (p.7), which matches the 108 mm of Thomann / bonedo, so their 320 x 245 x 108 mm reads as the overall size including knobs and rear sockets, not the box.',
                                    'Depth: 12.05 in = 306.1 mm (maker), 305 mm (Digital DJ Tips), 320 mm (Thomann / bonedo, probably including the rear sockets and ground screw).',
                                    'Power: maker page "Internal 100-240 V"; manual spec "Typical: 120 VAC / 240 VAC / 50 Hz / 60 Hz Auto-Switching"; rear print "AC IN: 100V-240V~ 50/60 Hz 0.4A" (render); Digital DJ Tips lists power as "External" (wrong: IEC inlet on the rear).']},
        'measured': {
            'top_face_width_mm': V(W, 'drw', P5, 'outline 287.40 pt; scale 0.849304 mm/pt from the published width'),
            'top_face_depth_mm': V(D, 'drw', P5, 'outline 360.54 pt x 0.849304; published 306.07 (+0.05 %); GC orthographic render ratio 1.2546 gives 306.2'),
            'top_face_above_desk_mm': V(TOP, 'drw', P7, 'plate top 84.40 above the underside + 3.53 feet'),
            'body_height_mm': V(84.40, 'drw', P7, 'plate top to underside; the elevations are scaled vertically to this (published 84.33)'),
            'top_plate_thickness_mm': V(1.3, 'photo', FRONTR, 'plate line on the maker front render; same width as the body'),
            'overall_height_mm': V(108.6, 'drw', P7, 'to the FILTER knob tops (21.2 above the plate) incl. feet'),
            'underside_above_desk_mm': V(FOOT, 'drw', P7, 'feet in the front and rear elevations; bonedo: rubber plates lift the unit about 3 mm'),
            'tallest_part_above_top_mm': V(21.2, 'drw', P7, 'FILTER knobs'),
            'scale_checks': ['p.5 outline scaled to 244.09 mm wide gives 306.21 mm deep (published 306.07, +0.05 %).',
                             'The orthographic GC top render (6.2271 px/mm from the width) has the same aspect (1.2546 vs 1.2545); the p.5 drawing laid over it at that scale meets every knob, key, pad and fader slot within about 0.3 mm (verification/).',
                             'Channel fader scale spans 45.05 mm (10 lines, pitch 5.0) = bonedo\'s 45 mm fader; crossfader end marks 41.5 mm apart vs bonedo\'s 40 mm mini Innofader travel.',
                             'Circles on p.5 are 1.5 % wider than tall (median w/h 1.0149) while the body outline matches the published aspect: sizes are taken from the widths; positions are unaffected.',
                             'Front (p.7) and rear (p.8) elevations: horizontal scales 1.02788 and 0.91239 mm/pt from the body width; vertical scales 1.01638 and 0.9200 mm/pt so plate-top to underside is 84.40 mm in both (the drawings are about 1 % anisotropic).',
                             'Knob tops 20.9 (channel), 20.35 (master row), 21.2 (FILTER) above the plate (p.7); overall 108.6 mm vs 108 mm (Thomann / bonedo).']},
        'silhouette_top': {'shape': 'rectangle', 'corner_radius_mm': V(2.0, 'drw', P5), 'outline_mm': [[0, 0], [W, 0], [W, D], [0, D]],
                           'extras': 'rear sockets and ground screw stand behind the rear face; nothing proud of the front'},
        'modules': [],
        'seams': [],
        'end_caps': None,
        'feet': {'count': 4, 'shape': 'round rubber pads', 'diameter_mm': V(25.0, 'drw', P7, '25.0 / 25.2 mm in the elevations'),
                 'height_mm': V(FOOT, 'drw', P7, 'bonedo: "Gummiplatten" lift the mixer about 3 mm'),
                 'centres_mm': [{'x': 26.3, 'y': 40.5}, {'x': 217.8, 'y': 40.5}, {'x': 26.3, 'y': 264.6}, {'x': 217.8, 'y': 264.6}],
                 'conf': {'pos': 'photo', 'tol_mm': {'pos': 4.0}}, 'src': UNDER, 'note': 'x from the elevations (drw); y from the Thomann underside photo (+-4 mm)'},
        'underside': {'hatch': {'rect_mm': [70.0, 222.0, 171.0, 284.0], 'screws': 4, 'c': 'photo', 'src': UNDER,
                                'note': 'service hatch under the crossfader, 4 screws: swap the mini Innofader (bonedo; photo with the hatch open in raw/internals)'},
                      'label': {'c': 'photo', 'src': UNDER, 'note': 'rating label near the rear (unreadable at 800 px)'}, 'vents': 'none (bonedo)', 'finish': 'black painted metal'},
        'side_insets': [],
        'top_screws': {'c': 'photo', 'src': GC00, 'head_dia_mm': 5.6, 'color': '#0c0c0d', 'drive': 'phillips', 'positions': top_screws,
                       'note': '23 black Phillips pan heads on the top plate (GC orthographic render, template match); drawn by model/extra.js'},
        'top_plate_finish': 'matte black textured (fine sparkle) metal plate; white legends; red-lit keys and pads',
        'engine': {'body_color': '#19191b', 'face_color': '#1a1a1c', 'top_color': '#1d1d20', 'legend_color': '#ececee', 'legend_dim_color': '#b8b8bc',
                   'top_roughness': 0.7, 'top_metalness': 0.15, 'body_roughness': 0.6, 'body_metalness': 0.3, 'top_plate_mm': 1.3, 'top_plate_color': '#1d1d20'},
    },
    'materials': [
        {'part': 'housing', 'material': V('all-metal black housing, cleanly painted', '3p', BON, '"schwarzes Vollmetallgehäuse"'), 'finish': 'matte black', 'color': '#19191b'},
        {'part': 'top plate', 'material': V('metal plate, screwed down with 23 black screws', 'photo', GC00), 'finish': 'matte black with a fine sparkle', 'color': '#1d1d20'},
        {'part': 'knobs', 'material': V('rubberised, metal shafts; FILTER not rubberised', '3p', BON), 'finish': 'black with a white pointer; EQ grey', 'color': '#151517'},
        {'part': 'filter knobs', 'material': V('brushed metal top in a black knurled skirt', 'photo', GC00), 'finish': 'brushed silver', 'color': '#c9c9cc'},
        {'part': 'fader caps', 'material': V('plastic', 'est'), 'finish': 'black, chrome top on the channel caps; white line on the crossfader cap', 'color': '#121214'},
        {'part': 'pads', 'material': V('rubber, backlit', 'photo', GC00), 'finish': 'translucent; red when lit, white when unlit (real photos)', 'color': '#ff5f62'},
        {'part': 'keys', 'material': V('rubber caps with lit red frames', 'photo', GC00), 'finish': 'grey caps when unlit (real photos)', 'color': REDCAP},
        {'part': 'effect paddles', 'material': V('metal lever face in a black frame', 'photo', GC00), 'finish': 'chrome', 'color': '#c9c9cc'},
        {'part': 'feet', 'material': V('rubber plates', '3p', BON), 'finish': 'black', 'color': '#111112'},
    ],
    'specs': {
        'software': [V('Serato DJ Pro (included, hardware unlock) with Serato DVS (DVS licence included)', 'pub', PROD)],
        'decks': V(2, 'pub', PROD), 'channels': 2,
        'pads': V('8 performance pads (4 per deck), 3 modes: Cue, Sample, Roll', 'pub', MANTXT),
        'faders': {'crossfader': V('Innofader (mini Innofader, 40 mm, replaceable via an underside hatch)', '3p', BON), 'channel': V('45 mm', '3p', BON),
                   'crossfader_controls': V('X-FADER REVERSE and SLOPE switches on the top', 'pub', MANTXT)},
        'fx': V('6 software FX select keys (Echo, Delay, Flanger, Reverb, Version Echo, Phaser), 2 effect paddles (latch up / momentary down), FX MIX dry/wet', 'pub', MANTXT),
        'usb': V('USB 2.0 High-Speed, type B; ASIO / Windows Audio, UAC2 class compliant on Mac', 'pub', P49),
        'audio': {'adc_dac': V('24-bit, 48 kHz', 'pub', P49), 'dsp': V('32-bit fixed point', 'pub', P49),
                  'master_xlr': V('20 Hz - 20 kHz (+0.2 dB), SNR 108 dB, THD+N 0.007 %, +20 dBu max, 300 ohm', 'pub', P49),
                  'master_booth_rca': V('SNR 107 dB, THD+N 0.005 %, +6 dBV (2 Vrms) max, 300 ohm', 'pub', P49),
                  'headphones': V('SNR 108 dB, +14 dBu unloaded, 115 mW RMS per channel into 32 ohm', 'pub', P49),
                  'line_in': V('SNR 102 dB, max +7.8 dBV (2.45 Vrms), 47 kohm', 'pub', P49), 'phono_in': V('RIAA, SNR 99 dB, THD+N 0.01 %', 'pub', MAN + '#page=50')},
        'power': {'spec': V('internal supply 100-240 V (IEC inlet and rocker switch on the rear)', 'pub', PROD),
                  'also': [V('Typical: 120 VAC / 240 VAC / 50 Hz / 60 Hz Auto-Switching', 'pub', MAN + '#page=50')]},
        'price': V('USD 499', 'pub', PRESS), 'price_also': [V('$499 / £459 / €449', '3p', DDJT)],
        'box_contents': V('Serato DJ Pro card, SoundSwitch card, USB cable, IEC power cable, manual, safety sheet', '3p', BON),
    },
    'io': io,
    'top_panel': {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': top_prints, 'wells': [],
                  'print_source': 'legend positions from the p.5 glyph clusters, colours and states from the maker top render; redrawn as our own type; brand_mark zones left blank'},
    'left_panel': {'size_mm': [D, TOP], 'controls': [], 'prints': [], 'note': 'plain black end wall (real 3/4 photos); no end-view photo or drawing'},
    'right_panel': {'size_mm': [D, TOP], 'controls': [], 'prints': [], 'note': 'as the left end'},
    'front_panel': {'size_mm': [W, TOP], 'controls': front, 'prints': front_prints, 'icons': [front_icon],
                    'screws': {'positions_xz': front_screws, 'head_dia_mm': 5.0, 'color': '#0c0c0d', 'c': 'photo', 'src': FRONTR,
                               'note': 'six black screws (maker front render); the crossfader calibration article removes four front-plate screws'}},
    'rear_panel': {'size_mm': [W, TOP], 'controls': rear, 'prints': rear_prints,
                   'screws': {'positions_xrv_z': rear_screws, 'head_dia_mm': 5.6, 'color': '#0c0c0d', 'c': 'photo', 'src': REARR},
                   'vent': rear_vent},
    'internals': {
        'known': ['Mini Innofader crossfader, replaceable through a 4-screw hatch in the base plate (bonedo; photo with the hatch open: raw/internals/bonedo_18).',
                  'Crossfader calibration: remove the lower four top-plate screws and the four front-plate screws; the calibration button is on the left underside of the crossfader (Numark support article).',
                  'Internal power supply (IEC inlet), no external adapter (maker page, Digital DJ Tips).',
                  'No radio: no FCC ID filing for this unit (fccid.io search).'],
        'not_known': ['board layout', 'chassis wall thickness', 'fader and pot part numbers'],
        'src': [BON, CAL, PROD, 'raw/pages/fccid_search_numark-scratch.txt'],
        'photos': [HATCH, 'raw/internals/numarksupport_crossfader-calibration_img.png'],
    },
    'models_3d': {'exact': None, 'nearest': [], 'searched': ['Sketchfab API, RenderHub, GrabCAD, Thingiverse, CGTrader, TurboSquid (collecting run): nothing for this mixer (only a portable turntable with a similar name)'],
                  'technique_refs': 'see /mnt/project-files/gear-builder/refs3d/TECHNIQUES.md'},
    'reference_files': json.load(open(os.path.join(DEV, 'raw/sources.json'))),
    'reference_links': [
        link('pages/numark_product_page.txt', 'page', 'maker', '12.05" (L) x 9.61" (W) x 3.32" (H); 24-bit; Innofader; 6 FX triggers; 4 pads per deck; internal 100-240 V supply; Serato DJ Pro + DVS; no weight'),
        link('pages/numark_press-release_2019-06-13.txt', 'news', 'maker', 'June 13, 2019 launch; $499 U.S. retail'),
        link('manuals/Scratch_-_User_Guide_-_v1.2.pdf', 'manual', 'maker', 'vector top (p.5), front (p.7) and rear (p.8) drawings; feature list pp.6-8; specifications pp.49-50'),
        link('pages/bonedo_test_de.txt', 'review', 'bonedo', 'all-metal housing; 4 rubber plates lift it 3 mm; hatch with 4 screws for the mini Innofader; rear vents only; 45 mm channel faders, 40 mm Innofader; 320 x 245 x 108 mm, 2.15 kg; knobs rubberised except FILTER'),
        link('pages/musiciansfriend_product.txt', 'retailer', 'Musician\'s Friend', '9.61" x 3.32" x 12.05" (W x H x D), 10.14 lb (4.6 kg)'),
        link('pages/digitaldjtips_review.txt', 'review', 'Digital DJ Tips', '305 x 243 x 84 mm, 4.6 kg; $499 / £459 / €449; all-metal; onboard power'),
        link('pages/thomann_uk_product.txt', 'retailer', 'Thomann', '320 x 245 x 108 mm, 2.15 kg; 12 real photos incl. the underside'),
        link('pages/numark-support_crossfader-calibration.txt', 'support', 'maker', 'calibration procedure: four lower top-plate screws and four front-plate screws; button on the crossfader underside'),
        link('pages/serato_hardware_page.txt', 'page', 'Serato', 'hardware page; top-down render'),
    ],
    'gaps': ['No end (side) view or drawing: ends drawn plain.',
             'Feet y positions from one 800 px underside photo (+-4 mm).',
             'Paddle lever and LOOP encoder heights are hidden in both elevations (estimated from photos); crossfader cap height hidden (17 mm from the real front photo).',
             'The maker front render shows the channel fader caps only about 10.6 mm tall and hides the knobs, against 17.26 / 20.9 mm in the vector front elevation and the real photos; the drawing was used (the render camera appears to sit below the plate).',
             'Weight not stated by the maker; third parties disagree (4.6 vs 2.15 kg).',
             'Pad, key and meter colours are as lit in the maker render; real unpowered units show white pads and grey keys.',
             'No service manual, parts list or teardown; no 3D model exists.'],
}

out = os.path.join(DEV, 'dossier.json')
json.dump(dossier, open(out, 'w'), indent=1, ensure_ascii=False)
n = {'top': len(controls), 'front': len(front), 'rear': len(rear), 'prints': len(top_prints)}
print('wrote', out, n)
