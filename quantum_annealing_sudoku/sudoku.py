# sudoku.py

import itertools

GRID_SIZE = 4
VALUES = range(1, GRID_SIZE + 1)

def var(i, j, v):
    return f"x_{i}_{j}_{v}"

def all_variables():
    for i, j, v in itertools.product(range(GRID_SIZE), range(GRID_SIZE), VALUES):
        yield var(i, j, v)
