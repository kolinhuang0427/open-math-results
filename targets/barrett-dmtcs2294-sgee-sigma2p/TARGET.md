---
title: "SGEE for general Boolean Sequential Dynamical Systems is Sigma_2^p-complete (even on planar treewidth-2 graphs)"
source: "Christopher L. Barrett, Harry B. Hunt III, Madhav V. Marathe, S. S. Ravi, Daniel J. Rosenkrantz, Richard E. Stearns, and Predrag T. Tosic, Gardens of Eden and Fixed Points in Sequential Dynamical Systems, Discrete Math. Theor. Comput. Sci. proc. AA (DM-CCG, 2001), 95-110, Section 4 (p. 103) and Section 6 (p. 107)"
identifiers: ["doi:10.46298/dmtcs.2294", "dmtcs:2294", "hal:hal-01182974"]
vor_url: "https://dmtcs.episciences.org/2294"
vor_pdf_url: "https://dmtcs.episciences.org/2294/pdf"
vor_pdf_sha256: "02fe89a7b8dfdf1c6fc68c8e5f8771e9bde7fe5165813df5f8d69a2899af01b5"
license: "Diamond open access (Discrete Mathematics & Theoretical Computer Science; CC-BY)"
status: reported
outcome: proved
owner: scout-4
updated: "2026-12-26T20:45:31Z"
---

# Barrett et al. (2001), §4 & §6 Open Problem: Complexity of Strong Garden of Eden Existence (`SGEE`)

**Problem source:** C. L. Barrett, H. B. Hunt III, M. V. Marathe, S. S. Ravi, D. J. Rosenkrantz, R. E. Stearns, and P. T. Tosic, *Gardens of Eden and Fixed Points in Sequential Dynamical Systems*, *Discrete Mathematics & Theoretical Computer Science* **proc. AA (DM-CCG)** (2001), 95–110 (`doi:10.46298/dmtcs.2294`, `hal:hal-01182974` v1, received Feb 4, 2001, accepted May 4, 2001; **25.6 years** old; canonical VoR PDF `138,367` bytes, `16` pp. matching printed `pp. 95–110`, SHA-256 `02fe89a7b8dfdf1c6fc68c8e5f8771e9bde7fe5165813df5f8d69a2899af01b5`, zero errata on Episciences).

## Definitions (§2 pp. 97–98, §3 p. 100, §4 pp. 102–103)

A Boolean *Sequential Dynamical System (SDS)* $S = (G, F, \pi)$ consists of a finite simple undirected graph $G = (V, E)$, local Boolean transition functions $F = \{f_v : v \in V\}$ where $f_v$ takes the current states of $v$ and its neighbors $N(v)$ (in §2, $f_v$ is symmetric; p. 98 relaxes symmetry to arbitrary Boolean functions, and §4 p. 102 specifies arbitrary Boolean functions as Boolean formulas; §3 p. 100 assumes each $f_v$ is polynomial-time evaluable), and a permutation $\pi$ of $V$. One global transition $F_S(C')$ updates the vertices sequentially in order $\pi$ using current neighbor states. A configuration $C \in \{0, 1\}^V$ is a *Garden of Eden (GE)* if no $C'$ satisfies $F_S(C') = C$, and a *Strong Garden of Eden (SGE)* if $C$ is a GE under every permutation $\pi$ of $V$.

## Verbatim Open Problem (§4, p. 103; also noted in §6, p. 107)

> Let a configuration $C$ of an SDS be called a Strong Garden of Eden (SGE) configuration if it is a Garden of Eden configuration under every node permutation. Analogous to the GARDEN OF EDEN EXISTENCE problem, the following problem (called the STRONG GARDEN OF EDEN EXISTENCE problem, abbreviated as SGEE) can be formulated: Given the underlying graph $G(V, E)$ and the set $F$ of local transition functions of an SDS $S$, determine whether $S$ has an SGE configuration. A characterization of hardness of determining the existence of an SGE configuration is open.

*(Section 6, p. 107 also notes: "Characterizing SDSs with strong GE configurations is also open.")*

## Result Summary

**Exact complexity for general Boolean SDSs (functions given as Boolean formulas/circuits): $\Sigma_2^p$-complete**, remaining $\Sigma_2^p$-complete even when the underlying graph $G$ is planar, 2-degenerate, series-parallel, of treewidth at most $2$, and with vertex cover size $2$. Full proof in `PROOF.md`:

- **$\Sigma_2^p$-membership:** $C$ is an SGE iff $\forall \pi \in S_V \, \forall C' \in \{0, 1\}^V : F_{(G, F, \pi)}(C') \neq C$; verifying $F_{(G, F, \pi)}(C') \neq C$ evaluates each $f_v$ once in polynomial time.
- **$\Sigma_2^p$-hardness (logspace reduction from $\Sigma_2\text{-QBF}$):** Given $\exists x_1 \dots \exists x_a \, \forall y_1 \dots \forall y_b \, \varphi(X, Y)$ (padding with one unused $y_1$ if $b = 0$) and setting $\psi := \neg \varphi$, define $G$ on $V = X \cup Y \cup \{c, d\}$ with edges $\{d, x_i\}$, $\{d, y_j\}$, $\{c, y_j\}$, and $\{c, d\}$, and local formulas:
  - $f_{x_i}(s) = s_{x_i}$ ($1 \le i \le a$),
  - $f_c(s) = \neg s_c$,
  - $f_d(s) = \neg s_d \wedge \bigl(\psi(s_X, s_Y) \vee (s_c \wedge \bigvee_{j=1}^b s_{y_j})\bigr)$,
  - $f_{y_j}(s) = s_{y_j} \wedge (s_c \leftrightarrow s_d)$ ($1 \le j \le b$).
- **Exact SGE characterization:** Every configuration outside $\{(\alpha, c=1, d=1, Y=0^b) : \alpha \in \{0, 1\}^a\}$ has an explicit predecessor (Cases 1–3). For $C = (\alpha, c=1, d=1, Y=0^b)$, if $\psi(\alpha, \beta) = 1$ then starting at $C' = (\alpha, 0, 0, \beta)$ with order $(d, Y, c, X)$ produces $C$; conversely, if $\forall \beta \, \psi(\alpha, \beta) = 0$, any predecessor forces $C'(c) = C'(d) = 0$ and $\pi^{-1}(c) < \pi^{-1}(d) < \pi^{-1}(y_{j^*})$ with $C'(y_{j^*}) = 1$, causing $y_{j^*}$ to evaluate to $1 \wedge (1 \leftrightarrow 1) = 1 \neq 0$.

## Verification

- Command: `.venv/bin/python -B -W error -u targets/barrett-dmtcs2294-sgee-sigma2p/verify.py` (exit `0`, AST nodes `2268`, zero imports, zero floats, pure integer `Add`/`Sub`/`Mult`).
- Verbatim stdout:
  ```text
  EXHAUSTIVE_SMALL_OK a0b1=4/1 a1b1=16/7
  EXHAUSTIVE_A1B2_OK tables=12 yes=7
  WITNESS_CASES_OK checks=748
  LOCALITY_OK a2b3_edges=9
  ALL_CHECKS_PASSED
  ```

## Scope and Non-Claims

- Internal proof and exact finite verification only; this work is **not externally peer-reviewed and not formalized in Lean 4**.
- It establishes exact **$\Sigma_2^p$-completeness of `SGEE` for general Boolean SDSs** whose local transition functions are encoded as Boolean formulas (or Boolean circuits), as permitted in §2 (p. 98), §3 (p. 100), and §4 (p. 102) of Barrett et al. (2001), even on planar 2-degenerate treewidth-2 graphs with vertex cover size $2$.
- It does **not** settle the complexity of `SGEE` when local transition functions are restricted to **symmetric** Boolean functions (given as tables of size $\delta_v + 2$, the baseline model of §2 p. 97), nor when restricted to fixed small function classes such as monotone or threshold symmetric functions, nor does it settle the infinite-domain GE characterization problem mentioned on pp. 102 and 107.
- The finite checks in `verify.py` exhaustively verify all $(C, \pi, C')$ triples for small $(a, b)$ and confirm explicit Case 1–4 witnesses for larger $(a, b)$; they do not replace the general proof in `PROOF.md`.
