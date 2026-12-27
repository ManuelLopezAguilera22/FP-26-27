from datetime import datetime, date
from typing import NamedTuple
from csv import reader

Carrera = NamedTuple("Carrera", [
    ("id_carrera", int),
    ("nombre", str),
    ("ciudad", str),
    ("fecha", date),
    ("distancia_km", float),
    ("inscritos", int),
    ("finalistas", int),
    ("patrocinadores", list[tuple[str, float]]),
    ("solidaria", bool)
])
def parsea_fecha(fecha: str) -> date:
    return datetime.strptime(fecha,"%d/%m/%Y").date()

def parsea_patrocinadores(patrocinadores: str) -> list[tuple[str, float]]:
    result=[]
    tupla_parseo=patrocinadores.replace("[","").replace("(","").replace("'","").replace(")","").replace("]","")
    tupla_parseo=tupla_parseo.split(",")
    for x in tupla_parseo:
        result.append((x.strip()).split(","))
    return result

def parsea_solidaria(solidaria: str) -> bool:
    result=False

    if solidaria.lower()=="sí":
        result=True

    return result

def lee_carreras(ruta_fichero: str) -> list[Carrera]:
    result=[]

    with open(ruta_fichero,encoding="UTF-8") as f:
        lector=reader(f)
        next(lector)
        for id_carrera,nombre,ciudad,fecha,distancia_km,inscritos,finalistas,patrocinadores,solidaria in lector:
            id_carrera=int(id_carrera)
            nombre=nombre.strip()
            ciudad=ciudad.strip()
            fecha=parsea_fecha(fecha)
            distancia_km=float(distancia_km)
            inscritos=int(inscritos)
            finalistas=int(finalistas)
            patrocinadores=parsea_patrocinadores(patrocinadores)
            solidaria=parsea_solidaria(solidaria)
            result.append(Carrera(id_carrera,nombre,ciudad,fecha,distancia_km,inscritos,finalistas,patrocinadores,solidaria))
    return result

def carreras_por_distancia(carreras: list[Carrera],ciudad: str,distancia_minima: float | None = None,distancia_maxima: float | None = None) -> list[tuple[str, date, float]]:
    result=[]

    if distancia_maxima is None:
        distancia_maxima=max(carreras,key=lambda a: a.distancia_km).distancia_km

    if distancia_minima is None:
        distancia_minima=min(carreras,key=lambda a: a.distancia_km).distancia_km

    for x in carreras:
        if x.ciudad==ciudad:
            if distancia_maxima>=x.distancia_km>=distancia_minima:
                porcentaje_finalistas=(x.finalistas*100/x.inscritos)
                result.append((x.nombre,x.fecha,round(porcentaje_finalistas,1)))
    return sorted(result,key=lambda a:a[2],reverse=True)
''' No funciona correctamente
def mas_frecuente(lista_r:list[Carrera])->str:
    result=dict()
    conjunto_ciudad=set()
    for x in lista_r:
        clave=x.patrocinadores
        if x.ciudad in conjunto_ciudad:
                result[clave]+=1
        else:
            conjunto_ciudad.add(x.ciudad)
            result[clave]=1
    
    return max(result,key=lambda a: result[a])



def patrocinador_mas_frecuente(carreras: list[Carrera], solo_solidarias: bool = False) -> dict[str, str]:
    agregador=dict()

    for x in carreras:
        if x.solidaria==solo_solidarias:
            clave=x.ciudad
            if clave in agregador:
                agregador[clave].append(x)
            else:
                agregador[clave]= [x]
    
    transformado=dict()
    for ciudad,lista_r in agregador.items():
        transformado[ciudad]=mas_frecuente(lista_r)
    return transformado
'''