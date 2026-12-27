from avistamientos import *

avistamientos = lee_avistamientos("data/ovnis.csv")
#print(avistamientos[:5])

# Test de la función numero_avistamientos_fecha (incluye este trozo de código en una función de test con parámetros en el módulo avistamientos_test)
def test_numero_avistamientos_fecha()->None:
    fecha = datetime(2005, 5, 1).date()
    numero_avistamientos = numero_avistamientos_fecha(avistamientos, fecha)
    fecha_str=datetime.strftime(fecha, '%d/%m/%Y')
    print(f"El día {fecha_str} se produjeron {numero_avistamientos} avistamientos")

def test_numero_estados()->None:
    # Test de la función formas_estados incluye este trozo de código en una función de test con parámetros en el módulo avistamientos_test
    conjunto_estados = {'in', 'nm', 'pa', 'wa'}
    estados_str= ', '.join(conjunto_estados)
    formas = formas_estados(avistamientos, conjunto_estados)
    print(f"Número de formas distintas observadas en los estados {estados_str}: {formas}")

def test_duracion_total()->None:
    # Test de la función duracion_total incluye este trozo de código en una función de test con parámetros en el módulo avistamientos_test
    for estado in ['in', 'nm', 'pa', 'wa']:
        duracion = duracion_total(avistamientos, estado)
        print(f"Duración total de los avistamientos en {estado}: {duracion} segundos.")

def test_avistamientos_cercanos_a_()->None:
    # Test de la función avistamientos_cercanos_ubicacion (incluye este trozo de código en una función de test con parámetros en el módulo avistamientos_test)
    coordenadas = Coordenadas(40.1933333,-85.3863889)
    radio = 0.5     
    conjunto_av_cercanos = avistamientos_cercanos_ubicacion(avistamientos, coordenadas, radio)
    print(f"Avistamientos cercanos a ({coordenadas.latitud}, {coordenadas.longitud}): {len(conjunto_av_cercanos)}" )
    for ind, av in enumerate(conjunto_av_cercanos, 1):
        print(f"{ind} -{conjunto_av_cercanos}")

def test_avistamiento_mayor_duracion()->None:
    # Test de la función avistamiento_mayor_duracion (incluye este trozo de código en una función de test con parámetros en el módulo avistamientos_test)
    forma = 'circle'
    av_mayor_d=avistamiento_mayor_duracion(avistamientos, forma)
    print(f"Avistamiento de forma \'{forma}\' de mayor duración: {av_mayor_d}")

def test_avistamiento_cercano_mayor_duracion()->None:
# Test de la función avistamiento_cercano_mayor_duracion (incluye este trozo de código en una función de test con parámetros en el módulo avistamientos_test)
    coordenadas = Coordenadas(40.1933333, -85.3863889)
    radio = 0.5
    duracion, comentario = avistamiento_cercano_mayor_duracion(avistamientos, coordenadas)
    print(f"Duración del avistamiento más largo en un entorno de radio {radio} sobre las coordenadas ({coordenadas.latitud},{coordenadas.longitud}): {duracion} segundos")
    print("Comentario:", comentario)

def test_avistamientos_fechas()->None:
    # Test de la función avistamientos_fechas (incluye este trozo de código en una función de test e invcoa a la función de test con los distintos valores de los parámetros)
    avistamientos_fec = avistamientos_fechas(avistamientos,
                                         datetime(2005,5,1).date(), datetime(2005,5,1).date())
    print("Mostrando los avistamientos entre el 1 de mayo de 2005 y el 1 de mayo de 2005: ")
    for a in avistamientos_fec:
        print("\t", a)
    
    print(f"\tTotal: {len(avistamientos_fec)} avistamientos.")
    avistamientos_hasta_mayo = avistamientos_fechas(avistamientos,
                                       fecha_final=datetime(2005,5,1).date())
    print(f"Avistamientos hasta el 1 de mayo de 2005: {len(avistamientos_hasta_mayo)} avistamientos")
    avistamientos_desde_mayo = avistamientos_fechas(avistamientos,
                                       fecha_inicial=datetime(2005,5,1).date())
    print(f"Avistamientos desde el 1 de mayo de 2005: {len(avistamientos_desde_mayo)} avistamientos")

def test_comentario_mas_largo()->None:

# Test de la función comentario_mas_largo (incluye este trozo de código en una función de test con parámetros en el módulo avistamientos_test)
    print('El avistamiento con el comentario más largo de 2015 incluyendo la palabra "ufo" es:')     
    print(comentario_mas_largo(avistamientos, 2005, "ufo"))

def test_media_dias_entre_avistamientos()->None:
    # Test de la función media_dias_entre_avistamientos (incluye este trozo de código en una función de test con parámetros y prueba con los distintos valores de los parámetros)
    print('La media de días entre dos avistamientos consecutivos es:',
      media_dias_entre_avistamientos(avistamientos))
    print('La media de días entre dos avistamientos consecutivos del año 1979 es:',
      media_dias_entre_avistamientos(avistamientos, 1979))

def test_avistamientos_por_fecha()->None:
    # Test de la función avistamientos_por_fecha (incluye este trozo de código en una función de test con parámetros en el módulo avistamientos_test)
    indice = avistamientos_por_fecha(avistamientos)
    print(len(indice))
    print("Avistamientos por fecha (se muestran solo dos fechas):", )
    for f in [datetime(1986, 9, 18).date(), datetime(1986, 7, 20).date()]:
        print(f"\t{f}: {indice[f]}") 
def test_formas_por_mes()->None:
    # Test de la función formas_por_mes (incluye este trozo de código en una función de test con parámetros en el módulo avistamientos_test)
    indice = formas_por_mes(avistamientos)
    print("Índice de formas por mes (se muestran las formas para enero, julio y noviembre:")
    for mes in ["Enero", "Julio", "Noviembre"]:
        print("\t{} ({} formas distintas): {}"
          .format(mes, len(indice[mes]), ', '.join(sorted(indice[mes]))))
        
def test_numero_avistamientos_por_año()->None:
    # Test de la función numero_avistamientos_por_año (incluye este trozo de código en una función de test con parámetros en el módulo avistamientos_test)
    indice = numero_avistamientos_por_año(avistamientos)
    print("Número de avistamientos por año:")
    for clave, valor in indice.items():
        print(f"\t{clave}: {valor}")

def test_num_avistamientos_por_mes()->None:
    # Test de la función num_avistamientos_por_mes (incluye este trozo de código en una función de test con parámetros en el módulo avistamientos_test)
    indice = num_avistamientos_por_mes(avistamientos)
    print("Número de avistamientos por mes (sólo se muestran enero, febrero y marzo):")
    for mes in ["Enero", "Febrero", "Marzo"]:
        print(f"\t{mes}: {indice[mes]}") 

def test_coordenadas_mas_avistamientos()->None:
    # Test de la función coordenadas_mas_avistamientos (incluye este trozo de código en una función de test con parámetros en el módulo avistamientos_test)
    print("Coordenadas enteras de la región en la que se observaron más avistamientos:", 
      coordenadas_mas_avistamientos(avistamientos))

def test_hora_mas_avistamientos()->None:
    # Test de la función hora_mas_avistamientos (incluye este trozo de código en una función de test con parámetros en el módulo avistamientos_test)
    print("Hora en la que se han observado más avistamientos:",
      hora_mas_avistamientos(avistamientos))

if __name__=='__main__':
    # Comprobado que funciona :
    #  test_numero_avistamientos_fecha()
    #  test_numero_estados()
    #  test_duracion_total()
    #  test_avistamientos_cercanos_a_()
    #  test_avistamiento_mayor_duracion()
    #  test_avistamiento_cercano_mayor_duracion()
    #   test_avistamientos_fechas()
    #test_comentario_mas_largo()
    # test_media_dias_entre_avistamientos()
    #test_avistamientos_por_fecha()
    #test_formas_por_mes()
    # test_numero_avistamientos_por_año()
    #test_num_avistamientos_por_mes()
    #test_coordenadas_mas_avistamientos()
    test_hora_mas_avistamientos()