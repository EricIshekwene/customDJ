"""Build the Reloop Mixtour Pro dossier.json from values measured on the maker's top render (246959_Reloop_TP.jpg),
the maker's side, front and rear renders, the manual and the real review photos.

usage: python3 -I build_dossier.py <raw/sources.json> <out dir>

Measuring source: the maker top render TP (1800 x 1800 px), found to be a near-orthographic straight-down view
(knob tops sit over their dot-ring centres). Body edges found to sub-pixel with tools/edges_tp.py:
x 557.97 .. 1228.64 px, y 103.09 .. 1708.31 px. Scaled so the width is the published 129.0 mm: 5.1990 px/mm.
The depth then measures 308.8 mm (published 310 mm, 0.4 % short). Positions read with tools/measure_tp.py,
tools/arcs_tp.py, tools/captops_tp.py and tools/zoom_tp.py (results in work/tp_measure.json).
The manual's page 3 top view is an embedded raster (449 px), not vectors, so it was only used for designations.
"""
import json, sys, datetime

TP = 'raw/photos-official/246959_Reloop_TP.jpg'
AB2 = 'raw/photos-official/246959_Reloop_AB2.jpg'   # left end, straight on
FR = 'raw/photos-official/246959_Reloop_FR.jpg'     # front face, straight on
BA = 'raw/photos-official/246959_Reloop_BA.jpg'     # rear face, straight on
AB3 = 'raw/photos-official/246959_Reloop_AB3.jpg'   # close-up of FX and transport
MAN = 'raw/manuals/Reloop_MixtourPro_IM.pdf'
MAN3 = MAN + '#page=3'
MAN4 = MAN + '#page=4'
PAGE = 'raw/pages/reloop-product-page.txt'
BON = 'raw/pages/bonedo.txt'
REAL_REAR = 'raw/photos-other/bonedo_06_Reloop_Mixtour_Pro_Test.jpg'
REAL_FRONT = 'raw/photos-other/bonedo_05_Reloop_Mixtour_Pro_Test.jpg'
W, D = 129.0, 308.8
TOPZ = 32.2
CX = 64.53            # measured centre line of the layout
MIR = 2 * CX          # mirror: x' = MIR - x
TDX = 66.85           # the right transport block is the left one moved right, not mirrored
PX_MM = 5.1990


def V(v, c, src=None, note=None):
    d = {'v': v, 'c': c, 'src': src}
    if note: d['note'] = note
    return d


def conf(pos='photo', size='photo', h='photo', tp=0.4, ts=0.5, th=1.5):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}


r2 = lambda v: round(v, 2)
controls = []


def add(**c):
    c.setdefault('surface', 'top'); c.setdefault('conf', conf()); c.setdefault('src', TP)
    controls.append(c); return c


# ---------------- channel strips (left = channels 1/3, right = channels 2/4) ----------------
CH = {'left': {'n': '1/3', 'gain': (25.98, 29.75), 'high': (20.48, 51.30), 'mid': (20.49, 76.85), 'low': (20.49, 102.38), 'filter': (20.43, 128.22),
               'neural': (12.70, 37.90), 'filter_led': (8.66, 116.64), 'vu': 35.11, 'load': (42.35, 43.5), 'deck_led': (51.94, 53.16), 'mode': (42.26, 61.83)},
      'right': {'n': '2/4', 'gain': (103.07, 29.77), 'high': (108.58, 51.29), 'mid': (108.58, 76.85), 'low': (108.59, 102.39), 'filter': (108.55, 128.19),
                'neural': (116.40, 37.90), 'filter_led': (119.94, 116.64), 'vu': 94.16, 'load': (86.71, 43.5), 'deck_led': (77.23, 53.16), 'mode': (86.76, 61.84)}}
for side, s in CH.items():
    sec = f'channel_{side}'; n = s['n']
    add(id=f'{sec}.gain', section=sec, type='knob', name=f'Channel gain, channels {n}', manual_ref='2', x=s['gain'][0], y=s['gain'][1],
        dia=11.5, h=10.8, shape='round', style='knob_pointer', label='GAIN', label_gap_mm=4.8, legend_mm=1.9,
        scale={'dots': 15, 'gap_mm': 2.11, 'span_deg_photo': 300}, function='channel gain (trim)',
        conf=conf(size='photo', h='photo', ts=0.8, th=1.5), notes='silhouette about 12 mm; ribbed black cap with a white pointer line; 15 white dots on a 7.86 mm radius')
    add(id=f'{sec}.neural_mix', section=sec, type='button', name=f'Neural Mix EQ button, channels {n}', manual_ref='10', x=s['neural'][0], y=s['neural'][1],
        dia=6.5, hole_dia=7.3, h=2.0, shape='round', style='round_icon', light='#ffb000', cap_text='N',
        function='switch the EQ between the 3-band EQ and the Neural Mix (vocals, harmonic, drums) EQ', conf=conf(h='est', th=1.0),
        notes='amber ring and amber N on black when lit (maker render)')
    for band, sub, gap in (('high', 'HIGH // VOCALS', 1.2), ('mid', 'MID // HARMONIC', 1.5), ('low', 'LOW // DRUMS', 1.8)):
        add(id=f'{sec}.eq_{band}', section=sec, type='knob', name=f'EQ {band} / Neural Mix {sub.split("// ")[1].lower()}, channels {n}', manual_ref='9',
            x=s[band][0], y=s[band][1], dia=16.0, h=17.0, shape='round', style='knob_pointer', sublabel=sub, sublabel_gap_mm=gap, legend_mm=1.9,
            scale={'dots': 13, 'gap_mm': 1.52, 'span_deg_photo': 300}, function=f'{band} EQ band, or the Neural Mix {sub.split("// ")[1].lower()} stem when N is on',
            conf=conf(size='photo', h='photo', ts=0.8, th=1.5), notes='largest knobs on the unit; silhouette about 16.5 mm; 13 white dots on a 9.52 mm radius')
    add(id=f'{sec}.filter', section=sec, type='knob', name=f'Filter (bipolar LPF/HPF), channels {n}', manual_ref='11', x=s['filter'][0], y=s['filter'][1],
        dia=15.5, skirt_dia=18.6, h=14.3, shape='round', style='knob_pointer_skirt electroplated', light='#2f9bff', label=None, sublabel='FILTER', sublabel_gap_mm=2.6,
        legend_mm=2.1, side_label=None, function='bipolar filter: anticlockwise low-pass, clockwise high-pass, off at 12 o\'clock',
        finish='electroplated (maker): chrome ribbed body on a flared skirt, black top, blue pointer line', conf=conf(size='photo', h='photo', ts=1.0, th=1.5),
        notes='sits inside a printed white arc (r 11.88 mm, gap at 12 o\'clock) with five level bars on each side')
    add(id=f'{sec}.filter_led', section=sec, type='led_meter', name=f'Filter on/off LED, channels {n}', manual_ref='11a', x=s['filter_led'][0], y=s['filter_led'][1],
        leds={'count': 1, 'pitch': 2.0, 'dia': 2.0, 'colors': ['#3aa0ff'], 'lit': 1}, h=0.4, style='single_led', light='#3aa0ff',
        function='lights when the filter is turned away from the centre', conf=conf(h='est', th=0.5))
    add(id=f'{sec}.vu', section=sec, type='led_meter', name=f'Channel level meter, channels {n}', manual_ref='8', x=s['vu'], y=94.19,
        leds={'count': 6, 'pitch': 7.02, 'y0': 76.64, 'w': 2.12, 'd': 5.1, 'shape': 'rect', 'colors': ['#ff3030', '#22e05a', '#22e05a', '#22e05a', '#22e05a', '#22e05a'], 'lit': 6},
        h=0.4, orientation='vertical', style='led_meter_rect', function='6-segment channel level meter (red clip at the rear end)', conf=conf(h='est', th=0.5),
        notes='all six segments lit in the maker render')
    add(id=f'{sec}.load', section=sec, type='button', name=f'Track load, channels {n}', manual_ref='4', x=s['load'][0], y=s['load'][1], w=13.4, d=7.8, h=2.5,
        hole={'w': 14.2, 'd': 8.6}, face={'w': 12.5, 'd': 7.1}, corner_r=1.0, shape='rounded_rect', style='framed', light='#c9cbcf', cap_text='LOAD',
        function='load the selected track to the deck', shift_fn='move through the library sections (left / right)', mode_fn='hold MODE: switch to deck 3 / 4',
        conf=conf(h='est', th=1.0))
    add(id=f'{sec}.deck_led', section=sec, type='led_meter', name=f'Deck 3/4 indicator LED, channels {n}', manual_ref=None, x=s['deck_led'][0], y=s['deck_led'][1],
        leds={'count': 1, 'pitch': 2.0, 'dia': 1.9, 'colors': ['#ff3838'], 'lit': 1}, h=0.4, style='single_led', light='#ff3838',
        function='lit when the channel controls deck 3 (left) or deck 4 (right)', conf=conf(h='est', th=0.5))
    add(id=f'{sec}.mode', section=sec, type='button', name=f'Mode, channels {n}', manual_ref='6', x=s['mode'][0], y=s['mode'][1], dia=6.8, hole_dia=7.4, h=1.8,
        shape='round', style='rubber chrome_ring', light=None, cap_mark='mode icon (square with diagonal); not in the engine icon set, cap left plain', label='MODE', label_gap_mm=2.2, legend_mm=1.9,
        function='hold + pad: choose the performance mode; hold + LOAD: decks 3/4; hold + FX parameter: choose the effect', conf=conf(h='est', th=1.0),
        notes='dark round key in a chrome ring (rim radius 3.11 mm)')
add(id='mixer.main', section='mixer', type='knob', name='Master (main) volume', manual_ref='1', x=64.54, y=18.55, dia=11.5, h=10.8, shape='round', style='knob_pointer',
    sublabel='MAIN', legend_mm=2.0, scale={'dots': 15, 'gap_mm': 2.14, 'span_deg_photo': 300}, function='master output level', conf=conf(ts=0.8))
add(id='mixer.browse', section='mixer', type='encoder', name='Browse encoder (push)', manual_ref='3', x=64.53, y=39.6, dia=15.0, h=12.5, shape='round',
    style='encoder_large', light=None, function='turn: scroll the library; push: confirm', shift_fn='push: back one step', mode_fn='turn: seek through the playing track',
    finish='aluminium (maker), black anodised look with a turned top in the render', conf=conf(tp=0.8, size='photo', h='est', ts=0.8, th=2.5),
    notes='ring of print around it: BROWSE above, BACK (white box) lower left, SEEK lower right; print-ring centre about (64.53, 40.3)')
add(id='mixer.split', section='mixer', type='button', name='Split (4 pads per deck)', manual_ref='5', x=64.53, y=62.7, w=12.4, d=7.2, h=2.5, hole={'w': 13.4, 'd': 8.2},
    corner_r=1.0, shape='rounded_rect', style='framed', light='#e8e8ea', cap_text='SPLIT', function='split the 8 pads: 4 for the left deck, 4 for the right',
    conf=conf(h='est', th=1.0), notes='silver bezel round the key in the render')

# ---------------- performance pads ----------------
PADS = [('HOT CUE', '#ff5a55'), ('AUTO LOOP', '#18e84a'), ('BOUNCE LOOP', '#ff9a30'), ('SAMPLER', '#f08cf0'),
        ('PITCH CUE', '#1aa8ff'), ('SAVED LOOPS', '#1ee8e0'), ('INSTANT FX', '#ffd640'), ('NEURAL MIX', '#a64cff')]
for r, y in enumerate((79.13, 96.25, 113.23, 130.15)):
    for ci, x in enumerate((52.06, 77.11)):
        k = r * 2 + ci; nm, col = PADS[k]
        add(id=f'pads.pad{k+1}', section='pads', type='performance_pad', name=f'Performance pad {k+1}', manual_ref='7', x=x, y=y, w=19.2, d=10.7, h=3.0,
            hole={'w': 20.0, 'd': 11.5}, corner_r=1.2, shape='rounded_rect', style='pad_rgb', light='RGB', photo_color=col, sublabel=nm, sublabel_gap_mm=2.0, legend_mm=1.8,
            sublabel_icon='mode icon (square with diagonal) left of the text', function=f'pad {k+1}; with MODE held selects {nm.lower()} mode',
            conf=conf(h='est', ts=0.4, th=1.0))

# ---------------- FX section (on the gloss acrylic inlay) ----------------
for side, sx, sgn in (('left', 20.65, 1), ('right', 108.41, -1)):
    sec = f'fx_{side}'
    add(id=f'{sec}.paddle', section=sec, type='paddle_lever', name=f'FX paddle (ON forward / HOLD back), {side} deck', manual_ref='12', x=sx, y=163.55, w=14.7, d=18.3, h=13.9,
        cap={'color': '#1a1b1e', 'finish': 'gloss black-chrome'}, light='#2f9bff', style='paddle_rocker',
        well={'rect': [r2(sx - 9.75), 150.1, r2(sx + 9.75), 178.0], 'note': 'dark recess in the acrylic inlay'},
        top={'y0': 160.6, 'y1': 166.0, 'strip_y': 163.9}, label=None, sublabel='HOLD', sublabel_gap_mm=6.2, legend_mm=2.0,
        function='push forward and it latches the effect on; pull back for a momentary effect (springs back to centre); centre = off',
        conf=conf(size='photo', h='photo', ts=0.8, th=1.5),
        notes='rocker lever: flat top cap with a blue lit strip, curved faces falling front and back to an 18.3 mm footprint; ON printed behind it, HOLD in front')
    add(id=f'{sec}.fx_on_led', section=sec, type='led_meter', name=f'FX on LED, {side} deck', manual_ref='12a', x=33.57 if side == 'left' else 95.70, y=147.22 if side == 'left' else 147.32,
        leds={'count': 1, 'pitch': 2.1, 'w': 5.2, 'd': 2.1, 'shape': 'rect', 'colors': ['#2f9bff'], 'lit': 1}, h=0.4, style='single_led_rect', light='#2f9bff',
        function='lit while the deck effect is on', conf=conf(h='est', th=0.5))
    add(id=f'{sec}.param', section=sec, type='button', name=f'FX parameter {"left" if side == "left" else "right"} (FX select)', manual_ref='14',
        x=43.6 if side == 'left' else 85.46, y=153.9, dia=6.7, hole_dia=7.5, h=1.8, shape='round', style='round_icon', light='#c8cacd',
        cap_icon='arrow_left' if side == 'left' else 'arrow_right', sublabel='FX SELECT', sublabel_gap_mm=3.45, legend_mm=1.9,
        function='FX parameter down / up (both decks)', mode_fn='hold MODE: choose the effect', conf=conf(h='est', th=1.0))
    add(id=f'{sec}.cfx', section=sec, type='button', name=f'Headphone cue, {"channels 1/3" if side == "left" else "channels 2/4"}', manual_ref='15',
        x=43.7 if side == 'left' else 85.36, y=172.1, w=12.8, d=7.4, h=2.5, hole={'w': 13.8, 'd': 8.4}, corner_r=1.0, shape='rounded_rect', style='framed_icon',
        light='#e8e8ea', cap_icon='headphones', function='send the channel to the headphones',
        shift_fn='crossfader FX on (left key) / tempo blend for the crossfader FX (right key)', conf=conf(h='est', th=1.0),
        notes='silver frame; the shift legend is a light grey box below (CFX left, CFX TEMPO right)')
add(id='fx.dry_wet', section='fx', type='knob', name='FX dry/wet (both decks)', manual_ref='13', x=64.54, y=163.53, dia=16.0, skirt_dia=18.0, h=15.0, shape='round',
    style='knob_pointer_skirt electroplated', light='#2f9bff', function='effect intensity, dry (off) to wet; acts on both decks',
    finish='electroplated (maker): brushed silver top, chrome ribbed body on a flared skirt, blue pointer line',
    conf=conf(size='photo', h='est', ts=1.0, th=2.0), notes='inside a printed white arc (r 11.87 mm) open at the bottom; DRY and WET printed below')

# ---------------- transport (left block moved right by 66.85 mm for the right deck) ----------------
TRANS = [('loop', 'IN-OUT-EX', 18.6, 189.1, '16', 'loop in, loop out, exit', 'auto loop'),
         ('sync', 'SYNC', 43.6, 189.1, '17', 'sync tempo to the other deck', 'key match'),
         ('cue', 'CUE', 18.6, 206.1, '18', 'temporary cue', 'pitch bend down (MODE: key down)'),
         ('play', None, 43.6, 206.1, '19', 'play / pause', 'pitch bend up (MODE: key up)')]
for side, dx in (('left', 0.0), ('right', TDX)):
    sec = f'deck_{side}'
    for cid, txt, x, y, ref, fn, sfn in TRANS:
        add(id=f'{sec}.{cid}', section=sec, type='button', name=f'{["Loop in-out-exit", "Sync", "Cue", "Play / pause"][[t[0] for t in TRANS].index(cid)]}, {side} deck',
            manual_ref=ref, x=r2(x + dx), y=y, w=19.6, d=10.8, h=2.8, hole={'w': 20.6, 'd': 11.8}, corner_r=1.2, shape='rounded_rect', style='framed',
            light='#2f8cff', cap_text=txt, cap_icon=None if txt else 'play_pause', function=fn, shift_fn=sfn,
            finish='rubber-coated (maker); legend and frame lit in two colours to show decks 1/2 or 3/4',
            conf=conf(h='est', th=1.0), notes='blue as in the top render; the close-up AB3 shows red and purple (deck colours are set by the software)')
add(id='mixer.shift', section='mixer', type='button', name='Shift', manual_ref='20', x=64.57, y=200.69, dia=6.0, hole_dia=6.8, h=1.8, shape='round', style='round_icon',
    light='#e8e8ea', cap_icon='arrow_up', label='SHIFT', label_gap_mm=2.8, legend_mm=1.9, function='second layer for the keys (grey legends)', conf=conf(h='est', th=1.0))

# ---------------- headphone and faders ----------------
add(id='mixer.cue_vol', section='mixer', type='knob', name='Headphone cue volume', manual_ref='23', x=64.53, y=239.12, dia=11.5, h=10.8, shape='round', style='knob_pointer',
    label='CUE VOL', label_gap_mm=4.97, legend_mm=1.9, scale={'dots': 15, 'gap_mm': 2.12, 'span_deg_photo': 300}, function='headphone level', conf=conf(ts=0.8))
add(id='mixer.cue_mix', section='mixer', type='knob', name='Headphone cue mix', manual_ref='24', x=64.51, y=262.69, dia=11.5, h=10.8, shape='round', style='knob_pointer',
    label='CUE MIX', label_gap_mm=3.64, legend_mm=1.9, scale={'dots': 15, 'gap_mm': 2.13, 'span_deg_photo': 300}, function='headphone balance, cue to main', conf=conf(ts=0.8),
    notes='CUE and MAIN printed left and right below it')
for side, x, cy in (('left', 30.97, 270.6), ('right', 98.01, 235.0)):
    add(id=f'faders.channel_{side}', section='faders', type='channel_fader', name=f'Line fader, channels {"1/3" if side == "left" else "2/4"}', manual_ref='21', x=x, y=252.05,
        slot={'x': x, 'y0': 224.1, 'y1': 280.0, 'w': 2.5}, travel_mm=45, cap={'w': 21.5, 'd': 11.0, 'h': 16.8, 'color': '#1d1e21', 'finish': 'black plastic, white index line; sloped front face carries an embossed emblem (not drawn)'},
        cap_y_photo=cy, h=16.8, shape='slot', style='channel_45', orientation='vertical', mechanism='45 mm "Ultra Glide" line fader (maker)',
        scale={'printed': 'eleven long bars each side, x %.1f..%.1f and %.1f..%.1f' % (x - 16.07, x - 1.17, x + 1.53, x + 16.43)}, function='channel volume',
        conf=conf(size='photo', h='photo', ts=0.8, th=1.5), notes='slot centred at y 252.05; the cap is drawn where the maker render shows it (cap_y_photo)')
add(id='faders.crossfader', section='faders', type='crossfader', name='Crossfader', manual_ref='22', x=64.45, y=297.5, slot={'y': 297.5, 'x0': 37.9, 'x1': 91.0, 'w': 2.6},
    travel_mm=45, cap={'w': 9.0, 'd': 21.0, 'h': 16.5, 'color': '#1d1e21', 'shape': 'fin', 'finish': 'black fin cap, white index line'}, cap_x_photo=64.6, h=16.5, shape='slot',
    style='crossfader_45', orientation='horizontal', mechanism='45 mm "Ultra Glide" crossfader (maker)', function='blend left and right channels',
    conf=conf(size='photo', h='photo', ts=0.8, th=1.5),
    notes='in the maker render the cap seems to overhang the front edge by about 3 mm; the real photo bonedo_05 shows it behind the edge. Drawn inside the edge.')

# ---------------- printed layer ----------------
WHITE, GREY, BOXGREY = '#e8e8ea', '#9a9ca0', '#d4d5d8'
prints = []
P = lambda **p: prints.append(p) or p


def mirror_rect(r): return [r2(MIR - r[2]), r[1], r2(MIR - r[0]), r[3]]


# brushed aluminium grain: added to the top texture by model/extra.js (base-colour pixels only), not a print
P(id='fx.inlay', kind='printed_box', rect=[6.6, 144.2, 122.4, 182.1], color='#08080a', r=1.2,
  note='high-gloss black acrylic inlay (maker); the model adds a clear-coat layer over it in extra.js')
for side, sx in (('left', 20.65), ('right', 108.41)):
    P(id=f'fx_{side}.paddle_well', kind='recess', rect=[r2(sx - 9.75), 150.1, r2(sx + 9.75), 178.0], color='#040405', r=1.0)
# headers
P(id='channel_left.title', kind='printed_box', rect=[3.1, 3.0, 38.4, 8.2], color=WHITE, text='CHANNEL 1 / 3', text_color='#111214', text_size=2.2, r=0.4)
P(id='channel_right.title', kind='printed_box', rect=[90.6, 3.0, 126.0, 8.2], color=WHITE, text='CHANNEL 2 / 4', text_color='#111214', text_size=2.2, r=0.4)
P(id='mixer.model_name', kind='brand_mark', rect=[46.5, 3.0, 82.5, 10.5], note='model wordmark; leave blank')
# section outline: a white line that steps in round the browse / load area
segs = [('v', 38.2, 8.0, 33.3), ('d', (38.2, 33.3), (32.7, 38.5)), ('v', 32.7, 38.5, 65.1), ('d', (32.7, 65.1), (38.2, 70.5)), ('v', 38.2, 70.5, 135.7)]
import math
for side in ('left', 'right'):
    for i, sg in enumerate(segs):
        if sg[0] == 'v':
            x = sg[1] if side == 'left' else r2(MIR - sg[1])
            P(id=f'channel_{side}.outline_{i}', kind='printed_line', rect=[r2(x - 0.25), sg[2], r2(x + 0.25), sg[3]], color=WHITE)
        else:
            (x0, y0), (x1, y1) = sg[1], sg[2]
            if side == 'right': x0, x1 = MIR - x0, MIR - x1
            L = math.hypot(x1 - x0, y1 - y0); mx, my = (x0 + x1) / 2, (y0 + y1) / 2; ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
            P(id=f'channel_{side}.outline_{i}', kind='printed_line', rect=[r2(mx - L / 2), r2(my - 0.25), r2(mx + L / 2), r2(my + 0.25)], rot_deg=round(ang, 1), color=WHITE)
# browse ring legends
P(id='mixer.browse_text', kind='printed_text', rect=[58.0, 30.2, 71.0, 32.6], text='BROWSE', text_size=2.0, color=WHITE)
P(id='mixer.back_box', kind='printed_box', rect=[55.6, 43.1, 60.6, 45.9], rot_deg=52, color=WHITE, text='BACK', text_color='#111214', text_size=1.8, r=0.3)
P(id='mixer.seek_text', kind='printed_text', rect=[68.6, 43.2, 74.4, 45.6], rot_deg=-52, text='SEEK', text_size=1.9, color=WHITE)
# deck 3/4 legends and mode lines
for side in ('left', 'right'):
    f = (lambda x: x) if side == 'left' else (lambda x: r2(MIR - x))
    P(id=f'channel_{side}.deck_text', kind='printed_text', rect=[f(42.0) - 3.0, 48.9, f(42.0) + 3.0, 51.1], text='DECK', text_size=1.9, color=WHITE)
    P(id=f'channel_{side}.deck_icon', kind='printed_icon', rect=[f(37.0) - 1.0, 49.0, f(37.0) + 1.0, 51.0], color=WHITE, note='mode icon (square with diagonal), drawn as a small frame')
    a, b = sorted((f(45.9), f(50.4)))
    P(id=f'channel_{side}.deck_line', kind='printed_line', rect=[a, 49.8, b, 50.2], color=WHITE)
    P(id=f'channel_{side}.deck_number', kind='printed_text', rect=[f(52.0) - 1.2, 48.7, f(52.0) + 1.2, 51.3], text='3' if side == 'left' else '4', text_size=2.4, color=WHITE)
    a, b = sorted((f(47.2), f(56.8)))
    P(id=f'channel_{side}.mode_line', kind='printed_line', rect=[a, 62.2, b, 62.6], color=WHITE)
P(id='pads.header_line_l', kind='printed_line', rect=[42.7, 69.7, 49.4, 70.1], color=WHITE)
P(id='pads.header_line_r', kind='printed_line', rect=[79.6, 69.7, 86.3, 70.1], color=WHITE)
P(id='pads.header', kind='printed_text', rect=[49.6, 68.7, 79.4, 71.1], text='PERFORMANCE SECTION', text_size=2.1, color=WHITE)
# filter graphics
for side, fx in (('left', 20.43), ('right', 108.55)):
    band = [4.2, 114.8, 38.0, 118.4] if side == 'left' else mirror_rect([4.2, 114.8, 38.0, 118.4])
    P(id=f'channel_{side}.filter_band', kind='printed_box', rect=band, color=BOXGREY, r=0.3, note='light grey band behind the filter LED')
    P(id=f'channel_{side}.filter_arc_l', kind='printed_arc', centre=[fx, 128.2], r=11.88, from_deg=121, to_deg=266, color=WHITE, line_mm=1.0)
    P(id=f'channel_{side}.filter_arc_r', kind='printed_arc', centre=[fx, 128.2], r=11.88, from_deg=275, to_deg=416, color=WHITE, line_mm=1.0)
    bars_l = []
    for yy in (120.0, 122.8, 125.6, 128.5, 131.7, 135.2):
        dy = yy - 128.2; e = fx - math.sqrt(max(0.0, 12.4 ** 2 - dy ** 2)) - 1.0
        bars_l.append((yy, r2(fx - 16.23), r2(e)))
    for i, (yy, a, b) in enumerate(bars_l):
        P(id=f'channel_{side}.filter_bar_lpf{i+1}', kind='printed_line', rect=[a, r2(yy - 0.45), b, r2(yy + 0.45)], color=WHITE)
        P(id=f'channel_{side}.filter_bar_hpf{i+1}', kind='printed_line', rect=[r2(2 * fx - b), r2(yy - 0.45), r2(2 * fx - a), r2(yy + 0.45)], color=WHITE)
    P(id=f'channel_{side}.lpf', kind='printed_text', rect=[r2(fx - 16.0), 137.2, r2(fx - 11.6), 139.4], text='LPF', text_size=2.0, color=WHITE)
    P(id=f'channel_{side}.hpf', kind='printed_text', rect=[r2(fx + 11.4), 137.2, r2(fx + 15.8), 139.4], text='HPF', text_size=2.0, color=WHITE)
# FX header rows
for side in ('left', 'right'):
    f = (lambda x: x) if side == 'left' else (lambda x: r2(MIR - x))
    P(id=f'fx_{side}.on_text', kind='printed_text', rect=[f(20.6) - 1.6, 146.2, f(20.6) + 1.6, 148.4], text='ON', text_size=2.0, color=WHITE)
    for k, (a, b) in enumerate(((22.7, 30.0), (37.0, 38.8), (48.2, 57.5))):
        a, b = sorted((f(a), f(b))); P(id=f'fx_{side}.header_line{k+1}', kind='printed_line', rect=[a, 147.1, b, 147.5], color=WHITE)
    P(id=f'fx_{side}.param_text', kind='printed_text', rect=[f(43.6) - 4.0, 146.2, f(43.6) + 4.0, 148.4], text='PARAM', text_size=2.0, color=WHITE)
    P(id=f'fx_{side}.hold_text', kind='printed_text', rect=[f(20.65) - 3.0, 177.9, f(20.65) + 3.0, 179.9], text='HOLD', text_size=1.9, color=WHITE)
    a, b = sorted((f(37.6), f(49.9)))
    P(id=f'fx_{side}.cfx_box', kind='printed_box', rect=[a, 176.6, b, 180.1], color=BOXGREY, text='CFX' if side == 'left' else 'CFX TEMPO',
      text_color='#111214', text_size=1.8, r=0.3)
P(id='fx.section_frame', kind='printed_frame', rect=[57.6, 145.7, 71.6, 149.0], color=WHITE, line_mm=0.35, r=0.3)
P(id='fx.section_text', kind='printed_text', rect=[57.9, 146.2, 71.3, 148.5], text='FX SECTION', text_size=1.9, color=WHITE)
P(id='fx.dry_wet_arc', kind='printed_arc', centre=[64.54, 163.53], r=11.87, from_deg=120, to_deg=419, color=WHITE, line_mm=1.0)
P(id='fx.dry_text', kind='printed_text', rect=[56.8, 174.4, 61.2, 176.6], text='DRY', text_size=1.9, color=WHITE)
P(id='fx.wet_text', kind='printed_text', rect=[67.8, 174.4, 72.2, 176.6], text='WET', text_size=1.9, color=WHITE)
# transport shift legends (light grey boxes, black text)
for side, dx in (('left', 0.0), ('right', TDX)):
    g = lambda x: r2(x + dx)
    P(id=f'deck_{side}.auto_loop_box', kind='printed_box', rect=[g(9.2), 195.4, g(28.2), 198.9], color=BOXGREY, text='AUTO LOOP', text_color='#111214', text_size=1.9, r=0.3)
    P(id=f'deck_{side}.key_match_box', kind='printed_box', rect=[g(34.2), 195.4, g(53.2), 198.9], color=BOXGREY, text='KEY MATCH', text_color='#111214', text_size=1.9, r=0.3)
    P(id=f'deck_{side}.pitch_bend_box', kind='printed_box', rect=[g(9.2), 212.4, g(53.3), 216.0], color=BOXGREY, text='PITCH BEND', text_color='#111214', text_size=1.9, r=0.3)
    P(id=f'deck_{side}.pitch_bend_minus', kind='printed_icon', icon='arrow_left', rect=[g(12.0), 213.2, g(14.0), 215.2], color='#111214')
    P(id=f'deck_{side}.pitch_bend_plus', kind='printed_icon', icon='arrow_right', rect=[g(48.5), 213.2, g(50.5), 215.2], color='#111214')
    P(id=f'deck_{side}.key_text', kind='printed_text', rect=[g(16.0), 217.0, g(47.0), 219.0], text='-            KEY            +', text_size=1.8, color=WHITE)
P(id='mixer.emblem', kind='brand_mark', centre=[64.5, 215.7], r=6.5, rect=[58.0, 209.2, 71.0, 222.2], note='maker emblem; leave blank')
# fader scales
for side, x in (('left', 30.97), ('right', 98.01)):
    ys = [229.7, 234.2, 238.8, 243.4, 247.9, 252.5, 257.1, 261.7, 266.2, 270.8, 275.4]
    for k, (a, b) in enumerate(((x - 16.07, x - 1.17), (x + 1.53, x + 16.43))):
        P(id=f'faders.channel_{side}_scale{k+1}', kind='printed_lines', x=[r2(a), r2(b)], y_list=ys[1:-1], color=WHITE, line_mm=0.45)
        P(id=f'faders.channel_{side}_scale{k+1}_ends', kind='printed_lines', x=[r2(a), r2(b)], y_list=[ys[0], ys[-1]], color=WHITE, line_mm=0.75)
P(id='faders.xf_major', kind='printed_lines', x=[42.0, 87.5], y=[287.4, 295.1], color=WHITE, line_mm=0.6)
P(id='faders.xf_major_front', kind='printed_lines', x=[42.0, 87.5], y=[300.0, 307.6], color=WHITE, line_mm=0.6)
P(id='faders.xf_minor', kind='printed_lines', x=[51.9, 64.5, 76.2], y=[289.7, 295.1], color=WHITE, line_mm=0.45)
P(id='faders.xf_minor_front', kind='printed_lines', x=[51.9, 76.2], y=[300.0, 305.1], color=WHITE, line_mm=0.45)
P(id='mixer.cue_text', kind='printed_text', rect=[55.4, 271.7, 61.0, 273.9], text='CUE', text_size=1.9, color=WHITE)
P(id='mixer.main_text', kind='printed_text', rect=[67.2, 271.7, 73.6, 273.9], text='MAIN', text_size=1.9, color=WHITE)
P(id='faders.maker_logo', kind='brand_mark', rect=[5.0, 287.5, 34.2, 292.5], note='maker logo; leave blank')
P(id='faders.partner_logo', kind='brand_mark', rect=[94.5, 285.0, 125.0, 293.0], note='software partner logo; leave blank')
P(id='faders.mono_stereo_text', kind='printed_text', rect=[7.5, 304.1, 27.5, 306.3], text='MONO  \u2022   \u2022  STEREO', text_size=1.7, color=WHITE,
  note='marks the mono/stereo switch on the front face below')
P(id='faders.headphones_icon', kind='printed_icon', icon='headphones', rect=[110.8, 303.0, 113.4, 305.6], color=WHITE, note='marks the headphone jack on the front face below')

# ---------------- faces ----------------
front_panel = [
    {'id': 'front.mono_stereo', 'name': 'Mono / stereo switch (master out)', 'type': 'switch', 'manual_ref': '25', 'x': 17.7, 'z': 13.8, 'w': 8.9, 'hgt': 4.9, 'protrude': 1.6,
     'shape': 'slide', 'positions': 2, 'style': 'slide_2pos', 'label': None, 'note': 'ribbed slide in a recessed well; legend on the top edge (MONO / STEREO)'},
    {'id': 'front.headphones', 'name': 'Headphones out, 3.5 mm TRS', 'type': 'socket', 'manual_ref': '26', 'x': 111.4, 'z': 11.7, 'dia': 5.7, 'hole_dia': 3.5, 'protrude': 0.4,
     'style': 'jack_3_5', 'label': None, 'note': 'in a recessed well; headphone icon on the top edge'},
]
rear_panel = [
    {'id': 'rear.master_out_r', 'name': 'Master out R (RCA, red, gold-plated)', 'type': 'socket', 'manual_ref': '27', 'x_rear_view': 35.2, 'x': r2(W - 35.2), 'z': 17.0, 'dia': 12.2, 'protrude': 0.0, 'style': 'rca_red', 'label': 'R', 'print_label': False},
    {'id': 'rear.master_out_l', 'name': 'Master out L (RCA, white, gold-plated)', 'type': 'socket', 'manual_ref': '27', 'x_rear_view': 50.3, 'x': r2(W - 50.3), 'z': 17.0, 'dia': 12.2, 'protrude': 0.0, 'style': 'rca_white', 'label': 'L', 'print_label': False},
    {'id': 'rear.usb_c_device', 'name': 'USB-C port to the playback device (data, and power delivery to the tablet or phone)', 'type': 'socket', 'manual_ref': '28', 'x_rear_view': 71.0, 'x': r2(W - 71.0), 'z': 10.7,
     'w': 9.0, 'hgt': 3.3, 'opening': {'w': 9.0, 'hgt': 3.3}, 'style': 'usb_c', 'label': 'tablet / phone icon', 'note': 'designation 28 "USB-C Power Delivery Port" (manual p.3)'},
    {'id': 'rear.usb_c_power', 'name': 'USB-C power in (20 W supply) or bus power from a computer', 'type': 'socket', 'manual_ref': '29', 'x_rear_view': 88.1, 'x': r2(W - 88.1), 'z': 10.7,
     'w': 9.0, 'hgt': 3.3, 'opening': {'w': 9.0, 'hgt': 3.3}, 'style': 'usb_c', 'label': '20W plug / laptop icon', 'note': 'designation 29 "USB-C Charging / Bus Powering Port" (manual p.3)'},
    {'id': 'rear.power', 'name': 'Power on/off', 'type': 'button', 'manual_ref': '30', 'x_rear_view': 116.2, 'x': r2(W - 116.2), 'z': 15.1, 'dia': 10.6, 'protrude': 1.4, 'style': 'rubber', 'label': 'POWER', 'print_label': False, 'note': 'stands about 0.5 mm proud of the rear wall (the model sinks the rear parts 0.9 mm)'},
]
left_panel = [
    {'id': 'left.kensington', 'name': 'Kensington lock slot', 'type': 'socket', 'manual_ref': '31', 'y': 38.5, 'z': 9.3, 'w': 6.6, 'hgt': 2.6, 'style': 'kensington', 'label': 'lock icon', 'note': 'horizontal slot, 6.6 mm along the end face, 2.6 mm tall; a small lock icon is printed above it'},
]
right_panel = []
for c in front_panel: c['surface'] = 'front'; c['src'] = FR; c['conf'] = {'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 0.8, 'size': 0.6}}
for c in rear_panel: c['surface'] = 'rear'; c['src'] = BA; c['conf'] = {'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 0.8, 'size': 0.6}}
for c in left_panel: c['surface'] = 'left'; c['src'] = AB2; c['conf'] = {'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 1.5, 'size': 0.6}}


def main(sources_path, out):
    sources = json.load(open(sources_path))
    ref_files = [{k: s.get(k) for k in ('file', 'url', 'page_url', 'kind', 'view', 'source_type', 'owner', 'pixels', 'notes')} for s in sources if s.get('file')]
    ref_links = [{k: s.get(k) for k in ('url', 'page_url', 'kind', 'owner', 'notes')} for s in sources if not s.get('file')]
    d = {
        'schema_version': '1.1', 'id': 'reloop-mixtour-pro', 'generated': datetime.date.today().isoformat(),
        'identity': {'brand': 'Reloop', 'model': 'Mixtour Pro', 'maker': 'Reloop (Global Distribution GmbH & Co. KG, Muenster, Germany)',
                     'category': 'controller', 'decks': 4, 'mixer_channels': 2, 'jog_wheels': 0,
                     'item_no': V('246959', 'pub', PAGE, 'maker image file names "246959 Reloop Mixtour Pro"'),
                     'year_released': [V(2024, '3p', 'raw/pages/djtechtools.txt', 'announced at NAMM, 24 January 2024; on sale summer 2024 (Digital DJ Tips: launched June 2024)'),
                                       V(2023, 'mem', 'batches/batch-05/devices.json', 'year given in the batch list; no source found for 2023')],
                     'naming': 'Show as "in the style of a compact 4-channel DJ controller"; never as the maker\'s or as affiliated.',
                     'sibling': 'Reloop Mixtour (2014, a smaller 2-channel unit; different hardware, not a variant)',
                     'variants': 'none known. Retailer copies of older pre-release renders show the rear RCA labels swapped and an older logo; the maker gallery is the reference.'},
        'coordinate_system': {
            'units': 'mm', 'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ',
            'front_panel': 'x as on top (from the unit\'s left), z up from the desk',
            'rear_panel': 'x in the unit frame (mirrored view); x_rear_view = distance from the viewer\'s left looking at the back; z up from the desk',
            'left_panel': 'the left end face: y as on top (from the rear edge), z up from the desk', 'right_panel': 'the right end face: y as on top, z up from the desk',
            'heights': f'h is height above the top face; the top face is {TOPZ} mm above the desk',
            'note': 'Master out, USB-C and power are on the rear; the mono/stereo switch and headphone jack on the front; the Kensington slot on the left end.'},
        'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party',
                            'drw': 'measured on the maker\'s vector drawing in the manual (page 4 rear elevation only; page 3 top view is a raster)',
                            'photo': 'measured on a maker render scaled by a published size (top: 246959_Reloop_TP.jpg at 5.199 px/mm)', 'est': 'estimate', 'mem': 'model memory, not checked'},
        'body': {
            'published': {'width_mm': V(129, 'pub', PAGE), 'depth_mm': V(310, 'pub', PAGE), 'height_mm': V(51, 'pub', PAGE), 'weight_kg': V(0.956, 'pub', PAGE, '956 g; manual p.7 the same'),
                          'conflicts': ['Depth: 310 mm published; the top render scaled by the 129 mm width gives 308.8 mm (0.4 % less). The power button stands about 0.5 mm proud of the rear. Both recorded; the model uses 308.8.',
                                        'Height: 51 mm published; top face 32.2 mm + tallest knob (EQ, 17.0 mm) = 49.2 mm. 1.8 mm unaccounted (thicker feet, or measured to a different part).',
                                        'Top face height: 32.2 mm on the manual\'s rear elevation (p.4, scaled by the 129 mm width), 32.06 mm on the rear render BA, 32.1 mm on the side render AB2.',
                                        'Rear socket heights: manual p.4 elevation puts the RCA centres at 18.7 mm, USB-C at 12.45 mm, power at 16.7 mm; the rear render BA gives 17.0 / 10.7 / 15.1 mm. The real photo bonedo_06 gives RCA about 16.4 mm. The model uses BA.',
                                        'Top-plate band: about 9 mm tall on the renders (z 23.2 to 32.2); 6.3 mm on the p.4 elevation.',
                                        'Weight: 956 g (maker, bonedo), 0.96 kg (Digital DJ Tips, rounded).']},
            'measured': {
                'top_face_width_mm': V(129.0, 'pub', TP, 'the render is scaled so this equals the published width'),
                'top_face_depth_mm': V(308.8, 'photo', TP, '1605.22 px / 5.1990 px per mm'),
                'top_face_above_desk_mm': V(TOPZ, 'drw', MAN4, 'rear elevation: body 30.64 mm + feet 1.57 mm; renders BA 32.06, AB2 32.1'),
                'top_plate_lip_mm': {'z0': 23.2, 'z1': 32.2, 'c': 'photo', 'src': AB2, 'note': 'the brushed top plate sits on a vertical band that wraps the unit; below it the end and front walls lean in'},
                'wall_draft_mm': {'at_z': [23.2, 3.3, 1.6], 'inset': [0.0, 4.3, 6.0], 'c': 'photo', 'src': BA,
                                  'note': 'end walls lean in 4.3 mm (BA 4.4, manual p.4 4.18) then round off; the front wall leans in about the same (AB2 4.5 to 6); the rear wall is vertical (extra.js)'},
                'rear_wall': V('vertical', 'photo', AB2),
                'feet_height_mm': V(1.6, 'drw', MAN4, 'feet 1.57 mm tall on the rear elevation'),
                'tallest_part_above_top_mm': V(17.0, 'photo', AB2, 'EQ knobs; fader caps 16.8'),
                'corner_radius_mm': V(4.0, 'photo', TP),
                'scale_checks': ['Top render: width 670.67 px = 129.0 mm gives depth 308.8 mm vs 310 published (0.4 %).',
                                 'Line faders: the printed scale spans 45.6 mm between the end bars; maker says 45 mm travel (1.3 %).',
                                 'Crossfader: major ticks 45.5 mm apart; maker says 45 mm.',
                                 'Layout is symmetric about x = 64.53 mm (left/right knob pairs agree within 0.1 mm), 0.03 mm from the body centre.',
                                 'Manual p.4 rear elevation (vector) scaled by the width: RCA well 12.7 mm, USB-C opening 9.4 x 3.65 mm, power button 10.6 mm; BA render 12.2, 9.0 x 3.3, 10.6.']},
            'silhouette_top': {'shape': 'rounded rectangle', 'corner_radius_mm': V(4.0, 'photo', TP), 'outline_mm': [[0, 0], [W, 0], [W, D], [0, D]],
                               'extras': 'plain slab; nothing sticks out except the rear power button (about 0.5 mm)'},
            'modules': [{'id': 'channel_left', 'rect': [0, 0, 38.2, 143.0]}, {'id': 'mixer', 'rect': [38.2, 0, 90.86, 143.0]}, {'id': 'channel_right', 'rect': [90.86, 0, W, 143.0]},
                        {'id': 'fx', 'rect': [6.6, 144.2, 122.4, 182.1], 'note': 'gloss acrylic inlay'}, {'id': 'transport', 'rect': [0, 182.1, W, 222.0]},
                        {'id': 'faders', 'rect': [0, 222.0, W, D]}],
            'seams': [{'note': 'the top is one brushed aluminium plate with an acrylic inlay set into it (maker); the outline lines are printed', 'c': 'pub', 'src': PAGE},
                      {'note': 'the top plate band meets the lower shell at about z = 23.2 mm', 'c': 'photo', 'src': AB2}],
            'end_caps': None,
            'front_fascia': {'print': 'model wordmark and emblem centred (brand marks); two recessed wells reach the bottom edge: slide switch (x 7.6..25.9) and headphone jack (x 103.2..120.3)',
                             'controls': ['front.mono_stereo', 'front.headphones']},
            'feet': {'count': 4, 'shape': 'rectangular rubber pads', 'size_mm': V([22.0, 24.0], 'est', BA, 'width 21.6 mm on the p.4 rear elevation; length not seen (no underside image)'),
                     'height_mm': V(1.6, 'drw', MAN4), 'centres_mm': [{'x': 33.3, 'y': 47.5}, {'x': 95.7, 'y': 47.5}, {'x': 33.3, 'y': 258.5}, {'x': 95.7, 'y': 258.5}],
                     'conf': {'pos': 'photo', 'tol_mm': {'pos': 3.0}}, 'src': MAN4 + ' (x); ' + AB2 + ' (y, from the shadows under the end)',
                     'note': 'maker: "large non-slip feet"; no underside photo exists'},
            'underside': {'screws': None, 'label': None, 'finish': 'not seen; no underside photo found'},
            'side_insets': [{'face': 'front', 'y0': 7.6, 'y1': 25.9, 'z0': 1.8, 'z1': 21.5, 'r_top': 1.0, 'holds': ['mono/stereo switch'], 'note': 'for the front face y0/y1 are x'},
                            {'face': 'front', 'y0': 103.2, 'y1': 120.3, 'z0': 1.8, 'z1': 21.5, 'r_top': 1.0, 'holds': ['headphone jack']}],
            'top_plate_finish': 'brushed black aluminium with fine horizontal grain; white legends; light grey shift-legend boxes; high-gloss black acrylic FX inlay',
            'engine': {'body_color': '#1c1d1f', 'face_color': '#1c1d1f', 'top_color': '#1c1d20', 'legend_color': '#e8e8ea', 'legend_dim_color': '#d8d9dc',
                       'top_roughness': 0.42, 'top_metalness': 0.5, 'body_roughness': 0.7, 'body_metalness': 0.05}},
        'materials': [
            {'part': 'top plate', 'material': V('brushed aluminium', 'pub', PAGE), 'finish': 'black, fine horizontal brushing', 'color': '#17181a'},
            {'part': 'FX inlay', 'material': V('high-gloss acrylic plate', 'pub', PAGE), 'finish': 'gloss black', 'color': '#08080a'},
            {'part': 'lower shell', 'material': V('plastic', 'est', None), 'finish': 'satin black', 'color': '#1c1d1f'},
            {'part': 'knob caps (gain, EQ, main, cue)', 'material': V('plastic caps on screwed metal posts', '3p', BON, '"Die Potikappen ... sitzen auf solide verschraubten" posts'), 'finish': 'black, ribbed, white pointer', 'color': '#18191b'},
            {'part': 'filter and dry/wet knobs', 'material': V('electroplated', 'pub', PAGE), 'finish': 'chrome ribbed body and skirt (bright in the 3/4 render and the real photos); filter top black, dry/wet top brushed silver; blue pointer', 'color': '#b9bcc2'},
            {'part': 'browse encoder', 'material': V('aluminium', 'pub', PAGE), 'finish': 'dark, turned top (render)', 'color': '#2a2b2e'},
            {'part': 'performance pads', 'material': V('rubber/silicone, RGB backlit', 'est', None), 'finish': 'translucent; white when unlit (real photos)', 'color': 'RGB'},
            {'part': 'transport keys', 'material': V('rubber-coated', 'pub', PAGE), 'finish': 'black caps, lit frame and legend', 'color': '#141416'},
            {'part': 'FX paddles', 'material': V('plastic', 'est', None), 'finish': 'gloss black-chrome with a blue lit strip', 'color': '#1a1b1e'},
            {'part': 'fader caps', 'material': V('plastic', 'est', None), 'finish': 'black, white index line', 'color': '#1d1e21'},
            {'part': 'RCA sockets', 'material': V('gold-plated', 'pub', PAGE), 'finish': 'gold centre, red / white rings', 'color': '#d6b45c'},
            {'part': 'feet', 'material': V('rubber, non-slip', 'pub', PAGE), 'finish': 'black', 'color': '#0f0f10'}],
        'specs': {
            'release': [V('announced 24 January 2024 (NAMM)', '3p', 'raw/pages/djtechtools.txt'), V('launched June 2024', '3p', 'raw/pages/ddt_review.txt'), V('on sale summer 2024', '3p', 'raw/pages/ddt_announce.txt')],
            'software': [V('Algoriddim djay Pro (iOS, iPadOS, macOS, Windows, Android)', 'pub', PAGE), V('VirtualDJ (support added)', '3p', BON)],
            'decks': 4, 'channels': 2,
            'pads': V('8 RGB performance pads; split mode 4 per deck; single-deck mode', 'pub', PAGE),
            'pad_modes': V(['Hot Cue', 'Auto Loop', 'Bounce Loop', 'Sampler', 'Pitch Cue', 'Saved Loops', 'Instant FX', 'Neural Mix'], 'pub', MAN),
            'jog': None,
            'faders': {'channel_mm': V(45, 'pub', PAGE, '"45mm Ultra Glide" line faders'), 'crossfader_mm': V(45, 'pub', PAGE, '"45mm Ultra Glide" crossfader')},
            'fx': V('FX paddle per deck (forward latches ON, back = momentary HOLD), FX-on LED, shared dry/wet knob, FX parameter / select buttons, crossfader FX', 'pub', PAGE),
            'neural_mix': V('3-band EQ switchable to Neural Mix stems (vocals, harmonic, drums) per channel', 'pub', MAN),
            'audio': {'interface': V('4x out USB sound card, 24-bit D/A', 'pub', MAN + '#page=7'),
                      'main_out': {'level': V('18 +-1 dBu', 'pub', MAN + '#page=7'), 'thd_n': V('< 0.03 %', 'pub', MAN + '#page=7'), 'snr': V('< -100 dB', 'pub', MAN + '#page=7'),
                                   'frequency_response': V('+-2 dB, 20 Hz - 20 kHz', 'pub', MAN + '#page=7'), 'separation': V('> 100 dB', 'pub', MAN + '#page=7')},
                      'headphones': {'level': V('4 +-1 dBu at 32 ohm', 'pub', MAN + '#page=7'), 'thd_n': V('< 0.03 %', 'pub', MAN + '#page=7'), 'snr': V('< -100 dB', 'pub', MAN + '#page=7'),
                                     'frequency_response': V('+-2 dB, 20 Hz - 20 kHz', 'pub', MAN + '#page=7')},
                      'outputs': ['master RCA (unbalanced, gold-plated)', 'headphones 3.5 mm TRS (front)', 'USB-C data'], 'inputs': 'none'},
            'power': {'minimum': V('USB-C DC IN 5-20 V / 20 W', 'pub', MAN + '#page=7'), 'power_delivery': V('max. 45 W through to the playback device', 'pub', MAN + '#page=7'),
                      'bus_power': V('can run bus-powered from a USB-C laptop or iPad with enough output', 'pub', MAN4)},
            'midi': V('MIDI-compatible; mapping overview online (no MIDI chart in the manual)', 'pub', PAGE),
            'firmware': V('v1.02 (download listed on the maker page; not downloaded)', 'pub', PAGE),
            'drivers': V('optional ASIO driver v6.20.0 for Windows', 'pub', PAGE),
            'box_contents': V(['Mixtour Pro', 'USB-C to USB-C cable', 'instruction manual'], 'pub', MAN + '#page=7'),
            'price': [V('$499 / 399 GBP / 449 EUR', '3p', 'raw/pages/ddt_review.txt'), V('449 EUR at the time of the bonedo test; "currently 379 EUR"; buy link 409 EUR', '3p', BON),
                      V('AUD 619 (was 729), DJ City AU, saved 2026-12', '3p', 'raw/pages/retailer_djcity-au.txt')],
            'optional_accessories': V('Premium Modular Bag XT', 'pub', PAGE)},
        'io': [{'panel': c['surface'], 'id': c['id'], 'type': c['style'], 'role': c['name'], 'count': 1} for c in front_panel + rear_panel + left_panel if c['type'] in ('socket', 'switch')],
        'top_panel': {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': prints,
                      'print_source': 'legends and lines re-typed from the maker top render (positions measured, our own text); brand_mark zones left blank'},
        'left_panel': {'size_mm': [D, TOPZ], 'controls': left_panel,
                       'prints': [{'icon': 'lock', 'y': 38.5, 'z': 14.0}, {'kind': 'brand_mark', 'rect_yz': [86.0, 10.5, 167.0, 20.0], 'note': 'maker logo'},
                                  {'kind': 'brand_mark', 'rect_yz': [232.0, 11.0, 270.0, 17.5], 'note': 'software partner logo'}]},
        'right_panel': {'size_mm': [D, TOPZ], 'controls': right_panel, 'prints': [], 'note': 'no controls (manual p.3 side view); no straight-on image of this end'},
        'front_panel': {'controls': front_panel,
                        'prints': [{'kind': 'brand_mark', 'rect_xz': [38.0, 16.5, 91.0, 21.5], 'note': 'model wordmark'}, {'kind': 'brand_mark', 'rect_xz': [61.0, 8.5, 68.0, 14.5], 'note': 'maker emblem'}]},
        'rear_panel': {'controls': rear_panel,
                       'prints': [{'text': 'R', 'x_rear_view': 35.2, 'x': r2(W - 35.2), 'z': 7.2}, {'text': 'MAIN', 'x_rear_view': 42.75, 'x': r2(W - 42.75), 'z': 7.2},
                                  {'text': 'L', 'x_rear_view': 50.3, 'x': r2(W - 50.3), 'z': 7.2}, {'text': '20W', 'x_rear_view': 86.0, 'x': r2(W - 86.0), 'z': 6.4},
                                  {'text': 'POWER', 'x_rear_view': 116.2, 'x': r2(W - 116.2), 'z': 7.2},
                                  {'kind': 'brand_mark', 'rect_xz_rear_view': [8.0, 20.0, 33.0, 24.0], 'note': 'premium-line logo'},
                                  {'kind': 'brand_mark', 'rect_xz_rear_view': [70.0, 14.5, 100.0, 24.5], 'note': 'maker logo and model wordmark'},
                                  {'kind': 'brand_mark', 'rect_xz_rear_view': [100.5, 15.0, 110.0, 24.5], 'note': 'maker emblem'}]},
        'internals': {
            'known': ['USB audio interface: 4 outputs, 24-bit D/A (maker).', 'Two USB-C ports: one to the playback device with power delivery (up to 45 W), one power / bus-power input (maker).',
                      'No radio module (USB-C only).', 'Faders: 45 mm "Ultra Glide" line faders and crossfader (maker).',
                      'Knob caps sit on screwed metal posts (bonedo).', 'Pads: RGB backlit (maker).'],
            'not_known': ['board layout, chip set, DSP', 'fader, pot and encoder part numbers', 'LED drivers and power regulation', 'screw count and underside layout', 'internal bracing'],
            'note': 'No teardown, service manual, FCC photos or spare-parts listing found (raw/NOT-FOUND.md).'},
        'models_3d': {'exact': None, 'nearest': [], 'searched': ['Sketchfab API (download run: no models)'],
                      'technique_refs': 'see /mnt/project-files/gear-builder/refs3d/TECHNIQUES.md (compact controller slabs, fin fader caps)'},
        'reference_files': ref_files, 'reference_links': ref_links,
        'gaps': [
            'No vector top drawing: the manual\'s top view is a 449 px raster. The top layout is measured on the maker render (CGI), so a CGI error would carry through; the symmetric layout and the 45 mm fader scales agree with the published numbers to about 1 %.',
            'No underside photo: feet size and positions are estimates (about 3 mm).',
            'No straight-on view of the right end (no controls there per the manual).',
            'Heights from the side render AB2 (about 1.5 mm); browse encoder, dry/wet and key heights are estimates.',
            'No teardown, service manual, schematic, spare parts or MIDI chart.',
            'Pad and key lit colours are as rendered; real colours are set by the software (real photos show unlit white pads).',
            'Published height 51 mm is 1.8 mm more than the measured stack.',
            'Knob dot rings span about 300 degrees on the unit; the engine draws 270 degrees.',
            'No 3D model of this unit found.']}
    for c in controls + front_panel + rear_panel + left_panel:
        for k in [k for k, v in c.items() if v is None]: del c[k]
    json.dump(d, open(f'{out}/dossier.json', 'w'), indent=1, ensure_ascii=False)
    print('top', len(controls), 'front', len(front_panel), 'rear', len(rear_panel), 'left', len(left_panel), 'prints', len(prints), 'refs', len(ref_files), len(ref_links))


if __name__ == '__main__': main(sys.argv[1], sys.argv[2])
