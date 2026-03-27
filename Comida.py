import random

class Comida:
    def __init__(self):
        self.reset()
    
    def reset(self):
        self.pos_X: int = 0
        self.pos_Y: int = 0
        self.consumida: bool = True

    def generarComida(self, ancho: int, alto: int, TAM_CASILLA: int):
        self.pos_X = random.randint(0, (ancho // TAM_CASILLA) - 1)
        self.pos_Y = random.randint(0, (alto // TAM_CASILLA) - 1)

    
