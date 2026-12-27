from typing import NamedTuple
import math
Coordenadas = NamedTuple('Coordenadas', [('latitud',float), ('longitud', float)])

def calcular_distancia(x:Coordenadas,y:Coordenadas)->float:
    return  math.sqrt((y.latitud-x.latitud)**2+(y.longitud-x.longitud)**2)


def calcular_media_coordenadas(lista:list[Coordenadas])->Coordenadas:
    suma_latitud=0
    suma_longitud=0
    
    for x in lista:
        suma_latitud+=x.latitud

    for x in lista:
        suma_longitud+=x.longitud
    return Coordenadas(suma_latitud/len(lista),suma_longitud/len(lista))