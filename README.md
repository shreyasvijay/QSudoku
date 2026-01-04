# Quantum Annealing Sudoku Solver

## Overview

This repository contains an MSc-level project demonstrating the application of **quantum annealing concepts** to a classical **constraint satisfaction problem**, using a **4×4 Sudoku puzzle** as a case study.

Instead of solving Sudoku using traditional rule-based logic, the problem is formulated as an **energy minimisation task**. Sudoku constraints are encoded into a **Quadratic Unconstrained Binary Optimization (QUBO)** model, where valid solutions correspond to **minimum-energy configurations**. The optimisation process is carried out using **simulated annealing**, which follows the same mathematical framework as quantum annealing.

The project was developed as part of a **quantum computing coursework module**, with an emphasis on conceptual clarity, energy-based optimisation, and accurate representation of quantum-inspired methods.

---

## Methodology

The Sudoku puzzle is formulated using **binary decision variables**:

[
x_{i,j,v} \in {0,1}
]

where each variable represents whether a value (v) is placed in cell ((i,j)).

Sudoku constraints are enforced by adding **penalty terms** to an energy function, ensuring that:

* Each cell contains exactly one value
* Each value appears once per row
* Each value appears once per column
* Each value appears once per subgrid
* Pre-filled (given) values are respected

All constraints are combined into a **QUBO matrix**, resulting in an energy function of the form:

[
E(x) = x^T Q x
]

A valid Sudoku solution corresponds to the **ground state** (minimum energy) of this formulation.

The resulting QUBO is solved using **simulated annealing**, which emulates the optimisation mechanism underlying quantum annealing without requiring access to physical quantum hardware.

---

## Features

* QUBO formulation of a Sudoku constraint satisfaction problem
* Binary variable encoding compatible with annealing-based optimisation
* Simulated annealing solver (quantum annealing–inspired)
* Command-line solver for direct execution
* Lightweight graphical user interface for visual demonstration
* Clear distinction between simulated annealing and physical quantum annealing

---

## Graphical User Interface

In addition to the command-line solver, the project includes a simple **graphical user interface (GUI)** developed to support conceptual understanding.

The interface:

* Displays the initial Sudoku puzzle
* Allows the user to trigger the annealing-based solver
* Shows the final solved grid corresponding to a minimum-energy configuration

The GUI is intended as a **demonstration tool**, not as a detailed visualisation of quantum states, and avoids misleading representations of quantum behaviour.

---

## Installation

### Requirements

* Python 3.10 or later
* Required Python packages:

  * `numpy`
  * `dimod`
  * `dwave-neal`
  * `networkx`

Install dependencies using:

```bash
pip install numpy dimod dwave-neal networkx
```

---

## Usage

### Run the command-line solver

```bash
python main.py
```

This will solve the predefined 4×4 Sudoku puzzle and print the solution to the terminal.

### Run the graphical interface

```bash
python ui.py
```

Click **“Solve using Annealing”** to run the solver and display the solution.

---

## Example Output

A typical solved Sudoku grid produced by the solver:

```
[1, 3, 4, 2]
[4, 2, 1, 3]
[2, 4, 3, 1]
[3, 1, 2, 4]
```

This solution corresponds to a **minimum-energy configuration**, where all Sudoku constraints are satisfied.

---

## Disclaimer

> **Note:** This project uses simulated annealing to emulate the optimisation principles of quantum annealing. It does not involve execution on physical quantum hardware and does not claim quantum advantage.


