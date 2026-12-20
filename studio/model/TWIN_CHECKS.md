# V2 assembly against three additional views

The exported Twin GLB was checked at 82 landmarks in three manufacturer and software partner images. The earlier survey's overhead test is separate. Each error is the Euclidean distance between a model point projected into the reference and a manually marked center, in native image pixels.

| Reference | Size | Landmarks | Mean | Median | 95th percentile | Maximum |
|---|---:|---:|---:|---:|---:|---:|
| Serato front | 1800 × 1200 | 15 | 0.999 | 1.112 | 1.722 | 1.758 |
| Rane rear | 1739 × 268 | 21 | 1.515 | 1.560 | 2.128 | 2.143 |
| Rane angle | 1200 × 1200 | 46 | 2.347 | 2.270 | 4.359 | 5.063 |

## Method

The checker reads the GLB hierarchy, composes each object's world transform, and uses the actual exported mesh bounds for plate edges and cap heights. No control center contributes to camera fitting.

- The two straight views use orthographic scaling against the upper edge and full case width, with X reversed on the rear. The manual survey used these two images to estimate the height above the desk. Registration here starts at the top plate, so these checks assess relative control positions and do not establish desk height.
- The angle view uses eight case landmarks. Four corners and two panel seams on the top, plus the lower ends of the two seams on the front, constrain a perspective pose. OpenCV solves the pose with a centered principal point, square pixels and zero distortion. Searching focal lengths from 600 to 5000 pixels gives 1596 pixels and an anchor RMS error of 1.827 pixels. The 46 test points include 16 pads, both platter centers, pitch faders, deck buttons and knobs, front switches and headphone sockets. The top surface height comes from each assembly's upper bound. The headphone position uses the end of its sleeve.
- The projections use points on the exported parts. They do not measure texture quality, materials, silhouettes, mechanical clearances or physical production tolerances. Read the third decimal place as a way to reproduce the calculation. Hand marking and pose ambiguity alone can cost several pixels.

## V1 history before the V2 rebuild

The first export placed the two main XLR identifiers in reverse channel order. The corrected export projects the R output onto the viewer's left and L onto the right when looking at the back. Both now fall within 2.1 pixels of the marks. The script flags a future reversal separately from physical socket spacing.

The first angled check put the mini headphone jack 7.79 pixels from the mark. Its front center differed by 0.61 pixels. Changing the sleeve protrusion from 3.4 mm to 0.57 mm reduced the angled discrepancy to 5.05 pixels. The mounting hole remains at its surveyed location. The largest remaining angled discrepancy is 5.07 pixels on the right beat jump back key. The six front knob skirts now span 15.26 mm, based on a dark outline of 30 to 32 pixels in the Serato front image.

The top photograph shows the bright annulus at about 92.5 to 95 mm radius with a simple face scale. Foreshortening and the raised disc add uncertainty. The model uses 91.4 mm for the maximum acrylic radius and about 95.4 mm for the upper metal shoulder. These replace a first-pass 88.45 mm disc and much wider silver bevel. They are estimates. The stock geometry uses the dossier's nominal 217.2 mm outer skirt diameter and the independent guide survey gave 217.51 mm.

## Reproduce

Run from the model source directory using Python, NumPy and OpenCV. The test run used NumPy 2.5.5 and OpenCV 5.1.0. The recorded export's SHA-256 is `8ae62a372323c0c8edc5197800bf546c3827048f1dd3ba7a8de4756dc1a7dabd`. The script accepts later exports with the same part names.

```sh
python check_twin.py /path/to/Twin.glb
```

To inspect private overlays, pass `--photos` with the private photos-official directory and `--overlays` with a private scratch directory outside the repository. Reference file names and pixel marks are recorded in the script. A yellow circle marks a reference point, a cyan cross marks its projection, and red dots identify perspective camera anchors. No photos or overlays are distributed.
