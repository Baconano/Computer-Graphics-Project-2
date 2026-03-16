import argparse, sys
import numpy as np
from src.halfedge import HEMesh


def load_obj(path):
    V=[]; F=[]
    for line in open(path):
        if line.startswith('v '):
            _,x,y,z = line.split()
            V.append([float(x),float(y),float(z)])
        elif line.startswith('f '):
            parts = line.split()
            idx = [int(p.split('/')[0])-1 for p in parts[1:4]]
            F.append(idx)
    return np.array(V,float), np.array(F,int)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('obj', type=str)
    ap.add_argument('--op', choices=['flip','split','subdivide'], required=True)
    ap.add_argument('--edge', type=int, default=0)
    args = ap.parse_args()

    V,F = load_obj(args.obj)
    m = HEMesh.from_triangles(V,F)

    if args.op == 'flip':
        he = m.halfedges[args.edge]
        m.edge_flip(he)
        print('Flipped edge', args.edge)
    elif args.op == 'split':
        he = m.halfedges[args.edge]
        v = m.edge_split(he)
        print('Split edge', args.edge, 'new vertex at', v.pos)
    else:
        m.loop_subdivide()
        print('Applied Loop subdivision')

if __name__ == '__main__':
    main()