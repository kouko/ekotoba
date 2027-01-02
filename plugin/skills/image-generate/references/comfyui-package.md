# ComfyUI portable package

A package is a folder the user runs on their own machine:

| File | Contents |
|---|---|
| manifest.json | Nodes (repo, commit), models (filename, source, hash, license), capability declaration, parameter map |
| workflow-ui.json | UI-format workflow for inspection and editing |
| workflow-api.json | API-format workflow for programmatic submission |
| run.py | Submits API JSON, polls history, downloads outputs, writes sidecars |
| README.md | Setup, model placement, how to run, expected outputs |

Rules:

- Model files never ship in the package; manifest names them with source,
  hash and license so the user fetches the exact files.
- Parameter injection addresses nodes by title, never numeric id; titles in
  the workflow and keys in the manifest parameter map must match.
- run.py posts to the local ComfyUI server, reads prompt_id, polls history,
  saves outputs beside sidecars. The local server has no authentication;
  README states it must not be exposed beyond the machine.
- Manifest check before delivery: every model entry has source/hash/license,
  every parameter-map title exists in workflow-api.json, capability
  declaration present. A failed check means the package is not delivered.
