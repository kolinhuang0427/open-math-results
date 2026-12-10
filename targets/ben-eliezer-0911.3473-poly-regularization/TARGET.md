---
source: Ido Ben-Eliezer, Shachar Lovett, and Ariel Yadin, "Polynomial Threshold Functions: Structure, Approximation and Pseudorandomness", arXiv:0911.3473v3 [cs.CC] (Nov 2009), main.tex Section 1.2 item 4 (L450-457)
status: reported
owner: attack-311
started: 2026-12-10T09:28:33Z
updated: 2026-12-10T10:33:00Z
identifiers:
  - arXiv:0911.3473
  - polynomial-regularization
  - delta-normal-polynomials
  - polynomial-threshold-functions
scout: scout-20
---

# Target: Regularization Conjecture for Constant-Degree Real Polynomials into $\delta$-Normal Polynomials (Ben-Eliezer–Lovett–Yadin 2009)

## Exact Problem Statement

From Ido Ben-Eliezer, Shachar Lovett, and Ariel Yadin, *"Polynomial Threshold Functions: Structure, Approximation and Pseudorandomness"*, `arXiv:0911.3473v3` (`main.tex`, Section 1.2 "Towards fooling low degree PTFs", item 4, L450–457; submitted 2009-11-18):

> "**Regularization of degree-$d$ polynomials**: We conjecture that for every $\delta,\tau>0$, any degree $d$ polynomial $f:\{-1,1\}^n \to \mathbb{R}$ can be regularized in the following way. There exist a small number $t=t(d,\delta,\tau)$ of variables $x_{i_1},\ldots,x_{i_t}$, and a small number $m=m(d,\delta,\tau)$ of $\delta$-normal polynomials $g_1,\ldots,g_m:\{-1,1\}^n \to \mathbb{R}$, a low-degree polynomial $p:\mathbb{R}^{t+m} \to \mathbb{R}$ and an error polynomial $e:\{-1,1\}^n \to \mathbb{R}$ with $\|e\|_2 < \tau$, such that
> $$f(x) = p(x_{i_1},\ldots,x_{i_t},g_1(x),\ldots,g_m(x)) + e(x).$$
> For linear polynomials, this can be proved using the tools of Diakonikolas et al.~\cite{DGJSV09}. We were able to prove this conjecture also for quadratic polynomials, and conjecture that the same holds for all constant degrees $d$."

*(Note: Source L453 writes `$p:\R^m \to \R$` as a minor typo for `$p:\R^{t+m} \to \R$`, given its arguments `$(x_{i_1},\dots,x_{i_t}, g_1(x),\dots,g_m(x))$` on L455. Also, normalize `$\|f\|_2 = 1$` / `$\operatorname{Var}(f) = 1$` as standard — check whether `$\|e\|_2 < \tau$` is relative to `$\|f\|_2 = 1$`, since otherwise scaling `$f$` by `$\lambda$` scales `$e$` unless `$p$` absorbs the scale!)*

### Primary Definitions (`main.tex` L427–433, L450–457)

- **$\delta$-normal function:** A real function $g : \{-1, 1\}^n \to \mathbb{R}$ is *$\delta$-normal* if for every $t \in \mathbb{R}$,
  $$\bigl|\Pr_{x \sim \{-1,1\}^n}[g(x) \ge t] - \Pr_{N \sim \mathcal{N}(0,1)}[N \ge t]\bigr| < \delta,$$
  where $\mathcal{N}(0,1)$ is a standard normal random variable.
- **Regularization of a degree-$d$ polynomial $f$:** Given fixed integer $d \ge 1$ and $\delta, \tau > 0$, decompose any real multilinear degree-$d$ polynomial $f : \{-1,1\}^n \to \mathbb{R}$ (with $\|f\|_2 = 1$, or arbitrary $\|f\|_2$ with $p$ absorbing scaling — note that if $p$ is allowed to have arbitrary real coefficients, scaling $f$ simply scales $p$ and $e$, so assuming $\|f\|_2 = 1$ is strictly needed for $\|e\|_2 < \tau$ to be non-vacuous!) as
  $$f(x) = p(x_{i_1}, \dots, x_{i_t}, g_1(x), \dots, g_m(x)) + e(x),$$
  where:
  - $t = t(d, \delta, \tau)$ and $m = m(d, \delta, \tau)$ are **independent of $n$**,
  - $g_1, \dots, g_m : \{-1,1\}^n \to \mathbb{R}$ are $\delta$-normal polynomials (of degree $\le d$, or even arbitrary degree — state explicitly if $g_j$ are required to have degree $\le d$!),
  - $p : \mathbb{R}^{t+m} \to \mathbb{R}$ is a polynomial of degree bounded by a function of $d$ (indeed $d$, or $D(d, \delta, \tau)$ independent of $n$!),
  - $\|e\|_2 = (\mathbb{E}_{x \sim \{-1,1\}^n}[e(x)^2])^{1/2} < \tau$.
- **Target question:** Prove or disprove this conjecture for all constant degrees $d \ge 3$! (Note: the authors state they proved it for $d = 1$ and $d = 2$, obtaining $m \ge 1/\delta^2$ for $d = 2$ — also note the bonus quantitative question from L466–472 of getting $\delta < \exp(-m^5)$ vs $m(d,\delta,\tau)$, and carefully check the very basic obstruction for $d = 3$: can a product of three independent $\delta$-normal linear forms $g_1 g_2 g_3$ or a non-regular degree-$3$ polynomial like $x_1 x_2 \ell(x)$ or symmetric polynomial $S_3(x)$ or a high-rank cubic be decomposed with $t, m = O_{d,\delta,\tau}(1)$ and **each $g_j$ individually $\delta$-normal**? Wait: if $g_1$ is $\delta$-normal, $\mathbb{E}[g_1^2]$ is close to $1$, and a cubic like $\frac{1}{\sqrt{n}}\sum_{i=1}^n x_i y_i z_i$ IS $\delta$-normal while $\sum_{i=1}^n x_i (y_i^2)$ collapses; what about *low-rank / Schmidt-rank* vs *high-rank* degree-$3$ polynomials, using Bhowmick–Lovett / Green–Tao / invariance principles / regular decompositions of hypergraphs?)

### Scope & Explicit Non-Goals

- Do **not** confuse this with the Meka–Zuckerman (2010) PRG for PTFs (`arXiv:0910.4122`), or with the DSTW10 / HKM09 / Kane regularity lemmas (which build decision trees outputting $\varepsilon$-regular *sign* functions $\operatorname{sgn}(f|_\ell)$, not a global algebraic decomposition $p(x_{i_1},\dots,x_{i_t}, g_1,\dots,g_m) + e$ with $\delta$-normal real polynomials $g_j$!).
- For a **disproof**, you must exhibit a degree $d \ge 3$ and $\delta, \tau > 0$ (independent of $n$) such that no decomposition exists with $t, m, \deg(p)$ bounded independently of $n$ (and clarify whether $\deg(g_j) \le d$ and/or $\deg(p) \le d$ is assumed — a disproof even against unbounded $\deg(g_j)$ and $\deg(p) \le O_d(1)$ would be maximally strong!). Note that if $\deg(g_j)$ and $\deg(p)$ are completely unrestricted, one must watch out for degenerate tricks encoding arbitrary functions into a single $\delta$-normal function via tiny perturbations! So always explicitly track $\deg(g_j) \le d$ and $\deg(p) \le d$ (the natural meaning for degree-$d$ polynomials).

## Gate 1 Novelty Verification (`2026-12-10T08:05:08Z`)

- `targets/` collision check: `OK` — no matching slug or arXiv ID `0911.3473`.
- `tools/novelty_grep.py "0911.3473"`: `0` hits across `172` files.
- `tools/isitsolved_watch.py query "0911.3473"`: `counts={}`.
- Targeted web search (`"regularization" "delta-normal" OR "0911.3473" degree d polynomial`, `"Ben-Eliezer" "Lovett" "Yadin" "regularization" OR "normal"`): retrieved HKM09/DSTW10/Kane/DDS13 regularity lemmas for PTFs and juntas of degree-2 PTFs; no paper found settling the Ben-Eliezer–Lovett–Yadin global algebraic $\delta$-normal decomposition conjecture for general constant $d \ge 3$.
- **Cached primary source:** `tools/.arxiv_cache/eprint/0911.3473/main.tex` (arXiv `0911.3473v3`, 2009-11-18).

## Gate 2.5 & Gate 3 Novelty Adjudication (`2026-12-10T09:49:20Z`) & Prior-Art Attribution

- **Receipts:** [notes/novelty-gate2.md](notes/novelty-gate2.md), [notes/novelty-gate2.5.md](notes/novelty-gate2.5.md), [notes/novelty-gate3.md](notes/novelty-gate3.md) (`PASS — NOVEL (Option A: poly(1/δ, log(1/τ))^d Boolean Regularization + Jointly Φ(t+m)-Normal Upgrade)`).
- **Mandatory Prior-Art Attribution — De & Servedio (*STOC* 2014) and De–Mossel–Neeman (*CCC* 2017):**
  - **Anindya De and Rocco A. Servedio** (*"Efficient Deterministic Approximate Counting for Low-Degree Polynomial Threshold Functions"*, *STOC* 2014, p. 832 / `arXiv:1311.7178` / `ECCC TR13-173`; followed by **De, Mossel, and Neeman**, *CCC* 2017 / `arXiv:1701.01483`, `1701.01485`) introduced eigenregularity and proved a **Gaussian** multilinear Wiener-chaos decomposition (`Theorem 9` `Regularize-Poly_\beta`, `Lemma 36` `Decompose-One-Wiener`, `Theorem 7` Malliavin–Stein CLT).
  - Although `DS14` did not cite `0911.3473` and did not state a Boolean regularization theorem over $\{-1,1\}^n$ (reducing Boolean counting via `DSTW10` + `MOO10`), combining `DS14` Theorem 9 / Lemma 36 (whose disjoint-variable splits preserve multilinearity) with $\max_i \operatorname{Inf}_i(A) \le d \lambda_{\max}(A)^2$, `MOO10`, and $d=1$ linear heavy-variable splitting yields the *qualitative* (and arbitrary-growth-function) Boolean BLY09 conjecture in ~1 page—with **Ackermann-type** bounds (`Theorem 9`) or **height-$d$ tower-of-exponentials** bounds (`Lemma 36` incurs $\sum c_j^2 \le (2^q/\eta)^{4(m-1)}$ per level).

## Candidate Resolution Summary (`PROOF.md`, `verify.py`)

- **Theorem 1 (`PROOF.md` §3):** First explicit Boolean regularization theorem directly proving Ben-Eliezer–Lovett–Yadin (`0911.3473v3` §1.2 Item 4) with **polynomial-in-$1/\delta$, polylogarithmic-in-$1/\tau$** bounds and polynomial $\ell_1$-coefficient weight:
  $$m \le C_d \, \delta^{-5(d-1)} \left(\ln\frac{2}{\delta\tau}\right)^{d-1}, \qquad t \le C_d \, \delta^{-(5d-3)} \left(\ln\frac{2}{\delta\tau}\right)^d, \qquad \mathrm{Coeff}(p) \le C_d \, \delta^{-(5d-3)/2} \left(\ln\frac{2}{\delta\tau}\right)^{d - 1/2},$$
  via fixed-step contraction-SVD energy decrement ($\lambda_k = \sigma_k / \sqrt{\binom{r}{a}}$, $\sum \lambda_k^2 \le 1$, zero coefficient blow-up) and a self-contained finite-dimensional Gaussian Stein–IBP + $C^4$ Lindeberg CLT with $d$-independent influence exponent $\delta^{-5}$.
- **Theorem 2 (`PROOF.md` §4):** Strong Boolean arbitrary-growth-function upgrade directly overcoming `main.tex` L466–472 ($\delta < \exp(-m^5)$): for any non-increasing $\Phi : \mathbb{N} \to (0, 1)$, decomposes $f = p(x_J, g_1, \dots, g_m) + e$ ($\|e\|_2 < \tau$) with $g_1, \dots, g_m$ homogeneous, supported on $[n] \setminus J$, pairwise orthonormal, jointly $\Phi(t+m)$-close in multivariate orthant CDF distance to $\mathcal{N}(0, I_m)$, and $\|p(x_J, N)\|_2 \le \sqrt{2}(1+\tau)$.
- **Literal-Statement Degeneracy (`PROOF.md` §0.2, Proposition 0):** Explicitly documents the unconstrained 2-polynomial cancellation trick ($m=2, e \equiv 0$) and why Theorems 1–2 enforce genuine non-degenerate structural bounds.
- **Verification (`verify.py`):** Pure stdlib, exact `int`/`Fraction` arithmetic (zero `float`/`complex`/`/`/negative `**`/`random`), passing `.venv/bin/python -B -W error -u verify.py` across all 6 suites (`ALL 6 VERIFICATION SUITES PASSED: PASS`).

