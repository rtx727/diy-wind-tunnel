# DIY wind tunnel and grid-fin drag testing

![Board: Arduino Uno](https://img.shields.io/badge/Board-Arduino_Uno-00979D)
![Firmware: C++](https://img.shields.io/badge/Firmware-C%2B%2B-00599C)
![CAD: Onshape](https://img.shields.io/badge/CAD-Onshape-1B5FAA)
![ADC: HX711](https://img.shields.io/badge/ADC-HX711-E07800)
![Analysis: Python](https://img.shields.io/badge/Analysis-Python-3776AB)

I designed and built a three-section wind tunnel to measure drag on a 1:15-scale Falcon 9–style grid fin. Of the nine angles I tested at 7.5 m/s, **50° produced the highest mean drag at 0.179 N**.

**Solo IB Physics project** · 3 weeks of fabrication · 1 week of calibration and testing

[Build photos](docs/build.md) · [CAD and STEP model](cad/README.md) · [Test results](docs/experiment.md) · [Reproduce the analysis](analysis/README.md) · [Physics Extended Essay](research/physics-extended-essay.pdf)

![Hand-built tunnel on a lab bench. Air enters the ribbed contraction on the left, passes through the windowed test section and exits at the fan on the right.](assets/wind-tunnel.jpg)

## From Onshape to the workbench

**Inlet.** I drew the tunnel from scratch in Onshape. Cutting a smooth fifth-degree curve into straight boards by hand was impractical, so I used [spreadsheet coordinates](docs/mechanical-design.md) to position wooden ribs and bent a Dollarama poster over them. The ribs set the curve and the poster formed the airflow surface.

**Test section.** I built a 600 × 200 × 200 mm passage with a window reclaimed from a retired 3D printer. The tunnel came apart for storage, but the hand-cut joints leaked. I sealed the seams with duct tape. Budget, filament and print time ruled out the inlet honeycomb I had designed.

**Instrumentation.** I adapted and printed [Jacob Blomdahl’s grid-fin model](cad/README.md#test-specimen) in PLA. A screw locked the fin at each angle. A 1 kg load cell, HX711 and Arduino Uno measured the load. During pre-run checks I traced a wiring fault to the sensor connections and re-soldered them.

[Parts and materials](docs/parts-list.md) · [Wiring and calibration](docs/instrumentation.md) · [Arduino sketch](firmware/README.md)

## What the tests showed

![Mean drag rises from 0.096 N at 0° to 0.179 N at 50°, then falls to 0.168 N at 60°.](assets/drag-vs-angle.png)

From **50° to 60°**, drag fell by 6% while the projected outline area fell by 17%. Because the area shrank faster than the force, the drag coefficient rose from **1.09 to 1.23**. The [experiment notes](docs/experiment.md) compare all nine angles with a porous-plate model.

I checked the rig against [reference drag coefficients](docs/validation.md) for a plate, a cylinder and a ping-pong ball. The measured values were 91.5%, 94.7% and 93.1% of their respective references.

## Working with the data

I started five fresh recordings at each angle with the fin locked in place. The [original workbooks](data/README.md) preserve 1,557 readings across those 45 recordings, with empty-bracket drag already subtracted. The [Python analysis](analysis/README.md) checks the 1,555 retained samples against the processed workbook and regenerates the plots and [nine-angle summary](data/grid-fin-results.csv). My [calculation notes](docs/technical-errata.md) cover the two unused readings, the spread between recordings and the reference values I used.
