"""Turn a device dossier into pickable component templates.

usage: python3 -I build_components.py <dossier.json> <out components.json>

One template per distinct part on the device (same type, style and size). Each template lists the
instances it covers, its measured geometry, and the settings a user could edit, with value, range
and step. Row shape follows controller-library/component-templates.json so the builder's search box
can read both; the new fields are `instances`, `editable`, `fixed`, `placement` and `source`.
"""
import json, sys, re, collections

def P(key, label, kind, value=None, unit=None, lo=None, hi=None, step=None, options=None, note=None):
    d = {'key': key, 'label': label, 'kind': kind, 'value': value}
    if unit: d['unit'] = unit
    if lo is not None: d['min'] = lo
    if hi is not None: d['max'] = hi
    if step is not None: d['step'] = step
    if options: d['options'] = options
    if note: d['note'] = note
    return d

def g(c, *path, default=None):
    v = c
    for p in path:
        if not isinstance(v, dict) or p not in v: return default
        v = v[p]
    return v

def is_hex(v): return isinstance(v, str) and re.fullmatch(r'#[0-9a-fA-F]{6}', v) is not None

def editable(c):
    t = c['type']; st = c.get('style') or ''; E = []
    col = c.get('light') if is_hex(c.get('light')) else c.get('photo_color')
    legend = [P('label', 'Printed legend', 'text', c.get('label') or c.get('cap_text') or c.get('sublabel')),
              P('legend_position', 'Legend position', 'choice', 'on cap' if (c.get('cap_text') or c.get('cap_icon')) else ('above' if c.get('label') else ('below' if c.get('sublabel') else 'none')), options=['above', 'below', 'on cap', 'side', 'none'])]
    if c.get('sublabel') and (c.get('label') or c.get('cap_text') or c.get('cap_icon')):
        legend.append(P('sublabel', 'Second-function legend (printed below)', 'text', c['sublabel'] + (f" ({c['sublabel_tag']})" if c.get('sublabel_tag') else '')))
    if t in ('button', 'performance_pad') and 'w' in c:
        pad = t == 'performance_pad'
        E += [P('w', 'Width', 'length', c['w'], 'mm', 6, 60, 0.1), P('d', 'Depth', 'length', c.get('d', c.get('hgt')), 'mm', 4, 60, 0.1),  # a key on an end wall: width by height
              P('h', 'Height above panel', 'length', c.get('h', None if 'd' in c else c.get('protrude')), 'mm', 0.5, 8, 0.1),
              P('corner_radius', 'Corner radius', 'length', c.get('corner_r', 1.1 if pad else 1.0), 'mm', 0, 6, 0.1, note=None if 'corner_r' in c else 'estimate'),
              P('lighting', 'Lighting', 'choice', 'RGB' if pad else ('single colour' if col else 'none'), options=['none', 'single colour', 'RGB']),
              P('color', 'Lit colour (as photographed)', 'color', col)]
        if pad: E += [P('velocity', 'Velocity sensitive', 'bool', c.get('velocity'), note=None if 'velocity' in c else 'not confirmed for this unit'), P('surface', 'Surface', 'choice', 'silicone rubber', options=['silicone rubber', 'hard plastic'])] + legend[:1]
        else:
            E += [P('cap_style', 'Cap style', 'choice', {'framed': 'framed with text on the cap', 'framed_icon': 'framed with an icon on the cap', 'rect': 'flat lit cap'}.get(st, st or 'flat lit cap'), options=['flat lit cap', 'framed with text on the cap', 'framed with an icon on the cap', 'label box above', 'round'])]
            if c.get('cap_icon'): E += [P('icon', 'Icon on the cap', 'choice', c['cap_icon'], options=sorted({c['cap_icon'], 'record', 'note', 'arrow_left', 'arrow_right', 'headphones', 'play_pause', 'none'}))]
            E += legend
    elif t == 'button':  # round push buttons
        lit = st == 'round_icon'
        E += [P('dia', 'Diameter', 'length', c.get('dia'), 'mm', 6, 30, 0.1), P('bezel', 'Bezel', 'choice', 'none' if lit else 'metal', options=['metal', 'plastic', 'none'])]
        if lit: E += [P('hole_dia', 'Panel hole diameter', 'length', c.get('hole_dia'), 'mm', 6, 32, 0.1), P('lighting', 'Lighting', 'choice', 'single colour' if col else 'none', options=['none', 'single colour', 'RGB']),
                      P('color', 'Lit colour (as photographed)', 'color', col), P('icon', 'Icon on the cap', 'choice', c.get('cap_icon'), options=sorted({c.get('cap_icon') or 'none', 'headphones', 'none'}))]
        E += legend
    elif t in ('knob', 'rotary_switch', 'encoder', 'joystick'):
        E += [P('dia', 'Diameter', 'length', c.get('dia'), 'mm', 6, 40, 0.1), P('h', 'Height', 'length', c.get('h') or c.get('protrude'), 'mm', 6, 30, 0.5),
              P('skirt_dia', 'Skirt diameter', 'length', c.get('skirt_dia'), 'mm', 6, 45, 0.1)]
        if t == 'knob' and isinstance(c.get('scale'), dict):
            sc = c['scale']
            E += [P('cap', 'Cap', 'choice', 'pointer line only', options=['white', 'grey', 'lit', 'pointer line only', 'colour']), P('sweep_deg', 'Rotation sweep', 'angle', 270, 'deg', 180, 330, 5, note='standard pot sweep, not measured'),
                  P('scale_dots', 'Printed scale dots', 'int', sc.get('dots'), None, 0, 31, 1), P('centre_mark', 'Printed centre mark', 'bool', bool(sc.get('centre_mark'))),
                  P('centre_detent', 'Centre detent', 'bool', c.get('centre_detent'), note=None if c.get('centre_detent') is not None else 'not confirmed'),
                  P('grip', 'Grip', 'choice', 'ribbed', options=['ribbed', 'knurled', 'smooth', 'rubber'], note='rib count estimated from renders')]
        elif t == 'knob' and c.get('surface') in ('left', 'right'):
            E += [P('cap', 'Cap', 'choice', 'pointer line only', options=['white', 'grey', 'lit', 'pointer line only', 'colour']), P('protrude', 'Sticks out of the side by', 'length', c.get('protrude'), 'mm', 3, 25, 0.1),
                  P('mount', 'Mounting', 'choice', 'side panel', options=['top panel', 'side panel', 'front panel']), P('scale', 'Printed scale', 'text', c.get('scale'))]
        elif t == 'knob':
            E += [P('cap', 'Cap', 'choice', 'white' if 'white' in st else 'grey' if 'grey' in st else 'lit' if ('lit' in st or 'led' in st) else 'pointer line only', options=['white', 'grey', 'lit', 'pointer line only', 'colour']),
                  P('base_ring', 'Metal-look base ring', 'bool', 'ring' in st and st != 'fx_led_ring'),
                  P('led_ring', 'LED ring around the base', 'bool', st == 'fx_led_ring'), P('ring_dia', 'LED ring diameter', 'length', c.get('ring_dia'), 'mm', 10, 50, 0.1),
                  P('color', 'Light colour', 'color', col), P('sweep_deg', 'Rotation sweep', 'angle', 270, 'deg', 180, 330, 5, note='standard pot sweep, not measured'),
                  P('scale_dots', 'Printed scale dots', 'int', 11, None, 0, 31, 1), P('centre_detent', 'Centre detent', 'bool', None, note='not confirmed')]
        if t == 'encoder': E += [P('push', 'Push switch', 'bool', True), P('detents', 'Detents per turn', 'int', None, note='not published'), P('profile', 'Profile', 'choice', st, options=['encoder_small', 'encoder_large']),
                                 P('ring_dia', 'Printed ring diameter', 'length', c.get('ring_dia'), 'mm', 10, 50, 0.1), P('side_labels', 'Printed words around it', 'text_list', c.get('side_label'))]
        if t == 'rotary_switch': E += [P('positions', 'Positions', 'int', 2, None, 2, 12, 1)]
        if t == 'joystick': E += [P('axes', 'Directions', 'choice', '4-way + push', options=['4-way', '4-way + push', '8-way + push'])]
        E += legend
    elif t == 'jog_wheel':
        E += [P('dia', 'Outer diameter at the panel', 'length', c.get('dia'), 'mm', 60, 320, 0.1), P('top_dia', 'Flat top diameter', 'length', c.get('top_dia'), 'mm', 40, 310, 0.1),
              P('h', 'Height above panel', 'length', c.get('h'), 'mm', 4, 40, 0.1), P('hub_dia', 'Fixed centre hub diameter', 'length', c.get('hub_dia'), 'mm', 0, 150, 0.1),
              P('display_dia', 'Centre display diameter', 'length', c.get('display_dia'), 'mm', 0, 120, 0.1),
              P('top_surface', 'Top surface', 'choice', c.get('top_surface') or 'vinyl-style grooved disc', options=list(dict.fromkeys([c.get('top_surface') or 'vinyl-style grooved disc', 'vinyl-style grooved disc', 'brushed metal plate', 'smooth plastic', 'textured plastic']))),
              P('edge', 'Edge', 'choice', c.get('edge') or 'sloped ring with raised dots', options=list(dict.fromkeys([c.get('edge') or 'sloped ring with raised dots', 'sloped ring with raised dots', 'sloped ring with finger scallops', 'finger dimples', 'ribbed rim', 'plain']))),
              *([P('scallops', 'Finger scallops on the edge', 'int', c.get('scallops'), None, 0, 40, 1)] if 'scallops' in c else []),
              P('top_ring', 'Light-grey ring on the top (inner / outer mm)', 'text', f"{g(c, 'top_ring', 'inner_dia')} / {g(c, 'top_ring', 'outer_dia')}" if c.get('top_ring') else None),
              P('recess_dia', 'Panel recess diameter', 'length', c.get('recess_dia'), 'mm', 60, 330, 0.1),
              *([P('centre_print', 'Centre print', 'choice', 'dash rings', options=['none', 'dash rings', 'logo only', 'graphic'])] if c.get('centre_print') else []),
              P('dimple_rows', 'Rows of dots or dimples', 'int', c.get('dimple_rows'), None, 0, 8, 1), P('groove_rings', 'Groove rings on top', 'int', c.get('ring_count'), None, 0, 60, 1),
              P('motorised', 'Motorised', 'bool', 'motor' in st and 'static' not in st), P('touch', 'Touch sensing', 'choice', c.get('touch') or 'capacitive', options=['capacitive', 'mechanical press', 'none']),
              P('light_ring', 'Light ring', 'choice', c.get('light_ring') or 'none', options=['none', 'single colour', 'RGB', 'needle position']), P('color', 'Light colour', 'color', col)]
    elif t in ('pitch_fader', 'channel_fader', 'crossfader'):
        cap = c.get('cap', {}); sl = c.get('slot', {}); sc = c.get('scale', {})
        slot_len = abs((sl.get('y1', 0) - sl.get('y0', 0)) or (sl.get('x1', 0) - sl.get('x0', 0)))
        E += [P('travel', 'Travel', 'choice', tv(c.get('travel_mm')), 'mm', options=[30, 45, 60, 100], note='standard fader sizes'), P('slot_length', 'Slot length', 'length', round(slot_len, 1), 'mm', 30, 130, 0.1),
              P('slot_width', 'Slot width', 'length', sl.get('w'), 'mm', 1.5, 5, 0.1), P('orientation', 'Orientation', 'choice', c.get('orientation'), options=['vertical', 'horizontal']),
              P('cap_w', 'Cap width', 'length', cap.get('w'), 'mm', 5, 30, 0.1), P('cap_d', 'Cap depth', 'length', cap.get('d'), 'mm', 5, 30, 0.1), P('cap_h', 'Cap height', 'length', cap.get('h'), 'mm', 6, 25, 0.5),
              P('cap_color', 'Cap colour', 'color', cap.get('color')), P('cap_finish', 'Cap finish', 'text', cap.get('finish')), P('ticks', 'Printed scale ticks', 'int', sc.get('ticks'), None, 0, 41, 1),
              P('centre_mark', 'Centre mark or LED', 'bool', t == 'pitch_fader'), P('mechanism', 'Mechanism', 'choice', 'contactless magnetic' if 'mag' in st else (c.get('mechanism') or '').split(' (')[0] or None, options=['carbon track', 'conductive plastic', 'dual-rail slide pot', 'contactless magnetic', 'optical'], note=None if ('mag' in st or c.get('mechanism')) else 'not published for this part'),
              *([P('centre_detent', 'Centre click', 'bool', c['centre_detent'])] if 'centre_detent' in c else []),
              P('tension_adjust', 'Tension adjustable', 'bool', 'mag' in st)] + legend[:1]
    elif t == 'paddle_lever':
        E += [P('w', 'Lever width', 'length', c.get('w'), 'mm', 8, 40, 0.1), P('d', 'Lever depth', 'length', c.get('d'), 'mm', 3, 15, 0.1), P('h', 'Height', 'length', c.get('h'), 'mm', 8, 30, 0.5),
              P('positions', 'Positions', 'choice', 'latch / off / momentary', options=['latch / off / momentary', 'on / off', 'momentary only']), P('cap_color', 'Cap colour', 'color', g(c, 'cap', 'color')),
              P('light_bar', 'Light bar in the cap', 'bool', True)] + legend[:1]
    elif t == 'display':
        o = (c.get('oleds') or [{}])[0]
        E += [P('w', 'Window width', 'length', c.get('w'), 'mm', 10, 300, 0.1), P('d', 'Window depth', 'length', c.get('d'), 'mm', 5, 200, 0.1),
              P('panels', 'Display modules behind the window', 'int', len(c.get('oleds') or []) or 1, None, 1, 8, 1), P('panel_w', 'Active area width', 'length', o.get('w'), 'mm'), P('panel_d', 'Active area depth', 'length', o.get('d'), 'mm'),
              P('technology', 'Technology', 'choice', 'mono OLED' if 'oled' in st else (c.get('technology') or 'colour LCD'), options=['mono OLED', 'colour LCD', 'touch LCD', '7-segment LED'])]
    elif t == 'led_meter':
        L = c.get('leds', {})
        E += [P('count', 'LEDs per column', 'int', L.get('count'), None, 2, 24, 1), P('columns', 'Columns', 'int', len(L.get('columns') or [1]), None, 1, 4, 1), P('pitch', 'LED spacing', 'length', L.get('pitch'), 'mm', 2, 10, 0.1),
              P('led_dia', 'LED diameter', 'length', L.get('dia'), 'mm', 1, 6, 0.1), P('colors', 'Colours from the top', 'color_list', L.get('colors')), P('scale', 'Printed scale', 'text_list', L.get('scale'))]
    elif t == 'switch':
        E += [P('shape', 'Kind', 'choice', c.get('shape'), options=['toggle', 'slide', 'rocker']), P('positions', 'Positions', 'int', c.get('positions'), None, 2, 4, 1),
              P('w', 'Width', 'length', c.get('w'), 'mm', 2, 20, 0.1), P('h', 'Height', 'length', c.get('h') or c.get('protrude'), 'mm', 1, 15, 0.5)] + legend
    elif t in ('socket', 'terminal'):
        E += [P('connector', 'Connector', 'choice', st, options=sorted({st, 'rca_white', 'rca_red', 'xlr_male_black', 'combo_xlr_trs_black', 'jack_6_35', 'jack_3_5', 'usb_a', 'usb_b', 'usb_c', 'iec_c14', 'dc_barrel', 'kensington'})),
              P('dia', 'Diameter', 'length', c.get('dia'), 'mm'), P('w', 'Width', 'length', c.get('w'), 'mm'), P('hgt', 'Height', 'length', c.get('hgt'), 'mm'), P('protrude', 'Sticks out by', 'length', c.get('protrude'), 'mm')] + legend[:1]
    else:
        E += [P(k, k, 'length', v, 'mm') for k, v in c.items() if k in ('w', 'd', 'h', 'dia') and isinstance(v, (int, float))] + legend
    return [e for e in E if not (e['value'] is None and e['kind'] in ('length', 'color', 'text', 'color_list', 'text_list') and 'note' not in e)]

FIXED = {
    'jog_wheel': ['needs clear panel area of its outer diameter plus about 4 mm', 'a centre display needs the hub to stay fixed while the platter turns'],
    'pitch_fader': ['slot length is travel plus about 11 mm', 'needs the same depth of clear panel under it'],
    'channel_fader': ['slot length is travel plus about 10 mm'], 'crossfader': ['slot length is travel plus about 7 mm'],
    'performance_pad': ['pads sit in a grid; spacing between pads is part of the grid, not the pad'],
    'knob': ['needs about 5 mm of finger room all round'], 'socket': ['connector sizes are standards and do not scale'],
}
NAMES = {'button': 'Lit key', 'performance_pad': 'Performance pad', 'knob': 'Knob', 'encoder': 'Push encoder', 'rotary_switch': 'Rotary selector', 'joystick': 'Mini joystick', 'jog_wheel': 'Jog wheel',
         'pitch_fader': 'Tempo (pitch) fader', 'channel_fader': 'Channel fader', 'crossfader': 'Crossfader', 'paddle_lever': 'FX paddle', 'display': 'Display', 'led_meter': 'Level meter', 'switch': 'Switch', 'socket': 'Socket', 'terminal': 'Terminal',
         'touch_strip': 'Touch strip'}

def tv(v): return v.get('v') if isinstance(v, dict) else v  # travel_mm may be {v, c, src}

def size_key(c):
    if 'dia' in c: return ('dia', round(c['dia'], 0))
    if 'cap' in c and isinstance(c['cap'], dict) and 'w' in c['cap']: return ('cap', round(c['cap'].get('w', 0)), round(c['cap'].get('d', 0)), tv(c.get('travel_mm')))
    if 'w' in c: return ('wd', round(c['w'], 0), round(c.get('d', c.get('hgt', 0)) or 0, 0))
    return ('n',)

def size_text(c):
    if tv(c.get('travel_mm')): return f"{tv(c['travel_mm']):g} mm"
    if 'dia' in c: return f"{c['dia']:g} mm"
    if 'w' in c: return f"{c['w']:g} x {c.get('d', c.get('hgt', 0)):g} mm"
    return ''

def slug(s): return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')

def main(src, out):
    d = json.load(open(src)); dev = d['id']; ident = d.get('identity', {})
    brand = g(ident, 'brand', 'v') or ident.get('brand') or ''; model = g(ident, 'model', 'v') or ident.get('model') or ''
    if isinstance(brand, dict): brand = brand.get('v')
    if isinstance(model, dict): model = model.get('v')
    groups = collections.OrderedDict()
    for surf in ('top_panel', 'front_panel', 'rear_panel', 'left_panel', 'right_panel'):
        for c in d.get(surf, {}).get('controls', []):
            if surf in ('left_panel', 'right_panel'): c = dict(c, surface=surf.split('_')[0])
            # keys that differ only by a number in the legend (FX1 ON, FX2 ON) are one part
            k = (c['type'], c.get('style'), size_key(c), re.sub(r'\d', '#', c.get('cap_text')) if c.get('style') == 'framed' and c.get('cap_text') else None)
            groups.setdefault(k, []).append((surf.split('_')[0], c))
    rows = []; used = set()
    for k, items in groups.items():
        surf, c = items[0]; t = c['type']; st = c.get('style') or ''
        base = NAMES.get(t, t.replace('_', ' ').title())
        if t == 'button' and 'w' not in c: base = 'Push button'
        qual = {'framed': f"with '{c.get('cap_text')}' on the cap" if c.get('cap_text') else 'framed cap', 'white_cap_ring': 'white cap, metal-look ring', 'white_cap_small': 'white cap', 'grey_cap_ring': 'grey cap, metal-look ring', 'grey_cap': 'grey cap', 'grey_cap_small': 'small, grey cap',
                'blue_lit': 'lit cap', 'fx_led_ring': 'with LED ring', 'small_pointer': 'small, pointer line', 'oled_strip': 'OLED strip', 'oled_single': 'single OLED', 'led_8': '8 LEDs', 'led_8x2': '2 x 8 LEDs',
                'framed_icon': 'icon on the cap', 'round_icon': 'round, lit, icon on the cap', 'knob_pointer': 'pointer line', 'knob_pointer_skirt': 'pointer line, wide skirt',
                'side_knob_pointer': 'side-mounted, pointer line', 'jog_compact_scalloped': 'compact, finger scallops',
                'pitch_60': 'centre click', 'crossfader_45': 'dual-rail, fin cap', 'kensington': 'lock slot',
                'mini_toggle': 'mini toggle', 'bat_toggle': 'bat toggle', 'mini_bat_toggle': 'mini bat toggle', 'slide_3pos': '3-position slide', 'slide_2pos': '2-position slide', 'slide_2pos_vertical': '2-position slide, vertical', 'crossfader_mag': 'contactless magnetic'}.get(st, st.replace('_', ' ') if t in ('socket', 'terminal') else '')
        if st == 'framed':
            texts = [x for x in dict.fromkeys(i.get('cap_text') for _, i in items) if x]
            if len(texts) > 1: qual = 'with ' + ' / '.join(f"'{x}'" for x in texts) + ' on the cap'
        name = f"{base}, {size_text(c)}" + (f", {qual}" if qual and qual not in ('rect',) else '')
        # role hint from the instances, when they share one
        roles = sorted({re.sub(r'^(deck_left|deck_right|mixer|front|rear|left|right)\.', '', i['id']) for _, i in items})
        sid = slug(f"{t}-{st}-{size_text(c)}" + (f"-{re.sub(r'[0-9]', '', c.get('cap_text') or '')}" if st == 'framed' and c.get('cap_text') else '')); n = 2
        while sid in used: sid = f"{sid}-{n}"; n += 1
        used.add(sid)
        conf = c.get('conf') if isinstance(c.get('conf'), dict) else {}
        dims = {kk: tv(c[kk]) for kk in ('w', 'd', 'h', 'dia', 'skirt_dia', 'top_dia', 'hub_dia', 'display_dia', 'ring_outer_dia', 'recess_dia', 'hole_dia', 'hgt', 'protrude', 'travel_mm', 'ring_dia') if isinstance(tv(c.get(kk)), (int, float))}
        for kk in ('hole', 'face', 'top'):
            if isinstance(c.get(kk), dict): dims[kk] = {a: b for a, b in c[kk].items() if isinstance(b, (int, float))}
        for kk in ('cap', 'slot'):
            if isinstance(c.get(kk), dict): dims[kk] = {a: b for a, b in c[kk].items() if isinstance(b, (int, float)) and a in ('w', 'd', 'h')}
        if 'slot' in dims: dims['slot']['length'] = round(abs((c['slot'].get('y1', 0) - c['slot'].get('y0', 0)) or (c['slot'].get('x1', 0) - c['slot'].get('x0', 0))), 1)
        row = {
            'id': f"{dev}/{sid}", 'type': t, 'style': st, 'name': name, 'brand': brand, 'model': model, 'controller_id': dev,
            'pick_phrase': f"the {base.lower()} from the {brand} {model}".replace('  ', ' '), 'display_as': f"in the style of the {brand} {model}",
            'count': len(items), 'surface': surf, 'shape': c.get('shape'), 'dims': dims,
            'dims_confidence': {'position': conf.get('pos', 'photo'), 'size': conf.get('size', 'photo'), 'height': conf.get('h', 'est'), 'tolerance_mm': conf.get('tol_mm')},
            'lighting': c.get('light') if not is_hex(c.get('light')) else 'single colour, ' + c.get('light'), 'profile': c.get('profile'),
            'used_for': roles[:40], 'instances': [i['id'] for _, i in items],
            'placement': [{'id': i['id'], 'x': i.get('x'), 'y': i.get('y'), 'z': i.get('z')} for _, i in items],
            'editable': editable(c), 'fixed': FIXED.get(t, []), 'source': 'dossier', 'verified': True,
        }
        row['search'] = ' '.join(str(x) for x in [brand, model, t, name, st, ' '.join(roles[:12])]).lower()
        rows.append({k2: v for k2, v in row.items() if v not in (None, [], {})})
    grid = {}
    pads = [c for c in d['top_panel']['controls'] if c['type'] == 'performance_pad']
    if len(pads) >= 2:
        xs = sorted({round(p['x'], 2) for p in pads}); ys = sorted({round(p['y'], 2) for p in pads})
        dx = sorted(b - a for a, b in zip(xs, xs[1:])); dy = sorted(b - a for a, b in zip(ys, ys[1:]))
        grid = {'per_deck': len(pads) // 2 if len(pads) % 2 == 0 else len(pads), 'pitch_x_mm': round(dx[0], 1) if dx else None, 'pitch_y_mm': round(dy[0], 1) if dy else None}
        for r in rows:
            if r['type'] == 'performance_pad':
                r['grid'] = grid; r['editable'] += [P('grid_pitch_x', 'Grid spacing across', 'length', grid['pitch_x_mm'], 'mm', 10, 60, 0.1), P('grid_pitch_y', 'Grid spacing front to back', 'length', grid['pitch_y_mm'], 'mm', 10, 60, 0.1), P('grid_count', 'Pads per deck', 'choice', grid['per_deck'], options=[4, 8, 16])]
    res = {'schema_version': '1.0', 'device': dev, 'generated_from': 'dossier.json', 'note': 'One row per distinct part. Show templates as "in the style of", never as official or affiliated parts.',
           'count': len(rows), 'by_type': dict(collections.Counter(r['type'] for r in rows)), 'templates': rows}
    json.dump(res, open(out, 'w'), indent=1, ensure_ascii=False); print(dev, 'templates', len(rows), res['by_type'])

if __name__ == '__main__': main(sys.argv[1], sys.argv[2])
