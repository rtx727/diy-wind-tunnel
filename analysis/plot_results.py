"""Rebuild the grid-fin results and figures from the archived Excel files."""
import csv
import re
from collections import defaultdict
from math import isclose
from pathlib import Path
from statistics import mean

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
ASSETS = ROOT / "assets"
NAVY, TEAL, ORANGE = "#153449", "#00766e", "#b54c18"


def check(actual, expected, location):
    if not isclose(actual, expected, rel_tol=1e-8, abs_tol=1e-10):
        raise ValueError(f"{location}: calculated {actual}, archived {expected}")


def extract_measurements():
    """Preserve original signs and map each sample to the archived analysis."""
    raw = load_workbook(DATA / "Wind tunnel data.xlsx", data_only=True).active
    grams = load_workbook(DATA / "Wind tunnel data_kg.xlsx", data_only=True).active
    processed = load_workbook(DATA / "GF Wind tunnel processed.xlsx", data_only=True).active
    records = []
    trials = defaultdict(list)
    angle = None
    for row in raw.iter_rows(min_row=10, max_col=5):
        heading = re.match(r"^(\d+)\s*degrees", str(row[0].value), re.I)
        if heading:
            angle = int(heading.group(1))
            continue
        if row[0].value == "Wind speed m/s Initial":
            break
        if row[0].value == "Trial 1":
            continue
        for cell in row:
            if cell.value is None:
                continue
            reading = float(cell.value.removesuffix(" g"))
            check(abs(reading), grams[cell.coordinate].value, cell.coordinate)
            # Sample blocks in the processed sheet start six rows lower.
            archived = processed.cell(cell.row + 6, cell.column).value
            included = archived is not None
            records.append((angle, cell.column, cell.coordinate, reading, int(included)))
            if included:
                # Three significant figures reproduce the archived per-sample values.
                force = float(f"{abs(reading) * 9.81 / 1000:.3g}")
                check(force, archived, cell.coordinate)
                trials[angle, cell.column].append(force)

    if len(records) != 1557 or sum(map(len, trials.values())) != 1555:
        raise ValueError("Sample counts differ from the archived experiment.")
    return records, trials, processed


def summarize(trials, sheet):
    pressure = sheet["A14"].value * sheet["B14"].value ** 2 / 2
    rows = []
    trial_rows = []
    for index in range(3, 12):
        angle = sheet[f"A{index}"].value
        averages = []
        for trial in range(1, 6):
            samples = trials[angle, trial]
            value = mean(samples)
            check(value, sheet.cell(index, trial + 1).value, f"{angle}°, trial {trial}")
            averages.append(value)
            trial_rows.append((angle, trial, len(samples), value))
        drag = mean(averages)
        half_range = (max(averages) - min(averages)) / 2
        solid = sheet[f"I{index}"].value
        gross = sheet[f"L{index}"].value
        cd_solid = drag / (pressure * solid)
        cd_gross = drag / (pressure * gross)
        for column, value in zip("GHJM", (drag, half_range, cd_solid, cd_gross)):
            check(value, sheet[f"{column}{index}"].value, f"{column}{index}")
        rows.append((angle, drag, solid, cd_solid, gross, cd_gross, sheet[f"T{index}"].value))
    return rows, trial_rows


def write_csv(path, header, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(header.split())
        for row in rows:
            writer.writerow([f"{v:.9g}" if isinstance(v, float) else v for v in row])


def plot_frame(title, subtitle, ylabel, angles):
    fig, ax = plt.subplots(figsize=(10, 5.4))
    fig.subplots_adjust(left=.105, right=.96, top=.78, bottom=.17)
    fig.text(.05, .90, title, weight="bold", fontsize=19, color=NAVY)
    fig.text(.05, .835, subtitle, fontsize=11, color="#465e6d")
    ax.grid(axis="y", color="#d9e4e8")
    ax.set_axisbelow(True)
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0, colors=NAVY, pad=8)
    ax.set_xticks(angles)
    ax.set_xlabel("Angle of attack (°)", labelpad=11, color=NAVY)
    ax.set_ylabel(ylabel, labelpad=10, color=NAVY)
    return fig, ax


def save(fig, destination):
    destination.parent.mkdir(exist_ok=True, parents=True)
    fig.savefig(destination, dpi=160)
    plt.close(fig)


def make_figures(rows, trial_rows):
    angles, forces, _, _, _, gross_cd, model_cd = zip(*rows)
    fig, ax = plot_frame("Grid-fin drag at 7.5 m/s",
                         "Dots show the mean of five trials. Lines connect the nine tested angles.",
                         "Mean drag (N)", angles)
    ax.plot(angles, forces, "o-", color=TEAL, linewidth=2.6, markersize=7)
    peak = max(rows, key=lambda row: row[1])
    ax.annotate(f"{peak[1]:.3f} N at {peak[0]}°", (peak[0], peak[1]),
                xytext=(0, 13), textcoords="offset points", ha="center",
                color=TEAL, weight="bold", fontsize=12)
    ax.set_ylim(.08, .195)
    save(fig, ASSETS / "drag-vs-angle.png")

    fig, ax = plot_frame("Measured and predicted drag coefficients",
                         "Both series use the projected outline area at each angle, including the openings.",
                         "Gross-area drag coefficient", angles)
    ax.plot(angles, gross_cd, "o-", color=TEAL, lw=2.5, label="Calculated from measurements")
    ax.plot(angles, model_cd, "s--", color=ORANGE, lw=2, label="Steiros–Hultmark model")
    ax.legend(loc="lower right", frameon=False)
    ax.set_ylim(.32, 1.45)
    save(fig, ASSETS / "results/model-comparison.png")

    fig, ax = plot_frame("How much did the trials vary?",
                         "Each dot is a trial mean minus its angle mean. Vertical bars span the lowest to highest trial.",
                         "Deviation from angle mean (mN)", angles)
    ax.axhline(0, color=NAVY, lw=1)
    for angle, average in zip(angles, forces):
        offsets = [1000 * (value - average) for a, _, _, value in trial_rows if a == angle]
        ax.vlines(angle, min(offsets), max(offsets), color=NAVY, linewidth=2)
        # Spread markers slightly across each angle to reveal coincident trials.
        ax.scatter([angle + (i-2)*.46 for i in range(5)], offsets,
                   s=44, c=TEAL, edgecolors="white", linewidths=.7, zorder=3)
    ax.set_ylim(-2.35, 2.35)
    save(fig, ASSETS / "results/repeatability.png")


if __name__ == "__main__":
    records, trials, processed = extract_measurements()
    rows, trial_rows = summarize(trials, processed)
    write_csv(DATA / "raw/readings.csv", "angle_deg trial source_cell signed_g included", records)
    write_csv(DATA / "processed/trials.csv", "angle_deg trial sample_count mean_drag_n", trial_rows)
    write_csv(DATA / "grid-fin-results.csv",
              "angle_deg mean_drag_n net_solid_projected_area_m2 cd_net_solid_area "
              "gross_projected_area_m2 cd_gross_area predicted_cd_gross_area", rows)
    make_figures(rows, trial_rows)
    print(f"Checked {len(records)} readings, {len(trials)} trials and {len(rows)} angles.")
