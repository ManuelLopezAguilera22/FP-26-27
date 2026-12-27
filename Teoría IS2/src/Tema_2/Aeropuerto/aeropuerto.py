from collections import namedtuple
from csv import reader
from datetime import datetime,date,timedelta,time

Vuelo=namedtuple("Vuelo","destino,precio,numero_plazas,numero_pasajeros,codigo,fecha,duracion")

def lee_vuelos(ruta:str)->list[Vuelo]:
    result=[]
    with open(ruta) as f:
        lector=reader(f)
        for destino,precio,numero_plazas,numero_pasajeros,codigo,dias,mes,anyo,horas,minutos, in lector:
            destino=destino.strip()
            precio=float(precio)
            numero_plazas=int(numero_plazas)
            numero_pasajeros=int(numero_pasajeros)
            codigo=codigo.strip()
            dias=int(dias)
            mes=int(mes)
            anyo=int(anyo)
            horas=int(horas)
            minutos=int(minutos)
            fecha=date(anyo,mes,dias)
            duracion=timedelta(hours=horas, minutes=minutos)
            vuelo=Vuelo(destino,precio,numero_plazas,numero_pasajeros,codigo,fecha,duracion)
            result.append(vuelo)
        return result


def filtra_vuelos_completos(vuelos:list[Vuelo])->list[Vuelo]:
    result=[]
    for v in vuelos:
        if v.numero_plazas == v.numero_pasajeros:
            result.append(v)
    return result


def transforma_a_codigos(vuelos:list[Vuelo])->list[str]:
    return [v.codigo for v in vuelos]


def codigo_vuelos_completos(vuelos:list[Vuelo])->list[str]:
    filtrado=filtra_vuelos_completos(vuelos)
    return transforma_a_codigos(filtrado)


def filtra_vuelos_a_destino(vuelos:list[Vuelo],destino:str):
    result=[]
    for x in vuelos:
        if x.destino== destino:
            result.append(x)
    return result

def destinos_de_fecha(vuelos:list[Vuelo],fecha:date)->list[str]:
    result=[]
    for x in vuelos:
        if x.fecha==fecha and x.destino not in result:
            result.append(x.destino)
    return result




def total_plazas_libres_a_destino(vuelo:list[Vuelo],destino:str)->int:
    result=0
    for x in vuelo:
        if x.destino==destino:
            result+=x.numero_plazas-x.numero_pasajeros
    return result

def duracion_vuelos_fecha(vuelos:list[Vuelo],fecha:date)->timedelta:
    result=timedelta()
    for x in vuelos:
        if x.fecha==fecha:
            result+=x.duracion
    return result

def recaudacion_total_destino(vuelos:list[Vuelo],destino:str)->float:
    result=0
    for x in vuelos:
        if x.destino==destino:
            result+=x.numero_pasajeros*x.precio
    return result

def precio_medio_a_destino(vuelos:list[Vuelo],destino:str)->float:
    result=0.0
    for x in vuelos:
        if x.destino==destino:
            result+=x.precio
    return result/(len(destino))

def num_vuelos_anteriores_a(vuelos:list[Vuelo],fecha:date)->int:
    result=0
    for x in vuelos:
        if x.fecha<fecha:
            result+=1
    return result

#Al profesor no le gusta 
def existe_vuelo_overbooking(vuelos:list[Vuelo])->bool:
    result = False
    for x in vuelos:
        if x.numero_pasajeros>x.numero_plazas:
            result=True
    return result

def todos_los_vuelos_tienen_al_menos_n_pasajeros(vuelos:list[Vuelo],n:int = 5)->bool: 
    result=True
    for x in  vuelos:
        if x.numero_pasajeros<n:
            result=False
    return (result)

def total_pasajeros_por_destino(vuelos:list[Vuelo])->dict[str,int]:
    result=dict()
    for v in vuelos:
        clave= v.destino
        if clave in result:
            result[clave]+= v.numero_pasajeros
        else:
            result[clave]= v.numero_pasajeros

    transformado= dict()
    for destino,lista_vuelos in result.items():
        transformado[destino]= sum ( v.numero_pasajeros for v in lista_vuelos)
    return transformado

def codigo_vuelo_mas_barato_por_destino(vuelos:list[Vuelo])->dict[str,str]:
    agregador= dict()
    for v in vuelos:
        clave=v.destino
        if clave in agregador:
            agregador[clave].append(v.codigo)
        else:
            agregador[clave]= [v]

    transformado=dict()
    for destino, lista_v in agregador.items():
        barato = min(lista_v, key=lambda v: v.precio)
        transformado[destino] = barato.codigo
    return transformado

def mayor_incremento(transformado:dict[date,int]):
    lista=sorted(transformado.items())   
    cremallera=zip(lista,lista[1:])
    result=None
    mayor=None

    for(_,pasajeros_anterior),(dia,pasajeros) in cremallera:
        incremento= pasajeros- pasajeros_anterior
        if mayor is None or incremento>mayor:
            mayor=incremento
            result=dia
    return result

def fecha_mayor_incremento_pasajeros(vuelos:list[Vuelo])->date:
    agregador=dict()
    for v in vuelos:
        clave=v.fecha
        if clave in agregador:
            agregador[clave].append(v)
        else:
            agregador[clave]=[v]

        transformado=dict()
        for destino,lista_r in agregador.items():
            transformado[destino]=sum([v.numero_pasajeros for v in lista_r])
       

        return mayor_incremento(transformado)
