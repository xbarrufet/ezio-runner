# BOCETO ILUSTRATIVO sin ejecutar (UC-02). Ruta: tools/ezio-cli/src/ezio/cli.py
# En E0 ambos workflows usan el esquema `spec-driven`; en E1 (UC-06) el mapeo cambia a
# product -> ezio-product y prototype -> ezio-prototype, y se añade --origin.
from __future__ import annotations

import subprocess
from datetime import date
from pathlib import Path

import typer
import yaml

from ezio import __version__

app = typer.Typer(help="CLI mínima de Ezio")
change_app = typer.Typer(help="Iniciar y comprobar Changes")
app.add_typer(change_app, name="change")

WORKFLOWS = {"prototype": "spec-driven", "product": "spec-driven"}  # E0


def git(*args: str, check: bool = True) -> str:
    r = subprocess.run(["git", *args], capture_output=True, text=True)
    if check and r.returncode != 0:
        raise typer.Exit(_fail(r.stderr.strip() or f"git {' '.join(args)} falló"))
    return r.stdout.strip()


def _fail(msg: str) -> int:
    typer.echo(f"ERROR: {msg}", err=True)
    return 1


def _version(value: bool) -> None:
    if value:
        typer.echo(f"ezio {__version__}")
        raise typer.Exit()


@app.callback()
def main(version: bool = typer.Option(False, "--version", callback=_version, is_eager=True)):
    pass


@change_app.command("start")
def start(
    name: str,
    workflow: str = typer.Option(..., "--workflow", help="prototype | product"),
    base: str = typer.Option("HEAD", "--base", help="revisión base"),
):
    if workflow not in WORKFLOWS:
        raise typer.Exit(_fail(f"workflow inválido: {workflow} (usa prototype o product)"))
    if git("rev-parse", "--is-inside-work-tree", check=False) != "true":
        raise typer.Exit(_fail("no es un repositorio Git"))
    if git("status", "--porcelain"):
        raise typer.Exit(_fail("árbol sucio: guarda o descarta los cambios y decide explícitamente"))
    r = subprocess.run(["git", "rev-parse", "--verify", f"{base}^{{commit}}"], capture_output=True, text=True)
    if r.returncode != 0:
        raise typer.Exit(_fail(f"la revisión base no existe: {base}"))
    sha = r.stdout.strip()[:7]
    branch = f"change/{name}"
    if git("branch", "--list", branch):
        raise typer.Exit(_fail(f"la rama {branch} ya existe"))
    change_dir = Path("openspec/changes") / name
    if change_dir.exists():
        raise typer.Exit(_fail(f"el Change {name} ya existe"))

    git("switch", "-c", branch, sha)
    schema = WORKFLOWS[workflow]
    subprocess.run(["openspec", "new", "change", name, "--schema", schema], check=True)

    meta_path = change_dir / ".openspec.yaml"
    meta = yaml.safe_load(meta_path.read_text()) or {}
    meta.setdefault("created", date.today().isoformat())
    meta["x-ezio"] = {"workflow": workflow, "branch": branch, "base_revision": sha}
    meta_path.write_text(yaml.safe_dump(meta, sort_keys=False, allow_unicode=True))
    typer.echo(f"Change {name} listo en {branch} (base {sha}, esquema {schema})")


@change_app.command("check")
def check(name: str):
    errors: list[str] = []
    branch = git("branch", "--show-current")
    if branch != f"change/{name}":
        errors.append(f"rama actual {branch!r}, se esperaba 'change/{name}'")
    meta_path = Path("openspec/changes") / name / ".openspec.yaml"
    if not meta_path.exists():
        errors.append(f"no existe el Change {name}")
    else:
        meta = yaml.safe_load(meta_path.read_text()) or {}
        ez = meta.get("x-ezio") or {}
        if not ez.get("base_revision"):
            errors.append("falta x-ezio.base_revision (¿Change creado sin ezio change start?)")
        wf = ez.get("workflow")
        if wf in WORKFLOWS and meta.get("schema") != WORKFLOWS[wf]:
            errors.append(f"esquema {meta.get('schema')!r} no corresponde al workflow {wf!r}")
        if not wf:
            errors.append("falta x-ezio.workflow")
    if errors:
        for e in errors:
            typer.echo(f"FALLO: {e}", err=True)
        raise typer.Exit(1)
    typer.echo(f"OK: {name} (rama, x-ezio y esquema coherentes)")
