import datetime
from datetime import date 
import csv
from matplotlib import pyplot

#EJ1
 
def es_bisiesto(año):
    if(año%400==0) or (año%4 == 0 and año%100 != 0):
        return(True)
    else:
        return(False)



#EJ2
def extrae_numeros(texto):
    texto1=texto.split()
    lista=[]
    for i in texto1:
        if i.isdigit(): 
            lista+= [int(i)]

    return lista

#EJ3
def calcula_edad(fecha_cumpleaños):

    fecha_hoy=date.today()    

    edad=  fecha_hoy.year - fecha_cumpleaños.year 
    if fecha_hoy.month < fecha_cumpleaños.month:
        edad -= 1
    elif fecha_hoy.month == fecha_cumpleaños.month and fecha_hoy.day < fecha_cumpleaños.day:
        edad -= 1

    cumple=date(fecha_hoy.year,fecha_cumpleaños.month, fecha_cumpleaños.day)

    if cumple < fecha_hoy:
        date(fecha_hoy.year + 1,fecha_cumpleaños.month, fecha_cumpleaños.day)

    diferencia = cumple - fecha_hoy
    dias= diferencia.days
    return (f"Tienes  {edad} años. Te quedan {dias} para tu proximo cumpleaños  ")

#EJ4
def lee_variaciones_temperatura(ruta):
    with open(ruta, encoding='utf-8') as f:
        lector = csv.reader(f)
        next(lector)
        registros = []
        for Fecha, Variación in lector:
            Variación = float(Variación)
            tupla = (Fecha, Variación)
            registros.append(tupla)
    return registros

#EJ5
def muestra_variaciones_temperatura(ruta):
    datos = lee_variaciones_temperatura(ruta)

    fechas = []
    variaciones = []

    for fecha, variacion in datos:
        fechas.append(fecha)
        variaciones.append(variacion)
    pyplot.title("Variaciones de temperatura")
    pyplot.plot(fechas, variaciones)
    pyplot.show()