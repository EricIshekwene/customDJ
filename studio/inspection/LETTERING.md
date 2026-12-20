# Measuring printed key legends

Run from `studio/inspection` with the private photo library mounted. Compare the same five GLBs at both stages. Use `--raw` to point to a different root containing the device directories.

```sh
python lettercheck.py --models "$BASELINE" --out "$SCRATCH/initial.json"
python lettercheck.py --models "$MODELS" --out "$SCRATCH/revision.json"
```

The test covers 54 distinct legends. Each entry in `letter-art.json` gives a native pixel region as x, y, width, height and a channel selector. Source files are checked by SHA-256. The RX3 uses a retailer's copy of a manufacturer render. The others use official images in the archive. No photos are included here.

The script scales the image by its measured body width. A source pixel spans 0.15–0.32 mm. Compression, antialiasing and edge thresholds can each shift the apparent extent by one pixel or more. L and W isolate bright ink at two thresholds, B isolates blue, R and O isolate red or orange, and D isolates dark ink. The region for each reversed legend excludes its outer frame. Some of the narrow FX legends have only one or two pixels of surrounding margin.

The second measurement decodes the embedded artwork in each GLB. Ink is isolated by its contrast with the corner color. Inset SHIFT and SLIP frames are removed. Each bounding box is converted to mm using the dimensions of its named writable face. Repeated textures shared across decks count once. Missing or ambiguous textures stop the check.

The printer in `../factory/letterfit.py` selects whole-pixel sizes of Arial, Arial Bold, Arial Narrow Bold or DIN Condensed Bold on the build Mac. It preserves glyph proportions. Face dimensions and text together identify the cap. The original font files and exact printing processes remain unknown.

## First comparison

All errors below are mean absolute differences in mm across legends. Width and height refer to the ink envelope of the entire legend, including any extra lines.

| Model | Count | Initial width | Revised width | Initial height | Revised height |
| --- | ---: | ---: | ---: | ---: | ---: |
| DJM-S11 | 24 | 2.062 | 0.231 | 0.636 | 0.078 |
| CDJ-3000 | 18 | 1.552 | 0.291 | 0.886 | 0.073 |
| XDJ-AZ | 4 | 9.196 | 0.266 | 1.090 | 0.002 |
| XDJ-XZ | 4 | 7.323 | 0.341 | 0.790 | 0.077 |
| XDJ-RX3 | 4 | 8.519 | 0.141 | 0.954 | 0.031 |
| All | 54 | 3.289 | 0.255 | 0.788 | 0.067 |

The largest remaining width discrepancy is 1.00 mm on TRACK FILTER / EDIT. The initial and revised RX3 renders also differ in the physical size of the mode keys. The comparison includes that effect. Source regions were used for tuning. This check identifies regressions against those regions and does not establish independent accuracy. It cannot determine UV warping, appearance under lighting, alignment on the physical switch, or whether a human can read the mark. Check the finished assemblies separately.
