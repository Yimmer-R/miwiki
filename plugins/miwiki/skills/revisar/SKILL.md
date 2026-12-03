---
name: revisar
description: Revisa la salud de la wiki en dos capas (script y lectura) y propone arreglos. Úsala cuando el usuario pida revisar, hacer lint o un chequeo de la wiki.
allowed-tools:
  - Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/wiki.py" *)
  - Bash(python "${CLAUDE_PLUGIN_ROOT}/scripts/wiki.py" *)
---

# Revisar la wiki

No cambies nada hasta que el usuario elija qué arreglar.

## Capa 1: script (formato y estructura)
Ejecuta `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/wiki.py" revisar` (en Windows, `python` si no existe `python3`).
Detecta: enlaces rotos, wikilinks, frontmatter incompleto, páginas huérfanas, páginas fuera del índice,
páginas demasiado largas y fuentes de `raw/` sin ingerir.

## Capa 2: lectura (contenido)
Lee las páginas (si hay más de 50, reparte las carpetas entre subagentes en paralelo) y busca:
- Contradicciones entre páginas sin marcar.
- Afirmaciones viejas que una fuente más nueva ya reemplaza.
- Páginas delgadas (casi sin contenido) o duplicadas.
- Temas o entidades mencionados en 3 o más páginas que no tienen página propia.
- Enlaces que faltan entre páginas que hablan de lo mismo.
- Huecos de información que valdría la pena investigar (solo sugiérelos).

## Informe
Una lista numerada agrupada por capa y tipo, con la acción propuesta para cada punto.
Pregunta qué números arreglar.

## Al aplicar
- Arregla solo lo elegido, según CLAUDE.md.
- Vuelve a ejecutar la capa 1 y confirma que no aparecieron errores nuevos.
- Entrada en `wiki/log.md` y commit «revisar: <resumen>».
- Las fuentes «SIN INGERIR» no se arreglan aquí: sugiere `/miwiki:ingerir pendientes`.
