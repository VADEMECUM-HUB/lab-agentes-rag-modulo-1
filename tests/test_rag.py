"""Pruebas de la práctica. Con `python -m unittest discover -s tests -v` se prueba tu `src/rag.py`.

Con PRACTICA_SOLUCION=1 se prueba `solucion/rag.py` (lo usa la integración continua para
comprobar que el laboratorio tiene arreglo). Sin claves ni red: los embeddings son simulados.
"""
import json
import os
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "src"))
if os.environ.get("PRACTICA_SOLUCION") == "1":
    sys.path.insert(0, str(RAIZ / "solucion"))

import rag  # noqa: E402
from embeddings_falsos import embed  # noqa: E402

DOCUMENTOS = [rag.Document(f.name, f.read_text(encoding="utf-8")) for f in sorted((RAIZ / "data" / "documentos").glob("*.txt"))]
PREGUNTAS = json.loads((RAIZ / "data" / "preguntas.json").read_text(encoding="utf-8"))


def indexado():
    almacen = rag.InMemoryStore()
    rag.index(DOCUMENTOS, embed, almacen)
    return almacen


class TestTrocear(unittest.TestCase):
    def setUp(self):
        self.texto = " ".join(f"p{i}" for i in range(100))

    def test_tamano_y_solape(self):
        trozos = list(rag.chunk(self.texto, "doc.txt", size=40, overlap=10))
        self.assertEqual([t["start"] for t in trozos], [0, 30, 60])
        self.assertTrue(all(len(t["text"].split()) <= 40 for t in trozos))
        # El solape: las últimas 10 palabras de un trozo son las primeras del siguiente.
        self.assertEqual(trozos[0]["text"].split()[-10:], trozos[1]["text"].split()[:10])

    def test_cada_fragmento_guarda_su_origen(self):
        trozos = list(rag.chunk(self.texto, "doc.txt", size=40, overlap=10))
        self.assertTrue(all(t["source"] == "doc.txt" for t in trozos))

    def test_el_ultimo_fragmento_llega_al_final_sin_repetir(self):
        trozos = list(rag.chunk(self.texto, "doc.txt", size=40, overlap=10))
        self.assertEqual(trozos[-1]["text"].split()[-1], "p99")
        self.assertEqual(len(trozos), 3)

    def test_texto_corto_es_un_solo_fragmento(self):
        self.assertEqual(len(list(rag.chunk("una dos tres", "x", size=40, overlap=10))), 1)

    def test_texto_vacio_no_da_fragmentos(self):
        self.assertEqual(list(rag.chunk("", "x", size=40, overlap=10)), [])

    def test_solape_mayor_que_el_tamano_es_un_error(self):
        with self.assertRaises(ValueError):
            list(rag.chunk(self.texto, "x", size=10, overlap=10))


class TestSimilitud(unittest.TestCase):
    def test_vectores_iguales_ortogonales_y_nulo(self):
        self.assertAlmostEqual(rag.cosine([1, 2, 3], [1, 2, 3]), 1.0)
        self.assertAlmostEqual(rag.cosine([1, 0], [0, 1]), 0.0)
        self.assertEqual(rag.cosine([0, 0], [1, 1]), 0.0)

    def test_no_depende_de_la_longitud(self):
        self.assertAlmostEqual(rag.cosine([1, 1], [5, 5]), 1.0)


class TestAlmacen(unittest.TestCase):
    def test_query_ordena_de_mas_a_menos_parecido_y_corta(self):
        almacen = rag.InMemoryStore()
        almacen.add([1, 0], {"nombre": "a"})
        almacen.add([0, 1], {"nombre": "b"})
        almacen.add([1, 1], {"nombre": "c"})
        res = almacen.query([1, 0.1], top_k=2)
        self.assertEqual([r["payload"]["nombre"] for r in res], ["a", "c"])
        self.assertGreater(res[0]["score"], res[1]["score"])


class TestIndexarYBuscar(unittest.TestCase):
    def test_index_guarda_todos_los_fragmentos_con_su_origen(self):
        almacen = rag.InMemoryStore()
        n = rag.index(DOCUMENTOS, embed, almacen)
        self.assertEqual(n, len(almacen.items))
        self.assertGreaterEqual(n, len(DOCUMENTOS))
        for _vector, payload in almacen.items:
            self.assertIn(payload["source"], {d.name for d in DOCUMENTOS})
            self.assertIn("start", payload)

    def test_search_devuelve_k_resultados_con_puntuacion(self):
        res = rag.search("¿cuántos años de garantía tiene un producto?", embed, indexado(), k=3)
        self.assertEqual(len(res), 3)
        self.assertGreaterEqual(res[0]["score"], res[1]["score"])
        self.assertEqual(res[0]["payload"]["source"], "garantia.txt")


class TestEvaluar(unittest.TestCase):
    def test_recupera_el_fragmento_correcto_casi_siempre(self):
        acierto = rag.evaluate(PREGUNTAS, embed, indexado(), k=4)
        self.assertGreaterEqual(acierto, 0.85, f"solo recupera el {acierto:.0%} de las preguntas")

    def test_sin_preguntas_es_cero(self):
        self.assertEqual(rag.evaluate([], embed, indexado()), 0.0)

    def test_una_pregunta_imposible_baja_la_nota(self):
        preguntas = [{"pregunta": "¿cuántos años de garantía?", "origen": "no-existe.txt"}]
        self.assertEqual(rag.evaluate(preguntas, embed, indexado()), 0.0)


if __name__ == "__main__":
    unittest.main()
