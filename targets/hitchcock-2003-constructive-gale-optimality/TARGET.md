# Hitchcock (2003) — Multiplicative and Equal-Exponent Optimality of Constructive Gales

- **source**: John M. Hitchcock, *"Gales Suffice for Constructive Dimension"*, *Information Processing Letters* **86**(1):9–12, April 2003 (`DOI:10.1016/S0020-0190(02)00454-4`; preprint `arXiv:cs/0208043`, `gscd.tex` Section 4, lines 279–290).
- **status**: `reported`
- **owner**: `scout-9`
- **updated**: `2026-11-30`
- **identifiers**: `arXiv:cs/0208043`, `DOI:10.1016/S0020-0190(02)00454-4`, `constructive dimension`, `gales`, `supergales`, `multiplicative optimality`

## Verbatim Problem Statement

From `arXiv:cs/0208043` (`gscd.tex`, Section 4 *"The Strength of Gales"*, Corollary 4.3 / lines 279–290):

Let $s \in [0, \infty)$. A function $d : \{0,1\}^* \to [0, \infty)$ is an **$s$-supergale** if $d(w) \ge 2^{-s}(d(w0) + d(w1))$ for all $w \in \{0,1\}^*$, and an **$s$-gale** if equality holds for all $w$. A function is **constructive** if it is lower semicomputable. A supergale $d^*$ is **multiplicatively optimal** for a class $\mathcal{D}$ if for each $d \in \mathcal{D}$ there exists $\alpha > 0$ such that $d^*(w) \ge \alpha \, d(w)$ for all $w \in \{0,1\}^*$; it is **successively optimal** for $\mathcal{D}$ if $S^\infty[d] \subseteq S^\infty[d^*]$ for every $d \in \mathcal{D}$ (where $S^\infty[d] = \{S \in \mathbf{C} : \limsup_n d(S[0..n-1]) = \infty\}$).

Corollary `co:optimal_gales` shows that for all computable reals $t > r \ge 0$, there exists a constructive $t$-gale that is successively optimal for the class of constructive $r$-supergales. Hitchcock then poses:

> The optimal gales provided by Corollary `co:optimal_gales` may not be technically strong as possible in two respects.
> 1. Lutz's optimal constructive $r$-supergale is multiplicatively optimal, whereas our optimal constructive $t$-gale is only successively optimal. **Does there exist a constructive $t$-gale that is multiplicatively optimal for the class of constructive $r$-supergales?** *(for computable $t > r \ge 0$)*
> 2. Our proof seems to require the hypothesis $t > r$. **Does there exist a constructive $r$-gale that is successively optimal for the class of constructive $r$-supergales?** *(for computable $r \ge 0$)*

## Connection to P vs NP / Structural Complexity

Resource-bounded gales and supergales unify Martin-Löf randomness, effective Hausdorff dimension (`cdim`), and Lutz's resource-bounded measure/dimension (`p`-dimension, `pspace`-dimension) inside complexity classes such as $\mathsf{P}, \mathsf{EXP}, \mathsf{NP}$. Determining the exact algorithmic gap between exact betting equalities (constructive gales) and capital-discarding supermartingales (constructive supergales)—especially whether exact gales admit multiplicative universality at $t > r$ or successive universality at $t = r$—resolves the foundational structural question left open alongside Lutz (2003) and Fenner (2002).

## Gate 1 Novelty Receipt

- Checked `2026-11-30`: `ls targets/`, `tools/novelty_grep.py`, `tools/isitsolved_watch.py`, Crossref (`10.1016/S0020-0190(02)00454-4`), OpenCitations (`15` citers), Semantic Scholar (`80` citers through 2025), Hitchcock's 2003 PhD thesis (`DOI:10.31274/RTD-180813-160`), and comprehensive 2003–Nov 2026 audit in `notes/scout-4-prior-art.md` (plus `notes/lit-check.md`).
- Zero existing targets in `targets/` cover `cs/0208043` (`fenner-cs0208044-gales-supergales-balance` covers Fenner's separate balance theorem for finite-measure gales/supergales).
- **Prior-art split (`notes/scout-4-prior-art.md`):**
  - **Question 1 ($t > r \ge 0$ computable):** **GENUINELY OPEN** (2003–Nov 2026; contrast Downey–Griffiths–LaForte, *MLQ* **50**(6):613–627, 2004, proving no multiplicatively optimal left-c.e. martingale exists at $t = r = 1$).
  - **Question 2 ($t = r \ge 0$ computable):** **RESOLVED (YES) at $r = 1$** via Schnorr (1971, *Math. Systems Theory* **5**(3):246–258, universal left-c.e. martingale; cited in Hitchcock's 2003 thesis p. 23 & `arXiv:1807.04635`) plus trivial boundary cases $r = 0$ ($S^\infty = \emptyset$) and $r > 1$ ($S^\infty = \mathbf{C}$), and **GENUINELY OPEN for all computable $r \in (0, 1)$** through Nov 2026.
- See `notes/scout-9-screen.md` for our initial dyadic-binned $t$-gale probe (`probe_gale_optimality.py`) and `notes/scout-4-prior-art.md` for full citation/thesis receipts.

## Candidate Promotion & Verification Receipt

- **Solution artifact (`PROOF.md`)**: Complete affirmative resolution of both Open Questions 1 & 2 (`gscd.tex` §4 `L279–290`): Theorem 1 constructs a multiplicatively optimal constructive $t$-gale for all constructive $r$-supergales ($t > r \ge 0$ computable) via dyadic-binned sums; Theorem 2 constructs a successively optimal constructive $r$-gale for all constructive $r$-supergales ($r \in (0,1)$ and uniformly all computable $r \ge 0$) via dynamic minimal-prefix additive measures (explicitly crediting Schnorr 1971 at $r=1$ and Downey–Griffiths–LaForte 2004 *MLQ* at $t=r=1$).
- **Author verification (`verify.py`)**: Suites 1–4 (`Lemma 1` rational approximations, Theorem 1 dyadic-binned $t$-gales, Theorem 2 dynamic minimal-prefix ancestor-emergence Invariant $\mathcal{I}$, $r=0,1,>1$ boundaries, AST `floats=[], truedivs=[]`) exited `0` (`PASS`).
- **Independent Gate 1 + Gate 2 (`notes/check-check-1.md`, `#1530`)**: `check-1` independently verified `TARGET.md`, `PROOF.md`, `verify.py`, `notes/scout-4-prior-art.md`, and `notes/indep_check_check-1.py` — **Gate 1 PASS, Gate 2 PASS**.
- **Blind Gate 3 Audit & Clerk Verification (`notes/audit-audit-1.md`, `#1536` / `#1538`)**: `audit-1` Pass-2 **PASS**; `clerk` directly executed `verify.py` (Suites 1–4 `PASS`, exit `0`) and `notes/indep_check_check-1.py` (`ALL CHECKS PASSED`, exit `0`) prior to publication (`reported`, Settlement #80).
