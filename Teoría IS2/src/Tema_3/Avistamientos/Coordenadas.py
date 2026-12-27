import csv
from datetime import datetime
from math import radians, sin, cos, asin, sqrt
from collections import  Counter, defaultdict
from typing import NamedTuple
import locale
import statistics

Coordenadas = NamedTuple('Coordenadas', [
    ('latitud', float), ('longitud', float)
])

# Implementa esta función en el módulo coordenadas.py
def a_radianes(coordenadas:Coordenadas)->Coordenadas:
    latitud=coordenadas.latitud
    latitud=radians(latitud)

    longitud=coordenadas.longitud
    longitud=radians(longitud)

    return Coordenadas(latitud,longitud)

# Implementa esta función en el módulo coordenadas.py
def distancia_haversine(coordenadas1:Coordenadas, coordenadas2:Coordenadas)->float:
    coordenadas1=a_radianes(coordenadas1)
    coordenadas2=a_radianes(coordenadas2)

    incr_lat=coordenadas2.latitud-coordenadas1.latitud
    incr_lon=coordenadas2.longitud-coordenadas1.longitud
    a= sin(incr_lat/2)**2 +cos(coordenadas1.latitud)*cos(coordenadas2.latitud)*sin(incr_lon/2)**2
    d=2*6371*asin(sqrt(a))
    return d
   
# Añade esta función al módulo coordenadas.py
def redondear(coordenadas:Coordenadas)->Coordenadas:
    '''Devuelve unas coordenadas cuya latitud y longitud son 
    el redondeo de la latitud y la longitud de las coordenadas originales

    :param coordenadas: Coordenadas que se quieren convertir a radianes
    :return: Las coordenadas redondeadas
    '''
    longitud=round(coordenadas.longitud)
    latitud= round(coordenadas.latitud)

    return Coordenadas(latitud,longitud)
