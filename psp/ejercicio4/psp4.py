import math
from psp.ejercicio1.psp1 import RegresionLineal
from psp.ejercicio3.psp3 import BusquedaX

class IntervaloPrediccion(RegresionLineal):
    def __init__(self, listax, listay, xk):
        super().__init__(listax, listay, xk)
        self.dof = self.n - 2
        self.sigma = self.t_valor = self.rango = self.upi = self.lpi = self.tail_area = 0

    def calcular(self):
        super().calcular()
        errores = [(self.listay[i] - (self.b0 + self.b1 * self.listax[i]))**2 for i in range(self.n)]
        self.sigma = math.sqrt(sum(errores) / self.dof)
        buscador = BusquedaX(self.dof, 0.35, 1.0)
        self.t_valor = buscador.calcular()
        buscador.calcular_integral(self.t_valor)
        self.tail_area = abs(0.35 - buscador.resultado)
        x_avg = sum(self.listax) / self.n
        sum_sq_diff = sum((x - x_avg)**2 for x in self.listax)
        factor = math.sqrt(1 + (1/self.n) + ((self.xk - x_avg)**2 / sum_sq_diff))
        self.rango = self.t_valor * self.sigma * factor
        
        self.upi = self.yk + self.rango
        self.lpi = self.yk - self.rango