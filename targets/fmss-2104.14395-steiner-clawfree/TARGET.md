---
source: Celina M. H. de Figueiredo, Alexsander A. de Melo, Diana Sasaki, and Ana Silva, "Revising Johnson's table for the 21st century", arXiv:2104.14395v1 (2021) / Discrete Applied Mathematics 323 (2022) 184-200, doi:10.1016/j.dam.2021.05.021, §5 (05-Conclusion.tex L11) & Table 2 (parameterized_table.tex L93, L95)
status: reported
owner: coordinator
updated: 2026-12-17T06:47:00Z
identifiers: arXiv:2104.14395, doi:10.1016/j.dam.2021.05.021, "κ-Steiner Tree" "Line" "Claw-Free", "Steiner Tree" "claw-free" "FPT", "K_{1,d}-free"
---

# Target: Parameterized Complexity of `κ-Steiner Tree` on `Line`, `Claw-Free`, and $K_{1,d}$-Free Graphs

## Verbatim Open Problem (`arXiv:2104.14395v1`, `05-Conclusion.tex` L11; *DAM* 2022 pp. 197–198)

> "In particular, we highlight that, even though the closely related problem `Connected Dominating Set` is known to be $\mathsf{FPT}$ for `Claw-Free` graphs [Hermelin2019], **it is open whether `$\kappa$-Steiner Tree` is also $\mathsf{FPT}$ for `Line` and `Claw-Free` graphs.**"

*(Problem definition from `02-Parameterized.tex` L180–188 & `04-Steiner.tex` L47–51: given a finite simple undirected graph $G = (V, E)$, a terminal set $X \subseteq V$, and an integer parameter $k \ge 0$ [denoted $\kappa$ in the paper], decide whether there exists a Steiner vertex subset $S \subseteq V \setminus X$ with $|S| \le k$ such that $G[X \cup S]$ is connected. In Table 2 [`parameterized_table.tex` L93, L95], both `Edge (or Line)` and `Claw-Free` are listed as `XP` `[T]`.)*

## Resolution Summary (`PROOF.md`)

**Affirmative, unconditional, 100% self-contained single-exponential `FPT` algorithm (generalizing to all $K_{1,d}$-free graphs for every fixed $d \ge 3$):**

- **Theorem 1 (`Claw-Free` and `Line` Graphs):** `k-Steiner Tree` (parameterized by the number of Steiner vertices $k = |S|$) is **fixed-parameter tractable (`FPT`)** on `Claw-Free` ($K_{1,3}$-free) graphs — and hence also on `Line` graphs (including line graphs of loopless multigraphs) — in deterministic single-exponential time
  $$O\!\left(n(n + m) + 3^{k+1} n + 2^{k+1} n^2\right) \subseteq O^*\!\left(3^k\right).$$
- **Theorem 2 ($K_{1,d}$-Free Graphs, Every Fixed $d \ge 3$):** More generally, for every fixed integer $d \ge 3$, `k-Steiner Tree` on $K_{1,d}$-free graphs satisfies $c \le (d - 2)k + 1$ in every YES-instance (where $c$ is the number of connected components of $G[X]$; bound is tight for every $d \ge 3, k \ge 0$), and is solved deterministically in time
  $$O\!\left(n(n + m) + 3^{(d-2)k+1} n + 2^{(d-2)k+1} n^2\right) \subseteq O^*\!\left(3^{(d-2)k}\right).$$
  *(Contrasts sharply with `Dominating Set` and `Connected Dominating Set`, which are $\mathsf{FPT}$ on $K_{1,d}$-free graphs for $d \le 3$ and $\mathsf{W}[2]$-hard for all $d \ge 4$ [Hermelin–Mnich–van Leeuwen–Woeginger, *ACM TALG* 15(2):25 (2019); Cygan et al., *TCS* 2011]. The high-level contraction + Dreyfus–Wagner template parallels Bhore–Carmi–Kolay–Zehavi [*SWAT* 2020 / *Algorithmica* 2023] on unit disk graphs.)*
- **Key Proof Idea (3 lines):** Deleting a vertex $s \in S$ from any connected component $C_0$ of the $K_{1,d}$-free induced subgraph $G[X \cup S']$ yields at most $d - 1$ components (else picking one neighbor of $s$ in each of $d$ components induces $K_{1,d}$), increasing the count of $X$-intersecting components by at most $d - 2$. By induction, $c \le (d - 2)k + 1$ ($c \le k + 1$ for claw-free/line graphs). Contracting each component of $G[X]$ to a weight-$0$ terminal vertex yields a vertex-weighted Steiner tree instance on $c \le (d - 2)k + 1$ terminals with weight-$1$ non-terminals, solved exactly by self-contained vertex-weighted Dreyfus–Wagner DP with `0-1` BFS.
- **Line-Graph Remark:** On a line graph $G = L(H)$ ($X \neq \emptyset$), existence of $|S| \le k$ corresponds equivalently to an unweighted edge Steiner tree on at most $k + 1$ terminals in the contracted root graph $H'$ (where fast subset convolution [BHKK 2007] lowers the base to $O^*(2^k)$).

## Scope & Exclusions

- Fully resolves the exact open question in `arXiv:2104.14395v1` §5 L11 / *DAM* 2022 pp. 197–198 (`κ-Steiner Tree` on `Line` and `Claw-Free` graphs), plus all fixed-$d$ $K_{1,d}$-free superclasses.
- **Explicitly excluded / left open:** Polynomial kernelization for `k-Steiner Tree` on `Line`/`Claw-Free` graphs, the remaining 3 `XP` entries in Table 2 (`K_{3,3}-Free*`, `Thickness-k`, `Undirected Path`), `Circle` graphs `[pc{OG}]`, and `Chromatic Index`.

## Gate 1 Novelty Receipt (`2026-12-14T18:53Z–18:55Z`)

- `targets/`, `RESULTS.md`, 926 snapshots (`tools/novelty_grep.py "Steiner Tree" "claw-free" "2104.14395"`): `0` competing hits.
- Live `isitsolved_watch.py query "Steiner Tree" "claw-free" "2104.14395"`: `0` relevant claims (`2104.14395` `counts={}`).
- Live `OpenCitations` of `doi:10.1016/j.dam.2021.05.021`: `10/10` citers checked via Crossref / arXiv / web (including `2012.09804`, `LIPIcs.MFCS.2021.38`, `PCN202204.pdf`, `10.1002/net.22220` [path graphs], `10.1007/978-3-030-96731-4_21` [vertex leafage]): `0` resolutions of `p-Steiner Tree` on `Line` or `Claw-Free` graphs.
- Live `arXiv` API (`Steiner tree` + `claw-free`/`line graph`): only `2010.11462v4` (enumeration of minimal induced Steiner subgraphs) and `1511.01668v3` (claw-free/$K_{1,4}$-free split graphs classical complexity).
- Live `Google Search` (4 queries) & `gh search code/issues`: `0` prior resolutions (note: unsearched paywalled/non-English venues).
