import math

class RegresionLineal(object):
    def __init__(self, listax, listay, xk):
        self.listax = listax
        self.listay = listay
        self.xk = xk
        self.n = len(listax)
        self.b1 = 0
        self.b0 = 0
        self.r = 0
        self.r2 = 0
        self.yk = 0
        
    def calcular(self):
        sumax = sum(self.listax)
        sumay = sum(self.listay)
        sumax2 = sum([x**2 for x in self.listax])
        sumay2 = sum([y**2 for y in self.listay])
        sumaxy = sum([self.listax[i] * self.listay[i] for i in range(self.n)])
        
        xavg = sumax / self.n
        yavg = sumay / self.n

        self.b1 = (sumaxy - (self.n * xavg * yavg)) / (sumax2 - (self.n * xavg**2))
        
        self.b0 = yavg - self.b1 * xavg
        
        numerador = (self.n * sumaxy) - (sumax * sumay)
        denominador = math.sqrt(((self.n * sumax2) - sumax**2) * ((self.n * sumay2) - sumay**2))
        self.r = numerador / denominador
        
        self.r2 = self.r ** 2
        
        self.yk = self.b0 + self.b1 * self.xk