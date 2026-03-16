import numpy as np

class HEVertex:
    __slots__ = ("pos","he")
    def __init__(self, pos):
        self.pos = np.array(pos, dtype=float)
        self.he = None  # one outgoing half-edge

class HEHalfEdge:
    __slots__ = ("vert","twin","nxt","face")
    def __init__(self):
        self.vert = None  # head vertex (HEVertex)
        self.twin = None  # opposite HEHalfEdge
        self.nxt = None   # next HEHalfEdge around face
        self.face = None  # incident HEFace

class HEFace:
    __slots__ = ("he",)
    def __init__(self):
        self.he = None    # one boundary HEHalfEdge

class HEMesh:
    def __init__(self):
        self.verts = []
        self.halfedges = []
        self.faces = []

    @classmethod
    def from_triangles(cls, V, F):
        """Build a manifold half-edge structure from vertices V (Nx3) and faces F (Mx3).
        TODO: Review/complete this method as needed for your implementation.
        """
        mesh = cls()
        verts = [HEVertex(p) for p in V]
        mesh.verts = verts
        edge_map = {}
        for f in F:
            he0, he1, he2 = HEHalfEdge(), HEHalfEdge(), HEHalfEdge()
            face = HEFace(); face.he = he0
            mesh.faces.append(face)
            he0.nxt, he1.nxt, he2.nxt = he1, he2, he0
            for he in (he0, he1, he2):
                he.face = face
                mesh.halfedges.append(he)
            a,b,c = int(f[0]), int(f[1]), int(f[2])
            he0.vert = verts[b]; he1.vert = verts[c]; he2.vert = verts[a]
            if verts[b].he is None: verts[b].he = he0
            if verts[c].he is None: verts[c].he = he1
            if verts[a].he is None: verts[a].he = he2
            edge_map[(a,b)] = he0
            edge_map[(b,c)] = he1
            edge_map[(c,a)] = he2
        # twins
        for (i,j), he in list(edge_map.items()):
            if (j,i) in edge_map:
                he.twin = edge_map[(j,i)]
                edge_map[(j,i)].twin = he
        return mesh

    # --------- REQUIRED ---------
    def edge_flip(self, he: HEHalfEdge) -> bool:
        """Flip the diagonal of a convex quad (two faces). Update all pointers.
        Return True on success, False if non-flippable.
        """
        #Checks, cannot flip boundary edges
        if he.twin is None or he.face is None or he.twin.face is None:
             # try the next edges in the triangle
            for candidate in [he.nxt, he.nxt.nxt]:
                if candidate.twin is not None and candidate.face is not None and candidate.twin.face is not None:
                    he = candidate
                    break
        else:
            return False
        

        #Triangle 1: he , b c
        #Triangle 2: t, e, f (t is he.twin)
        h0 = he
        h1 = h0.nxt
        h2 = h1.nxt

        t0 = he.twin
        t1 = t0.nxt
        t2 = t1.nxt


        # Collects the 4 vertices


        v0 = h0.vert #Head of h0
        v1 = t0.vert #Head of t0
        v2 = h1.vert #Opposite v1 in f0
        v3 = t1.vert #Opposite in v0 in f1


        # Checks the vertices pointed to the edge we are flipping, move them to an edge that stays
        if v0.he == h0: 
            v0.he = t1
        if v1.he == t0:
            v1.he = h1

        #Reassign pointers

        h0.vert = v2
        t0.vert = v3

        # Reassigns 'nxt' pointers to form ther two new triangles
        # New Face 0: (h0 -> h2 -> t1)
        h0.nxt = h2
        h2.nxt = t1
        t1.nxt = h0

        #New Face 1: (t0 -> t2 -> h1)
        t0.nxt = t2
        t2.nxt = h1
        h1.nxt = t0

        #Reassign Face pointers for all 6 edges
        f0 = h0.face
        f1 = t0.face 


        for e in (h0,h2,t1):
            e.face = f0
        for e in (t0,t2,h1):
            e.face = f1

        # ensures faces point to a valid edge in their loop
        f0.he = h0
        f1.he = t0

        return True
    
        #raise NotImplementedError("edge_flip: implement me")

    # --------- REQUIRED ---------
    def edge_split(self, he: HEHalfEdge):
        """Split an edge by inserting a vertex and creating two faces per original face.
        Return the inserted HEVertex.
        """
        if he.twin is None:
            return None
        
        #Collect halfedges
        h0 = he
        h1 = h0.nxt
        h2 = h1.nxt

        t0 = h0.twin
        t1 = t0.nxt
        t2 = t1.nxt

        #Collect Vertices
        v0 = h0.vert
        v1 = t0.vert
        v2 = h1.vert
        v3 = t1.vert

        # Create Midpoint vertex
        new_pos = (v0.pos + v1.pos) / 2.0

        vm = HEVertex(new_pos)
        self.verts.append(vm)

        #Create new halfedges
        e0 = HEHalfEdge()
        e1 = HEHalfEdge()
        e2 = HEHalfEdge()
        e3 = HEHalfEdge()
        e4 = HEHalfEdge()
        e5 = HEHalfEdge()

        self.halfedges.extend([e0,e1,e2,e3,e4,e5])

        #Create new faces

        f_new0 = HEFace()
        f_new1 = HEFace()

        self.faces.extend([f_new0,f_new1])
        #Reassign existing edge to end at midpoint

        h0.vert = vm
        t0.vert = vm
        
        #Assign vertices to new edges
        e0.vert = v0
        e1.vert = v2
        e2.vert = vm
        e3.vert = v1
        e4.vert = v3
        e5.vert = vm

        #Face references
        f0 = h0.face
        f1 = t0.face

        #First Triangle Split
        h0.nxt = e2
        e2.nxt = h2
        h2.nxt = h0

        e0.nxt = h1
        h1.nxt = e1
        e1.nxt = e0

        #Second Triangle Split
        t0.nxt = e5
        e5.nxt = t2
        t2.nxt = t0

        e3.nxt = t1
        t1.nxt = e4
        e4.nxt = e3

        #Assign faces
        for e in (h0,e2,h2):
            e.face = f0
        for e in (e0,h1,e1):
            e.face = f_new0
        for e in (t0,e5,t2):
            e.face = f1
        for e in (e3,t1,e4):
            e.face = f_new1
        
        f0.he = h0
        f1.he = t0
        f_new0.he = e0
        f_new1.he = e3

        #Set twins
        h0.twin = e3
        e3.twin = h0

        t0.twin = e0
        e0.twin = t0
        #Internal face cuts are twins

        h1.twin = e2
        e2.twin = h1

        t1.twin = e5
        e5.twin = t1



        #Set midpoint outgoing edge

        vm.he = h0
        v0.he = h2 if h2.vert != v0 else h1 
        v1.he = t2 if t2.vert != v1 else t1

        return vm

        #raise NotImplementedError("edge_split: implement me")

    # --------- REQUIRED ---------
    def loop_subdivide(self):
        """One iteration of Loop subdivision. Update vertex positions and connectivity."""
        new_positions = {}
        edge_positions = {}

        for v in self.verts:
            neighbors = []
            curr = v.he
            start = curr

            while True:
                neighbors.append(curr.twin.vert.pos)
                curr = curr.twin.nxt
                if curr == start:
                    break
            n = len(neighbors)
            beta = (1/n) * (0.625 - (0.375 + 0.25*np.cos(2*np.pi/n))**2)

            new_positions[v] = (1 - n*beta)*v.pos + beta*np.sum(neighbors, axis=0)

        processed = set()

        for he in self.halfedges:
            if he.twin is None:
                continue
            if he in processed:
                continue
            processed.add(he)
            processed.add(he.twin)

            A = he.vert.pos
            B = he.twin.vert.pos
            C = he.nxt.vert.pos
            D = he.twin.nxt.vert.pos

            pos = 0.375*(A+B) +0.125*(C+D)

            edge_positions[he] = pos
            edge_positions[he.twin] = pos

        original_edges = list(self.halfedges)
        new_vertices = set()

        for he in original_edges:

            if he.twin is None:
                continue
            if id(he) > id(he.twin):
                continue
            vm = self.edge_split(he)

            if vm is not None:
                vm.pos = edge_positions.get(he, edge_positions.get(he.twin))
                new_vertices.add(vm)

        for he in list(self.halfedges):
            if he.twin is None:
                continue
            if id(he) > id(he.twin):
                continue

            vA = he.vert
            vB = he.twin.vert

            if (vA in new_vertices) != (vB in new_vertices):
                    self.edge_flip(he)
        for v in new_positions:
            v.pos = new_positions[v]
            
        #raise NotImplementedError("loop_subdivide: implement me")