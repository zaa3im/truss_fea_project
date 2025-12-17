# Truss Finite Element Analysis in Python

This project implements a **2D truss Finite Element Analysis (FEA)** solver using Python.
It allows the user to define truss geometry, material properties, boundary conditions, and loads,
then computes nodal displacements using classical structural mechanics and FEM theory.

---

## Features
- 2D truss finite element formulation
- Global stiffness matrix assembly
- Multiple truss elements and nodes
- Boundary condition (supports) handling
- Nodal load application
- Displacement solution
- Optional graphical user interface (GUI) with geometry visualization

---

## Mechanical Theory Background

### Truss assumptions
- Elements carry **only axial forces** (tension or compression)
- Joints are ideal **pin connections**
- Linear elastic material behavior (Hooke’s law)
- Small deformations

---

### Degrees of Freedom (DOF)

In a 2D truss, each node has two degrees of freedom:
- Horizontal displacement: \( u_x \)
- Vertical displacement: \( u_y \)

For \( N \) nodes:

\[
\text{Total DOF} = 2N
\]

---

### Global displacement vector

The global displacement vector is ordered as:

\[
\mathbf{U} =
\begin{bmatrix}
u_{1x} \\
u_{1y} \\
u_{2x} \\
u_{2y} \\
\vdots \\
u_{Nx} \\
u_{Ny}
\end{bmatrix}
\]

---

### Element stiffness matrix

For a truss element with:
- Length \( L \)
- Cross-sectional area \( A \)
- Young’s modulus \( E \)
- Direction cosines \( c = \cos\theta \), \( s = \sin\theta \)

The element stiffness matrix in global coordinates is:

\[
\mathbf{k}_e = \frac{EA}{L}
\begin{bmatrix}
 c^2 & cs & -c^2 & -cs \\
 cs & s^2 & -cs & -s^2 \\
 -c^2 & -cs & c^2 & cs \\
 -cs & -s^2 & cs & s^2
\end{bmatrix}
\]

---

### Global equilibrium equation

After assembling all element matrices and applying boundary conditions:

\[
\boxed{\mathbf{K}\mathbf{U} = \mathbf{F}}
\]

Where:
- \( \mathbf{K} \) = global stiffness matrix
- \( \mathbf{U} \) = global displacement vector
- \( \mathbf{F} \) = global force vector

Solving this system yields the nodal displacements.

---

## How to Use (Example)

### 1. Define nodes
Each node is defined by an ID and coordinates:

| Node | x | y |
|----|----|----|
| 1 | 0.0 | 0.0 |
| 2 | 1.0 | 0.0 |
| 3 | 0.5 | 1.0 |

---

### 2. Define elements
Each element connects two nodes and has material properties:

- Young’s modulus: \( E = 210 \times 10^9 \, \text{Pa} \)
- Area: \( A = 0.01 \, \text{m}^2 \)

| Element | Node i | Node j |
|----|----|----|
| 1 | 1 | 2 |
| 2 | 1 | 3 |
| 3 | 2 | 3 |

---

### 3. Apply boundary conditions
- Node 1: fixed in x and y (pinned support)
- Node 2: fixed in y (roller support)

---

### 4. Apply loads
- Node 3: vertical load \( F_y = -10\,000 \, \text{N} \)

---

### 5. Run the solver

```bash
python main.py
