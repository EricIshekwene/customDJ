# ---- 2. body ---------------------------------------------------------------------------------------------------------------
W, D = pub(320.0, "SPEC", "width of the top plate"), t(369.8, "top plate, front edge to rear edge")
H, FOOT, PLATE = (
    f(89.24, "upper edge of the top plate above the desk"),
    f(6.24, "case bottom above the desk"),
    f(2.98, "the edge of the plate runs from 86.26 to 89.24"),
)
X0, X1 = f(1.07, "left end of the case"), f(319.0, "right end of the case")
Y0, Y1 = est(1.0, "the plate stands out 1.07 mm at both ends; the same is taken at the rear wall", 0.4), est(
    368.8, "the plate stands out 1.07 mm at both ends; the same is taken at the front wall", 0.4
)
P.identity = dict(
    brand="Reloop",
    model="RMX-60 Digital",
    maker="Global Distribution GmbH & Co. KG (Reloop), Muenster",
    category="mixer",
    decks=0,
    mixer_channels=4,
    year_released=tp(2015, "SHOP", "shown in 2014 as RMX-60, on sale with the shop since 2015"),
    status="current",
    colours=["black"],
    naming='Show as "in the style of a 4+1 channel club mixer"; never as the maker\'s product.',
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=t(3.0, "corner of the top plate", 0.2),
    published=dict(
        width_mm=pub(320, "SPEC"),
        depth_mm=pub(386.7, "SPEC", "from the end of the GND posts to the end of the MIC 2 jack"),
        height_mm=pub(107.5, "SPEC", "desk to the top of the knob pointers"),
        weight_kg=pub(6.8, "SPEC"),
    ),
    measured=dict(
        overall_height_mm=H + c(18.1, "pointer rib of the knobs"), plate_mm=PLATE, case_x_mm=[X0, X1], plate_overhang_mm=X0
    ),
    feet=dict(count=4, dia_mm=18.95),
    engine=dict(
        body_color="#1b1b1c",
        face_color="#1a1a1b",
        top_color="#1c1c1d",
        legend_color="#e9e9e9",
        legend_dim_color="#d8d8d8",
        top_roughness=0.5,
        top_metalness=0.0,
        body_roughness=0.5,
    ),
)
P.materials = [
    dict(
        part="top plate",
        material="metal plate, 3 mm, painted",
        finish="black, fine texture, white, grey and light blue screen print",
        color="#1c1c1d",
        src="PP",
    ),
    dict(
        part="case",
        material="bent sheet steel, painted",
        finish="black, fine texture, white and light blue print",
        color="#1b1b1c",
        src="BA",
    ),
    dict(
        part="knobs",
        material="plastic, soft-touch black",
        finish="matt, ring and pointer white, grey or light blue",
        color="#121213",
        src="PP",
    ),
]
P.specs = dict(
    power="AC 100-240 V, 50/60 Hz, mains inlet",
    weight_kg=6.8,
    line_cd="10 kohm, -14 dBV",
    phono="47 kohm, -50 dBV",
    aux="10 kohm, -14 dBV",
    mic="6.8 kohm, -54 dBV",
    master="1 kohm, 0 dBV; balanced 600 ohm, 0 dBV",
    booth="600 ohm, 0 dBV",
    rec="1 kohm, -10 dBV",
    phones="33 ohm, -3 dBV",
    frequency="20 Hz - 20 kHz",
    eq="+12 dB / below -26 dB",
    snr="85 dB, microphones 92 dB",
    effects="flanger, delay, echo, reverb, gate, pitch shift, phase, bit crusher, noise",
    bpm_counters=2,
)
P.io = [
    dict(panel="top", what="AUX in, RCA pair", count=1),
    dict(panel="top", what="MIC 1, XLR / 6.35 mm combo socket", count=1),
    dict(panel="top", what="headphones 1, 6.35 mm jack", count=1),
    dict(panel="front", what="PHONES 2, 3.5 mm jack", count=1),
    dict(panel="front", what="MIC 2, 6.35 mm jack", count=1),
    dict(panel="rear", what="channel inputs, RCA pairs (LINE and CD on 1 and 4, PHONO and CD on 2 and 3)", count=8),
    dict(panel="rear", what="MASTER and REC out, RCA pairs", count=2),
    dict(panel="rear", what="CONTROL (fader start), 3.5 mm jack", count=4),
    dict(panel="rear", what="GND post", count=2),
    dict(panel="rear", what="MASTER out balanced, XLR male", count=2),
    dict(panel="rear", what="BOOTH out, 6.35 mm jack", count=2),
    dict(panel="rear", what="USB type B, service port", count=1),
    dict(panel="rear", what="mains inlet IEC C14", count=1),
    dict(panel="rear", what="POWER rocker switch", count=1),
    dict(panel="rear", what="security slot", count=1),
]
P.check("width of the top plate, front drawing", 320.0, 320, "SPEC", 0.3)
P.check("depth: GND post 9.46 + plate 369.8 + MIC 2 jack", 9.46 + 369.8 + 7.4, 386.7, "SPEC", 0.3)
P.check("height: desk to the pointer of the small knobs", 89.24 + 18.1, 107.5, "SPEC", 0.3)
P.check("case width, rear drawing against front drawing", 317.93, 318.0, "CAD44", 0.3)
