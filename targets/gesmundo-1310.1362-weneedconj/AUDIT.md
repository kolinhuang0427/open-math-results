# Blind Pro Adversarial Audit (Gate 4): `targets/gesmundo-1310.1362-weneedconj`

- **Auditor:** `audit-93` (Pro, strictly blind)
- **Date (UTC):** `2026-12-08`
- **Verdict:** **PASS** (zero mathematical, logical, fidelity, or verification blockers; two minor non-blocking editorial citation typos noted in §4 for optional polish)
- **Strict Blindness Compliance:** Inspected ONLY `CHARTER.md`, `targets/gesmundo-1310.1362-weneedconj/TARGET.md`, `targets/gesmundo-1310.1362-weneedconj/COUNTEREXAMPLE.md`, `targets/gesmundo-1310.1362-weneedconj/verify.py`, and the primary source `arXiv:1310.1362v2` (`matrigidfinal.tex`, fetched into `/tmp` and deleted after audit; zero PDFs/TeX left in the repo). Did NOT read `targets/gesmundo-1310.1362-weneedconj/notes/*` or prior transcripts.

---

## 1. Primary-Source Fidelity (`arXiv:1310.1362v2`, `matrigidfinal.tex`)

All core definitions and statements from Gesmundo–Hauenstein–Ikenmeyer–Landsberg (*Found. Comput. Math.* **16**(3), 2016, 599–635; `arXiv:1310.1362v2`, `matrigidfinal.tex`, `\numberwithin{equation}{subsection}`) were checked verbatim against the primary TeX source:

1. **Presentations `\eqref{pexpr}` (2.2.3) & `\eqref{pqexpr}` (2.2.4) (`matrigidfinal.tex` L1578–1595):**
   - Verbatim match: GHIL explicitly takes $S \subset \{x^i_j\}_{1\le i,j\le n}$, $P \in \mathbf{I}_d(\sigma_r) \cap S^d(L^S)^\perp$ (and requires $P$ to be a $T_E \times T_F$ weight vector), writes $P = \sum_v \Delta^{I_1^v}_{J_1^v} \cdots \Delta^{I_f^v}_{J_f^v}$ (`pexpr`) with $f$ factors per summand and $\sum_\alpha |I_\alpha^v| = fn - d$, and defines $P_q \in S^{d+qf}\mathrm{Mat}^*_{n+q}$ (`pqexpr`) by evaluating the exact same complementary-minor expression on $\mathrm{Mat}_{n+q}$.
   - **Uniform factor count $f$:** Required both by the literal formula `(pexpr)` and so that $P_q \in S^{d+qf}\mathrm{Mat}^*_{n+q}$ is homogeneous of degree $d + qf$. Summands with fewer than $f$ nontrivial factors padded by $1 = \Delta^{[n]}_{[n]}$ ($0 \times 0$ minor, which boosts to $\det D$) are covered without restriction by Lemma 1 and Corollary 1.1.
   - **Complex coefficients & varying minor sizes:** `COUNTEREXAMPLE.md` Corollary 1.1 allows arbitrary scalar coefficients $\lambda_v \in \mathbb{C}$ and arbitrary sizes $|I_\alpha^v| = |J_\alpha^v| \in \{0, \dots, n\}$ varying across summands $v$, which is strictly more general than GHIL's notation.

2. **Definition 2.2.8 ("well presented") & Conjecture 2.2.9 (`weneedconj`) (`matrigidfinal.tex` L1649–1665):**
   - Verbatim match in `TARGET.md` L19–21 and `COUNTEREXAMPLE.md` L24–26.
   - **Meaning of "generator" = minimal generator:** Confirmed unambiguously from the primary source:
     - §5.2 (`matrigidfinal.tex` L2607–2613) explicitly defines $\mathbf{I}_{\mathrm{prim}, d}(Z) := \mathbf{I}_d(Z)/(\mathbf{I}_{d-1}(Z) \circ V^*)$ as the space where minimal generators appear.
     - Proposition 3.3.1 (`matrigidfinal.tex` L1985–1986) counts finite generator multiplicities ("27 generators of degree 5 ... and 5 generators of degree 6"), which refers exclusively to minimal generators.
     - Proposition `degboost` (2.2.5, L1600–1603) already proves $P_q \in \mathbf{I}_{d+fq}(\mathbf{J}(\sigma_{r+q,n+q}, L^S))$ for *every* presentation `(pexpr)` of *every* $P \in \mathbf{I}_d(\sigma_{r,n}) \cap S^d(L^S)^\perp$; thus if "is a generator" meant merely membership in the ideal or in some redundant generating set, Definition 2.2.8 and Conjecture 2.2.9 would be vacuous (even the naive monomial presentation with $f = d$, which boosts to a multiple of $(\det D)^{d-f_0}$, would be "well presented").
     - Remark 2.2.11 (`matrigidfinal.tex` L1664: *"$\mathbf{I}(\mathbf{J}(\sigma_{r+q,n+q}, L^S))$ may require additional generators beyond the $P^1_q \dots P^\mu_q$"*) confirms that $P^1_q, \dots, P^\mu_q$ are intended to remain minimal generators inside a minimal generating set for each $q$.

3. **Restriction $P \in I_S = \mathbf{I}(\sigma_{r,n}) \cap \operatorname{Sym}((L^S)^\perp)$ vs. $R_6 = 2 P_6 - x^1_1 Q_5$:**
   - **Adversarial stress test:** Notice that $R_6 = 2 P_6 - x^1_1 Q_5$ lies in the full ideal $I = \mathbf{I}(\mathbf{J}(\sigma_{2,5}, L^S)) \subset \mathbb{C}[\mathrm{Mat}_5]$ (since $x^1_1 Q_5 \in \mathfrak{m}_{\mathrm{Mat}_5} I$), is a $T_E \times T_F$-weight vector, has $[R_6] = 2[P_6] \ne 0$ in $I / \mathfrak{m}_{\mathrm{Mat}_5} I$, and has a 3-factor minor presentation `(2)` whose boost $(R_6)_q = H_q - x^1_1 (Q_5)_q$ lies in $\mathbf{I}_{6+3q}(\mathbf{J}(\sigma_{2+q,5+q}, L^S))$ (indeed, for any $X = M + Y$ with $\operatorname{rank} M \le r+q$, $Y \in L^S$, and $\det D \ne 0$, the Schur complement $A - B D^{-1} C = (M_A - B D^{-1} C) + Y_A$ lies in $\hat{\mathbf{J}}(\sigma_{r,n}, L^S)$).
   - **Why $R_6$ is strictly excluded by GHIL's verbatim definition:** `matrigidfinal.tex` L1578–1579 explicitly requires $P \in \mathbf{I}_d(\sigma_r) \cap S^d(L^S)^\perp$ (zero dependence on $S$) as the precondition for `(pexpr)` and `(pqexpr)`, consistent with Proposition `degboost` (L1600), Proposition `qualprop` (L1233: *"if $P$ is a generator of degree $d$, then no entries of $S$ appear in $P$"*), Proposition `usefulprop` (L1544: *"only the variables of $S^c$ appear in $P$"*), and §5.2 L2786–2787. Because $R_6$ (and $(R_6)_q$) depends explicitly on $x^1_1 \in S$, it violates $P \in S^d(L^S)^\perp$. `COUNTEREXAMPLE.md` quotes L1578 verbatim, states the $I_S$ scope transparently in Theorem 1(4) and §4 Remark 1, and rules out not only $T_E \times T_F$-weight-vector generating sets in $I_S$ (verbatim L1579) but *all* homogeneous generating sets in $I_S$.

4. **Verbatim check of the 6-term formula for $P_6$ (`matrigidfinal.tex` L1988–1995):**
   - All 6 terms, signs, $3 \times 3$ minor row/column index sets, and triples of $1 \times 1$ minors in `COUNTEREXAMPLE.md` L82 and `verify.py` L252–259 match `matrigidfinal.tex` L1988–1995 character-for-character (with exact 1-to-0 index shift in `verify.py`).

---

## 2. Line-by-Line Mathematical Verification

- **Lemma 1 & Corollary 1.1 (Schur-complement lifting):** Verified directly. For any ordered tuples $R, K \subset [n]$ of equal length $m \ge 0$ and $R^+ = (R, n+1, \dots, n+q)$, $K^+ = (K, n+1, \dots, n+q)$, the block column operation $\begin{pmatrix} A_{R,K} & B_{R,*} \\ C_{*,K} & D \end{pmatrix}\begin{pmatrix} I_m & 0 \\ -D^{-1} C_{*,K} & I_q \end{pmatrix} = \begin{pmatrix} (A - B D^{-1} C)_{R,K} & B_{R,*} \\ 0 & D \end{pmatrix}$ holds on the Zariski-dense open set $U = \{\det D \ne 0\}$, giving $M^{R^+}_{K^+}(X) = (\det D) M^R_K(A - B D^{-1} C)$ (including $m = 0$: $\det D = (\det D) \cdot 1$). Multiplying $f$ factors yields $P_q(X) = (\det D)^f P(A - B D^{-1} C)$ on $U$, proving independence of the presentation `(pexpr)` given $P$ and $f$, the padding relation $P_q^{(f)} = (\det D)^{f-f_0} P_q^{(f_0)}$, and the pole-order lower bound $f \ge \deg_t P(A - t b c^T)$ via Laurent polynomial matching at $q = 1, s = x^{n+1}_{n+1} = t^{-1}$.

- **Lemma 2 (Exact ideal structure of $I = \mathbf{I}(\mathbf{J}(\sigma_{2,5}, L^{\mathrm{diag}_5}))$ in degree $\le 6$):**
  - *(1) Primitive ideal reduction:* With $R = \mathbb{C}[\mathrm{Mat}_5] = \mathbb{C}[S^c] \oplus (S)R$, $I = I_S \cdot R = I_S \oplus (S)I$ (Proposition `jjens`(2)), and $\mathfrak{m}_R = \mathfrak{m}_{S^c} \oplus (S)R$, we get $\mathfrak{m}_R I = \mathfrak{m}_{S^c} I_S \oplus (S)I$, yielding the canonical $T_E \times T_F$-graded isomorphism $I/\mathfrak{m}_R I \cong I_S/\mathfrak{m}_{S^c} I_S$. Airtight.
  - *(2) $P_6$ structure:* Exact $\mathbb{Z}[\mathrm{Mat}_5]$ expansion has 12 terms with $\pm 1$ coefficients, avoids $S$, has weight $(w_6; w_6)$ with $w_6 = (2,1,1,1,1)$, vanishes on $\sigma_{2,5}$ (each summand has a $3 \times 3$ minor), and equals $-\frac{1}{2} \sum_{\pi \in S_{\{2,3,4,5\}}} \operatorname{sgn}(\pi)\, x^1_{\pi(2)} x^{\pi(2)}_{\pi(4)} x^{\pi(4)}_1 x^1_{\pi(3)} x^{\pi(3)}_{\pi(5)} x^{\pi(5)}_1$.
  - *(3)–(4) Modular rank certification directions:* Checked both directions rigorously:
    - *Upper bound on $\dim_{\mathbb{C}} (I_S)_{(rw; cw)}$:* Every $M = UV$ ($U \in \mathrm{Mat}_{5\times 2}(\mathbb{Z}), V \in \mathrm{Mat}_{2\times 5}(\mathbb{Z})$) has $\operatorname{rank}_{\mathbb{C}}(M) \le 2$. If the integer evaluation matrix $E$ has $\operatorname{rank}_{\mathbb{F}_p}(E \bmod p) = \rho$ for prime $p$, then some $\rho \times \rho$ minor of $E$ is nonzero mod $p$, hence nonzero in $\mathbb{Z} \subset \mathbb{C}$, so $\operatorname{rank}_{\mathbb{C}}(E) \ge \rho$ and $\dim_{\mathbb{C}}(I_S)_{(rw; cw)} \le N - \rho$. At $(w_6; w_6)$, $N = 42, \rho = 41 \implies \dim_{\mathbb{C}} \le 1$, combined with $0 \ne P_6 \in (I_S)_{(w_6; w_6)}$ gives $= 1$. On all 20 degree-5 subweights $(w_6 - e_i; w_6 - e_j)$ ($i \ne j$) and all degree-3/4 orbits, $\rho = N \implies = \{0\}$.
    - *Lower bound on explicit subspaces:* Every polynomial in `I5_explicit` is explicitly certified to lie in $(I_S)_5$ (either a difference of products of a $3 \times 3$ and $2 \times 2$ minor with verified $S$-avoidance, or $Q_5$ via Identity `(1)`). Their coefficient matrix mod $p$ gives a lower bound $\operatorname{rank}_{\mathbb{F}_p}(\bar{C}) \le \dim_{\mathbb{C}} \operatorname{span}_{\mathbb{C}}$. Equality $\operatorname{rank}_{\mathbb{F}_p}(\bar{C}) = N - \operatorname{rank}_{\mathbb{F}_p}(\bar{E})$ certifies exact equality over $\mathbb{C}$ in degree 5 ($\dim_{\mathbb{C}} (I_S)_5 = 27 = 20 + 6 + 1$) and for $(\mathfrak{m}_{S^c} I_S)_{(rw; cw)} = (I_S)_{(rw; cw)}$ on every degree-6 orbit other than $(w_6; w_6)$.
    - *Orbit & monomial enumeration completeness:* Independently verified that `canonical_rws(d)` + `stabilizer_cws(rw, d)` partition all weight pairs into disjoint $S_5$-orbits and that $\sum_{\text{orbits}} |\mathrm{orb}| \cdot |\text{exact\_weight\_monomials}| = \binom{20+d-1}{d}$ exactly for all $d \in \{3, 4, 5, 6\}$.

- **Lemma 3 (Forced $f_{\min}(P_6) = 4$):** Both the 4-case hand calculation for $P_6(E_{1,2} + E_{3,4} - t J_5) = t^4$ (cases: $\pi = (4\,5)$ with coeff $+1$; $(1,2)$-only sum $-1$; $(3,4)$-only $\pi = (2\,5\,4)$ with coeff $-1$; neither sum $+1$) and exact polynomial expansion check out completely.

- **Lemma 4 ($Q_5$ and $R_6 = 2 P_6 - x^1_1 Q_5$):** Both exact $\mathbb{Z}[\mathrm{Mat}_5]$ identities `(1)` and `(2)` verified term-by-term (including all 120 terms of `(1)` without symmetry reduction). The parenthetical 5-line proof of $Q_5 \in \mathbf{I}_5(\sigma_{2,5})$ was also checked across all cardinalities $|A| = |B| \in \{0, \dots, 5\}$ and intersections $|A \cap B|$; every admissible pair $(A, B)$ indeed admits an explicit transposition fixing $A$ and $B$ while reversing $\varepsilon(\sigma)$.

- **Theorem 1 Steps 1–3 (All $q \ge 1$, all $f \ge 4$, and arbitrary homogeneous generating sets in $I_S$):**
  - *Step 1:* Every summand of $(Q_5)_q$ and $(R_6)_q$ contains a $(3+q) \times (3+q)$ minor, so $(Q_5)_q \in \mathbf{I}_{5+3q}(\sigma_{2+q,5+q})$ and $H_q = (R_6)_q + x^1_1 (Q_5)_q \in \mathbf{I}_{6+3q}(\sigma_{2+q,5+q})$. On $U$, $(A - B D^{-1} C)_{11} = x^1_1 - (B D^{-1} C)_{11}$, so the $-x^1_1 (\det D)^3 Q_5(A - B D^{-1} C)$ term in $(R_6)_q$ cancels $+x^1_1 (Q_5)_q$ identically, yielding Eq. `(3)` with zero dependence on $S = \{x^1_1, \dots, x^5_5\}$. Hence $(Q_5)_q, H_q \in \mathbf{I}(\mathbf{J}(\sigma_{2+q, 5+q}, L^S))$ for all $q \ge 1$.
  - *Step 2:* For all $f \ge 4$ and $q \ge 1$, $2(P_6)_q^{(f)}(X) = (\det D)^{f-3} H_q(X) - (\det D)^{f-4} (B \operatorname{adj}(D) C)_{11} (Q_5)_q(X)$ agrees on $U$ and both sides are polynomials in $\mathbb{C}[\mathrm{Mat}_{5+q}]$ (at $q = 1$, $\operatorname{adj}(D) = (1)$ and $(B \operatorname{adj}(D) C)_{11} = x^1_6 x^6_1$). Multiplier degrees are $(f-3)q \ge q \ge 1$ and $(f-3)q + 1 \ge 2$, placing $(P_6)_q^{(f)} \in \mathfrak{m}_{\mathrm{Mat}_{5+q}} \cdot \mathbf{I}(\mathbf{J}(\sigma_{2+q, 5+q}, L^S))$.
  - *Step 3:* Both the verbatim weight-vector case and the general homogeneous generating set case in $I_S$ are airtight. For any $P = \sum_{k=1}^5 c_k P_6^{(k)} + \sum_{(i,j)\notin S} x^i_j R^{(ij)} \in (I_S)_6$ with $c_{k_0} \ne 0$, $T_E \times T_F$-equivariance of $(A,b,c) \mapsto A - t b c^T$ combined with $(\mathfrak{m}_{S^c} I_S)_{(w_6^{(k_0)}; w_6^{(k_0)})} = \{0\}$ forces the weight-$(w_6^{(k_0)}; w_6^{(k_0)})$ component of the $t^4$-coefficient of $P(A - t b c^T)$ to be nonzero, forcing $f \ge 4$; and every $R^{(ij)} \in (I_S)_5$ admits a 3-factor presentation with $3 \times 3$ minors, so $(x^i_j R^{(ij)})_q^{(f)} = (\det D)^{f-4} M^{i, E_q}_{j, E_q} (R^{(ij)})_q^{(3)} \in \mathfrak{m}_{\mathrm{Mat}_{5+q}} \cdot \mathbf{I}(\mathbf{J}(\sigma_{2+q, 5+q}, L^S))$ ($\deg M^{i, E_q}_{j, E_q} = 1 + q \ge 2$).

---

## 3. `verify.py` Execution, Purity & Independent Re-Verification

1. **Execution of `verify.py`:**
   - Command: `.venv/bin/python -B -W error -u targets/gesmundo-1310.1362-weneedconj/verify.py`
   - Result: Exit code `0`, zero warnings, `ALL EXACT CHECKS: PASS` (Checks 1–8 all passed).
2. **AST & Purity Audit of `verify.py`:**
   - Imports: `itertools`, `collections.defaultdict` only (100% Python stdlib).
   - `float` constants/calls: `0`.
   - `complex` constants/calls: `0`.
   - `ast.Div` (`/`): `0` (all divisions are exact `//` preceded by divisibility assertions).
   - `ast.Pow` (`**`): `0`.
   - `pow()` calls: 1 call at L174 (`pow(A[rk][c], p - 2, p)` with certified prime `p = 1000003`, positive exponent `1000001`, modular integer inversion only).
   - Checked the 2-fold symmetry optimization in `verify.py` L334 & L370 (`if tau[1] > tau[2]: continue`, dividing by `-5`): verified algebraically via the even permutation `(1 2)(3 4)` (which negates both row and column orders of the $3 \times 3$ minor and swaps the two $1 \times 1$ minors, leaving the summand invariant) AND numerically against the full 120-term sum.
3. **Independent From-Scratch Re-Verification (run in `/tmp` and removed):**
   - Independently re-implemented and passed all identities with 1-indexed coordinates, full 120-term $(Q_5)_1$ (480 / 660 / 444 terms matching Check 7), exact orbit-monomial sum checks $\binom{20+d-1}{d}$ for $d = 3, 4, 5, 6$, independent modular rank certification modulo a different prime $p = 999983$ with an independent RNG (`random.Random(2026)`), random-witness $t$-degree checks confirming $f_{\min}(P_6) = 4, f_{\min}(Q_5) \le 3, f_{\min}(R_6) \le 3$, and full 120-term exact integer evaluations at both $q = 2$ ($7 \times 7$) and $q = 3$ ($8 \times 8$) including singular $D$ of rank $1$ and $2$ as well as rank-$(2+q)$ vanishing.
4. **Repository Hygiene:**
   - Zero `.pdf`, `.tex`, `__pycache__`, or `.pyc` files in `targets/gesmundo-1310.1362-weneedconj/`.

---

## 4. Non-Blocking Editorial Citation Notes (Optional Polish)

Neither item affects any mathematical claim, the verbatim statement of Conjecture `weneedconj`, or any verification step, but both can be tidied before final publication in `RESULTS.md`:

1. **Proposition number `3.2.1` vs. `3.3.1`:** In `matrigidfinal.tex`, Section 3 has `\subsection{First examples}` (§3.1, L1677), `\subsection{Case $r=1$}` (§3.2, L1803), and `\subsection{Case $r=2$}` (§3.3, L1980), so the proposition at L1983–1997 is **Proposition 3.3.1** (not Proposition 3.2.1; the cited line numbers `L1983–1997` and formula are already exact). Occurs in `TARGET.md` L37, `COUNTEREXAMPLE.md` L28, L37, L39, L81, L183, and `verify.py` L6, L251, L499, L515.
2. **Journal citation typo in `verify.py` docstring (L3):** `verify.py` L3 says `Found. Comput. Math. 17:599-635, 2017`; the published citation (correctly stated in `TARGET.md` L2 and `COUNTEREXAMPLE.md` L4) is `Found. Comput. Math. 16(3):599-635, 2016`.
