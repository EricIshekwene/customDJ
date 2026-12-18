"""Build dossier.json for the 4-channel controller from the measurements taken on the maker's vector drawing.

usage: python3 -I tools/build_dossier.py <out dossier.json>

All top-panel numbers below were read off the firmware-update PDF page 1 vector drawing (every path replayed with
PyMuPDF, tools/fw_vector_render.py, then scaled so the outer width equals the published 657 mm: 1.87623 mm per pt,
tools/common.py). The left deck and the left half of the mixer were measured; the right half is the mirror image
x' = 657 - x (checked on the right-hand label bars, knobs and screws: within 0.2 mm). Where the right deck keeps the
left deck's order instead of mirroring it (FX unit, mic keys, SLIP/TIME, loop keys, PARAM keys), the functions are
re-assigned (checked on the drawing and on bonedo_05). Heights come from the manual's raster front elevation.
"""
import json, sys, math, copy, datetime

W = 657.0
D = 374.33
MX = lambda x: round(W - x, 2)

DRW = 'raw/manuals/reloop_mixon8pro_firmware_update_instructions.pdf#page=1'
RAST = 'raw/manuals/thomann_567246_244789_reloop_im.pdf#page=3'
MAN = 'raw/manuals/244789_Reloop_IM_user-manual.pdf'
PAGE = 'raw/pages/www_reloop_com_reloop-mixon-8-pro.txt'
BON = 'raw/pages/bonedo_review.txt'
SER = 'raw/photos-official/serato_gallery_top-down-flat-xl.jpg'
B05 = 'raw/photos-other/bonedo_05_Reloop_Mixon_8_Pro_Top.jpeg'
B08 = 'raw/photos-other/bonedo_08_Reloop_Mixon_8_Pro_Back.jpeg'
B06 = 'raw/photos-other/bonedo_06_Reloop_Mixon_8_Pro_Front.jpeg'

LEG = '#e6e7ea'        # white legends
BAR = '#c9cbce'        # light grey label bars
BAR_TXT = '#1b1b1d'    # text on label bars
BLUE = '#2f7bff'
ORANGE = '#f39c1f'
YELLOW = '#f2c21b'
RED = '#ff2a2a'
GREEN = '#39d353'
WHITE = '#f2f2f2'


def conf(pos='drw', size='drw', h='photo', tp=0.3, ts=0.3, th=1.0):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}


controls = []
prints = []
wells = []


def add(c):
    c.setdefault('surface', 'top')
    c.setdefault('src', DRW)
    controls.append(c)
    return c


def P(p):
    p.setdefault('src', DRW)
    prints.append(p)
    return p


def bar(id_, x, y, w, d, color=BAR, src=DRW, note=None):
    p = {'id': id_, 'kind': 'printed_box', 'rect': [round(x - w / 2, 2), round(y - d / 2, 2), round(x + w / 2, 2), round(y + d / 2, 2)], 'r': 0.3, 'color': color, 'src': src}
    if note:
        p['note'] = note
    return P(p)


def text(id_, x, y, s, size=1.8, w=None, color=LEG, src=DRW, conf_='drw'):
    w = w or max(4.0, len(s) * size * 0.75)
    return P({'id': id_, 'kind': 'printed_text', 'rect': [round(x - w / 2, 2), round(y - size * 0.7, 2), round(x + w / 2, 2), round(y + size * 0.7, 2)], 'text': s, 'text_size': size, 'color': color, 'src': src, 'c': conf_})


def key(id_, section, name, ref, x, y, cap, hole, light, cap_text=None, sub=None, sub_bar_y=None, h=2.5, **kw):
    """framed key: dark smoked cap, light grey frame, white legend (unpowered look); light = lit colour"""
    c = {'id': id_, 'section': section, 'type': 'button', 'name': name, 'manual_ref': ref, 'x': round(x, 2), 'y': round(y, 2),
         'w': cap[0], 'd': cap[1], 'h': h, 'hole': {'w': hole[0], 'd': hole[1]}, 'corner_r': 0.8, 'shape': 'rounded_rect',
         'style': 'framed_smoke', 'light': light, 'cap_color': '#232426', 'frame_color': '#a7a9ac', 'cap_text_color': '#e6e7ea'}
    if cap_text:
        c['cap_text'] = cap_text
    if sub:
        c['sublabel'] = sub
        c['sublabel_color'] = BAR_TXT
        if sub_bar_y is not None:
            c['sublabel_gap_mm'] = round(sub_bar_y - (y + cap[1] / 2), 2)
    c.update(kw)
    c.setdefault('conf', conf(h='est', th=1.0))
    return add(c)


# ----------------------------------------------------------------------------------------------------------------
# LEFT DECK (deck 1/3) and FX unit 1
# ----------------------------------------------------------------------------------------------------------------
DL = 'deck_left'
# pitch fader, 100 mm travel
add({'id': 'deck_left.pitch', 'section': DL, 'type': 'pitch_fader', 'name': 'Pitch (tempo) fader, deck 1/3', 'manual_ref': '35',
     'x': 26.4, 'y': 79.45, 'slot': {'x': 26.4, 'y0': 24.3, 'y1': 134.2, 'w': 2.0}, 'travel_mm': 100,
     'cap': {'w': 17.9, 'd': 20.3, 'h': 11.15, 'color': '#1a1b1d', 'finish': 'black, stepped top with a white centre line', 'line_color': '#e6e7ea'},
     'scale': {'x0': 38.6, 'x1': 42.3, 'y0': 29.3, 'y1': 129.35, 'ticks': 17, 'major_every': 2, 'centre_y': 79.33},
     'h': 11.15, 'shape': 'slot', 'style': 'pitch_100', 'orientation': 'vertical', 'label_print': 'TEMPO (printed above the well)',
     'function': 'tempo; -8 printed at the top (rear), +8 toward the DJ; 0 marked by a green LED',
     'shift_fn': 'move the fader without changing the tempo',
     'notes': 'scale end ticks 29.3 and 129.35 mm apart = 100.05 mm against the published 100 mm (the scale check of the drawing)',
     'conf': conf(h='photo', th=0.8)})
wells.append({'id': 'deck_left.pitch_well', 'rect': [16.2, 18.5, 35.6, 140.2], 'r': 1.5, 'src': DRW, 'note': 'dark strip the pitch fader runs in'})
text('deck_left.tempo_label', 26.0, 15.5, 'TEMPO', 2.0)
for i, lab in enumerate(['-8', '6', '4', '2', '', '2', '4', '6', '+8']):
    if lab:
        text(f'deck_left.pitch_scale_{i}', 45.6, 29.3 + 12.5 * i, lab, 1.6, w=3.0)
add({'id': 'deck_left.pitch_zero_led', 'section': DL, 'type': 'led_meter', 'name': 'Pitch zero LED, deck 1/3', 'manual_ref': None,
     'x': 42.35, 'y': 79.35, 'w': 5.4, 'd': 2.45, 'orientation': 'vertical',
     'leds': {'count': 1, 'pitch': 2.45, 'y0': 79.35, 'shape': 'rect', 'w': 5.4, 'd': 2.45, 'colors': [GREEN], 'lit': 0},
     'light': GREEN, 'function': 'lights when the pitch fader is at 0 %', 'conf': conf(h='est', th=0.5)})

# jog wheel
add({'id': 'deck_left.jog', 'section': DL, 'type': 'jog_wheel', 'name': 'Jog wheel with centre display, deck 1/3', 'manual_ref': '44, 45',
     'x': 128.9, 'y': 174.06, 'dia': 152.7, 'top_dia': 132.6, 'platter_dia': 126.3, 'hub_dia': 68.3, 'display_dia': 55.0,
     'recess_dia': 164.0, 'ring_outer_dia': 155.3, 'h': 13.85, 'hub_h': 14.45,
     'shape': 'round', 'style': 'jog_flared_dimpled metal display_centre', 'top_finish': 'metal', 'top_color': '#6d6e70', 'rim_color': '#0e0e0f',
     'dimples': {'count': 18, 'r_mm': 71.1, 'size_mm': [13.4, 8.4], 'first_deg': -175, 'shape': 'oval finger dimples on the flared rim'},
     'slots': {'count': 18, 'size_mm': [8.7, 1.7], 'note': 'short slanted slots between the dimples'},
     'display_accent': '#3aa0ff', 'touch': 'capacitive metal top (touch-sensitive platter)',
     'top_surface': 'gun-metal platter, fine circular brushing (maker: gun metal; bonedo: polished metal surface)',
     'edge': 'black flared rim (high-profile edge) with 18 oval dimples, 152.7 mm at the panel, 132.6 mm at the top',
     'profile': 'flared black rim rising 13.85 mm from 152.7 mm at the panel to 132.6 mm at the top; 126.3 mm metal platter inside; 68.3 mm black display hub with a 55 mm round screen; sits in a 164 mm opening',
     'function': 'touch top: scratch (vinyl mode) or hold; rim: pitch bend', 'shift_fn': 'needle search',
     'display': {'dia': {'v': 55, 'c': '3p', 'src': BON}, 'content': 'deck number, time, BPM, pitch, pitch range, track position ring and rotating marker (manual 45)'},
     'notes': 'Maker: "metal surface (149mm)". Drawing: rim 152.7 at the panel, 132.6 at the top, platter 126.3. A small 7.5 x 5 mm rectangle printed on the platter at 12 o\'clock in the drawing is not seen in the photos.',
     'conf': conf(h='photo', th=0.6)})
P({'id': 'deck_left.jog_opening', 'kind': 'recess_ring', 'centre': [128.9, 174.06], 'r0': 76.3, 'r1': 82.0, 'color': '#0b0b0c'})
P({'id': 'deck_left.skip_arc', 'kind': 'printed_arc', 'centre': [128.9, 174.06], 'r': 85.0, 'from_deg': -52, 'to_deg': -16, 'color': LEG, 'line_mm': 0.6,
   'note': 'SKIP arrow outside the jog (needle search with SHIFT)'})

# SLIP and TIME (round lit keys)
for id_, nm, ref, x, lab, sub, subx, subw, labx, fn, sfn in [
        ('deck_left.slip', 'Slip', '36', 64.36, 'SLIP', 'VINYL', 73.11, 7.5, 71.3, 'slip mode on/off', 'vinyl (scratch) mode on/off'),
        ('deck_left.time', 'Time', '37', 193.43, 'TIME', 'REV', 184.86, 6.0, 184.9, 'elapsed / remaining time in the jog display', 'reverse playback')]:
    add({'id': id_, 'section': DL, 'type': 'button', 'name': nm, 'manual_ref': ref, 'x': x, 'y': 101.81, 'dia': 6.5, 'hole_dia': 7.9, 'h': 2.0,
         'shape': 'round', 'style': 'round_icon smoke', 'light': ORANGE, 'cap_icon': 'slip' if lab == 'SLIP' else 'clock', 'side_label_print': f'{lab} / {sub}',
         'function': fn, 'shift_fn': sfn, 'conf': conf(h='est', th=0.8)})
    text(id_ + '_label', labx, 99.3, lab, 1.6, w=6)
    bar(id_ + '_sub', subx, 102.9, subw, 3.5)
    text(id_ + '_subtext', subx, 102.9, sub, 1.5, w=subw - 0.6, color=BAR_TXT)

# mic keys (above FX unit 1)
key('deck_left.mic1_on', DL, 'Mic 1 ON', '25', 80.9, 30.55, (35.7, 6.1), (36.6, 7.1), BLUE, 'MIC 1 ON', function='arm mic 1 on channel 3 (input switch at MIC 1)')
key('deck_left.mic1_talkover', DL, 'Mic 1 talkover', '26', 124.95, 30.55, (35.7, 6.1), (36.6, 7.1), BLUE, 'MIC 1 TALKOVER', function='talkover (duck the music) for mic 1')

# FX unit 1: three FX knobs + BEATS/PARAM encoder, four keys
P({'id': 'deck_left.fx_frame_a', 'kind': 'printed_line', 'rect': [62.3, 38.65, 158.0, 38.95], 'color': LEG, 'note': 'FX UNIT 1 bracket (ends turn down 3 mm)'})
P({'id': 'deck_left.fx_frame_b', 'kind': 'printed_line', 'rect': [179.4, 38.65, 201.1, 38.95], 'color': LEG})
P({'id': 'deck_left.fx_frame_c', 'kind': 'printed_line', 'rect': [62.3, 38.65, 62.6, 41.8], 'color': LEG})
P({'id': 'deck_left.fx_frame_d', 'kind': 'printed_line', 'rect': [200.8, 38.65, 201.1, 41.8], 'color': LEG})
text('deck_left.fx_title', 168.7, 38.8, 'FX UNIT 1', 2.3, w=20)
for i, x in enumerate([77.87, 113.89, 149.91]):
    add({'id': f'deck_left.fx{i + 1}_knob', 'section': DL, 'type': 'knob', 'name': f'FX {i + 1} knob, FX unit 1', 'manual_ref': str(27 + 2 * i),
         'x': x, 'y': 53.58, 'dia': 16.0, 'skirt_dia': 19.0, 'h': 17.55, 'shape': 'round', 'style': 'knob_pointer_skirt',
         'scale': {'dots': 11, 'gap_mm': 2.0}, 'function': f'FX depth of slot {i + 1} (multi FX) or of the effect (single FX)', 'shift_fn': f'select the effect of slot {i + 1}',
         'notes': 'the manual calls it an encoder; the printed 11-dot scale and the pointer line say an absolute pot',
         'conf': conf(h='photo', th=0.8)})
add({'id': 'deck_left.fx_beats', 'section': DL, 'type': 'encoder', 'name': 'Beats / parameter encoder (push), FX unit 1', 'manual_ref': '33',
     'x': 185.93, 'y': 53.58, 'dia': 16.0, 'skirt_dia': 19.0, 'h': 17.55, 'shape': 'round', 'style': 'encoder pointer',
     'sublabel': 'BEATS / PARAM', 'sublabel_color': BAR_TXT, 'sublabel_gap_mm': round(66.7 - 53.58 - 9.5, 2),
     'function': 'turn: beats multiplier; push: reset to 1/1', 'conf': conf(h='photo', th=0.8)})
bar('deck_left.fx_beats_bar', 185.93, 66.7, 30.0, 3.5)
P({'id': 'deck_left.fx_beats_arc', 'kind': 'printed_arc', 'centre': [185.93, 53.58], 'r': 12.6, 'from_deg': 135, 'to_deg': 405, 'color': LEG, 'line_mm': 0.4})
text('deck_left.fx_beats_minus', 178.0, 63.0, '-', 2.0, w=2)
text('deck_left.fx_beats_plus', 193.9, 63.0, '+', 2.0, w=2)
for i, (x, ct, sub, fn) in enumerate([(77.9, 'FX 1\nARM', 'SELECT', 'FX 1 on/off'), (113.95, 'FX 2\nARM', 'SELECT', 'FX 2 on/off'),
                                      (150.0, 'FX 3\nARM', 'SELECT', 'FX 3 on/off'), (186.0, 'TAP', 'MODE', 'tap tempo for the FX unit')]):
    key(f'deck_left.fx{i + 1}_arm' if i < 3 else 'deck_left.fx_tap', DL, f'FX {i + 1} arm, FX unit 1' if i < 3 else 'Tap, FX unit 1', str(28 + 2 * i), x, 78.9,
        (29.7, 8.6), (30.6, 9.6), BLUE, ct, sub, 86.3, function=fn,
        shift_fn='toggle single / multi FX mode' if i == 3 else f'cycle the effect of slot {i + 1}')
    bar(f'deck_left.fx_key_bar_{i + 1}', [77.87, 113.89, 149.91, 185.93][i], 86.3, 30.0, 3.5)

# key column
for id_, nm, ref, y, ct, sub, bary, fn, sfn, tag in [
        ('deck_left.key_lock', 'Key lock', '38', 157.9, 'KEY LOCK\nRESET', 'KEY SYNC', 165.7, 'key lock on/off; hold: reset tempo', 'key sync', 'PnT'),
        ('deck_left.silent_cue', 'Silent cue', '39', 179.9, 'SILENT CUE', 'PITCH RANGE', 187.7, 'mute the deck while it plays on', 'pitch range', None),
        ('deck_left.auto_loop', 'Auto loop', '40', 202.1, 'AUTO\nLOOP', 'LOOP ACTIVE', 209.8, 'auto loop on/off', 'saved loop on/off', None)]:
    kw = {'sublabel_tag': tag} if tag else {}
    key(id_, DL, nm, ref, 26.8, y, (14.7, 10.7), (15.6, 11.6), ORANGE, ct, sub, bary, function=fn, shift_fn=sfn, **kw)
    bar(id_ + '_bar', 26.75, bary, 15.0, 3.1)
add({'id': 'deck_left.loop_leds', 'section': DL, 'type': 'led_meter', 'name': 'Loop length LED bar, deck 1/3', 'manual_ref': '41',
     'x': 34.55, 'y': 216.4, 'w': 36.5, 'd': 4.7, 'orientation': 'vertical',
     'leds': {'count': 1, 'pitch': 1.4, 'y0': 216.4, 'columns': [20.5, 27.55, 34.6, 41.6, 48.6], 'w': 4.4, 'd': 1.4, 'shape': 'rect', 'colors': [YELLOW], 'lit': 0},
     'layout_note': 'one row of 5 LEDs side by side (leds.columns are their x centres)',
     'light': YELLOW, 'look': 'unpowered (all LEDs dark); light is the lit colour', 'labels_top': ['1', '2', '4', '8', '16'], 'labels_bottom': ['1/32', '1/16', '1/8', '1/4', '1/2'],
     'function': 'shows the loop length (steady 1-16 bars, flashing 1/32-1/2)', 'conf': conf(h='est', th=0.5)})
P({'id': 'deck_left.loop_led_frame', 'kind': 'recess', 'rect': [16.3, 214.0, 52.8, 218.7], 'r': 0.6, 'color': '#0a0a0b'})
for i, x in enumerate([20.5, 27.55, 34.6, 41.6, 48.6]):
    text(f'deck_left.loop_lab_t{i}', x, 221.1, ['1', '2', '4', '8', '16'][i], 1.2, w=3)
    text(f'deck_left.loop_lab_b{i}', x, 224.3, ['1/32', '1/16', '1/8', '1/4', '1/2'][i], 1.1, w=4)
for id_, nm, ref, x, y, ct, sub, bary, fn, sfn in [
        ('deck_left.loop_half', '1/2x loop (loop in)', '42', 23.7, 232.7, '1/2X', 'IN', 241.2, 'halve the loop', 'loop in'),
        ('deck_left.loop_double', '2x loop (loop out)', '43', 45.4, 232.7, '2X', 'OUT', 241.2, 'double the loop', 'loop out'),
        ('deck_left.param_left', 'Param 1 left', '46', 23.7, 255.2, 'PARAM 1 ◀', 'PARAM 2 ◀', 263.7, 'parameter down (mode dependent)', 'second parameter down'),
        ('deck_left.param_right', 'Param 1 right', '47', 45.4, 255.2, 'PARAM 1 ▶', 'PARAM 2 ▶', 263.7, 'parameter up (mode dependent)', 'second parameter up')]:
    key(id_, DL, nm, ref, x, y, (14.7, 10.7), (15.6, 11.6), ORANGE, ct, sub, bary, function=fn, shift_fn=sfn)
    bar(id_ + '_bar', 23.65 if x < 30 else 45.37, bary, 15.0, 3.5)
key('deck_left.shift', DL, 'Shift', '48', 70.9, 255.2, (14.7, 10.7), (15.6, 11.6), WHITE, 'SHIFT', bezel={'w': 19.3, 'd': 15.2}, function='second functions')
P({'id': 'deck_left.shift_bezel', 'kind': 'recess', 'rect': [61.25, 247.6, 80.55, 262.8], 'r': 1.0, 'color': '#161617', 'note': 'dark square bezel around SHIFT'})
key('deck_left.sync', DL, 'Sync', '50', 34.55, 275.25, (36.4, 13.2), (37.3, 14.1), ORANGE, 'SYNC', 'SYNC OFF', 285.1, function='sync on', shift_fn='sync off')
bar('deck_left.sync_bar', 34.69, 285.1, 36.7, 3.5)
for id_, nm, ref, y, icon, ct, light, sub, bary, fn, sfn in [
        ('deck_left.cue', 'Cue', '51', 303.25, None, 'CUE', RED, 'START |◀', 321.1, 'temporary cue', 'back to the track start'),
        ('deck_left.play', 'Play / pause', '52', 339.25, 'play_pause', None, GREEN, 'STUTTER', 357.1, 'play / pause', 'stutter from the cue point')]:
    c = {'id': id_, 'section': DL, 'type': 'button', 'name': nm, 'manual_ref': ref, 'x': 34.55, 'y': y, 'w': 36.3, 'd': 29.1, 'h': 3.0,
         'hole': {'w': 37.3, 'd': 30.1}, 'face': {'w': 33.3, 'd': 26.1}, 'corner_r': 1.0, 'shape': 'rounded_rect', 'style': 'framed_metal_transport',
         'light': light, 'cap_color': '#2a2b2d', 'frame_color': '#a7a9ac', 'cap_text_color': '#c9cbce', 'face_finish': 'dark brushed metal (maker: metallic-touch transport buttons)',
         'sublabel': sub, 'sublabel_color': BAR_TXT, 'sublabel_gap_mm': round(bary - y - 14.55, 2), 'function': fn, 'shift_fn': sfn,
         'conf': conf(h='est', th=1.0)}
    if icon:
        c['cap_icon'] = icon
    else:
        c['cap_text'] = ct
    add(c)
    bar(id_ + '_bar', 34.5, bary, 36.7, 3.5)

# deck select (angled key next to the jog)
poly = [[204.8, 230.6], [210.2, 233.5], [210.2, 248.0], [199.0, 259.8], [184.0, 259.8], [182.0, 252.8]]
add({'id': 'deck_left.deck_select', 'section': DL, 'type': 'button', 'name': 'Deck select 1/3', 'manual_ref': '49',
     'x': 196.5, 'y': 246.5, 'w': 30.0, 'd': 11.5, 'rotation_deg': -45.0, 'h': 2.5, 'hole': {'w': 0, 'd': 0, 'note': 'angled opening, see outline_mm'},
     'outline_mm': poly, 'shape': 'angled_key', 'style': 'framed_smoke angled', 'light': BLUE, 'cap_color': '#232426', 'frame_color': '#a7a9ac',
     'cap_text': 'DECK 3', 'cap_text_rot_deg': -45, 'function': 'toggle deck 1 / deck 3 on the left player',
     'notes': 'a slanted key following the jog opening; w and d are the key along and across its 45 degree axis', 'conf': conf(h='est', th=1.0)})

# performance modes and pads
P({'id': 'deck_left.perf_rule_a', 'kind': 'printed_line', 'rect': [62.0, 266.85, 111.0, 267.15], 'color': LEG, 'src': SER, 'c': 'photo'})
P({'id': 'deck_left.perf_rule_b', 'kind': 'printed_line', 'rect': [153.0, 266.85, 201.0, 267.15], 'color': LEG, 'src': SER, 'c': 'photo'})
text('deck_left.perf_title', 132.0, 267.0, 'PERFORMANCE MODES', 2.0, w=40, src=SER, conf_='photo')
for i, (x, ct, sub) in enumerate([(77.95, 'HOT CUE', 'PITCH PLAY'), (113.95, 'LOOP ROLL', 'SAVED FLIP'), (149.95, 'SAVED LOOP', 'SLICER'), (185.95, 'SAMPLER', 'SCRATCH BANK')]):
    key(f'deck_left.mode{i + 1}', DL, f'Pad mode {i + 1}: {ct.title()} (2nd: {sub.title()})', '53', x, 275.2, (28.3, 8.2), (28.9, 9.5), 'mode colour (RGB)', ct,
        f'2nd  {sub}', 282.8, photo_color='#a7a9ac', function=f'pad mode {ct.lower()}; press again: {sub.lower()}')
    bar(f'deck_left.mode{i + 1}_bar', [77.87, 113.89, 149.91, 185.93][i], 282.8, 29.4, 3.5)
pad_cols = ['#ff7be0', '#e6f08a', '#ff9a5c', '#7b8cff', '#f2d27a', '#ff5c6c', '#4fe0c8', '#9a6cff']
for r, y in enumerate([303.7, 339.7]):
    for i, x in enumerate([77.90, 113.95, 150.00, 186.00]):
        n = r * 4 + i + 1
        add({'id': f'deck_left.pad{n}', 'section': DL, 'type': 'performance_pad', 'name': f'Performance pad {n}, deck 1/3', 'manual_ref': '54',
             'x': x, 'y': y, 'w': 30.0, 'd': 30.0, 'h': 3.5, 'hole': {'w': 30.6, 'd': 30.6}, 'top': {'w': 27.6, 'd': 27.6}, 'corner_r': 1.2,
             'shape': 'rounded_rect', 'style': 'pad_rgb_unlit', 'cap_color': '#d3d6d6', 'light': 'RGB', 'photo_color': pad_cols[n - 1],
             'velocity': True, 'function': f'pad {n} in the active performance mode',
             'conf': {'pos': 'drw', 'size': 'pub', 'h': 'est', 'tol_mm': {'pos': 0.3, 'size': 0.3, 'h': 1.0}}})

# ----------------------------------------------------------------------------------------------------------------
# MIXER (left half measured, right half mirrored; channels left to right: 3, 1, 2, 4)
# ----------------------------------------------------------------------------------------------------------------
MXS = 'mixer'
CH = [(3, 240.46), (1, 284.48), (2, 372.53), (4, 416.55)]
LOADX = {3: 240.5, 1: 284.5, 2: 372.5, 4: 416.5}
LOADSUB = {3: 'LOAD PREPARE  **INSTANT DOUBLE', 1: 'OPEN PREPARE  **INSTANT DOUBLE', 2: 'PANELS  **INSTANT DOUBLE', 4: 'AREA  **INSTANT DOUBLE'}
LOADBAR = {3: 240.44, 1: 284.46, 2: 372.5, 4: 416.38}
INSW = {3: 240.4, 1: 284.4, 2: 372.6, 4: 416.6}
INPOS = {3: ['MIC 1', 'USB A', 'USB B', 'LINE'], 1: ['USB A', 'PHONO / LINE', 'USB B'], 2: ['USB A', 'PHONO / LINE', 'USB B'], 4: ['MIC 2', 'USB A', 'USB B', 'LINE']}
METX = {3: 258.5, 1: 302.5, 2: 354.5, 4: 398.5}
PFLX = {3: 258.46, 1: 302.49, 2: 354.52, 4: 398.54}
FLEDX = {3: 226.1, 1: 270.1, 2: 358.1, 4: 402.15}
NAMEX = {3: (240.44, 41.6, 'THREE'), 1: (285.09, 42.8, 'ONE'), 2: (371.83, 42.9, 'TWO'), 4: (416.47, 41.6, 'FOUR')}
ASSX = {3: 240.5, 1: 284.55, 2: 372.45, 4: 416.5}
for ch, x in CH:
    lx = LOADX[ch]
    key(f'mixer.load_{ch}', MXS, f'Load channel {ch}', '11', lx, 40.35, (35.7, 6.1), (36.6, 7.1), BLUE, f'LOAD CHANNEL {ch}', LOADSUB[ch], 47.0,
        function=f'load the selected track to deck {ch}; double press: instant double', shift_fn={3: 'load to Prepare', 1: 'open Prepare', 2: 'cycle panels', 4: 'cycle library area'}[ch])
    bar(f'mixer.load_{ch}_bar', LOADBAR[ch], 47.0, 36.0, 3.5)
    npos = len(INPOS[ch])
    add({'id': f'mixer.input_{ch}', 'section': MXS, 'type': 'switch', 'name': f'Signal-in switch, channel {ch}', 'manual_ref': '12',
         'x': INSW[ch], 'y': 56.1, 'w': 16.0, 'd': 5.4, 'h': 4.0, 'shape': 'slide', 'style': 'slide_horizontal', 'orientation': 'horizontal',
         'positions': npos, 'position_labels': INPOS[ch], 'position': 1,
         'function': f'source of channel {ch}: ' + ' / '.join(INPOS[ch]), 'conf': conf(h='est', th=1.5)})
    for k, (kn, yy, ref) in enumerate([('GAIN', 70.79, '13'), ('HIGH', 99.41, '14'), ('MID', 128.22, '15'), ('LOW', 156.84, '16')]):
        add({'id': f'mixer.{kn.lower()}_{ch}', 'section': MXS, 'type': 'knob', 'name': f'{kn.title()}, channel {ch}', 'manual_ref': ref,
             'x': x, 'y': yy, 'dia': 12.1, 'skirt_dia': 15.0, 'h': 20.55, 'shape': 'round', 'style': 'knob_pointer_skirt', 'label': kn,
             'label_gap_mm': 3.0, 'scale': {'dots': 11, 'gap_mm': 1.8, 'centre_mark': kn != 'GAIN'},
             'function': {'GAIN': 'channel trim', 'HIGH': 'EQ high', 'MID': 'EQ mid', 'LOW': 'EQ low'}[kn], 'conf': conf(h='photo', th=0.8)})
    add({'id': f'mixer.meter_{ch}', 'section': MXS, 'type': 'led_meter', 'name': f'Channel level meter, channel {ch}', 'manual_ref': '24',
         'x': METX[ch], 'y': 81.45, 'w': 4.2, 'd': 35.1, 'orientation': 'vertical',
         'leds': {'count': 5, 'pitch': 7.0, 'y0': 67.4, 'shape': 'rect', 'w': 1.4, 'd': 4.4, 'colors': [RED, YELLOW, GREEN, GREEN, GREEN], 'lit': 0},
         'scale_labels': ['CLP', '4', '0', '-6', '-18'], 'labels_side': 'left' if ch in (3, 1) else 'right',
         'light': 'green / yellow / red', 'function': 'pre-fader channel level', 'conf': conf(h='est', th=0.5)})
    P({'id': f'mixer.meter_{ch}_frame', 'kind': 'recess', 'rect': [METX[ch] - 2.1, 63.9, METX[ch] + 2.1, 99.0], 'r': 0.5, 'color': '#0a0a0b'})
    for i, lab in enumerate(['CLP', '4', '0', '-6', '-18']):
        text(f'mixer.meter_{ch}_lab{i}', METX[ch] + (-4.3 if ch in (3, 1) else 4.3), 67.4 + 7 * i, lab, 1.3, w=4)
    add({'id': f'mixer.pfl_{ch}', 'section': MXS, 'type': 'button', 'name': f'PFL cue, channel {ch}', 'manual_ref': '18',
         'x': PFLX[ch], 'y': 156.84, 'dia': 6.5, 'hole_dia': 7.9, 'h': 2.0, 'shape': 'round', 'style': 'round_icon smoke', 'light': ORANGE,
         'cap_icon': 'headphones', 'sublabel': 'TAP', 'sublabel_color': BAR_TXT, 'sublabel_gap_mm': round(164.0 - 156.84 - 3.25, 2),
         'function': 'send the channel to the headphone cue', 'shift_fn': 'tap BPM', 'conf': conf(h='est', th=0.8)})
    bar(f'mixer.pfl_{ch}_bar', [258.44, 302.49, 354.57, 398.59][[3, 1, 2, 4].index(ch)], 164.0, 5.4, 3.5)
    add({'id': f'mixer.filter_{ch}', 'section': MXS, 'type': 'knob', 'name': f'Filter, channel {ch}', 'manual_ref': '17',
         'x': x, 'y': 187.66, 'dia': 16.0, 'skirt_dia': 19.0, 'h': 20.55, 'shape': 'round', 'style': 'knob_pointer_skirt', 'label': 'FILTER',
         'label_color': '#3aa0ff', 'label_gap_mm': 4.6, 'side_label': ['LPF', 'HPF'],
         'scale': {'arc': True, 'gap_mm': 2.2, 'color': '#3a8fe8', 'centre_mark': True},
         'function': 'bipolar filter: left low-pass, right high-pass, off at 12 o\'clock (LED lights when active)', 'conf': conf(h='photo', th=0.8)})
    add({'id': f'mixer.filter_led_{ch}', 'section': MXS, 'type': 'led_meter', 'name': f'Filter active LED, channel {ch}', 'manual_ref': '17',
         'x': FLEDX[ch], 'y': 171.65, 'w': 2.0, 'd': 2.0, 'orientation': 'vertical',
         'leds': {'count': 1, 'pitch': 2.0, 'y0': 171.65, 'dia': 2.0, 'colors': ['#2f8cff'], 'lit': 0}, 'light': '#2f8cff',
         'function': 'lights while the filter is turned off centre', 'conf': conf(h='est', th=0.5)})
    add({'id': f'mixer.fx_paddle_{ch}', 'section': MXS, 'type': 'paddle_lever', 'name': f'FX paddle, channel {ch}', 'manual_ref': '19',
         'x': LOADX[ch], 'y': 222.7, 'w': 17.0, 'd': 3.4, 'h': 8.0, 'well': {'w': 25.8, 'd': 30.0}, 'cap': {'color': '#1a1a1c'},
         'shape': 'paddle', 'style': 'paddle_toggle', 'light': BLUE, 'positions': ['ON (push away)', 'off (centre)', 'HOLD (pull, momentary)'],
         'function': 'engage the FX unit of this side: ON latches, HOLD is momentary', 'conf': conf(h='est', th=2.0)})
    wells.append({'id': f'mixer.paddle_well_{ch}', 'rect': [round(LOADX[ch] - 12.9, 2), 207.7, round(LOADX[ch] + 12.9, 2), 237.7], 'r': 1.5, 'src': DRW})
    nx, nw, nm = NAMEX[ch]
    bar(f'mixer.name_{ch}', nx, 244.7, nw, 3.5)
    text(f'mixer.name_{ch}_text', nx, 244.7, nm, 1.6, w=nw - 2, color=BAR_TXT)
    add({'id': f'mixer.channel_fader_{ch}', 'section': MXS, 'type': 'channel_fader', 'name': f'Channel fader {ch}', 'manual_ref': '20',
         'x': LOADX[ch], 'y': 280.6, 'slot': {'x': LOADX[ch], 'y0': 255.0, 'y1': 306.0, 'w': 2.4}, 'travel_mm': 45,
         'cap': {'w': 22.6, 'd': 10.2, 'h': 11.5, 'color': '#141416', 'finish': 'tall black cap with a white index line and a maker icon on the front (not drawn)'},
         'scale': {'x0': round(LOADX[ch] - 14.1, 2), 'x1': round(LOADX[ch] + 14.1, 2), 'y0': 258.1, 'y1': 303.1, 'ticks': 11},
         'h': 11.5, 'shape': 'slot', 'style': 'channel_45', 'orientation': 'vertical', 'mechanism': 'Ultra-Glide line fader (maker)',
         'sublabel_print': 'FADER START (label bar at y 310.6)', 'function': 'channel volume', 'shift_fn': 'fader start / stop',
         'notes': 'travel 45.0 mm on the drawing (258.1-303.1), 45 mm in bonedo', 'conf': conf(h='photo', th=1.0)})
    P({'id': f'mixer.fader_scale_{ch}', 'kind': 'printed_lines', 'x': [round(LOADX[ch] - 14.1, 2), round(LOADX[ch] + 14.1, 2)],
       'y_list': [round(258.1 + 4.5 * i, 2) for i in range(11)], 'color': LEG, 'line_mm': 0.45, 'note': 'full-width white scale lines, 10 at the top'})
    bar(f'mixer.fader_start_{ch}', [240.46, 284.48, 372.53, 416.55][[3, 1, 2, 4].index(ch)], 310.6, 28.2, 3.5)
    text(f'mixer.fader_start_{ch}_text', [240.46, 284.48, 372.53, 416.55][[3, 1, 2, 4].index(ch)], 310.6, 'FADER START', 1.5, w=26, color=BAR_TXT)
    add({'id': f'mixer.xf_assign_{ch}', 'section': MXS, 'type': 'switch', 'name': f'Crossfader assign, channel {ch}', 'manual_ref': '21',
         'x': ASSX[ch], 'y': 321.75, 'w': 17.3, 'd': 11.3, 'h': 5.0, 'shape': 'slide', 'style': 'slide_horizontal', 'orientation': 'horizontal',
         'positions': 3, 'position_labels': ['A', 'THRU', 'B'], 'position': 1, 'function': 'crossfader side A, off (THRU), B', 'conf': conf(h='est', th=1.5)})
    text(f'mixer.xf_assign_{ch}_lab', ASSX[ch], 330.6, 'A   THRU   B', 1.6, w=16)
# load-row and input-switch legends
for ch in (3, 4):
    xs = INSW[ch]
    text(f'mixer.input_{ch}_usba', xs - 3.6 if ch == 3 else xs - 3.4, 50.4, 'USB A', 1.2, w=5.5)
    text(f'mixer.input_{ch}_usbb', xs + 3.6 if ch == 3 else xs + 3.8, 50.4, 'USB B', 1.2, w=5.5)
    text(f'mixer.input_{ch}_mic', xs - 11.6, 56.1, f'MIC {1 if ch == 3 else 2}', 1.3, w=5)
    text(f'mixer.input_{ch}_line', xs + 11.0, 56.1, 'LINE', 1.3, w=4.5)
for ch in (1, 2):
    xs = INSW[ch]
    text(f'mixer.input_{ch}_pl', xs, 51.0, 'PHONO / LINE', 1.3, w=12)
    text(f'mixer.input_{ch}_usba', xs - 12.5, 56.1, 'USB A', 1.2, w=5.5)
    text(f'mixer.input_{ch}_usbb', xs + 12.6, 56.1, 'USB B', 1.2, w=5.5)
# FX paddle prints (ON / FX / HOLD between the paddle pairs)
for side, xx in (('l', 262.45), ('r', 394.46)):
    bar(f'mixer.fx_on_{side}', xx, 209.2, 10.8, 2.3, color='#3a8fe8')
    text(f'mixer.fx_on_{side}_t', xx, 209.2, 'ON', 1.4, w=6, color='#0d0d0e')
    bar(f'mixer.fx_hold_{side}', xx, 236.1, 10.8, 2.3, color='#3a8fe8')
    text(f'mixer.fx_hold_{side}_t', xx, 236.1, 'HOLD', 1.4, w=7, color='#0d0d0e')
    P({'id': f'mixer.fx_ring_{side}', 'kind': 'printed_arc', 'centre': [xx, 222.65], 'r': 3.7, 'from_deg': 0, 'to_deg': 360, 'color': '#3a8fe8', 'line_mm': 0.45})
    text(f'mixer.fx_ring_{side}_t', xx, 222.65, 'FX', 1.6, w=4, color='#3a8fe8')

# master column
P({'id': 'mixer.master_header', 'kind': 'printed_box', 'rect': [314.5, 33.6, 342.5, 40.6], 'r': 1.2, 'color': '#e9eaec', 'text': 'MASTER', 'text_color': BAR_TXT, 'text_size': 2.2,
   'src': SER, 'c': 'photo', 'note': 'white header with sloped lower corners on the render'})
add({'id': 'mixer.stereo_mono', 'section': MXS, 'type': 'switch', 'name': 'Stereo / mono switch (master)', 'manual_ref': '1',
     'x': 328.5, 'y': 52.6, 'w': 9.0, 'd': 5.0, 'h': 4.0, 'shape': 'slide', 'style': 'slide_horizontal', 'orientation': 'horizontal', 'positions': 2,
     'position_labels': ['STEREO', 'MONO'], 'position': 0, 'function': 'master out stereo or mono', 'conf': conf(size='drw', h='est', ts=0.5, th=1.5)})
text('mixer.stereo_mono_lab', 328.5, 47.6, 'STEREO   MONO', 1.4, w=14)
for nm, yy, ref, fn in [('VOLUME', 70.79, '2', 'master volume'), ('BOOTH', 99.41, '3', 'booth output volume'), ('CUE VOL', 128.22, '4', 'headphone volume'),
                        ('CUE MIX', 156.84, '5', 'headphone cue / master mix'), ('SAMPLER', 187.66, '6', 'sampler volume')]:
    add({'id': 'mixer.' + nm.lower().replace(' ', '_'), 'section': MXS, 'type': 'knob', 'name': nm.title(), 'manual_ref': ref,
         'x': 328.48, 'y': yy, 'dia': 12.1, 'skirt_dia': 15.0, 'h': 20.55, 'shape': 'round', 'style': 'knob_pointer_skirt', 'label': nm, 'label_gap_mm': 3.0,
         'scale': {'dots': 11, 'gap_mm': 1.8}, 'side_label_print': 'cue / mst' if nm == 'CUE MIX' else 'min / max', 'function': fn, 'conf': conf(h='photo', th=0.8)})
    text('mixer.' + nm.lower().replace(' ', '_') + '_min', 322.0, yy + 9.0, 'cue' if nm == 'CUE MIX' else 'min', 1.2, w=4)
    text('mixer.' + nm.lower().replace(' ', '_') + '_max', 335.0, yy + 9.0, 'mst' if nm == 'CUE MIX' else 'max', 1.2, w=4)
add({'id': 'mixer.browse', 'section': MXS, 'type': 'encoder', 'name': 'Browse encoder (push)', 'manual_ref': '7',
     'x': 328.5, 'y': 222.67, 'dia': 22.8, 'skirt_dia': 25.5, 'ring_outer_dia': 38.0, 'h': 9.5, 'shape': 'round', 'style': 'encoder_large',
     'label': 'ENTER', 'label_color': '#101011', 'label_gap_mm': -2.6, 'sublabel': 'BROWSE', 'sublabel_color': '#101011', 'sublabel_gap_mm': -2.6,
     'bezel': {'inner_dia': 28.5, 'outer_dia': 38.0, 'color': '#c9cbce', 'finish': 'polished metal ring with printed ENTER / BROWSE'},
     'function': 'turn: scroll the library; push: load / enter', 'shift_fn': 'fast scroll; push: waveform / library view',
     'notes': 'drawn rings 28.5 / 28.0 / 25.5 / 23.8 / 22.8 mm; the metal ring outer edge about 38 mm (render)',
     'conf': {'pos': 'drw', 'size': 'drw', 'h': 'photo', 'tol_mm': {'pos': 0.3, 'size': 0.5, 'h': 1.5}}})
P({'id': 'mixer.browse_ring', 'kind': 'recess_ring', 'centre': [328.5, 222.67], 'r0': 14.25, 'r1': 19.0, 'color': '#c9cbce',
   'note': 'metal ring around the browse encoder (flat print here; raised ring in extra.js)'})
key('mixer.view', MXS, 'View / back', '8', 328.55, 256.9, (12.2, 6.7), (13.1, 7.6), WHITE, None, 'VIEW', 264.0, cap_icon='back_arrow',
    function='back one level', shift_fn='cycle views')
bar('mixer.view_bar', 328.49, 264.0, 13.5, 3.5)
for side, mx in (('l', 311.55), ('r', 345.45)):
    add({'id': f'mixer.master_meter_{side}', 'section': MXS, 'type': 'led_meter', 'name': f'Master level meter {"L" if side == "l" else "R"}', 'manual_ref': '23',
         'x': mx, 'y': 288.7, 'w': 4.1, 'd': 70.2, 'orientation': 'vertical',
         'leds': {'count': 10, 'pitch': 7.0, 'y0': 257.2, 'shape': 'rect', 'w': 1.4, 'd': 4.4, 'colors': [RED, YELLOW, YELLOW, YELLOW] + [GREEN] * 6, 'lit': 0},
         'scale_labels': ['CLP', '4', '2', '1', '0', '-1', '-3', '-6', '-12', '-24'], 'light': 'green / yellow / red', 'function': 'master level',
         'conf': conf(h='est', th=0.5)})
    P({'id': f'mixer.master_meter_{side}_frame', 'kind': 'recess', 'rect': [mx - 2.05, 253.6, mx + 2.05, 323.8], 'r': 0.5, 'color': '#0a0a0b'})
    for i, lab in enumerate(['CLP', '4', '2', '1', '0', '-1', '-3', '-6', '-12', '-24']):
        text(f'mixer.master_meter_{side}_lab{i}', mx + (4.6 if side == 'l' else -4.6), 257.2 + 7 * i, lab, 1.3, w=4)
add({'id': 'mixer.cue_split', 'section': MXS, 'type': 'switch', 'name': 'Cue split', 'manual_ref': '9',
     'x': 328.55, 'y': 321.75, 'w': 17.3, 'd': 11.3, 'h': 5.0, 'shape': 'slide', 'style': 'slide_horizontal', 'orientation': 'horizontal', 'positions': 2,
     'position_labels': ['ON', 'OFF'], 'position': 1, 'label': 'CUE SPLIT', 'label_gap_mm': 2.2,
     'function': 'split the headphones: cue left, master right', 'conf': conf(size='est', h='est', ts=1.0, th=1.5)})
text('mixer.cue_split_lab', 328.55, 330.6, 'ON     OFF', 1.6, w=12)
add({'id': 'mixer.crossfader', 'section': MXS, 'type': 'crossfader', 'name': 'Crossfader', 'manual_ref': '10',
     'x': 328.5, 'y': 348.75, 'slot': {'y': 348.75, 'x0': 303.9, 'x1': 353.1, 'w': 2.9}, 'travel_mm': 45.1,
     'cap': {'w': 9.6, 'd': 21.7, 'h': 11.0, 'color': '#141416', 'finish': 'black cap, white index line'},
     'h': 11.0, 'shape': 'slot', 'style': 'crossfader_45', 'orientation': 'horizontal', 'mechanism': 'Ultra-Glide crossfader (maker)',
     'function': 'blend the A and B sides; curve set on the front face', 'conf': conf(h='est', th=2.0)})
P({'id': 'mixer.xf_ticks_long', 'kind': 'printed_lines', 'x': [305.9, 351.1], 'y': [338.5, 359.0], 'color': LEG, 'line_mm': 0.5})
P({'id': 'mixer.xf_ticks_short', 'kind': 'printed_lines', 'x': [317.5, 339.5], 'y': [342.5, 355.0], 'color': LEG, 'line_mm': 0.5})
text('mixer.xf_a', 297.5, 348.75, '◀ A', 1.8, w=5)
text('mixer.xf_b', 359.5, 348.75, 'B ▶', 1.8, w=5)
# fader scale numbers between the fader pairs
for xx in (262.5, 394.5):
    for i in range(11):
        text(f'mixer.fader_num_{int(xx)}_{i}', xx, 258.1 + 4.5 * i, str(10 - i), 1.5, w=3)
# channel dividers and dotted fields
for i, (x0, y1) in enumerate([(263.6, 206.0), (307.65, 242.0), (349.25, 242.0), (393.35, 206.0)]):
    P({'id': f'mixer.divider_{i + 1}', 'kind': 'printed_line', 'rect': [x0 - 0.2, 37.0, x0 + 0.2, y1], 'color': '#bfc1c5', 'note': 'channel strip divider (drawn polyline, simplified to a line)'})
for xx in (262.45, 394.46):
    P({'id': f'mixer.divider_low_a_{int(xx)}', 'kind': 'printed_line', 'rect': [xx - 0.2, 249.5, xx + 0.2, 254.5], 'color': '#bfc1c5', 'src': SER, 'c': 'photo'})
    P({'id': f'mixer.divider_low_b_{int(xx)}', 'kind': 'printed_line', 'rect': [xx - 0.2, 306.5, xx + 0.2, 333.0], 'color': '#bfc1c5', 'src': SER, 'c': 'photo'})
for i, r in enumerate([[219.6, 168.0, 262.0, 242.0], [265.0, 168.0, 307.2, 242.0], [349.8, 168.0, 392.0, 242.0], [395.0, 168.0, 437.4, 242.0], [312.4, 41.0, 344.6, 62.5]]):
    P({'id': f'mixer.dots_{i + 1}', 'kind': 'printed_pattern', 'rect': r, 'step_mm': 1.25, 'dot_mm': 0.42, 'color': '#5c5e63', 'src': SER, 'c': 'photo',
       'note': 'dotted print field (filters and paddles; behind the stereo/mono switch)'})

# ----------------------------------------------------------------------------------------------------------------
# RIGHT DECK: mirror of the left deck, with the functional order kept where the drawing and bonedo_05 show it
# ----------------------------------------------------------------------------------------------------------------
def mirror_control(c, new_id, **over):
    m = copy.deepcopy(c)
    m['id'] = new_id
    m['section'] = 'deck_right'
    m['x'] = MX(c['x'])
    if 'slot' in m and 'x' in m['slot']:
        m['slot']['x'] = MX(c['slot']['x'])
    if 'scale' in m and isinstance(m['scale'], dict) and 'x0' in m['scale']:
        m['scale']['x0'], m['scale']['x1'] = MX(c['scale']['x1']), MX(c['scale']['x0'])
    if 'outline_mm' in m:
        m['outline_mm'] = [[MX(p[0]), p[1]] for p in c['outline_mm']]
    if 'rotation_deg' in m:
        m['rotation_deg'] = -c['rotation_deg']
    if 'cap_text_rot_deg' in m:
        m['cap_text_rot_deg'] = -c['cap_text_rot_deg']
    if 'leds' in m and 'columns' in m['leds']:
        m['leds']['columns'] = sorted(MX(v) for v in c['leds']['columns'])
    if 'dimples' in m:
        m['dimples']['first_deg'] = 180 - c['dimples']['first_deg']
    m['mirrored_from'] = c['id']
    for k, v in over.items():
        m[k] = v
    for k in [k for k, v in m.items() if v is None]:
        del m[k]
    return m


def rename(s):
    return (s.replace('deck 1/3', 'deck 2/4').replace('FX unit 1', 'FX unit 2').replace('Mic 1', 'Mic 2').replace('mic 1', 'mic 2')
            .replace('channel 3', 'channel 4').replace('1 / deck 3', '2 / deck 4').replace('Deck select 1/3', 'Deck select 2/4'))


left = [c for c in controls if c['section'] == DL]
by = {c['id']: c for c in left}
# groups whose order is kept (translated) on the right: right positions are the mirrored set, functions keep left-to-right order
translated = [
    ['deck_left.mic1_on', 'deck_left.mic1_talkover'],
    ['deck_left.fx1_knob', 'deck_left.fx2_knob', 'deck_left.fx3_knob', 'deck_left.fx_beats'],
    ['deck_left.fx1_arm', 'deck_left.fx2_arm', 'deck_left.fx3_arm', 'deck_left.fx_tap'],
    ['deck_left.slip', 'deck_left.time'],
    ['deck_left.loop_half', 'deck_left.loop_double'],
    ['deck_left.param_left', 'deck_left.param_right'],
    ['deck_left.mode1', 'deck_left.mode2', 'deck_left.mode3', 'deck_left.mode4'],
    ['deck_left.pad1', 'deck_left.pad2', 'deck_left.pad3', 'deck_left.pad4'],
    ['deck_left.pad5', 'deck_left.pad6', 'deck_left.pad7', 'deck_left.pad8'],
]
in_group = {i for g in translated for i in g}
right = []
for c in left:
    if c['id'] in in_group:
        continue
    m = mirror_control(c, c['id'].replace('deck_left', 'deck_right'))
    m['name'] = rename(m['name'])
    if m['id'] == 'deck_right.deck_select':
        m['cap_text'] = 'DECK 4'
        m['function'] = 'toggle deck 2 / deck 4 on the right player'
    right.append(m)
for g in translated:
    xs = sorted(MX(by[i]['x']) for i in g)
    for i, x in zip(g, xs):
        c = by[i]
        m = mirror_control(c, i.replace('deck_left', 'deck_right'))
        m['x'] = x
        m['name'] = rename(m['name'])
        if 'cap_text' in m and isinstance(m['cap_text'], str):
            m['cap_text'] = m['cap_text'].replace('MIC 1', 'MIC 2')
        m['order_note'] = 'same left-to-right order as the left deck (not mirrored)'
        right.append(m)
for m in right:
    m['src'] = DRW
    if m['id'] in ('deck_right.mic1_on', 'deck_right.mic1_talkover'):
        m['id'] = m['id'].replace('mic1', 'mic2')
        m['function'] = m['function'].replace('mic 1', 'mic 2').replace('channel 3', 'channel 4').replace('MIC 1', 'MIC 2')
controls.extend(right)

# right-deck prints: mirror the deck prints (positions), keeping text order
for p in [p for p in prints if p['id'].startswith('deck_left.')]:
    q = copy.deepcopy(p)
    q['id'] = p['id'].replace('deck_left', 'deck_right')
    if 'rect' in q:
        r = p['rect']
        q['rect'] = [MX(r[2]), r[1], MX(r[0]), r[3]]
    if 'centre' in q:
        q['centre'] = [MX(p['centre'][0]), p['centre'][1]]
        if p['kind'] == 'printed_arc' and not (p['from_deg'] == 0 and p['to_deg'] == 360):
            q['from_deg'], q['to_deg'] = 180 - p['to_deg'], 180 - p['from_deg']
    if q.get('text') == 'FX UNIT 1':
        q['text'] = 'FX UNIT 2'
    prints.append(q)
# texts that keep their side relative to the control (SLIP/TIME labels, beats -/+ , loop labels, pitch labels) are re-placed
fix = {
    'deck_right.slip_label': 470.8, 'deck_right.time_label': 584.0, 'deck_right.slip_sub': 472.33, 'deck_right.slip_subtext': 472.33,
    'deck_right.time_sub': 584.08, 'deck_right.time_subtext': 584.08, 'deck_right.fx_beats_minus': 571.2, 'deck_right.fx_beats_plus': 587.1,
}
for p in prints:
    if p['id'] in fix:
        w = p['rect'][2] - p['rect'][0]
        p['rect'][0], p['rect'][2] = round(fix[p['id']] - w / 2, 2), round(fix[p['id']] + w / 2, 2)
    if p['id'].startswith('deck_right.loop_lab_'):
        i = int(p['id'][-1]); w = p['rect'][2] - p['rect'][0]; xs = sorted(MX(v) for v in [20.5, 27.55, 34.6, 41.6, 48.6])
        p['rect'][0], p['rect'][2] = round(xs[i] - w / 2, 2), round(xs[i] + w / 2, 2)
    if p['id'] == 'deck_right.fx_beats_bar':
        p['rect'] = [564.13, 65.35, 594.13, 68.85]
    if p['id'] == 'deck_right.fx_beats_arc':
        p['centre'] = [579.13, 53.58]
    if p['id'].startswith('deck_right.mode') and p['id'].endswith('_bar'):
        pass
# right-deck label bars at the measured right-hand positions (the drawing shows them all; checked within 0.2 mm)
for w_ in wells[:]:
    if w_['id'].startswith('deck_left.'):
        r = w_['rect']
        wells.append({'id': w_['id'].replace('deck_left', 'deck_right'), 'rect': [MX(r[2]), r[1], MX(r[0]), r[3]], 'r': w_['r'], 'src': DRW, 'note': w_.get('note')})

# ----------------------------------------------------------------------------------------------------------------
# docking slot, screws, rear-edge legends, plate edges, logos
# ----------------------------------------------------------------------------------------------------------------
P({'id': 'mixer.dock_frame', 'kind': 'recess', 'rect': [165.4, 13.0, 491.6, 31.0], 'r': 4.5, 'color': '#141415', 'note': 'docking station frame (outer rounded outline)'})
wells.append({'id': 'mixer.dock_slot', 'rect': [168.0, 15.2, 489.0, 29.0], 'r': 3.0, 'src': DRW,
              'note': 'docking station opening; the 9 mm tablet groove runs at y 21-30 (published 320 x 9 mm; drawn opening 321.0 mm)'})
screws = [(11.71, 11.80), (151.78, 11.80), (505.22, 11.72), (645.30, 11.80), (225.45, 7.68), (328.5, 7.68), (434.56, 7.68), (83.75, 91.61), (173.80, 91.61),
          (483.21, 91.61), (573.26, 91.61), (262.65, 132.12), (394.36, 132.12), (11.71, 192.66), (645.30, 194.66), (91.80, 257.79), (171.84, 257.79),
          (485.17, 257.79), (565.21, 257.79), (11.71, 362.52), (131.82, 362.52), (241.88, 362.52), (415.13, 362.52), (525.19, 362.52), (645.30, 362.52)]
P({'id': 'top.screws', 'kind': 'screw_heads', 'screw_centres': [[x, y] for x, y in screws], 'dia': 5.3, 'color': '#0d0d0e', 'head': 'black hex-socket button heads',
   'note': f'{len(screws)} screws hold the metal plates (bonedo: screwed faceplate); drawn in extra.js'})
P({'id': 'deck_left.maker_logo', 'kind': 'brand_mark', 'rect': [62.36, 13.47, 119.67, 22.55], 'note': 'maker logo plate; leave blank'})
P({'id': 'deck_right.model_logo', 'kind': 'brand_mark', 'rect': [530.01, 4.35, 597.65, 23.36], 'note': 'model wordmark; leave blank'})
for lab, x in [('MIC 1', 48.4), ('PSU', 107.4), ('POWER', 134.3), ('USB-C / IOS', 153.8), ('USB A', 196.0), ('USB B', 218.4), ('CH3', 249.3), ('CH1', 284.2),
               ('CH2', 373.1), ('CH4', 408.2), ('BOOTH OUT', 443.3), ('MASTER OUT 2', 478.7), ('MASTER OUT 1', 536.0)]:
    text('top.rear_label_' + lab.lower().replace(' ', '_').replace('/', '').replace('-', ''), x, 5.3, lab, 1.2, w=max(5, len(lab) * 1.0), color='#bfc1c5')
for i, r in enumerate([[0, 0, 6.0, D], [W - 6.0, 0, W, D], [0, 0, W, 3.2], [0, D - 1.9, W, D]]):
    P({'id': f'top.shell_edge_{i + 1}', 'kind': 'printed_fill', 'rect': r, 'color': '#121213', 'src': SER, 'c': 'photo',
       'note': 'black shell edge round the metal top plates (ends about 6 mm, rear lip 3.2 mm, front lip 1.9 mm)'})

# ----------------------------------------------------------------------------------------------------------------
# front and rear faces
# ----------------------------------------------------------------------------------------------------------------
front_controls = [
    {'id': 'front.mic2_in', 'name': 'Mic 2 input, 6.35 mm TRS', 'type': 'socket', 'manual_ref': '55', 'x': 119.8, 'z': 22.4, 'dia': 8.6, 'style': 'jack_6_35 black', 'label': 'MIC 2 (TRS)'},
    {'id': 'front.cf_curve', 'name': 'Crossfader curve', 'type': 'knob', 'manual_ref': '56', 'x': 140.1, 'z': 22.4, 'dia': 9.0, 'protrude': 11.0, 'style': 'knob_pointer', 'label': 'CF CURVE',
     'notes': 'stands 11.9 mm proud of the front (top drawing shows it to y 386.2); part of the published 391 mm depth'},
    {'id': 'front.phones_3_5', 'name': 'Headphones, 3.5 mm', 'type': 'socket', 'manual_ref': '57', 'x': 512.9, 'z': 22.4, 'dia': 6.5, 'protrude': 0.8, 'style': 'jack_3_5', 'label': 'headphones icon', 'print_label': False},
    {'id': 'front.phones_6_35', 'name': 'Headphones, 6.35 mm', 'type': 'socket', 'manual_ref': '57', 'x': 530.8, 'z': 22.4, 'dia': 10.0, 'style': 'jack_6_35 black', 'label': 'headphones icon', 'print_label': False},
]
for c in front_controls:
    c.update({'surface': 'front', 'conf': {'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 0.6, 'size': 0.6}}, 'src': RAST + ' (front elevation raster, 2.966 px/mm)'})
front = {'size_mm': [W, 47.55], 'controls': front_controls,
         'extras': [{'id': 'front.screw_1', 'kind': 'screw', 'x': 107.0, 'z': 22.4, 'dia': 4.7}, {'id': 'front.screw_2', 'kind': 'screw', 'x': 152.9, 'z': 22.4, 'dia': 4.7}],
         'prints': [{'kind': 'brand_mark', 'rect_xz': [203.0, 19.6, 278.0, 30.7], 'note': 'maker logo on the front face'},
                    {'kind': 'brand_mark', 'rect_xz': [435.0, 19.6, 478.0, 30.7], 'note': 'model wordmark on the front face'},
                    {'kind': 'printed_line', 'rect_xz': [0.0, 42.35, W, 42.65], 'color': '#060607', 'note': 'lower edge of the 5 mm top-plate band'},
                    {'kind': 'printed_box', 'rect_xz': [113.0, 28.4, 127.0, 30.4], 'color': BAR, 'text': 'MIC 2 (TRS)', 'text_color': BAR_TXT},
                    {'kind': 'printed_box', 'rect_xz': [133.5, 28.4, 146.7, 30.4], 'color': BAR, 'text': 'CF CURVE', 'text_color': BAR_TXT}],
         'src': RAST}
rear_raw = [
    ('rear.kensington', 'Kensington lock', 'socket', '75', 63.7, 26.6, {'w': 2.7, 'hgt': 6.1, 'style': 'kensington'}),
    ('rear.master1_r', 'Master out 1 R (XLR balanced)', 'socket', '74', 104.0, 27.5, {'dia': 21.0, 'style': 'xlr_male'}),
    ('rear.master1_l', 'Master out 1 L (XLR balanced)', 'socket', '74', 138.0, 27.5, {'dia': 21.0, 'style': 'xlr_male'}),
    ('rear.master2_r', 'Master out 2 R (RCA)', 'socket', '73', 170.7, 22.9, {'dia': 12.3, 'style': 'rca_red'}),
    ('rear.master2_l', 'Master out 2 L (RCA)', 'socket', '73', 185.9, 22.9, {'dia': 12.3, 'style': 'rca_white'}),
    ('rear.booth_r', 'Booth out R (6.35 mm TRS)', 'socket', '72', 205.8, 21.4, {'dia': 11.0, 'style': 'jack_6_35 black'}),
    ('rear.booth_l', 'Booth out L (6.35 mm TRS)', 'socket', '72', 221.6, 21.4, {'dia': 11.0, 'style': 'jack_6_35 black'}),
    ('rear.ch4_r', 'Line in channel 4 R (RCA)', 'socket', '71', 241.2, 23.1, {'dia': 12.3, 'style': 'rca_red'}),
    ('rear.ch4_l', 'Line in channel 4 L (RCA)', 'socket', '71', 256.4, 23.1, {'dia': 12.3, 'style': 'rca_white'}),
    ('rear.ch2_r', 'Phono / line in channel 2 R (RCA)', 'socket', '70', 276.3, 23.1, {'dia': 12.3, 'style': 'rca_red'}),
    ('rear.ch2_l', 'Phono / line in channel 2 L (RCA)', 'socket', '70', 291.4, 23.1, {'dia': 12.3, 'style': 'rca_white'}),
    ('rear.ch2_switch', 'Phono / line switch channel 2', 'switch', '69', 309.0, 22.0, {'w': 4.5, 'hgt': 8.5, 'protrude': 4.0, 'shape': 'slide', 'style': 'slide', 'positions': 2}),
    ('rear.gnd', 'Ground screw', 'terminal', '68', 328.2, 20.1, {'dia': 8.0, 'protrude': 6.0, 'style': 'ground'}),
    ('rear.ch1_switch', 'Phono / line switch channel 1', 'switch', '67', 348.0, 22.0, {'w': 4.5, 'hgt': 8.5, 'protrude': 4.0, 'shape': 'slide', 'style': 'slide', 'positions': 2}),
    ('rear.ch1_r', 'Phono / line in channel 1 R (RCA)', 'socket', '66', 365.2, 23.1, {'dia': 12.3, 'style': 'rca_red'}),
    ('rear.ch1_l', 'Phono / line in channel 1 L (RCA)', 'socket', '66', 380.4, 23.1, {'dia': 12.3, 'style': 'rca_white'}),
    ('rear.ch3_r', 'Line in channel 3 R (RCA)', 'socket', '65', 400.3, 23.1, {'dia': 12.3, 'style': 'rca_red'}),
    ('rear.ch3_l', 'Line in channel 3 L (RCA)', 'socket', '65', 415.1, 23.1, {'dia': 12.3, 'style': 'rca_white'}),
    ('rear.usb_b_port_b', 'USB-B port B (computer 2)', 'socket', '64', 438.6, 20.4, {'w': 12.0, 'hgt': 11.0, 'style': 'usb_b'}),
    ('rear.usb_b_port_a', 'USB-B port A (computer 1)', 'socket', '63', 461.0, 20.4, {'w': 12.0, 'hgt': 11.0, 'style': 'usb_b'}),
    ('rear.usb_switch', 'USB-in switch (USB-C / USB-B port B)', 'switch', '62', 484.4, 19.2, {'w': 10.1, 'hgt': 5.4, 'protrude': 3.0, 'shape': 'slide', 'style': 'slide', 'positions': 2}),
    ('rear.usb_c', 'USB-C (iOS / iPadOS, power delivery)', 'socket', '61', 502.7, 15.0, {'w': 9.0, 'hgt': 3.3, 'style': 'usb_c'}),
    ('rear.power', 'Power on / off', 'switch', '60', 522.5, 21.2, {'w': 11.5, 'hgt': 8.8, 'protrude': 3.0, 'shape': 'rocker', 'style': 'slide_rocker'}),
    ('rear.dc_in', 'PSU input (12 V / 3 A)', 'socket', '59', 549.3, 20.4, {'dia': 9.0, 'style': 'dc'}),
    ('rear.mic1_in', 'Mic 1 input, XLR / 6.35 mm TRS combo', 'socket', '58', 608.4, 25.8, {'dia': 21.8, 'style': 'combo'}),
]
rear_controls = []
for id_, nm, tp, ref, xr, z, extra in rear_raw:
    c = {'id': id_, 'name': nm, 'type': tp, 'manual_ref': ref, 'x': MX(xr), 'x_rear_view': xr, 'z': z}
    c.update(extra)
    c.update({'surface': 'rear', 'conf': {'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 0.8, 'size': 0.8}}, 'src': RAST + ' (rear elevation raster, stored upside down; 2.966 px/mm)'})
    rear_controls.append(c)
rear = {'size_mm': [W, 47.55], 'controls': rear_controls,
        'extras': [{'id': 'rear.cable_hook', 'kind': 'cable_hook', 'name': 'PSU cable hook (strain relief)', 'x': MX(571.4), 'x_rear_view': 571.4, 'z': 22.2, 'w': 6.0, 'hgt': 9.0, 'protrude': 5.0,
                    'conf': {'pos': 'photo', 'size': 'est'}, 'src': RAST}],
        'prints': [{'kind': 'brand_mark', 'rect_xz_rear_view': [25.0, 14.0, 75.0, 36.0], 'note': 'logos and the rating text near the Kensington slot'},
                   {'kind': 'brand_mark', 'rect_xz_rear_view': [625.0, 14.0, 640.0, 36.0], 'note': 'UKCA / EAC / FC marks'},
                   {'kind': 'printed_line', 'rect_xz': [0.0, 42.35, W, 42.65], 'color': '#060607'}],
        'src': RAST}

# ----------------------------------------------------------------------------------------------------------------
# assemble
# ----------------------------------------------------------------------------------------------------------------
for c in controls:
    c.setdefault('surface', 'top')
    if 'conf' not in c:
        c['conf'] = conf()

def v(val, c, src, note=None):
    o = {'v': val, 'c': c, 'src': src}
    if note:
        o['note'] = note
    return o

dossier = {
    'schema_version': '1.1',
    'id': 'reloop-mixon-8-pro',
    'generated': datetime.date(2026, 12, 18).isoformat(),
    'identity': {
        'brand': 'Reloop', 'model': 'Mixon 8 Pro', 'maker': 'Reloop (Global Distribution GmbH & Co. KG, Muenster, Germany)', 'category': 'controller',
        'decks': 4, 'mixer_channels': 4, 'year_released': v(2022, 'mem', 'batches/batch-05/devices.json', 'release year from the batch entry; no saved page states it (the saved maker news article carries no year)'),
        'item_no': v('244789', 'pub', MAN, 'item number in the manual file names (244789_Reloop_IM)'),
        'naming': 'Show as "in the style of a 4-channel DJ controller"; never as the maker\'s or as affiliated.',
        'sibling': 'successor to the Mixon 4 (maker page); same maker as the Reloop Ready (reloop-ready/)'},
    'coordinate_system': {
        'units': 'mm', 'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ',
        'front': 'x as on top (from the unit\'s left), z up from the desk', 'rear': 'x in the unit frame; x_rear_view from the viewer\'s left looking at the back; z up from the desk',
        'heights': 'h is height above the top face; the top face is 47.55 mm above the desk',
        'note': 'The top face is 657 x 374.33 mm; the published 391 mm depth includes the crossfader-curve knob on the front (11.9 mm) and the rear sockets (about 4.8 mm).'},
    'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party', 'drw': 'measured on the maker\'s to-scale vector drawing (firmware-update PDF page 1), scaled so the body width is the published 657 mm',
                        'photo': 'measured on a maker render or a raster elevation scaled by a published size', 'est': 'estimate', 'mem': 'model memory, not checked'},
    'body': {
        'published': {
            'width_mm': v(657, 'pub', PAGE), 'depth_mm': v(391, 'pub', PAGE), 'height_mm': v(68, 'pub', PAGE), 'weight_kg': v(5.7, 'pub', PAGE),
            'conflicts': [
                'Depth: 391 mm published; the top face measures 374.33 mm on the drawing. The difference is the crossfader-curve knob (to y 386.2) and the rear sockets: the published size is overall, the body is 374.3.',
                'Jog: maker "metal surface (149mm)"; bonedo "knapp 150 mm" and "149 mm"; Home DJ Studio 5.85 in (149 mm). Drawing: rim 152.7 mm at the panel, 132.6 mm at its top, metal platter 126.3 mm. The 149 figure matches none of the drawn circles exactly; the raster front view gives 148.4 at the rim base.',
                'Pads 30 x 30 mm (maker, bonedo): drawn outlines 29.0 and 30.6 mm bracket it.',
                'Docking slot 320 x 9 mm (maker): drawn opening 321.0 mm long, groove about 9 mm.',
                'Weight 5.7 kg everywhere; 12.56 lb on Home DJ Studio (= 5.7 kg).'],
            'drawing_scale': 'firmware-update PDF page 1: 1.87623 mm per pt (outer width 350.17 pt = 657 mm)'},
        'measured': {
            'top_face_width_mm': v(657.0, 'pub', DRW, 'the drawing is scaled so this equals the published width'),
            'top_face_depth_mm': v(374.33, 'drw', DRW),
            'top_face_above_desk_mm': v(47.55, 'photo', RAST, 'manual raster front elevation, 2.966 px/mm (657 mm = 1949 px)'),
            'overall_height_mm': v(68.1, 'photo', RAST, 'to the mixer knob tops; published 68'),
            'overall_depth_mm': v(391, 'pub', PAGE, 'top face 374.33 + crossfader-curve knob 11.9 + rear sockets about 4.8'),
            'top_plate_band_mm': {'z0': 42.5, 'z1': 47.55, 'c': 'photo', 'src': RAST, 'note': 'a 5 mm band below the top face shows on the front and rear elevations'},
            'front_outline_xz': {'v': [[0, 47.55], [0, 20.8], [25.5, 7.4], [229.0, 7.4], [232.0, 10.1], [425.0, 10.1], [428.0, 7.4], [631.5, 7.4], [657, 20.8], [657, 47.55]],
                                 'c': 'photo', 'src': RAST, 'note': 'shell seen from the front: chamfered lower corners, a 2.7 mm step up under the mixer'},
            'plinth_outline_xz': {'v': [[2.0, 20.0], [2.0, 12.6], [24.0, 2.4], [229.0, 2.4], [232.0, 5.4], [425.0, 5.4], [428.0, 2.4], [633.0, 2.4], [655.0, 12.6], [655.0, 20.0]],
                                  'c': 'photo', 'src': RAST, 'note': 'base tray below the shell, set back from the faces (inset estimated 4 mm)', 'inset_y_mm': 4.0},
            'foot_height_mm': v(2.4, 'photo', RAST)},
        'silhouette_top': {'shape': 'rectangle with small corner radii', 'corner_radius_mm': v(2.0, 'est', SER), 'outline_mm': [[0, 0], [W, 0], [W, D], [0, D]],
                           'extras': 'crossfader-curve knob sticks 11.9 mm out of the front; rear sockets about 4.8 mm out of the rear'},
        'modules': [
            {'id': 'deck_left', 'rect': [0, 0, 218.0, D], 'color': '#2c2d2e', 'note': 'gun-metal grey metal deck plate (left edge of the mixer plate at x 218 on the render and bonedo_05)'},
            {'id': 'mixer', 'rect': [218.0, 0, 439.0, D], 'color': '#0e0e0f', 'note': 'black mixer plate'},
            {'id': 'deck_right', 'rect': [439.0, 0, W, D], 'color': '#2c2d2e', 'note': 'right deck plate, mirror of the left'}],
        'seams': [{'x': 218.0, 'y0': 3.2, 'y1': D - 1.9, 'width_mm': 0.5, 'c': 'photo', 'src': SER, 'note': 'deck plate / mixer plate joint'},
                  {'x': 439.0, 'y0': 3.2, 'y1': D - 1.9, 'width_mm': 0.5, 'c': 'photo', 'src': SER}],
        'end_caps': None,
        'front_fascia': {'print': 'maker logo left of centre and model wordmark right of centre on the front face (brand_mark zones)', 'controls': ['front.mic2_in', 'front.cf_curve', 'front.phones_3_5', 'front.phones_6_35']},
        'feet': {'count': 4, 'shape': 'rubber strips', 'size_mm': v([30.0, 12.0], 'est', RAST, 'width 30 mm on the front and rear elevations; depth not visible anywhere (estimate 12)'),
                 'height_mm': v(2.4, 'photo', RAST), 'centres_mm': [{'x': 101.5, 'y': 30.0}, {'x': 555.6, 'y': 30.0}, {'x': 101.5, 'y': 344.0}, {'x': 555.6, 'y': 344.0}],
                 'conf': {'pos': 'est', 'tol_mm': {'pos': 15}}, 'note': 'x from the elevations (photo); y unknown (no underside view), estimated'},
        'underside': {'note': 'no underside photo or drawing found', 'c': None},
        'side_insets': [],
        'top_plate_finish': 'screwed metal plates (bonedo); deck plates gun-metal grey, mixer plate black; white and light grey legends, light grey label bars with dark text',
        'engine': {'body_color': '#121213', 'face_color': '#141415', 'top_color': '#2c2d2e', 'legend_color': LEG, 'legend_dim_color': '#c3c5c9',
                   'top_roughness': 0.5, 'top_metalness': 0.3, 'body_roughness': 0.7}},
    'materials': [
        {'part': 'housing (shell and base)', 'material': v('plastic', '3p', BON, 'bonedo: "Ansonsten besteht das Gehaeuse aus Plastik"'), 'finish': 'black', 'color': '#121213'},
        {'part': 'top plates', 'material': v('metal, screwed on', '3p', BON, 'bonedo: "Das verschraubte Faceplate ... aus recht kratzfestem Metall"; maker: "metal panels"'),
         'finish': 'deck plates gun-metal grey satin, mixer plate black', 'color': '#2c2d2e', 'color_mixer': '#0e0e0f', 'src': B05},
        {'part': 'jog platter', 'material': v('metal ("gun metal platters")', 'pub', PAGE), 'finish': 'fine circular brushing, mid grey', 'color': '#6d6e70'},
        {'part': 'jog rim', 'material': v('plastic', 'est', B05), 'finish': 'black gloss, 18 oval finger dimples', 'color': '#0e0e0f'},
        {'part': 'transport keys (CUE, PLAY)', 'material': v('metal ("metallic-touch transport buttons")', 'pub', PAGE, 'bonedo: "Transporttasten aus Metall"'),
         'finish': 'dark brushed face in a light grey lit frame', 'color': '#2a2b2d'},
        {'part': 'performance pads', 'material': v('rubber, velocity sensitive, RGB backlit', 'pub', PAGE), 'finish': 'matte, frosted white when unlit', 'color': '#e2e4e4'},
        {'part': 'keys', 'material': v('translucent plastic caps', 'est', B05), 'finish': 'smoked dark face, light grey frame, white legend (all lit when powered)', 'color': '#232426'},
        {'part': 'knobs', 'material': v('plastic, rubberised grip', 'est', B05), 'finish': 'black, white pointer line', 'color': '#161618'},
        {'part': 'fader caps', 'material': v('plastic', 'est', B05), 'finish': 'black, white index line, maker icon on the front', 'color': '#141416'},
        {'part': 'browse ring', 'material': v('metal-look ring', 'est', SER), 'finish': 'polished, printed ENTER / BROWSE', 'color': '#c9cbce'}],
    'specs': {
        'software': [v('Serato DJ Pro (plug and play, unlocked)', 'pub', PAGE), v('Algoriddim djay Pro (Mac, Windows, iOS, iPadOS)', 'pub', PAGE),
                     v('VirtualDJ (mapping documented by VirtualDJ)', '3p', 'raw/pages/www_virtualdj_com_manuals_hardware_reloop_mixon8pro_index_html.txt')],
        'decks': 4, 'channels': 4,
        'pads': v('16 RGB pads, 8 per player, 30 x 30 mm, velocity sensitive', 'pub', PAGE),
        'pad_modes': v('8 per software: hot cue, loop roll, saved loop, sampler; second level pitch play, saved flip, slicer, scratch bank (Serato) / touch FX, neural mix (djay)', 'pub', MAN),
        'jog': {'touch': 'touch-sensitive metal platter', 'diameter_mm': [v(149, 'pub', PAGE, '"metal surface (149mm)"'), v(152.7, 'drw', DRW, 'rim at the panel; 132.6 at its top; platter 126.3'),
                                                                          v(150, '3p', BON, '"knapp 150 mm"')],
                'display': v('round colour display in each jog: deck, time, BPM, pitch, pitch range, position ring, rotating marker', 'pub', MAN), 'display_dia_mm': v(55, '3p', BON)},
        'faders': {'channel_mm': v(45, '3p', BON, 'also 45.0 mm on the drawing'), 'crossfader_mm': v(45.1, 'drw', DRW, 'travel on the drawing; no published figure'),
                   'pitch_mm': v(100, 'pub', PAGE), 'type': v('Ultra-Glide cross and line faders', 'pub', PAGE)},
        'fx': v('2 FX units (3 slots + beats/param each), 4 FX paddles (ON latch / HOLD momentary), per-channel LPF/HPF filter', 'pub', PAGE),
        'mixer': v('stand-alone 4-channel mixer: 2 phono/line and 2 line inputs, 2 mic inputs routed to channels 3 and 4', 'pub', PAGE),
        'audio': {'interface': v('dual USB audio interface, 24-bit', 'pub', PAGE),
                  'master_balanced': v('rated +4 dBu (volume at 2 o\'clock), max +14 dBu, THD < 0.01 %, SNR > 85 dB', 'pub', MAN),
                  'master_unbalanced': v('rated +6 dBV, max +16 dBV, THD < 0.01 %, SNR > 85 dB', 'pub', MAN),
                  'booth': v('rated +4 dBu, max +14 dBu, THD < 0.01 %', 'pub', MAN), 'line_input': v('0 dBV', 'pub', MAN)},
        'power': v('external PSU 12 V / 3 A with grounding', 'pub', MAN),
        'usb': v('USB-B port A, USB-B port B / USB-C (switch), USB-C supports iOS / iPadOS devices with power delivery', 'pub', PAGE),
        'midi': v('class-compliant USB MIDI (no published MIDI chart found)', 'est', None),
        'box_contents': v('controller, manual, USB-A to USB-B cable, power supply 12 V / 3 A', 'pub', MAN),
        'price': [v('EUR 1299 list at test time', '3p', BON), v('USD 999 / GBP 1099 / EUR 998', '3p', 'raw/pages/ddjt_review.txt')],
        'docking_station': v('320 x 9 mm slot for tablets up to 12.9 in', 'pub', PAGE)},
    'io': [
        {'panel': 'rear', 'id': 'rear.master1', 'type': 'xlr_male', 'role': 'Master out 1, balanced', 'count': 2},
        {'panel': 'rear', 'id': 'rear.master2', 'type': 'rca', 'role': 'Master out 2, unbalanced', 'count': 2},
        {'panel': 'rear', 'id': 'rear.booth', 'type': 'jack_6_35_trs', 'role': 'Booth out', 'count': 2},
        {'panel': 'rear', 'id': 'rear.ch1_ch2', 'type': 'rca', 'role': 'Phono / line in, channels 1 and 2 (with phono/line switches)', 'count': 4},
        {'panel': 'rear', 'id': 'rear.ch3_ch4', 'type': 'rca', 'role': 'Line in, channels 3 and 4', 'count': 4},
        {'panel': 'rear', 'id': 'rear.gnd', 'type': 'ground', 'role': 'Ground screw', 'count': 1},
        {'panel': 'rear', 'id': 'rear.usb_b', 'type': 'usb_b', 'role': 'USB-B port A and port B (computers 1 and 2)', 'count': 2},
        {'panel': 'rear', 'id': 'rear.usb_c', 'type': 'usb_c', 'role': 'USB-C for iOS / iPadOS (shares port B through the USB-in switch)', 'count': 1},
        {'panel': 'rear', 'id': 'rear.mic1_in', 'type': 'combo', 'role': 'Mic 1 in, XLR / 6.35 mm TRS', 'count': 1},
        {'panel': 'rear', 'id': 'rear.dc_in', 'type': 'dc', 'role': 'PSU 12 V / 3 A', 'count': 1},
        {'panel': 'rear', 'id': 'rear.power', 'type': 'switch', 'role': 'Power on / off', 'count': 1},
        {'panel': 'rear', 'id': 'rear.kensington', 'type': 'kensington', 'role': 'Kensington lock', 'count': 1},
        {'panel': 'front', 'id': 'front.mic2_in', 'type': 'jack_6_35_trs', 'role': 'Mic 2 in', 'count': 1},
        {'panel': 'front', 'id': 'front.phones', 'type': 'jack_6_35 + jack_3_5', 'role': 'Headphones', 'count': 2}],
    'top_panel': {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': prints, 'wells': wells,
                  'print_source': 'legends placed from the drawing\'s label bars and text positions; colours from the Serato render and bonedo_05; brand_mark zones left blank'},
    'left_panel': {'size_mm': [D, 47.55], 'controls': [], 'prints': [], 'note': 'plain black end face; its lower edge follows the chamfer in body.measured.front_outline_xz (no end view found; bonedo_07 is a low 3/4 view)'},
    'right_panel': {'size_mm': [D, 47.55], 'controls': [], 'prints': [], 'note': 'plain, as the left end'},
    'front_panel': front,
    'rear_panel': rear,
    'internals': {'known': ['External 12 V / 3 A PSU; stand-alone mixer works without a computer (maker).', 'Dual USB audio interface, 24-bit (maker).',
                            'Jog displays and touch platters (maker); jogs are not tension adjustable (bonedo, Home DJ Studio).'],
                  'not_known': ['boards, chips, fader and pot part numbers', 'what is under the plates', 'display panel type'],
                  'note': 'No teardown, service manual or spare-part photos were found (raw/NOT-FOUND.md).'},
    'models_3d': {'exact': None, 'nearest': [], 'searched': ['Sketchfab API ("reloop mixon", "mixon 8 pro": 0 results)', 'GrabCAD (no Mixon hit)', 'CGTrader (empty / JS)'],
                  'technique_refs': 'see /mnt/project-files/gear-builder/refs3d/TECHNIQUES.md'},
    'reference_files': [],
    'reference_links': [],
    'gaps': [
        'No underside view: feet depth positions and the label are estimates.',
        'No left or right end view; end faces are assumed plain.',
        'The vector drawing lacks many straight segments on the right deck lower area; the right deck was mirrored from the left and checked on what remains (label bars, arcs, circles).',
        'Key, pad and knob heights are estimates except where the raster front elevation shows them (mixer knobs 20.55, FX knobs 17.55, jog 13.85, pitch cap 11.15).',
        'Jog diameter: published 149 mm vs drawn 152.7 / 132.6 / 126.3 mm circles; recorded side by side.',
        'Rear socket positions come from the raster rear elevation (about 0.8 mm tolerance); small switch sizes are approximate.',
        'A 7.5 x 5 mm rectangle on each jog platter in the drawing does not show in any photo (left out of the model).',
        'Dotted print fields, channel dividers and a few label positions were placed from the Serato render (photo), not the drawing.',
        'No MIDI implementation chart from the maker.'],
}

# reference files and links from raw/sources.json
src = json.load(open('raw/sources.json'))
for e in src:
    if e.get('file'):
        dossier['reference_files'].append({k: e.get(k) for k in ('file', 'url', 'page_url', 'kind', 'view', 'source_type', 'owner', 'pixels', 'notes')})
    else:
        dossier['reference_links'].append({k: e.get(k) for k in ('url', 'page_url', 'kind', 'owner', 'notes')})
dossier['reference_files'].append({'file': 'work/', 'kind': 'work', 'notes': 'our own measurement dumps (vector JSON, circle list, manual text)'})

out = sys.argv[1] if len(sys.argv) > 1 else 'dossier.json'
json.dump(dossier, open(out, 'w'), indent=1, ensure_ascii=False)
n = len(controls)
from collections import Counter
print('controls', n, Counter(c['section'] for c in controls), 'prints', len(prints), 'wells', len(wells))
