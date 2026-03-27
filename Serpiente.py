
class Serpiente:
    def __init__(self):
        self.reset()
    
    def reset(self):
        self.cuerpo: list = [[19, 11], [18, 11]]
        self.segmento_eliminado: list
    
    def moverDerecha(self):
        self.cuerpo.insert(0, [(self.cuerpo[0][0] + 1), self.cuerpo[0][1]])
        self.segmento_eliminado = self.cuerpo.pop()

    def moverArriba(self):
        self.cuerpo.insert(0, [self.cuerpo[0][0], (self.cuerpo[0][1] - 1)])
        self.segmento_eliminado = self.cuerpo.pop()
    
    def moverAbajo(self):
        self.cuerpo.insert(0, [self.cuerpo[0][0], (self.cuerpo[0][1] + 1)])
        self.segmento_eliminado = self.cuerpo.pop()
    
    def moverIzquierda(self):
        self.cuerpo.insert(0, [(self.cuerpo[0][0] - 1), self.cuerpo[0][1]])
        self.segmento_eliminado = self.cuerpo.pop()

    def aumentar_cuerpo(self):
        self.cuerpo.append(self.segmento_eliminado)

    def dime_tamanio(self) -> int:
        return len(self.cuerpo)

