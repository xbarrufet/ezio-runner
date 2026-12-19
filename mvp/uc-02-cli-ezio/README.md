# UC-02 · CLI mínima de Ezio para iniciar Changes

## Objetivo

Construir una capa fina de Ezio que seleccione el workflow correcto de OpenSpec (Prototype o Product), delegando en OpenSpec la estructura del Change. Dos comandos: `ezio change start` (prepara la carpeta y los metadatos `x-ezio`) y `ezio change check` (comprueba workflow, esquema y origen). Además se prueba como spike S7a una guardia `change.create.before` para el caso de que se invoque la skill de propuesta sin la CLI.

## Etapa y dependencias

- Etapa: **E0** (pieza M1).
- UCs previos: UC-01 (`config.yaml`, `AGENTS.md`).
- UCs posteriores: UC-03 (la CLI crea `create-minimal-world`), UC-04 (la usa y la comprueba en `apply.before`), UC-06 (mapeo `product`/`prototype` a esquemas propios y `--origin`; tests nuevos).

## Plan

- **Preparación:** UC-01 hecho; Python 3.12, `uv` y `openspec` en el PATH.
- **Decisiones:**
  - Código en `tools/ezio-cli/` (Typer, instalable con `uv tool install`); es el único código propio de E0. La CLI es la entrada determinista para elegir el workflow, no un gestor de versiones.
  - La CLI delega en `openspec new change <nombre> --schema <schema>`; no reimplementa la estructura de OpenSpec.
  - En E0 ambos workflows usan `spec-driven`; el esquema lo decide la CLI, no `config.yaml` (su `schema:` es único).
  - No hay gestión de versiones ni validación de specs; la CLI no acepta Changes.
  - Entrada por defecto siempre `ezio change start`; el hook es solo red de seguridad (S7a).
- **Spikes:** **S7a** (guardia del hook `change.create.before`, 3 ejecuciones en `suggest` y 3 en `auto`).
- **Riesgos:** que el agente ignore el hook (se asume: es complemento, no garantía); que `openspec new change` cambie de comportamiento entre versiones; que el bloque `lifecycle` no valide (formato inferido).

## Flujo

Implementación:
1. Crear `tools/ezio-cli/` (Python 3.12, Typer) con `ezio change start` y `ezio change check`.
2. Escribir tests `pytest` sobre directorios temporales: proyecto sin Git, Change ya existente, workflow inválido, workflow y esquema incompatibles, `origin` inexistente y metadatos ausentes.
3. Instalar en Pochili Runner y comprobar `ezio --version`.

`ezio change start <change-name> --workflow prototype|product [--origin <change>]`:
1. Comprobar que el destino es un directorio de proyecto válido.
2. Resolver el esquema: `prototype` → `ezio-prototype`, `product` → `ezio-product` (o los esquemas equivalentes de E0).
3. Crear `openspec/changes/<change-name>/` con `openspec new change --schema <schema>`.
4. Registrar `workflow`, `schema` y, si existe, `origin` en `.openspec.yaml` bajo `x-ezio`.
6. Dejar el Change listo para que la skill redacte `proposal.md` y demás artefactos.
7. Comprobar con `ezio change check <change-name>`: Change existente, workflow válido, esquema coherente y `origin` válido cuando se declara.

Regla de workflow: Prototype y Product tienen esquemas distintos; un Prototype promovido crea un Product separado mediante `x-ezio.origin`; la decisión humana sigue siendo necesaria para aceptar, promover o descartar.

Spike S7a:
1. Configurar en `config.yaml` una acción `change.create.before`: si el Change no nació con la CLI, detenerse y ejecutar `ezio change start` con el workflow elegido.
2. Invocar la skill de propuesta sin la CLI: 3 veces en `suggest` y 3 en `auto`.
3. Anotar si el agente se detiene y redirige, crea el Change con el esquema por defecto o ignora el hook.
4. Comprobar que `ezio change check` detecta los casos en que el hook falló (sin `x-ezio`, workflow ausente o esquema distinto).

Flujo alternativo: si el hook no es fiable, se descarta y `ezio change check` en `apply.before` queda como único control.

## Artefactos

| Artefacto | Ruta en el repositorio del juego | Quién lo crea | Ejemplo en `examples/` |
| --- | --- | --- | --- |
| Proyecto de la CLI | `tools/ezio-cli/pyproject.toml` | Persona / agente | `examples/tools/ezio-cli/pyproject.toml` |
| Código de la CLI | `tools/ezio-cli/src/ezio/cli.py` | Persona / agente | `examples/tools/ezio-cli/src/ezio/cli.py` |
| Tests de la CLI | `tools/ezio-cli/tests/test_change.py` | Persona / agente | `examples/tools/ezio-cli/tests/test_change.py` |
| Carpeta del Change | `openspec/changes/smoke-test/` | CLI de Ezio (vía `openspec new change`) | `examples/openspec/changes/smoke-test/.openspec.yaml` |
| Metadatos `x-ezio` | `openspec/changes/smoke-test/.openspec.yaml` | CLI de Ezio | ídem |
| Hook de guardia S7a (inferido) | `openspec/config.yaml` (bloque `lifecycle`) | Persona | `examples/openspec/config.lifecycle.yaml` |
| Informe del spike S7a | `spikes/s7a/informe-S7a.md` | Persona | `examples/spikes/s7a/informe-S7a.md` |

## Hecho cuando

Los tests pasan; el Change de humo `smoke-test` crea la carpeta con el esquema correcto; `ezio change check` detecta el workflow, el esquema y los casos incorrectos; la skill de desarrollo puede continuar; y S7a tiene resultado escrito.

## Qué se anota / observa

- Resultado de los tests y de `ezio --version` tras instalar.
- S7a: tabla de 6 ejecuciones (modo, resultado, workflow, `x-ezio`, veredicto de `check`), separando soporte de la herramienta de obediencia del agente.
- Si `openspec validate` acepta el bloque `lifecycle` y si la skill lo lee.
- Si `openspec new change` deja `.openspec.yaml` en el formato esperado y si `validate` avisa de `x-ezio`.
- Dónde falla la skill cuando continúa un Change ya existente.

## Notas

- El bloque `lifecycle` es **inferido** de los tipos de OpenSpec: validar con `openspec validate`.
- Los ejemplos de CLI, tests y sesión son **bocetos sin ejecutar**; la salida de la sesión está inventada.
- El plan dice «Código en este repositorio, en `tools/ezio-cli/`» y también «Instalar en Pochili Runner»: es ambiguo dónde vive el código (repositorio de Ezio o del juego). Los ejemplos lo colocan en `tools/ezio-cli/` del repositorio indicado en el plan e instalan la herramienta con `uv tool install` en el juego.
- El Change `smoke-test` se descarta después del piloto; mientras tanto sirve para comprobar que la skill continúa sobre el Change creado con el workflow correcto.
- El flujo dice crear el Change «con el schema configurado» y el plan fija que el esquema lo decide la CLI por workflow, no `config.yaml`; se sigue lo segundo.
- Si `openspec new change` falla, la CLI no debe dejar un Change parcial: debe devolver el error y limpiar los ficheros que haya creado.
- `created` en `.openspec.yaml`: se asume que OpenSpec lo escribe; el boceto solo lo añade si falta.
