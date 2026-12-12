import pandas as pd
from pathlib import Path
from run_scan import clean_last_line

# this loads the data from the csv
def load_scan(path):
    path = Path(path)
    if not path.exists() or path.stat().st_size == 0:
        raise RuntimeError("File is missing or empty")
    # gets rid of any half written rows in the csv
    clean_last_line(path)
    # reads the entire file as a data frame
    data = pd.read_csv(path)
    # splits input by the test type
    random = df[df.kind == "random"]
    
    return pd.read_csv(path)
