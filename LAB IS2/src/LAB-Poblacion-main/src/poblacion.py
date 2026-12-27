from matplotlib import pyplot as plt
from collections import namedtuple
from csv import reader

RegistroPoblacion = namedtuple('RegistroPoblacion', 'pais, codigo, anyo, censo')
def lee_poblaciones(ruta_fichero:str)->list[RegistroPoblacion]:
    result=[]
    with open (ruta_fichero,encoding='UTF-8') as f:
        lector=reader(f)
        next(lector)
        for pais, codigo, anyo, censo in lector:
            pais=pais.strip()
            codigo=codigo.strip()
            anyo=int(anyo)
            censo=int(censo)
            result.append(RegistroPoblacion(pais,codigo,anyo,censo))
    return result

def calcula_paises(poblaciones:list[RegistroPoblacion])->list[str]:
    result=[]
    for x in poblaciones:
        result.append(x.pais)
    result.sort()
    return result


def auxiliar_filtra_por_pais(poblaciones:list[RegistroPoblacion], nombre_o_codigo:str)->list[RegistroPoblacion]:
    result=[]
    for x in poblaciones:
        if x.pais==nombre_o_codigo or x.codigo==nombre_o_codigo:
            result.append(x)
    return result
        
def auxiliar_transforma_registro_a_anyo_censo(lista:list[RegistroPoblacion])->list[tuple[int,int]]:
    result=[]
    for x in lista:
        result.append((x.anyo,x.censo))
    return result

def filtra_por_pais(poblaciones: list[RegistroPoblacion], nombre_o_codigo:str)->list[tuple[int,int]]:
    filtrado=auxiliar_filtra_por_pais(poblaciones,nombre_o_codigo)
    transformado= auxiliar_transforma_registro_a_anyo_censo(filtrado)
    return transformado

def filtra_por_paises_y_anyo(lista: list[RegistroPoblacion], anyo:int, paises:set[str])->list[tuple[str,int]]:
    result=[]
    for x in lista:
        if x.pais in paises and x.anyo==anyo:
            result.append((x.pais,x.censo))
    return result