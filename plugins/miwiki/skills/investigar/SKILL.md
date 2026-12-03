---
name: investigar
description: Busca fuentes nuevas en la web sobre una pregunta o tesis y las guarda en raw/ para ingerirlas después. Úsala cuando la wiki no tenga la información y el usuario quiera investigar.
disable-model-invocation: true
---

# Investigar

Pregunta o tesis: $ARGUMENTS

Esta operación solo AÑADE fuentes a `raw/`. No escribe en `wiki/`: eso lo hace /miwiki:ingerir.

1. Lee `wiki/index.md` para saber qué se sabe ya y no repetir fuentes.
2. Divide la pregunta en 3 a 5 subpreguntas. Si el usuario planteó una tesis, incluye subpreguntas que busquen
   evidencia a favor Y en contra.
3. Investiga cada subpregunta (con subagentes en paralelo si están disponibles). Prefiere fuentes originales:
   artículos académicos, documentación oficial, organismos públicos. Evita foros y sitios de baja calidad.
4. Por cada fuente útil crea `raw/investigacion/AAAA-MM-DD-<nombre>.md` con: título, autor, fecha, URL,
   fecha de consulta, un resumen con tus palabras y los datos concretos que responden la subpregunta.
   No copies artículos completos.
5. Muestra la lista de fuentes guardadas, para qué subpregunta sirve cada una y qué quedó sin responder.
6. Entrada en `wiki/log.md` y commit «investigar: <pregunta>».
7. Sugiere `/miwiki:ingerir pendientes` para integrarlas.
