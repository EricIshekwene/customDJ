"""Build the Reloop Buddy dossier.json from the parent (Reloop Ready) dossier plus this unit's own measurements.

usage: python3 -I tools/build_dossier.py work/parent-reloop-ready-dossier.json raw/sources.json dossier.json
Measuring source: the maker manual REV 2.0, English page 3 (vector drawing: top panel, left and right panel views).
Scale: body outline 315.629 pt deep = published 220 mm -> 0.697021 mm/pt (tools/meas.py, tools/crop_grid.py, tools/side_grid.py).
Every value carries a tag; values kept from the parent without a Buddy source are tagged est with src "parent reloop-ready, not confirmed".
"""
import json, sys, copy

MAN = 'raw/manuals/reloop-buddy_instruction-manual.pdf#page=3'
MAN11 = 'raw/manuals/reloop-buddy_manual_v1.1_thomann-hosted.pdf#page=3'
TP = 'raw/photos-official/reloop_TP.jpg'
REAL_TOP = 'raw/photos-other/bonedo_08_Reloop_Buddy_DJ-Controller.jpg'
PADS_PHOTO = 'raw/photos-other/bonedo_13n_Reloop_Buddy_DJ-Controller.jpg'
FX_PHOTO = 'raw/photos-other/bonedo_14_Reloop_Buddy_DJ-Controller.jpg'
PAGE = 'raw/pages/reloop_buddy_product-page.txt'
VS = 'raw/pages/reloop_buddy-vs-ready.txt'
THO = 'raw/pages/thomann_buddy.txt'
BON = 'raw/pages/bonedo_buddy-test_full.txt'
DJMAG = 'raw/pages/reloop-buddy_djmag-review.pdf'
PARENT = 'parent reloop-ready, not confirmed'
W, D = 315.0, 220.0
TOPZ = 29.0
PDX = 169.0   # right-deck pads and transport keys = left ones moved 169.0 mm right
JDX = 194.0   # right jog = left jog moved 194.0 mm right
MIRROR = lambda x: round(W - x, 2)  # loop encoder, pitch fader and shift are mirrored about the centre line


def V(v, c, src=None, note=None):
    d = {'v': v, 'c': c, 'src': src}
    if note: d['note'] = note
    return d


def conf(pos='drw', size='drw', h='drw', tp=0.3, ts=0.3, th=0.5):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}


controls, prints = [], []


def add(**c):
    c.setdefault('surface', 'top'); c.setdefault('conf', conf()); c.setdefault('src', MAN)
    controls.append({k: v for k, v in c.items() if v is not None}); return c


def pr(**p):
    prints.append({k: v for k, v in p.items() if v is not None}); return p


def text(id, t, x, y, size=1.8, color=None, w=None, src=MAN, c='drw', **kw):
    w = w or max(4.0, len(t) * size * 0.62)
    return pr(id=id, kind='printed_text', rect=[round(x - w / 2, 2), round(y - size * 0.6, 2), round(x + w / 2, 2), round(y + size * 0.6, 2)],
              text=t, text_size=size, color=color, c=c, src=src, **kw)


GREY = '#8c8c8e'      # mid-grey legends and lines on black
DARK = '#111113'      # legends on the grey FX plate
PLATE = '#767677'     # FX plate grey (maker render sample)

# ================= decks =================
PAD_X = (40.75, 62.25, 83.75, 105.25)
PAD_Y = (159.25, 180.75)
MODES = ['HOT CUE', 'AUTO LOOP', 'TOUCH FX', 'SAMPLER', 'SLICER', 'BOUNCE LOOP', 'NEURAL MIX', 'LOOPER']
# tag boxes, right-aligned under each pad (drawing; x0 of the box for the left deck)
TAG_X0 = [40.2, 59.9, 82.3, 103.9, 41.3, 57.8, 80.4, 105.2]
PAD_COL = {'deck_left': ['#fe737e', '#fece66', '#fdfd8b', '#b8f775'], 'deck_right': ['#61cffc', '#5285fd', '#8f5ddc', '#fd85fc']}
KEYS = [('mode', 'Mode (hold + pad: pad mode)', 'MODE', None, '#72b5f2', '17'), ('sync', 'Sync', 'SYNC', None, '#e6e669', '18'),
        ('cue', 'Cue', 'CUE', None, '#e66656', '19'), ('play', 'Play / Pause', None, 'play_pause', '#81e571', '20')]

for side, n in (('deck_left', 1), ('deck_right', 2)):
    PX = (lambda x: x) if n == 1 else (lambda x: round(x + PDX, 2))
    MX = (lambda x: x) if n == 1 else MIRROR
    jx = 60.5 if n == 1 else 60.5 + JDX
    add(id=f'{side}.jog', section=side, type='jog_wheel', name='Jog wheel (touch-sensitive top, rim bend)', manual_ref='12', x=jx, y=86.5,
        dia=95.0, ring_outer_dia=97.2, recess_dia=101.4, top_dia=88.3, h=7.0, shape='round', style='jog_compact_scalloped',
        scallops=15, scallop_len_mm=11.5, top_ring={'inner_dia': 83.2, 'outer_dia': 87.4, 'color': '#d9dadc'},
        centre_print={'dash_rings': [{'r0': 13.25, 'r1': 15.41, 'count': 64, 'w': 0.91}, {'r0': 15.65, 'r1': 17.07, 'count': 64, 'w': 1.13}],
                      'dash_color': '#e6e7ea', 'logo_dia': 18.0, 'logo': 'brand_mark (not drawn)', 'c': 'drw'}, top_color='#0c0c0d', touch='capacitive ("reacts to body tension", manual)',
        top_surface='smooth black plastic, satin', edge='sloped ring with 15 finger scallops (one every 24 degrees in the drawing)',
        profile='flat 88.3 mm top 7.0 mm above the panel; the side slopes down to 95 mm at the panel; sits in a 101.4 mm recess ring',
        function='touch top: scratch or hold; rim: pitch bend', shift_fn='quick search (manual)', conf=conf(h='drw'),
        note='same jog as the parent: every ring diameter re-measured on this drawing')
    lx = MX(16.0)
    add(id=f'{side}.loop', section=side, type='encoder', name='Loop encoder (push)', manual_ref='13', x=lx, y=136.5, dia=12.0, skirt_dia=13.5,
        top_dia=10.0, h=13.5, shape='round', style='encoder_small', label='LOOP', label_gap_mm=8.0, legend_mm=2.3,
        function='turn: loop size; push: loop on/off (SET)', conf=conf(h='drw', th=0.7))
    text(f'{side}.loop_size_set', 'SIZE \u25cb  \u25c9 SET', lx, 124.9, 1.35, '#e6e7ea', w=12)
    pr(id=f'{side}.loop_arc', kind='printed_arc', centre=[lx, 136.5], r=8.6, from_deg=135, to_deg=405, line_mm=0.7, color='#c9cacc', c='drw', src=MAN,
       note='white arc around the loop encoder, 7 to 5 o\'clock; grey in the maker render')
    text(f'{side}.loop_minus', '-', lx - 7.5, 142.3, 1.8, '#e6e7ea', w=2)
    text(f'{side}.loop_plus', '+', lx + 7.5, 142.3, 1.8, '#e6e7ea', w=2)
    add(id=f'{side}.shift', section=side, type='button', name='Shift', manual_ref='14', x=MX(104.0), y=138.5, w=14.0, d=6.0, h=1.7,
        hole={'w': 14.9, 'd': 6.9}, face={'w': 13.3, 'd': 5.3}, shape='rounded_rect', style='framed', light='#e8e8ea', cap_text='SHIFT',
        function='second layer', conf=conf(h='est', th=0.8), h_src=PARENT)
    add(id=f'{side}.pitch', section=side, type='pitch_fader', name=f'Tempo (pitch) fader, deck {n}', manual_ref='15', x=lx, y=180.5,
        slot={'x': lx, 'y0': 154.33, 'y1': 206.67, 'w': 3.04}, travel_mm=45,
        cap={'w': 14.1, 'd': 20.0, 'h': 10.8, 'color': '#1d1e21', 'finish': 'black, flared hat profile, white centre line'},
        scale={'x0': round(lx - 8.93, 2), 'x1': round(lx + 8.93, 2), 'y0': 157.96, 'y1': 203.04, 'tick_count': 11, 'pitch_mm': 4.51,
               'drawn_as': f'{side}.pitch_scale print', 'labels': ['-', '0%', '+']},
        h=10.8, shape='slot', style='pitch_45', label=None, orientation='vertical', centre_detent=True,
        function='tempo; minus at the top, plus toward the DJ', conf=conf(h='drw', th=0.6),
        note='45 mm travel: the printed scale spans 45.1 mm. The cap is 14.1 mm wide at the top, 14.5 mm at the foot, 20 mm deep, 10.8 mm tall (side view).')
    pr(id=f'{side}.pitch_scale', kind='printed_lines', rect=[round(lx - 8.93, 2), 157.96, round(lx + 8.93, 2), 203.04],
       y_list=[round(157.96 + i * 4.508, 2) for i in range(11)], line_mm=0.45, color='#c9cacc', c='drw', src=MAN,
       note='11 long tick lines across the slot (the slot hole is drawn over them); end ticks are thicker in the drawing')
    for yy in (157.96, 203.04):
        pr(id=f'{side}.pitch_end_{int(yy)}', kind='printed_line', rect=[round(lx - 8.93, 2), round(yy - 0.48, 2), round(lx + 8.93, 2), round(yy + 0.48, 2)], color='#e6e7ea', c='drw', src=MAN)
    tx = 26.4 if n == 1 else 288.6
    text(f'{side}.tempo_label', 'TEMPO', lx, 151.4, 1.9, '#e6e7ea', src=TP, c='photo')
    text(f'{side}.tempo_minus', '-', tx, 157.9, 2.2, '#e6e7ea', w=2, src=TP, c='photo')
    text(f'{side}.tempo_plus', '+', tx, 202.8, 2.2, '#e6e7ea', w=2, src=TP, c='photo')
    text(f'{side}.tempo_zero', '0%', tx, 180.5, 1.3, '#e6e7ea', w=3, src=TP, c='photo')
    text(f'{side}.tempo_up', '\u25b2', tx, 178.2, 1.3, '#e6e7ea', w=2, src=TP, c='photo')
    text(f'{side}.tempo_down', '\u25bc', tx, 182.8, 1.3, '#e6e7ea', w=2, src=TP, c='photo')
    for k in range(8):
        r, ci = divmod(k, 4)
        add(id=f'{side}.pad{k + 1}', section=side, type='performance_pad', name=f'Performance pad {k + 1}', manual_ref='16', x=PX(PAD_X[ci]), y=PAD_Y[r],
            w=18.0, d=18.0, h=1.7, hole={'w': 18.84, 'd': 18.84}, top={'w': 17.0, 'd': 17.0}, corner_r=1.4, shape='rounded_rect', style='pad_rgb', light='RGB',
            photo_color=PAD_COL[side][ci], mode=MODES[k], function=f'pad {k + 1}; with MODE held selects {MODES[k].lower()}',
            conf=conf(size='pub', h='est', th=1.0), h_src=PARENT, note='h kept from the parent (1.7 mm), not measured here')
        x0 = PX(TAG_X0[k]); x1 = PX(PAD_X[ci] + 8.0)
        ty = 169.9 if r == 0 else 191.4
        pr(id=f'{side}.pad{k + 1}_tag', kind='printed_frame', rect=[x0, round(ty - 0.85, 2), x1, round(ty + 0.85, 2)], line_mm=0.2, color='#e6e7ea', r=0.2, c='drw', src=MAN)
        pr(id=f'{side}.pad{k + 1}_tag_text', kind='printed_text', rect=[round(x0 + 1.6, 2), round(ty - 0.8, 2), round(x1 - 0.3, 2), round(ty + 0.8, 2)], text=MODES[k],
           text_size=1.05, align='right', color='#e6e7ea', c='drw', src=MAN)
        pr(id=f'{side}.pad{k + 1}_tag_icon', kind='printed_icon', rect=[round(x0 + 0.3, 2), round(ty - 0.6, 2), round(x0 + 1.5, 2), round(ty + 0.6, 2)], color='#e6e7ea', c='drw', src=MAN,
           note='small mode icon (a diagonal-split square in the drawing); drawn as a plain outline')
    for i, (cid, nm, txt, icon, col, ref) in enumerate(KEYS):
        add(id=f'{side}.{cid}', section=side, type='button', name=nm, manual_ref=ref, x=PX(PAD_X[i]), y=202.0, w=18.0, d=10.0, h=1.7,
            hole={'w': 18.9, 'd': 10.9}, face={'w': 17.3, 'd': 9.3}, shape='rounded_rect', style='framed', light=col, cap_text=txt, cap_icon=icon,
            function=['hold + pad: choose the pad mode', 'sync tempo to the other deck', 'cue', 'play / pause'][i], conf=conf(h='est', th=0.8), h_src=PARENT)
    mid = 73.05 if n == 1 else 242.04
    text(f'{side}.perf_modes', 'PERFORMANCE MODES', mid, 145.7, 1.7, '#e6e7ea', w=22)
    pr(id=f'{side}.perf_rule_l', kind='printed_line', rect=[PX(31.9), 145.55, PX(60.4), 145.85], color='#c9cacc', c='drw', src=MAN)
    pr(id=f'{side}.perf_rule_r', kind='printed_line', rect=[PX(85.7), 145.55, PX(114.2), 145.85], color='#c9cacc', c='drw', src=MAN)
    pr(id=f'{side}.jog_recess', kind='recess_ring', centre=[jx, 86.5], r0=47.5, r1=50.7, color='#0b0b0c', c='drw', src=MAN)
    pr(id=f'{side}.jog_logo', kind='brand_mark', centre=[jx, 86.5], r=9.0, note='maker mark in the centre of the jog; leave blank', c='drw', src=MAN)
    a0, a1 = (206, 244) if n == 1 else (-64, -26)
    pr(id=f'{side}.skip_band', kind='printed_arc', centre=[jx, 86.5], r=52.3, from_deg=a0, to_deg=a1, line_mm=2.6, color='#3c3c3e', c='drw', src=MAN,
       note='grey band outside the jog recess carrying SKIP')
    import math
    am = math.radians((a0 + a1) / 2)
    text(f'{side}.skip_text', 'SKIP', round(jx + 52.3 * math.cos(am), 2), round(86.5 + 52.3 * math.sin(am), 2), 1.6, '#d8d9db', w=6, rot_deg=(a0 + a1) / 2 + 90)

pr(id='deck_left.maker_logo', kind='brand_mark', rect=[13.8, 28.1, 51.7, 34.1], note='maker logo; leave blank', c='drw', src=MAN)
pr(id='deck_right.partner_logo', kind='brand_mark', rect=[269.5, 27.0, 301.5, 34.6], note='software partner logo; leave blank', c='drw', src=MAN)

# ================= mixer =================
for n, cx in ((1, 130.0), (2, 185.0)):
    for nm, y, ref in (('high', 32.0, '2'), ('low', 55.6, '3')):
        add(id=f'mixer.{nm}_{n}', section='mixer', type='knob', name=f'{nm.title()} EQ, channel {n} (Neural Mix: {"vocals" if nm == "high" else "harmonic"})',
            manual_ref=ref, x=cx, y=y, dia=12.0, skirt_dia=13.26, h=13.8, shape='round', style='knob_pointer',
            scale={'arc': True, 'gap_mm': 1.9, 'color': '#3c3c3f'}, function=f'{nm} EQ band; in Neural Mix mode {"vocals" if nm == "high" else "harmonic"}',
            conf=conf(h='drw', th=0.7))
        text(f'mixer.{nm}_{n}_minus', '-', cx - 5.8, y + 6.4, 1.4, GREY, w=1.5)
        text(f'mixer.{nm}_{n}_plus', '+', cx + 5.8, y + 6.4, 1.4, GREY, w=1.5)
    add(id=f'mixer.filter_{n}', section='mixer', type='knob', name=f'Filter, channel {n} (Neural Mix: drums)', manual_ref='4', x=cx, y=79.2, dia=16.0,
        skirt_dia=17.26, h=13.8, shape='round', style='knob_pointer', scale={'arc': True, 'gap_mm': 0.8, 'color': '#3c3c3f'},
        function='bipolar filter; in Neural Mix mode drums', conf=conf(h='drw', th=0.7))
    for t, y in (('HIGH // VOCALS', 42.0), ('LOW // HARMONIC', 65.55), ('FILTER // DRUMS', 90.3)):
        text(f'mixer.{t.split()[0].lower()}_{n}_legend', t, cx, y, 1.75, '#e6e7ea', w=20)
    pr(id=f'mixer.filter_{n}_dots', kind='printed_pattern', rect=[117.6, 67.2, 142.4, 92.4] if n == 1 else [172.6, 67.2, 197.4, 92.4], step_mm=1.25, dot_mm=0.45,
       color='#3a3a3c', c='drw', src=MAN, note='dot screen behind the filter knob')
    add(id=f'mixer.fx_paddle_{n}', section='mixer', type='paddle_lever', name=f'FX paddle, deck {n} (push: FX ON latched, pull: FX HOLD momentary)', manual_ref='6',
        x=cx, y=112.0, w=16.0, d=6.0, h=9.7, cap={'color': '#0b0b0c', 'finish': 'glossy black curved rocker'}, light='#38b4ec',
        well={'rect': [cx - 10.0, 97.0, cx + 10.0, 127.0], 'bezel': [round(cx - 10.17, 2), 96.83, round(cx + 10.17, 2), 127.17]},
        function='FX ON (push away, latches) / FX HOLD (pull toward you, momentary)', shape='rocker', style='paddle_rocker',
        conf=conf(size='drw', h='drw', th=1.0), note='rocker shape and the light-blue stripe from the real photo (bonedo 14); top 9.7 mm above the panel (side view)')
    pr(id=f'mixer.fx_paddle_{n}_well', kind='recess', rect=[cx - 10.0, 97.0, cx + 10.0, 127.0], r=1.0, color='#050506', c='drw', src=MAN)
    text(f'mixer.fx_on_{n}', 'FX ON', cx, 94.8, 1.7, DARK, w=10)
    text(f'mixer.fx_hold_{n}', 'FX HOLD', cx, 129.3, 1.7, DARK, w=12)
    add(id=f'mixer.channel_fader_{n}', section='mixer', type='channel_fader', name=f'Channel {n} fader', manual_ref='9', x=round(cx + 6.0 if n == 1 else cx - 6.0, 2), y=160.0,
        slot={'x': round(cx + 6.0 if n == 1 else cx - 6.0, 2), 'y0': 133.83, 'y1': 186.17, 'w': 3.04}, travel_mm=45,
        cap={'w': 20.0, 'd': 10.0, 'h': 17.1, 'color': '#1d1e21', 'finish': 'black fin cap, white index line'},
        scale={'x0': round((136.0 if n == 1 else 179.0) - 11.14, 2), 'x1': round((136.0 if n == 1 else 179.0) + 11.14, 2), 'y0': 137.45, 'y1': 182.55, 'tick_count': 11,
               'drawn_as': f'mixer.channel_fader_{n}_scale print'},
        h=17.1, shape='slot', style='channel_45', orientation='vertical', function='channel volume', conf=conf(h='drw', th=0.5))
    fx = 136.0 if n == 1 else 179.0
    pr(id=f'mixer.channel_fader_{n}_scale', kind='printed_lines', rect=[round(fx - 11.14, 2), 137.45, round(fx + 11.14, 2), 182.55],
       y_list=[round(137.45 + i * 4.51, 2) for i in range(11)], line_mm=0.45, color='#c9cacc', c='drw', src=MAN)
    add(id=f'mixer.load_{n}', section='mixer', type='button', name=f'Load deck {"A" if n == 1 else "B"}', manual_ref='8', x=149.5 if n == 1 else 165.5, y=55.5,
        dia=7.96, hole_dia=8.91, h=3.0, shape='round', style='round_text', light='#e8e8ea', cap_text='A' if n == 1 else 'B',
        function='load the selected track to the deck', conf=conf(h='est', th=1.5))
    add(id=f'mixer.cue_{n}', section='mixer', type='button', name=f'Headphone cue {"A" if n == 1 else "B"}', manual_ref='9', x=149.5 if n == 1 else 165.5, y=81.0,
        dia=7.96, hole_dia=8.91, h=3.0, shape='round', style='round_icon', light='#e8403f', cap_icon='headphones', ring={'outer_dia': 7.79, 'inner_dia': 6.2},
        function='send the channel to the headphones', shift_fn='Neural Mix mode (label under the key)', conf=conf(h='est', th=1.5),
        note='lit red ring and icon in the maker render; on the real unpowered unit the ring is light grey')
    text(f'mixer.cue_{n}_ab', 'A' if n == 1 else 'B', 149.5 if n == 1 else 165.5, 75.2, 1.7, '#e6e7ea', w=3, src=TP, c='photo')
    nx = 149.5 if n == 1 else 165.5
    pr(id=f'mixer.neural_{n}_tag', kind='printed_frame', rect=[round(nx - 5.0, 2), 86.85, round(nx + 5.0, 2), 88.7], line_mm=0.2, color='#c9cacc', r=0.2, c='drw', src=MAN)
    pr(id=f'mixer.neural_{n}_tag_text', kind='printed_text', rect=[round(nx - 4.8, 2), 86.95, round(nx + 4.8, 2), 88.6], text='NEURAL MIX', text_size=1.15, color='#c9cacc', c='drw', src=MAN)
    add(id=f'mixer.fx_select_{"left" if n == 1 else "right"}', section='mixer', type='button', name=f'FX select {"left" if n == 1 else "right"}', manual_ref='11',
        x=149.5 if n == 1 else 165.5, y=122.0, dia=7.96, hole_dia=8.91, h=3.0, shape='round', style='round_icon', light='#e8e8ea',
        cap_icon='arrow_left' if n == 1 else 'arrow_right', function='choose the effect', conf=conf(h='est', th=1.5))

add(id='mixer.browse', section='mixer', type='encoder', name='Browse encoder (push)', manual_ref='7', x=157.5, y=38.0, dia=15.0, ring_dia=18.5, h=13.8,
    shape='round', style='encoder_large', function='turn: browse the library; push: enter', shift_fn='back', conf=conf(h='est', th=1.5),
    note='knurled knob 14.94 mm; rings 18.5 / 19.7 mm in the drawing; height not drawn separately (est from the side view)')
add(id='mixer.fx_param', section='mixer', type='knob', name='FX parameter (dry / wet)', manual_ref='10', x=157.5, y=104.75, dia=12.0, skirt_dia=13.26, h=13.8,
    shape='round', style='knob_pointer no_pointer', pointer_color='#2f9be0', scale={'arc': True, 'gap_mm': 1.9, 'color': '#2a2a2c'},
    function='effect amount, dry to wet', conf=conf(h='drw', th=0.7), note='light-blue pointer line (maker render and bonedo 14); drawn by model/extra.js')
add(id='mixer.crossfader', section='mixer', type='crossfader', name='Crossfader', manual_ref='5', x=157.5, y=203.0,
    slot={'y': 203.0, 'x0': 131.65, 'x1': 183.35, 'w': 3.04}, travel_mm=45, cap={'w': 9.8, 'd': 20.0, 'h': 16.7, 'color': '#1d1e21', 'finish': 'black, flat top, white index line'},
    scale={'x': [135.02, 144.76, 157.5, 168.74, 179.98], 'drawn_as': 'mixer.crossfader_ticks prints'}, h=16.7, shape='slot', style='crossfader_45',
    orientation='horizontal', function='blend channel 1 and 2', conf=conf(h='drw', th=0.5))
pr(id='mixer.crossfader_ticks_outer', kind='printed_lines', x=[135.02, 179.98], y=[191.19, 214.81], line_mm=0.5, color='#e6e7ea', c='drw', src=MAN,
   note='outer ticks run 191.2 to 214.8 mm; the slot is drawn over them')
pr(id='mixer.crossfader_ticks_inner', kind='printed_lines', x=[144.76, 168.74], y=[194.01, 211.99], line_mm=0.5, color='#e6e7ea', c='drw', src=MAN)
pr(id='mixer.crossfader_tick_centre', kind='printed_lines', x=[157.5], y=[191.19, 214.81], line_mm=0.5, color='#e6e7ea', c='drw', src=MAN)

# mixer prints
pr(id='mixer.line_left', kind='printed_line', rect=[117.36, 25.29, 117.66, 207.86], color='#5c5c5e', c='drw', src=MAN, note='grey border line of the mixer section')
pr(id='mixer.line_right', kind='printed_line', rect=[197.34, 25.29, 197.64, 207.86], color='#5c5c5e', c='drw', src=MAN)
for n, R in ((1, [113.32, 25.29, 117.51, 45.59]), (2, [197.49, 25.29, 201.68, 45.59])):
    pr(id=f'mixer.channel{n}_box', kind='printed_box', rect=R, color='#838385', c='drw', src=MAN)
    pr(id=f'mixer.channel{n}_text', kind='printed_text', rect=R, text=f'CHANNEL {n}', rotate=True, rot_deg=None if n == 1 else 180, text_size=1.7, color=DARK, c='drw', src=MAN,
       note='CHANNEL 1 reads bottom to top, CHANNEL 2 top to bottom')
pr(id='mixer.browse_frame_l', kind='printed_line', rect=[141.42, 25.29, 141.72, 66.45], color='#3a3a3c', c='drw', src=MAN)
pr(id='mixer.browse_frame_r', kind='printed_line', rect=[173.47, 25.29, 173.77, 66.45], color='#3a3a3c', c='drw', src=MAN)
pr(id='mixer.browse_ring', kind='printed_arc', centre=[157.5, 37.92], r=11.76, from_deg=0, to_deg=360, line_mm=3.72, color='#6e6e70', c='drw', src=MAN,
   note='grey printed ring (r 9.9 to 13.6) with BROWSE / ENTER / BACK')
text('mixer.browse_text', '\u25cb BROWSE', 149.2, 29.6, 1.3, '#e6e7ea', w=8, rot_deg=-42)
text('mixer.enter_text', '\u25c9 ENTER', 165.8, 29.6, 1.3, '#e6e7ea', w=8, rot_deg=42)
text('mixer.back_text', '\u25c9 BACK', 157.5, 49.6, 1.3, '#e6e7ea', w=8)
text('mixer.load_text', 'LOAD', 157.5, 55.5, 1.6, '#e6e7ea', w=6)
text('mixer.cue_text', 'CUE', 157.5, 81.5, 1.6, '#e6e7ea', w=5)
pr(id='mixer.neuralmix_logo', kind='brand_mark', rect=[145.5, 67.3, 169.6, 70.3], note='software feature logo; leave blank', c='drw', src=MAN)
pr(id='mixer.fx_plate', kind='printed_fill', rect=[117.45, 91.85, 197.55, 131.54], color=PLATE, c='drw', src=MAN, note='grey FX section plate (colour from the maker render)')
pr(id='mixer.fx_tab', kind='printed_fill', rect=[145.0, 90.6, 170.0, 92.2], color=PLATE, r=0.6, c='drw', src=MAN, note='tab carrying FX SECTION')
text('mixer.fx_section', 'FX SECTION', 157.5, 92.9, 1.9, DARK, w=16)
text('mixer.fx_dry', 'DRY', 150.5, 112.5, 1.2, DARK, w=4)
text('mixer.fx_wet', 'WET', 164.5, 112.5, 1.2, DARK, w=4)
text('mixer.fx_param_text', 'FX PARAM', 157.5, 114.74, 1.8, DARK, w=12)
pr(id='mixer.fx_select_box', kind='printed_box', rect=[145.5, 128.45, 169.5, 130.15], color='#2a2a2c', text='\u25c0 FX SELECT \u25b6', text_size=1.25, text_color='#e6e7ea', c='drw', src=MAN)
pr(id='mixer.model_name', kind='brand_mark', rect=[149.5, 137.0, 165.5, 141.0], note='model name in large letters; leave blank', c='drw', src=MAN)
pr(id='mixer.dock_slot', kind='recess', rect=[13.7, 3.7, 301.2, 25.3], r=2.0, color='#0d0d0e', c='drw', src=MAN,
   note='docking slot opening (tablet stand); model/extra.js cuts it as a real trough')
for t, y in (('USB', 41.07), ('iOS', 107.99)):
    pr(id=f'edge_print_left.{t.lower()}', kind='printed_text', rect=[5.3, round(y - 4.0, 2), 7.1, round(y + 4.0, 2)], text=t, rotate=True, rot_deg=180, text_size=1.55,
       color=GREY, c='drw', src=MAN, note='vertical text near the left edge marking the side ports; reads top to bottom')
    pr(id=f'edge_print_left.{t.lower()}_tick', kind='printed_line', rect=[3.6, round(y - 0.12, 2), 4.6, round(y + 0.12, 2)], color=GREY, c='drw', src=MAN)
for t, y in (('MASTER OUT', 41.26), ('MASTER VOL', 62.76), ('CUE MIX', 77.27), ('CUE VOL', 91.74), ('HEADPHONES', 105.57)):
    pr(id=f'edge_print_right.{t.lower().replace(" ", "_")}', kind='printed_text', rect=[309.7, round(y - 6.0, 2), 311.5, round(y + 6.0, 2)], text=t, rotate=True,
       text_size=1.55, color=GREY, c='drw', src=MAN, note='vertical text near the right edge beside the side controls; reads bottom to top')
    pr(id=f'edge_print_right.{t.lower().replace(" ", "_")}_tick', kind='printed_line', rect=[312.3, round(y - 0.12, 2), 313.3, round(y + 0.12, 2)], color=GREY, c='drw', src=MAN)

# ================= side panels (y from the rear edge, z up from the desk) =================
SIDE_SRC = MAN + ' (LEFT PANEL / RIGHT PANEL views)'
side_conf = {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.4, 'size': 0.4}}
left_panel = [
    {'id': 'left.kensington', 'name': 'Kensington lock slot', 'type': 'socket', 'manual_ref': '24', 'y': 14.0, 'z': 16.0, 'w': 3.0, 'hgt': 6.0, 'style': 'kensington', 'label': 'lock icon'},
    {'id': 'left.usb_b', 'name': 'USB-B PC / power port', 'type': 'socket', 'manual_ref': '23', 'y': 41.0, 'z': 12.6, 'w': 12.8, 'hgt': 11.8, 'opening': {'w': 8.0, 'hgt': 7.5}, 'style': 'usb_b', 'label': 'PC / POWER'},
    {'id': 'left.source_switch', 'name': 'USB source switch (PC / iOS)', 'type': 'switch', 'manual_ref': '22', 'y': 59.0, 'z': 12.1, 'w': 6.4, 'hgt': 4.9, 'protrude': 1.6, 'shape': 'slide',
     'positions': 2, 'style': 'slide_2pos', 'label': 'PC  iOS', 'note': 'protrusion 1.6 mm kept from the parent (est); nothing passes x = 0 in this drawing'},
    {'id': 'left.usb_a', 'name': 'USB-A port for iOS / Android', 'type': 'socket', 'manual_ref': '21', 'y': 108.0, 'z': 11.0, 'w': 15.3, 'hgt': 7.8, 'opening': {'w': 11.0, 'hgt': 5.0}, 'style': 'usb_a', 'label': 'iOS'},
]
right_panel = [
    {'id': 'right.master_out_r', 'name': 'Master out R (RCA, red)', 'type': 'socket', 'manual_ref': '25', 'y': 34.0, 'z': 13.6, 'dia': 10.0, 'sleeve_dia': 8.3, 'protrude': 2.3, 'style': 'rca_red', 'label': 'MASTER OUT'},
    {'id': 'right.master_out_l', 'name': 'Master out L (RCA, white)', 'type': 'socket', 'manual_ref': '25', 'y': 48.0, 'z': 13.6, 'dia': 10.0, 'sleeve_dia': 8.3, 'protrude': 2.3, 'style': 'rca_white', 'label': 'MASTER OUT'},
    {'id': 'right.master_vol', 'name': 'Master volume', 'type': 'knob', 'manual_ref': '26', 'y': 62.5, 'z': 13.6, 'dia': 9.0, 'protrude': 9.9, 'style': 'side_knob_pointer', 'label': 'MASTER VOL', 'scale': '-inf .. max, dots'},
    {'id': 'right.cue_mix', 'name': 'Headphone cue mix', 'type': 'knob', 'manual_ref': '27', 'y': 77.0, 'z': 13.6, 'dia': 9.0, 'protrude': 9.9, 'style': 'side_knob_pointer', 'label': 'CUE MIX', 'scale': 'cue .. mst, dots'},
    {'id': 'right.cue_vol', 'name': 'Headphone volume', 'type': 'knob', 'manual_ref': '28', 'y': 91.5, 'z': 13.6, 'dia': 9.0, 'protrude': 9.9, 'style': 'side_knob_pointer', 'label': 'CUE VOL', 'scale': '-inf .. max, dots'},
    {'id': 'right.headphones', 'name': 'Headphones out, 3.5 mm', 'type': 'socket', 'manual_ref': '29', 'y': 105.5, 'z': 9.6, 'dia': 5.78, 'hole_dia': 3.5, 'protrude': 0.6, 'style': 'jack_3_5', 'label': 'headphones icon'},
]
for c in left_panel + right_panel:
    c['surface'] = c['id'].split('.')[0]; c['conf'] = side_conf; c['src'] = SIDE_SRC; c['print_label'] = False  # the face prints carry the legends at their drawn spots
# manual_ref numbers for the side items are the drawing's callouts as read; the top callouts are 1-20


def main(parent_path, sources_path, out):
    d = copy.deepcopy(json.load(open(parent_path)))
    sources = json.load(open(sources_path))
    d['id'] = 'reloop-buddy'; d['generated'] = '2026-12-18'; d['schema_version'] = '1.1'
    d['identity'] = {
        'brand': 'Reloop', 'model': 'Buddy',
        'maker': 'Reloop (Global Distribution GmbH & Co. KG, Muenster, Germany)',
        'category': 'controller', 'decks': 2, 'mixer_channels': 2,
        'year_released': V(2021, '3p', BON, 'bonedo test dated 2021-02-03; DJ Mag review (hosted by the maker) says "Released in 2022"; Thomann lists it "available since May 2023"; manual REV 1.1 is (c) 2020'),
        'item_no': V('243599', 'pub', 'raw/sources.json', 'maker image file names 243599_Reloop_*; Thomann item 567228'),
        'naming': 'Show as "in the style of a compact 2-channel DJ controller"; never as the maker\'s or as affiliated.',
        'software': V('Algoriddim djay Pro (iOS, iPadOS, Android, Mac, Windows)', 'pub', VS, 'djay only; the Serato hardware page for this unit is 404'),
        'variants': {'variant_of': 'reloop-ready', 'note': 'Same 315 x 220 mm chassis, top plate lip, jog wheels, channel faders, crossfader and side panels as the Reloop Ready '
                     '(re-measured on this unit\'s own drawing). Differences: a tablet docking slot across the rear, 8 smaller pads per deck (18 vs 23 mm), '
                     '45 mm pitch faders on the outer edges (Ready: 60 mm in the mixer), loop encoders beside the jogs, one FX section with two paddles and an FX knob '
                     '(Ready: two FX units with three keys each), two-band EQ plus filter with Neural Mix legends, no gain knobs, round LOAD and CUE keys, djay-only software.',
                     'parent_files_copied': ['dossier.json (as work/parent-reloop-ready-dossier.json; start point)'],
                     'parent_has_no_extra_js': 'reloop-ready has no model/extra.js (its model is an older standalone build); this unit\'s model/extra.js is new'},
        'sibling': 'Reloop Ready (same chassis, Serato DJ Lite, 23 mm pads)',
    }
    b = d['body']
    b['published'] = {
        'width_mm': V(325, 'pub', PAGE), 'depth_mm': V(220, 'pub', PAGE), 'height_mm': V(48, 'pub', PAGE),
        'weight_kg': V(1.042, 'pub', 'raw/manuals/reloop-buddy_instruction-manual.pdf', 'manual technical data; the product page writes "1,042 kg"'),
        'conflicts': [
            'Weight: 1.042 kg (maker manual and product page), 1.1 kg (Thomann spec list), 1.2 kg (Thomann data block, likely shipping), "just over 1 kg" (DJ Mag).',
            'Width 325 mm counts the side knobs: the body is 315.0 mm and the right-side knobs stand 9.95 mm proud (drawing), 324.95 mm.',
            'Height 48 mm is more than the drawing shows: top face 29.0 mm plus the tallest cap 17.1 mm (channel faders) = 46.1 mm.',
            'Release: 2021 (bonedo test 2021-02-03), "2022" (DJ Mag), on sale at Thomann "since May 2023".',
            'Software: djay Pro (maker comparison page) vs "djay LE" (Thomann).',
            'Tablet slot: "up to 12.9 inch" (maker) vs "up to 12 inches" (DJ Mag).',
        ]}
    b['measured'] = {
        'top_face_width_mm': V(315.0, 'drw', MAN), 'top_face_depth_mm': V(220.0, 'pub', MAN, 'the drawing is scaled so this equals the published depth'),
        'overall_width_with_side_knobs_mm': V(324.95, 'drw', MAN),
        'top_face_above_desk_mm': V(TOPZ, 'drw', MAN, 'both side views'),
        'top_plate_lip_mm': {'z0': 25.5, 'z1': 29.0, 'c': 'drw', 'src': MAN, 'note': 'same 3.5 mm lip band as the parent'},
        'wall_draft_mm': {'at_z': [25.5, 1.9, 1.0], 'inset': [0.0, 2.1, 3.1], 'c': 'drw', 'src': MAN, 'note': 'walls lean in toward the bottom, then round off (same as the parent)'},
        'feet_height_mm': V(1.0, 'drw', MAN),
        'tallest_part_above_top_mm': V(17.1, 'drw', MAN, 'channel fader caps (side view top 46.1 mm above the desk)'),
        'scale_checks': [
            'Body outline 451.92 x 315.63 pt -> 315.0 x 220.0 mm; drawn circles have equal width and height, so x and y share one scale.',
            'Overall width with side knobs 324.95 mm, maker says 325 mm (0.02 %).',
            'Pads: cap measures 18.0 mm, maker comparison page says 18 x 18 mm.',
            'Channel faders: printed scale spans 45.1 mm; pitch scale 45.08 mm; crossfader ticks 44.96 mm (no published Buddy fader length).',
            'Maker top render (reloop_TP.jpg): body 1505 x 1050 px -> 4.778 and 4.773 px/mm, the same 315 x 220 mm within 0.1 %.',
            'Thomann-hosted manual REV 1.1 page 3: same outline and geometry; only the logo artwork, the model wordmark and the browse ring path differ.',
        ]}
    b['silhouette_top'] = {'shape': 'rounded rectangle', 'corner_radius_mm': V(3.0, 'drw', MAN, 'corner arcs 2.93 mm'),
                           'outline_mm': [[0, 0], [W, 0], [W, D], [0, D]],
                           'extras': 'plain slab with a docking slot across the rear; side knobs and RCA jacks stick out of the right end'}
    b['modules'] = [{'id': 'deck_left', 'rect': [0, 25.3, 117.51, D]}, {'id': 'mixer', 'rect': [117.51, 25.3, 197.49, D]},
                    {'id': 'deck_right', 'rect': [197.49, 25.3, W, D], 'note': 'pads and keys = left ones moved 169.0 mm; jog moved 194.0 mm; loop encoder, pitch fader and shift mirrored'},
                    {'id': 'dock', 'rect': [13.7, 3.7, 301.2, 25.3]}]
    b['seams'] = [{'note': 'the top is one plate; the deck/mixer lines are printed', 'c': 'photo', 'src': REAL_TOP},
                  {'note': 'the top plate meets the lower shell at z = 25.5 mm all round', 'c': 'drw', 'src': MAN}]
    b['docking_slot'] = {
        'opening_rect_mm': V([13.7, 3.7, 301.2, 25.3], 'drw', MAN, 'trough outline in the top view; corners about r 2'),
        'profile_yz_mm': V([[3.7, 29.0], [14.1, 16.5], [14.1, 16.0], [15.6, 16.0], [15.6, 22.0], [17.8, 22.0], [25.3, 22.0], [25.3, 29.0]], 'est', MAN,
                           'y positions of the lines from the drawing (3.7 rear edge, 14.1 foot of the sloped back, 15.6 / 17.8 lip, 25.3 front edge); depths estimated from the right-end photo (bonedo 11)'),
        'stops_x_mm': [67.5, 127.5, 187.5, 247.5], 'stops_note': 'four small 2.2 x 2 mm stops on the slot lip at y 15.8-17.8 (drawing)',
        'holds': V('smartphones and tablets up to 12.9 inch', 'pub', PAGE), 'note': 'callout 1 in the manual (docking station)'}
    b['front_fascia'] = {'print': 'embossed maker logo on the front face, left of centre (maker 3/4 CGI thomann_567228_21740057_800.jpg); not drawn', 'controls': []}
    b['feet'] = {'count': 4, 'shape': 'rectangular rubber strips',
                 'size_mm': V([8.0, 18.0], 'drw', MAN, 'length 18 mm (y 14-32 and 169-187) in both side views; width 8 mm from the parent, not confirmed'),
                 'height_mm': V(1.0, 'drw', MAN),
                 'centres_mm': [{'x': 7.0, 'y': 23.0}, {'x': 308.0, 'y': 23.0}, {'x': 7.0, 'y': 178.0}, {'x': 308.0, 'y': 178.0}],
                 'conf': {'pos': 'est', 'tol_mm': {'pos': 2.0}}, 'src': PARENT + ' (x); y from ' + MAN}
    b['underside'] = {'note': 'no underside photo or drawing of this unit found', 'c': 'est', 'src': None}
    b['side_insets'] = [
        {'face': 'left', 'y0': 29.6, 'y1': 65.4, 'z0': 1.9, 'z1': 21.0, 'r_top': 2.4, 'holds': ['usb_b', 'source_switch'], 'c': 'drw', 'src': SIDE_SRC},
        {'face': 'left', 'y0': 95.6, 'y1': 120.4, 'z0': 1.9, 'z1': 21.0, 'r_top': 2.4, 'holds': ['usb_a'], 'c': 'drw', 'src': SIDE_SRC},
        {'face': 'right', 'y0': 23.3, 'y1': 113.7, 'z0': 1.0, 'z1': 22.3, 'r_top': 2.4, 'holds': ['rca x2', 'knobs x3', 'headphones'], 'c': 'drw', 'src': SIDE_SRC}]
    b['top_plate_finish'] = 'matte black; white and grey legends; a mid-grey FX plate in the mixer'
    b['engine'] = {'legend_color': '#e6e7ea', 'legend_dim_color': '#8c8c8e', 'top_roughness': 0.8}
    b.pop('end_caps', None); b['end_caps'] = None

    d['materials'] = [
        {'part': 'housing (top plate and shell)', 'material': V('plastic', 'est', PARENT), 'finish': 'matte black', 'color': '#1b1b1d',
         'color_src': V('#1b1b1d', 'photo', TP, 'maker render samples #191919-#1b1b1b')},
        {'part': 'FX plate print', 'material': V('printed', 'photo', FX_PHOTO), 'finish': 'mid grey with black legends', 'color': PLATE},
        {'part': 'knob caps', 'material': V('plastic', 'est', PARENT), 'finish': 'black, ribbed, white pointer (FX knob: light-blue pointer)', 'color': '#161618'},
        {'part': 'performance pads', 'material': V('silicone rubber', 'est', PARENT), 'finish': 'translucent white when off (bonedo 13n), RGB lit',
         'color': 'clear white off, RGB lit', 'src': PADS_PHOTO},
        {'part': 'keys', 'material': V('rubber caps', 'photo', PADS_PHOTO), 'finish': 'dark grey caps with white legends; lit frames in the maker render', 'color': '#141416'},
        {'part': 'FX paddles', 'material': V('glossy plastic rocker', 'photo', FX_PHOTO), 'finish': 'black gloss, light-blue stripe', 'color': '#0b0b0c'},
        {'part': 'jog top', 'material': V('plastic, touch-sensing', 'est', PARENT), 'finish': 'satin black with a light grey ring', 'color': '#121214'},
        {'part': 'fader caps', 'material': V('plastic', 'est', PARENT), 'finish': 'black, white index line', 'color': '#1d1e21'},
        {'part': 'feet', 'material': V('rubber', 'est', PARENT), 'finish': 'black', 'color': '#0f0f10'},
    ]
    d['specs'] = {
        'audio': {'sample_rate_bits': V('24 bit / 48 kHz', 'pub', 'raw/manuals/reloop-buddy_instruction-manual.pdf'),
                  'frequency_response': V('20 Hz - 20 kHz', 'pub', 'raw/manuals/reloop-buddy_instruction-manual.pdf'),
                  'snr_db': V(95, 'pub', 'raw/manuals/reloop-buddy_instruction-manual.pdf', 'USB'),
                  'thd': V('< 0.1 %', 'pub', 'raw/manuals/reloop-buddy_instruction-manual.pdf')},
        'power': V('DC 5 V, > 2 A over USB-B; optional PSU item 243382 (5 V 2.1 A)', 'pub', 'raw/manuals/reloop-buddy_instruction-manual.pdf'),
        'outputs': V('Master out RCA; headphones 3.5 mm', 'pub', 'raw/manuals/reloop-buddy_instruction-manual.pdf'),
        'connectivity': V('USB-B to computer; USB-A for iOS / Android devices; PC / iOS switch', 'pub', PAGE),
        'weight_kg': {'manual': V(1.042, 'pub', 'raw/manuals/reloop-buddy_instruction-manual.pdf'), 'product_page': V(1.042, 'pub', PAGE, 'written "1,042 kg"'),
                      'thomann_spec_list': V(1.1, '3p', THO), 'thomann_data_block': V(1.2, '3p', THO), 'djmag': V('just over 1 kg', '3p', DJMAG)},
        'dimensions_mm': V([325, 220, 48], 'pub', PAGE, 'W x D x H; Thomann gives 325 x 48 x 220 (W x H x D)'),
        'pads': V('8 RGB pads per deck, 18 x 18 mm; 8 modes: hot cue, auto loop, touch FX, sampler, slicer, bounce loop, Neural Mix, looper', 'pub', VS),
        'box_contents': V('controller, USB cable, RCA cable, manual', 'pub', 'raw/manuals/reloop-buddy_instruction-manual.pdf'),
        'price': {'maker_eur': V(219.99, 'pub', VS), 'thomann_gbp': V(188, '3p', THO), 'djmag_gbp': V(215, '3p', DJMAG), 'bonedo_eur': V(219, '3p', BON)},
        'reviews': {'bonedo': V('4 / 5 (Peter Westermeier, 2021-02-03)', '3p', BON), 'djmag': V('8.4 / 10', '3p', DJMAG)},
    }
    d['io'] = [
        {'panel': 'left', 'id': 'left.kensington', 'type': 'kensington', 'role': 'Kensington lock slot', 'count': 1},
        {'panel': 'left', 'id': 'left.usb_b', 'type': 'usb_b', 'role': 'USB-B computer and power', 'count': 1},
        {'panel': 'left', 'id': 'left.source_switch', 'type': 'slide_2pos', 'role': 'USB source switch (PC / iOS)', 'count': 1},
        {'panel': 'left', 'id': 'left.usb_a', 'type': 'usb_a', 'role': 'USB-A for iOS / Android devices', 'count': 1},
        {'panel': 'right', 'id': 'right.master_out_r', 'type': 'rca_red', 'role': 'Master out R (RCA)', 'count': 1},
        {'panel': 'right', 'id': 'right.master_out_l', 'type': 'rca_white', 'role': 'Master out L (RCA)', 'count': 1},
        {'panel': 'right', 'id': 'right.headphones', 'type': 'jack_3_5', 'role': 'Headphones out, 3.5 mm', 'count': 1},
    ]
    it = d.get('internals') or {}
    if isinstance(it, dict):
        it = {k: v for k, v in it.items()}
        it['note'] = 'Function level only; no teardown, service manual or FCC photos of this unit (USB only, no radio). Kept from the parent where generic: ' + PARENT + '.'
        d['internals'] = it
    d['models_3d'] = {'exact': None, 'nearest': [], 'searched': ['Sketchfab API ("reloop buddy": 0 results)'],
                      'technique_refs': 'see /mnt/project-files/gear-builder/refs3d/TECHNIQUES.md (compact controller slabs, fin fader caps)'}
    d['reference_files'] = [{k: s.get(k) for k in ('file', 'url', 'page_url', 'kind', 'view', 'source_type', 'owner', 'pixels', 'notes')} for s in sources if s.get('file')]
    d['reference_links'] = [
        {'url': 'https://www.reloop.com/reloop-buddy', 'kind': 'product', 'owner': 'Reloop', 'notes': 'product page (saved as raw/pages/reloop_buddy_product-page.txt)'},
        {'url': 'https://www.reloop.com/buddy-vs-ready', 'kind': 'comparison', 'owner': 'Reloop', 'notes': 'Buddy vs Ready table (saved)'},
        {'url': 'https://serato.com/dj/hardware/reloop-buddy', 'kind': 'partner', 'owner': 'Serato', 'notes': '404: djay-only controller'},
        {'url': 'https://api.sketchfab.com/v3/search?type=models&q=reloop%20buddy', 'kind': 'model', 'owner': 'Sketchfab', 'notes': '0 results'},
        {'url': 'https://fccid.io/search.php?q=reloop', 'kind': 'part', 'owner': 'fccid.io', 'notes': 'no Buddy grantee; USB-only device'},
        {'url': 'https://www.digitaldjtips.com/reloop-buddy-review/', 'kind': 'review', 'owner': 'Digital DJ Tips', 'notes': '404 (guessed URL)'},
    ]
    d['top_panel'] = {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': prints,
                      'print_source': 'legends placed from the drawing (positions) and the maker top render / bonedo photos (colours, legends the drawing leaves out: TEMPO, 0 %, A / B)'}
    d['left_panel'] = {'size_mm': [D, TOPZ], 'controls': left_panel,
                       'prints': [{'text': 'PC / POWER', 'y': 41.0, 'z': 4.3}, {'text': 'PC', 'y': 56.8, 'z': 4.3}, {'text': 'iOS', 'y': 61.2, 'z': 4.3},
                                  {'text': 'iOS', 'y': 108.0, 'z': 4.3}, {'icon': 'lock', 'y': 14.0, 'z': 7.8}]}
    d['right_panel'] = {'size_mm': [D, TOPZ], 'controls': right_panel,
                        'prints': [{'text': 'MASTER OUT', 'y': 40.8, 'z': 3.8}, {'text': 'MASTER VOL', 'y': 62.6, 'z': 3.8}, {'text': 'CUE MIX', 'y': 77.2, 'z': 3.8},
                                   {'text': 'CUE VOL', 'y': 91.3, 'z': 3.8}, {'icon': 'headphones', 'y': 105.5, 'z': 15.1}]}
    d['front_panel'] = {'controls': [], 'prints': [{'kind': 'brand_mark', 'rect_xz': [62.0, 6.0, 128.0, 20.0], 'c': 'photo', 'src': 'raw/photos-retailer/thomann_567228_21740057_800.jpg',
                                                    'note': 'embossed maker logo, left of centre; position read roughly off the 3/4 render; leave blank'}]}
    d['rear_panel'] = {'controls': [], 'prints': [], 'note': 'plain rear face; the docking slot opens upward, not through the rear'}
    d['gaps'] = [
        'No underside photo or drawing: feet width and x positions are the parent\'s.',
        'Docking slot depths (floor and lip heights) estimated from photos; only the plan lines are drawn.',
        'Pad, key and browse-knob heights not drawn separately; kept from the parent or estimated.',
        'No teardown, service manual, schematic, MIDI chart or FCC photos: internals are function level only.',
        'No 3D model of this unit anywhere searched.',
        'Pad and key lit colours are as rendered by the maker; actual colours are set by software.',
        'Published height 48 mm is 1.9 mm more than the drawing shows (46.1 mm).',
    ]
    d['confidence_tags'] = d.get('confidence_tags')
    json.dump(d, open(out, 'w'), indent=1, ensure_ascii=False)
    print('controls', len(controls), 'prints', len(prints), 'left', len(left_panel), 'right', len(right_panel))


if __name__ == '__main__':
    main(*sys.argv[1:4])
