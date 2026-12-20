# Removable controls

`controls.py` builds the rotary caps, encoders, source switches, moving fader caps and FX paddles in Blender. Dimensions are in millimetres. The mounting surface is at zero. The spindle or slider tongue projects below it. Each rotary or fader assembly is a single swappable child with separate material regions. Repeated parts share mesh data. Each FX lever has a fixed pocket and a separate rocker that can turn about local X.

## Evidence and limits

The v1.5 guide outlines in `outlines.json` supply the plan dimensions. See [the control survey](MEASUREMENTS.md) for the registration. The dimensions include each control's widest collar. Decimal places retain the drawing measurements. Only a physical survey could establish machining tolerances.

| Assembly | Drawing footprint | Nominal height above panel | Basis |
|---|---|---|---|
| Channel fader | 20.059 × 11.789 | 14.5 | Shared cap for all four. Channel 2 differs by 0.002 in the drawing. |
| Crossfader | 11.851 × 20.165 | 15.5 | White end marks included in the length |
| Pitch fader | 16.455 × 20.066 | 12.3 | Silver saddle estimated from oblique and rear views |
| FX paddle | 33.891 square opening | 11 | Estimated 22.4 × 8.26 metal lip, 33.52 liner |
| Channel EQ and level | Typically 17.298 diameter | 16.5 | Wider outer collar than the black grip |
| Channel FX | 17.546 diameter | 16.5 | Raised blue skirt with recessed dark centre |
| Source selector | 15.642 across foot | 15 | Height estimated from rear silhouette |
| Mic 2 and front controls | 13.824–14.986 across foot | 12 | Extension estimated from an oblique photo |

The private front view `serato-front-xl.jpg` spans approximately 1,572 pixels across 783.3 mm. At the central panel, the edge near row 531 and silhouettes near rows 502, 500 and 507 give about 14.5, 15.5 and 12 mm for the channel, cross and pitch sliders. The rear view `rane-rear-89e415.jpg` spans about 1,729 pixels. Its panel edge sits near row 61 and most knob tops near rows 24–26, or about 16–17 mm above the panel. These are silhouette estimates. Perspective, the raised mixer plate, overlapping controls and edge antialiasing limit the readings. Nominal heights exclude markings that stand proud by up to 0.05 mm.

Private macro references included the mixer closeup ending in `69118636525` and the Bonedo EQ, fader, beat jump, effects and Mic II views. They informed the tapered flute ends, dished encoder crowns, continuous cap and skirt pointers, short white front indexes, rounded fin shoulders, end-face marks and illuminated paddle insert. The FX indicator shows its lit state. The pocket and its rocker are separate so the control can move without rotating the liner.

Flute counts and depths, fillets, stem dimensions, paddle travel, the hidden socket shapes, pigmentation and material response remain estimates. The two packed normal maps are deterministic synthetic grain for moulded polymer and brushed metal. The geometry contains overlapping closed shells for inlays and inserts. Manufacturing fit, collision clearance and the actual shaft interfaces are unverified.

## Checks

An isolated Blender build using the scene dimensions exercised 52 control parents, including both paddles. It exported 21 shared meshes, 15 materials and two packed grain maps with 100,852 unique triangles in total. Every rotary and fader parent had one child. Blender mesh validation found no repairs. The individual shells returned zero non-manifold edges, inconsistent edge winding or zero-area faces. The three local slider footprints matched the table. This test covers mesh construction and export. It does not measure optical likeness or switch behaviour.
