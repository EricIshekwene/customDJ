"""Build dossier.json for the djm-900nxs2 folder.

usage: python3 -I tools/build_dossier.py <device folder>

Sources (all read by this script, nothing is imported or run from raw/):
  * DRI1300A operating instructions p.7: vector top drawing (control panel). Scaled so the body outline
    (61.226 .. 442.575 pt) equals the published 333 mm width: k = 0.873213 mm per pt. Origin = rear-left
    corner of the top face (61.226, 69.979 pt).
  * DRI1300A p.6: vector rear drawing, scaled the same way on its own outline (38.27 .. 491.81 pt = 333 mm).
  * maker top render 2208 x 2724 (6.6246 px per mm, origin (1, 95.5) px): colours, lit look, screws, the
    few items the drawing leaves out (lever positions, indicator strips).
Control positions and sizes were measured with tools/p7_shapes.py and tools/grid_view.py; they are written
out below. Printed dots, scale ticks and thin lines are taken from the drawing as positions and sizes only and
drawn as plain dots / bars; lettering is our own text placed at the measured spots. Brand marks are left blank.
"""
import json, sys, math, os, datetime
import numpy as np
import pymupdf

DEV = sys.argv[1].rstrip('/')
PDF = DEV + '/raw/manuals/DJM_900NXS2_DRI1300A_operating-instructions_en.pdf'
S7 = 'raw/manuals/DJM_900NXS2_DRI1300A_operating-instructions_en.pdf#page=7'
S6 = 'raw/manuals/DJM_900NXS2_DRI1300A_operating-instructions_en.pdf#page=6'
QS = 'raw/manuals/DJM_900NXS2_DRH1330C_quickstart_en.pdf#page=14'
REN = 'raw/photos-official/pioneerdj-archive_djm-900nxs2_1.png'
REAR_REN = 'raw/photos-official/pioneerdj-archive_djm-900nxs2_3.png'
ANG_REN = 'raw/photos-official/pioneerdj-archive_djm-900nxs2_2.png'
G4M = 'raw/photos-retailer/g4m_secondhand_1135196_1200.jpg'
B07 = 'raw/photos-other/bonedo_07_Pioneer_DJM-900NXS2b.jpg'
B25 = 'raw/photos-other/bonedo_25_Pioneer_DJM-900NXS2.jpg'
SPEC19 = 'raw/pages/pioneerdj_2019-wayback_specifications_black.txt'
NEWS = 'raw/pages/pioneerdj_news_2016_meet-the-new-cdj-2000nxs2-and-djm-900nxs2.txt'
PARTS = 'raw/internals/instrumentalparts_DJM900NXS2_exploded-views-parts-list.pdf'
BONEDO = 'raw/pages/bonedo_test_de.txt'

W, D_TOP = 333.0, 390.0          # top face: flat plate 0..390; 390..396.85 is the rounded front edge seen from above
TOP_Z = 87.5                      # top face above the desk (rear drawing, top edge to foot bottom)
LEG, DIM, PANEL = '#e6e7ea', '#a4a5a9', '#141415'

def r2(v): return round(float(v), 2)

# ------------------------------------------------------------------ drawing access
doc = pymupdf.open(PDF)
def page_mm(pno, X0, Y0, X1):
    K = 333.0 / (X1 - X0); pg = doc[pno - 1]
    shapes = []
    for p in pg.get_drawings():
        pts = []
        for it in p['items']:
            for q in it[1:]:
                if hasattr(q, 'x'): pts.append(((q.x - X0) * K, (q.y - Y0) * K))
                elif hasattr(q, 'x0'): pts += [((q.x0 - X0) * K, (q.y0 - Y0) * K), ((q.x1 - X0) * K, (q.y1 - Y0) * K)]
                elif hasattr(q, 'ul'): pts += [((v.x - X0) * K, (v.y - Y0) * K) for v in (q.ul, q.ur, q.ll, q.lr)]
        R = p['rect']
        shapes.append({'x0': (R.x0 - X0) * K, 'y0': (R.y0 - Y0) * K, 'x1': (R.x1 - X0) * K, 'y1': (R.y1 - Y0) * K,
                       'types': ''.join(it[0] for it in p['items']), 'fill': p.get('fill'), 'color': p.get('color'), 'width': p.get('width'), 'pts': pts})
    spans = []
    for b in pg.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            for s in l['spans']:
                if not s['text'].strip(): continue
                x0, y0, x1, y1 = s['bbox']
                spans.append({'text': s['text'].strip(), 'x0': (x0 - X0) * K, 'y0': (y0 - Y0) * K, 'x1': (x1 - X0) * K, 'y1': (y1 - Y0) * K,
                              'size': s['size'], 'em': s['size'] * K, 'white': s['color'] == 0xffffff})
    return K, shapes, spans

K7, SH7, SP7 = page_mm(7, 61.226, 69.979, 442.575)
K6, SH6, SP6 = page_mm(6, 38.27, 118.77, 491.81)
hexcol = lambda c: None if c is None else '#%02x%02x%02x' % tuple(int(v * 255) for v in c)  # truncation, as in tools/p7_shapes.py
# scale check: the body outline must be 333 x 396.85 (top face incl. the front edge band)
outline = [s for s in SH7 if s['types'].startswith('lcl') and abs(s['x0']) < 0.3 and abs(s['x1'] - 333.17) < 0.5 and abs(s['y1'] - 396.89) < 0.5]
assert outline, 'top face outline not found on p.7 (scale frame changed?)'

def conf(pos='drw', size='drw', h='est', tp=0.3, ts=0.3, th=1.5):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}

C = []   # top controls
def add(**c):
    c.setdefault('surface', 'top'); c.setdefault('conf', conf()); c.setdefault('src', S7); C.append(c); return c

# ------------------------------------------------------------------ USB section
for n, x, px in (('a', 16.48, 16.58), ('b', 45.51, 45.61)):
    add(id=f'usb.port_{n}', section='usb', type='socket', name=f'USB {n.upper()} port (USB-B, to PC / Mac)', x=px, y=34.13, w=14.66, d=16.19,
        style='usb_b', opening={'w': 11.0, 'hgt': 9.0}, housing={'outer': [18.92, 24.83], 'inner': [16.57, 21.75], 'x': x, 'y': 36.91},
        manual_ref='15', function=f'USB-B terminal for computer {n.upper()} (audio + MIDI)', notes='port sits low in a housing well; the housing is the 18.92 x 24.83 mm frame')
    add(id=f'usb.indicator_{n}', section='usb', type='led_meter', name=f'USB {n.upper()} connection indicator', x=r2(x + 0.05), y=46.77, w=14.98, d=1.86,
        style='indicator_strip', leds={'count': 1, 'pitch': 1, 'shape': 'rect', 'w': 14.98, 'd': 1.86, 'colors': ['#b9e21f'], 'lit': 1}, light='#b9e21f',
        manual_ref='14', function='lit: computer connected and selected')
    add(id=f'usb.midi_{n}', section='usb', type='button', name=f'MIDI ON/OFF button ({n.upper()})', x=r2(x + 0.04), y=61.08, w=12.84, d=8.65, h=3.0,
        face={'w': 9.26, 'd': 5.44}, style='framed', light='#b9e21f', cap_text='\u2014', manual_ref='13', function='MIDI on / off for the computer on this USB port')
# ------------------------------------------------------------------ MIC section
for n, x, y in ((1, 18.94, 91.40), (2, 43.42, 91.70)):
    add(id=f'mic.level_{n}', section='mic', type='knob', name=f'MIC{n} LEVEL knob', x=x, y=y, dia=9.62, skirt_dia=13.38, h=17.0, shape='round',
        style='knob_pointer_grey', body_color='#5f6165', cap_color='#8b8d91', manual_ref='12', function=f'MIC{n} level, -inf to 0 dB',
        scale_print='dots from the drawing (prints mic.*)')
for n, y in (('hi', 110.89), ('low', 128.36)):
    add(id=f'mic.eq_{n}', section='mic', type='knob', name=f'MIC EQ {n.upper()} knob', x=31.14, y=y, dia=9.62, skirt_dia=13.38, h=17.0, shape='round',
        style='knob_pointer', manual_ref='11', function=f'mic {n.upper()} EQ, -12 to +12 dB ({"10 kHz" if n == "hi" else "100 Hz"})')
add(id='mic.indicator', section='mic', type='led_meter', name='MIC indicator', x=52.80, y=140.70, dia=3.28, style='indicator',
    leds={'count': 1, 'pitch': 1, 'dia': 3.28, 'colors': ['#ff2a3a'], 'lit': 1}, light='#ff2a3a', manual_ref='10', function='off: mic off; lit: on; blinking: talk over')
add(id='mic.switch', section='mic', type='switch', name='MIC OFF / ON / TALK OVER selector', x=31.76, y=149.89, w=18.11, d=7.51, h=5.0, shape='slide', style='slide_3pos',
    orientation='horizontal', positions=['OFF', 'ON', 'TALK OVER'], lever={'w': 10.09, 'd': 6.59, 'h': 4.0, 'x': 34.10, 'stripe': None, 'note': 'lever drawn at x 34.10 on the drawing; h est'},
    manual_ref='9', function='mic off / on / talk over')
add(id='mic.beat_fx_indicator', section='mic', type='led_meter', name='MIC BEAT FX indicator', x=30.98, y=161.09, w=19.71, d=4.4, style='indicator_text',
    leds={'count': 1, 'pitch': 1, 'shape': 'rect', 'w': 19.71, 'd': 4.4, 'colors': ['#2f7dff'], 'lit': 1}, light='#2f7dff', cap_text='BEAT FX',
    manual_ref='8', function='lit when the Beat FX channel selector is set to MIC')
# ------------------------------------------------------------------ SOUND COLOR FX
for nm, x, y in (('space', 13.67, 181.47), ('dub_echo', 31.17, 181.47), ('sweep', 48.66, 181.47), ('noise', 13.67, 202.57), ('crush', 31.17, 202.57), ('filter', 48.66, 202.57)):
    add(id=f'scfx.{nm}', section='sound_color_fx', type='button', name=f'SOUND COLOR FX {nm.replace("_", " ").upper()} button', x=x, y=y, w=12.83, d=9.78, h=4.0,
        face={'w': 10.26, 'd': 7.2}, style='framed', light='#d6d8dc', manual_ref='7', function=f'turn the {nm.replace("_", " ")} Sound Color FX on / off (blinks when on)')
add(id='scfx.parameter', section='sound_color_fx', type='knob', name='SOUND COLOR FX PARAMETER knob', x=31.18, y=226.87, dia=13.35, h=18.0, shape='round',
    style='knob_pointer', top_finish='chrome-look top in the render', manual_ref='6', function='adjust the Sound Color FX parameter')
# ------------------------------------------------------------------ LINK / HEADPHONES
add(id='link.cue', section='link', type='button', name='LINK CUE button', x=31.19, y=253.68, w=22.3, d=10.18, h=4.0, face={'w': 19.35, 'd': 7.21},
    style='lit_full', light='#ff6a1f', cap_text='CUE', manual_ref='5', function='monitor the LINK sound (rekordbox / player link)')
add(id='hp.mono_split', section='headphones', type='switch', name='MONO SPLIT / STEREO selector', x=31.18, y=275.47, w=14.41, d=7.51, h=5.0, shape='slide', style='slide_2pos',
    orientation='horizontal', positions=['MONO SPLIT', 'STEREO'], lever={'w': 10.09, 'd': 6.59, 'h': 4.0, 'x': 33.34, 'note': 'shown at STEREO as in the maker render (photo); the drawing centres it'},
    manual_ref='4', function='headphone monitor: cue left / master right, or stereo')
add(id='hp.mixing', section='headphones', type='knob', name='Headphones MIXING knob', x=31.19, y=299.50, dia=13.28, skirt_dia=16.45, h=18.0, shape='round',
    style='knob_pointer', manual_ref='3', function='balance CUE and MASTER in the headphones')
add(id='hp.level', section='headphones', type='knob', name='Headphones LEVEL knob', x=31.19, y=327.93, dia=13.28, skirt_dia=16.45, h=18.0, shape='round',
    style='knob_pointer', manual_ref='2', function='headphone level')
add(id='hp.phones_mini', section='headphones', type='socket', name='PHONES 3.5 mm stereo mini jack', x=31.19, y=359.10, dia=9.77, hole_dia=5.42, style='jack_3_5',
    manual_ref='1', function='headphones (3.5 mm)', notes='on the top face, not the front')
add(id='hp.phones_quarter', section='headphones', type='socket', name='PHONES 1/4 in stereo jack', x=31.19, y=377.19, dia=11.92, hole_dia=6.62, style='jack_6_35_gold',
    ring_color='#c9a23a', manual_ref='1', function='headphones (1/4 in)', notes='gold ring in the maker render')
# ------------------------------------------------------------------ channels 1-4
CH = {1: dict(sel=81.84, clip=68.37, trim=82.22, eq=82.22, col=82.14, cue=81.52, bfx=82.05, bfxw=19.71, fad=82.08, xf=81.85, met=63.89, deck='DECK 3/C'),
      2: dict(sel=124.94, clip=110.66, trim=124.52, eq=125.05, col=125.77, cue=125.15, bfx=125.05, bfxw=20.21, fad=125.58, xf=125.71, met=106.72, deck='DECK 1/A'),
      3: dict(sel=167.91, clip=154.02, trim=167.88, eq=168.36, col=168.59, cue=167.97, bfx=168.01, bfxw=20.48, fad=168.59, xf=168.51, met=150.04, deck='DECK 2/B'),
      4: dict(sel=210.93, clip=196.96, trim=210.81, eq=211.31, col=212.04, cue=211.42, bfx=211.08, bfxw=19.71, fad=211.70, xf=211.61, met=192.98, deck='DECK 4/D')}
METER_COLS = ['#ff2b2b'] + ['#ff8c1a'] * 4 + ['#d6e51e'] * 10
for n, v in CH.items():
    s = f'ch{n}'
    add(id=f'{s}.input', section=s, type='rotary_switch', name=f'CH{n} input selector', x=v['sel'], y=33.80, dia=14.0, skirt_dia=16.48, h=16.0, shape='round',
        style='selector_pointer', positions=['USB A', 'USB B', 'DIGITAL', 'LINE', 'PHONO', 'RETURN AUX'], manual_ref='16',
        function=f'choose the CH{n} source', conf=conf(size='drw', h='photo', th=2.0), dia_note='outer circle 16.48 mm on the drawing; knob body 14.0 est',
        h_src=B07)
    add(id=f'{s}.clip', section=s, type='led_meter', name=f'CH{n} CLIP indicator', x=v['clip'], y=50.89, w=12.16, d=4.4, style='indicator_text',
        leds={'count': 1, 'pitch': 1, 'shape': 'rect', 'w': 12.16, 'd': 4.4, 'colors': ['#ff2b2b'], 'lit': 1}, light='#ff2b2b', cap_text='CLIP',
        manual_ref='17', function='blinks when the input level is too high')
    add(id=f'{s}.trim', section=s, type='knob', name=f'CH{n} TRIM knob', x=v['trim'], y=62.73, dia=11.63, skirt_dia=14.41, h=18.0, shape='round',
        style='knob_pointer_grey', body_color='#5f6165', cap_color='#8b8d91', manual_ref='18', function='input gain, -inf to +9 dB')
    for band, y, f in (('hi', 92.65, '30 kHz'), ('mid', 122.77, '1 kHz'), ('low', 153.42, '20 Hz')):
        add(id=f'{s}.eq_{band}', section=s, type='knob', name=f'CH{n} EQ {band.upper()} knob', x=v['eq'], y=y, dia=13.28, skirt_dia=16.45, h=18.0, shape='round',
            style='knob_pointer', skirt_color='#b9bbbf', manual_ref='19', function=f'{band.upper()} EQ / isolator, -26 dB (EQ) or -inf (ISO) to +6 dB ({f})',
            skirt_note='silver skirt ring in the maker render (drawn by model/extra.js)')
    add(id=f'{s}.meter', section=s, type='led_meter', name=f'CH{n} level indicator', x=v['met'], y=110.70, w=3.33, d=100.28, style='meter_column', orientation='vertical',
        leds={'count': 15, 'pitch': 6.57, 'y0': 64.73, 'shape': 'rect', 'w': 2.06, 'd': 4.51, 'colors': METER_COLS, 'lit': 15}, light='#d6e51e',
        manual_ref='20', function='pre-fader channel level, 15 segments (12 to -30 dB)', lit_note='all lit as in the maker render')
    add(id=f'{s}.color', section=s, type='knob', name=f'CH{n} COLOR knob', x=v['col'], y=191.56, dia=17.5, h=20.4, shape='round', style='knob_pointer_metal_knurled',
        manual_ref='21', function='Sound Color FX amount for the channel (centre: off)', conf=conf(h='est', th=1.0),
        h_note='tallest part: published height 107.9 - 87.5 body = 20.4 mm (est which part)')
    add(id=f'{s}.cue', section=s, type='button', name=f'CH{n} CUE button', x=v['cue'], y=217.95, w=22.3, d=10.18, h=4.0, face={'w': 19.35, 'd': 7.21},
        style='lit_full', light='#ff6a1f', cap_text='CUE', manual_ref='5', function=f'monitor CH{n} in the headphones')
    add(id=f'{s}.beat_fx_indicator', section=s, type='led_meter', name=f'CH{n} BEAT FX indicator', x=v['bfx'], y=232.83, w=v['bfxw'], d=4.4, style='indicator_text',
        leds={'count': 1, 'pitch': 1, 'shape': 'rect', 'w': v['bfxw'], 'd': 4.4, 'colors': ['#2f7dff'], 'lit': 1}, light='#2f7dff', cap_text='BEAT FX',
        manual_ref='8', function='lit when Beat FX is assigned to this channel')
    add(id=f'{s}.fader', section=s, type='channel_fader', name=f'CH{n} channel fader', x=v['fad'], y=285.10, slot={'x': v['fad'], 'y0': 259.29, 'y1': 310.32, 'w': 3.06},
        travel_mm=45, travel_conf={'v': 45, 'c': '3p', 'src': 'raw/pages/bonedo_test_de.txt', 'note': 'bonedo: "45-Millimeter-Channelfader"; the printed scale 10..0 spans 44.2 mm on the drawing'},
        cap={'w': 21.21, 'd': 9.06, 'h': 13.0, 'color': '#1d1d1f', 'finish': 'black with a chrome centre stripe', 'line_color': '#eeeef0'}, h=13.0, shape='slot', style='fader_flat',
        scale={'x0': 67.6 + (v['fad'] - 82.08), 'x1': 96.5 + (v['fad'] - 82.08), 'y0': 262.65, 'y1': 306.85, 'ticks': 11, 'pitch_mm': 4.42, 'color': LEG, 'labels': [],
               'note': 'full-width lines are drawn as prints from the drawing; numbers 10..0 printed between the faders'},
        manual_ref='22', function=f'CH{n} level', cap_position_note='cap at mid travel as drawn')
    add(id=f'{s}.xf_assign', section=s, type='switch', name=f'CH{n} CROSS FADER ASSIGN switch', x=v['xf'], y=336.84, w=16.16, d=9.92, h=5.0, shape='slide', style='slide_3pos',
        orientation='horizontal', positions=['A', 'THRU', 'B'], lever={'w': 8.98, 'd': 6.02, 'h': 4.0, 'x': v['xf'], 'stripe': '#e8e8ea'}, manual_ref='23',
        function='send the channel to side A or B of the crossfader, or THRU')
# ------------------------------------------------------------------ crossfader
add(id='mixer.crossfader', section='mixer', type='crossfader', name='Crossfader (magnetic)', x=146.79, y=374.14, slot={'y': 374.14, 'x0': 120.07, 'x1': 173.09, 'w': 2.96},
    slot_length_mm=53.02, travel_conf={'v': None, 'c': 'est', 'src': None, 'note': 'travel not published; scale lines span 45.05 mm (123.95..169.0) on the drawing'},
    cap={'w': 8.84, 'd': 20.54, 'h': 13.0, 'color': '#1d1d1f', 'finish': 'black with a chrome centre stripe', 'line_color': '#eeeef0'}, h=13.0, shape='slot', style='fader_flat',
    orientation='horizontal', side_labels=['A', 'B'], manual_ref='24', function='crossfade between A and B (magnetic fader, 3 curves)',
    magnetic={'v': True, 'c': 'pub', 'src': NEWS})
# ------------------------------------------------------------------ master strip
add(id='master.level', section='master', type='knob', name='MASTER LEVEL knob', x=250.24, y=33.60, dia=13.38, skirt_dia=16.53, h=18.0, shape='round', style='knob_pointer',
    manual_ref='25', function='master output level')
add(id='master.clip', section='master', type='led_meter', name='MASTER CLIP indicator', x=250.33, y=50.89, w=12.16, d=4.4, style='indicator_text',
    leds={'count': 1, 'pitch': 1, 'shape': 'rect', 'w': 12.16, 'd': 4.4, 'colors': ['#ff2b2b'], 'lit': 1}, light='#ff2b2b', cap_text='CLIP', manual_ref='17',
    function='blinks when the master level is too high')
add(id='master.meter', section='master', type='led_meter', name='MASTER level indicator (L / R)', x=250.26, y=110.70, w=18.69, d=100.28, style='meter_column', orientation='vertical',
    leds={'count': 15, 'pitch': 6.587, 'y0': 64.72, 'columns': [242.58, 257.94], 'shape': 'rect', 'w': 2.06, 'd': 4.51,
          'colors': ['#ff2b2b'] * 2 + ['#ff8c1a'] * 4 + ['#d6e51e'] * 9, 'lit': 15}, light='#d6e51e', manual_ref='26', function='master level L / R, 15 segments (15 to -27 dB)')
add(id='master.balance', section='master', type='knob', name='BALANCE knob', x=250.07, y=191.32, dia=13.35, skirt_dia=16.53, h=18.0, shape='round', style='knob_pointer',
    manual_ref='27', function='master L / R balance')
add(id='master.cue', section='master', type='button', name='MASTER CUE button', x=250.21, y=217.95, w=22.3, d=10.18, h=4.0, face={'w': 19.35, 'd': 7.21}, style='lit_full',
    light='#ff6a1f', cap_text='CUE', manual_ref='5', function='monitor the master in the headphones')
add(id='master.beat_fx_indicator', section='master', type='led_meter', name='MASTER BEAT FX indicator', x=250.21, y=232.83, w=19.9, d=4.4, style='indicator_text',
    leds={'count': 1, 'pitch': 1, 'shape': 'rect', 'w': 19.9, 'd': 4.4, 'colors': ['#2f7dff'], 'lit': 1}, light='#2f7dff', cap_text='BEAT FX', manual_ref='8',
    function='lit when Beat FX is assigned to the master')
add(id='master.booth', section='master', type='knob', name='BOOTH MONITOR knob', x=250.30, y=259.28, dia=12.95, skirt_dia=16.01, h=18.0, shape='round', style='knob_pointer',
    manual_ref='28', function='booth output level')
for nid, nm, y, pos, lx, ref, fn in (('eq_curve', 'EQ CURVE selector', 291.08, ['ISOLATOR', 'EQ'], 246.65, '29', 'channel EQ works as an EQ or as an isolator'),
                                     ('ch_fader_curve', 'CH FADER curve selector', 313.95, ['fast', 'linear', 'slow'], 250.22, '30', 'channel fader curve (3)'),
                                     ('xf_curve', 'CROSS FADER curve selector', 336.89, ['scratch', 'cut', 'smooth'], 250.22, '31', 'crossfader curve (3)')):
    add(id=f'master.{nid}', section='master', type='switch', name=nm, x=250.22, y=y, w=16.08, d=10.23, h=5.0, shape='slide', style='slide_%dpos' % len(pos), orientation='horizontal',
        positions=pos, lever={'w': 8.93, 'd': 6.21, 'h': 4.0, 'x': lx, 'stripe': '#e8e8ea', 'note': 'position from the maker render (photo)' if nid == 'eq_curve' else 'centre as drawn'},
        manual_ref=ref, function=fn, positions_note='curve positions are printed as icons (not drawn here)' if nid != 'eq_curve' else None)
# ------------------------------------------------------------------ SEND / RETURN
add(id='sr.source', section='send_return', type='switch', name='SEND/RETURN source selector (1/4" JACK / USB)', x=285.28, y=27.22, w=14.41, d=7.51, h=5.0, shape='slide',
    style='slide_2pos', orientation='horizontal', positions=['1/4" JACK', 'USB'], lever={'w': 10.09, 'd': 6.59, 'h': 4.0, 'x': 286.82}, manual_ref='32',
    function='external effect via the 1/4 in jacks or the USB-A port')
add(id='sr.return_type', section='send_return', type='switch', name='RETURN TYPE selector (AUX / INSERT)', x=285.28, y=42.45, w=14.41, d=7.51, h=5.0, shape='slide',
    style='slide_2pos', orientation='horizontal', positions=['AUX', 'INSERT'], lever={'w': 10.09, 'd': 6.59, 'h': 4.0, 'x': 286.82}, manual_ref='33',
    function='return as an aux channel or as an insert')
add(id='sr.usb_a', section='send_return', type='socket', name='USB-A port for a mobile device (send / return)', x=315.22, y=29.0, w=19.0, d=17.0, style='usb_a',
    opening={'w': 12.5, 'hgt': 5.1}, housing={'outer': [22.12, 27.38], 'x': 315.22, 'y': 32.57}, manual_ref='34', function='iOS device / USB effector, 5 V 2.1 A',
    conf=conf(pos='photo', size='photo', tp=1.0, ts=1.0), notes='housing 22.12 x 27.38 from the drawing; port and lid position from the maker render', src=REN)
add(id='sr.usb_indicator', section='send_return', type='led_meter', name='SEND/RETURN USB indicator', x=315.0, y=40.3, w=14.8, d=1.8, style='indicator_strip',
    leds={'count': 1, 'pitch': 1, 'shape': 'rect', 'w': 14.8, 'd': 1.8, 'colors': ['#b9e21f'], 'lit': 1}, light='#b9e21f', manual_ref='14',
    function='lit when a device is connected to the USB-A port', conf=conf(pos='photo', size='photo', tp=0.6, ts=0.6), src=REN)
add(id='sr.level', section='send_return', type='knob', name='SEND/RETURN LEVEL knob', x=285.60, y=65.57, dia=13.28, skirt_dia=16.45, h=18.0, shape='round', style='knob_pointer',
    manual_ref='36', function='return level')
add(id='sr.on_off', section='send_return', type='button', name='SEND/RETURN ON/OFF button', x=315.31, y=64.82, dia=24.66, h=4.5, shape='round', style='round_lit',
    light='#4d8dff', manual_ref='35', function='send / return on / off')
# ------------------------------------------------------------------ BEAT FX
add(id='fx.display', section='beat_fx', type='display', name='Beat FX display (two OEL windows under one glass)', x=297.55, y=106.70, w=56.9, d=49.6, style='display_oled',
    glass={'rect': [269.1, 81.9, 326.0, 131.5], 'c': 'photo', 'src': REN},
    oleds=[{'x': 297.65, 'y': 97.21, 'w': 35.92, 'd': 13.41}, {'x': 297.65, 'y': 111.97, 'w': 35.92, 'd': 13.41}], accent='#e9edf2',
    part={'v': 'Matrix OEL MXS4057', 'c': '3p', 'src': PARTS}, manual_ref='37', function='effect name, BPM, beat value; our model shows generic bars only',
    conf=conf(pos='drw', size='photo', tp=0.4, ts=0.6))
add(id='fx.x_pad', section='beat_fx', type='touch_strip', name='X-PAD (touch strip, 8 beat values)', x=297.82, y=149.41, w=52.76, d=26.76, style='touch_xpad',
    frame={'w': 54.32, 'd': 32.14, 'x': 297.85, 'y': 149.98}, legends=[], manual_ref='38', function='touch a beat value; slide to change it')
for nm, x, ic in (('beat_left', 280.45, 'arrow_left'), ('beat_right', 314.94, 'arrow_right')):
    add(id=f'fx.{nm}', section='beat_fx', type='button', name=f'BEAT {"\u25c4" if "left" in nm else "\u25ba"} button', x=x, y=175.29, w=18.19, d=8.91, h=3.5, style='icon_dark',
        cap_icon=ic, manual_ref='39', function='beat value down / up')
add(id='fx.auto_tap', section='beat_fx', type='button', name='AUTO/TAP button', x=278.19, y=195.46, dia=9.22, h=3.5, shape='round', style='round_unlit', manual_ref='42',
    function='BPM mode: auto / tap')
add(id='fx.tap', section='beat_fx', type='button', name='TAP button', x=297.65, y=192.39, dia=18.52, h=4.0, shape='round', style='round_lit_ring', light='#2bd760', cap_text='TAP',
    inner_dia=12.24, manual_ref='40', function='tap the BPM')
add(id='fx.quantize', section='beat_fx', type='button', name='QUANTIZE (UTILITY, WAKE UP) button', x=317.16, y=195.46, dia=9.22, h=3.5, shape='round', style='round_unlit',
    led_dot={'dia': 2.6, 'color': '#ff2040'}, manual_ref='41', function='quantize on / off; hold: utility settings; wake up from auto standby')
for nm, x in (('low', 278.08), ('mid', 297.53), ('hi', 317.16)):
    add(id=f'fx.freq_{nm}', section='beat_fx', type='button', name=f'FX FREQUENCY {nm.upper()} button', x=x, y=217.74, w=14.77, d=9.76, h=4.0, face={'w': 11.35, 'd': 7.21},
        style='framed', light='#3c8cff', manual_ref='43', function=f'Beat FX on the {nm.upper()} band on / off')
add(id='fx.select', section='beat_fx', type='rotary_switch', name='Beat FX selector', x=297.88, y=243.35, dia=14.0, skirt_dia=16.48, h=16.0, shape='round', style='selector_pointer',
    positions=['DELAY', 'ECHO', 'PING PONG', 'SPIRAL', 'REVERB', 'TRANS', 'FILTER', 'FLANGER', 'PHASER', 'PITCH', 'SLIP ROLL', 'ROLL', 'VINYL BRAKE', 'HELIX'],
    positions_note='14 printed around the knob; "PHASHER" is a typo in the drawing text, the panel reads PHASER', manual_ref='44', function='choose one of 14 Beat FX')
add(id='fx.channel', section='beat_fx', type='rotary_switch', name='FX channel selector', x=297.88, y=272.65, dia=14.0, skirt_dia=16.48, h=16.0, shape='round', style='selector_pointer',
    positions=['CROSS FADER B', 'CROSS FADER A', 'MIC', '1', '2', '3', '4', 'MASTER'], manual_ref='45', function='channel the Beat FX is applied to')
add(id='fx.time', section='beat_fx', type='knob', name='TIME knob', x=297.54, y=301.93, dia=13.28, skirt_dia=16.45, h=18.0, shape='round', style='knob_no_pointer',
    manual_ref='46', function='effect time parameter')
add(id='fx.level_depth', section='beat_fx', type='knob', name='LEVEL/DEPTH knob', x=297.49, y=336.70, dia=13.28, skirt_dia=16.45, h=18.0, shape='round', style='knob_pointer',
    manual_ref='47', function='effect level / depth')
add(id='fx.on_off', section='beat_fx', type='button', name='Beat FX ON/OFF button', x=297.54, y=368.91, dia=24.82, h=4.5, shape='round', style='round_lit', light='#4d8dff',
    manual_ref='48', function='Beat FX on / off')

# ------------------------------------------------------------------ footprints (for label matching and print exclusion)
def half(c):
    if c.get('dia'): r = max(c.get('dia', 0), c.get('skirt_dia', 0) or 0) / 2; return r, r
    if c['type'] in ('channel_fader',): return 1.5, 25.5
    if c['type'] == 'crossfader': return 26.5, 1.5
    return c.get('w', 0) / 2, c.get('d', 0) / 2
def inside(c, x, y, pad=0.0):
    hx, hy = half(c)
    if c.get('dia'): return math.hypot(x - c['x'], y - c['y']) < hx + pad
    return abs(x - c['x']) < hx + pad and abs(y - c['y']) < hy + pad

BRAND = [{'id': 'brand.top_logo', 'rect': [128.5, 3.0, 201.5, 15.0], 'note': 'maker logo at the rear centre: not drawn'},
         {'id': 'brand.fader_logo', 'rect': [124.5, 354.0, 169.0, 359.6], 'note': 'crossfader trade mark above the crossfader: not drawn'},
         {'id': 'brand.model_name', 'rect': [241.0, 382.3, 318.0, 388.6], 'note': 'series / model name at the front right: not drawn'}]
def in_brand(x, y): return any(b['rect'][0] <= x <= b['rect'][2] and b['rect'][1] <= y <= b['rect'][3] for b in BRAND)

P = []   # top prints
def pr(**p): p.setdefault('c', 'drw'); p.setdefault('src', S7); P.append(p); return p
XPAD = next(c for c in C if c['id'] == 'fx.x_pad'); DISP = next(c for c in C if c['id'] == 'fx.display')
def in_rect(r, x, y): return r[0] <= x <= r[2] and r[1] <= y <= r[3]
XPAD_R = [XPAD['x'] - XPAD['w'] / 2, XPAD['y'] - XPAD['d'] / 2, XPAD['x'] + XPAD['w'] / 2, XPAD['y'] + XPAD['d'] / 2]
GLASS_R = DISP['glass']['rect']

# ------------------------------------------------------------------ text spans -> labels, cap text, printed text
NOT_LABEL = {'A', 'B', 'FX FREQUENCY', 'SOUND COLOR FX', 'THRU', 'LINK', 'HEADPHONES', 'MIC', 'USB', 'MASTER', 'BEAT FX', 'SEND', '/ RETURN'}
seen = set(); bars = [s for s in SH7 if hexcol(s['fill']) == '#bbbdbf' and s['color'] is None and (s['x1'] - s['x0']) > 20]
ts = lambda em: r2(em / 1.38)
for s in SP7:
    cx, cy = (s['x0'] + s['x1']) / 2, (s['y0'] + s['y1']) / 2
    if s['size'] >= 6.9 or not (0 < cx < 333 and 0 < cy < 397): continue
    key = (s['text'], round(cx, 1), round(cy, 1))
    if key in seen: continue
    seen.add(key); txt = s['text'].replace('X- PAD', 'X-PAD').replace('PHASHER', 'PHASER').replace('LEVEL /DEPTH', 'LEVEL/DEPTH').replace('ON/ OFF', 'ON/OFF').replace('  ', ' ')
    if in_rect(XPAD_R, cx, cy): XPAD['legends'].append({'text': txt, 'x': r2(cx), 'y': r2(cy), 'size': ts(s['em'])}); continue
    host = next((c for c in C if c['type'] in ('button', 'led_meter') and c.get('cap_text') is not None and inside(c, cx, cy)), None)
    if host is None:
        host = next((c for c in C if c['type'] == 'button' and not c.get('dia') and inside(c, cx, cy)), None)
    if host is not None:
        if host['type'] == 'button' and host['id'].startswith('scfx.'):
            host['cap_text'] = (host.get('cap_text') + '\n' + txt) if host.get('cap_text') else txt
        elif host['type'] == 'button' and host['id'].startswith('fx.freq_'):
            host['cap_text'] = txt
        continue
    in_bar = any(b['x0'] <= cx <= b['x1'] and b['y0'] <= cy <= b['y1'] for b in bars)
    lab = None
    if not in_bar and txt not in NOT_LABEL:
        best = None
        for c in C:
            if c['type'] in ('led_meter', 'display', 'channel_fader', 'crossfader') or c.get('label'): continue
            hx, hy = half(c); gap = (c['y'] - hy) - cy
            if abs(cx - c['x']) < 1.2 and 0 < gap < 7.5 and (best is None or gap < best[0]): best = (gap, c)
        if best: lab = best[1]
    if lab is not None:
        lab['label'] = txt; lab['label_gap_mm'] = r2(best[0]); lab['legend_mm'] = ts(s['em'])
        if s['white']: lab['label_color'] = PANEL
        continue
    rect = [r2(s['x0']), r2(s['y0']), r2(s['x1']), r2(s['y1'])]
    pr(id=f'text.{len(P)}', kind='printed_text', rect=rect, text=txt, text_size=ts(s['em']), color=PANEL if s['white'] else LEG)
# white text on a dark box in the drawing = a light box with dark text on the panel (ISO, ISOLATOR): boxes
for c in C:
    if c['type'] == 'button' and c['id'].startswith('scfx.') and not c.get('cap_text'): c['cap_text'] = c['name'].split(' ')[3]
for p in P:
    if p['kind'] == 'printed_text' and p['text'] in ('ISO', 'ISOLATOR'):
        r = p['rect']; p['kind'] = 'printed_box'; p['rect'] = [r2(r[0] - 0.5), r2(r[1] + 0.1), r2(r[2] + 0.5), r2(r[3] - 0.1)]; p['color'] = '#d9dadd'; p['text_color'] = PANEL
        p['text_size'] = r2(p['text_size'] * 0.9)

# ------------------------------------------------------------------ prints from the drawing geometry: header bars, patches, windows, dots, ticks, lines
for b in bars:
    r = [r2(b['x0']), r2(b['y0']), r2(b['x1']), r2(b['y1'])]
    pr(id=f'bar.{len(P)}', kind='printed_fill', rect=r, color='#2c2d30', note='section header band (dotted grey in the render)')
    pr(id=f'bar_dots.{len(P)}', kind='printed_pattern', rect=r, color='#7d7f84', step_mm=0.75, dot_mm=0.34, c='photo', src=REN, note='dot texture as in the maker render')
for s in SH7:
    if hexcol(s['fill']) == '#e6e7e8' and s['types'] == 're' and (s['x1'] - s['x0']) > 30:
        r = [r2(s['x0']), r2(s['y0']), r2(s['x1']), r2(s['y1'])]
        pr(id=f'patch.{len(P)}', kind='printed_pattern', rect=r, color='#4b4c50', step_mm=0.75, dot_mm=0.3, note='dotted patch (Sound Color FX / COLOR); dot texture from the render')
for n, v in CH.items():
    pr(id=f'ch{n}.meter_window', kind='printed_fill', rect=[r2(v['met'] - 1.67), 60.56, r2(v['met'] + 1.67), 160.84], color='#060607', r=0.5)
for xm in (242.58, 257.94): pr(id=f'master.meter_window_{xm}', kind='printed_fill', rect=[r2(xm - 1.67), 60.56, r2(xm + 1.67), 160.84], color='#060607', r=0.5)
pr(id='fx.glass_fill', kind='printed_fill', rect=GLASS_R, color='#050506', r=1.0, c='photo', src=REN, note='black cover glass over the two display windows')
pr(id='fx.x_pad_frame', kind='printed_fill', rect=[r2(297.85 - 27.16), r2(149.98 - 16.07), r2(297.85 + 27.16), r2(149.98 + 16.07)], color='#0c0c0d', r=1.2)
plate = pr(id='mixer.fader_plate', kind='removable_plate', rect=[61.12, 242.58, 231.90, 390.59], color=PANEL, r=0.6, note='separate fader panel (service part); edge line only')

def is_excluded(x, y):
    if in_brand(x, y) or in_rect(XPAD_R, x, y) or in_rect(GLASS_R, x, y): return True
    return any(inside(c, x, y) for c in C if c['type'] not in ('channel_fader', 'crossfader', 'led_meter'))
nd = nl = nt = 0
for s in SH7:
    if hexcol(s['fill']) != '#221f1f' or s['color'] is not None: continue
    w, h = s['x1'] - s['x0'], s['y1'] - s['y0']; cx, cy = (s['x0'] + s['x1']) / 2, (s['y0'] + s['y1']) / 2
    if not (-0.5 < cx < 333.5 and -0.5 < cy < 397) or is_excluded(cx, cy): continue
    t = s['types']
    if max(w, h) < 1.6 and abs(w - h) < 0.3 and set(t) <= {'c'}:
        r = w / 2; pr(id=f'dot.{nd}', kind='printed_fill', rect=[r2(cx - r), r2(cy - r), r2(cx + r), r2(cy + r)], r=r2(r), color=LEG); nd += 1; continue
    if min(w, h) < 1.3 and max(w, h) >= 1.5 and len(t) <= 8:
        col = '#a9abaf' if max(w, h) > 60 else LEG
        pr(id=f'line.{nl}', kind='printed_line', rect=[r2(s['x0']), r2(s['y0']), r2(s['x1']), r2(s['y1'])], color=col); nl += 1; continue
    pts = np.array(s['pts'])
    if len(t) <= 8 and len(pts) >= 3:
        q = pts - pts.mean(0); u, sv, vt = np.linalg.svd(q, full_matrices=False)
        if sv[0] > 2.5 * sv[1] and (s['x1'] - s['x0']) * (s['y1'] - s['y0']) < 12:
            ax = vt[0]; proj = q @ ax; proj2 = q @ vt[1]; L = proj.max() - proj.min(); Wd = max(0.3, proj2.max() - proj2.min())
            mx, my = pts.mean(0) + ax * (proj.max() + proj.min()) / 2
            ang = math.degrees(math.atan2(ax[1], ax[0]))
            if Wd > 1.0: continue
            pr(id=f'tick.{nt}', kind='printed_line', rect=[r2(mx - L / 2), r2(my - Wd / 2), r2(mx + L / 2), r2(my + Wd / 2)], rot_deg=r2(ang), color=LEG); nt += 1

# COLOR arcs and the master level bracket (stroked arcs on the drawing)
for n, v in CH.items():
    pr(id=f'ch{n}.color_arc_l', kind='printed_arc', centre=[v['col'], 191.56], r=11.69, from_deg=122.3, to_deg=262.8, line_mm=0.87, color=LEG)
    pr(id=f'ch{n}.color_arc_r', kind='printed_arc', centre=[v['col'], 191.56], r=11.69, from_deg=-85.0, to_deg=56.0, line_mm=0.87, color=LEG)
pr(id='master.level_bracket', kind='printed_arc', centre=[250.24, 33.60], r=9.73, from_deg=-31.0, to_deg=30.0, line_mm=0.9, color=LEG)

# ------------------------------------------------------------------ lettering drawn as outlines on the drawing: our own text at the measured spots
def T(i, x, y, txt, size, col=LEG, align='center', w=None, c='drw', src=S7):
    w = w or max(2.0, len(txt) * size * 0.62)
    return pr(id=f'glyph.{i}', kind='printed_text', rect=[r2(x - w / 2), r2(y - size / 2), r2(x + w / 2), r2(y + size / 2)], text=txt, text_size=size, color=col, align=align, c=c, src=src)
INF = '-\u221e'
for i, (x, y) in enumerate(((11.2, 99.8), (35.7, 100.1), (22.25, 339.5), (242.4, 44.8), (242.2, 270.9))): T(f'inf{i}', x, y, INF, 2.4)
for i, (x, y, t) in enumerate(((22.55, 118.7, '-'), (37.5, 118.7, '+'), (22.55, 136.2, '-'), (37.5, 136.2, '+'))): T(f'sign{i}', x, y, t, 2.4)
for n, v in CH.items():
    dx = v['trim'] - 82.22
    T(f'trim_inf{n}', 74.5 + dx, 72.0, INF, 2.4); T(f'trim_plus{n}', 88.45 + dx, 72.05, '+', 2.2)
    for row, y in enumerate((103.75, 133.95, 164.55)):
        x0 = (77.1, 119.9, 163.2, 206.2)[n - 1]; xp = (87.2, 130.1, 173.4, 216.3)[n - 1]
        pr(id=f'ch{n}.eq_inf_box{row}', kind='printed_box', rect=[x0, r2(y - 1.35), r2(x0 + 5.5), r2(y + 1.35)], color='#d9dadd', text=INF, text_color=PANEL, text_size=2.0)
        T(f'eq_plus{n}{row}', xp + 1.0, y - 0.2, '+', 2.2)
    bx = (95.3, 138.1, 181.5, 224.4)[n - 1]
    for (y0, y1) in ((92.1, 118.2), (126.7, 153.4)): pr(id=f'ch{n}.eq_bracket_{y0}', kind='printed_line', rect=[r2(bx + 2.55), y0, r2(bx + 3.05), y1], color=LEG)
    pr(id=f'ch{n}.eq_bracket_top', kind='printed_line', rect=[bx, 92.1, r2(bx + 3.05), 92.55], color=LEG)
    pr(id=f'ch{n}.eq_bracket_bottom', kind='printed_line', rect=[bx, 152.95, r2(bx + 3.05), 153.4], color=LEG)
    T(f'num{n}', (96.95, 140.25, 182.9, 225.6)[n - 1], 41.0, str(n), 10.0, w=7.5)
    ix = (66.4, 109.5, 152.5, 195.5)[n - 1]
    pr(id=f'ch{n}.usb_icon', kind='printed_icon', rect=[ix, 19.5, r2(ix + 3.2), 21.3], color=LEG, r=0.3, note='computer symbol (outline only)')
    xa, xb = ((74.4, 86.4), (118.8, 130.4), (161.1, 173.1), (204.2, 216.2))[n - 1]
    pr(id=f'ch{n}.xf_bracket', kind='printed_line', rect=[xa, 329.75, r2(xb + 3.2), 330.15], color=LEG)
    pr(id=f'ch{n}.xf_bracket_l', kind='printed_line', rect=[xa, 329.0, r2(xa + 0.4), 330.15], color=LEG)
    pr(id=f'ch{n}.xf_bracket_r', kind='printed_line', rect=[r2(xb + 2.8), 329.0, r2(xb + 3.2), 330.15], color=LEG)
pr(id='usb.computer_icon', kind='printed_icon', rect=[28.7, 21.0, 33.7, 23.8], color=LEG, r=0.3)
for (x0, x1, xv) in ((18.8, 24.4, 18.8), (37.4, 43.2, 42.8)):
    pr(id=f'mic.level_bracket_{x0}', kind='printed_line', rect=[x0, 76.35, x1, 76.75], color=LEG); pr(id=f'mic.level_bracket_v{x0}', kind='printed_line', rect=[xv, 76.35, r2(xv + 0.4), 77.9], color=LEG)
for (y0, y1) in ((110.6, 117.0), (122.1, 128.4)): pr(id=f'mic.eq_bracket_{y0}', kind='printed_line', rect=[44.95, y0, 45.4, y1], color=LEG)
pr(id='mic.eq_bracket_top', kind='printed_line', rect=[42.4, 110.6, 45.4, 111.0], color=LEG); pr(id='mic.eq_bracket_bottom', kind='printed_line', rect=[42.4, 128.0, 45.4, 128.4], color=LEG)
T('off', 23.15, 141.0, 'OFF', 2.2); T('on', 30.8, 141.0, 'ON', 2.2); T('talkover', 43.0, 141.0, 'TALK OVER', 2.2)
pr(id='mic.switch_line', kind='printed_line', rect=[23.0, 143.75, 52.5, 144.1], color=LEG)
pr(id='mixer.centre_line', kind='printed_line', rect=[146.7, 342.5, 147.4, 345.4], color=LEG)
pr(id='mixer.xf_assign_line_l', kind='printed_line', rect=[73.9, 350.45, 124.1, 350.9], color=LEG); pr(id='mixer.xf_assign_tick_l', kind='printed_line', rect=[73.9, 348.8, 74.35, 350.9], color=LEG)
pr(id='mixer.xf_assign_line_r', kind='printed_line', rect=[169.2, 350.45, 219.4, 350.9], color=LEG); pr(id='mixer.xf_assign_tick_r', kind='printed_line', rect=[218.95, 348.8, 219.4, 350.9], color=LEG)
T('xf_lt', 103.85, 374.4, '\u2039', 4.2); T('xf_gt', 189.45, 374.4, '\u203a', 4.2)
T('power', 294.5, 6.25, 'POWER', 2.5); T('jack', 277.6, 21.35, '1/4" JACK', 1.9); T('usbtxt', 290.9, 21.5, 'USB', 1.9)
T('rtype', 285.35, 33.8, 'RETURN TYPE', 1.9); T('aux', 278.75, 36.4, 'AUX', 1.9); T('insert', 294.1, 36.5, 'INSERT', 1.9)
T('5v', 315.2, 42.9, '5V \u2393 2.1A', 1.6, col=DIM, c='photo', src=REN)
T('auto', 278.25, 185.2, 'AUTO', 2.0); T('tap', 279.0, 188.2, '/TAP', 2.0); T('quantize', 316.5, 185.2, 'QUANTIZE', 2.0); T('utility', 317.6, 188.2, '\u2014 UTILITY', 2.0, col=DIM)
pr(id='fx.quantize_icon', kind='printed_arc', centre=[307.8, 185.2], r=1.0, from_deg=0, to_deg=360, line_mm=0.35, color=LEG)
pr(id='fx.wake_up', kind='printed_box', rect=[311.0, 201.1, 323.4, 204.5], color='#c9cacd', text='WAKE UP', text_color=PANEL, text_size=1.7)
T('helix', 308.5, 253.9, 'HELIX', ts(3.33 * K7))
for b in BRAND: pr(kind='brand_mark', c='drw', **b)
# glyph strokes of outlined lettering can look like ticks or dots: drop imported shapes that fall inside our replacement text
G = [p['rect'] for p in P if p['id'].startswith('glyph.')]
def _ctr(p): r = p['rect']; return ((r[0] + r[2]) / 2, (r[1] + r[3]) / 2)
P[:] = [p for p in P if not (p['id'].split('.')[0] in ('dot', 'line', 'tick') and any(g[0] - 0.3 <= _ctr(p)[0] <= g[2] + 0.3 and g[1] - 0.3 <= _ctr(p)[1] <= g[3] + 0.3 for g in G))]
# the outlined '/' of '/TAP' imports as a short bar just left of our replacement text: drop it
_gt = next(p['rect'] for p in P if p['id'] == 'glyph.tap')
P[:] = [p for p in P if not (p['id'].startswith('line.') and _gt[0] - 2.0 <= p['rect'][0] and p['rect'][2] <= _gt[0] + 0.2 and _gt[1] - 0.5 <= p['rect'][1] and p['rect'][3] <= _gt[3] + 0.5)]
# screws: black pan heads with a cross (maker render); drawn by model/extra.js
SCREWS = [[6.9, 8.9], [103.5, 8.9], [226.5, 9.4], [326.0, 8.9], [6.7, 149.7], [147.1, 167.6], [6.7, 276.3], [326.4, 245.9], [326.4, 297.4],
          [67.1, 249.2], [226.2, 249.8], [147.0, 337.5], [67.0, 381.7], [226.2, 382.5], [7.3, 382.7], [55.3, 381.3], [237.8, 382.5], [326.6, 382.7]]
pr(id='panel.screws', kind='screw_heads', centres=SCREWS, dia=4.8, color='#0a0a0b', c='photo', src=REN, note='screw heads found on the maker top render (Hough circles + visual check); not on the drawing')
# fader-curve icons under CH FADER and CROSS FADER: filled outlines from the drawing, flattened to polygons; drawn by model/extra.js
def icon_polys(pno, X0, Y0, X1, box):
    K = 333.0 / (X1 - X0); out = []
    for p in doc[pno - 1].get_drawings():
        R = p['rect']; x0, y0, x1, y1 = [(R.x0 - X0) * K, (R.y0 - Y0) * K, (R.x1 - X0) * K, (R.y1 - Y0) * K]
        if not (box[0] <= x0 and x1 <= box[2] and box[1] <= y0 and y1 <= box[3]) or hexcol(p.get('fill')) != '#221f1f': continue
        subs, cur, last = [], [], None
        P_ = lambda q: (r2((q.x - X0) * K), r2((q.y - Y0) * K))
        for it in p['items']:
            if it[0] not in ('l', 'c'): continue
            a = P_(it[1])
            if last is None or abs(a[0] - last[0]) + abs(a[1] - last[1]) > 0.02:
                if len(cur) > 2: subs.append(cur)
                cur = [list(a)]
            if it[0] == 'l': b = P_(it[2]); cur.append(list(b)); last = b
            else:
                q0, q1, q2, q3 = [P_(q) for q in it[1:5]]
                for k in range(1, 9):
                    t = k / 8; u = 1 - t
                    cur.append([r2(u**3 * q0[i] + 3 * u * u * t * q1[i] + 3 * u * t * t * q2[i] + t**3 * q3[i]) for i in (0, 1)])
                last = q3
        if len(cur) > 2: subs.append(cur)
        if subs: out.append({'polygons': subs, 'bbox': [r2(x0), r2(y0), r2(x1), r2(y1)], 'even_odd': bool(p.get('even_odd'))})
    return out
for nm, box in (('ch_fader_curves', [236.0, 302.0, 264.0, 308.0]), ('cross_fader_curves', [236.0, 325.0, 264.0, 331.0])):
    for k, ic in enumerate(sorted(icon_polys(7, 61.226, 69.979, 442.575, box), key=lambda q: q['bbox'][0])):
        pr(id=f'icon.{nm}_{k + 1}', kind='printed_polygon', rect=ic['bbox'], polygons=ic['polygons'], even_odd=ic['even_odd'], color=LEG,
           note='curve icon outline from the drawing (filled path, Bezier flattened); the engine has no polygon print, drawn by model/extra.js')

# ------------------------------------------------------------------ rear panel (p.6), x_rear_view from the viewer's left, z = 87.5 - y(drawing)
RC = []
def rear(**c):
    c.setdefault('surface', 'rear'); c.setdefault('src', S6); c.setdefault('conf', {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.5, 'size': 0.5}})
    c['x'] = r2(W - c['x_rear_view']); c['z'] = r2(TOP_Z - c.pop('yd')); RC.append(c); return c
rear(id='rear.power', name='POWER switch', type='button', x_rear_view=29.56, yd=43.49, w=15.5, hgt=11.43, d=11.43, protrude=2.5, style='rubber', label='POWER', print_label=False,
     frame={'w': 23.19, 'hgt': 20.9}, manual_ref='rear 1', function='power on / off (push on / push off)')
rear(id='rear.ac_in', name='AC IN (IEC C14 inlet)', type='socket', x_rear_view=29.15, yd=67.98, w=26.77, hgt=19.52, style='iec', flange_w=28.63, manual_ref='rear 17', function='mains input')
for side, xr in (('r', 68.1), ('l', 86.9)):
    rear(id=f'rear.return_{side}', name=f'RETURN {side.upper()} (1/4 in TS)', type='socket', x_rear_view=xr, yd=35.0, dia=17.18, style='jack_6_35_hex', protrude=5.5, manual_ref='rear 2', function='return input from an external effector')
    rear(id=f'rear.send_{side}', name=f'SEND {side.upper()} (1/4 in TS)', type='socket', x_rear_view=xr, yd=67.9, dia=17.18, style='jack_6_35_hex', protrude=5.5, manual_ref='rear 16', function='send output to an external effector')
for i, xr in enumerate((77.6, 267.99)):
    rear(id=f'rear.signal_gnd_{i + 1}', name=f'SIGNAL GND terminal {i + 1}', type='terminal', x_rear_view=xr, yd=11.0, dia=12.0, style='ground_knurled', protrude=13.8,
         protrude_src=S7, manual_ref='rear 5', function='turntable ground wire')
for ch, xp in ((4, 116.98), (3, 156.95), (2, 196.9), (1, 236.85)):
    for kind, xr in (('phono', xp), ('line', r2(xp + 13.89))):
        for side, yd in (('l', 21.0), ('r', 35.07)):
            c = rear(id=f'rear.ch{ch}_{kind}_{side}', name=f'CH{ch} {kind.upper()} {side.upper()} (RCA)', type='socket', x_rear_view=xr, yd=yd, dia=10.93,
                     style='rca_white' if side == 'l' else 'rca_red', protrude=4.1, protrude_src=S7, manual_ref='rear 3' if kind == 'phono' else 'rear 4',
                     function=f'CH{ch} {"phono (MM)" if kind == "phono" else "line"} input {side.upper()}')
            if kind == 'phono': c['pin_plug'] = {'protrude': 17.5, 'dia': 9.0, 'color': '#18181a', 'c': 'drw', 'src': S7,
                                                 'note': 'short-circuit pin plug fitted at the factory (manual p.6 text); drawn on the top view to 17.5 mm behind the body; black caps on the real unit (bonedo_07)'}
for side, xr in (('r', 112.6), ('l', 138.56)):
    rear(id=f'rear.master1_{side}', name=f'MASTER 1 {side.upper()} (XLR, balanced)', type='socket', x_rear_view=xr, yd=61.9, dia=21.07, style='xlr_male', manual_ref='rear 15', function='main output')
for nm, xr, ref in (('master2', 165.1, 'rear 14'), ('rec_out', 179.1, 'rear 13')):
    for side, yd in (('l', 53.94), ('r', 68.02)):
        rear(id=f'rear.{nm}_{side}', name=f'{nm.replace("_", " ").upper()} {side.upper()} (RCA)', type='socket', x_rear_view=xr, yd=yd, dia=10.93, style='rca_white' if side == 'l' else 'rca_red',
             protrude=4.1, manual_ref=ref, function=('unbalanced master output' if nm == 'master2' else 'recording output'))
for side, xr in (('r', 198.85), ('l', 217.78)):
    rear(id=f'rear.booth_{side}', name=f'BOOTH {side.upper()} (1/4 in TRS, balanced)', type='socket', x_rear_view=xr, yd=67.8, dia=17.18, style='jack_6_35_hex', protrude=5.5, manual_ref='rear 12', function='booth monitor output')
rear(id='rear.link', name='LINK (LAN, 100Base-TX)', type='socket', x_rear_view=249.3, yd=67.5, w=19.74, hgt=14.06, style='rj45', manual_ref='rear 11', function='PRO DJ LINK')
rear(id='rear.mic2', name='MIC2 (1/4 in TRS)', type='socket', x_rear_view=272.02, yd=35.17, dia=17.18, style='jack_6_35_hex', protrude=5.5, manual_ref='rear 6', function='microphone 2')
rear(id='rear.mic1', name='MIC1 (XLR / 1/4 in TRS combo)', type='socket', x_rear_view=304.4, yd=26.5, dia=23.4, style='combo', manual_ref='rear 7', function='microphone 1')
rear(id='rear.digital_master_out', name='DIGITAL MASTER OUT (coaxial RCA)', type='socket', x_rear_view=269.15, yd=67.92, dia=10.93, style='rca', insulator_color='#d9782c', insulator_color_c='photo', insulator_color_src=REAR_REN, protrude=4.1,
     manual_ref='rear 10', function='S/PDIF master output', colour_note='orange ring on the maker rear render; the engine has no orange RCA, yellow used')
for ch, xr, yd in ((2, 294.4, 54.0), (1, 308.39, 54.0), (4, 294.35, 67.94), (3, 308.35, 67.94)):
    rear(id=f'rear.digital_in_ch{ch}', name=f'DIGITAL IN CH{ch} (coaxial RCA)', type='socket', x_rear_view=xr, yd=yd, dia=10.93, style='rca', insulator_color='#d9782c', insulator_color_c='photo', insulator_color_src=REAR_REN, protrude=4.1,
         manual_ref='rear 9', function=f'coaxial digital input for CH{ch}')
rear(id='rear.kensington', name='Kensington security slot', type='socket', x_rear_view=325.5, yd=52.0, w=3.0, hgt=7.0, style='kensington', manual_ref='rear 8',
     function='security cable', conf={'pos': 'photo', 'size': 'est', 'tol_mm': {'pos': 2.0, 'size': 1.0}}, src=REAR_REN)
# rear prints: connector group frames and their header boxes, placed round the measured connectors (positions est, look from the maker rear render)
RP = []
# RCA barrels are gold plated on this unit (maker rear render, real rear photos): the engine draws nickel; model/extra.js recolours
for c in RC:
    if c.get('style', '').startswith('rca'): c.update(ring_color='#c9a23a', ring_color_c='photo', ring_color_src=REAR_REN)
def rframe(nm, u0, u1, z0, z1, title):
    RP.append({'id': f'rear.frame_{nm}', 'kind': 'printed_frame', 'rect_xz_rear_view': [u0, z0, u1, z1], 'color': '#c9cacd', 'r': 1.2, 'c': 'est', 'src': REAR_REN})
    RP.append({'id': f'rear.head_{nm}', 'kind': 'printed_box', 'rect_xz_rear_view': [u0, z1 - 3.8, u1, z1], 'color': '#c9cacd', 'text': title, 'text_color': '#101011', 'c': 'est', 'src': REAR_REN})
for ch, xp in ((4, 116.98), (3, 156.95), (2, 196.9), (1, 236.85)): rframe(f'ch{ch}', r2(xp - 9.2), r2(xp + 23.1), 44.5, 81.0, f'CH{ch}')
rframe('return', 58.0, 97.0, 41.0, 69.0, 'RETURN'); rframe('send', 58.0, 97.0, 8.0, 39.0, 'SEND'); rframe('master1', 100.5, 151.0, 8.0, 43.2, 'MASTER 1')
rframe('master2', 157.5, 172.4, 8.0, 43.2, 'MASTER 2'); rframe('rec_out', 172.6, 187.0, 8.0, 43.2, 'REC OUT'); rframe('booth', 189.0, 228.0, 8.0, 43.2, 'BOOTH')
rframe('link', 238.0, 260.5, 8.0, 43.2, 'LINK'); rframe('digital', 262.5, 316.0, 8.0, 43.2, 'DIGITAL'); rframe('mic2', 262.8, 281.0, 44.0, 67.0, 'MIC 2'); rframe('mic1', 288.5, 320.5, 44.5, 81.0, 'MIC 1')
RP.append({'id': 'rear.brand', 'kind': 'brand_mark', 'rect_xz_rear_view': [18.0, 68.0, 66.0, 78.0], 'note': 'maker logo on the rear face: not drawn', 'c': 'photo', 'src': REAR_REN})

# ------------------------------------------------------------------ assemble
def V(v, c, src, note=None, **k):
    o = {'v': v, 'c': c, 'src': src}
    if note: o['note'] = note
    o.update(k); return o
dossier = {
 'schema_version': '1.1', 'id': 'djm-900nxs2', 'generated': datetime.date.today().isoformat(),
 'identity': {
   'brand': 'Pioneer DJ', 'model': 'DJM-900NXS2', 'maker': 'Pioneer DJ Corporation (now AlphaTheta Corporation), Japan', 'category': '4-channel club DJ mixer',
   'decks': 0, 'mixer_channels': 4, 'mic_channels': 2,
   'year_released': V(2016, 'pub', NEWS, 'announced 12 January 2016'), 'status': V('discontinued', '3p', 'raw/pages/digitaldjtips_review.txt'), 'item_no': None,
   'naming': 'Show as "in the style of a 4-channel club mixer"; never as the maker\'s or as affiliated.',
   'sibling': 'DJM-900NXS (2012 predecessor, 331 x 409 mm per the maker flight-case FAQ); DJM-A9 (later flagship, comparison image in raw/photos-official)',
   'variants': [
     {'name': 'DJM-900NXS2-W', 'note': 'white version: white top panel and white fader panel (maker white renders saved); same layout and size (Gear4music lists the white unit at the same 333 x 107.9 x 414.2 mm, 8 kg). The white part numbers came only from parts-dealer pages that were removed 2026-12-18 (fetched past a block).',
      'c': '3p', 'src': 'raw/pages/retailer_gear4music_white.txt', 'also': ['raw/photos-official/pioneerdj-wayback_djm-900nxs2-w-main.png']},
     {'name': 'DJM-TOUR1', 'note': 'listed as a variant in the roadmap. Saved sources only show that it exists: the maker lists DJM-TOUR1 next to the DJM-900NXS2 among the mixers PRO DJ LINK Bridge supports, and DJ TechTools saw a DJM-Tour1 prototype at NAMM. Its panel, size and differences are not in the saved sources: unknown. (Parts-dealer and Equipboard pages that linked it to NXS2 parts were removed 2026-12-18 as fetched past a block.)',
      'c': 'pub', 'src': 'raw/pages/alphatheta_support_djm-900nxs2-pro-dj-link-bridge-for-mac.txt', 'also': ['raw/pages/djtechtools_namm-hands-on-review.txt']}]},
 'coordinate_system': {
   'units': 'mm',
   'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ. The flat top plate runs to y 390.0; 390.0..396.85 is the rounded front edge.',
   'front': 'x as on top, z up from the desk', 'rear': 'x in the unit frame; x_rear_view from the viewer\'s left when looking at the back; z up from the desk',
   'left_panel': 'y as on top, z up from the desk', 'right_panel': 'y as on top, z up from the desk',
   'heights': 'h is height above the top face; the top face is 87.5 mm above the desk (rear drawing incl. feet)'},
 'confidence_tags': {
   'pub': 'stated by the maker', '3p': 'stated by a third party (in the saved page text)',
   'drw': 'measured on the maker\'s vector drawings in operating instructions DRI1300A (p.7 top view scaled to the published 333 mm width, k = 0.873213 mm per pt; p.6 rear view scaled the same way, 0.73422 mm per pt)',
   'photo': 'measured on the maker top render (2208 x 2724, 6.6246 px per mm) or a photo', 'est': 'estimate', 'mem': 'model memory, not checked'},
}
dossier['body'] = {
 'published': {
   'width_mm': V(333.0, 'pub', QS), 'height_mm': V(107.9, 'pub', QS), 'depth_mm': V(414.2, 'pub', QS, '"Max. dimensions"'), 'weight_kg': V(8.0, 'pub', QS, '17.6 lb'),
   'conflicts': [
     'Depth: 414.2 mm (maker spec, quick start p.14, 2016 news page, 2019 spec page) vs 418 mm (maker support FAQ on flight cases: "333 mm in width, 418mm in depth"; raw/pages/alphatheta_support_can-i-use-the-djm-900nxs-s-flight-case-with-this-unit.txt). The drawing gives 414.45 mm including the PHONO pin plugs (396.85 body + 17.6).',
     'Size order: Digital DJ Tips "414 x 108 x 333mm"; Product London "414 mm wide, 108 mm high, and 333 mm deep" (width and depth swapped).',
     'Power: 60 W (maker) vs 42 W (Gear4music US / NL / white pages).',
     'Price: $2299 / \u00a32069 / \u20ac2399 (Digital DJ Tips, at launch); no maker price saved.']},
 'measured': {
   'top_face_width_mm': V(333.0, 'drw', S7, 'drawing scaled so the body outline equals the published width (k = 0.873213 mm per pt)'),
   'top_face_depth_mm': V(390.0, 'drw', S7, 'flat top plate; the outline including the rounded front edge is 396.85 mm'),
   'body_depth_mm': V(396.85, 'drw', S7),
   'overall_depth_mm': V(414.45, 'drw', S7, 'to the end of the PHONO short-circuit pin plugs (17.6 mm behind the body)'),
   'top_face_above_desk_mm': V(TOP_Z, 'drw', S6, 'rear view: top edge to the bottom of the feet'),
   'feet_height_mm': V(2.5, 'drw', S6),
   'tallest_part_above_desk_mm': V(107.9, 'pub', QS, 'published height; 20.4 mm above the top face'),
   'scale_checks': [
     'Width: drawing scaled by the published 333 mm (381.349 pt).',
     'Depth: body 396.85 + pin plugs 17.6 = 414.45 mm vs published 414.2 (+0.06 %).',
     'Maker top render (6.6246 px per mm from the width): body depth 396.5 mm vs drawing 396.85 (-0.09 %).',
     'Channel fader scale 10..0 spans 44.2 mm; bonedo says 45 mm channel faders (-1.8 %, scale vs travel).',
     'Crossfader scale lines span 45.05 mm; slot 53.02 mm.',
     'Height: rear view (same scale method, 333 mm over 453.54 pt) gives 87.5 mm from the foot bottom to the top face; published 107.9 leaves 20.4 mm for the tallest knob.']},
 'silhouette_top': {'shape': 'rectangle with a rounded front edge band (390..396.85)', 'corner_radius_mm': V(1.0, 'est', None)},
 'front_fascia': {'note': 'flat black front face (front panel DNK6509) with the maker logo; no controls or sockets on the front', 'c': 'photo', 'src': G4M},
 'feet': {'count': 4, 'shape': 'rubber foot (REC-434), drawn as an 18.5 mm wide block on the rear view', 'size_mm': V([18.5, 18.5], 'drw', S6, 'width from the rear view; depth est'),
          'height_mm': V(2.5, 'drw', S6), 'centres_mm': [{'x': 35.65, 'y': 30.0}, {'x': 297.68, 'y': 30.0}, {'x': 35.65, 'y': 366.0}, {'x': 297.68, 'y': 366.0}],
          'centres_note': 'x from the rear view (drw); y est (no underside photo or dimensioned bottom view; the exploded view p.5 is not to scale)', 'part': V('Foot (Rubber) REC-434', '3p', PARTS)},
 'underside': {'source': PARTS + '#page=5', 'parts': ['chassis DNA1457', 'Foot (Rubber) REC-434 x 4', 'rear panel DNC2119'], 'note': 'no underside photo in this folder (the one used-unit photo was removed with the Reverb files)'},
 'modules': [], 'seams': [],
 'engine': {'body_color': '#121213', 'face_color': '#121213', 'top_color': PANEL, 'legend_color': LEG, 'legend_dim_color': DIM,
            'profile_yz': [[0, 2.5], [0, 87.5], [390.0, 87.5], [393.6, 86.7], [395.9, 84.8], [396.85, 81.6], [396.85, 4.0], [395.5, 2.5]],
            'edge_round_mm': 0, 'top_roughness': 0.62, 'top_metalness': 0.1, 'body_roughness': 0.6, 'body_metalness': 0.15,
            'note': 'front edge: the top view shows a 6.85 mm band in front of the top plate; drawn as a rounded edge (shape est). model/extra.js adds screws, slide levers, indicator text, the X-PAD face, knob skirts and pin plugs.'}}
dossier['materials'] = [
 {'part': 'top panel', 'material': V('black painted metal plate, satin', 'photo', REN), 'finish': 'satin black', 'color': PANEL, 'color_src': G4M},
 {'part': 'chassis, side panels, front panel', 'material': V('black metal (chassis DNA1457, side panels DNF1956 / DNF1957, front panel DNK6509)', '3p', PARTS), 'finish': 'matte black', 'color': '#121213', 'color_src': G4M},
 {'part': 'knobs', 'material': V('black ribbed plastic with a white pointer; grey TRIM and MIC level knobs; silver skirt ring on the channel EQ knobs; knurled chrome COLOR knobs', 'photo', REN), 'finish': 'black', 'color': '#1a1a1c'},
 {'part': 'fader caps', 'material': V('black caps with a chrome centre stripe', 'photo', REN), 'finish': 'black', 'color': '#1d1d1f'},
 {'part': 'CUE keys', 'material': V('translucent keys lit orange', 'photo', REN), 'finish': 'lit', 'color': '#ff6a1f'},
 {'part': 'rear panel', 'material': V('black panel with light grey printed group frames; gold-plated RCA jacks', 'photo', REAR_REN), 'finish': 'matte black', 'color': '#121213',
  'gold_rca': V('Gold-plated RCAs', 'pub', NEWS)}]
dossier['specs'] = {
 'release': V('2016-01-12 (announced)', 'pub', NEWS), 'price_usd': V(2299, '3p', 'raw/pages/digitaldjtips_review.txt', 'launch price; also \u00a32069 / \u20ac2399'),
 'channels': 4, 'mic_channels': 2, 'category': 'four-channel club mixer with built-in effects and two USB sound cards',
 'audio': {'sampling_rate': V('96 kHz', 'pub', QS), 'master_da': V('32 bit', 'pub', QS), 'other_converters': V('24 bit', 'pub', QS), 'mixing_processor': V('64-bit', 'pub', NEWS),
           'frequency_response': V('20 Hz - 40 kHz (LINE)', 'pub', QS), 'sn_ratio_db': V({'PHONO': 88, 'LINE': 105, 'MIC': 79}, 'pub', QS), 'thd': V('0.005 % (LINE - MASTER1)', 'pub', QS),
           'crosstalk_db': V(82, 'pub', QS),
           'channel_eq': V({'HI': '-26 to +6 dB (30 kHz)', 'MID': '-26 to +6 dB (1 kHz)', 'LOW': '-26 to +6 dB (20 Hz)'}, 'pub', QS),
           'mic_eq': V({'HI': '-12 to +12 dB (10 kHz)', 'LOW': '-12 to +12 dB (100 Hz)'}, 'pub', QS)},
 'power': {'requirements': V('AC 110-240 V, 50/60 Hz', 'pub', QS), 'consumption_w': V(60, 'pub', QS, 'standby 0.4 W; Gear4music lists 42 W')},
 'effects': {'sound_color_fx': V(['SPACE', 'DUB ECHO', 'SWEEP', 'NOISE', 'CRUSH', 'FILTER'], 'pub', SPEC19),
             'beat_fx': V(['DELAY', 'ECHO', 'PING PONG', 'SPIRAL', 'REVERB', 'TRANS', 'FILTER', 'FLANGER', 'PHASER', 'PITCH', 'SLIP ROLL', 'ROLL', 'VINYL BRAKE', 'HELIX'], 'pub', S7),
             'send_return': V('independent send / return, 1/4 in jacks or USB-A (iOS)', 'pub', NEWS)},
 'faders': {'channel_fader_travel_mm': V(45, '3p', BONEDO), 'crossfader': V('Magvel (magnetic) crossfader', 'pub', NEWS), 'curves': V('3 channel-fader curves, 3 crossfader curves', 'pub', NEWS)},
 'software': [V('rekordbox (DVS)', 'pub', NEWS), V('Serato DJ Pro (DVS)', '3p', 'raw/pages/serato_hardware_djm-900nxs2.txt'), V('TRAKTOR', 'pub', 'raw/pages/alphatheta_support_djm-900nxs2-traktor.txt')],
 'box_contents': V(['unit', 'power cord', 'USB cable', 'operating instructions'], 'pub', SPEC19)}
dossier['io'] = [{'panel': 'rear', 'id': c['id'], 'type': c['style'], 'role': c['name'], 'count': 1} for c in RC] + \
                [{'panel': 'top', 'id': c['id'], 'type': c['style'], 'role': c['name'], 'count': 1} for c in C if c['type'] == 'socket']
dossier['top_panel'] = {'size_mm': [W, D_TOP], 'print_source': 'legends, frames, dots and lines are our own text and shapes placed from the drawing (positions and sizes) and the render (colours); brand marks left blank',
                        'controls': C, 'panels_and_prints': P, 'wells': [
                            {'id': 'usb.well_a', 'rect': [8.2, 26.03, 24.77, 47.79], 'r': 1.5, 'c': 'drw', 'src': S7}, {'id': 'usb.well_b', 'rect': [37.23, 26.03, 53.8, 47.79], 'r': 1.5, 'c': 'drw', 'src': S7},
                            {'id': 'sr.well', 'rect': [305.2, 19.9, 325.2, 39.0], 'r': 1.5, 'c': 'photo', 'src': REN}]}
dossier['left_panel'] = {'size_mm': [396.85, TOP_Z], 'controls': [], 'prints': [], 'note': 'plain black side panel (DNF1956) with two screws near the front (photo g4m_secondhand_1135196)'}
dossier['right_panel'] = {'size_mm': [396.85, TOP_Z], 'controls': [], 'prints': [], 'note': 'plain black side panel (DNF1957)'}
dossier['front_panel'] = {'size_mm': [W, 81.6], 'controls': [], 'prints': [{'id': 'front.logo', 'kind': 'brand_mark', 'rect_xz': [105.0, 22.0, 230.0, 52.0], 'note': 'large maker logo on the front face: not drawn', 'c': 'est', 'src': G4M}],
                          'note': 'no controls or sockets on the front: the PHONES jacks are on the top face (drawing p.7)'}
dossier['rear_panel'] = {'size_mm': [W, TOP_Z], 'controls': RC, 'prints': RP, 'note': 'rear drawing p.6 (vector); group frames placed round the connectors (est) to match the maker rear render'}
dossier['internals'] = {
 'known': ['Exterior section: AINB DWX3713, USBB DWX3711, USBC DWX3712, TRM1-4 DWX3715-DWX3718, USBP DWX3734, HPJM DWX3739, MTRM DWX3729, HPJK DWX3731, side panels DNF1956 / DNF1957, front panel DNK6509.',
           'Bottom section: MAIN Assy DWX3710, SEND DWX3714, REGB DWX3721, ACSW DWX3722, HPPW DWX3728, switching power supply DWR1549, AC inlet DKP3978, chassis DNA1457, Foot (Rubber) REC-434, rear panel DNC2119, earth terminal DKE1019 (x2), power knob DAC2306.',
           'Control panel: CDCB DWX3733, CROSS FADER Assy DXA2257, Matrix OEL MXS4057 (Beat FX display), PNLA DWX3719, PNLB DWX3720, GRDM DWX3862, Level Meter Assy DXB1882, FAD1-4 DWX3723-DWX3726, slider knobs DAC2684 / DAC2685, CUE button DAC2882, control panel DNB1243, knobs DAA1220 / 1309 / 1265 / 1305 / 1307 / 1180 / 1198 / 1205.',
           'Full service manual RRV4643 (71 pp) exists but its download is behind a form: not obtained.'],
 'sources': [PARTS, 'raw/internals/render_IP_p3.png', 'raw/internals/render_IP_p5.png'], 'c': '3p'}
dossier['models_3d'] = {'exact': None, 'nearest': [
   {'name': 'Pioneer DJ Mixer (DJM-900NXS2 with two CDJ-2000NXS2), about 596k faces', 'url': None, 'licence': 'not downloadable', 'use': 'recorded only; never imported, converted or traced'},
   {'name': 'Pioneer CDJ DJM booth set (Sketchfab, Standard licence, paid)', 'url': None, 'licence': 'paid', 'use': 'recorded only'}],
 'searched': 'see raw/sources.json and raw/NOT-FOUND.md', 'technique_refs': 'see /mnt/project-files/gear-builder/refs3d/TECHNIQUES.md'}
src = json.load(open(DEV + '/raw/sources.json'))
dossier['reference_files'] = [{'file': 'raw/' + e['file'], **{k: e.get(k) for k in ('url', 'page_url', 'kind', 'view', 'source_type', 'owner', 'pixels', 'notes')}}
                              for e in src if e.get('file') and os.path.exists(DEV + '/raw/' + e['file'])]
dossier['reference_links'] = [{k: e.get(k) for k in ('url', 'page_url', 'kind', 'owner', 'notes')} for e in src if not (e.get('file') and os.path.exists(DEV + '/raw/' + e['file']))]
dossier['gaps'] = [
 'No underside photo in this folder: foot y positions are estimates (+-15 mm); foot x and height come from the rear view.',
 'No side view anywhere: the rounded front edge (390..396.85 from above) is drawn as a curve of estimated shape; side panel screws not placed.',
 'Knob, fader-cap and key heights are estimates; only the tallest part is pinned by the published height (20.4 mm above the top face) and the input selectors by a near-level rear photo (about 16 mm).',
 'Fader-curve icons (CH FADER, CROSS FADER) and a few small symbols (USB trident, talk-over symbol) are not drawn.',
 'Rear printed group frames are placed round the measured connectors to match the maker rear render (est); their exact print positions were not measured.',
 'Screw heads come from the maker top render, not the drawing (+-0.5 mm).',
 'DJM-TOUR1 differences are unknown from the saved sources.']
os.makedirs(DEV, exist_ok=True)
json.dump(dossier, open(DEV + '/dossier.json', 'w'), indent=1, ensure_ascii=False)
print('controls', len(C), 'prints', len(P), 'rear', len(RC), 'dots', sum(p['id'].startswith('dot.') for p in P), 'lines', sum(p['id'].startswith('line.') for p in P), 'ticks', sum(p['id'].startswith('tick.') for p in P))
