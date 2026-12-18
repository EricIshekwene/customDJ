"""Build djm-a9/dossier.json from the measurements taken on the maker's vector drawings.
Top: quick start guide DRH1701A p.1 (the same drawing as the manual DRI1785B p.9, without the red callouts), read with
tools/features.py and tools/near.py; scale k = 407.4 / 292.311 = 1.393721 mm per pt (body width = published width).
Front and rear: manual DRI1785B p.10 (tools/faces.py), k = 407.4 / 419.546 = 0.971050 mm per pt.
Colours of lit parts: sampled on the maker top render (tools/sample.py; first on the zZounds copy, re-checked on the DJ City AU copy
after the zZounds copy was removed on 2026-12-18 as fetched past a block); body colours on real photos (bonedo).
usage: python3 -I tools/build_dossier.py   (writes dossier.json in the device folder)"""
import json, math, os

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAN = 'raw/manuals/DJM-A9_DRI1785B_manual_en.pdf'
QS = 'raw/manuals/DJM_A9_DRH1701A_quickstart_manual.pdf'
TOPD = QS + '#page=1'                 # top drawing used for measuring
P9 = MAN + '#page=9'                  # the same top drawing with callouts (cross-check)
P10 = MAN + '#page=10'                # front and rear drawings
SPEC = MAN + '#page=89'
ZT = 'raw/photos-retailer/djcityau_Pioneer-DJ-DJM-A9-DJ-Mixer-4-Channel00019.jpg'   # maker top render, DJ City AU copy (the zZounds copy first used was removed 2026-12-18)
NEWS = 'raw/pages/pioneerdj_news_2023_launch.txt'
PROD = 'raw/pages/pioneerdj_product_djm-a9.txt'
B10 = 'raw/photos-other/bonedo_10_Pioneer_DJM-A9-60933.jpg'
B09 = 'raw/photos-other/bonedo_09_Pioneer_DJM-A9-61008.jpg'

W, D = 407.4, 423.8          # top face incl. the front fascia band (drw); the top plate itself ends at y 418.4
TOP = 87.5                   # top face above the desk (drw, front view)
K_TOP, K_FACE = 407.4 / 292.311, 407.4 / 419.546

def T(v, c, src=None, note=None):
    d = {'v': v, 'c': c, 'src': src}
    if note: d['note'] = note
    return d

def conf(pos='drw', size='drw', h='est', tp=0.3, ts=0.3, th=1.5):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}

C = []
def add(id, section, type, name, x, y, src=TOPD, cf=None, **kw):
    c = {'id': id, 'section': section, 'type': type, 'name': name, 'x': round(x, 2), 'y': round(y, 2)}
    c.update({k: v for k, v in kw.items() if v is not None}); c['surface'] = 'top'; c['conf'] = cf or conf(); c['src'] = src; C.append(c); return c

BLUE, ORANGE, RED, WHITE, GREEN = '#0272f9', '#fb9a42', '#e04546', '#e9e8f6', '#08ad08'
KN_H = 19.9       # 16 mm knobs: cap top at 107.4 mm above the desk in the front and rear views (pointer ridge 107.9 = published height)
def knob16(id, section, name, x, y, label=None, sides=None, ref=None, fn=None, dots=11, centre=False, h=KN_H, hconf='drw', **kw):
    sc = {'dots': dots, 'gap_mm': 1.4}
    if centre: sc['centre_mark'] = True
    return add(id, section, 'knob', name, x, y, dia=13.6, ring_dia=16.0, h=h, shape='round', style=kw.pop('style', 'knob_pointer'),
               label=label, side_labels=sides, scale=sc if dots else None, manual_ref=ref, function=fn,
               ring_note='white skirt ring, 16.0 mm outer (drw); ribbed black cap about 13.6 mm (drw inner outline 14.6 x 12.7, est)',
               cf=conf(h=hconf, th=0.8 if hconf == 'drw' else 2.0), **kw)
def knob14(id, section, name, x, y, label=None, sides=None, ref=None, fn=None, centre=False, h=KN_H, **kw):
    sc = {'dots': 11, 'gap_mm': 1.4}
    if centre: sc['centre_mark'] = True
    return add(id, section, 'knob', name, x, y, dia=14.06, h=h, shape='round', style=kw.pop('style', 'knob_pointer'), label=label, side_labels=sides, scale=sc,
               manual_ref=ref, function=fn, cf=conf(h='drw', th=1.0), **kw)
def key(id, section, name, x, y, w=13.98, d=9.28, text=None, light=BLUE, style='framed', ref=None, fn=None, hole=(14.6, 9.9), label=None, sub=None, **kw):
    return add(id, section, 'button', name, x, y, w=w, d=d, h=kw.pop('h', 3.0), shape='rounded_rect', style=style, corner_r=1.0, light=light, cap_text=text,
               hole={'w': hole[0], 'd': hole[1]} if hole else None, label=label, sublabel=sub, manual_ref=ref, function=fn, cf=conf(h='est', th=1.0), **kw)
def led(id, section, name, x, y, w=5.0, d=2.8, col=BLUE, ref=None, fn=None, **kw):
    return add(id, section, 'led_meter', name, x, y, w=w, d=d, style='indicator', leds={'count': 1, 'pitch': 1, 'shape': 'rect', 'w': w - 1.0, 'd': max(0.8, d - 1.0), 'colors': [col], 'lit': 1},
               light=col, manual_ref=ref, function=fn, cf=conf(size='drw', h='est', th=0.5), **kw)

# ------------------------------------------------------------------ USB section (manual p.57, USB/MIDI section 1-2)
for k, (side, bx) in enumerate([('a', 26.88), ('b', 72.72)]):
    add(f'usb.{side}_usb_b', 'usb', 'socket', f'USB {side.upper()} port, USB Type-B (PC/Mac)', bx - 7.78, 36.35, w=12.04, d=11.0, style='usb_b',
        opening={'w': 8.45, 'hgt': 7.83}, covered=True, label=None, manual_ref='USB/MIDI 1', function=f'PC/Mac {side.upper()} (USB-B); shares the deck with the USB-C port next to it',
        note=('drawn open on the drawing (cover slid back)' if side == 'a' else 'hidden under the closed cover on the drawing; same layout as port A assumed (est)'),
        cf=conf(pos='drw' if side == 'a' else 'est', size='drw', tp=0.3 if side == 'a' else 1.0))
    add(f'usb.{side}_usb_c', 'usb', 'socket', f'USB {side.upper()} port, USB Type-C (PC/Mac)', bx + 8.22, 40.27, w=8.7, d=2.7, style='usb_c', opening={'w': 8.7, 'hgt': 2.7},
        covered=True, manual_ref='USB/MIDI 1', function=f'PC/Mac {side.upper()} (USB-C); only one of the two ports per deck is active',
        cf=conf(pos='drw' if side == 'a' else 'est', size='drw', tp=0.3 if side == 'a' else 1.0))
    led(f'usb.{side}_indicator', 'usb', f'USB {side.upper()} connection indicator (light strip under the port cover)', bx, 47.45, w=31.2, d=1.3, col='#0346d8',
        ref='USB/MIDI 2', fn='blinks when a PC/Mac is connected; slow blink without the driver', light_note='blue strip, sampled on the maker render')

# ------------------------------------------------------------------ MIC section (manual p.34-35)
knob14('mic.level_1', 'mic', 'MIC 1 LEVEL knob', 26.9, 71.8, label='1', ref='MIC 1', fn='MIC 1 input level', sides=['-∞', '0'])
knob14('mic.level_2', 'mic', 'MIC 2 LEVEL knob', 26.9, 95.97, label='2', ref='MIC 1', fn='MIC 2 input level', sides=['-∞', '0'])
knob14('mic.eq_hi', 'mic', 'MIC EQ HI knob', 26.9, 123.61, label='HI', ref='MIC 2', fn='mic HI EQ, -12 to +12 dB (10 kHz)', sides=['-12', '+12'], centre=True)
knob14('mic.eq_low', 'mic', 'MIC EQ LOW knob', 26.9, 147.79, label='LOW', ref='MIC 2', fn='mic LOW EQ, -12 to +12 dB (100 Hz)', sides=['-12', '+12'], centre=True)
add('mic.talkover', 'mic', 'button', 'TALKOVER button', 26.9, 174.2, dia=7.0, hole_dia=9.5, h=2.5, shape='round', style='round_unlit_dot', light='#fe4747', label='TALKOVER',
    led_dot={'dia': 3.0, 'color': '#fe4747'}, manual_ref='MIC 3', function='talkover on / off (lights when on)', cf=conf(h='est', th=1.0))
for k, (t, y) in enumerate([('ECHO', 198.2), ('PITCH', 218.7), ('MEGA-\nPHONE', 239.2)]):
    key(f'mic.fx_{t.split("-")[0].lower()}', 'mic', f'MIC FX {t.replace(chr(10), "")} button', 26.9, y, text=t, ref='MIC 4', fn='select a mic effect (lit when selected)',
        label='MIC FX' if k == 0 else None)
add('mic.fx_parameter', 'mic', 'knob', 'MIC FX PARAMETER knob', 26.83, 267.7, dia=13.6, ring_dia=16.0, h=KN_H, shape='round', style='knob_pointer', label='PARAMETER',
    side_labels=['LOW', 'HI'], manual_ref='MIC 5', function='mic effect parameter', cf=conf(h='drw', th=0.8))
key('mic.reverb', 'mic', 'MIC REVERB button', 26.9, 301.5, text='ON', ref='MIC 6', fn='mic reverb on / off', label='MIC REVERB')
add('mic.reverb_parameter', 'mic', 'knob', 'MIC REVERB PARAMETER knob', 26.83, 326.49, dia=13.6, ring_dia=16.0, h=KN_H, shape='round', style='knob_pointer',
    label='PARAMETER', side_labels=['MIN', 'MAX'], manual_ref='MIC 7', function='mic reverb amount', cf=conf(h='drw', th=0.8))
led('mic.beat_fx_indicator', 'mic', 'MIC BEAT FX indicator', 26.9, 358.0, ref='MIC 8', fn='lit when CH SELECT is MIC; blinks while Beat FX runs on the mic', label='BEAT FX')
add('mic.on', 'mic', 'button', 'MIC ON button (push to talk)', 26.9, 384.2, dia=10.4, hole_dia=13.4, h=3.0, shape='round', style='round_framed', light=BLUE, cap_text='ON',
    ring={'dia': 12.0, 'color': BLUE, 'note': 'lit blue ring around a dark cap (maker render)'}, label='MIC', sublabel=None, manual_ref='MIC 9',
    function='mic on / off; hold for push to talk', cf=conf(h='est', th=1.0))
key('mic.phantom', 'mic', 'MIC 1 PHANTOM ON/OFF (+48V) button', 74.68, 71.8, text='+48V', light='#d83e3f', ref='MIC 10', fn='hold to switch 48 V phantom power on MIC 1 (XLR)',
    label='ON/OFF', group_label='MIC 1 PHANTOM')

# ------------------------------------------------------------------ Bluetooth and MIDI (manual p.59, p.57)
key('bluetooth.pairing', 'bluetooth', 'BLUETOOTH PAIRING button', 74.7, 96.75, text='BT', cap_icon=None, light='#2a52c8', style='framed_icon', ref='Bluetooth 1',
    fn='pair a Bluetooth device; blinks while waiting, lit when connected', label='PAIRING', group_label='BLUETOOTH',
    cap_note='Bluetooth rune printed on the cap (drawn here as text BT; the rune is a registered mark)')
key('midi.on_off', 'midi', 'MIDI ON/OFF button', 74.7, 123.3, text='—', ref='MIDI', fn='MIDI output on / off', label='ON/OFF', group_label='MIDI')
key('midi.start_stop', 'midi', 'MIDI START/STOP button', 74.7, 143.84, text='►/■', ref='MIDI', fn='send MIDI start / stop', label='START/STOP')

# ------------------------------------------------------------------ Sound Color FX (manual p.38)
add('scfx.center_lock_switch', 'sound_color_fx', 'switch', 'CENTER LOCK switch (OFF / ON)', 74.9, 178.1, w=14.0, d=7.3, h=4.0, shape='slide', style='slide_2pos',
    lever={'w': 9.6, 'd': 6.2, 'x': 76.4, 'position': 1, 'c': 'drw', 'src': TOPD}, position=1, orientation='horizontal', positions=['OFF', 'ON'], manual_ref='SCFX 2',
    function='lock the COLOR knobs at the centre when turned through it', note='lever drawn at ON (right); the maker render agrees', cf=conf(h='est', th=1.5))
led('scfx.center_lock_indicator', 'sound_color_fx', 'CENTER LOCK indicator', 89.9, 166.1, w=4.0, d=1.8, col='#f2f3ff', ref='SCFX 1', fn='lit when CENTER LOCK is ON')
for k, (t, x, y) in enumerate([('SPACE', 64.2, 198.2), ('DUB\nECHO', 85.15, 198.2), ('CRUSH', 64.2, 218.7), ('SWEEP', 85.15, 218.7), ('NOISE', 64.2, 239.21), ('FILTER', 85.15, 239.21)]):
    key(f'scfx.{t.split(chr(10))[0].lower()}', 'sound_color_fx', f'SOUND COLOR FX {t.replace(chr(10), " ")} button', x, y, text=t, light=WHITE, ref='SCFX 3',
        fn='select a Sound Color FX (blinks when selected)', light_note='caps glow white-lilac in the maker render')
knob16('scfx.parameter', 'sound_color_fx', 'SOUND COLOR FX PARAMETER knob', 74.73, 267.7, label='PARAMETER', sides=['MIN', 'MAX'], ref='SCFX 4', fn='Sound Color FX parameter')

# ------------------------------------------------------------------ Headphones A (manual p.31)
key('phones_a.link_cue', 'headphones_a', 'HEADPHONES A LINK CUE button', 64.2, 301.5, text='LINK\nCUE', light='#d58a03', ref='Headphones 1', fn='monitor the LINK MONITOR sound',
    group_label=None)
key('phones_a.mono_split', 'headphones_a', 'HEADPHONES A MONO SPLIT button', 85.2, 301.5, text='MONO\nSPLIT', light='#d58a03', ref='Headphones 2', fn='cue left / master right when lit')
knob16('phones_a.mix', 'headphones_a', 'HEADPHONES A MIX knob', 74.73, 326.49, label='MIX', sides=['CUE', 'MASTER'], ref='Headphones 3', fn='cue / master balance', centre=True)
knob16('phones_a.level', 'headphones_a', 'HEADPHONES A LEVEL knob', 74.73, 355.01, label='LEVEL', sides=['-∞', '0'], ref='Headphones 4', fn='headphones A volume')
add('phones_a.jack_mini', 'headphones_a', 'socket', 'PHONES A 3.5 mm stereo mini jack', 74.7, 385.9, dia=7.5, style='jack_3_5', protrude=0.6, label='PHONES A',
    manual_ref='Headphones 5', function='headphones A (use one of the two jacks)', cf=conf(h='est'))
add('phones_a.jack_quarter', 'headphones_a', 'socket', 'PHONES A 1/4 in (6.35 mm) stereo jack', 74.7, 403.89, dia=11.0, style='jack_6_35_gold', protrude=0.6,
    insert_color='#c9a24a', manual_ref='Headphones 5', function='headphones A', note='gold-coloured jack bush in the render and real photos', cf=conf(h='est'))

# ------------------------------------------------------------------ channels 1-4 (manual p.24-26)
CHX = [123.6, 166.6, 209.6, 252.6]   # channel centre lines (drw: 43.0 mm pitch)
FADER_Y0, FADER_Y1 = 286.3, 337.27
for n, x in enumerate(CHX, 1):
    s = f'ch{n}'
    add(f'{s}.input_selector', s, 'rotary_switch', f'CH{n} input selector', x, 38.4, dia=13.0, h=15.5, shape='round', style='selector_pointer_bar', angle_deg=0,
        positions=['Bluetooth', 'USB A', 'USB B', 'DIGITAL', 'LINE', 'PHONO', 'RETURN', 'USB (mobile)'], position='LINE', label=None,
        manual_ref='Channel 1', function='input source for this channel',
        note='a black rotary selector with a raised white pointer bar; centre from the drawn outline (est 0.5 mm), set at LINE as in the drawing and the maker render',
        cf=conf(pos='drw', size='drw', h='drw', tp=0.6, ts=0.5, th=1.0))
    knob14(f'{s}.trim', s, f'CH{n} TRIM knob', x, 67.59, label='TRIM', sides=['-∞', '+9'], ref='Channel 3', fn='input gain', style='knob_pointer')
    for band, y in [('HI', 98.6), ('MID', 131.07), ('LOW', 163.57)]:
        knob16(f'{s}.eq_{band.lower()}', s, f'CH{n} EQ/ISO {band} knob', x + 0.08, y, label=band, sides=['-26/-∞', '+6'], ref='Channel 4',
               fn=f'{band} EQ or isolator, -26 dB (EQ) or -∞ (ISO) to +6 dB', centre=True)
    add(f'{s}.color', s, 'knob', f'CH{n} COLOR knob (Sound Color FX, centre lock)', x, 208.55, dia=13.95, skirt_dia=17.7, h=19.9, shape='round', style='knob_pointer_cap',
        cap_color='#3a3c40', cap_metal=True, label='COLOR', side_labels=['LOW', 'HI'], manual_ref='Channel 5', function='Sound Color FX amount; clicks to a stop at the centre when CENTER LOCK is on',
        cap_note='dark brushed-metal top in the maker render', cf=conf(h='drw', th=0.8))
    add(f'{s}.level_meter', s, 'led_meter', f'CH{n} channel level indicator', x - 19.8, 109.08, w=3.4, d=99.2, orientation='vertical', style='meter_column',
        leds={'count': 15, 'pitch': 6.5, 'y0': 63.58, 'shape': 'rect', 'w': 1.5, 'd': 4.5,
              'colors': ['#fe6f5c'] + ['#ffd35c'] * 4 + ['#74e876'] * 10, 'lit': 15, 'labels': ['12', '9', '6', '3', '0', '-3', '-6', '-9', '-12', '-15', '-18', '-21', '-24', '-27', '-30']},
        manual_ref='Channel 2', function='pre-fader level', light='#74e876', light_note='1 red, 4 yellow, 10 green (maker render, all lit)', cf=conf(h='est', th=0.5))
    key(f'{s}.cue_a', s, f'CH{n} CUE A button', x - 8.3, 244.8, w=17.68, d=8.68, text='CUE', light='#fb9a42', style='lit_full', hole=(18.4, 9.5), label='A',
        ref='Channel 6', fn='cue this channel to headphones A')
    key(f'{s}.cue_b', s, f'CH{n} CUE B button', x + 11.0, 244.8, w=11.68, d=8.68, text='CUE', light='#f58d2d', style='framed', hole=(12.5, 9.5), label='B',
        ref='Channel 7', fn='cue this channel to headphones B')
    led(f'{s}.beat_fx_indicator', s, f'CH{n} BEAT FX indicator', x - 8.3, 259.82, ref='Channel 8', fn='lit when CH SELECT picks this channel; blinks while Beat FX runs')
    add(f'{s}.fader', s, 'channel_fader', f'CH{n} channel fader', x, 311.8, slot={'x': x, 'y0': FADER_Y0, 'y1': FADER_Y1, 'w': 3.0},
        travel_mm=T(44.0, 'drw', TOPD, 'printed scale 0-10 spans 44.0 mm (4.40 mm pitch); the slot is 51.0 mm long'),
        cap={'w': 20.8, 'd': 9.0, 'h': 14.0, 'color': '#2c2c2e', 'finish': 'black with a white centre stripe', 'line_color': '#f6f6f6', 'shape': 'flat'},
        scale={'x0': x - 14.0, 'x1': x + 14.0, 'y0': 289.8, 'y1': 333.8, 'marks': 11, 'pitch_mm': 4.40, 'figures': '10..0 on the channel dividers', 'note': 'printed as lines in panels_and_prints'},
        h=14.0, shape='slot', style='fader_flat', orientation='vertical', position=0.5, manual_ref='Channel 9', function='channel level (curve set by CH FADER)',
        note='cap drawn at the middle of its travel as in the drawing', cf=conf(h='est', th=2.0))
    add(f'{s}.xf_assign', s, 'switch', f'CH{n} CROSSFADER ASSIGN switch (A / THRU / B)', x, 363.8, w=13.0, d=7.4, h=4.5, shape='slide', style='slide_3pos',
        lever={'w': 5.7, 'd': 6.7, 'position': 'THRU', 'c': 'drw', 'src': TOPD}, position=0.5, orientation='horizontal', positions=['A', 'THRU', 'B'], label='A  THRU  B',
        manual_ref='Channel 10', function='assign the channel to crossfader side A, B or bypass', cf=conf(h='est', th=1.5))
add('mixer.crossfader', 'mixer', 'crossfader', 'Crossfader (MAGVEL FADER)', 188.13, 401.08, slot={'y': 401.1, 'x0': 160.5, 'x1': 215.7, 'w': 3.4},
    travel_mm=T(45.0, 'drw', TOPD, 'tick marks span 45.0 mm (165.6..210.6, 4.5 mm pitch); slot 55.2 mm'),
    cap={'w': 11.8, 'd': 20.8, 'h': 15.25, 'color': '#2c2c2e', 'finish': 'black with a white centre stripe', 'line_color': '#f6f6f6', 'shape': 'flat'},
    scale={'x0': 165.6, 'x1': 210.6, 'y0': 388.98, 'y1': 413.18, 'marks': 11, 'pitch_mm': 4.5, 'note': 'printed as lines in panels_and_prints'}, h=15.25, shape='slot', style='fader_flat', orientation='horizontal', position=0.5,
    manual_ref='Channel 11', function='A / B balance (curve set by CROSSFADER)', note='cap height from the front view (top 102.75 mm above the desk)',
    cf=conf(h='drw', th=1.0))
add('mixer.eq_curve', 'fader_curve', 'switch', 'EQ CURVE switch (ISO / EQ)', 299.83, 350.3, w=12.68, d=7.22, h=4.5, shape='slide', style='slide_2pos',
    lever={'w': 5.56, 'd': 6.54, 'x': 301.38, 'position': 'EQ', 'c': 'drw', 'src': TOPD}, position=1, orientation='horizontal', positions=['ISO', 'EQ'], label='EQ CURVE',
    side_labels=['ISO', 'EQ'], manual_ref='Channel 12', function='EQ/ISO knobs work as isolator or equaliser', cf=conf(h='est', th=1.5))

# ------------------------------------------------------------------ master and booth (manual p.24-26, p.33)
add('master.level', 'master', 'knob', 'MASTER LEVEL knob', 299.85, 31.6, dia=14.24, skirt_dia=18.28, h=17.7, shape='round', style='knob_pointer', angle_deg=60,
    label='LEVEL', group_label='MASTER', side_labels=['-∞', '+5dB'], scale={'dots': 11, 'gap_mm': 1.2}, manual_ref='Master 13', function='master output level',
    note='pointer shown at 0 dB (about 60 degrees clockwise) as in the maker render', cf=conf(h='drw', th=1.0))
add('master.clip', 'master', 'led_meter', 'CLIP indicator', 299.85, 49.3, w=11.95, d=3.95, style='indicator_text', leds={'count': 1, 'pitch': 1, 'shape': 'rect', 'w': 11.0, 'd': 3.0,
    'colors': ['#fe0000'], 'lit': 0}, light='#fe0000', label=None, manual_ref='Master 14', function='lights on excessive MASTER 1 / 2 output',
    note='a black window with red CLIP lettering (render); drawn unlit', cf=conf(h='est', th=0.5))
for side, x in [('l', 289.35), ('r', 310.35)]:
    add(f'master.meter_{side}', 'master', 'led_meter', f'Master level indicator {side.upper()}', x, 109.08, w=3.4, d=99.2, orientation='vertical', style='meter_column',
        leds={'count': 15, 'pitch': 6.5, 'y0': 63.58, 'shape': 'rect', 'w': 1.5, 'd': 4.5, 'colors': ['#fe3114'] * 2 + ['#ffc214'] * 4 + ['#39de3e'] * 9, 'lit': 15,
              'labels': ['9', '6', '3', '0', '-3', '-6', '-9', '-12', '-15', '-18', '-21', '-24', '-27', '-30', '-33']},
        light='#39de3e', light_note='2 red, 4 yellow, 9 green (maker render, all lit)', manual_ref='Master 15', function='master level', cf=conf(h='est', th=0.5))
add('booth.eq_hi', 'booth', 'knob', 'BOOTH EQ HI knob', 299.85, 175.6, dia=9.53, skirt_dia=11.0, h=14.0, shape='round', style='knob_pointer', label='HI', side_labels=['-12', '+6'],
    group_label='BOOTH EQ', scale={'dots': 9, 'gap_mm': 1.0, 'centre_mark': True}, manual_ref='Booth 1', function='booth HI EQ, -12 to +6 dB', cf=conf(h='est', th=2.0))
add('booth.eq_low', 'booth', 'knob', 'BOOTH EQ LOW knob', 299.85, 195.6, dia=9.53, skirt_dia=11.0, h=14.0, shape='round', style='knob_pointer', label='LOW', side_labels=['-12', '+6'],
    scale={'dots': 9, 'gap_mm': 1.0, 'centre_mark': True}, manual_ref='Booth 1', function='booth LOW EQ, -12 to +6 dB', cf=conf(h='est', th=2.0))
knob16('booth.level', 'booth', 'BOOTH LEVEL knob', 299.85, 219.6, label='BOOTH LEVEL', sides=['-∞', '0'], ref='Booth 2', fn='booth output level', h=17.7, style='knob_pointer')
key('master.cue_a', 'master', 'MASTER CUE A button', 291.55, 244.8, w=17.68, d=8.68, text='CUE', light='#fb9a42', style='lit_full', hole=(18.4, 9.5), label='A',
    ref='Headphones 6', fn='cue the master to headphones A')
key('master.cue_b', 'master', 'MASTER CUE B button', 310.85, 244.8, w=11.68, d=8.68, text='CUE', light='#f58d2d', style='framed', hole=(12.5, 9.5), label='B',
    ref='Headphones 7', fn='cue the master to headphones B')
led('master.beat_fx_indicator', 'master', 'MASTER BEAT FX indicator', 291.55, 259.82, ref='Beat FX 1', fn='lit when CH SELECT is MST')

# ------------------------------------------------------------------ Headphones B (manual p.31)
key('phones_b.link_cue', 'headphones_b', 'HEADPHONES B LINK CUE button', 288.75, 281.1, w=11.68, d=8.68, hole=(12.5, 9.5), text='LINK\nCUE', light='#d58a03', ref='Headphones 1',
    fn='monitor the LINK MONITOR sound')
key('phones_b.mono_split', 'headphones_b', 'HEADPHONES B MONO SPLIT button', 310.95, 281.1, w=11.68, d=8.68, hole=(12.5, 9.5), text='MONO\nSPLIT', light='#d58a03',
    ref='Headphones 2', fn='cue left / master right when lit')
for nm, y, sides, fn in [('mix', 303.06, ['CUE', 'MASTER'], 'cue / master balance'), ('level', 327.29, ['-∞', '0'], 'headphones B volume')]:
    add(f'phones_b.{nm}', 'headphones_b', 'knob', f'HEADPHONES B {nm.upper()} knob', 299.83, y, dia=11.6, skirt_dia=14.85, h=17.7, shape='round', style='knob_pointer',
        label=nm.upper(), side_labels=sides, scale={'dots': 11, 'gap_mm': 1.0, 'centre_mark': nm == 'mix'}, manual_ref='Headphones 3' if nm == 'mix' else 'Headphones 4',
        function=fn, note='outer 14.85 mm (drw); cap about 11.6 mm (est)', cf=conf(h='drw', th=1.0))
for nm, y, pos, labs in [('ch_fader_curve', 370.3, 'middle', ['steep top', 'linear', 'steep bottom']), ('crossfader_curve', 390.3, 'middle', ['cut', 'medium', 'smooth'])]:
    add(f'mixer.{nm}', 'fader_curve', 'switch', ('CH FADER' if nm.startswith('ch') else 'CROSSFADER') + ' curve switch (3 positions)', 299.83, y, w=12.68, d=7.22, h=4.5,
        shape='slide', style='slide_3pos', lever={'w': 5.56, 'd': 6.54, 'position': pos, 'c': 'drw', 'src': TOPD}, position=0.5, orientation='horizontal', positions=labs,
        label='CH FADER' if nm.startswith('ch') else 'CROSSFADER', manual_ref='Fader curve 16' if nm.startswith('ch') else 'Fader curve 17',
        function='channel fader curve' if nm.startswith('ch') else 'crossfader curve', cf=conf(h='est', th=1.5))

# ------------------------------------------------------------------ MULTI I/O (manual p.44)
add('multi_io.send_ch', 'multi_io', 'rotary_switch', 'SEND CH selector', 336.21, 35.25, dia=13.0, h=16.2, shape='round', style='selector_pointer_bar', angle_deg=40,
    positions=['1', '2', '3', '4', 'MIC', 'CF.A', 'CF.B', 'MASTER'], position='CF.B', label='SEND CH', manual_ref='Multi I/O 2', function='channel sent to the Multi I/O effect',
    note='pointer shown toward CF.B as in the maker render', cf=conf(h='drw', th=1.0))
knob16('multi_io.send_level', 'multi_io', 'SEND LEVEL knob', 336.1, 64.84, label='SEND LEVEL', sides=['MIN', 'MAX'], ref='Multi I/O 3', fn='send level', h=16.2, style='knob_pointer')
add('multi_io.insert_source', 'multi_io', 'switch', 'INSERT SOURCE switch (RETURN / USB)', 362.6, 35.6, w=7.4, d=14.0, h=4.0, shape='slide', style='slide_2pos_vertical',
    lever={'w': 6.2, 'd': 9.6, 'y': 34.1, 'position': 'RETURN', 'c': 'drw', 'src': TOPD}, position=0, orientation='vertical', positions=['RETURN', 'USB'], label='INSERT SOURCE',
    manual_ref='Multi I/O 1', function='insert source: RETURN jacks or the mobile USB port', cf=conf(h='est', th=1.5))
add('multi_io.insert', 'multi_io', 'button', 'INSERT button', 362.6, 64.8, dia=11.0, hole_dia=13.4, h=3.0, shape='round', style='round_unlit_dot', light='#125dfd',
    led_dot={'dia': 4.5, 'color': '#125dfd'}, label='INSERT', manual_ref='Multi I/O 4', function='insert on / off (blinks when on)', cf=conf(h='est', th=1.0))
add('multi_io.usb_a', 'multi_io', 'socket', 'Mobile device USB port (USB Type-A, 5 V / 2.1 A)', 386.35, 35.6, w=18.8, d=22.0, style='usb_a_vertical', opening={'w': 5.1, 'hgt': 12.5},
    rotation_deg=90, frame={'w': 18.8, 'd': 22.0}, label='USB', manual_ref='Multi I/O 5', function='connect a mobile device for the insert / USB input',
    note='a vertical USB-A receptacle in a raised black bezel (render)', cf=conf(h='est'))
led('multi_io.usb_indicator', 'multi_io', 'USB connection indicator (Multi I/O)', 385.7, 64.8, w=4.01, d=1.8, col='#0f6cf0', ref='Multi I/O 6', fn='lit with a compatible mobile device')

# ------------------------------------------------------------------ Beat FX (manual p.47-49)
add('beat_fx.display', 'beat_fx', 'display', 'Beat FX colour screen', 362.6, 113.25, w=61.5, d=45.6, screen={'x': 362.6, 'y': 113.25, 'w': 54.2, 'd': 40.5},
    style='lcd', accent='#7a2cff', bezel_mm=3.6, label=None, manual_ref='Beat FX 2', function='effect, BPM, beat and X-PAD status (our own generic content in the model)',
    note='glass window 61.5 x 45.6 mm, active area 54.2 x 40.5 mm (drw; about 2.7 inch diagonal; the maker gives no size)', cf=conf(h='est', th=0.5))
add('beat_fx.x_pad', 'beat_fx', 'touch_strip', 'X-PAD (horizontal touch strip)', 362.6, 157.9, w=65.4, d=10.7, light='#2a5cff', leds={'count': 40},
    label='X-PAD', manual_ref='Beat FX 3', function='touch to run the effect, slide to change time / parameter',
    note='a textured strip in a bevelled frame (65.7 mm, slopes 2.0 and 3.0 mm deep); the render shows a row of blue dots', cf=conf(h='est', th=0.5))
for nm, x, icon in [('beat_left', 345.4, 'arrow_left'), ('beat_right', 379.8, 'arrow_right')]:
    key(f'beat_fx.{nm}', 'beat_fx', f'BEAT {"◄" if "left" in nm else "►"} button', x, 179.26, w=15.6, d=8.2, text=None, cap_icon=icon, light='#eeeeee', style='framed_icon',
        hole=(16.2, 9.2), ref='Beat FX 4', fn='beats for the effect (or parameter)', cap_color='#1b1b1d')
add('beat_fx.auto_tap', 'beat_fx', 'button', 'AUTO/TAP button', 343.2, 199.2, dia=5.15, hole_dia=6.59, h=2.5, shape='round', style='round_unlit', label='AUTO/TAP',
    ring={'dia': 8.4, 'color': '#3a3a3c'}, manual_ref='Beat FX 7', function='BPM mode: automatic or tapped', cf=conf(h='est', th=1.0))
add('beat_fx.tap', 'beat_fx', 'button', 'TAP button', 362.6, 196.6, dia=10.6, hole_dia=12.35, h=3.0, shape='round', style='round_framed', light='#08ad08', cap_text='TAP',
    ring={'dia': 18.5, 'outer_ring_dia': 18.5, 'color': '#08ad08', 'note': 'lit green ring inside a raised bezel of 18.5 mm (render)'}, manual_ref='Beat FX 5',
    function='tap the BPM', cf=conf(h='est', th=1.0))
add('beat_fx.quantize', 'beat_fx', 'button', 'QUANTIZE / UTILITY (WAKE UP) button', 382.0, 199.2, dia=4.94, hole_dia=6.43, h=2.5, shape='round', style='round_unlit_dot',
    light='#ec5a5d', led_dot={'dia': 2.4, 'color': '#ec5a5d'}, ring={'dia': 8.4, 'color': '#3a3a3c'}, label='QUANTIZE', sublabel=None, manual_ref='Beat FX 6',
    function='quantize on / off; hold for UTILITY; wakes the unit', cf=conf(h='est', th=1.0))
for k, (t, x) in enumerate([('LOW', 343.1), ('MID', 362.6), ('HI', 382.1)]):
    key(f'beat_fx.freq_{t.lower()}', 'beat_fx', f'FX FREQUENCY {t} button', x, 221.55, w=14.03, d=9.32, hole=(14.7, 9.9), text=t, ref='Beat FX 8',
        fn='band the Beat FX acts on (lit when on)', label='FX FREQUENCY' if k == 1 else None)
add('beat_fx.selector', 'beat_fx', 'rotary_switch', 'BEAT FX selector (14 effects)', 362.55, 246.5, dia=16.0, h=17.0, shape='round', style='selector_pointer_bar', angle_deg=150,
    positions=['DELAY', 'ECHO', 'PING PONG', 'SPIRAL', 'HELIX', 'REVERB', 'FLANGER', 'PHASER', 'FILTER', 'TRIPLET FILTER', 'TRANS', 'ROLL', 'TRIPLET ROLL', 'MOBIUS'], position='MOBIUS',
    manual_ref='Beat FX 9', function='choose the Beat FX', note='outline 18.4 x 19.8 mm in the drawing (pointer bar included); cap about 16 mm (est). Pointer at MOBIUS as in the maker render',
    cf=conf(pos='drw', size='est', h='est', tp=0.6, ts=1.0, th=2.0))
for k, (t, x, y) in enumerate([('1', 338.6, 276.66), ('2', 354.59, 276.66), ('3', 370.6, 276.66), ('4', 386.6, 276.66),
                               ('MIC', 338.6, 295.15), ('CF.A', 354.59, 295.15), ('CF.B', 370.6, 295.15), ('MST', 386.6, 295.15)]):
    key(f'beat_fx.ch_select_{t.lower().replace(".", "")}', 'beat_fx', f'CH SELECT {t} button', x, y, w=10.68, d=6.68, hole=(11.4, 7.4), text=t, ref='Beat FX 10',
        fn='channel the Beat FX is applied to (lit when selected)', label=None)
add('beat_fx.time', 'beat_fx', 'encoder', 'TIME knob (endless, no pointer)', 362.55, 324.1, dia=13.5, ring_dia=16.0, h=19.7, shape='round', style='encoder_ribbed', label='TIME',
    manual_ref='Beat FX 11', function='effect time', note='drawn with no pointer and no scale: an endless encoder (est from the drawing and render)', cf=conf(h='drw', th=1.0))
knob16('beat_fx.level_depth', 'beat_fx', 'LEVEL/DEPTH knob', 362.55, 358.6, label='LEVEL/DEPTH', sides=['MIN', 'MAX'], ref='Beat FX 12', fn='effect level / depth', style='knob_pointer')
add('beat_fx.on_off', 'beat_fx', 'button', 'Beat FX ON/OFF button', 362.55, 394.0, dia=19.8, hole_dia=21.0, h=4.0, shape='round', style='transport_cap_lit', light='#7ea6ff',
    ring={'dia': 25.06, 'color': '#2a2a2c', 'note': 'raised black bezel ring 25.06 mm (drw)'}, label='ON/OFF', manual_ref='Beat FX 13', function='Beat FX on / off (blinks when on)',
    light_note='whole cap glows pale blue in the maker render (#87b0ff centre)', cf=conf(h='est', th=1.0))

for c in C:
    if c['type'] in ('knob', 'encoder', 'rotary_switch') and 'h' in c and c['conf'].get('h') == 'drw':
        c.setdefault('h_note', 'cap top height from the manual front / rear drawings (p.10): 16 mm knobs 107.4 mm above the desk, master column 105.2, send 103.7')

# ------------------------------------------------------------------ printed layer of the top (our own redraw; legends are our own text)
LG, DIM, GREY = '#e6e7ea', '#a9abaf', '#8e9196'
PR = []
TEXT_K = 1.3   # text sizes below were first set 1.3x too small; glyph heights on the drawing: titles 3.4-3.6 mm, labels 2.5, figures 1.95-2.1
def pt(id, text, x, y, w=30, h=3.4, size=None, col=LG, src=TOPD, c='drw', **kw):
    if size: size = round(size * TEXT_K, 2); h = max(h, size * 1.3)
    p = {'id': id, 'kind': 'printed_text', 'rect': [round(x - w / 2, 2), round(y - h / 2, 2), round(x + w / 2, 2), round(y + h / 2, 2)], 'text': text, 'color': col, 'c': c, 'src': src}
    if size: p['text_size'] = size
    p.update(kw); PR.append(p)
def pl(id, rect, col=GREY, src=TOPD, c='drw', **kw):
    p = {'id': id, 'kind': 'printed_line', 'rect': [round(v, 2) for v in rect], 'color': col, 'c': c, 'src': src}; p.update(kw); PR.append(p)
# Legend positions were read off the drawing rendered at 4 px per mm (verification/overlay-top-drawing.jpg), about 0.3-0.5 mm.
# Section titles and group titles
for id, t, x, y, s in [('usb.title', 'USB', 49.8, 13.6, 2.8), ('usb.a_title', 'A', 28.4, 19.2, 2.2), ('usb.b_title', 'B', 74.3, 19.2, 2.2), ('mic.title', 'MIC', 26.9, 57.25, 3.0),
                       ('mic.fx_title', 'MIC FX', 26.9, 188.0, 2.2), ('mic.reverb_title', 'MIC REVERB', 26.9, 291.75, 2.1), ('mic.talkover_title', 'TALKOVER', 26.9, 165.0, 1.9),
                       ('mic.beat_fx_title', 'BEAT FX', 26.9, 351.25, 1.6), ('mic.on_title', 'MIC', 26.9, 368.25, 2.4), ('mic.push_to_talk', '— PUSH TO TALK', 26.9, 373.25, 1.4),
                       ('mic.phantom_title', '— MIC 1 PHANTOM —', 74.7, 58.0, 1.9), ('mic.phantom_onoff', '— ON/OFF', 74.7, 63.5, 1.6),
                       ('bluetooth.title', '— BLUETOOTH —', 74.7, 84.25, 2.2), ('bluetooth.pairing_label', '— PAIRING', 74.7, 88.25, 1.6),
                       ('midi.title', '——  MIDI  ——', 74.7, 108.5, 2.4), ('midi.on_off_label', 'ON/OFF', 74.7, 114.75, 1.7), ('midi.start_stop_label', 'START/STOP', 74.7, 135.25, 1.7),
                       ('scfx.title', 'SOUND COLOR FX', 74.7, 157.75, 2.6), ('scfx.on_off', 'OFF • • ON', 74.9, 171.5, 1.6),
                       ('phones_a.title', 'HEADPHONES A', 74.7, 291.5, 2.6), ('phones_a.jack_title', 'PHONES A', 74.7, 373.0, 1.9),
                       ('master.title', 'MASTER', 299.85, 13.5, 2.6), ('multi_io.title', 'MULTI I/O', 362.6, 14.25, 2.8), ('beat_fx.title', 'BEAT FX', 362.6, 80.0, 2.8),
                       ('multi_io.send_ch_title', 'SEND CH', 336.2, 21.25, 2.0), ('multi_io.insert_source_title', 'INSERT SOURCE', 362.6, 21.25, 1.7),
                       ('multi_io.usb_title', '▯ USB', 386.3, 21.25, 2.0), ('multi_io.return', 'RETURN', 362.6, 25.5, 1.5), ('multi_io.usb_src', '▯ USB', 362.6, 45.25, 1.5),
                       ('multi_io.5v', '5V ⎓ 2.1A', 392.5, 50.75, 1.3),
                       ('booth.eq_title', 'BOOTH EQ', 299.85, 164.5, 1.9), ('booth.level_title', 'BOOTH LEVEL', 299.85, 207.0, 1.9),
                       ('phones_b.title', 'HEADPHONES B', 299.85, 271.75, 2.4), ('mixer.eq_curve_title', 'EQ CURVE', 299.85, 342.0, 1.9),
                       ('mixer.ch_fader_title', 'CH FADER', 299.85, 356.75, 1.8), ('mixer.crossfader_curve_title', 'CROSSFADER', 299.85, 377.75, 1.8),
                       ('mixer.xf_assign_title', 'CROSSFADER ASSIGN', 188.9, 377.5, 1.9), ('mixer.a_mark', '‹A', 148.0, 400.75, 2.6), ('mixer.b_mark', 'B›', 227.2, 400.75, 2.6),
                       ('beat_fx.x_pad_title', 'X-PAD', 362.6, 145.75, 1.8), ('beat_fx.beat', 'BEAT', 362.6, 179.2, 1.9),
                       ('beat_fx.auto_tap_label', 'AUTO', 343.2, 189.5, 1.5), ('beat_fx.auto_tap_label2', '/TAP', 343.2, 193.0, 1.5),
                       ('beat_fx.quantize_label', 'QUANTIZE', 381.6, 189.5, 1.5), ('beat_fx.utility', '— UTILITY', 381.6, 193.0, 1.5),
                       ('beat_fx.fx_frequency_title', 'FX FREQUENCY', 362.6, 213.75, 1.9), ('beat_fx.ch_select_title', 'CH SELECT', 362.6, 285.75, 2.0),
                       ('beat_fx.time_label', 'TIME', 362.55, 311.75, 1.9), ('beat_fx.level_depth_label', 'LEVEL/DEPTH', 362.55, 345.25, 1.9),
                       ('beat_fx.on_off_label', 'ON/OFF', 362.55, 378.75, 2.0), ('beat_fx.footer', 'PROFESSIONAL MIXER', 349.0, 413.8, 1.5)]:
    pt(id, t, x, y, w=max(6, len(t) * s * 0.75 + 2), h=s * 1.4, size=s)
# MIC column: side numbers and the LEVEL / EQ brackets
for id, t, x, y, s in [('mic.level_1_num', '1', 13.75, 71.8, 2.0), ('mic.level_2_num', '2', 13.75, 95.97, 2.0), ('mic.level_bracket_text', 'LEVEL', 41.3, 84.25, 1.8),
                       ('mic.eq_hi_text', 'HI', 11.25, 123.4, 1.9), ('mic.eq_low_text', 'LOW', 12.0, 147.8, 1.9), ('mic.eq_bracket_text', 'EQ', 41.3, 136.25, 1.8)]:
    pt(id, t, x, y, w=max(4, len(t) * s * 0.8 + 1), h=s * 1.4, size=s)
for id, r in [('mic.level_tick_1', [37.8, 71.65, 41.45, 71.95]), ('mic.level_tick_2', [37.8, 95.82, 41.45, 96.12]), ('mic.level_bar_a', [41.15, 71.65, 41.45, 81.6]),
              ('mic.level_bar_b', [41.15, 86.9, 41.45, 96.12]), ('mic.eq_tick_1', [37.8, 123.46, 41.45, 123.76]), ('mic.eq_tick_2', [37.8, 147.64, 41.45, 147.94]),
              ('mic.eq_bar_a', [41.15, 123.46, 41.45, 133.6]), ('mic.eq_bar_b', [41.15, 138.9, 41.45, 147.94]), ('mic.fx_link_line', [26.75, 202.8, 27.05, 249.0])]:
    PR.append({'id': id, 'kind': 'printed_line', 'rect': r, 'color': LG, 'c': 'drw', 'src': TOPD})
for n, x in enumerate(CHX, 1):
    mx = x - 19.8
    pt(f'ch{n}.number', str(n), x - 11.9, 55.75, w=8, h=8, size=7.0)
    pt(f'ch{n}.trim_label', 'TRIM', x, 55.75, w=9, h=2.8, size=1.9)
    pt(f'ch{n}.input_labels_top', 'DIGITAL  LINE  PHONO', x, 27.75, w=34, h=2.4, size=1.5)
    pt(f'ch{n}.input_labels_left', ['▯ B', '▯ A', 'BT'], x - 13.9, 37.9, w=6, h=13.0, size=1.45, align='right')
    pt(f'ch{n}.input_labels_right', ['RETURN', '▯ USB'], x + 14.2, 35.75, w=10, h=11.0, size=1.45)
    pt(f'ch{n}.eq_iso', ['EQ/', 'ISO'], x - 9.4, 83.6, w=6, h=5.4, size=1.7)
    PR.append({'id': f'ch{n}.lock_box', 'kind': 'printed_box', 'rect': [round(x - 3.8, 2), 193.95, round(x + 3.8, 2), 196.25], 'color': LG, 'text': 'LOCK', 'text_color': '#141416',
               'text_size': 1.2, 'c': 'drw', 'src': TOPD})
    for side, a0, a1 in [('right', -84, 58), ('left', 122, 264)]:
        PR.append({'id': f'ch{n}.color_arc_{side}', 'kind': 'printed_arc', 'centre': [x, 208.55], 'r': 12.1, 'from_deg': a0, 'to_deg': a1, 'line_mm': 1.2, 'color': LG, 'c': 'drw', 'src': TOPD,
                   'note': 'thick LOW / HI arcs around the COLOR knob (outer radius 12.66 mm on the drawing)'})
    pt(f'ch{n}.cue_a_label', 'A', x - 14.35, 236.75, w=3, h=2.6, size=1.8)
    pt(f'ch{n}.cue_b_label', 'B', x + 7.65, 236.75, w=3, h=2.6, size=1.8)
    pt(f'ch{n}.beat_fx_label', 'BEAT FX', x + 2.2, 259.82, w=12, h=2.2, size=1.5, align='left')
    pt(f'ch{n}.meter_scale', ['12', '9', '6', '3', '0', '-3', '-6', '-9', '-12', '-15', '-18', '-21', '-24', '-27', '-30'], mx + 2.35 + 2.0, 109.08, w=4.0, h=97.5, size=1.45, col=DIM, align='left')
    pt(f'ch{n}.meter_db', 'dB', mx + 4.9, 160.0, w=4, h=2.2, size=1.4, col=DIM)
    # channel fader scale: 11 lines 26 mm long through the slot (0.5 mm at 10 and 0, 0.3 mm between)
    PR.append({'id': f'ch{n}.fader_lines', 'kind': 'printed_lines', 'rect': [round(x - 14.0, 2), 289.8, round(x + 14.0, 2), 333.8], 'y_list': [round(289.8 + 4.4 * i, 2) for i in range(11)],
               'line_mm': 0.32, 'color': DIM, 'c': 'drw', 'src': TOPD})
    pt(f'ch{n}.xf_assign_labels', 'A  THRU  B', x, 354.25, w=14, h=2.4, size=1.5)
    for k2, dx in enumerate([-2.6, 0.0, 2.6]):
        PR.append({'id': f'ch{n}.xf_assign_dot_{k2}', 'kind': 'printed_fill', 'rect': [round(x + dx - 0.35, 2), 357.25, round(x + dx + 0.35, 2), 357.95], 'r': 0.35, 'color': LG, 'c': 'drw', 'src': TOPD})
for k2, sx in enumerate([144.4, 187.4, 230.4]):
    pt(f'mixer.fader_scale_{k2 + 1}', ['10', '9', '8', '7', '6', '5', '4', '3', '2', '1', '0'], sx, 311.8, w=4, h=48.4, size=1.5, col=DIM,
       note='the 10..0 fader figures stand on the channel dividers (between faders), as on the drawing')
PR.append({'id': 'mixer.crossfader_lines_rear', 'kind': 'printed_lines', 'rect': [165.6, 388.98, 210.6, 400.08], 'x': [round(165.6 + 4.5 * i, 2) for i in range(11)], 'line_mm': 0.36, 'color': DIM, 'c': 'drw', 'src': TOPD})
PR.append({'id': 'mixer.crossfader_lines_front', 'kind': 'printed_lines', 'rect': [165.6, 402.08, 210.6, 413.18], 'x': [round(165.6 + 4.5 * i, 2) for i in range(11)], 'line_mm': 0.36, 'color': DIM, 'c': 'drw', 'src': TOPD})
for id, r in [('mixer.xf_assign_line_l', [115.75, 377.35, 166.0, 377.65]), ('mixer.xf_assign_line_r', [211.8, 377.35, 260.9, 377.65]),
              ('mixer.xf_assign_end_l', [115.6, 374.6, 115.9, 377.65]), ('mixer.xf_assign_end_r', [260.75, 374.6, 261.05, 377.65])]:
    PR.append({'id': id, 'kind': 'printed_line', 'rect': r, 'color': LG, 'c': 'drw', 'src': TOPD})
# knob min / max figures: right edge of the left figure, left edge of the right figure, and their height, measured per knob family
MINMAX = {'mic.level_1': (-5.9, 5.85, 8.2), 'mic.level_2': (-5.9, 5.85, 8.2), 'mic.eq_hi': (-5.9, 5.1, 5.6), 'mic.eq_low': (-5.9, 5.1, 5.6), 'mic.fx_parameter': (-6.6, 7.2, 10.3),
          'mic.reverb_parameter': (-6.3, 7.4, 10.0), 'scfx.parameter': (-5.7, 6.8, 10.3), 'phones_a.mix': (-6.2, 5.8, 11.0), 'phones_a.level': (-6.7, 6.3, 10.7),
          'master.level': (-2.85, 4.65, 11.4), 'booth.eq_hi': (-2.35, 3.9, 6.9), 'booth.eq_low': (-2.35, 3.9, 6.9), 'booth.level': (-6.6, 6.0, 9.15),
          'phones_b.mix': (-5.8, 5.9, 7.2), 'phones_b.level': (-5.8, 6.0, 7.2), 'multi_io.send_level': (-5.6, 5.15, 9.66), 'beat_fx.level_depth': (-7.05, 5.45, 10.9)}
for n in range(1, 5):
    MINMAX[f'ch{n}.trim'] = (-6.1, 5.4, 8.9); MINMAX[f'ch{n}.color'] = (-7.35, 8.15, 12.0)
    for b in ('hi', 'mid', 'low'): MINMAX[f'ch{n}.eq_{b}'] = (-3.1, 6.1, 10.65)
# label heights (centre of the text above the control), read off the drawing
LABEL_Y = {'mic.fx_parameter': 254.5, 'mic.reverb_parameter': 313.25, 'scfx.parameter': 254.5, 'phones_a.mix': 313.75, 'phones_a.level': 342.0, 'master.level': 18.25,
           'phones_b.mix': 292.5, 'phones_b.level': 316.25, 'multi_io.send_level': 52.0, 'multi_io.insert': 54.75, 'beat_fx.x_pad': None}
for n in range(1, 5):
    LABEL_Y[f'ch{n}.color'] = 190.75
    for b, y in (('hi', 85.25), ('mid', 117.75), ('low', 150.25)): LABEL_Y[f'ch{n}.eq_{b}'] = y
MOVE_TO_PRINT = {'mic.level_1', 'mic.level_2', 'mic.eq_hi', 'mic.eq_low', 'mic.talkover', 'mic.fx_echo', 'mic.reverb', 'mic.beat_fx_indicator', 'mic.on', 'mic.phantom', 'bluetooth.pairing',
                 'midi.on_off', 'midi.start_stop', 'phones_a.jack_mini', 'booth.eq_hi', 'booth.eq_low', 'booth.level', 'multi_io.send_ch', 'multi_io.insert_source', 'multi_io.usb_a',
                 'beat_fx.auto_tap', 'beat_fx.quantize', 'beat_fx.freq_mid', 'beat_fx.time', 'beat_fx.level_depth', 'beat_fx.on_off', 'mixer.ch_fader_curve', 'mixer.crossfader_curve',
                 'mixer.eq_curve'} | {f'ch{n}.{k}' for n in range(1, 5) for k in ('trim', 'cue_a', 'cue_b', 'xf_assign')} | {'master.cue_a', 'master.cue_b'}
def half_d(c):
    return (c.get('skirt_dia') or c.get('ring_outer_dia') or c['dia']) / 2 if c.get('dia') else c.get('d', 0) / 2
for c in C:
    if c['type'] in ('knob', 'rotary_switch') and c.get('side_labels'):
        c['scale_labels'] = c.pop('side_labels')
        if c['id'] in MINMAX:
            dl, dr, dy = MINMAX[c['id']]; L2 = c['scale_labels']; sz = 1.5 if c['id'].startswith(('booth.eq', 'master.level')) else 1.6
            pt(c['id'] + '_min', L2[0], c['x'] + dl - 3, c['y'] + dy, w=6, h=2.4, size=sz, align='right')
            pt(c['id'] + '_max', L2[1], c['x'] + dr + 3, c['y'] + dy, w=6, h=2.4, size=sz, align='left')
    if c['id'] in MOVE_TO_PRINT and c.get('label'):
        c['legend'] = c.pop('label')        # printed explicitly above (engine label placement differs from the drawing)
    c.pop('group_label', None)
    if c.get('label') and c['id'] in LABEL_Y and LABEL_Y[c['id']] is not None:
        c['label_gap_mm'] = round(c['y'] - half_d(c) - LABEL_Y[c['id']], 2)
    elif c.get('label') and c['type'] == 'touch_strip':
        c['legend'] = c.pop('label')
for c in C:
    if c.get('label'): c['legend_mm'] = 2.5   # label glyph height on the drawing (TRIM, HI, MIX ...): 2.45-2.5 mm
    if c.get('label') and 'label_gap_mm' not in c: print('label left to engine default:', c['id'], c['label'])
for id, t, x, y in [('booth.eq_hi_side', 'HI', 290.6, 175.75), ('booth.eq_low_side', 'LOW', 290.6, 194.5)]:
    pt(id, t, x - 3, y, w=6, h=2.4, size=1.6, align='right')
for id, t, x, y in [('multi_io.send_ch_1', '1', 326.6, 41.5), ('multi_io.send_ch_2', '2', 326.6, 37.25), ('multi_io.send_ch_3', '3', 326.6, 32.5), ('multi_io.send_ch_4', '4', 326.6, 28.0),
                    ('multi_io.send_ch_mic', 'MIC', 332.5, 26.0), ('multi_io.send_ch_cfa', 'CF.A', 340.6, 26.0), ('multi_io.send_ch_cfb', 'CF.B', 346.3, 29.4),
                    ('multi_io.send_ch_master', 'MASTER', 350.6, 33.0)]:
    pt(id, t, x, y, w=len(t) * 1.2 + 1, h=2.0, size=1.25)
for id, t, x, y in [('master.level_0db', '0dB', 312.6, 25.5), ('beat_fx.fx_freq_low', None, 0, 0)]:
    if t: pt(id, t, x, y, w=5, h=2.0, size=1.3)
for i, (t, x, y) in enumerate([('DELAY', 352.5, 257.5), ('ECHO', 348.5, 253.5), ('PING PONG', 341.5, 249.5), ('SPIRAL', 345.5, 245.0), ('HELIX', 348.0, 240.75), ('REVERB', 350.0, 237.0),
                               ('FLANGER', 354.25, 233.75), ('PHASER', 369.5, 233.75), ('FILTER', 374.5, 237.0), ('TRIPLET FILTER', 381.25, 241.0), ('TRANS', 378.0, 245.0),
                               ('ROLL', 377.5, 249.5), ('TRIPLET ROLL', 380.5, 253.5), ('MOBIUS', 375.5, 257.5)]):
    pt(f'beat_fx.selector_label_{i}', t, x, y, w=len(t) * 1.5 + 1, h=2.6, size=1.5, c='drw', note='read off the drawing at 5 px/mm (about 0.5 mm)')
PR.append({'id': 'mic.fx_param_arc_r', 'kind': 'printed_arc', 'centre': [26.83, 267.7], 'r': 10.3, 'from_deg': -80, 'to_deg': 62, 'line_mm': 1.1, 'color': LG, 'c': 'drw', 'src': TOPD})
PR.append({'id': 'mic.fx_param_arc_l', 'kind': 'printed_arc', 'centre': [26.83, 267.7], 'r': 10.3, 'from_deg': 118, 'to_deg': 260, 'line_mm': 1.1, 'color': LG, 'c': 'drw', 'src': TOPD})
PR.append({'id': 'mic.reverb_arc', 'kind': 'printed_arc', 'centre': [26.83, 326.49], 'r': 10.0, 'from_deg': 195, 'to_deg': 420, 'line_mm': 1.0, 'color': LG, 'c': 'drw', 'src': TOPD,
           'note': 'one arc from MIN over the top to MAX, growing thicker (drawn even here)'})
pt('master.meter_heads', 'L      dB      R', 299.85, 56.25, w=26, h=2.4, size=1.5)
pt('master.meter_scale', ['9', '6', '3', '0', '-3', '-6', '-9', '-12', '-15', '-18', '-21', '-24', '-27', '-30', '-33'], 299.85, 109.08, w=6, h=97.5, size=1.45, col=DIM)
PR.append({'id': 'master.clip_box', 'kind': 'printed_box', 'rect': [293.87, 47.32, 305.82, 51.27], 'color': '#0b0b0c', 'text': 'CLIP', 'text_color': '#d0262a', 'text_size': 1.85, 'c': 'drw', 'src': TOPD})
PR.append({'id': 'scfx.center_lock_box', 'kind': 'printed_frame', 'rect': [56.9, 163.45, 94.1, 168.75], 'color': LG, 'r': 0.3, 'line_mm': 0.3, 'c': 'drw', 'src': TOPD})
pt('scfx.center_lock_text', 'CENTER LOCK', 71.0, 166.1, w=28, h=4.2, size=2.0)
PR.append({'id': 'beat_fx.wake_up_box', 'kind': 'printed_box', 'rect': [376.26, 205.0, 388.06, 208.0], 'color': '#9a9ca1', 'text': 'WAKE UP', 'text_color': '#111113', 'text_size': 1.8, 'c': 'drw', 'src': TOPD})
# section separators and frames (dark-grey in the drawing; light-grey lines in the render)
pl('top.sep_mic', [49.28, 53.8, 50.28, 395.4]); pl('top.sep_ch_left', [98.9, 17.9, 99.9, 152.6]); pl('top.sep_ch_left2', [98.9, 186.65, 99.9, 226.1])
pl('top.sep_ch_left3', [98.9, 286.5, 99.9, 395.3]); pl('top.sep_master', [276.35, 17.8, 277.35, 395.3]); pl('top.sep_beat_fx', [320.4, 17.8, 321.4, 395.4])
for x in [144.4, 187.4, 230.4]:
    for a, b in [(26.8, 183.2), (189.2, 223.2), (229.7, 267.7), (338.3, 373.3)]:
        pl(f'top.sep_ch_{x:.0f}_{a:.0f}', [x - 0.3, a, x + 0.3, b])
for id, r in [('top.frame_ch_top', [99.4, 184.3, 276.85, 184.8]), ('top.frame_cue_top', [99.4, 226.6, 320.9, 227.1]), ('top.frame_fader_top', [104.1, 269.5, 272.1, 270.0]),
              ('top.frame_scfx_top', [50.3, 153.7, 98.9, 154.2]), ('top.frame_hp_a_top', [50.3, 285.4, 98.9, 285.9]), ('top.frame_eq_curve_line', [282.5, 338.5, 317.2, 338.9]),
              ('top.frame_beat_fx_bottom', [321.4, 210.2, 407.4, 210.6])]:
    pl(id, r, c='drw', note='plate edges and frame lines; positions read off the drawing (about 0.5 mm)')
PR.append({'id': 'beat_fx.glass_panel', 'kind': 'printed_fill', 'rect': [327.4, 83.75, 397.8, 210.45], 'color': '#050506', 'r': 2.0, 'c': 'drw', 'src': TOPD,
           'note': 'black gloss panel around the screen, X-PAD and BEAT/TAP keys (70.4 x 126.7 mm rounded rectangle); the 70.0 x 59.5 screen frame sits inside'})
PR.append({'id': 'beat_fx.screen_frame', 'kind': 'printed_frame', 'rect': [327.6, 83.9, 397.6, 143.4], 'color': '#3b3c40', 'r': 1.5, 'line_mm': 0.35, 'c': 'drw', 'src': TOPD})
PR.append({'id': 'beat_fx.glass_frame', 'kind': 'printed_frame', 'rect': [327.4, 83.75, 397.8, 210.45], 'color': '#55575c', 'r': 2.0, 'line_mm': 0.35, 'c': 'drw', 'src': TOPD})
PR.append({'id': 'usb.frame', 'kind': 'printed_fill', 'rect': [9.0, 24.75, 90.6, 49.85], 'color': '#0b0b0c', 'r': 1.6, 'c': 'drw', 'src': TOPD,
           'note': 'recessed black USB deck holding two port bays with sliding covers (covers drawn in model/extra.js)'})
SCREWS = [[7.8, 9.0], [124.0, 9.1], [283.5, 9.9], [398.8, 10.2], [398.3, 74.7], [9.5, 164.6], [188.0, 175.3], [188.3, 260.0], [398.8, 260.0], [9.8, 276.5], [109.5, 276.7],
          [267.5, 276.2], [188.1, 363.8], [9.5, 408.4], [48.5, 408.7], [97.6, 408.4], [109.1, 408.4], [268.0, 408.7], [279.4, 408.7], [398.3, 408.3]]
PR.append({'id': 'top.screws', 'kind': 'screw_heads', 'centres': SCREWS, 'dia_mm': 6.2, 'color': '#0d0d0e', 'c': 'photo', 'src': ZT, 'tol_mm': 1.0,
           'note': 'black cross-head screws visible on the maker top render (HoughCircles at 5.41 px/mm on the DJ City AU copy: 19 of 20 within 1.4 mm, the rear-left one checked by eye; the zZounds copy first used was removed 2026-12-18); the manual drawing omits them. Drawn by model/extra.js'})
PR.append({'id': 'mixer.fader_plate', 'kind': 'removable_plate_outline', 'rect': [104.1, 269.7, 272.1, 418.4], 'screw_centres': [[109.5, 276.7], [267.5, 276.2], [109.1, 408.4], [268.0, 408.7]],
           'c': 'drw', 'src': TOPD, 'note': 'fader panel held by 4 corner screws; printed as a frame line only'})
for id, r in [('brand.top_logo', [137.0, 5.0, 240.0, 19.0]), ('brand.model_name', [370.0, 410.0, 402.0, 417.0]), ('brand.crossfader_mark', [166.5, 382.0, 209.5, 385.6])]:
    PR.append({'id': id, 'kind': 'brand_mark', 'rect': r, 'c': 'drw', 'src': TOPD, 'note': 'maker logo / model name / crossfader trademark: never drawn'})

top_panel = {'size_mm': [W, D], 'controls': C, 'panels_and_prints': PR,
             'wells': [{'id': 'usb.bay_a', 'rect': [10.13, 24.9, 43.63, 49.7], 'r': 1.5}, {'id': 'usb.bay_b', 'rect': [55.97, 24.9, 89.47, 49.7], 'r': 1.5}],
             'print_source': 'Legends, scales and frames are our own text and lines placed from the maker drawing; brand marks are left blank.'}

# ------------------------------------------------------------------ faces (manual p.10; rear also on the quick start p.1)
def rear(id, name, xr, z, **kw):
    c = {'id': 'rear.' + id, 'name': name, 'type': kw.pop('type', 'socket'), 'x': round(W - xr, 2), 'x_rear_view': round(xr, 2), 'z': round(z, 2)}
    if str(c.get('style', '')).startswith('rca'): c.setdefault('protrude', 3.2)
    c.update(kw); c['surface'] = 'rear'; c.setdefault('conf', {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.5, 'size': 0.5}}); c['src'] = P10; return c
RC = [rear('power', 'Power button', 30.47, 47.65, type='button', w=16.18, d=12.19, hgt=12.19, protrude=2.0, style='rubber', well={'w': 17.66, 'hgt': 22.3}, manual_ref='rear 1', function='power on / off'),
      rear('ac_in', 'AC IN (IEC C14 inlet)', 30.29, 19.5, w=23.7, hgt=15.8, flange_w=36.0, style='iec', manual_ref='rear 8', function='AC 110-240 V, 50/60 Hz'),
      rear('return_r', 'RETURN R (1/4 in TS)', 70.43, 52.47, dia=17.0, style='jack_6_35_hex', manual_ref='rear 2'),
      rear('return_l', 'RETURN L (MONO) (1/4 in TS)', 89.4, 52.47, dia=17.0, style='jack_6_35_hex', manual_ref='rear 2'),
      rear('send_r', 'SEND R (1/4 in TS)', 70.43, 19.57, dia=17.0, style='jack_6_35_hex', manual_ref='rear 9'),
      rear('send_l', 'SEND L (MONO) (1/4 in TS)', 89.4, 19.57, dia=17.0, style='jack_6_35_hex', manual_ref='rear 9'),
      rear('rec_out_l', 'REC OUT L (RCA)', 111.06, 33.65, dia=11.3, style='rca_white', manual_ref='rear 10'),
      rear('rec_out_r', 'REC OUT R (RCA)', 111.06, 19.67, dia=11.3, style='rca_red', manual_ref='rear 10'),
      rear('master2_l', 'MASTER 2 L (RCA)', 125.05, 33.65, dia=11.3, style='rca_white', manual_ref='rear 11'),
      rear('master2_r', 'MASTER 2 R (RCA)', 125.05, 19.67, dia=11.3, style='rca_red', manual_ref='rear 11'),
      rear('signal_gnd_1', 'SIGNAL GND terminal (left of CH4)', 129.55, 76.5, dia=12.0, protrude=13.5, style='ground', manual_ref='rear 3'),
      rear('master1_r', 'MASTER 1 R (XLR male, balanced)', 151.6, 25.6, dia=22.0, style='xlr_male', manual_ref='rear 12'),
      rear('master1_l', 'MASTER 1 L (XLR male, balanced)', 177.6, 25.6, dia=22.0, style='xlr_male', manual_ref='rear 12'),
      rear('booth_r', 'BOOTH R (1/4 in TRS, balanced)', 204.99, 19.57, dia=17.0, style='jack_6_35_hex', manual_ref='rear 13'),
      rear('booth_l', 'BOOTH L (MONO) (1/4 in TRS, balanced)', 223.96, 19.57, dia=17.0, style='jack_6_35_hex', manual_ref='rear 13'),
      rear('digital_master_out', 'DIGITAL MASTER OUT (RCA coaxial)', 248.06, 19.65, dia=11.3, style='rca_black', manual_ref='rear 14')]
for k, ch in enumerate([4, 3, 2, 1]):
    u = [149.55, 189.54, 229.54, 269.54][k]
    for kind, du, ref in [('phono', 0.0, 'rear 4'), ('line', 14.0, 'rear 5')]:
        RC.append(rear(f'ch{ch}_{kind}_l', f'CH{ch} {kind.upper()} L (RCA)', u + du, 66.55, dia=11.3, style='rca_white', manual_ref=ref))
        RC.append(rear(f'ch{ch}_{kind}_r', f'CH{ch} {kind.upper()} R (RCA)', u + du, 52.57, dia=11.3, style='rca_red', manual_ref=ref))
    RC.append(rear(f'ch{5 - k - 1 + 1}_digital_in' if False else f'digital_ch_in_{ch}', f'DIGITAL CH IN {ch} (RCA coaxial)', [270.06, 284.06, 299.66, 313.66][k], 19.65, dia=11.3, style='rca_black',
                   manual_ref='rear 15'))
RC += [rear('signal_gnd_2', 'SIGNAL GND terminal (right of CH1)', 299.75, 76.5, dia=12.0, protrude=13.5, style='ground', manual_ref='rear 3'),
       rear('mic2', 'MIC 2 (1/4 in TRS, balanced)', 305.82, 52.47, dia=17.0, style='jack_6_35_hex', manual_ref='rear 6'),
       rear('mic1', 'MIC 1 (XLR / 1/4 in TRS combo, balanced, 48 V phantom)', 342.5, 60.99, dia=21.4, style='combo', manual_ref='rear 6'),
       rear('link', 'LINK (RJ45, 100BASE-TX)', 334.75, 20.0, w=15.6, hgt=13.2, style='rj45', manual_ref='rear 16'),
       rear('kensington', 'Kensington security slot', 396.85, 32.5, w=3.1, hgt=7.1, style='kensington', manual_ref='rear 7'),
]
ANTENNA = {'id': 'rear.antenna', 'name': 'Wireless antenna (Wi-Fi / Bluetooth), hinged on the rear face', 'x': round(W - 381.75, 2), 'x_rear_view': 381.75,
           'y_centre_mm': T(-29.81, 'drw', TOPD, 'top view: tip and base seen as concentric circles 7.9 / 9.35 mm centred 29.81 mm behind the rear edge; a 9.35 mm arm joins it to a 10 x 10 mm hinge block 3.2-13.2 mm behind the rear face'),
           'hinge_y_mm': T([-3.2, -13.2], 'drw', TOPD), 'arm_z_mm': T([53.0, 62.0], 'est', P10, 'pivot screws at z 58 on the rear view'),
           'z_mm': T([53.0, 140.7], 'drw', P10, 'rear view: rod from 53 mm to the tip at 140.7 mm (= published height with the antenna upright)'),
           'dia_mm': T([9.35, 7.9], 'drw', P10, 'tapers from 9.35 mm at the base to 7.9 mm at the tip; a groove ring about 131 mm up'),
           'overhang_mm': T(34.48, 'drw', TOPD, 'antenna base edge 34.48 mm behind the rear edge (29.81 + 9.35 / 2); the published depth 458.3 includes it'),
           'drawn': 'standing upright, as in the front and rear drawings, the maker 3/4 render and the real 3/4 photo (model/extra.js); a side photo (bonedo_09) shows it folded toward the rear', 'manual_ref': 'rear 17',
           'function': 'raise for Wi-Fi / Bluetooth', 'c': 'drw', 'src': P10, 'note': 'x 25.65 mm from the left (top view) = 381.75 from the left in the rear view'}
def rp(text, xr, z, size=1.7, **kw):
    p = {'kind': 'printed_text', 'text': text, 'x': round(W - xr, 2), 'x_rear_view': xr, 'z': z, 'size': size, 'c': 'drw', 'src': P10}; p.update(kw); return p
REAR_PRINTS = [rp('RETURN', 79.9, 72.0), rp('SEND', 79.9, 39.0), rp('REC OUT', 111.1, 42.5, 1.5), rp('MASTER 2', 125.1, 42.5, 1.5), rp('MASTER 1', 164.6, 42.5),
               rp('BOOTH', 214.5, 42.5), rp('DIGITAL', 280.4, 42.5), rp('CH IN', 291.9, 38.0, 1.5), rp('LINK', 334.7, 42.5), rp('MIC 1', 342.5, 77.5), rp('MIC 2', 305.8, 64.5, 1.5),
               rp('CH4', 156.6, 80.5), rp('CH3', 196.6, 80.5), rp('CH2', 236.6, 80.5), rp('CH1', 276.6, 80.5), rp('SIGNAL GND', 129.5, 84.5, 1.4), rp('SIGNAL GND', 299.8, 84.5, 1.4),
               rp('AC IN', 15.0, 34.5, 1.6), rp('MASTER OUT', 248.1, 34.0, 1.3),
               {'kind': 'brand_mark', 'id': 'rear.logo', 'rect_xz_rear_view': [12.0, 66.0, 56.0, 74.0], 'c': 'drw', 'src': P10, 'note': 'maker logo on the rear: not drawn'},
               {'kind': 'printed_frame', 'id': 'rear.channel_frames', 'rect_xz_rear_view': [142.0, 44.0, 291.0, 85.0], 'c': 'drw', 'src': P10, 'note': 'PHONO / LINE groups framed per channel'}]
B07, B08 = 'raw/photos-other/bonedo_07_Pioneer_DJM-A9-60993.jpg', 'raw/photos-other/bonedo_08_Pioneer_DJM-A9-60909.jpg'
FRONT_SCREWS = {'kind': 'screw_heads', 'id': 'front.screws', 'centres_uz': [[16.1, 67.9], [78.0, 67.9], [328.1, 67.9], [390.0, 67.9], [16.1, 13.5], [78.0, 13.5], [328.1, 13.5], [390.0, 13.5]],
                'dia_mm': 5.5, 'color': '#0d0d0e', 'c': 'photo', 'src': B07, 'tol_mm': 1.5, 'note': 'straight-on front photo scaled by the published width (2.30 px/mm); drawn by model/extra.js'}
SIDE_SCREWS_YZ = [[14.0, 68.3], [249.6, 68.3], [408.5, 68.3], [14.0, 16.0], [249.6, 16.0], [408.5, 16.0]]
VENT_GROUPS = [[25.6, 42.0], [58.0, 125.8], [135.0, 144.0], [152.4, 186.3], [200.3, 233.0], [260.8, 267.8], [285.0, 323.6], [330.7, 342.4], [350.7, 374.0]]
def vents(side):
    out = []
    for g0, g1 in VENT_GROUPS:
        n = max(1, int((g1 - g0) / 3.3) + 1)
        for i in range(n):
            y = g0 + i * (g1 - g0) / max(1, n - 1) if n > 1 else (g0 + g1) / 2
            yy = y if side == 'left' else y   # u = y on the left face; the engine mirrors rect_yz for the right face
            out.append({'kind': 'printed_line', 'rect_yz': [round(yy - 0.6, 2), 11.4, round(yy + 0.6, 2), 24.0], 'color': '#050506', 'c': 'photo', 'src': B09})
    return out
FRONT = {'size_mm': [W, TOP], 'controls': [
    {'id': 'front.phones_b_quarter', 'name': 'PHONES B 1/4 in (6.35 mm) stereo jack', 'type': 'socket', 'x': 350.9, 'z': 50.5, 'dia': 11.0, 'style': 'jack_6_35_gold', 'surface': 'front',
     'manual_ref': 'front 1', 'function': 'headphones B (use one of the two jacks)', 'conf': {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.4, 'size': 0.4}}, 'src': P10},
    {'id': 'front.phones_b_mini', 'name': 'PHONES B 3.5 mm stereo mini jack', 'type': 'socket', 'x': 368.9, 'z': 50.5, 'dia': 7.5, 'style': 'jack_3_5', 'protrude': 0.5, 'surface': 'front',
     'manual_ref': 'front 1', 'function': 'headphones B', 'conf': {'pos': 'drw', 'size': 'drw', 'tol_mm': {'pos': 0.4, 'size': 0.4}}, 'src': P10}],
    'prints': [{'kind': 'recess', 'id': 'front.phones_b_recess', 'rect_xz': [343.7, 43.3, 376.1, 57.7], 'r': 7.2, 'c': 'drw', 'src': P10, 'note': 'oval recess 32.4 x 14.4 mm around the two jacks'},
               {'kind': 'printed_text', 'id': 'front.phones_b_text', 'text': 'PHONES B', 'x': 359.9, 'z': 61.2, 'size': 1.6, 'c': 'drw', 'src': P10},
               {'kind': 'printed_line', 'id': 'front.fascia_step', 'rect_xz': [1.0, 39.5, 406.4, 40.5], 'color': '#0a0a0b', 'c': 'drw', 'src': P10,
                'note': 'step between the upper fascia (z 40.5..86.9, with the logo and PHONES B) and the lower front panel (z 2.0..39.5), which sits back about 1.4 mm (photo bonedo_09)'},
               {'kind': 'brand_mark', 'id': 'front.logo', 'rect_xz': [118.0, 49.0, 292.0, 72.0], 'c': 'drw', 'src': P10, 'note': 'large maker logo on the front fascia: never drawn'}, FRONT_SCREWS],
    'note': 'Front fascia: upper part z 40.5..86.9 carries the maker logo and the PHONES B jacks; a groove at z 39.5..40.5; lower part down to the feet line.'}
LEFT = {'size_mm': [D, TOP], 'controls': [], 'prints': vents('left') + [{'kind': 'screw_heads', 'id': 'left.screws', 'centres_yz': SIDE_SCREWS_YZ, 'dia_mm': 5.5, 'color': '#0d0d0e', 'c': 'photo', 'src': B09, 'tol_mm': 2.0}],
        'note': 'plain black side panel with 6 screws and a row of vent slots near the bottom (straight-on side photo bonedo_09, 2.15 px/mm); no I/O'}
RIGHT = {'size_mm': [D, TOP], 'controls': [], 'prints': vents('right') + [{'kind': 'screw_heads', 'id': 'right.screws', 'centres_yz': SIDE_SCREWS_YZ, 'dia_mm': 5.5, 'color': '#0d0d0e', 'c': 'est', 'src': B09, 'note': 'assumed mirror of the left side'}, {'kind': 'label_area', 'id': 'right.rating_label', 'rect_yz': [215, 25, 320, 85], 'c': 'photo', 'src': 'raw/photos-other/bonedo_08_Pioneer_DJM-A9-60909.jpg',
    'note': 'rating label and compliance marks (model, serial, 110-240 V 61 W, made in Malaysia): not drawn'}], 'note': 'plain black side panel with 4 screws; rating label (manual addendum DRH1699E p.2: model and serial on the right side)'}

# ------------------------------------------------------------------ body
FEET = [{'x': 33.7, 'y': 30.5}, {'x': 373.7, 'y': 30.5}, {'x': 33.7, 'y': 394.0}, {'x': 373.7, 'y': 394.0}]
body = {
  'published': {'width_mm': T(407.4, 'pub', SPEC), 'depth_mm': T(458.3, 'pub', SPEC, '"Max. external dimensions"; includes the folded antenna (see measured)'),
                'height_mm': T(107.9, 'pub', SPEC), 'height_antenna_up_mm': T(140.7, 'pub', SPEC), 'weight_kg': T(10.2, 'pub', SPEC),
                'conflicts': ['Depth 458.3 mm (maker) is the body 423.8 mm plus the antenna, which stands on an arm 29.81 mm behind the rear edge (base edge 34.48 mm behind; top drawing: 458.28 mm in all); the same depth is given with the antenna upright.',
                              'Height 107.9 mm (maker) is to the top of the tallest knob pointer ridges; the top face is 87.5 mm, the antenna standing up 140.7 mm (both maker and drawing).',
                              "Rounded figures: 407 x 458 x 108 mm (bonedo, Digital DJ Tips); weight 10 kg / 22 lb (Digital DJ Tips) vs 10.2 kg / 22.5 lb (maker; bonedo 10.2 kg, Chuck Levin's 22.49 lb).",
                              "Chuck Levin's lists the same numbers in W x H x D order (407.4 x 107.9 x 458.3 mm).",
                              'Front fascia proud of the top plate edge: 5.4 mm on the drawing (top view band y 418.4..423.8) vs about 3 mm by eye on the side photo bonedo_09 (perspective; drawing kept).']},
  'measured': {
    'top_face_width_mm': T(407.4, 'drw', TOPD, 'the drawing is scaled so the body width equals the published width (k = 1.393721 mm per pt on the quick start, 1.649653 on manual p.9)'),
    'top_face_depth_mm': T(D, 'drw', TOPD, 'rear edge to the front of the front fascia; the top plate itself ends at y 418.4'),
    'top_plate_depth_mm': T(418.4, 'drw', TOPD),
    'overall_depth_with_folded_antenna_mm': T(458.28, 'drw', TOPD, 'published 458.3 (-0.004 %)'),
    'top_face_above_desk_mm': T(TOP, 'drw', P10, 'front view: top plate 85.5..87.5, body below, feet 0..2.05'),
    'top_plate_mm': {'z0': 85.5, 'z1': 87.5, 'overhang_each_side_mm': 0.49, 'c': 'drw', 'src': P10, 'note': 'a 2.0 mm top plate, 0.49 mm wider than the walls on each side (front view and top view)'},
    'front_fascia': {'upper_z': [40.5, 86.9], 'groove_z': [39.5, 40.5], 'lower_z': [2.05, 39.5], 'proud_of_top_plate_mm': 5.4, 'c': 'drw', 'src': P10,
                     'note': 'the upper fascia carries the logo and PHONES B; lower part set back about 1.4 mm (photo bonedo_09, est)'},
    'feet_height_mm': T(2.05, 'drw', P10),
    'tallest_part_above_top_mm': T(20.4, 'drw', P10, 'knob pointer ridges at 107.9 mm = the published height'),
    'scale_checks': ['Depth incl. the folded antenna: 328.819 pt x 1.393721 = 458.28 mm vs published 458.3 mm (-0.004 %). The same on manual p.9 at its own scale (277.807 pt x 1.649653 = 458.28).',
                     'Front view, same width scaling (k = 0.971050): knob ridges 107.9 mm = published height 107.9; antenna tip 140.70 mm = published 140.7 (antenna up).',
                     'Part sizes come out as round CAD numbers at this scale: keys 14.60 x 9.90, CUE 18.40 x 9.50 and 12.50 x 9.50, knobs 16.00 and 14.06, meters 3.40 x 99.20, screen frame 70.00 x 59.50, '
                     'channel pitch 43.00, fader scale 44.00, crossfader ticks 45.00, jacks 11.00 / 7.50; rear XLR 22.00, 1/4 in jacks 17.00, RCA 11.29.',
                     'Maker top render (DJ City AU copy, 2500 x 2500 px) at 5.4102 px per mm with the top face at (147.5, 196.8) px, fitted on 20 lit keys and indicators: they sit within 0.08 mm median, 0.18 mm p90 of the drawing layout, and the body outline gives 5.4148 px per mm and 423.8 mm depth (verification/). The zZounds copy first used was removed 2026-12-18.']},
  'silhouette_top': {'shape': 'rounded rectangle', 'corner_radius_mm': T(1.2, 'drw', TOPD, 'rear corners 1.1 mm; front fascia corners about 3 mm'),
                     'outline_mm': [[0, 0], [W, 0], [W, D], [0, D]], 'extras': 'antenna base at the rear left (x 25.6); rear jacks stand about 3.5 mm proud of the rear face'},
  'modules': [{'id': 'top_plate', 'rect': [0, 0, W, 418.4], 'pcb': 'main and panel boards (part numbers not known)', 'c': 'drw', 'src': TOPD},
              {'id': 'fader_plate', 'rect': [104.1, 269.7, 272.1, 418.4], 'pcb': 'fader boards and crossfader (part numbers not known)', 'c': 'drw', 'src': TOPD},
              {'id': 'beat_fx_glass', 'rect': [327.4, 83.75, 397.8, 210.45], 'pcb': 'LCD DWX4330, X-PAD', 'c': 'drw', 'src': TOPD}],
  'seams': [{'y': 418.4, 'x0': 0.5, 'x1': 406.9, 'width_mm': 0.4, 'c': 'drw', 'src': TOPD, 'note': 'top plate front edge'}],
  'end_caps': None,
  'antenna': ANTENNA,
  'front_fascia': {'z0': 2.05, 'z1': 86.9, 'note': 'see measured.front_fascia; the maker logo is printed large on it (brand_mark)'},
  'feet': {'count': 4, 'diameter_mm': T(18.8, 'drw', P10, 'front view foot width 19.4 pt'), 'height_mm': T(2.05, 'drw', P10), 'centres_mm': FEET,
           'c': 'photo', 'src': B10, 'note': 'x from the front drawing (33.7 / 373.7, drw); y from the underside photo (about 30.5 and 394 mm from the rear, photo, ±3 mm); black rubber discs'},
  'underside': {'finish': 'light grey galvanised steel bottom plate with embossed bosses and vent slots (photo bonedo_10)', 'screws': 'about 14 black screws', 'c': 'photo', 'src': B10},
  'side_insets': [],
  'top_plate_finish': {'v': 'matte black painted metal with white legends; Beat FX area under black gloss glass', 'c': 'photo', 'src': 'raw/photos-other/bonedo_06_Pioneer_DJM-A9-60936.jpg'},
  'engine': {'body_color': '#121214', 'face_color': '#131315', 'top_color': '#131315', 'legend_color': LG, 'legend_dim_color': DIM, 'top_roughness': 0.78, 'body_roughness': 0.65},
}
materials = [
  {'part': 'chassis and top plate', 'material': T('steel / aluminium, painted', 'est', None, 'not stated by the maker'), 'finish': 'matte black', 'color': '#1a1a1c', 'src': 'raw/photos-other/bonedo_06_Pioneer_DJM-A9-60936.jpg'},
  {'part': 'knobs', 'material': T('plastic', 'est'), 'finish': 'black ribbed caps with a white pointer; EQ / MIC FX / headphone / level knobs have a white skirt ring', 'color': '#3e3e3e', 'src': ZT},
  {'part': 'COLOR knobs', 'material': T('plastic with a metal-look top', 'est'), 'finish': 'large ribbed black skirt, dark brushed top, white pointer', 'color': '#5c5e62', 'src': ZT},
  {'part': 'keys', 'material': T('rubber caps with lit legends and frames', 'photo', ZT), 'finish': 'dark caps; blue, orange, white or red legend and frame light', 'color': '#272727', 'src': ZT},
  {'part': 'fader caps', 'material': T('plastic', 'est'), 'finish': 'black with a white centre stripe', 'color': '#3b3b3b', 'src': ZT},
  {'part': 'Beat FX panel', 'material': T('glass or gloss acrylic', 'est'), 'finish': 'black gloss with the colour screen and the textured X-PAD', 'color': '#050506', 'src': ZT},
  {'part': 'USB port covers', 'material': T('plastic sliders', 'pub', MAN + '#page=22', '"USB port cover"'), 'finish': 'dark grey', 'color': '#454545', 'src': ZT},
  {'part': 'bottom plate', 'material': T('steel', 'est'), 'finish': 'light grey galvanised', 'color': '#d8dcd8', 'src': B10}]

specs = {
  'release': {'announced': T('2023-02-28', 'pub', NEWS), 'available': T('early March 2023', '3p', 'raw/pages/edm_news.txt')},
  'price': {'launch_usd': T(2699, '3p', 'raw/pages/djtechtools_launch.txt', 'also Crossfader, EDM.com, MusicTech'), 'launch_gbp': T(2469, '3p', 'raw/pages/crossfader_review.txt'),
            'launch_eur': T(2799, '3p', 'raw/pages/crossfader_review.txt'), 'review_usd': T(2799, '3p', 'raw/pages/digitaldjtips_review.txt', 'Digital DJ Tips review'),
            'review_eur': T(2799, '3p', 'raw/pages/bonedo_test_djm-a9.txt', 'bonedo test'),
            'current_usd': T(2899, '3p', 'raw/pages/retailer_chucklevins_djm-a9.txt', 'also on the saved Music & Arts page'),
            'note': 'launch $2,699 vs later $2,799 / $2,899: different dates, recorded side by side'},
  'software': {'rekordbox': T('yes (DVS, from rekordbox March 2023)', 'pub', NEWS), 'serato_dj_pro': T('yes (licence or subscription; DVS)', 'pub', NEWS),
               'stagehand': T('Wi-Fi monitoring app for front of house', 'pub', NEWS)},
  'channels': T(4, 'pub', NEWS), 'mic_inputs': T(2, 'pub', SPEC),
  'eq': {'channel': T('3-band EQ / isolator, HI/MID/LOW -26 dB to +6 dB (20 kHz / 1 kHz / 20 Hz)', 'pub', MAN + '#page=90'),
         'mic': T('HI / LOW -12 to +12 dB (10 kHz / 100 Hz)', 'pub', MAN + '#page=90'), 'booth': T('HI / LOW -12 to +6 dB (10 kHz / 100 Hz)', 'pub', MAN + '#page=90')},
  'fx': {'beat_fx': T(14, 'pub', NEWS, '3 new; list on the selector: DELAY, ECHO, PING PONG, SPIRAL, HELIX, REVERB, FLANGER, PHASER, FILTER, TRIPLET FILTER, TRANS, ROLL, TRIPLET ROLL, MOBIUS'),
         'sound_color_fx': T(6, 'pub', MAN + '#page=38', 'SPACE, DUB ECHO, CRUSH, SWEEP, NOISE, FILTER; Center Lock'), 'mic_fx': T('ECHO, PITCH, MEGAPHONE + MIC REVERB', 'pub', MAN + '#page=35')},
  'displays': {'beat_fx_screen': T('colour LCD', 'pub', NEWS), 'size': T('about 54.2 x 40.5 mm active area', 'drw', TOPD, 'maker gives no size')},
  'faders': {'channel': T('4 channel faders, 3 curves', 'pub', MAN + '#page=26'), 'crossfader': T('MAGVEL FADER, 3 curves', 'pub', NEWS),
             'travel_mm': {'channel': T(44.0, 'drw', TOPD, 'printed scale'), 'crossfader': T(45.0, 'drw', TOPD, 'tick span')}},
  'audio': {'sampling_rate': T('96 kHz', 'pub', SPEC), 'converters': T('32-bit A/D on channel inputs; 32-bit D/A on MASTER, BOOTH, REC, SEND (ESS Technology); others 24-bit', 'pub', SPEC),
            'frequency_response': T('LINE 20 Hz - 40 kHz', 'pub', SPEC),
            'sn_ratio_db': {'usb_digital': T(114, 'pub', SPEC), 'phono': T(88, 'pub', SPEC), 'line': T(105, 'pub', SPEC), 'mic': T(79, 'pub', SPEC)},
            'thd': T('0.005 % (LINE - MASTER 1, 20 Hz - 40 kHz BW)', 'pub', SPEC), 'crosstalk': T('LINE 82 dB', 'pub', MAN + '#page=90'),
            'inputs': {'phono': T('-52 dBu / 47 kΩ, max -17.8 dBu', 'pub', SPEC), 'line': T('-12 dBu / 47 kΩ, max +15 dBu', 'pub', SPEC), 'mic': T('-57 dBu / 3.5 kΩ, max +2 dBu', 'pub', SPEC),
                       'return': T('-12 dBu / 47 kΩ, max +12 dBu', 'pub', SPEC)},
            'outputs': {'master1': T('+6 dBu / 10 kΩ / 360 Ω; rated +25 dBu', 'pub', SPEC), 'master2': T('+2 dBu / 10 kΩ / 700 Ω; rated +21 dBu', 'pub', MAN + '#page=90'),
                        'rec_out': T('-8 dBu / 10 kΩ / 700 Ω', 'pub', MAN + '#page=90'), 'booth': T('+6 dBu / 10 kΩ / 360 Ω; rated +25 dBu', 'pub', MAN + '#page=90'),
                        'send': T('-6 dBu / 10 kΩ / 700 Ω', 'pub', MAN + '#page=90'), 'phones': T('+8 dBu / 32 Ω / 1 Ω or lower', 'pub', MAN + '#page=90')}},
  'power': {'supply': T('AC 110-240 V, 50/60 Hz (internal supply)', 'pub', SPEC), 'consumption_w': T(61, 'pub', SPEC), 'off_w': T(0.3, 'pub', SPEC, 'rev B manual only')},
  'wireless': {'wifi': T('IEEE 802.11 a/b/g/n/ac, 2.4 / 5 GHz', 'pub', MAN + '#page=91'), 'bluetooth': T('Bluetooth 5.0, SBC / AAC, about 10 m', 'pub', MAN + '#page=91'),
               'module': T('Silex N6C-PMACS (FCC ID on the US label)', 'est', None, 'read off a US label photo on a Reverb listing and the fccid.io module pages; both were removed 2026-12-18 (fetched past a block) and no other saved source shows the label')},
  'usb': {'pc': T('2 x (USB Type-B + Type-C), one active per deck', 'pub', MAN + '#page=91'), 'mobile': T('USB Type-A, 5 V / 2.1 A', 'pub', MAN + '#page=91')},
  'midi': T('MIDI / HID over USB; MIDI message list saved (DJM-A9_MIDI_Message_List_E_10.pdf)', 'pub', 'raw/manuals/DJM-A9_MIDI_Message_List_E_10.pdf'),
  'operating': {'temperature': T('+5 to +35 °C', 'pub', SPEC), 'humidity': T('5-85 %, no condensation', 'pub', SPEC)},
  'box_contents': T(['power cord', 'warranty (some regions)', 'Quick Start Guide', 'Precautions for Use'], 'pub', MAN + '#page=5'),
}
io = {'rear': [{'id': c['id'], 'name': c['name'], 'type': c.get('style') or c['type']} for c in RC] + [{'id': 'rear.antenna', 'name': ANTENNA['name'], 'type': 'antenna'}],
      'front': [{'id': c['id'], 'name': c['name'], 'type': c['style']} for c in FRONT['controls']],
      'top': [{'id': c['id'], 'name': c['name'], 'type': c['style']} for c in C if c['type'] == 'socket'],
      'counts': {'phono_rca_pairs': 4, 'line_rca_pairs': 4, 'digital_in_coax': 4, 'mic': 2, 'return_trs': 2, 'send_trs': 2, 'master1_xlr': 2, 'master2_rca': 2, 'booth_trs': 2, 'rec_out_rca': 2,
                 'digital_master_out': 1, 'phones': '2 sets of 1/4 in + 3.5 mm (A on top, B on the front)', 'usb_pc': '2 x (B + C)', 'usb_a_mobile': 1, 'link_rj45': 1, 'signal_gnd': 2, 'ac_in': 1}}
internals = {
  'known': [{'part': 'converters', 'v': 'ESS Technology 32-bit A/D (channels) and D/A (master, booth)', 'c': 'pub', 'src': NEWS},
            {'part': 'converter PCB close-up', 'v': 'Gizmodo Japan photo of the ESS chips', 'c': 'photo', 'src': 'raw/internals/gizmodo-jp_img_346883_4_ESS-AD-DA-converter-PCB.jpg'},
            {'part': 'radio', 'v': 'Silex N6C-PMACS Wi-Fi + Bluetooth module (2.4 / 5 GHz)', 'c': 'est', 'src': None, 'note': 'read off a US label photo on a Reverb listing and the fccid.io module pages; both were removed 2026-12-18 (fetched past a block) and no other saved source shows the label'}],
  'not_known': ['no teardown, service manual or exploded view', 'no FCC internal photos of the mixer (no FCC ID of its own was found)', 'board, DSP and MCU part numbers', 'fader, crossfader and knob part numbers'],
  'note': 'no board list: the one third-party spare-parts listing (AVL Gear) was removed 2026-12-18 as fetched past a block'}
models_3d = {'exact': None, 'nearest': [{'name': 'Pioneer CDJ 3000 Pioneer DJM A9 (Sketchfab, CC-BY)', 'url': 'https://sketchfab.com/3d-models/none-de807aa8a5e146bb866b95b58d0c531b', 'note': 'recorded only, not downloaded or used'},
                                      {'name': 'Pioneer DJM-A9 (V1), SketchUp 3D Warehouse', 'url': 'https://embed-3dwarehouse-classic.sketchup.com/model/0b1ac3b4-03a8-445c-a13e-32b405cb0deb/Pioneer-DJM-A9-V1', 'note': 'recorded only'}],
             'searched': ['Sketchfab', 'SketchUp 3D Warehouse', 'TurboSquid (paid bundles)', 'RenderHub (paid)', 'GrabCAD', 'Thingiverse', 'CGTrader'],
             'technique_refs': ['our engine (device-dossiers/engine) built from this dossier; model/extra.js adds the USB covers, screws, Beat FX glass, antenna and fascia step']}
srcs = json.load(open(os.path.join(HERE, 'raw/sources.json')))
reference_files = [{k: e.get(k) for k in ['file', 'url', 'page_url', 'kind', 'view', 'source_type', 'owner', 'pixels', 'notes']} for e in srcs if e.get('file')]
for e in reference_files: e['file'] = 'raw/' + e['file'] if not e['file'].startswith('raw/') else e['file']
reference_links = [{k: e.get(k) for k in ['url', 'page_url', 'kind', 'owner', 'notes']} for e in srcs if not e.get('file')]
gaps = ['No straight-on side or underside drawing; feet y from one underside photo (±3 mm).', 'Knob heights: 16 mm knobs, master column, send and crossfader from the front and rear drawings; booth EQ knobs, '
        'input selectors (rear silhouette 103.0 mm), fader caps and keys estimated.', 'USB B port layout under its closed cover assumed the same as port A.', 'Beat FX selector cap size estimated (the drawing shows its pointer outline).',
        'Lit colours sampled on the maker render (software-set; the real unit is dark when off).', 'Front fascia overhang 5.4 mm (drawing) vs about 3 mm on a side photo.',
        'No teardown, service manual, internal photos or board list (the one third-party parts list was removed: fetched past a block).', 'Radio module ID estimated: its only sources (a US label photo and the fccid.io pages) were removed.', 'Legend positions for small text read off the drawing by eye (about 0.5 mm).']

d = {'schema_version': '1.1', 'id': 'djm-a9', 'generated': '2026-12-18',
     'identity': {'brand': 'Pioneer DJ', 'model': 'DJM-A9', 'maker': 'AlphaTheta Corporation (Pioneer DJ brand), Yokohama; made in Malaysia (rating label)', 'category': 'mixer',
                  'decks': 0, 'mixer_channels': 4, 'year_released': T(2023, 'pub', NEWS, 'announced 28 February 2023'), 'item_no': None,
                  'naming': 'Show as "in the style of a 4-channel club mixer"; never as the maker\'s or as affiliated.',
                  'sibling': 'DJM-900NXS2 (predecessor, 333 x 414.2 x 107.9 mm; do not reuse its geometry)', 'variants': 'none listed in the task; no colour or regional variants in the saved sources'},
     'coordinate_system': {'units': 'mm', 'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ',
                           'front_panel': 'x as on top, z up from the desk', 'rear_panel': 'x in the unit frame; x_rear_view from the viewer\'s left when looking at the back; z up from the desk',
                           'heights': 'h is height above the top face; the top face is 87.5 mm above the desk', 'note': 'the antenna folds flat behind the rear edge (y < 0) in the top drawing'},
     'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party', 'drw': 'measured on the maker\'s to-scale vector drawing (quick start p.1 / manual p.9 top, manual p.10 front and rear), scaled so the body width is the published 407.4 mm',
                         'photo': 'measured on a maker render or photo scaled by a published size', 'est': 'estimate', 'mem': 'model memory, not checked'},
     'body': body, 'materials': materials, 'specs': specs, 'io': io, 'top_panel': top_panel,
     'left_panel': LEFT, 'right_panel': RIGHT, 'front_panel': FRONT, 'rear_panel': {'size_mm': [W, TOP], 'controls': RC, 'prints': REAR_PRINTS},
     'internals': internals, 'models_3d': models_3d, 'reference_files': reference_files, 'reference_links': reference_links, 'gaps': gaps}
json.dump(d, open(os.path.join(HERE, 'dossier.json'), 'w'), indent=1, ensure_ascii=False)
import collections
print('top', len(C), dict(collections.Counter(c['type'] for c in C)), 'rear', len(RC), 'front', len(FRONT['controls']), 'prints', len(PR), 'refs', len(reference_files), len(reference_links))
