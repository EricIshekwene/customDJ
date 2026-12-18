"""Write dossier.json for the compact 2-deck controller from the measured pixel data and the face / underside notes.
usage: python3 -I tools/make_dossier.py   (run from the device folder)
Measuring source: the orthographic top line drawing on p.3 of the partner quick-start guide (raster, 1900 x 1225 px).
Frame: origin at the rear-left corner of the top face (outer edge of the top chamfer, px (8, 81)); x right, y toward the DJ.
Scale: the base outline spans x 0.5..1899 px = the published 320 mm width -> 5.931 px/mm.
The left deck is moved 0.7 mm left of the drawing (the partner render and three real top photos agree on that).
All values in this file come from work/qsg_px.json or from the measurements listed in the comments; nothing is
read from raw/ at run time except sources.json (to list the reference files)."""
import json, math, datetime, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = lambda p: os.path.join(ROOT, p)
QP = json.load(open(J('work/qsg_px.json')))
SOURCES = json.load(open(J('raw/sources.json')))

PX, OX, OY, DXL = 5.931, 8.0, 81.0, -0.7
DR = 1254.0  # right deck = left deck + 1254 px in the drawing (jog, pads, keys, loop agree within 0.5 px)
W, D = round((1891.5 - OX) / PX, 2), round((1206.0 - OY) / PX, 2)
SRC_Q = 'raw/diagrams/extracted_serato-dj-lite-qsg_p3_top-render_1900x1225.png'
SRC_R = 'raw/diagrams/serato_top-down-flat-xl.jpg'
SRC_F = 'raw/photos-official/hercules_img5.jpg'
SRC_B = 'raw/photos-official/hercules_img6.jpg'
SRC_U = 'raw/photos-retailer/thomann_566510_18247756.jpg'
SRC_T = 'raw/photos-retailer/thomann_566510_18247755.jpg'
SRC_M = 'raw/manuals/DJControl_Inpulse_200_MK2_User_Manual_EN.pdf'
SRC_P = 'raw/pages/hercules_product-page_en-us_hidden-tabs-text.txt'
SRC_PR = 'raw/pages/hercules_press-release_hardware-software-refresh_2023-03.txt'

r2 = lambda v: round(v, 2)
def mx(px, deck='M'):
    return r2((px - OX) / PX + (DXL if deck == 'L' else 0.0))
def my(py):
    return r2((py - OY) / PX)
def mm(n):
    return r2(n / PX)
def dpx(px, deck):  # left-deck px -> px of the deck asked for
    return px + (DR if deck == 'R' else 0.0)

CONF_KEY = {'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.5, 'size': 0.4, 'h': 0.8}}
CONF_KNOB = {'pos': 'photo', 'size': 'photo', 'h': 'photo', 'tol_mm': {'pos': 0.5, 'size': 0.5, 'h': 1.0}}

controls, prints = [], []

def ctl(**k):
    k.setdefault('surface', 'top'); k.setdefault('src', SRC_Q); controls.append(k); return k

def rect_key(cid, section, name, ref, px, py, wpx, hpx, deck, **extra):
    c = dict(id=cid, section=section, type='button', name=name, manual_ref=ref, x=mx(px, deck), y=my(py), w=mm(wpx), d=mm(hpx),
             h=2.0, shape='rounded_rect', corner_r=0.8)
    c.update(extra); c.setdefault('conf', CONF_KEY); return ctl(**c)

def pr(**k):
    prints.append(k); return k

# ------------------------------------------------------------------ decks
LIT_RED, LIT_ORANGE, LIT_GREEN, SILVER = '#ff2b3d', '#ff7a1c', '#22e06a', '#d9dbe2'
for deck, n in (('L', 1), ('R', 2)):
    S = 'deck_left' if deck == 'L' else 'deck_right'
    X = lambda px: mx(dpx(px, deck), deck)
    jx, jy = X(322.5), my(458.0)
    ctl(id=f'{S}.jog', section=S, type='jog_wheel', name=f'Jog wheel, deck {n} (touch-sensitive top and ring)', manual_ref='4',
        x=jx, y=jy, dia=88.7, top_dia=78.1, h=11.1, recess_dia=95.9, ring_outer_dia=95.9, shape='round', style='jog_cone_twisted',
        rim_color='#2c2d30', top_finish='satin', top_color='#151517',
        top_ring={'inner_dia': 73.2, 'outer_dia': 78.1, 'color': '#4a4b4f'},
        light_ring={'inner_dia': 70.8, 'outer_dia': 73.2, 'color': '#b9bbbf'},
        grooves={'inner_dia': 40.3, 'outer_dia': 69.8, 'pitch_mm': 0.59, 'note': 'vinyl-like grooves (bonedo: "vinylartige Rillen")'},
        centre_marker={'outer_dia': 9.1, 'inner_dia': 6.1, 'color': '#e8e8ea', 'note': 'white ring marker with a short pointer at 12 o\'clock'},
        facets={'count': 24, 'note': 'twisted triangular facets on the cone between the 88.7 mm base and the 78.1 mm top edge'},
        profile='dark well 95.9 mm across round a 88.7 mm faceted cone; flat grey rim 73.2-78.1 mm, thin light ring 70.8-73.2 mm, black grooved top 40.3-69.8 mm, smooth centre',
        function='touch top: scratch (vinyl mode) / hold; ring: pitch bend and search', shift_fn='fast search (press and hold Shift)',
        size_checks='cone base 88.7 mm on the drawing against 90 mm (Thomann page, iDJNow, controllersfordjs); 88.6 mm on the partner render',
        conf={'pos': 'photo', 'size': 'photo', 'h': 'photo', 'tol_mm': {'pos': 0.6, 'size': 0.8, 'h': 1.0}})
    # loop and loop-size keys
    ctl(id=f'{S}.loop', section=S, type='button', name='Loop on / off (Shift: vinyl mode)', manual_ref='3', x=X(63.5), y=my(702.0),
        dia=10.3, h=2.0, shape='round', style='round_lit', light='#ff3346', cap_text='LOOP', lit_ring={'inner_dia': 8.8, 'outer_dia': 10.3},
        function='loop on / off', shift_fn='vinyl (scratch) mode on / off', conf=CONF_KEY)
    rect_key(f'{S}.half', S, 'Loop size / 2 (Shift: loop in)', '3', dpx(63.5, deck), 784.5, 72, 42, deck, style='framed', light=LIT_RED,
             cap_color='#2a0c10', cap_text='1/2', cap_mark='lit triangle in the lower-right corner (has a Shift function)',
             function='halve the loop', shift_fn='loop in (then the jog moves the start)')
    rect_key(f'{S}.double', S, 'Loop size x 2 (Shift: loop out)', '3', dpx(145.5, deck), 784.5, 72, 42, deck, style='framed', light=LIT_RED,
             cap_color='#2a0c10', cap_text='X2', cap_mark='lit triangle in the lower-right corner',
             function='double the loop', shift_fn='loop out (then the jog moves the end)')
    rect_key(f'{S}.shift', S, 'Shift', '1', dpx(104, deck), 862.5, 125, 42, deck, style='framed', light='#1a1a1c', cap_color='#a9abaf',
             cap_text='SHIFT', function='second functions', note='light grey cap with a dark legend in the render; dark bezel')
    rect_key(f'{S}.hotcue', S, 'Hot Cue mode (Shift: FX mode)', '5', dpx(250, deck), 862.5, 125, 42, deck, style='framed', light=SILVER,
             cap_color='#151517', cap_text='HOT CUE', cap_mark='white triangle in the lower-right corner', function='pad mode: hot cues',
             shift_fn='pad mode: FX')
    rect_key(f'{S}.stems', S, 'Stems mode (Shift: Sampler mode)', '5', dpx(396, deck), 862.5, 125, 42, deck, style='framed', light=SILVER,
             cap_color='#151517', cap_text='STEMS', cap_mark='white triangle in the lower-right corner', function='pad mode: stems',
             shift_fn='pad mode: sampler')
    rect_key(f'{S}.sync', S, 'Sync', '1', dpx(104, deck), 938.5, 125, 66, deck, style='framed', light=LIT_RED, cap_text='SYNC',
             function='tempo sync on / off', shift_fn='DJUCED: master sync deck; Serato DJ Lite: sync off')
    rect_key(f'{S}.cue', S, 'Cue', '1', dpx(104, deck), 1033.0, 125, 81, deck, style='framed', light=LIT_ORANGE, cap_text='CUE',
             function='set / go to the cue point', shift_fn='go to the track start')
    rect_key(f'{S}.play', S, 'Play / Pause', '1', dpx(104, deck), 1135.5, 125, 82, deck, style='framed_icon', light=LIT_GREEN,
             cap_icon='play_pause', function='play / pause', shift_fn='Serato DJ Lite: play from the cue point')
    for i, (px, py) in enumerate(((250, 967.5), (396, 967.5), (250, 1113.5), (396, 1113.5)), 1):
        ctl(id=f'{S}.pad{i}', section=S, type='performance_pad', name=f'Performance pad {i}', manual_ref='5', x=X(px), y=my(py),
            w=mm(125), d=mm(124), h=1.6, corner_r=0.9, shape='rounded_rect', style='pad_rgb', light='RGB', photo_color='#ff7d7a',
            pad_number=i, number_print={'corner': 'lower_right', 'color': '#2a1012'},
            function='hot cue / stems / FX / sampler, per mode', note='lit pink-red in the partner render; light grey rubber when off (real photos)',
            conf={'pos': 'photo', 'size': 'photo', 'h': 'photo', 'tol_mm': {'pos': 0.5, 'size': 0.4, 'h': 0.6}})
    # tempo fader, its light guides and prints
    sx = X(538)
    ctl(id=f'{S}.tempo', section=S, type='pitch_fader', name=f'Tempo fader, deck {n}', manual_ref='2', x=sx, y=my(988.0),
        slot={'x': sx, 'y0': my(864), 'y1': my(1112), 'w': 3.1}, travel_mm={'v': r2(mm(1112 - 864) - 3.1), 'c': 'est', 'note': 'slot length less the slot width'},
        cap={'w': 17.4, 'd': 17.8, 'h': 11.2, 'color': '#1c1c1f', 'finish': 'black cap, tapered sides, light grey index line', 'line_color': '#d9dadd'},
        scale={'x0': X(485), 'x1': X(590), 'y0': my(880), 'y1': my(1096), 'ticks': 11, 'color': '#8f9195'},
        h=11.2, shape='slot', style='pitch_fader', orientation='vertical',
        function='tempo: up slows down, down speeds up; green LED at the centre (original tempo)',
        shift_fn='Serato: move the fader range while Sync is on', note='cap at the centre in the partner render; cap 17.4 x 17.8 mm on the render (18.2 x 18.5 on the drawing outline); concave top with a centre index line',
        conf={'pos': 'photo', 'size': 'photo', 'h': 'photo', 'tol_mm': {'pos': 0.5, 'size': 0.8, 'h': 1.0}})
    tri = lambda pts: [[X(a), my(b)] for a, b in pts]
    ctl(id=f'{S}.tempo_up', section=S, type='led_meter', name='Tempo guide arrow (up: move the fader up)', manual_ref='8',
        x=X(609.3), y=my(963.7), leds={'count': 1, 'pitch': 1, 'y0': my(963.7), 'colors': ['#ff2a2a'], 'lit': 0, 'shape': 'triangle', 'dia': 1.0},
        triangle_mm=tri(((606, 948), (605, 968), (617, 975))), style='indicator_triangle', light='#ff2a2a',
        function='Beatmatch Guide tempo arrow', conf={'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.5, 'size': 0.5, 'h': 0.3}})
    ctl(id=f'{S}.tempo_ok', section=S, type='led_meter', name='Original-tempo LED (green)', manual_ref='2',
        x=X(612.5), y=my(988.2), leds={'count': 1, 'pitch': 1, 'y0': my(988.2), 'colors': ['#2de06a'], 'lit': 1, 'shape': 'rect', 'w': mm(19), 'd': mm(8.4)},
        style='indicator', light='#2de06a', function='lit when the tempo fader is at the centre',
        conf={'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.5, 'size': 0.4, 'h': 0.3}})
    ctl(id=f'{S}.tempo_down', section=S, type='led_meter', name='Tempo guide arrow (down: move the fader down)', manual_ref='8',
        x=X(609.3), y=my(1012.3), leds={'count': 1, 'pitch': 1, 'y0': my(1012.3), 'colors': ['#ff2a2a'], 'lit': 0, 'shape': 'triangle', 'dia': 1.0},
        triangle_mm=tri(((606, 1028), (605, 1008), (617, 1001))), style='indicator_triangle', light='#ff2a2a',
        function='Beatmatch Guide tempo arrow', conf={'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.5, 'size': 0.5, 'h': 0.3}})
    ctl(id=f'{S}.align_left', section=S, type='led_meter', name='Beat-align arrow (left: turn the jog clockwise)', manual_ref='8',
        x=X(258.8), y=my(781.8), leds={'count': 1, 'pitch': 1, 'y0': my(781.8), 'colors': ['#ff2a2a'], 'lit': 0, 'shape': 'triangle', 'dia': 1.0},
        triangle_mm=tri(((230.5, 763), (271.3, 778.8), (274.5, 803.8))), style='indicator_triangle', light='#ff2a2a',
        function='Beatmatch Guide phase arrow', conf={'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.5, 'size': 0.5, 'h': 0.3}})
    ctl(id=f'{S}.align_right', section=S, type='led_meter', name='Beat-align arrow (right: turn the jog counter-clockwise)', manual_ref='8',
        x=X(386.2), y=my(781.8), leds={'count': 1, 'pitch': 1, 'y0': my(781.8), 'colors': ['#ff2a2a'], 'lit': 0, 'shape': 'triangle', 'dia': 1.0},
        triangle_mm=tri(((414.5, 763), (373.7, 778.8), (370.5, 803.8))), style='indicator_triangle', light='#ff2a2a',
        function='Beatmatch Guide phase arrow', conf={'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.5, 'size': 0.5, 'h': 0.3}})

    # ---- deck prints
    pr(id=f'{S}.deck_number', kind='printed_text', rect=[X(85) - 4, my(195) - 3.6, X(85) + 4, my(195) + 3.6], text=str(n), text_size=4.9, color='#b4b6ba')
    pr(id=f'{S}.jog_well', kind='recess_ring', centre=[jx, jy], r0=44.35, r1=47.95, color='#0a0a0b', note='dark gap of the jog well (95.9 mm)')
    pr(id=f'{S}.search_band', kind='printed_arc', centre=[jx, jy], r=50.0, from_deg=-63, to_deg=-27, line_mm=2.9, color='#a9abaf',
       note='light grey band on the panel with a dark "- SEARCH +" legend')
    ang = math.radians(-45); pr(id=f'{S}.search_text', kind='printed_text', rect=[r2(jx + 50 * math.cos(ang) - 6), r2(jy + 50 * math.sin(ang) - 1.2), r2(jx + 50 * math.cos(ang) + 6), r2(jy + 50 * math.sin(ang) + 1.2)],
       text='- SEARCH +', text_size=1.4, color='#1a1a1c', rot_deg=45)
    pr(id=f'{S}.fwd_arrow', kind='printed_arc', centre=[jx, jy], r=50.6, from_deg=108, to_deg=121, line_mm=0.3, color='#c4c6ca', note='thin arrow arc toward the left (FWD +)')
    pr(id=f'{S}.rev_arrow', kind='printed_arc', centre=[jx, jy], r=50.6, from_deg=59, to_deg=72, line_mm=0.3, color='#c4c6ca', note='thin arrow arc toward the right (REV -)')
    for t, a, rot in (('FWD +', 112.0, 22), ('REV -', 67.7, -22)):
        cx_, cy_ = jx + 53.1 * math.cos(math.radians(a)), jy + 53.1 * math.sin(math.radians(a))
        pr(id=f'{S}.{t[:3].lower()}_text', kind='printed_text', rect=[r2(cx_ - 4), r2(cy_ - 1), r2(cx_ + 4), r2(cy_ + 1)], text=t, text_size=1.5, color='#d6d7da', rot_deg=rot)
    pr(id=f'{S}.beat_align_text', kind='printed_text', rect=[X(322.5) - 8, my(770) - 1.1, X(322.5) + 8, my(770) + 1.1], text='BEAT ALIGN', text_size=1.6, color='#d6d7da')
    pr(id=f'{S}.beat_align_comb_top', kind='printed_lines', x=[X(v) for v in (296.25, 311.5, 326.75, 342.0, 357.5)], y=[my(786), my(794)], line_mm=0.3, color='#d6d7da')
    pr(id=f'{S}.beat_align_comb_top_base', kind='printed_line', rect=[X(296.25), my(794) - 0.15, X(357.5), my(794) + 0.15], color='#d6d7da')
    pr(id=f'{S}.beat_align_comb_low', kind='printed_lines', x=[X(v) for v in (289.0, 304.5, 320.0, 335.5, 351.0)], y=[my(799), my(808)], line_mm=0.3, color='#d6d7da')
    pr(id=f'{S}.beat_align_comb_low_base', kind='printed_line', rect=[X(289.0), my(799) - 0.15, X(351.0), my(799) + 0.15], color='#d6d7da')
    pr(id=f'{S}.vinyl_box', kind='printed_box', rect=[X(34), my(736), X(93), my(753)], color='#b4b6ba', text='VINYL', text_color='#151517', text_size=1.6)
    pr(id=f'{S}.in_box', kind='printed_box', rect=[X(34), my(808), X(93), my(825)], color='#b4b6ba', text='IN', text_color='#151517', text_size=1.6)
    pr(id=f'{S}.out_box', kind='printed_box', rect=[X(116), my(808), X(175), my(825)], color='#b4b6ba', text='OUT', text_color='#151517', text_size=1.6)
    pr(id=f'{S}.fx_text', kind='printed_text', rect=[X(197), my(893) - 1, X(240), my(893) + 1], text='\u2212FX', align='left', text_size=1.6, color='#d6d7da')
    pr(id=f'{S}.sampler_text', kind='printed_text', rect=[X(342), my(893) - 1, X(440), my(893) + 1], text='\u2212SAMPLER', align='left', text_size=1.6, color='#d6d7da')
    pr(id=f'{S}.tempo_well', kind='recess', rect=[X(477.5), my(800.5), X(596.5), my(1175.5)], r=0.8, color='#121214',
       note='darker recessed tempo panel with a thin raised border')
    pr(id=f'{S}.tempo_frame', kind='printed_frame', rect=[X(477.5), my(800.5), X(596.5), my(1175.5)], r=0.8, line_mm=0.35, color='#4a4b4f')
    pr(id=f'{S}.tempo_text', kind='printed_text', rect=[X(537) - 5, my(832) - 1.4, X(537) + 5, my(832) + 1.4], text='TEMPO', text_size=2.0, color='#e6e7ea')
    seg_y = [my(v) for v in (880, 901.6, 923.2, 944.8, 966.4, 988, 1009.6, 1031.2, 1052.8, 1074.4, 1096)]
    pr(id=f'{S}.tempo_lines_l', kind='printed_lines', x=[X(485), X(528)], y_list=seg_y, line_mm=0.3, color='#8f9195')
    pr(id=f'{S}.tempo_lines_r', kind='printed_lines', x=[X(548), X(590)], y_list=seg_y, line_mm=0.3, color='#8f9195')
    pr(id=f'{S}.tempo_centre_line', kind='printed_line', rect=[X(485), my(988) - 0.35, X(590), my(988) + 0.35], color='#b4b6ba')
    pr(id=f'{S}.tempo_minus', kind='printed_text', rect=[X(612) - 1.5, my(880) - 1.2, X(612) + 1.5, my(880) + 1.2], text='\u2212', text_size=2.2, color='#e6e7ea')
    pr(id=f'{S}.tempo_plus', kind='printed_text', rect=[X(612) - 1.5, my(1096) - 1.2, X(612) + 1.5, my(1096) + 1.2], text='+', text_size=2.2, color='#e6e7ea')
    pr(id=f'{S}.tempo_dot', kind='printed_box', rect=[X(468) - 0.45, my(988) - 0.45, X(468) + 0.45, my(988) + 0.45], r=0.45, color='#d6d7da', note='centre-detent dot')

# ------------------------------------------------------------------ mixer
for ch, pxc in ((1, 734.0), (2, 1165.5)):
    xx = mx(pxc)
    rect_key(f'mixer.load_{ch}', 'mixer', f'Load to deck {ch}', '6', pxc, 133.0, 113, 49, 'M', style='framed', light='#e4e5e8', cap_color='#141416',
             cap_text='LOAD', function=f'load the selected track on deck {ch}', note='DJUCED: also opens / closes folders')
    ctl(id=f'mixer.gain_{ch}', section='mixer', type='knob', name=f'Gain, channel {ch}', manual_ref='7', x=xx, y=my(229.5), dia=10.5, skirt_dia=16.0, h=14.8,
        shape='round', style='knob_pointer', angle_deg=8 if ch == 1 else 20, sublabel='GAIN', sublabel_gap_mm=1.7, scale={'ticks': 5, 'gap_mm': 1.3, 'color': '#d6d7da'},
        function='channel gain', conf=CONF_KNOB)
    for band, py, lab in (('high', 369.5, 'HIGH'), ('low', 509.5, 'LOW')):
        ctl(id=f'mixer.eq_{band}_{ch}', section='mixer', type='knob', name=f'EQ {band}, channel {ch}', manual_ref='7', x=mx(pxc - 1 if pxc < 900 else pxc - 0.5),
            y=my(py), dia=11.5, skirt_dia=17.9, h=14.8, shape='round', style='knob_pointer', sublabel=lab, angle_deg=(20 if band == 'low' and ch == 1 else 0), sublabel_gap_mm=1.75 if band == 'high' else 1.6,
            scale={'ticks': 5, 'gap_mm': 1.3, 'color': '#d6d7da'}, function=f'2-band EQ, {band}', conf=CONF_KNOB)
    ctl(id=f'mixer.filter_{ch}', section='mixer', type='knob', name=f'Filter, channel {ch}', manual_ref='7', x=xx, y=my(650.0), dia=15.2, skirt_dia=17.2, h=14.8,
        shape='round', style='knob_pointer top_pointer_only', chrome_top_ring={'inner_dia': 12.4, 'outer_dia': 15.2}, sublabel='FILTER', sublabel_gap_mm=2.0, scale=None,
        top_finish='fine concentric grooves on the black top', function='dual filter: low-pass left, high-pass right',
        note='ribbed black knob (15.2 mm) with a chrome top bevel and a grooved top, on a 17.2 mm collar; three arcs of growing width on each side mark the filter range',
        conf={'pos': 'photo', 'size': 'photo', 'h': 'est', 'tol_mm': {'pos': 0.5, 'size': 0.5, 'h': 1.5}})
    rect_key(f'mixer.pfl_{ch}', 'mixer', f'Headphone cue (PFL), channel {ch}', '8', pxc, 755.5, 113, 48, 'M', style='framed_icon', light=LIT_RED,
             cap_color='#1a0a0c', cap_icon='headphones', function=f'send channel {ch} to the headphones')
    fy0, fy1 = my(851), my(1114)
    ctl(id=f'mixer.fader_{ch}', section='mixer', type='channel_fader', name=f'Volume fader, channel {ch}', manual_ref='9', x=mx(pxc if ch == 1 else 1166.0), y=142.3,
        slot={'x': mx(pxc if ch == 1 else 1166.0), 'y0': fy0, 'y1': fy1, 'w': 3.4}, travel_mm={'v': r2(fy1 - fy0 - 3.4), 'c': 'est'},
        cap={'w': 17.6, 'd': 10.0, 'h': 13.0, 'color': '#1c1c1f', 'finish': 'black cap with flared sides and a light grey index line', 'line_color': '#d9dadd', 'shape': 'flat'},
        scale={'x0': mx(680 if ch == 1 else 1112), 'x1': mx(790 if ch == 1 else 1222), 'y0': my(868), 'y1': my(1095.5), 'ticks': 9, 'color': '#8f9195'},
        h=13.0, shape='slot', style='channel_fader', orientation='vertical', function='channel volume',
        note='cap position as in the partner render (both caps at y 142.3 mm); the drawing shows them elsewhere',
        conf={'pos': 'photo', 'size': 'photo', 'h': 'photo', 'tol_mm': {'pos': 0.5, 'size': 0.6, 'h': 1.0}})
    pr(id=f'mixer.fader_{ch}_ends', kind='printed_lines', x=[mx(680 if ch == 1 else 1112), mx(790 if ch == 1 else 1222)], y_list=[my(868), my(1095.5)], line_mm=0.3, color='#8f9195')
    # EQ bracket and the filter scale arcs
    ex = mx(822 if ch == 1 else 1078)
    pr(id=f'mixer.eq_text_{ch}', kind='printed_text', rect=[ex - 2, my(447) - 1.1, ex + 2, my(447) + 1.1], text='EQ', text_size=1.7, color='#d6d7da')
    pr(id=f'mixer.eq_line_{ch}', kind='printed_lines', x=[ex], y=[my(305), my(434)], line_mm=0.25, color='#8f9195')
    pr(id=f'mixer.eq_line_{ch}b', kind='printed_lines', x=[ex], y=[my(460), my(578)], line_mm=0.25, color='#8f9195')
    for side, arcs in (('l', ((205, 245, 0.35), (160, 195, 0.8), (125, 150, 1.4))), ('r', ((295, 335, 0.35), (345, 380, 0.8), (30, 55, 1.4)))):
        for k, (a0, a1, lw) in enumerate(arcs):
            pr(id=f'mixer.filter_{ch}_arc_{side}{k}', kind='printed_arc', centre=[xx, my(650.0)], r=10.5, from_deg=a0, to_deg=a1, line_mm=lw, color='#e2e3e6')

ctl(id='mixer.browse', section='mixer', type='encoder', name='Browser encoder (push) with illuminated ring', manual_ref='6', x=mx(949.5), y=my(241.5),
    dia=16.5, h=17.0, shape='round', style='encoder_large', sublabel='BROWSER', sublabel_gap_mm=5.3, sublabel_color='#e6e7ea',
    chrome_collar={'inner_dia': 16.5, 'outer_dia': 24.1, 'color': '#c6c8cc'}, lit_ring={'inner_dia': 24.1, 'outer_dia': 30.3, 'color': '#d9d2ff',
    'note': 'multicolour: energy (DJUCED) or beat (Serato); lavender-white in the partner render, red in a retailer photo'},
    top_finish='fine concentric grooves', function='turn: browse the library; push: open / select', shift_fn='DJUCED: back to the library root',
    conf={'pos': 'photo', 'size': 'photo', 'h': 'photo', 'tol_mm': {'pos': 0.5, 'size': 0.6, 'h': 1.5}})
ctl(id='mixer.assist', section='mixer', type='button', name='Assist. / Prep.', manual_ref='6', x=mx(950.0), y=my(369.5), dia=10.1, h=3.0, shape='round',
    style='metal_bezel unlit', bezel_dia=14.2, cap_mark='white list icon (four lines with dots)', sublabel='ASSIST. / PREP.', sublabel_gap_mm=3.8,
    function='DJUCED: show the track suggestions; Serato DJ Lite: add to the Prepare list', conf=CONF_KEY)
for name, py, lab, gap in (('master', 509.5, 'MASTER', 1.6), ('headphones', 649.5, 'HEADPHONES', 2.6)):
    ctl(id=f'mixer.{name}', section='mixer', type='knob', name=f'{name.capitalize()} volume', manual_ref='8', x=mx(949.0), y=my(py), dia=11.5, skirt_dia=17.9, h=14.8,
        shape='round', style='knob_pointer', angle_deg=-70 if name == 'master' else -35, sublabel=lab, sublabel_gap_mm=gap, scale={'ticks': 5, 'gap_mm': 1.3, 'color': '#e6e7ea'},
        function=f'{name} level (hardware)', conf=CONF_KNOB)
rect_key('mixer.master_cue', 'mixer', 'Master to headphones', '8', 950.0, 755.5, 112, 49, 'M', style='key_text', light='#ff3b47', cap_color='#a32631',
         cap_text='MASTER', cap_text_lit=False, function='send the master mix to the headphones', note='whole cap lit red in the render')
rect_key('mixer.beatmatch_guide', 'mixer', 'Beatmatch Guide on / off', '8', 950.0, 852.0, 112, 48, 'M', style='framed', light=SILVER, cap_color='#151517',
         cap_mark='two white triangles pointing at each other', function='light guides for tempo and beat alignment on / off')
xfy = my(1144)
ctl(id='mixer.crossfader', section='mixer', type='crossfader', name='Crossfader', manual_ref='9', x=mx(949.5), y=xfy,
    slot={'y': xfy, 'x0': mx(831), 'x1': mx(1069), 'w': 3.4}, travel_mm={'v': r2(mx(1069) - mx(831) - 3.4), 'c': 'est'},
    cap={'w': 9.4, 'd': 17.4, 'h': 14.5, 'color': '#1c1c1f', 'finish': 'black cap, flared sides, light grey stripe up the face and over the top', 'line_color': '#c9cbcf', 'shape': 'flat'},
    h=14.5, shape='slot', style='crossfader', orientation='horizontal', function='blend decks 1 and 2', note='cap at the centre in the partner render',
    conf={'pos': 'photo', 'size': 'photo', 'h': 'photo', 'tol_mm': {'pos': 0.5, 'size': 0.6, 'h': 1.0}})
pr(id='mixer.xfader_lines', kind='printed_lines', x=[mx(844), mx(950), mx(1056.5)], y=[my(1080), my(1185)], line_mm=0.3, color='#b4b6ba')
pr(id='mixer.beatmatch_text', kind='printed_text', rect=[mx(950) - 8, my(886), mx(950) + 8, my(915)], text=['BEATMATCH', 'GUIDE'], text_size=1.6, color='#e6e7ea')
pr(id='mixer.seam_left', kind='printed_line', rect=[mx(646.5), my(121), mx(650.5), my(1168)], color='#0b0b0c', note='raised rib / groove between the left deck and the mixer (drawn as a double line)')
pr(id='mixer.seam_right', kind='printed_line', rect=[mx(1251.5), my(121), mx(1255.5), my(1168)], color='#0b0b0c')
# brand marks (never drawn)
for bid, rect, note in (
    ('deck_right.model_name', [mx(1548), my(108), mx(1858), my(130)], 'maker model-name print'),
    ('mixer.maker_logo', [mx(870), my(945), mx(1030), my(1062)], 'maker logo under the centre plate'),
    ('mixer.software_logo_1', [mx(668), my(1132), mx(800), my(1178)], 'software-partner logo under fader 1'),
    ('mixer.software_logo_2', [mx(1100), my(1132), mx(1232), my(1178)], 'software-partner logo under fader 2'),
):
    pr(id=bid, kind='brand_mark', rect=rect, note=note + ' (not drawn)')

# ------------------------------------------------------------------ module plate and seams
modules = [
    {'id': 'deck_left', 'rect': [0.0, 0.0, mx(648.5), D], 'color': '#1d1d1f', 'note': 'black textured top, left deck'},
    {'id': 'mixer', 'rect': [mx(648.5), 0.0, mx(1253.5), D], 'color': '#1d1d1f', 'note': 'black mixer area'},
    {'id': 'centre_plate', 'rect': [mx(856.5), my(91), mx(1042.5), my(920.5)], 'color': '#8e9094', 'r': 0.6,
     'note': 'grey (silver-look) centre plate behind browse, assist, master, headphones, MASTER and BEATMATCH GUIDE keys'},
    {'id': 'deck_right', 'rect': [mx(1253.5), 0.0, W, D], 'color': '#1d1d1f', 'note': 'black textured top, right deck (left deck moved 212.13 mm right)'},
]
seams = [
    {'x': mx(648.5), 'y0': my(121), 'y1': my(1168), 'width_mm': 0.8, 'c': 'photo', 'note': 'rib / groove between left deck and mixer'},
    {'x': mx(1253.5), 'y0': my(121), 'y1': my(1168), 'width_mm': 0.8, 'c': 'photo'},
]

# ------------------------------------------------------------------ faces
TOP_Z, FOOT_H = 26.7, 2.1
xr = lambda x: r2(W - x)  # rear view x
front = {'controls': [
    {'id': 'front.phones', 'name': 'Headphones output, 3.5 mm stereo mini-jack', 'type': 'socket', 'manual_ref': '12', 'x': 206.9, 'z': 14.3,
     'dia': 6.2, 'hole_dia': 3.5, 'protrude': 2.2, 'style': 'jack_3_5', 'label': 'headphones icon', 'surface': 'front',
     'conf': {'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 0.6, 'size': 0.6}}, 'src': SRC_F,
     'note': 'protrude includes the outward lean of the front wall at this height (about 1.4 mm)'}],
    'prints': [
        {'kind': 'printed_icon', 'icon': 'headphones', 'x': 195.6, 'z': 14.4, 'size': 3.4, 'color': '#d6d7da'},
        {'kind': 'brand_mark', 'rect_xz': [144.2, 4.8, 172.9, 21.5], 'note': 'maker logo on the front (not drawn)'},
        {'kind': 'printed_line', 'rect_xz': [102.4, 3.0, 103.0, 25.0], 'color': '#0c0c0d', 'note': 'joint between the left and centre front panels'},
        {'kind': 'printed_line', 'rect_xz': [211.7, 3.0, 212.3, 25.0], 'color': '#0c0c0d', 'note': 'joint between the centre and right front panels'}],
    'size_mm': [W, r2(TOP_Z - FOOT_H)], 'wall': 'leans out toward the desk: 2.9 mm further forward at the base than at the top edge (drawing and front photo)'}
rear = {'controls': [
    {'id': 'rear.master_r', 'name': 'Master out R (RCA, red)', 'type': 'socket', 'manual_ref': '10', 'x': 174.64, 'x_rear_view': xr(174.64), 'z': 15.7,
     'dia': 8.4, 'protrude': 4.6, 'style': 'rca_red', 'label': 'R', 'print_label': False, 'surface': 'rear', 'src': SRC_B,
     'conf': {'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 0.6, 'size': 0.6}}},
    {'id': 'rear.master_l', 'name': 'Master out L (RCA, white)', 'type': 'socket', 'manual_ref': '10', 'x': 159.54, 'x_rear_view': xr(159.54), 'z': 15.7,
     'dia': 8.4, 'protrude': 4.6, 'style': 'rca_white', 'label': 'L', 'print_label': False, 'surface': 'rear', 'src': SRC_B,
     'conf': {'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 0.6, 'size': 0.6}}},
    {'id': 'rear.post', 'name': 'Black post between the RCA jacks (purpose not stated in the saved sources)', 'type': 'socket', 'x': 167.34,
     'x_rear_view': xr(167.34), 'z': 15.7, 'dia': 4.2, 'protrude': 2.0, 'style': 'post', 'surface': 'rear', 'src': SRC_B,
     'conf': {'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 0.8, 'size': 0.8}}},
    {'id': 'rear.usb_cable', 'name': 'Fixed braided USB cable (USB-A plug at the far end) in a strain-relief boot', 'type': 'socket', 'manual_ref': '11',
     'x': 99.5, 'x_rear_view': xr(99.5), 'z': 6.5, 'dia': 9.0, 'style': 'cable_boot', 'surface': 'rear', 'src': SRC_B,
     'boot': {'dia': 9.0, 'length_mm': 11.0, 'color': '#141416'}, 'cable': {'dia': 4.0, 'color': 'braided red / black'},
     'conf': {'pos': 'photo', 'size': 'photo', 'tol_mm': {'pos': 1.0, 'size': 1.0}}}],
    'prints': [
        {'kind': 'recess', 'rect_xz_rear_view': [136.8, 2.0, 163.8, 16.6], 'color': '#0d0d0e', 'r': 0.6, 'note': 'recessed well under the RCA jacks'},
        {'kind': 'printed_text', 'text': 'MASTER', 'x': r2(W - 150.1), 'z': 21.4, 'size': 1.7, 'color': '#d6d7da'},
        {'kind': 'printed_text', 'text': 'R', 'x': r2(W - 135.8), 'z': 19.6, 'size': 1.7, 'color': '#d6d7da'},
        {'kind': 'printed_text', 'text': 'L', 'x': r2(W - 164.0), 'z': 19.6, 'size': 1.7, 'color': '#d6d7da'},
        {'kind': 'brand_mark', 'rect_xz_rear_view': [14.3, 9.6, 46.8, 16.7], 'note': 'software-partner logo (not drawn)'},
        {'kind': 'brand_mark', 'rect_xz_rear_view': [84.9, 9.1, 117.2, 18.7], 'note': 'software-partner logo (not drawn)'},
        {'kind': 'brand_mark', 'rect_xz_rear_view': [260.2, 4.1, 288.9, 21.5], 'note': 'maker logo (not drawn)'}],
    'size_mm': [W, r2(TOP_Z - FOOT_H)], 'wall': 'leans out toward the desk by about 1.3 mm'}
left = {'size_mm': [D, r2(TOP_Z - FOOT_H)], 'controls': [],
        'prints': [{'kind': 'brand_mark', 'rect_yz': [70.0, 5.0, 125.0, 22.0], 'c': 'est', 'src': 'raw/photos-official/hercules_img3.jpg', 'note': 'maker logo on the end face (not drawn); place estimated from the 3/4 render'}],
        'note': 'no parts; no straight end view exists. The 3/4 renders show a maker logo and a shallow sculpted recess along the lower part of the end; leans out about 1.3 mm toward the desk'}
right = {'size_mm': [D, r2(TOP_Z - FOOT_H)], 'controls': [],
         'prints': [{'kind': 'brand_mark', 'rect_yz': [70.0, 5.0, 125.0, 22.0], 'c': 'est', 'src': 'raw/photos-official/hercules_zoom-img4.jpg', 'note': 'maker logo on the end face (not drawn)'}],
         'note': left['note']}

# ------------------------------------------------------------------ body
body = {
    'published': {
        'width_mm': {'v': 320, 'c': 'pub', 'src': SRC_P, 'note': '"Body: 12.6 x 7.7 x 1.9\u201c / 320 x 195 x 49 mm"'},
        'depth_mm': [{'v': 195, 'c': 'pub', 'src': SRC_P}, {'v': 196, 'c': '3p', 'src': 'raw/pages/newegg_inpulse-200-mk2.txt', 'note': '"320 x 196 x 49 mm"'}],
        'height_mm': {'v': 49, 'c': 'pub', 'src': SRC_P},
        'weight_kg': [{'v': 0.9, 'c': 'pub', 'src': SRC_P, 'note': '2.0 lb'}, {'v': 1.298, 'c': '3p', 'src': 'raw/pages/mediamarkt-be_inpulse-200-mk2.txt', 'note': 'probably boxed'}],
        'box_mm': {'v': [363, 233, 80], 'c': '3p', 'src': 'raw/pages/idjnow_inpulse-200-mk2.txt', 'note': 'retail box; also Gear4music DK'},
        'conflicts': [
            'Depth: 195 mm (maker, Thomann, bonedo, iDJNow, controllersfordjs), 196 mm (Newegg). Measured: base 193.8 mm on the drawing scaled by 320 mm width, 193.7 mm on the underside photo (body aspect 1.652); top face 189.7 mm. The model uses 189.68 mm for the top face and 193.8 mm for the base.',
            'Height: 49 mm published everywhere. Measured on the square-on front image: top face 26.7 mm above the desk, browse encoder top about 43.7 mm, highest point about 44.6 mm. Nothing on the unit reaches 49 mm; the figure may include packing tolerance or measure another way.',
            'Weight: 0.9 kg (maker and retailers); 1.298 kg (MediaMarkt) is probably the boxed weight.',
        ],
    },
    'measured': {
        'top_face_width_mm': {'v': W, 'c': 'photo', 'src': SRC_Q, 'note': 'outer edge of the top chamfer, x 8-1891.5 px at 5.931 px/mm'},
        'top_face_depth_mm': {'v': D, 'c': 'photo', 'src': SRC_Q, 'note': 'y 81-1206 px'},
        'base_mm': {'v': [320.0, 193.8], 'c': 'photo', 'src': SRC_Q, 'note': 'base outline x 0.5-1899, y 73.5-1223 px; overhangs the top edge 1.26 mm left, right and rear and 2.87 mm at the front'},
        'top_face_above_desk_mm': {'v': TOP_Z, 'c': 'photo', 'src': SRC_F, 'note': 'square-on front image at 21.15 px/mm: desk 2166 px, top edge 1601 px'},
        'body_height_mm': {'v': 24.6, 'c': 'photo', 'src': SRC_F},
        'foot_height_mm': {'v': FOOT_H, 'c': 'photo', 'src': SRC_F},
        'top_chamfer_mm': {'v': {'front': 1.2, 'rear': 1.6, 'sides': 1.77, 'height_front': 1.1, 'height_rear': 1.8}, 'c': 'photo', 'src': SRC_Q + '; ' + SRC_F + '; ' + SRC_B},
        'wall_lean_mm': {'v': {'sides': 1.26, 'rear': 1.26, 'front': 2.87}, 'c': 'photo', 'src': SRC_Q + '; ' + SRC_F,
                         'note': 'walls lean out toward the desk (front face 6697 px wide at the top, 6767 px at the bottom in the front image). Recorded here rather than as wall_draft_mm, which only insets; model/extra.js draws the shell.'},
        'tallest_part_above_top_mm': {'v': 17.0, 'c': 'photo', 'src': SRC_F + '; ' + SRC_B, 'note': 'browse encoder (16.2-17.9); knobs 14.4-15.7, crossfader cap 14.5, channel caps 13.0, tempo caps 11.2, jogs 11.1'},
        'scale_checks': [
            'Drawing scale: base outline 1898.5 px = 320 mm published width -> 5.931 px/mm. Base depth then 193.8 mm; underside photo aspect gives 193.7 mm (published 195).',
            'Partner top render (serato_top-down-flat-xl, 1800 x 1200): top chamfer box 1572.5 x 941 px, aspect 1.671 against 1.674 on the drawing (0.2 %).',
            'Jog cone base 88.7 mm (drawing) / 88.6 mm (render) against 90 mm (third parties, 3p).',
            'Pads 21.1 mm square at 24.6 mm pitch; deck spacing / pad pitch = 8.59 on the drawing and 8.63 +- 0.03 on six other top views.',
            'Left deck: the left edge to pad 1 distance is 40.0-40.2 mm on the render and three real top photos against 40.8 mm on the drawing; the right deck agrees within 0.25 mm. The left deck is moved 0.7 mm left of the drawing.',
            'Faces: square-on front and rear images (8940 px) scaled by the body width; heights within about +-0.5 mm.',
        ],
    },
    'silhouette_top': {'shape': 'rectangle with small rounded corners and chamfered top edges', 'corner_radius_mm': {'v': 2.0, 'c': 'est', 'src': SRC_Q},
                       'outline_mm': [[0, 0], [W, 0], [W, D], [0, D]]},
    'modules': modules,
    'seams': seams,
    'feet': {'count': 4, 'shape': 'round rubber feet', 'diameter_mm': {'v': 12.1, 'c': 'photo', 'src': SRC_U}, 'height_mm': {'v': FOOT_H, 'c': 'photo', 'src': SRC_F},
             'centres_mm': [{'x': 21.3, 'y': 18.2}, {'x': r2(W - 21.3), 'y': 18.2}, {'x': 21.3, 'y': 168.1}, {'x': r2(W - 21.3), 'y': 168.1}],
             'conf': {'pos': 'photo', 'tol_mm': {'pos': 2.0}}, 'src': SRC_U, 'note': 'underside photo (shown mirrored); base-frame centres (23.0, 19.3), (297.7, 19.7), (22.1, 169.6), (298.1, 169.2) less the 1.26 mm overhang, averaged left / right'},
    'underside': {
        'screws': {'v': 10, 'c': 'photo', 'src': SRC_U, 'note': 'about 10 screw holes'},
        'label': {'text': ['Model No: DJControl Inpulse 200 MK2', 'Guillemot Corporation', 'Made in China', 'Power 5V \u2393 0.5A', 'FC, CE, UKCA and NOM marks'],
                  'rect_mm': [119.4, 37.3, 198.2, 85.8], 'c': 'photo', 'src': SRC_U},
        'finish': 'black plastic'},
    'cable': {'v': 'fixed braided USB cable, red and black, USB-A plug', 'c': 'pub', 'src': SRC_P + '; ' + SRC_M + '#page=26', 'note': '"Braided USB cable attached to the controller"; length not published'},
    'top_plate_finish': 'matte black textured plastic; grey centre plate; dark recessed jog wells and tempo panels',
    'engine': {
        'body_color': '#1b1b1d', 'face_color': '#1b1b1d', 'top_color': '#1d1d1f', 'legend_color': '#e6e7ea', 'legend_dim_color': '#8f9195',
        'top_roughness': 0.8, 'body_roughness': 0.7, 'skip_face_prints': True,
        'note': 'engine hints only; model/extra.js replaces the box with the leaning shell and the chamfered top, and draws the face prints on the leaning walls'},
}

materials = [
    {'part': 'chassis', 'material': {'v': 'plastic', 'c': 'est', 'src': SRC_T}, 'finish': 'matte black, fine texture', 'color': '#1b1b1d'},
    {'part': 'centre plate', 'material': {'v': 'plastic or painted plate, grey', 'c': 'est', 'src': SRC_T}, 'finish': 'satin grey (silver look in the renders)', 'color': '#a4a6aa'},
    {'part': 'knobs', 'material': {'v': 'plastic', 'c': 'est', 'src': SRC_F}, 'finish': 'black, ribbed sides, white pointer line', 'color': '#18181a'},
    {'part': 'filter knobs', 'material': {'v': 'plastic with a chrome ring', 'c': 'photo', 'src': SRC_R}, 'finish': 'black grooved top, chrome ring', 'color': '#18181a'},
    {'part': 'keys', 'material': {'v': 'rubber-feel plastic, backlit legends', 'c': 'est', 'src': SRC_R}, 'finish': 'dark caps; SHIFT light grey; lit frames on SYNC / CUE / PLAY / loop keys', 'color': '#1c1c1f'},
    {'part': 'pads', 'material': {'v': 'rubber, backlit', 'c': '3p', 'src': 'raw/pages/bonedo_test_djlearning-kit-mk2_inpulse-200-mk2.txt', 'note': '"verbesserte Gummipads"'},
     'finish': 'light grey unlit, pink-red lit in the renders', 'color': '#ff6f6a'},
    {'part': 'jog', 'material': {'v': 'plastic, touch-sensitive top', 'c': 'pub', 'src': SRC_M + '#page=14'}, 'finish': 'black grooved top, grey rim, faceted cone', 'color': '#151517'},
    {'part': 'fader caps', 'material': {'v': 'plastic', 'c': 'est', 'src': SRC_F}, 'finish': 'black, light grey index line', 'color': '#1c1c1f'},
    {'part': 'USB cable', 'material': {'v': 'braided textile sleeve', 'c': 'pub', 'src': SRC_P}, 'finish': 'red and black weave', 'color': '#b8282c'},
]

specs = {
    'release': [{'v': '2023-03-28 (announced)', 'c': 'pub', 'src': SRC_PR}],
    'price': [{'v': 'USD 129.99 / EUR 119.99 / GBP 99.99 / CAD 189.99 (launch)', 'c': 'pub', 'src': SRC_PR},
              {'v': 'USD 139.99 (product page when saved)', 'c': 'pub', 'src': 'raw/pages/hercules_product-page_en-us.txt'}],
    'software': [{'v': 'DJUCED and Serato DJ Lite (licences included)', 'c': 'pub', 'src': SRC_P},
                 {'v': 'Serato DJ Pro (paid upgrade), VirtualDJ mapping', 'c': '3p', 'src': 'raw/pages/virtualdj_inpulse200mk2.txt'}],
    'decks': 2, 'channels': 2,
    'pads': {'v': '2 x 4 pads, 4 modes (Hot Cue, Stems, FX, Sampler)', 'c': 'pub', 'src': SRC_P, 'note': '21.1 mm square, measured'},
    'jog': {'touch': 'touch-sensitive top and ring', 'diameter_mm': [
        {'v': 90, 'c': '3p', 'src': 'raw/pages/thomann-gb_wayback_20240723.txt', 'note': '"90 mm jog wheel per deck"; also iDJNow "3.5\\" / 90 mm"'},
        {'v': 88.7, 'c': 'photo', 'src': SRC_Q, 'note': 'cone base; top edge 78.1 mm; well 95.9 mm'}]},
    'eq': {'v': '2-band (high, low) plus filter per channel', 'c': 'pub', 'src': SRC_M + '#page=20'},
    'faders': {'channel_slot_mm': {'v': r2(my(1114) - my(851)), 'c': 'photo', 'src': SRC_Q, 'note': 'slot length; travel about 41 mm'},
               'crossfader_slot_mm': {'v': r2(mx(1069) - mx(831)), 'c': 'photo', 'src': SRC_Q},
               'tempo_slot_mm': {'v': r2(my(1112) - my(864)), 'c': 'photo', 'src': SRC_Q}},
    'light_guides': {'v': 'Beatmatch Guide: four red arrows per deck (two by the tempo fader, two under the jog) and a green centre-tempo LED', 'c': 'pub', 'src': SRC_M + '#page=22'},
    'audio': {'resolution': {'v': '24 bit / 44.1 kHz', 'c': 'pub', 'src': SRC_M + '#page=6'},
              'outputs': [{'v': 'master: 2 x RCA, 5 dBu max @ 1 kOhm, THD+N < 0.01 %', 'c': 'pub', 'src': SRC_M + '#page=6'},
                          {'v': 'headphones: 3.5 mm stereo mini-jack, 5 dBu for 32 Ohm, THD+N < 0.017 %', 'c': 'pub', 'src': SRC_M + '#page=6'}],
              'inputs': []},
    'power': {'v': 'USB bus power, 5 V 0.5 A', 'c': 'photo', 'src': SRC_U, 'note': 'underside label'},
    'counts': {'v': '2 jogs, 8 pads, 25 keys (assist included), 10 knobs, 1 push encoder, 5 faders', 'c': 'photo', 'src': SRC_Q, 'note': 'counted in this dossier'},
    'box_contents': [{'v': 'controller with attached cable, stickers, warranty flyer', 'c': 'pub', 'src': SRC_M + '#page=5'},
                     {'v': 'manual and warranty leaflet, DJUCED and Serato DJ Lite licences', 'c': 'pub', 'src': SRC_P}],
}

io = [
    {'panel': 'rear', 'id': 'rear.master_r', 'type': 'rca_red', 'role': 'Master out R (RCA)', 'count': 1},
    {'panel': 'rear', 'id': 'rear.master_l', 'type': 'rca_white', 'role': 'Master out L (RCA)', 'count': 1},
    {'panel': 'rear', 'id': 'rear.usb_cable', 'type': 'usb_cable', 'role': 'fixed USB 2.0 cable to the computer (data and power)', 'count': 1},
    {'panel': 'front', 'id': 'front.phones', 'type': 'jack_3_5', 'role': 'Headphones out, 3.5 mm stereo mini-jack', 'count': 1},
]

internals = {'known': ['USB-MIDI controller with a built-in audio interface, 24 bit / 44.1 kHz, master 2 x RCA and 3.5 mm headphones (manual p.6).',
                       'Bus powered, 5 V 0.5 A (underside label).', 'Fixed braided USB cable (maker).'],
             'not_known': ['board layout and chip set', 'fader, pot and encoder parts', 'jog sensor design'],
             'note': 'No teardown, service manual or FCC internal photos were found (raw/NOT-FOUND.md); the internals/ folder holds video thumbnails only.'}

refs, links = [], []
for s in SOURCES:
    (refs if s.get('file') else links).append(s)

dossier = {
    'schema_version': '1.1', 'id': 'djcontrol-inpulse-200-mk2', 'generated': datetime.date.today().isoformat(),
    'identity': {'brand': 'Hercules', 'model': 'DJControl Inpulse 200 MK2', 'maker': {'v': 'Guillemot Corporation (Hercules brand), France', 'c': 'photo', 'src': SRC_U, 'note': 'underside label'},
                 'category': 'controller', 'decks': 2, 'mixer_channels': 2, 'year_released': {'v': 2023, 'c': 'pub', 'src': SRC_PR}, 'item_no': None,
                 'naming': 'Show as "in the style of a compact 2-channel DJ controller"; never as the maker\'s or as affiliated.',
                 'variants': [
                     {'name': 'DJLearning Kit MK2', 'c': '3p', 'src': 'raw/pages/bonedo_test_djlearning-kit-mk2_inpulse-200-mk2.txt',
                      'differs': 'bundle: the same controller with DJMonitor 32 speakers and HDP DJ45 headphones; no change to the controller'},
                     {'name': 'DJControl Inpulse 200 (MK1, 2018)', 'c': 'pub', 'src': 'raw/manuals/fullcompass_HerculesDJControlInpulse200_datasheet_MK1-2018.pdf',
                      'differs': 'earlier model, not a variant: different top layout (loop / mode keys), no stems mode; not measured here'}],
                 'variants_note': 'Black only; no colour editions found. The MK2 is the only version modelled; the MK1 has its own layout.',
                 'sibling': 'Inpulse 300 MK2 / 500 / T7 (larger units of the same family)'},
    'coordinate_system': {'units': 'mm', 'top': 'origin at the rear-left corner of the top face seen from above (outer edge of the top chamfer), DJ at the bottom; x right, y toward the DJ',
                          'front': 'x as on top, z up from the desk', 'rear': 'x in the unit frame; x_rear_view from the viewer\'s left; z up from the desk',
                          'left_panel': 'y as on top, z up from the desk', 'right_panel': 'y as on top, z up from the desk',
                          'heights': f'h is height above the top face; the top face is {TOP_Z} mm above the desk',
                          'note': 'Master RCA and the fixed USB cable are on the rear; the headphone jack is on the front.'},
    'confidence_tags': {'pub': 'stated by the maker', '3p': 'stated by a third party (saved page text in raw/pages/)',
                        'drw': 'measured on a vector drawing (none exists for this unit)',
                        'photo': 'measured on the partner quick-start top line drawing (orthographic raster) scaled by the published 320 mm width, or on square-on maker images and retailer photos scaled the same way',
                        'est': 'estimate', 'mem': 'model memory, not checked'},
    'body': body, 'materials': materials, 'specs': specs, 'io': io,
    'top_panel': {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': prints,
                  'print_source': 'legends are our own text drawn from the dossier; brand_mark zones are left blank'},
    'left_panel': left, 'right_panel': right, 'front_panel': front, 'rear_panel': rear,
    'internals': internals,
    'models_3d': {'exact': None, 'nearest': [], 'searched': ['not searched in this run (download run notes: none found)'], 'technique_refs': 'see /mnt/project-files/gear-builder/refs3d/TECHNIQUES.md'},
    'reference_files': refs, 'reference_links': links,
    'gaps': [
        'No vector drawing: the partner quick-start line drawing is a raster; positions are good to about +-0.5 mm.',
        'No straight end (left / right) views; the ends are taken as plain.',
        'Heights come from square-on maker front / rear images (about +-0.5 mm); key and pad heights are estimates.',
        'Height 49 mm (published) is not reached by anything measured (about 44.6 mm overall).',
        'Fader travel is not published; slot lengths are measured.',
        'The purpose of the black post between the RCA jacks is not stated.',
        'USB cable length is not published.',
        'Lit colours follow the maker renders (pads pink-red, browse ring lavender); the browse ring is multicolour and the unpowered unit shows light grey pads.',
    ],
}
json.dump(dossier, open(J('dossier.json'), 'w'), indent=1, ensure_ascii=False)
print('controls', len(controls), 'prints', len(prints), 'W', W, 'D', D)
