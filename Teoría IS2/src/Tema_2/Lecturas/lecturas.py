from datetime import datetime
from csv import reader
from collections import namedtuple
Consumo= namedtuple("Consumo","fecha, variacion")

def parsea_incremento(incremento_str:str)->float:
    return float(incremento_str)

def parsea_fecha(fecha_str:str)->datetime.date:
    fecha_hora= datetime.strptime(fecha_str,"%d/%m/%Y")
    return fecha_hora.date()

def media_incrementos(lista:list[Consumo[str,float]])->float:
    result= 0
    dimension=len(lista)
    for dato in lista:
        result+=dato[1] /dimension

    return result

def lectura_mensual(ruta_fichero:str)->list[tuple[str, str]]:
    result=[]
    with open(ruta_fichero, encoding='UTF-8') as f:
        lector= reader(f)
        next(lector)
        for  fecha_str,incremento_str in lector:
            tupla= Consumo(parsea_fecha(fecha_str),parsea_incremento(incremento_str))
            result.append(tupla)
        return result



    
listado_datos= lectura_mensual("data/monthly_csv.csv")
print(listado_datos[-1])

print(media_incrementos(listado_datos))