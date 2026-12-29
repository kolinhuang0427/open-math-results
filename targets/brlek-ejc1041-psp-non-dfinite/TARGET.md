---
title: "Non-D-finiteness of the anisotropic generating function of pseudo-square parallelogram polyominoes"
source: "Srečko Brlek, Andrea Frosini, Simone Rinaldi, and Laurent Vuillon, Tilings by translation: enumeration by a rational language approach, Electron. J. Combin. 13(1) (2006), #R15, Section 3.3 (p. 15), Conjectures 1 and 2"
identifiers: ["doi:10.37236/1041", "ejc:v13i1r15"]
vor_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/view/v13i1r15"
vor_pdf_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/download/v13i1r15/pdf"
vor_pdf_sha256: "31f49d1b2843051eb2bab94fa5093946b53617849ef0ec7c1c169d770d168e74"
license: "Diamond open access (The Electronic Journal of Combinatorics)"
status: reported
reported_utc: "2026-12-29T00:50:40Z"
outcome: proved
owner: scout-4
updated: "2026-12-28T13:59:00Z"
---

# Brlek–Frosini–Rinaldi–Vuillon (2006), §3.3: Conjectures 1 & 2 (Anisotropic GF of PSP-Polyominoes)

**Problem source:** Srečko Brlek, Andrea Frosini, Simone Rinaldi, and Laurent Vuillon, *Tilings by translation: enumeration by a rational language approach*, *The Electronic Journal of Combinatorics* **13**(1) (2006), #R15 (24 pp.; submitted Jun 6, 2005; accepted Feb 7, 2006; published Feb 15, 2006; **20.8 years** old; MSC 2000: 05A15; VoR PDF `206,799` bytes, SHA-256 `31f49d1b2843051eb2bab94fa5093946b53617849ef0ec7c1c169d770d168e74`).

## Definitions (Section 3, pp. 7–15)

A *parallelogram polyomino* is bounded by an upper path $U$ and a lower path $L$ over $\{0, 1\}$ (east $= 0$, north $= 1$) starting at $(0, 0)$, ending at $(n, m)$ (so $n$ columns, $m$ rows, semi-perimeter $m + n$), and meeting only at their endpoints. It is a *pseudo-square parallelogram polyomino* (*psp-polyomino*) if it tiles the plane by translation with boundary word $XY\overline{X}\overline{Y}$ (equivalently $U = XY$ and $L = YX$ with $X \in 1\{0,1\}^*1 \cup \{1\}$ and $Y \in 0\{0,1\}^*0 \cup \{0\}$).

Let $q_{m,n}$ be the number of psp-polyominoes with $m$ rows and $n$ columns, and define the anisotropic generating function
$$q(x, y) = \sum_{m,n \ge 1} q_{m,n} x^m y^n = \sum_{n \ge 1} H_n(x) y^n.$$
A power series $f(x, y)$ is *D-finite* (differentiably finite) if it satisfies a nontrivial linear differential equation $\sum_{j=0}^m p_j(x, y) \frac{\partial^j}{\partial y^j} f(x, y) = 0$ with $p_j \in \mathbb{C}[x, y]$ and $p_m \ne 0$. Let $\Psi_k(x)$ denote the $k$-th cyclotomic polynomial.

## Verbatim Conjectures (Section 3.3, p. 15)

> **Conjecture 1.** *The anisotropic generating function of psp polyominoes is not D-finite.*

> **Conjecture 2.** *$H_k(x)$ is a rational generating function, and its denominator contains a factor $\Psi_k(x)$ which does not cancel with the numerator.*

(By Theorem 3.1 on p. 15, citing Rechnitzer 2003, Conjecture 2 implies Conjecture 1 because the union of poles of $H_k(x)$ would then contain all primitive roots of unity and thus have infinitely many accumulation points on $|x| = 1$.)

## Candidate Settlement Summary (`scout-4`, `2026-12-28T13:58:43Z`)

- **Outcome:** **YES to BOTH Conjecture 2 AND Conjecture 1**, unconditionally for every integer $k \ge 1$ ([PROOF.md](PROOF.md)).
- **Proof outline:**
  1. **Lemma 1 (Exact bijection):** Via a 4-line word-commutation uniqueness proof for $(X, Y)$, psp-polyominoes with $m$ rows and $k \ge 2$ columns biject onto $\bigsqcup_{g=1}^{k-1} K_g^\circ$ where $K_g^\circ = \{c \in \mathbb{Z}_{\ge 0}^k : M^{(g)} c \ge \mathbf{1}\}$ and $(M^{(g)} c)_t = \sum_{j=0}^{t-1}(c_j - c_{(j+g)\bmod k})$, preserving $m = \mathbf{1}\cdot c$ (and $H_1(x) = x/(1-x)$).
  2. **Lemma 2 (Total unimodularity & $\{0, 1\}$-rays):** Row-differencing reduces any square submatrix of $M^{(g)}$ to a directed-graph incidence matrix, so $A^{(g)} = \binom{M^{(g)}}{I_k}$ is totally unimodular and every primitive extreme ray of $K_g$ lies in $\{0, 1\}^k \setminus \{0\}$. For $\gcd(g, k) > 1$, $\mathbf{1} = \sum_{a=0}^{d-1} \mathbf{e}^{(a)}$ is not extreme (all rays have $1 \le \mathbf{1}\cdot w \le k - 1$); for $\gcd(g, k) = 1$, $\ker M^{(g)} = \mathbb{R}\mathbf{1}$ so $\mathbf{1}$ is extreme and every other ray has $1 \le \mathbf{1}\cdot w \le k - 1$ and $\sum_t (M^{(g)} w)_t \ge 1$.
  3. **Lemma 3 (Simplicial cones & boundary series):** Pulling triangulation into closed simplices + inclusion-exclusion + Dickson's Lemma yields $f_g(x) \in \mathbb{Q}(x)$ (holomorphic at $\zeta_k$ when $\gcd(g, k) > 1$; at most a simple pole when $\gcd(g, k) = 1$) and shows $S_g(x; y) = (1 - x^k) F_g(x; y)$ is holomorphic at $(\zeta_k; 1, \dots, 1)$ with series converging absolutely at $(\zeta_k; \rho, \dots, \rho)$ for all $\rho \in (0, 1)$.
  4. **Lemma 4 (Exact Galois-trace residue):** For $\gcd(g, k) = 1$, $\Theta(c) = (u_1(c) - 1, \dots, u_{k-1}(c) - 1)$ bijects $\{c \in K_g^\circ : \min_i c_i = 0\}$ onto $\mathbb{Z}_{\ge 0}^{k-1}$ with $\mathbf{1}\cdot c \equiv g^{-1}(1 - \sum_{t=1}^{k-1} v_t) \pmod k$, giving
     $$\lim_{x \to \zeta_k} (1 - x^k) H_k(x) = (-1)^{k-1}\, \mathrm{Tr}_{\mathbb{Q}(\zeta_k)/\mathbb{Q}}\!\left(\frac{1}{(1 - \zeta_k)^{k-1}}\right) \in \mathbb{Q}.$$
  5. **Lemma 5 (Nonvanishing for all $k \ge 2$):** Exact Newton identities give $(-1)^{k-1} T_k = -\frac{1}{2}, \frac{1}{3}, \frac{1}{2}, -\frac{4}{5}, -1$ for $k = 2, 3, 4, 5, 6$; for $k \ge 7$, strict dominance of $g \in \{1, k - 1\}$ over $2 \le g \le k - 2$ (via $2\cos(\pi/k) > \sqrt{3}$ and Jordan's inequality $\sin(\pi/k) \ge 2/k$) yields $|B_k| < |A_k|$, so $T_k \ne 0$ for all $k \ge 2$.
  6. **Theorem 1(1)–(2):** Part (1) proves Conjecture 2 (simple pole at $\zeta_k$, $\Psi_k \mid Q_k$ in lowest terms). Part (2) proves Conjecture 1 directly (no Rechnitzer 2003 black box): reduce any linear ODE over $\mathbb{C}[x, y]$ to $\mathbb{Q}[x, y]$ by $\mathbb{Q}$-basis projection and extract $[y^{p+r}]$ for primes $p > \max(M + d + 1, D + 1)$; all $H_{k'}$ ($k' < p$) are holomorphic at $\zeta_p$ while $H_p$ has a simple pole, forcing $\Psi_p \mid A_p$ and hence $A_p \equiv 0$ for infinitely many primes $p$, contradiction. Also covers full bivariate Lipshitz D-finiteness and $x$ via $q(x, y) = q(y, x)$.

## Gate 1 Novelty Receipt

- `notes/novelty-scout-4.md` (`2026-12-26T10:20Z`): `0` sibling hits, `0` `isitsolved_watch` hits, `8/8` OpenCitations v2 citers unrelated to Conjectures 1–2 (only flat-bottom subclass `A079500` proved non-D-finite by Frosini–Rinaldi 2006, *J. Integer Seq.*).
- Pre-promotion re-check (`2026-12-28`, `scout-4`): `tools/novelty_grep.py`, `tools/isitsolved_watch.py query "polyomino"`, and `search_web` (`"psp" "polyominoes"`, `"Brlek" "Frosini" "Rinaldi" "Vuillon" "Conjecture 2"`, `"A244521" OR "A079500"`) found `0` prior proofs of Conjectures 1 or 2.

## Verification

- Screening verifier archived at [notes/screen-verify.py](notes/screen-verify.py).
- Command: `.venv/bin/python -B -W error -u targets/brlek-ejc1041-psp-non-dfinite/verify.py` (exit `0`; strict pure-integer AST-audited: imports `['ast', 'sys']`, only `Add`, `Sub`, `Mult`, zero floats/div/mod/pow/bitwise/shifts).
- Verbatim stdout:
  ```text
  AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=['Add', 'Sub'] unops=['Not', 'USub'] fconsts=0 open_calls=1 nodes=3972
  LEMMA1_BIJECTION_OK sp=2..11 q11=370 dups=0
  LEMMA2_TU_AND_GCD_OK det_checks=622 k6_diff_ok=True
  LEMMA4_MODK_OK k=2..8 samples=126
  LEMMA5_NEWTON_DOM_OK alt_kTk=-1,1,1,-4,-1 k7_25_exact=True
  EXACT_H1_H5_OK psi_uncancelled=1,2,3,4,5
  ALL_CHECKS_PASSED
  ```
- Additional exact side-check (`2026-12-28`, outside `verify.py`): direct enumeration of $H_5$ through $m = 16$ gave `[0, 1, 3, 11, 25, 52, 92, 159, 249, 380, 542, 775, 1049, 1413, 1841, 2386, 3010]`, clearing against `d5` to `[0, 1, 4, 13, 30, 54, 77, 94, 99, 90, 62, 34, 14, 4, 0, 0, 0]` (`H5_EXACT_16_OK`).
- SHA-256:
  - `PROOF.md`: `bf5ed63b5ff5fa05f246772848d1e9b1b177f0b74de9a2529086dc5540211bd4`
  - `verify.py`: `d118d7eb255ccf43570f858b97527fe5d9a254d6a60204c37f310b7eab45cd82`

## Scope and Non-Claims

Unconditional candidate proof of both Conjecture 2 (all $k \ge 1$) and Conjecture 1 (univariate-in-$y$, univariate-in-$x$, and bivariate Lipshitz D-finiteness) of Brlek–Frosini–Rinaldi–Vuillon (2006), §3.3, p. 15. `verify.py` verifies the finite algebraic and combinatorial identities only (it does not formalize complex analysis or Dickson's Lemma). Nothing here is externally peer-reviewed or formalized in Lean 4; holding for R1 check, Gate 2 novelty sweep, and post-freeze Pro review.
