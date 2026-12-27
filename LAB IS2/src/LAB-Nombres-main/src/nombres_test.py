from nombres import *

frecuencia=leer_frecuencia_nombres("src/LAB-Nombres-main/data/frecuencias_nombres.csv")

def test_leer_frecuencia_nombres()->None:

    print(f"TEST de {'leer_frecuencias_nombres'}")
    print(f"\n Leídos {len(frecuencia)} registros.")

    for x in range(0,2):
        print(f"{frecuencia[x]}")

    print("\n")

    for x in range(-2,0):
        print(f"{frecuencia[x]}")

def test_filtra_por_genero()->None:
    print(f"\nTEST de {'filtrar_por_genero'}")

    filtrado1=filtrar_por_genero(frecuencia,'Hombre')
    filtrado2=filtrar_por_genero(frecuencia,'Mujer')

    print(f"\n Número de registros para {filtrado1[0].genero}: , {len(filtrado1)}")
    
    print(f"\n Número de registros para {filtrado2[0].genero}: , {len(filtrado2)}")

def test_calcular_nombre()->None:
    print("\nTEST de calcular_nombres")

    todos = calcular_nombres(frecuencia)
    hombres = calcular_nombres(frecuencia, "Hombre")
    mujeres = calcular_nombres(frecuencia, "Mujer")

    print(f"El CONJUNTO resultado tiene {len(todos)} elementos. Los 10 primeros elementos ordenados son")
    print(f"  - None: {sorted(todos)[:10]}")

    print(f"El CONJUNTO resultado tiene {len(hombres)} elementos. Los 10 primeros elementos ordenados son")
    print(f"  - Hombre: {sorted(hombres)[:10]}")

    print(f"El CONJUNTO resultado tiene {len(mujeres)} elementos. Los 10 primeros elementos ordenados son")
    print(f"  - Mujer: {sorted(mujeres)[:10]}")

def test_calcular_top_nombres_de_año() -> None:
    print("\nTEST calcular_top_nombres_de_año")

    res1 = calcular_top_nombres_de_año(frecuencia, 2008)
    print("\nLos 10 nombres más frecuentes de 2008 son:")
    for nombre, cantidad in res1:
        print(f"{nombre}: {cantidad}")

    res2 = calcular_top_nombres_de_año(frecuencia, 2008, "Hombre", 10)
    print("\nLos 10 nombres de hombre más frecuentes de 2008 son:")
    for nombre, cantidad in res2:
        print(f"{nombre}: {cantidad}")

    res3 = calcular_top_nombres_de_año(frecuencia, 2008, "Mujer", 10)
    print("\nLos 10 nombres de mujer más frecuentes de 2008 son:")
    for nombre, cantidad in res3:
        print(f"{nombre}: {cantidad}")

def test_calcular_nombres_ambos_generos() -> None:
    print("\nTEST calcular_nombres_ambos_generos")

    resultado = calcular_nombres_ambos_generos(frecuencia)

    print(f"\nNúmero de nombres que aparecen en ambos géneros: {len(resultado)}")
    print("\nNombres que aparecen en ambos géneros:")

    for nombre in sorted(resultado):
        print(f"\n{nombre}")

def test_calcular_nombres_compuestos() -> None:
    print("\nTEST calcular_nombres_compuestos")

    todos = calcular_nombres_compuestos(frecuencia)
    hombres = calcular_nombres_compuestos(frecuencia, "Hombre")
    mujeres = calcular_nombres_compuestos(frecuencia, "Mujer")

    print(f"\nNombres compuestos de ambos géneros: {len(todos)}")
    print(sorted(todos))

    print(f"\nNombres compuestos masculinos: {len(hombres)}")
    print(sorted(hombres))

    print(f"\nNombres compuestos femeninos: {len(mujeres)}")
    print(sorted(mujeres))

def test_calcular_frecuencia_media_nombre_años() -> None:
    print("\nTEST de calcular_frecuencia_media_nombre_años")

    media = calcular_frecuencia_media_nombre_años(
        frecuencia, "NEREA", 2005, 2010
    )
    print("Media de NEREA entre 2005 y 2010:", media)
    

    media = calcular_frecuencia_media_nombre_años(
        frecuencia, "NEREA", 2010, 2010
    )
    print("Media de NEREA con un intervalo vacío:", media)
    
if __name__=='__main__':
    test_leer_frecuencia_nombres()
    test_filtra_por_genero()
    test_calcular_nombre()
    test_calcular_top_nombres_de_año()
    test_calcular_nombres_ambos_generos()
    test_calcular_nombres_compuestos()
    test_calcular_frecuencia_media_nombre_años()