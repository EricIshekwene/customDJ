"""Write dossier.json for djm-s5 from the measured values (manual DRI1776A p.8 top, p.9 front, p.10 rear vectors;
maker top render for colours, screws and legend checks). usage: python3 -I tools/build_dossier.py <device folder>
All top positions are mm from the rear-left corner of the top face (x right, y toward the DJ).
Channel 2 is nearly a mirror of channel 1 (x' = 245 - x); where the drawing differs (fader slot, fader scale) the measured
channel 2 value is used."""
import json, sys, os, datetime, math

DEV = sys.argv[1] if len(sys.argv) > 1 else '.'
MAN = 'raw/manuals/DJM_S5_DRI1776A_manual.pdf'
P8, P9, P10, P76, P77 = (MAN + '#page=%d' % p for p in (8, 9, 10, 76, 77))
TOPR = 'raw/photos-retailer/zzounds_DJM-S5_prm_top_220330_848370-f9ef712b8ec3ae56c50ead8d24fecf2a.jpg'
FRONTR = 'raw/photos-retailer/djhookup_djm-s5_prm_front_220330.png'
REARR = 'raw/photos-retailer/djhookup_djm-s5_prm_rear_220330.png'
TOPP = 'raw/photos-other/bonedo_03_Pioneer_DJ_DJM_S5_Top-17535.jpg'
SIDEP = 'raw/photos-other/bonedo_04_Pioneer_DJ_DJM_S5_Seite-17553.jpg'
FRONTP = 'raw/photos-other/bonedo_09_Pioneer_DJ_DJM_S5_Front-17556.jpg'
BACKP = 'raw/photos-other/bonedo_11_Pioneer_DJ_DJM_S5_Back-17559.jpg'
DJTT = 'raw/photos-other/djtt_IMG_7745.jpeg'
NEWS = 'raw/pages/pioneerdj-news.txt'
PROD = 'raw/pages/pioneerdj-prod.txt'
OLDSPEC = 'raw/pages/pioneerdj_old_djm-s5_gloss-red_specifications_wayback.txt'
BON = 'raw/pages/bonedo1.txt'
DDJT = 'raw/pages/digitaldjtips.txt'
TT = 'raw/pages/djtechtools.txt'
CF = 'raw/pages/wearecrossfader.txt'
GITM = 'raw/pages/getinthemix.txt'
W, D = 245.0, 349.0            # top face from the p.8 outline, scaled to the published width
TOP, FOOT = 87.35, 3.85        # top face and underside of the corner blocks above the desk (p.9 front elevation)
PLATE = 2.29                   # top plate thickness (z 85.06-87.35)
RED, BLACK = '#a80c14', '#0d0d0e'
DARK = '#141414'               # legends printed on the red lower panel
mx = lambda x: round(W - x, 2)

def V(v, c, src=None, note=None):
    o = {'v': v, 'c': c, 'src': src}
    if note: o['note'] = note
    return o

def conf(pos='drw', size='drw', h='drw', tp=0.3, ts=0.3, th=0.8):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}

def C(id, section, type, name, ref, x, y, src=P8, cf=None, **kw):
    o = {'id': id, 'section': section, 'type': type, 'name': name, 'manual_ref': ref, 'x': round(x, 2), 'y': round(y, 2)}
    o.update(kw); o['surface'] = 'top'; o['conf'] = cf or conf(); o['src'] = src
    return o

def gap(cy, half, ly):  # label_gap_mm so the engine's label lands on the legend line of the drawing / render
    return round(cy - half - ly, 2)

PAD_COLS = ['#f78674', '#fdb07a', '#4bb7ff', '#fad86d']   # sampled on the maker top render (lit)
KEY_LIGHT = '#eef0f6'
controls = []

# ------------------------------------------------------------------ channel strips (ch 2 mirrored)
for ch in (1, 2):
    m = (lambda x: round(x, 2)) if ch == 1 else mx
    k = lambda id: 'mixer.%s_%d' % (id, ch)
    controls.append(C(k('input_select'), 'mixer', 'switch', 'Input selector, channel %d (PC USB / PHONO-LINE)' % ch, 'p32 #2', m(31.30), 19.60,
                      w=6.3, d=11.5, h=3.0, shape='slide', style='slide', position=1, rotation_deg=90,
                      housing={'w': 12.5, 'd': 7.29, 'window': [9.22, 5.95]}, function='source: computer over USB (laptop icon) or the rear LINE/PHONO terminals',
                      cf=conf(h='est', th=1.5), notes='horizontal slide switch; housing 12.5 x 7.29 mm, window 9.22 x 5.95 (drawing); slide shown at the PC side as in the maker render (both channels)'))
    controls.append(C(k('trim'), 'mixer', 'knob', 'TRIM, channel %d' % ch, 'p32 #1', m(31.30), 47.11, dia=12.0, skirt_dia=14.1, h=17.7,
                      style='knob_pointer', label='TRIM', label_gap_mm=gap(47.11, 7.05, 34.8), scale={'ticks': 2, 'gap_mm': 1.2},
                      cf=conf(size='photo', h='est', th=2.0), src=P8,
                      notes='drawing circle 15.98 (scale ring); Hough fit on the maker render gives a 14.1 mm knob, smaller than the EQ knobs; height hidden behind the FILTER knob in the front elevation (taken as FILTER)'))
    for nm, yy, lab, ly in (('eq_hi', 19.60, 'HI', 6.3), ('eq_mid', 48.11, 'MID', 34.8), ('eq_low', 76.61, 'LOW', 63.2)):
        controls.append(C(k(nm), 'mixer', 'knob', '%s EQ, channel %d' % (lab, ch), 'p32 #3', m(69.51), yy, dia=13.5, skirt_dia=16.0, h=19.9,
                          style='knob_pointer', label=lab, label_gap_mm=gap(yy, 8.0, ly), scale={'ticks': 3, 'gap_mm': 1.0},
                          cf=conf(h='drw', th=1.0), notes='skirt 16.0, cap 13.5 at the base tapering to 10.2 (front elevation); top 107.25 mm above the desk; -inf to +6 dB (manual p.32)'))
    controls.append(C(k('filter'), 'mixer', 'knob', 'FILTER, channel %d' % ch, 'p40 #1', m(31.30), 76.31, dia=12.4, skirt_dia=14.4, h=17.7,
                      style='knob_pointer cap knurl', body_color='#19191b', cap_color='#2c2c30', label='FILTER', label_gap_mm=gap(76.31, 7.2, 64.0),
                      cf=conf(size='drw', h='drw', th=1.0),
                      notes='black knurled body with a dark cap; the maker render shows a fine metal-look knurl, real photos read black (bonedo); base 14.3, top 10.9 in the front elevation, top 105.05 mm above the desk; red LPF/HPF arc printed around it'))
    xs = (13.49, 31.31, 49.09) if ch == 1 else (195.89, 213.71, 231.49)
    for i, xx in enumerate(xs):
        t = 'FX%d\nCUT%d' % (i + 1, i + 1 + (0 if ch == 1 else 3))
        controls.append(C('fx.fx_cut_%d' % (i + 1 + (0 if ch == 1 else 3)), 'fx', 'button', 'FX%d / CUT%d (deck %d)' % (i + 1, i + 1 + (0 if ch == 1 else 3), ch), 'p41 #1',
                          xx, 101.40, w=12.6, d=12.6, h=2.0, hole={'w': 13.3, 'd': 13.3}, face={'w': 11.0, 'd': 11.0}, corner_r=1.0, shape='rounded_rect',
                          style='framed', light=KEY_LIGHT, cap_color='#101012', cap_text=t, cf=conf(h='est', th=1.0),
                          notes='opening 13.3 square, lit face 11.0 split into two halves (y 98.78 / 103.98) in the drawing; white frame and legends as in the maker render'))
    px = 25.5 if ch == 1 else 219.5
    controls.append(C(k('pad_5_8'), 'pads_%s' % ('left' if ch == 1 else 'right'), 'button', 'PAD 5-8 (SHIFT: AUTO LOOP), deck %d' % ch, 'p46 #1', px, 151.0,
                      w=11.6, d=8.4, h=2.0, hole={'w': 12.3, 'd': 9.0}, face={'w': 10.0, 'd': 6.7}, corner_r=1.0, shape='rounded_rect', style='framed',
                      light='#ff4a44', cap_color='#3a0c0d', cap_text='5-8', label='PAD', label_gap_mm=gap(151.0, 4.2, 143.4), cf=conf(h='est', th=1.0),
                      notes='lit red in the maker render; outer 12.3 x 9.0, inner 10.0 x 6.7 (drawing)'))
    xs = (17.8, 44.2, 70.6, 97.0) if ch == 1 else (148.0, 174.4, 200.8, 227.2)
    tops = ['• HOT CUE', '• ROLL', '• AUTO LOOP', '• SAMPLER']; bots = ['•• GATE CUE', '•• CUE LOOP', '•• SAVED LOOP', '•• SCRATCH BANK']
    for i, xx in enumerate(xs):
        controls.append(C('pads_%s.pad%d' % ('left' if ch == 1 else 'right', i + 1), 'pads_%s' % ('left' if ch == 1 else 'right'), 'performance_pad',
                          'Performance pad %d (5-8 with PAD 5-8), deck %d' % (i + 1, ch), 'p46 #3', xx, 180.31, w=20.6, d=20.6, h=2.3,
                          hole={'w': 23.9, 'd': 23.9}, corner_r=1.5, shape='rounded_rect', style='pad_rgb', light='RGB', photo_color=PAD_COLS[i],
                          label=tops[i], label_gap_mm=gap(180.31, 10.3, 165.9), sublabel=bots[i], sublabel_gap_mm=round(195.0 - 180.31 - 10.3, 2), legend_mm=1.9,
                          size_src=V([20.6, 20.6], 'pub', PROD, 'Performance Pad size 20.6 x 20.6 mm (0.81 x 0.81 inch); drawn face 19.8 inside a 23.9 opening'),
                          cf=conf(size='pub', h='est', th=1.0),
                          notes='hard "click" pads (maker: Performance Pad type Click); lit colour as in the maker top render; white/grey when unlit'))
    fx = 80.86 if ch == 1 else 163.73
    controls.append(C(k('channel_fader'), 'mixer', 'channel_fader', 'Channel fader %d' % ch, 'p32 #4', fx, 256.06,
                      slot={'x': fx, 'y0': 229.95, 'y1': 282.05, 'w': 3.53}, travel_mm=45,
                      cap={'w': 21.58, 'd': 12.24, 'h': 16.2, 'color': '#18181a', 'finish': 'gloss', 'shape': 'flat', 'line_color': '#f2f2f2'},
                      h=16.2, shape='slot', style='channel_fader', orientation='vertical', function='channel volume', legend_color=DARK,
                      cf=conf(h='drw', th=0.8), notes='cap top 103.55 mm above the desk (front elevation boxes x 70.6-91.4 and 153.6-174.4); black cap with a white line (render)'))
controls.append(C('mixer.master_level', 'mixer', 'knob', 'MASTER LEVEL', 'p32 #7', 122.51, 19.60, dia=13.5, skirt_dia=16.0, h=19.9, style='knob_pointer',
                  label='MASTER LEVEL', label_gap_mm=gap(19.60, 8.0, 6.3), scale={'dots': 11, 'gap_mm': 1.4}, cf=conf(h='drw', th=1.0)))
controls.append(C('mixer.booth_level', 'mixer', 'knob', 'BOOTH LEVEL', 'p37 #1', 122.51, 48.11, dia=13.5, skirt_dia=16.0, h=19.9, style='knob_pointer',
                  label='BOOTH LEVEL', label_gap_mm=gap(48.11, 8.0, 34.9), scale={'dots': 11, 'gap_mm': 1.4}, cf=conf(h='drw', th=1.0)))
for id, nm, x, ref, lab in (('load_left', 'LOAD (SHIFT: VIEW), deck 1', 101.5, 'p28 #2', 'LOAD'), ('load_right', 'LOAD (SHIFT: PREPARE), deck 2', 143.5, 'p28 #2', 'LOAD')):
    controls.append(C('browse.' + id, 'browse', 'button', nm, ref, x, 67.9, w=13.4, d=8.4, h=2.0, hole={'w': 14.5, 'd': 9.2}, face={'w': 12.0, 'd': 6.7}, corner_r=1.0,
                      shape='rounded_rect', style='framed', light='#d6d6da', cap_color='#121214', cap_text=lab, cf=conf(h='est', th=1.0),
                      notes='black cap with a grey frame and white legend (render); double press: INST. DOUBLES'))
controls.append(C('browse.browse', 'browse', 'encoder', 'BROWSE knob (push)', 'p28 #1', 122.5, 86.6, dia=12.5, ring_dia=16.0, h=14.0,
                  style='encoder_large', bezel={'inner_dia': 16.0, 'outer_dia': 18.0, 'color': '#8e8e92'}, label='BROWSE', label_gap_mm=gap(86.6, 8.0, 71.0),
                  function='turn: move the cursor; push: change pane', cf=conf(h='est', th=3.0),
                  notes='rings 18.0 / 17.4 / 16.0 and knob 11.9-13.1 in the drawing; grey ring in the render; height hidden behind MASTER LEVEL in the front elevation'))
for id, nm, x, ic in (('beat_left', 'BEAT < (SHIFT: AUTO BPM)', 101.5, 'arrow_left'), ('beat_right', 'BEAT > (SHIFT: TAP)', 143.5, 'arrow_right')):
    controls.append(C('fx.' + id, 'fx', 'button', nm, 'p41 #2', x, 107.2, w=13.4, d=8.4, h=2.0, hole={'w': 14.5, 'd': 9.2}, face={'w': 12.0, 'd': 6.7}, corner_r=1.0,
                      shape='rounded_rect', style='framed', light='#d6d6da', cap_color='#121214', cap_icon=ic, cf=conf(h='est', th=1.0)))
controls.append(C('fx.level_depth', 'fx', 'knob', 'LEVEL/DEPTH', 'p41 (FX section)', 122.48, 132.81, dia=13.5, skirt_dia=16.0, h=17.7, style='knob_pointer',
                  label='LEVEL / DEPTH', label_gap_mm=gap(132.81, 8.0, 119.5), scale={'ticks': 2, 'gap_mm': 1.2}, cf=conf(h='est', th=2.5),
                  notes='hidden behind the centre column in the front elevation; height estimated'))
for ch, (x0, x1) in ((1, (57.40, 91.52)), (2, (153.40, 187.51))):
    cx = round((x0 + x1) / 2, 2)
    controls.append(C('fx.lever_%d' % ch, 'fx', 'paddle_lever', 'Effect lever, deck %d (LOCK ON / off / ON)' % ch, 'p41 #4', cx, 131.0,
                      w=25.5, d=9.45, h=15.5, cap={'color': '#141416'}, light='#f4f4f4',
                      housing={'rect': [x0, 116.30, x1, 145.62], 'r': 3.5, 'bezel_color': '#0e0e0f', 'bezel_h': 1.2,
                               'well': [x0 + 2.22, 119.15, x1 - 2.23, 142.88]},
                      bar={'w': 20.07, 'd': 2.83}, shape='paddle', style='paddle_lever', function='up (toward the rear): effect locked on; centre: off; down: on while held',
                      cf=conf(h='est', th=2.0), notes='paddle top 25.5 x 9.45 with a white bar 20.07 x 2.83 (drawing); black raised housing 34.1 x 29.3, well 29.7 x 23.7; height estimated (hidden in the elevation)'))
controls.append(C('pads.shift', 'pads', 'button', 'SHIFT', 'p41 #3', 122.5, 161.30, w=13.4, d=8.4, h=2.0, hole={'w': 14.5, 'd': 9.2}, corner_r=1.0, shape='rounded_rect',
                  style='framed', light='#d6d6da', cap_color='#121214', cap_text='SHIFT', cf=conf(h='est', th=1.0),
                  notes='legend sits in a light grey box 11.05 x 4.0 on the cap (drawing, render)'))
controls.append(C('pads.mode', 'pads', 'button', 'MODE (pad mode select)', 'p46 #2', 122.5, 180.30, w=13.4, d=8.4, h=2.0, hole={'w': 14.5, 'd': 9.2}, corner_r=1.0,
                  shape='rounded_rect', style='framed', light='#d6d6da', cap_color='#121214', cap_text='MODE', cf=conf(h='est', th=1.0)))
controls.append(C('headphones.level', 'headphones', 'knob', 'Headphones LEVEL', 'p36 #1', 207.0, 211.0, dia=9.4, skirt_dia=12.8, h=13.7, style='knob_pointer',
                  label='LEVEL', label_gap_mm=gap(211.0, 6.4, 201.5), legend_color=DARK, scale={'ticks': 2, 'gap_mm': 1.0, 'color': DARK},
                  cf=conf(size='photo', h='drw', th=1.0), notes='base 9.2 tapering to 6.4 (front elevation), top 101.05 mm above the desk; drawn circle 14.85 includes the scale'))
controls.append(C('headphones.mix', 'headphones', 'knob', 'Headphones MIX (CUE - MASTER)', 'p36 #2', 231.0, 211.0, dia=9.4, skirt_dia=12.8, h=13.7, style='knob_pointer',
                  label='MIX', label_gap_mm=gap(211.0, 6.4, 201.5), legend_color=DARK, scale={'ticks': 3, 'gap_mm': 1.0, 'color': DARK}, cf=conf(size='photo', h='drw', th=1.0)))
controls.append(C('headphones.cue_fader', 'headphones', 'crossfader', 'Headphones cue fader (CH1 / CH2)', 'p36 #3', 218.98, 232.21,
                  slot={'y': 232.10, 'x0': 206.5, 'x1': 231.5, 'w': 2.93}, cap={'w': 6.97, 'd': 10.43, 'h': 11.7, 'color': '#18181a', 'finish': 'gloss', 'shape': 'flat', 'line_color': '#f2f2f2'},
                  h=11.7, shape='slot', style='mini_fader', orientation='horizontal', legend_color=DARK, cf=conf(h='drw', th=1.0),
                  notes='cap top 99.05 mm above the desk (front elevation)'))
controls.append(C('mixer.level_meter', 'mixer', 'led_meter', 'Level indicator (CH1, MASTER L/R, CH2)', 'p32 #5', 122.5, 255.45, w=31.2, d=51.45,
                  window={'rect': [106.9, 229.73, 138.1, 281.18], 'color': '#8c1418'},
                  leds={'count': 7, 'pitch': 5.45, 'y0': 238.18, 'w': 1.1, 'd': 3.0, 'shape': 'rect', 'columns': [112.41, 121.74, 123.25, 132.58],
                        'colors': ['#ff2a1e', '#ffa21e', '#ffa21e', '#ffa21e', '#3cff3c', '#3cff3c', '#3cff3c'], 'lit': 7, 'scale_db': [12, 6, 3, 0, -3, -6, -15]},
                  style='led_meter', orientation='vertical', cf=conf(h='est', th=0.3),
                  notes='red translucent window 31.2 x 51.45; LED bars 1.1 x 3.0; red 1, orange 3, green 3 as in the render; all lit as in the maker render'))
controls.append(C('mixer.crossfader', 'mixer', 'crossfader', 'Crossfader (magnetic, MAGVEL FADER PRO)', 'p32 #6', 122.45, 321.01,
                  slot={'y': 320.98, 'x0': 94.9, 'x1': 150.1, 'w': 3.4}, cap={'w': 11.8, 'd': 20.8, 'h': 15.8, 'color': '#18181a', 'finish': 'gloss', 'shape': 'flat', 'line_color': '#f2f2f2'},
                  h=15.8, shape='slot', style='crossfader', orientation='horizontal', legend_color=DARK,
                  mechanism='magnetic, contact-free (maker: MAGVEL FADER PRO); weight set with the front FEELING ADJUST knob', mechanism_src=V('magnetic, contact-free', 'pub', NEWS), travel_mm=43,
                  cf=conf(h='drw', th=1.2), notes='slot 55.2 mm; cap top about 103.1 mm above the desk (front elevation, partly hidden)'))
top_controls = controls

# ------------------------------------------------------------------ prints on the top
P = []
def txt(id, cx, cy, text, size=2.0, w=None, color=None, src=TOPR, **kw):
    n = len(text) if isinstance(text, list) else 1; ww = w or max(4.0, size * 0.72 * max(len(t) for t in (text if isinstance(text, list) else [text])))
    o = {'id': id, 'kind': 'printed_text', 'rect': [round(cx - ww / 2, 2), round(cy - size * 0.75 * n, 2), round(cx + ww / 2, 2), round(cy + size * 0.75 * n, 2)],
         'text': text, 'text_size': size, 'src': src}
    if color: o['color'] = color
    o.update(kw); P.append(o)
def box(id, cx, cy, w, h, text, color='#6e6e72', tcol='#f0f0f2', size=None, src=P8, **kw):
    o = {'id': id, 'kind': 'printed_box', 'rect': [round(cx - w / 2, 2), round(cy - h / 2, 2), round(cx + w / 2, 2), round(cy + h / 2, 2)],
         'color': color, 'text': text, 'text_color': tcol, 'text_size': size or min(1.9, h * 0.62), 'src': src}
    o.update(kw); P.append(o)
def line(id, x0, y0, x1, y1, color='#9a9a9e', src=P8, **kw):
    o = {'id': id, 'kind': 'printed_line', 'rect': [round(x0, 2), round(y0, 2), round(x1, 2), round(y1, 2)], 'color': color, 'src': src}; o.update(kw); P.append(o)
def poly(id, pts, color, src=P8, note=None):
    o = {'id': id, 'kind': 'printed_polygon', 'points': [[round(a, 2), round(b, 2)] for a, b in pts], 'color': color, 'src': src,
         'note': (note + '; ' if note else '') + 'drawn by model/extra.js (the engine has no polygon print yet)'}
    P.append(o)

# black upper print on the red plate: done as body.modules (upper_panel); a thin red rim stays at the plate edges
for ch in (1, 2):
    m = (lambda x: round(x, 2)) if ch == 1 else mx
    sx = m(31.30); hx = m(69.51)
    P.append({'id': 'mixer.sel_pc_%d' % ch, 'kind': 'printed_icon', 'rect': [round(sx - 6.4, 2), 11.4, round(sx - 3.6, 2), 13.3], 'r': 0.2, 'line_mm': 0.3, 'src': P8,
              'note': 'computer (laptop) icon for the USB input'})
    txt('mixer.sel_dots_%d' % ch, sx - 0.9, 13.6, '••', 1.4)
    txt('mixer.sel_phono_%d' % ch, sx + 9.3, 10.6, 'PHONO /', 1.75)
    txt('mixer.sel_line_%d' % ch, sx + 6.5, 13.7, 'LINE', 1.75)
    txt('mixer.trim_min_%d' % ch, sx - 6.8, 57.5, '-∞', 1.9); txt('mixer.trim_max_%d' % ch, sx + 7.2, 57.5, '+9', 1.9)
    for nm, yy in (('hi', 30.8), ('mid', 59.2), ('low', 87.6)):
        txt('mixer.%s_min_%d' % (nm, ch), hx - 7.2, yy, '-∞', 1.9); txt('mixer.%s_max_%d' % (nm, ch), hx + 5.5, yy, '+6', 1.9)
    txt('mixer.lpf_%d' % ch, sx - 10.0, 86.4, 'LPF', 1.75); txt('mixer.hpf_%d' % ch, sx + 10.3, 86.4, 'HPF', 1.75)
    for a0, a1 in ((135, 266.5), (273.5, 405)):
        P.append({'id': 'mixer.filter_arc_%d_%d' % (ch, a0), 'kind': 'printed_arc', 'centre': [sx, 76.31], 'r': 9.85, 'line_mm': 1.2, 'from_deg': a0, 'to_deg': a1,
                  'color': '#d8141c', 'src': P8, 'note': 'red arc LPF - HPF, split at the top (drawing pieces 10.16 x 17.9)'})
    # FX key sub-legends
    xs = (13.49, 31.31, 49.09) if ch == 1 else (195.89, 213.71, 231.49)
    subs = ['CF. REVERSE', 'CURVE', 'CURVE'] if ch == 1 else ['CF. HOT CUE', 'BANK A', 'BANK B']
    for i, (xx, t) in enumerate(zip(xs, subs)):
        box('fx.sub_%d_%d' % (ch, i + 1), xx, 111.01, 14.3 if i == 0 else 13.3, 3.0, t, size=1.6)
    lx = 70.71 if ch == 1 else 174.27
    line('fx.fx_line_%d' % ch, lx - 14.97, 101.22, lx + 14.98, 101.52, '#d8d8dc')
    txt('fx.fx_title_%d' % ch, 74.5 if ch == 1 else 170.5, 98.0, '• SOFTWARE FX %d' % ch, 2.0,
        note='the panel reads the software partner\'s name before "FX %d"; the name is left out on purpose' % ch)
    txt('fx.scratch_cutter_%d' % ch, 76.0 if ch == 1 else 169.0, 104.6, '— SCRATCH CUTTER', 1.6)
    # lever legends
    lx = 52.3 if ch == 1 else 192.7
    txt('fx.lock_%d' % ch, lx, 120.5, 'LOCK', 2.0); txt('fx.lock_on_%d' % ch, lx, 124.2, 'ON', 2.0); txt('fx.on_%d' % ch, lx, 141.75, 'ON', 2.0)
    # PAD 5-8 sub-legend
    box('pads.auto_loop_%d' % ch, 25.5 if ch == 1 else 219.5, 158.5, 12.3, 3.0, 'AUTO LOOP', size=1.5)
# centre column
txt('mixer.master_0db', 134.3, 13.4, '0dB', 1.5); txt('mixer.master_min', 112.9, 28.9, '-∞', 1.9); txt('mixer.master_max', 132.9, 28.9, '+5dB', 1.7)
txt('mixer.booth_min', 114.3, 58.9, '-∞', 1.9); txt('mixer.booth_max', 129.3, 58.9, '0', 1.9)
box('browse.view', 101.5, 75.46, 14.5, 3.0, 'VIEW'); box('browse.prepare', 143.5, 75.46, 14.5, 3.0, 'PREPARE')
txt('browse.inst_doubles_l', 101.5, 79.3, '•• INST. DOUBLES', 1.35); txt('browse.inst_doubles_r', 143.5, 79.3, '•• INST. DOUBLES', 1.35)
box('browse.back', 122.49, 75.02, 9.2, 3.0, 'BACK')
txt('browse.utility', 122.5, 97.6, '— UTILITY', 1.6)
line('browse.line_top', 112.25, 67.67, 132.75, 67.97, '#d8d8dc'); line('browse.line_mid', 112.25, 103.36, 132.75, 103.66, '#d8d8dc'); line('fx.line_beat', 112.25, 110.66, 132.75, 110.96, '#d8d8dc')
P.append({'id': 'browse.ring', 'kind': 'recess_ring', 'centre': [122.5, 86.6], 'r0': 8.0, 'r1': 9.0, 'color': '#8e8e92', 'src': P8, 'note': 'grey ring around BROWSE (rings 16.0 / 18.0)'})
txt('fx.beat', 122.5, 107.2, 'BEAT', 2.1)
box('fx.auto_bpm', 101.5, 114.76, 14.5, 3.0, 'AUTO BPM'); box('fx.tap', 143.5, 114.76, 14.5, 3.0, 'TAP')
txt('fx.depth_min', 116.0, 142.4, 'MIN', 1.75); txt('fx.depth_max', 129.0, 142.4, 'MAX', 1.75)
P.append({'id': 'pads.shift_box', 'kind': 'printed_box', 'rect': [116.97, 159.3, 128.03, 163.3], 'r': 0.3, 'color': '#a8a8ac', 'src': P8,
          'note': 'light grey legend box of SHIFT (on the cap in reality; hidden under the cap in the model)'})
# red stripes in the black area and the MAGVEL band (polygons from the p.8 vectors)
poly('deco.stripe_left', [(0, 130.61), (30.62, 130.61), (49.61, 152.31), (46.29, 152.31), (27.91, 131.31), (0, 131.31)], '#d0121b', note='red line and diagonal, left')
poly('deco.stripe_right', [(245, 130.61), (214.37, 130.61), (195.38, 152.31), (198.71, 152.31), (217.08, 131.31), (245, 131.31)], '#d0121b', note='red line and diagonal, right')
poly('deco.stripe_mid', [(51.6, 152.31), (193.39, 152.31), (212.38, 130.61), (211.05, 130.61), (192.67, 151.61), (52.32, 151.61), (33.94, 130.61), (32.62, 130.61)], '#d0121b',
     note='long red line under the levers with the inner diagonals')
poly('deco.fader_band', [(77.65, 349.0), (85.65, 340.0), (159.35, 340.0), (167.35, 349.0)], '#1a1a1b', note='black band at the front edge (crossfader trade name inside)')
for nm, pts in (('l1', [(66.27, 349), (68.95, 349), (76.95, 340), (74.27, 340)]), ('l2', [(70.96, 349), (76.31, 349), (84.31, 340), (78.96, 340)])):
    poly('deco.band_stripe_' + nm, pts, '#1a1a1b', note='black diagonal stripe beside the band')
    poly('deco.band_stripe_' + nm.replace('l', 'r'), [(mx(a), b) for a, b in pts], '#1a1a1b', note='black diagonal stripe beside the band (mirror)')
# headphones (red area, dark legends)
P.append({'id': 'headphones.icon', 'kind': 'printed_icon', 'icon': 'headphones', 'rect': [217.4, 199.9, 220.6, 203.1], 'color': DARK, 'src': P8})
txt('headphones.min', 202.5, 218.6, '-∞', 1.8, color=DARK); txt('headphones.max', 211.0, 218.6, '0', 1.8, color=DARK)
txt('headphones.cue', 226.5, 218.6, 'CUE', 1.6, color=DARK); txt('headphones.master', 236.5, 218.6, 'MASTER', 1.6, color=DARK)
P.append({'id': 'headphones.cue_ticks', 'kind': 'printed_lines', 'x': [210.01, 218.90, 228.02], 'y': [225.94, 230.86], 'color': DARK, 'line_mm': 0.5, 'src': P8})
P.append({'id': 'headphones.cue_ticks_low', 'kind': 'printed_lines', 'x': [210.01, 218.90, 228.02], 'y': [233.0, 237.92], 'color': DARK, 'line_mm': 0.5, 'src': P8})
# channel fader scales (11 rows, ends thicker), crossfader ticks
ys = [round(233.51 + 4.512 * i, 2) for i in range(11)]
for ch, xs in ((1, (69.18, 92.58)), (2, (151.93, 175.33))):
    for j, xx in enumerate(xs):
        P.append({'id': 'mixer.ch%d_scale_%d' % (ch, j), 'kind': 'printed_lines', 'x': [round(xx - 1.73, 2), round(xx + 1.73, 2)], 'y_list': ys[1:-1], 'color': DARK, 'line_mm': 0.25, 'src': P8})
        P.append({'id': 'mixer.ch%d_scale_end_%d' % (ch, j), 'kind': 'printed_lines', 'x': [round(xx - 1.8, 2), round(xx + 1.8, 2)], 'y_list': [ys[0], ys[-1]], 'color': DARK, 'line_mm': 0.5, 'src': P8})
P.append({'id': 'mixer.xf_ticks_top', 'kind': 'printed_lines', 'x': [100.16, 122.39, 144.53], 'y': [307.9, 311.3], 'color': DARK, 'line_mm': 0.45, 'src': P8})
P.append({'id': 'mixer.xf_ticks_bottom', 'kind': 'printed_lines', 'x': [100.16, 122.39, 144.53], 'y': [330.6, 334.0], 'color': DARK, 'line_mm': 0.45, 'src': P8})
# level meter window and legends
P.append({'id': 'mixer.meter_window', 'kind': 'printed_fill', 'rect': [106.9, 229.73, 138.1, 281.18], 'r': 0.8, 'color': '#7c1014', 'src': P8,
          'note': 'red translucent window (render: lighter than the plate, thin light frame)'})
P.append({'id': 'mixer.meter_frame', 'kind': 'printed_frame', 'rect': [106.9, 229.73, 138.1, 281.18], 'r': 0.8, 'color': '#e2585c', 'line_mm': 0.3, 'src': TOPR})
txt('mixer.meter_head', 122.5, 232.0, 'CH 1  MASTER  CH 2', 1.45, w=30.0, color=DARK)
for i, db in enumerate([12, 6, 3, 0, -3, -6, -15]):
    yy = round(238.18 + 5.45 * i, 2)
    txt('mixer.meter_db_l%d' % i, 117.2, yy, str(db), 1.45, w=4.0, color=DARK); txt('mixer.meter_db_r%d' % i, 127.8, yy, str(db), 1.45, w=4.0, color=DARK)
txt('mixer.meter_db_l', 117.2, 274.5, 'dB', 1.3, color=DARK); txt('mixer.meter_db_r', 127.8, 274.5, 'dB', 1.3, color=DARK)
box('mixer.rev', 122.5, 277.4, 7.21, 3.34, 'REV', color='#101012', tcol='#f2f2f2', size=1.6)
# screws (render): dark heads, a red ring on the black area
P.append({'id': 'body.panel_screws', 'kind': 'panel_screws', 'src': TOPR, 'dia': 5.0,
          'screw_list': [[9.75, 9.0], [235.25, 9.0], [9.75, 145.3], [235.25, 145.3], [9.75, 253.9], [235.25, 253.9], [9.75, 337.9], [235.25, 337.9]],
          'note': 'eight dark screw heads (Hough fit on the render: x 9.6-9.9 and 234.8-235.1); the four on the black area sit in red rings; drawn by model/extra.js'})
# brand marks (never drawn)
for id, r, note in (('deco.software_logo', [5.0, 204.0, 40.0, 216.0], 'software partner wordmark, lower left'),
                    ('deco.maker_logo', [98.0, 207.0, 148.0, 218.0], 'maker wordmark above the meter'),
                    ('deco.model_name', [8.0, 223.0, 42.0, 236.0], '"PERFORMANCE MIXER" descriptor and model name'),
                    ('deco.fader_logo', [90.0, 341.0, 158.0, 348.0], 'crossfader trade name in the front band')):
    P.append({'id': id, 'kind': 'brand_mark', 'rect': r, 'note': note + '; leave blank', 'src': TOPR})
top_prints = P

# ------------------------------------------------------------------ faces
def F(id, type, name, ref, x, z, src=P9, cf=None, **kw):
    o = {'id': id, 'name': name, 'type': type, 'manual_ref': ref, 'x': round(x, 2), 'z': round(z, 2)}
    o.update(kw); o['conf'] = cf or {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.4, 'size': 0.4}}; o['src'] = src
    return o
fk = lambda id, nm, ref, x, z, lab, **kw: F('front.' + id, 'knob', nm, ref, x, z, dia=11.2, skirt_dia=13.21, protrude=9.7, style='knob_pointer', label=lab, print_label=False,
                                         surface='front', cf={'pos': 'drw', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 0.4, 'size': 0.4, 'h': 1.0}},
                                         notes='knurled 13.2 mm in the drawing; reaches 9.7 mm past the front edge of the top plate (p.8: knob fronts at y 358.7)', **kw)
front = [fk('mic_level', 'MIC LEVEL', 'p38', 23.13, 57.72, 'MIC LEVEL'), fk('aux_level', 'AUX LEVEL', 'p39', 54.13, 57.72, 'AUX LEVEL'),
         fk('xf_feeling', 'Crossfader FEELING ADJUST (LIGHT - HEAVY)', 'p35 #1', 122.62, 57.73, 'FEELING ADJUST')]
front.append(F('front.phones_3_5', 'socket', 'PHONES 3.5 mm stereo mini', 'p36', 191.5, 56.94, dia=10.0, protrude=1.0, style='jack_3_5', surface='front',
               notes='black bezel 10.0, hole 4.64 (drawing)'))
front.append(F('front.phones_6_35', 'socket', 'PHONES 1/4" (6.35 mm) stereo', 'p36', 215.5, 57.2, dia=11.6, style='jack_6_35 gold', surface='front', label='PHONES', print_label=False,
               notes='gold-coloured ring in the real photo'))
front_prints = []
def fpr(o): front_prints.append(o)
def ftxt(x, z, t, size=1.9, color=None):
    o = {'kind': 'printed_text', 'x': x, 'z': z, 'text': t, 'size': size}
    if color: o['color'] = color
    fpr(o)
fpr({'kind': 'recess', 'rect_xz': [77.5, 32.05, 167.5, 85.05], 'r': 0.6, 'color': '#0c0c0d', 'chamfer_bottom_mm': 7.0, 'src': P9,
     'note': 'window frame: dark gloss border around the transparent panel; lower corners chamfered (model/extra.js)'})
fpr({'kind': 'recess', 'rect_xz': [83.1, 37.65, 161.9, 80.45], 'r': 0.4, 'color': '#3a3d42', 'chamfer_bottom_mm': 5.0, 'src': P9,
     'note': 'transparent smoked panel showing the crossfader feeling mechanism (maker: transparent "window" on the front panel); mechanism hint drawn by model/extra.js'})
for x, z, t, s in ((23.13, 73.7, 'MIC', 2.0), (23.13, 69.4, 'LEVEL', 2.0), (16.3, 48.3, '-∞', 1.7), (29.6, 48.3, '0', 1.6),
                   (54.13, 73.7, 'AUX', 2.0), (54.13, 69.4, 'LEVEL', 2.0), (47.3, 48.3, '-∞', 1.7), (60.6, 48.3, '0', 1.6),
                   (97.4, 57.2, 'CROSSFADER', 2.0), (148.0, 57.2, 'FEELING ADJUST', 2.0), (114.7, 47.6, 'LIGHT', 1.5), (130.7, 47.6, 'HEAVY', 1.5),
                   (203.5, 71.2, 'PHONES', 2.0)):
    ftxt(x, z, t, s)
for i in range(11):  # FEELING ADJUST dot scale
    a = math.radians(225 - 27 * i)
    ftxt(round(122.62 + 8.9 * math.cos(a), 2), round(57.73 + 8.9 * math.sin(a), 2), '•', 1.3)
fpr({'kind': 'printed_line', 'rect_xz': [197.5, 56.95, 209.5, 57.3], 'note': 'line between the two PHONES jacks'})

rear = []
def R(id, type, name, ref, xrv, z, **kw):
    kw.setdefault('src', P10)
    o = F(id, type, name, ref, W - xrv, z, **kw); o['x_rear_view'] = round(xrv, 2); o['surface'] = 'rear'; o.setdefault('print_label', False)
    return o
rear.append(R('rear.power', 'button', 'Power switch (rocker, ON / OFF)', 'p20 #1', 21.5, 54.45, w=12.0, d=10.0, protrude=4.07, frame={'w': 21.0, 'hgt': 15.0}, style='rubber',
              notes='rocker 21 x 15 frame; protrudes 4.07 mm behind the rear face (top drawing)'))
rear.append(R('rear.usb_power', 'socket', 'USB Type-C, power only (5 V 500 mA)', 'p20 #2', 22.5, 17.6, w=9.5, hgt=3.75, opening={'w': 8.6, 'hgt': 3.0}, style='usb_c',
              notes='marked with a plug icon; the unit is bus powered (maker: USB Type-C bus powered, 5 V / 500 mA)'))
rear.append(R('rear.usb_pc', 'socket', 'USB Type-C to the computer (power and audio/MIDI)', 'p20 #3', 42.5, 17.6, w=10.5, hgt=4.75, opening={'w': 8.6, 'hgt': 3.0}, style='usb_c',
              notes='marked with a laptop icon and a thick rounded frame (drawing)'))
rear.append(R('rear.master1_r', 'socket', 'MASTER 1 R (XLR balanced)', 'p23', 63.5, 29.15, dia=22.2, style='xlr_male', label='R'))
rear.append(R('rear.master1_l', 'socket', 'MASTER 1 L (XLR balanced)', 'p23', 89.51, 29.15, dia=22.2, style='xlr_male', label='L'))
for grp, xrv, nm in (('booth', 113.5, 'BOOTH (MASTER 2)'), ('ch2', 144.0, 'CH 2 LINE/PHONO'), ('ch1', 174.49, 'CH 1 LINE/PHONO'), ('aux', 194.5, 'AUX')):
    rear.append(R('rear.%s_l' % grp, 'socket', '%s L (RCA)' % nm, 'p20', xrv, 36.45, dia=11.5, protrude=4.9, style='rca_white', label='L',
                  notes='RCA shells reach 4.9 mm behind the rear face (top drawing)'))
    rear.append(R('rear.%s_r' % grp, 'socket', '%s R (RCA)' % nm, 'p20', xrv, 22.45, dia=11.5, protrude=4.9, style='rca_red', label='R'))
for ch, xrv in ((2, 129.0), (1, 159.5)):
    rear.append(R('rear.ch%d_line_phono' % ch, 'switch', 'CH %d LINE / PHONO selector' % ch, 'p20', xrv, 20.95, w=4.5, hgt=3.0, protrude=1.6, shape='slide', style='slide', position=0,
                  notes='small slide switch 5.5 x 4.0 (drawing); slides sideways on the unit'))
rear.append(R('rear.mic', 'socket', 'MIC (XLR / 1/4" TRS combo, balanced)', 'p20', 219.59, 30.95, dia=24.78, protrude=3.9, style='combo'))
rear.append(R('rear.signal_gnd', 'terminal', 'SIGNAL GND', 'p20', 153.4, 60.85, dia=10.0, protrude=3.2, style='ground', notes='thumb nut 10 mm, 3.2 mm proud (top drawing)'))
rear.append(R('rear.kensington', 'socket', 'Kensington security slot', 'p20', 219.6, 60.85, w=3.1, hgt=7.1, style='kensington'))
rear_prints = []
def rtxt(xrv, z, t, size=1.9, **kw):
    o = {'kind': 'printed_text', 'x': round(W - xrv, 2), 'x_rear_view': xrv, 'z': z, 'text': t, 'size': size}; o.update(kw); rear_prints.append(o)
BAND = '#bdb9ae'
for x0, x1, t in ((50.07, 102.9, 'MASTER 1'), (103.5, 124.2, 'BOOTH'), (124.8, 154.7, 'CH 2'), (155.3, 185.2, 'CH 1'), (185.8, 205.2, 'AUX'), (205.8, 233.1, 'MIC')):
    rear_prints.append({'kind': 'printed_box', 'rect_xz_rear_view': [x0, 48.8, x1, 53.3], 'color': BAND, 'text': t, 'text_color': '#111112', 'src': P10})
    rear_prints.append({'kind': 'printed_frame', 'rect_xz_rear_view': [x0, 12.42, x1, 48.8], 'r': 0.6, 'color': BAND, 'src': P10})
rear_prints.append({'kind': 'printed_frame', 'rect_xz_rear_view': [10.9, 46.95, 32.1, 61.95], 'r': 1.0, 'color': '#5a5a5e', 'src': P10, 'note': 'rocker frame'})
rear_prints.append({'kind': 'printed_frame', 'rect_xz_rear_view': [36.6, 14.4, 48.4, 20.8], 'r': 2.4, 'color': '#d8d8dc', 'src': P10, 'note': 'thick rounded frame around the PC port'})
for xrv, z, t, s in ((17.0, 66.4, 'ON •', 1.9), (30.0, 66.4, '• OFF', 1.9), (72.5, 45.4, 'R', 1.7), (98.0, 45.4, 'L', 1.7), (80.0, 13.5, '1 GND  ⦿  2 HOT  3 COLD', 1.4),
                     (113.9, 44.6, '(MASTER 2)', 1.7), (121.3, 40.6, 'L', 1.7), (121.3, 17.0, 'R', 1.7), (151.8, 40.6, 'L', 1.7), (151.8, 17.0, 'R', 1.7),
                     (182.3, 40.6, 'L', 1.7), (182.3, 17.0, 'R', 1.7), (202.3, 40.6, 'L', 1.7), (202.3, 17.0, 'R', 1.7),
                     (128.0, 30.0, 'LINE', 1.5), (135.5, 28.3, 'PHONO', 1.5), (158.5, 30.0, 'LINE', 1.5), (166.0, 28.3, 'PHONO', 1.5),
                     (219.6, 13.0, 'BALANCED', 1.7), (175.5, 60.5, 'SIGNAL GND', 1.7)):
    rtxt(xrv, z, t, s)
rear_prints.append({'kind': 'printed_icon_face', 'icon': 'power_plug', 'x_rear_view': 16.5, 'z': 23.8, 'size': 3.0, 'src': P10, 'note': 'plug icon above the power port (model/extra.js)'})
rear_prints.append({'kind': 'printed_icon_face', 'icon': 'laptop', 'x_rear_view': 34.0, 'z': 30.5, 'size': 4.0, 'src': P10, 'note': 'laptop icon above the PC port, joined to it by a line (model/extra.js)'})
rear_prints.append({'kind': 'printed_icon_face', 'icon': 'lock', 'x_rear_view': 212.5, 'z': 61.0, 'size': 3.0, 'src': P10, 'note': 'Kensington lock icon (model/extra.js)'})
for r, note in (([97.0, 72.0, 148.0, 78.5], 'maker wordmark'), ([183.0, 71.0, 212.0, 79.0], 'software partner wordmark'), ([52.0, 58.0, 80.0, 65.0], 'model name')):
    rear_prints.append({'kind': 'brand_mark', 'rect_xz_rear_view': r, 'note': note + '; leave blank', 'src': P10})

# ------------------------------------------------------------------ dossier
pub = lambda v, note=None: V(v, 'pub', NEWS, note)
src_urls = {e['file']: e.get('url') for e in json.load(open(os.path.join(DEV, 'raw/sources.json'))) if e.get('file')}
def link(f, kind, owner, notes):
    return {'url': src_urls.get(f), 'kind': kind, 'owner': owner, 'saved_as': 'raw/' + f, 'notes': notes}

dossier = {
    'schema_version': '1.1', 'id': 'djm-s5', 'generated': datetime.date.today().isoformat(),
    'identity': {
        'brand': 'Pioneer DJ', 'model': 'DJM-S5', 'maker': 'AlphaTheta Corporation (Pioneer DJ brand), Yokohama, Japan',
        'category': 'mixer', 'decks': 2, 'mixer_channels': 2,
        'year_released': V(2022, 'pub', NEWS, 'maker news item dated 31 May 2022'),
        'item_no': None,
        'naming': 'Show as "in the style of a 2-channel battle mixer"; never as the maker\'s or as affiliated.',
        'variants': [{'model': None, 'note': 'none known: one colour only (gloss red lower plate, black upper print, black body); Digital DJ Tips: "no other colours are available". No special edition found in the saved sources.',
                      'c': '3p', 'src': DDJT}],
        'sibling': 'DJM-S7 and DJM-S11 (same family, wider and deeper; the S11 has its own dossier). The S5 shares the effect lever and MAGVEL FADER PRO crossfader idea but has its own smaller body.',
        'layout': 'battle mixer: two channel strips (TRIM, 3-band EQ, FILTER) beside a centre column (MASTER, BOOTH, BROWSE, BEAT, LEVEL/DEPTH), FX/CUT keys and effect levers, 4 pads per deck, faders and crossfader on the red lower plate',
    },
    'coordinate_system': {
        'units': 'mm', 'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ',
        'front_panel': 'the face toward the DJ: x as on top (from the left end), z up from the desk',
        'rear_panel': 'x as on top; x_rear_view = 245 - x is measured from the left as seen from behind; z up from the desk',
        'left_panel': 'the left end face: y as on top, z up from the desk', 'right_panel': 'the right end face: y as on top, z up from the desk',
        'heights': 'h is height above the top face (87.35 mm above the desk); the top plate is 2.29 mm thick',
        'note': 'Top face is 245.0 x 349.0 mm; the published depth 363.5 mm includes the front knobs (9.7 mm) and the rear RCA shells (4.9 mm): the drawing sums to 363.6 mm.',
    },
    'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party', 'drw': 'measured on the maker\'s to-scale vector drawing in the manual (DRI1776A p.8 top, p.9 front, p.10 rear; scaled so the width is the published 245.0 mm)',
                        'photo': 'measured on a maker render or photo scaled by a published size', 'est': 'estimate', 'mem': 'model memory, not checked'},
    'body': {
        'published': {'width_mm': pub(245.0), 'depth_mm': pub(363.5), 'height_mm': pub(107.9), 'weight_kg': pub(3.4, '7.5 lb'),
                      'also': [V('245 x 363.5 x 107.9 mm (maximum dimensions), 3.4 kg / 7.5 lbs', 'pub', P76), V('245.0 x 363.5 x 107.9 mm (9.65 x 14.31 x 4.25 inch)', 'pub', PROD),
                               V('245.0 x 363.5 x 107.9 mm', 'pub', OLDSPEC)],
                      'conflicts': ['Task list (devices.json) gives 267 x 386.3 x 108.3 mm. No saved maker page, manual, review or retailer page states that figure; it is close to the DJM-S7 (267 x 397.4 x 107.9 on the maker comparison table). Not used; the maker figure 245 x 363.5 x 107.9 is used and agrees with the drawing.',
                                    'Pad size: maker 20.6 x 20.6 mm (product page, reviews); the p.8 drawing shows a 19.8 mm top face inside a 23.9 mm opening. The model uses the published 20.6 (probably the pad base).']},
        'measured': {
            'top_face_width_mm': V(245.0, 'drw', P8, 'outline path 338: 207.256 pt wide; scale 1.182113 mm/pt from the published width'),
            'top_face_depth_mm': V(349.0, 'drw', P8, 'outline 295.237 pt x 1.182113; maker top render gives 349.2 (12.5265 px/mm)'),
            'overall_depth_mm': V(363.6, 'drw', P8, 'rear RCA shells (4.9) + top face + front knobs (9.7); published 363.5'),
            'top_face_above_desk_mm': V(TOP, 'drw', P9, 'top plate z 85.06-87.35 in the front elevation'),
            'top_plate_thickness_mm': V(PLATE, 'drw', P9),
            'overall_height_mm': V(107.75, 'drw', P9, 'front outline 419.516 pt wide scaled to 245 mm: 107.75 mm to the knob pointers (published 107.9, -0.14 %)'),
            'underside_above_desk_mm': V(FOOT, 'drw', P9, 'corner blocks end at z 3.85; feet z 0-3.85'),
            'tallest_part_above_top_mm': V(20.4, 'drw', P9, 'EQ / MASTER / BOOTH knobs with pointers (107.75 - 87.35)'),
            'end_chamfer': {'vertical_to_z': 16.94, 'bottom_inset_mm': 10.6, 'at_z': FOOT, 'wall_inset_mm': 1.0, 'wall_top_z': 85.06, 'c': 'drw', 'src': P9,
                            'note': 'end walls stand 1.0 mm inside the top plate edge, run vertical down to z 16.94, then chamfer in to 10.6 mm at z 3.85 (front and rear elevations)'},
            'scale_checks': ['Drawing p.8 scaled to 245.0 mm wide gives a 349.0 mm deep top face; the orthographic maker top render (12.5265 px/mm from the width) gives 349.2 mm (+0.06 %).',
                             'Overall depth on p.8 (rear RCA shells to front knob tops) 363.6 mm vs published 363.5 (+0.03 %).',
                             'Front elevation p.9 scaled to 245.0 mm gives 107.75 mm height (published 107.9, -0.14 %); rear p.10 the same.',
                             'Drawn circles are round (knob outlines 16.0 x 16.0); x and y scales agree within 0.1 %.',
                             'Hough circle fit on the render: knob centres within 0.25 mm of the drawing (e.g. HI 69.73/19.44 vs 69.51/19.60; MASTER 122.42/19.68 vs 122.51/19.60; TRIM 31.25/47.22 vs 31.30/47.11; HP LEVEL 207.04/211.11 vs 207.0/211.0; BROWSE 122.50/86.66 vs 122.5/86.6).',
                             'Pads: drawn 19.8 face vs published 20.6 (see conflicts).']},
        'silhouette_top': {'shape': 'rectangle', 'corner_radius_mm': V(3.0, 'drw', P8), 'outline_mm': [[0, 0], [245.0, 0], [245.0, 349.0], [0, 349.0]],
                           'extras': 'front knobs 9.7 mm proud of the front edge; rear RCA shells 4.9 mm behind the rear edge'},
        'modules': [
            {'id': 'lower_panel', 'rect': [0.0, 0.0, 245.0, 349.0], 'color': None, 'note': 'gloss red metal top plate (the engine top colour); "red gloss section on the top plate" (maker)'},
            {'id': 'upper_panel', 'rect': [0.8, 0.8, 244.2, 197.53], 'r': 2.3, 'color': BLACK,
             'note': 'black print over the upper part of the plate (p.8 path 6, y 0-197.53); a thin red rim stays at the plate edges (render, real photo)'}],
        'seams': [],
        'end_caps': None,
        'underside': 'the unit stands on four corner blocks with ribbed chamfer bands; between them the underside is cut up (front and rear x 50-195 to z 13.5, sides y 113-230 to about z 17). Geometry in body.base_blocks. No underside photo.',
        'base_blocks': {'corner_blocks': [{'x0': 0.0, 'x1': 50.0, 'y0': 0.0, 'y1': 113.0}, {'x0': 195.0, 'x1': 245.0, 'y0': 0.0, 'y1': 113.0},
                                        {'x0': 0.0, 'x1': 50.0, 'y0': 230.0, 'y1': 349.0}, {'x0': 195.0, 'x1': 245.0, 'y0': 230.0, 'y1': 349.0}],
                      'block_bottom_z': FOOT, 'block_inner_slope_mm': 7.0, 'block_y_slope_mm': 10.0, 'cut_z': 13.5, 'rib_count': 5, 'cut_z_front_mm': V(13.5, 'drw', P9, 'front and rear elevations: underside cut x 50-195 up to z 13.5'),
                      'cut_z_side_mm': V(17.0, 'photo', SIDEP, 'side photo: cut y about 113-230 up to z 17 with slanted ends'),
                      'centre_belly': {'x0': 67.5, 'x1': 177.5, 'y0': 60.0, 'y1': 290.0, 'z_strip': [2.85, 3.85], 'c': 'drw', 'src': P9, 'note': 'a strip seen in both elevations under the cut; y extent unknown (est 60-290)'},
                      'rib_bands': V('ribbed chamfer bands on the corner blocks (5-6 grooves)', 'photo', SIDEP),
                      'note': 'the unit stands on four corner blocks; between them the underside is cut up (front and rear x 50-195, sides y 113-230). No underside photo: y ranges from the side photo, belly extent estimated.'},
        'front_window': {'outer': [77.5, 32.05, 167.5, 85.05], 'inner': [83.1, 37.65, 161.9, 80.45], 'c': 'drw', 'src': P9,
                         'note': 'transparent panel over the crossfader feeling-adjust mechanism ("unique transparent window on the front panel", maker news); lower corners chamfered'},
        'feet': {'count': 4, 'shape': 'rubber pads under the corner blocks', 'size_mm': V([20.0, 20.0], 'est', P9, 'width 20 mm along x from the front and rear elevations; depth unknown'),
                 'height_mm': V(FOOT, 'drw', P9), 'centres_mm': [{'x': 33.5, 'y': 45.0}, {'x': 211.5, 'y': 45.0}, {'x': 33.5, 'y': 304.0}, {'x': 211.5, 'y': 304.0}],
                 'conf': {'pos': 'est', 'tol_mm': {'pos': 20.0}}, 'src': P9, 'note': 'x from the elevations (x 23.5-43.5 and 201.5-221.5); y placed under the corner blocks (no underside photo found)'},
        'side_insets': [],
        'top_plate_finish': 'gloss red metal plate; upper part printed black (satin); white legends on black, black legends on red; grey print boxes with white text',
        'engine': {'body_color': '#26262a', 'face_color': '#26262a', 'top_color': RED, 'legend_color': '#eeeef0', 'legend_dim_color': '#c8c8cc',
                   'top_roughness': 0.55, 'top_metalness': 0.0, 'body_roughness': 0.82, 'top_plate_mm': PLATE, 'top_plate_color': '#a00c14'},
    },
    'materials': [
        {'part': 'housing', 'material': V('plastic casing over an inner metal chassis', '3p', TT, '"inner metal chassis with a plastic casing and a metal faceplate"'), 'finish': 'matte black (reads dark grey in daylight photos)', 'color': '#26262a'},
        {'part': 'top plate', 'material': V('metal faceplate', '3p', DDJT, '"metal top plate and rather striking red paint scheme"'), 'finish': 'gloss red, black print on the upper part', 'color': RED,
         'also': V('red gloss section on the top plate; top plate split into bright red gloss and black sections', 'pub', NEWS)},
        {'part': 'front window', 'material': V('clear plastic panel', '3p', GITM, '"a clear plastic panel gives you a view ... of the adjust mechanism of the crossfader"'), 'finish': 'smoked transparent', 'color': '#3a3d42'},
        {'part': 'knobs', 'material': V('plastic, knurled, soft touch', '3p', GITM), 'finish': 'black with white pointer; FILTER knurled black with a metal-look edge in the maker render', 'color': '#18191b'},
        {'part': 'fader caps', 'material': V('plastic', 'photo', TOPR), 'finish': 'black gloss with a white line', 'color': '#18181a'},
        {'part': 'pads', 'material': V('hard plastic "click" pads, RGB lit', 'pub', PROD, 'Performance Pad type: Click'), 'finish': 'translucent; white when unlit', 'color': 'RGB',
         'also': V('hard plastic buttons rather than rubber pads', '3p', TT)},
        {'part': 'keys', 'material': V('plastic caps with lit frames', 'photo', TOPR), 'finish': 'black faces with white lit frames (FX/CUT), grey frames (LOAD, BEAT, SHIFT, MODE), red PAD 5-8', 'color': '#121214'},
    ],
    'specs': {
        'software': [V('Serato DJ Pro (unlocks Serato DJ Pro and DVS)', 'pub', PROD)],
        'decks': V(2, 'pub', NEWS), 'channels': 2,
        'pads': V('4 performance pads per deck (5-8 via PAD 5-8), 20.6 x 20.6 mm, click type', 'pub', PROD),
        'faders': {'crossfader': V('MAGVEL FADER PRO (magnetic)', 'pub', NEWS), 'channel_slot_mm': V(52.1, 'drw', P8, 'slot 229.95-282.05; 11 scale rows over 45.1 mm'),
                   'crossfader_slot_mm': V(55.2, 'drw', P8), 'cue_fader': V('headphones cue fader CH1 / CH2', 'pub', MAN + '#page=36')},
        'fx': V('Serato FX via 6 FX/CUT keys, 2 effect levers, LEVEL/DEPTH, BEAT < >; SCRATCH CUTTER', 'pub', NEWS),
        'usb': V('2 x USB Type-C (one power only, one to the computer)', 'pub', P76),
        'audio': {'sample_rate': V('48 kHz', 'pub', P76), 'da': V('24 bit', 'pub', P76), 'ad': V('24 bit', 'pub', P76),
                  'frequency_response': V('20 Hz to 20 kHz', 'pub', P76),
                  'snr_db': V('USB 108, LINE 94, PHONO 82, MIC 75, AUX 94', 'pub', P76), 'thd': V('USB 0.003 %, LINE 0.007 %', 'pub', P76),
                  'inputs': V('LINE -12 dBu / 47 kohm; PHONO -52 dBu / 47 kohm; MIC -57 dBu / 3.3 kohm; AUX -12 dBu / 47 kohm', 'pub', P76),
                  'max_input': V('PHONO -17.8 dBu; LINE +11 dBu; MIC +2.3 dBu; AUX +11 dBu (0 dB) / -1 dBu (12 dB)', 'pub', P76),
                  'outputs': V('MASTER 1 -2 dBu / 10 kohm / 430 ohm (rated +14 dBu); BOOTH -6 dBu / 10 kohm / 400 ohm (rated +10 dBu); PHONES +3 dBu / 32 ohm / 10 ohm', 'pub', P76),
                  'crosstalk_db': V('LINE 82', 'pub', P76), 'eq': V('HI / MID / LOW -inf to +6 dB at 20 kHz / 1 kHz / 20 Hz', 'pub', P76)},
        'terminals': V('2 x LINE/PHONO RCA, MIC XLR / 1/4" TRS combo, AUX RCA, MASTER 1 XLR, BOOTH (MASTER 2) RCA, PHONES 1/4" and 3.5 mm, 2 x USB Type-C', 'pub', P77),
        'power': {'spec': V('USB Type-C bus powered, 5 V / 500 mA', 'pub', NEWS)},
        'price': V('USD 839', 'pub', PROD),
    },
    'io': [{'panel': c.get('surface'), 'id': c['id'], 'type': c['style'] if c['type'] in ('socket', 'terminal') else c['type'], 'role': c['name'], 'count': 1}
           for c in front + rear if c['type'] in ('socket', 'terminal', 'switch')],
    'top_panel': {'size_mm': [W, D], 'controls': top_controls, 'panels_and_prints': top_prints, 'wells': [],
                  'print_source': 'legends from the p.8 drawing and the maker top render, redrawn as our own type; brand_mark zones left blank'},
    'left_panel': {'size_mm': [D, TOP], 'controls': [], 'prints': [], 'note': 'plain end wall; corner blocks with ribbed chamfer bands at the bottom (body.underside)'},
    'right_panel': {'size_mm': [D, TOP], 'controls': [], 'prints': [], 'note': 'as the left end'},
    'front_panel': {'size_mm': [W, TOP], 'controls': front, 'prints': front_prints},
    'rear_panel': {'size_mm': [W, TOP], 'controls': rear, 'prints': rear_prints},
    'internals': {
        'known': ['Spare parts (Bop DJ): Audio and PC USB PCB 704-061-C534 (real board photo in raw/internals) and MPU adaptor PCB 704-061-C535 (no photo).',
                  'DJ TechTools: inner metal chassis with a plastic casing and a metal faceplate; faders sit under the plate.',
                  'Front window shows the crossfader feeling-adjust gears (real photo bonedo_09).'],
        'not_known': ['board outlines and positions', 'screw count on the underside', 'feet y positions', 'service manual (none published)'],
        'src': ['raw/pages/bopdj-usb.txt', 'raw/pages/bopdj-mpu.txt', TT],
        'photos': ['raw/internals/bopdj_704-061-c534.jpg'],
    },
    'models_3d': {'exact': None, 'nearest': [], 'searched': ['Sketchfab API (djm-s5, pioneer djm s5, djm s5, pioneer djm): none; CGTrader / GrabCAD / TurboSquid web search: none'],
                  'technique_refs': 'see /mnt/project-files/gear-builder/refs3d/TECHNIQUES.md'},
    'reference_files': json.load(open(os.path.join(DEV, 'raw/sources.json'))),
    'reference_links': [
        link('pages/pioneerdj-news.txt', 'news', 'maker', '31 May 2022 launch; 245 x 363.5 x 107.9 mm, 3.4 kg / 7.5 lb; USB Type-C bus powered 5 V / 500 mA; red gloss top section, transparent front window'),
        link('pages/pioneerdj-prod.txt', 'page', 'maker', '245.0 x 363.5 x 107.9 mm; pad size 20.6 x 20.6 mm, click type; USD 839'),
        link('pages/pioneerdj_old_djm-s5_gloss-red_specifications_wayback.txt', 'page', 'maker', 'old specification page (Wayback): same dimensions'),
        link('pages/bonedo1.txt', 'review', 'bonedo', 'pads 20,6 x 20,6 mm; front window shows the crossfader weight screw; real-unit photos (top, side, front, back)'),
        link('pages/digitaldjtips.txt', 'review', 'Digital DJ Tips', 'metal top plate, red paint, no other colours available; click pads'),
        link('pages/djtechtools.txt', 'review', 'DJ TechTools', 'inner metal chassis, plastic casing, metal faceplate; hard plastic pads; real-unit photos'),
        link('pages/getinthemix.txt', 'review', 'Get In The Mix', 'plastic body, metal faceplate, clear plastic front panel'),
        link('pages/wearecrossfader.txt', 'review', 'We Are Crossfader', 'gloss red faceplate, window showing the tension mechanism'),
        link('pages/bopdj-usb.txt', 'parts', 'Bop DJ', 'Audio and PC USB PCB 704-061-C534'),
        link('pages/bopdj-mpu.txt', 'parts', 'Bop DJ', 'MPU adaptor PCB 704-061-C535'),
        link('pages/serato_hardware_pioneer-djm-s5.txt', 'page', 'Serato', 'hardware page; top, front and rear renders'),
    ],
    'gaps': ['No underside photo or drawing: feet y positions, the centre belly extent and the corner-block y ranges are estimates (blocks from one side photo).',
             'No straight-on end (side) drawing: end walls taken as plain, with the elevation chamfer.',
             'Effect lever, TRIM, LEVEL/DEPTH and BROWSE heights are hidden in the elevations (estimated).',
             'devices.json size 267 x 386.3 x 108.3 is not in any saved source (maker 245 x 363.5 x 107.9 used).',
             'Pad, key and meter colours are as rendered by the maker (lit); a real unpowered unit shows white pads and grey keys.',
             'No service manual, no teardown, no FCC filing (no radio).',
             'No 3D model was found or used.'],
}

out = os.path.join(DEV, 'dossier.json')
json.dump(dossier, open(out, 'w'), indent=1, ensure_ascii=False)
n = {'top': len(top_controls), 'front': len(front), 'rear': len(rear), 'prints': len(top_prints)}
print('wrote', out, n)
