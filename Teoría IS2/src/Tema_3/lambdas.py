VALORES=[('Jorge', 45), ('Germán', 41), ('Diego', 72)]


def transforma(listado,aplica_transformacion:callable):
    result=[]
    for x in listado:
        result.append(aplica_transformacion(x))

def transforma_a_nombres(listado):
    lambda_nombre = lambda a: a[0]
    return transforma(listado,lambda_nombre)

def transforma_a_edades(listado):
    lambda_nombre = lambda a: a[1]
    return transforma(listado,lambda_nombre)

print(transforma_a_nombres(VALORES))
print(transforma_a_edades(VALORES))