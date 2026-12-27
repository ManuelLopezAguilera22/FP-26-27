
from got import *


def test_lee_batallas() -> None:
    ruta = ("src/LAB-Juego-tronos-main/data/battles.csv")
    batallas = lee_batallas(str(ruta))

    print(f"\nSe han leído {len(batallas)} batallas")
    for titulo, muestra in (
        ("Tres primeros registros", batallas[:3]),
        ("Tres últimos registros", batallas[-3:]),
    ):
        print(f"\n{titulo}:")
        for numero, batalla in enumerate(muestra, start=1):
            print(f"\n{numero}-{batalla}")



if __name__ == "__main__":
    test_lee_batallas()



