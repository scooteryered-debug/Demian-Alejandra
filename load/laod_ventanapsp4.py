from PyQt5 import QtWidgets, uic
from psp.ejercicio4.psp4 import IntervaloPrediccion

class VentanaPSP4(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/ventana_psp_4.ui", self)
        self.show()
        self.boton_calcular.clicked.connect(self.botonCalcularClick)
        
    def botonCalcularClick(self):
        listax = [130, 650, 99, 150, 128, 302, 95, 945, 368, 961]
        listay = [186, 699, 132, 272, 291, 331, 199, 1890, 788, 1601]
        xk = 386
        intervalo = IntervaloPrediccion(listax, listay, xk)
        intervalo.calcular()
        self.label_r.setText(f"{intervalo.r:.9f}")
        self.label_r2.setText(f"{intervalo.r2:.8f}")
        self.label_tail.setText(f"{intervalo.tail_area:.8f}")
        self.label_b0.setText(f"{intervalo.b0:.8f}")
        self.label_b1.setText(f"{intervalo.b1:.9f}")
        self.label_yk.setText(f"{intervalo.yk:.7f}")
        self.label_rango.setText(f"{intervalo.rango:.7f}")
        self.label_upi.setText(f"{intervalo.upi:.7f}")
        self.label_lpi.setText(f"{intervalo.lpi:.6f}")