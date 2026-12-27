from poblacion import *


REGISTROS=lee_poblaciones("src/LAB-Poblacion-main/data/population.csv")





def test_lectura():
    lista=REGISTROS
    print(f"Se han leido, {len(lista)}, registros")
    print("El primer registro es ", lista[0])
    print("El primer registro es ", lista[-1])

def test_calcula_paises():
    paises=calcula_paises(REGISTROS)
    print(f"Se han leido, {len(paises)}, registros")
    print("El primer registro es ", paises[0])
    print("El primer registro es ", paises[-1])

def test_filtra_por_pais():
    REGISTROS=lee_poblaciones("src/LAB-Poblacion-main/data/population.csv")
    tupla=filtra_por_pais(REGISTROS,"Andorra")
    print(tupla)
    tupla=filtra_por_pais(REGISTROS,"NAM")
    print(tupla)

def test_filtra_por_paises_y_anyo():
    REGISTROS=lee_poblaciones("src/LAB-Poblacion-main/data/population.csv")
    tupla=filtra_por_paises_y_anyo(REGISTROS,2020,)

if __name__=='__main__':
    test_filtra_por_pais()
