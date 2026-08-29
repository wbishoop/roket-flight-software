# Rocket Flight Software — Versiyon6

Flight computer, telemetry link, and ground station software for **Versiyon6**,
a model rocket competition team (Anka competition).

## Contents

### `ground_station/`
Arduino sketch (`ground_station.ino`) for the ground-station radio: receives
telemetry over LoRa (RFM95 / RH_RF95 module at 433 MHz) from the rocket and
forwards it over serial.

### `moving_average_rocket_sender/`
Arduino sketch (`moving_average_rocket_sender.ino`) that runs on the rocket's
onboard flight computer. Reads a BMP085 barometer, an MPU6050 IMU, and a GPS
(TinyGPSPlus) module, applies a moving-average filter to the altitude reading
to smooth out barometer noise, and transmits the packet over LoRa.

### `ground_station_gui/`
A PySide6 (Qt) desktop application (`main.py` + generated page modules
`firstpage.py`, `secondpage.py`, `thirdpage.py`, `mainPage.py`, `comppage.py`,
`backend.py`) that serves as the ground-control interface: it reads incoming
telemetry over a serial COM port, plots live data with `pyqtgraph`, and
displays flight status.

### `asd.py`
A standalone script that simulates a telemetry data stream over serial (for
testing the ground station / GUI without a physical rocket).

## Notes

- The Arduino sketches require the `LoRa`, `RH_RF95` (RadioHead), `TinyGPSPlus`,
  `Adafruit_BMP085`, and `Adafruit_MPU6050` libraries (install via the Arduino
  Library Manager).
- The GUI app requires `PySide6`, `pyqtgraph`, and `pyserial`:
  ```bash
  pip install PySide6 pyqtgraph pyserial
  python ground_station_gui/main.py
  ```
