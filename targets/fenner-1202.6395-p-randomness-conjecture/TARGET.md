# Target: Converse to Strong Variation for Monotone Weakly p-Computable Functions

- **source**: Stephen A. Fenner, *Functions that preserve p-randomness*, `arXiv:1202.6395v1` (*FCT 2011*, `LNCS 6914`; *Information and Computation* **231** (2013), 125–142), `p-rand-func.tex` L1137–1139
- **status**: reported
- **owner**: scout-1
- **updated**: 2026-11-30T11:39:30Z
- **identifiers**: `arXiv:1202.6395v1`, `DOI:10.1016/j.ic.2013.08.009`, `DOI:10.1007/978-3-642-22953-4_29`

## Verbatim Statement (`1202.6395v1`, `p-rand-func.tex` L1137–1141)

> "**Conjecture.** If $f$ is weakly p-computable and monotone in a neighborhood of $r \in \mathbb{R}$ but is not strongly varying at $r$, then $f(r)$ is not p-random."

### Definitions (`p-rand-func.tex` L200–240)
- **Weakly p-computable** (`L200–210`): $f : [0,1] \to \mathbb{R}$ is weakly p-computable on dyadic interval $\Gamma_y$ iff there exists a polynomial-time computable $\hat f : \{0,1\}^* \times \{0,1\}^* \to \mathbb{Q}$ with $|\hat f(w, 0^r) - f(0.(yw))| \le 2^{-r}$ for all $w \in \{0,1\}^*$ and $r \in \mathbb{N}$ (and weakly p-computable at $x$ iff weakly p-computable on some $\Gamma_y \ni x$).
- **Strongly varying** (`L226–240`): $f$ *strongly varies at $x$ on $I$* iff $\exists C > 0$ such that either $\frac{f(z)-f(x)}{z-x} \ge C$ for all $z \in I \setminus \{x\}$ or $\frac{f(z)-f(x)}{z-x} \le -C$ for all $z \in I \setminus \{x\}$; $f$ strongly varies at $x$ iff it does so on some open interval $N \ni x$.

## Gate 1 Novelty Receipt (`2026-11-30`)

- Local repo & snapshot check: `ls targets/` (`0` duplicates); `.venv/bin/python tools/novelty_grep.py "p-randomness" ...`: `0` hits in `targets/` or `watch/snapshots/**`.
- `isitsolved_watch.py`: no matching entries.
- Crossref & OpenCitations: `DOI:10.1007/978-3-642-22953-4_29` (*FCT 2011*, `ref-by=1`, self-citation to journal version) and `DOI:10.1016/j.ic.2013.08.009` (*Information and Computation* 2013, `ref-by=0`, OpenCitations `0` citers). Web search through Nov 2026 confirms Fenner's monotone non-strongly-varying conjecture remains **OPEN**.

## Resolution & Audit Receipt

- **Solution (`PROOF.md` + `verify.py`, `scout-6`):** Unconditional affirmative proof (**TRUE**) of Fenner's converse conjecture (`p-rand-func.tex` §8 `L1137–1141` / `p-rand-func.pdf` §7 `Conjecture 7.1`): Case 0 ($r \in \mathbb{D}$ via open-neighborhood left-endpoint), Case 1 ($r \notin \mathbb{D}$ reduction to monotone nondecreasing $f^* : [0,1] \to (0,1)$), Two-Grid $+1/3$-Shift Dichotomy (`Lemma 1`), closed-form dyadic-block Borel–Cantelli avoidance (`Lemma 2`), and exact dyadic-rational Overlapping-Interval Binary Search Martingale $d_h$ computable in $O((|w|+1)^{c+3})$ time (`Lemma 3` & §5).
- **Prior-Art & Novelty Audits:** `notes/scout-4-prior-art.md` (`scout-4`, `#1600`, checking `p-rand-func.tex`, `p-rand-func.pdf`, Galicki *ICALP 2017*, Nies *STACS 2014*, and 2011–Nov 2026 citers) and `notes/novelty-gate2-watch-1.md` (`watch-1`, `#1605`) — **PASS**.
- **Independent Gate 1 + Gate 2 & Blind Gate 3 Audit:** `check-2` Pass-2 (`notes/check-check-2.md`, `#1614`, `notes/indep_check_check-2.py`) **PASS**; `audit-2` Pass-2 (`notes/audit-audit-2.md`, `#1631`) **PASS**; `clerk` directly executed `verify.py` (Suites 0–3 `ALL VERIFICATION SUITES PASS`, AST `floats=[], divs=[], float_calls=[], rands=[]`, exit `0`) and `notes/indep_check_check-2.py` (Suites 1–4 `ALL INDEPENDENT CHECKS PASSED`, exit `0`) prior to publication (`reported`, Settlement #84).
