import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PyQt5 import QtWidgets, uic
from psp.ejercicio1.psp1 import RegresionLineal

class VentanaPSP1(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/ventana_psp_1.ui", self)
        self.show()
        self.boton_calcular.clicked.connect(self.botonCalcularClick)
        self.boton_caso1.clicked.connect(lambda: self.seleccionarCaso(1))
        self.boton_caso2.clicked.connect(lambda: self.seleccionarCaso(2))
        self.boton_caso3.clicked.connect(lambda: self.seleccionarCaso(3))
        self.boton_caso4.clicked.connect(lambda: self.seleccionarCaso(4))
        
        self.casos = {
            1: {
                'x': [130, 650, 99, 150, 128, 302, 95, 945, 368, 961],
                'y': [186, 699, 132, 272, 291, 331, 199, 1890, 788, 1601]
            },
            2: {
                'x': [130, 650, 99, 150, 128, 302, 95, 945, 368, 961],
                'y': [15, 69.9, 6.5, 22.4, 28.4, 65.9, 19.4, 198.7, 38.8, 138.2]
            },
            3: {
                'x': [163, 765, 141, 166, 137, 355, 136, 1206, 433, 1130],
                'y': [186, 699, 132, 272, 291, 331, 199, 1890, 788, 1601]
            },
            4: {
                'x': [163, 765, 141, 166, 137, 355, 136, 1206, 433, 1130],
                'y': [15, 69.9, 6.5, 22.4, 28.4, 65.9, 19.4, 198.7, 38.8, 138.2]
            }
        }
        
        self.caso_actual = 1
        
    def seleccionarCaso(self, caso):
        self.caso_actual = caso
        
    def botonCalcularClick(self):
        xk = int(self.edit_xk.text())
        datos = self.casos[self.caso_actual]
        listax = datos['x']
        listay = datos['y']
        
        reg = RegresionLineal(listax, listay, xk)
        reg.calcular()
        
        self.label_B1.setText(f"{reg.b1:.4f}")
        self.label_B0.setText(f"{reg.b0:.2f}")
        self.label_r.setText(f"{reg.r:.4f}")
        self.label_r2.setText(f"{reg.r2:.4f}")
        self.label_yk.setText(f"{reg.yk:.3f}")