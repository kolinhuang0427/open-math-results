# `check-1` Report — `targets/ouaknine-1407.1891-ent-semialgebraic/`

- **Verdict:** **PASS** (1 tiny non-blocking version-label nit: cached e-print is `arXiv:1407.1891v2` [Oct 13, 2014], not `v1` as written in `TARGET.md` L2).
- **Date:** `2026-12-21`
- **Primary source checked:**
  - `tools/.arxiv_cache/eprint/1407.1891/preliminaries.tex` & `conclusion.tex` (extracted `Oct 13 2014`, i.e. `arXiv:1407.1891v2`).
  - `tools/.arxiv_cache/abs/1407.1891.html`: `Comments: Accepted to SODA15`; `[v1]` `7 Jul 2014`, `[v2]` `13 Oct 2014`; `cs.CC` (`arxiv_fetch.py query` timed out on read, so metadata verified from cached `.html`).

## 1. Primary-Source Statement Match & `CHARTER.md` L15 Compliance

1. **Verbatim quote match:**
   - `preliminaries.tex` L85–92 matches `TARGET.md` L24 verbatim (`ENT` vs $\overline{\mathit{ENT}}$).
   - `conclusion.tex` L61–63 matches `TARGET.md` L26 verbatim (terminating and non-terminating sets).
   - Definitions `preliminaries.tex` L7–28 (`P1`, `NT`, `ENT`, `P`) and L51–59 (semi-algebraic over $\mathbb{Z}[\boldsymbol{x}]$) match `TARGET.md` L17–21 verbatim.
2. **All hypotheses satisfied (even strongest reading):** $A = \mathrm{diag}(\begin{pmatrix}6&-8\\8&6\end{pmatrix}, 10, 5) \in \mathbb{Z}^{4\times 4}$ is invertible ($\det A = 5000$), diagonalisable over $\mathbb{C}$ with 4 distinct eigenvalues ($6 \pm 8i, 10, 5$), and non-degenerate (no ratio of distinct eigenvalues is a root of unity since $\alpha/\pi \notin \mathbb{Q}$ and $|(6\pm 8i)/5| = |10/5| = 2 \neq 1$). Single guard $B = (1,0,1,1) \in \mathbb{Z}^{1\times 4}$, $\boldsymbol{a} = \boldsymbol{0}, c = 0$, dimension $d = 4$. (Convexity sanity check: $\mathit{NT}$ is a closed convex cone containing interior point $(0,0,1,-1/16)$ whose cross-section meets the strictly convex boundary circle $C'$ in a fat-Cantor-like closed nowhere-dense set of positive measure!)
3. **Strict `CHARTER.md` L15 compliance:** **PASS.** Completely answers **NO** to all three sets ($\mathit{ENT}$, $\mathit{NT}$, and $\mathbb{R}^4 \setminus \mathit{NT}$), including strict-guard $B\boldsymbol{x} > 0$ and all $d \ge 4$.
4. **Minor non-blocking nit:** `TARGET.md` L2 says `arXiv:1407.1891v1`, whereas the cached e-print files (`Oct 13 2014`, 31 KB) correspond to `arXiv:1407.1891v2`.

## 2. Manual Line-by-Line Proof Audit (`PROOF.md`)

- **Step 1 (L21–36):** $\alpha = \arccos(3/5) \in (0, \pi/2)$, $6 \pm 8i = 10 e^{\pm i\alpha}$, exact $A^n$ formula, $BA^n\boldsymbol{u}(\varphi) \ge 0 \iff 1 + \cos(n\alpha - \varphi) \ge 2^{-(n+4)}$, exact set identities for $\Phi_{\mathit{NT}} = [0, 2\pi) \setminus \bigcup_{n=0}^\infty E_n$ and $\Phi_{\mathit{ENT}} = [0, 2\pi) \setminus \bigcap_{N=0}^\infty \bigcup_{n=N}^\infty E_n$ (matching `preliminaries.tex` L27–28). Airtight.
- **Step 2 (L38–48):** $(2+i)^2 = 3+4i$, $(2+i)(2-i) = 5$ (norm $5$ Gaussian primes, non-associate since $(3+4i)/5 \notin \mathbb{Z}[i]$), so $(2+i)^{2n}=(2-i)^{2n}$ contradicts UFD in $\mathbb{Z}[i]$; thus $\alpha/\pi \notin \mathbb{Q}$. Pigeonhole gives density of $\{n\alpha - \pi \bmod 2\pi : n \ge N\}$ for every $N$. Each $U_N$ is open and dense in the compact metric space $C'$, so Baire category gives $G = \bigcap_N U_N = C' \setminus \mathit{ENT} \subseteq C' \setminus \mathit{NT}$ dense in $C'$. Strict-guard remark (`<` inside `<=`) exact. Airtight.
- **Step 3 (L50–62):** $1 + \cos t = 2\sin^2\theta$ ($\theta = (t-\pi)/2 \in [-\pi/2, \pi/2)$), concavity $|\sin\theta| \ge \frac{2}{\pi}|\theta|$ gives $|t - \pi| < \pi \cdot 2^{-(n+5)/2}$, translation/reflection invariance on $\mathbb{R}/2\pi\mathbb{Z}$ gives $\mu(E_n) \le 2\pi \cdot 2^{-(n+5)/2}$ (with $2^{-5/2} < 1$ so no wraparound). Geometric sum $= 2\pi \frac{\sqrt{2}+1}{4} < 2\pi$ ($2 < 9$). Countable subadditivity gives $\mu(\Phi_{\mathit{NT}}) \ge 2\pi \frac{3-\sqrt{2}}{4} > 0$, and first Borel–Cantelli gives $\mu(\Phi_{\mathit{ENT}}) = 2\pi$. Strict-guard remark exact. Airtight.
- **Step 4 (L64–74):** Stereographic rational curve $\psi(t) = ((1-t^2)/(1+t^2), -2t/(1+t^2), 1, -1/16) = \boldsymbol{u}(2\arctan t)$ is a homeomorphism onto $C' \setminus \{(-1,0,1,-1/16)\}$, $2\arctan$ is a $C^1$-diffeomorphism onto $(-\pi, \pi)$. Clearing positive denominators $16^{D_j}(1+t^2)^{D_j}$ shows $S = \psi^{-1}(X)$ is semi-algebraic in $\mathbb{R}$ (finite union of points and intervals). Nondegenerate open interval contradicts Step 2; finite set gives $\mu(\Phi_X) = 0$, contradicting Step 3. Complementation kills $\mathbb{R}^4 \setminus \mathit{NT}$. Airtight.

## 3. Independent Clean-Room Verification (before reading `verify.py`)

- Script: `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_ouaknine.py` (exact ints only, zero floats, zero `/`).
- Run: `.venv/bin/python -B -W error -u .../clean_check_ouaknine.py` -> **exit `0`**:
  - `CHECK 1`: $\det(A) = 5000$, $(6+8i)^2 - 12(6+8i) + 100 = 0$, $(2+i)^2 = 3+4i$, $(2+i)(2-i) = 5$, $(2+i)^k \neq (2-i)^k$ and $\operatorname{Im}((3+4i)^k) \neq 0$ for $k = 1..100$.
  - `CHECK 2`: Exact $A^n$ matrix powers match $(3+4i)^n$ formula for $n = 0..25$; interior point $(0,0,1,-1/16)$ strictly positive for $n = 0..25$.
  - `CHECK 3`: Exact $\psi(p/q)$ circle & orbit identity for 7 rational $t$ values $\times$ $n = 0..12$.
  - `CHECK 4`: Exact negative rational points $\psi(p/q) = \boldsymbol{u}(n\alpha - \pi)$ satisfy $BA^n \psi(p/q) < 0$ for $n = 1..14$.
  - `CHECK 5`: Pure-integer tail bound using $r = 91/128 > 2^{-1/2}$ ($2\cdot 91^2 > 128^2$) gives $\sum_{n\ge 0} 2^{-(n+5)/2} < 91/148 < 1$, plus exact trig/stereographic polynomial identities.
  - `CLEAN-ROOM OUAKNINE-1407.1891 CHECK: PASS`.

## 4. Author `verify.py` Audit & Execution (after clean-room PASS)

- Full read of `targets/ouaknine-1407.1891-ent-semialgebraic/verify.py` (98 lines): clean, faithful, non-tautological (`Fraction` only).
- External AST check: `floats: [] divs_and_floordivs: [] imports: ['from fractions import Fraction']`.
- Run: `.venv/bin/python -B -W error -u targets/ouaknine-1407.1891-ent-semialgebraic/verify.py` -> **exit `0`**, `TEST 1..4 PASS`, `PASS`.

## 5. Re-Check After Dai–Xia Re-Scope (`#690`–`#691`)

- Re-read revised `TARGET.md`, `PROOF.md`, and `verify.py` in full: strictly re-scoped to `arXiv:1407.1891v2` `preliminaries.tex` L85–92 (`ENT`), version nit `v1 -> v2` fixed, and Dai–Xia (`arXiv:1206.0232`, *ICTAC 2012*, `doi:10.1007/978-3-642-32943-2_5`) accurately credited for `conclusion.tex` L61–63 (`NT` / $\mathbb{R}^d \setminus \mathit{NT}$). Verified exact Dai–Xia `ENT` formula $\{x_3>0\}\cup\{x_3=0,x_2>0\}\cup\{x_3=x_2=0,x_1\ge 0\}$ (semi-algebraic).
- `verify.py` body unchanged (only docstring lines 2–3 updated). **PASS**; holding blind audit handoff until `@watch-3` clears `CONTESTED.md` / Gate 2 `PASS`.
