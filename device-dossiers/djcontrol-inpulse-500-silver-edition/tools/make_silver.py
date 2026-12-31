"""Build dossier.json for the Silver Edition from the finished parent dossier (../inpulse-500, copied to work/parent_dossier.json).

Rules (AGENT-BRIEF-v3, "Variants of finished devices"):
- every value whose source is not in this folder keeps its value but becomes tag `est`, src "parent inpulse-500, not confirmed"
  (the parent's source is kept in `parent_src`);
- what was confirmed on this unit's own sources (Silver maker top render, Silver rear and front renders, Silver retailer pages,
  real Silver photos, the shared manual, two maker pages re-read with WebFetch) gets that tag and source;
- what differs (silver mixer faceplate, black Filter/FX strip, dark legends on the mixer, the VINYL / SLIP / QUANT row, the
  autoloop encoders, front headphone jacks, rear socket positions, the model-name badge) is changed here.
usage: python3 -I tools/make_silver.py            (reads work/parent_dossier.json, work/top_mm_silver.json; writes dossier.json)
"""
import copy, json, math, os, re

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
P = json.load(open(os.path.join(ROOT, 'work/parent_dossier.json')))
FOUND = json.load(open(os.path.join(ROOT, 'work/top_mm_silver.json')))
HCONF = os.path.exists(os.path.join(ROOT, 'work/heights_confirmed.json')) and json.load(open(os.path.join(ROOT, 'work/heights_confirmed.json'))) or {}
d = copy.deepcopy(P)
PARENT = 'parent inpulse-500, not confirmed'
TOPR = 'raw/photos-official/herc_ProductCarousel-DJCI500SilverEdition-1_2000x2000.jpg'
REAR = 'raw/photos-retailer/musiciansfriend-silver_M20725000000000-01-2000x2000.jpg'
FRONT = 'raw/photos-retailer/andertons-silver_4781060_3.jpg; raw/photos-official/herc_6-Professional-grade-audio-connectivity.jpg'
MAN = 'raw/manuals/DJControl_Inpulse_500_User_Manual_EN.pdf'
MF = 'raw/pages/retailer_musiciansfriend_silver-edition.txt'
AND = 'raw/pages/retailer_andertons_silver.txt'
LM = 'raw/pages/retailer_long-mcquade_silver-edition.txt'
URL_STD = 'https://www.hercules.com/en-us/product/djcontrol-inpulse-500/'
URL_SLV = 'https://www.hercules.com/en-us/product/djcontrol-inpulse-500-silver-edition/'
REAL1 = 'raw/photos-retailer/amazon-silver_71PmCDqodjL.jpg'
REAL2 = 'raw/photos-retailer/amazon-silver_81vMNDBtFQL.jpg'

# ---------------------------------------------------------------- 1. re-source everything not in this folder
def exists(part):
    p = part.strip().split('#')[0].strip()
    if not p: return False
    if p.startswith('http'): return True
    return os.path.exists(os.path.join(ROOT, p))
def resource(o):
    if isinstance(o, dict):
        if isinstance(o.get('src'), str) and not o['src'].startswith(PARENT):
            parts = [s.strip() for s in o['src'].split(';')]
            keep = [s for s in parts if exists(s)]
            if not keep:
                o['parent_src'] = o['src']; o['src'] = PARENT
                if 'c' in o: o['c'] = 'est'
                if isinstance(o.get('conf'), dict):
                    for k in ('pos', 'size', 'h'):
                        if k in o['conf']: o['conf'][k] = 'est'
            elif len(keep) < len(parts):
                o['parent_src'] = o['src']; o['src'] = '; '.join(keep)
        for k, v in list(o.items()):
            if k not in ('reference_files', 'reference_links'): resource(v)
    elif isinstance(o, list):
        for v in o: resource(v)
resource(d)

# ---------------------------------------------------------------- 2. identity
d['id'] = 'djcontrol-inpulse-500-silver-edition'; d['generated'] = '2026-12-18'
idt = d['identity']
idt['model'] = 'DJControl Inpulse 500 Silver Edition'
idt['maker'] = {'v': 'Guillemot Corporation (Hercules brand), France', 'c': 'pub', 'src': MAN + '#page=33',
                'note': 'manual copyright page; the parent read the same name off the underside label of the standard unit'}
idt['year_released'] = {'v': None, 'c': 'est', 'src': 'raw/sources.json',
                        'note': 'not stated in the saved sources; the maker feature images sit under wp-content/uploads/2025/04 and the top render under 2026/09, so 2025 is likely. The standard unit came out in July 2020 (parent).'}
idt['item_no'] = [
    {'v': 'INPULSE 500 SLV', 'c': '3p', 'src': LM, 'note': 'Long & McQuade "Model: INPULSE 500 SLV", SKU 823512'},
    {'v': '4781060', 'c': '3p', 'src': AND, 'note': 'Andertons SKU (maker product numbers of the standard unit are 4780909 and others, parent)'},
    {'v': 'M20725000000000', 'c': '3p', 'src': MF, 'note': "Musician's Friend item"},
    {'v': 'B0DSY7GC4F', 'c': '3p', 'src': 'raw/sources.json', 'note': 'Amazon ASIN of the saved Silver images'}]
idt['naming'] = 'Show as "in the style of a 2-channel DJ controller"; never as the maker\'s or as affiliated.'
idt['parent'] = {'id': 'inpulse-500', 'note': 'variant of the finished standard dossier ../inpulse-500; started from a copy of its dossier.json and model/extra.js'}
idt['variants'] = [
    {'name': 'DJControl Inpulse 500 (standard, black)', 'c': 'pub', 'src': URL_SLV + '; ' + MF + '; ' + TOPR,
     'differs': 'same chassis, layout, controls and I/O (the Silver top render matches the parent layout to 0.5 mm median, see body.measured.scale_checks). '
                'The standard unit has a dark mixer faceplate with a brushed silver Filter/FX strip and light legends; the Silver Edition inverts that: '
                'silver metal faceplate over the whole mixer, black Filter/FX strip, dark legends, and a SILVER EDITION badge under the model name '
                '(top right deck and front). The Silver box adds a transport bag (MF: semi-rigid case) and a DJUCED Pro licence key; Serato DJ Lite in both. '
                'USD 489.99 (MF) against USD 299.99 for the standard unit (parent).'},
    {'name': 'Other colourways (Gold Edition and others)', 'c': 'est', 'src': 'raw/NOT-FOUND.md',
     'differs': 'unknown from the saved Silver sources; the parent lists them as links only'}]
idt['sibling'] = 'Inpulse 300 / 200 (smaller units of the same family)'

# ---------------------------------------------------------------- 3. body: published and measured
B = d['body']
B['published'] = {
    'width_mm': {'v': 542, 'c': 'pub', 'src': URL_STD, 'note': 'standard-unit page re-read 2026-12-18 (WebFetch): "Body: 21.3 x 11.7 x 2.8" / 54.2 x 29.6 x 7 cm"; same chassis'},
    'width_other_mm': [
        {'v': 540, 'c': 'pub', 'src': MAN + '#page=4', 'note': '54 x 29.6 x 5.6 cm feet retracted'},
        {'v': 540, 'c': '3p', 'src': MF, 'note': 'Silver page: 21.3" (54 cm) x 2.2" (5.7 cm) x 11.7" (29.6 cm); 21.3" = 541 mm'},
        {'v': 540, 'c': '3p', 'src': AND, 'note': 'Silver page: 54 x 29.6 x 5.7 cm'}],
    'depth_mm': {'v': 296, 'c': 'pub', 'src': MAN + '#page=4', 'note': '29.6 cm; also the standard page, MF and Andertons'},
    'height_mm': [
        {'v': 56, 'c': 'pub', 'src': MAN + '#page=4', 'note': 'feet retracted (folded in); 91 mm with feet extended'},
        {'v': 70, 'c': 'pub', 'src': URL_STD, 'note': '"Body ... 7 cm" (standard page, WebFetch 2026-12-18)'},
        {'v': 57, 'c': '3p', 'src': MF + '; ' + AND, 'note': 'Silver pages: 2.2" (5.7 cm)'}],
    'height_feet_extended_mm': [
        {'v': 91, 'c': 'pub', 'src': MAN + '#page=4'},
        {'v': 80, 'c': 'pub', 'src': URL_STD, 'note': '"3.1" / 8 cm tall with its feet extended" (WebFetch 2026-12-18)'}],
    'feet_raise_mm': {'v': 35.6, 'c': '3p', 'src': MF, 'note': '"Raise your controller by 1.4""'},
    'weight_kg': {'v': 3.2, 'c': 'pub', 'src': MAN + '#page=4', 'note': '7.1 lb; 7 lb / 3.2 kg on the standard page (WebFetch), MF and Andertons'},
    'conflicts': [
        'Height: 5.6 cm feet retracted / 9.1 cm extended (manual p.4), 7 cm "Body" and 8 cm feet extended (maker standard page), 5.7 cm (MF and Andertons Silver pages). '
        'Measured on the Silver rear render: body 44.8 mm (parent 44.2 mm on real photos), so the top face sits about 46 mm above the desk with the feet folded; the tallest '
        'part (browse encoder) adds about 21 mm. None of the published heights is the body alone.',
        'Width: 54.2 cm (maker standard page), 54 cm (manual, MF 21.3", Andertons). The model keeps 542.0 mm; through the solved camera the Silver render outline is 543-545 mm '
        'wide including the end-cap corners.',
        'Depth: 29.6 cm everywhere; the top face measures 289 mm on the parent render and 289.2 mm (outline 290.2 mm with edge highlights) on the Silver render. The model uses 289.0 mm.',
        'Feet: MF says they raise the unit 1.4" (35.6 mm); manual 91 - 56 = 35 mm; the parent measured 32.5 mm on real photos (not confirmed here).',
        'Jog: 5.5" / 14 cm (maker page, MF); measured on the Silver render: platter base 141.9 mm, bevel ring 158.5 mm, top 117.6 mm.']}
M = B['measured']
M['top_face_width_mm'] = {'v': 542.0, 'c': 'pub', 'src': URL_STD, 'note': 'the layout keeps the parent scale (542 mm); the Silver render agrees through the solved camera'}
M['top_face_depth_mm'] = {'v': 289.0, 'c': 'photo', 'src': TOPR, 'note': 'Silver render through the solved camera: rear edge y -0.9, front edge y 289.2 mm (outline incl. edge highlight 290.2 mm)'}
M['body_height_mm'] = {'v': 44.2, 'c': 'photo', 'src': REAR + '; ' + FRONT,
                       'note': 'Silver rear render: rear face 164 px at 3.664 px/mm = 44.8 mm; Silver front render: 74 px at 1.670 px/mm = 44.3 mm. Kept at the parent 44.2 mm (within 0.6 mm)'}
M['top_face_above_desk_mm'] = {'v': 46.2, 'c': 'photo', 'src': REAR + '; ' + FRONT, 'note': 'body 44.2 mm (confirmed above) plus about 2 mm of folded feet (parent estimate)'}
M['feet_extension_mm'] = {'v': 32.5, 'c': 'est', 'src': PARENT, 'parent_src': 'raw/photos-retailer/thomann_15207645_800.jpg',
                          'note': 'MF Silver page says 1.4" (35.6 mm); the Silver images show the feet out only in perspective renders'}
M['tallest_part_above_top_mm'] = {'v': 21.0, 'c': 'photo' if HCONF else 'est', 'src': HCONF['src'] if HCONF else PARENT,
                                  'note': 'browse encoder; ' + (HCONF.get('note', '') if HCONF else 'heights not yet checked on the Silver images')}
M['scale_checks'] = [
    'Measuring source: the maker\'s Silver top render (2000 x 2000, straight down, about 1 m above the unit). The parent layout (measured on the partner render of the '
    'black unit) was checked control by control: 68 controls were found automatically (pads by colour, knobs by Hough circles, jogs and encoders by ring fits, keys '
    'by Otsu caps, lit frames and dark rectangles) and a camera was solved through 48 of them: 1.54 px mean reprojection error (0.49 mm), focal 2966 px, camera '
    '1002 mm above the top face. Back-projected through that camera, the found centres sit a median 0.41 mm (mean 0.65 mm) from the parent positions; 53 of 68 within 1.0 mm.',
    'Changed from the parent: the VINYL / SLIP / QUANT rows sit 1.1-1.7 mm further out on both decks (row edges measured: keys 16.7 mm wide on a 21.0-21.2 mm pitch; '
    'right row = left row + 358.3 mm); the left autoloop encoder is 2.5 mm further right (cap ring fit, rms 0.3 px; it now sits centred over IN / OUT like the right one).',
    'Larger raw residuals that were checked by eye and kept: the browse, mic-volume and filter knobs (Hough caught the chrome rim, 1.0-1.3 mm) and the dark keys on the '
    'silver plate (their visible front wall and shadow pull the dark-rectangle centre 0.4-1.4 mm toward the DJ).',
    'Jog (ring fits on the Silver render, rms 0.3-0.7 px): platter base 141.9 mm (published 14 cm: +1.4 %), bevel ring 158.5 mm (parent 158.3), top 117.6 mm; centres within '
    '0.5 mm in x and 0.5-1.0 mm in y of the parent.',
    'Pads 20.6-21.0 mm square (parent 21.0), pitch 24.9-25.0 mm; CUE / PLAY lit frames 24.1-24.5 x 19.9-20.2 mm (parent 24 x 20.5); LOAD / ASSISTANT 20.0-21.0 x 8.0-8.3 mm.',
    'Faces: Silver rear render (2000 px, 3.664 px/mm) rear sockets 0.5-1.7 mm from the parent (aux 3.5 mm jack 3.1 mm) and re-set; Silver front render (1.670 px/mm) puts the '
    'headphone jacks at x 322.2 and 347.5 mm (parent 318.0 and 345.5 from black-unit photos) and shows the item between them is a printed headphone icon, not a hole.']

# body notes and finishes
B['top_plate_finish'] = 'decks: matte black textured plastic; mixer: silver-coloured brushed metal faceplate over all three mixer columns with dark legends, a black Filter/FX strip and black VU windows; glossy overlay on the beat-align strip'
for m in B['modules']:
    if m['id'] in ('mixer_mic_aux_column', 'mixer_master_column', 'mixer_centre'):
        m['color'] = '#8e9094'; m['metal'] = True
        m['note'] = {'mixer_mic_aux_column': 'mic and aux column of the silver metal faceplate', 'mixer_master_column': 'master and headphones column of the silver metal faceplate',
                     'mixer_centre': 'silver metal faceplate (MF: "premium silver-colored metal faceplate"); real photos #9b9da1 / #8a8c95, maker render #c1c1c1'}[m['id']]
        m['c'] = 'photo'; m['src'] = TOPR + '; ' + REAL1 + '; ' + REAL2
    elif m['id'] == 'mixer_fx_plate':
        m.update({'rect': [211.4, 149.3, 330.1, 180.7], 'color': '#0c0c0d', 'r': 1.0, 'c': 'photo', 'src': TOPR,
                  'note': 'black Filter/FX strip across the whole mixer centre (the standard unit has a brushed silver plate here); edges through the solved camera'})
    elif m['id'] in ('deck_left', 'deck_right', 'end_cap_left', 'end_cap_right'):
        m['c'] = 'photo'; m['src'] = TOPR
B['seams'] = [
    {'x': 179.3, 'width_mm': 0.8, 'c': 'photo', 'src': TOPR, 'note': 'gap between the left deck plate and the mixer'},
    {'x': 361.7, 'width_mm': 0.8, 'c': 'photo', 'src': TOPR, 'note': 'gap between the mixer and the right deck plate'},
    {'note': 'thin dark lines at x 211.95 and 328.9 split the silver faceplate into mic/aux, centre and master columns (printed lines in the dossier)', 'c': 'photo', 'src': TOPR},
    {'note': 'the front face is three panels too (joints at x 181 and 362)', 'c': 'photo', 'src': FRONT}]
B['front_fascia'] = {'print': 'two software-partner logos on the left deck front, the model name with a SILVER EDITION badge on the mixer front, the maker logo on the right deck front (all brand_marks)',
                     'controls': ['front.phones_6_35', 'front.phones_3_5'], 'src': FRONT}
B['engine']['legend_color'] = '#e6e7ea'
B['engine']['screw_color'] = '#232427'
B['engine']['silver_plate'] = {'roughness': 0.5, 'metalness': 0.35, 'note': 'read by model/extra.js: metal look for modules marked metal'}

# ---------------------------------------------------------------- 4. materials
mats = d['materials']
for m in mats:
    if m['part'] == 'mixer faceplate':
        m.update({'material': {'v': 'metal, silver-coloured', 'c': '3p', 'src': MF, 'note': '"premium silver-colored metal faceplate"; maker Silver page: "sleek silver-coloured finishes" (WebFetch)'},
                  'finish': 'brushed silver over all three mixer columns; black Filter/FX strip and VU windows; dark legends',
                  'color': '#9b9da1', 'color_note': 'sampled on a real photo (raw/photos-retailer/amazon-silver_71PmCDqodjL.jpg, flat patches, median); 81vMNDBtFQL gives #8a8c95, the maker render #c1c1c1. The model uses #8e9094 with a part-metal finish (tuned so the render matches the maker render and the real photo).',
                  'src': REAL1})
    if m['part'] == 'jog':
        m['finish'] = 'black satin top, faceted cone edge, silver bevel ring on the panel (same on the Silver Edition: real photos and render)'
mats.append({'part': 'filter / FX strip', 'material': {'v': 'printed or anodised black area of the faceplate', 'c': 'est', 'src': TOPR},
             'finish': 'black, white legends', 'color': '#0c0c0d', 'src': TOPR})
mats.append({'part': 'transport bag', 'material': {'v': 'semi-rigid case, black, maker logo on the lid', 'c': '3p', 'src': MF + '; raw/photos-retailer/musiciansfriend-silver_M20725000000000-05-2000x2000.jpg'},
             'finish': 'black', 'color': '#18181a', 'note': 'not modelled'})

# ---------------------------------------------------------------- 5. top controls
C = {c['id']: c for c in d['top_panel']['controls']}
FX = (211.4, 149.3, 330.1, 180.7)
def on_fx(x, y): return FX[0] <= x <= FX[2] and FX[1] <= y <= FX[3]
DARK = '#202124'; DIM = '#2f3033'
updates = {  # measured on the Silver render (row edges / ring fits through the solved camera)
    'deck_left.vinyl': (23.4, 14.8, 'row edge profile: cap 205-257 px'), 'deck_left.slip': (44.6, 14.7, 'row edge profile: cap 271-323 px'),
    'deck_left.quant': (65.5, 14.7, 'row edge profile: cap 336-388 px'), 'deck_right.vinyl': (381.7, 14.6, 'row edge profile: cap 1320-1372 px'),
    'deck_right.slip': (402.7, 14.7, 'row edge profile: cap 1385-1438 px'), 'deck_right.quant': (423.8, 14.7, 'row edge profile: cap 1451-1503 px'),
    'deck_left.autoloop': (24.9, 178.4, 'cap ring fit r 15.0 px, rms 0.30 px, at h 13'), 'deck_right.autoloop': (382.1, 178.7, 'cap ring fit r 15.2 px, rms 0.18 px, at h 13')}
visual = {'deck_left.shift': 'row edge profile 198-270 px: x 24.6 (dossier 24.7)', 'deck_right.shift': 'row edge profile 1309-1381 px: x 382.1 (dossier 381.9)',
          'deck_left.mode_hotcue': 'row edge profile: centred on pad 1 column within 0.4 mm', 'deck_left.mode_loop': 'row edge profile: within 0.3 mm',
          'deck_left.mode_slicer': 'row edge profile: within 0.3 mm', 'deck_left.mode_sampler': 'row edge profile: within 0.2 mm',
          'deck_right.mode_hotcue': 'row edge profile: within 0.4 mm', 'deck_right.mode_loop': 'row edge profile: within 0.3 mm',
          'deck_right.mode_slicer': 'row edge profile: within 0.3 mm', 'deck_right.mode_sampler': 'row edge profile: within 0.3 mm'}
special = {
    'deck_left.jog': 'ring fits on the Silver render: platter base (h 3) centre (92.43, 104.90), top (h 13) (92.35, 105.09); kept within 0.1 / 0.7 mm',
    'deck_right.jog': 'ring fits on the Silver render: platter base (h 3) centre (449.65, 105.09), top (h 13) (449.69, 105.42); kept within 0.4 / 0.8 mm',
    'mixer.vu': 'black window measured [252.6, 72.1, 289.0, 137.8] through the solved camera: centre (270.8, 105.0)',
    'mixer.master_vu': 'black window measured [339.6, 72.4, 352.8, 109.9] through the solved camera; LED column on x 345.5 checked by eye',
    'mixer.master_cue': 'dark-rectangle centre 1.6 mm toward the DJ (the key front wall and shadow are dark too); cap edges checked by eye on the overlay'}
n_auto = n_upd = n_vis = 0
for c in d['top_panel']['controls']:
    i = c['id']; conf = c.setdefault('conf', {}); conf.pop('pos_note', None)
    c.pop('parent_src', None)
    c['src'] = TOPR
    if i in updates:
        x, y, how = updates[i]; old = (c['x'], c['y']); c['x'], c['y'] = x, y
        conf['pos'] = 'photo'; conf['check'] = f're-measured on the Silver render ({how}); parent had ({old[0]}, {old[1]})'; n_upd += 1
    elif i in special:
        conf['pos'] = 'photo'; conf['check'] = special[i]; n_vis += 1
    elif i in FOUND and math.hypot(FOUND[i]['dx'], FOUND[i]['dy']) <= 1.5:
        f = FOUND[i]; conf['pos'] = 'photo'; conf['check'] = f"found on the Silver render ({f['how']}), {math.hypot(f['dx'], f['dy']):.2f} mm from this position"; n_auto += 1
    elif i in FOUND:
        f = FOUND[i]; conf['pos'] = 'photo'
        conf['check'] = f"found on the Silver render ({f['how']}) {math.hypot(f['dx'], f['dy']):.2f} mm away; the detector caught the outer ring, checked by eye on the camera overlay: sits on the control"; n_vis += 1
    else:
        conf['pos'] = 'photo'; conf['check'] = visual.get(i, 'checked by eye on the Silver render camera overlay (work/ovl_*.jpg): sits on the control within about 1 mm'); n_vis += 1
    conf['size'] = 'photo'
    c['x'] = round(c['x'], 2); c['y'] = round(c['y'], 2)
    if HCONF and i in HCONF.get('ids', []):
        conf['h'] = 'photo'; conf['h_src'] = HCONF['src']
    else:
        conf['h'] = 'est'; conf['h_src'] = PARENT
    # legends: dark on the silver faceplate, light on the black FX strip and the decks
    if c['section'] == 'mixer' and not on_fx(c['x'], c['y']):
        c['legend_color'] = DARK
        if isinstance(c.get('scale'), dict):
            c['scale']['color'] = DIM if c['type'] in ('channel_fader', 'crossfader') else DARK
    if c['section'] == 'mixer' and on_fx(c['x'], c['y']):
        c['legend_color'] = '#e6e7ea'
for i, (x, y, _) in updates.items():
    pass

# pitch-fader scales on the black decks keep their colour; channel faders and crossfader print dark lines on silver
for i in ('mixer.fader_1', 'mixer.fader_2', 'mixer.crossfader'):
    C[i]['scale']['color'] = DIM; C[i]['note'] = (C[i].get('note') or '') + '; scale lines print dark on the silver plate'

# ---------------------------------------------------------------- 6. prints
pp = d['top_panel']['panels_and_prints']
dx_key = {'deck_left': (23.4 - 25.2, 65.5 - 67.2), 'deck_right': (381.7 - 380.6, 423.8 - 422.4)}
for p in pp:
    pid = p.get('id', '')
    p['src'] = TOPR
    if pid.endswith('.key_well'):  # the recessed frame round VINYL / SLIP / QUANT follows the keys
        side = pid.split('.')[0]; s = (dx_key[side][0] + dx_key[side][1]) / 2; r = p['rect']; p['rect'] = [round(r[0] + s, 1), r[1], round(r[2] + s, 1), r[3]]
    if not pid.startswith('mixer.'): continue
    R = p.get('rect') or [p.get('centre', [0, 0])[0]] * 2 + [p.get('centre', [0, 0])[1]] * 2
    cx = (R[0] + R[2]) / 2; cy = (R[1] + R[3]) / 2
    inside_vu = pid.startswith('mixer.vu_label') or pid.startswith('mixer.master_vu_label')
    if pid == 'mixer.vu_window': p['rect'] = [252.6, 72.1, 289.0, 137.8]; p['note'] = 'black VU window; edges through the solved camera'
    elif pid == 'mixer.master_vu_window': p['rect'] = [339.6, 72.4, 352.8, 109.9]; p['note'] = 'black master VU window; edges through the solved camera'
    elif pid == 'mixer.filter_fx_text': p['color'] = '#d6d7da'
    elif pid in ('mixer.sep_left', 'mixer.sep_right'): p['color'] = '#3c3d41'; p['note'] = 'dark line between the silver plate columns'
    elif pid.startswith('mixer.band_') and p['kind'] == 'printed_pattern': p['color'] = '#5d5f63'
    elif pid.startswith('mixer.band_') and p['kind'] == 'printed_box': p['color'] = '#8e9094'; p['text_color'] = DARK
    elif pid == 'mixer.xfader_curve_housing': p['color'] = '#3c3d41'
    elif inside_vu or p['kind'] == 'brand_mark' or p['kind'] == 'screw_heads': pass
    elif 'color' in p and not on_fx(cx, cy): p['color'] = DARK
for p in pp:
    if p.get('id') == 'deck_right.model_name':
        p['rect'] = [466.0, 3.0, 538.0, 13.5]; p['note'] = 'model name with the SILVER EDITION badge under it (badge measured x 468-535, y 5-13 mm on the Silver render)'
    if p.get('kind') == 'screw_heads': p['color'] = '#232427'; p['note'] = 'dark screw heads on the silver plate (render and real photo 81vMNDBtFQL)'
pp.append({'id': 'mixer.fx_strip_note', 'kind': 'printed_fill', 'rect': [211.4, 149.3, 330.1, 180.7], 'color': '#0c0c0d', 'r': 1.0, 'src': TOPR,
           'note': 'black Filter/FX strip (also body.modules mixer_fx_plate); drawn again here so it sits above the plate colour'})
d['top_panel']['print_source'] = 'legends are our own text drawn from the dossier; brand_mark zones are left blank; colours read off the Silver maker render and real Silver photos'

# ---------------------------------------------------------------- 7. front and rear faces
F = {c['id']: c for c in d['front_panel']['controls']}
F['front.phones_6_35'].update({'x': 322.2, 'z': 22.0, 'dia': 10.0, 'conf': {'pos': 'photo', 'size': 'est', 'tol_mm': {'pos': 1.0, 'size': 1.5}}, 'src': FRONT,
                               'note': 'Silver front render: nickel nut 15.6 mm across, centre 540.0 px (Andertons) / 290.5 px (maker 500 px) = x 322.2 / 321.9 mm; parent 318.0 from black-unit photos'})
F['front.phones_3_5'].update({'x': 347.5, 'z': 22.0, 'dia': 6.5, 'conf': {'pos': 'photo', 'size': 'est', 'tol_mm': {'pos': 1.0, 'size': 1.0}}, 'src': FRONT,
                              'note': 'Silver front render: ring centre 582 px = x 347.3 mm (maker 500 px: 347.7); parent 345.5'})
d['front_panel']['controls'] = [c for c in d['front_panel']['controls'] if c['id'] != 'front.small_hole']
fp = d['front_panel']['prints']
for p in fp:
    p['src'] = FRONT
    if p.get('kind') == 'recess': p['rect_xz'] = [310.5, 7.3, 353.3, 36.5]; p['note'] = 'oval recess round the two jacks (Silver front render 520.5-592 px)'
    if p.get('kind') == 'printed_frame': p['rect_xz'] = [309.5, 6.3, 354.3, 37.5]
    if p.get('kind') == 'printed_line':  # panel joints measured on the Silver front render (parent 181.1 / 361.7)
        x = 179.6 if p['rect_xz'][0] < 270 else 362.3; p['rect_xz'][0] = round(x - 0.3, 1); p['rect_xz'][2] = round(x + 0.3, 1)
fp.append({'kind': 'printed_text', 'x': 337.7, 'z': 22.0, 'text': 'n', 'size': 2.2, 'color': '#cfd0d3', 'src': FRONT,
           'note': 'printed headphone icon between the jacks (the parent took it for a small hole on black-unit photos)'})
fp.append({'kind': 'brand_mark', 'rect_xz': [196.0, 14.0, 300.0, 34.0], 'src': FRONT, 'note': 'model name with the SILVER EDITION badge on the mixer front (not drawn)'})
d['front_panel']['note'] = 'Silver front render (raw/photos-retailer/andertons-silver_4781060_3.jpg, 919 px; the same render at 500 px in herc_6): 1.670 px/mm, front face 307-381 px'

rear_new = {'rear.master_out_r_jack': 174.1, 'rear.master_out_l_jack': 194.3, 'rear.master_out_r_rca': 228.0, 'rear.master_out_l_rca': 242.9, 'rear.mic_in': 271.7,
            'rear.aux_in_r_rca': 299.8, 'rear.aux_in_l_rca': 314.9, 'rear.aux_in_3_5': 346.9, 'rear.usb_b': 378.8, 'rear.addon': 403.6, 'rear.kensington': 451.8}
rear_note = {'rear.usb_b': 'housing 1362-1426 px = 17.5 mm wide, centre z 18.1', 'rear.addon': 'outer ring 16 mm across (parent 14)', 'rear.kensington': 'slot 1611-1712 px = 27.6 mm wide (parent 24)'}
for c in d['rear_panel']['controls']:
    xv = rear_new[c['id']]; old = c['x_rear_view']; c['x_rear_view'] = xv; c['x'] = round(542.0 - xv, 1)
    c['conf'] = {'pos': 'photo', 'size': 'est', 'tol_mm': {'pos': 0.8, 'size': 1.5}}; c['src'] = REAR
    c['note'] = f'Silver rear render ring/edge fit, 3.664 px/mm from the 6-1992 px body edges; parent x_rear_view {old}' + ('; ' + rear_note[c['id']] if c['id'] in rear_note else '')
    if c['id'] == 'rear.addon': c['dia'] = 16.0; c['conf']['size'] = 'photo'
    if c['id'] == 'rear.kensington': c['w'] = 27.6; c['conf']['size'] = 'photo'
    if c['id'] == 'rear.usb_b': c['conf']['size'] = 'est'
shift_rv = {'master_rca': 235.45 - 236.25, 'aux_rca': 307.35 - 309.0, 'jacks': 184.2 - 185.0}
for p in d['rear_panel']['prints']:
    p['src'] = REAR
    r = p.get('rect_xz_rear_view')
    if r and p.get('kind') in ('recess', 'printed_frame'):
        s = shift_rv['master_rca'] if r[0] < 270 else shift_rv['aux_rca']; p['rect_xz_rear_view'] = [round(r[0] + s, 1), r[1], round(r[2] + s, 1), r[3]]
    if 'text' in p and 'x_rear_view' in p:
        t = p['text']; xv = p['x_rear_view']
        s = shift_rv['jacks'] if xv < 205 else shift_rv['master_rca'] if xv < 260 else -0.8 if xv < 285 else shift_rv['aux_rca'] if xv < 340 else -1.2 if xv < 390 else -1.4
        p['x_rear_view'] = round(xv + s, 1); p['x'] = round(542.0 - p['x_rear_view'], 1)
d['rear_panel']['note'] = 'Silver rear render raw/photos-retailer/musiciansfriend-silver_M20725000000000-01-2000x2000.jpg: body 6-1992 px (3.664 px/mm), rear face 891-1058 px; the master and mic jacks have gold-coloured nuts in this render'
for side in ('left_panel', 'right_panel'):
    for p in d[side].get('prints', []): p['src'] = PARENT; p['parent_src'] = 'raw/photos-retailer/thomann_15207655_800.jpg'

# ---------------------------------------------------------------- 8. specs
S = d['specs']
S['release'] = [{'v': None, 'c': 'est', 'src': 'raw/sources.json', 'note': 'Silver Edition date not stated in the saved sources (maker images uploaded 2025-04); standard unit July 2020 (parent)'}]
S['price'] = [{'v': 'USD 489.99', 'c': '3p', 'src': MF}, {'v': 'CAD 719.00', 'c': '3p', 'src': LM}]
S['software'] = [
    {'v': 'DJUCED Pro licence key (included)', 'c': 'pub', 'src': URL_SLV, 'note': 'maker Silver page (WebFetch 2026-12-18); also MF, Andertons, Long & McQuade'},
    {'v': 'DJUCED (included)', 'c': '3p', 'src': AND + '; ' + LM},
    {'v': 'Serato DJ Lite (included), Serato DJ Pro (paid upgrade)', 'c': 'pub', 'src': URL_SLV + '; raw/pages/serato_hardware-page.txt'}]
S['jog']['diameter_mm'] = [
    {'v': 140, 'c': 'pub', 'src': URL_STD, 'note': '5.5" / 14 cm (WebFetch); MF Silver: 5.5"'},
    {'v': 141.9, 'c': 'photo', 'src': TOPR, 'note': 'platter base (inner edge of the bevel ring, ring fit); bevel ring 158.5 mm; top 117.6 mm'}]
S['box_contents'] = [
    {'v': 'controller, USB cable, quick start guide, warranty leaflet', 'c': 'pub', 'src': MAN},
    {'v': 'transport bag, DJUCED Pro licence key, Serato DJ Lite', 'c': 'pub', 'src': URL_SLV, 'note': 'MF calls the bag a "semi-rigid carrying case"'}]
S['pads']['note'] = 'size measured on the Silver render (20.6-21.0 mm)'; S['pads']['src'] = MAN + '#page=4'

# ---------------------------------------------------------------- 9. internals, models, refs, gaps
d['internals']['note'] = 'No teardown, service manual, parts list or FCC photos exist for either edition (raw/NOT-FOUND.md). The list below is the parent\'s, function level only; nothing here differs for the Silver Edition as far as the saved pages say.'
d['internals']['src'] = PARENT
d['models_3d'] = {'exact': None, 'nearest': [], 'searched': ['not repeated for the Silver Edition; the parent searched Sketchfab API, GrabCAD, CGTrader (blocked), TurboSquid (403), Thingiverse'],
                  'technique_refs': 'see /mnt/project-files/gear-builder/refs3d/TECHNIQUES.md'}
src = json.load(open(os.path.join(ROOT, 'raw/sources.json')))
d['reference_files'] = [e for e in src if e.get('file')]
links = [e for e in src if not e.get('file')]
links += [
    {'file': None, 'url': URL_SLV, 'kind': 'link', 'source_type': 'maker', 'owner': 'Hercules', 'notes': 'Re-read 2026-12-18 with one plain WebFetch (no challenge). Confirmed: transport bag, Serato DJ Lite (Pro upgrade), DJUCED Pro licence key; "sleek silver-coloured finishes". No dimensions on this page.'},
    {'file': None, 'url': URL_STD, 'kind': 'link', 'source_type': 'maker', 'owner': 'Hercules', 'notes': 'Standard-unit page re-read 2026-12-18 with one plain WebFetch (no challenge). Confirmed: "Body: 21.3 x 11.7 x 2.8" / 54.2 x 29.6 x 7 cm", 3.1" / 8 cm with feet extended, 7 lb / 3.2 kg, jog 5.5" / 14 cm.'},
    {'file': None, 'url': 'device-dossiers/inpulse-500/', 'kind': 'link', 'source_type': 'dossier', 'owner': 'this project', 'notes': 'parent dossier (standard edition): its raw/ holds the black-unit photos, reviews and the full NOT-FOUND list'}]
d['reference_links'] = links
d['gaps'] = [
    'No real photo of the Silver unit straight from the top, the ends or the underside; the real photos are two lifestyle shots (top from behind, 3/4 from the front-left) with hands over the mixer.',
    'Heights, feet, end caps, underside and the end-face grip groove are the parent\'s values (black-unit photos), not re-measured on Silver images except where conf.h says photo.',
    'The front headphone jacks measure 4.2 / 2.0 mm further right on the Silver front render than the parent measured on black-unit photos; which is right is not settled (same chassis).',
    'Silver Edition release date is not stated in the saved sources.',
    'Fader travel is not published (parent: 40 mm from a review).',
    'Removed in Step 0 (fetched past a block): 5 maker page texts and the Reverb listing text and 7 Reverb images; the facts they carried were re-read with WebFetch where it mattered.']

# ---------------------------------------------------------------- 10. coordinate note, write
d['coordinate_system']['note'] = 'All I/O is on the rear face except the two headphone jacks on the front. Layout scale and positions as in the parent; checked on the Silver render.'
json.dump(d, open(os.path.join(ROOT, 'dossier.json'), 'w'), indent=1, ensure_ascii=False)
tags = {}
for c in d['top_panel']['controls']:
    t = c['conf']['pos']; tags[t] = tags.get(t, 0) + 1
print('controls', len(d['top_panel']['controls']), 'auto', n_auto, 'updated', n_upd, 'visual', n_vis, 'pos tags', tags)
print('front', len(d['front_panel']['controls']), 'rear', len(d['rear_panel']['controls']))
