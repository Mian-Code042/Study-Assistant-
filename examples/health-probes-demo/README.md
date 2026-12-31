# FastAPI health probes: dependency-aware readiness

A small, AI-assisted learning example prepared for the Study Assistant repository. It is **standalone** and does not modify or deploy the actual RAG service. The vector index is simulated; no API key, network service or paid cloud account is required.

## Why separate the endpoints?

| Endpoint | Healthy | Simulated index unavailable | Purpose |
| --- | --- | --- | --- |
| `GET /live` | 200 | 200 | The API can respond |
| `GET /ready` | 200 | 503 | The API is ready to serve dependent requests |

A correctly configured Kubernetes readiness probe removes an unready Pod from normal service traffic; repeated liveness failures can cause container restarts. Readiness failure alone should not trigger a liveness restart.

## Run locally

From this example directory:

```bash
python -m venv .venv
# Activate the virtual environment first (see commands below).
python -m pip install -r requirements.txt
uvicorn health_probe_app:app --host 127.0.0.1 --port 8000
```

Activate the virtual environment after creating it: `source .venv/bin/activate` on macOS/Linux, or `.venv\Scripts\Activate.ps1` in PowerShell (before installing dependencies). Open http://127.0.0.1:8000/docs.

Stop the server and set `DEMO_VECTOR_INDEX_READY=false` in your shell to simulate an unavailable index before starting again (PowerShell: `$env:DEMO_VECTOR_INDEX_READY = "false"`; Bash: `export DEMO_VECTOR_INDEX_READY=false`). Check both endpoints again.

## Automated tests

```bash
python -m unittest discover -v
```

Four tests cover liveness during dependency downtime, readiness success, readiness failure, and avoiding leakage of internal exception details. These tests exercise an in-process FastAPI app; they do not test real Kubernetes deployment or an actual vector store. Tested locally with Python 3.12.16 and the direct package versions listed in requirements.txt. The test environment emitted a non-failing Starlette deprecation warning for its httpx TestClient integration.

## Production considerations

Use bounded, reliable dependency checks and appropriate probe timeouts. Keep liveness independent of transient downstream failures; do not expose sensitive internal metadata. Select readiness dependencies carefully and configure probes for the actual application's startup behavior.

## Resources

- [Kubernetes: liveness, readiness and startup probes](https://kubernetes.io/docs/concepts/workloads/pods/probes/)
- [FastAPI: testing](https://fastapi.tiangolo.com/tutorial/testing/)

This example was prepared with AI assistance for learning and review, not presented as evidence of a production deployment.
