"""EJEMPLO ILUSTRATIVO (UC-10). BOCETO SIN EJECUTAR.
Ruta en el repositorio de Ezio: tools/ezio-cli/ezio_cli/verify_sketch.py
Muestra la forma de `ezio validate` y `ezio verify`; no es codigo probado."""
import glob, json, re, subprocess, time
from datetime import datetime
from pathlib import Path
import typer, yaml

app = typer.Typer()
EXIT_OK, EXIT_FAILED, EXIT_ABSENT, EXIT_OBSOLETE, EXIT_DECISION, EXIT_USAGE = 0, 10, 11, 12, 13, 2

def git(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], capture_output=True, text=True)

def change_dir(change: str) -> Path:
    return Path("openspec/changes") / change

@app.command()
def validate(change: str, level: str = typer.Option(..., "--level")):
    if level != "V1":                      # V2 llega con UC-11
        typer.echo("solo V1 en esta version"); raise typer.Exit(EXIT_USAGE)
    cfg = yaml.safe_load(Path("openspec/config.yaml").read_text())
    commands = cfg["x-ezio"]["verify"]["V1"]["commands"]      # INFERIDO: ubicacion sin verificar
    commit = git("rev-parse", "--short", "HEAD").stdout.strip()
    tree_clean = git("status", "--porcelain").stdout.strip() == ""
    results = []
    for c in commands:
        t0 = time.time()
        p = subprocess.run(c["command"], shell=True)
        results.append({"id": c["id"], "command": c["command"],
                        "exit_code": p.returncode, "duration_s": round(time.time() - t0, 1)})
    ok = all(r["exit_code"] == 0 for r in results)
    evidence_dir = change_dir(change) / "evidence"
    evidence_dir.mkdir(exist_ok=True)
    n = len(glob.glob(str(evidence_dir / "V1-*.json"))) + 1
    path = evidence_dir / f"V1-{n:03d}.json"
    path.write_text(json.dumps({
        "schema_version": 1, "change": change, "level": "V1", "commands": results,
        "result": "passed" if ok else "failed",
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "commit": commit, "tree_clean": tree_clean}, indent=2))
    typer.echo(f"evidencia escrita: {path} ({'passed' if ok else 'failed'})")
    raise typer.Exit(EXIT_OK if ok else EXIT_FAILED)

def state_differs(change: str, commit: str) -> bool:
    """Estado a archivar = contenido del repositorio fuera de la carpeta del Change."""
    exclude = f":(exclude)openspec/changes/{change}"
    same_commit = git("diff", "--quiet", commit, "HEAD", "--", ".", exclude).returncode == 0
    clean_now = git("status", "--porcelain", "--", ".", exclude).stdout.strip() == ""
    return not (same_commit and clean_now)

def required_rows(change: str):
    """Lee la tabla de validation.md. Requeridas: V1/V2 con Resultado distinto de 'manual' y 'no aplica'."""
    rows = []
    for line in (change_dir(change) / "validation.md").read_text().splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cells and cells[0] in ("V1", "V2", "V3"):
            m = re.search(r"`(evidence/[^`]+)`", line)
            rows.append({"level": cells[0], "evidence": m.group(1) if m else None,
                         "result": cells[-2].lower()})
    return rows

@app.command()
def verify(change: str):
    problems = []                                            # (codigo, texto)
    for row in required_rows(change):
        if row["result"] in ("manual", "no aplica"):
            typer.echo(f"{row['level']}  {row['result']}  AVISO (no automatizada)"); continue
        if row["level"] == "V3":                             # V3: solo existencia
            if not (row["evidence"] and (change_dir(change) / row["evidence"]).exists()):
                problems.append((EXIT_ABSENT, "V3 ausente"))
            continue
        files = sorted(glob.glob(str(change_dir(change) / "evidence" / f"{row['level']}-*.json")))
        if not files:
            problems.append((EXIT_ABSENT, f"{row['level']}: no hay evidencia")); continue
        ev = json.loads(Path(files[-1]).read_text())         # la ultima manda
        if ev["result"] != "passed":
            problems.append((EXIT_FAILED, f"{row['level']}: {files[-1]} fallida"))
        elif not ev["tree_clean"] or state_differs(change, ev["commit"]):
            problems.append((EXIT_OBSOLETE, f"{row['level']}: {files[-1]} obsoleta (commit {ev['commit']})"))
    problems += decision_problems(change)
    for _, text in problems:
        typer.echo("BLOQUEADO: " + text)
    raise typer.Exit(min((c for c, _ in problems), default=EXIT_OK))

def decision_problems(change: str):
    p = change_dir(change) / "decision.md"
    if not p.exists():
        return [(EXIT_DECISION, "decision.md no existe")]
    text = p.read_text()
    who = re.search(r"\*\*Responsable:\*\*\s*(.+)", text)
    what = re.search(r"\*\*Decisi[oó]n:\*\*\s*(accept|reject|promote|discard)\b", text)
    if not (who and who.group(1).strip() and "<" not in who.group(1)) or not what:
        return [(EXIT_DECISION, "decision.md sin campos Decision/Responsable rellenados")]
    return []                                                # solo existencia y forma, no contenido

if __name__ == "__main__":
    app()
