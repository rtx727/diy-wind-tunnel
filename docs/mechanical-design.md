# Designing a contraction I could build

I needed a smooth transition from a large intake to a 200 mm square test passage. Cutting that profile into ordinary boards with the tools I had would have been difficult. I used the Onshape model to establish the shape, a spreadsheet to locate the ribs, and flexible poster material to form the surface between them.

![Cross-section through the inlet in the Onshape concept](../assets/cad/inlet-section.png)

## From coordinates to wood

The [full-precision profile](../cad/s_curve_contraction_profile.csv) has 121 stations spaced 5 mm apart. For a quick lookup, use the [three-significant-figure table](../cad/s_curve_contraction_profile_3sf.csv). Use the full precision for CAD because rounding can give adjacent stations the same height near the ends. The table starts at the narrow end and runs upstream to the mouth. At each station it gives the upper and lower wall positions relative to the centreline. The sheet describes a **490 mm opening** at the mouth. The STEP model measures **500 mm across the outside** there.

All 121 pairs of coordinates match this fifth-degree profile, with distances in millimetres. Let $t=x/600$.

$$y_{upper}=100+145(10t^3-15t^4+6t^5),\qquad y_{lower}=-y_{upper}$$

The profile has zero slope and zero curvature at both ends. It gives a gradual transition into the straight section. The table below samples the target curve at 100 mm intervals. Each column is rounded independently to 0.1 mm.

| Distance from throat (mm) | Half-opening (mm) | Full opening (mm) |
| ---: | ---: | ---: |
| 0 | 100.0 | 200.0 |
| 100 | 105.1 | 210.3 |
| 200 | 130.4 | 260.9 |
| 300 | 172.5 | 345.0 |
| 400 | 214.6 | 429.1 |
| 500 | 239.9 | 479.7 |
| 600 | 245.0 | 490.0 |

I used the coordinate table to set the height of the supports at selected locations. The poster bent between those supports, so the finished surface approximated the design curve.

## Design decisions

| Constraint | Choice | Consequence |
| --- | --- | --- |
| Limited storage | Three detachable sections with taped seams | Easy to take apart, with extra joints to align and seal |
| Curved intake and basic woodworking tools | Rib-supported poster skin | The rib positions and flexibility of the sheet determined the finished shape |
| Need to see the model | Reclaimed acrylic from a retired 3D printer | Allowed visual checks with the panel closed |
| Budget, filament and printer time | Omit the planned honeycomb | The tunnel ran without a dedicated inlet flow straightener |
| One measurement axis | Single load cell with a bracket | The experiment measured drag only |

## Flow conditioning

I designed a honeycomb to reduce disturbances entering the contraction. Printing enough cells for the inlet exceeded the available filament, budget and printer time. The [test results](experiment.md) therefore describe the open inlet. With no comparison run using the honeycomb, its effect on this tunnel remains unmeasured.

[CAD files](../cad/README.md) · [Construction photos](build.md) · [Materials](parts-list.md)
