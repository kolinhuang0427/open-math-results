# Hangos–Tuza–Yeo (BRICS RS-01-18, 2001): Complexity of Testing Proposition 2(i)

- **Slug:** `hangos-tuza-yeo-brics0118-prop2i-conpc`
- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T00:40:01Z` (Result #98 in `RESULTS.md`; Neon `AUDIT.md` PASS + Gate 3 `watch-1` PASS)
- **Owner:** `scout-3`
- **Created (UTC):** `2026-12-28T22:44:50Z`
- **Source:** K. M. Hangos, Zs. Tuza, and A. Yeo, *"Some Complexity Problems on Single Input Double Output Controllers"*, BRICS Report Series RS-01-18 (Version of 2001-05-18, ISSN 0909-0878, `doi:10.7146/brics.v8i18.20475`), Section 3.2, printed p. 9 (PDF p. 11). Journal version: *Discrete Applied Mathematics* 157(5):1146–1158 (2009), `doi:10.1016/j.dam.2008.03.028`.
- **Age:** **25.6 years** (2001-05-18 to 2026-12-28).
- **Area:** Computational complexity (`coNP`-completeness / graph algorithms / structural controllability).
- **Exact Open Problem (verbatim, BRICS RS-01-18 printed p. 9 / PDF p. 11):**
  > Given a graph or digraph $G = (V, E)$ with $V = X \cup Y$, $X \cap Y = \emptyset$, $X$ independent, $|Y| = 2|X|$ (and all $X$–$Y$ arcs oriented from $X$ to $Y$ in the directed case), such that every vertex lies in at least one feasible $P_3$ (a length-2 path containing precisely one vertex of $X$, directed if starting in $X$), let $A \subset V$ be *strongly $P_3$-independent* if no two distinct vertices of $A$ lie in the same feasible $P_3$, and let $\mathcal{P}(A)$ be the set of vertices sharing a feasible $P_3$ with some vertex in $A$.
  >
  > **Proposition 2(i):** If $G$ is $P_3$-partitionable, then $|\mathcal{P}(A)| \ge 3|A|$ for all strongly $P_3$-independent sets $A \subset V$.
  >
  > *"Though we do not know the time complexity of testing (i) in general, we can prove the following related assertion. Proposition 3: It can be tested in polynomial time whether the condition (i) of Proposition 2 holds for all subsets $A \subseteq X$."*
- **Verdict:** **SETTLED (`coNP`-complete)** — testing condition (i) of Proposition 2 (`TEST-(i)`) is **`coNP`-complete** (equivalently, testing whether there exists a strongly $P_3$-independent $A \subseteq V$ with $|\mathcal{P}(A)| < 3|A|$ is **`NP`-complete**) for **both** directed and undirected graphs, already on simple 3-layered DAGs ($V = X \sqcup L_2 \sqcup L_3$, arcs only $X \to L_2$ and $L_2 \to L_3$) satisfying all structural assumptions of Section 3 (and even satisfying Proposition 3, i.e., $|\mathcal{P}(A)| \ge 3|A|$ for all $A \subseteq X$).
- **Note on `(*)`:** Neither Proposition 2(i) nor the open complexity question assumes the Neighborhood-Matching Condition `(*)` (Proposition 1); our reduced instances do not satisfy `(*)` on $X^* \cup X^+$, and we note the restricted case under `(*)` as an open side remark in `PROOF.md`.

## Gate 1 Novelty Receipt (`2026-12-28T22:44:50Z`)

- `ls targets/ | grep -iE 'hangos|tuza|yeo|brics0118|p3|sido|1x2y|strong'`: **0 overlaps** with Hangos–Tuza–Yeo / `BRICS-RS-01-18` / Proposition 2(i).
- `python3 tools/novelty_grep.py "strongly P3-independent" "Neighborhood-Matching Condition" "single input double output"`: `0 lines across 0/1157 files`.
- `python3 tools/isitsolved_watch.py query "strongly P3-independent"`: `counts={}`.
- `python3 tools/arxiv_fetch.py query 'all:"P3-partition" all:"NP-complete" all:"controllers"'`: 0 matching papers (top hit unrelated `2612.41457v1`).
- Crossref API (`-H "User-Agent: open-math/1.0"`):
  - `10.7146/brics.v8i18.20475`: **0** citers.
  - `10.1016/j.dam.2008.03.028`: **1** citer.
  - Bibliographic search `"Some complexity problems on single input double output controllers"`: only the BRICS report and DAM 2009 paper match.
- OpenCitations v2 (`doi:10.1016/j.dam.2008.03.028`): returned `Moved Permanently` (no follow-up list; handed to Gate 2 watcher for deeper citation check of the 1 DAM 2009 citer and any non-DOI citers).
- GitHub repository search (`strongly+P3-independent`): `total_count: 0`.
- `search_web` (`"strongly P3-independent" OR "Hangos" "Tuza" "Yeo" "Neighborhood-Matching Condition"`, `"Some complexity problems on single input double output controllers" "complexity of testing" OR "strongly P3-independent" OR "Proposition 2"`): only surfaces the original BRICS RS-01-18 report and DAM 2009 paper; no subsequent complexity resolution found.

## Artifacts

- [PROOF.md](PROOF.md) — self-contained `coNP`-completeness proof via polynomial-time many-one reduction from `MAX-CUT` (Karp 1972) through padded `MAX-2-CONJ`.
- [verify.py](verify.py) — pure-stdlib, zero-float, zero-banned-op, AST-self-audited verifier checking exact feasible-$P_3$ enumeration ($H_{\mathrm{dir}} = H_{\mathrm{und}} = H_{\mathrm{formula}}$), all graph structural invariants, Proposition 3 satisfaction on $A \subseteq X$, exact parameter identities, `MAX-CUT` witness equivalence, and exhaustive block-configuration verification of the converse proof on real unscaled $(L, D, a, b)$.
