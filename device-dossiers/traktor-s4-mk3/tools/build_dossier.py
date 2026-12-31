"""Build the dossier.json for the 4-channel controller with haptic jog wheels (traktor-s4-mk3).

usage: python3 -I tools/build_dossier.py <raw/sources.json> <out dir>

Positions were measured on the maker's RASTER top-panel drawing (manual 07/2019 p.22, 2235x1502 px; the PDF
holds no vector paths, see work/vector-scan.txt). The drawing was rectified to panel mm with a homography on
the four top-face corners (tools/rectify.py) and scaled so the top face is the published 542 mm wide
(4.12 px per mm). Circles were fitted with tools/ringfit.py and tools/hough.py, keys and pads with
tools/rects.py and tools/blobs.py, everything else read off mm grids (tools/grid.py). Each value was
cross-checked on the maker's top render (ni-presskit_rendering-3, rectified the same way) and on a real
straight-down photo (bonedo_13). Heights come from the maker's straight rear render (rendering-6).
"""
import json, sys, datetime

MAN = 'raw/diagrams/ni-manual0719_p22_top-panel-overview_2235x1502.png'
R3 = 'raw/photos-official/ni-presskit_rendering-3.png'
R6 = 'raw/photos-official/ni-presskit_rendering-6.png'
REAL = 'raw/photos-other/bonedo_13_Traktor_Kontrol_S4_Mk3.jpg'
FRONT = 'raw/diagrams/ni-manual0719_p33_front-panel_3204x361.png'
REAR = 'raw/diagrams/ni-manual0719_p33_rear-panel_3204x356.png'
UNDER = 'raw/photos-retailer/thomann_13630096_800.jpg'
SPEC = 'raw/pages/ni-product-specifications-wayback2021.txt'
CMP = 'raw/pages/ni-product-compare-wayback2021.txt'
FAQ = 'raw/pages/ni-product-faq-wayback2021.txt'
BON = 'raw/pages/review-bonedo.txt'
MTXT = 'raw/manuals/NI_TRAKTOR_KONTROL_S4_MK3_Manual_English_0719.pdf'
W, D = 542.0, 331.2      # top face; depth from the drawing's aspect (1.636) at the published width
DX = 360.8               # right deck = left deck moved right, not mirrored
TOPZ = 44.1              # top face above the desk (shell face 42.1 + feet 2.0)

BLUE, ORANGE, RED, GREEN, WHITE, GOLD, YELLOW = '#1f9bff', '#ff9a1e', '#ff3030', '#2fd35a', '#e8e8ea', '#c9a03c', '#ffd23a'

def V(v, c, src=None, note=None):
    d = {'v': v, 'c': c, 'src': src}
    if note: d['note'] = note
    return d

def conf(pos='photo', size='photo', h='est', tp=0.5, ts=0.6, th=2.0):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}

controls = []
def add(**c):
    c.setdefault('surface', 'top'); c.setdefault('conf', conf()); c.setdefault('src', MAN)
    controls.append(c); return c

def key(cid, sec, name, ref, x, y, w, d, light, cap_text=None, cap_icon=None, style='legend', h=2.5, hole=None, **kw):
    return add(id=cid, section=sec, type='button', name=name, manual_ref=ref, x=round(x, 2), y=round(y, 2), w=w, d=d, h=h,
               hole=hole or {'w': round(w + 1.2, 2), 'd': round(d + 1.2, 2)}, corner_r=kw.pop('corner_r', 1.0), shape='rounded_rect', style=style,
               light=light, cap_text=cap_text, cap_icon=cap_icon, cap_color=kw.pop('cap_color', '#29292b'), **kw)

# ------------------------------------------------------------------ decks
PADS = {'deck_left': ['#f4f4f6', GREEN, BLUE, GREEN, GREEN, BLUE, BLUE, BLUE],
        'deck_right': ['#f4f4f6', BLUE, GREEN, BLUE, BLUE, GREEN, BLUE, GREEN]}
for side, dx, n, decks in (('deck_left', 0.0, 1, ('A', 'C')), ('deck_right', DX, 2, ('B', 'D'))):
    X = lambda x: round(x + dx, 2)
    # FX unit: 4 knobs and 4 ON keys on a warm grey inset
    for k, x in enumerate((23.15, 53.19, 83.27, 113.32), 1):
        add(id=f'{side}.fx_knob{k}', section=side, type='knob', name=f'FX Unit {n} knob {k}', manual_ref=f'FX Unit {k}', x=X(x), y=24.93,
            dia=13.6, ring_dia_outline=16.0, h=16.0, shape='round', style='ring',
            scale={'dots': 11, 'gap_mm': 3.0}, function=f'adjusts effect parameter {k} of FX Unit {n} in the software',
            note='drawn outline 16.0 mm = black ribbed cap 13.6 mm on a 16.0 mm silver ring')
    for k, x in enumerate((23.5, 53.5, 83.5, 113.5), 1):
        key(f'{side}.fx_on{k}', side, f'FX Unit {n} ON {k}', f'FX Unit {k + 4}', X(x), 43.25, 21.5, 7.5, WHITE, cap_text='ON',
            hole={'w': 23.0, 'd': 9.0}, function=f'enables or disables effect {k} of FX Unit {n}', cap_print='small filled square then ON, top-left')
    # browse column
    key(f'{side}.preview', side, 'Preview Player', 'Browse 5', X(140.7), 16.25, 7.5, 7.5, BLUE, cap_icon='play', hole={'w': 9.75, 'd': 8.75},
        function='loads the selected track into the Preview Player')
    key(f'{side}.star', side, 'Star (favourites)', 'Browse 4', X(140.7), 29.75, 7.5, 7.5, BLUE, cap_text='\u2605', hole={'w': 9.75, 'd': 8.75},
        function='switches the browser to the Favourites')
    key(f'{side}.prep_list', side, 'Preparation List', 'Browse 3', X(140.7), 43.25, 7.5, 7.5, BLUE, cap_text='\u2261', hole={'w': 9.75, 'd': 9.25},
        function='adds the selected track to the Preparation list')
    add(id=f'{side}.browse', section=side, type='encoder', name='Browse encoder (push)', manual_ref='Browse 1', x=X(160.94), y=22.67, dia=19.0, skirt_dia=21.0,
        h=13.5, shape='round', style='encoder_large', function='turn: select a track in the Track List; push: load it into the deck',
        conf=conf(h='est', th=1.5), note='drawn outline 21.0 mm; knurled black cap, no pointer')
    key(f'{side}.view', side, 'VIEW', 'Browse 2', X(161.12), 43.25, 19.75, 7.5, BLUE, cap_text='VIEW', hole={'w': 21.0, 'd': 8.75},
        function='toggles the full-screen browser view')
    # transport mode (round red keys) and the jog
    for cid, nm, x, y, ref, fn in (('flx', 'FLX (Flux mode)', 29.95, 64.70, '18', 'Flux mode on/off: playback continues in the background'),
                                    ('rev', 'REV (Reverse)', 17.50, 79.17, '17', 'plays the track backwards while held (with Flux)')):
        add(id=f'{side}.{cid}', section=side, type='button', name=nm, manual_ref=ref, x=X(x), y=y, dia=9.5, h=2.5, hole_dia=11.0, shape='round',
            style='transport', light=RED, cap_text=cid.upper(), function=fn, bezel_ring={'r0': 5.5, 'r1': 7.0, 'color': '#141416'})
    add(id=f'{side}.jog', section=side, type='jog_wheel', name='Motorised (haptic) jog wheel with metal top and outer LED ring', manual_ref='2',
        x=X(90.38), y=128.5, dia=140.0, top_dia=117.7, recess_dia=155.0, h=14.5, shape='round', style='jog_metal_top motorised',
        top_finish='metal', top_color='#8e9094', rim_color='#3a3a3c', rim_ribs=96, ring_count=1,
        top_ring={'inner_dia': 116.2, 'outer_dia': 119.0, 'color': '#d8dade'},
        led_ring_arc={'inner_dia': 142.6, 'outer_dia': 149.4, 'dim_color': '#0c121a', 'color': BLUE, 'from_deg': 141, 'to_deg': 203,
                      'note': 'RGB LED ring in the gap around the jog: blue for decks A/B, orange for C/D (bonedo); lit arc as on the maker top render'},
        knurl={'count': 150, 'r0': 59.6, 'r1': 69.2, 'angle_deg': 32, 'note': 'rubberised rim with slanted knurl grooves (photos)'},
        brushed_top=True, centre_logo={'dia': 44.5, 'note': 'maker logo printed in the centre of the metal top: brand_mark, left blank'},
        profile='brushed metal top 117.7 mm sits about 14.5 mm above the panel; a rubberised, knurled rim runs down to 140 mm at the panel; '
                'the rim stands in a 155 mm dark recess that holds the LED ring (142.6-149.4 mm)',
        function='Jog mode: nudge and scratch; TT mode: the wheel is driven by a motor and turns like a platter; Grid mode: adjust the beat grid',
        conf=conf(size='photo', h='est', th=2.0),
        size_check='metal top 117.7 mm on the drawing; bonedo: top surface 12 cm (-1.9 %)')
    for cid, nm, x, y, txt in (('grid', 'GRID (haptic beat-grid mode)', 12.11, 168.19, 'GRID'), ('tt', 'TT (turntable mode)', 22.52, 184.29, 'TT'),
                               ('jog_mode', 'JOG (jog mode)', 36.10, 197.73, 'JOG')):
        add(id=f'{side}.{cid}', section=side, type='button', name=nm, manual_ref={'grid': '13', 'tt': '12', 'jog_mode': '11'}[cid], x=X(x), y=y, dia=9.5, h=2.5,
            hole_dia=11.0, shape='round', style='transport', light=BLUE, cap_text=txt, function=f'switches the jog to {txt} mode (hold and turn: tension)',
            bezel_ring={'r0': 5.5, 'r1': 7.0, 'color': '#141416'})
    # tempo strip
    key(f'{side}.master', side, 'MASTER (Reset)', '3', X(161.0), 191.9, 19.5, 8.0, BLUE, cap_text='MASTER\nReset', hole={'w': 21.0, 'd': 9.5},
        function='makes this deck the tempo master', shift_fn='reset tempo')
    key(f'{side}.sync', side, 'SYNC (Lock)', '4', X(161.0), 204.75, 19.5, 7.5, BLUE, cap_text='SYNC\nLock', hole={'w': 21.0, 'd': 9.0},
        function='syncs the deck to the tempo master', shift_fn='key lock')
    add(id=f'{side}.tempo', section=side, type='pitch_fader', name='TEMPO fader', manual_ref='5', x=X(161.0), y=268.3,
        slot={'x': X(161.0), 'y0': 224.5, 'y1': 311.5, 'w': 2.6}, travel_mm=80, travel=V(80, 'photo', MAN, 'printed scale 228.0-308.2 mm = 80.2 mm; no published length'),
        cap={'w': 16.2, 'd': 14.6, 'h': 12.0, 'color': '#1e1f22', 'finish': 'black, ribbed sides, white centre line', 'line_color': '#e8e8ea'},
        scale={'note': 'drawn as printed_lines (41 ticks, 2 mm pitch, bold ends and centre)'}, orientation='vertical', light=BLUE,
        function='adjusts the deck tempo; LED beside it lights blue at the original tempo, red when locked', conf=conf(h='est', th=2.0))
    add(id=f'{side}.tempo_led', section=side, type='led_meter', name='Tempo centre LED', manual_ref='5', x=X(147.6), y=268.3,
        leds={'count': 1, 'pitch': 1, 'dia': 1.3, 'colors': [BLUE], 'lit': 1}, orientation='vertical', conf=conf(size='est'))
    # display panel: deck select, shift, move/loop encoders, screen
    key(f'{side}.deck_{decks[0].lower()}', side, f'DECK SELECT {decks[0]}', '10', X(17.38), 224.6, 8.75, 8.75, BLUE, cap_text=decks[0], style='lit_full',
        hole={'w': 9.75, 'd': 9.75}, function=f'assigns the deck controls to deck {decks[0]}')
    key(f'{side}.deck_{decks[1].lower()}', side, f'DECK SELECT {decks[1]}', '10', X(31.38), 224.6, 8.75, 8.75, GOLD, cap_text=decks[1], style='lit_full',
        hole={'w': 9.75, 'd': 9.75}, function=f'assigns the deck controls to deck {decks[1]}')
    key(f'{side}.shift', side, 'SHIFT', '9', X(24.38), 241.9, 22.5, 8.75, WHITE, cap_text='SHIFT', hole={'w': 23.75, 'd': 9.75},
        function='hold for the secondary functions')
    add(id=f'{side}.move', section=side, type='encoder', name='MOVE encoder (push)', manual_ref='14', x=X(58.72), y=233.01, dia=19.0, skirt_dia=21.0, h=13.5,
        shape='round', style='encoder_large', sublabel='MOVE', sublabel_gap_mm=3.9, function='beat jump / move loop; push: mode', conf=conf(h='est', th=1.5))
    add(id=f'{side}.loop', section=side, type='encoder', name='LOOP encoder (push)', manual_ref='16', x=X(129.85), y=233.01, dia=19.0, skirt_dia=21.0, h=13.5,
        shape='round', style='encoder_large', sublabel='LOOP', sublabel_gap_mm=3.9, function='loop size; push: loop on/off', conf=conf(h='est', th=1.5))
    add(id=f'{side}.display', section=side, type='display', name='Colour display', manual_ref='15', x=X(94.3), y=233.3, w=40.0, d=31.0,
        screen={'x': X(94.3), 'y': 233.3, 'w': 39.2, 'd': 30.2}, style='lcd', accent='#2f8cff',
        function='track, tempo, key, waveform, loop and stem/remix information', size_check='40 x 31 mm visible; bonedo: 4 x 3 cm',
        conf=conf(size='photo', h='est', th=0.5))
    # pad mode row
    for cid, nm, x, w, light, txt, icon in (('hotcues', 'HOTCUES', 58.5, 19.5, BLUE, 'HOTCUES', None), ('record', 'Record (sequencer)', 76.25, 7.75, RED, '\u25cf', None),
                                            ('samples', 'SAMPLES', 94.5, 19.5, WHITE, 'SAMPLES', None), ('mute', 'Mute', 112.62, 7.75, WHITE, '\u25c4)', None),
                                            ('stems', 'STEMS', 130.62, 19.75, BLUE, 'STEMS', None)):
        key(f'{side}.{cid}', side, nm, {'hotcues': 'Pads 1', 'record': 'Pads 2', 'samples': 'Pads 3', 'mute': 'Pads 4', 'stems': 'Pads 5'}[cid], X(x), 266.88, w, 7.75,
            light, cap_text=txt, cap_icon=icon, hole={'w': round(w + 1.5, 2), 'd': 9.25}, function=f'pad mode: {nm.lower()}')
    # transport
    TNOTE = ('square key: flat top 21.8 mm (inner line of the manual drawing), chamfered sides down to 24.4 mm, inside a thin '
             'chrome-rimmed frame 26.8 mm outside with a 0.95 mm bright rim (profiles across the manual drawing and the maker top render agree within 0.2 mm)')
    for cid, nm, ref, y, light, kw in (('cue', 'CUE', '8', 274.88, BLUE, {'cap_text': 'CUE', 'function': 'cue'}),
                                       ('play', 'Play / Pause', '7', 307.0, GREEN, {'cap_icon': 'play_pause', 'function': 'play / pause (green)'})):
        key(f'{side}.{cid}', side, nm, ref, X(24.38), y, 21.8, 21.8, light, h=4.0, hole={'w': 24.6, 'd': 24.6},
            cap_base={'w': 24.4, 'd': 24.4}, bezel={'w': 26.8, 'd': 26.8, 'h': 3.0, 'rim_mm': 0.95, 'finish': 'chrome rim, dark sides'},
            cap_finish='brushed', corner_r=0.8, note=TNOTE, **kw)
    for r, y in enumerate((287.88, 310.0)):
        for ci, x in enumerate((58.5, 82.5, 106.5, 130.62)):
            k = r * 4 + ci
            add(id=f'{side}.pad{k + 1}', section=side, type='performance_pad', name=f'Pad {k + 1}', manual_ref='6', x=X(x), y=y, w=19.6, d=17.6, h=3.0,
                hole={'w': 21.5, 'd': 19.75}, corner_r=1.2, shape='rounded_rect', style='pad_rgb', light='RGB', photo_color=PADS[side][k],
                function='hotcue, sample, stem, remix or loop slot depending on the pad mode', pad_number=k + 1,
                note='translucent white silicone when off (bonedo_13); lit colours as on the maker top render')

# ------------------------------------------------------------------ mixer
CH = (('C', 200.67), ('A', 234.74), ('B', 268.82), ('D', 302.89))
SRC = {'C': 'MIC C', 'A': 'PHONO', 'B': 'PHONO', 'D': 'MIC D'}
for L, x in CH:
    s = f'mixer.ch_{L.lower()}'
    add(id=f'{s}.gain', section='mixer', type='knob', name=f'GAIN channel {L}', manual_ref='Channel 1', x=round(x + 8.05, 2), y=17.9, dia=12.6, h=15.0, shape='round',
        style='ring', scale={'dots': 11, 'gap_mm': 3.0}, sublabel='GAIN', sublabel_gap_mm=4.7, function='input gain', note='drawn outline 15.0 mm')
    key(f'{s}.ext', 'mixer', f'EXT channel {L}', 'Channel 12', x - 7.9, 20.7, 6.0, 6.0, '#c8c9cc', cap_text='EXT', hole={'w': 6.8, 'd': 6.8},
        function='switches the channel to its external (line / phono / mic) input')
    add(id=f'{s}.line_led', section='mixer', type='led_meter', name=f'LINE LED channel {L}', manual_ref='Channel 13', x=round(x - 13.45, 2), y=12.75,
        leds={'count': 1, 'pitch': 1, 'dia': 1.1, 'colors': [WHITE], 'lit': 1}, side_labels=[None, 'LINE'], legend_mm=1.8, conf=conf(size='est'))
    add(id=f'{s}.src_led', section='mixer', type='led_meter', name=f'{SRC[L]} LED channel {L}', manual_ref='Channel 11', x=round(x - 13.45, 2), y=28.9,
        leds={'count': 1, 'pitch': 1, 'dia': 1.1, 'colors': [WHITE], 'lit': 0}, side_labels=[None, SRC[L]], legend_mm=1.8, conf=conf(size='est'))
    key(f'{s}.fx_assign_1', 'mixer', f'FX assign 1 channel {L}', 'Channel 2', x - 8.07, 39.1, 7.5, 7.5, WHITE, cap_icon='arrow_left', hole={'w': 8.3, 'd': 8.3},
        function='assigns FX Unit 1 to the channel')
    key(f'{s}.fx_assign_2', 'mixer', f'FX assign 2 channel {L}', 'Channel 2', x + 8.1, 39.1, 7.5, 7.5, WHITE, cap_icon='arrow_right', hole={'w': 8.3, 'd': 8.3},
        function='assigns FX Unit 2 to the channel')
    for band, y in (('HI', 62.80), ('MID', 92.84), ('LOW', 122.93)):
        add(id=f'{s}.{band.lower()}', section='mixer', type='knob', name=f'{band} channel {L}', manual_ref={'HI': 'Channel 3', 'MID': 'Channel 4', 'LOW': 'Channel 5'}[band],
            x=x, y=y, dia=13.6, h=16.0, shape='round', style='ring', scale={'dots': 11, 'gap_mm': 3.0, 'centre_mark': True}, sublabel=band, sublabel_gap_mm=5.2,
            function=f'EQ {band.lower()} band', note='drawn outline 16.0 mm')
    mx = {'C': 187.25, 'A': 221.25, 'B': 255.38, 'D': 289.5}[L]
    add(id=f'{s}.meter', section='mixer', type='led_meter', name=f'Channel meter {L}', manual_ref='Channel 10', x=mx, y=92.88,
        leds={'count': 15, 'pitch': 5.0, 'y0': 57.88, 'shape': 'rect', 'w': 0.9, 'd': 3.0, 'colors': [RED] + [ORANGE] * 3 + ['#03c2ff'] * 11, 'lit': 12},
        orientation='vertical', function='pre-fader level, 15 segments: 1 red, 3 orange, 11 blue')
    add(id=f'{s}.mixer_fx_amount', section='mixer', type='knob', name=f'MIXER FX amount channel {L}', manual_ref='Channel 6', x=round(x + 0.01, 2), y=162.09,
        dia=18.6, h=16.5, shape='round', style='ring chrome', scale={'dots': 11, 'gap_mm': 2.6, 'centre_mark': True},
        function='amount of the selected mixer FX (centre = off)', note='drawn outline 21.0 mm; black ribbed body, brushed chrome top, silver ring')
    key(f'{s}.mixer_fx_on', 'mixer', f'MIXER FX ON channel {L}', 'Channel 7', {'C': 200.62, 'A': 235.0, 'B': 269.0, 'D': 302.88}[L], 185.38, 23.0, 7.25, BLUE,
        cap_text='ON', hole={'w': 24.25, 'd': 8.25}, function='mixer FX on/off for the channel')
    key(f'{s}.cue', 'mixer', f'CUE channel {L}', 'Channel 8', {'C': 200.88, 'A': 235.0, 'B': 269.0, 'D': 303.12}[L], 204.75, 22.5, 7.5, WHITE,
        cap_text='\u2229 CUE', hole={'w': 23.75, 'd': 8.5}, function='headphone cue for the channel')
    add(id=f'{s}.fader', section='mixer', type='channel_fader', name=f'Channel fader {L}', manual_ref='Channel 9', x=x, y=227.6,
        slot={'x': x, 'y0': 225.5, 'y1': 276.8, 'w': 2.8}, travel_mm=45, travel=V(45, '3p', BON, 'bonedo: four 45 mm channel faders; printed scale 228.2-273.8 mm = 45.6 mm'),
        cap={'w': 20.0, 'd': 8.7, 'h': 13.0, 'color': '#1c1d20', 'finish': 'black with a chrome strip across the top', 'line_color': '#d9dbde'},
        scale={'note': 'drawn as printed_lines (15 ticks, bold ends)'}, orientation='vertical', function='channel volume (cap drawn at the top position)',
        conf=conf(h='est', th=2.0))

# master column
add(id='mixer.master', section='mixer', type='knob', name='MASTER level', manual_ref='Mixer 2', x=341.59, y=17.87, dia=13.6, h=16.0, shape='round', style='ring',
    scale={'dots': 11, 'gap_mm': 3.0}, sublabel='MASTER', sublabel_gap_mm=5.5, function='master output level')
key('mixer.quant', 'mixer', 'QUANT (Snap)', 'Mixer 3', 341.75, 39.2, 20.5, 7.5, WHITE, cap_text='QUANT\nSnap', hole={'w': 21.75, 'd': 8.5},
    function='quantize on/off', shift_fn='snap')
add(id='mixer.master_meter', section='mixer', type='led_meter', name='Master meter (2 x 9)', manual_ref='Mixer 4', x=341.56, y=77.7,
    leds={'count': 9, 'pitch': 4.98, 'y0': 57.75, 'columns': [334.5, 348.62], 'shape': 'rect', 'w': 0.9, 'd': 3.0, 'colors': [RED] + [ORANGE] * 3 + ['#03c2ff'] * 5, 'lit': 6},
    orientation='vertical', function='master level L/R: blue, yellow (orange), red')
add(id='mixer.booth', section='mixer', type='knob', name='BOOTH level', manual_ref='Mixer 5', x=341.59, y=122.93, dia=13.6, h=16.0, shape='round', style='ring',
    scale={'dots': 11, 'gap_mm': 3.0}, sublabel='BOOTH', sublabel_gap_mm=5.7, function='booth output level')
for i, (x, y, col) in enumerate(((334.75, 155.6, RED), (348.75, 155.4, GREEN), (334.75, 169.4, BLUE), (348.75, 169.4, YELLOW)), 1):
    key(f'mixer.fx_select_{i}', 'mixer', f'MIXER FX SELECT {i}', 'Mixer 6', x, y, 7.5, 7.75, col, cap_text=str(i), hole={'w': 8.5, 'd': 8.75},
        function=f'selects mixer FX {i} (assigned in the software preferences)')
key('mixer.filter', 'mixer', 'FILTER (mixer FX select)', 'Mixer 6', 341.75, 185.38, 21.0, 7.25, BLUE, cap_text='FILTER', hole={'w': 22.5, 'd': 8.25},
    function='selects the plain filter as mixer FX')
add(id='mixer.cue_mix', section='mixer', type='knob', name='Headphone cue MIX', manual_ref='Mixer 7', x=341.59, y=216.23, dia=13.6, h=16.0, shape='round', style='ring',
    scale={'dots': 11, 'gap_mm': 3.0, 'centre_mark': True}, sublabel='\u2229 MIX', sublabel_gap_mm=5.9, function='cue / master blend in the headphones')
add(id='mixer.cue_vol', section='mixer', type='knob', name='Headphone VOL', manual_ref='Mixer 8', x=341.59, y=249.80, dia=13.6, h=16.0, shape='round', style='ring',
    scale={'dots': 11, 'gap_mm': 3.0}, sublabel='\u2229 VOL', sublabel_gap_mm=5.9, function='headphone volume')
add(id='mixer.crossfader', section='mixer', type='crossfader', name='Crossfader', manual_ref='Mixer 9', x=251.75, y=307.9,
    slot={'y': 308.0, 'x0': 228.0, 'x1': 276.3, 'w': 2.6}, travel_mm=45, travel=V(45, '3p', BON, 'bonedo: crossfader as long as the 45 mm channel faders; printed end ticks 230.7-273.5 mm'),
    cap={'w': 8.0, 'd': 20.5, 'h': 13.0, 'color': '#1c1d20', 'finish': 'black with a chrome strip', 'line_color': '#d9dbde'},
    scale={'note': 'drawn as printed_lines (13 ticks above and below, bold ends)'}, orientation='horizontal', function='crossfader (curve and assign on the front)',
    conf=conf(h='est', th=2.0))

# ------------------------------------------------------------------ key legends as printed on the caps
# The maker prints most key legends small and left-aligned at the rear-left of the cap (maker top render, bonedo_13);
# FX ON keys carry a small square before ON; SHIFT is a light box with dark text. Drawn by model/extra.js.
LEFT = {'fx_on1': 'square', 'fx_on2': 'square', 'fx_on3': 'square', 'fx_on4': 'square', 'view': None, 'master': None, 'sync': None,
        'shift': 'boxed', 'hotcues': None, 'samples': None, 'stems': None, 'mixer_fx_on': 'square', 'cue': None, 'quant': None, 'filter': None}
for c in controls:
    leaf = c['id'].split('.')[-1]
    if c['type'] == 'button' and leaf in LEFT and not c.get('bezel') and c.get('cap_text'):
        c['cap_align'] = 'left'; c['cap_text_mm'] = 1.5
        if LEFT[leaf] == 'square': c['cap_mark'] = 'square'
        if LEFT[leaf] == 'boxed': c['cap_text_style'] = 'boxed'

# ------------------------------------------------------------------ printed layer
P = []
def pr(**p): P.append(p); return p
def mirror_deck(items):
    out = []
    for p in items:
        q = json.loads(json.dumps(p)); q['id'] = q['id'].replace('deck_left', 'deck_right')
        if 'rect' in q: q['rect'] = [round(q['rect'][0] + DX, 2), q['rect'][1], round(q['rect'][2] + DX, 2), q['rect'][3]]
        if 'centre' in q: q['centre'] = [round(q['centre'][0] + DX, 2), q['centre'][1]]
        if 'x' in q and isinstance(q['x'], list): q['x'] = [round(v + DX, 2) for v in q['x']]
        out.append(q)
    return out

DIM = '#a6a8ad'
deck = []
def dp(**p): deck.append(p); return p
dp(id='deck_left.fx_inset', kind='raised_inset', rect=[9.6, 11.3, 126.0, 48.6], r=1.0, color='#46423e', note='warm grey FX panel (separate plate)', src=R3)
dp(id='deck_left.tempo_inset', kind='raised_inset', rect=[149.2, 186.1, 172.7, 323.4], r=1.0, color='#302e2b', note='warm grey tempo strip', src=R3)
dp(id='deck_left.display_glass', kind='printed_fill', rect=[0.25, 208.2, 144.4, 258.0], r=0.5, color='#060607', gloss=True,
   note='gloss black glass panel over deck select, shift, encoders and screen', src=R3)
dp(id='deck_left.pad_mode_bar', kind='printed_box', rect=[48.2, 272.4, 140.8, 276.6], color='#56575b', text='PAD MODE', text_color='#ffffff', text_size=1.9)
dp(id='deck_left.deck_select_text', kind='printed_text', rect=[12.0, 212.6, 37.0, 215.4], text='DECK SELECT', text_size=1.8)
dp(id='deck_left.tempo_text', kind='printed_text', rect=[154.0, 210.6, 168.0, 213.4], text='TEMPO', text_size=2.0)
dp(id='deck_left.tempo_minus', kind='printed_text', rect=[150.0, 216.8, 152.6, 219.2], text='\u2212', text_size=2.0)
dp(id='deck_left.tempo_plus', kind='printed_text', rect=[150.3, 317.5, 152.9, 319.9], text='+', text_size=2.0)
dp(id='deck_left.transport_mode_text', kind='printed_text', rect=[4.0, 59.6, 24.0, 67.4], text=['TRANSPORT', 'MODE'], align='left', text_size=1.7)
dp(id='deck_left.jog_wheel_text', kind='printed_text', rect=[150.0, 63.6, 171.8, 67.2], text='JOG WHEEL', align='right', text_size=1.7,
   note='printed "HAPTIC DRIVE\u2122 / JOG WHEEL"; the feature trademark line is kept as a brand_mark zone')
dp(id='deck_left.jog_arc', kind='printed_arc', centre=[90.38, 128.5], r=86.3, from_deg=-53, to_deg=-27, color='#cfd1d5', line_mm=0.35)
dp(id='deck_left.jog_arc_minus', kind='printed_text', rect=[141.2, 58.3, 143.8, 60.7], text='\u2212', text_size=1.8)
dp(id='deck_left.jog_arc_plus', kind='printed_text', rect=[165.7, 87.8, 168.3, 90.2], text='+', text_size=1.8)
dp(id='deck_left.touch_icon', kind='recess_ring', centre=[163.3, 73.0], r0=1.9, r1=2.6, color='#e6e7ea', note='white ring icon (jog touch)')
dp(id='deck_left.touch_icon_dot', kind='recess_ring', centre=[163.3, 73.0], r0=0.0, r1=1.1, color='#e6e7ea')
dp(id='deck_left.haptic_mode_text', kind='printed_text', rect=[4.5, 198.6, 20.0, 201.6], text='MODE', align='left', text_size=1.7,
   note='printed "HAPTIC DRIVE\u2122 / MODE"; the trademark line is a brand_mark zone')
dp(id='deck_left.fx_unit_text', kind='printed_text', rect=[63.0, 12.9, 73.6, 15.7], text='FX1', text_size=1.8)
for (x, y) in ((161.0, 217.5), (161.0, 318.3)):
    dp(id=f'deck_left.tempo_screw_{int(y)}', kind='screw', centre=[x, y], dia=5.0, color='#1b1b1d', head='phillips', note='black screw holding the tempo fader', src=MAN)
for (cx, cy) in ((29.95, 64.70), (17.50, 79.17), (12.11, 168.19), (22.52, 184.29), (36.10, 197.73)):
    dp(id=f'deck_left.round_key_bezel_{int(cx)}', kind='recess_ring', centre=[cx, cy], r0=5.4, r1=6.9, color='#111113', note='dark bezel ring around the round keys')
dp(id='deck_left.jog_panel_ring', kind='recess_ring', centre=[90.38, 128.5], r0=75.3, r1=75.7, color='#5b5c60', note='thin ring line on the panel at 151 mm')
# fader scales as printed lines
TT = [round(228.0 + i * 2.005, 2) for i in range(41)]
dp(id='deck_left.tempo_ticks_l', kind='printed_lines', x=[152.0, 158.7], y=[0, 0], y_list=TT, color='#c9cbcf', line_mm=0.35)
dp(id='deck_left.tempo_ticks_r', kind='printed_lines', x=[163.5, 170.0], y=[0, 0], y_list=TT, color='#c9cbcf', line_mm=0.35)
for yy in (228.0, 308.2):
    dp(id=f'deck_left.tempo_end_{int(yy)}', kind='printed_line', rect=[152.0, yy - 0.5, 170.0, yy + 0.5], color='#e6e7ea')
dp(id='deck_left.tempo_centre', kind='printed_line', rect=[150.3, 267.9, 171.8, 268.7], color='#e6e7ea')
for p in mirror_deck(deck):
    if p['id'] == 'deck_right.fx_unit_text': p['text'] = 'FX2'
    deck.append(p)
P.extend(deck)
# deck brand marks (left only on top) and trademark lines
pr(id='deck_left.maker_logo', kind='brand_mark', rect=[2.5, 2.0, 74.5, 9.2], note='maker and product name printed top-left; leave blank', src=R3)
for side, dx in (('deck_left', 0.0), ('deck_right', DX)):
    pr(id=f'{side}.jog_logo', kind='brand_mark', centre=[round(90.38 + dx, 2), 128.5], r=22.3, note='maker logo printed in the centre of the jog metal top')
    pr(id=f'{side}.haptic_tm_text_jog', kind='brand_mark', rect=[round(150.0 + dx, 2), 59.6, round(171.8 + dx, 2), 63.2], note='feature trademark line above JOG WHEEL')
    pr(id=f'{side}.haptic_tm_text_mode', kind='brand_mark', rect=[round(4.5 + dx, 2), 194.6, round(26.0 + dx, 2), 197.8], note='feature trademark line above MODE')
# mixer
for L, x in CH:
    pr(id=f'mixer.ch_{L.lower()}.fx_box', kind='printed_box', rect=[round(x - 13.95, 2), 33.2, round(x + 13.95, 2), 44.9], color='#46474a', text=None)
    pr(id=f'mixer.ch_{L.lower()}.fx_text', kind='printed_text', rect=[x - 2.5, 37.8, x + 2.5, 40.4], text='FX', text_size=1.9)
    pr(id=f'mixer.ch_{L.lower()}.letter', kind='printed_text', rect=[x - 2.5, 216.6, x + 2.5, 220.0], text=L, text_size=3.0)
    pr(id=f'mixer.ch_{L.lower()}.letter_bar_l', kind='printed_line', rect=[round(x - 10.8, 2), 217.3, round(x - 2.9, 2), 219.3], color='#e6e7ea')
    pr(id=f'mixer.ch_{L.lower()}.letter_bar_r', kind='printed_line', rect=[round(x + 2.95, 2), 217.3, round(x + 11.15, 2), 219.3], color='#e6e7ea')
    CT = [round(228.2 + i * 3.257, 2) for i in range(15)]
    pr(id=f'mixer.ch_{L.lower()}.fader_ticks_l', kind='printed_lines', x=[round(x - 10.95, 2), round(x - 2.45, 2)], y=[0, 0], y_list=CT, color='#c9cbcf', line_mm=0.4)
    pr(id=f'mixer.ch_{L.lower()}.fader_ticks_r', kind='printed_lines', x=[round(x + 2.55, 2), round(x + 11.15, 2)], y=[0, 0], y_list=CT, color='#c9cbcf', line_mm=0.4)
    for yy in (228.2, 273.8):
        pr(id=f'mixer.ch_{L.lower()}.fader_end_{int(yy)}', kind='printed_lines', x=[round(x - 10.95, 2), round(x - 2.45, 2)], y=[0, 0], y_list=[yy], color='#e6e7ea', line_mm=1.0)
        pr(id=f'mixer.ch_{L.lower()}.fader_end_r_{int(yy)}', kind='printed_lines', x=[round(x + 2.55, 2), round(x + 11.15, 2)], y=[0, 0], y_list=[yy], color='#e6e7ea', line_mm=1.0)
pr(id='mixer.channel_dividers', kind='printed_lines', x=[217.8, 251.85, 285.9], y=[33.2, 138.0], color='#d9dbde', line_mm=0.45,
   note='white divider lines between the channel strips')
pr(id='mixer.channel_dividers_low', kind='printed_lines', x=[217.8, 251.85, 285.9], y=[199.0, 276.7], color='#d9dbde', line_mm=0.45)
pr(id='mixer.mixer_fx_text', kind='printed_text', rect=[240.0, 146.2, 264.0, 149.0], text='MIXER FX', text_size=1.8)
pr(id='mixer.fx_select_text', kind='printed_text', rect=[330.0, 146.2, 354.0, 149.0], text='FX SELECT', text_size=1.8)
pr(id='mixer.master_meter_scale', kind='printed_text', rect=[337.6, 55.3, 345.4, 100.1], text=['CLIP', '6', '3', '0', '-3', '-6', '-9', '-12', '-15'], text_size=1.6)
XT = [round(230.7 + i * 3.567, 2) for i in range(13) if i != 6]
pr(id='mixer.xfader_ticks_top', kind='printed_lines', x=XT, y=[297.6, 305.8], color='#c9cbcf', line_mm=0.45)
pr(id='mixer.xfader_ticks_bottom', kind='printed_lines', x=XT, y=[310.6, 319.0], color='#c9cbcf', line_mm=0.45)
pr(id='mixer.xfader_ticks_end', kind='printed_lines', x=[230.7, 273.5], y=[297.6, 305.8], color='#e6e7ea', line_mm=1.0)
pr(id='mixer.xfader_ticks_end_b', kind='printed_lines', x=[230.7, 273.5], y=[310.6, 319.0], color='#e6e7ea', line_mm=1.0)
pr(id='mixer.xfader_arrow_l', kind='printed_icon', rect=[208.6, 307.3, 211.0, 309.7], icon='arrow_left', color='#e6e7ea')
pr(id='mixer.xfader_arrow_r', kind='printed_icon', rect=[292.8, 307.3, 295.2, 309.7], icon='arrow_right', color='#e6e7ea')
for x in (219.5, 284.4):
    pr(id=f'mixer.xfader_screw_{int(x)}', kind='screw', centre=[x, 308.3], dia=5.0, color='#1b1b1d', head='phillips', note='black screw holding the crossfader', src=MAN)
pr(id='mixer.fader_feature_text', kind='brand_mark', rect=[234.0, 288.8, 270.0, 291.6], note='printed fader feature trademark above the crossfader; left blank', src=R3)
TOP_PRINTS = P

# ------------------------------------------------------------------ faces (rear: u = x_rear_view; z = TOPZ - depth below the top edge)
def Zd(dd): return round(TOPZ - dd, 2)
rear = []
def rr(**c):
    c.setdefault('surface', 'rear'); c.setdefault('src', REAR); c.setdefault('conf', {'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 0.8, 'size': 1.0}})
    c['x'] = round(W - c['x_rear_view'], 2); rear.append(c); return c
rr(id='rear.main_out_r_rca', name='MAIN OUT R (RCA)', type='socket', manual_ref='Rear 1', x_rear_view=44.8, z=Zd(26.9), dia=10.0, style='rca_red', label='R')
rr(id='rear.main_out_l_rca', name='MAIN OUT L (RCA)', type='socket', manual_ref='Rear 1', x_rear_view=61.4, z=Zd(26.9), dia=10.0, style='rca_white', label='L')
rr(id='rear.main_out_r_xlr', name='MAIN OUT R (XLR, balanced)', type='socket', manual_ref='Rear 2', x_rear_view=90.3, z=Zd(24.9), dia=21.0, style='xlr_male', label='R')
rr(id='rear.main_out_l_xlr', name='MAIN OUT L (XLR, balanced)', type='socket', manual_ref='Rear 2', x_rear_view=122.3, z=Zd(24.9), dia=21.0, style='xlr_male', label='L')
rr(id='rear.booth_out_r', name='BOOTH OUT R (6.35 mm TRS)', type='socket', manual_ref='Rear 3', x_rear_view=160.3, z=Zd(26.5), dia=10.5, style='jack_6_35 black', label='R')
rr(id='rear.booth_out_l', name='BOOTH OUT L (6.35 mm TRS)', type='socket', manual_ref='Rear 3', x_rear_view=179.6, z=Zd(26.5), dia=10.5, style='jack_6_35 black', label='L')
for nm, ref, u, lab in (('LINE IN D', 'Rear 4', 208.3, 'line_in_d'), ('PHONO | LINE IN B', 'Rear 5', 249.3, 'phono_line_in_b'),
                        ('PHONO | LINE IN A', 'Rear 7', 313.4, 'phono_line_in_a'), ('LINE IN C', 'Rear 8', 354.3, 'line_in_c')):
    rr(id=f'rear.{lab}_r', name=f'{nm} R (RCA)', type='socket', manual_ref=ref, x_rear_view=u, z=Zd(26.9), dia=10.0, style='rca_red', label='R')
    rr(id=f'rear.{lab}_l', name=f'{nm} L (RCA)', type='socket', manual_ref=ref, x_rear_view=round(u + 17.6, 2), z=Zd(26.9), dia=10.0, style='rca_white', label='L')
rr(id='rear.gnd', name='GND (ground terminal)', type='terminal', manual_ref='Rear 6', x_rear_view=289.7, z=Zd(25.45), dia=10.6, protrude=6.0, style='ground', label='GND')
rr(id='rear.mic_c', name='MIC C (6.35 mm jack)', type='socket', manual_ref='Rear 9', x_rear_view=408.0, z=Zd(27.0), dia=10.0, style='jack_6_35 black', label='MIC C')
rr(id='rear.kensington', name='Kensington lock slot', type='socket', manual_ref='Rear 10', x_rear_view=428.8, z=Zd(24.0), w=7.0, hgt=3.0, style='kensington', label=None)
rr(id='rear.usb_hub', name='USB HUB (USB-A)', type='socket', manual_ref='Rear 11', x_rear_view=450.5, z=Zd(29.7), opening={'w': 12.5, 'hgt': 5.1}, style='usb_a', label='HUB')
rr(id='rear.usb', name='USB (USB-B, to the computer)', type='socket', manual_ref='Rear 12', x_rear_view=473.3, z=Zd(27.8), opening={'w': 8.5, 'hgt': 7.8}, style='usb_b orange', label='USB')
rr(id='rear.dc_in', name='Power supply socket (DC 15 V 2.66 A)', type='socket', manual_ref='Rear 13', x_rear_view=495.3, z=Zd(27.4), dia=9.0, style='dc', label='15V 2.66A')
rr(id='rear.power', name='Power switch (push)', type='button', manual_ref='Rear 14', x_rear_view=518.0, z=Zd(28.0), dia=15.0, protrude=1.5, style='rubber', label=None,
   function='power on/off')
REAR_PRINTS = [
    {'kind': 'brand_mark', 'rect_xz_rear_view': [4.0, 23.1, 30.0, 40.1], 'note': 'maker logo (NI), far left of the rear seen from behind'},
    {'kind': 'printed_box', 'rect_xz_rear_view': [38.3, 31.1, 68.3, 36.3], 'color': '#3a3b3e', 'text': 'MAIN OUT'},
    {'kind': 'printed_box', 'rect_xz_rear_view': [155.8, 31.1, 184.2, 36.3], 'color': '#3a3b3e', 'text': 'BOOTH OUT'},
    {'kind': 'printed_box', 'rect_xz_rear_view': [201.7, 31.1, 231.7, 36.3], 'color': '#3a3b3e', 'text': 'LINE IN D'},
    {'kind': 'printed_box', 'rect_xz_rear_view': [242.5, 31.1, 274.0, 36.3], 'color': '#3a3b3e', 'text': 'PHONO | LINE IN B'},
    {'kind': 'printed_box', 'rect_xz_rear_view': [306.8, 31.1, 336.8, 36.3], 'color': '#3a3b3e', 'text': 'PHONO | LINE IN A'},
    {'kind': 'printed_box', 'rect_xz_rear_view': [348.0, 31.1, 377.7, 36.3], 'color': '#3a3b3e', 'text': 'LINE IN C'},
]
for u in (44.8, 61.4, 160.3, 179.6, 208.3, 225.9, 249.3, 266.9, 313.4, 331.0, 354.3, 371.9):
    REAR_PRINTS.append({'x_rear_view': u, 'x': round(W - u, 2), 'z': Zd(16.4), 'text': 'R' if u in (44.8, 160.3, 208.3, 249.3, 313.4, 354.3) else 'L'})
for u, t in ((90.3, 'R'), (122.3, 'L')): REAR_PRINTS.append({'x_rear_view': u, 'x': round(W - u, 2), 'z': Zd(7.2), 'text': t})

front = []
def ff(**c):
    c.setdefault('surface', 'front'); c.setdefault('src', FRONT); c.setdefault('conf', {'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 0.8, 'size': 1.0}})
    front.append(c); return c
ff(id='front.xfader_curve', name='Crossfader curve selector (3 positions)', type='switch', manual_ref='Front 1', x=184.6, z=Zd(28.1), w=11.0, hgt=6.2, protrude=2.0,
   shape='slide', style='slide_3pos', label=None, function='crossfader curve: smooth, medium, sharp')
for L, x in (('C', 214.5), ('A', 239.5), ('B', 264.5), ('D', 289.5)):
    ff(id=f'front.xfader_assign_{L.lower()}', name=f'Crossfader assign channel {L} (left / thru / right)', type='switch', manual_ref='Front 2', x=x, z=Zd(28.0),
       w=11.0, hgt=6.2, protrude=2.0, shape='slide', style='slide_3pos', label=None, function=f'assigns channel {L} to the left or right crossfader side, or off')
ff(id='front.mic_d', name='MIC D (XLR / 6.35 mm combo)', type='socket', manual_ref='Front 3', x=341.6, z=Zd(18.75), dia=24.0, style='combo', label=None)
ff(id='front.phones_3_5', name='PHONES OUT 3.5 mm', type='socket', manual_ref='Front 4', x=376.5, z=Zd(26.9), dia=6.5, protrude=0.5, style='jack_3_5', label=None)
ff(id='front.phones_6_35', name='PHONES OUT 6.35 mm', type='socket', manual_ref='Front 4', x=392.3, z=Zd(26.9), dia=10.0, style='jack_6_35 black', label=None)
FRONT_PRINTS = [
    {'kind': 'brand_mark', 'rect_xz': [6.0, 14.1, 70.0, 36.1], 'note': 'large maker wordmark on the front, left'},
    {'kind': 'printed_box', 'rect_xz': [173.1, 31.2, 306.0, 36.0], 'color': '#3a3b3e', 'text': 'CROSSFADER'},
    {'x': 214.5, 'z': Zd(17.0), 'text': '\u25c0 C \u25b6'}, {'x': 239.5, 'z': Zd(17.0), 'text': '\u25c0 A \u25b6'},
    {'x': 264.5, 'z': Zd(17.0), 'text': '\u25c0 B \u25b6'}, {'x': 289.5, 'z': Zd(17.0), 'text': '\u25c0 D \u25b6'},
    {'x': 184.6, 'z': Zd(17.0), 'text': 'CURVE', 'note': 'three small curve icons in the original'},
    {'x': 321.5, 'z': Zd(10.5), 'text': 'MIC D'},
    {'kind': 'printed_box', 'rect_xz': [373.0, 31.0, 397.5, 36.2], 'color': '#3a3b3e', 'text': 'PHONES OUT'},
]
REAR_TEXT = [('GND', 289.7), ('MIC C', 408.0), ('HUB', 450.5), ('USB', 473.3), ('15V 2.66A', 495.3)]
for t, u in REAR_TEXT: REAR_PRINTS.append({'x_rear_view': u, 'x': round(W - u, 2), 'z': Zd(10.5), 'text': t})
for c in rear: c['print_label'] = False

END_PRINTS = [{'kind': 'brand_mark', 'rect_yz': [120.0, 14.0, 210.0, 30.0], 'note': 'maker wordmark on the end face (photos GC IMAGE_06 / 07)'}]

# ------------------------------------------------------------------ assemble
def main(sources_path, out):
    sources = json.load(open(sources_path))
    ref_files = [{k: s.get(k) for k in ('file', 'url', 'page_url', 'kind', 'view', 'source_type', 'owner', 'pixels', 'notes')} for s in sources if s.get('file')]
    ref_links = [{k: s.get(k) for k in ('url', 'page_url', 'kind', 'owner', 'notes')} for s in sources if not s.get('file')]
    ref_links += [
        {'url': 'local: raw/manuals/*.pdf', 'page_url': None, 'kind': 'check', 'owner': 'us',
         'notes': 'tools/pdf_vectors.py scan of all 6 PDFs: at most 15 vector paths on any page; the top-panel overview is a raster image (work/vector-scan.txt)'},
    ]
    d = {
        'schema_version': '1.1', 'id': 'traktor-s4-mk3', 'generated': datetime.date.today().isoformat(),
        'identity': {'brand': 'Native Instruments', 'model': 'Traktor Kontrol S4 MK3', 'maker': 'Native Instruments GmbH, Berlin, Germany',
                     'category': 'controller', 'decks': 4, 'physical_decks': 2, 'mixer_channels': 4,
                     'year_released': V(2018, '3p', 'raw/pages/review-djtechtools-2018.txt', 'DJ TechTools review dated 2018-10-24'),
                     'status': V('discontinued', '3p', CMP, 'the maker pages are gone and redirect to the controller list (noted when the Wayback copies were saved)'),
                     'software': [V('Traktor Pro 3 (included)', 'pub', CMP), V('Traktor Pro 4', 'mem', None, 'listed in the batch entry; no saved page confirms it'),
                                  V('Mixxx (community HID mapping)', '3p', 'raw/pages/mixxx-manual_native_instruments_traktor_kontrol_s4_mk3.txt')],
                     'item_no': None,
                     'variants': {'note': 'No colour or edition variants are named in the task or in any saved page. The earlier S4 MK1 and MK2 are different units (other layout, no motorised jogs), not variants.',
                                  'known': []},
                     'naming': 'Show as "in the style of a 4-channel DJ controller"; never with the maker or model name, and never as affiliated.',
                     'predecessor': 'S4 MK2 (side-by-side top view in raw/photos-official/djtt-launch_kontrol-s4-mk2-vs-kontrol-s4-2018.jpg)'},
        'coordinate_system': {
            'units': 'mm', 'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ',
            'front_panel': 'x as on top (from the unit\'s left), z up from the desk',
            'rear_panel': 'x in the unit frame (mirrored when seen from behind); x_rear_view is from the viewer\'s left when looking at the back; z up from the desk',
            'left_panel': 'y as on top, z up from the desk', 'right_panel': 'y as on top, z up from the desk',
            'heights': f'h is height above the top face; the top face is {TOPZ} mm above the desk',
            'note': 'All I/O is on the front and rear faces; the end faces carry only a printed wordmark.'},
        'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party (review, dealer)',
                            'drw': 'measured on a maker vector drawing (none exists for this unit)',
                            'photo': 'measured by us on the maker\'s raster top drawing (manual p.22) or a rectified maker render / photo, scaled so the top face is the published 542 mm wide',
                            'est': 'estimate', 'mem': 'model memory, not checked'},
        'body': {
            'published': {'width_mm': V(542, 'pub', SPEC), 'depth_mm': V(339, 'pub', SPEC), 'height_mm': V(60.5, 'pub', SPEC),
                          'weight_kg': V(4.3, 'pub', CMP, 'NI compare page; the NI specifications page gives no weight'),
                          'conflicts': ['Dimensions: 542 x 339 x 60.5 mm (NI specifications, Thomann, zZounds, Digital DJ Tips, bonedo spec box); 33.9 x 54.2 x 6.5 cm (NI FAQ); 54 x 36 x 6.5 cm (NI compare page); 54 x 33 x 6 cm (bonedo body text).',
                                        'Depth: every top image gives a top-face aspect of 1.636 (maker render 1.636, manual drawing 1.637-1.639, real bonedo photo 1.638, Guitar Center 1.638, Thomann 1.632). At the published 542 mm width the top face is 331.2 mm deep, 7.8 mm less than the published 339 mm. The published depth probably counts the rear sockets and front jacks or a rounded box figure; both are kept, the model uses 331.2.',
                                        'Weight: 4.3 kg (NI compare, Thomann, Digital DJ Tips, bonedo); 4.3 kg / 9.5 lb (zZounds); 9.5 lb (Guitar Center).',
                                        'Audio: 24 bit / 96 kHz (NI, zZounds, Guitar Center, Crossfader); 24 bit / 48 kHz (Thomann text).',
                                        'Height: top face 44.1 mm (est. from the rear render) + tallest knobs about 16.4 mm = 60.5 mm (published).']},
            'measured': {
                'top_face_width_mm': V(542.0, 'pub', SPEC, 'the drawing and photos are scaled to this'),
                'top_face_depth_mm': V(331.2, 'photo', MAN, 'aspect 1.636 at 542 mm; maker render, real photo and dealer images agree within 0.3 %'),
                'top_face_above_desk_mm': V(TOPZ, 'est', R6, 'rear face 41.8 mm (rendering-6, 3.827 px/mm) and front face 42.3 mm (manual p.33 band) + feet about 2 mm'),
                'shell_face_height_mm': V(42.1, 'photo', R6, 'mean of the rear render (41.8) and the manual front drawing (42.3)'),
                'feet_height_mm': V(2.0, 'est', R6, 'about 1.3 mm of foot shows under the rear edge in the render'),
                'tallest_part_above_top_mm': V(16.5, 'est', R6, 'mixer FX and EQ knobs; jog metal top about 14.5 mm; browse encoder about 13.5 mm'),
                'scale_checks': ['Knob outlines on the drawing fit to 16.00-16.03 mm (FX, EQ, MASTER, BOOTH, cue), 15.00 mm (GAIN) and 21.00 mm (mixer FX, browse, MOVE, LOOP) at the 542 mm scale: round standard sizes, so the width scale is right (a depth-based scale would give 16.38 mm).',
                                 'Jog metal top 117.7 mm; bonedo: 12 cm top surface (-1.9 %).',
                                 'Channel fader printed scale 45.6 mm (ticks 228.2-273.8); bonedo: 45 mm faders (+1.3 %).',
                                 'Crossfader end ticks 42.8 mm apart; bonedo: 45 mm crossfader (travel is longer than the printed end ticks).',
                                 'Screen 40 x 31 mm visible; bonedo: 4 x 3 cm.',
                                 'Maker top render (rendering-3), rectified on its 4 corners: pads and keys within 0.5 mm of the drawing; tall parts (jog top) are pushed outward by its perspective (jog centres 2.9 / 3.7 mm out).',
                                 'Real straight-down photo (bonedo_13): seams at x 181.0 / 324.0 / 362.3 and y 143.0 / 195.0, drawing 181.0 / 323.6 / 361.3 and 143.1 / 195.0.']},
            'silhouette_top': {'shape': 'rectangle with small rounded corners', 'corner_radius_mm': V(3.0, 'est', REAL), 'outline_mm': [[0, 0], [W, 0], [W, D], [0, D]],
                               'extras': 'plain slab; no cheeks or bumpers. Nothing sticks out of the ends.'},
            'modules': [
                {'id': 'deck_left', 'rect': [0, 0, 180.9, D], 'color': '#262628', 'note': 'deck plate. Module colours are render-tuned: about 0.7x the colours sampled in the maker top render (deck #333333, FX band #514e4b, fader plate #282828), so the engine lighting gives back the sampled values; materials[] keeps the sampled colours'},
                {'id': 'mixer_eq', 'rect': [180.9, 0, 323.6, 143.1], 'color': '#252527', 'note': 'gain / EQ / meter plate'},
                {'id': 'mixer_master', 'rect': [323.6, 0, 361.3, 143.1], 'color': '#262628'},
                {'id': 'mixer_fx', 'rect': [180.9, 143.1, 323.6, 195.0], 'color': '#3f3c38', 'note': 'warm grey mixer FX band'},
                {'id': 'mixer_fx_select', 'rect': [323.6, 143.1, 361.3, 195.0], 'color': '#3c3936'},
                {'id': 'mixer_faders', 'rect': [180.9, 195.0, 361.3, D], 'color': '#1a1a1b', 'note': 'darker fader plate (cue keys, faders, crossfader, headphone knobs)'},
                {'id': 'deck_right', 'rect': [361.3, 0, W, D], 'color': '#262628', 'note': 'the right deck is the left deck moved 360.8 mm right, not mirrored'}],
            'seams': [{'x': 180.9, 'y0': 0.5, 'y1': D - 0.5, 'width_mm': 0.7, 'c': 'photo', 'src': REAL}, {'x': 361.3, 'y0': 0.5, 'y1': D - 0.5, 'width_mm': 0.7, 'c': 'photo', 'src': REAL},
                      {'x': 323.6, 'y0': 0.5, 'y1': D - 0.5, 'width_mm': 0.6, 'c': 'photo', 'src': REAL},
                      {'y': 143.1, 'x0': 180.9, 'x1': 361.3, 'width_mm': 0.6, 'c': 'photo', 'src': REAL}, {'y': 195.0, 'x0': 180.9, 'x1': 361.3, 'width_mm': 0.6, 'c': 'photo', 'src': REAL}],
            'end_caps': None,
            'front_fascia': {'print': 'large maker wordmark at the left of the front face; label bars CROSSFADER and PHONES OUT', 'controls': [c['id'] for c in front]},
            'feet': {'count': 6, 'shape': 'rectangular rubber pads', 'size_mm': V([32.0, 23.0], 'photo', UNDER, 'from the 800 px dealer underside photo, about +-3 mm'),
                     'height_mm': V(2.0, 'est', R6), 'centres_mm': [{'x': 29.0, 'y': 22.0}, {'x': 271.0, 'y': 22.0}, {'x': 513.0, 'y': 22.0},
                                                                   {'x': 29.0, 'y': 309.0}, {'x': 271.0, 'y': 309.0}, {'x': 513.0, 'y': 309.0}],
                     'conf': {'pos': 'photo', 'tol_mm': {'pos': 4.0}}, 'src': UNDER},
            'underside': {'screws': V(30, 'photo', UNDER, 'about 30 screw holes'), 'label': {'text': ['rating label in the centre'], 'c': 'photo'},
                          'grips': 'ribbed hand-grip recesses at both ends', 'sticker': 'warranty sticker', 'finish': 'black plastic'},
            'side_insets': [],
            'engine': {'body_color': '#1c1c1e', 'face_color': '#161618', 'top_color': '#262628', 'legend_color': '#e6e7ea', 'legend_dim_color': '#a6a8ad',
                       'top_roughness': 0.7, 'body_roughness': 0.75},
            'top_plate_finish': 'matte dark grey plates (decks lighter than the mixer), warm grey FX and tempo insets, gloss black glass around the screens, white legends'},
        'materials': [
            {'part': 'housing (shell)', 'material': V('plastic', '3p', BON, '"mattschwarzem Kunststoff"'), 'finish': 'matte black', 'color': '#1c1c1e'},
            {'part': 'top plates', 'material': V('plastic plates', 'est', None, 'separate plates with visible seams'), 'finish': 'matte dark grey', 'color': '#343436'},
            {'part': 'FX and tempo insets', 'material': V('plastic, warm grey', 'photo', R3), 'finish': 'satin warm grey', 'color': '#57534e'},
            {'part': 'display glass', 'material': V('glass or acrylic', 'est', None), 'finish': 'gloss black', 'color': '#060607'},
            {'part': 'jog top', 'material': V('metal', '3p', BON, '"mattsilbernen Oberflaeche"; NI calls it a metal top'), 'finish': 'brushed matte silver', 'color': '#b8babe'},
            {'part': 'jog rim', 'material': V('rubberised', '3p', BON, '"gummierten Rand"'), 'finish': 'black, slanted knurl', 'color': '#1b1b1d'},
            {'part': 'knobs', 'material': V('plastic caps on silver rings', 'photo', R3), 'finish': 'black ribbed, white pointer; mixer FX knobs with brushed chrome tops', 'color': '#18191b'},
            {'part': 'pads', 'material': V('silicone, translucent', 'photo', REAL), 'finish': 'white when off, RGB lit', 'color': '#f4f4f6'},
            {'part': 'keys', 'material': V('plastic caps with lit legends', 'photo', R3), 'finish': 'dark grey', 'color': '#29292b'},
            {'part': 'CUE / PLAY', 'material': V('brushed metal-look caps in chrome-rimmed frames', 'photo', R3), 'finish': 'dark radial brushed, lit legend', 'color': '#2a2a2c'},
            {'part': 'fader caps', 'material': V('plastic', 'est', None), 'finish': 'black with a chrome strip', 'color': '#1c1d20'},
            {'part': 'feet', 'material': V('rubber', 'photo', UNDER), 'finish': 'black', 'color': '#0f0f10'}],
        'specs': {
            'release': V('2018', '3p', 'raw/pages/review-djtechtools-2018.txt'),
            'price': [V('$899 / GBP 839 / EUR 899', '3p', 'raw/pages/review-digitaldjtips.txt'), V('$939', '3p', 'raw/pages/review-djtechtools-2018.txt'),
                      V('UVP 899 EUR; 879 EUR street', '3p', BON), V('$999 (Guitar Center and zZounds, saved 2026-12-17)', '3p', 'raw/pages/retailer-guitarcenter.txt')],
            'software': [V('Traktor Pro 3 (included)', 'pub', CMP), V('Mixxx via HID (screens not supported)', '3p', 'raw/pages/mixxx-manual_native_instruments_traktor_kontrol_s4_mk3.txt')],
            'decks': V('4 software decks on 2 physical decks (deck select A/C, B/D)', 'pub', MTXT), 'channels': 4,
            'jog': {'type': V('motorised Haptic Drive jog wheels: Jog, TT (turntable) and Grid modes', 'pub', CMP),
                    'top_diameter_mm': [V(117.7, 'photo', MAN, 'metal top'), V(120, '3p', BON, '"Oberflaechendurchmesser von zwoelf Zentimetern"')],
                    'outer_diameter_mm': V(140.0, 'photo', MAN, 'rubber rim at the panel; not published'),
                    'led_ring': V('RGB LED ring around each jog: rotation, tempo and deck colour (A/B blue, C/D orange)', '3p', BON),
                    'size_in': V('5 inch', '3p', 'raw/pages/review-djtechtools-2018.txt', '"a 5\u201d jog wheel"')},
            'pads': V('16 RGB pads (8 per deck)', 'pub', CMP),
            'displays': V('2 colour displays, 4 x 3 cm', '3p', BON),
            'faders': {'channel_mm': V(45, '3p', BON), 'crossfader_mm': V(45, '3p', BON), 'tempo_mm': V(80, 'photo', MAN, 'printed scale; not published'),
                       'type': V('Carbon Protect faders', '3p', BON), 'crossfader_curve': V('adjustable on the front', 'pub', MTXT)},
            'counts': V('7 faders, 32 knobs, 6 push encoders, 16 RGB pads, 76 buttons', '3p', BON),
            'fx': V('2 FX units (4 knobs + 4 buttons each); Mixer FX per channel with 4 selectable effects + filter', 'pub', MTXT),
            'audio': {'interface': V('24 bit / 96 kHz', 'pub', SPEC), 'inputs': V('4 stereo: 2 phono/line (A, B), 2 line (C, D); MIC C 6.35 mm (rear), MIC D XLR combo (front)', 'pub', MTXT),
                      'outputs': V('MAIN XLR + RCA, BOOTH 6.35 mm TRS, headphones 3.5 + 6.35 mm', 'pub', MTXT),
                      'ad_converter': V('Cirrus Logic CS5368', 'pub', SPEC), 'da_converter': V('Cirrus Logic CS4385', 'pub', SPEC),
                      'line_in': {'dnr_db': V(110, 'pub', SPEC, 'A-weighted'), 'fr': V('20 Hz - 20 kHz, +0.1/-0.05 dB', 'pub', SPEC), 'thd_n': V('0.002 %', 'pub', SPEC)},
                      'mic_in': {'dnr_db': V(104, 'pub', SPEC, 'A-weighted @ 1 kHz'), 'fr': V('20 Hz - 20 kHz, +0.04/-2.7 dB', 'pub', SPEC)},
                      'phono_in': {'impedance': V('48.5 kOhm', 'pub', SPEC), 'dnr_db': V(78, 'pub', SPEC, 'A-weighted @ 1 kHz')},
                      'line_out_xlr_booth': {'dnr_db': V(110, 'pub', SPEC), 'fr': V('20 Hz - 20 kHz, +0.4/-0.2 dB', 'pub', SPEC), 'thd_n': V('0.001 %', 'pub', SPEC)},
                      'line_out_rca': {'dnr_db': V(110, 'pub', SPEC), 'fr': V('20 Hz - 20 kHz, +0.6/-0.2 dB', 'pub', SPEC), 'thd_n': V('0.001 %', 'pub', SPEC)},
                      'headphones': {'load': V('33 Ohm', 'pub', SPEC), 'dnr_db': V(104, 'pub', SPEC), 'fr': V('20 Hz - 20 kHz, +0.4/-0.3 dB', 'pub', SPEC)},
                      'dac_note': V('24 bit, 114 dB Cirrus Logic DAC', '3p', 'raw/pages/review-djtechtools-2018.txt')},
            'drivers': V('Core Audio, WASAPI, ASIO, DirectSound', 'pub', SPEC),
            'system_requirements': V('macOS 10.13-12 or Windows 10/11, Intel Core i5 (or Apple M1 with Rosetta 2), 4 GB RAM', 'pub', SPEC),
            'power': {'supply': V('external power supply required', 'pub', 'raw/pages/ni-support_which-ni-hardware-devices-require-a-power-supply.txt'),
                      'rating': V('15 V DC, 2.66 A', 'photo', 'raw/photos-other/bonedo_19_Traktor_Kontrol_S4_Mk3.jpg', 'rear label; also on the manual rear drawing'),
                      'standalone': V('no standalone mixer mode: the unit needs the computer connected', '3p', BON)},
            'usb': V('USB-B to the computer plus one USB-A hub port', 'pub', MTXT), 'midi': V('HID device; MIDI mapping possible in Traktor Pro 3.0.2+; no MIDI DIN', '3p', BON),
            'box_contents': V(['controller', 'USB cable', 'power supply with plug adapters', '4 stickers', 'software download information'], '3p', BON),
            'box_mm': [V([580, 375, 135], '3p', BON), V('23 x 15 x 6 in, 12 lb shipping', '3p', 'raw/pages/retailer-zzounds-wayback2022.txt')]},
        'io': [{'panel': c['surface'], 'id': c['id'], 'type': c['style'], 'role': c['name'], 'count': 1} for c in rear + front],
        'top_panel': {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': TOP_PRINTS,
                      'print_source': 'legends are drawn by the engine from this record (our own text, white on the dark plates); brand_mark zones stay blank'},
        'left_panel': {'size_mm': [D, TOPZ], 'controls': [], 'prints': END_PRINTS},
        'right_panel': {'size_mm': [D, TOPZ], 'controls': [], 'prints': END_PRINTS},
        'front_panel': {'controls': front, 'prints': FRONT_PRINTS},
        'rear_panel': {'controls': rear, 'prints': REAR_PRINTS},
        'internals': {
            'known': ['Audio interface 24 bit / 96 kHz with a Cirrus Logic CS5368 A/D and a CS4385 D/A (maker specifications).',
                      'Motorised Haptic Drive jogs: a motor under each jog turns the wheel in TT mode and gives haptic feedback at cue points (maker; bonedo: magnet motors).',
                      'HID device for keys, knobs, faders and LEDs, with an extended protocol for the motorised jogs; the screens are fed over USB bulk transfer (Mixxx manual).',
                      'Needs its 15 V / 2.66 A power supply; no standalone mixer mode (NI support, bonedo).',
                      'Channel faders solder into the PCB; Mini Innofaders have been fitted as replacements (NI community thread 49707).',
                      'Faders cannot be recalibrated by the user (NI calibration article).'],
            'not_known': ['board layout and chip set other than the converters', 'fader, pot and encoder part numbers', 'jog motor type and drive electronics',
                          'display panel part', 'internal bracing'],
            'photos': ['raw/internals/nicommunity_46433_img-1729.jpg (user photo of an opened jog / upper section)'],
            'note': 'No teardown, service manual, exploded view or spare-parts list exists for this unit (raw/NOT-FOUND.md).'},
        'models_3d': {'exact': None, 'nearest': [{'where': 'Gumroad (aecii)', 'what': 'user model of this unit for Blender / Unity / VRChat', 'used': False},
                                                 {'where': 'CGTrader', 'what': 'bundle with a "Vapor Gray" S4, generation not stated', 'used': False},
                                                 {'where': 'TurboSquid 726129', 'what': 'S4 MK1, wrong generation', 'used': False}],
                      'searched': ['Sketchfab API', 'Gumroad', 'CGTrader', 'TurboSquid', 'GrabCAD', 'Thingiverse', 'Printables (wall)'],
                      'note': 'recorded only; never downloaded, imported or traced. Our model is procedural from this dossier.'},
        'reference_files': ref_files, 'reference_links': ref_links,
        'gaps': [
            'No vector drawing: the manual top overview is a 2235 x 1502 raster in every revision; positions are measured on it at 4.12 px per mm (about +-0.5 mm).',
            'Published depth 339 mm does not match the 331.2 mm top face that every image gives at the published width.',
            'Heights are estimates from the straight rear render (knobs, jog, encoders, fader caps about +-2 mm); the maker states none.',
            'Feet: size and positions from one 800 px dealer underside photo (about +-4 mm); foot height estimated.',
            'No teardown, service manual, schematic, spare parts or FCC photos: internals are function level only.',
            'No MIDI/HID chart from the maker.',
            'Lit colours of keys, pads and the jog ring are as rendered by the maker; in use they are set by the software.',
            'Front and rear socket positions come from the manual\'s raster face drawings (about 5.9 px per mm), +-1 mm.',
            'End faces only seen in two padded dealer images.']}
    for c in controls + front + rear:
        for k in [k for k, v in c.items() if v is None]: del c[k]
    for p in TOP_PRINTS:
        for k in [k for k, v in p.items() if v is None]: del p[k]
    json.dump(d, open(f'{out}/dossier.json', 'w'), indent=1, ensure_ascii=False)
    n = {}
    for c in controls: n[c['section']] = n.get(c['section'], 0) + 1
    print('top', len(controls), n, 'front', len(front), 'rear', len(rear), 'prints', len(TOP_PRINTS), 'refs', len(ref_files), len(ref_links))

if __name__ == '__main__': main(sys.argv[1], sys.argv[2])
