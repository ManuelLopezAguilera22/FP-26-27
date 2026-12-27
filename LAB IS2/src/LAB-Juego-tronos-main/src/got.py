from collections import defaultdict
from csv import reader
from typing import NamedTuple
from parsers import *
BatallaGOT = NamedTuple('BatallaGOT',                         
                        [
                            ('nombre', str),
                            ('rey_atacante', str),
                            ('rey_atacado', str),
                            ('gana_atacante', bool),
                            ('muertes_principales', bool),
                            ('comandantes_atacantes', list[str]),
                            ('comandantes_atacados', list[str]),
                            ('region', str),
                            ('num_atacantes', int|None),
                            ('num_atacados',int|None)
                        ])





def lee_batallas(ruta:str)->list[BatallaGOT]:
    result=[]
    with open(ruta,encoding="UTF-8") as f:
        lector=reader(f)
        next(lector)
        for name,attacker_king,defender_king,attacker_outcome,major_death,attacker_commander,defender_commander,region,attacker_size,defender_size in lector:
            name=name.strip()
            attacker_king=attacker_king.strip()
            defender_king=defender_king.strip()
            attacker_outcome=parseo_attacker_outcome(attacker_outcome)
            major_death=parseo_muertes_principales(major_death)
            attacker_commander=parseo_attacker_outcome(attacker_commander)
            defender_commander=parseo_attacker_outcome(defender_commander)
            region=region.strip()
            attacker_size=parseo_attacker_size(attacker_size)
            defender_size=parseo_attacker_size(defender_size)
            result.append(BatallaGOT(name,attacker_king,defender_king,attacker_outcome,major_death,attacker_commander,defender_commander,region,attacker_size,defender_size))
    return result


def reyes_mayor_menor_ejercito(batallas: list[BatallaGOT]) -> tuple[str, str]:
    agregador = defaultdict(int)

    for x in batallas:
        clave1=x.rey_atacante
        clave2=x.rey_atacado

        if clave1 in agregador:
            pass