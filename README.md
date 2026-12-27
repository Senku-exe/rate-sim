# rate-sim

[![CI](https://github.com/Senku-exe/rate-sim/actions/workflows/ci.yml/badge.svg)](https://github.com/Senku-exe/rate-sim/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-38bdf8?style=flat-square)](LICENSE)
[![Zero Dependency](https://img.shields.io/badge/Dependencies-Zero-34d399?style=flat-square)](pyproject.toml)

Discrete-event rate-limiter simulator comparing Token Bucket, Leaky Bucket, and Sliding Window under bursty traffic.

Part of the [**Senku.exe**](https://github.com/Senku-exe) open-source scientific & agentic software engineering lab.

## Features

- Simulates **Token Bucket**, **Leaky Bucket**, and **Sliding-Window Log** limiters on identical request timestamp traces.
- Reports allowed count, dropped count, drop rate, and max burst throughput for fair side-by-side comparison.
- Generates deterministic bursty traffic traces for repeatable API resilience testing in CI.

## Quick Start

```bash
git clone https://github.com/Senku-exe/rate-sim.git
cd rate-sim
PYTHONPATH=src python -m rate_sim --help
```

### Example

```bash
PYTHONPATH=src python -m rate_sim compare --rate 10 --burst 5 --requests 50
```

## Run Tests

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

## License

MIT License — see [LICENSE](LICENSE).
