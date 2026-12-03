---
name: ingerir
description: Integra fuentes nuevas en la wiki (archivos de raw/, URLs que da el usuario, diarios o exportaciones). Úsala cuando el usuario quiera añadir, ingerir o procesar una fuente.
allowed-tools:
  - Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/wiki.py" *)
  - Bash(python "${CLAUDE_PLUGIN_ROOT}/scripts/wiki.py" *)
---

# Ingerir fuentes

Argumentos: $ARGUMENTS — una o varias rutas de `raw/`, una URL, `pendientes`, o `--diario [desde] [hasta]`.
Las reglas de formato, enlaces y propiedad están en `CLAUDE.md`: síguelas. Esta skill solo da los pasos.

## 0. Qué ingerir
- `pendientes`: ejecuta `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/wiki.py" revisar` (en Windows, `python` si no
  existe `python3`) y toma las líneas «SIN INGERIR». Muéstralas y procésalas en orden.
- Varias fuentes: SIEMPRE de una en una, en secuencia, nunca en paralelo (si no, las referencias cruzadas quedan aisladas).

## 1. Convertir a markdown (si hace falta)
- `.md`, `.txt`: léelos directamente.
- Imágenes: míralas directamente con tu herramienta de lectura; describe lo relevante.
- PDF, Word, PowerPoint, Excel, EPUB, HTML, CSV, JSON, XML, ZIP, audio:
  `markitdown "raw/<archivo>" -o "raw/convertidos/<nombre>.md"`
  Si `markitdown` no está instalado, dile que ejecute `pip install "markitdown[all]"` y detente.
  Avísale que la transcripción de audio usa un servicio en línea.
- URL de YouTube que dio el usuario:
  `python3 -c "from markitdown import MarkItDown; print(MarkItDown().convert('<URL>').text_content)" > raw/convertidos/<nombre>.md`
- Página web que dio el usuario: léela y guarda en `raw/convertidos/<nombre>.md` su contenido relevante,
  con la URL y la fecha de consulta al principio.
- Solo procesa rutas y URLs que el usuario dio o que están en `raw/`. Nunca direcciones locales o privadas.
- Libros o archivos enormes: trabaja por capítulos o secciones.

## 2. Leer y proponer
1. Lee `wiki/index.md` y las páginas relacionadas ANTES de crear nada.
2. Lee la fuente completa.
3. Muestra: 5 ideas clave, páginas que crearás, páginas que actualizarás y posibles contradicciones.
4. Espera su visto bueno o sus correcciones. Si dijo «sin revisión», sigue directo.

## 3. Escribir (según CLAUDE.md)
1. `wiki/fuentes/<nombre>.md` con resumen, ideas clave y referencia en el estilo de citas.
   En `sources` va la ruta del original en `raw/` (y la convertida, si existe).
2. Crea o actualiza conceptos, entidades y páginas de tipos extra, con sus enlaces relativos.
3. Contradicciones y afirmaciones reemplazadas: como dice CLAUDE.md.
4. Actualiza `wiki/index.md`, y `wiki/overview.md` si cambió el panorama.
5. Entrada en `wiki/log.md` y un commit «ingerir: <título>».

## Modo --diario (diarios, chats exportados, notas personales)
- Divide la exportación en entradas fechadas dentro de `raw/convertidos/` (una por día o por entrada).
- Procesa en orden cronológico el rango indicado (por defecto, los últimos 30 días).
- Organiza las páginas por tema, no por fecha. Tono neutral; máximo dos citas textuales por página.

## Al terminar
Lista las páginas creadas y cambiadas. Si `log.md` tiene 10 o más ingestas desde el último «revisar»,
sugiere `/miwiki:revisar`.
