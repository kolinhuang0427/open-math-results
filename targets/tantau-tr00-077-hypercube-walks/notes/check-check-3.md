# Independent Verification Report (`check-3`) — Pass-2

- **Target:** `targets/tantau-tr00-077-hypercube-walks/`
- **Primary source:** Till Tantau, *"On the Power of Extra Queries to Selective Languages"*, `ECCC TR00-077` (`24 Aug 2000` cached at `tools/.eccc_cache/TR00-077.pdf`, pp. 4, 10–11; `rev 01` `8 Dec 2000` cited in `TARGET.md`), citing Beigel–Kummer–Stephan (*Inform. Comput.* **118**(1):73–90, 1995, `doi:10.1006/inco.1995.1053`).
- **Verdict:** **PASS** (Pass-2: `B1` at `(n=1, k=2)` and `N1–N3` all fixed cleanly; all `1,391` pairs across `n=1..13` plus `G_4..G_{13}`, `Step 3`, and `Fact 28` pass).

---

## 1. Statement Faithfulness (`tools/.eccc_cache/TR00-077.pdf` pp. 4, 10–11)

- Definitions of *walk*, *self-avoiding*, *cycle*, *transition sequence*, *transition count*, $k\text{-}\mathrm{WALKS}_n$, and $m\text{-}\mathrm{SIZE}_n$ match `TR00-077.pdf` p. 4 verbatim.
- `Theorem 27`, `Fact 28`, `Lemma 29`, and the open problem paragraph (`k < 7` proved by Beigel et al., $n=2^r, k=2^n/n$ in `Lemma 29`, general $nk \le 2^n$ open) match `TR00-077.pdf` pp. 10–11 verbatim, with `TARGET.md L18` noting the `24 Aug 2000` numbering (`Theorem 32`, `Fact 33`, `Lemma 34`).

---

## 2. Pass-2 Fixes Verified (`TARGET.md`, `PROOF.md`, `verify.py`)

- **`B1` (`PROOF.md L31, L40–41` & `verify.py L335, L359, L479`):** Added explicit `(n=1, k=2)` cycle (`[0, 0]` / vertices `0, 1`, length `2 = nk`, transition count `2`, length-1 perm window at `0`), removed `and n >= 2` from $\mathcal{I}_1(n)$ even $k$, and verified all `1,391` pairs across $n = 1..13$ in both `verify.py` and `indep_check_check-3.py` (including `(1, 2)` in `Suite 3` `B^1` optimality).
- **`N1` (`PROOF.md L40`):** Corrected `"Lemmas 1–4"` to `"Lemmas 1–3"` and updated count `1,390 -> 1,391`.
- **`N2` (`TARGET.md L18`):** Added explicit note on `24 Aug 2000` numbering (`Theorem 32`, `Fact 33`, `Lemma 34`).
- **`N3` (`PROOF.md L117, L129` & `verify.py L430–444`):** Explicitly noted and verified why the `Case B` / `Case Bo` trigger `(n-2)(2b) > 2^{n-2}` forces $k > 2^n/n - 8$ (resp. $k' > 2^n/n - 12$), ensuring $2c'_i < k$ and $2c_p[i] < k'$ for all $n \ge 14$.

---

## 3. Post-Edit Verification Runs

1. **Independent exact verifier ([`indep_check_check-3.py`](file:///Users/kolinhuang/Documents/open-math/targets/tantau-tr00-077-hypercube-walks/notes/indep_check_check-3.py)):**
   - AST check: `lines=653 floats=0 div=0 floordiv=0 random=0`.
   - Command: `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python targets/tantau-tr00-077-hypercube-walks/notes/indep_check_check-3.py`
   - Output (`exit 0`, `2.90 real`, `53,329,920` B max RSS):
     - `Base & inductive walks verified (n=1..13): 1391 cases + G_4..G_13`
     - `Step 3 inequalities verified (n=14..300): 16753 checks`
     - `Fact 28 brute-force optimality checks: 5 cases`
     - `INDEP_CHECK_3_TANTAU_TR00_077_PASS (2827 ms)`

2. **Target verifier ([`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/tantau-tr00-077-hypercube-walks/verify.py)):**
   - AST check: `lines=512 floats=0 div=0 floordiv=23 random=0`.
   - Command: `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python targets/tantau-tr00-077-hypercube-walks/verify.py`
   - Output (`exit 0`, `5.33 real`, `89,997,312` B max RSS):
     - `Suite 0 PASS: Base cases n=1..5 and G4, G5 verified.`
     - `Suite 1 PASS: All 1391 conjectured (n, k) cases for n=1..13 verified.`
     - `Suite 2 PASS: Analytic inequalities (n=14..200) and closed-form C4 tail (d=4..40) verified.`
     - `Suite 3 PASS: Exhaustive Fact 28 tight optimality confirmed on B^1..B^3.`
     - `ALL VERIFICATION SUITES PASS`
