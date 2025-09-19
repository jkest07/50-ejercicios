import math
class Coordenada:
    def __init__(self, x_fsc, y_onw):
        self.x_fsc = x_fsc
        self.y_onw = y_onw

    def distancia(self, otra):
        return math.hypot(self.x_fsc - otra.x_fsc, self.y_onw - otra.y_onw)

if __name__ == "__main__":
    p1 = Coordenada(49,30)
    p2 = Coordenada(33,14)
    print("Distancia:", p1.distancia(p2))
