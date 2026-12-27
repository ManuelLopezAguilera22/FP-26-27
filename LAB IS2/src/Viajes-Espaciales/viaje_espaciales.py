def calculo_dias_trayecto(distancia_km:float,velocidad_kmh:float)->float:
    tiempo_horas=distancia_km/velocidad_kmh
    tiempo_dias= tiempo_horas/24
    return tiempo_dias


def puede_viajar(edad:int,estado_fisico:int)->str:
    if edad<18:
        return print(f" Deber ser mayor de edad ")
    else:
        if estado_fisico<5:
            return print(f"Debes estar en mejor forma")
        else:
            return print(f" Puedes viajar")

def cuanto_se_tarda()->float:
    distancia_a_marte=225000000
    for velocidad in range(10000,60000,10000):
        días=calculo_dias_trayecto(distancia_a_marte,velocidad)
        print(f"La velocidad es de {velocidad} Km/h, la distancia es de {distancia_a_marte} y tardarias unos {días} días para llegar ")

