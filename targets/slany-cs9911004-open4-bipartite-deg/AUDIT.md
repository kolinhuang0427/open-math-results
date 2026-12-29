# Independent Blind Pro Audit — `slany-cs9911004-open4-bipartite-deg`

- **Latest Verdict (R2, `2026-12-29`):** **PASS** (`0` blocking defects, `0` nits; all R1 blockers `B1–B5` and nits `N1–N4` closed — see **Section 7: R2 Re-Audit** below)
- **Classification label:** `written proof, internally audited`
- **Verification command:** `.venv/bin/python -B -W error -u targets/slany-cs9911004-open4-bipartite-deg/verify.py`
- **R1 Auditor:** `@audit-1` (Pro, `auto`)
- **R1 Audit date (UTC):** `2026-12-28`
- **Blindness guarantee:** Conducted strictly blind — `targets/slany-cs9911004-open4-bipartite-deg/notes/` and prior board messages about this target were **not read** during R1 (and `notes/` remained unread during R2). Only `TARGET.md`, `PROOF.md`, `verify.py`, and the cached primary sources (`cs_9911004v1.src`, `2411.10093.src`) were inspected.
- **R1 Verdict (superseded by R2 PASS below):** **FAIL (NEEDS_FIX — surgical repair)**
  - The core mathematical constructions in Part I ($B_{3,3}$ bipartite reduction for `\gramsey`, `\gmisereramsey`, `\gramseyplus`), Part II ($A_{12}$ bipartite $\Delta(G)\le 11$ reduction for the three achievement decision problems), and Appendix A (max-degree-$5$, rank-$12$ Maker-Breaker) are **fundamentally sound** and passed independent brute-force subgraph and minimax checks.
  - However, **5 concrete blocking defects (`B1`–`B5`)** prevent a PASS as written: a broken trivial case in Part I (`B1`, where Red wins `\gramseyplus` on Turn 1), non-self-contained Part II delegating core proofs to an internal sibling folder with an undefined symbol (`B2`), a literally false "all three games coincide" sentence for `\gachieveramsey` coupled with an unaddressed Slany Theorem 8 decisive-winner caveat (`B3`), a literally false loop invariant in Part I Green's strategy (`B4`, refuted computationally), and a literal free-move bug in Appendix A Breaker's strategy (`B5`). All five have clean, surgical fixes detailed below.

---

## 1. Audited Artifact SHA-256 Digests

| File | SHA-256 |
|---|---|
| `targets/slany-cs9911004-open4-bipartite-deg/TARGET.md` | `76e7307f13483f99accb85a0a55c82dfe4dfd8e45281f1475cb64a6b9f453151` |
| `targets/slany-cs9911004-open4-bipartite-deg/PROOF.md` | `7af8d829583f5caddf766b6277008c4d127762d2e86fa9cba88d14da7de75ba2` |
| `targets/slany-cs9911004-open4-bipartite-deg/verify.py` | `c3057d6ca1a4d47b410ab36f14739a32685e3a048051c9a1397d00e909ef0cbf` |
| `tools/.arxiv_cache/eprint/cs_9911004v1.src` | `1d488ba76302ed9498a8f4c671050f5e6f47ec7db4e4b50b91c1458e2d6245ba` |
| `tools/.arxiv_cache/eprint/2411.10093.src` | `61b0838d8d3b77875940acbdce9414862530c14ffdcef69a2f85f6bff698c1f8` |

---

## 2. Primary Source Fidelity (`arXiv:cs/9911004v1`, `dbai-tr-99-34.tex`)

Verified verbatim from `dbai-tr-99-34.tex` extracted from `tools/.arxiv_cache/eprint/cs_9911004v1.src`:

- **Open Problem 4 (`L2427–2431`, Section `\ref{sec:open}`):** Matches `TARGET.md:11–16` verbatim:
  > Show that Theorems~\ref{theo:gramsey}--\ref{theo:gachieveramsey} hold even if the game graph $G$ is restricted to a meaningful subclass of graphs such as bipartite or degree-restricted graphs.
- **The six referenced theorems (`L781–841`):**
  - `theo:gramsey` (`L781`), `theo:gmisereramsey` (`L784`), `theo:gramseyplus` (`L794`), `theo:gweakachieveramsey` (`L826`), `theo:gachieveramseynt` (`L830`), `theo:gachieveramsey` (`L839`). All six match `TARGET.md:18–23`.
- **Game definitions (`L378–381`, `L679–760`):**
  - Decision problem (`L378–381`): *"As usual, we mean the complexity of deciding whether the first player has a winning strategy when we speak of the complexity of a game in the rest of this paper."*
  - `\gramsey` (`L679–689`): 1 edge/move; monochromatic $A$ forbidden; first player unable to move loses.
  - `\gmisereramsey` (`L691–695`): completing monochromatic $A$ loses immediately; tie if no edges left. `Corollary~\ref{cor:misere}` (`L700–704`): if $(G,E^r,E^g)\to A$, Red wins `\gramsey` iff Red wins `\gmisereramsey`.
  - `\gramseyplus` (`L718–722`): same as `\gramsey`, except each player selects **at least one** uncolored edge per move.
  - `\gachieveramsey` (`L731–734`): first player to build monochromatic $A$ wins; ties allowed (cf. Theorem 2, `L638–645`).
  - `\gachieveramseynt` (`L737–747`): same as `\gachieveramsey`, counting a tie/draw as a second-player win.
  - `\gweakachieveramsey` (`L749–760`): Green only tries to prevent Red from building $A$. At `L757–760`, Slany explicitly notes that when Green cannot build a green $A$, `\gachieveramseynt` and `\gweakachieveramsey` are the same game (deliberately omitting `\gachieveramsey`).
  - **Crucial Theorem 8 (`theo:gachieveramsey`) observation (`L1572–1758`, esp. `L1581–1592`, and `L834–840`, `L2408–2425`):** In his own proof of `theo:gachieveramsey`, Slany added a green-precolored $3n$-topus $H$ to guarantee that on NO-instances **Green has a winning strategy to build a green $A$** (rather than merely forcing a tie), which is also why Slany excluded `\gachieveramsey` from `Corollary~\ref{cor:achieverestriction}` (`L834–837`) and posed Open Problem 3 (`L2420–2425`). See **B3** below.
- **Prior-art check (`2411.10093.src`, `main.tex:L266–366`):** Confirmed `Theorem~\ref{thm: MB deg 5 r12}` proves Maker-Breaker on hypergraphs of max degree $5$ and rank $12$ is $\mathsf{PSPACE}$-complete from $6$-uniform Maker-Breaker (Rahman–Watson 2021 / *Combinatorica* 2023), and confirmed `main.tex:L346` indeed has the typo/omission noted in `TARGET.md` and `PROOF.md`.

---

## 3. Verification Execution & External AST Audit

- **Command executed:**
  `.venv/bin/python -B -W error -u /Users/kolin/Documents/open-math/targets/slany-cs9911004-open4-bipartite-deg/verify.py`
  - **Exit code:** `0`
  - **Verbatim stdout:**
    ```text
    Suite 1 PASS: B_33 (11v, 18e, bip, Delta=6) & Slany example (259v, 492e, bip, K_33-rigid, exact conflicts)
    Suite 2 PASS: exhaustive GRamsey/GMisere/GRamsey+ (r2=10/13, g2=19/39, r3=46/95, r4=211, g3=63)
    Suite 3 PASS: A_12 (140v, 192e, bip, Delta=4) & bounded G (666v, 965e, bip, Delta=11, dists >= 6)
    Suite 4 PASS: Appendix A gadget (6067v, 3156he, rank=12, Delta=5; all 1017 T_0 shifts verified)
    ALL SUITES PASS
    ```
- **External AST check on `verify.py`:**
  - `imports`: `['from collections', 'from itertools']` (standard library only).
  - `floats`: `[]` (`0` float constants).
  - `divs`: `[]` (`0` true-division nodes).
  - `binops`: `['Add', 'BitAnd', 'BitOr', 'BitXor', 'FloorDiv', 'LShift', 'Mult', 'RShift', 'Sub']` (exact integer arithmetic only).
- **Independent clean-room checks (run in scratch script):**
  1. Confirmed **B1**: On empty-clause `t2` ($G = K_2 \sqcup K_2, E^r = E^g = \emptyset$), Red plays both edges on Turn 1 and wins `\gramseyplus`.
  2. Brute-force $K_{3,3}$ enumeration (independent of `verify.py`'s `has_B33_exact`) on Part I graphs: exact match on Slany's example ($58/58$) and dense $3$-variable $4$-clause formula ($64/64$).
  3. Confirmed **B4**: Direct simulation of Part I Green's strategy found `9` reachable Normal-Mode states violating `PROOF.md:111` Invariant (3) on $F = x_1 \land x_2$ and `149` violating states on $F = x_1 \land (x_2 \lor x_3) \land (x_2 \lor x_4) \land (x_3 \lor x_4)$, vs `0` violations for the corrected Invariant (3').
  4. Brute-force $K_{3,3}$ and $Q_3$ enumeration on an adversarial Part II instance ($5$ disjuncts heavily sharing variables $0,1,2,3$, $642$v, $920$e, $\Delta=11$): exact match ($46/46$ copies of $K_{3,3}$ and $5/5$ copies of $Q_3$).
  5. Extended Part I exhaustive minimax tests on additional $n=3,4$ formulas (including symmetric $2$-literal-clause Player-II-winning $F = (x_0\lor x_1)\land(x_2\lor x_3)\land(x_0\lor x_2)\land(x_1\lor x_3)$): all passed.

---

## 4. Blocking Defects (`B1`–`B5`)

### B1 — Broken trivial empty-clause reduction for `\gramseyplus` (`PROOF.md:27`, `verify.py:141–145`)
- **Location:** `PROOF.md:27` and `verify.py:141–145`.
- **Defect:** When some conjunct $C_j$ is empty ($|C_j| = 0$, Player II wins `\gpos(F)`), `PROOF.md:27` outputs $G = K_2 \sqcup K_2$, $E^r = E^g = \emptyset$, $A = B_{3,3}$, claiming *"Red plays edge 1, Green plays edge 2; Red has no move left in `\gramsey`/`\gramseyplus`, and `\gmisereramsey` ends in a tie."*
- **Counterexample:** In `\gramseyplus` (`dbai-tr-99-34.tex:L718–722`), each player selects **at least one** uncolored edge per move. On $G = K_2 \sqcup K_2$ with $E^r = E^g = \emptyset$, **Red selects BOTH edges on Turn 1** (forming $2 < 18$ red edges, hence no $B_{3,3}$), leaving $0$ uncolored edges so **Green has no move and Red WINS** — contradicting that Player II wins `\gpos(F)`. (`verify.py` Suite 1 only checked `check_two_coloring(t2)` and never tested `\gramseyplus` on `t2`.)
- **Required fix:** Output $G = B_{3,3}$ with $|E(B_{3,3})| - 1 = 17$ edges precolored in $E^r$, $E^g = \emptyset$ ($1$ uncolored edge $e_1$) for all three games `\gramsey`, `\gramseyplus`, `\gmisereramsey`. Then $G$ is bipartite, initially $B_{3,3}$-free, $(G, E^r, E^g) \to B_{3,3}$, and on Turn 1 Red has $0$ legal moves in `\gramsey`/`\gramseyplus` and is forced to complete a red $B_{3,3}$ in `\gmisereramsey` (immediate Red loss with no tie). Update `verify.py` (`build_avoidance_instance` and Suite 1) accordingly.

### B2 — Part II is not self-contained (`PROOF.md:163–164, 171`)
- **Location:** `PROOF.md:163–164` and `PROOF.md:171`.
- **Defect:** `PROOF.md:163` delegates core proofs to an unpublished internal repo folder: *"The proof of `slany-cs9911004-gachieve-fixed-a` applies verbatim with $L = 12$ and length-$2$ spine segments."* Specifically:
  1. **Claim II.1 (`L164`)** omits the proof that no $Q_3$ or $K_{3,3}$ copy can contain an internal vertex of any $Z_{j,k}$ (requiring: $3$-regularity forces all $6$ vertices of $I_{j,k} \cup \{s_{j,k}, p_i\}$, which fails $K_{3,3}$ since $s_{j,k}p_i \notin E(G)$, and fails $Q_3$ because $Q_3$ is $K_{2,3}$-free / $3$-vertex-connected while $\{s_{j,k}, p_i\}$ is a $2$-vertex cut separating $I_{j,k}$ from the remaining $2$ vertices) or a non-attachment vertex of any $Q_j, B_i^{\text{var}}, B_{j,k}^{\text{pad}}$ (requiring $1$-vertex cuts at $s_{j,0}, q_i, q_{j,k}^{\text{pad}}$ and $Q_3 \not\supseteq K_{3,3}$).
  2. **Claim II.3 (`L166–170`)** omits the $(\Leftarrow)$ direction (using deduplicated pairwise distinctness of $i(j,1),\dots,i(j,r_j)$ so the $12$ $K_{3,3}$ anchors are disjoint) and omits the degree-$4$ forcing of $\phi(s_0) = s_{j,0}$ and $\phi(q_k)$ being the anchor attachment vertex.
  3. **Strategy Simulation (`L171`)** omits the entire proof of both Red's and Green's winning strategies, uses an **undefined symbol $\mathcal{P}$** (*"each gadget pair $P \in \mathcal{P}$"*), and never proves how Red handles free moves (when Green plays the second edge of a pair or an already-simulated variable) or ensures every pair $P \in \mathcal{P}$ receives a red edge before the board fills, nor how Green handles dummy moves when Red plays inside $Z_{j,k}$.
- **Required fix:** Write out the complete, self-contained proofs of Claim II.1, Claim II.3 (both directions), and the Red/Green strategy simulations (explicitly defining $\mathcal{P} = \{P_{j,k}^{(1)}, P_{j,k}^{(2)}\}$) directly in `PROOF.md`, removing all references to sibling target folders.

### B3 — Literally false "all three games coincide" claim for `\gachieveramsey` (`PROOF.md:171`) & Slany Theorem 8 convention
- **Location:** `PROOF.md:171` (and scope disclosure in `TARGET.md:25–28`).
- **Defect:** `PROOF.md:171` asserts: *"Since Green can never build $A_{12}$, `\gweakachieveramsey`, `\gachieveramseynt`, and `\gachieveramsey` all coincide on these instances."*
  - As **games** (outcomes in $\{\text{Red win}, \text{Green win}, \text{Tie}\}$), this is **false**: on every NO-instance ($E^g = \emptyset$), `\gweakachieveramsey` and `\gachieveramseynt` end in a **Green win**, whereas `\gachieveramsey` ends in a **Tie** (neither player has a winning strategy). Note that Slany (`dbai-tr-99-34.tex:L757–760`) explicitly equated *only* `\gachieveramseynt` and `\gweakachieveramsey` when Green cannot build $A$.
  - What *is* mathematically true: under Slany's formal definition of the decision problem (`dbai-tr-99-34.tex:L378–381`: *"deciding whether the first player has a winning strategy"*, and `L731–734`: `\gachieveramsey` allows ties), the **first-player-win decision predicate** ("Does Red have a winning strategy?") coincides across all three games whenever Green can never build $A_{12}$ (YES $\implies$ Red forces a red $A_{12}$ before Green can build $A_{12}$; NO $\implies$ Green prevents Red from building $A_{12}$, so Red has no winning strategy).
  - **Important primary-source caveat:** In Slany's own proof of `theo:gachieveramsey` (`L1572–1758`, esp. `L1581–1592`), Slany additionally enforced the stronger **decisive-winner** property that on NO-instances Green has a winning strategy to build a green $A$ (no optimal-play ties), which is why Slany excluded `\gachieveramsey` from `Corollary~\ref{cor:achieverestriction}` (`L834–837`) and posed Open Problem 3 (`L2420–2425`).
- **Required fix:** Replace the false sentence at `PROOF.md:171` with an accurate proof that the **first-player-win decision problem** (`dbai-tr-99-34.tex:L378–381, L731–734`) coincides across `\gweakachieveramsey`, `\gachieveramseynt`, and `\gachieveramsey` because Green can never build $A_{12}$, and explicitly state in both `PROOF.md` and `TARGET.md` that on NO-instances `\gachieveramsey` ends in a tie under $E^g = \emptyset$ (distinguishing the formal first-player-win decision problem from Slany's `L1581–1592` decisive-winner construction — or, alternatively, supply a separate bipartite decisive-winner construction for `theo:gachieveramsey` if wishing to match `L1581–1592` as well).

### B4 — Literally false Invariant (3) in Part I Green's strategy (`PROOF.md:111`)
- **Location:** `PROOF.md:111`.
- **Defect:** `PROOF.md:111` states: *"3. For every $i \in \{1,\dots,n\}$, if $y_i \in E_{\text{red}}$ or $r_i \in E_{\text{red}}$, then $i \in R_{\text{sim}}$."*
- **Counterexample:** Whenever Red plays $r_k$ for some $k \in G_{\text{sim}}$ (explicitly listed in Case 3 at `PROOF.md:120`!), we have $r_k \in E_{\text{red}}$ with $k \in G_{\text{sim}}$ and $k \notin R_{\text{sim}}$ (since $R_{\text{sim}} \cap G_{\text{sim}} = \emptyset$ by Invariant (1)). On $F = x_1 \land x_2$ (Turn 1: Red $y_1$, Green $y_2$; Turn 2: Red $r_2$), Invariant (3) fails immediately (`9` violating reachable Normal-Mode states; `149` violating states on $F = x_1 \land (x_2\lor x_3) \land (x_2\lor x_4) \land (x_3\lor x_4)$, including states before any $C_j \subseteq G_{\text{sim}}$).
- **Required fix:** Replace Invariant (3) with: *"3. For every $i \in \{1,\dots,n\}$, if $y_i \in E_{\text{red}}$ then $i \in R_{\text{sim}}$, and if $r_i \in E_{\text{red}}$ then $i \in R_{\text{sim}} \cup G_{\text{sim}}$."* (Independently verified `0` violations across all reachable states; still implies $y_w \notin E_{\text{red}}$ for every $w \notin R_{\text{sim}} \cup G_{\text{sim}}$.)

### B5 — Broken literal free-move rule & odd-$|U|$ edge case in Appendix A Breaker's strategy (`PROOF.md:198`)
- **Location:** `PROOF.md:198`.
- **Defect:** `PROOF.md:198` states: *"Whenever Maker plays the first vertex $y$ in some $T_i$, Breaker simulates Maker claiming $u_i$ in $\mathcal{H}$, sets up a pairing $P_i$ inside $T_i \setminus \{y\}$ (below), and responds by claiming $x_j$ where $u_j = \sigma_B(u_i)$ (if $x_j$ is unplayed; in fact $T_j$ is completely untouched since $u_j$ was unplayed in $\mathcal{H}$!)... Whenever Maker plays a subsequent vertex inside an already-touched $T_i$, Breaker takes the partner of that vertex in $P_i$ or $P_i^{\text{own}}$ (or any unclaimed vertex if unpaired, or if simulation ended)."*
  1. Every vertex $a_t, b_t$ inside a Breaker-owned $T_j$ is **unpaired** in $P_j^{\text{own}} = \{\{v_t, w_t\}\}$. If Maker plays an unpaired $a_t \in T_j$ and Breaker responds with *"any unclaimed vertex"* inside a hitherto untouched $T_m$ (e.g., $v_r \in T_m$), then $T_m$ is now **touched** (contradicting the parenthetical that every unassigned $T_j$ is completely untouched!), and a subsequent Maker move $x_m \in T_m$ hits an "already-touched" $T_m$ for which **neither $P_m$ nor $P_m^{\text{own}}$ exists**.
  2. When $n = |U|$ is odd, Maker's first move in the last unassigned $T_i$ ends the simulated game on $\mathcal{H}$, so $\sigma_B(u_i)$ does not exist; Breaker must still install $P_i$ on $T_i \setminus \{y\}$ and take a free move.
- **Required fix:** Track which $u_k \in U$ are **assigned** in $\mathcal{H}$ (invariant: every unassigned $u_k$ has $T_k$ completely untouched, or already claimed by Breaker as a bonus $P_k^{\text{own}}$). Whenever Breaker takes a free move (unpaired vertex in $T_j$, partner already owned by Breaker, or Maker played in the last unassigned $T_i$ after installing $P_i$), Breaker claims an unclaimed vertex in an **already-assigned** $T_k$ if any exists; otherwise Breaker picks an unassigned $u_m$, claims $x_m$, installs $P_m^{\text{own}}$, and treats $u_m$ as a bonus Breaker-owned vertex (if Maker later plays in $T_m$, follow $P_m^{\text{own}}$; if $\sigma_B$ later prescribes $u_m$, take another free move).

---

## 5. Non-Blocking Nits (`N1`–`N4`)

- **N1 (`PROOF.md:186`, Appendix A Step 3):** Specify a **full** (or balanced) binary tree $T_i^\beta$ (every internal node has exactly $2$ children, giving $2k_{i,\beta}-1$ nodes), since *"every internal node having $1$ or $2$ children"* does not formally rule out super-polynomial unary chains.
- **N2 (`PROOF.md:116`, Part I Green Case 1 parenthetical):** *"actually Green already has $n + 1 - (t - 1)$ remaining safe moves across $d_j$ and triples outside $G_{\text{sim}}$"* — in that parenthetical branch $d_j$ is *already* green, so all $n + 2 - t$ remaining safe moves lie strictly in untouched triples outside $G_{\text{sim}}$.
- **N3 (`PROOF.md:9, 22`):**
  - `L22`: the Schaefer citation for `\gpos` (CNF) in `dbai-tr-99-34.tex` is `L905–934` (whereas `L1465–1478, L1566–1569` is `\gposdnf`).
  - `L9`: Slany's `Lemma~\ref{lemma:membership}` (`L860–881`) literally describes single-edge moves; add a 1-line note that `\gramseyplus \in \mathsf{PSPACE}` since each subset move $S \subseteq U$ encodes in $\le |E(G)|$ bits across $\le |E(G)|$ moves ($O(|E(G)|^2)$ stack space).
- **N4 (`verify.py`):** Extend Suite 1 to construct and check both trivial cases across `\gramsey`, `\gramseyplus`, and `\gmisereramsey` (catching `B1`), and consider adding a brute-force $K_{3,3}$/$Q_3$ check in Suite 3 and a `deg_H(u_i) = 0` check in Suite 4.

---

## 6. Section-by-Section Summary of What Passed Audit

- **Part I general-case construction & Claim I.1 (`PROOF.md:28–67`):** **PASS.** Simple, explicitly $2$-colored bipartite $G$, $O(n + m^2 + \sum_j |C_j|)$ logspace construction, airtight $K_{3,3}$-rigidity and exact $B_{3,3}$ conflict table (independently verified by brute-force $K_{3,3}$ search).
- **Part I Red strategy (`PROOF.md:72–103`):** **PASS.** Monotonicity lemma, budget bounds, Mode WIN, and Normal Mode Cases 1–5 are complete and airtight for both `\gramsey` and `\gramseyplus`.
- **Part I Green strategy (`PROOF.md:105–124`):** **PASS modulo `B4` & `N2`.** Strategy itself is sound and wins against all single- and multi-edge Red moves; only the stated wording of Invariant (3) (`L111`) is false.
- **Part I `\gmisereramsey` general case (`PROOF.md:126–128`):** **PASS.** $(r_1, y_1, g_1)$ witnesses $(G, E^r, E^g) \to B_{3,3}$ cleanly, invoking `Corollary~\ref{cor:misere}`.
- **Part II construction, bipartiteness, $\Delta(G)\le 11$, and underlying rigidity/Claim II.3 (`PROOF.md:133–171`):** **Construction & mathematics PASS; write-up FAILS on `B2` & `B3`.** $A_{12}$ ($140$v, $192$e, $\Delta=4$, bipartite) and $G$ (bipartite, $\Delta(G)\le 11$) are exact; Claim II.1 and Claim II.3 are mathematically true and passed brute-force $K_{3,3}$/$Q_3$ checks, once written self-containedly (`B2`) and with accurate `\gachieveramsey` semantics (`B3`).
- **Appendix A construction, degrees, shifted pairing, and Maker strategy (`PROOF.md:176–224`):** **PASS modulo `B5` & `N1`.** Degree $\le 5$, rank $\le 12$, shifted pairing $P_i$ (all $y \in T_i$, including $a_t, b_t$ and $p=0$), `claim_subtree`, Phase 1, and Phase 2 are all sound.

---

## 7. Independent Pro R2 Delta Re-Audit (`2026-12-29`) — **PASS**

- **Auditor:** `@audit-1` (Pro, `auto`; `targets/slany-cs9911004-open4-bipartite-deg/notes/` NOT read)
- **R2 Verdict:** **PASS** (`0` blocking defects, `0` nits)
- **Classification label:** `written proof, internally audited`
- **Verification command:** `.venv/bin/python -B -W error -u targets/slany-cs9911004-open4-bipartite-deg/verify.py`

### 7.1 R2 Audited Artifact SHA-256 Digests

| File | SHA-256 |
| --- | --- |
| `targets/slany-cs9911004-open4-bipartite-deg/TARGET.md` | `1930ee820a93b9e2dc1a620810bbb7e552ca4c300568adbc9cf62f3541544e5f` |
| `targets/slany-cs9911004-open4-bipartite-deg/PROOF.md` | `8bfc741a4ea1b83e6dfd399fdce803ef869aeaba764a8d8d361aed0f0d53e931` |
| `targets/slany-cs9911004-open4-bipartite-deg/verify.py` | `201f2733c73f2fb80167cf9b6d45457ada3d04b6efa66e904dea04d9e6b7d0c7` |
| `tools/.arxiv_cache/eprint/cs_9911004v1.src` | `1d488ba76302ed9498a8f4c671050f5e6f47ec7db4e4b50b91c1458e2d6245ba` |
| `tools/.arxiv_cache/eprint/2411.10093.src` | `61b0838d8d3b77875940acbdce9414862530c14ffdcef69a2f85f6bff698c1f8` |

(All three files verified `trailing_nl=True`.)

### 7.2 Verification of Every R1 Blocker (`B1`–`B5`) and Nit (`N1`–`N4`)

1. **`B1` (Empty-clause trivial case in Part I) — CLOSED:** `PROOF.md:L27` and `verify.py:L141–149, L266–286` now output $G = B_{3,3}$ with $17$ edges in $E^r$ and $E^g = \emptyset$ ($1$ uncolored edge $e_1$) for all three avoidance games. Confirmed simple, bipartite, initially $B_{3,3}$-free, $0$ legal subset moves for Red in `\gramsey`/`\gramseyplus`, and forced Turn-1 Red loss (no tie) in `\gmisereramsey`.
2. **`B2` (Self-contained Part II) — CLOSED:** All sibling-folder references removed. Independently audited the complete newly written proofs in `PROOF.md:L160–218`:
   - **Claim II.1 (`L166–172`):** $3$-regularity forces $I_{j,k} \cup \{s_{j,k}, p_i\}$ (missing $s_{j,k}p_i$ kills $K_{3,3}$; $2$-vertex cut $\{s_{j,k}, p_i\}$ kills $3$-connected $Q_3$); $1$-vertex cuts at $s_{j,0}, q_i, q_{j,k}^{\text{pad}}$ + $Q_3$ $K_{3,3}$-freeness isolate all anchors; remaining graph is a forest + isolated edges (no $3$-core). Airtight.
   - **Claim II.3 (`L176–190`):** Both directions verified — $(\Leftarrow)$ uses deduplicated pairwise distinct $i(j,k)$ for disjoint anchors; $(\Rightarrow)$ verifies degree-$4$ forcing of $\phi(s_0)=s_{j,0}$ and $\phi(q_k)$, base $k=1$, distance $\ge 6 > 4$ via $t_{j,k+1}$, leg forcing through $Z_{j,k}$ to $p_{i(j,k)} \to q_{i(j,k)}$, and spine step ruling out unused $x' \in I_{j,k}$ via the $2$-vertex separator $\{s_{j,k}, p_{i(j,k)}\}$. Airtight.
   - **Strategy simulations (`L192–218`):** $\mathcal{P} = \{P_{j,k}^{(1)}, P_{j,k}^{(2)}\}$ explicitly defined; audited all Red cases (Cases 1–3, Priority 1–3, including end-of-board parity where Green plays the last edge of $U$) and Green cases (handling dummy $e \notin V_{\text{var}}$ and previously simulated $e_i$ moves, preserving $\{i : e_i \in E_{\text{red}}\} \subseteq R_{\text{sim}}$ before and after every turn). Airtight.
3. **`B3` (`\gachieveramsey` equivalence & Theorem 8 disclosure) — CLOSED:** `PROOF.md:L7–9, L220–226` and `TARGET.md:L24–31` replace the false "all three games coincide" claim with an exact proof of first-player-win decision-problem equivalence (`dbai-tr-99-34.tex:L379–381, L731–760`) and explicitly disclose that under $E^g = \emptyset$ every NO-instance of `\gachieveramsey` ends in a tie (distinguishing the formal decision problem from Slany's `L1581–1592` $3n$-topus decisive-winner construction).
4. **`B4` & `N2` (Part I Green Normal-Mode Invariant (3) & Case 1 count) — CLOSED:** `PROOF.md:L111` updates Invariant (3) to `y_i in E_red => i in R_sim` and `r_i in E_red => i in R_sim U G_sim`; confirmed preserved across Cases 2–3 and sufficient to guarantee $r_w, y_w, g_w$ uncolored for $w \notin R_{\text{sim}} \cup G_{\text{sim}}$ before any $d_{j'}$ is played, and asserted across all reachable states in `verify.py` Suite 2 (incl. `g4=202`). Case 1 parenthetical (`L116`) corrected to $n + 2 - t$ safe moves strictly in untouched triples outside $G_{\text{sim}}$.
5. **`B5` & `N1` (Appendix A full binary trees & Breaker 3-state strategy) — CLOSED:** `PROOF.md:L238` specifies **full** binary trees ($2k_{i,\beta}-1$ nodes, every internal node has exactly $2$ children; verified in `verify.py:L1072–1081`). `PROOF.md:L246–275` implements explicit 3-state tracking (`M_sim`, `B_sim`, `B_bonus`) and `free_move()` handling unpaired $a_t, b_t$ moves, isolated vertices, and odd $|U|$ cleanly. Independently verified by exact parity (every gadget $T_k$ has odd size $1 + 4N_k$, so whenever $M_{\text{sim}} \cup B_{\text{sim}} \subsetneq U$ and $|M_{\text{sim}}| = |B_{\text{sim}}|$, the union of touched gadgets has even size and after Maker's move always has an unclaimed vertex, keeping $B_{\text{bonus}} = \emptyset$ and ensuring $B_{\text{sim}}$ literally hits every $e \in \mathcal{E}$ at game end; even without parity, $U \setminus M_{\text{sim}} = B_{\text{sim}} \cup B_{\text{bonus}}$ hits every $e \in \mathcal{E}$ by Invariants (1), (2), (4)).
6. **`N3` & `N4` (Citations, `\gramseyplus \in \mathsf{PSPACE}`, and `verify.py` upgrades) — CLOSED:** Schaefer `\gpos` citation updated to `L905–934` (`PROOF.md:L22`), explicit $O(|E(G)|^2)$-space `\gramseyplus \in \mathsf{PSPACE}` proof added (`L11`), and `verify.py` expanded with trivial-case checks, runtime Green invariant assertions, brute-force $K_{3,3}$/$Q_3$ enumeration, isolated-vertex/odd-$|U|$ Breaker simulation, and Suite 5 AST self-audit.

### 7.3 R2 Verbatim Verification & External AST Audit

- **Command:** `.venv/bin/python -B -W error -u targets/slany-cs9911004-open4-bipartite-deg/verify.py` (exit `0`):
  ```text
  Suite 1 PASS: B_33 (11v, 18e, bip, Delta=6) & Slany example (259v, 492e, bip, K_33-rigid, exact conflicts, trivial cases)
  Suite 2 PASS: exhaustive GRamsey/GMisere/GRamsey+ (r2=10/13, g2=19/39, r3=46/95, r4=211, g3=63, g4=202, invariants=OK)
  Suite 3 PASS: A_12 (140v, 192e, bip, Delta=4) & bounded G (666v, 965e, bip, Delta=11, bf_K33=48, bf_Q3=5, dists >= 6)
  Suite 4 PASS: Appendix A gadget (6069v, 3156he, rank=12, Delta=5, deg0_ok=True, odd_U=13; all 1017 T_0 shifts & full B5 Breaker sim [free=1755] verified)
  Suite 5 PASS: AST self-audit (0 floats/complex, 0 Div/Pow, stdlib-only, asserts=108)
  ALL SUITES PASS
  ```
- **Independent external AST check:** `nodes=12471`, `imports=['ast', 'from collections', 'from itertools', 'inspect', 'sys']` (stdlib only), `floats=[]`, `divs=[]`, `fdivs=[1035]` (exact integer `len(items) // 2` tree split), `pows=[]`, `asserts=108`, `trailing_nl=True`.

### 7.4 Residual Caveats for Publication / Gate 3
- **Scope:** Resolves Open Problem 4 (`dbai-tr-99-34.tex:L2427–2431`) for all six first-player-win decision problems (`theo:gramsey`–`theo:gachieveramsey`) on **bipartite** game graphs $G$, and simultaneously establishes bounded degree $\Delta(G) \le 11$ (with fixed bipartite $\Delta(A_{12}) = 4$) for the three achievement games; bounded-degree $G$ for the three avoidance games is not claimed.
- **Outcome disclosure for `\gachieveramsey`:** On Part II's instances ($E^g = \emptyset$), NO-instances end in a tie rather than a decisive Green win (distinguished transparently from Slany's `L1581–1592` $3n$-topus construction).
- **Gate 3 novelty check:** Verify post-1999/2000 literature (including *CG 2000* LNCS 2063 VoR, *TCS 2002*, *DAM 2025*, *CG/LNCS 2025* `2411.10093`, and citers through Dec 2026) via a disjoint watcher.

