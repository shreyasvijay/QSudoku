# annealer.py

import neal

def solve(Q):
    sampler = neal.SimulatedAnnealingSampler()
    response = sampler.sample_qubo(Q, num_reads=1000)
    return response.first.sample
