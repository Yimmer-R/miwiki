---
name: preguntar
description: Responde preguntas usando solo el contenido de la wiki, con citas a sus páginas. Úsala cuando el usuario pregunte algo sobre el tema de la wiki.
allowed-tools:
  - Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/wiki.py" *)
  - Bash(python "${CLAUDE_PLUGIN_ROOT}/scripts/wiki.py" *)
---

# Preguntar a la wiki

Pregunta: $ARGUMENTS

Esta operación es de solo lectura hasta que el usuario acepte guardar la respuesta.

1. Lee `wiki/index.md` y elige las páginas relevantes. Léelas. No leas `raw/` salvo que una página sea ambigua.
2. Para preguntas de conexión («¿qué relación hay entre A y B?»), usa:
   `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/wiki.py" ruta <a.md> <b.md>` y `... vecinos <pagina.md>`
   (rutas relativas a `wiki/`).
3. Responde citando cada afirmación con la página de donde sale, como enlace relativo.
   Usa tabla o diagrama Mermaid si el usuario lo pide o si ayuda.
4. Si la wiki no tiene la respuesta, dilo claramente y sugiere `/miwiki:investigar <pregunta>`.
5. Si la respuesta aporta algo nuevo, ofrece guardarla. Solo si acepta: crea `wiki/analisis/<nombre>.md`
   según CLAUDE.md, añádela a `wiki/index.md`, entrada en `wiki/log.md` y commit «preguntar: <título>».

Para entregables (presentaciones, tarjetas, guías), remite a `/miwiki:producir`.
