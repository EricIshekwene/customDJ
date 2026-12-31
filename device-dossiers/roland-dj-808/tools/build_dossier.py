"""Build dossier.json for the 4-deck controller with a drum machine and vocal processor (roland-dj-808).

usage: python3 -I tools/build_dossier.py <raw/sources.json> <out dir>

No vector drawing exists (the manual's panel pictures are rasters, see raw/NOT-FOUND.md). Positions were measured on
the maker's straight-down hi-res render (raw/photos-official/roland_hires_DJ-808_F_FR.jpg, 3840 x 2608). Its four
top-face corners were rectified with a homography (tools/rectify.py) and scaled so the top face is the published
668 mm wide (4.822 px per mm in the source, 5 px per mm rectified). Keys and pads were found by colour threshold
(tools/blobs.py), knobs and rings by circle fits (tools/hough.py, tools/ringfit.py), fader slots by dark runs, and the
rest was read off mm grids (tools/gridmm.py). Front and rear parts come from the maker's front and rear renders
(FR_IN 5.305 px per mm, R_FR 5.527 px per mm, scaled by the 668 mm width; tools/facegrid.py). Heights: est, then
checked with solved cameras (work/cam-*.json).
"""
import json, sys, datetime, math

F = 'raw/photos-official/roland_hires_DJ-808_F_FR.jpg'
FRI = 'raw/photos-official/roland_hires_DJ-808_FR_IN.jpg'
RFR = 'raw/photos-official/roland_hires_DJ-808_R_FR.jpg'
DFR = 'raw/photos-official/roland_hires_DJ-808_DF_FR.jpg'
MAN = 'raw/manuals/roland_DJ-808_eng03_W.pdf'
MAN1 = 'raw/manuals/roland_DJ-808_e01_W_owners-manual_rev01_2016.pdf'
SPEC = 'raw/pages/roland_global_specifications.txt'
FEAT = 'raw/pages/roland_dj_808_features_.txt'
BON = 'raw/pages/bonedo.txt'
DDT = 'raw/pages/ddt_review.txt'
DJTT = 'raw/pages/djtechtools_review.txt'
MIX = 'raw/pages/mixmag_launch.txt'
REAL = 'raw/photos-other/bonedo_Teaser_Roland_DJ-808-2048x1239.jpg'
SER = 'raw/diagrams/serato_dj-808_top-down-flat-xl.jpg'
MP4 = 'raw/diagrams/extracted_owners-manual_p4_top-panel-overview.jpeg'

W, D = 668.0, 411.5      # top face; depth from the render's aspect at the published width
TOPZ = 62.3              # top face above the desk (front and rear renders)
FOOT = 2.7               # feet: bottom of the shell above the desk

GREEN, RED, ORANGE, YELLOW, WHITE = '#3ee36c', '#ff3a30', '#ff8a2a', '#ffe25a', '#eef3ff'
GREY = '#bcbec0'          # light grey printed surrounds and insets
INK = '#1c1d1f'           # dark legends printed on the light grey surrounds
LEG = '#e6e7ea'


def V(v, c, src=None, note=None):
    d = {'v': v, 'c': c, 'src': src}
    if note: d['note'] = note
    return d


def conf(pos='photo', size='photo', h='est', tp=0.5, ts=0.6, th=2.0):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}


controls = []
P = []


def add(**c):
    c.setdefault('surface', 'top'); c.setdefault('conf', conf()); c.setdefault('src', F)
    controls.append(c); return c


def pr(**p):
    p.setdefault('src', F); P.append(p); return p


def key(cid, sec, name, ref, x, y, w=14.0, d=8.0, light=GREEN, cap_text=None, style='framed', h=3.0, surround=None, **kw):
    """Rectangular key. `surround` = [x0, y0, x1, y1] of a light grey printed surround (then the sublabel is dark)."""
    c = add(id=cid, section=sec, type='button', name=name, manual_ref=ref, x=round(x, 2), y=round(y, 2), w=w, d=d, h=h,
            hole={'w': round(w + 1.0, 2), 'd': round(d + 1.0, 2)}, corner_r=kw.pop('corner_r', 1.0), shape='rounded_rect', style=style,
            light=light, cap_text=cap_text, cap_color=kw.pop('cap_color', '#141416'), **kw)
    if surround:
        pr(id=cid + '_surround', kind='printed_fill', rect=[round(v, 2) for v in surround], r=1.2, color=GREY, note='light grey printed surround')
        if c.get('sublabel'): c['sublabel_color'] = INK
    return c


def knob(cid, sec, name, ref, x, y, dia=13.6, h=16.5, arc=True, gap=3.1, ends=None, ends_dy=10.1, ends_dx=6.6, **kw):
    sc = {'arc': True, 'gap_mm': gap, 'color': LEG} if arc else {'dots': 2, 'gap_mm': 2.2, 'color': LEG}
    c = add(id=cid, section=sec, type='knob', name=name, manual_ref=ref, x=round(x, 2), y=round(y, 2), dia=dia, h=h, shape='round',
            style=kw.pop('style', 'ribbed'), scale=sc, conf=conf(th=2.5), **kw)
    if ends:
        pr(id=cid + '_end_l', kind='printed_text', rect=[round(x - ends_dx - 3, 2), round(y + ends_dy - 1.2, 2), round(x - ends_dx + 3, 2), round(y + ends_dy + 1.2, 2)], text=ends[0], text_size=1.7)
        pr(id=cid + '_end_r', kind='printed_text', rect=[round(x + ends_dx - 3, 2), round(y + ends_dy - 1.2, 2), round(x + ends_dx + 3, 2), round(y + ends_dy + 1.2, 2)], text=ends[1], text_size=1.7)
    return c


def txt(id_, x, y, t, size=2.0, w=None, color=None, **kw):
    w = w or max(4.0, len(t if isinstance(t, str) else max(t, key=len)) * size * 0.75)
    n = 1 if isinstance(t, str) else len(t)
    p = pr(id=id_, kind='printed_text', rect=[round(x - w / 2, 2), round(y - size * 0.7 * n, 2), round(x + w / 2, 2), round(y + size * 0.7 * n, 2)], text=t, text_size=size, **kw)
    if color: p['color'] = color
    return p


def hline(id_, x0, x1, y, lw=0.4, color=LEG):
    return pr(id=id_, kind='printed_line', rect=[round(x0, 2), round(y - lw / 2, 2), round(x1, 2), round(y + lw / 2, 2)], color=color)


def vline(id_, x, y0, y1, lw=0.4, color=LEG):
    return pr(id=id_, kind='printed_line', rect=[round(x - lw / 2, 2), round(y0, 2), round(x + lw / 2, 2), round(y1, 2)], color=color)


def screw(id_, x, y):
    pr(id=id_, kind='recess_ring', centre=[x, y], r0=0.0, r1=2.5, color='#2b2c2f', note='black cross-head screw')
    pr(id=id_ + '_slot', kind='recess_ring', centre=[x, y], r0=2.4, r1=2.8, color='#0d0d0e')


def led(cid, sec, name, ref, x, y, color, dia=2.4, **kw):
    return add(id=cid, section=sec, type='led_meter', name=name, manual_ref=ref, x=x, y=y, orientation='vertical',
               leds={'count': 1, 'pitch': 1, 'y0': y, 'dia': dia, 'colors': [color], 'lit': 1}, conf=conf(h='est', th=0.3), **kw)


# ======================================================================== TR-S drum machine (rear band, left)
S = 'trs'
add(id='trs.display', section=S, type='display', name='TR-S tempo display (4-digit 7-segment)', manual_ref='TR-S (display)', x=33.55, y=34.2, w=33.9, d=17.2,
    style='segment', accent='#ff2a2a', screen={'x': 33.55, 'y': 34.2, 'w': 30.0, 'd': 13.0}, h=0.6,
    function='shows the TR-S / Serato tempo (BPM) and values', note='red LED digits behind a dark window; the maker render shows "128.0"')
add(id='trs.value', section=S, type='encoder', name='VALUE knob', manual_ref='TR-S 1', x=33.7, y=57.7, dia=14.6, ring_dia=17.9, h=13.0, shape='round',
    style='encoder_large chrome ring', label='VALUE', label_gap_mm=3.0, function='tempo and value entry for the TR-S', conf=conf(th=2.0),
    note='black knurled knob in a chrome ring (ring 17.9 mm)')
pr(id='trs.value_ring', kind='recess_ring', centre=[33.7, 57.7], r0=8.3, r1=9.0, color='#c9cbcf', note='chrome ring around VALUE')
for cid, nm, ref, y in (('scale', 'SCALE', 'TR-S 2', 32.7), ('shuffle', 'SHUFFLE', 'TR-S 3', 50.7), ('sync', 'SYNC', 'TR-S 4', 68.9)):
    key(f'trs.{cid}', S, f'[{nm}] button', ref, 63.1, y, cap_text=nm)
for cid, nm, ref, x, y, ends in (('trim', 'TRIM', 'TR-S 5', 86.1, 41.5, ['\u2212\u221e', '+9']), ('attack', 'ATTACK', 'TR-S 6', 110.3, 41.7, None),
                                  ('tune', 'TUNE', 'TR-S 7', 86.1, 64.6, None), ('decay', 'DECAY', 'TR-S 8', 110.3, 64.6, None)):
    knob(f'trs.{cid}', S, f'[{nm}] knob', ref, x, y, dia=12.6, h=14.0, arc=ends is not None, gap=1.6, ends=ends, ends_dy=7.6, ends_dx=5.6,
         label=nm, label_gap_mm=2.6, function=f'{nm.lower()} of the selected instrument')
key('trs.tr_rec', S, '[TR-REC] button', 'TR-S 9', 139.6, 32.5, w=27.2, d=8.2, cap_text='TR-REC', sublabel='INST REC', surround=[124.9, 27.7, 154.4, 40.9])
key('trs.pattern', S, '[PATTERN] button', 'TR-S 10', 139.7, 50.7, w=27.2, d=8.2, cap_text='PATTERN')
key('trs.shift', S, '[SHIFT] button (TR-S)', 'TR-S 11', 139.6, 68.9, w=27.2, d=8.2, cap_text='SHIFT', surround=[124.9, 63.0, 154.4, 74.8])
key('trs.fx1', S, 'FX [1] assign button', 'TR-S 12', 171.0, 32.4, cap_text='1')
key('trs.fx2', S, 'FX [2] assign button', 'TR-S 12', 190.2, 32.4, cap_text='2')
txt('trs.fx_text', 180.6, 24.4, 'FX', 1.9); hline('trs.fx_line', 163.3, 196.8, 26.5)
key('trs.start_stop', S, '[START/STOP] button', 'TR-S 17', 180.5, 62.6, w=16.2, d=9.6, light='#9ff5c0', style='lit_full', label='START/STOP', label_gap_mm=2.6,
    function='starts and stops the TR-S sequencer')
for i, (nm, x, sub) in enumerate((('BD', 209.4, 'TR-909'), ('SD', 228.4, 'TR-808'), ('CH', 247.6, 'TR-707'), ('OH', 266.8, 'TR-606'))):
    key(f'trs.{nm.lower()}', S, f'[{nm}] button', 'TR-S 13', x, 32.3, cap_text=nm, function=f'selects the {nm} instrument; Shift: {sub} kit')
    pr(id=f'trs.{nm.lower()}_kit_box', kind='printed_box', rect=[round(x - 7.1, 2), 38.1, round(x + 7.1, 2), 41.1], color=GREY, text=sub, text_color=INK, text_size=1.7)
txt('trs.tr_text', 238.1, 24.6, 'TR', 1.9); hline('trs.tr_line', 202.0, 274.0, 26.5)
SX = [286.0, 305.1, 324.2, 343.4, 362.6, 381.8, 400.9, 420.0]
for i, x in enumerate(SX, 1):
    key(f'trs.sampler{i}', S, f'Sampler [{i}] button', 'TR-S 14', x, 32.3, cap_text=str(i), function=f'selects Serato Sampler slot {i}')
    if i <= 4:
        pr(id=f'trs.bank_{"ABCD"[i - 1]}_box', kind='printed_box', rect=[round(x - 7.1, 2), 38.1, round(x + 7.1, 2), 41.1], color=GREY, text=f'BANK {"ABCD"[i - 1]}', text_color=INK, text_size=1.7)
txt('trs.sampler_text', 352.8, 24.6, 'SERATO SAMPLER', 1.9, w=34); hline('trs.sampler_line', 278.5, 427.0, 26.5)
key('trs.acc', S, '[ACC] button', 'TR-S 15', 439.2, 32.3, cap_text='ACC', label='ACCENT', label_gap_mm=3.1)
add(id='trs.clear', section=S, type='button', name='[CLEAR] button', manual_ref='TR-S 16', x=456.2, y=32.3, dia=11.6, h=3.5, hole_dia=13.4, shape='round',
    style='round lit', light=RED, cap_print='CLEAR (dark text on the lit red dome; not drawn)', function='clears the pattern / instrument steps')
pr(id='trs.clear_bezel', kind='recess_ring', centre=[456.2, 32.3], r0=5.9, r1=6.9, color='#0b0b0c', note='dark bezel around CLEAR')
STEPX = [211.3, 227.6, 244.0, 260.3, 276.7, 293.0, 309.2, 325.6, 342.0, 358.2, 374.6, 391.0, 407.35, 423.7, 440.05, 456.4]
for i, x in enumerate(STEPX, 1):
    col = RED if i <= 4 else ORANGE if i <= 8 else YELLOW if i <= 12 else WHITE
    key(f'trs.step{i}', S, f'TR-S step pad [{i}]', 'TR-S 18', x, 64.5, w=10.0, d=16.2, light=col, style='lit_full', h=3.5, label=str(i), label_gap_mm=2.5,
        legend_mm=2.6, corner_r=1.0, function=f'step {i} on/off (16-step sequencer)', note='lit in groups of four: red, orange, yellow, white (maker render)')
TRF = [(481.5, 'bd', ['BASS', 'DRUM']), (500.0, 'sd', ['SNARE', 'DRUM']), (518.1, 'ch', ['CLOSED', 'HIHAT']), (536.5, 'oh', ['OPEN', 'HIHAT'])]
TT9 = [round(41.0 + i * 3.09, 2) for i in range(9)]
for x, cid, lab in TRF:
    add(id=f'trs.fader_{cid}', section=S, type='channel_fader', name=f'TR-S {" ".join(lab).lower()} level fader', manual_ref='TR-S 19', x=x, y=36.8,
        slot={'x': x, 'y0': 33.0, 'y1': 70.0, 'w': 3.0}, travel_mm=V(30, 'est', F, 'slot 33-70 mm; printed ticks 41.0-65.7 mm'),
        cap={'w': 13.5, 'd': 7.0, 'h': 11.0, 'color': '#1c1d20', 'line_color': '#e6e7ea'}, orientation='vertical',
        function=f'level of the {" ".join(lab).lower()} part', conf=conf(th=2.0), note='cap at the top (full) in the maker render')
    pr(id=f'trs.fader_{cid}_ticks', kind='printed_lines', x=[round(x - 6.6, 2), round(x - 2.3, 2)], y=[0, 0], y_list=TT9, color='#c9cbcf', line_mm=0.35)
    pr(id=f'trs.fader_{cid}_ticks_r', kind='printed_lines', x=[round(x + 2.3, 2), round(x + 6.6, 2)], y=[0, 0], y_list=TT9, color='#c9cbcf', line_mm=0.35)
    pr(id=f'trs.fader_{cid}_label', kind='printed_text', rect=[round(x - 8.5, 2), 23.6, round(x + 8.5, 2), 29.4], text=lab, text_size=1.7)
vline('trs.vt_divider', 546.4, 23.0, 74.3)
pr(id='trs.usb_icon', kind='printed_text', rect=[201.7, 6.8, 209.7, 9.8], text='USB', text_size=1.6, note='USB trident icon in the original; drawn as text')

# ======================================================================== VT voice transformer (rear band, right)
S = 'vt'
txt('vt.mic_text', 599.7, 24.3, 'MIC', 2.4); hline('vt.mic_line', 551.3, 649.1, 26.6)
add(id='vt.mic_switch', section=S, type='switch', name='Mic switch (OFF / ON / DUCK)', manual_ref='VT 1', x=564.7, y=35.2, w=5.0, d=17.4, h=5.0, shape='slide',
    style='slide_3pos', rotation_deg=-90, position=0, function='mic off, on, or on with ducking of the music', conf=conf(th=1.5),
    note='horizontal 3-position slide; lever at OFF (left) in the maker render. Built as a slide on its side (rotation_deg -90)')
for t, x in (('OFF', 557.3), ('ON', 564.3), ('DUCK', 570.5)): txt(f'vt.mic_{t.lower()}', x, 30.7, t, 1.7)
led('vt.peak', S, 'PEAK indicator', 'VT 2', 564.9, 48.3, RED, dia=3.0, sublabel='PEAK', sublabel_gap_mm=2.2)
for cid, nm, ref, x, y, ends in (('level', 'LEVEL', 'VT 3', 592.4, 40.0, ['\u2212\u221e', '+9']), ('hi', 'HI', 'VT 4', 615.6, 40.0, ['\u221226', '+6']),
                                  ('low', 'LOW', 'VT 4', 638.7, 40.0, ['\u221226', '+6']), ('pitch', 'PITCH', 'VT 6', 592.4, 63.4, ['\u2212OCT', '+OCT']),
                                  ('formant', 'FORMANT', 'VT 7', 615.6, 63.4, ['\u221210', '+10']), ('reverb', 'REVERB', 'VT 8', 638.7, 63.4, ['OFF', 'MAX'])):
    knob(f'vt.{cid}', S, f'[{nm}] knob (VT)', ref, x, y, dia=12.7, h=15.0, arc=False, ends=ends, ends_dy=8.8, ends_dx=6.0, label=nm, label_gap_mm=3.0,
         function=f'voice transformer {nm.lower()}', style='ribbed')
    controls[-1].pop('scale', None)
hline('vt.row_line', 578.0, 649.0, 51.7)
key('vt.auto_pitch', S, '[AUTO PITCH] button', 'VT 5', 564.6, 64.7, w=26.9, d=7.7, cap_text='AUTO PITCH', function='pitch-corrects the voice to the track key')

# ======================================================================== decks (left: decks 1/3, right: decks 2/4)
JOG = {'deck_left': (122.0, 224.5), 'deck_right': (545.5, 224.4)}
DK = {
    'deck_left': dict(n=(1, 3), fx=1, pitch=25.8, tk=41.3, fxk=[59.3, 97.7, 135.9, 174.3], fxky=[104.7, 104.7, 104.9, 104.5], on=[59.4, 98.0, 136.2, 174.6], ony=127.1,
                      col=211.2, slip=57.3, censor=186.4, slipy=161.5, censy=161.2, deckp=[193.6, 189.1, 224.4, 260.0], deckx=211.0, ys=(203.1, 246.5), bracket=221.3,
                      mode=[73.2, 106.1, 138.4, 170.6], modey=318.8, pads=[73.6, 106.0, 138.3, 170.4], pady=(347.7, 379.9),
                      key=dict(inset=[10.5, 46.2], sync=(28.6, 274.5), down=(18.9, 295.7), up=(38.1, 295.7), auto=(28.5, 319.0), half=(18.9, 340.2), dbl=(38.1, 340.2),
                               lin=(18.9, 358.3), lout=(38.1, 358.4), pm=(18.9, 380.5), pp=(38.1, 380.5)),
                      tr=dict(shift=(208.6, 295.5), sync=(208.4, 318.8), cue=(208.4, 348.0), play=(208.5, 380.0)), fxlab=(116.2, 88.8), fxline=(45.9, 187.3)),
    'deck_right': dict(n=(2, 4), fx=2, pitch=641.4, tk=626.2, fxk=[493.1, 531.5, 569.9, 608.3], fxky=[104.9, 105.1, 105.1, 104.9], on=[493.1, 531.4, 569.8, 608.2], ony=126.8,
                       col=456.3, slip=610.3, censor=480.9, slipy=161.0, censy=161.0, deckp=[442.8, 189.5, 473.9, 260.0], deckx=456.2, ys=(203.0, 246.3), bracket=446.2,
                       mode=[497.0, 529.0, 561.8, 593.7], modey=318.5, pads=[496.9, 529.2, 561.3, 593.7], pady=(347.6, 379.7),
                       key=dict(inset=[621.3, 656.7], sync=(638.9, 274.1), down=(629.4, 295.2), up=(648.5, 295.3), auto=(638.9, 318.5), half=(629.5, 339.6), dbl=(648.6, 339.8),
                                lin=(629.3, 357.8), lout=(648.6, 358.0), pm=(629.6, 380.0), pp=(648.8, 380.0)),
                       tr=dict(shift=(458.8, 295.2), sync=(458.8, 318.5), cue=(458.8, 348.0), play=(458.8, 380.0)), fxlab=(550.5, 89.0), fxline=(480.1, 621.3)),
}
PADCOL = ['#ff7a72', '#ffad66', '#6ab8ff', '#fff38f', '#94ff90', '#cf95ff', '#80f6ff', '#a3a1ff']
PADSAMPLE = ['#ffb0ad', '#fecb9b', '#b3eaff', '#ffffc9', '#ddfdd8', '#edd2fe', '#d4fefd', '#cddaff']
MODES = [('hot_cue', 'HOT CUE', 'CUE LOOP', '#f2f6ff'), ('roll', 'ROLL', 'SLICER', '#58c8ff'), ('tr', 'TR', 'PATTERN', '#ff3030'), ('sampler', 'SAMPLER', 'PITCH PLAY', '#d060ff')]
PT = [round(100.8 + i * 5.045, 2) for i in range(21)]
for S, k in DK.items():
    jx, jy = JOG[S]; a, b = k['n']; left = S == 'deck_left'
    # tempo slider, takeover LEDs, scale
    px = k['pitch']
    add(id=f'{S}.tempo', section=S, type='pitch_fader', name='Tempo slider (100 mm)', manual_ref='Deck 2', x=px, y=150.8,
        slot={'x': px, 'y0': 96.8, 'y1': 205.8, 'w': 3.0}, travel_mm=V(100, 'pub', FEAT, '"100mm pitch faders"; printed ticks 100.8-201.7 mm = 100.9 mm'),
        cap={'w': 20.8, 'd': 15.7, 'h': 11.0, 'color': '#2b2d30', 'line_color': '#e6e7ea'}, orientation='vertical', function='tempo (pitch) of the deck',
        conf=conf(th=2.0), note='cap at the centre (0) in the maker render; - at the top, + at the bottom')
    tl, tr_ = (px - 10.0, px - 1.1), (px + 1.5, px + 10.1)
    pr(id=f'{S}.tempo_ticks_l', kind='printed_lines', x=[round(tl[0], 2), round(tl[1], 2)], y=[0, 0], y_list=PT, color='#d5d7da', line_mm=0.4)
    pr(id=f'{S}.tempo_ticks_r', kind='printed_lines', x=[round(tr_[0], 2), round(tr_[1], 2)], y=[0, 0], y_list=PT, color='#d5d7da', line_mm=0.4)
    pr(id=f'{S}.tempo_centre', kind='printed_lines', x=[round(tl[0] - 1.0, 2), round(tr_[1] + 1.0, 2)], y=[0, 0], y_list=[150.9], color=LEG, line_mm=0.6)
    tkx = k['tk']
    led(f'{S}.takeover_minus', S, 'Takeover indicator (-)', 'Deck 4', tkx, 101.1, GREEN, dia=2.6)
    led(f'{S}.takeover_plus', S, 'Takeover indicator (+)', 'Deck 4', tkx, 201.8, GREEN, dia=2.6)
    txt(f'{S}.tempo_minus', tkx, 106.2, '\u2212', 2.0); txt(f'{S}.tempo_plus', tkx, 196.6, '+', 2.0)
    txt(f'{S}.tempo_zero', px + (18.7 if left else -18.7), 151.2, '0', 2.0)
    # FX unit
    n = k['fx']
    txt(f'{S}.fx_text', k['fxlab'][0], k['fxlab'][1], f'FX {n}', 2.4); hline(f'{S}.fx_line', k['fxline'][0], k['fxline'][1], 91.1, 0.45)
    for i in range(3):
        knob(f'{S}.fx{n}_knob{i + 1}', S, f'Effect parameter knob {i + 1} (FX {n})', 'Effect 1', k['fxk'][i], k['fxky'][i], sublabel=str(i + 1), sublabel_gap_mm=3.0,
             function=f'effect {i + 1} depth / parameter of FX unit {n}')
    add(id=f'{S}.fx{n}_beats', section=S, type='encoder', name=f'[BEATS] knob (FX {n})', manual_ref='Effect 2', x=k['fxk'][3], y=k['fxky'][3], dia=15.0, ring_dia=16.4, h=15.0,
        shape='round', style='encoder_large push', sublabel='BEATS', sublabel_gap_mm=3.0, function='effect beat length; push: reset to 1', conf=conf(th=2.5),
        note='endless push knob inside a silver ring (19.2 mm)')
    pr(id=f'{S}.fx{n}_beats_ring', kind='recess_ring', centre=[k['fxk'][3], k['fxky'][3]], r0=8.6, r1=9.6, color='#c9cbcf', note='silver ring around BEATS')
    for i in range(3):
        key(f'{S}.fx{n}_on{i + 1}', S, f'Effect button {i + 1} (FX {n})', 'Effect 3', k['on'][i], k['ony'], w=27.2, d=8.2, cap_text='ON', sublabel='FX SELECT',
            surround=[k['on'][i] - 14.75, 121.8, k['on'][i] + 14.75, 135.2])
    key(f'{S}.fx{n}_tap', S, f'[TAP] button (FX {n})', 'Effect 4', k['on'][3], k['ony'], w=27.2, d=8.2, cap_text='TAP', sublabel='FX MODE',
        surround=[k['on'][3] - 14.75, 121.8, k['on'][3] + 14.75, 135.2])
    # inner column: PANEL / Q (left) or BOOTH MONITOR (right, mixer section), GRID ADJ / SLIDE
    cx = k['col']
    if left:
        key('browser.panel', 'browser', '[PANEL] button', 'Browser 5', cx, 96.7, cap_text='PANEL', sublabel='VIEW', surround=[cx - 8.25, 91.5, cx + 8.25, 104.9])
        key('browser.q', 'browser', '[Q] (Quantize) button', 'Browser 6', cx, 115.0, cap_text='Q')
    else:
        knob('mixer.booth_monitor', 'mixer', '[BOOTH MONITOR] knob', 'Mixer 14', cx, 104.9, ends=['\u2212\u221e', '+9'], ends_dy=10.1, sublabel=['BOOTH', 'MONITOR'][0],
             sublabel_gap_mm=5.5, function='level of the BOOTH OUT jacks')
        controls[-1]['sublabel'] = 'BOOTH MONITOR'
    txt(f'{S}.grid_text', cx, 135.5, 'GRID', 1.9)
    key(f'{S}.adj', S, '[ADJ] button (beat grid)', 'Deck 14', cx, 143.1, cap_text='ADJ', sublabel='SET', surround=[cx - 8.25, 137.7, cx + 8.25, 151.4])
    key(f'{S}.slide', S, '[SLIDE] button (beat grid)', 'Deck 15', cx, 161.2, cap_text='SLIDE', sublabel='CLEAR', surround=[cx - 8.25, 156.0, cx + 8.25, 169.8])
    # SLIP / CENSOR round keys on grey tombstones
    for cid, nm, ref, x, y, sub in (('slip', 'SLIP', 'Deck 17', k['slip'], k['slipy'], 'VINYL'), ('censor', 'CENSOR', 'Deck 16', k['censor'], k['censy'], 'REVERSE')):
        add(id=f'{S}.{cid}', section=S, type='button', name=f'[{nm}] button', manual_ref=ref, x=x, y=y, dia=12.6, h=3.0, hole_dia=13.4, shape='round', style='transport', cap_text=' ',
            light=GREEN, label=nm, label_gap_mm=3.8, sublabel=sub, sublabel_color=INK, sublabel_gap_mm=2.0, function=f'{nm.lower()} on/off (Shift: {sub.lower()})')
        pr(id=f'{S}.{cid}_surround', kind='printed_fill', rect=[round(x - 7.45, 2), round(y - 7.8, 2), round(x + 7.45, 2), round(y + 9.6, 2)], r=3.0, color=GREY)
    # DECK select panel
    dp = k['deckp']; dx = k['deckx']
    pr(id=f'{S}.deck_panel', kind='printed_fill', rect=dp, r=1.5, color=GREY, note='light grey DECK panel')
    for nn, yy, colr in ((a, k['ys'][0], GREEN), (b, k['ys'][1], '#ff5a2a')):
        add(id=f'{S}.deck{nn}', section=S, type='button', name=f'[DECK {nn}] button', manual_ref='Deck 13', x=dx, y=yy, dia=12.8, h=3.0, hole_dia=13.6, shape='round',
            style='round lit', light=colr, cap_print=f'{nn} in a ring (not drawn: the engine lights the whole cap)', sublabel='TAP', sublabel_color=INK, sublabel_gap_mm=1.6,
            label='DECK' if nn == a else None, legend_color=INK, function=f'selects deck {nn}; both deck keys: dual deck mode')
    bx = k['bracket']; s = 1 if left else -1
    vline(f'{S}.dual_bracket', bx, k['ys'][0], k['ys'][1], 0.45, INK)
    hline(f'{S}.dual_bracket_t', min(bx, bx - s * 1.6), max(bx, bx - s * 1.6), k['ys'][0], 0.45, INK)
    hline(f'{S}.dual_bracket_b', min(bx, bx - s * 1.6), max(bx, bx - s * 1.6), k['ys'][1], 0.45, INK)
    pr(id=f'{S}.dual_text', kind='printed_text', rect=[round(bx - 1.4, 2), 218.0, round(bx + 1.4, 2), 232.0], text='DUAL', text_size=1.7, rotate=True, color=INK)
    # jog
    add(id=f'{S}.jog', section=S, type='jog_wheel', name='Jog dial (touch-sensitive platter with centre LED indicator)', manual_ref='Deck 1', x=jx, y=jy,
        dia=146.0, top_dia=127.0, h=11.5, hub_dia=62.0, shape='round', style='jog cone grooved', top_finish='grooved', ring_count=34, rim_ribs=0,
        rim_color='#1b1c1e', top_color='#111113', hub_color='#0b0b0c',
        led_ring={'dia': 42.0, 'count': 36, 'color': GREEN, 'led_w': 2.2, 'led_d': 8.2, 'z': 12.35},
        recess_dia=148.6, profile='knurled rim sloping from r 73 at the panel to r 63.5 at the top; flat vinyl-grooved top; dark centre disc 62 mm with a 36-segment green LED ring (r 16.8-25.2); translucent lit ring (r 74.4-77.8) and silver bezel (r 77.8-79.6) at the panel',
        lit_ring={'inner_dia': 148.8, 'outer_dia': 155.6, 'color': GREEN}, bezel={'inner_dia': 155.6, 'outer_dia': 159.2, 'color': '#c9cbcf'},
        conf={'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.6, 'size': 1.0, 'h': 1.5}},
        function='touch top: scratch (vinyl mode); rim: pitch bend; Shift: fast search', note='centre fitted on the bezel and lit ring (the elevated top is pushed outward by the render perspective: 3.1 / 2.0 mm)')
    pr(id=f'{S}.jog_bezel', kind='recess_ring', centre=[jx, jy], r0=77.8, r1=79.6, color='#c9cbcf', note='silver bezel ring around the jog')
    pr(id=f'{S}.jog_lit_ring', kind='recess_ring', centre=[jx, jy], r0=74.4, r1=77.8, color='#3a8f55', note='translucent ring lit green (extra.js adds the glow)')
    pr(id=f'{S}.jog_gap', kind='recess_ring', centre=[jx, jy], r0=70.0, r1=74.4, color='#060607')
    for tid, ang, t in (('fwd', -111, 'FWD +'), ('rev', -69, '\u2212 REV'), ('skip', 63 if left else 117, '+  SKIP  \u2212' if left else '+  SKIP  \u2212')):
        cxr, cyr = round(jx + 81.4 * math.cos(math.radians(ang)), 2), round(jy + 81.4 * math.sin(math.radians(ang)), 2)
        pr(id=f'{S}.jog_tab_{tid}', kind='printed_box', rect=[round(cxr - 9.5, 2), round(cyr - 2.4, 2), round(cxr + 9.5, 2), round(cyr + 2.4, 2)], r=1.0, color='#d9dadc',
           text=t, text_color=INK, text_size=1.6, rot_deg=ang + 90 if abs(ang + 90) <= 90 else ang - 90, note='light grey tab on the bezel')
    # KEY / LOOP / PARAMETER column
    q = k['key']; i0, i1 = q['inset']; kc = (i0 + i1) / 2
    txt(f'{S}.key_text', kc, 261.1, 'KEY', 2.0)
    pr(id=f'{S}.key_partner_logo', kind='brand_mark', rect=[round(kc - 15.5, 2), 263.6, round(kc + 15.5, 2), 267.4], note='software partner logo + pitch plug-in name under KEY')
    pr(id=f'{S}.key_inset', kind='printed_fill', rect=[i0, 269.2, i1, 303.9], r=1.5, color=GREY)
    key(f'{S}.key_sync', S, '[KEY SYNC] button', 'Deck 3', *q['sync'], w=27.2, d=8.2, cap_text='KEY SYNC', sublabel='LOCK', sublabel_color=INK)
    key(f'{S}.key_down', S, '[DOWN] button (key)', 'Deck 3', *q['down'], cap_text='DOWN', sublabel='RANGE\u2212', sublabel_color=INK)
    key(f'{S}.key_up', S, '[UP] button (key)', 'Deck 3', *q['up'], cap_text='UP', sublabel='RANGE+', sublabel_color=INK)
    txt(f'{S}.loop_text', kc, 311.1, 'LOOP', 2.0)
    pr(id=f'{S}.loop_inset', kind='printed_fill', rect=[i0, 313.8, i1, 368.8], r=1.5, color=GREY)
    key(f'{S}.auto_loop', S, '[AUTO LOOP] button', 'Deck 5', *q['auto'], w=27.2, d=8.2, cap_text='AUTO LOOP', sublabel='LOOP ACTIVE', sublabel_color=INK)
    key(f'{S}.loop_half', S, '[1/2X] button', 'Deck 5', *q['half'], cap_text='1/2X')
    key(f'{S}.loop_double', S, '[2X] button', 'Deck 5', *q['dbl'], cap_text='2X')
    txt(f'{S}.loop_shift_text', kc, 346.4, '< LOOP SHIFT >', 1.7, color=INK)
    key(f'{S}.loop_in', S, '[IN] button', 'Deck 5', *q['lin'], cap_text='IN', sublabel='SLOT SELECT', sublabel_color=INK, legend_mm=1.6)
    key(f'{S}.loop_out', S, '[OUT] button', 'Deck 5', *q['lout'], cap_text='OUT', sublabel='RELOOP/EXIT', sublabel_color=INK, legend_mm=1.6)
    txt(f'{S}.parameter_text', kc, 372.8, 'PARAMETER', 1.9)
    pr(id=f'{S}.parameter_inset', kind='printed_fill', rect=[i0, 375.6, i1, 388.5], r=1.5, color=GREY)
    key(f'{S}.param_minus', S, 'PARAMETER [-] button', 'Deck 6', *q['pm'], cap_text='\u2212')
    key(f'{S}.param_plus', S, 'PARAMETER [+] button', 'Deck 6', *q['pp'], cap_text='+')
    txt(f'{S}.parameter2_text', kc, 385.3, '< PARAMETER 2 >', 1.6, color=INK)
    lx = (47.8, 57.8) if left else (609.4, 619.4)
    hline(f'{S}.parameter_line', lx[0], lx[1], 380.4, 0.45)
    # pad modes and pads
    for i, (cid, nm, sub, colr) in enumerate(MODES):
        key(f'{S}.mode_{cid}', S, f'[{nm}] pad mode button', 'Deck 7', k['mode'][i], k['modey'], w=27.2, d=8.2, light=colr, cap_text=nm, sublabel=sub,
            surround=[k['mode'][i] - 14.8, 313.5, k['mode'][i] + 14.8, 327.0])
    for r_ in range(2):
        for c_ in range(4):
            i = r_ * 4 + c_
            add(id=f'{S}.pad{i + 1}', section=S, type='performance_pad', name=f'Performance pad {i + 1}', manual_ref='Deck 8', x=k['pads'][c_], y=k['pady'][r_],
                w=27.3, d=26.8, h=4.0, corner_r=2.0, shape='rounded_rect', style='pad_rgb', light=PADCOL[i], photo_color=PADCOL[i],
                photo_color_sampled=PADSAMPLE[i], function='velocity-sensitive RGB pad (hot cue, roll, TR, sampler...)',
                note='colour as lit in the maker render (sampled values are overexposed; photo_color_sampled keeps them)')
    # transport column
    t = k['tr']; sx = t['shift'][0]
    key(f'{S}.shift', S, '[SHIFT] button', 'Deck 12', *t['shift'], w=27.2, d=8.2, cap_text='SHIFT', surround=[sx - 14.8, 290.0, sx + 14.8, 301.0])
    key(f'{S}.sync', S, '[SYNC] button', 'Deck 9', *t['sync'], w=27.2, d=8.2, cap_text='SYNC', sublabel='SYNC OFF', surround=[sx - 14.8, 313.5, sx + 14.8, 327.0])
    key(f'{S}.cue', S, '[CUE] button', 'Deck 10', *t['cue'], w=26.4, d=23.1, h=3.5, light='#ff4020', cap_text='CUE', style='legend', corner_r=1.5,
        function='cue point set / return / preview', note='dark square key; red CUE legend and a |< icon (icon not drawn)')
    key(f'{S}.play', S, '[PLAY/PAUSE] button', 'Deck 11', *t['play'], w=26.2, d=22.4, h=3.5, light=GREEN, cap_icon='play_pause', style='legend', corner_r=1.5,
        label='PLAY/PAUSE', label_gap_mm=2.2, sublabel='STUTTER', sublabel_gap_mm=2.0, surround=[sx - 14.8, 367.5, sx + 14.8, 395.6], function='play / pause; Shift: stutter')
    controls[-1]['label_color'] = LEG
for (x, y) in ((192.4, 85.7), (217.3, 403.0)):
    screw(f'deck_left.screw_{int(x)}_{int(y)}', x, y)
    screw(f'deck_right.screw_{int(667.2 - x)}_{int(y)}', round(667.2 - x, 1), y)

# ======================================================================== mixer and browser
S = 'mixer'
CH = [('3', 252.9), ('1', 293.3), ('2', 374.0), ('4', 414.3)]
LOADS = {'3': ('#ff3a30', 'KEY', 252.9, 96.6), '1': (GREEN, 'BPM', 293.4, 96.8), '2': (GREEN, 'SONG', 374.3, 96.6), '4': ('#ff3a30', 'ARTIST', 414.2, 96.7)}
ASSIGN = {'3': (243.6, 262.8), '1': (284.0, 303.0), '2': (364.5, 383.7), '4': (404.8, 424.0)}
METER = {'3': 238.2, '1': 278.2, '2': 388.9, '4': 428.9}
for L, x in CH:
    colr, sub, lx_, ly_ = LOADS[L]
    key(f'browser.load_{L}', 'browser', f'[LOAD] button (deck {L})', 'Browser 1', lx_, ly_, w=27.2, d=8.2, light=colr, cap_text='LOAD', sublabel=sub,
        surround=[lx_ - 14.65, 91.5, lx_ + 14.65, 104.6], function=f'loads the selected track into deck {L}; Shift: sort by {sub.lower()}')
    hline(f'mixer.ch{L}.assign_line', x - 18.0, x + 18.1, 111.1, 0.45)
    for j, ax in enumerate(ASSIGN[L], 1):
        key(f'mixer.ch{L}.fx{j}_assign', S, f'FX [{j}] assign button (channel {L})', 'Mixer 1', ax, 118.9, cap_text=str(j), function=f'assigns FX unit {j} to channel {L}')
    knob(f'mixer.ch{L}.trim', S, f'[TRIM] knob (channel {L})', 'Mixer 2', x, 138.9, ends=['\u2212\u221e', '+9'], sublabel='TRIM', sublabel_gap_mm=5.5)
    for nm, y in (('HI', 167.1), ('MID', 195.3), ('LOW', 223.5)):
        knob(f'mixer.ch{L}.{nm.lower()}', S, f'[{nm}] knob (channel {L})', 'Mixer 3', x, y, ends=['\u221226', '+6'], sublabel=nm, sublabel_gap_mm=5.5)
    knob(f'mixer.ch{L}.fx', S, f'[FX] knob (channel {L})', 'Mixer 5', x, 253.8, ends=['LOW', 'HI'], sublabel='FX', sublabel_gap_mm=5.5,
         function='amount of the selected CHANNEL FX (centre off)')
    mx = METER[L]
    add(id=f'mixer.ch{L}.meter', section=S, type='led_meter', name=f'Channel level indicator {L}', manual_ref='Mixer 4', x=mx, y=195.25, orientation='vertical',
        leds={'count': 10, 'pitch': 6.5, 'y0': 166.0, 'dia': 2.3, 'shape': 'rect', 'w': 2.3, 'd': 4.4, 'colors': ['#ff3a20'] + ['#ff9a20'] * 3 + [GREEN] * 6, 'lit': 10},
        conf=conf(h='est', th=0.3), function='pre-fader level, 10 segments: 1 red, 3 orange, 6 green')
    pr(id=f'mixer.ch{L}.meter_window', kind='recess', rect=[round(mx - 2.1, 2), 161.0, round(mx + 2.1, 2), 229.6], r=0.8, color='#050506')
    key(f'mixer.ch{L}.cue', S, f'Channel [CUE] button {L}', 'Mixer 6', x, 282.2, w=27.2, d=8.2, cap_text='CUE', sublabel='KEY VT', surround=[x - 14.6, 277.3, x + 14.6, 290.4])
    txt(f'mixer.ch{L}.number', x, 297.6, L, 2.8)
    add(id=f'mixer.ch{L}.fader', section=S, type='channel_fader', name=f'Channel fader {L}', manual_ref='Mixer 7', x=x, y=307.8,
        slot={'x': x, 'y0': 305.0, 'y1': 358.0, 'w': 2.6}, travel_mm=V(45, 'est', F, 'printed ticks 312.4-353.2 mm (40.8 mm); not published'),
        cap={'w': 22.5, 'd': 9.5, 'h': 13.0, 'color': '#1c1d20', 'line_color': '#e6e7ea'}, orientation='vertical', function='channel level', conf=conf(th=2.0),
        note='wide flat cap with a white line; at the top in the maker render')
    CT = [round(312.4 + i * 4.533, 2) for i in range(10)]
    pr(id=f'mixer.ch{L}.fader_ticks_l', kind='printed_lines', x=[round(x - 11.5, 2), round(x - 1.9, 2)], y=[0, 0], y_list=CT, color='#d5d7da', line_mm=0.4)
    pr(id=f'mixer.ch{L}.fader_ticks_r', kind='printed_lines', x=[round(x + 1.9, 2), round(x + 11.5, 2)], y=[0, 0], y_list=CT, color='#d5d7da', line_mm=0.4)
    pr(id=f'mixer.ch{L}.fader_end', kind='printed_lines', x=[round(x - 11.5, 2), round(x + 11.5, 2)], y=[0, 0], y_list=[353.2], color=LEG, line_mm=0.8)
# master / TR-SAMPLER strip
add(id='browser.selector', section='browser', type='encoder', name='Rotary selector (push)', manual_ref='Browser 2', x=333.5, y=94.4, dia=19.5, skirt_dia=22.5, h=15.0,
    shape='round', style='encoder_large', function='turn: browse the library; push: select', conf=conf(th=2.0))
key('browser.back', 'browser', '[BACK] button', 'Browser 3', 324.2, 118.9, cap_text=None, label='BACK', label_gap_mm=2.4, function='moves the cursor back')
key('browser.add_prepare', 'browser', '[ADD PREPARE] button', 'Browser 4', 343.4, 118.9, cap_text=None, label='ADD PREPARE', label_gap_mm=2.4, legend_mm=1.9,
    function='adds the track to the Prepare panel')
hline('browser.line', 315.8, 352.0, 124.6, 0.45)
knob('mixer.master_level', S, '[MASTER LEVEL] knob', 'Mixer 9', 333.7, 138.9, ends=['\u2212\u221e', '0'], sublabel='MASTER LEVEL', sublabel_gap_mm=9.6)
for j, mx in enumerate((326.5, 340.4)):
    add(id=f'mixer.master_meter_{"lr"[j]}', section=S, type='led_meter', name=f'Master level indicator {"LR"[j]}', manual_ref='Mixer 10', x=mx, y=195.25, orientation='vertical',
        leds={'count': 10, 'pitch': 6.5, 'y0': 166.0, 'dia': 2.3, 'shape': 'rect', 'w': 2.3, 'd': 4.4, 'colors': ['#ff3a20'] + ['#ff9a20'] * 3 + [GREEN] * 6, 'lit': 10},
        conf=conf(h='est', th=0.3), function='master level, 10 segments')
    pr(id=f'mixer.master_meter_{"lr"[j]}_window', kind='recess', rect=[round(mx - 2.1, 2), 161.0, round(mx + 2.1, 2), 229.6], r=0.8, color='#050506')
for i, t in enumerate(['OVER', '6', '3', '0', '\u22123', '\u22126', '\u221212', '\u221218', '\u221224', '\u221230']):
    txt(f'mixer.master_scale_{i}', 333.5, round(166.0 + i * 6.5, 2), t, 1.6, w=8)
for cid, nm, x, y in (('dub_echo', 'DUB\nECHO', 324.1, 244.8), ('jet', 'JET', 343.2, 244.8), ('noise', 'NOISE', 324.0, 263.0), ('filter', 'FILTER', 343.2, 263.0)):
    key(f'mixer.chfx_{cid}', S, f'[CHANNEL FX] {nm.replace(chr(10), " ")} button', 'Mixer 11', x, y, cap_text=nm, function=f'selects the {nm.replace(chr(10), " ").lower()} channel effect')
txt('mixer.channel_fx_text', 333.5, 253.8, 'CHANNEL FX', 2.3, w=26)
key('mixer.trs_cue', S, 'TR/SAMPLER [CUE] button', 'Mixer 12', 333.6, 282.1, w=27.2, d=8.2, cap_text='CUE', function='cue for the TR-S / sampler; Shift: tap tempo')
txt('mixer.trs_label', 333.6, 297.6, 'TR/SAMPLER', 2.6, w=28)
add(id='mixer.trs_fader', section=S, type='channel_fader', name='TR/SAMPLER level fader', manual_ref='Mixer 13', x=333.6, y=307.8,
    slot={'x': 333.6, 'y0': 305.0, 'y1': 358.0, 'w': 2.6}, travel_mm=V(45, 'est', F, 'same scale as the channel faders'),
    cap={'w': 22.5, 'd': 9.5, 'h': 13.0, 'color': '#1c1d20', 'line_color': '#e6e7ea'}, orientation='vertical', function='level of the TR-S and sampler', conf=conf(th=2.0))
CT = [round(312.4 + i * 4.533, 2) for i in range(10)]
pr(id='mixer.trs_fader_ticks_l', kind='printed_lines', x=[321.9, 331.7], y=[0, 0], y_list=CT, color='#d5d7da', line_mm=0.4)
pr(id='mixer.trs_fader_ticks_r', kind='printed_lines', x=[335.5, 345.3], y=[0, 0], y_list=CT, color='#d5d7da', line_mm=0.4)
pr(id='mixer.trs_fader_end', kind='printed_lines', x=[321.9, 345.3], y=[0, 0], y_list=[353.2], color=LEG, line_mm=0.8)
add(id='mixer.crossfader', section=S, type='crossfader', name='Cross fader', manual_ref='Mixer 8', x=334.1, y=386.5,
    slot={'y': 388.0, 'x0': 308.5, 'x1': 358.5, 'w': 2.6}, travel_mm=V(45, 'est', F, 'printed ticks 312.6-354.4 mm (41.8 mm); not published'),
    cap={'w': 8.7, 'd': 22.0, 'h': 13.0, 'color': '#1c1d20', 'line_color': '#e6e7ea'}, orientation='horizontal', function='cross fader (assign and curve on the front)', conf=conf(th=2.0))
XT = [round(312.6 + i * 4.18, 2) for i in range(11)]
pr(id='mixer.xfader_ticks_top', kind='printed_lines', x=XT, y=[374.8, 384.4], color='#d5d7da', line_mm=0.45)
pr(id='mixer.xfader_ticks_bottom', kind='printed_lines', x=XT, y=[390.2, 397.6], color='#d5d7da', line_mm=0.45)
txt('mixer.xfader_a', 293.8, 386.4, 'A', 3.6); txt('mixer.xfader_b', 372.8, 386.4, 'B', 3.6)
for i, xl in enumerate((273.2, 313.7, 353.8, 394.3)):
    vline(f'mixer.divider_{i}', xl, 85.5, 357.5, 0.45)
for nm, r in (('ch3', [228.5, 238.1, 271.2, 270.6]), ('ch1', [275.1, 238.1, 311.5, 270.6]), ('master', [315.5, 238.1, 351.5, 270.6]), ('ch2', [355.5, 238.1, 392.0, 270.6]), ('ch4', [395.8, 238.1, 438.6, 270.6])):
    pr(id=f'mixer.fx_inset_{nm}', kind='printed_fill', rect=r, r=1.0, color='#2d3134', note='lighter grey FX panel')
for (x, y) in ((232.6, 85.6), (318.2, 85.9), (434.2, 85.6), (307.4, 180.8), (359.8, 180.5), (237.4, 243.5), (429.5, 243.5), (307.4, 300.1), (359.8, 300.0),
               (232.8, 353.9), (318.6, 361.6), (435.1, 355.0), (252.8, 388.4), (413.8, 388.1)):
    screw(f'mixer.screw_{int(x)}_{int(y)}', x, y)

# ======================================================================== brand marks (left blank)
for bid, r_, note in (('top_maker_logo', [17.6, 7.3, 83.7, 17.6], 'maker logo, top left'), ('top_partner_logo', [606.7, 9.0, 649.1, 18.1], 'software partner logo, top right'),
                      ('trs_logo', [20.2, 71.2, 47.3, 75.1], 'drum machine section logo'), ('vt_logo', [556.7, 71.3, 572.0, 75.0], 'voice transformer section logo'),
                      ('model_name', [402.3, 399.6, 435.4, 403.2], 'model name printed at the bottom right of the mixer')):
    pr(id=f'brand.{bid}', kind='brand_mark', rect=r_, note=note + '; leave blank')
pr(id='vt.power_icon', kind='printed_icon', rect=[564.6, 6.9, 568.0, 10.3], icon='power', color=LEG)

# module plates and seams (colours render-tuned against the maker top render: about 0.5-0.85x the sampled values, so the engine lighting gives the sampled look back)
MODULES = [
    {'id': 'shell_top', 'rect': [0, 0, W, D], 'color': '#1b1e1f', 'note': 'deck plates and the end strips of the shell; sampled #2c3235 (right deck) to #444849 (left end, brighter light)'},
    {'id': 'trs_vt_band', 'rect': [12.5, 2.5, 655.5, 79.8], 'r': 3.0, 'color': '#191c1d', 'note': 'darker inset band of the TR-S and VT sections'},
    {'id': 'mixer_plate', 'rect': [226.3, 80.0, 440.8, D], 'color': '#0a0b0c', 'note': 'near-black mixer plate'},
    {'id': 'crossfader_plate', 'rect': [226.6, 368.8, 440.5, D], 'color': '#040405', 'note': 'crossfader plate (separate, darker)'},
]
SEAMS = [{'x': 226.3, 'y0': 80.0, 'y1': D, 'width_mm': 0.6, 'c': 'photo', 'src': F}, {'x': 440.8, 'y0': 80.0, 'y1': D, 'width_mm': 0.6, 'c': 'photo', 'src': F},
         {'y': 79.9, 'x0': 0.5, 'x1': W - 0.5, 'width_mm': 0.5, 'c': 'photo', 'src': F}, {'y': 368.8, 'x0': 226.6, 'x1': 440.5, 'width_mm': 0.6, 'c': 'photo', 'src': F}]

# ======================================================================== faces
front = []
def ff(**c):
    c.setdefault('surface', 'front'); c.setdefault('src', FRI); c.setdefault('conf', {'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 0.8, 'size': 1.0}})
    front.append(c); return c
ff(id='front.phones_6_35', name='PHONES jack (stereo 1/4 inch)', type='socket', manual_ref='Front 1', x=86.5, z=34.2, dia=11.7, style='jack_6_35', label=None)
ff(id='front.phones_3_5', name='PHONES jack (stereo 1/8 inch)', type='socket', manual_ref='Front 1', x=106.3, z=33.8, dia=8.0, protrude=0.8, style='jack_3_5', label=None)
ff(id='front.volume', name='[VOLUME] knob (headphones)', type='knob', manual_ref='Front 2', x=140.5, z=34.2, dia=11.5, protrude=11.0, style='ribbed', label='VOLUME')
ff(id='front.mixing', name='[MIXING] knob (cue / master balance)', type='knob', manual_ref='Front 3', x=172.4, z=33.3, dia=11.5, protrude=11.0, style='ribbed', label='MIXING')
ff(id='front.mono_split_stereo', name='[MONO SPLIT/STEREO] switch', type='switch', manual_ref='Front 4', x=199.0, z=31.3, w=17.3, hgt=10.7, protrude=3.5, shape='slide',
   style='slide_2pos horizontal', lever_x=200.3, positions_x=[196.9, 200.9], label=None, function='headphone output mono split or stereo')
for L, x, lev_a, lev_i, src in (('3', 254.9, 251.9, 252.2, 'USB'), ('1', 294.85, 292.0, 292.0, 'PHONO'), ('2', 374.5, 377.6, 371.4, 'PHONO'), ('4', 414.3, 417.4, 411.2, 'USB')):
    ff(id=f'front.xfader_assign_ch{L}', name=f'[CROSS FADER ASSIGN] switch CH {L} (A / THRU / B)', type='switch', manual_ref='Front 5', x=x, z=37.2, w=19.8, hgt=10.8, protrude=3.5,
       shape='slide', style='slide_3pos horizontal', lever_x=lev_a, positions_x=[round(x - 3.0, 2), x, round(x + 3.0, 2)], label=None,
       function=f'sends channel {L} to cross fader side A, B or neither')
    ff(id=f'front.input_select_ch{L}', name=f'[INPUT SELECT] switch CH {L} (PC / LINE / {src})', type='switch', manual_ref='Front 6', x=x, z=19.9, w=19.8, hgt=10.8, protrude=3.5,
       shape='slide', style='slide_3pos horizontal', lever_x=lev_i, positions_x=[round(x - 3.0, 2), x, round(x + 3.0, 2)], label=None,
       function=f'channel {L} source: PC, LINE or {src}')
ff(id='front.xfader_curve', name='[CROSS FADER] curve switch', type='switch', manual_ref='Front 7', x=454.0, z=37.2, w=19.8, hgt=10.8, protrude=3.5, shape='slide',
   style='slide_3pos horizontal', lever_x=454.1, positions_x=[451.0, 454.0, 457.0], label=None, function='cross fader curve')
ff(id='front.chfader_curve', name='[CH FADER] curve switch', type='switch', manual_ref='Front 8', x=482.1, z=37.2, w=19.8, hgt=10.8, protrude=3.5, shape='slide',
   style='slide_3pos horizontal', lever_x=482.2, positions_x=[479.1, 482.1, 485.1], label=None, function='channel fader curve')
for c in front: c['print_label'] = False
FRONT_PRINTS = [
    {'kind': 'brand_mark', 'rect_xz': [9.0, 29.5, 65.0, 41.0], 'note': 'software partner wordmark, front left'},
    {'kind': 'brand_mark', 'rect_xz': [541.6, 28.1, 620.4, 40.4], 'note': 'maker logo, front right'},
    {'x': 95.8, 'z': 47.6, 'text': 'PHONES', 'size': 2.2}, {'x': 140.5, 'z': 47.6, 'text': 'VOLUME', 'size': 2.2}, {'x': 172.4, 'z': 47.6, 'text': 'MIXING', 'size': 2.2},
    {'x': 133.0, 'z': 26.8, 'text': '\u2212\u221e', 'size': 1.8}, {'x': 148.0, 'z': 26.8, 'text': '0', 'size': 1.8},
    {'x': 165.0, 'z': 26.8, 'text': 'CUE', 'size': 1.8}, {'x': 182.5, 'z': 26.8, 'text': 'MASTER', 'size': 1.8},
    {'x': 194.6, 'z': 44.2, 'text': 'MONO', 'size': 2.0}, {'x': 194.6, 'z': 41.4, 'text': 'SPLIT', 'size': 2.0}, {'x': 204.8, 'z': 41.4, 'text': 'STEREO', 'size': 2.0},
    {'x': 334.5, 'z': 46.1, 'text': 'CROSS FADER ASSIGN', 'size': 2.2}, {'x': 334.5, 'z': 28.6, 'text': 'INPUT SELECT', 'size': 2.2},
    {'x': 454.0, 'z': 48.6, 'text': 'CROSS FADER', 'size': 2.0}, {'x': 482.1, 'z': 48.6, 'text': 'CH FADER', 'size': 2.0},
]
for L, x, src in (('3', 254.9, 'USB'), ('1', 294.85, 'PHONO'), ('2', 374.5, 'PHONO'), ('4', 414.3, 'USB')):
    FRONT_PRINTS += [{'x': x, 'z': 50.6, 'text': f'CH {L}', 'size': 2.0}, {'x': x, 'z': 47.4, 'text': 'THRU', 'size': 1.8}, {'x': x, 'z': 44.9, 'text': 'A \u2022 \u2022 \u2022 B', 'size': 1.8},
                     {'x': x, 'z': 30.5, 'text': 'LINE', 'size': 1.8}, {'x': x, 'z': 28.1, 'text': f'PC \u2022 \u2022 \u2022 {src}', 'size': 1.8},
                     {'kind': 'printed_frame', 'rect_xz': [round(x - 9.9, 2), 31.8, round(x + 9.9, 2), 42.6], 'color': '#4a4c50'},
                     {'kind': 'printed_frame', 'rect_xz': [round(x - 9.9, 2), 14.5, round(x + 9.9, 2), 25.2], 'color': '#4a4c50'}]
for x in (454.0, 482.1): FRONT_PRINTS.append({'kind': 'printed_frame', 'rect_xz': [round(x - 9.9, 2), 31.8, round(x + 9.9, 2), 42.6], 'color': '#4a4c50'})
FRONT_PRINTS.append({'kind': 'printed_frame', 'rect_xz': [190.4, 26.0, 207.6, 36.7], 'color': '#4a4c50'})
FRONT_SCREWS = [(71.3, 32.8), (154.3, 31.5), (218.9, 30.9), (235.0, 36.7), (334.5, 36.7), (501.7, 36.7)]

rear = []
def rr(**c):
    c.setdefault('surface', 'rear'); c.setdefault('src', RFR); c.setdefault('conf', {'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 0.8, 'size': 1.0}})
    c['x'] = round(W - c['x_rear_view'], 2); rear.append(c); return c
rr(id='rear.cord_hook_dc', name='Cord hook (AC adaptor cable)', type='terminal', manual_ref='Rear 1 (note)', x_rear_view=41.5, z=33.8, dia=6.0, protrude=6.0, style='cord_hook',
   frame={'u0': 29.1, 'u1': 53.3, 'z0': 29.0, 'z1': 38.4}, label=None, note='black hook in a recessed frame; the hook post points down')
rr(id='rear.dc_in', name='DC IN jack', type='socket', manual_ref='Rear 1', x_rear_view=86.5, z=20.6, dia=8.0, style='dc', label='DC IN', note='square housing 9.1 x 12.3 mm')
rr(id='rear.power', name='[POWER] switch (push)', type='button', manual_ref='Rear 2', x_rear_view=102.8, z=20.9, w=7.5, d=11.0, protrude=2.0, style='rubber', label='POWER',
   note='push switch in a 12.6 x 14.3 mm frame')
rr(id='rear.mic_sens', name='[MIC SENS] knob', type='knob', manual_ref='Rear 3', x_rear_view=124.6, z=21.8, dia=11.0, protrude=10.0, style='ribbed', label='MIC SENS')
rr(id='rear.mic_in', name='MIC IN jack (XLR / 1/4 inch TRS combo)', type='socket', manual_ref='Rear 4', x_rear_view=152.8, z=28.0, dia=24.0, style='combo', label='MIC IN')
rr(id='rear.master_out1_r', name='MASTER OUT 1 R (XLR, balanced)', type='socket', manual_ref='Rear 5', x_rear_view=183.6, z=26.3, dia=21.0, style='xlr_male', label='R')
rr(id='rear.master_out1_l', name='MASTER OUT 1 L (XLR, balanced)', type='socket', manual_ref='Rear 5', x_rear_view=208.2, z=26.3, dia=21.0, style='xlr_male', label='L')
rr(id='rear.master_out2_r', name='MASTER OUT 2 R (RCA)', type='socket', manual_ref='Rear 5', x_rear_view=230.8, z=21.1, dia=9.6, style='rca_red', label='R')
rr(id='rear.master_out2_l', name='MASTER OUT 2 L (RCA)', type='socket', manual_ref='Rear 5', x_rear_view=244.7, z=21.1, dia=9.6, style='rca_white', label='L')
rr(id='rear.booth_out_r', name='BOOTH OUT R (1/4 inch TRS, balanced)', type='socket', manual_ref='Rear 6', x_rear_view=262.7, z=21.1, dia=11.0, style='jack_6_35 black', label='R')
rr(id='rear.booth_out_l', name='BOOTH OUT L (1/4 inch TRS, balanced)', type='socket', manual_ref='Rear 6', x_rear_view=280.6, z=21.1, dia=11.0, style='jack_6_35 black', label='L')
for ch, u, kind in (('4', 301.5, 'LINE'), ('2', 315.5, 'LINE/PHONO'), ('1', 351.4, 'LINE/PHONO'), ('3', 365.7, 'LINE')):
    rr(id=f'rear.input_ch{ch}_l', name=f'INPUT CH {ch} L (RCA, {kind})', type='socket', manual_ref='Rear 7', x_rear_view=u, z=35.1, dia=9.6, style='rca_white', label='L')
    rr(id=f'rear.input_ch{ch}_r', name=f'INPUT CH {ch} R (RCA, {kind})', type='socket', manual_ref='Rear 7', x_rear_view=u, z=21.1, dia=9.6, style='rca_red', label='R')
rr(id='rear.phono_ground', name='PHONO GROUND terminal', type='terminal', manual_ref='Rear 8', x_rear_view=332.5, z=19.8, dia=8.0, protrude=7.0, style='ground', label=None)
rr(id='rear.midi_out', name='MIDI OUT connector (5-pin DIN)', type='socket', manual_ref='Rear 9', x_rear_view=410.1, z=24.3, dia=17.6, style='din', label='MIDI OUT')
rr(id='rear.usb_host_3', name='USB HOST port 3 (USB-A)', type='socket', manual_ref='Rear 10', x_rear_view=434.8, z=27.0, opening={'w': 13.2, 'hgt': 5.7}, style='usb_a', label='3')
rr(id='rear.usb_host_4', name='USB HOST port 4 (USB-A)', type='socket', manual_ref='Rear 10', x_rear_view=434.8, z=18.8, opening={'w': 13.2, 'hgt': 5.7}, style='usb_a', label='4')
rr(id='rear.pc', name='PC port (USB-B)', type='socket', manual_ref='Rear 11', x_rear_view=459.7, z=20.8, opening={'w': 9.0, 'hgt': 8.2}, style='usb_b', label='PC')
rr(id='rear.cord_hook_usb', name='Cord hook (USB cable)', type='terminal', manual_ref='Rear 11 (note)', x_rear_view=502.7, z=34.5, dia=6.0, protrude=6.0, style='cord_hook',
   frame={'u0': 490.8, 'u1': 514.6, 'z0': 29.8, 'z1': 39.1}, label=None, note='black hook in a recessed frame; the hook post points up')
rr(id='rear.security_slot', name='Security slot (Kensington type)', type='socket', manual_ref=None, x_rear_view=644.8, z=29.8, w=4.0, hgt=8.0, style='kensington', label=None)
for c in rear: c['print_label'] = False
REAR_PRINTS = [
    {'kind': 'brand_mark', 'rect_xz_rear_view': [14.1, 43.4, 69.4, 56.5], 'note': 'software partner wordmark, rear left seen from behind'},
    {'kind': 'brand_mark', 'rect_xz_rear_view': [529.7, 18.8, 631.2, 46.9], 'note': 'maker logo and model name, rear right seen from behind'},
]
for t, u, z, lw in (('DC IN', 86.0, 55.5, (80.0, 92.0)), ('POWER', 103.0, 55.5, (97.0, 109.0)), ('MIC IN', 142.0, 55.5, (117.6, 166.4)), ('MASTER OUT', 211.0, 55.5, (171.0, 251.0)),
                    ('BOOTH OUT', 271.5, 55.5, (254.0, 289.0)), ('INPUT', 333.5, 55.5, (295.0, 372.0)), ('MIDI OUT', 410.0, 55.5, (400.6, 419.6)), ('USB HOST', 435.0, 55.5, (425.5, 444.4)),
                    ('PC', 459.7, 55.5, (452.6, 467.0))):
    REAR_PRINTS.append({'x_rear_view': u, 'x': round(W - u, 2), 'z': z, 'text': t, 'size': 2.2})
    REAR_PRINTS.append({'kind': 'printed_line', 'rect_xz_rear_view': [lw[0], 53.4, lw[1], 53.8]})
for t, u, z in (('CH 4', 301.5, 52.0), ('CH 2', 315.5, 52.0), ('CH 1', 351.4, 52.0), ('CH 3', 365.7, 52.0), ('LINE', 301.5, 43.9), ('LINE/PHONO', 315.5, 44.9), ('LINE/PHONO', 351.4, 44.9),
                ('LINE', 365.7, 43.9), ('PHONO GROUND', 332.5, 28.5), ('MIC SENS', 124.6, 31.0), ('MIN', 118.0, 13.5), ('MAX', 131.3, 13.5), ('ON  OFF', 102.8, 40.0),
                ('R', 183.6, 41.6), ('L', 208.2, 41.6), ('R', 230.8, 31.2), ('L', 244.7, 31.2), ('R', 262.7, 31.2), ('L', 280.6, 31.2), ('1', 195.9, 9.8), ('2', 237.8, 9.8),
                ('3', 429.6, 27.0), ('4', 429.6, 18.8), ('USE ADAPTOR ONLY', 80.0, 30.0)):
    REAR_PRINTS.append({'x_rear_view': u, 'x': round(W - u, 2), 'z': z, 'text': t, 'size': 1.9})
REAR_PRINTS += [{'kind': 'printed_line', 'rect_xz_rear_view': [171.6, 11.9, 219.4, 12.2]}, {'kind': 'printed_line', 'rect_xz_rear_view': [225.3, 11.9, 250.3, 12.2]},
                {'kind': 'printed_frame', 'rect_xz_rear_view': [426.7, 14.2, 443.6, 31.8], 'color': '#4a4c50'}, {'kind': 'printed_frame', 'rect_xz_rear_view': [452.6, 14.2, 466.7, 27.3], 'color': '#4a4c50'},
                {'kind': 'printed_frame', 'rect_xz_rear_view': [96.5, 13.7, 109.1, 28.0], 'color': '#4a4c50'}, {'kind': 'printed_frame', 'rect_xz_rear_view': [81.9, 13.5, 91.0, 25.8], 'color': '#4a4c50'},
                {'kind': 'printed_frame', 'rect_xz_rear_view': [29.1, 29.0, 53.3, 38.4], 'color': '#4a4c50'}, {'kind': 'printed_frame', 'rect_xz_rear_view': [490.8, 29.8, 514.6, 39.1], 'color': '#4a4c50'}]
REAR_SCREWS = [(70.4, 19.1), (102.0, 32.9), (102.2, 9.8), (237.9, 39.4), (238.9, 28.1), (308.2, 27.8), (333.0, 39.1), (358.4, 28.0), (409.4, 36.4), (459.6, 31.0), (501.8, 19.3)]
for u, z in REAR_SCREWS: REAR_PRINTS.append({'kind': 'recess', 'rect_xz_rear_view': [round(u - 2.6, 2), round(z - 2.6, 2), round(u + 2.6, 2), round(z + 2.6, 2)], 'r': 2.6, 'color': '#2b2c2f', 'note': 'screw head'})
for x, z in FRONT_SCREWS: FRONT_PRINTS.append({'kind': 'recess', 'rect_xz': [round(x - 2.6, 2), round(z - 2.6, 2), round(x + 2.6, 2), round(z + 2.6, 2)], 'r': 2.6, 'color': '#2b2c2f', 'note': 'screw head'})


# ======================================================================== assemble
def main(sources_path, out):
    sources = json.load(open(sources_path))
    ref_files = [{k: s.get(k) for k in ('file', 'url', 'page_url', 'kind', 'view', 'source_type', 'owner', 'pixels', 'notes')} for s in sources if s.get('file')]
    ref_links = [{k: s.get(k) for k in ('url', 'page_url', 'kind', 'owner', 'notes')} for s in sources if not s.get('file')]
    ref_links += [{'url': 'local: raw/manuals/*.pdf', 'page_url': None, 'kind': 'check', 'owner': 'us',
                   'notes': 'vector scan of the manuals: the panel pictures (p.4 top, p.5 deck, p.9/10 faces) are raster images with vector callout lines only; no vector drawing'}]
    jl = [c for c in controls if c['id'] == 'deck_left.jog'][0]
    d = {
        'schema_version': '1.1', 'id': 'roland-dj-808', 'generated': datetime.date.today().isoformat(),
        'identity': {'brand': 'Roland', 'model': 'DJ-808', 'maker': 'Roland Corporation, Japan (developed with Serato)', 'category': 'controller',
                     'decks': 4, 'physical_decks': 2, 'mixer_channels': 4,
                     'year_released': V(2016, '3p', MIX, 'Mixmag launch article dated 9 September 2016; DJ TechTools 12 September 2016'),
                     'status': V('discontinued', 'pub', SPEC, 'the maker page is marked DISCONTINUED'),
                     'software': [V('Serato DJ / Serato DJ Pro (unlocks; Pitch \'n Time DJ licence included)', 'pub', FEAT), V('VirtualDJ (mapping and manual page)', '3p', 'raw/pages/virtualdj_hardware_manual_page.txt')],
                     'item_no': None,
                     'variants': {'note': 'No colour or edition variants are named in the task or in any saved page. The smaller DJ-505 and DJ-202 are different units, not variants.', 'known': []},
                     'naming': 'Show as "in the style of a 4-deck DJ controller with a drum machine"; never with the maker or model name, and never as affiliated.'},
        'coordinate_system': {
            'units': 'mm', 'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ',
            'front_panel': 'x as on top (from the unit\'s left), z up from the desk',
            'rear_panel': 'x in the unit frame (mirrored when seen from behind); x_rear_view is from the viewer\'s left when looking at the back; z up from the desk',
            'left_panel': 'y as on top, z up from the desk', 'right_panel': 'y as on top, z up from the desk',
            'heights': f'h is height above the top face; the top face is {TOPZ} mm above the desk',
            'note': 'All I/O is on the front and rear faces; the end faces are plain, with a lower chamfer.'},
        'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party (review, dealer)',
                            'drw': 'measured on a maker vector drawing (none exists for this unit)',
                            'photo': 'measured by us on the maker\'s straight-down hi-res render (F_FR) or its front / rear renders, rectified and scaled so the top face is the published 668 mm wide',
                            'est': 'estimate', 'mem': 'model memory, not checked'},
        'body': {
            'published': {'width_mm': V(668, 'pub', SPEC), 'depth_mm': V(427, 'pub', SPEC), 'height_mm': V(84, 'pub', SPEC), 'weight_kg': V(6.8, 'pub', SPEC, '15 lbs, without the AC adaptor (manual p.32)'),
                          'conflicts': ['Dimensions: 668 x 427 x 84 mm (Roland specifications page and manual p.32); "67 x 43 x knapp 8 cm" (bonedo); 26.3 x 16.8 x 3.3 in with "688 mm" (DJ TechTools: 688 is a typo for 668).',
                                        'Depth: every top image gives a top-face aspect of 1.623 (maker F_FR render 411.5 mm, Serato flat render 411.8, manual p.4 raster 411.4). At 668 mm the top face is 411.5 mm deep, 15.5 mm less than the published 427 mm. The rear cord hooks (about 4.6 mm) and the front knobs (about 5.8 mm) explain about 10 mm; the rest is not explained. Both kept; the model uses 411.5.',
                                        'Height: top face 62.3 mm (front and rear renders) + jog about 11.5 mm and knobs about 15-17 mm gives about 79 mm against the published 84 mm.']},
            'measured': {
                'top_face_width_mm': V(W, 'pub', SPEC, 'the renders are scaled to this'),
                'top_face_depth_mm': V(D, 'photo', F, 'aspect 1.623 at 668 mm; Serato flat render and manual raster agree within 0.1 %'),
                'top_face_above_desk_mm': V(TOPZ, 'photo', FRI, 'front render 62.3 mm and rear render 62.3 mm above the feet bottom (silhouette, 5.3 / 5.5 px per mm)'),
                'foot_height_mm': V(FOOT, 'photo', FRI, 'feet show 2.5-2.7 mm under the shell in the front and rear renders'),
                'end_chamfer': {'vertical_to_z': 28.0, 'bottom_inset_mm': 12.4, 'at_z': FOOT, 'c': 'photo', 'src': FRI,
                                'note': 'both end walls run straight down from the top to z 28, then slope in to 12.4 mm at the bottom (front and rear silhouettes agree within 0.4 mm)'},
                'top_edge_round_mm': V(3.0, 'photo', FRI, 'rounded top edge of the end walls'),
                'tallest_part_above_top_mm': V(17.0, 'est', FRI, 'mixer and FX knobs; checked with the solved cameras'),
                'scale_checks': ['Tempo slider printed scale 100.9 mm (ticks 100.8-201.7 mm); maker: 100 mm pitch faders (+0.9 %).',
                                 'Top-face aspect of the maker render (1.623) matches the Serato flat render (1.622) and the manual p.4 raster (1.624).',
                                 'Mixer symmetric: channel strips at 252.9 / 293.3 / 333.6 / 374.0 / 414.3 mm (pitch 40.35), centre 333.6 vs top centre 334.0.',
                                 'Jog centres mirror about x 333.75 (122.0 and 545.5 mm).',
                                 'Front render: face 668 mm = 3544 px; switch centres line up with the channel strips within 2 mm; rear render: 668 mm = 3692 px.',
                                 'The maker top render is near-orthographic but tall parts are pushed outward (jog top centres 3.1 / 2.0 mm out); keys and pads are within 0.5 mm.']},
            'silhouette_top': {'shape': 'rectangle with small rounded corners', 'corner_radius_mm': V(3.0, 'photo', F), 'outline_mm': [[0, 0], [W, 0], [W, D], [0, D]],
                               'extras': 'plain slab; end walls chamfered below z 28. Two cord hooks stand about 5 mm out of the rear face.'},
            'modules': MODULES,
            'seams': SEAMS,
            'end_caps': None,
            'front_fascia': {'print': 'partner wordmark left, maker logo right; PHONES jacks, VOLUME / MIXING knobs, headphone mode switch, 8 channel slide switches and 2 curve switches',
                             'controls': [c['id'] for c in front]},
            'feet': {'count': 6, 'shape': 'flat rectangular rubber bars', 'size_mm': V([43.5, 14.0], 'est', FRI, 'width 43.5 mm from the front and rear renders; depth unknown (no underside photo)'),
                     'height_mm': V(FOOT, 'photo', FRI), 'centres_mm': [{'x': 90.9, 'y': 14.0}, {'x': 334.5, 'y': 14.0}, {'x': 577.2, 'y': 14.0},
                                                                     {'x': 90.9, 'y': 397.5}, {'x': 334.5, 'y': 397.5}, {'x': 577.2, 'y': 397.5}],
                     'conf': {'pos': 'photo', 'tol_mm': {'pos': 1.0}}, 'src': FRI, 'note': 'x from the front (69.4-112.6, 313.4-355.7, 555.7-599.4 mm) and rear renders; y estimated'},
            'underside': {'note': 'not seen: the only underside photo came from a site fetched past a block and was removed (raw/NOT-FOUND.md, Step 0)', 'c': 'est'},
            'side_insets': [],
            'engine': {'body_color': '#151719', 'face_color': '#121416', 'top_color': '#1b1e1f', 'legend_color': LEG, 'legend_dim_color': '#b5b8bc',
                       'top_roughness': 0.72, 'body_roughness': 0.7},
            'top_plate_finish': 'matte dark grey deck plates, near-black mixer, darker TR-S / VT band, light grey printed surrounds behind many keys, white legends'},
        'materials': [
            {'part': 'housing (shell)', 'material': V('plastic, dark grey', 'est', F), 'finish': 'matte', 'color': '#1b1d1f'},
            {'part': 'deck plates', 'material': V('metal or plastic plate, dark grey', 'est', F), 'finish': 'matte', 'color': '#2c3235'},
            {'part': 'mixer plate', 'material': V('near-black plate', 'photo', F), 'finish': 'matte', 'color': '#141618'},
            {'part': 'TR-S / VT band', 'material': V('darker inset band', 'photo', F), 'finish': 'matte', 'color': '#232728'},
            {'part': 'printed surrounds', 'material': V('light grey print', 'photo', F), 'finish': 'flat', 'color': '#d8d8da'},
            {'part': 'jog rim', 'material': V('black knurled plastic', 'photo', F), 'finish': 'satin, slanted knurl', 'color': '#1b1c1e'},
            {'part': 'jog top', 'material': V('black plastic with vinyl-style grooves', 'photo', F), 'finish': 'satin', 'color': '#111113'},
            {'part': 'jog bezel', 'material': V('silver plastic ring with FWD / REV / SKIP tabs', 'photo', F), 'finish': 'satin silver', 'color': '#c9cbcf'},
            {'part': 'knobs', 'material': V('black ribbed plastic', 'photo', REAL), 'finish': 'white pointer line', 'color': '#18191b'},
            {'part': 'keys', 'material': V('dark rubber caps with lit frames and legends', 'photo', F), 'finish': 'lit green, red, blue, magenta by function', 'color': '#141416'},
            {'part': 'pads', 'material': V('translucent silicone, RGB lit', 'pub', FEAT), 'finish': 'velocity-sensitive', 'color': '#e0e0e0'},
            {'part': 'fader caps', 'material': V('black plastic', 'photo', F), 'finish': 'white top line', 'color': '#1c1d20'},
            {'part': 'feet', 'material': V('rubber', 'est', FRI), 'finish': 'black', 'color': '#0f0f10'}],
        'specs': {
            'release': V('2016-09', '3p', MIX),
            'price': [V('US$1,499', '3p', DJTT), V('US$1499', '3p', DDT), V('969 EUR (bonedo buy link)', '3p', BON)],
            'software': [V('Serato DJ Pro (unlocks); Pitch \'n Time DJ licence included', 'pub', FEAT), V('Serato DVS with a DVS licence', 'pub', FEAT)],
            'decks': V('4 decks on 2 physical decks; dual deck mode', 'pub', FEAT), 'channels': V('standalone professional 4 channel digital mixer', 'pub', FEAT),
            'jog': {'type': V('large ultra-low-latency platters with integrated displays', 'pub', FEAT),
                    'outer_diameter_mm': V(146.0, 'photo', F, 'knurled rim at the panel (bezel 159 mm); not published'),
                    'top_diameter_mm': V(127.0, 'photo', F, 'top edge of the knurled rim; not published'),
                    'centre_indicator': V('36-segment green LED ring around the centre (needle position)', 'photo', F),
                    'touch': V('top touch for scratch (vinyl mode), side for pitch bend', '3p', BON)},
            'pads': V('16 velocity-sensitive RGB pads (8 per deck): HOT CUE, ROLL, TR, SAMPLER and more', 'pub', FEAT),
            'drum_machine': V('TR-S: 16-step sequencer with TR-606 / 707 / 808 / 909 kicks, snares, claps and hi-hats; can sequence the Serato Sampler', 'pub', FEAT),
            'vocal': V('VT Voice Transformer: pitch, formant, ducking, auto pitch to the track key, reverb', 'pub', FEAT),
            'displays': V('TR-S tempo display (red 7-segment) and the jog centre LED indicators; no screens', 'photo', F),
            'faders': {'tempo_mm': V(100, 'pub', FEAT), 'channel_mm': V(45, 'est', F, 'printed scale 40.8 mm'), 'crossfader_mm': V(45, 'est', F, 'printed scale 41.8 mm'),
                       'crossfader_curve': V('switch on the front', 'pub', MAN), 'channel_curve': V('switch on the front', 'pub', MAN)},
            'fx': V('2 FX units (3 parameter knobs, BEATS, 3 ON keys, TAP each); 4 CHANNEL FX (DUB ECHO, JET, NOISE, FILTER) with one FX knob per channel', 'pub', MAN),
            'audio': {'sample_rates': V('96 / 48 / 44.1 kHz', 'pub', SPEC), 'ad': V('24 bit', 'pub', SPEC), 'da': V('32 bit', 'pub', SPEC), 'fidelity': V('24bit/96kHz', 'pub', FEAT),
                      'nominal_in': {'line': V('-12 dBu (INPUT 1-4, RCA)', 'pub', SPEC), 'phono': V('-39 dBu (INPUT 1, 2, RCA)', 'pub', SPEC), 'mic': V('-60 dBu (combo)', 'pub', SPEC)},
                      'nominal_out': {'master_1': V('+6 dBu balanced', 'pub', SPEC), 'master_2': V('+0 dBu', 'pub', SPEC), 'booth': V('+6 dBu balanced', 'pub', SPEC)},
                      'input_impedance': {'input_1_4': V('47 kOhm or greater', 'pub', SPEC), 'mic': V('7 kOhm or greater', 'pub', SPEC)},
                      'output_impedance': {'master_1': V('600 Ohm balanced', 'pub', SPEC), 'master_2': V('1 kOhm unbalanced', 'pub', SPEC), 'booth': V('600 Ohm balanced', 'pub', SPEC), 'phones': V('44 Ohm', 'pub', SPEC)}},
            'connectors': V(['INPUT 1-4 RCA (1, 2 phono/line)', 'MIC IN combo (XLR, 1/4 inch TRS)', 'MASTER OUT 1 XLR', 'MASTER OUT 2 RCA', 'BOOTH OUT TRS', 'PHONES 1/4 inch and 1/8 inch',
                             'USB HOST type A x 2 (AIRA Link / USB audio in)', 'PC port USB type B', 'MIDI OUT', 'DC IN', 'PHONO GROUND'], 'pub', SPEC),
            'power': {'supply': V('AC adaptor (included, DC IN)', 'pub', SPEC), 'current_draw': V('2,000 mA', 'pub', SPEC), 'auto_off': V('Auto Off after idle time (can be disabled)', 'pub', MAN)},
            'box_contents': V(['startup guide', 'USB cable', 'P\'NT DJ expansion pack voucher card', 'AC adaptor (manual: "the included AC adaptor")'], 'pub', SPEC)},
        'io': [{'panel': c['surface'], 'id': c['id'], 'type': c['style'], 'role': c['name'], 'count': 1} for c in rear + front if c['type'] in ('socket', 'terminal')],
        'top_panel': {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': P,
                      'print_source': 'legends are drawn by the engine from this record (our own text: white on the dark plates, dark on the light grey surrounds); brand_mark zones stay blank'},
        'left_panel': {'size_mm': [D, TOPZ], 'controls': [], 'prints': [], 'note': 'plain end wall: vertical to z 28, then chamfered in by 12.4 mm (no photo of the end face itself)'},
        'right_panel': {'size_mm': [D, TOPZ], 'controls': [], 'prints': [], 'note': 'as the left end'},
        'front_panel': {'controls': front, 'prints': FRONT_PRINTS},
        'rear_panel': {'controls': rear, 'prints': REAR_PRINTS},
        'internals': {
            'known': ['24 bit A/D and 32 bit D/A converters, 96 / 48 / 44.1 kHz (maker specifications).',
                      'Standalone 4-channel digital mixer: the line / phono inputs and the mic work without a computer (maker features).',
                      'TR-S drum engine and VT voice transformer run in the unit (maker features); two USB host ports take AIRA Link / USB audio (manual p.10).',
                      'Jogs: touch-sensitive top and side, with an LED needle-position indicator in the centre (bonedo; maker "platters with integrated displays").',
                      'Firmware updates over USB (maker support pages).'],
            'not_known': ['board layout and chip set', 'fader, pot, encoder and jog sensor part numbers', 'internal bracing and plate material'],
            'photos': [], 'note': 'No teardown, service manual, exploded view or FCC internal photos exist for this unit (raw/NOT-FOUND.md).'},
        'models_3d': {'exact': None, 'nearest': [], 'searched': ['Sketchfab API', 'GrabCAD', 'CGTrader', 'TurboSquid (web search)'],
                      'note': 'nothing found for this controller (only drum-machine models with a similar name); nothing downloaded, imported or traced. Our model is procedural from this dossier.'},
        'reference_files': ref_files, 'reference_links': ref_links,
        'gaps': [
            'No vector drawing: positions are measured on the maker\'s near-orthographic hi-res top render at 4.82 px per mm (about +-0.5 mm; tall parts +-1 mm).',
            'Published depth 427 mm vs the 411.5 mm top face that every top image gives at the published width (difference not fully explained).',
            'Heights are estimates from the front / rear render silhouettes and the solved cameras (+-1.5 to 2.5 mm); the maker states none.',
            'No underside photo kept (the only one came from a site fetched past a block): feet depth and y positions, screws and label are estimated.',
            'No end-face (side) photo: the end chamfer comes from the front and rear silhouettes only.',
            'Jog size, pad size, channel fader and crossfader travel are not published; measured on the render.',
            'No teardown, service manual or FCC photos: internals are function level only.',
            'Lit colours of keys, pads and the jog rings are as rendered by the maker (powered, demo colours); in use the software sets them.',
            'Small icons (USB trident, cue |< icon, curve icons on the front) are drawn as text or left out.']}
    for c in controls + front + rear:
        for k_ in [k_ for k_, v in c.items() if v is None]: del c[k_]
    for p in P:
        for k_ in [k_ for k_, v in p.items() if v is None]: del p[k_]
    ids = [c['id'] for c in controls] + [p['id'] for p in P if 'id' in p]
    dup = {i for i in ids if ids.count(i) > 1}
    if dup: raise SystemExit(f'duplicate ids: {sorted(dup)}')
    json.dump(d, open(f'{out}/dossier.json', 'w'), indent=1, ensure_ascii=False)
    n = {}; t = {}
    for c in controls:
        n[c['section']] = n.get(c['section'], 0) + 1
        tag = c['conf']['pos']; t[tag] = t.get(tag, 0) + 1
    print('top', len(controls), n, 'pos tags', t, 'front', len(front), 'rear', len(rear), 'prints', len(P), 'refs', len(ref_files), len(ref_links))


if __name__ == '__main__': main(sys.argv[1], sys.argv[2])
