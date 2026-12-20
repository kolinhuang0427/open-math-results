---
source: "Joshua A. Grochow and Toniann Pitassi, 'Circuit complexity, proof complexity, and polynomial identity testing', arXiv:1404.3820v1 [cs.CC] (2014-04-15; J. ACM 65(6), 2018), Appendix `geom.tex` §\\ref{app:geom} `def:geompf` (L8–16) and `open` `question:geometric` (L20–22); default VP-IPS convention in compiled `eabs.tex` (L65)."
status: reported
owner: scout-1
updated: 2026-12-20T21:24:00Z
identifiers:
  - arXiv:1404.3820
  - arXiv:1404.3820v1
  - doi:10.1145/3230742
  - question:geometric
  - def:geompf
  - Geometric IPS
  - Grochow
  - Pitassi
---

# Target: Grochow–Pitassi `1404.3820v1` Open Question `question:geometric`

- **Started (UTC):** `2026-12-20T20:54:17Z`
- **Domain:** Algebraic Proof Complexity (Geometric IPS vs. IPS)

## Verbatim Primary Statement (`arXiv:1404.3820v1`)

Macros from `main.tex`: `\newcommand{\definedWord}[1]{\emph{#1}}`, `\newcommand{\F}{\ensuremath{\mathbb{F}}}`, `\newcommand{\I}{\ensuremath{\text{IPS}}\xspace}`, `\newcommand{\f}{y}`.

From `geom.tex` L2 (Boolean system definition):
```latex
for any Boolean system of equations, which are those that include $x_1^2 - x_1 = \dotsb = x_n^2 - x_n = 0$, or multiplicative Boolean equations---those that include $x_1^2 - 1 = \dotsb = x_n^2 - 1 = 0$---the system of polynomials has a common zero if and only if $0$ is in the \emph{closure} of the image of $F$.
```

From `geom.tex` L8–16 (`def:geompf`):
```latex
\begin{definition}[The Geometric Ideal Proof System] \label{def:geompf}
A \definedWord{geometric \I certificate} that a system of $\F$-polynomial equations $F_1(\vec{x}) = \dotsb = F_m(\vec{x}) = 0$ is unsatisfiable over $\overline{\F}$ is a polynomial $C \in \F[\f_1, \dotsc, \f_m]$ such that
\begin{enumerate}
\item \label{condition:geom_nonzero} $C(0,0,\dotsc,0) = 1$, and

\item \label{condition:geom_ideal} $C(F_1(\vec{x}), \dotsc, F_{m}(\vec{x})) = 0$. In other words, $C$ is a polynomial relation amongst the $F_i$.
\end{enumerate}
A \definedWord{geometric \I proof} of the unsatisfiability of $F_1 = \dotsb = F_m = 0$, or a \definedWord{geometric \I refutation} of $F_1 = \dotsb = F_m = 0$, is an $\F$-algebraic circuit on inputs $\f_1, \dotsc,\f_m$ computing some geometric certificate of unsatisfiability.
\end{definition}
```

From `geom.tex` L18–22 (`question:geometric`):
```latex
If $C$ is a geometric certificate, then $1-C$ is an \I certificate that involves only the $\f_i$'s, somewhat the ``opposite'' of a Hilbert-like certificate. Hence the smallest circuit size of any geometric certificate is at most the smallest circuit size of any algebraic certificate. We do not know, however, if these complexity measures are polynomially related:

\begin{open} \label{question:geometric}
For Boolean systems of equations, Geometric \I polynomially equivalent to \I? That is, is there always a geometric certificate whose circuit size is at most a polynomial in the circuit size of the smallest algebraic certificate?
\end{open}
```

From `eabs.tex` L65 (compiled in `main.tex` L147; `intro.tex` is commented out at `main.tex` L148):
```latex
For any class $\mathcal{C}$ of polynomial families, we may speak of $\mathcal{C}$-\I proofs of a family of systems of equations $(\mathcal{F}_n)$ where $\mathcal{F}_n$ is $F_{n,1}(\vec{x}) = \dotsb = F_{n,\poly(n)}(\vec{x}) = 0$. When we refer to \I without further qualification, we mean $\cc{VP}$-\I, that is, the family of \I proofs should be computed by circuits of polynomial size \emph{and polynomial degree}, unless specified otherwise.
```

*(Note on typo in source L18: "at most" is a typo for "at least", since geometric certificates are a subset of $1 - \text{IPS}$ certificates.)*

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-12-20T20:54Z–21:00Z`
- **Local repo (`targets/`, `INDEX.md`, `RESULTS.md`):** Only `grochow-pitassi-2014-ips-vs-ef` (`screened`) existed; no `geometric-ips` target.
- **`tools/novelty_grep.py`:** `0` hits across `242` files for `"Geometric IPS"`, `"question:geometric"`, `"Hilbert-like"`, `"1404.3820"`.
- **`tools/isitsolved_watch.py query`:** `1404.3820` `0` hits; `"Geometric IPS"` `5` unrelated report hits; `"IPS"` `0` Grochow–Pitassi hits.
- **arXiv (`tools/arxiv_fetch.py`):**
  - Queried `"geometric IPS" OR "geometric ideal proof system" OR "geometric certificate" IPS` (noisy matches, no settlement).
  - Checked **Grochow–Kumar–Saks–Saraf (`arXiv:1701.01717v1`, GKSS17)** §4.2 L303: explicitly notes *"it is an open question whether Geometric IPS can p-simulate general IPS"*.
  - Checked **Robert Andrews (`arXiv:2505.10675v1`, CCC 2025)** *"Algebraic Pseudorandomness in $VNC^0$"*: cites **Kayal (2009, Thm. 12)** for the annihilator degree bound $\ge d^n$ on the *satisfiable* tuple $(x_1^d - 1, \dots, x_n^d - 1, \sum x_i - n)$ in char $0$ (L109–116), and derives unconditional Geometric $\mathsf{VAC}^0$-IPS and conditional Geometric $\mathsf{VF}$/$\mathsf{VBP}$-IPS lower bounds via $\mathsf{VNC}^0$ hitting set generators for non-Boolean systems (L265–281, L1410–1505). Does **not** separate Geometric $\mathsf{VP}$-IPS from $\mathsf{VP}$-IPS, does not modify Kayal's tuple to an unsatisfiable Boolean system, and does not construct $\mathcal{F}_n^{\mathrm{cube}}$.
  - Checked **Forbes–Shpilka–Tzameret–Wigderson (`arXiv:1606.05050`)**: `0` mentions of Geometric IPS.
- **Web (`search_web`) & APIs:**
  - `CrossRef` (200): returned *J. ACM* 65(6), 2018 (`Grochow–Pitassi`).
  - `Zenodo` (200): `0` hits for `"geometric IPS" OR "geometric ideal proof"`.
  - `S2` (429), `OpenAlex` (429), `HAL` (HTML response, not JSON): rate-limited/unavailable.
  - `search_web` queries for `"geometric IPS"`, `"Grochow" "Pitassi" "polynomial equivalence"`, `"VP-IPS"`, `"exponential degree"`, `"Kayal" "Geometric IPS"`, `"2505.10675"`: no settlement of `question:geometric` found.
- **Scope not covered:** Paid/paywalled non-arXiv proceedings, *J. ACM* 2018 PDF body (to check if any footnote was added relative to `arXiv:1404.3820v1`), S2/OpenAlex citation graphs (HTTP 429). Gate 2 (`@watch`) should verify *J. ACM* 2018 and post-2025 citations.

## Settlement Summary

- **Verdict:** **FALSE** under the paper's explicit default $\mathsf{VP}$-IPS definition (`eabs.tex` L65: polynomial size **and polynomial degree**), unconditionally over **every field $\mathbb{F}$** (all characteristics, including $\mathbb{F}_2$). Full proof in [COUNTEREXAMPLE.md](file:///Users/kolin/Documents/open-math/targets/grochow-1404.3820-geometric-ips/COUNTEREXAMPLE.md), verified by [verify.py](file:///Users/kolin/Documents/open-math/targets/grochow-1404.3820-geometric-ips/verify.py) (`PASS`).
- **Caveat on second sentence of `question:geometric`:** If the second sentence (*"whose circuit size is at most a polynomial in the circuit size of the smallest algebraic certificate"*) is read **without** the $\mathsf{VP}$ polynomial-degree requirement (allowing unbounded-degree algebraic circuits of size $s$ and degree $2^s$), our degree bound does **not** unconditionally refute it; however, for constant-free circuits over $\mathbb{Z}$ (where our system $\mathcal{F}_n^{\mathrm{cube}}$ still has $1 \in I_{\mathbb{Z}}$ and size-$2n$, degree-$2$ $\mathrm{IPS}_{\mathbb{Z}}$ refutation), a polynomial-size geometric certificate directly refutes the Shub–Smale $\tau$-conjecture.
