from aeropuerto import *

Vuelo=lee_vuelos("data/vuelos.csv")

def  test_lee_vuelos()->None:
    print(Vuelo)


def test_codigo_vuelos_completos()->None:
    vuelo=codigo_vuelos_completos(Vuelo)
    print(vuelo)


def test_vuelos_a_destino(destino:str)->None:
    filtrado=filtra_vuelos_a_destino(Vuelo,destino)
    print(f"Vuelos a destino -> {destino}")

    for x in filtrado:
        print(f"{x.codigo}, {x.fecha}")


def test_destinos_a_fecha(fecha:date)->None:
    destino=destinos_de_fecha(Vuelo,fecha)
    print(f"Destinos a {fecha}")
    print(destino)

def test_total_plazas_libres_a_destino(destino:str)->None:
    total=total_plazas_libres_a_destino(Vuelo,destino)
    print(f"total_plazas_libres_a_destino -> {destino}")
    print(f"Total plazas libres: {total}")

def test_duracion_vuelos_fecha(fecha:date)->None:
    duracion=duracion_vuelos_fecha(Vuelo,fecha)
    print(f"duracion_vuelos_fecha -> {fecha}")
    print(f"Duracion total: {duracion}")

def test_recaudacion_total_destino(destino:str)->None:
    recaudacion=recaudacion_total_destino(Vuelo,destino)
    print(f"recaudacion_total_destino -> {destino}")
    print(f"Recaudación total: {recaudacion}")

def test_precio_medio_a_destino(destino:str)->None:
    precio_medio=precio_medio_a_destino(Vuelo,destino)
    print(f"precio_medio_destino -> {destino}")
    print(f"Precio medio destino total: {precio_medio} ")

def test_num_vuelos_anteriores_a(fecha:date)->None:
    num_vuelos=num_vuelos_anteriores_a(Vuelo,fecha)
    print(f"num_vuelos_anteriores_a -> {fecha}")
    print(f"Número vuelos: {num_vuelos}")


def test_existe_vuelo_overbooking()->None:
    vuelo=existe_vuelo_overbooking(Vuelo)
    print(f"existe_vuelo_overbooking")
    print(f"Resultado: {vuelo}")

def test_todos_los_vuelos_tienen_al_menos_n_pasajeros(n:int = 5)->None:
    todos=todos_los_vuelos_tienen_al_menos_n_pasajeros(Vuelo,n)
    print(f"todos_los_vuelos_tienen_al_menos_n_pasajeros -> {n}")
    print(f"Resultado: {todos}")

if __name__=='__main__':
    test_lee_vuelos()
    test_codigo_vuelos_completos()
    test_vuelos_a_destino("Madrid")
    test_destinos_a_fecha(date(2007,11,22))
    test_total_plazas_libres_a_destino("Madrid")
    test_duracion_vuelos_fecha(date(2007,11,22))
    test_recaudacion_total_destino("Madrid")
    test_precio_medio_a_destino("Madrid")
    test_num_vuelos_anteriores_a(date(2007,11,23))
    test_existe_vuelo_overbooking()
    test_todos_los_vuelos_tienen_al_menos_n_pasajeros(100)
    test_todos_los_vuelos_tienen_al_menos_n_pasajeros(50)