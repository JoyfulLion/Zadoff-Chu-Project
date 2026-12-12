import numpy as np


def make_parameters_list(n: int, samples_per_v: int, seed: int):
    N = 2**n 
    # the counterex test case don't work if n < 4
    if n < 4:
        raise ValueError("Sequence too short!")
    # we store tests as the form ("name", length, root, a2, a1)
    tests = [("base", N, 1, 0, 1), ("counterex", N, 1, N//4, 1)]
    # choosing random a2, a1 would not produce high v reliably
    for v in range(1, n): 
        rng = np.random.default_rng([seed, n, v])
        for _ in range(samples_per_v):
            # a2 = m 2^v, which we want < N to avoid repetition
            a2 = int((2 * rng.integers(0, 2**(n-v-1)) + 1) * 2**v)
            # a1 can be any odd integer up to the value of N
            a1 = int(2 * rng.integers(0, N//2) + 1)
            # u and N - u keep magnitudes, so we cap at N/2
            u = int(2 * rng.integers(0, N//4) + 1)
            
            tests.append(("random", N, u, a2, a1))
    
    # remove duplicate tests owing to random gen overlapping with predefined tests
    unique_tests = {}

    for test in tests:
        params = test[1:]
        if params not in unique_tests:
            unique_tests[params] = test

    return list(unique_tests.values())

