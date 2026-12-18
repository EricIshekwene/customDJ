"""Build the dossier.json for the 2-channel controller with a backlit bottom shell (traktor-mx2).

usage: python3 -I tools/build_dossier.py <raw/sources.json> <out dir>

No vector drawing exists (the manual's top overview is a raster render, see work/vector-scan.txt: at most 19 vector
paths on any page). Positions were measured on the maker's straight-down press-kit render (presskit top, 5000 x 5000
RGBA on a transparent background), scaled so the top face is the published 511.4 mm wide:
  px = 479.5 + 7.888 * x_mm,  py = 1198.5 + 7.888 * y_mm
(body edges at px 480..4513 and 1199..3745; the depth comes out at 322.9 mm against the published 323.1, -0.06 %).
Holes and keys were found as dark outline gaps (tools/outlines.py), round holes refined by a circle fit to the
gap's outer edge (tools/circfit.py, rms 0.05-0.07 mm), lit legends and rings with tools/litblobs.py, fader slots
with tools/runs.py / darkruns.py, insets with tools/texture.py. The render camera is a perspective one about 5.4 m
above: panel-level outlines carry no parallax, tall parts lean outward (knob pointers up to 14 deg, jog top-plate
circles 0.7-1.3 mm), so every position here is taken at panel level. Heights come from the straight rear render
(7.853 px/mm) and the front render.
"""
import json, sys, datetime

TOPR = 'raw/photos-official/presskit_clean_ni-traktor-mx2-1_top_5000.png'
ANG2 = 'raw/photos-official/presskit_clean_ni-traktor-mx2-2_angle_5000.png'
ANG3 = 'raw/photos-official/presskit_clean_ni-traktor-mx2-3_angle_5000.png'
FRONTR = 'raw/photos-official/presskit_clean_ni-traktor-mx2-5_front_5000.png'
REARR = 'raw/photos-official/presskit_clean_ni-traktor-mx2-6_rear_5000.png'
UNDER = 'raw/photos-retailer/thomann_626007_20518851_underside.jpg'
TH_FRONT = 'raw/photos-retailer/thomann_626007_20518856_front.jpg'
TH_REAR = 'raw/photos-retailer/thomann_626007_20518841_rear.jpg'
BS_BACK = 'raw/photos-retailer/thomann_bstock_626007_back.jpg'
BS_MAIN = 'raw/photos-retailer/thomann_bstock_626007.jpg'
WOOD = 'raw/photos-retailer/woodbrass_native-instruments-traktor-mx2_top_1500.png'
SPEC = 'raw/pages/ni_specifications.txt'
MAN = 'raw/manuals/Traktor_MX2_user_guide-en.pdf'
BLOG = 'raw/pages/ni_blog_designing-interview.txt'
DJT = 'raw/pages/review_digitaldjtips.txt'
DJTT = 'raw/pages/news_djtechtools-launch.txt'
MR = 'raw/pages/review_musicradar.txt'
XF = 'raw/pages/review_crossfader.txt'
THB = 'raw/pages/retailer_thomann-bstock.txt'
THG = 'raw/pages/retailer_thomann-gb.txt'
WB = 'raw/pages/retailer_woodbrass-blog.txt'
MM = 'raw/pages/review_mixtapemadness.txt'
FAQ_URL = 'https://www.native-instruments.com/en/products/traktor/dj-controllers/traktor-mx2/faqs/'

W, D = 511.4, 323.1      # top face (published width and depth; the render gives 322.9 deep at this width)
DX = 312.91              # right deck = left deck moved right, not mirrored (FX knobs 312.91-312.93, pads 312.91)
TOPZ = 43.7              # top face above the desk (rear render: top edge 43.68 mm above the desk line)
SHELL_Z = 23.0           # black upper shell from here up; smoky translucent lower shell below (rear render 23.05)
FOOT = 1.65              # feet visible under the shell (rear render)

BLUE, GREEN, ORANGE, RED, YELLOW, WHITE = '#2a5ae0', '#58c22b', '#e0801e', '#d03030', '#ccac1e', '#d8d9dc'
TEAL = '#46bd75'
KEYCAP, PADCAP = '#2a2a2c', '#2c2c2e'

def V(v, c, src=None, note=None):
    d = {'v': v, 'c': c, 'src': src}
    if note: d['note'] = note
    return d

def conf(pos='photo', size='photo', h='est', tp=0.3, ts=0.5, th=2.0):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}

controls = []
def add(**c):
    c.setdefault('surface', 'top'); c.setdefault('conf', conf()); c.setdefault('src', TOPR)
    controls.append(c); return c

def key(cid, sec, name, ref, x, y, hw, hd, light, cap_text=None, cap_icon=None, h=2.0, **kw):
    """rect key: hw x hd is the dark outline gap measured on the render; cap = gap - 0.7, opening = gap + 0.6"""
    return add(id=cid, section=sec, type='button', name=name, manual_ref=ref, x=round(x, 2), y=round(y, 2), w=round(hw - 0.7, 2), d=round(hd - 0.7, 2), h=h,
               hole={'w': round(hw + 0.6, 2), 'd': round(hd + 0.6, 2)}, corner_r=kw.pop('corner_r', 1.2), shape='rounded_rect', style=kw.pop('style', 'legend'),
               light=light, cap_text=cap_text, cap_icon=cap_icon, cap_color=kw.pop('cap_color', KEYCAP), **kw)

def rkey(cid, sec, name, ref, x, y, hole, cap, light, ring=True, text=None, h=2.0, **kw):
    """round key: dark cap; most carry a lit ring (10 mm) with the legend inside it, drawn by model/extra.js"""
    c = add(id=cid, section=sec, type='button', name=name, manual_ref=ref, x=round(x, 2), y=round(y, 2), dia=cap, hole_dia=round(hole + 0.6, 2), h=h, shape='round',
            style=kw.pop('style', 'round_ring cap_lit'), light=light, cap_text=text, cap_color='#202022', **kw)
    if ring: c['ring_light'] = {'dia': 10.0, 'line_mm': 0.55, 'color': light, 'c': 'photo', 'note': 'thin lit ring inside the cap, legend inside the ring (extra.js)'}
    return c

KNOB_NOTE = ('dark gap 21.6 mm in the panel; thin black flange 19.2 mm; body 12.1 mm, smooth below and knurled on its upper 9.5 mm (rear render); '
             'smooth top disc 9.5 mm; a thin pointer fin runs down the side and stands 2.1 mm above the top, white edge seen from above')
def knob(cid, sec, name, ref, x, y, hole=21.58, fn=None, **kw):
    return add(id=cid, section=sec, type='knob', name=name, manual_ref=ref, x=round(x, 2), y=round(y, 2), dia=12.1, skirt_dia=19.2, hole_dia=hole, h=16.4,
               shape='round', style='smooth top_pointer_only', knurl={'z0': 6.9, 'z1': 15.8, 'count': 60, 'note': 'knurl on the upper part only (extra.js)'}, angle_deg=0, pointer_fin={'h_mm': 2.1, 'w_mm': 0.8, 'top_color': '#e8e8ea'},
               function=fn, note=KNOB_NOTE, conf=conf(h='photo', th=0.8), **kw)

# ------------------------------------------------------------------ decks
PADS = {'deck_left': [BLUE, BLUE, GREEN, BLUE, BLUE, ORANGE, ORANGE, BLUE],
        'deck_right': [ORANGE, TEAL, TEAL, TEAL, TEAL, TEAL, TEAL, TEAL]}
for side, dx, n in (('deck_left', 0.0, 1), ('deck_right', DX, 2)):
    X = lambda x: round(x + dx, 2)
    ring = ORANGE if side == 'deck_left' else GREEN
    for k, x in enumerate((24.04, 54.14, 84.23, 114.30), 1):
        knob(f'{side}.fx_knob{k}', side, f'FX Unit {n} knob {k}', 'Deck 6 (FX Unit)', X(x), 18.07, fn=f'FX Unit {n}: dry/wet (1) or effect parameter {k}, per the FX Unit mode')
    for k, x in enumerate((24.07, 54.16, 84.26, 114.34), 1):
        rkey(f'{side}.fx_button{k}', side, f'FX Unit {n} button {k}', 'Deck 6 (FX Unit)', X(x), 44.20, 21.3, 20.2, ring,
             function=f'FX Unit {n} button {k}: effect on/off; SHIFT + 1 cycles the FX Unit mode',
             note='round key, no legend: a 10 mm lit ring only (orange on the left unit, green on the right in the maker render: the ring shows the FX Unit mode)')
    key(f'{side}.fav', side, 'FAV (favourites)', 'Browse 1', X(158.59), 12.73, 12.17, 10.27, BLUE, cap_text='FAV', function='hold: the Browse encoder selects favourites')
    key(f'{side}.prep_list', side, 'Preparation List (star)', 'Browse 2', X(174.69), 12.74, 12.17, 10.27, BLUE, cap_text='\u2605', function='adds the selected track to the Preparation List')
    add(id=f'{side}.browse', section=side, type='encoder', name='Browse encoder (push)', manual_ref='Browse 3', x=X(166.67), y=36.83, dia=22.0, skirt_dia=26.0, hole_dia=28.65, h=14.4,
        shape='round', style='encoder_large', top_disc_dia=16.5, function='turn: select a track; push: load it into the deck; seeks in the Preview Player',
        note='dark gap 28.65 mm; flange 26 mm; body 22 mm (rear render), knurled on its upper 7.6 mm; smooth top disc 16.5 mm; no pointer', conf=conf(h='photo', th=1.0))
    key(f'{side}.preview', side, 'Preview Player', 'Browse 5', X(158.58), 60.92, 12.17, 10.27, BLUE, cap_icon='play', function='loads the selected track into the Preview Player and plays it')
    key(f'{side}.view', side, 'VIEW', 'Browse 4', X(174.69), 60.91, 12.17, 10.27, BLUE, cap_text='VIEW', function='maximises or minimises the Browser view')
    rkey(f'{side}.flx', side, 'Flux (FLX)', 'Deck 5', X(29.97), 84.08, 16.22, 14.8, RED, text='FLX', function='Flux mode on/off')
    rkey(f'{side}.rev', side, 'Reverse (REV)', 'Deck 4', X(16.92), 102.70, 16.22, 14.8, RED, text='REV', function='hold: reverse playback with Flux')
    rkey(f'{side}.tt', side, 'TT (Turntable mode)', 'Deck 8', X(168.60), 84.08, 16.22, 14.8, BLUE, text='TT', function='jog wheel to Turntable mode')
    rkey(f'{side}.jog_mode', side, 'JOG (Jog mode)', 'Deck 8', X(181.64), 102.70, 16.22, 14.8, BLUE, text='JOG', function='jog wheel to Jog mode',
         note='drawn darker than TT in the maker render (the inactive mode)', dim=True)
    add(id=f'{side}.jog', section=side, type='jog_wheel', name='Touch-sensitive jog wheel (top plate and outer ring)', manual_ref='Deck 9', x=X(99.10), y=146.50,
        dia=153.9, top_dia=125.0, recess_dia=157.8, h=13.5, shape='round', style='jog cone', top_finish='satin', top_color='#1f1f21', rim_color='#1a1a1c', rim_ribs=0,
        shaped_profile={'rz': [[76.95, 0.0], [70.6, 12.6], [70.2, 13.25], [69.6, 13.5], [68.0, 13.35], [65.2, 12.75], [64.3, 12.85], [63.2, 13.35], [62.5, 13.5]],
                        'note': 'r, z (mm above the panel), outside in: ridged steep wall from 153.9 mm at the panel to 141 mm near the top, rounded lip, '
                                'dark sloping inner band (dia 130-139, dark in the top render) and a light rounded edge (125-129.5) round the flat top plate (125); drawn by extra.js'},
        knurl={'count': 360, 'twist_deg': 25, 'r0': 76.95, 'r1': 70.6, 'z1': 12.6,
               'note': 'slanted ridges over the whole wall: about 25 deg from vertical and 1.3 mm apart in the straight rear render ("ridged edge", maker blog)'},
        marker={'r0': 30.8, 'r1': 54.8, 'w_mm': 0.4, 'color': '#e6e7ea', 'angle_deg': 0, 'note': 'white line on the top plate toward the rear (12 o\'clock), y 91.7-115.7'},
        profile='flat, finely grained dark grey top plate 125 mm, 13.5 mm above the panel (rear render: flat silhouette top 57.2 mm above the desk); '
                'ridged wall seen from above between 141 and 153.9 mm; a 157.8 mm dark well round it',
        function='TT mode: top plate holds/scratches, outer ring bends; JOG mode: the whole wheel bends; SHIFT + top plate: fast seek',
        size_check='NI FAQ (live page, WebFetch 2026-12-18): "the same size as Traktor S4\'s jog wheels, but they are not motorized". S4 MK3 dossier: 140 mm at the panel, '
                   'top 117.7, well 155; here 153.9 at the panel, top plate 125, well 157.8: the same class, recorded side by side, not forced',
        conf=conf(size='photo', h='photo', ts=1.0, th=0.8))
    key(f'{side}.shift', side, 'SHIFT', 'Deck 3', X(23.99), 227.38, 24.09, 10.02, '#bfc0c4', cap_text='SHIFT', function='hold for the secondary functions',
        note='light grey legend, not lit in the render')
    key(f'{side}.sync', side, 'Sync (SNC)', 'Deck 10', X(166.45), 227.36, 12.17, 10.14, BLUE, cap_text='SNC', function='syncs the deck to the Tempo Master (red when out of sync)')
    key(f'{side}.master', side, 'Master (MST)', 'Deck 10', X(182.45), 227.37, 12.17, 10.14, BLUE, cap_text='MST', function='makes this deck the Tempo Master; SNC + MST: reset the software tempo fader')
    for cid, nm, ref, x, fn in (('move', 'Move encoder (push)', 'Deck 12', 60.91, 'turn: beat jump / move the loop; push: loop on/off'),
                                ('loop', 'Loop encoder (push)', 'Deck 14', 137.63, 'turn: loop size; push: loop on/off')):
        add(id=f'{side}.{cid}', section=side, type='encoder', name=nm, manual_ref=ref, x=X(x), y=242.98, dia=15.5, skirt_dia=19.0, hole_dia=21.62, h=15.0,
            shape='round', style='encoder', top_disc_dia=11.0, function=fn, note='dark gap 21.6 mm; flange 19 mm, knurled body about 15.5 mm, smooth top disc about 11.5 mm, no pointer',
            conf=conf(h='est', th=2.0))
    key(f'{side}.keylock', side, 'Keylock', 'Deck 13', X(99.22), 243.05, 21.93, 9.76, BLUE, cap_icon='note', icon_print='two_notes',
        function='key lock on/off; hold + Move/Loop: key in semitones')
    rkey(f'{side}.cue', side, 'CUE', 'Deck 2', X(24.08), 263.74, 28.96, 27.8, BLUE, ring=False, text='CUE', h=2.5, style='transport cap_lit', function='cue (floating cue point)')
    rkey(f'{side}.play', side, 'PLAY', 'Deck 1', X(24.08), 298.85, 28.96, 27.8, GREEN, ring=False, text='PLAY', h=2.5, style='transport cap_lit', function='play / pause (bright green while playing)')
    for k, (cid, nm, icon) in enumerate((('hotcue', 'Hotcue mode', 'hotcue'), ('stems', 'Stem mode', 'stems'), ('pattern', 'Pattern mode', 'pattern'), ('flux_loop', 'Flux Loop mode', 'flux_loop'))):
        lit = not (cid == 'pattern' and side == 'deck_left')
        key(f'{side}.{cid}', side, f'{nm} (pad mode)', f'Pads {k + 1}', X((60.91, 86.44, 112.01, 137.61)[k]), 265.14, 21.93, 9.76, BLUE if lit else '#8a8b8f',
            icon_print=icon, function=f'pad mode: {nm.lower()}',
            note=None if lit else 'grey (unlit) in the maker render: Pattern mode needs the FX Unit in Pattern Player mode')
    for r, y in enumerate((285.19, 304.76)):
        for ci, x in enumerate((60.85, 86.46, 112.05, 137.61)):
            k = r * 4 + ci
            add(id=f'{side}.pad{k + 1}', section=side, type='performance_pad', name=f'Pad {k + 1}', manual_ref='Deck 16', x=X(x), y=y, w=21.4, d=15.2, h=2.5,
                hole={'w': 22.7, 'd': 16.5}, corner_r=1.0, shape='rounded_rect', style='rubber_grey ring_lit', cap_color=PADCAP, light='RGB', photo_color=PADS[side][k],
                ring_light={'w': 13.6, 'd': 7.6, 'line_mm': 0.6, 'r': 1.4, 'c': 'photo', 'note': 'lit rounded-rect ring in the middle of a dark grey pad (extra.js)'},
                function='hotcues, stems, Pattern Player steps or Flux loops, per the pad mode', pad_number=k + 1,
                note='dark grey pad with a lit ring, colours as in the maker render (they follow the software)')
    add(id=f'{side}.tempo', section=side, type='pitch_fader', name='Tempo fader', manual_ref='Deck 11', x=X(174.56), y=279.0,
        slot={'x': X(174.56), 'y0': 245.62, 'y1': 313.06, 'w': 3.17}, travel_mm=63, travel=V(63, 'est', TOPR, 'slot 67.4 mm long (245.6-313.1); travel not published'),
        cap={'w': 19.7, 'd': 17.7, 'h': 13.0, 'color': '#1d1d1f', 'finish': 'black saddle: raised front and rear ends, recessed middle with a white line', 'line_color': '#e8e8ea', 'shape': 'saddle'},
        orientation='vertical', function='deck tempo (absolute or relative mode)', conf=conf(h='est', th=2.0))

# ------------------------------------------------------------------ mixer
for L, x, xa, xb, sgn in (('a', 219.62, 213.54, 226.43, -1), ('b', 291.83, 285.76, 298.66, 1)):
    s = 'mixer'
    knob(f'mixer.gain_{L}', s, f'GAIN channel {L.upper()}', 'Mixer channel 1', x, 18.04 if L == 'a' else 18.05, fn='channel input level')
    key(f'mixer.fx_assign_{L}_left', s, f'FX Assign left (FX Unit 1) channel {L.upper()}', 'Mixer channel 2', xa, 42.74, 12.3 if L == 'a' else 12.17, 10.14, ORANGE,
        cap_text='\u2190', function='sends the channel to the left FX Unit (orange: Group/Single mode, green: Pattern Player)')
    key(f'mixer.fx_assign_{L}_right', s, f'FX Assign right (FX Unit 2) channel {L.upper()}', 'Mixer channel 2', xb, 42.74, 11.66 if L == 'a' else 12.17, 10.14, GREEN,
        cap_text='\u2192', function='sends the channel to the right FX Unit')
    for band, y, ref in (('hi', 67.59, 'Mixer channel 3'), ('mid', 97.68, 'Mixer channel 3'), ('low', 127.77, 'Mixer channel 3')):
        knob(f'mixer.{band}_{L}', s, f'{band.upper()} channel {L.upper()}', ref, x if L == 'a' else 291.83, y, fn=f'EQ {band} band (centre = flat)')
    knob(f'mixer.mixer_fx_{L}', s, f'Mixer FX amount channel {L.upper()}', 'Mixer channel 4', 219.61 if L == 'a' else 291.82, 159.69,
         fn='filter + Mixer FX amount (centre = off)')
    rkey(f'mixer.mixer_fx_on_{L}', s, f'Mixer FX on (FX) channel {L.upper()}', 'Mixer channel 5', 219.65 if L == 'a' else 291.86, 184.21 if L == 'a' else 184.20, 21.3, 20.2,
         ORANGE, text='FX', function='Mixer FX on/off on the channel; its colour shows the selected Mixer FX')
    key(f'mixer.cue_{L}', s, f'Cue (headphones) channel {L.upper()}', 'Mixer channel 6', 219.57 if L == 'a' else 291.83, 209.11, 24.09, 10.02, BLUE, cap_icon='headphones',
        function='adds the channel to the headphone cue')
    add(id=f'mixer.fader_{L}', section=s, type='channel_fader', name=f'Channel fader {L.upper()}', manual_ref='Mixer channel 7', x=219.70 if L == 'a' else 291.83, y=233.1,
        slot={'x': 219.70 if L == 'a' else 291.83, 'y0': 229.3, 'y1': 281.88, 'w': 3.17}, travel_mm=45,
        travel=V(45, 'est', TOPR, 'visible slot 236.9-281.9 below the cap at its top position (centre 233.1); slot top hidden under the cap; travel not published'),
        cap={'w': 19.8, 'd': 7.4, 'h': 16.0, 'color': '#1d1d1f', 'finish': 'black, white line across the top', 'line_color': '#e8e8ea'},
        orientation='vertical', function='channel level (cap drawn at the top position, as in the render)', conf=conf(h='est', th=2.0))
add(id='mixer.main', section='mixer', type='knob', name='MAIN level', manual_ref='Mixer output 1', x=255.73, y=18.04, dia=12.1, skirt_dia=19.2, hole_dia=21.59, h=16.4,
    shape='round', style='smooth top_pointer_only', knurl={'z0': 6.9, 'z1': 15.8, 'count': 60, 'note': 'knurl on the upper part only (extra.js)'}, angle_deg=0, pointer_fin={'h_mm': 2.1, 'w_mm': 0.8, 'top_color': '#e8e8ea'}, function='main output level', note=KNOB_NOTE,
    conf=conf(h='photo', th=0.8))
add(id='mixer.main_clip_led', section='mixer', type='led_meter', name='MAIN clip LED', manual_ref='Mixer output 1', x=255.62, y=38.35,
    leds={'count': 1, 'pitch': 1, 'dia': 2.2, 'colors': [ORANGE], 'lit': 1}, orientation='vertical', function='lights orange when the main output clips', conf=conf(size='photo'))
for L, x in (('a', 243.93), ('b', 267.40)):
    add(id=f'mixer.meter_{L}', section='mixer', type='led_meter', name=f'Channel level meter {L.upper()}', manual_ref='Mixer output 2', x=x, y=56.44,
        leds={'count': 9, 'pitch': 4.51, 'y0': 38.4, 'dia': 2.2, 'colors': [ORANGE, ORANGE] + [BLUE] * 7, 'lit': 9}, orientation='vertical',
        function='pre-fader level, 9 LEDs: 2 orange on top, 7 blue', conf=conf(size='photo'))
knob('mixer.cue_mix', 'mixer', 'Headphones MIX', 'Mixer output 3', 255.72, 97.68, fn='cue / main blend in the headphones')
knob('mixer.cue_vol', 'mixer', 'Headphones VOL', 'Mixer output 4', 255.73, 127.77, fn='headphone volume')
for i, (x, y, col) in enumerate(((248.70, 157.94, RED), (262.68, 157.94, GREEN), (248.67, 171.92, BLUE), (262.73, 171.91, YELLOW)), 1):
    key(f'mixer.fx_select_{i}', 'mixer', f'Mixer FX Select {i}', 'Mixer output 5', x, y, 10.27, 10.14, col, cap_text=str(i), function=f'selects Mixer FX {i} (set in the Preferences)')
key('mixer.filter', 'mixer', 'FILTER (Mixer FX select)', 'Mixer output 5', 255.70, 185.97, 24.34, 10.14, ORANGE, cap_text='FILTER', function='selects the plain filter as Mixer FX')
rkey('mixer.mic', 'mixer', 'MIC (mute / unmute)', 'Mixer output 6', 255.75, 209.13, 16.22, 14.8, BLUE, text='MIC', function='mutes / unmutes the microphone in the main mix')
add(id='mixer.crossfader', section='mixer', type='crossfader', name='Crossfader', manual_ref='Mixer 3', x=255.0, y=304.95,
    slot={'y': 304.95, 'x0': 232.31, 'x1': 279.22, 'w': 3.3}, travel_mm=44, travel=V(44, 'est', TOPR, 'slot 46.9 mm long (232.3-279.2); travel not published'),
    cap={'w': 7.0, 'd': 20.3, 'h': 16.5, 'color': '#1d1d1f', 'finish': 'black, white line along the top', 'line_color': '#e8e8ea'},
    orientation='horizontal', function='crossfader (assign and curve are set in the software)', conf=conf(h='est', th=2.0))

# ------------------------------------------------------------------ printed layer
P = []
def pr(**p): P.append(p); return p
DIMG = '#8c8d91'
deck = []
def dp(**p): deck.append(p); return p
dp(id='deck_left.fx_inset', kind='raised_inset', rect=[11.0, 5.6, 128.5, 57.0], r=1.2, color='#161617',
   note='flat textured (fine leather-grain) panel behind the FX Unit; texture by tools/texture.py on the render', src=TOPR)
dp(id='deck_left.fx_inset_grain', kind='printed_pattern', rect=[11.0, 5.6, 128.5, 57.0], step_mm=0.55, dot_mm=0.22, color='#1e1e20')
dp(id='deck_left.jog_well', kind='recess_ring', centre=[99.10, 146.50], r0=76.95, r1=78.9, color='#0a0a0b', note='dark well round the jog (153.9-157.8 mm)')
dp(id='deck_left.sync_dash', kind='printed_line', rect=[173.2, 227.1, 175.7, 227.65], color='#cfd0d4', note='dash between SNC and MST')
dp(id='deck_left.tempo_centre_l', kind='printed_line', rect=[163.4, 278.75, 164.9, 279.25], color='#cfd0d4', note='tempo centre tick, left of the cap')
dp(id='deck_left.tempo_centre_r', kind='printed_line', rect=[184.2, 278.75, 185.7, 279.25], color='#cfd0d4', note='tempo centre tick, right of the cap')
dp(id='deck_left.move_icon', kind='printed_line', rect=[75.4, 242.75, 79.0, 243.35], color='#d8d9dc', note='move icon: a bar with a hook at its left end')
dp(id='deck_left.move_icon_hook', kind='printed_line', rect=[75.4, 242.75, 76.0, 244.5], color='#d8d9dc')
dp(id='deck_left.loop_icon', kind='printed_icon', rect=[118.7, 241.4, 122.3, 245.0], icon='loop', color='#d8d9dc', note='loop icon')
for p in list(deck):
    q = json.loads(json.dumps(p)); q['id'] = q['id'].replace('deck_left', 'deck_right')
    if 'rect' in q: q['rect'] = [round(q['rect'][0] + DX, 2), q['rect'][1], round(q['rect'][2] + DX, 2), q['rect'][3]]
    if 'centre' in q: q['centre'] = [round(q['centre'][0] + DX, 2), q['centre'][1]]
    deck.append(q)
P.extend(deck)
# dark round gaps under every knob and encoder
for c in controls:
    if c['type'] in ('knob', 'encoder') and c.get('hole_dia'):
        pr(id=c['id'] + '.gap', kind='recess_ring', centre=[c['x'], c['y']], r0=0.0, r1=round(c['hole_dia'] / 2, 2), color='#0b0b0c', note='dark gap around the knob')
pr(id='mixer.fx_inset', kind='raised_inset', rect=[197.2, 146.7, 314.5, 196.1], r=1.2, color='#161617', note='textured panel behind the Mixer FX controls', src=TOPR)
pr(id='mixer.fx_inset_grain', kind='printed_pattern', rect=[197.2, 146.7, 314.5, 196.1], step_mm=0.55, dot_mm=0.22, color='#1e1e20')
LEG = 2.0
for t, x, y in (('GAIN', 219.6, 32.9), ('MAIN', 255.7, 32.9), ('GAIN', 291.8, 32.9), ('FX', 219.98, 52.6), ('FX', 292.21, 52.6),
                ('HI', 219.6, 82.7), ('HI', 291.8, 82.7), ('MID', 219.6, 112.75), ('MID', 291.8, 112.75), ('\u2229 MIX', 255.7, 112.75),
                ('LOW', 219.6, 142.7), ('LOW', 291.8, 142.7), ('\u2229 VOL', 255.7, 142.7)):
    pr(id=f'mixer.legend_{t.lower().replace(chr(0x2229), "hp").replace(" ", "")}_{int(x)}', kind='printed_text', rect=[x - 6, y - LEG / 2, x + 6, y + LEG / 2], text=t, text_size=LEG,
       color='#e6e7ea', src=TOPR)
pr(id='mixer.legend_a', kind='printed_text', rect=[216.6, 220.1, 222.6, 223.8], text='A', text_size=3.5, color='#e6e7ea')
pr(id='mixer.legend_b', kind='printed_text', rect=[288.8, 220.1, 294.8, 223.8], text='B', text_size=3.5, color='#e6e7ea')
pr(id='mixer.xfader_tick_top', kind='printed_line', rect=[255.45, 292.0, 255.95, 293.6], color='#cfd0d4', note='crossfader centre tick above the cap')
pr(id='mixer.xfader_tick_bottom', kind='printed_line', rect=[255.45, 316.3, 255.95, 317.9], color='#cfd0d4', note='crossfader centre tick below the cap')
pr(id='mixer.product_wordmark', kind='brand_mark', rect=[251.5, 238.5, 259.5, 286.0], note='vertical maker + product wordmark between the channel faders; left blank', src=TOPR)
TOP_PRINTS = P

# ------------------------------------------------------------------ faces
# rear: u = x_rear_view measured on the straight rear render (7.853 px/mm, u = (px - 482) / 7.853, z = (2693 - py) / 7.853)
rear = []
def rr(**c):
    c.setdefault('surface', 'rear'); c.setdefault('src', REARR); c.setdefault('conf', {'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 0.6, 'size': 0.8}})
    c['x'] = round(W - c['x_rear_view'], 2); rear.append(c); return c
rr(id='rear.main_out_mini', name='OUT (main out, 3.5 mm stereo mini jack)', type='socket', manual_ref='Setting up: main output', x_rear_view=99.7, z=16.7, dia=7.6, protrude=0.6, style='jack_3_5', label='OUT')
rr(id='rear.main_out_r', name='Main out R (RCA)', type='socket', manual_ref='Setting up: main output', x_rear_view=121.1, z=16.7, dia=8.9, protrude=0.2, style='rca_red', label='R',
   bezel_dia=13.4, note='red RCA in a 13.4 mm dark ring')
rr(id='rear.main_out_l', name='Main out L (RCA)', type='socket', manual_ref='Setting up: main output', x_rear_view=138.0, z=16.7, dia=8.9, protrude=0.2, style='rca_white', label='L', bezel_dia=13.4)
rr(id='rear.mic_in', name='MIC in (6.35 mm TRS, balanced)', type='socket', manual_ref='Setting up: microphone', x_rear_view=172.9, z=16.7, dia=9.2, style='jack_6_35', label='MIC',
   note='nickel ring')
rr(id='rear.mic_vol', name='MIC VOL knob', type='knob', manual_ref='Setting up: microphone', x_rear_view=197.1, z=17.6, dia=12.7, protrude=2.0, style='rubber',
   label='\u2013 MIC VOL +', recess_dia=17.8, function='microphone input level', note='sits in a 17.8 mm recess ring; sticks out of the rear face about 2 mm (top render)')
rr(id='rear.usb', name='USB-C (to the computer)', type='socket', manual_ref='Setting up: USB', x_rear_view=365.9, z=11.6, opening={'w': 9.5, 'hgt': 2.8}, style='usb_c', label='USB')
rr(id='rear.psu', name='PSU (power supply socket)', type='socket', manual_ref='Setting up: power supply', x_rear_view=388.1, z=16.7, dia=8.9, style='dc', label='PSU',
   note='square-ish opening about 8.9 x 9.5 mm in the render; drawn as a round DC socket')
rr(id='rear.power', name='ON (power button)', type='button', manual_ref='Setting up: on/off', x_rear_view=411.7, z=16.0, dia=12.1, protrude=1.9, style='rubber', label='ON',
   ring_dia=18.5, function='power on/off', note='12.1 mm button in an 18.5 mm ring; sticks out of the rear face about 1.9 mm (top render)')
REAR_PRINTS = [{'x_rear_view': c['x_rear_view'], 'x': c['x'], 'z': 4.2, 'text': c['label'], 'size': 1.8, 'color': '#4a4a4d'} for c in rear]
REAR_PRINTS.append({'kind': 'brand_mark', 'rect_xz_rear_view': [247.0, 26.0, 267.0, 36.0], 'note': 'maker logo on the rear upper shell; left blank'})
for c in rear: c['print_label'] = False

front = []
def ff(**c):
    c.setdefault('surface', 'front'); c.setdefault('src', FRONTR); c.setdefault('conf', {'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 2.0, 'size': 1.0}})
    front.append(c); return c
ff(id='front.phones_mini', name='Headphones out 3.5 mm', type='socket', manual_ref='Setting up: headphones', x=316.5, z=12.8, dia=7.3, protrude=0.6, style='jack_3_5', label=None,
   inset_mm=2.5, note='seen through the translucent lower shell; Thomann front photo puts it near x 321')
ff(id='front.phones_quarter', name='Headphones out 6.35 mm', type='socket', manual_ref='Setting up: headphones', x=336.5, z=12.8, dia=9.7, style='jack_6_35', label=None,
   inset_mm=2.5, note='Thomann front photo: near x 337.5')
FRONT_PRINTS = [{'kind': 'brand_mark', 'rect_xz': [215.0, 26.0, 296.0, 40.0], 'note': 'large product wordmark on the black upper front face; left blank'}]

# ------------------------------------------------------------------ assemble
def main(sources_path, out):
    sources = json.load(open(sources_path))
    ref_files = [{k: s.get(k) for k in ('file', 'url', 'page_url', 'kind', 'view', 'source_type', 'owner', 'pixels', 'notes')} for s in sources if s.get('file')]
    ref_links = [{k: s.get(k) for k in ('url', 'page_url', 'kind', 'owner', 'notes')} for s in sources if not s.get('file')]
    ref_links += [
        {'url': FAQ_URL, 'page_url': FAQ_URL, 'kind': 'check (WebFetch, 2026-12-18)', 'owner': 'Native Instruments',
         'notes': 'The saved FAQ pages hold only the questions. The live answers confirmed: jog wheels "the same size as Traktor S4\'s jog wheels, but they are not motorized"; '
                  'size table "MX2: 511.4 x 61.9 x 323.1 mm" (and S2 MK3 486 x 59 x 265 mm); "MX2 requires a power supply, which comes included in the box."'},
        {'url': 'local: raw/manuals/*.pdf', 'page_url': None, 'kind': 'check', 'owner': 'us',
         'notes': 'tools/pdf_vectors.py scan of both PDFs: at most 19 vector paths on any page; the top overview (manual p.9) is a raster image (work/vector-scan.txt)'},
    ]
    d = {
        'schema_version': '1.1', 'id': 'traktor-mx2', 'generated': datetime.date.today().isoformat(),
        'identity': {'brand': 'Native Instruments', 'model': 'Traktor MX2', 'maker': 'Native Instruments GmbH, Berlin, Germany', 'category': 'controller',
                     'decks': 2, 'physical_decks': 2, 'mixer_channels': 2,
                     'year_released': V(2025, '3p', DJTT, 'DJ TechTools launch article 2025-10-08: "Release Date: October 2025"'),
                     'status': V('current', 'pub', SPEC, 'on sale on the maker site when the pages were saved'),
                     'software': [V('Traktor Pro 4 (included)', 'pub', SPEC), V('MIDI layer for third-party software', 'pub', SPEC),
                                  V('VirtualDJ 2025 (native support, listed as "NI Kontrol MX2")', '3p', 'raw/pages/vdj_mx2.txt')],
                     'item_no': None,
                     'variants': {'note': 'No colour or edition variants are named in the task or in any saved page; none known.', 'known': []},
                     'naming': 'Show as "in the style of a 2-channel DJ controller"; never with the maker or model name, and never as affiliated.',
                     'predecessor': 'Traktor Kontrol S2 MK3 (NI FAQ size comparison; Digital DJ Tips)'},
        'coordinate_system': {
            'units': 'mm', 'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ',
            'front_panel': 'x as on top (from the unit\'s left), z up from the desk',
            'rear_panel': 'x in the unit frame (mirrored when seen from behind); x_rear_view is from the viewer\'s left when looking at the back; z up from the desk',
            'left_panel': 'y as on top, z up from the desk', 'right_panel': 'y as on top, z up from the desk',
            'heights': f'h is height above the top face; the top face is {TOPZ} mm above the desk',
            'note': 'I/O on the rear (main out, mic, USB-C, power) and the front (headphones). The ends carry nothing.'},
        'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party (review, dealer)',
                            'drw': 'measured on a maker vector drawing (none exists for this unit)',
                            'photo': 'measured by us on the maker\'s straight-down press render (scaled to the published 511.4 mm width) or on the straight rear / front renders',
                            'est': 'estimate', 'mem': 'model memory, not checked'},
        'body': {
            'published': {'width_mm': V(511.4, 'pub', SPEC), 'depth_mm': V(323.1, 'pub', SPEC), 'height_mm': V(61.9, 'pub', SPEC), 'weight_kg': V(2.73, 'pub', SPEC, '"Product weight 2730g"'),
                          'conflicts': ['Dimensions: 323.1 x 511.4 x 61.9 mm (NI specifications, NI FAQ live page, Digital DJ Tips, MusicRadar, Woodbrass, Thomann as 511.4 x 323.1 x 61.9); 12.7 x 20.13 x 2.4 in (DJ TechTools, = 322.6 x 511.3 x 61.0 mm).',
                                        'Weight: 2730 g (NI), 2.73 kg (Thomann, Woodbrass), 2.7 kg (Digital DJ Tips), 6 lbs approx. (DJ TechTools).',
                                        'Depth: the top render scaled to 511.4 mm wide gives 322.9 mm (-0.06 %); the model uses the published 323.1.',
                                        'Height: top face 43.7 mm (rear render) + knob pointer fins 18.5 mm = 62.2 mm, against the published 61.9 (+0.5 %); the knob bodies alone reach 60.1.',
                                        'Shell height: the straight rear render gives the top face 43.7 mm above the desk (upper shell 20.7 + lower 21.35 + feet 1.65); the front render, also scaled to 511.4 wide, gives only 39.6 mm from the shell top edge to its bottom (its perspective camera is lower and closer). Real photos (Thomann front and rear strips, B-stock rear) give 41.4-42.0 mm of shell, close to the rear render; the model follows the rear render.',
                                        'Sample rates: "44.1, 48 kHz, 88.1, 96 kHz" on the NI specifications page (88.1 is as printed; 88.2 is the usual rate). Audio interface "24-bit/96 kHz" in the same page.']},
            'measured': {
                'top_face_width_mm': V(W, 'pub', SPEC, 'the top render is scaled to this'),
                'top_face_depth_mm': V(D, 'pub', SPEC, 'render: 322.9 mm at the published width'),
                'top_face_above_desk_mm': V(TOPZ, 'photo', REARR, 'rear render, 7.853 px/mm: desk line 2693 px, top edge 2350 px'),
                'upper_shell_z_mm': V([SHELL_Z, TOPZ], 'photo', REARR, 'black upper shell 20.7 mm tall; boundary at 2512 px'),
                'lower_shell_z_mm': V([FOOT, SHELL_Z], 'photo', REARR, 'smoky translucent lower shell, inset about 10.3 mm at both ends (rear render) and about 2.5 mm front and rear (est.)'),
                'foot_height_mm': V(FOOT, 'photo', REARR, 'shell bottom 2680 px, desk 2693 px'),
                'tallest_part_above_top_mm': V(18.5, 'photo', REARR, 'knob pointer fins; knob bodies 16.4, channel faders about 16, crossfader 16.5, browse encoder 14.4, jog 13.5'),
                'scale_checks': ['Top render at 7.888 px/mm (511.4 mm wide): depth 322.9 mm against 323.1 published (-0.06 %).',
                                 'Rear render at 7.853 px/mm (shell 511.4 wide): tallest part (knob pointer fins) 43.7 + 18.5 = 62.2 mm against 61.9 published (+0.5 %).',
                                 'Every knob gap fits to 21.53-21.61 mm and every FX / mixer FX key gap to 21.3 mm: one standard size, so the scale is even across the panel.',
                                 'Button count 58 (22 per deck + 14 in the mixer), 6 encoders, 21 pots, 16 pads, 2 channel faders, 2 pitch faders, 1 crossfader, 2 meters: all match the maker\'s hardware list.',
                                 'The right deck is the left deck moved 312.91 mm (FX knobs 312.91-312.93, pads 312.91, jog 312.9): not mirrored.',
                                 'Second top image (Woodbrass 1500 px render) and a real photo were overlaid with the layout (verification/): see REPORT.md.']},
            'silhouette_top': {'shape': 'rectangle with small rounded corners and a narrow chamfer along the top edge', 'corner_radius_mm': V(1.3, 'photo', TOPR),
                               'outline_mm': [[0, 0], [W, 0], [W, D], [0, D]],
                               'extras': 'plain slab; only the MIC VOL knob (about 2 mm) and the power button (about 1.9 mm) stick out of the rear face'},
            'modules': [],
            'seams': [],
            'end_caps': None,
            'shell': {'upper': {'z': [SHELL_Z, TOPZ], 'color': '#151515', 'top_edge_chamfer_mm': V(1.0, 'photo', TOPR, '"The chamfered edges are a subtle nod to the iconic SL-1200" (maker blog)')},
                      'lower': {'z': [FOOT, SHELL_Z], 'inset_ends_mm': V(10.3, 'photo', REARR), 'inset_front_rear_mm': V(2.5, 'est', ANG3), 'color': '#2b3590',
                                'material': V('translucent smoky-grey plastic, lit from inside by RGB LEDs (blue by default; green when looping, red when out of sync or at the track end)', 'pub', MAN,
                                              'manual "Lights on the bottom panel"; blog: "The translucent, smoky-grey shell"'),
                                'leds': V('6 LEDs along each end inside the bottom shell (one group per deck)', 'photo', UNDER)},
                      'rear_io_block': {'x_rear_view': [75.3, 436.1], 'z': [FOOT, SHELL_Z], 'color': '#151515', 'note': 'black block flush with the upper shell that carries the rear I/O; the translucent shell shows only at the two ends of the rear'},
                      'note': 'drawn by model/extra.js (the engine draws one box per body)'},
            'front_fascia': None,
            'feet': {'count': 6, 'shape': 'round domed rubber feet', 'diameter_mm': V(17.0, 'photo', REARR, 'rear render, about +-2 mm'),
                     'height_mm': V(FOOT, 'photo', REARR),
                     'centres_mm': [{'x': 30.4, 'y': 24.4}, {'x': 255.8, 'y': 24.4}, {'x': 481.0, 'y': 24.4},
                                    {'x': 30.4, 'y': 290.5}, {'x': 255.8, 'y': 290.5}, {'x': 481.0, 'y': 290.5}],
                     'conf': {'pos': 'photo', 'tol_mm': {'pos': 5.0}}, 'src': UNDER,
                     'note': 'x from the rear render (feet seen under the rear edge); y from the proportions of the 800 px dealer underside render (its aspect is off, so only proportions are used)'},
            'underside': {'screws': V(12, 'photo', UNDER, 'about 12 screws visible'), 'label': {'text': ['regulatory label (brand_mark zone)'], 'c': 'photo'},
                          'finish': 'translucent smoky lower shell, LEDs visible along both ends'},
            'side_insets': [],
            'engine': {'body_color': '#0e0e0f', 'face_color': '#0e0e0f', 'top_color': '#161617', 'legend_color': '#e6e7ea', 'legend_dim_color': DIMG,
                       'top_roughness': 0.78, 'body_roughness': 0.7, 'top_plate_mm': round(TOPZ - SHELL_Z, 2), 'top_plate_color': '#0e0e0f', 'render_tuned': 'top, shell and jog-top colours are about 0.6-0.7x the colours sampled in the maker renders (top #232221, upper front face #151515, jog top #393939) so the engine lighting gives the sampled values back; materials[] keeps the sampled colours; model/extra.js scales the key and pad cap colours by 0.4 (round keys 0.68) for the same reason', 'skip_face_prints': True,
                       'note': 'top_plate_mm makes the engine draw the black upper shell as a plate with rounded (chamfer-like) top edges; '
                               'model/extra.js replaces the lower box with the inset translucent shell and the rear I/O block and draws the rear legends'},
            'top_plate_finish': 'one matte anthracite top face (no separate plates); flat textured insets behind the FX Units and the Mixer FX; white printed legends'},
        'materials': [
            {'part': 'upper shell and top', 'material': V('plastic', '3p', DJT, '"industrial matte plastic finish"; "It\'s plastic throughout"'), 'finish': 'matte anthracite', 'color': '#232325'},
            {'part': 'lower shell', 'material': V('translucent plastic', 'pub', BLOG, '"The translucent, smoky-grey shell"'), 'finish': 'smoky grey, lit blue from inside', 'color': '#2b3590'},
            {'part': 'textured insets', 'material': V('plastic, fine grain texture', 'photo', TOPR), 'finish': 'matte, grained', 'color': '#252527'},
            {'part': 'knobs and encoders', 'material': V('plastic', 'est', None), 'finish': 'black, knurled sides, smooth top, pointer fin with white edge', 'color': '#141416'},
            {'part': 'jog wheels', 'material': V('plastic', 'est', None, 'blog: "rebuilt with a precise sensor, ridged edge, and shaped profile"'), 'finish': 'dark grey grained top plate, black ridged conical rim', 'color': '#353537'},
            {'part': 'keys', 'material': V('plastic caps with backlit legends', 'photo', TOPR), 'finish': 'dark grey', 'color': KEYCAP},
            {'part': 'pads', 'material': V('rubber (silicone) pads with a lit ring', 'photo', TOPR), 'finish': 'dark grey with an RGB ring', 'color': PADCAP},
            {'part': 'fader caps', 'material': V('plastic', 'est', None), 'finish': 'black with a white line', 'color': '#1d1d1f'},
            {'part': 'feet', 'material': V('rubber', 'photo', REARR), 'finish': 'black', 'color': '#0f0f10'}],
        'specs': {
            'release': V('October 2025', '3p', DJTT), 'price': [V('GBP 349 / EUR 399 / USD 449', '3p', MR), V('MSRP EUR 399, US $449, GBP 349', '3p', XF), V('GBP 349', '3p', DJT),
                                                                V('GBP 299 (Thomann GB, B-stock from GBP 276), saved 2026-12', '3p', THG)],
            'software': [V('Traktor Pro 4 included; additional MIDI layer for third-party software', 'pub', SPEC)],
            'decks': V('2 decks (left = Traktor deck A, right = deck B)', 'pub', MAN), 'channels': 2,
            'jog': {'type': V('touch-sensitive, high-resolution; Turntable and Jog modes; not motorised', 'pub', SPEC, 'not motorised: NI FAQ live page (reference_links)'),
                    'top_diameter_mm': V(125.0, 'photo', TOPR, 'flat top plate; rounded edge to 129.5'), 'outer_diameter_mm': V(153.9, 'photo', TOPR, 'ridged wall at the panel; 141 near its top; well 157.8'),
                    'size_note': V('same size as the S4 jog wheels', 'pub', FAQ_URL, 'NI FAQ live answer (WebFetch)')},
            'pads': V('16 RGB pads (8 per deck), four pad modes: Hotcues, Stems, Flux Loops, Pattern Player', 'pub', SPEC),
            'buttons': V('58 backlit buttons', 'pub', SPEC), 'encoders': V(6, 'pub', SPEC), 'potentiometers': V(21, 'pub', SPEC),
            'faders': {'channel': V(2, 'pub', SPEC), 'pitch': V(2, 'pub', SPEC), 'crossfader': V(1, 'pub', SPEC), 'lengths': V(None, 'est', None, 'no fader length published')},
            'meters': V('2 VU meters (9 LEDs each)', 'pub', SPEC, 'LED count from the render'),
            'fx': V('2 deck FX units (4 knobs + 4 buttons each, 40+ effects); Mixer FX with nine effects including filter, reverb, delay and gater', 'pub', SPEC),
            'audio': {'interface': V('24 bit / 96 kHz', 'pub', SPEC), 'channels': V('2 stereo outputs', 'pub', SPEC), 'dac': V('Cirrus Logic High Performance DAC', 'pub', SPEC),
                      'sample_rates': V('44.1, 48, 88.1 (as printed), 96 kHz', 'pub', SPEC),
                      'main_out_rca': {'level': V('+12 dBu', 'pub', SPEC), 'thd_n': V('0.001 %', 'pub', SPEC), 'dnr_db': V(109, 'pub', SPEC), 'fr': V('+0.02/-0.06 dB', 'pub', SPEC), 'impedance': V('150 Ohm', 'pub', SPEC)},
                      'headphones': {'level': V('+12.3 dBu', 'pub', SPEC), 'thd_n': V('0.002 %', 'pub', SPEC), 'dnr_db': V(100, 'pub', SPEC), 'fr': V('+0.1/-0.2 dB', 'pub', SPEC), 'power': V('2 x 110 mW into 33 Ohm', 'pub', SPEC)},
                      'mic_in': {'type': V('1/4" TRS, balanced', 'pub', SPEC), 'gain_range_db': V(47, 'pub', SPEC), 'impedance': V('14 kOhm', 'pub', SPEC),
                                 'level': V('min -10 dBu, max -57 dBu', 'pub', SPEC), 'dnr_db': V('min 99, max 71', 'pub', SPEC)}},
            'io': V('Master out RCA + 1/8" mini jack; headphones 1/8" + 1/4"; mic in 1/4"; USB-C; external power supply', 'pub', SPEC),
            'power': {'supply': V('external power supply, included; required', 'pub', FAQ_URL, 'NI FAQ live answer; Digital DJ Tips: "you can\'t run it off USB alone"'),
                      'rating': V(None, 'est', None, 'not published; the rear label is not readable in any saved image')},
            'usb': V('USB-C to the computer; 1.5 m USB-C cable included', '3p', THB),
            'box_contents': V(['controller', 'power supply with country plug adapters', '1.5 m USB-C cable', 'Traktor Pro 4 download'], '3p', THB, 'plug adapters: Mixtape Madness'),
            'system_requirements': V('macOS 15 / 26 / 27, Intel Core i5 or Apple M1-M3, 4 GB RAM; Windows 11, Intel Core i5, 4 GB RAM', 'pub', SPEC)},
        'io': [{'panel': c['surface'], 'id': c['id'], 'type': c['style'], 'role': c['name'], 'count': 1} for c in rear + front],
        'top_panel': {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': TOP_PRINTS,
                      'print_source': 'legends are drawn from this record (our own text); key legends, ring lights and icons on caps by model/extra.js; brand_mark zones stay blank'},
        'left_panel': {'size_mm': [D, TOPZ], 'controls': [], 'prints': []},
        'right_panel': {'size_mm': [D, TOPZ], 'controls': [], 'prints': []},
        'front_panel': {'controls': front, 'prints': FRONT_PRINTS},
        'rear_panel': {'controls': rear, 'prints': REAR_PRINTS},
        'internals': {
            'known': ['24 bit / 96 kHz audio interface with a Cirrus Logic DAC, 2 stereo outputs (maker specifications).',
                      'Touch-sensitive jog top plates (the top plate and the outer ring are read separately in Turntable mode) (manual).',
                      'RGB LEDs inside the translucent bottom shell, one group under each deck, colours set in the software (manual; underside render).',
                      'Needs its external power supply; it cannot run from USB power alone (NI FAQ live page; Digital DJ Tips).',
                      'Native Traktor Pro 4 mapping plus a MIDI layer for other software (maker).'],
            'not_known': ['board layout and chip set other than the DAC make', 'fader, pot and encoder part numbers', 'jog sensor type', 'power supply rating', 'internal bracing'],
            'photos': [],
            'note': 'No teardown, service manual, exploded view, FCC internal photos or spare-parts list was found (raw/NOT-FOUND.md). Function level only.'},
        'models_3d': {'exact': None, 'nearest': [], 'searched': ['Sketchfab (download run)'],
                      'note': 'none found; nothing downloaded, imported or traced. Our model is procedural from this dossier.'},
        'reference_files': ref_files, 'reference_links': ref_links,
        'gaps': [
            'No vector drawing: the manual top overview is a raster render; positions come from the maker\'s straight-down 5000 px press render at 7.888 px per mm (outline fits rms 0.05-0.07 mm; about +-0.3 mm overall).',
            'Heights from the straight rear and front renders (knobs 16.4 + 2.1 mm fin, browse encoder 14.4, jog 13.5); the jog inner profile between the wall and the top plate is read from shading only; Move / Loop encoders, keys, pads and fader caps are estimates (+-2 mm).',
            'Fader travel is not published; slot lengths are measured (channel slot top hidden under the cap).',
            'Lower shell inset at the front and rear is an estimate (about 2.5 mm); end insets 10.3 mm are measured on the rear render.',
            'Feet: x from the rear render, y from the proportions of an 800 px underside render (+-5 mm).',
            'Front headphone jacks: x from the perspective front render (+-2 mm); a real front strip puts them about 1-4 mm further right.',
            'Power supply rating, USB protocol details and internals are not published.',
            'Lit colours of keys, pads and the bottom shell are as in the maker render; in use the software sets them.']}
    for c in controls + front + rear:
        for k in [k for k, v in c.items() if v is None]: del c[k]
    for p in TOP_PRINTS:
        for k in [k for k, v in p.items() if v is None]: del p[k]
    json.dump(d, open(f'{out}/dossier.json', 'w'), indent=1, ensure_ascii=False)
    n = {}
    for c in controls: n[c['section']] = n.get(c['section'], 0) + 1
    print('top', len(controls), n, 'front', len(front), 'rear', len(rear), 'prints', len(TOP_PRINTS), 'refs', len(ref_files), len(ref_links))

if __name__ == '__main__': main(sys.argv[1], sys.argv[2])
