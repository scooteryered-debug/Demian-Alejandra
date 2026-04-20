import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PyQt5 import QtWidgets, uic
from psp.ejercicio2.psp2 import Simpson

class VentanaPSP2(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/ventana_psp_2.ui", self)
        self.show()
        self.boton_calcular.clicked.connect(self.botonCalcularClick)
        
    def botonCalcularClick(self):
        dof = int(self.edit_dof.text())
        x = float(self.edit_x.text())
        num_seg = int(self.edit_num_seg.text())
        
        simp = Simpson(dof, x, num_seg)
        simp.calcular()
        
        self.label_resultado.setText(f"{simp.resultado:.9f}")