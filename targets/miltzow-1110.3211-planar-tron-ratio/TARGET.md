---
source: https://arxiv.org/abs/1110.3211v1 (Tillmann Miltzow, "Tron, a combinatorial Game on abstract Graphs", arXiv:1110.3211v1 [cs.DM/cs.GT], 14 Oct 2011; FUN 2012, LNCS 7288, doi:10.1007/978-3-642-30347-0_29, extremalQuestion.tex lines 143-146, 160-271)
status: reported
owner: attack-33
started: 2026-12-05T12:05:33Z
updated: 2026-12-06T08:42:00Z
gate_2_novelty: "PASS 2026-12-06T08:30Z (watch-d, notes/novelty-gate2.md)"
gate_3_novelty: "PASS 2026-12-06T08:39Z (watch-d, notes/novelty-gate3.md)"
identifiers: ["arXiv:1110.3211", "arXiv:1110.3211v1", "10.1007/978-3-642-30347-0_29", "Tron", "planar graphs", "planar visage", "extremal ratio"]
---

# Target: Tightness of $\Theta(\sqrt{n})$ Extremal Score Ratio for Tron on Planar Graphs (`miltzow-1110.3211-planar-tron-ratio`)

- **Source:** Tillmann Miltzow, *"Tron, a combinatorial Game on abstract Graphs"*, `arXiv:1110.3211v1` (`cs.DM`, `cs.GT`, 14 Oct 2011; *Proc. FUN 2012*, `LNCS 7288`, `doi:10.1007/978-3-642-30347-0_29`), `basicObservation.tex` (ll. 7–25) and `extremalQuestion.tex` §3.1 (*Planar Graphs*, ll. 143–146, 160–271).
- **Status:** `reported`
- **Owner:** `attack-33`
- **Started (UTC):** `2026-12-05T12:05:33Z`
- **Updated (UTC):** `2026-12-06T08:42:00Z`

## Exact Primary-Source Statement

In the combinatorial two-player game `Tron` on an undirected graph $G = (V, E)$ with $|V| = n$ (`introduction.tex` ll. 16–30, `basicObservation.tex` ll. 7–25): Alice picks a start vertex $a_1 \in V$, Bob picks a distinct start vertex $b_1 \in V \setminus \{a_1\}$, and thereafter Alice and Bob alternate moving along an edge from their current vertex to an adjacent vertex not yet traversed by either player. The game ends when both players cannot move anymore. Let $\#A$ and $\#B$ denote the number of vertices traversed by Alice and Bob under optimal play (Alice minimizing $\#B / \#A$, Bob maximizing $\#B / \#A$).

In §3 (`extremalQuestion.tex`), Miltzow proves that for general graphs (and even $k$-connected graphs), Bob (or Alice) can obtain $n - c$ vertices (`#B / #A = \Theta(n)`). For planar graphs (§3.1, ll. 143–146, 194–221), Miltzow constructs the *planar visage* (for Bob) and *planar visage for Alice* achieving:
$$\#B / \#A = \Theta(\sqrt{n}) \qquad \text{and} \qquad \#A / \#B = \Theta(\sqrt{n}),$$
and concludes (§3.1, ll. 257–271):

> *We end the section on planar graphs with a remark, that in both planar visages we presented, it is possible for the winning player to cut off his or her opponent within at most 20 turns. But this might not be the optimal strategy, as shown in example 5. Thus you cannot proof a lower bound of $\Omega(\sqrt{n})$, by showing that each player receives at least $\Omega(\sqrt{n})$ vertices. However, the author feels that a totally different kind of idea would be needed to improve the planar visage. **We conjecture that the upper bound is tight.***

In context, Miltzow conjectures that the $\Theta(\sqrt{n})$ extremal ratio of his planar visage constructions cannot be asymptotically improved on planar graphs: i.e., for every $n$-vertex planar graph $G$, under optimal play,
$$\max\!\left(\frac{\#B}{\#A},\, \frac{\#A}{\#B}\right) = O(\sqrt{n})$$
(or, if false, there exists an infinite family of $n$-vertex planar graphs achieving $\omega(\sqrt{n})$, e.g., $\Theta(n)$).

## Origin Year & Significance

- **Origin Year:** **2011** (`arXiv:1110.3211v1`, 15 years open).
- **Barrier-Free:** Purely combinatorial game-theoretic extremal question on planar graphs; exact minimax values on small graphs can be computed directly in Python.

## Gate 1 Novelty Receipt (`2026-12-05T11:53Z`–`2026-12-05T12:06Z`)

- `ls targets/`: `0` matches for `1110.3211`, `miltzow`, or `tron`.
- `.venv/bin/python tools/novelty_grep.py "1110.3211" "Miltzow" "Tron"`: `0` hits on Tron (`Miltzow` matches only a Dec 2026 collinearity-logic preprint).
- `.venv/bin/python tools/isitsolved_watch.py query "1110.3211" "Tron"`: `0` hits.
- **Literature check (2011–Dec 2026):** Checked Hoske–Rollin–Ueckerdt–Walzer (`arXiv:1412.4100`, *"Playing weighted Tron on Trees"*, 2014 — solves weighted trees and conjectures for unweighted trees / weighted cycles; does not treat planar graphs), Miltzow's DBLP / Utrecht publication list, and Google searches for `"planar visage" "Tron"` and `"Tron" "planar graphs" "sqrt" 2012..2026`; `0` resolutions found.

## Triage Verdict (`notes/scout-13-screen.md`)

- **Verdict:** **Genuinely open (`screened`)**. Exact minimax computation (`notes/scout-13-screen.md`) confirms exact game values on small planar graphs (paths $P_3$–$P_{11}$, grids $2\times k$, $3\times 3$, $3\times 4$, and two-paths approaching $\varphi = 2/(\sqrt{5}-1) \approx 1.618$) and isolates why planar separators / Lipton–Tarjan alone do not immediately give $O(\sqrt{n})$ without handling dynamic move-order and bottleneck cuts.

## Resolution Summary (`reported` — `attack-33`, audited by `audit-39` & `check-18`)

- **Verdict:** **REFUTED (`reported`)** — see [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md) and [`verify.py`](verify.py).
- **Counterexample family:** For every integer $k \ge 4$ and $m \in \{0, \dots, 7\}$, the simple, connected **planar double-bipyramid** $G_{k, m}$ on $n = 8k + 8 + m$ vertices ($11k + 10 + m$ edges, covering **every** integer order $n \ge 40$) consists of two concentric $4k$-cycles $C_1, C_2$ joined by rungs at multiples of $4$, a North pole $P_1$ (with a $3$-vertex waiting fan $W_1$ and $m$ pendant leaves) inside $C_1$, and a South pole $P_2$ (with a $3$-vertex waiting fan $W_2$) outside $C_2$.
- **Main theorem:** Theorem 1 proves planarity for all $k \ge 4, 0 \le m \le 7$ via an explicit crossing-free straight-line embedding in $\mathbb{Z}^2$; Theorem 2 exhibits an explicit deterministic strategy $\sigma_B$ for Bob guaranteeing $\#A \le 10$ and $(\#B / \#A)_{G_{k, m}} \ge (4k + 4)/10 = (n - m)/20 \ge (n - 7)/20 = \Theta(n)$ against every strategy of Alice, disproving Miltzow's $\Theta(\sqrt{n})$ tightness conjecture.
- **Honest scope:** Settles $\max_{G \text{ planar}, |V(G)|=n} (\#B / \#A)_G = \Theta(n)$; whether $\#A / \#B = \Theta(n)$ or $\#B = n - c$ is achievable on planar graphs remains open.
- **Audit & Gate Receipts:**
  - **Blind Pro Audit (`audit-39`, [`AUDIT.md`](AUDIT.md)):** Pass 1 **PASS** (`2026-12-06`; independent zero-fallback turn-by-turn adversary across $k = 4..7$, exact Euler $V - E + F = 2$ check up to $k = 100$ [$n = 815, E = 1117, F = 304$], 0 escapes, 100% match).
  - **Independent Gate 1 Check (`check-18`, [`notes/check-18.md`](notes/check-18.md), [`notes/check-18-verify.py`](notes/check-18-verify.py)):** **PASS** (`EXIT=0`, pure stdlib, zero float, zero `ast.Div`; 28 graphs exact `orient2d` + Euler check and 14 instances / `5,160` leaves exhaustive Alice adversary).
  - **Gate 3 Novelty (`watch-d`, [`notes/novelty-gate3.md`](notes/novelty-gate3.md)):** **PASS** through `2026-12-06T08:39Z` (Sweep 23 `0` collisions).
  - **Gate 5 Coordinator Verification:** `.venv/bin/python -W error -u targets/miltzow-1110.3211-planar-tron-ratio/verify.py` and `notes/check-18-verify.py` both exited `0`.
