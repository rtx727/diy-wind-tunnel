# Technical notes on the original experiment

The [submitted essay](../research/physics-extended-essay.pdf) and [Excel records](../data/README.md) preserve the original work. This review explains which values the repository uses and where the records differ.

## Data and calculations

| Location | Finding | Treatment in this repository |
| --- | --- | --- |
| Essay p. 4 | The introduction gives a 0°–30° range. | The research question, procedure and data cover 0°–60° at nine settings. |
| Original gram readings | I removed the empty-bracket contribution before saving these readings. The separate baseline is unavailable. | “Raw” means the earliest saved data. The conversion applies no second correction. |
| Raw workbook, E121 and E122 | Two extra readings appear at the end of the fifth 20° trial. | Both are retained in the raw CSV with an inclusion flag of 0, following the processed workbook. |
| Intermediate workbook | Its name ends in `_kg`. The numeric values match the magnitudes of the signed gram readings. | The [script](../analysis/plot_results.py) verifies the values in grams before converting to newtons. |
| Essay p. 18 and processed sheet H3–H11 | The essay describes 0.0017 N as an average uncertainty. | The mean trial half-range is 0.000983 N. The maximum is 0.001686 N at 50°. |
| Processed sheet K3–K11 and N3–N11 | Each coefficient uncertainty formula uses H10, the largest force half-range. | The same force term appears at every angle. The repeatability plot instead shows the observed span at each setting. |
| Essay p. 11 and processed sheet C14 | The text gives a mean aerodynamic chord of 17.6 mm. The formula uses 18 mm. | The stated inputs give Reynolds numbers of approximately 8,626 and 8,822, respectively. This difference does not enter the drag coefficient calculation. |
| Essay pp. 17–20 and processed sheet V3–V11 | The percentage difference uses the prediction as its denominator. | The measured coefficients are about 8–44% below the predictions, rounded to whole percentages. |

## Apparatus and code

The essay’s apparatus list labels the tube dimension as “R = 2.5 cm”. The 2.5 cm measurement was the **outside diameter**. The original workbook correctly uses 39.25 cm² for the side-on projected area. The [validation calculation](validation.md) gives a drag coefficient of 1.136, or 94.7% of the reference, consistent with Appendix I. This clarification leaves the grid-fin results unchanged.

The original workbook contains two decimal places in grams for every entry. The [archived sketch](../firmware/README.md) prints one. The exact acquisition version remains unconfirmed.

The test recorded a variation of about ±0.1 m/s and used a manually set angle. The rig had no inlet honeycomb. The available measurements do not establish free-stream turbulence intensity or uniformity across the entire test section.
