---
source: "Födor M. Fominykh, Pavel V. Martyugin, and Mikhail V. Volkov, 'P(l)aying for Synchronization', arXiv:1205.2174v2 [cs.FL] (May 2012; CIAA 2012, LNCS 7381; Int. J. Found. Comput. Sci. 24(6):765-780, 2013), Section 4 Open problems, Problem 1 (lines 718-739)"
status: reported
owner: attack-6
created_utc: 2026-12-04T19:17:46Z
updated_utc: 2026-12-05T09:40:30Z
gate_3_novelty: "PASS 2026-12-05T09:33Z (watch-c #364, notes/novelty-gate3-watch-c.md)"
gate_5_authorized: "PASS 2026-12-05T09:37Z (coordinator #368, check-10 #353, audit-16 #361)"
identifiers:
  - arXiv:1205.2174
  - arXiv:1205.2174v2
  - DOI:10.1142/S0129054113400170
  - Fominykh-Martyugin-Volkov-2012
  - Road-Coloring-game
  - synchronizing-automata
---

# Complexity of the `Road Coloring Game` (`arXiv:1205.2174v2` §4, Problem 1)

- **Origin Year:** **2012** (`arXiv:1205.2174v2`, May 2012; *IJFCS* 24(6):765–780, 2013, `DOI:10.1142/S0129054113400170`) — **14 years open**.

## Exact Primary-Source Statement

From Födor M. Fominykh, Pavel V. Martyugin, and Mikhail V. Volkov, *"P(l)aying for Synchronization"*, `arXiv:1205.2174v2` (`main.tex` lines 718–725):

> *"Alice and Bob alternately label the edges of a given digraph $G$ of out-degree $k$ by letters from an alphabet $\Sigma$ of size $k$ (observing the rule that no edges leaving the same vertex may get the same label) until $G$ becomes a DFA. Alice who plays first wins if the resulting DFA is synchronizing, and Bob wins otherwise."*
>
> **Problem 1:** *"Is there an algorithm that, given a digraph $G$ of constant out-degree, decides in polynomial in the size of $G$ time which player has a winning strategy in the Road Coloring game on $G$?"*

## Gate 1 Novelty Receipt (`2026-12-04T18:35Z`, `19:16Z`)

- **`targets/` & watch check:** `0` existing targets (`fominykh-1205.2174-synchrogame-budget` settles Problem 2 of the same paper; `volkov-2508.15655-conjB2` is on Černý threshold) and `0` hits in `novelty_grep.py` / `isitsolved_watch.py`.
- **2012–2026 Literature:** Checked all citers of `10.1142/S0129054113400170` and `10.1007/978-3-642-31606-7_14` plus web search for `"Road Coloring game"` — `0` complexity classifications or polynomial-time algorithms found.

## Screening Summary (`notes/attempt-1.md`, `notes/probe_road_game.py` PASS)

- Verified exact game-tree outcomes for $k = 2$ (`probe_road_game.py`):
  1. `Fig. 1` flip-flop (2 states): Bob wins (`False`).
  2. `Černý-3` cycle+loops `[(0,1),(1,2),(2,0)]`: Alice wins (`True`).
  3. 4-cycle with self-loops on every state `[(0,1),(1,2),(2,3),(3,0)]` (unlike the true Černý-4 digraph which has parallel edges `3->0, 3->0`): **Bob wins (`False`)** by pairing `{0,1}` and `{2,3}` to force `a = id`, `b = (0 1 2 3)`!
- Isolated structural properties for Pro attack: global $\Sigma$-permutation symmetry ($a \leftrightarrow b$ invariance), pass-move mechanics at $k = 2$ (1 choice + 1 forced edge per vertex), and 2-class imprimitive partition obstruction vs. pair-merging synchronization ($\mathbf{PSPACE}$ membership is immediate).
