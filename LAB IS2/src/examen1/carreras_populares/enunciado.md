# Fundamentos de Programación · Prueba de Python (Modelo A)

**Duración: 50 minutos**

Se dispone de datos sobre carreras populares celebradas en varias ciudades españolas. Los datos están almacenados en el archivo *carreras.csv*, del que se muestra un extracto de sus tres primeras líneas:

```csv
id_carrera,nombre,ciudad,fecha,distancia_km,inscritos,finalistas,patrocinadores,solidaria
1,Carrera del Puerto de Málaga,Málaga,14/04/2025,15.0,5802,5291,"[('Radio Meta', 3150.0), ('Calzados Atlas', 1250.0)]",Sí
2,Volta a Peu Valencia,Valencia,25/05/2026,10.0,3429,2792,"[('Banco Ribera', 2800.0)]",No
```

Cada línea del archivo CSV incluye la siguiente información sobre una carrera: el **identificador de la carrera**, el **nombre**, la **ciudad**, la **fecha** de celebración, la **distancia** en kilómetros, el número de **inscritos**, el número de **finalistas** (corredores que llegaron a meta), los **patrocinadores** de la carrera (una lista de pares con cada patrocinador y su aportación en euros) y si la carrera es **solidaria** (`Sí`) o no (`No`).

Por ejemplo, en el CSV se puede observar:

- La primera línea es una línea de cabecera.
- En la segunda línea se indica que el **14/04/2025** se celebró en **Málaga** la **Carrera del Puerto de Málaga**, de **15.0** km, con **5802** inscritos, de los que **5291** llegaron a meta. La patrocinaron **Radio Meta**, que aportó **3150.0** euros, y **Calzados Atlas**, que aportó **1250.0** euros, y fue una carrera **solidaria**.

## Proyecto que se le requiere implementar

El proyecto debe tener la siguiente estructura de carpetas:

- ***data:*** carpeta en la que se ubica el fichero *carreras.csv*
- ***doc:*** carpeta en la que se ubica el fichero *identificacion.md* que debe rellenar con sus datos
- ***src:*** carpeta en la que se ubican los módulos Python ***carreras.py*** y ***carreras_test.py***

Para implementar los ejercicios que se solicitan **utilice obligatoriamente** la definición del *NamedTuple* que se indica a continuación:

```python
from datetime import datetime, date
from typing import NamedTuple

Carrera = NamedTuple("Carrera", [
    ("id_carrera", int),
    ("nombre", str),
    ("ciudad", str),
    ("fecha", date),
    ("distancia_km", float),
    ("inscritos", int),
    ("finalistas", int),
    ("patrocinadores", list[tuple[str, float]]),
    ("solidaria", bool)
])
```

Se pide implementar las funciones de los ejercicios que figuran a continuación en el módulo ***carreras.py*** y sus correspondientes **funciones de prueba con los parámetros adecuados** en el módulo ***carreras_test.py***. Puede definir funciones auxiliares cuando lo considere necesario. Cada ejercicio indica su puntuación. Las pruebas solo puntúan si las funciones *test* tienen los parámetros adecuados, se pueden ejecutar y su resultado coincide con el esperado.

## Ejercicio 1 (3,00 puntos)

**lee_carreras**: dada una cadena de texto con la ruta de un fichero *CSV*, devuelve una lista de tuplas de tipo Carrera con la información contenida en el fichero.

```python
def lee_carreras(ruta_fichero: str) -> list[Carrera]:
```

Para realizar la función anterior, se recomienda que se ayude de las siguientes funciones auxiliares:

- **parsea_fecha:** dada una cadena con una fecha en formato "%d/%m/%Y", devuelve la fecha correspondiente.

```python
def parsea_fecha(fecha: str) -> date:
```

- **parsea_patrocinadores:** dada una cadena que incluye los patrocinadores, devuelve la lista de tuplas correspondiente, en la que cada tupla contiene un patrocinador y su aportación. Por ejemplo, para la cadena `"[('Radio Meta', 3150.0), ('Calzados Atlas', 1250.0)]"` devuelve la lista `[('Radio Meta', 3150.0), ('Calzados Atlas', 1250.0)]`.

```python
def parsea_patrocinadores(patrocinadores: str) -> list[tuple[str, float]]:
```

- **parsea_solidaria:** dada la cadena `"Sí"` o `"No"`, devuelve `True` o `False`, respectivamente.

```python
def parsea_solidaria(solidaria: str) -> bool:
```

Resultados esperados:

```text
TEST lee_carreras
Número de registros leídos: 60

Los dos primeros registros son:
Carrera(id_carrera=1, nombre='Carrera del Puerto de Málaga', ciudad='Málaga', fecha=datetime.date(2025, 4, 14), distancia_km=15.0, inscritos=5802, finalistas=5291, patrocinadores=[('Radio Meta', 3150.0), ('Calzados Atlas', 1250.0)], solidaria=True)
Carrera(id_carrera=2, nombre='Volta a Peu Valencia', ciudad='Valencia', fecha=datetime.date(2026, 5, 25), distancia_km=10.0, inscritos=3429, finalistas=2792, patrocinadores=[('Banco Ribera', 2800.0)], solidaria=False)

Los dos últimos registros son:
Carrera(id_carrera=59, nombre='Carrera del Parque Grande', ciudad='Zaragoza', fecha=datetime.date(2026, 4, 2), distancia_km=21.1, inscritos=2010, finalistas=1854, patrocinadores=[('Frutas Vega', 850.0)], solidaria=True)
Carrera(id_carrera=60, nombre='San Silvestre Zaragozana', ciudad='Zaragoza', fecha=datetime.date(2026, 3, 14), distancia_km=10.0, inscritos=2575, finalistas=2520, patrocinadores=[('Deportes Giralda', 4350.0), ('Frutas Vega', 3350.0)], solidaria=True)
```

## Ejercicio 2 (3,00 puntos)

**carreras_por_distancia**: dada una lista de tuplas de tipo Carrera, el nombre de una ciudad y dos distancias opcionales, una *distancia mínima* y otra *distancia máxima*, con valor por defecto None, devuelve una lista de tuplas *(nombre, fecha, porcentaje de finalistas)* con las carreras celebradas en dicha ciudad cuya distancia está en el intervalo indicado, **ordenada de mayor a menor porcentaje de finalistas**.

El porcentaje de finalistas es `finalistas / inscritos * 100`, **redondeado a un decimal** con `round`.

Con relación al intervalo, tenga en cuenta que:

- si ambas distancias son None, se incluyen todas las carreras de la ciudad;
- si solo la distancia mínima es None, se consideran las carreras hasta la distancia máxima (inclusive);
- si solo la distancia máxima es None, se consideran las carreras desde la distancia mínima (inclusive);
- si se especifican ambas, se toman las carreras comprendidas entre ambas distancias, ambas inclusive.

```python
def carreras_por_distancia(carreras: list[Carrera],
                           ciudad: str,
                           distancia_minima: float | None = None,
                           distancia_maxima: float | None = None) -> list[tuple[str, date, float]]:
```

Resultados esperados:

```text
TEST carreras_por_distancia
Las carreras de Sevilla entre None y None km son:
Carrera de Triana (2025-03-04): 97.0% de finalistas.
Carrera de Triana (2025-12-17): 96.2% de finalistas.
Carrera de la Cartuja (2025-06-17): 93.5% de finalistas.
Carrera de Triana (2025-09-30): 88.1% de finalistas.
Carrera Nocturna del Guadalquivir (2026-06-01): 86.1% de finalistas.
Carrera de Triana (2025-09-03): 85.4% de finalistas.
Carrera Nocturna del Guadalquivir (2025-11-17): 82.0% de finalistas.

TEST carreras_por_distancia
Las carreras de Valencia entre 10.0 y None km son:
Carrera Ciudad de las Ciencias (2026-03-05): 97.4% de finalistas.
Volta a Peu Valencia (2025-03-14): 97.3% de finalistas.
Carrera Ciudad de las Ciencias (2025-08-13): 91.0% de finalistas.
Volta a Peu Valencia (2026-07-14): 89.1% de finalistas.
Volta a Peu Valencia (2026-05-25): 81.4% de finalistas.

TEST carreras_por_distancia
Las carreras de Málaga entre None y 10.0 km son:
Carrera Urbana de Málaga (2026-06-21): 99.4% de finalistas.
Carrera del Puerto de Málaga (2026-07-03): 93.2% de finalistas.
Subida a Gibralfaro (2026-05-29): 90.5% de finalistas.
Carrera del Puerto de Málaga (2025-12-24): 87.7% de finalistas.

TEST carreras_por_distancia
Las carreras de Bilbao entre 7.5 y 15.0 km son:
Carrera de la Ría (2025-07-08): 92.3% de finalistas.
Carrera de la Ría (2026-01-31): 87.9% de finalistas.
Subida a Artxanda (2025-05-21): 85.9% de finalistas.
Bilbao Night Run (2025-05-06): 83.5% de finalistas.
Bilbao Night Run (2026-10-25): 81.3% de finalistas.
```

## Ejercicio 3 (4,00 puntos)

**patrocinador_mas_frecuente**: dada una lista de tuplas de tipo Carrera y un valor lógico *solo_solidarias*, con valor por defecto False, devuelve un diccionario cuya clave es el nombre de una ciudad y cuyo valor es el patrocinador más frecuente en dicha ciudad, es decir, el que ha patrocinado más carreras en ella. Si *solo_solidarias* es True, **solo se consideran las carreras solidarias**. Las ciudades sin ninguna carrera que cumpla la condición no aparecen en el diccionario.

```python
def patrocinador_mas_frecuente(carreras: list[Carrera],
                               solo_solidarias: bool = False) -> dict[str, str]:
```

Resultados esperados (el orden en que aparecen las ciudades puede variar):

```text
TEST patrocinador_mas_frecuente
Considerando solo carreras solidarias: False
En Málaga el patrocinador más frecuente es Seguros Faro.
En Valencia el patrocinador más frecuente es Banco Ribera.
En Granada el patrocinador más frecuente es Deportes Giralda.
En Bilbao el patrocinador más frecuente es Deportes Giralda.
En Sevilla el patrocinador más frecuente es Aguas del Sur.
En Zaragoza el patrocinador más frecuente es Frutas Vega.

TEST patrocinador_mas_frecuente
Considerando solo carreras solidarias: True
En Málaga el patrocinador más frecuente es Seguros Faro.
En Granada el patrocinador más frecuente es Deportes Giralda.
En Valencia el patrocinador más frecuente es Seguros Faro.
En Zaragoza el patrocinador más frecuente es Frutas Vega.
En Bilbao el patrocinador más frecuente es Calzados Atlas.
En Sevilla el patrocinador más frecuente es Banco Ribera.
```
