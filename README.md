# ExamenED – Lista Circular Doble Enlazada

## Descripción breve

Este repositorio contiene la implementación en Python de una **lista circular doblemente enlazada** (`ListaCircular`) y una serie de pruebas unitarias (`pytest`). La estructura permite inserciones al final, inserciones ordenadas, eliminación de múltiplos de un número, división en dos mitades y rotación de la lista.

```
      ┌──────────────────────────────────────────────────────────┐
      ▼                                                          │
+-----------+       +-----------+       +-----------+      +-----------+
|  ANTERIOR |       |  ANTERIOR |       |  ANTERIOR |      |  ANTERIOR |
|   DATOS   |◄─────►|   DATOS   |◄─────►|   DATOS   |◄────►|   DATOS   |
| SIGUIENTE |       | SIGUIENTE |       | SIGUIENTE |      | SIGUIENTE |
+-----------+       +-----------+       +-----------+      +-----------+
      │                                                          ▲
      └──────────────────────────────────────────────────────────┘
```

---

## Métodos públicos de `ListaCircular`

| Método | Propósito | Parámetros | Efectos secundarios | Comentarios / casos límite |
|--------|-----------|------------|---------------------|----------------------------|
| `insertar_final(valor)` | Inserta un nodo con `valor` al **final** de la lista. | `valor`: cualquier objeto que se desee almacenar. | Actualiza los enlaces `sig` y `ante` del último nodo y de la raíz; incrementa `self._size`. | Si la lista está vacía crea el nodo y lo hace raíz, enlazándolo consigo mismo.
| `insertar_ordenado(valor)` | Inserta manteniendo el **orden ascendente** (asume que los valores son comparables). | `valor`: elemento comparable. | Inserta el nodo en la posición correcta, actualiza `raiz` cuando corresponde y aumenta `self._size`. | Si la lista está vacía crea la raíz. Si `valor` es menor que la raíz, se inserta antes de ella y la raíz se actualiza.
| `eliminar_multiplos(n)` | Elimina **todos** los nodos cuyo `info` sea múltiplo de `n`. | `n`: entero o flotante. | Re‑enlaza los nodos vecinos, actualiza `raiz` cuando se elimina, decrementa `self._size` y puede dejar la lista vacía (`raiz = None`). | Si `n == 0` o la lista está vacía no hace nada. Sólo elimina valores numéricos (`int`/`float`).
| `dividir_en_mitad()` → `ListaCircular` | Divide la lista en **dos** listas: la primera conserva la primera mitad (o una posición extra si es impar) y devuelve una nueva lista con la segunda mitad. | *ninguno* | Re‑configura los enlaces para que ambas listas sean circulares, actualiza `self._size` y el atributo `_size` de la nueva lista. | Si la lista tiene 0 o 1 elemento devuelve una lista vacía. El nodo de inicio de la segunda mitad se convierte en la raíz de la nueva lista.
| `rotar(k: int)` | Rota la lista **k** posiciones a la derecha (positiva). | `k`: entero (puede ser negativo; el módulo con `size` se usa). | Cambia la referencia `raiz` desplazándola `k` nodos hacia atrás (`raiz = raiz.ante`). | Si la lista está vacía o `k % size == 0` no altera nada.
| `es_circular()` → `bool` | Verifica que la lista sea **circular** (los punteros `sig` y `ante` de la raíz no son `None`). | *ninguno* | Ninguno (solo lectura). | Una lista vacía se considera circular por definición.
| `imprimir()` | Muestra por `stdout` la lista en orden de la raíz, usando la forma `[`val1 -> val2 -> ...]`. | *ninguno* | Sólo produce salida por consola. | Si la lista está vacía imprime `[]`.
| `tamanio()` → `int` | Devuelve la cantidad de nodos (alias de `__len__`). | *ninguno* | Ninguno. | –
| `__len__()` → `int` | Implementa la función builtin `len(lista)`. | *ninguno* | Ninguno. | –

## Flujos de texto (resumen paso a paso)

### Insertar_final
1. **Lista vacía** → se crea un nodo que se enlaza consigo mismo y se vuelve la raíz.
2. **Lista no vacía** → se localiza el último nodo (`raiz.ante`), se enlaza el nuevo nodo después de él y se actualiza `raiz.ante`. Finalmente se incrementa `_size`.

### Insertar_ordenado
1. **Lista vacía** → se crea el nodo como raíz.
2. **Valor menor que la raíz** → se inserta antes de la raíz y la raíz se actualiza al nuevo nodo.
3. **Valor mayor o igual** → se recorre la lista hasta encontrar la posición donde el siguiente nodo tiene un valor mayor; se inserta entre `actual` y `siguiente`.
4. Se incrementa `_size`.

### Eliminar_multiplos
1. Si `n == 0` o la lista está vacía → no ocurre nada.
2. Se recorren **todos** los nodos.
3. Si el `info` del nodo es numérico y divisible por `n`:
   - Si es el único nodo → la lista queda vacía (`raiz = None`).
   - En caso contrario, se re‑enlazan los nodos adyacentes y, si el nodo eliminado era la raíz, se actualiza a su siguiente.
4. Se decrementa `_size` por cada eliminación.

### Dividir_en_mitad
1. Si la lista tiene 0 o 1 elemento → se devuelve una nueva lista vacía.
2. Se calcula `mid = size // 2`; si el tamaño es impar, `mid += 1` (la primera mitad conserva el elemento extra).
3. Se avanza `mid` nodos desde la raíz; ese nodo será la raíz de la segunda lista.
4. Se re‑enlazan los nodos para que la primera mitad quede circular y la segunda mitad forme otra lista circular.
5. Se actualizan los atributos `_size` de ambas listas.

### Rotar
1. Si la lista está vacía o `k % size == 0` → no ocurre nada.
2. Se calcula `pasos = k % size`.
3. La raíz se desplaza `pasos` veces hacia atrás (`raiz = raiz.ante`).

### Es_circular
- Para lista vacía devuelve `True` (por definición).
- Caso contrario verifica que `raiz.sig` y `raiz.ante` no sean `None`.

### Imprimir, tamanio y __len__
- `imprimir` recorre la lista y muestra los valores en orden.
- `tamanio` devuelve `_size` (alias de `__len__`).
- `__len__` permite usar `len(lista)`.


---

## 📊 Criterios de Evaluación

| Punto                  | Peso |
| ---------------------- | ---- |
| 1 insertar_final       | 15%  |
| 2 insertar_ordenado    | 15%  |
| 3 eliminar_multiplos   | 25%  |
| 4 dividir_en_mitad     | 25%  |
| 5 rotar                | 20%  |

✅ **Condición de aprobación:** alcanzar al menos **60%** del total.