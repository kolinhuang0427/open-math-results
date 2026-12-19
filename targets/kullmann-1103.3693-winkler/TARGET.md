---
source: "Oliver Kullmann, Constraint satisfaction problems in clausal form (arXiv:1103.3693v1, 2011-03-18; published as Fundamenta Informaticae 109(1):49–81 and 109(1):83–119, 2011, DOIs 10.3233/fi-2011-428 and 10.3233/fi-2011-429), Conjecture con:Winkler (L2966–2969)"
status: reported
owner: c-sc-4
updated: 2026-12-17T07:43:00Z
identifiers:
  - "con:Winkler"
  - "arXiv:1103.3693"
  - "1103.3693"
  - "10.3233/fi-2011-429"
  - "squashed cube conjecture"
  - "exact clause-set"
  - "matching lean"
  - "Kullmann"
  - "Winkler"
---

# Disproof of Kullmann's Generalized Squashed-Cube Conjecture (`con:Winkler`)

## Exact Statement (Primary Source)

From `tools/.arxiv_cache/eprint/1103.3693/main.tex` (`arXiv:1103.3693v1`, Oliver Kullmann, *"Constraint satisfaction problems in clausal form"*, 2011-03-18; also *Fundamenta Informaticae* 109(1), 2011, `10.3233/fi-2011-429`):

- **Conjecture `con:Winkler` (L2966–2969):**
  > `One of the early problems in the area of addressing graphs, the ``squashed cube conjecture'' solved by Peter Winkler (see Chapter 9 in \cite{LW1992b}), is generalised by the following conjecture (where a clause-set $F$ is called \emph{exact}, if its deficiency is maximal amongst all clause-sets with the same conflict matrix (or conflict multigraph)):`
  > `\begin{conj}\label{con:Winkler}`
  > `  Consider an exact clause-set $F$, whose conflict matrix is the distance matrix of some connected graph. Then $F$ is matching lean.`
  > `\end{conj}`
  > `What Winkler originally proved is equivalent to the statement that $\delta(F) \ge 1$ holds under these assumptions (for non-empty $F$).`

- **Definitions in `1103.3693/main.tex`:**
  - *Generalised clause-set* (L945): variables $v$ with finite non-empty domains $D_v$; literals $(v, \varepsilon)$ meaning $v \neq \varepsilon$ ($\varepsilon \in D_v$); clauses are finite sets of literals with distinct underlying variables; two clauses clash on $v$ iff they contain $(v, \varepsilon)$ and $(v, \varepsilon')$ with $\varepsilon \neq \varepsilon'$. (Boolean variables have $D_v = \{0, 1\}$.)
  - *Weighted number of variables and deficiency* (L1541, L1565): $\mathrm{rd}(F) := \sum_{v \in \mathrm{var}(F)} (|D_v| - 1)$ and $\delta(F) := c(F) - \mathrm{rd}(F)$ (reducing to $c(F) - n(F)$ in the Boolean case).
  - *Conflict matrix* (L2775): $\mathrm{CM}(F)$ is the $c(F) \times c(F)$ matrix whose $(i, j)$ entry is the number of clashes between clauses $i$ and $j$ (the adjacency matrix of the conflict multigraph $\mathrm{cmg}(F)$).
  - *Matching lean* (`lem:charakschlank`, L1742): $F$ is matching lean iff for every strict sub-(multi-)clause-set $F' \lneq F$, $\delta(F') < \delta(F)$.

## Resolution Summary

**FALSE.** On the connected $5$-vertex graph $G = K_{2,3}$, the $5$-clause, $4$-variable Boolean clause-set
$$F = \bigl\{\{x_1, x_2\},\; \{\bar{x}_1, \bar{x}_2\},\; \{x_1, \bar{x}_2\},\; \{\bar{x}_1, x_2, x_3, x_4\},\; \{\bar{x}_1, x_2, \bar{x}_3, \bar{x}_4\}\bigr\}$$
has conflict matrix equal to the distance matrix $D(K_{2,3})$, is **exact** over **all generalised multi-clause-sets** ($\delta_{\max}(D(K_{2,3})) = 5 - 4 = 1$, proved both by hand and exhaustively over all domain partitions with $\mathrm{rd} \le 3$), and is **not matching lean** because the strict subset $F' = \{\{x_1, x_2\}, \{\bar{x}_1, \bar{x}_2\}, \{x_1, \bar{x}_2\}\} \subsetneq F$ satisfies $\delta(F') = 3 - 2 = 1 = \delta(F)$ (equivalently, $\langle x_3 \mapsto 1, x_4 \mapsto 0 \rangle$ is a nontrivial matching autarky for $F$). See [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md) and [`verify.py`](verify.py).

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-12-17T07:18:40Z`
- **Local repo (`targets/`, `RESULTS.md`):** `0` targets cover `con:Winkler` or `arXiv:1103.3693`.
- **`tools/novelty_grep.py`:** No matches for `con:Winkler` across `946` files (including the `cslib-frontier` `22,278`-path snapshot). Direct grep of `watch/snapshots/discovered/repos/cslib-community__cslib-frontier.json` for `winkler|squash|conflictmatrix|matching.?lean|deficiency` returned only unrelated matching/subcube-partition files.
- **`tools/isitsolved_watch.py query`:** `"con:Winkler"` and `"Winkler"` returned only `IIS-C-2445` (random-cluster model negative correlation, unrelated). `"1103.3693"` returned `counts={}`.
- **GitHub code search (`gh search code`):** `"con:Winkler"` returned only `EcoLexicon:winkler_method` (unrelated). `"1103.3693"` returned `plasma-ai/erdos`'s summary card of `1103.3693` (cataloging Lemmas/Theorems only, verified verbatim from GitHub raw) and `rainwangphy/aftd`'s helper Lean formalization of Lemma 2.5.4 / Corollary 2.5.6 (explicitly noting *"no advance is claimed"*).
- **arXiv / OpenCitations / Crossref:**
  - `arXiv:1103.3693` latest version is still `v1` (`2011-03-18`).
  - `OC doi:10.48550/arXiv.1103.3693`: `[]` (`0` citers).
  - `OC doi:10.3233/fi-2011-428` (*FI* 2011 Part I): `8` citers, all titles retrieved via Crossref (minimal unsatisfiability, maximal autarkies, DP reductions, low-occurrence variables, van der Waerden numbers, `2014` hardness measures, Abbasizanjani thesis) — none addressing `con:Winkler`.
  - `OC doi:10.3233/fi-2011-429` (*FI* 2011 Part II): `12` citers, `10` DOI titles retrieved via Crossref (MUS-based inconsistency measures, minimal equivalent subformulas, QMaxSAT, DP reductions, van der Waerden, etc.; `1` HTTP 429 was `10.1007/978-3-642-31612-8_21`, already resolved above as DP reductions; `1` without DOI) — none addressing `con:Winkler`.
- **Web search (`google_search`):** Queries `"exact clause-set" "distance matrix" "matching lean"`, `"Kullmann" "Winkler" "matching lean"`, `"1103.3693" "Winkler" OR "squashed cube" "matching lean"`, `"squashed cube" "matching lean" OR "deficiency" "Kullmann"` returned only `arXiv:1103.3693` and its `2008` ECCC draft (`TR07-055`).
- **Not covered:** Paywalled *Fundamenta Informaticae* 109(1) PDF (verified verbatim against `arXiv:1103.3693v1` LaTeX), OpenAlex/S2 (rate-limited/budget exhausted), and unindexed preprints.
