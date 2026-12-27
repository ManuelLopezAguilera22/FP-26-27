from typing import NamedTuple
from csv import reader
import math

RegistroExtranjeria = NamedTuple(
    "RegistroExtranjeria", 
            [("distrito",str),
             ("seccion", str),
             ("barrio", str),
             ("pais",str),
             ("hombres", int),
             ("mujeres", int)
            ]
)

def lee_archivo(ruta:str)->list[RegistroExtranjeria]:
    result=[]
    with open (ruta, encoding= 'UTF-8') as f:
        lector=reader(f)
        next(lector)
        for distrito,seccion,barrio,pais,hombres,mujeres in lector:
            distrito=distrito.strip()
            seccion=seccion.strip()
            barrio=barrio.strip()
            pais=pais.strip()
            hombres=int(hombres)
            mujeres=int(mujeres)
            result.append(RegistroExtranjeria(distrito,seccion,barrio,pais,hombres,mujeres))
    return result

def numero_nacionalidades_distintas(registros:list[RegistroExtranjeria])->int:
    result=set()
    for r in registros:
        if r.pais not in result:
            result.add(r.pais)
    return len(result)

def secciones_distritos_con_extranjeros_nacionalidades(registros:list[RegistroExtranjeria], paises:set[str])->set[str,str]:
    result=set()
    for r in registros:
        if r.pais in paises:
            if r.mujeres >0 or r.hombres>0:
                result.add((r.distrito,r.seccion))
    return sorted(result)

def registro_con_mas_extranjeros(registros:list[RegistroExtranjeria], paises: set[str])->RegistroExtranjeria:
    result=[]
    for r in registros:
        if r.pais in paises:
            result.append(r)
    return max(result,key=lambda r: r.mujeres + r.hombres)

def total_extranjeros_por_pais(registros:list[RegistroExtranjeria])->dict[str,int]:
    result=dict()
    for r in registros:
        key= r.pais
        value=r.hombres+r.mujeres
        if key in result:
            result[key]+=value
        else:
            result[key]=value
    return result


def top_n_extranjeria(registros:list[RegistroExtranjeria], n=3)->list[tuple[str,int]]:
    result=dict()
    for r in registros:
        clave=r.pais
        if clave in result:
            result[clave]+= r.mujeres+r.hombres
        else:
            result[clave]= r.hombres+r.mujeres
    return sorted(result.items,key=lambda r: r[1])

def calcula_paises_distintos(lista_r):
    result=set(r.pais for r in lista_r)
    return(len(result))

def barrio_mas_multiculturas(registros:list[RegistroExtranjeria])->str:
    agregador=dict()
    for r in registros:
        clave= r.barrio
        if clave in agregador:
            agregador[clave].append(r)
        else:
            agregador[clave]= [r]
    result=dict()
    for barrio , lista_r in agregador.items():
        result[barrio]=calcula_paises_distintos(lista_r)
    return max(result.items(),key=lambda a: a[1])[0]
def transforma_a_total_por_genero(lista_r:list[RegistroExtranjeria], tipo:str):
    result=0
    for r in lista_r:
        if tipo==None:
            result+=(r.hombres+r.mujeres)
        elif tipo== 'Hombres':
            result+=(r.hombres)
        else:
            result+=(r.mujeres)
    return sum(result)

def barrio_con_mas_extranjeros(registros:list[RegistroExtranjeria], tipo=None)->str:
    agregador=dict()
    for r in registros:
        clave=r.barrio
        if clave in agregador:
            agregador[clave].append(r)
        else:
            agregador[clave]= [r]
    result=dict()
    for barrio,lista_r in agregador.items():
        result[barrio]= transforma_a_total_por_genero(lista_r,tipo)
    return max(result.items(), key= lambda a: a[1])[0]

def calcular_pais_con_mas_extranjeros(registros:list[RegistroExtranjeria])->str:
        agregador=dict()
        for r in registros:
                clave=r.pais
                if clave in agregador:
                    agregador[clave].append(r)
                else:
                    agregador[clave]= [r]
        result=dict()
        for pais,lista_r in agregador.items():
            result[pais]= sum([r.hombres + r.mujeres for r in lista_r])
        return max(result.items(), key= lambda a: a[1])[0]


def pais_mas_representado_por_distrito(registros:list[RegistroExtranjeria])->dict[str,str]:
    agregador=dict()
    for r in registros:
            clave=r.distrito
            if clave in agregador:
                agregador[clave].append(r)
            else:
                agregador[clave]= [r]
    result=dict()
    for distrito,lista_r in agregador.items():
        result[distrito]= calcular_pais_con_mas_extranjeros(lista_r)
    return max(result.items(), key= lambda a: a[1])[0]