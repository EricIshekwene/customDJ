# ---- 6. proof and words -----------------------------------------------------------------------------------------------------
P.gaps = [
    "Inside: only single boards, the exploded views and shop pictures of loose parts; no picture of the open case.",
    "Sheet thickness of the face plates and the depth of a finger dent on the jog rim: no drawing and no loose part shows them.",
    "The side outline of the cable hook and the depth of the screw holes in the bottom are read from an angled drawing only.",
    "The maker name on both end walls, the names over the jogs and all partner logos are only marked as blank zones.",
    "The pages of audiolights.gr, reverb.com and ebay.com turn the fetch tool away; their links are kept.",
]
P.brief = dict(
    summary="Four-channel, two-deck controller for Serato in black: full-size jog wheels in silver rings with a white light ring and a round colour display in the middle, brushed black deck plates, a gloss black mixer, silver-grey fader caps.",
    start_from="Case, jog, knobs, sockets and bottom are those of the DDJ-1000 packet (same frame, same size): build that one first when it is at hand, then change what the next points name.",
    new_shapes=[
        "Differs from the DDJ-1000, colour: silver-grey metallic caps on the channel faders and the crossfader (black there), silver tempo caps, silver top of the browse dial, silver CUE and PLAY/PAUSE, silver ring round the jog.",
        "Differs, keys: 4 BEAT LOOP and CENSOR (SLIP REVERSE there), BACK and LOAD PREPARE (BACK, VIEW), GRID ADJ./SLIDE where SHIFT was and a rectangular SHIFT where MEMORY was, BEAT JUMP (SEARCH), KEY LOCK (MASTER TEMPO), SYNC without BEAT SYNC, PARAMETER 1/2 (PAGE).",
        "Differs, pad modes: HOT CUE, ROLL, SLICER, SAMPLER, each lit in its own colour (blue-white, mint, red, violet), instead of HOT CUE, PAD FX 1, BEAT JUMP, SAMPLER.",
        "Differs, printing: SKIP field with a double arrow at the jog, headphones MIX, BOOTH LEVEL, other words in the grey SHIFT fields, no RELEASE FX word, serato name and socket texts on the front and rear sheets, partner logos over both jogs, other words in the jog display.",
        "Jog wheel: 45 degree rubber rim with 24 finger dents, clear light ring at its upper edge, grooved dark plate, window sunk in the plate, silver cone ring round it.",
        "Case: upright ends above 21.9 mm, a bottom case that slopes in below, sunk front and rear panels, finger grips under both ends.",
        "Two levels on the top: the print and the lamps of the mixer lie 1.0 mm below the deck plates.",
    ],
)
P.play = [
    "LOOP IN, LOOP OUT: set the ends of a loop. 4 BEAT LOOP: loop of four beats; with SHIFT half or double.",
    "CENSOR: plays backwards while held. SLIP: the track runs on underneath. QUANTIZE: snaps to the beat.",
    "DECK SELECT: changes the side between deck 1 and 3 or 2 and 4.",
    "Jog: scratch on the plate, nudge on the rim; JOG ADJUST sets how heavy it feels. The screen in the middle shows position, BPM and deck.",
    "GRID ADJ./SLIDE: move the beat grid with the jog. SHIFT: second function of a key (grey fields).",
    "HOT CUE, ROLL, SLICER, SAMPLER choose what the eight pads do; PARAMETER 1/2 change its value.",
    "BEAT JUMP: jump back or forward by beats. SYNC, KEY LOCK, KEY SYNC, KEY RESET: tempo and key.",
    "CUE and PLAY/PAUSE: transport. TEMPO slider: speed.",
    "Mixer: TRIM, HI, MID, LOW, COLOR, CUE and fader per channel; crossfader assign A / THRU / B.",
    "SOUND COLOR FX: SPACE, DUB ECHO, NOISE, FILTER on the COLOR knobs. BEAT FX: pick effect and channel, BEAT arrows, LEVEL/DEPTH, ON/OFF.",
    "BROWSE dial turns through the library, press or LOAD puts the track on a deck.",
]
for k, f in (("TOP", "flat"),):
    if os.path.exists(f"{RAW}/work/{f}.json"):
        P.flat_file(
            k,
            f"work/{f}.json",
            note="The others have several close edges (rings, slanted keys, lit frames), which confuses the search; on the overlay every outline sits on its edge.",
        )
for k, f in (
    ("HERO", "hero"),
    ("HIGH", "high"),
    ("LAPTOP", "laptop"),
    ("WHERO", "whero"),
    ("BAG", "bag"),
    ("REAR", "rear"),
    ("OFFL", "offl"),
    ("BOTTOM", "bottom"),
):
    if os.path.exists(f"{RAW}/work/cam-{f}.json"):
        P.camera_file(k, f"work/cam-{f}.json")
