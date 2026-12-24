# Standard parts in DJ gear

Made 2026-12-24. Lengths in mm. 138 parts, 1114 sizes from the maker or the standard, 516 from a distributor or third party, 153 measured by us off maker drawings.

How to read the numbers:
- plain number: printed by the part maker or the standard, or read from the maker's own 3D model
- ³ : from a distributor or a third party (KiCad library, community model, a copy of a maker drawing)
- ~ : measured by us off the maker's drawing, good to about 0.15 mm (0.03 mm where the JSON note says "exact")
- "from a photo": measured by us on a product photo, good to about 0.3 to 0.5 mm, given only where no drawing exists

Every number has its source link and tolerance in `standard-parts.json`. Sizes we could not confirm are listed there under `missing`, never guessed. **views** opens our own picture of the part from every side on a mm grid (folder `renders/`). **Exact part** after a name means that a DJ maker or spare-part shop names that very part. All others are the usual type for that job, so check them against one photo of the device first.

## Which one is it?

**XLR on a visible 26 x 31 plate, or only a round collar?**

- Plate 26 x 31 with two screws on a diagonal: xlr_female_d_neutrik_nc3fd_s / xlr_male_d_neutrik_nc3md_s
- Round metal collar about 21.7 across, two screws 19.8 apart both ways, no plate: xlr_female_pcb_neutrik_b / xlr_male_pcb_neutrik_b
- Black plastic collar about 22 across, no metal ring, two screws 19.8 apart both ways: xlr_female_pcb_neutrik_a / xlr_male_pcb_neutrik_a
- Black collar about 24 across, screws about 25 x 19 apart (Reloop RMX-95): other make, no drawing: see Checked on real gear

**XLR with a big hole in the middle of the insert?**

- Collar about 22 across, screws 19.8 apart both ways: combo_neutrik_ncj6fa
- Collar 23.4 across, stands well out of the panel, screws 20 x 23 apart (Numark Scratch): combo_neutrik_ncj6fi_ncj10fi

**6.35 mm jack: what holds it?**

- Shiny metal hex, nose rounds into the hole, 11 across flats: jack_6_35_nut_neutrik_nmj2hc_s
- Flat hex nut on a black plastic thread: jack_6_35_thread_rean_nrj6hf (body 15.75 wide) or jack_6_35_thread_neutrik_nmj6hfd2 (body 18.2 wide)
- Metal hex nut on a metal thread, often with a flat washer: jack_6_35_enclosed_switchcraft_hidjax
- Metal hex nut and wide washer on a black thread, metal ring in the mouth (Reloop): other make, no drawing: see Checked on real gear
- 26 x 31 plate with a release tab: jack_6_35_d_neutrik_nj3fp6c

**3.5 mm jack: is there a nut?**

- Knurled nut 8 across on a 6 mm thread: jack_3_5_thread_lumberg_1503_09 / jack_3_5_thread_vertical_lumberg_1502
- Plain plastic ring, no nut: jack_3_5_plain_samesky_sj1_353 / jack_3_5_plain_low_kycon_stx3000 (hole closer to the board)

**RCA socket: single or in a block?**

- Held by its own metal hex, coloured ring on the panel: rca_jack_panel_rean_nys367
- One socket in its own plastic block: rca_jack_pcb_single_kycon_klpx (centre 6.5 above the board) or rca_jack_pcb_single_samesky_rcj04 (8.0)
- Two sockets, one above the other, with a screw to the right of them: rca_jack_pcb_stacked_pair_rcj22
- Four sockets with one screw in the middle: rca_jack_pcb_2x2_switchcraft_pjras2x2s01

**USB port shape?**

- Flat slot 12.5 x 5.1: usb_a_receptacle
- Nearly square, two top corners cut, 8.45 x 7.8: usb_b_receptacle
- Pill slot 8.3 x 2.6: usb_c_receptacle

**Mains inlet?**

- Three blades, pointed flange with a screw in each ear, 48 x 23: iec_c14_schurter_6100_3 (Reloop Elite and Denon DJ PRIME 4 G2 have a 50 x 22 make: see Checked on real gear)
- Three blades, only a rounded block 30 x 22 comes through the panel, two plain screws beside it: iec_c14_block_qualtek_703w
- Three blades with a small drawer beside them: iec_c14_fused_jr101
- Three blades, drawer and rocker in one plate, a screw on each side: iec_c14_switch_fuse_module
- Three blades, drawer and rocker in one plate 50 x 30.5, no screws: iec_c14_switch_fuse_snap_in
- Three blades in a plain rectangle, no screws: iec_c14_snap_in
- Two round pins in a figure-8 hole: iec_c8_snap_in
- Two blades in the same hole as a C14, no earth blade: iec_c18_inlet

**Fader: which mechanism is under the cap?**

- Cap can be driven by the unit (motor), 100 mm travel: fader_alps_rsa0n_motor_100
- Steel open frame, T-bar lever 18.5 wide, no motor: fader_alps_k
- Slim box about 8 wide, thin single lever: fader_alps_rs6011_60 or fader_bourns_pta
- Black block with an 8 mm wide stem and two M3 screws 65 apart: crossfader_innofader (short body: crossfader_mini_innofader)
- Two thick guide rods and a white label: crossfader_penny_giles_pgfx3000
- Other contactless swap faders: crossfader_stokyo_kutter, crossfader_ecler_eternal, crossfader_hercules_t7

**Encoder or potentiometer?**

- Turns without end, clicks, no pointer needed: encoder. 7 mm bushing: encoder_alps_ec11_vertical
- Same with a smooth 9 mm collar, 10 tall, no nut: encoder_alps_ec11k_9mm_bushing
- Same with a threaded 9 mm bushing: encoder_ec12 (body 12.4 wide) or encoder_16mm_m9 (body 16 wide)
- Black toothed drum 9 mm across under the cap: encoder_alps_ec11g_serrated
- Stops at both ends, plastic shaft, no thread round it: pot_alps_rk09k
- Stops at both ends, 7 mm thread and nut: pot_9mm_m7 (body 9.5 wide) or pot_16mm_m7 (body about 18 wide)

**Small button switch under a cap?**

- Square steel top 6 x 6, round 3.5 plunger: tact_omron_b3f_6mm / tact_alps_skhh_6mm
- Square steel top 12 x 12: tact_omron_b3f_12mm
- Very flat, 5.2 x 5.2, soldered on the surface: tact_alps_skqg_5_2mm
- Round body 6 to 6.2 across: tact_alps_skrg_round / tact_panasonic_evq11_6mm (Denon DJ PRIME 4)

**MIDI socket (5-pin DIN)?**

- Plain front plate, 19.7 wide: din_5_pcb_lumberg_0105_05
- Three small holes in the front plate, 20 wide: din_5_pcb_samesky_sds_50j

**DC socket: 2.1 or 2.5 pin?**

- Thin pin (2.0 to 2.1) in a 6.3 to 6.5 hole: dc_jack_pcb_5_5x2_1
- Thicker pin (2.5), same hole: dc_jack_pcb_5_5x2_5

**Round arcade button: 24 or 30?**

- Outside ring 27 across: arcade_button_sanwa_obsf24
- Outside ring 33.2 across: arcade_button_sanwa_obsf30

**Screw head?**

- Dome with a straight rim and a cross: screw_pan_phillips_iso7045
- Same head with a star: screw_pan_torx_iso14583
- Low dome, no rim, hexagon: screw_button_hex_iso7380
- Flush, cross: screw_countersunk_phillips_iso7046
- Flush, star: screw_countersunk_torx_iso14581
- Tall cylinder, hexagon: screw_socket_cap_iso4762

**7 inch screen: which shape? Divide picture width by height.**

- 1.80 (153.8 x 85.6 or 154.2 x 85.9): lcd_7_0_800x480 / lcd_7_0_1024x600_touch
- 1.67: lcd_7_0_800x480_15_9
- 1.60: lcd_7_0_1280x800


## XLR sockets

| Part | Sizes a modeller needs (mm) | Panel hole / travel | Link |
|---|---|---|---|
| **XLR female, 3 pin, D flange (metal, PUSH latch)**<br>NC3FD-S-1-B (same outline as NC3FD-L-1)<br>`xlr_female_d_neutrik_nc3fd_s` | flange width **26**; flange height **31**; collar diameter **23.6**; collar projection **2.7**; flange thickness **2**; screw hole spacing x **19**; screw hole spacing y **24**; depth collar front to shell rear **21** | round hole min diameter: **23.6**; round hole min diameter catalogue: **24**; screw hole diameter: **3.1**; screw hole diameter catalogue: **3.4**; screw hole spacing x: **19**; screw hole spacing y: **24** | [drawing](https://cdn.shopify.com/s/files/1/0628/4404/3505/files/NT-NC3FD-S-1-B_spec_sheet.pdf#page=3) · [photo](https://images.static-thomann.de/pics/bdb/_27/279122/11446591_800.jpg) |
| **XLR male, 3 pin, D flange (metal)**<br>NC3MD-S-1-B (same outline as NC3MD-L-1)<br>`xlr_male_d_neutrik_nc3md_s` | flange width **26**; flange height **31**; collar diameter **23.6**; collar projection **2.7**; flange thickness **2**; screw hole spacing x **19**; screw hole spacing y **24**; depth collar front to shell rear **21** | round hole min diameter: **23.6**; round hole min diameter catalogue: **24**; screw hole diameter: **3.1**; screw hole diameter catalogue: **3.4**; screw hole spacing x: **19**; screw hole spacing y: **24** | [drawing](https://cdn.shopify.com/s/files/1/0628/4404/3505/files/NT-NC3MD-S-1-B_spec_sheet.pdf#page=3) · [photo](https://images.static-thomann.de/pics/bdb/_39/391800/11950041_800.jpg) |
| **XLR female, PCB type, metal front, no D flange (B series)**<br>NC3FBV1 / NC3FBH series<br>`xlr_female_pcb_neutrik_b` | front width **25.3**; front height **25.3**; collar diameter **21.7 ~**; collar projection **2.7**; screw hole spacing x **19.8**; screw hole spacing y **19.8**; body depth **19.5** | round hole min diameter: **22**; screw hole diameter: **3.2**; screw hole spacing x: **19.8**; screw hole spacing y: **19.8** | [drawing](https://images.static-thomann.de/pics/atg/atgdata/document/manual/114029_neurik_connectors_guide.pdf#page=20) |
| **XLR male, PCB type, metal front, no D flange (B series)**<br>NC3MBV / NC3MBH series<br>`xlr_male_pcb_neutrik_b` | front width **25**; front height **25**; collar diameter **21.7 ~**; collar projection **2.7**; screw hole spacing x **19.8**; screw hole spacing y **19.8**; body depth **19** | round hole min diameter: **22**; screw hole diameter: **3.2**; screw hole spacing x: **19.8**; screw hole spacing y: **19.8** | [drawing](https://images.static-thomann.de/pics/atg/atgdata/document/manual/114029_neurik_connectors_guide.pdf#page=20) · [photo](https://images.static-thomann.de/pics/bdb/_19/198949/11851765_800.jpg) |
| **XLR female, PCB type, black plastic (A / AA series)**<br>NC3FAAV2 (drawing used here); NC3FAAH, NC3FAH1, NC5FAV / NC5FAH share the front<br>`xlr_female_pcb_neutrik_a` | front width **25**; front height **25**; collar diameter **21.8 ~**; collar projection **2.7**; insert diameter **15.8 ~**; contact hole diameter **2.5 ~**; push tab width **10 ~**; push tab height **5.4 ~**; body depth **19.5**; axis above base **12.5** | round hole min diameter: **22**; screw hole diameter: **3.2**; screw hole spacing x: **19.8**; screw hole spacing y: **19.8** | [drawing](https://images.static-thomann.de/pics/atg/atgdata/document/diagram/201740_zeichnung.pdf#page=1) · [photo](https://images.static-thomann.de/pics/bdb/_20/201740/11247275_800.jpg) |
| **XLR male, PCB type, black plastic (A series)**<br>NC3MAV-0 / NC5MAH<br>`xlr_male_pcb_neutrik_a` | front width **25**; front height **25.35**; collar diameter **22 ~**; collar projection **2.7**; screw hole spacing x **19.8**; screw hole spacing y **19.8**; body depth **19.5**; axis above base **12.5** | round hole min diameter: **22**; screw hole diameter: **3.2**; screw hole spacing x: **19.8**; screw hole spacing y: **19.8** | [drawing](https://images.static-thomann.de/pics/atg/atgdata/document/manual/114029_neurik_connectors_guide.pdf#page=19) · [photo](https://images.static-thomann.de/pics/bdb/_39/396643/11573399_800.jpg) |

## XLR / 6.35 mm combo sockets

| Part | Sizes a modeller needs (mm) | Panel hole / travel | Link |
|---|---|---|---|
| **XLR / 6.35 mm combo, small square front (A series)**<br>NCJ6FA-H / NCJ6FA-V<br>`combo_neutrik_ncj6fa` | front width **25**; front height **25**; collar diameter **21.9 ~**; insert projection **5.7**; jack hole diameter **6.5 ~**; screw hole spacing x **19.8**; screw hole spacing y **19.8**; depth behind flange front h **24.5** | round hole min diameter: **22**; screw hole diameter: **3.2**; screw hole spacing x: **19.8**; screw hole spacing y: **19.8** | [drawing](https://images.static-thomann.de/pics/atg/atgdata/document/manual/114029_neurik_connectors_guide.pdf#page=26) · [photo](https://images.static-thomann.de/pics/bdb/_25/250931/11450176_800.jpg) |
| **XLR / 6.35 mm combo, large front (I series)**<br>NCJ6FI-H, NCJ6FI-S, NCJ10FI-H<br>`combo_neutrik_ncj6fi_ncj10fi` | front width **27**; front height **30**; collar diameter **23.4 ³**; collar projection **7 ³**; insert projection **7**; depth behind flange **25.4**; axis above base **15** | round hole min diameter: **23.8**; screw hole diameter: **3.2**; screw hole spacing x: **20**; screw hole spacing y: **23** | [drawing](https://images.static-thomann.de/pics/atg/atgdata/document/manual/114029_neurik_connectors_guide.pdf#page=25) · [photo](https://images.static-thomann.de/pics/bdb/_11/114029/11446496_800.jpg) |

## RCA (phono) sockets

Two sockets of a pair can stand one above the other or side by side. Read that off the rear photo.

| Part | Sizes a modeller needs (mm) | Panel hole / travel | Link |
|---|---|---|---|
| **RCA socket, single, panel nut type**<br>NYS367-0 / -2 / -4 / -5 / -6 / -9<br>`rca_jack_panel_rean_nys367` | barrel outer diameter **8.3**; barrel length **7.5**; coloured ring diameter **15.5**; hex across flats **12**; centre hole diameter **3.3 ~**; insulator face diameter **7.1 ~**; ring height **0.6 ~**; hex height **2 ~** | thread: **M8 x 0.75** | [drawing](https://images.static-thomann.de/pics/atg/atgdata/file/diagram/325878_nys367_0_drawing.pdf#page=1) · [photo](https://images.static-thomann.de/pics/bdb/_32/325878/11349387_800.jpg) |
| **RCA socket, single, PCB, horizontal**<br>KLPX-0848A-2-x (x = colour)<br>`rca_jack_pcb_single_kycon_klpx` | barrel diameter **8.3**; barrel projection from body face **9.5**; barrel front edge radius **1.25**; centre hole diameter **3.3**; body width **10**; body height above board **11.5**; body depth **10**; barrel axis above board **6.5** |  | [views](renders/rca_jack_pcb_single_kycon_klpx.png) · [drawing](https://cloud.kycon.com/Pub_Eng_Draw/KLPX-0848A-2-x.pdf) |
| **RCA sockets, stacked pair, PCB, horizontal**<br>RCJ-22 series; Kycon KLP42X-60 has the same body<br>`rca_jack_pcb_stacked_pair_rcj22` | vertical spacing **14**; barrel diameter **8.3**; barrel projection from body face **7.8**; collar diameter **10.2**; collar thickness **1.4 ³**; body width **16**; body height **27.4**; body depth **11.2 ³**; <br>from a photo: fixing screw beside socket axis **7**; fixing screw above lower axis **7** |  | [drawing](https://www.sameskydevices.com/product/resource/rcj-22.pdf) · [photo](https://images.static-thomann.de/pics/bdb/_46/468036/14232353_800.jpg) |
| **RCA sockets, block of four (2 x 2), PCB, horizontal**<br>PJRAS2X2S01<br>`rca_jack_pcb_2x2_switchcraft_pjras2x2s01` | column spacing **14 ³**; row spacing **14 ³**; barrel diameter **8.3 ³**; barrel projection from body face **8.2 ³**; collar diameter **10.5 ³**; body width **27 ³**; body height **28.5 ³**; body depth **13.7 ³** |  | [drawing](https://raw.githubusercontent.com/tbdtechpro/tbd-kicad/HEAD/tools/build_models.py) · [photo](https://images.static-thomann.de/pics/bdb/_45/459794/14243763_800.jpg) |
| **Single RCA socket, board mount, taller body (RCJ-04x)**<br>RCJ-04x (x = colour)<br>`rca_jack_pcb_single_samesky_rcj04` | body width **10 ³**; body height above board **13 ³**; body depth **10 ³**; barrel axis above board **8 ³**; barrel diameter **8.3 ³**; barrel projection from body face **9.4 ³** |  | [drawing](https://www.sameskydevices.com/product/resource/rcj-04.pdf) |

## 6.35 mm (1/4 inch) jacks

| Part | Sizes a modeller needs (mm) | Panel hole / travel | Link |
|---|---|---|---|
| **6.35 mm TRS socket on a D flange, locking**<br>NJ3FP6C (-B black)<br>`jack_6_35_d_neutrik_nj3fp6c` | flange width **26**; flange height **31**; collar diameter **23.6**; collar projection **6 ~**; bore diameter **6.5 ~**; screw hole spacing x **19**; screw hole spacing y **24**; overall depth **37** | round hole diameter: **24**; screw hole diameter: **3.4**; screw hole spacing x: **19**; screw hole spacing y: **24** | [drawing](https://images.static-thomann.de/pics/atg/atgdata/document/diagram/105172_zeichnung.pdf#page=1) · [photo](https://images.static-thomann.de/pics/bdb/_10/105172/11866335_800.jpg) |
| **6.35 mm socket, chrome ferrule nut**<br>NMJ2HC-S<br>`jack_6_35_nut_neutrik_nmj2hc_s` | hex across flats **11**; ferrule height above panel **3.74**; ferrule flange diameter **15.6 ~**; bore diameter **6.4 ~**; body width **18.2**; body height **15.45**; body length **20.61**; axis above base **7.92** | round hole diameter: **11.4** | [drawing](https://images.static-thomann.de/pics/atg/atgdata/file/diagram/248565_zeichnung.pdf#page=1) · [photo](https://images.static-thomann.de/pics/bdb/_24/248565/11869635_800.jpg) |
| **6.35 mm TRS socket, black plastic threaded nose (slim)**<br>NRJ6HF (-1)<br>`jack_6_35_thread_rean_nrj6hf` | thread nose diameter **11 ³**; thread nose length **8.9 ³**; body width **15.75 ³**; body length **24.3 ³**; metal nut across flats **12.7 ³**; nut thickness same thread **2.39 ³** |  | [drawing](https://gitlab.com/kicad/libraries/kicad-footprints/-/raw/master/Connector_Audio.pretty/Jack_6.35mm_Neutrik_NRJ6HF_Horizontal.kicad_mod) · [photo](https://images.static-thomann.de/pics/bdb/_29/296514/10889627_800.jpg) |
| **6.35 mm TRS socket, threaded nose, wide body (M series)**<br>NMJ6HFD2 (threaded nose), NMJ6HCD2 (short nose for ferrule nut)<br>`jack_6_35_thread_neutrik_nmj6hfd2` | thread nose diameter **11 ³**; thread nose length **8.85 ³**; body width **18.2 ³**; body length threaded **21 ³**; metal nut across flats **12.7 ³**; nut thickness same thread **2.39 ³**; short nose diameter **11.4 ³**; short nose length **3 ³** |  | [drawing](https://gitlab.com/kicad/libraries/kicad-footprints/-/raw/master/Connector_Audio.pretty/Jack_6.35mm_Neutrik_NMJ6HFD2_Horizontal.kicad_mod) · [photo](https://images.static-thomann.de/pics/bdb/_55/552768/17668448_800.jpg) |
| **6.35 mm jack, closed moulded body, metal threaded bushing**<br>Hi-D Jax 111, 112A, 113 (mono); 112B, 113B, 114B (stereo); L prefix = long bushing, N prefix = nylon bushing<br>`jack_6_35_enclosed_switchcraft_hidjax` | bushing length **7.01**; bore diameter **6.35**; nut across flats **12.7 ³**; nut thickness **2.39 ³**; min centre spacing **15.88**; max panel thickness **3.96** | round hole diameter: **9.525** | [drawing](https://images.static-thomann.de/pics/atg/atgdata/document/specs/211750_datasheet.pdf#page=1) · [photo](https://images.static-thomann.de/pics/bdb/_21/211750/11835905_800.jpg) |

## 3.5 mm jacks

| Part | Sizes a modeller needs (mm) | Panel hole / travel | Link |
|---|---|---|---|
| **3.5 mm TRS socket, threaded bushing with knurled nut, horizontal**<br>1503 09<br>`jack_3_5_thread_lumberg_1503_09` | bushing diameter **6**; bushing length **3.5**; bore diameter **3.6**; nut diameter **8**; nut thickness **2**; body width **11.5**; body depth **14.1**; axis above board **3** |  | [views](renders/jack_3_5_thread_lumberg_1503_09.png) · [drawing](https://downloads.lumberg.com/datenblaetter/en/1503_09.pdf) |
| **3.5 mm TRS socket, threaded, vertical**<br>1502 08 (round), 1502 03 (square body)<br>`jack_3_5_thread_vertical_lumberg_1502` | bushing diameter **6**; bushing length **4.5**; nut diameter **8**; nut thickness **1.85**; bore diameter **3.6**; lead in diameter **4.2**; board to panel **11.8** |  | [views](renders/jack_3_5_thread_vertical_lumberg_1502.png) [views 2](renders/jack_3_5_thread_vertical_lumberg_1502__1502_03.png) · [drawing](https://downloads.lumberg.com/datenblaetter/en/1502_08.pdf) |
| **3.5 mm TRS socket, plain round nose (no thread)**<br>SJ1-3533NG<br>`jack_3_5_plain_samesky_sj1_353` | nose diameter **6**; nose length **4**; bore diameter **3.58**; body width **8.2**; body height **12.3**; body depth **14**; axis above board **7** |  | [views](renders/jack_3_5_plain_samesky_sj1_353.png) · [drawing](https://www.sameskydevices.com/product/resource/sj1-353xng.pdf) |
| **3.5 mm TRS socket, plain nose, low profile**<br>STX-3000<br>`jack_3_5_plain_low_kycon_stx3000` | nose diameter **6**; nose length **1.9**; bore diameter **3.6**; lead in diameter **4.8**; body width **7.2**; body height **5.4**; total depth **14**; axis above board **2.9** |  | [views](renders/jack_3_5_plain_low_kycon_stx3000.png) · [drawing](https://www.kycon.com/Pub_Eng_Draw/STX-3000.pdf) |
| **3.5 mm mono socket, vertical, Eurorack type (Thonkiconn)**<br>WQP-PJ398SM<br>`jack_3_5_vertical_pj398sm` | body width **9 ³**; body depth **10.45 ³**; bore diameter **3.6 ³**; bushing diameter **6 ³**; bushing length **5.5 ³**; knurled nut diameter **8 ³**; knurled nut thickness **2 ³**; hex nut across flats **7.8 ³** |  | [views](renders/jack_3_5_vertical_pj398sm.png) [views 2](renders/jack_3_5_vertical_pj398sm__knurled_nut.png) · [drawing](https://gitlab.com/kicad/libraries/kicad-footprints/-/raw/master/Connector_Audio.pretty/Jack_3.5mm_QingPu_WQP-PJ398SM_Vertical_CircularHoles.kicad_mod) |

## USB ports

| Part | Sizes a modeller needs (mm) | Panel hole / travel | Link |
|---|---|---|---|
| **USB-A receptacle, single, horizontal**<br>67643 series (interface sizes from the USB 2.0 standard)<br>`usb_a_receptacle` | opening width **12.5**; opening height **5.12**; tongue width **11.1**; tongue thickness **1.84**; depth to floor **8.88**; shell outer width **13.1 ³**; shell outer height **5.72 ³**; front flare width **14.4 ³** |  | [views](renders/usb_a_receptacle.png) · [drawing](https://raw.githubusercontent.com/seuscq/books/master/usb_20.pdf#page=123) · [photo](https://images.static-thomann.de/pics/bdb/_45/459794/14243763_800.jpg) |
| **USB-A receptacle, two stacked**<br>UJ2-ADH-TH<br>`usb_a_stacked` | opening width **12.5**; opening height **5.12**; body width **13 ³**; body width over lips **15.1 ³**; body depth **16.95 ³** |  | [drawing](https://gitlab.com/kicad/libraries/kicad-footprints/-/raw/master/Connector_USB.pretty/USB_A_CUI_UJ2-ADH-TH_Horizontal_Stacked.kicad_mod) · [photo](https://images.static-thomann.de/pics/bdb/_56/567261/18856498_800.jpg) |
| **USB-B receptacle, horizontal**<br>USB-B1HS (OST), 2411 02 (Lumberg); interface sizes from the USB 2.0 standard<br>`usb_b_receptacle` | opening width **8.45**; opening height **7.78**; top corner chamfer **1.63**; tongue width **5.6**; tongue height **3.18**; tongue centre above opening centre **0.8**; depth to floor **8.88**; body width ost **12.1 ³** |  | [drawing](https://raw.githubusercontent.com/seuscq/books/master/usb_20.pdf#page=124) · [photo](https://images.static-thomann.de/pics/bdb/_46/468036/14232353_800.jpg) |
| **USB-C receptacle, horizontal**<br>USB4085 (through-hole), USB4105 (surface mount)<br>`usb_c_receptacle` | opening width **8.34 ³**; opening height **2.56 ³**; shell outer width **8.94 ³**; shell outer height **3.16 ³**; shell wall thickness **0.3 ³**; tongue width **6.7 ³**; tongue thickness **0.7 ³**; depth usb4085 **9.17 ³** |  | [views](renders/usb_c_receptacle.png) [views 2](renders/usb_c_receptacle__usb4105.png) · [drawing](https://raw.githubusercontent.com/roc-ops/Portrayal/HEAD/spec/schemas/standards.yaml) · [photo](https://images.static-thomann.de/pics/bdb/_64/647276/21476786_800.jpg) |
| **USB-A / USB-B on a D flange (reversible insert)**<br>NAUSB-W (nickel), NAUSB-W-B (black)<br>`usb_ab_d_neutrik_nausb_w` | flange width **26**; flange height **31**; flange thickness **2**; screw hole spacing x **19**; screw hole spacing y **24** | round hole min diameter: **23.6**; screw hole diameter: **3.1** | [drawing](https://images.static-thomann.de/pics/atg/atgdata/file/diagram/232496_zeichnung.pdf#page=1) · [photo](https://images.static-thomann.de/pics/bdb/_18/182683/9600114_800.jpg) |

## RJ45 / network

| Part | Sizes a modeller needs (mm) | Panel hole / travel | Link |
|---|---|---|---|
| **RJ45 jack, bare (link / LAN port)**<br>TE 1734264 class; Amphenol RJHSE-538X (shielded, two LEDs)<br>`rj45_jack_bare` | housing width **15.8 ³**; housing height **13.2 ³**; housing depth **18.6 ³**; opening body width **11.91 ³**; opening body height **6.83 ³**; opening shoulder width **6.3 ³**; latch slot width **4.06 ³**; contact pitch **1.02 ³** |  | [views](renders/rj45_jack_bare.png) · [drawing](https://raw.githubusercontent.com/roc-ops/Portrayal/HEAD/spec/schemas/standards.yaml) |
| **etherCON RJ45 on a D flange**<br>NE8FDP (nickel), NE8FDP-B (black), NE8FAH (PCB type)<br>`rj45_ethercon_d` | flange width **26**; flange height **31**; flange thickness **2**; screw hole spacing x **19**; screw hole spacing y **24** | round hole min diameter: **23.6**; screw hole diameter: **3.1** | [drawing](https://images.static-thomann.de/pics/atg/atgdata/file/diagram/232496_zeichnung.pdf#page=1) · [photo](https://images.static-thomann.de/pics/bdb/_18/183250/9600604_800.jpg) |

## DC barrel jacks

| Part | Sizes a modeller needs (mm) | Panel hole / travel | Link |
|---|---|---|---|
| **DC barrel jack 5.5 x 2.1 mm, PCB, horizontal**<br>PJ-102AH type, PJ-063AH<br>`dc_jack_pcb_5_5x2_1` | pj102ah opening diameter **6.5 ³**; centre pin diameter **2**; pj102ah body width **9 ³**; pj102ah body height **11 ³**; pj102ah body depth **14.4 ³**; pj102ah axis above board **6.5 ³**; hole diameter **6.3 ³** |  | [views](renders/dc_jack_pcb_5_5x2_1.png) [views 2](renders/dc_jack_pcb_5_5x2_1__pj063ah.png) · [drawing](https://gitlab.com/kicad/libraries/kicad-footprints/-/raw/master/Connector_BarrelJack.pretty/BarrelJack_Horizontal.kicad_mod) · [photo](https://images.static-thomann.de/pics/bdb/_55/552768/17668448_800.jpg) |
| **DC barrel jack 5.5 x 2.5 mm, PCB, horizontal**<br>694108106102 (2.5 pin), 694106106102 (2.0 pin)<br>`dc_jack_pcb_5_5x2_5` | body width **9**; body depth **14.7**; opening diameter **6.5**; centre pin diameter **2.5 ³**; mating plug outer diameter **5.5 ³** |  | [drawing](https://www.we-online.com/components/products/datasheet/694106106102.pdf) · [photo](https://images.static-thomann.de/pics/bdb/_55/552768/17668448_800.jpg) |
| **DC barrel jack 5.5 x 2.1 mm, round, panel mount with hex nut**<br>Adafruit 610<br>`dc_jack_panel_5_5x2_1` | flange diameter **14 ³**; flange height **2 ³**; hole diameter **6 ³**; thread diameter **12.5 ³**; thread width across flats **11 ³**; nut across flats **14 ³**; nut thickness **2.5 ³**; depth to terminal tips **17 ³** |  | [views](renders/dc_jack_panel_5_5x2_1.png) · [drawing](https://raw.githubusercontent.com/adafruit/Adafruit_CAD_Parts/main/610%20DC%20Jack/610%20DC%20Jack.step) · [photo](https://raw.githubusercontent.com/nophead/NopSCADlib/master/tests/png/jack.png) |

## BNC

| Part | Sizes a modeller needs (mm) | Panel hole / travel | Link |
|---|---|---|---|
| **BNC socket, PCB, horizontal, threaded nose**<br>B6252HB-NPP3G-50<br>`bnc_jack_pcb_amphenol_b6252` | barrel diameter **9.65 ³**; barrel length **12.1 ³**; bore diameter **8.25 ³**; width over lugs standard **11.02 ³**; bayonet lug diameter **2 ³**; thread diameter **12.7 ³**; body width **14.7 ³** | d hole diameter: **9.7 ³**; d hole across flat: **8.85 ³** | [views](renders/bnc_jack_pcb_amphenol_b6252.png) · [drawing](https://gitlab.com/kicad/libraries/kicad-packages3D/-/raw/master/Connector_Coaxial.3dshapes/BNC_Amphenol_B6252HB-NPP3G-50_Horizontal.step) · [photo](https://images.static-thomann.de/pics/bdb/_53/538452/17067369_800.jpg) |

## Mains inlets (IEC)

The hole for the plug is the same on every C14. Only the flange changes.

| Part | Sizes a modeller needs (mm) | Panel hole / travel | Link |
|---|---|---|---|
| **IEC C14 mains inlet, screw-on, no fuse**<br>6100-3<br>`iec_c14_schurter_6100_3` | flange width **48**; flange height **23**; flange thickness **2.5**; screw hole spacing **40**; front collar width **28**; front collar height **20.5**; opening width **24**; opening height **16** | front mount width: **28**; front mount height: **20**; rear mount width: **28.5**; rear mount height: **21**; screw spacing: **40**; corner radius max: **3**; panel thickness max: **8** | [drawing](https://catalogue.schurter.com/en/datasheet/typ_6100-3.pdf) · [photo](https://images.static-thomann.de/pics/bdb/_18/180400/11491929_800.jpg) |
| **IEC C14 mains inlet with fuse drawer**<br>719W-00/03 (Qualtek), JR-101-1F<br>`iec_c14_fused_jr101` | flange width over ears **44**; flange width **30 ³**; flange height **33**; flange thickness **3 ³**; screw hole spacing **36**; raised bezel width **28.3**; raised bezel height **31**; rear body depth **15 ³** | front mount width: **27.3**; rear mount width: **28.8**; height: **31.4**; screw spacing: **36**; screw hole diameter: **3.5** | [drawing](https://qualtekusa.com/wp-content/uploads/specsheets/719w0003.pdf) · [photo](https://raw.githubusercontent.com/nophead/NopSCADlib/master/tests/png/iecs.png) |
| **IEC C14 mains inlet with fuse drawer and rocker switch, screw-on**<br>719W-UEL (Qualtek); 3-in-1 module (inlet, fuse, switch)<br>`iec_c14_switch_fuse_module` | flange width over ears **48 ³**; flange width **33 ³**; flange height **57 ³**; flange thickness **3**; screw hole spacing **40**; raised bezel width **28**; raised bezel height **48 ³**; rear body depth **18.8** | long side: **46.5**; short side: **27.5**; corner radius: **3.5**; screw spacing: **40**; screw hole diameter: **4.5** | [drawing](https://www.qualtekusa.com/wp-content/uploads/2025/11/719w-uel.pdf) · [photo](https://raw.githubusercontent.com/nophead/NopSCADlib/master/tests/png/iecs.png) |
| **IEC C14 mains inlet with fuse drawer and rocker switch, snap-in**<br>723W-BEL<br>`iec_c14_switch_fuse_snap_in` | flange height **50**; flange width **30.5**; flange thickness **3**; rear body height **46**; rear body width **27**; rear body depth **18.8**; opening width **24**; opening height **16**; <br>from a photo: switch frame width **19.7**; switch frame height **13.9**; switch frame from end of plate **3.1**; gap round switch frame **0.8**; rocker width **15.7**; rocker height **10.3**; fuse drawer width **23.9**; fuse drawer height **8.5**; fuse drawer from end of plate **20.2**; fuse drawer tab width **4**; mouth from end of plate **30.5** | long side: **46.5**; short side: **27.5**; corner radius: **3.5**; panel thickness types: **1 / 1.2 / 1.5 / 2**; other make long side: **47 ³**; other make short side: **27 ³**; other make corner cut: **5.5 ³** | [drawing](https://qualtekusa.com/wp-content/uploads/specsheets/723w-bel.pdf) · [photo](https://www.qualtekusa.com/wp-content/uploads/2024/03/723W-BEL-360-01.jpg) |
| **IEC C14 mains inlet, screwed on from behind, plain block shows**<br>703W-00/03<br>`iec_c14_block_qualtek_703w` | front block width **30**; front block height **22**; front block corner radius **5**; screw hole spacing **40**; rear body width **27**; rear body height **19.2**; opening width **24**; opening height **16** | width: **30.5**; height: **22.5**; corner radius: **5**; screw spacing: **40**; screw hole diameter: **3.5** | [drawing](https://qualtekusa.com/wp-content/uploads/specsheets/703w0003.pdf) · [photo](https://images.static-thomann.de/pics/bdb/_56/567261/18856498_800.jpg) |
| **IEC C8 mains inlet (figure 8), snap-in**<br>771W-X2/01 (Qualtek), 2570 and 2578 (SCHURTER)<br>`iec_c8_snap_in` | mouth width **16.5**; mouth height **8.2**; mouth depth **10 ³**; pin diameter **2.36**; pin spacing **8.6**; flange width **28.3**; flange height **16**; flange thickness **3**; flange corner radius **2** | overall width: **24.5**; height: **12.5**; centre part width: **19.5**; side lobe height: **7.5**; panel thickness min: **0.6**; panel thickness max: **2 ³**; schurter 2578 width: **24.1 ³**; schurter 2578 height: **11.7 ³** | [drawing](https://qualtekusa.com/wp-content/uploads/specsheets/771wx201.pdf) · [photo](https://www.qualtekusa.com/wp-content/uploads/2019/07/771wx201-front-web.jpg) |
| **IEC C14 mains inlet, snap-in, no screws**<br>701W-X2/04 (Qualtek), 6130-56 (SCHURTER)<br>`iec_c14_snap_in` | flange width **30.7**; flange height **23.7**; flange thickness **3.2**; body width **26.7**; body height **19.8**; body depth **16**; opening width **24**; opening height **16** | width: **27**; height: **20.5**; panel thickness min: **0.8**; panel thickness max: **1.5**; schurter 6130 width: **27.5 ³**; schurter 6130 height: **19.5 ³** | [drawing](https://qualtekusa.com/wp-content/uploads/specsheets/701wx204.pdf) · [photo](https://images.static-thomann.de/pics/bdb/_46/468036/14232353_800.jpg) |
| **IEC C18 mains inlet, two blades, no earth, snap-in**<br>6015<br>`iec_c18_inlet` | flange width **31.2**; flange height **24**; flange thickness **3**; opening width **24**; opening height **16**; line neutral pin spacing **14 ³**; blade width **4 ³**; blade thickness **2 ³** | width: **27.5**; height: **20**; corner radius: **3**; panel thickness types: **0.8 / 1 / 1.2 / 1.5 / 2 / 2.5 / 3 / 4** | [drawing](https://www.schurter.com/pdf/english/typ_6015.pdf) |

## SD card

| Part | Sizes a modeller needs (mm) | Panel hole / travel | Link |
|---|---|---|---|
| **SD card slot (card size and typical sockets behind it)**<br>card per the SD standard; DM1AA, 2041021, 5638 sockets<br>`sd_card_slot` | card width **24**; card length **32**; card thickness **2.1**; card corner cut **4**; card corner radius **1**; socket body width hirose dm1aa **28 ³**; socket body depth hirose dm1aa **30.5 ³** |  | [drawing](https://raw.githubusercontent.com/LaosLaser/Documentation/master/Datasheets/ProdManualSDCardv1.9.pdf#page=23) · [photo](https://images.static-thomann.de/pics/bdb/_55/552768/17668448_800.jpg) |

## DIN (MIDI)

| Part | Sizes a modeller needs (mm) | Panel hole / travel | Link |
|---|---|---|---|
| **5-pin DIN (MIDI) socket, PCB, horizontal**<br>0105 05<br>`din_5_pcb_lumberg_0105_05` | opening diameter **14**; insulator diameter **11.6**; pin circle diameter **7**; contact hole diameter **1.8**; contact slot width **0.7**; contact slot length **3.7**; key slot width **2.9**; front width **19.7**; front height **19.5**; axis above board **9.75** |  | [views](renders/din_5_pcb_lumberg_0105_05.png) · [drawing](https://downloads.lumberg.com/datenblaetter/en/0105.pdf) · [photo](https://images.static-thomann.de/pics/bdb/_12/122123/6821152_800.jpg) |
| **5-pin DIN (MIDI) socket, PCB, horizontal, with screw holes in the front**<br>SDS-50J<br>`din_5_pcb_samesky_sds_50j` | opening diameter **13.95 ³**; front width **20 ³**; front height **21.1 ³**; body depth **15.8 ³**; axis above board **10 ³**; front plate thickness **1.8 ³** |  | [drawing](https://www.sameskydevices.com/product/resource/sds-j.pdf) · [photo](https://images.static-thomann.de/pics/bdb/_44/441863/13896821_800.jpg) |

## Lock slots

| Part | Sizes a modeller needs (mm) | Panel hole / travel | Link |
|---|---|---|---|
| **Security lock slot (Kensington standard, Nano and Noble wedge)**<br>Kensington Security Slot; Nano Security Slot; Noble Wedge<br>`kensington_slot` | standard slot width **7 ³**; standard slot height **3 ³**; nano slot width **6 ³**; nano slot height **2.5 ³**; noble wedge slot width **4.5 ³**; noble wedge slot height **3.2 ³** |  | [drawing](https://www.kensington.com/solutions/product-category/security/kensington-security-slot-specs/) · [photo](https://images.static-thomann.de/pics/bdb/_56/567261/18856498_800.jpg) |

## Slide faders and crossfaders

Cap sizes are not here: caps belong to the DJ maker.

| Part | Sizes a modeller needs (mm) | Panel hole / travel | Link |
|---|---|---|---|
| **Alps motorised fader, 100 mm (N Fader, RSA0N11M9)**<br>RSA0N11M9A0J / RSA0N11M9A0K (100 mm); RS60N11M9A0E / 0F (60 mm)<br>`fader_alps_rsa0n_motor_100` | mounting screw spacing **120**; overall length **146.56**; frame width **15.8**; mounting face to board **26**; lever T-bar width **18.5**; lever T-bar top above mounting face **8.2**; lever blade thickness **1.2**; face plate slot width **2.8** | electrical travel: **100**; short version travel: **60** | [views](renders/fader_alps_rsa0n_motor_100.png) · [drawing](https://tech.alpsalpine.com/cms.media/product_detail_fig_rsn1m_d_31_en_4b21d5e9fe.gif) · [photo](https://tech.alpsalpine.com/cms.media/product_detail_main_rsa0n11m9a0k_fff24bf4b1.jpg) |
| **Alps K Fader (60 and 100 mm)**<br>RS60K11A9010, RSA0K11A901L, RSA0K12A901H<br>`fader_alps_k` | body length 60 **92.6**; body length 100 **132.6**; mounting screw spacing 60 **80**; mounting screw spacing 100 **120**; lever T-bar width **18.5**; lever T-bar height **4**; lever blade thickness **1.2**; lever stem width **8** | travel 60 type: **60**; travel 100 type: **100** | [drawing](https://www.mouser.com/datasheet/2/15/RSK-1370951.pdf#page=1) · [photo](https://tech.alpsalpine.com/cms.media/product_series_rsk_s_b6f6476bb5.jpg) |
| **Alps slide pot, 60 mm, slim metal type (RS60 1 series)**<br>RS6011YA9A07 (60 mm); 45 mm versions RS45111A900F, RS451111B010, dual RS45112A400G<br>`fader_alps_rs6011_60` | body length **75 ³**; body width **8 ³**; lever length catalogue **10**; lever wobble **2** | travel: **60** | [drawing](https://tech.alpsalpine.com/cms.media/product_detail_fig_rs_1_d_261_en_795f9de4cb.gif) · [photo](https://tech.alpsalpine.com/cms.media/product_detail_main_rs6011ya9a07_66e55b351c.jpg) |
| **Bourns slide pot, 45 and 60 mm (PTA)**<br>PTA4543 (45 mm), PTA6043 (60 mm)<br>`fader_bourns_pta` | body length 45 **60**; body length 60 **75**; body width **9 ³**; mounting spacing 45 **56**; mounting spacing 60 **71**; slot width **2 ³**; lever width **5 ³**; lever thickness **1 ³**; lever length metal **15** | travel 45 type: **45 ³**; travel 60 type: **60 ³** | [drawing](https://users.ece.utexas.edu/~valvano/mspm0/BournsPTASlidePotentiometer.pdf) |
| **Penny & Giles crossfader, 45 mm (PGFX3000 family)** (exact part)<br>PGFX3412/-/N/-----/T/X, spec no. D460594 (Allen & Heath spare part)<br>`crossfader_penny_giles_pgfx3000` | mounting thread M **3 ³** | travel: **45 ³** | [drawing](https://brunvoll.web11-prod-sto1.sol.99x.io/produkter/andre-produkter/audio-og-video-kontroller/pgfx3000-professional-crossfaders) · [photo](https://images.static-thomann.de/pics/bdb/_18/188968/11056966_800.jpg) |
| **Penny & Giles linear fader (PGF3000)**<br>PGF3000 series<br>`fader_penny_giles_pgf3000` | mounting thread M **3 ³** | strokes available: **45 / 65 / 70 / 83 / 104 ³** | [drawing](https://pdf.directindustry.com/pdf/curtiss-wright/pgf3000-series/4591-192756.html) |
| **Stereo channel fader, Allen & Heath Xone:92** (exact part)<br>RA60K1 type<br>`fader_alpha_ra60_xone92` | no public size |  | [photo](https://images.static-thomann.de/pics/bdb/_24/243504/11064251_800.jpg) |
| **Crossfader, Behringer CFM-1** (exact part)<br>CFM-1<br>`crossfader_behringer_cfm1` | no public size |  | [photo](https://images.static-thomann.de/pics/bdb/_18/189134/10550428_800.jpg) |
| **Channel fader, Behringer CFM-2** (exact part)<br>CFM-2<br>`fader_behringer_cfm2` | no public size |  | [photo](https://images.static-thomann.de/pics/bdb/_18/189135/11590794_800.jpg) |
| **Crossfader, Ecler Eternal** (exact part)<br>Eternal<br>`crossfader_ecler_eternal` | no public size |  | [photo](https://images.static-thomann.de/pics/bdb/_45/455812/13797221_800.jpg) |
| **Crossfader module, Hercules Inpulse T7 Premium** (exact part)<br>T7 Premium fader module<br>`crossfader_hercules_t7` | no public size |  | [photo](https://images.static-thomann.de/pics/bdb/_58/587337/19067723_800.jpg) |
| **Crossfader, Stokyo Kutter** (exact part)<br>Kutter<br>`crossfader_stokyo_kutter` | no public size |  | [photo](https://images.static-thomann.de/pics/bdb/_40/409933/11958167_800.jpg) |
| **Penny & Giles motorised fader, 100 mm (PGFM3200)**<br>PGFM3200 series<br>`fader_penny_giles_pgfm3200_motor` | overall length **150**; mounting screw spacing **120**; height max **30.5**; width max **17**; mounting thread M **3** | mechanical travel: **100** | [drawing](https://cdn.hackaday.io/files/1622436941404512/PGFM3200_brochure.pdf) |
| **Innofader crossfader (full size)** (exact part)<br>Innofader (original, PNP and Pro types share the frame)<br>`crossfader_innofader` | body length **77.5**; body thickness **13**; body depth **45**; mounting screw spacing **65**; stem width **8** | travel: **41** | [drawing](http://www.innofader.com/fitting.php) · [photo](https://www.innofader.com/images/manual/inno_man_kitcontents.jpg) |
| **Mini Innofader crossfader (short body)** (exact part)<br>Mini Innofader Pro SC, SP, PT, STX, Spin, Plus<br>`crossfader_mini_innofader` | stem height standard **15 ³** |  | [drawing](https://www.innofader.com/products.php?id=33) · [photo](https://www.innofader.com/images/products/mini_inno_Pro-SC1000.jpg) |
| **Pro X Fade crossfader** (exact part)<br>Pro X Fade<br>`crossfader_pro_x_fade` | stem width **8 ³** | travel: **45 ³** | [photo](https://cdn.korn.eu/pictures/product/250/166047.jpg) |

## Rotary encoders

| Part | Sizes a modeller needs (mm) | Panel hole / travel | Link |
|---|---|---|---|
| **Rotary encoder 11 mm, metal shaft, vertical, with or without push (EC11E)**<br>EC11E series (e.g. EC11E15244)<br>`encoder_alps_ec11_vertical` | body width **11.7**; body depth **12**; bushing diameter **7**; bushing length **7**; shaft diameter **6**; D cut height **4.5**; shaft tip above body **20**; threaded copy nut across flats **9.8 ³** | push travel: **0.5 / 1.5** | [drawing](https://raw.githubusercontent.com/luni64/EncoderTool/master/Resources/Datasheet/ALPS-EC11.pdf#page=3) · [photo](https://raw.githubusercontent.com/nophead/NopSCADlib/master/tests/png/potentiometers.png) |
| **Rotary encoder 11 mm, horizontal (EC11B)**<br>EC11B series<br>`encoder_alps_ec11_horizontal` | body width **11.7**; bushing thread diameter **7**; bushing length **7**; shaft diameter **6**; D cut height **4.5**; shaft tip from mounting face **20**; nut across flats **11**; nut thickness **2**; washer diameter **12**; axis above board **6.5** | push travel: **0.5 / 1.5** | [drawing](https://raw.githubusercontent.com/luni64/EncoderTool/master/Resources/Datasheet/ALPS-EC11.pdf#page=3) · [photo](https://tech.alpsalpine.com/cms.media/product_series_EC_11_B_s_38b1bd5d40.jpg) |
| **Rotary encoder 11 mm with serrated 9 mm shaft (EC11G)**<br>EC11G series<br>`encoder_alps_ec11g_serrated` | serration outer diameter **9**; serration root diameter **8**; serration length **8**; bushing diameter **7**; bushing length **7**; total height **25** |  | [drawing](https://raw.githubusercontent.com/luni64/EncoderTool/master/Resources/Datasheet/ALPS-EC11.pdf#page=4) · [photo](https://tech.alpsalpine.com/cms.media/product_series_EC_11_G_s_10a0f1f8bd.jpg) |
| **Rotary encoder 11 mm with 9 mm bushing, long life (EC11K)**<br>EC11K series (EC11K0924401, EC11K1525401 and others)<br>`encoder_alps_ec11k_9mm_bushing` | body width **11.7**; body depth **12**; bushing diameter **8.975**; bushing length **10**; shaft diameter **5.975**; D cut height **4.45**; flat length **7**; shaft tip above body **20** | push travel: **0.5 / 1.5** | [drawing](https://raw.githubusercontent.com/luni64/EncoderTool/master/Resources/Datasheet/ALPS-EC11.pdf#page=4) · [photo](https://tech.alpsalpine.com/cms.media/product_series_EC_11_K_s_6af05f7a40.jpg) |
| **Rotary encoder 12 mm (EC12E, PEC12R)**<br>EC12E series, PEC12R series<br>`encoder_ec12` | body width bourns **12.4**; body depth bourns **13.4**; shaft diameter **6**; D cut height **4.5**; bushing diameter bourns **9**; bushing length short shafts **5**; shaft lengths offered **17.5 / 20 / 22.5 / 25 / 30** | push travel: **0.5** | [drawing](https://www.bourns.com/docs/product-datasheets/pec12r.pdf) · [photo](https://tech.alpsalpine.com/cms.media/product_series_ec12e_s_0e9932fec6.jpg) |
| **Rotary encoder 16 mm, metal shaft, M9 bushing (PEC16; same class as Alps EC16)**<br>PEC16-2xxxF, PEC16-4xxxF; EC16B24 (Alps, discontinued)<br>`encoder_16mm_m9` | body size class **16**; bushing thread diameter **9**; shaft diameter **6**; D cut height **4.5**; shaft lengths offered **15 / 20 / 25 / 30**; push travel **0.5** | push travel: **0.5** | [drawing](https://www.komponenten.es.aau.dk/fileadmin/komponenten/Data_Sheet/Sensorer/pec16.pdf) |

## Rotary potentiometers

| Part | Sizes a modeller needs (mm) | Panel hole / travel | Link |
|---|---|---|---|
| **Rotary pot 9 mm, plastic shaft, no thread (RK09K)**<br>RK09K (e.g. RK09K1130AP5)<br>`pot_alps_rk09k` | body width **9.8**; body depth **12 ³**; shaft diameter **6 ³**; shaft lengths offered **15 / 20**; boss diameter **6.9 ³**; body top above board **6.8 ³** |  | [views](renders/pot_alps_rk09k.png) · [drawing](https://gitlab.com/kicad/libraries/kicad-footprints/-/raw/master/Potentiometer_THT.pretty/Potentiometer_Alps_RK09K_Single_Vertical.kicad_mod) · [photo](https://tech.alpsalpine.com/cms.media/product_detail_thumb_rk09k1130ap5_s_64a3166011.jpg) |
| **Rotary pot 9 mm with M7 bushing (RK097, RD901F)**<br>RK097 series, RK09Y11, RD901F-40<br>`pot_9mm_m7` | body width **9.5 ³**; bushing diameter **7 ³**; bushing length RK097 **7 ³**; shaft diameter **6 ³**; shaft tip from mounting face RK097 **20 ³** |  | [views](renders/pot_9mm_m7.png) [views 2](renders/pot_9mm_m7__rd901f_d_shaft.png) [views 3](renders/pot_9mm_m7__rd901f_40.png) · [drawing](https://gitlab.com/kicad/libraries/kicad-footprints/-/raw/master/Potentiometer_THT.pretty/Potentiometer_Alps_RK097_Single_Horizontal.kicad_mod) · [photo](https://tech.alpsalpine.com/cms.media/product_series_rk097_s_5d85ff1191.gif) |
| **Rotary pot 16 mm with bushing (RK16)**<br>RK163 series<br>`pot_16mm_m7` | body width **17.9 ³**; body depth single **10.5 ³**; bushing diameter **7 ³**; bushing length **5 ³**; shaft diameter **6 ³**; shaft tip from mounting face **15 ³** |  | [drawing](https://gitlab.com/kicad/libraries/kicad-footprints/-/raw/master/Potentiometer_THT.pretty/Potentiometer_Alps_RK163_Single_Horizontal.kicad_mod) · [photo](https://tech.alpsalpine.com/cms.media/product_series_rk16_s_54b30f5863.gif) |
| **Rotary pot 11, 12 and 14 mm, metal shaft (RK11K, RK12L, RK14K)**<br>RK11K, RK12L, RK14K series<br>`pot_alps_rk11k_rk14k` | RK11K size class **11**; RK11K flat shaft length **22.5**; RK12L shaft length short **25**; RK12L shaft length long **30**; RK14K size class **14**; RK14K flat shaft length **22.5** | rotation degrees: **300** | [drawing](https://tech.alpsalpine.com/assets/catalog/product-catalog-rv-02.en.pdf) · [photo](https://tech.alpsalpine.com/cms.media/product_series_rk11k11_s_24e746722f.gif) |
| **Rotary pot 27 mm, metal shaft (RK271, "Blue Velvet")**<br>RK27112, RK27111 series<br>`pot_alps_rk27` | body width **27**; shaft diameter **6**; bushing thread diameter **8**; shaft lengths offered **15 / 20 / 25 / 30**; D cut height **4.5**; washer outer diameter **14**; washer thickness **0.5** |  | [drawing](https://dtsheet.com/doc/1389015/27mm-size-metal-shaft-type-rk271-series810kb) · [photo](https://tech.alpsalpine.com/cms.media/product_series_rk271_s_71f32c7966.gif) |

## Tact switches (under pads and buttons)

| Part | Sizes a modeller needs (mm) | Panel hole / travel | Link |
|---|---|---|---|
| **Tact switch 6 x 6 mm**<br>B3F-1000, -1020, -1050, -1060, -1070<br>`tact_omron_b3f_6mm` | body width **6**; height to plunger top B3F 1000 **4.3**; height to plunger top B3F 1020 **5**; height to plunger top B3F 1060 **7**; height to plunger top B3F 1070 **9.5**; plunger diameter **3.5** | pretravel: **0.25** | [views](renders/tact_omron_b3f_6mm.png) [views 2](renders/tact_omron_b3f_6mm__b3f_1060.png) · [drawing](https://omronfs.omron.com/en_US/ecb/products/pdf/en-b3f.pdf) |
| **Tact switch 12 x 12 mm**<br>B3F-4000, -4050, -5000, -5050<br>`tact_omron_b3f_12mm` | body width **12**; height to plunger top flat **4.3**; height to plunger top projected **7.3**; plunger diameter flat **7.1** | pretravel: **0.3** | [views](renders/tact_omron_b3f_12mm.png) · [drawing](https://omronfs.omron.com/en_US/ecb/products/pdf/en-b3f.pdf) |
| **Tact switch 6 x 6 mm, through-hole**<br>SKHH series (SKHHAJA010 4.3 high, SKHHAKA010 5.0, SKHHBVA010 7.0, SKHHANA010 9.5, SKHHDTA010 13.0, SKHHDHA010 17.0)<br>`tact_alps_skhh_6mm` | body width **6**; height low **4.3**; height standard **5**; height 7.0 **7**; height joint stem **7.3**; height 9.5 **9.5**; push travel **0.25** | push travel: **0.25** | [drawing](https://tech.alpsalpine.com/cms.media/product_series_skhh_l_7e45d74ac0.gif) · [photo](https://tech.alpsalpine.com/cms.media/product_detail_thumb_skhhaja010_s_a11add68e0.jpg) |
| **Tact switch, round 6.2 mm, through-hole**<br>SKRG series (SKRGAAD010 4.3 high, SKRGADD010 5.0, SKRGALD010 7.0, SKRGAQD010 9.5)<br>`tact_alps_skrg_round` | body diameter **6.2**; height low **4.3**; height standard **5**; height 7.0 **7**; height 9.5 **9.5**; push travel **0.25** | push travel: **0.25** | [drawing](https://tech.alpsalpine.com/e/products/category/tact-switch/sub/03/series/skrg/) · [photo](https://tech.alpsalpine.com/cms.media/product_detail_thumb_skrgaad010_s_445e6faf30.jpg) |
| **Tact switch 5.2 x 5.2 mm, low, surface mount**<br>SKQGAFE010, SKQGABE010 (with stem)<br>`tact_alps_skqg_5_2mm` | body width **5.2**; body length **5.2**; height with stem **1.5**; stem diameter **2 ³**; width over terminals **6.4 ³**; push travel **0.25** | push travel: **0.25** | [views](renders/tact_alps_skqg_5_2mm.png) · [drawing](https://tech.alpsalpine.com/cms.media/product_detail_fig_skqg_d_21_en_7d33c848ae.gif) · [photo](https://tech.alpsalpine.com/cms.media/product_detail_main_skqgafe010_44555b07c0.jpg) |
| **Tact switch 6 mm, round type (EVQ11)** (exact part)<br>EVQ11L05R<br>`tact_panasonic_evq11_6mm` | body width **6**; height to push plate top **5**; body height without push plate **3.9**; push travel **0.25** | push travel: **0.25** | [drawing](https://industry.panasonic.com/ap/en/products/control/switch/light-touch/number/evq11l05r) |

## Rocker and push power switches

| Part | Sizes a modeller needs (mm) | Panel hole / travel | Link |
|---|---|---|---|
| **Rocker power switch, 13 x 19 mm cutout, 15 x 21 mm outside**<br>PRASA1-16F-BB0BW; 471016264142<br>`rocker_13x19` | flange width **15**; flange height **21**; flange thickness **2 ³**; body depth **11.8 ³**; rocker projection **3.8 ³**; bezel width **2.5 ³** | width: **12.9**; height for panel 0.75 to 1.25 thick: **19.2**; height for panel 1.25 to 2.0 thick: **19.4**; height for panel 2.0 to 3.0 thick: **19.8** | [drawing](https://www.we-online.com/catalog/datasheet/471016264142.pdf) · [photo](https://raw.githubusercontent.com/nophead/NopSCADlib/master/tests/png/rockers.png) |
| **Rocker power switch, micro**<br>10 x 15 rocker<br>`rocker_micro_9x14` | flange width **10.5 ³**; flange height **15 ³**; flange thickness **1.5 ³**; body depth **9.3 ³**; rocker projection **3 ³** | width: **8.8 ³**; height: **13.9 ³** | [drawing](https://raw.githubusercontent.com/nophead/NopSCADlib/master/vitamins/rockers.scad) · [photo](https://raw.githubusercontent.com/nophead/NopSCADlib/master/tests/png/rockers.png) |
| **Rocker power switch, 27 x 22 mm cutout (2-pole mains type)**<br>C1350, C1550, C1553 series, style A bezel<br>`rocker_22x27` | guarded bezel long side **32**; guarded bezel short side **25** | long side: **27.2**; short side: **22.3**; panel thickness min: **0.75**; panel thickness max: **3.3** | [drawing](https://asset.conrad.com/media10/add/160267/c1/-/en/003455997DS00/tehnicni-podatki-3455997-bulgin-c1553atnae-1-kos-bulk.pdf) |

## Toggle switches

| Part | Sizes a modeller needs (mm) | Panel hole / travel | Link |
|---|---|---|---|
| **Miniature toggle switch, 6 mm bushing**<br>CK7101, CK7105, MS332F<br>`toggle_mini_6mm` | bushing diameter **6.1 ³**; bushing length **8.89 ³**; paddle length **10.67 ³**; paddle tip diameter **2.92 ³**; nut across corners **9.2 ³**; nut thickness **1.5 ³**; body length **12.7 ³**; body width SPDT **6.86 ³** | round hole diameter: **6.3 ³** | [drawing](https://raw.githubusercontent.com/nophead/NopSCADlib/master/vitamins/toggles.scad) · [photo](https://raw.githubusercontent.com/nophead/NopSCADlib/master/tests/png/toggles.png) |

## Slide switches

| Part | Sizes a modeller needs (mm) | Panel hole / travel | Link |
|---|---|---|---|
| **Small slide switch, right angle**<br>OS102011MA1Q, JS202011AQN, EG1224<br>`slide_switch_small` | OS102: body width **8.6 ³**; OS102: body height **4.7 ³**; OS102: knob projection **4 ³**; JS202: body width **9 ³**; EG1224: body width **13.8 ³**; EG1224: body height **8.5 ³** |  | [views](renders/slide_switch_small.png) [views 2](renders/slide_switch_small__js202.png) [views 3](renders/slide_switch_small__eg1224.png) · [drawing](https://gitlab.com/kicad/libraries/kicad-packages3D/-/raw/master/Button_Switch_THT.3dshapes/SW_Slide_SPDT_Angled_CK_OS102011MA1Q.step) · [photo](https://images.static-thomann.de/pics/bdb/_62/622635/20430971_800.jpg) |

## Arcade buttons

| Part | Sizes a modeller needs (mm) | Panel hole / travel | Link |
|---|---|---|---|
| **Arcade button, 30 mm snap-in**<br>OBSF-30<br>`arcade_button_sanwa_obsf30` | flange diameter **33.2 ³**; plunger diameter **25 ³**; height above panel **6.5 ³**; flange height **3 ³**; plunger height above flange **3.5 ³**; body depth below flange **19.2 ³** | round hole diameter: **30**; panel thickness max: **3.9**; printed panel hole diameter: **30.5 ³** | [views](renders/arcade_button_sanwa_obsf30.png) · [drawing](https://raw.githubusercontent.com/gokeeper/arcade-buttons-gridfinity/HEAD/docs/obsf30-dimensions.jpg) · [photo](https://makeshop-multi-images.akamaized.net/3wadenshi/shopimages/09/01/6_000000000109.jpg) |
| **Arcade button, 24 mm snap-in**<br>OBSF-24<br>`arcade_button_sanwa_obsf24` | flange diameter **27.2**; plunger diameter **19.5**; height above panel **5.8**; flange height **2.8**; plunger height above flange **3**; body depth below flange **18.2** | round hole diameter: **24**; panel thickness max: **3.9**; printed panel hole diameter: **24.3 ³** | [drawing](https://cdn.shopify.com/s/files/1/0399/1689/6418/products/OBSF-24_54f4b26d-fdb2-48d4-839c-6c7cfeba24bf.png?v=1774754108) · [photo](https://makeshop-multi-images.akamaized.net/3wadenshi/shopimages/10/01/6_000000000110.jpg) |

## Key switches

| Part | Sizes a modeller needs (mm) | Panel hole / travel | Link |
|---|---|---|---|
| **Key switch, Cherry MX style**<br>MX1A series<br>`keyswitch_cherry_mx` | top housing width **15.6**; plate thickness **1.5**; housing top above board **11**; stem height above collar **3.6**; flange underside above board **5**; cross arm length **4 ³**; cross arm width **1.3 ³** | square width: **14**; corner radius max: **0.3**; total travel: **4** | [drawing](https://raw.githubusercontent.com/keyboardio/keyswitch_documentation/master/datasheets/Cherry/mx_cat.pdf#page=1) |
| **Low-profile key switch (Choc V1)**<br>CPG135001D01 (PG1350)<br>`keyswitch_kailh_choc_v1` | flange width **15**; lower body width **13.8**; flange thickness **0.8**; housing height above board **5**; stem height above housing **3**; stem slot length **3**; stem slot width **1.2**; stem slot spacing **5.7** | total travel: **3**; actuation: **1.5** | [drawing](https://raw.githubusercontent.com/keyboardio/keyswitch_documentation/master/datasheets/Kailh/CPG135001D01-1ChocDarkyellow.pdf#page=1) |
| **Low-profile key switch with a cross stem (Choc V2)**<br>CPG135301D01 (PG1353)<br>`keyswitch_kailh_choc_v2` | flange width **15**; lower body width **13.95**; housing top above flange underside **3.1**; stem top above flange underside **6.4**; stem outer diameter **6.5**; cross arm length **4**; cross arm width **1.3** | total travel: **3.2**; actuation: **1.3** | [drawing](https://raw.githubusercontent.com/keyboardio/keyswitch_documentation/master/datasheets/Kailh/CPG135301D01.pdf#page=1) |

## Displays

All sizes are for the bare panel. The window in the device face is usually 1 to 2 mm larger or smaller than the lit area; measure it on the device.

| Part | Sizes a modeller needs (mm) | Panel hole / travel | Link |
|---|---|---|---|
| **0.91 inch OLED, 128 x 32**<br>ODM091-12832B102-P4<br>`oled_0_91_128x32` | module width **30**; module height **11.5**; active width **22.384**; active height **5.584**; pixel pitch **0.175**; total thickness with PCB **2.53** |  | [drawing](https://raw.githubusercontent.com/osptek/display-oled-0.91inch-128x32/main/versions/ODM091-12832B102-P4/datasheets/ODM091-12832B102-P4.pdf#page=3) · [photo](https://raw.githubusercontent.com/osptek/display-oled-0.91inch-128x32/main/versions/ODM091-12832B102-P4/images/product.png) |
| **0.96 inch OLED, 128 x 64 (bare glass)**<br>OED096-12864W009-C30<br>`oled_0_96_128x64` | module width **24.7**; module height **16.6**; module thickness **1.3**; active width **21.74**; active height **11.175** |  | [drawing](https://raw.githubusercontent.com/osptek/display-oled-0.96inch-128x64/main/versions/OED096-12864W009-C30/datasheets/OED096-12864W009-C30.pdf#page=5) · [photo](https://raw.githubusercontent.com/osptek/display-oled-0.96inch-128x64/main/versions/OED096-12864W009-C30/images/product.png) |
| **0.96 inch OLED on 4-pin board**<br>ODM096-12864W013-P4<br>`oled_0_96_module` | module width **26**; module height **27**; module thickness **3**; active width **21.74**; active height **11.18** |  | [drawing](https://raw.githubusercontent.com/osptek/display-oled-0.96inch-128x64/main/versions/ODM096-12864W013-P4/datasheets/ODM096-12864W013-P4.pdf#page=2) · [photo](https://raw.githubusercontent.com/osptek/display-oled-0.96inch-128x64/main/versions/ODM096-12864W013-P4/images/PNG-1.png) |
| **1.3 inch OLED, 128 x 64, on board**<br>AZ 1.3 inch I2C OLED<br>`oled_1_3_128x64` | active width **29.42 ³**; active height **14.7 ³**; board width **36 ³**; board height **34 ³**; pixel pitch **0.23 ³** |  | [drawing](https://cdn.shopify.com/s/files/1/1509/1638/files/1_3_Zoll_Display_Datenblatt_AZ-Delivery_Vertriebs_GmbH.pdf#page=3) |
| **2.42 inch OLED, 128 x 64, on board**<br>2.42inch OLED Display (style A)<br>`oled_2_42_128x64` | active width **55.01**; active height **27.49**; board width **63**; board height **42.4**; board hole spacing x **53**; board hole spacing y **29.5** |  | [drawing](https://raw.githubusercontent.com/seengreat/2.42-inch-OLED-Display/main/03.png) · [photo](https://raw.githubusercontent.com/seengreat/2.42-inch-OLED-Display/main/01.png) |
| **1.28 inch round LCD, 240 x 240**<br>YDP128H010-V2<br>`lcd_round_1_28` | module width **35.6**; module height **38.1**; module thickness **1.6**; active width **32.4**; active height **32.4** |  | [drawing](https://raw.githubusercontent.com/osptek/display-tft-1.28inch-240x240/main/versions/YDP128H010-V2/datasheets/YDP128H010-V2.pdf#page=5) · [photo](https://raw.githubusercontent.com/osptek/display-tft-1.28inch-240x240/main/versions/YDP128H010-V2/images/product.png) |
| **2.1 inch round LCD, 480 x 480**<br>YDP210B002-V6<br>`lcd_round_2_1` | module width **56.18**; module height **59.71**; module thickness **2.3**; active width **53.28**; active height **53.28** |  | [drawing](https://raw.githubusercontent.com/osptek/display-tft-2.1inch-480x480/main/versions/YDP210B002-V6/datasheets/YDP210B002-V6.pdf#page=15) · [photo](https://raw.githubusercontent.com/osptek/display-tft-2.1inch-480x480/main/versions/YDP210B002-V6/images/recommend-optimized%20%281%29.png) |
| **2.0 inch LCD, 240 x 320**<br>YDP200B006-V1<br>`lcd_2_0_240x320` | module width **34.6**; module height **47.8**; module thickness **1.97**; active width **30.6**; active height **40.8** |  | [drawing](https://raw.githubusercontent.com/osptek/display-tft-2inch-240x320/main/versions/YDP200B006-V1/datasheets/YDP200B006-V1.pdf#page=10) · [photo](https://raw.githubusercontent.com/osptek/display-tft-2inch-240x320/main/versions/YDP200B006-V1/images/recommend-optimized.png) |
| **2.4 inch LCD, 240 x 320**<br>YDP240F002-V1<br>`lcd_2_4_240x320` | module width **42.72**; module height **60.26**; module thickness **2.2**; active width **36.72**; active height **48.96** |  | [drawing](https://raw.githubusercontent.com/osptek/display-tft-2.4inch-240x320/main/versions/YDP240F002-V1/datasheets/YDP240F002-V1.pdf#page=10) · [photo](https://raw.githubusercontent.com/osptek/display-tft-2.4inch-240x320/main/versions/YDP240F002-V1/images/recommend-optimized.png) |
| **3.5 inch LCD, 320 x 480**<br>YDP350B009-V1<br>`lcd_3_5_320x480` | module width **54.5**; module height **83.05**; module thickness **2.15**; active width **48.96**; active height **73.44** |  | [drawing](https://raw.githubusercontent.com/osptek/display-tft-3.5inch-320x480/main/versions/YDP350B009-V1/datasheets/YDP350B009-V1.pdf#page=10) · [photo](https://raw.githubusercontent.com/osptek/display-tft-3.5inch-320x480/main/versions/YDP350B009-V1/images/product.png) |
| **4.3 inch wide LCD, 480 x 272**<br>YDP430B001-V1<br>`lcd_4_3_480x272` | module width **105.4**; module height **67.1**; module thickness **2.97**; active width **95.04**; active height **53.86** |  | [drawing](https://raw.githubusercontent.com/osptek/display-tft-4.3inch-480x272/main/versions/YDP430B001-V1/datasheets/YDP430B001-V1.pdf#page=10) · [photo](https://raw.githubusercontent.com/osptek/display-tft-4.3inch-480x272/main/versions/YDP430B001-V1/images/recommend-optimized%20%282%29.png) |
| **5 inch LCD, 720 x 1280, with touch glass**<br>YDP500BT004-V1<br>`lcd_5_0_720x1280_touch` | module width **66.4**; module height **120.05**; module thickness **1.67**; active width **61.78**; active height **109.82** |  | [drawing](https://raw.githubusercontent.com/osptek/display-tft-5inch-720x1280/main/versions/YDP500BT004-V1/datasheets/YDP500BT004-V1.pdf#page=10) · [photo](https://raw.githubusercontent.com/osptek/display-tft-5inch-720x1280/main/versions/YDP500BT004-V1/images/product.png) |
| **7 inch LCD, 800 x 480, resistive touch**<br>YDP700B001-V1<br>`lcd_7_0_800x480` | module width **164.9**; module height **100**; module thickness **3.5**; active width **153.84**; active height **85.63** |  | [drawing](https://raw.githubusercontent.com/osptek/display-tft-7inch-800x480/main/versions/YDP700B001-V1/datasheets/YDP700B001-V1.pdf#page=11) |
| **7 inch LCD, 1024 x 600, capacitive touch**<br>YDP700BT007-V1<br>`lcd_7_0_1024x600_touch` | module width **164.2**; module height **99.3**; module thickness **3.55**; active width **154.21**; active height **85.92** |  | [drawing](https://raw.githubusercontent.com/osptek/display-tft-7inch-1024x600/main/versions/YDP700BT007-V1/datasheets/YDP700BT007-V1.pdf#page=11) · [photo](https://raw.githubusercontent.com/osptek/display-tft-7inch-1024x600/main/versions/YDP700BT007-V1/images/%E6%9C%AA%E6%A0%87%E9%A2%98-1.png) |
| **10.1 inch LCD, 1280 x 800 (bare)**<br>YDP1010B005-V1<br>`lcd_10_1_1280x800` | module width **226.96**; module height **140.36**; module thickness **2.37**; active width **216.58**; active height **135.36** |  | [drawing](https://raw.githubusercontent.com/osptek/display-tft-10.1inch-800x1280/main/versions/YDP1010B005-V1/datasheets/YDP1010B005-V1.pdf#page=12) |
| **5 inch LCD, 800 x 480, with touch glass**<br>DM-TFT50-404<br>`lcd_5_0_800x480_touch` | module width **120.7**; module height **75.9**; module thickness **2.95**; active width **108**; active height **64.8** |  | [drawing](https://cdn.shopify.com/s/files/1/0264/7629/files/DM-TFT50-404_Datasheet.pdf#page=5) |
| **8 inch LCD, 1024 x 768 (4:3)**<br>BOE GT080X0M-N12-1QP0 (DisplayModule DM-TFT800-509)<br>`lcd_8_0_1024x768` | module width **183**; module height **141**; module thickness **3.4**; active width **162.05**; active height **121.54** |  | [drawing](https://cdn.shopify.com/s/files/1/0264/7629/files/DM-TFT800-509_Datasheet.pdf#page=22) |
| **7 inch LCD, 800 x 480, tall 15:9 type**<br>Innolux G070Y2-L01<br>`lcd_7_0_800x480_15_9` | active width **152 ³**; active height **91 ³** |  | [source](https://raw.githubusercontent.com/torvalds/linux/master/drivers/gpu/drm/panel/panel-simple.c) |
| **7 inch LCD, 1280 x 800**<br>Tianma TM070JDHG30<br>`lcd_7_0_1280x800` | active width **151 ³**; active height **95 ³** |  | [source](https://raw.githubusercontent.com/torvalds/linux/master/drivers/gpu/drm/panel/panel-simple.c) |
| **8 inch LCD, 1280 x 800**<br>Waveshare 8.0inch LCD C<br>`lcd_8_0_1280x800` | active width **173 ³**; active height **108 ³** |  | [source](https://raw.githubusercontent.com/torvalds/linux/master/drivers/gpu/drm/panel/panel-simple.c) |
| **9 inch LCD, 1280 x 720**<br>T090128720-A0WMN-001<br>`lcd_9_0_1280x720` | module width **214.7**; module height **122.8**; module thickness **6.4**; active width **201.6**; active height **108** |  | [drawing](https://cdn.shopify.com/s/files/1/0246/6129/5209/files/T090128720-A0WMN-001.pdf#page=24) |
| **10.1 inch LCD, 1280 x 800, with cover glass**<br>YDP1010BT003-V1<br>`lcd_10_1_1280x800_touch` | cover glass width **250**; cover glass height **160**; total thickness with touch **3.64**; active width **216.58**; active height **135.36** |  | [drawing](https://raw.githubusercontent.com/osptek/display-tft-10.1inch-800x1280/main/versions/YDP1010BT003-V1/datasheets/YDP1010BT003-V1.pdf#page=11) · [photo](https://raw.githubusercontent.com/osptek/display-tft-10.1inch-800x1280/main/versions/YDP1010BT006-V1/images/product.png) |
| **7-segment, 0.39 inch, 1 digit**<br>SA39-11 / SC39-11<br>`seg7_0_39_single` | digit height **9.9**; body width **10 ³**; body height **13 ³** |  | [drawing](https://gitlab.com/kicad/libraries/kicad-footprints/-/raw/master/Display_7Segment.pretty/Sx39-1xxxxx.kicad_mod) |
| **7-segment, 0.3 inch, 1 digit**<br>HDSP-7801 / HDSP-A151 class<br>`seg7_0_30_single` | digit height **7.6**; body width **7.62 ³**; body height **12.7 ³**; body thickness without pins **6.2 ³**; segment width horizontal **1 ³**; segment slant (degrees) **8 ³** |  | [views](renders/seg7_0_30_single.png) · [drawing](https://gitlab.com/kicad/libraries/kicad-packages3D/-/raw/master/Display_7Segment.3dshapes/HDSP-7801.step) |
| **7-segment, 0.56 inch, 2 digits**<br>DA56-11SURKWA<br>`seg7_0_56_dual` | digit height **14.22**; body width **25 ³**; body height **19.05 ³**; body thickness without pins **8.2 ³**; segment width horizontal **1.4 ³**; segment slant (degrees) **8 ³** |  | [views](renders/seg7_0_56_dual.png) · [drawing](https://gitlab.com/kicad/libraries/kicad-footprints/-/raw/master/Display_7Segment.pretty/DA56-11SURKWA.kicad_mod) |
| **7-segment, 0.56 inch, 4 digits**<br>CA56-12EWA<br>`seg7_0_56_quad` | digit height **14.22**; body width **50.3 ³**; body height **19 ³**; body thickness without pins **8.2 ³**; segment width horizontal **1.4 ³**; segment slant (degrees) **8 ³** |  | [views](renders/seg7_0_56_quad.png) · [drawing](https://gitlab.com/kicad/libraries/kicad-footprints/-/raw/master/Display_7Segment.pretty/CA56-12EWA.kicad_mod) |
| **7-segment, 0.4 inch, 2 digits**<br>DA04-11SURKWA<br>`seg7_0_40_dual` | digit height **10**; body width **20.2 ³**; body height **16 ³**; body thickness without pins **7.1 ³**; segment width horizontal **1 ³**; segment slant (degrees) **8 ³** |  | [views](renders/seg7_0_40_dual.png) · [drawing](https://gitlab.com/kicad/libraries/kicad-footprints/-/raw/master/Display_7Segment.pretty/DA04-11SURKWA.kicad_mod) |

## Screws

Head sizes are the largest the standard allows; the minimum is in the JSON note. Real screws sit 0.1 to 0.3 under the maximum.

| Part | Sizes a modeller needs (mm) | Panel hole / travel | Link |
|---|---|---|---|
| **Pan head, cross recess (Phillips)**<br>ISO 7045:2011 (M2.5, M3, M4, M5)<br>`screw_pan_phillips_iso7045` | M3 head diameter **5.6**; M3 head height **2.4**; M3 recess width **3 ³**; M4 head diameter **8**; M4 head height **3.1**; M4 recess width **4.4 ³** |  | [photo](https://images.static-thomann.de/pics/bdb/_26/263166/7279567_800.jpg) |
| **Button head, hexagon socket**<br>ISO 7380-1:2011 (M3, M4, M5, M6)<br>`screw_button_hex_iso7380` | M3 head diameter **5.7**; M3 head height **1.65**; M3 hex across flats **2**; M4 head diameter **7.6**; M4 head height **2.2**; M4 hex across flats **2.5** |  | [photo](https://raw.githubusercontent.com/shaise/FreeCAD_FastenersWB/master/Icons/ISO7380.svg) |
| **Countersunk flat head, cross recess (Phillips)**<br>ISO 7046-1:2011 (M2.5, M3, M4, M5)<br>`screw_countersunk_phillips_iso7046` | M3 head diameter **5.5**; M3 theoretical diameter **6.3**; M3 head height **1.65**; M3 recess width **3.2 ³**; M4 head diameter **8.4**; M4 head height **2.7** |  | [photo](https://raw.githubusercontent.com/shaise/FreeCAD_FastenersWB/master/Icons/ISO7046.svg) |
| **Pan head, hexalobular socket (Torx)**<br>ISO 14583:2011 (M2.5, M3, M4, M5, M6)<br>`screw_pan_torx_iso14583` | M3 head diameter **5.6**; M3 head height **2.4**; M3 torx point to point **2.8**; M3 torx depth max **1.27**; M4 head diameter **8**; M4 head height **3.1**; M4 torx point to point **3.95** |  | [photo](https://raw.githubusercontent.com/shaise/FreeCAD_FastenersWB/master/Icons/ISO14583.svg) |
| **Countersunk flat head, hexalobular socket (Torx)**<br>ISO 14581:2013 (M2.5, M3, M4, M5, M6)<br>`screw_countersunk_torx_iso14581` | M3 head diameter **5.5**; M3 theoretical diameter **6.3**; M3 head height **1.65**; M3 torx point to point **2.8**; M4 head diameter **8.4**; M4 torx point to point **3.95** |  | [photo](https://raw.githubusercontent.com/shaise/FreeCAD_FastenersWB/master/Icons/ISO14581.svg) |
| **Cap head and countersunk, hexagon socket**<br>ISO 4762 (cap), ISO 10642 (countersunk)<br>`screw_socket_cap_iso4762` | M3 cap head diameter **5.5 ³**; M3 cap head height **3 ³**; M3 cap hex across flats **2.5 ³**; M3 csk head diameter **6 ³**; M3 csk head height **1.86 ³**; M3 csk hex across flats **2 ³** |  | [photo](https://raw.githubusercontent.com/shaise/FreeCAD_FastenersWB/master/Icons/ISO4762.svg) |

## 19-inch rack

| Part | Sizes a modeller needs (mm) | Panel hole / travel | Link |
|---|---|---|---|
| **19-inch rack ear and panel**<br>IEC 60297-3-100<br>`rack_ear_19_inch` | panel width **482.6**; height unit u **44.45**; panel height 1u **43.65**; panel height 2u **88.1**; panel height 3u **132.55**; panel height 4u **177**; slot centres across **465.1 ³**; slot length **10.3**; slot height **6.8** |  | [drawing](https://cdn.standards.iteh.ai/samples/15882/dee9b74d54a1458dbd4896136e80d81f/IEC-60297-3-100-2008.pdf) · [photo](https://images.static-thomann.de/pics/bdb/_38/384111/10999561_800.jpg) |

## Records

| Part | Sizes a modeller needs (mm) | Panel hole / travel | Link |
|---|---|---|---|
| **12-inch record**<br>RIAA Bulletin E1; IEC 60098 type 30 cm<br>`record_12_inch` | outside diameter **301.6**; centre hole diameter **7.26**; thickness at label **1.9**; label diameter max **102 ³**; outermost groove diameter max **292.1**; inner stop groove diameter **106.4**; thickness at rim min **1.5 ³**; thickness at rim max **2.3 ³** |  | [drawing](https://www.bostonaudiosociety.org/pdf/RIAA%20Bulletins%20E1%20&%20E4_1978%20LP%20dimensional%20standards.pdf) · [photo](https://images.static-thomann.de/pics/bdb/_28/287558/17759743_800.jpg) |
| **7-inch record**<br>RIAA Bulletins E1 / E4; IEC 60098 type 17 cm<br>`record_7_inch` | outside diameter **174.6**; centre hole diameter **7.26**; large centre hole diameter **38.2**; thickness **1.5**; label diameter max **93 ³**; outermost groove diameter max **168.3** |  | [drawing](https://www.bostonaudiosociety.org/pdf/RIAA%20Bulletins%20E1%20&%20E4_1978%20LP%20dimensional%20standards.pdf) |
| **Turntable centre spindle**<br>spindle for 7.24 to 7.26 mm record holes<br>`turntable_spindle` | spindle diameter technics measured sheet **7.126 ³**; spindle diameter nab min **7.176 ³**; spindle diameter nab max **7.188 ³**; spindle diameter seen min **7.13 ³**; spindle diameter seen max **7.2 ³** |  | [drawing](https://www7a.biglobe.ne.jp/yosh/standards_table.htm) · [photo](https://images.static-thomann.de/pics/bdb/_51/518616/16383494_800.jpg) |

## Headshells and cartridges

| Part | Sizes a modeller needs (mm) | Panel hole / travel | Link |
|---|---|---|---|
| **Ortofon Concorde cartridge (one piece with the headshell mount)** (exact part)<br>Concorde MKII, Concorde MKI, Concorde Music, Concorde 5<br>`cartridge_ortofon_concorde` | stylus tip to rear of rubber ring **52**; stylus tip to bayonet centre height mk2 **13.5**; stylus tip to bayonet centre height mk1 **13.8** |  | [drawing](https://cdn.shopify.com/s/files/1/0756/9247/4651/files/Concorde_Cartridge_Dimensions_Overview.pdf?v=1764056299#page=1) · [photo](https://images.static-thomann.de/pics/bdb/_43/431367/12818992_800.jpg) |
| **Half-inch cartridge (screws under a headshell)**<br>2M Red / Blue / Bronze / Black<br>`cartridge_half_inch_ortofon_2m` | mount screw spacing **12.7**; body length **24**; body width **18.5**; height top to stylus tip **18**; pin projection behind body **3.5** |  | [drawing](https://cdn.shopify.com/s/files/1/0756/9247/4651/files/5-800172-12_2m_userguide26_web01_2m-premounted-on-black-sh-4_f829eb6f-ffbd-4c25-b4bf-b4af2035fa62.pdf?v=1689080386#page=6) · [photo](https://images.static-thomann.de/pics/bdb/_48/487843/15091698_800.jpg) |
| **Removable headshell with bayonet (SME / H-4 universal mount)**<br>SH-4<br>`headshell_ortofon_sh4` | length **51.5**; width **20**; stylus mounting distance min **36.4**; stylus mounting distance max **45.4**; bayonet tube diameter **7.95 ~**; bayonet tube length **9.25 ~**; bayonet pin diameter **1 ~**; bayonet pin centre behind washer face **4.6 ~** |  | [drawing](https://ortofon.com/products/sh-4-black) · [photo](https://ortofon.com/cdn/shop/files/SH-4Black.png) |

## LEDs

| Part | Sizes a modeller needs (mm) | Panel hole / travel | Link |
|---|---|---|---|
| **LED, 3 mm round**<br>T-1: WP710A10ID, TLDR4400<br>`led_3mm` | lens diameter **2.9 ³**; rim diameter **3.2 ³**; rim thickness **1 ³**; height rim underside to tip **4.6 ³**; dome radius **1.4 ³**; lead spacing **2.54 ³** |  | [views](renders/led_3mm.png) · [drawing](https://www.kingbrightusa.com/images/catalog/SPEC/WP710A10ID.pdf) |
| **LED, 5 mm round**<br>T-1 3/4: WP7113ID, TLDR5400<br>`led_5mm` | lens diameter **5 ³**; rim diameter **5.9 ³**; rim thickness **1 ³**; height rim underside to tip **8.6 ³**; dome radius **2.49 ³**; lead spacing **2.54 ³** |  | [views](renders/led_5mm.png) · [drawing](https://www.kingbrightusa.com/images/catalog/SPEC/WP7113ID.pdf) |
| **LED, SMD 5050 (RGB)**<br>WS2812B (5050 package)<br>`led_smd_5050` | body length **5**; body width **5**; width over leads **5.4**; height **1.57**; window diameter at top **4**; lead width **0.9** |  | [views](renders/led_smd_5050.png) · [drawing](https://cdn.shopify.com/s/files/1/0176/3274/files/WS2812B-LED-datasheet_eeb6736b-bed3-431b-bb8e-280e118f6380.pdf?v=1600698852#page=3) |
| **LED, SMD 3528 (PLCC)**<br>67-21 series; NTD3528<br>`led_smd_3528` | body length **3.5 ³**; body width **2.8 ³** |  | [drawing](https://gitlab.com/kicad/libraries/kicad-footprints/-/raw/master/LED_SMD.pretty/LED_Everlight-SMD3528_3.5x2.8mm_67-21ST.kicad_mod) |

## Slipmats

| Part | Sizes a modeller needs (mm) | Panel hole / travel | Link |
|---|---|---|---|
| **12-inch felt slipmat and Technics rubber mat**<br>felt: any; rubber: RGS0008 / TEFX5019 / TTQ0033-A<br>`slipmat_12_inch` | felt mat diameter **300 ³**; felt mat thickness thin **1.6 ³**; felt mat thickness standard **3 ³**; rubber mat thickness **3 ³** |  | [drawing](https://www.thomann.de/de/technics_slipmat_simon.htm) · [photo](https://images.static-thomann.de/pics/bdb/_28/287449/10202965_800.jpg) |

## Rubber feet

| Part | Sizes a modeller needs (mm) | Panel hole / travel | Link |
|---|---|---|---|
| **Self-adhesive rubber feet**<br>Bumpon SJ5003, 5008, 5009, 5012, 5017, 5018, 5023, 5027, 5076, 5302, 5306, 5514, 5705, 5744<br>`rubber_feet_self_adhesive_3m` | sj5012 diameter **12.7**; sj5012 height **3.5**; sj5018 diameter **12.7**; sj5018 height **5.8**; sj5023 width **20.5**; sj5023 height **7.6**; sj5744 diameter **19.1**; sj5744 height **4.1** |  | [drawing](https://multimedia.3m.com/mws/media/1994157O/3m-bumpon-protective-products-brochure-english.pdf) |
| **Round rubber foot with a steel washer, screw-on**<br>F1615 (43 mm); smaller siblings F1686, F1687<br>`rubber_foot_screw_on_penn_elcom` | f1615 diameter **43**; f1615 height **20**; f1686 diameter **39.9 ³**; f1686 height **15.5 ³**; f1687 diameter **38.1 ³**; f1687 height **9.5 ³** |  | [drawing](https://penn-elcom.com/es_en/large-rubber-foot-with-steel-washer) |
| **Round rubber feet with a steel washer, screw-on, 20 to 38 mm**<br>4903 (20 x 9), 4904 (25 x 15), 4906 (38 x 10), 4907 (38 x 15), 4909 (38 x 20), 4911 (38 x 25)<br>`rubber_foot_screw_on_adam_hall` | 4903 diameter at the case **20**; 4903 height **9**; 4904 diameter **25**; 4904 height **15**; 4907 diameter **38**; 4907 height **15**; 4909 height **20**; 4909 recess diameter **14**; 4911 height **25** |  | [drawing](https://images.static-thomann.de/pics/atg/atgdata/file/diagram/109369_drawing.pdf#page=1) · [photo](https://images.static-thomann.de/pics/bdb/_23/238615/11630378_800.jpg) |

## Turntable ground posts

| Part | Sizes a modeller needs (mm) | Panel hole / travel | Link |
|---|---|---|---|
| **Turntable ground terminal: knurled thumb screw M4 (DIN 464)** (exact part)<br>DIN 464 M4 x 10; Allen & Heath AB8418 (screw) and AL8106 (2BA nickel post)<br>`ground_terminal_knurled_din464_m4` | head diameter **16**; collar diameter **8**; head height with collar **9.5**; collar and step height **3.5**; thread diameter **4**; thread length allen heath **10**; M3 head diameter **12 ³**; M3 head height with collar **7.5 ³** |  | [drawing](https://cdn.shopify.com/s/files/1/0585/4419/3741/files/DS_24790_0096__en.pdf#page=1) · [photo](https://support.allen-heath.com/hc/article_attachments/4403375000849) |

## Checked on real gear

The library was held against real gear: five DJ mixers photographed straight from behind. A part of known size in the photo is the ruler, and the body width from the shop page is a second one. The two agree within 2 %. Measured values are good to about 0.3 to 0.5 mm; parts that stand out of the panel look 1 to 2 % larger than they are. **Build from the library size.** Use a photo size only where the last table says that no drawing was found.

Things that differ from unit to unit, so look at the photo of the device before you place the part:
- The mains inlet can be either way up: earth blade on top on the Reloop RMX-95 and Allen & Heath Xone:96, at the bottom on the Reloop Elite, Numark Scratch, Ecler WARM4 and Denon DJ PRIME 4 (G2).
- USB-B normally has its cut corners on top; on the Xone:96 it is upside down. Its insert is black, red or orange. The hole in the metal front is about 8.8 x 8.2, a little larger than the plug opening of the standard, so a thin rim of the insert shows.
- XLR sockets can be turned a quarter (both Reloop mixers).
- Phono sleeves are gold or nickel, sometimes both on one unit (WARM4: nickel for LINE, gold for PHONO).
- Phono pairs have their fixing screw to the right of the sockets, halfway up. Blocks of four have it in the middle.


### Reloop RMX-95

[Rear photo](https://images.static-thomann.de/pics/bdb/_56/567261/18856498_800.jpg). Ruler: mains inlet screws 40.0 apart. Second ruler: body width 322 (shop page) gives 2.372 px per mm, 0.8 % less.

| What | Library part | Library size | Measured | Fits | Notes |
|---|---|---|---|---|---|
| Mains inlet: rounded block between two plain screws | `iec_c14_block_qualtek_703w` | 30.0 x 22.0 | 30.1 x 21.7 | yes | plug mouth 24.3 x 15.9 against 24.0 x 16.0; earth blade on top |
| Power switch, lying on its side | `rocker_13x19` | 21.0 x 15.0 | 20.9 x 14.8 | yes | OFF is on the left; the rocker carries a white dot |
| Security slot, upright | `kensington_slot` | 3.0 x 7.0 | 2.9 x 7.1 | yes |  |
| Phono sockets, blocks of four | `rca_jack_pcb_2x2_switchcraft_pjras2x2s01` | 14.0 x 14.0 apart, sleeve 8.3 | 14.2 x 14.2 apart, sleeve 8.3 | yes | one screw in the middle of each four; gold sleeves |
| Two USB-A, one above the other | `usb_a_stacked` | mouth 12.5 x 5.1 | hole 13.1 x 5.4, 8.3 apart | yes | the panel has two separate holes |
| USB-B, two | `usb_b_receptacle` | tongue 5.6 x 3.2, opening 8.5 x 7.8 | tongue 5.5 x 2.9, opening 8.8 x 8.3 | yes | red insert, cut corners on top; the panel hole hides the edges of the metal front |
| XLR male, two | `xlr_male_pcb_neutrik_a` | screws 19.8 x 19.8, collar 22.0 | screws 25.4 x 19.0, collar 23.7 | no | another make, turned a quarter; see "seen without a drawing" |
| 6.35 mm jacks, two | none |  | washer 18.1, mouth ring 9.1, hole 6.4 |  | no part in the library; see "seen without a drawing" |
| Ground screws | `screw_pan_phillips_iso7045` | M4 head 8.0 | 8.0 | yes | size of an M4 pan head, but with a plain slot, bright metal |

### Reloop Elite

[Rear photo](https://images.static-thomann.de/pics/bdb/_45/459794/14243763_800.jpg). Ruler: mains inlet screws 40.0 apart. Second ruler: body width 290 (shop page) gives 2.679 px per mm, 1.7 % less.

| What | Library part | Library size | Measured | Fits | Notes |
|---|---|---|---|---|---|
| Mains inlet with a pointed flange | `iec_c14_schurter_6100_3` | 48.0 x 23.0 | 50.2 x 22.3 | no | same idea, other make: a raised block 30.4 wide between two ears; earth blade at the bottom; mouth 24.6 x 16.2 |
| Power switch, lying on its side | `rocker_13x19` | 21.0 x 15.0 | 20.6 x 15.0 | yes | white dot near the right end |
| Security slot, lying | `kensington_slot` | 7.0 x 3.0 | 6.6 x 2.9 | yes |  |
| Phono sockets, blocks of four | `rca_jack_pcb_2x2_switchcraft_pjras2x2s01` | 14.0 x 14.0 apart, sleeve 8.3 | 14.1 x 14.0 apart, sleeve 8.0 | yes | bright nickel sleeves |
| Phono pair MASTER 2 | `rca_jack_pcb_stacked_pair_rcj22` | 14.0 apart | 14.1 apart | yes | gold sleeves; screw 7.1 to the right of the sockets, halfway up |
| XLR male, two | `xlr_male_pcb_neutrik_a` | screws 19.8 x 19.8, collar 22.0, side pins 8.1 apart | screws 20.0 x 19.9, collar 21.9, pins 8.0 | yes | turned a quarter: pin 3 points left |
| 6.35 mm jacks, three | none |  | washer 18.0, nut 14.2 across flats |  | same jack as on the RMX-95 |
| USB-A, two single, lying | `usb_a_receptacle` | mouth 12.5 x 5.1 | 12.1 x 5.1 | yes | tongue in the upper half |
| USB-B, two | `usb_b_receptacle` | tongue 5.6 x 3.2, opening 8.5 x 7.8 | tongue 5.5 x 2.9, opening 8.6 x 7.7 | yes | red insert, cut corners on top |
| Ground screws | `screw_pan_phillips_iso7045` | M4 head 8.0 | 8.0 | yes | plain slot, bright metal |

### Allen & Heath Xone:96

[Rear photo](https://images.static-thomann.de/pics/bdb/_44/441863/13896821_800.jpg). Ruler: mains inlet screws 40.0 apart. Second ruler: body width 336 (shop page) gives 2.128 px per mm, 0.8 % less.

| What | Library part | Library size | Measured | Fits | Notes |
|---|---|---|---|---|---|
| Mains inlet: rounded block between two plain screws | `iec_c14_block_qualtek_703w` | 30.0 x 22.0 | 30.4 x 22.9 | yes | earth blade on top |
| XLR male, two | `xlr_male_pcb_neutrik_a` | screws 19.8 x 19.8, collar 22.0, side pins 8.1 apart | screws 19.7 x 19.9, collar 21.9, pins 8.3 | yes |  |
| XLR female, two | `xlr_female_pcb_neutrik_a` | screws 19.8 x 19.8, insert 15.8 | screws 19.5 x 19.9, insert 15.3 | yes | no release tab to be seen; the collar is open at the top where the tab would be |
| 6.35 mm jacks, twenty | `jack_6_35_nut_neutrik_nmj2hc_s` | nut 11.0 across flats | 11.2 across flats | yes | bright nuts, each turned to a different angle |
| Phono pairs | `rca_jack_pcb_stacked_pair_rcj22` | 14.0 apart, sleeve 8.3 | 14.2 apart, sleeve 8.0 | yes | screw 6.8 to the right of the sockets, halfway up |
| USB-B, two | `usb_b_receptacle` | tongue 5.6 x 3.2, opening 8.5 x 7.8 | opening 8.8 x 8.0; tongue too dark to measure well | yes | black insert, upside down: cut corners at the bottom; the panel hole hides the edges of the metal front |
| MIDI socket | `din_5_pcb_lumberg_0105_05` | opening 14.0 | opening 14.1, ring 16.9 outside | no | the opening fits, the front does not: a bright metal ring; see "seen without a drawing" |
| Security slot, lying | `kensington_slot` | 7.0 x 3.0 | 6.6 x 3.3 | yes |  |
| 3.5 mm jack | none |  | bright ring 5.9 outside |  | a bare metal ring in a clean hole, no nut |
| Ground terminals, two | `ground_terminal_knurled_din464_m4` | head 16.0 (M4 type) | head 12.9 | no | smaller nickel head with a stud end 4.7 across in the middle; see "seen without a drawing" |

### Ecler WARM4

[Rear photo](https://images.static-thomann.de/pics/bdb/_57/571453/18739893_800.jpg). Ruler: XLR screws 19.8 apart. Second ruler: body width 340 (shop page) gives 2.221 px per mm, 0.2 % less.

| What | Library part | Library size | Measured | Fits | Notes |
|---|---|---|---|---|---|
| Mains inlet with switch and fuse drawer | `iec_c14_switch_fuse_snap_in` | 30.5 x 50.0 | 30.1 x 49.9 | yes | switch on top, drawer in the middle, mouth at the bottom with the earth blade down; no screws |
| XLR male, four | `xlr_male_pcb_neutrik_a` | collar 22.0, side pins 8.1 apart | collar 21.5, pins 8.1 | yes | the collar is cut away beside the two screws |
| XLR female | `xlr_female_pcb_neutrik_a` |  | not measured |  | bright metal release tab standing up behind the collar |
| Phono pairs | `rca_jack_pcb_stacked_pair_rcj22` | 14.0 apart | 14.2 apart, next pair 14.2 beside it | yes | pairs stand closer than the 16.0 wide body in the library, so this block is narrower; screw 7.2 to the right. LINE sockets have nickel sleeves, PHONO sockets gold |
| Ground terminals, two | none |  | bright ring 12.3 outside |  |  |

### Numark Scratch

[Rear photo](https://images.static-thomann.de/pics/bdb/_46/468036/14232353_800.jpg). Ruler: XLR screws 19.8 apart. Second ruler: the shop page lists 320 x 245 x 108; only 245 fits the rear view, and it gives 3.143 px per mm, 1.2 % less.

| What | Library part | Library size | Measured | Fits | Notes |
|---|---|---|---|---|---|
| Mains inlet, plain frame, no screws | `iec_c14_snap_in` | 30.7 x 23.7 | 30.9 x 23.6 | yes | earth blade at the bottom |
| Power switch, lying on its side | `rocker_13x19` | 21.0 x 15.0 | 19.8 x 13.8 | no | about 1 mm smaller each way: another make, with a curved well round the rocker |
| XLR male, two | `xlr_male_pcb_neutrik_a` | collar 22.0, side pins 8.1 apart | collar 21.9, pins 8.0 | yes |  |
| Combo socket | `combo_neutrik_ncj6fi_ncj10fi` | screws 20 x 23, collar 23.4 | screws 20.2 x 22.8, collar 22.9 | yes | the large type, not the small one |
| Phono pairs | `rca_jack_pcb_stacked_pair_rcj22` | 14.0 apart, body 16.0 wide, collar 10.2 | 14.0 apart, next pair 16.0 beside it, collar 10.5 | yes | screw 6.7 to the right of the sockets, halfway up |
| USB-B | `usb_b_receptacle` | tongue 5.6 x 3.2, body 12 wide | tongue 5.7 x 3.3, metal front 11.6 x 10.7 | yes | black insert, cut corners on top |
| Ground terminal | none |  | black knurled head 8.0 |  | bright stud end 3 across in the middle |
| LINE / PHONO switches | none |  | round metal cap 6.1 |  | the cap moves up and down in an upright slot with round ends |

### Seen, but no drawing found

Sizes here come from the photos only. Start from the closest library part and change these sizes.

| What | Seen on | Sizes from the photo (mm) | How it looks | Closest library part |
|---|---|---|---|---|
| 6.35 mm jack: black threaded nose with a metal ring in the mouth, metal hex nut, wide metal washer | [Reloop Elite](https://images.static-thomann.de/pics/bdb/_45/459794/14243763_800.jpg), [Reloop RMX-95](https://images.static-thomann.de/pics/bdb/_56/567261/18856498_800.jpg) | washer outside diameter **18**; nut across flats **14.2**; black nose diameter **12.5**; mouth ring outside diameter **9.1**; hole diameter **6.4** | Washer and nut are both bright, the thread between nut and mouth ring is black. | `jack_6_35_thread_rean_nrj6hf` |
| 6.35 mm jack: black plastic nut on a round black flange | [Denon DJ SC LIVE 4](https://images.static-thomann.de/pics/bdb/_55/552768/17668448_800.jpg) | flange outside diameter **15.5** | All black: hexagon nut standing on a wider round flange, black mouth ring. | `jack_6_35_thread_neutrik_nmj6hfd2` |
| XLR male for the circuit board with wide-set screws | [Reloop RMX-95](https://images.static-thomann.de/pics/bdb/_56/567261/18856498_800.jpg) | collar diameter **23.7**; screw spacing long **25.4**; screw spacing short **19** | Black round collar with a step cut into it opposite pin 3. On the RMX-95 it is turned a quarter, so the long screw spacing runs left to right. | `xlr_male_pcb_neutrik_a` |
| Mains inlet C14 with a pointed flange and a raised block | [Reloop Elite](https://images.static-thomann.de/pics/bdb/_45/459794/14243763_800.jpg), [Denon DJ PRIME 4 (G2)](https://images.static-thomann.de/pics/bdb/_64/647276/21476786_800.jpg) | flange width **50.2**; flange height **22.3**; ear tip radius **4.1**; raised block width **30.4**; screw spacing **40** | The middle block runs the full height of the flange and stands higher than the two ears, which taper to round tips. | `iec_c14_schurter_6100_3` |
| MIDI socket with a bright metal ring | [Allen & Heath Xone:96](https://images.static-thomann.de/pics/bdb/_44/441863/13896821_800.jpg) | ring outside diameter **16.9**; opening diameter **14.1**; screw beside centre **7**; screw above centre **7.6** | Nickel ring in a round hole, two screws above it left and right. Five holes in a half circle at the top, key slot at the bottom. | `din_5_pcb_samesky_sds_50j` |
| Ground terminal with a flat nickel head (Allen & Heath) | [Allen & Heath Xone:96](https://images.static-thomann.de/pics/bdb/_44/441863/13896821_800.jpg) | head diameter **12.7**; stud end diameter **4.7** | Flat round nickel head with the end of a stud in the middle. Allen & Heath lists a 2BA nickel post (AL8106) for its mixers, so this is probably that post. | `ground_terminal_knurled_din464_m4` |
| Ground terminal, small and black | [Numark Scratch](https://images.static-thomann.de/pics/bdb/_46/468036/14232353_800.jpg) | head diameter **8**; stud end diameter **2.9** | Black knurled head with a bright stud end. | `ground_terminal_knurled_din464_m4` |
| Ground terminal with a bright ring | [Ecler WARM4](https://images.static-thomann.de/pics/bdb/_57/571453/18739893_800.jpg) | ring outside diameter **12.3** | Bright ring round a dark recess with the stud in the middle. | `ground_terminal_knurled_din464_m4` |
| Rocker power switch, 20 x 14 outside | [Numark Scratch](https://images.static-thomann.de/pics/bdb/_46/468036/14232353_800.jpg) | frame width **19.8**; frame height **13.8** | Like the 21 x 15 switch, but the well round the rocker has curved long sides. | `rocker_13x19` |

## DJ makers' own part numbers

419 part numbers from service manuals and spare-part shops, mostly Pioneer DJ and AlphaTheta. Models on the same row carry the identical part: build it once and reuse it. The last column is the nearest part in this library, the same kind, not proof that the maker buys that very one. Shops shorten long model lists, so a missing model proves nothing. The link for each number is in `standard-parts.json` under `dj_maker_part_numbers`.


### USB-A

| Part no. | What it is | Fits | Library part |
|---|---|---|---|
| DKB1118 | USB-A jack | CDJ-2000NXS2, CDJ-2000NXS2-W, CDJ-TOUR1, DDJ-WEGO4, DJM-750MK2 | `usb_a_receptacle` |
| 17448-R | USB jack, 4 pins, right angle, "ORG", shield case | Seventy-Two | `usb_a_receptacle` |
| DKB1087 | USB-A socket | CDJ-400, CDJ-900 | `usb_a_receptacle` |
| DKN1684 | USB-A socket | CDJ-3000 | `usb_a_receptacle` |
| DKN1553 | USB-A socket | CDJ-2000 | `usb_a_receptacle` |
| DKB1129 | USB-A socket, DECK 1 / 2 | DJM-S11, DJM-S11SE | `usb_a_receptacle` |

### USB-B

| Part no. | What it is | Fits | Library part |
|---|---|---|---|
| DKN1607 | USB-B jack | DDJ-XP1, DJM-900NXS2, DJM-900NXS2-W, DJM-A9 | `usb_b_receptacle` |
| DKN1664 | USB-B jack | CDJ-2000NXS2, CDJ-2000NXS2-W, CDJ-TOUR1 | `usb_b_receptacle` |
| DKN1694 | USB socket ("USB1 - Power, Type-B" in the shop title; check the photo, some of these units have USB-C) | DDJ-FLX4, DDJ-FLX10, DJM-A9 |  |
| DKN1679 | USB-B socket | DDJ-200 | `usb_b_receptacle` |
| DKN1646 | USB-B socket | CDJ-2000NXS, CDJ-2000NXS-M | `usb_b_receptacle` |
| DKN1574 | USB-B socket | CDJ-2000, CDJ-900 | `usb_b_receptacle` |
| DKN1237 | USB-B socket | DDJ-400, DDJ-800, CDJ-350, CDJ-400 | `usb_b_receptacle` |

### LINK / LAN

| Part no. | What it is | Fits | Library part |
|---|---|---|---|
| VKN2023 | LINK (RJ45) jack | CDJ-2000NXS2, CDJ-3000, CDJ-900NXS, DJM-900NXS | `rj45_jack_bare` |
| DKN1650 | LINK (RJ45) jack | CDJ-900, CDJ-2000, CDJ-2000NXS | `rj45_jack_bare` |
| AKN7115 | ethernet socket | CDJ-2000NXS, CDJ-2000NXS-M, DJS-1000, TORAIZ SP-16, XDJ-1000, XDJ-1000MK2 | `rj45_jack_bare` |
| DKN1662 | LINK (Ethernet) socket | CDJ-TOUR1, DJM-TOUR1 | `rj45_jack_bare` |
| DKN1572 | RJ45 CH1 / CH2 socket | DJM-2000, DJM-2000NXS | `rj45_jack_bare` |

### RCA

| Part no. | What it is | Fits | Library part |
|---|---|---|---|
| DKB1112 | RCA block, CH3 phono/line | DDJ-RZ, DJM-450, DJM-900NXS2 | `rca_jack_pcb_2x2_switchcraft_pjras2x2s01` |
| DKB1122 | RCA block, CH1 | DDJ-RZX, DJM-450, DJM-S11, DJM-S11SE | `rca_jack_pcb_2x2_switchcraft_pjras2x2s01` |
| DKB1114 | RCA pair, audio out | CDJ-900NXS, DJM-T1, XDJ-1000, XDJ-700 | `rca_jack_pcb_stacked_pair_rcj22` |
| DKB1121 | RCA pair, audio out | CDJ-2000NXS2, CDJ-2000NXS2-W, INTERFACE 2 | `rca_jack_pcb_stacked_pair_rcj22` |
| AKB7181 | RCA pair, master out | DDJ-400, DDJ-FLX4, CDJ-850, CDJ-900 | `rca_jack_pcb_stacked_pair_rcj22` |
| AKB7164 | RCA pair, audio out | CDJ-1000MK3 | `rca_jack_pcb_stacked_pair_rcj22` |
| PKB1045 | single RCA, digital out | CDJ-2000NXS2, CDJ-3000, DJM-900NXS2 | `rca_jack_pcb_single_kycon_klpx` |
| DKB1111 | RCA, digital in | DJM-900NXS2, DJM-900NXS-M, DJM-TOUR1 | `rca_jack_pcb_single_kycon_klpx` |
| DKB1089 | single RCA, digital out | CDJ-400, CDJ-900, DJM-750, DJM-850 | `rca_jack_pcb_single_kycon_klpx` |
| PKB1036 | single RCA, digital out | CDJ-1000MK3, CDJ-2000, DJM-1000, SVM-1000 | `rca_jack_pcb_single_kycon_klpx` |
| DKB1113 | single RCA, digital out | CDJ-2000NXS, CDJ-2000NXS-M, DJM-900NXS-M | `rca_jack_pcb_single_kycon_klpx` |
| DKB1102 | single RCA, digital out | CDJ-2000, CDJ-2000NXS | `rca_jack_pcb_single_kycon_klpx` |
| DKN1248 | RCA, line L/R CH1 to CH6 | DJM-1000, DJM-3000, DJM-400 | `rca_jack_pcb_2x2_switchcraft_pjras2x2s01` |
| AKB7172 | CH1 LINE and PHONO sockets | DJM-250MK2, DJM-S3 | `rca_jack_pcb_2x2_switchcraft_pjras2x2s01` |
| AKB7046 | audio out 2 pin socket | CDJ-200, DJM-707 | `rca_jack_pcb_stacked_pair_rcj22` |
| DKB1103 | CH1 CD / LINE socket | DDJ-SZ, DDJ-SZ2 | `rca_jack_pcb_2x2_switchcraft_pjras2x2s01` |
| DKB1098 | digital in socket | DJM-2000, DJM-2000NXS, DJM-5000 | `rca_jack_pcb_single_kycon_klpx` |
| DKB1090 | CH3 PHONO and LINE sockets | DDJ-RZX, DJM-750MK2, DJM-A9 | `rca_jack_pcb_2x2_switchcraft_pjras2x2s01` |
| DKB1059 | MASTER out 1 L / R socket | DJM-707, DJM-909 | `rca_jack_pcb_stacked_pair_rcj22` |
| DKB1125 | AUX socket | DDJ-800, DDJ-1000 | `rca_jack_pcb_stacked_pair_rcj22` |
| DKB1120 | audio out socket | CDJ-3000, DDJ-RR, DDJ-RZ, DDJ-RZX | `rca_jack_pcb_stacked_pair_rcj22` |
| DKB1119 | CH1 CD / LINE socket | DDJ-RZ, DJM-450, DJM-V10, DJM-V10-LF | `rca_jack_pcb_2x2_switchcraft_pjras2x2s01` |
| DKB1110 | digital in socket | DJM-900NXS, DJM-900SRT | `rca_jack_pcb_single_kycon_klpx` |

### XLR female

| Part no. | What it is | Fits | Library part |
|---|---|---|---|
| DKB1124 | mic 1 socket ("XLR SOCKET" in the DJM-900NXS2 service manual; check the photo for the 6.35 mm hole of a combo) | DDJ-800, DDJ-1000, DDJ-1000SRT, DDJ-FLX10, DJM-900NXS2 |  |
| 003-530JIT | XLR jack | Xone:4D |  |
| DKN1707 | DMX output socket (XLR shape) | DDJ-FLX10 | `xlr_female_pcb_neutrik_b` |
| DKB1094 | mic 1 socket (XLR or XLR / 6.35 mm combo: check the photo) | DDJ-S1, DJM-5000 |  |
| DKB1108 | mic 1 socket (XLR or XLR / 6.35 mm combo: check the photo) | DDJ-RZ, DDJ-RZX, DDJ-SZ, DDJ-SZ2 |  |

### XLR male

| Part no. | What it is | Fits | Library part |
|---|---|---|---|
| DKB1093 | XLR male, master 1 L/R ("CANON CONNECTOR" in the DJM-900NXS2 service manual) | DDJ-800, DDJ-1000, DDJ-1000SRT, DJM-900NXS2 | `xlr_male_pcb_neutrik_b` |
| DKB1068 | XLR (canon connector) | DJM-800 | `xlr_male_pcb_neutrik_b` |

### 6.35 mm jacks

| Part no. | What it is | Fits | Library part |
|---|---|---|---|
| DKN1700 | 6.35 mm jack, booth balanced | DJM-A9 |  |
| DKN1614 | mic in jack | DDJ-ERGO, DDJ-S1, DDJ-T1, DJM-2000NXS |  |
| DKN1622 | headphone jack | DDJ-1000, DDJ-1000SRT, DDJ-ERGO |  |
| DKN1281 | headphone jack | DJM-1000, DJM-2000, DJM-400, DJM-5000, DJM-700 |  |
| DKN1179 | headphone jack | CDJ-200, DJM-600, EFX-500 |  |
| DKN1669 | mic jack | DDJ-400, DDJ-800, DDJ-FLX4, DDJ-1000 |  |
| DKN1652 | mic jack | DDJ-SB, DDJ-WEGO3 |  |
| DKN1688 | mic jack | DDJ-REV1, DDJ-REV7 |  |
| DKN1654 | 6.35 mm jack ("6.5 DIA JACK"), mic 2 | DJM-900NXS2 |  |
| DKN1653 | 6.35 mm jack ("6.5 DIA JACK"), booth | DJM-900NXS2, DDJ-800, DDJ-RB, DDJ-RR, DDJ-SB, DDJ-SB2 |  |
| XKB3066 | headphone jack | DJM-900NXS2 |  |
| DKB1078 | return L socket | DJM-2000, DJM-5000, DJM-800 |  |
| DKN1645 | input L socket | RMX-1000, RMX-1000M |  |
| DKN1452 | return R socket | DJM-2000, DJM-5000, DJM-700 |  |
| DKN1249 | booth L / R socket | DJM-2000, DJM-5000, DJM-800 |  |

### 3.5 mm jacks

| Part no. | What it is | Fits | Library part |
|---|---|---|---|
| XKN3017 | 3.5 mm headphone jack | DDJ-400, DDJ-800, DDJ-FLX4, DDJ-1000, DDJ-1000SRT, DJM-900NXS2 | `jack_3_5_plain_samesky_sj1_353` |
| CKS4124 | headphone 3.5 mm socket | DDJ-S1, DDJ-T1 |  |

### MIDI (DIN)

| Part no. | What it is | Fits | Library part |
|---|---|---|---|
| DKN1188 | 5-pin DIN, MIDI out | DJM-1000, DJM-2000, DJM-2000NXS, DJM-700, DJM-850 | `din_5_pcb_lumberg_0105_05` |

### DC sockets

| Part no. | What it is | Fits | Library part |
|---|---|---|---|
| DKN1649 | DC jack | DDJ-800, DDJ-1000, DDJ-1000SRT, DDJ-FLX10, DDJ-RR, DDJ-SR2, DJM-250MK2, DJM-450, DJM-S3, XDJ-700, XDJ-RR |  |
| DKN1691 | DC socket | DDJ-REV7 |  |
| DKN1523 | DC socket | DDJ-S1, DDJ-T1, INTERFACE-2, MEP-7000, RMX-1000, RMX-1000M |  |

### Mains inlets

| Part no. | What it is | Fits | Library part |
|---|---|---|---|
| DKP3991 | AC inlet | CDJ-3000 |  |
| DKP3978 | AC inlet | DJM-900NXS2 |  |
| DKP3935 | "AC Inlet/2P" | CDJ-2000NXS | `iec_c18_inlet` |
| DKP3934 | "AC Inlet/3P" | CDJ-2000NXS (some regions) |  |

### SD card

| Part no. | What it is | Fits | Library part |
|---|---|---|---|
| DWX4231 | SD card board | CDJ-3000 | `sd_card_slot` |

### Ground terminals

| Part no. | What it is | Fits | Library part |
|---|---|---|---|
| AB8418 / AL8106 | ground screw M4 x 10 DIN 464 and 2BA post | Xone mixers | `ground_terminal_knurled_din464_m4` |

### Channel faders

| Part no. | What it is | Fits | Library part |
|---|---|---|---|
| DCV1020 | channel fader | DDJ-800, DDJ-1000, DDJ-1000SRT, DJM-2000 |  |
| DCV1024 | channel fader | DDJ-200, DDJ-400, DDJ-ERGO |  |
| DCV1010 | channel fader | DJM-3000, DJM-400, DJM-600 |  |
| DCV1005 | channel fader | DJM-300, DJM-500 |  |
| DCV1014 | cue fader (short) | DDJ-REV7, DJM-707, DJM-909, DJM-S11, DJM-S9 |  |
| DCV1027 | channel fader ("SLIDE VR", VR7811 to VR7841) | DJM-900NXS2, DDJ-RZ, DDJ-RZX, DDJ-SZ, DDJ-SZ2 |  |
| DWX3200 | channel fader assembly | DJM-900NXS |  |
| VRS50304524 | slide pot, channel faders | Denon DJ X1800 PRIME, Numark (several) |  |
| TWVRMAGF02 | channel fader, contactless, 45 mm | Seventy-Two |  |
| DCV1035 | channel fader | DDJ-FLX4, DDJ-FLX10, DDJ-FLX6, DDJ-REV1 |  |
| DWX4360 | channel 3 fader assembly | DJM-V10 |  |
| DWX4362 | channel 5 fader assembly | DJM-V10 |  |
| DWX4363 | channel 6 fader assembly | DJM-V10 |  |

### Crossfaders

| Part no. | What it is | Fits | Library part |
|---|---|---|---|
| CCW1024 | crossfader / fader control | DDJ-800, DDJ-REV7, DDJ-RZX, DJM-S11, DJM-S9 |  |
| DCV1023 | crossfader | DDJ-200, DDJ-400, DDJ-FLX4, DDJ-ERGO |  |
| DCV1019 | fader | DJM-1000, DJM-707, DJM-909 |  |
| DWX3202 | crossfader assembly | DJM-900NXS |  |
| VRS10304535 | slide pot, crossfader | Denon DJ, Numark, PRIME 4 |  |
| TWPC20C00101 | crossfader board assembly | Denon DJ, PRIME 4 |  |
| TWVRMAGF01 | crossfader, contactless, 45 mm | Seventy-Two |  |
| MAGFOUR | MAG FOUR fader | Rane |  |
| 22034 | fader carrier | TTM 57 MKII class |  |
| PGFX3412 (D460594) | Penny & Giles crossfader | Xone mixers | `crossfader_penny_giles_pgfx3000` |
| DXA2422 | crossfader assembly | DJM-250MK2, DJM-450, DJM-750MK2 |  |
| DWX4835 | crossfader board (CRFB) assembly | DDJ-FLX10 |  |
| DCV1006 | crossfader | DJM-2000, DJM-2000NXS, DJM-300, DJM-3000, DJM-400 |  |

### Tempo faders

| Part no. | What it is | Fits | Library part |
|---|---|---|---|
| DCV1032 | tempo fader | CDJ-2000NXS2, CDJ-3000, CDJ-TOUR1, DDJ-FLX10 |  |
| DCV1011 | tempo fader | DDJ-200, DDJ-400, DDJ-FLX4, CMX-3000, CMX-5000 |  |
| DWX4837 | tempo slider board (SLDB) assembly | DDJ-FLX10 |  |
| DCV1012 | tempo fader | CDJ-1000 |  |

### Rotary pots

| Part no. | What it is | Fits | Library part |
|---|---|---|---|
| DCS1118 | trim pot | DJM-900NXS2, DJM-900SRT, DJM-T1, DJM-TOUR1 | `pot_alps_rk09k` |
| DCS1104 | booth level pot | DDJ-REV7, DDJ-RZ | `pot_alps_rk09k` |
| DCS1107 | trim pot | DJM-350 | `pot_alps_rk09k` |
| DCS1108 | EQ pot | DJM-350 | `pot_alps_rk09k` |
| DCS1091 | trim pot | DJM-400 | `pot_alps_rk09k` |
| DCS1123 | rotary VR, master trim | DJM-900NXS2, DDJ-RZX, DJM-750, DJM-850 |  |
| DCS1125 | rotary VR, right panel | DJM-900NXS2, DDJ-RZ, DDJ-SZ, DDJ-SZ2 |  |
| DCS1126 | rotary VR, colour FX | DJM-900NXS2 |  |
| DCS1065 | potentiometer, EQ and levels | DJM-900NXS2 |  |
| DCS1096 | headphone level pot | DDJ-400, DDJ-FLX4 | `pot_alps_rk09k` |
| ACS7026 | fader curve pot | DDJ-REV7, DJM-S11 | `pot_alps_rk09k` |
| AL0-09-0057 | slide pot, gain and crossfader | PRIME 4 |  |
| DCS1117 | AUX TRIM pot | DDJ-800 | `pot_alps_rk09k` |
| DCS1078 | deck A EQ HI / MID / LOW pot | DDJ-ERGO | `pot_alps_rk09k` |
| DCS1151 | COLOR pot | DJM-A9 | `pot_alps_rk09k` |
| DCV1028 | release FX 1 / 2 pot | DDJ-RZX, RMX-1000, RMX-1000M | `pot_alps_rk09k` |
| DCS1148 | headphone mix pot | DDJ-FLX6 | `pot_alps_rk09k` |
| DCS1137 | mic level pot | DJM-750MK2 | `pot_alps_rk09k` |
| DCS1136 | mic TRIM pot | DJM-250MK2, DJM-S3 | `pot_alps_rk09k` |
| DCS1131 | mic level 1 / 2 pot | DDJ-RZ, DDJ-SZ, DDJ-SZ2 | `pot_alps_rk09k` |
| DCS1130 | mic level pot | XDJ-RR | `pot_alps_rk09k` |
| DCS1128 | pot | DDJ-200, DDJ-400 | `pot_alps_rk09k` |
| DCS1127 | mic level 1 / 2 pot | DDJ-800 | `pot_alps_rk09k` |
| DCS1121 | AUX level pot | DDJ-REV7, DDJ-RZ | `pot_alps_rk09k` |
| DCS1119 | TRIM 1 to 4 pot | DJM-2000NXS, DJM-450, DJM-900NXS, DJM-900NXS-M | `pot_alps_rk09k` |
| DCS1111 | mic level pot | DDJ-400, DDJ-800, DDJ-FLX4 | `pot_alps_rk09k` |
| DCS1110 | mic TRIM 1 / 2 pot | DDJ-1000, DDJ-1000SRT, DDJ-FLX10, DJM-350 | `pot_alps_rk09k` |
| DCS1109 | headphone level pot | DJM-350, DJM-900NXS2 | `pot_alps_rk09k` |
| DCS1106 | FILTER CH1 to CH4 pot | DJM-2000, DJM-2000NXS | `pot_alps_rk09k` |
| DCS1072 | level pot | DDJ-S1, DJM-2000, DJM-2000NXS, DJM-800, DJM-900NXS, DJM-900NXS-M | `pot_alps_rk09k` |
| DCS1071 | headphone level pot | DDJ-FLX6, DDJ-RR, DDJ-SR2 | `pot_alps_rk09k` |
| DCS1062 | VINYL speed adjust pot | CDJ-800, CDJ-800MK2, CDJ-850, CDJ-900 | `pot_alps_rk09k` |

### Encoders

| Part no. | What it is | Fits | Library part |
|---|---|---|---|
| DSX1082 | browse encoder with push | CDJ-900NXS, DDJ-ERGO, DDJ-RB | `encoder_alps_ec11_vertical` |
| DSX1138 | browse encoder with push | DDJ-400, DDJ-FLX4, DDJ-FLX6, DDJ-REV1 | `encoder_alps_ec11_vertical` |
| DSX1133 | browse encoder with push | DDJ-800, DDJ-1000, DDJ-1000SRT, DDJ-FLX10 | `encoder_alps_ec11_vertical` |
| DSX1064 | "12MM GS ENCODER" | DJM-900NXS2, DDJ-S1, DJM-2000, DJM-2000NXS, DJM-700 | `encoder_ec12` |
| DSX1068 | rotary encoder | DJM-900NXS2 |  |
| DWX4836 | browse board (BRWS) assembly | DDJ-FLX10 |  |

### Tact switches

| Part no. | What it is | Fits | Library part |
|---|---|---|---|
| DSG1151 | tact switch, play and cue | CDJ-3000, XDJ-XZ |  |
| DSG1117 | tact switch, play and cue | CDJ-2000, CDJ-2000NXS, CDJ-2000NXS2, DDJ-400 |  |
| DSG1079 | tact switch, play/pause | CDJ-1000MK3, CDJ-200, CDJ-2000, CDJ-2000NXS, DJM-900NXS2 |  |
| DSG1153 | tact switch, play and cue | DDJ-FLX4, DDJ-FLX6, DDJ-FLX10, DDJ-REV1 |  |
| SWEVQ11L05R | tact switch for buttons = Panasonic EVQ11L05R | PRIME 4 | `tact_panasonic_evq11_6mm` |
| CSG1155 | push switch | CDJ-3000, DDJ-800, DDJ-RZX, DDJ-XP1 |  |
| DSG1155 | push switch | DDJ-RZX, OPUS-QUAD |  |
| DSG1143 | tact switch | DDJ-1000SRT, DDJ-XP1 |  |
| DSG1134 | tact switch | CDJ-2000, CDJ-2000NXS, CDJ-2000NXS-M, CDJ-900NXS, CDJ-TOUR1 |  |
| DSG1089 | tact switch | CDJ-2000NXS, CDJ-2000NXS2, CDJ-2000NXS-M, DDJ-200, CDJ-900NXS |  |

### Switches

| Part no. | What it is | Fits | Library part |
|---|---|---|---|
| DSA1036 | power switch | DJM-2000, DJM-900NXS, DJM-900NXS2 |  |
| DSA1031 | power switch | DJM-1000, DJM-800 |  |
| DSA1033 | power switch | MEP-7000, SVM-1000 |  |
| DSA1035 | power switch | CDJ-400, CDJ-900, DJM-5000 |  |
| DSK1033 | input selector switch | DJM series |  |
| DSG1144 | rotary selector, beat FX channel | DDJ-1000, DDJ-1000SRT, DDJ-FLX10, DJM-450 |  |
| DSH1066 | slide switch | DJM-900NXS2, CDJ-2000, DDJ-RZ, DDJ-RZX |  |
| DSH1058 | slide switch | DDJ-400, DDJ-FLX4, DDJ-1000, DDJ-1000SRT, DJM-900NXS2 |  |
| DSG1131 | rotary selector switch | DDJ-800, DJM-5000, DJM-900NXS2, DJM-S9 |  |
| ASH1039 | fader start slide switch | DDJ-T1, DJM-250MK2, DJM-450, DJM-750MK2, DJM-S3 |  |
| ASH1037 | crossfader curve switch | DJM-250MK2, DJM-350, DJM-400, DJM-450 |  |
| ASG1100 | power switch | DDJ-S1, DDJ-T1 |  |
| DSX1125 | beats switch | DDJ-SZ |  |
| DSX1080 | SEARCH switch | CDJ-2000, CDJ-2000NXS, CDJ-2000NXS2, CDJ-2000NXS-M |  |
| DSK1026 | MIC ON / OFF / TALK OVER switch | DJM-1000, DJM-2000, DJM-2000NXS, DJM-800 |  |
| DSH1063 | MASTER attenuator switch | DJM-2000, DJM-2000NXS, DJM-5000, DJM-700 |  |
| DSH1025 | digital out ON / OFF switch | CDJ-1000, CDJ-1000MK2, DDJ-800, CDJ-800 |  |
| DSX1134 | TIME switch | DJM-450 |  |

### Displays

| Part no. | What it is | Fits | Library part |
|---|---|---|---|
| DWX4375 | main LCD | CDJ-2000NXS2, CDJ-900NXS, CDJ-TOUR1, DDJ-RZX, DJS-1000 |  |
| DWX4227 | main LCD | CDJ-3000 |  |
| DEA1122 | jog LCD (round window) | CDJ-3000 |  |
| MXS4057 | jog display, sold as OLED | DDJ-800, DDJ-1000, DDJ-1000SRT, DDJ-FLX10 |  |
| DWX4036 | main LCD | XDJ-RX2 |  |
| DWX4601 | main LCD | XDJ-RX3 |  |
| DWX4226 | jog LCD | DDJ-800, XDJ-RX3 |  |
| DWX4724 | LCD | OPUS-QUAD |  |
| DSX1130 | touch screen | CDJ-2000NXS2, CDJ-TOUR1, XDJ-700, XDJ-RX2 |  |
| CWX3970 | LCD display | CDJ-2000NXS, CDJ-2000NXS-M |  |
| DEL1074 | vacuum fluorescent display | CDJ-TOUR1, DDJ-RZX, XDJ-1000MK2 |  |
| DEL1073 | jog wheel display | DDJ-RZ, DDJ-SZ, DDJ-SZ2 |  |
| DEL1071 | vacuum fluorescent display | DJM-850, DJM-900NXS, DJM-900NXS-M |  |
| DEL1058 | vacuum fluorescent display | CDJ-1000MK3, CDJ-2000, CDJ-2000NXS, CDJ-2000NXS-M, CDJ-800MK2 |  |
| DSX1128 | touch screen | DDJ-RZX, DJS-1000, TORAIZ SP-16, XDJ-1000, XDJ-1000MK2 |  |
| DSX1151 | touch screen | XDJ-RX3 |  |
| DSX1149 | touch screen | DJM-S11, DJM-S11SE |  |
| DSX1147 | touch screen | DJM-V10, DJM-V10-LF |  |
| DSX1145 | touch screen | CDJ-3000 |  |

### Touch screens

| Part no. | What it is | Fits | Library part |
|---|---|---|---|
| TWOT9138MD-8T | 10.1 inch touch screen assembly | PRIME 4 |  |

### Feet

| Part no. | What it is | Fits | Library part |
|---|---|---|---|
| DNK6852 | foot | CDJ-3000 |  |
| DXA1904 | foot | CDJ-1000, DVJ-1000 |  |
| REC-434 | rubber foot | DJM-900NXS2 |  |
| DXB2057 | insulator (foot) assembly | CDJ-2000NXS |  |
| DXB2131 | foot | CDJ-2000NXS-M, CDJ-2000, XDJ-RX, XDJ-RX2, XDJ-XZ |  |
| DNK6394 | foot | XDJ-1000, XDJ-1000MK2 |  |

### Screws

| Part no. | What it is | Fits | Library part |
|---|---|---|---|
| BBZ30P060FTB | steel screw, Phillips. Our reading of the code, not printed by the maker: 30 = 3.0 mm thread, 060 or 080 = 6 or 8 mm long | DJM-400 |  |
| BBZ30P060FTC | steel screw, Phillips. Our reading of the code, not printed by the maker: 30 = 3.0 mm thread, 060 or 080 = 6 or 8 mm long | XDJ-RX |  |
| IBZ30P080FTB | screw, Phillips. Our reading of the code, not printed by the maker: 30 = 3.0 mm thread, 060 or 080 = 6 or 8 mm long | DJM-S9 |  |
| BCZ30P080FTB | front plate screw. Our reading of the code, not printed by the maker: 30 = 3.0 mm thread, 060 or 080 = 6 or 8 mm long | DJM-800 |  |

### Caps, buttons, pads, jog and panel parts shared by several models

Model one, reuse it on every device in the row. Parts that fit one model only are in the JSON.

| Part no. | What it is | Fits |
|---|---|---|
| DAC2845 | 4 BEAT / EXIT button | DDJ-FLX4, DDJ-FLX6, DDJ-WEGO3, DDJ-WEGO4 |
| DAC2472 | 4 BEAT LOOP button | CDJ-2000, CDJ-2000NXS, CDJ-2000NXS2, CDJ-TOUR1 |
| DAC3457 | BACK button | CDJ-3000, XDJ-RX3 |
| DAA1205 | BEAT FX SELECT knob cap | DDJ-800, DDJ-1000, DDJ-1000SRT, DDJ-FLX10 |
| DAA1213 | BEAT FX channel SELECT knob cap | DDJ-800, DDJ-1000, DDJ-1000SRT, DDJ-FLX10 |
| DAC2810 | BEAT SYNC and MASTER buttons | CDJ-2000NXS, CDJ-TOUR1, DDJ-RZX |
| DAA1342 | BROWSE knob cap | DDJ-RZ, DDJ-RZX, DDJ-SZ2, TORAIZ SP-16, XDJ-1000, XDJ-RX |
| DAA1399 | BROWSE knob cap | CDJ-3000, DDJ-1000SRT, XDJ-RX2, XDJ-XZ |
| DAC2807 | BROWSE, TAG LIST, INFO, MENU button set | CDJ-2000NXS, CDJ-2000NXS2, CDJ-2000NXS-M |
| DAA1324 | CFX knob cap | DDJ-200, DDJ-400 |
| DAA1456 | CH1 / CH2 curve knob cap | DJM-S11, DJM-S11SE |
| DAA1343 | COLOR knob cap | DDJ-SZ2, DDJ-SZ |
| DAA1366 | COLOR knob cap | DDJ-800, DDJ-RR, DDJ-SR2, XDJ-RR |
| DAA1386 | COLOR knob cap | DDJ-1000, DDJ-1000SRT |
| DAA1373 | COLOR knob cap | DJM-250MK2, DJM-450, DJM-750MK2, DJM-S3 |
| DAC2654 | CUE / fader start 1 to 4 button | DJM-900NXS, DJM-900NXS-M |
| DAC2796 | CUE 1 / 2 button | DDJ-200, DDJ-ERGO, DDJ-RB, DDJ-REV1 |
| DAC3219 | CUE button | DDJ-800, DDJ-1000, DDJ-1000SRT, DDJ-RR |
| DAC3287 | CUE button | XDJ-RX2, XDJ-RX3, XDJ-XZ |
| DAC3250 | CUE button | DJM-250MK2, DJM-450, DJM-750MK2, DJM-S3 |
| DAC2882 | CUE button, large | DJM-2000NXS, DJM-900NXS2, DJM-900SRT, DJM-TOUR1 |
| DAC3098 | DECK 3 / 4 button | DDJ-REV1, DDJ-SB2, DDJ-SB3 |
| DAC2476 | EJECT button | CDJ-2000, CDJ-2000NXS, CDJ-2000NXS2, CDJ-TOUR1 |
| DAA1305 | EQ CH1 to CH4 HI / MID / LOW knob cap | DDJ-RZ, DDJ-RZX, DDJ-SZ |
| DAC3273 | FILTER button | DJM-250MK2, DJM-S3 |
| DAC3074 | IN / OUT button | DDJ-400, DDJ-FLX4, DDJ-1000, DDJ-1000SRT |
| DAC2473 | JOG MODE button | CDJ-2000, CDJ-2000NXS, CDJ-2000NXS2, CDJ-TOUR1 |
| DAC3251 | NOISE / FILTER button | DJM-450, DJM-750MK2 |
| DXB2126 | PLAY and CUE button set | CDJ-2000NXS, CDJ-2000 |
| DAC3004 | PLAY/PAUSE and CUE buttons | XDJ-1000, XDJ-1000MK2 |
| DAC3116 | QUANTIZE and TIME MODE buttons | CDJ-2000NXS2, CDJ-TOUR1 |
| DAC2471 | RELOOP button | CDJ-2000, CDJ-2000NXS, CDJ-2000NXS2, CDJ-2000NXS-M |
| DAA1365 | SEARCH knob cap | CDJ-2000NXS2, CDJ-TOUR1 |
| DAA1166 | SELECT knob cap | DJM-1000, DJM-800 |
| DAC3354 | SHORT CUT button | CDJ-2000NXS2, XDJ-RX2, XDJ-XZ |
| DAC3117 | SHORTCUT button | CDJ-2000NXS2, CDJ-TOUR1, XDJ-RX2, XDJ-XZ |
| DAC2475 | TEMPO RESET button | CDJ-2000, CDJ-2000NXS, CDJ-2000NXS2, CDJ-TOUR1 |
| DAC2067 | TEMPO knob cap | CDJ-800, CDJ-900 |
| DAC2292 | TEMPO knob cap | CDJ-800MK2, CDJ-850 |
| DAC3149 | TRACK SEARCH and SEARCH buttons | CDJ-2000NXS2, CDJ-3000, CDJ-TOUR1 |
| DAA1359 | TRIM knob cap | DDJ-RR, DDJ-SR2 |
| DAA1204 | TRIM knob cap | DJM-2000, DJM-2000NXS, DJM-900NXS, DJM-900NXS-M, DJM-S9 |
| DAC2477 | USB STOP button | CDJ-2000, CDJ-2000NXS |
| DAC2939 | VINYL button | CDJ-900NXS, XDJ-1000, XDJ-1000MK2 |
| DAA1420 | booth EQ HI / LOW knob cap | DJM-A9, DJM-V10, DJM-V10-LF |
| DAA1333 | booth monitor knob cap | DDJ-RZ, DDJ-SZ |
| DAA1246 | browse dial cap | CDJ-2000, CDJ-2000NXS, CDJ-2000NXS2, CDJ-3000, DDJ-800 |
| DAA1273 | browse knob cap | DDJ-400, DDJ-FLX4, DDJ-ERGO |
| DAC3540 | channel fader cap | DDJ-1000SRT, DJM-900NXS2-W, DJM-900NXS-M, XDJ-RX2-W, XDJ-XZ-W |
| 100-22-2824 | channel fader cap | DDJ-SR, DDJ-SX |
| 100-058-3537 | channel fader cap stopper | DJM-S5, DJM-S7 |
| DNK6426 | crossfader cap | DDJ-800, DDJ-REV7, DJM-S9, XDJ-RX2 |
| DNH2954 | crossfader cap | DDJ-RZX, DJM-850, DJM-900NXS2 |
| DAC3238 | crossfader cap | DDJ-800, DDJ-1000, DDJ-1000SRT, DDJ-FLX10, DDJ-RZX |
| DEA1095 | crossfader cap and slider | DDJ-REV7, DJM-S9 |
| 100-S1-3008-HA | crossfader curve knob cap | DDJ-RX, DDJ-SX, DDJ-SX2 |
| DAA1468 | crossfader curve knob cap | DDJ-REV7, OPUS-QUAD |
| DAC3088 | cue fader cap | DDJ-REV7, DJM-S11, DJM-S11SE, DJM-S9 |
| DAA1259 | dial knob cap | CDJ-850, CDJ-900NXS, DDJ-ERGO |
| DAC3097 | direction lever cap | CDJ-2000NXS2, CDJ-3000, CDJ-TOUR1 |
| DAC3539 | fader cap | DDJ-400, DDJ-800, DDJ-FLX4, DDJ-1000, DDJ-1000SRT |
| DAC3233 | fader cap | DDJ-REV7, DJM-S11, DJM-S9 |
| DAC2371 | fader cap | DJM-400, DJM-5000, DJM-700, DJM-800 |
| DNK6009 | fader cap stopper (inside the cap) | DDJ-400, DDJ-800, DDJ-FLX4, DDJ-1000, DDJ-1000SRT |
| DAC2685 | fader cap, white line insert | DDJ-400, DDJ-800, DDJ-FLX4, DDJ-1000, DDJ-1000SRT |
| DAC2770 | fader insert knob cap | DDJ-SB3, DJM-350 |
| DAC2355 | fader knob | DJM-300, DJM-3000, DJM-500, DJM-600 |
| 100-S1-3003-HA | fader start (A, THRU, B) knob cap | DDJ-RX, DDJ-SX, DDJ-SX2 |
| DAA1320 | filter knob cap | DDJ-REV7, DJM-900SRT, DJM-S11, DJM-S11SE, DJM-S9 |
| 100-S1-3009 | filter knob cap | DDJ-SR, DDJ-SX3, DJM-S5 |
| DAA1419 | filter knob cap | DJM-V10, DJM-V10-LF, OPUS-QUAD |
| DAC3557 | headphone CUE buttons | DDJ-FLX10, DDJ-FLX6 |
| DAA1346 | headphone level and mix knob cap | DDJ-REV7, DJM-S11, DJM-S11SE |
| DAA1212 | headphone level mixing knob cap | DDJ-RZ, DDJ-SZ, DDJ-SZ2 |
| DAA1183 | headphone mixing and level knob cap | DJM-250MK2, DJM-400 |
| DAA1410 | knob cap | DJM-900NXS2, DJM-900SRT |
| DAA1434 | knob cap | DDJ-800, DDJ-1000, DDJ-1000SRT, DDJ-FLX10 |
| DAA1406 | knob cap | CDJ-2000NXS, CDJ-2000NXS2, CDJ-TOUR1, DDJ-1000 |
| 100-S1-3007 | knob cap | DDJ-RX, DDJ-SP1, DDJ-SX, DDJ-SX2, DDJ-SX3 |
| DAA1303 | knob cap | CDJ-1000, CDJ-1000MK2, CDJ-1000MK3, CDJ-2000, CDJ-2000NXS |
| DAA1408 | knob cap | DDJ-RZX, DJM-850, DJM-S11, DJM-S11SE |
| DAA1433 | knob cap | DDJ-800, DDJ-1000, DDJ-1000SRT |
| DAA1284 | knob cap (LBK) | DDJ-ERGO, DDJ-S1, DDJ-T1, OPUS-QUAD, XDJ-AERO |
| DAC2470 | loop button | CDJ-2000, CDJ-2000NXS, CDJ-2000NXS2 |
| DAA1302 | mic EQ HI / LOW knob cap | DDJ-RZ, DJM-750, DJM-850 |
| DAA1409 | mic EQ HI / LOW knob cap | DDJ-FLX10, XDJ-XZ |
| DAA1301 | mic knob cap | DJM-750, DJM-850 |
| DAA1354 | mic level 1 / 2 knob cap | DJM-900NXS2, DJM-TOUR1 |
| DAA1210 | mic level 1 / 2 knob cap | DDJ-RZ, DDJ-SZ, DDJ-SZ2 |
| DAA1308 | mic level 1 / 2 knob cap | DDJ-RZX, DJM-2000, DJM-2000NXS, DJM-800, DJM-900NXS, DJM-900NXS-M |
| DAA1418 | mic level 1 / 2 knob cap | DJM-V10, DJM-V10-LF |
| DAA1381 | mic level knob cap | DJM-750MK2, DJM-S3 |
| DAA1372 | mic level knob cap | DJM-250MK2, DJM-450 |
| DAC2484 | power button | CDJ-2000, CDJ-2000NXS, CDJ-2000NXS-M |
| DAA1362 | release FX knob cap | DDJ-RR, DDJ-SR2 |
| DAA1162 | rotary knob cap | DJM-707, DJM-909 |
| DAA1262 | rotary, black knob cap | DDJ-ERGO, DDJ-S1, DDJ-T1 |
| DAA1307 | selector and mic EQ knob cap | DDJ-RZX, DJM-2000, DJM-2000NXS, DJM-900NXS, DJM-900NXS2 |
| DAC2773 | slide switch, AUX knob cap | DJM-250MK2, DJM-450, DJM-750MK2 |
| DAC2753 | slide switch, DECK phono knob cap | DDJ-SR2, XDJ-RR, XDJ-RX2 |
| DAA1279 | small black knob cap | DDJ-ERGO, DJM-250MK2, DJM-450, DJM-T1 |
| DAA1250 | sound colour FX knob cap | DDJ-RZX, DJM-2000, DJM-2000NXS, DJM-900NXS2 |
| DNK6769 | tempo fader cap | DDJ-400, DDJ-FLX4, DDJ-FLX6, DDJ-REV1 |
| DNK6629 | tempo fader cap | DDJ-RR, DDJ-SR2 |
| DAA1180 | time / rotary switch knob cap | DDJ-RZX, DDJ-SZ, DJM-2000, DJM-2000NXS, DJM-900NXS2 |
| DAA1417 | trim knob cap | DJM-A9, DJM-V10, XDJ-RX3 |
| DWX3709 | jog board (JOGB) assembly | CDJ-2000NXS2, CDJ-TOUR1 |
| DNK6135 | jog dial (outer ring) | CDJ-2000NXS2, CDJ-2000NXS-M, CDJ-2000, CDJ-850, DDJ-1000SRT, XDJ-XZ |
| DAH2898 | jog plate | CDJ-2000NXS2, CDJ-2000, CDJ-850, DDJ-1000SRT, XDJ-XZ |
| DAH2679 | jog top plate | CDJ-2000, CDJ-2000NXS2, DDJ-1000, DDJ-1000SRT, DDJ-FLX10, XDJ-XZ |
| DNK5308 | SD card door | CDJ-2000, CDJ-2000NXS, CDJ-2000NXS2, CDJ-2000NXS-M |
| DNK4999 | USB cover | CDJ-2000, CDJ-400, DJM-350, DJM-450 |
| DAH3125 | fader panel | DJM-900NXS2, DJM-TOUR1 |
| DEB2035 | pad mat | DDJ-800, DDJ-RR, DDJ-SR2 |
| DEB2075 | pad mat, 8 pads | DDJ-FLX10, XDJ-XZ |

## Not found

- **Alps K Fader: which printed number is the body width and which the height**: The Alps sheet prints 13.9, 13.4, 12.6, 32 and 34.5, but we could only read its text, not the drawing. Next step: Open the K Fader drawing on tech.alpsalpine.com and match the five numbers.
- **Alps RS45 / RS60 / RS6011 fader: lever width, lever thickness per type, body height**: The text copy of the sheet is scrambled. It names two lever thicknesses (1.2 and 2) and lengths of 5, 10, 15 and 20, without saying which goes where. The page of the RS6011YA9A07 gives its lever length as 10. Next step: Open the RS6011Y drawing at Mouser or Alps, or measure one loose fader with a caliper.
- **Penny & Giles PGF3000 and PGFX3000 body and stem sizes**: Discontinued. Service manuals and shops name the part, but no copy of the drawing was readable. Next step: Measure one, or scale a straight-on photo from its M3 screw heads.
- **TKD faders**: No public sheet found. Next step: None needed unless a device in the project turns out to use one.
- **Pro X Fade body size, stem thickness and height**: A shop states the stem width (8) and the travel (about 45), nothing more. Next step: Ask the maker, or measure one.
- **Mini Innofader body length, thickness and depth**: The maker gives the stem height and the list of mixers it fits, not the body size. Next step: Ask Audio Innovate, or scale a straight-on photo from an M3 screw head.
- **Faders known only from photos (Ecler Eternal, Hercules T7, Stokyo Kutter, Behringer CFM-1 and CFM-2, Alpha RA60 in the Xone:92)**: Spare-part shops show them but give no sizes. Next step: Scale the photo from an M3 screw head (5.6 across) or the panel plate.
- **Alps RK09, RK11, RK14 pots: tooth depth of the 18-tooth shaft, D cut, body depth**: The Alps drawings are pictures we could not open. Only the KiCad models were readable. Next step: Seen only with the knob off. Not needed for closed devices.
- **Alps EC16 encoder body and Alps RK27 nut and body depth**: The numbers are printed on the sheets without labels in the text copy. Next step: Open both drawings on tech.alpsalpine.com.
- **Rocker 27 x 22: outside size of the plain bezel, rocker height, body depth**: The Bulgin sheet states the cutout (27.2 x 22.3) and the guarded bezel (32 x 25) only. Next step: Measure the bezel on a straight-on rear photo; the cutout gives the lower limit.
- **Round and square push-type mains switches**: No DJ maker or spare-part shop named one, so there is no part to look up. Next step: When a device shows one, find its part number in the service manual first.
- **etherCON NE8FDP: where the RJ45 opening sits in the plate, collar height, depth**: www.neutrik.com is blocked for the shell and the drawing is a picture. Next step: Open the NE8FDP drawing on neutrik.com.
- **Black plastic nut on REAN / Neutrik 6.35 mm jacks (NRJ-NUT-B)**: Only the metal nut has a public size (12.7 across flats). The Denon DJ SC LIVE 4 photo gives a rough flange size (about 15.5), see real_gear_checks. Next step: Scale it from a straight-on photo of a unit that carries it.
- **2BA ground post (Allen & Heath): maker size of the head**: Only its thread and finish are public. We measured the head on the Xone:96 photo: 12.7 across, stud end 4.7, see real_gear_checks. Its height is still open. Next step: Take the height from a photo of the unit from above or from the side.
- **Technics turntable ground screw**: The service manuals name the part but print no size. Next step: Measure on a rear photo of the turntable.
- **IEC C8 inlet: mouth depth and pin length**: The Qualtek sheet prints 10.15 +/-0.5 and 9.1 +/-0.4 without labels in the text copy. They are most likely the mouth depth and the pin length. Next step: Hidden inside the mouth. Use 10 deep with pins 9 long, or open the Qualtek 3D model (link in cad_url).
- **Mains inlets with a fuse drawer or a switch: maker sizes of the drawer, its gap, and the rocker**: The Qualtek sheets draw them without a number. For the 3-in-1 inlet we measured them on the Ecler WARM4 photo: see dims_photo of iec_c14_switch_fuse_snap_in. The inlet with a drawer only is still open. Next step: Open the Qualtek STEP models (links in cad_url).

