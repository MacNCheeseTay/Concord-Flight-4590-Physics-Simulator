# Concord-Flight-4590-Physics-Simulator
physics engine + visualization of Air France Flight 4590 which crashed


Your own 2D (longitudinal) flight physics engine in Python for Concorde's
takeoff and climb. Goals:

1. Reproduce Air France 4590 (F-BTSC, 25 July 2000) using BEA data.
2. Sweep "fire out at time T" to find the latest T at which the aircraft
   could still have climbed away (under your stated assumptions).

The physics in `engine/` is yours to write so you can explain every line.
The fire is drawn for visuals only; it is not simulated.

## Setup (day 1)

```bash
cd Concord-Flight-4590-Physics-Simulator
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python examples/day01_falling_euler.py
pytest
```

`pytest` should show 2 passed, 4 skipped.

## Layout

```
data/        sourced specs, crash conditions, timeline, FDR extracts, estimates
  sources.md every source_id with a link; read this first
engine/      the engine: state, atmosphere, aero, propulsion, forces,
             integrators, events, simulate (stubs with TODOs)
examples/    day01_falling_euler.py (the only worked example)
notebooks/   your derivations and experiments
plots/       generated figures
tests/       pytest checks; unskip them as you go
```

## Data rules

- Every number in `data/` has a `source_id` (see `data/sources.md`).
- `status = published` means it is in a cited document.
- `status = ESTIMATE` means you derived it. Write down how, and say so in
  the write-up.
- FDR clock times are derived from the BEA's generated times (see sources.md).

## Plan

A day-by-day plan (about 1 hour a day from Mon 21 Dec 2026) is in the
Claude Doc "Concorde AF4590 sim: daily build plan".
