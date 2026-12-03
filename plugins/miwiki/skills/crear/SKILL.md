---
name: crear
description: Crea una wiki nueva sobre cualquier tema (estructura, CLAUDE.md, git). Úsala solo cuando el usuario pida crear o iniciar una wiki.
disable-model-invocation: true
---

# Crear una wiki nueva

Argumentos opcionales: $ARGUMENTS (nombre o tema de la wiki).

## 1. Preguntar
Pregunta lo que falte, en un solo mensaje (usa preguntas de opción múltiple si están disponibles):
1. Nombre corto de la wiki (se usará en kebab-case para la carpeta).
2. Tema y para qué la quiere (una o dos frases).
3. Quién la va a leer (él solo, un equipo, un curso...).
4. Idioma de las páginas (por defecto: español).
5. Estilo de citas: APA 7 (recomendado si es académica), IEEE, ninguno u otro.
6. Qué tipo de «entidades» habrá: p. ej. personas y organizaciones; herramientas; especies; personajes...
7. Tipos de página extra que necesite el tema (opcional): p. ej. «receta», «pokemon», «vulnerabilidad».
8. Dónde crearla: en la carpeta actual (si está vacía) o en una carpeta nueva `<nombre>` dentro de la actual.
9. ¿Crear también un repositorio privado en GitHub? (requiere `gh` con sesión iniciada).

## 2. Comprobar
- Si la carpeta destino ya tiene `CLAUDE.md` o `wiki/`, detente: no sobrescribas una wiki existente.

## 3. Crear la estructura
- Carpetas: `raw/`, `raw/convertidos/`, `raw/sesiones/`, `raw/assets/`, `wiki/fuentes/`, `wiki/conceptos/`,
  `wiki/entidades/`, `wiki/analisis/`, `salidas/`, y una carpeta en `wiki/` por cada tipo extra (en plural).
  Pon un `.gitkeep` en cada carpeta vacía.
- `CLAUDE.md`: copia `${CLAUDE_PLUGIN_ROOT}/plantilla/CLAUDE.md` y sustituye:
  - `{{NOMBRE}}`, `{{TEMA}}`, `{{PROPOSITO}}`, `{{LECTOR}}`, `{{IDIOMA}}`, `{{CITAS}}`, `{{ENTIDADES}}` con las respuestas.
  - `{{CARPETAS_EXTRA}}`: una línea por tipo extra con el formato `  - <plural>/ <descripción breve>`; si no hay, borra la línea.
  - `{{TIPOS_EXTRA}}`: `, tipo1, tipo2` con los tipos extra; si no hay, cadena vacía.
- `wiki/index.md`: título, y una sección por tipo de página, vacía.
- `wiki/log.md`: título y la primera entrada `## [AAAA-MM-DD] crear | <nombre>`.
- `wiki/overview.md`: título, el propósito y «Aún no hay fuentes ingeridas».
- `.gitignore` con: `.obsidian/workspace.json`, `.obsidian/workspace-mobile.json`, `.trash/`, `.DS_Store`.

## 4. Git y registro
- `git init` (si no es ya un repo) y commit «crear: <nombre>».
- Si pidió GitHub: `gh repo create <nombre> --private --source . --push`.
- Añade la línea `<nombre> | <ruta absoluta>` al archivo `${CLAUDE_PLUGIN_DATA}/wikis.txt` (créalo si no existe).
  Así /miwiki:capturar puede encontrar la wiki desde otros proyectos.

## 5. Cerrar
Dile, en pocas líneas:
- Que abra la carpeta en Obsidian (*Open folder as vault*) y en *Settings → Files and links* desactive
  *Use [[Wikilinks]]*, ponga *New link format* en *Relative path to file* y active *Automatically update internal links*.
- Siguiente paso: dejar fuentes en `raw/` y ejecutar `/miwiki:ingerir pendientes`.
