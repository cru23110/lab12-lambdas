"""
Ejercicio 3 - Transpuesta de una matriz

Este modulo implementa una funcion que calcula la transpuesta de una matriz
(lista de listas) usando zip, map y funciones lambda.

"""


def transpose_matrix(X: list[list]) -> list[list]:
    """
    Calcula la transpuesta de una matriz rectangular.

    La transpuesta de una matriz intercambia filas por columnas.
    Utiliza zip(*X) para desempaquetar las filas y map con lambda
    para convertir las tuplas resultantes en listas.

    Args:
        X (list[list]): Matriz rectangular (todas las filas del mismo tamaño)

    Returns:
        list[list]: La matriz transpuesta

    Raises:
        ValueError: Si la matriz no es rectangular (filas de distinto tamaño)

    Complejidad temporal: O(m*n) donde m=filas y n=columnas

    Ejemplos:
        >>> X = [[1, 2, 3], [4, 5, 6]]
        >>> transpose_matrix(X)
        [[1, 4], [2, 5], [3, 6]]

        >>> X = [[1, 2], [3, 4], [5, 6]]
        >>> transpose_matrix(X)
        [[1, 3, 5], [2, 4, 6]]

        >>> transpose_matrix([])
        []

        >>> transpose_matrix([[]])
        []
    """
    if not X:
        return []

    if len(X[0]) == 0:
        return []

    first_row_length = len(X[0])
    if any(len(row) != first_row_length for row in X):
        raise ValueError(
            "La matriz debe ser rectangular (todas las filas del mismo tamaño). "
            f"Longitudes encontradas: {[len(row) for row in X]}"
        )

    return list(map(lambda col: list(col), zip(*X)))


def test_transpose():
    """
    Función de prueba que demuestra los casos de uso de transpose_matrix.
    """
    print("=" * 70)
    print("EJERCICIO 3 - TRANSPUESTA DE UNA MATRIZ")
    print("=" * 70)

    print("\n[CASO 1] Matriz vacía:")
    X = []
    print(f"Input: {X}")
    result = transpose_matrix(X)
    print(f"Output: {result}")
    assert result == [], "Caso 1 falló"
    print("[OK] PASO")

    print("\n[CASO 2] Matriz con fila vacía [[]]:")
    X = [[]]
    print(f"Input: {X}")
    result = transpose_matrix(X)
    print(f"Output: {result}")
    assert result == [], "Caso 2 falló"
    print("[OK] PASO")

    print("\n[CASO 3] Matriz 2x3:")
    X = [
        [1, 2, 3],
        [4, 5, 6]
    ]
    print(f"Input (2x3):")
    for row in X:
        print(f"  {row}")
    result = transpose_matrix(X)
    print(f"Output (3x2):")
    for row in result:
        print(f"  {row}")
    expected = [[1, 4], [2, 5], [3, 6]]
    assert result == expected, f"Caso 3 falló. Esperado: {expected}, Obtenido: {result}"
    print("[OK] PASO")

    print("\n[CASO 4] Matriz 3x2:")
    X = [
        [1, 2],
        [3, 4],
        [5, 6]
    ]
    print(f"Input (3x2):")
    for row in X:
        print(f"  {row}")
    result = transpose_matrix(X)
    print(f"Output (2x3):")
    for row in result:
        print(f"  {row}")
    expected = [[1, 3, 5], [2, 4, 6]]
    assert result == expected, f"Caso 4 falló. Esperado: {expected}, Obtenido: {result}"
    print("[OK] PASO")

    print("\n[CASO 5] Matriz cuadrada 3x3:")
    X = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    print(f"Input (3x3):")
    for row in X:
        print(f"  {row}")
    result = transpose_matrix(X)
    print(f"Output (3x3):")
    for row in result:
        print(f"  {row}")
    expected = [
        [1, 4, 7],
        [2, 5, 8],
        [3, 6, 9]
    ]
    assert result == expected, f"Caso 5 falló. Esperado: {expected}, Obtenido: {result}"
    print("[OK] PASO")

    print("\n[CASO 6] Vector fila (1x4):")
    X = [[1, 2, 3, 4]]
    print(f"Input (1x4): {X}")
    result = transpose_matrix(X)
    print(f"Output (4x1):")
    for row in result:
        print(f"  {row}")
    expected = [[1], [2], [3], [4]]
    assert result == expected, f"Caso 6 falló. Esperado: {expected}, Obtenido: {result}"
    print("[OK] PASO")

    print("\n[CASO 7] Vector columna (4x1):")
    X = [[1], [2], [3], [4]]
    print(f"Input (4x1):")
    for row in X:
        print(f"  {row}")
    result = transpose_matrix(X)
    print(f"Output (1x4): {result}")
    expected = [[1, 2, 3, 4]]
    assert result == expected, f"Caso 7 falló. Esperado: {expected}, Obtenido: {result}"
    print("[OK] PASO")

    print("\n[CASO 8] Matriz con diferentes tipos de datos:")
    X = [
        [1, 'a', 3.5],
        [2, 'b', 4.5]
    ]
    print(f"Input (2x3):")
    for row in X:
        print(f"  {row}")
    result = transpose_matrix(X)
    print(f"Output (3x2):")
    for row in result:
        print(f"  {row}")
    expected = [[1, 2], ['a', 'b'], [3.5, 4.5]]
    assert result == expected, f"Caso 8 falló. Esperado: {expected}, Obtenido: {result}"
    print("[OK] PASO")

    print("\n[CASO 9] Matriz irregular (debe lanzar ValueError):")
    X = [
        [1, 2, 3],
        [4, 5],
        [6, 7, 8, 9]
    ]
    print(f"Input (filas irregulares):")
    for row in X:
        print(f"  {row}")
    try:
        result = transpose_matrix(X)
        print("[ERROR] FALLO - Debio lanzar ValueError")
        assert False, "Caso 9 falló - no lanzó excepción"
    except ValueError as e:
        print(f"Output: ValueError capturado: {e}")
        print("[OK] PASO")

    print("\n[CASO 10] Doble transpuesta (A^T)^T = A:")
    X = [
        [1, 2, 3],
        [4, 5, 6]
    ]
    print(f"Input: {X}")
    result1 = transpose_matrix(X)
    result2 = transpose_matrix(result1)
    print(f"Transpuesta: {result1}")
    print(f"Doble transpuesta: {result2}")
    assert result2 == X, "Caso 10 falló - doble transpuesta no igual a original"
    print("[OK] PASO")

    print("\n" + "=" * 70)
    print("TODOS LOS CASOS DE PRUEBA PASARON EXITOSAMENTE")
    print("=" * 70)


if __name__ == "__main__":
    test_transpose()
