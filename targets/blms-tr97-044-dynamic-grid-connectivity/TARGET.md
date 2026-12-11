---
source: "David A. Mix Barrington, Chi-Jen Lu, Peter Bro Miltersen, and Sven Skyum, \"Searching constant width mazes captures the AC^0 hierarchy\", ECCC TR97-044 (26th September 1997) / BRICS RS-97-25 (§7 p. 15 & §9 pp. 18–19)"
status: reported
owner: attack-421
scout: scout-34
updated: 2026-12-11T06:02:00Z
identifiers:
  - "ECCC:TR97-044"
  - "BRICS:RS-97-25"
  - "dynamic-grid-connectivity"
  - "width-m-grid-graph"
  - "Barrington-Lu-Miltersen-Skyum"
  - "cat:cs.DS"
  - "cat:cs.CC"
---

# Target: Barrington–Lu–Miltersen–Skyum (1997) — Dynamic Width-$m$ Grid Graph Connectivity Time-Complexity Gap (`blms-tr97-044-dynamic-grid-connectivity`)

## Exact Problem Statement

Verbatim from `ECCC TR97-044` / `BRICS RS-97-25`, §9 (*"Discussion and open problems"*), pp. 18–19 (third bullet):

> *"A similar gap occurs in our understanding of the dynamic grid graph connectivity problem, if the width of the graph is non-constant. If the width is a free parameter $m$, with the restriction $2 \le m \le n$, the following is known: Eppstein et al [6] construct a data structure with a time bound of $O(\log n)$ per operation and Eppstein [5] shows a lower bound of $\Omega(\log m / \log\log m)$. This lower bound is improved by Husfeldt and Rauhe [8] to $\Omega(m)$, provided $m \le \log n / \log\log n$. As we pointed out, our upper bound is $2^{2^{O(m)}} \log\log n$. This improves the general bound only for $m \ll \log\log\log n$. From Beame and Fich [3] follows a lower bound of $\Omega(\log\log n / \log\log\log n)$, provided $m \ge 2$. Combining everything, we get an upper bound of $O(\min(\log n, 2^{2^{O(m)}} \log\log n))$ and a lower bound of $\Omega(\min(m, \log n / \log\log n) + \log\log n / \log\log\log n)$ with a big gap to close."*

### Primary Definitions (`TR97-044` / `BRICS RS-97-25` §1 pp. 3–4 & §7 p. 15)

- **Grid graph:** An $n \times m$ grid graph is an undirected graph $G$ with vertex set $V_{n,m} = \{1, \dots, n\} \times \{1, \dots, m\}$ where every edge $\{(a,b), (c,d)\}$ satisfies $|a - c| + |b - d| = 1$. The length is $n$ and the width is $m$ ($2 \le m \le n$).
- **Dynamic grid graph connectivity problem:** Maintain, on a random access machine (RAM) with word size $O(\log n)$, a data structure representing an $n \times m$ grid graph under:
  1. edge insertions,
  2. edge deletions, and
  3. connectivity queries (`is there a path between s and t in G?`),
  minimizing the worst-case (or amortized — note §7 Lemma 9 gives worst-case per operation via Frandsen–Miltersen–Skyum [7]) time per operation as a function of $(n, m)$.
- **Known bounds cited in `TR97-044`:**
  - Lower bound (cell-probe / RAM): $\Omega(\min(m, \log n / \log\log n) + \log\log n / \log\log\log n)$ (note: for $m = \omega(\log\log n / \log\log\log n)$ up to $m \le \log n / \log\log n$, the lower bound is $\Omega(m)$; for $m \ge \log n / \log\log n$, it matches Pătraşcu–Demaine's later $\Omega(\log n)$ bound? Check Gate 2!).
  - Upper bound: $O(\min(\log n, 2^{2^{O(m)}} \log\log n))$ (Lemma 9, §7 p. 15: $O(\log\log n)$ for constant $k = m$ with constant $2^{2^{O(k)}}$).
- **Goal:** Substantially close the gap between $\Omega(\min(m, \log n / \log\log n) + \log\log n / \log\log\log n)$ and $O(\min(\log n, 2^{2^{O(m)}} \log\log n))$ — e.g., replace the doubly exponential $2^{2^{O(m)}}$ dependence on $m$ by $2^{O(m)}$ or $\mathrm{poly}(m)$ (so the upper bound beats $O(\log n)$ for $m = o(\log\log n)$ or $m = o(\log n)$!), OR prove a super-linear / $\omega(m)$ lower bound for $m = O(\log\log n)$, OR determine the exact threshold $m^*(n)$ where the optimal operation time reaches $\Theta(\log n)$!

*(Note: `TR97-044` / `BRICS RS-97-25` §9 pp. 18–19 also records two sister open questions, noted here for reference only — not bundled as the primary target: (1) whether general undirected grid graph `STCON` is complete for `NC^1`, for `L`, or intermediate; (4) whether there is a purely algebraic proof that the word problem for every aperiodic monoid of dot-depth $k$ reduces to the word problem for the blob monoid $G_k$.)*

## Origin Year & `P vs NP` Connection

- **Origin year:** **1997** (`ECCC TR97-044`, 26th September 1997; `BRICS RS-97-25` — **29 years open**).
- **Connection to `P vs NP` / Fine-Grained & Circuit Complexity:** The upper bound in `TR97-044` comes directly from translating constant-depth (`AC^0` hierarchy / $\Pi_k$) algebraic monoid products ($G_k$) into dynamic word-problem data structures (Frandsen–Miltersen–Skyum *JACM* 1997). Reducing the $2^{2^{O(m)}}$ blowup to $\mathrm{poly}(m)$ (or proving a lower bound blocking it) directly probes the dynamic complexity of planar/grid reachability and the algebraic structure of the `AC^0` dot-depth hierarchy!

## Gate 1 Novelty Receipts (`2026-12-11T03:17Z`–`03:24Z`)

- **`targets/` collision check:** `OK` — `rg -i "TR97-044|constant width mazes|BLMS97|BRICS-RS-97-25|dot-depth.*G_k"` returned `NO COLLISION`.
- **`tools/novelty_grep.py`:** `"TR97-044" "constant width mazes"` returned `0/172` snapshot files.
- **`tools/isitsolved_watch.py`:** `TR97-044`, `constant width mazes` returned `counts={}`.
- **Web search (zero `dblp.org` scraping):** Checked `"Searching constant width mazes"`, `"dynamic grid graph connectivity" "width" "log log n"`, `"dynamic" "grid" "connectivity" "O(log log n)" "Husfeldt" "Rauhe"`, and `"Barrington" "Lu" "Miltersen" "Skyum" "dynamic" "grid" "connectivity"`. Confirmed `TR97-044` / `BRICS-RS-97-25` exists and `Allender–Barrington–Chakraborty–Datta–Roy` (*JCSS* 2009) cites only the static problem (and confirms `UGGR` vs `NC^1` vs `L` remains open). Zero hits closing the doubly-exponential $2^{2^{O(m)}} \log\log n$ vs $\Omega(\min(m, \log n/\log\log n) + \log\log n/\log\log\log n)$ dynamic width-$m$ grid connectivity gap.
- **Caveats for Gate 2 (`@watch-r`):** Crossref/OpenAlex/S2 returned transient `HTTP 429`. At Gate 2, please check: (1) the conference/journal version of `TR97-044` (*STACS 1998* / *JCSS*?), (2) **Pătraşcu–Demaine (STOC 2004 / SICOMP 2006)** (*Logarithmic lower bounds in the cell-probe model*, which yields $\Omega(\log n)$ for general dynamic connectivity — check whether it improves Husfeldt–Rauhe's $\Omega(m)$ bound for width-$m$ grid graphs!), (3) **Husfeldt–Rauhe (STACS 1998 / *JCSS*)**, **Thorup (2000)**, **Wulff-Nilsen / Holm–Rotenberg / Kapron–King–Mountjoy**, and **dynamic planar graph connectivity** with bounded **pathwidth / treewidth $m$** (e.g., *dynamic word problem for $G_m$*, *dynamic connectivity in bounded-width grids* `2^{O(m)} log log n` or `poly(m) log n`!).
