"""
Ejercicio 2 - Potencia n-esima de cada elemento

Este modulo implementa una funcion que calcula la potencia n-esima de cada
elemento de una lista usando map y funciones lambda.

"""


def nth_power_list(nums: list[int], n: int) -> list[int]:
    """
    Calcula la potencia n-ésima de cada elemento en la lista.

    Utiliza map() con una función lambda para aplicar la operación de potencia
    a cada elemento de la lista.

    Args:
        nums (list[int]): Lista de números enteros
        n (int): Exponente (debe ser >= 1)

    Returns:
        list[int]: Lista con cada elemento elevado a la potencia n

    Raises:
        ValueError: Si n < 1

    Complejidad temporal: O(n) donde n es la longitud de la lista

    Ejemplos:
        >>> nth_power_list([1, 2, 3, 4, 5], 3)
        [1, 8, 27, 64, 125]

        >>> nth_power_list([-2, -1, 0, 1, 2], 2)
        [4, 1, 0, 1, 4]

        >>> nth_power_list([1, 2, 3], 1)
        [1, 2, 3]

        >>> nth_power_list([], 5)
        []
    """
    if n < 1:
        raise ValueError(f"El exponente n debe ser >= 1, se recibió: {n}")

    return list(map(lambda x: x ** n, nums))


def test_nth_power():
    """
    Función de prueba que demuestra los casos de uso de nth_power_list.
    """
    print("=" * 70)
    print("EJERCICIO 2 - POTENCIA N-ÉSIMA DE CADA ELEMENTO")
    print("=" * 70)

    print("\n[CASO 1] Lista vacía:")
    print(f"Input: nums=[], n=3")
    result = nth_power_list([], 3)
    print(f"Output: {result}")
    assert result == [], "Caso 1 falló"
    print("[OK] PASO")

    print("\n[CASO 2] Potencia cúbica de [1,2,3,4,5]:")
    nums = [1, 2, 3, 4, 5]
    n = 3
    print(f"Input: nums={nums}, n={n}")
    result = nth_power_list(nums, n)
    print(f"Output: {result}")
    expected = [1, 8, 27, 64, 125]
    assert result == expected, f"Caso 2 falló. Esperado: {expected}, Obtenido: {result}"
    print("[OK] PASO")

    print("\n[CASO 3] Números negativos con potencia par:")
    nums = [-2, -1, 0, 1, 2]
    n = 2
    print(f"Input: nums={nums}, n={n}")
    result = nth_power_list(nums, n)
    print(f"Output: {result}")
    expected = [4, 1, 0, 1, 4]
    assert result == expected, f"Caso 3 falló. Esperado: {expected}, Obtenido: {result}"
    print("[OK] PASO")

    print("\n[CASO 4] Números negativos con potencia impar:")
    nums = [-2, -1, 0, 1, 2]
    n = 3
    print(f"Input: nums={nums}, n={n}")
    result = nth_power_list(nums, n)
    print(f"Output: {result}")
    expected = [-8, -1, 0, 1, 8]
    assert result == expected, f"Caso 4 falló. Esperado: {expected}, Obtenido: {result}"
    print("[OK] PASO")

    print("\n[CASO 5] Potencia 1 (lista original):")
    nums = [10, 20, 30, 40]
    n = 1
    print(f"Input: nums={nums}, n={n}")
    result = nth_power_list(nums, n)
    print(f"Output: {result}")
    assert result == nums, f"Caso 5 falló. Esperado: {nums}, Obtenido: {result}"
    print("[OK] PASO")

    print("\n[CASO 6] Valores grandes moderados:")
    nums = [10, 15, 20]
    n = 2
    print(f"Input: nums={nums}, n={n}")
    result = nth_power_list(nums, n)
    print(f"Output: {result}")
    expected = [100, 225, 400]
    assert result == expected, f"Caso 6 falló. Esperado: {expected}, Obtenido: {result}"
    print("[OK] PASO")

    print("\n[CASO 7] n=0 debe lanzar ValueError:")
    print(f"Input: nums=[1,2,3], n=0")
    try:
        result = nth_power_list([1, 2, 3], 0)
        print("[ERROR] FALLO - Debio lanzar ValueError")
        assert False, "Caso 7 falló - no lanzó excepción"
    except ValueError as e:
        print(f"Output: ValueError capturado: {e}")
        print("[OK] PASO")

    print("\n[CASO 8] n negativo debe lanzar ValueError:")
    print(f"Input: nums=[1,2,3], n=-2")
    try:
        result = nth_power_list([1, 2, 3], -2)
        print("[ERROR] FALLO - Debio lanzar ValueError")
        assert False, "Caso 8 falló - no lanzó excepción"
    except ValueError as e:
        print(f"Output: ValueError capturado: {e}")
        print("[OK] PASO")

    print("\n[CASO 9] Lista con ceros:")
    nums = [0, 0, 0]
    n = 100
    print(f"Input: nums={nums}, n={n}")
    result = nth_power_list(nums, n)
    print(f"Output: {result}")
    expected = [0, 0, 0]
    assert result == expected, f"Caso 9 falló. Esperado: {expected}, Obtenido: {result}"
    print("[OK] PASO")

    print("\n" + "=" * 70)
    print("TODOS LOS CASOS DE PRUEBA PASARON EXITOSAMENTE")
    print("=" * 70)


if __name__ == "__main__":
    test_nth_power()
