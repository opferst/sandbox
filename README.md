# Long/Short Market-Neutral Equity System (Learning Mode)

Distributed learning-mode trading platform with Control Plane API, worker agents, backtest/paper simulation, level-1 tuning, Form 4 insider features, and monitoring UI.

## Safety defaults
- Simulation and paper modes only (no live trading path).
- Deterministic risk gate + global kill-switch.
- Public-data-only design with point-in-time timestamps (`data_available_ts`, Form 4 filing-date alignment).

## Quick start
1. `make up`
2. `make seed`
3. `make demo`
4. Open UI at `http://localhost:3000` and API docs at `http://localhost:8000/docs`.

## Repo layout
See directories under `core/`, `services/`, `ui/`, `docs/`, `infra/`, `scripts/`.
