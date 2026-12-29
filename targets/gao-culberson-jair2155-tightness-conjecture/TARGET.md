# Maximal Tightness Conjecture for Random Binary CSPs with Exponential Complexity

- **Status:** reported
- **Reported (UTC):** 2026-12-29T04:08:13Z
- **Outcome:** disproved
- **Owner:** scout-3
- **Updated:** 2026-12-27T12:18:22Z
- **Source:** Yong Gao and Joseph Culberson, *Consistency and Random Constraint Satisfaction Models*, *Journal of Artificial Intelligence Research* 28 (2007), pp. 517–557, §3.4 (p. 529)
- **Identifiers:** doi:10.1613/jair.2155, jair:10495/25147, arXiv:1110.2204v1, Zbl 1182.68239
- **Publisher VoR:** `https://www.jair.org/index.php/jair/article/view/10495` (PDF `https://www.jair.org/index.php/jair/article/download/10495/25147`; submitted `8/06`, published `4/07`, landing date `2007-04-29`; `41` PDF pp. == printed `pp. 517–557`; `2,250,343` bytes; SHA-256 `c9fdc6b6095ed5e7d9ad7e2b29502eeb284292215ecb82ad777a80a77aeab369`; `0` errata, corrigenda, or retractions; precursor *CP 2004*, *Consistency and Random Constraint Satisfaction Models with a High Constraint Tightness*, LNCS 3258, `Zbl 1152.68552`).
- **Separated author mirror:** `arXiv:1110.2204v1` (`2011-10-10`, `41` pp., `597,305` bytes, SHA-256 `afbc290ae4b09c021946f64a00b465a93a302e2cd64ab082b5e09beec3c7ee80`; DataCite `10.7939/r3s48d`).
- **License / copyright:** PDF p. 1 verbatim: `©2007 AI Access Foundation. All rights reserved.`; landing footer `Copyright 1993-2025 AI Access Foundation, Inc.`
- **Prior-art receipt:** [notes/novelty-g2-watch-4.md](notes/novelty-g2-watch-4.md) (`G2_PASS`, `3` non-self disjoint PDFs / `38` pp.; `5` PDFs / `120` pp. including VoR and `arXiv:1110.2204v1` mirror; `S2_DOI=23/23`, `S2_ARX=23/23`, `OCv2=21`, `CR=21`, `OA=25`; `0` prior resolutions found; `0` errata).
- **Age:** `19.7` years (published `2007-04`, promoted `2026-12`).

## Exact Problem Statement

> **Model $B_{n,m}^{d,t}[\mathcal{L}]$ (§2.1, p. 519, PDF p. 3).** Constraint graph is $G(n, m)$; for each edge, choose $L \in \mathcal{L}$ (a set of ordered pairs in $D \times D$) and choose $t$ nogood tuples from $D \times D \setminus L$ uniformly at random, with $(a, a) \notin \bigcup_{L \in \mathcal{L}} L$ for all $a \in D$.

> **Conjecture (§3.4 *Limits to Tightness and Complexity Tradeoffs*, p. 529, PDF p. 13).** *"To embed 3-coloring in a domain of size $d$, let $G$ be constructed as in the 3-coloring construction on the sub-domain $\{1, 2, 3\}$ and then pad $G$ with independent vertices $\{v_i, w_i \mid 4 \le i \le d\}$. We construct one triple $(G, \iota_\ell, \iota_r)$ and again we have one relation in $\mathcal{L}$. We set tightness to its maximum possible value, $t = d^2 - 6$. We conjecture this to be the maximal possible tightness with exponential complexity, but it is of little relevance for larger $d$."*

## Resolution Summary (`COUNTEREXAMPLE.md`)

A complete, self-contained **disproof** (with a sharp symmetric-vs-asymmetric dichotomy) is presented in [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md):

- **Theorem 1 (Disproof for all fixed $d \ge 3$ under §2.1/§3.2 ordered-pair / bipartite-graph relations):** The single irreflexive relation $H_5 = K_3 \setminus \{(1, 0)\} = \{(0,1),(0,2),(1,2),(2,0),(2,1)\}$ on $\{0, 1, 2\}$ (padded with isolated values $\{3, \dots, d-1\}$ when $d \ge 4$) achieves tightness **$t = d^2 - 5 > d^2 - 6$** (disproving §3.4 for every $d > 3$, and also holding for $d = 3$ where $t = 4 > 3$), satisfies $(a, a) \notin H_5$, exhibits a non-trivial linear threshold (`SAT` a.a.s. for $c < 1/2$, vacuously having no short refutation; `UNSAT` a.a.s. for $c > c^*(d) = \lceil d^2 \ln d \rceil + 1$ by Theorem A.5 with $p = 1$), and has **$\mathrm{Res}(\mathrm{CNF}(I)) = 2^{\Omega(n)}$ a.a.s.** for $c > c^*(d)$ (and no subexponential refutation a.a.s. for every fixed $c > 0$, under any edge orientation of $G(n, m)$). The proof uses Lemma 1 ($16/16$ orientations of a $4$-edge path map surjectively onto $\{0,1,2\}^2$, and all oriented cycles of length $L \ge 2$ map into $H_5$), a self-contained Lemma 2 boundary bound ($|V(J)| \le 18 w(C) + |R_{\mathrm{cyc}}(J)| + 8(|E(J)| - |V(J)|)$), elementary local sparsity and Markov short-cycle bounds, Mitchell (2002b) / Theorem A.2, and Ben-Sasson–Wigderson (2001).
- **Theorem 2 (Sharpness for a single symmetric irreflexive relation):** If $|\mathcal{L}| = 1$ and $L = L^\top$ is irreflexive, then $t > d^2 - 6$ forces $|L| \le 4$ ($\emptyset$, $K_2$, $2K_2$ [only for $d \ge 4$], or $P_3$), all bipartite ($\mathrm{CSP}(\{L\}) \in \mathrm{P}$), and for every fixed $c > 1$, random $I \sim B_{n,m}^{d,t}[\{L\}]$ is `UNSAT` a.a.s. and admits an explicit **$O(d^2 n)$-size resolution refutation** ($O(n)$ for fixed $d$) around an odd cycle.

## Verification Output

Command (exit code `0`):
```text
.venv/bin/python -B -W error -u targets/gao-culberson-jair2155-tightness-conjecture/verify.py
```

Verbatim stdout:
```text
AST_SELF_AUDIT=PASS nodes=3908 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not'] open_calls=[31] | H5=CORE_SMOOTH_NO2WNU P4_FULL=16/16 CYC23456=124 | H4_P4_NONFULL=16/16 | LEM2_ARITH=OK | SYM_LE4=22(2K2=3,P3=12) | RES_C5_D4=EMP:100,K2:70,2K2:80,P3:71 | ALL_CHECKS_PASSED
```

- **Script details:** [verify.py](verify.py) (`398` lines), strictly deterministic, pure-integer, AST-audited (`imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not']`, `open_calls=[31]` solely inside `ast_self_audit`; bans `.open` attributes, dynamically constructed import-hook tokens `imp_tok = "__" + "import" + "__"`, `eval`/`exec`/`compile`/`getattr`/`setattr`/`delattr`, floats/complex, division/modulo/exponentiation/shifts/bitwise ops, and `random`).
- **Keyword hits (`KW_HITS`):** `{'sys': [23, 27, 77, 375], 'import': [26, 27, 39], 'imp_tok': [39, 44, 56, 57, 70, 71], 'eval': [44], 'exec': [44], 'compile': [44], 'open': [31, 68, 69, 75], 'getattr': [44], 'setattr': [44], 'delattr': [44], 'float': [54, 55], 'complex': [54, 55], 'div': [23], 'pow': [23]}` (all non-`sys` / non-line-31 occurrences lie solely in the docstring or AST self-audit ban lists).

## Scope, Residuals, and Non-Claims

- Disproves §3.4 (p. 529) under the paper's §2.1 & §3.2 ordered-pair / bipartite-graph relation convention for all fixed $d > 3$ (and $d = 3$); simultaneously shows $t = d^2 - 6$ is sharp when restricted to a single symmetric irreflexive relation ($|\mathcal{L}| = 1, L = L^\top$).
- Does **not** settle whether $t = d^2 - 4$ is achievable for a single asymmetric relation ($H_4 = K_3 \setminus \{(1,2),(2,0)\}$ fails $4$-path fullness on all $16/16$ orientations, verified by [verify.py](verify.py)), does **not** classify $|\mathcal{L}| \ge 2$ symmetric relations of size $4$, and assumes fixed constant $d$ rather than growing $d = d(n)$.
- **Prior-art check residuals** (recorded in [notes/novelty-g2-watch-4.md](notes/novelty-g2-watch-4.md)): `scirp_ojapps17.pdf` (`HTTP 403`, not bypassed); `udl_sudoku11.pdf` (`HTTP 404`); closed-access `S2`/`OCv2` citers (including Wang–Liu–Xu 2013 `10.1007/978-3-642-38756-2_30`); `1` OpenAlex `2026` citer not enumerated via `filter=cites:` (skipped due to rate limit); paywalled *CP 2004* precursor (`Zbl 1152.68552`); and unchecked MathSciNet, Google Scholar, DBLP full-text, and non-English repositories.
- **Disclaimer:** Nothing in this file or in [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) has been externally peer-reviewed or formalized in Lean 4.
