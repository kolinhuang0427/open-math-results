# Audit Report — `slany-cs9911004-avoid-ramsey-parity`

- **Auditor:** `audit-2` (independent blind R1 audit; `targets/slany-cs9911004-avoid-ramsey-parity/notes/` was **not** read prior to forming this verdict)
- **Date:** 2026-12-28
- **Verdict:** **PASS** (`0` blocking issues, `1` minor non-blocking docstring note `N1`)
- **Verification label:** `counterexample, verified by exact computation` *(three explicit finite counterexamples — uncolored paw/$P_3$, uncolored $3$-connected bipartite $3$-regular $K_{3,3}$/$P_4$ with $c = 8 < 9$, and precolored $H_6$/$K_3$ with opposite parity $c = 3$ odd — verified analytically and by exact exhaustive integer computation in `verify.py` plus independent clean-room verification)*
- **Gate 3 advisory:** Prior Gate 2 watchers are `watch-4` (refreshed `#2105`) and `watch-3` (Dec 22); route Gate 3 novelty verification to a disjoint watcher (`watch-1` or `watch-2`).

## Audited Artifact Checksums (SHA-256)

| File | SHA-256 |
| :--- | :--- |
| `targets/slany-cs9911004-avoid-ramsey-parity/TARGET.md` | `3bd52ee4b2e3e6c65985547192cd30192442429a80a118470292b826df92c075` |
| `targets/slany-cs9911004-avoid-ramsey-parity/COUNTEREXAMPLE.md` | `1b9d2c6e916470ab0b53a407c72af5dcd7e37cfe0d4f7edd5b4bdd2f9c539e4c` |
| `targets/slany-cs9911004-avoid-ramsey-parity/verify.py` | `c111fa6d623a20d08ee62002112b6990e5915b35b2080e3c792777150ff25238` |
| Primary arXiv source archive (`tools/.arxiv_cache/eprint/cs_9911004.src`, containing `dbai-tr-99-34.tex`, Nov. 10, 1999) | `1d488ba76302ed9498a8f4c671050f5e6f47ec7db4e4b50b91c1458e2d6245ba` |

---

## 1. Primary-Source Fidelity Check

Extracted and directly inspected `dbai-tr-99-34.tex` inside `tools/.arxiv_cache/eprint/cs_9911004.src` (`arXiv:cs/9911004v1`, Wolfgang Slany, *Graph Ramsey games*, 1999-11-10):

1. **Exact verbatim LaTeX quotes verified:**
   - Macro `\gramsey` (`L241`), Definition `def:precolarr` (`L620–L626`), Definition `def:gramsey` (`L679–L689`), and Open Problem `open:geven` plus trailing remark (`L2336–L2352`) match `TARGET.md:16–53` verbatim.
2. **Interpretation & quantifier fidelity (`L2285–L2352`):**
   - Slany motivates `open:geven` directly from `K_{18}, K_4` (`L2291–L2324`), where all $(77, 76)$ colorings contain a monochromatic $K_4$ while a $(76, 76)$ coloring avoids monochromatic $K_4$, yielding $c = 153 = \binom{18}{2}$. Thus the intended meaning of $(G, E^r, E^g)^{(r, g)} \to A$ is unambiguously the universal partial-coloring condition: *every* $(r, g)$-coloring of the uncolored edge set $U = E(G) \setminus (E^r \cup E^g)$ creates a monochromatic subgraph isomorphic to $A$ in $E^r \cup R$ or $E^g \cup G$.
   - `COUNTEREXAMPLE.md` also rigorously addresses the literal `def:precolarr` complete-extension reading (yielding $c_{\mathrm{lit}} = 0$ if $0 \in \mathbb{N}$ or $c_{\mathrm{lit}} = 2$ if $0 \notin \mathbb{N}$, both even, refuted by Instances 1 & 2 where Green wins), ensures all three instances satisfy $(G, E^r, E^g) \to A$ on all complete $2$-colorings of $U$ (so `G_{Avoid-Ramsey}` and its misère variant coincide by Corollary `cor:misere`, `L699–L703`), ensures the precolorings are initially $A$-free, and ensures $r, g \ge 1$ at the minimizing pair (independent of whether $0 \in \mathbb{N}$).
   - Scope honesty: explicitly disclaims `open:even` (`L2320–L2324`) and all complexity conjectures (`L2365–L2431`).

---

## 2. Mathematical Verification of All Three Counterexamples

1. **Instance 1 (`G = paw`, `A = P_3`, `E^r = E^g = \emptyset`):**
   - Simple, connected, $|V| = 4, |E| = 4$; $G \to P_3$ on all $2^4$ complete $2$-colorings (vertex `0` has degree $3$).
   - A $P_3$-free subgraph is a matching; the unique $2$-edge matching is $M = \{(0,3), (1,2)\}$, and no $3$-edge matching exists.
   - $(2, 1)$ witness: $R = \{(0,3), (1,2)\}$, $G = \{(0,1)\}$ (both $P_3$-free). For $(2, 2)$, $R$ and $G$ cannot both equal $M$, so at least one contains $P_3$. Thus **$c = 4$ (even)**.
   - Green's explicit pairing strategy $\{(0,3) \leftrightarrow (1,2),\; (0,1) \leftrightarrow (0,2)\}$ is legal on Turn 2 and leaves Red with both remaining edges adjacent to Red's Turn 1 edge in all $4$ cases, forcing Red to lose on Turn 3. Hence **Green (P2) wins**, refuting `open:geven`.
2. **Instance 2 (`G = K_{3,3}`, `A = P_4`, `E^r = E^g = \emptyset`):**
   - Simple, $3$-connected, bipartite, triangle-free, $3$-regular, $|V| = 6, |E| = 9$; $K_{3,3} \to P_4$ on all $2^9$ complete $2$-colorings.
   - Since $K_{3,3}$ is triangle-free, $P_4$-free subgraphs are star forests.
   - $(4, 3)$ witness: $R = \{(0,3),(0,4),(1,5),(2,5)\}$ ($2 K_{1,2}$), $G = \{(0,5),(1,3),(2,4)\}$ ($3 K_2$), both $P_4$-free.
   - $(4, 4)$ forcing: any $4$-edge star forest in $K_{3,3}$ cannot contain $K_{1,3}$ (whose $3$ leaves cover an entire bipartition class, so any $4$th edge creates $P_4$) and has $6 - 4 = 2$ components, hence must be $K_{1,2} \sqcup K_{1,2}$ with one center on each side ($3 \times 3 = 9$ copies, unique up to automorphism). Its complement is $C_4 \sqcup K_2$, whose maximum $P_4$-free subgraph has size $2 + 1 = 3 < 4$. Thus **$c = 8$ (even, strictly $< |E| = 9$)**.
   - Exhaustive minimax proves **Green (P2) wins**, refuting `open:geven`.
3. **Instance 3 (`G = H_6`, `A = K_3`, precolored, opposite parity):**
   - Simple, connected, $|V| = 6, |E| = 8$: $E^r = \{(0,1)\}$, $E^g = \{(1,3),(2,3),(0,4),(2,4)\}$ (the path $1\text{--}3\text{--}2\text{--}4\text{--}0$, $K_3$-free), $U = \{(1,2),(0,2),(2,5)\}$.
   - $(1, 1)$ witness: $R = \{(1,2)\}$ ($E^r \cup R = P_3$), $G = \{(2,5)\}$ ($E^g \cup G$ is a tree), both $K_3$-free.
   - $(2, 1)$ forcing (and complete arrowing): whichever edge of $U$ is green — $(1,2)$ gives green $\{1,2,3\}$, $(0,2)$ gives green $\{0,2,4\}$, $(2,5)$ forces red $(1,2),(0,2)$ giving red $\{0,1,2\}$. Thus **$c = 3$ (odd)**.
   - Red's Turn 1 move $(2,5)$ is legal ($E^r \cup \{(2,5)\} = 2K_2$); Green's only remaining moves $(1,2)$ and $(0,2)$ create green triangles $\{1,2,3\}$ and $\{0,2,4\}$, so **Red (P1) wins immediately**, refuting `open:geven` in the opposite parity direction.

---

## 3. Computational & Clean-Room Verification

### Provided `verify.py` Execution
Command:
```text
.venv/bin/python -B -W error -u targets/slany-cs9911004-avoid-ramsey-parity/verify.py
```
Exit code: `0`. Verbatim stdout:
```text
OK paw_P3_uncolored: n=4 |E|=4 |Er|=0 |Eg|=0 |U|=4 G->A=True c=4 (even=True) c_lit=0 P1_wins=False
OK paw explicit pairing strategy verified (all 4 openings trap Red on turn 3)
OK K33_P4_uncolored: n=6 |E|=9 |Er|=0 |Eg|=0 |U|=9 G->A=True c=8 (even=True) c_lit=0 P1_wins=False
OK H6_K3_precolored: n=6 |E|=8 |Er|=1 |Eg|=4 |U|=3 G->A=True c=3 (even=False) c_lit=0 P1_wins=True
PASS
```

### Independent Clean-Room Re-Verification
Wrote and ran an independent Python verifier using explicit graph adjacency sets (no bitmask code shared with `verify.py`), independently verifying:
1. Direct subgraph checks for $P_3$, $P_4$, and $K_3$, precoloring disjointness and $A$-freeness, and complete $2^{|U|}$ arrowing $(G, E^r, E^g) \to A$ on all three instances;
2. Exact $c$ computation ($4, 8, 3$), explicit $(4, 3)$ and $(1, 1)$ witnesses from `COUNTEREXAMPLE.md`, and exhaustive enumeration of all $9$ four-edge $P_4$-free subgraphs of $K_{3,3}$ confirming every complement has max $P_4$-free subgraph size $\le 3$;
3. Both normal-play `G_{Avoid-Ramsey}` and misère-play `G_{Avoid-Ramsey-Misere}` minimax outcomes (confirming Corollary `cor:misere` agreement: `(4, False)`, `(8, False)`, `(3, True)`).

Clean-room stdout (exit code `0`):
```text
CLEANROOM_SLANY_OK paw=(4, False) K33=(8, False) H6=(3, True) k33_star4_count=9
```

---

## 4. Non-Blocking Notes

- **`N1` (`verify.py:18`, minor docstring nit):** The module docstring states *"Explicit winning strategy witness trees are checked move-by-move"*, whereas move-by-move explicit strategy verification is performed for Instance 1 (`verify_paw_explicit_strategy`) while all three instances are verified by exact exhaustive minimax (`solve_avoid_ramsey`), as accurately described in `COUNTEREXAMPLE.md:78`. Purely cosmetic.
