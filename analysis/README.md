# Reproduce the results

I processed the original experimental data in Microsoft Excel. I later used AI assistance to develop a supplementary Python script for this repository. It checks the calculations against the Excel workbooks, automates data processing and regenerates the figures.

Use Python 3.10 or newer. From the repository root, run the following in a virtual environment.

```sh
python -m pip install -r analysis/requirements.txt
python analysis/plot_results.py
```

The script reads the three [archived Excel files](../data/README.md). It verifies all 1,557 signed readings against the magnitude workbook, then reproduces the 1,555 samples retained in the processed sheet. A mismatch stops the run before output is written. The expected final message is `Checked 1557 readings, 45 trials and 9 angles.`

## Calculation

1. Parse the five trial columns at each angle. Preserve the recorded signs in [readings.csv](../data/raw/readings.csv). Set the inclusion flag by matching each cell with its counterpart six rows lower in the processed sheet.
2. Convert each included reading to force using `abs(grams) × 9.81 / 1000`. Rounding each sample to three significant figures matches every archived force value.
3. Average samples within each trial, then average the five trial means with equal weights. Compute the half-range as half the difference between the largest and smallest trial means.
4. Divide mean force by dynamic pressure times the relevant projected area. The saved workbook provides density, speed, projected areas and the theoretical coefficients. The script checks the reconstructed means, half-ranges, and both measured coefficients against the workbook.

## Outputs

- [Signed readings and inclusion flags](../data/raw/readings.csv), [trial means](../data/processed/trials.csv) and [angle summary](../data/grid-fin-results.csv)
- [Drag force](../assets/drag-vs-angle.png), [model comparison](../assets/results/model-comparison.png) and [trial repeatability](../assets/results/repeatability.png)

The model curve uses the predictions archived in column T. The CAD projections and the porous-plate model solution are inputs to this analysis. [Method and limitations](../docs/experiment.md)
