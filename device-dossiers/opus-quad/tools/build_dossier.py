#!/usr/bin/env python3
"""Assemble opus-quad/dossier.json from the measurements taken on the maker's 1:1 vector dimension sheet
(raw/manuals/OPUS-QUAD_dimensions_pioneerdj_see-details.pdf, page 1), the operating instructions (DRI1795D),
the maker renders and the review photos. Run from the device folder: python3 -I tools/build_dossier.py
All positions in mm. Top view: x right from the left end, y toward the DJ, measured in plan (seen from above)
from the rear edge of the main body; the screen housing stands out behind it (negative y)."""
import json, math, os, sys, datetime

HERE = os.path.dirname(os.path.abspath(__file__)); DEV = os.path.dirname(HERE)
os.chdir(DEV)

DRW = 'raw/manuals/OPUS-QUAD_dimensions_pioneerdj_see-details.pdf#page=1'
MANF = 'raw/manuals/OPUS-QUAD_DRI1795D_manual.pdf'
def man(p): return f'{MANF}#page={p}'
RTOP = 'raw/photos-official/pioneerdj_product-images_opus-quad_2.png'
RANG = 'raw/photos-retailer/djhookup_opus-quad_prm_angle_230130.png'
RFRONT = 'raw/photos-retailer/djhookup_opus-quad_prm_front-2_230130.png'
RREAR = 'raw/photos-retailer/djhookup_opus-quad_prm_rear_230130.png'
REAL3 = 'raw/photos-other/bonedo_03_Pioneer_DJ_Opus_Quad_Test_Review-93534.jpg'
REAL4 = 'raw/photos-other/bonedo_04_Pioneer_DJ_Opus_Quad_Test_Review-93525.jpg'
P = 'raw/pages/'

TH = math.radians(5.0)                      # deck / mixer top plane, falls toward the DJ
REAR_Z = 109.42                              # top plane height above the desk at y = 0 (side view)
def z_top(y): return REAR_Z - math.tan(TH) * y
HT = math.radians(14.0)                      # screen housing top plane
def z_house(y): return 141.62 - math.tan(HT) * (y + 65.25)
def on_house(y):
    """seat height (base_z, perpendicular to the deck plane) of a part on the housing top at plan y"""
    return round((z_house(y) - z_top(y)) * math.cos(TH), 2)
RD = 555.2                                   # right deck = left deck moved 555.2 mm right (not mirrored)

def conf(pos='drw', size='drw', h='est', tp=0.3, ts=0.3, th=1.5):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}

C = []
def add(**c):
    c.setdefault('surface', 'top'); c.setdefault('src', DRW)
    c.setdefault('conf', conf())
    C.append(c); return c

ORANGE = '#ff8a1e'; WHITE = '#f2f2f6'; RED = '#ff3b30'; GREYF = '#a9abb3'; COPPER = '#c98a6a'

def knob(id, sec, name, x, y, dia, h, label=None, ends=None, style='knob_pointer', **kw):
    c = add(id=id, section=sec, type='knob', name=name, x=round(x, 2), y=round(y, 2), dia=dia, h=h, shape='round', style=style, **kw)
    if label: c['label'] = label
    if ends: c['scale_end_labels'] = ends
    return c

def key(id, sec, name, x, y, w, d, h=3.0, style='framed', light=GREYF, **kw):
    return add(id=id, section=sec, type='button', name=name, x=round(x, 2), y=round(y, 2), w=w, d=d, h=h, shape='rounded_rect', style=style, light=light, **kw)

def rkey(id, sec, name, x, y, dia, h=3.0, style='round', **kw):
    return add(id=id, section=sec, type='button', name=name, x=round(x, 2), y=round(y, 2), dia=dia, h=h, shape='round', style=style, **kw)

# ------------------------------------------------------------------ rear strips (y 0..95)
knob('rear_left.zone_level', 'rear_left', 'ZONE level knob', 56.34, 35.80, 16.0, 17.7, 'ZONE', ['-\u221e', '+5 dB'],
     scale={'ticks': 3}, manual_ref='top 1 (page 101)', function='ZONE output level',
     conf=conf(h='drw', th=1.0), h_note='front view: knob top 124.0 mm above the desk, top plane 106.3 there')
knob('rear_left.booth_level', 'rear_left', 'BOOTH level knob', 56.34, 70.67, 16.0, 17.7, 'BOOTH', ['-\u221e', '0'],
     manual_ref='top 2 (page 97)', function='BOOTH output level')
for side, dx, sec in (('left', 0.0, 'rear_left'), ('right', RD, 'rear_right')):
    key(f'{sec}.track_search_prev', sec, 'TRACK SEARCH |\u25c4\u25c4 button', 103.04 + dx, 80.40, 15.6, 9.96, cap_icon='arrow_left',
        manual_ref='deck 1 (page 63)', function='previous track / cue-loop call with SHIFT', light=GREYF)
    key(f'{sec}.track_search_next', sec, 'TRACK SEARCH \u25ba\u25ba| button', 122.04 + dx, 80.40, 15.6, 9.96, cap_icon='arrow_right',
        manual_ref='deck 1 (page 63)', function='next track / cue-loop call with SHIFT', light=GREYF)
    add(id=f'{sec}.deck_display', section=sec, type='display', name='Deck display (colour LCD under a black glass panel)',
        x=round(190.79 + dx, 2), y=62.42, w=196.9, d=65.65,
        screen={'x': round(185.24 + dx, 2), 'y': 62.22, 'w': 96.1, 'd': 54.88}, style='lcd', accent=ORANGE, bezel_mm=0.5,
        glass={'x0': round(92.34 + dx, 2), 'x1': round(289.24 + dx, 2), 'y0': 29.6, 'y1': 95.24, 'note': 'black glass panel that also carries TRACK SEARCH and DECK keys'},
        manual_ref='deck 2 (page 63)', function='track, time, BPM, key, loop and waveform of the selected deck', conf=conf(h='est', th=0.5))
    a, b = ((1, 3) if side == 'left' else (2, 4))
    key(f'{sec}.deck_{a}', sec, f'DECK {a} button', 254.24 + dx, 52.26, 15.6, 9.96, cap_text=str(a), light=ORANGE,
        label='DECK', light_note='lit orange when selected (render and photos)', manual_ref='deck 3 (page 64)', function=f'select deck {a}')
    key(f'{sec}.deck_{b}', sec, f'DECK {b} button', 254.24 + dx, 72.18, 15.6, 9.96, cap_text=str(b), light=WHITE,
        light_note='white when not selected', manual_ref='deck 3 (page 64)', function=f'select deck {b}')
for i, x in ((1, 845.44), (2, 872.94)):
    add(id=f'rear_right.usb_{i}', section='rear_right', type='socket', name=f'USB {i} port (USB-A, storage) under a hinged cover', x=x, y=24.17,
        w=19.4, d=17.73, style='usb_a', cover={'w': 19.4, 'd': 17.73, 'notch_dia': 11.5, 'color': '#1c1c1e', 'note': 'flip-up dust cover with a finger notch at the front edge'},
        label=f'USB {i}', sublabel='5 V \u23931 A', manual_ref='USB 1 (page 46)', function='USB storage device (5 V / 1 A)', conf=conf(h='est', th=1.0))

# ------------------------------------------------------------------ decks (left measured; right = left + 555.2)
def deck(sec, dx, n):
    S = lambda v: round(v + dx, 2)
    rkey(f'{sec}.quantize', sec, 'QUANTIZE button', S(56.34), 117.34, 10.0, 2.5, style='round_lit', light=RED, label='QUANTIZE', sublabel='CALL', label_gap_mm=7.1, shift_box='WAKE UP',
         manual_ref='deck 5 (page 64)', function='quantize on/off for the deck')
    for k, L in enumerate('ABCDEFGH'):
        add(id=f'{sec}.hot_cue_{L.lower()}', section=sec, type='button', name=f'HOT CUE {L} button', x=S(89.34 + 27.4 * k), y=117.71, w=21.39, d=14.62, h=4.0,
            hole={'w': 22.6, 'd': 15.54}, shape='rounded_rect', style='rubber_grey', cap_color='#2b2c30', cap_letter=L,
            light_bar={'w': 16.13, 'd': 1.2, 'dy': 0.0, 'color': WHITE, 'note': 'thin lit bar across the cap; RGB in use (white in the render)'},
            manual_ref='deck 4 (page 64, 80)', function=f'set / call hot cue {L}')
    knob(f'{sec}.beat_loop', sec, 'BEAT LOOP knob (push: RELOOP)', S(56.34), 151.51, 17.4, 14.6, 'BEAT LOOP', None, style='knob_cap_copper',
         skirt_dia=18.9, body_color='#b77a5e', cap_color='#1c1c1e', top_dia=11.0, sublabel='RELOOP', no_scale=True,
         manual_ref='deck 7 (page 64)', function='turn: loop length; push: loop on / reloop',
         conf=conf(h='drw', th=1.0), h_note='top centre 1.27 mm nearer the DJ than the base in plan: 1.27 / sin 5 deg')
    key(f'{sec}.shift', sec, 'SHIFT button', S(90.64), 151.28, 16.5, 9.5, hole={'w': 21.5, 'd': 12.36}, cap_text='SHIFT', light=GREYF,
        manual_ref='deck 6 (page 64)', function='second functions', conf=conf(size='photo', ts=0.8))
    rkey(f'{sec}.loop_in', sec, 'LOOP IN button', S(45.33), 179.10, 14.1, 3.5, style='round_lit_ring', light=ORANGE, cap_text='IN', hole_dia=14.5,
         manual_ref='deck (page 64)', function='loop in point')
    rkey(f'{sec}.loop_out', sec, 'LOOP OUT button', S(67.34), 178.89, 14.1, 3.5, style='round_lit_ring', light=ORANGE, cap_text='OUT', hole_dia=14.5,
         manual_ref='deck (page 64)', function='loop out point')
    key(f'{sec}.beat_jump_back', sec, 'BEAT JUMP \u25c4 button', S(46.84), 217.73, 15.7, 10.06, cap_icon='arrow_left',
        manual_ref='deck (page 64)', function='jump back by the beat jump value')
    key(f'{sec}.beat_jump_fwd', sec, 'BEAT JUMP \u25ba button', S(65.84), 217.73, 15.7, 10.06, cap_icon='arrow_right',
        manual_ref='deck (page 64)', function='jump forward; SHIFT: change value')
    key(f'{sec}.slip_rev', sec, 'SLIP REV button', S(56.34), 256.28, 16.5, 9.5, hole={'w': 21.5, 'd': 12.36}, cap_text='SLIP REV', light=GREYF,
        manual_ref='deck (page 64)', function='slip reverse', conf=conf(size='photo', ts=0.8))
    rkey(f'{sec}.cue', sec, 'CUE button', S(56.34), 318.02, 36.4, 5.0, style='transport_ring', light=ORANGE, cap_text='CUE', cap_text_lit=False, ring_width_mm=2.3,
         light_note='orange ring in the review photos, white in the maker render', manual_ref='deck (page 64)', function='cue', conf=conf(h='est', th=1.5),
         photo_src=REAL3)
    rkey(f'{sec}.play', sec, 'PLAY/PAUSE button', S(56.34), 363.84, 36.4, 5.0, style='transport_ring', light=WHITE, cap_text='\u25b6/II', cap_text_lit=False, ring_width_mm=2.3,
         manual_ref='deck (page 64)', function='play / pause')
    key(f'{sec}.vinyl', sec, 'VINYL button', S(279.84), 151.28, 16.5, 9.5, hole={'w': 21.5, 'd': 12.36}, cap_text='VINYL', light=GREYF,
        manual_ref='jog 4 (page 69)', function='vinyl / normal jog mode', conf=conf(size='photo', ts=0.8))
    key(f'{sec}.beat_sync', sec, 'BEAT SYNC button', S(308.64), 151.28, 15.7, 10.06, cap_text='BEAT\nSYNC', light=WHITE,
        manual_ref='deck (page 64)', function='beat sync')
    key(f'{sec}.master', sec, 'MASTER button', S(327.64), 151.28, 15.7, 10.06, cap_text='MASTER', light=ORANGE,
        manual_ref='deck (page 64)', function='set this deck as the tempo master')
    knob(f'{sec}.vinyl_speed', sec, 'VINYL SPEED knob', S(318.14), 117.87, 15.0, 16.0, 'VINYL SPEED', None, scale={'ticks': 3},
         manual_ref='jog 3 (page 69)', function='stop / start speed when the jog top is pressed / released')
    knob(f'{sec}.jog_feel', sec, 'JOG FEEL knob', S(290.24), 188.0, 16.0, 16.0, 'JOG FEEL', ['LIGHT', 'HEAVY'], scale={'ticks': 3},
         manual_ref='jog 5 (page 69)', function='jog wheel weight')
    rkey(f'{sec}.key_sync', sec, 'KEY SYNC button', S(318.14), 178.90, 12.0, 3.0, style='round_framed', light=WHITE, cap_text='KEY\nSYNC',
         manual_ref='deck (page 64)', function='key sync')
    rkey(f'{sec}.tempo_range', sec, 'TEMPO (range) button', S(318.14), 214.76, 10.0, 2.5, style='round_unlit', label='TEMPO',
         manual_ref='deck (page 64)', function='tempo range')
    rkey(f'{sec}.master_tempo', sec, 'MASTER TEMPO button', S(318.14), 243.75, 10.0, 2.5, style='round_led_dot', label='MASTER TEMPO', light_note='orange LED dot when on',
         led_dot={'dia': 2.4, 'color': ORANGE}, manual_ref='deck (page 64)', function='key lock')
    rkey(f'{sec}.tempo_reset', sec, 'TEMPO RESET button', S(295.14), 319.68, 13.8, 3.0, style='round_metal_dot', label='RESET', side_label='0',
         led_dot={'dia': 2.2, 'color': WHITE}, manual_ref='deck (page 64)', function='return the tempo to 0 %')
    add(id=f'{sec}.tempo', section=sec, type='pitch_fader', name='TEMPO slider', x=S(318.14), y=319.65,
        slot={'x': S(318.14), 'y0': 266.73, 'y1': 372.74, 'w': 2.0}, slot_length_mm=106.0,
        travel_conf={'v': None, 'c': 'est', 'src': None, 'note': 'travel not published; slot 106.0 mm on the drawing'},
        cap={'w': 16.9, 'd': 19.6, 'h': 15.0, 'color': '#1c1c1e', 'finish': 'black with a white centre line', 'line_color': '#e8e8ea'},
        well={'rect': [S(305.99), 258.33, S(330.29), 381.65], 'r': 1.5}, h=15.0, shape='slot', style='pitch_long', orientation='vertical',
        side_labels_print=['-', '+'], manual_ref='deck (page 64)', function='tempo; minus at the rear, plus toward the DJ', shown_at='centre')
    add(id=f'{sec}.jog', section=sec, type='jog_wheel', name='Jog wheel with jog display', x=S(185.24), y=254.85,
        dia=206.0, top_dia=172.0, cone_dia=191.0, recess_dia=219.7, print_ring_dia=247.8, h=18.5, hub_dia=15.25, display_dia=80.0,
        style='jog_cone_display', top_finish='satin', top_color='#151517', rim_color='#242427',
        led_ring={'inner_dia': 210.4, 'outer_dia': 213.0, 'color': ORANGE, 'z': 0.4},
        display_accent=WHITE, swirl_grooves=36,
        profile='206 mm rotating part (maker) in a 219.7 mm recess; a swirl-grooved cone rises to about 191 mm, then a flat touch top about 172 mm, '
                'about 18.5 mm above the panel; an 80 mm round jog display in the centre; an orange LED ring lies in the recess round the wheel',
        diameter_src={'v': 206, 'c': 'pub', 'src': P + 'pioneerdj_product_opus-quad.txt'},
        manual_ref='jog 1-2 (page 69)', function='jog: pitch bend / scratch / search; display shows the play position',
        conf=conf(pos='drw', size='drw', h='drw', tp=0.4, ts=0.5, th=1.5),
        h_note='flat top rings are 1.6 mm nearer the DJ than the base rings in plan: 1.6 / sin 5 deg = 18.4')
deck('deck_left', 0.0, 1); deck('deck_right', RD, 2)

# ------------------------------------------------------------------ mixer
MX = 'mixer'
knob('mixer.mic1_level', MX, 'MIC 1 LEVEL knob', 363.31, 117.91, 13.0, 16.0, 'LEVEL', ['-\u221e', '0'], group_label='MIC 1',
     manual_ref='MIC 1 (page 98)', function='MIC 1 level')
for nm, y in (('HI', 140.78), ('MID', 160.71), ('LOW', 180.66)):
    knob(f'mixer.mic1_{nm.lower()}', MX, f'MIC 1 EQ {nm} knob', 363.34, y, 13.0, 16.0, nm, ['-12', '+12'], scale={'ticks': 3},
         manual_ref='MIC 2 (page 98)', function=f'MIC 1 {nm} EQ, -12 to +12 dB')
add(id='mixer.mic1_switch', section=MX, type='switch', name='MIC 1 OFF / ON / TALKOVER switch', x=363.34, y=202.88, w=17.0, d=7.77, h=5.0,
    shape='slide', style='slide_3pos', orientation='horizontal', positions=['OFF', 'ON', 'TALKOVER'],
    lever={'w': 7.6, 'd': 4.2, 'h': 4.0, 'position': 0, 'note': 'shown at OFF as in the drawing'}, manual_ref='MIC 4 (page 98)',
    function='mic off / on / talk-over')
add(id='mixer.mic1_indicator', section=MX, type='led_meter', name='MIC indicator', x=374.29, y=192.42, w=2.1, d=2.1, style='indicator',
    leds={'count': 1, 'pitch': 1, 'dia': 2.1, 'colors': [RED], 'lit': 1}, light=RED, manual_ref='MIC 3 (page 98)', function='lit: mic on; blinks: talk-over',
    conf=conf(h='est', th=0.5))
CHX = {3: 404.34, 1: 443.34, 2: 482.34, 4: 521.34}
METX = {3: 387.34, 1: 426.34, 2: 465.29, 4: 504.34}
for ch, x in CHX.items():
    knob(f'mixer.trim_{ch}', MX, f'CH{ch} TRIM knob', x, 117.89, 14.0, 17.9, 'TRIM', ['-\u221e', '+9'], scale={'ticks': 2},
         manual_ref='channel 1 (page 92)', function=f'channel {ch} input gain', conf=conf(h='drw', th=1.0),
         h_note='front view: knob tops about 117 mm above the desk; top plane 99.1 there')
    for nm, y, ey in (('HI', 144.55, 'channel 3'), ('MID', 172.44 if ch != 1 else 172.34, 'channel 3'), ('LOW', 200.34, 'channel 3')):
        knob(f'mixer.eq_{nm.lower()}_{ch}', MX, f'CH{ch} EQ {nm} knob', x, y, 16.0, 17.9, nm, ['-26', '+6'], scale={'ticks': 3},
             manual_ref='channel 3 (page 92)', function=f'channel {ch} {nm} EQ, -26 to +6 dB')
    knob(f'mixer.color_{ch}', MX, f'CH{ch} COLOR knob (Sound Color FX)', x, 235.03, 11.6, 16.0, None, ['LOW', 'HI'], style='knob_cap_smooth_copper',
         body_color='#b77a5e', cap_color='#1a1a1c', cap_dia=7.8, scale={'arc': True, 'gap_mm': 7.2, 'color': '#e4e5e8'},
         manual_ref='sound color fx 3 (page 103)', function=f'Sound Color FX amount for channel {ch}', conf=conf(h='est', th=2.0))
    key(f'mixer.cue_{ch}', MX, f'CH{ch} CUE button', x, 261.56, 24.0, 8.56, h=3.0, style='lit_full', light=WHITE,
        manual_ref='channel 5 (page 92)', function=f'headphone cue for channel {ch}')
    add(id=f'mixer.fader_{ch}', section=MX, type='channel_fader', name=f'CH{ch} channel fader', x=x, y=312.3,
        slot={'x': x, 'y0': 286.67, 'y1': 338.0, 'w': 3.0}, travel_mm=None,
        travel_conf={'v': None, 'c': 'est', 'src': None, 'note': 'not published; the slot is about 51 mm and the cap travels about 45 mm on the drawing'},
        cap={'w': 19.8, 'd': 9.0, 'h': 16.0, 'color': '#1d1d20', 'finish': 'black with a white centre line', 'line_color': '#f0f0f2'},
        scale={'x0': x + 19.2, 'x1': x + 19.2, 'y0': 288.5, 'y1': 334.5, 'dots': 11}, h=16.0, shape='slot', style='fader_flat', label=None,
        orientation='vertical', shown_at='middle (as in the maker render; the drawing shows it at the bottom, y 333.79)',
        manual_ref='channel 7 (page 92)', function=f'channel {ch} level', conf=conf(h='drw', th=1.5),
        h_note='front view: cap tops about 96.5 mm above the desk at y 333.8 (top plane 80.2)')
    add(id=f'mixer.meter_{ch}', section=MX, type='led_meter', name=f'CH{ch} level indicator', x=METX[ch], y=172.1, w=4.0, d=76.22, orientation='vertical',
        leds={'count': 11, 'pitch': 6.48, 'y0': 140.0, 'w': 3.0, 'd': 3.6, 'shape': 'rect', 'colors': [RED] + [WHITE] * 4 + [ORANGE] * 6, 'lit': 7},
        style='meter_column', manual_ref='channel 2 (page 92)', function='channel level before the fader',
        conf=conf(pos='drw', size='photo', h='est', ts=0.5, th=0.5), led_src=RTOP)
add(id='mixer.master_meter', section=MX, type='led_meter', name='Master level indicator (L / R)', x=562.34, y=172.1, w=20.0, d=76.22, orientation='vertical',
    leds={'count': 11, 'pitch': 6.48, 'y0': 140.0, 'w': 3.0, 'd': 3.6, 'shape': 'rect', 'columns': [554.34, 570.34], 'colors': [RED] * 2 + [WHITE] * 4 + [ORANGE] * 5, 'lit': 7},
    scale_labels=['9', '6', '3', '0', '-3', '-6', '-9', '-12', '-15', '-18', '-24'], clip={'x': 562.34, 'y': 134.1, 'label': 'CLIP'},
    style='meter_column', manual_ref='master 10-11 (page 93)', function='master output level and CLIP', conf=conf(pos='drw', size='photo', h='est', ts=0.5, th=0.5))
knob('mixer.master_level', MX, 'MASTER level knob', 562.34, 117.89, 16.0, 17.9, 'MASTER', ['-\u221e', '+5 dB'], scale={'ticks': 2},
     manual_ref='master 9 (page 93)', function='master output level')
for nm, x, y in (('SPACE', 353.64, 225.89), ('DUB ECHO', 373.04, 225.89), ('CRUSH', 353.64, 244.52), ('SWEEP', 373.04, 244.52), ('NOISE', 353.64, 263.15), ('FILTER', 373.04, 263.15)):
    key('mixer.scfx_' + nm.lower().replace(' ', '_'), MX, f'SOUND COLOR FX {nm} button', x, y, 15.7, 9.27, cap_text=nm.replace(' ', '\n'), light=WHITE,
        manual_ref='sound color fx 1 (page 103)', function=f'select the {nm} Sound Color FX')
knob('mixer.scfx_parameter', MX, 'Sound Color FX PARAMETER knob', 363.34, 287.30, 16.0, 17.9, 'PARAMETER', ['MIN', 'MAX'], scale={'ticks': 2},
     manual_ref='sound color fx 2 (page 103)', function='filter / effect parameter')
knob('mixer.phones_mix', MX, 'Headphones MIX knob', 363.34, 322.17, 16.0, 17.9, '\u2229 MIX', ['CUE', 'MASTER'], scale={'ticks': 3},
     manual_ref='headphones 1 (page 96)', function='headphone balance cue / master')
knob('mixer.phones_level', MX, 'Headphones LEVEL knob', 363.29, 350.43, 16.0, 17.9, '\u2229 LEVEL', ['-\u221e', '0'], scale={'ticks': 2},
     manual_ref='headphones 2 (page 96)', function='headphone level')
knob('mixer.fx_select', MX, 'Beat FX FX SELECT knob', 562.36, 235.54, 16.0, 17.9, 'FX SELECT', None, style='knob_smooth_no_pointer', group_label='BEAT FX',
     manual_ref='beat fx 2 (page 108)', function='select a Beat FX', notes='endless-looking plain knob without a pointer in the render')
rkey('mixer.fx_tap', MX, 'Beat FX TAP button', 562.34, 259.78, 14.0, 3.0, style='round', cap_text='TAP', light=WHITE,
     manual_ref='beat fx 3 (page 108)', function='tap BPM; AUTO by default')
key('mixer.fx_beat_left', MX, 'Beat FX BEAT \u25c4 button', 551.34, 280.49, 15.7, 9.27, cap_icon='arrow_left', light=WHITE,
    manual_ref='beat fx 4 (page 108)', function='halve the beat fraction')
key('mixer.fx_beat_right', MX, 'Beat FX BEAT \u25ba button', 573.65, 280.49, 15.7, 9.27, cap_icon='arrow_right', light=WHITE,
    manual_ref='beat fx 4 (page 108)', function='double the beat fraction')
knob('mixer.fx_time', MX, 'Beat FX TIME knob', 562.34, 306.52, 16.0, 17.9, 'TIME', None, style='knob_smooth_no_pointer',
     manual_ref='beat fx 5 (page 108)', function='Beat FX time parameter')
knob('mixer.fx_level_depth', MX, 'Beat FX LEVEL/DEPTH knob', 562.34, 340.80, 16.0, 17.9, 'LEVEL/DEPTH', ['MIN', 'MAX'], scale={'ticks': 2},
     manual_ref='beat fx 6 (page 108)', function='Beat FX level / depth')
rkey('mixer.fx_on_off', MX, 'Beat FX ON/OFF button', 562.34, 372.94, 24.0, 4.0, style='transport_ring', light=ORANGE, label='ON/OFF', ring_width_mm=2.6,
     inner_dia=18.0, manual_ref='beat fx 7 (page 108)', function='Beat FX on / off (blinks when on)')
add(id='mixer.crossfader', section=MX, type='crossfader', name='Crossfader', x=462.84, y=373.4,
    slot={'y': 373.4, 'x0': 435.84, 'x1': 489.84, 'w': 3.0}, slot_length_mm=54.0, travel_mm=44.0,
    travel_conf={'v': 44.0, 'c': 'drw', 'src': DRW, 'note': 'end marks 44.0 mm apart (x 440.84 and 484.84); the cap is drawn at the A end'},
    cap={'w': 11.8, 'd': 18.74, 'h': 16.0, 'color': '#1d1d20', 'finish': 'black with a white centre line', 'line_color': '#f0f0f2'},
    end_marks=[{'x': 440.84, 'w': 0.56, 'd': 11.1}, {'x': 484.84, 'w': 0.56, 'd': 11.1}], h=16.0, shape='slot', style='fader_flat',
    orientation='horizontal', side_labels=['A', 'B'], shown_at='centre (maker render); the drawing shows it at the A end',
    manual_ref='channel 8 (page 92)', function='crossfade A / B')

# ------------------------------------------------------------------ screen housing (14 deg top, 9 deg to the deck plane)
HS = 'screen'
def hkey(id, name, x, y, w, d, **kw):
    c = key(id, HS, name, x, y, w, round(d / math.cos(HT), 2), h=2.5, base_z=on_house(y), housing_tilt_deg=9.0, d_plan=d, **kw)
    c['conf'] = conf(h='est', th=1.0); return c
hkey('screen.waveform', 'WAVEFORM button', 318.74, -50.21, 23.4, 7.76, cap_text='WAVEFORM', light=GREYF, manual_ref='browse 2 (page 48)', function='show the WAVEFORM screen')
hkey('screen.beat_fx', 'BEAT FX button', 318.74, -25.37, 23.4, 7.76, cap_text='BEAT FX', light=GREYF, manual_ref='beat fx 1 (page 108)', function='show the BEAT FX screen')
hkey('screen.shortcut', 'SHORTCUT button', 318.74, -0.53, 23.4, 7.76, cap_text='SHORTCUT', light=GREYF, sublabel='-UTILITY', manual_ref='browse 1 (page 48)', function='SHORTCUT screen; SHIFT: UTILITY')
c = knob('screen.smooth_echo', HS, 'SMOOTH ECHO knob', 319.02, 46.0, 16.0, 17.9, 'SMOOTH ECHO', ['-\u221e', '0'], scale={'ticks': 2},
         base_z=on_house(46.0), housing_tilt_deg=9.0, manual_ref='smooth echo 1 (page 117)', function='Smooth Echo level')
hkey('screen.smooth_echo_on', 'SMOOTH ECHO ON button', 318.74, 72.63, 18.5, 9.99, cap_text='ON', light=WHITE, sublabel='-SETTING', manual_ref='smooth echo 2 (page 117)', function='Smooth Echo on; SHIFT: settings')
hkey('screen.source', 'SOURCE button', 599.99, -49.14, 18.5, 10.0, cap_text='SOURCE', light=GREYF, manual_ref='browse 4 (page 48)', function='SOURCE screen')
hkey('screen.browse', 'BROWSE button', 621.99, -49.14, 18.5, 10.0, cap_text='BROWSE', light=GREYF, manual_ref='browse 5 (page 48)', function='BROWSE screen')
hkey('screen.playlist', 'PLAYLIST button', 599.99, -26.24, 18.5, 10.0, cap_text='PLAYLIST', light=GREYF, manual_ref='browse 6 (page 48)', function='PLAYLIST screen')
hkey('screen.tag_list', 'TAG LIST button', 621.99, -26.24, 18.5, 10.0, cap_text='TAG LIST', light=GREYF, manual_ref='browse 7 (page 48)', function='TAG LIST screen')
hkey('screen.back', 'BACK button', 599.5, -2.2, 16.9, 7.5, style='rubber', label='BACK', shape_note='curved key following the selector dish', manual_ref='browse 8 (page 48)', function='back one level')
hkey('screen.tag_track', 'TAG TRACK button', 622.5, -2.2, 16.9, 7.5, style='rubber', label='TAG TRACK', manual_ref='browse 9 (page 48)', function='add / remove the track from the tag list')
add(id='screen.selector', section=HS, type='encoder', name='Smart rotary selector (push, tilts four ways)', x=611.0, y=27.37, dia=21.2, h=14.0,
    skirt_dia=25.1, ring_dia=41.5, style='encoder_large_copper', body_color='#b77a5e', dish={'dia': 41.5, 'x': 609.67, 'y': 22.96, 'color': '#141416'},
    arrows_print=True, base_z=on_house(27.37), housing_tilt_deg=9.0, manual_ref='browse 10 (page 40, 48)', function='scroll / enter; tilt for cursor moves',
    conf=conf(h='est', th=2.0))
hkey('screen.load_13', 'LOAD 1/3 button', 599.99, 72.63, 18.5, 9.99, cap_text='1/3', light=ORANGE, label='LOAD', manual_ref='browse 11 (page 48)', function='load to deck 1 or 3')
hkey('screen.load_24', 'LOAD 2/4 button', 621.99, 72.63, 18.5, 9.99, cap_text='2/4', light=ORANGE, sublabel='\u2022\u2022INST.DOUBLES', manual_ref='browse 11 (page 48)', function='load to deck 2 or 4; twice: instant doubles')
disp = add(id='screen.display', section=HS, type='display', name='10.1-inch colour touch screen (main display)', x=462.84, y=15.59,
    w=244.58, d=round(158.51 / math.cos(HT), 2), plan={'x0': 340.55, 'x1': 585.13, 'y0': -63.67, 'y1': 94.84, 'note': 'bezel outline seen from above'},
    screen={'x': 462.84, 'y': 15.59, 'w': 217.38, 'd': round(132.12 / math.cos(HT), 2), 'plan_y0': -50.47, 'plan_y1': 81.64, 'plan_d': 132.12},
    style='lcd_touch', accent='#2f8cff', bezel_mm=3.0, base_z=on_house(15.59), housing_tilt_deg=9.0,
    diagonal_in={'v': 10.1, 'c': 'pub', 'src': P + 'pioneerdj_product_opus-quad.txt'},
    housing={'plan_x0': 290.84, 'plan_x1': 634.84, 'plan_y_rear_top': -67.31, 'plan_y_rear_foot': -75.53, 'top_z_rear': 141.62, 'color': '#151618'},
    notes='d values are along the tilted glass (plan d / cos 14 deg); the glass lies in the housing top plane, 14 deg to the desk',
    manual_ref='browse 3 (page 34, 48)', function='touch screen: browse, mixer information, FX', conf=conf(h='est', th=1.0))

# ------------------------------------------------------------------ prints on the top face (our own text and shapes)
PP = []
def pp(**p):
    p.setdefault('c', 'drw'); p.setdefault('src', DRW); PP.append(p); return p
def ptext(id, x, y, text, size=2.2, w=None, color=None, src=None, c='photo'):
    w = w or max(6.0, len(text) * size * 0.62)
    p = pp(id=id, kind='printed_text', rect=[round(x - w / 2, 2), round(y - size * 0.7, 2), round(x + w / 2, 2), round(y + size * 0.7, 2)], text=text,
           text_size=size, c=c, src=src or RTOP)
    if color: p['color'] = color
    return p
for dx, s in ((0.0, 'deck_left'), (RD, 'deck_right')):
    jx = 185.24 + dx
    pp(id=f'{s}.jog_print_ring', kind='printed_arc', centre=[round(jx, 2), 254.88], r=123.9, line_mm=0.5, color='#141416', from_deg=0, to_deg=360,
       note='dark ring round the jog area (embossed line, dia 247.8)')
    pp(id=f'{s}.jog_recess', kind='recess_ring', centre=[round(jx, 2), 254.85], r0=103.0, r1=109.85, color='#09090a', note='channel round the wheel (dia 219.7)')
    ptext(f'{s}.hot_cue_title', 185.0 + dx, 105.5, 'HOT CUE', 2.3)
    ptext(f'{s}.beat_jump_title', 56.34 + dx, 208.8, 'BEAT JUMP', 2.1)
    ptext(f'{s}.beat_jump_value', 56.34 + dx, 226.6, 'VALUE', 1.8)
    ptext(f'{s}.tempo_minus', 302.0 + dx, 268.5, '\u2212', 2.4)
    ptext(f'{s}.tempo_plus', 302.0 + dx, 370.5, '+', 2.4)
    ptext(f'{s}.ts_title', 112.54 + dx, 71.6, 'TRACK SEARCH', 2.1)
    pp(id=f'{s}.ts_shift_box', kind='printed_frame', rect=[round(99.4 + dx, 2), 88.9, round(125.7 + dx, 2), 92.6], r=0.4, line_mm=0.25, color='#8d8f96', c='photo', src=RTOP)
    ptext(f'{s}.ts_shift', 112.54 + dx, 90.75, 'CUE / LOOP CALL', 1.7)
ptext('rear_left.zone_0db', 66.5, 28.6, '0 dB', 1.5)
for dx, s in ((0.0, 'deck_left'), (RD, 'deck_right')):
    pp(id=f'{s}.quantize_shift_box', kind='printed_fill', rect=[round(49.3 + dx, 2), 108.3, round(64.0 + dx, 2), 111.5], color='#d6d7db', r=0.3, c='drw', src=DRW)
    ptext(f'{s}.quantize_shift', 56.65 + dx, 109.9, 'WAKE UP', 1.5, w=10.5, color='#141416', c='drw', src=DRW)
for ch, x in CHX.items():
    ptext(f'mixer.ch_number_{ch}', x, 274.0, str(ch), 3.0)
ptext('mixer.scfx_title', 470.1, 218.5, 'SOUND COLOR FX', 2.3)
for ch, x in METX.items():
    pp(id=f'mixer.meter_strip_{ch}', kind='printed_fill', rect=[round(x - 2.0, 2), 134.0, round(x + 2.0, 2), 210.22], color='#09090a', r=0.5, c='drw', src=DRW)
for x in (554.34, 570.34):
    pp(id=f'mixer.master_strip_{int(x)}', kind='printed_fill', rect=[round(x - 2.0, 2), 134.18, round(x + 2.0, 2), 210.4], color='#09090a', r=0.5, c='drw', src=DRW)
ptext('mixer.mic_off', 356.6, 196.3, 'OFF', 1.6); ptext('mixer.mic_on', 362.4, 196.3, 'ON', 1.6); ptext('mixer.mic_talk', 370.0, 196.3, 'TALKOVER', 1.6, w=12)
ptext('mixer.cf_a', 423.96, 373.37, 'A', 3.0, c='drw', src=DRW); ptext('mixer.cf_b', 501.97, 373.37, 'B', 3.0, c='drw', src=DRW)
for i, t in enumerate(['9', '6', '3', '0', '-3', '-6', '-9', '-12', '-15', '-18', '-24']):
    ptext(f'mixer.master_scale_{i}', 562.34, 140.0 + 6.48 * i, t, 1.6, w=5.0)
pp(id='mixer.clip_box', kind='printed_fill', rect=[558.9, 132.6, 565.8, 135.6], color='#c8302a', r=0.4, c='photo', src=RTOP)
ptext('mixer.clip_text', 562.34, 134.1, 'CLIP', 1.5, w=6.0, color='#ffffff')
pp(id='mixer.auto_box', kind='printed_frame', rect=[558.0, 269.9, 566.7, 273.3], r=0.4, line_mm=0.25, color='#8d8f96', c='photo', src=RTOP)
ptext('mixer.auto_text', 562.34, 271.6, 'AUTO', 1.5)
for ch, x in CHX.items():
    for k in range(11):
        pp(id=f'mixer.fader_dot_{ch}_{k}', kind='printed_fill', rect=[round(x + 19.0, 2), round(288.5 + 4.6 * k - 0.3, 2), round(x + 19.6, 2), round(288.5 + 4.6 * k + 0.3, 2)],
           color='#bfc0c6', r=0.3, c='drw', src=DRW) if ch != 4 else None
for x in (440.84, 484.84):
    pp(id=f'mixer.cf_mark_{int(x)}', kind='printed_fill', rect=[x - 0.28, 366.83, x + 0.28, 379.93], color='#d8d9dd', c='drw', src=DRW)
# brand and model marks: blank on purpose
pp(id='mixer.model_mark', kind='brand_mark', rect=[440.0, 395.5, 486.0, 401.5], note='model name print: left blank', c='photo', src=RTOP)
pp(id='screen.maker_mark', kind='brand_mark', rect=[445.0, -62.5, 481.0, -57.5], note='maker logo on the screen bezel: left blank', c='photo', src=RTOP)
pp(id='rear_right.software_mark_1', kind='brand_mark', rect=[848.0, 55.5, 888.0, 60.5], note='software partner logo: left blank', c='drw', src=DRW)
pp(id='rear_right.software_mark_2', kind='brand_mark', rect=[857.5, 64.1, 876.7, 68.7], note='software partner logo: left blank', c='drw', src=DRW)
PP = [p for p in PP if p]

# ------------------------------------------------------------------ front and rear faces
def fz(x):  # front face plan y at x (V-shaped front: decks angled 4.2 deg in plan)
    if x <= 339.64: return 397.48 + (x - 0.74) * (422.42 - 397.48) / (339.64 - 0.74)
    if x >= 586.04: return 397.48 + (924.94 - x) * (422.42 - 397.48) / (924.94 - 586.04)
    return 422.46
FC = []
def fctl(**c):
    c.setdefault('surface', 'front'); c.setdefault('src', DRW); c.setdefault('conf', {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.5, 'size': 0.5}})
    c['face_y'] = round(fz(c['x']), 2); FC.append(c); return c
fctl(id='front.mic2', name='MIC 2 input (XLR / 1/4 in TRS combo)', type='socket', x=105.57, z=46.69, dia=23.4, flange_dia=24.8, style='combo_black', label='MIC 2',
     sublabel='BALANCED', manual_ref='front 1 (page 29)')
fctl(id='front.mic2_switch', name='MIC 2 OFF / ON / TALKOVER switch', type='switch', x=165.7, z=47.0, w=16.5, hgt=9.0, d=9.0, protrude=4.0, style='slide_3pos',
     shape='slide', orientation='horizontal', positions=['OFF', 'ON', 'TALKOVER'], position=0, manual_ref='front 2 / MIC 4 (page 98)',
     conf={'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.8, 'size': 0.8}})
fctl(id='front.mic2_indicator', name='MIC 2 indicator', type='button', x=186.7, z=53.5, dia=2.0, protrude=0.3, style='indicator', light=RED, manual_ref='MIC 3 (page 98)',
     conf={'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 1.0, 'size': 0.5}})
for nm, x in (('LEVEL', 199.9), ('LOW', 225.8), ('MID', 251.6), ('HI', 277.4)):
    fctl(id=f'front.mic2_{nm.lower()}', name=f'MIC 2 {nm} knob', type='knob', x=x, z=47.9, dia=13.5, protrude=14.0, style='knob_pointer', label=nm,
         manual_ref='MIC 1-2 (page 98)', function=('MIC 2 level' if nm == 'LEVEL' else f'MIC 2 {nm} EQ, -12 to +12 dB'),
         conf={'pos': 'drw', 'size': 'drw', 'h': 'est', 'tol_mm': {'pos': 0.6, 'size': 0.5, 'h': 2.0}})
fctl(id='front.phones_quarter', name='PHONES 1/4 in stereo jack', type='socket', x=372.26, z=45.69, dia=11.2, style='jack_6_35', label='PHONES', manual_ref='front 3 (page 29)')
fctl(id='front.phones_mini', name='PHONES 3.5 mm stereo mini jack', type='socket', x=397.26, z=45.69, dia=7.3, style='jack_3_5', manual_ref='front 3 (page 29)')
FP = [{'id': 'front.band', 'kind': 'printed_band', 'rect_xz': [0.74, 34.8, 924.94, 54.8], 'color': '#7a5a44', 'grooves_pitch_mm': 2.0,
       'note': 'bronze grooved band along the whole V-shaped front face (photo colour)', 'c': 'drw', 'src': DRW}]

RC = []
def rctl(**c):
    c.setdefault('surface', 'rear'); c.setdefault('src', DRW); c.setdefault('conf', {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.6, 'size': 0.6}})
    c['x_rear_view'] = round(925.7 - c['x'], 2); RC.append(c); return c
rctl(id='rear.ac_in', name='AC IN (IEC 3-pin inlet)', type='socket', x=147.84, z=35.0, w=20.5, hgt=12.5, flange_w=48.6, style='iec', label='AC IN', manual_ref='rear 13 (page 30)')
rctl(id='rear.power', name='Power switch (rocker)', type='button', x=207.84, z=35.0, w=23.0, hgt=27.2, d=27.2, protrude=3.0, style='rocker_rubber', label='power icon', manual_ref='rear 12 (page 30)')
rctl(id='rear.mic1', name='MIC 1 input (XLR / 1/4 in TRS combo)', type='socket', x=310.84, z=35.70, dia=23.4, flange_dia=26.2, style='combo_black', label='MIC 1', manual_ref='rear 11 (page 30)')
for ch, x in ((3, 364.84), (4, 388.84)):
    rctl(id=f'rear.line_phono_{ch}_l', name=f'LINE/PHONO CH{ch} L (RCA)', type='socket', x=x, z=41.2, dia=11.0, style='rca_white', label=f'CH{ch}', manual_ref='rear 10 (page 30)')
    rctl(id=f'rear.line_phono_{ch}_r', name=f'LINE/PHONO CH{ch} R (RCA)', type='socket', x=x, z=27.2, dia=11.0, style='rca_red', manual_ref='rear 10 (page 30)')
rctl(id='rear.signal_gnd', name='SIGNAL GND terminal', type='socket', x=418.84, z=43.2, dia=14.0, protrude=6.0, style='ground', label='SIGNAL GND', manual_ref='rear 9 (page 30)')
rctl(id='rear.booth_l', name='BOOTH L (1/4 in TRS, balanced)', type='socket', x=448.84, z=27.2, dia=13.6, style='jack_6_35_black', label='BOOTH', manual_ref='rear 8 (page 30)')
rctl(id='rear.booth_r', name='BOOTH R (1/4 in TRS, balanced)', type='socket', x=467.84, z=27.2, dia=13.6, style='jack_6_35_black', manual_ref='rear 8 (page 30)')
rctl(id='rear.zone_l', name='ZONE L (XLR, balanced)', type='socket', x=495.84, z=33.2, dia=22.0, style='xlr_male', label='ZONE', manual_ref='rear 7 (page 30)')
rctl(id='rear.zone_r', name='ZONE R (XLR, balanced)', type='socket', x=521.84, z=33.2, dia=22.0, style='xlr_male', manual_ref='rear 7 (page 30)')
rctl(id='rear.master1_l', name='MASTER 1 L (XLR, balanced)', type='socket', x=551.84, z=33.2, dia=22.0, style='xlr_male', label='MASTER 1', manual_ref='rear 6 (page 30)')
rctl(id='rear.master1_r', name='MASTER 1 R (XLR, balanced)', type='socket', x=577.84, z=33.2, dia=22.0, style='xlr_male', manual_ref='rear 6 (page 30)')
rctl(id='rear.master2_l', name='MASTER 2 L (RCA)', type='socket', x=605.84, z=41.2, dia=11.0, style='rca_white', label='MASTER 2', manual_ref='rear 5 (page 29)')
rctl(id='rear.master2_r', name='MASTER 2 R (RCA)', type='socket', x=605.84, z=27.2, dia=11.0, style='rca_red', manual_ref='rear 5 (page 29)')
rctl(id='rear.kensington', name='Kensington security slot', type='socket', x=692.4, z=27.6, w=3.3, hgt=7.3, style='kensington', manual_ref='rear 4 (page 29)',
     conf={'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 1.0, 'size': 0.8}})
rctl(id='rear.link', name='LINK terminal (RJ45, 1000BASE-T)', type='socket', x=725.0, z=31.3, w=18.6, hgt=13.3, style='rj45', label='LINK', manual_ref='rear 3 (page 29)',
     conf={'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 1.0, 'size': 0.8}})
rctl(id='rear.usb_c', name='USB port (USB-C, PC/Mac)', type='socket', x=770.04, z=33.9, style='usb_c', opening={'w': 8.9, 'hgt': 3.3}, label='USB', manual_ref='rear 2 (page 29)',
     conf={'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.6, 'size': 0.6}})
rctl(id='rear.usb3', name='USB 3 port (USB-A, storage)', type='socket', x=822.8, z=33.8, style='usb_a', opening={'w': 12.5, 'hgt': 5.1}, label='USB 3', manual_ref='rear 1 (page 29)',
     conf={'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 1.0, 'size': 0.8}})
RP = [{'id': 'rear.io_plate', 'kind': 'recess', 'rect_xz': [65.1, 6.25, 860.6, 66.62], 'color': '#121214', 'r': 3.0,
       'note': 'connector plate with chamfered lower corners, flush with the rear face as far as the side view shows', 'c': 'drw', 'src': DRW},
      {'id': 'rear.screws', 'kind': 'screws', 'dia_mm': 8.2,
       'points_xz': [[x, 62.4] for x in (116.34, 232.24, 300.34, 365.34, 430.04, 495.34, 560.34, 625.34, 707.84, 787.44)] + [[x, 90.93] for x in (135.24, 235.24, 690.44, 790.44)],
       'c': 'drw', 'src': DRW}]

# ------------------------------------------------------------------ assemble
now = datetime.date.today().isoformat()
D = {}
D['schema_version'] = '1.1'
D['id'] = 'opus-quad'
D['generated'] = now
D['identity'] = {
    'brand': 'Pioneer DJ (now sold as AlphaTheta)', 'model': 'OPUS-QUAD', 'maker': 'AlphaTheta Corporation (Pioneer DJ brand), Japan',
    'category': 'all-in-one DJ system (4 decks, 4-channel mixer)', 'decks': 4, 'mixer_channels': 4,
    'year_released': {'v': 2023, 'c': 'pub', 'src': P + 'pioneerdj_news_2023_opus-quad-professional-all-in-one-dj-system.txt'},
    'item_no': None, 'library_id': 'pioneer-dj-opus-quad',
    'naming': 'Show as "in the style of a 4-channel all-in-one DJ system"; never as the maker\'s or as affiliated.',
    'look_note': 'The task called it a white-accented premium finish; every saved source shows a matte black body with copper (rose-gold) knobs, '
                 'orange and white lit accents and bronze grooved end panels and front band. The model follows the sources.',
    'variants': [{'note': 'No variant models were listed for this task and none were found. Regional manuals (DRI1795 / DRI1802 / DRI1803) show the same panel.',
                  'c': 'pub', 'src': MANF}],
}
D['coordinate_system'] = {
    'units': 'mm',
    'top': 'origin at the rear-left corner of the main body box seen from above (the 865.4 mm rear edge starts at x 30, the body widens to 925.7 at the front); '
           'x right, y toward the DJ, measured in plan (projected onto the desk). The screen housing stands out behind the rear edge, so its controls have negative y.',
    'top_plane': 'the deck, mixer and rear-strip tops are one plane falling 5.0 deg toward the DJ: z = 109.42 - 0.08749 y above the desk (side view). '
                 'Heights h are above that plane, perpendicular to it.',
    'housing': 'the screen housing top is a 14.0 deg plane, z = 141.62 - 0.2494 (y + 65.25); parts on it carry base_z (seat height above the deck plane, '
               'perpendicular to it) and housing_tilt_deg 9.0 (relative to the deck plane).',
    'front': 'x as on top, z up from the desk; face_y gives the plan y of the face at that x (the deck fronts are angled about 4.2 deg in plan, the mixer front is straight)',
    'rear': 'x in the unit frame; x_rear_view from the viewer\'s left when looking at the back; z up from the desk',
    'left_panel': 'y as on top, z up from the desk', 'right_panel': 'y as on top, z up from the desk',
    'note': 'Right deck and right rear strip = left ones moved 555.2 mm right (not mirrored).',
}
D['confidence_tags'] = {
    'pub': 'stated by the maker',
    '3p': 'stated by a third party (in the saved page text)',
    'drw': 'measured on the maker\'s vector dimension sheet (1:1, 2.834646 pt per mm: 925.7 mm dimension line = 2623.97 pt; top, front, rear and right side views)',
    'photo': 'measured on the maker\'s orthographic top render (3300 x 1931, 3.2398 px per mm) or a photo',
    'est': 'estimate', 'mem': 'model memory, not checked'}

D['body'] = {
    'published': {
        'width_mm': {'v': 925.7, 'c': 'pub', 'src': man(137)}, 'height_mm': {'v': 142.0, 'c': 'pub', 'src': man(137)},
        'depth_mm': {'v': 499.7, 'c': 'pub', 'src': man(137)}, 'weight_kg': {'v': 13.2, 'c': 'pub', 'src': man(137)},
        'conflicts': [
            'Weight: 13.2 kg (maker, manual p.137 and product page) vs 14 kg (Producer Hive) vs "near 20kg" (Digital DJ Tips launch article). 29.1 lb (Home DJ Studio) = 13.2 kg.',
            'Product page: the 13 kg / 878 x 466.1 x 118.4 mm column belongs to the XDJ-XZ in the comparison table, not to this unit.',
            'Jog: 206 mm (8.1 inch, maker) vs "8 inch" (bonedo, rounded).',
            'Price: $2,599 now (maker product page) vs $3,199 / GBP 2,899 / EUR 3,299 at launch (news and reviews).',
            'Box size 101 x 59 x 27 cm (bonedo) is the carton, not the unit.'],
    },
    'measured': {
        'width_mm': {'v': 925.68, 'c': 'drw', 'src': DRW, 'note': 'dimension line 925.7; front corners'},
        'rear_width_mm': {'v': 865.4, 'c': 'drw', 'src': DRW, 'note': 'the sides splay 4.33 deg in plan, so the body is 865.4 wide at the rear and 925.7 at the front'},
        'body_depth_mm': {'v': 422.4, 'c': 'drw', 'src': DRW, 'note': 'rear edge to the mixer front (plan)'},
        'overall_depth_mm': {'v': 498.0, 'c': 'drw', 'src': DRW, 'note': 'housing rear foot (y -75.5) to the mixer front; published 499.7 (side dimension 499.65 incl. rubber)'},
        'housing_width_mm': {'v': 344.0, 'c': 'drw', 'src': DRW, 'note': 'x 290.84..634.84'},
        'height_mm': {'v': 141.98, 'c': 'drw', 'src': DRW},
        'top_face_above_desk_mm': {'v': 109.42, 'c': 'drw', 'src': DRW, 'note': 'at the rear edge; 72.6 at the mixer front crease (y 410.6) ... 73.5 measured'},
        'top_tilt_deg': {'v': 5.0, 'c': 'drw', 'src': DRW, 'note': 'side view lines (2.6, 109.19)-(95, 101.11) and (95.39, 101.08)-(385.72, 75.68); circles foreshortened by cos 5 deg'},
        'housing_tilt_deg': {'v': 14.0, 'c': 'drw', 'src': DRW},
        'front_crease_y': {'left': [[1.54, 385.67], [338.94, 410.5]], 'mixer': 410.59, 'right': [[586.74, 410.54], [924.15, 385.72]], 'c': 'drw', 'src': DRW,
                           'note': 'top plane ends here; a rounded nose about 12 mm deep in plan falls to the front face (z 73.5 -> 61.5)'},
        'front_face_mm': {'top_z': 61.5, 'band_z': [34.8, 54.8], 'lower_edge_z': 31.2, 'body_bottom_z': 16.26, 'c': 'drw', 'src': DRW,
                          'note': 'front view; below z 31 the face slopes back to the body bottom'},
        'cheeks_mm': {'top_rear_z': 108.9, 'bottom_rear_z': 28.87, 'bottom_front_z': 12.79, 'front_y': 389.9, 'rib_pitch_mm': 3.9, 'c': 'drw', 'src': DRW,
                      'note': 'grooved end panels following the 4.33 deg splayed sides; ribs parallel to the top plane'},
        'base_tray_mm': {'x0': 45.3, 'x1': 880.4, 'y0': 2.15, 'y1': 353.6, 'z0': 2.72, 'z1': 14.52, 'c': 'drw', 'src': DRW},
        'housing_mm': {'x0': 290.84, 'x1': 634.84, 'rear_top_y': -67.31, 'rear_foot_y': -75.53, 'rear_foot_z': 108.62, 'top_z': 141.62,
                       'rear_curve': [[0.0, 67.0], [-1.69, 71.9], [-3.92, 75.22], [-6.02, 77.72], [-8.96, 80.62], [-12.03, 83.14], [-14.75, 85.1], [-19.34, 87.96],
                                      [-24.14, 90.55], [-32.35, 94.32], [-41.9, 98.05], [-75.53, 108.62]],
                       'c': 'drw', 'src': DRW, 'note': 'rear face: a fillet curve from the body rear (z 67) to y -41.9, then a straight slope to the foot of the slanted top back edge (side view polylines)'},
        'rear_strip_y1': {'v': 95.15, 'c': 'drw', 'src': DRW, 'note': 'joint between the rear strip and the deck plate'},
    },
    'silhouette_top': {
        'shape': 'trapezoid widening toward the DJ, V-shaped front (deck fronts angled 4.2 deg), screen housing behind the middle',
        'corner_radius_mm': {'v': 2.5, 'c': 'drw', 'src': DRW},
        'outline_mm': [[32.45, 0.0], [290.34, 0.0], [290.84, -75.53], [634.84, -75.53], [635.34, 0.0], [893.23, 0.0], [895.72, 2.34], [924.68, 384.52],
                       [924.94, 397.48], [586.04, 422.42], [340.64, 422.46], [339.64, 422.42], [0.74, 397.48], [1.0, 384.52], [29.97, 2.34]],
        'top_face_outline_mm': [[32.45, 0.0], [893.23, 0.0], [895.72, 2.34], [924.15, 385.72], [586.74, 410.54], [341.34, 410.59], [338.94, 410.5], [1.54, 385.67], [29.97, 2.34]],
    },
    'modules': [
        {'id': 'rear_left', 'rect': [0, 0, 290.34, 95.15], 'color': '#2b2b2d', 'note': 'rear strip: ZONE / BOOTH and the left deck display'},
        {'id': 'rear_right', 'rect': [635.34, 0, 925.7, 95.15], 'color': '#2b2b2d'},
        {'id': 'deck_left', 'rect': [0, 95.15, 339.64, 422.4], 'color': '#1a1a1c', 'note': 'matte charcoal deck plate (maker top render median #232323; set darker because the viewer lighting lifts flat tops about 1.6x)'},
        {'id': 'mixer', 'rect': [340.64, 100.68, 585.04, 422.4], 'color': '#1d1d20', 'note': 'mixer plate, a touch lighter (photos)'},
        {'id': 'deck_right', 'rect': [586.04, 95.15, 925.7, 422.4], 'color': '#1a1a1c'},
        {'id': 'screen', 'rect': [290.84, -75.53, 634.84, 100.43], 'note': 'screen housing, 14 deg top; drawn by model/extra.js'}],
    'seams': [
        {'x': 340.14, 'y0': 100.78, 'y1': 410.7, 'width_mm': 1.0, 'c': 'drw', 'src': DRW, 'note': 'deck / mixer joint (double line 339.64 / 340.64)'},
        {'x': 585.54, 'y0': 100.78, 'y1': 410.7, 'width_mm': 1.0, 'c': 'drw', 'src': DRW},
        {'y': 95.15, 'x0': 23.5, 'x1': 289.8, 'width_mm': 0.6, 'c': 'drw', 'src': DRW, 'note': 'rear strip / deck plate joint'},
        {'y': 95.15, 'x0': 635.9, 'x1': 902.2, 'width_mm': 0.6, 'c': 'drw', 'src': DRW},
        {'y': 100.5, 'x0': 290.34, 'x1': 635.34, 'width_mm': 0.6, 'c': 'drw', 'src': DRW, 'note': 'screen housing front / mixer plate'}],
    'end_caps': {'print': 'bronze grooved end panels (cheeks), ribs parallel to the top plane', 'color': '#6f5240'},
    'front_fascia': {'print': 'V-shaped front: rounded nose, a bronze grooved band (z 34.8..54.8), the MIC 2 section on the left deck front and PHONES on the mixer front',
                     'controls': [c['id'] for c in FC]},
    'feet': {'count': 6, 'shape': 'rubber pads 40 x 17 mm', 'size_mm': {'v': [40.0, 17.0], 'c': 'drw', 'src': DRW}, 'height_mm': {'v': 2.72, 'c': 'drw', 'src': DRW},
             'centres_mm': [{'x': 93.21, 'y': 28.55}, {'x': 832.47, 'y': 28.55}, {'x': 93.21, 'y': 175.1}, {'x': 832.47, 'y': 175.1},
                            {'x': 93.21, 'y': 321.8}, {'x': 832.47, 'y': 321.8}],
             'conf': {'pos': 'drw', 'tol_mm': {'pos': 1.0}, 'note': 'x from the front view (739.2 mm apart), y from the side view (146.5 + 146.5 mm spacing). '
                      'A 37 mm wide part at x 444.3..481.3 in the front view may be a centre foot; its y is not visible, so it is not drawn.'},
             'src': DRW},
    'underside': {'source': None, 'note': 'no underside photo or drawing found; only the base tray outline seen in the front and side views'},
    'top_plate_finish': 'matte charcoal deck and mixer plates (fine texture); black glass over the deck displays; grey matte screen housing',
    'engine': {
        'body_color': '#19191b', 'face_color': '#19191b', 'top_color': '#1a1a1c', 'legend_color': '#e4e5e8', 'legend_dim_color': '#a3a4a9',
        'top_tilt': {'rear_z': REAR_Z, 'front_z': round(REAR_Z - 422.4 * math.sin(TH), 3), 'note': 'front_z set so asin((rear-front)/D) is exactly 5 deg; extra.js scales the panel by 1/cos 5 deg along y so plan y is kept'},
        'skip_face_prints': True, 'top_roughness': 0.78, 'top_metalness': 0.0, 'body_roughness': 0.6, 'body_metalness': 0.05,
        'note': 'model/extra.js replaces the engine body with the splayed trapezoid, the rounded V nose, the bronze cheeks and front band, the base tray, '
                'the screen housing and the angled front face; it also tilts the housing parts and draws copper knobs, the jog cone and lit rings'},
}
D['materials'] = [
    {'part': 'deck plates and rear strips', 'material': {'v': 'matte textured plate', 'c': 'photo', 'src': RTOP}, 'finish': 'matte charcoal', 'color': '#1a1a1c', 'color_src': RTOP},
    {'part': 'mixer plate', 'material': {'v': 'matte plate', 'c': 'photo', 'src': REAL3}, 'finish': 'matte dark grey', 'color': '#1d1d20', 'color_src': REAL3},
    {'part': 'body sides, nose and base', 'material': {'v': 'black plastic housing', 'c': 'photo', 'src': REAL4}, 'finish': 'satin black', 'color': '#19191b', 'color_src': REAL4},
    {'part': 'end panels and front band', 'material': {'v': 'grooved bronze-tone trim (wood-look ribbing)', 'c': 'photo', 'src': REAL4}, 'finish': 'satin bronze', 'color': '#6f5240', 'color_src': REAL4},
    {'part': 'screen housing', 'material': {'v': 'grey plastic', 'c': 'photo', 'src': REAL3}, 'finish': 'matte grey', 'color': '#151618', 'color_src': REAL3},
    {'part': 'BEAT LOOP knobs, selector, COLOR rings', 'material': {'v': 'copper / rose-gold metal-look', 'c': 'photo', 'src': RTOP}, 'finish': 'brushed copper', 'color': COPPER, 'color_src': RTOP},
    {'part': 'knobs', 'material': {'v': 'black plastic, ribbed, white pointer', 'c': 'photo', 'src': RTOP}, 'finish': 'black', 'color': '#18191b'},
    {'part': 'keys', 'material': {'v': 'black caps in a grey or lit frame', 'c': 'photo', 'src': RTOP}, 'finish': 'black', 'color': '#141416'},
    {'part': 'hot cue keys', 'material': {'v': 'dark grey rubber with a lit bar', 'c': 'photo', 'src': RTOP}, 'finish': 'dark grey', 'color': '#2b2c30'},
    {'part': 'jog', 'material': {'v': 'black touch top, swirl-grooved black cone, orange LED ring in the recess', 'c': 'photo', 'src': RTOP}, 'finish': 'satin black', 'color': '#151517'},
    {'part': 'feet', 'material': {'v': 'rubber pads', 'c': 'est', 'src': None}, 'finish': 'black', 'color': '#0e0e0f'},
]
D['specs'] = {
    'release': {'v': '2023 (announced)', 'c': 'pub', 'src': P + 'pioneerdj_news_2023_opus-quad-professional-all-in-one-dj-system.txt'},
    'price_usd': {'v': 2599, 'c': 'pub', 'src': P + 'pioneerdj_product_opus-quad.txt', 'note': 'launch price $3,199 in the news and reviews'},
    'category': 'four-deck all-in-one DJ system (standalone player + 4-channel mixer)', 'decks': 4, 'channels': 4,
    'software': [{'v': 'standalone (USB / cloud)', 'c': 'pub', 'src': P + 'pioneerdj_product_opus-quad.txt'},
                 {'v': 'rekordbox (Mac / Windows, iOS / Android)', 'c': 'pub', 'src': P + 'pioneerdj_product_opus-quad.txt'},
                 {'v': 'Serato DJ Pro', 'c': 'pub', 'src': P + 'pioneerdj_news_2023_opus-quad-officially-supports-serato-dj-pro.txt'}],
    'screen': {'size': {'v': '10.1 inch touch screen', 'c': 'pub', 'src': P + 'pioneerdj_product_opus-quad.txt'}},
    'jog': {'diameter_mm': {'v': 206, 'c': 'pub', 'src': P + 'pioneerdj_product_opus-quad.txt', 'note': '8.1 inch; drawing: 206 base, 219.7 recess, about 191 cone, 172 top'},
            'display': {'v': 'round jog display in the centre (playback point, touch, cue points)', 'c': 'pub', 'src': man(39)}},
    'power': {'v': 'AC 110-240 V, 50/60 Hz; 60 W; 0.3 W standby', 'c': 'pub', 'src': man(137)},
    'operating': {'v': '+5 to +35 C, 5-85 % RH (no condensation)', 'c': 'pub', 'src': man(137)},
    'audio': {'sampling_rate_khz': {'v': 44.1, 'c': 'pub', 'src': man(137)},
              'converter_bits': {'v': 'MASTER D/A 32 bit; others 24 bit', 'c': 'pub', 'src': man(137)},
              'frequency_response': {'v': '20 Hz - 20 kHz', 'c': 'pub', 'src': man(137)},
              'sn_db': {'USB': 114, 'LINE': 96, 'PHONO': 85, 'MIC': 79, 'c': 'pub', 'src': man(137)},
              'thd_pct': {'USB': 0.003, 'LINE': 0.005, 'c': 'pub', 'src': man(137)},
              'input': {'LINE': '-12 dBu / 47 k\u03a9', 'PHONO': '-52 dBu / 47 k\u03a9', 'MIC': '-57 dBu / 3 k\u03a9', 'c': 'pub', 'src': man(137)},
              'output': {'MASTER 1': '+6 dBu / 10 k\u03a9 (360 \u03a9 out)', 'MASTER 2': '+2 dBu / 10 k\u03a9 (700 \u03a9)', 'ZONE': '+6 dBu (360 \u03a9)',
                         'BOOTH': '+6 dBu (700 \u03a9)', 'PHONES': '+8 dBu / 32 \u03a9 (1 \u03a9)', 'c': 'pub', 'src': man(137)},
              'rated_max_output': {'MASTER 1': '+25 dBu', 'MASTER 2': '+21 dBu', 'c': 'pub', 'src': man(138)},
              'crosstalk_db': {'LINE': 84, 'c': 'pub', 'src': man(138)},
              'channel_eq': {'v': 'HI / MID / LOW -26 to +6 dB (20 kHz / 1 kHz / 20 Hz)', 'c': 'pub', 'src': man(138)},
              'mic_eq': {'v': 'HI / MID / LOW +/-12 dB (10 kHz / 2.5 kHz / 100 Hz)', 'c': 'pub', 'src': man(138)}},
    'network': {'wifi': {'v': 'IEEE 802.11a/b/g/n/ac, 2.4 / 5 GHz', 'c': 'pub', 'src': man(139)},
                'bluetooth': {'v': 'Bluetooth 4.2, about 20 m, SBC / AAC', 'c': 'pub', 'src': man(139)},
                'link': {'v': 'LINK LAN 1000BASE-T', 'c': 'pub', 'src': man(138)}},
    'fx': {'beat_fx': {'v': 'Beat FX section (FX SELECT, TAP, BEAT, TIME, LEVEL/DEPTH, ON/OFF)', 'c': 'pub', 'src': man(108)},
           'sound_color_fx': {'v': 6, 'c': 'pub', 'src': man(103), 'note': 'SPACE, DUB ECHO, CRUSH, SWEEP, NOISE, FILTER'},
           'smooth_echo': {'v': 'SMOOTH ECHO knob and ON button', 'c': 'pub', 'src': man(117)}},
    'reviews_3p': [{'v': '14 kg', 'c': '3p', 'src': P + 'review_producerhive.txt'}, {'v': 'near 20kg', 'c': '3p', 'src': P + 'review_ddjt-launch.txt'},
                   {'v': 'five degree "wedge" shape', 'c': '3p', 'src': P + 'review_ddjt-launch.txt'}],
}
D['io'] = [{'panel': c['surface'], 'id': c['id'], 'type': c.get('style') or c['type'], 'role': c['name'], 'count': 1} for c in RC + FC if c['type'] in ('socket', 'switch')] + \
          [{'panel': 'top', 'id': c['id'], 'type': c['style'], 'role': c['name'], 'count': 1} for c in C if c['type'] == 'socket']
D['top_panel'] = {'size_mm': [925.7, 422.4], 'print_source': 'legends, frames and lines are our own text and shapes placed from the drawing and the maker render; brand marks left blank',
                  'controls': C, 'panels_and_prints': PP,
                  'wells': [{'id': c['id'] + '_well', 'rect': c['well']['rect'], 'r': c['well']['r'], 'c': 'drw', 'src': DRW} for c in C if c.get('well')]}
D['left_panel'] = {'size_mm': [422.4, 109.42], 'controls': [], 'prints': [{'id': 'left.cheek', 'kind': 'ribbed_panel', 'color': '#6f5240', 'c': 'drw', 'src': DRW,
                   'note': 'bronze grooved end panel; ribs parallel to the top plane'}], 'note': 'no I/O on the ends'}
D['right_panel'] = {'size_mm': [422.4, 109.42], 'controls': [], 'prints': [{'id': 'right.cheek', 'kind': 'ribbed_panel', 'color': '#6f5240', 'c': 'drw', 'src': DRW}], 'note': 'no I/O on the ends'}
D['front_panel'] = {'size_mm': [925.7, 61.5], 'controls': FC, 'prints': FP,
                    'note': 'V-shaped front face; the MIC 2 section sits on the left deck front (angled 4.2 deg in plan), PHONES on the mixer front.'}
D['rear_panel'] = {'size_mm': [925.7, 109.42], 'controls': RC, 'prints': RP,
                   'note': 'All rear connectors on one plate (x 65.1..860.6, z 6.3..66.6); the screen housing rear rises behind the middle.'}

# internals from the saved spare-part pages
D['internals'] = {
    'known': ['Spare parts listed by Bop DJ (saved pages): FADB PCB DWX4730 (fader section), MXRB PCB DWX4741 (mixer section), HPJK assy DWX4744 (headphone jacks), '
              'vinyl jog plate DAH3395, jog encoder plate DEC3700, ribbon cable DDD1951 (shared with XDJ-XZ), channel fader lever DNH3504 and slider DNK7071 (shared with OMNIS-DUO), '
              'channel fader cushions DEC3640 (shared with DJM-V10 / DJM-A9).'],
    'source': [P + f for f in ('bopdj_fadb-dwx4730.txt', 'bopdj_mxrb-dwx4741.txt', 'bopdj_hpjk-dwx4744.txt', 'bopdj_jogplate-dah3395.txt', 'bopdj_encoderplate-dec3700.txt',
                               'bopdj_ribbon-ddd1951.txt', 'bopdj_faderlever-dnh3504.txt', 'bopdj_faderslider-dnk7071.txt', 'bopdj_cushions-dec3640.txt')],
    'photos': ['raw/internals/' + f for f in sorted(os.listdir('raw/internals'))],
    'note': 'no teardown, no service manual; part names only'}
D['models_3d'] = {'exact': None,
                  'nearest': [{'name': 'Pioneer DJ Opus Quad (Sketchfab, ThirtyFangs)', 'note': 'about 7,062 faces', 'use': 'reference only; never imported, converted or traced'},
                              {'name': 'Pioneer Opus Quad (Sketchfab, DanielGonzalez09)', 'licence': 'CC BY', 'note': 'about 167k faces', 'use': 'reference only; never imported, converted or traced'}],
                  'searched': 'see raw/NOT-FOUND.md', 'technique_refs': 'see /mnt/project-files/gear-builder/refs3d/TECHNIQUES.md'}

src = json.load(open('raw/sources.json'))
D['reference_files'] = []
D['reference_links'] = []
for s in src:
    if s.get('file'):
        e = dict(s); e['file'] = 'raw/' + s['file']; e.pop('bytes', None); D['reference_files'].append(e)
    else:
        D['reference_links'].append({k: s.get(k) for k in ('url', 'page_url', 'kind', 'owner', 'notes')})
D['gaps'] = [
    'No underside photo or drawing: feet are placed from the front and side views (6 pads); a possible centre foot is not drawn.',
    'No straight end-on photo; the cheek rib count and colour come from the side view and the review photos.',
    'Control heights: knobs, faders, the jog and BEAT LOOP from the front and side views or from the cos 5 deg offset in the top view; keys, pads, buttons and the selector are estimates.',
    'Housing rear curve: six points read from the side view; between them the curve is smoothed.',
    'Lit colours are as shown in the maker render and the review photos; hot cue and pad colours are set by software.',
    'Channel fader travel is not published (the drawing gives about 45 mm of cap travel in a 51 mm slot); the tempo slider travel is not published.',
    'The screens show our own generic drawing, not the maker UI; the deck displays and jog displays likewise.',
    'Printed legends are our own text placed from the drawing and render; small scale numbers round the knobs are simplified.',
    'No teardown and no service manual; internals are spare-part numbers only.',
    'FCC ID not identified (grantee 2AM73 only).']

out = 'dossier.json'
json.dump(D, open(out, 'w'), indent=1, ensure_ascii=False)
print('wrote', out, 'top', len(C), 'prints', len(PP), 'front', len(FC), 'rear', len(RC))
