# Measuring drag with a load cell

![The fin behind the acrylic window and the external load cell, amplifier and Arduino](../assets/load-cell-rig.jpg)

The blue grid fin loads a right-angle bracket attached to the 1 kg load cell. The HX711 converts the bridge signal to a digital reading. An Arduino Uno sends mass-equivalent values to a laptop over USB. I recorded the Serial Monitor output in Excel in grams to two decimal places. The [firmware notes](../firmware/README.md) explain how the archived code differs from the test record.

## Holding the fin at a known angle

I started with the face perpendicular to the airflow (0°). I used an angle locator to set each position and tightened a screw to lock the fin. The locator had a stated uncertainty of ±0.5°. An indexed mount would make it easier to return to a previous setting and check for movement as the screw tightens.

## Signal path and wiring

```mermaid
flowchart LR
  fin["Grid fin"] --> bracket["90° bracket"] --> cell["1 kg load cell"]
  cell -->|Bridge signal| adc["HX711"]
  adc -->|DT to D5| uno["Arduino Uno"]
  uno -->|D4 to SCK| adc
  uno -->|USB| computer["Serial Monitor"]
```

| From | To | Function |
| --- | --- | --- |
| Uno 5V and GND | HX711 VCC and GND | Module supply |
| HX711 DT | Uno D5 | Data |
| Uno D4 | HX711 SCK | Clock |
| Green and white leads | HX711 E+ and E− | Bridge excitation |
| Black and red leads | HX711 A− and A+ | Bridge signal |

The lead colours above refer to this particular load cell, as recorded on page 9 of the [essay](../research/physics-extended-essay.pdf). During pre-run checks, I found that the HX711 and load-cell pins were connected incorrectly. I re-soldered them before testing.

## Calibration and fixture drag

I recorded the unloaded sensor output, then applied a nominal 100 g reference mass to establish the scale. I checked that the reading returned to zero after removing the mass. The [archived sketch](../firmware/README.md) uses 99.55 g for the span calculation.

With the fan running and the window closed, I recorded the force acting on the empty bracket. I subtracted that background before saving the gram values used in the analysis. The [analysis script](../analysis/plot_results.py) uses those values directly. Subtracting the bracket contribution again would double-count the correction. A repeat experiment should save both the empty-fixture and loaded readings for each run.

[Results](experiment.md) · [Validation checks](validation.md)
