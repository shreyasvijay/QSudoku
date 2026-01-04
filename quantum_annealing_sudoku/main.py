# main.py

from qubo import build_qubo
from annealer import solve
from sudoku import GRID_SIZE, VALUES, var

GIVENS = {
    (0,0): 1,
    (1,1): 2,
    (2,2): 3,
    (3,3): 4
}

def extract_solution(sample):
    grid = [[0]*GRID_SIZE for _ in range(GRID_SIZE)]
    for i in range(GRID_SIZE):
        for j in range(GRID_SIZE):
            for v in VALUES:
                if sample.get(var(i,j,v), 0) == 1:
                    grid[i][j] = v
    return grid

if __name__ == "__main__":
    Q = build_qubo(GIVENS)
    sample = solve(Q)
    solution = extract_solution(sample)

    for row in solution:
        print(row)
