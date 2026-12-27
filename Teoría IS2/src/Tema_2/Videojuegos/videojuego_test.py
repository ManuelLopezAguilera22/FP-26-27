from videojuegos import *
def test_lectura_juego():
    listado_datos=lectura_juego("data/videojuegos.csv")
    print(listado_datos[0])

test_lectura_juego()