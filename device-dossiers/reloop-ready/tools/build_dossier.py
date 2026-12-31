"""Build the Reloop Ready dossier.json and layout-top.csv from values measured on the maker's to-scale
vector drawing (instruction manual, English page 3), cross-checked on the maker's top render and real photos.

usage: python3 -I build_dossier.py <raw/sources.json> <out dir>
All numbers below were read off the vector paths with tools/measure_drawing.py (scale: 314.14 pt = 220 mm).
"""
import json, sys, csv, datetime

MAN = 'raw/manuals/reloop-ready_instruction-manual.pdf#page=3'
TP = 'raw/photos-official/reloop_TP.jpg'
REAL = 'raw/photos-retailer/thomann_18588910_800.jpg'
W, D = 315.0, 220.0
DX = 196.49  # right deck = left deck moved right, not mirrored
TOPZ = 29.0  # top face above the desk

def V(v, c, src=None, note=None):
    d = {'v': v, 'c': c, 'src': src}
    if note: d['note'] = note
    return d

def conf(pos='drw', size='drw', h='drw', tp=0.3, ts=0.3, th=0.5):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}

controls = []
def add(**c):
    c.setdefault('surface', 'top'); c.setdefault('conf', conf()); c.setdefault('src', MAN)
    controls.append(c); return c

# ---------------- decks ----------------
PAD_LABELS = [('HOT CUE', None), ('AUTO LOOP', None), ('MANUAL LOOP', None), ('SAMPLER', None),
              ('PITCH PLAY', 'PnT'), ('SCRATCH BANK', 'PRO'), ('LOOP ROLL', 'PRO'), ('BEAT GRID', 'PRO')]
PAD_COLORS = ['#ff3b3b', '#ff8a4c', '#2f9dff', '#e6f07a', '#3ee07a', '#c27cff', '#3ad8ff', '#4f6dff']  # lit as photographed (hot cue colours)
for side, dx, n in (('deck_left', 0.0, 1), ('deck_right', DX, 2)):
    X = lambda x: round(x + dx, 2)
    add(id=f'{side}.fx_level', section=side, type='knob', name=f'FX {n} level (wet/dry depth)', manual_ref='18', x=X(19.25), y=17.5,
        dia=12.0, skirt_dia=13.2, h=13.8, shape='round', style='knob_pointer', light=None, label='LEVEL', sublabel=None,
        scale={'dots': 7, 'end_ticks': True}, function='FX depth for the 3 effects of the FX unit', shift_fn=None,
        conf=conf(h='drw', th=0.7))
    for i, x in enumerate((39.25, 59.25, 79.25), 1):
        add(id=f'{side}.fx{i}_on', section=side, type='button', name=f'FX{i} ON', manual_ref='17', x=X(x), y=17.5, w=14.0, d=6.0, h=1.7,
            hole={'w': 14.86, 'd': 6.86}, face={'w': 12.96, 'd': 4.97}, shape='rounded_rect', style='framed', light='#ff3b3b', cap_text=f'FX{i} ON',
            label=None, sublabel='SEL', function='switch effect slot on/off', shift_fn='select the effect for this slot')
    add(id=f'{side}.loop', section=side, type='encoder', name='Loop encoder (push)', manual_ref='16', x=X(99.25), y=17.5, dia=12.0, skirt_dia=13.2,
        top_dia=10.0, h=13.8, shape='round', style='encoder_small', light=None, label='LOOP', side_label=['SIZE', 'SET'], sublabel='FX BEATS // TAP',
        function='turn: loop length 1/32 to 32 bars; push: loop on/off', shift_fn='turn: FX beats multiplier; push: tap tempo', conf=conf(h='drw', th=0.7))
    add(id=f'{side}.jog', section=side, type='jog_wheel', name='Jog wheel (touch-sensitive top, rim bend)', manual_ref='11', x=X(59.25), y=76.5,
        dia=95.0, ring_outer_dia=97.2, recess_dia=101.4, top_dia=88.3, h=7.0, hub_dia=None, display_dia=None, shape='round', style='jog_compact_scalloped',
        scallops=15, scallop_len_mm=11.5, top_ring={'inner_dia': 83.2, 'outer_dia': 87.4, 'color': '#d9dadc'},
        centre_print={'dash_rings': [{'r0': 14.0, 'r1': 16.0, 'count': 64}, {'r0': 16.4, 'r1': 18.2, 'count': 64}], 'arc_ring_r': 10.8, 'logo_dia': 18.0, 'logo': 'brand_mark (not drawn)'},
        light=None, touch='capacitive', top_surface='smooth black plastic, satin', edge='sloped ring with 15 finger scallops', label=None, sublabel='SKIP',
        profile='flat 88.3 mm top 7.0 mm above the panel; the side slopes down to 95 mm at the panel and carries 15 oval finger scallops; sits in a 101.4 mm recess ring',
        function='touch top: scratch (vinyl mode) or hold; rim: pitch bend', shift_fn='skip / fast search', conf=conf(h='drw', th=0.5))
    for i, (nm, x, icon, sub, col) in enumerate((('Vinyl', 12.5, 'record', ('SLIP', 'PRO'), '#ff3030'), ('Key Lock', 26.5, 'note', ('KEY SYNC', 'PnT'), '#ff3030'),
                                                  ('Parameter left', 92.0, 'arrow_left', ('PARAMETER 2', 'PRO'), '#e8e8ea'), ('Parameter right', 106.0, 'arrow_right', ('PARAMETER 2', 'PRO'), '#e8e8ea'))):
        cid = ['vinyl', 'key_lock', 'param_left', 'param_right'][i]
        add(id=f'{side}.{cid}', section=side, type='button', name=nm, manual_ref=['13', '14', '15', '15'][i], x=X(x), y=128.5, w=9.0, d=8.0, h=1.7,
            hole={'w': 9.8, 'd': 8.8}, face={'w': 7.96, 'd': 6.97}, shape='rounded_rect', style='framed_icon', light=col, cap_icon=icon,
            label=['VINYL', 'KEY LOCK', 'PARAMETER 1', 'PARAMETER 1'][i], sublabel=sub[0], sublabel_tag=sub[1],
            function=['jog mode: vinyl (scratch) or pitch bend', 'key lock on/off', 'parameter left (mode dependent)', 'parameter right (mode dependent)'][i],
            shift_fn=['slip mode (Serato DJ Pro)', 'key sync (Pitch n Time)', 'parameter 2 left', 'parameter 2 right'][i],
            note='The maker CGI (reloop_TP.jpg) shows the vinyl and key lock icons swapped; the manual drawing and the real photos agree with this record.' if i < 2 else None)
    for r, y in enumerate((152.25, 178.75)):
        for cidx, x in enumerate((19.5, 46.0, 72.5, 99.0)):
            k = r * 4 + cidx
            add(id=f'{side}.pad{k+1}', section=side, type='performance_pad', name=f'Performance pad {k+1}', manual_ref='12', x=X(x), y=y, w=23.0, d=23.0, h=1.7,
                hole={'w': 23.8, 'd': 23.8}, top={'w': 22.0, 'd': 22.0}, corner_r=1.4, shape='rounded_rect', style='pad_rgb', light='RGB', photo_color=PAD_COLORS[k],
                label=None, sublabel=PAD_LABELS[k][0], sublabel_tag=PAD_LABELS[k][1], function=f'pad {k+1}; with MODE held selects the {PAD_LABELS[k][0].lower()} mode',
                conf=conf(size='pub', h='drw'))
    for i, (nm, x, txt, col, sub) in enumerate((('Mode', 19.5, 'MODE', '#6c5cff', 'USER MODE'), ('Sync', 46.0, 'SYNC', '#e8e8ea', 'SYNC OFF'),
                                               ('Cue', 72.5, 'CUE', '#ff2d2d', 'START'), ('Play / Pause', 99.0, '>||', '#30dc55', 'CENSOR'))):
        add(id=f'{side}.{["mode", "sync", "cue", "play"][i]}', section=side, type='button', name=nm, manual_ref=str(19 + i), x=X(x), y=202.0, w=23.0, d=10.4, h=1.7,
            hole={'w': 23.8, 'd': 11.4}, face={'w': 21.96, 'd': 9.47}, shape='rounded_rect', style='framed', light=col, cap_text=txt, label=None, sublabel=sub,
            sublabel_tag='PRO' if i == 0 else None,
            function=['hold + pad: choose the pad mode', 'sync tempo to the other deck', 'temporary cue', 'play / pause'][i],
            shift_fn=['user mode (Serato DJ Pro)', 'sync off', 'jump to track start', 'censor (reverse while held)'][i])

# ---------------- mixer ----------------
for n, x, sx in ((1, 124.5, 135.5), (2, 190.5, 179.5)):
    add(id=f'mixer.pitch_{n}', section='mixer', type='pitch_fader', name=f'Tempo (pitch) fader, deck {n}', manual_ref='8', x=x, y=46.0,
        slot={'x': x, 'y0': 11.15, 'y1': 80.85, 'w': 3.0}, travel_mm=60, cap={'w': 14.1, 'd': 20.0, 'h': 11.0, 'color': '#1d1e21', 'finish': 'black, white centre line, stepped front'},
        scale={'x0': x - 6.6, 'x1': x + 6.6, 'y0': 16.0, 'y1': 76.0, 'ticks': 13, 'pitch_mm': 5.0, 'centre_y': 46.0, 'labels': ['-', '0%', '+']},
        h=11.0, shape='slot', style='pitch_60', light=None, label='TEMPO', sublabel=None, orientation='vertical', centre_detent=True,
        function='tempo; minus at the top, plus toward the DJ; centre click at 0 %',
        notes='60 mm travel matches the printed scale (16 to 76 mm) and bonedo\'s 60 mm; resolution about 3/100 % at +-8 % (bonedo)',
        conf=conf(h='est', th=2.0))
    for k, (nm, y, ref) in enumerate((('gain', 17.5, '1'), ('high', 41.5, '2'), ('low', 65.5, '2'))):
        add(id=f'mixer.{nm}_{n}', section='mixer', type='knob', name=f'{nm.title()} ({"trim" if nm == "gain" else "EQ"}), channel {n}', manual_ref=ref, x=sx + (10.0 if n == 1 else -10.0), y=y,
            dia=12.0, skirt_dia=13.2, h=13.8, shape='round', style='knob_pointer', light=None, label=nm.upper(), sublabel=None, scale={'dots': 11, 'centre_mark': nm != 'gain'},
            function='channel gain' if nm == 'gain' else f'{nm} EQ band', conf=conf(h='drw', th=0.7))
    add(id=f'mixer.load_{n}', section='mixer', type='button', name=f'Load deck {n}', manual_ref='4', x=sx, y=91.2, w=14.0, d=6.0, h=1.7, hole={'w': 14.8, 'd': 6.8},
        face={'w': 12.96, 'd': 4.97}, shape='rounded_rect', style='framed', light='#e8e8ea', cap_text='LOAD', label=None, sublabel=None, function='load the selected track')
    add(id=f'mixer.filter_{n}', section='mixer', type='knob', name=f'Filter, channel {n}', manual_ref='5', x=sx, y=112.5, dia=12.3, skirt_dia=16.0, h=13.5,
        shape='round', style='knob_pointer_skirt', light=None, label='FILTER', side_label=['LPF', 'HPF'], sublabel=None, scale={'arc': True, 'centre_mark': True},
        function='bipolar filter: left low-pass, right high-pass, off at 12 o\'clock', conf=conf(h='drw', th=0.8))
    add(id=f'mixer.cue_{n}', section='mixer', type='button', name=f'Headphone cue, channel {n}', manual_ref='6', x=119.5 if n == 1 else 195.5, y=112.5, dia=7.0,
        hole_dia=8.9, h=1.7, shape='round', style='round_icon', light='#ff3030', cap_icon='headphones', label='CUE', sublabel=None, function='send channel to headphones')
    add(id=f'mixer.channel_fader_{n}', section='mixer', type='channel_fader', name=f'Channel {n} fader', manual_ref='9', x=sx, y=158.0,
        slot={'x': sx, 'y0': 132.2, 'y1': 183.8, 'w': 3.0}, travel_mm=45, cap={'w': 20.0, 'd': 10.0, 'h': 16.7, 'color': '#1d1e21', 'finish': 'black fin cap, white index line'},
        scale={'x0': sx - 11.1, 'x1': sx + 11.1, 'y0': 135.45, 'y1': 180.55, 'ticks': 11}, h=16.7, shape='slot', style='channel_45', light=None, label=None, sublabel=None,
        orientation='vertical', mechanism='dual-rail slide pot (maker: "45 mm dual-rail")', function='channel volume', conf=conf(h='drw', th=0.5))
add(id='mixer.browse', section='mixer', type='encoder', name='Browse encoder (push)', manual_ref='3', x=157.5, y=91.0, dia=18.5, ring_dia=19.7, h=13.5, shape='round',
    style='encoder_large', light=None, label=None, side_label=['BROWSE', 'ENTER', 'BACK'], sublabel=None, function='turn: scroll library; push: enter',
    shift_fn='back', conf=conf(h='drw', th=0.7))
add(id='mixer.shift', section='mixer', type='button', name='Shift', manual_ref='7', x=157.5, y=112.5, w=14.0, d=6.0, h=1.7, hole={'w': 14.8, 'd': 6.8},
    face={'w': 12.89, 'd': 5.0}, shape='rounded_rect', style='framed', light='#e8e8ea', cap_text='SHIFT', label=None, sublabel=None, function='second layer')
add(id='mixer.crossfader', section='mixer', type='crossfader', name='Crossfader', manual_ref='10', x=157.5, y=203.0,
    slot={'y': 203.0, 'x0': 131.7, 'x1': 183.3, 'w': 3.0}, travel_mm=45, cap={'w': 10.0, 'd': 20.0, 'h': 16.7, 'color': '#1d1e21', 'finish': 'black fin cap, white index line'},
    scale={'x0': 135.0, 'x1': 180.0, 'y0': 191.2, 'y1': 214.8, 'ticks': 5}, h=16.7, shape='slot', style='crossfader_45', light=None, label=None, sublabel=None,
    orientation='horizontal', mechanism='dual-rail slide pot (maker: "45 mm dual-rail")', function='blend channel 1 and 2', conf=conf(h='drw', th=0.5))

# ---------------- side panels (y from the rear edge, z up from the desk) ----------------
SIDE_SRC = 'raw/manuals/reloop-ready_instruction-manual.pdf#page=3 (LEFT PANEL / RIGHT PANEL drawings)'
side_conf = {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.4, 'size': 0.4}}
left_panel = [
    {'id': 'left.kensington', 'name': 'Kensington lock slot', 'type': 'socket', 'manual_ref': '31', 'y': 14.0, 'z': 16.0, 'w': 3.0, 'hgt': 6.0, 'style': 'kensington', 'label': 'lock icon'},
    {'id': 'left.usb_b', 'name': 'USB-B PC / power port', 'type': 'socket', 'manual_ref': '30', 'y': 41.0, 'z': 12.6, 'w': 12.5, 'hgt': 11.5, 'opening': {'w': 8.45, 'hgt': 7.78}, 'style': 'usb_b', 'label': 'PC / POWER'},
    {'id': 'left.source_switch', 'name': 'USB source switch (PC / iOS)', 'type': 'switch', 'manual_ref': '29', 'y': 59.0, 'z': 12.1, 'w': 6.1, 'hgt': 4.6, 'protrude': 1.6, 'shape': 'slide', 'positions': 2, 'style': 'slide_2pos', 'label': 'PC  iOS'},
    {'id': 'left.usb_a', 'name': 'USB-A iOS port', 'type': 'socket', 'manual_ref': '28', 'y': 108.0, 'z': 11.0, 'w': 15.0, 'hgt': 7.5, 'opening': {'w': 12.5, 'hgt': 5.1}, 'style': 'usb_a', 'label': 'iOS'},
]
right_panel = [
    {'id': 'right.master_out_r', 'name': 'Master out R (RCA, red)', 'type': 'socket', 'manual_ref': '23', 'y': 34.0, 'z': 13.6, 'dia': 10.5, 'sleeve_dia': 8.3, 'protrude': 2.3, 'style': 'rca_red', 'label': 'MASTER OUT'},
    {'id': 'right.master_out_l', 'name': 'Master out L (RCA, white)', 'type': 'socket', 'manual_ref': '23', 'y': 48.0, 'z': 13.6, 'dia': 10.5, 'sleeve_dia': 8.3, 'protrude': 2.3, 'style': 'rca_white', 'label': 'MASTER OUT'},
    {'id': 'right.master_vol', 'name': 'Master volume', 'type': 'knob', 'manual_ref': '24', 'y': 62.5, 'z': 13.6, 'dia': 9.0, 'protrude': 9.9, 'style': 'side_knob_pointer', 'label': 'MASTER VOL', 'scale': '-inf .. max, 7 dots'},
    {'id': 'right.cue_mix', 'name': 'Headphone cue mix', 'type': 'knob', 'manual_ref': '25', 'y': 77.0, 'z': 13.6, 'dia': 9.0, 'protrude': 9.9, 'style': 'side_knob_pointer', 'label': 'CUE MIX', 'scale': 'cue .. mst, 7 dots'},
    {'id': 'right.cue_vol', 'name': 'Headphone volume', 'type': 'knob', 'manual_ref': '26', 'y': 91.5, 'z': 13.6, 'dia': 9.0, 'protrude': 9.9, 'style': 'side_knob_pointer', 'label': 'CUE VOL', 'scale': '-inf .. max, 7 dots'},
    {'id': 'right.headphones', 'name': 'Headphones out, 3.5 mm', 'type': 'socket', 'manual_ref': '27', 'y': 105.5, 'z': 9.6, 'dia': 5.5, 'hole_dia': 3.5, 'protrude': 0.6, 'style': 'jack_3_5', 'label': 'headphones icon'},
]
for c in left_panel + right_panel:
    c['surface'] = c['id'].split('.')[0]; c['conf'] = side_conf; c['src'] = SIDE_SRC

prints = [
    {'id': 'mixer.seam_left', 'kind': 'printed_line', 'rect': [113.77, 1.45, 113.95, 218.94], 'color': '#8a8c90', 'note': 'thin printed line between left deck and mixer (the top is one plate)'},
    {'id': 'mixer.seam_right', 'kind': 'printed_line', 'rect': [201.05, 1.45, 201.23, 218.94], 'color': '#8a8c90'},
    {'id': 'mixer.channel1_bar', 'kind': 'printed_box', 'rect': [113.8, 1.4, 156.9, 4.8], 'color': '#76787c', 'text': 'CHANNEL 1', 'text_color': '#ffffff'},
    {'id': 'mixer.channel2_bar', 'kind': 'printed_box', 'rect': [158.1, 1.4, 201.2, 4.8], 'color': '#76787c', 'text': 'CHANNEL 2', 'text_color': '#ffffff'},
    {'id': 'mixer.tempo_divider_1', 'kind': 'printed_line', 'rect': [134.58, 7.1, 134.76, 80.8], 'color': '#8a8c90'},
    {'id': 'mixer.tempo_divider_2', 'kind': 'printed_line', 'rect': [180.24, 7.1, 180.42, 80.8], 'color': '#8a8c90'},
    {'id': 'mixer.load_band', 'kind': 'printed_box', 'rect': [113.9, 83.0, 201.1, 99.0], 'color': '#76787c', 'note': 'grey band behind LOAD buttons with arrow marks; the browse encoder\'s ring cuts through it'},
    {'id': 'mixer.filter_dot_field', 'kind': 'printed_pattern', 'rect': [113.9, 99.0, 201.1, 131.0], 'color': '#5d5f63', 'note': 'square-dot screen behind the filter, cue and shift controls'},
    {'id': 'deck_left.fx_rule', 'kind': 'printed_line', 'rect': [31.8, 9.7, 88.5, 23.8], 'color': '#9a9ca0', 'note': 'thin rule from FX UNIT n to the loop encoder, dropping down at the right'},
    {'id': 'deck_left.skip_arc', 'kind': 'printed_arc', 'centre': [59.25, 76.5], 'r': 53.0, 'from_deg': -52, 'to_deg': -10, 'color': '#76787c', 'text': 'SKIP'},
    {'id': 'deck_left.jog_recess', 'kind': 'recess_ring', 'centre': [59.25, 76.5], 'r0': 47.5, 'r1': 50.7, 'color': '#0b0b0c'},
    {'id': 'deck_left.partner_logo', 'kind': 'brand_mark', 'rect': [28.1, 130.5, 70.9, 136.6], 'note': 'software partner wordmark; leave blank'},
    {'id': 'deck_right.maker_logo', 'kind': 'brand_mark', 'rect': [224.6, 130.8, 272.2, 136.6], 'note': 'maker logo in a frame; leave blank'},
    {'id': 'mixer.model_name', 'kind': 'brand_mark', 'rect': [145.5, 122.0, 169.5, 131.0], 'note': 'model name printed in large letters; leave blank'},
    {'id': 'deck_left.jog_logo', 'kind': 'brand_mark', 'centre': [59.25, 76.5], 'r': 9.5, 'note': 'maker mark in the centre of the jog'},
    {'id': 'deck_right.jog_logo', 'kind': 'brand_mark', 'centre': [255.74, 76.5], 'r': 9.5},
    {'id': 'edge_print_left', 'kind': 'printed_text', 'rect': [4.0, 39.6, 6.1, 109.1], 'text': ['USB', 'iOS'], 'note': 'vertical text near the left edge, marking where the side ports are'},
    {'id': 'edge_print_right', 'kind': 'printed_text', 'rect': [310.3, 36.5, 312.3, 110.2], 'text': ['MASTER OUT', 'MASTER VOL', 'CUE MIX', 'CUE VOL', 'HEADPHONES'], 'note': 'vertical text near the right edge, beside the side controls'},
]
for p in list(prints):
    if p['id'].startswith('deck_left.') and p['kind'] in ('printed_line', 'printed_arc', 'recess_ring'):
        q = json.loads(json.dumps(p)); q['id'] = p['id'].replace('deck_left', 'deck_right')
        if 'rect' in q: q['rect'] = [round(q['rect'][0] + DX, 2), q['rect'][1], round(q['rect'][2] + DX, 2), q['rect'][3]]
        if 'centre' in q: q['centre'] = [round(q['centre'][0] + DX, 2), q['centre'][1]]
        prints.append(q)

def main(sources_path, out):
    sources = json.load(open(sources_path))
    ref_files = [{k: s.get(k) for k in ('file', 'url', 'page_url', 'kind', 'view', 'source_type', 'owner', 'pixels', 'notes')} for s in sources if s.get('file')]
    ref_links = [{k: s.get(k) for k in ('url', 'page_url', 'kind', 'owner', 'notes')} for s in sources if not s.get('file')]
    d = {
        'schema_version': '1.1', 'id': 'reloop-ready', 'generated': datetime.date.today().isoformat(),
        'identity': {'brand': 'Reloop', 'model': 'Ready', 'maker': 'Reloop (Global Distribution GmbH & Co. KG, Muenster, Germany); assembled in China (underside label)',
                     'category': 'controller', 'decks': 2, 'mixer_channels': 2, 'year_released': V(2020, 'mem', None, 'announced late 2020 (memory, not checked); the bonedo test is dated 2021-06-03'),
                     'item_no': None, 'naming': 'Show as "in the style of a compact two-deck controller"; never as the maker\'s or as affiliated.',
                     'sibling': 'Reloop Buddy (smaller djay-focused unit, 18 mm pads)'},
        'coordinate_system': {
            'units': 'mm', 'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ',
            'left_panel': 'the left end face: y as on top (from the rear edge), z up from the desk', 'right_panel': 'the right end face: y as on top (from the rear edge), z up from the desk',
            'heights': f'h is height above the top face; the top face is {TOPZ} mm above the desk',
            'note': 'All I/O is on the two end faces; the front and rear faces are plain (front carries an embossed maker logo).'},
        'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party', 'drw': 'measured on the maker\'s to-scale vector drawing in the manual (scaled so the body depth is the published 220 mm)',
                            'photo': 'measured on a maker render or photo scaled by a published size', 'est': 'estimate', 'mem': 'model memory, not checked'},
        'body': {
            'published': {'width_mm': V(325, 'pub', 'raw/pages/reloop_product-page.txt'), 'depth_mm': V(220, 'pub', 'raw/pages/reloop_product-page.txt'),
                          'height_mm': V(48, 'pub', 'raw/pages/reloop_product-page.txt'), 'weight_kg': V(1.143, 'pub', 'raw/manuals/reloop-ready_instruction-manual.pdf', 'manual technical data; product page rounds to 1.14 kg'),
                          'conflicts': ['Weight: 1.143 kg (maker manual), 1.14 kg (maker page), 1.2 kg (Thomann), 1.1 kg (Digital DJ Tips).',
                                        'Pads: 23 x 23 mm (maker comparison page; matches the drawing), 24 mm (maker table on Amazon), 25 mm (bonedo).',
                                        'Jog: 95.0 mm at the panel and 88.3 mm flat top (drawing), 90 mm (maker table on Amazon), about 100 mm (bonedo, per the collecting run; not in the saved page).',
                                        'Width 325 mm counts the side knobs: the body is 315.0 mm and the right-side knobs stand 9.9 mm proud (drawing), 315 + 9.9 = 324.9 mm.',
                                        'Height 48 mm is more than the drawing shows: top face 29.0 mm plus the tallest caps 16.7 mm = 45.7 mm. The 2.3 mm gap may be thicker real feet or rounding.']},
            'measured': {
                'top_face_width_mm': V(315.0, 'drw', MAN), 'top_face_depth_mm': V(220.0, 'pub', MAN, 'the drawing is scaled so this equals the published depth'),
                'overall_width_with_side_knobs_mm': V(324.9, 'drw', MAN), 'top_face_above_desk_mm': V(TOPZ, 'drw', MAN),
                'top_plate_lip_mm': {'z0': 25.5, 'z1': 29.0, 'c': 'drw', 'note': 'the top plate edge is a 3.5 mm band that stands slightly proud of the walls below; its top edge is rounded about 1 mm'},
                'wall_draft_mm': {'at_z': [25.5, 1.9, 1.0], 'inset': [0.0, 2.1, 3.1], 'c': 'drw', 'note': 'the walls lean inward toward the bottom (about 5 degrees), then round off'},
                'feet_height_mm': V(1.0, 'drw', MAN), 'tallest_part_above_top_mm': V(16.7, 'drw', MAN, 'channel and cross fader caps'),
                'scale_checks': ['Channel faders: printed scale spans 45.1 mm, maker says 45 mm.', 'Pitch faders: scale spans 60.0 mm, bonedo says 60 mm.',
                                 'Pads: cap measures 23.0 mm, maker says 23 x 23 mm.', 'Overall width with side knobs 324.9 mm, maker says 325 mm.',
                                 'Maker top render (reloop_TP.jpg): body 1516 x 1059 px gives the same 315.0 x 220.0 mm at 4.813 px per mm.']},
            'silhouette_top': {'shape': 'rounded rectangle', 'corner_radius_mm': V(3.0, 'drw', MAN), 'outline_mm': [[0, 0], [W, 0], [W, D], [0, D]],
                               'extras': 'no bumpers or cheeks; plain slab. Side knobs and RCA jacks stick out of the right end; the source switch lever 1.6 mm out of the left end.'},
            'modules': [{'id': 'deck_left', 'rect': [0, 0, 113.86, D]}, {'id': 'mixer', 'rect': [113.86, 0, 201.14, D]}, {'id': 'deck_right', 'rect': [201.14, 0, W, D],
                         'note': 'the right deck is the left deck moved 196.49 mm to the right, not mirrored'}],
            'seams': [{'note': 'the top is one plate; the deck/mixer lines are printed, not joints (photos show no gap)', 'c': 'photo'},
                      {'note': 'the top plate meets the lower shell at z = 25.5 mm all round', 'c': 'drw'}],
            'end_caps': None,
            'front_fascia': {'print': 'embossed maker logo on the front face, left of centre (photo thomann_18588924)', 'controls': []},
            'feet': {'count': 4, 'shape': 'rectangular rubber strips', 'size_mm': V([8.0, 18.0], 'drw', MAN, 'length 18 mm from the side drawing; width 8 mm from the underside photo'),
                     'height_mm': V(1.0, 'drw', MAN), 'centres_mm': [{'x': 7.0, 'y': 23.0}, {'x': 308.0, 'y': 23.0}, {'x': 7.0, 'y': 178.0}, {'x': 308.0, 'y': 178.0}],
                     'conf': {'pos': 'photo', 'tol_mm': {'pos': 1.5}}, 'src': 'raw/photos-retailer/thomann_18588899_800.jpg'},
            'underside': {'screws': V(16, 'photo', 'raw/photos-retailer/thomann_18588899_800.jpg', 'about 16 screw holes; 2 more near the label'),
                          'label': {'text': ['Name: Reloop Ready', 'Voltage: DC IN 5V / 0.3A / 1.5W', 'Designed by Reloop Germany, Assembled in China', 'FC, UKCA, CE, WEEE marks'],
                                    'rect_mm': [118, 98, 198, 140], 'c': 'photo'}, 'finish': 'black textured plastic'},
            'side_insets': [{'face': 'left', 'y0': 30.25, 'y1': 64.75, 'z0': 1.0, 'z1': 18.5, 'r_top': 2.0, 'holds': ['usb_b', 'source_switch']},
                            {'face': 'left', 'y0': 96.5, 'y1': 119.5, 'z0': 1.0, 'z1': 18.5, 'r_top': 2.0, 'holds': ['usb_a']},
                            {'face': 'right', 'y0': 24.0, 'y1': 113.0, 'z0': 1.0, 'z1': 19.8, 'r_top': 2.0, 'holds': ['rca x2', 'knobs x3', 'headphones']}],
            'top_plate_finish': 'matte black, printed legends in white and mid grey'},
        'materials': [
            {'part': 'housing (top plate and shell)', 'material': V('plastic', '3p', 'raw/pages/review_digitaldjtips.txt', '"It is plastic but well built"'), 'finish': 'matte black, accurately painted (bonedo)', 'color': '#1b1b1d'},
            {'part': 'knob caps', 'material': V('plastic on plastic shafts', '3p', 'raw/pages/review_bonedo-de.txt', 'bonedo: caps sit on plastic posts'), 'finish': 'black, ribbed grip, white pointer line', 'color': '#161618'},
            {'part': 'performance pads', 'material': V('silicone rubber', 'pub', 'raw/pages/reloop_product-page.txt', '"16 large rubber customizable RGB performance pads"'), 'finish': 'translucent, soft-touch', 'color': 'clear grey off, RGB lit'},
            {'part': 'keys', 'material': V('rubber caps with lit legends and frames', 'photo', REAL), 'finish': 'black caps; the legend and a thin frame glow', 'color': '#141416'},
            {'part': 'jog top', 'material': V('plastic, touch-sensing', 'est', None), 'finish': 'satin black with a light grey ring and white centre print', 'color': '#121214'},
            {'part': 'fader caps', 'material': V('plastic', 'est', None), 'finish': 'black, white index line', 'color': '#1d1e21'},
            {'part': 'feet', 'material': V('rubber', 'photo', 'raw/photos-retailer/thomann_18588899_800.jpg'), 'finish': 'black', 'color': '#0f0f10'}],
        'specs': {
            'software': [V('Serato DJ Lite (included, unlocked)', 'pub', 'raw/pages/reloop_product-page.txt'), V('Serato DJ Pro (paid upgrade)', 'pub', 'raw/pages/reloop_product-page.txt'),
                         V('Algoriddim djay Pro on iOS / iPadOS', 'pub', 'raw/pages/reloop_product-page.txt'), V('VirtualDJ (factory mapping)', '3p', 'raw/pages/virtualdj_controls.txt')],
            'decks': 2, 'channels': 2, 'pads': V('16 RGB rubber pads, 8 per deck, 23 x 23 mm, not velocity sensitive (maker table: no velocity-dynamic pads)', 'pub', 'raw/pages/reloop_buddy-vs-ready.txt'),
            'pad_modes': V('4 in Serato DJ Lite (hot cue, auto loop, manual loop, sampler); 9 in DJ Pro (adds pitch play, scratch bank, loop roll, beat grid, user)', 'pub', 'raw/manuals/reloop-ready_instruction-manual.pdf'),
            'jog': {'touch': 'capacitive top', 'diameter_mm': [V(95.0, 'drw', MAN, 'at the panel; 88.3 mm flat top'), V(90, 'pub', 'raw/pages/retailer_amazon.txt', 'maker comparison table on Amazon'), V(100, '3p', 'raw/NOT-FOUND.md', 'about 100 mm overall, 85 mm touch surface, attributed to bonedo by the collecting run; not in the saved bonedo page text')]},
            'faders': {'channel_mm': V(45, 'pub', 'raw/pages/reloop_product-page.txt', 'dual-rail'), 'crossfader_mm': V(45, 'pub', 'raw/pages/reloop_product-page.txt', 'dual-rail'),
                       'pitch_mm': V(60, '3p', 'raw/pages/review_bonedo-de.txt', 'also 60.0 mm on the drawing scale'), 'pitch_resolution': V('about 0.03 % at +-8 %; "high-resolution"', '3p', 'raw/pages/review_bonedo-de.txt')},
            'fx': V('2 FX units, 3 effects each, on buttons, level knob, beats multiplier and tap on the loop encoder (Serato FX)', 'pub', 'raw/pages/reloop_product-page.txt'),
            'audio': {'resolution': V('24 bit / 48 kHz', 'pub', 'raw/pages/reloop_product-page.txt'), 'frequency_response': V('20 Hz - 20 kHz', 'pub', 'raw/pages/reloop_product-page.txt'),
                      'snr_db': V(95, 'pub', 'raw/pages/reloop_product-page.txt', 'USB'), 'thd': V('< 0.1 %', 'pub', 'raw/pages/reloop_product-page.txt'),
                      'outputs': ['master out RCA (unbalanced)', 'headphones 3.5 mm'], 'inputs': 'none (no mic, no line in)'},
            'power': {'spec': V('DC 5 V / 2 A on USB-B; draws 500 mA from a computer, 2 A in iOS mode', 'pub', 'raw/manuals/reloop-ready_instruction-manual.pdf'),
                      'label': V('DC IN 5V / 0.3A / 1.5W', 'photo', 'raw/photos-retailer/thomann_18588899_800.jpg', 'underside label'),
                      'ios_mode': V('needs a 5 V / 2 A supply on USB-B; optional supply item no. 243382', 'pub', 'raw/manuals/reloop-ready_instruction-manual.pdf')},
            'midi': V('class compliant USB MIDI; no published MIDI chart', 'est', None),
            'box_contents': V(['Reloop Ready', 'RCA cable', 'USB cable', 'instruction manual'], 'pub', 'raw/manuals/reloop-ready_instruction-manual.pdf'),
            'price': [V('$349.99 (Amazon and Guitar Center, saved 2026-12-17)', '3p', 'raw/pages/retailer_amazon.txt'), V('279 EUR (bonedo buy link, saved 2026-12-17)', '3p', 'raw/pages/review_bonedo-de.txt')]},
        'io': [{'panel': c['surface'], 'id': c['id'], 'type': c['style'], 'role': c['name'], 'count': 1} for c in left_panel + right_panel if c['type'] in ('socket', 'switch')],
        'top_panel': {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': prints,
                      'print_source': 'the printed legends in the 3D model are the manual drawing\'s grey fills, recoloured white on black, with brand_mark zones left out (tools/redraw.py)'},
        'left_panel': {'size_mm': [D, 25.5], 'controls': left_panel, 'prints': [{'text': 'PC / POWER', 'y': 41.0, 'z': 4.6}, {'text': 'PC  iOS', 'y': 59.0, 'z': 7.6}, {'text': 'iOS', 'y': 108.0, 'z': 5.0}, {'icon': 'lock K', 'y': 14.0, 'z': 9.0}]},
        'right_panel': {'size_mm': [D, 25.5], 'controls': right_panel, 'prints': [{'text': 'MASTER OUT', 'y': 41.0, 'z': 3.0}, {'text': 'MASTER VOL', 'y': 62.5, 'z': 3.0}, {'text': 'CUE MIX', 'y': 77.0, 'z': 3.0}, {'text': 'CUE VOL', 'y': 91.5, 'z': 3.0}, {'icon': 'headphones', 'y': 105.5, 'z': 15.5}]},
        'front_panel': {'controls': [], 'prints': [{'kind': 'brand_mark', 'note': 'embossed maker logo, left of centre'}]},
        'rear_panel': {'controls': [], 'prints': []},
        'internals': {
            'known': ['USB audio interface, 24 bit / 48 kHz, one stereo output pair plus headphones (maker).', 'USB hub-style iOS port: USB-A host port for iPhone / iPad, power from USB-B (maker).',
                      'No radio module and no FCC ID: the underside carries the FC supplier\'s declaration mark only (photo).',
                      'Faders: 45 mm dual-rail channel and crossfader (maker); 60 mm pitch with centre detent (bonedo).',
                      'Pads: silicone rubber over switches, RGB LEDs under each pad, not velocity sensitive (maker comparison table).',
                      'Jog: capacitive touch top plus an encoder on the rotating ring (manual: "reacts to body tension"; rim used for pitch bend).',
                      'Housing: about 16 screws from the underside (photo).'],
            'not_known': ['board layout, number of boards, chip set', 'fader, pot and encoder part numbers', 'jog bearing and encoder type', 'LED driver and power regulation',
                          'internal bracing and mounting'],
            'note': 'No teardown, service manual, spare-parts listing or FCC photos exist for this unit (see raw/NOT-FOUND.md).'},
        'models_3d': {'exact': None, 'nearest': [], 'searched': ['Sketchfab API', 'GrabCAD', 'Printables (bot check)', 'Thingiverse', 'CGTrader (403)', 'TurboSquid (403)'],
                      'technique_refs': 'see /mnt/project-files/gear-builder/refs3d/TECHNIQUES.md (compact controller slabs, fin fader caps)'},
        'reference_files': ref_files, 'reference_links': ref_links,
        'gaps': [
            'No straight-on front or rear view (both faces are plain; covered by the drawing\'s side views and photos).',
            'No teardown, service manual, schematic, spare parts or FCC photos: internals are function-level only.',
            'No MIDI implementation chart and no firmware notes.',
            'No 3D model of this unit anywhere searched.',
            'Heights: knob and cap heights come from the manual\'s side drawing; the pitch fader cap height (11 mm) is an estimate.',
            'Feet: length from the drawing, width and positions from one underside photo (about 1.5 mm).',
            'Pad and key lit colours are as photographed; the actual colours are set by software.',
            'Published height 48 mm is 2.3 mm more than the drawing shows.',
            'Knob grip pattern (number of ribs) estimated from renders.']}
    for c in controls + left_panel + right_panel:
        for k in [k for k, v in c.items() if v is None]: del c[k]
    json.dump(d, open(f'{out}/dossier.json', 'w'), indent=1, ensure_ascii=False)
    with open(f'{out}/layout-top.csv', 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['id', 'section', 'type', 'name', 'x', 'y', 'w', 'd', 'dia', 'h', 'light', 'label', 'sublabel', 'cap_text', 'manual_ref'])
        for c in controls: w.writerow([c['id'], c['section'], c['type'], c['name'], c['x'], c['y'], c.get('w', ''), c.get('d', ''), c.get('dia', ''), c.get('h', ''), c.get('light', c.get('photo_color', '')), c.get('label', ''), c.get('sublabel', ''), c.get('cap_text', c.get('cap_icon', '')), c.get('manual_ref', '')])
        for c in left_panel + right_panel: w.writerow([c['id'], c['surface'], c['type'], c['name'], f"y={c['y']}", f"z={c['z']}", c.get('w', ''), c.get('hgt', ''), c.get('dia', ''), c.get('protrude', ''), '', c.get('label', ''), '', '', c['manual_ref']])
    print('top', len(controls), 'left', len(left_panel), 'right', len(right_panel), 'prints', len(prints), 'refs', len(ref_files), len(ref_links))

if __name__ == '__main__': main(sys.argv[1], sys.argv[2])
