# ui.py
"""
Simple Tkinter UI to demonstrate quantum annealing Sudoku solving.
Focuses on conceptual clarity, not animation.
"""

import tkinter as tk
from qubo import build_qubo
from annealer import solve
from sudoku import GRID_SIZE, VALUES, var

GIVENS = {
    (0, 0): 1,
    (1, 1): 2,
    (2, 2): 3,
    (3, 3): 4,
}


class SudokuUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Quantum Annealing Sudoku (4x4)")

        self.cells = {}
        self._build_grid()
        self._build_controls()
        self._build_explanation()

    def _build_grid(self):
        frame = tk.Frame(self.root)
        frame.pack(pady=10)

        for i in range(GRID_SIZE):
            for j in range(GRID_SIZE):
                entry = tk.Entry(
                    frame,
                    width=3,
                    font=("Arial", 18),
                    justify="center",
                )
                entry.grid(row=i, column=j, padx=5, pady=5)

                if (i, j) in GIVENS:
                    entry.insert(0, str(GIVENS[(i, j)]))
                    entry.config(state="disabled")

                self.cells[(i, j)] = entry

    def _build_controls(self):
        btn = tk.Button(
            self.root,
            text="Solve using Annealing",
            font=("Arial", 12),
            command=self.solve_sudoku,
            bg="blue",
            fg="white",
        )
        btn.pack(pady=10)

    def _build_explanation(self):
        text = (
            "This Sudoku is solved using a quantum annealing-inspired approach.\n\n"
            "• Each possible number placement is encoded as a binary variable\n"
            "• Sudoku rules are converted into energy penalties\n"
            "• The annealer searches for the lowest-energy configuration\n"
            "• A valid solution corresponds to zero energy\n\n"
            "This implementation uses simulated annealing,\n"
            "which follows the same mathematical model as quantum annealing."
        )

        label = tk.Label(
            self.root,
            text=text,
            wraplength=420,
            justify="left",
            font=("Arial", 10),
        )
        label.pack(padx=10, pady=10)

    def solve_sudoku(self):
        Q = build_qubo(GIVENS)
        sample = solve(Q)

        for i in range(GRID_SIZE):
            for j in range(GRID_SIZE):
                for v in VALUES:
                    if sample.get(var(i, j, v), 0) == 1:
                        cell = self.cells[(i, j)]
                        cell.config(state="normal")
                        cell.delete(0, tk.END)
                        cell.insert(0, str(v))
                        cell.config(state="disabled")


if __name__ == "__main__":
    root = tk.Tk()
    app = SudokuUI(root)
    root.mainloop()
