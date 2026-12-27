from datetime import datetime, date
from typing import NamedTuple
from csv import reader
Actuacion = NamedTuple("Actuacion", [
    ("id_actuacion", int),
    ("recinto", str),
    ("artista", str),
    ("promotora", str),
    ("fecha_actuacion", date),
    ("asistentes_totales", int),
    ("asistentes_por_zona", dict[str, int]),
    ("teloneros", list[str]),
    ("tasa_ocupacion", float)
])
def parsea_fecha(fecha:str) -> date:
    return datetime.strptime(fecha,"%d/%m/%Y").date()


def parsea_zonas(asistentes_por_zona: str) -> dict[str, int]:
    result=dict()
    asistentes_por_zona=asistentes_por_zona.replace("}","").replace("{","").replace("'","")
    asistentes_por_zona=asistentes_por_zona.split(",")

    for x in asistentes_por_zona:
        clave,valor=x.split(":")
        result[clave.strip()]=int(valor)
    return result

def parsea_teloneros(teloneros: str) -> list[str]:
    result=[]
    teloneros=teloneros.replace("[","").replace("]","").replace("'","")
    teloneros=teloneros.split(",")

    for x in teloneros:
        result.append(x.strip())
    return result

def lee_actuaciones(ruta_fichero: str) -> list[Actuacion]:
    result=[]
    with open(ruta_fichero,encoding="UTF-8") as f:
        lector=reader(f)
        next(lector)
        for id_actuacion,recinto,artista,promotora,fecha_actuacion,asistentes_totales,asistentes_por_zona,teloneros,tasa_ocupacion in lector:
            id_actuacion=int(id_actuacion)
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

def actuaciones_artista(actuaciones:list[Actuacion],artista: str,fecha_inicio: date|None = None,fecha_fin: date|None = None) -> list[tuple[str,date,int]]:
    result=[]


    if fecha_fin is None:
        fecha_fin=max(actuaciones,key=lambda a: a.fecha_actuacion).fecha_actuacion

    if fecha_inicio is None:
        fecha_inicio=min(actuaciones,key=lambda a: a.fecha_actuacion).fecha_actuacion
    for x in actuaciones:
        if x.artista==artista:
            if fecha_fin>=x.fecha_actuacion>=fecha_inicio:
                result.append((x.recinto,x.fecha_actuacion,x.asistentes_totales))
    return sorted(result,key=lambda a: a[1],reverse=True)


def hay_conflicto_agenda_artista(actuaciones: list[Actuacion], artista: str) -> bool:
    result=False
    conjunto_fechas=[]

    for x in actuaciones:
        if x.artista==artista:
            if x.fecha_actuacion  in conjunto_fechas:
                result=True
            conjunto_fechas.append(x.fecha_actuacion)
    return result

def mas_frecuente(lista_a:list[Actuacion])->str:
        contador=dict()
        for x in lista_a:
            for telonero in x.teloneros:
                clave=telonero
                if clave in contador:
                    contador[clave]+=1
                else:
                    contador[clave]=1
        return max(contador,key=lambda a: contador[a])

def telonero_mas_frecuente(actuaciones:list[Actuacion],ocupacion_minima: float = 0.0) -> dict[str,str]:
    agregador=dict()

    for x in actuaciones:
        if x.tasa_ocupacion>=ocupacion_minima:
            clave=x.recinto
            if clave in agregador:
                agregador[clave].append(x)
            else:
                agregador[clave]=[x]
    
    transformado=dict()

    for recinto,lista_a in agregador.items():
        transformado[recinto]=mas_frecuente(lista_a)
    return transformado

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