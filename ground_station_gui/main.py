from PySide6.QtWidgets import QApplication, QStackedWidget, QWidget, QApplication, QMainWindow, QPushButton, QVBoxLayout, QHBoxLayout, QMessageBox
from PySide6.QtGui import QIcon, QPixmap, QColor, QFont, QPalette
from PySide6.QtCore import QCoreApplication,QTimer
import pyqtgraph as pg
from mainPage import Ui_Form
from firstpage import Ui_pageOne
from secondpage import  Ui_secondthPage
from thirdpage import Ui_thirdPage
from backend import device
from backend import dataBase
from serial.tools import list_ports
from comppage import Ui_comppage
import sys
import random

#Object of Device Class
xbeeDevice1 = None
count = 0
remotecount = 0
time = []
paketSayac = 0


i=0

#main page class that inherit QWidget and Ui_Form
class mainPage(QWidget, Ui_Form):

    #constructor of mainPage class
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.Quit.clicked.connect(self.quit)
        self.Saves.clicked.connect(self.saves)
        self.newFlight.clicked.connect(self.newF)

    #quit method that enables user to exit the app
    def quit(self):
        exit()

    #directs user into compPage
    def saves(self):
        window.setCurrentIndex(window.currentIndex()+1)
        compPage.addTables(comp)

    #directs user into first flight page
    def newF(self):
        window.setCurrentIndex(window.currentIndex() + 2)


#compPage class which is the page that user can compare 2 old flight, inhertied QWidget, Ui_comppage
class compPage(QWidget, Ui_comppage):

    #constructor of the compPage class
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.db = dataBase()
        self.addTables()
        self.retrieveButton.clicked.connect(self.retrieve)
        self.backButton.clicked.connect(self.back)
        self.Stats.clicked.connect(self.statistics)
        self.time.valueChanged.connect(self.update)



    #add table names that are retrieved from database to combobox
    def addTables(self):
        self.db.setListTable()
        preFligths = self.db.getListTable()
        self.f1Box.clear()
        self.f2Box.clear()
        for flight in preFligths:
            self.f1Box.addItem(flight)
            self.f2Box.addItem(flight)

    #retrieve data from selected flight
    def retrieve(self):
        self.f1t, self.f1lat, self.f1lng, self.f1alt, self.f1vel = self.db.readFromDB(self.f1Box.currentText())
        self.f2t, self.f2lat, self.f2lng, self.f2alt, self.f2vel = self.db.readFromDB(self.f2Box.currentText())
        self.flight1Name1.setText(self.f1Box.currentText())
        self.flight1Name2.setText(self.f1Box.currentText())
        self.flight2Name1.setText(self.f2Box.currentText())
        self.flight2Name2.setText(self.f2Box.currentText())


        print(self.f1t)

        self.values(0,0)
        self.draw()

    #updates the values when user changed spinbox
    def update(self):
        indexFirst = self.f1t.index(self.time.value())
        indexSec = self.f2t.index(self.time.value())
        self.values(indexFirst,indexSec)

    #inserts values that are retrieved
    def values(self,indexFirst,indexSec):
        self.flight1Vel.setText(str(self.f1vel[indexFirst])[:5:])
        self.flight1Alt.setText(str(self.f1alt[indexFirst])[:5:])
        self.flight1Long.setText(str(self.f1lng[indexFirst])[:5:])
        self.flight1Lat.setText(str(self.f1lat[indexFirst])[:5:])

        self.flight2Vel.setText(str(self.f2vel[indexSec])[:5:])
        self.flight2Alt.setText(str(self.f2alt[indexSec])[:5:])
        self.flight2Long.setText(str(self.f2lng[indexSec])[:5:])
        self.flight2Lat.setText(str(self.f2lat[indexSec])[:5:])

    def statistics(self):
        statmsg = QMessageBox()
        statmsg.setWindowTitle("Statistics")
        avvel1 = sum(self.f1vel)/len(self.f1vel)
        avvel2 = sum(self.f2vel)/len(self.f2vel)
        avalt1 = sum(self.f1alt)/len(self.f1alt)
        avalt2 = sum(self.f2alt)/len(self.f2alt)
        statmsg.setText("{} avarage velocity: {} m/s\n{} avarage velocity: {} m/s\n{} avarage altitude: {} m\n{} avarage altitude: {} m"
            .format(self.f1Box.currentText(),avvel1,self.f2Box.currentText(),avvel2,self.f1Box.currentText(),avalt1,self.f2Box.currentText(),avalt2))
        statmsg.exec()
    #plots a graph from the data retrieved
    def draw(self):

        self.device1AT.clear()
        self.device1VT.clear()

        self.device2AT.clear()
        self.device2VT.clear()


        pen = pg.mkPen(color=(255, 0, 0),width=1)

        self.device1AT.setLabel('left', 'Altitude ', color='white', size=30)
        self.device1AT.setLabel('bottom', 'Time', color='white', size=30)

        self.device2AT.setLabel('left', 'Altitude ', color='white', size=30)
        self.device2AT.setLabel('bottom', 'Time', color='white', size=30)

        self.device2VT.setLabel('left', 'Velocity ', color='white', size=30)
        self.device2VT.setLabel('bottom', 'Time', color='white', size=30)

        self.device1VT.setLabel('left', 'Velocity ', color='white', size=30)
        self.device1VT.setLabel('bottom', 'Time', color='white', size=30)

        self.device1AT.plot(self.f1t,self.f1alt ,pen=pen)
        self.device1VT.plot(self.f1t,self.f1vel ,pen=pen)

        self.device2AT.plot(self.f2t,self.f2alt ,pen=pen)
        self.device2VT.plot(self.f2t,self.f2vel ,pen=pen)


    #directs user to previous page
    def back(self):
        window.setCurrentIndex(window.currentIndex()-1)


class firstPage(QWidget, Ui_pageOne):

    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.db = dataBase()
        self.addComs()
        self.reloadButton.clicked.connect(self.addComs)
        self.nextButton.clicked.connect(self.nextPage)
        self.backButton.clicked.connect(self.backPage)
        self.addButton.clicked.connect(self.add)
        self.remoteDeviceAddButton.clicked.connect(self.addRemoteDevice)

    def addComs(self):
        self.portBox.clear()
        self.ports = list_ports.comports()
        self.scanComms(self.ports)

    def scanComms(self, ports, i=0):
        if i < len(ports):
            port = ports[i]
            self.portBox.addItem(port.device)
            self.scanComms(ports, i+1)



    def nextPage(self):
  
        if count == 0:
            errormsg = QMessageBox()
            errormsg.setText("Please add at least 1 device!")
            errormsg.setWindowTitle("Error")
            errormsg.exec()
        elif count == 1:
            
            
            window.setCurrentIndex(window.currentIndex() + 1)

            secondPage.getData(second)
            if remotecount == 2:
                secondPage.getData2(second)
    
    def backPage(self):
        window.setCurrentIndex(window.currentIndex() - 2)


    def add(self):
        global xbeeDevice1, count, remotecount, deviceNames, errormsg, succesmsg
        deviceNames = []
        succesmsg = QMessageBox()
        succesmsg.setWindowTitle("Succesful")
        succesmsg.setText("You have succesfully connected a device.")
        errormsgsec = QMessageBox()
        errormsgsec.setWindowTitle("Error")
        errormsgsec.setText(
            "Flight name and Device name have to be longer than 1 character!!")
        errormsgth = QMessageBox()
        errormsgth.setWindowTitle("Error")
        errormsgth.setText(
            "This flight name has already used!! Please give another.")
        if self.flightName.text() not in self.db.getListTable():
            
            if count == 0 and len(self.flightName.text()) > 0 and len(self.deviceName.text()) > 0 and self.deviceName.text().lower() not in deviceNames:

                xbeeDevice1 = device(self.flightName.text(), self.deviceName.text(
                ), self.portBox.currentText(), self.baudBox.currentText())
                deviceNames.append(self.deviceName.text().lower())

                count += 1
                self.localBox.addItem(self.deviceName.text())
                succesmsg.exec()

            elif len(self.flightName.text()) == 0 or len(self.deviceName.text()) == 0:
                errormsgsec.exec()

            else:
                errormsg = QMessageBox()
                errormsg.setWindowTitle("Error")
                errormsg.setText(
                    "You have reached maximum number of devices!!\nYou cannot add a new device.")
                errormsg.exec()

        else:
            errormsgth.exec()

    def addRemoteDevice(self):
        global remotecount, deviceNames, errormsg, succesmsg
        errormsgsec = QMessageBox()
        errormsgsec.setWindowTitle("Error")
        errormsgsec.setText(
            "Remote Device name have to be longer than 1 character!!")
        if remotecount <= 2 and len(self.remoteDeviceName.text()) > 1:

            xbeeDevice1.createRemoteDevice(self.remoteDeviceAdress.text())
            remotecount += 1
            if remotecount == 1:
                xbeeDevice1.remoteDevice1.name = self.remoteDeviceName.text()
                succesmsg.exec()
            elif remotecount == 2:
                xbeeDevice1.remoteDevice2.name = self.remoteDeviceName.text()
                succesmsg.exec()

        elif len(self.remoteDeviceName.text()) == 0:
            errormsgsec.exec()

        else:
            errormsg.exec()


class secondPage(QWidget, Ui_secondthPage):
    global remotecount
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.db = dataBase()
        self.nextButton.clicked.connect(self.nextPage)
        self.backButton.clicked.connect(self.previousPage)
        self.resButton.clicked.connect(self.getData)
        self.setButton.clicked.connect(self.setData)
        self.setButton_2.clicked.connect(self.setData2)
        
            
        

    def setData(self):
        global initialAltitude
        initialAltitude = xbeeDevice1.remoteDevice1.altitude[-1]

    def setData2(self):
        pass

    def getData(self):

        self.devicename1.setText(xbeeDevice1.remoteDevice1.name)
        if remotecount == 2:
            self.devicename2.setText(xbeeDevice1.remoteDevice2.name)
            xbeeDevice1.readData(xbeeDevice1.remoteDevice1)
            xbeeDevice1.readData(xbeeDevice1.remoteDevice2)
            if xbeeDevice1.remoteDevice2.altitude and xbeeDevice1.remoteDevice2.loc and xbeeDevice1.remoteDevice2.velocity:
                self.altitudeLabel_2.setText(str(xbeeDevice1.remoteDevice2.altitude[-1])[:5:])
                self.longtitudeLabel_2.setText(str(xbeeDevice1.remoteDevice2.loc[-1][1])[:5:])
                self.velocityLabel_2.setText(str(xbeeDevice1.remoteDevice2.velocity[-1])[:5:])
                self.latitudeLabel_2.setText(str(xbeeDevice1.remoteDevice2.loc[-1][0])[:5:])
        else:
            xbeeDevice1.readData(xbeeDevice1.remoteDevice1)
        if xbeeDevice1.remoteDevice1.altitude and xbeeDevice1.remoteDevice1.loc and xbeeDevice1.remoteDevice1.velocity:
            self.altitudeLabel.setText(str(xbeeDevice1.remoteDevice1.altitude[-1])[:5:])
            self.longtitudeLabel.setText(str(xbeeDevice1.remoteDevice1.loc[-1][1])[:5:])
            self.velocityLabel.setText(str(xbeeDevice1.remoteDevice1.velocity[-1])[:5:])
            self.latitudeLabel.setText(str(xbeeDevice1.remoteDevice1.loc[-1][0])[:5:])


    def nextPage(self):
        window.setCurrentIndex(window.currentIndex() + 1)

    def previousPage(self):
        window.setCurrentIndex(window.currentIndex() - 1)

class thirdPage(QWidget, Ui_thirdPage):

    def __init__(self):
        super().__init__()
        self.setupUi(self)
        
        self.db = dataBase()
        self.timer=QTimer()
        self.timer.setInterval(100)
        self.timer.timeout.connect(self.draw)
        self.startButton.clicked.connect(self.start)
        self.finishButton.clicked.connect(self.finish)
        self.backButton.clicked.connect(self.previousPage)

        

    def start(self):
        self.timer.start()
        xbeeDevice1.clear()
        

    
    def draw(self):
        global time,i
        pen = pg.mkPen(color=(255, 0, 0),width=1)
        i+=0.1
        time.append(i)
 

        xbeeDevice1.readData(xbeeDevice1.remoteDevice1)

        self.remoteDeviceName.setText(xbeeDevice1.remoteDevice1.name)
        self.remoteDeviceAltitude.setText(str(xbeeDevice1.remoteDevice1.altitude[-1]-initialAltitude)[:5:])
        self.remoteDeviceLongtitude.setText(str(xbeeDevice1.remoteDevice1.loc[-1][1])[:7:])
        self.remoteDeviceVelocity.setText(str(xbeeDevice1.remoteDevice1.velocity[-1])[:5:])
        self.remoteDeviceLatitude.setText(str(xbeeDevice1.remoteDevice1.loc[-1][0])[:7:])

        if remotecount == 2:
            
            xbeeDevice1.readData(xbeeDevice1.remoteDevice2)
            self.remoteDeviceName2_2.setText(xbeeDevice1.remoteDevice2.name)
            self.remoteDevice2Altitude.setText(str(xbeeDevice1.remoteDevice2.altitude[-1]-initialAltitude)[:5:])
            self.remoteDevice2Longtitude.setText(str(xbeeDevice1.remoteDevice2.loc[-1][1])[:7:])
            self.remoteDevice2Velocity.setText(str(xbeeDevice1.remoteDevice2.velocity[-1])[:5:])
            self.remoteDevice2Latitude.setText(str(xbeeDevice1.remoteDevice2.loc[-1][0])[:7:])
        else:
            self.remoteDeviceName2_2.setText("NONE")
            self.remoteDevice2Altitude.setText("NONE")
            self.remoteDevice2Longtitude.setText("NONE")
            self.remoteDevice2Velocity.setText("NONE")
            self.remoteDevice2Latitude.setText("NONE")
        
        
        self.device1AT.setLabel('left', 'Altitude ', color='white', size=30)
        self.device1AT.setLabel('bottom', 'Time', color='white', size=30)

        self.device2AT.setLabel('left', 'Altitude ', color='white', size=30)
        self.device2AT.setLabel('bottom', 'Time', color='white', size=30)

        self.device2VT.setLabel('left', 'Velocity ', color='white', size=30)
        self.device2VT.setLabel('bottom', 'Time', color='white', size=30)

        self.device1VT.setLabel('left', 'Velocity ', color='white', size=30)
        self.device1VT.setLabel('bottom', 'Time', color='white', size=30)


        try:
            self.device1AT.plot(time, xbeeDevice1.remoteDevice1.altitude,pen=pen)
        except:
            if len(time) < len(xbeeDevice1.remoteDevice1.altitude):
                xbeeDevice1.remoteDevice1.altitude.pop(0)
            else:
                xbeeDevice1.remoteDevice1.altitude.append(xbeeDevice1.remoteDevice1.altitude[-1]-initialAltitude)
        try:
            self.device1VT.plot(time, xbeeDevice1.remoteDevice1.velocity,pen=pen)
        except:
            if len(time) < len(xbeeDevice1.remoteDevice1.velocity):
                xbeeDevice1.remoteDevice1.velocity.pop(0)
            else:
                xbeeDevice1.remoteDevice1.velocity.append(xbeeDevice1.remoteDevice1.velocity[-1])
        if remotecount == 2:
            try:
                self.device2VT.plot(time, xbeeDevice1.remoteDevice2.velocity,name="Data 1" ,pen=pen)
            except:
                if len(time) < len(xbeeDevice1.remoteDevice2.velocity):
                    xbeeDevice1.remoteDevice2.velocity.pop(0)
                else:
                    xbeeDevice1.remoteDevice2.velocity.append(xbeeDevice1.remoteDevice2.velocity[-1])

            try:
                self.device2AT.plot(time, xbeeDevice1.remoteDevice2.altitude,name="Data 1" ,pen=pen)
            except:
                if len(time) < len(xbeeDevice1.remoteDevice2.altitude):
                    xbeeDevice1.remoteDevice2.altitude.pop(0)
                else:
                    xbeeDevice1.remoteDevice2.altitude.append(xbeeDevice1.remoteDevice2.altitude[-1])



        

    def finish(self):
        self.timer.stop()

        
        statmsg = QMessageBox()
        statmsg.setWindowTitle("Statistics")
        avvel1 = sum(xbeeDevice1.remoteDevice1.velocity)/len(xbeeDevice1.remoteDevice1.velocity)
        statmsg.setText("{} avarage velocity: {}m/S\n{} highest altitude: {}m\n {} time taken: {}s\n{} avarage velocity: {}m/S\n{} highest altitude: {}m\n {} time taken: {}s"
            .format(xbeeDevice1.remoteDevice1.name, avvel1,xbeeDevice1.remoteDevice1.name, max(xbeeDevice1.remoteDevice1.altitude),xbeeDevice1.remoteDevice1.name,time[-1],
                    xbeeDevice1.remoteDevice2.name, avvel1,xbeeDevice1.remoteDevice2.name, max(xbeeDevice1.remoteDevice2.altitude),xbeeDevice1.remoteDevice2.name,time[-1]))
        statmsg.exec()

        saveMsg = QMessageBox()
        saveMsg.setWindowTitle("Flight Has Succesfully Ended")
        saveMsg.setText("Would you like to save your flight data?")
        saveMsg.setStandardButtons(QMessageBox.Save|QMessageBox.Cancel)
        saveMsg.buttonClicked.connect(self.saveData)
        saveMsg.exec()
       

   

    def previousPage(self):
        window.setCurrentIndex(window.currentIndex() - 1)


    def saveData(self,button):
        self.db.writeData(xbeeDevice1.flightname,xbeeDevice1.remoteDevice1)


 

if __name__ == "__main__":

    app = QApplication(sys.argv)
    window = QStackedWidget()
    first = firstPage()
    second = secondPage()
    third = thirdPage()
    main = mainPage()
    comp = compPage()

    window.setWindowTitle("Versiyon 6 Yer İstasyonu")
    window.setWindowIcon(QIcon("logo.png"))

    window.addWidget(main)
    window.addWidget(comp)
    window.addWidget(first)
    window.addWidget(second)
    window.addWidget(third)

    window.showMaximized()

    app.exec()
