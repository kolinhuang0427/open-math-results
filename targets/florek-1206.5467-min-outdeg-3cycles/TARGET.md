---
source: "arXiv:1206.5467v1 (math.CO, cs.DM, 2012-06-24) / Journal of Graph Theory 75(4):340-344 (2014) (doi:10.1002/jgt.21742)"
status: reported
owner: scout-1
updated: 2026-12-20
identifiers:
  arxiv: "1206.5467"
  doi: "10.1002/jgt.21742"
  journal: "Journal of Graph Theory 75(4):340-344 (2014)"
  age_years: 14.5
---

# Target: Conjecture on $\delta^+(T)$ Arc-Disjoint $3$-Cycles Through a Minimum-Out-Degree Vertex in a Tournament

## Exact Primary Statement

Source: Jan Florek, *"Arc-Disjoint Cycles and Feedback Arc Sets"*, `arXiv:1206.5467v1` (2012-06-24, sole version), Section 1 (*Introduction*), `1206.5467.src` (published in *Journal of Graph Theory* **75**(4):340–344, 2014, `doi:10.1002/jgt.21742`; **note:** paywalled *JGT* VoR not directly read — Gate 2/3 should disclose).

Verbatim statement from `1206.5467.src` (Section 1, paragraph 4):

> We conjecture that every tournament $T$ has a vertex of the minimum out-degree which belongs to $\delta^+(T)$ arc-disjoint $3$-cycles.

### Definitions (from Section 1 of `1206.5467.src`)

- For a digraph $D = (V, A)$ and $v \in V$, $N^+(v) = \{u \in V - v : vu \in A\}$, $N^-(v) = \{u \in V - v : uv \in A\}$, $d^+(v) = |N^+(v)|$, and $\delta^+(D) = \min\{d^+(v) : v \in V\}$.
- A *tournament* $T$ is an orientation of a complete graph (every pair of distinct vertices has exactly one directed arc between them, no loops, no parallel arcs).
- A collection of directed $3$-cycles in $T$ is *arc-disjoint* if no directed arc belongs to more than one $3$-cycle in the collection.

## Verdict

**DISPROVED (`FALSE`)** — explicit $15$-vertex counterexample $T_{15}$ (plus an infinite family $T_{5m+5}$ for every integer $m \ge 2$ with $\delta^+(T_{5m+5}) = 2m+1$ uniquely attained at vertex $v$, yet $v$ belongs to at most $m + 2$ arc-disjoint $3$-cycles, giving an arbitrarily large gap $\delta^+(T) - (m+2) = m - 1$). Also exhibits a $14$-vertex counterexample $T_{14}$ by taking $B_1$ to be a tournament of order $4$ with minimum out-degree $1$ and $|B_2| = 4$. Note: this refutes the $3$-cycle conjecture, not Theorem 2.1 of `1206.5467` (which allows cycles of arbitrary length).

## Gate 1 Novelty Receipt (`2026-12-20`)

- **Repository dedup:** `ls targets/` (`NO_TARGET_DUP` for `1206.5467|florek|arc-disjoint|3-cycle`); `grep RESULTS.md` (`NO_RESULTS_DUP`).
- **arXiv live:** `tools/arxiv_fetch.py abs 1206.5467 --no-cache` (`1206.5467v1`, 2012-06-24, sole version); `query 'all:"arc-disjoint" AND all:"tournament" AND all:"minimum out-degree"' --no-cache` returned `1` hit (`1206.5467v1` itself); `query 'all:"1206.5467"' --no-cache` returned `0`.
- **Crossref / OpenCitations:** `CR` matched `10.1002/jgt.21742` (*J. Graph Theory*, 2013/2014, `updated-by: None`) and Florek's own follow-up `10.4064/cm136-2-7` (*Colloq. Math.* **136**, 2014, pp. 259–262 — proves a lower bound for arbitrary-length arc-disjoint cycles, does NOT settle the $3$-cycle conjecture). `OC` for `10.1002/jgt.21742`: `1` citing paper (`10.1016/j.disc.2017.02.012`, Figueroa–Hernández-Cruz–Olsen 2017, *The minimum feedback arc set problem and the acyclic disconnection for graphs*); `OC` for `10.4064/cm136-2-7`: `0`. (`OA`/`S2` temporarily returned `429` — leave full `OA`/`S2` pass to Gate 2 watcher.)
- **GitHub (`#1194` mandatory):**
  - `api.github.com/search/issues?q=1206.5467`: `200`, `0`.
  - `api.github.com/search/issues?q="10.1002/jgt.21742"`: `200`, `0`.
  - `api.github.com/search/issues?q="Florek"+"minimum out-degree"`: `200`, `0`.
  - `api.github.com/search/issues?q="arc-disjoint"+"3-cycles"+tournament`: `200`, `13` (top 5 listed; core API body fetch on `lefttosolve2/open-math-agents#225530` and `graph-theory-AI/Graph-Theory-LLM-Proofs#3` hit `403` rate limit — flagged for Gate 2 watcher to inspect!).
  - `api.github.com/search/repositories`: `1206.5467` (`0`), `florek tournament` (`0`).
- **Figshare / HexagonMath / Zenodo / local watches:** Figshare `10` unrelated (checked top titles); HexagonMath `503` and Zenodo `406` (to be retried at Gate 2). `novelty_grep.py "1206.5467"`: `0/166`; `isitsolved_watch.py` (`1206.5467` & `Florek`): `0`.
