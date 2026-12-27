import csv
from collections import Counter, defaultdict
from datetime import datetime, date
from typing import NamedTuple

Actuacion = NamedTuple("Actuacion",[
    ("id_actuacion",int),
    ("recinto",str),
    ("artista",str),
    ("promotora",str),
    ("fecha_actuacion",date),
    ("asistentes_totales",int),
    ("asistentes_por_zona",dict[str, int]),
    ("teloneros",list[str]),
    ("tasa_ocupacion",float)
])

def parsea_fecha(fecha:str) -> date:
    return datetime.strptime(fecha,"%d/%m/%Y").date()

def parsea_zonas(asistentes_por_zona: str) -> dict[str, int]:
    res=dict()
    asistentes_por_zona=asistentes_por_zona.replace("{","").replace("}","").replace("'","")
    lista_a_parsear = asistentes_por_zona.split(",")

    for x in lista_a_parsear:
        zona,asistentes=x.split(":")
        asistentes=int(asistentes)
        zona=zona.strip()
        res[zona]=asistentes
    return res

def parsea_teloneros(teloneros: str) -> list[str]:
    res=[]
    teloneros=teloneros.replace("[","").replace("]","").replace("'","")
    lista_a_parsear=teloneros.split(",")
    for e in lista_a_parsear:
        res.append(e.strip())

    return res


def lee_actuaciones(ruta_fichero: str) -> list[Actuacion]:
    result=[]
    with open(ruta_fichero,encoding='utf-8')as f:
        lector=csv.reader(f)
        next(lector)
        for id_actuacion,recinto,artista,promotora,fecha_actuacion,asistentes_totales,asistentes_por_zona,teloneros,tasa_ocupacion in lector:
            id_actuacion= int(id_actuacion)
            recinto=recinto.strip()
            artista=artista.strip()
            promotora=promotora.strip()
            fecha_actuacion=parsea_fecha(fecha_actuacion)
            asistentes_totales=int(asistentes_totales)
            asistentes_por_zona=parsea_zonas(asistentes_por_zona)
            teloneros=parsea_teloneros(teloneros)
            tasa_ocupacion=float(tasa_ocupacion)
            result.append(Actuacion(id_actuacion,recinto,artista,promotora,fecha_actuacion,asistentes_totales,asistentes_por_zona,teloneros,tasa_ocupacion))
    return result


def actuaciones_artista(actuaciones:list[Actuacion],artista: str, fecha_inicio: date|None = None, fecha_fin: date|None = None) -> list[tuple[str,date,int]]:
    result=[]

    for x in actuaciones:
        if x.artista==artista:
            if fecha_inicio is None or x.fecha_actuacion>=fecha_inicio:
                if fecha_fin is None or x.fecha_actuacion<= fecha_fin:
                    result.append((x.recinto,(x.fecha_actuacion),x.asistentes_totales))
    return sorted(result,key= lambda a: a[1],reverse=True)

def hay_conflicto_agenda_artista(actuaciones: list[Actuacion], artista: str) -> bool:
    result=False
    conjunto_fechas=[]
    for x in actuaciones:
        if x.artista==artista:
            if x.fecha_actuacion in conjunto_fechas:
                return True
            else:
                conjunto_fechas.append(x.fecha_actuacion)
    return result

def telonero_mas_frecuente(actuaciones:list[Actuacion], ocupacion_minima: float = 0.0) -> dict[str,str]:
    res=dict()

    for x in actuaciones:
        if x.tasa_ocupacion>=ocupacion_minima:
            clave=x.recinto
            for telonero in x.teloneros:
                if clave in res:
                    res[clave].append(telonero)
                else:
                    res[clave]=[telonero]
        agregador=dict()
        for recinto , lista_teloneros in res.items():
            contador=dict()
            for telonero in lista_teloneros:
                if telonero in contador:
                    contador[telonero]+=1
                else:
                    contador[telonero]=1
            maximo=max(contador,key=lambda a:contador[a])
            agregador[recinto]=maximo

    return agregador

def mayor_tiempo_retorno(lista_r:list[Actuacion])->int:
    ordenado=sorted(lista_r,key=lambda a: a.fecha_actuacion)
    result=0
    for x in range(len(ordenado)-1):
        f1=ordenado[x].fecha_actuacion
        f2=ordenado[x+1].fecha_actuacion
        dias=(f2-f1).days
        if dias>result:
            result=dias
    return result

def artista_mayor_tiempo_retorno(actuaciones:list[Actuacion],recinto: str) -> tuple[str,int] | None:
    result=dict()
    for x in actuaciones:
        if x.recinto==recinto:
            clave=x.artista
            if clave in result:
                result[clave].append(x)
            else:
                result[clave]=[x]
    transformado=dict()
    for artista,lista_r in result.items():
        if len(lista_r) >= 2:
            transformado[artista]=mayor_tiempo_retorno(lista_r)

    if len(transformado) == 0:
        return None

    artista = max(transformado, key=lambda a: transformado[a])
    return (artista,transformado[artista])