# Parts and materials

I built the tunnel with spare wood, a poster and a window from a retired 3D printer. My school’s Plant Operations team lent me the fan, and I already had the electronics. The [from-scratch budget](budget.md) estimates what it would cost to buy the materials and tools.

## Tunnel

| Part or material | Quantity or size | How I used it |
| --- | --- | --- |
| Hand-cut wood panels | Enough for a 600 × 200 × 200 mm test section and a diffuser | Built the straight test passage and the expanding duct leading to the fan. |
| Wood strips, frames and support blocks | Cut to fit | Positioned the inlet ribs using [points from the contraction profile](mechanical-design.md) and supported the tunnel on the bench. |
| Black Dollarama poster | 1 inlet skin | Bent the poster over the ribs to form a continuous curve. |
| Reclaimed acrylic | 1 window | Fitted a clear panel so I could see the fin with the test section closed. |
| Duct tape | As needed | Sealed gaps along the inside seams and between sections. |
| Metal straps, window hardware and fasteners | As needed | Secured the panels and the window. |
| Three-bladed industrial fan | 1, nominally 18 inches | Pulled air through the tunnel from the diffuser end. |

I cut the wood to suit the stock I had. I didn’t record the wood grade, individual cut lengths, sheet thicknesses, hardware sizes or fan model. The [CAD dimensions](../cad/README.md) give the overall layout.

## Test specimen, electronics and tools

The quantities include spares. I mounted one fin and used one load cell and one HX711 at a time.

| Part or tool | Quantity or size | Use |
| --- | --- | --- |
| Arduino Uno | 1 | Read the HX711 and sent measurements to the laptop over USB. |
| HX711 breakout board and 1 kg load cell | 2 of each, including a spare pair | The load cell sensed the force on the bracket and the HX711 digitized its signal. |
| Male-to-male jumper wires | 8 | Connected the HX711 to the Arduino. |
| USB-A to USB-B cable and USB-A to USB-C adapter | 1 each | Connected the Arduino to the laptop. |
| Small 90° metal brackets, screws and nuts | 10 brackets and 10 screw-and-nut sets | Supported the load cell and held interchangeable test objects. |
| PLA grid fin | 2 at 1:15 scale with 1.2 mm walls | Adapted from [Jacob Blomdahl’s model](../cad/README.md#test-specimen) for the drag tests. |
| PLA filament and MakerBot Sketch printer | 1 kg spool on hand and 1 printer | Printed the fins vertically. |
| Anemometer and angle locator | 1 each, locator rated ±0.5° | Checked airspeed and set the fin angle before tightening the locking screw. |
| Reference mass and bench scale | 1 each, nominal 100 g mass and ±0.1 g scale | Calibrated the load cell. |
| Plate, cylindrical tube and ping-pong ball | 1 each | Checked measured drag coefficients against reference values. |
| Screwdrivers, hex keys, laptop and Arduino IDE | 1 set or unit each | Assembled the rig and logged readings from the Serial Monitor. |

[Build photos](build.md) · [Wiring and calibration](instrumentation.md) · [Rig checks](validation.md)
