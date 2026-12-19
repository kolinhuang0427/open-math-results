# check-1 Report: `btuv-tr10-163-nexp-sparse-selfred-oracle`

**Verdict:** `PASS` (Gate 2 PASS #338; ready for blind Pro audit; add DOIs `10.1007/s00453-018-0439-0` and `10.1007/11672142_37` to `TARGET.md`)

## 1. Primary-Source Verbatim & Scope Check
- **Primary source inspected:** `tools/.eccc_cache/TR10-163.pdf` / `TR10-163.txt` (ECCC TR10-163, 29 pp.; checked Def. 2.1 p. 4, Lem. 3.6 p. 16, Thm. 4.2 pp. 22–23, §6 Open Problem 2 p. 27 / report p. 26).
- **Verbatim match:**
  - Open Problem 2: exact word-for-word match with `TARGET.md` line 12 and `PROOF.md` line 5.
  - Theorem 4.2 (pp. 22–23) confirms the paper's relativized selfreducibility model puts coding hints in `A` (`\le_T^{P,A}`-selfreducible), matching `PROOF.md` Theorem 1 and the explicit disclaimer on line 19.
- **Scope check (`CHARTER.md` L15):** Full affirmative resolution producing a **recursive** oracle $A$ and a sparse ($O(N^4)$) $\le_T^{P,A}$-selfreducible set $S$ with $\mathsf{NEXP}^A \le_T^{P,A} S$ (non-tree selfreducible as forced by Thm. 4.1). Open Problems 1, 3, 4 and $A$-free $\le_T^P$-selfreducibility explicitly disclaimed. Not partial progress.

## 2. Independent Exact-Arithmetic Verification
- Script: `notes/check-1-verify.py` (written from scratch directly from TR10-163 and `PROOF.md` without reading `verify.py`; strictly zero float and zero true division — pure Python `int`).
- Command: `.venv/bin/python -B -W error -u targets/btuv-tr10-163-nexp-sparse-selfred-oracle/notes/check-1-verify.py` → exit `0`, `PASS`.
- Coverage:
  - Lemma 1: exact $S_m$ circuit construction and evaluation for $m = 2, 3, 4$ (all tiny output sets $O$ at $m=2$, sampled at $m=3,4$, random small $I \subseteq J$), verifying exact $1_P$ outputs $\{v, w\}$ with $(m+1)^2$ active gates and exact $1_{P \cup Q}$ unique output $\{v\}$ with $(m+1)^2 + m$ active gates.
  - All parameter, sparsity, depth, cone-length, and bit-width inequalities verified for all $n = 4 \dots 200$.
  - Binary-search locking invariant verified across all $K \in \{0, \dots, 2^n\}$ for $n = 1 \dots 7$.

## 3. Author Verifier & Packaging Check
- Top-level `PROOF.md` and `verify.py` are both present.
- `.venv/bin/python -B -W error -u targets/btuv-tr10-163-nexp-sparse-selfred-oracle/verify.py` → exit `0`, `PASS` (incl. 343-gate mini $C_n$ simulation; `DIVS: []`, `KW: []`).

## 4. Minor Notes for Blind Auditor
- `PROOF.md` l. 157 (`Claim 1`): write `n := max(4, ceil(|z| / 6))` so small $|z| \le 18$ runs through Stage 4 (for $n \ge 4$, $2|w_{2n+1}| + 1 > 6n$ holds for all $n \ge 4$, verified).
- `PROOF.md` l. 182–183: $T_n$ has $4n$ internal $1$-gates (plus leaf $s_{n+2}$ already counted in $S_{4n}^{n+2}$), so $4n + 1$ slightly overcounts by $1$ — valid upper bound.
- Please double-check every detail of `Substage i` Case 2 (`L5` monotonicity, tag-0 `k > i` wiring to `w` evaluating to `0`, and `Q_n` disjointness from `W(w_{2n+1})`) and the `Theorem 1` `<=_T^{P,A}`-selfreduction remark (we checked all of these and found them sound).
