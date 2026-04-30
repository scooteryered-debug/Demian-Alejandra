from PyQt5 import QtWidgets, uic
from psp.ejercicio3.psp3 import BusquedaX

class VentanaPSP3(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/ventana_psp_3.ui", self)
        self.show()
        self.boton_calcular.clicked.connect(self.botonCalcularClick)
        
    def botonCalcularClick(self):
        dof = int(self.edit_dof.text())
        p = float(self.edit_p.text())
        x = float(self.edit_x.text())
        
        busqueda = BusquedaX(dof, p, x)
        busqueda.calcular()
        
        self.label_resultado.setText(f"{busqueda.x_final:.5f}")