# ---- 6. proof, gaps, words for the builder ---------------------------------------------------------------------------------
P.flat_file("TP", "work/flat.json", note="the places of this packet laid over the maker's photo from straight above")
for k, name in (("PP", "pp"), ("AB1", "ab1"), ("AB2", "ab2"), ("TEA", "tea"), ("TP", "tp"), ("FR", "fr"), ("BA", "ba")):
    P.camera_file(k, f"work/cam-{name}.json")
P.gaps = [
    "Bottom: looked for pictures on 17 shop, magazine and used gear sites (fetch.py search and used), eBay, Reverb, Marktplaats, Yahoo Auctions and in the maker's page; no picture of the underside was found (one eBay listing with 16 pictures refuses our tool: https://www.ebay.com/itm/296490228590). The four foot blocks are seen only end on; whether they are short blocks or long rails, the spindle cavity, the screws and the label are not known.",
    "Left and right end: no picture from straight on; both ends were laid flat from the three-quarter views.",
    "Inside: no opened unit, no service manual and no exploded view was found; no spare parts are on sale.",
    "Heights of the POWER button, of the jack collar and of the sockets against the rear wall are estimated: both straight pictures look along them.",
    "Colour of the OVR lamps when lit: they are off in every picture.",
    "Real photos: seven studio photos by the maker, one by a magazine, two of a used unit and two on a stage; the other pictures are copies or composed.",
]
P.brief = dict(
    summary="Flat black plastic controller for tablets, 129 x 310 x 26 mm, two channels side by side; grey, white and light blue print with halftone dot fields; tall fluted knobs, clear lit keys with black tops, a turned aluminium browse knob in the middle of a light grey band.",
    start_from="The Reloop RMX packets for the fader cap (same moulding) and the Mixtour Pro dossier for the overall idea; the Pro is another unit, nothing was copied from it.",
    new_shapes=[
        "Halftone fields made of 0.57 mm dots.",
        "Knobs with a glossy skirt that dips into its hole.",
        "Browse knob with a turned face that mirrors light in sectors.",
        "Tapered lower shell with two finger recesses in the front wall.",
    ],
)
P.play = [
    "GAIN, HIGH, MID, LOW: level and equaliser of the channel; MASTER: overall level.",
    "T: the four keys below work as LOOP, SYNC, CUE and PLAY; C: they are hot cues C1 to C4.",
    "SHIFT with a key: the function in the thin frame below it (half loop, double loop, set grid, go to beginning, preview, queue, tab, fader start).",
    "FILTER: turn left for low-pass, right for high-pass; the lamp lights when the knob is off its middle; FX adds the effect.",
    "CUE VOL and CUE MIX: headphones level and mix of cue and master; the headphone keys send a deck to the headphones.",
    "TRACK SELECT: turn to browse, LOAD puts the track on a deck, BACK goes back; hold T and turn to seek.",
    "Channel faders and crossfader.",
    "LED METER switch in the front wall: the lamps show the master or both decks (PFL).",
]
