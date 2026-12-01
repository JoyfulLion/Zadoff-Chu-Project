import numpy as np
import matplotlib.pyplot as plt

def generate_ZC_wave(time, length: int, root: int):

    if np.gcd(root, length) != 1:
        raise ValueError("This Does not Produce A Valid ZC")

    parity_correct = 0 if length % 2 == 0 else 1

    output = np.exp(-1j * np.pi * root * time * (time + parity_correct) / length)

    return output

def generate_ZC(length: int, root: int) -> np.ndarray:

    n = np.arange(0, length)

    return generate_ZC_wave(n, length = length, root = root)

    

