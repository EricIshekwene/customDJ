"""Build the RANE SYSTEM ONE dossier.json from values measured on the maker's to-scale vector drawings
(User Guide v5.4.0: page 11 top panel, page 17 front panel), the maker's straight-on rear and end renders and real photos.

usage: python3 -I tools/build_dossier.py <raw/sources.json> <out dossier.json>

Measuring (all with our own scripts in tools/: subpaths.py, circles.py, rects.py, clean_page.py, gridcrop.py, facegrid.py, sample_colors.py):
  top   p11: end-plate outer lines 514.497 pt apart = 736.6 mm (published width) -> 1.4316826 mm/pt, origin (40.92, 168.78) pt
             (x = 0 at the outer line of the left end plate, y = 0 at the rear edge of the top plate)
  front p17: face 503.4 pt = 736.6 mm -> 1.4633 mm/pt; x origin 46.14 pt (+0.25 mm to centre the mixer on 368.3); z = (180.66 - y_pt) * k
  rear       maker rear render 8690 x 1563 px (near-orthographic): body 147..8528 px = 736.6 mm -> 11.378 px/mm; z from the rear face
             bottom edge (26.08 mm, front drawing); u = x_rear_view
  ends       maker left/right renders 7114 x 2431 px; end plate 536..6605 px = y -0.95..376 mm
Checks: overall depth 402.96 mm (rear jacks to front cheeks) vs published 403.0; platter 218.02 mm vs the RANE ONE MKII drawing 218.0;
control disc 182.1 mm vs 7.2 in = 182.9; screen diagonal 178.8 mm vs published 7 in / 178 mm; mixer centre x = 368.3 = W / 2;
right deck = left deck + 459.80 mm on every key (+-0.1).
"""
import json, sys, datetime, os

MAN = 'raw/manuals/system-one-user-guide-v5.4.0.pdf'
M11 = MAN + '#page=11'
M17 = MAN + '#page=17'
M18 = MAN + '#page=18'
M71 = MAN + '#page=71'
M72 = MAN + '#page=72'
M7 = MAN + '#page=7'
TOPR = 'raw/photos-official/press-hires-9504_via-musicradar.jpg'
REARR = 'raw/photos-retailer/zzounds-Rane-System-One-Rear-HIRES_910861.jpg'
FRONTR = 'raw/photos-retailer/zzounds-Rane-System-One-Front_910857.jpg'
LEFTR = 'raw/photos-retailer/zzounds-Rane-System-One-Left-HIRES_910860.jpg'
RIGHTR = 'raw/photos-retailer/zzounds-Rane-System-One-Right-HIRES_910863.jpg'
ANGR = 'raw/photos-retailer/zzounds-Rane-System-One-Right-Angle-HIRES_910862.jpg'
DET1 = 'raw/photos-retailer/zzounds-Rane-System-One-Detail-01-HIRES_910855.jpg'
DET2 = 'raw/photos-retailer/zzounds-Rane-System-One-Detail-02-HIRES_910856.jpg'
UNDER = 'raw/photos-retailer/thomann-20795107_800.jpg'
LABEL = 'raw/photos-other/bonedo-14_Rane_System_ONE_HD.jpg'
PAGE = 'raw/pages/rane-com-system-one-product-page.txt'
PRESS = 'raw/pages/inmusic-press-release-system-one.txt'
THOM = 'raw/pages/retailer-thomann.txt'
BONEDO = 'raw/pages/review-bonedo.txt'
REVERB = 'raw/pages/retailer-reverb.txt'
DDJT = 'raw/pages/review-ddjt.txt'

W, D = 736.6, 375.5   # top face (end plate to end plate; rear edge of the top plate to the front edge of the deck plates)
DX = 459.80           # right deck = left deck moved right, not mirrored
FOOT = 25.0           # underside of the chassis above the desk (front drawing 24.93 / 26.08)
TOPZ = 93.3           # top face above the desk (front drawing 93.33)

WT = '#e8e9eb'        # white legends on the dark top
DK = '#1b1c1f'        # dark text in the light-grey legend boxes
BOXG = '#c3c5c9'      # light-grey boxed legends (render)
BLUE = '#7f9be6'      # blue stem / vocal boxes and the STEMS frame (render)
KEYW = '#eceef2'      # white-lit keys
KEYP = '#7f77dc'      # blue-violet keys (slip, keylock, key adjust, stems, FX)
KEYO = '#e6ad76'      # orange keys (loop, mixer cue)
PANEL = '#3a3a3f'     # lighter grey panels behind the loop / pitch bend / stems keys


def V(v, c, src=None, note=None):
    d = {'v': v, 'c': c, 'src': src}
    if note:
        d['note'] = note
    return d


def conf(pos='drw', size='drw', h='est', tp=0.3, ts=0.3, th=2.0):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}


controls, prints, wells = [], [], []


def add(**c):
    c.setdefault('surface', 'top'); c.setdefault('conf', conf()); c.setdefault('src', M11)
    c = {k: v for k, v in c.items() if v is not None}
    controls.append(c); return c


def pr(**p):
    p = {k: v for k, v in p.items() if v is not None}
    prints.append(p); return p


def txt(pid, x, y, text, size=2.0, w=None, color=WT, **kw):
    """printed legend centred on x, y (mm)"""
    lines = text if isinstance(text, list) else [text]
    w = w or max(6.0, max(len(t) for t in lines) * size * 0.62 + 1.0)
    h = size * 1.35 * len(lines)
    return pr(id=pid, kind='printed_text', rect=[round(x - w / 2, 2), round(y - h / 2, 2), round(x + w / 2, 2), round(y + h / 2, 2)],
              text=text, color=color, text_size=size, **kw)


def box(pid, x, y, w, h, text, color=BOXG, text_color=DK, r=0.4, **kw):
    return pr(id=pid, kind='printed_box', rect=[round(x - w / 2, 2), round(y - h / 2, 2), round(x + w / 2, 2), round(y + h / 2, 2)],
              color=color, r=r, text=text, text_color=text_color, **kw)


def key(cid, section, name, ref, x, y, w=12.2, d=7.2, light=KEYW, label=None, fn=None, shift=None, style='lit_full', h=2.4,
        face=None, label_gap=2.7, **kw):
    return add(id=cid, section=section, type='button', name=name, manual_ref=ref, x=round(x, 2), y=round(y, 2), w=w, d=d, h=h,
               hole={'w': round(w + 0.5, 2), 'd': round(d + 0.5, 2)}, corner_r=1.4, shape='rounded_rect', style=style, light=light,
               label=label, label_color=WT if label else None, label_gap_mm=label_gap if label else None, function=fn, shift_fn=shift,
               face=face, conf=conf(h='est', th=1.0), **kw)


def scale_print(r, dots=9, from_deg=150, to_deg=390, color=WT, skip=None, dot_dia=0.9):
    """dot scale round a knob, drawn by model/extra.js (the engine's own dot scale always sweeps 270 deg)"""
    return {'dots': dots, 'r': r, 'from_deg': from_deg, 'to_deg': to_deg, 'color': color, 'skip_deg': skip or [], 'dot_dia': dot_dia,
            'note': 'angles clockwise from +x on the top view, 0 = 3 o\'clock (drw)'}


# =====================================================================================================
# decks (left values; right = left + 459.80 mm)
# =====================================================================================================
PADC = ['#f39a76', '#ecc27f', '#aaa3f2', '#f2ea9a', '#a6ec7f', '#e2a6e6', '#9fe3f4', '#c2a2ee']   # lit pads in the maker top render (sampled, saturated a little)
MODES = [(72.87, 'HOT CUE', '36', 'Hot Cue (double-press: Saved Loop)'), (105.67, 'ROLL', '37', 'Roll (double-press: Stems Roll)'),
         (138.47, 'SAMPLER', '38', 'Sampler (double-press: Scratch Bank)'), (171.22, 'STEMS', '39', 'Stems (double-press: Stem FX)')]

for side, dx, n in (('deck_left', 0.0, 1), ('deck_right', DX, 2)):
    X = lambda x: round(x + dx, 2)
    s = side
    # --- top row: beat jump, beat jump length, slip, censor
    key(f'{s}.beat_jump_back', s, 'Beat Jump back', '25', X(29.57), 19.95, w=12.2, d=12.2, face={'w': 10.2, 'd': 10.4},
        fn='jump back by the beat-jump length')
    key(f'{s}.beat_jump_fwd', s, 'Beat Jump forward', '25', X(53.72), 19.95, w=12.2, d=12.2, face={'w': 10.2, 'd': 10.4},
        fn='jump forward by the beat-jump length')
    txt(f'{s}.beat_jump_legend', X(41.65), 10.5, '◀     BEAT JUMP     ▶', size=2.0, w=34.0)
    add(id=f'{s}.beat_jump_length', section=s, type='encoder', name='Beat Jump Length / Search (push encoder)', manual_ref='26', x=X(78.69), y=19.80,
        dia=10.6, skirt_dia=12.11, h=13.5, shape='round', style='encoder', function='turn: beat-jump length; push: default length',
        shift_fn='turn: search through the track', conf=conf(h='est', th=3.0))
    txt(f'{s}.bjl_title', X(78.69), 7.6, ['BEAT JUMP', 'LENGTH'], size=2.0, w=18.0)
    txt(f'{s}.bjl_default', X(78.69), 29.9, '▪ DEFAULT', size=2.0, w=16.0)
    box(f'{s}.bjl_search', X(78.69), 32.2, 22.6, 2.9, '◀◀  SEARCH  ▶▶')
    key(f'{s}.slip', s, 'Slip / Motor', '23', X(169.87), 19.95, w=12.2, d=12.2, face={'w': 10.2, 'd': 10.4}, light=KEYP, label='SLIP',
        fn='slip mode on/off', shift='motor on/off')
    box(f'{s}.slip_motor', X(169.87), 29.72, 10.9, 3.26, 'MOTOR')
    key(f'{s}.censor', s, 'Censor / Silent Cue / Reverse', '24', X(194.07), 19.95, w=12.2, d=12.2, face={'w': 10.2, 'd': 10.4}, light='#d9775d',
        fn='hold: censor; double-press: silent cue', shift='reverse playback')
    txt(f'{s}.censor_legend', X(194.07), 8.6, ['CENSOR /', 'SILENT CUE'], size=2.0, w=18.0)
    box(f'{s}.censor_reverse', X(194.07), 29.72, 12.46, 3.26, 'REVERSE')
    # --- booth / main level (left: booth, right: main)
    lvl = 'BOOTH' if n == 1 else 'MAIN'
    pr(id=f'{s}.{lvl.lower()}_frame', kind='printed_frame', rect=[X(235.8), 3.7, X(262.78), 34.62], r=2.4, color=WT, line_mm=0.7,
       note='thick white rounded frame round the output level knob')
    add(id=f'{s}.{lvl.lower()}_level', section=s, type='knob', name=f'{lvl.title()} output level', manual_ref='18' if n == 1 else '19',
        x=X(249.20), y=17.91, dia=14.86, skirt_dia=15.2, h=17.2, shape='round', style='knob_pointer', label='-15dB', label_gap_mm=2.2,
        sublabel=lvl, sublabel_gap_mm=5.0, scale_print=scale_print(10.2, dots=9, from_deg=135, to_deg=405),
        function=f'{lvl.lower()} output level', conf=conf(h='drw', th=1.5))
    txt(f'{s}.{lvl.lower()}_min', X(239.5), 26.2, '–∞', size=2.0)
    txt(f'{s}.{lvl.lower()}_max', X(259.4), 26.2, '0dB', size=1.8)
    # --- stop time
    add(id=f'{s}.stop_time', section=s, type='knob', name='Stop Time', manual_ref='22', x=X(24.70), y=53.56, dia=14.17, skirt_dia=15.12, h=13.5,
        shape='round', style='knob_pointer', sublabel='STOP TIME', sublabel_gap_mm=4.6, side_labels=['–', '+'],
        scale_print=scale_print(10.0, dots=7, from_deg=150, to_deg=390, skip=[270]),
        function='rate at which the platter starts and stops', conf=conf(h='drw', th=1.5))
    pr(id=f'{s}.stop_time_tick', kind='printed_line', rect=[X(24.45), 42.6, X(24.95), 45.6], color=WT)
    # --- playlist (left) / global (right)
    if n == 1:
        pr(id=f'{s}.playlist_frame', kind='printed_frame', rect=[X(235.8), 46.64, X(262.78), 100.76], r=2.2, color=WT, line_mm=0.7)
        box(f'{s}.playlist_header', X(249.29), 48.6, 26.97, 3.9, 'PLAYLIST', color=WT, text_color=DK, r=1.2)
        for i, (y, lab) in enumerate(((62.85, 'A'), (77.30, 'B'), (91.75, 'C'))):
            key(f'{s}.playlist_{lab.lower()}', s, f'Playlist bank {lab} / Remove', '7', X(249.32), y, w=12.1, d=7.2, face={'w': 10.2, 'd': 5.3},
                label=lab, fn=f'recall saved playlist / crate {lab}; hold: save the current one', shift='remove the saved playlist')
        txt(f'{s}.playlist_save', X(249.3), 101.2, '– SAVE', size=2.0, w=14.0)
        box(f'{s}.playlist_remove', X(249.3), 104.6, 13.0, 3.0, 'REMOVE')
    else:
        pr(id=f'{s}.global_frame', kind='printed_frame', rect=[X(235.8), 46.64, X(262.78), 100.76], r=2.2, color=WT, line_mm=0.7)
        box(f'{s}.global_header', X(249.29), 48.6, 26.97, 3.9, 'GLOBAL', color=WT, text_color=DK, r=1.2)
        for i, (y, lab, nm, ref) in enumerate(((62.85, 'MIXER / EQ', 'Mixer/EQ view', '8'), (77.30, 'RECORD', 'Record', '9'),
                                               (91.75, 'QUANTIZE', 'Quantize', '10'))):
            key(f'{s}.global_{["mixer_eq", "record", "quantize"][i]}', s, nm, ref, X(249.32), y, w=12.1, d=7.2, face={'w': 10.2, 'd': 5.3},
                label=lab, fn=nm.lower())
    key(f'{s}.keylock', s, 'Key Lock / 33-45 RPM', '30', X(249.32), 123.95, w=12.1, d=7.2, face={'w': 10.2, 'd': 5.3}, light=KEYP,
        label='KEYLOCK', fn='key lock on/off', shift='platter speed 33 / 45 RPM')
    box(f'{s}.keylock_rpm', X(249.32), 131.5, 12.8, 2.9, '33/45 RPM')
    # --- platter
    add(id=f'{s}.platter', section=s, type='jog_wheel', name='Motorised 7.2-inch aluminium platter with control vinyl', manual_ref='21',
        x=X(125.37), y=151.06, dia=218.0, top_dia=182.1, vinyl_dia=182.1, h=16.9, shape='round', style='platter',
        platter_color='#141416', slipmat_color='#121214', label_color='#0d0e0f', strobe_dots=True,
        platter={'outer_dia': 218.0, 'lip': {'r0': 105.9, 'r1': 109.0, 'h': 3.0, 'color': '#bfc3c7', 'finish': 'chrome'},
                 'strobe_band': {'r_bottom': 105.9, 'r_top': 93.9, 'h0': 3.0, 'h1': 12.5, 'color': '#141416',
                                 'rows': [{'r': 104.6, 'dot_dia': 1.6, 'count': 90, 'phase': 0.0}, {'r': 101.3, 'dot_dia': 2.7, 'count': 90, 'phase': 0.0},
                                          {'r': 98.3, 'dot_dia': 1.5, 'count': 90, 'phase': 0.5}, {'r': 95.4, 'dot_dia': 1.8, 'count': 90, 'phase': 0.0}],
                                 'dot_color': '#d6d9dc',
                                 'note': 'conical band with four rows of through-holes (drw: band 187.8 to 211.8 mm dia; rows as on the RANE ONE MKII drawing); 90 per row est.; top of band 12.5 mm above the top face (front drawing)'},
                 'slipmat': {'dia': 183.1, 'h': 1.6, 'color': '#121214'},
                 'control_disc': {'dia': 182.1, 'thickness': 2.8, 'groove_r0': 47.0, 'groove_r1': 89.1, 'color': '#1a1b1e',
                                  'cue_stripe': {'r0': 56.0, 'r1': 89.6, 'w': 2.4, 'angle_deg': -1.5, 'color': '#f0f0f0'},
                                  'logo': 'brand marks (maker and partner) on the disc: not drawn'},
                 'puck': {'dia': 38.14, 'top_dia': 34.19, 'h': 8.3, 'color': '#141416', 'button': {'w': 0.1, 'd': 0.1, 'angle_deg': 90}},
                 'spindle': {'dia': 7.3, 'top_above_panel': 35.6, 'color': 'chrome'}},
        function='motorised platter; the control vinyl rides on a slipmat and scratches like a turntable',
        shift_fn='Keylock + Shift: 33 or 45 RPM',
        notes='Engine platter replaced in model/extra.js by a detailed one (chrome lip, conical dotted band, slipmat, grooved disc with cue stripe, puck, spindle). Heights from the front drawing: band 12.5, disc 16.9, puck 25.2, spindle 35.6 mm above the top face.',
        conf=conf(pos='drw', size='drw', h='drw', th=1.0))
    pr(id=f'{s}.platter_recess', kind='recess_ring', centre=[X(125.37), 151.06], r0=108.9, r1=109.6, color='#0b0b0c')
    pr(id=f'{s}.marker_12', kind='recess', rect=[X(123.96), 29.81, X(126.96), 38.31], r=1.5, color='#0f1012',
       note='vertical slot at 12 o\'clock of the platter (function not given in the manual)')
    pr(id=f'{s}.marker_diag', kind='recess', rect=[X(212.6), 73.3, X(217.6), 78.3], r=2.5, color='#0f1012',
       note='diagonal stadium slot 7.56 x 6.96 mm bbox at 45 deg (drw); drawn rotated by extra.js')
    # --- pitch fader
    add(id=f'{s}.pitch', section=s, type='pitch_fader', name='Pitch fader (100 mm)', manual_ref='31', x=X(249.22), y=199.6,
        slot={'x': X(249.22), 'y0': 145.26, 'y1': 254.01, 'w': 3.5}, travel_mm=100,
        cap={'w': 17.0, 'd': 10.0, 'h': 13.0, 'color': '#b9bcc0', 'shape': 'fin', 'finish': 'chrome fin cap (render)', 'line_color': '#2a2b2e'},
        scale={'x0': X(238.8), 'x1': X(259.7), 'y0': 149.72, 'y1': 249.50, 'ticks': 23, 'major_every': 11, 'labels': []},
        h=13.0, shape='slot', style='pitch_100', orientation='vertical', centre_detent=False,
        function='tempo; minus toward the rear, plus toward the DJ', notes='printed scale 149.72 to 249.50 mm = 99.8 mm (drw)',
        conf=conf(h='est', th=3.0))
    txt(f'{s}.pitch_minus', X(265.0), 149.7, '△ –', size=2.0, w=7.0)
    txt(f'{s}.pitch_plus', X(265.0), 249.5, '▽ +', size=2.0, w=7.0)
    txt(f'{s}.pitch_zero', X(232.4), 199.6, '0', size=2.0, w=3.0)
    pr(id=f'{s}.pitch_zero_led', kind='printed_box', rect=[X(235.3), 198.9, X(239.0), 200.3], color='#2c2d31', r=0.3,
       note='centre (0 %) indicator window')
    # --- lower deck: shift, sync, cue, start/stop
    key(f'{s}.shift', s, 'Shift', '20', X(29.57), 247.15, w=12.2, d=12.2, face={'w': 10.2, 'd': 10.4}, fn='hold for secondary functions')
    box(f'{s}.shift_box', X(29.57), 237.2, 12.4, 3.0, 'SHIFT')
    key(f'{s}.sync', s, 'Sync / Sync Off', '27', X(29.6), 279.3, w=31.9, d=11.3, h=2.6, style='framed', light='#7b70e0', cap_text='SYNC',
        cap_color='#232327', face={'w': 30.6, 'd': 9.7}, bezel={'w': 34.9, 'd': 13.9}, fn='match tempo to the other deck', shift='sync off')
    box(f'{s}.sync_off', X(29.6), 289.0, 31.4, 2.9, 'OFF')
    key(f'{s}.cue', s, 'Cue / Previous', '28', X(29.6), 303.4, w=31.9, d=11.3, h=2.6, style='framed', light='#e4e5ea', cap_text='CUE',
        cap_color='#232327', face={'w': 30.6, 'd': 9.7}, bezel={'w': 34.9, 'd': 13.9}, fn='cue point: set / jump / preview',
        shift='previous track / start of track')
    box(f'{s}.cue_prev', X(29.6), 313.15, 31.4, 2.9, '|◀◀')
    key(f'{s}.start_stop', s, 'Start/Stop', '29', X(29.6), 340.75, w=31.9, d=32.0, h=2.8, style='framed', light='#8fe05f',
        cap_text='START•STOP', cap_color='#232327', face={'w': 30.6, 'd': 30.6}, bezel={'w': 34.9, 'd': 34.9},
        fn='start and stop the platter and track')
    # --- pad modes, OLEDs, pads
    for xx, lab, ref, nm in MODES:
        key(f'{s}.padmode_{lab.lower().replace(" ", "_")}', s, f'Pad mode: {nm}', ref, X(xx), 279.35, w=25.8, d=8.0, h=2.4,
            label=None if lab == 'STEMS' else lab, fn=f'pad mode {nm}')
    box(f'{s}.padmode_stems_header', X(171.22), 270.2, 25.8, 3.3, 'STEMS', color=BLUE, text_color=WT, r=0.6)
    add(id=f'{s}.pad_displays', section=s, type='display', name='Performance pad displays (4 OLEDs, 128 x 32)', manual_ref='35',
        x=X(121.98), y=297.69, w=133.3, d=16.2, style='oled', h=0.4, accent='#e8eef5', bezel_mm=0.8,
        oleds=[{'x': X(xx), 'y': 297.65, 'w': 23.5, 'd': 7.2} for xx in (72.97, 105.66, 138.39, 171.12)],
        function='names of hot cues, samples, stems and roll sizes for the pads below', conf=conf(h='est', th=0.5))
    pr(id=f'{s}.pad_display_frame', kind='printed_frame', rect=[X(55.33), 289.59, X(188.63), 305.79], r=1.6, color='#8a8b90', line_mm=0.35)
    for r, y in enumerate((321.70, 347.65)):
        for ci, xx in enumerate((72.87, 105.67, 138.47, 171.22)):
            k = r * 4 + ci
            add(id=f'{s}.pad{k+1}', section=s, type='performance_pad', name=f'Performance pad {k+1}', manual_ref='34', x=X(xx), y=y, w=25.8, d=19.1, h=2.8,
                hole={'w': 26.6, 'd': 19.9}, corner_r=1.6, shape='rounded_rect', style='pad_rgb', light='RGB', photo_color=PADC[k],
                function=f'pad {k+1}; function set by the pad mode', conf=conf(h='est', th=1.0))
    # --- parameter, pitch bend, key adjust
    key(f'{s}.param_left', s, 'Parameter ◀', '40', X(199.72), 279.3, fn='pad-mode parameter left')
    key(f'{s}.param_right', s, 'Parameter ▶', '40', X(218.27), 279.3, fn='pad-mode parameter right')
    txt(f'{s}.parameter_legend', X(209.0), 272.2, '◀  PARAMETER  ▶', size=2.0, w=30.0)
    pr(id=f'{s}.bend_panel', kind='printed_fill', rect=[X(230.77), 268.65, X(267.77), 290.55], r=2.0, color=PANEL)
    pr(id=f'{s}.bend_frame', kind='printed_frame', rect=[X(230.77), 268.65, X(267.77), 290.55], r=2.0, color='#8a8b90', line_mm=0.3)
    key(f'{s}.bend_minus', s, 'Pitch Bend − / Range −', '32', X(240.0), 279.25, fn='hold: slow down temporarily', shift='pitch range down')
    key(f'{s}.bend_plus', s, 'Pitch Bend + / Range +', '32', X(258.57), 279.25, fn='hold: speed up temporarily', shift='pitch range up')
    txt(f'{s}.bend_legend', X(249.27), 272.2, '–  PITCH BEND  +', size=2.0, w=33.0)
    box(f'{s}.range_minus', X(240.0), 287.4, 11.6, 2.9, 'RANGE–')
    box(f'{s}.range_plus', X(258.57), 287.4, 11.6, 2.9, 'RANGE+')
    key(f'{s}.key_down', s, 'Key Adjust ◀ / Key Sync', '33', X(240.0), 302.85, light=KEYP, fn='key down', shift='key sync')
    key(f'{s}.key_up', s, 'Key Adjust ▶ / Reset', '33', X(258.57), 302.85, light=KEYP, fn='key up', shift='reset key')
    txt(f'{s}.key_legend', X(249.27), 295.9, '◀  KEY ADJUST  ▶', size=2.0, w=33.0)
    box(f'{s}.key_sync', X(240.0), 310.9, 12.2, 2.9, 'KEY SYNC')
    box(f'{s}.key_reset', X(258.57), 310.9, 12.2, 2.9, 'RESET')
    # --- loop block
    pr(id=f'{s}.loop_panel', kind='printed_fill', rect=[X(190.47), 313.15, X(227.47), 358.95], r=2.0, color=PANEL)
    pr(id=f'{s}.loop_frame', kind='printed_frame', rect=[X(190.47), 313.15, X(227.47), 358.95], r=2.0, color='#8a8b90', line_mm=0.3)
    key(f'{s}.loop_on', s, 'Loop On/Off / Reloop', '41', X(209.0), 325.03, w=31.8, d=9.3, light=KEYO, label='LOOP ON/OFF', label_gap=2.6,
        face={'w': 29.7, 'd': 7.4}, fn='auto loop on/off', shift='reloop')
    box(f'{s}.reloop', X(209.0), 332.9, 29.6, 2.9, 'RELOOP')
    key(f'{s}.loop_in', s, 'x1/2 / Loop In', '42', X(199.72), 347.72, light=KEYO, label='x1/2', fn='halve the loop', shift='loop in point')
    key(f'{s}.loop_out', s, 'x2 / Loop Out', '43', X(218.27), 347.72, light=KEYO, label='x2', fn='double the loop', shift='loop out point')
    box(f'{s}.loop_in_box', X(199.72), 355.0, 12.4, 2.9, 'LOOP IN')
    box(f'{s}.loop_out_box', X(218.27), 355.0, 12.4, 2.9, 'LOOP OUT')
    # --- stems block
    pr(id=f'{s}.stems_panel', kind='printed_fill', rect=[X(230.8), 314.4, X(267.8), 359.6], r=2.2, color=PANEL)
    pr(id=f'{s}.stems_frame', kind='printed_frame', rect=[X(230.8), 314.4, X(267.8), 359.6], r=2.2, color=BLUE, line_mm=0.8,
       note='blue frame and header in the maker render (black in the manual drawing)')
    box(f'{s}.stems_header', X(249.3), 316.5, 37.0, 4.2, 'STEMS', color=BLUE, text_color=WT, r=1.6)
    key(f'{s}.acapella', s, 'Acapella / Stem FX', '44', X(249.27), 325.05, w=31.8, d=9.3, light=KEYP, cap_text='ACAPELLA',
        face={'w': 29.6, 'd': 7.4}, fn='instant acapella (stems)', shift='Stem FX')
    key(f'{s}.instrumental', s, 'Instrumental / Stem FX', '45', X(249.27), 347.75, w=31.8, d=9.3, light=KEYP, cap_text='INSTRUMENTAL',
        face={'w': 29.6, 'd': 7.4}, fn='instant instrumental (stems)', shift='Stem FX')
    box(f'{s}.acapella_stemfx', X(249.3), 333.2, 31.4, 3.0, 'STEM FX', color=BLUE, text_color=WT, r=0.3)
    box(f'{s}.instrumental_stemfx', X(249.3), 355.9, 31.4, 3.0, 'STEM FX', color=BLUE, text_color=WT, r=0.3)

# deck screws (large dark heads, drawn by extra.js) and brand marks (never drawn)
pr(id='deck.screws', kind='printed_box', rect=[8.0, 365.6, 14.5, 372.2], r=3.2, color='#2a2b2e',
   screw_positions=[[11.25, 368.9], [725.35, 368.9]], screw_dia=6.7, note='one screw head at the front outer corner of each deck plate (drw); extra.js draws both')
pr(id='deck_left.maker_logo', kind='brand_mark', rect=[104.0, 3.5, 147.5, 23.0], note='maker logo, top of the left deck; leave blank')
pr(id='deck_right.partner_logo', kind='brand_mark', rect=[563.8, 3.5, 607.3, 23.0], note='software partner logo, top of the right deck; leave blank')
pr(id='centre.os_logo', kind='brand_mark', rect=[338.0, 3.0, 399.0, 12.5], note='operating-system logo above the screen; leave blank')

# =====================================================================================================
# centre column: browse keys, screen, channel strips, FX
# =====================================================================================================
m = 'mixer'
pr(id='centre.column_fill', kind='printed_fill', rect=[274.625, 0.0, 461.975, 251.26], r=0.0, color='#1e1e21',
   note='centre column plate, a little darker than the deck plates (render)')
for n, xc, sx in ((1, 293.82, -1), (2, 442.80, 1)):
    xe = 293.78 if n == 1 else 442.82
    add(id=f'{m}.scroll_load_{n}', section=m, type='encoder', name=f'Scroll / Load {n} (push encoder)', manual_ref='5', x=xe, y=20.32,
        dia=12.2, skirt_dia=17.87, h=17.0, shape='round', style='encoder large', label='SCROLL / LOAD', label_gap_mm=3.6,
        function=f'turn: scroll lists; push: load the track to deck {n}', shift_fn='push: eject; double-press: instant double; hold: grid edit',
        conf=conf(h='est', th=3.0))
    txt(f'{m}.scroll_legend_{n}', xe, 32.1, '– GRID EDIT / ▪▪ DOUBLE', size=1.9, w=33.0)
    xb, xs = (284.57, 303.17) if n == 1 else (433.5, 452.1)
    key(f'{m}.back_{n}', m, f'Back / +Prep ({n})', '6', xb, 43.05, fn='previous screen', shift='add the track to Prepare')
    txt(f'{m}.back_text_{n}', xb, 49.6, 'BACK', size=2.0, w=10.0)
    box(f'{m}.prep_box_{n}', xb, 53.1, 10.8, 2.8, '+PREP')
    key(f'{m}.stem_level_{n}', m, f'Stem Level mode ({n})', '46', xs, 43.05, light=KEYP, fn='the EQ knobs set the stem levels (vocal, melody, drums)')
    box(f'{m}.stem_level_box_{n}', xs, 51.0, 13.2, 8.1, 'STEM LEVEL', color=BLUE, text_color=WT, r=0.6, text_size=1.7)
    add(id=f'{m}.level_{n}', section=m, type='knob', name=f'Channel {n} level (gain)', manual_ref='11', x=xc, y=67.39, dia=14.86, skirt_dia=17.52,
        h=17.2, shape='round', style='knob_pointer cap grey', cap_color='#8f9099', body_color='#1d1e21', label='0dB', label_gap_mm=1.8,
        sublabel='LEVEL', sublabel_gap_mm=3.4, function='channel gain', conf=conf(h='drw', th=1.5))
    txt(f'{m}.level_min_{n}', xc - 7.6, 76.2, '–∞', size=1.9)
    txt(f'{m}.level_max_{n}', xc + 9.3, 76.2, '+15dB', size=1.7, w=8.0)
    for b, (y, lab, stem, ref) in enumerate(((93.16, 'HIGH', 'VOCAL', '12'), (118.93, 'MID', 'MELODY', '12'), (144.70, 'LOW', 'DRUMS', '12'))):
        add(id=f'{m}.eq_{lab.lower()}_{n}', section=m, type='knob', name=f'Channel {n} EQ {lab.lower()} / {stem.lower()} stem level', manual_ref=ref,
            x=xc, y=y, dia=14.86, skirt_dia=17.52, h=17.2, shape='round', style='knob_pointer cap white', cap_color='#f4f4f5',
            function=f'EQ {lab.lower()} (kill to +10 dB)', shift_fn=f'Stem Level mode: {stem.lower()} stem level', conf=conf(h='drw', th=1.5))
        pr(id=f'{m}.eq_{lab.lower()}_{n}_tick', kind='printed_line', rect=[xc - 0.25, y - 12.6, xc + 0.25, y - 10.0], color=WT)
        txt(f'{m}.eq_{lab.lower()}_{n}_min', xc - 7.6, y + 8.8, '–∞', size=1.9)
        txt(f'{m}.eq_{lab.lower()}_{n}_max', xc + 9.3, y + 8.8, '+10dB', size=1.7, w=8.0)
        txt(f'{m}.eq_{lab.lower()}_{n}_band', xc - 7.4, y + 12.6, lab, size=2.1, w=8.0)
        box(f'{m}.eq_{lab.lower()}_{n}_stem', xc + 5.5, y + 12.6, 12.6, 3.2, stem, color=BLUE, text_color=WT, r=0.6)
    ys = 177.13 if n == 1 else 177.17
    add(id=f'{m}.sweep_fx_{n}', section=m, type='knob', name=f'Sweep FX {n}', manual_ref='47', x=xc, y=ys, dia=14.78, skirt_dia=15.72, ring_dia=17.7,
        h=17.2, shape='round', style='knob_pointer fx_led_ring', light='#5f86ee', sublabel='SWEEP FX', sublabel_gap_mm=4.4,
        function='amount of the selected sweep effect; centre off', notes='lit blue ring at the base and a thick printed arc round it',
        conf=conf(h='est', th=3.0))
    pr(id=f'{m}.sweep_fx_{n}_arc_l', kind='printed_arc', centre=[xc, ys], r=11.6, from_deg=100, to_deg=262, color=WT, line_mm=1.0)
    pr(id=f'{m}.sweep_fx_{n}_arc_r', kind='printed_arc', centre=[xc, ys], r=11.6, from_deg=278, to_deg=440, color=WT, line_mm=1.0)
    key(f'{m}.sweep_fx_on_{n}', m, f'Sweep FX on/off / FX select ({n})', '48', 293.87 if n == 1 else 442.82, 197.9, light=KEYP,
        fn='sweep effect on/off', shift='choose the sweep effect')
    txt(f'{m}.fx_select_text_{n}', 293.87 if n == 1 else 442.82, 204.6, '– FX SELECT', size=2.0, w=18.0)
    # FX toggle (paddle) in a recessed well with a bevelled surround
    px = 293.82 if n == 1 else 442.87
    pr(id=f'{m}.fx_toggle_{n}_surround', kind='printed_fill', rect=[round(px - 14.5, 2), 211.3, round(px + 14.5, 2), 248.5], r=1.6, color='#141416',
       note='bevelled black surround of the FX toggle well (drw outline, render colour)')
    wells.append({'id': f'{m}.fx_toggle_{n}_well', 'rect': [round(px - 11.8, 2), 213.5, round(px + 11.7, 2), 246.0], 'r': 1.0})
    add(id=f'{m}.fx_toggle_{n}', section=m, type='paddle_lever', name=f'FX toggle {n} (latch away / momentary toward)', manual_ref='49', x=px, y=230.15,
        w=19.3, d=10.0, h=13.0, cap={'color': '#b8bbc0'}, light='#8d93f2', positions=3,
        function='push away: latch the selected main FX on; pull toward you: momentary; centre: off',
        notes='black block paddle with an aluminium top and a lit blue top edge in a sunken well (render); slot 19.3 x 5.2 mm (drw)', conf=conf(h='est', th=3.0))
    key(f'{m}.cue_{n}', m, f'Channel {n} cue', '13', 352.22 if n == 1 else 384.47, 262.95, light=KEYO, label='CUE', fn='send the channel to the headphones')

# main screen
add(id=f'{m}.touchscreen', section=m, type='display', name='7-inch portrait touchscreen', manual_ref='1', x=368.37, y=116.2, w=110.0, d=175.1,
    screen={'x': 368.35, 'y': 116.2, 'w': 95.1, 'd': 151.4}, style='lcd', accent='#3fb4ff', h=0.8, bezel_mm=7.5,
    function='Engine DJ OS: library, waveforms, FX, settings (touch)', notes='flush in the centre column under black glass; published 7 in / 178 mm diagonal; drawing 178.8 mm',
    conf=conf(pos='drw', size='drw', h='est', th=1.0))
# browse keys
for i, (x, lab, nm, ref) in enumerate(((330.05, 'SOURCE / ▲', 'Source / Eject', '2'), (368.35, 'BROWSE', 'Browse', '3'), (406.6, 'MENU', 'Menu', '4'))):
    key(f'{m}.{nm.split(" ")[0].lower()}', m, nm, ref, x, 16.88, w=31.8, d=9.4, cap_text=lab, face={'w': 29.6, 'd': 7.5}, h=2.4,
        fn={'Source / Eject': 'choose the music source; shift: eject media', 'Browse': 'library view', 'Menu': 'settings and menu'}[nm])
pr(id=f'{m}.wifi_icon_1', kind='printed_arc', centre=[307.3, 11.4], r=1.0, from_deg=225, to_deg=315, color=WT, line_mm=0.4, note='Wi-Fi icon')
pr(id=f'{m}.wifi_icon_2', kind='printed_arc', centre=[307.3, 11.4], r=2.0, from_deg=225, to_deg=315, color=WT, line_mm=0.4)
pr(id=f'{m}.wifi_icon_3', kind='printed_arc', centre=[307.3, 11.4], r=3.0, from_deg=225, to_deg=315, color=WT, line_mm=0.4)
pr(id=f'{m}.bt_icon', kind='printed_icon', rect=[427.8, 8.0, 430.8, 11.3], icon='bluetooth', color=WT, note='Bluetooth icon (no engine icon; left blank)')
# FX select row
pr(id=f'{m}.fx_light_bar', kind='printed_fill', rect=[316.4, 214.5, 420.2, 218.2], r=0.4, color='#d9dadf',
   note='light strip behind the FX select keys (white between the keys in the render, grey in the drawing)')
for i, (x, lab) in enumerate(((323.35, 'ECHO'), (341.37, 'REVERB'), (359.32, 'RECYCLE'), (377.37, 'PITCH DN'), (395.32, 'RISE'), (413.3, 'ECHO OUT'))):
    key(f'{m}.fx_select_{i+1}', m, f'Main FX select {i+1} ({lab.title()})', '50', x, 216.35, light=KEYP, label=lab, label_gap=2.4,
        fn=f'select main effect {i+1} for the FX toggles')
for i, x in enumerate((323.35, 341.37, 359.32, 377.37, 395.32, 413.3)):
    pr(id=f'{m}.fx_bracket_tick_{i+1}', kind='printed_line', rect=[x - 0.15, 220.6, x + 0.15, 223.6], color=WT)
pr(id=f'{m}.fx_bracket_l_base', kind='printed_line', rect=[323.35, 223.3, 359.32, 223.6], color=WT)
pr(id=f'{m}.fx_bracket_r_base', kind='printed_line', rect=[377.37, 223.3, 413.3, 223.6], color=WT)
txt(f'{m}.fx_select_legend', 368.3, 224.1, '– FX SELECT', size=2.0, w=16.0)
add(id=f'{m}.fx_parameter', section=m, type='encoder', name='FX Parameter (push encoder)', manual_ref='51', x=332.35, y=238.72, dia=10.6, skirt_dia=12.11,
    h=17.6, shape='round', style='encoder', label='PARAMETER', label_gap_mm=2.6, function='turn: FX parameter; push: next parameter',
    conf=conf(h='drw', th=2.0))
add(id=f'{m}.fx_depth', section=m, type='knob', name='FX Depth', manual_ref='52', x=368.26, y=237.90, dia=14.86, skirt_dia=17.44, ring_dia=18.4,
    h=17.9, shape='round', style='knob_pointer cap fx_led_ring', cap_color='#6f80e6', light='#5f86ee', sublabel='DEPTH', sublabel_gap_mm=4.2,
    side_labels=['0', '10'], scale_print=scale_print(11.0, dots=9, from_deg=135, to_deg=405), function='wet/dry of the main FX',
    conf=conf(h='drw', th=1.5))
add(id=f'{m}.fx_beats', section=m, type='joystick', name='FX Beats (joystick)', manual_ref='53', x=404.25, y=238.72, dia=6.0, bezel_dia=10.57,
    top_dia=5.0, h=15.0, label='BEATS', label_gap_mm=2.6, function='left/right: beat division of the main FX', conf=conf(h='est', th=3.0))

# mixer (fader) plate
pr(id='mixer.plate_fill', kind='printed_fill', rect=[274.8, 252.2, 461.7, 375.5], r=0.0, color='#36363b',
   note='mixer plate: a lighter grey textured plate than the decks (render)')
pr(id='mixer.screws', kind='printed_box', rect=[280.2, 254.7, 286.6, 261.1], r=3.2, color='#2a2b2e',
   screw_positions=[[283.4, 257.88], [453.2, 257.88], [283.4, 364.4], [453.2, 364.4]], screw_dia=6.36,
   note='four plate screws (drw); extra.js draws them')
key('mixer.fader_fx', m, 'Fader FX / Setup', '54', 288.67, 272.35, light=KEYP, label='FADER FX', fn='fader-triggered FX on/off', shift='Fader FX setup')
txt('mixer.fader_fx_setup', 289.5, 279.8, '– SETUP', size=2.0, w=12.0)
key('mixer.touch_fx', m, 'Touch FX', '55', 448.05, 272.35, light=KEYP, label='TOUCH FX', fn='on-screen Touch FX')
for n, xf in ((1, 320.28), (2, 416.27)):
    add(id=f'mixer.channel_fader_{n}', section=m, type='channel_fader', name=f'Channel {n} fader (Precision Feel)', manual_ref='14', x=xf, y=295.5,
        slot={'x': xf, 'y0': 269.56, 'y1': 321.44, 'w': 2.84}, travel_mm=45,
        cap={'w': 20.0, 'd': 12.0, 'h': 15.2, 'color': '#1c1c1f', 'finish': 'black cap, white index line', 'line_color': '#f2f2f2'},
        scale={'x0': round(xf - 12.2, 2), 'x1': round(xf + 12.2, 2), 'y0': 275.91, 'y1': 314.96, 'ticks': 11}, h=15.2, shape='slot',
        style='channel_45', orientation='vertical', mechanism='tension-adjustable (front TENSION ADJUST knob)', function='channel volume',
        notes='tick scale 275.91 to 314.96 = 39.05 mm; slot 51.9 mm (drw); cap height from the front drawing', conf=conf(h='drw', th=1.5))
LEDC = ['#ff3b30', '#ff9f1a', '#ff9f1a', '#3ddc5a', '#3ddc5a', '#3ddc5a', '#3ddc5a', '#3ddc5a']
for n, xm in ((1, 351.81), (2, 384.79)):
    add(id=f'mixer.meter_{n}', section=m, type='led_meter', name=f'Channel {n} level meter', manual_ref='16', x=xm, y=299.45, w=3.6, d=38.2,
        leds={'count': 8, 'pitch': 4.994, 'y0': 281.97, 'dia': 3.18, 'colors': LEDC, 'lit': 5}, style='led_8', orientation='vertical',
        function='channel level', conf=conf(h='drw', th=0.5))
add(id='mixer.main_meter', section=m, type='led_meter', name='Main level meters L/R', manual_ref='17', x=368.3, y=299.45, w=9.6, d=38.2,
    leds={'count': 8, 'pitch': 4.994, 'y0': 281.97, 'dia': 3.18, 'columns': [365.29, 371.31], 'colors': LEDC, 'lit': 5}, style='led_8x2',
    orientation='vertical', label='MAIN', label_gap_mm=1.4, function='main output level', conf=conf(h='drw', th=0.5))
add(id='mixer.crossfader', section=m, type='crossfader', name='Crossfader (MAG FOUR, tension adjustable)', manual_ref='15', x=368.3, y=352.84,
    slot={'y': 352.84, 'x0': 342.3, 'x1': 394.3, 'w': 2.9}, travel_mm=45,
    cap={'w': 12.0, 'd': 20.0, 'h': 15.2, 'color': '#1c1c1f', 'finish': 'black cap, white index line', 'line_color': '#f2f2f2'},
    scale={'x0': 348.71, 'x1': 387.84, 'y0': 340.68, 'y1': 364.99, 'ticks': 11}, h=15.2, shape='slot', style='crossfader_45',
    orientation='horizontal', mechanism='MAG FOUR magnetic crossfader, tension adjustable from the front', function='blend channel 1 and 2',
    conf=conf(h='est', th=2.0))
txt('mixer.fader_1_text', 290.2, 329.3, '1', size=3.0, w=4.0)
txt('mixer.fader_2_text', 446.4, 329.3, '2', size=3.0, w=4.0)
pr(id='mixer.precision_line_l', kind='printed_line', rect=[294.5, 329.15, 318.7, 329.55], color='#6f8fe6')
pr(id='mixer.precision_line_r', kind='printed_line', rect=[418.0, 329.15, 442.2, 329.55], color='#6f8fe6')
pr(id='mixer.precision_feel_mark', kind='brand_mark', rect=[318.7, 325.5, 418.0, 333.2], note='fader trade name; leave blank')
pr(id='mixer.crossfader_mark', kind='brand_mark', rect=[295.0, 357.5, 335.0, 365.0], note='crossfader trade name; leave blank')
txt('mixer.tension_text', 315.0, 367.2, 'TENSION ADJUSTABLE', size=1.5, w=34.0, color='#9a9ca2')
pr(id='mixer.model_name', kind='brand_mark', rect=[405.0, 358.0, 449.0, 367.0], note='model name print; leave blank')

# =====================================================================================================
# front
# =====================================================================================================
XF = 0.25   # front drawing x shift (mixer centre to 368.3)


def fconf():
    return {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.5, 'size': 0.5}}


front = []


def fk(cid, name, ref, x, z, dia=15.0, skirt=15.63, style='knob_pointer', cap_color=None, body_color=None, label=None, **kw):
    c = dict(id=cid, name=name, type='knob', surface='front', manual_ref=ref, x=round(x + XF, 2), z=z, dia=dia, skirt_dia=skirt, protrude=15.5,
             style=style, cap_color=cap_color, body_color=body_color, label=label,
             conf={'pos': 'drw', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 0.5, 'size': 0.5, 'h': 1.5}}, src=M17)
    c.update(kw); front.append({k: v for k, v in c.items() if v is not None})


def fs(cid, name, ref, x, z, positions=2, w=9.1, hgt=7.5, label=None, position=0, **kw):
    c = dict(id=cid, name=name, type='switch', surface='front', manual_ref=ref, x=round(x + XF, 2), z=z, w=w, hgt=hgt, protrude=1.6, shape='slide',
             positions=positions, position=position, style='slide_%dpos' % positions, label=label, conf=fconf(), src=M17)
    c.update(kw); front.append({k: v for k, v in c.items() if v is not None})


GREYCAP, BLUECAP = '#8c8d92', '#6f80e6'
fs('front.mic1_mode', 'Mic 1 Off / On / Duck', '13', 35.69, 56.49, positions=3, w=20.5, hgt=11.4, position=1, slot={'w': 11.5, 'h': 7.2},
   legend='OFF ON DUCK', note='three-position switch in a raised bezel')
fk('front.mic1_level', 'Mic 1 level', '15', 61.55, 61.55, style='knob_pointer cap grey', cap_color=GREYCAP, label='LEVEL', scale='0 .. 10')
fk('front.mic1_low', 'Mic 1 EQ low', '16', 86.31, 61.55, label='LOW', scale='–∞ .. +10 dB')
fk('front.mic1_high', 'Mic 1 EQ high', '16', 111.15, 61.55, label='HIGH', scale='–∞ .. +10 dB')
fs('front.mic2_on', 'Mic 2 On/Off', '14', 132.69, 56.44, legend='OFF ON')
fk('front.mic2_level', 'Mic 2 level', '15', 154.17, 61.55, style='knob_pointer cap grey', cap_color=GREYCAP, label='LEVEL', scale='0 .. 10')
fk('front.mic2_low', 'Mic 2 EQ low', '16', 179.02, 61.55, label='LOW', scale='–∞ .. +10 dB')
fk('front.mic2_high', 'Mic 2 EQ high', '16', 203.82, 61.55, label='HIGH', scale='–∞ .. +10 dB')
fs('front.mic_fx_on', 'Mic FX Off/On', '17', 230.39, 56.44, legend='OFF ON')
fk('front.mic_fx_depth', 'Mic FX depth', '18', 251.89, 61.46, style='knob_pointer cap', cap_color=BLUECAP, label='DEPTH', scale='0 .. 10',
   note='blue cap (render)')
fs('front.ch1_reverse', 'Channel 1 fader reverse', '11', 296.49, 40.14, legend='OFF ON', label='REVERSE')
fk('front.channel_contour', 'Channel fader contour', '10', 318.00, 45.22, scale='slow .. sharp')
fs('front.ch2_reverse', 'Channel 2 fader reverse', '11', 339.64, 40.14, legend='OFF ON', label='REVERSE')
fk('front.tension_adjust', 'Fader tension adjust', '12', 368.05, 78.27, dia=11.94, skirt=11.94, protrude=5.5, style='knob_pointer ring smooth',
   label=None, note='knob with a chrome ring, set back in the tray under the mixer-plate lip; turns the channel and crossfader tension')
fk('front.xf_contour', 'Crossfader contour', '9', 418.09, 45.22, scale='slow .. fast')
fs('front.xf_reverse', 'Crossfader reverse', '8', 439.69, 40.14, legend='OFF ON', label='REVERSE')
fk('front.sampler_level', 'Sampler level', '7', 501.33, 61.55, style='knob_pointer cap', cap_color=BLUECAP, label='LEVEL', scale='0 .. 10',
   note='blue cap (render)')
fk('front.bt_aux_level', 'Bluetooth / Aux level', '6', 533.64, 61.55, style='knob_pointer cap grey', cap_color=GREYCAP, label='LEVEL', scale='0 .. 10')
fs('front.bt_aux_select', 'Bluetooth / Aux input select', '5', 555.14, 56.44, legend='ᛒ AUX')
fk('front.hp_mix', 'Headphone mix (cue / main)', '4', 607.21, 61.55, style='knob_pointer cap grey', cap_color=GREYCAP, label='MIX', scale='cue .. main')
fs('front.split_cue', 'Split cue', '3', 628.84, 56.44, legend='OFF ON', label='SPLIT CUE')
fk('front.hp_level', 'Headphone level', '2', 650.32, 61.55, style='knob_pointer cap grey', cap_color=GREYCAP, label='LEVEL', scale='0 .. 10')
front.append(dict(id='front.phones_6_35', name='Headphones 6.35 mm (1/4") TRS', type='socket', surface='front', manual_ref='1', x=round(677.80 + XF, 2),
                  z=58.08, dia=15.98, inner_dia=6.41, protrude=1.2, style='jack_6_35 hex', label=None, conf=fconf(), src=M17))
front.append(dict(id='front.phones_3_5', name='Headphones 3.5 mm (1/8") TRS', type='socket', surface='front', manual_ref='1', x=round(696.81 + XF, 2),
                  z=54.04, dia=6.94, protrude=0.6, style='jack_3_5', label=None, conf=fconf(), src=M17))


def ftxt(pid, x, z, text, size=1.7, color=WT):
    return {'id': pid, 'kind': 'printed_text', 'x': round(x + XF, 2), 'z': z, 'text': text, 'size': size, 'color': color}


def fgroup(pid, x0, x1, z, title):
    xm = (x0 + x1) / 2; tw = len(title) * 1.25 + 3
    return [{'id': pid + '_l', 'kind': 'printed_line', 'rect_xz': [round(x0 + XF, 2), z - 0.15, round(xm - tw / 2 + XF, 2), z + 0.15], 'color': WT},
            {'id': pid + '_r', 'kind': 'printed_line', 'rect_xz': [round(xm + tw / 2 + XF, 2), z - 0.15, round(x1 + XF, 2), z + 0.15], 'color': WT},
            {'id': pid + '_tl', 'kind': 'printed_line', 'rect_xz': [round(x0 + XF, 2), z - 1.6, round(x0 + 0.3 + XF, 2), z], 'color': WT},
            {'id': pid + '_tr', 'kind': 'printed_line', 'rect_xz': [round(x1 - 0.3 + XF, 2), z - 1.6, round(x1 + XF, 2), z], 'color': WT},
            ftxt(pid + '_title', xm, z, title, size=1.8)]


front_prints = []
for g in (('front.mic1_group', 30.2, 124.0, 'MIC 1'), ('front.mic2_group', 131.5, 215.2, 'MIC 2'), ('front.micfx_group', 226.5, 268.0, 'MIC FX'),
          ('front.sampler_group', 487.0, 512.8, 'SAMPLER'), ('front.btaux_group', 522.0, 560.0, 'BLUETOOTH / AUX'),
          ('front.hp_group', 595.9, 656.9, 'HEADPHONES')):
    front_prints += fgroup(g[0], g[1], g[2], 82.7, g[3])
front_prints += fgroup('front.contour_group', 297.2, 340.0, 60.6, 'CHANNEL CONTOUR')
for k in [c for c in front if c['type'] == 'knob' and c.get('label')]:
    front_prints.append(ftxt(k['id'] + '_label', k['x'] - XF, round(k['z'] + 11.7, 2), k['label'], size=1.7))
for k in [c for c in front if c['type'] == 'knob' and c.get('scale')]:
    lo, hi = [t.strip() for t in k['scale'].split('..')]
    front_prints.append(ftxt(k['id'] + '_min', k['x'] - XF - 7.4, round(k['z'] - 8.6, 2), {'slow': 'SLOW', 'cue': 'CUE'}.get(lo, lo), size=1.4))
    front_prints.append(ftxt(k['id'] + '_max', k['x'] - XF + 7.6, round(k['z'] - 8.6, 2),
                             {'fast': 'FAST', 'sharp': '', 'main': 'MAIN', '+10 dB': '+10dB'}.get(hi, hi), size=1.4))
for k in [c for c in front if c['type'] == 'switch']:
    front_prints.append(ftxt(k['id'] + '_legend', k['x'] - XF, round(k['z'] + 7.9, 2), k['legend'].replace('ᛒ ', ''), size=1.4))
    if k.get('label'):
        front_prints.append(ftxt(k['id'] + '_label', k['x'] - XF, round(k['z'] - 8.6, 2), k['label'], size=1.6))
for c in front:   # the legends above are printed from front_prints; keep the text as print_label so the engine does not print it twice
    if c.get('label'):
        c['print_label'] = c.pop('label')
front_prints += [
    ftxt('front.ch1_text', 296.49, 55.8, '1', size=1.7), ftxt('front.ch2_text', 339.64, 55.8, '2', size=1.7),
    ftxt('front.xf_title_1', 418.09, 60.6, 'CROSSFADER', size=1.7), ftxt('front.xf_title_2', 418.09, 57.6, 'CONTOUR', size=1.7),
    ftxt('front.tension_title', 368.05, 87.4, 'TENSION ADJUST', size=1.5),
    ftxt('front.tension_minus', 362.4, 78.27, '–', size=1.6), ftxt('front.tension_plus', 373.7, 78.27, '+', size=1.6),
    {'id': 'front.tension_tray', 'kind': 'recess', 'rect_xz': [301.4, 69.84, 435.2, 90.64], 'r': 1.0, 'color': '#0e0e10',
     'note': 'dark tray under the mixer-plate lip (drw 133.7 x 20.8 mm); the lip itself is drawn by extra.js'},
    {'id': 'front.seam_l', 'kind': 'printed_line', 'rect_xz': [273.9, 26.7, 274.4, 90.6], 'color': '#0c0c0d', 'note': 'gap between the deck and centre front panels'},
    {'id': 'front.seam_r', 'kind': 'printed_line', 'rect_xz': [462.1, 26.7, 462.6, 90.6], 'color': '#0c0c0d'},
    {'id': 'front.top_edge', 'kind': 'printed_line', 'rect_xz': [0.0, 90.6, W, 90.9], 'color': '#0f0f11', 'note': 'shadow line under the top plates'},
    {'id': 'front.os_logo', 'kind': 'brand_mark', 'rect_xz': [32.0, 33.0, 99.0, 41.5], 'note': 'operating-system logo, lower left; leave blank'},
    {'id': 'front.partner_logo', 'kind': 'brand_mark', 'rect_xz': [661.0, 32.0, 705.0, 42.0], 'note': 'software partner logo, lower right; leave blank'},
]

# =====================================================================================================
# rear (zZounds rear render 8690 x 1563 px, 11.378 px/mm; u = x_rear_view)
# =====================================================================================================
rear = []


def rconf():
    return {'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 1.0, 'size': 1.0}}


def rc(cid, name, ref, u, z, typ='socket', **kw):
    c = dict(id=cid, name=name, type=typ, surface='rear', manual_ref=ref, x=round(W - u, 2), x_rear_view=u, z=z, conf=rconf(), src=REARR)
    c.update(kw); rear.append({k: v for k, v in c.items() if v is not None})


rc('rear.power', 'Power button', '14', 46.9, 52.4, typ='button', dia=12.4, hole_dia=16.4, h=1.5, style='round_icon metal_bezel',
   cap_icon='power', light='#e8e8ea', label=None, note='chrome bezel 16.4 mm')
rc('rear.ac_in', 'AC inlet (locking IEC C14)', '13', 89.0, 52.5, w=25.6, hgt=20.5, flange_w=48.8, screw_pitch=43.0, style='iec_c14', protrude=1.0,
   label=None, print='AC INPUT: 100-240V~ 50/60Hz 150W')
rc('rear.fan', 'Cooling fan vent', '12', 139.8, 56.0, dia=37.0, style='fan_grille', screw_pitch_mm=33.2,
   note='40 mm fan behind a round grille with concentric slots; 4 screws on a 33.2 mm square')
rc('rear.usb3', 'USB 3 Type-A, USB 3.0 (media / lighting)', '11', 299.1, 57.5, w=14.7, hgt=6.6, style='usb_a blue', protrude=0.5, label='3')
rc('rear.usb4', 'USB 4 Type-A, USB 3.0 (media / lighting)', '11', 299.1, 48.1, w=14.7, hgt=6.6, style='usb_a blue', protrude=0.5, label='4')
rc('rear.usb_computer', 'USB-C to computer (USB 3.0) with retention screw hole', '10', 319.2, 47.5, w=9.0, hgt=3.4, style='usb_c', protrude=0.5,
   panel={'w': 15.7, 'h': 14.7, 'z': 50.55}, note='in a dark square panel with the retention screw hole above (z 53.4)')
rc('rear.sd', 'SD card slot', '9', 440.3, 46.3, w=27.0, hgt=4.9, style='sd', protrude=0.2)
rc('rear.usb2', 'USB 2 Type-C, USB 3.0 (media)', '8', 469.1, 45.8, w=9.0, hgt=3.4, style='usb_c', protrude=0.5)
rc('rear.usb1', 'USB 1 Type-A, USB 2.0 (media)', '7', 489.0, 48.2, w=14.2, hgt=7.8, style='usb_a', protrude=0.5)
rc('rear.main_xlr_r', 'Main out R (XLR male)', '5', 520.2, 53.0, dia=23.4, style='xlr_male', protrude=1.6, screw_pitch_mm=[19.6, 19.6], label='RIGHT')
rc('rear.main_xlr_l', 'Main out L (XLR male)', '5', 547.5, 53.0, dia=23.4, style='xlr_male', protrude=1.6, screw_pitch_mm=[19.6, 19.6], label='LEFT')
rc('rear.stereo_mono', 'Main output Stereo / Mono switch', '6', 570.4, 50.5, typ='switch', w=4.6, hgt=8.6, protrude=1.5, shape='slide',
   positions=2, position=0, style='slide_2pos', legend='STEREO / MONO')
rc('rear.main_rca_l', 'Main out L (RCA, gold)', '4', 591.5, 64.7, dia=10.5, sleeve_dia=8.3, style='rca_white gold', protrude=2.5)
rc('rear.main_rca_r', 'Main out R (RCA, gold)', '4', 591.5, 50.5, dia=10.5, sleeve_dia=8.3, style='rca_red gold', protrude=2.5)
rc('rear.booth_l', 'Booth out L (6.35 mm TRS)', '3', 613.0, 70.6, dia=15.0, inner_dia=6.4, style='jack_6_35 hex', protrude=1.2)
rc('rear.booth_r', 'Booth out R (6.35 mm TRS)', '3', 613.0, 50.1, dia=15.0, inner_dia=6.4, style='jack_6_35 hex', protrude=1.2)
rc('rear.aux_l', 'Aux in L (RCA)', '2', 637.4, 64.7, dia=10.5, sleeve_dia=8.3, style='rca_white', protrude=2.5)
rc('rear.aux_r', 'Aux in R (RCA)', '2', 637.4, 51.0, dia=10.5, sleeve_dia=8.3, style='rca_red', protrude=2.5)
rc('rear.mic2', 'Mic 2 input (XLR / 6.35 mm TRS combo)', '1', 658.9, 56.9, dia=22.5, style='combo xlr_female', protrude=1.6, label='2')
rc('rear.mic1', 'Mic 1 input (XLR / 6.35 mm TRS combo)', '1', 687.2, 56.9, dia=22.5, style='combo xlr_female', protrude=1.6, label='1')


def rt(pid, u, z, text, size=1.5):
    return {'id': pid, 'kind': 'printed_text', 'x': round(W - u, 2), 'x_rear_view': u, 'z': z, 'text': text, 'size': size, 'color': WT}


def rf(pid, u0, z0, u1, z1, title=None, r=2.0):
    p = {'id': pid, 'kind': 'printed_frame', 'rect_xz_rear_view': [u0, z0, u1, z1], 'r': r, 'color': WT}
    if title:
        p['title'] = title
    return p


rear_prints = [
    rt('rear.power_text', 46.9, 69.0, 'POWER', 1.8), rt('rear.ac_text', 90.0, 69.0, 'AC INPUT: 100-240V~  50/60Hz  150W', 1.4),
    rf('rear.usb_frame', 281.4, 37.4, 328.9, 74.7, 'USB'),
    {'id': 'rear.usb_divider', 'kind': 'printed_line', 'rect_xz_rear_view': [309.55, 41.0, 309.85, 70.0], 'color': WT},
    rt('rear.media_lighting', 299.1, 66.2, 'MEDIA /', 1.5), rt('rear.media_lighting_2', 299.1, 63.4, 'LIGHTING', 1.5),
    rt('rear.usb3_text', 288.2, 57.5, '3', 1.6), rt('rear.usb4_text', 288.2, 48.1, '4', 1.6), rt('rear.usb34_rating', 299.1, 40.4, '5V ⎓ 1A', 1.3),
    rt('rear.to_computer', 319.2, 63.4, 'TO COMPUTER', 1.3),
    {'id': 'rear.computer_panel', 'kind': 'recess', 'rect_xz_rear_view': [311.3, 43.2, 327.0, 57.9], 'r': 1.0, 'color': '#121214'},
    rf('rear.media_frame', 424.1, 37.3, 499.8, 74.4, 'MEDIA'),
    {'id': 'rear.media_divider', 'kind': 'printed_line', 'rect_xz_rear_view': [457.9, 41.0, 458.2, 73.5], 'color': WT},
    rt('rear.sd_text', 440.3, 57.0, 'SD', 1.7), rt('rear.usb2_text', 469.1, 57.0, 'USB 2', 1.7), rt('rear.usb1_text', 489.0, 57.0, 'USB 1', 1.7),
    rt('rear.usb2_rating', 469.1, 40.2, '5V ⎓ 1A', 1.3), rt('rear.usb1_rating', 489.0, 40.2, '5V ⎓ 1A', 1.3),
    rf('rear.main_frame', 503.9, 37.4, 624.7, 83.9, None),
    rt('rear.main_out_title', 534.0, 80.0, 'MAIN OUT', 1.8), rt('rear.right_text', 520.2, 71.2, 'RIGHT', 1.6), rt('rear.left_text', 547.5, 71.2, 'LEFT', 1.6),
    rt('rear.stereo_text', 570.4, 58.6, 'STEREO', 1.3), rt('rear.mono_text', 570.4, 42.6, 'MONO', 1.3),
    rt('rear.main_title', 590.0, 77.0, 'MAIN', 1.7), rt('rear.main_l', 583.0, 64.7, 'L', 1.6), rt('rear.main_r', 583.0, 50.5, 'R', 1.6),
    {'id': 'rear.booth_divider', 'kind': 'printed_line', 'rect_xz_rear_view': [600.15, 38.5, 600.45, 81.5], 'color': WT},
    rt('rear.booth_title', 613.5, 80.0, 'BOOTH OUT', 1.7), rt('rear.booth_l_text', 621.3, 70.6, 'L', 1.6), rt('rear.booth_r_text', 621.3, 50.1, 'R', 1.6),
    rf('rear.input_frame', 626.6, 37.4, 703.8, 83.9, None),
    {'id': 'rear.input_divider', 'kind': 'printed_line', 'rect_xz_rear_view': [645.1, 38.5, 645.4, 81.5], 'color': WT},
    rt('rear.aux_title', 636.0, 77.0, 'AUX IN', 1.7), rt('rear.aux_l_text', 644.2, 64.7, 'L', 1.6), rt('rear.aux_r_text', 644.2, 51.0, 'R', 1.6),
    rt('rear.mic_title', 673.0, 77.0, 'MICROPHONE', 1.8), rt('rear.mic2_text', 658.9, 71.2, '2', 1.7), rt('rear.mic1_text', 687.2, 71.2, '1', 1.7),
    {'id': 'rear.screws', 'kind': 'printed_box', 'rect_xz_rear_view': [110.0, 31.5, 112.8, 34.3], 'r': 1.4, 'color': '#3a3b3e',
     'screw_positions_rear_view': [[111.4, 32.9], [212.0, 32.9], [314.3, 27.6], [428.6, 32.9], [529.0, 32.9], [629.6, 32.9]],
     'note': 'chassis screws along the lower edge (render); extra.js draws them'},
    {'id': 'rear.maker_logo', 'kind': 'brand_mark', 'rect_xz_rear_view': [181.0, 43.0, 261.0, 72.0], 'note': 'large maker logo; leave blank'},
    {'id': 'rear.partner_logo', 'kind': 'brand_mark', 'rect_xz_rear_view': [341.0, 60.5, 404.0, 74.0], 'note': 'software partner logo; leave blank'},
    {'id': 'rear.os_logo', 'kind': 'brand_mark', 'rect_xz_rear_view': [341.0, 40.0, 404.0, 50.5], 'note': 'operating-system logo; leave blank'},
]

# =====================================================================================================
# end plates (left and right renders)
# =====================================================================================================
end_note = ('black end plate the full depth of the body: four screws along the top edge, three pressed horizontal grooves in front of and behind '
            'a raised maker logo plate; a U-shaped bumper (hook) stands 20.5 mm in front of the face at each front corner. Grooves and hooks are '
            'drawn by model/extra.js; the logo plate is a brand_mark.')
GROOVES = {'z': [70.1, 56.8, 43.3], 'y_ranges': [[8.5, 130.0], [245.0, 366.5]], 'width_mm': 2.0, 'c': 'photo', 'src': LEFTR}


def end_panel(side, src):
    return {'size_mm': [D, TOPZ - FOOT], 'controls': [],
            'prints': [{'id': f'{side}.maker_logo', 'kind': 'brand_mark', 'rect_yz': [138.8, 40.1, 236.6, 74.8], 'note': 'raised maker logo plate; leave blank'},
                       {'id': f'{side}.top_edge', 'kind': 'printed_line', 'rect_yz': [0.0, 90.6, D, 91.0], 'color': '#0f0f11'}] +
                      [{'id': f'{side}.screw_{i}', 'kind': 'printed_box', 'rect_yz': [y - 1.6, 81.1, y + 1.6, 84.3], 'r': 1.6, 'color': '#3a3b3e'}
                       for i, y in enumerate((5.4, 123.7, 242.0, 368.0))],
            'grooves': GROOVES, 'note': end_note, 'src': src}


left_panel = end_panel('left', LEFTR)
right_panel = end_panel('right', RIGHTR)
right_panel['note'] = end_note + ' Right end checked on its own render: same layout, mirrored.'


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

    d = {
        'schema_version': '1.1',
        'id': 'rane-system-one',
        'generated': datetime.date.today().isoformat(),
        'identity': {
            'brand': 'RANE', 'model': 'SYSTEM ONE', 'maker': 'RANE (inMusic Brands)', 'category': 'all-in-one', 'decks': 2, 'mixer_channels': 2,
            'year_released': V(2026, 'pub', PRESS, 'press release dated January 8, 2026 (NAMM 2026) announces the release; devices.json says 2025 (certification year, Intertek 2003255)'),
            'item_no': None,
            'fcc_id': V('Y4O-RMZ2', 'photo', LABEL, 'underside rating label; model RMZ2, IC 11215A-RMZ2, made in Taiwan'),
            'naming': 'Show as "in the style of a standalone DJ system with motorised platters"; never as the maker\'s or as affiliated.',
            'sibling': 'RANE ONE MKII (same maker, 2-channel controller with the same size of platter; dossier device-dossiers/rane-one-mkii)',
            'variants': [],
        },
        'coordinate_system': {
            'units': 'mm',
            'top': 'origin at the rear-left corner of the top face seen from above (x = 0 at the outer face of the left end plate, y = 0 at the rear edge of the top plate), DJ at the bottom; x right, y toward the DJ. A control\'s x,y is its centre.',
            'front': 'x as on top (from the unit\'s left); z up from the desk. The front face is at y = 375.5.',
            'rear': 'x in the same unit frame as the top (so the rear view is mirrored); x_rear_view is the distance from the viewer\'s left when looking at the back; z up from the desk.',
            'left_panel': 'the left end face: y as on top (from the rear edge), z up from the desk',
            'right_panel': 'the right end face: y as on top (from the rear edge), z up from the desk',
            'heights': 'h is height above the top face; the top face is 93.3 mm above the desk (25.0 mm feet + 65.8 mm chassis + 2.5 mm top plate).',
            'note': 'Top and front coordinates come from the manual\'s to-scale vector drawings (pages 11 and 17); rear from the maker\'s straight-on rear render.',
        },
        'confidence_tags': {'pub': 'published by the maker', '3p': 'third party (retailer, review), in the saved page text', 'drw': 'measured on the maker\'s to-scale vector drawing',
                            'photo': 'measured or read on a photo or render', 'est': 'estimated', 'mem': 'from memory, not checked'},
        'body': {
            'published': {
                'width_mm': V(736.6, 'pub', PAGE, '29.00 in / 73.66 cm (product page and user guide p.71)'),
                'depth_mm': V(403.0, 'pub', PAGE, '15.87 in / 40.30 cm; rear jacks to the front corner bumpers (drawing 402.96)'),
                'height_mm': [V(144.7, 'pub', PAGE, '5.70 in / 14.47 cm (product page, user guide p.71, Thomann and bonedo 145 mm)'),
                              V(128.0, '3p', REVERB, 'Reverb listing (dealer sheet): 5.04 in / 12.8 cm')],
                'weight_kg': [V(13.33, 'pub', PAGE, '29.4 lbs (13.33 kg)'), V(13.4, '3p', THOM, 'Thomann and bonedo: 13.4 kg'),
                              V(13.6, '3p', REVERB, 'Reverb: 29.98 lbs / 13.6 kg')],
                'conflicts': [
                    'Height: 144.7 mm / 5.70 in (maker) vs 128.0 mm / 5.04 in (Reverb dealer sheet) vs 128.9 mm to the spindle tip on the maker front drawing (p.17). The drawing agrees with Reverb; the maker figure is 15.8 mm more (DDJT mentions "adjustable feet": raised feet would explain it, but the maker does not say so).',
                    'Weight: 13.33 kg (maker) vs 13.4 kg (Thomann, bonedo) vs 13.6 kg (Reverb).',
                    'Year: devices.json 2025; press release January 8, 2026; Reverb lists it as "2026".'],
            },
            'measured': {
                'top_face_width_mm': V(736.6, 'pub', M11, 'the drawing is scaled so the end-plate outer lines are the published width'),
                'top_face_depth_mm': V(375.5, 'drw', M11, 'rear edge of the top plate to the front edge of the deck plates'),
                'overall_depth_mm': V(402.96, 'drw', M11, 'rear jacks (y -6.87) to the front corner bumpers (y 396.1)'),
                'top_face_above_desk_mm': V(TOPZ, 'drw', M17, 'front drawing: top plate to 93.33 mm'),
                'chassis_height_mm': V(65.8, 'drw', M17, 'front face 26.7 to 90.6 mm, chassis bottom 24.93 mm'),
                'top_plate_mm': V(2.5, 'drw', M17, 'lines at 90.87 and 92.8 to 93.33 mm'),
                'foot_height_mm': V(FOOT, 'drw', M17, 'chassis bottom 24.93 mm above the desk'),
                'tallest_part_above_top_mm': V(35.6, 'drw', M17, 'spindle tip at 128.89 mm above the desk'),
                'mixer_plate_lip_mm': V(6.6, 'drw', M11, 'the mixer plate runs 6.6 mm past the deck plates over the tension tray, with 45-degree corners'),
                'scale_checks': [
                    'Overall depth 402.96 mm (drawing scaled to the 736.6 mm width) vs published 403.0 mm: 0.01 %.',
                    'Platter outer 218.02 mm vs the RANE ONE MKII drawing 218.0 mm (same 7.2-inch platter, DDJT).',
                    'Control disc 182.1 mm vs 7.2 in = 182.9 mm: -0.4 %.',
                    'Screen active area 95.1 x 151.4 mm = 178.8 mm diagonal vs published 7 in / 178 mm: +0.45 %.',
                    'Pitch scale 99.8 mm (100 mm fader, as on the RANE ONE MKII).',
                    'Mixer centre at x = 368.3 = 736.6 / 2; right deck = left deck + 459.80 mm on every key (+-0.1 mm).',
                    'Centre column width 187.35 mm (top drawing) vs 187.0 mm (front drawing panel); front drawing scaled separately to 736.6 mm.',
                    'Rear render: rear connector x positions agree with the connector tips seen in the top drawing within 1 mm (mic combos 49.4 / 77.7, aux 99.2, booth 123.6, main RCA 145.1).'],
            },
            'silhouette_top': {'shape': 'rectangle', 'corner_radius_mm': V(1.0, 'drw', M11),
                               'outline_mm': [[0, 0], [W, 0], [W, D], [0, D]],
                               'extras': 'mixer plate lip 6.6 mm deep over x 291.8..444.8 at the front edge; U-shaped corner bumpers to y 396; rear jacks to y -6.9'},
            'modules': [{'id': 'deck_left', 'rect': [0.945, 0, 273.766, 375.473]}, {'id': 'centre_column', 'rect': [274.625, 0, 461.975, 251.26]},
                        {'id': 'mixer_plate', 'rect': [274.797, 252.205, 461.718, 382.087], 'note': 'front tab 291.8..444.8 at y 375.5, 299..437 at y 382.09'},
                        {'id': 'deck_right', 'rect': [462.834, 0, 735.656, 375.473], 'note': 'the right deck is the left deck moved 459.80 mm right, not mirrored'}],
            'seams': [{'x': 0.95, 'width_mm': 0.6, 'c': 'drw', 'note': 'end plate / deck plate'}, {'x': 735.65, 'width_mm': 0.6, 'c': 'drw'},
                      {'x': 274.2, 'width_mm': 0.8, 'c': 'drw', 'note': 'deck plate / centre column'}, {'x': 462.4, 'width_mm': 0.8, 'c': 'drw'},
                      {'y': 251.7, 'x0': 274.6, 'x1': 462.0, 'width_mm': 0.9, 'c': 'drw', 'note': 'centre column / mixer plate'}],
            'end_caps': {'note': end_note, 'c': 'photo', 'src': LEFTR,
                         'bumper': {'x': [1.5, 19.5], 'y': [375.5, 396.1], 'z': [28.0, 88.9], 'profile': 'U hook: outer side straight at x 1.5-2, bottom round at y 393-396, inner side slanting from (11.5, 393.5) to (19.5, 375.5)', 'c': 'drw', 'src': M11}},
            'front_fascia': {'print': 'black face, white legends, two partner logos (brand_mark)', 'controls': [c['id'] for c in front],
                             'panels': {'left': [20.2, 273.3], 'centre': [275.0, 461.1], 'right': [463.1, 715.2]}},
            'feet': {'count': 4, 'shape': 'large round rubber feet with a centre hole', 'diameter_mm': V(70.0, 'drw', M17, 'underside photo 70.5 mm'),
                     'height_mm': V(FOOT, 'drw', M17), 'centres_mm': [{'x': 53.65, 'y': 55.0}, {'x': 682.45, 'y': 55.0}, {'x': 53.65, 'y': 322.0}, {'x': 682.45, 'y': 322.0}],
                     'conf': {'pos': 'photo', 'tol_mm': {'pos': 4.0}}, 'src': UNDER,
                     'note': 'x from the front drawing (53.65 / 682.45); y from the underside photo (54.2 / 323.9) and the end render (56.0 / 320.5), averaged'},
            'underside': {'note': 'four large round feet, INTERNAL HD bay plate (2.5-inch SATA bay, 4 screws) left of centre, rating label right of centre, many screws',
                          'c': 'photo', 'src': UNDER},
            'side_insets': [],
            'top_plate_finish': 'black textured (fine sparkle) paint on the deck plates; centre column a little darker; mixer plate a lighter grey; white legends; light-grey boxed sublabels',
            'engine': {'body_color': '#1c1d20', 'face_color': '#1d1e21', 'top_color': '#252528', 'legend_color': WT, 'legend_dim_color': '#9a9ca2',
                       'top_plate_mm': 2.5, 'top_plate_color': '#2a2b2e', 'top_roughness': 0.75, 'body_roughness': 0.6,
                       'look': 'lit (keys, pads, meters and screen lit as in the maker renders)'},
        },
        'materials': [
            {'part': 'top plates and chassis', 'material': V('metal', '3p', DDJT, 'DDJT: "It\'s metal, it\'s heavy"'), 'finish': 'black textured paint, white print', 'color': '#252528'},
            {'part': 'platters', 'material': V('aluminium', 'pub', PAGE, '7.2" aluminum motorized platters'), 'finish': 'chrome lip, black dotted strobe band', 'color': '#141416'},
            {'part': 'FX toggles', 'material': V('aluminium', 'pub', PAGE, '"aluminum toggle activation"'), 'finish': 'black, lit blue top edge', 'color': '#1c1c1f'},
            {'part': 'feet', 'material': V('rubber', 'photo', UNDER), 'finish': 'black', 'color': '#111113'},
            {'part': 'knobs', 'material': V('plastic', 'est'), 'finish': 'black ribbed; grey caps on level knobs, white caps on EQ, blue on FX depth / sampler / mic FX', 'color': '#1c1d20'},
            {'part': 'keys and pads', 'material': V('silicone rubber, backlit', 'est'), 'finish': 'white, blue-violet, orange and RGB lit', 'color': KEYW},
        ],
        'specs': {
            'software': [V('Engine DJ OS (embedded)', 'pub', PAGE), V('Serato DJ Pro', 'pub', PAGE), V('Algoriddim djay', 'pub', PAGE), V('VirtualDJ (OmniSource, Engine DJ 5.3.0)', 'pub', PAGE)],
            'decks': 2, 'channels': 2,
            'pads': V('16 RGB pads (8 per deck) with 8 OLED pad displays (128 x 32)', 'pub', PAGE),
            'pad_modes': V(['Hot Cue', 'Roll', 'Sampler', 'Stems'], 'pub', MAN),
            'jog': V('7.2-inch aluminium high-torque motorised platters, 33/45 RPM', 'pub', PAGE),
            'faders': V('2 PRECISION FEEL channel faders and a MAG FOUR crossfader, tension adjustable with contour and reverse; 100 mm pitch faders', 'pub', PAGE),
            'display': V('7 in / 178 mm full-colour LED-backlit touchscreen (portrait)', 'pub', PAGE),
            'fx': V('25+ internal main FX in six slots with toggle activation, 5 Sweep FX, 10 Touch FX, 4 Fader FX; mic Echo and Reverb', 'pub', PAGE),
            'cpu': V('8-core ARM, 4 GB RAM', 'pub', PAGE),
            'wireless': V('Wi-Fi 5 (2.4 / 5 GHz, 802.11a/b/g/n/ac), Bluetooth 5.4', 'pub', PAGE),
            'audio': {'converters': V('Cirrus Logic, 24-bit, 44.1 kHz; 32-bit floating-point DSP', 'pub', PAGE),
                      'outputs': ['Main XLR (8 Vrms) and RCA (4 Vrms)', 'Booth 6.35 mm TRS (8 Vrms)', 'headphones 6.35 mm and 3.5 mm (150 mW into 50 ohm)', 'Bluetooth audio out'],
                      'inputs': ['2 mic XLR / 6.35 mm combo with EQ, Echo, Reverb, duck', 'Aux RCA or Bluetooth (switchable)']},
            'media': V('USB 1 Type-A (USB 2.0), USB 2 Type-C (USB 3.0), USB 3 and 4 Type-A (USB 3.0), SD/SDHC/SDXC, internal SATA 3.0 bay; USB-C 3.0 to computer', 'pub', PAGE),
            'power': {'spec': V('locking IEC, 100-240 V, 50/60 Hz, 150 W', 'pub', PAGE), 'label': V('AC INPUT: 100-240V~ 50/60Hz 150W', 'photo', REARR)},
            'price': [V('$2,499 / €2,499 / £2,199 (launch)', '3p', 'raw/pages/review-kvr.txt'), V('$2,499.00 (Guitar Center, saved 2026-12-17)', '3p', 'raw/pages/retailer-gc.txt'),
                      V('£1,966 (Thomann, saved 2026-12-17)', '3p', THOM)],
            'lighting': V('Philips Hue, Nanoleaf (Wi-Fi); SoundSwitch DMX Micro / Control One', 'pub', PAGE),
        },
        'io': [],
        'top_panel': {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': prints, 'wells': wells,
                      'print_source': 'legends and panels are drawn by the engine from these records (labels, boxes, frames); brand_mark zones are left blank'},
        'left_panel': left_panel,
        'right_panel': right_panel,
        'front_panel': {'controls': front, 'prints': front_prints, 'src': M17},
        'rear_panel': {'controls': rear, 'prints': rear_prints, 'src': REARR, 'drawing': M18 + ' (raster 2183 x 404 px, used for names only)'},
        'internals': {
            'known': ['Embedded Engine DJ OS computer: 8-core ARM, 4 GB RAM, Wi-Fi 5, Bluetooth 5.4 (maker specs).',
                      'Empty internal 2.5-inch SATA bay behind the INTERNAL HD plate on the underside (user guide p.7, underside photos).',
                      'Cooling fan behind the rear vent (user guide rear item 12); Engine DJ community thread about fan noise.',
                      'Two motorised platters; DDJT says they are the same 7.2-inch units as on the RANE ONE controllers (not confirmed by the maker).'],
            'not_known': ['board layout and chip set beyond the Cirrus Logic converters', 'motor driver and torque control', 'fader and pot part numbers'],
            'note': 'No teardown, no service manual, no FCC internal photos (FCC sites blocked during download).',
        },
        'models_3d': {'exact': None,
                      'nearest': [{'name': 'Sketchfab "Rane System One Controller" by DDman1000', 'uid': 'ff1baf9339f14026a46fbeadf4a92b95', 'downloadable': False,
                                   'use': 'recorded only; not downloaded, not traced'}],
                      'searched': ['Sketchfab API', 'GrabCAD', 'Thingiverse', 'CGTrader (403)', 'TurboSquid (403)'],
                      'technique_refs': 'see /mnt/project-files/gear-builder/refs3d/TECHNIQUES.md'},
        'reference_files': ref_files,
        'reference_links': ref_links,
        'gaps': [
            'Published height 144.7 mm does not match the maker\'s own front drawing (128.9 mm to the spindle tip) or the Reverb dealer sheet (128 mm); kept side by side.',
            'No side-elevation drawing: knob, key and fader-cap heights are from the front drawing silhouettes (drw) or estimated (est).',
            'Rear panel only as a raster drawing; rear positions are from the maker render (about 1 mm).',
            'Feet y positions from the 800 px underside photo and the end render (about 4 mm).',
            'No FCC internal or external photos (sites blocked); no teardown; internals function-level only.',
            'Platter strobe dot counts and puck shape are estimates (dots copied from the RANE ONE MKII drawing values).',
            'FX toggle paddle size and well depth are estimates from renders.',
            'Function of the slot at 12 o\'clock and the diagonal slot beside each platter is not given in the manual.',
        ],
    }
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
