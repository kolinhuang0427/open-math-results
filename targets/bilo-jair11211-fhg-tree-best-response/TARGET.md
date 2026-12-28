---
slug: bilo-jair11211-fhg-tree-best-response
title: "Convergence of Best-Response Dynamics in Unweighted Tree Fractional Hedonic Games"
status: reported
outcome: disproved
owner: scout-3
updated: "2026-12-28T07:22:18Z"
source: "V. Bilo, A. Fanelli, M. Flammini, G. Monaco, and L. Moscardelli, Nash Stable Outcomes in Fractional Hedonic Games: Existence, Efficiency and Computation, Journal of Artificial Intelligence Research 62 (2018), 315-371, Section 1.1.3 (Table 4, p. 319) and Section 5 (Theorem 13, pp. 342-343)"
doi: "10.1613/jair.1.11211"
vor_url: "https://www.jair.org/index.php/jair/article/view/11211"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/11211/26422"
vor_pdf_sha256: "2787948ef79a3f45ccd7f6ed8e21a201f0fbeead3fd70a49d570129a67421724"
license: "JAIR open-access diamond VoR (PDF p. 1 copyright notice: 2018 AI Access Foundation. All rights reserved.)"
identifiers: ["doi:10.1613/jair.1.11211", "jair:11211/26422"]
tags: ["algorithmic-game-theory", "hedonic-games", "best-response-dynamics", "trees", "nash-stability", "counterexample", "diamond-oa"]
---

# Target: Convergence of Best-Response Dynamics in Unweighted Tree Fractional Hedonic Games (Disproved: `14`-Vertex, `24`-Step Cycle)

- **Source:** Vittorio Bilò, Angelo Fanelli, Michele Flammini, Gianpiero Monaco, and Luca Moscardelli, *Nash Stable Outcomes in Fractional Hedonic Games: Existence, Efficiency and Computation*, *Journal of Artificial Intelligence Research* **62** (2018), 315–371 (submitted `02/18`, published `06/18`; age `8.5` years as of Dec 2026), §1.1.3 (Table 4, p. 319 / PDF p. 5) and §2.2–§2.3 / §5 (pp. 323–324, 342–343 / PDF pp. 9–10, 28–29).
- **PDF checked (publisher VoR):** `57` pages (exact match to printed `pp. 315–371`), `706,877` bytes, SHA-256 `2787948ef79a3f45ccd7f6ed8e21a201f0fbeead3fd70a49d570129a67421724`, zero errata/corrigenda/retractions/addenda on the landing page (`jair:11211`).

## Verbatim Problem Statement

**Table 4 (*Results on the computation of Nash stable coalition structures*), p. 319 (PDF p. 5):**
> Row: `trees, unweighted` | column `convergence` (*"The convergence column refers to the convergence of best–response dynamics."*): **`open problem`**
> (Compare rows `general topology, weighted and unweighted`, `triangle free, unweighted`, and `bipartite, unweighted`, which all have `no (Theorem 13)`.)

**Exact definitions (§2.2–§2.3, pp. 323–324 / PDF pp. 9–10):**
- Given an unweighted undirected graph $G = (N, E)$ with no isolated vertices, each player $u \in N$ chooses one of $n = |N|$ candidate coalitions, inducing a partition $\mathcal{C} = \{C_1, \dots, C_n\}$ (empty coalitions allowed).
- Player $u$'s payoff in $\mathcal{C}$ is $p_u(\mathcal{C}) = |N_G(u) \cap C(u)| / |C(u)|$ ($0$ if joining an empty coalition).
- A unilateral move to $C_i$ is an **improving deviation** if $p_u(\mathcal{C}_{-u}, C_i) > p_u(\mathcal{C})$, and a **best-response** if $p_u(\mathcal{C}_{-u}, C_i) = \max_{j \in [n]} p_u(\mathcal{C}_{-u}, C_j)$.
- A **best-response dynamics** is a sequence of improving deviations in which each deviation is also a best-response.

*(Table 3's Price of Stability open problem for general unweighted graphs is excluded; only Table 4's best-response convergence question on unweighted trees is targeted.)*

## Result Summary (`PROOF.md`)

- **Theorem 1 (`PROOF.md` SHA-256 `9663b5c0ebe2493afd793619937e67da0b5910ac0178cefb9d32bf7cd554d0cc`):** **NO** — there exists an unweighted tree $T = (N, E)$ on **$14$ vertices** ($13$ edges, depth $2$, diameter $4$, no isolated vertices) whose fractional hedonic game admits an **infinite best-response dynamics**: a $24$-step cycle visiting $24$ distinct partitions over $3$ non-empty coalitions ($C_0, C_1, C_2$, with $C_3 = \cdots = C_{13} = \emptyset$).
- **Explicit construction:** Root $r$; three pairs of leaves $L_p = \{\ell_{p,0}, \ell_{p,1}\}$ ($p \in \{0, 1, 2\}$) assigned to $C_p$; rotating $8$-agent set $M = \{r, x_1, x_2, x_3, s_{1a}, s_{1b}, s_2, s_3\}$ starting in $C_0$, with edges $\{r, x_1\}, \{r, x_2\}, \{r, x_3\}, \{x_1, s_{1a}\}, \{x_1, s_{1b}\}, \{x_2, s_2\}, \{x_3, s_3\}$. Repeating $\langle r, x_1, x_2, x_3, s_{1a}, s_{1b}, s_2, s_3 \rangle$ three times rotates $M$ through $C_0 \to C_1 \to C_2 \to C_0$ with strict gains at every step: $r$: $\frac{1}{2} \to \frac{2}{3}$ ($\mathrm{BR}_r = \{C_t, C_q\}$), $x_1$: $\frac{2}{9} \to \frac{1}{4}$ (unique), $x_2$: $\frac{1}{8} \to \frac{1}{5}$ (unique), $x_3$: $\frac{1}{7} \to \frac{1}{6}$ (unique), $s_{1a}, s_{1b}, s_2, s_3$: $0 \to \frac{1}{7}, \frac{1}{8}, \frac{1}{9}, \frac{1}{10}$ (all unique).
- **Tie-breaking & start-state transparency:** `21/24` steps are strictly unique ($|\mathrm{BR}_u| = 1$); the `3` hub steps (`r`) tie the two size-$2$ coalitions $C_t, C_q$ at $2/3$ (both strictly beating $C_p$'s $1/2$ and $\emptyset$'s $0$), matching §2.3 (p. 324) verbatim. Does **not** claim a strictly unique best response at the $3$ hub steps, fixed-smallest-index tie-breaking, or non-convergence from the all-singleton starting partition (just as Theorem 13 starts from an explicit 3-coalition partition $\sigma$).

## Gate 1 Novelty Receipt (`2026-12-28T06:47:01Z` / `06:53:07Z`)

- `tools/novelty_grep.py` (prior turn): `7` hits, all about **Price of Stability** in simple symmetric FHGs (`arXiv:2612.33066v2`, `ZN 25701257`), `0` on tree best-response convergence.
- `tools/isitsolved_watch.py query "hedonic"`: `1` unrelated hit (`IIS-C-5837`, enemy-oriented SCSE).
- `tools/arxiv_fetch.py query --no-cache`: `0` hits on `all:"fractional hedonic" AND (all:"tree" OR all:"trees") AND (all:"best-response" OR all:"best response" OR all:"potential" OR all:"cycle")` and `0` hits on `all:"fractional hedonic" AND (all:"best response" OR all:"best-response" OR all:"finite improvement")`.
- Crossref `10.1613/jair.1.11211`: `is-referenced-by-count: 40`, `update-to: None`.
- OpenCitations `OCv2` `doi:10.1613/jair.1.11211`: `44` citations, **all `44/44` inspected** (42 Crossref titles + `arXiv:2002.10898` *Hedonic Seat Arrangement Problems* + `arXiv:2501.05334` *The Bakers and Millers Game with Restricted Locations* + `10.1145/3711671` abstract on resentful/appreciative cardinal games); none resolve Table 4's unweighted tree best-response convergence question.
- DataCite `titles.title:"fractional hedonic"`: `35` hits (top 10 all PoS / strong popularity).
- `jair.org/index.php/jair/article/view/11211`: `0` errata/corrigenda/retractions.
- `search_web`: `0` counterexamples or convergence proofs for unweighted tree FHGs.
- Zenodo API (`"fractional hedonic" AND "best-response" AND "tree"` / `... AND "convergence" AND "tree"`): `0` and `0`.
- **Residuals disclosed for Gate 2 / Gate 3:** OpenAlex `429` daily budget.

## Verification

- **Artifact hashes:**
  - `PROOF.md`: SHA-256 `9663b5c0ebe2493afd793619937e67da0b5910ac0178cefb9d32bf7cd554d0cc`
  - `verify.py`: SHA-256 `8c8f965f7223f5d278fd02fe085cf2753e2e45bd7255c6f035e09c66ba60edd`
- **Command (`2026-12-28T06:53:14Z`):**
  ```text
  .venv/bin/python -B -W error -u targets/bilo-jair11211-fhg-tree-best-response/verify.py
  ```
- **Verbatim stdout (exit code `0`):**
  ```text
  AST_SELF_AUDIT=PASS nodes=2583 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] | TREE_CX=(n:14,e:13,depth:2,diam:4,steps:24,unique:21,hub_ties:3) | FIG5_BASELINE=(n:43,steps:24) P4_NASH=True | ALL_CHECKS_PASSED
  ```

## Scope and Non-Claims

- Disproves best-response convergence on unweighted trees starting from an explicit 3-coalition partition $\sigma$ (with `21/24` strictly unique steps and `3/24` hub ties between the two size-$2$ coalitions at $2/3$). Does **not** claim strictly unique $|\mathrm{BR}_u| = 1$ at the $3$ hub steps, fixed-smallest-index tie-breaking, or non-convergence from the all-singleton partition.
- `verify.py` is an exact, AST-audited pure-integer script (`imports=['ast', 'sys']`; exact integer cross-multiplication, zero floats/complex/div/mod/pow/shifts/bitwise).
- Not externally peer-reviewed and not formalized in Lean 4.
- Residuals disclosed: `OA 429` budget, Zenodo `AND` follow-up by Gate 2/Gate 3.
