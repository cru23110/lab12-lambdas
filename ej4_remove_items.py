"""
Ejercicio 4 - Eliminar elementos indicados de una lista

Este modulo implementa una funcion que elimina elementos especificos de una lista
usando filter y funciones lambda.

"""

from typing import Iterable, Any


def remove_items(items: Iterable[Any], to_remove: Iterable[Any]) -> list[Any]:
    """
    Elimina todos los elementos contenidos en to_remove de la lista items.

    Utiliza filter() con una función lambda para mantener solo los elementos
    que NO están en to_remove. Convierte to_remove a set para búsquedas O(1).

    Args:
        items (Iterable[Any]): Iterable con elementos originales
        to_remove (Iterable[Any]): Iterable con elementos a eliminar

    Returns:
        list[Any]: Nueva lista sin los elementos indicados

    Complejidad temporal: O(n + m) donde n=len(items) y m=len(to_remove)
                         O(n) para crear el set, O(m) para filtrar

    Notas:
        - Preserva el orden original de los elementos
        - Respeta mayúsculas/minúsculas (case-sensitive)
        - Elimina TODAS las apariciones de elementos duplicados
        - Elementos en to_remove que no existen en items se ignoran sin error

    Ejemplos:
        >>> remove_items(["rojo","verde","azul","amarillo"], ["amarillo","café"])
        ['rojo', 'verde', 'azul']

        >>> remove_items([1, 2, 3, 2, 4, 2, 5], [2, 4])
        [1, 3, 5]

        >>> remove_items([1, 2, 3], [])
        [1, 2, 3]

        >>> remove_items([], [1, 2, 3])
        []
    """
    removal_set = set(to_remove)
    return list(filter(lambda x: x not in removal_set, items))


def test_remove_items():
    """
    Función de prueba que demuestra los casos de uso de remove_items.
    """
    print("=" * 70)
    print("EJERCICIO 4 - ELIMINAR ELEMENTOS INDICADOS DE UNA LISTA")
    print("=" * 70)

    print("\n[CASO 1] to_remove vacío:")
    items = [1, 2, 3, 4, 5]
    to_remove = []
    print(f"Input: items={items}, to_remove={to_remove}")
    result = remove_items(items, to_remove)
    print(f"Output: {result}")
    assert result == items, "Caso 1 falló"
    print("[OK] PASO")

    print("\n[CASO 2] items vacío:")
    items = []
    to_remove = [1, 2, 3]
    print(f"Input: items={items}, to_remove={to_remove}")
    result = remove_items(items, to_remove)
    print(f"Output: {result}")
    assert result == [], "Caso 2 falló"
    print("[OK] PASO")

    print("\n[CASO 3] Ejemplo de colores:")
    items = ["rojo", "verde", "azul", "amarillo", "gris", "blanco", "negro"]
    to_remove = ["amarillo", "café", "blanco"]
    print(f"Input: items={items}")
    print(f"       to_remove={to_remove}")
    result = remove_items(items, to_remove)
    print(f"Output: {result}")
    expected = ["rojo", "verde", "azul", "gris", "negro"]
    assert result == expected, f"Caso 3 falló. Esperado: {expected}, Obtenido: {result}"
    print("[OK] PASO")

    print("\n[CASO 4] Elementos repetidos (todas las apariciones se eliminan):")
    items = [1, 2, 3, 2, 4, 2, 5, 2]
    to_remove = [2, 4]
    print(f"Input: items={items}, to_remove={to_remove}")
    result = remove_items(items, to_remove)
    print(f"Output: {result}")
    expected = [1, 3, 5]
    assert result == expected, f"Caso 4 falló. Esperado: {expected}, Obtenido: {result}"
    print("[OK] PASO")
    
    print("\n[CASO 5] Elementos no presentes en items:")
    items = ["a", "b", "c", "d"]
    to_remove = ["x", "y", "z", "b"]
    print(f"Input: items={items}, to_remove={to_remove}")
    result = remove_items(items, to_remove)
    print(f"Output: {result}")
    expected = ["a", "c", "d"]
    assert result == expected, f"Caso 5 falló. Esperado: {expected}, Obtenido: {result}"
    print("[OK] PASO")

    print("\n[CASO 6] Preservar orden original:")
    items = [5, 3, 8, 1, 9, 2, 7]
    to_remove = [3, 9]
    print(f"Input: items={items}, to_remove={to_remove}")
    result = remove_items(items, to_remove)
    print(f"Output: {result}")
    expected = [5, 8, 1, 2, 7]
    assert result == expected, f"Caso 6 falló. Esperado: {expected}, Obtenido: {result}"
    print("[OK] PASO - Orden preservado")

    print("\n[CASO 7] Case-sensitive (respeta mayúsculas/minúsculas):")
    items = ["Rojo", "rojo", "ROJO", "Verde", "verde"]
    to_remove = ["rojo"]
    print(f"Input: items={items}, to_remove={to_remove}")
    result = remove_items(items, to_remove)
    print(f"Output: {result}")
    expected = ["Rojo", "ROJO", "Verde", "verde"]
    assert result == expected, f"Caso 7 falló. Esperado: {expected}, Obtenido: {result}"
    print("[OK] PASO - Solo removio 'rojo' (minusculas)")

    print("\n[CASO 8] Tipos mezclados:")
    items = [1, "1", 2, "2", 3, "3"]
    to_remove = [1, "2"]
    print(f"Input: items={items}, to_remove={to_remove}")
    result = remove_items(items, to_remove)
    print(f"Output: {result}")
    expected = ["1", 2, 3, "3"]
    assert result == expected, f"Caso 8 falló. Esperado: {expected}, Obtenido: {result}"
    print("[OK] PASO - Distingue entre int y str")

    print("\n[CASO 9] Remover todos los elementos:")
    items = [1, 2, 3]
    to_remove = [1, 2, 3, 4, 5]
    print(f"Input: items={items}, to_remove={to_remove}")
    result = remove_items(items, to_remove)
    print(f"Output: {result}")
    assert result == [], "Caso 9 falló"
    print("[OK] PASO")

    print("\n[CASO 10] Duplicados en to_remove (no afecta el resultado):")
    items = ["a", "b", "c", "d", "e"]
    to_remove = ["b", "b", "b", "d", "d"]
    print(f"Input: items={items}, to_remove={to_remove}")
    result = remove_items(items, to_remove)
    print(f"Output: {result}")
    expected = ["a", "c", "e"]
    assert result == expected, f"Caso 10 falló. Esperado: {expected}, Obtenido: {result}"
    print("[OK] PASO")

    print("\n[CASO 11] Usando generadores (Iterable):")
    items = (x for x in range(10))
    to_remove = (x for x in [2, 4, 6, 8])
    print(f"Input: items=range(10), to_remove=[2,4,6,8]")
    result = remove_items(items, to_remove)
    print(f"Output: {result}")
    expected = [0, 1, 3, 5, 7, 9]
    assert result == expected, f"Caso 11 falló. Esperado: {expected}, Obtenido: {result}"
    print("[OK] PASO - Funciona con iterables")

    print("\n" + "=" * 70)
    print("TODOS LOS CASOS DE PRUEBA PASARON EXITOSAMENTE")
    print("=" * 70)


if __name__ == "__main__":
    test_remove_items()
