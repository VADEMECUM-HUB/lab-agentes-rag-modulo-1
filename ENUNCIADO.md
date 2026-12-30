# Enunciado: tu primer RAG con medida

Es la práctica del **módulo 1** del curso «Agentes IA y RAG en producción» (Developers IA juniors),
la misma que pide la tarea de la lección: *indexar documentos, escribir preguntas cuya respuesta
conoces y apuntar si el fragmento correcto sale entre los cuatro primeros*. Aquí te lo damos
montado para que te centres en lo importante: el esqueleto de un RAG y cómo se mide.

## El caso

«Tienda Ejemplo» (una tienda **inventada**) tiene ocho documentos con sus condiciones: garantía,
devoluciones, envíos, pagos, privacidad, horarios, reparaciones y reclamaciones
(`data/documentos/`). Quieres que un asistente conteste con ellos y **diga de dónde saca cada
cosa**. Para eso necesitas trocear, guardar y recuperar.

## Qué tienes que hacer

Abre `src/rag.py` y completa los cinco `TODO`, por este orden:

| TODO | Función | Qué hace |
|---|---|---|
| 1 | `chunk` | Trocea un texto en fragmentos de `size` palabras con `overlap` de solape y **guarda su origen** |
| 2 | `cosine` | Mide lo parecidos que son dos vectores |
| 3 | `InMemoryStore.query` | Devuelve los `top_k` fragmentos más parecidos a una pregunta |
| 4 | `index` | Trocea cada documento, calcula el vector de cada fragmento y lo guarda |
| 5 | `evaluate` | Dice qué proporción de preguntas recupera el fragmento correcto entre los `k` primeros |

Los vectores salen de `src/embeddings_falsos.py`: un modelo **simulado** (cuenta palabras), sin
claves ni coste. No entiende el significado, pero basta para practicar.

## Cómo saber si va bien

```bash
python -m unittest discover -s tests -v
```

Empieza todo en rojo (`NotImplementedError`): es lo esperado. Cada prueba que se pone verde es un
paso hecho. Cuando todas pasan, el RAG recupera el fragmento correcto en el 100 % de las
preguntas de `data/preguntas.json` con `k=4`.

## Para ir más allá (opcional)

1. Pon `k=1` en `evaluate`. ¿Cuánto baja? ¿Qué preguntas fallan y por qué?
2. Cambia `size` y `overlap` en `index` (por ejemplo, 15 y 0). ¿Cómo cambia la nota? Es la forma de
   comprobar que **casi todos los problemas de un RAG están en el primer paso**.
3. Añade tres preguntas tuyas a `data/preguntas.json` cuya respuesta conozcas.
4. Cambia `embed` por un modelo de verdad (local con Ollama o por API). Solo tiene que ser una
   función que reciba un texto y devuelva una lista de números.

## Entrega

Si el curso te pide entregar la práctica, sube a tu repositorio tu `src/rag.py` y una captura de la
salida de las pruebas. La carpeta `solucion/` no se entrega: es para comparar cuando termines.
