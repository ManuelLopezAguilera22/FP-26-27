from audiencia import *
def test_lecturas_gh():
    listado_audiencias=lectura_gh("data/GH.csv")
    print(f"He leido {len(listado_audiencias)}")
    print(listado_audiencias[0])


def test_audiencias_en_intervalo(listado:list[Audiencia])->None:
    filtrado= audiencia_intervalo_cerrado(0.25,0.5,listado)
    print(f"Hay {len(filtrado)}, capitulos de GH en ese intervalo ")




if __name__=='__main__':
    #test_lecturas_gh()
    audiencias=lectura_gh("data/GH.csv")
    #print("Probando cosas de audiencias")
    #test_audiencias_en_intervalo(audiencias)
    #print(filtra_por_ediciones(audiencias,[18]))