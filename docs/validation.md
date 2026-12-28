# Checking the measurement rig

I compared the rig’s readings for three shapes against reference drag coefficients at a nominal 7.5 m/s. The reference check used the projected area of each object. The comparison below uses the data in the [processed workbook](../data/GF%20Wind%20tunnel%20processed.xlsx), cells Y2–AD4, and the reference values printed in the [essay](../research/physics-extended-essay.pdf), Appendix I.

| Reference object | Drag (N) | Calculated coefficient | Essay reference | Measured / reference |
| --- | ---: | ---: | ---: | ---: |
| Plate, face on | 0.203067 | 1.876 | 2.05 | 91.5% |
| Cylinder, side on, corrected area | 0.149000 | 0.568 | 1.20 | 47.3% |
| Ping-pong ball | 0.018367 | 0.437 | 0.47 | 93.1% |

Ratios use the unrounded calculated coefficients. The corrected cylinder coefficient falls about **53%** below the reference. These checks do not support the essay’s general ±9% apparatus uncertainty estimate. The cylinder result calls for a repeat test before assigning an accuracy bound to this rig.

## What the checks reveal

- **Cylinder.** I confirmed that 2.5 cm was the radius. The original sheet used radius × length, giving 39.25 cm². For the side-on tube, diameter × length gives 5.0 × 15.7 = **78.5 cm²**. With a force of 0.149 N and dynamic pressure of 33.4125 Pa, the corrected coefficient is 0.149 / (33.4125 × 0.00785) = **0.568**. This replaces the original 1.136 and 94.7% ratio. The fin calculations use their own projected areas, so this correction leaves all nine grid-fin results unchanged.
- **Sphere.** The workbook uses 0.44285 as the reference, giving 98.8%. Using the essay’s 0.47 gives the 93.1% in Appendix I. Both ratios come from the same measured force.
- **Fixture.** I subtracted the empty-bracket reading during processing. The saved gram values already include that correction. The baseline itself is missing from the archive, so the analysis starts with those values and applies no further offset.

## Follow-up checks

For a repeat run, I would record the fixture reading alongside each trial, photograph the reference-object dimensions, and map the velocity across the test section. The two saved axial speed readings both show 7.5 m/s. A cross-section survey would show whether the flow varied across the fin.

[Results](experiment.md) · [Notes on the original analysis](technical-errata.md)
