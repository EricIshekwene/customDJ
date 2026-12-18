"""Build the RANE ONE (original, black) dossier.json.

Variant of the finished rane-one-mkii: its dossier and build script were copied here as the starting point, then
every control was re-measured on the ONE's own to-scale vector drawings (User Guide v1.5: page 5 top panel, page 8
front panel, page 9 rear panel) and checked against the ONE's own renders and real photos.

usage: python3 -I tools/build_dossier.py <raw/sources.json> <out dossier.json>

Measuring (our own scripts: tools/near.py, tools/circles.py, tools/rects.py, tools/keybox.py, tools/face_circles.py):
  top    p5:  body outline x 46.466..520.25 pt = 674 mm (published width) -> 1.422572 mm/pt, origin (46.466, 89.821) pt.
              The page clips the drawing at x = 359 pt (the right deck is cut), but the body outline lines run to
              519.89 pt, and the mixer seams 235.49 / 331.229 pt centre on 283.36 pt = the body centre.
  front  p8:  face 32.502..363.490 pt = 674 mm -> 2.03633 mm/pt; z = 26.0 + (214.029 - y_pt) * k
  rear   p9:  face 32.501..363.490 pt = 674 mm -> 2.03632 mm/pt; u = x_rear_view
Measured centres land on round millimetres (mixer centre 337.0 = 674/2; key pitch 20.0 / 18.0; pad pitch 27.5 x 26.0).
Values the ONE's sources could not confirm keep tag `est` with src "parent rane-one-mkii, not confirmed".
"""
import json, sys, datetime, os

M5 = 'raw/manuals/one-user-guide-v1.5.pdf#page=5'
M4 = 'raw/manuals/one-user-guide-v1.5.pdf#page=4'
M6 = 'raw/manuals/one-user-guide-v1.5.pdf#page=6'
M8 = 'raw/manuals/one-user-guide-v1.5.pdf#page=8'
M9 = 'raw/manuals/one-user-guide-v1.5.pdf#page=9'
MAN = 'raw/manuals/one-user-guide-v1.5.pdf'
SPEC = 'raw/manuals/one-user-guide-v1.5.pdf#page=54'
SPEC53 = 'raw/manuals/one-user-guide-v1.5.pdf#page=53'
TOPR = 'raw/photos-official/serato-rane-one-top-down-flat-xl.jpg'
FRONTR = 'raw/photos-official/serato-rane-one-front-xl.jpg'
REARR = 'raw/photos-official/serato-rane-one-back-xl.jpg'
LEFTR = 'raw/photos-official/serato-rane-one-left-xl.jpg'
RIGHTR = 'raw/photos-official/serato-rane-one-right-xl.jpg'
UNDER = 'raw/photos-retailer/thomann-8-15842501.jpg'
PAGE = 'raw/pages/rane-com-one-product-page.txt'
DIFF = 'raw/pages/rane-support-rane-one-x-rane-one-mkii-what-are-the-differences.txt'
FAQ = 'raw/pages/rane-support-rane-dj-one-frequently-asked-questions.txt'
DDJT = 'raw/pages/review-digitaldjtips-rane-one.txt'
PARTS = 'raw/pages/internals-instrumentalparts-rane-one-mkii-and-one-parts.txt'
PARENT = 'parent rane-one-mkii, not confirmed'
W, D = 674.0, 316.3
DX = 404.8          # right deck = left deck moved right, not mirrored (scroll/load 19.31 -> 424.10 on p5)
FOOT = 26.0         # feet height (parent; the ONE drawings show no feet)
FACE_H = 58.5       # face height incl. top plate: p8 58.39 mm, p9 58.64 mm
TOPZ = round(FOOT + FACE_H, 1)   # 84.5 mm top face above the desk
SPINDLE = round(124.3 - TOPZ, 1)  # 39.8 mm: published height to the spindle tip

LEG = '#e8eaed'     # white legends on the black top
DIM = '#a3a8ae'
WHITEKEY = '#f4f6fa'
BLUEKEY = '#7d85f2'
REDKEY = '#f2785a'
ORANGE = '#ff8f5a'
SLATE = '#5f6b76'   # slate-blue panels behind the EQ columns (render #6b7c86, real photo #5f6773)
METERP = '#515b64'
WHITECAP = '#eeeeec'
BLUECAP = '#3a9be6'


def V(v, c, src=None, note=None):
    d = {'v': v, 'c': c, 'src': src}
    if note:
        d['note'] = note
    return d


def conf(pos='drw', size='drw', h='est', tp=0.3, ts=0.3, th=2.0):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}


controls, prints, wells = [], [], []


def add(**c):
    c.setdefault('surface', 'top'); c.setdefault('conf', conf()); c.setdefault('src', M5)
    c = {k: v for k, v in c.items() if v is not None}
    controls.append(c); return c


def pr(**p):
    p = {k: v for k, v in p.items() if v is not None}
    prints.append(p); return p


def txt(pid, x, y, text, size=1.9, w=None, color=LEG, **kw):
    """printed text centred on (x, y); rect width from the text length"""
    w = w or max(3.0, 0.62 * size * len(text) + 1.0)
    return pr(id=pid, kind='printed_text', rect=[round(x - w / 2, 2), round(y - size * 0.9, 2), round(x + w / 2, 2), round(y + size * 0.9, 2)],
              text=text, color=color, text_size=size, **kw)


def key(cid, section, name, ref, x, y, w=12.2, d=7.2, light=WHITEKEY, label=None, sub=None, fn=None, shift=None,
        hole=None, style='lit_full', h=3.0, **kw):
    extra = {'sublabel': sub, 'sublabel_gap_mm': kw.pop('sublabel_gap_mm', 1.6)} if sub else {}
    return add(id=cid, section=section, type='button', name=name, manual_ref=ref, x=round(x, 2), y=round(y, 2), w=w, d=d, h=h,
               hole=hole or {'w': round(w + 0.6, 2), 'd': round(d + 0.6, 2)}, corner_r=1.6, shape='rounded_rect', style=style, light=light,
               label=label, label_gap_mm=kw.pop('label_gap_mm', 1.6) if label else None, function=fn, shift_fn=shift,
               conf=conf(h='est', th=1.0), **extra, **kw)


def scale_print(r=9.5, dots=9, from_deg=150, to_deg=390, skip=(270,), color=LEG):
    """printed dot scale around a knob, drawn by model/extra.js (the engine's dot scale always sweeps 270 deg)"""
    return {'dots': dots, 'r': r, 'from_deg': from_deg, 'to_deg': to_deg, 'centre_mark': True, 'color': color,
            'skip_deg': list(skip), 'dot_dia': 0.95,
            'note': 'dots on r %.1f mm every %d deg from 8 to 4 o\'clock and a short tick at 12 o\'clock; angles clockwise from +x on the top view (drw p5)'
                    % (r, (to_deg - from_deg) // (dots - 1))}


# number legends round the 0..10 knobs (LEVEL, MAIN, BOOTH, DEPTH), offsets from the knob centre measured on p5
NUMS = [('0', -6.0, 8.1), ('2', -9.1, 0.0), ('4', -4.75, -8.4), ('6', 4.9, -8.4), ('8', 9.3, 0.0), ('10', 5.9, 8.1)]


def numbers(cid, x, y, kind='0-10', color=LEG):
    if kind == '0-10':
        for t, dx, dy in NUMS:
            txt(f'{cid}_n{t}', x + dx, y + dy, t, size=1.6, color=color)
    elif kind == 'eq':
        txt(f'{cid}_off', x - 7.0, y + 8.1, 'OFF', size=1.6, color=color)
        txt(f'{cid}_plus6', x + 6.0, y + 8.1, '+6', size=1.6, color=color)
    elif kind == 'filter':
        txt(f'{cid}_low', x - 7.0, y + 8.1, 'LOW', size=1.6, color=color)
        txt(f'{cid}_hi', x + 6.6, y + 8.1, 'HI', size=1.6, color=color)


def knob(cid, section, name, ref, x, y, style='knob_pointer cap white', cap=WHITECAP, sub=None, nums=None, scale=None, h=17.0,
         dia=14.0, skirt=16.0, fn=None, **kw):
    c = add(id=cid, section=section, type='knob', name=name, manual_ref=ref, x=x, y=y, dia=dia, skirt_dia=skirt, h=h, shape='round',
            style=style, cap_color=cap, sublabel=sub, sublabel_gap_mm=kw.pop('sublabel_gap_mm', 3.4) if sub else None, scale_print=scale,
            function=fn, conf=conf(h='est', th=3.0), **kw)
    if nums:
        numbers(cid, x, y, nums)
    return c


# =====================================================================================================
# decks (left values; right = left + 404.8 mm)
# =====================================================================================================
PADC = ['#5ed0e8', '#c7d9db', '#90a6ea', '#f3a3d3', '#6e8ce3', '#f28ec9', '#70d5eb', '#f39b9b']   # pads lit in the Serato top render
MODEC = [('#b5cdd0', 'HOT CUE', 'Hot Cue / Pitch Play', '34', 'second press: Pitch Play'),
         ('#5dde8b', 'SAVED LOOP', 'Saved Loop', '35', None),
         ('#54cae6', 'ROLL', 'Roll / Auto Loop', '36', 'second press: Auto Loop'),
         ('#f28c8d', 'SAMPLER', 'Sampler / Scratch Bank', '37', 'second press: Scratch Bank'),
         ('#efeda2', 'SLICER', 'Slicer / Slicer Loop', '38', 'second press: Slicer Loop')]

for side, dx, n in (('deck_left', 0.0, 1), ('deck_right', DX, 2)):
    X = lambda x: round(x + dx, 2)
    s = side
    # --- top-left block: scroll/load, back
    pr(id=f'{s}.browse_panel', kind='printed_fill', rect=[X(7.90), 5.60, X(30.77), 53.16], r=2.5, color='#3b444e',
       note='slate panel behind scroll/load and back (drw outline 22.87 x 47.56 mm, photo colour)')
    pr(id=f'{s}.browse_frame', kind='printed_frame', rect=[X(7.90), 5.60, X(30.77), 53.16], r=2.5, color='#6c747e', line_mm=0.35)
    add(id=f'{s}.scroll_load', section=s, type='encoder', name='Scroll/Load / Instant Doubles (push encoder)', manual_ref='18', x=X(19.31), y=21.75,
        dia=12.0, skirt_dia=12.6, top_dia=6.43, h=15.0, shape='round', style='encoder knurled', label='SCROLL / LOAD', label_gap_mm=2.4,
        sublabel='INST. DOUBLES', sublabel_gap_mm=1.6, legend_mm=1.7, function='turn: browse lists; push: load the selected track to this deck', shift_fn='double-press: instant doubles',
        notes='small knurled black encoder (drw circles 12.6 / 12.0 / 6.43 mm)', conf=conf(h='est', th=3.0))
    key(f'{s}.back', s, 'Back / Load Prep', '19', X(19.31), 41.81, label='BACK', label_gap_mm=1.6, sub='LOAD PREP', sublabel_gap_mm=1.8,
        legend_mm=1.7, fn='view the previous screen in the software', shift='load the selected track to the Prepare crate', face={'w': 11.33, 'd': 6.25})
    # --- search strip and its LEDs
    add(id=f'{s}.search_strip', section=s, type='touch_strip', name='Search strip (touch, needle search)', manual_ref='17', x=X(217.8), y=18.65,
        w=86.0, d=12.0, h=0.6, light='#ff4a4a', leds={'count': 0}, style='glass',
        function='touch a point along the strip to jump to that point in the track',
        notes='black glass window 86.0 x 12.0 mm in a 91.0 x 17.0 mm grey frame (drw); sensor part "Strip Search Sensor Pad" in the ONE parts list',
        conf=conf(h='est', th=0.5))
    pr(id=f'{s}.search_frame', kind='printed_frame', rect=[X(172.31), 10.15, X(263.30), 27.15], r=1.6, color='#5d6167', line_mm=1.0,
       note='grey bezel round the search strip')
    txt(f'{s}.search_text', X(217.8), 30.87, 'SEARCH', size=1.9)
    add(id=f'{s}.search_leds', section=s, type='led_meter', name='Track position LEDs above the search strip', manual_ref='17', x=X(217.8), y=6.15,
        w=81.6, d=2.0, orientation='horizontal', style='strip_leds',
        leds={'count': 8, 'pitch': 10.6, 'shape': 'rect', 'w': 7.4, 'd': 2.0, 'dia': 2.0,
              'colors': ['#ff4646'] * 5 + ['#3a3b3e'] * 3, 'lit': 8},
        function='approximate playhead position in the track', notes='8 LEDs 7.4 x 2.0 mm, pitch 10.6 mm (drw); the left 5 red in the maker render',
        conf=conf(h='est', th=0.3))
    # --- stop time, slip, censor
    knob(f'{s}.stop_time', s, 'Stop Time (brake time)', '23', X(247.5), 48.25, style='knob_pointer', cap=None, sub='STOP TIME', h=15.0,
         side_labels=['–', '+'], scale=scale_print(), fn='rate at which the platter slows to a stop')
    key(f'{s}.slip', s, 'Slip / Motor Off', '24', X(247.5), 76.04, w=12.2, d=12.2, hole={'w': 12.8, 'd': 12.8}, light=BLUEKEY, label='SLIP',
        sub='MOTOR OFF', fn='slip mode on/off', shift='platter motor on/off')
    key(f'{s}.censor', s, 'Censor / Reverse', '25', X(247.5), 103.84, w=12.2, d=12.2, hole={'w': 12.8, 'd': 12.8}, light=REDKEY, label='CENSOR',
        sub='REVERSE', fn='hold: censor (plays reversed while the track keeps its place)', shift='reverse playback')
    # --- pitch fader
    add(id=f'{s}.pitch', section=s, type='pitch_fader', name='Pitch fader (100 mm)', manual_ref='26', x=X(247.5), y=213.95,
        slot={'x': X(247.5), 'y0': 158.7, 'y1': 269.2, 'w': 2.8}, travel_mm=100,
        cap={'w': 18.0, 'd': 20.0, 'h': 16.0, 'color': '#c9cdd1', 'finish': 'silver cap, black index line', 'line_color': '#1b1c1e'},
        scale={'x0': X(235.34), 'x1': X(259.66), 'y0': 163.95, 'y1': 263.95, 'ticks': 23, 'major_every': 11, 'labels': []},
        h=16.0, shape='slot', style='pitch_100', orientation='vertical', centre_detent=False,
        function='tempo; range 8, 16 or 50 % with RANGE', notes='printed scale 163.95 to 263.95 mm = 100.0 mm (drw p5); cap colour from the Serato render (#d9dddc)',
        conf=conf(h='est', th=3.0))
    pr(id=f'{s}.pitch_zero_led', kind='printed_box', rect=[X(227.2), 212.72, X(232.6), 215.12], color='#3a3b3e', r=0.5,
       note='centre (0 %) indicator lamp left of the pitch scale')
    txt(f'{s}.pitch_zero_text', X(224.1), 213.92, '0', size=1.9)
    txt(f'{s}.pitch_minus', X(229.9), 155.5, '–', size=2.2)
    pr(id=f'{s}.pitch_up', kind='printed_icon', rect=[X(227.4), 161.85, X(232.4), 166.2], icon='arrow_up', color=LEG)
    pr(id=f'{s}.pitch_down', kind='printed_icon', rect=[X(227.4), 261.68, X(232.4), 266.04], icon='arrow_down', color=LEG)
    txt(f'{s}.pitch_plus', X(229.9), 272.33, '+', size=2.2)
    # --- platter
    add(id=f'{s}.platter', section=s, type='jog_wheel', name='Motorised 7-inch platter with 7.2-inch control disc (direct drive)', manual_ref='20 21 22',
        x=X(116.98), y=126.93, dia=218.0, top_dia=182.88, vinyl_dia=182.88, h=17.6, shape='round', style='platter',
        platter_color='#141517', slipmat_color='#121212', label_color='#0d0e0f', strobe_dots=True,
        platter={'outer_dia': 218.0, 'lip': {'r0': 107.3, 'r1': 109.0, 'h': 3.0, 'color': '#bfc3c7', 'finish': 'chrome'},
                 'strobe_band': {'r_bottom': 107.3, 'r_top': 96.8, 'h0': 3.0, 'h1': 14.0, 'color': '#121315',
                                 'top_ring': {'r0': 95.2, 'r1': 96.8, 'finish': 'chrome'},
                                 'rows': [{'r': 98.2, 'dot_dia': 2.5, 'count': 90, 'phase': 0.0}, {'r': 100.7, 'dot_dia': 2.7, 'count': 90, 'phase': 0.5},
                                          {'r': 103.3, 'dot_dia': 2.9, 'count': 90, 'phase': 0.0}, {'r': 106.2, 'dot_dia': 3.0, 'count': 90, 'phase': 0.5}],
                                 'dot_color': '#dfe3e7',
                                 'note': ('conical band with four rows of speed dots (manual p6 item 20: "aluminum platter with speed position dots"). '
                                          'Measured on the Serato top render (radial brightness profile): chrome ring r 95.2-96.8, dot rows at r 98.2 / 100.7 / 103.3 / 106.2, '
                                          'about 90 dots per row (FFT along the rows), dots about 2.1-2.5 mm across in plan (2.5-3.0 mm on the 46 deg slope), chrome lip r 107.3-109.0. Heights from the parent (est).')},
                 'slipmat': {'dia': 182.88, 'h': 1.2, 'color': '#121212'},
                 'control_disc': {'dia': 182.88, 'thickness': 2.4, 'groove_r0': 47.35, 'groove_r1': 89.1, 'color': '#070708',
                                  'cue_stripe': {'r0': 61.8, 'r1': 89.9, 'w': 6.0, 'angle_deg': 0, 'color': '#f2f2f2', 'rounded': True, 'note': 'white rounded bar at 3 o\'clock, measured on the Serato top render (r 61.8-89.9 mm, 6.0 mm wide)'},
                                  'logo': 'brand_mark (not drawn)'},
                 'puck': {'dia': 38.0, 'top_dia': 34.0, 'h': 13.0, 'color': '#1e2224', 'button': {'w': 6.0, 'd': 4.0, 'angle_deg': 90}},
                 'spindle': {'dia': 7.25, 'top_above_panel': SPINDLE, 'color': 'chrome'}},
        function='motorised direct-drive aluminium platter; the control disc rides on a slipmat and scratches like a turntable',
        notes=('drw p5: platter rings 218.69 / 217.99 / 217.47 mm, control disc 181.99 mm (published 7.2 in = 182.88 mm, 0.5 % larger), '
               'quick-release puck 38.0 / 34.0 mm, spindle 7.25 mm. Detailed platter drawn by model/extra.js.'),
        conf=conf(pos='drw', size='drw', h='photo', th=3.0))
    pr(id=f'{s}.platter_recess', kind='recess_ring', centre=[X(116.98), 126.93], r0=108.8, r1=109.6, color='#0b0b0c')
    pr(id=f'{s}.marker_12', kind='recess', rect=[X(115.51), 5.54, X(118.51), 14.04], r=1.5, color='#0f1012',
       note='vertical slot at 12 o\'clock of the platter (function not given in the manual)')
    pr(id=f'{s}.marker_diag', kind='recess', rect=[X(204.25), 49.14, X(209.25), 54.14], r=2.5, color='#0f1012',
       note='diagonal stadium slot, 7.59 x 6.91 mm bbox at 45 deg (drw); drawn rotated by extra.js')
    # --- lower deck keys
    key(f'{s}.shift', s, 'Shift', '29', X(22.31), 222.62, w=12.2, d=12.2, hole={'w': 12.8, 'd': 12.8}, label='SHIFT',
        fn='hold for secondary functions')
    key(f'{s}.range', s, 'Pitch Range / Keylock', '27', X(211.0), 222.62, w=12.2, d=12.2, hole={'w': 12.8, 'd': 12.8}, light=BLUEKEY,
        label='RANGE', sub='KEYLOCK', fn='pitch fader range: 8, 16, 50 %', shift='key lock on/off')
    key(f'{s}.cue', s, 'Cue', '30', X(22.31), 246.51, label='CUE', sub='|◀◀', fn='temporary cue point: set / return / preview',
        shift='return to the start of the track')
    key(f'{s}.sync', s, 'Sync / Sync Off', '31', X(42.31), 246.51, light=BLUEKEY, label='SYNC', sub='SYNC OFF', fn='match tempo and phase to the other deck',
        shift='sync off')
    for i, (col, lab, nm, ref, dbl) in enumerate(MODEC):
        xx = [71.16, 94.09, 117.02, 139.94, 162.87][i]
        key(f'{s}.padmode_{i+1}', s, f'Pad mode: {nm}', ref, X(xx), 248.93, w=12.4, d=11.95, hole={'w': 13.0, 'd': 12.55}, light=col, label=lab,
            fn=f'pad mode {nm.split(" / ")[0]}', shift=dbl, label_gap_mm=1.8, legend_mm=1.8)
    key(f'{s}.param_left', s, 'Parameter ◀', '39', X(191.0), 248.51, fn='pad-mode parameter left', shift='secondary parameter')
    key(f'{s}.param_right', s, 'Parameter ▶', '39', X(211.0), 248.51, fn='pad-mode parameter right', shift='secondary parameter')
    txt(f'{s}.parameter_legend', X(201.0), 241.6, '◀  PARAMETER  ▶', size=1.8, w=30.0)
    # pads
    for r, y in enumerate((270.61, 296.6)):
        for ci, xx in enumerate((75.76, 103.26, 130.76, 158.26)):
            k = r * 4 + ci
            add(id=f'{s}.pad{k+1}', section=s, type='performance_pad', name=f'Performance pad {k+1}', manual_ref='33', x=X(xx), y=y, w=21.0, d=21.0, h=3.5,
                hole={'w': 21.6, 'd': 21.6}, top={'w': 20.0, 'd': 20.0}, corner_r=2.0, shape='rounded_rect', style='pad_rgb', light='RGB',
                photo_color=PADC[k], function=f'pad {k+1}; function set by the pad mode', conf=conf(h='est', th=1.0))
    # start/stop
    key(f'{s}.start_stop', s, 'Start/Stop', '32', X(32.31), 283.61, w=32.0, d=32.0, h=4.0, hole={'w': 34.8, 'd': 34.8}, light='#4dc77b',
        style='framed', cap_text='START•STOP', cap_color='#0b0c0e', fn='start and stop the platter (and the track)',
        face={'w': 30.6, 'd': 30.6}, bezel={'w': 34.0, 'd': 34.0},
        notes='lit frame, green in the maker render (manual p7 item 32)')
    # loop block
    pr(id=f'{s}.loop_panel', kind='printed_fill', rect=[X(180.87), 261.69, X(221.37), 307.69], r=2.0, color='#2c3239',
       note='slate panel behind the loop keys (drw 40.5 x 46.0 mm)')
    pr(id=f'{s}.loop_frame', kind='printed_frame', rect=[X(180.87), 261.69, X(221.37), 307.69], r=2.0, color='#5f666e', line_mm=0.35)
    key(f'{s}.loop_on', s, 'Loop On/Off / Reloop', '40', X(201.0), 274.11, w=31.8, d=9.4, hole={'w': 32.9, 'd': 10.5}, light=ORANGE,
        label='LOOP ON/OFF', label_gap_mm=1.4, sub='RELOOP', sublabel_gap_mm=1.4, legend_mm=1.8, fn='auto-loop of the set length on/off', shift='reloop',
        face={'w': 30.7, 'd': 8.3})
    key(f'{s}.loop_in', s, 'Loop In / x1/2', '41', X(191.0), 296.6, light=ORANGE, label='x1/2', sub='LOOP IN', legend_mm=1.7, fn='loop in point',
        shift='halve the loop')
    key(f'{s}.loop_out', s, 'Loop Out / x2', '42', X(211.0), 296.6, light=ORANGE, label='x2', sub='LOOP OUT', legend_mm=1.7, fn='loop out point',
        shift='double the loop')
    key(f'{s}.bend_minus', s, 'Pitch Bend −', '28', X(238.5), 296.6, fn='hold: slow down temporarily')
    key(f'{s}.bend_plus', s, 'Pitch Bend +', '28', X(256.5), 296.6, fn='hold: speed up temporarily')
    txt(f'{s}.pitch_bend_legend', X(247.5), 289.6, '–   PITCH BEND   +', size=1.8, w=30.0)

# brand marks on the decks (never drawn)
pr(id='deck_left.maker_logo', kind='brand_mark', rect=[38.0, 7.5, 78.5, 17.0], note='maker logo and model name, top of the left deck (drw 38.65..77.87 x 8.10..16.27); leave blank')
pr(id='deck_right.partner_logo', kind='brand_mark', rect=[444.0, 6.0, 478.0, 15.0], note='software partner logo, top of the right deck (Serato top render); leave blank')

# =====================================================================================================
# mixer
# =====================================================================================================
m = 'mixer'
for n, xc in ((1, 288.5), (2, 385.5)):
    x0 = 272.10 if n == 1 else 369.09
    pr(id=f'mixer.eq_panel_{n}', kind='printed_fill', rect=[x0, 3.71, round(x0 + 32.81, 2), 152.69], r=2.4, color=SLATE,
       note='slate-blue panel behind the level, EQ and filter knobs of channel %d (drw outline, photo colour)' % n)
    txt(f'mixer.deck_title_{n}', xc, 6.45, f'DECK {n}', size=2.1)
    knob(f'mixer.level_{n}', m, f'Deck {n} level (gain)', '2', xc, 20.44, sub='LEVEL', nums='0-10',
         scale=scale_print(dots=5, from_deg=150, to_deg=390, skip=()), fn='channel gain, off to +12 dB', sublabel_gap_mm=3.6)
    for b, (y, lab, ref) in enumerate(((48.24, 'HIGH', '3'), (76.03, 'MID', '4'), (103.83, 'LOW', '5'))):
        knob(f'mixer.eq_{lab.lower()}_{n}', m, f'Deck {n} EQ {lab.lower()}', ref, xc, y, sub=lab, nums='eq', scale=scale_print(),
             fn=f'EQ {lab.lower()}, full cut to +10 dB (spec p53; the panel prints OFF and +6)', sublabel_gap_mm=3.6)
    knob(f'mixer.filter_{n}', m, f'Deck {n} LP/HP filter', '6', xc, 136.82, cap=BLUECAP, style='knob_pointer cap blue', sub='LP/HP', nums='filter',
         scale=scale_print(), fn='left: low-pass; right: high-pass; centre: off', sublabel_gap_mm=3.6)
    add(id=f'mixer.meter_{n}', section=m, type='led_meter', name=f'Channel {n} meter', manual_ref='2', x=[315.5, 358.5][n - 1], y=53.24,
        w=2.5, d=37.5, leds={'count': 8, 'pitch': 5.0, 'y0': 35.74, 'dia': 2.0, 'colors': ['#ff3b30', '#ff9f1a', '#ffd21a', '#3ddc5a', '#3ddc5a', '#3ddc5a', '#3ddc5a', '#3ddc5a'], 'lit': 5},
        style='led_8', orientation='vertical', function='channel level', conf=conf(h='drw', th=0.5))
    pr(id=f'mixer.meter_panel_{n}', kind='printed_fill', rect=[[311.97, 354.97][n - 1], 22.39, [319.03, 362.02][n - 1], 82.27], r=1.6, color=METERP)
    txt(f'mixer.meter_title_{n}', [315.5, 358.5][n - 1], 28.0, str(n), size=2.1)
    # deck source selector
    sx = [319.5, 354.5][n - 1]
    add(id=f'mixer.deck_source_{n}', section=m, type='switch', name=f'Deck {n} source (USB A / Line / USB B)', manual_ref='1', x=sx,
        y=12.65, w=5.0, d=5.0, h=8.0, shape='lever', positions=3, position=0, style='lever_3pos',
        sublabel=f'DECK {n}', sublabel_gap_mm=4.0, lever_slot={'w': 18.0, 'd': 6.0},
        function='source of this channel: computer on USB A, the rear Phono/Line input, or computer on USB B',
        notes='small black bat lever on a 5.0 mm round base in an 18 x 6 mm stadium recess (drw)',
        conf=conf(h='est', th=3.0))
    pr(id=f'mixer.deck_source_{n}_slot', kind='recess', rect=[sx - 9.0, 9.65, sx + 9.0, 15.65], r=3.0, color='#3a3d42')
    txt(f'mixer.deck_source_{n}_legend', sx, 6.48, 'A   LINE   B', size=1.6, w=12.0)
    for k2, dxl, colr in (('usb_a_mark', -8.6, '#9ed6a6'), ('usb_b_mark', 8.6, '#e7a56a')):
        pr(id=f'mixer.deck_source_{n}_{k2}', kind='printed_box', rect=[round(sx + dxl - 0.7, 2), 5.8, round(sx + dxl + 0.7, 2), 7.2], color=colr, r=0.3,
           note='small USB symbol (green A, orange B in the render), drawn as a dot')
    key(f'mixer.cue_{n}', m, f'Deck {n} cue', '14', [323.0, 351.0][n - 1], 208.01, light=ORANGE, label='CUE',
        fn='send this deck to the cue channel')
    # FX paddles
    px = [313.9, 360.1][n - 1]
    pr(id=f'mixer.paddle_{n}_bezel', kind='printed_fill', rect=[round(px - 16.32, 2), 158.5, round(px + 16.32, 2), 191.14], r=1.6, color='#0e0f10',
       note='black square bezel round the FX paddle (drw 32.64 x 32.64 mm)')
    wells.append({'id': f'mixer.paddle_{n}_well', 'rect': [round(px - 12.63, 2), 162.2, round(px + 12.63, 2), 187.45], 'r': 1.2})
    add(id=f'mixer.fx_paddle_{n}', section=m, type='paddle_lever', name=f'Effects paddle {n} (latch up / momentary down)', manual_ref='13', x=px, y=174.82,
        w=22.9, d=9.0, h=16.0, cap={'color': '#d6dadf'}, light='#58d080', positions=3, label='LOCK', label_gap_mm=14.5, sublabel='ON',
        sublabel_gap_mm=14.6, function='push away: latch software FX on; pull toward you: momentary; centre: off', conf=conf(h='est', th=3.0))
    pr(id=f'mixer.paddle_{n}_lock_led', kind='printed_box', rect=[round(px - 1.2, 2), 164.8, round(px + 1.2, 2), 165.6], color='#58d080', r=0.2,
       note='green LOCK indicator in the well')
    pr(id=f'mixer.paddle_{n}_on_led', kind='printed_box', rect=[round(px - 0.6, 2), 184.0, round(px + 0.6, 2), 185.2], color='#58d080', r=0.6,
       note='green ON indicator in the well')
    # channel fader
    add(id=f'mixer.channel_fader_{n}', section=m, type='channel_fader', name=f'Channel {n} fader (45 mm)', manual_ref='15', x=xc, y=210.8,
        slot={'x': xc, 'y0': 207.0, 'y1': 259.2, 'w': 2.8}, travel_mm=45,
        cap={'w': 22.1, 'd': 11.8, 'h': 14.0, 'color': '#1b1c1e', 'finish': 'black cap, white index line', 'line_color': '#eeeeee'},
        scale={'x0': round(xc - 12.16, 2), 'x1': round(xc + 12.16, 2), 'y0': 210.6, 'y1': 255.6, 'ticks': 11}, h=14.0, shape='slot',
        style='channel_45', orientation='vertical', function='channel volume',
        notes='11 ticks every 4.5 mm from 210.6 to 255.6 mm = 45.0 mm (drw); cap shown fully up, as in the maker top render; standard fader (the MKII has Precision Feel faders)', conf=conf(h='est', th=2.0))

# mixer centre column
txt('mixer.mix_title', 337.0, 26.6, 'MIX', size=2.1)
pr(id='mixer.mix_panel', kind='printed_fill', rect=[320.75, 22.39, 353.25, 82.27], r=1.6, color=METERP, note='slate panel behind MAIN, BOOTH and the main meters')
for (y, lab, ref, fn) in ((39.34, 'MAIN', '7', 'main output level'), (67.14, 'BOOTH', '8', 'booth output level')):
    knob(f'mixer.{lab.lower()}', m, f'{lab.title()} level', ref, 337.0, y, sub=lab, nums='0-10',
         scale=scale_print(dots=5, from_deg=150, to_deg=390, skip=()), fn=fn, sublabel_gap_mm=3.6)
add(id='mixer.main_meter', section=m, type='led_meter', name='Main meters L/R', manual_ref='7', x=337.0, y=53.24, w=29.8, d=37.5,
    leds={'count': 8, 'pitch': 5.0, 'y0': 35.74, 'dia': 2.0, 'columns': [323.5, 350.5], 'colors': ['#ff3b30', '#ff9f1a', '#ffd21a', '#3ddc5a', '#3ddc5a', '#3ddc5a', '#3ddc5a', '#3ddc5a'], 'lit': 5},
    style='led_8x2', orientation='vertical', function='program mix level L and R, either side of MAIN and BOOTH', conf=conf(h='drw', th=0.5))
knob('mixer.depth', m, 'FX Depth (wet/dry)', '9', 319.5, 95.03, cap=BLUECAP, style='knob_pointer cap blue', sub='DEPTH', nums='0-10',
     scale=scale_print(dots=5, from_deg=150, to_deg=390, skip=()), fn='wet/dry mix of the software FX', sublabel_gap_mm=3.6)
add(id='mixer.beat', section=m, type='encoder', name='Beat (FX time division)', manual_ref='10', x=354.5, y=95.03, dia=12.0, skirt_dia=12.6,
    top_dia=6.43, h=15.0, shape='round', style='encoder knurled', sublabel='BEAT', sublabel_gap_mm=3.0,
    function='time division of the selected effects', shift_fn='sampler volume (differences article: "Sampler volume adjusted with SHIFT + BEAT")',
    conf=conf(h='est', th=3.0))
key('mixer.tap', m, 'Tap', '11', 337.0, 105.23, label='TAP', fn='tap the BPM for beat-tempo effects')
for i, (x, y) in enumerate(((319, 123.23), (337, 123.23), (355, 123.23), (319, 141.23), (337, 141.23), (355, 141.23))):
    key(f'mixer.fx_{i+1}', m, f'FX {i+1}', '12', x, y, w=12.3, d=7.3, light=ORANGE, label=f'FX {i+1}', label_gap_mm=1.6, legend_mm=1.8,
        fn=f'software effect {i+1} on/off (FX 1-3: FX unit 1, FX 4-6: FX unit 2)')
txt('mixer.effects_text', 337.0, 151.8, 'EFFECTS', size=1.9)
add(id='mixer.crossfader', section=m, type='crossfader', name='Crossfader (MAG FOUR, tension adjustable)', manual_ref='16', x=337.0, y=295.1,
    slot={'y': 295.1, 'x0': 310.6, 'x1': 363.4, 'w': 2.8}, travel_mm=45,
    cap={'w': 11.82, 'd': 20.1, 'h': 14.0, 'color': '#2a2b2e', 'finish': 'black cap, white index line', 'line_color': '#eeeeee'},
    scale={'x0': 317.45, 'x1': 356.55, 'y0': 282.94, 'y1': 307.26, 'ticks': 11}, h=14.0, shape='slot', style='crossfader_45',
    orientation='horizontal', mechanism='MAG FOUR magnetic crossfader, tension adjustable', function='blend deck 1 and deck 2',
    notes='11 ticks every 3.91 mm from 317.45 to 356.55 (drw); cap 11.82 x 20.11 mm (drw)', conf=conf(h='est', th=2.0))
# fader plate (removable) and its screws
pr(id='mixer.fader_plate', kind='printed_fill', rect=[269.16, 196.89, 404.82, 314.6], color='#1f2023', r=0.0,
   note='removable fader plate (outline in body.seams); 4 screws (drw)')
pr(id='mixer.fader_plate_upper_l', kind='printed_fill', rect=[269.16, 174.14, 291.82, 196.89], color='#1f2023', r=0.0)
pr(id='mixer.fader_plate_upper_r', kind='printed_fill', rect=[382.16, 174.14, 404.82, 196.89], color='#1f2023', r=0.0)
for i, (sx_, sy_) in enumerate(((275.5, 180.48), (398.5, 180.48), (275.5, 309.61), (398.5, 309.61))):
    pr(id=f'mixer.fader_plate_screw_{i+1}', kind='printed_box', rect=[sx_ - 3.0, sy_ - 3.0, sx_ + 3.0, sy_ + 3.0], r=3.0, color='#3c3e42',
       note='screw head 6.0 mm (drw)')
pr(id='mixer.crossfader_mark', kind='brand_mark', rect=[319.5, 264.5, 355.0, 276.0], note='crossfader trade name and "TENSION ADJUSTABLE"; leave blank')

# =====================================================================================================
# front, rear
# =====================================================================================================
def fconf():
    return {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.4, 'size': 0.4}}


front = []
FKC = '#5e6870'
def fk(cid, name, ref, x, z, dia=15.02, skirt=16.02, label=None, style='knob_pointer cap grey', cap_color=FKC, **kw):
    c = dict(id=cid, name=name, type='knob', surface='front', manual_ref=ref, x=x, z=z, dia=dia, skirt_dia=skirt, protrude=13.0, style=style,
             cap_color=cap_color, label=label, conf={'pos': 'drw', 'size': 'drw', 'h': 'est', 'tol_mm': {'pos': 0.4, 'size': 0.4, 'h': 3.0}}, src=M8)
    c.update(kw); front.append({k: v for k, v in c.items() if v is not None})
def fs(cid, name, ref, x, z, positions=2, w=6.61, label=None, position=0, **kw):
    c = dict(id=cid, name=name, type='switch', surface='front', manual_ref=ref, x=x, z=z, w=w, hgt=3.79, protrude=3.0, shape='slide',
             positions=positions, position=position, style='slide_%dpos' % positions, label=label, conf=fconf(), src=M8)
    c.update(kw); front.append({k: v for k, v in c.items() if v is not None})

fs('front.mic1_on', 'Mic 1 Off/On', '1', 40.56, 49.36, legend='OFF ON')
fk('front.mic1_level', 'Mic 1 level', '2', 57.58, 55.35, label='LEVEL', scale='off .. +26 dB (spec p53)')
fk('front.mic1_low', 'Mic 1 tone low', '3', 81.62, 55.35, dia=14.06, skirt=15.02, label='LOW')
fk('front.mic1_high', 'Mic 1 tone high', '3', 105.66, 55.35, dia=14.06, skirt=15.02, label='HIGH')
fs('front.mic2_aux', 'Mic 2 – Aux / Off / Mic 2', '4', 133.20, 49.36, positions=3, w=8.61, position=1, legend='AUX OFF MIC 2')
fk('front.mic2_level', 'Mic 2 / Aux level', '5', 148.72, 55.35, label='LEVEL')
fk('front.mic2_low', 'Mic 2 / Aux tone low', '6', 172.75, 55.35, dia=14.06, skirt=15.02, label='LOW')
fk('front.mic2_high', 'Mic 2 / Aux tone high', '6', 196.79, 55.35, dia=14.06, skirt=15.02, label='HIGH')
fs('front.deck1_reverse', 'Deck 1 channel-fader reverse', '7', 267.40, 49.36, legend='OFF ON')
fk('front.deck_contour', 'Channel fader contour', '8', 288.43, 55.34, label='CONTOUR', scale='slow .. fast')
fs('front.deck2_reverse', 'Deck 2 channel-fader reverse', '7', 309.46, 49.36, legend='OFF ON')
fk('front.xf_contour', 'Crossfader contour', '9', 385.57, 55.33, label='CONTOUR', scale='slow .. fast')
fs('front.xf_reverse', 'Crossfader reverse', '10', 406.60, 49.35, label='REVERSE')
fk('front.cue_mix', 'Cue mix (cue / program)', '11', 480.71, 55.35, label='CUE MIX', scale='cue .. pgm')
fs('front.split_cue', 'Split cue', '12', 507.76, 49.36, label='SPLIT')
fk('front.cue_level', 'Cue (headphone) level', '13', 534.80, 55.35, label='CUE LEVEL')
front.append(dict(id='front.phones_3_5', name='Headphones 3.5 mm (1/8") TRS', type='socket', surface='front', manual_ref='14', x=562.84, z=51.85,
                  dia=7.0, protrude=0.8, style='jack_3_5', conf=fconf(), src=M8))
front.append(dict(id='front.phones_6_35', name='Headphones 6.35 mm (1/4") TRS', type='socket', surface='front', manual_ref='14', x=580.83, z=51.85,
                  dia=15.0, inner_dia=9.03, protrude=1.0, style='jack_6_35 hex', conf=fconf(), src=M8))
def ft(pid, x, z, text, size=1.6):
    return {'id': pid, 'kind': 'printed_text', 'x': x, 'z': z, 'text': text, 'size': size, 'color': LEG}
front_prints = [
    {'id': 'front.top_edge', 'kind': 'printed_line', 'rect_xz': [0.0, TOPZ - 1.6, 674.0, TOPZ], 'color': '#141517', 'note': 'top plate edge'},
    ft('front.mic1_title', 81.62, 75.6, 'MIC 1', 1.8),
    ft('front.mic2_title', 172.75, 75.6, 'MIC 2 / AUX', 1.8),
    ft('front.mic1_sw_title', 40.56, 54.6, 'MIC 1'), ft('front.mic1_sw_text', 40.56, 45.0, 'OFF  ON', 1.3),
    ft('front.mic2_sw_title', 133.2, 54.6, 'MIC 2'), ft('front.mic2_sw_text', 133.2, 45.0, 'AUX OFF MIC2', 1.3),
    ft('front.deck_rev_title', 288.43, 75.6, 'DECK', 1.8), ft('front.xf_title', 396.0, 75.6, 'CROSSFADER', 1.8),
    ft('front.deck1_rev_text', 267.4, 54.6, 'REVERSE 1', 1.3), ft('front.deck2_rev_text', 309.46, 54.6, 'REVERSE 2', 1.3),
    ft('front.rev_off_on_1', 267.4, 45.0, 'OFF  ON', 1.3), ft('front.rev_off_on_2', 309.46, 45.0, 'OFF  ON', 1.3),
    ft('front.rev_off_on_xf', 406.6, 45.0, 'OFF  ON', 1.3), ft('front.split_off_on', 507.76, 45.0, 'OFF  ON', 1.3),
    ft('front.phones_title', 571.8, 66.0, 'HEADPHONES', 1.5),
    {'id': 'front.screw_l', 'kind': 'printed_box', 'rect_xz': [3.5, 35.5, 6.5, 38.5], 'r': 1.5, 'color': '#3a3c40', 'note': 'screw head'},
    {'id': 'front.screw_r', 'kind': 'printed_box', 'rect_xz': [667.5, 35.5, 670.5, 38.5], 'r': 1.5, 'color': '#3a3c40', 'note': 'screw head'},
    {'id': 'front.maker_logo', 'kind': 'brand_mark', 'rect_xz': [612.0, 49.0, 657.0, 62.0], 'note': 'maker logo, grey print (drw 624.5..655.1 x 49.5..61.3); leave blank'},
]

rear = []
def rc(cid, name, ref, u, z, typ='socket', **kw):
    c = dict(id=cid, name=name, type=typ, surface='rear', manual_ref=ref, x=round(W - u, 2), x_rear_view=u, z=z, conf=fconf(), src=M9)
    c.update(kw); rear.append({k: v for k, v in c.items() if v is not None})

rc('rear.mic2_in', 'Mic 2 input (XLR / 6.35 mm TRS combo)', '1', 29.04, 51.47, dia=24.03, style='combo xlr_female', label='MIC 2', protrude=1.6)
rc('rear.mic1_in', 'Mic 1 input (XLR / 6.35 mm TRS combo)', '1', 56.58, 51.46, dia=24.04, style='combo xlr_female', label='MIC 1', protrude=1.6)
rc('rear.aux_in_l', 'Aux in L (RCA)', '2', 79.11, 56.98, dia=11.02, sleeve_dia=8.31, style='rca_white', label='AUX', protrude=2.5)
rc('rear.aux_in_r', 'Aux in R (RCA)', '2', 79.11, 42.94, dia=11.02, sleeve_dia=8.31, style='rca_red', protrude=2.5, print_label=False)
rc('rear.deck2_line_phono', 'Deck 2 Line/Phono selector', '3', 95.14, 42.99, typ='switch', w=5.41, hgt=8.12, protrude=2.0, shape='slide',
   positions=2, position=1, style='slide_2pos', legend='LINE / PHONO')
rc('rear.deck2_in_l', 'Deck 2 phono/line in L (RCA)', '4', 109.15, 56.98, dia=11.02, sleeve_dia=8.31, style='rca_white', label='DECK 2', protrude=2.5)
rc('rear.deck2_in_r', 'Deck 2 phono/line in R (RCA)', '4', 109.15, 42.94, dia=11.02, sleeve_dia=8.31, style='rca_red', protrude=2.5)
rc('rear.deck1_in_l', 'Deck 1 phono/line in L (RCA)', '4', 125.18, 56.98, dia=11.02, sleeve_dia=8.31, style='rca_white', label='DECK 1', protrude=2.5)
rc('rear.deck1_in_r', 'Deck 1 phono/line in R (RCA)', '4', 125.18, 42.94, dia=11.02, sleeve_dia=8.31, style='rca_red', protrude=2.5)
rc('rear.deck1_line_phono', 'Deck 1 Line/Phono selector', '3', 141.21, 42.99, typ='switch', w=5.41, hgt=8.12, protrude=2.0, shape='slide',
   positions=2, position=1, style='slide_2pos', legend='LINE / PHONO')
rc('rear.phono_ground', 'Phono ground terminal', '5', 140.96, 70.07, typ='terminal', dia=6.4, protrude=8.0, style='ground',
   note='terminal head diameter from the parent (est)')
rc('rear.main_rca_l', 'Master out L (RCA)', '6', 160.23, 56.98, dia=11.02, sleeve_dia=8.31, style='rca_white', label='MASTER', protrude=2.5)
rc('rear.main_rca_r', 'Master out R (RCA)', '6', 160.23, 42.94, dia=11.02, sleeve_dia=8.31, style='rca_red', protrude=2.5)
for i, (u, lab, ref, nm) in enumerate(((182.78, 'RIGHT', '7', 'Main out R (XLR)'), (210.32, 'LEFT', '7', 'Main out L (XLR)'),
                                        (243.86, 'RIGHT', '8', 'Booth out R (XLR)'), (271.41, 'LEFT', '8', 'Booth out L (XLR)'))):
    rc(f'rear.{["main_xlr_r", "main_xlr_l", "booth_xlr_r", "booth_xlr_l"][i]}', nm, ref, u, 48.96, dia=22.03, style='xlr_male nickel', label=lab,
       protrude=1.6, note='insert 16.02 mm (drw)')
rc('rear.usb_b', 'USB port "USB B" (Type-B)', '9', 307.66, 42.14, w=12.02, hgt=11.41, style='usb_b orange', label='USB B', protrude=1.0)
rc('rear.usb_a', 'USB port "USB A" (Type-B)', '9', 325.69, 42.14, w=12.02, hgt=11.41, style='usb_b orange', label='USB A', protrude=1.0,
   note='both ports are USB Type-B sockets; A/B names the computer')
rc('rear.motor_torque', 'Motor torque switch (High / Low)', '10', 352.73, 40.94, typ='switch', w=10.62, hgt=5.61, protrude=2.0, shape='slide',
   positions=2, position=0, style='slide_2pos', label='MOTOR TORQUE', legend='HIGH LOW')
rc('rear.fan', 'Cooling fan vent', '11', 545.31, 50.55, typ='socket', dia=40.0, style='fan_grille', screw_pitch_mm=32.05, frame_mm=42.0,
   note='square fan guard about 42 mm with 4 screws on a 32.05 mm square (drw); a 40 x 40 x 20 mm 24 V fan behind it (ONE parts list)')
rc('rear.ac_in', 'AC inlet (IEC C14)', '12', 594.90, 49.16, w=28.0, hgt=20.5, flange_w=46.0, screw_pitch=40.06, style='iec_c14',
   print='AC INPUT: 100-240V~ 50/60Hz 150W', protrude=1.0)
rc('rear.power', 'Power button', '13', 641.95, 49.56, typ='button', dia=15.32, hole_dia=17.81, h=1.5, style='round_icon metal_bezel',
   cap_icon='power', light='#e8e8ea')
def rt(pid, u, z, text, size=1.4):
    return {'id': pid, 'kind': 'printed_text', 'x': round(W - u, 2), 'x_rear_view': u, 'z': z, 'text': text, 'size': size, 'color': LEG}
rear_prints = [
    {'id': 'rear.top_edge', 'kind': 'printed_line', 'rect_xz_rear_view': [0.0, TOPZ - 1.6, 674.0, TOPZ], 'color': '#141517'},
    {'id': 'rear.frame_inputs', 'kind': 'printed_frame', 'rect_xz_rear_view': [12.82, 33.65, 147.37, 76.31], 'r': 2.5, 'color': '#8d939a'},
    {'id': 'rear.frame_outputs', 'kind': 'printed_frame', 'rect_xz_rear_view': [151.18, 33.65, 285.73, 76.31], 'r': 2.5, 'color': '#8d939a'},
    {'id': 'rear.dividers', 'kind': 'printed_lines', 'x_rear_view': [71.05, 90.49, 225.46], 'z': [35.35, 75.12], 'color': '#8d939a', 'note': 'drw p9'},
    {'id': 'rear.divider_master', 'kind': 'printed_lines', 'x_rear_view': [170.0], 'z': [62.9, 75.12], 'color': '#8d939a', 'note': 'drw p9'},
    rt('rear.aux_l', 86.6, 56.98, 'L', 1.4), rt('rear.aux_r', 86.6, 42.94, 'R', 1.4),
    rt('rear.deck_l', 117.17, 56.98, 'L', 1.4), rt('rear.deck_r', 117.17, 42.94, 'R', 1.4),
    rt('rear.master_l', 166.0, 56.98, 'L', 1.4), rt('rear.master_r', 166.0, 42.94, 'R', 1.4),
    rt('rear.main_out_title', 196.55, 72.2, 'MAIN OUT', 1.8), rt('rear.booth_out_title', 257.6, 72.2, 'BOOTH OUT', 1.8),
    rt('rear.line_1', 95.14, 49.85, 'LINE', 1.3), rt('rear.phono_1', 95.14, 36.4, 'PHONO', 1.3),
    rt('rear.line_2', 141.21, 49.85, 'LINE', 1.3), rt('rear.phono_2', 141.21, 36.4, 'PHONO', 1.3),
    rt('rear.ground_text', 140.96, 63.0, 'PHONO GROUND', 1.1),
    rt('rear.torque_text', 352.73, 36.0, 'HIGH   LOW', 1.3),
    rt('rear.power_text', 641.95, 33.3, 'POWER', 1.4),
    rt('rear.ac_text', 594.9, 33.6, 'AC INPUT: 100-240V~  50/60Hz  150W', 1.1),
    {'id': 'rear.screw_l', 'kind': 'printed_box', 'rect_xz_rear_view': [3.5, 35.5, 6.5, 38.5], 'r': 1.5, 'color': '#3a3c40'},
    {'id': 'rear.screw_r', 'kind': 'printed_box', 'rect_xz_rear_view': [667.5, 35.5, 670.5, 38.5], 'r': 1.5, 'color': '#3a3c40'},
    {'id': 'rear.maker_logo', 'kind': 'brand_mark', 'rect_xz_rear_view': [388.5, 45.9, 443.0, 65.1], 'note': 'maker logo, grey print; leave blank'},
    {'id': 'rear.partner_logo', 'kind': 'brand_mark', 'rect_xz_rear_view': [455.3, 51.0, 499.3, 62.5], 'note': 'software partner logo; leave blank'},
]

end_note = ('black end plate: four screws along the top, three pressed horizontal grooves in front of and behind a large raised maker logo '
            '(white in the renders); the grooves are drawn by model/extra.js from `ribs`; the logo is a brand_mark')
RIBS = {'y_ranges': [[14.0, 88.0], [223.5, 302.3]], 'z': [35.6, 54.9, 74.2], 'width_mm': 3.9, 'c': 'photo', 'src': LEFTR,
        'note': 'measured on the Serato left render at 4.70 px/mm along the face and 4.67 px/mm in height (end face 475..748 px = 58.5 mm)'}
def end_panel(side, src):
    return {'size_mm': [D, TOPZ - FOOT], 'controls': [], 'ribs': RIBS,
            'prints': [{'id': f'{side}.top_edge', 'kind': 'printed_line', 'rect_yz': [0.0, TOPZ - 1.6, D, TOPZ], 'color': '#141517'},
                       {'id': f'{side}.maker_logo', 'kind': 'brand_mark', 'rect_yz': [100.3, 34.1, 213.6, 75.5], 'note': 'large raised maker logo (Serato left render); leave blank'}] +
                      [{'id': f'{side}.screw_{i}', 'kind': 'printed_box', 'rect_yz': [y - 1.5, 78.7, y + 1.5, 81.7], 'r': 1.5, 'color': '#3a3c40'} for i, y in enumerate((6.8, 95.2, 220.2, 308.0))],
            'note': end_note + ' (screws at y 6.8 / 95.2 / 220.2 / 308.0 mm, z 80.2 mm on the Serato left render)', 'src': src}
left_panel = end_panel('left', LEFTR)
right_panel = end_panel('right', RIGHTR)

# =====================================================================================================
# assemble
# =====================================================================================================
def main():
    src_json, out = sys.argv[1], sys.argv[2]
    sources = json.load(open(src_json))
    ref_files = [{k: s.get(k) for k in ('file', 'url', 'page_url', 'kind', 'view', 'source_type', 'owner', 'pixels', 'notes')}
                 for s in sources if s.get('file')]
    for r in ref_files:
        r['file'] = 'raw/' + r['file'] if r['file'] and not r['file'].startswith('raw/') else r['file']
        if r['file'] and r['file'].endswith('thomann-8-15842501.jpg'):
            r['view_checked'] = 'underside (checked by eye; the view tags of the Thomann files in sources.json are shifted)'
    ref_links = [{k: s.get(k) for k in ('url', 'page_url', 'kind', 'owner', 'notes')} for s in sources if not s.get('file')]

    seams = [{'x': 268.9, 'width_mm': 0.6, 'c': 'drw', 'note': 'deck plate / mixer plate joint (p5 line at 268.84 mm)'},
             {'x': 405.1, 'width_mm': 0.6, 'c': 'drw', 'note': 'deck plate / mixer plate joint (p5 line at 405.02 mm)'},
             {'y': 174.14, 'x0': 269.16, 'x1': 291.82, 'width_mm': 0.5, 'c': 'drw', 'note': 'fader plate top edge'},
             {'y': 174.14, 'x0': 382.16, 'x1': 404.82, 'width_mm': 0.5, 'c': 'drw'},
             {'x': 291.82, 'y0': 174.14, 'y1': 196.89, 'width_mm': 0.5, 'c': 'drw'},
             {'x': 382.16, 'y0': 174.14, 'y1': 196.89, 'width_mm': 0.5, 'c': 'drw'},
             {'y': 196.89, 'x0': 291.82, 'x1': 382.16, 'width_mm': 0.5, 'c': 'drw', 'note': 'fader plate notch under the FX paddles'},
             {'y': 314.6, 'x0': 269.16, 'x1': 404.82, 'width_mm': 0.5, 'c': 'drw', 'note': 'fader plate front edge'}]
    d = {
        'schema_version': '1.1',
        'id': 'rane-one',
        'generated': datetime.date.today().isoformat(),
        'identity': {
            'brand': 'RANE', 'model': 'ONE', 'maker': 'RANE (inMusic Brands)', 'category': 'controller', 'decks': 2, 'mixer_channels': 2,
            'year_released': V(2021, '3p', DDJT,
                               'Digital DJ Tips: "Launched: January 2021"; bonedo NAMM 2021 news; reviews from 12 January 2021. The task brief said 2020: '
                               'the user guide v1.5 PDF was created 2020-07-29 (PDF metadata), before the launch.'),
            'status': 'discontinued (replaced by the ONE MKII in 2025)',
            'item_no': None,
            'naming': 'Show as "in the style of a 2-channel DJ controller with motorised platters"; never as the maker\'s or as affiliated.',
            'variant_of': 'rane-one-mkii (finished dossier device-dossiers/rane-one-mkii; this dossier started from a copy of it and was re-measured on the ONE\'s own sources)',
            'variants': [{
                'name': 'RANE ONE MKII (2025, white)',
                'dossier': 'device-dossiers/rane-one-mkii',
                'differences': V(['white finish (the ONE is black)',
                                  'MKII: internal hardware FX with a central OLED display; the ONE has software FX only (DEPTH, BEAT, TAP, FX 1-6 and two paddles)',
                                  'MKII: secondary pad area (MODE and four pad-mode keys) at the top of each deck; the ONE has the SEARCH touch strip with 8 LEDs there',
                                  'MKII: dedicated ACAPELLA / INSTRUMENTAL keys and Stem Level EQ; the ONE has SLIP / MOTOR OFF and CENSOR / REVERSE there, and its 5th pad mode is SLICER (MKII: STEMS)',
                                  'MKII: channel FX knob (Filter, Filter Roll, Noise, Flanger); the ONE has a plain HP/LP filter knob',
                                  'MKII: Censor with Silent Cue at the top left of each deck; on the ONE CENSOR / REVERSE sits under SLIP',
                                  'MKII: RANGE above the pitch fader; on the ONE RANGE / KEYLOCK sits left of the pitch fader, level with SHIFT',
                                  'MKII: Precision Feel tension-adjustable channel faders and a sampler level knob on the front; the ONE has standard channel faders and sets sampler volume with SHIFT + BEAT',
                                  'MKII: Mic 1 FX; the ONE has none',
                                  'same size 674 x 345 x 124.3 mm; weight 10.68 kg (ONE) against 11.14 kg (MKII)'],
                                 'pub', DIFF, 'differences article; layout differences read off the two manuals\' top-panel drawings (ONE v1.5 p5, MKII v1.1 p6)'),
                'same': 'chassis, platters, pads, pitch fader, transport and loop keys, front and rear I/O agree within about 0.3 mm between the two manuals\' drawings'}],
        },
        'coordinate_system': {
            'units': 'mm',
            'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ. A control\'s x,y is its centre.',
            'front': 'x as on top (from the unit\'s left); z up from the desk.',
            'rear': 'x in the same unit frame as the top (so the rear view is mirrored); x_rear_view is the distance from the viewer\'s left when looking at the back; z up from the desk.',
            'left_panel': 'the left end face: y as on top (from the rear edge), z up from the desk',
            'right_panel': 'the right end face: y as on top (from the rear edge), z up from the desk',
            'heights': 'h is height above the top face; the top face is %.1f mm above the desk (%.1f mm feet + %.1f mm face incl. a 1.6 mm top plate).' % (TOPZ, FOOT, FACE_H),
            'note': 'Top, front and rear coordinates come from the ONE manual\'s to-scale vector drawings (pages 5, 8 and 9), scaled to the 674 mm width.',
        },
        'confidence_tags': {'pub': 'published by the maker', '3p': 'third party (retailer, review), in the saved page text', 'drw': 'measured on the maker\'s to-scale vector drawing',
                            'photo': 'measured or read on a photo or render', 'est': 'estimated, or taken from the parent dossier and not confirmed on the ONE\'s sources', 'mem': 'from memory, not checked'},
        'body': {
            'published': {
                'width_mm': V(674, 'pub', SPEC), 'depth_mm': V(345, 'pub', SPEC, 'includes the front knobs and the rear sockets; the top face itself is 316.3 mm deep'),
                'height_mm': V(124.3, 'pub', SPEC, 'to the spindle tips'),
                'weight_kg': [V(10.68, 'pub', SPEC, '23.55 lbs / 10.68 kg, "including platters" (manual p54; same in the differences article, Amazon, Thomann)'),
                              V(11.0, '3p', 'raw/pages/review-bonedo-rane-one.txt', '"fast 11 kg"'),
                              V(10.0, '3p', DDJT, '"34.6 lbs / 10kg" (the two figures do not agree)'),
                              V(10.0, '3p', 'raw/pages/review-mixdown-rane-one.txt', '"a robust 10kg"')],
                'conflicts': [
                    'Size: 674 x 345 x 124.3 mm in the manual, Amazon, Digital DJ Tips and the differences article; bonedo 674 x 345 x 124 mm; Thomann (Wayback 2021-05-09) "647 x 345 x 124 mm" (digits swapped).',
                    'Weight: 10.68 kg / 23.55 lb (maker, Amazon, Thomann, DJ Hookup); DJ TechTools 23.5 lbs; bonedo "fast 11 kg"; bonedo NAMM news "11 kg"; Digital DJ Tips "34.6 lbs / 10kg"; Mixdown "10kg".',
                    'Depth: 345 mm published (overall) vs 316.25 mm top face (drawing); the difference is the front knobs (about 13 mm) and the rear sockets and power button.',
                    'Height: 124.3 mm published to the spindle tip vs 84.5 mm top face (drawing face height 58.5 mm + 26.0 mm feet from the parent).',
                    'Power: 50 W consumption (manual p54) vs "150W" printed on the rear panel (rear drawing p9); the ONE parts list has a 28 V / 5.36 A (150 W) open-frame supply.',
                    'Platter: "7-inch" platter (differences article) with a 7.2" control disc (manual p6); the drawing gives 218.0 mm for the platter rim and 182.0 mm for the disc.'],
            },
            'measured': {
                'top_face_width_mm': V(674.0, 'pub', M5, 'the drawing is scaled so this equals the published width'),
                'top_face_depth_mm': V(316.25, 'drw', M5, 'the parent drawing gives 316.3 mm; Serato top render 315.1 mm at the width scale (0.4 % foreshortened)'),
                'top_face_above_desk_mm': V(TOPZ, 'drw', M8, 'face height 58.39 mm (front drawing p8) and 58.64 mm (rear drawing p9), on 26.0 mm feet (parent, not confirmed)'),
                'face_height_mm': V(FACE_H, 'drw', M8, 'mean of the front (58.39) and rear (58.64) drawings; Serato left render 59.0 mm'),
                'top_plate_mm': V(1.6, 'drw', M8, 'two lines just below the face top in the front drawing'),
                'foot_height_mm': V(FOOT, 'est', PARENT, 'the ONE drawings show no feet'),
                'tallest_part_above_top_mm': V(SPINDLE, 'pub', SPEC, 'spindle tip: published 124.3 mm height minus the 84.5 mm top face'),
                'scale_checks': [
                    'Top face depth 316.25 mm (p5 drawing scaled to the 674 mm width) vs the parent drawing 316.3 mm: 0.02 %.',
                    'Mixer centre: the seams at 235.49 / 331.229 pt centre on 283.36 pt = the body centre; knob columns 288.5 / 385.5 mm, MAIN at 337.0 mm = 674 / 2.',
                    'Pitch fader printed scale 163.95 to 263.95 mm = 100.0 mm (100 mm pitch fader).',
                    'Control disc 181.99 mm on the drawing vs 7.2 in = 182.88 mm (manual p6): 0.5 %.',
                    'IEC inlet screw pitch 40.06 mm (rear drawing p9) vs the standard 40 mm: 0.15 %.',
                    'Drawn circles are round (knob circles 16.0 x 16.0 mm, platter 218.69 x 218.61 mm): x and y scales agree within 0.04 %.',
                    'Right deck offset 404.79 mm (scroll/load 19.31 -> 424.10 mm) = the parent\'s 404.8 mm.',
                    'Serato top render: 45 key centres found by our blob finder fit the drawing with one scale and an offset, RMS 0.43 mm, max 1.3 mm; separate x and y scales differ by 0.05 % (tools/fit_top.py, verification/cameras.json).'],
            },
            'silhouette_top': {'shape': 'rectangle', 'corner_radius_mm': V(1.5, 'est', PARENT), 'outline_mm': [[0, 0], [W, 0], [W, D], [0, D]],
                               'extras': 'a flat black slab on four tall round feet; the platters and spindles stand about 40 mm above the top'},
            'modules': [{'id': 'deck_left', 'rect': [0, 0, 268.9, D], 'color': '#222327'}, {'id': 'mixer', 'rect': [268.9, 0, 405.1, D], 'color': '#29292d'},
                        {'id': 'deck_right', 'rect': [405.1, 0, W, D], 'color': '#222327', 'note': 'the right deck is the left deck moved 404.8 mm to the right, not mirrored'}],
            'seams': seams,
            'end_caps': {'note': end_note, 'c': 'photo', 'src': LEFTR},
            'front_fascia': {'print': 'black face, white legends, grey knob caps, maker logo at the right (brand_mark)', 'controls': [c['id'] for c in front]},
            'feet': {'count': 4, 'shape': 'tall round black rubber feet with a centre recess', 'diameter_mm': V(69.0, 'photo', FRONTR, '69.5 mm in the Serato front render, 68.2-68.8 mm in the left render'),
                     'height_mm': V(FOOT, 'est', PARENT), 'centres_mm': [{'x': 49.0, 'y': 42.0}, {'x': 625.0, 'y': 42.0}, {'x': 49.0, 'y': 277.0}, {'x': 625.0, 'y': 277.0}],
                     'conf': {'pos': 'photo', 'tol_mm': {'pos': 3.0}}, 'src': FRONTR,
                     'note': 'x from the Serato front and rear renders (48.9 / 625.9 and 49.3 / 624.9 mm), y from the Serato left render (41.8 / 277.4 mm after a small perspective correction); the parent has 54 / 620 and 42 / 272'},
            'underside': {'note': 'four feet, two square raised motor covers, a centre label plate, a vent grille near one front corner, many screws', 'c': 'photo', 'src': UNDER,
                          'file_note': 'the underside is thomann-8-15842501.jpg; sources.json labels another Thomann file as the underside (view tags shifted)'},
            'side_insets': [],
            'top_plate_finish': 'black matte metal top (dark charcoal in flash photos), white legends; slate-blue panels behind the EQ columns, the meters and the browse keys',
            'engine': {'body_color': '#1c1d20', 'face_color': '#232428', 'top_color': '#222327', 'legend_color': LEG, 'legend_dim_color': DIM,
                       'top_plate_mm': 1.6, 'top_plate_color': '#151618', 'top_roughness': 0.6, 'body_roughness': 0.55},
        },
        'materials': [
            {'part': 'top plates and chassis', 'material': V('metal: "all-metal build with the burnished plates and steel chassis"', '3p', 'raw/pages/review-djtt-rane-one.txt'),
             'finish': 'black matte paint, white print', 'color': '#222327'},
            {'part': 'feet', 'material': V('rubber ("Rubber Foot" in the ONE parts list)', '3p', PARTS), 'finish': 'black', 'color': '#111113'},
            {'part': 'knobs', 'material': V('plastic', 'est', PARENT), 'finish': 'black ribbed; white caps on level, EQ, main and booth; blue caps on LP/HP and DEPTH; grey on the front', 'color': '#1c1d20'},
            {'part': 'keys and pads', 'material': V('silicone rubber, backlit', 'est', PARENT), 'finish': 'light grey when unlit (bonedo photos); RGB pads', 'color': '#d1dce6'},
            {'part': 'control disc', 'material': V('acrylic ("8\\" Acrylic - Rane ONE" in the parts list)', '3p', PARTS), 'finish': 'black, grooved, white cue stripe', 'color': '#0c0d0e'},
            {'part': 'platter', 'material': V('aluminium (manual p6 item 20: "aluminum platter with speed position dots")', 'pub', M6), 'finish': 'black dotted band, chrome base ring', 'color': '#141517'},
        ],
        'specs': {
            'software': [V('Serato DJ Pro (unlocked while connected)', 'pub', FAQ), V('VirtualDJ (mapping)', '3p', 'raw/pages/virtualdj-one.txt'),
                         V('Algoriddim djay Pro AI (from February 2021)', '3p', 'raw/pages/review-algoriddimpress-rane-one.txt')],
            'decks': 2, 'channels': 2,
            'pads': V('(16) on/off multi-color back-lit pads (8 per deck, 8 modes each)', 'pub', SPEC),
            'pad_modes': V(['Hot Cue / Pitch Play', 'Saved Loop', 'Roll / Auto Loop', 'Sampler / Scratch Bank', 'Slicer / Slicer Loop'], 'pub', MAN),
            'jog': V('7" high-torque motorised platters with a 7.2" control disc on a slipmat, quick-release adapter; HIGH/LOW motor torque switch on the rear', 'pub', DIFF),
            'faders': V('(1) MAG FOUR tension-adjustable crossfader with independent Contour and Reverse controls; (2) standard channel faders with shared Contour and Reverse controls; 100 mm pitch faders (drawing)', 'pub', SPEC),
            'fx': V('software FX only: FX 1-6 keys, DEPTH, BEAT, TAP and two latching / momentary FX paddles; HP/LP filter per channel', 'pub', DIFF),
            'audio': {'converters': V('Cirrus Logic, 24-bit PCM, 48 kHz; 32-bit floating-point DSP', 'pub', SPEC53),
                      'outputs': V(['Main XLR (8 Vrms max)', 'Booth XLR (8 Vrms max)', 'Master RCA (4 Vrms max)', 'headphones 6.35 mm and 3.5 mm TRS (50 mW into 50 ohm)'], 'pub', SPEC),
                      'inputs': V(['2 mic XLR / 6.35 mm TRS combo (gain trim off to +26 dB, 2-band tone)', 'Aux RCA (off to +12 dB, 2-band tone)',
                                   'Deck 1-2 RCA, phono/line switchable (off to +12 dB, 3-band EQ full-cut to +10 dB)'], 'pub', SPEC53),
                      'usb': V('(2) USB Type-B ports (two USB sound cards)', 'pub', SPEC)},
            'power': {'spec': V('IEC, 100-240 V, 50/60 Hz, 50 W consumption', 'pub', SPEC), 'label': V('AC INPUT: 100-240V~ 50/60Hz 150W', 'drw', M9)},
            'midi': None,
            'box_contents': V(['ONE', 'Power Cable', 'USB Cable', 'Software Download Card', 'User Guide', 'Safety & Warranty Manual'], 'pub', 'raw/manuals/one-user-guide-v1.5.pdf#page=3'),
            'price': [V('$1299 / £1299 / €1345 at launch', '3p', DDJT)],
            'firmware': None,
        },
        'io': [],
        'top_panel': {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': prints, 'wells': wells,
                      'print_source': 'legends and panels are drawn by the engine from these records (labels, boxes, frames); brand_mark zones are left blank'},
        'left_panel': left_panel,
        'right_panel': right_panel,
        'front_panel': {'controls': front, 'prints': front_prints, 'src': M8},
        'rear_panel': {'controls': rear, 'prints': rear_prints, 'src': M9},
        'internals': {
            'known': ['From the ONE section of the Instrumental Parts list (3p): left, right, front, main and fader-top-mix PCBs (TWPC19C01801, TWPC19C01401, TWPC19C01501, TWPC19C01701, TWPC19C02701); FSR PCB TWPC19C01601T.',
                      'Motor assembly PCB MD998AYAH01; platter disc MT120520203; quick-release adapter assembly TWMT120442502; 8" acrylic control disc NP612RAN74; slipmat NM1201810.',
                      'Open-frame power supply 28 V / 5.36 A (SPSFSP150-1P01); DC fan 40 x 40 x 20 mm 24 V behind the rear vent.',
                      'Search strip sensor pad OTFSR5K; channel fader pot VRS50304533; MAG FOUR fader PCB TWVRMAGF03S; fader panel MT120443101; bottom chassis MT123032201; rubber foot RU0730609.',
                      'Removable fader plate held by 4 screws (drawing p5).',
                      'Two USB sound cards, one per USB port (differences article).'],
            'not_known': ['board layout and chip set beyond the Cirrus Logic converters', 'motor driver and torque control', 'fader and pot part numbers other than those listed'],
            'note': 'No teardown or service manual saved; spare-parts list in ' + PARTS + '.',
        },
        'models_3d': {'exact': None, 'nearest': [], 'note': 'no downloaded 3D model used; see raw/NOT-FOUND.md',
                      'technique_refs': 'see /mnt/project-files/gear-builder/refs3d/TECHNIQUES.md'},
        'reference_files': ref_files,
        'reference_links': ref_links,
        'gaps': [
            'No side-elevation drawing of the top parts: knob, key, fader cap and platter heights are the parent\'s estimates, checked on the ONE\'s renders (tag est/photo).',
            'Foot height is the parent\'s 26.0 mm (the ONE\'s drawings show no feet); foot centres are from renders (about 3 mm).',
            'No MIDI implementation chart, no teardown, no service manual.',
            'Platter dot rows and counts, the puck shape and the control-disc groove bands are the parent\'s estimates.',
            'The Serato top render prints short lines over the FX keys where the drawing and the real units print FX 1 .. FX 6; the dossier follows the drawing and the real photos.',
            'Only one underside photo (Thomann, small) and no maker underside view.',
            'Function of the small slot at 12 o\'clock of each platter and of the diagonal slot near STOP TIME is not given in the manual.',
        ],
    }
    io = []
    for c in front + rear:
        if c['type'] in ('socket', 'terminal') and c.get('style') != 'fan_grille':
            io.append({'panel': c['surface'], 'id': c['id'], 'type': c['style'].split()[0], 'role': c['name'], 'count': 1})
    d['io'] = io
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    json.dump(d, open(out, 'w'), indent=1, ensure_ascii=False)
    print('controls: top', len(controls), 'front', len(front), 'rear', len(rear), 'prints', len(prints), 'files', len(ref_files), 'links', len(ref_links))


if __name__ == '__main__':
    main()
