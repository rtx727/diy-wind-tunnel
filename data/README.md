# Experiment data

Start with the [nine-angle summary](grid-fin-results.csv). The [Python analysis](../analysis/README.md) reconstructs the results from the original workbooks and checks each trial.

| File | What a row represents |
| --- | --- |
| [Raw readings](raw/readings.csv) | One signed, bracket-corrected mass-equivalent reading in grams, with its source cell, angle, trial and inclusion flag |
| [Trial means](processed/trials.csv) | One trial, its sample count and its mean force in newtons |
| [Angle summary](grid-fin-results.csv) | One angle, mean force, projected areas, two calculated coefficients and the model prediction |

## Reading the records

“Raw” means the earliest saved readings. I logged the Serial Monitor output to two decimal places in grams and subtracted the empty-bracket reading during processing. **The stored gram values already include the correction.** The separate baseline is unavailable. The analysis takes the stored values as its starting point.

Each trial column represents a fresh recording with the fin locked at the same angle. The fan and Arduino stayed on between recordings. See [how I collected the measurements](../docs/experiment.md).

The original sheet has **1,557** readings. The processed workbook uses **1,555** across **45 trials**. Two additional readings at 20° in trial 5 occupy cells E121 and E122 of the original. They have no corresponding force entry, so the export marks them with `included=0`. The reason for their exclusion is undocumented.

Four readings have positive signs in the original, at A49, E66, A86 and D165. The intermediate sheet uses the magnitude of every reading. A raw value of −10.00 g therefore becomes 10.00 g, then 0.0981 N. The [experiment notes](../docs/experiment.md) give the full calculation.

## Original Excel records

| Workbook | Role and units |
| --- | --- |
| [Recorded readings](Wind%20tunnel%20data.xlsx) | Bracket-corrected signed text values ending in `g`. The analysis parses the trial columns directly because the row averages can return zero for text inputs. |
| [Magnitude conversion](Wind%20tunnel%20data_kg.xlsx) | The `_kg` filename is historical. Every magnitude matches the original value in **grams**. |
| [Processed data](GF%20Wind%20tunnel%20processed.xlsx) | Per-sample forces in N, means, areas in m², model inputs and validation checks |

In the processed sheet, rows 3–11 contain angles (A), trial means (B–F), overall means (G), half-ranges (H), solid and gross projected areas (I and L), measured coefficients (J and M) and model predictions (T). See [technical notes and corrections](../docs/technical-errata.md) for issues affecting interpretation.
