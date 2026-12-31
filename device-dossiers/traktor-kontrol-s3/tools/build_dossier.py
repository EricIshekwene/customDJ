"""Build the dossier.json for the 4-channel controller (traktor-kontrol-s3).

usage: python3 -I tools/build_dossier.py <raw/sources.json> <out dir>

There is no vector drawing: the manual's top overview (p.10) is a raster of the maker's top render. Positions were
measured on the Guitar Center top image (2000 x 2000, the same maker render at a higher resampling than the Serato
1800 x 1200 and the manual p.10 copy; all three agree within 0.2 mm). The top face was found by sub-pixel edge
crossings (x 6.5-1991.6, y 436.4-1557.7 px) and scaled to the maker's published 544 mm width (3.649 px per mm).

The render is a perspective view from about 1.4 m straight above the centre: parts that stand above the panel are
pushed outward from the image centre (c = 266, 155 mm). Printed parts (knob dot rings, LED ring, slots, prints) are
at panel level and are used as measured. For raised parts that exist on both decks the shift was removed per part:
the right deck is the left deck moved DX right (from the panel-level LED rings), so the raw L/R spacing gives each
part's own scale k = raw / DX - 1 and its true position c + (p - c) / (1 + k). Mixer keys use k = 0.0024 (pads).
Heights come from the maker's straight rear render (Serato back, 2.89 px per mm) and the published 61.3 mm height.
"""
import json, sys, datetime

GC = 'raw/photos-retailer/guitarcenter_L70871000000000-00-2000.jpg'
SER = 'raw/photos-official/serato_s3_gallery-top-down-flat-xl.jpg'
BACK = 'raw/photos-official/serato_s3_gallery-back-xl.jpg'
FRONTI = 'raw/photos-retailer/guitarcenter_L70871000000000-07-2000.jpg'
REAL_TOP = 'raw/photos-retailer/gear4music-nearlynew_535591-1200.jpg'
REAL_34 = 'raw/photos-retailer/gear4music-nearlynew_535592-1200.jpg'
REAL_REAR = 'raw/photos-retailer/gear4music-nearlynew_535606-1200.jpg'
MANP10 = 'raw/diagrams/extracted_s3-manual_p10_overview-top_2641x1614.png'
SPEC = 'raw/pages/ni-s3-specifications_wayback20191113.txt'
CMP = 'raw/pages/ni-s3-compare_wayback20191113.txt'
SUP = 'raw/pages/ni-support-compare-s2-s4-s3.txt'
MAN = 'raw/pages/ni-s3-manual-0120-fulltext.txt'
MANPDF = 'raw/manuals/TRAKTOR_KONTROL_S3_MK1_Manual_English_0120.pdf'
KORN = 'raw/pages/musikhaus-korn-print.txt'
G4M = 'raw/pages/gear4music-main.txt'
MUZ = 'raw/pages/muziker-bstock.txt'
DJTT = 'raw/pages/djtechtools-launch-2019-10-16.txt'
DJTTS = 'raw/pages/djtechtools-store.txt'
HDS = 'raw/pages/homedjstudio-review.txt'
MIXXX = 'raw/pages/mixxx-manual-s3.txt'
STARS = 'raw/pages/stars-music.txt'

W, D = 544.0, 307.0       # top face: published width; depth from the top images' aspect (1.765-1.774)
DX = 362.3                # right deck = left deck moved right (LED ring centres 90.9 / 453.2), not mirrored
TOPZ = 45.0               # top face above the desk (rear face 41.5 + recessed base 3.5, Serato back render)
CX, CY = 266.0, 155.0     # image centre of the maker top render in panel mm
KP = 0.0024               # perspective scale of key / pad tops (from the pads' L/R spacing)

BLUE, RED, GREEN, WHITE, YELLOW, ORANGE = '#1fa3ff', '#ff3a3a', '#35e04a', '#eef0f2', '#ffd21e', '#ffb02a'
MBLUE = '#21b8ff'

def V(v, c, src=None, note=None):
    d = {'v': v, 'c': c, 'src': src}
    if note: d['note'] = note
    return d

def conf(pos='photo', size='photo', h='est', tp=0.6, ts=0.8, th=2.0):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}

def T(xl, xr, y, k=None):
    """True left-deck position from the raw left and right positions of a raised part."""
    if k is None: k = (xr - xl) / DX - 1 if xr is not None else KP
    x1 = CX + (xl - CX) / (1 + k)
    x = x1 if xr is None else (x1 + CX + (xr - CX) / (1 + k) - DX) / 2
    return round(x, 2), round(CY + (y - CY) / (1 + k), 2)

def M(x, y, k=KP):
    return round(CX + (x - CX) / (1 + k), 2), round(CY + (y - CY) / (1 + k), 2)

controls = []
def add(**c):
    c.setdefault('surface', 'top'); c.setdefault('conf', conf()); c.setdefault('src', GC)
    controls.append(c); return c

def key(cid, sec, name, ref, x, y, w, d, light, cap_text=None, cap_icon=None, style='framed', h=3.0, **kw):
    return add(id=cid, section=sec, type='button', name=name, manual_ref=ref, x=x, y=y, w=w, d=d, h=h,
               hole=kw.pop('hole', {'w': round(w + 1.4, 2), 'd': round(d + 1.4, 2)}), corner_r=kw.pop('corner_r', 1.0), shape='rounded_rect',
               style=style, light=light, cap_text=cap_text, cap_icon=cap_icon, cap_color=kw.pop('cap_color', '#1e1e20'), **kw)

# ------------------------------------------------------------------ decks
PADS = {'deck_left': ['#f4f4f6', GREEN, MBLUE, GREEN, GREEN, MBLUE, MBLUE, MBLUE],
        'deck_right': ['#f4f4f6', MBLUE, GREEN, MBLUE, MBLUE, GREEN, MBLUE, GREEN]}
P_BROWSE = {k: T(139.35, 502.73, y) for k, y in (('preview', 11.27), ('star', 24.97), ('prep', 38.96))}
P = dict(view=T(160.04, 523.15, 38.82), flx=T(32.61, 395.44, 42.04), rev=T(17.81, 380.51, 57.05), grid=T(17.81, 380.64, 173.08),
         jogk=T(32.75, 395.58, 188.16), keylock=T(160.04, 523.15, 183.84), sync=T(160.04, 523.15, 202.9), dA=T(16.31, 379.82, 208.38),
         dC=T(32.88, 396.13, 208.38), shift=T(24.39, None, 230.04), hot=T(79.75, 443.13, 229.9), smp=T(105.09, 468.47, 230.04),
         cue=T(24.66, 388.04, 253.34), play=T(24.66, 388.04, 283.49), browse=T(159.8, 523.5, 18.0), move=T(55.8, None, 229.0, 0.0039),
         loop=T(128.5, None, 229.0, 0.0039))
PADX = [T(a, b, 264.17)[0] for a, b in ((56.18, 419.42), (80.43, 443.6), (104.55, 467.93), (128.66, 492.04))]
PADY = [T(56.18, 419.42, 264.17)[1], T(56.18, 419.42, 286.51)[1]]

for side, dx, n, decks in (('deck_left', 0.0, 1, ('A', 'C')), ('deck_right', DX, 2, ('B', 'D'))):
    X = lambda x: round(x + dx, 2)
    # browse column
    for cid, nm, txt, fn in (('preview', 'Preview Player', None, 'loads the selected track into the Preview Player'),
                             ('star', 'Favourites (star)', '\u2605', 'switches the browser to the Favourites'),
                             ('prep', 'Preparation List', '\u2261', 'adds the selected track to the Preparation list')):
        x, y = P_BROWSE[cid]
        key(f'{side}.{cid}', side, nm, 'Browse', X(x), y, 9.3, 9.0, BLUE, cap_text=txt, cap_icon='play' if cid == 'preview' else None,
            function=fn, note='square key, dark cap with a lit blue frame and legend')
    x, y = P['browse']
    add(id=f'{side}.browse', section=side, type='encoder', name='Browse encoder (push)', manual_ref='Browse', x=X(x), y=y, dia=17.0, skirt_dia=21.0,
        h=14.0, shape='round', style='encoder large metal', function='turn: scroll the track list; push: load the track into the deck',
        conf=conf(h='est', th=2.0), note='knurled silver ring 21 mm (outline on the render) around a dark cap; no pointer')
    x, y = P['view']
    key(f'{side}.view', side, 'VIEW', 'Browse', X(x), y, 20.55, 9.3, BLUE, cap_text='VIEW', function='toggles the large browser view')
    # transport mode keys (round, red) and the jog
    for cid, nm, ref, fn in (('flx', 'FLX (Flux mode)', 'Transport mode', 'Flux mode on/off: playback continues in the background'),
                             ('rev', 'REV (Reverse)', 'Transport mode', 'plays the track backwards while held')):
        x, y = P[cid]
        add(id=f'{side}.{cid}', section=side, type='button', name=nm, manual_ref=ref, x=X(x), y=y, dia=9.0, h=2.5, hole_dia=11.2, shape='round',
            style='transport', light=RED, cap_text=cid.upper(), function=fn, bezel_ring={'r0': 5.6, 'r1': 7.4, 'color': '#121214'},
            note='round key 11.2 mm outside its lit ring, in a dark collar')
    add(id=f'{side}.jog', section=side, type='jog_wheel', name='Jog wheel with metal-look top and LED ring', manual_ref='Jog wheel',
        x=X(90.9), y=114.9, dia=141.0, top_dia=118.0, recess_dia=156.6, h=12.5, shape='round', style='jog metal',
        top_finish='metal', top_color='#a7a9ad', rim_color='#1b1b1d', rim_ribs=110, ring_count=1, rim_flare={'top_dia': 119.0, 'bottom_dia': 141.0, 'ribs': 110, 'note': 'dark ribbed skirt flaring from the top down to the panel (maker renders, real photos)'},
        top_ring={'inner_dia': 116.4, 'outer_dia': 119.0, 'color': '#d0d2d6'},
        led_ring_arcs={'inner_dia': 145.8, 'outer_dia': 154.0, 'dim_color': '#0b0f15', 'color': BLUE, 'centres_deg': [45, 135, 225, 315], 'width_deg': 32,
                       'note': 'LED ring in the gap around the jog: four lit arcs as on the maker top render (blue on A/B); in use it shows the play position'},
        brushed_top=True, centre_logo={'dia': 44.0, 'note': 'maker logo printed in the centre of the jog top: brand_mark, left blank'},
        profile='brushed silver top 118 mm about 12.5 mm above the panel; a dark ribbed rim runs down to 141 mm at the panel; '
                'the rim stands in a 156.6 mm dark recess that holds the LED ring (145.8-154.0 mm)',
        function='nudge (side) and scratch (top touch); GRID / JOG modes from the round keys',
        conf=conf(pos='photo', size='photo', h='est', tp=0.3, ts=1.0, th=2.5),
        size_check='LED ring centre Serato 90.90/114.82, GC 90.9/114.9 mm; metal top 120.2 mm on the render, 118.0 after perspective (NI support: 4.7 in = 119 mm jog); 3p "14 cm" (Musikhaus Korn, Muziker, Stars Music) / "5.5 in" (Gear4music) = the rim at the panel (141 mm)')
    for cid, nm, txt in (('grid', 'GRID (beat grid mode)', 'GRID'), ('jog_mode', 'JOG (jog mode)', 'JOG')):
        x, y = P['grid' if cid == 'grid' else 'jogk']
        add(id=f'{side}.{cid}', section=side, type='button', name=nm, manual_ref='Jog wheel', x=X(x), y=y, dia=9.0, h=2.5, hole_dia=11.2, shape='round',
            style='transport', light=BLUE, cap_text=txt, function=f'switches the jog to {txt} mode', bezel_ring={'r0': 5.6, 'r1': 7.4, 'color': '#121214'})
    # tempo strip
    x, y = P['keylock']
    key(f'{side}.keylock', side, 'KEYLOCK', 'Tempo', X(x), y, 20.55, 9.3, BLUE, cap_text='KEYLOCK', function='key lock on/off')
    x, y = P['sync']
    key(f'{side}.sync', side, 'SYNC', 'Tempo', X(x), y, 20.55, 9.6, BLUE, cap_text='SYNC', function='syncs the deck to the tempo master',
        shift_fn='makes the deck the tempo master')
    add(id=f'{side}.tempo', section=side, type='pitch_fader', name='TEMPO fader', manual_ref='Tempo', x=X(159.8), y=260.4,
        slot={'x': X(159.8), 'y0': 226.6, 'y1': 294.0, 'w': 2.4}, travel_mm=60,
        travel=V(61.2, 'photo', GC, 'printed scale 229.6-290.8 mm; no published length'),
        cap={'w': 16.0, 'd': 9.0, 'h': 11.0, 'color': '#8e9094', 'finish': 'silver-grey with a dark centre line', 'line_color': '#202022'},
        orientation='vertical', function='deck tempo; the small LEDs at the centre line show the original tempo', conf=conf(h='est', th=2.0),
        note='cap drawn at the centre (render)')
    # deck select, shift, pad mode, encoders
    for L, pk, col in ((decks[0], 'dA', BLUE), (decks[1], 'dC', YELLOW)):
        x, y = P[pk]
        key(f'{side}.deck_{L.lower()}', side, f'DECK SELECT {L}', 'Deck select', X(x), y, 9.3, 9.05, col, cap_text=L, style='lit_full',
            function=f'assigns the deck controls to deck {L}')
    x, y = P['shift']
    key(f'{side}.shift', side, 'SHIFT', 'Shift', X(x), y, 25.5, 9.05, WHITE, cap_text='SHIFT', function='hold for the secondary functions')
    for cid, nm, pk in (('move', 'MOVE encoder (push)', 'move'), ('loop', 'LOOP encoder (push)', 'loop')):
        x, y = P[pk]
        add(id=f'{side}.{cid}', section=side, type='encoder', name=nm, manual_ref=cid.upper(), x=X(x), y=y, dia=16.0, skirt_dia=20.0, h=14.0,
            shape='round', style='encoder large metal', sublabel=cid.upper(), sublabel_gap_mm=4.0,
            function='beat jump / move the loop; push: mode' if cid == 'move' else 'loop size; push: loop on/off', conf=conf(h='est', th=2.0))
    x, y = P['hot']
    key(f'{side}.hotcues', side, 'HOTCUES', 'Pad mode', X(x), y, 20.55, 9.3, BLUE, cap_text='HOTCUES', function='pad mode: hotcues')
    x, y = P['smp']
    key(f'{side}.samples', side, 'SAMPLES', 'Pad mode', X(x), y, 20.3, 9.05, WHITE, cap_text='SAMPLES', function='pad mode: samples (remix deck)')
    # transport
    TNOTE = 'square key: dark cap 24.9 x 25.5 mm with a lit inner frame and legend, inside a light grey bezel 27.1 mm outside'
    for cid, nm, light, kw in (('cue', 'CUE', BLUE, {'cap_text': 'CUE', 'function': 'cue'}),
                               ('play', 'Play / Pause', GREEN, {'cap_icon': 'play_pause', 'function': 'play / pause'})):
        x, y = P[cid]
        key(f'{side}.{cid}', side, nm, 'Transport', X(x), y, 24.9, 25.5, light, h=4.0, hole={'w': 26.0, 'd': 26.0},
            bezel={'w': 27.1, 'd': 27.1, 'h': 2.0, 'rim_mm': 1.0, 'color': '#bfc1c5'}, corner_r=1.2, note=TNOTE, **kw)
    for r, y in enumerate(PADY):
        for ci, x in enumerate(PADX):
            k = r * 4 + ci
            add(id=f'{side}.pad{k + 1}', section=side, type='performance_pad', name=f'Pad {k + 1}', manual_ref='Pads', x=X(x), y=y, w=20.6, d=18.7, h=3.0,
                hole={'w': 22.0, 'd': 20.0}, corner_r=1.2, shape='rounded_rect', style='pad_rgb', light='RGB', photo_color=PADS[side][k],
                function='hotcue or sample slot depending on the pad mode', pad_number=k + 1,
                note='translucent white silicone when off (Gear4music secondhand photos); lit colours as on the maker top render')

# ------------------------------------------------------------------ mixer
CH = (('C', 201.47), ('A', 235.72), ('B', 270.17), ('D', 304.15))   # knob dot-ring centres (panel level)
KEYX = {'C': 201.56, 'A': 235.95, 'B': 270.07, 'D': 304.32}          # raw ON / CUE key centres
MX = {'C': 188.40, 'A': 222.52, 'B': 256.85, 'D': 291.10}
FADER_Y = {'C': 248.0, 'A': 233.0, 'B': 252.0, 'D': 211.0}           # render cap positions
for L, x in CH:
    s = f'mixer.ch_{L.lower()}'
    add(id=f'{s}.gain', section='mixer', type='knob', name=f'GAIN channel {L}', manual_ref='Channel', x=x, y=18.96, dia=13.0, skirt_dia=15.0, h=16.0,
        shape='round', style='ring', scale={'dots': 11, 'gap_mm': 1.6, 'ring_dia': 17.8}, sublabel='GAIN', sublabel_gap_mm=3.2, function='input gain',
        conf=conf(h='est', tp=0.3), note='dot ring 17.8 mm fitted on the render (centre at panel level)')
    for band, y in (('HI', 46.99), ('MID', 77.28), ('LOW', 107.51)):
        add(id=f'{s}.{band.lower()}', section='mixer', type='knob', name=f'{band} channel {L}', manual_ref='Channel', x=x, y=y, dia=14.0, skirt_dia=16.5,
            h=16.0, shape='round', style='ring', scale={'dots': 11, 'gap_mm': 1.6, 'centre_mark': True, 'ring_dia': 19.8}, sublabel=band, sublabel_gap_mm=3.0,
            function=f'EQ {band.lower()} band', conf=conf(h='est', tp=0.3))
    add(id=f'{s}.meter', section='mixer', type='led_meter', name=f'Channel meter {L}', manual_ref='Channel', x=MX[L], y=77.41,
        leds={'count': 15, 'pitch': 5.238, 'y0': 40.74, 'shape': 'rect', 'w': 1.37, 'd': 3.56, 'colors': [RED] + [YELLOW] * 3 + ['#16a8ff'] * 11, 'lit': 11},
        orientation='vertical', function='channel level, 15 segments: 1 red, 3 yellow, 11 blue', conf=conf(tp=0.3, ts=0.3))
    add(id=f'{s}.filter_fx', section='mixer', type='knob', name=f'Mixer FX / FILTER channel {L}', manual_ref='Mixer FX', x=x, y=140.67, dia=17.0,
        skirt_dia=19.5, h=16.3, shape='round', style='ring', scale={'dots': 15, 'gap_mm': 2.0, 'centre_mark': True, 'ring_dia': 24.9},
        function='amount of the selected mixer FX or filter (centre = off)', conf=conf(h='est', tp=0.3),
        note='dot ring 24.9 mm (15 dots) fitted on the render; black cap with white pointer in a silver ring')
    x2, y2 = M(KEYX[L], 164.10)
    key(f'{s}.fx_on', 'mixer', f'Mixer FX ON channel {L}', 'Mixer FX', x2, y2, 20.8, 9.3, BLUE, cap_text='ON', function='mixer FX on/off for the channel',
        cap_mark='square')
    x2, y2 = M(KEYX[L], 183.84)
    key(f'{s}.cue', 'mixer', f'CUE channel {L}', 'Channel', x2, y2, 20.3, 9.3, WHITE, cap_text='\u2229 CUE',
        function='headphone cue for the channel')
    add(id=f'{s}.fader', section='mixer', type='channel_fader', name=f'Channel fader {L}', manual_ref='Channel', x=x, y=FADER_Y[L],
        slot={'x': x, 'y0': 206.3, 'y1': 259.8, 'w': 2.4}, travel_mm=45, travel=V(46.1, 'photo', GC, 'printed scale 209.9-256.0 mm; no published length'),
        cap={'w': 20.0, 'd': 7.0, 'h': 15.0, 'color': '#1c1d20', 'finish': 'tall black block with a light grey top strip (maker front render)', 'line_color': '#d0d2d6'},
        orientation='vertical', function='channel volume (cap drawn where the render shows it)', conf=conf(h='est', th=2.0))
x2, y2 = M(287.2, 18.67)
key('mixer.ch_d.ext', 'mixer', 'EXT (channel D input)', 'Channel D', x2, y2, 9.0, 9.0, WHITE, cap_text='EXT',
    function='switches channel D to its external input (LINE IN D on the rear or MIC D on the front)')
add(id='mixer.ch_d.mic_led', section='mixer', type='led_meter', name='MIC D LED', manual_ref='Channel D', x=317.86, y=13.07,
    leds={'count': 1, 'pitch': 1, 'dia': 1.2, 'colors': [WHITE], 'lit': 1}, side_labels=[None, None], conf=conf(size='est'))
add(id='mixer.ch_d.line_led', section='mixer', type='led_meter', name='LINE LED', manual_ref='Channel D', x=318.0, y=22.1,
    leds={'count': 1, 'pitch': 1, 'dia': 1.2, 'colors': [WHITE], 'lit': 1}, conf=conf(size='est'))
# master column
for cid, nm, y, sub, fn, cm in (('master', 'MASTER level', 18.81, 'MASTER', 'master output level', False),
                                 ('booth', 'BOOTH level', 107.60, 'BOOTH', 'booth output level', False),
                                 ('cue_mix', 'Headphone cue MIX', 196.12, '\u2229 MIX', 'cue / master blend in the headphones', True),
                                 ('cue_vol', 'Headphone VOL', 226.44, '\u2229 VOL', 'headphone volume', False)):
    add(id=f'mixer.{cid}', section='mixer', type='knob', name=nm, manual_ref='Master', x=343.5, y=y, dia=14.0, skirt_dia=16.5, h=16.0, shape='round',
        style='ring', scale={'dots': 11, 'gap_mm': 1.6, 'centre_mark': cm, 'ring_dia': 19.7}, sublabel=sub, sublabel_gap_mm=3.0, function=fn,
        conf=conf(h='est', tp=0.3))
add(id='mixer.master_meter', section='mixer', type='led_meter', name='Master meter (2 x 9)', manual_ref='Master', x=343.72, y=61.71,
    leds={'count': 9, 'pitch': 5.238, 'y0': 40.74, 'columns': [337.21, 350.23], 'shape': 'rect', 'w': 1.37, 'd': 3.56,
          'colors': [RED] + [YELLOW] * 3 + ['#16a8ff'] * 5, 'lit': 6},
    orientation='vertical', function='master level L/R, 9 segments: 1 red, 3 yellow, 5 blue', conf=conf(tp=0.3, ts=0.3))
for i, (x, y, col) in enumerate(((337.76, 132.30, RED), (349.68, 132.30, GREEN), (337.76, 149.16, MBLUE), (349.68, 149.03, YELLOW)), 1):
    x2, y2 = M(x, y)
    key(f'mixer.fx_select_{i}', 'mixer', f'MIXER FX SELECT {i}', 'Mixer FX', x2, y2, 9.3, 9.3, col, cap_text=str(i),
        function=f'selects mixer FX {i} for all channels')
x2, y2 = M(343.65, 164.10)
key('mixer.filter', 'mixer', 'FILTER (mixer FX select)', 'Mixer FX', x2, y2, 20.55, 9.3, ORANGE, cap_text='FILTER', function='selects the filter as mixer FX')
add(id='mixer.crossfader', section='mixer', type='crossfader', name='Crossfader', manual_ref='Crossfader', x=252.9, y=287.75,
    slot={'y': 287.75, 'x0': 226.2, 'x1': 279.6, 'w': 2.4}, travel_mm=45, travel=V(45.6, 'photo', GC, 'printed end ticks 229.9-275.5 mm; no published length'),
    cap={'w': 6.0, 'd': 20.0, 'h': 12.0, 'color': '#1c1d20', 'finish': 'black with a light grey strip', 'line_color': '#d0d2d6'},
    orientation='horizontal', function='crossfader', conf=conf(h='est', th=2.0))

# key legends as printed on the caps: small, left-aligned (maker top render); SHIFT is a light box with dark text
LEFT = {'view': None, 'keylock': None, 'sync': None, 'shift': 'boxed', 'hotcues': None, 'samples': None, 'fx_on': 'square', 'filter': None, 'cue': None}
for c in controls:
    leaf = c['id'].split('.')[-1]
    if c['type'] == 'button' and leaf in LEFT and c.get('cap_text') and not c.get('bezel'):
        c['cap_align'] = 'left'; c['cap_text_mm'] = 2.2
        if LEFT[leaf] == 'square': c['cap_mark'] = 'square'
        if LEFT[leaf] == 'boxed': c['cap_text_style'] = 'boxed'

# ------------------------------------------------------------------ printed layer
PR = []
def pr(**p): p.setdefault('src', GC); PR.append(p); return p
deck = []
def dp(**p): p.setdefault('src', GC); deck.append(p); return p
def mirror_deck(items):
    out = []
    for p in items:
        q = json.loads(json.dumps(p)); q['id'] = q['id'].replace('deck_left', 'deck_right')
        if 'rect' in q: q['rect'] = [round(q['rect'][0] + DX, 2), q['rect'][1], round(q['rect'][2] + DX, 2), q['rect'][3]]
        if 'centre' in q: q['centre'] = [round(q['centre'][0] + DX, 2), q['centre'][1]]
        if 'x' in q and isinstance(q['x'], list): q['x'] = [round(v + DX, 2) for v in q['x']]
        out.append(q)
    return out
dp(id='deck_left.tempo_inset', kind='raised_inset', rect=[148.1, 177.2, 171.6, 299.5], r=1.0, color='#4a4844', note='warm grey tempo strip (keys, scale, fader)')
dp(id='deck_left.transport_mode_text', kind='printed_text', rect=[5.2, 37.6, 22.5, 44.6], text=['TRANSPORT', 'MODE'], align='left', text_size=1.9)
dp(id='deck_left.transport_mode_line', kind='printed_line', rect=[21.5, 47.6, 27.6, 48.3], rot_deg=-45, color='#d9dbde', note='diagonal line linking FLX and REV')
dp(id='deck_left.deck_text', kind='printed_text', rect=[80.4, 25.9, 100.4, 28.7], text='DECK A/C', text_size=2.0)
dp(id='deck_left.jog_arc_top', kind='printed_arc', centre=[90.9, 114.9], r=84.3, from_deg=-100, to_deg=-80, color='#e2e4e7', line_mm=0.5,
   note='arc printed above the jog with - and + ends')
dp(id='deck_left.jog_arc_top_minus', kind='printed_text', rect=[69.4, 29.4, 72.0, 32.0], text='\u2212', text_size=2.0)
dp(id='deck_left.jog_arc_top_plus', kind='printed_text', rect=[108.7, 29.4, 111.3, 32.0], text='+', text_size=2.0)
dp(id='deck_left.jog_arc_low', kind='printed_arc', centre=[90.9, 114.9], r=85.9, from_deg=80, to_deg=100, color='#e2e4e7', line_mm=0.5)
dp(id='deck_left.jog_arc_low_plus', kind='printed_text', rect=[69.2, 197.8, 71.8, 200.4], text='+', text_size=2.0)
dp(id='deck_left.jog_arc_low_minus', kind='printed_text', rect=[108.4, 197.8, 111.0, 200.4], text='\u2212', text_size=2.0)
dp(id='deck_left.deck_select_bar', kind='printed_box', rect=[12.0, 213.5, 37.5, 219.0], color='#47484b', text='DECK SELECT', text_color='#ffffff', text_size=1.9)
dp(id='deck_left.pad_mode_bar', kind='printed_box', rect=[70.0, 235.5, 115.0, 241.0], color='#47484b', text='PAD MODE', text_color='#ffffff', text_size=1.9)
dp(id='deck_left.tempo_text', kind='printed_text', rect=[153.8, 213.1, 165.8, 215.9], text='TEMPO', text_size=2.0)
dp(id='deck_left.tempo_minus', kind='printed_text', rect=[158.5, 220.8, 161.1, 223.2], text='\u2212', text_size=2.0)
dp(id='deck_left.tempo_plus', kind='printed_text', rect=[158.5, 301.3, 161.1, 303.7], text='+', text_size=2.0)
TT = [round(229.6 + i * 1.9125, 2) for i in range(33)]
dp(id='deck_left.tempo_ticks_l', kind='printed_lines', x=[150.9, 157.4], y_list=TT, color='#d6d8db', line_mm=0.4)
dp(id='deck_left.tempo_ticks_r', kind='printed_lines', x=[162.6, 169.2], y_list=TT, color='#d6d8db', line_mm=0.4)
dp(id='deck_left.tempo_centre', kind='printed_line', rect=[149.6, 260.1, 170.0, 260.7], color='#ff4a3a', note='red centre line with small LEDs at the ends')
for p in mirror_deck(deck):
    if p['id'] == 'deck_right.deck_text': p['text'] = 'DECK B/D'
    deck.append(p)
PR.extend(deck)
pr(id='deck_left.maker_logo', kind='brand_mark', rect=[4.5, 4.3, 75.0, 10.0], note='maker logo and product name printed top-left; leave blank')
for side, dx in (('deck_left', 0.0), ('deck_right', DX)):
    pr(id=f'{side}.jog_logo', kind='brand_mark', centre=[round(90.9 + dx, 2), 114.9], r=22.0, note='maker logo printed in the centre of the jog top')
# mixer prints
for L, x in CH:
    c = L.lower()
    pr(id=f'mixer.ch_{c}.letter', kind='printed_text', rect=[x - 2.2, 196.3, x + 2.2, 199.3], text=L, text_size=3.0)
    pr(id=f'mixer.ch_{c}.letter_bar_l', kind='printed_line', rect=[round(x - 10.6, 2), 197.3, round(x - 2.7, 2), 198.5], color='#e2e4e7')
    pr(id=f'mixer.ch_{c}.letter_bar_r', kind='printed_line', rect=[round(x + 2.7, 2), 197.3, round(x + 10.6, 2), 198.5], color='#e2e4e7')
    CT = [round(209.9 + i * 3.293, 2) for i in range(15)]
    pr(id=f'mixer.ch_{c}.fader_ticks_l', kind='printed_lines', x=[round(x - 11.2, 2), round(x - 2.4, 2)], y_list=CT, color='#d6d8db', line_mm=0.4)
    pr(id=f'mixer.ch_{c}.fader_ticks_r', kind='printed_lines', x=[round(x + 2.4, 2), round(x + 11.0, 2)], y_list=CT, color='#d6d8db', line_mm=0.4)
pr(id='mixer.channel_dividers', kind='printed_lines', x=[218.6, 253.0, 287.6], y=[39.1, 115.9], color='#d9dbde', line_mm=0.45, note='white lines between the channel strips')
pr(id='mixer.channel_dividers_low', kind='printed_lines', x=[218.6, 253.0, 287.6], y=[179.7, 259.5], color='#d9dbde', line_mm=0.45)
pr(id='mixer.fx_select_text', kind='printed_text', rect=[331.0, 139.3, 355.0, 142.1], text='FX SELECT', text_size=1.8)
pr(id='mixer.master_meter_scale', kind='printed_text', rect=[340.3, 39.0, 347.3, 84.4], text=['CLIP', '6', '3', '0', '-3', '-6', '-9', '-12', '-15'], text_size=1.5)
pr(id='mixer.mic_text', kind='printed_text', rect=[313.9, 15.1, 321.6, 17.3], text='MIC D', text_size=2.1)
pr(id='mixer.line_text', kind='printed_text', rect=[315.1, 23.9, 320.9, 26.1], text='LINE', text_size=2.1)
XT = [round(229.9 + i * 3.8, 2) for i in range(13)]
pr(id='mixer.xfader_ticks_top', kind='printed_lines', x=XT, y=[276.9, 285.5], color='#d6d8db', line_mm=0.45)
pr(id='mixer.xfader_ticks_bottom', kind='printed_lines', x=XT, y=[290.5, 299.3], color='#d6d8db', line_mm=0.45)
pr(id='mixer.xfader_arrow_l', kind='printed_icon', rect=[216.4, 286.6, 218.8, 289.0], icon='arrow_left', color='#e2e4e7')
pr(id='mixer.xfader_arrow_r', kind='printed_icon', rect=[286.3, 286.6, 288.7, 289.0], icon='arrow_right', color='#e2e4e7')
TOP_PRINTS = PR

# ------------------------------------------------------------------ faces
def Zd(dd): return round(TOPZ - dd, 2)   # depth below the top edge -> height above the desk
rear = []
def rr(**c):
    c.setdefault('surface', 'rear'); c.setdefault('src', BACK); c.setdefault('conf', {'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 1.0, 'size': 1.2}})
    c['x'] = round(W - c['x_rear_view'], 2); rear.append(c); return c
rr(id='rear.main_out_r_xlr', name='MAIN OUT R (XLR, balanced)', type='socket', manual_ref='Rear', x_rear_view=133.0, z=Zd(18.9), dia=21.0, style='xlr_male', label='R')
rr(id='rear.main_out_l_xlr', name='MAIN OUT L (XLR, balanced)', type='socket', manual_ref='Rear', x_rear_view=163.0, z=Zd(18.9), dia=21.0, style='xlr_male', label='L')
rr(id='rear.main_out_r_rca', name='MAIN OUT R (RCA)', type='socket', manual_ref='Rear', x_rear_view=192.5, z=Zd(26.5), dia=9.5, style='rca_red', label='R')
rr(id='rear.main_out_l_rca', name='MAIN OUT L (RCA)', type='socket', manual_ref='Rear', x_rear_view=208.3, z=Zd(26.5), dia=9.5, style='rca_white', label='L')
rr(id='rear.kensington', name='Kensington lock slot', type='socket', manual_ref='Rear', x_rear_view=347.6, z=Zd(27.6), w=8.0, hgt=3.5, style='kensington', label=None)
rr(id='rear.booth_out_r', name='BOOTH OUT R (6.35 mm TRS, balanced)', type='socket', manual_ref='Rear', x_rear_view=379.5, z=Zd(26.3), dia=11.0, style='jack_6_35 black', label='R')
rr(id='rear.booth_out_l', name='BOOTH OUT L (6.35 mm TRS, balanced)', type='socket', manual_ref='Rear', x_rear_view=400.0, z=Zd(26.3), dia=11.0, style='jack_6_35 black', label='L')
rr(id='rear.line_in_d_r', name='LINE IN D R (RCA)', type='socket', manual_ref='Rear', x_rear_view=430.0, z=Zd(26.3), dia=9.5, style='rca_red', label='R')
rr(id='rear.line_in_d_l', name='LINE IN D L (RCA)', type='socket', manual_ref='Rear', x_rear_view=445.0, z=Zd(26.3), dia=9.5, style='rca_white', label='L')
rr(id='rear.ios', name='iOS (USB-A, for an iPad / iPhone)', type='socket', manual_ref='Rear', x_rear_view=476.9, z=Zd(28.5), opening={'w': 12.5, 'hgt': 4.8}, style='usb_a', label='iOS')
rr(id='rear.usb', name='USB (USB-B, to the computer)', type='socket', manual_ref='Rear', x_rear_view=500.6, z=Zd(26.4), opening={'w': 8.5, 'hgt': 7.8}, style='usb_b orange', label='USB')
rr(id='rear.dc_in', name='Power supply socket (DC 12 V 2 A on the unit; the render prints 15 V 1.2 A)', type='socket', manual_ref='Rear', x_rear_view=524.1,
   z=Zd(25.75), dia=7.0, style='dc', label='12V 2A',
   label_conflict='real unit (Gear4music 535606): "12V \u2393 2A"; maker render (Serato back): "15V \u2393 1.2A"; NI specs quote the headphone level "with 12V PSU"')
REAR_HOLES = [{'x_rear_view': 234.3, 'x': round(W - 234.3, 2), 'z': Zd(20.75), 'dia': 8.5, 'note': 'round recessed hole (screw or stand fixing), purpose not documented'},
              {'x_rear_view': 308.8, 'x': round(W - 308.8, 2), 'z': Zd(21.25), 'dia': 8.5, 'note': 'round recessed hole (screw or stand fixing), purpose not documented'}]
REAR_PRINTS = [
    {'kind': 'brand_mark', 'rect_xz_rear_view': [4.0, 12.0, 45.0, 42.0], 'note': 'maker logo at the left of the rear seen from behind'},
    {'kind': 'printed_box', 'rect_xz_rear_view': [187.0, 32.5, 214.5, 37.5], 'color': '#56575b', 'text': 'MAIN OUT'},
    {'kind': 'printed_box', 'rect_xz_rear_view': [373.8, 32.5, 405.0, 37.5], 'color': '#56575b', 'text': 'BOOTH OUT'},
    {'kind': 'printed_box', 'rect_xz_rear_view': [423.8, 32.5, 450.0, 37.5], 'color': '#56575b', 'text': 'LINE IN D'},
]
for u, t in ((133.0, 'R'), (163.0, 'L')): REAR_PRINTS.append({'x_rear_view': u, 'x': round(W - u, 2), 'z': Zd(5.8), 'text': t})
for u, t in ((192.5, 'R'), (208.3, 'L'), (379.5, 'R'), (400.0, 'L'), (430.0, 'R'), (445.0, 'L')):
    REAR_PRINTS.append({'x_rear_view': u, 'x': round(W - u, 2), 'z': Zd(16.5), 'text': t})
for u, t in ((477.5, 'iOS'), (502.0, 'USB'), (525.0, '12V \u2393 2A')):
    REAR_PRINTS.append({'x_rear_view': u, 'x': round(W - u, 2), 'z': Zd(10.0), 'text': t})
for c in rear: c['print_label'] = False

front = []
def ff(**c):
    c.setdefault('surface', 'front'); c.setdefault('src', FRONTI); c.setdefault('conf', {'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 1.0, 'size': 1.2}})
    front.append(c); return c
ff(id='front.mic_d', name='MIC D (XLR / 6.35 mm combo)', type='socket', manual_ref='Front', x=303.0, z=Zd(19.1), dia=22.6, style='combo', label=None,
   note='combo socket with two fixing screws (top-left, bottom-right)')
ff(id='front.phones_3_5', name='PHONES OUT 3.5 mm', type='socket', manual_ref='Front', x=333.1, z=Zd(23.7), dia=7.9, protrude=0.5, style='jack_3_5', label=None)
ff(id='front.phones_6_35', name='PHONES OUT 6.35 mm', type='socket', manual_ref='Front', x=353.3, z=Zd(23.7), dia=11.0, style='jack_6_35 black', label=None)
FRONT_PRINTS = [
    {'kind': 'brand_mark', 'rect_xz': [12.0, 15.0, 143.0, 38.0], 'note': 'large maker wordmark with logo on the front, left'},
    {'x': 284.1, 'z': Zd(12.7), 'text': 'MIC D'},
    {'kind': 'printed_box', 'rect_xz': [329.7, 29.9, 359.3, 34.4], 'color': '#3a3b3e', 'text': '\u2229 PHONES OUT'},
]
END_PRINTS = [{'kind': 'brand_mark', 'rect_yz': [110.0, 16.0, 200.0, 32.0], 'note': 'maker wordmark on the left end face (Gear4music 535592); none seen on the right end'}]
END_ARCH = {'y0': 38.0, 'y1': 270.0, 'apex_z': 14.0, 'c': 'est', 'src': REAL_34,
            'note': 'each end face has a wide shallow arch cut into its lower edge, so the unit stands on four corner "legs" (Gear4music 535592, GC 03/04); '
                    'span and apex height estimated from the oblique photos, +-10 mm'}

# ------------------------------------------------------------------ assemble
def main(sources_path, out):
    sources = json.load(open(sources_path))
    ref_files = [{k: s.get(k) for k in ('file', 'url', 'page_url', 'kind', 'view', 'source_type', 'owner', 'pixels', 'notes')} for s in sources if s.get('file')]
    ref_links = [{k: s.get(k) for k in ('url', 'page_url', 'kind', 'owner', 'notes')} for s in sources if not s.get('file')]
    ref_links += [{'url': 'local: raw/diagrams/extracted_s3-manual_p10_overview-top_2641x1614.png', 'page_url': None, 'kind': 'check', 'owner': 'us',
                   'notes': 'the manual (0120) top overview is a raster copy of the maker top render; no vector drawing exists'}]
    d = {
        'schema_version': '1.1', 'id': 'traktor-kontrol-s3', 'generated': datetime.date.today().isoformat(),
        'identity': {'brand': 'Native Instruments', 'model': 'Traktor Kontrol S3', 'maker': 'Native Instruments GmbH, Berlin, Germany',
                     'category': 'controller', 'decks': 4, 'physical_decks': 2, 'mixer_channels': 4,
                     'year_released': V(2019, '3p', DJTT, 'DJ TechTools launch article 2019-10-16: pre-order, shipping November'),
                     'status': V('discontinued', '3p', 'raw/pages/ni-current-s3-url-redirect-to-collection.txt', 'the maker product URL now redirects to the controller collection'),
                     'software': [V('Traktor Pro 3 (included)', 'pub', CMP), V('Traktor DJ 2 (iPad / iPhone via the iOS port)', 'pub', SPEC),
                                  V('Traktor Pro 4', 'mem', None, 'listed in the batch entry; no saved page confirms it'),
                                  V('Mixxx (community mapping, runs on USB bus power)', '3p', MIXXX), V('Serato DJ Pro / Lite support', '3p', 'raw/pages/serato-hardware-s3.txt')],
                     'item_no': None,
                     'variants': {'note': 'No colour or edition variants are named in the task or in any saved page.', 'known': []},
                     'naming': 'Show as "in the style of a 4-channel DJ controller"; never with the maker or model name, and never as affiliated.',
                     'type_line': V('Essential 4-Channel DJ Controller', 'pub', CMP)},
        'coordinate_system': {
            'units': 'mm', 'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ',
            'front_panel': 'x as on top (from the unit\'s left), z up from the desk',
            'rear_panel': 'x in the unit frame (mirrored when seen from behind); x_rear_view is from the viewer\'s left when looking at the back; z up from the desk',
            'left_panel': 'y as on top, z up from the desk', 'right_panel': 'y as on top, z up from the desk',
            'heights': f'h is height above the top face; the top face is {TOPZ} mm above the desk',
            'note': 'All I/O is on the front and rear faces; the end faces carry a wordmark (left) and an arched cut-out.'},
        'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party (review, dealer)',
                            'drw': 'measured on a maker vector drawing (none exists for this unit)',
                            'photo': 'measured by us on the maker top render (Guitar Center 2000 px copy) or a rectified maker render / real photo, scaled so the top face is the published 544 mm wide',
                            'est': 'estimate', 'mem': 'model memory, not checked'},
        'body': {
            'published': {'width_mm': V(544, 'pub', CMP, '54.4 cm'), 'depth_mm': V(316, 'pub', CMP, '31.6 cm'), 'height_mm': V(61.3, 'pub', CMP, '6.13 cm'),
                          'weight_kg': V(3.23, 'pub', CMP),
                          'side_by_side': [V('544 x 316 x 61.3 mm, 3.23 kg', 'pub', CMP), V('544 x 316 x 61.3 mm, 3.23 kg (shipping 4.30 kg)', '3p', KORN),
                                           V('540 x 360 x 66 mm (21.2 x 14.2 x 2.6 in), 3.23 kg / 7.12 lb', '3p', G4M),
                                           V('540 x 360 x 66 mm, 3.23 kg', '3p', MUZ),
                                           V('53.34 x 31.19 x 6.1 cm, 9.3 lb / 4.218 kg', '3p', DJTTS, 'probably a shipping weight'),
                                           V('533 x 312 x 61 mm, 7.1 lb', '3p', HDS, 'dimension graphic in the review')],
                          'conflicts': ['Dimensions: the maker gives 544 x 316 x 61.3 mm; Gear4music and Muziker give 540 x 360 x 66 mm (probably the box or a rounded figure); DJTT store 533.4 x 311.9 x 61 mm; Home DJ Studio 533 x 312 x 61 mm. Recorded side by side, the model uses the maker width.',
                                        'Depth: every top image gives a top-face aspect of 1.765-1.774 (Serato 1.7747, GC 1.770, manual p.10 about 1.766). At 544 mm width the top face is 307 mm deep, 9 mm less than the published 316 mm. The published depth probably includes the rear sockets and the front combo socket (each stands out a few mm) or the base flare; both are kept, the model uses 307.',
                                        'Weight: 3.23 kg (maker, Musikhaus Korn, Gear4music, Muziker); 9.3 lb / 4.2 kg (DJTT store, probably shipping).',
                                        'Audio: 24 bit, 44.1 / 48 kHz (maker specifications page); 24 bit / 96 kHz in the S3 column of the maker compare page (its columns are hard to read in the saved text).',
                                        'Power label: 12 V 2 A on the real unit (Gear4music 535606) vs 15 V 1.2 A on the maker back render.',
                                        'Height: top face 45.0 mm (rear render) + knobs about 16.3 mm = 61.3 mm (published).']},
            'measured': {
                'top_face_width_mm': V(544.0, 'pub', CMP, 'the top images are scaled to this'),
                'top_face_depth_mm': V(307.0, 'photo', GC, 'aspect 1.770 on GC 00 (307.4), 1.7747 on Serato (306.6), about 308 on the manual p.10 copy'),
                'top_face_above_desk_mm': V(TOPZ, 'photo', BACK, 'rear face 41.5 mm + recessed base 3.5 mm on the straight back render (2.89 px per mm)'),
                'rear_face_height_mm': V(41.5, 'photo', BACK), 'base_recess_mm': V(3.5, 'photo', BACK, 'dark recessed strip along the rear between the end legs'),
                'checks': ['Serato top render (1800 x 1200, unit 1572 x 886 px) and GC 00 (2000 x 2000) give the same positions within 0.2 mm: they are one maker render, not independent.',
                           'Panel-level parts used as measured: LED ring centres 90.9 / 453.2 (GC) vs 90.90 / 453.26 (Serato).',
                           'Raised parts are pushed outward by the render perspective: jog metal tops 3.3-3.6 mm out (k 0.019); keys and pads 0.3-0.6 mm (k 0.0024); removed per part.',
                           'Real straight-down photo (Gear4music 535591, rectified on its corners) as an independent check: see verification/.']},
            'silhouette_top': {'shape': 'rectangle with small rounded corners', 'corner_radius_mm': V(3.0, 'est', REAL_TOP), 'outline_mm': [[0, 0], [W, 0], [W, D], [0, D]],
                               'extras': 'plain slab; nothing sticks out of the ends. The ends have an arched cut-out in their lower edge.'},
            'modules': [
                {'id': 'deck_left', 'rect': [0, 0, 181.1, D], 'color': '#2b2b2d', 'note': 'deck plate. Module colours are render-tuned (about 0.7x the sampled #3a3a3a mid value; the render has a rear-to-front light gradient #575757 -> #2d2d2d)'},
                {'id': 'mixer_main', 'rect': [181.1, 0, 324.4, 122.7], 'color': '#2b2b2d', 'note': 'gain / EQ / meter plate'},
                {'id': 'mixer_master', 'rect': [324.4, 0, 363.1, 122.7], 'color': '#2b2b2d'},
                {'id': 'mixer_fx', 'rect': [181.1, 122.7, 324.4, 175.5], 'color': '#54514c', 'note': 'warm grey mixer FX band (sampled #625e58)'},
                {'id': 'mixer_fx_select', 'rect': [324.4, 122.7, 363.1, 175.5], 'color': '#54514c'},
                {'id': 'mixer_faders', 'rect': [181.1, 175.5, 324.4, D], 'color': '#2a2a2c'},
                {'id': 'mixer_master_low', 'rect': [324.4, 175.5, 363.1, D], 'color': '#2a2a2c'},
                {'id': 'deck_right', 'rect': [363.1, 0, W, D], 'color': '#2b2b2d', 'note': 'the right deck is the left deck moved 362.3 mm right, not mirrored'}],
            'seams': [{'x': 181.1, 'y0': 0.5, 'y1': D - 0.5, 'width_mm': 0.6, 'c': 'photo', 'src': GC}, {'x': 363.1, 'y0': 0.5, 'y1': D - 0.5, 'width_mm': 0.6, 'c': 'photo', 'src': GC},
                      {'x': 324.4, 'y0': 0.5, 'y1': D - 0.5, 'width_mm': 0.6, 'c': 'photo', 'src': GC},
                      {'y': 122.7, 'x0': 181.1, 'x1': 363.1, 'width_mm': 0.5, 'c': 'photo', 'src': GC}, {'y': 175.5, 'x0': 181.1, 'x1': 363.1, 'width_mm': 0.5, 'c': 'photo', 'src': GC}],
            'end_caps': None,
            'end_arch': END_ARCH,
            'front_fascia': {'print': 'large maker wordmark at the left of the front face; MIC D text and a PHONES OUT label bar', 'controls': [c['id'] for c in front]},
            'feet': {'count': 4, 'shape': 'the end legs stand on the desk; small rubber pads assumed under the four corners', 'size_mm': V([20.0, 12.0], 'est', None, 'no underside image found'),
                     'height_mm': V(1.0, 'est', BACK, 'the end legs reach the desk in the back render; any pad is under 1.5 mm'),
                     'centres_mm': [{'x': 14.0, 'y': 20.0}, {'x': 530.0, 'y': 20.0}, {'x': 14.0, 'y': 287.0}, {'x': 530.0, 'y': 287.0}],
                     'conf': {'pos': 'est', 'tol_mm': {'pos': 15.0}}, 'src': None},
            'underside': {'note': 'no underside photo in any saved source (raw/NOT-FOUND.md)'},
            'side_insets': [],
            'engine': {'body_color': '#1c1c1e', 'face_color': '#18181a', 'top_color': '#2b2b2d', 'legend_color': '#e6e7ea', 'legend_dim_color': '#a6a8ad',
                       'top_roughness': 0.72, 'body_roughness': 0.78},
            'top_plate_finish': 'matte dark grey plates, warm grey mixer FX band and tempo strips, white legends'},
        'materials': [
            {'part': 'housing (shell)', 'material': V('plastic', 'est', REAL_34), 'finish': 'matte black', 'color': '#1c1c1e'},
            {'part': 'top plates', 'material': V('plastic plates', 'est', None, 'separate plates with visible seams'), 'finish': 'matte dark grey', 'color': '#3a3a3a'},
            {'part': 'mixer FX band and tempo strips', 'material': V('plastic, warm grey', 'photo', GC), 'finish': 'satin warm grey', 'color': '#625e58'},
            {'part': 'jog top', 'material': V('metal-look top', 'photo', REAL_34, 'brushed silver with a printed logo; material not published'), 'finish': 'brushed silver', 'color': '#b8babe'},
            {'part': 'jog rim', 'material': V('plastic or rubberised', 'est', None), 'finish': 'black, ribbed', 'color': '#1b1b1d'},
            {'part': 'knobs', 'material': V('plastic', 'photo', GC), 'finish': 'black ribbed caps with a white pointer; mixer FX knobs in silver rings', 'color': '#18191b'},
            {'part': 'encoders', 'material': V('knurled silver ring, dark cap', 'photo', GC), 'finish': 'knurled', 'color': '#9a9ca0'},
            {'part': 'pads', 'material': V('silicone, translucent', 'photo', 'raw/photos-retailer/gear4music-secondhand_1269403-1200.jpg'), 'finish': 'white when off, RGB lit', 'color': '#f4f4f6'},
            {'part': 'keys', 'material': V('plastic caps with lit frames and legends', 'photo', GC), 'finish': 'dark grey; light grey frames when unlit (real photos)', 'color': '#1e1e20'},
            {'part': 'fader caps', 'material': V('plastic', 'est', None), 'finish': 'black with a light strip; tempo cap silver-grey', 'color': '#1c1d20'}],
        'specs': {
            'release': V('2019-10 (announced), shipping November 2019', '3p', DJTT),
            'price': [V('US$649 / GBP 499 / EUR 599 at launch', '3p', DJTT)],
            'software': [V('Traktor Pro 3 (included)', 'pub', CMP), V('Traktor DJ 2 on iPad / iPhone via the iOS port', 'pub', SPEC)],
            'decks': V('4 software decks on 2 physical decks (deck select A/C, B/D)', 'pub', MAN), 'channels': 4,
            'jog': {'size_in': V('4.7 in', 'pub', SUP, 'NI support compare table'), 'led_ring': V('jog LED ring', 'pub', SUP),
                    'top_diameter_mm': V(118.0, 'photo', GC, 'metal top after perspective; 120.2 mm raw on the render'),
                    'outer_diameter_mm': [V(141.0, 'photo', GC, 'rim at the panel'), V('14 cm', '3p', KORN, 'also Muziker, Stars Music; Gear4music: 5.5 in')]},
            'pads': V('16 RGB pads (8 per deck)', 'pub', CMP),
            'faders': {'channel_mm': V(46.1, 'photo', GC, 'printed scale'), 'crossfader_mm': V(45.6, 'photo', GC, 'printed scale'), 'tempo_mm': V(61.2, 'photo', GC, 'printed scale')},
            'meters': V('channel meters 15 segments, master 9 segments', 'pub', SUP),
            'fx': V('Mixer FX per channel (knob + ON) with 4 selectable effects + filter', 'pub', MAN),
            'audio': {'interface': [V('24 bit, 44.1 / 48 kHz', 'pub', SPEC), V('24 bit / 96 kHz', 'pub', CMP, 'compare page, S3 column (column alignment in the saved text uncertain)')],
                      'channels': V('4 out / 2 in', 'pub', SPEC),
                      'inputs': V('LINE IN D (RCA, rear) and MIC D (XLR / TRS combo, front), both on channel D', 'pub', SPEC),
                      'outputs': V('MAIN XLR + RCA, BOOTH 6.35 mm TRS, headphones 3.5 + 6.35 mm', 'pub', SPEC),
                      'main_out_xlr': {'level': V('18.7 dBu', 'pub', SPEC), 'thd_n': V('0.001 %', 'pub', SPEC), 'dynamic_range_db': V(111, 'pub', SPEC)},
                      'booth_out': {'level': V('18.7 dBu', 'pub', SPEC), 'thd_n': V('0.009 %', 'pub', SPEC), 'dynamic_range_db': V(111, 'pub', SPEC)},
                      'main_out_rca': {'level': V('+12.8 dBu', 'pub', SPEC), 'thd_n': V('0.0009 %', 'pub', SPEC), 'dynamic_range_db': V(110, 'pub', SPEC)},
                      'headphones_12v_psu': {'level': V('7.7 dBu @ 32 Ohm', 'pub', SPEC), 'dynamic_range_db': V(109, 'pub', SPEC)},
                      'headphones_usb_power': {'level': V('-16.5 dBu @ 32 Ohm', 'pub', SPEC), 'dynamic_range_db': V(85, 'pub', SPEC)},
                      'line_in': {'level': V('+13 dBu', 'pub', SPEC), 'thd_n': V('0.002 %', 'pub', SPEC), 'dynamic_range_db': V(105, 'pub', SPEC)},
                      'mic_in': {'level': V('-10 dBu', 'pub', SPEC), 'thd_n': V('0.002 %', 'pub', SPEC), 'dynamic_range_db': V(97, 'pub', SPEC)}},
            'drivers': V('Core Audio, WASAPI, ASIO, DirectSound', 'pub', SPEC),
            'system_requirements': V('macOS 10.12-10.14 or Windows 10 1803+ (64 bit), Intel Core i5, 4 GB RAM', 'pub', SPEC),
            'power': {'usb_bus_powered': V('runs on USB bus power; the power supply raises LED brightness and headphone level', '3p', MIXXX),
                      'rating': [V('12 V DC, 2 A', 'photo', REAL_REAR, 'rear label on a real unit'), V('15 V DC, 1.2 A', 'photo', BACK, 'rear label on the maker render')]},
            'usb': V('USB-B to the computer plus a USB-A "iOS" port for an iPad / iPhone', 'photo', BACK, 'rear labels USB and iOS; the maker setup examples name Traktor DJ 2 on iPad')},
        'io': [{'panel': c['surface'], 'id': c['id'], 'type': c['style'], 'role': c['name'], 'count': 1} for c in rear + front],
        'top_panel': {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': TOP_PRINTS,
                      'print_source': 'legends are drawn by the engine from this record (our own text, white on the dark plates); brand_mark zones stay blank'},
        'left_panel': {'size_mm': [D, TOPZ], 'controls': [], 'prints': END_PRINTS, 'arch': END_ARCH},
        'right_panel': {'size_mm': [D, TOPZ], 'controls': [], 'prints': [], 'arch': END_ARCH},
        'front_panel': {'controls': front, 'prints': FRONT_PRINTS},
        'rear_panel': {'controls': rear, 'prints': REAR_PRINTS, 'holes': REAR_HOLES},
        'internals': {
            'known': ['USB audio interface, 4 out / 2 in, 24 bit (maker specifications).',
                      'Runs on USB bus power; the optional supply raises LED brightness and the headphone level (Mixxx manual; maker headphone figures for 12 V PSU and USB power).',
                      'iOS port (USB-A) for Traktor DJ 2 on iPad / iPhone (maker).'],
            'not_known': ['board layout and chip set', 'fader, pot and encoder part numbers', 'jog sensor type', 'internal bracing'],
            'photos': [],
            'note': 'No teardown, service manual, exploded view or FCC internal photos were found (raw/NOT-FOUND.md); the NI community spare-parts thread names no parts.'},
        'models_3d': {'exact': None, 'nearest': [{'where': 'MakerWorld', 'what': 'a printable stand for this unit, not the unit', 'used': False}],
                      'searched': ['Sketchfab API', 'CGTrader', 'TurboSquid', 'GrabCAD', 'Thingiverse', 'Printables', 'Thangs', 'MakerWorld (download run, raw/NOT-FOUND.md)'],
                      'note': 'nothing downloaded, imported or traced. Our model is procedural from this dossier.'},
        'reference_files': ref_files, 'reference_links': ref_links,
        'gaps': [
            'No vector drawing: the manual top overview is a raster copy of the maker render; positions are measured on the 2000 px copy at 3.65 px per mm (about +-0.4 mm, raised parts +-0.6 mm after the perspective correction).',
            'Published depth 316 mm vs the 307 mm top face that every top image gives at the published width.',
            'Heights are estimates from the straight back render and the published 61.3 mm height (knobs, jog, encoders, fader caps about +-2 mm).',
            'No underside image: feet and their positions are estimates.',
            'End-face arch cut-out measured only roughly from oblique photos (+-10 mm).',
            'Power rating differs between the real unit (12 V 2 A) and the maker render (15 V 1.2 A).',
            'Lit colours of keys, pads and the jog ring are as rendered by the maker; in use the software sets them; unpowered the pads are white and the key frames light grey.',
            'No teardown, service manual, schematic, spare parts or FCC photos: internals are function level only.',
            'Front and rear socket positions come from maker renders at 2.9-3.6 px per mm, +-1 mm.']}
    for c in controls + front + rear:
        for k in [k for k, v in c.items() if v is None]: del c[k]
    for p in TOP_PRINTS:
        for k in [k for k, v in p.items() if v is None]: del p[k]
    json.dump(d, open(f'{out}/dossier.json', 'w'), indent=1, ensure_ascii=False)
    n = {}
    for c in controls: n[c['section']] = n.get(c['section'], 0) + 1
    print('top', len(controls), n, 'front', len(front), 'rear', len(rear), 'prints', len(TOP_PRINTS), 'refs', len(ref_files), len(ref_links))

if __name__ == '__main__': main(sys.argv[1], sys.argv[2])
