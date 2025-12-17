from truss_fea import TrussFEA

def simple_truss():
    truss = TrussFEA()

    truss.add_node(1, 0, 0)
    truss.add_node(2, 1, 0)
    truss.add_node(3, 0.5, 1)

    E = 210e9
    A = 0.01

    truss.add_element(1, 2, E, A)
    truss.add_element(1, 3, E, A)
    truss.add_element(2, 3, E, A)

    truss.fix_node(1, 'x')
    truss.fix_node(1, 'y')
    truss.fix_node(2, 'y')

    truss.add_load(3, Fy=-10000)

    U = truss.solve()
    print("Displacements:", U)

if __name__ == "__main__":
    simple_truss()
