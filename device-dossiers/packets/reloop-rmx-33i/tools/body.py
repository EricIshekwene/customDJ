# ---- 2. body ---------------------------------------------------------------------------------------------------------------
W, D = pub(254.0, "SPEC", "width of the top plate; the drawing's scale is set on it"), drw(
    352.8,
    "TOP_D",
    "rear edge to front edge of the top plate, two straight photos without stretch give 352.1 to 353.0 (OFF_TOP) and 352.4 to 352.6 (HEN)",
    0.5,
)
H = f(86.15, "desk to the top face", 0.6)
FOOT = photo(
    8.25,
    "AB1",
    "case bottom above the desk: 77.4 to 77.9 below the top face in the solved photos PP and AB1; the front drawing puts it 0.8 lower",
    0.6,
)
PLATE = photo(2.0, "BA", "edge of the plate, rear view, between its two rounded edges", 0.2)
X0, X1 = f(19.96, "left side of the case", 0.15), f(233.82, "right side of the case", 0.15)
Y0, Y1 = photo(
    9.13,
    "BA",
    "rear wall: the printed words fit there in the solved photo, as solved from four corners of the long printed frame",
    0.3,
), photo(
    343.46,
    "AB1",
    "front wall: the printed words and both lower corners in PP and AB1, solved together with the bend of the lens, give 343.8",
    0.4,
)
BOTTOM = photo(77.9, "AB1", "bottom of the case below the top face", 0.3)
P.identity = dict(
    brand="Reloop",
    model="RMX-33i",
    maker="Global Distribution GmbH & Co. KG (Reloop), Muenster",
    category="mixer",
    decks=0,
    mixer_channels=3,
    year_released=tp(2015, "NEWS", "shown on 13 April 2015; the test pictures of DJWORX lie in a folder of April 2015"),
    status="current",
    colours=["black"],
    naming='Show as "in the style of a 3+1 channel club mixer with effects"; never as the maker\'s product.',
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=t(3.0, "corner of the top plate", 0.4),
    published=dict(
        width_mm=pub(254, "SPEC"),
        depth_mm=pub(355, "SPEC", "from the end of the GND posts to the front edge of the plate"),
        height_mm=pub(104, "SPEC", "desk to the top of the knob pointers"),
        weight_kg=pub(3.7, "SPEC"),
    ),
    measured=dict(
        overall_height_mm=H + photo(17.4, "PP", "pointer of the knobs", 0.2),
        plate_mm=PLATE,
        case_x_mm=[X0, X1],
        case_y_mm=[Y0, Y1],
        case_bottom_below_top_face_mm=BOTTOM,
        ground_posts_behind_plate_mm=t(1.9, "ends of the two GND posts", 0.3),
    ),
    feet=dict(count=4, dia_mm=18.1),
    engine=dict(
        body_color="#19191a",
        face_color="#1a1a1b",
        top_color="#121315",
        legend_color="#eeeef0",
        legend_dim_color="#c9cacc",
        top_roughness=0.42,
        top_metalness=0.0,
        body_roughness=0.5,
    ),
    top_plate_overhang_mm=dict(
        left=19.96, right=20.18, rear=9.13, front=9.34, tol=0.3, note="the plate is much larger than the case under it"
    ),
    rack_notches=dict(
        count=4,
        open_to="left and right edge",
        centres_y_mm=[51.2, 301.6],
        deep_mm=10.4,
        high_mm=6.4,
        mouth_corner_r_mm=1.9,
        inner_end="half circle",
        tol=0.15,
        src="TP+TOP_D",
    ),
)
P.materials = [
    dict(
        part="top plate",
        material="sheet steel, 2 mm, painted",
        finish="black, very fine metallic grain, half gloss, white, grey and light blue screen print",
        color="#121315",
        src="TEST22",
    ),
    dict(
        part="case",
        material="bent sheet steel, painted",
        finish="black, fine texture, white print",
        color="#19191a",
        src="TEST22",
    ),
    dict(
        part="knobs",
        material="plastic, soft-touch black",
        finish="matt, ring and pointer white, grey or light blue",
        color="#17181a",
        src="PP",
    ),
]
P.specs = dict(
    power="DC 5 V, 3 A, 15 W, plug-in supply",
    weight_kg=3.7,
    line_cd_ipad_aux="51 kohm, -14 dBV",
    phono="47 kohm, -50 dBV",
    mic="12 kohm, -54 dBV",
    master="1 kohm, 0 dBV; balanced 600 ohm, 0 dBV",
    booth="1 kohm, 0 dBV",
    phones="33 ohm, 0 dBV",
    frequency="20 Hz - 20 kHz",
    eq="+12 dB / -26 dB",
    snr="iPad and CD more than 80 dB, phono, aux and microphone more than 70 dB",
    effects="white noise, filter, bit crush, gate; one at a time, on channels 1 to 3 in parallel",
)
P.io = [
    dict(panel="front", what="headphones, 6.35 mm jack", count=1),
    dict(panel="front", what="headphones, 3.5 mm jack", count=1),
    dict(panel="front", what="MIC, XLR / 6.35 mm combo socket", count=1),
    dict(panel="front", what="AUX in, 3.5 mm jack", count=1),
    dict(panel="rear", what="CD and PHONO in, RCA pairs, channels 1 and 2", count=4),
    dict(panel="rear", what="CD and LINE in, RCA pairs, channel 3", count=2),
    dict(panel="rear", what="iPAD (L) and iPAD (R) in, 3.5 mm jack", count=2),
    dict(panel="rear", what="CONTROL (fader start), 3.5 mm jack, one for each channel", count=3),
    dict(panel="rear", what="GND post", count=2),
    dict(panel="rear", what="MASTER-1 out balanced, XLR male", count=2),
    dict(panel="rear", what="MASTER-2 out, RCA pair", count=1),
    dict(panel="rear", what="BOOTH out, RCA pair", count=1),
    dict(panel="rear", what="DC IN 5 V, 3 A, hollow plug", count=1),
    dict(panel="rear", what="POWER rocker switch", count=1),
    dict(panel="rear", what="fader start slide switches", count=2),
    dict(panel="rear", what="security slot", count=1),
]
P.check("width of the plate in the straight photo HEN, scale set on its printed dots", 253.86, 254, "SPEC", 0.4)
P.check("depth: GND posts 1.9 behind the plate + plate 352.8", 1.9 + 352.8, 355, "SPEC", 0.3)
P.check("height: desk to the pointer of the knobs", 86.15 + 17.4, 104, "SPEC", 0.6)
