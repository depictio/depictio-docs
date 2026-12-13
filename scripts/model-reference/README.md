# YAML key reference

The key tables on the docs pages (advanced visualizations, components, report layer, branding) are generated from the Depictio pydantic models, in two steps, so the docs build never imports depictio. Same pattern as the [CLI reference](../cli-reference/README.md).

| File | Role |
| --- | --- |
| `dump.py` | Runs where depictio is installed. Writes `docs/_model-reference/model-reference.json`: per model, every field with its readable type, default and description (the `description=` of the field, else the `#` comment above it), and the models it nests. |
| `render.py` | Standard library only. Turns the JSON into the snippets under `docs/_model-reference/` (`advanced-viz.md`, `components/*.md`, `report/*.md`, `branding*.md`); the same JSON always gives the same bytes. Pages pull them in with pymdownx.snippets, and the folder is excluded from the build in `mkdocs.yml`. |

Both scripts exit non-zero when the result looks wrong (too few models or fields, a missing viz kind).

## Automatically, on each release

`.github/workflows/update-on-release.yaml` runs `dump.py` inside the released `depictio-api` image, renders the snippets on the runner and adds `docs/_model-reference/` to the docs-update PR.

## By hand

```bash
# 1. Dump, inside the released image. On macOS the mounted /out is not writable
#    from the container, so go through stdout.
docker run --rm -v "$PWD/scripts/model-reference:/model-reference:ro" \
  ghcr.io/depictio/depictio-api:1.24.14 \
  sh -c 'python /model-reference/dump.py -o /tmp/m.json >&2 && cat /tmp/m.json' \
  > docs/_model-reference/model-reference.json

# 2. Render
python3 scripts/model-reference/render.py
```

Never edit the snippets: the `check-model-reference` pre-commit hook (`render.py --check`) fails when one differs from the render of the committed JSON. To change a description, change the model's `description=` in depictio; to change the layout, change `render.py` and render again.
