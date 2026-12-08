import sys
from pathlib import Path

def v2(x):
    return (x & -x).bit_length() - 1

