from carreras import *
carreras = lee_carreras("src/examen1/carreras_populares/data/carreras.csv")


def test_lee_carreras()->None:
    print(f"TEST lee_carreras")
    print(f"Número de registros leídos: {len(carreras)}")
    print(f"\n Los dos primeros registros son")
    for x in range(0,2):
        print(f"\n{carreras[x]}")

    for x in range(-2,0):
        print(f"\n {carreras[x]}")

def test_carreras_por_distancia()->None:
    carrera_test_1=carreras_por_distancia(carreras,"Sevilla",None,None)
    print(f"\nLas carreras de Sevilla entre [None] y None km son:")
    for x in range(len(carrera_test_1)):
        print(carrera_test_1[x])
    
'''
def test_patrocinador_mas_frecuente()->None:
    carrera_test_1=patrocinador_mas_frecuente(carreras,True)
    print(carrera_test_1)
    carrera_test_2=patrocinador_mas_frecuente(carreras,False)
    print(carrera_test_2)
'''
if __name__ == "__main__":
    test_lee_carreras()
    test_carreras_por_distancia()
    #test_patrocinador_mas_frecuente()