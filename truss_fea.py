import numpy as np

class TrussFEA:
    def __init__(self):
        self.nodes = {}      # node_id: (x, y)
        self.elements = []   # (node_i, node_j, E, A)
        self.loads = {}      # node_id: (Fx, Fy)
        self.fixed = []      # [(node_id, 'x' or 'y')]
    def add_node(self, node_id, x, y):
        self.nodes[node_id] = (x, y)

    def add_element(self, n1, n2, E, A):
        self.elements.append((n1, n2, E, A))

    def add_load(self, node_id, Fx=0.0, Fy=0.0):
        self.loads[node_id] = (Fx, Fy)

    def fix_node(self, node_id, direction):
        self.fixed.append((node_id, direction))
    def element_stiffness(self, n1, n2, E, A):
        x1, y1 = self.nodes[n1]
        x2, y2 = self.nodes[n2]

        L = np.sqrt((x2-x1)**2 + (y2-y1)**2)
        c = (x2-x1)/L
        s = (y2-y1)/L

        k = (E*A/L) * np.array([
            [ c*c,  c*s, -c*c, -c*s],
            [ c*s,  s*s, -c*s, -s*s],
            [-c*c, -c*s,  c*c,  c*s],
            [-c*s, -s*s,  c*s,  s*s]
        ])
        return k
    def assemble(self):
        dof = 2 * len(self.nodes)
        K = np.zeros((dof, dof))
        F = np.zeros(dof)

        node_map = {nid: i for i, nid in enumerate(self.nodes)}

        for (n1, n2, E, A) in self.elements:
            k = self.element_stiffness(n1, n2, E, A)
            i = node_map[n1]
            j = node_map[n2]
            idx = [2*i, 2*i+1, 2*j, 2*j+1]

            for a in range(4):
                for b in range(4):
                    K[idx[a], idx[b]] += k[a, b]

        for nid, (Fx, Fy) in self.loads.items():
            i = node_map[nid]
            F[2*i] += Fx
            F[2*i+1] += Fy

        return K, F, node_map

    def solve(self):
        K, F, node_map = self.assemble()

        fixed_dofs = []
        for nid, d in self.fixed:
            i = node_map[nid]
            fixed_dofs.append(2*i if d == 'x' else 2*i+1)

        free = np.delete(np.arange(len(F)), fixed_dofs)

        K_ff = K[np.ix_(free, free)]
        F_f = F[free]

        U = np.zeros(len(F))
        U[free] = np.linalg.solve(K_ff, F_f)

        return U

