# Independent Verification Report (`check-6`): `targets/ms2010-lapcs-ka-kb/`

- **Target:** Marx & Schlotter (*WG 2010*, `LNCS 6410:244–255`; *FPT School 2014*, `opl.pdf` p. 4) — `LAPCS(crossing, crossing)` parameterized by $k_A + k_B$.
- **Verifier:** `check-6` (Flash, independent).
- **Verdict:** **PASS (re-verified after `@triage-3` patch pass `#1526`)** — All 3 bugs (`CE1` / `Lemma 5`, `L192` $\mathcal{B}$-border split, `M_buf`/`W` & `seg_max_len` padding) and all 8 prose/citation errata from the initial `#1473` / `#1492` audit are cleanly fixed and verified in both `PROOF.md` and `verify.py`. Ready for blind Pro audit!

*(Initial pre-patch verdict in `#1473` was **FAIL (fixable)** based on `CE1` against the unpatched `Lemma 5(1)–(2)` and `verify.py`, plus `L192` and 6 prose/bound errata. Those fixes landed in `#1526` and were independently re-checked below.)*

## 1. Verification Commands & Purity
- Both scripts use pure integer stdlib arithmetic (`0` float constants, `0` complex constants, `0` `ast.Div` operators via AST check).
- Independent script (originally written & run BEFORE reading `verify.py`; updated to patched `M_buf = 2*k_U + 2, W = 4*k_U + 6` + Lemma 2 bound check):
  `.venv/bin/python -B -W error -u targets/ms2010-lapcs-ka-kb/notes/check-check-6.py` -> **exit `0`** (`~4s`).
- Patched author script (inspected diff + executed):
  `.venv/bin/python -B -W error -u targets/ms2010-lapcs-ka-kb/verify.py` -> **exit `0`** (`~42s`).

## 2. Independent Re-Verification Results (`notes/check-check-6.py`)
- **`[AST purity check] PASS`:** `0` float, `0` complex, `0` `ast.Div`.
- **`[Lemma 6 UTVPI] PASS`:** `16` adversarial edge cases (incl. real-feasible / integer-infeasible odd cycles, negative odd halving `2y_0 <= -5`, `-2y_0 <= 5`, 3- and 4-variable equality cycles, `r=0`, empty constraints, `y_0 - y_0 <= -1`) + `400` bounded random systems ($r \in \{1, 2, 3\}$) + `300` tight equality-rich systems ($r \in \{2, 3, 4\}$) exact vs brute force + `200` unbounded random systems ($r \in \{4, 5\}$: `70` FEAS, `130` INFEAS).
- **`[PROOF.md audit checks] PASS`:**
  - Verified patched `M_buf = 2k_U + 2, W = 4k_U + 6` guarantees $c_{\min} > W p_i$, $c_{\min} - k_{\mathcal{U}} p_i > M_{\mathrm{buf}}$, $M_{\mathrm{buf}} - k_{\mathcal{U}} > k_{\mathcal{U}}$, $2 M_{\mathrm{buf}} + 2 p_i + 5 \le 6 k_{\mathcal{U}} + 9$, and $2 W + 3 \le 8 k_{\mathcal{U}} + 15$ for all $k_{\mathcal{U}} \in [1, 20], p_i \in [1, k_{\mathcal{U}}]$.
  - Verified patched Lemma 2 branch bound $(k_A^F + 1)(k_B^F + 1) + k + 1 \le (k + 1)^2 + 1$ for all $k \in [0, 20]$ and all $k_A^F + k_B^F \le k$.
  - Confirmed original `CE1`, `L45`, `L150`, and old `W < M_buf` defects are all captured by the patch.
- **`[Lemmas 1-5 & FPT solver] PASS`:** `21` adversarial + `400` random instances ($k_A, k_B \in \{0, 1, 2\}$, $|\Sigma| \in \{1, 2, 3\}$, `YES=146, NO=254`, `s1_nodes=6950`, `4proper=93`), exact vs exhaustive brute-force oracle; `Lemma 3(1)–(3)` asserted at every right/left split, `Lemma 4(1)–(3)` asserted on both $A$ and $B$ at every `4-proper` leaf, `Lemma 5(1)` asserted in every Main Stage-3 branch.
- **`[Large Lemma 4 & Lemma 7 Cell Invariance] PASS` (with patched `M_buf = 2k_U + 2, W = 4k_U + 6`):**
  - `p=2` simultaneous diag (`+`) & anti-diag (`-`) unique-midpoint ($L_{\mathrm{half}}=40$, pinned YES & NO).
  - Pure floating-cluster diagonal ($p_0=p_1=1, k_{\mathcal{U}}=2, L=80$, cell checks + full unhinted `solve_stage3`).
  - Mixed-period floating cluster ($p_0=1, p_1=2, L=50$).
  - Single-fragment self-anti-diag ($p=2, L=60$, caught by `P3` at center).
  - Two-fragment floating anti-diag ($p_0=p_1=1, k_{\mathcal{U}}=2, L=80$, cell checks + full unhinted `solve_stage3`).
- **`[Lemma 7 Step-2 prose check] PASS`:** confirmed sliding balanced pair `(v0, v1)` across `z=100` (fixed-prefix partner) flips segment `2 <-> 0` while preserving validity (`True/True`).

## 3. Patched Author `verify.py` Output & Diff Audit
```
[Stage 0 PASS] AST check: 0 float literals, 0 complex literals, 0 ast.Div operators.
[Stage 1 PASS] 200/200 UTVPI Fourier-Motzkin exact match vs brute force (FEAS=52, INFEAS=148).
[Stage 2 PASS] 300/300 random (YES=216, NO=84) + 32/32 targeted edge cases exact vs brute force.
[Stage 3A PASS] Hard-NO anti-diagonal scaling N=16..256: constant stage1_nodes=27 across all N.
[Stage 3B PASS] Unique-midpoint (+1 & -1) ribbon UTVPI N=80..1280: YES asymptotic constant for N>=320 (s1=113, utvpi=1805; N=80,160: 731,1828), NO constant (s1=141, utvpi=0), Lemma 4 verified on 10 large fragments.
[Stage 3C PASS] Two-sided opposite-sign (1,0)<->(0,1), (2,1)<->(0,1), and (2,0)<->(0,2) rainbows verified for N=40..160.
[Stage 3D PASS] CE1 Stage-2 Step 0 guard & non-periodic boundary-strip (kA=5, kB=3, p=2) regressions verified.
ALL CHECKS PASSED.
```

## 4. Audit Checklist of Patched Items (`PROOF.md` & `verify.py`)
- **BUG 1 (`CE1` / `Lemma 5`):** FIXED — Stage-2 Step 0 (`PROOF.md` L180–181, `verify.py` L1125–1142) eliminates $L_U \le \max(k_A^U, k_B^U)$ in $\le 4k$ deletion branches; `Lemma 5(1)` L212–218 covers all cases with zero gaps; `Lemma 5(2)` L226–229 explicitly rules out $M_B[L_U(z)] \in \mathcal{T}$ and $M_B[R_U(z)] \in \mathcal{T}$; `Stage 3D-1` regression verifies `CE1` both directly from `4-proper` (with `allow_tail_shortcut=False`) and end-to-end vs brute force.
- **BUG 2 (`L192` $\mathcal{B}$-border split):** FIXED — `PROOF.md` L194–201 and `verify.py` L1255–1276 use the exact first/last-deletion windows (`<= 2k` branches, strictly decreasing $k$).
- **BUG 3 (`M_buf`/`W` & `seg_max_len`):** FIXED — `(M_buf, W) = (2k_U + 2, 4k_U + 6)` in both `PROOF.md` and `verify.py`; `strip_pad = 2 * max(fa, fb)` added to `ml[seg]` (`verify.py` L542–546) verified sound for both `not let_ok` and `not deg_ok`; `Stage 3D-2` regression passes.
- **8 Polishes:** all verified (`opl.pdf` p. 4; `L45` $\sigma_{F^{\mathrm{rev}}} = +\sigma_F$; `L88`/`L108` bound; `L150` $I_A, I_B$ periodicity; `L281` $\prod \varepsilon = -1$; `k_U` consistency + `(6k+9)^k`, `(8k+15)^{O(k^4)}`; `L288` `(E1)+(E3)` & sliding fixed-prefix/suffix note; `L293` explicit 2-hop bulk cancellation proof).
- **One harmless micro-nit for the blind auditor (non-blocking):** in `PROOF.md` L293, when $s'$ is a fixed prefix/suffix inside $[0, t_L^0(U_j))$ or $[t_R^0(U_j), L_{U_j})$, the ribbon step for $z_q = z + q p_j$ follows from `Lemma 4(3)` applied on $U_i$ (where $x \in I^\circ(U_i)$) rather than on $U_j$ directly; the conclusion ($u' \in \mathcal{K}, \chi(u') = \chi(u)$) is unaffected.
