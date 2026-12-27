from entrenos import *


def test_lee_entrenos()->None:
    listado_datos=lee_entrenos("src/LAB-Entrenos-main/data/entrenos.csv")
    print("===> Test de la función lee_entrenos")
    print(f"Se han mostrado, {len(listado_datos)} entrenos.")
    print("Mostrando los 3 primeros")
    print(listado_datos[0])
    print(listado_datos[1])
    print(listado_datos[2])
    print("Mostrando los 3 ultimos")
    print(listado_datos[-1])
    print(listado_datos[-2])
    print(listado_datos[-3])
    print("                      ")

def test_tipos_entreno() -> None:
    listado_datos = lee_entrenos("src/LAB-Entrenos-main/data/entrenos.csv")
    tipos = tipos_entreno(listado_datos)

    print("===> Test de la función tipos_entreno")
    print("Los tipos diferentes de entrenamiento son:")

    for x in tipos:
        print(x)
    print("                      ")

def test_entrenos_duracion_superior(d:int)->None:
    listado_datos=lee_entrenos("src/LAB-Entrenos-main/data/entrenos.csv")
    tipos=entrenos_duracion_superior(listado_datos,d)
    print("===> Test de la función entrenos_duracion_superior")
    print(f"Hay {len(tipos)} entrenamientos superiores a {d} minutos")
    print("Mostrando los 3 primeros:")
    print(tipos[0])
    print(tipos[1])
    print(tipos[2])
    print("                           ")
    print("Mostrando los 3 ultimos:")
    print(tipos[-3])
    print(tipos[-2])
    print(tipos[-1])
    print("                      ")

def test_suma_calorias(f_inicio:datetime,f_fin:datetime)->None:
    listado_datos=lee_entrenos("src/LAB-Entrenos-main/data/entrenos.csv")
    f_inicio=datetime.strptime(f_inicio.strip(),"%d/%m/%Y %H:%M")
    f_fin=datetime.strptime(f_fin.strip(),"%d/%m/%Y %H:%M")
    result=suma_calorias_2(listado_datos,f_inicio,f_fin)
    print("===> Test de la función suma_calorias")
    print(f"En los entrenamientos realizados entre {f_inicio} y {f_fin} se han quemado {result} calorías.")
    print("                      ")

def test_entrenamiento_mas_kms()->None:
    listado_datos=lee_entrenos("src/LAB-Entrenos-main/data/entrenos.csv")
    Entrenamiento=entrenamiento_mas_kms(listado_datos)
    print("===> Test de la función entrenamiento_mas_kms")
    print(f"El entrenamiento de mas Kilometros es {Entrenamiento}")
    print("                      ")

def test_duracion_media_entrenos(anio:int,mes:int)->None:
    listado_datos=lee_entrenos("src/LAB-Entrenos-main/data/entrenos.csv")
    Duracion=duracion_media_entrenos(listado_datos,anio,mes)
    print("===> Test de la función duracion_media_entrenos")
    print(f"La duración media de los entrenos del año {anio} y el mes {mes} es {Duracion}.")
    print("                      ")


if __name__=='__main__':
    test_lee_entrenos()
    test_tipos_entreno()
    test_entrenos_duracion_superior(d=100)
    test_suma_calorias("15/3/2020 00:00", "30/6/2020 23:59")
    test_entrenamiento_mas_kms()
    test_duracion_media_entrenos(2020,10)