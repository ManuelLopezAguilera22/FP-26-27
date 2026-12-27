#EJ1
def calcula_imc(peso, altura):
    imc=(peso/(altura**2))
    return imc



# EJ2
def calcula_estado_nutricional(peso,altura):
    imc=calcula_imc(peso,altura)

    result= ' '
    if imc<18.5:
        result='Bajo Peso'
    elif 18.5<=imc<25:
        result=' Normal'
    elif 25<=imc<30:
        result='Sobrepeso'
    elif imc>=30:
        result= 'Obeso'
    return result

#EJ3
def imprime_estados_nutricionales(personas):
    result=[]
    numero=1
    for peso,altura in personas:
        t= calcula_imc(peso,altura)
        a= calcula_estado_nutricional(peso,altura)
        result  += [f"El IMC de la persona {peso,altura} es {round(t,3)} y su estado nutricional es {a}"]
        numero+=1
    return result

#EJ4
def lee_numeros(cantidad):
    lista=[]
    for i in range(cantidad):
        numero= int(input('Introduzca el Número: '))
        lista += [numero]
    return lista
    
#EJ5
from datetime import date
def calcula_dia_semana(fecha):
    dias = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes", "Sábado", "Domingo"]
    return(dias[fecha.weekday()])

