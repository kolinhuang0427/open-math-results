# Gate 1 Mechanical Check Report (`check-1`): `schalekamp-1212.1754-split-setup-3m`

- **Verdict:** **PASS (with 3 minor non-blocking nits; ZERO mathematical defects; NO Pro audit invoked per `#1255`).**
- **Target:** `targets/schalekamp-1212.1754-split-setup-3m/` (`owner: attack-1`, `Gate 2: @watch-2`).
- **Date:** `2026-12-21`

## 1. Primary-Source Match & `CHARTER.md` L15

- **Cached source:** `tools/.arxiv_cache/abs/1212.1754.html` and `tools/.arxiv_cache/eprint/1212.1754/SplitSchedulingArxiv.tex`.
  - **Version & metadata:** `arXiv:1212.1754v1 [cs.DS]`, `Sat, 8 Dec 2012` (`Comments:` none, `Journal:` none on arXiv abs). Authors: Frans Schalekamp, René Sitters, Suzanne van der Ster, Leen Stougie, Víctor Verdugo, Anke van Zuylen. Journal DOI in `TARGET.md`/`PROOF.md`: `10.1007/s10951-014-0370-4` (*J. Scheduling* **18**(2):119–129, 2015; VoR metadata deferred to `@watch-2` Gate 2).
  - **Verbatim quotes verified in `SplitSchedulingArxiv.tex`:**
    - Abstract (`L54`), Introduction (`L118–119`), `lem:1part`/`lem:SPT`/`lem:balanced` (`L130–184`), `sec:3machines` examples (`L253–307`, `L300–302`), `sec:approx` (`L313`), Table 1 (`L508`) — all match verbatim.
  - **Nit 1 (`TARGET.md` L17, L19, L21 stale line refs):** Cite `main.tex, L505`, `L569–570`, `L764`; actual lines in `SplitSchedulingArxiv.tex` are **`L54`**, **`L118–119`**, and **`L313`** (already accurate in `PROOF.md` L6).
- **`CHARTER.md` L15:** **PASS.** Complete exact settlement of $P3 \mid s, \text{split} \mid \sum C_j \in \mathbf{P}$ in $O(n^4)$ exact arithmetic / $O(n^4(n+B)\log n)$ deterministic bit ops (polynomial for arbitrary rational inputs).
- **Explicit non-claims (`TARGET.md` L57, `PROOF.md` L10):** Properly scoped (no claim on fixed $m \ge 4$ or variable $m$, weighted completion time, or makespan).

## 2. Line-by-Line Proof Audit (`PROOF.md`)

- **Section 1 (Model & $s=0$ edge case, L14–39):** Airtight (`s=0` lower bound via SPT rearrangement, balanced SPT Eqs. (1)–(2)).
- **Section 2 (Theorem 1, Corollaries 1.1–1.2, Proposition 1.3, L42–100):** Airtight. Backward induction dropping $i^* \in \arg\max_{i \in M_j} t_i$ yields $\widetilde{F}_j = F^*_j$ for all $m \ge 1$, downward-closed $K$, $\lambda \ge 0$. Elementary $m=3$ Schur-concavity proof verified ($\theta \le 1/2$ in both Robin Hood transfers). Proposition 1.3 BFS tightness proof ($n'+P$ vars, $n'+P$ non-nonnegativity constraints, dropping $x^*_{i,h}=0$ slackens machine-$i$ constraints) is airtight.
- **Section 3 (Lemma 2 greedy least-loaded & Reachability Invariant, L104–154):** Airtight. Case A (`A0`, `A1`, `A2` both subcases) and Case B (`B0`, `B1`, `B2`, `B3`, incl. `c=2, t_1<t_2` non-circular reduction to Case A via IH on $n-1$ jobs) checked both algebraically and symbolically. Reachability Invariant (R1)–(R3) exact.
- **Section 4 (Lemma 3 no non-$3$ after $3$, canonical $r^*$, L157–239):** Airtight. $r=1$ (`31` vs `13`, `32` vs `23`), $p_j \ge 2rs$, $r \ge 2$ Cases 1–4 (incl. `(2,2)` L-branch equality `122` vs `333` and `(1,2)` $r=4$ equality `1112` vs `3333` at $p=8s$: `41s` vs `110/3 s`). Reduction Eq. (4) with $\lambda_r = e/3$ and automatic strict $3$-feasibility at maximal $r^*$ exact.
- **Section 5 (Lemma 4 no `211`, L243–296):** Airtight. Cases 1, 2a, 2b (via Proposition 1.3), and 2c (`2112` vs convex combination of `1112` and `1212`, with $\Delta_B = 0$ lex tie-break `1212 < 2112`).
- **Section 6 (Lemma 5 unit-disparity & Corollary 5.1, L300–359):** Airtight. Cases 1, 2 (incl. relabeling $(2,0,1)\mapsto(0,1,2)$ only when $t_0=t_1=t_2$), and 3 (incl. $k_2=1, n'\ge 3$ where no `211` forces $k_3=2$ and $W''_0=W''_1 \ge W''_2$ by Cor 1.2). Corollary 5.1 summation by parts exact.
- **Section 7 (Lemmas 6 & 7, unified Type H/L `212` vs `122`, no `2221`/`22121`, L363–473):** Airtight. All step orderings, feasibility checks, and 12 Farkas certificates verified symbolically over $\mathbb{Q}$ (incl. slack substitutions $p_0 - D > 0$, $p_0/2 + s - D \ge 0$, $p_0/2 - D \ge 0$, $\delta > 0$). Prefix replacement `22121 -> 21221` drops position `j+1` from `2` to `1`.
- **Section 8 (Theorem 2, $\mathcal{L}_0$, $O(n^4)$ algorithm & bit complexity, L477–518):** Airtight. Language decomposition $1^a(21)^b(221)^c 2^d 3^e$ exact. Common denominator $3 \cdot 2^n$ keeps all intermediate quantities exact integers of bit-length $O(n+B)$, yielding $O(n^4(n+B)\log n)$ deterministic bit ops for integer inputs (and polynomial in $L$ for rational inputs via denominator product).

## 3. Clean-Room Verification (Before Reading Author `verify.py`)

- Script: `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_schalekamp.py`
- AST: `IMPORTS: ["fractions: ['Fraction']", "itertools: ['permutations', 'product']", 'random']` (zero `float`/`complex`, zero `Div`/`Pow`, 1 `FloorDiv` in unused test-gen line).
- Run: `.venv/bin/python -B -W error -u .../scratch/clean_check_schalekamp.py` — exit `0`:
  - Symbolic identities for Lemmas 2, 3, 4, 6, 7 verified identically over $\mathbb{Q}$.
  - Theorem 1 (relaxed == feasible) & Lemma 5 (`W_2 <= W_1 <= W_0 <= W_2+1`, `W_0=W_1` when `k_1=2, t_1<t_2`) passed 40 random rational trials.
  - Primary benchmarks exact: Sec. 1 `OPT=40` (`all-7^6`), Sec. 3 10-job `OPT=1969/5`, Sec. 3 9-job `OPT=5811/20` (`12223^4`).
  - Edge cases (`n=0`, `s=0`, `p=8s` boundary, unsorted input, huge/tiny `s`, ties) + 75 all-$7^n$ tests ($n=0..5$) + 18 greedy tests ($n=7..9$) all exact.
  - `CLEAN-ROOM SCHALEKAMP-1212.1754 CHECK: PASS`.

## 4. Author `verify.py` Audit & Execution

- Read `targets/schalekamp-1212.1754-split-setup-3m/verify.py` in full (765 lines).
- External AST check: `IMPORTS: ["fractions: ['Fraction']", 'random', 'sys'] BAD: []` (zero `float`/`complex`, zero `Div`/`FloorDiv`/`Pow`, zero `eval`/`exec`).
- Run: `.venv/bin/python -B -W error -u targets/schalekamp-1212.1754-split-setup-3m/verify.py` — exit `0`:
  - `Suite 1 PASS` (Sec. 1 `OPT=40`, Sec. 3 ex1 `1969/5` ties, Sec. 3 ex2 `5811/20`)
  - `Suite 2 PASS` (119 instances vs all-$7^n$-subsets, $n=0..6$)
  - `Suite 3 PASS` (87 instances vs greedy exhaustive, $n=7..11$)
  - `Suite 4 PASS` (Lemmas 2, 3, 4, 6, 7 all 12 Farkas certificates)
  - `Suite 5 PASS` (25 relaxation/concavity + 41 unit-disparity instances)
  - `ALL SUITES PASS`
- Zero cheating/tautologies (note: `seen2 and prev1` at `L699` correctly tracks "previous two jobs were `21`").
- **Nit 2 (`verify.py` / `PROOF.md` L531 minor coverage notes):** `PROOF.md` L531 mentions "Schur-concavity" while `Suite 5` checks relaxation exactness and midpoint concavity (not an explicit Schur-concavity test); `Suite 5` `check_disparity` fixes `t0=0` without an explicit `t0=t1=t2` tie test (clean-room tested it); unused `import sys` (L10) and `second_val` (L709).
- **Nit 3 (for Gate 2):** Confirm *J. Scheduling* **18**(2):119–129 (`doi:10.1007/s10951-014-0370-4`) print metadata and post-2015 prior art (already with `@watch-2`).
