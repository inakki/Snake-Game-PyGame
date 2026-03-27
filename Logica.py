from Serpiente import Serpiente
from Comida import Comida

class Logica:
    def __init__(self):
        self.reset()

    def reset(self):
        self.puntos: int = 0
        self.fps: int = 5
        self.ultimoMovimiento: str = ""
        self.direccion_actual: str = "DERECHA"

    def res_GenerarComida(self, x: int, y: int, serpiente: Serpiente) -> bool:
        for i in serpiente.cuerpo:
            if i == [x, y]:
                return False
        return True
    
    def serpiente_crece(self, serpiente: Serpiente, comida: Comida) -> bool:
        if serpiente.cuerpo[0] == [comida.pos_X, comida.pos_Y]:
            return True
        return False
    
    def aumentar_puntos(self):
        self.puntos += 1
    
    def aumentar_velocidad(self):
        if self.puntos % 5 == 0 and self.puntos != 0:
            self.fps += 1
    
    def esta_viva(self, serpiente: Serpiente, ancho_juego: int, alto_juego: int, margen: int) -> bool:
        ancho_casillas = ancho_juego // margen
        alto_casillas = alto_juego // margen
        
        if serpiente.cuerpo[0][0] >= ancho_casillas or serpiente.cuerpo[0][0] < 0:
            return False
        
        if serpiente.cuerpo[0][1] >= alto_casillas or serpiente.cuerpo[0][1] < 0:
            return False
        
        for i in range(1, len(serpiente.cuerpo)):
            if serpiente.cuerpo[0] == serpiente.cuerpo[i]:
                return False
        return True

