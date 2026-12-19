# ILUSTRATIVO Y SIN EJECUTAR (boceto). Ruta: tools/ezio-cli/ezio/schema_mapping.py
# Fragmento de UC-06: mapeo workflow -> esquema y --origin. En E0 ambos workflows usaban spec-driven.
import typer

WORKFLOW_SCHEMA = {
    "product": "ezio-product",
    "prototype": "ezio-prototype",
}


def schema_for(workflow: str) -> str:
    if workflow not in WORKFLOW_SCHEMA:
        raise typer.BadParameter("workflow debe ser prototype o product")
    return WORKFLOW_SCHEMA[workflow]


def validate_origin(origin: str | None, workflow: str) -> None:
    """--origin solo tiene sentido en product. La comprobacion del Prototype
    archivado (decision promote) es solo una OBSERVACION en UC-08, no se implementa."""
    if origin and workflow != "product":
        raise typer.BadParameter("--origin solo se admite con --workflow product")


# En `change start`:
#   schema = schema_for(workflow)
#   run(["openspec", "new", "change", name, "--schema", schema, "--goal", goal])
#   metadata x-ezio: workflow, branch, base_revision y, si procede, origin
#
# En `change check`: leer `schema` del .openspec.yaml y exigir
#   schema == schema_for(x-ezio.workflow); si no, error "Change creado con el esquema equivocado".
#
# Tests nuevos (pytest, repo temporal): product -> ezio-product; prototype -> ezio-prototype;
# --origin con prototype falla; --origin se guarda en x-ezio.origin; check detecta spec-driven
# en un Change product; check detecta esquema product en un Change prototype.
