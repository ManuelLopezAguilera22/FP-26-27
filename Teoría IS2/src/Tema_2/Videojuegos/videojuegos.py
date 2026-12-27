from datetime import datetime
from csv import reader
from collections import namedtuple


Videojuegos= namedtuple("Videojuegos","Orden,Nombre,Consola,Anio,Genero,Publisher,Ventas_Na,Ventas_Eu,Ventas_Jp,Otras_Ventas,Ventas_Globales")

def parsea_rango(rango_str:str)->str:
    return int(rango_str)


def parsea_fecha(fecha_str:str)->int:
        return int(fecha_str)

def parsea_ventas_NA(ventas_na_str:str)->float:
     return float(ventas_na_str)

def parsea_ventas_EU(ventas_eu_str:str)->float:
     return float(ventas_eu_str)

def parsea_ventas_JP(ventas_jp_str:str)->float:
     return float(ventas_jp_str)

def parsea_otras_VENTAS(otras_ventas_str:str)->float:
     return float(otras_ventas_str)

def parsea_ventas_GLOBALES(ventas_globales_str:str)->float:
    return float(ventas_globales_str)

def media_ventas_Globales(lista)->float:
    result= 0
    dimension=len(lista)
    for dato in lista:
        result+=dato.Ventas_Globales /dimension

    return result


def filtar_nintendo(lista:list)->float:
     result=[]
     for dato in lista:
          if dato.Publisher== 'Nintendo':
               result.append(dato)
     return result   

def filtar_por_publisher(lista:list[Videojuegos],publisher:str)->list[Videojuegos]:
     result=[]
     for dato in lista:
          if dato.Publisher==publisher:
            result.append(dato)
     return result

def filtrar_por_anio(lista:list[Videojuegos],anio:int)->list[Videojuegos]:
    result=[]
    for dato in lista:
         if dato.Anio== anio:
              result.append(dato)
    return result

def filtrar_por_consola(lista:list[Videojuegos],consola:str)->list[Videojuegos]:
     result=[]
     for dato in lista:
          if dato.Consola==consola:
               result.append(dato)
     return result
def juego_mas_vendido(lista:list[Videojuegos])->Videojuegos:
    result=lista[0]
    for dato in lista:
         if dato.Ventas_Globales>result.Ventas_Globales:
              result=dato
    return result
def juego_menos_vendido(lista:list[Videojuegos])->Videojuegos:
    result=lista[0]
    for dato in lista:
         if dato.Ventas_Globales<result.Ventas_Globales:
              result=dato
    return result
def filtrar_por_genero(lista:list[Videojuegos],genero:str)->list[Videojuegos]:
     result=[]
     for dato in lista:
          if dato.Genero==genero:
            result.append(dato)
     return result






def contador_por_genero(lista:list[Videojuegos],genero:str)->int:
    result=0
    for dato in lista:
         if dato.Genero==genero:
              result+=1
    return result




def lectura_juego(ruta_fichero:str)->list[Videojuegos]:
    result=[]
    with open(ruta_fichero,encoding="UTF-8") as f:
        lector= reader(f)
        next(lector)
        for rango_str,nombre_str,consola_str,fecha_str,genero_str,publisher_str,ventas_na_str,ventas_eu_str,ventas_jp_str,otras_ventas_str,ventas_globales_str in lector:
            tupla=Videojuegos(parsea_rango(rango_str),nombre_str,consola_str,parsea_fecha(fecha_str),
            genero_str,publisher_str,parsea_ventas_NA(ventas_na_str),parsea_ventas_EU(ventas_eu_str),
            parsea_ventas_JP(ventas_jp_str),parsea_otras_VENTAS(otras_ventas_str),parsea_ventas_GLOBALES(ventas_globales_str))
            result.append(tupla)
    return result


#AQUI SE PONEN LOS PRINTS Y los displays
listado_datos= lectura_juego("data/videojuegos.csv")
print(listado_datos[-1])
juegos_nintendo=filtar_nintendo(listado_datos)
print(juegos_nintendo[-1])
print(media_ventas_Globales(listado_datos))
filtrado_por_publisher=filtar_por_publisher(listado_datos,"Ubisoft")
print(filtrado_por_publisher[-1])
filtrado_por_fecha= filtrar_por_anio(listado_datos,2015)
print(filtrado_por_fecha[-1])
filtrado_por_consola=filtrar_por_consola(listado_datos,"PS4")
print(filtrado_por_consola[1])
print("El juego mas vendido es ", juego_mas_vendido(listado_datos))
print("El juego menos vendido es ", juego_menos_vendido(listado_datos))
filtrado_por_genero=filtrar_por_genero(listado_datos,"Action")
print(filtrado_por_genero[0])
contado_por_genero=contador_por_genero(listado_datos,"Action")
print(contado_por_genero)