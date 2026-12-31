"""Write ../dossier.json for the 2-deck controller in this folder (schema v1.1).

Top-panel positions are millimetres measured on the partner's straight-down render
raw/diagrams/serato_gallery_top-media-xl_1800x1200.jpg (tag `photo`), origin (107.5, 125.0) px, 3.3145 px/mm.
The scale comes from the body outline: 1580 px across = 476.7 mm, the top-face width (480 mm published base minus the
outward-flaring end walls, measured on the square-on rear render). Positions are read at panel level (tick rings,
wells, key and pad edges, prints) with tools/knobs_px.py, tools/components_px.py, tools/jog_fit.py and grid crops
made with tools/gridcrop.py. Rear face and heights come from the square-on rear render
raw/photos-other/serato_gallery_back-media-xl_1800x1200.jpg (3.3245 px/mm at mid-height). Front face from bonedo 12 and
Thomann 17904018; feet from the Thomann underside photo 17904032.
usage: python3 -I tools/make_dossier.py
"""
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
TOPSRC = 'raw/diagrams/serato_gallery_top-media-xl_1800x1200.jpg'
MAN = 'raw/manuals/Hercules_DJC_INPULSE_300MK2_USER_MANUAL_21_LANGUAGES.pdf'
QSG = 'raw/manuals/Hercules_DJControl_Inpulse_300_MK2_QuickStartGuide_14lang.pdf'
REARSRC = 'raw/photos-other/serato_gallery_back-media-xl_1800x1200.jpg'
FRONTSRC = 'raw/photos-other/bonedo_12_Hercules_DJControl_Inpulse_300_MK2-62280.jpg; raw/photos-retailer/thomann_556736_17904018_800.jpg'
UNDER = 'raw/photos-retailer/thomann_556736_17904032_800.jpg'
SHOP = 'raw/pages/hercules-shop_en-gb_measurements-and-box.txt'
BONEDO = 'raw/pages/review_bonedo_de.txt'
DDT = 'raw/pages/review_digitaldjtips.txt'
THOMANN = 'raw/pages/retailer_thomann_wayback-20240713.txt'
W, D = 476.7, 282.1   # top face
TOP_Z = 31.7          # top face above the desk (feet included)
FOOT = 2.7


def V(v, c, src, note=None):
    o = {'v': v, 'c': c, 'src': src}
    if note: o['note'] = note
    return o


def conf(pos='photo', size='photo', h='photo', tp=0.6, ts=0.6, th=1.5):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}


controls = []
prints = []


def add(c, **kw):
    c.update(kw); c.setdefault('surface', 'top'); c.setdefault('src', TOPSRC); controls.append(c); return c


def pr(**p): prints.append(p); return p


WHITE, DIM, DARKTXT = '#e6e7ea', '#9a9ca1', '#2a2a2c'
RED, GREEN, PALE = '#ff2a3a', '#2fe36a', '#dfe6ff'
KNOB_TICK_ANGLES = [-145, -70, 0, 70, 145]   # degrees from 12 o'clock, clockwise


def knob_ticks(cid, x, y, color=WHITE, r=11.5, L=3.6, w=0.6):
    for i, a in enumerate(KNOB_TICK_ANGLES):
        t = math.radians(a); cx, cy = x + r * math.sin(t), y - r * math.cos(t)
        pr(id=f'{cid}_tick{i + 1}', kind='printed_line', rect=[round(cx - w / 2, 2), round(cy - L / 2, 2), round(cx + w / 2, 2), round(cy + L / 2, 2)],
           rot_deg=a, color=color)


def knob(sec, k, x, y, name, ref, sub, fn, sub_y, h=17.5, tick_color=WHITE, **kw):
    o = add({'id': f'{sec}.{k}', 'section': sec, 'type': 'knob', 'name': name, 'manual_ref': ref, 'x': x, 'y': y, 'dia': 13.5, 'skirt_dia': 16.0, 'h': h,
             'shape': 'round', 'style': 'knob_cap', 'cap_color': '#55575b', 'sublabel': sub, 'legend_mm': 2.6, 'sublabel_gap_mm': round(sub_y - y - 8.0, 1),
             'function': fn, 'top': 'grey cap with a white pointer line that runs over the top and down the side',
             'scale_print': '5 printed ticks at 12 o\'clock, +-70 and +-145 degrees, 11.5 mm from the centre (drawn as prints)',
             'conf': {'pos': 'photo', 'size': 'photo', 'h': 'photo' if h != 17.5 else 'est', 'tol_mm': {'pos': 0.6, 'size': 0.8, 'h': 1.5}}})
    o.update(kw); knob_ticks(o['id'], x, y, tick_color); return o


def key(sec, k, x, y, w, d, name, ref, style, light=None, cap=None, icon=None, fn=None, shift=None, **kw):
    o = add({'id': f'{sec}.{k}', 'section': sec, 'type': 'button', 'name': name, 'manual_ref': ref, 'x': x, 'y': y, 'w': w, 'd': d, 'h': 2.2,
             'shape': 'rounded_rect', 'style': style, 'corner_r': 1.0, 'conf': conf(th=1.0)})
    if light: o['light'] = light
    if cap: o['cap_text'] = cap
    if icon: o['cap_icon'] = icon
    if fn: o['function'] = fn
    if shift: o['shift_fn'] = shift
    o.update(kw); return o


def rkey(sec, k, x, y, dia, name, ref, cap, fn, shift=None, light=RED, style='round_transport_lit_ring', **kw):
    o = add({'id': f'{sec}.{k}', 'section': sec, 'type': 'button', 'name': name, 'manual_ref': ref, 'x': x, 'y': y, 'dia': dia, 'h': 2.2,
             'shape': 'round', 'style': style, 'light': light, 'cap_text': cap, 'function': fn,
             'look': 'round dark key with a lit red ring and red legend', 'conf': conf(th=1.0)})
    if shift: o['shift_fn'] = shift
    o.update(kw); return o


def indicator(sec, k, x, y, name, ref, w, d, col, points=None, fn='', shape='triangle'):
    tri = shape == 'triangle'
    return add({'id': f'{sec}.{k}', 'section': sec, 'type': 'led_meter', 'name': name, 'manual_ref': ref, 'x': x, 'y': y,
                'leds': {'count': 1, 'pitch': 1, 'y0': y, 'colors': [col], 'lit': 0 if tri else 1, 'shape': 'rect' if not tri else 'triangle',
                         'w': w, 'd': d, 'dia': 0.8, 'points': points},
                'style': 'indicator_triangle' if tri else 'indicator', 'light': col, 'function': fn,
                'conf': conf(size='photo', h='est', tp=0.6, ts=0.6, th=0.5)})


# ------------------------------------------------------------------ decks (each deck measured on its own)
DECK = {
    'deck_left': dict(n=1, fx_on=(43.5, 18.5), depth=(71.3, 18.3), beat=(107.2, 18.0), num=(152.3, 26.4), jog=(89.46, 110.13),
                      q=(164.2, 165.0), slip=(152.2, 178.3), loop_on=(27.2, 178.3), loop_in=(19.3, 190.9), loop_out=(35.2, 190.9),
                      fwd=(71.0, 192.7), rev=(108.3, 192.6), shift=(23.3, 212.8), sync=(23.5, 226.6), cue=(23.6, 243.6), play=(23.8, 261.6),
                      pads_x=[49.35, 75.3, 101.3, 127.3], pads_y=[231.3, 257.45],
                      tempo_well=[143.9, 209.4, 163.8, 274.3], slot_x=154.5, guide_x=168.1, dot_x=141.6),
    'deck_right': dict(n=2, fx_on=(340.5, 18.1), depth=(368.2, 18.2), beat=(404.2, 17.9), num=(449.8, 26.2), jog=(386.65, 110.37),
                       q=(460.9, 164.6), slip=(449.1, 178.0), loop_on=(324.0, 178.2), loop_in=(315.9, 191.0), loop_out=(331.8, 191.0),
                       fwd=(367.8, 192.2), rev=(405.0, 192.2), shift=(320.2, 213.0), sync=(320.3, 227.0), cue=(320.3, 244.0), play=(320.3, 262.1),
                       pads_x=[346.05, 372.0, 398.1, 424.05], pads_y=[231.3, 257.45],
                       tempo_well=[440.7, 209.3, 460.6, 273.9], slot_x=450.5, guide_x=464.5, dot_x=438.5),
}
MODES = [('HOT CUE', 'MODE 5'), ('LOOP', 'MODE 6'), ('SLICER', 'MODE 7'), ('SAMPLER', 'MODE 8')]
PAD_LIT = '#fe5057'
for sec, P in DECK.items():
    n = P['n']; dx = P['jog'][0] - 89.46
    # FX row
    key(sec, 'fx_on', *P['fx_on'], 18.7, 7.6, 'FX on / off', '4', 'framed', RED, cap='ON', fn='effect on / off',
        shift='choose the next effect in the list', group='FX')
    knob(sec, 'fx_depth', *P['depth'], 'FX depth', '4', 'DEPTH', 'effect amount (dry / wet)', 31.2, h=17.2)
    knob(sec, 'fx_beat', *P['beat'], 'FX beat', '4', 'BEAT', 'effect beat / time division', 31.2, h=17.2)
    fx = P['fx_on'][0]
    pr(id=f'{sec}.fx_title', kind='printed_text', rect=[fx - 3.0, 11.0, fx + 3.2, 13.6], text='FX', text_size=2.4, color=WHITE)
    pr(id=f'{sec}.fx_line_l', kind='printed_line', rect=[fx - 8.3, 12.1, fx - 2.6, 12.5], color=WHITE)
    pr(id=f'{sec}.fx_line_r', kind='printed_line', rect=[fx + 2.7, 12.1, fx + 8.9, 12.5], color=WHITE)
    nx, ny = P['num']
    pr(id=f'{sec}.deck_number', kind='printed_text', rect=[nx - 4.0, ny - 4.6, nx + 4.0, ny + 4.6], text=str(n), text_size=12.0, color='#d4d5d8')
    # jog
    jx, jy = P['jog']
    add({'id': f'{sec}.jog', 'section': sec, 'type': 'jog_wheel', 'name': f'Jog wheel, deck {n} (touch-sensitive top)', 'manual_ref': '5',
         'x': jx, 'y': jy, 'dia': 140.6, 'top_dia': 128.5, 'h': 11.0, 'recess_dia': 148.9, 'shape': 'round',
         'style': 'jog_cone', 'facets': 16, 'skirt_color': '#2b2b2e', 'top_finish': 'grooved', 'ring_count': 40, 'top_color': '#111113', 'rim_color': '#141416',
         'top_ring': {'inner_dia': 122.4, 'outer_dia': 124.6, 'color': '#e9e9eb'},
         'centre_print': {'ring_dia': 50.8, 'ring_color': '#e4e4e6', 'logo': 'maker logo in the middle (brand_mark, not drawn)'},
         'centre_cap_dia': 12.0, 'centre_cap_color': '#1a1a1c',
         'touch': 'touch-sensitive top (scratch / hold) and ring (pitch bend)',
         'edge': 'sloped skirt with finger notches ("seitliche Fingerkerben", bonedo), seen as facets in the renders',
         'top_surface': 'black vinyl-style grooved top, a thin white ring 123.5 mm across near its edge and a thin white ring 50.8 mm across round the centre logo',
         'profile': 'base 140.6 mm at the panel inside a dark well 148.9 mm across; flat top 128.5 mm, about 11 mm above the panel',
         'function': 'top: scratch / move in the track; ring: pitch bend', 'shift_fn': 'fast search in the track',
         'size_checks': 'base 140.6 mm vs bonedo text 140 mm; well 148.9 mm vs Thomann and bonedo spec box 150 mm',
         'note': 'positions are the well centres; the white top ring fits about 1-2 mm off them in the render (perspective), so the tolerance is 1.5 mm',
         'conf': {'pos': 'photo', 'size': 'photo', 'h': 'photo', 'tol_mm': {'pos': 1.5, 'size': 1.0, 'h': 1.5}}})
    pr(id=f'{sec}.jog_logo', kind='brand_mark', rect=[jx - 6.0, jy - 6.0, jx + 6.0, jy + 6.0], note='maker logo on the jog centre')
    # SEARCH arc (light grey band with dark text, a block at each end)
    pr(id=f'{sec}.search_band', kind='printed_arc', centre=[jx, jy], r=81.2, from_deg=-57.0, to_deg=-35.0, line_mm=4.0, color='#c8c9cc')
    pr(id=f'{sec}.search_block_top', kind='printed_arc', centre=[jx, jy], r=81.2, from_deg=-64.5, to_deg=-59.0, line_mm=4.0, color='#c8c9cc')
    pr(id=f'{sec}.search_block_bottom', kind='printed_arc', centre=[jx, jy], r=81.2, from_deg=-33.5, to_deg=-28.0, line_mm=4.0, color='#c8c9cc')
    a = math.radians(-46.0); tx, ty = jx + 81.2 * math.cos(a), jy + 81.2 * math.sin(a)
    pr(id=f'{sec}.search_text', kind='printed_text', rect=[round(tx - 12, 2), round(ty - 1.3, 2), round(tx + 12, 2), round(ty + 1.3, 2)], rot_deg=44.0,
       text='-   SEARCH   +', text_size=2.2, color=DARKTXT)
    # Q / SLIP / LOOP
    rkey(sec, 'q', *P['q'], 10.2, 'Q (quantize)', '6', 'Q', 'quantize on / off', shift='tempo range (DJUCED +-6..+-100 %, Serato 8 / 16 / 50 %)', sublabel_box='RANGE')
    rkey(sec, 'slip', *P['slip'], 10.2, 'Slip', '6', 'SLIP', 'slip mode on / off', shift='vinyl (scratch) mode on / off', sublabel_box='VINYL')
    qx, qy = P['q']; sx, sy = P['slip']
    pr(id=f'{sec}.range_box', kind='printed_box', rect=[qx - 5.7, qy + 6.6, qx + 6.4, qy + 9.6], color='#e8e8ea', text='RANGE', text_color='#8e9094', text_size=2.0)
    pr(id=f'{sec}.vinyl_box', kind='printed_box', rect=[sx - 5.0, sy + 6.8, sx + 5.7, sy + 9.7], color='#e8e8ea', text='VINYL', text_color='#8e9094', text_size=2.0)
    rkey(sec, 'loop_on', *P['loop_on'], 10.1, 'Loop on', '3', 'ON', 'loop on / off (4-beat loop when no loop is set)')
    key(sec, 'loop_in', *P['loop_in'], 11.6, 6.8, 'Loop in', '3', 'framed', RED, cap='IN', fn='set the loop start', shift='halve the loop length')
    key(sec, 'loop_out', *P['loop_out'], 11.6, 6.8, 'Loop out', '3', 'framed', RED, cap='OUT', fn='set the loop end', shift='double the loop length')
    ix, iy = P['loop_in']; ox, oy = P['loop_out']
    pr(id=f'{sec}.half_box', kind='printed_box', rect=[ix - 5.5, 195.4, ix + 5.2, 198.5], color='#e8e8ea', text='1/2X', text_color='#55575b', text_size=2.2)
    pr(id=f'{sec}.double_box', kind='printed_box', rect=[ox - 4.9, 195.4, ox + 5.7, 198.5], color='#e8e8ea', text='2X', text_color='#55575b', text_size=2.2)
    lx = (ix + ox) / 2 + 1.1
    pr(id=f'{sec}.loop_title', kind='printed_text', rect=[lx - 5.0, 199.5, lx + 5.0, 202.1], text='LOOP', text_size=2.4, color=WHITE)
    pr(id=f'{sec}.loop_line_l', kind='printed_line', rect=[ix - 5.5, 200.6, lx - 6.4, 201.0], color=WHITE)
    pr(id=f'{sec}.loop_line_r', kind='printed_line', rect=[lx + 5.4, 200.6, ox + 5.7, 201.0], color=WHITE)
    # phase guide arrows and the beat-align scale
    indicator(sec, 'phase_fwd', *P['fwd'], 'Phase guide arrow (forward)', '10', 8.0, 7.0, RED, 'down-right', 'Beatmatch Guide: turn the jog forward')
    indicator(sec, 'phase_rev', *P['rev'], 'Phase guide arrow (reverse)', '10', 8.0, 7.0, RED, 'down-left', 'Beatmatch Guide: turn the jog backward')
    fx_, fy_ = P['fwd']; rx_, ry_ = P['rev']
    pr(id=f'{sec}.fwd_text', kind='printed_text', rect=[fx_ - 5.5, 186.2, fx_ + 5.5, 188.8], rot_deg=28.0, text='FWD +', text_size=2.1, color=WHITE)
    pr(id=f'{sec}.rev_text', kind='printed_text', rect=[rx_ - 5.5, 186.0, rx_ + 5.5, 188.6], rot_deg=-28.0, text='REV -', text_size=2.1, color=WHITE)
    bx = (fx_ + rx_) / 2 - 0.15   # 89.5 on the left deck
    pr(id=f'{sec}.beat_align_base', kind='printed_line', rect=[bx - 9.9, 192.8, bx + 10.3, 193.2], color=WHITE)
    pr(id=f'{sec}.beat_align_ticks_up', kind='printed_lines', x=[round(bx - 7.6 + 4.4 * i, 2) for i in range(5)], y=[190.6, 193.0], line_mm=0.35, color=WHITE)
    pr(id=f'{sec}.beat_align_ticks_down', kind='printed_lines', x=[round(bx - 9.8 + 4.4 * i, 2) for i in range(5)], y=[193.0, 195.0], line_mm=0.35, color=WHITE)
    pr(id=f'{sec}.beat_align_text', kind='printed_text', rect=[bx - 10.5, 196.8, bx + 10.5, 199.4], text='BEAT ALIGN', text_size=2.4, color=WHITE)
    # transport and SHIFT
    key(sec, 'shift', *P['shift'], 20.5, 7.0, 'Shift', '1', 'key_text', None, cap='SHIFT', fn='second functions while held', cap_color='#121214', cap_text_lit=False)
    key(sec, 'sync', *P['sync'], 20.7, 10.7, 'Sync', '1', 'framed', RED, cap='SYNC', fn='tempo sync', shift='DJUCED: master sync deck; Serato DJ Lite: sync off')
    key(sec, 'cue', *P['cue'], 20.6, 13.0, 'Cue', '1', 'framed', '#ff5a2a', cap='CUE', fn='set / go to the cue point', shift='go to the start of the track')
    key(sec, 'play', *P['play'], 21.0, 13.2, 'Play / Pause', '1', 'framed_icon', '#2fe36a', icon='play_pause', fn='play / pause')
    for i, (nm, sh) in enumerate(MODES):
        key(sec, f'mode_{nm.lower().replace(" ", "")}', P['pads_x'][i], 212.5, 20.4, 6.4, f'Pad mode: {nm.title()} / {sh.title()}', '7', 'framed', PALE,
            cap=nm, fn=f'pads in {nm.lower()} mode', shift=sh.lower(), corner_mark=f'small white triangle in the lower-right corner with the number {i + 1}')
        pr(id=f'{sec}.mode_box{i + 5}', kind='printed_box', rect=[P['pads_x'][i] - 9.5, 216.6, P['pads_x'][i] + 9.5, 219.8], color='#e8e8ea',
           text=sh, text_color='#a2a4a8', text_size=2.2)
    k = 0
    for yy in P['pads_y']:
        for xx in P['pads_x']:
            add({'id': f'{sec}.pad{k + 1}', 'section': sec, 'type': 'performance_pad', 'name': f'Performance pad {k + 1}', 'manual_ref': '7',
                 'x': xx, 'y': yy, 'w': 20.6, 'd': 20.4, 'h': 2.5, 'corner_r': 1.0, 'shape': 'rounded_rect', 'style': 'pad_rgb', 'light': 'RGB backlight',
                 'photo_color': PAD_LIT, 'unlit_color': '#e9e9e6', 'pad_number': k + 1, 'number_print': 'small number in the lower-right corner',
                 'function': 'hot cue / loop / slicer / sampler and modes 5-8',
                 'note': 'white rubber pads (maker: "White rubber pads"); drawn lit red as in the maker renders',
                 'conf': {'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.5, 'size': 0.6, 'h': 1.0}}})
            k += 1
    # tempo fader in its well
    tw = P['tempo_well']; px = P['slot_x']; gx = P['guide_x']
    add({'id': f'{sec}.tempo', 'section': sec, 'type': 'pitch_fader', 'name': f'Tempo fader, deck {n}', 'manual_ref': '2', 'x': px, 'y': 240.8,
         'slot': {'x': px, 'y0': 220.3, 'y1': 262.6, 'w': 2.9}, 'travel_mm': V(40, '3p', BONEDO, '"ein 40 mm kurzer Pitchfader"; the slot measures 42.3 mm'),
         'cap': {'w': 18.0, 'd': 12.0, 'h': 11.0, 'color': '#202022', 'finish': 'black ridged cap with a white index line', 'line_color': '#f2f2f4'},
         'h': 11.0, 'shape': 'slot', 'style': 'pitch_black_cap', 'orientation': 'vertical',
         'function': 'tempo: up slows down, down speeds up; centre = original tempo (green LED)', 'shift_fn': 'Serato with sync on: shift the range',
         'note': 'cap drawn at the centre (as in the render); cap height is an estimate',
         'conf': {'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.6, 'size': 1.0, 'h': 2.0}}})
    pr(id=f'{sec}.tempo_well', kind='recess', rect=tw, r=1.0, color='#161618', note='tempo well, recessed about 1 mm (drawn flat so its printed scale stays visible)')
    pr(id=f'{sec}.tempo_title', kind='printed_text', rect=[px - 5.0, 213.5, px + 5.0, 216.1], text='TEMPO', text_size=2.4, color=WHITE)
    ticks = [round(222.8 + i * 3.69, 2) for i in range(11)]
    pr(id=f'{sec}.tempo_ticks_l', kind='printed_lines', x=[px - 8.6, px - 1.5], y_list=ticks, line_mm=0.45, color=WHITE)
    pr(id=f'{sec}.tempo_ticks_r', kind='printed_lines', x=[px + 1.5, px + 8.5], y_list=ticks, line_mm=0.45, color=WHITE)
    pr(id=f'{sec}.tempo_minus', kind='printed_text', rect=[gx - 1.6, 221.6, gx + 1.6, 224.2], text='-', text_size=3.2, color=WHITE)
    pr(id=f'{sec}.tempo_plus', kind='printed_text', rect=[gx - 1.6, 258.7, gx + 1.6, 261.3], text='+', text_size=3.2, color=WHITE)
    pr(id=f'{sec}.tempo_centre_dot', kind='printed_box', rect=[P['dot_x'] - 0.9, 240.8, P['dot_x'] + 0.9, 242.6], r=0.9, color=WHITE)
    indicator(sec, 'tempo_up', gx, 237.0, 'Tempo guide arrow (up)', '2', 2.4, 4.2, RED, 'up', 'Beatmatch Guide: move the tempo fader up')
    indicator(sec, 'tempo_ok', gx + 0.4, 241.9, 'Original-tempo LED', '2', 3.3, 1.2, GREEN, None, 'lit when the tempo fader is at the centre', shape='rect')
    indicator(sec, 'tempo_down', gx, 246.7, 'Tempo guide arrow (down)', '2', 2.4, 4.2, RED, 'down', 'Beatmatch Guide: move the tempo fader down')

pr(id='deck_right.model_name', kind='brand_mark', rect=[420.4, 5.3, 472.1, 9.3], note='maker model-name print (not drawn)')

# ------------------------------------------------------------------ mixer
for ch, x0, (lx, ly) in [(1, 197.8, (197.9, 10.7)), (2, 278.1, (278.4, 10.7))]:
    key('mixer', f'load_{ch}', lx, ly, 18.8, 7.7, f'Load to deck {ch}', '8', 'key_text', None, cap='LOAD', fn=f'load the selected track on deck {ch}',
        cap_color='#121214', cap_text_lit=False, look='dark key with white legend and a thin light rim')
MIXK = {1: dict(gain=(197.7, 29.3), high=(197.7, 58.6), mid=(197.7, 88.65), low=(197.8, 118.15)),
        2: dict(gain=(278.0, 29.35), high=(278.0, 58.6), mid=(278.0, 88.65), low=(277.9, 118.2))}
for ch, K_ in MIXK.items():
    knob('mixer', f'gain_{ch}', *K_['gain'], f'Gain, deck {ch}', '9', 'GAIN', 'channel gain', K_['gain'][1] + 11.7, h=17.7)
    for band in ('high', 'mid', 'low'):
        knob('mixer', f'eq_{band}_{ch}', *K_[band], f'EQ {band}, deck {ch}', '9', band.upper(), f'{band} band EQ', K_[band][1] + 11.7)
for ch, ex in [(1, 216.0), (2, 260.5)]:
    pr(id=f'mixer.eq_text_{ch}', kind='printed_text', rect=[ex - 3.0, 44.7, ex + 3.0, 47.3], text='EQ', text_size=2.4, color=WHITE)
    pr(id=f'mixer.eq_line_{ch}', kind='printed_line', rect=[ex - 0.2, 48.3, ex + 0.2, 129.0], color=WHITE)
add({'id': 'mixer.browser', 'section': 'mixer', 'type': 'encoder', 'name': 'Browser encoder (push) with illuminated ring', 'manual_ref': '8', 'x': 238.2, 'y': 28.7,
     'dia': 16.0, 'ring_dia': 21.0, 'h': 18.0, 'shape': 'round', 'style': 'encoder_large', 'light': '#3d6bff',
     'energy_ring': {'inner_dia': 21.4, 'outer_dia': 27.8, 'color': '#3d6bff', 'note': 'illuminated ring: energy / rhythm, multicolour; blue in the renders'},
     'top_rim': {'dia': 16.2, 'note': 'chrome ring round the dark 13.5 mm top'},
     'sublabel': 'BROWSER', 'sublabel_gap_mm': 9.3, 'legend_mm': 2.6, 'function': 'turn: browse; push: open / select',
     'conf': {'pos': 'photo', 'size': 'photo', 'h': 'photo', 'tol_mm': {'pos': 0.7, 'size': 1.0, 'h': 1.5}}})
add({'id': 'mixer.assistant', 'section': 'mixer', 'type': 'button', 'name': 'Assistant', 'manual_ref': '8', 'x': 238.2, 'y': 54.8, 'dia': 7.4, 'h': 2.2,
     'shape': 'round', 'style': 'metal_bezel unlit', 'cap_color': '#111113', 'icon_print': 'white list icon (4 dots and 4 bars), drawn by model/extra.js',
     'bezel_dia': 11.4, 'sublabel': 'ASSISTANT', 'sublabel_gap_mm': 4.9, 'legend_mm': 2.6, 'function': 'track suggestions (DJUCED Assistant)',
     'conf': conf(th=1.0)})
knob('mixer', 'master', 238.3, 118.2, 'Master volume', '10', 'MASTER', 'master level', 130.5, tick_color='#3a3b3e')
knob('mixer', 'headphones', 238.3, 148.1, 'Headphone volume', '10', 'HEADPHONES', 'headphone level', 161.6, tick_color='#3a3b3e')
for ch, xx in [(1, 198.0), (2, 278.4)]:
    add({'id': f'mixer.filter_{ch}', 'section': 'mixer', 'type': 'knob', 'name': f'Filter, deck {ch}', 'manual_ref': '9', 'x': xx, 'y': 148.1,
         'dia': 14.6, 'skirt_dia': 17.0, 'h': 16.5, 'shape': 'round', 'style': 'knob_dark_bright_rim', 'top_rim': True,
         'top': 'dark top inside a chrome rim 13.8 mm across, white pointer line', 'sublabel': 'FILTER', 'sublabel_gap_mm': 5.0, 'legend_mm': 2.6,
         'scale_print': 'white segmented arc each side (7 blocks growing from thin at the top to wide at the bottom), outer radius 11.45 mm',
         'function': 'dual filter: left low-pass, right high-pass', 'conf': {'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.6, 'size': 0.8, 'h': 2.0}}})
    for side, (a0, a1) in [('l', (232.0, 118.0)), ('r', (-52.0, 62.0))]:
        span = (a1 - a0); step = span / 7.0
        for i in range(7):
            w_ = 0.8 + i * 0.33; s0 = a0 + step * i + (1.2 if step > 0 else -1.2); s1 = a0 + step * (i + 1) - (1.2 if step > 0 else -1.2)
            lo, hi = (s0, s1) if s0 < s1 else (s1, s0)
            pr(id=f'mixer.filter_{ch}_scale_{side}{i + 1}', kind='printed_arc', centre=[xx, 148.1], r=round(11.45 - w_ / 2, 2), from_deg=round(lo, 1), to_deg=round(hi, 1),
               line_mm=round(w_, 2), color=WHITE)
for ch, xx in [(1, 198.2), (2, 278.6)]:
    key('mixer', f'cue_{ch}', xx, 169.9, 18.3, 7.7, f'Headphone cue, deck {ch}', '10', 'framed_icon', RED, icon='headphones', fn=f'send deck {ch} to the headphones')
key('mixer', 'cue_master', 238.2, 169.9, 18.9, 8.0, 'Master cue (headphones)', '10', 'framed', RED, cap='MASTER', fn='hear the master in the headphones')
key('mixer', 'beatmatch_guide', 238.3, 184.0, 20.2, 8.7, 'Beatmatch Guide', '10', 'framed', '#eef0ff', fn='switch the tempo and phase light guides on / off',
    cap_icon_print='two white wedge arrows pointing down and inward, drawn by model/extra.js', sublabel='BEATMATCH GUIDE', sublabel_gap_mm=2.9, legend_mm=2.6)
add({'id': 'mixer.vu', 'section': 'mixer', 'type': 'led_meter', 'name': 'VU meters: deck 1, master L / R, deck 2 (5 LEDs each)', 'manual_ref': '11',
     'x': 238.4, 'y': 218.5, 'w': 28.2, 'd': 48.4, 'window': {'rect': [224.2, 194.1, 252.4, 242.5]},
     'leds': {'count': 5, 'pitch': 9.1, 'y0': 200.4, 'columns': [228.4, 236.0, 240.9, 248.4], 'shape': 'rect', 'w': 0.9, 'd': 5.8, 'lit': 5,
              'colors': ['#ff3a3a', '#ff3a3a', '#2ee35a', '#2ee35a', '#2ee35a']},
     'style': 'vu_bars', 'light': 'green / red', 'function': 'level of deck 1, the master and deck 2',
     'note': 'each LED looks like three short segments in the render; drawn as one bar', 'conf': conf(h='est', th=0.5)})
pr(id='mixer.vu_window', kind='printed_box', rect=[224.2, 194.1, 252.4, 242.5], r=1.5, color='#050506')
pr(id='mixer.vu_sep_1', kind='printed_line', rect=[233.05, 196.1, 233.35, 241.0], color='#8a8c90')
pr(id='mixer.vu_sep_2', kind='printed_line', rect=[243.35, 196.1, 243.65, 241.0], color='#8a8c90')
for t, xx in [('1', 228.4), ('MASTER', 238.5), ('2', 248.6)]:
    pr(id=f'mixer.vu_label_{t.lower()}', kind='printed_text', rect=[xx - 4.5, 195.4, xx + 4.5, 197.2], text=t, text_size=1.5, color='#d6d7da')
for ch, sx in [(1, 198.2), (2, 278.5)]:
    add({'id': f'mixer.fader_{ch}', 'section': 'mixer', 'type': 'channel_fader', 'name': f'Volume fader, deck {ch}', 'manual_ref': '11', 'x': sx, 'y': 212.5,
         'slot': {'x': sx, 'y0': 191.5, 'y1': 234.7, 'w': 3.0}, 'travel_mm': V(34, 'est', TOPSRC, 'slot 43.2 mm long minus the 8.4 mm cap; not published'),
         'cap': {'w': 22.0, 'd': 8.4, 'h': 11.0, 'color': '#38383b', 'finish': 'dark grey ridged cap with a white index line', 'line_color': '#f2f2f4'},
         'h': 11.0, 'shape': 'slot', 'style': 'channel_grey_cap', 'orientation': 'vertical', 'function': 'channel volume',
         'note': 'cap drawn where the render shows it (upper half of the slot); cap height is an estimate',
         'conf': {'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.6, 'size': 1.0, 'h': 2.0}}})
    o = sx - 198.2
    long_t, short_t = [194.35, 232.2], [199.1, 203.85, 208.6, 213.3, 218.05, 222.75, 227.5]
    pr(id=f'mixer.fader_{ch}_ticks_long', kind='printed_lines', x=[185.7 + o, 196.4 + o], y_list=long_t, line_mm=0.5, color=WHITE)
    pr(id=f'mixer.fader_{ch}_ticks_long_r', kind='printed_lines', x=[199.9 + o, 209.8 + o], y_list=long_t, line_mm=0.5, color=WHITE)
    pr(id=f'mixer.fader_{ch}_ticks', kind='printed_lines', x=[189.2 + o, 196.4 + o], y_list=short_t, line_mm=0.4, color=WHITE)
    pr(id=f'mixer.fader_{ch}_ticks_r', kind='printed_lines', x=[199.9 + o, 206.3 + o], y_list=short_t, line_mm=0.4, color=WHITE)
add({'id': 'mixer.crossfader', 'section': 'mixer', 'type': 'crossfader', 'name': 'Crossfader', 'manual_ref': '11', 'x': 238.2, 'y': 258.0,
     'slot': {'y': 258.0, 'x0': 217.1, 'x1': 259.5, 'w': 3.0}, 'travel_mm': V(35, 'est', TOPSRC, 'slot 42.4 mm minus the 7.3 mm cap; not published'),
     'cap': {'w': 7.3, 'd': 23.0, 'h': 11.0, 'color': '#38383b', 'finish': 'dark grey narrow cap with a white index line', 'line_color': '#f2f2f4'},
     'h': 11.0, 'shape': 'slot', 'style': 'crossfader_grey_cap', 'orientation': 'horizontal', 'function': 'blend decks 1 and 2',
     'conf': {'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.6, 'size': 1.0, 'h': 2.0}}})
pr(id='mixer.xfader_end_l', kind='printed_line', rect=[219.15, 246.0, 219.65, 270.3], color=WHITE)
pr(id='mixer.xfader_end_r', kind='printed_line', rect=[256.75, 246.0, 257.25, 270.3], color=WHITE)
pr(id='mixer.logo_centre', kind='brand_mark', rect=[224.3, 80.1, 252.6, 97.1], note='maker logo printed on the silver strip')
pr(id='mixer.logo_software_left', kind='brand_mark', rect=[186.4, 254.4, 210.1, 261.3], note='software partner logo')
pr(id='mixer.logo_software_right', kind='brand_mark', rect=[267.3, 255.3, 290.0, 260.5], note='software partner logo')

# ------------------------------------------------------------------ faces
FC = '#1f1f21'
front = {'size_mm': [W, TOP_Z - FOOT], 'controls': [
    {'id': 'front.phones', 'name': 'Headphones out, 1/8" / 3.5 mm stereo mini-jack (outputs 3-4)', 'type': 'socket', 'manual_ref': '15', 'x': 277.0, 'z': 21.5,
     'dia': 6.0, 'style': 'jack_3_5', 'surface': 'front', 'protrude': 0.8, 'conf': {'pos': 'photo', 'size': 'est', 'tol_mm': {'pos': 1.5, 'size': 1.0}}, 'src': FRONTSRC}],
    'prints': [
    {'kind': 'printed_box', 'rect_xz': [178.0, FOOT, 299.0, TOP_Z], 'color': '#29292c', 'note': 'flat centre panel (about 121 mm wide); the deck parts of the front are sculpted with concave sweeps'},
    {'kind': 'printed_line', 'rect_xz': [177.8, FOOT, 178.2, TOP_Z], 'color': '#0c0c0d'},
    {'kind': 'printed_line', 'rect_xz': [298.8, FOOT, 299.2, TOP_Z], 'color': '#0c0c0d'},
    {'kind': 'recess', 'rect_xz': [272.0, 16.5, 282.0, 26.5], 'r': 5.0, 'color': '#121214', 'note': 'round surround about 10 mm across'},
    {'kind': 'printed_icon', 'icon': 'headphones', 'rect_xz': [274.5, 8.0, 279.5, 12.5], 'color': '#d6d7da'},
    {'kind': 'brand_mark', 'rect_xz': [212.0, 10.0, 264.0, 25.0], 'note': 'maker logo centred on the front panel (not drawn)'}],
    'note': 'Only the headphone jack is on the front (manual p.29 item 15).'}
REAR = [('addon', 'Proprietary expansion port (reserved), mini-DIN', '12', 169.9, 21.8, 'din', 9.4, None),
        ('master_r', 'Master out R (RCA, red), outputs 1-2', '13', 220.8, 21.8, 'rca_red', 8.0, 'R'),
        ('master_l', 'Master out L (RCA, white), outputs 1-2', '13', 236.1, 21.8, 'rca_white', 8.0, 'L'),
        ('usb_b', 'USB-B 2.0 port (computer, bus power)', '14', 256.55, 21.2, 'usb_b', None, 'USB'),
        ('security_slot', 'Security lock slot (key-shaped)', None, 341.4, 18.7, 'kensington', None, None)]
rear = {'size_mm': [W, TOP_Z - FOOT], 'controls': [], 'prints': []}
for id_, nm, ref, u, z, st, dia, lab in REAR:
    c = {'id': f'rear.{id_}', 'name': nm, 'type': 'socket', 'manual_ref': ref, 'x': round(W - u, 2), 'x_rear_view': u, 'z': z, 'style': st, 'surface': 'rear',
         'conf': {'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 0.8, 'size': 1.0}}, 'src': REARSRC, 'print_label': False}
    if dia: c['dia'] = dia
    if st == 'din': c['surround'] = {'dia': 14.0}
    if st == 'usb_b': c['surround'] = {'w': 15.7, 'hgt': 14.4}; c['opening'] = {'w': 9.8, 'hgt': 8.7}
    if st == 'kensington': c.update(w=6.3, hgt=4.8, note='keyhole shape: 6.3 x 4.8 mm head with a tail, 16.3 mm overall (bonedo: "Sicherheitsschloss-Aufnahme")')
    if lab: c['label'] = lab
    rear['controls'].append(c)
RP = rear['prints']
RP += [{'kind': 'printed_box', 'rect_xz_rear_view': [157.4, 2.4, 319.0, 29.3], 'color': '#252528', 'note': 'separate centre rear panel that carries the sockets'},
       {'kind': 'recess', 'rect_xz_rear_view': [162.9, 14.8, 176.9, 28.8], 'r': 7.0, 'color': '#101012', 'note': 'round recess round the expansion port'},
       {'kind': 'recess', 'rect_xz_rear_view': [248.7, 14.0, 264.4, 28.4], 'r': 1.5, 'color': '#101012', 'note': 'recess round the USB-B port'},
       {'kind': 'printed_line', 'rect_xz_rear_view': [219.0, 12.5, 238.0, 12.8], 'color': '#cfd0d3', 'note': 'bracket over the MASTER legend'},
       {'kind': 'brand_mark', 'rect_xz_rear_view': [30.0, 11.0, 66.1, 21.0], 'note': 'software partner logo'},
       {'kind': 'brand_mark', 'rect_xz_rear_view': [94.1, 11.0, 129.9, 21.0], 'note': 'software partner logo'},
       {'kind': 'brand_mark', 'rect_xz_rear_view': [395.5, 11.0, 427.7, 21.0], 'note': 'maker logo'}]
for t, u, z, s in [('ADD-ON', 169.9, 11.5, 1.6), ('(RESERVED)', 169.9, 8.9, 1.4), ('R', 220.8, 14.5, 1.6), ('L', 236.1, 14.5, 1.6),
                   ('MASTER', 228.45, 10.9, 1.6), ('USB', 256.55, 10.5, 1.6)]:
    RP.append({'text': t, 'x_rear_view': u, 'x': round(W - u, 2), 'z': z, 'size': s})
rear['note'] = 'Order seen from behind, left to right: partner logos, expansion port, RCA R / L, USB-B, security slot, maker logo (rear render; QSG p.1 vector sketch agrees).'
SIDE_NOTE = 'end wall leaning out 1.65 mm toward the base, maker logo near the front; no controls (no straight end view exists; seen at an angle in the 3/4 renders)'
SRC34 = 'raw/photos-retailer/zzounds_DJ_Control_Inpulse_300_mk2_02_Main_855293-3dec3ad6ba51331af693c022bb426615.jpg; raw/photos-official/hercules_support_DJCInpulse300MK2_3-quarter_View_800x399.jpg'
left = {'size_mm': [D, TOP_Z - FOOT], 'controls': [], 'note': SIDE_NOTE,
        'prints': [{'kind': 'brand_mark', 'rect_yz': [195.0, 9.0, 262.0, 25.0], 'c': 'est', 'src': SRC34, 'note': 'maker logo printed on the end, toward the front (seen at an angle only)'}]}
right = {'size_mm': [D, TOP_Z - FOOT], 'controls': [], 'note': SIDE_NOTE,
         'prints': [{'kind': 'brand_mark', 'rect_yz': [195.0, 9.0, 262.0, 25.0], 'c': 'est', 'src': SRC34, 'note': 'maker logo printed on the end, toward the front (seen at an angle only)'}]}

# ------------------------------------------------------------------ body
FEET = [(9.65, 12.55), (238.35, 12.55), (467.05, 12.55), (9.65, 268.35), (238.35, 268.35), (467.05, 268.35)]
body = {
    'published': {
        'width_mm': [V(480, 'pub', SHOP, '"480 x 286 x 52 mm (W x D x H)"'), V(480, '3p', THOMANN), V(480, '3p', BONEDO), V(480, '3p', DDT)],
        'depth_mm': [V(286, 'pub', SHOP), V(286, '3p', THOMANN), V(286, '3p', BONEDO), V(286, '3p', DDT)],
        'height_mm': [V(52, 'pub', SHOP), V(52, '3p', THOMANN), V(52, '3p', BONEDO), V(52, '3p', DDT)],
        'weight_kg': [V(1.8, 'pub', SHOP, '4.0 lb'), V(1.8, '3p', THOMANN), V(1.8, '3p', BONEDO), V(1.8, '3p', DDT)],
        'conflicts': [
            'None between pages: maker shop, Thomann, bonedo and Digital DJ Tips all give 480 x 286 x 52 mm and 1.8 kg. The device list value 480 x 290 x 55 mm is in no saved page and is not used.',
            'Jog: bonedo text "Stattliche 140-mm-Jogwheels" but its spec box and Thomann say 150 mm. Measured: jog 140.6 mm, its dark well 148.9 mm, so the two figures describe the jog and the well.']},
    'measured': {
        'base_width_mm': V(480.0, 'pub', SHOP, 'underside photo: 762 x 453.5 px, ratio 1.680 = 480 / 286 (1.678)'),
        'base_depth_mm': V(286.0, 'pub', SHOP),
        'top_face_width_mm': V(W, 'photo', REARSRC, 'rear render: face 1585 px wide just under the top edge, 1596 px at the base (= 480 mm), so the top is 476.7 mm'),
        'top_face_depth_mm': V(D, 'photo', TOPSRC, 'measuring render outline 1580 x 935 px (ratio 1.690); 935 / 3.3145 = 282.1 mm'),
        'wall_flare_mm': V({'ends': 1.65, 'front_rear': 1.95}, 'photo', REARSRC + '; ' + UNDER, 'walls lean OUT toward the base (base larger than the top face)'),
        'top_face_above_desk_mm': V(TOP_Z, 'photo', REARSRC, 'near-level rear render (about 0.7 degrees elevation): body wall 29.0 mm plus 2.7 mm feet'),
        'body_height_mm': V(29.0, 'photo', REARSRC),
        'tallest_part_above_top_mm': V(18.1, 'photo', REARSRC, 'browser encoder; gain knobs 17.7, FX knobs 17.2, jogs about 11, keys 2.0-2.3. Top face 31.7 + 18.1 = 49.8 mm, published height 52 mm'),
        'scale_checks': [
            'Measuring render: outline ratio 1.690; with the top face at 476.7 mm wide it is 282.1 mm deep, 3.9 mm less than the 286 mm base, which matches the 1.95 mm flare at front and rear seen on the rear render.',
            'Jog well 148.9 mm (left and right) against 150 mm (Thomann, bonedo spec box): -0.7 %. Jog 140.6 mm against bonedo text 140 mm: +0.4 %.',
            'Tempo slot 42.3 mm against bonedo "40 mm kurzer Pitchfader" (travel, so the slot must be a little longer): consistent.',
            'Rear render: RCA pair at unit x 240.6 / 255.9 and the top render shows the same pair under the mixer strip at x 239-257.',
            'Height: tallest part 49.8 mm above the desk against 52 mm published (-4 %); the published figure is probably rounded up or measured with the knob tops rounded.',
            'Right deck = left deck + 296.7 to 297.2 mm (jog 297.2, pads 296.7, FX keys 297.0); each deck is placed from its own measurements.']},
    'silhouette_top': {'shape': 'rectangle with small chamfered corners', 'corner_radius_mm': V(3.0, 'photo', TOPSRC, 'corner chamfers about 3.5 mm in the top view; drawn as a 3 mm radius'),
                       'outline_mm': [[0, 0], [W, 0], [W, D], [0, D]], 'extras': 'small chamfer (about 1.2-1.5 mm) along the top edges'},
    'modules': [
        {'id': 'deck_left', 'rect': [0.0, 0.0, 178.0, D], 'note': 'dark textured plastic deck panel'},
        {'id': 'mixer_left', 'rect': [178.0, 0.0, 221.9, D], 'color': '#262629', 'note': 'mixer side panel, a shade lighter than the decks'},
        {'id': 'mixer_strip', 'rect': [221.9, 0.0, 254.5, 244.5], 'color': '#a3a4a7', 'r': 0.8, 'note': 'silver centre strip with the browser, master and VU (bright silver in the maker renders, mid grey in the real photos; drawn in between)'},
        {'id': 'mixer_right', 'rect': [254.5, 0.0, 298.5, D], 'color': '#262629'},
        {'id': 'mixer_strip_low', 'rect': [221.9, 244.5, 254.5, D], 'color': '#262629'},
        {'id': 'deck_right', 'rect': [298.5, 0.0, W, D]}],
    'seams': [
        {'x': 178.0, 'y0': 7.5, 'y1': 272.6, 'width_mm': 0.7, 'c': 'photo', 'note': 'deck / mixer joint (a screw dot at its front end, y 272.7)'},
        {'x': 298.5, 'y0': 7.5, 'y1': 272.6, 'width_mm': 0.7, 'c': 'photo', 'note': 'mixer / deck joint'}],
    'front_fascia': {'print': 'maker logo centred on a flat 121 mm centre panel (brand_mark)', 'controls': ['front.phones'],
                     'shape': 'deck parts of the front face are sculpted with concave sweeps that taper toward the centre panel (photos bonedo 12, Thomann 17904018)'},
    'feet': {'count': 6, 'shape': 'round rubber feet', 'diameter_mm': V(14.0, 'photo', UNDER), 'height_mm': V(FOOT, 'photo', REARSRC),
             'centres_mm': [{'x': x, 'y': y} for x, y in FEET], 'conf': {'pos': 'photo', 'tol_mm': {'pos': 3.0}}, 'src': UNDER,
             'note': 'four near the corners and two on the centre line front and rear (underside photo, mirrored to the top frame; middle pair x is an estimate +-3 mm)'},
    'underside': {'screws': V('about 14 screw holes', 'photo', UNDER), 'label': {'text': ['maker label with FC, CE and UKCA marks (not legible at 800 px)'], 'rect_mm': [190, 120, 290, 170], 'c': 'photo'},
                  'finish': V('black plastic', 'photo', UNDER), 'features': ['two round bosses under the jogs', 'a stepped centre section near the rear (x about 157-320)']},
    'side_insets': [],
    'top_plate_finish': 'decks: matte dark textured plastic; mixer side panels a shade lighter; silver centre strip; glossy black VU window',
    'engine': {'body_color': '#18181a', 'face_color': '#1b1b1d', 'top_color': '#202022', 'legend_color': WHITE, 'legend_dim_color': DIM,
               'top_roughness': 0.8}}

materials = [
    {'part': 'chassis', 'material': V('plastic', '3p', DDT, '"a lightweight, relatively small plastic box"'), 'finish': 'matte black / dark grey, textured', 'color': '#1c1c1e'},
    {'part': 'top panel', 'material': V('plastic, textured', 'est', TOPSRC), 'finish': 'dark charcoal decks, lighter mixer sides, silver centre strip', 'color': '#29292b'},
    {'part': 'knobs', 'material': V('plastic', 'est', TOPSRC), 'finish': 'black ribbed body with a grey cap and white pointer; filter knobs with a chrome rim', 'color': '#18181a'},
    {'part': 'keys', 'material': V('rubber-feel plastic', 'est', TOPSRC), 'finish': 'dark caps, lit frames and legends (red, green, blue-white)', 'color': '#151517'},
    {'part': 'pads', 'material': V('rubber, white, backlit', 'pub', SHOP, '"White rubber pads"; bonedo: "Gummipads"'), 'finish': 'white unlit, red-lit in the renders', 'color': '#e9e9e6'},
    {'part': 'jog', 'material': V('plastic, touch-sensitive top', 'pub', MAN, 'manual p.15 (PDF): top and ring are touch areas'), 'finish': 'black, vinyl-style grooves on top, notched skirt', 'color': '#1d1d1f'},
    {'part': 'fader caps', 'material': V('plastic', 'est', TOPSRC), 'finish': 'dark grey, ridged, white index line', 'color': '#38383b'},
    {'part': 'feet', 'material': V('rubber', 'est', UNDER), 'finish': 'black, round', 'color': '#111112'}]

specs = {
    'release': [V('shown at NAMM 2022 (news dated 2022-06-03); market launch 22 September', '3p', 'raw/pages/news_bonedo_namm2022.txt'),
                V('"available as of the end of this month" (launch news)', '3p', 'raw/pages/news_digitaldjtips_now-with-serato.txt')],
    'price': [V('EUR 199.99 / GBP 179.99 (recommended)', '3p', 'raw/pages/news_bonedo_namm2022.txt'), V('USD / GBP / EUR 199 street', '3p', 'raw/pages/news_digitaldjtips_now-with-serato.txt'),
              V('EUR 195 at test time', '3p', BONEDO)],
    'software': [V('Serato DJ Lite and DJUCED included (Serato DJ Pro compatible)', 'pub', SHOP), V('VirtualDJ mapping', '3p', 'raw/pages/virtualdj_manual_index.txt')],
    'decks': 2, 'channels': 2,
    'pads': V('16 pads, 8 per deck, 20.6 x 20.4 mm measured; 4 mode keys per deck give 8 modes with Shift', 'pub', MAN, 'pad size measured on the render'),
    'jog': {'touch': 'top and ring', 'diameter_mm': [V(150, '3p', THOMANN), V(150, '3p', BONEDO, 'spec box "150-mm-Jogwheel je Deck"'), V(140, '3p', BONEDO, 'text "Stattliche 140-mm-Jogwheels"'),
                                                   V(140.6, 'photo', TOPSRC, 'jog; the well round it is 148.9 mm')]},
    'faders': {'tempo_mm': V(40, '3p', BONEDO, '"ein 40 mm kurzer Pitchfader"'), 'channel_slot_mm': V(43.2, 'photo', TOPSRC), 'crossfader_slot_mm': V(42.4, 'photo', TOPSRC),
               'tempo_ranges': V('DJUCED +-6 to +-100 %; Serato 8 / 16 / 50 %', 'pub', MAN, 'SHIFT + Q')},
    'fx': V('per deck: FX ON key, DEPTH and BEAT knobs; FILTER knob per channel', 'pub', MAN),
    'light_guides': V('Beatmatch Guide: tempo arrows by each tempo fader and phase arrows under each jog', 'pub', MAN),
    'audio': {'resolution': V('24 bit / 44.1 kHz', 'pub', SHOP), 'master_out': V('2 x RCA, 5 dBu at 1 kOhm, THD+N < 0.01 %', 'pub', MAN, 'specs page'),
              'headphones': V('3.5 mm stereo mini-jack (front), 5 dBu into 32 Ohm, THD+N < 0.017 %', 'pub', MAN)},
    'power': V('USB bus power (USB-B)', 'pub', MAN),
    'box_contents': [V('controller, braided USB cable, DJUCED and Serato DJ Lite, manual, warranty information', 'pub', SHOP)]}

io = [{'panel': 'rear', 'id': c['id'], 'type': c['style'], 'role': c['name'], 'count': 1} for c in rear['controls']] + \
     [{'panel': 'front', 'id': c['id'], 'type': c['style'], 'role': c['name'], 'count': 1} for c in front['controls']]

internals = {'known': ['USB-MIDI controller with a built-in 4-output audio interface (master = outputs 1-2, headphones = outputs 3-4), 24 bit / 44.1 kHz (manual).',
                       'USB bus powered through the USB-B port; the USB cable is removable (bonedo).',
                       'Jog top and ring are touch-sensitive (manual).', 'No radio.',
                       'Proprietary expansion port on the rear, marked reserved (manual item 12).'],
             'not_known': ['board layout and chip set', 'fader, pot and encoder part numbers', 'touch sensor design', 'firmware details'],
             'note': 'No teardown, service manual, parts list or FCC photos found (raw/NOT-FOUND.md).'}

models_3d = {'exact': None, 'nearest': [], 'searched': ['Sketchfab API', 'GrabCAD', 'Thingiverse (403)', 'Printables (403)', 'TurboSquid (403)', 'CGTrader (empty answer)'],
             'technique_refs': 'see /mnt/project-files/gear-builder/refs3d/TECHNIQUES.md'}

src = json.load(open(os.path.join(ROOT, 'raw/sources.json')))
reference_files = [s for s in src if s.get('file')]
reference_links = [s for s in src if not s.get('file')]

gaps = ['No view of the end faces; they are drawn plain.',
        'The walls flare out toward the base (1.65 mm at the ends, about 1.95 mm front and rear); the model uses a straight box at the top-face size.',
        'The front face of each deck is a sculpted concave sweep; the model draws a flat face with a lighter centre panel.',
        'Fader cap heights and travel are not published (bonedo gives 40 mm for the tempo fader); cap heights are estimates.',
        'Filter knob height is an estimate; other heights come from the near-level rear render (+-1.5 mm).',
        'Middle feet x position is an estimate (+-3 mm); the underside photo is 800 px.',
        'Underside label text is not legible at 800 px.',
        'The two product numbers on the support page (4780944, 4780945) are not explained.']

identity = {
    'brand': 'Hercules', 'model': 'DJControl Inpulse 300 MK2',
    'maker': V('Guillemot Corporation S.A. (Hercules brand), France', 'pub', 'raw/pages/hercules_support_product-page.txt', 'page footer: "Hercules is a registered trademark of Guillemot Corporation S.A."'),
    'category': 'controller', 'decks': 2, 'mixer_channels': 2,
    'year_released': V(2022, '3p', 'raw/pages/news_bonedo_namm2022.txt', 'shown at NAMM 2022, launch 22 September'),
    'item_no': V(['4780944', '4780945'], 'pub', 'raw/pages/hercules_support_product-page.txt', '"Product number 4780944 4780945"'),
    'naming': 'Show as "in the style of a 2-channel DJ controller"; never as the maker\'s or as affiliated.',
    'variants': [
        {'name': 'Product numbers 4780944 and 4780945', 'c': 'pub', 'src': 'raw/pages/hercules_support_product-page.txt',
         'differs': 'both listed for this model on the support page; no difference is described (probably regional packaging). No Red or Silver edition exists for the MK2 as far as the saved pages show.'},
        {'name': 'DJControl Inpulse 300 (2018, MK1)', 'c': '3p', 'src': 'raw/pages/review_digitaldjtips_inpulse300-MK1.txt; raw/pages/review_crossfader_inpulse300-MK1.txt',
         'differs': 'a different unit (earlier version): thicker jogs, different pads and markings; not a variant of this model'}],
    'sibling': 'Inpulse 200 MK2 (smaller) and Inpulse 500 (larger) of the same family'}

dossier = {
    'schema_version': '1.1', 'id': 'djcontrol-inpulse-300-mk2', 'generated': '2026-12-18', 'identity': identity,
    'coordinate_system': {'units': 'mm', 'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ',
                          'front': 'x as on top, z up from the desk', 'rear': 'x in the unit frame (mirrored in a rear view); x_rear_view from the viewer\'s left; z up from the desk',
                          'left_panel': 'y as on top, z up from the desk', 'right_panel': 'y as on top, z up from the desk',
                          'heights': f'h is height above the top face; the top face is {TOP_Z} mm above the desk on its {FOOT} mm feet',
                          'note': 'Sockets are on the rear face except the headphone jack on the front. The top face is 476.7 x 282.1 mm; the base is 480 x 286 mm.'},
    'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party', 'drw': 'measured on a to-scale maker drawing (none exists for the top: only raster pictures)',
                        'photo': 'measured on the partner\'s straight-down render (3.3145 px/mm) or the square-on rear render, or on retailer photos scaled by the published size',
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
