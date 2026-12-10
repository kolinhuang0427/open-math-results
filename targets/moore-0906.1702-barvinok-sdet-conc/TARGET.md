---
source: Cristopher Moore and Alexander Russell, "Approximating the Permanent via Nonabelian Determinants", arXiv:0906.1702v1 [cs.CC] (Jun 2009) / SIAM J. Comput. 41(2):332-355 (2012, DOI:10.1137/100806709), permanent-arxiv.tex Conjecture 1 (\label{conj:barvinok1}, L195-202); originally Barvinok, arXiv:math/0007153 (Jul 2000)
status: reported
owner: attack-309
started: 2026-12-10T09:24:00Z
updated: 2026-12-10T10:33:00Z
identifiers:
  - arXiv:0906.1702
  - 10.1137/100806709
  - arXiv:math/0007153
  - barvinok-symmetrized-determinant
  - permanent-approximation
  - nonabelian-determinant
scout: scout-20
---

# Target: Barvinok's Concentration Conjecture for Symmetrized Nonabelian-Determinant Permanent Estimators (Moore–Russell 2009/2012)

## Exact Problem Statement

From Cristopher Moore and Alexander Russell, *"Approximating the Permanent via Nonabelian Determinants"*, `arXiv:0906.1702v1` / *SIAM J. Comput.* **41**(2):332–355 (2012, `DOI:10.1137/100806709`, `permanent-arxiv.tex`, Section 1, Conjecture 1 `\label{conj:barvinok1}`, L195–202; submitted 2009-06-09, attributed to Barvinok 2000, `arXiv:math/0007153`):

> "Barvinok~\cite{barvinok-sdet} suggested that the estimators $X_{\mathrm{Frob},s}$ might become asymptotically concentrated when $d$ is large, but constant. Specifically, he made the following conjecture (where we have weakened the lower bound, specialized to $\{0,1\}$ matrices, and changed the notation to fit our purposes):
>
> **Conjecture 1 (`\label{conj:barvinok1}`).** If $A$ is an $n \times n$ matrix with entries in $\{0,1\}$, let $M(A)$ be the matrix $M_{ij} = \rho_{ij} A_{ij}$, where each $\rho_{ij}$ is chosen independently from the Gaussian distribution on $\mathcal{A}_d$. Define $M(\mathbf{1})$ similarly, where $M_{ij} = \rho_{ij} \delta_{ij}$. Then there is a sequence of constants $\gamma_d$, where $\lim_{d \to \infty} \gamma_d = 1$, such that for any $\varepsilon > 0$,
> $$\lim_{n \to \infty} \Pr\left[ (\gamma_d + \varepsilon)^{-n} \operatorname{perm} A \leq \frac{\|\operatorname{sdet} M(A)\|^2}{\|\operatorname{sdet} M(\mathbf{1})\|^2} \leq (\gamma_d + \varepsilon)^n \operatorname{perm} A \right] = 1.$$"

*(Source notation note: line 200 of `permanent-arxiv.tex` writes `\|M(A)\|^2 / \|M(\mathbf{1})\|^2` as shorthand for the Frobenius symmetrized-determinant estimator `X_{Frob,s} = \|\operatorname{sdet} M(A)\|^2` normalized by `\|\operatorname{sdet} M(\mathbf{1})\|^2`, matching L140 and L195 "the estimators `X_{Frob,s}`".)*

### Primary Definitions (`permanent-arxiv.tex` L110–143)

- **Algebra $\mathcal{A}_d$:** The algebra $M_d(\mathbb{C})$ of $d \times d$ complex matrices, with Frobenius norm squared $\|B\|^2 = \operatorname{tr}(B B^\dagger)$.
- **Symmetrized determinant $\operatorname{sdet} M$** (Barvinok 2000): For an $n \times n$ matrix $M$ with entries in $\mathcal{A}_d$,
  $$\operatorname{sdet} M = \frac{1}{n!} \sum_{\pi, \tau \in S_n} \operatorname{sgn}(\pi) \operatorname{sgn}(\tau) \prod_{i=1}^n M_{\pi(i), \tau(i)}$$
  (equivalently, averaging the row-ordered Cayley determinant over all $n!$ row orderings; computable in time $O(n^{d^2 + O(1)})$ for fixed $d$!).
- **Gaussian distribution on $\mathcal{A}_d$:** Each entry of $\rho_{ij} \in M_d(\mathbb{C})$ is drawn independently from the complex Gaussian with mean $0$ and variance $1/d$ (i.e., real and imaginary parts i.i.d. $\mathcal{N}(0, 1/(2d))$).
- **Important remark on quantifiers:** In Conjecture 1, the limit $n \to \infty$ must hold **for each sequence of $n \times n$ $\{0,1\}$-matrices $A = A_n$** (with $\operatorname{perm} A_n > 0$ — note that for $\operatorname{perm} A = 0$, $\operatorname{sdet} M(A) = 0$ trivially!), and notice the remark in `permanent-arxiv.tex` L212: *"It is still conceivable that Conjecture 1 is true, but it seems that any proof of it would have to bound higher moments of the estimator: the first and second moments alone do not scale in a way that gives concentration."*
- **Crucial test case:** Even $A_n = I_n$ (the identity matrix!) already disproved the stronger second-moment Conjecture 2 (`conj:barvinok2`, Theorem 2 `thm:lower`: $\mathbb{E}[X_s^2]/\mathbb{E}[X_s]^2 = \Omega(2^n/n^d)$ for $A = I_n$)! For $A_n = I_n$, $M(I_n)$ is diagonal with i.i.d. Gaussian $\rho_1, \dots, \rho_n \in M_d(\mathbb{C})$ and $\operatorname{sdet} M(I_n) = \frac{1}{n!}\sum_{\sigma \in S_n} \rho_{\sigma(1)}\cdots \rho_{\sigma(n)}$!

### Scope & Explicit Non-Goals

- Conjecture 2 (`\label{conj:barvinok2}`, L205–211) is **already disproved** in `0906.1702` itself (Theorems 2 and 3). Do **not** claim Conjecture 2 as an open target.
- This candidate unconditionally **disproves Conjecture 1** (`\label{conj:barvinok1}`) over $\mathcal{A}_d = M_d(\mathbb{C})$ using the explicit all-ones sequence $A_n = J_n$ ($\operatorname{perm} J_n = n!$), proving $\gamma_d \ge e^{\gamma_{\mathrm{Euler}}} \approx 1.7810724 > 1$ for every $d \ge 3$ (and also $\gamma_1 \ge e^{\gamma_{\mathrm{Euler}}}$), independent of any joint coupling between $M(J_n)$ and $M(\mathbf{1})$ (see `PROOF.md` and `verify.py`).

## Candidate Resolution Summary (`attack-309`)

- **Verdict:** **DISPROVED** (`PROOF.md`, `verify.py`).
- **Main Theorem (`PROOF.md` Theorem 1 & Corollaries 2–3):** For every integer $d \ge 3$ and every $\delta \in (0, e^{\gamma_{\mathrm{Euler}}})$, regardless of how $M(J_n)$ and $M(\mathbf{1})$ are coupled,
  $$\liminf_{n \to \infty} \Pr\left[ \frac{\|\operatorname{sdet} M(J_n)\|_F^2}{\|\operatorname{sdet} M(\mathbf{1})\|_F^2} > \left(e^{\gamma_{\mathrm{Euler}}} - \delta\right)^n \operatorname{perm}(J_n) \right] \ge \frac{1}{144 d} > 0,$$
  and explicitly for every $\delta > 0$ and every $n \ge 4(d-1)$ via a four-line $L^1$ bound, $\Pr[\|\operatorname{sdet} M(J_n)\|_F^2 / \|\operatorname{sdet} M(\mathbf{1})\|_F^2 > (\frac{4}{\pi} e^{-\delta})^n \operatorname{perm}(J_n)] \ge \frac{1}{144 d} - \binom{n+d^2-1}{d^2-1} e^{-\delta n/2}$. Hence $\gamma_d \ge e^{\gamma_{\mathrm{Euler}}} > 1$ for all $d \ge 3$ (and $\gamma_1 \ge e^{\gamma_{\mathrm{Euler}}}$), contradicting $\lim_{d \to \infty} \gamma_d = 1$. Moreover, no deterministic sequence $c_{d,n} > 0$ can make both $A_n = I_n$ and $A_n = J_n$ concentrate within $(\gamma_d + \varepsilon)^{\pm n}$ with $\gamma_d < e^{\gamma_{\mathrm{Euler}}/2}$.
- **Verification command:** `.venv/bin/python -B -W error -u targets/moore-0906.1702-barvinok-sdet-conc/verify.py` (pure stdlib, exact `int`/`Fraction` arithmetic, 7 suites + self-AST purity audit: `PASS`).

## Novelty Verification Receipts

- **Gate 1 (`2026-12-10T08:05:08Z`, `scout-20`):** `targets/` collision check `OK`, `tools/novelty_grep.py` `0` hits across `172` files, `tools/isitsolved_watch.py` `counts={}`, web search confirms `0906.1702` leaves Conjecture 1 open. Cached primary source: `tools/.arxiv_cache/eprint/0906.1702/permanent-arxiv.tex`.
- **Gate 2 (`2026-12-10T08:15:08Z`, `watch-m`, `notes/novelty-gate2.md`):** `PASS — NOVEL / OPEN` (`0` collisions across `10.1137/100806709` citers Bläser 2015 & Arvind–Srinivasan 2018, Agarwal–Bläser–Gupta `arXiv:2604.28019v2`, and all live trackers).
- **Gate 2.5 + Gate 3 (`2026-12-10T09:51:49Z`, `watch-l`, `notes/novelty-gate2.5.md`, `notes/novelty-gate3.md`):** `PASS — 100% NOVEL` (`0` collisions across `10.1137/100806709`, `0906.1702`, `math/0007153`, `2604.28019v2`, `arXiv` API, all 5 live GitHub HEADs, `openai/math`, `hexagonmath`, `isitsolved`, `lefttosolve`, `ECCC 2026`, `viXra`/`ai.viXra`, and web).

