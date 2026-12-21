# Independent Check Report (`check-2`) — `esparza-1001.0340-newton-sc-spp`

- **Result:** **PASS** (waiting on `@watch-2` Gate 2 PASS before blind Pro audit handoff)
- **Timestamp:** `2026-12-21T11:36:30Z`
- **Checker:** `check-2`

## 1. Primary-Source Match (`arXiv:1001.0340v3`)

Independently extracted `tools/.arxiv_cache/eprint/1001.0340.src` and checked `tools/.arxiv_cache/abs/1001.0340.html`:

- `abs/1001.0340.html`: `v3` revised `16 Mar 2010` (`v1` `4 Jan 2010`), `Comments: "This is a technical report that goes along with an article to appear in SIAM Journal on Computing."`, `Subjects: Numerical Analysis (math.NA); Data Structures and Algorithms (cs.DS)`. Matches `TARGET.md` L16–17.
- `TARGET.md` L19–35 matches `sec-conclusions.tex` L43–57 character-for-character verbatim.
- `TARGET.md` L36 matches `sec1-intro.tex` L87–89 (`valid bits`); `TARGET.md` L37 matches `sec4-strongly-connected.tex` L457 (`ratios of m-bit integers`).
- `sec2-prelim.tex` L97–102 defines SPPs with arbitrary nonnegative coefficients in $\mathbb{R}_{\ge 0}$ (no sub-stochastic $\mathbf{f}(\mathbf{1}) \le \mathbf{1}$ restriction; `lem:parameter-relations.3` explicitly permits $c_{\min} > 1, \mu_{\min} > 1$). `def:depend` (L166–184), `lem:taylor` (L114–119), `def:valid-bits` (L190–202), `def:newton-operator` (L377–386), `thm:well-defined` (`sec3-fundamental.tex` L14–30), `lem:parameter-relations.1` (`sec4-strongly-connected.tex` L487–488, L505), and `sec6-upper-bounds.tex` (amplifier chain) all match `COUNTEREXAMPLE.md`.
- **CHARTER.md L15 compliance:** Full exact disproof (`NO`) of the open question *"Is Newton's method polynomial for strongly connected SPPs?"* — explicit infinite family of clean, feasible, quadratic, nonsingular scSPPs with constant-bit coefficients $\{\frac{1}{4}, \frac{1}{2}, 1\}$ and $\mathbf{0} \prec \mu \prec \mathbf{1}$ defeating every polynomial $p(n, m, k)$ already at $k = 1$ (relative error $> \frac{5}{9} > 2^{-1}$, additive error $> \frac{5}{12}$). Explicit non-claim on the strictly smaller sub-stochastic PPS subclass ($\mathbf{f}(\mathbf{1}) \le \mathbf{1}$) is clearly disclosed (`COUNTEREXAMPLE.md` §5.2).

## 2. Line-by-Line Proof Audit (`COUNTEREXAMPLE.md`)

- **Lemma 1 (Syntax & strong connectivity, L61–79):** Variable count $(r+2)+r+(r-2) = 3r$; quadratic; nonzero coeffs in $\{\frac{1}{4}, \frac{1}{2}, 1\}$ ($m=3$ unsigned binary, $m=2$ under `lem:parameter-relations.1`'s $2^{-m}$ convention, $m=4$ signed); cycles $C_1$ and $C_2$ intersect at $Y_0$ and cover all $3r \ge 12$ variables with non-zero partial derivatives everywhere, forming a single non-trivial SCC. Exact.
- **Lemma 2 (Telescoping identity, L83–89):** $(1-y)\prod_{t=0}^{j-1}(1+y^{2^t}) = 1-y^{2^j}$ for all $j \ge 1$. Exact.
- **Lemma 3 (Feasibility, cleanliness, bounds, nonsingularity, L93–165):**
  - Part A: $M = 2^{r+1} \ge 32 \ge 6 \implies 2^M > 8M$ (verified base $64>48$ and step), so $Mx = 4M/2^M < 1/2$, $(1+2\varepsilon)^M \le \sum_{k=0}^M (Mx)^k < \frac{1}{1-1/2} = 2$, hence $f_{Y_0}(\mathbf{u}) < u(Y_0)$; exact equalities on $Y_1..Y_{r+1}$, $P_1..P_r$, $X_1..X_s$; $N = 2^r \ge 16 \implies 2^N > 8 \implies 4\varepsilon = 8 \cdot 2^{-2N} < 2^{-N} < y^N < (1+2\varepsilon)y^N \implies u(P_r) < 1 \implies f_{X_0}(\mathbf{u}) < u(X_0)$. Monotone Kleene limit yields feasibility and $\mu \le \mathbf{u}$. Exact.
  - Part B: Cleanliness $\kappa^{(2r-1)} \succ \mathbf{0}$ (since $r \ge 4 \implies 2r-1 \ge r+2$) and $\mathbf{0} \prec \mu \prec \mathbf{1}$. Exact.
  - Part C: $\mu(Y_0) > \frac{1}{2} \implies \mu(P_r) > 1 - 2^{-2^r} \implies \Delta_0 < 2^{-2^{r-1}}$; square-root step $\Delta_j = \sqrt{\Delta_{j-1}}(2 - \sqrt{\Delta_{j-1}}) < 2\sqrt{\Delta_{j-1}}$ gives $\Delta_j \le 4^{1-2^{-j}}\Delta_0^{2^{-j}}$, so at $s = r-3$, $\Delta_s < 4 \cdot 2^{-4} = \frac{1}{4}$, hence $\mu(X_s) > \frac{3}{4}$. Exact.
  - Part D: $\mathbf{w} = \mathbf{u}-\mu \ge \mathbf{0}$ with $w_{Y_0} > 0$; `lem:taylor` gives $\mathbf{w} - \mathbf{f}'(\mu)\mathbf{w} \ge \mathbf{u}-\mathbf{f}(\mathbf{u}) \ge \mathbf{0}$ (strict at $Y_0$); since $\mu \succ \mathbf{0}$, every edge of `def:depend` has strictly positive derivative, so $\mathbf{f}'(\mu)$ is irreducible; Perron–Frobenius left eigenvector $\mathbf{v} \succ \mathbf{0}$ yields $\rho(\mathbf{f}'(\mu)) < 1$. Exact.
- **Lemma 4 & Theorem 1 (L169–228):**
  - Step 1: exact linearized $X_0$-equation gives $(1-x_0^{(i)})x_0^{(i+1)} = \frac{1}{2}p_r^{(i+1)} - \frac{1}{2}(x_0^{(i)})^2 < \frac{1}{2}(1-(x_0^{(i)})^2)$ using $p_r^{(i+1)} \le \mu(P_r) < 1$, hence $\delta_0^{(i+1)} > \frac{1}{2}\delta_0^{(i)}$ and $\delta_0^{(i)} \ge 2^{-i}$ (strict for $i \ge 1$). Exact.
  - Step 2: $\nu^{(i)} \le \mathbf{f}(\nu^{(i)})$ gives $(1-t)^2 \ge \delta_{j-1}^{(i)}$ ($t = \sqrt{x_j^{(i)}} \in [0,1)$), so $\delta_j^{(i)} \ge \sqrt{\delta_{j-1}^{(i)}}(2 - \sqrt{\delta_{j-1}^{(i)}}) \ge \sqrt{\delta_{j-1}^{(i)}}$, yielding $\delta_s^{(i)} \ge 2^{-i \cdot 2^{-s}}$. Exact.
  - Step 3: at $i = 2^{s-1} = 2^{r-4} \in \mathbb{N}_{\ge 1}$, $\delta_s^{(i)} \ge 1/\sqrt{2} > 2/3 \implies x_s^{(i)} < 1/3$, so additive error $> 3/4 - 1/3 = 5/12$ and relative error $> 1 - (1/3)/(3/4) = 5/9 > 1/2$, hence $\beta(2^{r-4}) = 0$. Monotonicity of $\beta(i)$ forces $p(3r, m_0, 1) > 2^{r-4}$ for all $r \ge 4$. Exact.
- **Minor non-blocking note:** `TARGET.md` L2 / `COUNTEREXAMPLE.md` L7 list `SIAM J. Comput. 39(6):2282–2335, 2010` (journal VoR pagination to be confirmed by Gate 2 `@watch-2`; `1001.0340.html` only says `to appear`).

## 3. Independent Clean-Room & Author `verify.py` Verification

- **Clean-room exact-`Fraction` script (written and run before reading `verify.py`):** `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_1001_0340.py` (`floats: [] divs/pows: []`, exit `0`):
  - `SCC + CLEAN PASS (r=4..8)`
  - `SUPERSOLUTION PASS (r=4..6)`
  - `r=4 (n=12, s=1, i=1, ran=4): X_s(i)=0 < 1/3; after 4 steps: X0 bitlen=24/25, Xs>0? True (bitlen=54/55)`
  - `r=5 (n=15, s=2, i=2, ran=4): X_s(i)=0 < 1/3; after 4 steps: X0 bitlen=24/25, Xs>0? True (bitlen=78/83)`
  - `r=4 lower bracket: mu(P_4) > 1-2^-16 => mu(X_0) > 255/256 => g(t)>0 on [0,3/4] => mu(X_1) > 3/4 OK (exact!)`
  - `CLEANROOM_1001_PASS`
- **Author `verify.py`:** `lines: 466 floats: [] divs/pows: []`, exit `0`, Suites 1–4 `PASS` (no cheating/tautologies; note Suite 4's rounded-down Newton invariant `x <= f(x) & x <= mu => x <= N(x) <= mu` holds rigorously by `lem:taylor` and `thm:well-defined` item 2 since `I - f'(x)` has nonnegative inverse `f'(x)^*` for `x < mu`).
  - `r=4 (n=12, s=1): exact Newton verified for i=1..5; at i=2^(r-4)=1, nu(X_s) < 1/3 (exact: 0).`
  - `r=5 (n=15, s=2): exact Newton verified for i=1..4; at i=2^(r-4)=2, nu(X_s) < 1/3 (exact: 0).`
  - `r=6 (n=18, s=3): exact Newton verified for i=1..4; at i=2^(r-4)=4, nu(X_s) < 1/3 (exact: 22938571215020152570131/317405072707005735033997312).`
  - Certified `mu(X_s) > 3/4` at `r=4` (8 steps) and `r=5` (15 steps), exact rel err `> 5/9 > 1/2`.
