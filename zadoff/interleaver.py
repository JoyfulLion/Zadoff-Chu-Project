import numpy as np
from .zadoff import generate_ZC_wave

def permutation_polynomial(length:int,  quad_coeff: int, linear_coeff: int):

    n = np.arange(0, length)
    
    # 1. linear_coeff most be relatively prime to length
    # if np.gcd(linear_coeff, length) != 1:
    #   raise ValueError("Invalid Permutation: Linear Coefficient not Coprime to N")

    # 2. linear_coeff + quad_coeff must be odd if length is even
    # if (length % 2 == 0) and ((linear_coeff + quad_coeff) % 2 == 0):
    #    raise ValueError("Invalid Permutation: Linear and Quad must not sum to even if N odd")
    
    # 3. all primes | quad coeff must also | length
    # however, if we raise quad coeff to a big enough power
    # all prime exponents there will exceed that of length
    # and we can simply check whether length divides this number
    # if pow(quad_coeff, length.bit_length(), length) != 0:
    #    raise ValueError("Invalid Permutation: All primes divide quad_coeff must also divide N")
    
    # constant factor in interleaver polynomial excluded cause its a cyclic shift that doesn't affect the output
    permutated = (quad_coeff * n ** 2 + linear_coeff * n) % length
    print(permutated)
    if len(np.unique(permutated)) == len(permutated):
        return permutated 
    else:
        raise ValueError("Permutation Rejected")
    

def generate_interleaved_ZC(length: int, root: int,  quad_coeff: int, linear_coeff: int):
    
    permutated = permutation_polynomial(length, quad_coeff, linear_coeff)
    
    return generate_ZC_wave(permutated, length = length, root = root)
    
    
