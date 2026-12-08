import sys
from pathlib import Path
import numpy as np

root_dir = Path(__file__).resolve().parent.parent
sys.path.append(str(root_dir))

from zadoff.interleaver import generate_interleaved_ZC
from zadoff.correlation import aperiodic_autocorrelation

# a2 and a1 are the quadratic and linear coefficients
# i got lazy and using a2 instead of quad_coeff saves some time

def v2(x: int):
    if x == 0:
        raise ValueError("v2(0) is undefined")
    return (x & -x).bit_length() - 1

# this function returns relevant data for a particular ZC
def analyze_single(length: int, root: int, a2: int, a1: int):

    # check that the length is valid (we only care about lengths 2^x)
    length = int(length)
    if length < 4 or (length & (length - 1)) != 0:
        raise ValueError("length must be a power of 2 (at least 4)")

    # reduction mod length b/c doesn't affected sidelobe size
    u_reduced = int(root % length)
    a1_reduced = int(a1 % length)
    a2_reduced = int(a2 % length)
    
    sequence = generate_interleaved_ZC(length, u_reduced, a2_reduced, a1_reduced)
    correlation = aperiodic_autocorrelation(sequence)

    max_sidelobe = float(np.max(correlation[1:]))
    delay_max = int(np.argmax(correlation[1:]) + 1)


    if a2_reduced != 0:
        v = v2(a2_reduced); g = 2**v; m = a2_reduced // g
    else:
        v = g = m = None

    output = {
        # length of sequence log 2
        "n": length.bit_length() - 1, 
        # length of sequence
        "N": length, 
        # Zadoff Chu root value
        "u": u_reduced,
        # interleaver linear coeff
        "a1": a1_reduced,
        # interleaver quad coeff
        "a2": a2_reduced,
        
        # largest power of 2 that divides a2
        "v": v,
        # what that power of 2 equals 
        "g": g,
        # what is the odd part of a2
        "m": m, 
        # is it just another ZC with different root
        "is_plain_ZC": True if a2_reduced == 0 else False,
        # the root if it is just another ZC with different root
        "eff_root": (u_reduced * a1_reduced**2) % length if a2_reduced == 0 else None,

        # largest sidelobe value in aperiodic autocorrelation
        "max_sidelobe": max_sidelobe,
        # the delay at which that sidelobe occured
        "argmax_lag": delay_max,
        # the sidelobes are mirrored about delay Length/2
        "argmax_lag_folded": min(delay_max, length - delay_max), 
        # maximum value in relation to length^0.5
        "max_over_sqrtN": max_sidelobe / np.sqrt(length),
        # maximum value in relation to length
        "max_over_N": max_sidelobe / length,
        # maximum value in relation to length and g
        "max_over_sqrtNg": max_sidelobe / np.sqrt(length * g) if g is not None else None,

        # check that the 0 shift correlation is close to N
        # at d=0, the correlation should be sum |x|^2 over all x
        # ZC has constnat ampiltude, so this should equal length
        "peak_error": float(abs(correlation[0] - length) / length)
        }

    return output
