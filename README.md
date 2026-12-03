# miwiki

Plugin de [Claude Code](https://code.claude.com/docs/en/overview) para crear y mantener una **LLM Wiki**
sobre cualquier tema: una carrera, un proyecto de código, una investigación, un idioma o tus recetas.

Una LLM Wiki es una carpeta de archivos markdown enlazados que Claude escribe y mantiene a partir de
las fuentes que tú le das. A diferencia de un chat, donde cada pregunta empieza de cero, aquí Claude lee
cada fuente **una sola vez**, extrae lo importante y lo integra en páginas que ya existen. El conocimiento
se acumula en vez de perderse al cerrar la conversación.

El patrón lo publicó [Andrej Karpathy](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f);
miwiki lo convierte en diez comandos listos para usar. Es gratuito y de código abierto (MIT).

---

## Tabla de contenido

- [Cómo funciona](#cómo-funciona)
- [Requisitos](#requisitos)
- [Instalación](#instalación)
- [Tu primera wiki](#tu-primera-wiki)
- [Comandos](#comandos)
- [Cómo queda organizada tu wiki](#cómo-queda-organizada-tu-wiki)
- [Obsidian (opcional pero recomendado)](#obsidian-opcional-pero-recomendado)
- [El CLAUDE.md: el único lugar con reglas](#el-claudemd-el-único-lugar-con-reglas)
- [Rutina recomendada](#rutina-recomendada)
- [El script wiki.py](#el-script-wikipy)
- [Actualizar y desinstalar](#actualizar-y-desinstalar)
- [Problemas comunes](#problemas-comunes)
- [Principio de diseño](#principio-de-diseño)
- [Extenderlo sin romper nada](#extenderlo-sin-romper-nada)
- [Seguridad y privacidad](#seguridad-y-privacidad)
- [Licencia](#licencia)
- [Créditos y referencias](#créditos-y-referencias)

---

## Cómo funciona

Tres capas, en una sola carpeta que es a la vez vault de Obsidian y repositorio de git:

| Capa | Carpeta | Quién la toca |
|---|---|---|
| **Fuentes crudas** | `raw/` | Tú añades; Claude solo lee. Nunca se modifican ni se borran. |
| **La wiki** | `wiki/` | Claude escribe; tú lees. |
| **El esquema** | `CLAUDE.md` | Las reglas. Lo afinan los dos con el tiempo. |

Tres operaciones básicas: **ingerir** una fuente nueva, **preguntar** a la wiki y **revisar** que no haya
contradicciones ni páginas huérfanas. Dos archivos sostienen todo: `index.md` (catálogo de páginas) y
`log.md` (bitácora cronológica).

La analogía de Karpathy: Obsidian es el IDE, Claude es el programador y la wiki es el código.

---

## Requisitos

| Pieza | Para qué | Obligatorio |
|---|---|---|
| [Claude Code](https://code.claude.com/docs/en/quickstart) | Ejecuta el plugin. Requiere suscripción de Claude (Pro o superior) | Sí |
| [Git](https://git-scm.com/downloads) | Historial de la wiki; un commit por operación | Sí |
| [Python 3.10–3.14](https://www.python.org/downloads/) | `scripts/wiki.py` y markitdown | Sí |
| [markitdown](https://github.com/microsoft/markitdown) | Convierte PDF, Office, audio e imágenes a markdown | Solo para `ingerir` archivos que no sean texto |
| [Obsidian](https://obsidian.md/) | Leer la wiki y ver el grafo | No, pero cambia la experiencia |
| [GitHub CLI](https://cli.github.com/) (`gh`) | Que `crear` te haga el repo remoto | No |

En Windows, marca **«Add Python to PATH»** al instalarlo.

### Instalar markitdown

```bash
pip install "markitdown[all]"
```

Si prefieres que nada salga de tu equipo, instala solo los formatos que uses:

```bash
pip install "markitdown[pdf,docx,pptx,xlsx]"
```

La descripción de imágenes, la transcripción de audio y los servicios de Azure llaman a servicios web.
Para convertir **audio o vídeo** necesitas además [ffmpeg](https://ffmpeg.org/) instalado aparte
(`winget install ffmpeg` en Windows, `brew install ffmpeg` en macOS, `apt install ffmpeg` en Linux).

---

## Instalación

Abre `claude` en cualquier carpeta y escribe estos dos comandos:

```
/plugin marketplace add Yimmer-R/miwiki
/plugin install miwiki@yimmer-wiki
```

Cuando pregunte dónde instalarlo, elige **Install for you** para tenerlo en todos tus proyectos.
Reinicia Claude Code si los comandos `/miwiki:` no aparecen de inmediato.

**Probarlo sin instalar**, desde un clon del repositorio:

```bash
claude --plugin-dir ./plugins/miwiki
```

**Sesiones en la nube.** Los plugins instalados en tu PC no se cargan en claude.ai/code ni en la app
móvil. Si vas a usarlos allí, añade el mismo marketplace en
[claude.ai/customize/plugins](https://claude.ai/customize/plugins). El `CLAUDE.md` sí viaja con el repo,
así que aunque falte el plugin, Claude sigue las mismas reglas.

---

## Tu primera wiki

1. Crea una carpeta vacía y abre `claude` dentro.
2. Escribe `/miwiki:crear`.
3. Responde las preguntas: nombre, tema, para qué la quieres, quién la leerá, idioma, estilo de citas,
   qué tipo de entidades habrá y si quieres repositorio privado en GitHub.
4. Comprueba con `/miwiki:estado`: debe mostrar 0 páginas y la lista de comandos.
5. Deja un PDF o un artículo en `raw/` y ejecuta `/miwiki:ingerir raw/tu-archivo.pdf`.

Para una wiki de otro tema, repite en otra carpeta: **cada wiki tiene su propio `CLAUDE.md` y su propio
repositorio**. `/miwiki:capturar` te deja enviar notas de una sesión de trabajo a cualquiera de ellas.

> Empieza con un solo tema durante dos semanas y pocas fuentes. Cuando el esquema funcione sin
> correcciones, amplíalo o crea otra wiki.

---

## Comandos

| Comando | Qué hace | Escribe en |
|---|---|---|
| `/miwiki:crear` | Crea una wiki nueva sobre cualquier tema | Estructura inicial |
| `/miwiki:ingerir` | Integra fuentes; convierte con markitdown; acepta `pendientes` y `--diario` | `raw/convertidos/`, `wiki/` |
| `/miwiki:preguntar` | Responde con citas; usa `ruta`/`vecinos` para preguntas de conexión | Nada (o `wiki/analisis/` si aceptas) |
| `/miwiki:revisar` | Lint en dos capas: script primero, lectura después | Nada (o arreglos aprobados) |
| `/miwiki:compactar` | Fusiona duplicados, reorganiza y rehace el índice, con plan aprobado | `wiki/` |
| `/miwiki:investigar` | Busca fuentes en la web sobre una pregunta o tesis | `raw/investigacion/` |
| `/miwiki:producir` | Presentaciones Marp, tarjetas, guías, referencias, diagramas, informes | `salidas/` |
| `/miwiki:capturar` | Guarda lo aprendido en una sesión de trabajo | `raw/sesiones/` |
| `/miwiki:estado` | Tamaño, salud, wikis registradas y ayuda | Nada |
| `/miwiki:evolucionar` | Propone reglas nuevas para el `CLAUDE.md` | `CLAUDE.md` (con aprobación) |

**Cuatro comandos solo se ejecutan si tú los llamas:** `crear`, `compactar`, `investigar` y `evolucionar`.
Llevan `disable-model-invocation: true` porque crean una wiki entera, reorganizan páginas, salen a la web
o reescriben tus reglas. Los otros seis Claude puede usarlos cuando se lo pidas con tus palabras
(«ingiere este PDF»), porque las reglas están en el `CLAUDE.md`.

### Qué tienes y cómo lo ingieres

| Qué tienes | Cómo lo ingieres |
|---|---|
| PDF, Word, PowerPoint, Excel, EPUB, HTML, CSV, JSON, XML, ZIP | `/miwiki:ingerir raw/archivo.ext` |
| Audio | Igual; markitdown lo transcribe (necesita ffmpeg) |
| Imágenes | Igual; Claude las mira directamente |
| Vídeo de YouTube o página web | `/miwiki:ingerir <URL>` |
| Todo lo nuevo que haya en `raw/` | `/miwiki:ingerir pendientes` |
| Diario, chats exportados, notas personales | `/miwiki:ingerir --diario` |

---

## Cómo queda organizada tu wiki

```
mi-wiki/
├── CLAUDE.md            las reglas de ESTA wiki
├── .gitignore
├── raw/                 fuentes originales; Claude nunca las modifica
│   ├── convertidos/     versiones .md hechas con markitdown
│   ├── sesiones/        notas de /miwiki:capturar
│   ├── investigacion/   fuentes de /miwiki:investigar
│   └── assets/          imágenes y adjuntos
├── wiki/                páginas escritas por Claude
│   ├── index.md         catálogo de TODAS las páginas
│   ├── log.md           bitácora; solo se añade al final
│   ├── overview.md      visión general del tema
│   ├── fuentes/         una página por cada fuente de raw/
│   ├── conceptos/       ideas, métodos, definiciones
│   ├── entidades/       lo que definas al crearla
│   └── analisis/        comparaciones y respuestas guardadas
└── salidas/             entregables; no forman parte de la wiki
```

Reglas de formato que aplica Claude: nombres en `kebab-case.md`, frontmatter obligatorio
(`title`, `type`, `created`, `updated`, `sources`, `tags`), una idea por página, y **enlaces markdown con
ruta relativa** (`[Título](../conceptos/nombre.md)`), nunca `[[wikilinks]]`.

> **Por qué enlaces markdown y no wikilinks:** funcionan en Obsidian (grafo, backlinks, actualización al
> renombrar), en GitHub desde el celular y en cualquier otro editor. El costo son rutas `../` más largas
> que se pueden romper, pero `/miwiki:revisar` las detecta.

---

## Obsidian (opcional pero recomendado)

Abre la carpeta de la wiki con **Open folder as vault**. En *Settings → Files and links*:

- Desactiva **Use [[Wikilinks]]**.
- **New link format**: `Relative path to file`.
- Activa **Automatically update internal links**.
- **Default location for new attachments**: `raw/assets/`.

Plugins útiles: Dataview, Git (auto commit-and-sync cada 10–15 min y *Pull on startup*),
[Marp Slides](https://github.com/samuele-cozzi/obsidian-marp-slides) para presentaciones y
[Spaced Repetition](https://github.com/st3v3nmw/obsidian-spaced-repetition) para tarjetas. La extensión
**Obsidian Web Clipper** te deja recortar artículos directamente a `raw/`.

Disposición recomendada: Claude Code a un lado y Obsidian al otro. Mientras Claude escribe, ves aparecer
las páginas y crecer el grafo.

---

## El CLAUDE.md: el único lugar con reglas

Cada wiki tiene un `CLAUDE.md` que Claude Code lee al empezar cada sesión. Es el **único** sitio donde
viven las reglas: las skills de miwiki solo describen pasos y remiten a él. Por eso nunca se contradicen
entre sí, y si algún día pruebas otro plugin de wikis, el propio archivo le dice a Claude que mande el
`CLAUDE.md`.

`/miwiki:crear` lo genera desde [`plantilla/CLAUDE.md`](plugins/miwiki/plantilla/CLAUDE.md), sustituyendo
cada `{{...}}` por tus respuestas:

| Marcador | Wiki de seguridad informática | Wiki de cocina colombiana |
|---|---|---|
| `{{TEMA}}` | SGSI, cifrado, CTF | Recetas tradicionales por región |
| `{{IDIOMA}}` / `{{CITAS}}` | español / APA 7 | español / ninguno |
| `{{ENTIDADES}}` | Herramientas, normas, organizaciones | Ingredientes, regiones, cocineros |
| `{{TIPOS_EXTRA}}` | `vulnerabilidad`, `reto-ctf` | `receta` |

Edítalo a mano cuando quieras — es tuyo — o deja que `/miwiki:evolucionar` te proponga reglas nuevas a
partir de lo que corriges una y otra vez. Cada cambio queda en git y se deshace con `git revert`.

---

## Rutina recomendada

| Cuándo | Qué haces | Tiempo |
|---|---|---|
| Cuando consigues algo valioso (clase, reunión, artículo, vídeo) | Lo guardas en `raw/` y ejecutas `/miwiki:ingerir` | 5–10 min |
| Al leer algo útil en la web | Lo recortas con Web Clipper a `raw/`; luego `/miwiki:ingerir pendientes` | 1 min |
| Una vez por semana | `/miwiki:revisar`, aceptas arreglos y haces push | 20 min |
| Antes de un examen, reunión o entrega | `/miwiki:producir` (guía, tarjetas, slides o informe) | 15 min |
| Una vez al mes | `/miwiki:compactar` y una ojeada al grafo en Obsidian | 20 min |

### Ideas según tu perfil

| Perfil | Wiki sugerida | Tipos de página extra |
|---|---|---|
| Estudiante | Una wiki por carrera o semestre | `asignatura` |
| Desarrollador | Una wiki dentro del repo de cada proyecto, con las decisiones técnicas | `decision`, `componente` |
| Investigador o tesista | Artículos y datos de tu tema; `investigar` con tesis para buscar evidencia a favor y en contra | `articulo`, `hipotesis` |
| Profesional | Clientes, procesos, reuniones y lecciones aprendidas | `proceso`, `cliente` |
| Equipo de trabajo | Una wiki compartida, una rama por persona y Pull Requests revisados | según el proyecto |
| Aficiones | Un videojuego, recetas, un idioma o tus lecturas | `personaje`, `receta`, `libro` |

---

## El script wiki.py

[`scripts/wiki.py`](plugins/miwiki/scripts/wiki.py) hace la parte determinista del trabajo. Solo usa la
biblioteca estándar de Python: no instala nada.

```bash
python plugins/miwiki/scripts/wiki.py --autoprueba        # comprueba que funciona
python plugins/miwiki/scripts/wiki.py revisar --raiz .    # enlaces rotos, huérfanas, frontmatter
python plugins/miwiki/scripts/wiki.py estado --raiz .     # tamaño, pendientes, últimas entradas
python plugins/miwiki/scripts/wiki.py vecinos conceptos/x.md   # enlaces que salen y entran
python plugins/miwiki/scripts/wiki.py ruta a.md b.md      # camino más corto entre dos páginas
```

En Windows el comando es `python`; en macOS y Linux suele ser `python3`. Las skills declaran ambos.

---

## Actualizar y desinstalar

```
/plugin
```

En la pestaña **Installed**, elige **Update now** para actualizar o **Uninstall** para quitarlo.
Desinstalar el plugin no toca tus wikis: son carpetas de markdown y git independientes.

---

## Problemas comunes

| Síntoma | Causa probable | Solución |
|---|---|---|
| Los comandos `/miwiki:` no aparecen | El plugin se instaló pero Claude Code no recargó | Reinicia Claude Code |
| Solo ves 6 comandos, no 10 | Correcto: `crear`, `compactar`, `investigar` y `evolucionar` solo se lanzan escribiéndolos | No es un error |
| `/plugin marketplace add` falla | Sin acceso a GitHub, o el nombre está mal escrito | Comprueba la conexión y que sea `Yimmer-R/miwiki` |
| `python3: command not found` en Windows | En Windows el ejecutable es `python` | Usa `python` o `py` |
| markitdown falla con un audio | Falta ffmpeg, o el audio no tiene voz reconocible | Instala ffmpeg; markitdown lanza una excepción si no detecta voz |
| GitHub rechaza un archivo | Pesa más de 100 MB | Guarda en `raw/` solo los capítulos que uses, o un `.md` con el texto extraído |
| Claude sobrescribió lo que editaste a mano en `wiki/` | Esa carpeta es suya | Corrige pidiéndoselo, o deja tu nota en `raw/` como una fuente más |

### Errores que conviene no cometer

- **Ingerir 30 archivos de golpe al principio.** Empieza con 2 o 3 fuentes ricas, ajusta el `CLAUDE.md` y
  luego escala.
- **Instalar varios plugins de wiki en el mismo vault.** Sus reglas y carpetas chocan. Uno solo por vault.
- **Confiar en la wiki sin revisar.** Un resumen mal hecho se propaga a 10 páginas. Revisa las ideas clave
  antes de que escriba y haz lint semanal.
- **Repositorio público con apuntes personales o de terceros.** Nada de contraseñas, tokens ni documentos
  de identidad.

---

## Principio de diseño

1. **Las reglas viven en un solo lugar:** el `CLAUDE.md` de cada wiki. Ninguna skill define formatos ni
   convenciones.
2. **Cada skill hace una sola operación** y escribe solo en su zona, fijada por la tabla «Quién escribe
   dónde» del `CLAUDE.md`. `investigar` y `capturar` solo añaden archivos a `raw/`; solo `ingerir` los
   integra en `wiki/`.
3. **Lo mecánico lo hace un script** (`wiki.py`, con autoprueba); lo que requiere criterio, Claude.

### Lo que se dejó fuera a propósito

| Función | Por qué no está |
|---|---|
| Búsqueda vectorial | Con menos de ~200 páginas basta `index.md`. `estado` te avisa al pasar ese umbral |
| Papelera | Git ya permite recuperar cualquier página con `git revert` |
| Aviso automático al cerrar sesión | En Claude Code saltaría en cada respuesta. Ejecuta `capturar` tú |
| Neo4j | Demasiado trabajo para uso personal; los enlaces markdown ya forman el grafo |
| Wiki alojada en Cloudflare | La fuente de verdad pasaría a una base de datos y git quedaría como espejo de solo lectura, lo que choca con la regla de que el markdown en git es lo único que se edita |

---

## Extenderlo sin romper nada

1. Haz un fork de este repositorio y clónalo.
2. Crea `plugins/miwiki/skills/<nueva>/SKILL.md` con solo los pasos de la operación.
3. Dale una zona de escritura que no pise otra y añádela a la tabla «Quién escribe dónde» de
   `plantilla/CLAUDE.md`.
4. Comprueba:
   ```bash
   claude plugin validate ./plugins/miwiki
   python plugins/miwiki/scripts/wiki.py --autoprueba
   ```
5. Cambia el nombre del marketplace en `.claude-plugin/marketplace.json` para que no choque con el
   original, sube la versión en `plugin.json` y haz push.
6. Instala tu versión: `/plugin marketplace add <tu-usuario>/miwiki`.

Si tu mejora sirve a todos, propónla aquí con un Pull Request.

---

## Seguridad y privacidad

- **Un plugin ejecuta código con tus permisos.** Lee los `SKILL.md` y `scripts/wiki.py` antes de
  instalarlo; son cortos a propósito. Lo mismo vale para cualquier plugin de terceros.
- **markitdown puede leer cualquier archivo o URL que le pases.** Dale solo archivos tuyos y URLs de
  confianza. `/miwiki:ingerir` se limita a lo que tú indicas o está en `raw/`.
- **La transcripción de audio y la descripción de imágenes de markitdown usan servicios web.** Si eso te
  importa, instala solo los extras de formatos locales.
- **El `CLAUDE.md` prohíbe escribir contraseñas, tokens, números de documento o datos personales de
  terceros** en la wiki.
- **Usa repositorio privado** si tu wiki tiene apuntes personales, de clientes o de terceros.

---

## Licencia

MIT.

---

# Créditos y referencias

miwiki no contiene código copiado de otros proyectos: todas sus skills, su plantilla y su script
(`scripts/wiki.py`) se escribieron desde cero. Lo que sí toma de cada proyecto son ideas, funciones
y convenciones. Gracias a sus autores.

## Idea original

| Proyecto | Autor | Qué aporta a miwiki |
|---|---|---|
| [LLM Wiki (idea file)](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) | Andrej Karpathy | El patrón completo: capas `raw/` → `wiki/` → esquema, operaciones ingest/query/lint, `index.md` y `log.md`, Obsidian como visor, Marp para presentaciones |

## Esquema (`plantilla/CLAUDE.md`)

| Proyecto | Autor | Qué aporta a miwiki |
|---|---|---|
| [CLAUDE.md Schema](https://gist.github.com/docjsha/7573f1cb93814733c0c49374ee8f83be) | docjsha | Formato estricto de páginas, frontmatter obligatorio y flujos por operación |
| [Fork de LLM Wiki](https://gist.github.com/ry/c56dfa7b1b90eeff2d8d0127e45ae3bb) | Ryan Dahl | Git como bitácora (un commit por operación), enlaces markdown en vez de wikilinks y la operación Compact → `compactar` |
| [LLM Wiki v2](https://gist.github.com/rohitg00/2067ab416f7bbe447c1977edaaa681e2) | rohitg00 | Reemplazar afirmaciones sin borrarlas y el umbral de ~200 páginas a partir del cual el índice plano deja de bastar |

## Funciones integradas en las skills

| Proyecto | Autor | Función original | Skill de miwiki |
|---|---|---|---|
| [llm-wiki-plugin](https://github.com/praneybehl/llm-wiki-plugin) (consultado de v3.2.0 a v4.0.1) | praneybehl | `init --global`, `graph`, `stats`, `learn`, `evolve` | `crear`, `wiki.py vecinos`/`ruta`, `estado`, `capturar`, `evolucionar` |
| [second-brain-skill](https://github.com/ChavesLiu/second-brain-skill) | ChavesLiu | `init`, `lint`, `help` | `crear`, `revisar`, `estado` |
| [nimbalyst-wiki](https://github.com/nimbalyst/nimbalyst-wiki) | Nimbalyst | `setup`, `connect`, `capture` | `crear` (registro de wikis), `capturar` |
| [Personal Wiki Skill](https://gist.github.com/farzaa/c35ac0cfbeb957788650e36aabea836d) | farzaa | `ingest` + `absorb` de diarios, `query` de solo lectura, `cleanup`, `breakdown`, `reorganize`, `rebuild-index`, `status` | `ingerir --diario`, `preguntar`, `revisar`, `compactar`, `estado` |
| [llm-wiki](https://github.com/nvk/llm-wiki) | nvk | `research`, `thesis`, `output` | `investigar`, `producir` |
| [llm-atomic-wiki](https://github.com/cablate/llm-atomic-wiki) | cablate | Lint en dos capas (script primero, LLM después) | `revisar` |
| [llm-wiki](https://github.com/Pratiyush/llm-wiki) | Pratiyush | Convertir las sesiones de trabajo con agentes en conocimiento | `capturar` |

## Dependencias y formatos

| Proyecto | Autor | Uso en miwiki |
|---|---|---|
| [markitdown](https://github.com/microsoft/markitdown) | Microsoft | Conversión de PDF, Office, imágenes, audio, HTML, CSV, JSON, XML, ZIP, YouTube y EPUB a markdown en `ingerir` (se instala aparte) |
| [Claude Code: plugins](https://code.claude.com/docs/en/plugins/overview) y [skills](https://code.claude.com/docs/en/skills) | Anthropic | Formato del plugin, del marketplace y de los `SKILL.md` |
| [Obsidian](https://obsidian.md/) | Obsidian | Visor de la wiki; configuración de enlaces relativos que indica `crear` |
| [Marp Slides](https://github.com/samuele-cozzi/obsidian-marp-slides) y [Spaced Repetition](https://github.com/st3v3nmw/obsidian-spaced-repetition) | samuele-cozzi, st3v3nmw | Formatos de salida de `producir` (presentaciones y tarjetas) |

## Consultados durante el diseño

Revisados para comparar enfoques; no aportan funciones directas:
[jonyfs/llm-wiki-template](https://github.com/jonyfs/llm-wiki-template),
[weij/llm-wiki](https://github.com/weij/llm-wiki),
[balukosuri/llm-wiki-karpathy](https://github.com/balukosuri/llm-wiki-karpathy),
[kennyg — Obsidian Setup Guide](https://gist.github.com/kennyg/6c45cace2e1c4e424a28fcd51dd6c25b),
[Astro-Han/karpathy-llm-wiki](https://github.com/Astro-Han/karpathy-llm-wiki),
[LLM Wiki V3 — Segmentation (ahumanft)](https://gist.github.com/ahumanft/6c96385be6ca4af578cc9b20e0f79e66),
[LLM Wiki v3 — State-Space (HousamKak)](https://gist.github.com/HousamKak/ba96124547d1b7c68d270c293106fe53),
[graphwiki (lucianfialho)](https://gist.github.com/lucianfialho/44034e0d02a2bfccca2ad6358bde1dff),
[vvvvvivekkk/LLM-Wiki-v3](https://github.com/vvvvvivekkk/LLM-Wiki-v3),
[F5RJV-hub/llm-wiki](https://github.com/F5RJV-hub/llm-wiki),
[gowtham0992/link](https://github.com/gowtham0992/link),
[nashsu/llm_wiki](https://github.com/nashsu/llm_wiki) y
[gavischneider/awesome-llm-wiki](https://github.com/gavischneider/awesome-llm-wiki).
