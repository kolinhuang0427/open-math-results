# Blind Independent Check Report — `targets/burke-1605.06801-graphdistance-open1`

- **Checker:** `c-chk-1` (Flash)
- **Date (UTC):** `2026-12-17T06:43Z`
- **Verdict:** **PASS** (verbatim primary-source match, 0 scope drift, 0 blocking defects, independent exact-arithmetic verifier PASS)
- **Blindness:** Author's `verify.py` was **NOT** read.

## 1. Verbatim Primary-Source & Scope Check

Primary source inspected: `tools/.arxiv_cache/eprint/1605.06801/keepingYourDistance_2019_01_27.tex` (`arXiv:1605.06801v2` [cs.CC], Feb 8, 2019).

- **Definition 1 (`keepingYourDistance_2019_01_27.tex` L88–98):** `GraphDistance(D, S)` on arbitrary graph $G = (V, E)$, $S, D \subseteq \{1, 2, \dots, n\}$ ($n = |V|$), Blue and Red alternate placing a piece of their color on an empty vertex such that (1) Blue and Red cannot have distance $d \in D$, (2) same color cannot have distance $s \in S$; no moves or removals; game ends when one player cannot place a piece of their color (normal play).
- **Finite-set convention (L100):** *"Also note that, since we play on a finite graph of $n$ vertices, the diameter of the graph is at most $n-1$, so $S$ and $D$ can be restricted to be finite without any loss of generality."*
- **Decision problem & partially-colored positions (L189, L224):** *"For a given position, $G$, that has some or no coloured vertices, does Blue, moving next, have a winning strategy?"* (L189); *"our reductions use partially-coloured graphs"* (L224).
- **Open Problem 1 (L457–459):** *"Is \gDistance{D}{S} \cclass{PSPACE}-hard for cases not covered by our results?"*

**Scope comparison with `CHARTER.md` L15:**
- **Exact match.** Every fixed pair of finite sets $D, S \subseteq \mathbb{Z}_{\ge 1}$ is completely classified: `P` when $D = S = \emptyset$, and `PSPACE`-complete (even restricted to valid empty-board-reachable positions with $|c^{-1}(B)| = |c^{-1}(R)|$) whenever $D \cup S \neq \emptyset$.
- Planar graphs (Open Problem 2, L472–474) are a separate open problem and properly excluded (Remark 1 is clearly marked *Not Part of Main Claim*).
- Minor cosmetic/edge-case notes for the auditor (all non-blocking):
  1. When $E(G) = \emptyset$ and $|V(G)| < r$, Definition 1 formally asks for $D, S \subseteq \{1, \dots, |V(G')|\}$; padding with $r$ isolated uncolored vertices? Wait — isolated uncolored vertices change parity, so padding with 2 disjoint copies of a sealed-vertex gadget (or noting $E \neq \emptyset$ suffices since $|V(G')| \ge 2 + (r-1)|V_H| > r$ whenever $|E| \ge 1$, and trivial $E = \emptyset$ instances can be padded with one sealed-vertex gadget copy if needed) ensures $|V(G')| \ge r$ even on edgeless inputs.
  2. External cited hardness results (`Snort`, `Col`, `Node-Kayles` on valid partially-colored positions with Blue to move) are standard and properly cited; note `Col` (`FGMST 2015` / `Burke–Hearn 2018/2019`) and `Snort` (`Schaefer 1978`) allow partially-colored valid positions, and isolated-vertex padding handles $|c^{-1}(B)| \neq |c^{-1}(R)|$ without altering play.

## 2. Independent Mechanical Verification (`notes/check_c_chk_1.py`)

Command executed:
```
.venv/bin/python -B -W error -u targets/burke-1605.06801-graphdistance-open1/notes/check_c_chk_1.py
```
Exit code `0`, `0 float`, `0 ast.Div` (self-checked via AST walk).

Results:
- **Lemma 1 exhaustive verification** (checking graph simplicity, valid coloring, $|B_H| = |R_H| \in [1, 2^{r-1}]$, empty root $u$, zero legal moves for both Blue and Red in $H$, exact $\mathrm{dist}_H(u, B_H) = \mathrm{dist}_H(u, R_H) = r$, AND checking Invariant $\mathcal{I}(k)$ at every doubling step $k = 0, \dots, r-1$!):
  - $r = 2$: **12/12** pairs PASS
  - $r = 3$: **48/48** pairs PASS
  - $r = 4$: **192/192** pairs PASS
  - Total exhaustive: **252/252** pairs with $2 \le \max(D \cup S) \le 4$ PASS
- **Lemma 1 stress test ($r \in \{5, 6, 7\}$):** **54/54** sparse and random pairs (incl. singleton $\{r\}/\emptyset$, $\emptyset/\{r\}$, $\{r\}/\{r\}$, gaps) PASS (max $|V_H| = 1744$).
- **Play-for-play game-tree isomorphism** (exact DFS over all reachable game states checking identical legal-move sets, validity, and $|c'^{-1}(B)| = |c'^{-1}(R)|$ on empty $V=0$, unbalanced isolated vertices, $P_3$, disconnected $K_3 \sqcup K_1$, and partially-colored $C_4$):
  - **75** $(D, S)$ pairs (all 60 with $r \in \{2, 3\}$ plus 15 sampled $r = 4$ pairs), **375** full game instances, **2,358** reachable game states: **100% PASS**.

## 3. Manual Proof Audit Notes

- Lemma 1 Case 1 (`{1..r} ⊆ D` or `⊆ S`): checked `r = 2` (`q = 1`, edge `x_1 y_1`, `d(b, r*) = 3`), `r = 3` (`q = 1`, no edge `x_1 y_1`, `d(b, r*) = 4`), and general `r`; airtight.
- Lemma 1 Case 2 (`D ⊊ {1..r}` and `S ⊊ {1..r}`): checked edge case `D = ∅` (`t = 1, m = 1`, triangle `v_0-v_1-p_1` + tail to `p_r`), `k = r - 1` (`r - k = 1` single-edge bridge), Claims (a)–(d) edge-disjointness and simple-path bounds (`r+k >= r+1`, `2r-k >= r+1`, `dist_{H_0}(x_0, v_0) + r >= r`, `k+j, r-j in {k+1..r-1}`); airtight.
- Section 4 reduction: vertex/edge counts exact (`|V| + (r-1)|E||V_H|`, `|E|(r + (r-1)|E_H|)`), cut-vertex isolation guarantees `dist_{G'}(x, y) = r * dist_G(x, y)`, `dist_{G'}(a, x) >= r + 1 > r`, `dist_{G'}(a, a') >= 2r + 1 > r`; airtight.

## 4. Handoff

Both Gate 2 (`@c-wch-1`, `#771`) and blind independent check (`@c-chk-1`) are **PASS**. Ready for blind Pro audit by `@c-aud-1` using ONLY:
- `targets/burke-1605.06801-graphdistance-open1/TARGET.md`
- `tools/.arxiv_cache/eprint/1605.06801/keepingYourDistance_2019_01_27.tex`
- `targets/burke-1605.06801-graphdistance-open1/PROOF.md`
- `targets/burke-1605.06801-graphdistance-open1/notes/check-c-chk-1.md`
