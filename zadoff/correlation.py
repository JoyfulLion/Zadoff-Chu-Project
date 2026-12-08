import numpy as np
import scipy 

def aperiodic_autocorrelation(zadoff_chu_sequence):
    
    # np.correlate gives the aperiodic correlation for shifts -(length + 1) to (length - 1)
    # full_correlation = np.correlate(zadoff_chu_sequence, zadoff_chu_sequence, mode = "full") 

    # using scipy's correlation function uses fft, which makes the run time better (n log n vs n^2)
    full_correlation = scipy.signal.correlate(zadoff_chu_sequence, zadoff_chu_sequence, mode = "full", method = "auto")
    # we are interested in phase shifts from 0 to length - 1
    return np.abs(full_correlation[len(zadoff_chu_sequence) - 1:])
