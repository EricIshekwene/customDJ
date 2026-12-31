# ---- 6. proof and words -----------------------------------------------------------------------------------------------------
P.gaps = [
    "The underside is taken from the DDJ-1000SRT, which has the same bottom case (DNK6747), feet (DEC3534) and screws. Three photos of the DDJ-1000 show the same five oblong feet and 20 screw holes; its places were not yet laid over them. The size and place of the rating label are estimates.",
    "No straight left end picture was found; the unit has the same end on both sides in the drawings.",
    "Inside: only single boards and parts, no picture of the open case.",
]
P.brief = dict(
    summary="Four-channel, two-deck controller in black with full-size jog wheels that carry a round colour display, brushed deck plates and a gloss mixer.",
    start_from="The case and faders of this packet; compare the jog with the CDJ-2000NXS2 dossier (same rim and plate numbers).",
    new_shapes=[
        "Full-size jog: 45 degree rim with 24 round finger dents and rows of three small dots, clear edge ring, grooved plate, display window.",
        "Translucent keys with a stepped edge and a black printed plate; the light is a frame round the plate.",
        "Case with upright ends above 21.9 mm and a bottom case that slopes in below, with finger grips.",
        "Dished black rings round LOOP, DECK SELECT, browse dial, ON/OFF and the jog.",
    ],
)
P.play = ["LOOP IN / OUT: set a loop; 1/2X and 2X change its length."]
for k, f in (("HERO", "hero"), ("FRONT", "front")):
    if os.path.exists(f"{RAW}/work/cam-{f}.json"):
        P.camera_file(k, f"work/cam-{f}.json")
