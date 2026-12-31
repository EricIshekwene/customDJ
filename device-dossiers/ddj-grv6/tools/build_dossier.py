"""Build ddj-grv6/dossier.json (SCHEMA v1.1) from our measurements.

Top panel: the manual's vector drawing (DRI1927A page 9) read with tools/meas.py and tools/glyphs.py, scaled so the
body width is the published 711.4 mm (2.005865 mm per pt). Heights: the maker's orthographic front and rear renders
(4.217 px per mm; feet to the tallest knob 75.65 mm against 75.7 published). Rear and front I/O: the manual's rear
and front drawings (pages 51 and 53) at the same width.
usage (from the ddj-grv6 folder): python3 -I tools/build_dossier.py
"""
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
MAN = 'raw/manuals/DDJ-GRV6_DRI1927A_manual.pdf'
SM = 'raw/manuals/DDJ-GRV6_service-manual_SM.pdf'
SRC9 = MAN + '#page=9'
CGI_TOP = 'raw/photos-official/DDJ-GRV6_CGI_Top_3300x1886_unscaled.webp'
CGI_FRONT = 'raw/photos-official/DDJ-GRV6_CGI_Front_3300x619_unscaled.webp'
CGI_REAR = 'raw/photos-official/DDJ-GRV6_CGI_Rear_3300x619_unscaled.webp'
CGI_ANGLE = 'raw/photos-official/DDJ-GRV6_CGI_Angle_3300x2088_unscaled.webp'
PG = 'raw/pages/alphatheta_ddj-grv6_product-page.txt'
PG_NEWS = 'raw/pages/alphatheta.com_en_information_introducing-ddj-grv6-4-channel-performance-dj-controller_.html.txt'
PG_CMP = 'raw/pages/maker_pioneer_comp.txt'
PHOTO = 'raw/photos-other/bonedo_01_AlphaTheta_DDJ-GRV6_Test_Review.jpg'
W, D = 711.4, 364.89          # top face (body outline in the drawing)
TOP = 49.3                    # deck and mixer surface above the desk (front render)
STRIP = 6.9                   # the raised rear strip stands 6.9 mm above the deck surface (56.2 mm above the desk)
H_SRC = ' ; h from ' + CGI_FRONT + ' silhouette'
r2 = lambda v: round(v, 2)


def conf(pos='drw', size='drw', h='est', tp=0.3, ts=0.3, th=1.5):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}


controls, prints = [], []


def C(id_, section, type_, name, ref, x, y, **kw):
    c = {'id': id_, 'section': section, 'type': type_, 'name': name, 'manual_ref': ref, 'x': r2(x), 'y': r2(y)}
    c.update(kw)
    c.setdefault('conf', conf())
    c['surface'] = 'top'
    c.setdefault('src', SRC9)
    controls.append(c)
    return c


def T(text, x, y, size=2.05, align='center', w=None, color=None, id_=None):
    w = w or max(3.0, len(text) * size * 0.66 + 0.8)
    x0 = x if align == 'left' else x - w if align == 'right' else x - w / 2
    p = {'kind': 'printed_text', 'rect': [r2(x0), r2(y - size * 0.75), r2(x0 + w), r2(y + size * 0.75)], 'text': text, 'text_size': size}
    if align != 'center': p['align'] = align
    if color: p['color'] = color
    if id_: p['id'] = id_
    prints.append(p)
    return p


def BOX(x, y, w, d, text, size=2.0):
    prints.append({'kind': 'printed_box', 'rect': [r2(x - w / 2), r2(y - d / 2), r2(x + w / 2), r2(y + d / 2)], 'r': 0.6, 'color': BOXC,
                   'text': text, 'text_color': BOXTXT, 'text_size': size})


# ------------------------------------------------------------------ colours (sampled on the maker top render and the bonedo photo)
LEG = '#e2e3e5'; DIM = '#a6a8ab'; BOXC = '#8e8f92'; BOXTXT = '#111111'; GREYLINE = '#6a6c70'
ORANGE = '#ff8c1a'; ORANGE_TXT = '#ff7418'; RED = '#ff3b30'; GREEN = '#22d046'; BLUE = '#2f7dff'; WHITE = '#eef0f2'; FXBLUE = '#4a8cff'
KEYDARK = '#2a2a2d'

# ------------------------------------------------------------------ the two decks
# The right deck is the left deck moved right, not mirrored. Measured shifts: groove circuit +447.03, upper deck +447.10,
# jog +446.66, CUE/PLAY/SHIFT +447.21, MASTER TEMPO / SYNC / TEMPO +447.30. Right-deck positions measured on the drawing
# are used where they exist (RX), otherwise the shift.
SH = {'groove': 447.03, 'upper': 447.10, 'jog': 446.66, 'lower': 447.21, 'tempo': 447.30}
RX = {'gain': 469.91, 'capture': 579.11, 'swap1': 498.42, 'swap4': 552.64, 'roll': 631.57, 'release': 687.64,
      'loop_in': 469.84, 'loop_out': 495.09, 'reloop': 520.69, 'hot_cue': 550.69, 'sampler_mode': 607.80, 'call_back': 646.22,
      'call_fwd': 667.13, 'memory': 688.52, 'slip': 469.74, 'quantize': 488.88, 'deck_a': 667.19, 'deck_b': 688.58,
      'jog': 578.68, 'cue': 470.09, 'play': 470.09, 'shift': 463.54, 'master_tempo': 695.21, 'beat_sync': 669.00, 'key_sync': 669.00,
      'tempo': 691.18}
PAD_X = [22.72, 53.96, 85.20, 116.44, 147.68, 178.92, 210.16, 241.40]


def deck(side):
    L = side == 'left'; n = 'left' if L else 'right'; gs, ds = f'groove_{n}', f'deck_{n}'
    decks = '1 / 3' if L else '2 / 4'

    def X(k, x, grp):
        return x if L else RX.get(k, x + SH[grp])
    sk = dict(base_z=STRIP)
    # ---------------- Groove Circuit (on the raised rear strip)
    C(f'{gs}.gain', gs, 'knob', f'GAIN knob (Groove Circuit drum loop volume), deck {decks}', 'groove circuit 1', X('gain', 22.88, 'groove'), 24.48,
      dia=12.36, skirt_dia=14.69, h=19.2, shape='round', style='knob_pointer', pointer_color=ORANGE, label=None,
      ring={'dia_outer': 18.45, 'dia_inner': 16.4, 'from_deg': 125, 'to_deg': 415, 'color': '#5b5d61', 'note': 'grey arc ring printed round the knob, open at the bottom'},
      part_no='DAA1496 (service manual: knob B, black with an orange line)', function='volume of Drum Swap 1 to 4',
      conf=conf(h='photo', th=1.0), src=SRC9 + H_SRC + ' ; ' + SM + '#page=8', **sk)
    controls[-1].pop('label')
    for i, (x, sub, fn2) in enumerate([(51.39, 'Bank A', 'drum loop bank A'), (69.46, 'Bank B', 'drum loop bank B'),
                                       (87.53, 'Single', 'Drum Swap single mode'), (105.61, 'Multi', 'Drum Swap multi mode')]):
        k = f'swap{i + 1}'; xr = X(k, x, 'groove') if L or k in RX else x + SH['groove']
        C(f'{gs}.drum_swap{i + 1}', gs, 'button', f'DRUM SWAP {i + 1} button', f'groove circuit {i + 2}', xr, 22.81, w=10.22, d=15.01,
          hole={'w': 11.76, 'd': 16.56}, h=3.0, corner_r=1.2, shape='rounded_rect', style='rubber', cap_color=KEYDARK, light=ORANGE,
          lit_strip={'dx': 0.0, 'dy': -5.28, 'w': 7.65, 'd': 1.09, 'color': ORANGE},
          function=f'plays / pauses the drum loop set to this button; with Drum Capture on, stores the captured drums', shift_fn=fn2,
          conf=conf(h='est', th=1.5), **sk)
    C(f'{gs}.capture', gs, 'button', 'CAPTURE button', 'groove circuit 6', X('capture', 132.08, 'groove'), 24.42, dia=7.39, hole_dia=9.23, h=2.5,
      shape='round', style='rubber', centre_led={'dia': 2.93, 'color': ORANGE}, function='captures a range of the Drums stem for Drum Swap',
      shift_fn='changes the captured length', conf=conf(h='est', th=1.5), **sk)
    rx = X('roll', 184.54, 'groove')
    for i, x in enumerate([160.53, 176.56, 192.59, 208.60]):
        C(f'{gs}.drum_roll{i + 1}', gs, 'button', f'DRUM ROLL button {i + 1}', 'groove circuit 7', x + (rx - 184.54), 22.95, w=15.2, d=15.3,
          h=3.0, corner_r=1.0, shape='rounded_rect', style='rubber', cap_color=KEYDARK, light=ORANGE,
          lit_strip={'dx': x - [160.53, 176.56, 192.59, 208.60][i] + ([159.87, 176.19, 192.52, 208.84][i] - x), 'dy': -5.2, 'w': 11.55, 'd': 1.09, 'color': ORANGE},
          group='one rubber key strip 64.15 x 16.04 mm with three dividers (drawing), in a 69.2 x 21.3 mm dark bezel',
          function='hold: Roll effect on the drum loop or Drums stem', shift_fn='hold: Trans effect', conf=conf(h='est', th=1.5), **sk)
    C(f'{gs}.drum_release', gs, 'paddle_lever', 'DRUM RELEASE lever', 'groove circuit 8', X('release', 240.60, 'groove'), 24.53,
      w=15.29, d=8.32, h=14.0, cap={'color': '#202022', 'note': 'dark paddle with an orange lit window 12.2 x 5.0 mm'}, light=ORANGE,
      well={'outer': {'w': 19.75, 'd': 21.29}, 'inner': {'w': 15.52, 'd': 14.81}},
      positions='spring return: tilt back (LOCK side) or toward you (ON side) and hold', function='Drum Release FX while held',
      shift_fn='tilt toward you: changes the Drum Release FX type', conf=conf(h='photo', th=1.5), src=SRC9 + H_SRC, **sk)
    gx = 0 if L else SH['groove']
    prints.append({'id': f'{gs}.roll_bezel', 'kind': 'recess', 'rect': [r2(184.36 + gx - 34.6), r2(23.66 - 10.63), r2(184.36 + gx + 34.6), r2(23.66 + 10.63)], 'r': 2.5, 'color': '#0a0a0b'})
    prints.append({'id': f'{gs}.roll_bezel_edge', 'kind': 'printed_frame', 'rect': [r2(184.36 + gx - 35.85), r2(23.66 - 11.88), r2(184.36 + gx + 35.85), r2(23.66 + 11.88)], 'r': 3.0, 'color': '#55575b', 'line_mm': 0.5})
    prints.append({'id': f'{gs}.release_well', 'kind': 'recess', 'rect': [r2(240.60 + gx - 9.88), r2(24.45 - 10.65), r2(240.60 + gx + 9.88), r2(24.45 + 10.65)], 'r': 1.5, 'color': '#0b0b0c'})
    prints.append({'id': f'{gs}.release_well_edge', 'kind': 'printed_frame', 'rect': [r2(240.60 + gx - 8.47), r2(24.45 - 9.45), r2(240.60 + gx + 8.47), r2(24.45 + 9.45)], 'r': 0.6, 'color': '#3a3b3e', 'line_mm': 0.4})
    prints.append({'id': f'{gs}.gain_ring', 'kind': 'printed_arc', 'centre': [r2(X('gain', 22.88, 'groove')), 24.48], 'r': 8.7, 'from_deg': 125, 'to_deg': 415,
                   'line_mm': 1.0, 'color': '#5b5d61'})
    T('GROOVE CIRCUIT', 132.16 + gx, 6.13, 3.12, color=ORANGE_TXT, w=31.4)
    for t, x, y, s in [('GAIN', 22.86, 10.77, 2.59), ('DRUM SWAP', 78.32, 10.77, 2.6), ('DRUM ROLL', 184.59, 9.09, 2.59), ('DRUM RELEASE', 240.33, 9.53, 2.6),
                       ('CAPTURE', 132.16, 13.81, 2.6), ('LOCK', 225.96, 16.19, 2.07), ('Bank A', 51.15, 34.80, 2.05), ('Bank B', 69.38, 34.80, 2.05),
                       ('Single', 87.22, 35.06, 2.05), ('Multi', 105.46, 34.80, 2.05), ('Length', 132.03, 35.07, 2.05), ('ON', 227.47, 32.87, 2.07),
                       ('Drum Trans', 184.43, 38.70, 2.05), ('FX Select', 240.66, 38.69, 2.07)]:
        T(t, x + gx, y, s)
    # ---------------- deck: pads and the row under them
    us = 0 if L else SH['upper']
    for i, x in enumerate(PAD_X):
        C(f'{ds}.pad{i + 1}', ds, 'performance_pad', f'Performance pad {i + 1}', 'deck 1', x + us if not L and i else (x if L else 469.82), 67.66,
          w=20.76, d=11.85, h=3.0, corner_r=1.2, shape='rounded_rect', style='pad_unlit', cap_color=KEYDARK, light='RGB',
          lit_strip={'dx': 0.0, 'dy': -3.6, 'w': 17.84, 'd': 1.09, 'color': BLUE, 'note': 'LED line near the rear edge; colour set by the pad mode (blue in the maker render)'},
          hole={'w': 22.37, 'd': 13.46}, function=f'pad {i + 1}: hot cue, stems, beat jump, sampler, keyboard, pad FX, beat loop or key shift by mode',
          conf=conf(h='est', th=1.5))
    if not L: controls[-1]['x'] = 688.49
    C(f'{ds}.loop_in', ds, 'button', 'IN button (loop in / 4-beat loop)', 'deck 2', X('loop_in', 22.75, 'upper'), 93.24, dia=11.63, hole_dia=16.56, h=3.5,
      shape='round', style='rubber', lit_ring={'inner_dia': 11.9, 'outer_dia': 13.74, 'color': ORANGE},
      function='sets the loop in point; hold: 4-beat auto loop', conf=conf(h='est', th=1.5))
    C(f'{ds}.loop_out', ds, 'button', 'OUT button (loop out)', 'deck 3', X('loop_out', 48.00, 'upper'), 93.24, dia=11.63, hole_dia=16.56, h=3.5,
      shape='round', style='rubber', lit_ring={'inner_dia': 11.9, 'outer_dia': 13.74, 'color': ORANGE},
      function='sets the loop out point and starts the loop', conf=conf(h='est', th=1.5))
    C(f'{ds}.reloop', ds, 'button', 'RELOOP/EXIT button', 'deck 4', X('reloop', 73.60, 'upper'), 93.24, dia=9.28, hole_dia=12.06, h=3.0,
      shape='round', style='rubber', function='returns to the loop / exits the loop', shift_fn='Active Loop on/off', conf=conf(h='est', th=1.5))
    for j, (k, x, lab, sub, ref) in enumerate([('hot_cue', 103.59, 'HOT CUE', 'Keyboard', 5), ('stems', 122.63, 'STEMS', 'Pad FX', 6),
                                               ('beat_jump', 141.67, 'B.JUMP', 'Beat Loop', 7), ('sampler_mode', 160.70, 'SAMPLER', 'Key Shift', 8)]):
        xr = x if L else (RX[k] if k in RX else x + SH['upper'])
        C(f'{ds}.{k}', ds, 'button', f'{lab} mode button', f'deck {ref}', xr, 93.08, w=13.71, d=5.60, hole={'w': 15.26, 'd': 7.15}, h=2.0,
          corner_r=0.8, shape='rounded_rect', style='framed', light=BLUE, cap_text=lab, function=f'pad mode {lab}', shift_fn=f'pad mode {sub}')
    C(f'{ds}.call_back', ds, 'button', 'CALL ◄ button', 'deck 9', X('call_back', 199.13, 'upper'), 93.16, dia=8.05, hole_dia=10.05, h=2.5,
      shape='round', style='round_icon', light='#d8d8d8', cap_icon='arrow_left', function='calls the previous cue / loop point; in a loop: halves it')
    C(f'{ds}.call_fwd', ds, 'button', 'CALL ► button', 'deck 10', X('call_fwd', 220.04, 'upper'), 93.16, dia=8.05, hole_dia=10.05, h=2.5,
      shape='round', style='round_icon', light='#d8d8d8', cap_icon='arrow_right', function='calls the next cue / loop point; in a loop: doubles it')
    C(f'{ds}.memory', ds, 'button', 'MEMORY button', 'deck 11', X('memory', 241.43, 'upper'), 93.16, dia=8.05, hole_dia=10.05, h=2.5,
      shape='round', style='rubber', function='stores a cue / loop point', shift_fn='deletes the cue / loop point')
    C(f'{ds}.slip', ds, 'button', 'SLIP button', 'deck 12', X('slip', 22.65, 'upper'), 122.17, w=13.71, d=5.60, hole={'w': 15.26, 'd': 7.15}, h=2.0,
      corner_r=0.8, shape='rounded_rect', style='framed', light=RED, cap_text='SLIP', function='slip mode on/off', shift_fn='vinyl mode on/off')
    C(f'{ds}.quantize', ds, 'button', 'QUANTIZE button', 'deck 13', X('quantize', 41.79, 'upper'), 122.17, w=13.71, d=5.60, hole={'w': 15.26, 'd': 7.15}, h=2.0,
      corner_r=0.8, shape='rounded_rect', style='framed', light=RED, cap_text='QUANTIZE', function='quantize on/off',
      **({} if L else {'shift_fn': 'Wake Up (printed under the right deck key only)'}))
    for k, x, num, col in ([('deck_a', 220.09, '3', RED), ('deck_b', 241.49, '1', WHITE)] if L else [('deck_a', 220.09, '2', WHITE), ('deck_b', 241.49, '4', RED)]):
        C(f'{ds}.deck{num}', ds, 'button', f'DECK {num} button', 'deck 14', X(k, x, 'upper'), 122.20, dia=9.69, hole_dia=12.07, h=2.5,
          shape='round', style='transport cap_lit', light=col, cap_text=num, lit_ring={'inner_dia': 9.95, 'outer_dia': 11.9, 'color': col},
          function=f'selects deck {num} for this side', shift_fn='press both: Dual Deck mode', conf=conf(h='est', th=1.5))
    # ---------------- jog
    jx = X('jog', 132.02, 'jog'); jy = 214.95
    C(f'{ds}.jog', ds, 'jog_wheel', f'Jog wheel, deck {decks}', 'deck 22', jx, jy,
      dia=207.07, top_dia=167.2, platter_edge_dia=173.83, h=17.8, recess_dia=215.94, hub_dia=79.83, hub_color='#0c0c0d',
      shape='round', style='jog_cone', top_finish='satin', top_color='#363639', rim_color='#1e1e20',
      profile_rh=[[0, 17.8], [83.6, 17.8], [85.2, 16.9], [86.9, 15.6], [88.0, 14.3], [91.0, 11.1], [94.0, 8.0], [97.0, 5.0], [100.0, 2.3],
                  [102.5, 0.9], [103.53, 0.6], [103.53, 0.0]],
      profile_note='height above the deck surface by radius: flat platter to r 83.6, a bevel to r 86.9, then a 45 degree rim. Read on the front render '
                   'silhouette (platter 67.1 mm above the desk, rim 66.4 at r 87 to 57.4 at r 94) less about 0.7 mm for the finger pads; '
                   'below 6.9 mm the raised rear strip hides the rim in the front render (extrapolated)',
      grips={'count': 24, 'radius_mm': 94.5, 'tangential_mm': 18.79, 'radial_mm': 13.47, 'raise_mm': 1.0, 'color': '#2a2a2d',
             'between': 'three small dots in a radial row between pads (drawing); not modelled',
             'note': '24 rounded finger pads on the sloped rim (drawing and maker render)'},
      hub={'dia': 79.83, 'inner_dia': 66.03, 'ticks': {'count': 72, 'r0': 19.0, 'r1': 31.5, 'color': '#3e3e42'}, 'marker': {'color': '#ff2a20', 'angle_deg': -120, 'width_mm': 2.2},
           'note': 'dark gloss centre with a ring of radial ticks and a red position marker (the maker comparison page lists the jog display as LED)'},
      touch='touch-sensitive top (comparison page: detection electrostatic)', display={'kind': 'LED jog indicator', 'c': 'pub', 'src': PG_CMP},
      function='turn the rim: pitch bend; top: scratch (vinyl mode) or search', shift_fn='fast search',
      conf={'pos': 'drw', 'size': 'drw', 'h': 'photo', 'tol_mm': {'pos': 0.3, 'size': 0.5, 'h': 0.6}},
      src=SRC9 + ' ; heights from ' + CGI_FRONT + ' ; 206 mm published in ' + PG)
    # ---------------- lower deck
    C(f'{ds}.shift', ds, 'button', 'SHIFT button', 'deck 21', X('shift', 16.33, 'lower'), 262.58, dia=9.69, hole_dia=14.54, h=2.5, shape='round',
      style='rubber', function='hold for the second function of other controls')
    C(f'{ds}.cue', ds, 'button', 'CUE button', 'deck 20', X('cue', 22.88, 'lower'), 299.33, dia=26.97, hole_dia=30.95, h=4.5, shape='round',
      style='transport cap_lit', light=ORANGE, cap_text='CUE', cap={'dia': 23.48}, function='cue', conf=conf(h='est', th=1.5))
    C(f'{ds}.play', ds, 'button', 'PLAY/PAUSE button', 'deck 19', X('play', 22.88, 'lower'), 339.47, dia=26.97, hole_dia=30.95, h=4.5, shape='round',
      style='transport cap_lit', light=GREEN, cap_text='►/II', cap={'dia': 23.48}, function='play / pause', conf=conf(h='est', th=1.5))
    C(f'{ds}.master_tempo', ds, 'button', 'MASTER TEMPO button', 'deck 15', X('master_tempo', 247.91, 'tempo'), 262.56, dia=9.69, hole_dia=12.06, h=2.5,
      shape='round', style='rubber', lit_ring={'inner_dia': 9.95, 'outer_dia': 11.9, 'color': RED}, centre_led={'dia': 3.57, 'color': RED},
      function='master tempo (key lock) on/off', shift_fn='tempo range')
    C(f'{ds}.beat_sync', ds, 'button', 'BEAT SYNC button', 'deck 17', X('beat_sync', 221.70, 'tempo'), 305.54, w=12.33, d=7.28, hole={'w': 14.43, 'd': 9.38},
      h=2.0, corner_r=0.8, shape='rounded_rect', style='framed', light=WHITE, cap_text='BEAT\nSYNC', function='beat sync on/off', shift_fn='sets this deck as master')
    C(f'{ds}.key_sync', ds, 'button', 'KEY SYNC button', 'deck 18', X('key_sync', 221.70, 'tempo'), 325.52, w=12.33, d=7.28, hole={'w': 14.43, 'd': 9.38},
      h=2.0, corner_r=0.8, shape='rounded_rect', style='framed', light=BLUE, cap_text='KEY\nSYNC', function='key sync on/off', shift_fn='key reset')
    tx = X('tempo', 243.88, 'tempo')
    C(f'{ds}.tempo', ds, 'pitch_fader', 'TEMPO slider', 'deck 16', tx, 315.40,
      slot={'x': r2(tx), 'y0': 282.03, 'y1': 348.79, 'w': 3.34}, travel_mm=60.0,
      cap={'w': 16.87, 'd': 19.20, 'h': 12.0, 'color': '#1b1b1d', 'line_color': '#e8e8ea', 'part_no': 'DNK6769 (service manual knob H)'}, h=12.0,
      scale={'note': '13 ticks each side, 5.0 mm apart, 285.4 to 345.4 mm (60 mm); drawn from the vector paths as printed lines'},
      orientation='vertical', shape='slot', style='pitch', function='tempo; − at the top, + at the bottom',
      notes='travel taken as the printed 60 mm scale (not published)',
      conf={'pos': 'drw', 'size': 'drw', 'h': 'est', 'tol_mm': {'pos': 0.3, 'size': 0.4, 'h': 2.0}})
    s = 0 if L else SH['upper']
    for t, x, y, sz in [('• IN', 14.32, 80.90, 2.53), ('— 4 BEAT', 26.77, 80.90, 2.53), ('OUT', 48.12, 80.90, 2.59), ('RELOOP/EXIT', 73.59, 83.30, 2.6),
                        ('PAD MODE', 131.90, 83.30, 2.6), ('CALL', 209.65, 84.46, 2.59), ('MEMORY', 241.58, 84.46, 2.59), ('— SAMPLER PANEL', 161.82, 86.88, 2.07),
                        ('Keyboard', 103.74, 99.72, 2.05), ('Pad FX', 122.75, 99.46, 2.05), ('Beat Loop', 141.62, 99.73, 2.05), ('Key Shift', 160.48, 99.71, 2.05),
                        ('LOOP', 209.71, 101.48, 2.07), ('Delete', 241.56, 101.49, 2.05), ('Active', 73.64, 102.06, 2.05), ('DECK', 230.94, 112.56, 2.59),
                        ('DUAL', 230.95, 122.16, 2.04), ('Vinyl', 22.67, 128.69, 2.05)]:
        T(t, x + s, y, sz)
    if not L: T('Wake Up', 488.94, 128.42, 2.05)
    BOX(22.69 + s, 105.50, 10.85, 4.01, 'IN ADJ'); BOX(48.20 + s, 105.50, 13.50, 4.01, 'OUT ADJ')
    BOX(199.13 + s, 101.44, 7.57, 4.01, '1/2X'); BOX(220.01 + s, 101.44, 7.57, 4.01, '2X')
    sl = 0 if L else SH['lower']; st = 0 if L else SH['tempo']
    T('Shift', 16.33 + sl, 273.46, 2.07)
    for t, x, y, sz in [('MASTER', 248.02, 250.07, 2.59), ('TEMPO', 247.86, 253.73, 2.59), ('Range', 247.97, 271.13, 2.59), ('Master', 221.89, 312.78, 2.05),
                        ('Key Reset', 221.83, 332.84, 2.05), ('TEMPO', 243.79, 352.73, 2.59), ('+', 227.71, 345.39, 2.6)]:
        T(t, x + st, y, sz)


deck('left'); deck('right')

# ------------------------------------------------------------------ browse section (middle of the raised strip)
sk = dict(base_z=STRIP)
C('browse.selector', 'browse', 'encoder', 'Smart rotary selector (turn, press, tilt 4 ways)', 'browse 1', 337.74, 22.99, dia=23.47, ring_dia=27.0, h=14.7,
  shape='round', style='encoder_large knurled', boss={'dia': 39.22, 'h': 1.6, 'segments': 4, 'color': '#141416', 'note': 'round tilt bezel cut into 4 segments by a cross'},
  top_ring={'dia': 22.4, 'tube': 0.9, 'color': '#c9cacd', 'c': 'photo', 'note': 'bright metal ring on the top edge of the knob (maker renders and the review photo)'},
  inner_rings_dia=[20.75, 17.81, 15.8, 13.78], part_no='DAA1497 (service manual knob C, black with a white top edge)',
  function='turn: move the cursor; press: next level / load; tilt: page up/down, back, forward', conf=conf(h='photo', th=1.0), src=SRC9 + H_SRC, **sk)
for k, x, y, lab, sub, ref in [('discover', 278.37, 14.22, 'DISCOVER', 'Related Tracks', 4), ('back', 301.15, 14.22, 'BACK', 'P.list Palette', 2),
                               ('view', 374.36, 14.22, 'VIEW', 'Tag Track', 3), ('preview', 397.14, 14.22, 'PREVIEW', '►►', 5)]:
    C(f'browse.{k}', 'browse', 'button', f'{lab} button', f'browse {ref}', x, y, w=17.00, d=6.02, hole={'w': 18.17, 'd': 7.20}, h=2.0, corner_r=0.8,
      shape='rounded_rect', style='framed', light='#d6d6d8', cap_text=lab, function=f'{lab.lower()} (library browsing)', shift_fn=sub, **sk)
for k, x, num in [('load3', 278.37, '3'), ('load1', 301.15, '1'), ('load2', 374.36, '2'), ('load4', 397.14, '4')]:
    C(f'browse.{k}', 'browse', 'button', f'LOAD {num} button', 'browse 6', x, 31.77, w=17.00, d=6.02, hole={'w': 18.17, 'd': 7.20}, h=2.0, corner_r=0.8,
      shape='rounded_rect', style='framed', light='#d6d6d8', cap_text=f'LOAD {num}', cap_number_color=RED,
      function=f'loads the selected track to deck {num}; press twice: Instant Doubles', **sk)
for t, x, y, sz in [('Related Tracks', 278.42, 20.76, 2.05), ('P.list Palette', 301.23, 20.76, 2.05), ('Tag Track', 374.37, 21.03, 2.05), ('►►', 397.11, 20.61, 1.72)]:
    T(t, x, y, sz)

# ------------------------------------------------------------------ mixer
STRIP_X = [283.81, 319.72, 355.63, 391.61]; CH = ['3', '1', '2', '4']; METER_X = [269.31, 305.25, 341.16, 377.14]
for sx, ch, mx in zip(STRIP_X, CH, METER_X):
    C(f'mixer.trim_ch{ch}', 'mixer', 'knob', f'TRIM knob, channel {ch}', 'mixer 1', sx, 80.30, dia=11.2, skirt_dia=13.91, h=19.0, shape='round',
      style='knob_pointer', label='TRIM', label_gap_mm=4.4, part_no='DAA1495 (knob D)', function='channel input level',
      conf=conf(h='photo', th=1.5), src=SRC9 + H_SRC)
    prints.append({'kind': 'printed_arc', 'centre': [sx, 80.30], 'r': 8.75, 'from_deg': 125, 'to_deg': 415, 'line_mm': 0.9, 'color': '#5b5d61', 'note': 'grey arc round the TRIM knob'})
    for k, y, lab in [('hi', 111.59, 'HI'), ('mid', 141.09, 'MID'), ('low', 170.27, 'LOW')]:
        C(f'mixer.{k}_ch{ch}', 'mixer', 'knob', f'EQ {lab} knob, channel {ch}', 'mixer 6', sx, y, dia=12.6, skirt_dia=14.69, h=19.0, shape='round',
          style='knob_pointer', label=lab, label_gap_mm=4.4, part_no='DAA1492 (knob E)',
          function=f'EQ {lab} (EQ mode) or stem volume (Stem ISO mode: HI vocal, MID inst, LOW drums)', conf=conf(h='photo', th=1.5), src=SRC9 + H_SRC)
        for dx, rot in [(-4.34, 30), (4.34, -30)]:
            prints.append({'kind': 'printed_line', 'rect': [r2(sx + dx - 0.28), r2(y + 7.63 - 1.45), r2(sx + dx + 0.28), r2(y + 7.63 + 1.45)], 'rot_deg': rot, 'color': LEG})
    C(f'mixer.meter_ch{ch}', 'mixer', 'led_meter', f'Channel level indicator, channel {ch}', 'mixer 5', mx, 117.58,
      leds={'count': 15, 'pitch': 2.82, 'y0': 97.84, 'shape': 'rect', 'w': 1.18, 'd': 2.5, 'dia': 1.18,
            'colors': ['#ff2a20'] * 2 + ['#ff9a1a'] * 5 + ['#9ae61c'] * 8, 'lit': 12,
            'note': 'one 1.18 x 42.2 mm window in the drawing (y 96.5 to 138.7); the render shows a continuous red / orange / green bar'},
      orientation='vertical', style='led_column', function='pre-fader channel level', conf=conf(h='est', th=0.5))
    C(f'mixer.color_ch{ch}', 'mixer', 'knob', f'SOUND COLOR FX knob, channel {ch}', 'effects 2', sx, 206.22, dia=11.0, skirt_dia=14.65, h=19.0, shape='round',
      style='knob_pointer', part_no='DAA1494 (knob F)', function='Sound Color FX amount (centre: off)', conf=conf(h='photo', th=1.5), src=SRC9 + H_SRC)
    prints.append({'kind': 'printed_arc', 'centre': [sx, 206.22], 'r': 9.3, 'from_deg': 120, 'to_deg': 420, 'line_mm': 1.5, 'color': '#5b5d61',
                   'note': 'thick grey arc round the COLOR knob (two filled half arcs in the drawing)'})
    C(f'mixer.cue_ch{ch}', 'mixer', 'button', f'Headphones CUE button, channel {ch}', 'mixer 7', sx, 242.57, w=18.02, d=5.71, hole={'w': 20.11, 'd': 7.81},
      h=2.0, corner_r=0.8, shape='rounded_rect', style='framed', light=ORANGE, lit_strip={'dx': 0.0, 'dy': 0.0, 'w': 12.57, 'd': 1.2, 'color': ORANGE},
      function='sends the channel to the headphones', shift_fn='EQ / Stem ISO mode', conf=conf(h='est', th=1.0))
    C(f'mixer.fader_ch{ch}', 'mixer', 'channel_fader', f'Channel fader, channel {ch}', 'mixer 8', sx, 284.37,
      slot={'x': sx, 'y0': 262.55, 'y1': 306.15, 'w': 3.34}, travel_mm=38.8,
      cap={'w': 20.59, 'd': 9.12, 'h': 12.0, 'color': '#1a1a1c', 'line_color': '#f0f0f0', 'part_no': 'DAC3539 + DAC2685 + DNK6009 (slider knob set I)'},
      h=12.0, scale={'note': '11 ticks each side (5.8 mm long, 3.88 mm apart, 264.6 to 303.4 mm); drawn from the vector paths'},
      orientation='vertical', shape='slot', style='channel_fader', function='channel volume', shift_fn='fader start',
      notes='cap drawn at the bottom in the manual and at mid travel in the maker render; modelled at mid travel; travel = printed scale',
      conf={'pos': 'drw', 'size': 'drw', 'h': 'est', 'tol_mm': {'pos': 0.3, 'size': 0.3, 'h': 3.0}})
    for t, y, sz in [('TRIM', 68.31, 2.53), ('HI', 98.79, 2.53), ('MID', 127.97, 2.53), ('LOW', 157.79, 2.53), ('Stem ISO', 249.76, 2.07)]:
        T(t, sx + (0.05 if t != 'Stem ISO' else 0.04), y, sz)
    T(ch, sx, 231.95, 5.0)
# labels are printed text, the control label would print it twice
for c in controls:
    if c['section'] == 'mixer' and c['type'] == 'knob': c.pop('label', None); c.pop('label_gap_mm', None)
T('SOUND COLOR FX', 337.64, 188.63, 2.6)
C('mixer.scfx_on', 'mixer', 'button', 'SOUND COLOR FX ON/OFF button', 'effects 1', 270.68, 224.11, dia=7.39, hole_dia=9.23, h=2.5, shape='round', style='rubber',
  lit_ring={'inner_dia': 7.6, 'outer_dia': 9.2, 'color': WHITE}, centre_led={'dia': 2.93, 'color': WHITE},
  function='Sound Color FX on/off', shift_fn='changes the Sound Color FX type')
T('ON', 270.45, 216.75, 2.59); T('FX Sel', 270.82, 231.43, 2.07)
C('mixer.crossfader', 'mixer', 'crossfader', 'Crossfader', 'mixer 9', 337.16, 344.08,
  slot={'y': 344.08, 'x0': 314.27, 'x1': 360.05, 'w': 3.34}, travel_mm=39.8,
  cap={'w': 9.12, 'd': 20.59, 'h': 12.0, 'color': '#1a1a1c', 'line_color': '#f0f0f0', 'part_no': 'slider knob set I'},
  h=12.0, scale={'note': 'three long marks at 317.9, 337.8 and 357.6 mm (ends and centre), drawn from the vector paths'},
  orientation='horizontal', shape='slot', style='crossfader',
  notes='the slot centre (337.16) sits 0.5 mm left of the strip centre line (337.68) in the drawing; cap modelled at the centre',
  function='blends left and right channels by the crossfader curve', shift_fn='fader start',
  conf={'pos': 'drw', 'size': 'drw', 'h': 'est', 'tol_mm': {'pos': 0.3, 'size': 0.3, 'h': 3.0}})
# master and effects column
C('mixer.master_level', 'mixer', 'knob', 'MASTER LEVEL knob', 'mixer 2', 428.51, 80.31, dia=11.2, skirt_dia=13.91, h=19.4, shape='round',
  style='knob_pointer', part_no='DAA1495 (knob D)', function='master output level', conf=conf(h='photo', th=1.5), src=SRC9 + H_SRC)
C('mixer.booth_level', 'mixer', 'knob', 'BOOTH LEVEL knob', 'mixer 3', 428.51, 111.57, dia=11.2, skirt_dia=13.91, h=19.4, shape='round',
  style='knob_pointer', part_no='DAA1495 (knob D)', function='booth output level', conf=conf(h='photo', th=1.5), src=SRC9 + H_SRC)
for y in (80.31, 111.57):
    prints.append({'kind': 'printed_arc', 'centre': [428.51, y], 'r': 8.75, 'from_deg': 125, 'to_deg': 415, 'line_mm': 0.9, 'color': '#5b5d61'})
C('mixer.master_cue', 'mixer', 'button', 'MASTER CUE button', 'mixer 4', 428.60, 137.78, w=17.48, d=5.65, hole={'w': 19.03, 'd': 7.20}, h=2.0, corner_r=0.8,
  shape='rounded_rect', style='framed', light=ORANGE, lit_strip={'dx': 0.0, 'dy': 0.0, 'w': 12.2, 'd': 1.2, 'color': ORANGE},
  function='master sound to the headphones', conf=conf(h='est', th=1.0))
C('fx.beat_indicators', 'fx', 'led_meter', 'BEAT FX beat indicators', 'effects 3', 428.54, 163.11,
  leds={'count': 2, 'pitch': 6.19, 'y0': 160.03, 'columns': [419.07, 425.51, 431.69, 437.91], 'shape': 'rect', 'w': 5.0, 'd': 2.6, 'dia': 2.6,
        'colors': [FXBLUE], 'lit': 2, 'legends': ['1/4', '4', '1/2', '8', '3/4', '16', '1', '32'],
        'note': 'eight lit beat values in a 29.8 x 16.9 mm dark window; legends listed column by column (engine order)'},
  window={'w': 29.78, 'd': 16.92}, style='indicator lit_legend', function='lights the selected beat; flashes when out of range', conf=conf(h='est', th=0.5))
prints.append({'id': 'fx.beat_window', 'kind': 'recess', 'rect': [r2(428.54 - 14.89), r2(163.11 - 8.46), r2(428.54 + 14.89), r2(163.11 + 8.46)], 'r': 1.2, 'color': '#050608'})
for k, x, ic, sub, ref in [('beat_back', 421.45, 'arrow_left', 'Auto', 4), ('beat_fwd', 435.83, 'arrow_right', 'Tap', 5)]:
    C(f'fx.{k}', 'fx', 'button', f'BEAT {"◄" if "back" in k else "►"} button', f'effects {ref}', x, 181.53, w=9.36, d=5.60, hole={'w': 10.91, 'd': 7.15}, h=2.0,
      corner_r=0.8, shape='rounded_rect', style='framed_icon', light='#d6d6d8', cap_icon=ic,
      function='fewer beats' if 'back' in k else 'more beats', shift_fn='BPM Auto mode' if 'back' in k else 'BPM Tap mode')
C('fx.beat_fx_select', 'fx', 'rotary_switch', 'BEAT FX SELECT knob', 'effects 6', 428.59, 206.53, dia=16.59, skirt_dia=18.54, h=19.4, shape='round',
  style='selector_pointer smooth', positions=14, angle_deg=-30, part_no='DAA1493 (knob G, pointer)', function='selects the Beat FX',
  conf=conf(h='photo', th=1.5), src=SRC9 + H_SRC)
for t, x, y in [('FLANGER', 423.77, 195.30), ('PHASER', 434.20, 195.30), ('REVERB', 420.37, 198.28), ('FILTER', 436.52, 198.28), ('HELIX', 418.09, 201.56),
                ('TRANS', 438.98, 201.56), ('SPIRAL', 416.43, 204.81), ('PITCH', 440.15, 204.81), ('L.C. ECHO', 415.45, 208.34), ('ROLL', 439.68, 208.34),
                ('ECHO', 418.54, 211.54), ('MOBIUS ↗', 441.10, 211.54), ('DELAY', 421.02, 214.74), ('MOBIUS ↘', 438.37, 214.74)]:
    T(t, x, y, 1.55)
for k, x, y, lab in [('ch1', 420.72, 231.78, '1'), ('ch2', 436.28, 231.78, '2'), ('ch3', 420.72, 248.46, '3'), ('ch4', 436.28, 248.46, '4'),
                     ('sp', 420.72, 265.14, 'SP'), ('mst', 436.28, 265.14, 'MST')]:
    C(f'fx.ch_select_{k}', 'fx', 'button', f'BEAT FX CH SELECT button {lab}', 'effects 7', x, y, w=9.36, d=5.60, hole={'w': 10.91, 'd': 7.15}, h=2.0,
      corner_r=0.8, shape='rounded_rect', style='framed', light=BLUE, cap_text=lab,
      function=f'applies Beat FX to {"channel " + lab if lab.isdigit() else ("the sampler" if lab == "SP" else "the master")}')
C('fx.level_depth', 'fx', 'knob', 'BEAT FX LEVEL/DEPTH knob', 'effects 8', 428.55, 289.36, dia=12.6, skirt_dia=14.69, h=19.4, shape='round',
  style='knob_pointer', part_no='DAA1492 (knob E)', function='Beat FX level / depth', conf=conf(h='photo', th=1.5), src=SRC9 + H_SRC)
C('fx.on_off', 'fx', 'button', 'BEAT FX ON/OFF button', 'effects 9', 428.55, 324.55, dia=17.95, hole_dia=21.49, h=4.0, shape='round', style='rubber',
  cap={'dia': 15.36}, lit_ring={'inner_dia': 18.2, 'outer_dia': 21.3, 'color': BLUE}, function='Beat FX on/off', shift_fn='Release FX',
  conf=conf(h='est', th=1.5))
for t, x, y, sz in [('MASTER', 428.63, 63.11, 3.12), ('LEVEL', 428.63, 67.71, 2.53), ('BOOTH LEVEL', 428.63, 98.84, 2.59), ('MASTER CUE', 428.59, 130.26, 2.6),
                    ('BEAT FX', 428.64, 150.02, 3.04), ('Auto', 421.28, 188.55, 2.05), ('Tap', 435.67, 188.81, 2.05), ('LEVEL / DEPTH', 428.62, 276.88, 2.6),
                    ('ON / OFF', 428.62, 310.07, 2.6), ('Release FX', 428.56, 338.65, 2.05)]:
    T(t, x, y, sz)
for t, x, y in [('1/4', 418.96, 160.03), ('1/2', 425.37, 160.02), ('3/4', 431.63, 160.03), ('1', 437.88, 160.03),
                ('4', 419.17, 166.22), ('8', 425.65, 166.22), ('16', 431.74, 166.23), ('32', 437.93, 166.22)]:
    T(t, x, y, 2.05, color=FXBLUE)

# ------------------------------------------------------------------ printed lines read from the drawing's vector paths
VEC = json.load(open(os.path.join(ROOT, 'work', 'p9.json')))
X0, Y0, S = 80.616, 175.011, 711.4 / 354.66
GL = [l.split() for l in open(os.path.join(ROOT, 'work', 'glyphs_all.txt'))]
GL = [(float(g[0]), float(g[1]), float(g[3]), float(g[5])) for g in GL]  # cx, cy, w, h of glyph clusters
JOGS = [(c['x'], c['y']) for c in controls if c['type'] == 'jog_wheel']
BRAND = [[414.0, 15.0, 441.0, 35.0], [413.0, 349.5, 443.0, 357.5]]
nlines = 0
for r in VEC['paths']:
    if not (r['y0'] > 165 and r['y1'] < 370 and r['x0'] > 70 and r['x1'] < 445): continue
    col = r['color']
    if col and col[0] > 0.8 and col[1] < 0.3: continue
    if col == [1.0, 1.0, 1.0] and r['width'] and r['width'] > 1.5: continue
    if r['fill'] is not None and r['fill'][0] > 0.5: continue
    cx = ((r['x0'] + r['x1']) / 2 - X0) * S; cy = ((r['y0'] + r['y1']) / 2 - Y0) * S; w = r['w'] * S; d = r['h'] * S
    stroke = r['fill'] is None
    lw = (r['width'] or 0.2) * S if stroke else 0
    tw, td = (max(w, lw), max(d, lw)) if stroke else (w, d)
    thin_h = tw >= 2.5 and td <= 0.8; thin_v = td >= 2.5 and tw <= 0.8
    if not (thin_h or thin_v): continue
    if stroke and r['types'] not in ('l', 'lll'): continue
    ln = max(tw, td)
    if ln > 700 or 15.5 < ln < 16.0 or 13.5 < ln < 14.3 or 17.5 < ln < 18.3 or 3.2 < ln < 3.5 and stroke: continue  # slope edges, roll dividers, fader cap and slot-end lines
    if any(math.hypot(cx - jx, cy - jy) < 109 for jx, jy in JOGS): continue
    if any(b[0] <= cx <= b[2] and b[1] <= cy <= b[3] for b in BRAND): continue
    if ln < 3.3 and any(abs(cx - g[0]) <= g[2] / 2 + 0.3 and abs(cy - g[1]) <= g[3] / 2 + 0.3 and g[3] < 3.3 for g in GL) and not (abs(td - 2.91) < 0.05): continue  # letters
    if abs(cx - 337.75) < 17 and cy < 42: continue  # cross under the selector boss (drawn by the boss)
    orange = abs(cy - 6.14) < 0.4 and tw > 50
    colr = ORANGE_TXT if orange else (GREYLINE if ln > 40 else LEG)
    prints.append({'kind': 'printed_line', 'rect': [r2(cx - tw / 2), r2(cy - td / 2), r2(cx + tw / 2), r2(cy + td / 2)], 'color': colr, 'src': 'vector'})
    nlines += 1

# ------------------------------------------------------------------ brand marks (never drawn)
prints += [
    {'id': 'browse.maker_logo', 'kind': 'brand_mark', 'rect': BRAND[0], 'note': 'maker logo and name on the browse panel, right of PREVIEW: not drawn'},
    {'id': 'mixer.model_name', 'kind': 'brand_mark', 'rect': BRAND[1], 'note': 'model name under the BEAT FX ON/OFF button: not drawn'},
]
# panel plates of the raised strip (gloss black strip; dark grey groove panels; black browse panel)
for x0, x1 in [(2.87, 263.05), (W - 263.05, W - 2.87)]:
    prints.append({'kind': 'printed_frame', 'rect': [x0, 2.86, x1, 42.65], 'r': 2.0, 'color': '#3c3d40', 'line_mm': 0.6, 'note': 'Groove Circuit panel edge'})

# ------------------------------------------------------------------ rear and front panels
XR = lambda u: r2(W - u)
REAR = MAN + '#page=51'


def RC(id_, name, ref, u, z, **kw):
    c = {'id': id_, 'name': name, 'type': kw.pop('type', 'socket'), 'surface': 'rear', 'manual_ref': f'rear {ref}', 'x': XR(u), 'x_rear_view': r2(u), 'z': r2(z)}
    c.update(kw)
    c.setdefault('conf', {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.5, 'size': 0.5}})
    c.setdefault('src', REAR + ' ; checked on ' + CGI_REAR)
    return c


rear = [
    RC('rear.kensington', 'Kensington security slot', 1, 217.96, 20.67, w=2.98, hgt=7.07, style='kensington'),
    RC('rear.usb_power', 'USB port for power supply (USB-C, 9 V 3 A in, USB PD)', 2, 248.18, 15.75, style='usb_c', opening={'w': 8.49, 'hgt': 2.63},
       bezel={'w': 9.80, 'hgt': 3.93}, label='9V⎓3A'),
    RC('rear.usb_device', 'USB port for device connection (USB-C, computer / tablet / phone)', 3, 268.21, 15.75, style='usb_c', opening={'w': 8.49, 'hgt': 2.63},
       bezel={'w': 12.79, 'hgt': 6.92, 'color': 'silver'}, label='5V⎓3A'),
    RC('rear.android_switch', 'Android MONO/STEREO switch', 4, 292.48, 18.93, type='switch', w=2.24, d=3.03, hgt=3.03, protrude=1.5, shape='slide',
       style='slide', frame={'w': 6.41, 'hgt': 5.40}, positions=2, position=0, label='MONO STEREO'),
    RC('rear.booth_r', 'BOOTH output R (RCA)', 5, 322.63, 20.65, dia=12.64, style='rca_red', label='R'),
    RC('rear.booth_l', 'BOOTH output L (RCA)', 5, 336.65, 20.65, dia=12.64, style='rca_white', label='L'),
    RC('rear.master2_r', 'MASTER 2 output R (RCA)', 6, 403.51, 20.65, dia=12.64, style='rca_red', label='R'),
    RC('rear.master2_l', 'MASTER 2 output L (RCA)', 6, 417.52, 20.65, dia=12.64, style='rca_white', label='L'),
    RC('rear.master1_r', 'MASTER 1 output R (1/4 inch TRS, balanced)', 7, 445.41, 20.65, dia=13.12, style='jack_6_35', label='R'),
    RC('rear.master1_l', 'MASTER 1 output L (1/4 inch TRS, balanced)', 7, 465.30, 20.65, dia=13.12, style='jack_6_35', label='L'),
    RC('rear.mic_att', 'MIC ATT. (attenuator) knob', 8, 498.24, 20.69, type='knob', dia=6.25, skirt_dia=8.02, protrude=4.0, style='knob_pointer smooth',
       label='ATT.', conf={'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.5, 'size': 0.5}}),
    RC('rear.mic', 'MIC input (1/4 inch TRS, balanced)', 9, 520.17, 20.65, dia=13.12, style='jack_6_35', label='BALANCED'),
]
for c in rear:
    c['print_label'] = False  # the legends are printed as face text below, at their drawn positions
REAR_LINE = [(0.82, 33.18), (137.63, 33.18), (140.04, 33.07), (141.71, 34.57), (152.23, 44.96), (153.67, 46.57), (557.74, 46.57), (559.18, 44.96),
             (569.71, 34.57), (571.38, 33.07), (573.78, 33.18), (710.59, 33.18)]


def polyline_rects(pts, key, colour, t=0.45, steps=6):
    out = []
    for (u0, z0), (u1, z1) in zip(pts, pts[1:]):
        if abs(z1 - z0) < 0.3:
            out.append({'kind': 'printed_line', key: [r2(min(u0, u1)), r2(z0 - t / 2), r2(max(u0, u1)), r2(z0 + t / 2)], 'color': colour})
        else:
            for i in range(steps):
                ua = u0 + (u1 - u0) * i / steps; ub = u0 + (u1 - u0) * (i + 1) / steps; za = z0 + (z1 - z0) * i / steps; zb = z0 + (z1 - z0) * (i + 1) / steps
                out.append({'kind': 'printed_line', key: [r2(min(ua, ub) - t / 2), r2(min(za, zb) - t / 2), r2(max(ua, ub) + t / 2), r2(max(za, zb) + t / 2)], 'color': colour})
    return out


rear_prints = [
    *polyline_rects(REAR_LINE, 'rect_xz_rear_view', '#050506'),
    {'kind': 'brand_mark', 'rect_xz_rear_view': [150.0, 27.5, 206.0, 36.0], 'note': 'software partner logos on the rear, left of the Kensington slot: not drawn'},
    {'kind': 'brand_mark', 'rect_xz_rear_view': [164.0, 15.0, 196.0, 23.5], 'note': 'filled logo under the partner logos: not drawn'},
    {'kind': 'recess', 'rect_xz_rear_view': [261.8, 12.3, 274.6, 19.2], 'r': 1.2, 'color': '#a6a8ab', 'note': 'silver bezel of the device USB-C port'},
]
for t, u, z, sz in [('9V⎓3A', 248.5, 25.72, 2.1), ('5V⎓3A', 268.7, 25.72, 2.1), ('Android', 292.5, 30.13, 2.55), ('MONO  STEREO', 293.6, 25.61, 2.1),
                    ('BOOTH', 329.85, 35.35, 2.55), ('R', 318.91, 30.43, 2.09), ('L', 340.58, 30.43, 2.09),
                    ('MASTER 2', 410.6, 35.35, 2.55), ('R', 399.98, 30.43, 2.09), ('L', 421.39, 30.43, 2.09),
                    ('MASTER 1', 455.6, 35.35, 2.55), ('R', 445.42, 30.43, 2.09), ('L', 465.27, 30.43, 2.09), ('BALANCED', 455.3, 10.02, 2.09),
                    ('MIC', 509.0, 35.49, 2.55), ('ATT.', 497.6, 30.54, 2.09), ('BALANCED', 519.7, 30.52, 2.09)]:
    rear_prints.append({'kind': 'printed_text', 'x_rear_view': u, 'x': XR(u), 'z': z, 'text': t, 'size': sz, 'text_size': sz})
for p in rear_prints:
    if p['kind'] == 'printed_text': p['u'] = p['x_rear_view']
FZ = 75.7 / 76.88  # the front drawing's heights read 1.6 % high against the published height and the render; scaled down
FRONT = MAN + '#page=53'
front = [
    {'id': 'front.phones_6_35', 'name': 'Headphones output (1/4 inch stereo jack)', 'type': 'socket', 'surface': 'front', 'manual_ref': 'front 1',
     'x': 69.48, 'z': r2(23.57 * FZ), 'dia': 12.04, 'style': 'jack_6_35', 'conf': {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.5, 'size': 0.5}}, 'src': FRONT},
    {'id': 'front.phones_3_5', 'name': 'Headphones output (3.5 mm stereo mini jack)', 'type': 'socket', 'surface': 'front', 'manual_ref': 'front 1',
     'x': 96.51, 'z': r2(23.57 * FZ), 'dia': 7.51, 'style': 'jack_3_5', 'conf': {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.5, 'size': 0.5}}, 'src': FRONT},
]
for k, x, nm, ref, fn in [('hp_level', 131.37, 'Headphones LEVEL knob', 2, 'headphone volume'), ('hp_mix', 157.25, 'Headphones MIX knob', 3, 'cue / master balance in the headphones'),
                          ('mic_level', 190.30, 'MIC LEVEL knob', 4, 'microphone volume')]:
    front.append({'id': f'front.{k}', 'name': nm, 'type': 'knob', 'surface': 'front', 'manual_ref': f'front {ref}', 'x': x, 'z': r2(23.72 * FZ),
                  'dia': 12.6, 'skirt_dia': 15.73, 'protrude': 7.62, 'style': 'knob_pointer rubber', 'part_no': 'DAA1432 (knob A, black rubber, white line)',
                  'function': fn, 'conf': {'pos': 'drw', 'size': 'drw', 'h': 'drw', 'tol_mm': {'pos': 0.5, 'size': 0.6, 'h': 0.8}},
                  'src': FRONT + ' ; protrusion from the top drawing (knobs stand 7.62 mm out of the front face)'})
front_prints = []
for t, u, z, sz in [('LEVEL', 133.3, 37.59, 2.6), ('MIX', 159.3, 37.59, 2.6), ('MIC LEVEL', 189.6, 37.59, 2.6), ('CUE', 147.5, 15.49, 2.1), ('MASTER', 169.8, 15.49, 2.1)]:
    front_prints.append({'kind': 'printed_text', 'x': u, 'u': u, 'z': r2(z * FZ), 'text': t, 'size': sz, 'text_size': sz})
for u in (126.79, 136.00, 152.67, 161.89, 185.72, 194.94):
    front_prints.append({'kind': 'printed_line', 'rect_xz': [r2(u - 0.3), r2(15.58 * FZ - 1.2), r2(u + 0.3), r2(15.58 * FZ + 1.2)], 'color': LEG, 'note': 'end mark of the knob scale'})
front_prints += [
    {'kind': 'brand_mark', 'rect_xz': [78.0, 33.0, 90.0, 39.0], 'note': 'headphones symbol over the jacks (an icon, left out)'},
    {'kind': 'brand_mark', 'rect_xz': [530.0, 20.0, 605.0, 32.0], 'note': 'software partner logo on the front right: not drawn'},
    {'kind': 'brand_mark', 'rect_xz': [610.0, 20.0, 668.0, 32.0], 'note': 'software partner logo on the front right: not drawn'},
]
side = lambda nm: {'size_mm': [D, TOP], 'controls': [], 'prints': [
    {'kind': 'printed_line', 'rect_yz': [0.0, 32.95, D, 33.4], 'color': '#050506', 'note': 'parting line (continues the rear line at 33.2 mm; est.)', 'c': 'est'}],
    'note': f'plain {nm} end: straight wall from the top down to 12.3 mm, then the base slopes in at about 45 degrees; the raised rear strip shows as a '
            f'6.9 mm step at the rear (y 0 to 44.2) with a sloped face to y 53.6. No maker side view exists: read from the front and rear renders and the 3/4 render'}
left_panel, right_panel = side('left'), side('right')
for p in rear_prints + front_prints + left_panel['prints'] + right_panel['prints']:
    p.setdefault('src', 'drawing p.51 / p.53 and the front / rear renders')

# ------------------------------------------------------------------ reference files and links from the download log
src = json.load(open(os.path.join(ROOT, 'raw', 'sources.json')))
ref_files, ref_links = [], []
for e in src:
    if e.get('file'):
        f = dict(e); f['file'] = e['file'] if e['file'].startswith('raw/') else 'raw/' + e['file']
        ref_files.append(f)
    else:
        ref_links.append({k: e.get(k) for k in ('url', 'page_url', 'kind', 'owner', 'notes') if e.get(k) is not None})

# ------------------------------------------------------------------ the dossier
dossier = {
    'schema_version': '1.1',
    'id': 'ddj-grv6',
    'generated': '2026-12-18',
    'identity': {
        'brand': 'AlphaTheta', 'model': 'DDJ-GRV6', 'maker': 'AlphaTheta Corporation (Pioneer DJ product family)',
        'category': 'controller', 'decks': 4, 'deck_sides': 2, 'mixer_channels': 4,
        'year_released': {'v': 2024, 'c': 'pub', 'src': PG_NEWS + ' ; ' + PG, 'note': 'announced 8 October 2024 (maker news "FIND YOUR GROOVE")'},
        'software': [{'v': s_, 'c': 'pub', 'src': PG} for s_ in ['rekordbox for Mac/Windows', 'rekordbox for iOS/Android', 'Serato DJ Pro', 'djay Pro for Mac/Windows', 'djay for iOS']],
        'price': [{'v': 'US$899', 'c': '3p', 'src': 'raw/pages/retailer_gc_new.txt ; raw/pages/retailer_musicarts.txt ; raw/pages/retailer_vintageking.txt'},
                  {'v': 'GBP 719', 'c': '3p', 'src': 'raw/pages/retailer_andertons.txt'}, {'v': 'EUR 919', 'c': '3p', 'src': 'raw/pages/retailer_conrad.txt'}],
        'variants': [], 'variants_note': 'none found: one colour (black); no limited or white edition listed by the maker or retailers (raw/NOT-FOUND.md)',
        'naming': 'Show as "in the style of a 4-channel DJ controller"; never as the maker\'s or as affiliated.',
        'related': 'layout follows the maker\'s club player + mixer pairing (product page); jog the size of the maker\'s flagship player',
    },
    'coordinate_system': {
        'units': 'mm',
        'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ',
        'front_panel': 'x as on top, z up from the desk', 'rear_panel': 'x as on top, plus x_rear_view measured from the left as seen from behind (711.4 - x); z up from the desk',
        'left_panel': 'y as on top (from the rear edge), z up from the desk', 'right_panel': 'y as on top, z up from the desk',
        'heights': 'h is height above the deck / mixer surface (49.3 mm above the desk). Controls on the raised rear strip carry base_z 6.9: they stand on '
                   'the strip top, 56.2 mm above the desk; their h is measured from the strip top',
        'note': 'Top face 711.4 x 364.89 mm (drawing body outline). The published 375.9 mm depth adds the rear jacks (4.1 mm) and the front knobs (7.6 mm).'},
    'confidence_tags': {
        'pub': 'stated by the maker', '3p': 'stated by a third party (saved page text)',
        'drw': 'measured on the maker\'s to-scale vector drawing in the manual (DRI1927A p.9 top, p.51 rear, p.53 front), scaled so the body width is the published 711.4 mm',
        'photo': 'measured on a maker render scaled by a published size (front and rear renders: 4.217 px per mm, orthographic)',
        'est': 'estimate', 'mem': 'model memory, not checked'},
}
dossier['body'] = {
    'published': {
        'width_mm': {'v': 711.4, 'c': 'pub', 'src': PG}, 'depth_mm': {'v': 375.9, 'c': 'pub', 'src': PG, 'note': '"Maximum Dimensions"'},
        'height_mm': {'v': 75.7, 'c': 'pub', 'src': PG}, 'weight_kg': {'v': 4.6, 'c': 'pub', 'src': PG + ' ; ' + MAN + '#page=168'},
        'conflicts': [
            'Weight: 4.6 kg / 10.2 lb (maker page, manual, service manual); 10.14 lb at Chuck Levins, Equipboard and Guitar Center (the same 4.6 kg converted).',
            'Depth: 375.9 mm published is the maximum size. The drawing gives 364.89 mm for the top face + 4.09 mm rear jacks + 7.62 mm front knobs = 376.60 mm (+0.70 mm, +0.19 %).',
            'Jog: 206 mm published (product page and comparison page "Big (206mm)"); the drawing shows 207.07 mm and 204.38 mm outlines (rim foot and rim edge). '
            'Retailers: 8.11 in (Chuck Levins, Equipboard).',
            'Audio interface: 48 kHz / 24 bit in the manual spec table; the maker comparison page lists 44.1k/48k/24bit/16bit for this model.',
            'Power: DC 9 V 3.0 A from a USB PD adapter (not supplied) or 5 V 1.5 A bus power (maker page).']},
    'measured': {
        'top_face_width_mm': {'v': 711.4, 'c': 'pub', 'src': SRC9, 'note': 'the drawing is scaled so the body width equals the published width'},
        'top_face_depth_mm': {'v': 364.89, 'c': 'drw', 'src': SRC9},
        'top_face_above_desk_mm': {'v': TOP, 'c': 'photo', 'src': CGI_FRONT + ' ; ' + CGI_REAR,
                                   'note': 'deck and mixer surface (flat). The rear strip with the Groove Circuit and browse section is raised to 56.2 mm'},
        'raised_rear_strip_mm': {'y0': 0.0, 'y1': 44.21, 'slope_to_y': 53.59, 'top_above_desk': 56.2, 'step_mm': STRIP, 'slope_color': '#1c1c1e', 'c': 'photo',
                                 'src': SRC9 + ' (lines at y 44.21 and 53.59 across the full width) ; ' + CGI_FRONT + ' (bright sloped band 49.3 to 56.2 mm) ; ' + CGI_REAR,
                                 'note': 'maker: "the Groove Circuit sits above the Performance Pads with a step-up layout". Drawn by model/extra.js (the engine has one flat top)'},
        'overall_height_mm': {'v': 75.65, 'c': 'photo', 'src': CGI_FRONT, 'note': 'feet to the top of the GAIN knobs: 319 px at 4.217 px/mm'},
        'tallest_part_above_top_mm': {'v': 26.35, 'c': 'photo', 'src': CGI_FRONT, 'note': 'GAIN knob tops (on the strip) above the deck surface'},
        'feet_height_mm': {'v': 2.0, 'c': 'photo', 'src': CGI_FRONT},
        'base_chamfer_mm': {'profile_z_inset': [[12.3, 0.0], [11.15, 0.71], [9.72, 2.13], [6.88, 4.98], [4.03, 7.83], [2.61, 9.96], [2.13, 11.15]],
                            'c': 'photo', 'src': CGI_FRONT + ' ; ' + MAN + '#page=53',
                            'note': 'walls straight from the top down to 12.3 mm, then the base slopes in at about 45 degrees to an 11 mm inset at the feet '
                                    '(front render silhouette; the front drawing shows the same outline: 12.25 mm to 2.24 mm, 10.6 mm in). Drawn by model/extra.js'},
        'scale_checks': [
            'Width: drawing body 354.66 pt set to the published 711.4 mm (2.005865 mm/pt).',
            'Depth: drawing 364.89 mm top face + 4.09 mm rear jacks + 7.62 mm front knobs = 376.60 mm against 375.9 mm published (+0.70 mm, +0.19 %).',
            'Jog: drawing 207.07 / 204.38 mm outlines, 206 mm published (+0.5 % / -0.8 %).',
            'Height: front render feet to the top of the GAIN knobs 75.65 mm, published 75.7 mm (-0.05 mm).',
            'Maker top render: body width 2 999 px = 711.4 mm at 4.217 px/mm (same scale as the front and rear renders); overall depth 376.1 mm on it.',
            'Front drawing heights read 1.6 % high (strip 57.15 against 56.2, overall 76.88 against 75.7); its heights are scaled by 0.9847. The rear drawing\'s '
            'heights agree with the rear render (top edge 56.0 against 56.2).'],
        'not_published': ['fader lengths (channel 38.8 mm and crossfader 39.8 mm between end marks, tempo 60 mm, on the drawing)', 'pad size (20.8 x 11.9 mm on the drawing)',
                          'key and pad heights (estimated)']},
    'silhouette_top': {'shape': 'rounded rectangle', 'corner_radius_mm': {'v': 5.9, 'c': 'drw', 'src': SRC9},
                       'outline_mm': [[0, 0], [W, 0], [W, D], [0, D]],
                       'extras': 'rear jacks 4.1 mm proud of the rear face; front knobs 7.6 mm proud of the front face'},
    'modules': [
        {'id': 'rear_strip', 'rect': [0.0, 0.0, W, 44.21], 'color': '#0c0c0d', 'r': 0, 'note': 'raised gloss black strip (drawn 6.9 mm higher by model/extra.js)'},
        {'id': 'groove_left', 'rect': [2.87, 2.86, 263.05, 42.65], 'color': '#252527', 'r': 2.0, 'note': 'Groove Circuit panel, dark grey'},
        {'id': 'groove_right', 'rect': [W - 263.05, 2.86, W - 2.87, 42.65], 'color': '#252527', 'r': 2.0},
        {'id': 'browse', 'rect': [264.72, 2.86, 446.64, 42.65], 'color': '#0b0b0c', 'r': 2.0, 'note': 'browse panel, gloss black'},
        {'id': 'deck_left', 'rect': [0.0, 53.59, 263.84, D], 'color': '#232326', 'r': 0, 'note': 'matte dark grey deck plate'},
        {'id': 'mixer', 'rect': [263.84, 53.59, 447.54, D], 'color': '#1c1c1e', 'r': 0, 'note': 'mixer plate, a shade darker'},
        {'id': 'deck_right', 'rect': [447.54, 53.59, W, D], 'color': '#232326', 'r': 0,
         'note': 'the right deck is the left deck moved 447.0 to 447.3 mm to the right (not mirrored)'}],
    'seams': [
        {'x': 263.84, 'y0': 54.6, 'y1': 362.5, 'width_mm': 0.8, 'c': 'drw'},
        {'x': 447.54, 'y0': 54.6, 'y1': 362.5, 'width_mm': 0.8, 'c': 'drw'},
        {'note': 'rear face: parting line at 33.2 mm near the ends rising to 46.6 mm over the middle 400 mm (drawing p.51); the base slopes in below 12.3 mm', 'c': 'drw', 'src': REAR}],
    'feet': {'count': 5, 'shape': 'rectangular rubber pads', 'size_mm': {'v': [40.0, 12.0], 'c': 'photo', 'src': CGI_FRONT,
             'note': 'length along x 40 mm from the front render (x 35.6 to 75.6, 335.8 to 375.6, 635.8 to 675.8); depth 12 mm estimated'},
             'height_mm': {'v': 2.0, 'c': 'photo', 'src': CGI_FRONT},
             'centres_mm': [{'x': 55.6, 'y': 24.0}, {'x': 655.8, 'y': 24.0}, {'x': 55.6, 'y': 341.0}, {'x': 655.8, 'y': 341.0}, {'x': 355.7, 'y': 182.4}],
             'conf': {'pos': 'est', 'tol_mm': {'pos': 10.0}}, 'src': CGI_FRONT + ' ; ' + REAR,
             'note': 'x from the front render and the rear drawing (feet at 56.2 / 655.2 mm, 40.1 mm long); the front render also shows a middle foot. '
                     'Depth positions are estimates: no underside view exists'},
    'underside': {'note': 'no underside photo or drawing found (raw/NOT-FOUND.md)', 'c': 'est'},
    'top_plate_finish': 'deck plates matte dark grey, mixer slightly darker; rear strip gloss black with dark grey Groove Circuit panels; legends white, '
                        'Groove Circuit title orange; grey sublabel boxes with dark text',
    'engine': {'body_color': '#141415', 'face_color': '#151516', 'top_color': '#232326', 'legend_color': LEG, 'legend_dim_color': DIM,
               'top_roughness': 0.62, 'body_roughness': 0.55},
}
dossier['materials'] = [
    {'part': 'case', 'material': {'v': 'plastic', 'c': 'est', 'src': None}, 'finish': 'black, satin', 'color': '#141415'},
    {'part': 'deck and mixer plates', 'material': {'v': 'not stated', 'c': 'est', 'src': None}, 'finish': 'matte dark grey', 'color': '#2b2b2e'},
    {'part': 'raised rear strip', 'material': {'v': 'not stated', 'c': 'est', 'src': None}, 'finish': 'gloss black (photo)', 'color': '#0c0c0d'},
    {'part': 'sloped face of the step', 'material': {'v': 'not stated', 'c': 'est', 'src': None}, 'finish': 'satin grey; light grey in the bonedo photo, dark in the top render',
     'color': '#5a5b5f', 'src': PHOTO},
    {'part': 'performance pads', 'material': {'v': 'rubber', 'c': 'est', 'src': None}, 'finish': 'dark grey with an LED line near the rear edge', 'color': KEYDARK},
    {'part': 'jog wheel', 'material': {'v': 'plastic, touch-sensitive top', 'c': 'est', 'src': PG_CMP}, 'finish': 'grey satin platter, dark rim with 24 finger pads, gloss black centre',
     'color': '#4a4a4d'},
    {'part': 'knobs', 'material': {'v': 'plastic; front knobs rubber', 'c': 'pub', 'src': SM + '#page=8'}, 'finish': 'black with a white line (GAIN: orange line)', 'color': '#1b1b1d'},
    {'part': 'fader caps', 'material': {'v': 'plastic', 'c': 'est', 'src': None}, 'finish': 'black with a white index line', 'color': '#1a1a1c'},
]
dossier['specs'] = {
    'software': dossier['identity']['software'],
    'decks': {'v': '4 (two per side, DECK buttons)', 'c': 'pub', 'src': PG}, 'channels': 4,
    'pads': {'v': '8 Performance Pads per side, above the jog; 8 hot cues', 'c': 'pub', 'src': PG},
    'pad_modes': {'v': 'rekordbox: Hot Cue, Stems, Beat Jump, Sampler, Keyboard, Pad FX, Beat Loop, Key Shift; Serato DJ Pro: Hot Cue, Stems, Beat Jump, Sampler, '
                       'Pitch Play, Pad FX, Auto Loop, Key Shift', 'c': 'pub', 'src': PG},
    'jog': {'v': '206 mm, static, touch detection electrostatic, LED jog display', 'c': 'pub', 'src': PG + ' ; ' + PG_CMP},
    'groove_circuit': {'v': 'Drum Swap (4 loops, banks A/B, single / multi), Drum Capture, Drum Roll (4), Drum Release lever; rekordbox for Mac/Windows. '
                              'Serato DJ Pro uses the section for Stem FX with the supplied overlay sheet', 'c': 'pub', 'src': PG + ' ; ' + MAN + '#page=33'},
    'effects': {'v': 'Beat FX (14 types on the select knob) with channel select 1-4, SP, MST; Sound Color FX per channel', 'c': 'pub', 'src': MAN + '#page=45'},
    'sampler': {'v': 'rekordbox 16 slots x 4 banks; Serato DJ Pro 8 slots x 4 banks', 'c': 'pub', 'src': PG},
    'audio': {'v': '20 Hz to 20 kHz (USB); S/N 104 dB (USB); THD 0.003 % (USB)', 'c': 'pub', 'src': PG},
    'audio_interface': {'v': '1 in / 2 out; 44.1k/48k, 24/16 bit (comparison page)', 'c': 'pub', 'src': PG_CMP},
    'inputs': {'v': 'MIC x1 (1/4 in TRS, with ATT. knob on the rear and LEVEL on the front)', 'c': 'pub', 'src': PG + ' ; ' + MAN + '#page=52'},
    'outputs': {'v': 'MASTER 1 (1/4 in TRS balanced), MASTER 2 (RCA), BOOTH (RCA), PHONES 1/4 in and 3.5 mm (front)', 'c': 'pub', 'src': PG},
    'usb': {'v': '2 x USB-C: one for power (USB PD), one for the computer / mobile device', 'c': 'pub', 'src': MAN + '#page=51'},
    'power': {'v': 'DC 9 V 3.0 A (USB PD adapter, not supplied) or DC 5 V 1.5 A USB bus power', 'c': 'pub', 'src': PG},
    'in_the_box': {'v': 'USB cable (C to C), overlay sheet (Serato), quick start guide, precautions for use, warranty (some regions)', 'c': 'pub', 'src': PG + ' ; ' + SM + '#page=16'},
    'faders': {'v': 'channel faders about 38.8 mm between end marks, crossfader 39.8 mm, tempo 60 mm scale (drawing; not published)', 'c': 'drw', 'src': SRC9},
}
io = []
for c in rear:
    io.append({'panel': 'rear', 'id': c['id'], 'type': c['style'].split(' ')[0] if c['type'] == 'socket' else c['type'], 'role': c['name'], 'count': 1})
for c in front:
    io.append({'panel': 'front', 'id': c['id'], 'type': c['style'].split(' ')[0] if c['type'] == 'socket' else c['type'], 'role': c['name'], 'count': 1})
dossier['io'] = io
dossier['top_panel'] = {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': prints,
                        'print_source': 'legends placed from the glyph outlines of the manual drawing (positions and cap heights) and the maker top render (colours); '
                                        'lines read from the vector paths; brand_mark zones left out'}
dossier['left_panel'] = left_panel
dossier['right_panel'] = right_panel
dossier['front_panel'] = {'face_mm': {'width': W, 'z0': 2.0, 'z1': TOP}, 'controls': front, 'prints': front_prints}
dossier['rear_panel'] = {'face_mm': {'width': W, 'z0': 2.0, 'z1': 56.2}, 'controls': rear, 'prints': rear_prints,
                         'note': 'the rear face rises to 56.2 mm (the raised strip); connectors sit 15.8 to 20.7 mm above the desk'}
dossier['internals'] = {
    'known': [
        'Service manual (maker, right-to-repair page): disassembly p.8-9 lists 29 top knobs + 5 slider knobs + 5 stoppers + 3 front knobs. '
        'Knob part numbers: A DAA1432 x3 (front, rubber), B DAA1496 x2 (GAIN, orange line), C DAA1497 x1 (browse selector), D DAA1495 x6 (TRIM, MASTER, BOOTH), '
        'E DAA1492 x13 (EQ, LEVEL/DEPTH), F DAA1494 x4 (COLOR), G DAA1493 x1 (BEAT FX SELECT), H DNK6769 x2 (tempo), I DAC3539 + DAC2685 + DNK6009 x5 (fader caps).',
        'Exterior parts list p.17 (marks 1-11) with the same numbers; packing p.16: USB cable DDE1158, quick start guide DRH1806, precautions DRH1807, overlay sheet DAH3463.',
        'Jog: static, electrostatic touch detection, LED jog display (maker comparison page).',
        'Power from USB PD (9 V 3 A) or bus power (5 V 1.5 A); two USB-C ports.'],
    'files': ['raw/internals/service-manual_p08_render.png', 'raw/internals/service-manual_p09_render.png', 'raw/internals/service-manual_p16_render.png',
              'raw/internals/service-manual_p17_render.png', SM],
    'not_found': 'no teardown photos, no PCB photos, no FCC internal photos (no radio); see raw/NOT-FOUND.md'}
dossier['models_3d'] = {'exact': None, 'nearest': [],
                        'searched': ['Sketchfab', 'GrabCAD', 'Thingiverse', 'CGTrader', 'TurboSquid (links and searches only, nothing downloaded or used)'],
                        'technique_refs': 'engine jog_wheel, performance_pad and fader parts; model/extra.js for the raised rear strip, the cone rim with finger pads, '
                                          'lit strips and rings, the selector boss, the beat indicator legends and the sloped base'}
dossier['reference_files'] = ref_files
dossier['reference_links'] = ref_links
dossier['gaps'] = [
    'No maker side view and no underside view: end faces and feet come from the front and rear renders and drawings; feet depth positions are estimates.',
    'Key, pad and fader cap heights are estimates (the front and rear render silhouettes only show the knobs, the jog and the lever).',
    'Fader lengths, pad size and the jog centre are not published (read from the drawing).',
    'Pad LED colours depend on the pad mode and software; the model shows the blue of the maker render.',
    'The LOAD keys print their deck number in red in the render; the model prints the whole key legend in one colour.',
    'The three-dot groups between the jog finger pads and the knob grip shapes are simplified.',
    'Serato overlay sheet (Stem FX labels for the Groove Circuit) not modelled.',
    'No teardown or PCB photos; internals are the service manual part lists only.',
    'No 3D model of this unit was used or found as a free download.']

out = os.path.join(ROOT, 'dossier.json')
json.dump(dossier, open(out, 'w'), indent=1, ensure_ascii=False)
from collections import Counter
print('controls', len(controls), Counter(c['section'] for c in controls), 'prints', len(prints), 'vector lines', nlines, 'rear', len(rear), 'front', len(front))
