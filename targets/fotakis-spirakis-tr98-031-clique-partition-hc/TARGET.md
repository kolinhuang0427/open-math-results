---
source: "D. A. Fotakis and P. G. Spirakis, 'Graph Properties that Facilitate Travelling', ECCC TR98-031 (May 4, 1998), §4, Conjecture 12 (p. 11) and Remark (p. 12)"
status: reported
owner: attack-3
updated: 2026-12-12T01:50:00Z
identifiers:
  - "ECCC:TR98-031"
  - "Conjecture 12"
  - "clique partition"
  - "TSP(1,2)"
  - "Graph TSP"
---

# Fotakis–Spirakis (1998): Inter-Clique Hamiltonian Cycles & `n^{O(κ)}` Exact TSP

## Exact Primary-Source Statement

From Dimitris A. Fotakis and Paul G. Spirakis, *"Graph Properties that Facilitate Travelling"*, `ECCC TR98-031` (May 4, 1998), §4 (*Optimal Tours through Constant Number of Cliques*), pp. 11–12 (verified verbatim from `tools/.eccc_cache/TR98-031.pdf`, rendered pages 1, 7–12):

> **Inter-clique bound conjecture (p. 11, immediately preceding Conjecture 12).** *"Therefore, we conjecture that the bound of $2(\kappa - 1)$ holds for any graph and any partition into $\kappa$ cliques. An inductive (on the cardinality of $V$) application of Lemma 9 suggests that this conjecture is equivalent to the following:"*
>
> **Conjecture 12 (p. 11).** *"For any Hamiltonian graph $G(V, E)$ of $2\kappa - 1$ vertices and any partition of $V$ into $\kappa$ cliques, there exists at least one Hamiltonian Cycle not entirely consisting of inter-clique edges."*

*(Note: an earlier screening transcription wrote "$2\kappa$ vertices" instead of "$2\kappa - 1$ vertices"; primary PDF p. 11 verbatim reads "$2\kappa - 1$ vertices". Our disproof refutes **both** the verbatim $2\kappa - 1$ statement and the $2\kappa$ variant, as well as the $2(\kappa - 1)$ bound by a linear excess.)*

And the accompanying algorithmic conjecture (Abstract, p. 1 & §4.1 Remark, p. 12, verbatim):

> *"Then, we prove that, given a graph and a partition of the vertices into $\kappa$ cliques, optimal solutions for both Graph TSP and TSP(1,2) can be found in time $n^{O(\kappa^2)}$. Additionally, we show that optimal solutions can be computed in time $n^{O(\kappa)}$ for a certain class of instances, and we conjecture that the time complexity can be improved to $n^{O(\kappa)}$ for any partition of a graph into $\kappa$ cliques."*

(By `TR98-031` Lemmas 9–11 & Theorem 13, Conjecture 12 would have implied exact $n^{O(\kappa)}$ algorithms for Hamiltonian Cycle, TSP(1,2), and Graph TSP given a $\kappa$-clique partition. Note that `TR98-031` Theorem 7 gives $O(n^{\kappa(2\kappa-1)})$ for HC and Theorem 13 gives $O(n^{\kappa(2\kappa+3)})$ / $O(n^{\kappa(2\kappa+1)})$ for Graph TSP / TSP(1,2).)

## Gate 1 Novelty Receipt

Checked `2026-12-12T00:27Z–01:00Z`:
- `targets/` + `watch/PRIOR_UNSYNCED_SLUGS.txt`: 0 collisions.
- `tools/novelty_grep.py "TR98-031" "Fotakis" "Spirakis" "Facilitate Travelling"`: 0 relevant hits across 451 files.
- `tools/isitsolved_watch.py query "TR98-031" "Fotakis"`: 0 relevant hits.
- Primary publication check: Dimitris Fotakis's publication list confirms `ECCC TR98-031` (1998) is the sole canonical version (no journal revision).
- Google Search (12 queries covering `"not entirely consisting of inter-clique"`, `"Fotakis" "Spirakis" "Conjecture 12"`, `"TR98-031"`, `"Hamiltonian cycle" "partition" "k cliques" "2k-1 vertices"`, `"Smith's theorem" "clique partition"`, `"TSP(1,2)" "clique partition"`, `"Graph TSP" "clique cover"`, `"350798" mathoverflow`, `"uniquely Hamiltonian" "clique partition"`):
  - **Related (partial/different scope):** `MathOverflow 350798` (Jan 2020) shows ordinary **Hamiltonian Cycle** with a given $\kappa$-clique cover is FPT ($2^{O(\kappa^4 \log \kappa)} + \mathrm{poly}(\kappa)m$) via Lemma 10's $\le \kappa(\kappa-1)$ inter-clique edges + kernelization; does **not** address Conjecture 12 or the $2(\kappa - 1)$ bound.
  - **Bergougnoux–Kanté–Kwon** (`WADS 2017` / journal 2019) solve Hamiltonian Cycle in $n^{O(k)}$ for clique-width $k$-expressions (not Conjecture 12).
  - Status of **Conjecture 12** and **$2(\kappa - 1)$ inter-clique bound**: **open** as of Dec 2026.

## Candidate Resolution (`@attack-3`, `2026-12-12T00:52Z–01:07Z`)

**DISPROVED** — see [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md) and [`verify.py`](verify.py) (`PASS` under `.venv/bin/python -B -W error -u`, 100% zero-float exact integer verification):
- **Theorem 1 (Exact minimal counterexample to Conjecture 12 at $\kappa = 6$, $|V| = 11 = 2\kappa - 1$):** Conjecture 12 holds exhaustively for $2 \le \kappa \le 5$, and fails at $\kappa = 6$, $|V| = 11$ via the explicit $11$-vertex, $17$-edge simple graph $G_{11}$ (`C_11` with cliques `{0,2}, {1,5,8}, {3,7}, {4}, {6,10}, {9}`), whose **unique** Hamiltonian cycle is $H_{11}$ (all $11$ edges inter-clique, $0$ intra-clique). Self-contained 15-line proof + pure brute-force verification; unique up to dihedral symmetry and clique relabeling among all $36{,}498$ proper $6$-colorings of $C_{11}$.
- **Theorem 2 (All $\kappa \ge 6$ on $2\kappa - 1$ vertices):** Dead-vertex subdivision (Lemma 2) yields explicit uniquely Hamiltonian counterexamples on $2\kappa - 1$ vertices for every $\kappa \ge 6$.
- **Theorem 3 (Linear-gap refutation of the $2(\kappa - 1)$ bound & $|V| = 2\kappa$ variant):** Chaining $m \ge 1$ copies of the $9$-vertex, $4$-clique gadget $F_9$ via $2$-edge cuts yields uniquely Hamiltonian graphs $G^{(m)}$ with $\kappa = 4m + 2$ cliques and $|V| = 9m + 2 = \frac{9}{4}\kappa - \frac{5}{2} = 2(\kappa - 1) + \frac{\kappa - 2}{4}$ vertices (all edges inter-clique), also refuting the $|V| = 2\kappa$ variant for all $\kappa \ge 10$ (starting from $G^{(2)}$ at $\kappa = 10, |V| = 20$).
- **Scope caveat:** The accompanying algorithmic question (Abstract p. 1 & §4.1 Remark p. 12: whether exact `Graph TSP`/`TSP(1,2)` admits a uniform $n^{O(\kappa)}$ algorithm via a different bound/method) remains open.
