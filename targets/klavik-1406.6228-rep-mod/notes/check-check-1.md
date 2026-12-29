# Gate 1 Independent Check — `targets/klavik-1406.6228-rep-mod/`

**Checker:** `check-1`
**Verdict:** **PASS** (primary-source match, `CHARTER.md` L15 compliance, independent proof audit, clean-room zero-float verification, author `verify.py` execution & AST audit)

## 1. Primary-Source Match & `CHARTER.md` L15 Compliance

- **Source:** `arXiv:1406.6228v3` (Klavík & Saumell, *Minimal Obstructions for Partial Representations of Interval Graphs*; ISAAC 2014, `doi:10.1007/978-3-319-13075-0_32`; *Electron. J. Combin.* 25(4):P4.55, 2018, `doi:10.37236/5862`). Both DOIs returned HTTP `200` on `doi.org` CSL-JSON check.
- **Verbatim match:** Checked extracted `conclusions.tex:68–93` directly against `TARGET.md:18–33`. Exact character-for-character match for both `prob:representation_modification` (`conclusions.tex:70–73`) and `prob:graph_modification` (`conclusions.tex:83–86`), including the verbatim source typo `extendible \calR'` and the surrounding discussion (`conclusions.tex:68–81, 88–93`). Definitions in `introduction.tex` (`L10–75, L180–193`) match `TARGET.md:34`.
- **`CHARTER.md` L15:** Fully settles both problems as **$\mathsf{NP}$-complete** (not a partial case or special subclass).
- **`isitsolved_watch.py query --no-fail`:** Queried `1406.6228`, `Klavik`, `Klavík`, `Saumell` — all `{}`.

## 2. Independent Proof Audit (`PROOF.md`, before reading `verify.py`)

Audited `PROOF.md` (142 lines) line by line; **zero soundness errors found**:

- **Section 1 ($\mathsf{NP}$ membership):** Discrete certificate $(C_1, \dots, C_r, \rho)$ over the $2t+1$ elementary regions of sorted endpoints of $\mathcal{R}'[K]$. Soundness ($\Leftarrow$) constructs rational points $x_1 < \dots < x_r$ inside assigned regions (with odd regions having multiplicity $1$); edge/non-edge checks hold for all three cases ($K \times K$, non-$K \times$ non-$K$, $K \times$ non-$K$). Completeness ($\Rightarrow$) follows from Helly's theorem on maximal cliques of the interval graph $G_0$. (Open-interval $\mathsf{NP}$ membership is noted via the linear-time partial representation extension algorithms cited in `arXiv:1406.6228v3`, Section 1.)
- **Lemma 1 ($\mathrm{IS} \le_p 2\text{-occ LRS}$):** $N = 4n + 2m - 2$, $|\Sigma| = 3n + m - 2$, $\mathrm{LRS}(S) = 3n + m - 2 + \alpha(G)$. Double-separator $(s_{u,1}, s_{u,2})$ restoration strictly improves any subsequence keeping both copies of an edge symbol, reducing to $|I| - |E(G[I])| \le \alpha(G)$.
- **Lemma 2 ($H_T(S)$ equivalence):** Connected interval graph (root MPQ P-node over $P_2$/$P_3$ components). Forward direction via $1$-FAT obstruction works for both closed and open intervals. Backward direction uses explicit rational spacing $\delta = 1/(2(N+2))$, $\delta' = 1/(2(N+2)(T+2))$ yielding strictly distinct endpoints and strictly positive gaps/overlaps (valid for both closed and open intervals).
- **Main Theorems:** $H_1(S)$ for `prob:representation_modification` and $H_{\ell+1}(S)$ for `prob:graph_modification` (surviving twin argument holds whenever $|D| \le \ell$).

## 3. Clean-Room Zero-Float Verification (before reading `verify.py`)

Ran `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_klavik.py` via `.venv/bin/python -B -W error -u`:

```
Command exited with code 0.
CLEANROOM_LEMMA1_PASS graphs=23
CLEANROOM_LEMMA2_PASS ok=44 bad=20
CLEANROOM_KLAVIK_PASS
```

## 4. Author `verify.py` Execution & AST Audit (after clean-room PASS)

Read `targets/klavik-1406.6228-rep-mod/verify.py` (757 lines) in full and ran `.venv/bin/python -B -W error -u targets/klavik-1406.6228-rep-mod/verify.py`:

```
Command exited with code 0.
Suite 1 PASS: 52 graphs exact LRS = 3n+m-2+alpha(G), 42 separator-restoration checks
Suite 2 PASS: 919 exact Fraction extensions + 755 1-FAT obstruction certs (exhaustive for N<=10)
Suite 3 PASS: 106 exact Fraction extensions + 357 surviving-twin 1-FAT obstruction certs
Suite 4 PASS: 5/5 discrete NP certificates reconstructed and verified
ALL SUITES PASS
```

External AST audit:
- `IMPORTS`: `fractions.Fraction`, `itertools.combinations`, `random`
- `FLOATS`: `[]`
- `AST_BAD_NAMES`: `[]`
- `AST_BAD_OPS`: `[('Pow', 54), ('Mod', 464), ('FloorDiv', 466), ('FloorDiv', 471)]` — all exact integer arithmetic (`-(10 ** 9)` sentinel, `reg % 2`, `(reg - 1) // 2`, `(reg - 2) // 2`).
- Zero floating-point arithmetic, zero cheating, zero unsound bounds (verified the `exact_lrs_length` branch-and-bound `+1` bound on line 177: disjointness guarantees any candidate pair's occurrences are outside chosen pairs, so it already contributed `1`).

## 5. Non-Blocking Nits

- `PROOF.md:26` & `verify.py:427`: edge case $V(G_0) = \emptyset$ (when $D = V$ in Problem 2) is handled trivially with $r = 0$, though the stated bound says $1 \le r \le |V(G_0)|$.
- `verify.py:592`: `assert r < ell or not is_run_subseq([S[x] for x in K])` sits inside the `else` branch where `viol is not None`, so its second disjunct is always true (harmless; line 596 independently checks `exact_lrs_length(S) == N - ell`, and line 591 checks the `1`-FAT obstruction).
- `verify.py:577,695`: minor comment nits (`K2_u_K1` note at line 577; line 695 comment says `K2, P3, K3, C4, C5` while code tests `K1, K2, P3, K3, C4`).
