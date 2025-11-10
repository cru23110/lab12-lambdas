"""
Ejercicio 1 - Ordenar lista de diccionarios por clave

Este modulo implementa una funcion que ordena una lista de diccionarios
basandose en una clave especifica usando funciones lambda.
"""


def sort_dicts_by_key(items: list[dict], key: str, reverse: bool = False) -> list[dict]:
    """
    Ordena una lista de diccionarios por una clave específica.

    Utiliza la función sorted() con una función lambda como key.
    Los diccionarios que no tienen la clave especificada se colocan al final.
    Los valores se convierten a string para evitar errores de comparación entre tipos.

    Args:
        items (list[dict]): Lista de diccionarios a ordenar
        key (str): Clave por la cual ordenar
        reverse (bool): Si True, ordena en orden descendente. Por defecto False.

    Returns:
        list[dict]: Nueva lista ordenada de diccionarios

    Complejidad temporal: O(n log n) donde n es el número de diccionarios

    Ejemplos:
        >>> items = [
        ...     {"brand": "Ford", "model": "Mustang", "year": 1964},
        ...     {"brand": "Tesla", "model": "Model 3", "year": 2017}
        ... ]
        >>> result = sort_dicts_by_key(items, "model")
        >>> result[0]["model"]
        'Model 3'

        >>> items_with_missing = [
        ...     {"name": "Alice", "age": 30},
        ...     {"name": "Bob"},
        ...     {"name": "Charlie", "age": 25}
        ... ]
        >>> result = sort_dicts_by_key(items_with_missing, "age")
        >>> result[0]["name"]
        'Charlie'
    """
    return sorted(
        items,
        key=lambda d: (d.get(key) is None, str(d.get(key, ""))),
        reverse=reverse
    )


def test_sort_dicts():
    """
    Función de prueba que demuestra los casos de uso de sort_dicts_by_key.
    """
    print("=" * 70)
    print("EJERCICIO 1 - ORDENAR LISTA DE DICCIONARIOS")
    print("=" * 70)

    print("\n[CASO 1] Lista vacia:")
    print(f"Input: []")
    result = sort_dicts_by_key([], "any_key")
    print(f"Output: {result}")
    assert result == [], "Caso 1 falló"
    print("[OK] PASO")

    print("\n[CASO 2] Orden ascendente por 'model':")
    items = [
        {"brand": "Ford", "model": "Mustang", "year": 1964},
        {"brand": "Tesla", "model": "Model 3", "year": 2017},
        {"brand": "Toyota", "model": "Corolla", "year": 2005}
    ]
    print(f"Input: {items}")
    result = sort_dicts_by_key(items, "model")
    print(f"Output: {result}")
    assert result[0]["model"] == "Corolla", "Caso 2 falló"
    assert result[1]["model"] == "Model 3", "Caso 2 falló"
    assert result[2]["model"] == "Mustang", "Caso 2 falló"
    print("[OK] PASO")

    print("\n[CASO 3] Orden descendente por 'year':")
    result = sort_dicts_by_key(items, "year", reverse=True)
    print(f"Output: {result}")
    assert result[0]["year"] == 2017, "Caso 3 falló"
    assert result[1]["year"] == 2005, "Caso 3 falló"
    assert result[2]["year"] == 1964, "Caso 3 falló"
    print("[OK] PASO")

    print("\n[CASO 4] Diccionarios con clave faltante:")
    items_with_missing = [
        {"brand": "Ford", "model": "Mustang", "year": 1964},
        {"brand": "VW", "year": 1998},
        {"brand": "Tesla", "model": "Model 3", "year": 2017},
        {"brand": "Honda", "year": 2020}
    ]
    print(f"Input: {items_with_missing}")
    result = sort_dicts_by_key(items_with_missing, "model")
    print(f"Output: {result}")
    assert "model" in result[0], "Caso 4 fallo"
    assert "model" in result[1], "Caso 4 fallo"
    assert "model" not in result[2], "Caso 4 fallo"
    assert "model" not in result[3], "Caso 4 fallo"
    print("[OK] PASO - Elementos sin clave al final")

    print("\n[CASO 5] Tipos mezclados en la clave:")
    items_mixed = [
        {"id": "A100", "value": 50},
        {"id": 200, "value": 30},
        {"id": "B50", "value": 70},
        {"id": 100, "value": 40}
    ]
    print(f"Input: {items_mixed}")
    result = sort_dicts_by_key(items_mixed, "id")
    print(f"Output: {result}")
    print("[OK] PASO - Sin errores de tipo")

    print("\n[CASO 6] Orden ascendente por 'value' (numerico):")
    result = sort_dicts_by_key(items_mixed, "value")
    print(f"Output: {result}")
    assert result[0]["value"] == 30, "Caso 6 fallo"
    assert result[1]["value"] == 40, "Caso 6 fallo"
    assert result[2]["value"] == 50, "Caso 6 fallo"
    assert result[3]["value"] == 70, "Caso 6 fallo"
    print("[OK] PASO")

    print("\n" + "=" * 70)
    print("TODOS LOS CASOS DE PRUEBA PASARON EXITOSAMENTE")
    print("=" * 70)


if __name__ == "__main__":
    test_sort_dicts()
