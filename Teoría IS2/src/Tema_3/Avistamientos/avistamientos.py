import csv
from datetime import datetime
from math import radians, sin, cos, asin, sqrt
from collections import  Counter, defaultdict
from typing import NamedTuple
import locale
import statistics
from Coordenadas import *


Avistamiento = NamedTuple('Avistamiento', [
    ('fechahora', datetime),
    ('ciudad', str),
    ('estado', str),
    ('forma', str),
    ('duracion', int),
    ('comentarios', str),
    ('ubicacion', Coordenadas)])

def lee_avistamientos(fichero:str)->list[Avistamiento]:
    result=[]
    with open(fichero,encoding='UTF-8') as f:
        lector= csv.reader(f)
        next(lector)
        for fechahora,ciudad,estado,forma,duracion,comentarios,latitud,longitud in lector:
            fechahora=datetime.strptime(fechahora,"%m/%d/%Y %H:%M")
            ciudad = ciudad.strip()
            estado = estado.strip()
            forma = forma.strip()
            duracion=int(duracion)
            comentarios=comentarios.strip()
            latitud=float(latitud)
            longitud=float(longitud)
            coordenadas=Coordenadas(latitud,longitud)
            result.append(Avistamiento(fechahora,ciudad,estado,forma,duracion,comentarios,coordenadas))
    return result

def numero_avistamientos_fecha(avistamientos: list[Avistamiento], fecha: datetime.date)->int:
    ''' Avistamientos que se han producido en una fecha
    
    Toma como entrada una lista de avistamientos y una fecha.
    Devuelve el número de avistamientos que se han producido en esa fecha.

    :param avistamientos: lista de avistamientos
    :param fecha: fecha del avistamiento 
    :return:  Número de avistamientos producidos en la fecha 
    '''
    result=0
    for x in avistamientos:
        if x.fechahora.date()==fecha:
            result+=1
    return result
     
def formas_estados(avistamientos:list[Avistamiento], estados:set[str])->int:
    result=[]
    for x in avistamientos:
        if x.estado in estados:
            result.append(x.forma)
    return len(set(result))

def duracion_total(avistamientos:list[Avistamiento], estado:str)->int:
    ''' 
    Devuelve la duración total de los avistamientos de un estado. 
    
    :param avistamientos: lista de tuplas con la información de los avistamientos 
    :param estado: estado para el que se quiere hacer el cálculo
    :return: duración total en segundos de todos los avistamientos del estado 
    '''
    result=0

    for x in avistamientos:
        if x.estado == estado:
            result+=x.duracion
    return result

def avistamientos_cercanos_ubicacion(avistamientos:list[Avistamiento], ubicacion:Coordenadas, radio:float)->set[Avistamiento]:
    ''' 
    Devuelve el conjunto de avistamientos cercanos a una ubicación.
    :param avistamientos: lista de tuplas con la información de los avistamientos
    :param ubicacion: coordenadas de la ubicación para la cual queremos encontrar avistamientos cercanos 
    :param radio: radio de distancia
    :return:Conjunto de avistamientos que se encuentran a una distancia
         inferior al valor "radio" de la ubicación dada por el parámetro "ubicacion" 
    '''
    result=[]
    for x in avistamientos:
        if distancia_haversine(x.ubicacion,ubicacion)<=radio:
            result.append(x)
    return set(result)

def avistamiento_mayor_duracion(avistamientos: list[Avistamiento], forma:str)->Avistamiento:
    '''
    Devuelve el avistamiento de mayor duración de entre todos los
    avistamientos de una forma dada.
    :param avistamientos: lista de tuplas con la información de los avistamientos 
    :param forma: forma del avistamiento 
    :return:  avistamiento más largo de la forma dada
    '''
    result=[]
    for x in avistamientos:
        if x.forma==forma:
            result.append(x)
        
    return max(result,key= lambda a: a.duracion)

def avistamiento_cercano_mayor_duracion(avistamientos:list[Avistamiento], coordenadas:Coordenadas, radio:float=0.5)->tuple[int, str]:
    '''
    Devuelve la duración y los comentarios del avistamiento que más 
    tiempo ha durado de aquellos situados en el entorno de las
    coordenadas que se pasan como parámetro de entrada.
    El resultado debe ser una tupla de la forma (duración, comentarios)
    
    :param avistamientos: lista de tuplas con la información de los avistamientos 
    :param coordenadas: tupla con latitud y longitud
    :param radio: radio de búsqueda
    :return: duración y comentarios del avistamiento más largo en el entorno de las coordenadas comentarios del avistamiento más largo
    '''
    result=[]
    for x in avistamientos:
        if distancia_haversine(x.ubicacion,coordenadas)<=radio:
            result.append((x))
    print("Avistamientos encontrados:", len(result))
    mayor= max(result, key= lambda a : a.duracion)
    return((mayor.duracion,mayor.comentarios))

def avistamientos_fechas(avistamientos:list[Avistamiento], fecha_inicial:datetime.date|None=None, fecha_final:datetime.date|None=None)->list[Avistamiento]:
    '''
    Devuelve una lista con los avistamientos que han tenido lugar
    entre fecha_inicial y fecha_final (ambas inclusive). La lista devuelta
    estará ordenada de los avistamientos más recientes a los más antiguos.
    
    Si fecha_inicial es None se devolverán todos los avistamientos
    hasta fecha_final.
    Si fecha_final es None se devolverán todos los avistamientos desde
    fecha_inicial.
    Si ambas fechas son None se devolverá la lista de 
    avistamientos completa. 
    
    Usar el método date() para obtener la fecha de un objeto datetime.
    
    :param avistamientos: lista de tuplas con la información de los avistamientos 
    :param fecha_inicial: fecha a partir de la cual se devuelven los avistamientos
    :param fecha_final: fecha hasta la cual se devuelven los avistamientos
    :return: lista de tuplas con la información de los avistamientos en el rango de fechas
    '''
    result=[]
    if fecha_inicial is None:
        fecha_inicial=min(avistamientos, key= lambda a : a.fechahora).fechahora.date()

    if fecha_final is None:
            fecha_final=max(avistamientos, key= lambda a : a.fechahora).fechahora.date()

    for x in avistamientos:
        if fecha_final>=x.fechahora.date()>=fecha_inicial:
            result.append(x)
    return sorted(result,key=lambda a: a.fechahora, reverse= True)

def comentario_mas_largo(avistamientos:list[Avistamiento], anyo:int, palabra:str)->Avistamiento:
    ''' 
    Devuelve el avistamiento cuyo comentario es el más largo, de entre
    los avistamientos observados en el año dado por el parámetro "anyo"
    y cuyo comentario incluya la palabra recibida en el parámetro "palabra".
    
    :param avistamientos: lista de tuplas con la información de los avistamientos 
    :param anyo: año para el que se hará la búsqueda 
    :param palabra: palabra que debe incluir el comentario del avistamiento buscado 
    :return: avistamiento con el comentario más largo
    '''    
    result=[]
    for x in avistamientos:
        if x.fechahora.year==anyo and palabra in x.comentarios.strip() :
            result.append(x)
    return max(result,key=lambda x: len(x.comentarios))

def media_dias_entre_avistamientos(avistamientos:list[Avistamiento], anyo:int|None=None)->float|None:
    ''' 
    Devuelve la media de días transcurridos entre dos avistamientos consecutivos.
    Si año es distinto de None, solo se contemplarán los avistamientos del año
    especificado para hacer el cálculo.
    
    :param avistamientos: lista de tuplas con la información de los avistamientos 

    :param anyo: año para el que se hará la búsqueda 
    :type anyo: int
    :return: media de días transcurridos entre avistamientos. Si no se puede realizar el cálculo, devuelve None 
    '''
    result=[]
    contador=0
    for x in avistamientos:
        if anyo is None or x.fechahora.year == anyo:
            result.append(x)
    ordenado= sorted(result,key= lambda a: a.fechahora)
    if len(ordenado)>=2:
        for i in range(len(ordenado) - 1):
            fecha1 = ordenado[i].fechahora
            fecha2 = ordenado[i + 1].fechahora
            diferencia=fecha2-fecha1
            dias=dias = diferencia.total_seconds() / 86400
            contador+=dias
    return contador/(len(ordenado)-1)

def avistamientos_por_fecha(avistamientos:list[Avistamiento])->dict[datetime.date, set[Avistamiento]]:
    ''' 
    Devuelve un diccionario que indexa los avistamientos por fechas
    
    :param avistamientos: lista de tuplas con la información de los avistamientos 
    :return diccionario en el que las claves son las fechas de los avistamientos 
         y los valores son conjuntos con los avistamientos observados en esa fecha
    '''
    result= dict()
    for x in avistamientos:
        clave= x.fechahora.date()
        if clave in result:
            result[clave].add(x)
        else:
            result[clave]={x}
    return result

def formas_por_mes(avistamientos:list[Avistamiento])->dict[str, set[str]]:
    ''' 
    Devuelve un diccionario que indexa las distintas formas de avistamientos
    por los nombres de los meses en que se observan.
    Por ejemplo, para el mes "Enero" se asociará un conjunto con todas las
    formas distintas observadas en dicho mes.
        
    :param avistamientos: lista de tuplas con la información de los avistamientos 
    :return: diccionario en el que las claves son los nombres de los meses 
         y los valores son conjuntos con las formas observadas en cada mes
    '''
    # Establecemos la configuración local de la hora al formato
    # que esté definido en el ordenador del usuario
    locale.setlocale(locale.LC_TIME, '')

    agregador=dict()
    for x in avistamientos:
        clave= x.fechahora.strftime("%B").capitalize()
        if clave in agregador:
            agregador[clave].add(x.forma)
        else:
            agregador[clave]={x.forma}

    return agregador

def numero_avistamientos_por_año(avistamientos:list[Avistamiento])->dict[int, int]:
    '''
    Devuelve el número de avistamientos observados en cada año.
             
    :param avistamientos: lista de tuplas con la información de los avistamientos 
    :return: diccionario en el que las claves son los años
         y los valores son el número de avistamientos observados en ese año
    '''
    agregador=dict()

    for x in avistamientos:
        clave=x.fechahora.year
        if clave in agregador:
            agregador[clave]+=1
        else:
            agregador[clave]=1
        
    return agregador

def num_avistamientos_por_mes(avistamientos:list[Avistamiento])->dict[int, int]:
    '''
    Devuelve el número de avistamientos observados en cada mes del año.
    
    Usar la expresión .date().month para obtener el número del mes de un objeto datetime.
    
    Usar como claves los nombres de los doce meses con la inicial en mayúsculas:

    :param avistamientos: lista de tuplas con la información de los avistamientos 
    :return:diccionario en el que las claves son los nombres de los meses y 
         los valores son el número de avistamientos observados en ese mes
    '''
    # Con dict
    # Establecemos la configuración local de la hora al formato
    # que esté definido en el ordenador del usuario
    locale.setlocale(locale.LC_TIME, '')
    agregador=dict()
    for x in avistamientos:
        clave=  x.fechahora.strftime("%B").capitalize()
        if clave in agregador:
            agregador[clave]+=1
        else:
            agregador[clave]=1
        
    return agregador

def coordenadas_mas_avistamientos(avistamientos:list[Avistamiento])->Coordenadas:
    '''
    Devuelve las coordenadas enteras que se corresponden con 
    la zona donde más avistamientos se han observado.
    
    :param avistamientos: lista de tuplas con la información de los avistamientos 
    :return: Coordenadas (sin decimales) que acumulan más avistamientos

    En primer lugar construiremos un diccionario cuyas claves sean las coordenadas 
    enteras obtenidas a partir de las coordenadas de los avistamientos, y
    cuyos valores sean el número de avistamientos observados en esas coordenadas.
    Después obtendremos el máximo de los elementos del diccionario según el valor
    del elemento.
    '''   
    agregador=dict()
    for x in avistamientos:
        clave= redondear(x.ubicacion)
        if clave in agregador:
            agregador[clave]+=1
        else:
            agregador[clave]=1
    
    return max(agregador, key=lambda clave: agregador[clave])

def hora_mas_avistamientos(avistamientos:list[Avistamiento])->int:
    ''' 
    Devuelve la hora del día (de 0 a 23) con mayor número de avistamientos
    
    :param avistamientos: lista de tuplas con la información de los avistamientos 
    :return: hora del día en la que se producen más avistamientos
       
    En primer lugar construiremos un diccionario cuyas claves sean las horas del
    día en las que se han observado avistamientos, y cuyos valores sean el número
    de avistamientos observados en esa hora.
    Después obtendremos el máximo de los elementos del diccionario según el valor
    del elemento.
    '''
    agregador=dict()
    for x in avistamientos:
        clave=x.fechahora.hour
        if clave in agregador:
            agregador[clave]+=1
        else:
            agregador[clave]=1
    return max(agregador, key= lambda clave: agregador[clave])
    
