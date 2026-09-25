Epoch is a music generator that uses the celestial mappings of a specific location, date, and time.

## Setup

Prerequisites: Git, uv

    git clone <repo-url>
    cd epoch/backend
    uv sync

## Run

Start the dev server (from `backend/`):

    uv run python -m uvicorn app.main:app --reload

Then open http://127.0.0.1:8000/health

Run the tests (from `backend/`):

    uv run python -m pytest

Note: the `python -m` form is required on Windows, where Smart App Control blocks the unsigned launcher shims in `.venv\Scripts\`.

## Ephemeris data

Planetary positions come from a JPL ephemeris kernel (DE440s, ~32 MB, covering 1849-2150). It downloads automatically on first run into `data/ephemeris/` and is deliberately **not** committed because I don't want binary kernels in git. 

To fetch it, run the astronomy spike (from `backend/`):

    uv run python -m astronomy.spike

## Layout

    backend/     Python project (uv)
      app/         FastAPI application (later)
      astronomy/   ephemeris + celestial calculations
      music/       generative music engine
      export/      audio/score rendering
      tests/
    frontend/    web UI (populated at M7)
    mappings/    celestial-to-music mapping configs
    data/
      ephemeris/   SPICE kernels (*.bsp/*.bpc, gitignored — fetched locally)
    docs/
      decisions/   architecture decision records
