# USERTEST-A: a first-time DJ builds a two-deck controller (Start to Review, desktop then phone)

**Verdict: yes, they finish, on desktop and on phone.** Start → Two-deck essentials → every chapter → Finish → Engraving → Connect → Review → copy code → reload all worked. The build code loaded back the same build, to the dollar, in a fresh browser and on the phone.
**What delighted them:** the camera flies to the jog, buttons and browse knob for each chapter. Every tile says what it costs and how much the body grows. While dragging, the model says "Drop on deck 1: the body grows 88 mm deeper". The build check explains problems in plain words and has one-click fixes. The price breakdown is labelled as an estimate. Dark mode changes only the app.
**What nearly derailed them:** they dragged extra pads onto the board and the pads went to a "deck 3" they never asked for. The build turned red, and the suggested fixes started growing a third deck. Undo saved them.
**What confused them:** after that, the Pads chapter said "all 4 decks". "All parts" → Next jumped straight to Connect. The "Front centre" engraving spot put their name under the crossfader.
**Severity counts:** 0 blockers, 5 should-fix, 16 nice.

Build tested: my own snapshot of commit `21b73ed` (exported with `git archive`, built to `/tmp/storya/dist`, served on :5201). Headless Chromium with SwiftShader. Desktop at 1440×900, a check at 1024×768, and a 390×844 touch phone. All pictures are in `/tmp/storya/shots/` (desktop `a*.png`, phone `p*.png`). I looked at every picture before describing it. No speed or frame-rate verdicts. The browser console showed no errors, only three.js and GL driver warnings.

## The path, as the person

1. Start screen (a01). "Design your own DJ gear" card → **Start building**. This only closes the card; nothing else moves (a02). They scroll and see that "Two-deck essentials, from $960" is already picked (a03). **Next: Build**.
2. Body (a06). They tap Slope **Gentle**. The camera drops to a side view showing the tilt, rear legs appear, and the price goes +$10 (a07). They tap Feet **Round** (a08).
3. Decks: they keep 2 (a09). Platters and jogs: the camera flies to the jog (a10). They pick **7 inch**: the board widens and the price is +$110, as the tile promised (a11). They pick **Vinyl record**: the platters turn into records (a12). Delight.
4. Transport: **Club round**. Big round CUE and play buttons appear (a13, a14). Pads: **Rainbow** lights (a15, a16).
5. Adding pads by dragging (a17–a33). This is where they got stuck; see SF-1.
6. Loops: they pick the **Auto-loop knob** (a34, a35). Mixer: **60 mm** faders (a36, a37). Effects: **Add an effects unit** (a38, a39). Browse: **Add a main screen**, which shows a track list on the board (a40, a41). Delight.
7. Finish: a **blue** body (a42–a44). Engraving: they type **DJ SAM** and tap **Front centre**. The name lands under the crossfader. The build check flags it, and **Move it to free space** fixes it (a45–a50); see SF-4.
8. Dark mode from the toolbar: the app goes dark and the unit looks the same. Nothing on the unit blooms or glows (a51, a52, a63).
9. Price: the breakdown, a retail comparison, and "Estimate only. Nothing here is for sale yet." (a53). Connect: **Switch to a power adapter** clears the USB suggestion (a54, a55). Review: a clear summary, "Your build comes to $1,540", and the build check is green (a56).
10. **Copy build code** → toast (a57). Page reload: the build survived, but they landed on Start (a58). In a fresh browser, they had to find Load in Review (a59–a62); see SF-5. The loaded build is identical ($1,540, blue, DJ SAM, screen, 32 pads).
11. Extras: right-clicking the jog gives a menu for the jog (a64); its Edit opens the jog editor and the camera moves to the jog (a65). Searching "jog size" jumps to Wheel size (a66–a68). At 1024×768: model on the left, editing on the right, no clipping (a69).
12. Phone (p01–p22): the same story with taps. A 7 inch jog (p04–p06). Finger-dragging pads onto the model worked (p09–p12). Engraving top centre (p13–p15). Dark mode, Review, price sheet (p16, p17). Copy code, reload, and loading the desktop code on the phone all worked (p18–p21). Build check sheet (p22).

## Should-fix

### SF-1: Dragged pads go to a "deck 3" the person never made, and the build check's fixes grow a third deck
- **Steps (desktop):** Build → All parts → **Add a component** → search "pads" → drag **Performance pads** onto the front of the board (a19, a20). Then drag it again right next to deck 1's play/cue (a26).
- **Expected:** more pads for one of my two decks. Dropping next to deck 1 should mean deck 1.
- **What happened:** the Deck chips on every row default to **3** on a 2-deck build. The drop hint says "Drop on deck 3", even when hovering right beside deck 1 (a20, a26). After the drop, the header turns red: "Not playable yet: 1 to fix" (a21). The build check says "Deck 3 has no play or cue buttons" and offers "Add play and cue buttons to deck 3", "Add a jog wheel to deck 3" and "Add a channel strip for deck 3" (a23). No fix says "move these pads to deck 1 or 2". A beginner presses the obvious fix button: the body grows **196 mm wider** (+$100) and a half third deck appears. A suggestion right below then says "the chassis is about 22% bigger than it needs to be" (a24). Undo twice recovered it (a25). It only worked once they noticed the small "1 2 3" chips and picked 1 (a29–a31). The same default appears on the phone (p09). There they picked 1 before dragging (p10).
- **Pictures:** a19, a20, a21, a22, a23, a24, a25, a26, a29, a30, a31, p09, p10.

### SF-2: After adding a second pad bank per deck, the Pads chapter says "all 4 decks" and lists each deck twice
- **Steps:** add a pad bank to deck 1 (drag) and to deck 2 (Add) (a31, a32). Then open the Pads chapter (at 1024×768, a69).
- **Expected:** "Choices apply to both decks", as it said before.
- **What happened:** "Performance pads · **Choices apply to all 4 decks**". The "Every option for" row reads **Deck 1, Deck 1, Deck 2, Deck 2**. The person has two decks and is now unsure what they built. The tile prices also doubled (1 × 8 is now +$110), with no explanation.
- **Pictures:** a32, a33, a69.

### SF-3: "Next" from All parts skips straight to Connect, past the chapters not done yet
- **Steps:** while on chapter 4 (Pads), tap **All parts** to add a part. The footer button now reads **Next: Connect** (a17, a18). On the phone, after doing only chapters 1–2, the unlabelled ≡ (All parts) icon also shows **Next: Connect** (p07).
- **Expected:** Next carries on with the guide (Loops and cues), or at least the Finish and Engraving chapters.
- **What happened:** pressing Next would skip Loops, Mixer, Effects, Browse, Finish and Engraving. A beginner who follows the blue button never sees them. The ticks on the chapter tabs are the only clue. The person here went back by tapping the chapter tab (a34) only because they knew it was there.
- **Pictures:** a17, a18, p07.

### SF-4: The "Front centre" quick place puts the name under the crossfader, and the build check then flags it
- **Steps:** Engraving → Top → type "DJ SAM" → tap **Front centre** (a46, a47, a48).
- **Expected:** a one-tap spot that looks good and is clear of controls.
- **What happened:** "DJ SAM" sits right under the crossfader cap (a48). The header drops from "Playable as is" to **"Playable, with things to check"**: "'DJ SAM' is hidden under Crossfader" (a49). **Move it to free space** fixes it in one click (a50), but the app's own suggested spot made the problem. Also in a48, the close-up camera draws the model over the page title (CUSTOM DJ GEAR / Two-deck essentials); see N-5.
- **Pictures:** a46, a48, a49, a50.

### SF-5: Loading a build code is only at the bottom of Review; the Start screen and search can't find it
- **Steps:** in a fresh browser (another day, another computer), the person has their code on the clipboard. They look on Start: no "open a saved design" or "load a code" (the page text has no "code" or "load" at all). They press Ctrl K and type "build code", "load", "paste" (a59).
- **Expected:** a way to reopen my design where I start, or from search.
- **What happened:** search offers only **Copy build code**. "load" finds the deck **Load buttons** setting, and "paste" finds nothing useful. They had to guess the Review tab and scroll to "Need a moment? → Load a build code" (a60). From there the paste-and-load worked perfectly, with an Undo toast (a61, a62, p20, p21).
- **Pictures:** a59, a60, a61, a62, p21.

## Nice

- **N-1:** **Start building** on the welcome card only closes the card. The person expected it to take them somewhere, like the first chapter (a01 → a02).
- **N-2:** Chapter numbering changes between screens. Start lists 11 chapters with Body as 1 (a01). Build calls Decks "1" and "PART 1 OF 8", while Finish and Engraving have no number (a09).
- **N-3:** The chapter tab row is cut off at the right edge ("Loops and cue", a06, a09). Chapters 6–8 are hidden with no scroll hint.
- **N-4:** Feet: tapping **Round** leaves **Rear legs** ticked too. Two ticks in a row that looks single-choice puzzled them (a08).
- **N-5:** In close-ups the 3D model is drawn over the page title, which becomes unreadable (a48). On the phone, the "Performance pads" label covers most of the small model after a drop (p11, p12).
- **N-6:** The toolbar view chip (**Top**) stays highlighted after a chapter or fix has moved the camera to another angle (a24, a25, a34–a41).
- **N-7:** The price promised on the add list doesn't match what is added. The row said +$71 for deck-1 pads, but the estimate went +$90 ($1,100 → $1,190, a29 → a31). On the phone, +$70 was promised and $80 added (p10 → p11). Both are labelled estimates, but the person noticed.
- **N-8:** The All parts list says "Jog wheel: 7 inch (178 mm) · Vinyl record · **None**". "None" of what? (text under a17).
- **N-9:** The Effects and Finish cameras use a steep diagonal angle with deck 1 top-left and deck 2 bottom-right. The person had to work out which way was front (a39, a42, a43).
- **N-10:** Right-clicking a round jog offers "Rotate a quarter turn". The menu is otherwise right for the jog (a64).
- **N-11:** Search understands settings ("jog size") but not plain wishes ("bigger jog" → nothing). It does show helpful examples (a66, a67).
- **N-12:** In the per-deck jog editor (Edit from the right-click menu, or search), the size tiles have no "+$ · body wider" lines, unlike the chapter tiles (a68 vs a11).
- **N-13:** After a reload, the build and dark mode are kept, but the person lands on Start. The Start/Build/Connect ticks are gone and Undo history is empty (a58, p19).
- **N-14:** "At 534 mm deep, this is hard to transport" is the only suggestion with no button. "Tighten the layout" doesn't say how (a50, p22).
- **N-15:** Phone: the All parts tab is an unlabelled ≡ icon (p07). While dragging, the drop hint banner is half hidden under the "Performance pads" drag chip (p10). The "Build code copied" toast covers the "Load a build code" button (p18).
- **N-16:** Phone: the pad grid in the free-form part editor is a plain dropdown ("2 × 4 ▾"), while the chapter uses picture tiles (p12).

## Against the owner's rules (what this person saw)

- **Model left, editing right on desktop:** yes at 1440 (all a*) and at 1024 (a69). On the phone, the model is on top and the panel below.
- **Parts dragged from the right onto the model:** yes. The drop preview is excellent (a20, a30, p10). The deck the part goes to is decided by a chip, not by where you drop it (SF-1).
- **Guided, tailored editing with the camera moving to the part:** yes for Body/tilt, Jogs, Transport, Loops, Browse and Engraving. Free-form and phone editors fall back to a dropdown in places (N-16).
- **Price is a labelled estimate:** yes, everywhere (a53, a56, p17).
- **Dark mode is the app only:** yes. The model looks the same, and "Shows the app in dark colours. The unit looks the same." is written in Finish. I saw no glow or bloom on the unit in dark mode (a51, a52, a63, p16).
- **Search jumps to any setting:** yes for setting names (a67, a68). It can't find "Load a build code" (SF-5).
- **Right-click menus fit the thing clicked:** yes for the jog (a64).
- **Editing one part keeps the unit coherent:** adding deck-2 pads "tidied the layout" so both decks match (a33). The phantom deck 3 (SF-1) is where coherence broke for a beginner.
