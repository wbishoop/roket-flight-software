from digi.xbee.devices import XBeeDevice, RemoteXBeeDevice, XBee64BitAddress

x = XBeeDevice("COM11",9600)
remote = RemoteXBeeDevice(x , XBee64BitAddress.from_hex_string("0013A200417CAE6"))
x.open()
while True:
    comingData = x.read_data_from(remote)
    if comingData != None:
            seperatedData = comingData.data.decode(
                'utf8', 'strict')
            print(seperatedData)
    else:
          print("hata")