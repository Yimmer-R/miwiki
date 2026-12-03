---
name: evolucionar
description: Propone mejoras al CLAUDE.md de la wiki a partir de las correcciones repetidas del usuario, y las aplica solo con aprobación.
disable-model-invocation: true
---

# Evolucionar el esquema

Contexto opcional del usuario: $ARGUMENTS

1. Reúne evidencia:
   - `git log --oneline -30` y las últimas 30 entradas de `wiki/log.md`.
   - Las correcciones que el usuario hizo en esta sesión.
   - Pregúntale qué tiene que corregir una y otra vez.
2. Propón como máximo 3 cambios al `CLAUDE.md`. Para cada uno: el problema, la evidencia y el texto exacto
   (añadir, cambiar o quitar). Lo normal es añadirlos en «## Reglas aprendidas» con la fecha.
3. No propongas reglas que contradigan las demás secciones: si hace falta, propón cambiar la sección original.
4. Aplica solo lo que apruebe explícitamente. Commit «evolucionar: <resumen>».
   Para deshacer: `git revert <commit>`.
5. Esta skill nunca edita los archivos del plugin. Si el problema está en una skill, explícale qué cambiar
   en el repositorio del plugin.
