const int TRIG_PIN = 27;
const int ECHO_PIN = 26;
const unsigned long JUMLAH = 500;
const unsigned long INTERVAL_MS = 100;

void setup() {
  Serial.begin(115200);
  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);
  Serial.println("Ketik huruf apa saja lalu Enter untuk mulai merekam 500 bacaan");
}

void loop() {
  if (!Serial.available()) return;
  while (Serial.available()) Serial.read();

  Serial.println("n,waktu_ms,jarak_cm");
  unsigned long t0 = millis();

  for (unsigned long n = 1; n <= JUMLAH; n++) {
    // tunggu sampai jadwal sampel ke-n: t0 + (n-1) x 100 ms
    unsigned long jadwal = t0 + (n - 1) * INTERVAL_MS;
    while ((long)(millis() - jadwal) < 0) { }

    unsigned long waktu = millis() - t0;

    digitalWrite(TRIG_PIN, LOW);
    delayMicroseconds(2);
    digitalWrite(TRIG_PIN, HIGH);
    delayMicroseconds(10);
    digitalWrite(TRIG_PIN, LOW);

    long durasi = pulseIn(ECHO_PIN, HIGH, 30000);
    float jarak_cm = durasi / 57.13;

    Serial.print(n);
    Serial.print(",");
    Serial.print(waktu);
    Serial.print(",");
    Serial.println(jarak_cm, 2);
  }

  Serial.println("selesai, total 500 bacaan");
  Serial.println("Ketik huruf apa saja lalu Enter untuk merekam lagi");
}