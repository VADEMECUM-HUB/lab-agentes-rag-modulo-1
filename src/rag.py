"""Práctica del módulo 1: trocear, vectorizar y recuperar.

Completa las cinco funciones marcadas con TODO. Las pruebas de `tests/` te dicen qué falta:

    python -m unittest discover -s tests -v

No hace falta instalar nada ni tener claves: solo usa la biblioteca estándar y los
embeddings simulados de `embeddings_falsos.py`.
"""
import math
from collections import namedtuple

# Un documento: su nombre (el origen que se cita) y su texto.
Document = namedtuple("Document", ["name", "text"])


def chunk(text, source, size=500, overlap=100):
    """Trocea `text` en fragmentos de `size` palabras con `overlap` palabras de solape.

    Cada fragmento es un diccionario {"text", "source", "start"}, donde `start` es la posición
    (en palabras) donde empieza dentro del documento. Sin `source` no hay citas.
    Lanza ValueError si `overlap` no es menor que `size`. Un texto vacío no da fragmentos.
    El último fragmento llega hasta el final del texto: no se genera otro que solo repita el solape.
    Es un generador: usa `yield`.
    """
    # TODO 1: recorre las palabras de `text` de `step = size - overlap` en `step`.
    raise NotImplementedError("TODO 1: chunk")


def cosine(a, b):
    """Similitud del coseno entre dos vectores: 1 si apuntan igual, 0 si no se parecen.

    Devuelve 0.0 si alguno de los dos es el vector nulo (no dividas por cero).
    """
    # TODO 2: producto escalar dividido por el producto de las longitudes.
    raise NotImplementedError("TODO 2: cosine")


class InMemoryStore:
    """Una base de datos vectorial mínima, en memoria."""

    def __init__(self):
        self.items = []  # lista de (vector, payload)

    def add(self, vector, payload):
        self.items.append((list(vector), payload))

    def query(self, vector, top_k=4):
        """Devuelve los `top_k` elementos más parecidos a `vector`, del más al menos parecido.

        Cada resultado es {"score": similitud, "payload": el fragmento guardado}.
        """
        # TODO 3: puntúa cada elemento con `cosine`, ordénalos de mayor a menor y quédate con top_k.
        raise NotImplementedError("TODO 3: InMemoryStore.query")


def index(docs, embed, store, size=40, overlap=10):
    """Trocea cada documento, calcula el vector de cada fragmento y lo guarda en `store`.

    Devuelve cuántos fragmentos ha guardado. `size` y `overlap` son pequeños porque los documentos
    del laboratorio son cortos (unas 100 palabras).
    """
    # TODO 4: para cada documento y cada fragmento, store.add(vector=embed(texto), payload=fragmento).
    raise NotImplementedError("TODO 4: index")


def search(question, embed, store, k=4):
    """Los `k` fragmentos más cercanos a la pregunta (ya hecho: así se usa lo que has construido)."""
    return store.query(vector=embed(question), top_k=k)


def evaluate(questions, embed, store, k=4):
    """Qué proporción de preguntas recupera el fragmento correcto entre los `k` primeros.

    `questions` es una lista de {"pregunta": ..., "origen": "garantia.txt"}. Acierta si alguno de
    los `k` resultados viene de ese origen (`payload["source"]`). Devuelve un número de 0 a 1.
    Esa tabla es tu primera evaluación: si baja, algo se ha roto al trocear.
    """
    # TODO 5: cuenta los aciertos y divide entre el total (0.0 si no hay preguntas).
    raise NotImplementedError("TODO 5: evaluate")
