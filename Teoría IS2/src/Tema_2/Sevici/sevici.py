from datetime import datetime
from csv import reader
from collections import namedtuple

Coordenadas= namedtuple('Coordenadas','latitud,longitud')
Estacion= namedtuple("Estacion","nombre,bornetas,bornetas_vacias,bicis_disponibles,ubicacion")

def parsea_latitud(latitud:str)->float:
    return float(latitud)

def parsea_longitud(longitud:str)->float:
    return float(longitud)

def parsea_bornetas(bornetas:str)->int:
        return int(bornetas)

def parsea_bornetas_vacias(bornetas_vacias:str)->int:
     return int(bornetas_vacias)

def parsea_bicis_disponibles(bicis_disponibles:str)->int:
     return int(bicis_disponibles)

def estacion_con_mas_bicis(lista:list[Estacion])->Estacion:
    result=lista[0]
    for x in lista:
         if x.bicis_disponibles>result.bicis_disponibles:
              result=x
    return result

def estacion_con_menos_bicis(lista:list[Estacion])->Estacion:
    result=lista[0]
    for x in lista:
         if x.bicis_disponibles<result.bicis_disponibles:
              result=x
    return result

def total_bicis_disponibles(lista:list[Estacion])->int:
     result=0
     
     for x in lista:
        result+=x.bicis_disponibles
          
     return result
def media_bicis_disponible(lista:list[Estacion])->float:
    result=0
    contador=0
    for x in lista:
        result+=x.bicis_disponibles
        contador+=1
    return result/contador

def estaciones_sin_bicis(lista:list[Estacion])->list[Estacion]:
     result=[]
     for x in lista:
          if x.bicis_disponibles==0:
               result.append(x)
     return result

def estaciones_con_bicis(lista: list[Estacion], k: int = 5) -> list[tuple[int, str]]:
    result=[]
    for x in lista:
         if x.bicis_disponibles>=k:
              result.append((x.bicis_disponibles,x.nombre))
    return result


def estaciones_llenas(lista:list[Estacion])->list[Estacion]:
     result=[]
     for x in lista:
          if x.bornetas_vacias==0:
               result.append(x)
     return result

def contar_estaciones_sin_bicis(lista:list[Estacion])->int:
     result=0
     for x in lista:
          if x.bicis_disponibles==0:
               result+=1
     return result

def total_bornetas_vacias(lista:list[Estacion])->int:
     result=0
     for x in lista:
          result+=x.bornetas_vacias
     return result


def media_bornetas_vacias(lista:list[Estacion])->float:
     result=0
     for x in lista:
          result+=x.bornetas_vacias
     return result/len(lista)

def estacion_con_mas_bornetas(lista:list[Estacion])->Estacion:
    result=lista[0]
    for x in lista:
         if x.bornetas>result.bornetas:
              result=x
    return result

def estaciones_por_encima_media(lista:list[Estacion])->list[Estacion]:
     result=[]
     a=media_bicis_disponible(lista)
     for x in lista:
          if x.bicis_disponibles>a:
               result.append(x)
     return result

def nombres_estaciones_sin_bicis(lista:list[Estacion])->list[str]:
     result=[]
     for x in lista:
          if x.bicis_disponibles==0:
               result.append(x.nombre)
     return result

def porcentaje_estaciones_sin_bicis(lista: list[Estacion]) -> float:
     result=0
     sin_bicis= len(estaciones_sin_bicis(lista))
     total=len(lista)
     result= sin_bicis/total*100
     return result
               
def estaciones_en_intervalo(lista:list[Estacion], minimo:float, maximo:float)->list[Estacion]:
     result=[]
     for x in lista:
          if maximo>=x.bicis_disponibles>=minimo:
               result.append(x)
     return result
  
def lee_datos(path:str,codificacion:str)->list[Estacion]:
    result=[]
    with open(path,encoding=codificacion) as f:
        lector=reader(f)
        next(lector)
        for name,slots,empty_slots,free_bikes,latitude,longitude in lector:
            ubicacion=Coordenadas(parsea_latitud(latitude),parsea_longitud(longitude))
            estacion= Estacion(name,parsea_bornetas(slots),parsea_bornetas_vacias(empty_slots),parsea_bicis_disponibles(free_bikes),ubicacion)
            result.append(estacion)
    return result