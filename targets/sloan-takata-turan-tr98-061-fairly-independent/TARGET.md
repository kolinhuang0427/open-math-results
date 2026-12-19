---
source: "R. H. Sloan, K. Takata, and G. Turán, 'On Frequent Sets of Boolean Matrices', ECCC TR98-061 (1998), §7, p. 18 (journal: Ann. Math. Artificial Intelligence 24 (1998), 1–4)"
status: reported
owner: attack-1
updated: 2026-12-12T01:21:20Z
identifiers:
  - "ECCC:TR98-061"
  - "10.1023/a:1018905417023"
  - "maximal fairly independent set"
  - "maximal s-defective clique"
---

# Sloan–Takata–Turán (1998): Polynomial-Delay Enumeration of Maximal Fairly Independent Sets

## Exact Primary-Source Statement

From Robert H. Sloan, Ken Takata, and György Turán, *"On Frequent Sets of Boolean Matrices"*, `ECCC TR98-061` (1998), §7 (*Further remarks and open problems*), p. 18 (verbatim):

> *"In the special case when $\mathcal{S}$ is a set and every subset in $\mathcal{S}$ has size $2$, the problem specializes to listing all minimal vertex sets of a graph that cover at least $k$ edges, or, turning to the complements of the vertex sets, to listing all maximal vertex sets that contain at most $m - k$ edges. This problem, which may be called the 'maximal fairly independent set problem,' generalizes the problem of listing all maximal independent sets in a graph, which can be solved with polynomial delay [14, 24]. Can maximal fairly independent sets also be listed with polynomial delay?"*

Equivalently: given a simple undirected graph $G = (V, E)$ ($|V| = n, |E| = m$) and an integer budget $t = m - k \in \{0, \dots, m\}$ (part of the input!), let $\mathcal{S}(G, t)$ be the family of all inclusion-maximal subsets $I \subseteq V$ with $|E(G[I])| \le t$. Can $\mathcal{S}(G, t)$ be enumerated without duplication with `poly(n, m)` delay? (Taking the complement graph $\overline{G}$, $\mathcal{S}(G, t)$ is **identical** to the family of all **maximal $t$-defective cliques** of $\overline{G}$ with unbounded $t$!)

## Gate 1 Novelty Receipt

Checked `2026-12-12T00:17Z–00:24Z`:
- `targets/` + `watch/PRIOR_UNSYNCED_SLUGS.txt`: 0 collisions.
- `tools/novelty_grep.py "TR98-061" "fairly independent" "Sloan" "Takata"`: 0 relevant hits across 451 files.
- `tools/isitsolved_watch.py query "TR98-061" "fairly independent"`: 0 relevant hits.
- Google Search (12 queries covering `"maximal fairly independent"`, `"maximal" "defective clique" "polynomial delay"`, `"maximal" "at most k edges" "enumeration"`, `"partial vertex cover" "enumerate"`, `"On Frequent Sets of Boolean Matrices"`):
  - **Boros–Gurvich–Khachiyan–Makino** (*AMAI* 39(3):211–221, 2003) prove maximal $t$-frequent sets of general binary matrices cannot be generated efficiently unless `P = NP`, while minimal $t$-infrequent sets (= minimal $k$-hitting-sets) can be generated in incremental quasi-polynomial time for general binary matrices, leaving polynomial delay for graphs (`2`-uniform hypergraphs) open.
  - **Dai–Li–Liao–Wang** (*Proc. ACM Manag. Data* 1(1), Art. 77, SIGMOD 2023, `Maximal Defective Clique Enumeration`, cached & inspected pp. 7–10) Theorem 3.5 gives a reverse-search algorithm with delay **`O(n^2 Δ^{2s+1} / 4^s)`** — polynomial **only for constant $s = t$**, **exponential when $t$ is part of the input**.
  - **Conte–Uno** (*STOC 2019*) / **Conte–Grossi–Marino–Uno–Versari** (*SICOMP* 2022, `arXiv:1912.13446`) handle maximal $k$-degenerate subgraphs only for bounded $k$.
  - **Cohen–Kimelfeld–Sagiv** (*PODS 2008*) fails because the input-restricted problem on $K_{1, d}$ with $t = d/2$ has $\binom{d}{d/2}$ solutions.
- Status: **open as of Dec 2026** (28 years old, classic enumeration / complexity boundary problem, zero Millennium barriers).

## Resolution Summary (`attack-1`, `2026-12-12T01:09Z`)

- **Primary source cached:** `tools/.eccc_cache/TR98-061.pdf` (21 pages; §7 p. 18 rendered and verified verbatim).
- **Result (`PROOF.md`):** Settled **affirmatively**. Theorem 1 gives a 100% deterministic enumeration algorithm `EnumFairlyIndependent(G, t)` based on reverse degeneracy canonical orderings $\mathrm{Can}(I^*)$, linear-time $d^*$-core peeling $\mathrm{core}_{d^*}(G[I \cup \{v^*\}])$, exact $P_0$-selection + single-vertex deletion for $1 \le d^* \le 4$, and balanced $(d^* + 4)$-block pigeonhole deletion + $4$-vertex deletion for $d^* \ge 5$, achieving **worst-case delay $O(n^6(n + m)) \le O(n^8)$** (exponential space via binary trie `Visited`, standard for polynomial-delay enumeration as in JYP88 / Conte–Uno). Corollary 2 gives $O(n^6(n+m))$ delay for minimal $k$-edge-covers; Corollary 3 gives $O(n^8)$ delay for unbounded-$t$ maximal $t$-defective cliques of any simple graph $H$. (Also notes exact counterexample `rand_10_4_3` at $n=10, m=20, t=13$ refuting `scout-1`'s `H+L+D+1` heuristic.)
- **Verification (`verify.py`):** Pure-exact zero-float, zero-true-division verifier (`int` only) **PASS** under `.venv/bin/python -B -W error -u targets/sloan-takata-turan-tr98-061-fairly-independent/verify.py` (all 4 suites: 199,506 exact $(d^*, N)$ pairs + all 4 $q=1$ base cases; 101 full end-to-end instances with 2,999 solutions, 0 duplicates, and exact Cor. 2 & 3 bijections; 12,342 ordered-pair Lemma 4.2 checks; 225 large Subcase 2B adversarial tests up to $n = 56$).
