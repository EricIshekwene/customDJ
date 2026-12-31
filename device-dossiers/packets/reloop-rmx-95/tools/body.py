# ---- 2. body ---------------------------------------------------------------------------------------------------------------
W, D = pub(322.0, "SPEC", "width of the top plate, which is the widest piece"), t(372.2, "top plate, rear edge to front edge")
H, FOOT, PLATE = (
    f(89.84, "upper face of the top plate above the desk"),
    f(6.33, "underside of the case above the desk"),
    f(3.05, "edge of the plate, from 86.79 to 89.84"),
)
UNDER = 86.77  # underside of the plate above the desk
X0, X1 = f(1.06, "outer face of the left end"), f(320.94, "outer face of the right end")
RY = t(1.35, "outer face of the rear wall, counted from the rear edge of the plate", 0.15)
FY = p(370.8, "AB1+PP+REAL", "outer face of the front wall: 370.6 to 371.3 in three solved pictures", 0.4)
SEAM0, SEAM1 = p(353.2, "AB1+PP+REAL", "front edge of the end sheets", 0.3), p(
    356.2, "AB1+PP+REAL", "rear edge of the front wall's flanges", 0.3
)
TIP = c(18.1, "pointer rib of the knobs above the top face")
P.identity = dict(
    brand="Reloop",
    model="RMX-95",
    maker="Global Distribution GmbH & Co. KG (Reloop), Muenster",
    category="mixer",
    decks=0,
    mixer_channels=4,
    year_released=tp(2023, "NEWS", "launch news of January 2023; the brief said 2019, no source for that year was found"),
    status="current",
    colours=["black"],
    naming='Show as "in the style of a 4+1 channel digital club mixer"; never as the maker\'s product.',
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=t(3.1, "corner of the top plate", 0.2),
    published=dict(
        width_mm=pub(322, "SPEC"),
        depth_mm=pub(387, "SPEC", "from the end of the BOOTH jacks at the rear to the end of the MIC 2 jack at the front"),
        height_mm=pub(107.5, "SPEC", "desk to the top of the knobs"),
        weight_kg=pub(6.85, "SPEC"),
    ),
    measured=dict(
        overall_height_mm=H + TIP,
        overall_depth_mm=t(
            387.1, "end of the BOOTH jacks 7.1 behind the rear edge of the plate, end of the MIC 2 jack 380.0 in front of it", 0.3
        ),
        plate_mm=PLATE,
        case_x_mm=[X0, X1],
        case_y_mm=[RY, FY],
    ),
    feet=dict(count=4, dia_mm=18.92),
    engine=dict(
        body_color="#1b1b1c",
        face_color="#1b1b1c",
        top_color="#1c1c1d",
        legend_color="#f2f2f2",
        legend_dim_color="#c0c0c0",
        top_roughness=0.45,
        top_metalness=0.0,
        body_roughness=0.5,
    ),
)
P.materials = [
    dict(
        part="top plate",
        material="metal plate, 3 mm, painted",
        finish="black, very fine texture, silk-screened white, grey and light blue; it mirrors a little at a low angle",
        color="#1c1c1d",
        src="TP",
    ),
    dict(part="case", material="bent sheet steel, painted", finish="black, fine texture, white print", color="#1b1b1c", src="BA"),
    dict(
        part="knobs",
        material="plastic, soft-touch black",
        finish="matt; ring and pointer white or grey, light blue and lit on SOUND FILTER",
        color="#1a1a1b",
        src="REAL",
    ),
]
P.specs = dict(
    power="AC 100-240 V, 50/60 Hz, mains inlet with switch",
    consumption_w=29,
    weight_kg=6.85,
    frequency="20 Hz - 20 kHz, +2/-3 dB",
    inputs="7 x line RCA, 2 x phono RCA, 1 x microphone combo socket, 1 x microphone 6.3 mm jack, 2 x USB",
    outputs="master XLR balanced, master RCA, booth 6.3 mm jacks balanced, rec RCA, headphones 6.3 mm and 3.5 mm",
    eq="classic -26/+9 dB, isolator -90/+9 dB at 70 Hz, 1 kHz, 13 kHz",
    mic_eq="-12/+12 dB at 100 Hz and 10 kHz",
    effects="echo, reverb, flanger, phaser, vinyl brake, loop roll, noise, pitch shift, delay, ping pong delay, tape delay, bit crusher, transformer",
    bpm_counters=2,
    audio_interface="two, 24 bit, with a USB hub",
)
P.io = [
    dict(panel="top", what="AUX in, RCA pair", count=1),
    dict(panel="top", what="MIC 1, XLR / 6.35 mm combo socket", count=1),
    dict(panel="top", what="headphones 1, 6.35 mm jack", count=1),
    dict(panel="front", what="headphones 2, 3.5 mm jack", count=1),
    dict(panel="front", what="MIC 2, 6.35 mm jack", count=1),
    dict(panel="rear", what="channel inputs, RCA pairs (LINE and CD on 1 and 4, PHONO and CD on 2 and 3)", count=8),
    dict(panel="rear", what="MST 2 and REC out, RCA pairs", count=2),
    dict(panel="rear", what="GND post", count=2),
    dict(panel="rear", what="MST 1 out balanced, XLR male", count=2),
    dict(panel="rear", what="BOOTH out, 6.35 mm jack", count=2),
    dict(panel="rear", what="USB type B, ports A and B of the two interfaces", count=2),
    dict(panel="rear", what="USB hub, type A", count=2),
    dict(panel="rear", what="mains inlet IEC C14", count=1),
    dict(panel="rear", what="POWER rocker switch", count=1),
    dict(panel="rear", what="security slot", count=1),
]
P.check("width of the top plate, front drawing", 322.0, 322, "SPEC", 0.3)
P.check("depth: BOOTH jack 7.1 + plate up to the end of the MIC 2 jack 380.0", 7.1 + 380.0, 387, "SPEC", 0.3)
P.check("height: desk to the pointer of the small knobs", 89.84 + 18.1, 107.5, "SPEC", 0.5)
P.check(
    "outer face of the front wall behind the rear edge of the plate: photo of a real unit against the maker's renders",
    371.2,
    370.8,
    "REAL",
    0.3,
)
