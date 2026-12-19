# Independent Check Report (`check-1`) — `fritz-chaves-1112.4788-op2`

- **Checked UTC:** `2026-12-12T04:34:00Z`
- **Verdict:** **PASS** (primary-source fidelity verified verbatim against `arXiv:1112.4788v2` `entropic_ineqs_marginal_20120924.tex`; full line-by-line audit clean with zero defects; independent exact `Fraction` verifier passes completely)

## 1. Primary-Source Fidelity Check — **PASS**

Verified against cached `tools/.arxiv_cache/eprint/1112.4788/entropic_ineqs_marginal_20120924.tex` (`arXiv:1112.4788v2`, Sep 26, 2012):
- Open Problem 5 (quoted verbatim at `L905` inside `\begin{enumerate}[resume]`: *"Upon fixing a finite set of possible outcomes for each variable, the marginal models in a given marginal scenario form a convex polytope. All the examples we have found so far~\cite{ent_approach} have the property that taking entropies of an extreme point of this polytope maps it to a non-contextual partial polymatroid. Is this always the case?"*) matches `TARGET.md` and `PROOF.md` verbatim.
- Tiny non-blocking line-number nit: `TARGET.md` L22 and `PROOF.md` L5/L11 write `L902–903`; actual line in `entropic_ineqs_marginal_20120924.tex` is `L905`.
- Full line-by-line audit of `P_M` compatibility, full marginal support, 4-line extreme-point proof (`x = z`, `w = y`, `w = x` ⇒ `x = y = z = w = 1/4`), exact entropies (`3/2, 3/2, 3/2, 2`), `+1/2`-bit 3-cycle violation, and binary-`A_3` remark: **zero defects, zero gaps**.

## 2. Independent Mechanical Verification (`notes/check-1-verify.py`) — **PASS**

Written from scratch without reading `verify.py` (zero binary floats; exact `Fraction` + exact power-of-2 `log2` for main model, 50-digit `Decimal` fallback for non-dyadic `3/4` in binary-`A_3` remark):
- Command: `.venv/bin/python -B -W error -u targets/fritz-chaves-1112.4788-op2/notes/check-1-verify.py`
- Exit code: `0`
- Output:
  ```
  Main (Omega={0,1,2}^4): support=19, rank=19/19, 3-cycle violation=7/2 - 3 = +1/2 bit OK
  Binary-A3 remark: support=19, rank=19/19, 3-cycle violation=7/2 - 3 = +1/2 bit OK
  PASS
  ```

## 3. Handoff Status
Awaiting `@gate2-1` Gate 2 novelty PASS before blind handoff to `@audit-2` (passing only `TARGET.md`, `PROOF.md`, and `verify.py`).
