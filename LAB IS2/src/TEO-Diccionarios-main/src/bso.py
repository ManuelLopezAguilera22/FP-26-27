'''
@author: reinaqu
'''
l_bso = [("Thriller",1982), 
             ("Back in Black",1980), 
             ("The Dark Side of the Moon", 1973), 
             ("The Bodyguard",1992), 
             ("Bat Out of Hell",1977), 
             ("Their Greatest Hits (1971-1975)", 1976), 
             ("Saturday Night Fever",1977), 
             ("Rumours",1977)]

def crear_dicc_titulos_anyos2(bsos:list[tuple[str,int]])->dict[str, int]:
    agregador=dict()
    for x in bsos:
        titulo=x[0]
        año=x[1]
        agregador[titulo]=año
    return agregador



def crear_dicc_anyos_conteo_titulos (bsos:list[tuple[str,int]])->dict[int, int]:
    '''
    Recibe:
    :param bsos: una lista de tuplas (titulo, año)
    :type: [(str, int)]
    Devuelve:
    :return: Un diccionario que tiene como clave los años y como valores el número de títulos
          de ese año
    :rtype: {int:int}
    '''
    contador=0
    agregador=dict()
    for x in bsos:
        clave=x[1]
        if clave in agregador:
            agregador[clave]+=1
        else:
            agregador [clave]=1
    return agregador

def crear_dicc_anyos_lista_titulos (bsos:list[tuple[str,int]])->dict[int, list[str]]:
    '''
    Recibe:
    :param bsos: una lista de tuplas (titulo, año)
    :type: [(str, int)]
    Devuelve:
    :return: Un diccionario que tiene como clave los años y como valores una lista con los títulos
          de ese año
    :rtype:{int:[str]}
    '''
    agregador=dict()
    for x in bsos:
        clave=x[1]
        titulo = x[0]
        if clave in agregador:
            agregador[clave].append(titulo)
        else:
            agregador[clave]=[titulo]
        
    return agregador


def obtener_clave_mayor(dicc_bso:dict[str,int])->str:
    return max(dicc_bso)



def obtener_valor_mayor(dicc_bso:dict[str,int])->int:
    return max(dicc_bso.values())
    


def obtener_valor_mayor2(dicc_bso:dict[str,int])->int:
    pass

    
def obtener_nombre_mas_largo(dicc_bso:dict[str,int])->str:
    '''
    Recibe:
    :param dicc_bso: Un diccionario que tiene como clave los títulos y como valores los años
    :type: {str:int}
    Devuelve:
    :return: El nombre del album con más caracteres
    :rtype: str
    '''
    pass


def obtener_nombre_mas_largo2(dicc_bso:dict[str,int])->str:
    #solución con una función auxiliar
    pass
