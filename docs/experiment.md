# Grid-fin drag testing

I tested a printed 1:15-scale grid fin at nine settings. The experiment defines **0°** as the position with the grid face perpendicular to the incoming flow. I used 5° steps up to 20° to capture the early changes in the visible openings, then 10° steps to 60°. I set each angle with a locator (±0.5°) and locked it with a screw. After starting the fan, I waited 30 seconds for the flow to settle and recorded readings with the window closed.

At each angle I started five fresh Serial Monitor recordings with the fin locked in place. Each “Trial” column in the workbook represents one recording. I left the fan and Arduino running between recordings and adjusted the angle before the next set. The [analysis](../analysis/README.md) reproduces 33–36 retained readings per recording.

The setup used a nominal speed of 7.5 m/s and an estimated air density of 1.188 kg/m³. The resulting dynamic pressure was 33.41 Pa. The workbook uses an 18 mm chord, giving a Reynolds number of about 8,800. The [technical notes](technical-errata.md) compare this with the chord in the essay.

## From the sensor to force

I recorded the [empty bracket](instrumentation.md) with the fan running and subtracted its reading during processing. The saved gram values already include this correction. The original baseline was not saved separately, so the analysis can reproduce the conversion from grams onward but cannot independently check the subtraction.

For each sample I took the magnitude in grams, multiplied by 9.81 / 1,000 and rounded to three significant figures in newtons. For example, −9.94 g gives 0.0975 N. I averaged each recording, then took the mean of the five recording means at that angle.

![Mean drag at nine tested angles](../assets/drag-vs-angle.png)

The largest recorded mean was **0.179 N at 50°**. At 60° the mean fell to 0.168 N. The spacing between angles limits how precisely I can locate the peak.

## Why the coefficient keeps rising

For force $F$, air density $\rho$, speed $U$ and projected reference area $A$, the coefficient is

$$C_D = \frac{2F}{\rho U^2 A}$$

I measured two projected areas in Onshape. The gross area includes the gaps in the grid. The net solid area counts only the material visible along the flow direction.

From 50° to 60°, mean force fell by about **6%** while gross projected area fell by about **17%**. Dividing by the smaller area raised the gross-area coefficient from **1.09 to 1.23**. This explains why the force and coefficient curves move in opposite directions over that interval.

![Measured gross-area coefficient and the Steiros–Hultmark porous-plate prediction](../assets/results/model-comparison.png)

The Steiros–Hultmark model predicted a higher gross-area coefficient at all nine angles. At 20° the measured value was 0.625 and the model predicted 1.121. The difference is 44% of the prediction. Applying a flat porous-plate model to a curved, inclined grid fin is one possible source of the mismatch. The experiment did not isolate that effect.

## Variation between recordings

![Individual trial means relative to each angle mean, with bars spanning the trial extremes](../assets/results/repeatability.png)

Each dot represents one trial mean, offset slightly along the horizontal axis for visibility. Bars span the five trial means at each angle. Their half-ranges averaged **0.98 mN** and reached **1.69 mN** at 50°. This spread measures short-term variation with the same setup. It cannot tell us how much the result would change after remounting the fin, resetting the angle or recalibrating the load cell.

[Validation checks](validation.md) · [Data](../data/README.md) · [Technical corrections](technical-errata.md) · [Original essay](../research/physics-extended-essay.pdf)
