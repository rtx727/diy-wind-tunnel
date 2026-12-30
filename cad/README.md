# Wind tunnel CAD

[Download the STEP model](wind-tunnel-part-studio.step) · [Open the native Onshape document](https://cad.onshape.com/documents/6b4c6bcb7bf2449b27bb3870/w/bb4bd36c4193b2d6eacebb64/e/0a67babf0f5e586fa8c3c1ed)

Use the [full-precision inlet profile](s_curve_contraction_profile.csv) for CAD and interpolation. The [rounded CSV](s_curve_contraction_profile_3sf.csv) shows the same 121 stations at 5 mm intervals, with up to three significant figures in metres and millimetres.

I designed the tunnel in Onshape from scratch. I used CAD to set the layout and draw the inlet profile. The hand-built tunnel followed those targets as closely as the available materials allowed. The [construction notes](../docs/build.md) show the physical build.

![Isometric line drawing from the two bodies exported from Onshape](../assets/cad/tunnel-isometric.png)

## Dimensions and files

The STEP AP242 file contains the two bodies from Part Studio 1. The views here were generated directly from this export. The native document may require Onshape sign-in.

![Longitudinal section with a 600 mm inlet, 600 mm test section and 1,250 mm diffuser](../assets/cad/tunnel-section.png)

| Dimension | Value | Basis |
| --- | ---: | --- |
| Overall length | 2,450 mm | CAD envelope, excluding fan |
| Inlet mouth | 500 × 500 mm outside | CAD envelope |
| Inlet length | 600 mm | Profile coordinate range |
| Test section | 600 × 200 × 200 mm | As built (length × width × height) |
| Diffuser length | 1,250 mm | CAD model |

The [inlet design notes](../docs/mechanical-design.md) explain how the spreadsheet coordinates relate to the wooden ribs. The fan, instrumentation and printed fin appear in the [build photos](../docs/build.md).

## Test specimen

I scaled [Jacob Blomdahl’s Falcon 9 grid-fin model](https://grabcad.com/library/spacex-falcon-9-grid-fin-1) to 1:15 and printed it vertically in PLA on a MakerBot Sketch. The fin measured 100 mm high by 73.3 mm wide with 1.2 mm walls. For [each of the nine test angles](../docs/experiment.md), I used Onshape to measure the projected area of the whole outline and the area of the solid material inside it.
