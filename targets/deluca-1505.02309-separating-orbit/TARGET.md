---
source: "arXiv:1505.02309v1 (§5, L539–540) / European Journal of Combinatorics 52:59–73, 2016 (doi:10.1016/j.ejc.2015.08.007, OA:W2159630352)"
status: reported
reported_utc: 2026-12-29T12:58:41Z
owner: scout-3
updated: 2026-12-29T12:58:41Z
identifiers:
  - "arXiv:1505.02309"
  - "doi:10.1016/j.ejc.2015.08.007"
  - "openalex:W2159630352"
---

# de Luca–Zamboni (2015/2016): Disproof of Finite Exceptional Set Question in Shift-Orbit Closures of Uniformly Recurrent Words

- **Age:** 11.6 years (`arXiv:1505.02309v1`, May 2015; *EJC* **52**:59–73, Feb 2016)
- **Domain:** `math.CO` / `cs.FL` / `cs.DM` (Combinatorics on Words & Symbolic Dynamics)

## Exact Primary Statement (verbatim)

From `arXiv:1505.02309v1` (Section 5, "A coloring problem", lines 539–540):

> `\begin{question} Let $x\in \A^\omega$ be uniformly recurrent. Given a finite coloring $\varphi:\A^+\rightarrow C$ does there exist a finite (possibly empty) set $\mathcal{A}\subset \Omega(x)$ such that for each $y\in \Omega(x)$ we have that $y$ admits a $\varphi$-monochromatic factorization if and only if $y\notin \mathcal{A}?$ \end{question}`

Verbatim definitions from `1505.02309v1` (§2 L195–196, L215–219; §5 L452):
- $\mathbb{A}$ is a finite nonempty alphabet; $\mathbb{A}^+ = \mathbb{A}^* \setminus \{\varepsilon\}$.
- $x \in \mathbb{A}^\omega$ is *uniformly recurrent* if for every factor $u \in \mathrm{Fact}^+(x)$ there exists $k \ge 1$ such that every factor of $x$ of length $k$ contains an occurrence of $u$.
- $\Omega(x) = \{y \in \mathbb{A}^\omega \mid \mathrm{Fact}(y) \subseteq \mathrm{Fact}(x)\}$ is the shift orbit closure of $x$.
- Given a finite coloring $\varphi : \mathbb{A}^+ \to C$, a word $y \in \mathbb{A}^\omega$ admits a *$\varphi$-monochromatic factorization* if there exist $c \in C$ and nonempty words $V_0, V_1, V_2, \dots \in \mathbb{A}^+$ such that $y = V_0 V_1 V_2 \cdots$ and $\varphi(V_i) = c$ for all $i \ge 0$.

## Gate 1 Novelty Receipt (`2026-12-22T18:30Z`–`18:36Z`)

- `targets/`: no duplicate for `1505.02309`, `deluca`, `zamboni`, `wojcik`.
- `tools/isitsolved_watch.py query --no-fail`: `"1505.02309"` (`{}`), `"Zamboni"` (`{}`), `"de Luca"` (unrelated Lucas numbers), `"prefixal factorization"` (unrelated prefix/factor hits), `"monochromatic factorization"` (unrelated Ramsey/subset-sum hits).
- `tools/novelty_grep.py`: `0` lines across `424` files for `"1505.02309"`, `"Zamboni"`, `"prefixal"`.
- `OpenAlex` single-work: `W2159630352` (*On prefixal factorizations of words*, *EJC* **52**:59–73, Feb 2016, `doi:10.1016/j.ejc.2015.08.007`, `c=7`: `2015:1, 2016:3, 2018:2, 2019:1`, zero citations since 2019). Related works inspected: `1608.03519` / *Mathematika* 2018 (`doi:10.1112/s0025579317000377`, Wojcik & Zamboni — proves every non-periodic word admits a separating 2-coloring, settling Conjecture `concol`, does not address L539–540), `2021` prefix normal words, `1510.08114`.
- `Semantic Scholar` citations of `10.1016/j.ejc.2015.08.007`: `5` hits (`2016` Wojcik–Zamboni *Monochromatic factorisations of words and periodicity*, `2016` Bernardino–Silva–Pacheco *Coloring factors of substitutive infinite words*, `2016` *On Christoffel and standard words and their derivatives*, `2015` *On some variations of coloring problems of infinite words*, `2013` *A coloring problem for infinite words*). None addresses Question L539–540.
- `arXiv` query `all:"prefixal factorization" OR all:"1505.02309"`: `3` hits (`1908.11095v1` Sturmian substitutions closed under derivation, `1703.07673v3` physics FP, `1505.02309v1` self).
- `Crossref`: verified `10.1016/j.ejc.2015.08.007` (*European Journal of Combinatorics* **52**:59–73, Feb 2016, `cites=4`).
- `DataCite`: `0` (by DOI; `1505.02309` timed out). `Zenodo`: `"prefixal factorization"` `0`, `"1505.02309"` `0`. `HAL`: `1` (self only). `Figshare`: `0`. `GitHub`: `issues=0`, `repos=3` unrelated. `HexagonMath`: `0` for `"prefixal factorization"`, `"1505.02309"`, `"monochromatic factorization"`; `"Zamboni"` `1` unrelated (`2612.00462` morphic cost zero). `search_web`: `0` hits answering Question L539–540.
- Disclosed rate limits / residuals: `OpenAlex filter=cites:` `429` (`~2026-12-23T04:40Z`), `S2` `429` on subsequent query, `DataCite` read timeout on `1505.02309`.

## Settlement Summary

- **Answer: NO (DISPROVED)** — both on $\mathbb{A} = \{0, 1\}^2$ with a **2-coloring** ($\varphi : \mathbb{A}^+ \to \{0, 1\}$, **Theorem 1**) and on the binary alphabet $\mathbb{A} = \{0, 1\}$ with a **10-coloring** ($\psi : \{0, 1\}^+ \to C$, $|C| = 10$, **Theorem 2**).
- **Construction:** Take $x_1 = s^-_{\alpha, 0}$ and $x_2 = s^-_{\beta, 0}$ with $\alpha = \sqrt{2} - 1$, $\beta = \sqrt{3} - 1$, and $x = (x_1, x_2) \in (\{0, 1\}^2)^\omega$. By $\mathbb{Q}$-independence of $\{1, \alpha, \beta\}$ and Kronecker's theorem, $x$ is uniformly recurrent and $\{x_1\} \times \{s^-_{\beta, \theta} : \theta \in [0, 1)\} \subseteq \Omega(x)$ is an uncountable family of distinct words. Pulling back the self-contained Wojcik–Zamboni separating 2-coloring $\varphi_1$ of $x_1$ (`1608.03519v3`, reproduced in full) via $\varphi(U) = \varphi_1(\pi_1(U))$ leaves all uncountably many $(x_1, s^-_{\beta, \theta}) \in \Omega(x)$ without any $\varphi$-monochromatic factorization, while all $(y_1, y_2) \in \Omega(x)$ with $(y_1)_0 = 1$ do admit a color-$1$ factorization (and both colors occur on $\mathrm{Fact}^+(x)$). Encoding via the self-synchronizing 5-bit code $C = \{11000, 11001, 11010, 11011\}$ lifts the counterexample verbatim to $\mathbb{A} = \{0, 1\}$ with 10 colors (all 10 occurring on $\mathrm{Fact}^+(x')$).
- **Verification:** `verify.py` (stdlib-only, zero-float, AST-clean, exact integer arithmetic).
