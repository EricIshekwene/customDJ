"""DJControl Mix packet.  Run:  MEASURE_KIT=<kit folder> python3 -I tools/packet.py [out folder]   (needs the private raw folder; see sources.json)

No CAD, dimension sheet or line drawing of this unit is public, so pictures do the work:
  1. Nine shop photos of one real unit and the maker's 2,825 px picture were solved together: one camera each and one common set of 65 printed
     marks on the top face. The scale is the published 340 x 100 mm; it belongs to the widest edge of the case, the orange rim.
  2. x and y of the printing come from that solution. Place, size and height of a raised piece come from fitting its outline in several pictures.
  3. A real photo of another unit (HD12) was kept out of all that and used as the test: 50 printed marks fall within 0.07 mm (median).
Levels: z counts from the desk, h from the top face.
Order of this file: 1 sources, 2 body, 3 where everything stands, 4 shapes, 5 pieces, 6 places, 7 printing, 8 proof and words.
For a sibling (the Starlight): keep section 4, change sections 1 to 3 and the sizes in section 5, and run the same proofs."""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "hercules-djcontrol-mix"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)

# ==== 1. SOURCES ============================================================================================================
MAN = "manual/DJControl_Mix_user_manual_EN.pdf"
P.source(
    "MK",
    url="https://www.hercules.com/en/product/djcontrol-mix/",
    kind="page",
    title="Maker product page: 34 x 10 x 4.9 cm, 0.5 kg, what each part does",
)
P.source(
    "CAPS",
    url="https://shop.hercules.com/en_eu/hercules-djc-mix-caps.html",
    kind="page",
    title='Maker spare part "HERCULES DJC Mix Caps": the six knob caps and three fader caps on their own',
)
P.source(
    "TH",
    url="https://www.thomannmusic.com/hercules_djcontrol_mix.htm",
    kind="page",
    title="Thomann shop page: 340 x 100 x 49 mm, 0.5 kg, twelve studio photos",
)
P.source(
    "AD",
    url="https://www.adorama.com/hercules-djcontrol-mix-smartphone-dj-controller/p/hedjcntlmix",
    kind="page",
    title="Adorama shop page: size and what is in the box",
)
for p, t in (
    (4, "what is in the box, drawing of the folding stand, limit 1 kg"),
    (5, "technical features and top view"),
    (6, "deck, numbers 1 to 5"),
    (7, "tempo fader and jog wheel"),
    (12, "mixer, numbers 6 to 17"),
    (13, "SHIFT functions"),
    (14, "VINYL, volumes, Bluetooth light"),
    (15, "mode keys and crossfader"),
    (17, "left end with the USB-C port"),
    (22, "splitter cable"),
):
    P.source(f"M{p}", MAN, page=p, title=f"User manual p.{p}: {t}")
P.source(
    "Q2",
    "manual/DJControlMix_QSG.pdf",
    page=2,
    title="Quick start guide p.2: small vector pictogram of the unit (simplified, pieces 2 to 7 mm off, not used for numbers)",
)
for k, f, t in (
    ("T389", "static-thomann_16748389_800.jpg", "Thomann photo, straight from above, lit"),
    ("T419", "static-thomann_16748419_800.jpg", "Thomann photo, front from above"),
    ("T424", "static-thomann_16748424_800.jpg", "Thomann photo, rear from above"),
    ("T429", "static-thomann_16748429_800.jpg", "Thomann photo, three-quarter view from the front left"),
    ("T434", "static-thomann_16748434_800.jpg", "Thomann photo, three-quarter view from the front right"),
    ("T394", "static-thomann_16748394_800.jpg", "Thomann photo, from the left end"),
    ("T379", "static-thomann_16748379_800.jpg", "Thomann photo, left end straight on"),
    ("T384", "static-thomann_16748384_800.jpg", "Thomann photo, underside straight on"),
    ("T399", "static-thomann_16748399_800.jpg", "Thomann close-up photo, left deck"),
    ("T404", "static-thomann_16748404_800.jpg", "Thomann close-up photo, right deck"),
    ("T409", "static-thomann_16748409_800.jpg", "Thomann close-up photo, knobs and crossfader"),
    ("T414", "static-thomann_16748414_800.jpg", "Thomann photo, a phone in the folding stand"),
    ("T374", "static-thomann_16748374_800.jpg", "Thomann photo, unlit unit with everything from the box"),
    (
        "SIDE2",
        "hercules_DJControlMixOrangeEdition_Side2-low.jpg",
        "Maker studio picture 2,825 px, Orange Edition from the front left",
    ),
    ("HD12", "hercules_DJControlMix_HD_12.jpg", "Maker photo 5,760 px, unlit standard unit in a backpack"),
    ("HD2", "hercules_DJControlMix_HD_2_low.jpg", "Maker photo, unit in use on a table, keys lit"),
    ("TOPSTD", "hercules_MicrosoftTeams-image-16-e1636991086459.png", "Maker picture, standard edition straight from above"),
    ("KB", "hercules_djctrlmix_djay_bluetooth.png", "Maker support picture, standard edition from the front right"),
    ("BLUE", "hercules_DJControl_Mix_Blue_Left.jpg", "Maker picture, Blue Edition, left half from above"),
    ("ORANGE", "hercules_DJControl_Mix_Orange_right.jpg", "Maker picture, Orange Edition, right half from above"),
    (
        "BLUE3",
        "hercules_DJCMixBlueEdition-ContenuPremium-1464x600-1.jpg",
        "Maker picture, Blue Edition, close-up from the front left",
    ),
    (
        "BOX",
        "shopify_1821670.jpg",
        "Shop picture, everything from the box: unit, stand, both ends of the power cable, splitter cable",
    ),
    ("STAND", "shopify_1821667.jpg", "Shop picture, the folding stand with a tablet and a phone"),
):
    P.source(k, f, title=t)

ALL = "T434+T429+T419+T424+T394+T374+T399+T404+T409+SIDE2"  # the pictures that were solved together
TOPS = "T434+T429+T419+SIDE2"  # the four that show most pieces
UNLIT = "HD12+SIDE2"  # no glow: the only good pictures for the size of a lit key

# reference with the part of the picture that shows the place (crop in px, worked out with the solved camera of that picture)
CAMERAS = ("T434", "T429", "T419", "T424", "T394", "T374", "T399", "T404", "T409", "T389", "T379", "SIDE2", "HD12")
CAM = {k: json.load(open(f"{RAW}/work/cam-{k}.json")) for k in CAMERAS}


def px(key, x, y, h=0.0):
    c = CAM[key]
    v = [x - 169.75 - c["camera_position_mm"][0], 49.1 - y - c["camera_position_mm"][1], 25.25 + h - c["camera_position_mm"][2]]
    a, b, z = (sum(r[i] * v[i] for i in range(3)) for r in c["rotation"])
    return c["focal_px"] * a / z + c["centre_px"][0], c["focal_px"] * b / z + c["centre_px"][1]


def see(key, shows, x, y, r, h0=0.0, h1=0.0):
    q = [px(key, x + u, y + v, h) for u in (-r, r) for v in (-r, r) for h in (h0, h1)]
    w, d = CAM[key]["frame"]
    return (
        key,
        shows,
        [max(0, min(a for a, _ in q)), max(0, min(b for _, b in q)), min(w, max(a for a, _ in q)), min(d, max(b for _, b in q))],
    )


# ==== 2. BODY ===============================================================================================================
W = photo(339.5, "T434+T429+T394+SIDE2", "top face, edge to edge; the walls lean out to 340 at the rim", 0.3)
D = photo(98.2, "T434+T429+T419+T424+SIDE2", "top face, edge to edge; the walls lean out to 100 at the rim", 0.3)
H = photo(
    25.25,
    "T379+T394+T434",
    "desk to top face on the straight left-end photo; the USB-C shell in the same photo is 3.17 high (3.16 by its standard)",
    0.35,
)
FOOT = photo(1.85, "T379", "desk to the lower edge of the orange tray", 0.2)
SEAM = photo(5.05, "T379+T394+T429", "line between the white shell and the orange tray", 0.2)
RIM_W, RIM_D = pub(340, "MK", "the widest edge of the case: the rim of the orange tray"), pub(
    100, "MK", "the widest edge of the case: the rim of the orange tray"
)
CX, CY = 169.75, 49.1  # middle of the case; decks and mixer are mirrored about x 169.75
STEP = photo(2.9, "HD12+T384", "the middle of the front stands back by this much", 0.15)
KNOB_TOP = photo(19.0, "T399+T404+T409+T434", "top of the orange rib above the top face, fitted on 19 views of six knobs", 0.2)
MILK, INK, WHITE, ORANGE, TRAY = "#90929a", "#1b1a20", "#edebf1", "#f1a903", "#f7a001"


def corners(w, d, rl, rr, fr, fl, n=6):
    """rounded outline seen from above: x right, y toward the player, 0,0 = its middle; radii rear-left, rear-right, front-right, front-left"""
    L = []
    for x, y, r, a in (
        (-w / 2 + rl, -d / 2 + rl, rl, 180),
        (w / 2 - rr, -d / 2 + rr, rr, 270),
        (w / 2 - fr, d / 2 - fr, fr, 0),
        (-w / 2 + fl, d / 2 - fl, fl, 90),
    ):
        L += [
            [round(x + r * math.cos(math.radians(a + 90 * i / n)), 2), round(y + r * math.sin(math.radians(a + 90 * i / n)), 2)]
            for i in range(n + 1)
        ]
    return L


# the front edge steps back in a soft S on both sides of the middle: mm along the edge from the middle of the S (82.05 from the middle of the case), share of the step
S_CURVE = ((-9, 0), (-7, 0.09), (-5, 0.20), (-3, 0.33), (0, 0.50), (3, 0.67), (5, 0.80), (7, 0.91), (9, 1))


def case_outline(w, d, r):
    """the case from above, with the step in its front edge"""
    L = corners(w, d, r, r, r, r, 12)
    ramp = [[-82.05 + s, d / 2 - float(STEP) * f] for s, f in S_CURVE]  # left ramp, from the end toward the middle
    front = [[-x, y] for x, y in ramp] + ramp[::-1]
    return L[:39] + [[round(x, 2), round(y, 2)] for x, y in front] + L[39:]


P.identity = dict(
    brand="Hercules",
    model="DJControl Mix",
    maker="Guillemot Corporation",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=tp(2021, "TH", "on sale there since December 2021", 0),
    status="current",
    naming='Show as "in the style of a small 2-channel Bluetooth controller"; never as the maker\'s product.',
    product_no="4780921",
    ean="3362934746216",
    colours=["white with orange base (standard, measured here)", "Blue Edition", "Orange Edition"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=photo(9.6, "SIDE2+T434+T429", "at the top face; 9.8 at the rim", 0.3),
    published=dict(
        width_mm=pub(340, "MK"),
        depth_mm=pub(100, "MK"),
        height_mm=pub(49, "MK", "no part of the unit reaches this height, see gaps"),
        weight_kg=pub(0.5, "MK"),
    ),
    measured=dict(
        rim_width_mm=RIM_W,
        rim_depth_mm=RIM_D,
        rim_above_desk_mm=photo(4.65, "T379+T394", "the widest line, just under the seam", 0.2),
        seam_above_desk_mm=SEAM,
        body_bottom_above_desk_mm=FOOT,
        overall_height_mm=photo(
            44.25,
            "T399+T404+T409+T434+T379",
            "desk to the top of the orange rib on the knobs; their flat black top is at 43.6",
            0.4,
        ),
        front_step_back_mm=STEP,
        front_and_rear_wall_lean_deg=photo(2.3, "T379+T394", "the walls lean out toward the desk", 0.4),
        end_wall_lean_deg=photo(0.7, "T434+T429", "the walls lean out toward the desk", 0.4),
        top_edge_round_mm=photo(1.0, "T379+SIDE2", "soft edge all round the top face", 0.3),
        rim_corner_radius_mm=photo(9.8, "SIDE2+T434+T384", None, 0.3),
    ),
    feet=dict(
        count=4,
        diameter_mm=10.1,
        centres_mm=[[5.75, 10.5], [333.75, 10.5], [5.75, 87.7], [333.75, 87.7]],
        note="orange collar 1.0 high and 11.7 wide, below it the black rubber",
    ),
    engine=dict(
        body_color="#e7e6ec",
        face_color="#e7e6ec",
        top_color=WHITE,
        legend_color=INK,
        legend_dim_color=INK,
        top_roughness=0.5,
        top_metalness=0.0,
        body_roughness=0.5,
        edge_round_mm=1.0,
    ),
    two_tone=dict(
        z_below_mm=5.05,
        color=TRAY,
        note="everything under the seam is the orange tray; three tabs of it reach up into the white end walls",
    ),
    plan_outline=dict(
        top_face=case_outline(339.5, 98.2, 9.6),
        rim=case_outline(340, 100, 9.8),
        note="x right, y toward the player, 0,0 = middle of the case; the front edge steps back 2.9 mm between x 97 and 242.5",
    ),
)
P.materials = [
    dict(
        part="top cover", material="ABS (est)", finish="satin white, very light cool grey in the photos", color=WHITE, src="T389"
    ),
    dict(part="bottom case", material="ABS (est)", finish="satin orange", color=TRAY, src="T394"),
    dict(part="key caps", material="milky translucent plastic with a black printed top", finish="satin", color=MILK, src="HD12"),
]
P.specs = dict(
    power="USB-C, DC 5 V 500 mA, power only",
    wireless="Bluetooth LE, 2402 to 2480 MHz, at most 5 mW",
    weight_kg=0.5,
    audio="none: the sound comes from the phone, the splitter cable gives speakers and headphones",
    jog="touch-sensitive top and ring",
    pads="8",
    software="djay app for iOS and Android",
)
P.io = [dict(panel="left", what="USB type C, power only", count=1)]

P.check("depth of the case on the straight photo of the underside, scale taken from its width", 99.9, 100, "MK", 0.5)
P.check("depth of the rim on the straight photo of the left end, scale taken from the joint solution", 99.77, 100, "MK", 0.5)
P.check("width of the USB-C shell on the left-end photo against its standard size", 9.0, 8.94, "T379", 1.5)
P.check("height of the USB-C shell on the left-end photo against its standard size", 3.17, 3.16, "T379", 1.5)
P.check(
    "overall height, desk to the highest point of the knobs (the published figure is not reached by any part, see gaps)",
    44.25,
    49,
    "MK",
    1,
)

# ==== 3. WHERE EVERYTHING STANDS (mm on the top face: x from the left edge, y from the rear edge) ===========================
# id, name, jog x, tempo slot x, pad columns x, transport keys x, y of the tempo cap and turning of the jog as on the shop photos, first scale mark, zero mark
DECKS = (
    ("deck_left", "deck 1", 54.45, 14.4, (101.25, 125.25), (20.45, 44.35, 68.25), 54.0, 21.5, 17.05, 35.45),
    ("deck_right", "deck 2", 285.05, 325.1, (214.25, 238.25), (271.25, 295.15, 319.05), 53.8, 4.5, 16.7, 35.1),
)
JOG_Y, KEY_Y, MODE_Y, PAD_Y = 40.95, 87.05, 38.5, (56.2, 80.1)
KNOBS = (
    ("master", 125.4, 16.4, "MASTER", "Master volume", "10", -148),
    ("phones", 214.1, 16.4, "HEADPHONES", "Headphones volume", "12", -139),
    ("volume_1", 154.9, 26.35, "VOLUME", "Volume, deck 1", "13", -146),
    ("volume_2", 184.5, 26.35, "VOLUME", "Volume, deck 2", "13", -144),
    ("filter_1", 154.9, 51.45, "FILTER / BASS", "Filter or bass, deck 1", "14", -149),
    ("filter_2", 184.5, 51.45, "FILTER / BASS", "Filter or bass, deck 2", "14", -145),
)
# keys: size at the cover, size of the black print, which end is half round
KEY_SIZE = dict(
    pad=(19.8, 19.8, 17.8, 17.8, None),
    key_mode=(19.75, 6.75, 17.8, 4.85, None),
    key_sync=(19.7, 10.8, 17.8, 8.8, "left"),
    key_cue=(19.7, 10.8, 17.8, 8.8, None),
    key_play=(19.7, 10.8, 17.8, 8.8, "right"),
    key_phones_1=(17.6, 8.25, 15.7, 6.35, "left"),
    key_right_round=(17.6, 8.25, 15.7, 6.35, "right"),
    key_shift=(17.6, 8.25, 16.4, 7.05, "left"),
)
KEYS = {
    "mixer.phones_1": ("key_phones_1", 102.25, 9.8),
    "mixer.shift": ("key_shift", 102.25, 23.2),
    "mixer.phones_2": ("key_right_round", 237.25, 9.8),
    "mixer.vinyl": ("key_right_round", 237.25, 23.2),
}
for k, _, _, _, cols, keys, *_ in DECKS:
    KEYS.update(
        {
            f"{k}.sync": ("key_sync", keys[0], KEY_Y),
            f"{k}.cue": ("key_cue", keys[1], KEY_Y),
            f"{k}.play": ("key_play", keys[2], KEY_Y),
            f"{k}.mode_hotcue": ("key_mode", cols[0], MODE_Y),
            f"{k}.mode_sampler": ("key_mode", cols[1], MODE_Y),
        }
    )
    KEYS.update({f"{k}.pad_{n + 1}": ("pad", cols[n % 2], PAD_Y[n // 2]) for n in range(4)})
ROUND_KEY = (169.75, 8.8)
TEMPO_SLOT, XF_SLOT = dict(y0=13.9, y1=56.65, w=2.35), dict(y=79.6, x0=148.4, x1=191.1, w=2.35)
SCREWS = ((86.45, 10.55), (157.65, 10.55), (253.05, 10.55), (83.5, 87.85), (169.75, 87.85), (255.85, 87.85))
USB_Y, USB_Z = 19.18, 13.87  # middle of the port on the left end
TAB_USB, TAB_ARCH = (19.0, 9.36), (71.6, 12.63)  # middle of the orange tabs on the ends


# ==== 4. SHAPES: helpers that write the words of SHAPES.md. Every solid counts from the middle and the base of its piece =======
def ends(d, half, r):
    """corner radii rear-left, rear-right, front-right, front-left; half = 'left' or 'right': that end is half round"""
    a, b = (d / 2 if half == "left" else r), (d / 2 if half == "right" else r)
    return [round(v, 2) for v in (a, b, b, a)]


def block(w, d, steps, half=None, r=0.6, **look):
    """rounded block whose sides move in by [inset, height]; with a half-round end it is a longer pill, kept only inside the plain block"""
    plain_block = dict(inset=steps, w=w, d=d, r=r)
    if not half:
        return dict(plain_block, **look)
    return dict(
        inset=steps,
        w=w + d,
        d=d,
        r=round(d / 2, 3),
        at=[round(d / 2 if half == "left" else -d / 2, 3), 0, 0],
        within=plain_block,
        **look,
    )


def seat(o, e, n):
    """place of a solid on a slanted face: o = a point of the face, e = the direction it is pulled along, n = the way out of the face"""
    unit = lambda v: [q / math.hypot(*v) for q in v]
    cross = lambda a, b: [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
    n = unit(n)
    up = unit([-n[2] * n[0], -n[2] * n[1], 1 - n[2] ** 2])
    turn = math.degrees(math.atan2(sum(a * b for a, b in zip(e, cross(n, up))), sum(a * b for a, b in zip(e, up))))
    return dict(at=[round(v, 3) for v in o], axis=[round(v, 5) for v in n], turn=round(turn, 2))


def on_wheel(deg, r, h):
    return [r * math.sin(math.radians(deg)), -r * math.cos(math.radians(deg)), h]  # degrees clockwise from the rear


def cuts_round(count, tip, end, side, pts, d):
    """the same slanted cut, count times round a wheel: pts pulled along the line tip to end; side = a third point (deg, r, h) of its flat flank"""
    L = []
    for k in range(count):
        a, b, c = (on_wheel(q[0] + 360 * k / count, q[1], q[2]) for q in (tip, end, side))
        u, v = [q - p for p, q in zip(a, b)], [q - p for p, q in zip(a, c)]
        n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]
        if n[0] * a[0] + n[1] * a[1] < 0:
            n = [-q for q in n]
        L.append(dict(pts=pts, d=d, cut=True, **seat([(p + q) / 2 for p, q in zip(a, b)], u, n)))
    return L


def step_cut(height, inset, lean):
    """takes the middle of the front edge away: the S curve, pulled up along a wall that leans by so many degrees and passes this height"""
    c = math.cos(math.radians(lean))
    ramp = [[-93.35, 3.2 * c]] + [[-82.05 + s, round(float(STEP) * (1 - f) * c, 3)] for s, f in S_CURVE]
    return dict(
        pts=ramp + [[-x, z] for x, z in ramp[::-1]] + [[93.35, 14], [-93.35, 14]],
        d=60,
        at=[0, round(49.78 - float(STEP) - inset, 3), height],
        axis=[0, round(c, 5), round(math.sin(math.radians(lean)), 5)],
        cut=True,
    )


mirror = lambda L: [[-a, b] for a, b in L[::-1]] + [list(q) for q in L]  # half outline (from the top down) to a whole one

# ==== 5. PIECES =============================================================================================================
# ---- the case --------------------------------------------------------------------------------------------------------------
P.part(
    "bottom_case",
    "Bottom case, orange tray",
    "chassis",
    dict(w=RIM_W, d=RIM_D, h=SEAM - FOOT),
    dims=dict(
        corner_r=photo(9.8, "SIDE2+T434+T384", "at the rim", 0.3),
        widest_line_above_desk=photo(4.65, "T379+T394", None, 0.2),
        lower_edge_r=photo(0.7, "T379", "soft lower edge", 0.3),
        front_step_back=STEP,
        screw_hole_dia=photo(5.75, "T384", "six round holes", 0.25),
        wall=est(1.5, "the inside is not visible; like the white shell, whose cut edge shows at the slots", 0.5),
    ),
    profile=dict(
        kind="solids",
        base="1.85 above the desk",
        what="the outline seen from above with a soft edge, and the six screw holes",
        solids=[dict(xy=case_outline(340, 100, 9.8), h=3.2, round=0.35)]
        + [dict(cyl=[5.75, 6], at=[round(x - CX, 2), round(y - CY, 2), -1], cut=True) for x, y in SCREWS],
        section=[
            [-49.3, 1.85],
            [-49.8, 2.1],
            [-50, 2.6],
            [-50, 4.65],
            [-49.8, 5.05],
            [49.8, 5.05],
            [50, 4.65],
            [50, 2.6],
            [49.8, 2.1],
            [49.3, 1.85],
        ],
        section_is="cut across the depth: y from the middle, z above the desk",
        c="photo",
        src="HD12+T384+T379+SIDE2",
        tol=0.3,
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#f7a001 rim, #ffb401 flat underside",
    finish="satin, smooth",
    detail=[
        "Only the lowest 3.2 mm of the walls are orange; the seam to the white shell runs level all round.",
        "Three tabs of the same moulding stand in cut-outs of the white end walls: a rectangle under the USB-C port and an arch at the left end, one arch at the right end.",
        "The underside is flat: four foot collars, six deep screw holes, two labels, one small sticker.",
        "The front follows the soft step of the white shell.",
    ],
    refs=[
        ("T384", "whole underside"),
        ("T394", "rim, seam, tabs and foot collars"),
        ("T379", "left end straight on"),
        ("T424", "plain rear"),
    ],
    build=[
        "Pull the outline up from z 1.85 to 5.05 and shape the edge like the section.",
        "Shell it, floor and walls 1.5 mm.",
        "Join the three tabs and the four foot collars.",
        "Sink six round holes 5.75 mm wide for the screws.",
    ],
    unknown=["wall thickness", "ribs, posts and the board inside", "depth of the screw holes"],
)

SIDE = [
    [-49.78, 0],
    [-49.37, 10.14],
    [-49.04, 18.25],
    [-48.9, 19.4],
    [-48.6, 19.95],
    [-48.1, 20.2],
    [48.1, 20.2],
    [48.6, 19.95],
    [48.9, 19.4],
    [49.04, 18.25],
    [49.37, 10.14],
    [49.78, 0],
]
through = lambda outline, x, y: dict(
    xy=outline, h=5, at=[round(x - CX, 2), round(y - CY, 2), 17], cut=True
)  # an opening in the top face
SHELL = [
    dict(
        inset=[[0, 0], [0.41, 10.14], [0.74, 18.25], [0.88, 19.4], [1.18, 19.95], [1.68, 20.2]],
        w=341.2,
        d=99.56,
        r=9.8,  # front and rear wall lean 2.3 degrees
        within=dict(
            inset=[[0, 0], [0.13, 10.14], [0.23, 18.25], [0.37, 19.4], [0.67, 19.95], [1.17, 20.2]], w=340, d=100.8, r=9.8
        ),
    ),  # end walls lean 0.7 degrees
    step_cut(9.125, 0.37, 2.32),
    step_cut(18.825, 0.81, 6.94),
    step_cut(19.675, 1.03, 28.6),
    step_cut(20.075, 1.43, 63.4),  # step in the front with the same soft top edge
    dict(xy=case_outline(336.7, 95.4, 8.2), h=19.8, at=[0, 0, -1], cut=True),
]  # hollow: top and walls 1.4
SHELL += [
    through(corners(KEY_SIZE[p][0] + 0.6, KEY_SIZE[p][1] + 0.6, *ends(KEY_SIZE[p][1] + 0.6, KEY_SIZE[p][4], 0.9)), x, y)
    for p, x, y in KEYS.values()
]
SHELL += [dict(cyl=[8.3, 5], at=[round(ROUND_KEY[0] - CX, 2), round(ROUND_KEY[1] - CY, 2), 17], cut=True)] + [
    dict(cyl=[60, 5], at=[round(deck[2] - CX, 2), round(JOG_Y - CY, 2), 17], cut=True) for deck in DECKS
]
SHELL += [through(corners(2.35, 42.75, 0.3, 0.3, 0.3, 0.3, 2), deck[3], 35.275) for deck in DECKS] + [
    through(corners(42.7, 2.35, 0.3, 0.3, 0.3, 0.3, 2), 169.75, 79.6)
]
NOTCH_USB = [[-6.44, -1], [6.44, -1], [6.23, 8.66], [-6.23, 8.66]]  # the tab and 0.06 of air
NOTCH_ARCH = (
    [[-4.85, -1], [4.85, -1], [4.55, 12.06], [3.28, 12.06]]
    + [
        [round(3.28 * math.cos(math.radians(a)), 2), round(12.0 + 3.22 * math.sin(math.radians(a)), 2)]
        for a in range(10, 180, 10)
    ]
    + [[-3.28, 12.06], [-4.55, 12.06]]
)
SHELL += [
    dict(pts=NOTCH_USB, d=6, at=[-170, round(TAB_USB[0] - CY, 2), 0], turn=90, cut=True),
    dict(
        inset=[[0, 0], [0, 6]],
        w=9.7,
        d=3.8,
        r=1.9,
        at=[-173, round(USB_Y - CY, 2), round(USB_Z - 5.05, 2)],
        axis=[1, 0, 0],
        cut=True,
    ),
]
SHELL += [dict(pts=NOTCH_ARCH, d=6, at=[x, round(TAB_ARCH[0] - CY, 2), 0], turn=90, cut=True) for x in (-170, 170)]
P.part(
    "top_cover",
    "Top cover, white shell with its four walls",
    "chassis",
    dict(w=W, d=D, h=H - SEAM),
    dims=dict(
        corner_r=photo(9.6, "SIDE2+T434+T429", "at the top face", 0.3),
        wall=photo(1.4, "SIDE2", "cut edge of the shell seen in the crossfader slot", 0.3),
        top_edge_r=photo(1.0, "T379+SIDE2", None, 0.3),
        width_at_seam=photo(340, "T434+T429", None, 0.3),
        depth_at_seam=photo(99.56, "T379", None, 0.3),
        front_step_back=STEP,
        gap_round_tabs=photo(0.06, "T379", "a hairline", 0.06),
    ),
    profile=dict(
        kind="solids",
        base="the seam, 5.05 above the desk",
        what="a rounded block with leaning walls, less the step in the front, the hollow inside, one opening for every key, slot and jog, and the notches in the end walls",
        solids=SHELL,
        section=SIDE,
        section_is="cut across the depth: y from the middle, height above the seam",
        c="photo",
        src="T379+HD12+SIDE2+T434",
        tol=0.3,
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#edebf1 top, #e7e6ec walls",
    finish="satin white",
    detail=[
        "One moulding: top face and four walls down to the seam at z 5.05. The walls lean out a little toward the desk: 2.3 degrees at the front and rear, 0.7 degrees at the ends.",
        "The front edge steps back 2.9 mm between the decks; each step is a soft S 18 mm long, centred 82 mm from the middle, over the whole height.",
        "A raised collar of the same moulding runs round each jog wheel (piece jog_collar).",
        "All openings are plain cuts with sharp upper edges; keys stand in them with a 0.3 mm dark gap.",
        "The rear wall is empty, no socket and no print.",
    ],
    refs=[
        ("T389", "whole top face"),
        ("HD12", "front step, openings and printing in daylight"),
        ("SIDE2", "edges, corner and cut edge of the shell"),
        ("T419", "front wall"),
        ("T424", "rear wall"),
    ],
    build=[
        "Make the rounded block: 340 x 99.56 at the seam, 339.5 x 98.2 at the top, top edge rounded 1 mm.",
        "Cut the step into the front.",
        "Shell it, 1.4 mm.",
        "Cut one opening for every piece from assembly.json (slot, opening), the two notches in the left wall and the one in the right wall.",
        "Print the artwork.",
    ],
    unknown=["how it is held to the bottom case: six screws from below are the only visible fixings"],
)

FLUSH = "flush: no step to the white wall can be seen; 0.1 keeps the two faces apart"
P.part(
    "case_tab_usb",
    "Orange tab under the USB-C port (left end)",
    "panel",
    dict(
        w=photo(12.55, "T394+T379", "12.33 at the top, 12.76 at the seam", 0.25),
        hgt=photo(8.6, "T394+T379", "seam to its straight top edge", 0.25),
        protrude=photo(0.1, "T394+T379", FLUSH, 0.15),
    ),
    dims=dict(
        corner_r=photo(0.1, "T379", "upper corners look sharp", 0.1),
        port_hole_w=photo(9.7, "T379", "dark hole round the shell of the port", 0.2),
        port_hole_h=photo(3.8, "T379", "dark hole round the shell of the port", 0.2),
        gap_line=photo(0.06, "T379", "a hairline at the right side of the arch, none at the other sides", 0.06),
    ),
    profile=dict(
        kind="solids",
        base="1.4 behind the face of the wall",
        what="seen from outside: x along the wall, y down",
        solids=[
            dict(
                xy=[[-6.17, -4.2], [-6.07, -4.3], [6.07, -4.3], [6.17, -4.2], [6.38, 4.3], [-6.38, 4.3]], h=1.42, at=[0, 0, -1.4]
            ),
            dict(
                xy=corners(9.7, 3.8, 1.9, 1.9, 1.9, 1.9),
                h=5,
                at=[round(USB_Y - TAB_USB[0], 2), round(TAB_USB[1] - USB_Z, 2), -3],
                cut=True,
            ),
        ],
        c="photo",
        src="T379+T394",
        tol=0.25,
    ),
    look=dict(type="label"),
    material="ABS (est), one moulding with the bottom case",
    colour="#f19e00",
    finish="satin, smooth",
    detail=[
        "Its upper edge ends beside the middle of the port: the lower half of the round port hole is cut into the orange tab, the upper half into the white wall."
    ],
    refs=[("T379", "straight on: port, tab and seam"), ("T394", "tab with the port"), ("M17", "port of the left end")],
    build=[
        "Part of the bottom case: a flat tongue that fills a notch in the white left wall.",
        "Cut the port hole through tab and wall together.",
    ],
)
ARCH = (
    [[-4.79, -7.58], [-4.49, 4.42], [-3.22, 4.42]]
    + [
        [round(-3.22 * math.cos(math.radians(a)), 2), round(4.42 + 3.16 * math.sin(math.radians(a)), 2)]
        for a in range(10, 180, 10)
    ]
    + [[3.22, 4.42], [4.49, 4.42], [4.79, -7.58]]
)
P.part(
    "case_tab_arch",
    "Orange tab with an arched top (one at each end)",
    "panel",
    dict(
        w=photo(9.3, "T394+T379", "8.97 at the shoulders, 9.58 at the seam", 0.25),
        hgt=photo(15.16, "T394+T379", "seam to the top of the arch", 0.25),
        protrude=photo(0.1, "T394+T379+T434", FLUSH, 0.15),
    ),
    dims=dict(
        shoulder_above_seam=photo(12.0, "T394+T379", "the tab is 9 mm wide up to here", 0.25),
        arch_r=photo(3.22, "T394+T379", "half round on top of the shoulders", 0.2),
        gap_line=photo(0.06, "T379", "a hairline at the right side of the arch, none at the other sides", 0.06),
    ),
    profile=dict(
        kind="solids",
        base="1.4 behind the face of the wall",
        what="seen from outside: x along the wall, y down",
        solids=[dict(xy=[[a, -b] for a, b in ARCH][::-1], h=1.42, at=[0, 0, -1.4])],
        c="photo",
        src="T394+T379",
        tol=0.25,
    ),
    look=dict(type="label"),
    material="ABS (est), one moulding with the bottom case",
    colour="#f19e00",
    finish="satin, smooth",
    refs=[("T394", "tab at the left end"), ("T379", "straight on"), ("T404", "tab at the right end"), ("T434", "right end")],
    build=["Part of the bottom case: a flat tongue with a half-round head that fills a notch in the white wall."],
    unknown=["what it is for: probably a catch or a cable rest, nothing is printed on it"],
)
P.part(
    "foot_collar",
    "Orange collar above each foot",
    "other",
    dict(dia=photo(11.8, "T384+T379", "where it meets the tray", 0.2), h=photo(1.0, "T379", "tray to rubber", 0.15)),
    dims=dict(lower_dia=photo(11.1, "T379", "it narrows a little toward the rubber", 0.2)),
    profile=dict(
        kind="revolve",
        base="the upper face of the rubber",
        rz=[[0, 0], [5.15, 0], [5.42, 0.12], [5.55, 0.35], [5.9, 1.0], [0, 1.0]],
        c="photo",
        src="T379",
        tol=0.15,
    ),
    look=dict(type="chassis"),
    material="ABS (est), one moulding with the bottom case",
    colour="#f7a001 (looks #ca7802 in its own shadow)",
    finish="satin",
    refs=[("T379", "two collars from the side"), ("T384", "four collars from below"), ("T394", "collar at the left end")],
    build=["Low cone under the tray with a soft lower edge, part of the bottom case."],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(
        dia=photo(10.1, "T379+T384", "10.0 on the end photo, 10.26 on the photo from below", 0.25),
        h=photo(0.85, "T379", "what stands out of the collar", 0.15),
    ),
    profile=dict(
        kind="revolve", rz=[[0, 0], [4.75, 0], [5.05, 0.3], [5.05, 0.85], [0, 0.85]], c="photo", src="T379+T384", tol=0.15
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#18120f",
    finish="matt black",
    refs=[("T384", "four feet from below"), ("T379", "two feet from the side")],
    build=["Flat disc with a 0.3 mm edge radius, let into the collar."],
    unknown=["full thickness inside the collar"],
)
P.part(
    "case_screw",
    "Case screw",
    "screw",
    dict(
        dia=photo(4.0, "T384", "bright head inside the hole, 3.9 to 4.2", 0.4),
        h=est(
            1.6, "a pan head of this width is that high (screw_pan_phillips_iso7045 in the parts library: 2.1 at 5.0 wide)", 0.5
        ),
    ),
    dims=dict(
        hole_dia=photo(5.75, "T384", "round hole in the tray", 0.25),
        head_below_underside=est(3.0, "the head lies in the dark at the bottom of the hole; no picture shows how deep", 2.0),
    ),
    profile=dict(
        kind="solids",
        base="the outer face of the head; the screw lies behind it",
        solids=[
            dict(rz=[[0, -1.6], [2.0, -1.6], [2.0, -0.9], [1.6, -0.3], [0.9, 0], [0, 0]]),
            dict(box=[2.3, 0.5, 2], at=[0, 0, -0.8], cut=True),
            dict(box=[0.5, 2.3, 2], at=[0, 0, -0.8], cut=True),
        ],
        c="est",
        src="T384",
        tol=0.5,
    ),
    look=dict(type="screw", head="pan", drive="cross"),
    material="steel",
    colour="#b9b6ae",
    finish="bright metal, cross recess",
    refs=[("T384", "six screws in deep holes"), ("TH", "shop page with the photo from below")],
    build=["Six holes 5.75 mm wide in the underside, a pan head with a cross recess at the bottom of each."],
    unknown=["thread and length", "depth of the hole"],
)
P.part(
    "label_type",
    "Type label",
    "label",
    dict(w=photo(45.2, "T384", None, 0.3), d=photo(20.2, "T384", None, 0.3), h=est(0.1, "printed film", 0.05)),
    dims=dict(corner_r=photo(1.5, "T384", None, 0.4)),
    look=dict(type="label"),
    material="printed film",
    colour="#f1efe9",
    finish="satin white, black print",
    printed="maker logo zone (leave blank); GUILLEMOT CORPORATION; Model No.: DJControl MIX; the name in Chinese; Made in China; approval marks FCC, CE, EAC, KC, UKCA and the crossed bin (leave blank)",
    refs=[("T384", "middle of the underside, the lower of the two labels"), ("TH", "shop page with the photo")],
    build=["Thin rounded sheet, stuck to the flat underside."],
    unknown=["the small print cannot be read at this size"],
)
P.part(
    "label_barcode",
    "Bar code label",
    "label",
    dict(w=photo(45.3, "T384", None, 0.3), d=photo(20.1, "T384", None, 0.3), h=est(0.1, "printed film", 0.05)),
    dims=dict(corner_r=photo(1.5, "T384", None, 0.4)),
    look=dict(type="label"),
    material="printed film",
    colour="#f1efe9",
    finish="satin white, black bars",
    printed="a bar code and a serial number: use a made-up pattern, never the one on the photo",
    refs=[("T384", "middle of the underside, the rear label"), ("TH", "shop page with the photo")],
    build=["Thin rounded sheet, stuck to the flat underside."],
)
P.part(
    "label_qc",
    "Inspection sticker",
    "label",
    dict(w=photo(11.8, "T384", None, 0.4), d=photo(7.7, "T384", None, 0.4), h=est(0.08, "thin sticker", 0.05)),
    dims=dict(corner_r=photo(3.8, "T384", "oval", 0.4)),
    look=dict(type="label"),
    material="printed film",
    colour="#e9e6d8",
    finish="satin",
    printed="Q.C. PASSED",
    refs=[("T384", "small oval in front of the type label"), ("TH", "shop page with the photo")],
    build=["Thin oval sheet."],
)
P.part(
    "fader_body",
    "Black fader under a slot",
    "other",
    dict(
        w=photo(
            2.35,
            "T399+T404+SIDE2+HD12",
            "black over the whole width of the slot; how far it goes on under the cover is not visible",
            0.2,
        ),
        d=photo(
            42.75,
            "T399+T404+SIDE2+HD12",
            "black over the whole length of the slot; how far it goes on under the cover is not visible",
            0.4,
        ),
        h=est(5, "hidden; as deep as fits between the top face and the tray", 3),
    ),
    dims=dict(
        margin_under_cover=est(1.0, "so that no light shows past the edge", 0.5),
        top_below_cover=photo(1.6, "T399+T409+SIDE2", "black begins under the 1.4 mm white cut edge", 0.5),
    ),
    profile=dict(kind="solids", solids=[dict(box=[4.35, 44.75, 5])], c="est", src="T399", tol=1),
    look=dict(type="other"),
    material="not visible",
    colour="#08070b",
    finish="matt black",
    detail=["Stands for the slide fader or dust strip under each slot: through the slot one sees only black."],
    refs=[
        see("T399", "black slot of the left tempo fader", 14.4, 28, 14, 0, 1),
        see("T404", "black slot of the right tempo fader", 325.1, 28, 14, 0, 1),
        see("SIDE2", "crossfader slot", 180, 79.6, 8, 0, 1),
    ],
    build=["A black strip 1.6 mm under the top face, 1 mm larger than the slot on every side."],
    unknown=["kind and size of the fader"],
)

# ---- jog wheels ------------------------------------------------------------------------------------------------------------
P.part(
    "jog_collar",
    "White collar round the jog wheel",
    "panel",
    dict(
        dia=photo(60.4, "T399+T404+SIDE2+HD12", "foot of the slope", 0.4),
        h=photo(1.3, "T399+T404+SIDE2", "inner edge above the top face", 0.25),
    ),
    dims=dict(
        inner_dia=photo(57.2, "T399+T404+SIDE2+HD12", "edge of the opening", 0.3),
        floor_below_face=est(
            1.0, "under the wheel the gap is light grey, not black: a white floor in the shade; its depth is not visible", 0.8
        ),
    ),
    profile=dict(
        kind="revolve",
        what="ring: closed outline, radius and height above the top face; below 0 the white floor under the wheel",
        rz=[[30.2, 0], [28.6, 1.3], [28.6, -1.0], [25.5, -1.0], [25.5, -1.4], [30.2, -1.4], [30.2, 0]],
        c="photo",
        src="T399+T404+SIDE2",
        tol=0.25,
    ),
    look=dict(type="panel"),
    material="ABS (est), one moulding with the top cover",
    colour=WHITE,
    finish="satin white",
    detail=[
        "The gap round the wheel is no black ring: it looks mauve grey, #a6a4ae on the left close-up and #8a8ca8 in daylight."
    ],
    refs=[
        see("T399", "slope round the left jog", 54.45, JOG_Y, 31, 0, 3),
        see("HD12", "the collar from above in daylight", 285.05, JOG_Y, 31, 0, 3),
        see("SIDE2", "collar of the left jog", 54.45, JOG_Y, 31, 0, 3),
    ],
    build=[
        "Part of the top cover: a ring that slopes up from the top face to the edge of the opening, and a floor under the wheel."
    ],
)
RZ = [
    [0, 1.72],
    [27.6, 1.72],
    [27.75, 1.9],
    [27.75, 3.5],
    [27.4, 4.6],
    [27.0, 5.25],
    [25.6, 7.25],
    [24.7, 8.6],
    [24.1, 9.05],
    [23.8, 9.2],
    [23.55, 9.05],
    [23.45, 8.8],
    [23.1, 8.8],
    [23.08, 9.2],
    [0, 9.2],
]
# a facet is a flat cut: its lower edge runs 14 degrees along the band, its blade line rises from the tip (0 degrees) to the lip 18.9 degrees back; the leaf is the short flank behind that line
FACETS = cuts_round(13, (0, 27.3, 4.4), (-18.9, 24.3, 9.0), (-14, 27.35, 4.4), [[0, 0], [14, 0], [14, 7], [-7, 7], [-7, 1.7]], 13)
CHIPS = cuts_round(13, (0, 27.62, 3.9), (0, 27.49, 1.72), (13.5, 27.75, 1.72), [[0, 0], [9, 0], [9, 5], [0, 5]], 9)
P.part(
    "jog_rim",
    "Jog wheel, rim with twisted facets",
    "jog",
    dict(
        dia=photo(55.5, "T399+T404+T394+SIDE2", "largest width, up to 3.5 mm above the top face", 0.3),
        top_dia=photo(48.2, "T399+T404+T394+T379", "upper lip", 0.3),
        h=photo(9.2, "T379+T399+T404+T394", "lip above the top face", 0.2),
    ),
    dims=dict(
        opening_dia=photo(57.2, "T399+T404+SIDE2+HD12", "hole in the cover", 0.3),
        gap=photo(0.85, "T399+T404", "between wheel and collar", 0.3),
        lower_edge_h=photo(
            1.72,
            "T399+T434+T429+T419+SIDE2",
            "the black band ends here above the top face, a light gap is seen below it; same height in five pictures taken from 50 to 63 degrees",
            0.12,
        ),
        band_top_h=photo(4.25, "T399+T404", "line between the satin band and the glossy slope", 0.2),
        facet_count=photo(13, "HD12+T399+T404", "counted", 0),
        facet_pitch_deg=photo(27.7, "HD12+T399+T404", "360 / 13", 0.2),
        blade_tip=photo(
            27.3, "T399+T404+T379+SIDE2", "radius; the blade line of each facet ends on the band 4.4 above the top face", 0.3
        ),
        blade_top=photo(24.3, "T399+T404", "radius; the blade line starts at the lip, 9.0 above the top face", 0.3),
        blade_turn_deg=photo(18.9, "T399+SIDE2+T404", "the upper end lies this much further anticlockwise than the tip", 1.5),
        leaf_w=photo(
            1.3, "T399+HD12", "narrow leaf-shaped flank behind the blade line, widest half way up, closed at the tip", 0.3
        ),
        facet_foot_deg=photo(14, "HD12+T399", "the flat facet meets the band over this angle, anticlockwise of the tip", 2),
        edge_step=photo(
            0.26,
            "HD12+T399",
            "at each tip the edge of the wheel steps by this much: from above the slope moves out, at the foot of the band it moves in, both going clockwise",
            0.08,
        ),
        chip_deg=photo(
            13.5,
            "T379+SIDE2+T399+HD12",
            "three-cornered chip in the band: from the step at the tip it runs out clockwise over this angle",
            1.5,
        ),
        groove_w=photo(0.6, "HD12", "dark ring between lip and disc, thin bright line on the lip", 0.2),
        groove_depth=est(0.4, "only its darkness is seen", 0.3),
    ),
    profile=dict(
        kind="revolve",
        what="turned outline (radius, height above the top face), then 13 flat facets on the slope and 13 three-cornered chips in the band; the tip of the first blade points to the rear",
        rz=RZ,
        solids=[dict(rz=RZ)] + FACETS + CHIPS,
        c="photo",
        src="T379+T399+T404+T394+HD12",
        tol=0.2,
    ),
    look=dict(
        type="jog_wheel",
        style="jog_compact cone_twisted gloss",
        facets=13,
        facet_twist_deg=19,
        rim_color="#101014",
        top_color="#2a2931",
        top_finish="satin",
        hub_dia=17.1,
        hub_color=ORANGE,
        centre_dot_dia=2.7,
        centre_dot_color="#e1e9ee",
    ),
    material="plastic",
    colour="#101014 slope, #191b27 where it mirrors the light",
    finish="gloss black slope, satin upright band below it",
    detail=[
        "The same piece on both decks: the facets turn the same way, they are not mirrored.",
        "Thirteen flat facets run round the slope like a slow screw. Between two of them stands a narrow leaf-shaped flank: a sharp bright line on its lower side, a soft curve on its upper side, both meet in the tip.",
        "Below the facets stands an upright satin band, from 1.7 to about 4 above the top face.",
        "Under each tip the band has a fine upright step; clockwise of it a flat three-cornered chip runs out along a slanted line.",
        "From above the edge of the wheel is a very flat ratchet with 13 teeth, 0.26 mm deep.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, note="turns without end; top and ring are touch-sensitive"),
    mount="stands in the round opening of the cover, light grey gap all round",
    refs=[
        see("T399", "facets of the left wheel", 54.45, JOG_Y, 31, 0, 10),
        see("T404", "facets of the right wheel", 285.05, JOG_Y, 31, 0, 10),
        see("HD12", "the 13 facets from above", 54.45, JOG_Y, 31, 0, 10),
        see("SIDE2", "blades, band and chips, the largest picture of them", 54.45, JOG_Y, 31, 0, 10),
        ("T379", "side view"),
        ("M7", "top and ring"),
    ],
    build=[
        "Revolve the profile.",
        "Cut 13 flat facets: each plane holds the blade line (tip to lip) and meets the top of the band 14 degrees anticlockwise of the tip; the short flank on the other side of the line is the leaf.",
        "Cut 13 three-cornered chips into the band, 0.26 deep at the step under the tip, running out 13.5 degrees clockwise.",
        "Lay the disc on top.",
    ],
    unknown=["what is under the wheel", "the shaft"],
)
P.part(
    "jog_disc",
    "Jog wheel, touch disc",
    "jog",
    dict(dia=photo(46.1, "T399+T404+HD12", None, 0.3), h=photo(0.37, "T399+T404+T394", "stands above the lip of the rim", 0.15)),
    dims=dict(
        top_above_cover=photo(
            9.57, "T399+T404+T434+T429", "level of the orange print, fitted on both wheels: 9.61 and 9.56", 0.12
        ),
        centre_print_dia=photo(17.1, "T399+T404+T434+T429", "17.09 and 17.16", 0.15),
        centre_dot_dia=photo(2.7, "T399+T404+HD12", None, 0.2),
    ),
    profile=dict(
        kind="revolve", rz=[[0, 0], [23.05, 0], [23.05, 0.2], [22.85, 0.37], [0, 0.37]], c="photo", src="T399+T404", tol=0.15
    ),
    look=dict(type="jog_plate"),
    material="plastic",
    colour="#2a2931",
    finish="satin black, fine grain, thin bright line at the edge",
    printed="orange disc 17.1 mm wide in the middle with a white dot 2.7 mm wide; nothing else",
    detail=["Orange #f1a903, dot #e1e9ee."],
    refs=[
        see("HD12", "disc and centre print in daylight", 285.05, JOG_Y, 24, 9, 10),
        see("T399", "left disc", 54.45, JOG_Y, 24, 9, 10),
        see("T404", "right disc", 285.05, JOG_Y, 24, 9, 10),
    ],
    build=["Flat disc with a 0.2 mm edge radius.", "Print the orange disc and the white dot."],
    unknown=["thickness below the lip"],
)

# ---- knob and fader caps ---------------------------------------------------------------------------------------------------
KNOB = [
    [7.95, 0.55],
    [7.95, 1.5],
    [7.8, 2.5],
    [7.72, 3],
    [7.5, 3.5],
    [6.9, 4],
    [6.3, 4.5],
    [6.0, 5],
    [5.8, 6],
    [5.75, 7],
    [5.7, 8],
    [5.65, 9],
    [5.6, 10],
    [5.5, 11],
    [5.45, 12],
    [5.38, 13],
    [5.33, 14],
    [5.23, 15],
    [5.18, 16],
    [5.09, 17],
    [5.0, 17.95],
    [4.87, 18.25],
    [4.55, 18.35],
]
GROOVE = lambda deg: dict(
    path=[[round(v, 3) for v in on_wheel(deg, r + 0.1, z)] for r, z in ((5.8, 6.1), (5.45, 12), (5.05, 17.5))], dia=0.8, cut=True
)  # round-bottomed, 0.3 deep
# the rib is a round bar 1.77 thick: 0.65 above the flat top, 0.35 out of the side, half-round at both ends; its middle line is given from the skirt to the top
RIB_LINE = (
    [[0, -5.3, 4.3], [0, -5.2, 7], [0, -4.92, 12], [0, -4.53, 17.3]]
    + [
        [0, round(-3.71 - 0.815 * math.cos(math.radians(a)), 3), round(17.3 + 0.815 * math.sin(math.radians(a)), 3)]
        for a in (22.5, 45, 67.5, 90)
    ]
    + [[0, -2.215, 18.115]]
)
P.part(
    "knob",
    "Rotary knob",
    "knob",
    dict(
        dia=photo(11.6, "T409+T404+T424+T434+T429+T419", "body just above the skirt", 0.2),
        skirt_dia=photo(15.9, "T409+T404+T424+T434+T429+T419", None, 0.2),
        h=photo(
            18.35,
            "T409+T404+T424+T434+T429+T419+T379",
            "flat black top above the top face, silhouettes of four knobs in six pictures; the orange rib stands 0.65 higher",
            0.15,
        ),
        top_dia=photo(9.75, "T409+T404+HD12", "flat top", 0.2),
    ),
    dims=dict(
        gap_under_skirt=photo(0.55, "T379+T409", None, 0.2),
        skirt_h=photo(2.0, "T409+T404", "upright part of the skirt", 0.3),
        rib_w=photo(1.77, "T399+T404+T409+T434", "orange rib, a round bar; fitted on 19 views", 0.15),
        rib_above_top=photo(0.65, "T399+T404+T409+T434+T379", "fit 0.78, straight end photo 0.57", 0.15),
        rib_out_of_side=photo(0.35, "T399+T404+T409+T434", "the same from top to foot", 0.1),
        rib_top_h=KNOB_TOP,
        rib_start_r=photo(
            1.33, "T399+T404+T409+T434", "it begins this far from the middle of the top, with a half-round end", 0.2
        ),
        rib_corner_r=photo(1.7, "T399+T404+T409+T434", "over the edge", 0.4),
        rib_foot_h=photo(3.4, "T399+T404+T409+T434", "it runs down the side and ends half round in the skirt", 0.4),
        groove_count=photo(11, "T409+HD12", "counted; with the rib 12 places at 30 degrees", 0),
        groove_pitch_deg=photo(30, "T409+HD12", None, 1),
        groove_w=photo(0.8, "T409", None, 0.25),
        groove_z0=photo(6.1, "T409", None, 0.5),
        groove_z1=photo(17.5, "T409", None, 0.4),
        groove_depth=est(0.3, "fine lines, too small to measure", 0.2),
    ),
    profile=dict(
        kind="revolve",
        what="turned body (radius, height above the top face; the lower edge floats 0.55 mm), 11 upright grooves cut into it, and the orange rib; the rib points to the rear",
        rz=KNOB,
        solids=[dict(rz=KNOB)]
        + [GROOVE(30 * k) for k in range(1, 12)]
        + [
            dict(path=RIB_LINE, dia=1.77, colour=ORANGE),
            dict(ball=1.77, at=[0, -2.215, 17.23], colour=ORANGE),
            dict(ball=1.77, at=[0, -5.3, 3.415], colour=ORANGE),
        ],
        c="photo",
        src="T409+T404+T424+T434+T429+T419",
        tol=0.15,
    ),
    look=dict(
        type="knob", style="knob_pointer fluted ring", cap_color="#343440", body_color="#2d2b33", pointer_color=ORANGE, ribs=12
    ),
    material="plastic, soft touch (est)",
    colour="#2d2b33 body, #343440 top, rib #f1a903",
    finish="satin black, orange rib",
    maker_part='in the spare set "HERCULES DJC Mix Caps" (six knob caps, no number of their own)',
    detail=[
        "The six knobs are alike.",
        "A round skirt sweeps up in a soft curve into a slightly tapered body.",
        "The orange rib is a raised round bar: it starts 1.3 mm off the centre of the top, bends over the edge and runs down the side into the skirt. It is the highest point of the whole unit.",
        "Eleven fine upright grooves stand at the other 30 degree steps.",
    ],
    motion=dict(
        kind="rotate",
        axis="z",
        range_deg=photo(
            280,
            "T389+HD12",
            "end dots of the printed scale at 140 degrees left and right of the rear; on the shop photos the ribs stand a few degrees past the lower dot",
            3,
        ),
    ),
    mount="push fit on the shaft (est)",
    refs=[
        see("T409", "the six knobs close up", 169.75, 34, 26, 0, 19),
        see("HD12", "knob from above", 154.9, 26.35, 12, 0, 19),
        see("T404", "headphones knob", 214.1, 16.4, 12, 0, 19),
        ("CAPS", "the knob cap on its own"),
    ],
    build=[
        "Revolve the profile.",
        "Cut 11 grooves.",
        "Add the orange rib: a round bar over the top, round the edge, down to the skirt.",
    ],
    unknown=["shaft and bore", "depth of the grooves"],
)
# the two fader caps: the body that a wide and a narrow outline share, and the orange line as a thin plate through its middle
RIDGE = mirror(
    [
        [2.67, 13.6],
        [2.84, 13.26],
        [2.92, 12.42],
        [3.07, 11.41],
        [3.25, 10.23],
        [3.52, 9.05],
        [3.87, 8.04],
        [4.31, 7.03],
        [4.88, 6.10],
        [5.53, 5.27],
        [6.31, 4.51],
        [7.13, 4.03],
        [7.97, 3.70],
        [8.71, 3.41],
        [8.89, 2.32],
        [8.94, 1.15],
    ]
)
TEMPO_WIDE = [[-8.95, 1.15], [-8.9, 2.4], [-7.8, 13.2], [-7.5, 13.6], [7.5, 13.6], [7.8, 13.2], [8.9, 2.4], [8.95, 1.15]]
TEMPO_LINE = [
    [-8.98, 1.15],
    [-8.93, 2.4],
    [-7.83, 13.22],
    [-7.51, 13.64],
    [7.51, 13.64],
    [7.83, 13.22],
    [8.93, 2.4],
    [8.98, 1.15],
]
STEM = dict(w=photo(1.4, "T409+T404", "pale flat tongue under the crossfader cap", 0.4), d=est(4.0, "hidden by the cap", 2))
LINE = dict(line=True, line_color="#e9a604")
P.part(
    "tempo_cap",
    "Tempo fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(17.9, "T399+T404+T394+HD12", "across the slot, at the foot", 0.3),
            d=photo(18.0, "T379+T399+T394+HD12", "along the slot, at the foot", 0.3),
            h=photo(13.6, "T379+T399+T404+T394", "ridge above the top face", 0.15),
            color="#1c2027",
            finish="satin black",
            **LINE,
        )
    ),
    dims=dict(
        foot_above_cover=photo(1.15, "T379+T399+T394+T404", "its lower edge does not touch the cover", 0.2),
        ridge_d=photo(5.5, "T379+T399+T404", None, 0.2),
        ridge_w=photo(15.5, "T399+T404+T394", None, 0.3),
        line_w=photo(15.5, "T399+T404", "the line runs over the whole ridge", 0.3),
        line_d=photo(1.0, "T399+T404", None, 0.15),
        line_h=est(0.05, "filled groove, flush", 0.05),
        stem_w=est(1.4, "as the stem of the crossfader, which is visible", 0.5),
    ),
    profile=dict(
        kind="solids",
        what="narrow = seen from the left end (along the slot), wide = seen from the front; heights above the top face",
        narrow=RIDGE,
        wide=TEMPO_WIDE,
        solids=[
            dict(pts=TEMPO_WIDE, d=30, within=dict(pts=RIDGE, d=30, turn=90)),
            dict(pts=TEMPO_LINE, d=1.0, colour="#e9a604"),
            dict(box=[1.4, 4, 4], at=[0, 0, -2.4], colour="#c9bba6"),
        ],
        c="photo",
        src="T379+T399+T404+T394",
        tol=0.2,
    ),
    look=dict(type="pitch_fader"),
    material="plastic",
    colour="#1c2027",
    finish="satin black, orange line",
    maker_part='in the spare set "HERCULES DJC Mix Caps" (three fader caps)',
    detail=[
        "A saddle: an upright ridge in the middle, both sides sweep out to thin lips.",
        "The orange line runs along the ridge and straight down both ends to the foot.",
        "The ends lean in evenly from foot to ridge.",
    ],
    motion=dict(
        kind="slide",
        axis="y",
        travel_mm=photo(
            36.8, "T389+T434", "first to last mark of the scale; at the end stop the line stands on the last mark", 0.4
        ),
    ),
    refs=[
        see("T399", "left cap close up", 14.4, 54, 13, 0, 14),
        see("T404", "right cap close up", 325.1, 53.8, 13, 0, 14),
        ("T379", "side outline, straight on"),
        see("HD12", "cap from above", 14.4, 54, 13, 0, 14),
        ("CAPS", "the fader caps on their own"),
    ],
    build=[
        "Pull the narrow outline across the width and cut it with the wide outline.",
        "Round the edges 0.4 mm.",
        "Lay the orange line 1 mm wide along the ridge and down both ends.",
    ],
    unknown=["stem and underside"],
)
WEDGE = mirror(
    [
        [2.05, 14.2],
        [2.3, 13.9],
        [2.35, 13.5],
        [2.43, 12],
        [2.5, 11],
        [2.66, 10],
        [2.88, 9],
        [3.12, 8],
        [3.42, 7],
        [3.71, 6],
        [3.88, 5],
        [3.97, 4],
        [3.97, 2.1],
    ]
)
XF_WIDE = [[-9.0, 2.1], [-7.9, 13.4], [-7.6, 13.95], [-7.0, 14.2], [7.0, 14.2], [7.6, 13.95], [7.9, 13.4], [9.0, 2.1]]
XF_LINE = [[-8.7, 2.1], [-7.6, 13.3], [-7.35, 13.7], [-6.9, 13.9], [6.9, 13.9], [7.35, 13.7], [7.6, 13.3], [8.7, 2.1]]
P.part(
    "xfader_cap",
    "Crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(18.0, "T409+T419+T434+T429+HD12", "across the slot, at the foot", 0.3),
            d=photo(7.95, "T409+T434+T429+SIDE2", "along the slot, at the foot", 0.3),
            h=photo(14.2, "T434+T429+T419+T424+T409+T404", "top above the top face", 0.2),
            color="#1c2027",
            finish="satin black",
            **LINE,
        )
    ),
    dims=dict(
        foot_above_cover=photo(2.1, "T409+T434+T404+T394+T399", "its lower edge floats above the cover", 0.3),
        top_d=photo(4.6, "T434+T409+SIDE2", None, 0.2),
        top_w=photo(15.5, "T434+T409+SIDE2", None, 0.3),
        line_w=photo(15.5, "T409+T434", "the line runs over the whole top", 0.3),
        line_d=photo(0.9, "T409+T434", None, 0.15),
        groove=photo(0.3, "SIDE2+T409", "the line lies this deep in a groove that parts the cap in two halves", 0.2),
        stem_w=STEM["w"],
        stem_d=STEM["d"],
    ),
    profile=dict(
        kind="solids",
        what="wide = seen along the slot (18 mm side), narrow = seen from the front (8 mm side); heights above the top face; x runs across the slot",
        wide=XF_WIDE,
        narrow=WEDGE,
        solids=[
            dict(pts=XF_WIDE, d=30, within=dict(pts=WEDGE, d=30, turn=90)),
            dict(box=[30, 0.9, 30], at=[0, 0, 0], cut=True),
            dict(pts=XF_LINE, d=0.92, colour="#e9a604"),
            dict(box=[1.4, 4, 5], at=[0, 0, -2.4], colour="#c9bba6"),
        ],
        c="photo",
        src="SIDE2+T434+T429+T409",
        tol=0.2,
    ),
    look=dict(type="crossfader"),
    material="plastic",
    colour="#1c2027",
    finish="satin black, orange line",
    maker_part='in the spare set "HERCULES DJC Mix Caps" (three fader caps)',
    detail=[
        "Slim wedge with hollow flanks: straight at the top, flaring out between 11 and 5 mm.",
        "The orange line runs over the top and down both ends in a groove between two equal halves.",
        "A flat pale stem shows under the cap on the close-up.",
    ],
    motion=dict(kind="slide", axis="x", travel_mm=photo(37.15, "T389+T434", "first to last mark of the scale", 0.4)),
    refs=[
        see("T409", "cap close up", 169.75, 79.5, 12, 0, 15),
        see("SIDE2", "end face, groove and flank, white cap of the Orange Edition", 159.7, 79.8, 12, 0, 15),
        see("T434", "cap from the front right", 169.75, 79.5, 12, 0, 15),
        ("CAPS", "the fader caps on their own"),
    ],
    build=[
        "Pull the narrow outline along the 18 mm side and cut it with the wide outline.",
        "Round the edges 0.3 mm.",
        "Groove and orange line over the top and down both ends.",
    ],
    unknown=["stem below the cover"],
)

# ---- keys and pads ---------------------------------------------------------------------------------------------------------
# A key is a milky block that glows; its top carries a black print with see-through letters, a rim of the block stays free round it.
KEY_H = photo(1.85, TOPS, "level of the printed top, fitted on 22 keys in 4 to 9 pictures each: 1.70 to 1.90", 0.08)
LIT = dict(
    pad="#559eff",
    key_mode="#e1e8ec",
    key_sync="#ff6979",
    key_cue="#f08851",
    key_play="#00fd8d",
    key_phones_1="#2fbcff",
    key_right_round="#2fbcff",
)  # rims in the maker's straight picture
LETTER = dict(
    LIT, key_mode="#f4f8fa", key_cue="#ff8c55", key_phones_1="#17d2ff", key_right_round="#17d2ff", key_shift=INK
)  # letters in the same picture and the close-ups
KEY_STEPS = [[0, -2.0], [0, 1.25], [0.2, 1.65], [0.6, 1.85]]  # sides go 2 mm down into the opening; soft bevel 0.6


def key(id, name, refs, words="", rim=MILK, look=None, detail=(), kind="button"):
    w, d, pw, pd, half = KEY_SIZE[id]
    P.part(
        id,
        name,
        kind,
        dict(
            w=photo(w, UNLIT, "block at the level of the cover, unlit", 0.2),
            d=photo(d, UNLIT, "block at the level of the cover, unlit", 0.2),
            h=KEY_H,
            corner_r=photo(0.6, UNLIT, "plain corners", 0.25),
        ),
        dims=dict(
            opening_w=photo(w + 0.6, UNLIT, "cut in the cover", 0.2),
            opening_d=photo(d + 0.6, UNLIT, "cut in the cover", 0.2),
            opening_corner_radii=ends(d + 0.6, half, 0.9),
            corner_radii=ends(d, half, 0.6),
            print_w=photo(pw, TOPS, "black print on the top", 0.1),
            print_d=photo(pd, TOPS, "black print on the top", 0.1),
            print_corner_radii=ends(pd, half, 0.3),
            top_bevel=photo(0.6, UNLIT, "the sides lean in; the milky rim round the print is 0.7 to 0.9 wide from above", 0.25),
        ),
        profile=dict(
            kind="solids",
            base="the top face; below 0 the part inside the opening",
            what="milky block (drawn lit), black print on its top; the letters are printed at level 1.85",
            solids=[
                block(w, d, KEY_STEPS, half, colour=LIT[id], glow=0.55),
                block(pw, pd, [[0, 1.6], [0, 1.87]], half, 0.3, colour="#2a282d"),
            ],
            c="photo",
            src="HD12+" + TOPS,
            tol=0.2,
        ),
        look=dict(
            dict(type="button", style="framed"),
            light=LIT[id],
            cap_color="#2a282d",
            hole=dict(w=round(w + 0.6, 2), d=round(d + 0.6, 2)),
            **(look or {}),
        ),
        material="milky translucent plastic with a printed top",
        colour=f"{rim} milky block, #2a282d print",
        finish="satin",
        light=dict(
            colour=LIT[id], where="rim and letters glow, the black print stays dark", off=f"rim {rim}, letters #6b696f to #848186"
        ),
        printed=words,
        detail=["Off, the block is light grey and the letters mid grey; colour comes only from the light.", *detail],
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "rubber or tact switch under the key; not visible", 0.3)),
        refs=refs,
        build=[
            "Block with the corner radii of corner_radii, sides leaning in to a 0.6 mm bevel.",
            "Black print 0.02 mm thick on the top, letters cut out so that the light shines through.",
            "Opening in the cover 0.3 mm larger all round.",
        ],
        unknown=["travel", "depth below the cover"],
    )


key(
    "pad",
    "Performance pad",
    [
        see("HD12", "pads in daylight, off", 113.25, 68.1, 25, 0, 2),
        see("SIDE2", "pads, sides and edges", 113.25, 68.1, 25, 0, 2),
        see("T404", "pads lit", 226.25, 68.1, 25, 0, 2),
        ("M12", "number 17"),
    ],
    "its number, 1 to 4, in the rear left corner",
    "#82868d",
    dict(type="performance_pad", style="pad_rgb framed", photo_color="#559eff"),
    ["Four on each deck, two by two."],
    "pad",
)
key(
    "key_mode",
    "Mode key (HOT CUE, SAMPLER)",
    [
        see("HD12", "mode keys in daylight, off", 113.25, 38.5, 24, 0, 2),
        see("T404", "mode keys lit", 226.25, 38.5, 24, 0, 2),
        ("M12", "number 15"),
    ],
    "HOT CUE or SAMPLER",
    "#9fa0a6",
)
key(
    "key_sync",
    "SYNC key, left end half round",
    [
        see("T399", "transport keys lit", 44.35, KEY_Y, 36, 0, 2),
        see("SIDE2", "the three keys", 44.35, KEY_Y, 36, 0, 2),
        ("M6", "number 3"),
    ],
    "SYNC",
    "#94979d",
)
key(
    "key_cue",
    "CUE key",
    [
        see("HD12", "CUE and PLAY in daylight, off", 56.3, KEY_Y, 24, 0, 2),
        see("T399", "transport keys lit", 44.35, KEY_Y, 36, 0, 2),
        ("M6", "number 4"),
    ],
    "CUE",
    "#94979d",
)
key(
    "key_play",
    "Play / pause key, right end half round",
    [
        see("HD12", "CUE and PLAY in daylight, off", 56.3, KEY_Y, 24, 0, 2),
        see("T404", "transport keys lit", 295.15, KEY_Y, 36, 0, 2),
        ("M6", "number 5"),
    ],
    "play / pause icon",
    "#94979d",
)
key(
    "key_phones_1",
    "Headphones key of deck 1, left end half round",
    [
        see("HD12", "headphones and SHIFT keys, off", 102.25, 16.5, 14, 0, 2),
        see("SIDE2", "both keys", 102.25, 16.5, 14, 0, 2),
        ("M12", "number 7"),
    ],
    "headphones icon",
    MILK,
)
key(
    "key_right_round",
    "Headphones key of deck 2 and VINYL key, right end half round",
    [
        see("HD12", "headphones and VINYL keys, off", 237.25, 16.5, 14, 0, 2),
        see("T404", "both keys lit", 237.25, 16.5, 14, 0, 2),
        ("M12", "numbers 8 and 9"),
    ],
    "headphones icon, or VINYL",
    MILK,
)
P.part(
    "key_shift",
    "SHIFT key, left end half round",
    "button",
    dict(
        w=photo(17.6, UNLIT, "block at the level of the cover", 0.2),
        d=photo(8.25, UNLIT, "block at the level of the cover", 0.2),
        h=photo(1.85, TOPS + "+HD12", "level of its letters, as the key behind it", 0.15),
        corner_r=photo(0.6, UNLIT, "plain corners", 0.25),
    ),
    dims=dict(
        opening_w=photo(18.2, UNLIT, "cut in the cover", 0.2),
        opening_d=photo(8.85, UNLIT, "cut in the cover", 0.2),
        opening_corner_radii=ends(8.85, "left", 0.9),
        corner_radii=ends(8.25, "left", 0.6),
        top_bevel=photo(0.6, UNLIT, "the sides lean in", 0.25),
    ),
    profile=dict(
        kind="solids",
        base="the top face; below 0 the part inside the opening",
        solids=[block(17.6, 8.25, KEY_STEPS, "left")],
        c="photo",
        src=UNLIT,
        tol=0.2,
    ),
    look=dict(type="button", style="grey", cap_color="#cacdd2", photo_color="#cacdd2", hole=dict(w=18.2, d=8.85)),
    material="plastic",
    colour="#cacdd2",
    finish="satin light grey, dark letters",
    printed="SHIFT in dark letters #1b1a20; no black field",
    detail=["The only key without a black print. No picture shows it clearly lit."],
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "rubber or tact switch under the key; not visible", 0.3)),
    refs=[
        see("HD12", "headphones and SHIFT keys", 102.25, 16.5, 14, 0, 2),
        see("T399", "SHIFT key", 102.25, 23.2, 12, 0, 2),
        ("M12", "number 6"),
    ],
    build=[
        "Block with one half-round end and a 0.6 mm bevel.",
        "Print SHIFT on the top.",
        "Opening in the cover 0.3 mm larger all round.",
    ],
    unknown=["travel", "depth below the cover", "whether it has a light"],
)
P.part(
    "key_pair",
    "Round FILTER / BASS key with the Bluetooth light",
    "button",
    dict(dia=photo(7.7, UNLIT, None, 0.25), h=photo(1.7, "SIDE2+T409+T434", "edge fitted between 1.5 and 1.85", 0.3)),
    dims=dict(opening_dia=photo(8.3, UNLIT, "cut in the cover", 0.2), top_bevel=photo(0.5, "SIDE2", "soft edge", 0.25)),
    profile=dict(
        kind="solids",
        base="the top face; below 0 the part inside the opening",
        solids=[dict(rz=[[0, -2], [3.85, -2], [3.85, 1.2], [3.7, 1.55], [3.35, 1.7], [0, 1.7]], colour="#f4f6fa", glow=0.4)],
        c="photo",
        src="SIDE2+HD12",
        tol=0.25,
    ),
    look=dict(type="button", style="round_icon", light="#f4f6fa", cap_color="#c4c5cd", hole_dia=8.3),
    material="milky translucent plastic",
    colour="#c4c5cd",
    finish="satin, no print",
    light=dict(colour="#f4f6fa", where="the whole key", off="light grey #c4c5cd"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "rubber or tact switch under the key; not visible", 0.3)),
    refs=[
        see("HD12", "the key in daylight, off", 169.75, 8.8, 9, 0, 2),
        see("T409", "the key behind the knobs", 169.75, 8.8, 9, 0, 2),
        see("SIDE2", "the key", 169.75, 8.8, 9, 0, 2),
        ("M12", "number 11"),
    ],
    build=["Low cylinder with a soft edge in a round opening."],
    unknown=["travel"],
)

# ---- left end --------------------------------------------------------------------------------------------------------------
STD_C = "std:usb_c_receptacle"
P.part(
    "usb_c",
    "USB type C port",
    "socket",
    dict(
        w=photo(9.0, "T379+T394", "metal shell; 8.94 by its standard", 0.15),
        hgt=photo(3.17, "T379+T394", "metal shell; 3.16 by its standard", 0.15),
        recess=photo(0.4, "T394", "the shell ends just inside the wall", 0.4),
    ),
    dims=dict(
        recess_w=photo(9.7, "T379+T394", "dark hole, half in the orange tab, half in the white wall", 0.2),
        recess_h=photo(3.8, "T379+T394", "dark hole, half in the orange tab, half in the white wall", 0.2),
        inner_w=tp(8.34, STD_C, "8.33 on the photo", 0.02),
        inner_h=tp(2.56, STD_C, "2.61 on the photo", 0.02),
        tongue_w=tp(6.7, STD_C, "5.9 at its tip; 6.07 on the photo", 0.05),
        tongue_h=tp(0.7, STD_C, None, 0.05),
        tongue_behind_front=tp(0.35, STD_C, None, 0.05),
        floor_behind_front=tp(4.8, STD_C, None, 0.1),
    ),
    profile=dict(
        kind="solids",
        base="the face of the wall; the port lies behind it",
        what="seen from outside: x along the wall, y down",
        solids=[
            dict(
                xy=corners(8.94, 3.16, 1.58, 1.58, 1.58, 1.58),
                holes=[corners(8.34, 2.56, 1.28, 1.28, 1.28, 1.28)],
                h=6.6,
                at=[0, 0, -7.0],
                metal=True,
                colour="#a9abae",
            ),
            dict(xy=corners(8.4, 2.6, 1.3, 1.3, 1.3, 1.3), h=1.6, at=[0, 0, -6.8], colour="#101012"),
            dict(box=[6.7, 0.7, 4.45], at=[0, 0, -5.2], r=0.2, colour="#1a1a1c"),
            dict(
                xy=corners(13, 7, 1, 1, 1, 1),
                holes=[corners(8.94, 3.16, 1.58, 1.58, 1.58, 1.58)],
                h=1,
                at=[0, 0, -4],
                colour="#0c0b0d",
            ),
        ],
        c="photo",
        src="T379+T394+" + STD_C,
        tol=0.15,
    ),
    look=dict(type="socket", style="usb_c"),
    material="steel shell, black tongue",
    colour="#a9abae shell, #101012 tongue",
    finish="plated",
    standard="usb_c_receptacle",
    detail=[
        "Only for power: the sound and the control data go over Bluetooth.",
        "The dark hole round it is 0.35 mm wider than the shell on every side.",
    ],
    refs=[("T379", "port straight on"), ("T394", "port and orange tab"), ("M17", "drawing of the left end")],
    build=["Use the shared USB-C receptacle.", "Dark hole 9.7 x 3.8 mm with half-round ends round it."],
)

# ---- what comes in the box -------------------------------------------------------------------------------------------------
BOXPIC = "laid on the desk through the solved camera"
LOOSE = json.load(open(f"{RAW}/work/accessories.json"))  # outlines and paths read on that photo
ARM = [[0, 0], [64.6, 0], [68.8, 29.4], [0, 18.1]]
RIVETS = ((76.5, 17.3), (74.2, 5.5), (98.8, 17.6), (100.1, 6.2))
STAND = (88.3, 128.9)  # the pin of the hinge on the top view
P.part(
    "stand_arm",
    "Folding stand, white arm",
    "other",
    dict(
        w=photo(68.8, "T374", "from the pin of the hinge, " + BOXPIC, 2),
        d=photo(3.2, "T374", "thickness, fitted with the outline of the black end", 0.4),
        h=photo(29.4, "T374", "end that joins the black part", 1.5),
    ),
    dims=dict(low_end_h=photo(18.1, "T374", "height at the hinge", 1.5)),
    profile=dict(
        kind="solids",
        what="arm standing on the desk seen from the side: x from the hinge, height above the desk; the middle of its thickness is 0",
        solids=[dict(pts=ARM, d=3.2, round=0.4)],
        c="photo",
        src="T374",
        tol=1.5,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#eceaf0",
    finish="satin white",
    detail=[
        "Two arms hinged at one end; opened to a V they carry a phone or a tablet, folded they lie together with their inner faces: the pin stands in the plane of these faces.",
        "Limit 1 kg.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=photo(48.7, "T374", "angle between the arms as opened in the photo", 2)),
    refs=[
        see("T374", "open stand beside the unit", 85, 170, 60, -25, 10),
        ("M4", "drawing of the stand"),
        ("STAND", "in use and folded"),
        ("BOX", "the open stand from its other side"),
    ],
    build=["Pull the outline 3.2 mm across.", "Both arms meet in the hinge barrel (piece stand_hinge)."],
    unknown=["how the two arms interlock in the hinge"],
)
P.part(
    "stand_hinge",
    "Folding stand, hinge",
    "hinge",
    dict(
        dia=photo(7.3, "T374+T414", "white barrel at the corner", 0.8),
        h=photo(18.1, "T374", "as high as the low end of the arms", 1.5),
    ),
    dims=dict(pin_dia=photo(3.2, "T374+T414", "round end of the pin seen on the top", 0.6)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[7.3, 18.1], bevel=0.4),
            dict(rz=[[1.45, 18], [1.65, 18], [1.65, 18.17], [1.45, 18.17], [1.45, 18]], colour="#c9c6d0"),
        ],
        c="photo",
        src="T374+T414",
        tol=0.8,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#eceaf0",
    finish="satin white",
    refs=[see("T374", "top of the hinge", *STAND, 12, -25, -3), ("T414", "hinge from the front right")],
    build=["Upright barrel at the point where the two arms meet, a pin through its middle."],
    unknown=["how the two arms interlock"],
)
P.part(
    "stand_end",
    "Folding stand, black end with the hook",
    "other",
    dict(
        w=photo(42.4, "T374", BOXPIC, 1.5),
        d=photo(3.2, "T374", "thickness, fitted with the outline", 0.4),
        h=photo(30.2, "T374", "peak beside the arm", 1.5),
    ),
    dims=dict(
        notch_w=photo(18, "T374", "gap that holds the edge of the phone", 2),
        notch_floor_h=photo(12, "T374", None, 1.5),
        corner_r=photo(9, "T374", "outer end; the foot corner has 9 to 14, the peak 14", 3),
        small_hole_xz=[87.7, 5.9],
        rivet_dia=photo(5, "T374", "four white rivets", 0.8),
        rivets_xz=[list(q) for q in RIVETS],
    ),
    profile=dict(
        kind="solids",
        what="seen from the side: x from the pin of the hinge, height above the desk; the middle of its thickness is 0",
        pts=LOOSE["stand end"],
        solids=[dict(pts=LOOSE["stand end"], d=3.2, round=0.4), dict(cyl=[2.0, 8], at=[87.7, -4, 5.9], axis=[0, 1, 0], cut=True)]
        + [dict(cyl=[5, 4.0], at=[x, -2.0, z], axis=[0, 1, 0], bevel=0.3, colour="#eceaf0") for x, z in RIVETS],
        c="photo",
        src="T374",
        tol=1,
    ),
    look=dict(type="other"),
    material="plastic with rubber (est)",
    colour="#1d1c20",
    finish="matt black",
    detail=["The outline was fitted on the dark area of the photo: 1866 pixels, 84 off."],
    refs=[
        see("T374", "black ends of the open stand", 85, 170, 60, -25, 10),
        ("T414", "phone resting in the hooks"),
        ("M4", "drawing of the stand"),
    ],
    build=["Pull the outline 3.2 mm across.", "Four white rivets join it to the arm."],
    unknown=["whether the notch is lined with rubber"],
)

CABLE = [
    see("T374", "cables beside the unit", 235, 175, 80, -25, -20),
    ("BOX", "plugs and cords"),
    ("M4", "list of what is in the box"),
]
SPLIT = [
    see("T374", "splitter cable", 310, 170, 50, -25, -20),
    ("M22", "drawing: which plug goes where"),
    ("BOX", "plugs and cords"),
]
BLACK, GREEN = "#17161a", "#056c58"
along = lambda q, x, z, **k: dict(q, at=[round(x, 2), 0, z], axis=[1, 0, 0], **k)  # a solid that lies along x


def relief(x1, long, r0, r1, z, rings, pitch, wide):
    """bend relief of a cord: a cone from the cord (radius r0) to the body at x1 (radius r1) with rings that stand 0.6 out of it"""
    at_ = lambda u: r0 + (r1 - r0) * u / long
    return [
        along(
            dict(
                rz=[
                    [0, 0],
                    [r0 - 0.6, 0],
                    [at_(rings * pitch) - 0.6, rings * pitch - 0.1],
                    [at_(rings * pitch), rings * pitch],
                    [r1, long],
                    [0, long],
                ]
            ),
            x1 - long,
            z,
        )
    ] + [
        along(dict(rz=[[0, 0], [at_(k * pitch), 0], [at_(k * pitch + wide), wide], [0, wide]]), x1 - long + k * pitch, z)
        for k in range(rings)
    ]


def plug(id, name, w, d, h, why, colour, refs, solids, build, dims, tol=1.0):
    """a plug or socket that lies on the desk, its contacts toward +x, its cord toward -x; 0,0 = the middle of the body"""
    read = lambda v, n: v if isinstance(v, Num) else n
    P.part(
        id,
        name,
        "other",
        dict(
            w=read(w, photo(w, "T374", "length of the body without bend relief and contacts, " + BOXPIC, 1.5)),
            d=read(d, photo(d, "T374", "width, " + BOXPIC, tol)),
            h=read(h, est(h, why, 1.5)),
        ),
        dims=dims,
        profile=dict(kind="solids", what="contacts toward +x, cord toward -x", solids=solids, c="photo", src="T374", tol=1.5),
        look=dict(type="other"),
        material="moulded plastic",
        colour=colour,
        finish="satin",
        refs=refs,
        build=build,
    )


long_ = lambda v, tol=1.0: photo(v, "T374", BOXPIC, tol)
PLUG = see("SIDE2", "the same plug in the port, large: body, rings and shell", -20, 19, 21, -15, -8)
plug(
    "usb_c_plug",
    "Power cable, USB-C plug",
    photo(23.2, "SIDE2", "fitted on its front and rear outline where it is plugged in; 24.0 on T374", 0.4),
    photo(11.9, "SIDE2", "the same fit", 0.4),
    photo(5.3, "SIDE2", "the same fit", 0.3),
    None,
    BLACK,
    [PLUG] + CABLE,
    relief(-11.6, 9.0, 3.0, 3.0, 2.65, 4, 2.3, 1.4)
    + [
        along(dict(inset=[[0.4, 0], [0, 0.4], [0, 22.7], [0.5, 23.2]], w=11.9, d=5.3, r=1.8), -11.6, 2.65),
        along(dict(inset=[[0, 0], [0, 6.15]], w=8.25, d=2.4, r=1.2), 11.6, 2.65, metal=True, colour="#b8babd"),
        along(dict(inset=[[0, 0], [0, 6]], w=7.0, d=1.2, r=0.4), 11.9, 2.65, colour="#0b0b0d"),
    ],
    [
        "Rounded block 23.2 mm long, bend relief with four rings, metal shell at the front.",
        "Plugged in, the block stands 2.0 mm off the wall of the unit.",
    ],
    dict(
        corner_r=photo(1.8, "SIDE2", "the same fit", 0.3),
        relief_len=photo(9.0, "SIDE2+T374", "8.6 and 9.4", 0.6),
        relief_dia=photo(6.0, "SIDE2+T374", "over the rings", 0.3),
        gap_when_plugged_in=photo(2.0, "SIDE2", "between its front and the wall", 0.3),
        shell_len=long_(6.15, 0.8),
        shell_w=est(8.25, "has to fit the standard opening of 8.34 x 2.56 mm (usb_c_receptacle in the parts library)", 0.1),
        shell_h=est(2.4, "the same", 0.1),
    ),
)
plug(
    "usb_a_plug",
    "Power cable, USB-A plug",
    32.8,
    14.0,
    8,
    "usual thickness of such a plug; the lit side face on the photo is about that high",
    BLACK,
    CABLE,
    relief(-16.6, 6.2, 3.3, 3.3, 4, 2, 2.6, 1.8)
    + [
        dict(
            xy=[[-16.6, -5.45], [-9.4, -5.45], [-7.2, -7], [16, -7], [16, 7], [-7.2, 7], [-9.4, 5.45], [-16.6, 5.45]],
            h=8,
            round=0.8,
        ),
        along(dict(inset=[[0, 0], [0, 12.3]], w=12.0, d=4.5, r=0.4), 16, 4, metal=True, colour="#b8babd"),
        along(dict(inset=[[0, 0], [0, 12]], w=11.0, d=1.9, r=0.2), 17.5, 4.8, cut=True),
        *[dict(box=[2.3, 2.3, 3], at=[21.2, y, 5.8], cut=True) for y in (-3, 3)],
        along(dict(inset=[[0, 0], [0, 11.8]], w=11.0, d=1.8, r=0.2), 16, 3.0, colour="#e4e2dc"),
    ],
    ["Rounded block with a narrower neck, sloped shoulders between them, metal shell with two square holes at the front."],
    dict(
        neck_w=long_(10.9),
        shoulder_x=[-9.4, -7.2],
        relief_len=long_(6.2),
        relief_dia=long_(6.6, 0.8),
        shell_len=long_(12.3),
        shell_w=photo(11.5, "T374", "the standard shell is 12.0: the photo is right within 4 %; 12.0 is used", 0.6),
        shell_h=est(4.5, "has to fit the standard opening of 5.12 mm (usb_a_receptacle in the parts library)", 0.2),
        shell_holes=long_(2.3, 0.5),
    ),
)
PIN = [
    [0, 0],
    [1.95, 0],
    [1.95, 0.9],
    [1.75, 0.9],
    [1.75, 12.0],
    [1.25, 12.9],
    [1.25, 13.4],
    [1.65, 13.9],
    [0.9, 14.5],
    [0, 14.7],
]
plug(
    "mini_plug",
    "Splitter cable, 3.5 mm stereo plug",
    17.7,
    9.8,
    7.8,
    "flat grip, as high as its front collar is wide",
    BLACK,
    SPLIT,
    relief(-8.9, 14, 2.1, 3.1, 3.9, 5, 2.1, 1.4)
    + [
        dict(xy=[[-11.6, -3], [-6.9, -4.9], [4.7, -4.9], [4.7, 4.9], [-6.9, 4.9], [-11.6, 3]], h=7.6, at=[0, 0, 0.1], round=1.2),
        along(dict(cyl=[7.5, 4.9], bevel=0.3), 4.5, 3.9),
        along(dict(rz=PIN), 9.4, 3.9, metal=True, colour="#c4c1ba"),
    ]
    + [along(dict(cyl=[3.56, 0.6]), 9.4 + x, 3.9, colour="#101012") for x in (5.6, 8.7)],
    [
        "Flat grip with sloped shoulders and a round collar in front of it.",
        "Plug pin with two dark rings: three contacts.",
        "Two cords leave the ribbed relief.",
    ],
    dict(
        relief_len=long_(14),
        relief_dia=[4.2, 6.2],
        collar_dia=long_(7.5, 0.6),
        pin_len=long_(14.7),
        pin_dia=est(3.5, "has to fit the 3.5 mm sockets of phones and headphones", 0.1),
        pin_rings=photo(2, "T374", "two dark rings, 8.8 and 5.6 mm behind the tip", 0),
    ),
)
SOCKET = relief(-13.6, 14.6, 2.5, 3.85, 5.8, 5, 2.1, 1.4) + [
    along(
        dict(
            rz=[
                [0, 0],
                [3.85, 0],
                [5.8, 1.6],
                [5.8, 21.8],
                [5.6, 21.9],
                [5.6, 22.2],
                [5.8, 22.3],
                [5.8, 24.7],
                [5.1, 25.4],
                [0, 25.4],
            ]
        ),
        -13.6,
        5.8,
    ),
    along(dict(rz=[[0, 0], [4.05, 0], [4.05, 2.9], [3.7, 3.2], [0, 3.2]]), 11.8, 5.8, metal=True, colour="#c4c1ba"),
    along(dict(cyl=[3.6, 8]), 7.2, 5.8, cut=True),
    along(dict(cyl=[3.6, 0.5]), 7.2, 5.8, colour="#0b0b0d"),
]
for id, name, colour, words in (
    (
        "split_socket_green",
        "Splitter cable, green headphones socket",
        GREEN,
        "Round body, a metal nose with a 3.5 mm hole at the front, ribbed relief at the cord.",
    ),
    ("split_socket_black", "Splitter cable, black speaker socket", BLACK, "The same body in black."),
):
    plug(
        id,
        name,
        25.4,
        11.6,
        11.6,
        "round body, as high as it is wide",
        colour,
        SPLIT,
        SOCKET,
        [words],
        dict(
            relief_len=long_(14.6),
            relief_dia=[5.0, 7.7],
            nose_dia=long_(8.1, 0.6),
            nose_len=long_(3.2),
            hole_dia=photo(3.6, "T374", "dark hole; takes a 3.5 mm plug", 0.3),
            ring_line=long_(2.4, 0.6),
        ),
        0.6,
    )
HOME = dict(usb_cord=(200, 160), splitter_cord=(305, 150))  # the point the two paths count from


def cord(name, home, z, first, last):
    """middle line of a cord, joined to the ends of its bend reliefs and drawn as a smooth curve through the points that were read"""
    L = [first] + [[q[0], q[1], q[2] if len(q) > 2 else z] for q in LOOSE[name]] + [last]
    L = [L[0]] + L + [L[-1]]
    curve = lambda a, b, c, d, t: b + 0.5 * t * (c - a + t * (2 * a - 5 * b + 4 * c - d + t * (3 * (b - c) + d - a)))
    smooth = [[curve(*q, t / 3) for q in zip(*L[i : i + 4])] for i in range(len(L) - 3) for t in range(3)] + [last]
    return [[round(x - home[0], 1), round(y - home[1], 1), round(h, 1)] for x, y, h in smooth]


P.part(
    "usb_cord",
    "Power cable, cord",
    "cable",
    dict(dia=photo(3.25, "SIDE2", "thickness of the cord beside the plugged-in unit; 3.6 on the smaller T374", 0.2)),
    dims=dict(
        length=photo(1130, "T374", "followed through its three and a half turns; not stated by the maker", 60),
        coil_dia=photo(105, "T374", "outside of the coil as it lies in the photo", 6),
    ),
    profile=dict(
        kind="solids",
        base="the desk; the point is x 200, y 160 of the top view",
        solids=[dict(path=cord("usb cord", HOME["usb_cord"], 1.63, [149.9, 208.4, 2.65], [251.3, 195, 3.6]), dia=3.25)],
        c="photo",
        src="T374",
        tol=3,
    ),
    look=dict(type="other"),
    material="soft plastic",
    colour=BLACK,
    finish="matt black",
    refs=[PLUG] + CABLE,
    detail=["On the photo a thin black tie holds the coil together; it is packing and was left out."],
    build=["Round cord along the path, from the USB-C plug to the USB-A plug. It can lie in any shape."],
)
P.part(
    "splitter_cord",
    "Splitter cable, two cords",
    "cable",
    dict(dia=photo(1.7, "T374", "thickness of one cord, " + BOXPIC, 0.4)),
    dims=dict(length=photo(120, "T374", "from the plug to a socket: 128 to the green one, 109 to the black one", 12)),
    profile=dict(
        kind="solids",
        base="the desk; the point is x 305, y 150 of the top view",
        solids=[
            dict(path=cord("splitter cord green", HOME["splitter_cord"], 1.2, [281.0, 144.4, 3.4], [318.6, 190.6, 5]), dia=1.7),
            dict(path=cord("splitter cord black", HOME["splitter_cord"], 1.2, [281.4, 144.6, 3.4], [326.0, 185.3, 5]), dia=1.7),
        ],
        c="photo",
        src="T374",
        tol=3,
    ),
    look=dict(type="other"),
    material="soft plastic",
    colour=BLACK,
    finish="matt black",
    refs=SPLIT,
    build=["Two thin round cords from the 3.5 mm plug to the two sockets. They can lie in any shape."],
)

# ==== 6. PLACES =============================================================================================================
MEAN = "mean of five pictures of four units, mirrored about x 169.75; single units sit up to 0.45 mm off"
at = lambda x, y, tol=0.3, src=TOPS + "+HD12", how=MEAN: (photo(x, src, how, tol), photo(y, src, how, tol))
low = lambda x, y: at(x, y, 0.35, "T384", "read on the straight photo of the underside")
mid = photo(CX, "T434+T429+T384", "middle of the case", 0.2), photo(CY, "T434+T429+T384", "middle of the case", 0.2)

P.place("bottom_case", "body", *mid, FOOT)
P.place("top_cover", "cover", *mid, SEAM)
# the end walls lean 0.7 degrees: the tabs lie in that slanted face
for id, part, side, (y, z), note in (
    ("left.tab_usb", "case_tab_usb", -1, TAB_USB, ""),
    ("left.tab_arch", "case_tab_arch", -1, TAB_ARCH, ""),
    ("right.tab_arch", "case_tab_arch", 1, TAB_ARCH, "; taken from the left end and checked on T434 and T404"),
):
    lean = round((z - 5.05) * 0.25 / 20.2, 3)
    P.place(
        part,
        id,
        -0.25 + lean if side < 0 else 339.75 - lean,
        photo(y, "T379+T394", None, 0.2),
        photo(z, "T379+T394", "middle of the tab above the desk", 0.2),
        parent="body",
        face="left" if side < 0 else "right",
        axis=(side * 0.99993, 0, 0.0122),
        note="the point is the middle of the tab on the face of the wall" + note,
    )
for n, (x, y) in enumerate(((5.75, 10.5), (333.75, 10.5), (5.75, 87.7), (333.75, 87.7)), 1):
    P.place("foot_collar", f"foot_collar_{n}", *low(x, y), photo(0.85, "T379", None, 0.15), parent="body")
    P.place("foot", f"foot_{n}", *low(x, y), 0, parent="body")
for n, (x, y) in enumerate(SCREWS, 1):
    P.place(
        "case_screw",
        f"case_screw_{n}",
        *low(x, y),
        est(4.85, "face of the head, 3 mm up in its hole; the depth is not visible", 2),
        parent="body",
        face="bottom",
    )
for part, x, y in (("label_barcode", 169.85, 27.5), ("label_type", 169.55, 48.9), ("label_qc", 171.95, 64.45)):
    P.place(part, "bottom." + part, *low(x, y), photo(1.85, "T379", "flat underside", 0.2), parent="body", face="bottom")
DARK = est(18.65, "the black begins 1.6 below the top face; how deep the fader goes is not visible", 3)


def put_key(id, group, what, **kw):
    part, x, y = KEYS[id]
    P.put(part, id, at(x, y), group, what, cap=dict(w=KEY_SIZE[part][2], d=KEY_SIZE[part][3]), **kw)


# ---- decks -----------------------------------------------------------------------------------------------------------------
for k, name, jog, slot, _, _, cap_y, turn, first, zero in DECKS:
    P.place("jog_collar", f"{k}.jog_collar", *at(jog, JOG_Y, 0.2), H, parent="cover")
    P.put("jog_rim", f"{k}.jog", at(jog, JOG_Y, 0.2), k, f"Jog wheel, {name}", manual_ref="2", rot_deg=turn)
    P.place(
        "jog_disc",
        f"{k}.jog_disc",
        *at(jog, JOG_Y, 0.2),
        H + photo(9.2, "T399+T404+T434+T429", "lies on the lip of the rim", 0.15),
        parent=f"{k}.jog",
    )
    P.place("fader_body", f"{k}.tempo_body", *at(slot, 35.275, 0.3, "T399+T404+HD12", "middle of the slot"), DARK, parent="cover")
    P.put(
        "tempo_cap",
        f"{k}.tempo",
        at(slot, cap_y, 0.25, "T399+T404+T379+T434", "as on the shop photos: at the + end; the zero mark is y 35.3"),
        k,
        f"Tempo fader, {name}",
        manual_ref="1",
        slot=dict(x=slot, **TEMPO_SLOT),
        marks=dict(count=11, pitch_mm=3.68, y_first=first, y_zero=zero),
    )
    put_key(f"{k}.sync", k, f"SYNC, {name}", cap_text="SYNC", manual_ref="3")
    put_key(f"{k}.cue", k, f"CUE, {name}", cap_text="CUE", manual_ref="4")
    put_key(f"{k}.play", k, f"Play / pause, {name}", cap_icon="play_pause", manual_ref="5")
    put_key(f"{k}.mode_hotcue", k, f"HOT CUE mode, with SHIFT FX, {name}", cap_text="HOT CUE", sublabel="FX", manual_ref="15")
    put_key(
        f"{k}.mode_sampler", k, f"SAMPLER mode, with SHIFT LOOP, {name}", cap_text="SAMPLER", sublabel="LOOP", manual_ref="15"
    )
    for n in "1234":
        put_key(f"{k}.pad_{n}", k, f"Pad {n}, {name}", corner_text=n, manual_ref="17")
# ---- mixer -----------------------------------------------------------------------------------------------------------------
put_key(
    "mixer.phones_1",
    "mixer",
    "Headphones, deck 1; with SHIFT CUE MASTER",
    cap_icon="headphones",
    sublabel="CUE MASTER",
    manual_ref="7",
)
put_key(
    "mixer.phones_2",
    "mixer",
    "Headphones, deck 2; with SHIFT SPLIT ON/OFF",
    cap_icon="headphones",
    sublabel="SPLIT ON/OFF",
    manual_ref="8",
)
put_key("mixer.vinyl", "mixer", "VINYL mode", cap_text="VINYL", manual_ref="9")
put_key("mixer.shift", "mixer", "SHIFT", cap_text="SHIFT", legend_color=INK, manual_ref="6")
P.put(
    "key_pair",
    "mixer.filter_bass",
    at(*ROUND_KEY),
    "mixer",
    "FILTER / BASS choice and Bluetooth light",
    label="FILTER / BASS",
    manual_ref="11",
)
for id, x, y, label, what, ref, turn in KNOBS:
    P.put("knob", f"mixer.{id}", at(x, y, 0.2), "mixer", what, sublabel=label, manual_ref=ref, rot_deg=turn, angle_deg=turn)
P.place(
    "fader_body",
    "mixer.crossfader_body",
    *at(CX, 79.6, 0.3, "T409+SIDE2+HD12", "middle of the slot"),
    DARK,
    rot=90,
    parent="cover",
)
P.put(
    "xfader_cap",
    "mixer.crossfader",
    at(CX, 79.5, 0.25, TOPS + "+T409", "as on the shop photos: in the middle"),
    "mixer",
    "Crossfader",
    manual_ref="16",
    orientation="horizontal",
    slot=XF_SLOT,
    marks=dict(count=11, pitch_mm=3.715, x_first=151.05),
    cap=dict(
        w=photo(7.95, "T409+T434+T429+SIDE2", "x: along the slot, at the foot", 0.3),
        d=photo(18.0, "T409+T419+T434+T429+HD12", "y: across the slot, at the foot", 0.3),
        h=photo(14.2, "T434+T429+T419+T424+T409+T404", "top above the top face", 0.2),
        color="#1c2027",
        finish="satin black",
        **LINE,
    ),
)
P.put(
    "usb_c",
    "left.usb_c",
    (
        photo(USB_Y, "T379+T394", "middle of the shell", 0.15),
        photo(USB_Z, "T379+T394", "middle of the shell above the desk", 0.2),
    ),
    "left",
    "USB-C, power",
    face="left",
    manual_ref="18",
    label=None,
)

# ---- box contents where the shop photo T374 shows them on the desk, in front of the unit ------------------------------------
desk = lambda x, y: at(x, y, 3, "T374", BOXPIC)
loose = dict(parent="accessories", shown=False)
for n, turn, side in ((1, 114.2, 1), (2, 65.5, -1)):  # each arm lies outside the pin with half its thickness
    x, y = STAND[0] - side * 1.6 * math.sin(math.radians(turn)), STAND[1] + side * 1.6 * math.cos(math.radians(turn))
    for part in ("stand_arm", "stand_end"):
        P.place(
            part,
            f"box.{part}_{n}",
            *desk(round(x, 2), round(y, 2)),
            0,
            rot=turn,
            note="the point is x 0 of its outline, beside the pin of the hinge",
            **loose,
        )
P.place("stand_hinge", "box.stand_hinge", *desk(*STAND), 0, **loose)
for part, x, y, turn in (
    ("usb_c_plug", 153.4, 228.4, 80.6),
    ("usb_a_plug", 248.5, 217.5, 97.1),
    ("mini_plug", 276.3, 168.2, 101.1),
    ("split_socket_green", 313.2, 217.4, 101.4),
    ("split_socket_black", 327.5, 213.0, 87.0),
):
    P.place(
        part,
        f"box.{part}",
        *desk(x, y),
        0,
        rot=turn,
        note="x and y are the middle of the body; its contacts point along the turned x",
        **loose,
    )
for part, (x, y) in HOME.items():
    P.place(part, f"box.{part}", *desk(x, y), 0, note="the point its path counts from", **loose)

# ==== 7. PRINTING ===========================================================================================================
# Boxes are the bounds of the ink: x0, y0, x1, y1 in mm on the top face (+-0.15), read in several pictures; checked on HD12.
# level = height above the top face: 0.01 on the cover, 1.85 on the keys, 9.57 on the jog discs.
S = "T389+T434+T429+HD12"
FACE, KEY_TOP = 0.01, 1.85


def say(text, x0, y0, x1, y1, color=INK, level=FACE, **k):
    P.print(
        "printed_text",
        [round(v, 2) for v in (x0, y0, x1, y1)],
        S,
        text=text,
        size_mm=round(y1 - y0, 2),
        text_size=round((y1 - y0) / 0.716, 2),
        color=color,
        text_color=color,
        level=level,
        **k,
    )


fill = lambda x0, y0, x1, y1, color=INK, r=0.1, level=FACE, **k: P.print(
    "printed_fill", [round(v, 2) for v in (x0, y0, x1, y1)], S, color=color, corner_r=r, level=level, **k
)


def plus(x, y, size, wide, what):
    """a plus sign out of two bars; the printed one is bolder than any font"""
    fill(x - size / 2, y - wide / 2, x + size / 2, y + wide / 2, r=0.05, what=what)
    fill(x - wide / 2, y - size / 2, x + wide / 2, y + size / 2, r=0.05, what=what)


bar = lambda x0, y0, x1, y1, **k: P.print("printed_line", [round(v, 2) for v in (x0, y0, x1, y1)], S, color=INK, level=FACE, **k)


def strokes(points, wide, color=INK, level=FACE, **k):
    """a line through the points, or a small solid shape when the points run round it"""
    xs, ys = [a for a, _ in points], [b for _, b in points]
    P.print(
        "printed_lines",
        [round(min(xs) - wide / 2, 2), round(min(ys) - wide / 2, 2), round(max(xs) + wide / 2, 2), round(max(ys) + wide / 2, 2)],
        S,
        points=[[round(a, 2), round(b, 2)] for a, b in points],
        line_mm=wide,
        color=color,
        level=level,
        **k,
    )


def arc(centre, r_outer, wide, *spans, rect=None, color=INK, level=FACE, **k):
    """parts of a ring; degrees clockwise from the rear"""
    P.print(
        "printed_arc",
        rect or [round(v, 2) for v in (centre[0] - r_outer, centre[1] - r_outer, centre[0] + r_outer, centre[1] + r_outer)],
        S,
        centre=[round(v, 2) for v in centre],
        arcs=[dict(a0=a, a1=b) for a, b in spans],
        r_outer=r_outer,
        w_centre=wide,
        w_ends=wide,
        color=color,
        level=level,
        **k,
    )


def turned_word(text, x, y, long, high, turn, **k):
    """a straight word turned about its middle: letters on a circle of 300 mm radius"""
    a, r = math.radians(turn), 300
    half = math.degrees(long / 2 / r)
    P.print(
        "printed_arc_text",
        [round(v, 2) for v in (x - long / 2, y - high / 2, x + long / 2, y + high / 2)],
        S,
        text=text,
        centre=[round(x + r * math.sin(a), 2), round(y - r * math.cos(a), 2)],
        r_mm=round(r + high / 2, 2),
        from_deg=round(180 + turn + half, 3),
        to_deg=round(180 + turn - half, 3),
        reads="from outside",
        size_mm=high,
        text_size=round(high / 0.716, 2),
        color=INK,
        level=FACE,
        rot_deg=turn,
        note="a straight word, turned about its middle; the box is the word before it is turned",
        **k,
    )


for w in (
    ("USB", 2.72, 5.58, 6.97, 7.16),
    ("0", 1.91, 34.21, 3.2, 36.2),
    ("TEMPO", 8.65, 62.63, 19.85, 65.07),
    ("0", 336.49, 33.96, 337.91, 35.91),
    ("TEMPO", 319.75, 62.48, 330.95, 64.92),
    ("1", 77.0, 8.39, 79.53, 14.19),
    ("2", 256.92, 8.61, 260.61, 14.3),
    ("MASTER", 119.95, 26.49, 130.63, 28.55),
    ("HEADPHONES", 205.01, 26.46, 223.17, 28.54),
    ("VOLUME", 149.43, 36.56, 160.16, 38.61),
    ("VOLUME", 179.03, 36.55, 189.93, 38.53),
    ("FILTER / BASS", 145.77, 61.66, 163.92, 63.68),
    ("FILTER / BASS", 175.42, 61.61, 193.47, 63.64),
    ("FILTER / BASS", 160.6, 1.44, 178.87, 3.57),
):
    say(*w)
for x, y in ((3.35, 12.02), (336.47, 11.56)):
    fill(x - 1.25, y - 0.35, x + 1.25, y + 0.35, what="minus sign of the tempo scale")
for x, y in ((3.05, 57.39), (336.46, 57.29)):
    plus(x, y, 2.64, 0.75, "plus sign of the tempo scale")
bar(2.7, 7.88, 6.95, 8.08, note="line from USB to the port in the left end")
strokes([[2.7, 7.98], [1.5, 9.9]], 0.2, note="the same line, down to its dot")
P.print(
    "printed_dots",
    [1.17, 9.77, 1.81, 10.41],
    S,
    points=[[1.49, 10.09]],
    dot_mm=0.64,
    color=INK,
    level=FACE,
    note="end of the USB line",
)
# black strips with white words: the second use of the key above them, with SHIFT
PALE = "#f2f2f6"
for text, x0, y0, x1, y1, a, b, c, d in (
    ("CUE MASTER", 93.71, 15.06, 110.78, 17.76, 94.15, 15.48, 110.23, 17.36),
    ("SPLIT ON/OFF", 228.64, 14.77, 245.75, 17.47, 229.21, 15.18, 245.27, 16.99),
    ("FX", 92.72, 42.63, 109.8, 45.4, 99.84, 43.17, 102.38, 44.53),
    ("FX", 205.54, 42.54, 222.59, 45.23, 212.66, 43.03, 215.37, 44.48),
    ("LOOP", 116.77, 42.58, 133.79, 45.35, 121.9, 43.04, 128.67, 44.77),
    ("LOOP", 229.64, 42.52, 246.77, 45.27, 234.95, 42.92, 241.4, 44.68),
):
    fill(x0, y0, x1, y1, r=0.2, what="black strip")
    say(text, a, b, c, d, PALE, on_strip=True)
for x0, y0, x1, y1, u, v in ((35.46, 93.71, 54.4, 96.39, 43.75, 94.28), (285.17, 93.57, 304.13, 96.2, 293.54, 94.14)):
    fill(x0, y0, x1, y1, r=0.2, what="black strip under CUE")
    fill(u, v, u + 0.55, v + 1.75, PALE, 0.05, what='bar of the sign "to the start of the track", with SHIFT')
    say("◄", u + 0.85, v, u + 2.55, v + 1.75, PALE, on_strip=True, note="triangle of that sign, its tip cut off a little")
# knob scales: ring, ends with a dot, seven marks 35 degrees apart
for id, x, y, *_ in KNOBS:
    around = lambda r: [round(x - r, 2), round(y - r, 2), round(x + r, 2), round(y + r, 2)]
    marks = lambda r, dots, dia, dashes, end, note: P.print(
        "printed_dots",
        around(max(end, r + dia / 2)),
        S,
        centre=[x, y],
        r_mm=r,
        dot_mm=dia,
        angles_deg=dots,
        end_dashes=dict(angles_deg=dashes, r0=9.3, r1=end, w=0.33),
        color=INK,
        level=FACE,
        knob=f"mixer.{id}",
        note=note,
    )
    arc((x, y), 9.49, 0.4, (-140, 140), knob=f"mixer.{id}", note="angles run clockwise from the rear")
    marks(11.0, [], 0.33, [-105, -70, -35, 35, 70, 105], 11.0, "short marks")
    marks(11.3, [-140, 140], 1.15, [-140, 140], 11.3, "end marks with a dot")
    marks(10.78, [0], 0.75, [0], 10.78, "middle mark with a smaller dot")
    fill(x - 11.1, y + 9.15, x - 10.35, y + 9.55, what="minus")
    plus(x + 10.36, y + 9.09, 1.24, 0.42, "plus")
bar(169.49, 14.1, 169.81, 51.66, note="line from the round key down to the two FILTER / BASS knobs")
bar(164.3, 51.34, 175.1, 51.66, note="branch between the two scales")
# tempo scales (11 marks; the ends and the zero are longer), crossfader scale (11 marks; the ends and the middle are longer)
for y0, left, left_long, right, right_long in (
    (17.05, (5.45, 12.45), (4.0, 12.45), (16.55, 23.75), (16.55, 23.75)),
    (16.7, (316.0, 323.15), (316.0, 323.15), (327.3, 334.3), (327.3, 335.8)),
):
    for i in range(11):
        y, long = y0 + 3.68 * i, i in (0, 5, 10)
        for a, b in ((left_long if long else left), (right_long if long else right)):
            t = 0.2 if long else 0.15
            bar(a, y - t, b, y + t)
for i in range(11):
    x, long = 151.05 + 3.715 * i, i in (0, 5, 10)
    t = 0.21 if long else 0.15
    bar(x - t, 68.4 if long else 70.2, x + t, 77.45)
    bar(x - t, 81.6, x + t, 88.2)
# arrows and words in front of the jogs, and the two deck numbers with their sound waves
for jog, fwd, rev in ((54.45, (38.63, 72.03), (71.32, 71.24)), (285.05, (268.12, 71.49), (301.1, 71.73))):
    ray = lambda a, r: [jog + r * math.sin(math.radians(a)), JOG_Y - r * math.cos(math.radians(a))]
    for a0, a1, tip, s in ((200, 217, 217, 1), (141, 158, 141, -1)):
        q = [ray(a, r) for a in (a0, a1) for r in (32.45, 32.75)]
        arc(
            (jog, JOG_Y),
            32.75,
            0.3,
            (a0, a1),
            rect=[round(f(v[i] for v in q), 2) for f, i in ((min, 0), (min, 1), (max, 0), (max, 1))],
            note="turning direction; angles run clockwise from the rear",
        )
        q = [ray(tip + s * 1.15, 32.6), ray(tip - s * 0.15, 32.28), ray(tip - s * 0.15, 32.92)]
        strokes(q + q[:1], 0.3, note="arrow head")
    turned_word("FWD +", *fwd, 7.6, 1.9, 31)
    turned_word("REV -", *rev, 6.7, 1.95, -30)
for x, digit in ((78.55, "1"), (258.73, "2")):
    around = [round(x - 6.6, 2), 4.0, round(x + 7.25, 2), 18.5]
    arc((x, 11.25), 4.9, 0.3, (31, 149), (-149, -31), rect=around, note=f"round bracket on both sides of the {digit}")
    for r, a0, a1 in ((6.4, 46, 89), (7.05, 72, 108), (6.4, -58, -43)):
        arc((x, 11.25), r + 0.15, 0.3, (a0, a1), rect=around, note="sound wave beside the deck number")
P.brand([24.0, 2.2, 42.6, 13.2], S, "maker logo, behind the left jog")
P.brand([292.5, 3.8, 313.9, 11.2], S, "logo of the partner app, behind the right jog")
P.brand([176.77, 7.73, 185.38, 9.85], S, "Bluetooth mark and word beside the round key")
P.brand([155.28, 90.5, 184.02, 93.48], S, "product name in the maker's own lettering, front edge")
P.brand([28.95, 8.15, 53.35, 22.35], "T419+KB", "maker logo", face="front")
P.brand([264.65, 9.05, 318.35, 21.05], "T419+KB", "logo of the partner app", face="front")


def on_key(id, text, w, h, dx=0.0, dy=0.0, **k):
    """a word on a key, w x h, its middle dx, dy beside the middle of the key; lit it has the colour of the light, off it is grey"""
    part, x, y = KEYS[id]
    say(
        text,
        x + dx - w / 2,
        y + dy - h / 2,
        x + dx + w / 2,
        y + dy + h / 2,
        LETTER[part],
        KEY_TOP,
        off_color=INK if part == "key_shift" else "#7a787e",
        on=id,
        **k,
    )


for k in ("deck_left", "deck_right"):
    on_key(f"{k}.sync", "SYNC", 11.1, 3.05)
    on_key(f"{k}.cue", "CUE", 8.1, 3.05, dy=0.1)
    _, x, y = KEYS[f"{k}.play"]
    lit = dict(color=LETTER["key_play"], level=KEY_TOP, off_color="#7a787e", on=f"{k}.play")
    on_key(f"{k}.play", "►", 2.5, 2.6, dx=-3.55, note="triangle of the play / pause sign")
    strokes([[x + 0.35, y - 1.6], [x - 0.8, y + 1.6]], 0.3, **lit, note="slash of the play / pause sign")
    for u in (1.95, 3.9):
        fill(x + u, y - 1.4, x + u + 0.9, y + 1.4, r=0.05, **lit, what="bar of the play / pause sign")
    on_key(f"{k}.mode_hotcue", "HOT CUE", 14.35, 2.7)
    on_key(f"{k}.mode_sampler", "SAMPLER", 15.6, 2.58)
    for n in "1234":
        on_key(f"{k}.pad_{n}", n, 1.47 if n == "1" else 2.5, 4.15, dx=-6.64 if n == "1" else -6.55, dy=-5.3)
for id in ("mixer.phones_1", "mixer.phones_2"):
    part, x, y = KEYS[id]
    lit = dict(color=LETTER[part], level=KEY_TOP, off_color="#7a787e", on=id)
    arc((x, y - 0.45), 1.95, 0.35, (-105, 105), **lit, note="band of the headphones sign")
    for s in (-1, 1):
        strokes(
            [[x + s * a, y + b] for a, b in ((1.72, 0.6), (1.24, 0.68), (1.24, 2.0), (1.5, 2.0), (1.8, 1.2), (1.72, 0.6))],
            0.5,
            **lit,
            note="ear pad of the headphones sign, a solid shape",
        )
on_key("mixer.vinyl", "VINYL", 9.16, 2.5)
on_key("mixer.shift", "SHIFT", 8.85, 2.47)
for deck in DECKS:
    for dia, color, what in ((17.1, ORANGE, "orange disc in the middle of the jog"), (2.7, "#e1e9ee", "white dot in its middle")):
        P.print(
            "printed_dots",
            [round(v, 2) for v in (deck[2] - dia / 2, JOG_Y - dia / 2, deck[2] + dia / 2, JOG_Y + dia / 2)],
            "T399+T404+HD12",
            points=[[deck[2], JOG_Y]],
            dot_mm=dia,
            color=color,
            level=9.57,
            note=what,
        )

# ==== 8. PROOF AND WORDS ====================================================================================================
P.flat_file(
    "TOPSTD",
    "work/flat.json",
    note="The picture is taken from close by, so tall pieces near the ends lean outward in it: that is why the caps and knobs sit up to 1 mm further out here.",
)
NOTE = "printed marks of the top face found in eleven pictures and solved together with the rim of the case; for the test the camera was solved again without a fifth of them"
for k in CAMERAS:
    P.camera_file(
        k,
        f"work/cam-{k}.json",
        note={
            "T379": "straight view of the left end; solved on the outlines of rim, feet, caps, jog and knob; test: each outline left out once and then measured (median 0.1 mm, mean 0.4 mm)",
            "HD12": "another real unit, never used for a place: this is the independent test",
        }.get(k, NOTE),
    )

P.extra = dict(
    print_tolerance_mm=0.15,
    lettering=dict(
        src="HD12",
        note="plain grotesque like Helvetica or Arial. SYNC, CUE, VINYL: regular, strokes 0.40 mm at 2.5 to 3.05 high. HOT CUE, SAMPLER, SHIFT: medium, strokes 0.45 at 2.6 high. Pad numbers: narrow technical digits, strokes 0.40 at 4.15 high. Words on the cover and white words on the strips: bold, strokes 0.45 to 0.55 at 2.05 high",
    ),
    pose=dict(
        note="how the pieces stand in the shop photos; use it to compare a render with them",
        tempo_left_y=54.0,
        tempo_right_y=53.8,
        tempo_zero_y=[35.45, 35.1],
        crossfader_x=169.75,
        knobs_deg_clockwise_from_rear={f"mixer.{i}": t for i, *_, t in KNOBS},
        jogs_deg_clockwise_from_rear=dict(
            note="place of the first blade tip; they repeat every 27.7 degrees. The orange print looks the same at every angle",
            **{f"{deck[0]}.jog": deck[7] for deck in DECKS},
        ),
    ),
    lights=dict(
        note="colours read off the maker's standard picture: rim of the key, letter. The shop photos are overexposed (pads and small keys look cyan there), the photo in use shows them more violet",
        **{k: [LIT[k], LETTER[k]] for k in LIT},
        key_pair="white: flashes while no phone is connected, off when connected; on while the knobs act as BASS",
        key_shift="no picture shows it clearly lit",
    ),
    variants=[
        dict(
            name="standard",
            note="measured here",
            shell="#edebf1",
            tray="#f7a001",
            knobs_and_caps="black",
            lines=ORANGE,
            print=INK,
        ),
        dict(name="Blue Edition", src="BLUE", note="same shapes; blue shell and tray, colours in the maker pictures"),
        dict(
            name="Orange Edition",
            src="SIDE2",
            note="same shapes; the strip between the decks is printed red with white marks, knobs and caps are white with red lines, the jog centre is a ring 17.4 / 16 mm wide with a dot 2.8 mm wide",
        ),
    ],
)
P.gaps = [
    "No CAD file, dimension sheet or true line drawing is public. The manuals (three languages) hold pictures only; the quick start guide holds a small vector pictogram that is simplified and 2 to 7 mm off, so it was not used.",
    "Published height 49 mm: nothing on the unit is that high. The orange ribs of the knobs are the highest points, 44.25 mm above the desk, and the USB-C shell in the same photo agrees with its standard size within 1 %. The 49 may be rounded up or be the unit with something on it. The measured heights are used.",
    "Front: no straight picture. The wall was laid flat from two pictures taken at an angle (T419, KB); it holds two logo zones and nothing else.",
    "Rear: no straight picture. It is seen at an angle on T424 and T414: plain, no socket, no print.",
    "Right end: only seen at an angle (T434, T404, KB). It has the arched tab and nothing else; its places were taken from the left end and agree.",
    "Inside: no picture, teardown, exploded view or parts list was found. The radio filings that could be reached show no picture of this model; the page of the filing service asks for a bot check and was left alone.",
    "Not visible anywhere: wall of the orange tray, ribs, circuit board, key switches and their travel, the faders under their slots, shafts of the knobs, depth of the screw holes, how deep the jogs reach into the case.",
    "Keys sit up to 0.45 mm beside their mean place on single units (four units compared). The packet gives the mean place, mirrored about the middle.",
    "On the maker's straight top picture the deck numbers 1 and 2 are printed about 3 mm nearer to the middle than on the two real units measured. The packet follows the real units.",
    "The lit colours differ between the maker's picture, the shop photos and the photo in use. The packet takes the maker's picture and says so in lights.",
    "The stand and the splitter cable were read on one small photo (2 px per mm) through its solved camera: +-1 to 2 mm. Metal contacts that cannot be read better have the standard sizes.",
    "The bar code and serial number on the photographed unit were left out on purpose.",
    "Shop sites, the maker's web shop and several magazines refuse to open from here: their picture links are kept in images.json as not reached.",
]
P.brief = dict(
    summary="A flat white bar of a controller, 340 x 100 mm, on an orange tray: two small faceted black jog wheels, eight pads, six black knobs with orange ribs, three black fader caps with orange lines, black printed keys with glowing edges. One USB-C port at the left end, nothing at the rear.",
    start_from="The Hercules dossiers djcontrol-inpulse-200-mk2 and djcontrol-inpulse-300-mk2 share the shape language: twisted jog cone, knob with a skirt, saddle-shaped tempo cap, keys with a milky rim. The Starlight has nearly the same outline.",
    new_shapes=[
        "Case with a front edge that steps back 2.9 mm in two soft S curves.",
        "Jog wheel with 13 flat facets that wind round the slope like a slow screw, a narrow leaf between two of them, and a flat chip in the band under each tip.",
        "Orange tabs of the tray that fill notches in the white end walls.",
        "Keys with one half-round end.",
        "Round orange rib that runs over the top of the knob and down its side.",
        'Folding stand and splitter cable (extras, parent "accessories", shown = false: they lie in front of the unit as on photo T374).',
    ],
)
P.play = [
    "Tempo fader: speed of the track; up is faster, down is slower, the middle mark is the original speed.",
    "Jog wheel: with VINYL on, the top scratches and stops the track, the ring bends the speed; with VINYL off, both bend the speed. Paused: moves through the track.",
    "SYNC: matches the tempo of both tracks; lit when on.",
    "CUE: sets the cue point when paused, jumps back to it when playing; with SHIFT it plays from the beginning.",
    "Play / pause: steady light when playing, flashes when paused; with SHIFT it starts again from the cue point.",
    "SHIFT: second use of the other keys (white words on the black strips).",
    "Headphones 1 and 2: listen to that deck; with SHIFT CUE MASTER (deck 1) and SPLIT ON/OFF (deck 2).",
    "VINYL: scratch mode of the jogs on or off.",
    "MASTER and HEADPHONES knobs: main and headphones volume. VOLUME knobs: volume of each deck.",
    "FILTER / BASS knobs: filter, or bass when the round key is lit.",
    "Round key: chooses filter or bass; it flashes while no phone is connected.",
    "HOT CUE, SAMPLER: what the pads do; with SHIFT FX and LOOP, then the key flashes.",
    "Pads: hot cues, samples, effects, loops of 1, 1/2, 1/4 or 1/8 beat; SHIFT and a pad deletes its hot cue.",
    "Crossfader: blends deck 1 and deck 2.",
    "USB-C: power only, from a charger or a battery.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
