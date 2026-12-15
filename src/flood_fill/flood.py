"""Relleno por búsqueda en profundidad. Se numeran filas y columnas desde cero."""

FILAS, COLUMNAS, MURO, PUERTA = 8, 10, 4, 3


def recorrido(abierto=True):
    """Devuelve el muro y las celdas en orden de visita (x, y) según se deje abierto el hueco."""
    muro = {(MURO, y) for y in range(FILAS) if not abierto or y != PUERTA}
    visitas = {}

    def flood(x, y):
        """Pinta la columna x y fila y sin devolver valor. Marcar antes de avanzar evita ciclos."""
        if not (0 <= x < COLUMNAS and 0 <= y < FILAS):
            return
        if (x, y) in muro or (x, y) in visitas:
            return
        visitas[x, y] = len(visitas)
        flood(x + 1, y)
        flood(x - 1, y)
        flood(x, y + 1)
        flood(x, y - 1)

    flood(0, 0)
    return muro, list(visitas)


if __name__ == '__main__':
    for estado in (True, False):
        pared, ruta = recorrido(estado)
        print(estado, FILAS, COLUMNAS, len(pared), len(ruta), ruta[:20])
