# Blind Adversarial Audit Report: `erickson-dmtcs464-ortho-halving-hyperplanes`

- **Auditor:** `n2-audit-7` (temporary Neon blind auditor; all 4 files under `notes/` were **not read** in R1 or R2)
- **Date (UTC):** `2026-12-29`
- **Target:** `targets/erickson-dmtcs464-ortho-halving-hyperplanes/`
- **Verdict:** **`PASS`** *(R2 Delta Audit, `2026-12-29`; upgraded from R1 `FAIL` after surgical repair by `n2-audit-11` in `#1723`. **0 blocking defects remain;** both R1 blocking defects B1–B2 and 4 of 5 actionable minor nits (N1–N4) are resolved, and only harmless cosmetic/comment nit N5 in `verify.py` remains (plus residual symbol overloading in N2 and Gate 3 context note N6) so `verify.py` stays byte-identical. Theorem 1 and Lemmas 1–3 are 100% sound and verified; `TARGET.md` SHA-256 digests and verbatim `verify.py` stdout match; ready for `"written proof, internally audited"` and Gate 3 disjoint from G2 `watch-3`.)*
- **Files modified by auditor:** `AUDIT.md` only (`TARGET.md`, `PROOF.md`, `verify.py`, and `notes/` untouched by auditor).

---

## 1. Artifact SHA-256 Hashes

| File | Lines | SHA-256 | Status |
|---|---:|---|---|
| `targets/erickson-dmtcs464-ortho-halving-hyperplanes/TARGET.md` | 66 | `2d5ac38dfd2fdb7b886b7b927f893dd4a8737a26a06d961acab9d62b2a9bbd9c` | R2 audited, unmodified by auditor (R1: 66 lines, `08fc0245b553cc6fef8ed9397f797ca523e7ac5e310a6cb63a274fc9fc89e8b0`) |
| `targets/erickson-dmtcs464-ortho-halving-hyperplanes/PROOF.md` | 197 | `5ce44759e61cd6ab4152c03716380653ec9965ed780b8f91b2a6de73cd47805e` | R2 audited, matches `TARGET.md:58`, unmodified by auditor (R1: 196 lines, `2126d674233a6d7cefa20d8eabcb79b8cb1b64dbee0da6454e0cf89167b4d9c5`) |
| `targets/erickson-dmtcs464-ortho-halving-hyperplanes/verify.py` | 379 | `b2d8f58205cfa11751324bdb0cddf9399eb6743170d2a902b1ed01a0124a6d69` | Byte-identical to R1, re-executed, matches `TARGET.md:59`, unmodified |
| VoR PDF `https://dmtcs.episciences.org/464/pdf` (fetched to scratch) | 10 pp. (`170,905` B) | `d9dc1ea71272c25bf2f547c54d38232cbd48fcf840947b58d9b2830476154773` | Read directly (matches `TARGET.md:9, 24`) |
| `targets/erickson-dmtcs464-ortho-halving-hyperplanes/notes/check-1.md` | — | `2778b7497702427667edb6edeeb16b3e1142ecec602ba29fe304aa6fa087fadd` | **Not read** (blind audit) |
| `targets/erickson-dmtcs464-ortho-halving-hyperplanes/notes/flash-second-look-scout-4.md` | — | `4a4d761cb1a685253bfb040051da78f97a0b60731209ab73a51c0d12c303df18` | **Not read** (blind audit) |
| `targets/erickson-dmtcs464-ortho-halving-hyperplanes/notes/novelty-g2-watch-3.md` | — | `f3f5648caae288bafbcf8609a8919112280363b3531f52b2762ca6bec0a6ddf7` | **Not read** (blind audit) |
| `targets/erickson-dmtcs464-ortho-halving-hyperplanes/notes/screen-verify.py` | — | `e6560d64663afdfbdeed056fd5f7cd311698928792f1f9ce9cf4548548543193` | **Not read** (blind audit) |

---

## 2. Verbatim Primary-Source Verification (DMTCS VoR PDF)

Fetched `https://dmtcs.episciences.org/464/pdf` (`170,905` bytes, `10` pages = `pp. 45–54`, SHA-256 `d9dc1ea71272c25bf2f547c54d38232cbd48fcf840947b58d9b2830476154773`) and inspected rendered pages 1–3 and 6–10 directly:

- **Metadata (p. 1 / p. 45):** *Centerpoint Theorems for Wedges*, Jeff Erickson, Ferran Hurtado, and Pat Morin, *Discrete Mathematics and Theoretical Computer Science*, DMTCS vol. **11:1**, 2009, 45–54; `received July 3, 2008, revised December 2, 2008, accepted November 11, 2008.` Exact match with `TARGET.md:4, 23` (18.1 years since acceptance).
- **Open Problem 4 (p. 9 / p. 53, under Section 5 *Conclusions*):**
  > 4. In $\mathbb{R}^2$ any pair of orthogonal halving lines partitions the plane into four quadrants such that the number of points in opposite quadrants is equal. In $\mathbb{R}^3$, Fekete and Meijer [8] showed the existence of $3$ orthogonal halving planes with the same property. This raises the following question: Given a set $S$ of $n$ points in $\mathbb{R}^d$ is it the case that we can always find an arrangement of $d$ mutually orthogonal halving hyperplanes of $S$ such that cells with opposite sign vectors in the arrangement contain the same number of points of $S$?
  **Exact character-for-character verbatim match** with `TARGET.md:29` (and the question sentence matches `PROOF.md:6` verbatim).
- **Halving definition equivalence (p. 3 / p. 47):** The paper defines a halving line as one where *"each of the 2 closed halfplanes bounded by $\ell$ contains at least $\lceil n/2 \rceil$ points of $S$."* For a hyperplane $H$ partitioning $S$ into $H^+, H, H^-$, $|(H^+ \cup H) \cap S| = n - |H^- \cap S| \ge \lceil n/2 \rceil \iff |H^- \cap S| \le \lfloor n/2 \rfloor \iff |H^- \cap S| \le n/2$ (by integrality), matching `PROOF.md:20–21` identically for both even and odd $n$ (and the midpoint tie-break convention for even $n$ is a strict subset).
- **Concurrence & scope:** In $\mathbb{R}^d$, any $d$ mutually orthogonal affine hyperplanes $\{u_i \cdot x = t_i\}$ have invertible normal matrix $U$, hence meet at a unique point $U^T t$ and induce $2^d$ orthants indexed by $\{-1, +1\}^d$. Disproving all $d \ge 5$ resolves the universal question negatively while accurately leaving $d = 4$ open (`TARGET.md:65`, `PROOF.md:10, 192`).
- **Ref. `[8]` (p. 10 / p. 54):** S. P. Fekete and H. Meijer, *On minimum stars and maximum matchings*, *Discrete and Computational Geometry*, 23:389–407, 2000.

---

## 3. R1 Blocking Defects (All Resolved in R2)

> **Status (R2):** Both B1 and B2 were cleanly resolved by `n2-audit-11` (`#1723`); see §9 for the full R2 delta check. Neither affected the truth of Theorem 1 or the proof strategy.

### B1. Sequential general-position placement gap for $q \le d$ and measure-zero rationale (`PROOF.md:154`)
- `PROOF.md:154` states: *"when choosing the $q$-th point, the previously chosen $q - 1$ points determine at most $\binom{q-1}{d}$ proper affine hyperplanes, whose union has Lebesgue measure $0$ (and misses a dense set of rational points in $\mathrm{int}(Q_r)$). Thus we may pick each new point in $\mathrm{int}(Q_r) \cap \mathbb{Q}^d$ outside all such hyperplanes (and distinct from prior points). Hence $S \subset \mathbb{Q}^d$ has even cardinality $n$ and is in general position."*
- **Issue 1 ($q \le d$):** For $q = 3, \dots, d$ (with $d \ge 5$), $\binom{q-1}{d} = 0$, so avoiding only hyperplanes spanned by $d$-tuples and distinctness permits choosing $3$ distinct collinear points $p_1, p_2, p_3$; then $\{p_1, \dots, p_5\}$ spans an affine subspace of dimension $\le 3$ rather than a unique hyperplane, and *every* choice of $p_6$ puts $\{p_1, \dots, p_6\}$ in an affine hyperplane, violating general position.
- **Issue 2 (measure zero vs $\mathbb{Q}^d$):** Having Lebesgue measure $0$ does not by itself imply avoiding $\mathbb{Q}^d$ (since $\mathbb{Q}^d$ itself has measure $0$). What guarantees a rational point in $\mathrm{int}(Q_r)$ is that each proper affine subspace is **closed with empty interior**, so a finite union of them is closed with empty interior; its complement in the nonempty open box $\mathrm{int}(Q_r)$ is nonempty and open, hence intersects dense $\mathbb{Q}^d$.
- **Minimal fix:** State that when picking the $q$-th point ($q = 1, \dots, n$), we maintain inductively that every subset of size $\le d$ is affinely independent by avoiding the finite union $\bigcup_{T \subseteq S_{q-1},\, 1 \le |T| \le d} \mathrm{aff}(T)$ of proper affine subspaces of dimension $\le d - 1$ (equivalently, for $q \le d$ avoid the affine span of the $q - 1$ prior points so the first $d$ points are affinely independent, and for $q > d$ avoid the $\binom{q-1}{d}$ hyperplanes spanned by $d$-subsets). Since each proper affine subspace is closed with empty interior, their finite union is closed with empty interior, so its complement in $\mathrm{int}(Q_r)$ is nonempty and open and therefore contains a point of $\mathbb{Q}^d$.

### B2. $\bigl|\sum_{j=1}^m u_j\bigr|$ vs $\sum_{j=1}^m |u_j|$ on $(-\eta_1, \eta_1)^m$ (`PROOF.md:114–118`)
- `PROOF.md:114` writes: *"For any $u \in (-\eta_1, \eta_1)^m$, we have $\bigl|\sum_{j=1}^m u_j\bigr| < m \eta_1 = \frac{h(1)}{4} < \frac{1}{4}$, and since $|h(r)| < 1$: $H_i(u, U, -1) > \bigl(1 - \frac{h(1)}{4}\bigr) h(1) - \frac{h(1)}{4}$..."*
- Because coordinates $u_j$ may be negative on $(-\eta_1, \eta_1)^m$, bounding $\bigl|\sum_{j=1}^m u_j h(u_i \cdot a_j \pm 1)\bigr| \le \sum_{j=1}^m |u_j|$ (lines 115–116) and $\bigl|\sum_{j=1}^m u_j h'(u_i \cdot a_j - t_i)\bigr| \le \sqrt{2/\pi}\sum_{j=1}^m |u_j|$ (line 118) requires the $\ell_1$ bound $\sum_{j=1}^m |u_j| < m \eta_1 = \frac{h(1)}{4}$, not merely $\bigl|\sum_{j=1}^m u_j\bigr| < \frac{h(1)}{4}$ (for instance, $\sum u_j = 0$ does not bound a weighted sum).
- **Minimal fix:** Replace $\bigl|\sum_{j=1}^m u_j\bigr| < m \eta_1$ at `PROOF.md:114` with $\bigl|\sum_{j=1}^m u_j\bigr| \le \sum_{j=1}^m |u_j| < m \eta_1 = \frac{h(1)}{4} < \frac{1}{4}$ (which holds immediately from $u \in (-\eta_1, \eta_1)^m$ and makes lines 115, 116, and 118 follow directly).

---

## 4. Minor Nits (Non-Blocking; N1–N4 Resolved in R2)

- **N1 (`PROOF.md:28`):** The odd-cardinality note ("Adding any single point to $S$...") is mathematically valid for breaking opposite-orthant balance (since $|H_i^+ \cap S'| \le (n+1)/2 \implies |H_i^+ \cap S| \le n/2$ by integrality, and either $p \in O_s \cup O_{-s}$ dropping the open gap by $\le 1$ while $|S' \cap \bigcup H_i| \le d^2$, or $p \notin O_s \cup O_{-s}$ preserving open gap $> d^2 + 1$ while $|S' \cap \bigcup H_i| \le d^2 + 1$), though if $S \cup \{p\}$ is also required to be in general position, $p$ should be chosen outside the $\binom{n}{d}$ hyperplanes spanned by $d$-subsets of $S$.
- **N2 (`PROOF.md:19–22, 110–119, 128–129, 150, 178`):** Minor symbol overloading: `H_i` denotes both the hyperplane `H_i(U, t)` and the function `H_i(u, U, t)` (with scalar third arguments `-1, +1, t_i` at lines 115–119); `s` denotes both sign vectors (lines 18, 178) and cube side length `2R'/M` (lines 150–162); `r` denotes both $\dim Z$ (line 128) and the cube index (line 152). Also, at lines 128–129, explicitly noting $r \ge \binom{d}{2} > 0$ (since $\mathrm{rank}(M(U)) = K \implies m \ge K$) and "if $Z \neq \emptyset$" avoids any edge case on $(-1, 1)^r$.
- **N3 (`PROOF.md:132`):** Uses attainment of $\min_{U \in O(d)} \max_{s \in S_+} |\mu(O_s(U, t(U))) - \mu(O_{-s}(U, t(U)))|$ (continuity of this map is proved via dominated convergence three lines later at line 137).
- **N4 (`PROOF.md:3, 191–195`):** Line 3 writes `&` instead of `and` in the *DMTCS* journal title; line 195 omits *Discrete and Computational Geometry*, 23:389–407, 2000 for Fekete–Meijer `[8]`; the `## Scope` section at lines 189–196 does not repeat `TARGET.md:19, 66`'s statement that the proof is not externally peer-reviewed and not Lean-formalized (nor mention `verify.py` / `TARGET.md`).
- **N5 (`verify.py:15, 18, 22, 30–33, 251, 289, 320, 356`):**
  - Line 22: unused `import sys`.
  - Lines 30–33: `ast.Invert` and `ast.MatMult` are not in `banned_ops` (neither is used: `unops=['Not', 'USub']`, `binops=['Add', 'Mult', 'Sub']`).
  - Line 15 docstring says "verified exhaustively across integer hyperplane families in 2D ($M = 5$) and 3D ($M = 4$)" — tests 7 fixed normals (133 hyperplanes) in 2D and 6 fixed normals (101 hyperplanes) in 3D, and for `u = (1, -1)` at `M = 5`, `range(-2*u_sum, 5*u_sum + 1)` starts at `-4`, omitting the corner-touching offset `t = -5` (`u · (0, 5) = -5`, 1 cube hit).
  - Line 18 docstring / line 320 comment say "all discretization inequalities in Theorem 1" — checks one example tuple `(d=5, eps0=64/1024, gam0=128/1024, N=100000)` at 3 `n_val` values `(99805, 100000, 100097)` without instantiating `R'`, `M`, or `m_r`.
  - Line 251 comment says `[-M, M]^d (scaled s = 2)` whereas line 255 uses `[0, M]^d` with `s = 1` (equivalent by scaling/translation).
  - Line 356 comment has a typo `4*S*|E_cnt/n - mu| <= 5*eta*S` (RHS should be `5*eta`, since `eta` already denotes the numerator of `eta/S`).
- **N6 (`TARGET.md:63` / related work):** Musin (`arXiv:2603.18550v5`) proves lower bounds for $n$-wise equipartition by $k$ mutually orthogonal hyperplanes using a closely related Walsh-coordinate + parametric transversality argument on a Gaussian base measure (though for $\mathcal{I} = \{1 \le |I| \le n\}$, not odd characters $\mathcal{I}_{\mathrm{odd}}$; failing $n$-wise equipartition does **not** imply failing opposite-orthant balance). Also note for Gate 3: OpenAlex `W1496438519` reports `cited_by_count=7` (incl. `2026:1` and `2021:1`), vs Semantic Scholar `5` (whose undated citer `Existence of majority equilibria with non-ordered preferences` by Crès–Tvede, 2025/2026, concerns spatial voting wedge spreads).

---

## 5. Line-by-Line Mathematical Audit Summary

- **Lemma 1 (`PROOF.md:46–63`):** $K = 2^{d-1} - d > \binom{d}{2}$ for all $d \ge 5$ (base $11 > 10$; step $2^{d-1} - 1 > d$). Exact decomposition $c_I(\mu, U, t) = \sum_{s \in S_+} \chi_I(s)(\mu(O_s) - \mu(O_{-s}))$ for odd $I$ and $2^{d-1}$ bound. Exact.
- **Lemma 2 (`PROOF.md:67–93`):** $h(r) = \int_{-\infty}^\infty \mathrm{sgn}(z)\varphi_1(z-r)\,dz = \sqrt{2/\pi}\int_0^r e^{-y^2/2}\,dy \in (-1, 1)$, $C^\infty$, odd, strictly increasing, $h(0) = 0$, $h'(r) = 2\varphi_1(r) > 0$. Minimal-cardinality evaluation at $a = U^T y \in [-1, 1]^d$ ($\|a\|_\infty \le \|y\|_2 = \sqrt{|I_0|/d} \le 1$) gives $F(U, \alpha) > 0$ on compact $O(d) \times S^{K-1}$; uniform continuity of $G$ on compact $O(d) \times S^{K-1} \times [-1, 1]^d$ and midpoint Riemann sum on $m = L^d$ subcubes gives $\sum_{j=1}^m G(U, \alpha, a_j) \ge m c_0 / 2^{d+1} > 0$, so $\mathrm{rank}(M(U)) = K$ for all $U \in O(d)$. Exact.
- **Lemma 3 (`PROOF.md:97–137`):** Orthogonal change of variables $y = Ux$ and Fubini yield exact $C^\infty$ closed forms for $H_i$ and $\tilde{c}_I$. On $(-\eta_1, \eta_1)^m$ with $\eta_1 = h(1)/(4m)$, unique root $t_i(u, U) \in (-1, 1)$ is $C^\infty$ by the Implicit Function Theorem (diagonal Jacobian with entries $< -\frac{1}{8}\sqrt{2/\pi} < 0$; subject only to B2 at line 114 for writing $|\sum u_j|$ instead of $\sum |u_j|$), with $t(0, U) = 0$ and global uniqueness for $u \in (0, \eta_1)^m$. At $u = 0$, $\partial \tilde{c}_I / \partial t_k(0, U, 0) = 0$ (since $|I| \ge 3 \implies |I \setminus \{k\}| \ge 2$) and $D_u c(0, U) = M(U)$ has rank $K$; compactness of $O(d)$ gives $\eta_0 \in (0, \eta_1) \subset (0, 1/m)$ with full rank $K$ on $W = (0, \eta_0)^m \times O(d)$. Regular Value Theorem yields $Z = (c|_W)^{-1}(0)$ empty or smooth second-countable of dimension $r = m + \binom{d}{2} - K \le m - 1 < m$; Lipschitz image on compact cubes in $B \times \{0\}^{m-r}$ gives $\mathcal{L}^m(\pi(Z)) = 0$. Picking $u^* \in (0, \eta_0)^m \setminus \pi(Z)$ yields $\varepsilon_0 \in (0, 1]$, and DCT + compactness of $O(d) \times [-R, R]^d$ + global median uniqueness yields median stability (2). Exact (subject to B2).
- **Theorem 1 (`PROOF.md:141–186`):** Parameter hierarchy ($\eta \le 1/16$, $R', M, N$), even-cardinality rounding $n \in \{n_0, n_0+1\}$ with $n \ge N/2$ and $|1 - n/N| \le \eta/2$, Cauchy–Schwarz cube–hyperplane intersection bound $\le (d+2)M^{d-1}$ (indeed $\le (d+1)M^{d-1}$), lower/upper counts for any open halfspace or open orthant giving $||E \cap S|/n - \mu(E)| \le 5\eta/4 < 2\eta$, halving offset perturbation $|\mu(H_i^+) - 1/2| < \gamma_0$, and final imbalance $||O_s \cap S| - |O_{-s} \cap S|| > (\varepsilon_0/4)n \ge (\varepsilon_0/8)N > d^2$, surviving $|S \cap \bigcup_{i=1}^d H_i| \le d^2$ for open orthants, closed orthants, and arbitrary boundary assignment. Exact (subject to B1 at line 154).

---

## 6. Author Verifier Execution (Verbatim)

Command:
```bash
.venv/bin/python -B -W error -u targets/erickson-dmtcs464-ortho-halving-hyperplanes/verify.py
```

- **Exit code:** `0`
- **Stderr:** empty (`0` bytes)
- **Verbatim stdout** (matches `TARGET.md:48–54` verbatim):
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=['Add'] unops=['Not', 'USub'] fconsts=0 open_calls=1 nodes=2629
DIM_COUNTS_OK d2_4=non_obstruct d5=11>10 d5_30=strict_obstruct
CHARACTER_MOMENTS_OK dims=2,3,4,5 odd_d5=16 I_d5=11
DERIV_AND_TRIANG_OK I_5=11 total_exp=35 upper_triangular=True
CUBE_BOUND_OK 2d_checked=133 2d_max=13 2d_cap=20 3d_checked=101 3d_max=44 3d_cap=80
DISCRETIZATION_ALG_OK d=5 d_sq=25 N=100000 eta=4/1024 all_bounds_exact=True
ALL_CHECKS_PASSED
```

---

## 7. Independent Clean-Room Sanity Checks

Executed from scratch outside the repository (in the conversation scratch directory) under `.venv/bin/python -B -W error -u` (`0.49s` total, exit `0`, zero warnings):

1. **$h(r)$ identity:** Simpson quadrature of $\int \mathrm{sgn}(z)\varphi_1(z-r)\,dz$ vs $\mathrm{erf}(r/\sqrt{2})$ across 7 values in $[-2.3, 2.5]$: `CLEAN_H_OK`.
2. **Dimension counts:** Verified $2^{d-1} - d \le \binom{d}{2}$ for $d = 1..4$ and $> \binom{d}{2}$ for $d = 5..199$: `CLEAN_DIM_OK d=1..199`.
3. **Walsh–Hadamard orthogonality & parity identity:** Exact `Fraction` check for $d = 2..7$: `CLEAN_WH_OK d=2..7`.
4. **Lemma 2 & Lemma 3 at $d = 5$:** On the $L = 3$ grid (`243` points in $[-1, 1]^5$), verified Cholesky positivity of $M(U)M(U)^T$ across 30 random $U \in O(5)$ (`min_chol=1.497e-03`); verified $D_u c(0, U) = M(U)$ via central finite differences with a bisection median solver `t(u, U)` (`fd_err=1.016e-11`); verified lines 115, 116, and 118 across 50 random mixed-sign $u \in (-\eta_1, \eta_1)^{15}$: `CLEAN_L2_L3_OK min_chol=1.497e-03 fd_err=1.016e-11`.
5. **Exact cube–hyperplane bound:** Random integer normals (incl. negatives) across full `[glo, ghi]` ranges plus exact midpoint diagonals for $(d, M) \in \{(2, 7), (3, 5), (4, 3), (5, 2)\}$: `CLEAN_CUBE_OK` (`19/28`, `70/125`, `71/162`, `32/112`).
6. **Exact `Fraction` discretization inequalities:** Verified worst-case boundary values `(eps0, gam0)` and extreme `n_lo, n_hi`: `CLEAN_DISC_EXACT_OK`.
7. **`verify.py` range check:** Confirmed `u = (1, -1)` at `M = 5` attains `lo = -5 < -4 = -2*u_sum`: `CLEAN_VERIFY_RANGE_NOTE confirmed lo=-5 < -2*u_sum=-4`.

---

## 8. Non-Claims & Scope Caveats

1. **Not external peer review; not formally verified:** This is an internal blind audit supported by finite exact and numerical sanity checks. No part of `PROOF.md` is formalized in Lean 4 or another proof assistant.
2. **Primary-source edition checked:** Verified directly against the published *DMTCS* VoR PDF at `https://dmtcs.episciences.org/464/pdf` (`170,905` bytes, SHA-256 `d9dc1ea7...`). The HAL record API (`hal-00988186`) was not separately queried.
3. **Novelty not exhaustively certified by this audit:** Bounded checks (Semantic Scholar `5` citers of `10.46298/dmtcs.464`, direct inspection of citer `arXiv:1506.06610v2`, Roldán-Pensado & Soberón's mass-partition survey `arXiv:2010.00478v3`, Musin `arXiv:2603.18550v5`, Soberón `arXiv:2608.23312v2` abstract, arXiv API queries, and `search_web`) found no prior resolution of Open Problem 4. Note: OpenAlex `W1496438519` reports `cited_by_count=7` (including `2026:1` and `2021:1`), and the OpenAlex citer-list endpoint returned HTTP 429 (daily IP budget exhausted); `notes/novelty-g2-watch-3.md` was intentionally left unread to preserve blindness. Gate 2/3 novelty clearance rests with the dedicated watchers (Gate 3 must be disjoint from `watch-3`, and should check the 2021/2026 OpenAlex citers and confirm no overlap with Musin `2603.18550v5`'s $n$-wise equipartition bounds).
4. **Open case $d = 4$:** Only $d \ge 5$ is settled (disproved); $d = 4$ and $n_{\min}(d)$ remain open, as accurately stated in `TARGET.md:65` and `PROOF.md:192`.
5. **Clean-room script & downloaded VoR PDF:** Stored only in the conversation scratch directory and not added to the repository.

---

## 9. R2 Delta Audit (`2026-12-29`) — **Verdict: `PASS`**

Re-audited the full word-level `git diff` across `PROOF.md` and `TARGET.md` following `n2-audit-11`'s surgical repair (`#1723`; re `#1713`/`#1714`), confirmed all SHA-256 digests and line counts, confirmed `verify.py` and all 4 files under `notes/` remained byte-identical (and `notes/` remained unread), and re-executed `verify.py` directly.

### 9.1 Resolution of R1 Findings

- **B1 — RESOLVED (`PROOF.md:154`):** Now maintains inductively that every subset of $S_{q-1}$ of size $\le d + 1$ is affinely independent by avoiding $\bigcup_{T \subseteq S_{q-1},\, 1 \le |T| \le d} \mathrm{aff}(T)$ (a finite union of proper affine subspaces of dimension $\le d - 1$, hence closed with empty interior, and containing all points of $S_{q-1}$ via $|T| = 1$). Its complement in the nonempty open cube $\mathrm{int}(Q_r)$ is nonempty and open, hence meets dense $\mathbb{Q}^d$. Verified the inductive step ($T \cup \{p_q\}$ affinely dependent with $T$ affinely independent forces nonzero coefficient on $p_q$, hence $p_q \in \mathrm{aff}(T)$) and base case $q = 1$ ($S_0 = \emptyset$).
- **B2 — RESOLVED (`PROOF.md:114`):** Added $\le \sum_{j=1}^m |u_j|$ before $< m\eta_1 = \frac{h(1)}{4} < \frac{1}{4}$, rigorously justifying lines 115, 116, and 118 for mixed-sign $u \in (-\eta_1, \eta_1)^m$.
- **N1 — RESOLVED (`PROOF.md:28`):** Specifies choosing the added point $p \in \mathbb{Q}^d \setminus \bigcup_{T \subseteq S,\, 1 \le |T| \le d} \mathrm{aff}(T)$ to preserve general position (and distinctness via $|T| = 1$), notes every halving hyperplane of $S \cup \{p\}$ remains halving for $S$ since $n$ is even, and notes choosing $\frac{\varepsilon_0}{8} N > d^2 + 1$.
- **N2 — PARTIALLY RESOLVED (`PROOF.md:129`):** Explicitly notes $r \ge \binom{d}{2} > 0$ (since $\mathrm{rank}(M(U)) = K \implies m \ge K$) and separates the $Z = \emptyset$ and $Z \ne \emptyset$ cases. Harmless, unambiguous symbol overloading (`H_i`, `s`, `r`) remains.
- **N3 — RESOLVED (`PROOF.md:131`):** Explicitly notes continuity and compactness-attainment of $\min_{U \in O(d)} \max_{s \in S_+} |\mu(O_s(U, t(U))) - \mu(O_{-s}(U, t(U)))|$ via continuity of $t$ and the DCT argument in (2).
- **N4 — RESOLVED (`PROOF.md:3, 193, 196`):** Changed `&` to `and` in the *DMTCS* journal title (`L3`); added `**Verification and status (non-claims):**` bullet matching `TARGET.md` (`L193`); completed the Fekete–Meijer 2000 *DCG* **23**, 389–407 citation (`L196`).
- **Remaining harmless minor nits (non-blocking):** **N5** (`verify.py` unused `import sys`, comment/docstring wording, `u = (1, -1)` missing `t = -5`, `5*eta*S` comment typo, intentionally untouched so `verify.py` stays byte-identical), unambiguous symbol overloading in **N2**, and Gate 3 context note **N6** (Musin `2603.18550v5` & OpenAlex `W1496438519` `cbc=7`).

### 9.2 Hash & Receipt Consistency

- `TARGET.md:58` records `PROOF.md` SHA-256 `5ce44759e61cd6ab4152c03716380653ec9965ed780b8f91b2a6de73cd47805e` — **exact match**.
- `TARGET.md:59` records `verify.py` SHA-256 `b2d8f58205cfa11751324bdb0cddf9399eb6743170d2a902b1ed01a0124a6d69` — **exact match** (byte-identical to R1).
- All 4 files under `notes/` have SHA-256 digests identical to R1 (untouched, unread).
- No regressions introduced by any hunk of the diff.

### 9.3 R2 Author Verifier Execution (Verbatim)

Command:
```bash
.venv/bin/python -B -W error -u targets/erickson-dmtcs464-ortho-halving-hyperplanes/verify.py
```

- **Exit code:** `0`
- **Stderr:** empty (`0` bytes)
- **Verbatim stdout** (matches `TARGET.md:48–54` and R1 verbatim):
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=['Add'] unops=['Not', 'USub'] fconsts=0 open_calls=1 nodes=2629
DIM_COUNTS_OK d2_4=non_obstruct d5=11>10 d5_30=strict_obstruct
CHARACTER_MOMENTS_OK dims=2,3,4,5 odd_d5=16 I_d5=11
DERIV_AND_TRIANG_OK I_5=11 total_exp=35 upper_triangular=True
CUBE_BOUND_OK 2d_checked=133 2d_max=13 2d_cap=20 3d_checked=101 3d_max=44 3d_cap=80
DISCRETIZATION_ALG_OK d=5 d_sq=25 N=100000 eta=4/1024 all_bounds_exact=True
ALL_CHECKS_PASSED
```
