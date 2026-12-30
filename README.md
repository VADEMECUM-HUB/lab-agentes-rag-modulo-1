# Laboratorio: RAG, trocear, vectorizar y recuperar

Práctica del **módulo 1** de «Agentes IA y RAG en producción» (escuela Developers IA juniors de
[VademecumHub](https://vademecumhub.es)). Aprendes el esqueleto de un RAG y a medir si recupera
lo que debe.

- **Sin claves y sin pagar:** usa un modelo de embeddings simulado (`src/embeddings_falsos.py`).
- **Sin instalar nada:** solo Python 3.10 o más. Las pruebas usan `unittest`.
- **Casos inventados:** los documentos de «Tienda Ejemplo» no son de ninguna empresa real.

## Cómo empezar

**En GitHub Codespaces (lo más fácil).** Pulsa **Use this template > Create a new repository** y
en tu copia, **Code > Codespaces > Create codespace**. El entorno se prepara solo y abre el
enunciado.

**En tu ordenador.**

```bash
git clone <tu copia del repositorio>
cd <la carpeta>
python -m unittest discover -s tests -v
```

## Qué hay aquí

| Ruta | Qué es |
|---|---|
| `ENUNCIADO.md` | Lo que tienes que hacer, paso a paso. **Empieza aquí** |
| `src/rag.py` | **Tu código**: cinco `TODO` que completar |
| `src/embeddings_falsos.py` | Embeddings simulados (no hay que tocarlos) |
| `data/documentos/` | Ocho documentos inventados |
| `data/preguntas.json` | Preguntas con el documento donde está la respuesta |
| `tests/test_rag.py` | Las pruebas que comprueban tu solución |
| `solucion/rag.py` | La solución, aparte, para comparar al terminar |
| `.devcontainer/` | Configuración para abrirlo en Codespaces o en VS Code con contenedores |
| `.github/workflows/` | Comprueba en GitHub que el laboratorio tiene arreglo (pruebas con la solución) |

## Ver la solución funcionando

```bash
PRACTICA_SOLUCION=1 python -m unittest discover -s tests -v
```

(En Windows PowerShell: `$env:PRACTICA_SOLUCION="1"; python -m unittest discover -s tests -v`.)

---

*Este repositorio es una plantilla («template repository»). Cómo se publica y se mantiene:
`formacion/laboratorios/README.md` del repositorio VademecumHub.*
