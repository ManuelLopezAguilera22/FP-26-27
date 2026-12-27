from actuciones1 import *
actuaciones = lee_actuaciones("src/simulacro/alumno/data/actuaciones.csv")

def test_lee_actuaciones()->None:
    print(f"Numero de registros leidos: {len(actuaciones)}")
    print(f"Los dos primeros registros son:")
    print(f"\n{actuaciones[:2]}")
    print(f"\n Los dos ultimos registros son:")
    print(f"\n{actuaciones[-2:]}")


def test_actuaciones_artistas()->None:
    res1=actuaciones_artista(actuaciones,"Marea Alta",None , None)
    print(f"\n{res1}")
    res2=actuaciones_artista(actuaciones,"Luna Carmesí",date(2026,1,1),date(2026,12,31))
    print(f"\n{res2}")
    res3=actuaciones_artista(actuaciones,"Hielo y Ceniza", None,date(2026,8,31))
    print(f"\n{res3}")
    res4=actuaciones_artista(actuaciones,"Los Faros del Sur",date(2026,10,1),None)
    print(f"\n{res4}")

def test_hay_conflicto_agenda_artista()->None:
    res1=hay_conflicto_agenda_artista(actuaciones,"Kora Vance")
    res2=hay_conflicto_agenda_artista(actuaciones,"Luna Carmesí")
    print(f"\n{res1}")
    print(f"\n{res2}")

def test_telonero_mas_frecuente()->None:
    res1=telonero_mas_frecuente(actuaciones,0.0)
    print(res1)

    res2=telonero_mas_frecuente(actuaciones,90.0)
    print(res2)

def test_artista_mayor_tiempo_retorno() -> None:

    print("\nTEST artista_mayor_tiempo_retorno")

    resultado = artista_mayor_tiempo_retorno(actuaciones, "Roig Arena")

    if resultado is not None:
        artista, dias = resultado
        print(f"El artista con mayor tiempo de retorno a Roig Arena es: {artista} con {dias} días.")
    else:
        print("No constan retornos del mismo artista a Roig Arena.")

    print("\nTEST artista_mayor_tiempo_retorno")

    resultado = artista_mayor_tiempo_retorno(actuaciones, "Auditorio Rocío Jurado")

    if resultado is not None:
        artista, dias = resultado
        print(f"El artista con mayor tiempo de retorno a Auditorio Rocío Jurado es: {artista} con {dias} días.")
    else:
        print("No constan retornos del mismo artista a Auditorio Rocío Jurado.")


if __name__=='__main__':
        test_lee_actuaciones()
        print(f" \n ")
        test_actuaciones_artistas()
        
        test_hay_conflicto_agenda_artista()
        print(f" \n ")
        test_telonero_mas_frecuente()
        print(f" \n ")
        test_artista_mayor_tiempo_retorno()