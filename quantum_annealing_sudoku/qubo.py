# qubo.py

import itertools
from collections import defaultdict
from sudoku import GRID_SIZE, VALUES, var

PENALTY = 5

def build_qubo(givens):
    Q = defaultdict(float)

    # 1. One value per cell
    for i, j in itertools.product(range(GRID_SIZE), repeat=2):
        for v in VALUES:
            Q[(var(i,j,v), var(i,j,v))] -= PENALTY
            for u in VALUES:
                if u != v:
                    Q[(var(i,j,v), var(i,j,u))] += 2 * PENALTY

    # 2. Row constraint
    for i, v in itertools.product(range(GRID_SIZE), VALUES):
        for j1, j2 in itertools.combinations(range(GRID_SIZE), 2):
            Q[(var(i,j1,v), var(i,j2,v))] += PENALTY

    # 3. Column constraint
    for j, v in itertools.product(range(GRID_SIZE), VALUES):
        for i1, i2 in itertools.combinations(range(GRID_SIZE), 2):
            Q[(var(i1,j,v), var(i2,j,v))] += PENALTY

    # 4. Subgrid constraint
    for box_i, box_j, v in itertools.product(range(2), range(2), VALUES):
        cells = [
            (box_i*2 + di, box_j*2 + dj)
            for di, dj in itertools.product(range(2), repeat=2)
        ]
        for (i1,j1), (i2,j2) in itertools.combinations(cells, 2):
            Q[(var(i1,j1,v), var(i2,j2,v))] += PENALTY

    # 5. Givens
    for (i,j), v in givens.items():
        Q[(var(i,j,v), var(i,j,v))] -= 10 * PENALTY

    return Q
