class Nodo:
    def __init__(self, info):
        self.info = info
        self.ante = None
        self.sig = None


class ListaCircular:
    """Lista circular doblemente enlazada.

    Provee inserción al final, inserción ordenada (asume que los valores son comparables),
    eliminación de múltiplos de un número, división en dos listas a la mitad y rotación.
    """

    def __init__(self) -> None:
        self.raiz = None
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def tamanio(self) -> int:
        """Devuelve la cantidad de nodos en la lista."""
        return self._size

    def es_circular(self) -> bool:
        """Verifica que la lista sea circular (raiz.sig y raiz.ante enlazan a sí misma)."""
        if not self.raiz:
            return True
        return self.raiz.sig is not None and self.raiz.ante is not None

    def insertar_final(self, valor):
        """Inserta un nuevo nodo al final de la lista."""
        nuevo = Nodo(valor)

        if not self.raiz:
            nuevo.sig = nuevo
            nuevo.ante = nuevo
            self.raiz = nuevo
        else:
            ultimo = self.raiz.ante
            nuevo.sig = self.raiz
            nuevo.ante = ultimo
            ultimo.sig = nuevo
            self.raiz.ante = nuevo

        self._size += 1

    def insertar_ordenado(self, valor):
        """Inserta manteniendo el orden ascendente.
        Si la lista está vacía se inserta como único nodo.
        """
        nuevo = Nodo(valor)

        if not self.raiz:
            nuevo.sig = nuevo
            nuevo.ante = nuevo
            self.raiz = nuevo
            self._size += 1
            return

        if valor < self.raiz.info:
            ultimo = self.raiz.ante
            nuevo.sig = self.raiz
            nuevo.ante = ultimo
            ultimo.sig = nuevo
            self.raiz.ante = nuevo
            self.raiz = nuevo
            self._size += 1
            return

        actual = self.raiz
        while actual.sig != self.raiz and actual.sig.info <= valor:
            actual = actual.sig

        siguiente = actual.sig
        nuevo.sig = siguiente
        nuevo.ante = actual
        actual.sig = nuevo
        siguiente.ante = nuevo
        self._size += 1

    def eliminar_multiplos(self, n):
        """Elimina todos los nodos cuyo valor es múltiplo de *n*.
        Si *n* es 0 no se elimina nada.
        """
        if n == 0 or not self.raiz:
            return

        actual = self.raiz
        restantes = self._size

        for _ in range(restantes):
            siguiente = actual.sig

            if isinstance(actual.info, (int, float)) and actual.info % n == 0:
                if self._size == 1:
                    self.raiz = None
                    self._size = 0
                    return

                actual.ante.sig = actual.sig
                actual.sig.ante = actual.ante
                if actual == self.raiz:
                    self.raiz = actual.sig
                self._size -= 1

            actual = siguiente

    def dividir_en_mitad(self):
        """Devuelve una nueva lista con la segunda mitad de los elementos.
        La lista original queda con la primera mitad (o con un elemento más si la
        cantidad es impar). La lista resultante mantiene el orden.
        """
        segunda = ListaCircular()

        if self._size <= 1:
            return segunda

        mitad = self._size // 2
        if self._size % 2 != 0:
            mitad += 1

        inicio_segunda = self.raiz
        for _ in range(mitad):
            inicio_segunda = inicio_segunda.sig

        fin_primera = inicio_segunda.ante
        fin_segunda = self.raiz.ante

        fin_primera.sig = self.raiz
        self.raiz.ante = fin_primera

        inicio_segunda.ante = fin_segunda
        fin_segunda.sig = inicio_segunda

        segunda.raiz = inicio_segunda
        segunda._size = self._size - mitad
        self._size = mitad

        return segunda

    def imprimir(self):
        """Imprime la lista en orden."""
        if not self.raiz:
            print('[]')
            return
        valores = []
        actual = self.raiz
        for _ in range(self._size):
            valores.append(str(actual.info))
            actual = actual.sig
        print('[' + ' -> '.join(valores) + ']')

    def rotar(self, k: int) -> None:
        """Rota la lista *k* posiciones a la derecha.
        Un valor positivo desplaza la raíz *k* nodos hacia adelante.
        """
        if not self.raiz or self._size == 0:
            return

        pasos = k % self._size
        for _ in range(pasos):
            self.raiz = self.raiz.ante


if __name__ == '__main__':
    # Demo de referencia para cada método
    lista = ListaCircular()
    print('--- Insertar al final ---')
    for v in [3, 1, 4]:
        lista.insertar_final(v)
    lista.imprimir()
    print('tamanio:', lista.tamanio())

    print('\n--- Insertar ordenado ---')
    lista2 = ListaCircular()
    for v in [5, 2, 8, 1]:
        lista2.insertar_ordenado(v)
    lista2.imprimir()
    print('Raiz =', lista2.raiz.info)

    print('\n--- Eliminar múltiplos de 2 ---')
    lista3 = ListaCircular()
    for i in range(1, 11):
        lista3.insertar_final(i)
    lista3.imprimir()
    lista3.eliminar_multiplos(2)
    lista3.imprimir()
    print('tamanio:', lista3.tamanio())

    print('\n--- Dividir en mitad ---')
    lista4 = ListaCircular()
    for i in range(1, 12):
        lista4.insertar_final(i)
    segunda = lista4.dividir_en_mitad()
    print('Primera mitad:')
    lista4.imprimir()
    print('Segunda mitad:')
    segunda.imprimir()

    print('\n--- Rotar 2 posiciones ---')
    lista5 = ListaCircular()
    for i in range(1, 8):
        lista5.insertar_final(i)
    lista5.rotar(3)
    lista5.imprimir()