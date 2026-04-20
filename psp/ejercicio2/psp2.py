import math

class Simpson(object):
    def __init__(self, dof, x, num_seg):
        self.dof = dof
        self.x = x
        self.num_seg = num_seg
        self.resultado = 0
        
    def funcion_F(self, x_val):
        gamma_num = math.gamma((self.dof + 1) / 2)
        gamma_den = math.gamma(self.dof / 2)
        coef = gamma_num / (((self.dof * math.pi)**0.5) * gamma_den)
        base = 1 + (x_val**2 / self.dof)
        exponente = -(self.dof + 1) / 2
        return coef * (base ** exponente)
    
    def calcular(self):
        if self.num_seg % 2 != 0:
            self.num_seg = self.num_seg + 1
            
        W = self.x / self.num_seg
        
        suma_impares = 0
        for i in range(1, self.num_seg, 2):
            suma_impares += self.funcion_F(i * W)
            
        suma_pares = 0
        for i in range(2, self.num_seg - 1, 2):
            suma_pares += self.funcion_F(i * W)
            
        F_0 = self.funcion_F(0)
        F_x = self.funcion_F(self.x)
        
        self.resultado = (W / 3) * (F_0 + 4 * suma_impares + 2 * suma_pares + F_x)