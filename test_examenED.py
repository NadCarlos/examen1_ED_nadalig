import io
import sys
import unittest

from examenED import ListaCircular


def lista_a_pylist(lista: ListaCircular):
    if not lista.raiz:
        return []
    res = []
    cur = lista.raiz
    for _ in range(len(lista)):
        res.append(cur.info)
        cur = cur.sig
    return res


class TestListaCircular(unittest.TestCase):

    def test_insertar_ordenado_duplicados(self):
        lst = ListaCircular()
        for v in [2, 5, 2, 3, 5]:
            lst.insertar_ordenado(v)
        # expect duplicates to be present and order maintained
        self.assertEqual(lista_a_pylist(lst), [2, 2, 3, 5, 5])

    def test_dividir_en_mitad_odd(self):
        lst = ListaCircular()
        for i in range(1, 6):  # odd count 5
            lst.insertar_final(i)
        segunda = lst.dividir_en_mitad()
        # first half should have extra element (3 items)
        self.assertEqual(lista_a_pylist(lst), [1, 2, 3])
        self.assertEqual(lista_a_pylist(segunda), [4, 5])

    def test_rotar_various_k(self):
        lst = ListaCircular()
        for i in range(1, 5):
            lst.insertar_final(i)
        lst.rotar(5)  # k > size (5 % 4 =1)
        self.assertEqual(lista_a_pylist(lst), [4, 1, 2, 3])
        lst.rotar(4)  # k == size, no change
        self.assertEqual(lista_a_pylist(lst), [4, 1, 2, 3])
        lst.rotar(-1)  # negative rotates left by 1 (equiv to size-1 right)
        self.assertEqual(lista_a_pylist(lst), [1, 2, 3, 4])

    def test_es_circular_empty(self):
        lst = ListaCircular()
        self.assertTrue(lst.es_circular())


    def test_insertar_final_len_tamanio_es_circular_imprimir(self):
        lst = ListaCircular()
        self.assertEqual(len(lst), 0)
        lst.insertar_final(3)
        lst.insertar_final(1)
        lst.insertar_final(4)
        self.assertEqual(lst.tamanio(), 3)
        self.assertEqual(len(lst), 3)
        self.assertTrue(lst.es_circular())
        # capturar salida de imprimir
        captured = io.StringIO()
        sys_stdout = sys.stdout
        try:
            sys.stdout = captured
            lst.imprimir()
        finally:
            sys.stdout = sys_stdout
        output = captured.getvalue().strip()
        self.assertIn('3', output)
        self.assertIn('1', output)
        self.assertIn('4', output)

    def test_insertar_ordenado(self):
        lst = ListaCircular()
        for v in [5, 2, 8, 1]:
            lst.insertar_ordenado(v)
        # debe quedar ordenado ascendente
        self.assertEqual(lista_a_pylist(lst), [1, 2, 5, 8])

    def test_eliminar_multiplos(self):
        lst = ListaCircular()
        for i in range(1, 11):
            lst.insertar_final(i)
        lst.eliminar_multiplos(2)
        self.assertEqual(lista_a_pylist(lst), [1, 3, 5, 7, 9])
        # n = 0 no hace nada
        before = lista_a_pylist(lst)
        lst.eliminar_multiplos(0)
        self.assertEqual(lista_a_pylist(lst), before)

    def test_dividir_en_mitad(self):
        lst = ListaCircular()
        for i in range(1, 7):
            lst.insertar_final(i)
        segunda = lst.dividir_en_mitad()
        self.assertEqual(lista_a_pylist(lst), [1, 2, 3])
        self.assertEqual(lista_a_pylist(segunda), [4, 5, 6])
        self.assertEqual(len(lst), 3)
        self.assertEqual(len(segunda), 3)

    def test_rotar(self):
        lst = ListaCircular()
        for i in range(1, 5):
            lst.insertar_final(i)
        lst.rotar(2)
        # después de rotar(2) la raíz debe ser 3 -> lista [3,4,1,2]
        self.assertEqual(lista_a_pylist(lst), [3, 4, 1, 2])

    def test_imprimir_vacia(self):
        lst = ListaCircular()
        captured = io.StringIO()
        sys_stdout = sys.stdout
        try:
            sys.stdout = captured
            lst.imprimir()
        finally:
            sys.stdout = sys_stdout
        self.assertEqual(captured.getvalue().strip(), '[]')


if __name__ == '__main__':
    unittest.main()
