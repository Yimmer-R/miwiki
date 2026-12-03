---
name: producir
description: Genera entregables a partir de la wiki (presentación Marp, tarjetas de repaso, guía de estudio, lista de referencias, diagrama, informe) en salidas/. Úsala cuando el usuario pida un entregable.
---

# Producir un entregable

Petición: $ARGUMENTS (tipo + tema, p. ej. «presentacion seguridad activa» o «tarjetas capitulo 3»).

Usa solo páginas de `wiki/` como contenido y cítalas. No modifiques `wiki/`.

| Tipo         | Formato |
|--------------|---------|
| presentacion | Markdown Marp: frontmatter `marp: true`, diapositivas separadas por `---`, una idea por diapositiva |
| tarjetas     | Una por línea: `pregunta::respuesta` (formato del plugin Spaced Repetition de Obsidian) |
| guia         | Guía de estudio: resumen, conceptos clave, preguntas de práctica con respuesta |
| referencias  | Lista de referencias en el estilo de citas de CLAUDE.md, a partir de las páginas de fuentes |
| diagrama     | Bloque Mermaid (mapa conceptual, flujo o línea de tiempo) |
| informe      | Documento con introducción, desarrollo y conclusiones, citando las fuentes |

1. Lee `wiki/index.md` y las páginas del tema. Si falta información, dilo y sugiere `/miwiki:investigar`.
2. Escribe `salidas/AAAA-MM-DD-<tipo>-<tema>.md`.
3. Entrada en `wiki/log.md` y commit «producir: <tipo> <tema>».
4. Dile dónde quedó y cómo abrirlo (Marp: plugin Marp Slides de Obsidian; tarjetas: plugin Spaced Repetition).
