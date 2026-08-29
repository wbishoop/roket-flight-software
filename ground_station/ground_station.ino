#include <SPI.h>
#include <LoRa.h>
#include <RH_RF95.h>

// LoRa için gerekli sabitler
#define RFM95_CS 10
#define RFM95_RST 9
#define RFM95_INT 3
#define RF95_FREQ 433.0

RH_RF95 rf95(RFM95_CS, RFM95_INT);


// Gönderici tarafından kullanılan veri uzunluğu
const int dataLength = 16;
float receivedPacket[dataLength];
float finalPacket[dataLength];

void setup() {
  Serial.begin(115200);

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
  // Serial.println("LoRa initialization successful.");

  if (!rf95.setFrequency(RF95_FREQ)) {
    Serial.println("Setting frequency failed.");
    while (1);
  }

  rf95.setTxPower(23, false);
}

void loop() {
  if (rf95.available()) {
    // Gelen veriyi almak için bir byte dizisi oluştur
    uint8_t byteData[dataLength * sizeof(float)];

    // Veriyi al
    uint8_t len = sizeof(byteData);
    if (rf95.recv(byteData, &len)) {

      // Byte dizisini float dizisine dönüştür
      bytesToFloatArray(byteData, receivedPacket, dataLength);

      // Alınan verileri ekrana yazdır
      if(receivedPacket[15]==1){
        for (int i = 0; i < dataLength - 1; i++) {
          if (i == 4 || i == 5 || i == 6 )
          finalPacket[i] = receivedPacket[i];
        }
      }
      }
      if(receivedPacket[15]==2){
        for (int i = 0; i < dataLength - 1; i++) {
          if (i != 4 && i != 5 && i != 6)
          finalPacket[i] = receivedPacket[i];
        }
      }
      /*for (int i = 0; i < dataLength; i++) {
        Serial.print("receivedPacket[");
        Serial.print(i);
        Serial.print("]: ");
        Serial.println(receivedPacket[i]);
      }
      */
    }

  if (finalPacket[0] > 100 && (finalPacket[10] >= 9.0 || finalPacket[10] <= -9.0 || finalPacket[11] >= 9.0 || finalPacket[11] <= -9.0) &&  finalPacket[12] >= -5) {
      finalPacket[15] = 1;
  }
  else if (finalPacket[15] == 1) finalPacket[15] = 1;
  else finalPacket[15] = 0;

  for (int i = 0; i < dataLength; i++) {
  Serial.print(finalPacket[i], 4);
  Serial.print(" ");
  }
  
  Serial.println();
  
  delay(1000); // Her bir döngü arasında bir saniye bekle

}

// Byte dizisini float dizisine dönüştürmek için kullanılan fonksiyon
void bytesToFloatArray(uint8_t* byteArray, float* floatArray, size_t length) {
  for (size_t i = 0; i < length; i++) {
    memcpy(&floatArray[i], &byteArray[i * sizeof(float)], sizeof(float));
  }
}

bool ayrilma() {

}

