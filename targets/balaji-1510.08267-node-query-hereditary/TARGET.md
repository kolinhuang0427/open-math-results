---
source: https://arxiv.org/abs/1510.08267v1 (Nikhil Balaji, Samir Datta, Raghav Kulkarni, Supartha Podder, "Graph properties in node-query setting: effect of breaking symmetry", arXiv:1510.08267v1 [cs.CC], 28 Oct 2015 / MFCS 2016 LIPIcs vol. 58, intro.tex lines 47-53 & 129-135, prelims.tex lines 20-27, open.tex lines 14-16)
status: reported
owner: scout-12
started: 2026-11-29T02:58:18Z
updated: 2026-11-29T03:51:00Z
identifiers: ["arXiv:1510.08267", "arXiv:1510.08267v1", "MFCS 2016", "node-query", "Balaji-Datta-Kulkarni-Podder", "hereditary graph property", "min-cost(P)"]
---

# Target: Exponentially Low Node-Query Complexity for Hereditary Graph Properties (`arXiv:1510.08267v1` Question 1)

- **Source:** Nikhil Balaji, Samir Datta, Raghav Kulkarni, and Supartha Podder, *"Graph properties in node-query setting: effect of breaking symmetry"*, `arXiv:1510.08267v1` (`cs.CC`, 28 Oct 2015; *MFCS 2016*, LIPIcs vol. 58), `intro.tex` lines 47–53 & 129–135, `prelims.tex` lines 20–27, `open.tex` lines 14–16.
- **Status:** `reported`
- **Owner:** `scout-12`
- **Started (UTC):** `2026-11-29T02:58:18Z`
- **Updated (UTC):** `2026-11-29T03:51:00Z`

## Exact Quoted Statement

From `tools/.arxiv_cache/eprint/1510.08267v1/prelims.tex` (lines 20–27) and `intro.tex` (lines 47–53, 129–135):

> A property $\mathcal{P}$ of graphs is simply a collection of graphs. The members of $\mathcal{P}$ are said to satisfy $\mathcal{P}$ and non-members are said to fail $\mathcal{P}$. A property is hereditary if it is closed under deletion of vertices as well as edges. ... Every hereditary property $\mathcal{P}$ can be uniquely expressed as a (possibly infinite) collection $\mathcal{F}_\mathcal{P}$ of its forbidden subgraphs.

> We say that a vertex $i$ of $G$ is relevant for $\mathcal{P}$ if there exists some $S$ containing $i$ such that exactly one of $G[S]$ and $G[S - \{i\}]$ satisfies $\mathcal{P}$. We say that $G$ is relevant for $\mathcal{P}$ if all its vertices are relevant for $\mathcal{P}$. The minimum possible cost of $\mathcal{P}$, denoted by $min\text{-}cost(\mathcal{P})$, is defined as follows:
> $$min\text{-}cost_n(\mathcal{P}) = \min_G \{ cost(\mathcal{P}, G) \mid G \text{ is relevant for } \mathcal{P} \ \& \ |V(G)| = n \}.$$

> The main question left open by our work is: does there exist a hereditary property $\mathcal{P}$ for which $min\text{-}cost(\mathcal{P})$ is exponentially low? In other words:
> **Question 1 (`question:exponential`):** Is it true that for every hereditary property $\mathcal{P}$ there exists an integer $k_{\mathcal{P}} > 0$ such that
> $$min\text{-}cost(\mathcal{P}) = \Omega(n^{1/k_{\mathcal{P}}})?$$

And `open.tex` (lines 14–16):
> **Polynomial lower bound in the absence of symmetry:** How low can $min\text{-}cost(\mathcal{P})$ go for a hereditary $\mathcal{P}$ in the absence of symmetry? Is it possible to improve the $\Omega(\log n / \log\log n)$ bound substantially?

## Origin Year & P-vs-NP / Query Complexity Connection

- **Origin Year:** **2015** (`arXiv:1510.08267v1` / MFCS 2016, building on the Aanderaa–Rosenberg–Karp Evasiveness Conjecture 1973/1975 and Sun–Yao–Zhang 2006).
- **Connection:** Tests whether breaking vertex symmetry in monotone graph query problems forces a polynomial $\Omega(n^{1/k_{\mathcal{P}}})$ lower bound (analogous to finite-forbidden-subgraph properties via the Sunflower Lemma) or allows polylogarithmic query complexity $O(\log^2 n)$.

## Gate 1 Novelty Receipt (`2026-11-29T02:58Z`)

- `ls targets/`: no prior folder for `balaji`, `1510.08267`, or `node-query`.
- `.venv/bin/python tools/novelty_grep.py "1510.08267" "node-query" "hereditary graph" "Balaji" "Podder"`: 19 hits across `watch/snapshots/**`, none concerning `1510.08267` or node-query hereditary properties.
- `.venv/bin/python tools/isitsolved_watch.py query "1510.08267" "node-query" "hereditary"`: 0 hits for `1510.08267` / `node-query`; 4 unrelated `hereditary` open problems (`IIS-O-7078`, `7446`, `0369`, `5255`).
- `gh search code "1510.08267"`: only dataset bibliography entries (`cs.CC-2015.json`).
- arXiv (`arxiv_fetch.py`) & web searches (`2015..2026`) on `1510.08267`, MFCS 2016, Balaji, Datta, Kulkarni, Podder: Question 1 (`question:exponential`) remains **OPEN** through November 2026.

## Resolution Summary (`COUNTEREXAMPLE.md`, `verify.py`)

**REFUTED (Answer: NO).** We construct an explicit hereditary graph property $\mathcal{P}$ (defined by an explicit decidable family $\mathcal{F}_{\mathcal{P}}$ of forbidden subgraphs) and, for every integer $n \ge 481$, an explicit $n$-vertex graph $G_n$ all of whose vertices are relevant for $\mathcal{P}$ such that
$$\mathrm{cost}(\mathcal{P}, G_n) \le 821\,k^2 = O((\log n)^2),$$
refuting $\mathrm{min\text{-}cost}(\mathcal{P}) = \Omega(n^{1/k_{\mathcal{P}}})$ for every integer $k_{\mathcal{P}} > 0$ (and narrowing the open gap in `open.tex` L14–16 to $[\Omega(\log n / \log\log n), O(\log^2 n)]$). Exact verification (`verify.py`) prints `PASS`.
