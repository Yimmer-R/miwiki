---
name: estado
description: Muestra el tamaño y la salud de la wiki, las wikis registradas y la lista de comandos de miwiki. Úsala cuando el usuario pregunte cómo va su wiki o qué comandos hay.
allowed-tools:
  - Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/wiki.py" *)
  - Bash(python "${CLAUDE_PLUGIN_ROOT}/scripts/wiki.py" *)
---

# Estado de la wiki

Solo lectura.

1. Si la carpeta actual tiene `wiki/`, ejecuta `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/wiki.py" estado`
   (en Windows, `python` si no existe `python3`) y muestra el resultado.
2. Si existe `${CLAUDE_PLUGIN_DATA}/wikis.txt`, lista las wikis registradas.
3. Muestra esta ayuda:

| Comando                 | Qué hace |
|-------------------------|----------|
| /miwiki:crear           | Crea una wiki nueva sobre cualquier tema |
| /miwiki:ingerir         | Integra fuentes (archivos, URLs, `pendientes`, `--diario`) |
| /miwiki:preguntar       | Responde con citas; puede guardar la respuesta |
| /miwiki:revisar         | Lint en dos capas con informe |
| /miwiki:compactar       | Reorganiza con un plan aprobado |
| /miwiki:investigar      | Busca fuentes nuevas en la web y las guarda en raw/ |
| /miwiki:producir        | Presentaciones, tarjetas, guías, referencias en salidas/ |
| /miwiki:capturar        | Guarda lo aprendido en una sesión de trabajo |
| /miwiki:evolucionar     | Propone mejoras al CLAUDE.md según tus correcciones |
| /miwiki:estado          | Esta pantalla |

4. Sugiere el siguiente paso según el resultado: fuentes sin ingerir → `/miwiki:ingerir pendientes`;
   huérfanas o problemas → `/miwiki:revisar`; más de 200 páginas → considerar búsqueda híbrida.
