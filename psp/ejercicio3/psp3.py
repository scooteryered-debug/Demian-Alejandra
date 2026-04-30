import math
from psp.ejercicio2.psp2 import Simpson

class BusquedaX(Simpson):
    def __init__(self, dof, p, x):
        super().__init__(dof, x, 10000)
        self.p = p
        self.tol = 0.00001
        self.d = 0.5
        self.x_final = 0
        self.p_calculada = 0
        
    def calcular_integral(self, x_valor):
        self.x = x_valor
        super().calcular()
        return self.resultado
        
    def buscar_t_valor(self):
        error_signo_anterior = 0
        iteracion = 0
        max_iteraciones = 10000
        
        while iteracion < max_iteraciones:
            self.p_calculada = self.calcular_integral(self.x)
            error_signo = self.p - self.p_calculada
            error_sin_signo = abs(error_signo)
            
            if error_sin_signo < self.tol:
                break
            
            if iteracion > 0:
                producto_signos = error_signo_anterior * error_signo
                if producto_signos < 0:
                    self.d = self.d / 2
            
            if self.p_calculada < self.p:
                self.x = self.x + self.d
            else:
                self.x = self.x - self.d
            
            error_signo_anterior = error_signo
            iteracion += 1
        
        self.x_final = self.x
        return self.x_final
    
    def calcular(self):
        self.buscar_t_valor()
        return self.x_final