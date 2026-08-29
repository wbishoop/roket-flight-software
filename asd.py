import serial
import struct
import random
import time

ser = serial.Serial("COM6", 19200, bytesize=serial.EIGHTBITS)
paketSayac = 0
data = []
def veri():
    global paketSayac
    if paketSayac == 256:
        paketSayac = 0
    if not ser.isOpen():
        ser.open()
    dataPacket = bytearray(78)
    dataPacket[0] = 0xFF
    dataPacket[1] = 0xFF
    dataPacket[2] = 0x54
    dataPacket[3] = 0x52
    dataPacket[4] = 0  # takım id self
    dataPacket[5] = paketSayac
    # altitude = remoteDevice1.altitude[-1] - remoteDevice1.initialAltitude
    dataPacket[6:10] = struct.pack('@f', random.randrange(130,135))
    dataPacket[10:14] = struct.pack('@f', random.randrange(130,135))
    dataPacket[14:18] = struct.pack('@f', 41.13749)
    dataPacket[18:22] = struct.pack('@f',  29.11348)
    dataPacket[22:26] = struct.pack('@f', random.randrange(130,135))
    dataPacket[26:30] = struct.pack('@f', 41.137497)
    dataPacket[30:34] = struct.pack('@f', 29.113487)
    randd = [0.02, 0.04, 0.06, 0.03, 0.01]
    dataPacket[46:50] = struct.pack('@f', random.choice(randd))
    dataPacket[50:54] = struct.pack('@f', random.uniform(0, 0.1))
    dataPacket[54:58] = struct.pack('@f', random.uniform(0, 0.1))

    dataPacket[58:62] = struct.pack('@f', random.uniform(-0.5, 0))
    dataPacket[62:66] = struct.pack('@f', random.uniform(-0.5, 0))
    dataPacket[66:70] = struct.pack('@f', random.uniform(9.4, 9.5))


    # dataPacket[74] = remoteDevice1.stat
    temp = dataPacket[5:76]
    dataPacket[75] = int(sum(temp) % 256)
    dataPacket[76] = 0x0D
    dataPacket[77] = 0x0A
    finalDataPacket = bytes.fromhex(dataPacket[:39].hex()) + dataPacket[39:]
    ser.write(finalDataPacket)

    print(repr(dataPacket).replace('\\x', ''))
    paketSayac = paketSayac +1

for i in range(256):
    veri()
    time.sleep(1)
ser.close()
