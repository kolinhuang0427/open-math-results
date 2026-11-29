---
source: "arXiv:1603.04606v1 (CSR 2016 LNCS 9691 pp. 251–265, doi:10.1007/978-3-319-34171-2_18; Theory of Computing Systems 62(3):622–652, 2018, doi:10.1007/s00224-016-9740-y) — Meena Mahajan and Nitin Saurabh, Some Complete and Intermediate Polynomials in Algebraic Complexity Theory (§5 Conclusion, full-version.tex L1653–1656)"
status: reported
owner: scout-4
started: 2026-11-29T22:55:00Z
updated: 2026-11-29T23:13:00Z
identifiers:
  - "arXiv:1603.04606"
  - "1603.04606"
  - "doi:10.1007/s00224-016-9740-y"
  - "doi:10.1007/978-3-319-34171-2_18"
---

# Target: Monotone Projection Lower Bounds for the Remaining Mahajan–Saurabh $\mathsf{VNP}$-Intermediate Polynomials ($\mathsf{VC}^q$, $\mathsf{CIS}^q$, $\mathsf{3DM}^q$)

## Exact Verbatim Statement (`full-version.tex` L1653–1656; definitions at L455–496; Theorem 2 at L748–756)

From §5 (*Conclusion*, `full-version.tex` L1653–1656):

> "Can we show that the remaining intermediate polynomials are also not polynomial-sized monotone projections of the permanent?"

Here the five intermediate polynomial families of Theorem 1 (`full-version.tex` L439–505) are $\mathsf{Sat}^q$, $\mathsf{VC}^q$, $\mathsf{CIS}^q$, $\mathsf{Clow}^q$ (denoted $\mathsf{Ham}^q$), and $\mathsf{3DM}^q$, defined for any fixed integer $q \ge 2$ (`full-version.tex` L450–495) by:

- **Vertex Cover (`L455–457`):** On the complete graph $G_n = (V_n, E_n)$ on $n$ nodes with variables $\tilde{X} = \{X_e\}_{e \in E_n}$ and $\tilde{Y} = \{Y_v\}_{v \in V_n}$,
  $$\mathsf{VC}^q_n := \sum_{S \subseteq V_n} \left( \prod_{e \in E_n : e \text{ is incident on } S} X_e^{q-1} \right) \left( \prod_{v \in S} Y_v^{q-1} \right).$$
- **Clique / Independent Set (`L460–462`):**
  $$\mathsf{CIS}^q_n := \sum_{T \subseteq E_n} \left( \prod_{e \in T} X_e^{q-1} \right) \left( \prod_{v \text{ incident on } T} Y_v^{q-1} \right).$$
- **3D-Matching (`L487–495`):** On the complete tripartite 3-uniform hypergraph $(A_n, B_n, C_n)$ with $|A_n|=|B_n|=|C_n|=n$, edge variables $X_e$ ($e \in A_n \times B_n \times C_n$), and vertex variables $Y_v$ ($v \in A_n \cup B_n \cup C_n$),
  $$\mathsf{3DM}^q_n := \sum_{M \subseteq A_n \times B_n \times C_n} \left( \prod_{e \in M} X_e^{q-1} \right) \left( \prod_{v \in M \text{ (counted only once)}} Y_v^{q-1} \right).$$

Mahajan and Saurabh (`Theorem \ref{thm:mon-proj-lb}`, L748–756) proved exponential blow-up lower bounds against monotone affine projections from $\mathrm{Perm}$ for $\mathsf{Sat}^q$ ($2^{\Omega(\sqrt{n})}$) and $\mathsf{Clow}^q$ ($2^{\Omega(n)}$), leaving $\mathsf{VC}^q$, $\mathsf{CIS}^q$, and $\mathsf{3DM}^q$ open.

## Gate 1 Novelty Receipt (`2026-11-29`)

- **Local repo & trackers:**
  - `.venv/bin/python tools/novelty_grep.py --max-per-file 0 --max-total 0 "1603.04606" "Saurabh" "monotone p-projection" "intermediate polynomials"`: `14 lines across 2/1946 files` (only `watch/snapshots/arxiv/arxiv_submissions.*` unrelated 2026 query/graph-algorithm abstracts mentioning Nitin Saurabh; `0` entries in `targets/`, `RESULTS.md`, `INDEX.md`, `discovered/`).
  - `.venv/bin/python tools/isitsolved_watch.py query "monotone projection" "intermediate polynomial" "Saurabh"`: `0` relevant hits (`monotone projection` matched unrelated journal entries; `Saurabh` had `0` hits).
- **Published versions & complete citation scan (`2016–2026`):**
  - Crossref checked for both CSR 2016 (`doi:10.1007/978-3-319-34171-2_18`) and *Theory of Computing Systems* 62(3):622–652, 2018 (`doi:10.1007/s00224-016-9740-y`).
  - OpenCitations v2 returned all `7 + 2 = 9` citing records (`arxiv:2601.09343`, `10.1145/3586165.3586175`, `10.1007/978-3-030-26176-4_8`, `10.1145/3470858`, `10.1007/978-3-030-79416-3_3`, `10.1016/j.ipl.2021.106243`, `10.1007/s00453-023-01108-0`, `arxiv:1907.12287`, `10.1007/s10208-018-9383-2`). All 9 were inspected via Crossref/arXiv/web (`2601.09343` LaTeX source checked directly): subsequent works studied homomorphism polynomials (`VP`/`VBP`/`VNP` completeness, parameterized classes, border complexity, and monotone treewidth/pathwidth complexity of *graph homomorphism polynomials*), and **none** resolved the monotone projection lower bounds for $\mathsf{VC}^q$, $\mathsf{CIS}^q$, or $\mathsf{3DM}^q$.
