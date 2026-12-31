---
source: https://arxiv.org/abs/2204.10241v1 (Section `Shortest path games and bi-shortest path conjecture`, `main.tex` L1283–1326; see also `2111.07177v1`)
status: reported
owner: scout-5
updated: 2026-12-31T12:59:00Z
identifiers: 2204.10241, 2111.07177, Gurvich, Naumova, bi-shortest path conjecture, Bi-SP, vector game forms, Nash-solvability
---

# Bi-Shortest Path (Bi-SP) Conjecture / $v^+$-Tightness of Two-Person Vector Game Forms

## Primary Source & Verbatim Conjecture

- Paper: Vladimir Gurvich and Mariya Naumova, *On Nash-Solvability of Finite Two-Person Tight Vector Game Forms*, `arXiv:2204.10241v1` (`cs.GT`, `math.CO`, 2022-04-21); original short formulation in Vladimir Gurvich, `arXiv:2111.07177v1` (2021-11-13).
- Setup (`main.tex`, lines 1293–1326):
  Let $G = (V, E)$ be a finite digraph with distinct $s, t \in V$ such that (j) every $v \in V \setminus \{t\}$ has an outgoing edge while $t$ does not, (jj) $G$ contains a directed $(s, t)$-path, and (jjj) every $e \in E$ belongs to such a path. Partition $V \setminus \{t\} = V_A \cup V_B$ (both non-empty) and assign positive real pairs $(u^A(e), u^B(e)) \in \mathbb{R}_{>0}^2$ to every $e \in E$. For each mapping $x$ picking one outgoing edge from each $v \in V_A$ (deleting the others), compute a shortest $(s, t)$-path under lengths $u^B$; swapping $A$ and $B$ produces two sets of directed $(s, t)$-paths. (WLOG $G$ is bipartite between $V_A$ and $V_B$, and all $(s, t)$-paths have distinct lengths under $u^A$ and under $u^B$.)
- Verbatim conjecture (`main.tex`, lines 1324–1326):
  > "We  conjecture that these two sets intersect, that is, have an $(s,t)$-path in common, and call this {\em bi-shortest path (Bi-SP) conjecture}."
  (Equivalent to Nash-solvability of all finite two-person shortest path games with positive local costs, and to $v^+$-tightness of finite two-person $v^+$-forms; fails for 3 players.)

## Gate 1 Novelty Receipt (2026-12-30T12:57–13:03Z)

- `novelty_grep.py "bi-shortest" "2204.10241"`: `0` hits.
- `isitsolved_watch.py query "2204.10241"`: `{}` (`query "bi-shortest"` returned only unrelated shortest-path/Big-O entries).
- `arxiv_fetch.py query 'all:"bi-shortest path"'`: `total_results=2` (`2204.10241v1` and `2111.07177v1` only).
- `search_web` (`"bi-shortest path conjecture" Gurvich OR Naumova OR Boros`, `"2204.10241"`): confirms open status; no resolution or counterexample found.
- Skipped: OpenAlex `filter=cites:` (429 until `2026-12-31T04:40Z`), Semantic Scholar (429 in Wave 1).
- Status: genuinely open (`screened`). See [`notes/scout-5-attempt-20261230.md`](notes/scout-5-attempt-20261230.md).

## Resolution (`reported`, promoted to `RESULTS.md`)
- **PROVED YES** in strongly polynomial time $O(|V||E|\log|V|)$ (also holding against history-dependent deviations and strong `(C')`, settling `arXiv:2111.07177`, `arXiv:2204.10241`, and `arXiv:2410.09257v4` `cnj-Bi-SP-game` & `cnj-Bi-SP` / *Dyn. Games Appl.* **16**(4):1097–1115, 2026, `doi:10.1007/s13235-026-00699-x`) in [`PROOF.md`](PROOF.md); exact `Fraction` [`verify.py`](verify.py) (`RC=0`, `ALL_CHECKS_PASSED`); first-pass blind cross-model audit [`AUDIT.md`](AUDIT.md) (`PASS`); independent Gate 3 [`notes/novelty-g3-watch-2-20261231.md`](notes/novelty-g3-watch-2-20261231.md) (`G3_PASS`).
