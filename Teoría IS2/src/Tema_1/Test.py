#EJ1
from Ejercicios import*
peso= float(input('Introduzca su peso:'))
print (peso)

altura= float(input('Introduzca su altura:'))
print(altura)

imc= calcula_imc(peso,altura)
print("Tu imc es", imc)
#EJ2
estado= calcula_estado_nutricional(peso,altura)
print(estado)

#EJ3
personas = [
        (60.0, 1.6),
        (75.4, 1.75),
        (87.9, 1.69),
        (45.1, 1.65)
    ]
resultado = imprime_estados_nutricionales(personas)

for x in resultado:
    print(x)

#EJ4
Cantidad =4
lista=lee_numeros(Cantidad)
media=0
for i in range(Cantidad):
        media+=lista[i]
contador=0
for i in range(Cantidad):
      if lista[i] %2 == 0:
            contador+=1

lista2=[]
for i in range(Cantidad):
      if lista[i] >10:
            lista2+=[lista[i]]

print(lista)
print("El valor máximo es ",max(lista))
if Cantidad > 0:
    print("La media es", media / Cantidad)
else:
    print("No es posible calcular la media")
print("El numero de elementos pares es de ", contador)
print("La lista de numeros mayores a 10 es", lista2)
#EJ5


dia = int(input("Introduce el día de tu nacimiento: "))
mes = int(input("Introduce el mes de tu nacimiento: "))
anio = int(input("Introduce el año de tu nacimiento: "))

fecha1=date(anio,mes,dia)
variable=calcula_dia_semana(fecha1)
print(variable)