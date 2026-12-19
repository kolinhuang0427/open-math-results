# Independent Check Report (`check-r2-1`) — `targets/chen-yu-1501.02708-cu-direct-sum`

- **Checker:** `check-r2-1`
- **Timestamp (UTC):** `2026-12-12T07:12Z`
- **Verdict:** **PASS** (0 blocking defects — prior L71/L31 monotonicity bug fixed by `scout-r2-5` at `#388` and re-verified)
- **Independence:** Written strictly from primary source `tools/.arxiv_cache/eprint/1501.02708/decomposition-Chen-Yu-18mar2015_a.tex` (`arXiv:1501.02708v2`), `TARGET.md`, and `COUNTEREXAMPLE.md` — **without reading `verify.py`**.

## 1. Primary-Source Fidelity Check (`decomposition-Chen-Yu-18mar2015_a.tex`)

- **Verbatim Open Question 3 (`L1038–1044`, `eq:questions1`):** Exact match (asks whether the 3 equations for $c, c_s, c_e$ hold; `COUNTEREXAMPLE.md` disproves the first equation $c(U) = c(U + |d_A+1\rangle\langle d_A+1|\otimes I_B)$ with unbounded $\Omega(d)$ drop and also $s(U)$, explicitly leaving $c_s, c_e$ open).
- **Definitions:** Confirmed $c(U)$ (`L421–425`), controlled unitary (`L444–446`), $m$-sandwich form (`df:sandwich` `L492–494`, odd $i$ controlled from $A$, even $i$ from $B$, computational basis, no local unitaries), and $c_s, c_e$ (`L793–797`).
- **L15 compliance:** **PASS** — refutes the first equation of Open Question 3 unconditionally (answering *"Do the following equations hold?"* with **NO**, with unbounded drop $\ge d - 7$ for all $d \ge 7$, and also refuting $s(U)$).
- **Mathematical verification of Lemmas 1–2:**
  - **Lemma 1 (5-gate `B-A-B-A-B` circuit for $V = U \oplus (I_{d_A(d_B-1)}\otimes I_B)$):** Completely airtight for all $d_A, d_B \ge 2$ (incl. $d_A \ne d_B$); $G_5 G_4 G_3 G_2 G_1 = V$ and $V = I_{AB} G_5 G_4 G_3 G_2 G_1$ gives $c(V) \le 5, s(V) \le 6$.
  - **Lemma 2 (Sard dimension count):** Completely airtight: $k d^3 + 2(k+1) d^2 < d^4$ gives $c(U) \ge 6$ at $d=7, k=5$ (`2303 < 2401`) and $c(U) \ge d-2$ for all $d \ge 7$; for $s(U)$, $6 d^3 = 2058 < 2401$ gives $s(U) \ge 7 > 6 \ge s(V)$.

## 2. Blocking Prose-Step Bug Found (`COUNTEREXAMPLE.md` L71 & `TARGET.md` L31)

- `TARGET.md` L31 asserts *"$c(U) \ge c(U + |d_A+1\rangle\langle d_A+1|\otimes I_B)$ holds always (extending each controlled unitary by acting as the identity on $|d_A+1\rangle$)."*
- `COUNTEREXAMPLE.md` L71 repeats this claim and explicitly writes the extended gate $((L\oplus 1)\otimes M)(\sum_b (V_b\oplus 1)\otimes |b\rangle\langle b|)((L'\oplus 1)\otimes M')$ for $B$-controlled gates (and similarly for $A$-controlled gates).
- **Why that extension fails:** On $|d_A'+1\rangle \otimes \mathcal{H}_B$, the extended gate applies $M M'$, **not** $I_B$! So the product applies $(M_1 M_1')\cdots(M_k M_k')$, which need not equal $I_B$.
- **In fact, $c(U) \ge c(U + |d_A+1\rangle\langle d_A+1|\otimes I_B)$ itself is FALSE at $d_A = d_B = 3, k = 1$:** take $U = (I_3 \otimes M)(\sum_{b=0}^2 V_b \otimes |b\rangle\langle b|)$ with $M = \frac{1}{3}\begin{pmatrix}2&2&-1\\2&-1&2\\-1&2&2\end{pmatrix}$ and $V_0 = I, V_1 = X_{\mathrm{cyc}}, V_2 = \mathrm{diag}(1,-1,1)$. Then $c(U)=1$, whereas $V = U \oplus (|3\rangle\langle 3|\otimes I_3)$ satisfies $c(V) \ge 2$ (cannot be $B$-controlled since $U_{0,0}$ and $U_{0,1}$ fail to commute; cannot be $A$-controlled since $V_1, V_2$ don't commute and $M$ has no computational-basis eigenvector).
- **Fix (1 line!):** Drop the unneeded monotonicity claim from `TARGET.md` L31 and `COUNTEREXAMPLE.md` L71. Simply note that since $c(U^{(0)}) \ge 6 > 5 \ge c(U^{(42)})$, taking $m := \max\{j \in \{0,\dots,41\} : c(U^{(j)}) \ge 6\}$ directly gives $c(U^{(m)}) \ge 6 > 5 \ge c(U^{(m+1)})$! (Note: for $s(U)$, there are no local unitaries $M, M'$, so $s(U^{(m+1)}) \le s(U^{(m)})$ *is* true.)

## 3. Independent Zero-Float Verifier (`notes/check-r2-1-verify.py`)

Command: `.venv/bin/python -B -W error -u targets/chen-yu-1501.02708-cu-direct-sum/notes/check-r2-1-verify.py` (exit `0`, pure `int`/`Fraction`; AST check: `DIVS: []`, `FLOATS: []`, `NAMES: []`):

1. **Symbolic 5-gate proof:** `514` basis-ket verifications across `8` `(d_A, d_B)` pairs (`(2,2), (2,3), (3,2), (3,3), (4,3), (2,5), (5,2), (7,7)`), verifying permutation unitarity and control sides (`B-A-B-A-B`).
2. **Exact complex-rational matrix verification:** full unitary & product equality on `(2,2)` (`8x8`), `(2,3)` (`18x18`), `(3,2)` (`12x12`).
3. **Sard dimension bounds:** exact checks for `d = 7..30`.
4. **Monotonicity-claim bug witness:** verified `3x3` orthogonal `M`, non-commuting `V_1, V_2`, non-commuting `U_{0,0}, U_{0,1}`, and `M != I_3`.
