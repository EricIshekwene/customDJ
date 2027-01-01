# ---- 2. body ---------------------------------------------------------------------------------------------------------------
W, D = pub(254.0, "SPEC", "width of the top plate; the drawing's scale is set on it"), t(
    352.99, "rear edge to front edge of the top plate; the maker's straight photo gives 352.7", 0.3
)
H = f(86.12, "desk to the top face", 0.5)
FOOT = f(7.62, "case bottom above the desk", 0.6)
PLATE = f(2.01, "edge of the plate", 0.1)
X0, X1 = f(19.99, "left side of the case", 0.1), f(233.98, "right side of the case", 0.1)
Y0, Y1 = photo(
    9.13,
    "BA",
    "rear wall behind the edge of the plate: value of the sister mixer RMX-22i, on this mixer the solved photos say 8.5 (PP) and 8.0 to 9.9 (BA)",
    0.9,
), photo(
    343.46,
    "PP",
    "front wall: value of the sister mixer RMX-22i, its lower corner lies within 0.3 on the solved photos PP and AB1",
    0.4,
)
BOTTOM = f(78.5, "bottom of the case below the top face", 0.3)
P.identity = dict(
    brand="Reloop",
    model="KUT",
    maker="Global Distribution GmbH & Co. KG (Reloop), Muenster",
    category="mixer",
    decks=0,
    mixer_channels=2,
    year_released=pub(2017, "SPEC", "the manual carries (c) 2017; shown to the public in January 2018"),
    status="discontinued",
    colours=["black and brushed metal"],
    naming='Show as "in the style of a 2 channel battle mixer with effects"; never as the maker\'s product.',
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=t(3.0, "corner of the top plate", 0.3),
    published=dict(
        width_mm=pub(254, "SPEC"),
        depth_mm=pub(355, "SPEC", "from the end of the GND posts to the front edge of the plate"),
        height_mm=pub(104, "SPEC", "desk to the top of the knob pointers"),
        weight_kg=pub(3.25, "SPEC", "manual; the maker's web page says 4 kg, which may count the box"),
    ),
    measured=dict(
        overall_height_mm=f(104.2, "desk to the pointer of the knobs", 0.3),
        plate_mm=PLATE,
        case_x_mm=[X0, X1],
        case_y_mm=[Y0, Y1],
        case_bottom_below_top_face_mm=BOTTOM,
        ground_posts_behind_plate_mm=t(1.96, "ends of the two GND posts", 0.1),
    ),
    feet=dict(count=4, dia_mm=18.2),
    engine=dict(
        body_color="#151516",
        face_color="#c3b9ab",
        top_color="#c3b9ab",
        legend_color="#d8c9b8",
        legend_dim_color="#1a1a1c",
        top_roughness=0.35,
        top_metalness=0.9,
        body_roughness=0.5,
    ),
    top_plate_overhang_mm=dict(
        left=19.99, right=20.02, rear=9.13, front=9.53, tol=0.4, note="the plate is much larger than the case under it"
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
        src="TOP_D",
    ),
)
P.materials = [
    dict(
        part="top plate",
        material="sheet metal, 2 mm, brushed from the rear to the front",
        finish="front part bare, warm silver (champagne), clear coat; rear part covered with black see-through lacquer up to 208 mm from the rear edge, the brushing shows through; printed champagne on black and black on silver",
        color="#c3b9ab",
        src="B_HALF",
    ),
    dict(
        part="case",
        material="bent sheet steel, painted",
        finish="black, fine texture, half matt, champagne print",
        color="#151516",
        src="BA",
    ),
    dict(
        part="knobs",
        material="plastic, soft-touch black, milky blue-grey ring and pointer; effect knobs coated gold with a white ring and pointer",
        finish="matt; gold: satin metal",
        color="#17181a",
        src="B_TRIM",
    ),
    dict(
        part="fader caps",
        material="plastic coated like brushed nickel, or metal",
        finish="satin, warm silver, black line in a groove",
        color="#b9aa99",
        src="B_HALF",
    ),
]
P.specs = dict(
    power="DC 5 V, 3 A, 15 W, plug-in supply",
    weight_kg=3.25,
    line="47 kohm, 0 dBV",
    phono="47 kohm, -36 dBV",
    aux="47 kohm, -3 dBV",
    mic="12 kohm, -36 dBV",
    master="1 kohm, -2.2 dBV; balanced 600 ohm, -2.2 dBV",
    booth="600 ohm, -2.2 dBV",
    phones="33 ohm, -13.3 dBV",
    frequency="20 Hz - 20 kHz",
    snr="line and phono 83 dB",
    usb="8 in, 6 out, 24 bit, 96 kHz",
    effects="phaser / flanger, white noise, low and high pass filter, gate / bit crush; one knob for each channel",
    faders="crossfader and channel faders without contact, exchangeable",
)
P.io = [
    dict(panel="front", what="headphones, 6.35 mm jack", count=1),
    dict(panel="front", what="headphones, 3.5 mm jack", count=1),
    dict(panel="front", what="MIC, XLR / 6.35 mm combo socket", count=1),
    dict(panel="front", what="AUX in, 3.5 mm jack", count=1),
    dict(panel="rear", what="LINE and PHONO in, RCA pairs, both channels", count=4),
    dict(panel="rear", what="CONTROL (fader start), 3.5 mm jack", count=2),
    dict(panel="rear", what="GND post", count=2),
    dict(panel="rear", what="SOURCE slide switch, phono or line signal to USB", count=2),
    dict(panel="rear", what="USB-B port, audio and MIDI", count=1),
    dict(panel="rear", what="MASTER 1 out balanced, XLR male", count=2),
    dict(panel="rear", what="MASTER 2 out, RCA pair", count=1),
    dict(panel="rear", what="BOOTH out, RCA pair", count=1),
    dict(panel="rear", what="DC IN 5 V, 3 A, hollow plug", count=1),
    dict(panel="rear", what="POWER rocker switch", count=1),
    dict(panel="rear", what="slide switches MIDI ALL CONTROLS and CONTROL FADER START", count=2),
    dict(panel="rear", what="security slot", count=1),
]
P.check("depth: GND posts 1.96 behind the plate + plate 352.99 (drawing)", 1.96 + 352.99, 355, "SPEC", 0.3)
P.check("height: desk to the pointer of the knobs (drawing: top face 86.12 + pointer 18.1)", 86.12 + 18.1, 104, "SPEC", 0.6)
P.check("depth of the plate: the maker's straight photo against the drawing", 352.7, 352.99, "TOP_D", 0.3)
P.check("width of the black RCA rows: channel 1 LINE to channel 2 LINE in the drawing", 128.50 - 71.00, 57.5, "REAR_D", 0.3)
