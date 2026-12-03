---
name: compactar
description: Reorganiza la wiki (fusiona duplicados, reescribe páginas desactualizadas, crea subcarpetas, rehace el índice) con un plan aprobado.
disable-model-invocation: true
allowed-tools:
  - Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/wiki.py" *)
  - Bash(python "${CLAUDE_PLUGIN_ROOT}/scripts/wiki.py" *)
---

# Compactar la wiki

1. Ejecuta `git status`. Si hay cambios sin commit, pide al usuario guardarlos primero: así todo se puede deshacer.
2. Lee `wiki/index.md` y las páginas. Prepara un plan con:
   - Duplicados a fusionar (cuál queda y cuál se elimina).
   - Páginas desactualizadas a reescribir.
   - Grupos de páginas que merecen subcarpeta propia.
   - Páginas que ya no aportan y podrían eliminarse.
3. Muestra el plan y espera aprobación. Eliminar páginas requiere un «sí» explícito para cada una.
4. Aplica el plan. Al mover o fusionar una página, corrige TODOS los enlaces que llegaban a ella
   (`python3 "${CLAUDE_PLUGIN_ROOT}/scripts/wiki.py" vecinos <pagina.md>` muestra cuáles son).
5. Rehaz `wiki/index.md` desde cero con todas las páginas.
6. Ejecuta `... wiki.py revisar`: no debe quedar ningún ENLACE ROTO ni página FUERA DEL ÍNDICE.
7. Entrada en `wiki/log.md` y commit «compactar: <resumen>». Recuerda que `git revert` lo deshace.
