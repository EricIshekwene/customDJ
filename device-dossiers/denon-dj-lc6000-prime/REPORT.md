# Denon DJ LC6000 PRIME

## Measured plan

The [user guide](https://cdn.inmusicbrands.com/engine/LC6000%20PRIME%20-%20User%20Guide%20-%20v1.4.pdf) p54 lists width, depth and height as 359.5 × 319.5 × 119.5 mm. Page 6 shows the opposite proportions. Scaling the guide drawing to 319.5 mm wide gives a 217.4 mm rim around the specified 216 mm platter. A 359.5 mm width would make that rim roughly 245 mm. I therefore used 319.5 mm as the width and 359.5 mm as overall depth. The reported weight is 2.83 kg. The original dimensions remain in the dossier. The projected top plate measures 352.06 mm long and overhangs the angled return by 7.44 mm. The side photo supports a deck height of about 90 mm and a 19° slope. The export measures 319.5 × 359.5 × 115.751 mm. Its height is 3.75 mm below the listing. Exact elevations and hidden fittings are estimates.

I measured the PDF drawing's paths for 39 upper controls. The rear USB, power input, switch and cable clip use the rear press photo and the manual p8. There are 20 templates. The spec sheet says 89 mm display. The top drawing shows a 78.7 mm circular window with a smaller active area, measured from the top photo at about 56 mm. The simulation uses a 56 mm round aperture and a separate dark annulus. The LCD remains stationary while the alloy surface and 24 facets rotate. The recesses repeat every 15° in the drawing. The cap print, fluted knobs and live display use shared SC-series routines. The touch strip and its 19 markings, the angled deck, platter profile, bottom tray and legs are specific to this model.

## Comparison

| View | Camera points | Test points | Calibration RMS | Test RMS | Maximum |
| --- | ---: | ---: | ---: | ---: | ---: |
| Top | Outline | 35 | — | 1.645 px | 2.800 px |
| Oblique | 11 | 28 | 3.403 px | 4.074 px | 6.430 px |
| DJ TechTools photo | 11 | 27 | 4.036 px | 7.267 px | 21.882 px |
| Hero | 11 | 28 | 1.241 px | 1.363 px | 3.238 px |

Top positions use the flat deck below the angled strip. I scaled the visible deck edges to 319.5 mm and estimated its rear origin from the two edges of the case. The 90th percentile deviation was 0.858 mm. The remaining shots include the inclined panel. The fader in the DJ TechTools photo was moved, so I excluded its cap from that view. The wheel adjust paddle had the largest individual error. Its rotational position is an estimate. Run tools/dossier.py to reproduce the source data and tools/check.py with a GLB directory to replay the geometry and optical checks.

## Checks and limits

Early renders revealed a round wheel-adjust knob in place of a paddle, power lettering under the cable clip and mirrored printing on the underside of the needle-drop wing. The corrected model uses a raised selector, higher rear lettering and a blank return. The final review covered four Cycles sheets, four browser sheets, ten angles each and one extra rear sheet. All 43 parts were pickable. There were no overlaps or obstructed ports. All 23 required cap markings passed. The rear power hardware has low contrast.

Thirty controls are mapped, including the strip, load dial, skip and beat jumps, eight pads and pitch bend. In a pair with the DJM-450 the selected strip seeks the corresponding audio and updates a blue progress arc. The rotor cursor remains independent. The key lock, vinyl, master, shift, back, forward and alternate pad mode keys are visual only. The player uses the builder's readout instead of album art, firmware or a hardware MIDI link. The custom shell and connectors are visual design references.
