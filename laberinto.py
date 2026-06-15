import time

# Laberinto del examen
laberinto = [
    ['F', 1, 1, 1, 0, 1, 1, 1, 1],
    [-2, 0, 0, -1, 0, 1, 0, 1, 0],
    [1, 1, 0, 1, 1, 1, 0, 1, 0],
    [0, 1, 0, -1, 0, 0, 0, -1, 0],
    [1, 1, 1, 1, 1, 1, 1, 1, 0],
    [-1, 0, 0, 0, 0, 0, 0, 1, 1],
    [1, 1, 1, 1, -1, 1, 1, 1, 0],
    [1, 0, 0, 1, 0, 1, 0, 1, 0],
    ['I', 1, -1, 1, 1, 1, 0, 1, 1]
]

FILAS = len(laberinto)
COLUMNAS = len(laberinto[0])

# Matriz solución
solucion = [[0 for _ in range(COLUMNAS)] for _ in range(FILAS)]

# Movimientos: abajo, derecha, arriba, izquierda
movimientos = [
    (1, 0),
    (0, 1),
    (-1, 0),
    (0, -1)
]


def mostrar_matriz(matriz):
    for fila in matriz:
        print(" ".join(f"{str(x):>2}" for x in fila))
    print()


def es_valido(fila, columna, visitado):
    return (
        0 <= fila < FILAS
        and 0 <= columna < COLUMNAS
        and laberinto[fila][columna] != 0
        and not visitado[fila][columna]
    )


def perdida_vida(valor):
    if valor == -1:
        return 1
    elif valor == -2:
        return 2
    return 0


def backtracking(fila, columna, vidas, visitado):

    # Llegó a la meta (F)
    if fila == 0 and columna == 0:
        solucion[fila][columna] = 1

        print("\n" + "=" * 40)
        print("¡SALIDA ENCONTRADA!")
        print("=" * 40)

        print("\nMATRIZ SOLUCIÓN:")
        mostrar_matriz(solucion)

        return True

    visitado[fila][columna] = True
    solucion[fila][columna] = 1

    print(f"Posición actual: ({fila}, {columna})")
    print(f"Vidas restantes: {vidas}")
    mostrar_matriz(solucion)

    time.sleep(0)

    for df, dc in movimientos:

        nueva_fila = fila + df
        nueva_columna = columna + dc

        if es_valido(nueva_fila, nueva_columna, visitado):

            valor = laberinto[nueva_fila][nueva_columna]

            if valor in ['I', 'F']:
                costo = 0
            else:
                costo = perdida_vida(valor)

            nuevas_vidas = vidas - costo

            # Debe quedar al menos 1 vida
            if nuevas_vidas > 0:

                if backtracking(
                    nueva_fila,
                    nueva_columna,
                    nuevas_vidas,
                    visitado
                ):
                    return True

    # Backtracking
    solucion[fila][columna] = 0
    visitado[fila][columna] = False

    return False


def main():

    print("=" * 40)
    print("LABERINTO ORIGINAL")
    print("=" * 40)

    mostrar_matriz(laberinto)

    visitado = [
        [False for _ in range(COLUMNAS)]
        for _ in range(FILAS)
    ]

    fila_inicio = 8
    columna_inicio = 0

    vidas_iniciales = 3

    print("\nIniciando búsqueda...\n")

    encontrado = backtracking(
        fila_inicio,
        columna_inicio,
        vidas_iniciales,
        visitado
    )

    if not encontrado:
        print("\nNO SE ENCONTRÓ UNA RUTA VÁLIDA")


if __name__ == "__main__":
    main()