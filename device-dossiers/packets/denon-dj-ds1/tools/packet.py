"""Denon DJ DS1 packet: small two-channel Serato DVS audio interface box (2015).
     python3 tools/packet.py      (from the packet folder)
It needs the private raw folder $RAW_ROOT/denon-dj-ds1/ (pictures, guide, solved cameras).

How the numbers were made: the outline of the case was fitted in nine pictures at once (six review photos of one unit at 2,048 and
2,948 px, one shop photo of a second unit, two maker pictures); the published width of 119 mm sets the scale. Every other piece was then read in
those cameras: x and z on the wall it stands on, how far it stands out from two views, print on the top face from three photos.

x runs right as you look at the front, y toward the player from the rear edge, z up from the desk."""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools/kit")
sys.path.insert(0, KIT)
from kit import *
from kit import Shape

ID = "denon-dj-ds1"
RAW = os.environ.get("RAW") or os.path.join(os.environ.get("RAW_ROOT", "raw"), ID)
P = Packet(ID, raw=RAW, kit=KIT)

# =====================================================================================================================
# 1. SOURCES
# =====================================================================================================================
GUIDE = "manual/DS1-User-Guide-v1.0.pdf"
P.source("G1", GUIDE, page=1, title="User guide p.1: cover, list of languages (page size 139.7 x 215.9 mm)")
P.source("G2", GUIDE, page=2, title="User guide p.2: box contents, top drawing, what each part does", tag="drw", tol=0.4)
P.source("G3", GUIDE, page=3, title="User guide p.3: how the unit is connected")
P.source("SPEC", GUIDE, page=14, title="User guide p.14: technical specifications (size, weight, connections)")

P.source("SW", "sweetwater_DS1Denon-xlarge.jpg", title="Shop photo, 1800 px: left end, front and top", tag="photo", tol=0.3)
P.source("B12", "bonedo_Denon_DS1_12.jpg", title="Review photo, 2948 px: top, front and left end", tag="photo", tol=0.2)
P.source("B11", "googleapis_Denon_DS1_11-2048x1234.jpg", title="Review photo, 2048 px: top and front", tag="photo", tol=0.25)
P.source(
    "B08",
    "bonedo_Denon_DS1_08-2048x1234.jpg",
    title="Review photo, 2048 px: standing on its left end, front and top",
    tag="photo",
    tol=0.25,
)
P.source(
    "B07",
    "bonedo_Denon_DS1_07-2048x1234.jpg",
    title="Review photo, 2048 px: standing on its left end, rear and top",
    tag="photo",
    tol=0.25,
)
P.source("B09", "googleapis_Denon_DS1_09-2048x1235.jpg", title="Review photo, 2048 px: rear plate and top", tag="photo", tol=0.25)
P.source(
    "B10", "googleapis_Denon_DS1_10-2048x1235.jpg", title="Review photo, 2048 px: underside and rear plate", tag="photo", tol=0.25
)
P.source("B06", "bonedo_Denon_DS1_06-2048x1235.jpg", title="Review photo, 2048 px: everything in the box", tag="photo", tol=3)
P.source("B01", "bonedo_Denon_DS1_01-2048x1234.jpg", title="Review photo, 2048 px: the retail carton", tag="photo", tol=5)
P.source(
    "NAMM", "bonedo_Denon_DS1_Interface.jpg", title="Launch picture, January 2015: an early unit with other words on the top"
)

P.source("SFRONT", "sera_denon-dj-ds1-front-xl.jpg", title="Maker picture, 1800 px: front", tag="photo", tol=0.4)
P.source("SREAR", "sera_denon-dj-ds1-reverse-xl.jpg", title="Maker picture, 1800 px: rear", tag="photo", tol=0.4)
P.source(
    "HERO",
    "sera_denon-dj-ds1-hero-shot-xl.jpg",
    title="Maker picture, 1800 px: front close, power light on",
    tag="photo",
    tol=0.4,
)
P.source(
    "FLAT",
    "sera_denon-dj-ds1-top-down-flat-xl.jpg",
    title="Maker picture, 1800 px: straight down on the top",
    tag="photo",
    tol=0.4,
)
P.source("MCPS", "denondj_DenonDJ-img-DS1cps.jpg", title="Maker picture: front and rear, one above the other")
P.source("MTOP", "denondj_DenonDJ-img-DS1Gal1Top.jpg", title="Maker picture: top, seen a little from the front")
P.source("MHEAD", "denondj_denondj-img-ds1header_1.jpg", title="Maker photo: the unit on a turntable with its cables")
P.source("MHAND", "denondj_DenonDJ-img-DS1control.jpg", title="Maker photo: the unit held in a hand")
P.source(
    "PROF",
    "digitaldjtips_DS1-profile.jpg",
    title="Maker picture: right end and ground post seen from the side",
    tag="photo",
    tol=0.4,
)
P.source("PROF2", "digitaldjtips_Denon-DS1.jpg", title="Maker picture: rear and right end")
P.source(
    "PACK",
    "digitaldjtips_Denon-DJ-DS1-Package.jpg",
    title="Maker picture: control records, control CDs and the unit",
    tag="photo",
    tol=1.5,
)

P.source("EREAR", "ebayimg_s-l1600_311133.jpg", title="Used unit: rear, left end and top", tag="photo", tol=0.4)
P.source("EFRONT", "ebayimg_s-l1600_3565d5.jpg", title="Used unit: front, right end and top", tag="photo", tol=0.4)
P.source(
    "EBOX", "ebayimg_s-l1600.jpg", title="Used unit: everything in the box, with the sheet of stick-on feet", tag="photo", tol=2
)
P.source("EDE", "ebayimg_s-l1600_b34336.jpg", title="Used unit from Germany: front and top")

P.source(
    "BH",
    url="https://www.bhphotovideo.com/c/product/1144673-REG/denon_dj_ds1_serato_dj_dvs_and.html",
    title="B&H product page: size, weight, size of the carton",
    kind="page",
)
P.source(
    "BONEDO",
    url="https://www.bonedo.de/artikel/denon-dj-ds1/",
    title="bonedo.de review, 2015: says that the unit comes without rubber feet",
    kind="page",
)
P.source(
    "DDT",
    url="https://www.digitaldjtips.com/reviews/denon-dj-ds1-serato-dvs-interface/",
    title="Digital DJ Tips review, August 2015: metal box, contents",
    kind="page",
)

P.source(
    "KYCON",
    url="https://raw.githubusercontent.com/Thorwegian/noaidi-fpga-synth-kicad/HEAD/docs/thirdparty/KLPX-0848A-2-x.IGS",
    title="Kycon KLPX-0848A phono socket: the maker's own model of the same class of socket",
    kind="page",
)
USB = "https://raw.githubusercontent.com/seuscq/books/master/usb_20.pdf"
P.source("USB_CABLE", url=USB, page=115, title="USB 2.0 standard, figure 6-2: cable with an A and a B plug, typical sizes")
P.source("USB_B", url=USB, page=124, title="USB 2.0 standard, figure 6-8: type B socket")
P.source("USB_PLUG_A", url=USB, page=127, title="USB 2.0 standard, figure 6-9: type A plug")
P.source("USB_PLUG_B", url=USB, page=128, title="USB 2.0 standard, figure 6-10: type B plug")
P.source(
    "LED3",
    url="https://www.kingbrightusa.com/images/catalog/SPEC/WP710A10ID.pdf",
    title="Kingbright WP710A10ID: 3 mm round LED",
    kind="page",
)
P.source(
    "ISO7046",
    url="https://cdn.standards.iteh.ai/samples/57373/eec1f81ca47845038a18aa4c66b91e22/ISO-7046-1-2011.pdf",
    title="ISO 7046-1: countersunk screws with a cross recess",
    kind="page",
)
P.source(
    "RIAA",
    url="https://www.bostonaudiosociety.org/pdf/RIAA%20Bulletins%20E1%20&%20E4_1978%20LP%20dimensional%20standards.pdf",
    title="RIAA bulletin E1: size of a 12-inch record",
    kind="page",
)
P.source(
    "JIS",
    url="https://www7a.biglobe.ne.jp/yosh/jis_s8502.htm",
    title="JIS S8502 as quoted: label and rim of a record",
    kind="page",
)
P.source(
    "BUMPON",
    url="https://multimedia.3m.com/mws/media/1994157O/3m-bumpon-protective-products-brochure-english.pdf",
    title="3M Bumpon: sizes of small stick-on feet",
    kind="page",
)

# ---- where a piece lies on a solved picture ----------------------------------------------------------------------------
CAMS = dict(
    SW="sweetwater",
    B12="bonedo12",
    B11="bonedo11",
    B08="bonedo08",
    B07="bonedo07",
    B09="bonedo09",
    B10="bonedo10",
    SFRONT="seratofront",
    SREAR="seratorear",
)
CAM = {k: json.load(open(f"{RAW}/work/cam-{n}.json")) for k, n in CAMS.items()}
W, D = pub(119, "SPEC", "11.9 cm wide"), photo(76.8, "B12+B11+B08+B07+B09+B10", "outline of the case fitted in six photos", 0.2)
H = photo(22.75, "B12+B11+B08+B07+B09+B10", "outline of the case fitted in six photos, desk to top face", 0.15)


def see(key, shows, x0, x1, y0, y1, z0, z1, edge=1.5):
    """a reference with the box round the piece on a solved picture, in its own pixels"""
    c, box = CAM[key], []
    for x in (x0 - edge, x1 + edge):
        for y in (y0 - edge, y1 + edge):
            for z in (z0 - edge, z1 + edge):
                b = [x - 59.5 - c["camera_position_mm"][0], 38.4 - y - c["camera_position_mm"][1], z - c["camera_position_mm"][2]]
                u, v, w = (sum(r[i] * b[i] for i in range(3)) for r in c["rotation"])
                box.append((c["focal_px"] * u / w + c["centre_px"][0], c["focal_px"] * v / w + c["centre_px"][1]))
    wide, high = c["frame"]
    keep = lambda v, top: min(max(v, 0), top)
    u, v = [q[0] for q in box], [q[1] for q in box]
    return (key, shows, [keep(min(u), wide), keep(min(v), high), keep(max(u), wide), keep(max(v), high)])


# ---- outlines ------------------------------------------------------------------------------------------------------------
def circle(r, x=0.0, y=0.0, n=48):
    return [[round(x + r * math.cos(2 * math.pi * i / n), 3), round(y + r * math.sin(2 * math.pi * i / n), 3)] for i in range(n)]


def rounded(w, h, r, x=0.0, y=0.0, n=6):
    out = []
    for sx, sy, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)):
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n)
            out.append([round(x + sx * (w / 2 - r) + r * math.cos(a), 3), round(y + sy * (h / 2 - r) + r * math.sin(a), 3)])
    return out


def polar(count, inner, outer, land, gap):
    """star outline: count teeth; land and gap are the part of the pitch at the outer and at the inner radius"""
    out, pitch = [], 2 * math.pi / count
    for i in range(count):
        for r, a in ((outer, -land / 2), (outer, land / 2), (inner, 0.5 - gap / 2), (inner, 0.5 + gap / 2)):
            t = (i + a) * pitch
            out.append([round(r * math.cos(t), 3), round(r * math.sin(t), 3)])
    return out


# =====================================================================================================================
# 2. BODY
# =====================================================================================================================
FOOT = photo(0, "B10", "no feet on the underside of the review unit; the unit lies on its ribs", 0.1)
BLACK, PLATE_GREY, GOLD = "#242627", "#85837e", "#c9a85f"
P.identity = dict(
    brand="Denon DJ",
    model="DS1",
    maker="inMusic Brands",
    category="audio interface (controller accessory)",  # the studio only takes turntable, standalone, mixer, player or controller
    list_category="other",
    kind="two-channel DVS audio interface for Serato DJ: two stereo phono / line inputs, two stereo outputs, USB",
    decks=0,
    mixer_channels=0,
    year_released=tp(2015, "BONEDO", "shown in January 2015, reviewed in August 2015"),
    status="discontinued",
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=est(0.2, "seen from above the corners of the sleeve are square: it is sawn off straight", 0.2),
    published=dict(
        width_mm=W,
        depth_mm=pub(77, "SPEC", "7.7 cm"),
        height_mm=pub(23, "SPEC", "2.3 cm, also 0.9 inch = 22.9 mm"),
        depth_inch_as_mm=pub(76.2, "SPEC", "3.0 inch"),
        height_inch_as_mm=pub(22.86, "SPEC", "0.9 inch"),
        weight_kg=pub(0.25, "SPEC"),
    ),
    measured=dict(
        case_section_corner_radius_mm=photo(1.65, "B12+B11+B08+B07+B09+B10", "the four long edges of the sleeve", 0.2),
        overall_depth_with_sockets_mm=photo(
            87.7, "B12+B11+B08+B07+B09+B10", "76.8 and twice the 5.44 that the sockets stand out", 0.4
        ),
        overall_depth_with_ground_post_mm=photo(92.1, "B09+B07+B10", "sockets at the front to the end of the ground post", 0.6),
    ),
    feet=dict(
        count=0, dia_mm=None, centres_mm=None, note="none fitted; a used unit was sold with a sheet of four loose stick-on feet"
    ),
    engine=dict(
        body_color=BLACK,
        face_color=PLATE_GREY,
        top_color=BLACK,
        legend_color="#f2f4f4",
        legend_dim_color="#1fa5e3",
        top_roughness=0.62,
        top_metalness=0.0,
        body_roughness=0.62,
        edge_round_mm=1.65,
    ),
)
P.materials = [
    dict(
        part="sleeve",
        material="extruded aluminium, powder coated (est)",
        finish="matt, very fine grain",
        color=BLACK,
        src="B12+SW+SFRONT",
        read_off="#4d4b4d maker picture, #2b3433 review photo, #161616 shop photo: the same coat at three exposures",
    ),
    dict(
        part="end plates",
        material="sheet metal with a satin metallic coat (est)",
        finish="satin, warm grey, fine metallic grain",
        color=PLATE_GREY,
        src="SFRONT+SW+B09",
        read_off="#6f6c67 maker picture, #55544e shop photo, #a0a09d review photo",
    ),
    dict(
        part="phono sockets", material="gold plated barrel, white or red insert", finish="polished", color=GOLD, src="B11+SFRONT"
    ),
    dict(
        part="plate screws, thumb nut",
        material="steel or brass, nickel plated",
        finish="bright",
        color="#bcb9b1",
        src="SFRONT+B09",
    ),
]
P.specs = dict(
    power="USB bus",
    audio="24-bit; 44.1, 48, 88.2 and 96 kHz",
    size_as_printed="4.7 x 3.0 x 0.9 inch; 11.9 x 7.7 x 2.3 cm (width x depth x height)",
    weight_kg=pub(0.25, "SPEC", "0.55 lb"),
)
P.io = [
    dict(panel="rear", what="stereo phono input pairs, line or phono level", count=2),
    dict(panel="rear", what="grounding terminal", count=1),
    dict(panel="rear", what="CD (up) / PHONO (down) selector", count=1),
    dict(panel="front", what="stereo phono output pairs", count=2),
    dict(panel="front", what="USB 2.0 type B socket, orange insert", count=1),
    dict(panel="front", what="power light, blue", count=1),
]

# =====================================================================================================================
# 3. PIECES OF THE UNIT
# =====================================================================================================================
# ---- the sleeve: one extrusion, its section (seen from the front) pulled along the depth ------------------------------------
SIX = "B12+B11+B08+B07+B09+B10"
R_EDGE, FLUTE, PITCH, FIRST_TOP, FIRST_END, RIDGE = 1.65, 0.30, 2.82, 1.48, 1.42, 0.14
PITCH_END = (22.75 - 2 * FIRST_END) / 7


def hollow(u, pitch):
    """depth of one groove: a hollow arc between two flat ridges"""
    chord, v = pitch - RIDGE, abs(u - pitch / 2)
    R = (chord * chord / 4 + FLUTE * FLUTE) / (2 * FLUTE)
    return math.sqrt(max(R * R - v * v, 0)) - (R - FLUTE) if v < chord / 2 else 0.0


def level(x):
    u = min(x, 119 - x)
    return hollow((u - FIRST_TOP) % PITCH, PITCH) if FIRST_TOP <= u < FIRST_TOP + 4 * PITCH else 0.0


def upright(z):
    return hollow((z - FIRST_END) % PITCH_END, PITCH_END) if FIRST_END <= z < 22.75 - FIRST_END else 0.0


def section():
    """the outer line of the case seen from the front, [x from the middle, height above the desk]"""
    fine = lambda a, pitch, n: [a + k * pitch + RIDGE / 2 + (pitch - RIDGE) * i / 8 for k in range(n) for i in range(9)]
    xs = [x for x in [R_EDGE] + fine(FIRST_TOP, PITCH, 4) if x >= R_EDGE] + [FIRST_TOP + 4 * PITCH]
    xs = xs + [119 - x for x in xs[::-1]]
    zs = [R_EDGE] + [z for z in fine(FIRST_END, PITCH_END, 7) if R_EDGE < z < 22.75 - R_EDGE] + [22.75 - R_EDGE]
    turn = lambda x, z, a0: [
        [x + R_EDGE * math.cos(math.radians(a0 + 15 * i)), z + R_EDGE * math.sin(math.radians(a0 + 15 * i))] for i in range(1, 6)
    ]
    line = [[x, level(x)] for x in xs] + turn(119 - R_EDGE, R_EDGE, 270) + [[119 - upright(z), z] for z in zs]
    line += turn(119 - R_EDGE, 22.75 - R_EDGE, 0) + [[x, 22.75 - level(x)] for x in xs[::-1]] + turn(R_EDGE, 22.75 - R_EDGE, 90)
    line += [[upright(z), z] for z in zs[::-1]] + turn(R_EDGE, R_EDGE, 180)
    return [[round(x - 59.5, 3), round(z, 3)] for x, z in line]


OUTER = section()
MOUTH = [[x, round(z + 11.375, 3)] for x, z in rounded(114.2, 20.25, 2.3)]
P.part(
    "sleeve",
    "Case: one extruded sleeve",
    "chassis",
    dict(w=W, d=D, h=H),
    dims=dict(
        long_edge_radius=photo(R_EDGE, SIX, "round of the four long edges", 0.15),
        groove_depth=photo(FLUTE, SIX + "+PROF", "hollow between two ridges, best fit of the outline", 0.06),
        groove_pitch_top_and_bottom=photo(PITCH, SIX, "ridge to ridge", 0.04),
        groove_pitch_ends=photo(PITCH_END, SIX, "ridge to ridge, seven grooves over the height", 0.05),
        first_ridge_top_and_bottom=photo(FIRST_TOP, SIX, "from the outer end to the first ridge", 0.15),
        first_ridge_ends=photo(FIRST_END, SIX, "from the bottom or top to the first ridge", 0.15),
        ridge_flat_w=photo(RIDGE, SIX, "the ridges are nearly sharp", 0.1),
        grooves_at_each_end_of_top=photo(4, "SW+B12+FLAT", "counted", 0),
        grooves_at_each_end_of_bottom=photo(4, "B10", "counted", 0),
        grooves_on_each_end_wall=photo(7, "SW+B12+PROF", "counted", 0),
        flat_field_x0=photo(12.76, SIX, "the smooth middle of top and bottom starts here", 0.2),
        flat_field_x1=photo(106.24, SIX, "and ends here", 0.2),
        mouth_w=photo(114.2, "SW+B12+B09+SFRONT", "inner width at the open end", 0.4),
        mouth_h=photo(20.25, "SW+B12+B09+SFRONT", "inner height at the open end", 0.3),
        mouth_corner_r=photo(2.3, "B09+B12+SFRONT", "inner corners", 0.4),
        wall_top_and_bottom=photo(1.25, "SW+B12+B09+SFRONT", "between the smooth face and the inside", 0.15),
        wall_ends=photo(2.4, "SW+B12+B09+SFRONT", "end wall, from the ridges to the inside", 0.3),
    ),
    look=dict(type="chassis", shape="sleeve open at the front and at the rear, grooves along the depth"),
    profile=dict(
        kind="section seen from the front, pulled along the depth",
        solids=[dict(pts=OUTER, d=76.8), dict(pts=MOUTH, d=80, cut=True)],
        base="desk",
        c="photo",
        src=SIX,
        tol=0.1,
        groove="hollow arc: chord 2.68, depth 0.30, so a radius of 3.14 mm; ridges 0.14 wide between them",
    ),
    material="aluminium extrusion (est: ribs run the whole depth, both ends sawn square)",
    colour=BLACK + " black",
    finish="matt powder coat with a very fine grain, also on the cut end faces; no seam, no screw and no mark on either end",
    detail=[
        "Top and bottom are the same: four grooves at each end, the middle 93.5 mm smooth.",
        "End walls: seven grooves over the full height.",
        "The front and rear edges of the sleeve are square cuts; the plates sit 1.45 mm inside them.",
    ],
    printed="All words of the unit are on the top face (see the printing of the top). Label and serial sticker are on the underside.",
    refs=[
        see("SW", "left end, front edge and the ribs of the top", 0, 40, 0, 76.8, 0, 22.75),
        see("B12", "section of the sleeve at the front left corner", 0, 25, 60, 76.8, 0, 22.75),
        see("B10", "underside with the same ribs", 0, 119, 0, 76.8, 0, 0),
        ("PROF", "right end with its seven grooves", [138, 205, 690, 570]),
        see("B08", "front right corner", 95, 119, 60, 76.8, 0, 22.75),
        ("G2", "top drawing: ribs and outline", [28.9, 289.2, 157.9, 372.6]),
    ],
    build=[
        "Draw the section as given (outer line with its grooves, inner rounded opening) and pull it along y from 0 to 76.8.",
        "Break the sawn edges by about 0.1 mm so that they catch light.",
        "One black material with a fine noise in the normals; the ridges are worn a little brighter on used units.",
    ],
    mount="holds both end plates; four screws in each plate, 3 mm in from the inner walls",
    unknown=[
        "what the plate screws are screwed into (hidden behind the plates; most likely round channels in the inner corners)",
        "guides for the circuit board inside",
    ],
)
P.place("sleeve", "case", photo(59.5, "SPEC", "half of the width", 0.1), photo(38.4, SIX, "half of the depth", 0.1), 0)

# ---- front and rear plate ---------------------------------------------------------------------------------------------------
SINK = photo(1.45, "SW+B12+B09+B07+SFRONT", "plate face behind the end of the sleeve", 0.15)
FACE_F, FACE_R = photo(75.35, "SW+B12+SFRONT", "face of the front plate", 0.2), photo(
    1.45, "B09+B07+SREAR", "face of the rear plate", 0.2
)
THICK = est(1.5, "not visible; a countersunk M2.5 head is 1.5 mm high and lies flush in the plate", 0.5)
JACK_X, JACK_Z = [15.72, 30.70, 50.73, 65.71], 13.6
SCREWS = [(5.55, 4.45), (5.55, 18.1), (113.45, 4.45), (113.45, 18.1)]
front_xy = lambda x, z: [round(x - 59.5, 3), round(11.375 - z, 3)]
rear_xy = lambda x, z: [round(59.5 - x, 3), round(11.375 - z, 3)]
ring = lambda f, x, z, dia: circle(dia / 2, *f(x, z))
USB_HOLE = [(96.2, 7.35), (108.8, 7.35), (108.8, 16.0), (109.1, 16.0), (109.1, 19.0), (95.88, 19.0), (95.88, 16.0), (96.2, 16.0)]
SLOT = rounded(7.0, 9.6, 3.4, 59.5 - 85.35, 11.375 - 13.7)
PLATE = rounded(113.2, 19.35, 2.5)
SINK_CONE = [[0, 0], [1.45, 0], [1.45, 0.4], [2.575, 1.5], [2.575, 1.7], [0, 1.7]]


def plate(id, name, f, holes, dims, src, shows, build, words):
    P.part(
        id,
        name,
        "panel",
        dict(w=photo(113.2, src, "width of the plate", 0.4), hgt=photo(19.35, src, "height of the plate", 0.3), h=THICK),
        dims=dict(
            corner_r=photo(2.5, src, "outer corners", 0.4),
            below_end_of_sleeve=SINK,
            gap_to_sleeve=photo(0.45, src, "dark gap all round", 0.2),
            jack_hole_dia=photo(8.75, src, "hole round a phono socket", 0.25),
            screw_sink_dia=photo(5.15, src, "outer edge of the countersink, seen as a thin dark ring", 0.2),
            **dims,
        ),
        look=dict(type="panel", sunk=True, printed=False),
        profile=dict(
            kind="flat outline with holes; x right and y down as you look at the plate, counted from its middle",
            solids=[dict(xy=PLATE, holes=holes, h=1.5)] + [dict(rz=SINK_CONE, at=[*f(x, z), 0], cut=True) for x, z in SCREWS],
            base="back of the plate",
            c="photo",
            src=src,
            tol=0.2,
        ),
        material="sheet metal (aluminium or steel, not told apart on pictures)",
        colour=PLATE_GREY + " warm grey",
        finish="satin metallic coat with a fine grain; no printing at all",
        detail=words,
        refs=shows,
        build=build,
        mount="lies inside the open end of the sleeve, held by four countersunk screws",
        unknown=["thickness of the plate"],
    )


plate(
    "front_plate",
    "Front plate",
    front_xy,
    [ring(front_xy, x, JACK_Z, 8.75) for x in JACK_X] + [ring(front_xy, 83.05, 12.3, 3.5), [front_xy(x, z) for x, z in USB_HOLE]],
    dict(
        light_hole_dia=photo(3.5, "SW+B12+SFRONT", "hole of the power light", 0.1),
        usb_hole_w=photo(12.6, "B11+B08+SFRONT", "lower part of the USB hole", 0.25),
        usb_hole_w_top=photo(13.2, "B11+B08+SFRONT", "upper 3 mm of the USB hole", 0.25),
        usb_hole_h=photo(11.65, "B11+B08+SFRONT", "height of the USB hole", 0.3),
    ),
    "SW+B12+SFRONT",
    [
        see("SW", "whole front plate", 3, 116, 75, 77, 1.7, 21),
        see("SFRONT", "whole front plate, maker picture", 3, 116, 75, 77, 1.7, 21),
        ("HERO", "left two thirds of the plate close", [90, 430, 1760, 800]),
        see("B12", "finish of the plate in bright light", 3, 116, 75, 77, 1.7, 21),
    ],
    [
        "Cut the outline, four 8.75 mm holes, the 3.5 mm light hole, the stepped USB hole and four countersinks.",
        "Sink the face 1.45 mm behind the end of the sleeve and leave a 0.45 mm dark gap all round.",
    ],
    [
        "The USB hole is wider at the top: 13.2 mm over the upper 3 mm, 12.6 mm below, which leaves room for the ears of the socket's shell."
    ],
)
plate(
    "rear_plate",
    "Rear plate",
    rear_xy,
    [ring(rear_xy, x, JACK_Z, 8.75) for x in JACK_X] + [SLOT, ring(rear_xy, 100.05, 13.7, 3.2)],
    dict(
        selector_slot_w=photo(7.0, "B09+B07+SREAR", "slot of the CD / PHONO selector", 0.2),
        selector_slot_h=photo(9.6, "B09+B07+SREAR", "slot of the CD / PHONO selector, round ends", 0.3),
        ground_hole_dia=est(3.2, "clearance hole of an M3 stud, hidden under the lock washer", 0.3),
    ),
    "B09+B07+SREAR",
    [
        see("SREAR", "whole rear plate, maker picture", 3, 116, 0, 1.5, 1.7, 21),
        see("B09", "rear plate of the review unit", 3, 116, 0, 1.5, 1.7, 21),
        see("B07", "rear plate from another side", 3, 116, 0, 1.5, 1.7, 21),
        ("EREAR", "rear plate of a used unit", [53, 501, 1250, 1338]),
    ],
    [
        "Cut the outline, four 8.75 mm holes, the 7.0 x 9.6 mm slot with round ends, the hole of the ground stud and four countersinks.",
        "Sink the face 1.45 mm behind the end of the sleeve and leave a 0.45 mm dark gap all round.",
    ],
    ["Behind the slot everything is black."],
)
P.place(
    "front_plate",
    "front.plate",
    59.5,
    FACE_F - 1.5,
    photo(11.375, "SW+B12+SFRONT", "middle of the plate", 0.2),
    face="front",
    parent="case",
    note="base = back of the plate; its face lies at y 75.35",
)
P.place(
    "rear_plate",
    "rear.plate",
    59.5,
    FACE_R + 1.5,
    photo(11.375, "B09+B07+SREAR", "middle of the plate", 0.2),
    face="rear",
    parent="case",
    note="base = back of the plate; its face lies at y 1.45",
)

# ---- plate screws -------------------------------------------------------------------------------------------------------------
P.part(
    "plate_screw",
    "Plate screw, countersunk, cross recess",
    "screw",
    dict(
        dia=photo(4.8, "SW+SFRONT+SREAR+B12+B09", "head, read on three units", 0.15),
        h=est(6.0, "only the head shows; usual length for a thin plate", 2),
    ),
    dims=dict(
        cross_tip_to_tip=photo(2.9, "SFRONT+SREAR", "cross recess", 0.15),
        cross_arm_w=photo(0.75, "SFRONT+SREAR", "width of one arm", 0.1),
        head_above_plate=photo(0.25, "B12+B08+B09", "the flat head stands a little proud, its rim shows", 0.15),
        standard_head_dia_max=pub(4.7, "ISO7046", "M2.5"),
        standard_head_h=pub(1.5, "ISO7046", "M2.5"),
        thread_dia=est(2.5, "the head size is that of an M2.5 screw", 0.3),
    ),
    look=dict(type="screw", style="countersunk phillips nickel"),
    profile=dict(
        kind="turned, cross cut in",
        solids=[
            dict(
                rz=[[0, 0], [0.9, 0], [1.25, 0.4], [1.25, 4.5], [2.4, 5.65], [2.4, 5.94], [2.34, 6.0], [0, 6.0]],
                colour="#c9c6be",
                metal=True,
            ),
            dict(pts=[[-0.6, 4.7], [0.6, 4.7], [1.45, 6.05], [-1.45, 6.05]], d=0.75, cut=True, colour="#6e675c", metal=True),
            dict(
                pts=[[-0.6, 4.7], [0.6, 4.7], [1.45, 6.05], [-1.45, 6.05]],
                d=0.75,
                turn=90,
                cut=True,
                colour="#6e675c",
                metal=True,
            ),
            dict(rz=[[0, 4.2], [0.75, 5.2], [0.95, 6.05], [0, 6.05]], cut=True, colour="#6e675c", metal=True),
        ],
        base="tip of the screw",
        c="photo",
        src="SFRONT+SREAR",
        tol=0.15,
    ),
    material="steel, nickel plated",
    colour="#c9c6be nickel",
    finish="bright, flat top, sharp rim",
    refs=[
        ("HERO", "screw at the front left, straight on", [128, 535, 202, 610]),
        see("SW", "two screws at the front left", 3, 8, 74, 77, 2, 20.5),
        see("SREAR", "screws of the rear plate", 111, 116, 0, 2, 2, 20.5),
        see("B12", "screw at the lower left: how far the head stands out", 3, 8, 74, 77, 2, 7),
    ],
    build=[
        "Turn the outline, cut the cross with tapered arms and a cone in the middle.",
        "Turn every screw to its own angle (rot_deg): no two crosses stand alike.",
    ],
    unknown=["length and thread behind the plate"],
    standard="screw_countersunk_phillips_iso7046",
)
TURN_F, TURN_R = {(5.55, 4.45): 28, (5.55, 18.1): 14, (113.45, 4.45): -13, (113.45, 18.1): 24}, {
    (5.55, 4.45): 35,
    (5.55, 18.1): 34,
    (113.45, 4.45): 5,
    (113.45, 18.1): 41,
}
for i, (x, z) in enumerate(SCREWS):
    n = ("left_low", "left_high", "right_low", "right_high")[i]
    P.place(
        "plate_screw",
        f"front.screw_{n}",
        photo(x, "SW+B12+SFRONT", "head centre", 0.3),
        FACE_F + 0.25 - 6.0,
        photo(z, "SW+B12+SFRONT", "head centre", 0.3),
        rot=TURN_F[(x, z)],
        face="front",
        parent="front.plate",
        note="base = tip of the screw; the cross is turned as on the shop's photo, +-5 degrees",
    )
    P.place(
        "plate_screw",
        f"rear.screw_{n}",
        photo(x, "SREAR+B09+B07", "head centre", 0.3),
        FACE_R - 0.25 + 6.0,
        photo(z, "SREAR+B09+B07", "head centre", 0.3),
        rot=TURN_R[(x, z)],
        face="rear",
        parent="rear.plate",
        note="base = tip of the screw; the cross is turned as on the review unit, +-5 degrees",
    )


# ---- phono sockets --------------------------------------------------------------------------------------------------------------
def jack(id, name, insert, words):
    q = lambda r, z0, z1, a0, a1, n: [
        [
            round(r[0] + r[1] * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3),
            round(z0 + r[1] * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3),
        ]
        for i in range(n + 1)
    ]
    front = q((3.15, 1.0), 5.89, None, 0, 90, 6)
    P.part(
        id,
        name,
        "socket",
        dict(
            dia=photo(8.3, "B12+B11+B08+SW+SFRONT", "gold barrel, fitted in five pictures", 0.12),
            protrude=photo(6.89, "B12+B11+B08+B09+B07", "from the plate; 5.44 from the end of the sleeve", 0.25),
        ),
        dims=dict(
            front_edge_r=photo(1.0, "B12+B11+B08", "round of the outer front edge", 0.2),
            insert_dia=photo(5.9, "SFRONT+B11+SW", "coloured insert, about flush with the front", 0.2),
            pin_hole_dia=photo(3.5, "SFRONT+B11", "hole for the pin", 0.2),
            pin_hole_entry_dia=photo(4.5, "SFRONT+B11", "bevel round the hole", 0.3),
            plate_hole_dia=photo(8.75, "SFRONT+B12", "hole in the plate, dark ring round the barrel", 0.25),
            hidden_body_w=pub(10.0, "KYCON", "same class of socket"),
            hidden_body_h=pub(11.5, "KYCON", "same class of socket"),
            hidden_body_d=pub(10.0, "KYCON", "same class of socket"),
            axis_above_board=pub(6.5, "KYCON", "same class of socket"),
        ),
        look=dict(type="socket", style=f"rca_gold_{insert}"),
        profile=dict(
            kind="turned barrel, insert, plain block behind the plate",
            solids=[
                dict(rz=[[2.95, -2.0], [4.15, -2.0]] + front + [[2.95, 6.89], [2.95, -2.0]], colour=GOLD, metal=True),
                dict(
                    rz=[[1.75, -2.0], [2.95, -2.0], [2.95, 6.8], [2.25, 6.8], [1.75, 6.3], [1.75, -2.0]],
                    colour={"white": "#efeeea", "red": "#dd3d40"}[insert],
                ),
                dict(cyl=[3.5, 0.3], at=[0, 0, -2.0], colour="#2a2015"),
                dict(box=[10.0, 11.5, 10.0], at=[0, 0.75, -12.4], r=0.3, colour="#121213"),
            ],
            base="face of the plate",
            c="photo",
            src="B12+B11+B08",
            tol=0.25,
        ),
        material="brass barrel, gold plated; plastic insert; black plastic body (hidden)",
        colour=f"{GOLD} gold, {insert} insert",
        finish="polished barrel, smooth satin insert",
        detail=words,
        refs=[
            see("SFRONT", "the four outputs, straight on", 11, 70, 75, 83, 9, 18),
            see("SW", "the four outputs from the side", 11, 70, 75, 83, 9, 18),
            see("B11", "gold barrels and their front edge", 11, 70, 75, 83, 9, 18),
            see("B09", "the four inputs", 11, 70, -6, 2, 9, 18),
            ("KYCON", "the maker's model of the same class of socket"),
        ],
        build=[
            "Turn the gold ring (r 2.95 to 4.15) with a 1.0 mm round at its front, set the insert into it, leave a 3.5 mm hole with a 45 degree entry.",
            "The barrel comes out of the plate without a nut; a thin dark ring shows in the 8.75 mm hole.",
        ],
        mount="soldered on the circuit board, reaches out through the plate",
        unknown=["shape of the socket behind the plate (taken from the same class of socket)"],
        standard="rca_jack_pcb_single_kycon_klpx",
    )


jack(
    "rca_white",
    "Phono socket, gold with white insert (left channel)",
    "white",
    ["White = left. Two at the front (outputs), two at the rear (inputs)."],
)
jack(
    "rca_red",
    "Phono socket, gold with red insert (right channel)",
    "red",
    ["Red = right. Two at the front (outputs), two at the rear (inputs)."],
)
for i, (pair, side) in enumerate((("LEFT", "L"), ("LEFT", "R"), ("RIGHT", "L"), ("RIGHT", "R"))):
    kind = "rca_white" if side == "L" else "rca_red"
    word = {"L": "white", "R": "red"}[side]
    for wall, face_y, what, src in (("front", 75.35, "OUTPUTS", "B12+B11+B08+SFRONT"), ("rear", 1.45, "INPUTS", "B09+B07+SREAR")):
        P.put(
            kind,
            f"{wall}.{'out' if wall == 'front' else 'in'}_{pair.lower()}_{side.lower()}",
            (photo(JACK_X[i], src, "axis of the barrel", 0.25), photo(JACK_Z, src, "axis of the barrel", 0.25)),
            wall,
            f"{'Output' if wall == 'front' else 'Input'} {pair.lower()}, {'left' if side == 'L' else 'right'} channel ({word})",
            face=wall,
            face_y=face_y,
            top_label=side,
            top_group=[pair, what],
            manual_ref="6" if wall == "front" else "3",
        )

# ---- power light ----------------------------------------------------------------------------------------------------------------
dome = [[round(1.45 * math.cos(math.radians(a)), 3), round(3.2 + 1.4 * math.sin(math.radians(a)), 3)] for a in range(0, 91, 15)]
P.part(
    "power_light",
    "Power light, clear 3 mm LED",
    "led",
    dict(
        dia=photo(2.9, "SW+B12+HERO", "dome in its hole", 0.15),
        protrude=photo(1.05, "B12+B08", "tip in front of the plate", 0.25),
    ),
    dims=dict(
        hole_dia=photo(3.5, "SW+B12+SFRONT", "hole in the plate", 0.1),
        rim_dia=tp(3.2, "LED3", "rim behind the plate"),
        length=tp(4.6, "LED3", "rim to tip"),
    ),
    look=dict(type="led", style="round clear dome", light="#64c9e5"),
    profile=dict(
        kind="turned",
        solids=[dict(rz=[[0, 0], [1.6, 0], [1.6, 1.0], [1.45, 1.0]] + dome, at=[0, 0, -3.55], colour="#64c9e5", glow=0.9)],
        base="face of the plate",
        c="3p",
        src="LED3",
        tol=0.2,
    ),
    material="clear epoxy",
    colour="#64c9e5",
    finish="glossy",
    light=dict(
        colour="#64c9e5",
        edge="#00798c",
        where="the whole dome",
        off="dark and clear, looks nearly black in its hole",
        when="the unit is connected by USB and has power",
    ),
    detail=["No bezel: the bare dome looks out of a 3.5 mm hole."],
    refs=[
        ("HERO", "lit", [1185, 605, 1260, 680]),
        see("SW", "not lit", 81, 85, 75, 77, 10.3, 14.3),
        see("B12", "not lit, from above", 81, 85, 75, 77, 10.3, 14.3),
        ("LED3", "the usual 3 mm LED"),
    ],
    build=["Turn the dome; when lit give it a bright cyan core and a darker blue-green edge, with a faint glow on the plate."],
    standard="led_3mm",
)
P.put(
    "power_light",
    "front.power_light",
    (photo(83.05, "SW+B12+SFRONT", "centre of the hole", 0.2), photo(12.3, "SW+B12+SFRONT", "centre of the hole", 0.25)),
    "front",
    "Power light",
    face="front",
    face_y=75.35,
    top_label="POWER",
    manual_ref="2",
)

# ---- USB socket ------------------------------------------------------------------------------------------------------------------
UX, UZ = 102.25, 13.2
u = lambda x, z: [round(x - UX, 3), round(UZ - z, 3)]
ORANGE, SHELL = "#e8762b", "#cdc9c3"
FRONT_UP = [
    u(*q)
    for q in (
        (96.4, 14.6),
        (96.4, 18.05),
        (96.68, 18.12),
        (96.85, 18.42),
        (107.7, 18.42),
        (107.87, 18.12),
        (108.15, 18.05),
        (108.15, 14.6),
        (106.7, 14.6),
        (106.7, 15.62),
        (104.93, 17.27),
        (99.56, 17.27),
        (97.88, 15.6),
        (97.88, 14.6),
    )
]
FRONT_LOW = [
    u(*q)
    for q in (
        (96.45, 10.08),
        (96.45, 7.72),
        (108.15, 7.72),
        (108.15, 10.08),
        (106.6, 10.08),
        (106.6, 9.45),
        (106.47, 9.13),
        (106.15, 9.0),
        (98.4, 9.0),
        (98.03, 9.13),
        (97.9, 9.45),
        (97.9, 10.08),
    )
]
CAVITY = [u(*q) for q in ((98.02, 9.1), (106.5, 9.1), (106.5, 15.45), (104.85, 17.1), (99.65, 17.1), (98.02, 15.45))]
INSERT = [u(*q) for q in ((96.75, 7.95), (107.8, 7.95), (107.8, 18.6), (96.75, 18.6))]
HULL = [u(*q) for q in ((96.4, 7.72), (108.15, 7.72), (108.15, 18.95), (96.4, 18.95))]
EAR_L = [
    u(*q)
    for q in (
        (95.92, 16.7),
        (95.92, 18.5),
        (96.05, 18.83),
        (96.35, 18.97),
        (96.95, 18.97),
        (96.95, 18.67),
        (96.5, 18.67),
        (96.3, 18.45),
        (96.3, 16.7),
    )
]
EAR_R = [
    u(*q)
    for q in (
        (108.5, 16.75),
        (108.5, 18.5),
        (108.37, 18.83),
        (108.07, 18.97),
        (107.62, 18.97),
        (107.62, 18.67),
        (107.92, 18.67),
        (108.12, 18.45),
        (108.12, 16.75),
    )
]
at_box = lambda x0, x1, z0, z1: [round((x0 + x1) / 2 - UX, 3), round(UZ - (z0 + z1) / 2, 3)]
slab = lambda x0, x1, z0, z1, h, top, colour, **k: dict(
    box=[round(x1 - x0, 3), round(z1 - z0, 3), h], at=[*at_box(x0, x1, z0, z1), round(top - h, 3)], colour=colour, **k
)
BEND = [
    [round(r * math.cos(math.radians(a)), 3), round(r * math.sin(math.radians(a)), 3)]
    for r, L in ((0.55, range(90, 181, 15)), (0.25, range(180, 89, -15)))
    for a in L
]
bend = lambda x0, x1: dict(
    pts=BEND,
    d=round(x1 - x0, 3),
    at=[round((x0 + x1) / 2 - UX, 3), round(UZ - 18.4, 3), -0.65],
    turn=90,
    colour=SHELL,
    metal=True,
)
P.part(
    "usb_b",
    "USB type B socket, orange insert",
    "socket",
    dict(
        w=photo(11.75, "SFRONT+B11+B08", "metal shell", 0.2),
        hgt=photo(11.28, "SFRONT+B11+B08", "metal shell with its folded top edge", 0.25),
        recess=photo(0.1, "B08+B12", "front of the shell behind the face of the plate", 0.2),
    ),
    dims=dict(
        plug_opening_w=pub(8.45, "USB_B", "opening"),
        plug_opening_h=pub(7.78, "USB_B", "opening"),
        opening_chamfer=pub(1.63, "USB_B", "both upper corners at 45 degrees"),
        opening_w_seen=photo(8.8, "SFRONT+B11", "between the inner edges of the shell front", 0.25),
        tongue_w=pub(5.6, "USB_B"),
        tongue_h=pub(3.18, "USB_B"),
        tongue_w_seen=photo(5.69, "SFRONT+B11+B08", "tongue", 0.2),
        tongue_front_behind_shell=pub(0.5, "USB_B"),
        cavity_depth=pub(8.88, "USB_B"),
        contact_w=pub(1.0, "USB_B"),
        contact_off_middle=pub(1.25, "USB_B", "two above, two below the tongue"),
        shell_depth=tp(16.5, "std:usb_b_receptacle", "same class of socket"),
        sheet=est(0.3, "usual sheet of such a shell", 0.1),
        ear_t=photo(0.38, "SFRONT+B08", "ear at each upper side", 0.1),
    ),
    look=dict(type="socket", style="usb_b orange", insert=ORANGE),
    profile=dict(
        kind="sheet metal shell round an orange block with the tongue; x right and y down as you look at it, from (102.25, 13.2)",
        solids=[
            dict(
                xy=HULL,
                holes=[[u(*q) for q in ((96.72, 8.02), (107.83, 8.02), (107.83, 18.65), (96.72, 18.65))]],
                h=15.9,
                at=[0, 0, -16.6],
                colour=SHELL,
                metal=True,
            ),
            dict(xy=FRONT_UP, h=0.3, at=[0, 0, -0.4], colour=SHELL, metal=True),
            dict(xy=FRONT_LOW, h=0.3, at=[0, 0, -0.4], colour=SHELL, metal=True),
            bend(96.95, 98.3),
            bend(99.75, 101.45),
            bend(102.95, 104.65),
            bend(106.15, 107.62),
            dict(xy=EAR_L, h=6.0, at=[0, 0, -6.2], colour=SHELL, metal=True),
            dict(xy=EAR_R, h=6.0, at=[0, 0, -6.2], colour=SHELL, metal=True),
            slab(96.75, 98.2, 7.55, 7.95, 4.0, -0.45, ORANGE),
            slab(106.2, 107.9, 7.55, 7.95, 4.0, -0.45, ORANGE),
            slab(96.4, 97.45, 10.95, 14.6, 0.3, -0.45, SHELL, metal=True),
            slab(107.0, 107.7, 10.95, 14.6, 0.3, -0.45, SHELL, metal=True),
            slab(96.35, 97.9, 10.05, 10.95, 3.0, -0.42, ORANGE),
            slab(106.5, 107.95, 10.05, 10.95, 3.0, -0.42, ORANGE),
            dict(xy=INSERT, holes=[CAVITY], h=8.3, at=[0, 0, -8.98], colour=ORANGE),
            dict(xy=INSERT, h=7.0, at=[0, 0, -15.98], colour=ORANGE),
            dict(box=[5.6, 3.18, 8.38], at=[round(102.2 - UX, 3), round(UZ - 13.44, 3), -8.98], bevel=0.38, colour=ORANGE),
            slab(100.05, 101.05, 14.95, 15.1, 6.5, -1.3, "#d9b25c", metal=True),
            slab(102.53, 103.53, 14.95, 15.1, 6.5, -1.3, "#d9b25c", metal=True),
            slab(100.05, 101.05, 11.78, 11.93, 6.5, -1.3, "#d9b25c", metal=True),
            slab(103.35, 104.35, 11.78, 11.93, 6.5, -1.3, "#d9b25c", metal=True),
        ],
        base="face of the plate",
        c="photo",
        src="SFRONT+B11+B08",
        tol=0.25,
    ),
    material="nickel plated steel shell, orange plastic insert, gold plated contacts",
    colour=f"{SHELL} nickel, {ORANGE} orange insert",
    finish="bright shell, satin insert; the insert reads #ff8a30 in full light and #590f0b deep inside",
    detail=[
        "The front of the shell is two pieces with gaps between them: an arch above (cut corners toward the plug opening) and a trough below.",
        "In the gap at each side a silver spring strip shows (z 10.95 to 14.6) and under it an orange ledge (z 10.05 to 10.95).",
        "The top edge of the shell is a bend of 0.55 mm radius; three slots 1.45 mm wide at x 99.0, 102.2 and 105.4 go through the bend and show the orange block.",
        "At both upper corners the edge of the side sheet shows as a small hook beside the arch, 0.38 mm thick, down to z 16.7, with a tiny relief hole next to it.",
        "Below the trough the orange block shows as two small patches at its ends (x 96.75 to 98.2 and 106.2 to 107.9).",
        "The cut corners of the opening are at the top.",
    ],
    refs=[
        ("HERO", "straight on, close", [1392, 555, 1575, 715]),
        see("SFRONT", "maker picture", 95.5, 109.5, 75, 77, 7, 19.5),
        see("B11", "review unit from above", 95.5, 109.5, 75, 77, 7, 19.5),
        see("SW", "second unit from the left", 95.5, 109.5, 75, 77, 7, 19.5),
        ("USB_B", "opening, tongue and contacts in the standard"),
    ],
    build=[
        "Bend the shell from 0.3 mm sheet: arch, trough, bent top edge with three slots, a hook at each upper side.",
        "Fill it with the orange block; cut the plug opening 8.88 mm deep and leave the tongue 0.5 mm behind the front.",
        "Two contacts above and two below the tongue.",
    ],
    mount="on the circuit board; its front looks out of the stepped hole in the plate and touches it nowhere",
    standard="usb_b_receptacle",
)
P.put(
    "usb_b",
    "front.usb",
    (
        photo(UX, "SFRONT+B11+B08", "middle of the plug opening", 0.25),
        photo(UZ, "SFRONT+B11+B08", "middle of the plug opening", 0.25),
    ),
    "front",
    "USB port: power and audio",
    face="front",
    face_y=75.35,
    top_label="USB",
    manual_ref="1",
)

# ---- CD / PHONO selector ------------------------------------------------------------------------------------------------------
P.part(
    "selector_cap",
    "CD / PHONO selector: round metal cap in a slot",
    "switch",
    dict(
        dia=photo(6.0, "SREAR+B09+B07+B10", "cap", 0.15),
        protrude=photo(5.6, "B09+B07+B10", "from the plate; 4.18 from the end of the sleeve", 0.3),
    ),
    dims=dict(
        edge_bevel=photo(0.35, "SREAR+B09", "front edge", 0.1),
        slot_w=photo(7.0, "SREAR+B09", "slot in the plate", 0.2),
        slot_h=photo(9.6, "SREAR+B09", "slot in the plate", 0.3),
        slot_centre_x=photo(85.35, "SREAR+B09", "slot in the plate", 0.2),
        slot_z0=photo(8.9, "SREAR+B09", "slot in the plate", 0.25),
        slot_z1=photo(18.5, "SREAR+B09", "slot in the plate", 0.25),
        z_phono=photo(11.95, "B09+B07", "down, on the review unit", 0.25),
        z_cd=photo(15.4, "SREAR+EREAR", "up, on the maker picture", 0.3),
    ),
    look=dict(type="switch", shape="slide", style="slide_2pos_vertical metal", cap_color="#d1d1cf"),
    profile=dict(
        kind="turned cap; behind it the black slider that keeps the slot dark",
        solids=[
            dict(rz=[[0, -0.6], [3.0, -0.6], [3.0, 5.25], [2.65, 5.6], [0, 5.6]], colour="#d1d1cf", metal=True),
            dict(cyl=[3.0, 2.5], at=[0, 0, -3.0], colour="#141415"),
            dict(box=[9.0, 14.0, 0.6], at=[0, -1.75, -3.4], colour="#0b0b0c"),
        ],
        base="face of the plate",
        c="photo",
        src="SREAR+B09+B07",
        tol=0.3,
    ),
    material="turned aluminium cap on a small slide switch",
    colour="#d1d1cf silver",
    finish="fine turned metal, bright bevel",
    motion=dict(
        kind="slide",
        axis="z",
        travel_mm=photo(3.45, "SREAR+B09+B07", "between the two places of the cap", 0.35),
        positions=["PHONO: down, z 11.95", "CD: up, z 15.4"],
    ),
    refs=[
        see("SREAR", "cap up in its slot", 81, 90, -5, 2, 8, 19.5),
        see("B09", "cap down in its slot", 81, 90, -5, 2, 8, 19.5),
        see("B07", "how far it stands out", 81, 90, -5, 2, 8, 19.5),
        ("PROF", "from the side", [788, 305, 858, 375]),
    ],
    build=[
        "Turn the cap with a 0.35 mm bevel, place it in the slot at one of its two heights.",
        "Close the slot behind it with a black plate.",
    ],
    mount="slide switch on the circuit board, only the cap reaches out",
    unknown=["the switch behind the plate"],
)
P.put(
    "selector_cap",
    "rear.input_selector",
    (photo(85.39, "SREAR+B09+B07+B10", "axis of the cap", 0.2), photo(11.95, "B09+B07", "cap down = PHONO", 0.25)),
    "rear",
    "Input selector: CD (up) or PHONO (down)",
    face="rear",
    face_y=1.45,
    position=0,
    positions=[dict(name="PHONO", z=11.95), dict(name="CD", z=15.4)],
    top_labels=["CD (UP)", "PHONO (DOWN)"],
    manual_ref="4",
)

# ---- ground post: washer, hex nut, washer, thumb nut on a stud ------------------------------------------------------------------
GX, GZ = 100.05, 13.7
POST = "B09+B07+B10+SREAR"
post_refs = lambda what: [
    see("B09", what, 96, 104, -10, 2, 9.5, 18),
    see("B10", what + ", from below", 96, 104, -10, 2, 9.5, 18),
    see("SREAR", what + ", maker picture", 96, 104, -10, 2, 9.5, 18),
    ("PROF", what + ", from the side", [725, 360, 848, 450]),
]
P.part(
    "ground_lock_washer",
    "Ground post: toothed lock washer",
    "ring",
    dict(dia=photo(7.2, POST, "over the teeth", 0.25), h=photo(0.6, POST, "teeth twisted, so thicker than its sheet", 0.2)),
    dims=dict(teeth=photo(12, "B09+SREAR", "counted", 1), bore=est(3.2, "slides over an M3 stud", 0.2)),
    look=dict(type="ring", style="external tooth lock washer"),
    profile=dict(
        kind="flat star",
        solids=[dict(xy=polar(12, 2.75, 3.6, 0.5, 0.3), holes=[circle(1.6)], h=0.45, at=[0, 0, 0.08])],
        base="face of the plate",
        c="photo",
        src=POST,
        tol=0.2,
    ),
    material="steel, zinc plated",
    colour="#a5a8a4 zinc",
    finish="bluish, a little dull",
    refs=post_refs("toothed washer on the plate"),
    build=["Cut the star with twelve teeth and twist each tooth about 10 degrees."],
)
hexagon = [
    [round(5.5 / math.sqrt(3) * math.cos(math.radians(60 * i)), 3), round(5.5 / math.sqrt(3) * math.sin(math.radians(60 * i)), 3)]
    for i in range(6)
]
P.part(
    "ground_hex_nut",
    "Ground post: hex nut",
    "ring",
    dict(
        dia=photo(6.3, POST, "across the corners, so 5.5 across the flats: M3", 0.25),
        h=photo(2.4, POST, "0.7 to 3.1 from the plate", 0.25),
    ),
    dims=dict(across_flats=est(5.5, "size of an M3 nut; 6.3 across the corners fits it", 0.2), bore=est(3.0, "M3 thread", 0.2)),
    look=dict(type="ring", style="hex nut"),
    profile=dict(
        kind="hexagon with bevelled corners",
        solids=[
            dict(
                xy=hexagon,
                holes=[circle(1.5)],
                h=2.4,
                within=dict(rz=[[0, 0], [2.8, 0], [3.25, 0.3], [3.25, 2.1], [2.8, 2.4], [0, 2.4]]),
            )
        ],
        base="0.7 from the plate",
        c="photo",
        src=POST,
        tol=0.25,
    ),
    material="steel, zinc plated",
    colour="#a5a8a4 zinc",
    finish="bluish, a little dull",
    refs=post_refs("hex nut that holds the stud"),
    build=["Hexagon 5.5 across the flats, corners bevelled at both ends."],
)
P.part(
    "ground_flat_washer",
    "Ground post: thin flat washer",
    "ring",
    dict(dia=photo(6.3, POST, "outer diameter", 0.3), h=photo(0.6, POST, "3.1 to 3.7 from the plate", 0.2)),
    dims=dict(bore=est(3.2, "slides over an M3 stud", 0.2)),
    look=dict(type="ring", style="flat washer"),
    profile=dict(
        kind="turned ring",
        solids=[dict(rz=[[1.6, 0], [3.1, 0], [3.15, 0.08], [3.15, 0.52], [3.1, 0.6], [1.6, 0.6], [1.6, 0]])],
        base="3.1 from the plate",
        c="photo",
        src=POST,
        tol=0.2,
    ),
    material="steel, zinc plated",
    colour="#8f928f zinc",
    finish="dull, darker than the nuts",
    refs=post_refs("thin washer under the thumb nut"),
    build=["Plain ring; the wire of the turntable goes between it and the thumb nut."],
)
P.part(
    "ground_stud",
    "Ground post: threaded stud",
    "other",
    dict(
        dia=photo(2.9, "B09+B07+SREAR", "end of the stud in the face of the thumb nut", 0.2),
        h=est(16.0, "only its end shows; it must reach from behind the plate to 11.2 mm in front of it", 3),
    ),
    dims=dict(end_in_front_of_nut=photo(0.25, "B09+B07+B10", "flush to 0.4 proud", 0.2)),
    look=dict(type="other", style="threaded stud"),
    profile=dict(
        kind="turned",
        solids=[dict(rz=[[0, 0], [1.45, 0], [1.45, 15.7], [1.2, 16.0], [0, 16.0]])],
        base="hidden end, 4.8 behind the face of the plate",
        c="photo",
        src="B09+B07+SREAR",
        tol=0.3,
    ),
    material="steel, zinc plated",
    colour="#a5a8a4 zinc",
    finish="threaded, M3 (est)",
    refs=post_refs("end of the stud in the middle of the thumb nut"),
    build=["Rod with an M3 thread; only the last millimetre can be seen."],
    unknown=["length behind the plate"],
)
P.part(
    "ground_thumb_nut",
    "Ground post: knurled thumb nut",
    "terminal",
    dict(
        dia=photo(7.9, POST, "over the grooves", 0.2),
        protrude=photo(10.95, POST, "front face from the plate; 9.5 from the end of the sleeve", 0.35),
    ),
    dims=dict(
        ring_dia=photo(7.0, POST, "thin ring at the foot, 3.7 to 4.4 from the plate", 0.25),
        collar_dia=photo(6.9, POST, "4.4 to 5.75 from the plate", 0.25),
        neck_dia=photo(6.6, POST, "5.75 to 6.5 from the plate", 0.3),
        grooved_length=photo(4.45, POST, "6.5 to 10.95 from the plate", 0.3),
        grooves=photo(28, "B09+B07+B10", "counted on the review unit; the maker picture draws 32", 3),
        groove_depth=est(0.3, "too fine for the pictures; read from the light and dark lines", 0.15),
        base_from_plate=photo(3.7, POST, "stands on the thin washer", 0.25),
    ),
    look=dict(type="terminal", style="ground", cap_color="#bcb8af"),
    profile=dict(
        kind="turned foot, straight grooves on the grip",
        solids=[
            dict(
                rz=[
                    [1.5, 3.7],
                    [3.4, 3.7],
                    [3.5, 3.8],
                    [3.5, 4.3],
                    [3.45, 4.4],
                    [3.45, 5.7],
                    [3.3, 5.75],
                    [3.3, 6.55],
                    [1.5, 6.55],
                    [1.5, 3.7],
                ]
            ),
            dict(
                xy=polar(28, 3.65, 3.95, 0.45, 0.3),
                holes=[circle(1.5)],
                h=4.45,
                at=[0, 0, 6.5],
                within=dict(rz=[[0, 6.5], [3.75, 6.5], [3.95, 6.75], [3.95, 10.55], [3.6, 10.95], [0, 10.95]]),
            ),
        ],
        base="face of the plate (the nut itself starts at 3.7)",
        c="photo",
        src=POST,
        tol=0.3,
    ),
    material="brass, nickel plated",
    colour="#bcb8af nickel",
    finish="bright, straight knurl; the review unit has traces of a reddish thread lock on the thin ring",
    motion=dict(kind="screw", axis="y", note="unscrews toward the rear to clamp the earth wire"),
    refs=post_refs("knurled thumb nut"),
    build=["Turn the foot in three steps, then the grip with 28 straight grooves and bevelled ends; an M3 hole goes through."],
    mount="screwed on the stud by hand",
    unknown=["how far it was screwed in: the maker picture shows it 2.3 mm nearer to the plate"],
)
gx, gz = photo(GX, POST, "axis of the post", 0.2), photo(GZ, POST, "axis of the post", 0.25)
P.place("ground_lock_washer", "rear.ground_lock_washer", gx, FACE_R, gz, face="rear", parent="rear.plate")
P.place("ground_hex_nut", "rear.ground_hex_nut", gx, FACE_R - 0.7, gz, rot=12, face="rear", parent="rear.ground_lock_washer")
P.place("ground_flat_washer", "rear.ground_flat_washer", gx, FACE_R - 3.1, gz, face="rear", parent="rear.ground_hex_nut")
P.place("ground_stud", "rear.ground_stud", gx, FACE_R - 11.2 + 16.0, gz, face="rear", parent="rear.plate")
P.put(
    "ground_thumb_nut",
    "rear.ground",
    (gx, gz),
    "rear",
    "Grounding terminal",
    face="rear",
    face_y=1.45,
    top_label="GND",
    manual_ref="5",
)

# ---- underside: label and sticker ------------------------------------------------------------------------------------------------
LEGAL = [
    ("THIS DEVICE COMPLIES WITH PART 15 OF THE FCC RULES.", 100.6, 48.1, 15.0, 16.9),
    ("OPERATION IS SUBJECT  TO THE FOLLOWING TWO CONDITIONS:", 100.7, 43.1, 17.9, 19.9),
    ("(1) THIS DEVICE MAY NOT CAUSE HARMFUL  INTERFERENCE, AND", 100.9, 42.3, 20.8, 22.8),
    ("(2) THIS DEVICE MUST ACCEPT ANY INTERFERENCE RECEIVED,", 100.9, 44.7, 23.8, 25.8),
    ("INCLUDING INTERFERENCE THAT MAY CAUSE UNDESIRED OPERATION.", 100.9, 37.8, 26.7, 28.7),
    ("MADE IN CHINA", 100.9, 85.3, 29.2, 30.8),
]
MARKS = [
    ("FCC mark", 35.5, 26.9, 15.2, 21.7),
    ("RCM mark (tick in a triangle)", 25.0, 16.6, 15.2, 21.6),
    ("CE mark", 35.8, 26.7, 23.0, 29.7),
    ("crossed-out wheeled bin", 23.6, 18.1, 22.5, 28.2),
    ("bar under the bin", 23.1, 18.6, 28.8, 30.0),
]
own = lambda x0, x1, y0, y1, cx, cy: [round(cx - x0, 2), round(y0 - cy, 2), round(cx - x1, 2), round(y1 - cy, 2)]
P.part(
    "legal_label",
    "Underside: black legal label",
    "label",
    dict(
        w=photo(92.0, "B10", "x 13.2 to 105.2", 0.4),
        d=photo(18.4, "B10", "y 13.2 to 31.6", 0.4),
        h=est(0.1, "printed foil", 0.05),
    ),
    dims=dict(
        letter_h=photo(1.4, "B10", "capitals of the five lines, 1.9 to 2.0 with brackets", 0.2),
        line_pitch=photo(2.93, "B10", "between the lines", 0.1),
    ),
    look=dict(type="label"),
    material="plastic foil, printed",
    colour="#0b0c0c black",
    finish="glossy, much smoother than the case; white print",
    printed=dict(
        color="#f1f3f2",
        axes="mm from the middle of the label, x right and y down as you read it (the rear edge of the unit is up)",
        lines=[dict(text=t, rect=own(x0, x1, y0, y1, 59.2, 22.4)) for t, x0, x1, y0, y1 in LEGAL],
        marks=[dict(what=t, rect=own(x0, x1, y0, y1, 59.2, 22.4)) for t, x0, x1, y0, y1 in MARKS],
        typeface="plain upright sans serif, capitals only",
    ),
    refs=[
        see("B10", "label on the underside", 13.2, 105.2, 13.2, 31.6, 0, 0),
        ("BONEDO", "review with the picture of the underside"),
    ],
    build=["Lay a glossy black foil on the smooth middle of the underside and print the lines and marks at their places."],
)
P.part(
    "serial_sticker",
    "Underside: white serial number sticker",
    "label",
    dict(
        w=photo(29.8, "B10", "x 46.7 to 76.5", 0.4), d=photo(8.3, "B10", "y 35.4 to 43.7", 0.3), h=est(0.1, "paper sticker", 0.05)
    ),
    dims=dict(
        corner_r=photo(1.2, "B10", "round corners", 0.3),
        barcode_w=photo(21.0, "B10", "bars, x 72.5 to 51.5", 0.5),
        barcode_h=photo(3.8, "B10", "bars, y 36.5 to 40.3", 0.3),
        number_h=photo(1.8, "B10", "number line, y 40.8 to 42.6", 0.3),
    ),
    look=dict(type="label"),
    material="paper",
    colour="#f4f4f1 white",
    finish="matt, black print",
    printed=dict(
        color="#1a1a1a",
        axes="mm from the middle of the sticker, x right and y down as you read it (the rear edge of the unit is up)",
        barcode=own(72.5, 51.5, 36.5, 40.3, 61.6, 39.55),
        number=dict(
            text="(21)A00000000000000",
            rect=own(72.5, 51.5, 40.8, 42.6, 61.6, 39.55),
            note="made-up number: every unit has its own, A and 14 digits",
        ),
    ),
    refs=[
        see("B10", "sticker on the underside", 46.7, 76.5, 35.4, 43.7, 0, 0),
        ("BONEDO", "review with the picture of the underside"),
    ],
    build=[
        "White sticker with a one-dimensional barcode and one line of figures under it; it is stuck on by hand, 0.7 degrees askew on the review unit."
    ],
)
P.place(
    "legal_label",
    "bottom.legal_label",
    photo(59.2, "B10", "middle", 0.4),
    photo(22.4, "B10", "middle", 0.4),
    0,
    rot=180,
    face="bottom",
    parent="case",
    note="reads with the rear edge up",
)
P.place(
    "serial_sticker",
    "bottom.serial_sticker",
    photo(61.6, "B10", "middle", 0.4),
    photo(39.55, "B10", "middle", 0.4),
    0,
    rot=180.7,
    face="bottom",
    parent="case",
    note="reads with the rear edge up, 0.7 degrees askew",
)

# =====================================================================================================================
# 4. PRINTING ON THE TOP: production units; nothing is printed on the front, the rear and the ends
# =====================================================================================================================
WHITE, BLUE, TOPS = "#f2f4f4", "#1fa5e3", "B12+B11+B08"
FONT = "wide plain sans serif (an extended grotesque), medium weight"


def word(text, x0, y0, x1, y1, color=WHITE, cap=None, up=0.0, **kw):
    """a printed word by the box round its letters; words in brackets are taller than their capitals"""
    box = dict(x0=x0, y0=y0, x1=x1, y1=y1, x=(x0 + x1) / 2, y=(y0 + y1) / 2, w=x1 - x0, h=y1 - y0)
    if cap:
        P.print(
            "printed_text",
            [x0, y0, x1, y1],
            TOPS,
            text=text,
            size_mm=cap,
            text_size=round(cap / 0.716, 2),
            color=color,
            level=0.01,
            font=FONT,
            note=f"box with its brackets; the capitals start {up:g} mm lower and are {cap:g} high",
            **kw,
        )
    else:
        P.text(text, Shape(box, TOPS, "photo", 0.1, text), color=color, level=0.01, font=FONT, **kw)


for q in ((15.05, 1.94, 16.38, 3.70), (50.08, 2.11, 51.41, 3.87), (15.13, 73.36, 16.46, 75.12), (50.16, 73.39, 51.49, 75.15)):
    word("L", *q)
for q in ((29.93, 1.96, 31.54, 3.72), (64.92, 2.13, 66.54, 3.89), (29.99, 73.34, 31.60, 75.10), (64.97, 73.43, 66.59, 75.19)):
    word("R", *q)
word("LEFT", 20.11, 5.04, 26.39, 6.84)
word("RIGHT", 54.15, 5.16, 62.35, 6.96)
word("INPUTS", 35.31, 8.02, 46.24, 10.18)
word("CD (UP)", 80.61, 2.02, 90.31, 4.25, cap=1.76, up=0.20)
word("PHONO (DOWN)", 75.35, 6.91, 95.57, 9.14, cap=1.76, up=0.20)
word("GND", 97.20, 2.23, 103.17, 4.09)
word("DS1", 24.86, 41.24, 36.19, 43.93, color=BLUE, note="model name, plain typeface, not the maker's letter shapes")
word("DVS INTERFACE", 60.12, 41.38, 94.01, 44.21, cap=2.0, up=0.0)
word("OUTPUTS", 33.62, 66.99, 48.03, 69.16)
word("LEFT", 20.15, 70.31, 26.43, 72.11)
word("RIGHT", 54.16, 70.34, 62.36, 72.14)
word("POWER", 77.97, 73.49, 87.95, 75.34)
word("USB", 99.80, 73.61, 105.01, 75.46)
P.print(
    "printed_line",
    [39.58, 40.88, 39.91, 44.75],
    TOPS,
    points=[[39.745, 40.88], [39.745, 44.75]],
    line_mm=0.4,
    color=WHITE,
    level=0.01,
    note="thin upright line between the model name and the next words",
)
P.brand([24.88, 32.17, 94.29, 37.41], TOPS, "maker's name, one line, white")
P.brand([42.97, 40.62, 57.14, 44.04], TOPS, "name of the DJ software, white")
DASHES = [
    (8, 18.55, 28.05, 2.92),
    (8, 53.75, 63.21, 3.22),
    (18, 29.14, 52.67, 6.06),
    (14, 75.93, 95.40, 5.86),
    (18, 28.89, 52.38, 71.17),
    (8, 18.30, 27.84, 73.97),
    (8, 53.42, 62.86, 74.24),
]
for n, x0, x1, y in DASHES:
    for i in range(n):
        x = x0 + (x1 - x0) * i / (n - 1)
        P.print(
            "printed_box",
            [round(x - 0.4, 2), round(y - 0.3, 2), round(x + 0.4, 2), round(y + 0.3, 2)],
            TOPS,
            corner_r=0.15,
            color=BLUE,
            level=0.01,
        )

# =====================================================================================================================
# 5. WHAT ELSE IS IN THE BOX (loose, not shown in the normal view)
# =====================================================================================================================
aside = lambda v, tol=50: est(v, "laid out round the unit to look at it; not a measured place", tol)
CON = "+-5 to 10 %: read on the photo of the contents, whose camera was solved from the unit itself (the guide in it comes out 139.5 mm wide, true 139.7)"
P.part(
    "stick_on_foot",
    "Loose stick-on foot",
    "foot",
    dict(
        dia=photo(8.8, "EBOX", "on the sheet beside the unit", 0.8),
        h=est(2.8, "height not visible; the nearest class (3M SJ5076) is 8.0 x 2.8", 1),
    ),
    dims=dict(nearest_class_dia=pub(8.0, "BUMPON", "SJ5076"), nearest_class_h=pub(2.8, "BUMPON", "SJ5076")),
    look=dict(type="foot", style="round self-adhesive"),
    profile=dict(
        kind="turned",
        solids=[dict(rz=[[0, 0], [4.4, 0], [4.4, 1.6], [4.0, 2.4], [3.2, 2.8], [0, 2.8]])],
        base="glued side",
        c="est",
        src="BUMPON",
        tol=1,
    ),
    material="rubber or felt with adhesive (not told apart on the picture)",
    colour="#8b8e90 grey",
    finish="matt",
    detail=[
        "Four on a small sheet lay beside a used unit from Japan. The guide does not list them and the reviewer found no feet, so they are not fitted here."
    ],
    refs=[
        ("EBOX", "sheet with four round feet, above the unit", [606, 1018, 690, 1072]),
        ("BONEDO", "says that the unit comes without rubber feet"),
        ("BUMPON", "the nearest class of foot"),
    ],
    build=["Small round pad. To stand the unit on them put one near each corner of the smooth middle of the underside."],
    unknown=["height", "where the maker wants them: no place is marked on the underside"],
)
P.part(
    "foot_sheet",
    "Backing sheet of the stick-on feet",
    "other",
    dict(w=photo(42, "EBOX", "sheet", 4), d=photo(32, "EBOX", "sheet", 4), h=est(0.15, "coated paper", 0.1)),
    dims=dict(pitch_x=photo(12.0, "EBOX", "between the feet", 1.5), pitch_y=photo(11.4, "EBOX", "between the feet", 1.5)),
    look=dict(type="other"),
    material="coated paper",
    colour="#e9e8e4 white",
    finish="smooth; a small black print on its right half",
    refs=[("EBOX", "sheet above the unit", [606, 1018, 690, 1072]), ("BUMPON", "such feet come on a sheet")],
    build=["Thin white sheet with the four feet in two rows on its left half."],
)
P.part(
    "carton",
    "Retail carton",
    "other",
    dict(w=tp(348, "BH", "13.7 inch", 6), d=tp(335, "BH", "13.2 inch", 6), h=tp(61, "BH", "2.4 inch", 3)),
    dims=dict(
        w_seen=photo(348, "B06", "front face, solved camera", 12), h_seen=photo(60, "B06", "narrow side, solved camera", 4)
    ),
    look=dict(type="other"),
    material="printed cardboard, about 0.5 mm board",
    colour="#151517 black",
    finish="glossy print, white cut edges",
    printed="front: picture of records, discs, a screen and the unit on black, maker's name across the lower half (blank zone), DS1 | PROFESSIONAL 2-CHANNEL SERATO DJ DVS INTERFACE below a thin line; narrow side: the same words",
    refs=[
        ("B01", "front and two narrow sides", [510, 70, 1486, 1170]),
        ("B06", "behind the contents", [480, 44, 1330, 640]),
        ("EBOX", "front", [185, 355, 832, 936]),
    ],
    build=["Flat box with a tuck flap on the left narrow side; leave the picture and the names blank or put your own artwork."],
)
vinyl = [
    [3.63, 0],
    [50, 0],
    [54, 0.2],
    [146, 0.2],
    [149, 0],
    [150.4, 0.1],
    [150.8, 0.6],
    [150.8, 1.3],
    [150.4, 1.8],
    [149, 1.9],
    [146, 1.7],
    [54, 1.7],
    [50, 1.9],
    [3.63, 1.9],
    [3.63, 0],
]
P.part(
    "control_record",
    "Control record, 12 inch",
    "other",
    dict(dia=pub(301.6, "RIAA", "12-inch record", 0.8), h=pub(1.9, "RIAA", "thickness at the label", 0.3)),
    dims=dict(
        hole_dia=pub(7.26, "RIAA", "centre hole", 0.05),
        label_dia=tp(101.8, "JIS", "less than 102; a control record measured 101.8", 1),
        rim_starts_dia=tp(298, "JIS", "thicker rim outside"),
        outermost_groove_dia=pub(292.1, "RIAA"),
    ),
    look=dict(type="other", style="record"),
    profile=dict(
        kind="turned ring, label on both sides",
        solids=[
            dict(rz=vinyl, colour="#0c0c0d"),
            dict(rz=[[3.63, 1.88], [50.9, 1.88], [50.9, 1.95], [3.63, 1.95], [3.63, 1.88]], colour="#2b2b2d"),
            dict(rz=[[3.63, -0.05], [50.9, -0.05], [50.9, 0.02], [3.63, 0.02], [3.63, -0.05]], colour="#2b2b2d"),
        ],
        base="lower label",
        c="pub",
        src="RIAA",
        tol=0.3,
    ),
    material="vinyl, paper label",
    colour="#0c0c0d black",
    finish="glossy with fine grooves; dark grey label with fine turned shine",
    printed="label: name of the DJ software at the left (blank zone), small grey words at the right",
    refs=[
        ("PACK", "two records", [170, 34, 704, 512]),
        ("B06", "record in a clear inner sleeve", [1310, 185, 1700, 680]),
        ("RIAA", "size of a 12-inch record"),
        ("G2", "box contents: two control records"),
    ],
    build=["Turn the disc, cut fine grooves between 115 and 292 mm across, lay a dark label of 101.8 mm on both sides."],
    standard="record_12_inch",
)
P.part(
    "record_sleeve",
    "Card sleeve of a control record",
    "other",
    dict(
        w=photo(317, "B06", "lower edge on the table, solved camera", 6),
        d=est(317, "taken as square; its height is seen at a slant and comes out 5 % less", 12),
        h=est(3, "two card walls round a 1.9 mm record", 1),
    ),
    look=dict(type="other"),
    material="printed card",
    colour="#101012 black",
    finish="glossy print",
    printed="black with large white words OFFICIAL CONTROL VINYL on the used unit; the review unit had a printed sleeve with artwork of other people (leave blank)",
    refs=[
        ("EBOX", "OFFICIAL CONTROL VINYL sleeve", [838, 385, 1372, 928]),
        ("B06", "printed sleeve of the review unit", [652, 165, 1395, 705]),
    ],
    build=["Flat black sleeve, open at one side; leave names and artwork blank."],
)
P.part(
    "cd_wallet",
    "Card wallet of the control CDs",
    "other",
    dict(
        w=photo(126, "B06", "solved camera", 3),
        d=photo(127, "B06", "solved camera", 3),
        h=est(3, "card wallet with two discs", 1),
    ),
    look=dict(type="other"),
    material="printed card",
    colour="#0e0e10 black",
    finish="satin print",
    printed="large white words OFFICIAL / CONTROL / CD at the upper left; names of the DJ software and of the maker along the lower edge (blank zones)",
    refs=[
        ("B06", "wallet beside the cables", [905, 840, 1192, 1095]),
        ("EBOX", "wallet of the used unit", [152, 1014, 450, 1216]),
    ],
    build=["Folded card, two pockets."],
)
P.part(
    "control_cd",
    "Control CD",
    "other",
    dict(
        dia=est(120, "size of every compact disc; the wallet of 126 mm takes it", 0.5),
        h=est(1.2, "thickness of every compact disc", 0.2),
    ),
    dims=dict(
        hole_dia=est(15, "centre hole of every compact disc", 0.2),
        ring_outer_dia=photo(36.5, "PACK", "white printed ring, scaled by the disc", 1),
        ring_line=photo(2.15, "PACK", "width of the ring", 0.4),
    ),
    look=dict(type="other", style="disc"),
    profile=dict(
        kind="turned ring",
        solids=[
            dict(rz=[[7.5, 0], [60, 0], [60, 1.2], [7.5, 1.2], [7.5, 0]], colour="#b9bcc0", metal=True),
            dict(rz=[[8, 1.18], [59.2, 1.18], [59.2, 1.23], [8, 1.23], [8, 1.18]], colour="#211f20"),
            dict(rz=[[16.1, 1.2], [18.25, 1.2], [18.25, 1.25], [16.1, 1.25], [16.1, 1.2]], colour="#f4f4f4"),
        ],
        base="played side",
        c="est",
        src="PACK",
        tol=0.5,
    ),
    material="polycarbonate, printed",
    colour="#211f20 black print",
    finish="satin black print on the upper side, mirror on the played side",
    printed="white ring round the hole; at the left the name of the DJ software (blank zone) over OFFICIAL / CONTROL / CD; at the right the maker's name (blank zone); below the hole TRACK ONE: PLAY (15:00) and TRACK TWO: LIBRARY SCROLL, ONE and TWO in red; small legal words along the rim",
    refs=[
        ("PACK", "two discs", [632, 296, 860, 496]),
        ("G2", "box contents: two control CDs"),
        ("B01", "discs on the carton", [1210, 385, 1355, 530]),
    ],
    build=["Clear disc with a mirror below and a black print above."],
)
P.part(
    "user_guide",
    "User guide",
    "other",
    dict(
        w=drw(139.7, "G1", "page width of the maker's file: 5.5 inch", 0.5),
        d=drw(215.9, "G1", "page height of the maker's file: 8.5 inch", 0.5),
        h=est(1.0, "16 pages, two staples", 0.4),
    ),
    dims=dict(pages=pub(16, "G1", "counted in the maker's file")),
    look=dict(type="other"),
    material="paper",
    colour="#f7f7f7 white",
    finish="uncoated, black print",
    printed="cover: maker's name (blank zone), DS1 and the list of languages",
    refs=[("G1", "cover"), ("B06", "under the safety booklet", [470, 755, 760, 1200]), ("EBOX", "cover", [828, 950, 1118, 1268])],
    build=["Stapled booklet, 16 pages."],
)
P.part(
    "safety_booklet",
    "Safety and warranty booklet",
    "other",
    dict(
        w=photo(138.5, "B06", "solved camera", 4),
        d=photo(212.4, "B06", "solved camera; the same format as the user guide", 6),
        h=est(1.0, "thin stapled booklet", 0.5),
    ),
    look=dict(type="other"),
    material="paper",
    colour="#f7f7f7 white",
    finish="uncoated, black print",
    printed="cover: maker's name (blank zone), Important Safety Instructions and Warranty Information, list of languages",
    refs=[("B06", "on the user guide", [585, 778, 905, 1185]), ("G2", "box contents: Safety & Warranty Manual")],
    build=["Stapled booklet of the same format as the user guide."],
)
P.part(
    "download_card",
    "Software download card",
    "other",
    dict(w=photo(118, "B06", "solved camera", 5), d=photo(110, "B06", "solved camera", 6), h=est(0.2, "one sheet of card", 0.1)),
    look=dict(type="other"),
    material="paper card",
    colour="#fafafa white",
    finish="matt, grey print",
    printed="maker's name (blank zone), Software Download Instructions, three numbered steps, a framed note",
    refs=[("B06", "on the safety booklet", [585, 930, 902, 1195]), ("G2", "box contents: Software Download Card")],
    build=["One white card."],
)


def coil(long, wide, turns, dia, eight=False, steps=48):
    """a bundle of cable: a flat loop, or a loop pinched in the middle like an 8; every turn lies a little beside and above the last"""
    out = []
    for i in range(int(turns * steps) + 1):
        t = 2 * math.pi * i / steps
        k = i / steps
        grow = 1 - 0.05 * math.sin(2.4 * k)
        x = (long / 2 - dia) * math.sin(t) * grow
        y = (wide / 2 - dia) * (math.sin(2 * t) if eight else math.cos(t)) * (1 - 0.06 * k)
        out.append(
            [
                round(x, 2),
                round(y, 2),
                round(dia / 2 + 0.62 * dia * k + 0.3 * dia * (math.cos(t) if eight else 0) + (0.3 * dia if eight else 0), 2),
            ]
        )
    return out


def usb_cable():
    body, metal, gold = "#121213", "#c4c6c8", "#d9b25c"
    loop = coil(214, 100, 2.6, 4.3)
    a, b = loop[0], loop[-1]
    S = [dict(path=loop, dia=4.3, colour=body)]
    S.append(dict(path=[a, [a[0] + 18, a[1] - 1, 3.0], [a[0] + 40, a[1] - 3, 3.75]], dia=4.3, colour=body))
    x, y = a[0] + 40, a[1] - 3
    S += [
        dict(box=[10.7, 7.6, 6.4], at=[x + 5.35, y, 0.55], r=2.5, bevel=0.6, colour=body),
        dict(box=[28.0, 14.5, 7.5], at=[x + 24.7, y, 0], r=2.0, bevel=0.9, colour=body),
        dict(box=[14.7, 12.0, 4.5], at=[x + 46.0, y, 1.5], r=0.6, bevel=0.15, colour=metal, metal=True),
        dict(box=[9.3, 11.3, 2.0], at=[x + 48.75, y, 3.75], cut=True, colour="#0d0d0e"),
    ]
    S += [dict(box=[7.4, 1.0, 0.1], at=[x + 48.5, y + q, 3.72], colour=gold, metal=True) for q in (-3.5, -1.0, 1.0, 3.5)]
    S.append(dict(path=[b, [b[0] + 12, b[1] + 1, b[2] - 2], [b[0] + 30, b[1] + 3, 5.2]], dia=4.3, colour=body))
    x, y = b[0] + 30, b[1] + 3
    S += [
        dict(box=[10.4, 5.1, 5.1], at=[x + 5.2, y, 2.65], r=1.5, bevel=0.5, colour=body),
        dict(box=[23.8, 9.4, 10.4], at=[x + 22.3, y, 0], r=1.5, bevel=0.8, colour=body),
        dict(
            pts=[[-4.0, 0], [4.0, 0], [4.0, 5.8], [2.54, 7.26], [-2.54, 7.26], [-4.0, 5.8]],
            d=15.0,
            at=[x + 41.7, y, 1.57],
            turn=90,
            colour=metal,
            metal=True,
        ),
        dict(box=[8.65, 5.83, 3.29], at=[x + 45.0, y, 3.16], cut=True, colour="#0d0d0e"),
        dict(cyl=[18.3, 43.0], at=[62.0, -38.0, 9.15], axis=[-1, 0.12, 0], bevel=1.5, colour=body),
        dict(box=[28.8, 17.0, 0.2], at=[-20.0, 52.0, 6.2], turn=8, colour="#f2f2f2"),
    ]
    return S


P.part(
    "usb_cable",
    "USB cable, type A to type B, bundled",
    "cable",
    dict(
        w=photo(214, "B06", "length of the bundle without its plugs", 12),
        d=photo(100, "B06", "width of the bundle", 8),
        h=est(18.3, "the ferrite is its thickest place", 2),
    ),
    dims=dict(
        cable_dia=photo(4.3, "B06", "solved camera; the standard names 4.06 to 5.21", 0.5),
        a_shell_w=pub(12.0, "USB_PLUG_A", None, 0.1),
        a_shell_h=pub(4.5, "USB_PLUG_A", None, 0.1),
        a_shell_visible=photo(14.7, "B06", "visible length", 1.5),
        a_shell_visible_min=pub(11.75, "USB_PLUG_A"),
        a_mould_l=photo(28, "B06", "black grip", 2),
        a_mould_w=photo(14.5, "B06", "black grip", 1),
        a_mould_h=pub(7.5, "USB_CABLE", "typical"),
        a_relief_l=photo(10.7, "B06", "strain relief", 1),
        a_relief_w=photo(7.6, "B06", "strain relief", 1),
        b_shell_w=pub(8.0, "USB_PLUG_B", None, 0.1),
        b_shell_h=pub(7.26, "USB_PLUG_B", None, 0.1),
        b_shell_corner=pub(1.46, "USB_PLUG_B", "both upper corners cut at 45 degrees", 0.1),
        b_shell_visible=photo(15, "B06", "visible length", 1.5),
        b_mould_l=photo(23.8, "B06", "black grip", 2),
        b_mould_w=photo(9.4, "B06", "black grip, seen from its narrow side", 1),
        b_mould_max_w=pub(11.5, "USB_PLUG_B"),
        b_relief_l=photo(10.4, "B06", "strain relief", 1),
        b_relief_w=photo(5.1, "B06", "strain relief", 1),
        ferrite_l=photo(43, "B06", "moulded lump near one end", 3),
        ferrite_dia=photo(18.3, "B06", "moulded lump near one end", 1.5),
        tag_w=photo(28.8, "B06", "white paper flag round the cable", 2),
        tag_h=photo(17, "B06", "white paper flag round the cable", 2),
    ),
    look=dict(type="cable", style="usb a to b"),
    profile=dict(
        kind="round cable laid in a flat loop, plugs at both ends", solids=usb_cable(), base="table", c="photo", src="B06", tol=5
    ),
    material="PVC cable, moulded grips, nickel plated steel plugs",
    colour="#121213 black",
    finish="satin; bright plugs",
    printed="small USB sign on both grips; the paper flag has a printed USB certification sign (leave blank)",
    detail=[
        "One ferrite, black, near the type B plug.",
        "Held together by two black wire ties.",
        "How the loop lies is free; only the thickness and the plugs are measured.",
    ],
    refs=[
        ("B06", "cable with ferrite, flag and both plugs", [1185, 700, 1410, 1085]),
        ("EBOX", "the same cable, other bundle", [1088, 940, 1435, 1055]),
        ("USB_CABLE", "typical cable"),
        ("USB_PLUG_A", "type A plug"),
        ("USB_PLUG_B", "type B plug"),
    ],
    build=[
        "Lay the cable as a flat loop of 2 to 3 turns, set the ferrite and both plugs on it.",
        "Cut both upper corners of the type B shell at 45 degrees.",
    ],
    unknown=["length of the cable: neither the guide nor a shop states it"],
)


def rca_cable():
    body, nickel = "#131314", "#c3c1bb"
    A = coil(119, 35, 4.25, 2.8, eight=True)
    S = [
        dict(path=[[x, y - 1.35, z] for x, y, z in A], dia=2.8, colour=body),
        dict(path=[[x, y + 1.35, z] for x, y, z in A], dia=2.8, colour=body),
    ]
    grip = (
        [[0, 0], [2.4, 0], [3.75, 0.6]]
        + [q for i in range(5) for q in ([3.75, 1.2 + 2 * i], [3.1, 1.5 + 2 * i], [3.1, 2.1 + 2 * i], [3.8, 2.4 + 2 * i])]
        + [[4.1, 12], [5.2, 16], [5.4, 20], [5.4, 35.4], [5.0, 36], [0, 36]]
    )
    ends = [(A[-1], 1, (("#c4202a", 4.5), ("#eeeeea", -8.0))), (A[0], -1, (("#c4202a", 9.0), ("#eeeeea", -9.0)))]
    for (x, y, z), way, two in ends:
        for colour, off in two:
            x1, y1 = (62.0, y + off) if way > 0 else (-62.0, off)
            S.append(
                dict(
                    path=[[x, y + (1.35 if off > 0 else -1.35), z], [(x + x1) / 2, (y + y1) / 2, 6.0], [x1, y1, 5.4]],
                    dia=2.8,
                    colour=body,
                )
            )
            S.append(dict(rz=grip, at=[x1, y1, 5.4], axis=[way, 0, 0], colour=colour))
            S.append(
                dict(
                    rz=[[4.15, 36], [4.45, 36], [4.45, 44.0], [4.3, 44.3], [4.15, 44.3], [4.15, 36]],
                    at=[x1, y1, 5.4],
                    axis=[way, 0, 0],
                    colour=nickel,
                    metal=True,
                )
            )
            S.append(
                dict(
                    rz=[[0, 36], [1.6, 36], [1.6, 49.8], [1.1, 50.8], [0, 51]],
                    at=[x1, y1, 5.4],
                    axis=[way, 0, 0],
                    colour=nickel,
                    metal=True,
                )
            )
    S.append(dict(rz=[[8.2, 0], [9.0, 0], [9.0, 3.2], [8.2, 3.2], [8.2, 0]], at=[-1.6, 0, 8.6], axis=[1, 0, 0], colour="#0c0c0c"))
    return S


P.part(
    "rca_cable",
    "Stereo phono cable, red and white plugs, bundled",
    "cable",
    dict(
        w=photo(119, "B06", "length of the bundle without its plugs", 6),
        d=photo(35, "B06", "width of the bundle, 31 to 40", 6),
        h=est(17, "about four turns on each other", 5),
    ),
    dims=dict(
        strand_dia=photo(2.8, "B06", "one of the two strands", 0.4),
        pair_w=photo(5.4, "B06", "both strands side by side", 0.6),
        plug_grip_l=photo(36, "B06", "34 to 38 on four plugs", 2),
        plug_grip_dia=photo(10.8, "B06", "wide end, 10 to 11.3", 0.8),
        plug_relief_dia=photo(7.5, "B06", "cable end with five to six rings", 0.7),
        plug_shell_dia=photo(8.6, "B06", "nickel sleeve, 8.2 to 9.1", 0.6),
        plug_pin_dia=photo(3.0, "B06", "pin, 2.6 to 3.2", 0.4),
        plug_pin_visible=photo(6.7, "B06", "pin in front of the sleeve", 0.6),
    ),
    look=dict(type="cable", style="stereo rca red white"),
    profile=dict(
        kind="twin cable bundled like an 8, two plugs at each end", solids=rca_cable(), base="table", c="photo", src="B06", tol=4
    ),
    material="PVC twin cable, moulded plugs, nickel plated sleeve and pin",
    colour="#131314 black, plugs #c4202a red and #eeeeea white",
    finish="satin cable, glossy plugs",
    detail=[
        "Four of these are in the box: two for the inputs, two for the outputs.",
        "Each is held by one black wire tie in the middle.",
        "How the bundle lies is free; only the thickness and the plugs are measured.",
    ],
    refs=[
        ("B06", "four bundles", [1365, 700, 1665, 1175]),
        ("EBOX", "two bundles of the used unit", [1130, 1055, 1450, 1255]),
        ("MHEAD", "such plugs in the sockets", None),
        ("G2", "box contents: four stereo cables"),
    ],
    build=["Twin strand, moulded grips with rings at the cable end, nickel sleeve with the pin in its middle."],
    unknown=["length of the cable: neither the guide nor a shop states it"],
)

for i, (dx, dy) in enumerate(((-6.0, -5.7), (6.0, -5.7), (-6.0, 5.7), (6.0, 5.7))):
    P.place(
        "stick_on_foot",
        f"loose.foot_{i + 1}",
        aside(150 - 8 + dx),
        aside(20 + dy),
        0.15,
        parent="loose.foot_sheet",
        shown=False,
        note="on its sheet, as it came in the box",
    )
P.place("foot_sheet", "loose.foot_sheet", aside(150), aside(20), 0, shown=False)
P.place("carton", "loose.carton", aside(-230), aside(-60), 0, shown=False)
P.place("record_sleeve", "loose.record_sleeve_1", aside(330), aside(-110), 0, shown=False)
P.place(
    "control_record",
    "loose.control_record_1",
    aside(330),
    aside(-110),
    3.2,
    parent="loose.record_sleeve_1",
    shown=False,
    note="lies on its sleeve",
)
P.place("record_sleeve", "loose.record_sleeve_2", aside(330), aside(230), 0, shown=False)
P.place(
    "control_record",
    "loose.control_record_2",
    aside(330),
    aside(230),
    3.2,
    parent="loose.record_sleeve_2",
    shown=False,
    note="lies on its sleeve",
)
P.place("cd_wallet", "loose.cd_wallet", aside(-120), aside(220), 0, shown=False)
P.place(
    "control_cd",
    "loose.control_cd_1",
    aside(-120),
    aside(220),
    3.1,
    parent="loose.cd_wallet",
    shown=False,
    note="lies on the wallet",
)
P.place("control_cd", "loose.control_cd_2", aside(10), aside(220), 0, shown=False)
P.place("user_guide", "loose.user_guide", aside(-330), aside(270), 0, shown=False)
P.place("safety_booklet", "loose.safety_booklet", aside(-330), aside(270), 1.1, rot=6, parent="loose.user_guide", shown=False)
P.place("download_card", "loose.download_card", aside(-320), aside(300), 2.2, rot=12, parent="loose.safety_booklet", shown=False)
P.place("usb_cable", "loose.usb_cable", aside(20), aside(350), 0, shown=False)
for i, (x, y) in enumerate(((-150, 460), (90, 460), (-150, 520), (90, 520))):
    P.place("rca_cable", f"loose.rca_cable_{i + 1}", aside(x), aside(y), 0, shown=False)

# =====================================================================================================================
# 6. PROOF AND WORDS
# =====================================================================================================================
P.check("case depth, six photos, against 7.7 cm", 76.8, 77, "SPEC", 1)
P.check("case depth, six photos, against 3.0 inch", 76.8, 76.2, "SPEC", 1)
P.check("case height, six photos, against 0.9 inch", 22.75, 22.86, "SPEC", 1)
P.check("case height, six photos, against 2.3 cm (rounded to the millimetre)", 22.75, 23, "SPEC", 1.5)
P.check("case depth of a second unit (used, eBay), two photos", 76.75, 77, "SPEC", 1)
P.check("case depth in the guide's top drawing", 76.83, 77, "SPEC", 1)
P.check("phono socket barrel against the maker's model of that class", 8.3, 8.3, "KYCON", 2)
P.check("USB tongue against the standard", 5.69, 5.6, "USB_B", 2)
P.check("width of the user guide on the photo of the contents (its camera comes from the unit alone)", 139.5, 139.7, "G1", 1)
P.check("height of the user guide on the same photo", 213.7, 215.9, "G1", 1.5)
for key, name in (
    ("SW", "Shop photo of a second unit, left end, front and top"),
    ("B12", "Review photo, front left corner"),
    ("B11", "Review photo, front from above"),
    ("B08", "Review photo, front, standing on its end"),
    ("B07", "Review photo, rear, standing on its end"),
    ("B09", "Review photo, rear and top"),
    ("B10", "Review photo, underside and rear"),
    ("SFRONT", "Maker picture, front"),
    ("SREAR", "Maker picture, rear"),
):
    P.camera_file(key, f"work/cam-{CAMS[key]}.json", name=name)
P.gaps = [
    "Inside: no inside picture, teardown or spare parts page was found, so the circuit board, the bodies of the sockets behind the plates, the switch and what the screws hold in are not known. Sockets behind the plates follow the same class of socket.",
    "Case height: published only as 0.9 inch and 2.3 cm. Six photos give 22.75 +-0.15 mm; that is used.",
    "Not visible, so estimated with a reason: thickness of the two plates, length and thread of the screws, sheet of the USB shell, length of the ground stud.",
    "Feet: none are fitted and none are marked on the underside. A used unit was sold with four loose stick-on feet; their height is not visible.",
    "The words on the top sit up to 0.3 mm and 0.4 degrees differently on each unit (three units compared). The guide drawing and the maker's pictures show an earlier layout: POWER 2.5 mm further left, USB 1.9 mm further right, the PHONO row 0.8 mm further to the front. A picture of January 2015 has PHONO above CD. The layout here is that of the units that were sold.",
    "The underside words cannot be drawn by the test builder; they are in parts.json (legal_label, serial_sticker) and in dossier.json (bottom_panel) with their places.",
    "Cables: no length is stated anywhere. Loose things from the box are read on one photo to 5 to 10 %.",
    "A second quick start guide on serato.com answers with a refusal (403), so only its link is kept.",
    "Left end: one sharp photo (shop), plus the left ends in two more photos; right end: two used units and two maker pictures. Both ends are alike.",
]
P.brief = dict(
    summary="A palm-sized black aluminium box, open at both ends like a sleeve: ribs along both short sides, a sunk grey plate at the front (four gold phono outputs, blue power light, orange USB socket) and at the rear (ground post, metal selector in a slot, four gold phono inputs). All words are printed in white and blue on the top.",
    start_from="No sibling. Sockets, screws and the light come from standard-parts.json (rca_jack_pcb_single_kycon_klpx, usb_b_receptacle, led_3mm, screw_countersunk_phillips_iso7046); the ground post, the selector cap and the ribbed sleeve are new.",
    new_shapes=[
        "Extruded sleeve with hollow grooves: four at each end of top and bottom, seven on each end wall.",
        "Round metal selector cap in a slot with round ends.",
        "Ground post out of five pieces: toothed washer, hex nut, thin washer, stud and a knurled thumb nut.",
        "USB socket whose shell front is an arch and a trough with springs between them, bent top edge with three slots, a hook at each upper corner.",
        "Rows of small blue dashes between the words.",
    ],
)
P.play = [
    "USB: gives the unit its power and carries the audio to and from the computer (use the supplied cable).",
    "POWER light: lit when the unit is connected to the computer and has power.",
    "INPUTS LEFT and RIGHT: two stereo pairs for turntables or players, phono or line level.",
    "CD (UP) / PHONO (DOWN): sets both inputs; up for CD players and other line-level sources, down for turntables.",
    "GND: clamp for the earth wires of the turntables.",
    "OUTPUTS LEFT and RIGHT: two stereo pairs to speakers, an amplifier or a mixer.",
]
P.extra = dict(
    bottom_panel=dict(
        note="x as on the top, y from the rear edge; the words read with the rear edge up, so they run from high x to low x",
        controls=[],
        prints=[
            dict(
                kind="printed_text", text=t, x_from=x0, x_to=x1, y0=y0, y1=y1, color="#f1f3f2", on="bottom.legal_label", src="B10"
            )
            for t, x0, x1, y0, y1 in LEGAL
        ]
        + [
            dict(
                kind="printed_icon", icon=t, x_from=x0, x_to=x1, y0=y0, y1=y1, color="#f1f3f2", on="bottom.legal_label", src="B10"
            )
            for t, x0, x1, y0, y1 in MARKS
        ]
        + [
            dict(
                kind="printed_barcode",
                x_from=72.5,
                x_to=51.5,
                y0=36.5,
                y1=40.3,
                color="#1a1a1a",
                on="bottom.serial_sticker",
                src="B10",
            ),
            dict(
                kind="printed_text",
                text="(21)A00000000000000",
                x_from=72.5,
                x_to=51.5,
                y0=40.8,
                y1=42.6,
                color="#1a1a1a",
                on="bottom.serial_sticker",
                src="B10",
                note="made-up number",
            ),
        ],
    ),
    blank_sides="Front, rear, left and right carry no words at all; the names of all sockets are on the top.",
    print_place=dict(
        differs_per_unit_mm=0.3,
        turned_deg=[-0.38, -0.22],
        note="silk screen on the finished sleeve: the whole print sits a little shifted and turned on each unit",
    ),
    box_contents=[
        "DS1",
        "(4) stereo RCA cables",
        "(2) control vinyl records",
        "(2) control CDs",
        "USB cable",
        "software download card",
        "user guide",
        "safety and warranty manual",
    ],
)
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
