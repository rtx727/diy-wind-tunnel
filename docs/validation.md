# Checking the measurement rig

I tested a plate, a cylinder and a ping-pong ball at a nominal 7.5 m/s. For each shape, I calculated the [drag coefficient](experiment.md#why-the-coefficient-keeps-rising) using its projected area and compared it with a reference value. I saved the measurements in [cells Y2–AD4 of the processed workbook](../data/GF%20Wind%20tunnel%20processed.xlsx).

| Reference object | Drag (N) | Calculated coefficient | Reference coefficient | Measured / reference |
| --- | ---: | ---: | ---: | ---: |
| Plate, face on | 0.203067 | 1.876 | 2.05 | 91.5% |
| Cylinder, side on | 0.149000 | 1.136 | 1.20 | 94.7% |
| Ping-pong ball | 0.018367 | 0.437 | 0.47 | 93.1% |

I calculated the ratios before rounding the coefficients. The plate gave the largest difference, 8.5% below its reference. Based on these checks, I estimated the uncertainty of the rig at roughly **±9%**. Three checks at one speed can’t establish the tunnel’s accuracy under other conditions.

## What the checks reveal

- **Cylinder.** The tube had an outside diameter of **2.5 cm** and a length of **15.7 cm**. Its side-on projected area was 2.5 × 15.7 = **39.25 cm²** (0.003925 m²). Using the measured drag of 0.149 N and dynamic pressure of 33.4125 Pa gives a drag coefficient of 0.149 / (33.4125 × 0.003925) ≈ **1.136**, or **94.7%** of the 1.20 reference.
- **Sphere.** I used **0.47** as the reference for the ping-pong ball in the table above. The workbook uses **0.44285**, which gives **98.8%** instead of **93.1%** for the same measured drag.
- **Fixture.** I subtracted the empty-bracket reading during processing. The saved gram values already include that correction. I didn’t save the baseline separately, so the analysis starts with the corrected readings.

## Follow-up checks

For a repeat run, I would record the fixture reading alongside each trial, photograph the reference-object dimensions, and map the velocity across the test section. I measured 7.5 m/s at both ends of the test section. A cross-section survey would show whether the flow varied across the fin.

[Results](experiment.md) · [Notes on the original analysis](technical-errata.md)
