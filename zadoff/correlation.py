import numpy as np

def aperiodic_autocorrelation(zadoff_chu_sequence):
    
    # np.correlate gives the aperiodic correlation for shifts -(length + 1) to (length - 1)
   full_correlation = np.correlate(zadoff_chu_sequence, zadoff_chu_sequence, mode = "full") 

   # we are interested in phase shifts from 0 to length - 1
   return np.abs(full_correlation[len(zadoff_chu_sequence) - 1:])
