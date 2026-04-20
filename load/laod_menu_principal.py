from PyQt5 import QtWidgets, uic
from load.laod_ventanapsp1 import VentanaPSP1
from load.laod_ventanapsp2 import VentanaPSP2

class MenuPrincipal(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/untitled.ui", self)
        self.showMaximized()
        self.actionPSP_1.triggered.connect(self.ingresarPSP1)
        self.actionPSP_2.triggered.connect(self.ingresarPSP2)
        self.actionSalir.triggered.connect(self.salir)

    def ingresarPSP1(self):
        vc = VentanaPSP1() 
        vc.exec()
        
    def ingresarPSP2(self):
        vs = VentanaPSP2() 
        vs.exec()
        
    def salir(self):
        self.close()