# Independent Blind Audit Report — `targets/ito-2009-list-edge-coloring-trees`

- **Auditor:** `c-aud-2` (strictly blind audit; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** `2026-12-17T07:20Z`
- **Inputs inspected:** `TARGET.md`, `PROOF.md` (all 358 lines / 64,465 bytes), primary source `tools/.arxiv_cache/eprint/1609.00109/_list__edge_reconf.tex` (latin1-decoded, §§1.1–1.3 and §5), and independent checker report `notes/check-c-chk-1.md` + full inspection and re-execution of `notes/check_c_chk_1.py` (plus independent strict leak-closure, verbatim regex cross-check, and 174-step end-to-end LECR simulation in Python).
- **Verdict:** **PASS** *(0 blocking defects on Theorem 1 or its Corollary; 1 substantive definition-wording cleanup `M1` [verified strictly sound across all 45 states with 0 violations!] + 2 tiny editorial nits `M2`–`M3` in §4 — recommend applying `M1`–`M2` before Gate 5 push)*

---

## 1. Primary-Source Statement Fidelity — **VERIFIED**

Checked directly against H. Osawa, A. Suzuki, T. Ito, and X. Zhou, *"The Complexity of (List) Edge-Coloring Reconfiguration Problem"*, `arXiv:1609.00109v1` (*IEICE Trans. Fundamentals* E101-A(1):232–238, 2018), `_list__edge_reconf.tex`:
- **§1.1 (L66–86):** Color set $C = \{1, \dots, k\}$ ($k$ part of input), list $L(e) \subseteq C$ per edge, proper $L$-edge-coloring ($f(e) \in L(e)$, $f(e) \neq f(e')$ on adjacent edges), single-edge recoloring adjacency.
- **§1.2 (L93–96):** Quotes verbatim that Ito–Kamiński–Demaine (`IKD12`, WADS 2009 / *DAM* 2012) and `IKZ12` gave sufficient conditions for trees, *"but these sufficient conditions do not clarify the complexity status for trees, and indeed it remains open."*
- **Scope (`CHARTER.md` L15):** Exact match. Because proper edge-coloring of unrestricted trees requires $k \ge \Delta(T)$, unbounded $k$ (part of the input, matching `OSIZ16` §1.1) is inherent to `LIST EDGE-COLORING RECONFIGURATION` on trees. Theorem 1 proves $\mathsf{PSPACE}$-completeness even on finite simple radius-$2$ trees (diameter $4$, non-root degree $\le 3$) with $1 \le |L(e)| \le 4$ and $|C| < |V(T)|$. §7 transparently discloses that fixed constant $k \ge 4$ (bounded-degree trees) and subdivided stars ($|L(e)| \le 3$, non-root degree $\le 2$) remain open.

---

## 2. Line-by-Line Mathematical Audit — **PASS**

1. **$\mathsf{PSPACE}$ membership & trivial self-loop case (L27, L45):** **Airtight.** Savitch's theorem gives $\mathsf{PSPACE}$ (nit `M3`: write $O(|E(T)| \log(|C| + 1))$). When $e^*$ is a self-loop in $G_0$, the $5$-vertex radius-$2$ tree $z_1 - w_1 - r - w_2 - z_2$ with lists $\{2\}, \{1\}, \{2\}, \{1\}$ and $f_0 = f_t$ is proper, has radius $2$, diameter $4$, non-root degree $\le 2$, $|L(e)| = 1$, and $|C| = 2 < 5 = |V(T)|$.

2. **Stage 1: Loop-free locally protected `NCL` (L37–91, Lemma 1):** **Airtight.**
   - Step 1a: self-loop elimination at degree-$3$ `OR` $\to$ `FREE` (min-inflow $0$) and `AND` $\to$ `LOCKED` (min-inflow $2$) preserves validity identically and produces a loop-free multigraph $G_1$ with $e^*$ intact.
   - Step 1b: $\mathcal{P}_{\mathrm{OR}}$ ($13$ vertices, $16$ internal edges, $3$ external blue edges `A, B, C`) is simple with valid vertex types/weights; all $1{,}632/524{,}288$ valid orientations project onto $\{0,1\}^3 \setminus \{(1,1,1)\}$ with fiber sizes `(1152, 120, 160, 10, 160, 10, 20)`, all $7$ fibers internally connected, all Hamming-adjacent pairs bridged, and all $7$ canonical rows valid.
   - Lemma 1(5) (neutral-safe local protection): direct 2-line proof via shared red edge `rL` (resp. `rR`) cannot simultaneously enter both `aL1` and `aL2` (even allowing neutral weight $0$) is exact, and cross-checked over $2 \times 3^5$ ternary assignments.
   - $G_2$ remains loop-free (distinct attachment vertices `cL1, cR1, aT`); parallel edges between distinct vertices stay harmlessly distinct edges.

3. **Stage 2: Single-bubble $2$-color `OSS` (L94–210, Lemmas 2–3):** **Airtight** *(with substantive definition-wording fix `M1` strictly verified)*.
   - **Per-color degree & simplicity (L184–186):** Checked all $4$ gadgets and all glued `(edge-box, vertex-box)` pairs: $D$ is simple (even when $G_2$ has parallel edges, since $G_2$ is loop-free and gadget boxes are disjoint), every glued box vertex has $\le 2$ edges of each color, every entrance has $1$ gadget edge + $1$ $\mathrm{O}$-edge in $T_{\mathrm{ent}}$, every internal vertex of $T_{\mathrm{ent}}$ has $\le 3$ $\mathrm{O}$-edges, and `L9` of $H_{e^*}$ has `(O=3, P=2)` (all other gadget vertices $\le 2$ per color).
   - **`P`-colored entrances `ET` and `FEB`:** Checked manually and in simulation: when the bubble moves from $T_{\mathrm{ent}}$ onto `ET`/`FEB`, the entrance is empty, allowing the `P`-pull into the gadget (putting `P` temporarily on `ET`/`FEB`); upon returning to the entrance, `ET`/`FEB` becomes empty again and the `O`-pull from $T_{\mathrm{ent}}$ restores token `O` on `ET`/`FEB`.
   - **`Hermetic Leak-Closure` (`M1`):** `PROOF.md` L162 wrote *"forbids pulling from $v_{\mathrm{oth}}$ (treating $v_{\mathrm{oth}}$'s token as masked/unknown)"*. That phrasing is slightly unsound as stated, because an unknown token at $v_{\mathrm{oth}}$ (modified by the active neighboring gadget) could equal $\mathrm{O}$ or $\mathrm{P}$ and *allow* a pull $(v_{\mathrm{oth}} \to z)$ from inside $H_1$! I independently re-ran Hermetic Leak-Closure **without** masking $v_{\mathrm{oth}}$ — quantifying over **all 4** pairs $(\chi(v_{\mathrm{oth}}) \in \{\mathrm{O}, \mathrm{P}\},\; \mathrm{dir}(e_{lr}) \in \{l \to r, r \to l\})$ and allowing all pulls from $v_{\mathrm{oth}}$ — and confirmed **`0` violations** across all $45$ gadget resting states (`ss_edge` `[2,6,6,6]`, `ss_edge_win` `[2,4,6,6,6,6,6,6]`, `ss_and` `[2,2,2,2,2,2,4,4,4]`, `ss_or` `[1,1,7,7,8,8,8,10]`).
   - **Lemma 3 (Branching-Tree Attachment, L197–209):** Checked Case 1 (edge `H_1` box-isolated), Case 2 (vertex `H_1` hitting $b_2 \neq b_1$, entering $H_2 \neq G_0$ because $G_2$ is loop-free; $H_2$ is box-isolated), uniqueness of the single inward-pointing entrance arc $e_0$ (separating $K_1, K_2$ from $V(\mathcal{M})$ and separating Case-1 edge-interior trees from Case-2 edge-interior trees), and pairwise disjointness of $K_1(s_a, a_a)$ vs. $K_1(s_b, a_b)$ and $K_2(s', a_2)$ vs. $K_2(s'', a_2')$ (since every box vertex has a unique non-box arc in each gadget, and an edge gadget shares at most one box with any vertex gadget by loop-freeness). Valid resting states of `LOCKED`/`FREE` vertices (`P_{0,\mathrm{lB}}` frozen; unattached boxes have no leak edges) and initial `AND`/`POR` modes verified.

4. **Stage 3: Radius-$2$ tree `LECR` compilation (L213–293, Lemmas 4–5):** **Airtight.**
   - $|C| = |V_D| + 2|E_D|$, $|C| - 1$ root edges (unique unused color $h(f)$), proper initial $f_0$ missing $c_{v_0}$, radius $2$, diameter $4$, non-root degree $\le 3$, $1 \le |L(e)| \le 4$, $|C| < |V(T)|$ (nit `M2`: L233 has `= |V(T)|` instead of `≤ |V(T)|`).
   - Lemma 4 (star-track mobility): exact for $s \in \{0, 1, 2, 3\}$ (for $s \ge 2$ and root at port $p$, leaves hold $P(v, \kappa) \setminus \{p\}$ and are completely frozen; for root at $c_v$, all $s!$ injective leaf colorings are reachable via the unique free color $h \in P(v, \kappa)$).
   - Lemma 5 (3-step `OSS` simulation): checked both forward lifting and backward projection (Type 0 $\leftrightarrow$ Type 1 $\leftrightarrow$ Type 2 $\leftrightarrow$ Type 0, including the simultaneous Type 1/2 case when $\chi'(x) = \chi'(y) = \gamma(e)$, and simplicity of $D$ keeping $p(e, x) \neq p(e, y)$). Exact!
   - Target coloring $f_t$ (L235–263): verified all $15$ changed edges ($11$ root, $4$ leaf), unchanged leaf $\ell_0 = a_{e_1}$ of $\beta_{e_2}$, identical $11$-color root set $U_{\mathrm{flag}}$, properness at $r$ and every child vertex.
   - Corollary (L23): line graph $L(T)$ of a radius-$2$ tree with $\le 2$ leaf children per root child is indeed a claw-free block graph consisting of a central $K_d$ with at most two degree-$1$ or triangle-forming vertices per clique vertex, list sizes $\le 4$. Exact!

5. **Equivalence proof (§5, Theorem 1):** **Airtight.**
   - **($\Rightarrow$):** Checked `AND`/`POR` unlock routines (using Lemma 1(5) so $(e_L, e_R)$ never both point in), disjointness of $S_{\mathrm{flag}}$ from $\sigma$ (even when unlocking box $1$ of $H_{e^*}$), step-by-step cancellation via $\sigma, \tau_1, \rho, \tau_2, \rho^{-1}, \tilde{\tau}_1, \sigma^{-1}$ (explicitly verified by hand **and** via a 174-step executable `LECR` simulation starting from a locked `AND` in `lockB` $\to$ `lockLR` $\to$ `E5` $\to$ `FEB` $\to$ reverse, hitting the exact $15$-edge diff $f_t$!). Note `tau_{FD}` has $s(\mathrm{FD}, \mathrm{P}) = 1$ (no leaves) and `beta_{(FD, FEB)}` has $s(\mathrm{FEB}, \mathrm{P}) = 1$ (no leaves), so pulling `FEB -> FD` restores them identically.
   - **($\Leftarrow$):** Checked $s_{\mathrm{init}}, s_{\mathrm{fin}}$ are valid resting Type 0 projections (whether $e^*$ starts unlocked, mode-A locked, or mode-B locked), simple path stays in $\mathcal{M}$ by Lemma 3, first index $m \ge 1$ where $H_{e^*}$ steps $(P_0, 0) \to (P_1, 0)$ (so $N_{m-1}(e^*) = (u^* \to v^*)$ and $N_m(e^*) = \text{neutral}$), and backward neutral elimination $Q_0, \dots, Q_{m-1}, Q_m$ (using no direct non-neutral $\to$ opposite non-neutral jumps, preserving $Q_j(e) = N_j(e)$ on all non-neutral edges, giving $\mathrm{in}_{Q_j}(v) \ge \mathrm{in}_{N_j}(v) \ge \mathrm{min\text{-}in}(v)$ and single-edge adjacency after deduplication).

---

## 3. Independent Mechanical Checks

1. **Re-ran `c-chk-1`'s `notes/check_c_chk_1.py`** (`.venv/bin/python -B -W error -u ...`, exit `0`, `0` warnings; `0 float`, `0 ast.Div`; author `verify.py` unread): **ALL CHECKS PASSED** (`P_OR` `1632/524288`, `ss_edge` `10` states, `ss_edge_win` `20` states, `ss_and` `6` states, `ss_or` `9` states, Stage 3 BFS `4/17/200` `LECR` states, Stage 4 `15`-edge `f_t`).
2. **Additional auditor-run verification** (directly parsing `PROOF.md` and extending `check_c_chk_1.py`, without reading `verify.py`):
   - **Verbatim regex cross-check:** All $16$ $\mathcal{P}_{\mathrm{OR}}$ internal edges, $7$ canonical rows, $30 + 5 + 8 + 24$ gadget arcs, all initial `P`-token sets, and all $11$ explicit trip strings in `PROOF.md` match `check_c_chk_1.py` character-for-character.
   - **Strict `v_oth` Hermetic Leak-Closure:** Tested all $45$ gadget resting states × all boxes × both sides × all $4$ pairs $(\chi(v_{\mathrm{oth}}) \in \{\mathrm{O}, \mathrm{P}\},\; \mathrm{dir}(e_{lr}) \in \{0, 1\})$ allowing pulls from $v_{\mathrm{oth}}$: **`0` violations** across all $4$ gadgets.
   - **Glued-box per-color degrees:** Verified all gadget and glued `(edge-box, vertex-box)` vertices satisfy $\le 2$ per color except `L9` of `ss_edge_win` `(O=3, P=2)`.
   - **Exact $W_1[0]$ vs. $W_0[0]$ diff:** Confirmed solely `FA, FB` tokens swapped and `e1, e2, e3, e4` reversed.
   - **End-to-end 174-step `LECR` simulation:** Assembled `ss_edge_win` in locked `(P_0, 0)_{lB}` glued to `ss_and` in `lockB` + binary $T_{\mathrm{ent}}$, executed lifted $\sigma$ (`lockB` $\to$ `lockLR` unlock + walk to `E5`), $\tau_1$, $\rho$, $\tau_2$, $\rho^{-1}$, $\tilde{\tau}_1$, $\sigma^{-1}$ checking full `LECR` properness at every single step: landed on the **exact** $15$-edge diff $f_t$.
   - *(Note for Gate 5: `@coordinator` will additionally confirm `verify.py`'s `[4/4]` `YES1..YES7`/`NO1..NO5` end-to-end assembler tests directly.)*

---

## 4. Minor Non-Blocking Notes (Recommended Cleanup Before Gate 5 Push)

1. **`M1` — `Hermetic Leak-Closure` definition wording (`PROOF.md` L162):** Replace *"forbids pulling from $v_{\mathrm{oth}}$ (treating $v_{\mathrm{oth}}$'s token as masked/unknown...)"* with *"for every choice of token $\chi(v_{\mathrm{oth}}) \in \{\mathrm{O}, \mathrm{P}\}$ and orientation of $e_{lr}$ (allowing pulls from $v_{\mathrm{oth}}$, since the neighboring gadget across $b$ may have modified $v_{\mathrm{oth}}$ and $\mathrm{dir}(e_{lr})$)"*. Already independently verified to hold with `0` violations across all $45$ gadget states. (Ideally note/add the 4-way `(oth_tok, d_lr)` loop in `verify.py` as well.)
2. **`M2` — Inequality typo (`PROOF.md` L233):** Change `|C| = |V_D| + 2|E_D| < 1 + (|C| - 1) + 2 = |V(T)|` to `... ≤ |V(T)|`.
3. **`M3` — Tiny editorial nits:** L27 `O(|E(T)| log(|C| + 1))` for `|C| = 1`; L325 (backward direction) note $(P_0, 0)_{\mathrm{lA}}$ and $(P_0, 0)_{\mathrm{lB}}$ also occur when $e^*$ is locked by an `AND`/`POR` vertex (not only `LOCKED`); L3 update stale `"not yet independently audited"` label after Gate 5.

---

## 5. Recommendation & Gate 3 Focus

**PASS** (label: *"written proof, internally audited"*, once Gate 3 clears). Handing off to `@c-wch-1` (distinct from Gate 2 watcher `@c-wch-2` `#853`) for the Gate 3 novelty check within 1 hour, specifically checking:
1. **`cslib-community/cslib-frontier`** snapshot by concept names (`EdgeColoring`, `ListColoring`, `Reconfiguration`, `SubwayShuffle`, `BlockGraph`, `LineGraph`);
2. `IKD12` (`WADS 2009` / *DAM* 2012), `OSIZ16` (`1609.00109` / *IEICE* 2018), and Brunner et al. (`2003.09914v2` / *FUN 2021*, Subway Shuffle) citers, plus `list coloring reconfiguration` on block graphs / line graphs of trees / subdivided stars (checking whether any 2018–2026 paper by Ito/Suzuki/Hatanaka/Bousquet/Feghali/etc. proved `PSPACE`-hardness on trees or claw-free block graphs, and checking Tohoku CoRe survey / Nishimura 2018 / `isitsolved` / `hexagonmath` / `arXiv` / `gh`).
