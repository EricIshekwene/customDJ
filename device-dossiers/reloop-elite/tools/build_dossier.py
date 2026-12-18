"""Write dossier.json for reloop-elite from the measured values (manual 238128 IM p.14 top, p.15 front and rear vectors;
maker top render for colours; real photos for the underside). usage: python3 -I tools/build_dossier.py <device folder>
All top positions are mm from the rear-left corner of the top face (x right, y toward the DJ).
Drawing scale: the p.14 top-face outline (467.433 pt) = 290.0 mm -> 0.620412 mm/pt; it then comes out 290.00 x 400.00 mm.
The p.15 elevations are drawn at the same scale, centred on the unit centre."""
import json, sys, os, math, datetime

DEV = sys.argv[1] if len(sys.argv) > 1 else '.'
MAN = 'raw/manuals/reloop_elite_238128_IM.pdf'
P14, P15, P18, P20 = MAN + '#page=14', MAN + '#page=15', MAN + '#page=18', MAN + '#page=20'
TOPR = 'raw/photos-official/reloop_238128_TP.jpg'
FRR = 'raw/photos-official/reloop_238128_FR.jpg'
UNDER = 'raw/photos-retailer/thomann_459794_11_14243773.jpg'
SIDEP = 'raw/photos-other/bonedo_04_Reloop_Elite_Seitenansicht.jpg'
PROD = 'raw/pages/reloop_elite_product_page.txt'
WAY = 'raw/pages/wayback_20191014_reloop-elite_product_page.txt'
BON = 'raw/pages/bonedo_reloop-elite-test.txt'
DDJT = 'raw/pages/digitaldjtips_reloop-elite-review.txt'
THO = 'raw/pages/thomann_uk_reloop-elite.txt'
GC = 'raw/pages/guitarcenter_reloop-elite.txt'
MF = 'raw/pages/musiciansfriend_reloop-elite.txt'
FAQ = 'raw/pages/reloop_elite_faq.txt'
W, D = 290.0, 400.0            # top face (plate) from the p.14 outline
TOP, FOOT, PLATE = 86.40, 3.0, 3.0   # plate top above the desk, foot height, plate thickness (p.15 front elevation)
MX = 290.0                     # right half = 290 - x of the left half (mirrored), except the pad blocks (+139)
PADX = 139.0

CYAN, RED, YEL, WHITE, SALMON, BLUE = '#2fb6ea', '#ff5d3a', '#f7c63a', '#f2f2f4', '#f28f8f', '#1d8fe0'
KEYCAP = '#121316'
LEG, DIM, BOXC, BOXT = '#e8e8ea', '#b8b8bc', '#8d8f95', '#1a1a1d'


def V(v, c, src=None, note=None):
    o = {'v': v, 'c': c, 'src': src}
    if note: o['note'] = note
    return o


def conf(pos='drw', size='drw', h='drw', tp=0.3, ts=0.3, th=0.8):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}


def C(id, section, type, name, ref, x, y, src=P14, cf=None, **kw):
    o = {'id': id, 'section': section, 'type': type, 'name': name, 'manual_ref': ref, 'x': round(x, 2), 'y': round(y, 2)}
    o.update(kw); o['surface'] = 'top'; o['conf'] = cf or conf(); o['src'] = src
    return o


def gap(cy, half, ly):  # label_gap_mm so the engine's label lands on the drawing's legend line
    return round(cy - half - ly, 2)


m = lambda x: round(MX - x, 2)

# ------------------------------------------------------------------ deck sections (FX unit, loop, pads)
KEYH = dict(h=2.2, cf=conf(h='est', th=1.0))


def key(id, s, name, x, y, w, d, light, text=None, icon=None, style='framed', ref='p14 (section)', **kw):
    o = C(id, s, 'button', name, ref, x, y, w=w, d=d, hole={'w': round(w + 0.7, 2), 'd': round(d + 0.7, 2)}, corner_r=1.0, shape='rounded_rect',
          style=style, light=light, cap_color=KEYCAP, **KEYH, **kw)
    if text: o['cap_text'] = text
    if icon: o['cap_icon'] = icon
    return o


def deck(n):
    s = 'deck_left' if n == 1 else 'deck_right'; f = (lambda x: x) if n == 1 else m
    k = lambda id: '%s.%s' % (s, id)
    c = []
    c.append(C(k('oled'), s, 'display', 'FX unit %d OLED display' % n, 'p14 A / p20 (effect displays)', f(43.5), 23.0, w=57.6, d=33.5, h=0.6,
               screen={'x': f(43.5), 'y': 23.0, 'w': 38.0, 'd': 16.0}, style='oled', accent='#e6e6e8', bezel_mm=1.0,
               function='effect names (3 slots or the extended effect), effect bank BPM, beat length (manual p.20)',
               cf=conf(h='est', th=0.5), notes='window 57.6 x 33.5 mm with a 38 x 16 mm OLED area in the drawing; screen content is our own generic drawing'))
    fxx = (20.5, 43.5, 66.5) if n == 1 else (m(66.5), m(43.5), m(20.5))  # FX1-3 read left to right on both units
    for i, (xx, sub) in enumerate(zip(fxx, ('BANK A', 'BANK B', 'SAVE'))):
        c.append(key(k('fx%d' % (i + 1)), s, 'FX%d (SHIFT: %s), unit %d' % (i + 1, sub, n), xx, 54.0, 12.27, 12.27, CYAN, 'FX\n%d' % (i + 1),
                     ref='p14 A / p20', notes='square cap 12.27 mm with an 8.8 mm dark legend face; cyan frame and legend as lit in the maker render'))
    c.append(C(k('level_depth'), s, 'fader', 'LEVEL / DEPTH mini fader (effect intensity), unit %d' % n, 'p14 A / p20', f(27.5), 87.0,
               slot={'x': f(27.5), 'y0': 71.0, 'y1': 103.0, 'w': 3.0}, travel_mm=V(25.0, 'drw', P14, 'scale end lines 74.5 to 99.5'),
               cap={'w': 16.0, 'd': 12.5, 'h': 12.0, 'color': '#141519', 'shape': 'flat', 'line_color': '#d8d8da'},
               h=12.0, shape='slot', style='mini_fader', orientation='vertical', mechanism='mini Innofader Pro (contact-free), one of three',
               mechanism_src=V('3x mini Innofader Pro', 'pub', PROD), label='LEVEL / DEPTH', label_gap_mm=None, cf=conf(h='est', th=2.0),
               notes='cap 16 x 12.5 drawn at mid travel; height not visible in the elevations (estimate); bonedo calls it a short fader'))
    c[-1].pop('label_gap_mm'); c[-1].pop('label')
    c.append(C(k('beats'), s, 'encoder', 'BEATS encoder (beat length; SHIFT: BPM), unit %d' % n, 'p14 A / p20', f(59.5), 87.0, dia=16.5, ring_dia=19.0, h=17.2,
               style='encoder_large', label='BEATS', label_gap_mm=gap(87.0, 9.5, 71.48), legend_mm=2.6,
               function='turn: beat length; FX1-3 held + turn: choose an effect; SHIFT + turn: BPM in steps of one (manual p.20)',
               cf=conf(h='drw', th=1.0), notes='rings 19.0 / 16.5 (knurl) / 13.3 / 11.0; white printed arc 21.5-23.5 mm around it (prints); top 103.6 mm above the desk'))
    for nm, xx, txt, sub in (('fx_on', 27.5, 'ON', 'MODE'), ('fx_hold', 59.5, 'HOLD', 'TAP')):
        c.append(key(k(nm), s, 'FX %s (SHIFT: %s), unit %d' % (txt, sub, n), f(xx), 123.6, 17.27, 12.27, CYAN, txt, ref='p14 A / p20',
                     notes='17.27 x 12.27 cap with a 13.8 x 8.8 dark face'))
    c.append(C(k('loop'), s, 'encoder', 'LOOP encoder (push: auto loop; SIZE / SET), deck %d' % n, 'p14 B', f(27.5), 160.6, dia=16.5, ring_dia=19.0, h=17.2,
               style='encoder_large', cf=conf(h='drw', th=1.0), notes='as BEATS; white printed arc around it'))
    c.append(C(k('loop_leds'), s, 'led_meter', 'Loop length LED bar (1 to 32 / 1/2 to 1/32), deck %d' % n, 'p14 B', f(43.48), 141.0, w=43.73, d=4.63,
               leds={'count': 6, 'pitch': 7.0, 'w': 4.83, 'd': 1.5, 'shape': 'rect', 'colors': ['#f7df95'], 'lit': 6},
               orientation='horizontal', style='led_bar', cf=conf(h='est', th=0.3),
               notes='6 pill LEDs 4.83 x 1.5 at a 7.0 mm pitch in a 42.05 x 2.95 window (outer 43.73 x 4.63); all lit warm yellow as in the maker render'))
    c.append(key(k('loop_in_out'), s, 'IN / OUT (manual loop; SHIFT: OUT), deck %d' % n, f(59.5), 160.6, 17.27, 12.27, YEL, 'IN / OUT', ref='p14 B'))
    pad_cols = (['#8184be', '#bfe3f4', '#70b754', '#e6e684'] if n == 1 else ['#ffe27e', '#ef857d', '#d6c7e1', '#d190bd'])
    dx = 0.0 if n == 1 else PADX
    for r, yy in enumerate((194.0, 226.0)):
        for i in range(4):
            c.append(C(k('pad%d' % (r * 4 + i + 1)), s, 'performance_pad', 'Performance pad %d, deck %d' % (r * 4 + i + 1, n), 'p14 C', 27.5 + 32.0 * i + dx, yy,
                       w=26.0, d=26.0, h=3.0, hole={'w': 27.0, 'd': 27.0}, corner_r=1.6, shape='rounded_rect', style='pad_rgb', light='RGB',
                       photo_color=pad_cols[i], velocity=V('velocity-sensitive RGB pads', 'pub', PROD), cf=conf(h='est', th=1.5),
                       notes='26.0 x 26.0 mm in the drawing (bonedo "250 mm", i.e. 25 mm); colour as lit in the maker render (software sets it); white-grey rubber when unlit'))
    modes = [('hot_cue', 'HOT CUE', 'PITCH PLAY', 'PLATTER PLAY'), ('loop_roll', 'LOOP ROLL', 'SAVED LOOP', 'TRANSPORT'),
             ('slicer', 'SLICER', 'SLICER LOOP', 'USER 1'), ('sampler', 'SAMPLER', 'SAVED FLIPS', 'USER 2')]
    for i, (nm, lab, l2, l3) in enumerate(modes):
        c.append(key(k('mode_' + nm), s, '%s pad mode (2nd press: %s; SHIFT: %s), deck %d' % (lab, l2, l3, n), 27.5 + 32.0 * i + dx, 256.35, 27.3, 10.3, CYAN, lab,
                     ref='p14 C', notes='frame 27.3 x 10.3 with a 25 x 8 dark face; 3 layers per key (12 pad modes)'))
    for j, (nm, xx, ic) in enumerate((('param_left', 19.5, 'arrow_left'), ('param_right', 35.5, 'arrow_right'))):
        xx2 = xx if n == 1 else m(xx)
        if n == 2: ic = 'arrow_left' if j == 1 else 'arrow_right'; nm = 'param_left' if j == 1 else 'param_right'
        c.append(key(k(nm), s, 'PARAMETER 1 %s (SHIFT: PARAMETER 2), deck %d' % ('<' if 'left' in nm else '>', n), xx2, 272.85, 11.3, 10.3, SALMON, icon=ic,
                     ref='p14 C', notes='frame 11.3 x 10.3, cap 10 x 9 with a 9 x 8 dark face; salmon lit as in the maker render'))
    return c


# ------------------------------------------------------------------ mixer
def mixer():
    s = 'mixer'; c = []
    for ch in (1, 2):
        f = (lambda x: x) if ch == 1 else m
        k = lambda id: 'mixer.%s_%d' % (id, ch)
        cx = f(91.5)
        c.append(C(k('gain'), s, 'knob', 'GAIN, channel %d' % ch, 'p14 D', cx, 26.6 if ch == 1 else 26.39, dia=13.6, skirt_dia=17.2, h=17.9, style='knob_pointer',
                   label='GAIN', label_gap_mm=gap(26.6, 8.6, 13.46), legend_mm=2.7, scale_print={'dots': 10, 'top_mark': 'triangle', 'span_deg': 300, 'r_mm': 9.99, 'dot_mm': 1.44},
                   cf=conf(h='drw', th=1.0), notes='rings 17.2 / 16.0 (skirt) / 13.6 (body) / 12.65 (knurl) / 10.92 (top); 18.7 mm with the pointer nub; published pots 18.5 mm'))
        for nm, yy, lab, ly in (('eq_high', 60.1, 'HIGH', 46.96), ('eq_mid', 93.6, 'MID', 80.46), ('eq_low', 127.1, 'LOW', 113.96)):
            c.append(C(k(nm), s, 'knob', '%s EQ (isolator, full kill), channel %d' % (lab, ch), 'p14 D', cx, yy, dia=13.6, skirt_dia=17.2, h=17.9, style='knob_pointer',
                       label=lab, label_gap_mm=gap(yy, 8.6, ly), legend_mm=2.7, scale_print={'dots': 10, 'top_mark': 'triangle', 'span_deg': 300, 'r_mm': 9.99, 'dot_mm': 1.44},
                       cf=conf(h='drw', th=1.0), notes='EQ range: see specs.audio.eq (manual and web differ)'))
        sy = 23.0 if ch == 1 else 22.0
        c.append(C(k('source'), s, 'switch', 'SOURCE selector, channel %d (A / PHONO / LINE / B)' % ch, 'p14 D / p20', f(112.0), sy, w=4.1, d=12.5, hgt=12.5, h=4.0,
                   slot={'x': f(112.0), 'y0': round(sy - 6.75, 2), 'y1': round(sy + 6.75, 2), 'w': 5.1}, shape='slide', style='slide', positions=4,
                   position_labels=['A (USB A)', 'PHONO', 'LINE', 'B (USB B)'], lever={'w': 3.8, 'd': 5.5, 'y': 24.0 if ch == 1 else 21.99},
                   position=('LINE' if ch == 1 else 'PHONO'), function='input source: computer A, phono, line, computer B', cf=conf(h='est', th=1.5),
                   notes='4-position slide in a 5.1 x 13.5 slot; lever 3.8 x 5.5 drawn at LINE (ch 1) and PHONO (ch 2); model/extra.js places the lever'))
        c.append(key(k('smp_fx'), s, 'SMP FX (sampler to FX unit %d; SHIFT: AUX FX)' % ch, f(119.0), 54.0, 12.27, 12.27, CYAN, 'SMP\nFX', ref='p14 D'))
        c.append(key(k('load'), s, 'LOAD %s (SHIFT: FOCUS PC %d)' % ('<' if ch == 1 else '>', ch), f(119.0), 89.5, 17.27, 12.27, RED,
                     '\u25c0 LOAD' if ch == 1 else 'LOAD \u25b6', ref='p14 D', notes='red-orange as lit in the maker render'))
        c.append(C(k('cue_knob'), s, 'knob', 'CUE VOL (headphone volume)' if ch == 1 else 'CUE MIX (cue / master)', 'p14 D', f(119.0), 116.0, dia=10.4, skirt_dia=11.7, h=13.4,
                   style='knob_pointer grey cap', cap_color='#8a898e', label='CUE VOL' if ch == 1 else 'CUE MIX', label_gap_mm=gap(116.0, 5.85, 106.47), legend_mm=2.2,
                   scale_print={'dots': 10, 'top_mark': 'triangle', 'span_deg': 300, 'r_mm': 7.6, 'dot_mm': 1.0},
                   cf=conf(h='drw', th=1.0), notes='small knurled knob with a grey top (maker render); 11.7 mm outer ring in the drawing'))
        c.append(C(k('tweak_fx'), s, 'knob', 'TWEAK FX (bipolar standalone effect: Filter, Crush, Flanger, White Noise, user), channel %d' % ch, 'p14 E', cx, 160.6,
                   dia=17.0, skirt_dia=19.0, h=16.0, style='knob_pointer cap no_pointer', body_color='#cfcfd3', cap_color='#ededf0',
                   cf=conf(h='est', th=2.0), notes='white-silver knurled cap (maker render); lit blue arcs either side (prints); height hidden in the elevations'))
        c.append(C(k('tweak_led'), s, 'button', 'TWEAK FX indicator, channel %d' % ch, 'p14 E', f(79.5), 144.6, dia=3.5, h=0.3, style='lit_dot', light='#06acc7',
                   cf=conf(h='est', th=0.3), notes='round LED, cyan in the maker render (effect colour coded)'))
        c.append(key(k('tweak_mode'), s, 'MODE (Tweak FX select; SHIFT: INTERNAL), channel %d' % ch, f(119.0), 160.6, 17.27, 12.27, WHITE, 'MODE', ref='p14 E'))
        fx = f(93.5)
        c.append(C(k('channel_fader'), s, 'channel_fader', 'Line fader %d (mini Innofader Pro)' % ch, 'p14 E', fx, 306.75,
                   slot={'x': fx, 'y0': 281.5, 'y1': 332.0, 'w': 3.0}, travel_mm=V(41.5, 'drw', P14, 'scale end lines 286.0 to 327.5'),
                   cap={'w': 20.0, 'd': 11.0, 'h': 15.8, 'color': '#141823', 'shape': 'flat', 'line_color': '#1699ce'},
                   h=15.8, shape='slot', style='channel_fader', orientation='vertical', mechanism='mini Innofader Pro (contact-free)',
                   mechanism_src=V('3x mini Innofader Pro', 'pub', PROD), cf=conf(h='drw', th=1.0),
                   notes='black cap with a blue line (maker render); cap top about 102 mm above the desk in the front elevation'))
    c.append(C('mixer.master', s, 'knob', 'MASTER level', 'p14 D', 145.0, 17.5, dia=13.6, ring_dia=17.2, h=17.9, style='knob_pointer', light=BLUE,
               label='MASTER', label_gap_mm=None, scale_print={'dots': 10, 'top_mark': 'triangle', 'span_deg': 300, 'r_mm': 9.99, 'dot_mm': 1.44},
               cf=conf(h='drw', th=1.0), notes='blue lit ring at the base in the maker render; legend on the header bar above'))
    c[-1].pop('label_gap_mm'); c[-1].pop('label')
    c.append(C('mixer.stereo_mono', s, 'switch', 'Booth STEREO / MONO switch', 'p14 D', 145.0, 37.0, w=6.0, d=10.3, hgt=10.3, h=4.0, shape='slide', style='slide',
               rotation_deg=90, positions=2, position='STEREO', lever={'w': 6.2, 'd': 4.0, 'x': 143.0}, cf=conf(h='est', th=1.5),
               notes='horizontal slide in an 11.3 x 7.0 frame; lever 4.0 x 6.2 drawn at STEREO; model/extra.js places the lever'))
    c.append(C('mixer.booth', s, 'knob', 'BOOTH level', 'p14 D', 145.0, 54.0, dia=13.6, skirt_dia=17.2, h=17.9, style='knob_pointer',
               scale_print={'dots': 10, 'top_mark': 'triangle', 'span_deg': 300, 'r_mm': 9.99, 'dot_mm': 1.44}, cf=conf(h='drw', th=1.0)))
    c.append(C('mixer.browse', s, 'encoder', 'BROWSE encoder (push: ENTER)', 'p14 D', 145.0, 89.5, dia=16.5, ring_dia=19.0, h=17.2, style='encoder_large',
               cf=conf(h='drw', th=1.0), notes='rings 20.2 / 19.0 / 16.5 / 13.3 / 11.0; on a dotted field; the tallest centre part in the front elevation (103.6 mm)'))
    c.append(key('mixer.back', s, 'BACK (SHIFT: UTILITY)', 145.0, 116.0, 12.27, 12.27, WHITE, 'BACK', style='dark_text', ref='p14 D',
                 notes='dark grey cap with a white back-arrow and BACK legend'))
    c[-1]['cap_color'] = '#26272b'
    c.append(key('mixer.shift', s, 'SHIFT', 145.0, 160.6, 12.27, 12.27, WHITE, 'SHIFT', ref='p14 E'))
    c.append(C('mixer.cue_fader', s, 'fader', 'Cue fader (headphone cue CH1 / CH2, mini Innofader Pro)', 'p14 D', 145.0, 138.0,
               slot={'y': 138.0, 'x0': 126.5, 'x1': 163.5, 'w': 3.0}, travel_mm=V(30.0, 'drw', P14, 'scale end lines 130 to 160'),
               cap={'w': 12.5, 'd': 16.0, 'h': 12.0, 'color': '#141519', 'shape': 'flat', 'line_color': '#d8d8da'},
               h=12.0, shape='slot', style='mini_fader', orientation='horizontal', cf=conf(h='est', th=2.0),
               notes='cap 12.5 x 16 at the centre; height estimated (hidden in the elevations)'))
    c.append(C('mixer.level_meter_ch', s, 'led_meter', 'Level meter CH1 / CH2 (OVR, 6, 0, -6, -12, -24)', 'p14 E', 145.0, 306.73, w=38.22, d=61.22,
               leds={'count': 6, 'pitch': 8.0, 'y0': 286.73, 'w': 1.5, 'd': 4.0, 'shape': 'rect', 'columns': [132.98, 156.98],
                     'colors': ['#86a6ce', '#f2da8b', '#8cc080', '#8cc080', '#8cc080', '#8cc080'], 'lit': 6, 'scale_db': ['OVR', 6, 0, -6, -12, -24]},
               style='led_meter', orientation='vertical', cf=conf(h='est', th=0.3), notes='6-step 3-colour meter (bonedo); colours as lit in the maker render'))
    for i, y0 in enumerate((285.63, 287.83)):
        c.append(C('mixer.level_meter_master_%s' % 'ab'[i], s, 'led_meter', 'Level meter master L / R, %s LED of each pair' % ('upper', 'lower')[i], 'p14 E', 144.98, round(y0 + 20, 2),
                   w=7.5, d=42.0, leds={'count': 6, 'pitch': 8.0, 'y0': y0, 'w': 1.5, 'd': 1.8, 'shape': 'rect', 'columns': [141.98, 147.98],
                                        'colors': ['#8ea6c6', '#f2da8b', '#8cc080', '#8cc080', '#8cc080', '#8cc080'], 'lit': 6},
                   style='led_meter', orientation='vertical', cf=conf(h='est', th=0.3), notes='master L / R use pairs of 1.5 x 1.8 LEDs per step'))
    c.append(C('mixer.crossfader', s, 'crossfader', 'Crossfader (mini Innofader Pro)', 'p14 E', 145.0, 368.5,
               slot={'y': 368.5, 'x0': 119.75, 'x1': 170.25, 'w': 3.0}, travel_mm=V(41.5, 'drw', P14, 'scale end lines 124.25 to 165.75'),
               cap={'w': 11.0, 'd': 20.0, 'h': 15.8, 'color': '#141823', 'shape': 'flat', 'line_color': '#1699ce'},
               h=15.8, shape='slot', style='crossfader', orientation='horizontal', mechanism='mini Innofader Pro (contact-free), cut-in adjustable 0.0 to 3.2 mm in 0.1 mm steps',
               mechanism_src=V('cut-in 0.0-3.2 mm in 0.1 steps (setup menu)', 'pub', P18), cf=conf(h='est', th=1.5),
               notes='black cap with a blue line; its outline sits inside the BROWSE silhouette in the front elevation, about the channel fader height'))
    return c


# ------------------------------------------------------------------ prints on the top
def prints():
    P = []

    def box(id, cx, cy, w, h, text, size=1.9, src=P14, **kw):
        o = {'id': id, 'kind': 'printed_box', 'rect': [round(cx - w / 2, 2), round(cy - h / 2, 2), round(cx + w / 2, 2), round(cy + h / 2, 2)],
             'color': BOXC, 'text': text, 'text_color': BOXT, 'text_size': size, 'src': src}
        o.update(kw); P.append(o)

    def txt(id, cx, cy, text, size=2.0, w=None, color=None, align=None, src=P14, **kw):
        n = len(text) if isinstance(text, list) else 1; ww = w or max(3.0, size * 0.75 * max(len(t) for t in (text if isinstance(text, list) else [text])))
        x0 = cx if align == 'left' else cx - ww if align == 'right' else cx - ww / 2
        o = {'id': id, 'kind': 'printed_text', 'rect': [round(x0, 2), round(cy - size * 0.75 * n, 2), round(x0 + ww, 2), round(cy + size * 0.75 * n, 2)],
             'text': text, 'text_size': size, 'src': src}
        if color: o['color'] = color
        if align: o['align'] = align
        o.update(kw); P.append(o)

    def line(id, x0, y0, x1, y1, lw=0.35, color=None, src=P14):
        o = {'id': id, 'kind': 'printed_line', 'rect': [round(x0, 2), round(y0, 2), round(x1, 2), round(y1, 2)], 'line_mm': lw, 'src': src}
        if color: o['color'] = color
        P.append(o)

    def dot(id, cx, cy, d, color=LEG, src=P14):
        P.append({'id': id, 'kind': 'printed_box', 'rect': [round(cx - d / 2, 2), round(cy - d / 2, 2), round(cx + d / 2, 2), round(cy + d / 2, 2)], 'r': round(d / 2, 3), 'color': color, 'src': src})

    def dial(id, cx, cy, r, dd):  # knob scale: 10 dots and a triangle at the top over 300 degrees (drawn here, the engine's scale is fixed to 270)
        for i in range(11):
            a = math.radians(-150 + 30 * i)
            if i == 5:
                P.append({'id': id + '_top', 'kind': 'printed_icon', 'icon': 'arrow_up', 'rect': [round(cx - 0.9, 2), round(cy - r - 0.9, 2), round(cx + 0.9, 2), round(cy - r + 0.9, 2)], 'color': LEG, 'src': P14})
            else:
                dot('%s_%d' % (id, i), cx + r * math.sin(a), cy - r * math.cos(a), dd)

    # header bars
    for id, x0, x1, t in (('ch1', 76.55, 132.36, 'CHANNEL 1'), ('master', 133.4, 156.6, 'MASTER'), ('ch2', 157.64, 213.45, 'CHANNEL 2')):
        P.append({'id': 'mixer.header_' + id, 'kind': 'printed_box', 'rect': [x0, 1.6, x1, 5.4], 'color': BOXC, 'text': t, 'text_color': BOXT, 'text_size': 2.2, 'src': P14})
    for n in (1, 2):
        s = 'deck_left' if n == 1 else 'deck_right'; f = (lambda x: x) if n == 1 else m
        txt(s + '.unit_title', f(43.5), 43.26, 'FX UNIT %d' % n, 2.6, note='printed "<partner name> FX UNIT n"; the partner name is left out')
        fxx = (20.5, 43.5, 66.5) if n == 1 else (m(66.5), m(43.5), m(20.5))
        for i, (xx, sub) in enumerate(zip(fxx, ('BANK A', 'BANK B', 'SAVE'))):
            box('%s.fx%d_sub' % (s, i + 1), xx, 62.55, 11.7, 3.42, sub)
        P.append({'id': s + '.level_scale', 'kind': 'printed_lines', 'rect': [f(18.02) if n == 1 else f(36.98), 74.11, f(36.98) if n == 1 else f(18.02), 99.88],
                  'y_list': [74.5, 78.68, 82.84, 87.0, 91.16, 95.32, 99.5], 'color': LEG, 'line_mm': 0.42, 'src': P14, 'note': '7 lines, pitch 4.17; end lines 0.77 thick'})
        txt(s + '.level_lab', f(27.5), 107.17, 'LEVEL / DEPTH', 2.6)
        bx, lpx = f(59.5), f(27.5)  # -/+ and SIZE/SET read the same way on both units (not mirrored)
        txt(s + '.beats_minus', bx - 10.16, 94.97, '\u2212', 2.4); txt(s + '.beats_plus', bx + 10.01, 94.97, '+', 2.4)
        box(s + '.fx_bpm', f(59.5), 101.7, 16.7, 3.4, 'FX BPM')
        for nm, xx, t in (('mode', 27.5, 'MODE'), ('tap', 59.5, 'TAP')):
            box('%s.%s_box' % (s, nm), f(xx), 114.77, 16.7, 3.4, t)
        txt(s + '.fx_lab', f(43.5), 123.25, 'FX', 2.6)
        line(s + '.section_line', 8.86 if n == 1 else 217.29, 132.6, 72.71 if n == 1 else 281.14, 132.92, 0.32, LEG)
        txt(s + '.loop_lab', f(12.78), 141.0, 'LOOP', 2.6)
        P.append({'id': s + '.loop_window', 'kind': 'recess', 'rect': [round(f(43.48) - 21.86, 2), 138.69, round(f(43.48) + 21.86, 2), 143.31], 'r': 1.2, 'color': '#2b2b2e', 'src': P14,
                  'note': 'frame 43.73 x 4.63 around the 42.05 x 2.95 LED window'})
        lx = [25.98, 32.98, 39.98, 46.98, 53.98, 60.98] if n == 1 else [m(v) for v in (60.98, 53.98, 46.98, 39.98, 32.98, 25.98)]
        for i, (a, b) in enumerate(zip(['1', '2', '4', '8', '16', '32'], ['1', '1/2', '1/4', '1/8', '1/16', '1/32'])):
            txt('%s.loop_up_%d' % (s, i), lx[i], 136.98, a, 1.6); txt('%s.loop_dn_%d' % (s, i), lx[i], 145.05, b, 1.5)
        for j, yy in enumerate((140.2, 141.8)):
            line('%s.loop_eq_%d' % (s, j), f(67.6) if n == 1 else f(69.64), yy - 0.2, f(69.64) if n == 1 else f(67.6), yy + 0.2, 0.4, LEG)
        txt(s + '.size', lpx - 11.87, 149.37, '\u25cb SIZE', 1.9); txt(s + '.set', lpx + 11.13, 149.37, '\u25ce SET', 1.9)
        txt(s + '.loop_minus', lpx - 9.62, 168.24, '\u2212', 2.4); txt(s + '.loop_plus', lpx + 9.63, 168.24, '+', 2.4)
        box(s + '.key_sync', f(27.5), 174.4, 21.68, 3.3, '\u25cbKEY \u25ceKEY SYNC', 1.7)
        box(s + '.out_box', f(59.5), 169.43, 16.7, 3.4, 'OUT')
        for side, xx in ((0, 59.5), (1, 27.5)):
            cx = f(xx); P.append({'id': '%s.enc_arc_%d' % (s, side), 'kind': 'printed_arc', 'centre': [cx, 87.0 if xx == 59.5 else 160.6], 'r': 11.24,
                                  'from_deg': -206, 'to_deg': 26, 'line_mm': 1.02, 'color': LEG, 'src': P14, 'note': 'white arc band r 10.73-11.75 over +-116 degrees'})
        # pad section
        dx = 0.0 if n == 1 else PADX
        for i, t in enumerate(['PITCH PLAY', 'SAVED LOOP', 'SLICER LOOP', 'SAVED FLIPS']):
            px = 27.5 + 32.0 * i + dx
            box('%s.mode_l2_%d' % (s, i + 1), px + 3.56, 247.7, 19.18, 4.0, t, 1.8)
            line('%s.mode_bar_a_%d' % (s, i + 1), px - 13.65, 246.4, px - 7.3, 246.9, 0.5, BOXC)
            line('%s.mode_bar_b_%d' % (s, i + 1), px - 13.65, 248.5, px - 7.3, 249.0, 0.5, BOXC)
            txt('%s.mode_l3_%d' % (s, i + 1), px - 13.5, 263.6, ':' + ['PLATTER PLAY', 'TRANSPORT', 'USER 1', 'USER 2'][i], 1.5, w=16.0, align='left')
        txt(s + '.param1', f(59.71), 270.36, '\u25c0 PARAMETER 1 \u25b6', 2.2, w=27.4)
        box(s + '.param2', f(59.71), 275.11, 27.4, 3.42, 'PARAMETER 2', 1.8)
    # mixer channel legends
    for ch in (1, 2):
        f = (lambda x: x) if ch == 1 else m
        cx = f(91.5)
        for nm, yy in (('gain', 26.6 if ch == 1 else 26.39), ('high', 60.1), ('mid', 93.6), ('low', 127.1)):
            dial('mixer.%s_dial_%d' % (nm, ch), cx, yy, 9.99, 1.44)
            txt('mixer.%s_min_%d' % (nm, ch), cx - 6.62 if ch == 1 else cx - 6.12, yy + 11.22, '-\u221e', 1.7)
            txt('mixer.%s_max_%d' % (nm, ch), cx + 6.12 if ch == 1 else cx + 6.62, yy + 11.22, 'max', 1.6)
        txt('mixer.source_lab_%d' % ch, f(113.71), 14.2, 'SOURCE', 1.9)
        for j, (t, yy) in enumerate((('A', 19.32), ('PHONO', 21.85), ('LINE', 24.10), ('B', 26.70))):
            txt('mixer.src_%d_%d' % (ch, j), f(119.4), yy, t, 1.6, w=8.0, align='left' if ch == 1 else 'right')
            line('mixer.src_tick_%d_%d' % (ch, j), f(115.0) if ch == 1 else f(118.6), yy - 0.15, f(118.6) if ch == 1 else f(115.0), yy + 0.15, 0.3, LEG)
        txt('mixer.unit_lab_%d' % ch, f(118.99), 45.77, '\u25c0 UNIT 1' if ch == 1 else 'UNIT 2 \u25b6', 1.9)
        box('mixer.aux_fx_%d' % ch, f(119.0), 62.98, 11.7, 3.4, 'AUX FX')
        box('mixer.focus_pc_%d' % ch, f(119.0), 100.23, 16.7, 3.4, 'FOCUS PC %d' % ch)
        txt('mixer.cue_min_%d' % ch, f(113.5), 124.04, '-\u221e' if ch == 1 else 'mst', 1.6)
        txt('mixer.cue_max_%d' % ch, f(124.5), 124.04, 'max' if ch == 1 else 'cue', 1.6)
        dial('mixer.cue_dial_%d' % ch, f(119.0), 116.0, 7.6, 1.0)
        txt('mixer.tweak_lab_%d' % ch, f(92.14), 144.34, 'TWEAK FX', 2.6)
        for side, (a0, a1) in enumerate(((-225, -97), (-83, 45))):
            P.append({'id': 'mixer.tweak_arc_%d_%d' % (ch, side), 'kind': 'printed_arc', 'centre': [cx, 160.6], 'r': 10.96, 'from_deg': a0, 'to_deg': a1, 'line_mm': 2.42,
                      'color': '#0d82c4', 'src': P14, 'note': 'grey band r 9.75-12.17 from 7 to 135 degrees either side of the top in the drawing; lit blue in the maker render'})
        txt('mixer.tweak_l_%d' % ch, cx - 8.55, 172.63, '<', 2.2, color='#2a9be0'); txt('mixer.tweak_r_%d' % ch, cx + 8.55, 172.63, '>', 2.2, color='#2a9be0')
        box('mixer.internal_%d' % ch, f(119.0), 169.43, 16.7, 3.4, 'INTERNAL')
        P.append({'id': 'mixer.ch%d_scale' % ch, 'kind': 'printed_lines', 'rect': [f(83.36) if ch == 1 else f(103.64), 285.6, f(103.64) if ch == 1 else f(83.36), 327.89],
                  'y_list': [round(286.0 + 4.15 * i, 2) for i in range(11)], 'color': LEG, 'line_mm': 0.36, 'src': P14, 'note': '11 lines, pitch 4.15; end lines 0.79 thick'})
        txt('mixer.cuefader_ch%d' % ch, f(118.9), 138.0, 'CH%d' % ch, 2.4)
    txt('mixer.master_min', 138.6, 28.7, '-\u221e', 1.7); txt('mixer.master_max', 151.4, 28.7, 'max', 1.6)
    dial('mixer.master_dial', 145.0, 17.5, 9.99, 1.44)
    txt('mixer.stereo', 132.21, 37.0, 'STEREO', 1.7); txt('mixer.mono', 157.79, 37.0, 'MONO', 1.7)
    P.append({'id': 'mixer.stereo_frame', 'kind': 'recess', 'rect': [139.35, 33.5, 150.65, 40.5], 'r': 0.8, 'color': '#2a2a2d', 'src': P14})
    dial('mixer.booth_dial', 145.0, 54.0, 9.99, 1.44)
    txt('mixer.booth_min', 139.0, 65.22, '-\u221e', 1.7); txt('mixer.booth_max', 151.0, 65.22, 'max', 1.6)
    txt('mixer.booth_lab', 145.0, 69.6, 'BOOTH', 2.3)
    P.append({'id': 'mixer.booth_bracket', 'kind': 'printed_lines', 'x': [132.2, 157.8], 'y': [33.0, 68.4], 'color': LEG, 'line_mm': 0.32, 'src': TOPR})
    txt('mixer.browse_lab', 144.91, 76.88, '\u25cb BROWSE', 2.6)
    txt('mixer.enter', 145.0, 101.77, 'ENTER', 1.6, color=DIM)
    box('mixer.utility', 145.0, 124.5, 12.1, 2.73, '_UTILITY', 1.7)
    for id, R, step in (('browse_a', [109.3, 81.0, 181.5, 97.5], 1.5), ('browse_b', [133.4, 73.5, 157.4, 81.0], 1.5), ('browse_c', [136.5, 97.5, 153.8, 105.0], 1.5),
                        ('tweak_1', [77.6, 140.1, 133.5, 175.7], 1.56), ('tweak_2', [156.5, 140.1, 212.4, 175.7], 1.56)):
        P.insert(0, {'id': 'mixer.dots_' + id, 'kind': 'printed_pattern', 'rect': R, 'step_mm': step, 'dot_mm': 0.64, 'color': '#4a4b50', 'src': P14,
                     'note': 'printed dot field (1522 dots of 0.64 mm in the drawing)'})
    for id, x, y0, y1 in (('v_ch1_a', 106.0, 11.89, 101.54), ('v_ch1_b', 106.0, 113.15, 139.28), ('v_ch2_a', 184.0, 11.89, 101.54), ('v_ch2_b', 184.0, 113.15, 139.28),
                          ('v_l', 76.8, 12.08, 174.78), ('v_r', 213.2, 12.08, 174.78)):
        line('mixer.' + id, x - 0.16, y0, x + 0.16, y1, 0.32, LEG)
    P.append({'id': 'mixer.xf_scale', 'kind': 'printed_lines', 'x': [round(124.25 + 4.15 * i, 2) for i in range(11)], 'y': [358.36, 378.64], 'color': LEG, 'line_mm': 0.36, 'src': P14})
    P.append({'id': 'mixer.cue_scale', 'kind': 'printed_lines', 'x': [130.0, 135.0, 140.0, 145.0, 150.0, 155.0, 160.0], 'y': [128.52, 147.48], 'color': LEG, 'line_mm': 0.48, 'src': P14})
    # level meter window and legends
    P.append({'id': 'mixer.meter_window', 'kind': 'recess', 'rect': [125.89, 272.89, 164.11, 334.11], 'r': 2.0, 'color': '#1e1c1f', 'src': P14,
              'note': 'glossy dark window 38.22 x 61.22 mm, a little lighter than the plate in the maker render'})
    for x, t in ((132.98, 'CH1'), (141.98, 'ML'), (147.98, 'MR'), (156.98, 'CH2')):
        txt('mixer.meter_head_' + t.lower(), x, 279.73, t, 1.5, color=DIM)
    for i, t in enumerate(['OVR', '6', '0', '-6', '-12', '-24']):
        yy = round(286.73 + 8 * i, 2)
        txt('mixer.meter_db_l%d' % i, 137.48, yy, t, 1.4, color=DIM); txt('mixer.meter_db_r%d' % i, 152.48, yy, t, 1.4, color=DIM)
    # rear-edge legends for the computer ports (A / B with a USB symbol)
    for t, x in (('A', 20.4), ('B', 40.6)):
        txt('deck_left.usb_%s' % t.lower(), x, 3.9, t + ' \u2190', 1.8)
        line('deck_left.usb_tick_%s' % t.lower(), x - 3.2, 0.3, x - 2.9, 3.2, 0.3, LEG)
    # panel screws (6.4 mm heads)
    P.append({'id': 'body.panel_screws', 'kind': 'screws', 'src': P14, 'dia_mm': 6.4,
              'screws': [[82.0, 10.2], [208.0, 10.2], [10.2, 73.3], [279.8, 73.3], [106.0, 107.5], [184.0, 107.5], [145.0, 175.0], [145.0, 260.0],
                         [10.2, 286.3], [279.8, 286.3], [10.2, 361.3], [279.8, 361.3], [60.0, 390.75], [230.0, 390.75]],
              'note': '14 black cross-head screws, 6.4 mm heads (model/extra.js sizes and darkens the engine\'s screw discs)'})
    # brand marks (never drawn)
    for id, r, note in (('body.maker_logo', [12.0, 380.5, 56.0, 389.5], 'maker logo at the front left'),
                        ('mixer.model_name', [131.29, 340.03, 158.72, 348.07], 'model name under the level meter'),
                        ('body.fader_badge', [251.4, 313.33, 276.4, 333.33], 'fader maker badge ("3X INSIDE")'),
                        ('body.partner_logo', [249.83, 380.6, 279.83, 387.74], 'software partner logo at the front right'),
                        ('deck_left.oled_bootlogo', [24.5, 14.0, 62.5, 32.0], 'the maker render shows the boot logo on the OLED; our screen content is generic')):
        P.append({'id': id, 'kind': 'brand_mark', 'rect': r, 'note': note + '; leave blank', 'src': TOPR})
    return P


controls = deck(1) + deck(2) + mixer()
top_prints = prints()


# ------------------------------------------------------------------ faces
def F(id, type, name, ref, x, z, src=P15, cf=None, **kw):
    o = {'id': id, 'name': name, 'type': type, 'manual_ref': ref, 'x': round(x, 2), 'z': round(z, 2)}
    o.update(kw); o['conf'] = cf or {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.4, 'size': 0.4}}; o['src'] = src
    return o


front = []
def fk(id, nm, x, z, lab, ring=False):
    o = F('front.' + id, 'knob', nm, 'p15 F', x, z, dia=12.7, skirt_dia=16.0, protrude=17.3, style='knob_pointer', label=lab, print_label=False,
          scale_print={'dots': 10, 'top_mark': 'triangle', 'span_deg': 300, 'r_mm': 10.09, 'dot_mm': 1.44}, surface='front',
          cf={'pos': 'drw', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 0.4, 'size': 0.4, 'h': 0.8}},
          notes='rings 17.2 / 16.0 in the elevation; grip 12.7 wide and 17.3 mm proud of the front face in the top view (y 400 to 417.3)')
    if ring: o.update(ring_dia=17.2, light=BLUE); o['notes'] += '; blue ring at the base in the maker front render'
    return o

front += [fk('mic_vol', 'MIC VOL', 20.0, 52.0, 'MIC VOL'), fk('mic_high', 'MIC HIGH (EQ 10 kHz)', 53.0, 52.0, 'MIC HIGH'),
          fk('mic_echo', 'MIC ECHO', 20.0, 26.0, 'MIC ECHO'), fk('mic_low', 'MIC LOW (EQ 100 Hz)', 53.0, 26.0, 'MIC LOW'),
          fk('line1_curve', 'LINE FADER 1 CURVE', 86.0, 26.0, 'CURVE', True), fk('xf_curve', 'CROSSFADER CURVE', 136.0, 26.0, 'CURVE', True),
          fk('line2_curve', 'LINE FADER 2 CURVE', 186.0, 26.0, 'CURVE', True), fk('sampler_vol', 'SAMPLER volume', 235.0, 52.0, 'SAMPLER'),
          fk('aux_vol', 'AUX VOL', 235.0, 26.0, 'AUX VOL')]
for i, (id, nm) in enumerate((('line1_reverse', 'LINE FADER 1 REVERSE (hamster)'), ('xf_reverse', 'CROSSFADER REVERSE (hamster)'), ('line2_reverse', 'LINE FADER 2 REVERSE (hamster)'))):
    front.append(F('front.' + id, 'switch', nm, 'p15 F', 111.1 + 50 * i, 26.7, w=4.8, hgt=9.4, protrude=4.0, shape='slide', style='slide', orientation='horizontal',
                   frame={'w': 10.4, 'hgt': 5.8}, lever={'dia': 5.2, 'x': 113.0 + 50 * i}, position='ON', legend='OFF / ON', surface='front',
                   notes='pill frame 10.4 x 5.8 with a round 5.2 mm lever drawn at ON; model/extra.js lays it horizontal'))
front.append(F('front.talkover', 'switch', 'MIC talkover switch (OFF / ON / TLKOVR)', 'p15 F', 36.5, 15.5, w=6.0, hgt=11.0, protrude=4.0, shape='slide', style='slide',
               orientation='horizontal', positions=3, frame={'w': 12.0, 'hgt': 7.0}, lever={'w': 5.0, 'hgt': 6.4, 'x': 36.5}, position='ON', surface='front',
               notes='3-position slide in a 12 x 7 frame, lever drawn in the middle (ON)'))
front.append(F('front.hp_split', 'switch', 'HEADPHONES SPLIT (OFF / ON)', 'p15 F', 264.0, 55.0, w=6.0, hgt=11.0, protrude=4.0, shape='slide', style='slide',
               orientation='horizontal', positions=2, frame={'w': 12.0, 'hgt': 7.0}, lever={'w': 4.0, 'hgt': 6.4, 'x': 266.0}, position='ON', surface='front'))
front.append(F('front.phones_3_5', 'socket', 'PHONES 3.5 mm stereo mini jack', 'p15 F', 264.0, 36.3, dia=10.0, protrude=1.0, style='jack_3_5', surface='front',
               notes='ring 10 mm, hole 3.5 mm'))
front.append(F('front.phones_6_35', 'socket', 'PHONES 6.3 mm stereo jack', 'p15 F', 264.0, 18.3, dia=12.22, style='jack_6_35', surface='front'))

front_prints = []
def ftxt(x, z, t, size=2.0, color=None):
    o = {'kind': 'printed_text', 'x': round(x, 2), 'z': round(z, 2), 'text': t, 'size': size, 'src': P15}
    if color: o['color'] = color
    front_prints.append(o)
def fline(x0, z0, x1, z1): front_prints.append({'kind': 'printed_line', 'rect_xz': [round(x0, 2), round(z0, 2), round(x1, 2), round(z1, 2)], 'src': P15})
def fdot(x, z, d, color=LEG): front_prints.append({'kind': 'printed_box', 'rect_xz': [round(x - d / 2, 2), round(z - d / 2, 2), round(x + d / 2, 2), round(z + d / 2, 2)], 'r': d / 2, 'color': color, 'src': P15})
def fbracket(x0, x1, z, down=2.6):
    fline(x0, z - 0.2, x1, z + 0.2); fline(x0, z - down, x0 + 0.4, z); fline(x1 - 0.4, z - down, x1, z)
for c in front:
    if c['type'] == 'knob':
        for i in range(11):
            a = math.radians(-150 + 30 * i)
            if i != 5: fdot(c['x'] + 10.09 * math.sin(a), c['z'] + 10.09 * math.cos(a), 1.44)
        ftxt(c['x'], c['z'] + 10.0, '\u25b2', 1.1)
for x, z, t, s in ((36.45, 70.57, 'MIC SECTION', 2.9), (20.0, 64.88, 'MIC VOL', 2.36), (53.0, 64.88, 'MIC HIGH', 2.36), (20.0, 38.88, 'MIC ECHO', 2.36), (53.0, 38.88, 'MIC LOW', 2.36),
                   (13.44, 42.54, '-\u221e', 1.45), (26.07, 42.5, 'max', 1.45), (46.73, 42.76, 'min', 1.45), (59.05, 42.5, 'max', 1.45),
                   (13.73, 16.76, 'min', 1.45), (26.05, 16.5, 'max', 1.45), (46.73, 16.76, 'min', 1.45), (59.05, 16.5, 'max', 1.45),
                   (30.48, 9.39, 'OFF', 1.85), (36.5, 9.39, 'ON', 1.85), (44.55, 9.39, 'TLKOVR', 1.85),
                   (96.35, 43.09, 'LINE FADER 1', 2.8), (146.67, 43.09, 'CROSSFADER', 2.8), (196.35, 43.09, 'LINE FADER 2', 2.8),
                   (85.95, 13.16, 'CURVE', 2.36), (135.95, 13.16, 'CURVE', 2.36), (185.95, 13.16, 'CURVE', 2.36),
                   (235.0, 65.06, 'SAMPLER', 2.9), (265.52, 65.06, 'HEADPHONES', 2.9), (264.0, 48.81, 'SPLIT', 2.36), (254.32, 55.0, 'OFF', 2.36), (273.07, 55.0, 'ON', 2.36),
                   (235.0, 10.78, 'AUX VOL', 2.9), (228.44, 42.54, '-\u221e', 1.45), (241.07, 42.5, 'max', 1.45), (228.44, 16.54, '-\u221e', 1.45), (241.07, 16.5, 'max', 1.45)):
    ftxt(x, z, t, s)
for i in range(3):
    ftxt(110.82 + 50 * i, 32.19, 'REVERSE', 2.36); ftxt(105.5 + 50 * i, 19.7, 'OFF', 2.36); ftxt(117.0 + 50 * i, 19.7, 'ON', 2.36)
    front_prints.append({'kind': 'recess', 'rect_xz': [round(105.9 + 50 * i, 2), 23.8, round(116.3 + 50 * i, 2), 29.6], 'r': 2.9, 'color': '#0c0c0d', 'src': P15})
fbracket(5.45, 24.25, 69.96); fbracket(48.57, 67.45, 69.96)
for x0, x1 in ((72.28, 83.96), (108.9, 121.14), (122.27, 134.65), (158.58, 171.14), (172.28, 183.96), (208.9, 221.14)):
    fline(x0, 42.27, x1, 42.67)
fline(72.28, 39.9, 72.68, 42.67); fline(220.74, 39.9, 221.14, 42.67)
for a0, a1, b0, b1, z, dz in ((222.33, 226.4, 243.6, 247.64, 65.0, -1.5), (249.53, 253.8, 277.2, 281.61, 65.0, -1.5), (222.33, 227.3, 242.7, 247.67, 10.8, 1.6)):
    fline(a0, z - 0.2, a1, z + 0.2); fline(b0, z - 0.2, b1, z + 0.2)  # bracket either side of the title, ticks at the ends
    for x in (a0, b1 - 0.4): fline(x, min(z, z + dz), x + 0.4, max(z, z + dz))
front_prints.append({'kind': 'recess', 'rect_xz': [30.5, 12.0, 42.5, 19.0], 'r': 1.0, 'color': '#0c0c0d', 'src': P15})
front_prints.append({'kind': 'recess', 'rect_xz': [258.0, 51.5, 270.0, 58.5], 'r': 1.0, 'color': '#0c0c0d', 'src': P15})
for x, z in ((60.0, 73.4), (230.0, 73.4), (36.0, 61.0), (101.0, 61.0), (192.6, 61.0), (248.5, 61.0), (10.5, 12.5), (145.0, 12.5), (279.5, 12.5)):
    front_prints.append({'kind': 'recess', 'rect_xz': [x - 2.3, z - 2.3, x + 2.3, z + 2.3], 'r': 2.3, 'color': '#2a2a2d', 'src': P15, 'note': 'cross-head screw'})
for r, note in (([124.0, 71.5, 167.0, 78.5], 'maker logo'), ([124.33, 57.14, 165.66, 69.25], 'model name'), ([251.3, 70.9, 279.8, 77.7], 'software partner logo')):
    front_prints.append({'kind': 'brand_mark', 'rect_xz': r, 'note': note + '; leave blank', 'src': P15})

rear = []
def R(id, type, name, ref, xrv, z, **kw):
    kw.setdefault('src', P15)
    o = F(id, type, name, ref, MX - xrv, z, **kw); o['x_rear_view'] = round(xrv, 2); o['surface'] = 'rear'; o.setdefault('print_label', False)
    return o
rear.append(R('rear.power', 'button', 'POWER switch (rocker)', 'p15 G54', 36.0, 52.55, w=16.0, d=11.0, protrude=3.0, frame={'w': 21.0, 'hgt': 15.0}, style='rubber'))
rear.append(R('rear.ac_in', 'socket', 'AC IN 100-240 V (IEC C14 inlet)', 'p15 G55', 36.0, 21.9, w=30.7, hgt=18.3, flange_w=50.0, style='iec',
              notes='inlet body 30.7 x 22.3 in the drawing; hgt is 18.3 because the engine draws the flange hgt + 4 tall; flange screws at x_rear_view 16 and 56'))
rear.append(R('rear.kensington', 'socket', 'Kensington lock slot', 'p15 G56', 72.0, 57.35, w=7.3, hgt=3.1, style='kensington', notes='horizontal slot with a lock symbol to its right'))
rear.append(R('rear.master2_l', 'socket', 'MASTER 2 L (RCA, unbalanced)', 'p15 G47', 72.5, 33.3, dia=10.5, style='rca_white gold', label='L'))
rear.append(R('rear.master2_r', 'socket', 'MASTER 2 R (RCA, unbalanced)', 'p15 G47', 72.5, 19.3, dia=10.5, style='rca_red gold', label='R'))
rear.append(R('rear.master1_r', 'socket', 'MASTER 1 R (XLR, balanced)', 'p15 G46', 107.5, 21.5, dia=22.3, style='xlr_male', label='R'))
rear.append(R('rear.master1_l', 'socket', 'MASTER 1 L (XLR, balanced)', 'p15 G46', 142.5, 21.5, dia=22.3, style='xlr_male', label='L'))
for grp, xs, ref in (('ch2', (('phono', 93.0), ('line', 107.0)), 'p15 G49'), ('session', (('aux', 135.0), ('rec', 149.0)), 'p15 G50'), ('ch1', (('phono', 175.0), ('line', 189.0)), 'p15 G49')):
    for kind, xx in xs:
        nm = {'ch2': 'CH-2 ', 'ch1': 'CH-1 ', 'session': 'SESSION IN/OUT '}[grp] + kind.upper()
        rear.append(R('rear.%s_%s_l' % (grp, kind), 'socket', nm + ' L (RCA)', ref, xx, 57.5, dia=10.5, style='rca_white', label='L'))
        rear.append(R('rear.%s_%s_r' % (grp, kind), 'socket', nm + ' R (RCA)', ref, xx, 43.5, dia=10.5, style='rca_red', label='R'))
rear.append(R('rear.gnd_ch2', 'terminal', 'GND (CH-2 phono ground)', 'p15', 121.0, 57.5, dia=9.0, protrude=6.0, style='ground'))
rear.append(R('rear.gnd_ch1', 'terminal', 'GND (CH-1 phono ground)', 'p15', 203.0, 57.5, dia=9.0, protrude=6.0, style='ground'))
rear.append(R('rear.booth_r', 'socket', 'BOOTH R (6.3 mm TRS, balanced)', 'p15 G48', 172.5, 19.3, dia=16.3, style='jack_6_35', label='R'))
rear.append(R('rear.booth_l', 'socket', 'BOOTH L (6.3 mm TRS, balanced)', 'p15 G48', 194.5, 19.3, dia=16.3, style='jack_6_35', label='L'))
rear.append(R('rear.mic_level', 'switch', 'MIC input LEVEL (LINE / MIC) slide', 'p15', 210.5, 17.8, w=3.0, hgt=7.0, protrude=3.0, shape='slide', style='slide', orientation='horizontal',
              frame={'w': 8.0, 'hgt': 4.5}, lever={'w': 3.0, 'hgt': 3.6, 'x_rear_view': 208.5}, position='LINE'))
rear.append(R('rear.mic', 'socket', 'MIC (TRS 6.3 mm, mic / line)', 'p15 G53', 226.5, 19.3, dia=16.3, style='jack_6_35'))
rear.append(R('rear.usb_b', 'socket', 'USB INTERFACE port B (USB-B)', 'p15 G51', 247.5, 42.4, w=12.7, hgt=11.8, opening={'w': 8.4, 'hgt': 7.6}, style='usb_b', label='USB B'))
rear.append(R('rear.usb_a', 'socket', 'USB INTERFACE port A (USB-B)', 'p15 G51', 274.0, 42.4, w=12.7, hgt=11.8, opening={'w': 8.4, 'hgt': 7.6}, style='usb_b', label='USB A'))
rear.append(R('rear.hub_deck2', 'socket', 'Smart Link USB hub DECK 2 (USB-A)', 'p15 G52', 247.5, 16.8, w=12.7, hgt=5.21, opening={'w': 12.7, 'hgt': 5.21}, style='usb_a', label='DECK 2'))
rear.append(R('rear.hub_deck1', 'socket', 'Smart Link USB hub DECK 1 (USB-A)', 'p15 G52', 274.0, 16.8, w=12.7, hgt=5.21, opening={'w': 12.7, 'hgt': 5.21}, style='usb_a', label='DECK 1'))

rear_prints = []
def rtxt(xrv, z, t, size=1.9): rear_prints.append({'kind': 'printed_text', 'x': round(MX - xrv, 2), 'x_rear_view': xrv, 'z': z, 'text': t, 'size': size, 'src': P15})
def rline(x0, z0, x1, z1): rear_prints.append({'kind': 'printed_line', 'rect_xz_rear_view': [x0, z0, x1, z1], 'src': P15})
def rframe(x0, x1, z0, z1, r=1.5): rear_prints.append({'kind': 'printed_frame', 'rect_xz_rear_view': [x0, z0, x1, z1], 'r': r, 'src': P15})
for x0, x1, z0, z1 in ((86.0, 127.5, 36.4, 68.2), (129.0, 157.0, 36.4, 68.2), (162.0, 209.0, 36.4, 68.2), (234.5, 287.0, 30.8, 60.0)):
    rframe(x0, x1, z0, z1)
for xrv, z, t, s in ((93.0, 65.2, 'PHONO', 2.3), (107.0, 65.2, 'LINE', 2.3), (121.0, 63.4, 'CH-2', 3.6), (121.0, 46.3, 'GND', 2.0), (100.0, 57.5, 'L', 1.9), (100.0, 43.5, 'R', 1.9),
                     (143.0, 71.4, 'SESSION IN/OUT', 2.4), (135.0, 65.2, 'AUX', 2.3), (149.0, 65.2, 'REC', 2.3), (142.0, 57.5, 'L', 1.9), (142.0, 43.5, 'R', 1.9),
                     (175.0, 65.2, 'PHONO', 2.3), (189.0, 65.2, 'LINE', 2.3), (203.0, 63.4, 'CH-1', 3.6), (203.0, 46.3, 'GND', 2.0), (182.0, 57.5, 'L', 1.9), (182.0, 43.5, 'R', 1.9),
                     (36.0, 41.6, 'POWER', 2.3), (31.0, 7.8, 'AC IN~100-240V', 2.3), (79.5, 33.3, 'L', 1.9), (79.5, 19.3, 'R', 1.9), (72.2, 6.8, 'MASTER 2', 2.4),
                     (97.6, 31.4, 'R', 1.9), (132.6, 31.4, 'L', 1.9), (122.5, 6.8, 'MASTER 1 (XLR)', 2.4), (172.5, 29.7, 'R', 1.9), (194.5, 29.7, 'L', 1.9),
                     (183.5, 6.8, 'BOOTH (TRS)', 2.4), (210.0, 22.5, 'LEVEL', 2.0), (206.5, 12.6, 'LINE', 1.6), (213.5, 12.6, 'MIC', 1.6), (221.0, 6.8, 'MIC (TRS)', 2.4),
                     (260.75, 57.8, 'USB INTERFACE', 2.4), (247.5, 34.5, 'USB B', 1.9), (274.0, 34.5, 'USB A', 1.9), (247.5, 9.6, 'DECK 2', 1.9), (274.0, 9.6, 'DECK 1', 1.9),
                     (260.5, 6.8, 'SMART LINK / USB HUB', 2.4)):
    rtxt(xrv, z, t, s)
for x0, x1 in ((63.0, 66.5), (78.0, 83.0), (88.0, 110.0), (135.0, 157.0), (160.0, 171.0), (196.0, 207.0), (210.0, 213.5), (229.0, 233.5), (234.5, 238.0), (283.0, 287.0)):
    rline(x0, 6.6, x1, 7.0)
rear_prints.append({'kind': 'recess', 'rect_xz_rear_view': [206.5, 15.6, 214.5, 20.1], 'r': 0.6, 'color': '#0c0c0d', 'src': P15})
for xrv, z, d in ((82.0, 73.4, 10.8), (208.0, 73.4, 10.8), (100.0, 50.5, 6.2), (142.0, 50.5, 6.2), (182.0, 50.5, 6.2), (79.5, 26.3, 6.2), (6.0, 62.4, 6.2), (284.0, 62.4, 6.2),
                  (6.0, 12.4, 6.2), (284.0, 25.38, 6.2), (162.5, 6.98, 6.2), (260.75, 41.6, 6.2), (260.75, 17.4, 6.2), (16.0, 21.9, 6.2), (56.0, 21.9, 6.2),
                  (97.6, 11.6, 4.0), (117.4, 31.4, 4.0), (132.6, 11.6, 4.0), (152.4, 31.4, 4.0)):
    rear_prints.append({'kind': 'recess', 'rect_xz_rear_view': [xrv - d / 2, z - d / 2, xrv + d / 2, z + d / 2], 'r': d / 2, 'color': '#2a2a2d', 'src': P15, 'note': 'screw head'})
for r, note in (([41.36, 71.31, 68.73, 79.33], 'model name'), ([10.49, 64.5, 32.1, 79.4], 'maker logo, web address and "designed by / assembled in" lines'),
                ([10.0, 31.0, 20.5, 62.0], 'regulatory marks (CE, WEEE, PSE)'), ([125.5, 73.0, 166.0, 80.0], 'maker product-line logo'),
                ([218.0, 43.0, 235.0, 80.0], 'regulatory marks (RCM, UKCA, EAC, FCC)'), ([236.0, 71.5, 285.0, 80.5], 'software partner logo'),
                ([234.5, 26.5, 287.0, 30.3], 'turntable model name over the hub ports ("<model> / CONTROLLER")')):
    rear_prints.append({'kind': 'brand_mark', 'rect_xz_rear_view': r, 'note': note + '; leave blank', 'src': P15})

# ------------------------------------------------------------------ dossier
pub = lambda v, note=None: V(v, 'pub', PROD, note)
src_urls = {e['file']: e.get('url') for e in json.load(open(os.path.join(DEV, 'raw/sources.json'))) if e.get('file')}
page_urls = {e['file']: e.get('page_url') for e in json.load(open(os.path.join(DEV, 'raw/sources.json'))) if e.get('file')}
def link(f, kind, owner, notes):
    return {'url': src_urls.get(f) or page_urls.get(f), 'kind': kind, 'owner': owner, 'saved_as': 'raw/' + f, 'notes': notes}

dossier = {
    'schema_version': '1.1', 'id': 'reloop-elite', 'generated': datetime.date.today().isoformat(),
    'identity': {
        'brand': 'Reloop', 'model': 'Elite', 'maker': 'Reloop (Global Distribution GmbH & Co. KG, Muenster, Germany); "designed by Reloop Germany, assembled in PRC" (rear panel print)',
        'category': 'mixer', 'decks': 2, 'mixer_channels': 2,
        'year_released': V(2019, '3p', DDJT, '"Launched: January 2019" (Digital DJ Tips); bonedo lists it under NAMM 2019; maker page copy saved by the Wayback Machine on 2019-10-14'),
        'item_no': V('238128', 'pub', MAN, 'maker article number in the manual and image file names (238128_Reloop_IM.pdf, 238128_Reloop_TP.jpg)'),
        'software': [V('Serato DJ Pro, full version with the DVS Expansion Pack included', 'pub', PROD), V('Serato DJ Pro 2.1.2 or later required', 'pub', PROD)],
        'naming': 'Show as "in the style of a 2-channel battle mixer"; never as the maker\'s or as affiliated.',
        'variants': [{'model': None, 'note': 'none known: no colour or special edition found in the saved maker, retailer or review pages', 'c': 'est'}],
        'sibling': 'none in the same chassis; the closest finished device in this collection is djm-s11 (another 2-channel battle mixer with pads)',
        'layout': 'battle mixer: deck sections (FX unit with OLED, loop section, 8 RGB pads per side) at the outside, two channel strips and a central master / browse column, line faders, level meter and crossfader at the front; mic, curve and headphone controls on the front face',
    },
    'coordinate_system': {
        'units': 'mm', 'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ',
        'front_panel': 'the face toward the DJ: x as on top (from the left end), z up from the desk',
        'rear_panel': 'x as on top; x_rear_view = 290 - x is measured from the left as seen from behind; z up from the desk',
        'left_panel': 'the left end face: y as on top, z up from the desk', 'right_panel': 'the right end face: y as on top, z up from the desk',
        'heights': 'h is height above the 86.4 mm top plate a control stands on',
        'note': 'Top face 290.0 x 400.0 mm (p.14 outline). Overall depth 426.7 mm in the drawing: 9.4 mm of rear connectors and 17.3 mm of front knobs beyond the top face.',
    },
    'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party', 'drw': 'measured on the maker\'s to-scale vector drawing in the manual (238128 IM p.14 top, p.15 front and rear; scaled so the top face is the published 290.0 mm wide)',
                        'photo': 'measured on a maker render or a real photo scaled by a published or drawn size', 'est': 'estimate', 'mem': 'model memory, not checked'},
    'body': {
        'published': {'width_mm': pub(290.0), 'depth_mm': pub(414.0), 'height_mm': pub(107.5, 'potentiometers: 18.5 mm'), 'weight_kg': pub(6.0),
                      'also': [V('290 (w) x 426 (d) x 105 (h) mm (potentiometers: 18.5 mm), 6.3 kg', 'pub', P20, 'operating instructions, technical specifications'),
                               V('290 x 414 x 107.5 mm, 6 kg (launch-era maker page)', 'pub', WAY),
                               V('290 mm wide, 426 mm deep, 105 mm high, 6.3 kg', '3p', BON), V('290 x 414 x 107.5 mm, 6 kg', '3p', DDJT),
                               V('290 x 414 x 107.5 mm (potentiometer: 18.5 mm); spec table height 108 mm; 6 kg', '3p', THO),
                               V('11.42 in (29 cm) x 4.23 in (10.75 cm) x 16.3 in (41.4 cm), 13.23 lb (6 kg)', '3p', GC)],
                      'conflicts': ['Depth: maker web page 414 mm vs the maker manual 426 mm (bonedo also 426). The vector drawing gives a 400.0 mm top face and 426.7 mm overall (front knobs 17.3 mm proud, rear connectors 9.4 mm), so the manual figure is the overall depth; 414 mm matches neither (400 + front knobs = 417.3). Recorded side by side.',
                                    'Height: maker web 107.5 mm (Thomann table 108, Guitar Center 10.75 cm) vs manual and bonedo 105 mm. The front elevation gives 105.1 mm to the knob tops (plate 86.4 + knob 18.7), matching the manual.',
                                    'Weight: 6 kg (maker web, Digital DJ Tips, Thomann, Guitar Center) vs 6.3 kg (manual, bonedo).',
                                    'EQ range: manual "-45 dB (total kill) / -90 / +12 dB" vs maker web "-inf dB (total kill) / +9 dB"; mic EQ manual -26 / +12 dB vs web -12 / +12 dB.',
                                    'Pads: bonedo "250 mm" wide and deep (25 mm meant); the drawing gives 26.0 x 26.0 mm.']},
        'measured': {
            'top_face_width_mm': V(W, 'drw', P14, 'outline path 467.433 pt; scale 0.620412 mm/pt from the published width'),
            'top_face_depth_mm': V(D, 'drw', P14, 'outline comes out 400.00 mm at that scale; maker top render 400.2 mm (4.0052 px/mm from the width)'),
            'overall_depth_mm': V(426.7, 'drw', P14, 'rear connectors from y -9.39 to front knob tips at y 417.30'),
            'top_face_above_desk_mm': V(TOP, 'drw', P15, 'plate band z 83.40-86.40 in the front elevation'),
            'top_plate_thickness_mm': V(PLATE, 'drw', P15),
            'overall_height_mm': V(105.1, 'drw', P15, 'knob tops with the pointer nub (manual 105, web 107.5)'),
            'underside_above_desk_mm': V(FOOT, 'drw', P15, 'feet z 0-3.0; a second body line at z 3.8'),
            'tallest_part_above_top_mm': V(18.7, 'drw', P15, 'rotary knobs with the pointer nub (17.9 without); published "potentiometers 18.5 mm"'),
            'plate_overhang_mm': V(1.8, 'photo', FRR, 'maker front render: front face 1588 px wide under a 1608 px plate (about 1.8 mm per side). The p.15 elevation outline is 284.0 mm wide at the top-view scale (3.0 mm per side); the top view shows a line 0.27 mm inside the front edge. Not modelled (body box = plate size).'),
            'scale_checks': ['p.14 scaled to 290.0 mm wide: the top face comes out 400.00 mm deep and every part lands on round values (pads 26.00 mm at a 32.0 mm pitch, knob columns 91.5 / 198.5 mirrored about 145.0, screws 10.2 mm from the edges).',
                             'Maker top render (orthographic, 1800 px): plate 1161.5 px wide = 4.0052 px/mm; plate depth 1603 px = 400.2 mm (+0.06 %).',
                             'p.15 at the same scale, centred on the unit centre: front knob columns 20 / 53 / 86 / 136 / 186 / 235 mm and rear jack columns 93 / 107 / 121 mm come out round; the knob rings measure 17.2 / 16.0 mm as on the top view.',
                             'Maker front render: plate top 479 px x (290 / 1608 px) = 86.4 mm above the desk (p.15: 86.40); front knob spacing / plate width 0.742 in the render vs 215 / 290 = 0.741 in the drawing.',
                             'Height to the knob tops 105.1 mm vs the manual 105 mm (+0.1 %); overall depth 426.7 mm vs the manual 426 mm (+0.16 %).']},
        'silhouette_top': {'shape': 'rectangle', 'corner_radius_mm': V(3.0, 'drw', P14, 'outline corner arcs from 287.00 to 290.00'), 'outline_mm': [[0, 0], [W, 0], [W, D], [0, D]],
                           'extras': 'front knobs stand 17.3 mm proud of the front face; rear connectors up to 9.4 mm behind the rear face'},
        'modules': [],
        'seams': [],
        'end_caps': None,
        'front_fascia': None,
        'feet': {'count': 4, 'shape': 'round rubber feet', 'diameter_mm': V(20.0, 'drw', P15, 'width 20 mm along x in the front elevation (x 32.5-52.5 and 237.5-257.5)'),
                 'height_mm': V(FOOT, 'drw', P15), 'centres_mm': [{'x': 42.5, 'y': 37.0}, {'x': 247.5, 'y': 37.0}, {'x': 42.5, 'y': 365.0}, {'x': 247.5, 'y': 365.0}],
                 'conf': {'pos': 'photo', 'tol_mm': {'pos': 3.0}}, 'src': UNDER,
                 'note': 'x from the front elevation (drw); y from the real underside photo (thomann_459794_11, mirrored left-right as seen from below) scaled by the 400 mm depth; about 37 mm from the front and rear edges'},
        'underside': {'screws': V('about 16 screws along the edges and around the middle', 'photo', UNDER), 'label': {'text': ['maker label (rating plate)'], 'rect_mm': [200, 20, 270, 70], 'c': 'photo',
                      'note': 'rectangular label near the rear on the unit\'s right side (left in the photo, which is seen from below)'},
                      'vents': V('rows of slots in the middle', 'photo', UNDER), 'finish': 'black metal (same "deep black metallic" chassis)'},
        'side_insets': [],
        'top_plate_finish': 'deep black metallic plate; white legends; grey legend boxes with dark text; dotted fields around BROWSE and TWEAK FX',
        'engine': {'body_color': '#141416', 'face_color': '#161618', 'top_color': '#131315', 'legend_color': LEG, 'legend_dim_color': DIM,
                   'top_roughness': 0.55, 'top_metalness': 0.25, 'body_roughness': 0.6, 'body_metalness': 0.2, 'top_plate_mm': PLATE, 'top_plate_color': '#151517'},
    },
    'materials': [
        {'part': 'chassis', 'material': V('metal chassis', 'pub', PROD, '"Rock-solid construction in a durable metal design"'), 'finish': 'deep black metallic', 'color': '#141416',
         'also': V('massive metal chassis in metallic black', '3p', BON)},
        {'part': 'top plate', 'material': V('metal plate, 3.0 mm band in the elevation', 'drw', P15), 'finish': 'black, fine metallic (maker render #131315)', 'color': '#131315'},
        {'part': 'knobs', 'material': V('plastic, knurled', 'photo', TOPR), 'finish': 'black with a white pointer; MASTER and the curve knobs with a blue lit ring; CUE knobs with a grey top; TWEAK FX white-silver', 'color': '#3f3e43'},
        {'part': 'fader caps', 'material': V('plastic', 'photo', TOPR), 'finish': 'black with a blue line (line faders, crossfader), black with a white line (mini faders)', 'color': '#141823'},
        {'part': 'pads', 'material': V('rubber, RGB lit, velocity-sensitive', 'pub', PROD), 'finish': 'white-grey when unlit (real photos)', 'color': 'RGB'},
        {'part': 'keys', 'material': V('dark caps with a lit frame and legend', 'photo', TOPR), 'finish': 'cyan (FX, ON, HOLD, SMP FX, pad modes), red-orange (LOAD), yellow (IN/OUT), salmon (PARAMETER), white (MODE, SHIFT, BACK)', 'color': KEYCAP},
    ],
    'specs': {
        'software': [V('Serato DJ Pro with the DVS Expansion Pack (full version included)', 'pub', PROD), V('Serato DJ Pro 2.1.2', 'pub', PROD, 'software requirement')],
        'decks': V(2, 'pub', PROD), 'channels': 2,
        'pads': V('16 velocity-sensitive RGB pads (8 per deck), 4 mode keys with 3 layers = 12 modes, dual-layer parameter keys', 'pub', PROD),
        'displays': V('2 OLED displays for effect names, BPM and beat parameters', 'pub', PROD),
        'faders': {'type': V('3x mini Innofader Pro (contact-free)', 'pub', PROD), 'cut_in': V('cut-in 0.0 to 3.2 mm in 0.1 mm steps (setup menu)', 'pub', P18),
                   'line_fader_scale_mm': V(41.5, 'drw', P14), 'crossfader_scale_mm': V(41.5, 'drw', P14), 'slot_mm': V(50.5, 'drw', P14)},
        'fx': V('2 FX units for Serato DJ Pro effects (3 slots, ON / HOLD, LEVEL/DEPTH mini fader, BEATS encoder); Tweak FX per channel (Filter, Crush, Flanger, White Noise, user)', 'pub', PROD),
        'usb': V('DUAL 10 in / 10 out USB 2.0 audio interface, 24-bit, two USB-B ports for two computers; 2 Smart Link USB-A hub ports', 'pub', PROD),
        'audio': {'frequency_response': V('20 Hz - 20 kHz', 'pub', P20),
                  'inputs': V('2x phono RCA, 2x line RCA, AUX RCA, mic/line TRS, 2x Smart Link USB (type A), 2x USB (type B)', 'pub', P20),
                  'outputs': V('Master XLR (balanced), master RCA (unbalanced), booth TRS (balanced), rec RCA (unbalanced), headphones 6.3 / 3.5 mm jack', 'pub', P20),
                  'eq': [V('-45 dB (total kill) / -90 / +12 dB at 70 Hz, 1 kHz, 13 kHz', 'pub', P20), V('-inf dB (total kill) / +9 dB at 70 Hz, 1 kHz, 13 kHz', 'pub', PROD)],
                  'mic_eq': [V('-26 dB / +12 dB at 100 Hz, 10 kHz', 'pub', P20), V('-12 dB / +12 dB at 100 Hz, 10 kHz', 'pub', PROD)]},
        'power': {'spec': V('AC IN 100-240 V (IEC inlet, rear)', 'drw', P15)},
        'price': [V('EUR 1,249.99 (launch-era maker page)', 'pub', WAY), V('USD 1,299 / GBP 1,249 / EUR 1,304', '3p', DDJT), V('EUR 1,249', '3p', BON), V('USD 1,399.99', '3p', GC)],
        'in_the_box': V('Serato DJ Pro full version with DVS Expansion Pack, 2 Serato control vinyls with NoiseMap, USB cable, power cord, instructions, 90 days BPM Supreme', 'pub', P20),
    },
    'io': [{'panel': c.get('surface'), 'id': c['id'], 'type': c['style'] if c['type'] in ('socket', 'terminal') else c['type'], 'role': c['name'], 'count': 1}
           for c in front + rear if c['type'] in ('socket', 'terminal', 'switch')],
    'top_panel': {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': top_prints, 'wells': [],
                  'print_source': 'legends at the drawing\'s positions (p.14), colours from the maker top render, redrawn as our own type; brand_mark zones left blank; the partner name in "<partner> FX UNIT n" is left out'},
    'left_panel': {'size_mm': [D, TOP], 'controls': [], 'prints': [], 'note': 'plain end wall; no straight side view exists (bonedo side photo is oblique): nothing visible on it'},
    'right_panel': {'size_mm': [D, TOP], 'controls': [], 'prints': [], 'note': 'as the left end'},
    'front_panel': {'size_mm': [W, TOP], 'controls': front, 'prints': front_prints},
    'rear_panel': {'size_mm': [W, TOP], 'controls': rear, 'prints': rear_prints},
    'internals': {'known': [], 'not_known': ['boards, chassis wall thickness and inner layout: no teardown, service manual, spare-part listing or FCC internal photos found'],
                  'src': ['raw/NOT-FOUND.md'], 'photos': []},
    'models_3d': {'exact': None, 'nearest': [{'name': 'Reloop Elite Mixer (Sketchfab, by DDman1000)', 'downloadable': False, 'used': False, 'note': 'recorded only; never imported, converted or traced'}],
                  'searched': ['Sketchfab, GrabCAD, CGTrader, TurboSquid, Thingiverse (collecting run)'], 'technique_refs': 'see /mnt/project-files/gear-builder/refs3d/TECHNIQUES.md'},
    'reference_files': json.load(open(os.path.join(DEV, 'raw/sources.json'))),
    'reference_links': [
        link('pages/reloop_elite_product_page.txt', 'page', 'maker', '290 (W) x 414 (D) x 107.5 (H) mm (potentiometers 18.5 mm), 6 kg; EQ -inf / +9 dB; mic EQ -12 / +12 dB; 3x mini Innofader Pro; 2 OLEDs; DUAL 10 in/out USB 2.0 24-bit; Serato DJ Pro 2.1.2'),
        link('pages/wayback_20191014_reloop-elite_product_page.txt', 'page', 'maker (archived)', '2019-10-14 copy: same dimensions; EUR 1,249.99'),
        {'url': None, 'kind': 'manual', 'owner': 'maker', 'saved_as': MAN, 'notes': 'p.14 top, p.15 front and rear, p.16 connections (vector); p.20 specs: 290 x 426 x 105 mm, 6.3 kg; EQ -45 / -90 / +12 dB'},
        link('pages/bonedo_reloop-elite-test.txt', 'review', 'bonedo', '290 x 426 x 105 mm, 6.3 kg; metallic black metal chassis; pads "250 mm" (25 mm meant); short FX fader; EUR 1,249'),
        link('pages/digitaldjtips_reloop-elite-review.txt', 'review', 'Digital DJ Tips', 'launched January 2019; 290 x 414 x 107.5 mm, 6 kg; USD 1,299 / GBP 1,249 / EUR 1,304'),
        link('pages/thomann_uk_reloop-elite.txt', 'retailer', 'Thomann', '290 x 414 x 107.5 mm, table height 108 mm, 6 kg; underside photo thomann_459794_11'),
        link('pages/guitarcenter_reloop-elite.txt', 'retailer', 'Guitar Center', '29 x 10.75 x 41.4 cm, 6 kg; USD 1,399.99'),
        link('pages/serato_hardware_reloop-elite.txt', 'page', 'Serato', 'hardware page; front, reverse, top-down renders'),
        link('pages/reloop_elite_faq.txt', 'page', 'maker', 'FAQ: firmware menu, fader calibration'),
    ],
    'gaps': ['No straight left or right end view: the end walls are plain in the model (the bonedo side photo is oblique).',
             'Feet y positions come from one real underside photo (about +-3 mm); feet x from the front elevation.',
             'TWEAK FX, mini fader, cue fader and key / pad heights are hidden in both elevations (estimated).',
             'The plate overhangs the walls by about 1.8 mm per side (front render; the elevation outline suggests 3.0): not modelled.',
             'Pad, key and meter colours are as lit in the maker render (software sets them); OLED content is our own.',
             'Depth 414 mm (maker web) is unexplained by the drawing (400 mm top face, 426.7 mm overall).',
             'No internals, service manual, teardown or FCC internal photos.',
             'No 3D model was used.'],
}

out = os.path.join(DEV, 'dossier.json')
json.dump(dossier, open(out, 'w'), indent=1, ensure_ascii=False)
n = {'top': len(controls), 'front': len(front), 'rear': len(rear), 'prints': len(top_prints), 'front_prints': len(front_prints), 'rear_prints': len(rear_prints)}
print('wrote', out, n)
