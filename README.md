# Laboratorio 12 - Funciones Lambda en Python

**Autor:** Juan Cruz - 23110
**Fecha:** 2025

## Video Demostrativo

(https://drive.google.com/file/d/1A5jaQi9FDccTjz5uRN-JwSQBiSLTTuLO/view?usp=drive_link)

---

## Descripcion

Implementacion de 4 ejercicios que demuestran el uso de **funciones lambda** en Python junto con operadores y funciones de orden superior como `sorted`, `map`, `filter` y `zip`.

Este laboratorio cumple con todos los requisitos especificados y utiliza unicamente la biblioteca estandar de Python (stdlib).

---

## Estructura del Proyecto

```
lab12-lambdas/
├── main.py                   # Menu principal interactivo
├── ej1_sort_dicts.py         # Ejercicio 1: Ordenar diccionarios
├── ej2_powers.py             # Ejercicio 2: Potencias n-esimas
├── ej3_transpose.py          # Ejercicio 3: Transponer matrices
├── ej4_remove_items.py       # Ejercicio 4: Eliminar elementos
├── README.md                 # Este archivo
├── PLAN_DE_TRABAJO.md        # Plan de implementacion (no se sube)
└── LAB12_Instrucciones_para_codigo.md  # Instrucciones originales (no se sube)
```

---

## Ejercicios Implementados

### Ejercicio 1: Ordenar Lista de Diccionarios (25%)

**Archivo:** `ej1_sort_dicts.py`

**Función:** `sort_dicts_by_key(items: list[dict], key: str, reverse: bool = False) -> list[dict]`

**Descripción:**
Ordena una lista de diccionarios por una clave especifica usando `sorted()` con funciones lambda.

**Características:**

- Maneja diccionarios sin la clave especificada (los coloca al final)
- Soporta orden ascendente y descendente
- Normaliza tipos mixtos a string para evitar errores de comparación
- Complejidad temporal: O(n log n)

**Ejemplo de uso:**

```python
items = [
    {"brand": "Ford", "model": "Mustang", "year": 1964},
    {"brand": "Tesla", "model": "Model 3", "year": 2017},
    {"brand": "Toyota", "model": "Corolla", "year": 2005}
]
result = sort_dicts_by_key(items, "model")
# Output: Ordenado alfabéticamente por 'model'
```

**Casos de prueba incluidos:**

- Lista vacia
- Orden ascendente/descendente
- Diccionarios con claves faltantes
- Tipos mezclados (int y str)

---

### Ejercicio 2: Potencia n-ésima (25%)

**Archivo:** `ej2_powers.py`

**Función:** `nth_power_list(nums: list[int], n: int) -> list[int]`

**Descripción:**
Calcula la potencia n-ésima de cada elemento usando `map()` con funciones lambda.

**Características:**

- Valida que n >= 1 (lanza `ValueError` si no)
- Funciona con números negativos y cero
- Retorna lista (no generador)
- Complejidad temporal: O(n)

**Ejemplo de uso:**

```python
result = nth_power_list([1, 2, 3, 4, 5], 3)
# Output: [1, 8, 27, 64, 125]

result = nth_power_list([-2, -1, 0, 1, 2], 2)
# Output: [4, 1, 0, 1, 4]
```

**Casos de prueba incluidos:**

- Lista vacia
- Números negativos y cero
- n=1 (identidad)
- Validación de n < 1 (ValueError)
- Valores grandes moderados

---

### Ejercicio 3: Transpuesta de Matriz (25%)

**Archivo:** `ej3_transpose.py`

**Función:** `transpose_matrix(X: list[list]) -> list[list]`

**Descripción:**
Calcula la transpuesta de una matriz rectangular usando `zip()` y `map()` con lambda.

**Características:**

- Valida que la matriz sea rectangular (lanza `ValueError` si no)
- Maneja casos especiales: `[]` → `[]`, `[[]]` → `[]`
- Soporta diferentes tipos de datos
- Complejidad temporal: O(m\*n)

**Ejemplo de uso:**

```python
X = [
    [1, 2, 3],
    [4, 5, 6]
]
result = transpose_matrix(X)
# Output: [[1, 4], [2, 5], [3, 6]]
```

**Casos de prueba incluidos:**

- Matriz vacia y con fila vacia
- Matrices rectangulares (2x3, 3x2)
- Matriz cuadrada (3x3)
- Vectores fila y columna (1xN, Nx1)
- Validación de matriz irregular (ValueError)
- Doble transpuesta (A^T)^T = A

---

### Ejercicio 4: Eliminar Elementos (25%)

**Archivo:** `ej4_remove_items.py`

**Función:** `remove_items(items: Iterable[Any], to_remove: Iterable[Any]) -> list[Any]`

**Descripción:**
Elimina elementos especificados de una lista usando `filter()` con funciones lambda.

**Características:**

- Convierte `to_remove` a `set` para búsquedas O(1)
- Preserva el orden original
- Elimina TODAS las apariciones de duplicados
- Case-sensitive (respeta mayúsculas/minúsculas)
- Complejidad temporal: O(n + m)

**Ejemplo de uso:**

```python
result = remove_items(
    ["rojo", "verde", "azul", "amarillo", "gris", "blanco", "negro"],
    ["amarillo", "cafe", "blanco"]
)
# Output: ["rojo", "verde", "azul", "gris", "negro"]
```

**Casos de prueba incluidos:**

- Listas vacias (items y to_remove)
- Elementos repetidos
- Elementos no presentes
- Preservación del orden
- Case-sensitivity
- Tipos mezclados (int vs str)
- Uso con iterables (generadores)

---

## Ejecucion

### Menu Principal (Recomendado)

Para ejecutar el proyecto con un menu interactivo:

```bash
python main.py
```

El menu te permite:

- Ejecutar ejercicios individuales (1-4)
- Ejecutar todos los ejercicios en secuencia
- Salir del programa

### Ejecucion Individual

Para ejecutar cada ejercicio individualmente:

```bash
# Ejercicio 1
python ej1_sort_dicts.py

# Ejercicio 2
python ej2_powers.py

# Ejercicio 3
python ej3_transpose.py

# Ejercicio 4
python ej4_remove_items.py
```

Cada script imprime los resultados de todos sus casos de prueba en la consola.

---

## Requisitos

- Python 3.10 o superior (por el uso de type hints con `list[dict]`)
- No se requieren librerías externas (solo stdlib)

---

## Características Generales

### Uso de Lambda

Todos los ejercicios utilizan funciones lambda de forma explícita:

- **Ejercicio 1:** `key=lambda d: (d.get(key) is None, str(d.get(key, "")))`
- **Ejercicio 2:** `map(lambda x: x ** n, nums)`
- **Ejercicio 3:** `map(lambda col: list(col), zip(*X))`
- **Ejercicio 4:** `filter(lambda x: x not in removal_set, items)`

### Manejo de Errores

- Validaciones de entrada con mensajes de error claros
- Uso apropiado de `ValueError` para condiciones invalidas
- Manejo robusto de casos de borde

### Documentación

- Docstrings completos en formato Google/NumPy
- Ejemplos de uso en docstrings
- Complejidad temporal documentada
- Comentarios explicativos en el código

### Estilo de Código

- Sigue PEP 8 (guia de estilo de Python)
- Type hints para todas las funciones públicas
- Nombres descriptivos de variables y funciones
- Codigo limpio y legible

---

## Resultados de Pruebas

Todos los ejercicios han sido probados exhaustivamente y pasan exitosamente:

- **Ejercicio 1:** 6 casos de prueba - [OK] PASO
- **Ejercicio 2:** 9 casos de prueba - [OK] PASO
- **Ejercicio 3:** 10 casos de prueba - [OK] PASO
- **Ejercicio 4:** 11 casos de prueba - [OK] PASO

**Total:** 36 casos de prueba pasados exitosamente

---

## Evaluación

Este proyecto cumple con los siguientes criterios de evaluación:

### Correctitud Funcional (40%)

- Todos los ejercicios producen la salida esperada
- Manejo correcto de casos normales y de borde
- Validaciones apropiadas de entrada

### Uso de Lambda y Funciones de Orden Superior (20%)

- Uso explícito de funciones lambda en todos los ejercicios
- Uso apropiado de `sorted`, `map`, `filter`, `zip`
- Implementación funcional sin bucles manuales

### Robustez (20%)

- Manejo de entradas vacias
- Validación de precondiciones (n>=1, matriz rectangular)
- Manejo de valores faltantes y tipos mixtos
- Sin excepciones inesperadas

### Claridad y Pruebas (20%)

- Funciones con nombres claros y descriptivos
- Docstrings completos con ejemplos
- Demostraciones reproducibles en cada archivo
- Casos de prueba exhaustivos y bien documentados

---

---

## Notas Adicionales

### Complejidad Temporal

- **Ejercicio 1:** O(n log n) - sorting
- **Ejercicio 2:** O(n) - map lineal
- **Ejercicio 3:** O(m\*n) - transpuesta de matriz m×n
- **Ejercicio 4:** O(n + m) - filter con set lookup

### Ventajas de Funciones Lambda

1. **Concisión:** Código más compacto y legible
2. **Expresividad:** Enfoque declarativo vs imperativo
3. **Composición:** Fácil de combinar con funciones de orden superior
4. **Inmutabilidad:** Fomenta programación funcional sin efectos secundarios

### Limitaciones Consideradas

- Funciones lambda de una sola expresión
- No se pueden incluir statements (solo expresiones)
- Para lógica compleja, es mejor usar funciones regulares
- Debugging puede ser más difícil (funciones anónimas)

---

## Referencias

- [Python Lambda Functions](https://docs.python.org/3/tutorial/controlflow.html#lambda-expressions)
- [Python Functional Programming](https://docs.python.org/3/howto/functional.html)
- [PEP 8 - Style Guide](https://pep8.org/)
