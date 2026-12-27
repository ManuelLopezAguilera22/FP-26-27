from collections import namedtuple
from csv import reader

FrecuenciaNombre = namedtuple('FrecuenciaNombre', 'anyo,nombre,frecuencia,genero')


def leer_frecuencia_nombres(ruta:str)->list[FrecuenciaNombre]:
    result=[]
    with open(ruta,encoding='UTF-8') as f:
        lector=reader(f)
        next(lector)
        for anyo,nombre,frecuencia,genero in lector:
            anyo= int(anyo)
            nombre=nombre.strip()
            frecuencia=int(frecuencia)
            genero=genero.strip()
            result.append(FrecuenciaNombre(anyo,nombre,frecuencia,genero))
    return result

def filtrar_por_genero(lista:list[FrecuenciaNombre],genero=str)->list[FrecuenciaNombre]:
    result=[]
    for x in lista:
        if x.genero.lower()==genero.lower():
            result.append(x)
    return result

def calcular_nombres(lista:list[FrecuenciaNombre],genero:str|None=None)->set[str]:
    result=[]
    for x in lista:
        if  genero==None or x.genero.lower()==genero.lower() :
            result.append(x.nombre)
    return set(result)

def calcular_top_nombres_de_año(lista:list[FrecuenciaNombre],anyo=int,genero:str|None=None,numero:int=10)->tuple[str,int]:
    result=[]

    for x in lista:
        if genero==None or x.genero.lower()==genero.lower() :
            if anyo==x.anyo:
                    result.append((x.nombre,x.frecuencia))
    orden=sorted(result, key= lambda a: a[1],reverse=True)
    return orden[:numero]

def calcular_nombres_ambos_generos(lista:list[FrecuenciaNombre])->set[str]:
    result=[]
    hombres = calcular_nombres(lista, "Hombre")
    mujeres = calcular_nombres(lista, "Mujer")
    for x in lista:
        if x.nombre in hombres:
            if x.nombre in mujeres:
                result.append(x.nombre)
    return set(result)

def calcular_nombres_compuestos(lista:list[FrecuenciaNombre],genero:str|None=None)->set[str]:
    result=[]

    for x in lista:
        if genero is None or x.genero.lower()== genero.lower():
            if len(x.nombre.split())>1:
                result.append(x.nombre)
    return set(result)

def calcular_frecuencia_media_nombre_años(lista:list[FrecuenciaNombre],nombre=str,año_inicial=int,año_final=int)->float:
    result=[]
    for x in lista:
        if x.nombre.lower()==nombre.lower():
           if año_inicial <= x.anyo < año_final:
               result.append(x.frecuencia)
    if len(result)==0:
        return 0
    return sum(result)/len(result)
                