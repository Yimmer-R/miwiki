---
name: capturar
description: Guarda las decisiones, problemas resueltos y preguntas abiertas de la sesión de trabajo actual como una fuente nueva en una wiki. Úsala al final de una sesión cuando el usuario quiera registrar lo aprendido.
---

# Capturar la sesión

Nota opcional del usuario: $ARGUMENTS

Esta operación solo crea un archivo nuevo en `raw/sesiones/` de la wiki destino. No escribe en `wiki/`.

1. Wiki destino:
   - Si la carpeta actual tiene `CLAUDE.md` y `wiki/`, es esta.
   - Si no, lee `${CLAUDE_PLUGIN_DATA}/wikis.txt` y pregunta a cuál enviar la captura.
   - Si no hay ninguna registrada, pide la ruta.
2. Escribe `<wiki>/raw/sesiones/AAAA-MM-DD-<proyecto>-<tema>.md` con:
   - Proyecto, carpeta y fecha.
   - Objetivo de la sesión.
   - Decisiones: qué se decidió, por qué y qué alternativas se descartaron.
   - Problemas y soluciones VERIFICADAS (solo lo que funcionó de verdad).
   - Preguntas abiertas.
   - Comandos o fragmentos útiles.
3. No incluyas contraseñas, tokens, claves ni datos personales. Si aparecen en la sesión, omítelos.
4. Commit en el repo de la wiki destino: «capturar: <proyecto> <tema>».
5. Dile que lo integre luego con `/miwiki:ingerir pendientes` dentro de esa wiki.
