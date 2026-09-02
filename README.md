Epoch is a music generator that uses the celestial mappings of a specific location, date, and time.

## Setup

Prerequisites: Git, uv

    git clone <repo-url>
    cd epoch/backend
    uv sync

## Layout

    backend/     Python project (uv)
      app/         FastAPI application (later milestones)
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
