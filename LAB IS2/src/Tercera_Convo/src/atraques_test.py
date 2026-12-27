from atraques import *

atraques= lee_atraques("src/Tercera_Convo/data/atraques.csv")
def test_lee_atraques():
    print(f"Número de registros leídos: {len(atraques)}")
    print(f"Los dos primeros son:")
    for i in range(0,2):
        print(f"\n{atraques[i]}")
    print(f"\nLos dos últimos registros son:")
    for i in range(-2,0):
        print(f"\n {atraques[i:]}")

def test_atraques_crucero():
    casos = [
        ("Costa Smeralda", None, None, None),
        ("Azamara Quest", "primera", date(2026, 1, 1), date(2026, 12, 31)),
        ("La Belle de Cadix", "suite", None, date(2026, 12, 31)),
        ("Symphony of the Seas", "balcon", date(2026, 1, 1), None)
    ]

    for crucero, clase, fecha_inicio, fecha_fin in casos:
        print("\nTEST atraques_crucero")

        print(f"Los atraques del crucero {crucero} y clase de alojamiento {clase} "
              f"entre {fecha_inicio} y {fecha_fin} son:")

        resultado = atraques_crucero(
            atraques, crucero, clase, fecha_inicio, fecha_fin
        )

        for puerto, fecha, pasajeros in resultado:
            print(f"{puerto} en fecha {fecha} y {pasajeros} pasajeros.")

def test_hay_conflicto_fechas_puerto():
    print("\nTEST hay_conflicto_fechas_puerto")

    resultado = hay_conflicto_fechas_puerto(
        atraques, "Puerto de Palma de Mallorca"
    )
    print(f"Hay conflicto de fechas en Puerto de Palma de Mallorca: {resultado}")

    print("\nTEST hay_conflicto_fechas_puerto")

    resultado = hay_conflicto_fechas_puerto(
        atraques, "Puerto de Sevilla"
    )
    print(f"Hay conflicto de fechas en Puerto de Sevilla: {resultado}")


def test_excursion_mas_popular_por_puerto()->None:
    
    print("\nTEST excursion_mas_popular")

    resultado = excursion_mas_popular_por_puerto(atraques)

    for puerto, excursion in resultado.items():
        print(f"En {puerto} la excursión más popular es {excursion}.")


def test_crucero_menor_tiempo_retorno() -> None:

    print("\nTEST crucero_menor_periodo_retorno")

    resultado = crucero_menor_tiempo_retorno(
        atraques, "Puerto de Barcelona"
    )

    if resultado is not None:
        crucero, dias = resultado
        print(f"El crucero con menor período de retorno a Puerto de Barcelona es: {crucero} con {dias} días.")
    else:
        print("No constan retornos del mismo crucero en Puerto de Barcelona")

    print("\nTEST crucero_menor_periodo_retorno")

    resultado = crucero_menor_tiempo_retorno(
        atraques, "Puerto de Sevilla"
    )

    if resultado is not None:
        crucero, dias = resultado
        print(f"El crucero con menor período de retorno a Puerto de Sevilla es: {crucero} con {dias} días.")
    else:
        print("No constan retornos del mismo crucero en Puerto de Sevilla")


if __name__=='__main__':
    test_lee_atraques()
    test_atraques_crucero()
    test_hay_conflicto_fechas_puerto()
    test_excursion_mas_popular_por_puerto()
    test_crucero_menor_tiempo_retorno()