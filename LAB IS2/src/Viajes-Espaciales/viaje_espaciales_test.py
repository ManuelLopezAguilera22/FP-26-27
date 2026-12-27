from viaje_espaciales import *

def test_calculo_dias_trayecto():

    kilometros=input("Dame los kilometros en Km: ")
    kilometros=float(kilometros)

    velocidad=input("Dame la velocidad en Km/h: ")
    velocidad=float(velocidad) 
    tiempo_dias=calculo_dias_trayecto(kilometros,velocidad)
    print(f"Tardarías {tiempo_dias} días  en llegar ")

test_calculo_dias_trayecto()

def test_puede_viajar():
    edad=int(input(" Introduzca su edad en años:"))
    estado_fisico=int(input("Introduzca su estado físico del 1 al 10: "))
    resultado=puede_viajar(edad,estado_fisico)

test_puede_viajar()

def test_cuanto_se_tarda()->float:
    cuanto_se_tarda()

test_cuanto_se_tarda()

def test_simula_calculos_dias():
    opcion= 's'
    while  opcion == 's':
        test_calculo_dias_trayecto()
        opcion=input("Quiere uestd seguir Trabajando [s/n]")

test_simula_calculos_dias()