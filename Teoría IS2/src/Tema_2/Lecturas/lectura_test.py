from lecturas import *
def test_lecturas_mensuales():
    listado_datos=lectura_mensual("data/monthly_csv.csv")
    print(listado_datos[0])

test_lecturas_mensuales()