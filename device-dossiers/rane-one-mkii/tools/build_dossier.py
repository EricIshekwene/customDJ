"""Build the RANE ONE MKII dossier.json from values measured on the maker's to-scale vector drawings
(User Guide v1.1: page 6 top panel, page 13 front panel, page 14 rear panel), checked against the maker's
top render, press renders and real photos.

usage: python3 -I tools/build_dossier.py <raw/sources.json> <out dossier.json>

Measuring (all with our own scripts: tools/near.py, tools/circles.py, tools/rects.py, tools/keybox.py):
  top    p6:  body outline 520.651 pt = 674 mm (published width) -> 1.294533 mm/pt, origin (36.878, 114.916) pt
  front  p13: face 535.862 pt = 674 mm -> 1.25779 mm/pt; z = 26.0 + (142.71 - y_pt) * k
  rear   p14: face 536.183 pt = 674 mm -> 1.25704 mm/pt; z = 26.0 + (141.009 - y_pt) * k; u = x_rear_view
Measured centres land on round millimetres (mixer centre 337.0 = 674/2; key pitch 20.0; pad pitch 27.5 / 26.0),
which is how we know the scale and origin are right.
"""
import json, sys, datetime, os

M6 = 'raw/manuals/one-mkii-user-guide-v1.1.pdf#page=6'
M13 = 'raw/manuals/one-mkii-user-guide-v1.1.pdf#page=13'
M14 = 'raw/manuals/one-mkii-user-guide-v1.1.pdf#page=14'
MAN = 'raw/manuals/one-mkii-user-guide-v1.1.pdf'
TOPR = 'raw/photos-retailer/andertons-top-1.jpg'
FRONTR = 'raw/photos-official/serato-front-xl.jpg'
REARR = 'raw/photos-official/serato-back-xl.jpg'
LEFTR = 'raw/photos-official/serato-left-xl.jpg'
PAGE = 'raw/pages/rane-com-one-mkii-product-page.txt'
DIFF = 'raw/pages/rane-support-rane-one-x-rane-one-mkii-what-are-the-differences.txt'
FAQ = 'raw/pages/rane-support-rane-one-mkii-frequently-asked-questions.txt'
W, D = 674.0, 316.3
DX = 404.8          # right deck = left deck moved right, not mirrored
FOOT = 26.0         # feet height = underside of the chassis above the desk
TOPZ = 85.2         # top face above the desk

BLK = '#1b1c1f'     # printed legends on the white top
WHITE_TXT = '#f4f5f6'
BLUE = '#3f7fe0'
KEYGREY = '#cfd5dc'


def V(v, c, src=None, note=None):
    d = {'v': v, 'c': c, 'src': src}
    if note:
        d['note'] = note
    return d


def conf(pos='drw', size='drw', h='est', tp=0.3, ts=0.3, th=2.0):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}


controls, prints, wells = [], [], []


def add(**c):
    c.setdefault('surface', 'top'); c.setdefault('conf', conf()); c.setdefault('src', M6)
    c = {k: v for k, v in c.items() if v is not None}
    controls.append(c); return c


def pr(**p):
    p = {k: v for k, v in p.items() if v is not None}
    prints.append(p); return p


def sbox(cid, x, y, d, text, w=13.75, inverse=False):
    """boxed sublabel under a key: a 3.1 mm black box with white text (white box with black text when inverse)"""
    cy = round(y + d / 2 + 2.05 + 1.55, 2)
    pr(id=f'{cid}_subbox', kind='printed_box', rect=[round(x - w / 2, 2), round(cy - 1.55, 2), round(x + w / 2, 2), round(cy + 1.55, 2)],
       color=WHITE_TXT if inverse else BLK, r=0.4, note=f'boxed legend "{text}"')
    return {'sublabel': text, 'sublabel_gap_mm': 3.6, 'sublabel_color': BLK if inverse else WHITE_TXT}


def key(cid, section, name, ref, x, y, w=12.3, d=7.3, light=KEYGREY, label=None, sub=None, sub_inverse=False, fn=None, shift=None,
        hole=None, style='lit_full', h=3.0, **kw):
    extra = sbox(cid, x, y, d, sub, inverse=sub_inverse) if sub else {}
    return add(id=cid, section=section, type='button', name=name, manual_ref=ref, x=round(x, 2), y=round(y, 2), w=w, d=d, h=h,
               hole=hole or {'w': round(w + 0.5, 2), 'd': round(d + 0.5, 2)}, corner_r=1.6, shape='rounded_rect', style=style, light=light,
               label=label, function=fn, shift_fn=shift, conf=conf(h='est', th=1.0), **extra, **kw)


def scale_print(r, dots=9, centre=True, from_deg=150, to_deg=390):
    """the printed dot scale around a knob: drawn by model/extra.js (the engine's dot scale always sweeps 270 deg)"""
    return {'dots': dots, 'r': r, 'from_deg': from_deg, 'to_deg': to_deg, 'centre_mark': centre, 'color': BLK,
            'skip_deg': [270], 'dot_dia': 0.9,
            'note': 'dots every 30 deg from 8 to 4 o\'clock (240 deg), none at 12 o\'clock (legend there); angles clockwise from +x on the top view (drw)'}


# =====================================================================================================
# decks (left values; right = left + 404.8 mm)
# =====================================================================================================
PADC = ['#ff766e', '#fbc46f', '#7f97f5', '#f4ee86', '#86f272', '#eb8fe2', '#80ecf8', '#c495f1']   # pads lit in the maker top render
MODEC = [('#f4f6fa', 'HOT CUE', 'Hot Cue / Pitch Play', '50', 'double-press: Pitch Play'),
         ('#78d870', 'SAVED LOOP', 'Saved Loop / Autoloop', '51', 'double-press: Autoloop'),
         ('#66cfdd', 'ROLL', 'Roll / Stems Roll', '52', 'double-press: Stems Roll'),
         ('#bf9ce3', 'SAMPLER', 'Sampler / Scratch Bank', '53', 'double-press: Scratch Bank'),
         ('#6f90dc', 'STEMS', 'Stems / Stem FX', '54', 'double-press: Stem FX')]
SECC = [('#f88c81', 'HOT CUE', 'BEAT JUMP', 'VOCAL', '44', 'Hot Cue mode', 'Beat Jump'),
        ('#fdd99a', 'S. BANKS', 'STEM ROLL', 'MELODY', '45', 'Scratch Banks mode', 'Stem Roll'),
        ('#8fa4f3', 'SAMPLER', 'STEM FX', 'BASS', '46', 'Sampler mode', 'Stem FX'),
        ('#f7efa6', 'STEMS', 'A.LOOP', 'DRUMS', '47', 'Stems mode', 'Auto Loop')]

for side, dx, n in (('deck_left', 0.0, 1), ('deck_right', DX, 2)):
    X = lambda x: round(x + dx, 2)
    s = side
    # --- top-left block: scroll/load, back, censor
    pr(id=f'{s}.browse_panel', kind='printed_fill', rect=[X(7.85), 3.83, X(30.75), 52.93], r=1.5, color='#1d2022',
       note='dark panel behind scroll/load and back (drw outline, photo colour)')
    add(id=f'{s}.scroll_load', section=s, type='encoder', name='Scroll/Load / Instant Doubles (push encoder)', manual_ref='17', x=X(19.3), y=21.75,
        dia=17.7, skirt_dia=19.0, top_dia=12.0, h=19.0, shape='round', style='encoder large', label='SCROLL / LOAD', label_color=WHITE_TXT,
        label_gap_mm=1.3, function='turn: browse lists; push: load the selected track to this deck', shift_fn='push: instant doubles',
        conf=conf(h='est', th=3.0))
    key(f'{s}.back', s, 'Back / Load Prep', '18', X(19.3), 41.75, label='BACK', label_color=WHITE_TXT, sub='LOAD PREP', sub_inverse=True,
        fn='view the previous screen in the software', shift='add the selected track to Prepare',
        face={'w': 11.33, 'd': 6.25})
    key(f'{s}.censor', s, 'Censor / Silent Cue / Reverse', '19', X(47.5), 20.45, light='#c46f6f', label='CENSOR / SILENT CUE', sub='REVERSE',
        fn='hold: censor (plays reversed while the track keeps its place); double-press: silent cue', shift='reverse playback')
    # --- top row: mode, secondary pad-mode keys
    pr(id=f'{s}.mode_frame', kind='printed_frame', rect=[X(159.89), 3.95, X(174.99), 19.45], r=1.2, color=BLK, line_mm=0.35)
    key(f'{s}.mode', s, 'Mode (secondary pad area)', '43', X(167.5), 14.35, light='#c6cfd5', label='MODE', label_gap_mm=1.4,
        fn='hold and press a secondary pad-mode key to choose the mode')
    pr(id=f'{s}.secondary_panel', kind='printed_fill', rect=[X(178.6), 3.3, X(256.4), 30.4], r=1.2, color='#1d2022',
       note='dark panel behind the four secondary pad-mode keys and their legends')
    for i, (col, lab, sub, stem, ref, fn, dbl) in enumerate(SECC):
        xx = 187.5 + 20 * i
        key(f'{s}.secondary_{i+1}', s, f'Secondary performance pad button {i+1} ({lab.title()} / {sub.title()})', ref, X(xx), 16.95, w=12.3, d=12.3,
            light=col, label=lab, label_color=WHITE_TXT, label_gap_mm=1.3, fn=f'enter {fn}', shift=f'double-press: {dbl}',
            hole={'w': 12.8, 'd': 12.8}, sublabel=sub, sublabel_color=WHITE_TXT, sublabel_gap_mm=1.2)
        pr(id=f'{s}.secondary_{i+1}_stem', kind='printed_box', rect=[X(xx - 7.6), 27.2, X(xx + 7.6), 30.3], color=WHITE_TXT, r=0.3, text=stem,
           text_color=BLK, note='stem name for this key in Stems mode')
    # --- stop time, stem keys, range
    add(id=f'{s}.stop_time', section=s, type='knob', name='Stop Time (brake time)', manual_ref='20', x=X(247.5), y=48.25, dia=14.0, skirt_dia=16.0,
        h=15.0, shape='round', style='knob_pointer', label='STOP TIME', label_gap_mm=4.8, side_labels=['–', '+'], scale_print=scale_print(9.5),
        function='rate at which the platter slows to a stop', conf=conf(h='est', th=3.0))
    pr(id=f'{s}.stem_frame', kind='printed_frame', rect=[X(236.12), 64.07, X(258.88), 116.69], r=2.0, color=BLUE, line_mm=0.45,
       note='blue frame round ACAPELLA and INSTRUMENTAL')
    key(f'{s}.acapella', s, 'Acapella / Stem FX', '41', X(247.5), 76.05, w=12.3, d=12.3, light='#8fa4f3', label='ACAPELLA', sub='STEM FX',
        hole={'w': 12.8, 'd': 12.8}, fn='instant acapella (stems)', shift='Stem FX')
    key(f'{s}.instrumental', s, 'Instrumental / Stem FX', '42', X(247.5), 103.85, w=12.3, d=12.3, light='#8fa4f3', label='INSTRUMENTAL', sub='STEM FX',
        hole={'w': 12.8, 'd': 12.8}, fn='instant instrumental (stems)', shift='Stem FX')
    key(f'{s}.range', s, 'Pitch Range / Keylock', '22', X(247.5), 136.85, light='#91a8f1', label='RANGE', sub='KEYLOCK',
        fn='pitch fader range: 8, 16, 50 %', shift='key lock on/off')
    # --- pitch fader
    add(id=f'{s}.pitch', section=s, type='pitch_fader', name='Pitch fader (100 mm)', manual_ref='23', x=X(247.5), y=213.95,
        slot={'x': X(247.5), 'y0': 158.7, 'y1': 269.2, 'w': 2.8}, travel_mm=100,
        cap={'w': 18.0, 'd': 20.0, 'h': 16.0, 'color': '#3a3b3e', 'finish': 'dark grey cap, white index line'},
        scale={'x0': X(235.34), 'x1': X(259.66), 'y0': 163.95, 'y1': 263.95, 'ticks': 23, 'major_every': 11, 'labels': []},
        h=16.0, shape='slot', style='pitch_100', orientation='vertical', centre_detent=False,
        function='tempo; minus toward the rear, plus toward the DJ', notes='printed scale 163.95 to 263.95 mm = 100.0 mm; maker parts list: SLIDE 10KB 100*15MM',
        conf=conf(h='est', th=3.0))
    pr(id=f'{s}.pitch_zero_led', kind='printed_box', rect=[X(227.2), 212.75, X(232.6), 215.15], color='#2a2b2e', r=0.5,
       note='centre (0 %) indicator lamp left of the pitch scale')
    pr(id=f'{s}.pitch_minus', kind='printed_text', rect=[X(227.4), 152.5, X(232.4), 158.5], text='–', color=BLK)
    pr(id=f'{s}.pitch_up', kind='printed_icon', rect=[X(228.4), 162.45, X(231.4), 165.45], icon='arrow_up', color=BLK)
    pr(id=f'{s}.pitch_down', kind='printed_icon', rect=[X(228.4), 262.45, X(231.4), 265.45], icon='arrow_down', color=BLK)
    pr(id=f'{s}.pitch_plus', kind='printed_text', rect=[X(227.4), 268.5, X(232.4), 274.5], text='+', color=BLK)
    pr(id=f'{s}.pitch_zero_text', kind='printed_text', rect=[X(232.6), 212.2, X(235.0), 215.7], text='0', color=BLK)
    # --- platter
    add(id=f'{s}.platter', section=s, type='jog_wheel', name='Motorised 7-inch platter with control vinyl (direct drive)', manual_ref='13 14 15',
        x=X(117.0), y=126.95, dia=218.0, top_dia=182.88, vinyl_dia=182.88, h=17.6, shape='round', style='platter',
        platter_color='#161718', slipmat_color='#141414', label_color='#0d0e0f', strobe_dots=True,
        platter={'outer_dia': 218.0, 'lip': {'r0': 105.7, 'r1': 109.0, 'h': 3.0, 'color': '#bfc3c7', 'finish': 'chrome'},
                 'strobe_band': {'r_bottom': 105.7, 'r_top': 93.5, 'h0': 3.0, 'h1': 14.0, 'color': '#161718',
                                 'rows': [{'r': 104.6, 'dot_dia': 1.45, 'count': 90, 'phase': 0.0}, {'r': 101.3, 'dot_dia': 2.6, 'count': 90, 'phase': 0.0},
                                          {'r': 98.3, 'dot_dia': 1.45, 'count': 90, 'phase': 0.5}, {'r': 95.2, 'dot_dia': 1.7, 'count': 90, 'phase': 0.0}],
                                 'dot_color': '#c8ccd0',
                                 'note': 'conical band with four rows of strobe dots seen from above between r 94.3 and 105.4 mm (drw: rows at 95.2, 98.3, 101.3, 104.6 mm, 83 to 93 dots found per row, some hidden under legends); 90 per row est.'},
                 'slipmat': {'dia': 182.88, 'h': 1.2, 'color': '#141414'},
                 'control_disc': {'dia': 182.88, 'thickness': 2.4, 'groove_r0': 47.35, 'groove_r1': 89.1, 'color': '#0c0d0e',
                                  'cue_stripe': {'r0': 50.0, 'r1': 90.5, 'w': 2.2, 'angle_deg': 0, 'color': '#f2f2f2'},
                                  'holes': 'three 6 mm holes for custom discs (manual)', 'logo': 'brand_mark (not drawn)'},
                 'puck': {'dia': 38.0, 'top_dia': 34.0, 'h': 13.0, 'color': '#1e2224', 'button': {'w': 6.0, 'd': 4.0, 'angle_deg': 90}},
                 'spindle': {'dia': 7.25, 'top_above_panel': 39.1, 'color': 'chrome'}},
        function='motorised direct-drive platter; the control vinyl rides on a slipmat and scratches like a turntable',
        shift_fn='Shift + pitch bend -/+ : 33 or 45 RPM',
        notes='Engine platter replaced in model/extra.js by a detailed one (chrome lip, conical dotted band, slipmat, grooved disc with cue stripe, quick-release puck, spindle).',
        conf=conf(pos='drw', size='drw', h='photo', th=3.0))
    pr(id=f'{s}.platter_recess', kind='recess_ring', centre=[X(117.0), 126.95], r0=108.8, r1=109.6, color='#0b0b0c')
    pr(id=f'{s}.marker_12', kind='recess', rect=[X(115.5), 5.55, X(118.5), 14.05], r=1.5, color='#111214',
       note='vertical slot at 12 o\'clock of the platter (function not given in the manual)')
    pr(id=f'{s}.marker_diag', kind='recess', rect=[X(204.25), 49.15, X(209.25), 54.15], r=2.5, color='#111214',
       note='diagonal stadium slot about 7.6 x 6.9 mm bbox at 45 deg (function not in the manual); drawn rotated by extra.js')
    # --- lower deck keys
    key(f'{s}.shift', s, 'Shift', '25', X(22.3), 222.65, w=12.3, d=12.3, hole={'w': 12.8, 'd': 12.8}, label='SHIFT',
        fn='hold for secondary functions')
    key(f'{s}.slip', s, 'Slip / Motor', '21', X(211.0), 222.65, w=12.3, d=12.3, hole={'w': 12.8, 'd': 12.8}, light='#7b95f2', label='SLIP',
        sub='MOTOR', fn='slip mode on/off', shift='motor on/off')
    key(f'{s}.cue', s, 'Cue / Previous', '26', X(22.3), 246.55, label='CUE', sub='|◀◀', fn='cue point: set / jump / preview',
        shift='previous track / start of track')
    key(f'{s}.sync', s, 'Sync / Sync Off', '27', X(42.3), 246.55, light='#708df2', label='SYNC', sub='SYNC OFF', fn='match tempo to the other deck',
        shift='sync off')
    for i, (col, lab, nm, ref, dbl) in enumerate(MODEC):
        xx = [71.15, 94.05, 117.0, 139.95, 162.85][i]
        key(f'{s}.padmode_{i+1}', s, f'Pad mode: {nm}', ref, X(xx), 248.97, w=12.4, d=11.95, hole={'w': 13.0, 'd': 12.55}, light=col, label=lab,
            fn=f'pad mode {nm.split(" / ")[0]}', shift=dbl)
    key(f'{s}.param_left', s, 'Parameter ◀', '48', X(191.0), 248.55, label='◀  PARAMETER  ▶', fn='pad-mode parameter left', shift='secondary parameter',
        label_mm=None, legend_mm=1.9, label_gap_mm=2.2)
    key(f'{s}.param_right', s, 'Parameter ▶', '48', X(211.0), 248.55, fn='pad-mode parameter right', shift='secondary parameter')
    controls[-2]['x_label_note'] = 'the PARAMETER legend is centred between the two keys on the device'
    # pads
    for r, y in enumerate((270.65, 296.65)):
        for ci, xx in enumerate((75.75, 103.25, 130.75, 158.25)):
            k = r * 4 + ci
            add(id=f'{s}.pad{k+1}', section=s, type='performance_pad', name=f'Performance pad {k+1}', manual_ref='49', x=X(xx), y=y, w=21.0, d=21.0, h=3.5,
                hole={'w': 22.2, 'd': 22.2}, top={'w': 20.0, 'd': 20.0}, corner_r=2.0, shape='rounded_rect', style='pad_rgb', light='RGB',
                photo_color=PADC[k], function=f'pad {k+1}; function set by the pad mode', conf=conf(h='est', th=1.0))
    # start/stop
    key(f'{s}.start_stop', s, 'Start/Stop', '16', X(32.3), 283.65, w=32.0, d=32.0, h=4.0, hole={'w': 34.8, 'd': 34.8}, light='#53ce65',
        style='framed', cap_text='START•STOP', cap_color='#0b0c0e', fn='start and stop the platter and track', shift=None,
        face={'w': 30.6, 'd': 30.6}, bezel={'w': 34.0, 'd': 34.0})
    # loop block
    pr(id=f'{s}.loop_panel', kind='printed_fill', rect=[X(180.75), 261.65, X(221.25), 307.75], r=1.5, color='#171c20',
       note='dark panel behind the loop keys')
    key(f'{s}.loop_on', s, 'Loop On/Off / Reloop', '28', X(201.0), 274.15, w=31.9, d=9.5, hole={'w': 32.9, 'd': 10.5}, light='#f2a981',
        label='LOOP ON/OFF', label_color=WHITE_TXT, label_gap_mm=1.6, fn='auto-loop of the set length on/off', shift='reloop',
        face={'w': 29.3, 'd': 8.1})
    pr(id=f'{s}.reloop_box', kind='printed_box', rect=[X(185.0), 281.05, X(217.0), 284.15], color='#d8a493', r=0.3, text='RELOOP', text_color=BLK)
    key(f'{s}.loop_in', s, 'Loop In / x1/2', '29', X(191.0), 296.65, light='#e0c5bb', label='x1/2', label_color=WHITE_TXT, label_gap_mm=1.6,
        sub='LOOP IN', sub_inverse=True, fn='loop in point', shift='halve the loop')
    key(f'{s}.loop_out', s, 'Loop Out / x2', '30', X(211.0), 296.65, light='#e0c5bb', label='x2', label_color=WHITE_TXT, label_gap_mm=1.6,
        sub='LOOP OUT', sub_inverse=True, fn='loop out point', shift='double the loop')
    key(f'{s}.bend_minus', s, 'Pitch Bend − / 33 RPM', '24', X(238.5), 296.65, label='–  PITCH BEND  +', legend_mm=1.9, sub='33 RPM',
        fn='hold: slow down temporarily', shift='platter speed 33 1/3 RPM')
    key(f'{s}.bend_plus', s, 'Pitch Bend + / 45 RPM', '24', X(256.5), 296.65, sub='45 RPM', fn='hold: speed up temporarily', shift='platter speed 45 RPM')
    controls[-2]['label_note'] = 'the PITCH BEND legend is centred between the two keys on the device'

# move the shared legends to the pair centre (engine prints a label centred on its control)
for c in controls:
    if c['id'].endswith('param_left') or c['id'].endswith('bend_minus'):
        lab = c.pop('label'); xm = c['x'] + 10.0 if 'param' in c['id'] else c['x'] + 9.0
        pr(id=c['id'].replace('param_left', 'parameter_legend').replace('bend_minus', 'pitch_bend_legend'), kind='printed_text',
           rect=[round(xm - 14, 2), round(c['y'] - 8.4, 2), round(xm + 14, 2), round(c['y'] - 5.0, 2)], text=lab, color=BLK, text_size=1.9)
        c.pop('legend_mm', None); c.pop('label_gap_mm', None)

# brand marks on the decks (never drawn)
pr(id='deck_left.maker_logo', kind='brand_mark', rect=[69.5, 4.2, 95.6, 13.6], note='maker logo, top of the left deck; leave blank')
pr(id='deck_right.partner_logo', kind='brand_mark', rect=[471.6, 4.2, 504.2, 12.8], note='software partner logo, top of the right deck; leave blank')

# =====================================================================================================
# mixer
# =====================================================================================================
m = 'mixer'
for n, xc in ((1, 288.5), (2, 385.5)):
    pr(id=f'mixer.eq_panel_{n}', kind='printed_fill', rect=[round(xc - 16.41, 2), 3.80, round(xc + 16.4, 2), 118.76], r=2.0, color='#46474b',
       note='dark grey (granite look) panel behind the level and EQ knobs of channel %d' % n)
    add(id=f'mixer.level_{n}', section=m, type='knob', name=f'Deck {n} level (gain)', manual_ref='2', x=xc, y=20.45, dia=14.0, skirt_dia=16.0, h=15.0,
        shape='round', style='knob_pointer', label=None, sublabel='LEVEL', sublabel_color=WHITE_TXT, sublabel_gap_mm=3.6,
        scale_print={**scale_print(9.5), 'color': WHITE_TXT}, function='pre-fader, pre-EQ level', conf=conf(h='est', th=3.0))
    for b, (y, lab, ref, stem) in enumerate(((48.25, 'HIGH / VOCAL', '3', 'vocal'), (76.05, 'MID / MELODY', '4', 'melody + bass'), (103.85, 'LOW / DRUMS', '5', 'drums'))):
        add(id=f'mixer.eq_{["high", "mid", "low"][b]}_{n}', section=m, type='knob', name=f'Deck {n} EQ {lab.split(" / ")[0].lower()}', manual_ref=ref,
            x=xc, y=y, dia=14.5, skirt_dia=17.3, h=17.0, shape='round', style='knob_pointer cap white', cap_color='#f2f2f2',
            sublabel=lab, sublabel_color=WHITE_TXT, sublabel_gap_mm=3.2, scale_print={**scale_print(10.45), 'color': WHITE_TXT},
            function=f'EQ {lab.split(" / ")[0].lower()} (kill to +10 dB)', shift_fn=f'Stem Level mode: {stem} stem level', conf=conf(h='est', th=3.0))
    add(id=f'mixer.meter_{n}', section=m, type='led_meter', name=f'Channel {n} meter', manual_ref='9', x=[302.0, 372.0][n - 1], y=39.25,
        w=4.06, d=39.48, leds={'count': 8, 'pitch': 5.0, 'y0': 21.75, 'dia': 2.0, 'colors': ['#ff3b30', '#ff9f1a', '#ff9f1a', '#3ddc5a', '#3ddc5a', '#3ddc5a', '#3ddc5a', '#3ddc5a'], 'lit': 5},
        style='led_8', orientation='vertical', function='mono channel meter, pre level knob, peak hold', conf=conf(h='drw', th=0.5))
    add(id=f'mixer.deck_source_{n}', section=m, type='switch', name=f'Deck {n} source (USB A / Line / USB B)', manual_ref='1', x=[319.5, 354.5][n - 1],
        y=11.65, w=4.2, d=4.2, h=9.0, shape='lever', positions=3, position=1, style='lever_3pos', label='A  LINE  B', label_gap_mm=3.6,
        sublabel=f'DECK {n}', sublabel_gap_mm=3.6, lever_slot={'w': 18.0, 'd': 6.0},
        function='source of this channel: computer on USB A, the rear Line/Phono input, or computer on USB B', conf=conf(h='est', th=3.0))
    pr(id=f'mixer.deck_source_{n}_slot', kind='recess', rect=[[310.5, 345.5][n - 1], 8.65, [328.5, 363.5][n - 1], 14.65], r=3.0, color='#2a2c30')
    key(f'mixer.cue_{n}', m, f'Deck {n} cue / Stem Level', '6', [323.0, 351.0][n - 1], 208.05, w=12.2, d=7.2, label='CUE', sub='STEM LEVEL',
        fn='send this deck to the cue (headphones)', shift='Stem Level mode for the EQ knobs')
    add(id=f'mixer.channel_fx_{n}', section=m, type='knob', name=f'Channel FX {n} (filter, filter roll, noise, flanger)', manual_ref='38', x=xc, y=136.85,
        dia=14.0, skirt_dia=14.0, ring_dia=17.5, h=17.0, shape='round', style='knob_pointer fx_led_ring', light='#3d7ef0', label='CHANNEL FX',
        label_gap_mm=2.2, side_label=['1', ''] if n == 1 else ['', '2'], scale_print=None,
        function='amount of the selected software channel FX; centre off', notes='lit blue ring round the knob; thick printed arc behind it',
        conf=conf(h='est', th=3.0))
    pr(id=f'mixer.channel_fx_{n}_arc', kind='printed_arc', centre=[xc, 136.85], r=10.5, from_deg=135, to_deg=405, color=BLK, line_mm=0.9)
    key(f'mixer.cfx_on_{n}', m, f'CFX On / CFX Select {n}', '39', [286.0, 388.0][n - 1], 161.25, light='#829bf6', label='CFX ON', sub='CFX SELECT',
        fn='channel FX on/off', shift='select the channel FX')
    # FX lock paddles
    px = [313.9, 360.1][n - 1]
    pr(id=f'mixer.paddle_{n}_bezel', kind='printed_fill', rect=[round(px - 16.6, 2), 158.25, round(px + 16.6, 2), 191.45], r=1.6, color='#111214',
       note='black square bezel round the FX paddle')
    wells.append({'id': f'mixer.paddle_{n}_well', 'rect': [round(px - 12.55, 2), 162.3, round(px + 12.55, 2), 187.4], 'r': 1.2})
    add(id=f'mixer.fx_paddle_{n}', section=m, type='paddle_lever', name=f'Effects toggle {n} (latch up / momentary down)', manual_ref='32', x=px, y=174.85,
        w=22.9, d=9.0, h=16.0, cap={'color': '#c9cdd2'}, light='#5b86e5', positions=3, label='LOCK', label_gap_mm=1.5, sublabel='ON',
        sublabel_gap_mm=1.5, function='push away: latch software FX on; pull toward you: momentary; centre: off', conf=conf(h='est', th=3.0))
    # channel fader
    add(id=f'mixer.channel_fader_{n}', section=m, type='channel_fader', name=f'Channel {n} fader (Precision Feel)', manual_ref='11', x=xc, y=233.15,
        slot={'x': xc, 'y0': 206.75, 'y1': 259.55, 'w': 2.8}, travel_mm=45,
        cap={'w': 22.1, 'd': 11.82, 'h': 14.0, 'color': '#1b1c1e', 'finish': 'black cap, white index line'},
        scale={'x0': round(xc - 12.16, 2), 'x1': round(xc + 12.16, 2), 'y0': 213.6, 'y1': 252.7, 'ticks': 11}, h=14.0, shape='slot',
        style='channel_45', orientation='vertical', mechanism='tension-adjustable (magnetic set screw under the fader plate)',
        function='channel volume', notes='tick scale 213.6 to 252.7 = 39.1 mm; slot 52.8 mm', conf=conf(h='est', th=2.0))

# mixer centre column
for b, (x, lab, ref, fn) in enumerate(((319.5, 'MAIN', '7', 'program (main) output level'), (354.5, 'BOOTH', '8', 'booth output level'))):
    add(id=f'mixer.{lab.lower()}', section=m, type='knob', name=f'{lab.title()} level', manual_ref=ref, x=x, y=33.35, dia=14.5, skirt_dia=17.3, h=17.0,
        shape='round', style='knob_pointer cap white', cap_color='#f2f2f2', label='-15dB', label_gap_mm=4.4, sublabel=lab, sublabel_gap_mm=3.0,
        scale_print=scale_print(10.45), function=fn, conf=conf(h='est', th=3.0))
add(id='mixer.main_meter', section=m, type='led_meter', name='Main meters L/R', manual_ref='10', x=337.0, y=39.25, w=9.48, d=39.48,
    leds={'count': 8, 'pitch': 5.0, 'y0': 21.75, 'dia': 2.0, 'columns': [334.5, 339.5], 'colors': ['#ff3b30', '#ff9f1a', '#ff9f1a', '#3ddc5a', '#3ddc5a', '#3ddc5a', '#3ddc5a', '#3ddc5a'], 'lit': 5},
    style='led_8x2', orientation='vertical', function='main mix level, peak hold (pre or post main knob, set in the device menu)', conf=conf(h='drw', th=0.5))
for c0, c1 in ((300.18, 304.24), (369.94, 374.0), (332.26, 341.74)):
    pr(id=f'mixer.meter_window_{c0:.0f}', kind='printed_fill', rect=[c0, 19.51, c1, 58.99], r=0.8, color='#141517', note='meter window')
key('mixer.hwsw_fx', m, 'HW/SW FX / Menu', '36', 319.0, 58.25, light='#8ca3f3', label='HW/SW FX', sub='MENU',
    fn='toggle internal (hardware) and software effects', shift='device menu')
key('mixer.mic1_fx', m, 'Mic 1 FX On / Tap', '37', 355.0, 58.25, light='#d4d8db', label='MIC 1 FX ON', sub='TAP/–AUTO',
    fn='effects on the Mic 1 channel', shift='hold: tap tempo; auto BPM')
add(id='mixer.fx_display', section=m, type='display', name='FX display (OLED)', manual_ref='31', x=337.0, y=79.88, w=40.0, d=17.5,
    screen={'x': 337.0, 'y': 79.35, 'w': 25.08, 'd': 9.68}, style='oled', accent='#e8eef5', h=0.6,
    function='BPM of each channel, beat value, effect parameters, device menu', conf=conf(h='est', th=0.5))
add(id='mixer.fx_parameter', section=m, type='encoder', name='FX Parameter / FX Select (push encoder)', manual_ref='34', x=319.0, y=103.05,
    dia=12.0, skirt_dia=13.3, h=14.0, shape='round', style='encoder pointer', label='PARAMETER', label_gap_mm=2.2, sublabel='FX SELECT',
    sublabel_gap_mm=2.2, function='turn: parameter value; push: bank through parameters', shift_fn='select the effect', conf=conf(h='est', th=3.0))
add(id='mixer.fx_joystick', section=m, type='joystick', name='FX joystick (Main FX: BPM / beat)', manual_ref='35', x=355.0, y=103.05,
    dia=7.31, bezel_dia=10.9, top_dia=5.65, h=15.0, label='BEAT', label_gap_mm=2.4, sublabel='BEAT', sublabel_gap_mm=2.4,
    side_labels=['BPM ◀', '▶ BPM'], function='left/right: manual BPM; up/down: beat value', conf=conf(h='est', th=3.0))
pr(id='mixer.main_fx_text', kind='printed_text', rect=[337.0, 98.8, 342.6, 107.3], text=['MAIN', 'FX'], color=BLK, text_size=1.9)
for i, (x, y, lab, below) in enumerate(((319, 123.25, 'ECHO', False), (337, 123.25, 'RECYCLER', False), (355, 123.25, 'SCALE DN', False),
                                         (319, 141.25, 'REVERB', True), (337, 141.25, 'MATRIX', True), (355, 141.25, 'ECHO OUT', True))):
    c = key(f'mixer.fx_{i+1}', m, f'FX {i+1} ({lab.title()})', '40', x, y, light='#acbcf0',
            fn=f'internal or software effect {i+1} on/off', shift='save / recall effect settings (see SAVE / RECALL legend)')
    if below:
        c['sublabel'] = lab; c['sublabel_gap_mm'] = 2.2
    else:
        c['label'] = lab; c['label_gap_mm'] = 2.0
pr(id='mixer.save_recall', kind='printed_text', rect=[310.0, 130.6, 364.0, 133.9], text='— SAVE —          RECALL —', color=BLK, text_size=1.6)
pr(id='mixer.fx_frame', kind='printed_frame', rect=[309.5, 113.8, 364.5, 150.8], r=1.5, color=BLUE, line_mm=0.4,
   note='thin blue lines group the six FX keys')
add(id='mixer.fx_depth', section=m, type='knob', name='FX Depth', manual_ref='33', x=337.0, y=233.15, dia=14.5, skirt_dia=17.3, h=17.0,
    shape='round', style='knob_pointer cap', cap_color='#489cde', sublabel='FX DEPTH', sublabel_gap_mm=3.4, side_labels=['0', '10'],
    scale_print=scale_print(10.04, dots=9), function='output of the BPM effect module', conf=conf(h='est', th=3.0))
add(id='mixer.crossfader', section=m, type='crossfader', name='Crossfader (MAG FOUR, tension adjustable)', manual_ref='12', x=337.0, y=295.15,
    slot={'y': 295.15, 'x0': 310.6, 'x1': 363.4, 'w': 2.8}, travel_mm=45,
    cap={'w': 11.82, 'd': 22.1, 'h': 14.0, 'color': '#d7dadd', 'finish': 'light grey cap, black index line', 'line_color': '#1b1c1e'},
    scale={'x0': 317.45, 'x1': 356.55, 'y0': 282.99, 'y1': 307.31, 'ticks': 11}, h=14.0, shape='slot', style='crossfader_45',
    orientation='horizontal', mechanism='MAG FOUR magnetic crossfader, tension adjustable', function='blend deck 1 and deck 2',
    conf=conf(h='est', th=2.0))
# fader plate (removable) and its legends
pr(id='mixer.fader_plate', kind='printed_fill', rect=[269.2, 196.65, 404.8, 314.65], color='#eef0f3', r=0.0,
   screws=[[275.5, 180.5], [398.5, 180.5], [275.5, 309.65], [398.5, 309.65]],
   note='removable fader plate (outline in body.seams); 4 screws 6.2 mm heads')
pr(id='mixer.precision_line_l', kind='printed_line', rect=[293.0, 267.85, 315.7, 268.25], color=BLUE)
pr(id='mixer.precision_line_r', kind='printed_line', rect=[345.0, 267.85, 380.0, 268.25], color=BLUE)
pr(id='mixer.fader_1_text', kind='printed_text', rect=[284.5, 265.2, 292.5, 270.8], text='1', color=BLK)
pr(id='mixer.fader_2_text', kind='printed_text', rect=[381.5, 265.2, 389.5, 270.8], text='2', color=BLK)
pr(id='mixer.precision_feel_mark', kind='brand_mark', rect=[315.7, 263.0, 345.0, 270.5], note='fader trade name in blue; leave blank')
pr(id='mixer.crossfader_mark', kind='brand_mark', rect=[272.7, 278.0, 296.1, 287.6], note='crossfader trade name; leave blank')
pr(id='mixer.model_name', kind='brand_mark', rect=[369.3, 282.7, 396.1, 294.0], note='model name print; leave blank')
pr(id='mixer.lock_text', kind='printed_text', rect=[327.0, 199.5, 347.0, 202.5], text='', color=BLK, note='placeholder (no legend here)')
prints[:] = [p for p in prints if p.get('text') != '' or p['kind'] != 'printed_text']

# =====================================================================================================
# front, rear
# =====================================================================================================
def fconf():
    return {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.4, 'size': 0.4}}


front = []
def fk(cid, name, ref, x, z, dia=15.04, skirt=16.04, label=None, style='knob_pointer cap grey', cap_color='#6b6e72', **kw):
    c = dict(id=cid, name=name, type='knob', surface='front', manual_ref=ref, x=x, z=z, dia=dia, skirt_dia=skirt, protrude=13.0, style=style,
             cap_color=cap_color, label=label, conf={'pos': 'drw', 'size': 'drw', 'h': 'est', 'tol_mm': {'pos': 0.4, 'size': 0.4, 'h': 3.0}}, src=M13)
    c.update(kw); front.append({k: v for k, v in c.items() if v is not None})
def fs(cid, name, ref, x, z, positions=2, w=6.9, label=None, position=0, **kw):
    c = dict(id=cid, name=name, type='switch', surface='front', manual_ref=ref, x=x, z=z, w=w, hgt=4.0, protrude=3.0, shape='slide',
             positions=positions, position=position, style='slide_%dpos' % positions, label=label, conf=fconf(), src=M13)
    c.update(kw); front.append({k: v for k, v in c.items() if v is not None})

fs('front.mic1_on', 'Mic 1 Off/On', '1', 40.33, 49.22, label=None, legend='OFF ON')
fk('front.mic1_level', 'Mic 1 level', '2', 57.39, 55.29, label='LEVEL', scale='off .. +26 dB')
fk('front.mic1_low', 'Mic 1 EQ low', '3', 81.45, 55.29, dia=14.04, skirt=15.04, label='LOW')
fk('front.mic1_high', 'Mic 1 EQ high', '3', 105.51, 55.29, dia=14.04, skirt=15.04, label='HIGH')
fs('front.mic2_aux', 'Mic 2 – Aux / Off / Mic 2', '4', 133.08, 49.22, positions=3, w=8.8, position=1, legend='AUX OFF MIC 2')
fk('front.mic2_level', 'Mic 2 / Aux level', '5', 148.61, 55.29, label='LEVEL')
fk('front.mic2_low', 'Mic 2 / Aux EQ low', '6', 172.67, 55.29, dia=14.04, skirt=15.04, label='LOW')
fk('front.mic2_high', 'Mic 2 / Aux EQ high', '6', 196.72, 55.29, dia=14.04, skirt=15.04, label='HIGH')
fk('front.sampler_level', 'Sampler level', '7', 238.32, 55.29, label='SAMPLER LEVEL', cap_color='#2f6fd6', body_color='#2b5fbf',
   style='knob_pointer cap', note='blue knob (photo)')
fs('front.deck1_reverse', 'Deck 1 channel-fader reverse', '8', 267.18, 49.32, label=None, legend='DECK 1 REVERSE  OFF ON')
fk('front.deck_contour', 'Deck (channel fader) contour', '9', 288.23, 55.41, label='DECK CONTOUR', scale='slow .. fast')
fs('front.deck2_reverse', 'Deck 2 channel-fader reverse', '8', 309.28, 49.32, label=None, legend='DECK 2 REVERSE  OFF ON')
fk('front.xf_contour', 'Crossfader contour', '10', 385.67, 55.29, label='CROSSFADER CONTOUR', scale='slow .. fast')
fs('front.xf_reverse', 'Crossfader reverse', '11', 406.73, 49.22, label='REVERSE')
fk('front.cue_mix', 'Cue mix (cue / main)', '12', 480.90, 55.29, label='CUE MIX', scale='cue .. main')
fs('front.split_cue', 'Split cue', '13', 507.98, 49.22, label='SPLIT')
fk('front.cue_level', 'Cue (headphone) level', '14', 535.03, 55.29, label='CUE LEVEL')
front.append(dict(id='front.phones_3_5', name='Headphones 3.5 mm (1/8") TRS', type='socket', surface='front', manual_ref='15', x=563.09, z=47.78,
                  dia=7.0, protrude=0.8, style='jack_3_5', label=None, conf=fconf(), src=M13))
front.append(dict(id='front.phones_6_35', name='Headphones 6.35 mm (1/4") TRS', type='socket', surface='front', manual_ref='15', x=581.10, z=51.79,
                  dia=14.0, inner_dia=9.04, protrude=1.0, style='jack_6_35 hex', label=None, conf=fconf(), src=M13))
front_prints = [
    {'id': 'front.top_edge', 'kind': 'printed_line', 'rect_xz': [0.0, 82.6, 674.0, 83.2], 'color': '#2a2b2e', 'note': 'dark top edge of the face under the top plate'},
    {'id': 'front.mic1_group', 'kind': 'printed_line', 'rect_xz': [52.0, 72.4, 110.5, 72.7], 'color': BLK},
    {'id': 'front.mic1_title', 'kind': 'printed_text', 'x': 81.45, 'z': 74.3, 'text': 'MIC 1', 'size': 1.8, 'color': BLK},
    {'id': 'front.mic2_group', 'kind': 'printed_line', 'rect_xz': [143.5, 72.4, 201.8, 72.7], 'color': BLK},
    {'id': 'front.mic2_title', 'kind': 'printed_text', 'x': 172.67, 'z': 74.3, 'text': 'MIC 2 / AUX', 'size': 1.8, 'color': BLK},
    {'id': 'front.mic1_sw_text', 'kind': 'printed_text', 'x': 40.33, 'z': 45.2, 'text': 'OFF ON', 'size': 1.4, 'color': BLK},
    {'id': 'front.mic2_sw_text', 'kind': 'printed_text', 'x': 133.08, 'z': 45.2, 'text': 'AUX OFF MIC 2', 'size': 1.4, 'color': BLK},
    {'id': 'front.deck1_rev_text', 'kind': 'printed_text', 'x': 267.18, 'z': 55.6, 'text': 'DECK 1 REVERSE', 'size': 1.4, 'color': BLK},
    {'id': 'front.deck2_rev_text', 'kind': 'printed_text', 'x': 309.28, 'z': 55.6, 'text': 'DECK 2 REVERSE', 'size': 1.4, 'color': BLK},
    {'id': 'front.rev_off_on_1', 'kind': 'printed_text', 'x': 267.18, 'z': 45.2, 'text': 'OFF ON', 'size': 1.4, 'color': BLK},
    {'id': 'front.rev_off_on_2', 'kind': 'printed_text', 'x': 309.28, 'z': 45.2, 'text': 'OFF ON', 'size': 1.4, 'color': BLK},
    {'id': 'front.rev_off_on_xf', 'kind': 'printed_text', 'x': 406.73, 'z': 45.2, 'text': 'OFF ON', 'size': 1.4, 'color': BLK},
    {'id': 'front.split_off_on', 'kind': 'printed_text', 'x': 507.98, 'z': 45.2, 'text': 'OFF ON', 'size': 1.4, 'color': BLK},
    {'id': 'front.phones_frame', 'kind': 'printed_frame', 'rect_xz': [555.5, 40.0, 590.5, 70.5], 'r': 1.5, 'color': BLK, 'title': 'HEADPHONES'},
    {'id': 'front.screw_l', 'kind': 'printed_box', 'rect_xz': [6.5, 35.5, 9.5, 38.5], 'r': 1.5, 'color': '#3a3b3e', 'note': 'screw head'},
    {'id': 'front.screw_r', 'kind': 'printed_box', 'rect_xz': [664.5, 35.5, 667.5, 38.5], 'r': 1.5, 'color': '#3a3b3e', 'note': 'screw head'},
    {'id': 'front.maker_logo', 'kind': 'brand_mark', 'rect_xz': [610.0, 45.0, 660.0, 61.0], 'note': 'maker logo, black print; leave blank'},
]

rear = []
def rc(cid, name, ref, u, z, typ='socket', **kw):
    c = dict(id=cid, name=name, type=typ, surface='rear', manual_ref=ref, x=round(W - u, 2), x_rear_view=u, z=z, conf=fconf(), src=M14)
    c.update(kw); rear.append({k: v for k, v in c.items() if v is not None})

rc('rear.mic2_in', 'Mic 2 input (XLR / 6.35 mm TRS combo)', '1', 29.15, 51.66, dia=24.04, style='combo xlr_female', label='MIC 2', protrude=1.6)
rc('rear.mic1_in', 'Mic 1 input (XLR / 6.35 mm TRS combo)', '1', 56.69, 51.66, dia=24.04, style='combo xlr_female', label='MIC 1', protrude=1.6)
rc('rear.aux_in_l', 'Aux in L (RCA)', '2', 79.23, 57.17, dia=11.02, sleeve_dia=8.31, style='rca_white', label='AUX IN', protrude=2.5)
rc('rear.aux_in_r', 'Aux in R (RCA)', '2', 79.23, 43.15, dia=11.02, sleeve_dia=8.31, style='rca_red', protrude=2.5, print_label=False)
rc('rear.deck2_line_phono', 'Deck 2 Line/Phono selector', '3', 95.25, 43.2, typ='switch', w=5.41, hgt=8.11, protrude=2.0, shape='slide',
   positions=2, position=1, style='slide_2pos', legend='LINE / PHONO')
rc('rear.deck2_in_l', 'Deck 2 phono/line in L (RCA)', '4', 109.27, 57.17, dia=11.02, sleeve_dia=8.31, style='rca_white', label='DECK 2', protrude=2.5)
rc('rear.deck2_in_r', 'Deck 2 phono/line in R (RCA)', '4', 109.27, 43.15, dia=11.02, sleeve_dia=8.31, style='rca_red', protrude=2.5)
rc('rear.deck1_in_l', 'Deck 1 phono/line in L (RCA)', '4', 125.29, 57.17, dia=11.02, sleeve_dia=8.31, style='rca_white', label='DECK 1', protrude=2.5)
rc('rear.deck1_in_r', 'Deck 1 phono/line in R (RCA)', '4', 125.29, 43.15, dia=11.02, sleeve_dia=8.31, style='rca_red', protrude=2.5)
rc('rear.deck1_line_phono', 'Deck 1 Line/Phono selector', '3', 141.32, 43.2, typ='switch', w=5.41, hgt=8.11, protrude=2.0, shape='slide',
   positions=2, position=1, style='slide_2pos', legend='LINE / PHONO')
rc('rear.phono_ground', 'Phono ground terminal', '5', 142.8, 70.2, typ='terminal', dia=6.4, protrude=8.0, style='ground', label=None,
   note='label PHONO GROUND below it')
rc('rear.main_rca_l', 'Main out L (RCA)', '6', 160.35, 57.17, dia=11.02, sleeve_dia=8.31, style='rca_white', label='MAIN', protrude=2.5)
rc('rear.main_rca_r', 'Main out R (RCA)', '6', 160.35, 43.15, dia=11.02, sleeve_dia=8.31, style='rca_red', protrude=2.5)
for i, (u, lab, ref, nm) in enumerate(((182.88, 'RIGHT', '7', 'Main out R (XLR)'), (210.42, 'LEFT', '7', 'Main out L (XLR)'),
                                        (243.97, 'RIGHT', '8', 'Booth out R (XLR)'), (271.51, 'LEFT', '8', 'Booth out L (XLR)'))):
    rc(f'rear.{["main_xlr_r", "main_xlr_l", "booth_xlr_r", "booth_xlr_l"][i]}', nm, ref, u, 49.16, dia=22.03, style='xlr_male nickel', label=lab,
       protrude=1.6, screw_pitch_mm=[21.2, 21.2])
rc('rear.usb_b', 'USB port "USB B" (Type-B)', '9', 307.77, 42.35, w=12.02, hgt=11.41, style='usb_b orange', label='USB B', protrude=1.0)
rc('rear.usb_a', 'USB port "USB A" (Type-B)', '9', 325.79, 42.35, w=12.02, hgt=11.41, style='usb_b orange', label='USB A', protrude=1.0,
   note='both ports are USB Type-B sockets; A/B names the computer')
rc('rear.motor_torque', 'Motor torque switch (High / Low)', '10', 352.83, 41.15, typ='switch', w=10.62, hgt=5.61, protrude=2.0, shape='slide',
   positions=2, position=0, style='slide_2pos', label='MOTOR TORQUE', legend='HIGH LOW')
rc('rear.fan', 'Cooling fan vent', '11', 545.42, 50.76, typ='socket', dia=40.0, style='fan_grille', screw_pitch_mm=33.56,
   note='round grille with concentric slots; 4 screws on a 33.56 mm square')
rc('rear.ac_in', 'AC inlet (IEC C14)', '12', 595.0, 49.36, w=28.0, hgt=20.5, flange_w=46.0, screw_pitch=40.06, style='iec_c14', label=None,
   print='AC INPUT: 100-240V~ 50/60Hz 150W', protrude=1.0)
rc('rear.power', 'Power button', '13', 642.06, 48.96, typ='button', dia=15.32, hole_dia=17.76, h=1.5, style='round_icon metal_bezel',
   cap_icon='power', light='#e8e8ea', label=None)
rear_prints = [
    {'id': 'rear.top_edge', 'kind': 'printed_line', 'rect_xz_rear_view': [0.0, 82.6, 674.0, 83.2], 'color': '#2a2b2e'},
    {'id': 'rear.frame_inputs', 'kind': 'printed_frame', 'rect_xz_rear_view': [12.93, 33.87, 147.48, 76.49], 'r': 2.5, 'color': BLK},
    {'id': 'rear.frame_outputs', 'kind': 'printed_frame', 'rect_xz_rear_view': [151.29, 33.87, 285.84, 76.49], 'r': 2.5, 'color': BLK},
    {'id': 'rear.dividers', 'kind': 'printed_lines', 'x_rear_view': [71.17, 90.6, 225.57], 'z': [35.4, 75.3], 'color': BLK},
    {'id': 'rear.main_out_title', 'kind': 'printed_text', 'x': 674 - 196.65, 'x_rear_view': 196.65, 'z': 72.2, 'text': 'MAIN OUT', 'size': 1.8, 'color': BLK},
    {'id': 'rear.booth_out_title', 'kind': 'printed_text', 'x': 674 - 257.74, 'x_rear_view': 257.74, 'z': 72.2, 'text': 'BOOTH OUT', 'size': 1.8, 'color': BLK},
    {'id': 'rear.line_1', 'kind': 'printed_text', 'x': 674 - 95.25, 'x_rear_view': 95.25, 'z': 49.85, 'text': 'LINE', 'size': 1.3, 'color': BLK},
    {'id': 'rear.phono_1', 'kind': 'printed_text', 'x': 674 - 95.25, 'x_rear_view': 95.25, 'z': 36.55, 'text': 'PHONO', 'size': 1.3, 'color': BLK},
    {'id': 'rear.line_2', 'kind': 'printed_text', 'x': 674 - 141.32, 'x_rear_view': 141.32, 'z': 49.85, 'text': 'LINE', 'size': 1.3, 'color': BLK},
    {'id': 'rear.phono_2', 'kind': 'printed_text', 'x': 674 - 141.32, 'x_rear_view': 141.32, 'z': 36.55, 'text': 'PHONO', 'size': 1.3, 'color': BLK},
    {'id': 'rear.ground_text', 'kind': 'printed_text', 'x': 674 - 141.3, 'x_rear_view': 141.3, 'z': 61.5, 'text': 'PHONO GROUND', 'size': 1.3, 'color': BLK},
    {'id': 'rear.lr_text', 'kind': 'printed_text', 'x': 674 - 86.0, 'x_rear_view': 86.0, 'z': 57.2, 'text': 'L', 'size': 1.6, 'color': BLK},
    {'id': 'rear.torque_text', 'kind': 'printed_text', 'x': 674 - 352.8, 'x_rear_view': 352.8, 'z': 47.6, 'text': 'HIGH   LOW', 'size': 1.3, 'color': BLK},
    {'id': 'rear.power_text', 'kind': 'printed_text', 'x': 674 - 642.06, 'x_rear_view': 642.06, 'z': 33.3, 'text': 'POWER', 'size': 1.4, 'color': BLK},
    {'id': 'rear.ac_text', 'kind': 'printed_text', 'x': 674 - 595.0, 'x_rear_view': 595.0, 'z': 33.6, 'text': 'AC INPUT: 100-240V~  50/60Hz  150W', 'size': 1.1, 'color': BLK},
    {'id': 'rear.screw_l', 'kind': 'printed_box', 'rect_xz_rear_view': [6.5, 35.5, 9.5, 38.5], 'r': 1.5, 'color': '#3a3b3e'},
    {'id': 'rear.screw_r', 'kind': 'printed_box', 'rect_xz_rear_view': [664.5, 35.5, 667.5, 38.5], 'r': 1.5, 'color': '#3a3b3e'},
    {'id': 'rear.maker_logo', 'kind': 'brand_mark', 'rect_xz_rear_view': [388.5, 45.9, 443.0, 65.1], 'note': 'maker logo; leave blank'},
    {'id': 'rear.partner_logo', 'kind': 'brand_mark', 'rect_xz_rear_view': [455.3, 51.0, 499.3, 62.5], 'note': 'software partner logo; leave blank'},
]

end_note = ('white end plate: four screws along the top, three pressed horizontal ribs in front of and behind a raised maker logo plate; '
            'the ribs are drawn by model/extra.js; the logo plate is a brand_mark')
left_panel = {'size_mm': [D, TOPZ - FOOT], 'controls': [],
              'prints': [{'id': 'left.top_edge', 'kind': 'printed_line', 'rect_yz': [0.0, 82.6, D, 83.2], 'color': '#2a2b2e'},
                         {'id': 'left.rear_edge', 'kind': 'printed_line', 'rect_yz': [0.0, FOOT, 1.4, TOPZ], 'color': '#1d1e20', 'note': 'dark folded edge of the end plate (photo: serato-right-xl, press low angle)'},
                         {'id': 'left.front_edge', 'kind': 'printed_line', 'rect_yz': [D - 1.4, FOOT, D, TOPZ], 'color': '#1d1e20'},
                         {'id': 'left.maker_logo', 'kind': 'brand_mark', 'rect_yz': [100.0, 37.0, 216.0, 79.0], 'note': 'large maker logo plate; leave blank'}] +
                        [{'id': f'left.screw_{i}', 'kind': 'printed_box', 'rect_yz': [y - 1.6, 77.6, y + 1.6, 80.8], 'r': 1.6, 'color': '#2a2b2e'} for i, y in enumerate((8.0, 104.0, 212.0, 308.0))],
              'note': end_note, 'src': LEFTR}
right_panel = {'size_mm': [D, TOPZ - FOOT], 'controls': [],
               'prints': [{'id': 'right.top_edge', 'kind': 'printed_line', 'rect_yz': [0.0, 82.6, D, 83.2], 'color': '#2a2b2e'},
                         {'id': 'right.rear_edge', 'kind': 'printed_line', 'rect_yz': [0.0, FOOT, 1.4, TOPZ], 'color': '#1d1e20', 'note': 'dark folded edge of the end plate (photo: serato-right-xl, press low angle)'},
                         {'id': 'right.front_edge', 'kind': 'printed_line', 'rect_yz': [D - 1.4, FOOT, D, TOPZ], 'color': '#1d1e20'},
                          {'id': 'right.maker_logo', 'kind': 'brand_mark', 'rect_yz': [100.0, 37.0, 216.0, 79.0], 'note': 'large maker logo plate; leave blank'}] +
                         [{'id': f'right.screw_{i}', 'kind': 'printed_box', 'rect_yz': [y - 1.6, 77.6, y + 1.6, 80.8], 'r': 1.6, 'color': '#2a2b2e'} for i, y in enumerate((8.0, 104.0, 212.0, 308.0))],
               'note': end_note + ' (same as the left end, from retailer end photos)', 'src': 'raw/photos-retailer/djcityau-right-1.jpg'}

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
    ref_links = [{k: s.get(k) for k in ('url', 'page_url', 'kind', 'owner', 'notes')} for s in sources if not s.get('file')]
    ref_links += [
        {'url': 'https://www.rane.com/one-mkii.html', 'page_url': 'https://www.rane.com/one-mkii.html', 'kind': 'page', 'owner': 'RANE',
         'notes': 'maker product page; saved text in raw/pages/rane-com-one-mkii-product-page.txt confirmed 674 x 345 x 124.3 mm, 11.14 kg, 50 W, connectors'},
    ]

    d = {
        'schema_version': '1.1',
        'id': 'rane-one-mkii',
        'generated': datetime.date.today().isoformat(),
        'identity': {
            'brand': 'RANE', 'model': 'ONE MKII', 'maker': 'RANE (inMusic Brands)', 'category': 'controller', 'decks': 2, 'mixer_channels': 2,
            'year_released': V(2025, '3p', 'raw/pages/gc-media-alert.txt', 'Guitar Center media alert dated August 26, 2025 announces the unit'),
            'item_no': None,
            'naming': 'Show as "in the style of a 2-channel DJ controller with motorised platters"; never as the maker\'s or as affiliated.',
            'sibling': 'RANE FOUR (4-channel stems controller, same maker; dossier device-dossiers/rane-four)',
            'variants': [{
                'name': 'RANE ONE (original, 2020)',
                'year': V(2020, 'mem', None, 'year from memory; the saved pages do not state it'),
                'differences': V(['black finish (MKII is white)', 'software FX only (MKII adds internal hardware FX and an OLED FX display)',
                                  'touch strip where the MKII has the secondary pad area (8 pad modes)', 'standard channel faders (MKII: Precision Feel, tension adjustable)',
                                  'no dedicated sampler level knob, no Acapella/Instrumental keys, no Stem Level EQ, no Mic 1 FX',
                                  'same size 674 x 345 x 124.3 mm; weight 23.55 lb (10.68 kg) against 24.56 lb (11.14 kg)'],
                                 'pub', DIFF),
                'files': 'raw/*/sibling-rane-one/ (manual v1.5, product page, photos)',
                'note': 'same body and platters; FAQ: cases made for the ONE fit the MKII'}],
        },
        'coordinate_system': {
            'units': 'mm',
            'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ. A control\'s x,y is its centre.',
            'front': 'x as on top (from the unit\'s left); z up from the desk.',
            'rear': 'x in the same unit frame as the top (so the rear view is mirrored); x_rear_view is the distance from the viewer\'s left when looking at the back; z up from the desk.',
            'left_panel': 'the left end face: y as on top (from the rear edge), z up from the desk',
            'right_panel': 'the right end face: y as on top (from the rear edge), z up from the desk',
            'heights': 'h is height above the top face; the top face is 85.2 mm above the desk (26.0 mm feet + 57.2 mm chassis + 2.0 mm top plate).',
            'note': 'Front and rear coordinates come from the manual\'s to-scale face drawings (pages 13 and 14), scaled to the 674 mm width.',
        },
        'confidence_tags': {'pub': 'published by the maker', '3p': 'third party (retailer, review), in the saved page text', 'drw': 'measured on the maker\'s to-scale vector drawing',
                            'photo': 'measured or read on a photo or render', 'est': 'estimated', 'mem': 'from memory, not checked'},
        'body': {
            'published': {
                'width_mm': V(674, 'pub', PAGE), 'depth_mm': V(345, 'pub', PAGE, 'includes the front knobs and the rear sockets; the top face itself is 316.3 mm deep'),
                'height_mm': V(124.3, 'pub', PAGE, 'to the spindle tips'),
                'weight_kg': [V(11.14, 'pub', PAGE, '24.56 lbs (11.14 kg) on the product page, the differences article and in the bonedo test'),
                              V(10.68, 'pub', FAQ, 'the FAQ says "24.56 lbs. (10.68 kg)": the pound figure matches 11.14 kg, the kilogram figure is the original ONE\'s (differences article: ONE 23.55 lbs / 10.68 kg)')],
                'conflicts': [
                    'Weight: 11.14 kg / 24.56 lb (maker page, differences article, bonedo "Gewicht: 11,14 kg") vs 10.68 kg (maker FAQ, Thomann "Weight: 10.68 kg", Chuck Levin\'s 23.55 lb); also 11.6 kg (Digital DJ Tips review) and 19.18 lb (Amazon "Item Weight"). 10.68 kg / 23.55 lb is the original ONE\'s weight in the maker\'s differences article.',
                    'Depth: 345 mm published (overall) vs 316.3 mm top face (drawing) vs 12.48 in = 317.0 mm (Amazon "Product Dimensions"); the 28.7 mm difference is the front knobs (about 13 mm) and rear sockets.',
                    'Height: 124.3 mm published (Guitar Center and Musician\'s Friend 12.43 cm, Thomann 124 mm); Digital DJ Tips gives 658 x 386 x 82 mm.',
                    'Power: 50 W (maker page and manual) vs 150W printed on the rear panel (maker rear render).',
                    'bonedo\'s spec box also lists 783 x 402 x 109 mm, which are the FOUR\'s figures; its text gives 674 x 345 x 124.3 mm.'],
            },
            'measured': {
                'top_face_width_mm': V(674.0, 'pub', M6, 'the drawing is scaled so this equals the published width'),
                'top_face_depth_mm': V(316.3, 'drw', M6, 'Amazon 12.48 in = 317.0 mm agrees within 0.2 %'),
                'top_face_above_desk_mm': V(85.2, 'drw', M14, 'rear view: chassis 26.0 to 83.2 mm, top plate edge to 85.24 mm'),
                'chassis_height_mm': V(57.2, 'drw', M13, 'front face 26.0 to 83.2 mm'),
                'top_plate_mm': V(2.0, 'drw', M14, 'two lines at 84.74 and 85.24 mm above the face in the rear view; black edge band in the end photos'),
                'foot_height_mm': V(26.0, 'drw', M13, 'face bottom at 26.0 mm in both face drawings; feet 27 mm in the front render'),
                'tallest_part_above_top_mm': V(39.1, 'pub', PAGE, 'spindle tip: published 124.3 mm height minus 85.2 mm'),
                'scale_checks': [
                    'Top face depth 316.3 mm (drawing scaled to the 674 mm width) vs 12.48 in = 317.0 mm (Amazon): 0.2 %.',
                    'Pitch fader printed scale 163.95 to 263.95 mm = 100.0 mm vs bonedo "10 cm langen Pitch Control" and the parts list "SLIDE 10KB 100*15MM".',
                    'Platter outer 218.0 mm vs bonedo "8.5-inch" (215.9 mm): 1.0 %.',
                    'Control disc 182.88 mm vs manual 7.2 in (182.9 mm): exact.',
                    'IEC inlet screw pitch 40.06 mm vs the standard 40 mm: 0.15 %.',
                    'Mixer centre at x = 337.0 = 674 / 2; key pitch 20.0 mm; pad pitch 27.5 x 26.0 mm.',
                    'Andertons top render: top face 2743 x 1277 px = ratio 2.148 vs drawing 2.131 (the render is shot slightly from the front, so the depth is foreshortened by 0.8 %).'],
            },
            'silhouette_top': {'shape': 'rectangle', 'corner_radius_mm': V(1.5, 'photo', TOPR), 'outline_mm': [[0, 0], [W, 0], [W, D], [0, D]],
                               'extras': 'a flat white slab on four tall round feet; the platters and spindles stand 39 mm above the top'},
            'modules': [{'id': 'deck_left', 'rect': [0, 0, 268.9, D]}, {'id': 'mixer', 'rect': [268.9, 0, 405.1, D]},
                        {'id': 'deck_right', 'rect': [405.1, 0, W, D], 'note': 'the right deck is the left deck moved 404.8 mm to the right, not mirrored'}],
            'seams': [{'x': 268.9, 'width_mm': 0.6, 'c': 'drw', 'note': 'deck plate / mixer plate joint'},
                      {'x': 405.1, 'width_mm': 0.6, 'c': 'drw'},
                      {'y': 175.0, 'x0': 269.2, 'x1': 293.5, 'width_mm': 0.5, 'c': 'drw', 'note': 'fader plate top edge'},
                      {'y': 175.0, 'x0': 380.5, 'x1': 404.8, 'width_mm': 0.5, 'c': 'drw'},
                      {'x': 293.5, 'y0': 175.0, 'y1': 196.65, 'width_mm': 0.5, 'c': 'drw'},
                      {'x': 380.5, 'y0': 175.0, 'y1': 196.65, 'width_mm': 0.5, 'c': 'drw'},
                      {'y': 196.65, 'x0': 293.5, 'x1': 380.5, 'width_mm': 0.5, 'c': 'drw', 'note': 'fader plate notch under the FX paddles'},
                      {'y': 314.65, 'x0': 269.2, 'x1': 404.8, 'width_mm': 0.5, 'c': 'drw', 'note': 'fader plate front edge'}],
            'end_caps': {'note': end_note, 'c': 'photo', 'src': LEFTR},
            'front_fascia': {'print': 'white face, black legends, maker logo at the right (brand_mark)', 'controls': [c['id'] for c in front]},
            'feet': {'count': 4, 'shape': 'tall round rubber feet with a centre recess', 'diameter_mm': V(69.0, 'photo', REARR),
                     'height_mm': V(26.0, 'drw', M13), 'centres_mm': [{'x': 54.0, 'y': 42.0}, {'x': 620.0, 'y': 42.0}, {'x': 54.0, 'y': 272.0}, {'x': 620.0, 'y': 272.0}],
                     'conf': {'pos': 'photo', 'tol_mm': {'pos': 4.0}}, 'src': 'raw/photos-retailer/thomann-underside-1.jpg',
                     'note': 'x from the front and rear renders, y from the end render and the underside photo'},
            'underside': {'note': 'four feet, two square raised motor covers, a centre label plate, a vent grille front-left, many screws', 'c': 'photo',
                          'src': 'raw/photos-retailer/thomann-underside-1.jpg'},
            'side_insets': [],
            'top_plate_finish': 'white, matte (bonedo: "matt-gebürstete Oberfläche"), black legends; dark granite-look panels behind the EQ columns',
            'engine': {'body_color': '#e7e9ec', 'face_color': '#eceef0', 'top_color': '#e6e8eb', 'legend_color': BLK, 'legend_dim_color': '#4a4d52',
                       'top_plate_mm': 2.0, 'top_plate_color': '#1d1e20', 'top_roughness': 0.7, 'body_roughness': 0.6},
        },
        'materials': [
            {'part': 'top plates and chassis', 'material': V('metal (steel chassis, aluminium-look top)', 'est', None, 'bonedo calls the top matt-brushed; not confirmed'),
             'finish': 'white matte paint, black print', 'color': '#e6e8eb'},
            {'part': 'feet', 'material': V('rubber', 'photo', 'raw/photos-retailer/thomann-underside-1.jpg'), 'finish': 'black', 'color': '#111113'},
            {'part': 'knobs', 'material': V('plastic', 'est'), 'finish': 'black, ribbed; white caps on EQ/main/booth; blue FX depth and sampler level', 'color': '#1c1d20'},
            {'part': 'keys and pads', 'material': V('silicone rubber, backlit', '3p', 'raw/pages/review-bonedo-1.txt', 'bonedo: geriffelte Gummi-Oberfläche'),
             'finish': 'light grey when unlit; RGB pads', 'color': '#cfd5dc'},
            {'part': 'control disc', 'material': V('acrylic (8" acrylic vinyl in the parts list)', '3p', 'raw/pages/internals-instrumentalparts-rane-one-mkii-and-one-parts.txt'),
             'finish': 'black, grooved, white cue stripe', 'color': '#0c0d0e'},
            {'part': 'platter', 'material': V('metal with chrome lip', 'photo', TOPR), 'finish': 'black dotted strobe band, chrome base ring', 'color': '#161718'},
        ],
        'specs': {
            'software': [V('Serato DJ Pro (included)', 'pub', PAGE), V('VirtualDJ (mapping)', '3p', 'raw/pages/virtualdj-onemkii.txt'),
                         V('Algoriddim djay Pro', '3p', 'raw/pages/djay-algoriddim-community.txt')],
            'decks': 2, 'channels': 2,
            'pads': V('16 multi-colour backlit pads (8 per deck, 10 modes each) plus secondary pad-mode keys with 8 modes', 'pub', PAGE),
            'pad_modes': V(['Hot Cue / Pitch Play', 'Saved Loop / Autoloop', 'Roll / Stems Roll', 'Sampler / Scratch Bank', 'Stems / Stem FX'], 'pub', MAN),
            'jog': V('7-inch high-torque direct-drive motorised platters with 7.2" (18.2 cm) control vinyl on a slipmat; 33/45 RPM; torque switch on the rear', 'pub', MAN),
            'faders': V('2 Precision Feel channel faders (tension adjustable, contour and reverse), MAG FOUR crossfader (tension adjustable, contour and reverse), 100 mm pitch faders', 'pub', PAGE),
            'fx': V('internal (hardware) FX: Echo, Recycler, Scale Dn, Reverb, Matrix, Echo Out with OLED display; software FX via paddles; channel FX Filter, Filter Roll, Noise, Flanger', 'pub', MAN),
            'audio': {'converters': V('Cirrus Logic, 24-bit / 48 kHz; 32-bit float DSP', 'pub', PAGE),
                      'outputs': ['Main XLR (8 Vrms max)', 'Booth XLR (8 Vrms max)', 'Master RCA (4 Vrms max)', 'headphones 6.35 mm and 3.5 mm (50 mW into 50 ohm)'],
                      'inputs': ['2 mic XLR/TRS combo (gain off to +26 dB, 2-band EQ)', 'Aux RCA', 'Deck 1-2 RCA, phono/line switchable'],
                      'usb': V('two USB sound cards (USB A and USB B ports, both Type-B)', 'pub', DIFF)},
            'power': {'spec': V('IEC, 100-240 V, 50/60 Hz, 50 W', 'pub', PAGE), 'label': V('AC INPUT: 100-240V~ 50/60Hz 150W', 'photo', REARR)},
            'midi': V('class-compliant MIDI control of the software; no MIDI chart published', 'pub', MAN),
            'box_contents': V(['ONE MKII', 'IEC power cable', '2 black felt slipmats', '4 washers', 'USB-B to USB-C cable', 'DeoxIT fader lube 2 ml',
                               'Serato Pitch \'n Time voucher', 'sticker sheet', 'SoundSwitch card', 'setup card', 'quickstart guide', 'safety and warranty manual'], 'pub', MAN),
            'price': [V('$1,699.00 (Guitar Center, saved 2026-12-17)', '3p', 'raw/pages/retailer-guitarcenter.txt')],
            'firmware': V('release notes v1.2.0.2 dated 2025-12-16', 'pub', 'raw/manuals/one-mkii-firmware-release-notes-v1.2.0.2.pdf'),
        },
        'io': [],
        'top_panel': {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': prints, 'wells': wells,
                      'print_source': 'legends and panels are drawn by the engine from these records (labels, boxes, frames); brand_mark zones are left blank'},
        'left_panel': left_panel,
        'right_panel': right_panel,
        'front_panel': {'controls': front, 'prints': front_prints, 'src': M13},
        'rear_panel': {'controls': rear, 'prints': rear_prints, 'src': M14},
        'internals': {
            'known': ['Two direct-drive platter motors (parts list: MOTOR, DIRECT DRIVE MD998CYAH01 / MD998CYAH02).',
                      'Separate PCBs for decks, mixer, front and main board (parts list); 100 mm 10 kB slide pot for pitch (parts list).',
                      'Cooling fan behind the rear vent (manual rear item 11).',
                      'Removable fader plate held by 4 screws; channel faders have a magnetic tension set screw (maker support article and photos).',
                      'Two USB audio interfaces, one per USB port (maker differences article).'],
            'not_known': ['board layout and chip set beyond the Cirrus Logic converters', 'motor driver and torque control', 'fader and pot part numbers other than the pitch pot'],
            'note': 'No teardown or service manual; spare-parts list saved in raw/pages/internals-instrumentalparts-rane-one-mkii-and-one-parts.txt.',
        },
        'models_3d': {'exact': None, 'nearest': [], 'searched': ['Sketchfab API (rane one, rane one mkii, rane one mk2, rane controller)', 'Printables', 'CGTrader', 'TurboSquid', 'GrabCAD', 'Thingiverse'],
                      'technique_refs': 'see /mnt/project-files/gear-builder/refs3d/TECHNIQUES.md'},
        'reference_files': ref_files,
        'reference_links': ref_links,
        'gaps': [
            'No side-elevation drawing of the top parts: knob, key, fader cap and platter heights are estimates checked on renders (tag est/photo).',
            'No full-size (9504 px) maker right-end view; only the 1800 px Serato copy (serato-right-xl.jpg) and a 964 px retailer copy. It matches the left end, so the end plates are taken as identical.',
            'No MIDI implementation chart.',
            'No teardown or service manual: internals are function-level only.',
            'Platter strobe dot counts and the puck shape are estimates from renders.',
            'Positions of the feet are from photos (about 4 mm).',
            'Function of the small slot at 12 o\'clock of each platter and of the diagonal slot near STOP TIME is not given in the manual.',
        ],
    }
    # io list
    io = []
    for c in front + rear:
        if c['type'] in ('socket', 'terminal'):
            io.append({'panel': c['surface'], 'id': c['id'], 'type': c['style'].split()[0], 'role': c['name'], 'count': 1})
    d['io'] = io
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    json.dump(d, open(out, 'w'), indent=1, ensure_ascii=False)
    print('controls: top', len(controls), 'front', len(front), 'rear', len(rear), 'prints', len(prints), 'files', len(ref_files), 'links', len(ref_links))


if __name__ == '__main__':
    main()
