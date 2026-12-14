---
title: "All-in-one image"
icon: material/package-variant-closed
description: "One container with the whole single-user Depictio stack: reopen a pipeline's artifact with a single docker run or apptainer run."
---

# All-in-one image <small>(v1.20.0+)</small>

`ghcr.io/depictio/depictio-allinone` holds the whole single-user stack that
[`depictio local up`](local.md) runs: MongoDB, Redis, SeaweedFS, the API serving the viewer,
and the worker. Its only state is one mounted folder, a **depictio local home**, such as the
`<run>_depictio/` artifact the [Nextflow module](../workflows/nextflow/subworkflow.md#reopen-the-artifact)
publishes. No compose file, no install.

Use it to browse a pipeline's dashboards on your laptop or an HPC node. For a team or
production, use [Docker Compose](docker.md) or [Kubernetes](kubernetes.md).

## Run it

Take `<version>` from the module's `versions.yml`: MongoDB opens data of its own series,
never a newer one. Mount the artifact (`results/depictio/<run>_depictio/`) at `/data`.

=== "Docker"

    ```bash
    docker run --rm --name depictio -p 127.0.0.1:8058:8058 \
      -v "$PWD/results/depictio/<run>_depictio:/data" \
      ghcr.io/depictio/depictio-allinone:<version>
    # -> http://localhost:8058/dashboards
    ```

=== "Apptainer"

    ```bash
    apptainer build depictio-allinone.sif docker://ghcr.io/depictio/depictio-allinone:<version>
    apptainer run --containall --bind "$PWD/results/depictio/<run>_depictio:/data" \
      depictio-allinone.sif
    # on the node: http://127.0.0.1:8058/dashboards
    # from a laptop: ssh -L 8058:127.0.0.1:8058 <node>
    ```

!!! warning "Publish on 127.0.0.1"
    Single-user mode has no login: whoever reaches the port is admin. Keep `127.0.0.1:` in
    `-p`, as above.

An empty folder becomes a new home, so the same command also starts a fresh instance. A
folder that is neither empty nor a home is refused. Start-up takes 10 to 60 s, and the
service logs go to `/data/logs/`. The image is linux/amd64 and linux/arm64 (arm64 needs
ARMv8.2-A for MongoDB).

## Add data

Ingest into the running stack from inside the container; the CLI is in the image and
`--server local` reads the home's CLI config:

```bash
docker exec -it -u "$(id -u):$(id -g)" depictio \
  depictio ingest /results/... --server local   # mount the results at /results too
```

Any other command runs the same way, for instance
`docker run --rm ghcr.io/depictio/depictio-allinone:<version> depictio --help`.

## Stop it

Press Ctrl-C, or stop the container with a minute to spare:

```bash
docker stop -t 60 depictio
```

The worker and API stop first, MongoDB last, which takes about 6 s. Docker's default of 10 s
can cut a slow MongoDB shutdown short; its journal recovers on the next start, but `-t 60` avoids it.

## Settings

| Variable | Default | Effect |
|----------|---------|--------|
| `DEPICTIO_PORT` | `8058` (Docker), the previous or a free port (Apptainer) | API and viewer port inside the container |
| `DEPICTIO_PUBLISHED_PORT` | `DEPICTIO_PORT` | Only the port printed in the "Ready" URL, for `-p 9000:8058` |
| `DEPICTIO_BIND_HOST` | `0.0.0.0` (Docker), `127.0.0.1` (Apptainer) | API bind address. MongoDB, Redis and S3 always stay on loopback |
| `DEPICTIO_EXAMPLES` | `none` | `iris`, `penguins` or both, seeded on a new home only |
| `DEPICTIO_DATA_ROOTS` | unset | Comma-separated extra folders the web UI may read run folders from. Mount them |
| `DEPICTIO_ALLOW_ROOT` | unset | `1` keeps running as root instead of the owner of `/data` |

Apptainer passes them with `--env DEPICTIO_PORT=9058`. `DEPICTIO_TELEMETRY_ENABLED=false`
opts out of [telemetry](../features/telemetry.md), as for `local up`.
