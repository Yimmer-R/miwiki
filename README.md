# miwiki

Plugin de Claude Code para crear y mantener una LLM Wiki (patrón de Karpathy) sobre **cualquier tema**,
con Obsidian y GitHub. Reúne en un solo plugin las funciones de llm-wiki-plugin, second-brain-skill,
nimbalyst-wiki, la Personal Wiki Skill de farzaa y nvk/llm-wiki, sin que sus reglas choquen.

## Principio de diseño
- **Las reglas viven en un solo lugar:** el `CLAUDE.md` de cada wiki (se genera desde `plantilla/CLAUDE.md`).
- **Cada skill hace una sola operación** y solo escribe en su zona (tabla «Quién escribe dónde» del CLAUDE.md).
- **Lo determinista lo hace un script** (`scripts/wiki.py`, solo biblioteca estándar); lo que requiere criterio, Claude.

## Instalar
Requisitos: Claude Code, Git, Python 3.10+ y, para convertir archivos, `pip install "markitdown[all]"`.

```bash
# 1. Sube esta carpeta a un repo de GitHub (puede ser privado), p. ej. <tu-usuario>/miwiki
# 2. En Claude Code:
/plugin marketplace add <tu-usuario>/miwiki
/plugin install miwiki@yimmer-wiki
```
Para probarlo sin instalar: `claude --plugin-dir ./plugins/miwiki`.
Para usarlo en sesiones en la nube (claude.ai/code o la app móvil), añádelo también en claude.ai/customize/plugins.

## Comandos
| Comando | Qué hace | Escribe en |
|---|---|---|
| `/miwiki:crear` | Crea una wiki nueva sobre cualquier tema | Estructura inicial |
| `/miwiki:ingerir` | Integra fuentes; convierte con markitdown; `pendientes`, `--diario` | raw/convertidos/, wiki/ |
| `/miwiki:preguntar` | Responde con citas; `ruta`/`vecinos` para conexiones | Nada (o wiki/analisis/ si aceptas) |
| `/miwiki:revisar` | Lint en dos capas: script + lectura | Nada (o arreglos aprobados) |
| `/miwiki:compactar` | Fusiona, reorganiza y rehace el índice con plan aprobado | wiki/ |
| `/miwiki:investigar` | Busca fuentes en la web | raw/investigacion/ |
| `/miwiki:producir` | Marp, tarjetas, guías, referencias, diagramas, informes | salidas/ |
| `/miwiki:capturar` | Guarda lo aprendido en una sesión de trabajo | raw/sesiones/ |
| `/miwiki:estado` | Tamaño, salud, wikis registradas y ayuda | Nada |
| `/miwiki:evolucionar` | Propone reglas nuevas para el CLAUDE.md | CLAUDE.md (con aprobación) |

## Script
```bash
python3 plugins/miwiki/scripts/wiki.py --autoprueba
python3 plugins/miwiki/scripts/wiki.py revisar --raiz /ruta/a/mi-wiki
```
