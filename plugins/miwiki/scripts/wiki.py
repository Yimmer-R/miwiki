#!/usr/bin/env python3
"""Revisiones deterministas de una LLM Wiki (solo biblioteca estándar).

Uso, desde la raíz del vault:
  python3 wiki.py revisar          # capa 1 del lint: enlaces, huérfanas, frontmatter, índice
  python3 wiki.py estado           # tamaño, pendientes y últimas entradas del log
  python3 wiki.py vecinos PAGINA   # enlaces que salen y entran (PAGINA = ruta dentro de wiki/)
  python3 wiki.py ruta A B         # camino más corto entre dos páginas
  python3 wiki.py --autoprueba
Opción: --raiz RUTA (por defecto, la carpeta actual).
"""
import re
import sys
from collections import deque
from pathlib import Path
from urllib.parse import unquote

CAMPOS = ["title", "type", "created", "updated", "sources", "tags"]
ESPECIALES = {"index.md", "log.md", "overview.md"}  # no cuentan como huérfanas
MAX_LINEAS = 400
UMBRAL_BUSQUEDA = 200  # páginas a partir de las que el índice plano deja de bastar
ENLACE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
WIKILINK = re.compile(r"\[\[[^\]]+\]\]")
CODIGO = re.compile(r"```.*?```|`[^`\n]*`", re.S)


def frontmatter(texto):
    """Devuelve un dict con el frontmatter YAML simple (claves, listas en línea o con guiones)."""
    if not texto.startswith("---\n"):
        return {}
    fin = texto.find("\n---", 4)
    if fin == -1:
        return {}
    datos, clave = {}, None
    for linea in texto[4:fin].splitlines():
        if re.match(r"^\s+-\s+", linea) and clave and isinstance(datos.get(clave), list):
            datos[clave].append(linea.split("-", 1)[1].strip().strip("'\""))
        elif ":" in linea and not linea.startswith(" "):
            clave, valor = (p.strip() for p in linea.split(":", 1))
            if not valor:
                datos[clave] = []  # lista con guiones en las líneas siguientes
            elif valor.startswith("[") and valor.endswith("]"):
                datos[clave] = [v.strip().strip("'\"") for v in valor[1:-1].split(",") if v.strip()]
            else:
                datos[clave] = valor.strip("'\"")
    return datos


def cargar(raiz):
    wiki = raiz / "wiki"
    paginas = {}
    for p in sorted(wiki.rglob("*.md")):
        rel = p.relative_to(wiki).as_posix()
        if rel.startswith(".") or "/." in rel:
            continue
        texto = p.read_text(encoding="utf-8", errors="replace")
        sin_codigo = CODIGO.sub("", texto)
        destinos, rotos = set(), []
        for objetivo in ENLACE.findall(sin_codigo):
            objetivo = unquote(objetivo.split("#")[0])
            if not objetivo or re.match(r"^[a-z]+:", objetivo):
                continue  # ancla interna o URL externa
            destino = (p.parent / objetivo).resolve()
            if not destino.exists():
                rotos.append(objetivo)
            elif destino.suffix == ".md" and wiki.resolve() in destino.parents:
                destinos.add(destino.relative_to(wiki.resolve()).as_posix())
        paginas[rel] = {
            "fm": frontmatter(texto),
            "salen": destinos,
            "rotos": rotos,
            "wikilinks": WIKILINK.findall(sin_codigo),
            "lineas": texto.count("\n") + 1,
        }
    return paginas


def entrantes(paginas):
    llegan = {rel: set() for rel in paginas}
    for rel, d in paginas.items():
        for dst in d["salen"]:
            llegan.setdefault(dst, set()).add(rel)
    return llegan


def pendientes(raiz, paginas):
    """Archivos de raw/ que ninguna página cita en `sources`."""
    citados = set()
    for d in paginas.values():
        fuentes = d["fm"].get("sources", [])
        citados.update(fuentes if isinstance(fuentes, list) else [fuentes])
    raw = raiz / "raw"
    if not raw.exists():
        return []
    salida = []
    for p in sorted(raw.rglob("*")):
        rel = p.relative_to(raiz).as_posix()
        if p.is_file() and not p.name.startswith(".") and not rel.startswith(("raw/convertidos/", "raw/assets/")):
            if rel not in citados and p.relative_to(raw).as_posix() not in citados:
                salida.append(rel)
    return salida


def revisar(raiz):
    paginas = cargar(raiz)
    llegan = entrantes(paginas)
    indice = paginas.get("index.md", {}).get("salen", set())
    problemas = []
    for rel, d in paginas.items():
        for r in d["rotos"]:
            problemas.append(f"ENLACE ROTO   {rel} -> {r}")
        if d["wikilinks"]:
            problemas.append(f"WIKILINK      {rel}: {', '.join(d['wikilinks'][:3])} (usa enlaces markdown relativos)")
        if rel in ESPECIALES:
            continue
        faltan = [c for c in CAMPOS if c not in d["fm"]]
        if faltan:
            problemas.append(f"FRONTMATTER   {rel}: faltan {', '.join(faltan)}")
        if not llegan.get(rel):
            problemas.append(f"HUÉRFANA      {rel} (ninguna página la enlaza)")
        if "index.md" in paginas and rel not in indice:
            problemas.append(f"FUERA DEL ÍNDICE {rel}")
        if d["lineas"] > MAX_LINEAS:
            problemas.append(f"MUY LARGA     {rel}: {d['lineas']} líneas (divídela)")
    for f in pendientes(raiz, paginas):
        problemas.append(f"SIN INGERIR   {f}")
    return problemas


def estado(raiz):
    paginas = cargar(raiz)
    tipos = {}
    for rel, d in paginas.items():
        if rel not in ESPECIALES:
            t = d["fm"].get("type", "sin tipo")
            tipos[t] = tipos.get(t, 0) + 1
    total = sum(tipos.values())
    llegan = entrantes(paginas)
    huerfanas = [r for r in paginas if r not in ESPECIALES and not llegan.get(r)]
    lineas = [f"Páginas: {total}  ({', '.join(f'{t}: {n}' for t, n in sorted(tipos.items())) or 'ninguna'})",
              f"Huérfanas: {len(huerfanas)}",
              f"Fuentes sin ingerir en raw/: {len(pendientes(raiz, paginas))}"]
    if total >= UMBRAL_BUSQUEDA:
        lineas.append(f"Aviso: más de {UMBRAL_BUSQUEDA} páginas; considera búsqueda híbrida (qmd) además de index.md.")
    log = raiz / "wiki" / "log.md"
    if log.exists():
        entradas = [l for l in log.read_text(encoding="utf-8").splitlines() if l.startswith("## [")]
        lineas.append("Últimas operaciones:")
        lineas += [f"  {e[3:]}" for e in entradas[-5:]] or ["  (log vacío)"]
    return lineas


def vecinos(raiz, pagina):
    paginas = cargar(raiz)
    if pagina not in paginas:
        sys.exit(f"No existe wiki/{pagina}")
    llegan = entrantes(paginas)
    return [f"Salen ({len(paginas[pagina]['salen'])}): {', '.join(sorted(paginas[pagina]['salen'])) or '-'}",
            f"Entran ({len(llegan[pagina])}): {', '.join(sorted(llegan[pagina])) or '-'}"]


def ruta(raiz, a, b):
    paginas = cargar(raiz)
    for p in (a, b):
        if p not in paginas:
            sys.exit(f"No existe wiki/{p}")
    grafo = {r: set(d["salen"]) for r, d in paginas.items()}
    for r, d in paginas.items():
        for dst in d["salen"]:
            grafo.setdefault(dst, set()).add(r)  # se recorre sin dirección: interesa la conexión
    previo, cola = {a: None}, deque([a])
    while cola:
        actual = cola.popleft()
        if actual == b:
            camino = []
            while actual:
                camino.append(actual)
                actual = previo[actual]
            return [" -> ".join(reversed(camino))]
        for sig in sorted(grafo.get(actual, ())):
            if sig not in previo and sig not in ESPECIALES:
                previo[sig] = actual
                cola.append(sig)
    return [f"No hay camino entre {a} y {b}."]


def autoprueba():
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        raiz = Path(tmp)
        (raiz / "raw").mkdir()
        (raiz / "raw" / "clase.pdf").write_text("x")
        (raiz / "raw" / "nueva.pdf").write_text("x")
        w = raiz / "wiki"
        (w / "fuentes").mkdir(parents=True)
        (w / "conceptos").mkdir()
        fm = "---\ntitle: {t}\ntype: {ty}\ncreated: 2026-12-03\nupdated: 2026-12-03\nsources: [raw/clase.pdf]\ntags: [a]\n---\n"
        (w / "index.md").write_text("[Clase](fuentes/clase.md) [A](conceptos/a.md) [B](conceptos/b.md)\n")
        (w / "log.md").write_text("## [2026-12-03] ingest | Clase\n")
        (w / "fuentes" / "clase.md").write_text(fm.format(t="Clase", ty="fuente") + "Ver [A](../conceptos/a.md)\n")
        (w / "conceptos" / "a.md").write_text(fm.format(t="A", ty="concepto") + "[B](b.md) [roto](nada.md) `[x](no.md)`\n")
        (w / "conceptos" / "b.md").write_text(fm.format(t="B", ty="concepto") + "[[viejo]]\n")
        (w / "conceptos" / "c.md").write_text("sin frontmatter\n")
        p = revisar(raiz)
        assert any("ENLACE ROTO   conceptos/a.md -> nada.md" in x for x in p), p
        assert not any("no.md" in x for x in p), "los enlaces dentro de código no cuentan"
        assert any(x.startswith("WIKILINK      conceptos/b.md") for x in p), p
        assert any("FRONTMATTER   conceptos/c.md" in x for x in p), p
        assert any("HUÉRFANA      conceptos/c.md" in x for x in p), p
        assert any("FUERA DEL ÍNDICE conceptos/c.md" in x for x in p), p
        assert any("SIN INGERIR   raw/nueva.pdf" in x for x in p), p
        assert not any("raw/clase.pdf" in x for x in p), p
        assert not any("HUÉRFANA      conceptos/b.md" in x for x in p), p
        assert ruta(raiz, "fuentes/clase.md", "conceptos/b.md") == ["fuentes/clase.md -> conceptos/a.md -> conceptos/b.md"]
        assert vecinos(raiz, "conceptos/a.md")[1] == "Entran (2): fuentes/clase.md, index.md"
        e = estado(raiz)
        assert e[0].startswith("Páginas: 4") and "ingest | Clase" in e[-1], e
        assert frontmatter("---\nsources:\n  - raw/a.md\n  - raw/b.md\n---\n")["sources"] == ["raw/a.md", "raw/b.md"]
    print("Autoprueba OK")


def main(args):
    raiz = Path(".")
    if "--raiz" in args:
        i = args.index("--raiz")
        raiz = Path(args[i + 1])
        del args[i:i + 2]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if args[0] == "--autoprueba":
        autoprueba()
        return 0
    if not (raiz / "wiki").is_dir():
        sys.exit(f"No encuentro {raiz / 'wiki'}: ejecuta el comando desde la raíz del vault o usa --raiz.")
    comando = args[0]
    if comando == "revisar":
        problemas = revisar(raiz)
        print("\n".join(problemas) if problemas else "Sin problemas deterministas.")
        print(f"\nTotal: {len(problemas)}")
        return 1 if problemas else 0
    if comando == "estado":
        print("\n".join(estado(raiz)))
    elif comando == "vecinos" and len(args) == 2:
        print("\n".join(vecinos(raiz, args[1])))
    elif comando == "ruta" and len(args) == 3:
        print("\n".join(ruta(raiz, args[1], args[2])))
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")  # Windows: que las tildes no rompan la consola
    sys.exit(main(sys.argv[1:]))
