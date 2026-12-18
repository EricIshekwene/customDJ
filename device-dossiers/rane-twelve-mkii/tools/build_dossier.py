"""Build the motorised 12-inch turntable controller dossier.json (device id rane-twelve-mkii) from values measured on the
maker's to-scale vector drawings (User Guide v1.1: page 6 top panel, page 8 bottom panel recess), checked against the maker's
straight-down top render (zZounds copy, 2239 x 2501), the maker elevations and real photos.

usage: python3 -I tools/build_dossier.py <raw/sources.json> <out dossier.json>

Measuring (all with our own scripts in tools/: p6_list.py, p6_shapes.py, clean_p6.py, contours.py, mm_images.py, screws.py):
  top  p6: body outline x 204.093 .. 361.133 pt = 368 mm (published width) -> K = 2.34335 mm/pt; origin (204.093, 200.213) pt.
           The drawn body is then 410.1 mm deep (published 413 mm, 0.7 % more; the zZounds top render gives 410.8 mm).
  p8 (bottom panel recess): body edges x 39.51 .. 356.19 pt = 368 mm -> 1.16206 mm/pt; the view is from below, so
           unit x = 368 - (x_pt - 39.51) * 1.16206.
Checks: platter 333.1 mm against the published 332 mm (0.3 %); control disc 299.2 mm against 12 in (304.8 mm nominal,
manual "12\" (30.5 cm)"; an LP is 301.6 mm); centre strobe row 180 dots = 33 1/3 rpm at 50 Hz; platter centre on x = 184.0 = 368 / 2.
"""
import json, sys, datetime, os

MAN = 'raw/manuals/twelve-mkii-user-guide-v1.1.pdf'
M3, M4, M6, M7, M8, M34 = (MAN + '#page=%d' % p for p in (3, 4, 6, 7, 8, 34))
TOPR = 'raw/photos-retailer/zzounds-top-down-HiRes-2239.jpg'
FRONTR = 'raw/photos-retailer/zzounds-side-front-HiRes-3737.jpg'
RIGHTR = 'raw/photos-retailer/zzounds-side-right-HiRes-4173.jpg'
PRESS_PITCH = 'raw/photos-official/press-detail-pitch-fader-via-crossfader.jpg'
PRESS_STRIP = 'raw/photos-official/press-detail-left-strip-oled-via-crossfader.jpg'
PRESS_RECESS = 'raw/photos-official/press-detail-rear-recess-io-via-crossfader.jpg'
HERO = 'raw/photos-official/rane-com-angle-hero-d2da30.webp'
GC_LEFT = 'raw/photos-retailer/guitarcenter-L77468-04-2000.jpg'
PAGE = 'raw/pages/rane-com-twelve-mkii-product-page.txt'
BONEDO = 'raw/pages/review-bonedo-twelve-mk2-test.txt'
XFDR = 'raw/pages/review-crossfader-twelve-mk2.txt'
DJTT = 'raw/pages/review-djtechtools-twelve-mkii-seventy-two-mkii.txt'
PARTS = 'raw/pages/internals-instrumentalparts-twelve-mkii-and-twelve-parts.txt'
GC = 'raw/pages/retailer-guitarcenter.txt'
SIB_PAGE = 'raw/pages/sibling-twelve/rane-com-twelve-original-product-page.txt'
W, D = 368.0, 410.1
FOOT = 20.0          # feet height = underside of the chassis above the desk
TOPZ = 87.5          # top face above the desk
PC = (184.02, 227.97)  # platter centre

LEG = '#d9dcdf'      # white legends
PLATE = '#2e3134'    # dark anodised top plate
BLACK = '#0c0c0d'


def V(v, c, src=None, note=None):
    d = {'v': v, 'c': c, 'src': src}
    if note:
        d['note'] = note
    return d


def conf(pos='drw', size='drw', h='est', tp=0.3, ts=0.3, th=1.0):
    return {'pos': pos, 'size': size, 'h': h, 'tol_mm': {'pos': tp, 'size': ts, 'h': th}}


controls, prints, wells = [], [], []


def add(**c):
    c.setdefault('surface', 'top'); c.setdefault('conf', conf()); c.setdefault('src', M6)
    c = {k: v for k, v in c.items() if v is not None}
    controls.append(c); return c


def pr(**p):
    p = {k: v for k, v in p.items() if v is not None}
    prints.append(p); return p


def key(cid, section, name, ref, x, y, w=11.45, d=11.45, light='#9adcfe', sub=None, fn=None, hole=None, face=None, h=2.0, gap=4.95, **kw):
    """square silicone key in a panel opening; legend printed below it"""
    return add(id=cid, section=section, type='button', name=name, manual_ref=ref, x=round(x, 2), y=round(y, 2), w=w, d=d, h=h,
               hole=hole or {'w': 12.35, 'd': 12.35}, face=face or {'w': 10.1, 'd': 10.3}, corner_r=1.2, shape='rounded_rect', style='lit_full',
               light=light, sublabel=sub, sublabel_gap_mm=gap if sub else None, legend_mm=2.45, function=fn,
               conf=conf(h='photo', th=0.8), **kw)


# =====================================================================================================
# strip section: touch strip, cue mode, DVS mode, deck select, OLED  (rear-left)
# =====================================================================================================
s = 'strip'
STRIP_LEDS = ['#f28bdc', '#c58cf2', '#7fe2f2', '#f070c8', '#f2e27a', '#cdf27a', '#8ef27a', '#74c8fa']  # lit in the maker top render
add(id='strip.touch_strip', section=s, type='touch_strip', name='Touch strip (pressure-sensitive: needle drop / hot cues)', manual_ref='13',
    x=103.17, y=34.83, w=132.5, d=23.15, h=0.6, shape='rect', style='fsr_strip', light='multi-colour (software hot-cue colours); white in needle-drop mode',
    surface_color='#3b3e42',
    leds={'count': 8, 'x0': 47.05, 'pitch': 16.04, 'y': 28.2, 'w': 8.6, 'd': 1.4, 'colors': STRIP_LEDS,
          'note': 'eight LED bars along the rear edge of the strip, one per hot-cue section (drw positions, render colours)'},
    ticks={'x0': 55.1, 'pitch': 16.04, 'count': 7, 'rows_y': [29.1, 40.55], 'w': 1.45, 'd': 4.1, 'outer': {'w': 2.9, 'd': 5.6}, 'color': '#c9ccd0',
           'note': 'rounded section dividers between the LED bars, two rows (drw)'},
    bezel={'rect': [33.85, 20.2, 172.5, 49.45], 'r': 4.5, 'h': 1.2, 'color': '#0b0b0c'},
    function='Needle Drop mode: the strip is the whole track, touch to jump; Hot Cue mode: set and trigger hot cues; replaces the tone arm',
    notes='parts list: FSR strip OTMAS130-B10K in holder PT1204406', conf=conf(h='est', th=0.8))
key('strip.cue_mode', s, 'Cue Mode (Needle Drop / Hot Cue)', '14', 21.62, 35.12, sub='CUE MODE',
    fn='toggle the touch strip between Needle Drop (dim) and Hot Cue (bright)', shift_fn='hold + touch a strip section: delete that hot cue')
key('strip.dvs_mode', s, 'DVS Mode (hold)', '15', 21.62, 64.17, sub='HOLD FOR',
    fn='hold to change the timecode output (shown in the OLED below), tap to show the active mode')
pr(id='strip.dvs_mode_text2', kind='printed_text', rect=[11.6, 77.2, 31.6, 80.2], text='DVS MODE', color=LEG, text_size=2.25,
   note='second line of the HOLD FOR / DVS MODE legend')
pr(id='strip.deck_group', kind='printed_fill', rect=[35.3, 55.95, 107.43, 72.35], r=2.0, color='#3a3d41',
   note='lighter grey group plate behind DECK 1-4 (render; the drawing shows the same plate round the pitch range keys)', c='photo', src=TOPR)
for i, xx in enumerate((44.50, 62.43, 80.34, 98.23)):
    key(f'strip.deck_{i+1}', s, f'Deck Select {i+1}', '16', xx, 64.15, light='#5ffe88', sub=f'DECK {i+1}',
        fn=f'control software deck {i+1} (flashing: available, lit: in use, dim: available on another unit)', shift_fn='hold 2 s: unselect the deck')
add(id='strip.oled', section=s, type='display', name='OLED display (BPM, DVS / control mode)', manual_ref='15', x=33.05, y=94.78, w=37.9, d=24.95,
    screen={'x': 33.08, 'y': 93.78, 'w': 27.35, 'd': 10.65}, oleds=[{'x': 33.08, 'y': 93.78, 'w': 22.15, 'd': 5.45}], style='oled', accent='#e8eef5',
    h=1.0, housing={'w': 37.9, 'd': 24.95, 'inner': {'w': 35.05, 'd': 22.05}, 'color': '#0a0a0b', 'finish': 'black gloss'},
    function='shows the loaded track BPM to two decimals; shows the timecode / control mode while DVS Mode is held', conf=conf(h='est', th=0.8))
pr(id='strip.partner_logo', kind='brand_mark', rect=[18.7, 112.75, 47.45, 119.6], note='software partner logo under the OLED; leave blank')

# =====================================================================================================
# pitch section (rear-right): fader, takeover LEDs, range keys
# =====================================================================================================
s = 'pitch'
add(id='pitch.fader', section=s, type='pitch_fader', name='Pitch fader (horizontal, about 100 mm)', manual_ref='11', x=264.75, y=34.83,
    slot={'y': 34.83, 'x0': 209.8, 'x1': 319.7, 'w': 2.8}, travel_mm=100, travel_note='est: printed scale 215.1 to 314.5 mm = 99.4 mm (drw); slot 109.9 mm',
    cap={'w': 20.0, 'd': 17.9, 'h': 11.0, 'color': '#d5d8db', 'finish': 'chrome', 'shape': 'twin_lobe',
         'detail': 'two rounded chrome lobes (6.4 mm) either side of a central fin (7.3 mm) with a centre line (drw); about 11 mm tall (zZounds right elevation)'},
    bezel={'rect': [196.0, 20.2, 333.5, 49.4], 'r': 4.5, 'h': 1.2, 'color': '#0b0b0c'}, surface_color='#2a2c30',
    h=11.0, shape='slot', style='pitch_horizontal', orientation='horizontal', centre_detent=None,
    function='tempo; minus to the left, plus to the right; range set by the Pitch Range keys',
    notes='parts list: slide knob PT0710631203; pitch calibration procedure in the maker support article',
    conf=conf(pos='drw', size='drw', h='photo', th=1.5))
pr(id='pitch.fader_surface', kind='printed_fill', rect=[199.07, 23.26, 330.43, 46.34], r=2.6, color='#2a2c30',
   note='dark grey floor inside the raised black fader bezel (bezel drawn by model/extra.js)')
pr(id='pitch.strip_surface', kind='printed_fill', rect=[36.92, 23.26, 169.42, 46.41], r=2.6, color='#3b3e42',
   note='touch strip surface inside the raised black bezel')
pr(id='pitch.scale_ticks', kind='printed_lines', x=[round(215.06 + 9.95 * k, 2) for k in range(11) if k != 5], y=[14.0, 16.4], line_mm=0.55, color=LEG,
   note='10 ticks every 9.95 mm, the centre one replaced by the zero LED (drw)')
pr(id='pitch.minus', kind='printed_text', rect=[197.2, 7.9, 201.2, 11.0], text='–', color=LEG, text_size=2.4)
pr(id='pitch.zero', kind='printed_text', rect=[262.8, 7.9, 266.8, 11.0], text='0', color=LEG, text_size=2.3)
pr(id='pitch.plus', kind='printed_text', rect=[328.3, 7.9, 332.3, 11.0], text='+', color=LEG, text_size=2.4)
add(id='pitch.zero_led', section=s, type='led_meter', name='Pitch zero indicator', manual_ref='11', x=264.8, y=15.15, w=1.85, d=4.8,
    leds={'count': 1, 'pitch': 1, 'y0': 15.15, 'shape': 'rect', 'w': 1.85, 'd': 4.8, 'colors': ['#eef2f5'], 'lit': 1}, style='led_single',
    orientation='vertical', function='lit when the pitch fader is at 0 %', conf=conf(h='est', th=0.3))
for nm, xx, arrow in (('takeover_left', 198.7, 'left'), ('takeover_right', 330.8, 'right')):
    add(id=f'pitch.{nm}', section=s, type='led_meter', name=f'Takeover LED ({arrow})', manual_ref='12', x=xx, y=15.12, w=5.4, d=6.15,
        leds={'count': 1, 'pitch': 1, 'y0': 15.12, 'shape': 'rect', 'w': 1.0, 'd': 1.0, 'colors': ['#e8ecef'], 'lit': 0}, style='led_triangle_outline',
        orientation='vertical', arrow=arrow,
        function='lit after a deck change until the pitch fader is moved in the arrow direction to the software pitch', conf=conf(h='est', th=0.3))
pr(id='pitch.range_group', kind='printed_fill', rect=[279.35, 55.95, 331.75, 72.35], r=2.0, color='#3a3d41',
   note='raised grey group plate behind the pitch range keys (drw outline, render colour)')
pr(id='pitch.range_title', kind='printed_text', rect=[285.0, 51.7, 326.1, 54.7], text='PITCH RANGE SELECT', color=LEG, text_size=2.25)
for i, (xx, lab) in enumerate(((287.65, '8%'), (305.55, '16%'), (323.45, '50%'))):
    key(f'pitch.range_{lab[:-1]}', s, f'Pitch Range ±{lab}', '10', xx, 64.15, light='#94e1fe', sub=lab, fn=f'pitch fader range ±{lab}')

# =====================================================================================================
# browse column (right)
# =====================================================================================================
s = 'browse'
key('browse.back', s, 'Back', '9', 343.35, 64.15, d=6.4, hole={'w': 12.3, 'd': 7.25}, face={'w': 10.1, 'd': 5.15}, light='#e0d8dc', sub='BACK',
    gap=5.05, fn='view the previous screen in the software')
add(id='browse.scroll_load', section=s, type='encoder', name='Scroll / Load (push encoder)', manual_ref='8', x=343.33, y=88.03, dia=11.0, skirt_dia=12.15,
    top_dia=6.6, h=12.0, shape='round', style='encoder fluted', sublabel='SCROLL / LOAD', sublabel_gap_mm=4.6, legend_mm=2.45,
    function='turn: browse lists; push: select / load the track; double-push: instant doubles', conf=conf(h='photo', th=3.0))
key('browse.instant_doubles', s, 'Instant Doubles', '7', 343.33, 111.9, d=6.4, hole={'w': 12.3, 'd': 7.25}, face={'w': 10.1, 'd': 5.15}, light='#5bfd82',
    sub='INSTANT', gap=4.9, fn='load the track playing on the other deck to this deck')
pr(id='browse.instant_doubles_text2', kind='printed_text', rect=[333.3, 122.5, 353.3, 125.5], text='DOUBLES', color=LEG, text_size=2.25)

# =====================================================================================================
# platter
# =====================================================================================================
s = 'platter'
ROWS = [{'r': 161.25, 'dot_dia': 2.44, 'count': 186, 'phase': 0.0}, {'r': 158.0, 'dot_dia': 3.73, 'count': 180, 'phase': 0.0},
        {'r': 155.0, 'dot_dia': 2.47, 'count': 174, 'phase': 0.0}, {'r': 152.0, 'dot_dia': 2.46, 'count': 168, 'phase': 0.0}]
add(id='platter.platter', section=s, type='jog_wheel', name='Motorised 12-inch platter with control disc (quartz direct drive)', manual_ref='1 2 3',
    x=PC[0], y=PC[1], dia=333.1, top_dia=299.19, vinyl_dia=299.19, h=11.6, shape='round', style='platter',
    platter_color='#17181a', slipmat_color='#121213', label_color='#08090a', strobe_dots=True,
    platter={'outer_dia': 333.1,
             'lip': {'r0': 163.1, 'r1': 166.55, 'h': 1.6, 'color': '#c9cdd2', 'finish': 'chrome'},
             'strobe_band': {'r_bottom': 163.1, 'r_top': 150.3, 'h0': 1.6, 'h1': 9.6, 'color': '#18191b', 'rows': ROWS, 'dot_color': '#c9ccd0',
                             'note': 'conical band rising inward with four rows of silver strobe dots (drw radii and dot sizes; dots per turn from the gaps in the drawing: 186 / 180 / 174 / 168; 180 = 33 1/3 rpm at 50 Hz, the others offsets)'},
             'deck_h': 8.0,
             'slipmat': {'dia': 299.2, 'h': 1.2, 'color': '#121213'},
             'control_disc': {'dia': 299.19, 'thickness': 2.4, 'groove_r0': 61.0, 'groove_r1': 143.5, 'groove_pitch': 2.82, 'color': '#08090a',
                              'cue_stripe': {'r0': 67.6, 'r1': 149.1, 'w': 6.66, 'angle_deg': 0, 'color': '#d4d5d6', 'note': 'round inner end (drw)'},
                              'holes': 'three 6 mm holes for the quick-release adapter (manual)', 'logos': 'two logos in the label area (brand_mark, not drawn)',
                              'material': 'black acrylic'},
             'puck': {'dia': 37.79, 'top_dia': 33.81, 'h': 10.0, 'color': '#1c1d1f', 'button': {'w': 5.0, 'd': 2.6, 'angle_deg': 180}},
             'spindle': {'dia': 7.2, 'top_above_panel': 33.5, 'color': 'chrome'}},
    heights={'lip_top': 1.6, 'band_top': 9.6, 'slipmat_top': 9.2, 'disc_top': 11.6, 'puck_top': 21.6, 'spindle_tip': 33.5,
             'note': 'lip, band and disc from the zZounds front elevation (10.13 px/mm; front edge of the platter, about 1 mm); puck top and spindle tip from the solved cameras of the Guitar Center 3/4 render and the Thomann real photo (both 33-34 mm for the tip, about 1.5 mm); the elevation read 25.5 mm for the tip because of its perspective'},
    function='motorised direct-drive platter; the control disc rides on a slipmat and is read at 3,600 ticks per turn',
    notes='Engine platter replaced in model/extra.js by a detailed one (chrome lip, conical dotted band, slipmat, grooved disc with cue stripe, quick-release puck, spindle).',
    conf=conf(pos='drw', size='drw', h='photo', th=1.0))
pr(id='platter.gap', kind='recess_ring', centre=list(PC), r0=166.55, r1=167.6, color='#060607', note='gap between platter and top plate')
pr(id='platter.chamfer', kind='recess_ring', centre=list(PC), r0=167.6, r1=169.08, color='#4a4f55',
   note='light chamfer round the platter opening in the top plate (outer edge 338.16 mm, drw)')
pr(id='platter.disc_logo_left', kind='brand_mark', rect=[117.07, 221.0, 152.25, 234.0], note='maker logo on the control disc label; leave blank')
pr(id='platter.disc_logo_right', kind='brand_mark', rect=[212.36, 221.0, 247.09, 234.0], note='software partner logo on the control disc label; leave blank')
pr(id='platter.marker_12', kind='printed_box', rect=[182.45, 46.28, 185.5, 55.24], r=1.5, color='#eef2f4',
   note='white position indicator at 12 o\'clock for lining up the cue stripe (We Are Crossfader review; drw)')
pr(id='platter.marker_2', kind='printed_box', rect=[315.6, 112.68, 323.6, 115.73], r=1.5, color='#eef2f4', rot_deg=-40.0,
   note='white position indicator at about 2 o\'clock, radial from the platter centre (r 177 mm); drawn rotated -40 deg')

# =====================================================================================================
# transport (front-right)
# =====================================================================================================
s = 'transport'
add(id='transport.rpm_45', section=s, type='button', name='45 RPM', manual_ref='6', x=341.62, y=325.85, w=17.55, d=7.7, h=2.0,
    hole={'w': 18.4, 'd': 8.55}, corner_r=0.8, shape='rounded_rect', style='framed', cap_text='45 RPM', light='#9a9da1',
    function='platter speed 45 rpm (lit when selected)', notes='unlit (grey frame) in the maker render', conf=conf(h='photo', th=0.8))
add(id='transport.rpm_33', section=s, type='button', name='33 RPM', manual_ref='6', x=341.62, y=344.75, w=17.55, d=7.7, h=2.0,
    hole={'w': 18.4, 'd': 8.55}, corner_r=0.8, shape='rounded_rect', style='framed', cap_text='33 RPM', light='#3aa6f2',
    function='platter speed 33 1/3 rpm (lit when selected)', notes='lit blue frame and legend in the maker render', conf=conf(h='photo', th=0.8))
add(id='transport.start_stop', section=s, type='button', name='Start / Stop', manual_ref='5', x=335.07, y=381.85, w=32.65, d=32.6, h=2.4,
    hole={'w': 34.05, 'd': 34.0}, corner_r=1.0, shape='rounded_rect', style='framed', cap_text='START•STOP', light='#2fd23a',
    function='start and stop the platter and track; LED dim (idle), bright (playing), flashing red (track near its end)',
    notes='plunger-style key (We Are Crossfader review); lit green frame in the render; 34.05 x 34.0 mm frame (drw)',
    conf=conf(h='photo', th=0.6))
add(id='transport.motor', section=s, type='knob', name='Motor On/Off dial with strobe light', manual_ref='4', x=291.25, y=380.6,
    dia=28.2, skirt_dia=31.8, h=22.0, shape='round', style='knob_motor_strobe',
    light_cap={'dia': 31.8, 'h': 17.5, 'color': '#c9cdd2', 'finish': 'chrome', 'window': {'w': 11.0, 'h': 12.0, 'z0': 2.5, 'facing_deg': -125.1,
               'note': 'dark lamp window facing the platter edge (photo; direction = toward the platter centre)'}},
    knob={'dia': 28.2, 'top_dia': 25.05, 'h': 4.5, 'z0': 17.5, 'knurl': True, 'color': '#141416', 'top_print': ['OFF •', 'ON •', 'MOTOR']},
    positions=2, function='turn to switch the platter motor on or off (the unit stays powered, for wind-down effects); the strobe light lights the platter dots',
    notes='parts list: light cap MT322031102, neon lens / cap PT3520315 / PT3520316, motor knob PT351060407; heights from the zZounds front elevation',
    conf=conf(pos='drw', size='drw', h='photo', th=1.5))

# brand marks on the plate
pr(id='plate.maker_logo', kind='brand_mark', rect=[13.6, 374.8, 44.2, 385.75], note='maker logo, front-left; leave blank')
pr(id='plate.model_name', kind='brand_mark', rect=[46.5, 376.5, 79.5, 384.0], note='model name print next to the logo; leave blank (photo)')
# top plate screws (dark cross-head, drawn by model/extra.js; the drawing leaves them out)
SCREWS = [[6.5, 7.3], [184.0, 7.3], [361.5, 7.3], [6.5, 139.9], [361.5, 139.9], [6.5, 271.4], [361.5, 271.4], [6.5, 403.2], [184.0, 403.2], [361.5, 403.2]]
pr(id='plate.screws', kind='screws', screw_positions=SCREWS, head_dia=5.0, ring_dia=6.5, color='#1a1a1b',
   note='10 dark cross-head screws holding the top plate (Hough circle fit on the zZounds top, about 1 mm); not in the drawing', c='photo', src=TOPR)
# raised bezels (drawn by model/extra.js from the control records): listed for the record
pr(id='strip.bezel', kind='raised_frame', rect=[33.85, 20.2, 172.5, 49.45], inner=[36.92, 23.26, 169.42, 46.41], r=4.5, h=1.2, color='#0b0b0c',
   note='black raised frame round the touch strip (drw outline; height est)')
pr(id='pitch.bezel', kind='raised_frame', rect=[196.0, 20.2, 333.5, 49.4], inner=[199.07, 23.26, 330.43, 46.34], r=4.5, h=1.2, color='#0b0b0c',
   note='black raised frame round the pitch fader (drw outline; height est)')

# =====================================================================================================
# faces: no controls on any vertical face; logo plate on all four, three grooves either side on the ends
# =====================================================================================================
def logo(face, rect, key='rect_xz'):
    return {'id': f'{face}.maker_logo', 'kind': 'brand_mark', key: rect, 'note': 'large maker logo on this face; leave blank'}


GROOVE_Z = [71.1, 52.5, 34.0]
def grooves(face):
    out = []
    for i, z in enumerate(GROOVE_Z):
        for j, (y0, y1) in enumerate(((18.6, 134.7), (D - 134.7, D - 18.6))):
            out.append({'id': f'{face}.groove_{i+1}{"ab"[j]}', 'kind': 'printed_line', 'rect_yz': [round(y0, 2), z - 0.2, round(y1, 2), z + 0.8], 'color': '#020203',
                        'note': 'pressed horizontal groove (photo; width est)'})
            out.append({'id': f'{face}.groove_{i+1}{"ab"[j]}_edge', 'kind': 'printed_line', 'rect_yz': [round(y0, 2), z - 0.75, round(y1, 2), z - 0.2], 'color': '#505358',
                        'note': 'lit lower edge of the groove (how it reads in the photos)'})
    return out


front_prints = [{'id': 'front.top_plate_edge', 'kind': 'printed_line', 'rect_xz': [0.0, 86.0, W, 87.5], 'color': '#202224', 'note': 'top plate edge'},
                logo('front', [128.4, 32.3, 239.8, 73.0])]
rear_prints = [{'id': 'rear.top_plate_edge', 'kind': 'printed_line', 'rect_xz': [0.0, 86.0, W, 87.5], 'color': '#202224'},
               logo('rear', [128.4, 32.3, 239.8, 73.0])]
end_note = 'plain black steel end face: maker logo plate in the middle, three pressed horizontal grooves in front of and behind it'
left_panel = {'size_mm': [D, TOPZ - FOOT], 'controls': [],
              'prints': [{'id': 'left.top_plate_edge', 'kind': 'printed_line', 'rect_yz': [0.0, 86.0, D, 87.5], 'color': '#202224'}] + grooves('left') +
                        [logo('left', [149.7, 32.6, 261.1, 73.0], 'rect_yz')], 'note': end_note, 'src': GC_LEFT}
right_panel = {'size_mm': [D, TOPZ - FOOT], 'controls': [],
               'prints': [{'id': 'right.top_plate_edge', 'kind': 'printed_line', 'rect_yz': [0.0, 86.0, D, 87.5], 'color': '#202224'}] + grooves('right') +
                         [logo('right', [149.7, 32.6, 261.1, 73.0], 'rect_yz')], 'note': end_note + ' (zZounds right elevation)', 'src': RIGHTR}

# =====================================================================================================
# underside recess (all I/O): p.8 drawing, x mirrored (bottom view)
# =====================================================================================================
def ux(xpt):
    return round(368.0 - (xpt - 39.51) * 1.16206, 1)


recess_conf = {'pos': 'drw', 'size': 'est', 'tol_mm': {'pos': 2.0, 'size': 3.0}}
under_io = [
    {'id': 'under.ac_in', 'name': 'Power input (IEC C14)', 'type': 'socket', 'manual_ref': '1', 'x': ux(137.08), 'style': 'iec_c14', 'w': 26.0, 'hgt': 20.0,
     'print': 'AC IN 100-240V~ 50/60Hz 60W', 'conf': recess_conf, 'src': M8},
    {'id': 'under.power', 'name': 'Power switch (rocker, O / I)', 'type': 'switch', 'manual_ref': '2', 'x': ux(137.08), 'style': 'rocker', 'w': 30.0, 'hgt': 12.0,
     'note': 'above the IEC inlet in one block', 'conf': recess_conf, 'src': M8},
    {'id': 'under.motor_torque', 'name': 'Motor torque switch (High / Low)', 'type': 'switch', 'manual_ref': '3', 'x': ux(195.2), 'style': 'slide_2pos',
     'positions': 2, 'legend': 'HIGH  LOW', 'print': 'MOTOR TORQUE', 'conf': recess_conf, 'src': M8},
    {'id': 'under.usb_b', 'name': 'USB port (Type-B)', 'type': 'socket', 'manual_ref': '4', 'x': ux(216.97), 'style': 'usb_b orange', 'print': 'USB',
     'conf': recess_conf, 'src': M8},
    {'id': 'under.rca_r', 'name': 'Audio out R (RCA, timecode)', 'type': 'socket', 'manual_ref': '5', 'x': ux(246.4), 'style': 'rca_red', 'print': 'RIGHT',
     'conf': recess_conf, 'src': M8},
    {'id': 'under.rca_l', 'name': 'Audio out L (RCA, timecode)', 'type': 'socket', 'manual_ref': '5', 'x': ux(258.4), 'style': 'rca_white', 'print': 'LEFT / AUDIO OUT',
     'conf': recess_conf, 'src': M8},
]


# =====================================================================================================
# assemble
# =====================================================================================================
def main():
    src_json, out = sys.argv[1], sys.argv[2]
    sources = json.load(open(src_json))
    ref_files = [{k: s_.get(k) for k in ('file', 'url', 'page_url', 'kind', 'view', 'source_type', 'owner', 'pixels', 'notes')}
                 for s_ in sources if s_.get('file')]
    for r in ref_files:
        r['file'] = 'raw/' + r['file'] if r['file'] and not r['file'].startswith('raw/') else r['file']
    ref_links = [{k: s_.get(k) for k in ('url', 'page_url', 'kind', 'owner', 'notes')} for s_ in sources if not s_.get('file')]

    d = {
        'schema_version': '1.1',
        'id': 'rane-twelve-mkii',
        'generated': datetime.date.today().isoformat(),
        'identity': {
            'brand': 'RANE', 'model': 'TWELVE MKII', 'maker': 'RANE (inMusic Brands)', 'category': 'turntable', 'decks': 1, 'mixer_channels': 0,
            'year_released': V(2020, '3p', 'raw/pages/press-release-2020-08-rane-revitalizes-seventy-two-twelve.txt',
                               'press release copy dated August 6, 2020: "available globally in Q3-2020"; the user guide v1.1 is dated January 2020'),
            'item_no': None,
            'description': 'motorised 12-inch turntable-style DJ controller: direct-drive platter with a control disc on a slipmat, no tone arm (a touch strip takes its place)',
            'naming': 'Show as "in the style of a motorised 12-inch turntable controller"; never as the maker\'s or as affiliated.',
            'sibling': 'RANE TWELVE (original, 2017); pairs with the RANE SEVENTY-TWO MKII mixer (USB hub)',
            'variants': [{
                'name': 'RANE TWELVE (original)',
                'year': V(2017, 'mem', None, 'year from memory; the saved pages do not state it'),
                'differences': [
                    V('no OLED screen, no Hold for DVS Mode key, no Scroll/Load encoder, no Back key, no Instant Doubles key (all new on the MKII)', '3p', DJTT,
                      'DJ TechTools: "on the right hand side, there is now a selectable encoder knob, a back button, and a dedicated Instant Doubles button. On the left hand side, is the small screen and a button entitled Hold for DVS"'),
                    V('no RCA timecode output (new on the MKII); the MKII is no longer Serato-only (VirtualDJ USB, Traktor via DVS)', '3p', XFDR),
                    V('start/stop: hard plastic key on the original, plunger-style on the MKII', '3p', XFDR),
                    V('no white position indicators at 12 and 2 o\'clock on the original plate', '3p', XFDR),
                    V('early originals have the IEC and USB on the rear face; later originals and the MKII have them in the bottom recess', '3p', XFDR),
                    V('"Everything else is in exactly the same place"; same all-steel build, quick-release adapter and black acrylic disc as the third run of the original', '3p', DJTT),
                    V('original product page: 14.5 x 16.25 x 3.5 in (368 x 413 x 90 mm); MKII page: 14.5 x 16.2 x 5.3 in (368 x 413 x 90 mm)', 'pub', SIB_PAGE),
                ],
                'files': 'raw/*/sibling-twelve/ (user guide v1.2, product page, VirtualDJ pages, diagrams)',
                'note': 'Guitar Center used listings titled "MKII" that show an original (white disc, no RCA) were not saved (see raw/NOT-FOUND.md).'}],
        },
        'coordinate_system': {
            'units': 'mm',
            'top': 'origin at the rear-left corner of the top face seen from above, DJ at the bottom (the pitch fader is at the rear right, START/STOP at the front right); x right, y toward the DJ. A control\'s x,y is its centre.',
            'front': 'x as on top (from the unit\'s left); z up from the desk.',
            'rear': 'x in the same unit frame as the top (the rear view is mirrored); z up from the desk.',
            'left_panel': 'the left end face: y as on top (from the rear edge), z up from the desk',
            'right_panel': 'the right end face: y as on top (from the rear edge), z up from the desk',
            'underside': 'x as on top (the maker\'s bottom view is mirrored and was flipped), y from the rear edge',
            'heights': 'h is height above the top face; the top face is 87.5 mm above the desk (20 mm feet + 66 mm chassis + 1.5 mm top plate).',
            'note': 'Top layout from the manual\'s vector drawing (page 6) scaled to the published 368 mm width; heights from the maker elevations.',
        },
        'confidence_tags': {'pub': 'published by the maker', '3p': 'third party (retailer, review), in the saved page text', 'drw': 'measured on the maker\'s to-scale vector drawing',
                            'photo': 'measured or read on a photo or render', 'est': 'estimated', 'mem': 'from memory, not checked'},
        'body': {
            'published': {
                'width_mm': V(368, 'pub', M34), 'depth_mm': V(413, 'pub', M34, 'the drawn and photographed top face is 410.1-410.8 mm deep: 413 probably includes the platter-edge-to-plate lip or rounding'),
                'height_mm': [V(90, 'pub', M34, 'maker: "368 x 413 x 90 mm"; matches the top face above the desk (87.5 mm measured) plus the platter lip and keys, i.e. the body on its feet without the platter assembly'),
                              V(134.6, 'pub', M34, 'the same line gives "5.3\"" = 134.6 mm, which matches nothing measured; the original model\'s page gives 3.5" (= 89 mm) for the same 90 mm, so 5.3 is a typo'),
                              V(90, '3p', GC, 'Guitar Center / Musician\'s Friend table: 3.54" (9 cm)'),
                              V(121.0, 'photo', 'work/cam-gc01.json', 'overall height to the spindle tip: 87.5 mm top face + 33.5 mm = 121 mm (solved cameras). Not published. The 113 mm in the download notes is the bounding-box height of the perspective elevations (front 368/3.24, side 413/3.63), which shows the centre spindle too low.')],
                'weight_kg': [V(9.3, 'pub', M34, '20.5 lb / 9.3 kg (manual, maker page, Guitar Center, Thomann, bonedo)'),
                              V(10.3, '3p', 'raw/pages/retailer-amazon-B08F6XK929.txt', 'Amazon "Item Weight 22.7 pounds" = 10.3 kg; probably the boxed weight')],
                'conflicts': [
                    'Height: 90 mm (maker metric figure, Thomann, bonedo, GC 9 cm) vs 5.3 in = 134.6 mm (maker imperial figure, same line) vs 113 mm (download notes: bbox of the perspective elevations, not published) vs about 121 mm overall to the spindle tip (two solved cameras). 90 mm is the body on its feet (top face 87.5 mm measured, plus lip and keys) without the platter stack and spindle; 113 and 121 include the spindle.',
                    'Depth: 413 mm published vs 410.1 mm in the to-scale drawing (scaled to the 368 mm width) and 410.8 mm on the maker top render; 0.5-0.7 %.',
                    'Platter weight: "4.9 lbs. / 2.2 g" (maker) - the gram figure is a typo for 2.2 kg (bonedo: 2,2 kg).',
                    'Torque unit: the maker writes "kgf/cm" in the specs and "kgf-cm" in the features; the physical unit is kgf·cm.',
                    'Encoder resolution: 3,600 ticks per turn (maker, bonedo) vs "36000 ticks per rotation" (We Are Crossfader review, a typo).',
                    'Axis order: Thomann and bonedo list 413 x 368 x 90 mm (D x W x H); the elevations confirm 368 wide, 413 deep.'],
            },
            'measured': {
                'top_face_width_mm': V(368.0, 'pub', M6, 'the drawing is scaled so this equals the published width'),
                'top_face_depth_mm': V(410.1, 'drw', M6, 'zZounds top render 410.8 mm; press top 411.8; Guitar Center 411.4 (all at the width scale)'),
                'top_face_above_desk_mm': V(87.5, 'photo', FRONTR, 'zZounds front and right elevations at 10.13 px/mm: 87.3-87.9 mm'),
                'chassis_height_mm': V(66.0, 'photo', FRONTR, 'from the feet (20.0) to under the top plate (86.0)'),
                'top_plate_mm': V(1.5, 'photo', 'raw/photos-official/rane-com-angle-hero-d2da30.webp', 'dark plate edge with a small notch at the corners'),
                'foot_height_mm': V(20.0, 'photo', FRONTR),
                'tallest_part_above_top_mm': V(33.5, 'photo', 'work/cam-gc01.json', 'spindle tip, from two solved cameras (maker 3/4 render 33 mm, real photo 34 mm); motor dial 22.0 mm'),
                'scale_checks': [
                    'Width scale 2.34335 mm/pt; drawn depth 410.1 mm vs published 413 mm (0.7 %) and the maker top render 410.8 mm (0.2 %).',
                    'Platter outer 333.1 mm vs published 13.1 in / 332 mm: 0.3 %.',
                    'Control disc 299.2 mm vs "12\" (30.5 cm)" in the manual (LP standard 301.6 mm).',
                    'Platter centre x 184.02 = 368 / 2 within 0.02 mm; screws and side features symmetric about it.',
                    'Strobe ring: 180 dots on the large-dot row = 33 1/3 rpm at 50 Hz; neighbour rows 186 / 174 / 168 (offset speeds).',
                    'Bottom view (page 8) scaled separately (368 mm over 316.68 pt); its feet sit 39.3 mm from the sides, like the elevations.',
                    'Maker top render bbox ratios D/W: zZounds 1.1164, press 1.1189, Guitar Center 1.118, drawing 1.1144, published 1.1223.'],
            },
            'silhouette_top': {'shape': 'rectangle', 'corner_radius_mm': V(1.5, 'photo', TOPR), 'outline_mm': [[0, 0], [W, 0], [W, D], [0, D]],
                               'extras': 'a black steel box on four tall round feet; the 333 mm platter stands 11.6 mm above the plate, the spindle 25.5 mm'},
            'modules': [{'id': 'strip', 'rect': [0, 0, 175, 125]}, {'id': 'pitch', 'rect': [190, 0, 336, 75]}, {'id': 'browse', 'rect': [332, 55, W, 128]},
                        {'id': 'platter', 'rect': [15, 59, 353, 397]}, {'id': 'transport', 'rect': [270, 318, W, D]}],
            'seams': [],
            'end_caps': {'note': end_note, 'c': 'photo', 'src': GC_LEFT},
            'front_fascia': {'print': 'plain black face with a large maker logo plate (brand_mark); no controls', 'controls': []},
            'feet': {'count': 4, 'shape': 'tall round feet: glossy black upper cylinder and a knurled lower ring with a thin chrome line (photo)',
                     'diameter_mm': V(59.7, 'drw', M8, 'outer ring 51.35 pt; inner ring 40.2 mm'), 'height_mm': V(20.0, 'photo', FRONTR),
                     'centres_mm': [{'x': 39.3, 'y': 42.8}, {'x': 328.7, 'y': 42.8}, {'x': 39.3, 'y': 369.0}, {'x': 328.7, 'y': 369.0}],
                     'conf': {'pos': 'drw', 'tol_mm': {'pos': 1.0}, 'note': 'rear pair drw (page 8); front pair y est from the elevations and underside photos (about 4 mm)'},
                     'src': M8, 'parts': 'foot MT1230602, metal foot TWMT123060201 (parts list)'},
            'underside': {
                'note': 'flat black bottom panel with a rectangular recess behind the centre that holds all connectors; cables leave toward the rear under the unit (20 mm feet). Labels printed on the bottom panel below each connector.',
                'recess': {'rect': [82.25, 23.3, 285.75, 113.0], 'depth_mm': V(40, 'est', PRESS_RECESS, 'not measurable from the saved images'),
                           'connector_wall': 'front wall of the recess, connectors face the rear', 'c': 'drw', 'src': M8},
                'io': under_io, 'c': 'photo', 'src': 'raw/photos-retailer/thomann-15326462_800.jpg',
                'other_photos': ['raw/photos-other/longmcquade-gearhunter-used-underside-IMG_5473.webp', 'raw/photos-other/djtt-review-ports-rear-recess-3959.jpeg', PRESS_RECESS]},
            'side_insets': [],
            'top_plate_finish': 'dark grey anodised-look metal plate (render), white legends, ten black cross-head screws',
            'engine': {'body_color': '#121214', 'face_color': '#141416', 'top_color': PLATE, 'legend_color': LEG, 'legend_dim_color': '#8e9297',
                       'top_plate_mm': 1.5, 'top_plate_color': '#1c1d20', 'top_roughness': 0.62, 'body_roughness': 0.55},
        },
        'materials': [
            {'part': 'chassis', 'material': V('steel ("all-steel construction")', '3p', DJTT), 'finish': 'black, satin', 'color': '#121214'},
            {'part': 'top plate', 'material': V('metal plate (top panel MT123002501)', '3p', PARTS), 'finish': 'dark grey, satin; white print', 'color': PLATE},
            {'part': 'platter', 'material': V('aluminium die-cast, 2.2 kg', 'pub', M34), 'finish': 'black conical strobe band with silver dots, chrome base lip', 'color': '#18191b'},
            {'part': 'control disc', 'material': V('black acrylic, grooved', '3p', DJTT), 'finish': 'gloss black, white cue stripe', 'color': '#08090a'},
            {'part': 'slipmat', 'material': V('felt', 'est'), 'finish': 'black', 'color': '#121213'},
            {'part': 'keys', 'material': V('silicone rubber, backlit', 'est', None, 'unpowered keys look white-translucent in real photos'), 'finish': 'lit colours as in the maker render', 'color': '#d8dadc'},
            {'part': 'pitch fader cap', 'material': V('metal, chrome', 'photo', PRESS_PITCH), 'finish': 'polished', 'color': '#d5d8db'},
            {'part': 'motor dial light cap', 'material': V('metal, chrome (light cap MT322031102)', '3p', PARTS), 'finish': 'polished', 'color': '#c9cdd2'},
            {'part': 'feet', 'material': V('metal foot with rubber base', '3p', PARTS, 'parts list "metal foot" TWMT123060201'), 'finish': 'gloss black, knurled ring', 'color': '#0f0f10'},
        ],
        'specs': {
            'software': [V('Serato DJ Pro (USB / HID; needs a supported Serato interface)', 'pub', M3), V('VirtualDJ (USB and DVS)', '3p', DJTT),
                         V('Traktor Pro (DVS only, via the RCA timecode output)', '3p', XFDR)],
            'decks': V('controls one of up to four software decks (Deck Select 1-4)', 'pub', M8),
            'jog': V('12" (30.5 cm) control disc on a slipmat on a 332 mm aluminium die-cast direct-drive platter; quick-release adapter; 3,600 ticks per turn', 'pub', PAGE),
            'motor': {'drive': V('quartz direct drive', 'pub', M34), 'torque_kgf_cm': {'high': V({'start': 5.0, 'stable': 3.4}, 'pub', M34), 'low': V({'start': 3.2, 'stable': 1.4}, 'pub', M34)},
                      'start_time_s': V('< 0.4', 'pub', M34), 'brake': V('electronic', 'pub', M34), 'speeds_rpm': V(['33 1/3', '45'], 'pub', M34),
                      'pitch_range_pct': V([8, 16, 50], 'pub', M34), 'part': V('direct-drive motor MD996EYAH01', '3p', PARTS)},
            'platter': {'material': V('aluminium die-cast', 'pub', M34), 'diameter_mm': V(332, 'pub', M34), 'weight_kg': V(2.2, 'pub', M34, 'printed "2.2 g"')},
            'touch_strip': V('pressure-sensitive strip: Needle Drop or Hot Cue mode', 'pub', M7),
            'display': V('small OLED: BPM to two decimals, DVS / control mode', '3p', XFDR),
            'audio': {'outputs': [V('stereo RCA timecode output (Serato Noise Map, VirtualDJ or Traktor timecode)', '3p', XFDR)], 'inputs': []},
            'usb': V('USB Type-B (class-compliant MIDI / HID)', 'pub', M34),
            'midi': V('no MIDI DIN; no MIDI chart published', 'est', None, 'see raw/NOT-FOUND.md'),
            'power': {'spec': V('IEC, 100-240 VAC, 50/60 Hz, 60 W', 'pub', M34), 'psu': V('internal 28 V 2.3 A supply SPSEP10652800', '3p', PARTS)},
            'box_contents': V(['Twelve MKII base', 'aluminium platter', 'slipmat', 'control disc with quick-release adapter (attached)', 'spacers (4)',
                               'power cable', 'USB cable', 'stereo RCA cables', 'user guide', 'safety & warranty manual'], 'pub', M3),
            'price': [V('US$899.00 list, $798.40 sale (Guitar Center, saved 2026-12-17)', '3p', GC),
                      V('£729.99 at launch', '3p', 'raw/pages/press-release-2020-08-rane-revitalizes-seventy-two-twelve.txt')],
        },
        'io': [{'panel': 'underside_recess', 'id': c['id'], 'type': c['style'].split()[0], 'role': c['name'], 'count': 1}
               for c in under_io if c['type'] == 'socket'],
        'top_panel': {'size_mm': [W, D], 'controls': controls, 'panels_and_prints': prints, 'wells': wells,
                      'print_source': 'legends and panels are drawn by the engine from these records; brand_mark zones are left blank; '
                                      'raised bezels, strip LEDs, takeover arrows, screws and the platter are drawn by model/extra.js'},
        'left_panel': left_panel,
        'right_panel': right_panel,
        'front_panel': {'controls': [], 'prints': front_prints, 'src': FRONTR, 'note': 'no controls or sockets on the front face'},
        'rear_panel': {'controls': [], 'prints': rear_prints, 'src': 'raw/photos-official/serato-reverse-xl.jpg',
                       'note': 'no sockets on the rear face: all I/O is in the bottom recess (body.underside.io)'},
        'internals': {
            'known': ['Quartz direct-drive motor MD996EYAH01; aluminium platter module TWMT35052120301 (parts list).',
                      'Function PCB TWPC19C02501; open-frame power supply SPSEP10652800 (28 V, 2.3 A) (parts list).',
                      'FSR touch strip OTMAS130-B10K in holder PT1204406; pitch slide knob PT0710631203 (parts list).',
                      'Top panel MT123002501, bottom housing MT123032102, cable trough MT123031901, front panel MT122040801 (parts list).',
                      'Spindle MT3540202, quick-release adapter TWMT120442502, acrylic disc NP612RAN61 (MKII) / NP612RAN38, slipmat NM1201802 (parts list).',
                      'Strobe light: light cap MT322031102 with neon lamp lens / cap PT3520315 / PT3520316; motor knob PT351060407 (parts list).'],
            'not_known': ['board layout and chips', 'motor driver', 'how the top plate and chassis come apart (screw counts) beyond the 10 visible top screws'],
            'note': 'No teardown found. A confidential maker service manual exists on a third-party site; by decision it was not saved or read. Spare-parts list saved in ' + PARTS + '.',
        },
        'models_3d': {'exact': None, 'nearest': [], 'searched': ['Sketchfab ("rane twelve": 0)', 'GrabCAD (none)', 'Thingiverse (none)', 'CGTrader and TurboSquid (403)', 'Printables (not loaded)'],
                      'technique_refs': 'see /mnt/project-files/gear-builder/refs3d/TECHNIQUES.md'},
        'reference_files': ref_files,
        'reference_links': ref_links,
        'gaps': [
            'No side-elevation drawing: heights of keys, dial, fader cap, platter stack and spindle come from the maker elevations (perspective renders, about 1 mm).',
            'Underside: only 547-1100 px photos; recess depth and connector heights are estimates; the recess is drawn as an outline only.',
            'Front feet centres are estimated from the elevations (about 4 mm); the rear pair is from the page-8 drawing.',
            'Top-plate screws are not in the drawing; positions from the top render (about 1 mm).',
            'Strobe dot counts per row read from gaps in the drawing; dot phase unknown.',
            'Touch-strip LED colours are the software hot-cue colours shown in one render; real colours depend on the track.',
            'The deck-key group plate is seen in the render only (the drawing shows the one round the pitch range keys).',
            'No MIDI chart; no teardown; service manual not used (confidential, third-party host).',
        ],
    }
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    json.dump(d, open(out, 'w'), indent=1, ensure_ascii=False)
    print('controls: top', len(controls), 'underside io', len(under_io), 'prints', len(prints), 'files', len(ref_files), 'links', len(ref_links))


if __name__ == '__main__':
    main()
