"""Write ../dossier.json for the 2-deck controller in this folder (schema v1.1).

All top-panel positions are millimetres measured on the partner's straight-down render
raw/diagrams/serato_top-down-flat-xl.jpg (tag `photo`), scaled by the published 542 mm body width and
corrected for the render's perspective (tools/measure_top.py -> work/top_mm.json, plus grid reads made by eye on
tools/gridcrop2.py crops). Front and rear faces come from the Thomann square-on photos 15197068 / 15197078
(785 px = 542 mm). Heights come from the feet-extended front photo 15207645 and the Serato front render.
usage: python3 -I tools/make_dossier.py
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
TOPSRC = 'raw/diagrams/serato_top-down-flat-xl.jpg'
MAN = 'raw/manuals/DJControl_Inpulse_500_User_Manual_EN.pdf'
FRONTSRC = 'raw/photos-retailer/thomann_15197068_800.jpg'
REARSRC = 'raw/photos-retailer/thomann_15197078_800.jpg'
HSRC = 'raw/photos-retailer/thomann_15207645_800.jpg; raw/photos-other/serato_front-xl.jpg'
W, D = 542.0, 289.0
TOP_Z = 46.2          # top face above the desk, feet folded
DXR = 357.1           # right deck = left deck moved right (not mirrored); measured on jog, pads, SHIFT, SYNC


def V(v, c, src, note=None):
    o = {'v': v, 'c': c, 'src': src}
    if note: o['note'] = note
    return o


def conf(pos='photo', size='photo', h='photo', tp=0.6, ts=0.6, th=1.5):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}


controls = []


def add(c, **kw):
    c.update(kw); c.setdefault('surface', 'top'); c.setdefault('src', TOPSRC); controls.append(c); return c


KEY_GREY = '#2b2c30'
# ------------------------------------------------------------------ decks
DECK = {
    'deck_left': dict(n=1, vinyl=(25.2, 15.4), slip=(46.2, 15.4), quant=(67.2, 15.4), jog=(92.5, 104.4), autoloop=(22.4, 178.9),
                      loop_in=(17.8, 198.0), loop_out=(31.8, 197.9), sync=(156.7, 188.9), shift=(24.7, 218.5),
                      modes=[(54.5, 218.6), (79.6, 218.6), (104.4, 218.6), (129.5, 218.6)], cue=(25.2, 240.6), play=(25.2, 265.3),
                      pads_x=[55.0, 80.1, 104.8, 129.8], pads_y=[240.6, 265.6], pitch_x=156.5, pitch_cap_y=245.8),
    'deck_right': dict(n=2, vinyl=(380.6, 15.1), slip=(401.5, 15.4), quant=(422.4, 15.4), jog=(449.3, 104.3), autoloop=(382.9, 178.6),
                       loop_in=(375.1, 198.3), loop_out=(389.4, 198.3), sync=(513.9, 189.0), shift=(381.9, 219.0),
                       modes=[(412.2, 218.8), (437.4, 218.8), (462.4, 218.6), (487.3, 218.6)], cue=(382.4, 241.0), play=(382.2, 266.0),
                       pads_x=[411.9, 436.8, 461.9, 486.9], pads_y=[240.9, 265.9], pitch_x=513.4, pitch_cap_y=245.5),
}
PAD_COL = ['#2f5bff', '#28d8f0', '#26e05a', '#7cf08a', '#ff2a3a', '#ff6fd8', '#ff9a3a', '#ffe36a']
MODE_NAMES = [('HOT CUE', 'MODE 5'), ('LOOP', 'MODE 6'), ('SLICER', 'MODE 7'), ('SAMPLER', 'MODE 8')]
for sec, P in DECK.items():
    n = P['n']; R = sec == 'deck_right'
    note_r = 'right deck measured on its own in the render' if R else None
    def key(k, xy, w, d, name, cap, sub=None, ref='5', fn=None, shift=None, corner_mark=False, c_=None):
        o = add({'id': f'{sec}.{k}', 'section': sec, 'type': 'button', 'name': name, 'manual_ref': ref, 'x': xy[0], 'y': xy[1],
                 'w': w, 'd': d, 'h': 2.0, 'shape': 'rounded_rect', 'style': 'key_text', 'cap_color': KEY_GREY, 'cap_text': cap,
                 'cap_text_lit': False, 'light': 'white legend backlight', 'corner_r': 1.0},
                conf=c_ or conf(th=1.0))
        if sub: o['sublabel'] = sub
        if fn: o['function'] = fn
        if shift: o['shift_fn'] = shift
        if corner_mark: o['cap_mark'] = 'small white triangle in the lower-right corner (has a Shift function)'
        return o
    key('vinyl', P['vinyl'], 17.0, 8.0, 'Vinyl (scratch) mode', 'VINYL', fn='jog top touch scratches (vinyl mode) or bends', shift='per software', corner_mark=True)
    key('slip', P['slip'], 17.0, 8.0, 'Slip mode', 'SLIP', fn='slip mode on/off', corner_mark=True)
    key('quant', P['quant'], 17.0, 8.0, 'Quantize', 'QUANT', fn='quantize on/off', shift='change the tempo fader range (8 / 16 / 50 %)', corner_mark=True,
        c_=conf(pos='est', th=1.0) if R else None)
    if R: controls[-1]['note'] = 'x taken from the SLIP key plus the 21.0 mm key pitch (the render key edge is lost in a reflection)'
    jx, jy = P['jog']
    add({'id': f'{sec}.jog', 'section': sec, 'type': 'jog_wheel', 'name': f'Jog wheel, deck {n} (capacitive touch top)', 'manual_ref': '14',
         'x': jx, 'y': jy, 'dia': 141.0, 'top_dia': 117.0, 'h': 13.0, 'ring_outer_dia': 158.3, 'shape': 'round',
         'style': 'jog_scalloped_cone', 'scallops': 24, 'scallop_len_mm': 12.0, 'top_finish': 'satin', 'rim_color': '#1a1a1c',
         'top_ring': {'inner_dia': 115.6, 'outer_dia': 117.4, 'color': '#d8d9dc'},
         'centre_print': {'ring_dia': 49.5, 'ring_color': '#cfd0d3', 'centre_cap_dia': 13.0, 'logo': 'maker jog logo on the centre cap (brand_mark, not drawn)'},
         'centre_cap_dia': 13.0, 'centre_cap_color': '#3a3b3e',
         'touch': 'capacitive top', 'top_surface': 'black satin plastic with a thin white ring at the edge and a second thin ring 49.5 mm across',
         'edge': 'faceted cone: about 24 angled facets run from the 141 mm base up to the 117 mm top',
         'profile': 'platter 141 mm at the panel, 117 mm flat top 13 mm above the panel; a silver bevel ring 141-158.3 mm sits round it on the panel',
         'function': 'touch top: scratch / hold; edge: pitch bend; red arrow guides light for beat alignment', 'shift_fn': 'beatjump (fast move)',
         'conf': {'pos': 'photo', 'size': 'photo', 'h': 'photo', 'tol_mm': {'pos': 0.8, 'size': 1.0, 'h': 1.5}},
         'size_checks': 'base 140.9 / 141.9 mm (render) vs 14 cm maker, 140 mm Digital DJ Tips and bonedo; top 117.0 / 117.4 mm vs 115 mm (Digital DJ Tips) and "a good 120 mm" (bonedo)'})
    add({'id': f'{sec}.autoloop', 'section': sec, 'type': 'encoder', 'name': 'Loop size encoder (push: reloop / exit)', 'manual_ref': '4',
         'x': P['autoloop'][0], 'y': P['autoloop'][1], 'dia': 10.0, 'ring_dia': 14.5, 'h': 13.0, 'shape': 'round', 'style': 'encoder_small_silver_ring',
         'label': None, 'sublabel': 'AUTOLOOP', 'function': 'turn: loop size; push: autoloop on / off (reloop)'},
        conf=conf(h='photo', th=1.5))
    key('loop_in', P['loop_in'], 10.0, 8.0, 'Loop In', 'IN', ref='4', fn='set loop start', shift='4 BEAT (per software)', sub='4BEAT', corner_mark=True)
    key('loop_out', P['loop_out'], 10.0, 8.0, 'Loop Out', 'OUT', ref='4', fn='set loop end')
    key('sync', P['sync'], 20.0, 8.0, 'Sync', 'SYNC', ref='3', fn='tempo sync to the other deck')
    key('shift', P['shift'], 24.0, 8.0, 'Shift', 'SHIFT', ref='1', fn='second functions while held')
    for i, (xy, (nm, sh)) in enumerate(zip(P['modes'], MODE_NAMES)):
        key(f'mode_{nm.lower().replace(" ", "")}', xy, 20.0, 8.0, f'Pad mode: {nm.title()} / {sh.title()}', nm, ref='2', sub=sh,
            fn=f'pads in {nm.lower()} mode', shift=f'{sh.lower()}', corner_mark=True)
    add({'id': f'{sec}.cue', 'section': sec, 'type': 'button', 'name': 'Cue', 'manual_ref': '1', 'x': P['cue'][0], 'y': P['cue'][1], 'w': 24.0, 'd': 20.5,
         'h': 2.5, 'shape': 'rounded_rect', 'style': 'framed', 'light': '#ff4a1a', 'cap_text': 'CUE', 'corner_r': 1.2,
         'function': 'cue point', 'conf': conf(th=1.0)})
    add({'id': f'{sec}.play', 'section': sec, 'type': 'button', 'name': 'Play / Pause', 'manual_ref': '1', 'x': P['play'][0], 'y': P['play'][1], 'w': 24.0, 'd': 20.5,
         'h': 2.5, 'shape': 'rounded_rect', 'style': 'framed_icon', 'light': '#22e05a', 'cap_icon': 'play_pause', 'corner_r': 1.2,
         'function': 'play / pause', 'conf': conf(th=1.0)})
    k = 0
    for yy in P['pads_y']:
        for xx in P['pads_x']:
            add({'id': f'{sec}.pad{k + 1}', 'section': sec, 'type': 'performance_pad', 'name': f'Performance pad {k + 1}', 'manual_ref': '2',
                 'x': xx, 'y': yy, 'w': 21.0, 'd': 21.0, 'h': 2.5, 'corner_r': 1.2, 'shape': 'rounded_rect', 'style': 'pad_rgb', 'light': 'RGB',
                 'photo_color': PAD_COL[k], 'pad_number': k + 1, 'function': 'hot cue / loop / slicer / sampler and modes 5-8',
                 'conf': {'pos': 'photo', 'size': 'photo', 'h': 'photo', 'tol_mm': {'pos': 0.5, 'size': 0.6, 'h': 1.0}}})
            k += 1
    px, cy = P['pitch_x'], P['pitch_cap_y']
    add({'id': f'{sec}.pitch', 'section': sec, 'type': 'pitch_fader', 'name': f'Tempo fader, deck {n}', 'manual_ref': '3', 'x': px, 'y': cy,
         'slot': {'x': px, 'y0': 216.5, 'y1': 277.0, 'w': 3.0}, 'travel_mm': 56.0,
         'cap': {'w': 18.0, 'd': 16.5, 'h': 14.0, 'color': '#1c1d20', 'finish': 'black cap with a chrome top plate and a white index line', 'top_plate': {'color': '#c9cbcf', 't_mm': 0.8}, 'line_color': '#f2f2f4'},
         'scale': {'x0': 148.0 + (px - 156.5), 'x1': 165.5 + (px - 156.5), 'y0': 218.6, 'y1': 274.5, 'ticks': 13, 'pitch_mm': 4.66},
         'h': 14.0, 'shape': 'slot', 'style': 'pitch_silver_cap', 'orientation': 'vertical',
         'function': 'tempo; minus at the top, plus toward the DJ', 'shift_fn': 'move the fader without changing tempo (range shift)',
         'note': 'travel estimated as the printed scale length (55.9 mm); the cap stands at the centre in the render',
         'conf': {'pos': 'photo', 'size': 'photo', 'h': 'photo', 'tol_mm': {'pos': 0.6, 'size': 0.8, 'h': 1.5}}})
    # light guides (LED indicators)
    lx = 172.3 + (px - 156.5)
    for lid, nm, yy, w, d, col in [('tempo_up', 'Tempo guide arrow (up)', 229.8, 3.0, 6.5, '#ff2a2a'), ('tempo_ok', 'Original-tempo LED', 246.0, 6.0, 1.6, '#2de06a'),
                                   ('tempo_down', 'Tempo guide arrow (down)', 263.0, 3.0, 6.5, '#ff2a2a')]:
        add({'id': f'{sec}.{lid}', 'section': sec, 'type': 'led_meter', 'name': nm, 'manual_ref': '3', 'x': lx + (1.4 if lid == 'tempo_ok' else 0), 'y': yy,
             'leds': {'count': 1, 'pitch': 1, 'y0': yy, 'colors': [col], 'lit': 0, 'shape': 'rect' if lid == 'tempo_ok' else 'triangle', 'w': w, 'd': d, 'dia': 1.0,
                      'points': None if lid == 'tempo_ok' else ('up' if lid == 'tempo_up' else 'down')},
             'style': 'indicator' if lid == 'tempo_ok' else 'indicator_triangle', 'light': col, 'function': 'tempo light guide for beatmatching', 'conf': conf(size='photo', h='est', th=0.5)})
    jx0 = jx - 92.5
    for lid, nm, xx in [('phase_fwd', 'Phase guide arrow (forward)', 58.5 + jx0), ('phase_rev', 'Phase guide arrow (reverse)', 124.5 + jx0)]:
        add({'id': f'{sec}.{lid}', 'section': sec, 'type': 'led_meter', 'name': nm, 'manual_ref': '14', 'x': xx, 'y': 183.0,
             'leds': {'count': 1, 'pitch': 1, 'y0': 183.0, 'colors': ['#ff2a2a'], 'lit': 0, 'shape': 'triangle', 'w': 8.0, 'd': 5.0, 'dia': 1.0,
                      'points': 'down-right' if lid == 'phase_fwd' else 'down-left'},
             'style': 'indicator_triangle', 'light': '#ff2a2a', 'cap_color_unlit': '#e8e8ea',
             'function': 'phase light guide: shows which way to turn the jog to align beats', 'conf': conf(size='photo', h='est', th=0.5)})

# ------------------------------------------------------------------ mixer
def knob(id_, x, y, name, ref, sub, fn, dia=14.5, h=19.0, style='knob_pointer', **kw):
    o = add({'id': id_, 'section': 'mixer', 'type': 'knob', 'name': name, 'manual_ref': ref, 'x': x, 'y': y, 'dia': dia, 'h': h, 'shape': 'round',
             'style': style, 'sublabel': sub, 'scale': {'ticks': 7, 'gap_mm': 1.4, 'color': '#d6d7da'}, 'top_rim': 'thin chrome bevel round the top edge', 'function': fn,
             'conf': {'pos': 'photo', 'size': 'photo', 'h': 'photo', 'tol_mm': {'pos': 0.7, 'size': 0.8, 'h': 1.5}}})
    o.update(kw); return o


def mkey(id_, x, y, name, ref, fn, cap=None, icon=None, w=20.0, d=8.0, sub=None, light=None, style='key_text'):
    o = add({'id': id_, 'section': 'mixer', 'type': 'button', 'name': name, 'manual_ref': ref, 'x': x, 'y': y, 'w': w, 'd': d, 'h': 2.0,
             'shape': 'rounded_rect', 'style': style, 'cap_color': KEY_GREY, 'cap_text_lit': False, 'corner_r': 1.0,
             'light': light or 'white legend backlight', 'function': fn, 'conf': conf(th=1.0)})
    if cap: o['cap_text'] = cap
    if icon: o['cap_icon'] = icon
    if sub: o['sublabel'] = sub
    return o

mkey('mixer.load_1', 246.5, 13.5, 'Load to deck 1', '6', 'load the selected track on deck 1', cap='LOAD')
mkey('mixer.load_2', 295.5, 13.5, 'Load to deck 2', '6', 'load the selected track on deck 2', cap='LOAD')
add({'id': 'mixer.browse', 'section': 'mixer', 'type': 'encoder', 'name': 'Browse encoder (push) with energy ring', 'manual_ref': '6', 'x': 270.7, 'y': 30.4,
     'dia': 16.0, 'ring_dia': 19.0, 'h': 21.0, 'shape': 'round', 'style': 'encoder_large', 'light': '#ff2433',
     'energy_ring': {'inner_dia': 23.0, 'outer_dia': 30.0, 'color': '#ff2433', 'note': 'backlit ring: master energy (DJUCED) or rhythm (Serato)'},
     'silver_ring': {'inner_dia': 16.5, 'outer_dia': 21.0},
     'side_label': ['ENERGY'], 'sublabel': 'PUSH', 'function': 'turn: browse; push: open / enter',
     'conf': {'pos': 'photo', 'size': 'photo', 'h': 'photo', 'tol_mm': {'pos': 0.7, 'size': 1.0, 'h': 1.5}}})
knob('mixer.gain_1', 229.8, 30.8, 'Gain, deck 1', '7', 'GAIN', 'channel gain', side_label=['-12', '+12'])
knob('mixer.gain_2', 312.0, 30.8, 'Gain, deck 2', '7', 'GAIN', 'channel gain', side_label=['-12', '+12'])
mkey('mixer.assistant', 271.0, 63.0, 'Assistant', '6', 'suggest well-suited tracks (DJUCED)', cap='ASSISTANT')
for band, yy in [('high', 63.1), ('mid', 95.6), ('low', 128.0)]:
    for ch, xx in [(1, 229.8), (2, 312.0)]:
        knob(f'mixer.eq_{band}_{ch}', xx, yy, f'EQ {band}, deck {ch}', '7', band.upper(), f'{band} band', side_label=['-24', '+6'])
add({'id': 'mixer.vu', 'section': 'mixer', 'type': 'led_meter', 'name': 'Channel VU meters 1 and 2 (9 LEDs each)', 'manual_ref': '9', 'x': 270.6, 'y': 105.1,
     'w': 37.0, 'd': 67.5, 'window': {'rect': [252.5, 71.0, 289.5, 138.5]},
     'leds': {'count': 9, 'pitch': 7.03, 'y0': 77.0, 'columns': [256.55, 284.7], 'shape': 'rect', 'w': 1.4, 'd': 5.1, 'lit': 6,
              'colors': ['#ff2a2a', '#ff5a1a', '#ff9a1a', '#22dd66', '#22dd66', '#22dd66', '#22dd66', '#22dd66', '#22dd66'],
              'labels': ['CLIP', '6', '0', '-6', '-12', '-18', '-24', '-30', '-36']},
     'style': 'vu_bars', 'light': 'green / orange / red', 'function': 'channel level', 'conf': conf(h='est', th=0.5)})
for i, (xx, yy) in enumerate([(264.0, 157.5), (278.0, 157.5), (264.0, 171.5), (278.0, 171.5)]):
    mkey(f'mixer.fx{i + 1}', xx, yy, f'FX {i + 1}', '8', 'enable an effect controlled by the filter/FX knobs', cap=f'FX{i + 1}', w=8.5, d=8.5)
    controls[-1]['conf'] = conf(pos='photo', size='photo', h='est', tp=0.8, ts=0.8, th=1.0)
for ch, xx in [(1, 229.8), (2, 312.0)]:
    knob(f'mixer.filter_{ch}', xx, 165.2, f'Filter / FX, deck {ch}', '8', None, 'bipolar filter, or FX depth when an FX key is on', dia=15.0, style='knob_pointer_silver_ring_led',
         ring_dia=22.0, light='#f4f4f6', label='FILTER', side_label=['LOW', 'HIGH'], led_ring='white LED segments round a silver ring')
    controls[-1]['scale'] = None
mkey('mixer.cue_1', 229.0, 192.1, 'Headphone cue, deck 1', '13', 'send deck 1 to the headphones', icon='headphones')
mkey('mixer.beatmatch_guide', 270.9, 191.9, 'Beatmatch Guide', '6', 'switch the tempo and phase light guides on / off', icon='arrow_left',
     sub='BEATMATCH GUIDE', light='#ff2a2a')
controls[-1]['cap_note'] = 'two red arrow LEDs on the cap'
mkey('mixer.cue_2', 312.7, 192.1, 'Headphone cue, deck 2', '13', 'send deck 2 to the headphones', icon='headphones')
for ch, sx, capy in [(1, 228.8, 211.4), (2, 312.7, 230.2)]:
    add({'id': f'mixer.fader_{ch}', 'section': 'mixer', 'type': 'channel_fader', 'name': f'Channel fader {ch}', 'manual_ref': '9', 'x': sx, 'y': capy,
         'slot': {'x': sx, 'y0': 210.0, 'y1': 252.3, 'w': 3.2}, 'travel_mm': 40,
         'cap': {'w': 21.0, 'd': 8.2, 'h': 13.0, 'color': '#1c1d20', 'finish': 'black cap with a chrome top plate and a white index line', 'top_plate': {'color': '#c9cbcf', 't_mm': 0.8}, 'line_color': '#f2f2f4', 'shape': 'flat'},
         'scale': {'x0': sx - 8.8, 'x1': sx + 8.6, 'y0': 212.6, 'y1': 250.0, 'ticks': 9},
         'h': 13.0, 'shape': 'slot', 'style': 'channel_silver_cap', 'orientation': 'vertical', 'function': 'channel volume',
         'note': 'cap position as in the measuring render (deck 1 at the top, deck 2 mid-way); bonedo gives 40 mm line faders',
         'conf': {'pos': 'photo', 'size': 'photo', 'h': 'photo', 'tol_mm': {'pos': 0.7, 'size': 0.8, 'h': 1.5}}})
add({'id': 'mixer.crossfader', 'section': 'mixer', 'type': 'crossfader', 'name': 'Crossfader', 'manual_ref': '9', 'x': 263.0, 'y': 273.3,
     'slot': {'y': 273.3, 'x0': 250.5, 'x1': 292.5, 'w': 3.4}, 'travel_mm': 40,
     'cap': {'w': 7.7, 'd': 24.0, 'h': 13.0, 'color': '#1c1d20', 'finish': 'black narrow cap with a chrome top plate and a white index line', 'top_plate': {'color': '#c9cbcf', 't_mm': 0.8}, 'line_color': '#f2f2f4', 'shape': 'flat'},
     'scale': {'x0': 252.0, 'x1': 289.8, 'y0': 261.0, 'y1': 285.6, 'ticks': 9},
     'h': 13.0, 'shape': 'slot', 'style': 'crossfader_silver_cap', 'orientation': 'horizontal', 'function': 'blend decks 1 and 2',
     'note': 'cap position as in the measuring render (left of centre); bonedo gives a 40 mm crossfader',
     'conf': {'pos': 'photo', 'size': 'photo', 'h': 'photo', 'tol_mm': {'pos': 0.7, 'size': 0.8, 'h': 1.5}}})
add({'id': 'mixer.xfader_curve', 'section': 'mixer', 'type': 'switch', 'name': 'Crossfader curve switch (3 positions)', 'manual_ref': '9', 'x': 270.5, 'y': 250.7,
     'w': 4.0, 'd': 12.0, 'h': 4.0, 'rotation_deg': 90, 'shape': 'slide', 'style': 'slide_3pos', 'position': 1, 'positions': 3,
     'housing': {'rect': [262.5, 245.2, 278.5, 256.2]}, 'label_icons': 'three small curve icons above the slot',
     'function': 'choose one of 3 crossfader curves', 'conf': conf(h='est', th=1.0)})
for id_, yy, nm, sub, fn, kw in [
        ('mic_vol', 47.1, 'Microphone volume', 'MIC VOL.', 'mic level (hardware)', dict(ring_dia=19.5, light='#39e24a', style='knob_pointer_green_halo', ring_note='two-colour VU ring: green signal, red clip')),
        ('mic_high', 79.1, 'Microphone EQ high', 'HIGH', 'mic treble (hardware)', {}),
        ('mic_low', 111.7, 'Microphone EQ low', 'LOW', 'mic bass (hardware)', {}),
        ('aux_vol', 149.3, 'Aux input volume', 'AUX VOL.', 'aux level (hardware)', dict(ring_dia=19.5, light='#39e24a', style='knob_pointer_green_halo', ring_note='two-colour VU ring: green signal, red clip')),
        ('aux_filter', 182.0, 'Aux input filter', 'AUX FILTER', 'aux filter (hardware)', dict(side_label=['LOW', 'HIGH']))]:
    knob(f'mixer.{id_}', 197.1, yy, nm, '10' if id_.startswith('mic') else '11', sub, fn, **kw)
knob('mixer.master_vol', 344.7, 47.1, 'Master volume', '12', 'MASTER VOL.', 'master level (hardware)')
add({'id': 'mixer.master_vu', 'section': 'mixer', 'type': 'led_meter', 'name': 'Master VU meter (5 LEDs x 2)', 'manual_ref': '12', 'x': 345.5, 'y': 91.2,
     'w': 12.0, 'd': 37.5, 'window': {'rect': [339.5, 72.5, 351.5, 110.0]},
     'leds': {'count': 5, 'pitch': 7.04, 'y0': 77.0, 'columns': [341.55, 349.5], 'shape': 'rect', 'w': 1.4, 'd': 5.1, 'lit': 3,
              'colors': ['#ff2a2a', '#ff8a1a', '#22dd66', '#22dd66', '#22dd66'], 'labels': ['CLIP', '6', '0', '-6', '-24']},
     'style': 'vu_bars', 'light': 'green / orange / red', 'function': 'master level', 'conf': conf(h='est', th=0.5)})
mkey('mixer.master_cue', 345.5, 119.3, 'Master cue (headphones)', '13', 'hear the master on the headphones', icon='headphones')
knob('mixer.cue_mix', 344.7, 149.7, 'Headphone cue / master mix', '13', None, 'mix of cue and master in the headphones', side_label=['CUE', 'MASTER'])
knob('mixer.phones_vol', 344.7, 182.0, 'Headphone volume', '13', 'VOL.', 'headphone level (hardware)')

# ------------------------------------------------------------------ prints on the top
G, GL, CY = '#3b3c40', '#d6d7da', '#38c8c0'
prints = []
def pr(**p): prints.append(p); return p
for sec, P in DECK.items():
    dx = P['jog'][0] - 92.5; kx = P['slip'][0] - 46.2; n = P['n']; px = P['pitch_x'] - 156.5
    pr(id=f'{sec}.key_well', kind='printed_frame', rect=[12.0 + kx, 8.0, 79.0 + kx, 23.5], color=G, r=1.2, line_mm=0.5)
    pr(id=f'{sec}.deck_number', kind='printed_text', rect=[148.0 + dx, 13.0, 162.0 + dx, 27.0], text=str(n), text_size=13.0, color='#f2f2f4')
    pr(id=f'{sec}.jog_bezel', kind='recess_ring', centre=list(P['jog']), r0=70.6, r1=79.1, color='#9fa1a5', note='silver bevel ring round the jog (raised slightly, drawn flat)')
    for i in range(12):
        a0 = -91.0 + i * 4.8
        pr(id=f'{sec}.search_dash{i + 1}', kind='printed_arc', centre=list(P['jog']), r=84.5, from_deg=a0, to_deg=a0 + 3.0, line_mm=1.2 + i * 0.12, color='#d6d7da')
    pr(id=f'{sec}.search_text', kind='printed_text', rect=[120.0 + dx, 27.0, 140.0 + dx, 31.0], text='- SEARCH +', text_size=1.8, color=GL)
    pr(id=f'{sec}.beat_section', kind='printed_frame', rect=[5.5 + dx, 162.0, 175.0 + dx, 208.0], color='#26272a', r=0.8, line_mm=0.4,
       note='45 x 170 mm glossy overlay (bonedo); drawn as a thin frame')
    pr(id=f'{sec}.param_box', kind='printed_box', rect=[12.0 + dx, 205.0, 37.0 + dx, 207.5], color='#9a9ca0', text='PARAM', text_color='#111214', text_size=1.6)
    pr(id=f'{sec}.fwd_text', kind='printed_text', rect=[64.0 + dx, 185.0, 76.0 + dx, 188.0], text='FWD +', text_size=1.8, color=GL)
    pr(id=f'{sec}.rev_text', kind='printed_text', rect=[108.0 + dx, 185.0, 120.0 + dx, 188.0], text='REV -', text_size=1.8, color=GL)
    pr(id=f'{sec}.beat_align_scale', kind='printed_lines', x=[82.0 + dx, 86.0 + dx, 90.0 + dx, 94.0 + dx, 98.0 + dx, 102.0 + dx], y=[188.5, 191.5], color=GL, line_mm=0.35,
       rect=[82.0 + dx, 188.5, 102.0 + dx, 191.8])
    pr(id=f'{sec}.beat_align_base', kind='printed_line', rect=[82.0 + dx, 191.5, 102.0 + dx, 191.85], color=GL)
    pr(id=f'{sec}.beat_align_text', kind='printed_text', rect=[80.0 + dx, 195.0, 104.0 + dx, 198.0], text='BEAT ALIGN', text_size=2.2, color=CY)
    pr(id=f'{sec}.tempo_text', kind='printed_text', rect=[147.0 + px, 199.5, 166.0 + px, 202.5], text='TEMPO', text_size=2.2, color=CY)
    pr(id=f'{sec}.pad_section_line', kind='printed_line', rect=[3.0 + dx, 208.0, 145.0 + dx, 208.35], color='#2c2d30')
    pr(id=f'{sec}.pitch_frame', kind='printed_frame', rect=[146.5 + px, 208.0, 179.0 + px if sec == 'deck_left' else 539.0, 284.0], color='#2c2d30', r=0.8, line_mm=0.4)
    for i, (xx, yy) in enumerate(P['modes']):
        pr(id=f'{sec}.mode_box{i + 5}', kind='printed_box', rect=[xx - 9.5, 223.6, xx + 9.5, 226.8], color='#9a9ca0', text=f'MODE {i + 5}', text_color='#111214', text_size=1.7)
    pr(id=f'{sec}.pitch_minus', kind='printed_text', rect=[170.4 + px, 216.0, 174.4 + px, 219.2], text='-', text_size=2.4, color=GL)
    pr(id=f'{sec}.pitch_plus', kind='printed_text', rect=[170.4 + px, 273.4, 174.4 + px, 276.6], text='+', text_size=2.4, color=GL)
pr(id='deck_right.model_name', kind='brand_mark', rect=[466.0, 2.5, 538.0, 8.0], note='maker model-name print (not drawn)')
pr(id='deck_left.jog_logo', kind='brand_mark', rect=[86.0, 97.9, 99.0, 110.9], note='maker logo on the jog centre cap')
pr(id='deck_right.jog_logo', kind='brand_mark', rect=[442.8, 97.8, 455.8, 110.8], note='maker logo on the jog centre cap')
# mixer
pr(id='mixer.sep_left', kind='printed_line', rect=[211.65, 0.8, 212.25, 288.2], color='#a9abaf')
pr(id='mixer.sep_right', kind='printed_line', rect=[328.6, 0.8, 329.2, 288.2], color='#a9abaf')
for t, x0, x1 in [('AUX', 214.0, 230.0), ('MIC', 262.0, 280.0), ('MASTER', 330.0, 342.0)]:
    pr(id=f'mixer.top_label_{t.lower()}', kind='printed_text', rect=[x0, 4.5, x1, 7.5], text=t, text_size=1.8, color=GL)
for nm, x0, x1, y0 in [('MIC', 180.3, 211.0, 25.5), ('AUX', 180.3, 211.0, 131.0), ('MASTER', 330.0, 360.7, 25.5), ('HEADPHONES', 330.0, 360.7, 131.0)]:
    pr(id=f'mixer.band_{nm.lower()}', kind='printed_pattern', rect=[x0, y0, x1, y0 + 4.0], color='#55575c', step_mm=1.0, dot_mm=0.4)
    pr(id=f'mixer.band_{nm.lower()}_text', kind='printed_box', rect=[(x0 + x1) / 2 - len(nm) * 1.0 - 1.0, y0 + 0.4, (x0 + x1) / 2 + len(nm) * 1.0 + 1.0, y0 + 3.6],
       color='#1a1a1c', text=nm, text_color='#e6e7ea', text_size=1.9)
pr(id='mixer.energy_arc', kind='printed_arc', centre=[270.7, 30.4], r=17.2, from_deg=95.0, to_deg=200.0, line_mm=0.4, color=GL, text=None)
pr(id='mixer.energy_text', kind='printed_text', rect=[251.0, 42.0, 262.0, 45.0], text='ENERGY', text_size=1.7, color=GL)
pr(id='mixer.push_icon', kind='printed_text', rect=[267.0, 49.5, 275.0, 52.5], text='PUSH', text_size=1.4, color=GL)
pr(id='mixer.eq_bracket_1', kind='printed_line', rect=[244.5, 57.0, 244.85, 128.0], color=GL)
pr(id='mixer.eq_bracket_2', kind='printed_line', rect=[299.4, 57.0, 299.75, 128.0], color=GL)
pr(id='mixer.eq_text_1', kind='printed_text', rect=[246.0, 94.0, 251.0, 97.0], text='EQ', text_size=1.9, color=GL)
pr(id='mixer.eq_text_2', kind='printed_text', rect=[292.5, 94.0, 297.5, 97.0], text='EQ', text_size=1.9, color=GL)
pr(id='mixer.vu_window', kind='printed_box', rect=[252.5, 71.0, 289.5, 138.5], color='#060607', r=0.8)
pr(id='mixer.vu_ch1', kind='printed_text', rect=[254.5, 67.5, 258.5, 70.5], text='1', text_size=1.8, color=GL)
pr(id='mixer.vu_ch2', kind='printed_text', rect=[282.7, 67.5, 286.7, 70.5], text='2', text_size=1.8, color=GL)
for i, t in enumerate(['CLIP', '6', '0', '-6', '-12', '-18', '-24', '-30', '-36']):
    yy = 77.0 + i * 7.03
    pr(id=f'mixer.vu_label{i}', kind='printed_text', rect=[264.0, yy - 1.4, 277.0, yy + 1.4], text=t, text_size=1.7, color=GL)
pr(id='mixer.master_vu_window', kind='printed_box', rect=[339.5, 72.5, 351.5, 110.0], color='#060607', r=0.6)
pr(id='mixer.master_vu_title', kind='printed_text', rect=[338.0, 68.5, 353.0, 71.5], text='MASTER', text_size=1.5, color=GL)
for i, t in enumerate(['CLIP', '6', '0', '-6', '-24']):
    yy = 77.0 + i * 7.04
    pr(id=f'mixer.master_vu_label{i}', kind='printed_text', rect=[342.8, yy - 1.0, 348.2, yy + 1.0], text=t, text_size=1.1, color=GL)
pr(id='mixer.filter_fx_text', kind='printed_text', rect=[260.0, 176.5, 282.0, 179.5], text='FILTER / FX', text_size=1.8, color='#151517')
pr(id='mixer.xfader_curve_icons', kind='printed_text', rect=[265.0, 241.5, 276.0, 244.5], text='/ ) |', text_size=1.6, color=GL, note='three small curve icons')
pr(id='mixer.xfader_curve_housing', kind='printed_frame', rect=[262.5, 245.2, 278.5, 256.2], color='#8d8f93', r=0.6, line_mm=0.4)
pr(id='mixer.logo_centre', kind='brand_mark', rect=[258.0, 210.0, 284.0, 232.0], note='maker logo printed on the mixer')
pr(id='mixer.logo_software_left', kind='brand_mark', rect=[222.0, 268.0, 245.0, 276.0], note='software partner logo')
pr(id='mixer.logo_software_right', kind='brand_mark', rect=[298.0, 268.0, 320.0, 276.0], note='software partner logo')
pr(id='mixer.screws', kind='screw_heads', rect=[184.0, 5.0, 357.5, 284.0], screws=[[185.0, 6.4], [185.0, 95.4], [185.0, 168.6], [185.0, 282.6],
                                                                           [356.2, 6.4], [356.2, 95.4], [356.2, 168.6], [356.2, 282.6]],
   note='8 screw heads on the two side columns (Hough fit on the render)')

# ------------------------------------------------------------------ faces
FC = '#232326'
front = {'controls': [
    {'id': 'front.phones_6_35', 'name': 'Headphones out, 1/4" / 6.35 mm stereo jack', 'type': 'socket', 'manual_ref': '20', 'x': 318.0, 'z': 22.0, 'dia': 10.0,
     'style': 'jack_6_35', 'surface': 'front', 'conf': {'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 1.0, 'size': 1.0}}, 'src': FRONTSRC},
    {'id': 'front.phones_3_5', 'name': 'Headphones out, 1/8" / 3.5 mm stereo mini-jack', 'type': 'socket', 'manual_ref': '20', 'x': 345.5, 'z': 22.0, 'dia': 6.5,
     'style': 'jack_3_5', 'surface': 'front', 'conf': {'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 1.0, 'size': 1.0}}, 'src': FRONTSRC},
    {'id': 'front.small_hole', 'name': 'Small round opening between the jacks (purpose not stated in the saved sources)', 'type': 'socket', 'x': 337.5, 'z': 22.0, 'dia': 2.5,
     'style': 'hole', 'surface': 'front', 'conf': {'pos': 'photo', 'size': 'est', 'tol_mm': {'pos': 1.0, 'size': 1.0}}, 'src': FRONTSRC}],
    'prints': [
    {'kind': 'recess', 'rect_xz': [306.0, 7.3, 352.0, 36.5], 'r': 13.0, 'color': '#0e0e10', 'note': 'oval recess with a raised rim round the two jacks'},
    {'kind': 'printed_frame', 'rect_xz': [305.0, 6.3, 353.0, 37.5], 'r': 14.0, 'color': '#4a4b4f'},
    {'kind': 'printed_line', 'rect_xz': [180.8, 2.0, 181.4, 46.2], 'color': '#060607', 'note': 'joint between the left deck and mixer front panels'},
    {'kind': 'printed_line', 'rect_xz': [361.4, 2.0, 362.0, 46.2], 'color': '#060607', 'note': 'joint between the mixer and right deck front panels'},
    {'kind': 'printed_box', 'rect_xz': [0.0, 2.0, 6.5, 46.2], 'color': FC, 'note': 'grey end cap'},
    {'kind': 'printed_box', 'rect_xz': [535.5, 2.0, 542.0, 46.2], 'color': FC, 'note': 'grey end cap'},
    {'kind': 'brand_mark', 'rect_xz': [40.0, 14.0, 86.0, 30.0], 'note': 'software partner logo'},
    {'kind': 'brand_mark', 'rect_xz': [112.0, 14.0, 154.0, 30.0], 'note': 'software partner logo'},
    {'kind': 'brand_mark', 'rect_xz': [448.0, 6.0, 496.0, 40.0], 'note': 'maker logo'}]}
REAR_CTRLS = [
    ('master_out_r_jack', 'Master out R, 1/4" / 6.35 mm mono jack (unbalanced)', '15', 175.0, 18.5, 'jack_6_35', 10.0, 'MASTER OUT R'),
    ('master_out_l_jack', 'Master out L, 1/4" / 6.35 mm mono jack (unbalanced)', '15', 195.0, 18.5, 'jack_6_35', 10.0, 'MASTER OUT L'),
    ('master_out_r_rca', 'Master out R (RCA, red)', '15', 228.5, 18.5, 'rca_red', 9.0, 'MASTER OUT R'),
    ('master_out_l_rca', 'Master out L (RCA, white)', '15', 244.0, 18.5, 'rca_white', 9.0, 'MASTER OUT L'),
    ('mic_in', 'Mic in, 1/4" / 6.35 mm jack (balanced)', '16', 272.5, 18.5, 'jack_6_35', 10.0, 'MIC IN'),
    ('aux_in_r_rca', 'Aux in R (RCA, red)', '17', 301.5, 18.5, 'rca_red', 9.0, 'AUX IN R'),
    ('aux_in_l_rca', 'Aux in L (RCA, white)', '17', 316.5, 18.5, 'rca_white', 9.0, 'AUX IN L'),
    ('aux_in_3_5', 'Aux in, 1/8" / 3.5 mm stereo mini-jack', '17', 350.0, 18.5, 'jack_3_5', 6.5, 'AUX IN'),
    ('usb_b', 'USB-B port (computer, power)', '18', 380.0, 18.0, 'usb_b', None, 'USB'),
    ('addon', 'Add-on extension port (reserved), mini-DIN (PS/2 style)', '19', 405.0, 19.5, 'din', 14.0, 'ADD-ON'),
    ('kensington', 'Kensington lock slot (rubber-lipped, oblong)', None, 453.0, 19.5, 'kensington', None, None)]
rear = {'controls': [], 'prints': []}
for id_, nm, ref, u, z, st, dia, lab in REAR_CTRLS:
    c = {'id': f'rear.{id_}', 'name': nm, 'type': 'socket', 'manual_ref': ref, 'x': round(W - u, 1), 'x_rear_view': u, 'z': z, 'style': st, 'surface': 'rear',
         'conf': {'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 1.0, 'size': 1.0}}, 'src': REARSRC, 'print_label': False}
    if dia: c['dia'] = dia
    if st == 'kensington': c.update(w=24.0, hgt=7.0)
    if st == 'usb_b': c['surround'] = {'w': 14.0, 'hgt': 14.0}
    if lab: c['label'] = lab
    rear['controls'].append(c)
RP = rear['prints']
RP += [{'kind': 'recess', 'rect_xz_rear_view': [222.0, 10.5, 257.0, 29.5], 'r': 9.0, 'color': '#0e0e10', 'note': 'oval recess round the master RCA pair'},
       {'kind': 'recess', 'rect_xz_rear_view': [293.5, 10.5, 330.0, 29.5], 'r': 9.0, 'color': '#0e0e10', 'note': 'oval recess round the aux RCA pair'},
       {'kind': 'printed_frame', 'rect_xz_rear_view': [221.0, 9.5, 258.0, 30.5], 'r': 10.0, 'color': '#3a3b3f'},
       {'kind': 'printed_frame', 'rect_xz_rear_view': [292.5, 9.5, 331.0, 30.5], 'r': 10.0, 'color': '#3a3b3f'},
       {'kind': 'printed_box', 'rect_xz_rear_view': [0.0, 2.0, 6.5, 46.2], 'color': FC, 'note': 'grey end cap'},
       {'kind': 'printed_box', 'rect_xz_rear_view': [535.5, 2.0, 542.0, 46.2], 'color': FC, 'note': 'grey end cap'},
       {'kind': 'printed_line', 'rect_xz_rear_view': [167.0, 36.8, 207.0, 37.15], 'color': '#cfd0d3'},
       {'kind': 'printed_line', 'rect_xz_rear_view': [228.0, 36.8, 258.0, 37.15], 'color': '#cfd0d3'},
       {'kind': 'printed_line', 'rect_xz_rear_view': [287.0, 36.8, 297.0, 37.15], 'color': '#cfd0d3'},
       {'kind': 'printed_line', 'rect_xz_rear_view': [320.0, 36.8, 333.0, 37.15], 'color': '#cfd0d3'},
       {'kind': 'brand_mark', 'rect_xz_rear_view': [38.0, 14.0, 72.0, 30.0], 'note': 'software partner logo'},
       {'kind': 'brand_mark', 'rect_xz_rear_view': [98.0, 14.0, 138.0, 30.0], 'note': 'software partner logo'},
       {'kind': 'brand_mark', 'rect_xz_rear_view': [478.0, 6.0, 532.0, 40.0], 'note': 'maker logo'}]
for t, u, z, s in [('MASTER OUT', 217.5, 37.0, 1.6), ('R', 175.0, 33.5, 1.5), ('L', 195.0, 33.5, 1.5), ('(UNBALANCED)', 185.0, 26.5, 1.4), ('R', 228.5, 33.5, 1.5),
                   ('L', 244.0, 33.5, 1.5), ('MIC IN', 272.5, 33.5, 1.5), ('(BALANCED)', 272.5, 26.5, 1.4), ('AUX IN', 308.5, 37.0, 1.6), ('R', 301.5, 33.5, 1.5),
                   ('L', 316.5, 33.5, 1.5), ('USB', 380.0, 30.5, 1.5), ('ADD-ON', 405.0, 33.0, 1.4), ('(RESERVED)', 405.0, 30.5, 1.3)]:
    RP.append({'text': t, 'x_rear_view': u, 'x': round(W - u, 1), 'z': z, 'size': s})
SIDE_NOTE = 'grey end cap; a long horizontal grip groove runs along its lower half (photo thomann_15207655, underside thomann_15197063)'
left = {'size_mm': [D, TOP_Z - 2.0], 'controls': [], 'prints': [{'kind': 'printed_box', 'rect_yz': [0.0, 2.0, D, TOP_Z], 'color': FC, 'note': SIDE_NOTE}]}
right = {'size_mm': [D, TOP_Z - 2.0], 'controls': [], 'prints': [{'kind': 'printed_box', 'rect_yz': [0.0, 2.0, D, TOP_Z], 'color': FC, 'note': SIDE_NOTE}]}

# ------------------------------------------------------------------ body
body = {
    'published': {
        'width_mm': V(542, '3p', 'raw/pages/retailer_guitarcenter.txt', 'Guitar Center spec list: "Dimensions (WxHxD): 21.3\" (54.2 cm) x 2.8\" (7 cm) x 11.7\" (29.6 cm)"; the same on Musician\'s Friend and the Gear4music blog, Thomann 542 mm; the manual p.4 says 54 cm. The maker product page first cited was removed 2026-12-18 (fetched past a block)'),
        'depth_mm': V(296, '3p', 'raw/pages/retailer_guitarcenter.txt', 'also Musician\'s Friend, Gear4music blog, Andertons; Thomann 296 mm'),
        'height_mm': [V(56, 'pub', MAN + '#page=4', 'feet retracted (folded in); 91 mm with feet extended'),
                      V(70, '3p', 'raw/pages/retailer_guitarcenter.txt', '"2.8\" (7 cm)"; also Musician\'s Friend, Gear4music and Thomann (70 mm)'),
                      V(57, '3p', 'raw/pages/retailer_andertons_silver.txt', 'Silver Edition page: 54 x 29.6 x 5.7 cm')],
        'height_feet_extended_mm': [V(91, 'pub', MAN + '#page=4'), V(80, '3p', 'raw/pages/retailer_amazon.txt', 'maker text on the Amazon listing: "3.1\u201d / 8 cm tall with its feet extended"')],
        'weight_kg': V(3.2, 'pub', MAN + '#page=4', '7.1 lb; retailers say 7 lb / 3.2 kg'),
        'conflicts': [
            'Height: 5.6 cm feet retracted / 9.1 cm feet extended (maker manual p.4; Guitar Center and Musician\'s Friend spec lists repeat 2.2"), 7 cm "Body" (Guitar Center, Musician\'s Friend, Gear4music, Thomann 70 mm), 5.7 cm (Andertons, Silver Edition), 8 cm feet extended (maker text on the Amazon listing). Measured here: body 44.2 mm + folded feet about 2 mm = top face 46.2 mm; tallest part (browse encoder) about 21 mm above that = about 67 mm, which sits between 56 and 70. The 56 mm figure cannot include the knobs.',
            'Width: 54.2 cm (Guitar Center, Musician\'s Friend, Gear4music, Amazon; Thomann 542 mm), 54 cm (maker manual), 540 mm (bonedo). The model uses 542.0 mm.',
            'Depth: 29.6 cm everywhere (Thomann 296 mm), 300 mm (bonedo). The top face measures 289.0 mm on the measuring render when scaled by 542 mm width (render, manual drawing and Thomann top photo all give a 1.87 width/depth ratio); the underside photo gives 1.833 (= 542 / 296). So the base is probably 296 mm deep and the top face about 289 mm; where the 7 mm goes (front lip, rear overhang or chamfers) is not visible in any straight view. The model uses 289.0 mm for the whole box.',
            'Jog: 14 cm / 5.5" (retailer spec lists and the Amazon listing), 140 mm at the bottom and 115 mm at the top (Digital DJ Tips), about 140 mm bottom and a good 120 mm top (bonedo). Measured: 140.9 mm platter base, 117.0 mm top, 158.3 mm outer silver bevel ring.',
            'Weight: 3.2 kg / 7 lb (retailers), 7.1 lb (manual); 11.6 lb on Amazon and Digital DJ Tips is probably the boxed weight.']},
    'measured': {
        'top_face_width_mm': V(542.0, '3p', 'raw/pages/retailer_guitarcenter.txt', 'the measuring render is scaled by this width (54.2 cm on the retailer spec lists; 54 cm in the manual)'),
        'top_face_depth_mm': V(289.0, 'photo', TOPSRC, 'rear edge y = 174.5 px, front top edge about 1027 px at 2.9511 px/mm'),
        'top_face_above_desk_mm': V(TOP_Z, 'photo', 'raw/photos-retailer/thomann_15207645_800.jpg; raw/photos-retailer/thomann_15197068_800.jpg',
                                    'body 44.2 mm tall on both square-on front photos (785 px = 542 mm) plus about 2 mm of folded feet'),
        'body_height_mm': V(44.2, 'photo', 'raw/photos-retailer/thomann_15207645_800.jpg'),
        'feet_extension_mm': V(32.5, 'photo', 'raw/photos-retailer/thomann_15207645_800.jpg', 'the fold-out feet lift the body 32.5 mm (manual: 91 - 56 = 35 mm; bonedo "about 40 mm")'),
        'tallest_part_above_top_mm': V(21.0, 'photo', HSRC, 'browse encoder; knobs about 19 mm, jogs 13 mm, fader caps 13-14 mm'),
        'scale_checks': [
            'Manual p.2 vector drawing (357 paths) rejected as the measuring source: scaled by width (1.2255 mm/pt) its body depth is 289.2 mm against 296 published (-2.3 %), the 142.9 mm jog edge is +2.1 % against 14 cm, and its circles are stretched 0.56 % in x. Two checks miss by more than 1 %, and the drawing is simplified (SHIFT and the mode keys are drawn as wide as the pads).',
            'Measuring render serato_top-down-flat-xl.jpg: body 1599.5 px wide = 542 mm, 2.9511 px/mm. Jog platter base 140.9 mm (left) and 141.9 mm (right) against the published 14 cm (+0.6 % / +1.4 %); jog top 117.0 / 117.4 mm against 115-120 mm in reviews; beat-align overlay 169.5 x 46 mm against bonedo 170 x 45 mm.',
            'The render is a perspective view from about 1.1 m above the top face. Parts measured at their tops were pulled back toward the image centre (H / (H - h)); after that the mixer knobs land within 0.5-1.0 mm of the manual drawing\'s positions (gain y 30.8 vs 30.4, EQ high 63.1 vs 62.7, EQ low 128.0 vs 127.3).',
            'Fader scales: channel 37.4 mm printed (9 ticks), crossfader 37.8 mm printed; bonedo gives 40 mm faders, so travel is taken as 40 mm. Pitch scale 55.9 mm printed (13 ticks).',
            'Right deck = left deck moved right by 357.1 mm (jog, pads, SHIFT, SYNC agree within 0.6 mm), except the VINYL / SLIP / QUANT row, which measures 355.5 mm.']},
    'silhouette_top': {'shape': 'rectangle with small rounded corners', 'corner_radius_mm': V(2.0, 'est', TOPSRC),
                       'outline_mm': [[0, 0], [W, 0], [W, D], [0, D]], 'extras': 'grey end caps about 6.5 mm thick on both ends; no bumpers'},
    'modules': [
        {'id': 'deck_left', 'rect': [0.0, 0.0, 179.3, D], 'color': '#141416', 'note': 'black textured plastic deck plate'},
        {'id': 'mixer_mic_aux_column', 'rect': [179.3, 0.0, 211.95, D], 'color': '#18181b', 'note': 'mic and aux column (part of the metal mixer faceplate)'},
        {'id': 'mixer_centre', 'rect': [211.95, 0.0, 328.9, D], 'color': '#1d1d20', 'note': 'metal mixer faceplate (third parties: "metal faceplate on the mixer"); the render lights it as a grey gradient'},
        {'id': 'mixer_fx_plate', 'rect': [213.5, 149.5, 327.5, 180.0], 'color': '#8e9094', 'note': 'brushed silver Filter / FX plate'},
        {'id': 'mixer_master_column', 'rect': [328.9, 0.0, 361.7, D], 'color': '#18181b', 'note': 'master and headphones column'},
        {'id': 'deck_right', 'rect': [361.7, 0.0, W, D], 'color': '#141416', 'note': 'the right deck is the left deck moved 357.1 mm to the right, not mirrored'},
        {'id': 'end_cap_left', 'rect': [0.0, 0.0, 6.5, D], 'color': '#222225', 'note': 'grey end cap seen from above'},
        {'id': 'end_cap_right', 'rect': [535.5, 0.0, W, D], 'color': '#222225'}],
    'seams': [
        {'x': 179.3, 'width_mm': 0.8, 'c': 'photo', 'note': 'gap between the left deck plate and the mixer'},
        {'x': 361.7, 'width_mm': 0.8, 'c': 'photo', 'note': 'gap between the mixer and the right deck plate'},
        {'note': 'thin silver lines at x 211.95 and 328.9 frame the mixer centre (printed or plate edges)', 'c': 'photo'},
        {'note': 'the front face is three panels too (joints at x 181 and 362)', 'c': 'photo'}],
    'end_caps': {'thickness_mm': V(6.5, 'photo', 'raw/photos-other/serato_front-xl.jpg', 'u 0-7 mm in the front render; the cap top is chamfered'),
                 'color': '#232326', 'features': ['screws on the end face: a stacked pair by the front corner and one seen near the rear; the model puts a pair at each end (est)', 'long horizontal grip groove along the end (underside grip recesses y 95-205)', 'embossed maker logo on the end (brand_mark, not drawn)'],
                 'src': 'raw/photos-retailer/thomann_15207655_800.jpg; raw/photos-other/serato_top-down-angle-xl.jpg'},
    'front_fascia': {'print': 'two software-partner logos on the left deck front, the maker logo on the right deck front (brand_marks)', 'controls': ['front.phones_6_35', 'front.phones_3_5']},
    'feet': {'count': 4, 'shape': 'fold-out wedge feet that sit flush in corner recesses when folded (manual: "feet retracted, i.e. folded in")',
             'size_mm': V([50.0, 46.0], 'photo', 'raw/photos-retailer/thomann_15197063_800.jpg', 'folded foot; recess 88 x 53 mm'),
             'height_mm': V(2.0, 'est', 'raw/photos-retailer/thomann_15197068_800.jpg', 'folded feet stand about 2 mm below the base'),
             'extended_height_mm': V(32.5, 'photo', 'raw/photos-retailer/thomann_15207645_800.jpg'),
             'centres_mm': [{'x': 72.0, 'y': 49.8}, {'x': 470.0, 'y': 49.8}, {'x': 72.0, 'y': 238.2}, {'x': 470.0, 'y': 238.2}],
             'conf': {'pos': 'photo', 'tol_mm': {'pos': 2.0}}, 'src': 'raw/photos-retailer/thomann_15197063_800.jpg',
             'note': 'feet extended, the base lights up (render serato_front-xl, ddjt photos)'},
    'underside': {'screws': V(16, 'photo', 'raw/photos-retailer/thomann_15197063_800.jpg', 'about 16 screw holes'),
                  'label': {'text': ['maker label with FC, CE, EAC and WEEE marks, serial bar code', 'GUILLEMOT CORPORATION'], 'rect_mm': [233, 125, 312, 175], 'c': 'photo'},
                  'finish': V('black plastic over a metal backing plate', '3p', 'raw/pages/news_rekkerd.txt', '"sturdy metal backing plate on the mixer" (maker text on Rekkerd and the Amazon listing)'),
                  'grip_recesses': 'both ends, y about 95-205 mm'},
    'side_insets': [{'face': 'left', 'y0': 95.0, 'y1': 200.0, 'z0': 9.0, 'z1': 15.0, 'r_top': 2.0, 'holds': [], 'c': 'est', 'note': 'grip groove'},
                    {'face': 'right', 'y0': 95.0, 'y1': 200.0, 'z0': 9.0, 'z1': 15.0, 'r_top': 2.0, 'holds': [], 'c': 'est', 'note': 'grip groove'}],
    'top_plate_finish': 'decks: matte black textured plastic; mixer: dark metal faceplate with a brushed silver Filter/FX plate; glossy overlay on the beat-align strip',
    'engine': {'body_color': '#1a1a1c', 'face_color': '#1b1b1d', 'top_color': '#141416', 'legend_color': '#e6e7ea', 'legend_dim_color': '#9a9ca1',
               'top_roughness': 0.78}}

materials = [
    {'part': 'chassis', 'material': V('plastic, anthracite', '3p', 'raw/pages/review_bonedo-de.txt', '"Das Chassis besteht aus anthrazitfarbenem Kunststoff"'), 'finish': 'matte black', 'color': '#1a1a1c'},
    {'part': 'mixer faceplate', 'material': V('metal', '3p', 'raw/pages/review_crossfader.txt', '"metal faceplate on the mixer"; also Digital DJ Tips, Gear4music, Magnetic Mag'), 'finish': 'dark grey, Filter/FX area brushed silver', 'color': '#1d1d20'},
    {'part': 'base', 'material': V('metal backing plate', '3p', 'raw/pages/news_rekkerd.txt', 'maker text quoted by Rekkerd and the Amazon listing'), 'finish': 'black', 'color': '#161618'},
    {'part': 'knobs', 'material': V('plastic caps on aluminium shafts', '3p', 'raw/pages/review_bonedo-de.txt', '"Potis auf Aluminiumstiften"'), 'finish': 'black ribbed, white pointer line', 'color': '#18191b'},
    {'part': 'keys', 'material': V('rubber-feel plastic', 'est', TOPSRC), 'finish': 'dark grey caps, white legends; CUE and PLAY framed in orange / green light', 'color': KEY_GREY},
    {'part': 'pads', 'material': V('silicone, RGB backlit', 'est', TOPSRC), 'finish': 'translucent', 'color': '#2f5bff'},
    {'part': 'fader caps', 'material': V('plastic, chrome-finish top', 'est', 'raw/photos-other/serato_top-down-angle-xl.jpg'), 'finish': 'black body, chrome top plate, white index line', 'color': '#1c1d20'},
    {'part': 'jog', 'material': V('plastic, capacitive top', 'pub', MAN + '#page=4'), 'finish': 'black satin top, faceted cone edge, silver bevel ring on the panel', 'color': '#161618'},
    {'part': 'end caps', 'material': V('plastic', 'est', 'raw/photos-retailer/thomann_15207655_800.jpg'), 'finish': 'dark grey, embossed logo, two screws', 'color': '#232326'}]

specs = {
    'release': [V('2020-07-03 (available), announced June 2020', '3p', 'raw/pages/news_rekkerd.txt', '"commercially available on July 3rd, 2020"')],
    'price': [V('USD 299.99 (recommended retail)', '3p', 'raw/pages/news_rekkerd.txt'), V('USD 489.99 Silver Edition', '3p', 'raw/pages/retailer_musiciansfriend_silver-edition.txt')],
    'software': [V('Serato DJ Lite (included)', '3p', 'raw/pages/serato_hardware-page.txt', 'Serato: "This hardware unlocks Serato DJ Lite for free"; also Thomann and Guitar Center'), V('Serato DJ Pro (paid upgrade)', '3p', 'raw/pages/serato_hardware-page.txt', 'Serato: "Paid upgrade to ... Serato DJ Pro"'),
                 V('DJUCED (included)', '3p', 'raw/pages/retailer_thomann.txt', 'Thomann: "Includes Serato DJ Lite and DJUCED and USB cable"'), V('VirtualDJ and Mixxx mappings', '3p', 'raw/pages/virtualdj_index.txt; raw/pages/mixxx_manual_inpulse500.txt')],
    'decks': 2, 'channels': 2,
    'pads': V('16 RGB pads, 8 per deck, 21 x 21 mm measured; 4 mode keys per deck give 8 modes with Shift', 'pub', MAN + '#page=4', 'size measured on the render'),
    'jog': {'touch': 'capacitive', 'diameter_mm': [V(140, '3p', 'raw/pages/retailer_guitarcenter.txt', '5.5" (Guitar Center, Musician\'s Friend, Gear4music blog); 14 cm on the Amazon listing; 140 mm LDLC'), V(140.9, 'photo', TOPSRC, 'platter base; top 117.0 mm'),
                                                   V('140 bottom / 115 top', '3p', 'raw/pages/review_digitaldjtips.txt'), V('about 140 bottom / a good 120 top', '3p', 'raw/pages/review_bonedo-de.txt')]},
    'faders': {'channel_mm': V(40, '3p', 'raw/pages/review_bonedo-de.txt', '"zwei ebenso lange Linefader"'), 'crossfader_mm': V(40, '3p', 'raw/pages/review_bonedo-de.txt', 'switchable curve, 3 positions'),
               'pitch_scale_mm': V(55.9, 'photo', TOPSRC, 'printed scale; travel not published'), 'pitch_ranges': V('8 / 16 / 50 %', 'pub', MAN, 'Shift + QUANT')},
    'fx': V('2 filter/FX knobs and 4 FX keys (software FX)', 'pub', MAN + '#page=4'),
    'light_guides': V('2 x 2 light guides per deck: tempo (arrows by the pitch fader) and phase (arrows under the jog); Beatmatch Guide key', 'pub', MAN + '#page=4'),
    'audio': {'resolution': V('24 bit / 44.1 kHz', 'pub', MAN + '#page=4'), 'converter': V('AKM "Velvet Sound", 2 in / 4 out', '3p', 'raw/pages/review_bonedo-de.txt'),
              'outputs': ['master: 2 x RCA + 2 x 1/4" mono jack (unbalanced), usable at once', 'headphones: 1/4" stereo jack + 1/8" stereo mini-jack (front)'],
              'inputs': ['mic: balanced 1/4" jack with volume, 2-band EQ and a 2-colour ring meter (hardware)', 'aux: 2 x RCA + 1/8" mini-jack with volume and filter (hardware)']},
    'power': V('USB bus power (USB-B)', 'pub', MAN + '#page=4'),
    'counts': V('52 buttons, 18 rotary controls, 3 push encoders, 5 faders', '3p', 'raw/pages/review_bonedo-de.txt', 'this dossier lists 53 keys and pads (bonedo may not count one), 18 knobs, 3 encoders, 5 faders'),
    'box_contents': [V('controller, USB cable, quick start guide, warranty leaflet', 'pub', MAN), V('USB cable, Serato DJ Lite and DJUCED', '3p', 'raw/pages/retailer_thomann.txt', 'Thomann: "Includes Serato DJ Lite and DJUCED and USB cable"; Andertons lists a braided USB cable for the Silver Edition')]}

io = [{'panel': 'rear', 'id': c['id'], 'type': c['style'], 'role': c['name'], 'count': 1} for c in rear['controls']] + \
     [{'panel': 'front', 'id': c['id'], 'type': c['style'], 'role': c['name'], 'count': 1} for c in front['controls']]

internals = {'known': ['USB-MIDI controller with a built-in 2-in / 4-out audio interface, 24 bit / 44.1 kHz (manual; bonedo names AKM Velvet Sound converters).',
                       'Mic, aux, master and headphone level controls are analogue hardware functions (manual).',
                       'Pots on aluminium shafts (bonedo).', 'Metal backing plate (maker text on Rekkerd and Amazon) and metal mixer faceplate (reviews).',
                       'No radio, USB only; the base label shows FC, CE and EAC marks (photo).',
                       'Jog friction is set inside by tension screws (VirtualDJ forum, raw/pages/forum_virtualdj_right-jog-slower.txt); no opening instructions were saved.'],
             'not_known': ['board layout and chip set', 'fader, pot and encoder part numbers', 'jog bearing and touch sensor design', 'what holds the fold-out feet'],
             'note': 'No teardown, service manual, parts list or FCC photos exist (raw/NOT-FOUND.md).'}

models_3d = {'exact': None, 'nearest': [], 'searched': ['Sketchfab API', 'GrabCAD', 'CGTrader (blocked)', 'TurboSquid (403)', 'Thingiverse'],
             'technique_refs': 'see /mnt/project-files/gear-builder/refs3d/TECHNIQUES.md'}

src = json.load(open(os.path.join(ROOT, 'raw/sources.json')))
reference_files = [s for s in src if s.get('file')]
reference_links = [s for s in src if not s.get('file')]

gaps = ['No straight-on view of the end faces; the grip groove and end-cap shape are estimated from close-ups.',
        'Depth: top face 289 mm (render, drawing and real top photo agree) against 296 mm published and on the underside photo; where the extra 7 mm sits is not visible.',
        'Heights come from square-on front photos and the partner front render, not a drawing (about +-1.5 mm).',
        'Fader travel (channel, crossfader, pitch) is not published by the maker; 40 mm is bonedo\'s figure.',
        'The VU colour order (CLIP / 6 / 0 / green) is read from the render; real photos show the LEDs off.',
        'The small round opening between the two headphone jacks is unexplained by the saved sources.',
        'Underside label text is not legible at 800 px.',
        'Silver Edition: only colour changes and bundle items are documented; no separate measurements.']

identity = {
    'brand': 'Hercules', 'model': 'DJControl Inpulse 500',
    'maker': V('Guillemot Corporation (Hercules brand), France', 'photo', 'raw/photos-retailer/thomann_15197063_800.jpg', 'name on the underside label'),
    'category': 'controller', 'decks': 2, 'mixer_channels': 2,
    'year_released': V(2020, '3p', 'raw/pages/news_rekkerd.txt', 'available 3 July 2020'),
    'item_no': None,
    'naming': 'Show as "in the style of a 2-deck DJ controller"; never as the maker\'s or as affiliated.',
    'variants': [
        {'name': 'DJControl Inpulse 500 Silver Edition', 'c': '3p', 'src': 'raw/pages/retailer_musiciansfriend_silver-edition.txt; raw/pages/retailer_andertons_silver.txt; raw/pages/retailer_long-mcquade_silver-edition.txt',
         'differs': 'silver-coloured finishes (silver metal faceplate and jog trim in the photos), includes a DJUCED Pro licence (plus Serato DJ Lite); same chassis, controls and I/O as far as the saved pages and photos show. Retail USD 489.99 (Musician\'s Friend). Andertons lists it at 54 x 29.6 x 5.7 cm, 3.2 kg.'},
        {'name': 'Gold Edition (2021, 1,000 numbered units) and other colourways', 'c': 'est', 'src': None, 'note': 'known only from the maker press release, which was removed 2026-12-18 (fetched past a block); no other saved source mentions it',
         'differs': 'colour only (not re-checked); not measured'}],
    'sibling': 'Inpulse 300 / 200 (smaller units of the same family)'}

dossier = {
    'schema_version': '1.1', 'id': 'inpulse-500', 'generated': '2026-12-18', 'identity': identity,
    'coordinate_system': {'units': 'mm', 'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ',
                          'front': 'x as on top, z up from the desk', 'rear': 'x in the unit frame (mirrored in a rear view); x_rear_view from the viewer\'s left; z up from the desk',
                          'left_panel': 'y as on top, z up from the desk', 'right_panel': 'y as on top, z up from the desk',
                          'heights': f'h is height above the top face; the top face is {TOP_Z} mm above the desk with the feet folded',
                          'note': 'All I/O is on the rear face except the two headphone jacks on the front.'},
    'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party', 'drw': 'measured on the maker\'s to-scale vector drawing (not used: the manual drawing failed the scale checks)',
                        'photo': 'measured on the partner\'s straight-down render scaled by the published 542 mm width (perspective-corrected), or on square-on retailer photos scaled the same way',
                        'est': 'estimate', 'mem': 'model memory, not checked'},
    'body': body, 'materials': materials, 'specs': specs, 'io': io,
    'top_panel': {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': prints,
                  'print_source': 'legends are our own text drawn from the dossier; brand_mark zones are left blank'},
    'left_panel': left, 'right_panel': right, 'front_panel': front, 'rear_panel': rear,
    'internals': internals, 'models_3d': models_3d, 'reference_files': reference_files, 'reference_links': reference_links, 'gaps': gaps}

json.dump(dossier, open(os.path.join(ROOT, 'dossier.json'), 'w'), indent=1, ensure_ascii=False)
from collections import Counter
print('controls', len(controls), Counter(c['type'] for c in controls))
print('prints', len(prints), 'front', len(front['controls']), 'rear', len(rear['controls']), 'files', len(reference_files), 'links', len(reference_links))
