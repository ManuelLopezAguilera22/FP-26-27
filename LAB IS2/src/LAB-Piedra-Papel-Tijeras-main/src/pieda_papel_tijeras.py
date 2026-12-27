import random




def ordenador_decide_jugada():
    ''' 
    Elige aleatoriamente entre piedra, papel o tijeras y devuelve la elección.     
    '''
    opciones= ["piedra","papel","tijeras"]
    res=random.choice(opciones)
    return res

def usuario_decide_jugada():
    ''' 
    Pide al usuario que elija entre piedra, papel o tijeras y devuelve la elección.     
    '''
    eleccion_usuario = input("Elige piedra, papel o tijeras: ") 
    while eleccion_usuario not in ["piedra","papel","tijeras"]:
        eleccion_usuario=input("Opcion no válida, porfavor elige piedra, papel o tijeras: ")
    return eleccion_usuario.lower()

def determina_ganador(jugada_usuario, jugada_ordenador):
    res = None
    if jugada_usuario == jugada_ordenador:
        res = 0
    elif jugada_usuario == "piedra" and jugada_ordenador == "tijeras":
        res = 1
    elif jugada_usuario == "tijeras" and jugada_ordenador == "papel":
        res = 1
    elif  jugada_usuario == "papel" and jugada_ordenador == "piedra":
        res = 1
    else:
        res = -1
    return res

