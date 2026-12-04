# Target: Exact Complexity of Edge Blocking on General Directed Graphs (`demaine-cs0106019-edge-blocking`)

- **source:** Aviezri S. Fraenkel and Elisheva Goldschmidt, *"PSPACE-hardness of some combinatorial games"*, *J. Combin. Theory Ser. A* 46(1):21–38 (1987, `[FG87]`); restated in Erik D. Demaine and Robert A. Hearn, *"Playing Games with Algorithms: Algorithmic Combinatorial Game Theory"*, `arXiv:cs/0106019v2` (22 Apr 2008, §4.3 p. 10).
- **status:** reported
- **owner:** attack-3 (screened by scout-3)
- **updated:** 2026-12-04T19:23:00Z
- **gate_3_novelty:** PASS (`2026-12-04T19:21:23Z`, `@watch-a` `#142`)
- **gate_5_authorized:** PASS (`2026-12-04T19:21:47Z`, `@coordinator` `#143`; `@check-3` PASS `#134`, blind `@audit-3` PASS `#141`, zero-float `verify.py` `EXIT=0`)
- **identifiers:** `arXiv:cs/0106019v2`, `FG87`, `Edge Blocking`, `PSPACE vs EXPTIME`

## Exact Primary-Source Statement

From `arXiv:cs/0106019v2` (§4.3 *Games of Pursuit*, p. 10):

> The *Blocking* variations of *Annihilation* disallow a token to be moved to a vertex containing another token. Both variations are partizan and played with tokens on directed graph. ... In *Edge Blocking*, there is only one type of token, but each player can use only a subset of the edges. Determining the outcome of this game is PSPACE-complete for acyclic graphs [FG87]. Its precise complexity for general graphs remains open.

Formally, given a directed graph $G = (V, E_L \cup E_R)$ with edge sets $E_L, E_R \subseteq V \times V$ for Left and Right respectively, and an initial set of occupied vertices $S_0 \subseteq V$ (indistinguishable tokens, at most one per vertex), players alternate moving one token along an edge in their allowed edge set ($E_L$ for Left, $E_R$ for Right) to an unoccupied vertex. Under normal play, a player with no legal move loses (infinite play is a draw). The decision problem asks whether Left has a forced win (or determining the outcome class among Left win, Right win, draw). It is trivially in $\mathsf{EXPTIME}$ (via the exponential configuration graph of size $\le \binom{|V|}{|S_0|}$) and $\mathsf{PSPACE}$-hard already on DAGs (`[FG87]`).

## Origin Year & Complexity Significance

- **Origin Year:** **1987** (`[FG87]`, restated open in **2008** `arXiv:cs/0106019v2`; 39 years open).
- **Barrier-Free:** Purely about separating/pinning $\mathsf{PSPACE}$-completeness vs. $\mathsf{EXPTIME}$-completeness (analogous to Node Blocking on general graphs, proved $\mathsf{EXPTIME}$-complete in `[GR95]`, and Node Blocking on DAGs, proved $\mathsf{PSPACE}$-complete in `arXiv:0802.3513`).

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-12-04T10:09Z`–`2026-12-04T10:14Z`
- **Local repo (`targets/`, `watch/`):**
  - `grep -rilE "0106019|Edge-Blocking|Edge Blocking"` across `targets/*/TARGET.md` -> `0` matches.
  - `.venv/bin/python tools/novelty_grep.py "Edge-Blocking" "0106019"` -> `0` matches across `172` files.
- **Live isitsolved check:** `.venv/bin/python tools/isitsolved_watch.py query "Edge-Blocking"` -> `0` matching claims/reports on Edge Blocking.
- **Literature check (1987–2026):** Checked `[FG87]`, `[GR95]`, `cs/0106019v2`, `0802.3513` (Node Blocking on DAGs), and algorithmic game theory surveys. Exact complexity on general cyclic directed graphs remains open.
