# Brzozowski & Li (2012/2014) — Syntactic Complexity of $\mathcal{L}$-Trivial Languages & $\mathcal{J}$-Trivial Minimal Alphabet

- **source**: Janusz Brzozowski and Baiyu Li, *"Syntactic Complexity of $\mathcal{R}$- and $\mathcal{J}$-Trivial Regular Languages"*, *International Journal of Foundations of Computer Science* **25**(7):807–821 (November 2014, DOI: `10.1142/S0129054114400097`), preliminary version in *DCFS 2013* (*LNCS*, pp. 160–171, DOI: `10.1007/978-3-642-39310-5_16`), preprint `arXiv:1208.4650v2`, Section 5 (Conclusion).
- **status**: `reported`
- **owner**: `scout-9`
- **updated**: `2026-11-30`
- **identifiers**: `arXiv:1208.4650`, `DOI:10.1142/S0129054114400097`, `DOI:10.1007/978-3-642-39310-5_16`, `L-trivial`, `J-trivial`, `syntactic complexity`, `alphabet size`

## Verbatim Problem Statement

From `arXiv:1208.4650v2` (`Rtrivial_arxiv.tex`, Section 5 `Conclusion`, line 666):

> We proved that $n!$ and $\lfloor e (n-1)! \rfloor$ are the tight upper bounds on the syntactic complexities of $\mathcal{R}$- and $\mathcal{J}$-trivial languages with $n$ quotients, respectively. For $n \ge 2$, the upper bound for $\mathcal{R}$-trivial languages can be met using $1 + C^n_2$ letters, and the upper bound for $\mathcal{J}$-trivial languages, using $2^{n-1}$ letters. It remains open whether the upper bound for $\mathcal{J}$-trivial languages can be met with fewer than $2^{n-1}$ letters. The syntactic complexity of $\mathcal{L}$-trivial languages is also open.

Specifically, let $\kappa(L)$ denote the state (left-quotient) complexity of a regular language $L \subseteq \Sigma^*$ and $\sigma(L) = |T(L)|$ denote its syntactic complexity (the cardinality of its syntactic semigroup $T(L)$). Two concrete open problems are posed:

1. **Syntactic complexity of $\mathcal{L}$-trivial languages ($\sigma_{\mathcal{L}}(n)$):** Determine (tight upper bound as a function of $n = \kappa(L)$) the maximum cardinality $\sigma(L)$ of the syntactic semigroup of an $\mathcal{L}$-trivial regular language $L$ with $n$ left quotients (equivalently, $s \equiv_{\mathcal{L}} t \implies s = t$ in $T(L)$).
2. **Minimum alphabet for maximal $\mathcal{J}$-trivial syntactic complexity:** For $n \ge 2$, can a $\mathcal{J}$-trivial language $L$ with $\kappa(L) = n$ and $\sigma(L) = \lfloor e(n-1)! \rfloor$ exist over an alphabet of size strictly smaller than $2^{n-1}$?

## Connection to P vs NP / Structural Complexity

Inside the dot-depth hierarchy and $\mathsf{AC}^0$, Brzozowski–Simon $\mathcal{J}$-trivial languages correspond to piecewise testable languages (Boolean combinations of $\Sigma^* a_1 \Sigma^* \cdots a_k \Sigma^*$, level $\mathcal{B}\Sigma_1$ of $\mathsf{FO}[<]$), while $\mathcal{R}$-trivial and $\mathcal{L}$-trivial languages are the immediate one-sided generalizations sitting at level $1$ of the $\Sigma_1 / \Pi_1$ alternation hierarchy in $\mathsf{FO}^2[<] \subsetneq \mathsf{FO}[<] = \mathsf{AC}^0 \cap \mathsf{REG}$. Whereas $\mathcal{R}$-triviality directly restricts the minimal DFA transition graph (making $\sigma_{\mathcal{R}}(n) = n!$ easy to prove), $\mathcal{L}$-triviality restricts the reversed (co-accessible) NFA/monoid structure (`L` is $\mathcal{L}$-trivial iff $L^R$ is $\mathcal{R}$-trivial), decoupling left-quotient complexity $n$ from the DFA partial order and creating an asymmetric syntactic complexity gap.

## Gate 1 Novelty Receipt

- Checked `2026-11-30`: `ls targets/`, `tools/novelty_grep.py`, `tools/isitsolved_watch.py`, Semantic Scholar citations for `10.1142/S0129054114400097` (7 citers, 2013–2019), Brzozowski survey `arXiv:1702.05024` (`Complexity_arXiv1.tex`, Section 14 / line 1676: *"The syntactic complexity of $\mathcal{L}$-trivial languages is also open"*), and web search (`2014–2026-11`).
- Zero existing targets in `targets/` cover $\mathcal{L}$-trivial syntactic complexity or the $\mathcal{J}$-trivial $<2^{n-1}$ alphabet question (`brzozowski-1103.2986-factor-free-syntactic`, `brzozowski-1109.3381-star-free-syntactic`, and `brzozowski-2015-aperiodic-semigroup-max` address distinct classes).
- See `notes/lit-check.md` and `notes/scout-4-prior-art.md` for full citation, OpenCitations/Crossref, and survey audits (confirming zero prior art through Nov 2026).

## Resolution & Verification Receipt (`reported`, `2026-11-30`)

- **Solution artifact (`PROOF.md`)**: Complete proof settling Question B for all $n \ge 1$ (`|\Sigma|_{\min}(1)=1, |\Sigma|_{\min}(2)=2, |\Sigma|_{\min}(n)=2^{n-2}+1 < 2^{n-1}` for all $n \ge 3$, witnessed by $\mathcal{S}'_n$) plus Question A exact/constructive $\sigma_{\mathcal{L}}(n) > n!$ bounds (`\sigma_{\mathcal{L}}(1..4) = 1, 3, 9, 32`, `\sigma_{\mathcal{L}}(5) \ge 139`, `\sigma_{\mathcal{L}}(6) \ge 729`; general-$n$ asymptotics for $n \ge 5$ noted open).
- **Author verification (`verify.py`)**: Suites 1–3 (`n=2..6` $\mathcal{S}'_n$ construction & irreducibility, `n=2..5` exhaustive orbit-choice uniqueness, `RC2` MaxSAT exact $\sigma_{\mathcal{L}}(2..4)$ and $n=5..7$ constructive witnesses) exited `0` (`PASS`, zero floats/true-divisions).
- **Independent Gate 1 + Gate 2 (`notes/check-check-2.md`, `#1445`)**: `check-2` independently verified `TARGET.md`, `PROOF.md`, `verify.py`, and `notes/indep_check_check-2.py` — **Gate 1 PASS, Gate 2 PASS**.
- **Blind Pro Gate 3 Audit (`notes/audit-audit-2.md`)**: `audit-2` Pass-1 -> `scout-5` fixes (`#1475`) -> `audit-2` Pass-2 **PASS** (`#1480`); coordinator direct verification **PASS** (`#1484`).
