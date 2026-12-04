#!/usr/bin/env python3
"""Procesa una entrega (zip + MANIFEST.json) del proyecto Ravera-Morphe.

Subcomandos:
  detectar            Busca el zip nuevo en entregas/ (push) o usa el indicado a mano.
  aplicar <zip>       Valida el MANIFEST.json y aplica los cambios al árbol de trabajo.

No hace commit ni push: eso lo hace el workflow solo si la compilación sale bien.
Solo usa la biblioteca estándar de Python.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

RAIZ = Path.cwd()
ENTREGAS = RAIZ / "entregas"
ESTADO = ENTREGAS / "ESTADO.json"

# Carpetas de primer nivel que una entrega nunca puede tocar.
PROTEGIDOS = {".git", ".github", "entregas"}
# Archivos que deben existir siempre (licencia GPLv3 y aviso de Morphe).
OBLIGATORIOS = ["LICENSE", "NOTICE", "settings.gradle.kts", "gradlew", "patches/build.gradle.kts"]
IGNORAR = {"__MACOSX", ".DS_Store", "Thumbs.db"}
MAX_ARCHIVOS = 10000
MAX_BYTES = 300 * 1024 * 1024
SEMVER = re.compile(r"^\d+\.\d+\.\d+$")
NOMBRE_ZIP = re.compile(r"^[A-Za-z0-9._ -]+\.zip$", re.IGNORECASE)
SECCIONES = [("anadido", "Añadido"), ("cambiado", "Cambiado"), ("corregido", "Corregido")]


class Falla(Exception):
    def __init__(self, errores):
        super().__init__("; ".join(errores))
        self.errores = errores


# ---------------------------------------------------------------- utilidades
def salida(clave, valor):
    ruta = os.environ.get("GITHUB_OUTPUT")
    if ruta:
        with open(ruta, "a", encoding="utf-8") as f:
            f.write(f"{clave}={valor}\n")
    print(f"[salida] {clave}={valor}")


def resumen(texto):
    ruta = os.environ.get("GITHUB_STEP_SUMMARY")
    if ruta:
        with open(ruta, "a", encoding="utf-8") as f:
            f.write(texto + "\n")


def git(*args):
    return subprocess.run(
        ["git", "-c", "core.quotepath=false", *args],
        check=True, capture_output=True, text=True,
    ).stdout


def semver(v):
    return tuple(int(x) for x in v.split("."))


def leer_estado():
    if ESTADO.exists():
        return json.loads(ESTADO.read_text(encoding="utf-8"))
    return {"ultima_entrega": 0, "version": "0.0.0", "historial": []}


def error_ruta(rel):
    """Devuelve un texto de error si la ruta relativa no es segura, o None."""
    if not isinstance(rel, str) or not rel.strip():
        return "ruta vacía o que no es texto"
    if "\\" in rel or rel.startswith("/") or re.match(r"^[A-Za-z]:", rel):
        return f"ruta absoluta o con barras invertidas: {rel}"
    partes = PurePosixPath(rel).parts
    if any(p in ("..", ".", "") for p in partes):
        return f"ruta con '.' o '..': {rel}"
    if partes[0].lower() in PROTEGIDOS:
        return f"ruta protegida (no se puede tocar {partes[0]}/): {rel}"
    return None


# ------------------------------------------------------------------ detectar
def detectar():
    manual = os.environ.get("ZIP_MANUAL", "").strip()
    if manual:
        nombre = Path(manual).name
        if not NOMBRE_ZIP.match(nombre) or not (ENTREGAS / nombre).is_file():
            raise Falla([f"No existe entregas/{nombre} (o su nombre no es válido)."])
        candidatos = [f"entregas/{nombre}"]
    else:
        antes = os.environ.get("BEFORE", "").strip()
        sha = os.environ["SHA"]
        try:
            if not antes or set(antes) == {"0"}:
                out = git("diff-tree", "--root", "--no-commit-id", "--name-only", "-r", "--diff-filter=A", sha)
            else:
                out = git("diff", "--name-only", "--diff-filter=A", antes, sha)
        except subprocess.CalledProcessError:
            out = git("diff-tree", "--root", "--no-commit-id", "--name-only", "-r", "--diff-filter=A", sha)
        candidatos = [
            f for f in out.splitlines()
            if f.startswith("entregas/") and f.lower().endswith(".zip") and "/" not in f[len("entregas/"):]
        ]
    if not candidatos:
        print("No hay ningún zip nuevo en entregas/. Nada que hacer.")
        salida("hay", "false")
        return
    if len(candidatos) > 1:
        raise Falla(["Se subieron varios zips a la vez. Sube uno por entrega, en orden."])
    zip_rel = candidatos[0]
    if not NOMBRE_ZIP.match(Path(zip_rel).name):
        raise Falla([f"Nombre de zip no válido: {zip_rel}. Usa solo letras, números, punto, guion y espacio."])
    salida("hay", "true")
    salida("zip", zip_rel)


# -------------------------------------------------------------------- aplicar
def abrir_manifest(z, miembros):
    nombres = [m.filename for m in miembros]
    if "MANIFEST.json" in nombres:
        prefijo = ""
    else:
        tops = {n.split("/", 1)[0] for n in nombres}
        if len(tops) == 1 and f"{next(iter(tops))}/MANIFEST.json" in nombres:
            prefijo = next(iter(tops)) + "/"
        else:
            raise Falla(["El zip no tiene MANIFEST.json en la raíz (ni dentro de una única carpeta)."])
    info = next(m for m in miembros if m.filename == prefijo + "MANIFEST.json")
    try:
        manifest = json.loads(z.read(info).decode("utf-8-sig"))
    except Exception as e:  # noqa: BLE001
        raise Falla([f"MANIFEST.json no es un JSON válido: {e}"])
    return manifest, prefijo


def validar_manifest(m, estado):
    errores = []
    if not isinstance(m, dict):
        raise Falla(["MANIFEST.json debe ser un objeto JSON."])
    n = m.get("entrega")
    if not isinstance(n, int) or isinstance(n, bool) or n < 1:
        errores.append("'entrega' debe ser un número entero (1, 2, 3...).")
    elif n != estado["ultima_entrega"] + 1:
        errores.append(f"'entrega' es {n}, pero la siguiente debe ser {estado['ultima_entrega'] + 1}.")
    v = m.get("version")
    if not isinstance(v, str) or not SEMVER.match(v):
        errores.append("'version' debe tener la forma X.Y.Z (por ejemplo 1.0.1).")
    elif semver(v) <= semver(estado["version"]):
        errores.append(f"'version' {v} debe ser mayor que la actual {estado['version']}.")
    if m.get("tipo") not in ("incremental", "completa"):
        errores.append("'tipo' debe ser 'incremental' o 'completa'.")
    t = m.get("titulo")
    if not isinstance(t, str) or not t.strip() or "\n" in t or len(t) > 120:
        errores.append("'titulo' debe ser un texto de una línea (máximo 120 caracteres).")
    c = m.get("changelog")
    if not isinstance(c, dict):
        errores.append("'changelog' debe ser un objeto con listas: anadido, cambiado, corregido.")
    else:
        total = 0
        for clave, _ in SECCIONES:
            lista = c.get(clave, [])
            if not isinstance(lista, list) or not all(isinstance(x, str) and x.strip() for x in lista):
                errores.append(f"'changelog.{clave}' debe ser una lista de textos no vacíos.")
            else:
                total += len(lista)
        if total == 0 and not errores:
            errores.append("'changelog' no puede estar vacío: describe al menos un cambio.")
    el = m.get("eliminar", [])
    if not isinstance(el, list):
        errores.append("'eliminar' debe ser una lista de rutas.")
    else:
        for r in el:
            e = error_ruta(r)
            if e:
                errores.append(f"'eliminar': {e}")
    if errores:
        raise Falla(errores)


def validar_miembros(miembros, prefijo):
    errores = []
    if len(miembros) > MAX_ARCHIVOS:
        errores.append(f"El zip tiene demasiados archivos (máximo {MAX_ARCHIVOS}).")
    if sum(m.file_size for m in miembros) > MAX_BYTES:
        errores.append("El zip descomprimido pesa demasiado (máximo 300 MB).")
    for m in miembros:
        if ((m.external_attr >> 16) & 0o170000) == 0o120000:
            errores.append(f"El zip contiene un enlace simbólico (no permitido): {m.filename}")
            continue
        rel = m.filename[len(prefijo):]
        if rel == "MANIFEST.json":
            continue
        e = error_ruta(rel)
        if e:
            errores.append(e)
    if errores:
        raise Falla(errores)


def borrar(rel):
    destino = (RAIZ / rel).resolve()
    if RAIZ.resolve() not in destino.parents:
        raise Falla([f"Ruta fuera del proyecto: {rel}"])
    if destino.is_dir() and not destino.is_symlink():
        shutil.rmtree(destino)
        return True
    if destino.exists() or destino.is_symlink():
        destino.unlink()
        return True
    return False


def notas_md(m):
    out = []
    for clave, titulo in SECCIONES:
        items = m["changelog"].get(clave, [])
        if items:
            out.append(f"### {titulo}\n")
            out.extend(f"- {x}" for x in items)
            out.append("")
    return "\n".join(out).rstrip() + "\n"


def actualizar_version_gradle(version):
    p = RAIZ / "gradle.properties"
    txt = p.read_text(encoding="utf-8") if p.exists() else ""
    if re.search(r"(?m)^version\s*=.*$", txt):
        txt = re.sub(r"(?m)^version\s*=.*$", f"version = {version}", txt)
    else:
        txt = (txt.rstrip("\n") + "\n" if txt else "") + f"version = {version}\n"
    p.write_text(txt, encoding="utf-8")


def actualizar_changelog(m, ahora):
    p = RAIZ / "CHANGELOG.md"
    previo = p.read_text(encoding="utf-8") if p.exists() else "# Changelog\n"
    cab = f"## [{m['version']}] - {ahora:%Y-%m-%d} - {m['titulo']} (entrega {m['entrega']})\n\n"
    bloque = cab + notas_md(m) + "\n"
    lineas = previo.split("\n", 1)
    if lineas[0].startswith("# "):
        nuevo = lineas[0] + "\n\n" + bloque + (lineas[1].lstrip("\n") if len(lineas) > 1 else "")
    else:
        nuevo = bloque + previo
    p.write_text(nuevo.rstrip("\n") + "\n", encoding="utf-8")


def aplicar(zip_rel):
    zip_path = RAIZ / zip_rel
    if not zip_path.is_file():
        raise Falla([f"No se encuentra {zip_rel}."])
    estado = leer_estado()
    try:
        z = zipfile.ZipFile(zip_path)
    except zipfile.BadZipFile:
        raise Falla(["El archivo no es un zip válido (¿se subió incompleto?)."])
    with z:
        miembros = [
            i for i in z.infolist()
            if not i.is_dir() and not (set(i.filename.replace("\\", "/").split("/")) & IGNORAR)
        ]
        for i in miembros:
            i.filename = i.filename.replace("\\", "/")
        manifest, prefijo = abrir_manifest(z, miembros)
        validar_manifest(manifest, estado)
        validar_miembros(miembros, prefijo)

        # 1) Borrados indicados
        for rel in manifest.get("eliminar", []):
            if borrar(rel):
                print(f"[eliminado] {rel}")
            else:
                print(f"::warning::'eliminar': {rel} no existía, se ignora.")

        # 2) En una entrega completa se vacía todo menos lo protegido
        if manifest["tipo"] == "completa":
            for hijo in RAIZ.iterdir():
                if hijo.name.lower() not in PROTEGIDOS:
                    shutil.rmtree(hijo) if hijo.is_dir() and not hijo.is_symlink() else hijo.unlink()

        # 3) Copiar los archivos del zip
        copiados = 0
        for i in miembros:
            rel = i.filename[len(prefijo):]
            if rel == "MANIFEST.json":
                continue
            destino = (RAIZ / rel).resolve()
            if RAIZ.resolve() not in destino.parents:
                raise Falla([f"Ruta fuera del proyecto: {rel}"])
            destino.parent.mkdir(parents=True, exist_ok=True)
            with z.open(i) as src, open(destino, "wb") as dst:
                shutil.copyfileobj(src, dst)
            if (i.external_attr >> 16) & 0o111:
                destino.chmod(destino.stat().st_mode | 0o111)
            copiados += 1
        print(f"[copiados] {copiados} archivos")

    # 4) Comprobaciones del proyecto resultante
    errores = [f"Falta {r} después de aplicar la entrega." for r in OBLIGATORIOS if not (RAIZ / r).exists()]
    lic = RAIZ / "LICENSE"
    if lic.exists():
        t = lic.read_text(encoding="utf-8", errors="ignore")
        if "GNU GENERAL PUBLIC LICENSE" not in t or "Version 3" not in t:
            errores.append("LICENSE debe seguir siendo la GPLv3 completa (es obligatorio mantener la licencia).")
    if errores:
        raise Falla(errores)
    if (RAIZ / "gradlew").exists():
        (RAIZ / "gradlew").chmod(0o755)

    # 5) Versión, changelog, estado y bundle
    ahora = datetime.now(timezone.utc)
    v, n = manifest["version"], manifest["entrega"]
    actualizar_version_gradle(v)
    actualizar_changelog(manifest, ahora)
    repo = os.environ.get("GITHUB_REPOSITORY", "Jhonnyer457/Ravera-Morphe")
    notas = notas_md(manifest)
    (RAIZ / "patches-bundle.json").write_text(
        json.dumps({
            "created_at": ahora.strftime("%Y-%m-%dT%H:%M:%S"),
            "description": f"## v{v} - {manifest['titulo']}\n\n{notas}",
            "download_url": f"https://github.com/{repo}/releases/download/v{v}/patches-{v}.mpp",
            "signature_download_url": "",
            "version": v,
        }, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    estado["ultima_entrega"] = n
    estado["version"] = v
    estado.setdefault("historial", []).append(
        {"entrega": n, "version": v, "titulo": manifest["titulo"], "zip": Path(zip_rel).name,
         "fecha": ahora.strftime("%Y-%m-%d")}
    )
    ENTREGAS.mkdir(exist_ok=True)
    ESTADO.write_text(json.dumps(estado, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    ruta_notas = Path(os.environ.get("RUNNER_TEMP", "/tmp")) / "notas_release.md"
    ruta_notas.write_text(notas, encoding="utf-8")
    salida("entrega", str(n))
    salida("version", v)
    salida("titulo", manifest["titulo"])
    salida("notas", str(ruta_notas))
    resumen(f"### Entrega {n} validada\n\nVersión **{v}** - {manifest['titulo']}\n\nTipo: `{manifest['tipo']}`. Ahora se compila.")


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ("detectar", "aplicar"):
        print(__doc__)
        sys.exit(2)
    try:
        if sys.argv[1] == "detectar":
            detectar()
        else:
            if len(sys.argv) < 3:
                raise Falla(["Falta el zip a aplicar."])
            aplicar(sys.argv[2])
    except Falla as f:
        resumen("### La entrega NO se aplicó\n\nNo se guardó nada en el repositorio. Corrige esto y sube el zip de nuevo (con otro nombre):\n")
        for e in f.errores:
            print(f"::error::{e}")
            resumen(f"- {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
