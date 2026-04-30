import math

class IntervaloPrediccion(object):
    def __init__(self, listax, listay, xk):
        self.listax = listax
        self.listay = listay
        self.xk = xk
        self.n = len(listax)
        self.dof = self.n - 2
        self.b0 = 0
        self.b1 = 0
        self.yk = 0
        self.x_avg = 0
        self.r = 0
        self.r2 = 0
        self.tail_area = 0
        self.sigma = 0
        self.rango = 0
        self.upi = 0
        self.lpi = 0
        
    def calcular_regresion(self):
        n = self.n
        sumax = sum(self.listax)
        sumay = sum(self.listay)
        sumax2 = sum([x**2 for x in self.listax])
        sumay2 = sum([y**2 for y in self.listay])
        sumaxy = sum([self.listax[i] * self.listay[i] for i in range(n)])
        
        self.x_avg = sumax / n
        y_avg = sumay / n
        
        self.b1 = (sumaxy - (n * self.x_avg * y_avg)) / (sumax2 - (n * self.x_avg**2))
        self.b0 = y_avg - self.b1 * self.x_avg
        self.yk = self.b0 + self.b1 * self.xk
        
        numerador_r = (n * sumaxy) - (sumax * sumay)
        denominador_r = math.sqrt(((n * sumax2) - sumax**2) * ((n * sumay2) - sumay**2))
        self.r = numerador_r / denominador_r
        self.r2 = self.r ** 2
    
    def funcion_F(self, x_val, dof):
        gamma_num = math.gamma((dof + 1) / 2)
        gamma_den = math.gamma(dof / 2)
        coef = gamma_num / (((dof * math.pi)**0.5) * gamma_den)
        base = 1 + (x_val**2 / dof)
        exponente = -(dof + 1) / 2
        return coef * (base ** exponente)
    
    def calcular_simpson(self, x_final, dof):
        num_seg = 10000
        if num_seg % 2 != 0:
            num_seg = num_seg + 1
            
        W = x_final / num_seg
        
        suma_impares = 0
        for i in range(1, num_seg, 2):
            suma_impares += self.funcion_F(i * W, dof)
            
        suma_pares = 0
        for i in range(2, num_seg - 1, 2):
            suma_pares += self.funcion_F(i * W, dof)
            
        F_0 = self.funcion_F(0, dof)
        F_x = self.funcion_F(x_final, dof)
        
        return (W / 3) * (F_0 + 4 * suma_impares + 2 * suma_pares + F_x)
    
    def buscar_t_valor(self, p, dof):
        x = 1.0
        d = 0.5
        tol = 0.00001
        error_signo_anterior = 0
        max_iteraciones = 10000
        
        for iteracion in range(max_iteraciones):
            p_calculada = self.calcular_simpson(x, dof)
            error_signo = p - p_calculada
            error_sin_signo = abs(error_signo)
            
            if error_sin_signo < tol:
                break
            
            if iteracion > 0:
                producto_signos = error_signo_anterior * error_signo
                if producto_signos < 0:
                    d = d / 2
            
            if p_calculada < p:
                x = x + d
            else:
                x = x - d
            
            error_signo_anterior = error_signo
        
        return x
    
    def calcular_sigma(self):
        suma_cuadrados = 0
        for i in range(self.n):
            yi_pred = self.b0 + self.b1 * self.listax[i]
            suma_cuadrados += (self.listay[i] - yi_pred)**2
        
        self.sigma = math.sqrt(suma_cuadrados / self.dof)
    
    def calcular_rango(self, t_valor):
        suma_xi_cuadrados = sum([(x - self.x_avg)**2 for x in self.listax])
        factor = math.sqrt(1 + (1/self.n) + ((self.xk - self.x_avg)**2 / suma_xi_cuadrados))
        self.rango = t_valor * self.sigma * factor
    
    def calcular(self):
        self.calcular_regresion()
        self.calcular_sigma()
        
        p_valor = 0.35
        t_valor = self.buscar_t_valor(p_valor, self.dof)
        
        p_calculada = self.calcular_simpson(t_valor, self.dof)
        self.tail_area = abs(p_valor - p_calculada)
        
        self.calcular_rango(t_valor)
        self.upi = self.yk + self.rango
        self.lpi = self.yk - self.rango