import csv, time
from pathlib import Path
from .make_parameters import make_parameters_list
from .analyze_single import analyze_single

Columns = ["kind", "n", "N", "u", "a2", "a1", "v", "g", "m", "is_plain_ZC", "eff_root", "max_sidelobe", "argmax_lag", "argmax_lag_folded", "max_over_sqrtN", "max_over_N", "max_over_sqrtNg", "peak_error", "runtime"]

# this function handles changes in columns (in case we add more parameters)
def check_header(path):
    if path.exists() and path.stat().st_size != 0:
        with path.open(newline = "") as output:
            header = next(csv.reader(output))
        if header != Columns:
            raise ValueError(f"{path} has columns {header} but expected {Columns}")

# this function checks which parameters have already been run
def load_finished(path):
    if not path.exists() or path.stat().st_size == 0:
        return set()
    existing_parameters = set()
    with path.open(newline = "") as output:
        reader = csv.DictReader(output)
        for row in reader:
            row_values = []
            for column in ("N", "u", "a2", "a1"):
                row_values.append(int(row[column]))
            existing_parameters.add(tuple(row_values))
    return existing_parameters

# this function removes any half written lines for half-finished tests
def clean_last_line(path):
    if not path.exists() or path.stat().st_size == 0:
        return
    data = path.read_bytes()
    # check if the last line ends with new line
    if not data.endswith(b"\n"):
        # if it doesn't rewrite it to one before that line
        path.write_bytes(data[:data.rfind(b"\n") + 1])



def run_scan(n_values, samples_per_v: int, seed: int, out_csv, peak_tol: float):
    # define where the csv table is written
    out_csv = Path(out_csv)
    # make the directory if the path doesn't exist
    out_csv.parent.mkdir(parents=True, exist_ok=True)
    # clears any incomplete last lines
    clean_last_line(out_csv)
    # check whether there's content in it already
    make_header = not out_csv.exists() or out_csv.stat().st_size == 0
    # check that the header is valid 
    check_header(out_csv)
    # write using the append mode
    with out_csv.open("a", newline = "") as output:
        writer = csv.DictWriter(output, fieldnames = Columns)
        # if there isn't a header make one
        if make_header:
            writer.writeheader()
        # load the parameters already computed
        existing_parameters = load_finished(out_csv)
        # define variables to keep track of new tests
        added = 0
        dropped = 0
        # iterate over the test values and compute results
        for n in n_values:
            for parameter in make_parameters_list(n, samples_per_v, seed):
                kind, N, u, a2, a1 = parameter
                if (N, u, a2, a1) in existing_parameters:
                    dropped += 1
                    continue
                t0 = time.perf_counter()
                results = analyze_single(N, u, a2, a1)
                results["kind"] = kind
                results["runtime"] = time.perf_counter() - t0
                if results["peak_error"] > peak_tol:
                    raise RuntimeError(f"Peak error exceeded maximum threshold: {parameter}: {results}")
                writer.writerow(results)
                added += 1
                output.flush()
        print(f"Rows Written: {added} Tests Dropped: {dropped}")
