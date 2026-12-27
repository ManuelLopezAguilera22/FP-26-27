from ejercicios import*

a= sumar_pares(1,10)
print(a)
b= factorial(0)
print(b)

def test_sumar_digitos(num:int)->int:
    print(f"El valor para {num} es {suma_digitos(num)}")

test_sumar_digitos(1891)
def test_contar_vocales(palabra:str)->int:
    print(contar_vocales(palabra))

test_contar_vocales("AEIOUaeiou")
test_contar_vocales("bcdfg")