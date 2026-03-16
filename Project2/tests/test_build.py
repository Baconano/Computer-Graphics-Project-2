import numpy as np
from src.halfedge import HEMesh

def test_build_basic():
    V = np.array([[-1,-1,0],[1,-1,0],[1,1,0],[-1,1,0]], float)
    F = np.array([[0,1,2],[0,2,3]])
    m = HEMesh.from_triangles(V,F)
    assert len(m.verts) == 4
    assert len(m.faces) == 2
    assert len(m.halfedges) == 6