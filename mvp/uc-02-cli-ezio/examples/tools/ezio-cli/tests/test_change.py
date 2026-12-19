# BOCETO ILUSTRATIVO sin ejecutar (UC-02). Ruta: tools/ezio-cli/tests/test_change.py
# Un test por caso listado en el plan. `repo` crea un repositorio Git temporal;
# se asume `openspec` disponible en PATH (o un doble que cree la carpeta del Change).
import subprocess

import pytest
import yaml
from typer.testing import CliRunner

from ezio.cli import app

runner = CliRunner()


@pytest.fixture
def repo(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    for cmd in (["git", "init", "-b", "main"], ["git", "config", "user.email", "t@t"],
                ["git", "config", "user.name", "t"], ["git", "commit", "--allow-empty", "-m", "init"]):
        subprocess.run(cmd, check=True, capture_output=True)
    subprocess.run(["openspec", "init"], check=True, capture_output=True)  # o un doble
    subprocess.run(["git", "add", "-A"], check=True)
    subprocess.run(["git", "commit", "-m", "openspec"], check=True, capture_output=True)
    return tmp_path


def start(name="demo", wf="product", *extra):
    return runner.invoke(app, ["change", "start", name, "--workflow", wf, *extra])


def test_start_ok_crea_rama_change_y_x_ezio(repo):
    r = start()
    assert r.exit_code == 0
    meta = yaml.safe_load((repo / "openspec/changes/demo/.openspec.yaml").read_text())
    assert meta["x-ezio"]["branch"] == "change/demo"
    assert meta["x-ezio"]["workflow"] == "product"
    assert meta["x-ezio"]["base_revision"]


def test_start_arbol_sucio(repo):
    (repo / "sucio.txt").write_text("x")
    r = start()
    assert r.exit_code != 0 and "árbol sucio" in r.output


def test_start_base_inexistente(repo):
    r = start("demo", "product", "--base", "no-existe")
    assert r.exit_code != 0 and "base" in r.output


def test_start_rama_ya_existente(repo):
    subprocess.run(["git", "branch", "change/demo"], check=True)
    r = start()
    assert r.exit_code != 0 and "ya existe" in r.output


def test_start_change_ya_existente(repo):
    (repo / "openspec/changes/demo").mkdir(parents=True)
    r = start()
    assert r.exit_code != 0 and "ya existe" in r.output


def test_start_workflow_invalido(repo):
    r = start("demo", "otro")
    assert r.exit_code != 0 and "workflow inválido" in r.output


def test_check_ok(repo):
    start()
    r = runner.invoke(app, ["change", "check", "demo"])
    assert r.exit_code == 0


def test_check_rama_equivocada(repo):
    start()
    subprocess.run(["git", "switch", "main"], check=True, capture_output=True)
    r = runner.invoke(app, ["change", "check", "demo"])
    assert r.exit_code != 0 and "rama actual" in r.output


def test_check_sin_base_registrada(repo):
    start()
    p = repo / "openspec/changes/demo/.openspec.yaml"
    meta = yaml.safe_load(p.read_text())
    meta["x-ezio"].pop("base_revision")
    p.write_text(yaml.safe_dump(meta))
    r = runner.invoke(app, ["change", "check", "demo"])
    assert r.exit_code != 0 and "base_revision" in r.output


def test_check_esquema_distinto_del_workflow(repo):
    start()
    p = repo / "openspec/changes/demo/.openspec.yaml"
    meta = yaml.safe_load(p.read_text())
    meta["schema"] = "otro-esquema"
    p.write_text(yaml.safe_dump(meta))
    r = runner.invoke(app, ["change", "check", "demo"])
    assert r.exit_code != 0 and "esquema" in r.output
