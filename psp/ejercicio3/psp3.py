import math

class BusquedaX(object):
    def __init__(self, dof, p, x):
        self.dof = dof
        self.p = p
        self.x = x
        self.tol = 0.000001
        self.d = 0.5
        self.x_final = 0
        self.p_calculada = 0
        
    def funcion_F(self, x_val):
        gamma_num = math.gamma((self.dof + 1) / 2)
        gamma_den = math.gamma(self.dof / 2)
        coef = gamma_num / (((self.dof * math.pi)**0.5) * gamma_den)
        base = 1 + (x_val**2 / self.dof)
        exponente = -(self.dof + 1) / 2
        return coef * (base ** exponente)
    
    def calcular_simpson(self, x_final):
        num_seg = 10000
        if num_seg % 2 != 0:
            num_seg = num_seg + 1
            
        W = x_final / num_seg
        
        suma_impares = 0
        for i in range(1, num_seg, 2):
            suma_impares += self.funcion_F(i * W)
            
        suma_pares = 0
        for i in range(2, num_seg - 1, 2):
            suma_pares += self.funcion_F(i * W)
            
        F_0 = self.funcion_F(0)
        F_x = self.funcion_F(x_final)
        
        return (W / 3) * (F_0 + 4 * suma_impares + 2 * suma_pares + F_x)
    
    def calcular(self):
        error_signo_anterior = 0
        iteracion = 0
        max_iteraciones = 10000
        
        while iteracion < max_iteraciones:
            self.p_calculada = self.calcular_simpson(self.x)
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