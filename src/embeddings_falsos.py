"""Embeddings simulados: sin claves, sin red y sin pagar.

Convierten un texto en un vector de 256 números contando palabras (una «bolsa de palabras»
con hash). Es determinista: el mismo texto da siempre el mismo vector, así que las pruebas
dan el mismo resultado en tu ordenador, en Codespaces y en la integración continua.

No entiende el significado como un modelo real (no sabe que «coche» y «automóvil» son lo
mismo), pero basta para practicar trocear, guardar y recuperar. Cuando lo tengas hecho, puedes
cambiar `embed` por un modelo de verdad (local con Ollama o por API) sin tocar nada más:
solo tiene que ser una función que reciba un texto y devuelva una lista de números.
"""
import hashlib
import math
import re
import unicodedata

DIMENSIONES = 256
# Palabras tan comunes que no ayudan a distinguir un texto de otro.
PALABRAS_VACIAS = {
    "el", "la", "los", "las", "un", "una", "unos", "unas", "de", "del", "al", "en", "y", "o", "que",
    "se", "su", "sus", "por", "con", "para", "es", "son", "si", "no", "lo", "le", "te", "me", "mi",
    "tu", "como", "cuanto", "cuantos", "cuantas", "cual", "qué", "hay", "puedo", "hago", "tiene",
}


def _normalizar(texto):
    sin_acentos = unicodedata.normalize("NFD", texto.lower())
    return "".join(c for c in sin_acentos if unicodedata.category(c) != "Mn")


def _raiz(palabra):
    """Quita plurales y terminaciones simples para que «devolver» y «devoluciones» se acerquen."""
    for fin in ("aciones", "iones", "ciones", "es", "s"):
        if palabra.endswith(fin) and len(palabra) - len(fin) >= 4:
            return palabra[: -len(fin)]
    return palabra


def embed(texto, dimensiones=DIMENSIONES):
    """Devuelve el vector (lista de floats, normalizado a longitud 1) de un texto."""
    vector = [0.0] * dimensiones
    for palabra in re.findall(r"[a-z0-9]+", _normalizar(texto)):
        if len(palabra) < 3 or palabra in PALABRAS_VACIAS:
            continue
        huella = hashlib.md5(_raiz(palabra).encode("utf-8")).digest()
        vector[int.from_bytes(huella[:4], "big") % dimensiones] += 1.0
    longitud = math.sqrt(sum(x * x for x in vector))
    return [x / longitud for x in vector] if longitud else vector
