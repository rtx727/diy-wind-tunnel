# Building the wind tunnel

I built the tunnel on my own over about three weeks, then spent a week calibrating the rig and testing the fin. The tunnel needed to fit on a lab bench and come apart for storage. I designed three detachable sections and built them with hand-cut wood, a flexible inlet skin and a reclaimed window. Air travels left to right in the photo.

![Completed open-circuit tunnel with framed inlet, test section, diffuser and downstream fan](../assets/wind-tunnel.jpg)

## Materials and cost

I used spare wood boards and framing, reclaimed the window from a retired 3D printer and borrowed the 18-inch fan from my high school’s Plant Operations team. The electronics were already on hand.

The [from-scratch budget](budget.md) estimates **C$437** for materials, electronics and measuring equipment, or **C$1,056** including workshop tools and supplies. Both estimates assume access to a computer and a 3D printer and exclude tax and shipping.

## Forming the inlet

A fifth-degree contraction profile is easy to draw in CAD and difficult to cut cleanly out of straight boards by hand. I used a [spreadsheet of profile points](../cad/s_curve_contraction_profile.csv) to set the supports along the intake. Bending a black Dollarama poster over the wooden ribs gave me a continuous curved skin. The final shape depended on the rib placement and the way the sheet bent between supports.

![Concept section with inlet, central test passage and downstream diffuser](../assets/cad/tunnel-section.png)

## Building the test section

I used wood panels to make a 600 × 200 × 200 mm rectangular test section. I recovered an acrylic panel from a retired 3D printer for the window. With the panel closed, I could see the grid fin and its mount during a run. The measurement assembly sat on a wooden pad alongside the window.

![Blue printed grid fin inside the tunnel with the load cell, HX711 and Arduino outside the clear panel](../assets/load-cell-rig.jpg)

I printed the fin vertically in PLA on a MakerBot Sketch. The 1:15 model was 100 mm high and 73.3 mm wide with 1.2 mm walls. I set the fin angle with an angle locator and tightened a screw to lock it in place. A right-angle bracket transferred the load to the 1 kg load cell. An HX711 module and Arduino Uno sent readings to the laptop over USB.

## Connecting the diffuser and fan

A wooden diffuser linked the test section to an 18-inch, three-bladed industrial fan. The fan pulled air through the tunnel. I sealed the fan connection for testing. I measured 7.5 m/s at both ends of the test section. During runs I observed speeds from 7.4 to 7.6 m/s.

## Troubleshooting and design compromises

| Problem | What I changed | What I learned |
| --- | --- | --- |
| The hand-cut sections leaked at the joints. | I used duct tape inside the tunnel and across seams to reduce leakage. | Tape could seal gaps, but the sections could still sit at slightly different heights. |
| Pre-run checks revealed a wiring fault between the load cell and HX711. | I corrected the pin assignments and re-soldered the connections before collecting data. | Wire colours depend on the sensor. I recorded the [pin assignments](instrumentation.md) for this rig. |
| A printed honeycomb exceeded the budget, available filament and print time. | I ran the tunnel without it. | The test did not quantify turbulence intensity. |

For a second build, I would add locating features at the joints and an indexed angle mount. I would also remove filament strings from the printed grid cells and check the velocity at multiple positions across the passage before and after installing a straightener.

[Mechanical design](mechanical-design.md) · [Parts list](parts-list.md) · [Validation](validation.md)
