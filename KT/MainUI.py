from PyQt6 import QtCore, QtGui, QtWidgets
import sys
import KNNHome, KNNTest, KmeansUI, Main

ui = ''
app = QtWidgets.QApplication(sys.argv)
MainWindow = QtWidgets.QMainWindow()

def MainUII():
    global ui
    ui = Main.Ui_MainWindow()
    ui.setupUi(MainWindow)
    ui.pushButton_KM.clicked.connect(KMeansUI)
    ui.pushButton_KNN.clicked.connect(KNNHomeUI)
    MainWindow.show()

def KNNHomeUI():
    global ui
    ui = KNNHome.Ui_MainWindow()
    ui.setupUi(MainWindow)
    ui.pushButton_kt.clicked.connect(KNNTestUI)
    ui.pushButton_backKnn.clicked.connect(MainUII)
    MainWindow.show()

def KNNTestUI():
    global ui
    ui = KNNTest.Ui_MainWindow()
    ui.setupUi(MainWindow)
    ui.pushButton_back.clicked.connect(KNNHomeUI)
    MainWindow.show()

def KMeansUI():
    global ui
    ui = KmeansUI.Ui_MainWindow()
    ui.setupUi(MainWindow)
    ui.pushButton_backKm.clicked.connect(MainUII)
    MainWindow.show()

def main():
    MainUII()
    sys.exit(app.exec())

if __name__ == '__main__':
    main()

    