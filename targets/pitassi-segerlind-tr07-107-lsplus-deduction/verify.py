"""Top-level exact zero-float verifier for targets/pitassi-segerlind-tr07-107-lsplus-deduction/.

Runs both independent checks in notes/:
  1. notes/verify_lsplus_counterexample.py (symbolic identities, full Def 2.15 LDL^T PSD check, non-commutative LS0 proofs)
  2. notes/verify_psd_and_tree.py (explicit rational PSD decomposition + strict literal-multiplier tree-like LS0 DAG)
"""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "notes"

def load_and_run(filename):
    path = ROOT / filename
    spec = importlib.util.spec_from_file_location(path.stem, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.main()

if __name__ == "__main__":
    print("=== [1/2] verify_lsplus_counterexample.py ===")
    load_and_run("verify_lsplus_counterexample.py")
    print("=== [2/2] verify_psd_and_tree.py ===")
    load_and_run("verify_psd_and_tree.py")
    print("PASS")
