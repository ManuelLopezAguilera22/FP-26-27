from datetime import datetime, date
from typing import NamedTuple
from csv import reader




Atraque = NamedTuple("Atraque", [
    ("id_atraque", int),
    ("puerto_atraque", str),
    ("nombre_crucero", str),
    ("naviera", str),
    ("fecha_atraque", date),
    ("pasajeros_totales", int),
    ("pasajeros_por_clase", dict[str, int]),
    ("excursiones", list[str]),
    ("tasa_ocupacion", float)
])

def parsea_fecha(fecha:str)->date:
    return datetime.strptime(fecha,"%Y-%m-%d").date()


def parsea_clases(pasajeros_por_clase: str) -> dict[str, int]:
    result=dict()
    pasajeros_por_clase=pasajeros_por_clase.replace("{","").replace("}","").replace("'","").strip()
    lista_parseo=pasajeros_por_clase.split(",")

    for x in lista_parseo:
        clave,valor=x.split(":")
        clave=clave.strip()
        result[clave]=int(valor)
    return result

def parsea_excursiones(excursiones:str)->list[str]:
    result=[]
    excursiones=excursiones.replace("[","").replace("]","").replace("'","")
    lista_parseo=excursiones.split(",")
    for x in lista_parseo:
        result.append(x.strip())
    return result



def lee_atraques(ruta_fichero: str) -> list[Atraque]:
    result=[]
    with open(ruta_fichero) as f:
        lector=reader(f)
        next(lector)
        for id_atraque,puerto_atraque,nombre_crucero,naviera,fecha_atraque,pasajeros_totales,pasajeros_por_clase,excursiones,tasa_ocupacion in lector:
            id_atraque=int(id_atraque)
            puerto_atraque=puerto_atraque.strip()
            nombre_crucero=nombre_crucero.strip()
            naviera=naviera.strip()
            fecha_atraque=parsea_fecha(fecha_atraque)
            pasajeros_totales=int(pasajeros_totales)
            pasajeros_por_clase=parsea_clases(pasajeros_por_clase)
            excursiones=parsea_excursiones(excursiones)
            tasa_ocupacion=float(tasa_ocupacion)
            result.append(Atraque(id_atraque,puerto_atraque,nombre_crucero,naviera,fecha_atraque,pasajeros_totales,pasajeros_por_clase,excursiones,tasa_ocupacion))
    return result

def atraques_crucero(atraques:list[Atraque],crucero: str,clase: str|None = None,fecha_inicio: date|None = None,fecha_fin: date|None = None) ->  list[tuple[str,date,int]]:
    result=[]
    
    if fecha_inicio is None:
        fecha_inicio=min(atraques,key=lambda a: a.fecha_atraque).fecha_atraque
    if fecha_fin is None:
        fecha_fin=max(atraques,key=lambda a: a.fecha_atraque).fecha_atraque
    for x in atraques:
        if x.nombre_crucero==crucero:
            if clase is None:
                pasajeros = x.pasajeros_totales
            else:
                if clase in x.pasajeros_por_clase:
                    pasajeros = x.pasajeros_por_clase[clase]
                else:
                    pasajeros = 0
            if fecha_fin>=x.fecha_atraque>=fecha_inicio:
                result.append((x.puerto_atraque,x.fecha_atraque,pasajeros))
    return sorted(result,key=lambda a: (a[0],a[1]))

def hay_conflicto_fechas_puerto(atraques: list[Atraque],puerto: str) -> bool: 
    result=False
    grupo_fechas=[]
    for x in atraques:
        if x.puerto_atraque==puerto:
            if x.fecha_atraque in grupo_fechas:
                result=True
            else:
                grupo_fechas.append(x.fecha_atraque)
    return result

def excursion_mas_popular(lista_r:list[Atraque])->str:
        contador=dict()
        for x in lista_r:
            for excursion in x.excursiones:
                clave=excursion
                if clave in contador:
                    contador[clave]+=1
                else:
                    contador[clave]=1
        return max(contador,key=lambda a: contador[a])


def excursion_mas_popular_por_puerto(atraques: list[Atraque]) -> dict[str, str]:
    result=dict()
    for x in atraques:
        clave=x.puerto_atraque
        if clave in result:
            result[clave].append(x)
        else:
            result[clave]=[x]
    transformado=dict()
    for puerto,lista_r in result.items():
        
        transformado[puerto]=excursion_mas_popular(lista_r)
    return transformado

def calcula_tiempo_entre_fechas(fecha2:date, fecha1:date)->int:
        result=(fecha2-fecha1).days
        return result

def menor_tiempo_retorno(lista_a:list[Atraque])->int:
    lista=sorted(lista_a,key= lambda a: a.fecha_atraque)
    result=calcula_tiempo_entre_fechas(lista[1].fecha_atraque,lista[0].fecha_atraque)
    for x in range(len(lista)-1):
        fecha1=lista[x].fecha_atraque
        fecha2=lista[x+1].fecha_atraque
        
        tiempo=calcula_tiempo_entre_fechas(fecha2,fecha1)
        if tiempo<result:
            result=tiempo
    return result

def crucero_menor_tiempo_retorno(atraques:list[Atraque], puerto: str) -> tuple[str,int] | None:
    agregador=dict()

    for x in atraques:
        if x.puerto_atraque==puerto:

            clave=x.nombre_crucero
            if clave in agregador:
                agregador[clave].append(x)
            else:
                agregador[clave]=[x]

    transformado=dict()
    for crucero,lista_a in agregador.items():
        if len(lista_a)>=2:

            transformado[crucero]=menor_tiempo_retorno(lista_a)

        if len(transformado)==0:

            return None
    crucero=min(transformado,key=lambda a: transformado[a])

    return (crucero,transformado[crucero]) 
        

