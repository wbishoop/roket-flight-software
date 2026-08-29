# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'comppage.ui'
##
## Created by: Qt User Interface Compiler version 6.4.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QDoubleSpinBox, QGridLayout,
    QLabel, QPushButton, QSizePolicy, QSpacerItem,
    QWidget)

from pyqtgraph import PlotWidget

class Ui_comppage(object):
    def setupUi(self, comppage):
        if not comppage.objectName():
            comppage.setObjectName(u"comppage")
        comppage.resize(834, 422)
        self.gridLayout_6 = QGridLayout(comppage)
        self.gridLayout_6.setObjectName(u"gridLayout_6")
        self.gridLayout_5 = QGridLayout()
        self.gridLayout_5.setObjectName(u"gridLayout_5")
        self.gridLayout_4 = QGridLayout()
        self.gridLayout_4.setObjectName(u"gridLayout_4")
        self.gridLayout_2 = QGridLayout()
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.flight2Vel = QLabel(comppage)
        self.flight2Vel.setObjectName(u"flight2Vel")
        font = QFont()
        font.setPointSize(20)
        self.flight2Vel.setFont(font)

        self.gridLayout_2.addWidget(self.flight2Vel, 5, 1, 1, 1)

        self.flight1Lat = QLabel(comppage)
        self.flight1Lat.setObjectName(u"flight1Lat")
        self.flight1Lat.setFont(font)

        self.gridLayout_2.addWidget(self.flight1Lat, 2, 0, 1, 1)

        self.flight1Long = QLabel(comppage)
        self.flight1Long.setObjectName(u"flight1Long")
        self.flight1Long.setFont(font)

        self.gridLayout_2.addWidget(self.flight1Long, 3, 0, 1, 1)

        self.flight2Name1 = QLabel(comppage)
        self.flight2Name1.setObjectName(u"flight2Name1")
        self.flight2Name1.setFont(font)

        self.gridLayout_2.addWidget(self.flight2Name1, 1, 1, 1, 1)

        self.flight1Alt = QLabel(comppage)
        self.flight1Alt.setObjectName(u"flight1Alt")
        self.flight1Alt.setFont(font)

        self.gridLayout_2.addWidget(self.flight1Alt, 4, 0, 1, 1)

        self.flight2Alt = QLabel(comppage)
        self.flight2Alt.setObjectName(u"flight2Alt")
        self.flight2Alt.setFont(font)

        self.gridLayout_2.addWidget(self.flight2Alt, 4, 1, 1, 1)

        self.f2Box = QComboBox(comppage)
        self.f2Box.setObjectName(u"f2Box")

        self.gridLayout_2.addWidget(self.f2Box, 0, 1, 1, 1)

        self.flight1Name1 = QLabel(comppage)
        self.flight1Name1.setObjectName(u"flight1Name1")
        self.flight1Name1.setFont(font)

        self.gridLayout_2.addWidget(self.flight1Name1, 1, 0, 1, 1)

        self.flight2Long = QLabel(comppage)
        self.flight2Long.setObjectName(u"flight2Long")
        self.flight2Long.setFont(font)

        self.gridLayout_2.addWidget(self.flight2Long, 3, 1, 1, 1)

        self.f1Box = QComboBox(comppage)
        self.f1Box.setObjectName(u"f1Box")

        self.gridLayout_2.addWidget(self.f1Box, 0, 0, 1, 1)

        self.flight1Vel = QLabel(comppage)
        self.flight1Vel.setObjectName(u"flight1Vel")
        self.flight1Vel.setFont(font)

        self.gridLayout_2.addWidget(self.flight1Vel, 5, 0, 1, 1)

        self.flight2Lat = QLabel(comppage)
        self.flight2Lat.setObjectName(u"flight2Lat")
        self.flight2Lat.setFont(font)

        self.gridLayout_2.addWidget(self.flight2Lat, 2, 1, 1, 1)


        self.gridLayout_4.addLayout(self.gridLayout_2, 0, 0, 1, 1)

        self.gridLayout_3 = QGridLayout()
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.time = QDoubleSpinBox(comppage)
        self.time.setSingleStep(0.1)
        self.time.setObjectName(u"time")

        self.gridLayout_3.addWidget(self.time, 1, 0, 1, 1)

        self.retrieveButton = QPushButton(comppage)
        self.retrieveButton.setObjectName(u"retrieveButton")

        self.gridLayout_3.addWidget(self.retrieveButton, 2, 0, 1, 1)

        self.backButton = QPushButton(comppage)
        self.backButton.setObjectName(u"backButton")
        self.backButton.setFont(font)

        self.gridLayout_3.addWidget(self.backButton, 4, 0, 1, 1)

        self.Stats = QPushButton(comppage)
        self.Stats.setObjectName(u"Stats")

        self.gridLayout_3.addWidget(self.Stats, 3, 0, 1, 1)


        self.gridLayout_4.addLayout(self.gridLayout_3, 1, 0, 1, 1)

        self.gridLayout = QGridLayout()
        self.gridLayout.setObjectName(u"gridLayout")
        self.device2VT = PlotWidget(comppage)
        self.device2VT.setObjectName(u"device2VT")

        self.gridLayout.addWidget(self.device2VT, 1, 1, 1, 1)

        self.device2AT = PlotWidget(comppage)
        self.device2AT.setObjectName(u"device2AT")

        self.gridLayout.addWidget(self.device2AT, 2, 1, 1, 1)

        self.device1AT = PlotWidget(comppage)
        self.device1AT.setObjectName(u"device1AT")

        self.gridLayout.addWidget(self.device1AT, 2, 0, 1, 1)

        self.flight2Name2 = QLabel(comppage)
        self.flight2Name2.setObjectName(u"flight2Name2")
        self.flight2Name2.setFont(font)

        self.gridLayout.addWidget(self.flight2Name2, 0, 1, 1, 1)

        self.device1VT = PlotWidget(comppage)
        self.device1VT.setObjectName(u"device1VT")

        self.gridLayout.addWidget(self.device1VT, 1, 0, 1, 1)

        self.flight1Name2 = QLabel(comppage)
        self.flight1Name2.setObjectName(u"flight1Name2")
        self.flight1Name2.setFont(font)

        self.gridLayout.addWidget(self.flight1Name2, 0, 0, 1, 1)


        self.gridLayout_4.addLayout(self.gridLayout, 0, 1, 2, 1)


        self.gridLayout_5.addLayout(self.gridLayout_4, 0, 1, 1, 1)

        self.horizontalSpacer = QSpacerItem(1128, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.gridLayout_5.addItem(self.horizontalSpacer, 1, 1, 1, 1)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.gridLayout_5.addItem(self.verticalSpacer, 0, 0, 1, 1)


        self.gridLayout_6.addLayout(self.gridLayout_5, 0, 0, 1, 1)


        self.retranslateUi(comppage)

        QMetaObject.connectSlotsByName(comppage)
    # setupUi

    def retranslateUi(self, comppage):
        comppage.setWindowTitle(QCoreApplication.translate("comppage", u"Form", None))
        self.flight2Vel.setText(QCoreApplication.translate("comppage", u"Velocity", None))
        self.flight1Lat.setText(QCoreApplication.translate("comppage", u"Latitude", None))
        self.flight1Long.setText(QCoreApplication.translate("comppage", u"Longtitude", None))
        self.flight2Name1.setText(QCoreApplication.translate("comppage", u"Device Name", None))
        self.flight1Alt.setText(QCoreApplication.translate("comppage", u"Altitude", None))
        self.flight2Alt.setText(QCoreApplication.translate("comppage", u"Altitude", None))
        self.flight1Name1.setText(QCoreApplication.translate("comppage", u"Device Name", None))
        self.flight2Long.setText(QCoreApplication.translate("comppage", u"Longtitude", None))
        self.flight1Vel.setText(QCoreApplication.translate("comppage", u"Velocity", None))
        self.flight2Lat.setText(QCoreApplication.translate("comppage", u"Latitude", None))
        self.retrieveButton.setText(QCoreApplication.translate("comppage", u"RETRIEVE", None))
        self.backButton.setText(QCoreApplication.translate("comppage", u"BACK", None))
        self.Stats.setText(QCoreApplication.translate("comppage", u"Stats", None))
        self.flight2Name2.setText(QCoreApplication.translate("comppage", u"Device Name", None))
        self.flight1Name2.setText(QCoreApplication.translate("comppage", u"Device Name", None))
    # retranslateUi

