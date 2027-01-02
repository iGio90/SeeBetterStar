# Runs the sealed judge.py unchanged, with the places of the old data given. Not part of the seal.
# Usage: python3 run_judge.py RULE_FOLDER DATA_FOLDER SHIFTS_JSON NEW_FOLDER
import os, sys
for n in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(n, "1")
sys.path.insert(0, os.path.abspath(sys.argv[1]))
import refit
refit.DATA, refit.P1FILE = os.path.join(sys.argv[2], ""), sys.argv[3]
import judge

if __name__ == "__main__":
    judge.main(sys.argv[4])
