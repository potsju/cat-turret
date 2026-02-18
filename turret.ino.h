#include <Servo.h>

Servo pan;
Servo tilt;

void setup() {
    Serial.begin(9600);
    pan.attach(9);
    tilt.attach(10);
    pan.write(90);
    tilt.write(90);
}

void loop() {
    if (Serial.available()) {
        String data = Serial.readStringUntil('\n');
        int commaIndex = data.indexOf(',');
        if (commaIndex != -1) {
            int p = data.substring(0, commaIndex).toInt();
            int t = data.substring(commaIndex + 1).toInt();
            pan.write(p);
            tilt.write(t);
        }
    }
}