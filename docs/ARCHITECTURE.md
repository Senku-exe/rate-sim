# Architecture — `rate-sim`

> Discrete-event rate-limiter simulator comparing Token Bucket, Leaky Bucket, and Sliding Window under bursty traffic.

## Package Layout

- `src/rate_sim/` — Zero-dependency core implementation and CLI entry point (`rate-sim`).
- `tests/` — Standard-library `unittest` suite covering core logic and edge cases.
- `.github/workflows/ci.yml` — SHA-pinned Python 3.10–3.14 test matrix.
- `.github/workflows/security.yml` — AST security, secret scan, workflow policy & CycloneDX 1.5 SBOM.

## Design Invariants

1. **Zero Runtime Dependencies:** Uses only the Python standard library for auditable, fast CI execution.
2. **Determinism:** Identical inputs yield reproducible outputs across platforms and Python versions.
3. **Security First:** Explicit least-privilege Actions, private disclosure, and tamper-evident provenance artifacts.
