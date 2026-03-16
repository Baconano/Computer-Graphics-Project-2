# CSE4303 Project 2 — Half‑Edge Mesh Editing (Python)

**Goal**: Build a half‑edge mesh, implement **edge flip**, **edge split**, and **Loop subdivision**.

## Quick Start
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest
python src/mesh_demo.py data/cube.obj --op flip --edge 0
```

## What to Implement
Open `src/halfedge.py` and complete:
- `HEMesh.from_triangles` (starter provided but review invariants)
- `edge_flip(he)`
- `edge_split(he)`
- `loop_subdivide()`

**Tip**: Sketch the half‑edge pointers before coding rewires.