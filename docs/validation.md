# Checking the measurement rig

I compared the rig’s readings for three shapes against reference drag coefficients at a nominal 7.5 m/s. The reference check used the projected area of each object. The comparison below uses the data in the [processed workbook](../data/GF%20Wind%20tunnel%20processed.xlsx), cells Y2–AD4, and the reference values printed in the [essay](../research/physics-extended-essay.pdf), Appendix I.

| Reference object | Drag (N) | Calculated coefficient | Essay reference | Measured / reference |
| --- | ---: | ---: | ---: | ---: |
| Plate, face on | 0.203067 | 1.876 | 2.05 | 91.5% |
| Cylinder, side on | 0.149000 | 1.136 | 1.20 | 94.7% |
| Ping-pong ball | 0.018367 | 0.437 | 0.47 | 93.1% |

The ratios use unrounded coefficients. The largest difference from a reference was 8.5% for the plate. The essay used these comparisons to estimate an apparatus uncertainty of ±9%. These three checks alone cannot establish a general accuracy bound for the tunnel.

## What the checks reveal

- **Cylinder.** The tube had an outside diameter of **2.5 cm** and a length of **15.7 cm**. Its side-on projected area was 2.5 × 15.7 = **39.25 cm²** (0.003925 m²). Using the measured drag of 0.149 N and dynamic pressure of 33.4125 Pa gives a drag coefficient of 0.149 / (33.4125 × 0.003925) ≈ **1.136**, or **94.7%** of the 1.20 reference. This matches cells Z3–AD3 and Appendix I.
- **Sphere.** The workbook uses 0.44285 as the reference, giving 98.8%. Using the essay’s 0.47 gives the 93.1% in Appendix I. Both ratios come from the same measured force.
- **Fixture.** I subtracted the empty-bracket reading during processing. The saved gram values already include that correction. The baseline itself is missing from the archive, so the analysis starts with those values and applies no further offset.

## Follow-up checks

For a repeat run, I would record the fixture reading alongside each trial, photograph the reference-object dimensions, and map the velocity across the test section. The two saved axial speed readings both show 7.5 m/s. A cross-section survey would show whether the flow varied across the fin.

[Results](experiment.md) · [Notes on the original analysis](technical-errata.md)
