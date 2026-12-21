# NDX500

Manual v1.1 pages 4 and 8 provided the plan and rear dimensions. Published dimensions on page 33 are 216 × 292 × 106 mm. The top datum is 89.5 mm. There are 34 top parts, seven rear fittings and the front drive. Twenty-two templates supply 42 mounted items. Run tools/measure.py and regenerate the component and layout tables before building the factory model.

## What changed

The first pass left a paper-thin jog inset, a square transition at the nose, a straight drive and an obscured rear print. The revision models the 36 grip ribs, separate touch disc, hub bearing and 288 diffuser cells, cuts side recesses, and follows the front curve with two lips, a felt insert and a status lens. The glass is behind a two-step reveal. The rear mains socket has two recessed contacts. The last rear view separates the vents from the POWER marking. Switch ink is mapped to the molded part.

## Checks on the exported model

| Image | Pose anchors | Other points | RMS px | Worst px |
|---|---:|---:|---:|---:|
| Top | 14 | 13 | 2.058 | 4.362 |
| Angled render | 13 | 13 | 1.767 | 4.597 |
| Photograph | 14 | 13 | 5.236 | 10.631 |

A single silhouette scale produced 11.814 px RMS and 5.162 mm at the 90th percentile. The overhead image has perspective. The camera fit uses alternating landmarks at their modeled heights and scores only the other set. Its 90th percentile error is 0.771 mm. These measurements check projection and placement. The maximum photo residual exceeds ten pixels at FOLDER. The original raw score is retained.

Four mounted-part sheets and ten views cover all parts. All eight wall items passed the aperture check. The assembled player passes 17 control actions plus a live screen. The dedicated dual-deck test verifies that switching elapsed time, seeking, changing pitch and advancing ten tracks preserve the other player. The in-browser TIME key changed the unplayed demo from 00:15:36 remaining to 00:00:00 elapsed. The local file queue does not contain optical media.
