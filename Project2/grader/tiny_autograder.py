from src.halfedge import HEMesh
import numpy as np

V = np.array([[0,0,0],[1,0,0],[1,1,0],[0,1,0]], float)
F = np.array([[0,1,2],[0,2,3]])
m = HEMesh.from_triangles(V,F)
try:
    ok = m.edge_flip(m.faces[0].he)
    print("P2 tiny autograder: ", "PASS" if ok else "CHECK (non-flipped)")
except NotImplementedError as e:
    print("P2 tiny autograder: NOT READY —", e)