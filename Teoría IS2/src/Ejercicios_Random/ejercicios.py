def sumar_pares(inicio: int,fin:int)->int:
    result:int = 0
    for i in range(inicio,fin+1,1):
        if i%2==0:
            result+=i
    i+=1
    return result



def factorial(numero:int)->int:
    result2:int=1
    for i in range(numero,0,-1):
        result2:int=result2*i
    return result2

def suma_digitos(n:int)->int:
    resultao:int=0
    for caracter in str(n):
        resultao+=int(caracter)
    return resultao


def contar_vocales(palabra:str)->int:
    numero:int=0
    vocales="aeiou"
    for i in palabra:
        if i.lower() in vocales:
            numero+=1
    return numero