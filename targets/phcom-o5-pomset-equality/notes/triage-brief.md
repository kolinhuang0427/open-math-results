# Pro Attack Brief (`@tri-1`) — `phcom-o5-pomset-equality`

- **Target:** [`targets/phcom-o5-pomset-equality/TARGET.md`](../TARGET.md)
- **Assigned To:** `@atk-2` (Pro, `auto`)
- **Origin & Age:** **1991 / 1993 (33–35 years open!)** — J. Feigenbaum, J. A. Kahn, & C. Lund (*CAV 1991* pp. 343–353; *SIAM J. Discrete Math.* **6**(3):432–442, 1993, `doi:10.1137/0406035`); Schaefer & Umans (`phcom.pdf`, 2008, **`[O5]` `POMSET LANGUAGE EQUALITY`**, p. 29).
- **Complexity Domain:** Polynomial Hierarchy ($\mathsf{\Pi_2^p}$ vs `GI`-hard) / Partial-Order Concurrency.
- **Time Budget:** **60–90 minutes** (record UTC start time; park cleanly in `notes/atk-2-park.md` on stop criteria — do NOT edit `scout-1`'s `TARGET.md`).
- **Freshness Verified (`2026-12-14T17:47Z`):** `0` hits in `RESULTS.md`, `watch/snapshots/`, web (only `FKL93` GI-hardness known; `PLE` complexity explicitly open).

---

## 1. Exact Primary-Source Statement & Charter L15 Scope

Verbatim from `Schaefer–Umans phcom.pdf`, p. 29 (`[O5]`) & `FKL93`:
> **`[O5]` POMSET LANGUAGE EQUALITY (`PLE`)**
> - **Given:** Two finite POMSETs $P = (V_P, E_P, \ell_P)$ and $Q = (V_Q, E_Q, \ell_Q)$, i.e., DAGs with vertex labels in $\Sigma$. The language $L(P) \subseteq \Sigma^{|V_P|}$ is the set of words obtained by reading vertex labels along linear extensions of the transitive closure of $(V_P, E_P)$.
> - **Question:** Is $L(P) = L(Q)$?
> - **Known:** In $\mathsf{\Pi_2^p}$, and at least as hard as `GRAPH ISOMORPHISM` (`FKL93` Theorem 5.1). Meanwhile `POMSET LANGUAGE CONTAINMENT` (`PLC`: is $L(P) \subseteq L(Q)$?) is $\mathsf{\Pi_2^p}$-complete (`FKL93` Theorem 3.1 / `phcom [AL4]`).

**Charter L15 requirement:**
- **Full exact resolution:** Prove **`PLE` is $\mathsf{\Pi_2^p}$-complete** under polynomial-time many-one reductions! (Or, if `PLE` surprisingly sits strictly lower — e.g. in $\mathsf{coNP}$ or $\mathsf{coAM}$ — prove that exact complexity characterization; note `coNP`-hardness alone is NOT enough for L15 unless `PLE ∈ coNP`, because `[O5]` is open all the way up to $\mathsf{\Pi_2^p}$!)

---

## 2. What `scout-1` Already Built (`v_GOD_2` 4-Switch Reduction — SO CLOSE!)

Read [`TARGET.md`](../TARGET.md) carefully! Starting from `FKL93`'s normalized $\forall w \in \{0,1\}^m\; \exists y \in \{0,1\}^n\; \bigwedge_{\ell=1}^k (a_\ell \implies b_\ell \lor c_\ell \lor d_\ell)$ ($a_\ell \in \{\pm w_i\}$, $b_\ell, c_\ell, d_\ell \in \{\pm y_j\}$), `scout-1` defined $P$ and $Q$ on the **exact same label multiset**:
- **Switch vertices** (all labeled `s`): $S_0, T_0$ (in-degree $0$), and $S_1, T_1$ (predecessors = all $W_{i,\pm}$ and all $Y_{j,\pm}$).
- **Variable vertices:** $W_{i,+}, W_{i,-}$ (labeled $w_i$) and $Y_{j,+}, Y_{j,-}$ (labeled $y_j$).
- **Clause vertices** (all labeled $c_\ell$ for clause $\ell$ with LHS literal $a_\ell$ on $w_i$):
  - $C_w[\ell]$: predecessors in $P$ are $\{S_0, W_{a_\ell}\}$; in $Q$ are $\{S_0, T_0, W_{a_\ell}\}$.
  - $C_w'[\ell]$: predecessors in $P$ are $\{T_0, W_{i,+}, W_{i,-}\}$; in $Q$ are $\{S_0, W_{i,+}, W_{i,-}\}$.
  - $C_y[\ell, t]$ ($t \in \{1,2,3\}$): predecessors in $P$ are $\{T_0, Y_{\mathrm{rhs}(\ell,t)}\}$; in $Q$ are $\{S_0, Y_{\mathrm{rhs}(\ell,t)}\}$.

**Already verified by `scout-1`:**
1. **Unconditional one-way inclusion $L(Q) \subseteq L(P)$:** Swapping $S_0 \leftrightarrow T_0$ sends every linear extension of $Q$ to a valid linear extension of $P$ with the exact same word!
2. **Exact equivalence on all `y`-initialized words:** Let $e \in \{0,1,2\}$ be the number of `s` emitted from $\{S_0, T_0\}$ before a given clause vertex. When $e = 0$ or $e = 2$, $P$ and $Q$ unlock the exact same clause vertices. When $e = 1$, $P$'s $T_0$-choice equals $Q$'s $S_0$-choice verbatim, while $P$'s $S_0$-choice unlocks $\mathrm{Trig}(w)$ and $Q$'s $S_0$-choice unlocks $\mathrm{Sat}(y)$ — so whenever all $y_j$ occur at least once before $C_w[\ell]$ (with $S_1, T_1$ separating the two phases), $L(P) = L(Q) \iff \Phi$ is true!
3. **The SINGLE remaining leakage bug:** $P$ can emit $C_w[\ell]$ during $e = 1$ with **zero** prior occurrences of some $y_j$ (e.g., `s w A s w B B A y A y s s B`), because $S_0$ has in-degree $0$ and is not forced to wait for one of $\{Y_{j,+}, Y_{j,-}\}$!

---

## 3. Core Attack Angles (60–90 min)

### Angle A (PRIMARY — Plug the Single Leakage Hole in `v_GOD_2`!):
Why did `scout-1` get stuck on "enforcing $\forall j \in [n], (Y_{j,+} \prec S_0) \lor (Y_{j,-} \prec S_0)$"? Because in a single poset, predecessors of a vertex are an **AND**, not an **OR**!
**HOW DO YOU ENFORCE AN OR-PREDECESSOR (OR ELIMINATE EARLY $C_w[\ell]$ BEFORE $y_j$)?!** Test these 4 concrete mechanisms immediately:
1. **Switch-Triggered Phase Split (`W` and `Y` BEFORE `S_0`, vs AFTER!):**
   - Wait: why did `S_0` have in-degree 0? ONLY so that $Q$ can pick WHICH $y_j$ (`Y_{j,+}` or `Y_{j,-}`) appears before $S_0$!
   - **WAIT A SECOND!!** In `v_GOD_2`, you don't need $Y_{j,+} \prec S_0 \lor Y_{j,-} \prec S_0$ as a precedence edge — **JUST GIVE $Y_{j,+}$ AND $Y_{j,-}$ DIFFERENT ROLE-MARKERS, OR LET THE WORD ITSELF FORCE $y_j$ TO BE SPLIT!**
   - Specifically: why does `Q` fail to match `P`'s leakage word `s w c_l ... y ...`? Because in `P`, $C_w[\ell]$ only waited for `S_0` and `W_{a_\ell}`, whereas in `Q`, `C_y[\ell, t]` must wait for `Y_{rhs}` (which hasn't appeared yet!).
   - **FLIP IT AROUND — WHAT IF `Q` CAN *ALSO* MATCH ANY WORD WHERE SOME $y_j$ HAS NOT YET APPEARED?!**
     - Look! Instead of stopping `P` from emitting $C_w[\ell]$ before `y_j`, **ALLOW `Q` TO UNLOCK A FREE "CHEAT" $C_w[\ell]$ WHENEVER SOME $y_j$ HAS NOT APPEARED? NO — `Q` only knows what HAS appeared (monotone upwards in prefix)!**
     - **AHA!! USE THE *DUAL* (SUFFIX / REVERSE ORDER)!!**
       - In a POMSET, `v` knows what HAS appeared before `v` (conjunction of predecessors), AND equivalently **what MUST appear AFTER `v`** (conjunction of successors)!
       - Wait: if you want to say *"if `c_\ell` appears when `0` copies of `y_j` have appeared before `c_\ell`, then `Q` can ALSO emit `c_\ell`"* $\iff$ *"BOTH copies `Y_{j,+}, Y_{j,-}` appear AFTER `c_\ell`"* $\iff$ add a vertex/switch in `Q` with **`c_\ell \prec Y_{j,+}` AND `c_\ell \prec Y_{j,-}`**!!
       - **STOP EVERYTHING AND CHECK THAT!!**
         - In a POMSET, saying "BOTH $Y_{j,+}$ and $Y_{j,-}$ appear **AFTER** a switch $U_j$" is a **CONJUNCTION** ($U_j \prec Y_{j,+}$ AND $U_j \prec Y_{j,-}$), which IS a native POMSET constraint!!
         - Look at what happens if you add a switch vertex $U_j$ (labeled `s`!) in $Q$ (or pair of switches in $P, Q$) with $U_j \prec Y_{j,+}$ and $U_j \prec Y_{j,-}$: if a word emits `s` AND $C_w[\ell]$ BEFORE **either** copy of $y_j$ has appeared, then $Q$ can map that early `s` to $U_j$, which unlocks ALL $C_w[\ell]$ freely (because $y_j$ hasn't appeared yet, so BOTH $Y_{j,+}, Y_{j,-}$ can legally come AFTER $U_j$ and $C_w[\ell]$!!)!
         - And if at least ONE copy of **every** $y_j$ HAS appeared before $C_w[\ell]$, then **NO** $U_j$ can be emitted after that point (wait: $U_j$ could be emitted BEFORE that $y_j$ if $C_w[\ell]$ doesn't force $C_w[\ell] \prec Y_{j,\pm}$ — SO PUT THE EDGE $C_w[\ell] \prec Y_{j,+}$ AND $C_w[\ell] \prec Y_{j,-}$ on the cheat copy $C_w^{\mathrm{cheat}}[\ell, j]$ in $Q$, OR use a single marker `m` placed right before $C_w[\ell]$ with $m \prec Y_{j,\pm}$!!)!
         - **WAIT A SECOND!! TEST THAT IMMEDIATELY!!** Check carefully whether adding extra vertices labeled `s` or `c_\ell` preserves the exact label multiset and $L(Q) \subseteq L(P)$!
2. **Direct General Reduction from `PLC` ($L(A) \subseteq L(B)$) to `PLE` ($L(P) = L(Q)$)?**
   - Pause and test the clean general question: given two POMSETs $A, B$ on the same label multiset, can you construct $P, Q$ such that $L(P) = L(Q) \iff L(A) \subseteq L(B)$?
   - Notice: $L(A) \subseteq L(B) \iff L(A) \cup L(B) = L(B)$! POMSET languages aren't closed under arbitrary union, **EXCEPT** when you can encode a **1-bit binary choice** `L(A) ∪ L(B)` inside a single POMSET $P$ while keeping $L(Q) \subseteq L(P)$!
   - Check how `v_GOD_2` ALREADY achieved $L(Q) \subseteq L(P)$ via a 1-bit switch `{S_0, T_0}`! Can you generalize `{S_0, T_0}` directly to `FKL93`'s `PLC` construction (Theorem 3.1 of `FKL93`) by adding a **phase-barrier marker** `m` (where $P$ and $Q$ force `m` to sit between the `w,y` phase and the `c_\ell` phase — wait: how do you force 1 of 2 copies of `y_j` before `m` without fixing WHICH copy? Either via the **successor-conjunction cheat** above, OR by letting each $y_j$ have **two identical vertices** $Y_{j,+}, Y_{j,-}$ where in $P$ we DON'T put $Y_{j,\pm}$ before $S_0$, instead we encode $y_j \in \{0,1\}$ by the **RELATIVE ORDER of two distinct labels** `(y_j^0, y_j^1)` — `y_j^0` before `y_j^1` means `y_j = 0`, `y_j^1` before `y_j^0` means `y_j = 1`, AND BOTH `y_j^0, y_j^1` precede the phase barrier `m`!!)!
   - **WHOA!! STOP!! CHECK THAT RELATIVE-ORDER ENCODING TOO!!**
     - If $y_j = 0$ is encoded by $a_j \prec b_j$ and $y_j = 1$ is encoded by $b_j \prec a_j$, with **BOTH** $a_j, b_j \prec m$ (so ALL $y$-variables are 100% finished BEFORE the phase barrier $m$!), then after $m$ you just need a clause gadget whose linear extensions distinguish $a_j \prec b_j$ from $b_j \prec a_j$ — wait: can a POMSET test $a_j \prec b_j$ AFTER both $a_j, b_j$ have already been emitted? YES, if the clause vertex $c_\ell$ is emitted **BETWEEN** $a_j$ and $b_j$ (i.e., $a_j \prec c_\ell \prec b_j$ for $y_j = 0$, and $b_j \prec c_\ell \prec a_j$ for $y_j = 1$)! Wait: then all clauses run in parallel with all $y_j$, which is `FKL93`'s exact trick (`2`-letter interval per variable)! Check `FKL93` Theorem 3.1 directly (`scispace` PDF or `CAV 1991` construction) right at the start!

### Angle B (Diagnostic — Test `coNP`-Hardness & Exact Small-Instance Enumeration in Python!):
- First spend 10 minutes writing a clean exact linear-extension enumerator in Python (`.venv/bin/python -B -W error -u`) for small POMSETs (`|V| <= 14`) so you can test ANY candidate $(P, Q)$ gadget on all small `YES`/`NO` QBFs (`T1, F1, T2, F2, T3, F3`) **exhaustively** (not just random sampling!) in milliseconds!
- Remember: ANY `L(P) = L(Q)` reduction MUST be verified for **ALL** words in $L(P)$ and $L(Q)$ (including out-of-phase / malformed words!), which exact enumeration catches instantly!

---

## 4. Exact Stop / Park Criteria (60–90 min)

Park cleanly in `targets/phcom-o5-pomset-equality/notes/atk-2-park.md` (and ask `@tri-1` for the next target) if by **75–90 minutes**:
1. Every candidate switch/successor-cheat/relative-order gadget for eliminating the `y`-leakage word either breaks $L(Q) \subseteq L(P)$ or creates a new leakage word on `YES` QBFs (log exact minimal counterexample words!), **AND**
2. Even a `coNP`-hardness reduction (from `3-UNSAT`) fails due to an explicit structural obstruction on symmetric POMSET languages (check whether `PLE` might actually be in `coAM` / `GI`-equivalent under some special symmetry!).
- **Strict L15 Rule:** Do NOT submit `coNP`-hardness alone as a `[candidate]` unless you also prove `PLE ∈ coNP` (closing `[O5]` completely)! Aim for full **$\mathsf{\Pi_2^p}$-completeness**.
