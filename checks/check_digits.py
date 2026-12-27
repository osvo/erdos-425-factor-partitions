"""Controles finitos independientes de la nota cuts425; no importa sus scripts."""
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
import json


def digitos(p, d, pendientes):
    """Construye aristas desde el enunciado y cuenta cajas por pares de columnas."""
    corte = (d + 1) // 2
    capas = defaultdict(lambda: defaultdict(set))
    for x in product(range(p), repeat=d):
        for patron in product(pendientes, repeat=d - 1):
            y = tuple((x[i] + patron[i]) % p for i in range(d - 1)) + (x[-1],)
            z = []
            previo = 0
            for xi, yi in zip(x, y):
                z.append((xi + yi + previo) % p)
                previo = xi * yi * yi % p
            z = tuple(z)
            capa = (x[:corte], y[corte:], x[corte - 1] * y[corte - 1] ** 2 % p)
            capas[capa][z[corte:]].add(z[:corte])
    firmas = Counter()
    for columnas in capas.values():
        for b1, b2 in combinations(sorted(columnas), 2):
            for a1, a2 in combinations(sorted(columnas[b1] & columnas[b2]), 2):
                firmas[(a1, a2, b1, b2)] += 1
    rectangulos = sum(firmas.values())
    cajas = sum(v * (v - 1) // 2 for v in firmas.values())
    return len(capas), rectangulos, len(firmas), cajas


def testigo():
    archivo = Path(__file__).resolve().parents[1] / 'example.json'
    datos = json.loads(archivo.read_text(encoding='utf-8'))
    izq = [tuple(map(tuple, arista)) for arista in datos['left']]
    der = [tuple(map(tuple, arista)) for arista in datos['right']]
    assert len(set(izq + der)) == 8
    assert all(Counter(e[i] for e in izq) == Counter(e[i] for e in der)
               for i in range(3))
    p = datos['p']
    for x, y, z in izq + der:
        assert x[-1] == y[-1]
        assert all((y[i] - x[i]) % p in datos['slopes'] for i in range(len(x) - 1))
        assert z == tuple((x[i] + y[i] + (x[i - 1] * y[i - 1] ** 2 if i else 0)) % p
                          for i in range(len(x)))


if __name__ == '__main__':
    for p, d, pendientes in [(5, 3, (0, 1)), (5, 4, (0, 1)), (7, 4, (0, 1))]:
        print((p, d, pendientes), digitos(p, d, pendientes))
    testigo()
    print('example.json: ocho aristas validas, disjuntas y con multiconjuntos iguales')
