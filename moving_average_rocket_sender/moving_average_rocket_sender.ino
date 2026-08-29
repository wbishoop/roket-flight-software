#include <SPI.h>
#include <LoRa.h>
#include <Adafruit_BMP085.h>
#include <Adafruit_MPU6050.h>
#include <Adafruit_Sensor.h>
#include <Wire.h>
#include <RH_RF95.h>
#include <TinyGPSPlus.h>
#include <SoftwareSerial.h>

// GPS ve LoRa için gerekli sabitler
static const int RXPin = 0, TXPin = 1;
static const uint32_t GPSBaud = 9600;
#define RFM95_CS 10
#define RFM95_RST 9
#define RFM95_INT 3
#define RF95_FREQ 433.0
int dataLength = 16;
TinyGPSPlus gps;
SoftwareSerial ss(RXPin, TXPin);
RH_RF95 rf95(RFM95_CS, RFM95_INT);
Adafruit_MPU6050 mpu;
Adafruit_BMP085 bmp;

int ldrValue;
int ldrPin = A0;
double sendedPacket[16];  // float yerine double kullanılıyor

// Basınçtan gelen irtifa verisi için pencere
const int windowSize = 50;
float altitudeWindow[windowSize];
int windowIndex = 0;
bool windowFull = false;

// Hareketli ortalama hesaplama fonksiyonu
float movingAverage(float *window, int size, bool full) {
  float sum = 0.0;
  int count = full ? size : windowIndex; // Eğer pencere dolu değilse windowIndex kullanılır
  for (int i = 0; i < count; i++) {
    sum += window[i];
  }
  return sum / count;
}

void doubleArrayToBytes(double* doubleArray, uint8_t* byteArray, size_t length) {
  for (size_t i = 0; i < length; i++) {
    memcpy(&byteArray[i * sizeof(double)], &doubleArray[i], sizeof(double));
  }
}

void setup() {
  Serial.begin(115200);
  ss.begin(GPSBaud);

  pinMode(7, OUTPUT);

  // LoRa modülü başlatma
  pinMode(RFM95_RST, OUTPUT);
  digitalWrite(RFM95_RST, HIGH);
  digitalWrite(RFM95_RST, LOW);
  delay(10);
  digitalWrite(RFM95_RST, HIGH);
  delay(10);

  if (!rf95.init()) {
    Serial.println("LoRa initialization failed.");
    while (1);
  }

  if (!rf95.setFrequency(RF95_FREQ)) {
    Serial.println("Setting frequency failed.");
    while (1);
  }
  rf95.setTxPower(23, false);
  rf95.setThisAddress(1); 

  // Sensörleri başlatma
  bmp.begin();

  mpu.begin();
}

void loop() {
  // LDR ve MPU6050 verilerini al
  ldrValue = analogRead(ldrPin);
  sensors_event_t a, g, temp;
  mpu.getEvent(&a, &g, &temp);
  
  // Basınç sensöründen irtifa verisini al ve hareketli ortalama penceresine ekle
  altitudeWindow[windowIndex] = bmp.readAltitude(101500); // Basınçtan alınan irtifa
  float avgAltitude = movingAverage(altitudeWindow, windowSize, windowFull);
  sendedPacket[0] = avgAltitude; // Hareketli ortalama ile basınçtan gelen irtifa

  windowIndex++;
  if (windowIndex >= windowSize) {
    windowIndex = 0;
    windowFull = true;  // Pencere dolduğunda işaretleyelim
  }

  // GPS verilerini al ve ilgili sendedPacket indexlerine ata
  if (gps.location.isValid()) {
    sendedPacket[2] = gps.location.lat();  // Enlem
    sendedPacket[3] = gps.location.lng();  // Boylam
  }

  if (gps.altitude.isValid()) {
    sendedPacket[1] = gps.altitude.meters();  // GPS'ten gelen irtifa
  }

  // MPU6050 verilerini sendedPacket dizisine ekle
  sendedPacket[7] = g.gyro.x;
  sendedPacket[8] = g.gyro.y;
  sendedPacket[9] = g.gyro.z;
  sendedPacket[10] = a.acceleration.z; // Gerçek x
  sendedPacket[11] = a.acceleration.y;
  sendedPacket[12] = a.acceleration.x; // Gerçek z
  sendedPacket[14] = ldrValue;
  sendedPacket[15] = 2;

  // Byte array oluştur ve gönder
  uint8_t byteData[dataLength * sizeof(double)];
  doubleArrayToBytes(sendedPacket, byteData, dataLength);
  rf95.send(byteData, sizeof(byteData));
  rf95.waitPacketSent();

  // Gecikme ve GPS beslemesi
  smartDelay(1000);

  // Ayrılma algoritması (hareketli ortalama uygulanmamış hızlanma verileri kullanılıyor)
  if (sendedPacket[0] > 2200 && (a.acceleration.z >= 9.0 || a.acceleration.z <= -9.0 || a.acceleration.y >= 9.0 || a.acceleration.y <= -9.0 && a.acceleration.x >= -5)) {
    digitalWrite(7, HIGH);
    Serial.println("Çalıştı! ");
  }
  else digitalWrite(7, LOW);

  if (millis() > 5000 && gps.charsProcessed() < 10) {
    Serial.println(F("No GPS data received: check wiring"));
  }
}

// GPS verisinin beslenmesi için özel delay
static void smartDelay(unsigned long ms) {
  unsigned long start = millis();
  do {
    while (ss.available())
      gps.encode(ss.read());
  } while (millis() - start < ms);
}