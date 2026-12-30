# Calculation notes and corrections

I tested the fin at **0°, 5°, 10°, 15°, 20°, 30°, 40°, 50° and 60°**. I originally wrote 0°–30° in the introduction. The [results](experiment.md) include all nine angles.

## From 1,557 readings to 1,555 force values

I subtracted the drag on the empty bracket before saving the gram readings. Those corrected readings are the earliest data I kept. I didn’t save the baseline separately, so the [analysis script](../analysis/plot_results.py) starts with the saved values and applies no further offset.

Two readings at the end of my fifth recording at 20° have no matching force values in the processed sheet. I kept both in the [raw CSV](../data/raw/readings.csv) with `included=0`. They’re in cells E121 and E122 of the [original workbook](../data/Wind%20tunnel%20data.xlsx). I don’t have a record of why they were left out.

Despite the `_kg` suffix, the [intermediate workbook](../data/Wind%20tunnel%20data_kg.xlsx) contains magnitudes in **grams**. The script checks all 1,557 magnitudes against the signed readings before converting the 1,555 retained samples to newtons.

## How much the readings varied

At each angle, I took half the difference between the highest and lowest of the five recording means. I originally called **0.0017 N** the average half-range. It was the rounded **maximum**, 0.001686 N at 50°. The average across all nine angles was **0.000983 N**.

In the [processed workbook](../data/GF%20Wind%20tunnel%20processed.xlsx), H3–H11 hold the individual half-ranges. I used the largest one (H10) as the force uncertainty at every angle in K3–K11 and N3–N11. The [repeatability plot](../assets/results/repeatability.png) shows the full spread I observed at each angle.

## Reference values

- **Cylinder diameter.** I labelled the tube dimension “R = 2.5 cm” in my original parts list. The **outside diameter was 2.5 cm**. Multiplying by the 15.7 cm length gives a side-on area of 39.25 cm². My [cylinder check](validation.md) gave a drag coefficient of 1.136, or **94.7%** of the 1.20 reference. This check was separate from the grid-fin calculations.
- **Fin chord.** The mean aerodynamic chord was 17.6 mm, which gives a Reynolds number of about 8,626. I used 18 mm in cell C14 and obtained about 8,822. The drag coefficient calculation uses projected area and does not depend on chord length.
- **Model comparison.** I divided the difference between predicted and measured coefficients by the prediction (V3–V11). The measured values fell about 8–44% below the predictions across the nine angles.

## Limits of the setup

I logged grams to two decimal places. The [sketch I saved](../firmware/README.md) prints one decimal place, and I can’t confirm which revision I used during testing.

I set the fin angle by hand and ran the tunnel without the inlet honeycomb. I saw airspeed vary by about ±0.1 m/s during testing. I didn’t measure turbulence intensity or map the velocity across the entire test section.

[Original workbooks](../data/README.md) · [Physics Extended Essay (PDF)](../research/physics-extended-essay.pdf)
