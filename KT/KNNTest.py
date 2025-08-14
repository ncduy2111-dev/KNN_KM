from PyQt6 import QtCore, QtGui, QtWidgets
from PyQt6.QtWidgets import QApplication, QMainWindow, QTextEdit
from KNNHome import Ui_MainWindow
import sys
import math
import numpy
import pandas
import random


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(800, 600)
        MainWindow.setStyleSheet("background-color: rgb(221, 252, 255);")
        self.centralwidget = QtWidgets.QWidget(parent=MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.label_knn = QtWidgets.QLabel(parent=self.centralwidget)
        self.label_knn.setGeometry(QtCore.QRect(120, 20, 571, 41))
        font = QtGui.QFont()
        font.setPointSize(20)
        self.label_knn.setFont(font)
        self.label_knn.setObjectName("label_knn")
        self.groupBox_test = QtWidgets.QGroupBox(parent=self.centralwidget)
        self.groupBox_test.setGeometry(QtCore.QRect(50, 120, 691, 151))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.groupBox_test.setFont(font)
        self.groupBox_test.setObjectName("groupBox_test")
        self.label_SepalLengthCm = QtWidgets.QLabel(parent=self.groupBox_test)
        self.label_SepalLengthCm.setGeometry(QtCore.QRect(30, 50, 171, 31))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.label_SepalLengthCm.setFont(font)
        self.label_SepalLengthCm.setObjectName("label_SepalLengthCm")
        self.lineEdit_SepalLengthCm = QtWidgets.QLineEdit(parent=self.groupBox_test)
        self.lineEdit_SepalLengthCm.setGeometry(QtCore.QRect(220, 51, 91, 31))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.lineEdit_SepalLengthCm.setFont(font)
        self.lineEdit_SepalLengthCm.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.lineEdit_SepalLengthCm.setObjectName("lineEdit_SepalLengthCm")
        self.lineEdit_SepalWidthCm = QtWidgets.QLineEdit(parent=self.groupBox_test)
        self.lineEdit_SepalWidthCm.setGeometry(QtCore.QRect(560, 51, 91, 31))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.lineEdit_SepalWidthCm.setFont(font)
        self.lineEdit_SepalWidthCm.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.lineEdit_SepalWidthCm.setText("")
        self.lineEdit_SepalWidthCm.setObjectName("lineEdit_SepalWidthCm")
        self.label_SepalWidthCm = QtWidgets.QLabel(parent=self.groupBox_test)
        self.label_SepalWidthCm.setGeometry(QtCore.QRect(370, 50, 171, 31))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.label_SepalWidthCm.setFont(font)
        self.label_SepalWidthCm.setObjectName("label_SepalWidthCm")
        self.lineEdit_ladai_2 = QtWidgets.QLineEdit(parent=self.groupBox_test)
        self.lineEdit_ladai_2.setGeometry(QtCore.QRect(310, 151, 91, 31))
        self.lineEdit_ladai_2.setObjectName("lineEdit_ladai_2")
        self.label_ladai_2 = QtWidgets.QLabel(parent=self.groupBox_test)
        self.label_ladai_2.setGeometry(QtCore.QRect(120, 150, 171, 31))
        self.label_ladai_2.setObjectName("label_ladai_2")
        self.lineEdit_PetalLengthCm = QtWidgets.QLineEdit(parent=self.groupBox_test)
        self.lineEdit_PetalLengthCm.setGeometry(QtCore.QRect(220, 111, 91, 31))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.lineEdit_PetalLengthCm.setFont(font)
        self.lineEdit_PetalLengthCm.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.lineEdit_PetalLengthCm.setObjectName("lineEdit_PetalLengthCm")
        self.label_PetalLengthCm = QtWidgets.QLabel(parent=self.groupBox_test)
        self.label_PetalLengthCm.setGeometry(QtCore.QRect(30, 110, 171, 31))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.label_PetalLengthCm.setFont(font)
        self.label_PetalLengthCm.setObjectName("label_PetalLengthCm")
        self.label_PetalWidthCm = QtWidgets.QLabel(parent=self.groupBox_test)
        self.label_PetalWidthCm.setGeometry(QtCore.QRect(370, 109, 171, 31))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.label_PetalWidthCm.setFont(font)
        self.label_PetalWidthCm.setObjectName("label_PetalWidthCm")
        self.lineEdit_PetalWidthCm = QtWidgets.QLineEdit(parent=self.groupBox_test)
        self.lineEdit_PetalWidthCm.setGeometry(QtCore.QRect(560, 110, 91, 31))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.lineEdit_PetalWidthCm.setFont(font)
        self.lineEdit_PetalWidthCm.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.lineEdit_PetalWidthCm.setObjectName("lineEdit_PetalWidthCm")
        self.pushButton_test = QtWidgets.QPushButton(parent=self.centralwidget)
        self.pushButton_test.setGeometry(QtCore.QRect(270, 290, 231, 51))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.pushButton_test.setFont(font)
        self.pushButton_test.setCursor(QtGui.QCursor(QtCore.Qt.CursorShape.PointingHandCursor))
        self.pushButton_test.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.pushButton_test.setObjectName("pushButton_test")
        self.groupBox_ketqua = QtWidgets.QGroupBox(parent=self.centralwidget)
        self.groupBox_ketqua.setGeometry(QtCore.QRect(50, 350, 691, 111))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.groupBox_ketqua.setFont(font)
        self.groupBox_ketqua.setObjectName("groupBox_ketqua")
        self.lineEdit_ladai_4 = QtWidgets.QLineEdit(parent=self.groupBox_ketqua)
        self.lineEdit_ladai_4.setGeometry(QtCore.QRect(310, 151, 91, 31))
        self.lineEdit_ladai_4.setObjectName("lineEdit_ladai_4")
        self.label_ladai_4 = QtWidgets.QLabel(parent=self.groupBox_ketqua)
        self.label_ladai_4.setGeometry(QtCore.QRect(120, 150, 171, 31))
        self.label_ladai_4.setObjectName("label_ladai_4")
        self.textEdit_ketqua = QtWidgets.QTextEdit(parent=self.groupBox_ketqua)
        self.textEdit_ketqua.setGeometry(QtCore.QRect(120, 50, 461, 41))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.textEdit_ketqua.setFont(font)
        self.textEdit_ketqua.viewport().setProperty("cursor", QtGui.QCursor(QtCore.Qt.CursorShape.ForbiddenCursor))
        self.textEdit_ketqua.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.textEdit_ketqua.setObjectName("textEdit_ketqua")
        self.pushButton_back = QtWidgets.QPushButton(parent=self.centralwidget)
        self.pushButton_back.setGeometry(QtCore.QRect(50, 490, 121, 51))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.pushButton_back.setFont(font)
        self.pushButton_back.setCursor(QtGui.QCursor(QtCore.Qt.CursorShape.PointingHandCursor))
        self.pushButton_back.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.pushButton_back.setObjectName("pushButton_back")
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(parent=MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 800, 26))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(parent=MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)
        self.pushButton_test.clicked.connect(self.KiemTraClick)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "MainWindow"))
        self.label_knn.setText(_translate("MainWindow", "         K NEAREST NEIGHBORS VỚI IRIS.CSV"))
        self.groupBox_test.setTitle(_translate("MainWindow", "Nhập dữ liệu để kiểm tra:"))
        self.label_SepalLengthCm.setText(_translate("MainWindow", "SepalLengthCm:"))
        self.label_SepalWidthCm.setText(_translate("MainWindow", "SepalWidthCm:"))
        self.label_ladai_2.setText(_translate("MainWindow", "SepalLengthCm:"))
        self.label_PetalLengthCm.setText(_translate("MainWindow", "PetalLengthCm:"))
        self.label_PetalWidthCm.setText(_translate("MainWindow", "PetalWidthCm:"))
        self.pushButton_test.setText(_translate("MainWindow", "Kiểm tra"))
        self.groupBox_ketqua.setTitle(_translate("MainWindow", "Kết quả:"))
        self.label_ladai_4.setText(_translate("MainWindow", "SepalLengthCm:"))
        self.pushButton_back.setText(_translate("MainWindow", "Quay lại"))

    def InputData(self, p, n):
        file = pandas.read_csv(p)
        file = file.iloc[:,:]
        data = file.values
        data = numpy.delete(data, 0, 1)
        numpy.random.shuffle(data)
        train = data[:n]
        test = data[n:]
        return train, test

    def CalculateDistance(self, FlowerA, FlowerB):
        t = 0
        for i in range(4):
            t = t + (FlowerA[i] - FlowerB[i]) ** 2
        Dist = math.sqrt(t)
        return Dist

    def KNearestNeighbor(self, dt_train, test, k):
        KNN = []
        for item in dt_train:
            KNN.append({
                "Flower": item[4],
                "Distance": self.CalculateDistance(item, test)
                })
        KNN.sort(key=lambda x: x['Distance'], reverse=False)
        Flowers = []
        for item in KNN:
            Flowers.append(item["Flower"])
        return Flowers[:k]

    def FindResult(self, Iriss):
        flowers = set(Iriss)
        max = 0
        cout = 0
        for flower in flowers:
            for Iris in Iriss:
                if flower == Iris:
                    cout = cout + 1
        if cout > max:
            max = cout
            Res = flower
        return Res
    
    def KiemTraClick(self):
        # path = self.textEdit_link.toPlainText()
        # n = int(self.lineEdit_train.text())
        # k = int(self.lineEdit_k.text())
        path = "Iris.csv"
        n = 5
        k = 150
        train_data, test_data = self.InputData(path, n)   
        Iris = [float(self.lineEdit_SepalLengthCm.text()), float(self.lineEdit_SepalWidthCm.text()), float(self.lineEdit_PetalLengthCm.text()), float(self.lineEdit_PetalWidthCm.text())]    

        iriss = self.KNearestNeighbor(train_data, Iris, k)
        result = self.FindResult(iriss)

        self.textEdit_ketqua.setText(str(result))     

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec())
