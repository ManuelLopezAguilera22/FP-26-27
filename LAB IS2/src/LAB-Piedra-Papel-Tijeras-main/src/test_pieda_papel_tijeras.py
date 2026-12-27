from pieda_papel_tijeras import *

def test_ordenador_decide_jugada():
    '''
    Test para la función ordenador_decide_jugada.
    '''
    print("Testeando ordenador_decide_jugada...")
    eleccion = ordenador_decide_jugada()
    print("El ordenador eligió:", eleccion)
    print()

def test_usuario_decide_jugada():
    '''
    Test para la función usuario_decide_jugada.
    '''
    print("Testeando usuario_decide_jugada...")
    eleccion = usuario_decide_jugada()
    print("El usuario eligió:", eleccion)
    print()

def test_determina_ganador(eleccion_usuario, eleccion_ordenador):
    '''
    Test para la función determina_ganador.
    '''
    print("Testeando determina_ganador...")        
    print(f"Jugador: {eleccion_usuario} vs. Ordenador: {eleccion_ordenador}")
    resultado = determina_ganador(eleccion_usuario, eleccion_ordenador)
    print("Resultado:", resultado)
    print()

def jugar_ronda():
    n:int= 0
    print("Hola , Bienvenido a la Ludopatía 😁😁")
    Bot=ordenador_decide_jugada()
    user=usuario_decide_jugada()
    print("La elección del Bot es ", Bot)
    ganador=determina_ganador(user,Bot)
    if ganador==1:
        print(f"Usted ganó la ronda con {ganador} punto")
    elif ganador==0:
        print(f"Habeis quedao empate cin {ganador} puntos")
    else:
        print(f"Has perdío pringao, resultado es {ganador} punto")


def jugar_torneo(n:int)->None:
    ganadas_usuario, ganadas_ordenador= 0,0
    while ganadas_ordenador <=n and ganadas_usuario <=n:
        Bot=ordenador_decide_jugada()
        user=usuario_decide_jugada()
        print("La elección del Bot es ", Bot)
        ganador=determina_ganador(user,Bot)
        if ganador==1:
                print(f"Usted ganó la ronda con {ganador} punto")
                ganadas_usuario+=1
        elif ganador==0:
                print(f"Habeis quedao empate con {ganador} puntos")
        elif ganador==-1:
                print(f"Has perdío pringao, resultado es {ganador} punto")
                ganadas_ordenador+=1
    if ganadas_usuario> ganadas_ordenador:
         print("HAS GANAOOOOOOOOO")
    else:
         print("Vaya, a la proxima")

# Función principal
if __name__ == "__main__":
    #test_ordenador_decide_jugada()
    #test_usuario_decide_jugada()
    #test_determina_ganador("piedra", "tijeras")
    #test_determina_ganador("piedra", "papel")
    #test_determina_ganador("piedra", "piedra")
    #test_determina_ganador("tijeras", "tijeras")
    #test_determina_ganador("tijeras", "papel")
    #test_determina_ganador("tijeras", "piedra")
    #test_determina_ganador("papel", "tijeras")
    #test_determina_ganador("papel", "papel")
    #test_determina_ganador("papel", "piedra")
    jugar_torneo(3)