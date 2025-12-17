import tkinter as tk
from tkinter import messagebox
from truss_fea import TrussFEA

class TrussFEAGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("2D Truss FEA Solver")

        self.truss = TrussFEA()
        self.canvas_scale = 100
        self.canvas_offset = 50

        self.build_ui()

    def build_ui(self):
        # Title
        tk.Label(self.root, text="2D Truss Finite Element Analysis", font=("Arial", 14, "bold")).pack(pady=10)

        # -------- Node input --------
        frame_node = tk.LabelFrame(self.root, text="Add Node")
        frame_node.pack(fill="x", padx=10, pady=5)

        self.node_id = tk.Entry(frame_node, width=5)
        self.node_x = tk.Entry(frame_node, width=10)
        self.node_y = tk.Entry(frame_node, width=10)

        tk.Label(frame_node, text="ID").pack(side="left")
        self.node_id.pack(side="left")
        tk.Label(frame_node, text="x").pack(side="left")
        self.node_x.pack(side="left")
        tk.Label(frame_node, text="y").pack(side="left")
        self.node_y.pack(side="left")

        tk.Button(frame_node, text="Add", command=self.add_node).pack(side="left", padx=5)

        # -------- Element input --------
        frame_elem = tk.LabelFrame(self.root, text="Add Element")
        frame_elem.pack(fill="x", padx=10, pady=5)

        self.e_n1 = tk.Entry(frame_elem, width=5)
        self.e_n2 = tk.Entry(frame_elem, width=5)
        self.e_E = tk.Entry(frame_elem, width=10)
        self.e_A = tk.Entry(frame_elem, width=10)

        tk.Label(frame_elem, text="n1").pack(side="left")
        self.e_n1.pack(side="left")
        tk.Label(frame_elem, text="n2").pack(side="left")
        self.e_n2.pack(side="left")
        tk.Label(frame_elem, text="E").pack(side="left")
        self.e_E.pack(side="left")
        tk.Label(frame_elem, text="A").pack(side="left")
        self.e_A.pack(side="left")

        tk.Button(frame_elem, text="Add", command=self.add_element).pack(side="left", padx=5)

        # -------- Load input --------
        frame_load = tk.LabelFrame(self.root, text="Add Load")
        frame_load.pack(fill="x", padx=10, pady=5)

        self.l_node = tk.Entry(frame_load, width=5)
        self.l_fx = tk.Entry(frame_load, width=10)
        self.l_fy = tk.Entry(frame_load, width=10)

        tk.Label(frame_load, text="Node").pack(side="left")
        self.l_node.pack(side="left")
        tk.Label(frame_load, text="Fx").pack(side="left")
        self.l_fx.pack(side="left")
        tk.Label(frame_load, text="Fy").pack(side="left")
        self.l_fy.pack(side="left")

        tk.Button(frame_load, text="Add", command=self.add_load).pack(side="left", padx=5)

        # -------- Support input --------
        frame_fix = tk.LabelFrame(self.root, text="Fix Node")
        frame_fix.pack(fill="x", padx=10, pady=5)

        self.f_node = tk.Entry(frame_fix, width=5)
        self.f_dir = tk.StringVar(value="x")

        tk.Label(frame_fix, text="Node").pack(side="left")
        self.f_node.pack(side="left")
        tk.OptionMenu(frame_fix, self.f_dir, "x", "y").pack(side="left")

        tk.Button(frame_fix, text="Fix", command=self.fix_node).pack(side="left", padx=5)

        # -------- Buttons --------
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Solve", bg="#4CAF50", fg="white", command=self.solve).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Reset", bg="#f44336", fg="white", command=self.reset).pack(side="left", padx=5)

        # -------- Output --------
        self.output = tk.Text(self.root, height=8)
        self.output.pack(fill="both", padx=10, pady=5)

        # -------- Canvas --------
        self.canvas = tk.Canvas(self.root, width=500, height=400, bg="white")
        self.canvas.pack(padx=10, pady=10)

    # ================= FUNCTIONS =================

    def add_node(self):
        nid = int(self.node_id.get())
        x = float(self.node_x.get())
        y = float(self.node_y.get())
        self.truss.add_node(nid, x, y)
        self.draw()
        self.output.insert("end", f"Node {nid} added\n")

    def add_element(self):
        n1 = int(self.e_n1.get())
        n2 = int(self.e_n2.get())
        E = float(self.e_E.get())
        A = float(self.e_A.get())
        self.truss.add_element(n1, n2, E, A)
        self.draw()
        self.output.insert("end", "Element added\n")

    def add_load(self):
        node = int(self.l_node.get())
        fx = float(self.l_fx.get() or 0)
        fy = float(self.l_fy.get() or 0)
        self.truss.add_load(node, fx, fy)
        self.output.insert("end", "Load added\n")

    def fix_node(self):
        node = int(self.f_node.get())
        direction = self.f_dir.get()
        self.truss.fix_node(node, direction)
        self.output.insert("end", "Support added\n")

    def draw(self):
        self.canvas.delete("all")

        # Draw elements
        for (n1, n2, _, _) in self.truss.elements:
            x1, y1 = self.truss.nodes[n1]
            x2, y2 = self.truss.nodes[n2]
            X1 = x1 * self.canvas_scale + self.canvas_offset
            Y1 = 400 - (y1 * self.canvas_scale + self.canvas_offset)
            X2 = x2 * self.canvas_scale + self.canvas_offset
            Y2 = 400 - (y2 * self.canvas_scale + self.canvas_offset)
            self.canvas.create_line(X1, Y1, X2, Y2, width=2)

        # Draw nodes
        for nid, (x, y) in self.truss.nodes.items():
            X = x * self.canvas_scale + self.canvas_offset
            Y = 400 - (y * self.canvas_scale + self.canvas_offset)
            r = 4
            self.canvas.create_oval(X-r, Y-r, X+r, Y+r, fill="red")
            self.canvas.create_text(X+8, Y-8, text=str(nid))

    def reset(self):
        self.truss = TrussFEA()
        self.canvas.delete("all")
        self.output.delete("1.0", "end")
        self.output.insert("end", "Model reset. Start again.\n")

    def solve(self):
        try:
            U = self.truss.solve()
            self.output.insert("end", f"Displacements:\n{U}\n")
        except Exception as e:
            messagebox.showerror("Error", str(e))


if __name__ == "__main__":
    root = tk.Tk()
    app = TrussFEAGUI(root)
    root.mainloop()