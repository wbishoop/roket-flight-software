from digi.xbee.devices import XBeeDevice, RemoteXBeeDevice, XBee64BitAddress
import serial
import time
import os
import sqlite3
import struct
import random



class device():

    #   flightname , name, com, baudrate
    def __init__(self, *args):

        self.device = XBeeDevice(args[2], int(args[3]))
        self.name = args[1]
        self.flightname = args[0]

        self.device.open()
        self.count = 0

 

    def createRemoteDevice(self, deviceAdress):
        if self.count == 0:
            self.remoteDevice1 = RemoteXBeeDevice(
                self.device, XBee64BitAddress.from_hex_string(deviceAdress))
            self.remoteDevice1.loc = []
            self.remoteDevice1.velocity = []
            self.remoteDevice1.altitude = []
            self.remoteDevice1.initialAltitude = 0
            self.count += 1
        if self.count == 1:
            self.remoteDevice2 = RemoteXBeeDevice(
                self.device, XBee64BitAddress.from_hex_string(deviceAdress))
            self.remoteDevice2.loc = []
            self.remoteDevice2.velocity = []
            self.remoteDevice2.altitude = []
            self.remoteDevice1.initialAltitude = 0
            self.count += 1

    def clear(self):
        self.remoteDevice1.altitude.clear()
        self.remoteDevice1.loc.clear()
        self.remoteDevice1.velocity.clear()

        if self.count == 2:
            self.remoteDevice2.altitude.clear()
            self.remoteDevice2.loc.clear()
            self.remoteDevice2.velocity.clear()

    def readData(self, remoteDevice):

        seperatedData= [41+random.random(),29+random.random(),random.random(),120+random.random(),
                        0,120+random.random()]
        remoteDevice.loc.append(
                [float(seperatedData[0]),float(seperatedData[1])])
        remoteDevice.velocity.append(float(seperatedData[2]))
        remoteDevice.altitude.append(float(seperatedData[3]))
        remoteDevice.stat = bool(seperatedData[4])
        remoteDevice.galtitude = float(seperatedData[5]) 

        time.sleep(0.1)

class dataBase():
    # This method is implemented save data to the database

    
    def __init__(self):
        path = os.getcwd()
        saveFolder = 'Saves'
        saveFolder_path = os.path.join(path,saveFolder)
        try:
            os.mkdir(saveFolder_path)
        except:
            pass
        self.__newDB = os.path.join(saveFolder_path,"flights.db")
        self.__listTable = []
        self.setListTable()
        
    
    def writeData(self, flightname,remoteDevice):

        conn = sqlite3.connect(self.__newDB)

        c = conn.cursor()

        c.execute("""CREATE TABLE IF NOT EXISTS {}(
                sTime real,
                latitude real,
                longtidude real,
                altitude real,
                velocity real)""".format(flightname))
        t = 0
        for i in range(len(remoteDevice.altitude)):
            c.execute("""INSERT INTO {} VALUES(?,?,?,?,?)""".format(flightname),(t,
                remoteDevice.loc[i][0], remoteDevice.loc[i][1]
                ,remoteDevice.altitude[i],remoteDevice.velocity[i]))
            t+=0.1
        conn.commit()

        print(c.fetchall())

        conn.close()



    def readFromDB(self,flightname):

        conn = sqlite3.connect(self.__newDB)
        c = conn.cursor()

        c.execute("""SELECT * from {}""".format(flightname))

        listAll = c.fetchall()

        t,lat,lng,alt,vel =([] for i in range(5))

        for i in listAll:
            t.append(i[0])
            lat.append(i[1])
            lng.append(i[2])
            alt.append(i[3])
            vel.append(i[4])
        conn.close()

        return t,lat,lng,alt,vel 

    
    def setListTable(self):

        conn = sqlite3.connect(self.__newDB)
        c = conn.cursor()

        c.execute("""SELECT name FROM sqlite_master  
            WHERE type='table';""")

        self.__listTable = c.fetchall()
        print(self.__listTable)
        conn.commit()
        for i,f in enumerate(self.__listTable):
           self.__listTable[i] = f[0]
        conn.close()

    def getListTable(self):
        return self.__listTable