from sevici import *

#print(listado)

def test_total_bicis_disponibles()->None:
    listado=lee_datos('data/estaciones.csv','UTF-8')
    print(total_bicis_disponibles(listado))

def test_media_bicis_disponibles()->None:
    listado=lee_datos('data/estaciones.csv','UTF-8')
    print(media_bicis_disponible(listado))

def test_estaciones_sin_bicis()->None:
    listado=lee_datos('data/estaciones.csv','UTF-8')
    print("Las estaciones sin bicis son ", estaciones_sin_bicis(listado))

def test_estaciones_con_mas_bicis()->None:
    listado=lee_datos('data/estaciones.csv','UTF-8')
    print(estacion_con_mas_bicis(listado))

def test_estaciones_con_menos_bicis()->None:
    listado=lee_datos('data/estaciones.csv','UTF-8')
    print(estacion_con_menos_bicis(listado))



if __name__== "__main__":
    test_total_bicis_disponibles()
    test_media_bicis_disponibles()
    test_estaciones_sin_bicis()
    test_estaciones_con_mas_bicis()
    test_estaciones_con_menos_bicis()
    print(media_bornetas_vacias(lee_datos('data/estaciones.csv','UTF-8')))