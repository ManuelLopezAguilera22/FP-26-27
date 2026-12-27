from Ejercicios import *

#EJ1
A=es_bisiesto(2000)
B=es_bisiesto(2024)
C=es_bisiesto(1900)
D=es_bisiesto(2025)
print(A)
print(B)
print(C)
print(D)

#EJ2
a= extrae_numeros("Este año la empresa ganó 12432 euros de 8 contratos")
print(a)

#EJ3
resultado= calcula_edad(date(2007,12,22))
print(resultado)
resultado1= calcula_edad(date(2007,10,25))
print (resultado1)

#EJ4
ruta= "data/monthly_csv.csv"
v=(lee_variaciones_temperatura(ruta))
print(v[:5])

#EJ5
z=(muestra_variaciones_temperatura(ruta))
print(z)