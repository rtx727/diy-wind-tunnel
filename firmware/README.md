# Arduino load-cell readout

I recorded the Arduino IDE Serial Monitor output in Excel and subtracted the empty-bracket reading during processing. The saved gram values already include that correction. All 1,557 entries in the [original workbook](../data/Wind%20tunnel%20data.xlsx) include two decimal places in grams, for example `-9.94 g`. The number of digits on screen does not establish the accuracy of the force measurement.

## Which sketch is here?

The [archived sketch](Scale_code/Scale_code.ino) documents the HX711 interface and calibration. It prints grams to **one decimal place** and includes tare and unit buttons. The [essay](../research/physics-extended-essay.pdf) describes a simplified version with the controls removed. The exact revision that produced the two-decimal readings remains unconfirmed. To reproduce the published calculations, start with the [recorded readings](../analysis/README.md).

## Running the archived sketch

1. Open `Scale_code/Scale_code.ino` in the Arduino IDE. Select Arduino Uno and install the [Queuetue Q2HX711 library](https://github.com/queuetue/Q2-HX711-Arduino-Library). The button interrupts use the ATmega328P registers on the Uno R3.
2. Follow the [rig wiring table](../docs/instrumentation.md). The HX711 uses D5 for data and D4 for clock. Optional buttons connect D8 (tare) and D11 (units) to ground using the internal pull-ups.
3. Set `CAL_MASS` to the measured mass of the reference in grams before uploading. The archived value is 99.55 g. The prompts round the label to 100 g.
4. Open Serial Monitor at **9600 baud**. Send a character at each prompt to capture the unloaded reading, capture the span with the reference in place, then confirm removal of the mass. Check the unloaded reading again.

Each displayed value averages ten raw samples. The sketch scales the change from zero by the measured span. A zero span stops calibration. For a new test, save the sketch revision and the empty-bracket readings alongside the loaded readings.

## Credit

I adapted the [Electronoobs precision scale example](https://electronoobs.com/eng_arduino_tut115_code1.php) for this project. The HX711 library is a separate dependency. The terms for redistributing the adapted example remain unverified.
