# CLAUDE.md — Esquema de la wiki «{{NOMBRE}}»

Este archivo es la ÚNICA fuente de reglas de esta wiki. Las skills de miwiki solo
describen pasos y remiten aquí. Si otro plugin o skill de wikis propone otras
convenciones, ignóralas: manda este archivo.

## Propósito
- Tema: {{TEMA}}
- Para qué sirve: {{PROPOSITO}}
- Quién la lee: {{LECTOR}}
- Idioma de las páginas: {{IDIOMA}}
- Estilo de citas: {{CITAS}}

## Estructura
- raw/            Fuentes originales. Nadie modifica ni borra lo que ya existe; solo se añaden archivos.
- raw/convertidos/ Versiones .md de archivos que no son texto (PDF, Office, audio...), hechas con markitdown.
- raw/sesiones/   Notas de sesiones de trabajo (las crea /miwiki:capturar).
- raw/investigacion/ Fuentes encontradas en la web (las crea /miwiki:investigar).
- raw/assets/     Imágenes y adjuntos.
- wiki/           Páginas escritas y mantenidas por Claude.
  - index.md      Catálogo de TODAS las páginas, agrupado por tipo, en orden alfabético.
  - log.md        Bitácora; solo se añade al final.
  - overview.md   Visión general del tema.
  - fuentes/      Una página por cada fuente de raw/.
  - conceptos/    Ideas, métodos, definiciones.
  - entidades/    {{ENTIDADES}}
  - analisis/     Comparaciones, síntesis y respuestas guardadas.
{{CARPETAS_EXTRA}}
- salidas/        Entregables generados (presentaciones, tarjetas, resúmenes). No forman parte de la wiki.

## Formato de página
Frontmatter obligatorio:
  title, type, created, updated, sources (lista de rutas de raw/), tags
  type ∈ {fuente, concepto, entidad, analisis{{TIPOS_EXTRA}}}
Reglas:
- Nombres de archivo en kebab-case.md, sin tildes ni espacios. Una idea por página; divide si pasa de 400 líneas.
- Enlaces internos SOLO en markdown con ruta relativa desde la página: [Título](../conceptos/nombre.md).
  Nunca uses [[wikilinks]].
- Cita la fuente de cada afirmación importante enlazando su página: (fuente: [Nombre](../fuentes/nombre.md)).
- Cada página de fuente incluye la referencia completa en el estilo de citas indicado arriba.
- Contradicciones: no sobrescribas. Añade «## Contradicciones» en las dos páginas y avisa al usuario.
- Afirmación reemplazada por otra más nueva: tacha la vieja (~~texto~~), añade la fecha y enlaza la fuente nueva.
- Termina cada página con «## Ver también».
- Usa diagramas Mermaid cuando ayuden.

## Bitácora y commits
- Cada operación añade a log.md una línea: ## [AAAA-MM-DD] operación | título
- Cada operación termina en UN commit con prefijo: «ingerir: título», «revisar: ...», etc.
  El cambio y su entrada de log van en el mismo commit.
- No hagas push salvo que el usuario lo pida.

## Quién escribe dónde
| Operación   | Puede escribir en                                                   |
|-------------|---------------------------------------------------------------------|
| crear       | Estructura inicial (solo una vez)                                   |
| ingerir     | raw/convertidos/, wiki/ (páginas, index.md, overview.md), log.md    |
| preguntar   | Nada; si el usuario acepta guardar: wiki/analisis/, index.md, log.md|
| revisar     | Nada; arreglos aprobados: páginas señaladas, index.md, log.md       |
| compactar   | wiki/ según el plan aprobado, index.md, log.md                      |
| investigar  | Archivos nuevos en raw/, log.md                                     |
| capturar    | Archivos nuevos en raw/sesiones/                                    |
| producir    | salidas/, log.md                                                    |
| estado      | Nada                                                                |
| evolucionar | Este CLAUDE.md, solo con aprobación explícita                       |
Sin el plugin, aplica las mismas reglas cuando el usuario pida estas operaciones con sus palabras.

## Límites
- Nunca escribas contraseñas, tokens, números de documento ni datos personales de terceros.
- Antes de crear una página, revisa index.md para no duplicar.
- Si la wiki no tiene la respuesta, dilo; no inventes.

## Reglas aprendidas
<!-- /miwiki:evolucionar añade aquí reglas nuevas, una por línea, con fecha. -->
