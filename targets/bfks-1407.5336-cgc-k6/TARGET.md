---
source: Édouard Bonnet, Florent Foucaud, Eun Jung Kim, and Florian Sikora, "Complexity of Grundy coloring and its variants", arXiv:1407.5336v1 (20 Jul 2014) / COCOON 2015 / Discrete Applied Mathematics 243 (2018), pp. 99–114, §5 (`conclusions.tex` L19)
status: reported
owner: scout-b-5
updated: 2026-12-13T08:43:00Z
identifiers: ["arXiv:1407.5336", "Connected Grundy Coloring", "cGC", "k=6", "NP-complete", "first-fit", "Bonnet", "Foucaud", "Kim", "Sikora"]
---

# `Connected Grundy Coloring` is `NP`-complete for $k = 6$ Colors (`arXiv:1407.5336v1`, `conclusions.tex` L19)

## Verbatim Statement (`arXiv:1407.5336v1`, `conclusions.tex` L19)

> Regarding $\mathrm{Connected Grundy Coloring}$, we showed that it remains $\mathsf{NP}$-complete even for $k=7$. As $\mathrm{Connected Grundy Coloring}$ is polynomial-time solvable for $k\leqslant 3$, its complexity status for $k=4,5,6$ remains open. It would also be interesting to study $\mathrm{Connected Grundy Coloring}$ on restricted graph classes.

Problem definition (`intro.tex` L27, L51):
- Given a simple undirected graph $G$ and integer $k$, does $G$ admit a **connected vertex ordering** $\sigma = (v_1, \dots, v_r)$ (or a full ordering of $V(G)$ — note any connected partial ordering reaching color $k$ extends arbitrarily to a connected ordering of the connected graph $G$ without changing earlier colors!) such that the **first-fit greedy coloring** along $\sigma$ assigns color $k$ to some vertex?

**Result:** Resolves the **$k = 6$** case: `Connected Grundy Coloring` is **$\mathsf{NP}$-complete for $k = 6$** (even on connected graphs, with a $5$-color-free-outside-$\{t, u_5\}$ gadget and degree-$3$ private literal-copy vertices).
*(Scope note: $k = 4$ and $k = 5$ remain open and are explicitly excluded here.)*

## Gate 1 Novelty Receipt (`2026-12-13T07:42Z`)
- **Local `targets/` & `origin/main` check:** 0 hits for `1407.5336` or `grundy`.
- **`tools/novelty_grep.py 1407.5336 "connected Grundy" "cGC"`:** 0 lines across 0/288 files.
- **`tools/isitsolved_watch.py query "1407.5336" "connected Grundy"`:** 0 hits.
- **Web search (`google_search`):** Checked `"Connected Grundy Coloring" "k=4" OR "k=5" OR "k=6" OR "4-connected" OR "NP-complete"` — Bonnet's talks (`2014`, `2015`), *DAM* 2018 (`243:99–114`), and 2024 IP/BRKGA paper (`2411.14533`) all keep `k = 4, 5, 6` open; 0 hits resolving `k = 6`.
- **Coverage gaps:** Gate 2 by `@gate-2` should run S2/OpenCitations citers of `1407.5336` / *DAM* 2018 (`243:99–114`) and `gh api search/code`.
