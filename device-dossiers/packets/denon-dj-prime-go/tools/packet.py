"""Denon DJ Prime Go packet: the original black unit of 2020, not the Prime Go+ of 2024.
Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import json, os, sys

KIT = os.environ.get("MEASURE_KIT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools/kit")
sys.path.insert(0, KIT)
from kit import *

RAW = os.environ.get("RAW") or os.path.join(os.environ.get("RAW_ROOT", "raw"), "denon-dj-prime-go")
P = Packet("denon-dj-prime-go", raw=RAW, kit=KIT)

# ==== sources ================================================================================================================
QS, UG = "manual/482971_prime_go_quickstart_guide.pdf", "manual/PRIME_GO_-_User_Guide_-_v1.6.pdf"
V4 = "manual/PRIME_4_PRIME_4_PRIME_2_PRIME_GO_SC_LIVE_4_SC_LIVE_2_-_User_Guide_-_v4.0.0.pdf"
P.source("UT", UG, page=7, title="User guide v1.6 p.7: top view drawing with the final printing", tag="drw", tol=0.2)
P.source("U8", UG, page=8, title="User guide v1.6 p.8: mixer and pad controls, what they do")
P.source("U9", UG, page=9, title="User guide v1.6 p.9: deck controls, what they do")
P.source("U10", UG, page=10, title="User guide v1.6 p.10: FX, channel, mic and master controls, what they do")
P.source("U11", UG, page=11, title="User guide v1.6 p.11: front and rear drawing with call-out numbers", tag="drw", tol=0.3)
P.source("U28", UG, page=28, title="User guide v1.6 p.28: specifications")
P.source("QT", QS, page=4, title="Quickstart guide p.4: top view drawing", tag="drw", tol=0.3)
P.source("QF", QS, page=8, title="Quickstart guide p.8: front view drawing", tag="drw", tol=0.2)
P.source("QR", QS, page=9, title="Quickstart guide p.9: rear view drawing", tag="drw", tol=0.2)
P.source("QN", QS, page=42, title="Quickstart guide p.42: specifications")
P.source("V4", V4, page=18, title="User guide v4.0.0 p.18: top view drawing (older printing)", tag="drw", tol=0.3)
P.source("V4R", V4, page=22, title="User guide v4.0.0 p.22: front and rear drawing", tag="drw", tol=0.3)
for key, file, title in (
    (
        "HERO",
        "denondj_PGO-1_022021-16-primego-angle-left-webk.png",
        "Maker render, three-quarter view from the front right, 1200 px",
    ),
    (
        "TOP",
        "denondj_PGO-4_022021-16-prime-go-features-topK.png",
        "Maker render, whole top straight on, final printing, 2.1 px per mm",
    ),
    (
        "TOPOLD",
        "denondj_pgo-5_primego-side-topdown-webk.png",
        "Maker render, whole top straight on with front knobs and rear sockets, older printing",
    ),
    ("UPPER", "denondj_PGO-2_140421-R6K-3a.png", "Maker render, upper half straight on"),
    ("MIX", "denondj_022021-16-R7C2K.png", "Maker render, mixer close-up straight on, 5.9 px per mm"),
    ("FX", "denondj_R7A1K.png", "Maker render, FX section close-up straight on, 12.9 px per mm"),
    ("PADS", "denondj_R7A2K.png", "Maker render, mode keys and pads close-up straight on, 13.8 px per mm"),
    ("MIC", "denondj_R7C1K.png", "Maker render, mic section close-up straight on, 12.7 px per mm"),
    ("REAR", "denondj_prime-go-features-rearK.png", "Maker render, whole rear straight on, 2.1 px per mm"),
    ("REARS", "denondj_primego-side-back-webk.jpg", "Maker render, whole rear straight on, small"),
    ("FRONTS", "denondj_primego-side-front-webk.jpg", "Maker render, whole front straight on, small"),
    ("REAL_RR", "thomann_16739456.jpg", "Shop photo of a real black unit in a flight case, from the rear right corner"),
    ("REAL_FL", "thomann_16739461.jpg", "Shop photo of a real black unit in a flight case, from the front left corner"),
    ("REAL_CASE", "thomann_16739464.jpg", "Shop photo of a real black unit in an open flight case, from the front left"),
    ("REAL_RL", "thomann_16739489.jpg", "Shop photo of a real black unit in a flight case, from the rear left"),
    ("REAL_FR", "thomann_16739491.jpg", "Shop photo of a real black unit in a flight case, from the front right corner"),
    ("REAL_REAR", "thomann_16739515.jpg", "Shop photo of a real black unit, rear wall close up"),
    ("REAL_TOP", "thomann_16058973.jpg", "Shop photo of a real black unit from above"),
    ("USED_FRONT", "reverb_zydtv9girtmgxahua7s8.jpg", "Used black unit in a private sale: left half of the front wall close up"),
    (
        "USED_REAR_A",
        "reverb_oieawuu02rfjqzasouh3.jpg",
        "Used black unit: rear wall close up, vent holes to power button; its cable clamp is lost, so the bare stud shows",
    ),
    ("USED_REAR_B", "reverb_pp6wc8k6h2jwbo61yusz.jpg", "Used black unit: rear wall close up, BOOTH, AUX, MIC 2 and MIC 1"),
    (
        "USED_REAR_C",
        "reverb_xnedhw3v9fzayw2hpkz9.jpg",
        "Used black unit: rear wall close up, both XLR sockets, switch, MASTER, BOOTH and AUX",
    ),
    (
        "USED_METER",
        "reverb_xctdqdkw1lmgdhmpbhtk.jpg",
        "Used black unit switched off: level meter, VIEW and SHIFT keys, crossfader without its cap",
    ),
    ("USED_TOP", "reverb_unnbadnewqsoahzat5bv.jpg", "Used black unit straight from above, switched off (picture upside down)"),
    ("USED_RIGHT", "reverb_o2wsytczhrne0sxculum.jpg", "Used black unit: front right corner, right end with its slots"),
    ("USED_LEFT", "reverb_e4pmjoasmfzcoz3nv96n.jpg", "Used black unit: front left corner, left end with its slots"),
    ("USED_REAR", "reverb_tynq5gdmyielkgvbnfnd.jpg", "Used black unit: rear wall and top"),
    ("USED_LIT", "reverb_gyovxxvp508aup6ogu12.jpg", "Used black unit switched on, front and top"),
    ("USED_LITTOP", "reverb_tyzcpz3onpbvoz8h1kph.jpg", "Used black unit switched on, from above"),
    ("GP_REAR", "thomann_19557195.jpg", "Prime Go+ photo (same case, grey): rear wall straight on"),
    ("GP_FRONT", "thomann_19557200.jpg", "Prime Go+ photo (same case, grey): front wall straight on"),
    ("GP_CORNER", "thomann_19557210.jpg", "Prime Go+ photo (same case, grey): front right corner with the end slots"),
    ("GP_LEFT", "thomann_19557240.jpg", "Prime Go+ photo (same case, grey): left end at an angle"),
    ("GP_SCREEN", "thomann_19557245.jpg", "Prime Go+ photo (same pieces, grey unit): screen, browse knob and corner keys"),
    ("GP_BOTTOM", "thomann_19557250.jpg", "Prime Go+ photo (same case, grey): whole underside straight on"),
    ("GP_TOP", "thomann_19557255.jpg", "Prime Go+ photo (same case, grey): whole top straight on"),
    ("GP_END", "thomann_19769530.jpg", "Prime Go+ photo (same case, grey) under a clear cover: left end straight on"),
    (
        "Z_FRONT",
        "zzounds_PrimeGo-Front-HiRes_892922-d3087e203a62ca1ad991ccef1b9d7c94.jpg",
        "Prime Go+ picture (same case, grey): whole front straight on, 21 px per mm",
    ),
    (
        "Z_REAR",
        "zzounds_PrimeGo-Rear-HiRes_892923-e3678d12f852948597124a6454c414e1.jpg",
        "Prime Go+ picture (same case, grey): whole rear straight on, 21 px per mm; it has no Ethernet socket",
    ),
    (
        "Z_TOP",
        "zzounds_PrimeGo-Top-Down-HiRes_892923-336d752bc30e4dc90368a76e9733372b.jpg",
        "Prime Go+ picture (same case, grey): whole top from above, 17 px per mm",
    ),
    (
        "Z_LEFT",
        "zzounds_PrimeGo-Left-HiRes_892923-45497e2ac5b3b632da5d7689fc9073a7.jpg",
        "Prime Go+ picture (same case, grey): left end straight on",
    ),
    (
        "Z_RIGHT",
        "zzounds_PrimeGo-Right-HiRes_892923-48744a4bb43992f908b80cbfb5d04eb5.jpg",
        "Prime Go+ picture (same case, grey): right end straight on",
    ),
    (
        "Z_BROWSE",
        "zzounds_PrimeGo-Detail-01-HiRes_892922-252d17d0cdb61b159b723e3a389afc5f.jpg",
        "Prime Go+ picture (same pieces, grey plates): browse section, 13 px per mm",
    ),
    (
        "Z_JOG",
        "zzounds_PrimeGo-Detail-02-HiRes_892922-ad5bf482a96c42bbb40a82f95d284241.jpg",
        "Prime Go+ picture (same pieces, grey plates): right deck with jog, pads, CUE and PLAY",
    ),
    (
        "Z_FX",
        "zzounds_PrimeGo-Detail-03-HiRes_892922-55a512a48d115b687fecf30857f90666.jpg",
        "Prime Go+ picture (same pieces, grey plates): FX section and channel row",
    ),
    (
        "INSIDE_A",
        "enginedj_0a4b78e44acbdaf1b7300f2c8fede82eba3a1c86.jpg",
        "Opened black Prime Go of an owner: green circuit board, battery plug, battery pack",
    ),
    (
        "INSIDE_B",
        "enginedj_4081b41949fcf536c5a052de2414a28787841651.jpg",
        "Battery pack of an owner's black Prime Go with its label",
    ),
    ("VDJ", "virtualdj_Layout.png", "VirtualDJ manual: top, front strip and rear strip with call-out letters"),
    ("VDJ_REAR", "virtualdj_front.png", "VirtualDJ manual: rear strip with call-out numbers"),
    ("VDJ_FRONT", "virtualdj_front2.png", "VirtualDJ manual: front left part with call-out numbers"),
    ("VDJ_MIX", "virtualdj_nixer.png", "VirtualDJ manual: mixer and browse section with call-out numbers"),
    ("VDJ_DECK", "virtualdj_decks.png", "VirtualDJ manual: deck with call-out numbers"),
    ("VDJ_PADS", "virtualdj_Pads.png", "VirtualDJ manual: mode keys and pads with call-out numbers"),
    ("VDJ_EQ", "virtualdj_eq.png", "VirtualDJ manual: channel row with call-out numbers"),
    ("VDJ_FX", "virtualdj_effects.png", "VirtualDJ manual: FX section with call-out numbers"),
    ("VDJ_MIC", "virtualdj_mics.png", "VirtualDJ manual: mic, booth and master knobs with call-out numbers"),
):
    P.source(key, file, title=title)
IP = "https://instrumentalparts.com/"
for key, page, title in (
    (
        "SP_LCD",
        "7-inch-ctp-tft-assembly-lcd-display-otumoh9522md-t/",
        "Spare part OTUMOH9522MD-T: 7 inch touch screen assembly, listed for the Prime Go",
    ),
    (
        "SP_FADER",
        "knob-slide-channel-denon-pt1110671101/",
        "Spare part PT1110671101: channel slide knob, listed for the Prime Go",
    ),
    ("SP_PLATE", "wheel-plate-prime-go-np311dam76/", "Spare part NP311DAM76: wheel plate, listed for the Prime Go"),
    ("SP_RIM", "wheel-denon-dj-pt11107104/", "Spare part PT11107104: jog wheel rim, listed for the Prime Go+"),
    (
        "SP_FXKNOB",
        "denon-knob-rotary-black-fx-select-fx-time-parameter-pt11106675/",
        "Spare part PT11106675: rotary knob FX SELECT and FX TIME/PARAMETER, listed for the Prime Go",
    ),
    (
        "SP_KNOB",
        "knob-denon-pt1110675401/",
        "Spare part PT1110675401: knob, listed for the Prime Go+ (the page does not say which one)",
    ),
    ("SP_BROWSE", "jog-wheel-knob-main-denon-pt11106782/", "Spare part PT11106782: main (browse) knob, listed for the Prime Go"),
    ("SP_SYNC", "button-sync-denon-dj-pt1110619546/", "Spare part PT1110619546: SYNC button, listed for the Prime Go"),
    ("SP_BEND", "button-denon-pt1110628717/", "Spare part PT1110628717: minus / plus button, listed for the Prime Go"),
    ("SP_VIEW", "button-view-denon-dj-pt1110625667/", "Spare part PT1110625667: VIEW button"),
    ("SP_BOTTOM", "plate-bottom-denon-prime-go-mt113039503/", "Spare part MT113039503: bottom plate of the Prime Go"),
    (
        "SP_TOPCAB",
        "panel-top-cabinet-paint-print-pt1130213501/",
        'Spare part PT1130213501: "panel, top cabinet, paint and print" of the Prime Go+',
    ),
    (
        "SP_REARPCB",
        "pcb-rear-panel-assembly-prime-go-twpc18c01101/",
        "Spare part TWPC18C01101: rear panel circuit board of the Prime Go",
    ),
    (
        "SP_TACT",
        "tact-switch-for-button-swevq11l05r/",
        "Spare part SWEVQ11L05R: the tact switch under the keys (Panasonic EVQ11, 6 mm)",
    ),
    ("SP_POT", "potentiometer-rotary-10k1b-15mm-vrr10301563/", "Spare part VRR10301563: rotary potentiometer 10k, 15 mm shaft"),
    (
        "SP_POTVOL",
        "potentiometer-rotary-volume-10k2b-shaft-denon-dj-vrr10302601/",
        "Spare part VRR10302601: rotary volume potentiometer 10k",
    ),
    ("SP_ENC", "rotary-encoder-beat/", "Spare part SWDC11B2021434: rotary encoder of the auto loop knob"),
    (
        "SP_XF",
        "slide-pot-gain-crossfader/",
        "Spare part AL0-09-0057: slide potentiometer (gain / crossfader), listed for the Prime Go",
    ),
    (
        "SP_BATT",
        "li-cell-14-8v-3350mah-4s-18650-prime-go-btsb-dups-168/",
        "Spare part BTSB-DUPS-168: battery pack 14.8 V 3350 mAh, 4 cells 18650, Prime Go",
    ),
    (
        "SP_PSU",
        "switching-power-assembly-19v-3-42a-uc-eu-uk-denon-spsafsp065rbbn3/",
        "Spare part SPSAFSP065RBBN3: power adapter 19 V 3.42 A",
    ),
):
    P.source(key, url=IP + page, title=title, kind="page")
P.source(
    "REVIEW",
    url="https://promobile.org.uk/issues/reviews/120/REVIEWED-DENON-DJ-Prime-GO",
    title="Pro Mobile review of the Prime Go: what the keys, pads and faders are made of and how they feel",
    kind="page",
)
P.source(
    "FORUM",
    url="https://community.enginedj.com/t/sticky-play-pause-and-cue-buttons/63652",
    title="Engine DJ forum: sticky CUE and PLAY keys, how they come out",
    kind="page",
)
T, F, R = P.drawing("work/top.json", "UT"), P.drawing("work/front.json", "QF"), P.drawing("work/rear.json", "QR")

# ---- where a thing is on a page or picture, so that a reference can point at it -----------------------------------------------
KT, KF, KR = 0.9193396859, 1.2190781278, 1.2203812578


def on_ut(x0, y0, x1, y1):
    return [76.08 + x0 / KT, 121.2 + y0 / KT, 76.08 + x1 / KT, 121.2 + y1 / KT]


def on_qf(x0, z0, x1, z1):
    return [29.4 + x0 / KF, 124.98 - (z1 - 2.8) / KF, 29.4 + x1 / KF, 124.98 - (z0 - 2.8) / KF]


def on_qr(x0, z0, x1, z1):
    return [366.18 - x1 / KR, 124.32 - (z1 - 2.8) / KR, 366.18 - x0 / KR, 124.32 - (z0 - 2.8) / KR]


FLAT = {
    k: json.load(open(f"{RAW}/work/{f}.png.json"))
    for k, f in dict(
        TOP="flat4", TOPOLD="flat5", MIX="flat7", FX="flatfx", MIC="flatmic", PADS="flatpad", REAR="flatrear"
    ).items()
}


def on_pic(src, x0, y0, x1, y1):
    """a box in mm on a straight-on picture, as pixels of that picture (rear: x as on the top, z from the desk)"""
    q = FLAT[src]
    k, pad, m = q["px_per_mm"], q["pad_mm"], q["to_flat"]
    if src == "REAR":
        x0, x1, y0, y1 = 411 - x1, 411 - x0, 55.8 - y1, 55.8 - y0
    det = m[0][0] * m[1][1] - m[0][1] * m[1][0]
    out = []
    for x, y in ((x0, y0), (x1, y1)):
        u, v = (x + pad) * k - m[0][2], (y + pad) * k - m[1][2]
        out += [(m[1][1] * u - m[0][1] * v) / det, (m[0][0] * v - m[1][0] * u) / det]
    wide, high = (1280, {"TOP": 815, "REAR": 323}.get(src, 900)) if src != "TOPOLD" else (1200, 750)
    return [max(0, out[0]), max(0, out[1]), min(wide, out[2]), min(high, out[3])]


def ut(what, *b):
    return ("UT", what, on_ut(*b))


def qf(what, *b):
    return ("QF", what, on_qf(*b))


def qr(what, *b):
    return ("QR", what, on_qr(*b))


def pic(src, what, *b):
    return (src, what, on_pic(src, *b))


# ==== body ===================================================================================================================
u = lambda v, how, tol=0.2: drw(v, "UT", how, tol)
f_ = lambda v, how, tol=0.2: drw(v, "QF", how, tol)
r_ = lambda v, how, tol=0.2: drw(v, "QR", how, tol)
W, D = pub(411, "U28"), u(274.53, "body outline, lower edge")
H, HF = R["F3702"].z1, float(F["F3163"].z1)  # top face above the desk; the front drawing has it 0.27 lower
FOOT = drw(2.8, "QF+QR", "feet 2.85 high on the front drawing, 3.0 on the rear one", 0.2)
DX = drw(281.28, "UT+QT", "right deck minus left deck, mean of 31 shapes on both drawings", 0.2)
CX = drw(
    258.54,
    "QT",
    "channel 2 strip; the user guide drawing has it 3.5 mm too far right, the maker pictures agree with the quickstart one",
    0.2,
)
WHITE, GREY = "#ececee", "#a9acae"
P.identity = dict(
    brand="Denon DJ",
    model="PRIME GO",
    maker="inMusic Brands",
    category="all-in-one DJ system",
    decks=2,
    mixer_channels=2,
    year_released=pub(2020, "UT", "user guide v1.6 is dated February 2020, the quickstart guide October 2019"),
    status="discontinued; followed by the grey PRIME GO+ in 2024",
    naming='Show as "in the style of a 2-channel battery DJ system"; never as the maker\'s product.',
    colours=["black"],
    sibling="The PRIME GO+ has the same case, positions and most keys, but grey paint, no Ethernet socket and other lit colours.",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=u(1.5, "corner of the lower edge line", 0.3),
    published=dict(
        width_mm=pub(411, "U28"),
        depth_mm=pub(274, "U28"),
        height_mm=pub(53, "U28", "the case without feet, knobs and caps: the drawings give 53.01"),
        weight_kg=pub(3.68, "U28"),
        features_picture="the maker's features picture prints 16.1 x 10.69 x 2.07 in = 408.9 x 271.5 x 52.6 mm, which is the top edge of the case, not its lower edge",
    ),
    measured=dict(
        body_bottom_above_desk_mm=FOOT,
        case_height_mm=r_(53.01, "F3138 to F3702"),
        overall_height_mm=r_(74.9, "tip of the pointers of the rear knob row"),
        top_edge_width_mm=u(409.24, "upper edge line"),
        top_edge_depth_mm=u(272.9, "upper edge line"),
        wall_draft_mm=drw(0.88, "QF+QR", "F3145, F3151: every wall leans in by this much from bottom to top", 0.1),
        end_lines=dict(top_edge_inset=u(0.88, "upper edge line"), flat_top_begins=u(2.37, "where the rounding ends")),
    ),
    feet=dict(
        count=4, size_mm=[26.04, 26.5], corner_r_mm=2.56, centres_mm=[[31.1, 30.0], [379.9, 30.0], [31.1, 243.5], [379.9, 243.5]]
    ),
    engine=dict(
        body_color="#141416",
        face_color="#141416",
        top_color="#141416",
        legend_color=WHITE,
        legend_dim_color=GREY,
        top_roughness=0.5,
        top_metalness=0.1,
    ),
    modules=[
        dict(
            id="upper_left",
            rect=[2.76, 2.54, 115.45, 115.39],
            finish="gloss, mirrors the knobs a little blurred",
            color="#17191b",
        ),
        dict(id="screen", rect=[117.66, 4.19, 293.34, 114.95], finish="gloss glass", color="#0a0a0b"),
        dict(
            id="upper_right",
            rect=[295.55, 2.54, 408.24, 115.39],
            finish="gloss, mirrors the knobs a little blurred",
            color="#17191b",
        ),
        dict(
            id="deck_left",
            rect=[2.76, 117.33, 126.98, 271.85],
            finish="dark brushed with a soft gloss, hairlines run left to right",
            color="#1c1e20",
        ),
        dict(id="mixer", rect=[128.96, 117.33, 282.04, 271.85], finish="matt, very fine grain", color="#1b1d1f"),
        dict(
            id="deck_right",
            rect=[283.97, 117.33, 408.24, 271.85],
            finish="dark brushed with a soft gloss, hairlines run left to right",
            color="#1c1e20",
        ),
    ],
)
P.materials = [
    dict(
        part="case walls and top frame",
        material="moulded plastic (est ABS)",
        finish="rough matt texture, painted black",
        color="#141416",
        src="HERO",
    ),
    dict(
        part="upper plates",
        material="thin plate (est aluminium)",
        finish="gloss black, mirrors the knobs a little blurred; the maker renders show it matt",
        color="#17191b",
        src="REAL_FR+REAL_RR",
    ),
    dict(
        part="deck plates",
        material="thin plate (est aluminium)",
        finish="black brushed look with a soft gloss, hairlines run left to right",
        color="#1c1e20",
        src="PADS+REAL_FR",
    ),
    dict(
        part="mixer plate",
        material="thin plate (est aluminium)",
        finish="matt black with a very fine grain",
        color="#1b1d1f",
        src="MIX+REAL_REAR",
    ),
    dict(part="screen glass", material="glass", finish="gloss, black print round the picture", color="#0a0a0b", src="REAL_FR"),
    dict(part="jog plate", material="metal-look plate", finish="spun, dark, bright fan highlights", color="#3a3c3f", src="TOP"),
    dict(
        part="rear and bottom sheet",
        material="steel (est)",
        finish="fine matt black powder coat",
        color="#121213",
        src="REAL_REAR",
    ),
]
P.specs = dict(
    power="19 V DC, 3.42 A, centre positive; 30 W",
    battery="lithium-ion, up to 4 h, 2 h to charge; spare pack 14.8 V 3350 mAh, 4 cells 18650",
    screen="7 in, 1280 x 800 (est from the usual panel of this size), multi-touch",
    weight_kg=3.68,
    jog="capacitive touch platter, no display",
    pads="4 for each deck, rubber feel, RGB light",
    faders="45 mm travel; the pitch fader clicks at the centre",
)
P.io = [
    dict(panel="rear", what="MASTER out, XLR male, balanced", count=2),
    dict(panel="rear", what="MASTER out, RCA pair", count=1),
    dict(panel="rear", what="BOOTH out, 6.35 mm jack, left and right", count=2),
    dict(panel="rear", what="AUX in, RCA pair", count=1),
    dict(panel="rear", what="MIC 1 and MIC 2 in, XLR and 6.35 mm combo", count=2),
    dict(panel="rear", what="STEREO / MONO slide switch", count=1),
    dict(panel="rear", what="USB B to the computer", count=1),
    dict(panel="rear", what="USB A for a drive (USB MEDIA)", count=1),
    dict(panel="rear", what="LINK, Ethernet", count=1),
    dict(panel="rear", what="power input 19 V DC", count=1),
    dict(panel="rear", what="power button", count=1),
    dict(panel="rear", what="lock slot", count=1),
    dict(panel="front", what="headphones 6.35 mm and 3.5 mm", count=2),
    dict(panel="front", what="SD card slot", count=1),
]
P.check("body depth, user guide top drawing", D, 274, "U28", 0.5)
P.check("body depth, quickstart top drawing", 274.57, 274, "U28", 0.5)
P.check("body depth, user guide v4 top drawing", 275.05, 274, "U28", 0.5)
P.check("case height without feet, rear drawing", 53.01, 53, "U28", 1)
P.check("case height without feet, front drawing", 52.74, 53, "U28", 1)
P.check("width of the top edge against the maker's features picture (16.1 in)", 409.24, 408.94, "TOP", 0.5)
P.check("depth of the top edge against the maker's features picture (10.69 in)", 272.9, 271.53, "TOP", 0.75)
P.check(
    "width to depth of the top edge on the maker's straight-on picture (silhouette 1.5003, drawing 1.4996)",
    1.5003,
    1.4996,
    "TOPOLD",
    0.5,
)

# ==== case pieces ============================================================================================================
CASE = [
    [1.46, 2.8],
    [0.43, 3.23],
    [0, 4.26],
    [0.88, 54.28],
    [1.31, 55.38],
    [2.34, 55.81],
    [408.66, 55.81],
    [409.69, 55.38],
    [410.12, 54.28],
    [411, 4.26],
    [410.57, 3.23],
    [409.54, 2.8],
]
COVER_T, PLATE_T = est(2.0, "usual wall of a moulded top; it is not visible anywhere", 0.7), est(
    1.0, "usual thickness of an inlaid printed plate; only its edge line is visible", 0.5
)
FLAT_IN = u(2.37, "from the lower case edge to where the edge rounding ends and the flat top begins", 0.2)
P.part(
    "case_shell",
    "Case: moulded body with four walls",
    "chassis",
    dict(w=W, d=D, h=H - FOOT),
    dims=dict(
        wall_draft=drw(0.88, "QF+QR", "F3145, F3151: each wall leans in from bottom to top", 0.1),
        top_edge_w=u(409.24, "upper edge line"),
        top_edge_d=u(272.9, "upper edge line"),
        top_edge_round=u(1.49, "edge line to flat top", 0.2),
        bottom_edge_round=f_(1.46, "F3138 to F3136"),
        corner_r=u(1.5, "plan corner", 0.3),
        pocket_w=W - FLAT_IN * 2,
        pocket_d=D - FLAT_IN * 2,
        pocket_depth=COVER_T,
        rear_recess_x0=r_(16.8, "F3692"),
        rear_recess_x1=r_(394.2, "F3693"),
        rear_recess_top_z=r_(51.3, "upper edge of the sunk rear panel", 0.3),
        rear_recess_depth=photo(
            1.45,
            "GP_BOTTOM+REAL_REAR",
            "the rear edge steps in by 2.6 to 2.8 px at 1.85 px per mm on the underside picture; the dark side wall of the recess on the real black unit agrees (1.6)",
            0.2,
        ),
        rear_strip_inset=u(
            0.77,
            "the rear edge line steps in between x 16.9 and 394.1: that is the lower edge of the strip above the recess, which leans in with the wall",
            0.15,
        ),
        rear_recess_corner_r=photo(1.5, "REAR", "upper corners of the recess", 0.5),
        rear_recess_end_gap=photo(
            0.6, "REAL_REAR+GP_BOTTOM", "dark gap between the sheet and the painted block at each end", 0.3
        ),
        end_groove_w=photo(0.5, "GP_END", "thin line on the straight-on end picture", 0.15),
        bottom_opening_w=photo(408.0, "GP_BOTTOM+QF", "the painted rim round the bottom plate is 1.4 to 1.55 mm wide", 0.4),
        bottom_opening_d=photo(271.5, "GP_BOTTOM", "the painted rim round the bottom plate is 1.4 to 1.55 mm wide", 0.6),
        end_groove_depth=est(0.5, "reads as a thin dark line on every picture", 0.3),
        end_groove_z_rear=photo(
            40.9,
            "Z_LEFT+Z_RIGHT+REAL_FL+REAL_RR+REAL_RL+REAL_FR",
            "straight-on pictures of both ends of the Prime Go+ (4 px per mm) and four flattened 3,000 px photos of real black units: 40.8, 40.8, 41.0, 41.15, 40.7",
            0.3,
        ),
        end_groove_z_front=photo(
            17.4,
            "Z_LEFT+Z_RIGHT+REAL_FL+REAL_RR+REAL_RL+REAL_FR",
            "straight-on pictures of both ends of the Prime Go+ (4 px per mm) and four flattened 3,000 px photos of real black units",
            0.3,
        ),
        wall_thickness=est(2.5, "usual for a moulded case of this size", 0.7),
    ),
    profile=dict(
        kind="outline_xz",
        what="front elevation of the case from the desk up, x from the left edge, extruded along the depth",
        pts=CASE,
        c="drw",
        src="QF+QR",
        tol=0.2,
    ),
    look=dict(type="chassis"),
    material="moulded plastic (est ABS)",
    colour="#141416",
    finish="rough matt texture, painted black",
    detail=[
        "All four walls lean in by 0.88 mm from the lower to the upper edge; the upper edge is rounded with about 1.5 mm, the lower one with about 1.5 mm.",
        "The rear wall is cut back between x 16.8 and 394.2 up to z 51.3: the upright black sheet with the sockets sits there 1.45 mm behind the lower rear edge. A painted block stays at each rear corner and a 4.5 mm strip above, which leans in, so the step is about 1.5 mm deep at the bottom and 0.65 mm at the top.",
        "Each end has ten slanted slots (piece end_slot) and one thin groove: from the rear edge level at z 40.9 to y 116.9, then diagonally down to y 130.3, then level at z 17.4 to the front edge.",
        "Seen from below only a rim 1.4 to 1.55 mm wide of the case shows round the bottom plate at both ends and at the front, then a dark gap of about 0.65 mm. At the rear, between the two corner blocks, there is no rim.",
        "The frame round and between the top plates (piece top_cover) is the same moulding: there is no seam at the 2.37 mm line, it is only split here so that the openings can be cut in a flat piece.",
    ],
    refs=[
        qf("front outline with draft and roundings", 0, 0, 411, 58),
        qr("rear outline and the recess for the sheet", 0, 0, 411, 58),
        ut("case edge lines from above", -2, -2, 413, 277),
        ("HERO", "front wall, right end with slots and groove"),
        ("REAL_FL", "the real black case, front wall and left end"),
        ("REAL_RL", "the real black case, rear and right end"),
        ("GP_END", "left end straight on (same case on the Prime Go+)"),
    ],
    build=[
        "Extrude the front outline along the depth, lean the front and rear wall in by the same 0.88 mm.",
        "Cut the pocket for the top cover (pocket_w, pocket_d, pocket_depth), later join both and smooth the seam away.",
        "Cut the rear recess for the sheet, ten slots and the groove at each end, the front holes.",
        "Give the outside a fine rough texture (bump about 0.05 mm).",
    ],
    unknown=["true wall thickness", "depth of the groove", "inside ribs and screw posts"],
)
P.part(
    "top_cover",
    "Top cover: the moulded frame round and between the top plates",
    "plate",
    dict(w=W - FLAT_IN * 2, d=D - FLAT_IN * 2, h=COVER_T),
    dims=dict(
        strip_w_between_deck_and_mixer=u(1.98, "x 126.98 to 128.96"),
        strip_w_between_upper_and_lower_plates=u(1.94, "y 115.39 to 117.33"),
        strip_w_beside_the_screen=u(2.21, "x 115.45 to 117.66"),
        rim_w_outside_the_plates=u(0.39, "flat top begins at 2.37, plates at 2.76", 0.2),
    ),
    look=dict(type="plate"),
    material="moulded plastic (est ABS), one piece with the case walls",
    colour="#141416",
    finish="rough matt texture, painted black",
    maker_part=None,
    detail=[
        "Seen from above only narrow strips of it show: 2.0 mm between deck and mixer plates, 1.9 mm between the upper and the lower plates, 2.2 mm beside the screen and the rounded rim outside.",
        "On the 5.9 px per mm close-up the strips are clearly rougher than the plates and lie level with them.",
        'The spare part list of the Prime Go+ names one "top cabinet, paint and print".',
    ],
    refs=[
        ("MIX", "rough strip between the brushed deck plate and the smooth mixer plate", on_pic("MIX", 122, 117, 134, 140)),
        pic("TOP", "whole top", 0, 0, 411, 274),
        ut("plate edges", 100, 100, 150, 140),
        ("SP_TOPCAB", "spare part of the Prime Go+: top cabinet"),
    ],
    build=[
        "Flat plate; its artwork (printed fills) carries the colours of the five fields.",
        "Cut every slot and opening from assembly.json.",
        "Sink the places of the five plates and the screen by their thickness.",
    ],
    unknown=["true thickness", "how deep the plates are let in"],
)


def plate(id, name, x0, y0, x1, y1, colour, finish, refs, detail, corner=0.4):
    P.part(
        id,
        name,
        "panel",
        dict(
            w=u(x1 - x0 - 0.66, "plate inside its groove"),
            d=u(y1 - y0 - 0.66, "plate inside its groove"),
            h=PLATE_T,
            corner_r=u(corner, "drawn almost sharp", 0.3),
        ),
        dims=dict(
            groove_w=u(0.33, "double line round the plate", 0.1),
            groove_depth=est(0.4, "thin dark line on every picture", 0.3),
            outer_x0=u(x0, "outer groove line"),
            outer_y0=u(y0, "outer groove line"),
            outer_x1=u(x1, "outer groove line"),
            outer_y1=u(y1, "outer groove line"),
        ),
        look=dict(type="plate"),
        material="thin plate, printed (est aluminium)",
        colour=colour,
        finish=finish,
        detail=[
            "Let in level with the moulded frame; a dark groove 0.33 mm wide runs all round it.",
            "A thin bright line runs along its edges where the light catches the cut of the sheet.",
        ]
        + detail,
        refs=refs,
        build=[
            "Rounded sheet with the openings of its controls (assembly.json) cut through.",
            "Leave the 0.33 mm groove round it.",
            "Printing from the top panel prints of dossier.json.",
        ],
        unknown=["thickness and material: no picture shows an edge"],
    )


GLOSS = "On the 3,000 px photos of the real unit every knob stands on its own dark mirror image, a little blurred. The maker renders show this plate matt."
plate(
    "panel_upper_left",
    "Upper left plate: FX and channel 1",
    2.76,
    2.54,
    115.45,
    115.39,
    "#17191b",
    "gloss black, no grain",
    [
        ut("plate edges", 0, 0, 118, 118),
        pic("FX", "plate surface at 12.9 px per mm", 5, 21, 92, 60),
        ("UPPER", "whole plate straight on"),
        ("REAL_RR", "the real plate"),
    ],
    [GLOSS, "Between the three FX knobs lies a printed field of small grey diamonds."],
)
plate(
    "panel_upper_right",
    "Upper right plate: mics, booth, master and channel 2",
    295.55,
    2.54,
    408.24,
    115.39,
    "#17191b",
    "gloss black, no grain",
    [
        ut("plate edges", 293, 0, 411, 118),
        pic("MIC", "plate surface at 12.7 px per mm", 296, 20, 385, 62),
        ("UPPER", "whole plate straight on"),
        ("REAL_FR", "the real plate: every knob stands on its own dark mirror image"),
    ],
    [GLOSS],
)
plate(
    "panel_deck",
    "Deck plate, left and right",
    2.76,
    117.33,
    126.98,
    271.85,
    "#1c1e20",
    "black brushed look with a soft gloss, fine hairlines run left to right",
    [
        ut("plate edges", 0, 115, 129, 274),
        pic("PADS", "brushed surface at 13.8 px per mm", 0, 116, 92, 160),
        pic("TOP", "both deck plates", 0, 115, 129, 274),
        ("REAL_FL", "the real left deck plate"),
    ],
    [
        "The right plate has the same size and the same layout, 281.2 mm further right.",
        "It mirrors keys, jog and caps as soft dark shapes.",
        "Round CUE and PLAY it has a wider opening, 33.8 x 22.6 mm, in which a rough grainy frame lies (see those keys).",
    ],
)
plate(
    "panel_mixer",
    "Mixer plate",
    128.96,
    117.33,
    282.04,
    271.85,
    "#1b1d1f",
    "matt black with a very fine grain, not brushed",
    [
        ut("plate edges", 127, 115, 284, 274),
        pic("MIX", "smooth surface next to the brushed deck plate", 122, 117, 284, 274),
        ("REAL_REAR", "the real plate from behind"),
    ],
    ["The knobs show only as a soft dark shade in it, not as a mirror image."],
)
P.part(
    "screen_glass",
    "Touch screen glass",
    "lens",
    dict(
        w=T["F386"].w,
        d=T["F386"].h,
        h=est(0.5, "reads as level with the plates on every picture", 0.5),
        corner_r=u(1.3, "F386 corner", 0.3),
    ),
    dims=dict(
        opening_w=u(176.0, "F386 plus a thin joint", 0.4),
        opening_d=u(111.1, "F386 plus a thin joint", 0.4),
        opening_corner_r=u(1.4, "F386 corner", 0.3),
        picture_w=T["F387"].w,
        picture_d=T["F387"].h,
        border_left=u(12.09, "F386 to F387"),
        border_right=u(12.19, "F387 to F386"),
        border_rear=u(8.06, "F386 to F387"),
        border_front=u(7.82, "F387 to F386"),
    ),
    look=dict(
        type="display",
        style="lcd touch glass",
        accent="#2f8cff",
        screen=dict(x=plain(T["F387"].x), y=plain(T["F387"].y), w=plain(T["F387"].w), d=plain(T["F387"].h)),
    ),
    material="glass, black print on its underside round the picture",
    colour="#0a0a0b",
    finish="high gloss; off, the picture area is a slightly lighter dark grey than the border",
    maker_part="OTUMOH9522MD-T (glass and LCD together)",
    refs=[
        ut("glass and picture outlines, F386 and F387", 115, 2, 296, 117),
        pic("TOP", "glass with a lit screen", 115, 2, 296, 117),
        ("REAL_FR", "the real glass, screen off: the picture area shows lighter than the border"),
        ("REAL_REAR", "the real glass from behind"),
        ("SP_LCD", "the spare part itself"),
    ],
    build=[
        "Rounded glass slab with a 0.2 mm bevel.",
        "Black border print under it, picture area open.",
        "Clear coat with a sharp reflection.",
    ],
    unknown=["thickness", "exact height over the frame"],
)
P.part(
    "lcd",
    "LCD panel under the glass",
    "display",
    dict(w=T["F387"].w, d=T["F387"].h, h=est(3.0, "usual thickness of a 7 inch panel", 1)),
    dims=dict(
        diagonal_mm=u(178.7, "F387: 7.03 inch", 0.3),
        pixels_w=est(1280, "usual for a 7 inch 16:10 panel; the maker does not say", 1),
        pixels_h=est(800, "usual for a 7 inch 16:10 panel; the maker does not say", 1),
    ),
    look=dict(type="display", style="lcd"),
    light=dict(colour="#dfe6f2", where="whole picture area"),
    material="LCD panel",
    colour="#26282b",
    finish="flat, behind the glass",
    standard="lcd_7_0_1280x800",
    maker_part="OTUMOH9522MD-T",
    refs=[
        ut("picture outline, F387", 128, 10, 283, 109),
        pic("TOP", "lit picture", 128, 10, 283, 109),
        ("SP_LCD", "the spare part itself"),
    ],
    build=["Emissive plane right under the glass.", "Show our own generic screen drawing, never the maker's user interface."],
)
P.part(
    "rear_panel",
    "Rear sheet with all sockets",
    "panel",
    dict(
        w=r_(377.4, "F3692 to F3693", 0.4),
        hgt=r_(48.5, "case bottom to the upper edge of the recess", 0.4),
        protrude=est(1.0, "usual steel sheet", 0.4),
    ),
    dims=dict(
        sunk_below_rear_edge=photo(
            1.45, "GP_BOTTOM+REAL_REAR", "step of the rear edge on the underside picture, 2.6 to 2.8 px at 1.85 px per mm", 0.2
        ),
        vent_holes=drw(66, "QR+REAR", "counted: rows of 18, 17, 16 and 15", 0),
    ),
    look=dict(type="plate"),
    material="sheet metal (est steel)",
    colour="#121213",
    finish="fine matt black, white printing",
    maker_part=None,
    detail=[
        "Upright sheet, 1.45 mm behind the lower rear edge of the case, with a thin dark gap (about 0.6 mm) beside the painted corner blocks.",
        "Seen from below it runs into the bottom plate without a seam between the two rear corner blocks: both are one bent sheet, the lower edge is softly rounded (about 1.5 mm).",
        "Four fine dashed white lines part the socket groups: 29 dashes each, 0.37 x 0.70 mm, 1.42 mm apart.",
    ],
    refs=[
        qr("whole panel", 14, 0, 397, 54),
        pic("REAR", "whole panel straight on", 10, 0, 401, 56),
        ("REAL_REAR", "the real sheet with its screws and prints"),
        ("GP_BOTTOM", "rear edge from below, no seam to the bottom plate (Prime Go+, same case)"),
        ("SP_REARPCB", "the circuit board behind it"),
    ],
    build=["Flat sheet in the recess of the rear wall.", "Cut the holes of every socket and the 66 vent holes."],
    unknown=["thickness"],
)
P.part(
    "bottom_plate",
    "Bottom plate",
    "plate",
    dict(
        w=photo(
            406.6, "GP_BOTTOM", "solved underside picture: its edge lies 2.2 mm inside the outline of the case at both ends", 0.5
        ),
        d=photo(
            270.2,
            "GP_BOTTOM",
            "solved underside picture: from the rear sheet to 2.0 mm inside the front outline of the case",
            0.8,
        ),
        h=est(1.0, "usual steel sheet", 0.4),
    ),
    dims=dict(
        gap_to_case=photo(0.65, "GP_BOTTOM", "dark joint at both ends and at the front", 0.2),
        rear_bend_r=est(
            1.5,
            "the lower edge of the rear sheet is softly rounded on the rear and underside pictures; usual for 1 mm sheet",
            0.7,
        ),
    ),
    look=dict(type="plate"),
    material="sheet metal (est steel)",
    colour="#121213",
    finish="fine matt black",
    maker_part="MT113039503",
    detail=[
        "Let in between the walls: from the outline inwards come 1.4 to 1.55 mm of painted case, a dark joint of about 0.65 mm, then the plate.",
        "At the rear, between the two painted corner blocks, it bends up into the rear sheet without a joint: both are one bent sheet, with a small relief cut beside each corner block. They are listed as two pieces here because each wall is easier to build on its own.",
        "A hairline triangle 5.4 mm wide and 4.6 mm high is pressed into the plate in front of the screw at (161.5, 118.7); its tip lies 4.6 mm from the middle of the screw. The Prime Go+ has one more screw at (332.5, 118.7) with the same sign; the drawings of the original do not show it.",
    ],
    refs=[
        ("GP_BOTTOM", "whole underside straight on (Prime Go+, same case)"),
        qf("lower edge with screw heads and feet", 0, 0, 411, 5),
        ("SP_BOTTOM", "the spare part itself"),
    ],
    build=[
        "Flat sheet level with the lower case edge, 0.65 mm of dark joint round it at the ends and the front.",
        "Bend it up into the rear sheet with about 1.5 mm radius.",
        "Holes for 21 screws; labels and feet from assembly.json.",
    ],
    unknown=[
        "thickness",
        "no straight-on picture of the original's underside: places along the depth come from the Prime Go+, which has the same case",
    ],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(
        w=drw(26.04, "QF", "F3319 to F3322", 0.2),
        d=photo(26.0, "GP_BOTTOM", "all four on the solved underside picture: 25.9 to 26.1", 0.3),
        h=FOOT,
        corner_r=f_(2.56, "lines at the corner roundings", 0.3),
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#0d0d0e",
    finish="matt",
    detail=[
        "Rounded square pad, sharp lower edge.",
        "Glued on by hand: on the Prime Go+ picture each of the four is turned by up to a degree.",
    ],
    refs=[
        qf("two feet from the front", 14, -1, 48, 6),
        qr("two feet from behind", 363, -1, 397, 6),
        ("GP_BOTTOM", "all four feet (Prime Go+, same case)"),
        pic("REAR", "feet under the rear edge", 360, 0, 411, 12),
    ],
    build=["Rounded box with a 0.3 mm edge radius."],
)
SCREW = dict(material="steel, black", colour="#1c1c1d", finish="black oxide, satin")
P.part(
    "screw_bottom",
    "Bottom screw",
    "screw",
    dict(
        dia=photo(
            5.3,
            "GP_BOTTOM+Z_REAR",
            "all 22 heads of the solved underside picture look alike, 5.2 mm wide; the same screws in the rear sheet measure 5.3 at 21 px per mm. The drawings make them 6.0, two of them 5.5",
            0.3,
        ),
        h=f_(1.75, "z 1.05 to 2.80", 0.2),
    ),
    dims=dict(recess="cross"),
    look=dict(type="screw", style="pan phillips"),
    standard="screw_pan_phillips_iso7045",
    refs=[qf("screw heads under the case", 0, 0, 411, 5), ("GP_BOTTOM", "all screws (Prime Go+, same case)")],
    build=["Low pan head with a cross recess, 0.4 mm edge radius."],
    **SCREW,
)
P.part(
    "screw_front",
    "Front wall screw",
    "screw",
    dict(
        dia=photo(5.4, "Z_FRONT", "straight-on front picture of the Prime Go+ at 21 px per mm", 0.2),
        recess=photo(
            1.8,
            "REAL_FR+REAL_FL",
            "the head lies behind the wall: read from the shift inside its round hole on two solved photos",
            0.4,
        ),
    ),
    dims=dict(
        hole_dia=photo(6.3, "Z_FRONT", "round hole in the wall; the drawing shows only this hole, 6.4", 0.15),
        cross_w=f_(3.0, "cross inside F3155", 0.5),
    ),
    look=dict(type="screw", style="pan phillips"),
    refs=[
        qf("three screws beside the three knobs", 50, 20, 117, 38),
        ("HERO", "black screw heads to the left of each front knob"),
        ("GP_FRONT", "front wall straight on (Prime Go+, same case)"),
    ],
    detail=[
        "Sunk: the head stands at the bottom of a round hole 6.3 mm wide, its face about 1.8 mm behind the wall, so it never stands out."
    ],
    build=[
        "Drill a round hole 6.3 mm wide and 2.6 mm deep into the wall.",
        "Low pan head with a cross recess on its floor, face 1.8 mm behind the wall.",
    ],
    unknown=["exact depth of the hole"],
    **SCREW,
)
P.part(
    "screw_rear",
    "Rear sheet screw",
    "screw",
    dict(
        dia=photo(
            5.3,
            "Z_REAR+REAL_REAR",
            "twelve heads at 21 px per mm on the Prime Go+ and on the solved photo of a real black unit; the drawing makes them 6.0",
            0.2,
        ),
        protrude=photo(
            2.0,
            "TOPOLD+REAL_REAR",
            "from above the heads reach about 0.6 mm past the rear edge; clear pan heads on the real unit",
            0.4,
        ),
    ),
    dims=dict(cross_w=r_(3.4, "cross inside F497", 0.5)),
    look=dict(type="screw", style="pan phillips"),
    standard="screw_pan_phillips_iso7045",
    refs=[
        qr("screws round the XLR, combo and RCA sockets", 155, 8, 365, 45),
        pic("REAR", "all twelve heads", 155, 8, 385, 48),
        ("REAL_REAR", "the real black pan heads with a cross recess"),
    ],
    build=["Pan head with a cross recess, 0.5 mm edge radius."],
    **SCREW,
)
SLOT = [[-7.8, -8.2], [-1.62, -8.2], [7.8, 8.2], [1.58, 8.2]]
P.part(
    "end_slot",
    "Slanted vent slot in the end wall",
    "grille",
    dict(
        w=u(5.32, "width across the slot: 6.2 along the edge times cos 30.5", 0.3),
        hgt=photo(18.95, "Z_LEFT+Z_RIGHT+REAL_FL+REAL_RR+REAL_RL+REAL_FR", "slanted length: 16.4 high, 9.5 shift", 0.5),
        recess=est(2.5, "as deep as the wall", 0.7),
    ),
    dims=dict(
        z_top=photo(
            33.5,
            "Z_LEFT+Z_RIGHT+REAL_FL+REAL_RR+REAL_RL+REAL_FR",
            "straight-on pictures of both ends of the Prime Go+ (4 px per mm) and four flattened 3,000 px photos of real black units",
            0.3,
        ),
        z_bottom=photo(
            17.1,
            "Z_LEFT+Z_RIGHT+REAL_FL+REAL_RR+REAL_RL+REAL_FR",
            "straight-on pictures of both ends of the Prime Go+ (4 px per mm) and four flattened 3,000 px photos of real black units",
            0.3,
        ),
        length_along_edge=u(6.2, "F7677 and nine more", 0.2),
        pitch=u(10.42, "ten slots", 0.05),
        lean_deg=photo(
            30.4, "Z_LEFT+Z_RIGHT+REAL_FL+REAL_RR+REAL_RL+REAL_FR", "read 30.4 to 30.8; the top end lies nearer to the rear", 0.8
        ),
        rear_slope_w=photo(2.35, "Z_LEFT+Z_RIGHT", "light band along the lower rear side, measured across the slot", 0.2),
        slit_w=photo(
            1.7,
            "Z_LEFT+Z_RIGHT",
            "opening between both slopes, measured across the slot; 0.65 of it is its lit inner wall, 1.05 is black",
            0.2,
        ),
        front_slope_w=photo(
            1.25,
            "Z_LEFT+Z_RIGHT",
            "dark grey band along the upper front side, measured across the slot, with a bright edge line 0.15 wide",
            0.2,
        ),
        end_slope_h=photo(0.9, "Z_LEFT+Z_RIGHT", "slope at both ends: 0.86 above, 0.95 below", 0.2),
        corner_r=est(0.6, "corners look slightly rounded", 0.3),
    ),
    look=dict(type="vent", style="slanted slot"),
    material="opening in the case wall",
    colour="#050506",
    finish="black slit in a sloped, painted funnel",
    detail=[
        "The outline is a parallelogram with level ends; seen on the left end, relative to its centre in mm (toward the player, up): "
        + "; ".join(f"{a:g}, {-b:g}" for a, b in SLOT)
        + ".",
        "The outline is the outer edge of a funnel: across the slot lie a rounded slope 2.35 mm wide on the lower rear side (it catches the light), a slit 1.7 mm wide and a slope 1.25 mm wide on the upper front side (it lies in shade, with a thin bright line on its edge); both ends slope in as well, 0.9 mm.",
        "Looking straight at the wall, 0.65 mm of the slit is its own inner wall and 1.05 mm is black.",
        "Ten in a row, all alike; the right end is the mirror image.",
    ],
    refs=[
        ("Z_LEFT", "left end straight on: ten slots (Prime Go+, same case)"),
        ("Z_RIGHT", "right end straight on: ten slots (Prime Go+, same case)"),
        ut("plan of the slots at both ends", -2, 8, 6, 130),
        ("REAL_FL", "left end of a real black unit"),
        ("REAL_RL", "right end of a real black unit"),
        ("HERO", "slots of the right end"),
    ],
    build=[
        "Mark the parallelogram on the wall and cut only a slit 1.7 mm wide through it.",
        "Slope the wall from the outline down to the slit: 2.35 mm on the lower rear side with a soft rounding, 1.25 mm on the upper front side, 0.9 mm at the ends.",
        "Paint the slopes like the case, keep the inside black.",
    ],
)
P.part(
    "vent_hole",
    "Rear vent hole",
    "grille",
    dict(dia=r_(2.42, "first hole of the field", 0.15), recess=est(1.0, "as deep as the sheet", 0.4)),
    look=dict(type="vent", style="round hole"),
    material="opening in the rear sheet",
    colour="#040404",
    finish="dark",
    detail=[
        "66 holes in four rows of 18, 17, 16 and 15; each row is shifted by half a pitch.",
        "The 2019 drawing has one more hole at the start of each row; the final render and the Prime Go+ photo have 66.",
    ],
    refs=[
        pic("REAR", "all 66 holes", 25, 34, 140, 50),
        qr("field of holes", 28, 34, 140, 50),
        ("GP_REAR", "the same field on a real Prime Go+"),
        ("REAL_REAR", "part of the field on a real black unit"),
    ],
    build=["Round hole through the sheet, dark behind it."],
)
P.part(
    "cable_clamp",
    "Cable clamp for the power cable",
    "other",
    dict(
        w=r_(9.08, "F262", 0.2),
        hgt=r_(15.4, "z 29.1 to 44.5", 0.3),
        protrude=photo(
            7.4,
            "TOPOLD",
            "on the old straight-on picture from above the lower lip reaches 5.8 mm past the rear edge, and the sheet lies 1.45 behind that edge",
            0.7,
        ),
    ),
    dims=dict(
        arch_top_r=r_(4.54, "F673: round upper end", 0.2),
        base_h=r_(5.2, "F669: straight lower part", 0.2),
        plate_outer_side=photo(5.3, "TOPOLD", "side edge of the plate from 1.2 to 3.6 mm past the rear edge", 0.5),
        gap_behind_plate=photo(
            3.0,
            "USED_REAR_A+TOPOLD",
            "the plate lies on the hex nut, whose face stands 3.0 to 3.4 out of the sheet; from above a light gap of 1.1 mm shows behind the plate",
            0.4,
        ),
        stud_hole_dia=est(3.4, "lets the 3 mm stud through", 0.2),
        total_out_with_nut=photo(
            10.9,
            "TOPOLD+REAL_RL",
            "from above the screw reaches 9.1 to 9.5 mm past the rear edge; a solved photo of a real black unit gives 9.8 out of the sheet",
            0.7,
        ),
    ),
    look=dict(type="other", style="clamp"),
    material="moulded plastic (est)",
    colour="#1a1a1b",
    finish="satin black",
    detail=[
        "A plate with a round upper end that hangs on a 3 mm stud, 3 mm off the sheet; the bright washer, hex nut and stud show in the gap. Between z 35.3 and 34.3 the plate bends out; its lower end is a lip that leaves room for the cable.",
        "It is a loose part: here it is drawn tightened. On the shop photo of the original the thumb nut is turned back, and plate and nut hang about 2.5 mm further out; on the used unit both are lost.",
        "Side outline in the profile: [mm below the middle of the piece, mm out of the sheet].",
    ],
    refs=[
        qr("clamp and screw", 22, 26, 40, 48),
        pic("REAR", "clamp straight on: the bend catches the light", 22, 26, 40, 48),
        pic("TOPOLD", "clamp and screw from above, behind the rear edge", 20, -12, 45, 2),
        ("REAL_RL", "the real clamp from the side: gap with bright nut, plate and thumb nut"),
        ("GP_TOP", "the same clamp from above on a real Prime Go+: black plate, gap, thumb nut"),
        ("GP_REAR", "the same clamp on a real Prime Go+"),
    ],
    build=[
        "Pull the side outline along the width of 9.1 mm.",
        "Cut the upper end half-round with a radius of 4.54 mm.",
        "Hole 3.4 mm for the stud in the middle of the round end.",
    ],
    unknown=["exact inner side of the lip", "whether the lip has ribs inside"],
)
P.part(
    "clamp_nut",
    "Thumb nut of the cable clamp",
    "screw",
    dict(
        dia=r_(8.1, "toothed head, outer line", 0.3),
        protrude=photo(
            4.8,
            "REAL_RL+GP_TOP+TOPOLD",
            "length on the solved side photo 4.4 to 5.1; 4.0 on the Prime Go+ from above, where the light eats the edges; 5.6 on the old render",
            0.6,
        ),
    ),
    dims=dict(knurls=r_(40, "teeth of the drawn rim lie 9 degrees apart", 2), dish_dia=r_(2.8, "inner circle", 0.2)),
    look=dict(type="screw", style="knurled thumb screw"),
    material="nickel-plated metal",
    colour="#8f9194",
    finish="knurled rim, plated",
    refs=[
        qr("screw head with its teeth", 24, 34, 37, 46),
        (
            "REAL_REAR",
            "the real nut at the right edge of the picture: silver knurled rim, the bright end of the stud in its hole",
        ),
        ("REAL_RL", "the real nut from the side"),
        ("GP_TOP", "the same nut from above on a real Prime Go+"),
        ("GP_REAR", "the same screw on a real Prime Go+"),
        pic("REAR", "clamp straight on", 22, 26, 40, 48),
    ],
    build=[
        "Knurled cylinder 8.1 x 4.8 mm with 40 teeth, both edges broken; a 3 mm threaded hole goes through, its mouth is widened to a dish."
    ],
)

UA = "solved close-up of a used unit without its clamp: 66 vent holes fit to 0.04 mm, and the face of the power button comes out right to 0.1 mm"
P.part(
    "clamp_stud",
    "Threaded stud that carries the cable clamp",
    "screw",
    dict(
        dia=photo(3.0, "USED_REAR_A", UA + "; 2.8 to 2.9 read, an M3 thread", 0.2), protrude=photo(10.9, "USED_REAR_A", UA, 0.5)
    ),
    dims=dict(thread_pitch=est(0.5, "usual for a 3 mm thread", 0.1)),
    look=dict(type="screw", style="threaded stud"),
    material="nickel-plated steel",
    colour="#a9abae",
    finish="bright",
    detail=["Stands straight out of the rear sheet; tightened, the thumb nut leaves about 0.8 mm of it free."],
    refs=[
        ("USED_REAR_A", "bare stud, hex nut and washer on a real black unit"),
        ("REAL_REAR", "its end in the hole of the thumb nut"),
        ("REAL_RL", "the bright stretch between the sheet and the clamp"),
        pic("TOPOLD", "its tip in the middle of the thumb nut", 24, -12, 38, 1),
    ],
    build=["Rod 3 mm with fine thread rings, slightly pointed end, 10.9 mm long outside."],
)
P.part(
    "clamp_hex_nut",
    "Hex nut at the foot of the stud",
    "screw",
    dict(
        dia=photo(6.6, "USED_REAR_A", UA + "; over the corners", 0.4),
        protrude=photo(2.5, "USED_REAR_A", UA + "; its face stands 3.0 to 3.4 out of the sheet", 0.4),
    ),
    dims=dict(across_flats=photo(5.7, "USED_REAR_A", UA, 0.3), hole_dia=photo(3.0, "USED_REAR_A", "the stud", 0.2)),
    look=dict(type="screw", style="hex nut"),
    material="nickel-plated steel",
    colour="#a9abae",
    finish="bright",
    refs=[
        ("USED_REAR_A", "the nut on a real black unit"),
        ("REAL_RL", "the bright nut behind the clamp"),
        pic("TOPOLD", "light band behind the clamp", 24, -12, 38, 1),
    ],
    build=["Usual M3 hex nut on its washer."],
)
P.part(
    "clamp_washer",
    "Washer under the hex nut",
    "screw",
    dict(dia=photo(7.0, "USED_REAR_A", UA, 0.3), protrude=est(0.5, "usual washer for a 3 mm screw", 0.2)),
    dims=dict(hole_dia=est(3.2, "usual washer for a 3 mm screw", 0.2)),
    look=dict(type="screw", style="washer"),
    material="nickel-plated steel",
    colour="#b4b6b9",
    finish="bright",
    refs=[("USED_REAR_A", "the washer on a real black unit"), ("REAL_RL", "bright metal at the foot of the stud")],
    build=["Flat ring 7.0 mm wide, 0.5 mm thick."],
)

# ==== knobs ==================================================================================================================
TRAVEL = pub(0.25, "SP_TACT+std:tact_panasonic_evq11_6mm", "push travel of the switch in the spare part list", 0.1)
TURN = drw(300, "UT", "scale dots from 210 to 150 degrees", 3)
SMALL = [
    [6.79, 0],
    [6.79, 0.15],
    [5.49, 0.15],
    [5.44, 1.7],
    [5.39, 6.4],
    [5.33, 11.2],
    [5.2, 16.6],
    [5.11, 17.2],
    [5.0, 17.5],
    [4.92, 17.64],
    [4.73, 17.8],
    [4.54, 17.94],
    [4.29, 18.1],
    [3.99, 18.24],
    [2.74, 18.4],
    [1.08, 18.54],
    [0, 18.6],
]
LARGE = [
    [8.25, 0],
    [8.25, 0.15],
    [6.96, 0.15],
    [6.87, 1.8],
    [6.8, 3.6],
    [6.73, 5.4],
    [6.67, 7.2],
    [6.59, 9.0],
    [6.53, 10.2],
    [6.48, 11.4],
    [6.39, 12.6],
    [6.26, 13.8],
    [6.07, 15.0],
    [5.83, 16.2],
    [5.69, 16.8],
    [5.6, 17.2],
    [5.5, 17.4],
    [5.37, 17.6],
    [5.21, 17.8],
    [4.95, 18.0],
    [4.74, 18.1],
    [4.06, 18.2],
    [3.74, 18.3],
    [2.96, 18.4],
    [0, 18.5],
]


def knob(
    id,
    name,
    prof,
    dims,
    colour,
    finish,
    refs,
    detail,
    kind="knob",
    style="knob_pointer fluted",
    cap="#2a2c2e",
    bodyc="#1a1b1c",
    **kw,
):
    big = max(q[0] for q in prof)
    body = sorted({q[0] for q in prof})[-2]
    P.part(
        id,
        name,
        kind,
        dict(
            dia=r_(body * 2, "silhouette just over the panel", 0.15),
            skirt_dia=u(big * 2, "disc round the knob in the plan", 0.15),
            h=r_(max(q[1] for q in prof), "silhouette, flat top", 0.2),
        ),
        look=dict(type=kind, style=style, cap_color=cap, body_color=bodyc, ribs=12),
        dims=dims,
        profile=dict(
            kind="revolve",
            rz=prof,
            base="top face; the first two points are the thin disc at panel level",
            c="drw",
            src="QR",
            tol=0.15,
        ),
        material="hard plastic",
        colour=colour,
        finish=finish,
        detail=detail,
        refs=refs,
        **kw,
    )


small = lambda: dict(
    opening_dia=u(15.0, "F1159: dark ring in the plate", 0.15),
    skirt_h=est(0.15, "the disc does not show in the side drawings, so it lies about level with the plate", 0.15),
    top_dia=r_(8.0, "where the top rounding ends", 0.4),
    pointer_w=u(1.05, "white rib in the plan", 0.15),
    pointer_len=u(4.5, "white rib in the plan, from 1.6 to 6.07 mm from the axis", 0.2),
    pointer_rises_above_cap=r_(0.45, "tip at 19.05", 0.15),
    flute_count=u(12, "counted", 0),
    flute_w=u(0.95, "plan", 0.15),
    flute_depth=u(0.65, "plan", 0.15),
    flute_pitch_deg=u(30, "plan", 1),
)
SM_DETAIL = [
    "Twelve places at 30 degrees: eleven rounded flutes, 0.95 mm wide and 0.65 mm deep, and the white pointer rib at the twelfth.",
    "The pointer is a raised white rib: it starts 1.6 mm from the axis on the top, runs over the edge and all the way down the side, about 0.6 mm proud of the body.",
    "A flat flange 13.6 mm wide and about 1.6 mm thick, of the same colour as the knob, belongs to its foot: its top lies level with the plate, in a dark ring 15.0 mm wide.",
]
SM_BUILD = [
    "Revolve the profile.",
    "Cut eleven round flutes at 30 degree steps, leave the pointer place free.",
    "Add the white pointer rib on the top and down the side.",
    "Cut the 15 mm opening in the plate and keep it dark.",
]
SM_MOTION = dict(kind="rotate", axis="z", range_deg=TURN)
side_small = qr("side profile of the rear knob row", 6, 54, 105, 76)
knob(
    "knob_small_black",
    "Small rotary knob, black",
    SMALL,
    small(),
    "#1c1d1f",
    "soft matt black, white pointer",
    [
        side_small,
        qf("side profile of the front knob row", 6, 54, 105, 76),
        ut("plan with flutes, pointer and disc", 35, 73, 108, 92),
        pic("MIC", "BOOTH knob from above at 12.7 px per mm", 355, 26, 374, 46),
        pic("TOP", "LOW, MID and HIGH from above", 34, 72, 110, 92),
        ("REAL_REAR", "sides of the real knobs"),
        ("REAL_FR", "sides of the real knobs"),
        ("SP_KNOB", "spare knob of this family"),
    ],
    SM_DETAIL,
    motion=SM_MOTION,
    mount="push fit on a 6 mm shaft (est)",
    build=SM_BUILD,
    unknown=["shaft bore", "which spare number belongs to which knob"],
)
knob(
    "knob_small_grey",
    "Small rotary knob, grey",
    SMALL,
    small(),
    "#8a8d90",
    "soft matt mid grey, white pointer",
    [
        side_small,
        ut("plan with flutes, pointer and disc", 8, 73, 26, 92),
        pic("MIC", "MIC 1 and MIC 2 knobs from above at 12.7 px per mm", 300, 26, 346, 46),
        pic("TOP", "LEVEL knobs", 8, 72, 26, 92),
        ("REAL_FL", "real grey knobs between black ones"),
        ("REAL_CASE", "real grey knobs between black ones"),
    ],
    SM_DETAIL + ["Used for LEVEL and MIC only; top face lighter than the sides because it catches the light."],
    cap="#a0a4a7",
    bodyc="#707376",
    motion=SM_MOTION,
    mount="push fit on a 6 mm shaft (est)",
    build=SM_BUILD,
    same_as="knob_small_black",
    unknown=["shaft bore"],
)
fx = small()
[fx.pop(k) for k in ("pointer_w", "pointer_len", "pointer_rises_above_cap")]
knob(
    "knob_fx",
    "FX encoder knob without pointer",
    SMALL,
    dict(fx, flute_count=u(12, "counted", 0)),
    "#1c1d1f",
    "soft matt black, no pointer",
    [
        side_small,
        ut("plan with twelve flutes", 8, 27, 54, 46),
        pic("FX", "both knobs from above at 12.9 px per mm", 8, 27, 53, 46),
        pic("TOP", "both knobs from above", 8, 26, 54, 46),
        ("REAL_REAR", "the real knob next to WET/DRY"),
        ("SP_FXKNOB", "the spare part itself"),
    ],
    [
        "Same body as the small knob with twelve flutes at 30 degrees and no pointer.",
        "A flat black flange 13.6 mm wide belongs to its foot: its top lies level with the plate, in a dark ring 15.0 mm wide.",
    ],
    kind="encoder",
    style="encoder fluted",
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual push of an encoder of this size", 0.3)),
    maker_part="PT11106675",
    mount="push fit on the encoder shaft",
    build=[
        "Revolve the profile.",
        "Cut twelve round flutes at 30 degree steps.",
        "Cut the 15 mm opening in the plate and keep it dark.",
    ],
    unknown=["detents per turn", "whether FX SELECT can be pushed: the guide only names a push for FX TIME"],
)
large = dict(
    opening_dia=u(18.04, "F1157: dark ring in the plate", 0.15),
    skirt_h=est(0.15, "the disc does not show in the side drawings, so it lies about level with the plate", 0.15),
    top_dia=r_(9.5, "where the top rounding ends", 0.4),
    pointer_w=u(1.06, "white rib in the plan", 0.15),
    pointer_len=u(5.85, "white rib in the plan, from 2.12 to 7.97 mm from the axis", 0.2),
    pointer_rises_above_cap=r_(0.7, "tip at 19.2", 0.15),
    flute_count=u(12, "counted", 0),
    flute_w=u(1.5, "plan", 0.15),
    flute_depth=u(0.75, "plan", 0.15),
    flute_pitch_deg=u(30, "plan", 1),
)
knob(
    "knob_large",
    "Large rotary knob: WET/DRY, MASTER, SWEEP FX",
    LARGE,
    large,
    "#1c1d1f",
    "soft matt black, white pointer",
    [
        qr("side profile of WET/DRY and MASTER", 60, 54, 84, 76),
        qf("side profile of the SWEEP FX knobs", 142, 54, 164, 76),
        ut("plan of WET/DRY", 61, 26, 83, 47),
        pic("FX", "WET/DRY from above at 12.9 px per mm", 60, 25, 85, 48),
        pic("MIX", "SWEEP FX knob from above", 140, 119, 166, 142),
        ("REAL_REAR", "side of the real knob"),
        ("REAL_FR", "the real SWEEP FX knobs"),
    ],
    [
        "Bell shape: nearly straight side, then a long rounding into a slightly domed top.",
        "Twelve places at 30 degrees: eleven rounded flutes, 1.5 mm wide and 0.75 mm deep, and the white pointer rib.",
        "A flat black flange 16.5 mm wide belongs to its foot: its top lies level with the plate, in a dark ring 18.0 mm wide.",
    ],
    motion=SM_MOTION,
    mount="push fit on a 6 mm shaft (est)",
    build=[
        "Revolve the profile.",
        "Cut eleven round flutes at 30 degree steps, leave the pointer place free.",
        "Add the white pointer rib on the top and down the side.",
        "Cut the 18 mm opening in the plate and keep it dark.",
    ],
    unknown=["shaft bore", "spare part number"],
)
LOOPK = [
    [7.01, 0],
    [7.01, 1.04],
    [6.57, 1.1],
    [6.57, 3.5],
    [6.55, 5.0],
    [6.5, 7.0],
    [6.5, 11.5],
    [6.48, 12.0],
    [6.44, 12.5],
    [6.43, 13.0],
    [6.3, 13.1],
    [6.2, 13.3],
    [6.1, 13.5],
    [5.99, 13.6],
    [5.5, 13.7],
    [5.1, 13.8],
    [4.93, 13.83],
    [2.8, 13.58],
    [0, 13.45],
]
P.part(
    "knob_auto_loop",
    "AUTO LOOP encoder knob",
    "encoder",
    dict(
        dia=f_(13.14, "silhouette over the skirt", 0.15),
        skirt_dia=f_(14.02, "silhouette of the skirt", 0.15),
        h=f_(13.83, "silhouette, flat top", 0.2),
    ),
    look=dict(
        type="encoder",
        style="encoder fluted lit_ring",
        cap_color="#2a2c2e",
        body_color="#1a1b1c",
        ribs=12,
        light="#f4f6f8",
        lit_ring=dict(inner_dia=14.2, outer_dia=18.6, color="#f4f6f8"),
    ),
    dims=dict(
        opening_dia=T["F7943"].dia,
        skirt_h=f_(1.04, "step of the silhouette", 0.15),
        top_rim_dia=u(9.87, "F7818: rim of the hollow", 0.15),
        top_hollow_depth=photo(
            0.4,
            "HERO+GP_SCREEN",
            "round shading of a shallow bowl on the render and on a real knob; the depth is judged by eye",
            0.3,
        ),
        flute_count=u(12, "counted", 0),
        flute_w=u(1.7, "plan", 0.2),
        flute_depth=u(0.55, "plan", 0.15),
        flute_pitch_deg=u(30, "plan", 1),
    ),
    profile=dict(kind="revolve", rz=LOOPK, base="top face", c="drw", src="QF", tol=0.15),
    material="hard plastic",
    colour="#1c1d1f",
    finish="top matt, side glossy and mirroring the lit ring, no pointer",
    detail=[
        "Lower than the other knobs (13.8 against 18.6 mm).",
        "Its top is a shallow bowl with a rounded rim, like the top of the browse knob; the flutes end in small round arches under that rim.",
        "Stands in the middle of a flush white light ring.",
    ],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual push of an encoder of this size", 0.3)),
    mount="push fit on the encoder shaft",
    refs=[
        qf("side profile over the front edge", 100, 54, 122, 71),
        ut("plan of knob and ring", 100, 129, 122, 151),
        pic("TOP", "knob in its lit ring", 100, 129, 122, 151),
        ("HERO", "side of the knob on both decks"),
        ("GP_SCREEN", "the same knob on a real Prime Go+: hollow matt top, glossy side"),
        ("REAL_REAR", "real knob, ring off"),
        ("SP_ENC", "the encoder under it"),
    ],
    build=["Revolve the profile.", "Cut twelve flutes at 30 degree steps.", "Place the light ring round it."],
    unknown=["detents per turn", "spare part number of the knob"],
)
RING_OFF = "Off, the ring is a dull translucent light grey (about #9a9c9e); on, it is even white."
P.part(
    "ring_auto_loop",
    "Light ring round the AUTO LOOP knob",
    "light",
    dict(dia=T["F7943"].dia, h=est(0.2, "lies level with the plate on every picture", 0.2)),
    dims=dict(inner_dia=u(14.2, "skirt of the knob stands in it", 0.2)),
    look=dict(type="lamp", style="ring"),
    light=dict(colour="#f4f6f8", where="whole ring"),
    material="translucent white plastic",
    colour="#9a9c9e",
    finish="satin, translucent",
    detail=[RING_OFF],
    refs=[
        ut("ring outlines, F7943 and F7935", 100, 129, 122, 151),
        pic("TOP", "lit ring", 100, 129, 122, 151),
        ("HERO", "lit ring on both decks"),
        ("REAL_FR", "the same ring switched off"),
    ],
    build=["Flat ring 18.6 / 14.2 mm, level with the plate, emissive white when on."],
    unknown=["depth under the plate"],
)
BROWSE = [
    [10.12, 0],
    [10.12, 0.3],
    [9.62, 0.5],
    [9.58, 2.6],
    [9.55, 4.2],
    [9.5, 6.0],
    [9.45, 7.4],
    [9.4, 9.5],
    [9.36, 11.0],
    [9.3, 13.0],
    [9.23, 15.6],
    [9.19, 17.0],
    [9.13, 17.3],
    [9.0, 17.6],
    [8.86, 17.9],
    [8.66, 18.2],
    [8.33, 18.45],
    [7.95, 18.62],
    [7.6, 18.72],
    [7.3, 18.68],
    [6.7, 18.5],
    [5.8, 18.25],
    [4.8, 18.04],
    [3.6, 17.86],
    [2.0, 17.74],
    [0, 17.7],
]
P.part(
    "knob_browse",
    "Browse encoder knob",
    "encoder",
    dict(
        dia=photo(
            19.15,
            "REAL_REAR+REAL_FL+REAL_FR",
            "silhouette on three solved photos of real black units: 19.1 low, 18.8 in the middle, 18.4 under the rounding; the rear drawing draws it 18.7 and nearly straight",
            0.2,
        ),
        skirt_dia=T["F2704"].dia,
        h=r_(18.72, "silhouette, rim of the top", 0.2),
    ),
    look=dict(
        type="encoder",
        style="encoder large fluted lit_ring",
        cap_color="#2a2c2e",
        body_color="#1a1b1c",
        ribs=12,
        light="#f4f6f8",
        lit_ring=dict(inner_dia=19.8, outer_dia=27.4, color="#f4f6f8"),
    ),
    dims=dict(
        opening_dia=T["F2894"].dia,
        top_rim_dia=u(14.07, "F2708: rim of the hollow", 0.2),
        top_edge_dia=u(16.49, "F2709: where the rounding starts", 0.2),
        top_hollow_dia=photo(14.7, "REAL_REAR+Z_BROWSE", "inner edge of the glossy rim", 0.3),
        top_hollow_depth=photo(1.0, "REAL_REAR+Z_BROWSE", "the rear rim hides part of the matt floor; judged by eye", 0.4),
        flange_dia=T["F2704"].dia,
        flange_h=r_(0.4, "low step at the foot, bright edge line on the real knob", 0.2),
        flute_count=u(12, "counted", 0),
        flute_w=u(2.3, "plan", 0.2),
        flute_depth=u(0.7, "plan", 0.15),
        flute_pitch_deg=u(30, "plan", 1),
    ),
    profile=dict(kind="revolve", rz=BROWSE, base="top face", c="photo", src="REAL_REAR+REAL_FL+REAL_FR+QR", tol=0.2),
    material="hard plastic",
    colour="#1c1d1f",
    finish="top matt, side glossy and mirroring the lit ring, no pointer",
    detail=[
        "The largest knob; its top is a smooth shallow bowl, matt, inside a glossy rounded rim. The straight-on renders show circular hairlines in the bowl, the photos of real ones show it plainly matt.",
        "The flutes are cut into the glossy side; at the top they end in small round arches in the shoulder, at the foot a round flange closes them. The flange belongs to the knob: 20.2 mm wide, its edge shows as a thin bright line, its side goes down about 1.7 mm into the light ring.",
    ],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual push of an encoder of this size", 0.3)),
    mount="push fit on the encoder shaft",
    maker_part="PT11106782",
    refs=[
        qr("side profile", 193, 54, 218, 76),
        ut("plan of knob and ring", 190, 127, 221, 158),
        pic("MIX", "knob, ring and corner keys from above", 178, 119, 233, 166),
        ("GP_SCREEN", "the same knob on a real Prime Go+"),
        ("REAL_REAR", "the real knob from behind"),
        ("SP_BROWSE", "the spare part itself"),
    ],
    build=[
        "Revolve the profile with the hollow top: glossy side and rim, matt floor in the hollow.",
        "Cut twelve flutes at 30 degree steps.",
        "Place the light ring round it.",
    ],
    unknown=["detents per turn"],
)
P.part(
    "ring_browse",
    "Light ring round the browse knob",
    "light",
    dict(dia=T["F2894"].dia, h=r_(0.4, "low step beside the knob on front and rear drawing", 0.15)),
    dims=dict(
        inner_dia=photo(20.6, "REAL_REAR", "the ring goes down to the flange of the knob", 0.4),
        white_outer_dia=T["F2707"].dia,
        funnel_depth=photo(1.6, "REAL_REAR", "from the outer edge down to the flange of the knob", 0.4),
        edge_bevel=photo(0.4, "REAL_REAR+Z_BROWSE", "bright line round the outer edge", 0.2),
    ),
    look=dict(type="lamp", style="ring"),
    light=dict(colour="#f4f6f8", where="whole ring"),
    material="translucent white plastic",
    colour="#9a9c9e",
    finish="satin, translucent",
    detail=[
        RING_OFF,
        "A shallow funnel, not a flat ring: the outer edge stands 0.4 mm proud and has a bright bevel, the frosted face slopes down to about 1.2 mm under the plate where the knob stands in it. The four corner keys lie round it with a gap of 3.5 mm.",
    ],
    refs=[
        ut("ring outlines, F2894 and F2707", 190, 127, 221, 158),
        pic("MIX", "lit ring", 190, 127, 221, 158),
        ("HERO", "lit ring at an angle"),
        ("REAL_FR", "the same ring switched off"),
    ],
    build=[
        "Ring 27.4 / 20.6 mm with a face that slopes from 0.4 mm over to 1.2 mm under the plate; frosted, emissive white when on."
    ],
    unknown=["depth under the plate"],
)
FRONTK = [[8.45, 0], [8.45, 4.8], [5.15, 4.95], [5.1, 8.0], [4.9, 13.2], [4.6, 14.6], [3.9, 15.2], [0, 15.2]]
P.part(
    "knob_front",
    "Front knob: CUE MIX, LEVEL, AUX",
    "knob",
    dict(
        dia=photo(10.3, "TOP", "seen from above in front of the case", 0.3),
        skirt_dia=F["F2978"].dia,
        protrude=photo(15.2, "TOP", "seen from above in front of the case", 0.4),
    ),
    look=dict(type="knob", style="knob_pointer fluted ring", cap_color="#242628", body_color="#1a1b1c", ribs=12),
    dims=dict(
        skirt_h=photo(4.8, "TOP", "wide lower part seen from above", 0.3),
        body_dia_at_skirt=photo(10.3, "TOP", "seen from above", 0.3),
        body_dia_at_tip=photo(9.2, "TOP", "seen from above", 0.3),
        pointer_w=photo(1.25, "TOP", "white line seen from above", 0.2),
        skirt_chamfer_dia=f_(15.73, "F2969: inner edge of the skirt chamfer", 0.2),
        body_foot_dia=f_(10.55, "F2966", 0.2),
        flute_count=est(12, "as on the top knobs; the render shows about this many", 2),
    ),
    profile=dict(kind="revolve", rz=FRONTK, base="front wall", c="photo", src="TOP+QF", tol=0.3),
    material="hard plastic",
    colour="#1c1d1f",
    finish="satin black, white pointer",
    detail=[
        "Two parts in one: a wide smooth skirt 17 mm across and 4.8 mm high, on it the slim fluted grip.",
        "The white pointer line runs over the skirt and along the whole grip, from the wall to the tip, and on over the end face to about 1 mm from its centre.",
    ],
    motion=dict(kind="rotate", axis="y", range_deg=TURN),
    mount="push fit on a 6 mm shaft (est)",
    refs=[
        qf("end view of the three knobs", 57, 18, 135, 40),
        ("TOP", "the three knobs from above, in front of the case"),
        ("HERO", "the three knobs at an angle"),
        ("REAL_FR", "the real knobs"),
        ("GP_FRONT", "the same knobs on a real Prime Go+"),
    ],
    build=[
        "Revolve the profile, axis along the depth.",
        "Flute the slim part only.",
        "White line 1.25 mm wide over skirt and grip.",
    ],
    unknown=["shaft bore", "spare part number"],
)

# ==== keys ===================================================================================================================
OFF = "Off, the legend nearly disappears: dark grey (about #4a4a4c) on the black key, as on the photos of the real unit."
SEMI = "semi-gloss black: soft mirror on the top, sharp highlights along the rounded edges"
SOFT = "matt black with a soft, rubber-like skin; no highlights"
CYAN, GREEN, BLUE, FXBLUE, LIT = (
    "#0ae5f8",
    "#0cf35c",
    "#2893fe",
    "#46a1ff",
    "#f4f6f8",
)  # sampled from the letters on the final top render (TOP)


def key(
    id,
    name,
    hole,
    body,
    top,
    h,
    side,
    style,
    refs,
    light=None,
    where="legend",
    off=OFF,
    radii=(1.35, 0.77, 0.25),
    src="UT",
    kind="button",
    colour="#1b1c1e",
    finish=SEMI,
    material="hard plastic, translucent under black paint, laser-cut legend",
    detail=(),
    build=(),
    look=(),
    dims=(),
    **kw,
):
    """hole, body, top: width and depth of the opening, of the key at its foot and of its flat top; side: height where the edge rounding starts"""
    n = lambda v, how, tol=0.15: drw(v, src, how, tol)
    detail = (
        [f"Straight side up to {float(side):g} mm, then a rounded edge that ends in a flat top of {top[0]:g} x {top[1]:g} mm."]
        + list(detail)
        + ([off] if light and off else [])
    )
    P.part(
        id,
        name,
        kind,
        dict(
            w=n(body[0], "key outline in the plan"),
            d=n(body[1], "key outline in the plan"),
            h=h,
            corner_r=n(radii[1], "where the outline lines end"),
        ),
        dims=dict(
            dict(
                opening_w=n(hole[0], "opening outline in the plan"),
                opening_d=n(hole[1], "opening outline in the plan"),
                opening_corner_r=n(radii[0], "where the outline lines end"),
                top_w=n(top[0], "flat top in the plan"),
                top_d=n(top[1], "flat top in the plan"),
                top_corner_r=n(radii[2], "where the outline lines end"),
                side_h=side,
                top_bevel=h - side,
            ),
            **dict(dims),
        ),
        look=dict(
            dict(type="button", style=style, cap_color="#1b1c1e", hole=dict(w=hole[0], d=hole[1])),
            **({"light": light} if light else {}),
            **dict(look),
        ),
        colour=colour,
        finish=finish,
        material=material,
        detail=detail,
        motion=dict(kind="press", axis="z", travel_mm=TRAVEL),
        refs=refs,
        light=dict(colour=light, where=where) if light else None,
        build=[
            "Rounded box with the drawn outline; round the upper edge from side_h to the flat top.",
            "Cut the opening in the plate, keep the gap dark.",
        ]
        + list(build),
        **kw,
    )


hf = lambda v, how="front drawing, key seen from the side": f_(v, how, 0.15)
hr = lambda v, how="rear drawing, key seen from the side": r_(v, how, 0.15)
KEYS_F = qf("keys seen from the side over the front edge", 5, 54, 130, 62)
ON = dict(hole=(18.2, 8.22), body=(17.1, 7.11), top=(16.05, 6.12))
key(
    "key_on",
    "ON key: FX ON, MIC ON 1 and 2",
    **ON,
    h=r_(
        1.47,
        "rear drawing, key seen from the side; the lit word on the three-quarter render lies at 2.1, the key edge there fits 1.0 to 1.5",
        0.3,
    ),
    side=hr(0.95),
    style="legend unlit",
    refs=[
        ut("nested outlines of the FX ON key", 6, 51, 28, 62),
        pic("FX", "FX ON at 12.9 px per mm", 6, 51, 28, 62),
        pic("MIC", "both MIC ON keys at 12.7 px per mm", 299, 51, 348, 62),
        qr("keys from behind", 5, 54, 30, 60),
        ("REAL_FR", "real MIC ON keys, off"),
        ("U10", "what it does"),
    ],
    light=FXBLUE,
    where="the word ON: light blue on FX ON, white on MIC ON",
    detail=[
        "Same moulding as VIEW, SHIFT and the channel CUE keys, other print.",
        "FX ON lights light blue on the final top render and on the three-quarter render, cyan (#00eaff) on the older close-up; both MIC ON keys light white.",
    ],
    look=dict(legend_color=FXBLUE),
    maker_part="PT1110625665",
)
key(
    "key_assign",
    "ASSIGN key 1 and 2",
    (12.8, 8.77),
    (11.65, 7.66),
    (10.6, 6.6),
    hr(1.69),
    hr(1.26),
    "legend unlit",
    [
        ut("nested outlines", 91, 22, 108, 51),
        pic("TOP", "both keys lit", 91, 22, 108, 51),
        ("UPPER", "both keys straight on"),
        ("HERO", "both keys at an angle"),
        ("REAL_REAR", "the real keys, off"),
        ("U10", "what they do"),
    ],
    light=FXBLUE,
    where="the figure 1 or 2",
    look=dict(legend_color=FXBLUE),
)
key(
    "key_sync",
    "SYNC key",
    (12.91, 8.72),
    (11.65, 7.7),
    (10.76, 6.62),
    photo(1.5, "HERO", "solved camera: the lit word lies 1.50 above the plate", 0.2),
    est(1.05, "as the keys of the same size", 0.3),
    "legend unlit",
    [
        ut("nested outlines", 103, 159, 119, 171),
        pic("TOP", "both keys lit", 103, 159, 119, 171),
        ("HERO", "both keys at an angle"),
        ("REAL_FL", "the real key, off"),
        ("SP_SYNC", "the spare part itself"),
        ("U9", "what it does"),
    ],
    light=GREEN,
    where="the word SYNC",
    maker_part="PT1110619546",
)
key(
    "key_mode",
    "Pad mode key: HOT CUE, LOOP, ROLL, BANK",
    (17.82, 7.84),
    (16.94, 6.95),
    (16.05, 6.01),
    hf(2.0),
    hf(1.55),
    "legend unlit",
    [
        ut("nested outlines of four keys", 5, 121, 94, 133),
        pic("PADS", "four keys at 13.8 px per mm", 5, 121, 92, 133),
        KEYS_F,
        ("HERO", "keys at an angle"),
        ("REAL_FL", "the real keys, off"),
        ("U8", "what they do"),
    ],
    light=CYAN,
    where="the word; BANK also its frame",
    off="Off, the words stay readable: slate grey (about #6d7078) on the black key; BANK also shows its frame.",
    finish=SOFT,
    radii=(1.43, 0.99, 0.55),
    look=dict(legend_color=CYAN),
    detail=[
        "The four words have their own lit colours on the final top render: HOT CUE cyan, LOOP green, ROLL cyan, BANK white with a white frame round the word. On the three-quarter render HOT CUE is blue and LOOP and ROLL are white: the colour follows the chosen mode."
    ],
)
key(
    "key_bend",
    "PITCH BEND key, minus and plus",
    (12.8, 8.83),
    (11.64, 7.61),
    (10.7, 6.7),
    hf(1.53),
    hf(1.02),
    "legend unlit",
    [
        ut("nested outlines of both keys", 91, 250, 125, 262),
        pic("TOP", "both keys", 91, 250, 125, 262),
        KEYS_F,
        ("HERO", "keys at an angle"),
        ("REAL_FR", "the real keys, off"),
        ("SP_BEND", "the spare part itself"),
        ("U9", "what they do"),
    ],
    light="#eef0f2",
    where="the minus or plus sign",
    maker_part="PT1110628717",
)
key(
    "key_cue_channel",
    "Channel CUE key (headphones)",
    (18.26, 8.16),
    (17.15, 7.12),
    (16.05, 6.12),
    hf(1.53),
    hf(1.02),
    "legend unlit",
    [
        ut("nested outlines", 142, 160, 163, 170),
        pic("MIX", "key at 5.9 px per mm", 142, 160, 163, 170),
        KEYS_F,
        ("HERO", "keys at an angle"),
        ("REAL_FL", "the real keys, off"),
        ("U8", "what it does"),
    ],
    light="#eef0f2",
    where="the word CUE",
    detail=["Same moulding as the ON, VIEW and SHIFT keys, other print."],
)
key(
    "key_view",
    "VIEW key",
    (18.26, 8.22),
    (17.15, 7.12),
    (16.05, 6.23),
    hf(1.53),
    hf(1.02),
    "legend unlit",
    [
        ut("nested outlines", 195, 168, 216, 179),
        pic("MIX", "key at 5.9 px per mm", 195, 168, 216, 179),
        ("HERO", "key at an angle"),
        ("REAL_FL", "the real key, off"),
        ("SP_VIEW", "the spare part itself"),
        ("U8", "what it does"),
    ],
    light="#eef0f2",
    where="the word VIEW",
    maker_part="PT1110625667",
)
key(
    "key_shift",
    "SHIFT key",
    (18.26, 8.22),
    (17.15, 7.12),
    (16.05, 6.1),
    hf(1.53),
    hf(1.02),
    "legend unlit",
    [
        ut("nested outlines and the printed frame", 195, 187, 216, 198),
        pic("MIX", "key at 5.9 px per mm", 195, 187, 216, 198),
        ("HERO", "key at an angle"),
        ("REAL_FL", "the real key, off"),
        ("U8", "what it does"),
    ],
    light="#eef0f2",
    where="the word SHIFT and the frame round it",
    detail=["A white frame 13.9 x 4.4 mm, 0.6 mm thick, runs round the word on the top."],
)
key(
    "pad",
    "Performance pad",
    (17.82, 17.82),
    (16.94, 16.94),
    (16.05, 16.0),
    hf(2.05),
    hf(1.6),
    "unlit light_bar",
    [
        ut("nested outlines of four pads", 5, 135, 94, 155),
        pic("PADS", "four pads at 13.8 px per mm", 5, 135, 92, 156),
        qf("pads from the side", 5, 54, 94, 62),
        ("HERO", "pads at an angle"),
        ("REAL_FL", "the real pads, off"),
        ("REVIEW", "the pads are rubber-based, the other keys hard plastic"),
        ("U8", "what they do"),
    ],
    light="#7e00ff",
    where="only the bar 12.7 x 0.7 mm near the rear edge",
    radii=(1.4, 0.99, 0.55),
    kind="pad",
    colour="#1a1b1c",
    finish=SOFT,
    material="rubber-like, one translucent slit",
    look=dict(type="performance_pad", photo_color="#7e00ff", light_bar=dict(w=12.7, d=0.7, dy=-5.98)),
    dims=dict(
        light_bar_w=u(12.69, "F1168", 0.15),
        light_bar_d=photo(0.7, "PADS", "13.8 px per mm", 0.1),
        light_bar_from_pad_centre=photo(5.98, "PADS", "toward the rear", 0.1),
    ),
    detail=[
        "Only a thin bar lights, 12.7 x 0.7 mm, 2.6 mm from the rear edge of the pad; it takes any colour (the maker picture shows purple, cyan, purple, cyan)."
    ],
    off="Off, the bar shows as a thin slate grey line (about #636468) on the matt black pad.",
)


def transport(id, name, light, word, refs, part):
    key(
        id,
        name,
        (29.84, 18.81),
        (28.96, 17.92),
        (27.52, 16.48),
        hf(2.05),
        hf(1.53),
        "framed",
        refs,
        light=light,
        where=f"the rim round the key and {word}",
        radii=(1.43, 1.0, 0.47),
        maker_part=part,
        colour="#17181a",
        finish="black printed top in a translucent grey rim",
        material="hard translucent plastic with a black printed top",
        off="Off, the thick rim is a milky light grey (about #a2a6aa), the sign on the top light grey (about #b5b7ba), and the black top shows fine spun lines with a bright fan highlight, as on the photos of the real unit.",
        dims=dict(
            print_field_w=u(26.4, "black field on the top, F3902 and F3706", 0.2),
            print_field_d=u(15.3, "black field on the top, F3900 and F3708", 0.2),
            lit_rim_w=u(1.28, "foot of the key to the black field", 0.15),
            side_w=f_(28.6, "F745 to F747: upright side seen from the front", 0.15),
            rim_edge_line_w=u(28.4, "F3717: line on the rim where its rounding starts", 0.15),
            rim_edge_line_d=u(17.6, "F3718: line on the rim where its rounding starts", 0.15),
            frame_outer_w=u(33.76, "raised frame round the key"),
            frame_outer_d=u(22.61, "raised frame round the key"),
            frame_h=f_(0.14, "low step beside the key", 0.1),
            frame_corner_r=u(3.25, "where the frame lines end", 0.2),
        ),
        look=dict(bezel=dict(w=33.76, d=22.61, color="#1d1e20")),
        detail=[
            "The whole edge of the key glows: a milky rim that rises almost upright from the foot (28.96 x 17.92) to an edge line (28.4 x 17.6) and rounds off to the flat top; the black field 26.4 x 15.3 mm lies on the top.",
            "A dark gap of 0.45 mm runs round the key; the photos of the real unit and the three-quarter render show it. On the straight-on render the glow fills the gap, so the lit band looks 2.0 mm wide there.",
            "Round the opening lies a black frame 33.8 x 22.6 mm that stands only 0.14 mm proud, with a thin dark line round its outer edge. It has the same rough grain as the frame between the plates, so it is probably the moulded cover itself that shows through a wider opening of the deck plate.",
        ],
        build=["Put a black print field on the top and leave the rim open.", "Add the flat frame round the opening."],
    )


T_REFS = lambda x0, x1: [
    ut("nested outlines and the frame", x0, 243, x1, 269),
    pic("TOP", "both decks lit", x0, 243, x1, 269),
    qf("key from the side", x0, 54, x1, 62),
    ("HERO", "lit key at an angle"),
    ("REAL_FR", "the real key, off: grey rim"),
    ("FORUM", "owners take these keys out"),
]
transport("key_cue", "CUE key", "#f2f4f6", "the word CUE", T_REFS(11, 48), "NP311DAM12")
transport("key_play", "PLAY / PAUSE key", "#0cff7a", "the play / pause sign", T_REFS(52, 88), "NP311DAM11")
CUT = "cut away in a quarter circle of 17.2 mm round the browse knob"
for id, name, wide, outline, part_refs in (
    (
        "key_back",
        "BACK key, rear left of the browse knob",
        22.29,
        [
            [10.7, -8.94],
            [-10.22, -8.94],
            [-10.88, -8.65],
            [-11.14, -7.95],
            [-11.14, 8.39],
            [-10.7, 8.94],
            [-3.85, 8.94],
            [-3.42, 8.5],
            [-2.96, 6.52],
            [-2.54, 5.27],
            [-1.92, 3.84],
            [-1.07, 2.3],
            [0.05, 0.72],
            [1.46, -0.87],
            [3.2, -2.34],
            [5.31, -3.69],
            [7.82, -4.8],
            [10.9, -5.72],
            [11.14, -6.13],
            [11.14, -8.47],
        ],
        "F2443",
    ),
    (
        "key_fwd",
        "FWD key, rear right of the browse knob",
        22.34,
        [
            [10.23, -8.94],
            [-10.72, -8.93],
            [-11.17, -8.4],
            [-11.16, -6.13],
            [-10.74, -5.63],
            [-7.77, -4.8],
            [-5.26, -3.69],
            [-3.14, -2.34],
            [-1.4, -0.87],
            [0.01, 0.72],
            [1.12, 2.3],
            [1.97, 3.84],
            [3.03, 6.52],
            [3.5, 8.5],
            [3.85, 8.88],
            [10.82, 8.92],
            [11.17, 8.39],
            [11.17, -7.95],
            [10.93, -8.65],
        ],
        "F2449",
    ),
    (
        "key_load_1",
        "LOAD key for deck 1, front left of the browse knob",
        22.29,
        [
            [10.76, 5.65],
            [7.82, 4.8],
            [5.31, 3.67],
            [3.2, 2.33],
            [1.46, 0.84],
            [0.05, -0.73],
            [-1.07, -2.32],
            [-1.92, -3.86],
            [-2.96, -6.51],
            [-3.42, -8.47],
            [-3.83, -8.9],
            [-10.7, -8.91],
            [-11.14, -8.43],
            [-11.14, 7.86],
            [-10.77, 8.7],
            [-10.22, 8.9],
            [10.8, 8.89],
            [11.14, 8.44],
            [11.14, 6.07],
        ],
        "F2424",
    ),
    (
        "key_load_2",
        "LOAD key for deck 2, front right of the browse knob",
        22.29,
        [
            [10.65, -8.91],
            [3.91, -8.91],
            [3.48, -8.47],
            [3.02, -6.51],
            [2.6, -5.28],
            [1.98, -3.86],
            [1.12, -2.32],
            [0.01, -0.73],
            [-1.4, 0.84],
            [-3.14, 2.33],
            [-5.25, 3.67],
            [-7.76, 4.8],
            [-10.92, 5.77],
            [-11.14, 6.15],
            [-11.14, 8.39],
            [-10.64, 8.9],
            [10.28, 8.9],
            [10.79, 8.7],
            [11.14, 7.86],
            [11.14, -8.45],
        ],
        "F2434",
    ),
):
    P.part(
        id,
        name,
        "button",
        dict(w=u(wide, part_refs, 0.15), d=T[part_refs].h, h=hf(2.49), corner_r=u(0.95, "outer corner", 0.2)),
        dims=dict(
            side_h=hf(2.0),
            top_bevel=hf(0.49),
            cut_circle_r=u(17.2, "quarter circle round the browse knob", 0.2),
            gap_to_next_key_x=u(5.4, "between the left and the right pair"),
            gap_to_next_key_y=u(5.4, "between the rear and the front pair"),
        ),
        look=dict(
            type="button",
            style="legend unlit",
            shape="quadrant_key",
            cap_color="#1b1c1e",
            cut_circle=dict(x=205.5, y=142.78, r=17.2),
            plan_outline_xy=outline,
            legend_color="#8d919b",
        ),
        material="hard plastic (est) with a soft matt skin",
        colour="#1b1c1e",
        finish="matt black with a soft, rubber-like skin; slate grey legend, not lit",
        motion=dict(kind="press", axis="z", travel_mm=TRAVEL),
        detail=[
            "Rectangle with the corner toward the browse knob " + CUT + ".",
            "Plan outline, mm from the centre of its box (right, toward the player): "
            + "; ".join(f"{a:g}, {b:g}" for a, b in outline)
            + ".",
            "The four keys stand on a low grainy black cross; its strips show 5.4 mm wide between them.",
            "On the photos of the real unit the legend is a clearly readable slate grey: about 60 % as bright as the white print beside it.",
        ],
        refs=[
            ut(f"plan outline, {part_refs}", 178, 119, 233, 166),
            pic("MIX", "all four keys at 5.9 px per mm", 178, 119, 233, 166),
            ("GP_SCREEN", "the same four keys on a real Prime Go+"),
            ("REAL_FL", "the real keys at an angle"),
            ("HERO", "keys at an angle"),
            ("U8" if "load" not in id else "UT", "call-out"),
        ],
        build=["Extrude the plan outline to side_h, round the upper edge 0.5 mm.", "Print the legend in grey."],
        unknown=["spare part number"],
    )
P.part(
    "key_cross",
    "Grainy cross under the four corner keys",
    "panel",
    dict(
        w=u(51.14, "F2838 to F2842", 0.2),
        d=u(42.09, "F2844 to F2840", 0.2),
        h=est(0.3, "lies about level with the plate", 0.3),
        corner_r=u(1.5, "where the outline lines end", 0.3),
    ),
    dims=dict(
        strip_w=u(5.4, "gap between the keys", 0.2), hole_dia=u(27.4, "the light ring of the browse knob stands in it", 0.2)
    ),
    look=dict(type="plate"),
    material="moulded plastic (est ABS)",
    colour="#121314",
    finish="rough grain",
    detail=[
        "Fills the whole opening round the browse knob; the four keys stand in it. Its grain is the same as that of the frame between the plates, so it is probably the moulded cover itself that shows through an opening of the mixer plate."
    ],
    refs=[
        pic("MIX", "grainy strips between the keys", 178, 119, 233, 166),
        ut("outer edge and strips", 178, 119, 233, 166),
        ("GP_SCREEN", "the same piece on a real Prime Go+"),
    ],
    build=["Rounded rectangle with four key openings and the ring opening."],
    unknown=["depth under the plate"],
)


def round_key(id, name, dia, hole, h, side, light, where, style, refs, detail=(), **kw):
    P.part(
        id,
        name,
        "button",
        dict(dia=dia, h=h),
        dims=dict(dict(opening_dia=hole, side_h=side, top_bevel=h - side), **kw.pop("dims", {})),
        look=dict(
            dict(type="button", style=style, cap_color="#1b1c1e", hole_dia=plain(hole)), **({"light": light} if light else {})
        ),
        material="hard plastic, translucent under black paint, laser-cut legend",
        colour="#1b1c1e",
        finish="satin black",
        motion=dict(kind="press", axis="z", travel_mm=TRAVEL),
        refs=refs,
        detail=list(detail) + ([OFF] if light else []),
        light=dict(colour=light, where=where) if light else None,
        build=["Low cylinder; round the upper edge from side_h on.", "Cut the round opening, keep the gap dark."],
        **kw,
    )


round_key(
    "key_sweep",
    "SWEEP FX key A and B",
    T["F9821"].dia,
    T["F9824"].dia,
    hf(1.44),
    hf(0.87),
    GREEN,
    "the letter",
    "round_icon",
    [
        ut("three circles", 137, 144, 169, 155),
        pic("MIX", "keys at 5.9 px per mm", 137, 144, 169, 155),
        KEYS_F,
        ("HERO", "keys at an angle"),
        ("REAL_FL", "the real keys, off"),
        ("U8", "what they do"),
    ],
    ["The final unit is marked A and B; pre-production pictures show 1 and 2."],
    dims=dict(top_dia=u(6.95, "F9820", 0.15)),
)
round_key(
    "key_vinyl",
    "VINYL key",
    T["F4572"].dia,
    T["F7033"].dia,
    hf(1.61),
    hf(1.09),
    BLUE,
    "a ring on the top",
    "round_icon",
    [
        ut("circles", 82, 227, 94, 239),
        pic("TOP", "both keys lit", 82, 227, 94, 239),
        KEYS_F,
        ("HERO", "lit ring at an angle"),
        ("REAL_FR", "the real key, off"),
        ("U9", "what it does"),
    ],
    [
        "A blue ring, 5.0 mm outside and 3.4 mm inside, lights in the middle of the top; on the three-quarter render it lies about 0.3 mm lower than the rim, so the top may be slightly dished."
    ],
    dims=dict(
        top_dia=u(6.95, "F4571", 0.15),
        lit_ring_outer_dia=photo(5.0, "TOP", "blue ring", 0.5),
        lit_ring_inner_dia=photo(3.4, "TOP", "blue ring", 0.5),
    ),
)
round_key(
    "key_eject",
    "EJECT key",
    T["F15093"].dia,
    T["F15069"].dia,
    hr(1.98),
    hr(1.4),
    None,
    None,
    "round_icon rubber",
    [
        ut("circles", 383, 5, 401, 23),
        pic("TOP", "key straight on", 383, 5, 401, 23),
        ("UPPER", "key straight on"),
        qr("key from behind", 383, 54, 401, 60),
        ("REAL_FR", "the real key at the rear right corner"),
        ("U10", "what it does"),
    ],
    ["The top is a shallow dish 10 mm wide in a flat rim; the white eject sign is printed in the dish.", "Not lit."],
    dims=dict(
        top_dia=u(12.58, "F15090", 0.15), dish_dia=T["F15066"].dia, dish_depth=est(0.5, "soft round shading on the render", 0.3)
    ),
)


# ==== faders, jog, meters, lights ============================================================================================
def both_sides(half):
    """a closed outline from half widths given bottom to top"""
    return [[-a, z] for a, z in half] + [[a, z] for a, z in reversed(half)]


CAPW = [
    [10.02, 1.39],
    [9.96, 3.2],
    [9.86, 6.4],
    [9.76, 9.6],
    [9.64, 12.8],
    [9.56, 15.2],
    [9.54, 15.66],
    [9.49, 15.86],
    [9.34, 16.06],
    [9.05, 16.26],
    [8.7, 16.36],
]
CAPN = [
    [4.5, 3.0],
    [4.38, 4.0],
    [4.19, 5.6],
    [4.0, 7.2],
    [3.82, 8.8],
    [3.63, 10.4],
    [3.44, 12.0],
    [3.26, 13.6],
    [3.07, 15.2],
    [2.88, 16.8],
    [2.74, 17.66],
    [2.56, 17.86],
    [2.35, 17.96],
    [2.1, 18.0],
]
lift = lambda half, dz: both_sides([[a, round(z + dz, 2)] for a, z in half])
XLIFT = 18.0 - 16.36  # the crossfader cap rides this much higher than the channel caps
CAP_LOOK = lambda h: dict(
    cap=dict(
        w=u(20.08, "long side in the plan and in the front drawing", 0.15),
        d=u(9.0, "short side in the plan and in the front drawing", 0.15),
        h=h,
        color="#1a1b1c",
        finish="satin",
        line=True,
        line_color="#f0f1f2",
    )
)
CAP_DETAIL = [
    "A wedge: 20.0 x 9.0 mm at the foot, 17.4 x 4.2 mm on the flat top; the long sides lean in 7 degrees, the ends hardly.",
    "A white line 1.25 mm wide runs lengthwise over the middle of the top and down both short ends to the foot; it lies in a fine groove between the two black halves.",
    "Upper edges are rounded with about 0.7 mm.",
]
CAP_BUILD = [
    "Intersect the two outlines (wide pulled along the depth, narrow along the width).",
    "Round the upright and the upper edges 0.7 mm.",
    "White line 1.25 mm wide lengthwise over the top and down both short ends.",
]
cap_dims = lambda base: dict(
    base_above_panel=base,
    cap_body_h=f_(15.0, "foot to top on the front drawing", 0.15),
    top_w=f_(17.4, "flat top, wide outline", 0.3),
    top_d=f_(4.2, "flat top, narrow outline", 0.3),
    line_w=photo(1.25, "MIX+TOP", "white line from above", 0.15),
    stem_w=f_(1.24, "metal tongue under the cap, across the slot", 0.15),
    stem_along_slot=f_(4.0, "F2144 to F2147: the same tongue seen along the slot of the crossfader", 0.2),
)
P.part(
    "fader_cap",
    "Channel fader cap",
    "fader_cap",
    CAP_LOOK(hf(16.36, "front drawing, wide outline")),
    look=dict(type="channel_fader"),
    dims=cap_dims(hf(1.39, "front drawing, foot of the cap")),
    profile=dict(kind="two outlines", wide=lift(CAPW, 0), narrow=lift(CAPN, -XLIFT), c="drw", src="QF", tol=0.15),
    material="hard plastic",
    colour="#1a1b1c",
    finish="satin black, white line",
    detail=CAP_DETAIL,
    motion=dict(kind="slide", axis="y", travel_mm=u(45.1, "scale from first to last line", 0.3)),
    maker_part="PT1110671101",
    mount="push fit on the fader stem",
    refs=[
        qf("wide side of both channel caps", 138, 54, 274, 74),
        ut("plan of the cap", 138, 200, 167, 221),
        pic("MIX", "three caps from above at 5.9 px per mm", 138, 180, 272, 268),
        ("HERO", "three caps at an angle"),
        ("REAL_FL", "the real caps"),
        ("SP_FADER", "the spare part itself"),
    ],
    build=CAP_BUILD,
    unknown=["side angle of the ends below 1.4 mm"],
)
P.part(
    "crossfader_cap",
    "Crossfader cap",
    "fader_cap",
    CAP_LOOK(hf(18.0, "front drawing, narrow outline")),
    look=dict(type="crossfader"),
    dims=cap_dims(hf(3.0, "front drawing, foot of the cap")),
    profile=dict(kind="two outlines", wide=lift(CAPW, XLIFT), narrow=lift(CAPN, 0), c="drw", src="QF", tol=0.15),
    material="hard plastic",
    colour="#1a1b1c",
    finish="satin black, white line",
    detail=CAP_DETAIL + ["The same cap as on the channel faders, turned by 90 degrees; it rides 1.6 mm higher."],
    motion=dict(kind="slide", axis="x", travel_mm=u(45.0, "scale from first to last line", 0.3)),
    mount="push fit on the fader stem",
    same_as="fader_cap",
    refs=[
        qf("narrow side of the crossfader cap", 195, 54, 216, 76),
        ut("plan and slot", 178, 243, 233, 269),
        pic("MIX", "cap from above", 178, 243, 233, 269),
        ("HERO", "cap at an angle"),
        ("REAL_FL", "the real cap"),
        ("SP_XF", "the fader under it"),
    ],
    build=CAP_BUILD,
)
PCAP = [[8.53, 0], [8.48, 2.0], [8.4, 4.0], [8.3, 6.5], [8.21, 9.0], [8.13, 11.0], [8.13, 11.4], [7.8, 11.9]]
P.part(
    "pitch_cap",
    "Pitch fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=f_(17.06, "front drawing, foot of the cap", 0.2),
            d=photo(9.0, "TOP", "seen from above", 0.8),
            h=f_(11.9, "front drawing, upper corners", 0.2),
            color="#1a1b1c",
            finish="satin",
            line=True,
            line_color="#f0f1f2",
        )
    ),
    look=dict(type="pitch_fader"),
    dims=dict(
        top_w=f_(16.2, "front drawing", 0.3),
        top_dip=f_(0.5, "the top edge sags from 11.9 at the ends to 11.4 in the middle", 0.15),
        line_w=photo(1.3, "TOP", "white line from above", 0.2),
        top_d=photo(4.5, "TOP", "light ridge seen from above", 0.8),
    ),
    profile=dict(
        kind="outline_xz",
        what="cap seen from the front, x from its centre, height above the panel",
        pts=[[-a, z] for a, z in PCAP] + [[0, 11.4]] + [[a, z] for a, z in reversed(PCAP)],
        c="drw",
        src="QF",
        tol=0.2,
    ),
    material="hard plastic",
    colour="#1a1b1c",
    finish="satin black, white line",
    detail=[
        "Lower and narrower than the channel caps; it stands in the sunk field, so its foot lies below the plate.",
        "The top is hollow for the finger: 11.9 mm high at both ends, 11.4 in the middle; from above the long faces are hollow as well (5.7 mm deep at the ends of the top, 4.8 in the middle).",
        "A white line runs lengthwise over the middle of the top and down both short ends.",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=u(45.3, "scale from first to last line", 0.3), detent="clicks at the centre"),
    mount="push fit on the fader stem",
    refs=[
        qf("front outline of both caps", 98, 54, 124, 70),
        pic("TOP", "both caps from above", 98, 178, 124, 243),
        ut("sunk field with slot and scale", 98, 178, 124, 243),
        ("HERO", "caps at an angle"),
        ("REAL_FR", "the real cap in its sunk field"),
        ("REVIEW", "the fader clicks at the centre"),
    ],
    build=[
        "Wedge from the front outline; 9 mm deep at the foot, about 4.5 mm at the top.",
        "Hollow the top 0.5 mm along the width and both long faces 0.45 mm.",
        "White line 1.3 mm wide.",
    ],
    unknown=["exact side outline", "spare part number"],
)
P.part(
    "pitch_field",
    "Sunk field of the pitch fader",
    "fader_slot",
    dict(w=u(18.6, "floor, x 101.7 to 120.3", 0.3), d=u(57.3, "floor, y 181.8 to 239.1", 0.3), h=est(1.0, "floor sheet", 0.4)),
    dims=dict(
        opening_w=u(21.05, "outer edge, x 100.45 to 121.5", 0.3),
        opening_d=u(60.0, "outer edge, y 180.4 to 240.4", 0.3),
        opening_corner_r=u(2.0, "corner", 0.4),
        field_depth=est(1.5, "the wall of the field shows about this high on the photos of the real unit", 0.7),
        rim_h=f_(0.11, "low rim over the front drawing", 0.05),
        slot_w=photo(2.85, "TOP", "black slot, x 109.56 to 112.44", 0.2),
        slot_len=photo(51.5, "TOP+TOPOLD", "black slot, y 184.5 to 236.0", 0.3),
    ),
    look=dict(type="plate"),
    material="moulded plastic (est ABS)",
    colour="#2a2c2e",
    finish="grey, fine rough grain",
    detail=[
        "The scale lines are printed on this floor on both sides of the slot.",
        "Its upper edge slopes from the plate down to the floor.",
    ],
    refs=[
        ut("edges, slot and scale", 98, 178, 124, 243),
        pic("TOP", "grey floor with the white scale", 98, 178, 124, 243),
        ("HERO", "sunk field at an angle"),
        ("REAL_FL", "sunk field on a real unit"),
        ("REAL_FR", "sunk field on a real unit"),
    ],
    build=["Rounded pocket with sloped walls.", "Cut the slot 2.85 x 51.5 mm through the floor."],
    unknown=["exact depth"],
)
JOG = [
    [39.6, 0],
    [38.47, 0.22],
    [37.77, 0.42],
    [37.54, 0.62],
    [37.14, 0.82],
    [36.99, 1.0],
    [36.77, 1.2],
    [36.66, 1.4],
    [36.49, 1.6],
    [36.38, 1.8],
    [36.31, 2.0],
    [36.15, 2.2],
    [36.1, 2.4],
    [36.04, 2.8],
    [35.99, 3.2],
    [35.97, 4.0],
    [35.94, 5.0],
    [35.92, 6.2],
    [35.85, 6.4],
    [35.78, 6.6],
    [35.45, 6.8],
    [35.13, 7.02],
    [33.6, 7.02],
    [0, 6.8],
]
P.part(
    "jog_rim",
    "Jog wheel, toothed rim",
    "jog",
    dict(
        dia=u(79.3, "F7028", 0.15),
        top_dia=u(69.9, "F4615", 0.15),
        h=hf(7.02, "front drawing, silhouette of both jogs"),
        recess_dia=T["F7086"].w,
    ),
    look=dict(
        type="jog_wheel", style="jog_compact knurled", top_finish="metal", top_color="#3a3c3f", rim_color="#1a1b1c", rim_ribs=160
    ),
    dims=dict(
        opening_dia=u(80.5, "F7086: well in the plate", 0.15),
        rib_count=u(160, "one cut each 2.25 degrees, checked with their pitch", 0),
        rib_pitch_deg=u(2.25, "cuts", 0.01),
        rib_cut_w=u(0.5, "cut", 0.15),
        rib_tooth_w=u(0.95, "tooth", 0.15),
        rib_top_z=photo(6.4, "Z_FRONT+REAL_FL+Z_JOG", "the cuts begin at the rounded shoulder", 0.3),
        rib_cut_depth=est(0.4, "the cuts read as clear dark lines on every close-up; the depth can not be seen", 0.2),
        rib_inner_radius=u(35.9, "inner end of the cuts", 0.2),
        rib_outer_radius=u(39.5, "outer end of the cuts", 0.2),
        first_cut_deg=u(0, "at 12 o'clock", 0.3),
        side_radius=hf(35.95, "upright side over the teeth"),
        top_edge_radius=hf(35.13, "silhouette"),
    ),
    profile=dict(kind="revolve", rz=JOG, base="top face", c="drw", src="QF", tol=0.2),
    material="hard plastic",
    colour="#1a1b1c",
    finish="satin black, teeth slightly glossier",
    detail=[
        "160 fine teeth run down the whole side: thin cuts begin at the rounded shoulder (6.4 mm up), go straight down the upright wall and sweep outward over the hollow foot to a radius of 39.5 mm.",
        "A flat black ring 1.4 mm wide on the top frames the metal plate.",
        "It turns in a round well 80.5 mm wide with 0.6 mm of dark gap.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, note="touch sensitive plate, does not press down"),
    refs=[
        qf("side view of both jogs", 8, 54, 92, 65),
        ut("plan with 160 teeth", 8, 157, 92, 240),
        pic("TOP", "both jogs from above", 8, 157, 92, 240),
        ("HERO", "both jogs at an angle"),
        ("REAL_FL", "the real jog: teeth from the shoulder down to the foot"),
        ("Z_JOG", "the same jog on a real Prime Go+ at 13 px per mm"),
        ("Z_FRONT", "the same jog from the front at 21 px per mm"),
        ("SP_RIM", "the spare part itself"),
        ("U9", "what it does"),
    ],
    maker_part="PT11107104",
    build=[
        "Revolve the profile.",
        "Cut 160 grooves 0.5 mm wide from the shoulder down the wall and out over the foot, first one at 12 o'clock.",
        "Let the metal plate into the top.",
        "Round well 80.5 mm in the deck plate.",
    ],
    unknown=["depth of the grooves", "depth of the well"],
)
P.part(
    "jog_plate",
    "Jog wheel, metal top plate",
    "jog",
    dict(dia=u(67.1, "F4614", 0.15), h=est(0.8, "thin plate let into the rim", 0.4)),
    dims=dict(edge_chamfer=est(0.2, "bright line round the plate on the render", 0.15)),
    look=dict(type="jog_plate"),
    material="metal-look plate (est aluminium), touch sensitive",
    colour="#3a3c3f",
    finish="spun: circular hairlines with bright fan highlights, dark grey",
    detail=[
        "No print and no display.",
        "The short line in the middle and the red tab on the shop photos belong to a protective film.",
    ],
    refs=[
        ut("plate and ring circles", 14, 163, 86, 234),
        pic("TOP", "spun plates from above", 14, 163, 86, 234),
        ("HERO", "plates at an angle with fan highlights"),
        ("REAL_FR", "the real plate under its film"),
        ("SP_PLATE", "the spare part itself"),
    ],
    maker_part="NP311DAM76",
    build=["Flat disc, anisotropic round finish.", "Fine bright chamfer at the edge."],
    unknown=["thickness"],
)
P.part(
    "meter_window",
    "Master level meter, one column",
    "lens",
    dict(
        w=photo(5.2, "MIX", "inner edge of the dark gap at 5.9 px per mm", 0.2),
        d=photo(37.5, "MIX", "inner edge of the dark gap at 5.9 px per mm", 0.3),
        h=hf(0.14, "low step on the front drawing"),
        corner_r=photo(0.3, "MIX+USED_METER", "corners of the strip", 0.2),
    ),
    look=dict(type="led_meter", style="matt strip"),
    dims=dict(
        opening_w=photo(5.9, "MIX", "outer edge of the dark gap at 5.9 px per mm", 0.2),
        opening_d=photo(38.2, "MIX", "outer edge of the dark gap at 5.9 px per mm", 0.3),
        opening_corner_r=photo(0.5, "MIX+USED_METER", "corners of the gap", 0.3),
        led_w=T["F2864"].w,
        led_d=T["F2864"].h,
        led_pitch=u(7.0, "five bars", 0.05),
        led_count=u(5, "counted", 0),
        leds_below_window_top=est(0.1, "the bars look level with the window", 0.1),
        column_gap=u(12.96, "x 199.02 to 211.98", 0.1),
    ),
    light=dict(
        colour="from the rear: blue, white, green, green, green", count=5, off="light grey bars (#a9abab), clearly visible"
    ),
    material="black plastic strip with five translucent bars",
    colour="#17181a",
    finish="matt, the same tone as the plate round it",
    detail=[
        "Five upright bars 2.1 x 5.0 mm: PEAK blue, 0 white, -6, -10 and -20 green.",
        "Off, the bars are a light grey that stands out clearly, and the strip has the tone of the plate; a dark gap 0.35 mm wide with rounded corners runs round it (used unit close up).",
    ],
    refs=[
        ut("bars of both columns, F2864 and nine more", 187, 202, 224, 243),
        pic("MIX", "lit bars and scale", 187, 198, 224, 243),
        ("HERO", "lit meter at an angle"),
        ("REAL_FL", "the real meter, off"),
        ("U8", "what it shows"),
    ],
    build=["Thin dark strip, almost level with the plate.", "Five emissive bars under it."],
)
P.part(
    "mic_led",
    "MIC peak light",
    "led",
    dict(dia=photo(2.5, "MIC", "12.7 px per mm", 0.1), h=est(0.3, "looks like a low dome", 0.3)),
    look=dict(type="lamp", style="round"),
    light=dict(colour="#00ff18", where="whole lens; green low, amber normal, red peak"),
    material="translucent plastic",
    colour="#b9bcbe",
    finish="satin, greyish white when off",
    refs=[
        pic("MIC", "both lights at 12.7 px per mm", 314, 24, 349, 32),
        pic("TOP", "both lights", 314, 24, 349, 32),
        ("UPPER", "both lights straight on"),
        ("U10", "its three colours"),
    ],
    build=["Low round lens."],
)
P.part(
    "battery_led",
    "Battery light",
    "led",
    dict(
        w=photo(6.4, "TOP", "battery sign", 0.3),
        d=photo(4.0, "TOP", "battery sign", 0.3),
        h=est(0.05, "a printed sign lit from below", 0.05),
    ),
    look=dict(type="led_meter", style="single_led"),
    light=dict(colour="#0bde13", where="a battery sign with a flash; solid green while it charges, off when full"),
    material="translucent window in the plate",
    colour="#1f2123",
    finish="level with the plate; off, it nearly disappears",
    refs=[
        pic("TOP", "lit battery sign", 94, 8, 105, 16),
        ("UPPER", "lit battery sign"),
        ("HERO", "lit battery sign"),
        ut("sign outline", 94, 8, 105, 16),
        ("U10", "what it shows"),
    ],
    build=["Emissive battery sign in the plate."],
)

# ==== sockets, front and rear ================================================================================================
P.part(
    "phones_635",
    "6.35 mm headphone jack",
    "socket",
    dict(dia=f_(8.74, "F3418: threaded bush", 0.15), protrude=photo(4.1, "TOP", "seen from above in front of the case", 0.3)),
    look=dict(type="socket", style="jack_6_35 hex"),
    dims=dict(
        washer_dia=F["F2039"].w,
        nut_across_flats=f_(12.0, "z 23.43 to 35.42", 0.15),
        nut_across_corners=f_(13.9, "six-sided nut", 0.3),
        hole_dia=F["F2041"].w,
        nut_h=est(2.0, "usual flat nut", 0.5),
        washer_h=est(0.8, "usual washer", 0.3),
    ),
    material="nickel-plated metal",
    colour="#a9abae",
    finish="bright nickel; dark inside",
    standard="jack_6_35_thread_rean_nrj6hf",
    detail=["Round washer 15.1 mm, six-sided nut 12.0 mm across flats, threaded bush 8.7 mm."],
    refs=[
        qf("washer, nut, bush and hole", 10, 19, 30, 40),
        ("HERO", "nut and thread at an angle"),
        ("TOP", "the jack from above, in front of the case"),
        ("REAL_FR", "the real jack"),
        ("GP_FRONT", "the same jack on a real Prime Go+"),
    ],
    build=["Washer, hex nut, threaded bush, dark 6.5 mm hole."],
)
P.part(
    "phones_35",
    "3.5 mm headphone jack",
    "socket",
    dict(dia=F["F3157"].w, protrude=est(0.3, "hardly stands out of the wall", 0.3)),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(hole_dia=F["F2015"].w, ring_outer_dia=f_(5.56, "F2014", 0.15)),
    material="metal bush",
    colour="#a9abae",
    finish="bright nickel; dark inside",
    standard="jack_3_5_thread_lumberg_1503_09",
    refs=[
        qf("ring and hole", 34, 20, 46, 31),
        ("HERO", "bright ring at an angle"),
        ("REAL_FR", "the real jack"),
        ("VDJ_FRONT", "straight on"),
    ],
    build=["Thin bright ring 6.4 mm, 3.4 mm dark hole."],
)
P.part(
    "sd_slot",
    "SD card slot",
    "socket",
    dict(
        w=f_(26.1, "inner opening, x 142.9 to 169.0", 0.3),
        hgt=f_(3.0, "inner opening, z 23.0 to 26.0", 0.3),
        recess=est(1.5, "card gate just behind the wall", 1),
    ),
    look=dict(type="socket", style="sd"),
    dims=dict(
        bevel_w=f_(29.0, "outer edge of the sloped mouth", 0.3),
        bevel_h=f_(6.0, "outer edge of the sloped mouth", 0.3),
        corner_r=f_(1.5, "corner of the mouth", 0.4),
    ),
    material="opening in the case wall",
    colour="#050506",
    finish="dark; the lower side of the mouth slopes and catches the light",
    standard="sd_card_slot",
    detail=["A mouth 29.0 x 6.0 mm slopes in to a slot 26.1 x 3.0 mm."],
    refs=[
        qf("mouth and slot", 138, 18, 174, 34),
        ("HERO", "slot at an angle"),
        ("REAL_FR", "the real slot"),
        ("VDJ_FRONT", "straight on"),
        ("GP_FRONT", "the same slot on a real Prime Go+"),
    ],
    build=["Rounded mouth with sloped walls, dark slot in it."],
)
P.part(
    "power_button",
    "Power button",
    "button",
    dict(
        dia=R["F3400"].w,
        protrude=photo(
            4.7,
            "TOPOLD+REAL_RL",
            "on the old straight-on picture from above it reaches 2.8 mm past the rear edge, and the sheet lies 1.45 behind that edge; a solved photo of a real black unit gives 5.1",
            0.6,
        ),
    ),
    look=dict(type="button", style="round_icon", cap_color="#7b7e82", hole_dia=10.54),
    dims=dict(opening_dia=R["F3628"].dia, top_dia=R["F3393"].w, top_bevel=r_(0.66, "F3400 to F3393", 0.15)),
    material="hard plastic",
    colour="#7b7e82",
    finish="silver-grey, satin, face with a shallow dish; dark power sign on it",
    motion=dict(kind="press", axis="y", travel_mm=est(1.0, "usual push button", 0.6)),
    refs=[
        qr("three circles", 26, 10, 40, 24),
        pic("REAR", "grey button with its sign", 26, 10, 40, 24),
        ("GP_REAR", "the same button on a real Prime Go+"),
        ("U11", "call-out"),
    ],
    build=["Short cylinder with a 0.7 mm bevel in a 10.5 mm hole.", "Print a plain power sign."],
)
P.part(
    "dc_jack",
    "Power input 19 V",
    "socket",
    dict(
        w=r_(8.99, "inner edge of the black housing", 0.2),
        hgt=r_(11.06, "inner edge of the black housing", 0.2),
        recess=est(0.5, "face just inside the sheet", 0.4),
    ),
    look=dict(type="socket", style="dc"),
    dims=dict(
        opening_w=r_(9.37, "F3556", 0.2),
        opening_h=r_(11.35, "F3556", 0.2),
        hole_dia=R["F3491"].dia,
        pin_dia=r_(1.98, "F3492", 0.2),
    ),
    material="black plastic housing, metal pin",
    colour="#0c0c0d",
    finish="satin",
    standard="dc_jack_pcb_5_5x2_5",
    refs=[
        qr("housing, hole and pin", 39, 9, 53, 25),
        pic("REAR", "jack straight on", 39, 9, 53, 25),
        ("GP_REAR", "the same jack on a real Prime Go+"),
        ("U11", "call-out"),
        ("USED_REAR_A", "the real jack close up: silver pin and spring in the round opening"),
        ("SP_PSU", "the adapter that fits it"),
    ],
    detail=["Pin and the contact spring in the lower half of the opening are bright silver on two real units."],
    build=[
        "Black rounded housing in its hole, 6.3 mm round opening 1.0 mm above the middle of the housing, bright centre pin, leaf spring at the bottom of the opening."
    ],
)
P.part(
    "rj45",
    "LINK Ethernet socket",
    "socket",
    dict(
        w=r_(15.1, "x 55.2 to 70.3", 0.3),
        hgt=r_(12.8, "z 12.1 to 24.9", 0.3),
        recess=est(0.3, "metal shell level with the sheet", 0.3),
    ),
    look=dict(type="socket", style="rj45"),
    dims=dict(
        opening_w=r_(11.86, "F3287", 0.2),
        opening_h=r_(10.2, "z 12.5 to 22.7", 0.3),
        led_w=R["F3276"].w,
        led_h=R["F3276"].h,
        contact_count=r_(8, "counted", 0),
    ),
    light=dict(
        colour="green (left seen from behind), yellow (right)",
        where="two small windows in the lower corners",
        off="dull green and dull yellow, as on the photos of real units",
    ),
    material="metal shell, black insert, gold contacts",
    colour="#a9abae shell, #101012 insert",
    finish="bright metal",
    standard="rj45_jack_bare",
    refs=[
        qr("shell, contacts and lights", 53, 10, 73, 27),
        pic("REAR", "socket straight on, green and yellow light", 53, 10, 73, 27),
        ("USED_REAR_A", "the real socket close up: bright shell all round, black inside"),
        ("REAL_REAR", "the real socket at an angle"),
        ("GP_REAR", "the Prime Go+ has no socket here: shows the difference"),
        ("U11", "call-out"),
    ],
    detail=["The bright shell forms a frame: 2 mm wide above the opening, 1 mm at both sides, a thin line below."],
    build=["Use the shared RJ45 socket, latch side down.", "Two emissive windows 3.0 x 2.0 mm in the lower corners."],
)
P.part(
    "usb_a",
    "USB A socket (USB MEDIA)",
    "socket",
    dict(w=r_(13.55, "F3561", 0.2), hgt=r_(6.15, "F3561", 0.2), recess=est(0.5, "shell just inside the sheet", 0.4)),
    look=dict(type="socket", style="usb_a"),
    dims=dict(
        inner_w=r_(12.4, "inside of the shell", 0.2),
        inner_h=r_(5.12, "inside of the shell", 0.2),
        tongue_h=r_(1.25, "F3271 to F3272", 0.2),
    ),
    material="metal shell, black tongue",
    colour="#a9abae shell, #0c0c0d tongue",
    finish="bright metal",
    standard="usb_a_receptacle",
    refs=[
        qr("shell and tongue", 74, 10, 92, 21),
        pic("REAR", "socket straight on", 74, 10, 92, 21),
        ("GP_REAR", "the same socket on a real Prime Go+"),
        ("REAL_REAR", "edge of the real socket"),
        ("USED_REAR_A", "the real socket close up, tongue with bright contacts"),
        ("U11", "call-out"),
    ],
    build=["Use the shared USB-A socket."],
)
P.part(
    "usb_b",
    "USB B socket",
    "socket",
    dict(w=r_(11.13, "F3562", 0.2), hgt=r_(9.8, "z 12.17 to 21.98", 0.2), recess=est(0.5, "shell just inside the sheet", 0.4)),
    look=dict(type="socket", style="usb_b orange"),
    dims=dict(
        inner_w=r_(9.23, "F3407", 0.2),
        inner_h=r_(8.71, "F3407", 0.2),
        tongue_w=r_(5.93, "F3410", 0.2),
        tongue_h=r_(3.73, "F3409", 0.2),
    ),
    material="metal shell, orange-red plastic inside",
    colour="#a9abae shell, #e0481c inside",
    finish="bright metal",
    standard="usb_b_receptacle",
    refs=[
        qr("shell and tongue", 93, 10, 109, 24),
        pic("REAR", "socket with the orange tongue", 93, 10, 109, 24),
        ("REAL_REAR", "the real socket: strong orange-red inside"),
        ("USED_REAR_A", "the real socket close up: tongue, back and side walls are all orange"),
        ("GP_REAR", "the same socket on a real Prime Go+"),
        ("U11", "call-out"),
    ],
    build=["Use the shared USB-B socket; everything inside the metal shell is orange-red plastic."],
)
P.part(
    "combo_jack",
    "MIC input, XLR and 6.35 mm combo",
    "socket",
    dict(
        dia=R["F3511"].w,
        protrude=photo(
            5.6,
            "TOPOLD+REAL_RL+REAL_REAR",
            "on the old straight-on picture from above it reaches 4.2 to 4.4 mm past the rear edge, and the sheet lies 1.45 behind that edge; two solved photos of real black units give 5.2 to 6.3",
            0.4,
        ),
    ),
    look=dict(type="socket", style="combo"),
    dims=dict(
        insert_dia=r_(15.7, "inner circle", 0.2),
        ring_h=photo(
            5.6,
            "TOPOLD+REAL_RL+REAL_REAR",
            "on the old straight-on picture from above it reaches 4.2 to 4.4 mm past the rear edge, and the sheet lies 1.45 behind that edge; two solved photos of real black units give 5.2 to 6.3",
            0.4,
        ),
    ),
    material="black plastic",
    colour="#1c1d1f",
    finish="satin black; insert a little greyer",
    standard="combo_neutrik_ncj6fi_ncj10fi",
    detail=[
        "Round collar 24.0 mm that stands 5.6 mm out, a notch with the release tab at its top, three XLR slots and a 6.35 mm hole in a clover shape.",
        "On the real unit the round insert lies about 1 mm behind the rim of the collar, a deep dark gap of 2 mm runs round it, and the top of the collar has a small slot near the wall, about 3 x 1.5 mm, in which a bright metal latch shows.",
        "Two gold contacts glint deep in the lower hole.",
    ],
    refs=[
        qr("collar and insert", 158, 10, 226, 43),
        pic("REAR", "both sockets straight on", 158, 10, 226, 43),
        ("REAL_REAR", "the real sockets close up"),
        ("USED_REAR_B", "both real sockets close up from above: slot with the bright latch on top of the collar"),
        ("GP_REAR", "the same sockets on a real Prime Go+"),
        ("U11", "call-out"),
    ],
    build=["Use the shared combo socket.", "Two screws each, upper left and lower right when you look at the rear wall."],
)


def rca(id, name, hexc, word, refs):
    P.part(
        id,
        name,
        "socket",
        dict(
            dia=r_(8.3, "gold barrel", 0.15),
            protrude=photo(
                7.7,
                "TOPOLD+REAL_RL+REAL_REAR",
                "on the old straight-on picture from above it reaches 6.2 to 6.5 mm past the rear edge, and the sheet lies 1.45 behind that edge; two solved photos of real black units give 6.5 to 8.5, the underside picture of the Prime Go+ 8.0",
                0.5,
            ),
        ),
        look=dict(type="socket", style=f"rca_{word}"),
        dims=dict(
            recess_dia=R["F3580"].w,
            barrel_inner_dia=r_(7.3, "inner edge of the barrel", 0.2),
            insert_dia=r_(5.9, "coloured insert", 0.2),
            hole_dia=r_(3.8, "pin hole", 0.2),
        ),
        material="gold-plated barrel, coloured plastic insert",
        colour=hexc,
        finish="bright gold",
        standard="rca_jack_panel_rean_nys367",
        detail=[
            f"Gold barrel 8.3 mm with a {word} insert ring and a black hole; it stands in a gold base flange 11.7 mm wide.",
            "On the real unit the barrel has a slightly wider rim at its end and two small pressed marks on its side.",
        ],
        refs=refs,
        build=[
            "Flat gold flange 11.7 mm, gold barrel 7.7 mm out of the sheet with a thin rim at its end, coloured insert 0.5 mm inside, dark pin hole."
        ],
    )


RCA = [
    qr("circles of the four sockets", 228, 10, 294, 40),
    pic("REAR", "four sockets straight on", 228, 10, 294, 40),
    ("REAL_REAR", "the real gold sockets"),
    ("USED_REAR_C", "all four real sockets close up: gold flange and rim, coloured ring, black hole"),
    ("GP_REAR", "the same sockets on a real Prime Go+"),
    ("U11", "call-out"),
]
rca("rca_white", "RCA socket, left", "#c9a14a barrel, #e6e6e2 insert", "white", RCA)
rca("rca_red", "RCA socket, right", "#c9a14a barrel, #c4232b insert", "red", RCA)
P.part(
    "booth_jack",
    "BOOTH output, 6.35 mm jack",
    "socket",
    dict(
        dia=r_(9.7, "threaded bush", 0.2),
        protrude=photo(
            7.3,
            "TOPOLD+REAL_RL+REAL_REAR",
            "on the old straight-on picture from above it reaches 5.6 to 6.5 mm past the rear edge, and the sheet lies 1.45 behind that edge; two solved photos of real black units give 6.8 to 7.7",
            0.5,
        ),
    ),
    look=dict(type="socket", style="jack_6_35 hex"),
    dims=dict(
        washer_dia=R["F2563"].w,
        nut_across_flats=r_(14.0, "six-sided nut", 0.5),
        bush_step_dia=r_(11.1, "second circle", 0.2),
        hole_dia=r_(6.55, "hole", 0.2),
    ),
    material="nickel-plated metal",
    colour="#a9abae",
    finish="bright nickel; dark inside",
    standard="jack_6_35_thread_rean_nrj6hf",
    detail=[
        "Round washer 17.1 mm, six-sided nut 14.0 mm across its flats (16.2 over the corners, which are broken off at the front), then a sleeve that ends in a plain rim; dark hole.",
        "On the real units the side of the sleeve has broad flutes along its length, about twelve, from the nut to the rim.",
    ],
    refs=[
        qr("nut, bush and hole", 255, 8, 276, 48),
        pic("REAR", "both jacks straight on", 255, 8, 276, 48),
        ("REAL_REAR", "the real jacks close up"),
        ("USED_REAR_B", "the real jacks from above: big nut with broken corners, fluted sleeve"),
        ("GP_REAR", "the same jacks on a real Prime Go+"),
        ("U11", "call-out"),
    ],
    build=[
        "Round washer 0.8 mm, hex nut 2.8 mm, fluted sleeve that ends 7.3 mm out of the sheet in a rim 9.7 mm wide, dark 6.55 mm hole."
    ],
)
P.part(
    "xlr_male",
    "MASTER output, XLR male",
    "socket",
    dict(
        dia=R["F859"].w,
        protrude=photo(
            1.4,
            "REAL_REAR+TOPOLD",
            "the side of the collar is 1.5 to 1.9 mm high on the solved close-up; from above it does not pass the rear edge, so it is not higher than 1.45",
            0.4,
        ),
    ),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        well_dia=r_(16.1, "inner circle", 0.2),
        pin_count=r_(3, "counted", 0),
        screw_spacing=r_(33.0, "F1508 to F1478 along the diagonal: 19.8 each way", 0.5),
    ),
    material="black plastic, gold-plated pins",
    colour="#1c1d1f",
    finish="satin black",
    standard="xlr_male_pcb_neutrik_a",
    detail=[
        "Flat round collar 22.1 mm that stands 1.4 mm out, dark well 16.1 mm, three gold pins, key notch at the top.",
        "The close-up of a real unit also shows a small fourth contact in the well, at the lower right as you face the rear wall.",
    ],
    refs=[
        qr("collar and well", 305, 8, 362, 40),
        pic("REAR", "both sockets straight on", 305, 8, 362, 40),
        ("REAL_REAR", "the real sockets with gold pins"),
        ("USED_REAR_C", "both real sockets close up from above"),
        ("GP_REAR", "the same sockets on a real Prime Go+"),
        ("U11", "call-out"),
    ],
    build=["Use the shared XLR male socket, black."],
)
P.part(
    "mono_switch",
    "STEREO / MONO slide switch",
    "switch",
    dict(w=r_(4.76, "F3587", 0.15), hgt=r_(7.47, "F3588", 0.15), recess=est(1.5, "knob lies just inside the sheet", 0.7)),
    look=dict(type="switch", style="slide", position=1),
    dims=dict(
        knob_w=r_(3.88, "F856", 0.15),
        knob_h=r_(3.95, "F855", 0.15),
        slide_travel=est(3.0, "opening height minus knob height", 0.6),
    ),
    material="black plastic",
    colour="#0e0e0f window, #2a2b2d knob",
    finish="satin",
    standard="slide_switch_small",
    motion=dict(kind="slide", axis="z", travel_mm=est(3.0, "opening height minus knob height", 0.6)),
    detail=["Drawn and shown in the upper position, STEREO."],
    refs=[
        qr("window and knob", 294, 11, 307, 26),
        pic("REAR", "switch straight on", 294, 11, 307, 26),
        ("REAL_REAR", "the real switch"),
        ("USED_REAR_C", "the real switch close up, knob in the upper position"),
        ("GP_REAR", "the same switch on a real Prime Go+"),
        ("U11", "call-out"),
    ],
    build=["Dark window 4.8 x 7.5 mm, ribbed slider 3.9 x 4.0 mm in it."],
)
P.part(
    "lock_slot",
    "Security lock slot",
    "socket",
    dict(
        w=r_(3.0, "F3661: inner slot", 0.15),
        hgt=r_(7.0, "z 20.67 to 27.70", 0.15),
        recess=est(4, "usual depth of the standard slot", 1.5),
    ),
    look=dict(type="socket", style="kensington"),
    dims=dict(
        mouth_w=r_(8.28, "F3585", 0.15),
        mouth_h=r_(12.4, "z 18.03 to 30.41", 0.2),
        ring_w=r_(6.22, "F3632", 0.15),
        ring_h=r_(10.3, "z 19.05 to 29.38", 0.2),
    ),
    material="metal insert (est), black",
    colour="#0c0c0d",
    finish="dark, bevelled edge",
    standard="kensington_slot",
    detail=["Upright slot 3 x 7 mm in an oval bevelled mouth 8.3 x 12.4 mm."],
    refs=[
        qr("mouth and slot", 364, 10, 379, 33),
        pic("REAR", "slot straight on", 364, 10, 379, 33),
        ("REAL_REAR", "the real slot"),
        ("GP_REAR", "the same slot on a real Prime Go+"),
        ("U11", "call-out"),
    ],
    build=["Oval bevelled mouth, upright 3 x 7 mm slot in it."],
)

# ==== labels on the underside ================================================================================================
GO = "read on the Prime Go+, which carries the radio number of the original (Y4O-JP11); no picture of the original's own label was found"


def label(id, name, w, d, colour, finish, detail, rows, corner=0.5, **k):
    P.part(
        id,
        name,
        "label",
        dict(
            w=photo(w, "GP_BOTTOM", "solved camera of the 3,000 px underside picture of the Prime Go+", 0.3),
            d=photo(d, "GP_BOTTOM", "solved camera of the 3,000 px underside picture of the Prime Go+", 0.3),
            h=est(0.1, "printed film", 0.1),
            corner_r=photo(corner, "GP_BOTTOM", "7.1 px per mm", 0.3),
        ),
        look=dict(type="label"),
        material="printed film",
        colour=colour,
        finish=finish,
        detail=detail + [GO + "."],
        printed=(
            dict(
                unit="mm from the left and the upper edge of the label as you read it: x0, y0, x1, y1",
                tol=0.3,
                src="GP_BOTTOM",
                rows=rows,
            )
            if rows
            else None
        ),
        refs=[
            ("GP_BOTTOM", name.lower() + " on the Prime Go+"),
            ("SP_BOTTOM", "the plate it sticks on (part number of the original)"),
        ],
        unknown=["whether the original carries exactly the same print"],
        **k,
    )


label(
    "label_rating",
    "Rating label",
    75.4,
    50.2,
    "#0c0c0d",
    "satin black film, white print",
    [
        "White print on black: the maker's name across the top, a radio notice of five lines, a notice about water of three lines, a framed shock warning, approval signs at the lower right, four lines with a class note and addresses. Capitals 1.55 mm, lines 2.0 mm apart, thin upright sans letters.",
        "Names, addresses and approval signs belong to others: keep those zones blank or fill them with grey bars of the same size.",
    ],
    [
        dict(what="maker name: blank zone", box=[4.0, 2.4, 72.2, 7.9]),
        dict(what="five lines of text, capitals 1.55", box=[4.0, 9.9, 72.3, 19.6], lines=5),
        dict(what="three lines of text, capitals 1.55", box=[4.0, 21.0, 68.8, 26.7], lines=3),
        dict(what="frame of the shock warning, line 0.25", box=[2.9, 27.5, 55.5, 40.1]),
        dict(what="white triangle with a flash", box=[6.6, 29.2, 13.7, 35.2]),
        dict(
            what="box, upper third black with a white word, lower part white with two lines of black words",
            box=[15.8, 28.8, 42.8, 35.4],
        ),
        dict(what="white triangle with an exclamation mark", box=[44.5, 29.5, 51.6, 35.4]),
        dict(what="two lines of text, capitals 1.55", box=[3.2, 36.0, 55.0, 39.5], lines=2),
        dict(what="four approval signs: blank zone", box=[56.4, 27.9, 73.8, 39.8]),
        dict(what="one line of text", box=[56.9, 40.5, 73.8, 42.0], lines=1),
        dict(what="four lines of text, capitals 1.5", box=[3.7, 41.0, 65.8, 49.4], lines=4),
        dict(what="crossed-out waste bin over a bar", box=[67.2, 42.5, 73.2, 50.0]),
    ],
    corner=0.6,
    build=["Thin black film.", "White lines of neutral text at the listed places; blank zones stay black."],
)
label(
    "label_serial",
    "Serial number label",
    70.4,
    15.2,
    "#e4e8ea",
    "satin white film",
    ["Plain white on the picture: the shop turned its number and bar code away or wiped them out."],
    None,
    corner=1.1,
    build=["Thin white film with a made-up bar code and number."],
)
label(
    "label_radio",
    "Sticker with the radio numbers",
    19.9,
    15.0,
    "#141517",
    "clear or black film, white print",
    [
        "White print: a round radio approval sign at the upper left and three lines of numbers under it. Stuck on by hand, turned by about 2 degrees."
    ],
    [
        dict(what="round approval sign 5.9 mm wide: blank zone", box=[1.3, 2.8, 7.3, 8.9]),
        dict(what="three lines of numbers, capitals 1.5", box=[1.2, 7.4, 19.2, 13.0], lines=3),
    ],
    build=["Thin film as dark as the plate; made-up numbers."],
)
label(
    "label_coin_cell",
    "Sticker with the coin cell warning",
    12.9,
    15.0,
    "#0b0b0c",
    "black film, white print",
    ["White print: a rounded warning triangle with an exclamation mark, under it a flat coin cell with a plus sign."],
    [
        dict(what="warning triangle, outline 0.45 mm", box=[1.3, 1.0, 11.9, 10.0]),
        dict(what="coin cell seen from the side", box=[1.3, 10.7, 12.2, 14.5]),
    ],
    build=["Thin black film with both signs."],
)
label(
    "label_efficiency",
    "Sticker with the efficiency mark",
    12.3,
    12.1,
    "#0b0b0c",
    "black film, white print",
    ["White print: a ring 8.3 mm wide with letters round it, the mark of a test house. Keep it blank."],
    [dict(what="mark of a test house: blank zone", box=[0.6, 0.6, 11.7, 11.5])],
    build=["Thin black film, no mark."],
)

# ==== placement: case ========================================================================================================
MX, MY = W / 2, D / 2
P.place("case_shell", "body", MX, MY, 0, note="the outline counts its heights from the desk")
P.place("top_cover", "body.cover", MX, MY, H - COVER_T)
LEVEL = H - PLATE_T - 0.05
NOTE = "level with the frame; set 0.05 lower here so that two faces do not lie in one plane"
P.place(
    "panel_upper_left",
    "body.plate_upper_left",
    u(59.1, "middle of the plate edges"),
    u(58.97, "middle of the plate edges"),
    LEVEL,
    note=NOTE,
)
P.place(
    "panel_upper_right",
    "body.plate_upper_right",
    u(351.9, "middle of the plate edges"),
    u(58.97, "middle of the plate edges"),
    LEVEL,
    note=NOTE,
)
P.place(
    "panel_deck",
    "body.plate_deck_left",
    u(64.87, "middle of the plate edges"),
    u(194.59, "middle of the plate edges"),
    LEVEL,
    note=NOTE,
)
P.place(
    "panel_deck",
    "body.plate_deck_right",
    u(346.1, "middle of the plate edges"),
    u(194.59, "middle of the plate edges"),
    LEVEL,
    note=NOTE,
)
P.place(
    "panel_mixer",
    "body.plate_mixer",
    u(205.5, "middle of the plate edges"),
    u(194.59, "middle of the plate edges"),
    LEVEL,
    note=NOTE,
)
P.place(
    "key_cross",
    "mixer.key_cross",
    u(205.5, "middle of the outer edge"),
    u(142.78, "middle of the outer edge"),
    H - 0.2,
    note="stands about 0.1 mm over the plate",
)
P.place(
    "rear_panel",
    "rear.sheet",
    r_(205.5, "middle of the recess"),
    photo(2.45, "GP_BOTTOM+REAL_REAR", "outer side 1.45 behind the lower rear edge, 1.0 thick", 0.4),
    r_(27.05, "case bottom to z 51.3"),
    face="rear",
    note="x and z are its centre; y is its inner side",
)
P.place("bottom_plate", "bottom.plate", MX, photo(137.4, "GP_BOTTOM", "edges on the solved underside picture", 0.5), FOOT)
for n, x, y in (
    ("rear_left", 31.09, 30.0),
    ("rear_right", 379.91, 30.0),
    ("front_left", 31.09, 243.5),
    ("front_right", 379.91, 243.5),
):
    P.place(
        "foot",
        f"foot_{n}",
        f_(x, "front drawing; 0.1 to 0.6 mm nearer to the middle on the underside picture, the feet are glued on by hand"),
        photo(
            y,
            "GP_BOTTOM",
            "solved camera of the 3,000 px underside picture; places across the width agree with the drawings to 0.15 mm on average",
            0.4,
        ),
        0,
        parent="body",
    )
PLATE_SCREWS = [
    (9.9, 8.9),
    (7.6, 101.9),
    (7.4, 177.0),
    (8.9, 255.3),
    (22.4, 140.3),
    (127.3, 212.6),
    (135.5, 266.5),
    (139.1, 137.1),
    (191.5, 28.4),
    (204.9, 181.3),
    (204.9, 243.9),
    (275.5, 266.45),
    (276.0, 137.1),
    (280.9, 28.3),
    (282.4, 212.5),
    (403.1, 267.1),
    (403.3, 187.8),
    (403.5, 102.65),
    (403.6, 11.2),
    (131.6, 140.3),
    (161.45, 118.7),
]
for i, (x, y) in enumerate(PLATE_SCREWS):
    P.place(
        "screw_bottom",
        f"bottom.screw_{i + 1:02d}",
        (
            photo(x, "GP_BOTTOM", "hidden behind a foot on the drawings", 0.6)
            if x == 22.4
            else drw(x, "QF+QR", "screw heads on the lower edge", 0.2)
        ),
        photo(
            y,
            "GP_BOTTOM",
            "solved camera of the 3,000 px underside picture; places across the width agree with the drawings to 0.15 mm on average",
            0.3,
        ),
        FOOT,
        face="bottom",
    )
for i, a in enumerate(("F3155", "F3156", "F3158")):
    P.place("screw_front", f"front.screw_{i + 1}", F[a].x, u(274.1, "front wall at this height"), F[a].z, face="front")
RSCREWS = dict(
    mic_1_low="F497",
    mic_1_high="F527",
    mic_2_low="F1358",
    mic_2_high="F1388",
    aux="F1418",
    master_rca="F1448",
    master_l_low="F1508",
    master_l_high="F1478",
    master_r_low="F1538",
    master_r_high="F1568",
)
SHEET = 1.45
RY = photo(SHEET, "GP_BOTTOM+REAL_REAR", "outer side of the rear sheet, behind the lower rear edge", 0.2)
for n, a in RSCREWS.items():
    P.place("screw_rear", f"rear.screw_{n}", R[a].x, RY, R[a].z, face="rear")
P.place(
    "screw_rear",
    "rear.screw_sheet_right",
    photo(376.8, "REAR+REAL_REAR", "straight-on render and real photo; not on the drawing", 0.3),
    RY,
    photo(40.3, "REAR+REAL_REAR", "straight-on render and real photo", 0.3),
    face="rear",
)
P.place(
    "screw_rear",
    "rear.screw_sheet_middle",
    photo(193.5, "REAR+REAL_REAR", "straight-on render and real photo; not on the drawing", 0.3),
    RY,
    photo(44.1, "REAR+REAL_REAR", "straight-on render and real photo", 0.3),
    face="rear",
)
P.place(
    "clamp_washer",
    "rear.clamp_washer",
    r_(30.4, "middle of the round head"),
    SHEET,
    r_(40.1, "middle of the round head"),
    face="rear",
    note="on the outer side of the sheet",
)
P.place(
    "clamp_hex_nut",
    "rear.clamp_hex_nut",
    r_(30.4, "middle of the round head"),
    SHEET - 0.5,
    r_(40.1, "middle of the round head"),
    face="rear",
    note="on the washer",
)
P.place(
    "clamp_stud",
    "rear.clamp_stud",
    r_(30.4, "middle of the round head"),
    SHEET,
    r_(40.1, "middle of the round head"),
    face="rear",
    note="comes out of the sheet through washer, nut, clamp and thumb nut",
)
P.place(
    "clamp_nut",
    "rear.clamp_nut",
    r_(30.4, "round head"),
    photo(-3.85, "TOPOLD", "stands on the plate of the clamp, 5.3 mm out of the sheet", 0.6),
    r_(40.1, "round head"),
    face="rear",
    parent="rear.clamp",
)
for q, x, y in (
    ("rating", 204.7, 98.4),
    ("serial", 206.8, 132.4),
    ("radio", 232.85, 149.1),
    ("coin_cell", 214.9, 149.1),
    ("efficiency", 200.7, 147.5),
):
    P.place(
        f"label_{q}",
        f"bottom.label_{q}",
        photo(x, "GP_BOTTOM", "solved camera of the 3,000 px underside picture of the Prime Go+", 0.3),
        photo(y, "GP_BOTTOM", "solved camera of the 3,000 px underside picture of the Prime Go+", 0.3),
        FOOT,
        face="bottom",
    )
for k in range(10):
    for f, turn, x in (("left", -30.5, 0.45), ("right", -149.5, 410.55)):
        P.put(
            "end_slot",
            f"{f}.slot_{k + 1:02d}",
            (
                u(20.465 + 10.42 * k, "middle of the slot, F7677 and nine more"),
                photo(
                    25.3,
                    "Z_LEFT+Z_RIGHT+REAL_FL+REAL_RR",
                    "straight-on pictures of both ends of the Prime Go+ and flattened photos of real black units",
                    0.3,
                ),
            ),
            f"{f}_end",
            f"Vent slot {k + 1}, {f} end",
            face=f,
            rot_deg=turn,
            face_x=x,
        )
for row, z, n, a, b in (
    (1, 47.0, 18, 36.76, 135.94),
    (2, 44.0, 17, 39.91, 133.19),
    (3, 41.0, 16, 43.05, 130.56),
    (4, 38.0, 15, 46.17, 127.88),
):
    for i in range(n):
        P.put(
            "vent_hole",
            f"rear.vent_{row}_{i + 1:02d}",
            (r_(a + (b - a) * i / (n - 1), "field of holes", 0.15), r_(z, "field of holes", 0.15)),
            "rear",
            f"Vent hole, row {row}, number {i + 1}",
            face="rear",
            face_y=SHEET,
        )

# ==== placement: FX, mic, master, channel rows, screen =========================================================================
ref = lambda n: dict(manual_ref=str(n))
P.put("screen_glass", "screen.touchscreen", T["F386"], "screen", "7 inch touch screen", **ref(1))
P.place("lcd", "screen.lcd", T["F387"].x, T["F387"].y, H - 3.65, parent="screen.touchscreen")
P.put("knob_fx", "fx.select", T["F1159"], "fx", "FX select", label="FX SELECT", **ref(31))
P.put("knob_fx", "fx.time", T["F1158"], "fx", "FX time / parameter", label="FX TIME/", sublabel="PARAMETER", **ref(32))
P.put(
    "knob_large",
    "fx.wet_dry",
    T["F1157"],
    "fx",
    "FX wet / dry",
    label="WET/DRY",
    scale=dict(arc=True, arc_r_mm=11.4, color=WHITE),
    **ref(33),
)
P.put("key_assign", "fx.assign_1", T["F399"], "fx", "FX assign to channel 1", cap_text="1", group_label="ASSIGN", **ref(34))
P.put("key_assign", "fx.assign_2", T["F401"], "fx", "FX assign to channel 2", cap_text="2", group_label="ASSIGN", **ref(35))
P.put("key_on", "fx.on", T["F404"], "fx", "FX on", cap_text="ON", light=FXBLUE, legend_color=FXBLUE, **ref(30))
P.put(
    "battery_led",
    "fx.battery",
    (photo(99.5, "TOP", "lit battery sign", 0.3), photo(12.0, "TOP", "lit battery sign", 0.3)),
    "fx",
    "Battery light",
    leds=dict(count=1, pitch=0, y0=12.0, shape="rect", w=6.4, d=4.0, colors=["#0bde13"]),
    **ref(29),
)
P.put(
    "knob_small_grey",
    "mic.level_1",
    T["F15068"],
    "mic_master",
    "Mic 1 level",
    label="MIC 1",
    sublabel="LEVEL",
    scale=dict(dots=11, r_mm=8.72),
    **ref(39),
)
P.put(
    "knob_small_grey",
    "mic.level_2",
    T["F15072"],
    "mic_master",
    "Mic 2 level",
    label="MIC 2",
    sublabel="LEVEL",
    scale=dict(dots=11, r_mm=8.72),
    **ref(39),
)
P.put(
    "knob_small_black",
    "master.booth",
    T["F15071"],
    "mic_master",
    "Booth level",
    label="BOOTH",
    sublabel="LEVEL",
    scale=dict(dots=11, r_mm=8.72),
    **ref(40),
)
P.put(
    "knob_large",
    "master.master",
    T["F15070"],
    "mic_master",
    "Master level",
    label="MASTER",
    sublabel="LEVEL",
    scale=dict(dots=11, r_mm=10.85),
    **ref(41),
)
P.put(
    "key_on",
    "mic.on_1",
    T["F14100"],
    "mic_master",
    "Mic 1 on, with SHIFT talkover",
    cap_text="ON",
    sublabel="TALKOVER",
    light=LIT,
    legend_color=LIT,
    **ref(38),
)
P.put("key_on", "mic.on_2", T["F14104"], "mic_master", "Mic 2 on", cap_text="ON", light=LIT, legend_color=LIT, **ref(38))
P.put("key_eject", "master.eject", T["F15069"], "mic_master", "Eject", cap_icon="eject", **ref(42))
for i, x in ((1, 318.0), (2, 345.55)):
    P.put(
        "mic_led",
        f"mic.peak_{i}",
        (photo(x, "MIC", "12.7 px per mm", 0.15), photo(28.0, "MIC", "12.7 px per mm", 0.15)),
        "mic_master",
        f"Mic {i} peak light",
        light="#00ff18",
        **ref(39),
    )
for c, ids in ((1, ("F9324", "F9325", "F9326", "F9327")), (2, ("F7107", "F7106", "F7105", "F7104"))):
    for a, n, m in zip(ids, ("LEVEL", "LOW", "MID", "HIGH"), (36, 37, 37, 37)):
        P.put(
            "knob_small_grey" if n == "LEVEL" else "knob_small_black",
            f"channel_{c}.{n.lower()}",
            T[a],
            f"channel_{c}",
            f"Channel {c} {n.lower()}",
            label=n,
            scale=dict(dots=11, centre_mark=n != "LEVEL", r_mm=9.07),
            **ref(m),
        )

# ==== placement: decks (the right deck repeats the left one 281.28 mm further right) ============================================
for s, dx in (("deck_left", 0.0), ("deck_right", DX)):
    at = lambda a: (T[a].x + dx, T[a].y)
    for a, i, t, c in (
        ("F7958", "hot_cue", "HOT CUE", CYAN),
        ("F7968", "loop", "LOOP", GREEN),
        ("F7975", "roll", "ROLL", CYAN),
        ("F7955", "bank", "BANK", "#f0f2f4"),
    ):
        P.put(
            "key_mode",
            f"{s}.mode_{i}",
            at(a),
            s,
            f"Pad mode: {t.lower()}",
            cap_text=t,
            light=c,
            legend_color=c,
            **ref({"hot_cue": 16, "loop": 17, "roll": 18, "bank": 19}[i]),
        )
    for i, (a, c) in enumerate(zip(("F1167", "F1169", "F1171", "F1173"), ("#7e00ff", "#12d8e8", "#7e00ff", "#12d8e8"))):
        P.put("pad", f"{s}.pad_{i + 1}", at(a), s, f"Performance pad {i + 1}", photo_color=c, light=c, **ref(20))
    P.put(
        "knob_auto_loop",
        f"{s}.auto_loop",
        at("F7943"),
        s,
        "Auto loop, push to switch on; with SHIFT jump or move",
        label="AUTO LOOP",
        sublabel="JUMP | MOVE",
        **ref(21),
    )
    P.place("ring_auto_loop", f"{s}.auto_loop_ring", T["F7943"].x + dx, T["F7943"].y, H, parent=f"{s}.auto_loop")
    P.put("key_sync", f"{s}.sync", at("F388"), s, "Sync, hold for key sync", cap_text="SYNC", sublabel="KEY SYNC", **ref(22))
    P.put(
        "pitch_cap",
        f"{s}.pitch",
        (u(111.0, "middle of the slot") + dx, u(210.3, "drawn at rest in the centre")),
        s,
        "Pitch fader",
        label=None,
        slot=dict(
            x=111.0 + dx,
            y0=photo(184.5, "TOP+TOPOLD", "black slot on both renders", 0.2),
            y1=photo(236.0, "TOP+TOPOLD", "black slot on both renders", 0.2),
            w=photo(2.85, "TOP", "black slot, x 109.56 to 112.44", 0.2),
            note="cut through the sunk floor (piece pitch_field), 1.5 mm under the plate",
        ),
        scale=dict(
            x0=102.5 + dx,
            x1=119.6 + dx,
            y0=187.74,
            y1=233.05,
            ticks=17,
            major_every=16,
            line_mm=0.3,
            major_line_mm=0.55,
            gap_x=[109.6 + dx, 112.4 + dx],
        ),
        **ref(23),
    )
    P.place(
        "pitch_field",
        f"{s}.pitch_field",
        u(110.98, "middle of the field") + dx,
        u(210.4, "middle of the field"),
        H - 2.5,
        parent=f"{s}.pitch",
        note="z is the underside of the floor; the floor itself lies 1.5 mm under the plate (est)",
    )
    P.put(
        "key_bend",
        f"{s}.bend_minus",
        at("F46"),
        s,
        "Pitch bend minus",
        cap_text="−",
        group_label="PITCH BEND",
        sublabel="RANGE",
        **ref(24),
    )
    P.put(
        "key_bend",
        f"{s}.bend_plus",
        at("F48"),
        s,
        "Pitch bend plus",
        cap_text="+",
        group_label="PITCH BEND",
        sublabel="RANGE",
        **ref(24),
    )
    P.put("jog_rim", f"{s}.jog", at("F7086"), s, "Jog wheel, touch sensitive", **ref(25))
    P.place(
        "jog_plate",
        f"{s}.jog_plate",
        T["F4614"].x + dx,
        T["F4614"].y,
        H + JOG[-2][1] - 0.75,
        parent=f"{s}.jog",
        note="its face lies level with the black ring round it",
    )
    P.put(
        "key_vinyl",
        f"{s}.vinyl",
        at("F7033"),
        s,
        "Vinyl mode, hold for grid edit",
        label="VINYL",
        sublabel="GRID EDIT",
        lit_ring=dict(inner_dia=3.4, outer_dia=5.0, color=BLUE),
        **ref(26),
    )
    P.put("key_cue", f"{s}.cue", at("F7115"), s, "Cue", cap_text="CUE", **ref(27))
    P.put("key_play", f"{s}.play", at("F7133"), s, "Play / pause", cap_icon="play_pause", **ref(28))

# ==== placement: mixer and browse ==============================================================================================
SLOTY = dict(y0=photo(184.2, "MIX", "5.9 px per mm", 0.2), y1=photo(236.8, "MIX", "5.9 px per mm", 0.2), w=2.6)
for c, x, a, b in (
    (1, T["F9646"].x, T["F9824"].x, T["F9823"].x),
    (2, CX, drw(248.55, "QT", "key circle"), drw(268.6, "QT", "key circle")),
):
    P.put(
        "knob_large",
        f"mixer.sweep_{c}",
        (x, T["F9646"].y),
        "mixer",
        f"Sweep FX channel {c}",
        label="SWEEP FX",
        scale=dict(arc=True, arc_r_mm=11.4, color=WHITE),
        **ref(10),
    )
    P.put(
        "key_sweep",
        f"mixer.sweep_{c}_a",
        (a, T["F9824"].y),
        "mixer",
        f"Sweep FX A (filter), channel {c}",
        cap_text="A",
        **ref(11),
    )
    P.put(
        "key_sweep",
        f"mixer.sweep_{c}_b",
        (b, T["F9823"].y),
        "mixer",
        f"Sweep FX B (wash out), channel {c}",
        cap_text="B",
        **ref(12),
    )
    P.put(
        "key_cue_channel", f"mixer.cue_{c}", (x, T["F9647"].y), "mixer", f"Headphone cue channel {c}", cap_text="CUE", **ref(13)
    )
    fx_ = photo(
        (152.55, 258.65)[c - 1],
        "MIX+TOP",
        "middle of slot and scale on the final renders; the drawings have it 2.3 mm further left",
        0.2,
    )
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        (
            fx_,
            photo(
                188.7,
                "HERO",
                "both caps stand at the upper end on the three-quarter render; free to move from 187.9 to 233.0",
                0.5,
            ),
        ),
        "mixer",
        f"Channel fader {c}",
        slot=dict(x=fx_, **SLOTY),
        scale=dict(
            x0=(141.35, 247.4)[c - 1],
            x1=(164.0, 270.1)[c - 1],
            y0=187.9,
            y1=233.0,
            ticks=11,
            major_every=10,
            line_mm=0.6,
            major_line_mm=1.1,
            gap_x=[(149.6, 255.7)[c - 1], (155.7, 261.8)[c - 1]],
        ),
        **ref(14),
    )
P.put(
    "knob_browse",
    "mixer.browse",
    T["F2894"],
    "mixer",
    "Browse, push to open or load",
    inside="between the four corner keys",
    **ref(2),
)
P.place("ring_browse", "mixer.browse_ring", T["F2894"].x, T["F2894"].y, H, parent="mixer.browse")
for i, x, y, t, n, m in (
    ("back", 191.68, 131.115, "BACK", "Back", 3),
    ("fwd", 219.51, 131.115, "FWD", "Forward", 4),
    ("load_1", 191.68, 154.37, "LOAD", "Load to deck 1", 5),
    ("load_2", 219.265, 154.37, "LOAD", "Load to deck 2", 6),
):
    P.put(
        f"key_{i}",
        f"mixer.{i}",
        (u(x, "middle of the key outline"), u(y, "middle of the key outline")),
        "mixer",
        n,
        label=t,
        **ref(m),
    )
P.put("key_view", "mixer.view", T["F2849"], "mixer", "View, hold for menu", cap_text="VIEW", sublabel="MENU", **ref(7))
P.put("key_shift", "mixer.shift", T["F2850"], "mixer", "Shift", cap_text="SHIFT", **ref(8))
for n, a, x in (("l", "F2864", 199.05), ("r", "F2851", 212.0)):
    P.put(
        "meter_window",
        f"mixer.meter_{n}",
        (photo(x, "MIX", "dark field round the bars", 0.2), photo(222.5, "MIX", "dark field round the bars", 0.2)),
        "mixer",
        f"Master level {n.upper()}",
        orientation="vertical",
        group_label="MASTER",
        leds=dict(
            count=5,
            pitch=7.0,
            y0=T["F2864"].y,
            columns=[T[a].x],
            w=2.1,
            d=5.02,
            colors=["#2f7dff", "#f2f4f6", "#0cff78", "#0cff78", "#0cff78"],
            shape="rect",
        ),
        **ref(9),
    )
P.put(
    "crossfader_cap",
    "mixer.crossfader",
    (f_(205.5, "middle between both end positions"), photo(256.1, "MIX", "middle of the slot", 0.2)),
    "mixer",
    "Crossfader",
    orientation="horizontal",
    cap=dict(
        w=u(9.0, "turned: short side across", 0.15),
        d=u(20.08, "turned: long side toward the player", 0.15),
        h=hf(18.0, "front drawing, narrow outline"),
        color="#1a1b1c",
        finish="satin",
        line=True,
        line_color="#f0f1f2",
    ),
    slot=dict(
        y=photo(256.1, "MIX", "dark slot", 0.2),
        x0=photo(179.3, "MIX", "dark slot", 0.3),
        x1=photo(231.8, "MIX", "dark slot", 0.3),
        w=2.6,
    ),
    scale=dict(
        x0=183.3, x1=228.25, y0=245.1, y1=267.0, ticks=11, major_every=20, line_mm=0.95, major_line_mm=0.95, gap_y=[254.7, 257.4]
    ),
    **ref(15),
)

# ==== placement: front and rear ================================================================================================
fr = lambda n: dict(face="front", face_y=274.1, manual_ref=f"front {n}")
rr = lambda n: dict(face="rear", face_y=SHEET, manual_ref=f"rear {n}")
P.put("phones_635", "front.phones_635", F["F2039"], "front", "Headphones 6.35 mm", group_label="HEADPHONES", **fr(1))
P.put("phones_35", "front.phones_35", F["F3157"], "front", "Headphones 3.5 mm", group_label="HEADPHONES", **fr(1))
for i, a, n, t, m in (
    ("cue_mix", "F2978", "Headphone cue / master mix", "CUE MIX", 2),
    ("phones_level", "F3126", "Headphone level", "LEVEL", 3),
    ("aux_level", "F471", "Aux input level", "AUX", 4),
):
    P.put("knob_front", f"front.{i}", F[a], "front", n, label=t, scale=dict(dots=11, r_mm=9.9), **fr(m))
P.put(
    "sd_slot",
    "front.sd",
    (f_(155.95, "middle of the mouth"), f_(24.5, "middle of the mouth")),
    "front",
    "SD card slot",
    label="SD",
    **fr(5),
)
P.put(
    "cable_clamp",
    "rear.clamp",
    (r_(30.39, "middle of the clamp"), r_(36.8, "middle of the clamp")),
    "rear",
    "Cable clamp",
    **rr("none"),
)
P.put("power_button", "rear.power", R["F3628"], "rear", "Power button", **rr(2))
P.put(
    "dc_jack",
    "rear.power_in",
    (R["F3491"].x, r_(17.19, "middle of the housing")),
    "rear",
    "Power input 19 V",
    label="19V 3.42A",
    **rr(1),
)
P.put(
    "rj45",
    "rear.link",
    (r_(62.75, "middle of the shell"), r_(18.5, "middle of the shell")),
    "rear",
    "Link, Ethernet",
    label="LINK",
    **rr(5),
)
P.put("usb_a", "rear.usb_media", R["F3561"], "rear", "USB for a drive", label="USB MEDIA", **rr(3))
P.put(
    "usb_b", "rear.usb_b", (R["F3562"].x, r_(17.08, "middle of the shell")), "rear", "USB to the computer", label="USB B", **rr(4)
)
P.put("combo_jack", "rear.mic_1", R["F3511"], "rear", "Mic 1 in", label="MIC 1", **rr(11))
P.put("combo_jack", "rear.mic_2", R["F3586"], "rear", "Mic 2 in", label="MIC 2", **rr(11))
for g, t, a, b, m in (("aux", "AUX", "F3580", "F3579", 10), ("master_rca", "MASTER", "F3582", "F3581", 8)):
    P.put(
        "rca_white",
        f"rear.{g}_l",
        R[a],
        "rear",
        f'{t.title()} {"in" if g == "aux" else "out"} RCA, left',
        label="L",
        group_label=t,
        **rr(m),
    )
    P.put(
        "rca_red",
        f"rear.{g}_r",
        R[b],
        "rear",
        f'{t.title()} {"in" if g == "aux" else "out"} RCA, right',
        label="R",
        group_label=t,
        **rr(m),
    )
P.put("booth_jack", "rear.booth_l", R["F2563"], "rear", "Booth out, left", label="L", group_label="BOOTH", **rr(6))
P.put("booth_jack", "rear.booth_r", R["F2564"], "rear", "Booth out, right", label="R", group_label="BOOTH", **rr(6))
P.put(
    "mono_switch",
    "rear.stereo_mono",
    (r_(300.54, "middle of the window"), r_(18.25, "middle of the window")),
    "rear",
    "Stereo / mono switch",
    label="STEREO",
    sublabel="MONO",
    **rr(9),
)
P.put("xlr_male", "rear.master_xlr_l", R["F859"], "rear", "Master out XLR, left", label="L", group_label="MASTER", **rr(7))
P.put("xlr_male", "rear.master_xlr_r", R["F2631"], "rear", "Master out XLR, right", label="R", group_label="MASTER", **rr(7))
P.put(
    "lock_slot",
    "rear.lock",
    (r_(371.57, "middle of the slot"), r_(24.19, "middle of the slot")),
    "rear",
    "Security lock slot",
    **rr(12),
)

# ==== real shapes: every piece out of simple solids (kit/SHAPES.md) ==============================================================
# own axes of a piece: x right, y toward the player (on a wall: right and down as you face it), height from the level it stands on
r2 = lambda v: round(float(v), 2)


def polar(r, a):
    return [
        r2(r * math.sin(math.radians(a))),
        r2(-r * math.cos(math.radians(a))),
    ]  # a: degrees from the rear edge (on a wall: from the top), clockwise


def circle(dia, x=0.0, y=0.0, n=48):
    return [[r2(x + p), r2(y + q)] for p, q in (polar(dia / 2, 360 * i / n) for i in range(n))]


def rim(w, d, r, x=0.0, y=0.0, n=6):
    w, d = float(w), float(d)
    r = min(float(r), w / 2 - 0.01, d / 2 - 0.01)
    return [
        [
            r2(x + sx * (w / 2 - r) + r * math.cos(math.radians(a + 90 * i / n))),
            r2(y + sy * (d / 2 - r) + r * math.sin(math.radians(a + 90 * i / n))),
        ]
        for sx, sy, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270))
        for i in range(n + 1)
    ]


def edge(e, z0, z1, n=4):
    return [
        [r2(e * (1 - math.cos(math.pi / 2 * i / n))), r2(z0 + (z1 - z0) * math.sin(math.pi / 2 * i / n))] for i in range(n + 1)
    ]


def tube(pts, dia, **k):
    return dict(path=[[r2(a), r2(b), r2(c)] for a, b, c in pts], dia=dia, **k)


def shape(id, *solids, **k):
    """give a piece its real form; an outline that is already there (revolve, two outlines) stays beside it"""
    f = dict(P.parts[id]["profile"] or {})
    f.update(k)
    f.setdefault("kind", "solids")
    f.setdefault("c", "drw")
    f.setdefault("src", "UT+QF+QR")
    f.setdefault("tol", 0.2)
    f["solids"] = plain([dict(q) for q in solids])
    P.parts[id]["profile"] = f


def flutes(dia, path, angles):
    """round grooves down the side of a knob: path = [distance of the cutter from the axis, height]"""
    return [tube([(*polar(r, a), z) for r, z in path], dia, cut=True) for a in angles]


STEPS = range(30, 360, 30)
LEG = "#e6e7e8"


# knobs: body on the lathe, round cutters down the side, pointer rib along the profile
def pointer(outline, wide, white, soft=0.3):
    lift = [[r2(r + (0.03 if i else 0)), r2(z + 0.03)] for i, (r, z) in enumerate(outline)]
    return [dict(pts=outline, d=wide, turn=-90, round=soft), dict(pts=lift, d=white, turn=-90, colour=LEG)]


DEEP = lambda prof: [[0, -1.5], [prof[0][0], -1.5]] + prof
S_PATH, S_RIB = [(5.34, 0.4), (5.29, 1.7), (5.24, 6.4), (5.18, 11.2), (5.1, 15.0), (5.18, 17.0), (5.3, 20.5)], [
    [1.65, 16.0],
    [1.65, 18.65],
    [1.95, 18.98],
    [4.1, 18.98],
    [4.75, 18.7],
    [5.25, 18.2],
    [5.55, 17.4],
    [5.66, 16.7],
    [5.8, 11.2],
    [5.95, 6.4],
    [6.1, 1.7],
    [6.17, 0.16],
    [4.0, 0.16],
    [4.0, 16.0],
]
L_PATH, L_RIB = [(6.95, 0.4), (6.8, 3.6), (6.59, 9.0), (6.39, 12.6), (6.07, 15.0), (5.9, 16.5), (5.85, 20.5)], [
    [2.15, 16.0],
    [2.15, 18.85],
    [2.45, 19.19],
    [4.65, 19.1],
    [5.5, 18.75],
    [6.05, 18.2],
    [6.4, 17.2],
    [6.75, 15.6],
    [7.15, 12.9],
    [7.43, 10.5],
    [7.6, 7.2],
    [7.85, 3.0],
    [8.02, 0.16],
    [5.0, 0.16],
    [5.0, 16.0],
]
for id in ("knob_small_black", "knob_small_grey"):
    shape(id, dict(rz=DEEP(SMALL)), *flutes(1.0, S_PATH, STEPS), *pointer(S_RIB, 1.55, 1.05), src="UT+QR+GP_SCREEN")
shape("knob_fx", dict(rz=DEEP(SMALL)), *flutes(1.0, S_PATH, [0, *STEPS]), src="UT+QR")
shape("knob_large", dict(rz=DEEP(LARGE)), *flutes(1.5, L_PATH, STEPS), *pointer(L_RIB, 1.6, 1.06), src="UT+QR+GP_SCREEN")
shape(
    "knob_auto_loop",
    dict(rz=[[0, -1.5], [7.01, -1.5]] + LOOPK),
    *flutes(1.86, [(6.95, 1.1), (6.93, 5.0), (6.88, 9.0), (6.88, 15.5)], [0, *STEPS]),
    src="UT+QF",
)
shape(
    "knob_browse",
    dict(rz=[[0, -1.4], [10.12, -1.4]] + BROWSE),
    *flutes(2.59, [(10.16, 0.55), (10.03, 8.2), (9.87, 14.6), (9.8, 20.0)], [0, *STEPS]),
    c="photo",
    src="REAL_REAR+REAL_FL+UT+QR",
)
shape(
    "knob_front",
    dict(
        rz=[
            [0, 0],
            [8.465, 0],
            [8.465, 4.2],
            [7.87, 4.8],
            [5.28, 4.8],
            [5.1, 8.0],
            [4.9, 13.2],
            [4.6, 14.6],
            [3.9, 15.2],
            [0, 15.2],
        ]
    ),
    *flutes(1.0, [(5.5, 4.9), (5.3, 8.0), (5.15, 12.6)], STEPS),
    dict(
        pts=[
            [1.0, 14.9],
            [1.0, 15.24],
            [3.9, 15.24],
            [4.65, 14.6],
            [4.95, 13.2],
            [5.15, 8.0],
            [5.33, 4.9],
            [4.6, 4.9],
            [4.4, 14.4],
        ],
        d=1.25,
        turn=-90,
        colour=LEG,
    ),
    dict(
        pts=[[5.33, 4.5], [5.33, 4.84], [7.89, 4.84], [8.5, 4.22], [8.5, 0.1], [8.0, 0.1], [8.0, 4.0]],
        d=1.25,
        turn=-90,
        colour=LEG,
    ),
    c="photo",
    src="TOP+QF+GP_FRONT",
    tol=0.3,
)
RB = r2(float(T["F7943"].dia) / 2)
shape(
    "ring_auto_loop", dict(rz=[[7.1, -2], [RB, -2], [RB, 0.02], [7.1, 0.02], [7.1, -2]], colour="#f4f6f8", glow=0.9), src="UT+QR"
)
RB = r2(float(T["F2894"].dia) / 2)
shape(
    "ring_browse",
    dict(
        rz=[
            [10.3, -2.2],
            [RB, -2.2],
            [RB, 0.3],
            [r2(RB - 0.12), 0.4],
            [r2(RB - 0.5), 0.4],
            [r2(RB - 0.8), 0.22],
            [10.3, -1.2],
            [10.3, -2.2],
        ],
        colour="#f4f6f8",
        glow=0.9,
    ),
    c="photo",
    src="REAL_REAR+Z_BROWSE+UT+QR",
    tol=0.3,
)


# keys: straight side, rounded upper edge, flat top; 1.5 mm of it stand inside the opening
def key_solid(id, colour=None, down=1.5, **k):
    p = P.parts[id]
    s, q = p["size"], p["dims"]
    w, d, h, side = float(s["w"]), float(s["d"]), float(s["h"]), float(q["side_h"])
    return dict(
        inset=[[0, -down]] + edge((w - float(q["top_w"])) / 2, side, h),
        w=r2(w),
        d=r2(d),
        r=r2(s["corner_r"]),
        **({"colour": colour} if colour else {}),
        **k,
    )


for id in ("key_on", "key_assign", "key_sync", "key_mode", "key_bend", "key_cue_channel", "key_view", "key_shift"):
    shape(id, key_solid(id, "#1b1c1e"))
shape(
    "pad",
    key_solid("pad", "#1a1b1c"),
    dict(box=[12.69, 0.7, 0.1], at=[0, -5.98, 1.98], colour="#7e00ff", glow=1.0),
    src="UT+QF+PADS",
)
for id, c in (("key_cue", "#f2f4f6"), ("key_play", "#0cff7a")):
    shape(
        id,
        dict(
            inset=[[0, -1.5], [0, 0.1], [0.25, 1.55], [0.33, 1.8], [0.5, 1.97], [0.72, 2.05]],
            w=28.96,
            d=17.92,
            r=1.0,
            colour=c,
            glow=0.8,
        ),
        dict(box=[26.4, 15.3, 0.06], r=0.35, at=[0, 0, 2.03], colour="#101113"),
        dict(xy=rim(33.76, 22.61, 3.25), holes=[rim(29.84, 18.81, 1.43)], h=0.14, colour="#0f1011"),
        src="UT+QF",
    )
for id in ("key_back", "key_fwd", "key_load_1", "key_load_2"):
    shape(id, dict(xy=P.parts[id]["look"]["plan_outline_xy"], h=3.99, at=[0, 0, -1.5], round=0.45), src="UT+QF")
shape("key_cross", dict(xy=rim(51.14, 42.09, 1.5), holes=[circle(27.4, 0, 0)], h=0.3), src="UT+MIX")


def button(dia, top, side, h):
    return dict(
        rz=[[0, -1.5], [r2(dia / 2), -1.5]] + [[r2(dia / 2 - e), z] for e, z in edge((dia - top) / 2, side, h)] + [[0, h]],
        colour="#1b1c1e",
    )


shape("key_sweep", button(8.0, 6.95, 0.87, 1.44))
shape(
    "key_vinyl",
    button(8.0, 6.95, 1.09, 1.61),
    dict(rz=[[1.7, 1.5], [2.5, 1.5], [2.5, 1.63], [1.7, 1.63], [1.7, 1.5]], colour="#2893fe", glow=1.0),
    src="UT+QF+TOP",
)
shape(
    "key_eject",
    dict(
        rz=[[0, -1.5], [7.22, -1.5]]
        + [[r2(7.22 - e), z] for e, z in edge(0.93, 1.4, 1.98)]
        + [[5.0, 1.98], [4.6, 1.78], [3.6, 1.6], [2.0, 1.5], [0, 1.48]],
        colour="#1b1c1e",
    ),
    src="UT+QR+TOP",
)


# fader caps: the body both outlines share, white line lengthwise over the top and down both short ends, steel tongue in the slot
def cap(wide, narrow, foot, line, tongue):
    low = lambda half: [[r2(half[0][0]), r2(foot - 1.2)]] + half
    grown = lambda half: [[r2(a + 0.03), r2(z + (0.03 if a < half[0][0] - 0.5 else 0))] for a, z in half]
    return [
        dict(pts=both_sides(low(wide)), d=14, within=dict(pts=both_sides(low(narrow)), d=30, turn=90), round=0.65),
        dict(pts=both_sides(grown(wide)), d=line, colour="#f0f1f2"),
        dict(box=[30, 30, 5], at=[0, 0, r2(foot - 5)], cut=True),
    ] + tongue


up = lambda half, dz: [[a, r2(z + dz)] for a, z in half]
shape(
    "fader_cap",
    *cap(CAPW, up(CAPN, -XLIFT), 1.39, 1.25, [dict(box=[1.24, 4.0, 4.0], at=[0, 0, -2.5], colour="#8a8c8f", metal=True)]),
    src="QF+MIX",
)
shape(
    "crossfader_cap",
    *cap(
        up(CAPW, XLIFT),
        CAPN,
        3.0,
        1.25,
        [
            dict(box=[1.24, 4.0, 5.6], at=[0, 0, -2.5], colour="#8a8c8f", metal=True),
            dict(box=[1.24, 4.9, 4.0], at=[0, 0, -2.47], colour="#8a8c8f", metal=True),
        ],
    ),
    src="QF+MIX",
)
PEND = [[a, z] for a, z in PCAP[:-2]] + [
    [8.1, 11.35],
    [7.98, 11.65],
    [7.75, 11.85],
    [7.5, 11.9],
    [6.0, 11.71],
    [4.0, 11.54],
    [2.0, 11.43],
    [0, 11.4],
]
pside = lambda z: r2(4.5 - (4.5 - 2.85) * z / 11.9)
LEAN = math.degrees(math.atan((4.5 - 2.85) / 11.9))
HOLLOW = 70.4
shape(
    "pitch_cap",
    dict(
        pts=[[-a, z] for a, z in [[8.55, -1.2]] + PEND] + [[a, z] for a, z in reversed([[8.55, -1.2]] + PEND[:-1])],
        d=14,
        within=dict(pts=[[-pside(-1.2), -1.2], [-pside(12.5), 12.5], [pside(12.5), 12.5], [pside(-1.2), -1.2]], d=30, turn=90),
        round=0.5,
    ),
    *[
        dict(
            cyl=[HOLLOW * 2, 30],
            at=[0, r2(s * (pside(-5) - 0.45 + HOLLOW / math.cos(math.radians(LEAN)))), -5],
            axis=[0, r2(-s * math.sin(math.radians(LEAN)) * 100), r2(math.cos(math.radians(LEAN)) * 100)],
            cut=True,
        )
        for s in (1, -1)
    ],
    dict(
        pts=[[-r2(a + 0.03), r2(z + 0.03)] for a, z in [[8.55, -1.2]] + PEND]
        + [[r2(a + 0.03), r2(z + 0.03)] for a, z in reversed([[8.55, -1.2]] + PEND[:-1])],
        d=1.28,
        colour="#f0f1f2",
    ),
    dict(box=[1.24, 4.0, 4.0], at=[0, 0, -4.5], colour="#8a8c8f", metal=True),
    c="photo",
    src="QF+TOP+HERO",
    tol=0.5,
)
FY = lambda y: r2(y - 210.4)
FX_ = lambda x: r2(x - 110.98)
TICKS = [(r2(187.74 + (233.05 - 187.74) * i / 16), 0.55 if i % 16 == 0 else 0.3) for i in range(17)]
shape(
    "pitch_field",
    dict(xy=rim(21.05, 60.0, 2.0), h=1.61, at=[0, 0, 1.0], colour="#17181a"),
    dict(inset=[[1.23, 0.9], [1.23, 1.0], [0.3, 2.5], [0.3, 2.7]], w=21.05, d=60.0, r=2.0, cut=True),
    dict(xy=rim(21.05, 60.0, 2.0), holes=[rim(2.85, 51.5, 1.2, 0.02, FY(210.25))], h=1.0),
    *[
        dict(box=[r2(b - a), t, 0.03], at=[FX_((a + b) / 2), FY(y), 0.99], colour="#d8d9da")
        for y, t in TICKS
        for a, b in ((102.5, 109.6), (112.4, 119.6))
    ],
    c="photo",
    src="UT+TOP+REAL_FL",
    tol=0.3,
)
# jog: drum with rounded shoulder, 160 teeth down the whole wall and over the hollow foot, sunk place for the metal plate
CONE = [[0, -1.5], [39.6, -1.5]] + [q for q in JOG if q[1] <= 6.4] + [[0, 6.4]]
HALF = math.degrees(0.25 / 37.0)
GEAR = [polar(r, 2.25 * k + a) for k in range(160) for r, a in ((35.5, -HALF), (35.5, HALF), (39.65, HALF), (39.65, 2.25 - HALF))]
shape(
    "jog_rim",
    dict(
        rz=[
            [0, -1.5],
            [35.55, -1.5],
            [35.55, 6.3],
            [35.8, 6.45],
            [35.78, 6.6],
            [35.45, 6.8],
            [35.13, 7.02],
            [33.6, 7.02],
            [33.6, 6.2],
            [0, 6.2],
        ]
    ),
    dict(xy=GEAR, h=8.2, at=[0, 0, -1.6], within=dict(rz=CONE)),
    src="UT+QF",
)
shape("jog_plate", dict(rz=[[0, 0], [33.55, 0], [33.55, 0.6], [33.35, 0.8], [0, 0.8]]), src="UT+TOP")
# lights and screen
shape(
    "mic_led",
    dict(rz=[[0, -1], [1.25, -1], [1.25, 0.05], [1.05, 0.2], [0.6, 0.28], [0, 0.3]], colour="#00ff18", glow=0.9),
    c="photo",
    src="MIC",
    tol=0.2,
)
BATTERY = [
    [
        [-3.14, -1.07],
        [-3.0, -1.4],
        [-2.7, -1.52],
        [-0.49, -1.52],
        [-1.98, 0.52],
        [-0.76, 0.52],
        [-0.93, 1.13],
        [-2.7, 1.13],
        [-3.05, 1.05],
        [-3.14, 0.8],
    ],
    [[0.23, -1.76], [0.35, -1.76], [-0.21, -0.47], [0.78, -0.47], [-0.76, 1.85], [-0.1, 0.14], [-1.2, 0.14]],
    [
        [0.67, -1.52],
        [2.28, -1.52],
        [2.6, -1.4],
        [2.71, -1.08],
        [2.71, -0.91],
        [2.99, -0.91],
        [3.04, -0.8],
        [3.04, 0.52],
        [2.99, 0.63],
        [2.71, 0.63],
        [2.71, 0.8],
        [2.6, 1.05],
        [2.28, 1.13],
        [0.12, 1.13],
        [1.56, -0.8],
        [0.4, -0.8],
    ],
]
shape("battery_led", *[dict(xy=q, h=0.05, colour="#0bde13", glow=0.9) for q in BATTERY], src="UT+TOP")
shape(
    "screen_glass",
    dict(inset=[[0, -0.6], [0, -0.12], [0.1, 0]], w=float(T["F386"].w), d=float(T["F386"].h), r=1.3, colour="#0a0a0b"),
    dict(
        box=[float(T["F387"].w), float(T["F387"].h), 0.04],
        at=[r2(T["F387"].x - T["F386"].x), r2(T["F387"].y - T["F386"].y), -0.02],
        colour="#141517",
    ),
    base="top face: the glass lies level with it",
    src="UT+REAL_FR",
)


# plates with the openings of everything that stands in them
def openings(x0, y0, x1, y1):
    cx, cy, out = (x0 + x1) / 2, (y0 + y1) / 2, []
    for it in P.items:
        if it.get("face") not in (None, "top") or it.get("points") or it.get("axis") or it["part"] in ("key_cross", "pitch_cap"):
            continue  # the slot of the pitch cap lies in the sunk field, not in the plate
        x, y = (it["a"], it["b"]) if it.get("face") else (it["x"], it["y"])
        q = P.parts[it["part"]]["dims"]
        s = (it.get("kw") or {}).get("slot") or {}
        if not (x0 < x < x1 and y0 < y < y1):
            continue
        if "opening_dia" in q:
            out.append(circle(q["opening_dia"], x - cx, y - cy))
        elif "opening_w" in q:
            out.append(rim(q["opening_w"], q["opening_d"], q.get("opening_corner_r", 0.5), x - cx, y - cy))
        elif "y0" in s:
            out.append(rim(s["w"], s["y1"] - s["y0"], 0.3, s["x"] - cx, (s["y0"] + s["y1"]) / 2 - cy))
        elif "x0" in s:
            out.append(rim(s["x1"] - s["x0"], s["w"], 0.3, (s["x0"] + s["x1"]) / 2 - cx, s["y"] - cy))
    return out


for id, x0, y0, x1, y1 in (
    ("panel_upper_left", 2.76, 2.54, 115.45, 115.39),
    ("panel_upper_right", 295.55, 2.54, 408.24, 115.39),
    ("panel_deck", 2.76, 117.33, 126.98, 271.85),
    ("panel_mixer", 128.96, 117.33, 282.04, 271.85),
):
    shape(id, dict(xy=rim(x1 - x0 - 0.66, y1 - y0 - 0.66, 0.4), holes=openings(x0, y0, x1, y1), h=1.0), src="UT+MIX")
# case: four leaning walls; everything that is cut out of them
YF = lambda z: float(D) - 0.88 * (z - 4.26) / 50.02  # front wall at this height
WX = lambda z: 0.88 * (z - 4.26) / 50.02  # how far a wall leans in at this height
slot_out = [[a, r2(25.3 - b)] for a, b in SLOT]
groove = lambda s: [
    dict(
        pts=[[r2(a - MY), z0], [r2(b - MY), z1], [r2(b - MY), z2], [r2(a - MY), z3]],
        d=6,
        at=[r2(s * (float(MX) - WX((z0 + z1) / 2) - 0.5 + 3)), 0, 0],
        turn=90,
        cut=True,
    )
    for a, z0, b, z1, z2, z3 in (
        (2.1, 40.65, 116.9, 40.65, 41.15, 41.15),
        (116.75, 40.65, 130.45, 17.15, 17.65, 41.15),
        (130.3, 17.15, 272.8, 17.15, 17.65, 17.65),
    )
]
CASEZ = [[a, z] for a, z in CASE[:6]]
P.parts["case_shell"]["profile"] = dict(
    kind="solids",
    what="front elevation of the case from the desk up, x from the left edge: front_outline; the solids stand on the desk",
    front_outline=CASE,
    c="drw",
    src="QF+QR+UT+GP_END",
    tol=0.2,
)
shape(
    "case_shell",
    dict(inset=CASEZ, w=411.0, d=r2(D), r=1.5),
    dict(box=[404.2, 267.8, 60], r=1, at=[0, 0, 2], cut=True),
    dict(box=[406.26, 269.79, 10], r=1, at=[0, 0, 53.81], cut=True),
    dict(box=[408.0, 271.5, 1.05], r=1, at=[0, -0.02, 2.75], cut=True),
    dict(
        pts=[
            [-188.7, 1.0],
            [188.7, 1.0],
            [188.7, 49.8],
            [188.26, 50.86],
            [187.2, 51.3],
            [-187.2, 51.3],
            [-188.26, 50.86],
            [-188.7, 49.8],
        ],
        d=14,
        at=[0, r2(-float(MY)), 0],
        cut=True,
    ),
    *[
        dict(
            pts=[[r2(a), z] for a, z in slot_out], d=14, at=[s * 205.5, r2(20.465 + 10.42 * k - float(MY)), 0], turn=90, cut=True
        )
        for s in (-1, 1)
        for k in range(10)
    ],
    *groove(-1),
    *groove(1),
    *[
        dict(
            pts=[
                [r2(s * (205.5 - WX(z) - 0.03)), z],
                [r2(s * (205.5 - WX(z) - 0.03)), r2(z - k * 0.02)],
                [r2(s * (205.5 - WX(z) - 2.4)), r2(z - k * dz)],
                [r2(s * (205.5 - WX(z) - 3.2)), r2(z - k * dz)],
                [r2(s * (205.5 - WX(z) - 3.2)), z],
            ],
            d=112.0,
            at=[0, r2(67.36 - float(MY)), 0],
        )
        for s in (-1, 1)
        for z, dz, k in ((33.5, 0.86, 1), (17.1, 0.95, -1))
    ],
    dict(
        inset=[[0, -1], [0, 0.05], [1.5, 1.5], [1.5, 6]],
        w=29.05,
        d=6.0,
        r=1.7,
        at=[r2(155.95 - 205.5), r2(YF(24.5) - float(MY)), 24.5],
        axis=[0, -1, 0],
        cut=True,
    ),
    *[
        dict(cyl=[6.3, 6], at=[r2(F[a].x - 205.5), r2(YF(float(F[a].z)) - float(MY) - 2.6), r2(F[a].z)], axis=[0, 1, 0], cut=True)
        for a in ("F3155", "F3156", "F3158")
    ],
    *[
        dict(cyl=[dia, 12], at=[r2(F[a].x - 205.5), r2(YF(float(F[a].z)) - float(MY) - 6), r2(F[a].z)], axis=[0, 1, 0], cut=True)
        for a, dia in (("F2039", 9.4), ("F3157", 5.6))
    ],
    base="desk",
    src="QF+QR+UT+GP_END",
    kind="solids",
)
RX = lambda x: r2(205.5 - x)
RZ = lambda z: r2(27.05 - z)
rear_at = lambda id: next((float(i["a"]), float(i["b"])) for i in P.items if i["id"] == id)
SHEET_HOLES = [circle(2.42, RX(float(i["a"])), RZ(float(i["b"])), 14) for i in P.items if i["part"] == "vent_hole"] + [
    circle(dia, RX(rear_at(i)[0]), RZ(rear_at(i)[1]))
    for i, dia in (
        ("rear.mic_1", 22.4),
        ("rear.mic_2", 22.4),
        ("rear.master_xlr_l", 20.6),
        ("rear.master_xlr_r", 20.6),
        ("rear.aux_l", 9.6),
        ("rear.aux_r", 9.6),
        ("rear.master_rca_l", 9.6),
        ("rear.master_rca_r", 9.6),
        ("rear.booth_l", 11.4),
        ("rear.booth_r", 11.4),
        ("rear.power", 10.51),
    )
]
SHEET_HOLES += [
    rim(w, h, r, RX(rear_at(i)[0]), RZ(rear_at(i)[1] + dz))
    for i, w, h, r, dz in (
        ("rear.power_in", 9.37, 11.35, 0.7, 0),
        ("rear.link", 15.3, 13.0, 0.3, 0.05),
        ("rear.usb_media", 13.6, 6.2, 0.3, 0),
        ("rear.usb_b", 11.2, 9.86, 0.3, 0),
        ("rear.stereo_mono", 4.76, 7.47, 0.3, 0),
        ("rear.lock", 8.28, 12.4, 4.1, 0.03),
    )
]
BEND = [[22.75, 0], [22.75, 1.0], [23.21, 0.93], [23.63, 0.71], [23.96, 0.38], [24.16, 0]]  # [down, out]: 1.5 mm radius
shape(
    "rear_panel",
    dict(
        xy=[
            [-188.1, 22.76],
            [-188.1, -23.2],
            [-187.81, -23.91],
            [-187.1, -24.2],
            [187.1, -24.2],
            [187.81, -23.91],
            [188.1, -23.2],
            [188.1, 22.76],
        ],
        holes=SHEET_HOLES,
        h=1.0,
    ),
    dict(pts=BEND, d=376.2, turn=90),
    base="inner side of the sheet, 2.45 behind the rear edge; height runs out of the wall",
    src="QR+REAR",
    tol=0.3,
)
shape(
    "vent_hole",
    dict(cyl=[2.6, 0.1], at=[0, 0, -1.2], colour="#040404"),
    base="outer side of the sheet; the black disc closes the hole from behind",
    src="QR+REAR",
)
# end slot: the outline of the slot turned upright; across it lie a wide rounded slope, a black slit and a narrow slope
shape(
    "end_slot",
    dict(box=[5.6, 21.9, 0.2], at=[0, 0, -2.75], colour="#040405"),
    dict(
        pts=[[-2.66, -0.12], [-2.66, -2.7], [-0.31, -2.7], [-0.31, -2.3], [-1.15, -0.95], [-1.95, -0.35]],
        d=21.9,
        colour="#141416",
    ),
    dict(pts=[[2.66, -0.12], [2.66, -2.7], [1.39, -2.7], [1.39, -2.3], [1.8, -0.95], [2.5, -0.17]], d=21.9, colour="#141416"),
    what="21.9 long on purpose; the slopes of both ends belong to the case: the slanted ends run into the case wall, which cuts them level",
    base="end wall; own up = along the slot, left = its lower rear side",
    c="photo",
    src="GP_END",
    tol=0.4,
)
shape("bottom_plate", dict(xy=rim(406.6, 270.2, 1.0), h=1.0), c="photo", src="GP_BOTTOM", tol=0.5)
shape("foot", dict(inset=[[0.3, 0], [0.09, 0.09], [0, 0.3], [0, 2.8]], w=26.04, d=26.0, r=2.56), src="QF+GP_BOTTOM")


def pan(dia, h, arm=0.9):
    return [
        dict(
            rz=[
                [0, -0.5],
                [dia / 2, -0.5],
                [dia / 2, r2(0.35 * h)],
                [r2(dia * 0.46), r2(0.68 * h)],
                [r2(dia * 0.36), r2(0.92 * h)],
                [r2(dia * 0.24), h],
                [0, h],
            ]
        ),
        *[dict(box=[*b, 2], at=[0, 0, r2(h - 0.75)], cut=True) for b in ((r2(dia * 0.62), arm), (arm, r2(dia * 0.62)))],
    ]


shape("screw_bottom", *pan(5.3, 1.75), src="QF+GP_BOTTOM")
shape("screw_rear", *pan(5.3, 2.0), src="Z_REAR+REAL_REAR")
shape(
    "screw_front",
    dict(rz=[[0, -2.65], [2.7, -2.65], [2.7, -2.25], [2.5, -1.98], [1.9, -1.84], [0, -1.8]]),
    *[dict(box=[*b, 2], at=[0, 0, -2.5], cut=True) for b in ((3.3, 0.8), (0.8, 3.3))],
    base="outer side of the front wall; the head lies in a hole that is cut into the case",
    c="photo",
    src="Z_FRONT+REAL_FR",
    tol=0.4,
)


# sockets: base = outer side of the wall; heights below 0 lie inside the unit
def hexnut(af, h, at=0.0, bore=8.6, first=30):
    c, f = af / math.sqrt(3), af / 2
    drop = r2((c - 0.97 * f) * math.tan(math.radians(30)))  # corners broken off at 30 degrees
    return dict(
        xy=[polar(c, first + 60 * i) for i in range(6)],
        holes=[circle(bore)],
        h=h,
        at=[0, 0, at],
        within=dict(rz=[[0, 0], [r2(c + 0.1), 0], [r2(c + 0.1), r2(h - drop)], [r2(0.97 * f), h], [0, h]], at=[0, 0, at]),
    )


black = lambda w, h, z: dict(box=[w, h, 0.2], at=[0, 0, z], colour="#040405")
shape(
    "phones_635",
    dict(rz=[[4.6, 0], [7.57, 0], [7.57, 0.65], [7.42, 0.8], [4.6, 0.8], [4.6, 0]]),
    hexnut(12.0, 2.0, 0.8),
    dict(rz=[[3.255, -9], [4.37, -9], [4.37, 3.75], [4.02, 4.1], [3.5, 4.1], [3.255, 3.85], [3.255, -9]]),
    dict(cyl=[6.6, 0.2], at=[0, 0, -8.9], colour="#040405"),
    dict(box=[1.2, 0.35, 5], at=[1.9, 1.9, -8.7], turn=45, colour="#c9a14a", metal=True),
    src="QF+TOP",
)
shape(
    "phones_35",
    dict(rz=[[1.72, -8], [3.22, -8], [3.22, 0.15], [3.05, 0.3], [2.78, 0.3], [2.6, 0.12], [1.72, 0.12], [1.72, -8]]),
    dict(cyl=[3.6, 0.2], at=[0, 0, -7.9], colour="#040405"),
    src="QF+REAL_FR",
)
shape(
    "sd_slot",
    dict(box=[26.3, 3.2, 0.2], at=[0, 0, -5.5], colour="#040405"),
    dict(box=[25.8, 2.7, 0.3], at=[0, 0, -3.4], colour="#0c0c0d"),
    base="front wall; the sloped mouth itself is cut into the case",
    src="QF+HERO",
    tol=0.4,
)
CSIGN = [polar(2.4, a) for a in range(38, 323, 15)] + [polar(1.87, a) for a in range(322, 37, -15)]
shape(
    "power_button",
    dict(
        rz=[[0, -2], [4.615, -2], [4.615, 4.04], [4.45, 4.42], [3.955, 4.7], [3.6, 4.7], [3.4, 4.6], [0, 4.6]], colour="#8c8f93"
    ),
    dict(xy=CSIGN, h=0.04, at=[0, 0, 4.58], colour="#2a2b2e"),
    dict(box=[0.52, 2.5, 0.04], at=[0, -1.48, 4.58], colour="#2a2b2e"),
    src="QR+REAR+REAL_REAR",
    tol=0.5,
)
shape(
    "dc_jack",
    dict(box=[8.99, 11.06, 11.6], r=0.6, at=[0, 0, -12], colour="#0f0f10"),
    dict(cyl=[6.3, 12], at=[0, -0.97, -9.5], cut=True),
    dict(rz=[[0, -9.6], [0.99, -9.6], [0.99, -1.9], [0.7, -1.5], [0, -1.5]], at=[0, -0.97, 0], colour="#c6c8ca", metal=True),
    dict(box=[3.4, 0.25, 6], at=[0, 1.55, -8.9], colour="#b9bbbe", metal=True),
    src="QR+REAL_REAR+USED_REAR_A",
)
shape(
    "rj45",
    dict(box=[15.2, 12.9, 12.3], r=0.2, at=[0, -0.05, -12]),
    dict(box=[12.9, 10.1, 13], at=[-0.2, 0.45, -11.8], cut=True),
    dict(box=[12.95, 10.15, 11.6], at=[-0.2, 0.45, -11.9], colour="#0e0e10"),
    dict(box=[11.9, 7.8, 12], at=[0.1, -0.3, -10.8], cut=True),
    dict(box=[6.3, 4.1, 12], at=[0.1, 2.45, -10.8], cut=True),
    dict(box=[4.1, 1.15, 12], at=[0.1, 4.9, -10.8], cut=True),
    dict(box=[11.6, 11, 0.2], at=[0.1, 0, -10.9], colour="#040405"),
    *[
        tube(
            [(0.1 + 1.02 * (k - 3.5), -4.1, -1.2), (0.1 + 1.02 * (k - 3.5), -3.6, -3), (0.1 + 1.02 * (k - 3.5), -1.4, -9)],
            0.34,
            colour="#c9a14a",
            metal=True,
        )
        for k in range(8)
    ],
    dict(box=[3.2, 1.98, 0.36], at=[-5.4, 4.5, 0], colour="#35c84a", glow=0.5),
    dict(box=[3.2, 1.98, 0.36], at=[5.1, 4.5, 0], colour="#d9c01c", glow=0.5),
    src="QR+REAR+REAL_REAR",
    tol=0.3,
)
shape(
    "usb_a",
    dict(box=[13.55, 6.15, 13], r=0.4, at=[0, 0, -13.4]),
    dict(box=[12.4, 5.12, 14], r=0.2, at=[0, 0, -12.8], cut=True),
    dict(box=[12.4, 5.1, 0.2], at=[0, 0, -12.7], colour="#040405"),
    dict(xy=rim(12.38, 5.1, 0.2), holes=[rim(12.0, 4.72, 0.15)], h=10.6, at=[0, 0, -12.6], colour="#0b0b0c"),
    dict(box=[10.5, 1.25, 10.5], at=[0.05, -0.7, -12.6], colour="#0c0c0d"),
    *[dict(box=[1.0, 0.12, 8], at=[r2(0.05 + 2.4 * (k - 1.5)), 0, -10.5], colour="#c9a14a", metal=True) for k in range(4)],
    src="QR+REAL_REAR",
)
shape(
    "usb_b",
    dict(box=[11.13, 9.81, 13], r=0.3, at=[0, 0, -13.4]),
    dict(
        xy=[[-4.6, 4.37], [4.6, 4.37], [4.6, -3.4], [3.6, -4.35], [-3.6, -4.35], [-4.6, -3.4]], h=14, at=[0, 0, -12.8], cut=True
    ),
    dict(
        xy=[[-4.62, 4.39], [4.62, 4.39], [4.62, -3.41], [3.61, -4.37], [-3.61, -4.37], [-4.62, -3.41]],
        holes=[[[-4.3, 4.05], [4.3, 4.05], [4.3, -3.27], [3.47, -4.05], [-3.47, -4.05], [-4.3, -3.27]]],
        h=8.6,
        at=[0, 0, -9.4],
        colour="#d9431a",
    ),
    dict(box=[9.2, 8.7, 0.2], at=[0, 0, -9.0], colour="#b93a16"),
    dict(box=[5.93, 3.73, 7.3], at=[0, 0, -9.0], colour="#e0481c"),
    src="QR+REAL_REAR",
)
SECT = lambda r0, r1, a: [polar(r1, -a + a / 4 * i) for i in range(9)] + [polar(r0, a - a / 4 * i) for i in range(9)]
shape(
    "combo_jack",
    dict(rz=[[10.0, -9], [12.01, -9], [12.01, 5.0], [11.86, 5.4], [11.5, 5.6], [10.4, 5.6], [10.0, 5.2], [10.0, -9]]),
    dict(xy=SECT(9.8, 11.1, 21), h=9, at=[0, 0, -3], cut=True),
    dict(box=[3.0, 1.9, 1.5], at=[0, -11.6, 0.5], cut=True),
    dict(box=[2.3, 0.4, 0.9], at=[0, -11.3, 0.8], colour="#c9cbcd", metal=True),
    dict(xy=SECT(9.95, 11.0, 19), h=4, at=[0, 0, -1.5], colour="#0c0c0d"),
    dict(rz=[[0, -9], [7.85, -9], [7.85, 4.3], [7.6, 4.6], [7.35, 4.5], [0, 4.5]], colour="#222326"),
    dict(cyl=[6.5, 14], at=[0, 0, -8], cut=True),
    *[dict(cyl=[2.7, 14], at=[a, b, -8], cut=True) for a, b in ((-4.05, 0), (4.05, 0), (0, 3.95))],
    dict(cyl=[20.2, 0.3], at=[0, 0, -8.6], colour="#050506"),
    dict(box=[2.6, 0.5, 0.3], at=[0, 9.2, 3.2], colour="#b9bbbe", metal=True),
    *[dict(box=[0.6, 0.35, 5], at=[a, 5.0, -7.9], colour="#d2a24c", metal=True) for a in (-0.75, 0.75)],
    src="QR+REAL_REAR+USED_REAR_B",
    tol=0.4,
)
for id, c in (("rca_white", "#e6e6e2"), ("rca_red", "#c4232b")):
    shape(
        id,
        dict(rz=[[4.1, 0], [5.85, 0], [5.85, 0.5], [5.6, 0.7], [4.1, 0.7], [4.1, 0]], colour="#c9a14a", metal=True),
        dict(
            rz=[[3.65, -4], [4.0, -4], [4.0, 6.7], [4.17, 6.85], [4.17, 7.45], [3.95, 7.7], [3.65, 7.7], [3.65, -4]],
            colour="#c9a14a",
            metal=True,
        ),
        dict(rz=[[1.9, -4], [3.66, -4], [3.66, 6.9], [2.95, 7.4], [1.9, 7.4], [1.9, -4]], colour=c),
        dict(rz=[[1.65, -4], [1.92, -4], [1.92, 7.1], [1.65, 6.8], [1.65, -4]], colour="#0d0c0b"),
        dict(cyl=[3.9, 0.2], at=[0, 0, -3.8], colour="#040405"),
        src="QR+REAL_REAR",
        tol=0.4,
    )
shape(
    "booth_jack",
    dict(rz=[[4.7, 0], [8.53, 0], [8.53, 0.6], [8.35, 0.8], [4.7, 0.8], [4.7, 0]]),
    hexnut(14.0, 2.8, 0.8, 11.0),
    dict(rz=[[3.275, -8], [5.55, -8], [5.55, 6.6], [4.95, 7.2], [4.75, 7.3], [3.85, 7.3], [3.275, 6.8], [3.275, -8]]),
    *[tube([(*polar(6.3, a), 3.4), (*polar(6.3, a), 9.0)], 2.4, cut=True) for a in range(0, 360, 30)],
    dict(cyl=[6.7, 0.2], at=[0, 0, -7.9], colour="#040405"),
    src="QR+REAL_REAR",
    tol=0.5,
)
shape(
    "xlr_male",
    dict(
        rz=[
            [8.05, -10],
            [10.2, -10],
            [10.2, 0],
            [11.055, 0],
            [11.055, 0.9],
            [10.9, 1.25],
            [10.55, 1.4],
            [8.35, 1.4],
            [8.05, 1.1],
            [8.05, -10],
        ],
        colour="#2a2b2d",
    ),
    dict(box=[2.4, 2.2, 9], at=[0, -8.6, -7], cut=True),
    dict(cyl=[16.3, 0.3], at=[0, 0, -9.9], colour="#050506"),
    *[
        dict(
            rz=[[0, -9.8], [1.2, -9.8], [1.2, -1.6], [0.85, -1.05], [0.35, -0.85], [0, -0.85]],
            at=[a, b, 0],
            colour="#d2a24c",
            metal=True,
        )
        for a, b in ((-4.05, 0.02), (4.05, 0.02), (0, 3.97))
    ],
    dict(box=[1.5, 0.5, 8.0], at=[3.8, 5.3, -9.8], turn=-40, colour="#c9a14a", metal=True),
    src="QR+REAL_REAR",
    tol=0.4,
)
shape(
    "mono_switch",
    dict(box=[4.76, 7.47, 0.2], at=[0, 0, -3.0], colour="#060607"),
    dict(box=[3.88, 3.95, 2.8], at=[0, -1.08, -2.9], colour="#2a2b2d"),
    *[dict(box=[4.4, 0.35, 0.6], at=[0, r2(-1.08 + b), -0.4], cut=True) for b in (-1.2, -0.4, 0.4, 1.2)],
    src="QR+REAL_REAR",
    tol=0.4,
)
shape(
    "lock_slot",
    dict(xy=rim(8.28, 12.4, 4.13), h=5, at=[0, 0, -5], colour="#1b1c1e"),
    dict(inset=[[1.03, -1.2], [1.03, -1.0], [0, 0.02], [0, 1]], w=8.28, d=12.4, r=4.13, cut=True),
    dict(xy=rim(3.0, 7.0, 0.3), h=8, at=[0, 0, -4.8], cut=True),
    dict(box=[3.0, 7.0, 0.1], at=[0, 0, -4.8], colour="#030304"),
    src="QR+REAL_REAR",
)
# cable clamp, side outline [how far below the middle, how far out of the sheet]: plate with the round end 3.0 off the sheet, bent out into a lip that holds the cable
CLAMP = [
    [-7.7, 3.0],
    [-7.7, 5.3],
    [1.5, 5.3],
    [2.1, 5.55],
    [3.2, 6.95],
    [3.9, 7.4],
    [7.2, 7.4],
    [7.7, 6.95],
    [7.7, 5.6],
    [4.4, 5.4],
    [3.6, 4.8],
    [2.5, 3.4],
    [1.9, 3.0],
]
ARCH = [[r2(4.54 * math.cos(math.radians(a))), r2(-3.16 - 4.54 * math.sin(math.radians(a)))] for a in range(0, 181, 10)] + [
    [-4.54, 7.8],
    [4.54, 7.8],
]
shape(
    "cable_clamp",
    dict(pts=CLAMP, d=9.08, turn=90, within=dict(xy=ARCH, h=12), round=0.3),
    dict(cyl=[3.4, 12], at=[-0.01, -3.3, 0], cut=True),
    base="outer side of the rear sheet",
    c="photo",
    src="QR+REAR+TOPOLD+REAL_RL",
    tol=0.7,
)
KNURL = [polar(r, 9.0 * k + a) for k in range(40) for r, a in ((3.72, 0), (4.0, 3.0), (4.0, 6.0))]
shape(
    "clamp_nut",
    dict(xy=KNURL, h=4.8, within=dict(rz=[[0, 0], [3.75, 0], [4.05, 0.35], [4.05, 4.35], [3.6, 4.8], [0, 4.8]])),
    dict(rz=[[0, -0.1], [1.5, -0.1], [1.5, 4.3], [1.95, 4.9], [0, 4.9]], cut=True),
    base="outer side of the clamp plate, 5.3 out of the sheet",
    c="photo",
    src="QR+REAL_RL+REAL_REAR",
    tol=0.6,
)
shape(
    "clamp_washer",
    dict(rz=[[1.6, 0], [3.5, 0], [3.5, 0.5], [1.6, 0.5], [1.6, 0]]),
    base="outer side of the rear sheet",
    c="photo",
    src="USED_REAR_A",
    tol=0.3,
)
shape(
    "clamp_hex_nut",
    dict(hexnut(5.7, 2.5, 0, 3.0, 0), round=0.15),
    base="outer side of the washer",
    c="photo",
    src="USED_REAR_A",
    tol=0.4,
)
shape(
    "clamp_stud",
    dict(
        rz=[[0, -1.5]]
        + [[r2(1.5 - 0.26 * (i % 2)), r2(-1.5 + 0.25 * i)] for i in range(49)]
        + [[1.2, 10.75], [0.95, 10.9], [0, 10.9]]
    ),
    base="outer side of the rear sheet",
    c="photo",
    src="USED_REAR_A",
    tol=0.5,
)

# ==== the single pieces at spare part shops =================================================================================
# more pictures of the same pieces: large pictures of the Prime Go+ (same mouldings, other colours) and close-ups of a used black unit
ZF, ZR = (json.load(open(f"{RAW}/work/zcam-{n}.json")) for n in ("front", "rear"))


def spot(c, x, y, z):
    v = [a - b for a, b in zip((x - 205.5, float(D) / 2 - y, z), c["camera_position_mm"])]
    a, b, d = (sum(p * q for p, q in zip(row, v)) for row in c["rotation"])
    return c["centre_px"][0] + c["focal_px"] * a / d, c["centre_px"][1] + c["focal_px"] * b / d


def on_z(key, x0, z0, x1, z1):
    q = [spot(ZF, x, 274.1, z) if key == "Z_FRONT" else spot(ZR, x, SHEET, z) for x in (x0, x1) for z in (z0, z1)]
    return [max(0, round(f(p[i] for p in q))) for f, i in ((min, 0), (min, 1), (max, 0), (max, 1))]


def zt(what, x0, y0, x1, y1):
    return (
        "Z_TOP",
        what + " (Prime Go+, same piece, grey unit)",
        [round(104 + 16.76 * x0), round(144 + 16.76 * y0), round(104 + 16.76 * x1), round(144 + 16.76 * y1)],
    )


def zf(what, *b):
    return ("Z_FRONT", what + " (Prime Go+, same piece)", on_z("Z_FRONT", *b))


def zr(what, *b):
    return ("Z_REAR", what + " (Prime Go+, same piece)", on_z("Z_REAR", *b))


GOP = " (Prime Go+, same piece, grey unit)"
MORE = dict(
    case_shell=[
        ("Z_LEFT", "left end straight on" + GOP),
        ("Z_RIGHT", "right end straight on" + GOP),
        ("USED_LEFT", "front left corner and left end of a used black unit"),
        ("USED_RIGHT", "front right corner and right end of a used black unit"),
    ],
    top_cover=[zt("rough frame between the plates", 112, 100, 142, 130)],
    panel_upper_left=[("REAL_REAR", "the real plate with the mirror images of its knobs")],
    panel_deck=[("REAL_FR", "the real right deck plate")],
    screen_glass=[("USED_LITTOP", "the glass with a lit picture on a used black unit")],
    screw_front=[zf("three heads in their round holes", 52, 18, 118, 38), ("USED_FRONT", "the same screws on a used black unit")],
    screw_rear=[zr("all twelve heads", 155, 5, 385, 50)],
    end_slot=[
        ("USED_LEFT", "slots of the left end on a used black unit"),
        ("USED_RIGHT", "slots of the right end on a used black unit"),
    ],
    vent_hole=[zr("field of holes", 28, 34, 140, 50)],
    cable_clamp=[zr("clamp straight on", 22, 26, 40, 48)],
    clamp_nut=[zr("knurled nut straight on", 24, 34, 37, 46)],
    knob_small_black=[
        ("Z_FX", "LOW, MID and HIGH close up; on the Prime Go+ the flange at the foot is white, on the original black")
    ],
    knob_small_grey=[("Z_FX", "LEVEL knob close up" + GOP)],
    knob_fx=[("Z_FX", "both encoder knobs close up" + GOP)],
    knob_large=[("Z_FX", "WET/DRY close up" + GOP), ("Z_BROWSE", "both SWEEP FX knobs close up" + GOP)],
    knob_auto_loop=[("Z_JOG", "side and matt top of the knob" + GOP)],
    ring_auto_loop=[("Z_JOG", "the lit ring" + GOP), ("USED_LIT", "the lit rings on a used black unit")],
    knob_browse=[
        ("Z_BROWSE", "the same knob at 13 px per mm: matt dished top, flutes, flange" + GOP),
        zt("flutes and rim from above", 190, 127, 221, 158),
    ],
    ring_browse=[("Z_BROWSE", "the funnel ring, off" + GOP), ("USED_LIT", "the lit ring on a used black unit")],
    knob_front=[
        zf("three knobs from the front", 57, 16, 137, 40),
        ("USED_FRONT", "the three knobs close up on a used black unit"),
    ],
    key_on=[("Z_FX", "lit FX ON key close up" + GOP)],
    key_assign=[("Z_FX", "both lit keys close up" + GOP)],
    key_sync=[("Z_JOG", "the lit key" + GOP)],
    key_mode=[("Z_JOG", "four keys of the right deck" + GOP), ("USED_LIT", "the lit keys on a used black unit")],
    key_bend=[zt("both keys from above", 91, 250, 125, 262)],
    key_cue_channel=[("Z_BROWSE", "both keys, off" + GOP)],
    key_view=[("Z_BROWSE", "the key, off" + GOP), ("USED_METER", "the key on a used black unit, off")],
    key_shift=[("Z_BROWSE", "the key, off" + GOP), ("USED_METER", "the key on a used black unit, off")],
    pad=[("Z_JOG", "four pads with lit bars" + GOP), ("USED_LIT", "the pads with lit bars on a used black unit")],
    key_cue=[
        ("Z_JOG", "the lit key" + GOP),
        zt("rim, black top and grainy frame", 9, 243, 50, 270),
        ("USED_LIT", "the lit key on a used black unit"),
    ],
    key_play=[
        ("Z_JOG", "the lit key" + GOP),
        zt("rim, black top and grainy frame", 50, 243, 90, 270),
        ("USED_LIT", "the lit key on a used black unit"),
    ],
    **{
        k: [("Z_BROWSE", "all four keys at 13 px per mm" + GOP)]
        for k in ("key_back", "key_fwd", "key_load_1", "key_load_2", "key_cross")
    },
    key_sweep=[("Z_BROWSE", "A lit, B off, on both channels" + GOP)],
    key_vinyl=[("Z_JOG", "the key with its lit ring" + GOP), ("USED_LIT", "the lit key on a used black unit")],
    key_eject=[zt("the key from above", 383, 5, 401, 23)],
    fader_cap=[("Z_JOG", "side of the cap" + GOP)],
    crossfader_cap=[
        ("USED_METER", "a used black unit without the cap: steel stem in the slot"),
        zt("the cap from above", 178, 243, 233, 269),
    ],
    pitch_cap=[("Z_JOG", "the cap in its sunk field" + GOP), ("USED_FRONT", "the cap from the front on a used black unit")],
    pitch_field=[("Z_JOG", "the sunk field with its scale" + GOP)],
    jog_plate=[("Z_JOG", "the spun plate with its fan highlights" + GOP)],
    meter_window=[("USED_METER", "both columns on a used black unit, off")],
    battery_led=[("Z_FX", "the lit sign" + GOP)],
    phones_635=[zf("the socket straight on", 12, 18, 32, 38), ("USED_FRONT", "the socket on a used black unit")],
    phones_35=[zf("the socket straight on", 32, 18, 46, 34), ("USED_FRONT", "the socket on a used black unit")],
    sd_slot=[zf("the mouth straight on", 138, 17, 174, 34), ("USED_FRONT", "the mouth on a used black unit")],
    power_button=[zr("button straight on", 24, 8, 42, 27)],
    dc_jack=[zr("socket straight on", 38, 8, 56, 26)],
    usb_a=[zr("socket straight on", 74, 10, 94, 26)],
    usb_b=[zr("socket straight on", 92, 8, 110, 26)],
    combo_jack=[zr("both sockets straight on", 158, 8, 226, 45)],
    rca_white=[zr("sockets straight on", 228, 8, 294, 42)],
    rca_red=[zr("sockets straight on", 228, 8, 294, 42)],
    booth_jack=[zr("both jacks straight on", 253, 8, 277, 48)],
    xlr_male=[zr("both sockets straight on", 305, 8, 362, 42)],
    mono_switch=[zr("switch straight on", 292, 10, 309, 27)],
    lock_slot=[zr("slot straight on", 363, 10, 380, 33)],
)
for id, more in MORE.items():
    was = {(x.get("source"), json.dumps(x.get("box") or x.get("region"))) for x in P.parts[id]["references"]}
    P.parts[id]["references"] += [P.ref(r) for r in more]
BIG, GROOVE = "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/", "https://grooveparts.com/"
for ids, number, picture, page, shows, of in (
    (
        "jog_plate",
        "NP311DAM76",
        BIG + "original/products/781973/117229/NP311DAM76__48445.1706731369.png",
        IP + "wheel-plate-prime-go-np311dam76/",
        "round metal plate of the jog wheel",
        None,
    ),
    (
        "jog_plate",
        "NP311DAM76",
        GROOVE + "cdn/shop/files/NP311DAM76_9d4614a3-fcca-415f-897a-af7fe3ee2650.png?v=1749190952",
        GROOVE + "products/prime-go-np311dam76-jog-wheel-plate-top",
        "the same plate at a second shop",
        None,
    ),
    (
        "jog_rim",
        "PT11107104",
        GROOVE + "cdn/shop/files/PT11107104-a.png",
        GROOVE + "products/prime-go-pt11107104-jog-wheel",
        "toothed rim of the jog wheel, picture a of 3",
        None,
    ),
    (
        "jog_rim",
        "PT11107104",
        GROOVE + "cdn/shop/files/PT11107104-b.jpg?v=1749191239",
        GROOVE + "products/prime-go-pt11107104-jog-wheel",
        "toothed rim of the jog wheel, picture b of 3",
        None,
    ),
    (
        "jog_rim",
        "PT11107104",
        GROOVE + "cdn/shop/files/PT11107104-c.jpg",
        GROOVE + "products/prime-go-pt11107104-jog-wheel",
        "toothed rim of the jog wheel, picture c of 3",
        None,
    ),
    (
        ["screen_glass", "lcd"],
        "OTUMOH9522MD-T",
        BIG + "original/products/778937/116496/0TUM0H9522MD-T__35613.1664310961.png",
        IP + "7-inch-ctp-tft-assembly-lcd-display-otumoh9522md-t/",
        "touch glass and 7 inch display in one",
        None,
    ),
    (
        "key_sync",
        "PT1110619546",
        BIG + "original/products/782986/117617/PT1110619546__75594.1768330668.png",
        IP + "button-sync-denon-dj-pt1110619546/",
        "SYNC key",
        None,
    ),
    (
        "knob_fx",
        "PT11106675",
        BIG + "original/products/778771/116596/PT11106675__96245.1668018692.png",
        IP + "denon-knob-rotary-black-fx-select-fx-time-parameter-pt11106675/",
        "knob of FX SELECT and FX TIME/PARAMETER",
        None,
    ),
    (
        "fader_cap",
        "PT1110671101",
        BIG + "original/products/778915/116548/PT1110671101__38588.1666036858.png",
        IP + "knob-slide-channel-denon-pt1110671101/",
        "cap of the channel fader",
        None,
    ),
    (
        "knob_browse",
        "PT11106782",
        BIG + "original/products/778999/116989/PT11106782__12980.1683314353.png",
        IP + "jog-wheel-knob-main-denon-pt11106782/",
        "large browse knob",
        None,
    ),
):
    P.spare(ids, number, picture, page, shows, of)
for q in P.parts.values():  # the shop page alone is no longer needed where its picture is linked
    shown = {x.get("found_on") for x in q["references"] if x.get("source") == "spare part"}
    q["references"] = [x for x in q["references"] if x["url"] not in shown]


# ==== printing, top: read with a ruler on the maker's straight-on pictures of the final unit (+-0.1 to 0.3 mm) =====================
def say(t, x0, y0, x1, y1, src="TOP", dx=0.0, face="top", **k):
    P.print(
        "printed_text",
        [r2(x0 + dx), y0, r2(x1 + dx), y1],
        src,
        face=face,
        text=t,
        size_mm=r2(abs(y1 - y0)),
        color=k.pop("color", WHITE),
        **k,
    )


def line(points, w, src="TOP", dx=0.0, color=WHITE, face="top", **k):
    q = [[r2(x + dx), r2(y)] for x, y in points]
    P.print(
        "printed_line",
        [min(a for a, _ in q), min(b for _, b in q), max(a for a, _ in q), max(b for _, b in q)],
        src,
        face=face,
        points=q,
        line_mm=w,
        color=color,
        **k,
    )


def tag(t, x0, y0, x1, y1, letters, src="TOP", dx=0.0, **k):
    P.print(
        "printed_box",
        [r2(x0 + dx), y0, r2(x1 + dx), y1],
        src,
        text=t,
        text_color="#101011",
        color=WHITE,
        corner_r=0.35,
        letter_y=list(letters),
        size_mm=r2(letters[1] - letters[0]),
        note="white field with black letters: second use of the control with SHIFT",
        **k,
    )


def pill(x0, y0, x1, y1, src="TOP", dx=0.0):
    P.print(
        "printed_fill",
        [r2(x0 + dx), y0, r2(x1 + dx), y1],
        src,
        color=WHITE,
        corner_r=r2((y1 - y0) / 2),
        note='short bar with round ends: "hold the key"',
    )


def scale(cx, cy, r, dot, skip=(), big=None, src="TOP", face="top", **k):
    cx, cy = r2(cx), r2(cy)
    P.print(
        "printed_dots",
        [r2(cx - r), r2(cy - r), r2(cx + r), r2(cy + r)],
        src,
        face=face,
        centre=[cx, cy],
        r_mm=r,
        dot_mm=dot,
        angles_deg=[a for a in range(-150, 151, 30) if a not in skip and not (big and a == 0)],
        color=WHITE,
        note="angles from the rear edge (on the walls: from the top), clockwise",
        **k,
    )
    if big:
        P.print(
            "printed_dots",
            [r2(cx - 0.7), r2(cy - r - 0.7), r2(cx + 0.7), r2(cy - r + 0.7)],
            src,
            face=face,
            points=[[cx, r2(cy + (r if face != "top" else -r))]],
            dot_mm=big,
            color=WHITE,
            note="larger dot at the middle position",
        )


FIELD = "colour of the plate itself, not a print: it is listed so that a flat texture has it"
for n, (x0, y0, x1, y1), c in (
    ("upper left", (2.76, 2.54, 115.45, 115.39), "#17191b"),
    ("screen", (117.66, 4.19, 293.34, 114.95), "#0a0a0b"),
    ("upper right", (295.55, 2.54, 408.24, 115.39), "#17191b"),
    ("left deck", (2.76, 117.33, 126.98, 271.85), "#1c1e20"),
    ("mixer", (128.96, 117.33, 282.04, 271.85), "#1b1d1f"),
    ("right deck", (283.97, 117.33, 408.24, 271.85), "#1c1e20"),
):
    P.print(
        "printed_fill",
        [x0, y0, x1, y1],
        "UT",
        color="#070708",
        corner_r=0.5,
        note=f"{n}: the 0.33 mm dark groove round the plate",
    )
    P.print(
        "printed_fill",
        [r2(x0 + 0.33), r2(y0 + 0.33), r2(x1 - 0.33), r2(y1 - 0.33)],
        "UT",
        color=c,
        corner_r=0.3,
        note=f"{n}: {FIELD}",
    )
# upper left plate
P.brand([25.9, 9.5, 87.2, 14.2], "TOP", "maker name and logo")
P.print(
    "printed_icon", [96.3, 10.0, 102.7, 14.0], "TOP", icon="battery with a flash, lit green", color="#0bde13", of="fx.battery"
)
say("FX", 13.3, 23.4, 18.7, 26.4, "FX")
say("FX SELECT", 7.5, 45.9, 24.9, 48.1, "FX")
say("FX TIME/", 35.9, 45.9, 50.7, 48.1, "FX")
say("PARAMETER", 32.6, 49.0, 54.1, 51.3, "FX")
say("MIN", 59.7, 45.9, 65.3, 47.9, "FX")
say("MAX", 76.9, 45.9, 83.6, 47.9, "FX")
say("WET/DRY", 62.7, 49.3, 79.5, 51.6, "FX")
say("ASSIGN", 93.8, 35.4, 104.5, 37.6)
say("ON", 14.4, 55.3, 19.6, 57.6, "FX", color=FXBLUE, of="fx.on", on_key=True)
say("1", 98.4, 26.6, 99.8, 29.2, color=FXBLUE, of="fx.assign_1", on_key=True)
say("2", 98.0, 43.6, 100.4, 46.3, color=FXBLUE, of="fx.assign_2", on_key=True)
P.print(
    "printed_crescent",
    [60.8, 25.2, 83.7, 43.7],
    "FX",
    outer=dict(centre=[72.25, 36.65], r=11.45),
    inner=dict(centre=[71.7, 36.6], r=10.2),
    cut_below_y=43.7,
    color=WHITE,
    note="white crescent round WET/DRY: thin at MIN, thick at MAX; both ends are cut level at y 43.7",
)
P.print(
    "printed_arc",
    [60.8, 25.2, 83.7, 43.7],
    "FX",
    centre=[71.65, 36.6],
    arcs=[dict(a0=-128, a1=128, w0=0.47, w1=1.97)],
    r_inner=10.2,
    color=WHITE,
    note="the same crescent as a simple arc for a quick texture",
)
diamonds = [[r2(22.1 + 2.5 * i + (1.25 if j % 2 else 0)), r2(31.05 + 1.105 * j)] for j in range(11) for i in range(17)]
clear = (
    lambda x, y: min((x - 16.77) ** 2 + (y - 36.46) ** 2, (x - 44.29) ** 2 + (y - 36.46) ** 2) > 7.6**2
    and (x - 72.25) ** 2 + (y - 36.65) ** 2 > 11.7**2
    and x < 63.5
)
P.print(
    "printed_pattern",
    [22.1, 30.8, 63.0, 42.3],
    "FX",
    shape="upright diamonds 0.5 x 0.4 mm",
    step_mm=2.5,
    row_step_mm=1.105,
    rows=11,
    shift="every second row by 1.25 mm",
    color="#6b6b6d",
    stops_at="at the rings of the two encoders (7.6 mm from their axes) and at the white crescent of WET/DRY (11.5 mm from its centre)",
    note="dark grey on the close-up and on the real unit; the features picture shows them nearly white",
)
P.print(
    "printed_dots",
    [22.1, 30.8, 63.0, 42.3],
    "FX",
    points=[q for q in diamonds if clear(*q)],
    dot_mm=0.45,
    color="#6b6b6d",
    note="the same field as dots for a quick texture",
)
strip = lambda x0, x1: [[r2(x0 + 0.69 * i), y] for y in (66.7, 67.4, 68.05) for i in range(int((x1 - x0) / 0.69) + 1)]
for x0, x1 in ((8.36, 109.24), (300.91, 401.94)):
    P.print(
        "printed_dots",
        [r2(x0 - 0.16), 66.5, r2(x1 + 0.16), 68.2],
        "TOP+FX",
        points=strip(x0, x1),
        dot_mm=0.36,
        color=WHITE,
        note="parting line of three rows of 0.32 mm squares, 0.69 mm apart",
    )
# channel rows
for c, xs in ((1, (16.77, 44.29, 71.85, 99.34)), (2, (309.56, 337.06, 364.56, 392.08))):
    for i, x in enumerate(xs):
        scale(x, 82.47, 9.07, 0.77, big=1.35 if i else None)
for t, x0, x1, y0, y1 in (
    ("MIN", 7.6, 12.1, 92.1, 93.7),
    ("MAX", 21.9, 27.1, 92.1, 93.7),
    ("LEVEL", 12.1, 21.6, 95.0, 97.1),
    ("−∞", 35.2, 39.9, 92.6, 94.1),
    ("+6", 49.0, 52.8, 92.1, 94.1),
    ("LOW", 40.9, 47.8, 95.0, 97.1),
    ("−∞", 62.8, 67.5, 92.6, 94.1),
    ("+10", 76.1, 80.9, 92.1, 94.1),
    ("MID", 69.1, 74.9, 95.0, 97.1),
    ("−∞", 90.2, 95.0, 92.6, 94.1),
    ("+10", 103.6, 108.4, 92.1, 94.1),
    ("HIGH", 95.9, 103.5, 95.0, 97.1),
    ("MIN", 300.4, 304.9, 92.1, 93.7),
    ("MAX", 314.6, 319.9, 92.1, 93.7),
    ("LEVEL", 304.9, 314.4, 95.0, 97.1),
    ("−∞", 328.0, 332.7, 92.6, 94.1),
    ("+6", 341.9, 345.6, 92.1, 94.1),
    ("LOW", 333.7, 340.6, 95.0, 97.1),
    ("−∞", 355.5, 360.3, 92.6, 94.1),
    ("+10", 368.9, 373.6, 92.1, 94.1),
    ("MID", 361.9, 367.6, 95.0, 97.1),
    ("−∞", 382.9, 387.7, 92.6, 94.1),
    ("+10", 396.4, 401.1, 92.1, 94.1),
    ("HIGH", 388.6, 396.2, 95.0, 97.1),
    ("DECK 1", 50.8, 66.3, 108.0, 110.8),
    ("DECK 2", 343.3, 360.0, 108.0, 110.8),
):
    say(t, x0, y0, x1, y1)
# upper right plate
P.brand([320.3, 9.3, 373.6, 13.7], "TOP", "model name in the maker's lettering")
say("MIC 1", 306.0, 23.3, 314.3, 25.4, "MIC")
say("MIC 2", 332.9, 23.3, 342.2, 25.4, "MIC")
say("BOOTH", 358.6, 23.3, 370.1, 25.4, "MIC")
say("MASTER", 385.6, 22.5, 399.2, 24.5)
for i, x in enumerate((309.56, 337.11)):
    scale(x, 36.46, 8.72, 0.78, src="MIC")
    d = 27.55 * i
    say("−∞", 301.4, 45.9, 305.6, 47.3, "MIC", dx=d)
    say("+20", 313.1, 45.4, 318.0, 47.3, "MIC", dx=d)
    say("LEVEL", 305.2, 48.6, 314.4, 50.6, "MIC", dx=d)
    say("ON", 307.1, 55.2, 312.2, 57.6, "MIC", dx=27.6 * i, color=LIT, of=f"mic.on_{i + 1}", on_key=True)
scale(364.56, 36.46, 8.72, 0.78, skip=(30,), src="MIC")
say("−∞", 356.5, 45.9, 360.7, 47.3, "MIC")
say("+10", 368.2, 45.4, 372.3, 47.3, "MIC")
say("LEVEL", 360.2, 48.6, 369.4, 50.6, "MIC")
scale(392.08, 36.43, 10.85, 0.8, skip=(30,))
say("−∞", 382.7, 48.4, 387.1, 49.8)
say("+10", 396.9, 48.2, 401.1, 50.0)
say("LEVEL", 387.4, 50.4, 396.7, 52.6)
for cx, cy, r in ((364.56, 36.46, 8.72), (392.08, 36.43, 10.85)):
    x, y = cx + r * 0.5, cy - r * 0.866
    P.print(
        "printed_arc",
        [r2(x - 0.65), r2(y - 0.65), r2(x + 0.65), r2(y + 0.65)],
        "MIC+TOP",
        centre=[r2(x), r2(y)],
        r_outer=0.65,
        arcs=[dict(a0=0, a1=360, w0=0.3, w1=0.3)],
        color=WHITE,
        note="open ring in place of the dot at 30 degrees: 0 dB",
    )
tag("TALKOVER", 303.5, 62.1, 315.15, 64.35, (62.6, 64.0), "MIC")
P.print(
    "printed_frame",
    [379.0, 23.4, 405.5, 49.5],
    "TOP",
    color=WHITE,
    line_mm=0.6,
    corner_r=2.0,
    title="MASTER",
    gaps_top=[[384.7, 400.1]],
    lower_pieces=[[379.0, 382.0], [402.9, 405.5]],
    note="rounded frame round MASTER, open behind the word and in front of the scale",
)
say("▲", 390.5, 11.8, 393.9, 14.05, "UT+TOP", of="master.eject", on_key=True, note="eject sign: triangle")
P.print(
    "printed_fill",
    [390.45, 14.65, 393.85, 15.45],
    "UT+TOP",
    color=WHITE,
    corner_r=0.1,
    of="master.eject",
    on_key=True,
    note="eject sign: bar",
)
# decks
for dx in (0.0, float(DX)):
    for t, x0, x1, c in (
        ("HOT CUE", 9.2, 21.7, CYAN),
        ("LOOP", 34.1, 42.3, GREEN),
        ("ROLL", 57.1, 64.8, CYAN),
        ("BANK", 79.3, 87.9, WHITE),
    ):
        say(t, x0, 125.8, x1, 127.45, "PADS", dx=dx, color=c, on_key=True)
    P.print(
        "printed_frame",
        [r2(76.35 + dx), 124.4, r2(91.1 + dx), 129.0],
        "PADS",
        color=WHITE,
        line_mm=0.5,
        corner_r=0.8,
        on_key=True,
        note="frame on the BANK key round its word",
    )
    line([[6.75, 133.33], [92.1, 133.33]], 0.45, "PADS", dx=dx)
    say("AUTO LOOP", 101.3, 127.3, 120.6, 129.4, dx=dx)
    tag("JUMP | MOVE", 100.6, 151.6, 121.4, 155.0, (152.5, 154.2), dx=dx)
    say("SYNC", 107.3, 164.0, 114.7, 165.6, dx=dx, color=GREEN, on_key=True)
    pill(102.6, 170.8, 105.9, 171.9, dx=dx)
    say("KEY SYNC", 107.1, 170.5, 118.8, 172.1, dx=dx)
    line([[98.3, 184.7], [98.3, 209.4]], 0.4, dx=dx)
    line([[98.3, 211.6], [98.3, 236.1]], 0.4, dx=dx)
    line([[96.8, 210.5], [99.9, 210.5]], 0.6, dx=dx, note="centre mark of the pitch scale")
    say("▲", 97.5, 182.5, 99.2, 184.0, dx=dx)
    say("▼", 97.5, 236.9, 99.2, 238.4, dx=dx)
    say("−", 94.6, 183.1, 96.5, 183.7, dx=dx)
    say("+", 94.6, 236.6, 96.5, 238.4, dx=dx)
    P.print(
        "recess",
        [r2(100.45 + dx), 180.4, r2(121.5 + dx), 240.4],
        "UT",
        corner_r=2.0,
        color="#0b0c0d",
        depth_mm=1.5,
        depth_tag="est",
        note="sunk field of the pitch fader: outer edge",
    )
    P.print(
        "printed_line",
        [r2(101.7 + dx), 181.8, r2(120.3 + dx), 239.1],
        "UT",
        color="#2a2c2e",
        note="grey floor of the sunk field (a colour, not a print); its scale is in the control entry",
    )
    P.print(
        "printed_line", [r2(109.57 + dx), 184.5, r2(112.43 + dx), 236.0], "TOP", color="#040404", note="slot of the pitch fader"
    )
    say("VINYL", 84.2, 225.4, 92.2, 227.2, dx=dx)
    pill(82.8, 239.9, 86.0, 240.9, dx=dx)
    say("GRID", 86.6, 238.5, 92.1, 240.3, dx=dx)
    say("EDIT", 86.8, 240.7, 91.9, 242.4, dx=dx)
    P.print(
        "printed_arc",
        [r2(85.5 + dx), 230.7, r2(90.5 + dx), 235.7],
        "TOP",
        centre=[r2(88.01 + dx), 233.22],
        r_outer=2.5,
        arcs=[dict(a0=0, a1=360, w0=0.8, w1=0.8)],
        color=BLUE,
        on_key=True,
        note="lit ring on the VINYL key",
    )
    say("PITCH BEND", 98.2, 247.6, 117.4, 249.8, dx=dx)
    say("−", 97.6, 255.5, 100.5, 256.2, dx=dx, on_key=True)
    say("+", 115.4, 254.4, 118.2, 257.2, dx=dx, on_key=True)
    tag("RANGE", 102.4, 262.2, 113.2, 265.5, (263.0, 264.7), dx=dx)
    say("CUE", 21.6, 253.5, 36.6, 258.5, dx=dx, on_key=True)
    say("►", 62.05, 253.9, 66.45, 258.2, dx=dx, color="#0cff7a", on_key=True, note="play and pause sign: triangle")
    line(
        [[68.5, 258.25], [70.55, 253.95]],
        1.15,
        dx=dx,
        color="#0cff7a",
        on_key=True,
        note="play and pause sign: slash with round ends",
    )
    for a, b in ((72.85, 74.7), (75.75, 77.4)):
        P.print(
            "printed_fill",
            [r2(a + dx), 254.0, r2(b + dx), 258.1],
            "TOP",
            color="#0cff7a",
            corner_r=0.35,
            on_key=True,
            note="play and pause sign: bar",
        )
# mixer
for i in (0, 1):
    d = 106.1 * i
    cx = 152.6 + d
    say("SWEEP FX", 145.1, 141.2, 160.0, 143.3, "MIX", dx=d)
    say("A", (140.7, 246.75)[i], 148.0, (144.3, 250.15)[i], 151.2, "MIX", color=GREEN, on_key=True)
    say("B", (160.9, 266.9)[i], 148.0, (164.3, 270.1)[i], 151.2, "MIX", color=GREEN, on_key=True)
    say("CUE", 148.5, 163.7, 156.4, 166.1, "MIX", dx=(0, 106.0)[i], on_key=True)
    P.print(
        "printed_crescent",
        [r2(cx - 11.4), 120.5, r2(cx + 11.4), 139.5],
        "MIX",
        outer=dict(centre=[r2(cx), 131.9], r=11.4),
        inner=dict(centre=[r2(cx), 130.7], r=9.8),
        cut_below_y=139.5,
        color=WHITE,
        note="white crescent round SWEEP FX: thin at the middle, thick at both ends; both ends are cut level at y 139.5",
    )
    P.print(
        "printed_arc",
        [r2(cx - 11.4), 120.5, r2(cx + 11.4), 139.5],
        "MIX",
        centre=[r2(cx), 130.7],
        arcs=[dict(a0=-132, a1=0, w0=2.4, w1=0.4), dict(a0=0, a1=132, w0=0.4, w1=2.4)],
        r_inner=9.8,
        color=WHITE,
        note="the same crescent as two simple arcs for a quick texture",
    )
    line([[135.9 + d, 156.93], [168.9 + d, 156.93]], 0.45, "MIX")
    P.print(
        "printed_line",
        [(151.2, 257.2)[i], 184.2, (153.8, 260.0)[i], 236.8],
        "MIX",
        color="#040404",
        note="slot of the channel fader",
    )
for x in (173.3, 237.4):
    P.print(
        "printed_dots",
        [r2(x - 0.85), 122.3, r2(x + 0.85), 244.4],
        "MIX",
        points=[[r2(x + 0.69 * a), r2(122.5 + 0.69 * j)] for a in (-1, 0, 1) for j in range(177)],
        dot_mm=0.36,
        color=WHITE,
        note="parting line of three columns of 0.32 mm squares, 0.69 mm apart",
    )
for t, x0, y0, x1, y1 in (
    ("BACK", 183.5, 125.1, 193.7, 127.4),
    ("FWD", 219.4, 125.1, 227.7, 127.4),
    ("LOAD", 183.6, 158.2, 193.0, 160.5),
    ("LOAD", 218.8, 158.2, 228.2, 160.5),
    ("◄", 185.1, 153.9, 188.3, 156.6),
    ("►", 223.6, 153.9, 226.7, 156.6),
):
    say(t, x0, y0, x1, y1, "MIX", color="#8d919b", on_key=True)
say("VIEW", 201.9, 172.9, 209.5, 174.9, "MIX", on_key=True)
pill(197.5, 180.3, 200.7, 181.5, "MIX")
say("MENU", 201.5, 179.9, 211.1, 181.9, "MIX")
P.print(
    "printed_frame",
    [198.8, 190.4, 212.1, 194.2],
    "MIX",
    color=WHITE,
    line_mm=0.6,
    corner_r=0.8,
    on_key=True,
    note="frame on the SHIFT key round its word",
)
say("SHIFT", 201.4, 191.3, 209.6, 193.3, "MIX", on_key=True)
say("L", 192.2, 198.9, 193.7, 201.0, "MIX")
say("MASTER", 199.0, 198.9, 212.0, 201.0, "MIX")
say("R", 217.5, 198.9, 219.2, 201.0, "MIX")
for t, a, b, y0, y1 in (
    ("PEAK", (188.4, 195.0), (216.2, 222.7), 207.5, 209.2),
    ("0", (193.2, 194.8), (218.0, 219.6), 214.6, 216.3),
    ("−6", (191.1, 194.8), (216.1, 219.6), 221.6, 223.4),
    ("−10", (190.1, 194.8), (216.1, 220.7), 228.6, 230.3),
    ("−20", (189.8, 194.8), (216.1, 221.1), 235.9, 237.6),
):
    say(t, a[0], y0, a[1], y1, "MIX")
    say(t, b[0], y0, b[1], y1, "MIX")
say("dB", 203.8, 221.0, 207.7, 223.0, "MIX")
P.print("printed_line", [179.3, 254.8, 231.8, 257.4], "MIX", color="#040404", note="slot of the crossfader")
say("RECHARGEABLE", 255.6, 264.7, 277.5, 266.5, "MIX")
say("SMART DJ CONSOLE", 250.1, 267.5, 277.5, 269.3, "MIX")
P.brand([132.4, 263.6, 166.5, 270.1], "MIX", "name and sign of the maker's DJ software")
# prints that lie on a key: how high above the top face
for f in P.prints["top"]:
    if not f.get("on_key"):
        continue
    x, y = (f["rect"][0] + f["rect"][2]) / 2, (f["rect"][1] + f["rect"][3]) / 2
    on = min(
        (i for i in P.items if i["face"] == "top" and P.parts[i["part"]]["kind"] == "button"),
        key=lambda i: math.hypot(float(i["a"]) - x, float(i["b"]) - y),
    )
    f["level"] = r2(P.parts[on["part"]]["size"]["h"] - (0.45 if on["part"] == "key_eject" else 0)) + (
        0.05 if on["part"] in ("key_cue", "key_play") else 0
    )
    f["on"] = on["id"]
# front wall
word = lambda t, box, D_, face, **k: P.text(t, D_.box(*box), face=face, color=WHITE, **k)
for t, b in (
    ("HEADPHONES", (17, 40.2, 42.5, 43.6)),
    ("CUE MIX", (60.5, 40.2, 75.5, 43.6)),
    ("LEVEL", (90, 40.2, 102, 43.6)),
    ("AUX", (119, 40.2, 128.5, 43.6)),
    ("CUE", (57, 16.8, 66, 20.3)),
    ("MASTER", (70.5, 16.8, 84, 20.3)),
    ("−∞", (86.5, 16.8, 94.5, 20.3)),
    ("+10", (100, 16.8, 106.5, 20.3)),
    ("−∞", (114.5, 16.8, 122.5, 20.3)),
    ("+10", (128, 16.8, 134.5, 20.3)),
    ("SD", (154.9, 28.6, 160.5, 32.6)),
):
    word(t, b, F, "front")
for a in ("F2978", "F3126", "F471"):
    scale(
        F[a].x, F[a].z, 9.9, 0.75, skip=(30,) if a == "F471" else (), big=1.15 if a == "F2978" else None, src="QF", face="front"
    )
P.print(
    "printed_dots",
    [128.3, 37.3, 129.5, 38.5],
    "HERO+GP_FRONT",
    face="front",
    points=[[128.93, 37.89]],
    dot_mm=1.2,
    color=WHITE,
    note="larger dot of the AUX scale at 30 degrees (0 dB); the 2019 drawing has a normal dot there, the render and the photos of real units show the larger one",
)
line(
    [[151.89, 29.28], [151.89, 31.98], [153.62, 31.98], [154.08, 31.44], [154.08, 29.28], [151.89, 29.28]],
    0.28,
    "QF",
    face="front",
    note="memory card sign: outline with one cut corner",
)
say("▲", 152.43, 30.45, 153.46, 30.96, "QF", face="front", note="memory card sign: small triangle")
P.brand([280, 26.1, 389.8, 34.0], "QF", "maker logo", face="front")
DASH = "one dash of the dotted bracket that ties both headphone jacks to their word (F122 to F147)"
for x, z, w, h in (
    [
        (19.93, 37.76, 0.37, 0.58),
        (20.0, 38.75, 0.37, 0.4),
        (20.2, 39.05, 0.4, 0.3),
        (39.45, 39.22, 0.5, 0.37),
        (39.7, 39.05, 0.3, 0.3),
        (39.97, 28.73, 0.37, 0.22),
    ]
    + [(21.25 + 1.39 * i, 39.26, 0.69, 0.37) for i in range(13)]
    + [(39.97, 29.68 + 1.079 * i, 0.37, 0.52) for i in range(9)]
):
    P.print(
        "printed_line",
        [r2(x - w / 2), r2(z - h / 2), r2(x + w / 2), r2(z + h / 2)],
        "QF+HERO",
        face="front",
        color=WHITE,
        note=DASH,
    )
# rear wall
for t, b in (
    ("BOOTH", (256, 46.8, 273.5, 50.5)),
    ("MASTER", (292.5, 42.3, 310, 46)),
    ("AUX", (235, 42, 244.5, 46)),
    ("MIC 2", (204, 42, 217.5, 46)),
    ("MIC 1", (166, 42, 180, 46)),
    ("R", (345.5, 37, 350.5, 41)),
    ("L", (318, 37, 323, 41)),
    ("STEREO", (294.5, 22.3, 306.5, 25.6)),
    ("MONO", (295.5, 11.3, 305.5, 14.3)),
    ("(BALANCED)", (325.5, 5, 344.5, 9)),
    ("(UNBALANCED)", (276.2, 5, 298.5, 9)),
    ("L", (277, 30.8, 280.5, 34.2)),
    ("R", (277, 16.5, 280.5, 20)),
    ("R", (252.8, 16.5, 256.8, 20)),
    ("L", (229.3, 30.8, 233.2, 34.2)),
    ("R", (229.3, 16.5, 233.2, 20)),
    ("USB B", (94, 22.4, 108, 27)),
    ("USB", (76, 26.3, 92, 30.5)),
    ("LINK", (56, 25.3, 70, 30.5)),
):
    word(t, b, R, "rear")
say(
    "L",
    253.95,
    36.1,
    255.6,
    38.1,
    "REAL_REAR+GP_REAR",
    face="rear",
    note="left booth jack; the drawing and the maker picture have it 4.6 mm lower, on real units it stands level with the jack",
)
say("MEDIA", 77.6, 23.2, 89.0, 25.6, "REAR", face="rear")
say("19V", 49.1, 8.3, 53.0, 10.05, "REAR", face="rear", note="the 2019 drawing still says DC 19V")
say("3.42A", 37.1, 8.3, 44.25, 10.05, "REAR", face="rear")
for r in ([44.9, 9.4, 48.4, 9.8], [47.65, 8.6, 48.4, 9.0], [46.25, 8.6, 47.0, 9.0], [44.9, 8.6, 45.6, 9.0]):
    P.print(
        "printed_fill",
        r,
        "REAR+USED_REAR_A",
        face="rear",
        color=WHITE,
        corner_r=0.05,
        note="sign for direct current between 19V and 3.42A: one line over three dashes",
    )
    POL = "polarity sign, centre positive"
for x in (49.36, 42.31):
    line(
        [[x - 1.28, 25.56], [x, 26.84], [x + 1.28, 25.56], [x, 24.28], [x - 1.28, 25.56]],
        0.33,
        "QR+REAR",
        face="rear",
        note=POL + ": diamond",
    )
for q in (
    [[48.62, 25.57], [49.94, 25.57]],
    [[41.74, 25.55], [42.98, 25.55]],
    [[42.36, 24.91], [42.36, 26.16]],
    [[46.95, 25.56], [48.05, 25.56]],
    [[43.6, 25.56], [45.78, 25.56]],
):
    line(q, 0.28, "QR+REAR", face="rear", note=POL + ": bars")
P.print(
    "printed_arc",
    [44.6, 24.39, 46.95, 26.73],
    "QR+REAR",
    face="rear",
    centre=[45.78, 25.56],
    r_outer=1.17,
    arcs=[dict(a0=-65, a1=245, w0=0.22, w1=0.22)],
    color=WHITE,
    note=POL + ": ring, open toward the plus; degrees from the top, positive toward larger x",
)
P.print(
    "printed_dots",
    [45.28, 25.06, 46.28, 26.06],
    "QR+REAR",
    face="rear",
    points=[[45.78, 25.56]],
    dot_mm=1.0,
    color=WHITE,
    note=POL + ": dot",
)
LOCKN = "padlock sign: plain, the letter on it is a partner mark and stays away"
P.print("printed_fill", [370.21, 11.73, 373.07, 14.29], "QR+REAR", face="rear", color=WHITE, corner_r=0.1, note=LOCKN)
P.print(
    "printed_arc",
    [370.6, 14.29, 372.7, 15.83],
    "QR+REAR",
    face="rear",
    centre=[371.64, 14.8],
    r_outer=1.03,
    arcs=[dict(a0=-90, a1=90, w0=0.44, w1=0.44)],
    color=WHITE,
    note=LOCKN,
)
for x in (370.83, 372.45):
    line([[x, 14.2], [x, 14.85]], 0.44, "QR+REAR", face="rear", note=LOCKN)
P.print(
    "printed_arc",
    [30.6, 14.75, 35.4, 19.95],
    "QR+REAR",
    face="rear",
    centre=[33.0, 17.15],
    r_outer=2.4,
    arcs=[dict(a0=38, a1=322, w0=0.53, w1=0.53)],
    color="#2a2b2e",
    on_key=True,
    note="power sign on the face of the button (it is in the solids of the button too), with an upright bar 0.52 wide from z 17.3 to 19.9",
)
P.brand([328.2, 43.7, 389, 48.3], "QR", "maker logo", face="rear")
for x in (158.9, 226.2, 251.5, 275.7):
    P.print(
        "printed_dots",
        [r2(x - 0.19), 7.24, r2(x + 0.19), 47.75],
        "QR",
        face="rear",
        points=[[x, r2(7.6 + 1.4213 * i)] for i in range(29)],
        dot_mm=0.5,
        dash_w_mm=0.37,
        dash_h_mm=0.70,
        color=WHITE,
        note="dashed parting line: 29 upright dashes of 0.37 x 0.70 mm",
    )
# ends
for f in ("left", "right"):
    P.brand([146.0, 31.5, 241.0, 38.8], "Z_LEFT+Z_RIGHT+REAL_FL", "maker logo, silver grey", face=f)
    P.print(
        "groove",
        [2.1, 17.4, 272.8, 40.9],
        "Z_LEFT+Z_RIGHT+UT",
        face=f,
        points=[[2.1, 40.9], [116.9, 40.9], [130.3, 17.4], [272.8, 17.4]],
        line_mm=0.5,
        depth_mm=0.5,
        depth_tag="est",
        color="#060607",
        note="thin groove in the wall, not a print",
    )

# ==== brief, gaps, cameras =====================================================================================================
P.gaps = [
    "Left and right end: no straight-on picture of the original was found. Places along the depth come from its own top drawing, heights from straight-on pictures of both ends of the Prime Go+ (same case) and from four photos of real black units laid flat with solved cameras; all agree within 0.3 mm.",
    "Bottom: no picture of the original's underside was found (shops, reviews, used listings, spare part shops, owners' forum). Plate, feet, screw depths and labels were read on a 3,000 px picture of the Prime Go+; the widths of all 21 screws agree with the front and rear drawing of the original. The Prime Go+ has one more screw at x 332.5, y 118.7. The spare part page of the bottom plate (MT113039503) shows no picture of the plate.",
    "Labels on the underside: the words of the original's own labels were not found; sizes and places are from the Prime Go+, which carries the same radio number.",
    "Front straight on: only a small maker picture of the original (FRONTS) and the drawing; the 21 px per mm picture is the Prime Go+ (same wall, same sockets, same screws).",
    "Rear straight on: the large picture is the Prime Go+, which has no Ethernet socket; that socket was measured on the drawing, the maker picture and three photos of real black units.",
    "Inside: only four photos of one owner (battery pack, plug, edge of the main board) and spare part pictures. No service manual, no exploded view, no FCC inside pictures (fccid.io refuses, number Y4O-JP11). Wall thickness, screw posts, boards and the place of the battery are therefore unknown or marked as estimates.",
    "Plates: whether the five top plates are metal or printed film, how thick they are and how deep the grooves are can not be seen on any picture; both are estimates. The grainy frames round CUE and PLAY and the cross under the corner keys may be the moulded cover showing through; they are listed as their own fields.",
    "The drawing of the user guide has the channel 2 strip 3.5 mm too far right, the channel faders 2.3 mm too far left and pitch caps 20 mm wide; the quickstart drawing and all pictures agree with the numbers used here. The rear drawing still shows four more vent holes and the words DC 19V; the final unit does not.",
    "Pre-production pictures (HERO, TOPOLD, quickstart guide) show 1 and 2 on the SWEEP FX keys, black LEVEL and MIC knobs and an older logo zone. The final unit has A and B and grey LEVEL and MIC knobs; the packet follows the final unit.",
    "Lit colours differ between the maker pictures and a used unit that is switched on (pads, HOT CUE, ROLL): they follow the software. The colours given are those of the final top picture.",
    "Heights measured by drawing and solved camera for 75 of 79 top controls. FX ON and MIC ON: the drawing says 1.47, the lit word on the three-quarter picture 2.1 (+-0.17), so the keys may stand 0.5 mm higher when they are not pressed. EJECT: drawing 1.98, three-quarter picture 2.3. Knobs are pushed on by hand and vary by up to 0.5 mm in height between units.",
    "Shop photos of the original show a unit in its delivery film: the line across the jog plates, red tabs, clear strips on the screen and the bluish sheen are packing, not part of the unit.",
    "The cable clamp is a loose part: tightened here, about 2.5 mm further out on the shop photo, lost on the used unit.",
    "Camera REAL_REAR has no marks in the mixer zone, so the outlines lie 0.4 to 0.6 mm beside the edges there; the other cameras show the same pieces in place.",
    "Display resolution (1280 x 800) is the usual one for this panel size; the maker does not print it.",
]
P.brief = dict(
    summary="Two-deck, two-channel all-in-one DJ system in black: 7 inch touch screen in the upper middle, two small 80 mm jog wheels with spun metal tops, four pads for each deck, battery inside.",
    start_from="The Prime Go+ build in this project: same case, same positions, same knobs and caps; change the paint from grey to black, the lit colours, the printing and the rear wall (this one has an Ethernet socket).",
    new_shapes=[
        "Case whose four walls lean in by 0.9 mm, with ten slanted slots and a stepped groove at each end and a sunk black sheet at the rear.",
        "Five printed plates let into a rough frame, each with a 0.33 mm dark groove round it.",
        "Pointer knobs with eleven flutes at 30 degree steps and, at the twelfth place, a white rib that runs over the top and down the side.",
        "Jog wheel with 160 fine teeth down its whole side and out over the hollow foot.",
        "Four corner keys cut out in a quarter circle round the browse knob.",
        "CUE and PLAY keys whose whole rim glows.",
    ],
)
P.play = [
    "Touch screen: shows both tracks, browsing and menus.",
    "Browse knob: turn to move, push to open or load; BACK and FWD change the window, LOAD puts the track on deck 1 or 2.",
    "VIEW: library or performance view, hold for the menu. SHIFT: second functions, printed as black words in white fields.",
    "FX SELECT, FX TIME / PARAMETER, WET/DRY, ON and ASSIGN 1 / 2: the effect unit.",
    "LEVEL, LOW, MID, HIGH: per channel. SWEEP FX with A (filter) and B (wash out).",
    "Channel CUE: sends the channel to the headphones.",
    "HOT CUE, LOOP, ROLL, BANK: what the four pads do; BANK blinks when the pads are 5 to 8.",
    "AUTO LOOP: turn for the length, push for on or off; with SHIFT it moves the loop or jumps.",
    "SYNC: hold for key sync. Pitch fader: speed, clicks at the centre. PITCH BEND: short nudge, with SHIFT the range.",
    "Jog: scratch when VINYL is on, nudge at its side. VINYL held: grid edit.",
    "CUE, PLAY / PAUSE: transport.",
    "MIC 1, MIC 2 with ON keys and a three-colour light; SHIFT and ON of mic 1 switches talkover.",
    "BOOTH, MASTER: output levels. EJECT: list of drives.",
]
P.extra = dict(
    top_panel=dict(
        wells=[
            dict(rect=[r2(100.45 + dx), 180.4, r2(121.5 + dx), 240.4], r=2.0, depth_mm=1.5, note="sunk field of the pitch fader")
            for dx in (0.0, float(DX))
        ]
    ),
    inside=[
        dict(
            what="battery pack, 4 cells 18650, 14.8 V 3350 mAh",
            part="BTSB-DUPS-168",
            url=IP + "li-cell-14-8v-3350mah-4s-18650-prime-go-btsb-dups-168/",
            look="long pack in black shrink film, white label on one half, small bar code label at the far end, eight coloured leads in a black sleeve to a white eight-pole plug",
            label="lithium-ion, 4INR19/66 (four cells 19 x 66 mm in series), nominal 14.52 V, charge 16.8 V, 3350 mAh",
            size="about 150 x 39 x 21 mm (est: four cells of 19 x 66 mm, two and two end to end; the pack is 4.1 times as long as wide on the picture)",
            pictures=[P.src["INSIDE_A"].get("url"), P.src["INSIDE_B"].get("url")],
            note="inside the case, not visible from outside; its place in the case is not on any picture",
        ),
        dict(what="rear panel circuit board", part="TWPC18C01101", url=IP + "pcb-rear-panel-assembly-prime-go-twpc18c01101/"),
        dict(what="function circuit board", part="TWPC18C01001", url=IP + "pcb-function-assy-prime-go-denon-twpc18c01001/"),
        dict(what="tact switch under the keys", part="EVQ11L05R", url=IP + "tact-switch-for-button-swevq11l05r/"),
        dict(what="encoder of the auto loop knob", part="SWDC11B2021434", url=IP + "rotary-encoder-beat/"),
        dict(
            what="jog: ground plate MT11018103, copper bushing MT11055103, foam PU008008001, washer WS113004503P",
            part="jog parts",
            url="https://grooveparts.com/products/prime-go-pt11107104-jog-wheel",
        ),
    ],
)
for key, path, faces in (
    ("HERO", "cam-hero", "top and front"),
    ("REAL_FL", "cam-real-fl", "top"),
    ("REAL_FR", "cam-real-fr", "top"),
    ("REAL_RL", "cam-real-rl", "top and rear"),
    ("REAL_RR", "cam-real-rr", "top and rear"),
    ("REAL_REAR", "cam-real-rear", "top and rear"),
):
    if os.path.exists(f"{RAW}/work/{path}.json"):
        P.camera_file(
            key,
            f"work/{path}.json",
            note=f"First solved from marks set by hand, then fitted to small patches of the straight-on pictures of the {faces}; one patch in five was kept out of the fit as a test.",
        )
if os.path.exists(f"{RAW}/work/flat.json"):
    P.flat_file(
        "TOP",
        "work/flat.json",
        "The case leans in, so the picture is scaled by the top edge line (409.24 x 272.9 mm), not by the outer size. The automatic edge search is weak on this dark render: it jumps between the nested edges of a key (opening, foot, flat top) and follows the tops of the leaning knobs. Seen by eye at 11 to 14 px per mm every key, pad, ring, lamp, jog and cap outline sits on its real edge within about 0.2 mm.",
    )
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
