"""Build the dossier.json for the 2-channel DJ controller (traktor-kontrol-s2-mk3).

usage: python3 -I tools/build_dossier.py <raw/sources.json> <out dir>

No vector drawing exists. Positions were measured on the maker's RASTER top-panel overview (manual 12/2018 p.15,
4460 x 2701 px, flat, no perspective). Scale: 9.2448 px per mm. That is the scale at which the bottom edge of the
maker's rear-face drawing (manual p.20, 4493 px, same pixel scale: its top edge is 4455 px like the top view) is the
published 486 mm width. The end walls lean in by about 2 mm each toward the top, so the top face is 481.9 x 264.0 mm.
At this scale the knob outlines fit 16.0 / 13.0 / 21.2-21.5 mm (standard sizes; the sister S4 MK3 has 16.0 and 21.0).
Circles: tools/edgefit.py and tools/hough.py; keys, pads, prints: tools/blobs.py and mm grids (tools/grid.py).
Values first read at the earlier 486-mm-top scale (9.1667 px/mm) are converted with o() (x 0.99155, same origin).
Cross-checked on the maker's top render (serato_top-down-flat-xl, 3.2635 px/mm at 481.9 mm) within about 0.3 mm on
flat parts; tall parts and the rear knob are shifted there by its perspective (camera about 0.7 m above).
"""
import json, sys, datetime

MAN = 'raw/diagrams/ni-manual1218_p15_0_4460x2701.png'
FRONT = 'raw/diagrams/ni-manual1218_p20_0_1800x154.png'
REAR = 'raw/diagrams/ni-manual1218_p20_1_4496x552.png'
SER = 'raw/photos-official/serato_top-down-flat-xl.jpg'
SERB = 'raw/photos-official/serato_back-xl.jpg'
SERF = 'raw/photos-official/serato_front-xl.jpg'
GC07 = 'raw/photos-retailer/guitarcenter_L35586_07_3500.webp'
REAL = 'raw/photos-other/bonedo_00_teaser.jpg'
UNDER = 'raw/photos-other/bonedo_19_S2_Mk3.jpg'
SPEC = 'raw/pages/ni-product-specifications-wayback2022.txt'
CMP = 'raw/pages/ni-product-compare-wayback2022.txt'
FAQ = 'raw/pages/ni-product-faq-wayback2022.txt'
BON = 'raw/pages/bonedo_review.txt'
XF = 'raw/pages/crossfader_review.txt'
MK2 = 'raw/pages/ni-support_s2-mk2-vs-mk3-differences.txt'
MTXT = 'raw/manuals/NI_TRAKTOR_KONTROL_S2_MK3_Manual_English_1218.pdf'
DSHEET = 'raw/manuals/fullcompass_34966-TRAKTORKONTROLS23DataSheet.pdf'
K_PX = 9.2448
W, D = 481.9, 264.0      # top face (drawing 4455 x 2441 px)
DX = 298.82              # right deck = left deck moved right, not mirrored (jogs 298.81, pads, keys 298.8-298.9)
XM = 241.03              # mixer centre line (MASTER, SAMPLE, MIX, VOL)
TOPZ = 43.5              # top face above the desk: shell face 41.8 (rear drawing 386 px) + feet about 1.7
F = 9.1667 / K_PX
def o(v): return round(v * F, 2)

BLUE, RED, GREEN, WHITE, YELLOW = '#1f9bff', '#ff3030', '#2fd35a', '#e8e8ea', '#ffc21e'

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
    return add(id=cid, section=sec, type='button', name=name, manual_ref=ref, x=round(x, 2), y=round(y, 2), w=round(w, 2), d=round(d, 2), h=h,
               hole=hole or {'w': round(w + 1.0, 2), 'd': round(d + 1.0, 2)}, corner_r=kw.pop('corner_r', 0.9), shape='rounded_rect', style=style,
               light=light, cap_text=cap_text, cap_icon=cap_icon, cap_color=kw.pop('cap_color', '#29292b'), **kw)

KNOB_NOTE = 'black ribbed plastic cap with a white pointer line on a dark collar; no metal ring (maker renders, real photos)'

# ------------------------------------------------------------------ decks
PADS = {'deck_left': ['#f4f4f6', GREEN, BLUE, GREEN, GREEN, BLUE, BLUE, BLUE],
        'deck_right': ['#f4f4f6', BLUE, GREEN, BLUE, BLUE, GREEN, BLUE, GREEN]}
for side, dx, letter in (('deck_left', 0.0, 'A'), ('deck_right', DX, 'B')):
    X = lambda x: round(x + dx, 2)
    # browse corner
    add(id=f'{side}.browse', section=side, type='encoder', name='BROWSE encoder (push)', manual_ref='Deck 1', x=X(161.55), y=18.46, dia=19.0, skirt_dia=21.5,
        h=13.0, shape='round', style='encoder_large', function='turn: scroll the track list; push: load the selected track into the deck',
        conf=conf(h='est', th=1.5), note='drawn outline 21.5 mm; knurled black cap without a pointer')
    key(f'{side}.prep', side, 'Preparation list (add)', 'Deck 2', X(o(156.05)), o(38.8), o(8.7), o(8.7), WHITE, cap_text='\u2261+', style='framed_icon',
        function='adds the selected track to the Preparation list', cap_print='list icon with a plus')
    key(f'{side}.view', side, 'View (browser)', 'Deck 3', X(o(169.91)), o(38.85), o(8.7), o(8.7), WHITE, cap_text='\u2261', style='framed_icon',
        function='toggles the full browser view', cap_print='list icon')
    # transport mode keys (round, red) in a dark capsule
    for cid, nm, x, y, ref, fn in (('flx', 'FLX (Flux mode)', 33.70, 26.93, 'Deck 4', 'Flux mode on/off: playback carries on in the background during loops, cues and scratches'),
                                    ('rev', 'REV (Reverse)', 18.88, 41.77, 'Deck 5', 'plays the track backwards while held (with Flux)')):
        add(id=f'{side}.{cid}', section=side, type='button', name=nm, manual_ref=ref, x=X(x), y=y, dia=9.4, h=2.5, hole_dia=10.9, shape='round',
            style='transport', light=RED, cap_text=cid.upper(), function=fn, note='round key with a lit ring; drawn ring outline 10.85 mm')
    add(id=f'{side}.jog', section=side, type='jog_wheel', name='Jog wheel with metal top and knurled rubber rim', manual_ref='Deck 6',
        x=X(91.79), y=99.70, dia=139.3, top_dia=117.0, recess_dia=154.4, h=14.0, shape='round', style='jog_metal_top',
        top_finish='metal', top_color='#8e9094', rim_color='#2a2a2c', rim_ribs=96, ring_count=1,
        top_ring={'inner_dia': 115.6, 'outer_dia': 118.0, 'color': '#c9cbcf'},
        knurl={'count': 140, 'r0': o(62.0), 'r1': o(70.0), 'angle_deg': 30, 'note': 'rubber rim with slanted knurl grooves (maker top render, real photos)'},
        brushed_top=True, centre_logo={'dia': o(36.2), 'note': 'maker logo printed in the centre of the metal top: brand_mark, left blank'},
        profile='brushed metal top 117 mm about 14 mm above the panel; a knurled black rubber rim runs down to about 139 mm at the panel; '
                'the rim stands in a 154.4 mm dark recess (no LED ring on this unit)',
        function='touch-sensitive top: scratch and hold; rim: nudge (pitch bend); with GRID held: move the beat grid',
        conf=conf(size='photo', h='est', th=2.0),
        size_check='metal top 117.0 mm, rim 139.3 mm on the drawing; bonedo: 120 mm touch surface (-2.5 %) and 140 mm wheel (-0.5 %); NI support: 120 mm platter')
    add(id=f'{side}.grid', section=side, type='button', name='GRID (beat-grid mode)', manual_ref='Deck 7', x=X(18.88), y=157.49, dia=9.9, h=2.5, hole_dia=11.4,
        shape='round', style='transport', light=WHITE, cap_text='GRID', function='hold and turn the jog to adjust the beat grid',
        note='drawn ring 11.4 mm with a dark bezel to about 15.8 mm')
    # tempo strip
    # Production units (real photos bonedo_00, bonedo_12, crossfader_s2mk3) have SYNC on the upper key and KEYLOCK on the lower one; the manual
    # drawing and the maker renders show the reverse. Positions are the drawing's; legends follow the real units (identity.variants).
    key(f'{side}.sync', side, 'SYNC', 'Deck 9', X(o(162.98)), o(169.91), o(19.96), o(8.95), BLUE, cap_text='SYNC', function='syncs the deck to the tempo master',
        shift_fn='makes the deck the tempo master', legend_note='upper key on production units; the manual drawing and maker renders print KEYLOCK here')
    key(f'{side}.keylock', side, 'KEYLOCK', 'Deck 8', X(o(162.98)), o(189.0), o(19.96), o(8.95), BLUE, cap_text='KEYLOCK', function='keeps the key when the tempo changes',
        legend_note='lower key on production units; the manual drawing and maker renders print SYNC here')
    add(id=f'{side}.tempo', section=side, type='pitch_fader', name='TEMPO fader', manual_ref='Deck 10', x=X(o(163.14)), y=o(230.73),
        slot={'x': X(o(163.14)), 'y0': o(204.71), 'y1': o(256.74), 'w': 2.2}, travel_mm=45,
        travel=V(45, '3p', BON, 'bonedo: 45 mm pitch fader; printed end ticks 206.25-251.35 mm = 45.1 mm'),
        cap={'w': o(15.8), 'd': 10.3, 'h': 11.0, 'color': '#1e1f22', 'finish': 'black, ribbed sides, white centre line', 'line_color': '#e8e8ea'},
        scale={'note': 'drawn as printed_lines (24 ticks, 1.96 mm pitch, bold ends and centre)'}, orientation='vertical',
        function='deck tempo', conf=conf(h='est', th=2.0))
    # pad area
    key(f'{side}.shift', side, 'SHIFT', 'Deck 11', X(o(24.82)), o(189.0), o(25.09), o(8.95), WHITE, cap_text='SHIFT', function='hold for the secondary functions')
    key(f'{side}.hotcues', side, 'HOTCUES', 'Deck 12', X(o(79.80)), o(189.0), o(19.85), o(8.95), BLUE, cap_text='HOTCUES', function='pad mode: hotcues')
    key(f'{side}.samples', side, 'SAMPLES', 'Deck 13', X(o(104.89)), o(189.0), o(19.85), o(8.95), WHITE, cap_text='SAMPLES', function='pad mode: samples')
    add(id=f'{side}.move', section=side, type='encoder', name='MOVE encoder (push)', manual_ref='Deck 14', x=X(55.70), y=187.29, dia=19.0, skirt_dia=21.2, h=13.0,
        shape='round', style='encoder_large', sublabel='MOVE', sublabel_gap_mm=3.9, function='beat jump / move the loop; push: switch the move mode',
        conf=conf(h='est', th=1.5))
    add(id=f'{side}.loop', section=side, type='encoder', name='LOOP encoder (push)', manual_ref='Deck 15', x=X(127.43), y=187.33, dia=19.0, skirt_dia=21.2, h=13.0,
        shape='round', style='encoder_large', sublabel='LOOP', sublabel_gap_mm=3.9, function='loop size; push: loop on/off', conf=conf(h='est', th=1.5))
    TNOTE = ('square key: flat top 22 mm, chamfered sides down to 24.6 mm, inside a frame about 27 x 26.7 mm with a thin bright rim '
             '(manual drawing frame 27.04 x 26.72 mm; same construction as the sister S4 MK3)')
    for cid, nm, ref, y, light, kw in (('cue', 'CUE', 'Deck 16', o(212.18), BLUE, {'cap_text': 'CUE', 'function': 'cue'}),
                                       ('play', 'Play / Pause', 'Deck 17', o(242.34), GREEN, {'cap_icon': 'play_pause', 'function': 'play / pause'})):
        key(f'{side}.{cid}', side, nm, ref, X(o(24.82)), y, 22.0, 22.0, light, h=4.0, hole={'w': 24.8, 'd': 24.8},
            cap_base={'w': 24.6, 'd': 24.6}, bezel={'w': 27.0, 'd': 26.7, 'h': 3.0, 'rim_mm': 0.9, 'finish': 'bright rim, dark sides'},
            cap_finish='brushed', corner_r=0.8, note=TNOTE, **kw)
    for r, y in enumerate((o(223.25), o(245.29))):
        for ci, x in enumerate((o(56.35), o(80.35), o(104.35), o(128.62))):
            k = r * 4 + ci
            add(id=f'{side}.pad{k + 1}', section=side, type='performance_pad', name=f'Pad {k + 1}', manual_ref='Deck 18', x=X(x), y=y, w=o(20.5), d=o(18.55), h=3.0,
                hole={'w': 21.4, 'd': 19.5}, corner_r=1.2, shape='rounded_rect', style='pad_rgb', light='RGB', photo_color=PADS[side][k],
                function='hotcue or sample slot depending on the pad mode', pad_number=k + 1,
                size_note='drawn 20.3 x 18.4 mm; bonedo gives 16 x 20 mm (recorded side by side, not forced)',
                note='translucent white silicone when off (real photos); lit colours as on the maker top render')

# ------------------------------------------------------------------ mixer
for L, x, ex in (('A', 203.17, o(204.98)), ('B', 278.92, o(281.34))):
    s = f'mixer.ch_{L.lower()}'
    add(id=f'{s}.gain', section='mixer', type='knob', name=f'GAIN channel {L}', manual_ref='Mixer 1', x={'A': 203.16, 'B': 278.93}[L], y=18.44, dia=11.0, skirt_dia=13.0,
        h=14.0, shape='round', style='', scale={'dots': 11, 'gap_mm': 2.1}, sublabel='GAIN', sublabel_gap_mm=5.7, function='channel input gain',
        note='drawn dark outline 12.96 mm inside a thin light ring of 14.0 mm (printed); ' + KNOB_NOTE)
    for band, y in (('HI', 46.33), ('MID', 76.23), ('LOW', 106.13)):
        add(id=f'{s}.{band.lower()}', section='mixer', type='knob', name=f'{band} channel {L}', manual_ref={'HI': 'Mixer 2', 'MID': 'Mixer 3', 'LOW': 'Mixer 4'}[band],
            x=x, y=y, dia=13.4, skirt_dia=16.0, h=15.0, shape='round', style='', scale={'dots': 11, 'gap_mm': 1.6, 'centre_mark': True}, sublabel=band,
            sublabel_gap_mm={'HI': 4.27, 'MID': 4.32, 'LOW': 4.16}[band], function=f'EQ {band.lower()} band', note='drawn outline 15.97 mm; ' + KNOB_NOTE)
    add(id=f'{s}.mixer_fx', section='mixer', type='knob', name=f'MIXER FX amount channel {L}', manual_ref='Mixer 5', x={'A': 203.1, 'B': 279.0}[L], y=137.6,
        dia=18.4, skirt_dia=21.1, h=15.5, shape='round', style='', scale={'dots': 11, 'gap_mm': 1.4, 'centre_mark': True},
        function='amount of the selected mixer FX (centre = off)', note='larger knob on the gloss black FX band; ' + KNOB_NOTE)
    add(id=f'{s}.fader', section='mixer', type='channel_fader', name=f'Channel fader {L}', manual_ref='Mixer 6', x=round(ex, 2), y=o(190.0),
        slot={'x': round(ex, 2), 'y0': 165.6, 'y1': 216.7, 'w': 2.5}, travel_mm=45, travel=V(45, '3p', BON, 'bonedo: 45 mm line faders; printed ticks 174.4-212.9 mm'),
        cap={'w': o(20.4), 'd': o(8.8), 'h': 13.0, 'color': '#1c1d20', 'finish': 'black, white centre line', 'line_color': '#d9dbde'},
        scale={'note': 'drawn as printed_lines (13 ticks, bold bottom)'}, orientation='vertical',
        function='channel volume (cap drawn about mid-travel, as on the maker renders; the manual draws it at the top)', conf=conf(h='est', th=2.0))
    add(id=f'{s}.meter', section='mixer', type='led_meter', name=f'Channel meter {L}', manual_ref='Mixer 7', x={'A': 236.86, 'B': 245.14}[L], y=199.1,
        leds={'count': 6, 'pitch': 5.5, 'y0': 185.36, 'shape': 'rect', 'w': 0.9, 'd': 2.9, 'colors': [RED] + [BLUE] * 5, 'lit': 4},
        orientation='vertical', function='channel level, 6 segments: CLIP red, 6 / 0 / -6 / -12 / -18 blue')
    key(f'{s}.cue', 'mixer', f'CUE channel {L}', 'Mixer 8', {'A': 234.24, 'B': 247.97}[L], 172.15, 8.66, 8.66, WHITE, cap_text='CUE', style='framed',
        function='headphone cue for the channel')
add(id='mixer.master', section='mixer', type='knob', name='MASTER level', manual_ref='Mixer 9', x=241.04, y=18.41, dia=13.4, skirt_dia=16.0, h=15.0, shape='round', style='',
    scale={'dots': 11, 'gap_mm': 1.6}, sublabel='MASTER', sublabel_gap_mm=4.23, function='master output level', note=KNOB_NOTE)
key('mixer.quant', 'mixer', 'QNT (quantize; SHIFT: snap)', 'Mixer 10', o(225.0), o(18.71), o(8.73), o(8.73), WHITE, cap_text='QNT', style='framed', function='quantize on/off')
key('mixer.mic', 'mixer', 'MIC (microphone on)', 'Mixer 11', o(261.33), o(18.71), o(8.73), o(8.73), WHITE, cap_text='MIC', style='framed', function='switches the rear mic input on')
add(id='mixer.sample', section='mixer', type='knob', name='SAMPLE level', manual_ref='Mixer 12', x=241.03, y=46.33, dia=11.0, skirt_dia=13.0, h=14.0, shape='round', style='',
    scale={'dots': 11, 'gap_mm': 2.1}, sublabel='SAMPLE', sublabel_gap_mm=5.67, function='sample deck volume', note='on a lighter grey square; ' + KNOB_NOTE)
add(id='mixer.sample_led', section='mixer', type='led_meter', name='SAMPLE LED', manual_ref='Mixer 12', x=233.4, y=57.3,
    leds={'count': 1, 'pitch': 1, 'dia': 1.1, 'colors': [GREEN], 'lit': 1}, conf=conf(size='est'),
    note='small LED left of SAMPLE: blue on the manual drawing, green on the maker render')
add(id='mixer.cue_mix', section='mixer', type='knob', name='Headphone cue MIX', manual_ref='Mixer 13', x=241.03, y=76.23, dia=13.4, skirt_dia=16.0, h=15.0, shape='round', style='',
    scale={'dots': 11, 'gap_mm': 1.6, 'centre_mark': True}, sublabel='\u2229 MIX', sublabel_gap_mm=4.32, function='cue / master blend in the headphones', note=KNOB_NOTE)
add(id='mixer.cue_vol', section='mixer', type='knob', name='Headphone VOL', manual_ref='Mixer 14', x=241.03, y=106.12, dia=13.4, skirt_dia=16.0, h=15.0, shape='round', style='',
    scale={'dots': 11, 'gap_mm': 1.6}, sublabel='\u2229 VOL', sublabel_gap_mm=4.17, function='headphone volume', note=KNOB_NOTE)
for i, (x, y, col) in enumerate(((o(236.34), o(130.36), RED), (o(249.98), o(130.36), GREEN), (o(236.34), o(148.09), BLUE), (o(249.98), o(148.09), YELLOW)), 1):
    key(f'mixer.fx_select_{i}', 'mixer', f'MIXER FX SELECT {i}', 'Mixer 15', x, y, o(8.5), o(8.5), col, cap_text=str(i), style='framed',
        function=f'selects mixer FX {i} for both channels (assigned in the software)')
add(id='mixer.crossfader', section='mixer', type='crossfader', name='Crossfader', manual_ref='Mixer 16', x=241.1, y=o(246.82),
    slot={'y': o(246.82), 'x0': o(216.6), 'x1': o(269.73), 'w': 2.4}, travel_mm=45, travel=V(45, '3p', BON, 'bonedo: 45 mm crossfader; printed end ticks 218.56-263.66 mm = 45.1 mm'),
    cap={'w': o(9.0), 'd': o(20.4), 'h': 13.0, 'color': '#1c1d20', 'finish': 'black, white centre line', 'line_color': '#d9dbde'},
    scale={'note': 'drawn as printed_lines (10 ticks above and below, bold ends, centre mark)'}, orientation='horizontal', function='crossfader',
    conf=conf(h='est', th=2.0))

# key legends printed small and left-aligned at the rear-left of the cap (maker top render, real photos); SHIFT is a light box with dark text
for c in controls:
    leaf = c['id'].split('.')[-1]
    if c['type'] == 'button' and leaf in ('keylock', 'sync', 'shift', 'hotcues', 'samples'):
        c['cap_align'] = 'left'; c['cap_text_mm'] = 1.5
        if leaf == 'shift': c['cap_text_style'] = 'boxed'

# ------------------------------------------------------------------ printed layer
P = []
def pr(**p): P.append(p); return p
def shift_deck(items):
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
dp(id='deck_left.transport_capsule', kind='recess', rect=[26.29 - 18.4, 34.35 - 7.9, 26.29 + 18.4, 34.35 + 7.9], r=7.9, rot_deg=-45, color='#111113',
   note='dark capsule around FLX and REV, -45 deg; outline from the drawing (centres 20.97 mm apart, half-width 7.9 mm)')
dp(id='deck_left.transport_capsule_rim', kind='printed_frame', rect=[26.29 - 18.4, 34.35 - 7.9, 26.29 + 18.4, 34.35 + 7.9], r=7.9, rot_deg=-45, color='#3c3d40', line_mm=0.4)
dp(id='deck_left.transport_text', kind='printed_text', rect=[4.6, 21.0, 24.0, 27.2], text=['TRANSPORT', 'MODE'], align='left', text_size=1.7)
dp(id='deck_left.deck_arc', kind='printed_arc', centre=[91.55, 105.3], r=87.9, from_deg=-100.0, to_deg=-80.0, color='#cfd1d5', line_mm=0.35,
   note='arc with arrow heads at both ends above the jog (chord 76.2-106.9 mm at y 18.6, apex y 17.4)')
dp(id='deck_left.deck_text', kind='printed_text', rect=[84.0, 13.6, 99.2, 16.0], text='DECK A', text_size=1.8)
dp(id='deck_left.deck_minus', kind='printed_text', rect=[71.8, 18.3, 74.2, 20.7], text='\u2212', text_size=1.8)
dp(id='deck_left.deck_plus', kind='printed_text', rect=[108.6, 18.4, 111.0, 20.8], text='+', text_size=1.8)
dp(id='deck_left.browse_text', kind='printed_text', rect=[134.0, 17.0, 147.6, 19.5], text='BROWSE', text_size=1.7)
dp(id='deck_left.grid_bezel', kind='recess_ring', centre=[18.88, 157.49], r0=5.75, r1=7.9, color='#111113', note='dark bezel ring around GRID')
dp(id='deck_left.tempo_inset', kind='raised_inset', rect=[o(151.36), 162.4, o(174.82), o(262.2)], r=0.8, color='#38383a', src=REAL,
   note='grey tempo strip behind both keys and the fader, as on the real units; the manual drawing and maker renders start it at y 181.3, under the upper key')
dp(id='deck_left.pad_mode_bar', kind='printed_box', rect=[o(69.87), o(194.89), o(115.15), o(199.8)], color='#46464a', text='PAD MODE', text_color='#ffffff', text_size=1.8)
dp(id='deck_left.tempo_text', kind='printed_text', rect=[o(162.98) - 6, o(197.2) - 1.3, o(162.98) + 6, o(197.2) + 1.3], text='TEMPO', text_size=1.8)
dp(id='deck_left.tempo_minus', kind='printed_text', rect=[147.8, 205.0, 150.3, 207.5], text='\u2212', text_size=1.8)
dp(id='deck_left.tempo_plus', kind='printed_text', rect=[147.8, 250.2, 150.3, 252.7], text='+', text_size=1.8)
TT = [round(206.25 + i * 45.1 / 23, 2) for i in range(24)]
dp(id='deck_left.tempo_ticks_l', kind='printed_lines', x=[152.57, 159.06], y=[0, 0], y_list=TT, color='#c9cbcf', line_mm=0.35)
dp(id='deck_left.tempo_ticks_r', kind='printed_lines', x=[164.14, 170.64], y=[0, 0], y_list=TT, color='#c9cbcf', line_mm=0.35)
for yy in (206.25, 228.8, 251.35):
    dp(id=f'deck_left.tempo_bold_{int(yy)}', kind='printed_lines', x=[152.57, 170.64], y=[0, 0], y_list=[yy], color='#e6e7ea', line_mm=0.9)
dp(id='deck_left.jog_recess', kind='recess_ring', centre=[91.79, 99.70], r0=69.6, r1=77.2, color='#0e0e10', note='dark recess around the jog rim (154.4 mm)')
for p in shift_deck(deck):
    if p['id'] == 'deck_right.deck_text': p['text'] = 'DECK B'
    deck.append(p)
P.extend(deck)
pr(id='deck_left.maker_logo', kind='brand_mark', rect=[4.4, 4.2, 74.0, 10.0], note='maker logo and product name printed top-left; left blank', src=MAN)
for side, dx in (('deck_left', 0.0), ('deck_right', DX)):
    pr(id=f'{side}.jog_logo', kind='brand_mark', centre=[round(91.79 + dx, 2), 99.70], r=18.0, note='maker logo printed in the centre of the jog metal top')
# mixer
pr(id='mixer.fx_band', kind='printed_fill', rect=[183.3, o(123.11), 298.6, o(155.29)], color='#0c0c0e', gloss=True,
   note='gloss black FX band across the mixer (mixer FX knobs and FX SELECT keys)', src=SER)
pr(id='mixer.sample_box', kind='printed_box', rect=[229.95, 35.25, 252.25, 61.85], color='#4a4a4c', note='lighter grey square under SAMPLE', src=SER)
pr(id='mixer.phones_box', kind='printed_box', rect=[229.91, 161.55, 252.3, 166.42], color='#3e3e41', text='\u2229 PHONES', text_size=1.8)
pr(id='mixer.fx_select_text', kind='printed_text', rect=[233.0, 136.8, 249.2, 139.2], text='FX SELECT', text_size=1.7)
pr(id='mixer.dividers', kind='printed_lines', x=[223.15, 259.06], y=[35.32, 114.82], color='#d9dbde', line_mm=0.55, note='white divider lines between the channel strips')
pr(id='mixer.dividers_low', kind='printed_lines', x=[223.15, 259.06], y=[161.55, 216.71], color='#d9dbde', line_mm=0.55)
pr(id='mixer.meter_scale', kind='printed_text', rect=[238.5, 182.6, 243.5, 215.6], text=['CLIP', '6', '0', '-6', '-12', '-18'], text_size=1.5)
pr(id='mixer.meter_a', kind='printed_text', rect=[235.3, 218.7, 237.9, 221.3], text='A', text_size=1.8)
pr(id='mixer.meter_b', kind='printed_text', rect=[244.0, 218.7, 246.6, 221.3], text='B', text_size=1.8)
for x, i in ((203.2, 'a'), (278.95, 'b')):
    CT = [round(174.42 + j * (212.92 - 174.42) / 12, 2) for j in range(13)]
    pr(id=f'mixer.ch_{i}.fader_ticks_l', kind='printed_lines', x=[round(x - 10.93, 2), round(x - 2.49, 2)], y=[0, 0], y_list=CT, color='#c9cbcf', line_mm=0.4)
    pr(id=f'mixer.ch_{i}.fader_ticks_r', kind='printed_lines', x=[round(x + 2.59, 2), round(x + 11.03, 2)], y=[0, 0], y_list=CT, color='#c9cbcf', line_mm=0.4)
    pr(id=f'mixer.ch_{i}.fader_bold', kind='printed_lines', x=[round(x - 10.93, 2), round(x + 11.03, 2)], y=[0, 0], y_list=[212.92], color='#e6e7ea', line_mm=0.9)
    pr(id=f'mixer.ch_{i}.gain_ring', kind='recess_ring', centre=[{'a': 203.16, 'b': 278.93}[i], 18.44], r0=6.8, r1=7.05, color='#6a6b6f', note='thin light ring around GAIN')
pr(id='mixer.sample_ring', kind='recess_ring', centre=[241.03, 46.33], r0=6.8, r1=7.05, color='#8a8b8f', note='thin light ring around SAMPLE')
XT = [218.56, 222.72, 226.23, 229.86, 233.54, 248.68, 252.36, 255.98, 259.50, 263.66]
pr(id='mixer.xfader_ticks_top', kind='printed_lines', x=XT, y=[233.81, 242.14], color='#c9cbcf', line_mm=0.4)
pr(id='mixer.xfader_ticks_bottom', kind='printed_lines', x=XT, y=[247.33, 255.66], color='#c9cbcf', line_mm=0.4)
pr(id='mixer.xfader_ticks_end', kind='printed_lines', x=[218.56, 263.66], y=[233.81, 242.14], color='#e6e7ea', line_mm=0.9)
pr(id='mixer.xfader_ticks_end_b', kind='printed_lines', x=[218.56, 263.66], y=[247.33, 255.66], color='#e6e7ea', line_mm=0.9)
pr(id='mixer.xfader_centre', kind='printed_lines', x=[240.95], y=[232.18, 234.88], color='#e6e7ea', line_mm=0.5)
pr(id='mixer.xfader_centre_b', kind='printed_lines', x=[240.95], y=[254.57, 257.28], color='#e6e7ea', line_mm=0.5)
pr(id='mixer.xfader_arrow_l', kind='printed_icon', rect=[202.05, 243.41, 204.45, 245.81], icon='arrow_left', color='#e6e7ea')
pr(id='mixer.xfader_arrow_r', kind='printed_icon', rect=[277.76, 243.41, 280.16, 245.81], icon='arrow_right', color='#e6e7ea')
TOP_PRINTS = P

# ------------------------------------------------------------------ faces (rear: u = x_rear_view; z = TOPZ - depth below the top edge)
def Zd(dd): return round(TOPZ - dd, 2)
rear = []
def rr(**c):
    c.setdefault('surface', 'rear'); c.setdefault('src', REAR); c.setdefault('conf', {'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 0.8, 'size': 1.0}})
    c['x'] = round(W - c['x_rear_view'], 2); rear.append(c); return c
rr(id='rear.kensington', name='Kensington lock slot', type='socket', manual_ref='Rear 1', x_rear_view=310.8, z=Zd(28.5), w=7.0, hgt=2.7, style='kensington', label=None)
rr(id='rear.mic_gain', name='MIC GAIN knob', type='knob', manual_ref='Rear 2', x_rear_view=333.8, z=Zd(25.3), dia=8.0, ring_dia=12.1, protrude=9.0, style='knob',
   label=None, conf={'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.8, 'size': 1.0, 'h': 3.0}},
   note='small knob on the rear face; it sticks out past the rear edge in the top views (protrusion estimated from the maker top render)')
rr(id='rear.mic_in', name='MIC IN (6.35 mm jack)', type='socket', manual_ref='Rear 3', x_rear_view=350.7, z=Zd(25.3), dia=10.6, style='jack_6_35 black', label=None)
rr(id='rear.main_out_3_5', name='MAIN OUT (3.5 mm stereo jack)', type='socket', manual_ref='Rear 4', x_rear_view=370.6, z=Zd(25.5), dia=7.0, style='jack_3_5', label=None)
rr(id='rear.main_out_r', name='MAIN OUT R (RCA)', type='socket', manual_ref='Rear 5', x_rear_view=385.9, z=Zd(25.6), dia=10.0, style='rca_red', label=None)
rr(id='rear.main_out_l', name='MAIN OUT L (RCA)', type='socket', manual_ref='Rear 5', x_rear_view=399.6, z=Zd(25.6), dia=10.0, style='rca_white', label=None)
rr(id='rear.ios', name='iOS (USB-A, for an iPad / iPhone cable)', type='socket', manual_ref='Rear 6', x_rear_view=419.4, z=Zd(26.0), opening={'w': 12.5, 'hgt': 5.0},
   style='usb_a', label=None)
rr(id='rear.usb', name='USB (USB-B, to the computer)', type='socket', manual_ref='Rear 7', x_rear_view=446.4, z=Zd(26.4), opening={'w': 8.6, 'hgt': 7.6},
   style='usb_b orange', label=None)
rr(id='rear.dc_in', name='Power supply socket (DC 15 V 1.2 A, optional supply)', type='socket', manual_ref='Rear 8', x_rear_view=464.0, z=Zd(25.3), dia=8.0,
   style='dc', label=None, note='square housing 8.8 x 10.8 mm on the drawing')
REAR_PRINTS = [
    {'kind': 'brand_mark', 'rect_xz_rear_view': [10.0, Zd(32.0), 42.0, Zd(9.0)], 'note': 'maker logo (NI), far left of the rear seen from behind'},
    {'kind': 'printed_box', 'rect_xz_rear_view': [327.8, Zd(12.7), 356.1, Zd(7.8)], 'color': '#3a3b3e', 'text': 'MIC'},
    {'kind': 'printed_box', 'rect_xz_rear_view': [366.8, Zd(12.7), 405.3, Zd(7.8)], 'color': '#3a3b3e', 'text': 'MAIN OUT'},
]
for t, u, dd in (('GAIN', 333.8, 16.6), ('R', 385.9, 16.7), ('L', 399.6, 16.7), ('iOS', 419.3, 10.0), ('USB', 446.3, 10.0), ('15V \u2393 1.2A', 464.2, 10.0)):
    REAR_PRINTS.append({'x_rear_view': u, 'x': round(W - u, 2), 'z': Zd(dd), 'text': t})
REAR_PRINTS.append({'kind': 'printed_icon', 'rect_xz_rear_view': [309.6, Zd(17.2), 312.0, Zd(14.8)], 'icon': 'lock', 'note': 'padlock icon above the Kensington slot'})
for u in (202.2, 276.0):
    REAR_PRINTS.append({'kind': 'recess', 'rect_xz_rear_view': [u - 2.5, Zd(23.0), u + 2.5, Zd(18.0)], 'r': 2.5, 'color': '#2c2c2f',
                        'note': 'threaded insert, 5 mm ring with a 2 mm hole (Crossfader review: "2 threaded screws ... on the back")'})
for c in rear: c['print_label'] = False

front = []
def ff(**c):
    c.setdefault('surface', 'front'); c.setdefault('src', FRONT); c.setdefault('conf', {'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 0.8, 'size': 1.0}})
    front.append(c); return c
ff(id='front.phones', name='PHONES OUT (3.5 mm stereo jack)', type='socket', manual_ref='Front 1', x=294.2, z=Zd(24.0), dia=6.0, protrude=0.3, style='jack_3_5', label=None)
FRONT_PRINTS = [
    {'kind': 'brand_mark', 'rect_xz': [11.9, Zd(29.8), 137.4, Zd(11.1)], 'note': 'large maker logo and wordmark on the front, left'},
    {'x': 294.3, 'z': Zd(16.5), 'text': '\u2229 PHONES OUT'},
]
END_PRINTS = [{'kind': 'brand_mark', 'rect_yz': [40.0, 21.0, 200.0, 33.0], 'note': 'maker logo and wordmark running along the end face (maker render GC IMAGE_07)'}]
END_GRIP = {'kind': 'grip_recess', 'rect_yz': [66.5, 1.7, 204.0, 16.0], 'depth_mm': 25.0, 'ribs': 7, 'slant_mm': 14.0, 'c': 'est', 'src': UNDER,
            'note': 'ribbed hand-grip pocket cut into the bottom along each end edge: trapezoid with slanted ends, ribs running front to back; '
                    'it opens on the lower part of the end face (bonedo_19 underside; GC IMAGE_07 notch; bonedo: "Griffmulden"). Length from GC IMAGE_07, height and depth estimated.'}


# ------------------------------------------------------------------ assemble
def main(sources_path, out):
    sources = json.load(open(sources_path))
    ref_files = [{k: s.get(k) for k in ('file', 'url', 'page_url', 'kind', 'view', 'source_type', 'owner', 'pixels', 'notes')} for s in sources if s.get('file')]
    ref_links = [{k: s.get(k) for k in ('url', 'page_url', 'kind', 'owner', 'notes')} for s in sources if not s.get('file')]
    ref_links += [
        {'url': 'local: raw/manuals/NI_TRAKTOR_KONTROL_S2_MK3_Manual_English_1218.pdf', 'page_url': None, 'kind': 'check', 'owner': 'us',
         'notes': 'tools/pdf_vectors.py: the top-panel overview (p.15) and face drawings (p.20) are raster images; no vector drawing exists'},
    ]
    d = {
        'schema_version': '1.1', 'id': 'traktor-kontrol-s2-mk3', 'generated': datetime.date.today().isoformat(),
        'identity': {'brand': 'Native Instruments', 'model': 'Traktor Kontrol S2 MK3', 'maker': 'Native Instruments GmbH, Berlin, Germany',
                     'category': 'controller', 'decks': 2, 'physical_decks': 2, 'mixer_channels': 2,
                     'library_id': 'native-instruments-traktor-kontrol-s2-mk3',
                     'year_released': V(2018, '3p', 'raw/pages/ddjt_announce.txt', 'announced 2018 (Digital DJ Tips, DJ TechTools launch posts)'),
                     'status': V('discontinued', 'mem', None, 'batch entry; the maker product pages survive only as Wayback copies (2022)'),
                     'software': [V('Traktor Pro 3 (included)', 'pub', CMP), V('Traktor Pro 4', 'mem', None, 'listed in the batch entry'),
                                  V('Traktor DJ 2', 'mem', None, 'listed in the batch entry'),
                                  V('Serato DJ Lite (hardware listed by Serato)', '3p', 'raw/pages/serato_hardware_page.txt'),
                                  V('Mixxx (community mapping)', '3p', 'raw/pages/mixxx_wiki_s2mk3.txt')],
                     'item_no': None,
                     'variants': {'note': 'No colour or edition variants are named in the batch entry or in any saved page. The S2 MK1 and MK2 are earlier, different units '
                                          '(MK2 438 x 308 x 67 mm, 94 mm jogs: bonedo, NI support), not variants. The S4 MK3 (traktor-s4-mk3) is the 4-channel sister. '
                                          'Legend difference: the manual drawing and every maker render print KEYLOCK on the upper tempo-strip key and SYNC on the lower one, '
                                          'with the grey strip starting under the upper key; the real units in three photos (bonedo_00, bonedo_12, crossfader_s2mk3) print SYNC above KEYLOCK '
                                          'and the grey strip runs behind both keys. The model follows the real units.',
                                  'known': [{'name': 'drawing / render legend order', 'diff': 'KEYLOCK above SYNC; grey strip under the upper key only', 'c': 'photo', 'src': MAN},
                                            {'name': 'production units (photos)', 'diff': 'SYNC above KEYLOCK; grey strip behind both keys', 'c': 'photo', 'src': 'raw/photos-other/bonedo_12_S2_Mk3.jpg'}]},
                     'naming': 'Show as "in the style of a 2-channel DJ controller"; never with the maker or model name, and never as affiliated.',
                     'predecessor': 'S2 MK2 (side-by-side photos raw/photos-other/bonedo_TRAKTOR_KONTROL_S2_MK3_MK2_Vergleich*.jpg)'},
        'coordinate_system': {
            'units': 'mm', 'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ',
            'front_panel': 'x as on top (from the unit\'s left), z up from the desk',
            'rear_panel': 'x in the unit frame (mirrored when seen from behind); x_rear_view is from the viewer\'s left when looking at the back; z up from the desk',
            'left_panel': 'y as on top, z up from the desk', 'right_panel': 'y as on top, z up from the desk',
            'heights': f'h is height above the top face; the top face is {TOPZ} mm above the desk',
            'note': 'All I/O is on the rear face except the headphone jack on the front; the end faces carry a printed wordmark and a hand-grip recess.'},
        'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party (review, dealer)',
                            'drw': 'measured on a maker vector drawing (none exists for this unit)',
                            'photo': 'measured by us on the maker\'s raster drawings (manual p.15 top, p.20 front and rear, 9.2448 px/mm on p.15 / p.20 rear) or on a maker render / photo',
                            'est': 'estimate', 'mem': 'model memory or batch entry, not checked'},
        'body': {
            'published': {'width_mm': V(486, 'pub', SPEC), 'depth_mm': V(265, 'pub', SPEC), 'height_mm': V(59, 'pub', SPEC),
                          'weight_kg': V(2.36, 'pub', 'raw/pages/ni-product-compare-wayback2019.txt', 'NI compare page: 48.6 x 26.5 x 5.9 cm / 2.36 kg; also the dealer data sheet (2.36 kg / 5.20 lbs)'),
                          'conflicts': ['Weight: 2.36 kg (NI compare page, data sheet, bonedo "2360 Gramm") vs 2.4 kg (Digital DJ Tips).',
                                        'Width: 486 mm published. The maker rear drawing is 4493 px wide at the bottom and 4455 px at the top (same 4455 px as the top view): the end walls lean in about 2 mm each. '
                                        'At 486 mm for the footprint the top face is 481.9 mm wide; the knob outlines then fit 16.0 / 13.0 / 21.2 mm (standard sizes). '
                                        'The alternative (486 mm = top face) would make the footprint 490 mm, over the published size, and the knobs 16.1 / 13.1 / 21.4 mm.',
                                        'Depth: top face 264.0 mm on the drawing at this scale vs 265 mm published (the front and rear faces probably lean too, or the figure is rounded).',
                                        'Power supply: rear print "15V \u2393 1.2A" (manual rear drawing, maker back render) and the Crossfader review (15 V, 1.2 A); the NI FAQ recommends the "Native Instruments Power Supply (18W)"; '
                                        'the dealer data sheet says 12 V. All kept; the model prints the rear label.',
                                        'Pads: 20.3 x 18.4 mm on the drawing vs 16 x 20 mm (bonedo).',
                                        'Jog: top 117.0 mm on the drawing vs 120 mm (bonedo, NI support).']},
            'measured': {
                'top_face_width_mm': V(W, 'photo', MAN, '4455 px at 9.2448 px/mm'),
                'top_face_depth_mm': V(D, 'photo', MAN, '2441 px at 9.2448 px/mm; aspect 1.825, the maker top render agrees (1.825)'),
                'footprint_width_mm': V(486.0, 'pub', SPEC, 'bottom edge of the maker rear drawing (4493 px) taken as the published width; this sets the scale'),
                'end_wall_lean_mm': V(2.05, 'photo', REAR, 'each end wall leans in toward the top by about 2 mm over the 41.8 mm face (rear drawing 4493 -> 4455 px; front drawing 1799 -> 1783 px; maker back render 1566 -> 1553 px)'),
                'top_face_above_desk_mm': V(TOPZ, 'est', REAR, 'rear face 41.8 mm (manual p.20 rear drawing, 386 px) + feet about 1.7 mm (maker front and back renders)'),
                'shell_face_height_mm': V(41.8, 'photo', REAR),
                'feet_height_mm': V(1.7, 'est', SERF, 'thin dark strips under the body in the maker front / back renders'),
                'tallest_part_above_top_mm': V(15.5, 'est', None, 'published 59 mm minus the 43.5 mm top face: fader caps and EQ knobs about 15 mm, jog top about 14 mm'),
                'scale_checks': ['Knob outlines at 9.2448 px/mm: EQ / MASTER / MIX / VOL 15.96-16.00 mm (11 knobs), GAIN / SAMPLE 12.94-12.98 mm, BROWSE / MOVE / LOOP 21.22-21.49 mm. The sister S4 MK3 uses 16.0 and 21.0 mm knobs.',
                                 'Crossfader printed end ticks 45.1 mm apart; bonedo: 45 mm crossfader (+0.2 %).',
                                 'Tempo fader printed end ticks 45.1 mm; bonedo: 45 mm pitch fader (+0.2 %).',
                                 'Jog: rim at the panel 139.3 mm vs 140 mm (bonedo, -0.5 %); metal top 117.0 mm vs 120 mm (bonedo / NI support, -2.5 %: the published figure probably includes the top bevel).',
                                 'Maker top render (serato_top-down-flat-xl) at 481.9 mm: pads within 0.2 mm, keys within 0.3 mm of the drawing; jogs and the rear knob shifted by its perspective (rear knob 3 mm toward the centre, as a camera about 0.7 m above predicts).',
                                 'Right deck = left deck + 298.82 mm on jog, pads, keys and encoders (spread 0.1 mm).']},
            'silhouette_top': {'shape': 'rectangle with small rounded corners; the end walls lean in about 2 mm toward the top', 'corner_radius_mm': V(2.0, 'est', SER),
                               'outline_mm': [[0, 0], [W, 0], [W, D], [0, D]],
                               'extras': 'the rear MIC GAIN knob sticks out behind the rear edge; nothing else protrudes'},
            'modules': [
                {'id': 'deck_left', 'rect': [0, 0, 183.04, D], 'color': '#242426', 'note': 'deck plate (matte black-grey); colours render-tuned against the maker renders and real photos'},
                {'id': 'mixer', 'rect': [183.04, 0, 298.85, D], 'color': '#2a2a2c', 'note': 'mixer plate, a shade lighter than the decks on the maker top render'},
                {'id': 'deck_right', 'rect': [298.85, 0, W, D], 'color': '#242426', 'note': 'the right deck is the left deck moved 298.82 mm right, not mirrored'}],
            'seams': [{'x': 183.04, 'y0': 0.4, 'y1': D - 0.4, 'width_mm': 0.6, 'c': 'photo', 'src': SER}, {'x': 298.85, 'y0': 0.4, 'y1': D - 0.4, 'width_mm': 0.6, 'c': 'photo', 'src': SER}],
            'end_caps': None,
            'front_fascia': {'print': 'large maker logo and wordmark at the left of the front face; PHONES OUT legend over the jack', 'controls': [c['id'] for c in front]},
            'feet': {'count': 4, 'shape': 'rectangular two-part rubber pads at the corners', 'size_mm': V([20.0, 22.0], 'est', UNDER, 'partial underside view (bonedo_19) only'),
                     'height_mm': V(1.7, 'est', SERF), 'centres_mm': [{'x': 20.0, 'y': 18.0}, {'x': W - 20.0, 'y': 18.0}, {'x': 20.0, 'y': D - 18.0}, {'x': W - 20.0, 'y': D - 18.0}],
                     'conf': {'pos': 'est', 'tol_mm': {'pos': 10.0}}, 'src': UNDER},
            'underside': {'screws': V('several screw holes', 'photo', UNDER), 'label': {'text': ['rating label'], 'c': 'photo'},
                          'grips': 'ribbed hand-grip recesses at both ends (bonedo: "An den Seiten sind Griffmulden")', 'finish': 'black plastic'},
            'side_insets': [],
            'end_grip': END_GRIP,
            'engine': {'body_color': '#1b1b1d', 'face_color': '#161618', 'top_color': '#242426', 'legend_color': '#e6e7ea', 'legend_dim_color': '#a6a8ad',
                       'top_roughness': 0.72, 'body_roughness': 0.78},
            'top_plate_finish': 'matte black-grey plates, grey tempo strips and SAMPLE square, a gloss black FX band across the mixer, white legends'},
        'materials': [
            {'part': 'housing (shell)', 'material': V('plastic', '3p', 'raw/pages/digitaldjtips_review.txt', '"a lightweight, plastic box"'), 'finish': 'matte black', 'color': '#1b1b1d'},
            {'part': 'top plates', 'material': V('plastic plates', 'est', None, 'separate deck and mixer plates with visible seams'), 'finish': 'matte black-grey', 'color': '#2a2a2c'},
            {'part': 'FX band', 'material': V('gloss black panel', 'photo', SER), 'finish': 'gloss black', 'color': '#0c0c0e'},
            {'part': 'jog top', 'material': V('metal-look', 'photo', SER, 'brushed silver on every maker render and real photo'), 'finish': 'radial brushed silver', 'color': '#a2a2a4'},
            {'part': 'jog rim', 'material': V('rubber', 'est', REAL), 'finish': 'black, slanted knurl', 'color': '#1d1d1f'},
            {'part': 'knobs', 'material': V('plastic', 'photo', SER), 'finish': 'black ribbed, white pointer', 'color': '#18191b'},
            {'part': 'pads', 'material': V('silicone, translucent', '3p', BON, '"etwas weicher als der Rest der Hartplastik-Tasten"'), 'finish': 'white when off, RGB lit', 'color': '#f4f4f6'},
            {'part': 'keys', 'material': V('hard plastic caps with lit legends', '3p', BON, '"Hartplastik-Tasten"'), 'finish': 'dark grey', 'color': '#29292b'},
            {'part': 'fader caps', 'material': V('plastic', 'est', None), 'finish': 'black with a white line', 'color': '#1c1d20'},
            {'part': 'feet', 'material': V('rubber', 'photo', UNDER), 'finish': 'black', 'color': '#0f0f10'}],
        'specs': {
            'release': V('2018', '3p', 'raw/pages/ddjt_announce.txt'),
            'price': [V('299 EUR', '3p', BON), V('$299', '3p', 'raw/pages/digitaldjtips_review.txt')],
            'software': [V('Traktor Pro 3 (included)', 'pub', CMP)],
            'decks': V('2 decks plus a sample deck (SAMPLE level)', 'pub', MTXT), 'channels': 2,
            'jog': {'top_diameter_mm': [V(117.0, 'photo', MAN, 'metal top'), V(120, '3p', BON, '"120 Millimeter an der beruehrungsempfindlichen Oberflaeche"'),
                                        V(120, 'pub', MK2, 'NI support: jog platter 120 mm (MK3) vs 94 mm (MK2)')],
                    'outer_diameter_mm': [V(139.3, 'photo', MAN), V(140, '3p', BON, '"Teller messen 140 Millimeter im Durchmesser"')],
                    'touch': V('touch-sensitive top', '3p', BON)},
            'pads': V('16 RGB pads (8 per deck)', '3p', BON), 'pad_size_mm': [V([20.3, 18.4], 'photo', MAN), V([16, 20], '3p', BON)],
            'faders': {'channel_mm': V(45, '3p', BON), 'crossfader_mm': V(45, '3p', BON), 'tempo_mm': V(45, '3p', BON)},
            'fx': V('Mixer FX: one FX knob per channel, 4 FX SELECT keys (9 effects selectable in the software)', '3p', BON),
            'audio': {'interface': V('24 bit, 44.1 / 48 kHz', 'pub', SPEC), 'mic_in': V('6.35 mm (1/4") TRS on the rear, with GAIN knob', 'pub', SPEC),
                      'outputs': V('MAIN OUT: RCA pair and 3.5 mm TRS (same signal)', 'pub', SPEC), 'headphones': V('3.5 mm TRS on the front', 'pub', SPEC)},
            'power': {'usb_bus_power': V('powered over USB 2.0; optional power supply', 'pub', CMP),
                      'rating': [V('15 V DC, 1.2 A (rear print)', 'photo', REAR), V('15 V, 1.2 A', '3p', XF), V('NI Power Supply (18 W) recommended for iOS use', 'pub', FAQ),
                                 V('12V DC', 'pub', DSHEET, 'maker data sheet as hosted by a dealer (Full Compass): "iOS port, 12V DC"')],
                      'switch': V('no power switch', '3p', BON, '"Der Einschaltknopf ... ist ... nicht mehr da"')},
            'usb': V('USB-B to the computer; USB-A "iOS" port for an iPad / iPhone cable', 'pub', MTXT),
            'midi': V('HID device; no MIDI DIN', 'est', None)},
        'io': [{'panel': c['surface'], 'id': c['id'], 'type': c.get('style'), 'role': c['name'], 'count': 1} for c in rear + front],
        'top_panel': {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': TOP_PRINTS,
                      'print_source': 'legends are drawn by the engine from this record (our own text, white on the dark plates); brand_mark zones stay blank'},
        'left_panel': {'size_mm': [D, TOPZ], 'controls': [], 'prints': END_PRINTS + [END_GRIP]},
        'right_panel': {'size_mm': [D, TOPZ], 'controls': [], 'prints': END_PRINTS + [END_GRIP]},
        'front_panel': {'controls': front, 'prints': FRONT_PRINTS},
        'rear_panel': {'controls': rear, 'prints': REAR_PRINTS},
        'internals': {
            'known': ['Audio interface 24 bit at 44.1 / 48 kHz (maker specifications).',
                      'Bus-powered over USB 2.0; LED brightness and output level do not change with the optional supply (NI support MK2 vs MK3).',
                      'Jog wheels: touch-sensitive tops; the jogs can be removed (NI community threads on loose / removed jog wheels) and calibrated (NI jog calibration guide).',
                      'Faders and knobs can be calibrated in the software (NI support articles).'],
            'not_known': ['board layout and chip set', 'fader, pot and encoder part numbers', 'jog touch sensor construction', 'internal bracing'],
            'photos': [],
            'note': 'No teardown, service manual, exploded view or spare-parts list was found (raw/NOT-FOUND.md).'},
        'models_3d': {'exact': None, 'nearest': [], 'searched': ['recorded in raw/NOT-FOUND.md by the download run'],
                      'note': 'none used; never downloaded, imported or traced. Our model is procedural from this dossier.'},
        'reference_files': ref_files, 'reference_links': ref_links,
        'gaps': [
            'No vector drawing: the manual top overview is a 4460 x 2701 raster; positions are measured on it at 9.2448 px per mm (about +-0.3 mm on flat parts).',
            'Scale rests on the published 486 mm being the footprint (bottom edge of the rear drawing); see body.published.conflicts.',
            'Heights are estimates (knobs, jog, encoders, fader caps about +-2 mm); the maker states only the 59 mm overall height.',
            'Feet: no full underside photo; count, size and positions are estimates.',
            'End-face grip recess: shape seen only in one maker render and one partial underside photo; size and depth estimated.',
            'No teardown, service manual, schematic, spare parts or FCC photos: internals are function level only.',
            'Lit colours of keys and pads are as rendered by the maker; in use they are set by the software.',
            'Front and rear socket positions come from the manual\'s raster face drawings (rear 9.2448 px/mm, front 3.70 px/mm), +-0.8 mm.']}
    for c in controls + front + rear:
        for k in [k for k, v in c.items() if v is None]: del c[k]
    for p in TOP_PRINTS:
        for k in [k for k, v in p.items() if v is None]: del p[k]
    json.dump(d, open(f'{out}/dossier.json', 'w'), indent=1, ensure_ascii=False)
    n = {}
    for c in controls: n[c['section']] = n.get(c['section'], 0) + 1
    print('top', len(controls), n, 'front', len(front), 'rear', len(rear), 'prints', len(TOP_PRINTS), 'refs', len(ref_files), len(ref_links))

if __name__ == '__main__': main(sys.argv[1], sys.argv[2])
