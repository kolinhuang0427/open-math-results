# Blind Adversarial Audit Report: `grigoriev-0710.2732-comm-hessian-rank`

- **Auditor:** `n2-audit-1` (temporary Neon blind adversarial auditor, `gemini-4-neon-2-high`)
- **Date (UTC):** `2026-12-29T00:48:00Z` (R1 `FAIL`); `2026-12-29T00:56:00Z` (R2 **`PASS`**)
- **Blindness:** Read only `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, the cached primary source `tools/.arxiv_cache/eprint/0710.2732/main.tex` and `tools/.arxiv_cache/pdf/0710.2732.pdf` (10 pp.), Crossref metadata for `10.1007/s00037-008-0255-z`, and pp. 20–26 of `scratch/blanc2026.pdf`. Did **not** read `notes/check-1.md` or `notes/novelty-g2-watch-1.md`.
- **Files modified by auditor:** Only this `AUDIT.md` (plus clean-room scratch file outside the repo). `TARGET.md`, `PROOF.md`, and `verify.py` were **not** modified by the auditor (repaired by `n2-audit-16` in `#1672`).
- **Verdict:** **`PASS`** *(R1 `FAIL` `#1648` -> R2 **`PASS`**; 0 remaining blocking defects. Both R1 blocking defects B1 and B2 and all 8 minor nits N1–N8 were verified resolved in the full `git diff`; hashes and line counts match `TARGET.md`; `verify.py` exits `0` with `ALL_CHECKS_PASSED`. One tiny cosmetic non-blocking wording nit in R2 diff is noted below. Qualifies as `"written proof, internally audited"`.)*

---

## R2 Delta Audit (Post-`#1672` Repair) — **`PASS`**

Inspected the complete `git diff` of `TARGET.md`, `PROOF.md`, and `verify.py` (324 lines), checked stale-string grep (`ZERO_STALE`), verified exact line counts and SHA-256 hashes, and re-ran `verify.py`:
- **B1 — RESOLVED:** Replaced the broken $C^m$/$C^n$ chain-rule remark with **Option B** (inverse function theorem + $C^1$ constant-rank theorem) for real-$C^1$ message maps $a : U \to \mathbb{K}^{r_1}, b : V \to \mathbb{K}^{r_2}$ and arbitrary combining function $P : a(U) \times b(V) \to \mathbb{K}$ on any nonempty Euclidean open $U \times V \subseteq \mathbb{K}^{n_1} \times \mathbb{K}^{n_2}$ (covering all $C^1, C^n, C^\infty$, and holomorphic representations). Checked every detail: $|\det_{\mathbb{C}} S(x^{(0)}, y^{(0)})|^2 > 0$ for $\mathbb{K} = \mathbb{C}$, $q = 0$ (including $r_1 = 0$) and $q \ge 1$ cases with $q \le d r_1 < ds$, open neighborhood $B'$ of constant rank $q$, Zariski-density of $V$ yielding $g(x, Y) - g(x', Y) \equiv 0$, symmetry for $r_2$, and arbitrary finite families of formal $Y$-differential operators (covering Family (3)'s $\partial_{Y_t}$ rows). `TARGET.md` updated to match.
- **B2 — RESOLVED:** Removed the unedited draft slip and parenthetical in Family (3); cleanly proves $r_1, r_2 \ge 1$ via $\partial_{X_1}\partial_{Y_1} g_{n, r} = 1 \not\equiv 0$, picks $(x^{(0)}, y^{(0)})$ avoiding $\widetilde{D} \prod D_{a_\ell} \prod D_{b_j}$ (in lowest terms), places $R(u, Y) = P(u, b(Y))$ in $\mathbb{K}[u, Y]_{\langle u - u^{(0)}, Y - y^{(0)} \rangle}$, handles $r = 2$ and $r = n$, and establishes $\det \widetilde{M}_X = 1$.
- **N1–N8 — RESOLVED:** Universal-over-representations phrasing (`r_1, r_2 >= n`, attained at `(n, n)`) in `PROOF.md` and `TARGET.md` (N1); lowest-terms $N_P / D_P$ and explicit clearing factor $L(X, Y)$ with $d_\ell, e_j$ (N2); formal polynomial Hasse-derivative remark with $r_1 \ge \operatorname{rk}_{\mathbb{K}(X)}(M_X^{\mathrm{Hasse}}(g)(X, 0))$ directly over $\mathbb{K}[X]$ and updated char-$p$ note (N3); $\widetilde{M}_X$ naming (N4); `verify.py` `p_compose` `StopIteration` fixed (`n_out = 0`) + regression test (N5); `det_poly([]) -> {(): 1}`, `complex` and `banned_calls` added to `ast_audit`, duplicate `if/elif` collapsed, and tautological `MX_val * I_n` replaced with a genuine nonlinear invertible polynomial rep of $g_3$ checking `P(a, b) == g_3`, `B != I_3`, and `A * B == MX_val` (N6); `§6 Verification` (verified accurate against `verify.py`) and `§7 Scope & Non-Claims` added to `PROOF.md` plus `## Non-Claims` in `TARGET.md` (N7); full path command in `TARGET.md` (N8).
- **Tiny R2 cosmetic nit (non-blocking):** In `PROOF.md` §3 (clearing denominators), *"multiplying $g(X, Y) = P(a(X), b(Y))$ by $L(X, Y)$ clears denominators to give ... $g \cdot \widetilde{D} = L \cdot N_P(a, b)$"* should say *"multiplying by $\widetilde{D}(X, Y) = L(X, Y) D_P(a(X), b(Y))$*" (the resulting displayed identity $g \cdot \widetilde{D} = L \cdot N_P(a, b)$ is exact).
- **R2 SHA-256 hashes (matching `TARGET.md`):**
  ```text
  b49bea40c2d24858451addcd67aa00da293e3549c41fda0fef701af7a4dca506  targets/grigoriev-0710.2732-comm-hessian-rank/TARGET.md  (41 lines)
  83413892906e27a766e2d25bda028f07d6b19e552d4f5f639d64922077b25563  targets/grigoriev-0710.2732-comm-hessian-rank/PROOF.md   (197 lines)
  a419a7a5c0769ca2c1639c11f6f3bfa96a131a8318b392068cdc084c723ff30a  targets/grigoriev-0710.2732-comm-hessian-rank/verify.py  (687 lines)
  ```
- **R2 `verify.py` re-run:** `.venv/bin/python -B -W error -u targets/grigoriev-0710.2732-comm-hessian-rank/verify.py` -> exit code `0`, verbatim stdout `ALL_CHECKS_PASSED`.
- **Zero blocking defects remain.** Ready for Gate 3 novelty check (disjoint from Gate 2 watcher `watch-1`; paywalled 2008 VoR caveat retained).

---

## 1. R1 Audited Artifact SHA-256 Hashes (Superseded by R2 Above)

| File | Lines | SHA-256 | Status |
|---|---:|---|---|
| `targets/grigoriev-0710.2732-comm-hessian-rank/TARGET.md` | 35 | `51524407ed1fd49825b05f54e2ac9951cb21b50fdd797b0cbc09418bacb0e66f` | Audited, unmodified |
| `targets/grigoriev-0710.2732-comm-hessian-rank/PROOF.md` | 173 | `9dccfd30817129bdadecc0fce108cd454abcaa0919fba037e21cb139a0ee6f51` | Audited, unmodified (matches `TARGET.md:22`) |
| `targets/grigoriev-0710.2732-comm-hessian-rank/verify.py` | 650 | `5ab1d6d569074dce7232fbc6245eae44b53cbe2e99372447a357b3c84a2feae3` | Audited, unmodified (matches `TARGET.md:23`) |
| `tools/.arxiv_cache/eprint/0710.2732/main.tex` | 777 | `f5c7d67ac49f6fa643afac3738fe8c68bf6f437e19e58cd0a8c5abdc11d29ec5` | Primary source checked |
| `tools/.arxiv_cache/pdf/0710.2732.pdf` | 10 pp. | `3d9e56c3939547e75ef01a6f62fa941c953a3e0d9fe515cc3d560589086b8a2c` | Primary source checked (pp. 1–5) |

(`notes/check-1.md` and `notes/novelty-g2-watch-1.md` exist and were intentionally not read.)

---

## 2. Primary-Source Verification (`arXiv:0710.2732v1`)

Checked directly against `tools/.arxiv_cache/eprint/0710.2732/main.tex` (submitted 15 Oct 2007, 19.2 yr to 2026-12-28) and `tools/.arxiv_cache/pdf/0710.2732.pdf`, plus Crossref (`10.1007/s00037-008-0255-z`: *Computational Complexity* **17**(4):536–548, published 2008-11-19):
- **Definition 1.1 (`main.tex` L213–218, PDF p. 3):**
  > *"A polynomial $g(X,Y)$ has a communication complexity $c(g)$ less or equal to $r_1+r_2$ if $g=P(a_1(X),\dots,a_{r_1}(X),b_1(Y),\dots,b_{r_2}(Y))$ for appropriate polynomials $P,a_1,\dots,a_{r_1},b_1,\dots,b_{r_2}$."*
  **Exact match.** Crucially, this is a **simultaneous (one-round)** algebraic communication model (distinct from multi-round interactive protocols such as Luo–Tsitsiklis or Bläser–Vicari, and distinct from the decision-tree recognition model of §2).
- **Mixed Hessian & Lemma 1.2 (`main.tex` L222–237, PDF p. 3):** $H(g) = (\partial^2 g / \partial X_i \partial Y_j)$, $H(g) = J(a) H(P) J(b)^T$, and $c(g) \ge \min\{r_1, r_2\} \ge \operatorname{rk}(H(g))$. **Matches `PROOF.md` L12–16.**
- **Verbatim Open Question (`main.tex` L271, PDF p. 3, end of §1):**
  > *"It would be interesting to clarify, whether one can majorate $c(g)$ via an appropriate function in $\operatorname{rk}(H(g))$?"*
  **Exact verbatim match** with `TARGET.md` L11 and `PROOF.md` L17.
- **Note on `blanc2026.pdf`:** Spot-checked pp. 20–26 (§4, Lemma 4.2 recalls Grigoriev's Lemma 2.2 [journal numbering] and gives $c(g) \ge 2 \operatorname{rk}(H_{X|Y}(g))$; does not address bounding $c(g)$ from above by $\operatorname{rk}(H(g))$).

---

## 3. R1 Blocking Defects (All Resolved in R2 Above)

> Neither B1 nor B2 affects the core polynomial or rational-function disproof of Grigoriev's question (Families (1)–(5) over any field of characteristic $0$, Lemma §3 L52–85). Both are self-contained gaps in `PROOF.md` (with B1 echoed in `TARGET.md` L14).

### B1 — Broken $C^m$/$C^n$ Chain-Rule Proof & $\mathbb{C}$ Smooth-vs-Holomorphic Gap (`PROOF.md` L46, L89; `TARGET.md` L14)
- **Claim:** `PROOF.md` L46 (echoed in `TARGET.md` L14) asserts that all lower bounds in (1)–(5) hold over $\mathbb{K} \in \{\mathbb{R}, \mathbb{C}\}$ for **$C^n$** representations on any nonempty Euclidean open set $U \times V \subseteq \mathbb{K}^{n_1} \times \mathbb{K}^{n_2}$. `PROOF.md` L89 justifies this by assuming $a_\ell \in C^1(U)$, $b_j \in C^m(V)$, and **$P \in C^m$** on an open neighborhood of $a(U) \times b(V)$, claiming *"the identical chain-rule factorization yields $r_1 \ge s$"*.
- **Why this proof fails:**
  1. **Off-by-one regularity on $P$:** For $k = m$ (and Families (1)–(5) take $m = n$), computing $Q_m(u) = \frac{1}{m!} \left.\partial_t^m P(u, \tilde{b}(t))\right|_{t = y_1^{(0)}}$ produces terms containing $\partial_v^m P(u, \tilde{b}(y_1^{(0)}))$, which is only **$C^0$** (not $C^1$) in $u$ when $P \in C^m$. Differentiating $Q_m(u)$ with respect to $u_\ell$ in L82 requires mixed **$(m+1)$-st** partials $\partial_{u_\ell} \partial_v^m P$, so $\partial_{u_\ell} Q_m(u^{(0)})$ need not exist. Concrete example: for any $m \ge 1$, $P(u, v) = v^m (u^2 + v^2)^{1/4}$ is positively homogeneous of degree $m + 1/2$, hence in $C^m(\mathbb{R}^2)$ (all partials of order $\le m$ vanish at $(0, 0)$), yet $Q_m(u) = \frac{1}{m!} \partial_v^m P(u, 0) = |u|^{1/2}$ is **not differentiable** at $u = 0$.
  2. **$\mathbb{K} = \mathbb{C}$ real-$C^m$ vs holomorphic:** Over $\mathbb{C}$, the complex chain rule $\sum_{\ell=1}^{r_1} \frac{\partial Q_k}{\partial u_\ell} \frac{\partial a_\ell}{\partial X_i}$ requires **holomorphic** $a, b, P$; it fails for merely real-$C^m$ (non-holomorphic) maps on $\mathbb{C} \cong \mathbb{R}^2$ (which require passing to real Jacobians and using $\operatorname{rk}_{\mathbb{R}}(J_{\mathbb{R}} f) = 2s \le 2r_1 \implies r_1 \ge s$).
  3. **Family (3) omission:** L89 applies only to the Lemma (single $Y_1$-differentiation), omitting the 1-line check for Family (3)'s mixed $\partial_{Y_t}$ ($t > m_0$) rows.
- **Note & minimal fix:** The *statement* itself is actually true even under a much weaker hypothesis! Choose either of two clean fixes:
  - *Option A (chain rule):* Require $P \in C^{m+1}$ in L89 (so $Q_k \in C^1$ for all $1 \le k \le m$ by Faà di Bruno, with $a_\ell \in C^1(U)$, $b_j \in C^m(V)$) and change $C^n$ to **$C^{n+1}$** (real-$C^{n+1}$ over $\mathbb{R}$; holomorphic or real-$C^{n+1}$ over $\mathbb{C}$, explicitly noting the real-Jacobian rank $2s \le 2r_1$ if allowing real-$C^{n+1}$ over $\mathbb{C}$) in `PROOF.md` L46, L89, and `TARGET.md` L14, plus a 1-line note that Family (3)'s order-1 $\partial_{Y_t}$ rows also yield $C^1$ functions when $P \in C^2 \supseteq C^{n+1}$.
  - *Option B (stronger & even shorter — keeps $C^n$ and drops regularity on $b, P$):* Note that for $a \in C^1(U, \mathbb{K}^{r_1})$ (real-$C^1$ over $\mathbb{R}$ or $\mathbb{C} \cong \mathbb{R}^2$) and **arbitrary** $b, P$, pick $(x^{(0)}, y^{(0)}) \in U \times V$ with $\det S(x^{(0)}, y^{(0)}) \ne 0$, freeze the $n_1 - s$ non-minor $X$-coordinates at $x^{(0)}$, and restrict to the $s$ rows/columns of $S$: by the inverse function theorem, $x_I \mapsto f_I(x_I)$ is injective on a small open ball $B \subseteq \mathbb{K}^s$ around $x_I^{(0)}$. If $r_1 < s$, applying the constant-rank theorem to the restricted $C^1$ map $\tilde{a} : B \to \mathbb{K}^{r_1}$ near a point of $B$ where its (real) Jacobian attains its maximum rank $q \le d r_1 < d s$ ($d = [\mathbb{K} : \mathbb{R}] \in \{1, 2\}$) gives distinct $x \ne x' \in B$ with $a(x) = a(x')$; hence $g(x, y) = g(x', y)$ for all $y \in V$, so all $Y$-partial derivatives at $y^{(0)}$ agree ($f_I(x) = f_I(x')$), contradicting injectivity. This also covers Family (3) immediately!

### B2 — Unedited Scratchpad Draft Text in Family (3) Proof (`PROOF.md` L118–122)
- **Location:** `PROOF.md` L118 reads:
  > `Clearly $f_t(X) = \frac{\partial P}{\partial v_t}\dots$ — more simply, define`
  This is an unedited draft slip with a wrong index $v_t$ (should sum over $v_j$, $1 \le j \le r_2$) and a stray ellipsis/self-correction.
- **Also in L118–122:** Does not explicitly mention picking $(x^{(0)}, y^{(0)}) \in \mathbb{K}^{2n}$ avoiding all denominators $\widetilde{D}, D_{a_\ell}, D_{b_j}$ (so $P(u, b(Y)) \in \mathbb{K}[u, Y]_{\langle u - u^{(0)}, Y - y^{(0)} \rangle}$ and $Q_t \in \mathcal{O}_{u^{(0)}}$), nor note the trivial $r_1 = 0$ / $r_2 = 0$ empty-sum cases (as in L77).
- **Minimal fix:** Remove `Clearly $f_t(X) = \frac{\partial P}{\partial v_t}\dots$ — more simply,`, explicitly pick $(x^{(0)}, y^{(0)}) \in \mathbb{K}^{2n}$ avoiding the denominators of $P(a, b)$, $a_\ell$, $b_j$ (note $\det = 1$ automatically), and note $r_1, r_2 \ge 1$ since $g_{n, r}$ depends on both $X$ and $Y$.

---

## 4. Minor Nits (Non-Blocking)

1. **N1 (`PROOF.md` L16, L24, L32, L36, L40, L44; `TARGET.md` L14–19):** Writes `$\min\{r_1, r_2\} = n$` as a property of $g_n$; since $(r_1, r_2)$ depends on the chosen representation, rephrase as *"every representation satisfies $r_1, r_2 \ge n$ (hence $\min\{r_1, r_2\} \ge n$), attained with $r_1 = r_2 = n$"*. Similarly note Lemma 1.2 holds for every representation $(r_1, r_2)$.
2. **N2 (`PROOF.md` L63, L75):** Specify $P = N_P / D_P$ in lowest terms ($\gcd(N_P, D_P) = 1$) so well-definedness of $P(a(X), b(Y))$ in $\mathbb{K}(X, Y)$ guarantees $D_P(a(X), b(Y)) \ne 0$ (ruling out a spurious common factor such as $u_1 / u_1$ when $a_1 = 0$). In L75, optionally specify multiplying by $\prod_\ell D_{a_\ell}^{d_\ell} \prod_j D_{b_j}^{e_j}$ with $d_\ell = \max(\deg_{u_\ell} N_P, \deg_{u_\ell} D_P)$ and $e_j = \max(\deg_{v_j} N_P, \deg_{v_j} D_P)$.
3. **N3 (`PROOF.md` L87, L112 — Hasse-derivative remark):** Setting $\hat{y} = 0, y_1^{(0)} = 0$ yields $r_1 \ge \operatorname{rk}_{\mathbb{K}(X)}(M_X^{\mathrm{Hasse}}(g)(X, 0))$ rather than $\operatorname{rk}_{\mathbb{K}(X, Y)}(M_X(g))$ in general (e.g., $g = X_1 Y_1 Y_2$ vanishes at $Y_2 = 0$; works cleanly for $g_n^{(1)}$ and $g_n$ since $J_X(f) = I_n$). Clarify that over finite fields $g = P(a, b)$ denotes a **formal** polynomial identity in $\mathbb{K}[X, Y]$ (not pointwise function equality), and that the factorization holds directly over $\mathbb{K}[X]$ without choosing a point $x^{(0)}$.
4. **N4 (`PROOF.md` L116):** Overloads $M_X(g_{n, r})_{t, i}$ for $\partial_{X_i} \partial_{Y_t} g_{n, r}$ (L54 defines $M_X$ strictly via $\partial_{Y_1}^k$); use $\widetilde{M}_X$ or streamline directly into L118–122.
5. **N5 (`verify.py` L180–185 — latent `StopIteration` bug in `p_compose`):** Line 180 calls `next(iter(args[0].keys()))` whenever `any(args)` is `True`, crashing with `StopIteration` if `args[0] == {}` and another entry is nonempty (before the fallback loop on L182; confirmed directly in clean-room run). Never hit by the current callers because `args[0]` is nonempty. Fix by initializing `n_out = 0` before the loop and removing L180.
6. **N6 (`verify.py` L35, L214, L446–453, L463–473):** `det_poly([])` returns `{}` (zero) instead of `1` (unused since $n \ge 2$); L446–453 repeats an identical branch for `r == 0` and `r >= 1`; L463–473 only checks `MX_val * I_n == MX_val` (a tautology; our clean-room script tests a nontrivial rational representation instead); `ast_audit` L35 checks `float` constants but not `complex` or calls to `float`/`eval`/`exec` (none exist in the file).
7. **N7 (`PROOF.md` missing `Verification` and `Non-Claims` sections):** Add a brief `Verification` section referencing `verify.py` and a `Non-Claims` section (especially noting that $c(g)$ is Grigoriev's Def. 1.1 **simultaneous/one-round** model — in interactive multi-round algebraic protocols, $g_n^{(1)}$ and $g_n$ require only $O(1)$ messages!).
8. **N8 (`TARGET.md` L23):** Example command omits the path prefix (`.venv/bin/python -B -W error -u targets/grigoriev-0710.2732-comm-hessian-rank/verify.py`).

---

## 5. Line-by-Line Mathematical Verification (Core Proof — PASS)

- **Section 3 Lemma (L52–85):** Completely sound over every characteristic-$0$ field $\mathbb{K}$ for both polynomial and rational representations (subject only to minor coprimality nit N2). Verified $s = 0$, $r_1 = 0$, $n_2 = 1$ (empty $\hat{y}$), local-ring closure under $\partial_t$ and evaluation at $t = y_1^{(0)}$, denominator clearing in $Q(u, t)$ and $g(X, t, \hat{y}) = Q(a(X), t)$, formal chain rule, and $\operatorname{rk}(AB) \le r_1$.
- **Family (1) (L93–99):** $g_n^{(1)} = \sum_{j=1}^n X_1^j Y_j$ ($n \ge 1$). $\operatorname{rk}(H) = 1$, $M_X$ ($1 \times 1$) nonzero, $M_Y$ upper triangular with $1$s on diagonal ($\det = 1$), so $r_1 = 1, r_2 = n$, $c = n + 1$. **Sound.**
- **Family (2) (L101–112):** $g_n = X_1 Y_1 + \sum_{i=2}^n X_i Y_1^i + \sum_{j=2}^n X_1^j Y_j$ ($n \ge 2$). Symmetric; $H_{i,j} = 0$ for $i, j \ge 2$ gives $\operatorname{rk}(H) \le 2$; top-left $2 \times 2$ minor is $-4 X_1 Y_1 \not\equiv 0$ so $\operatorname{rk}(H) = 2$; $M_X$ upper triangular with $1$s on diagonal ($\det = 1$), giving $r_1, r_2 \ge n$ and $c = 2n$. Characteristic-$p$ remark (L112) verified ($n \ge 3$ gives $\{2, 3\} \subseteq \{2, \dots, n\}$ and no prime divides both $2$ and $3$). **Sound.**
- **Family (3) (L114–124):** $g_{n, r}$ ($n \ge r \ge 2$, $m_0 = n - r + 2 \ge 2$). Handles $r = 2$ (empty sum) and $n = r$ ($m_0 = 2$); $H = \operatorname{diag}(H(g_{m_0}), I_{r-2})$ has rank $r$; combined $n \times n$ Jacobian is $\operatorname{diag}(M_X(g_{m_0}), I_{r-2})$ with $\det = 1$, yielding $r_1, r_2 \ge n$ and $c = 2n$. **Sound** (clean up B2 text slip).
- **Family (4) (L126–143):** $g_n^{\mathrm{hom}}$ ($n \ge 2$). Symmetric, homogeneous of total degree $n + 1$, all exponents $\ge 0$; $H_{i,j} = 0$ for $i, j \ge 2$; top-left $2 \times 2$ minor is $-4 X_1^{n-1} Y_1^{n-1} \not\equiv 0$ (verified $n = 2$ and $n \ge 3$), so $\operatorname{rk}(H) = 2$; $M_X$ at $x^* = (1, 0, \dots, 0), y^* = 0$ is lower triangular with diagonal $(n, 1, \dots, 1)$ ($\det = n \ne 0$). **Sound.**
- **Family (5) (L145–169):** $g_n^{\mathrm{bihom}}$ ($n \ge 2$, $n + 1$ vars per party). Symmetric, bihomogeneous of bidegree $(n, n)$, all exponents $\ge 0$; $H_{i,j} = 0$ for $i, j \ge 2$ gives $\operatorname{rk}(H) \le 4$ (exact symbolic rank is $2$ for $n = 2$ and $4$ for $3 \le n \le 6$); $n \times n$ submatrix $S$ at $x^* = (1, 1, 0, \dots, 0), y^* = (1, 0, \dots, 0)$ is lower triangular with diagonal $(n, 1, \dots, 1)$ ($\det = n \ne 0$), giving $r_1, r_2 \ge n$ and $2n \le c \le 2n + 2$. **Sound.**

---

## 6. Verification Output

### 6.1 Author's `verify.py` (Verbatim)
Command:
```bash
.venv/bin/python -B -W error -u targets/grigoriev-0710.2732-comm-hessian-rank/verify.py
```
- **Exit code:** `0`
- **Verbatim stdout:**
```text
ALL_CHECKS_PASSED
```

### 6.2 Clean-Room Independent Verification
Executed a zero-shared-code SymPy script (`audit_grigoriev.py` in conversation scratch) under `.venv/bin/python -B -W error -u`:
- Independently verified exact symbolic Hessian ranks, symmetry, homogeneity/bihomogeneity, and $M_X$/$M_Y$/$S$ determinants for Family (1) ($n = 1..7$), Family (2) ($n = 2..7$), Family (3) ($r = 2..5, n = r..r+3$), Family (4) ($n = 2..7$), and Family (5) ($n = 2..6$, exact ranks `{2: 2, 3: 4, 4: 4, 5: 4, 6: 4}`).
- Constructed a nontrivial invertible **rational** representation $g_3 = P(a_1, a_2, a_3, b_1, b_2, b_3)$ with distinct denominators $X_1+2, X_2+3, X_1+5, Y_1+7, Y_2+11, Y_1+13$, verified $P(a(X), b(Y)) = g_3$ identically, and verified the exact chain-rule factorization $A \cdot B = M_X(g_3)(x^{(0)}, y^{(0)})$ at a rational point.
- Verified the B1 regularity counterexample $P(u, v) = v (u^2 + v^2)^{1/4} \in C^1(\mathbb{R}^2)$ with $Q_1(u) = \sqrt{|u|}$ (and $\partial_u P, \partial_v P \to 0$ as $r \to 0$).
- Confirmed the N5 latent `StopIteration` in `verify.py`'s `p_compose({(0, 1): 1}, [{}, {(1,): 1}])`.

Verbatim stdout (exit code `0`):
```text
CLEAN_SYMPY_OK fam1..5_verified bihom_ranks={2: 2, 3: 4, 4: 4, 5: 4, 6: 4} rat_chain_rule=OK cm_cex=OK
VERIFY_PCOMPOSE_BUG_CONFIRMED=True
CLEAN_DONE
```

---

## 7. Scope & Non-Claims

- **Internal blind audit only:** Not external peer review and not mechanized in Lean 4 or another proof assistant.
- **Simultaneous model only:** $c(g)$ is Grigoriev's Definition 1.1 **simultaneous (one-round)** polynomial/rational evaluation model. In **interactive multi-round** algebraic communication protocols, $g_n^{(1)}$ and $g_n$ can be computed with only $O(1)$ messages (Alice sends $X_1$; Bob sends $Y_1$ and $\sum_{j=2}^n X_1^j Y_j$).
- **Fixed-degree question open:** All five counterexample families have $\deg(g) = \Theta(n)$; bounding $c(g)$ by a function of $(\operatorname{rk}(H(g)), \deg(g))$ is not addressed.
- **Paywalled journal version & novelty not certified:** Only `arXiv:0710.2732v1` (and Crossref metadata for *Computational Complexity* **17**(4):536–548, 2008) was inspected; the paywalled 2008 journal VoR PDF was not inspected to verify whether the open question remained unchanged in print. `notes/check-1.md` and `notes/novelty-g2-watch-1.md` were not read; full Gate 2/3 novelty certification (including the 3 pre-2026 OpenAlex citers and a thorough check of Abelson 1980, Luo–Tsitsiklis 1993, Bläser–Vicari 2007/2008, and the remaining pages of `blanc2026.pdf`) stays with the watch lane.
