from PyQt6 import QtCore, QtGui, QtWidgets
import sys
import math
import numpy
import pandas
import random


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(800, 667)
        MainWindow.setStyleSheet("\n"
"background-color: rgb(221, 252, 255);")
        self.centralwidget = QtWidgets.QWidget(parent=MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.pushButton_xn = QtWidgets.QPushButton(parent=self.centralwidget)
        self.pushButton_xn.setGeometry(QtCore.QRect(100, 370, 231, 51))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.pushButton_xn.setFont(font)
        self.pushButton_xn.setCursor(QtGui.QCursor(QtCore.Qt.CursorShape.PointingHandCursor))
        self.pushButton_xn.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.pushButton_xn.setObjectName("pushButton_xn")
        self.groupBox_link = QtWidgets.QGroupBox(parent=self.centralwidget)
        self.groupBox_link.setGeometry(QtCore.QRect(70, 90, 671, 101))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.groupBox_link.setFont(font)
        self.groupBox_link.setStyleSheet("alternate-background-color: rgb(255, 255, 255);")
        self.groupBox_link.setObjectName("groupBox_link")
        self.textEdit_link = QtWidgets.QTextEdit(parent=self.groupBox_link)
        self.textEdit_link.setGeometry(QtCore.QRect(50, 40, 571, 41))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.textEdit_link.setFont(font)
        self.textEdit_link.viewport().setProperty("cursor", QtGui.QCursor(QtCore.Qt.CursorShape.IBeamCursor))
        self.textEdit_link.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.textEdit_link.setObjectName("textEdit_link")
        font = self.textEdit_link.font()
        font.setPointSize(16)
        self.textEdit_link.setFont(font)
        self.label_rate = QtWidgets.QLabel(parent=self.centralwidget)
        self.label_rate.setGeometry(QtCore.QRect(390, 370, 161, 51))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.label_rate.setFont(font)
        self.label_rate.setObjectName("label_rate")
        self.label_knn = QtWidgets.QLabel(parent=self.centralwidget)
        self.label_knn.setGeometry(QtCore.QRect(120, 20, 571, 41))
        font = QtGui.QFont()
        font.setPointSize(20)
        self.label_knn.setFont(font)
        self.label_knn.setObjectName("label_knn")
        self.lineEdit_rate = QtWidgets.QLineEdit(parent=self.centralwidget)
        self.lineEdit_rate.setGeometry(QtCore.QRect(560, 370, 111, 51))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.lineEdit_rate.setFont(font)
        self.lineEdit_rate.setCursor(QtGui.QCursor(QtCore.Qt.CursorShape.ForbiddenCursor))
        self.lineEdit_rate.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.lineEdit_rate.setObjectName("lineEdit_rate")
        self.label_k = QtWidgets.QLabel(parent=self.centralwidget)
        self.label_k.setGeometry(QtCore.QRect(70, 280, 151, 41))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.label_k.setFont(font)
        self.label_k.setObjectName("label_k")
        self.label_train = QtWidgets.QLabel(parent=self.centralwidget)
        self.label_train.setGeometry(QtCore.QRect(70, 200, 341, 51))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.label_train.setFont(font)
        self.label_train.setObjectName("label_train")
        self.lineEdit_train = QtWidgets.QLineEdit(parent=self.centralwidget)
        self.lineEdit_train.setGeometry(QtCore.QRect(420, 210, 113, 41))
        self.lineEdit_train.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.lineEdit_train.setObjectName("lineEdit_train")
        font = self.lineEdit_train.font()
        font.setPointSize(14)
        self.lineEdit_train.setFont(font)
        self.lineEdit_k = QtWidgets.QLineEdit(parent=self.centralwidget)
        self.lineEdit_k.setGeometry(QtCore.QRect(230, 280, 113, 41))
        self.lineEdit_k.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.lineEdit_k.setObjectName("lineEdit_k")
        font = self.lineEdit_k.font()
        font.setPointSize(14)
        self.lineEdit_k.setFont(font)
        self.pushButton_ct = QtWidgets.QPushButton(parent=self.centralwidget)
        self.pushButton_ct.setGeometry(QtCore.QRect(160, 470, 201, 51))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.pushButton_ct.setFont(font)
        self.pushButton_ct.setCursor(QtGui.QCursor(QtCore.Qt.CursorShape.PointingHandCursor))
        self.pushButton_ct.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.pushButton_ct.setObjectName("pushButton_ct")
        self.pushButton_kt = QtWidgets.QPushButton(parent=self.centralwidget)
        self.pushButton_kt.setGeometry(QtCore.QRect(430, 470, 201, 51))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.pushButton_kt.setFont(font)
        self.pushButton_kt.setCursor(QtGui.QCursor(QtCore.Qt.CursorShape.PointingHandCursor))
        self.pushButton_kt.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.pushButton_kt.setObjectName("pushButton_kt")
        self.pushButton_backKnn = QtWidgets.QPushButton(parent=self.centralwidget)
        self.pushButton_backKnn.setGeometry(QtCore.QRect(70, 550, 121, 51))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.pushButton_backKnn.setFont(font)
        self.pushButton_backKnn.setCursor(QtGui.QCursor(QtCore.Qt.CursorShape.PointingHandCursor))
        self.pushButton_backKnn.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.pushButton_backKnn.setObjectName("pushButton_backKnn")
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

        self.pushButton_xn.clicked.connect(self.XacNhanClick)
        self.pushButton_ct.clicked.connect(self.ChiTietClick)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "MainWindow"))
        self.pushButton_xn.setText(_translate("MainWindow", "Xác nhận"))
        self.groupBox_link.setTitle(_translate("MainWindow", "Nhập đường dẫn đến file:"))
        self.label_rate.setText(_translate("MainWindow", "Tỉ lệ chính xác:"))
        self.label_knn.setText(_translate("MainWindow", "         K NEAREST NEIGHBORS VỚI IRIS.CSV"))
        self.label_k.setText(_translate("MainWindow", "Nhập hệ số K:"))
        self.label_train.setText(_translate("MainWindow", "Nhập số lượng phần tử trainning:"))
        self.pushButton_ct.setText(_translate("MainWindow", "Chi tiết"))
        self.pushButton_kt.setText(_translate("MainWindow", "Kiểm tra"))
        self.pushButton_backKnn.setText(_translate("MainWindow", "Quay lại"))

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

    def main(self, path):
        n = int(self.lineEdit_train.text())
        k = int(self.lineEdit_k.text())
        train_data, test_data = self.InputData(path, n)
        cout = 0
        for item in test_data:
            iris = self.KNearestNeighbor(train_data, item, k)
            result = self.FindResult(iris)
            if result == item[4]:
                cout = cout + 1
        rate = cout / (150 - n) * 100
        rate = round(rate, 0)
        return rate
    
    def XacNhanClick(self):
        path = self.textEdit_link.toPlainText()
        rt = self.main(path)
        self.lineEdit_rate.setText(str(int(rt)) + "%")

    def ChiTietClick(self):
        path = self.textEdit_link.toPlainText()
        n = int(self.lineEdit_train.text())
        k = int(self.lineEdit_k.text())
        train_data, test_data = self.InputData(path, n)
        chitiet_box = QtWidgets.QMessageBox()
        chitiet_box.setWindowTitle("Chi tiết kiểm tra")      
        KetQua = ""       
        for item in test_data:
            iris = self.KNearestNeighbor(train_data, item, k)
            result = self.FindResult(iris)
            KetQua = KetQua + f"Kiểm tra: {item[4]} => Kết quả: {result}\n" 
        chitiet_box.setInformativeText(KetQua)
        chitiet_box.setFixedSize(800, 1000)
        chitiet_box.exec()

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec())
