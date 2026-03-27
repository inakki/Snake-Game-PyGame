import pygame
from Serpiente import Serpiente
from Comida import Comida
from Logica import Logica
from Colores import Colores

# Inicializo PyGame con sus configuraciones
pygame.init()

# VARIABLES
ejecutando: bool = True

# OBJETOS
serpiente = Serpiente()
comida = Comida()
logica = Logica()

# CONSTANTES
    # CAMBIAR PALETA DE COLORES
CLR_VENTANA: tuple = Colores.GRIS_OSCURO
CLR_AREA_JUEGO: tuple = Colores.GRIS_AMARILLO
CLR_CUADRICULA: tuple = Colores.GRIS_MEDIO
CLR_SERPIENTE: tuple = Colores.VERDE_OLIVA
CLR_FRUTA: tuple = Colores.ROJO_CORAL
CLR_TXT: tuple = Colores.GRIS_CLARO
CLR_OVER: tuple = Colores.NEGRO
CLR_TXT_OVER: tuple = Colores.ROJO
CLR_BTN_OVER: tuple = Colores.GRIS_OSCURO
CLR_BORDE_BTN_OVER: tuple = Colores.BLANCO
CLR_TXT_BTN_OVER: tuple = Colores.BLANCO

    # Constantes de la ventana principal
MARGEN: int = 20
ANCHO, ALTO = 800, 600
ALTO_ENCABEZADO: int = 100
TAM_CASILLA: int = 20
ANCHO_JUEGO = ANCHO - (MARGEN * 2) # * los 2 margenes, izq y derecho
ALTO_JUEGO = ALTO - ALTO_ENCABEZADO - (MARGEN*2)

    # Botones
BTN_REINICIO_RECT = pygame.Rect(0, 0, 100, 40) # x, y, ancho y alto
BTN_REINICIO_RECT.center = (ANCHO_JUEGO // 2 - 120, ALTO_JUEGO // 2 + 100) # en la mitad, 100 px mas abajo, y 120 px a la izquierda
BTN_SALIR_RECT = pygame.Rect(0, 0, 100, 40)
BTN_SALIR_RECT.center = (ANCHO // 2 + 120, ALTO_JUEGO // 2 + 100)

    # Constantes de coordenadas de puntos de anclaje (rects)
POS_TEXTO_PUNTOS: tuple = (700, 35)
POS_PUNTOS: tuple = (700, 75)
POS_TEXTO_VEL: tuple = (100, 35)
POS_VEL: tuple = (100, 75)
POS_TEXTO_TAMANIO: tuple = ((ANCHO // 2), 35)
POS_TAMANIO: tuple = (ANCHO // 2, 75)

pantalla = pygame.display.set_mode((ANCHO, ALTO)) # Tamaño de la pantalla
pygame.display.set_caption("Juego de la Serpiente") # Titulo de la ventana

# Area de juego
area_juego = pygame.Surface((ANCHO_JUEGO, ALTO_JUEGO))

# Game Over
game_over = pygame.Surface((ANCHO_JUEGO, ALTO_JUEGO))

# Inicializo cosas de pygame
fuente = pygame.font.SysFont("Arial", 30) # Tipo y tamaño del texto
fuente_little = pygame.font.SysFont("Arial", 20)
reloj = pygame.time.Clock() # ralentiza el programa para que no termine en 1 ms

# BUCLE PRINCIPAL
while ejecutando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT: # Cuando se le da a la X de la ventana se termina la ejecucion
            ejecutando = False

        if evento.type == pygame.KEYDOWN: # detecta cnd se hunde la tecla
            match evento.key:
                case pygame.K_w | pygame.K_UP: # Arriba
                    if logica.direccion_actual != "ABAJO":
                        logica.ultimoMovimiento = "ARRIBA"

                case pygame.K_a | pygame.K_LEFT: # Izquierda
                    if logica.direccion_actual != "DERECHA":
                        logica.ultimoMovimiento = "IZQUIERDA"

                case pygame.K_s | pygame.K_DOWN: # Abajo
                    if logica.direccion_actual != "ARRIBA":
                        logica.ultimoMovimiento = "ABAJO"

                case pygame.K_d | pygame.K_RIGHT: # Derecha
                    if logica.direccion_actual != "IZQUIERDA":
                        logica.ultimoMovimiento = "DERECHA"
        
        if evento.type == pygame.MOUSEBUTTONDOWN:
            if evento.button == 1: # 1 es el boton izquierdo del raton
                pos_raton: tuple = pygame.mouse.get_pos()
                raton_ajustado = (pos_raton[0] - MARGEN, pos_raton[1] - (ALTO_ENCABEZADO + MARGEN)) # se ajusta a las coords del area de juego, ya que mouse get_pos devuelve las coords de la pantalla global

                if BTN_REINICIO_RECT.collidepoint(raton_ajustado):
                    serpiente.reset()
                    comida.reset()
                    logica.reset()
                elif BTN_SALIR_RECT.collidepoint(raton_ajustado):
                    ejecutando = False
            
    # LÓGICA -> La parte Logica se ejecuta cada tick del reloj, si se metiese en la gestion de eventos, solo se ejecutaria cada vez que presionas una tecla
    if logica.esta_viva(serpiente, ANCHO_JUEGO, ALTO_JUEGO, MARGEN):
        match logica.ultimoMovimiento:
            case "ARRIBA":
                serpiente.moverArriba()

            case "ABAJO":
                serpiente.moverAbajo()

            case "DERECHA":
                serpiente.moverDerecha()

            case "IZQUIERDA":
                serpiente.moverIzquierda()
        
        logica.direccion_actual = logica.ultimoMovimiento if logica.ultimoMovimiento != "" else logica.direccion_actual # Se tiene que poner esta variable para que no haya un bug de al pulsar rapidamente varias teclas
        # a la vez, y al estar en tan pocos FPS, ocurre que se cambian los valores de la variable ultimo movimiento, la serpiente no llega a 
        # moverse y puede entrar en una direccion prohibida suicidandose. Operador ternario en python
    
    if logica.serpiente_crece(serpiente, comida):
        serpiente.aumentar_cuerpo()
        logica.aumentar_puntos()
        logica.aumentar_velocidad()
        comida.consumida = True

    if comida.consumida:
        while True:
            comida.generarComida(ANCHO_JUEGO, ALTO_JUEGO, TAM_CASILLA)

            if logica.res_GenerarComida(comida.pos_X, comida.pos_Y, serpiente):
                comida.consumida = False
                break

# DIBUJADO
# Pantalla Principal
    pantalla.fill(CLR_VENTANA) # Cambio el color del fondo de la ventana

    # Renderizo el texto
    textPuntos_surf = fuente.render("Puntos", True, CLR_TXT) # Pongo lo que quiero que salga y el color, True para que no salga pixelado
    textPuntos_rect = textPuntos_surf.get_rect(center = POS_TEXTO_PUNTOS) # creo un ancla para que este centrado en la parte de arriba

    puntos_surf = fuente.render(f"{logica.puntos}", True, CLR_TXT)
    puntos_rect = puntos_surf.get_rect(center = POS_PUNTOS)

    text_velocidad_surf = fuente.render("Velocidad", True, CLR_TXT)
    text_velocidad_rect = text_velocidad_surf.get_rect(center = POS_TEXTO_VEL)

    velocidad_surf = fuente.render(f"{(logica.fps - 5) + 1}", True, CLR_TXT) 
    velocidad_rect = velocidad_surf.get_rect(center = POS_VEL)

    text_tamanio_surf = fuente.render("Tamaño", True, CLR_TXT)
    text_tamanio_rect = text_tamanio_surf.get_rect(center = POS_TEXTO_TAMANIO)

    tamanio_surf = fuente.render(f"{serpiente.dime_tamanio()}", True, CLR_TXT)
    tamanio_rect = tamanio_surf.get_rect(center = POS_TAMANIO)

    # Dibuja lo que le paso
    pantalla.blit(textPuntos_surf, textPuntos_rect) # Pone el texto en la pantalla
    pantalla.blit(puntos_surf, puntos_rect)

    pantalla.blit(text_velocidad_surf, text_velocidad_rect)
    pantalla.blit(velocidad_surf, velocidad_rect)

    pantalla.blit(text_tamanio_surf, text_tamanio_rect)
    pantalla.blit(tamanio_surf, tamanio_rect)
    
# Area Juego
    area_juego.fill((CLR_AREA_JUEGO))

    # Dibujo las lineas de la cuadricula
    for vertical in range(0, area_juego.get_width(), TAM_CASILLA): # Lineas verticales
        pygame.draw.line(area_juego, CLR_CUADRICULA, (vertical, 0), (vertical, ALTO_JUEGO)) # donde se dibuja, color, inicio, fin

    for horizontal in range(0, area_juego.get_height(), TAM_CASILLA): # Lineas horizontales
        pygame.draw.line(area_juego, CLR_CUADRICULA, (0, horizontal), (ANCHO_JUEGO, horizontal))
    
    # Dibujo la comida
    pygame.draw.rect(area_juego, CLR_FRUTA, (comida.pos_X * MARGEN, comida.pos_Y * MARGEN, TAM_CASILLA, TAM_CASILLA)) 

    # Dibujo la Serpiente
    for segmento in serpiente.cuerpo:
        pygame.draw.rect(area_juego, CLR_SERPIENTE, ((segmento[0] * MARGEN), (segmento[1] * MARGEN), TAM_CASILLA, TAM_CASILLA)) # donde se dibuja, color, pixeles de x, pixeles de y, ancho y alto

# Game Over
    if not logica.esta_viva(serpiente, ANCHO_JUEGO, ALTO_JUEGO, MARGEN):
        game_over.fill((CLR_OVER))
        game_over.set_alpha(150) # esto va de 0 a 255, siendo 0 transparente y 255 opaco

        area_juego.blit(game_over, (0, 0)) # pega el surface en la posicion 0, 0 del area de juego sobreponiendo todo

        # Renderizado, encuadrado de texto y creacion de botones 
        text_gameover_surf = fuente.render("Game Over", True, CLR_TXT_OVER)
        text_gameover_rect = text_gameover_surf.get_rect(center=(ANCHO_JUEGO // 2, ALTO_JUEGO // 2))

        pygame.draw.rect(area_juego, CLR_BTN_OVER, BTN_REINICIO_RECT)
        pygame.draw.rect(area_juego, CLR_BORDE_BTN_OVER, BTN_REINICIO_RECT, 2) # le pone un borde blanco encima del rect

        txt_reiniciar_surf = fuente_little.render("Reiniciar", True, CLR_TXT_BTN_OVER)
        reiniciar_rect = txt_reiniciar_surf.get_rect(center=BTN_REINICIO_RECT.center)

        pygame.draw.rect(area_juego, CLR_BTN_OVER, BTN_SALIR_RECT)
        pygame.draw.rect(area_juego, CLR_BORDE_BTN_OVER, BTN_SALIR_RECT, 2)

        txt_salir_surf = fuente_little.render("Salir", True, CLR_TXT_BTN_OVER)
        salir_rect = txt_salir_surf.get_rect(center=BTN_SALIR_RECT.center)

        # Dibujado
        area_juego.blit(text_gameover_surf, text_gameover_rect)
        area_juego.blit(txt_reiniciar_surf, reiniciar_rect)
        area_juego.blit(txt_salir_surf, salir_rect)

    pantalla.blit(area_juego, (MARGEN, ALTO_ENCABEZADO + MARGEN)) # aqui lo que hace es, con el 1º parametro, desplaza 20 px a la
    # derecha desde la esquina superior izquierda, luego con encabezado + margen (120 px) desplaza el alto 120 px abajo, por tanto
    # se centra automaticamente

    pygame.display.flip() # Actualiza los cambios para que se vea por pantalla
    reloj.tick(logica.fps)