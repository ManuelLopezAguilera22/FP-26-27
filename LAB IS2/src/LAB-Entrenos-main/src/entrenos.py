from csv import reader
from collections import namedtuple
from datetime import datetime

Entreno = namedtuple('Entreno', 'tipo, fechahora, ubicacion, duracion, calorias, distancia, frecuencia, compartido')

def lee_entrenos(ruta_lectura:str)->list[tuple[Entreno]]:
    result=[]
    with open(ruta_lectura, encoding='UTF-8') as f:
        lector=reader(f)
        next(lector)
        for tipo, fechahora, ubicacion, duracion, calorias, distancia, frecuencia, compartido in lector:
            tipo=tipo.strip()
            fechahora=datetime.strptime(fechahora.strip(),"%d/%m/%Y %H:%M")
            ubicacion=ubicacion.strip()
            duracion=int(duracion)
            calorias=int(calorias)
            distancia=float(distancia)
            frecuencia=int(frecuencia)
            compartido=compartido.strip()=='S'
            result.append(Entreno(tipo,fechahora,ubicacion,duracion,calorias,distancia,frecuencia,compartido))
    return result


def tipos_entreno(lista:list[Entreno])->list[str]:
    set_entrenos=set()
    for x in lista:
        set_entrenos.add(x.tipo)
    return sorted(set_entrenos)

def entrenos_duracion_superior(lista:list[Entreno],d:int=5)->list[Entreno]:
    result=[]
    for x in lista:
        if x.duracion>= d:
            result.append(x)
    return result

def suma_calorias(lista:list[Entreno], f_inicio:datetime, f_fin:datetime)->int:
    result=0
    for x in lista:
        if f_inicio>=x.fechahora.date()<=f_fin:
            result+=x.calorias
    return result

def filtra_entrenos(lista:list[Entreno],f_inicio:datetime, f_fin:datetime):
    result=[]
    for x in lista:
        if f_inicio.date()<=x.fechahora.date()<=f_fin.date():
            result.append(x)
    return result

def transforma_a_calorias(lista:list[Entreno])->list[int]:
    result=[]
    for x in lista:
        result.append(x.calorias)
    return result

def suma_calorias_2(lista:list[Entreno], f_inicio:datetime, f_fin:datetime)->int:
    result=filtra_entrenos(lista,f_inicio,f_fin)
    result=transforma_a_calorias(result)
    return sum(result)

def entrenamiento_mas_kms(lista:list[Entreno])->Entreno:
    result=lista[0]
    for x in lista:
        if x.distancia>=result.distancia:
            result=x
    return result

def duracion_media_entrenos(lista:list[Entreno],anio:int,mes:int)->float | None:
    if mes>12 or mes<1:
        print("El mes no es válido")
        return None
    if anio<0:
        print("El año no es válido")
        return None
    result=0
    result2=0
    for x in lista:
        if x.fechahora.year==anio and x.fechahora.month==mes:
            result+=x.duracion
            result2+=1
    return result/result2
