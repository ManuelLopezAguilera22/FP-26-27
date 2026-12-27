from typing import NamedTuple
from csv import reader
from coordenadas import*
import folium

CentroSanitario = NamedTuple('CentroSanitario',
                             [('nombre',str),
                              ('localidad',str), 
                              ('ubicacion',Coordenadas),
                              ('estado',str),
                              ('num_camas', int), 
                              ('acceso_discapacitados', bool), 
                              ('tiene_uci',bool)
                              ])

def leer_centros(ruta:str)->list[CentroSanitario]:
    result=[]
    with open(ruta,encoding='utf-8') as f:
        lector=reader(f)
        next(lector)
        for nombre,localidad,latitud,longitud,estado,num_camas,acceso_discapacitados,tiene_uci in lector:
            nombre=nombre.strip()
            localidad=localidad.strip
            ubicacion=Coordenadas(float(latitud),float(longitud))
            estado=estado.strip()
            num_camas=int(num_camas)
            acceso_discapacitados= acceso_discapacitados.strip()=='true'
            tiene_uci=tiene_uci.strip()=='true'
            result.append(CentroSanitario(nombre,localidad,ubicacion,estado,num_camas,acceso_discapacitados,tiene_uci))
    return result

def calcular_total_camas_centros_accesibles(centro:list[CentroSanitario])->int:
    result=0
    for x in centro:
        if x.acceso_discapacitados=='true':
            result+=x.num_camas
    return result

def obtener_centros_con_uci_cercanos_a(centro:list[CentroSanitario],Punto:Coordenadas,y:float)->list[tuple[str, str, Coordenadas]]:
    result=[]
    for x in centro:
        if x.tiene_uci and calcular_distancia(x.ubicacion,Punto)<=y:
            result.append((x.nombre, x.localidad, x.ubicacion))
    return result

def generar_mapa(centros: list[tuple[str, str, Coordenadas]], ruta: str) -> None:
    if len(centros) == 0:
        return

    # Calcular el centro del mapa
    latitud = 0
    longitud = 0

    for nombre, localidad, ubicacion in centros:
        latitud += ubicacion.latitud
        longitud += ubicacion.longitud

    latitud = latitud / len(centros)
    longitud = longitud / len(centros)

    # Crear el mapa
    mapa = folium.Map(location=[latitud, longitud], zoom_start=10)

    # Añadir los centros sanitarios
    for nombre, localidad, ubicacion in centros:
        folium.Marker(
            location=[ubicacion.latitud, ubicacion.longitud],
            popup=f"{nombre} - {localidad}"
        ).add_to(mapa)

    # Guardar el mapa en HTML
    mapa.save(ruta) 

