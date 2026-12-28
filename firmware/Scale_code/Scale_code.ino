#include <Q2HX711.h>              // Electronoobs HX711 library

// HX711 pins
const byte HX711_DOUT = 5;
const byte HX711_SCK  = 4;
Q2HX711 hx711(HX711_DOUT, HX711_SCK);

// Buttons
const int TARE_BTN = 8;
const int MODE_BTN = 11;

// Calibration mass in grams
const float CAL_MASS = 99.55;

// Number of samples to average
const int AVG_SAMPLES = 10;

// State for tare & mode
volatile bool tare_pushed = false;
volatile bool mode_pushed = false;
float tara = 0.0;
int mode = 0;         // 0 = g, 1 = ml, 2 = oz
const float OZ_PER_G = 0.035274;

// Calibration raw values
long x0 = 0, x1 = 0;

// Wait for any Serial key, then flush buffer
void waitForKey() {
  while (!Serial.available()) {
    delay(10);
  }
  while (Serial.available()) {
    Serial.read();
  }
}

void setup() {
  Serial.begin(9600);

  // Buttons as inputs with pull-ups
  pinMode(TARE_BTN, INPUT_PULLUP);
  pinMode(MODE_BTN, INPUT_PULLUP);

  // Enable pin-change interrupts on PB0 (D8) & PB3 (D11)
  PCICR  |= (1 << PCIE0);
  PCMSK0 |= (1 << PCINT0) | (1 << PCINT3);

  delay(500);  // allow HX711 to settle

  // --- STEP 1: ZERO-SCALE (x0) ---
  Serial.println();
  Serial.println(F("=== STEP 1: ZERO SCALE ==="));
  Serial.println(F("  Ensure the scale is empty."));
  Serial.println(F("  Press any key to capture zero."));
  waitForKey();

  x0 = 0;
  for (int i = 0; i < AVG_SAMPLES; i++) {
    x0 += hx711.read();
    delay(10);
  }
  x0 /= AVG_SAMPLES;
  Serial.print(F(" x0 = ")); Serial.println(x0);

  // --- STEP 2: PLACE 100 g MASS (x1) ---
  Serial.println();
  Serial.println(F("=== STEP 2: ADD 100 g MASS ==="));
  Serial.println(F("  Place the 100 g weight on the scale."));
  Serial.println(F("  Press any key to capture span."));
  waitForKey();

  x1 = 0;
  for (int i = 0; i < AVG_SAMPLES; i++) {
    x1 += hx711.read();
    delay(10);
  }
  x1 /= AVG_SAMPLES;
  long delta = x1 - x0;
  Serial.print(F(" x1 = ")); Serial.println(x1);
  Serial.print(F(" Δ  = ")); Serial.println(delta);

  // Guard: ensure we got a real step
  if (delta == 0) {
    Serial.println(F("ERROR: Δ = 0. Calibration failed!"));
    Serial.println(F("Check wiring and weight placement."));
    while (true) { delay(1000); }
  }

  // --- STEP 3: REMOVE MASS & AUTO-TARE ---
  Serial.println();
  Serial.println(F("=== STEP 3: REMOVE MASS ==="));
  Serial.println(F("  Remove the 100 g weight."));
  Serial.println(F("  Press any key to finish calibration."));
  waitForKey();

  tara = 0.0;
  Serial.println(F("Auto-tare set to 0"));
  Serial.println(F("=== CALIBRATION COMPLETE ==="));
  Serial.println();
}

void loop() {
  // Read & average
  long sum = 0;
  for (int i = 0; i < AVG_SAMPLES; i++) {
    sum += hx711.read();
  }
  long reading = sum / AVG_SAMPLES;

  // Compute mass by linear interpolation
  float ratio = float(reading - x0) / float(x1 - x0);
  float mass  = CAL_MASS * ratio;

  // Handle TARE button
  if (tare_pushed) {
    tara = mass;
    tare_pushed = false;
    Serial.print(F("[TARE] at "));
    Serial.print(tara, 1);
    Serial.println(F(" g"));
  }

  // Handle MODE button
  if (mode_pushed) {
    mode = (mode + 1) % 3;
    mode_pushed = false;
    Serial.print(F("[MODE] → "));
    Serial.println(mode == 0 ? "g" : mode == 1 ? "ml" : "oz");
  }

  // Compute display value
  float disp = mass - tara;
  if (mode == 0) {
    Serial.print(disp, 1); Serial.println(" g");
  } else if (mode == 1) {
    Serial.print(disp, 1); Serial.println(" ml");
  } else {
    Serial.print(disp * OZ_PER_G, 2); Serial.println(" oz");
  }

  delay(200);
}

// ISR for pin-change on PB0 (D8) and PB3 (D11)
ISR(PCINT0_vect) {
  if (!(PINB & _BV(PB0))) tare_pushed = true;   // D8
  if (!(PINB & _BV(PB3))) mode_pushed = true;   // D11
}