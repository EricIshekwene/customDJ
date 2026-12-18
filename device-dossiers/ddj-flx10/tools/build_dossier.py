"""Build ddj-flx10/dossier.json (SCHEMA v1.1) from our measurements.

Top panel: the manual's vector drawing (DRI1822D page 10) read with tools/p10.py, scaled so the body width is the
published 716 mm (1.876276 mm per pt). Heights: the maker's orthographic front and rear renders (4.19 px per mm).
Rear and front I/O: the manual's rear and front drawings (pages 58 and 61) at the same width, checked on the renders.
usage (from the ddj-flx10 folder): python3 -I tools/build_dossier.py
"""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import p10  # noqa: E402

MAN = 'raw/manuals/DDJ-FLX10_DRI1822D_operating-instructions_en.pdf'
SRC10 = MAN + '#page=10'
PR_TOP = 'raw/photos-official/pressrender_black_ddj-flx10_prm_top_230209.png'
PR_FRONT = 'raw/photos-official/pressrender_black_ddj-flx10_prm_front_230209.png'
PR_REAR = 'raw/photos-official/pressrender_black_ddj-flx10_prm_rear_230209.png'
PG_BLACK = 'raw/pages/pioneerdj_product-page-black.txt'
PG_NEWS = 'raw/pages/pioneerdj_news-2023-launch.txt'
PG_CMP = 'raw/pages/pioneerdj_comparison-dj-controller.txt'
PG_WHITE = 'raw/pages/pioneerdj_product-page-white.txt'
W, D = 716.0, 390.68
TOP = 52.9
r2 = lambda v: round(v, 2)


def conf(pos='drw', size='drw', h='photo', tp=0.3, ts=0.3, th=1.5):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}


controls = []
prints = []


def C(id_, section, type_, name, ref, x, y, **kw):
    c = {'id': id_, 'section': section, 'type': type_, 'name': name, 'manual_ref': ref, 'x': r2(x), 'y': r2(y)}
    c.update(kw)
    c.setdefault('conf', conf())
    c['surface'] = 'top'
    c.setdefault('src', SRC10)
    controls.append(c)
    return c


def T(text, x, y, size=2.0, align='center', w=None, color=None, id_=None):
    w = w or max(4.0, len(text) * size * 0.62 + 1.0)
    x0 = x if align == 'left' else x - w if align == 'right' else x - w / 2
    p = {'kind': 'printed_text', 'rect': [r2(x0), r2(y - size * 0.75), r2(x0 + w), r2(y + size * 0.75)], 'text': text, 'text_size': size}
    if align != 'center': p['align'] = align
    if color: p['color'] = color
    if id_: p['id'] = id_
    prints.append(p)
    return p


# ------------------------------------------------------------------ colours (sampled on the maker top render)
LEG = '#e4e5e7'; DIM = '#a6a8ab'; BOX = '#929292'; BOXTXT = '#111111'
ORANGE = '#ff9a1e'; RED = '#ff3b30'; GREEN = '#21d04a'; BLUE = '#2f7dff'; WHITE = '#eef0f2'; TEAL = '#14e0b0'

# ------------------------------------------------------------------ the two decks
# Right deck = left deck moved right (not mirrored): +467.12 mm for the upper half, +466.90 mm for the lower half.
# Where the right deck was measured separately its own value is used (RX), otherwise the shift.
SHIFT_UP, SHIFT_LO = 467.12, 466.90
RX = {'drums': 486.17, 'vocal': 511.54, 'inst': 536.92, 'back': 679.68, 'view': 698.54, 'quantize': 679.68, 'slip': 698.54,
      'slip_reverse': 489.16, 'shift': 489.13, 'beat_jump_back': 490.98, 'beat_jump_fwd': 507.09, 'beat_sync': 668.88,
      'key_sync': 668.88, 'hot_cue': 538.98, 'pad_fx1': 563.27, 'beat_jump_mode': 587.56, 'sampler_mode': 611.86,
      'page_back': 631.88, 'page_fwd': 646.36, 'tempo': 691.62, 'jog': 591.42, 'browse': 689.13, 'loop_in': 486.12,
      'loop_out': 511.52, 'four_beat': 536.92, 'call_back': 615.23, 'call_fwd': 636.37, 'mp_back': 615.23, 'mp_fwd': 636.37,
      'link': 657.13, 'deck_select': 486.12, 'jog_feel': 696.18, 'cue': 499.03, 'play': 499.03, 'tempo_reset': 668.92}
PAD_X = [76.60, 108.58, 140.56, 172.54]; PAD_XR = [543.49, 575.47, 607.45, 639.43]; PAD_Y = [330.48, 362.59]
PAD_COL = ['#1694fe', '#39bb1c', '#a881eb', '#42c6de', '#42c6de', '#6e52ff', '#55e0f5', '#086ffd']


def deck(side):
    L = side == 'left'; sec = 'deck_' + side; decks = '1/3' if L else '2/4'
    X = (lambda k, x: x) if L else (lambda k, x: RX.get(k, x + (SHIFT_UP if x and False else 0)))

    def xr(k, x, y):
        if L: return x
        return RX[k] if k in RX else x + (SHIFT_UP if y < 200 else SHIFT_LO)
    key = dict(h=1.4, corner_r=0.8, shape='rounded_rect')
    hk = 1.4
    # browse section (part of each deck's upper right)
    C(f'{sec}.browse', sec, 'encoder', f'Rotary selector (browse, push to load), deck {decks}', 'browse 1', xr('browse', 222.01, 0), 23.57,
      dia=20.79, ring_dia=26.59, knurl_dia=23.63, h=12.1, shape='round', style='encoder_large knurled',
      sublabel='LOAD / •• INST. DOUBLES', sublabel_gap_mm=3.3,
      function='turn: move the cursor in the library; press: load the selected track to this deck',
      shift_fn='turn: zoom the waveform; press: Instant Doubles of the part set by the INST button',
      conf=conf(th=1.0), src=SRC10 + ' ; h from ' + PR_FRONT)
    for k, x, nm, lab, sub, fn in [('back', 212.56, 'BACK', 'BACK', 'PLAYLIST PALETTE', 'moves the cursor back a level; Shift: Playlist Palette'),
                                   ('view', 231.41, 'VIEW', 'VIEW', 'RELATED TRACKS', 'changes the browser view; Shift: Related Tracks')]:
        C(f'{sec}.{k}', sec, 'button', f'{nm} button', f'browse {2 if k == "back" else 3}', xr(k, x, 0), 50.74, w=13.68, d=5.67, hole={'w': 15.36, 'd': 7.36},
          style='framed', light=WHITE, cap_text=lab, sublabel=sub, function=fn, **key)
    # deck section
    parts = [
        ('drums', 19.06, 23.69, 'ACTIVE PART DRUMS', 30, 'DRUMS', '#1e8fd8', 'mutes / unmutes the Drums part (Stems)'),
        ('vocal', 44.44, 23.69, 'ACTIVE PART VOCAL', 31, 'VOCAL', TEAL, 'mutes / unmutes the Vocal part'),
        ('inst', 69.81, 23.69, 'ACTIVE PART INST', 32, 'INST', '#e2403a', 'mutes / unmutes the Inst part')]
    for k, x, y_, nm, ref, lab, col, fn in parts:
        C(f'{sec}.{k}', sec, 'button', f'{nm} button', f'deck {ref}', xr(k, x, 23.69), 23.69, w=17.59, d=5.67, hole={'w': 19.27, 'd': 7.36},
          style='lit_full', light=col, cap_text=lab, function=fn, shift_fn='Part Instant Doubles with the rotary selector', **key)
    C(f'{sec}.call_back', sec, 'button', 'CUE/LOOP CALL ◄ button', 'deck 1', xr('call_back', 148.07, 0), 23.73, dia=8.01, hole_dia=10.1, h=hk,
      shape='round', style='round_icon', light='#d8d8d8', cap_icon='arrow_left', cap_color='#2a2a2c', sublabel='MEMORY',
      function='calls the previous cue or loop point', shift_fn='saves a cue or loop point')
    C(f'{sec}.call_fwd', sec, 'button', 'CUE/LOOP CALL ► button', 'deck 2', xr('call_fwd', 169.22, 0), 23.73, dia=8.01, hole_dia=10.1, h=hk,
      shape='round', style='round_icon', light='#d8d8d8', cap_icon='arrow_right', cap_color='#2a2a2c', sublabel='DELETE',
      function='calls the next cue or loop point', shift_fn='deletes the cue or loop point')
    C(f'{sec}.mp_back', sec, 'button', 'MIX POINT SELECT ◄ button', 'deck 3', xr('mp_back', 148.07, 0), 50.59, dia=8.01, hole_dia=10.1, h=hk,
      shape='round', style='round_icon', light='#202022', cap_icon='arrow_left', cap_color='#c4c6c9', sublabel='EXIT',
      function='selects the mix point (Mix Point Link)', shift_fn='cancels the Mix Point Link setting')
    C(f'{sec}.mp_fwd', sec, 'button', 'MIX POINT SELECT ► button', 'deck 4', xr('mp_fwd', 169.22, 0), 50.59, dia=8.01, hole_dia=10.1, h=hk,
      shape='round', style='round_icon', light='#202022', cap_icon='arrow_right', cap_color='#c4c6c9', sublabel='DECK',
      function='selects the mix point', shift_fn='selects the deck to be mixed')
    C(f'{sec}.link', sec, 'button', 'MIX POINT LINK button', 'deck 5', xr('link', 189.97, 0), 50.59, dia=9.02, hole_dia=11.24, h=hk,
      shape='round', style='transport_small', light='#8fd11c', cap_text='LINK', sublabel='SILENT',
      function='opens the Mix Point Link screen on the jog display', shift_fn='silent cue')
    C(f'{sec}.loop_in', sec, 'button', 'LOOP IN / 1/2X button', 'deck 27', xr('loop_in', 19.01, 0), 50.59, dia=16.03, hole_dia=18.39, h=3.0,
      shape='round', style='round_lit', light='#ffad1f', label='IN • 1/2X', label_gap_mm=1.8, sublabel='IN ADJUST',
      function='sets the loop in point; during a loop halves its length', shift_fn='adjusts the loop in point with the jog',
      conf=conf(h='est', th=1.5))
    C(f'{sec}.loop_out', sec, 'button', 'LOOP OUT / 2X button', 'deck 28', xr('loop_out', 44.41, 0), 50.59, dia=16.03, hole_dia=18.39, h=3.0,
      shape='round', style='round_lit', light='#ffad1f', label='OUT • 2X', label_gap_mm=1.8, sublabel='OUT ADJUST / RELOOP',
      function='sets the loop out point; during a loop doubles its length', shift_fn='adjusts the loop out point / reloop',
      conf=conf(h='est', th=1.5))
    C(f'{sec}.four_beat', sec, 'button', '4 BEAT/EXIT button', 'deck 29', xr('four_beat', 69.82, 0), 50.59, dia=16.03, hole_dia=18.39, h=3.0,
      shape='round', style='transport', light='#ff9a1e', cap_text='4', label='4 BEAT / EXIT', label_gap_mm=1.8, sublabel='ACTIVE',
      function='starts a 4-beat auto loop; during a loop exits it', shift_fn='sets a called-up loop active or not',
      conf=conf(h='est', th=1.5))
    C(f'{sec}.slip_reverse', sec, 'button', 'SLIP REVERSE button', 'deck 26', xr('slip_reverse', 22.06, 0), 77.63, w=23.58, d=5.67,
      hole={'w': 25.27, 'd': 7.36}, style='framed', light=RED, cap_text='SLIP REVERSE', sublabel='REVERSE',
      function='reverse playback while held; normal playback resumes from where it would have been', shift_fn='reverse playback', **key)
    C(f'{sec}.quantize', sec, 'button', 'QUANTIZE button', 'deck 6', xr('quantize', 212.56, 0), 77.58, w=13.68, d=5.68,
      hole={'w': 15.36, 'd': 7.36}, style='framed', light=RED, cap_text='QUANTIZE', sublabel='WAKE UP',
      function='quantize on/off', shift_fn='wake-up function', **key)
    C(f'{sec}.slip', sec, 'button', 'SLIP button', 'deck 7', xr('slip', 231.42, 0), 77.58, w=13.68, d=5.68,
      hole={'w': 15.36, 'd': 7.36}, style='framed', light=RED, cap_text='SLIP', sublabel='VINYL',
      function='slip mode on/off', shift_fn='vinyl mode on/off (jog top scratch)', **key)
    C(f'{sec}.deck_select', sec, 'button', 'DECK SELECT button', 'deck 25', xr('deck_select', 19.01, 0), 108.55, dia=13.96, hole_dia=16.02,
      h=3.0, shape='round', style='round_icon', light=WHITE, cap_text='3/1' if L else '2/4', label='DECK SELECT', label_gap_mm=1.6,
      sublabel='DUAL', function=f'switches this side between deck {decks}', shift_fn='dual deck mode', conf=conf(h='est', th=1.5))
    C(f'{sec}.jog_feel', sec, 'knob', 'JOG FEEL knob', 'deck 8', xr('jog_feel', 229.06, 0), 108.52, dia=10.63, skirt_dia=15.94,
      knurl_dia=13.01, h=12.0, shape='round', style='knob_pointer knurled_skirt', label='JOG FEEL', label_gap_mm=2.8,
      side_label=['LIGHT', 'HEAVY'], scale={'dots': 9, 'gap_mm': 1.3}, function='adjusts the jog wheel load (weight)',
      conf=conf(h='photo', th=1.5), src=SRC10 + ' ; h from ' + PR_FRONT)
    # jog wheel with the On Jog Display
    jx = xr('jog', 124.18, 0); jy = 175.48
    C(f'{sec}.jog', sec, 'jog_wheel', f'Jog wheel with On Jog Display, deck {decks}', 'deck 24 / 23', jx, jy,
      dia=207.45, top_dia=166.68, platter_edge_dia=173.78, h=17.6, recess_dia=217.34, hub_dia=79.63, hub_color='#0e0e10',
      display_dia=66.72, display_shape={'w': 68.74, 'd': 49.83, 'note': 'round screen with flats top and bottom in the drawing (68.74 x 49.83 mm outline)'},
      display_accent='#ff6a2a' if L else '#2fa8ff', shape='round', style='jog_display_centre static_display',
      top_finish='satin', top_color='#0f0f11', rim_color='#242426',
      profile_rh=[[0, 17.6], [82.2, 17.6], [83.34, 17.0], [86.89, 13.0], [88.2, 10.0], [90.2, 7.8], [92.2, 5.8], [94.2, 3.9],
                  [96.2, 2.0], [98.2, 0.9], [103.72, 0.8], [103.72, 0]],
      profile_silhouette_rh=[[82.2, 17.0], [84.2, 14.5], [86.2, 12.9], [88.2, 10.9], [90.2, 8.8], [92.2, 6.9], [94.2, 5.0], [96.2, 2.8], [98.2, 1.4]],
      profile_note='profile_rh is the cone surface under the finger pads (r, height above the top face); profile_silhouette_rh is the outline '
                   'read on the front render, pads included (about 1.2 mm higher)',
      edge_ring={'inner_dia': 166.68, 'outer_dia': 173.78, 'bright_outer_dia': 170.6, 'color': '#d9dde2' if L else '#2fd8cf', 'lit': not L,
                 'note': 'multicoloured jog ring at the platter edge; the maker render shows it silver-white on the left deck and lit cyan on the right. '
                         'Only the upper 2 mm of the bevel is bright (166.7 to 170.6 mm on the top render, 17.6 to 16.2 mm high on the front render); '
                         'the lower part is dark gloss'},
      grips={'count': 24, 'radius_mm': 94.6, 'tangential_mm': 21.0, 'radial_mm': 13.5, 'raise_mm': 1.6, 'color': '#2c2c2f',
             'note': 'rounded-square finger pads on the sloped rim (drawing); 24 counted on the drawing and the top render'},
      touch='capacitive top (manual: touch the top to scratch in vinyl mode)', detection='mechanical (maker comparison page)',
      display={'kind': 'LCD, static (does not turn with the jog)', 'dia_mm': 66.72, 'src': PG_CMP + ' (JOG display: LCD, Static)'},
      centre_print={'ring_text': ['DECK', '3' if L else '2', '1' if L else '4', 'SYNC', 'BEAT SYNC', 'MASTER'],
                    'note': 'printed around the screen on the hub; not drawn by the engine'},
      profile='flat satin top (166.7 mm) at 17.6 mm, a bevel ring (166.7 to 173.8 mm, the upper 2 mm bright) at the edge, then a 45 degree cone rim with 24 '
              'finger pads down to a low 207.5 mm skirt; sits in a 217.3 mm recess',
      function='turn the rim: pitch bend; top: scratch (vinyl mode) or search', shift_fn='fast search',
      conf={'pos': 'drw', 'size': 'drw', 'h': 'photo', 'tol_mm': {'pos': 0.3, 'size': 0.5, 'h': 0.6}},
      src=SRC10 + ' ; heights from ' + PR_FRONT + ' ; jog 206 mm published in ' + PG_CMP)
    prints.append({'id': f'{sec}.grid_adjust_arc', 'kind': 'printed_arc', 'centre': [r2(jx), jy], 'r': 111.0, 'from_deg': -146, 'to_deg': -108,
                   'color': LEG, 'note': 'GRID ADJUST / SLIDE, an arc with arrows at the upper left of the jog'})
    T('GRID ADJUST / SLIDE', jx - 56.5, 89.0, 1.8, w=26)
    # transport and lower deck
    C(f'{sec}.shift', sec, 'button', 'SHIFT button', 'deck 22', xr('shift', 22.23, 0), 249.94, w=14.34, d=5.21, hole={'w': 16.02, 'd': 6.89},
      style='framed', light='#1a1a1a', cap_color='#9a9a9a', cap_text='SHIFT', cap_text_lit=True, label='•• DIGI MARKER ON/OFF',
      label_gap_mm=2.2, function='hold for the second function of other controls', shift_fn='(with ••) Digi Marker on/off', **key)
    for k, x, ic, nm in [('beat_jump_back', 24.09, 'arrow_left', '◄'), ('beat_jump_fwd', 40.20, 'arrow_right', '►')]:
        C(f'{sec}.{k}', sec, 'button', f'4 BEAT JUMP {nm} button', 'deck 21', xr(k, x, 276.84), 276.84, w=11.60, d=11.35, h=hk,
          corner_r=1.0, shape='rounded_rect', style='rubber_icon', light='#bcbcbc', cap_color='#262628', cap_icon=ic,
          function='jumps 4 beats back' if 'back' in k else 'jumps 4 beats forward', shift_fn='16 beat jump; (•) search')
    C(f'{sec}.cue', sec, 'button', 'CUE button', 'deck 20', xr('cue', 32.13, 0), 312.59, dia=31.05, hole_dia=35.63, h=6.9,
      shape='round', style='transport', light='#ff8a10', cap_text='CUE', cap_text_lit=False, lit_ring={'inner_dia': 31.05, 'outer_dia': 35.63},
      cap={'dia': 27.03, 'finish': 'dark spun-metal look'}, function='cue; returns to the cue point',
      conf=conf(h='photo', th=1.0), src=SRC10 + ' ; h from ' + PR_FRONT)
    C(f'{sec}.play', sec, 'button', 'PLAY/PAUSE button', 'deck 19', xr('play', 32.13, 0), 358.37, dia=31.05, hole_dia=35.63, h=6.9,
      shape='round', style='transport', light='#10d03a', cap_text='►/II', cap_text_lit=False, label='PLAY / PAUSE', label_gap_mm=1.4,
      lit_ring={'inner_dia': 31.05, 'outer_dia': 35.63}, cap={'dia': 27.03, 'finish': 'dark spun-metal look'},
      function='plays / pauses the track', conf=conf(h='photo', th=1.0), src=SRC10 + ' ; h from ' + PR_FRONT)
    for k, x, ref, lab, sub in [('hot_cue', 72.08, 13, 'HOT CUE', 'KEYBOARD'), ('pad_fx1', 96.37, 14, 'PAD FX1', 'PAD FX 2'),
                                ('beat_jump_mode', 120.67, 15, 'BEAT JUMP', 'BEAT LOOP'), ('sampler_mode', 144.96, 16, 'SAMPLER', 'KEY SHIFT')]:
        C(f'{sec}.{k}', sec, 'button', f'{lab} mode button', f'deck {ref}', xr(k, x, 301.3), 301.30, w=17.74, d=5.57, hole={'w': 19.54, 'd': 7.36},
          style='framed', light=ORANGE, cap_text=lab, sublabel=sub, function=f'pad mode {lab}', shift_fn=f'pad mode {sub}', **key)
    for k, x, ic, nm in [('page_back', 164.99, 'arrow_left', '◄'), ('page_fwd', 179.47, 'arrow_right', '►')]:
        C(f'{sec}.{k}', sec, 'button', f'PAGE {nm} button', 'deck 17', xr(k, x, 301.3), 301.30, w=9.38, d=5.57, hole={'w': 11.18, 'd': 7.36},
          style='framed_icon', light=RED, cap_icon=ic, function='changes the pad page', shift_fn='display mode / (−) pad info', **key)
    n = 0
    for j, y in enumerate(PAD_Y):
        for i in range(4):
            n += 1
            C(f'{sec}.pad{n}', sec, 'performance_pad', f'Performance pad {n}', 'deck 18', (PAD_X if L else PAD_XR)[i], y,
              w=27.11, d=27.14, h=1.8, corner_r=1.6, top={'w': 23.5, 'd': 23.5, 'color': '#0c0c0d'}, shape='rounded_rect',
              style='pad_rgb edge_lit', light='RGB', photo_color=PAD_COL[n - 1],
              material='back-lit rubber (maker: 8 back-lit rubber Performance Pads per deck)',
              function=f'pad {n}: hot cue, pad FX, beat jump, sampler, keyboard, beat loop or key shift by mode',
              conf=conf(h='photo', th=0.4), src=SRC10 + ' ; h from ' + PR_FRONT + ' (pad sides 1.8 mm proud)')
    C(f'{sec}.beat_sync', sec, 'button', 'BEAT SYNC button', 'deck 9', xr('beat_sync', 201.99, 0), 283.72, w=12.36, d=7.63,
      hole={'w': 14.04, 'd': 9.32}, style='framed', light=WHITE, cap_text='BEAT\nSYNC', label='− SYNC RATE', label_gap_mm=2.2,
      sublabel='MASTER', function='beat sync on/off', shift_fn='sets the deck as master; (−) sync rate', **key)
    C(f'{sec}.tempo_reset', sec, 'button', 'TEMPO RESET button', 'deck 12', xr('tempo_reset', 202.01, 0), 315.19, dia=8.99, hole_dia=12.16,
      h=2.0, shape='round', style='transport_small', light='#7ad61c', cap_text='•', centre_led_dia=2.33, label='TEMPO RESET', label_gap_mm=3.0,
      sublabel='TEMPO RANGE', function='plays at the original tempo regardless of the slider', shift_fn='tempo range ±6/10/16 % / WIDE',
      conf=conf(h='est', th=1.0))
    C(f'{sec}.key_sync', sec, 'button', 'KEY SYNC button', 'deck 11', xr('key_sync', 201.99, 0), 346.59, w=12.36, d=7.63,
      hole={'w': 14.04, 'd': 9.32}, style='framed', light=BLUE, cap_text='KEY\nSYNC', label='− MASTER TEMPO', label_gap_mm=2.2,
      sublabel='KEY RESET', function='key sync on/off', shift_fn='key reset; (−) master tempo', **key)
    tx = xr('tempo', 224.67, 315.05)
    C(f'{sec}.tempo', sec, 'pitch_fader', 'TEMPO slider', 'deck 10', tx, 315.05,
      slot={'x': r2(tx), 'y0': 261.94, 'y1': 368.17, 'w': 1.94}, travel_mm=100, cap={'w': 17.96, 'd': 19.72, 'h': 12.0, 'color': '#1b1b1d',
      'line_color': '#d8dadd', 'finish': 'black, stepped top, silver index line'}, h=12.0,
      surround={'outer': {'w': 24.59, 'd': 128.65}, 'inner': {'w': 20.70, 'd': 124.76}, 'note': 'dark recessed surround with a light edge'},
      scale={'x0': r2(tx - 8.98), 'x1': r2(tx + 8.98), 'y0': 264.98, 'y1': 364.77, 'tick_count': 51, 'major_every_mm': 10,
             'printed': 'full-width lines across the slot, drawn as printed lines'},
      orientation='vertical', shape='slot', style='pitch_long', label=None,
      function='tempo; range set with Shift + TEMPO RESET', notes='travel about 100 mm from the printed scale (not published)',
      conf={'pos': 'drw', 'size': 'drw', 'h': 'est', 'tol_mm': {'pos': 0.3, 'size': 0.4, 'h': 2.0}})
    controls[-1].pop('label')
    prints.append({'id': f'{sec}.tempo_surround', 'kind': 'recess', 'rect': [r2(tx - 12.3), 250.73, r2(tx + 12.3), 379.38], 'r': 2.5, 'color': '#0d0d0e'})
    prints.append({'id': f'{sec}.tempo_surround_edge', 'kind': 'printed_frame', 'rect': [r2(tx - 12.3), 250.73, r2(tx + 12.3), 379.38], 'r': 2.5,
                   'color': '#4a4b4e', 'line_mm': 0.5})
    T('TEMPO', tx, 376.8, 2.2)
    bx = xr('beat_jump_back', 32.14, 276.82)
    prints.append({'id': f'{sec}.beat_jump_frame', 'kind': 'recess', 'rect': [r2(bx - 15.43), 269.45, r2(bx + 15.43), 284.19], 'r': 1.5, 'color': '#0a0a0b'})
    prints.append({'id': f'{sec}.beat_jump_frame_edge', 'kind': 'printed_frame', 'rect': [r2(bx - 15.43), 269.45, r2(bx + 15.43), 284.19], 'r': 1.5,
                   'color': '#3c3d40', 'line_mm': 0.45})
    s = 0 if L else SHIFT_UP
    sl = 0 if L else SHIFT_LO
    # group legends of the deck
    T('ACTIVE PART', 91.4 + s, 23.7, 2.1, align='left')
    T('LOOP', 91.4 + s, 50.7, 2.1, align='left')
    T('CALL', 158.7 + s, 20.6, 2.0)
    T('CUE/LOOP', 180.2 + s, 23.7, 2.1, align='left')
    T('MIX POINT', 158.9 + s, 41.95, 2.0)
    T('SELECT', 158.8 + s, 46.76, 1.9)
    T('− TAG TRACK', 231.5 + s, 44.46, 1.8)
    T('PAD MODE', 108.4 + sl, 293.28, 2.0)
    T('PAGE', 172.2 + sl, 293.28, 2.0)
    T('• 4 BEAT JUMP / − SEARCH', 32.1 + sl, 266.9, 1.8)
    T('− PAD INFO', 172.3 + sl, 312.8, 1.7)
    if L:
        prints.append({'id': 'deck_left.power_mark', 'kind': 'printed_icon', 'icon': 'power', 'rect': [78.96, 7.49, 82.96, 11.49], 'color': LEG,
                       'note': 'power symbol over the rear power switch'})
        prints.append({'kind': 'printed_line', 'rect': [80.71, 4.35, 81.21, 5.86], 'color': LEG})
        T('MIC', 124.4, 9.53, 2.0)
        prints.append({'kind': 'printed_line', 'rect': [124.12, 4.84, 124.62, 6.78], 'color': LEG})


deck('left'); deck('right')

# ------------------------------------------------------------------ mixer
STRIP = [303.97, 339.91, 375.85, 411.79]; CH = ['3', '1', '2', '4']
for i, (sx, ch) in enumerate(zip(STRIP, CH)):
    sec = 'mixer'
    ph = ch in '34'
    C(f'mixer.input_ch{ch}', sec, 'switch', f'Input select switch, channel {ch} (A / {"PHONO/LINE" if ph else "LINE"} / B)', f'mixer {1 if ph else 2}',
      sx, 33.93, w=8.41, d=5.21, h=3.5, frame={'w': 17.81, 'd': 8.09}, positions=3, position=1, shape='slide', orientation='horizontal',
      style='slide_lever_3pos', function='A: computer USB A, centre: rear PHONO/LINE or LINE input, B: computer USB B',
      conf=conf(h='est', th=1.5))
    prints.append({'kind': 'recess', 'rect': [r2(sx - 8.9), 29.88, r2(sx + 8.9), 37.98], 'r': 1.0, 'color': '#050506'})
    prints.append({'kind': 'printed_frame', 'rect': [r2(sx - 8.9), 29.88, r2(sx + 8.9), 37.98], 'r': 1.0, 'color': '#55575a', 'line_mm': 0.4})
    if ph:
        T('PHONO/', sx, 22.7, 1.8); T('LINE', sx, 25.7, 1.8)
    else:
        T('LINE', sx, 25.7, 1.8)
    T('A', sx - 9.0, 25.7, 1.8); T('B', sx + 12.2, 25.7, 1.8)
    for k, y, ref, lab, lo, hi, fn in [('trim', 55.47, 7, 'TRIM', '−∞', '+9', 'channel input gain'),
                                       ('hi', 85.04, 9, 'HI', '−26', '+6', 'EQ high, −26 to +6 dB at 20 kHz'),
                                       ('mid', 115.50, 9, 'MID', '−26', '+6', 'EQ mid, −26 to +6 dB at 1 kHz'),
                                       ('low', 145.95, 9, 'LOW', '−26', '+6', 'EQ low, −26 to +6 dB at 20 Hz')]:
        C(f'mixer.{k}_ch{ch}', sec, 'knob', f'{lab} knob, channel {ch}', f'mixer {ref}', sx, y, dia=13.78, skirt_dia=15.92, h=19.8,
          shape='round', style='knob_pointer', label=lab, label_gap_mm=4.7, scale={'dots': 11, 'gap_mm': 1.7},
          function=fn, conf=conf(h='photo', th=1.5), src=SRC10 + ' ; h from ' + PR_FRONT)
        T(lo, sx - 6.9, y + 11.3, 1.8); T(hi, sx + 7.3, y + 11.3, 1.8)
    mx = sx - 14.45
    C(f'mixer.meter_ch{ch}', sec, 'led_meter', f'Channel level indicator, channel {ch}', 'mixer 8', mx, 101.44,
      leds={'count': 18, 'pitch': 3.80, 'y0': 69.16, 'shape': 'rect', 'w': 1.40, 'd': 2.59, 'dia': 1.4,
            'colors': ['#f42a20'] * 2 + ['#ffa515'] * 8 + ['#cdfe14'] * 8, 'lit': 12,
            'groups': 'pairs: 3.09 mm apart within a pair, 7.68 mm from pair to pair (the engine spaces them evenly at 3.80 mm)'},
      orientation='vertical', style='led_column', function='pre-fader channel level', conf=conf(h='est', th=0.5))
    C(f'mixer.color_ch{ch}', sec, 'knob', f'COLOR knob (Sound Color FX), channel {ch}', 'fx 10', sx, 184.16, dia=12.53, skirt_dia=14.88,
      h=19.8, shape='round', style='knob_pointer', label='COLOR', label_gap_mm=4.2, side_label=None,
      function='Sound Color FX parameter for this channel', conf=conf(h='est', th=2.0))
    controls[-1].pop('side_label')
    prints.append({'kind': 'printed_arc', 'centre': [sx, 184.16], 'r': 9.4, 'from_deg': 128, 'to_deg': 412, 'line_mm': 1.0, 'color': LEG,
                   'note': 'thick LOW-HI arc around the COLOR knob'})
    T('LOW', sx - 9.4, 193.8, 1.8); T('HI', sx + 9.4, 193.8, 1.8)
    C(f'mixer.cue_ch{ch}', sec, 'button', f'Headphones CUE button, channel {ch}', 'mixer 11', sx, 222.73, w=17.97, d=5.67,
      hole={'w': 19.65, 'd': 7.36}, h=1.4, corner_r=0.8, shape='rounded_rect', style='framed', light=ORANGE, cap_text='CUE',
      channel_number=ch, legend_mm=3.4, sublabel='PART ISO', function='sends the channel to the headphones',
      shift_fn='EQ / Part ISO mode', conf=conf(h='est', th=1.0))
    C(f'mixer.beatfx_ind_ch{ch}', sec, 'led_meter', f'BEAT FX indicator, channel {ch}', 'fx 9', sx - 6.93, 238.26,
      leds={'count': 1, 'pitch': 1, 'shape': 'rect', 'w': 3.99, 'd': 1.80, 'dia': 1.8, 'colors': ['#2a86ff'], 'lit': 1},
      style='indicator', function='lights when Beat FX is applied to this channel', conf=conf(h='est', th=0.5))
    T('BEAT FX', sx + 3.4, 238.26, 1.8)
    C(f'mixer.fader_ch{ch}', sec, 'channel_fader', f'Channel fader, channel {ch}', 'mixer 12', sx, 280.06,
      slot={'x': sx, 'y0': 256.87, 'y1': 303.26, 'w': 3.38}, travel_mm=44.4,
      cap={'w': 20.84, 'd': 9.23, 'h': 16.0, 'color': '#1a1a1c', 'line_color': '#f0f0f0', 'finish': 'black, white index line across'},
      h=16.0, scale={'x0': r2(sx - 11.9), 'x1': r2(sx + 11.9), 'y0': 257.81, 'y1': 301.72, 'tick_count': 11,
                     'printed': 'ticks left and right of the slot drawn as printed lines; numbers 10 to 0 between the strips'},
      orientation='vertical', shape='slot', style='channel_fader', function='channel volume',
      notes='cap drawn at the bottom of travel in the manual, at mid travel in the maker render; modelled at mid travel',
      conf={'pos': 'drw', 'size': 'drw', 'h': 'photo', 'tol_mm': {'pos': 0.3, 'size': 0.3, 'h': 1.5}})
    C(f'mixer.xf_assign_ch{ch}', sec, 'switch', f'Crossfader assign switch, channel {ch}', 'mixer 13', sx, 330.01, w=5.31, d=6.34, h=3.5,
      frame={'w': 22.79, 'd': 14.83}, lever_slot={'w': 13.96, 'd': 7.74}, positions=3, position=1, shape='slide', orientation='horizontal',
      style='slide_lever_3pos', function='assigns the channel to side A, through, or B of the crossfader', conf=conf(h='est', th=1.5))
    prints.append({'kind': 'recess', 'rect': [r2(sx - 11.4), 322.6, r2(sx + 11.4), 337.43], 'r': 2.0, 'color': '#050506'})
    prints.append({'kind': 'printed_frame', 'rect': [r2(sx - 11.4), 322.6, r2(sx + 11.4), 337.43], 'r': 2.0, 'color': '#55575a', 'line_mm': 0.45})
    T('A', sx - 7.3, 317.0, 1.8); T('THRU', sx, 317.0, 1.8); T('B', sx + 7.3, 317.0, 1.8)
    T(ch, sx, 208.5, 3.2)
for xn in [321.9, 357.85, 393.8]:
    for i, v in enumerate(range(10, -1, -1)):
        T(str(v), xn, 257.81 + i * 4.39, 1.6)
# mic column
for k, y, ref, lab, lo, hi in [('mic1_level', 48.90, 23, 'MIC 1', '−∞', '0'), ('mic2_level', 71.45, 22, 'MIC 2', '−∞', '0'),
                               ('mic_hi', 94.06, 21, 'HI', '−12', '+12'), ('mic_low', 116.73, 21, 'LOW', '−12', '+12')]:
    C(f'mixer.{k}', 'mixer', 'knob', f'{"MIC EQ " if "level" not in k else ""}{lab}{" LEVEL" if "level" in k else ""} knob', f'mixer {ref}',
      266.03, y, dia=10.95, skirt_dia=13.77, h=17.1, shape='round', style='knob_pointer', label=lab, label_gap_mm=2.5,
      scale={'dots': 11, 'gap_mm': 1.4}, function='microphone level' if 'level' in k else 'microphone EQ ±12 dB',
      conf=conf(h='photo', th=1.5), src=SRC10 + ' ; h from ' + PR_FRONT)
    T(lo, 266.03 - 6.6, y + 9.4, 1.8); T(hi, 266.03 + 6.6, y + 9.4, 1.8)
T('MIC', 266.0, 27.2, 2.6); T('LEVEL', 279.4, 60.5, 1.9); T('EQ', 280.3, 105.8, 2.1)
C('mixer.mic_indicator', 'mixer', 'led_meter', 'MIC indicator', 'mixer 20', 266.07, 133.41,
  leds={'count': 1, 'pitch': 1, 'shape': 'rect', 'w': 4.84, 'd': 1.45, 'dia': 1.45, 'colors': ['#f42a20'], 'lit': 1},
  style='indicator', function='lights while the microphone is on; flashes in talkover', conf=conf(h='est', th=0.5))
C('mixer.mic_switch', 'mixer', 'switch', 'MIC OFF / ON / TALKOVER switch', 'mixer 19', 266.02, 145.36, w=4.2, d=5.21, h=3.5,
  frame={'w': 17.81, 'd': 8.09}, lever={'w': 14.56, 'd': 5.21}, positions=3, position=0, shape='slide', orientation='horizontal',
  style='slide_lever_3pos', function='microphone off, on, or talkover', conf=conf(h='est', th=1.5))
prints.append({'kind': 'recess', 'rect': [257.12, 141.32, 274.92, 149.40], 'r': 1.0, 'color': '#050506'})
prints.append({'kind': 'printed_frame', 'rect': [257.12, 141.32, 274.92, 149.40], 'r': 1.0, 'color': '#55575a', 'line_mm': 0.4})
T('OFF', 257.2, 137.2, 1.8); T('ON', 266.4, 137.2, 1.8); T('TALKOVER', 275.5, 137.2, 1.7)
# sound color fx keys
for i, (x, y, lab) in enumerate([(258.18, 167.64, 'SPACE'), (273.87, 167.64, 'D.ECHO'), (258.18, 184.27, 'CRUSH'), (273.87, 184.27, 'PITCH'),
                                 (258.18, 200.91, 'NOISE'), (273.87, 200.91, 'FILTER')]):
    C(f'mixer.scfx_{lab.lower().replace(".", "")}', 'mixer', 'button', f'SOUND COLOR FX {lab} button', 'fx 11', x, y, w=9.19, d=5.68,
      hole={'w': 10.87, 'd': 7.36}, h=1.4, corner_r=0.8, shape='rounded_rect', style='framed', light=WHITE, cap_text=lab,
      function=f'Sound Color FX {lab} on/off', conf=conf(h='est', th=1.0))
T('SOUND COLOR FX', 266.0, 158.8, 2.0)
C('mixer.sampler_cue', 'mixer', 'button', 'SAMPLER CUE button', 'mixer 18', 265.99, 222.73, w=17.97, d=5.67, hole={'w': 19.65, 'd': 7.36},
  h=1.4, corner_r=0.8, shape='rounded_rect', style='framed', light=ORANGE, cap_text='CUE', label='SAMPLER', legend_mm=2.4, label_gap_mm=6.2,
  function='sampler sound to the headphones', conf=conf(h='est', th=1.0))
for k, y, ref, nm, lab, lo, hi in [('sampler_vol', 250.00, 17, 'SAMPLER VOL knob', 'SAMPLER VOL', '−∞', '0'),
                                   ('hp_mix', 297.17, 16, 'HEADPHONES MIX knob', 'MIX', 'CUE', 'MASTER'),
                                   ('hp_level', 328.49, 15, 'HEADPHONES LEVEL knob', 'LEVEL', '−∞', '0')]:
    C(f'mixer.{k}', 'mixer', 'knob', nm, f'mixer {ref}', 266.02, y, dia=13.78, skirt_dia=15.92, h=17.1, shape='round', style='knob_pointer',
      label=lab, label_gap_mm=3.9 if k != 'sampler_vol' else 3.3, scale={'dots': 11, 'gap_mm': 1.6} if k != 'sampler_vol' else None,
      function={'sampler_vol': 'sampler volume', 'hp_mix': 'headphone balance between cue and master', 'hp_level': 'headphone volume'}[k],
      conf=conf(h='photo', th=1.5), src=SRC10 + ' ; h from ' + PR_FRONT)
    if controls[-1]['scale'] is None: controls[-1].pop('scale')
    T(lo, 266.02 - 8.0, y + 10.0 if k != 'hp_mix' else y + 10.1, 1.8); T(hi, 266.02 + 8.0 if k != 'hp_mix' else 274.0, y + 10.0, 1.8)
prints.append({'kind': 'printed_arc', 'centre': [266.02, 250.0], 'r': 9.6, 'from_deg': -80, 'to_deg': 45, 'line_mm': 1.2, 'color': LEG,
               'note': 'thick arc on the right of SAMPLER VOL, widening toward full volume'})
T('HEADPHONES', 266.7, 277.3, 2.3)
# master section
C('mixer.master_level', 'mixer', 'knob', 'MASTER LEVEL knob', 'mixer 3', 449.65, 23.98, dia=13.78, skirt_dia=15.92, h=20.3, shape='round',
  style='knob_pointer', label='LEVEL', label_gap_mm=4.4, scale={'dots': 11, 'gap_mm': 1.6}, function='master output level',
  conf=conf(h='photo', th=1.5), src=SRC10 + ' ; h from ' + PR_FRONT)
T('MASTER', 449.7, 7.38, 2.6); T('0dB', 461.7, 18.2, 1.6); T('−∞', 440.7, 33.5, 1.8); T('+5dB', 459.2, 33.5, 1.6)
C('mixer.booth_level', 'mixer', 'knob', 'BOOTH LEVEL knob', 'mixer 4', 449.65, 49.32, dia=13.78, skirt_dia=15.92, h=20.3, shape='round',
  style='knob_pointer', label='BOOTH LEVEL', label_gap_mm=4.1, scale={'dots': 11, 'gap_mm': 1.6}, function='booth output level',
  conf=conf(h='photo', th=1.5), src=SRC10 + ' ; h from ' + PR_FRONT)
T('−∞', 440.7, 59.8, 1.8); T('0', 456.7, 59.8, 1.8)
C('mixer.clip', 'mixer', 'led_meter', 'CLIP indicator (lit legend)', 'mixer 5', 449.7, 63.72,
  leds={'count': 1, 'pitch': 1, 'shape': 'rect', 'w': 6.2, 'd': 1.6, 'dia': 1.6, 'colors': ['#f42a20'], 'lit': 1},
  style='indicator lit_legend', cap_text='CLIP', function='flashes when the master output is too loud', conf=conf(h='est', th=0.5))
C('mixer.master_meter', 'mixer', 'led_meter', 'Master level indicator (L / R)', 'mixer 6', 449.68, 101.44,
  leds={'count': 18, 'pitch': 3.80, 'y0': 69.16, 'shape': 'rect', 'w': 1.40, 'd': 2.59, 'dia': 1.4, 'columns': [441.70, 457.66],
        'colors': ['#f42a20'] * 2 + ['#ffa515'] * 8 + ['#cdfe14'] * 8, 'lit': 12,
        'groups': 'pairs, as the channel meters'},
  orientation='vertical', style='led_column_stereo', function='master output level', conf=conf(h='est', th=0.5))
for i, v in enumerate(['12', '9', '6', '3', '0', '−3', '−6', '−15', '−24']):
    T(v, 449.8, 70.8 + i * 7.68, 1.7)
T('L', 441.7, 138.2, 1.8); T('dB', 449.8, 138.2, 1.8); T('R', 457.7, 138.2, 1.8)
C('mixer.master_cue', 'mixer', 'button', 'Headphones CUE button (master)', 'mixer 10', 449.60, 146.60, w=17.97, d=5.67,
  hole={'w': 19.65, 'd': 7.36}, h=1.4, corner_r=0.8, shape='rounded_rect', style='framed', light=ORANGE, cap_text='CUE',
  function='master sound to the headphones', conf=conf(h='est', th=1.0))
# effects (right column)
T('FX PART SELECT', 449.7, 158.8, 2.0)
FXC = (449.67, 183.3)
for k, ang, lab, col, w_, d_, x, y in [('vocal', -90, 'VOCAL', TEAL, 18.45, 9.40, 449.65, 170.84),
                                        ('drums', 146, 'DRUMS', '#1e8fff', 13.10, 16.00, 439.01, 190.61),
                                        ('inst', 34, 'INST', '#e8443a', 13.10, 16.00, 460.34, 190.61)]:
    C(f'fx.part_{k}', 'fx', 'button', f'FX PART SELECT {lab} button', 'fx 1', x, y, w=w_, d=d_, h=1.6, shape='ring_sector',
      sector={'cx': FXC[0], 'cy': FXC[1], 'r0': 9.2, 'r1': 17.2, 'mid_deg': ang, 'span_deg': 64,
              'note': 'angles in top-view degrees, 0 = +x, clockwise (y toward the DJ)'},
      style='lit_full sector', light=col, cap_text=lab, function=f'applies Beat FX to the {lab.lower()} part',
      conf={'pos': 'drw', 'size': 'drw', 'h': 'est', 'tol_mm': {'pos': 0.4, 'size': 0.5, 'h': 1.0}})
prints.append({'id': 'fx.part_select_rings', 'kind': 'recess_ring', 'centre': list(FXC), 'r0': 17.4, 'r1': 18.2, 'color': '#3a3b3e',
               'note': 'printed rings between the three part buttons (three thin concentric arcs in the drawing)'})
prints.append({'id': 'fx.part_select_icon', 'kind': 'brand_mark', 'centre': list(FXC), 'r': 5.5, 'note': 'stems logo in the middle of the ring: not drawn'})
T('BEAT FX', 449.7, 214.7, 2.6)
C('fx.display', 'fx', 'display', 'Effects section display', 'fx 2', 448.90, 229.74, w=32.43, d=12.47,
  screen={'x': 449.45, 'y': 229.60, 'w': 29.94, 'd': 11.15}, style='oled', accent='#e8e8e8',
  function='effect name, beat value, BPM and channel', conf=conf(h='est', th=0.5))
T('BEAT', 449.7, 240.8, 2.0)
for k, x, ic, sub, ref in [('beat_back', 442.44, 'arrow_left', 'AUTO', 3), ('beat_fwd', 456.72, 'arrow_right', 'TAP', 4)]:
    C(f'fx.{k}', 'fx', 'button', f'BEAT {"◄" if "back" in k else "►"} button', f'fx {ref}', x, 250.10, w=9.23, d=6.08,
      hole={'w': 10.91, 'd': 7.76}, h=1.4, corner_r=0.8, shape='rounded_rect', style='framed_icon', light=WHITE, cap_icon=ic, sublabel=sub,
      function='halves the effect beat' if 'back' in k else 'doubles the effect beat',
      shift_fn='auto BPM' if 'back' in k else 'tap tempo', conf=conf(h='est', th=1.0))
C('fx.beat_fx_select', 'fx', 'rotary_switch', 'BEAT FX select knob', 'fx 5', 449.64, 274.92, dia=16.23, skirt_dia=18.36, h=17.0,
  shape='round', style='selector_pointer smooth', function='selects the Beat FX', positions=14, conf=conf(h='est', th=2.0))
for t_, x, y in [('ENIGMA JET', 443.3, 262.7), ('FLANGER', 456.3, 262.7), ('TRANS', 440.2, 265.7), ('PHASER', 458.7, 265.7),
                 ('REVERB', 438.3, 269.0), ('STRETCH', 461.2, 269.0), ('SPIRAL', 436.8, 272.2), ('SLIP ROLL', 462.3, 272.2),
                 ('MT DELAY', 437.0, 275.7), ('ROLL', 461.2, 275.7), ('ECHO', 439.3, 278.8), ('MOBIUS ↗', 461.7, 278.8),
                 ('LOW CUT', 440.3, 282.2), ('ECHO', 440.3, 284.5), ('MOBIUS ↘', 458.8, 282.2)]:
    T(t_, x, y, 1.3)
C('fx.beat_fx_ch', 'fx', 'rotary_switch', 'BEAT FX CH select knob', 'fx 6', 449.64, 306.57, dia=15.77, skirt_dia=17.84, h=17.0,
  shape='round', style='selector_pointer smooth', positions=7, function='channel for Beat FX: 3, 1, 2, 4, MIC, SP (sampler), MST (master)',
  conf=conf(h='est', th=2.0))
for t_, x, y in [('3', 442.3, 297.3), ('1', 447.0, 294.8), ('2', 452.3, 294.8), ('4', 457.0, 297.3), ('MIC', 438.5, 303.2),
                 ('SP', 438.7, 307.7), ('MST', 461.7, 303.2)]:
    T(t_, x, y, 1.8)
C('fx.level_depth', 'fx', 'knob', 'BEAT FX LEVEL/DEPTH knob', 'fx 7', 449.66, 337.95, dia=13.78, skirt_dia=15.92, h=20.3, shape='round',
  style='knob_pointer', label='LEVEL / DEPTH', label_gap_mm=4.2, scale={'dots': 11, 'gap_mm': 1.6}, function='effect level / depth',
  conf=conf(h='photo', th=1.5), src=SRC10 + ' ; h from ' + PR_FRONT)
T('MIN', 441.0, 348.2, 1.8); T('MAX', 458.7, 348.2, 1.8)
C('fx.on_off', 'fx', 'button', 'BEAT FX ON/OFF button', 'fx 8', 449.60, 368.22, dia=18.17, hole_dia=23.76, h=4.0, shape='round',
  style='round_lit dome', light='#7fb0ff', bezel_dia=21.75, label='ON/OFF', label_gap_mm=3.0, sublabel='RELEASE FX',
  function='Beat FX on/off', shift_fn='release FX', conf=conf(h='photo', th=1.5), src=SRC10 + ' ; h from ' + PR_FRONT)
# crossfader
C('mixer.crossfader', 'mixer', 'crossfader', 'Crossfader (magnetic)', 'mixer 14', 357.87, 367.43,
  slot={'y': 367.43, 'x0': 334.67, 'x1': 381.06, 'w': 3.38}, travel_mm=44.4,
  cap={'w': 11.80, 'd': 20.91, 'h': 15.7, 'color': '#1a1a1c', 'line_color': '#f0f0f0', 'finish': 'black, white index line along'},
  h=15.7, scale={'x0': 335.93, 'x1': 379.83, 'y0': 356.0, 'y1': 378.8, 'tick_count': 11, 'printed': 'ticks above and below the slot, drawn as printed lines'},
  orientation='horizontal', shape='slot', style='crossfader',
  mechanism='MAGVEL FADER (maker: magnetic, 4 sensors); cut lag 0.3 to 5.5 mm adjustable in the utility settings (manual p.109)',
  function='blends the channels assigned to A and B', conf={'pos': 'drw', 'size': 'drw', 'h': 'photo', 'tol_mm': {'pos': 0.3, 'size': 0.3, 'h': 1.5}})
T('A', 322.0, 366.3, 3.0); T('B', 394.5, 366.3, 3.0)
T('CROSSFADER ASSIGN', 358.0, 341.8, 2.0)
T('PERFORMANCE', 268.3, 362.8, 1.9, align='center'); T('DJ CONTROLLER', 270.3, 366.7, 1.9)
T('DMX OUT', 265.9, 9.53, 2.0)
prints.append({'kind': 'printed_line', 'rect': [265.64, 4.84, 266.14, 6.78], 'color': LEG})

# ------------------------------------------------------------------ printed lines and sublabel boxes read from the drawing
S = p10.shapes()
skip_rects = []  # keep the jog areas free (prints there belong to the jog itself)
for c in controls:
    if c['type'] == 'jog_wheel': skip_rects.append(('circle', c['x'], c['y'], 110.0))


def in_skip(x, y):
    return any(math.hypot(x - cx, y - cy) < r for _, cx, cy, r in skip_rects)


nlines = 0
for s in S:
    if s['fill'] != 0.02 or s['circle']: continue
    thin_h = s['w'] >= 2.5 and s['d'] <= 0.8; thin_v = s['d'] >= 2.5 and s['w'] <= 0.8
    if not (thin_h or thin_v): continue
    if s['types'] not in ('re', 'ccccc', 'cccccc', 'ccccccc', 'llll', 'l'): continue
    if in_skip(s['cx'], s['cy']): continue
    if s['cx'] < 0.5 or s['cx'] > W - 0.5: continue
    x0, x1 = s['cx'] - s['w'] / 2, s['cx'] + s['w'] / 2; y0, y1 = s['cy'] - s['d'] / 2, s['cy'] + s['d'] / 2
    prints.append({'kind': 'printed_line', 'rect': [r2(x0), r2(y0), r2(x1), r2(y1)], 'color': LEG if (s['w'] < 1.0 or s['d'] < 1.0) and max(s['w'], s['d']) < 40 else '#77797d',
                   'src': 'vector'})
    nlines += 1
# frame lines that are filled outlines in the drawing (approximated)
for rect in [[285.68, 21.1, 286.38, 162.0], [429.38, 21.1, 430.08, 162.0], [286.0, 163.6, 429.7, 164.2], [250.3, 154.6, 283.5, 155.2],
             [432.5, 154.6, 465.5, 155.2], [286.0, 200.6, 430.1, 201.2], [285.68, 201.0, 286.38, 350.2], [429.38, 201.0, 430.08, 352.0],
             [250.3, 209.1, 283.5, 209.6]]:
    prints.append({'kind': 'printed_line', 'rect': rect, 'color': '#77797d', 'note': 'mixer panel outline (approximate; a filled outline in the drawing)'})

boxes = [s for s in S if s['fill'] == 0.02 and not s['circle'] and s['w'] >= 5.5 and s['w'] <= 70 and
         (2.85 <= s['d'] <= 3.85 or 5.55 <= s['d'] <= 5.85) and s['types'] not in ('cccc',) and not in_skip(s['cx'], s['cy'])]
used = set()
for c in controls:
    if not c.get('sublabel') or c['type'] in ('knob', 'encoder', 'rotary_switch'): continue
    half = (c.get('d') or c.get('hole_dia') or c.get('dia') or 0) / 2
    best = None
    for i, b in enumerate(boxes):
        if i in used: continue
        dy = b['cy'] - c['y']
        if abs(b['cx'] - c['x']) < 3.5 and half < dy < half + 12:
            if best is None or dy < boxes[best]['cy'] - c['y']: best = i
    if best is None: continue
    b = boxes[best]; used.add(best)
    c['sublabel_box'] = {'x': r2(b['cx']), 'y': r2(b['cy']), 'w': r2(b['w']), 'd': r2(b['d']), 'color': BOX, 'text_color': BOXTXT}
    c['sublabel_color'] = 'transparent'  # the grey box below carries the text
    lines = c['sublabel'].split(' ') if b['d'] > 5 else [c['sublabel']]
    if b['d'] > 5 and len(lines) > 2: lines = [' '.join(lines[:-1]), lines[-1]]
    if b['d'] > 5:
        prints.append({'kind': 'printed_box', 'rect': [r2(b['cx'] - b['w'] / 2), r2(b['cy'] - b['d'] / 2), r2(b['cx'] + b['w'] / 2), r2(b['cy'] + b['d'] / 2)],
                       'color': BOX})
        for j, t_ in enumerate(lines):
            T(t_, b['cx'], b['cy'] - 1.35 + j * 2.7, 1.9, color=BOXTXT, w=b['w'] - 0.6)
    else:
        prints.append({'kind': 'printed_box', 'rect': [r2(b['cx'] - b['w'] / 2), r2(b['cy'] - b['d'] / 2), r2(b['cx'] + b['w'] / 2), r2(b['cy'] + b['d'] / 2)],
                       'color': BOX, 'text': c['sublabel'], 'text_color': BOXTXT, 'text_size': 2.0})
# a box missing on one deck in the drawing (right QUANTIZE / WAKE UP): copy the other deck's box
byid = {c['id']: c for c in controls}
for c in controls:
    if c.get('sublabel') and 'sublabel_box' not in c and c['id'].startswith('deck_right.'):
        tw = byid.get(c['id'].replace('deck_right.', 'deck_left.'))
        if tw and 'sublabel_box' in tw:
            b = dict(tw['sublabel_box']); b['x'] = r2(b['x'] + c['x'] - tw['x']); b['note'] = 'missing in the drawing on this deck; copied from the left deck (the render shows it)'
            c['sublabel_box'] = b; c['sublabel_color'] = 'transparent'
            prints.append({'kind': 'printed_box', 'rect': [r2(b['x'] - b['w'] / 2), r2(b['y'] - b['d'] / 2), r2(b['x'] + b['w'] / 2), r2(b['y'] + b['d'] / 2)],
                           'color': BOX, 'text': c['sublabel'], 'text_color': BOXTXT, 'text_size': 2.0})
# boxes that are not under one control
GROUP_BOX = [((44.53, 30.49), '•• PART INSTANT DOUBLES'), ((32.06, 287.05), '16 BEAT JUMP'), ((172.29, 308.59), '◄ DISPLAY MODE ►')]
for i, b in enumerate(boxes):
    if i in used: continue
    for (gx, gy), txt in GROUP_BOX:
        for sh in (0, SHIFT_UP, SHIFT_LO):
            if abs(b['cx'] - (gx + sh)) < 1.0 and abs(b['cy'] - gy) < 0.6:
                prints.append({'kind': 'printed_box', 'rect': [r2(b['cx'] - b['w'] / 2), r2(b['cy'] - b['d'] / 2), r2(b['cx'] + b['w'] / 2), r2(b['cy'] + b['d'] / 2)],
                               'color': BOX, 'text': txt, 'text_color': BOXTXT, 'text_size': 2.0}); used.add(i)
unused_boxes = [(r2(b['cx']), r2(b['cy']), r2(b['w']), r2(b['d'])) for i, b in enumerate(boxes) if i not in used]

# brand marks (never drawn)
prints += [
    {'id': 'mixer.maker_logo', 'kind': 'brand_mark', 'rect': [326.0, 9.5, 390.0, 17.0], 'note': 'maker logo at the top of the mixer: not drawn'},
    {'id': 'mixer.fader_brand', 'kind': 'brand_mark', 'rect': [335.0, 348.0, 381.0, 352.0], 'note': 'fader trademark printed above the crossfader: not drawn'},
    {'id': 'mixer.model_name', 'kind': 'brand_mark', 'rect': [256.0, 369.5, 291.0, 377.0], 'note': 'model name in large letters: not drawn'},
    {'id': 'deck_left.jog_screen_idle_logo', 'kind': 'brand_mark', 'centre': [124.18, 175.48], 'r': 33.4,
     'note': 'the jog screens show maker / software logos when idle (photo); our model shows a generic screen'},
    {'id': 'deck_right.jog_screen_idle_logo', 'kind': 'brand_mark', 'centre': [591.42, 175.48], 'r': 33.4},
]
# rim band and plate outlines
prints.insert(0, {'id': 'top.plate_edges', 'kind': 'printed_frame', 'rect': [3.23, 3.24, 712.76, 387.44], 'r': 2.0, 'color': '#0a0a0b', 'line_mm': 0.6,
                  'note': 'the three top plates sit inside a 3.2 mm rim of the top case'})

# ------------------------------------------------------------------ rear and front panels
XR = lambda xr: r2(W - xr)


def RC(id_, name, ref, xr, z, **kw):
    c = {'id': id_, 'name': name, 'type': kw.pop('type', 'socket'), 'surface': 'rear', 'manual_ref': f'rear {ref}', 'x': XR(xr), 'x_rear_view': r2(xr), 'z': r2(z)}
    c.update(kw)
    c.setdefault('conf', {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.5, 'size': 0.5}})
    c.setdefault('src', MAN + '#page=58 ; checked on ' + PR_REAR)
    return c


rear = [
    RC('rear.kensington', 'Kensington security slot', 1, 86.52, 24.95, w=3.08, hgt=7.06, style='kensington'),
    RC('rear.master1_r', 'MASTER 1 output R (XLR, balanced)', 2, 124.42, 28.5, dia=22.0, style='xlr_male', label='R'),
    RC('rear.master1_l', 'MASTER 1 output L (XLR, balanced)', 2, 150.42, 28.5, dia=22.0, style='xlr_male', label='L'),
    RC('rear.master2_r', 'MASTER 2 output R (RCA)', 3, 182.26, 22.4, dia=11.1, style='rca_red', label='R'),
    RC('rear.master2_l', 'MASTER 2 output L (RCA)', 3, 196.08, 22.4, dia=11.1, style='rca_white', label='L'),
    RC('rear.booth_r', 'BOOTH output R (1/4 inch TRS, balanced)', 4, 218.14, 22.3, dia=13.36, style='jack_6_35 gold', label='R'),
    RC('rear.booth_l', 'BOOTH output L (1/4 inch TRS, balanced)', 4, 238.72, 22.3, dia=13.36, style='jack_6_35 gold', label='L'),
    RC('rear.signal_gnd', 'SIGNAL GND terminal', 5, 268.43, 22.4, dia=8.7, protrude=6.0, style='ground', label='SIGNAL GND'),
    RC('rear.line_phono_sw_ch4', 'LINE/PHONO switch, CH4', 6, 286.14, 20.85, type='switch', w=10.06, d=6.21, hgt=6.21, protrude=2.0, shape='slide',
       style='slide', frame={'w': 14.33, 'hgt': 10.23}, label='LINE PHONO'),
    RC('rear.ch4_r', 'CH4 LINE/PHONO input R (RCA)', 7, 301.67, 22.4, dia=11.1, style='rca_red', label='R'),
    RC('rear.ch4_l', 'CH4 LINE/PHONO input L (RCA)', 7, 315.49, 22.4, dia=11.1, style='rca_white', label='L'),
    RC('rear.ch2_r', 'CH2 LINE input R (RCA)', 8, 334.73, 22.4, dia=11.1, style='rca_red', label='R'),
    RC('rear.ch2_l', 'CH2 LINE input L (RCA)', 8, 348.55, 22.4, dia=11.1, style='rca_white', label='L'),
    RC('rear.ch1_r', 'CH1 LINE input R (RCA)', 8, 367.79, 22.4, dia=11.1, style='rca_red', label='R'),
    RC('rear.ch1_l', 'CH1 LINE input L (RCA)', 8, 381.60, 22.4, dia=11.1, style='rca_white', label='L'),
    RC('rear.ch3_r', 'CH3 LINE/PHONO input R (RCA)', 7, 400.84, 22.4, dia=11.1, style='rca_red', label='R'),
    RC('rear.ch3_l', 'CH3 LINE/PHONO input L (RCA)', 7, 414.66, 22.4, dia=11.1, style='rca_white', label='L'),
    RC('rear.line_phono_sw_ch3', 'LINE/PHONO switch, CH3', 6, 430.51, 20.85, type='switch', w=10.06, d=6.21, hgt=6.21, protrude=2.0, shape='slide',
       style='slide', frame={'w': 14.33, 'hgt': 10.23}, label='LINE PHONO'),
    RC('rear.dmx_out', 'DMX OUT (3-pin XLR, female, with latch)', 9, 456.32, 28.15, dia=16.32, style='xlr_female', label='DMX',
       print='PUSH latch tab above'),
    RC('rear.usb_b', 'USB port B (USB-C)', 10, 486.67, 24.27, style='usb_c', opening={'w': 9.0, 'hgt': 3.3}, label='B'),
    RC('rear.usb_a', 'USB port A (USB-C)', 11, 506.54, 24.27, style='usb_c', opening={'w': 9.0, 'hgt': 3.3}, label='A'),
    RC('rear.mic2', 'MIC 2 input (1/4 inch TRS, balanced)', 12, 563.31, 22.34, dia=13.36, style='jack_6_35 gold', label='MIC 2'),
    RC('rear.mic1', 'MIC 1 input (XLR / 1/4 inch combo, balanced)', 13, 597.21, 30.83, dia=24.18, style='combo', label='MIC 1'),
    RC('rear.power', 'Power switch (push)', 14, 635.79, 21.35, type='button', w=11.0, d=7.6, protrude=2.5, style='rubber',
       bezel={'w': 16.10, 'hgt': 11.79}, label='⏻', conf={'pos': 'drw', 'size': 'photo', 'tol_mm': {'pos': 0.5, 'size': 1.0}}),
    RC('rear.dc_in', 'DC IN (12 V)', 15, 664.25, 22.37, dia=14.38, style='dc', label='DC IN 12V'),
    RC('rear.cord_hook', 'Cord hook (for the AC adapter cable)', 16, 699.15, 31.0, type='cord_hook', w=17.10, hgt=18.41, protrude=9.16,
       note='plastic hook; the published 400.3 mm depth includes it'),
]
def groove_lines(key, x0, x1, z, note, mid=None):
    # a dark groove with a faint highlight under it; mid = (x0, x1, z) for the stepped section across the mixer
    out = []
    segs = [(x0, x1, z)] if not mid else [(x0, mid[0], z), (mid[0], mid[1], mid[2]), (mid[1], x1, z)]
    for a, b, zz in segs:
        out.append({'kind': 'printed_line', key: [r2(a), r2(zz - 0.35), r2(b), r2(zz + 0.35)], 'color': '#060607', 'note': note})
        out.append({'kind': 'printed_line', key: [r2(a), r2(zz - 0.75), r2(b), r2(zz - 0.4)], 'color': '#2a2a2c', 'note': 'groove edge highlight'})
    if mid:
        for xm in (mid[0], mid[1]):
            lo, hi = sorted((z, mid[2]))
            out.append({'kind': 'printed_line', key: [r2(xm - 0.35), r2(lo - 0.35), r2(xm + 0.35), r2(hi + 0.35)], 'color': '#060607', 'note': 'step of the groove line'})
    return out


rear_prints = [
    *groove_lines('rect_xz_rear_view', 0.0, 716.0, 44.0, 'upper groove (end silhouette 43.2 to 44.9 mm)'),
    *groove_lines('rect_xz_rear_view', 0.0, 716.0, 20.2, 'lower groove (end silhouette 19.3 to 21.0 mm)'),
    {'kind': 'recess', 'rect_xz_rear_view': [108.16, 10.2, 249.02, 45.2], 'r': 1.0, 'color': '#1f1f21'},
    {'kind': 'printed_frame', 'rect_xz_rear_view': [108.16, 10.2, 197.5, 45.2], 'r': 1.0, 'color': '#d4d6d9', 'title': 'MASTER'},
    {'kind': 'printed_frame', 'rect_xz_rear_view': [197.5, 10.2, 249.02, 45.2], 'r': 1.0, 'color': '#d4d6d9', 'title': 'BOOTH'},
    {'kind': 'recess', 'rect_xz_rear_view': [276.46, 10.2, 439.84, 45.2], 'r': 1.0, 'color': '#1f1f21'},
    {'kind': 'printed_frame', 'rect_xz_rear_view': [276.46, 10.2, 324.9, 45.2], 'r': 1.0, 'color': '#d4d6d9', 'title': 'CH4'},
    {'kind': 'printed_frame', 'rect_xz_rear_view': [324.9, 10.2, 357.9, 45.2], 'r': 1.0, 'color': '#d4d6d9', 'title': 'CH2'},
    {'kind': 'printed_frame', 'rect_xz_rear_view': [357.9, 10.2, 391.0, 45.2], 'r': 1.0, 'color': '#d4d6d9', 'title': 'CH1'},
    {'kind': 'printed_frame', 'rect_xz_rear_view': [391.0, 10.2, 439.84, 45.2], 'r': 1.0, 'color': '#d4d6d9', 'title': 'CH3'},
    {'kind': 'recess', 'rect_xz_rear_view': [441.18, 10.2, 472.47, 45.2], 'r': 1.0, 'color': '#2a2a2c'},
    {'kind': 'printed_frame', 'rect_xz_rear_view': [441.18, 10.2, 472.47, 45.2], 'r': 1.0, 'color': '#d4d6d9', 'title': 'DMX'},
    {'kind': 'recess', 'rect_xz_rear_view': [476.35, 10.2, 516.23, 45.2], 'r': 1.0, 'color': '#1f1f21'},
    {'kind': 'printed_frame', 'rect_xz_rear_view': [476.35, 10.2, 516.23, 45.2], 'r': 1.0, 'color': '#d4d6d9', 'title': 'USB'},
    {'kind': 'recess', 'rect_xz_rear_view': [552.44, 10.2, 614.09, 45.2], 'r': 1.0, 'color': '#1f1f21'},
    {'kind': 'printed_frame', 'rect_xz_rear_view': [552.44, 10.2, 614.09, 45.2], 'r': 1.0, 'color': '#d4d6d9', 'title': 'MIC'},
    {'kind': 'recess', 'rect_xz_rear_view': [627.74, 15.45, 643.84, 27.24], 'r': 1.5, 'color': '#0c0c0d', 'note': 'power switch bezel'},
    {'kind': 'brand_mark', 'rect_xz_rear_view': [18.0, 30.0, 74.0, 40.0], 'note': 'maker logo on the rear left: not drawn'},
    {'kind': 'brand_mark', 'rect_xz_rear_view': [25.0, 16.0, 62.0, 27.0], 'note': 'software partner logo on the rear left: not drawn'},
    {'kind': 'brand_mark', 'rect_xz_rear_view': [584.0, 39.0, 604.0, 45.0], 'note': 'regional power legend in Chinese characters next to DC IN (kept out)'},
]
# connector frames carry a light title bar across their top edge (rear render), dark text on it
_rp = []
for p_ in rear_prints:
    if p_['kind'] == 'printed_frame' and p_.get('title'):
        x0_, z0_, x1_, z1_ = p_['rect_xz_rear_view']; t_ = p_.pop('title')
        _rp.append(p_)
        _rp.append({'kind': 'printed_box', 'rect_xz_rear_view': [x0_, r2(z1_ - 4.4), x1_, z1_], 'r': 0.6, 'color': '#f0f0f0', 'text': t_, 'text_color': '#111111',
                    'note': 'title bar of the connector frame'})
    else:
        _rp.append(p_)
rear_prints = _rp
front = [
    {'id': 'front.phones_6_35', 'name': 'PHONES output (1/4 inch stereo jack)', 'type': 'socket', 'surface': 'front', 'manual_ref': 'front 1',
     'x': 264.91, 'z': 32.1, 'dia': 10.97, 'style': 'jack_6_35 gold', 'label': None,
     'conf': {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.5, 'size': 0.5}}, 'src': MAN + '#page=61 ; checked on ' + PR_FRONT},
    {'id': 'front.phones_3_5', 'name': 'PHONES output (3.5 mm stereo mini jack)', 'type': 'socket', 'surface': 'front', 'manual_ref': 'front 2',
     'x': 284.88, 'z': 32.1, 'dia': 7.39, 'style': 'jack_3_5', 'label': None,
     'conf': {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.5, 'size': 0.5}}, 'src': MAN + '#page=61 ; checked on ' + PR_FRONT},
]
for f in front: f.pop('label')
front_prints = [
    {'kind': 'printed_text', 'x': 302.0, 'z': 32.1, 'text': 'PHONES', 'size': 2.4, 'align': 'left'},
    *groove_lines('rect_xz', 0.0, 716.0, 44.0, 'upper groove (end silhouette 43.2 to 44.9 mm), stepping to 42.0 mm across the mixer', (245.73, 470.27, 42.0)),
    *groove_lines('rect_xz', 0.0, 716.0, 20.2, 'lower groove (end silhouette 19.3 to 21.0 mm), stepping to 24.1 mm across the mixer', (245.73, 470.27, 24.1)),
    {'kind': 'brand_mark', 'rect_xz': [90.0, 25.0, 145.0, 38.0], 'note': 'software partner logo, left of the front face: not drawn'},
    {'kind': 'brand_mark', 'rect_xz': [568.0, 25.0, 640.0, 38.0], 'note': 'software partner logo, right of the front face: not drawn'},
]
for p in front_prints:
    if p['kind'] == 'printed_text': p['text_size'] = p.pop('size')
left_panel = {'size_mm': [D, TOP], 'controls': [], 'prints': [
    {'kind': 'brand_mark', 'rect_yz': [150.0, 28.0, 240.0, 38.0], 'note': 'maker logo on the left end (photo bonedo 07): not drawn'},
    *groove_lines('rect_yz', 0.0, D, 44.0, 'upper groove'), *groove_lines('rect_yz', 0.0, D, 20.2, 'lower groove')],
    'note': 'plain end face: a grip recess at the bottom middle, the cord hook stands out of the rear face near this end'}
right_panel = {'size_mm': [D, TOP], 'controls': [], 'prints': [
    {'kind': 'brand_mark', 'rect_yz': [150.0, 28.0, 240.0, 38.0], 'note': 'maker logo on the right end (maker 3/4 render): not drawn'},
    *groove_lines('rect_yz', 0.0, D, 44.0, 'upper groove'), *groove_lines('rect_yz', 0.0, D, 20.2, 'lower groove')],
    'note': 'plain end face with a grip recess at the bottom middle'}
for p in rear_prints + front_prints + left_panel['prints'] + right_panel['prints']:
    p.setdefault('src', 'drawing p.58/61 and renders')

# ------------------------------------------------------------------ reference files and links from the download log
src = json.load(open(os.path.join(ROOT, 'raw', 'sources.json')))
ref_files, ref_links = [], []
for e in src:
    if e.get('file'):
        f = dict(e); f['file'] = e['file'] if e['file'].startswith('raw/') else 'raw/' + e['file']
        ref_files.append(f)
    else:
        ref_links.append({k: e.get(k) for k in ('url', 'page_url', 'kind', 'owner', 'notes') if e.get(k) is not None})
ref_links += [
    {'url': 'https://www.pioneerdj.com/en/product/dj-controllers/ddj-flx10/', 'kind': 'page', 'owner': 'maker',
     'notes': 'saved as raw/pages/pioneerdj_product-page-black.txt: W 716 x H 73.4 x D 400.3 mm, 6.7 kg, $1,729 list, 8 back-lit rubber pads, MAGVEL FADER, DMX out, USB-C'},
    {'url': 'https://www.pioneerdj.com/en/product/dj-controllers/ddj-flx10-w/', 'kind': 'page', 'owner': 'maker',
     'notes': 'saved as raw/pages/pioneerdj_product-page-white.txt: white edition, $1,839, only in the US, Europe, Japan and China'},
]

# ------------------------------------------------------------------ the dossier
dossier = {
    'schema_version': '1.1',
    'id': 'ddj-flx10',
    'generated': '2026-12-18',
    'identity': {
        'brand': 'Pioneer DJ', 'model': 'DDJ-FLX10', 'maker': 'AlphaTheta Corporation (Pioneer DJ brand); AC adapter UNI336-1230 supplied by AlphaTheta EMEA (manual)',
        'category': 'controller', 'decks': 4, 'deck_sides': 2, 'mixer_channels': 4,
        'year_released': {'v': 2023, 'c': 'pub', 'src': PG_NEWS, 'note': 'announced 23 March 2023'},
        'software': [{'v': 'rekordbox', 'c': 'pub', 'src': PG_BLACK}, {'v': 'Serato DJ Pro', 'c': 'pub', 'src': PG_BLACK},
                     {'v': 'djay Pro (Algoriddim)', 'c': 'pub', 'src': PG_BLACK}],
        'price': [{'v': 'US$1,729 (black)', 'c': 'pub', 'src': PG_BLACK}, {'v': 'US$1,839 (white)', 'c': 'pub', 'src': PG_WHITE}],
        'variants': [{'model': 'DDJ-FLX10-W', 'year': 2025, 'c': 'pub', 'src': PG_WHITE + ' ; raw/pages/news_weraveyou-white.txt',
                      'note': 'limited white edition: same layout and controls, white top and case with dark legends; '
                              'maker press renders dated 2025-06-11; sold only in the United States, Europe, Japan and China'}],
        'naming': 'Show as "in the style of a 4-channel DJ controller"; never as the maker\'s or as affiliated.',
        'sibling': 'DDJ-REV7 shares the jog LCD part (DWX4567, AVLGEAR listing)',
    },
    'coordinate_system': {
        'units': 'mm',
        'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ',
        'front_panel': 'x as on top, z up from the desk', 'rear_panel': 'x as on top, plus x_rear_view measured from the left as seen from behind (716 - x); z up from the desk',
        'left_panel': 'y as on top (from the rear edge), z up from the desk', 'right_panel': 'y as on top, z up from the desk',
        'heights': 'h is height above the top face; the top face is 52.9 mm above the desk',
        'note': 'Top face 716.0 x 390.68 mm. The published 400.3 mm depth adds the rear cord hook (9.16 mm) and the jacks.'},
    'confidence_tags': {
        'pub': 'stated by the maker', '3p': 'stated by a third party (saved page text)',
        'drw': 'measured on the maker\'s to-scale vector drawing in the manual (DRI1822D p.10 top, p.58 rear, p.61 front), scaled so the body width is the published 716 mm',
        'photo': 'measured on a maker render or photo scaled by a published size (front and rear renders: 4.19 px per mm, orthographic)',
        'est': 'estimate', 'mem': 'model memory, not checked'},
}
dossier['body'] = {
    'published': {
        'width_mm': {'v': 716, 'c': 'pub', 'src': PG_BLACK}, 'depth_mm': {'v': 400.3, 'c': 'pub', 'src': PG_BLACK, 'note': 'manual: "max. external dimensions"'},
        'height_mm': {'v': 73.4, 'c': 'pub', 'src': PG_BLACK}, 'weight_kg': {'v': 6.7, 'c': 'pub', 'src': PG_BLACK + ' ; ' + MAN + '#page=177'},
        'conflicts': [
            'Weight: 6.7 kg / 14.8 lb (maker page and manual), 14.77 lb and 14.7 lb at retailers; 8.60 kg shipping weight (Musikhaus Korn). '
            'Digital DJ Tips lists 676 x 345.7 x 68.7 mm / 7.2 kg, which are another model\'s figures (not used).',
            'Depth: 400.3 mm published is the maximum external size. The top face measures 390.68 mm; the rear cord hook adds 9.16 mm (399.84 mm, '
            '-0.46 mm against 400.3); the rest is probably the rear jacks (about 3 to 4 mm proud) or rounding.',
            'Power: DC 12 V, 1 800 mA consumption (maker spec table); "DC 12V, 3A" at Guitar Center is the adapter\'s rating (manual: adapter output 12 V 3 A).',
            'Jog: 206 mm published (maker comparison page "Big (206mm)", also Long & McQuade, Audio46, Boullard, Turntable Lab 8.1 in); the drawing shows a 207.45 mm outer '
            'outline and a 205.0 mm circle just inside it.']},
    'measured': {
        'top_face_width_mm': {'v': 716.0, 'c': 'pub', 'src': SRC10, 'note': 'the drawing is scaled so the body width equals the published width'},
        'top_face_depth_mm': {'v': 390.68, 'c': 'drw', 'src': SRC10},
        'depth_with_cord_hook_mm': {'v': 399.84, 'c': 'drw', 'src': SRC10},
        'top_face_above_desk_mm': {'v': 52.9, 'c': 'photo', 'src': PR_FRONT + ' ; ' + PR_REAR, 'note': 'flat: the same at the front and rear'},
        'overall_height_mm': {'v': 73.3, 'c': 'photo', 'src': PR_FRONT, 'note': 'feet to the tallest knob: 307 px at 4.19 px/mm'},
        'tallest_part_above_top_mm': {'v': 20.3, 'c': 'photo', 'src': PR_FRONT, 'note': 'master column knobs'},
        'feet_height_mm': {'v': 2.0, 'c': 'photo', 'src': PR_FRONT},
        'base_chamfer_mm': {'profile_z_inset': [[10.8, 0.0], [9.8, 1.9], [3.0, 8.8], [2.0, 10.0]], 'c': 'photo', 'src': PR_FRONT + ' ; ' + PR_REAR,
                            'note': 'the case walls are straight from the top face down to about 10.8 mm above the desk, then the base slopes inward '
                                    'about 47 degrees to a 10 mm inset at the feet, on all four sides (end silhouette: inset 3.1 / 2.15 mm at z 9.8, '
                                    '5.5 / 5.0 at 6.9, 8.4 / 7.9 at 4.1, 10.0 / 9.3 at 2.6 on the front / rear renders). Recorded here rather than as '
                                    'wall_draft_mm + top_plate_lip_mm because the engine drops every face print when wall_draft_mm is set; '
                                    'model/extra.js draws it'},
        'scale_checks': [
            'Width: drawing body 381.607 pt set to the published 716 mm (1.876276 mm/pt).',
            'Depth: drawing 390.68 mm top face + 9.16 mm cord hook = 399.84 mm, published 400.3 mm (-0.46 mm, -0.11 %).',
            'Jog: drawing 207.45 / 205.0 mm outlines, maker comparison page 206 mm (+0.7 % / -0.5 %).',
            'Height: front render feet-to-top 73.3 mm, published 73.4 mm (-0.1 mm).',
            'Maker top render: body 3002 x 1677 px = 716 x 400.0 mm at 4.193 px/mm (render includes the hook); the layout overlay sits on the controls (verification/).',
            'Rear: XLR, RCA, DMX and power positions from the p.58 drawing agree with the rear render within 0.3 to 0.4 mm.'],
        'not_published': ['jog display size (66.7 mm on the drawing)', 'fader lengths (channel 44.4 mm, crossfader 44.4 mm, tempo about 100 mm on the drawing)']},
    'silhouette_top': {'shape': 'rounded rectangle', 'corner_radius_mm': {'v': 5.7, 'c': 'drw', 'src': SRC10},
                       'outline_mm': [[0, 0], [W, 0], [W, D], [0, D]],
                       'extras': 'cord hook on the rear face near the left end (x 8.0 to 26.2 mm, 9.16 mm proud); jacks 3 to 4 mm proud of the rear face'},
    'modules': [
        {'id': 'deck_left', 'rect': [3.23, 3.24, 245.23, 387.44], 'color': '#161618', 'r': 1.5, 'note': 'matte textured deck plate'},
        {'id': 'mixer', 'rect': [246.23, 3.24, 469.77, 387.44], 'color': '#070708', 'r': 1.5, 'note': 'gloss black mixer plate'},
        {'id': 'deck_right', 'rect': [470.76, 3.24, 712.76, 387.44], 'color': '#161618', 'r': 1.5,
         'note': 'the right deck is the left deck moved 467.1 mm (upper half) / 466.9 mm (lower half) to the right, not mirrored'}],
    'seams': [
        {'x': 245.73, 'y0': 3.24, 'y1': 387.44, 'width_mm': 1.0, 'c': 'drw'},
        {'x': 470.27, 'y0': 3.24, 'y1': 387.44, 'width_mm': 1.0, 'c': 'drw'},
        {'note': 'the three plates sit inside a 3.2 mm rim of the top case', 'c': 'drw'},
        {'note': 'end faces: grooves at 43.2 to 44.9 mm and 19.3 to 21.0 mm above the desk (about 1 mm deep); on the front the two lines step '
                 'in to 42.0 and 24.1 mm across the mixer width; below 11.2 mm the base slopes inward to the feet', 'c': 'photo', 'src': PR_FRONT}],
    'feet': {'count': 5, 'shape': 'rectangular rubber pads', 'size_mm': {'v': [41.0, 21.0], 'c': 'drw', 'src': MAN + '#page=61',
             'note': 'length along x from the front drawing; depth from the underside photo (bonedo 09)'},
             'height_mm': {'v': 2.0, 'c': 'photo', 'src': PR_FRONT},
             'centres_mm': [{'x': 37.93, 'y': 33.7}, {'x': 678.06, 'y': 33.7}, {'x': 37.93, 'y': 349.5}, {'x': 678.06, 'y': 349.5}, {'x': 358.3, 'y': 197.3}],
             'conf': {'pos': 'drw', 'tol_mm': {'pos': 3.0}}, 'src': MAN + '#page=61 ; raw/photos-other/review-bonedo-09_Pioneer_DJ_DDJ-FLX10-74832.jpg',
             'note': 'x from the front drawing; the underside photo puts the corner feet at 32.7 / 684.2 mm (5 mm wider): kept the drawing'},
    'underside': {'screws': {'v': 25, 'c': 'photo', 'src': 'raw/photos-other/review-bonedo-09_Pioneer_DJ_DDJ-FLX10-74832.jpg', 'note': 'about 25 screw holes'},
                  'label': {'text': ['rating label in the middle (not legible in the photo)'], 'c': 'photo'},
                  'grips': 'ribbed hand-grip recesses at the middle of each end', 'finish': 'black plastic'},
    'side_insets': [
        {'face': 'left', 'y0': 137.0, 'y1': 255.0, 'z0': 2.0, 'z1': 17.0, 'r_top': 3.0, 'holds': ['hand grip'], 'c': 'photo',
         'src': 'raw/photos-other/review-bonedo-07_Pioneer_DJ_DDJ-FLX10-74814.jpg'},
        {'face': 'right', 'y0': 137.0, 'y1': 255.0, 'z0': 2.0, 'z1': 17.0, 'r_top': 3.0, 'holds': ['hand grip'], 'c': 'photo',
         'src': 'raw/photos-other/review-bonedo-08_Pioneer_DJ_DDJ-FLX10-74841.jpg'}],
    'top_plate_finish': 'deck plates matte black with a fine texture; mixer plate gloss black; legends white, sublabels dark on grey boxes',
    'engine': {'body_color': '#121213', 'face_color': '#141415', 'top_color': '#1a1a1c', 'legend_color': LEG, 'legend_dim_color': DIM,
               'top_roughness': 0.6, 'body_roughness': 0.55},
}
dossier['materials'] = [
    {'part': 'case and top rim', 'material': {'v': 'plastic', 'c': 'est', 'src': None}, 'finish': 'black, satin', 'color': '#151516'},
    {'part': 'deck plates', 'material': {'v': 'plastic or painted metal (not stated)', 'c': 'est', 'src': None}, 'finish': 'matte black, fine texture', 'color': '#1e1e20'},
    {'part': 'mixer plate', 'material': {'v': 'not stated', 'c': 'est', 'src': None}, 'finish': 'gloss black (strong reflections in the maker renders)', 'color': '#0c0c0d'},
    {'part': 'performance pads', 'material': {'v': 'back-lit rubber', 'c': 'pub', 'src': PG_BLACK}, 'finish': 'black top, RGB-lit edge', 'color': '#0c0c0d'},
    {'part': 'jog wheel', 'material': {'v': 'plastic top and rim; mechanical detection', 'c': 'pub', 'src': PG_CMP}, 'finish': 'satin black top, bright edge ring, grey rim pads',
     'color': '#161618'},
    {'part': 'knobs', 'material': {'v': 'plastic', 'c': 'est', 'src': None}, 'finish': 'black, ribbed, white pointer', 'color': '#1b1b1d'},
    {'part': 'fader caps', 'material': {'v': 'plastic', 'c': 'est', 'src': None}, 'finish': 'black with a white index line', 'color': '#1a1a1c'},
    {'part': 'sublabel boxes', 'material': {'v': 'print', 'c': 'photo', 'src': PR_TOP}, 'finish': 'grey boxes, dark text', 'color': BOX},
]
dossier['specs'] = {
    'software': dossier['identity']['software'],
    'decks': 4, 'channels': 4,
    'pads': {'v': '16 back-lit rubber Performance Pads, 8 per side, 27.1 mm square (drawing)', 'c': 'pub', 'src': PG_BLACK},
    'jog': {'v': 'large 206 mm jog with a static round LCD in the centre (On Jog Display, 4 modes), mechanical detection, multicoloured jog ring', 'c': 'pub', 'src': PG_CMP + ' ; ' + PG_BLACK},
    'stems': {'v': 'STEMS: Active Part, Part ISO, FX Part Select, Part Instant Doubles', 'c': 'pub', 'src': PG_BLACK},
    'crossfader': {'v': 'MAGVEL FADER (magnetic, 4 sensors); cut lag 0.3 to 5.5 mm', 'c': 'pub', 'src': PG_BLACK + ' ; ' + MAN + '#page=109'},
    'audio': {'v': '44.1 kHz, 24 bit USB audio; 20 Hz to 20 kHz; S/N USB 110 dB, LINE 94, PHONO 83, MIC 81; THD USB 0.002 %', 'c': 'pub', 'src': MAN + '#page=176'},
    'inputs': {'v': 'LINE x2 (CH1, CH2), LINE/PHONO x2 (CH3, CH4), MIC x2 (MIC 1 XLR / 1/4 in TRS combo, MIC 2 1/4 in TRS)', 'c': 'pub', 'src': PG_NEWS},
    'outputs': {'v': 'MASTER 1 XLR balanced, MASTER 2 RCA, BOOTH 1/4 in TRS balanced, PHONES 1/4 in and 3.5 mm (front)', 'c': 'pub', 'src': PG_NEWS},
    'levels': {'v': 'MASTER1 +6 dBu / 10 kohm (rated +25 dBu max), MASTER2 +2 dBu, BOOTH +6 dBu, PHONES +8 dBu / 32 ohm; LINE -12 dBu, PHONO -52 dBu, MIC -57 dBu', 'c': 'pub', 'src': MAN + '#page=176'},
    'eq': {'v': 'channel EQ HI / MID / LOW -26 to +6 dB (20 kHz / 1 kHz / 20 Hz); mic EQ HI / LOW +-12 dB (10 kHz / 100 Hz)', 'c': 'pub', 'src': MAN + '#page=177'},
    'usb': {'v': '2 x USB-C (A and B) for two computers', 'c': 'pub', 'src': PG_NEWS},
    'dmx': {'v': 'DMX OUT, 3-pin XLR, 1 universe / 512 channels (rekordbox lighting)', 'c': 'pub', 'src': PG_NEWS + ' ; ' + MAN + '#page=176'},
    'power': {'v': 'AC adapter DC 12 V (adapter rated 3 A); consumption 1 800 mA, 0.2 W off', 'c': 'pub', 'src': PG_NEWS + ' ; ' + MAN + '#page=175'},
    'in_the_box': {'v': 'AC adapter, power cord, USB cable, quick start guide, precautions, warranty (some regions), Serato Pitch \'n Time DJ voucher', 'c': 'pub', 'src': MAN + '#page=5'},
    'faders': {'v': 'channel faders 44.4 mm travel, crossfader 44.4 mm, tempo about 100 mm (drawing; not published)', 'c': 'drw', 'src': SRC10},
}
io = []
for c in rear:
    if c['type'] in ('socket', 'switch', 'button'):
        io.append({'panel': 'rear', 'id': c['id'], 'type': c['style'].split(' ')[0] if c['type'] == 'socket' else c['type'], 'role': c['name'], 'count': 1})
for c in front:
    io.append({'panel': 'front', 'id': c['id'], 'type': c['style'].split(' ')[0], 'role': c['name'], 'count': 1})
dossier['io'] = io
dossier['top_panel'] = {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': prints,
                        'print_source': 'legends placed from the manual drawing (positions) and the maker top render (colours); lines and sublabel boxes read from the vector paths; brand_mark zones left out'}
dossier['left_panel'] = left_panel
dossier['right_panel'] = right_panel
dossier['front_panel'] = {'face_mm': {'width': W, 'z0': 2.0, 'z1': TOP}, 'controls': front, 'prints': front_prints}
dossier['rear_panel'] = {'face_mm': {'width': W, 'z0': 2.0, 'z1': TOP}, 'controls': rear, 'prints': rear_prints}
dossier['internals'] = {
    'known': [
        'Spare-part listings (AVLGEAR, saved pages and photos): DWX4824 main board, DWX4830 pad board 1, DWX4834 board, DWX4841 BJP2 rear jack board; '
        'DWX4826 / DWX4827 jog 1 and jog 2 assemblies; DNK7338 jog dial (white edition); DWX4567 jog LCD (shared with DDJ-REV7).',
        'Jog: mechanical rotation detection, touch-sensitive top, static round LCD in the centre (maker comparison page).',
        'Crossfader: magnetic MAGVEL FADER with 4 sensors (maker).',
        'USB audio 24 bit / 44.1 kHz; two USB-C ports for two computers (maker).',
        'DMX512 lighting output, 1 universe (manual).'],
    'files': ['raw/internals/avlgear_dwx4824.jpg', 'raw/internals/avlgear_dwx4830.jpg', 'raw/internals/avlgear_dwx4834.jpg', 'raw/internals/avlgear_dwx4841.jpg'],
    'not_found': 'no teardown, service manual, schematic or FCC internal photos (see raw/NOT-FOUND.md)'}
dossier['models_3d'] = {'exact': None, 'nearest': [],
                        'searched': ['Sketchfab', 'TurboSquid', 'Printables', 'Thingiverse (links only, nothing downloaded or used)'],
                        'technique_refs': 'engine jog_wheel, performance_pad and fader parts; model/extra.js for the cone rim with pads, dark pad tops, ring-sector part buttons and the cord hook'}
dossier['reference_files'] = ref_files
dossier['reference_links'] = ref_links
dossier['gaps'] = [
    'No maker side renders: the end faces come from two real side photos (bonedo 07, 08).',
    'Knob, cap and key heights come from silhouettes in the front and rear renders (about +-1.5 mm); key heights are estimates (pads 1.8 mm from the front render).',
    'Jog display size is not published (66.7 mm on the drawing); fader lengths are not published (read from the printed scales).',
    'Feet: x from the front drawing and the underside photo disagree by about 5 mm at the corners.',
    'Hub prints around the jog screen (DECK, SYNC, BEAT SYNC, MASTER) and the knob grip shapes are simplified.',
    'Pad, key and jog ring colours are as lit in the maker render; idle colours depend on mode and software.',
    'No teardown, schematic or FCC photos; internals are function-level plus spare-part numbers.',
    'No 3D model of this unit was used or found as a free download.',
    'End-face hand grips are drawn as dark wells on the end faces, not cut into the sloped base.']

out = os.path.join(ROOT, 'dossier.json')
json.dump(dossier, open(out, 'w'), indent=1, ensure_ascii=False)
print('controls', len(controls), 'prints', len(prints), 'vector lines', nlines, 'rear', len(rear), 'front', len(front))
print('sublabel boxes matched', sum(1 for c in controls if 'sublabel_box' in c), 'unused boxes', unused_boxes)
print('controls with sublabel but no box', [c['id'] for c in controls if c.get('sublabel') and 'sublabel_box' not in c])
