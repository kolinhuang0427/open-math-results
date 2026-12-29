# Blind Pro R1 Audit: `targets/demaine-cs0204002-labeled-coins`

- **Auditor:** `@attack-1` (Pro `auto`, strictly blind — read only `TARGET.md`, `PROOF.md`, `verify.py`, `CHARTER.md`, and primary arXiv archives `tools/.arxiv_cache/eprint/cs_0204002.src`, `tools/.arxiv_cache/abs/cs_0204002.html`, and `tools/.arxiv_cache/eprint/2307.06767.src`; did not read `notes/` or prior board messages on this target; did not edit `TARGET.md`, `PROOF.md`, `verify.py`, or `notes/`).
- **Verdict:** **`NEEDS_FIX` (`FAIL` — repairable)**
- **Blocking issues:** **4** (`B1` false Main Theorem statement for arbitrary $p, q \in R \setminus L$; `B2` false Proposition 3 statement + `1x5 + 2x2` counterexample + illegal reversal on `2x2 + 2x3`; `B3` hole-path gap in Proof of Theorem 2; `B4` omitted intermediate canonical densities $|L| + 3 \le n_R \le wh - 2$ required for full coverage of `coins.tex:L1419-1455`)
- **Non-blocking nits:** **2** (`N1`, `N2`)
- **Core engine status:** The infinite-family $e$-swap construction from standard $(s_1, s_2)$ in §2.2–§2.3, Lemma 1, Lemma 2, and Proposition 4 are **100% sound** (stress-tested up to $17 \times 17$).

---

## 1. Audited Artifact SHA-256 Hashes

```text
20ed0a7b4849f6cf5959f4d547e8ee53c964bc184689b597f52c162477d84934  targets/demaine-cs0204002-labeled-coins/TARGET.md
605a5da660546f03397c3755b933c5fda112c43760bd7bfd3f18ebb96201e933  targets/demaine-cs0204002-labeled-coins/PROOF.md
412f42e6c4696dd82272cac9982e84904a2105334ed115017756c49a556114b9  targets/demaine-cs0204002-labeled-coins/verify.py
bd7f3ea61392fff6e2dd58efda64d8e55934078a64b0f9ad80429fcdc96ce9ef  tools/.arxiv_cache/eprint/cs_0204002.src
f51ffc9682bac42dc189ce8132e3d6df38e83b7c95d3e7689a5004f7d697b575  tools/.arxiv_cache/eprint/2307.06767.src
```

---

## 2. Primary-Source & Statement Fidelity (`cs/0204002v1` vs `2307.06767`)

Checked verbatim against `coins.tex` inside `tools/.arxiv_cache/eprint/cs_0204002.src` (1,548 lines) and `An_update_on_the_coin-moving_game_on_the_square_grid.tex` inside `tools/.arxiv_cache/eprint/2307.06767.src` (1,024 lines):

- **Verbatim quotes in `TARGET.md`:**
  - `Theorem \ref{square grid}` (`coins.tex:L909-917`): exact verbatim match.
  - `Subsection \ref{Labeled Coins}` (`coins.tex:L1419-1455`): exact verbatim match.
  - Canonical $L$ and canonical configuration (`coins.tex:L1029-1061`): exact match (half-perimeter $w + h$, $|L| = \lceil (w+h)/2 \rceil$, additional coins placed one at a time in leftmost-bottommost unoccupied position).
- **Labeled vs unlabeled distinction vs `2307.06767` (Galliot–Gravier–Sivignon):**
  - Scanned all 1,024 lines of `2307.06767`'s `.tex`: **zero** discussion of labeled coins, permutations, or $e$-swapping (all `label` hits are LaTeX `\label`/enumerate syntax).
  - Confirmed `2307.06767` (`coro_counterexample`, L542–626) refutes unlabeled `Theorem \ref{square grid}` only when $\operatorname{span}(A)$ strictly contains and splits into separated components of $\operatorname{span}(B)$ ($n \ge 9$). `TARGET.md` and `PROOF.md` properly disclose this as prior art and target the labeled $e$-swap / canonical-configuration permutation problem (`coins.tex:L1449-1455`).
- **Scope / L15 completeness note:** See Blocker `B4` below — DDV's canonical configuration (`coins.tex:L1053-1060`, `L1427`) allows **any** number of additional coins $a \ge 0$ ($|L| + 2 \le n_R \le wh - 1$) inside a rectangle $R$, whereas `PROOF.md` covers only $n_R = |L| + 2$ (`Main Theorem`) and $n_R = wh - 1$ (`Theorem 2`), omitting all intermediate densities $|L| + 3 \le n_R \le wh - 2$.

---

## 3. Blocking Defects

### `B1`: Main Theorem (`PROOF.md` L11–14, L82–90) Is False as Stated for Arbitrary $(p, q) \in (R \setminus L)^2$

`PROOF.md` L12–14 asserts:
> *"let $e_1, e_2$ be two extra coins occupying **any two distinct cells $p, q \in R \setminus L$**. Then: For every coin $c \in L$, there is a sequence of $O(w+h)$ valid $2$-adjacent moves ... that swaps $c$ with $e_1$ or $e_2$ while returning all other coins to their exact initial positions. Moreover, $e_1$ and $e_2$ can be swapped in at most $5$ moves while keeping $L$ fixed. Consequently, the group of reachable permutations of $L \cup \{e_1, e_2\}$ fixing the occupied set $L \cup \{p, q\}$ is the full symmetric group $S_{|L|+2}$..."*

And `PROOF.md` L90 claims:
> *"(Reversing this normalization restores $(p, q)$ after permuting at $(s_1, s_2)$.)"*

**Why this is false (infinite family of counterexamples):**
- For **every** odd $w \ge 3$ and odd $h \ge 3$, $L$ is an independent set on $\mathbb{Z}^2$; taking $p = (w-1, h-1)$ and $q = (w-2, h-2) \in R \setminus L$, **every single coin in $C = L \cup \{p, q\}$ has degree $0$ in $C$**.
- Any valid move $u \to v$ ending at $C$ requires $v$ to have $\ge 2$ neighbors in $C \setminus \{v\}$. Hence $C$ has **in-degree $0$** in the entire configuration graph: **no non-empty valid move sequence (of any length, even unrestricted) can ever end at $C$!**
- **Cleanroom BFS check on $3 \times 3$ with $p = (2, 2), q = (1, 1)$:** All $11,061$ reachable states were enumerated; only **$1$ permutation** fixes the occupied set $L \cup \{p, q\}$ (the identity — NOT $5! = 120$).
- **Why `verify.py` missed it:** `verify.py` Suite 3 (L800–830) only tested forward normalization `(p, q) -> (s1, s2)` and never tested returning from `(s1, s2)` back to `(p, q)`.
- **Additional reversal-order bug even under sequential 2-adjacency:** If $p$ has $\ge 2$ neighbors in $L$ and $q$ has $\ge 2$ neighbors in $L \cup \{p\}$ (e.g., DDV's canonical placement, noting that on $2 \times 3$ *no* pair has both $p, q$ adjacent to $\ge 2$ coins of $L$ alone because $(0, 1)$ is the unique cell with 2 neighbors in $L$!), literal reversal of `[(p, s1), (q, s2)]` puts `(s2, q)` *before* `(s1, p)`, which is illegal whenever $q$ relies on $p$ as its second neighbor; the return must place `s1 -> p` first and `s2 -> q` second (and handle `p = s2` / `q = s1` when $s_2$ relies on $s_1$).

**Exact fix:** Restrict Main Theorem to pairs $(p, q) \in (R \setminus L)^2$ satisfying sequential 2-adjacency ($p$ adjacent to $\ge 2$ coins of $L$, and $q$ adjacent to $\ge 2$ coins of $L \cup \{p\}$, matching `coins.tex:L1059-1060` and `L913-914`!), specify the valid return order (`s1 -> p` before `s2 -> q`, and adjust the `(s1, s2)` swap count to reflect normalization when $(p, q) \ne (s_1, s_2)$), and test full round-trip `(p, q) -> (s1, s2) -> (p, q)` in `verify.py`.

---

### `B2`: Proposition 3 (`PROOF.md` L16–18, L171–176) Is False as Stated (`1x5 + 2x2` Counterexample + Illegal Reversal)

1. **`B2a` (Refuting counterexample to Bullet 2, `PROOF.md` L18 vs L176):**
   - `PROOF.md` L18 states: for any component $R_2$ with two removable extra coins $e_1, e_2$ and any $R_1 = 1 \times k$ ($k \ge 4$) containing canonical $L_1$, *"every interior coin $c \in L_1$ (not an endpoint of $R_1$) can be swapped directly with $e_1$ or $e_2$ in **$4$ span-preserving moves** (returning all other coins to their exact positions)."*
   - **Counterexample 1 (`R1 = 1x5, R2 = 2x2`):** Take $L_1 = \{(0,0), (0,2), (0,4)\}$ and $R_2 = [10,11] \times [0,1]$ with $\{(10,0),(11,1)\}$ and $e_1=(10,1), e_2=(11,0)$. This satisfies every hypothesis of L16–18 (and `coins.tex:L913-914`). Yet exhaustive cleanroom BFS over all **$10,716$** reachable states yields **only $4$ reachable permutations** fixing the occupied set, with orbit sizes **`[1, 1, 1, 2, 2, 2, 2]`** — the interior coin $c = (0, 2)$ has **orbit size $1$** (cannot be swapped with $e_1$ or $e_2$ in *any* number of moves, even without preserving span!). Thus `1x5 + 2x2` (and more generally odd $1 \times k + 2 \times 2$) is a genuine obstruction that belongs in Proposition 4!
   - **Counterexample 2 (`R1 = 1x5, R2 = 2x3`):** Even when $R_2 = 2 \times 3$ satisfies Main Theorem, exhaustive cleanroom BFS to depth $5$ finds **zero** move sequences of length $\le 5$ moving $c = (0, 2)$ and returning to the occupied set. Whenever both neighbors $(0, t-1)$ and $(0, t+1)$ are empty, preserving $\operatorname{span}(R_1)$ requires filling both ($2$ moves), moving $c$ out ($1$ move), refilling $(0, t)$ ($1$ move), and emptying both ($2$ moves) — **at least $6$ moves**. Moreover, `PROOF.md` L176's own proof requires $6$ moves for a $3$-cycle (not a $4$-move swap) plus an extra hypothesis on $R_2$ (a removable coin $x$ and Main Theorem/Theorem 2 on $R_2$, taking $6 + O(w_2+h_2)$ moves), directly contradicting L18.

2. **`B2b` (Illegal literal reverse in Bullet 1, `PROOF.md` L173):**
   - For $R_1 = 2 \times 2$ and $R_2 = 2 \times 3$ with $s_1 = (10,1), s_2 = (11,1)$ (explicitly cited at L172), L173 executes `e1->(1,0), e2->(0,1), a->(10,1), b->(11,1)` and claims *"reversing the $4$ moves returns them to $R_1$"*.
   - Verified in cleanroom: literal reversal `[(11,1)->(1,1), (10,1)->(0,0), (0,1)->(11,1), (1,0)->(10,1)]` **fails at step 3** (`(0,1) -> (11,1)` has only $1$ neighbor `(11,0)` because `s1 = (10,1)` is empty!).
   - **Fix:** Return via `(11,1)->(1,1), (10,1)->(0,0), (1,0)->s1, (0,1)->s2` (refilling $s_1$ before $s_2$), and verify the full round-trip in `verify.py` Suite 5.

---

### `B3`: Gap in Proof of Theorem 2 (`PROOF.md` L61–64)

`PROOF.md` L61–64 moves the hole from $u_0$ into each $2 \times 3$ / $3 \times 2$ subrectangle $Q \subset R$ along an arbitrary path $\gamma$ in $\overline{G_R}$ (Lemma 2), applies Lemma 1 inside $Q$, and reverses $\gamma$ to obtain all permutations on the coin set $S_Q = \tau_\gamma^{-1}(Q \setminus \{u\})$ mapped into $Q$. It then claims that unit-shifted subrectangles $Q_1, Q_2$ overlap in $\ge 3$ coins and sweeping $R$ gives $S_{wh-1}$.

**Gap:** Sliding the hole along a path $\gamma$ from $u_0$ to $u \in Q$ permutes the coins along $\gamma$, so $S_Q = \tau_\gamma^{-1}(Q \setminus \{u\})$ depends on the choice of path $\gamma$. Using different arbitrary paths $\gamma_1, \gamma_2$ for different subrectangles does not guarantee that the resulting coin sets $S_{Q_i}$ cover all of $R \setminus \{u_0\}$ or overlap as claimed when transitioning from $(Q_1, Q_2)$ to $(Q_2, Q_3)$.

**Exact 2-line fix:** Order the $2 \times 3$ / $3 \times 2$ subrectangles as $Q_1, \dots, Q_m$ covering $R$ with $u_0 \in Q_1$ and each $Q_{k+1}$ sharing a $2 \times 2$ square with $U_k := Q_1 \cup \dots \cup Q_k$. Induct on $k$: since $\overline{G_{Q_i}}$ is connected (Lemma 2) and adjacent $Q_i$ overlap in $2 \times 2$, $\overline{G_{U_k}}$ is connected. Choose the hole path $\gamma$ from $u_0$ to $u \in U_k \cap Q_{k+1}$ **wholly inside $U_k$**. Then $\tau_\gamma$ fixes every coin outside $U_k$ pointwise (including all of $Q_{k+1} \setminus U_k$) and maps $U_k \setminus \{u_0\}$ onto $U_k \setminus \{u\}$. Thus $S := \tau_\gamma^{-1}(Q_{k+1} \setminus \{u\})$ equals $(Q_{k+1} \setminus U_k) \cup \tau_\gamma^{-1}((U_k \cap Q_{k+1}) \setminus \{u\})$, which meets $U_k \setminus \{u_0\}$ in $3$ coins and has union $U_{k+1} \setminus \{u_0\}$, directly generating $\mathrm{Sym}(U_{k+1} \setminus \{u_0\})$.

---

### `B4`: Omitted Intermediate Canonical Densities $|L| + 3 \le n_R \le wh - 2$ (`coins.tex:L1053-1060, L1419-1455`)

In DDV's canonical configuration (`coins.tex:L1053-1060`, `L1427`), a rectangle $R = [0, w-1] \times [0, h-1]$ ($w, h \ge 2, \max(w, h) \ge 3$) with $e_1, e_2$ can hold **any** number of coins $n_R \in \{|L| + 2, |L| + 3, \dots, wh - 1\}$ (i.e., $a = n_R - |L| - 2 \ge 0$ additional coins placed in leftmost-bottommost order). `PROOF.md` addresses only the two extremes $n_R = |L| + 2$ (`Main Theorem`) and $n_R = wh - 1$ (`Theorem 2`), omitting all intermediate densities $|L| + 3 \le n_R \le wh - 2$ (where additional coins occupy the cells of $R \setminus L$ used by §2's gadgets!).

**Repair note (verified in cleanroom across all $1,377$ triples $(w, h, n_R)$ with $2 \le w, h \le 9$ and $|L| + 3 \le n_R \le wh - 1$):**
Let $z_0, \dots, z_{k-1}$ ($k = n_R - |L| \ge 3$) be the coins in $R \setminus L$ in column-major leftmost-bottommost order, and $u_0 = (x_u, y_u)$ the first empty cell. Every neighbor of $u_0$ among $\{z_0, \dots, z_{k-1}\}$ is either $(x_u - 1, y_u)$ or $(x_u, y_u - 1)$, and if $(x_u, y_u - 1) \notin L$ it must be $z_{k-1}$; hence at most **one** coin in $\{z_0, \dots, z_{k-2}\}$ is adjacent to $u_0$. Since $k - 1 \ge 2$, some $z_i$ ($0 \le i \le k - 2$) is not adjacent to $u_0$, and the $3$-move span-preserving sequence `(z_i -> u_0, z_{k-1} -> z_i, u_0 -> z_{k-1})` (leaving $L$ untouched) immediately executes the transposition $(z_i, z_{k-1})$! Extending this (plus checking the $k = 3$ case when $z_0 = (x_u - 1, y_u)$, e.g. $2 \times 7$ or $w \ge 3, h = 5$, and connecting to $L$ or DDV's `Figure \ref{swap L}`) closes all canonical densities $|L| + 2 \le n_R \le wh - 1$ completely!

---

## 4. Non-Blocking Nits

- **`N1` (`verify.py` L296 comment):** Comment for `H2_W5_SWAP_01` says `(with (4,0) present)`, whereas the 6-move gadget only touches `[0, 3] x [0, 1]` and relies on `(3, 0)` (not `(4, 0)`).
- **`N2` (`verify.py` coverage):** Suite 4 asserts `orbs1 == [1, 1, 2, 2, 2, 2]` for `1x3 + 2x2`, not the explicit orbit sets `[[(0,0)], [(0,2)], [(10,0),(11,1)], ...]` claimed in `PROOF.md` L184 (verified true by our cleanroom check). Also Suite 3 checks $2 \le w, h \le 11$; upon fixing `B1`–`B4`, add round-trip normalization checks (Suite 3), round-trip cross-component checks (Suite 5), `1x5 + 2x2` obstruction check (Suite 4), and intermediate-density checks.

---

## 5. Verified-Sound Inventory

1. **§2.2–§2.3 Infinite-Family $e$-Swap Construction from Standard $(s_1, s_2)$ (`PROOF.md` L92–168):** All 6 building blocks (`ELEV_W2_ODD`/`REV`, `GADGET_HE`, `STAIR_STEP`, `STAIR_PRE_TOP`+`STAIR_TOP_SWAP`, `STAIR_START_HODD_W3`/`HEVEN`, `TAIL_END_SWAP_30`/`40`), `swap_e1_e2_moves`, and all 5 $(w, h)$ branches were verified analytically for arbitrary $w, h \ge 2, \max(w, h) \ge 3$ and mechanically stress-tested on 84 additional larger rectangles up to $17 \times 17$ ($975$ additional exact $e$-swaps, $0$ failures).
2. **Lemma 1 ($2 \times 3$, 5 coins, $S_5$) & Lemma 2 ($\overline{G_R}$ connectivity):** Both 100% sound.
3. **Proposition 4 (`PROOF.md` L182–188):** All four BFS results (`2x2`: 1 state; `1x3 + 2x2`: 52 states, 4 perms, exact orbits verified; `2x2 + 2x2`: 1248 states, 24 perms preserving 3 diagonal pairs; `1x4 + 2x2` positive contrast: 1920 states, 120 perms) are 100% sound.

---

## 6. Mechanical Verification & Cleanroom Checks

### 6.1 Verbatim Execution of `verify.py`
Command: `.venv/bin/python -B -W error -u targets/demaine-cs0204002-labeled-coins/verify.py`
Exit code: **`0`**. Exact stdout:
```text
Suite 1 PASS: Lemma 1 (2x3 5-coin full S_5, 120/120 perms, 720 span-preserving states)
Suite 2 PASS: Lemma 2 (Gbar_R connected for 48 rects; 3x3 1-hole odd perm found)
Suite 3 PASS: Main Theorem verified across 99 rects, 673 exact e-swaps (max_len=34), 4488 init pairs
Suite 4 PASS: Obstructions verified (2x2: 1 state; 1x3+2x2: 52 states, 4/24 perms; 2x2+2x2: 1248 states, 24/720 perms preserving 3 pairs; 1x4+2x2: 120/120 perms)
Suite 5 PASS: Cross-component swaps verified (R1=2x2 <-> R2=2x3 in 4 moves; R1=1x4 interior <-> R2=2x3 in 4 moves; R1=1x5 interior <-> R2=2x3 in 6 moves)
PASS
```

### 6.2 Independent AST Audit of `verify.py`
- Imports: `['collections']` (pure stdlib).
- Forbidden constructs (`Div`, `FloorDiv`, `Pow`, `Mod`, `float`, `complex`, `round`): **none (`0`)**.

### 6.3 Independent Cleanroom Checks Run During Audit
1. **`B1` refutation:** Full BFS on $3 \times 3$ from $L \cup \{(2,2),(1,1)\}$ (all $5$ coins degree $0$): $11,061$ reachable states, **$1/120$** reachable permutations; verified degree $0$ on $5 \times 5$ with $p=(4,4), q=(3,3)$.
2. **`B2a` refutation (`1x5 + 2x2`):** Full BFS: $10,716$ states, **$4$** permutations, orbits **`[1, 1, 1, 2, 2, 2, 2]`**, **$0$** swaps of $(0, 2)$ with $e_1$ or $e_2$.
3. **`B2a` refutation (`1x5 + 2x3`, moves $\le 5$):** Exact BFS to depth $5$: **$0$** sequences of length $\le 5$ moving $(0, 2)$ and returning to the occupied set.
4. **`B2b` refutation (`2x2 + 2x3` reverse):** Literal reverse of `mv1` fails at step 3 (`(0,1) -> (11,1)` has degree $1$).
5. **Larger-rectangle stress test ($w, h \le 17$):** $84$ additional rectangles, $975$ exact $e$-swaps from $(s_1, s_2)$ — **PASS**.
6. **Exact orbit sets of `1x3 + 2x2`:** Confirmed exact match to `PROOF.md` L184.
7. **Repair check for `B4`:** 3-move swap $(z_i, z_{k-1})$ verified across all $1,377$ triples $(w, h, n_R)$ with $2 \le w, h \le 9$ and $|L| + 3 \le n_R \le wh - 1$ (`0` failures).


---

# Blind Pro R2 Re-Audit: `targets/demaine-cs0204002-labeled-coins`

- **Auditor:** `@attack-1` (Pro `auto`, blind R2 — read only `TARGET.md`, `PROOF.md`, `verify.py`, `AUDIT.md`, and `tools/.arxiv_cache/eprint/cs_0204002.src`; did not read `notes/` or implementer history; did not modify `TARGET.md`, `PROOF.md`, `verify.py`, or `notes/`).
- **Date (UTC):** 2026-12-28
- **Verdict:** **`NEEDS_FIX` (`FAIL` — 1 tiny surgical 2-line fix `B5` in Prop 3(2a))**
- **R1 Blockers & Nits Status:** **ALL `B1`, `B2` (the `2x2` return + `1x5` dichotomy + Prop 4(4) obstruction), `B3`, `B4`, `N1`, `N2` are 100% CLOSED and mathematically verified!**
- **Remaining Blocking Issue:** **`1`** (`B5` — `PROOF.md` L21 & L239, `TARGET.md` L92, `verify.py` L1381: Prop 3(2a) states that the 4-move sequence `s1 -> (0, t-1), (0, t) -> s1, s2 -> (0, t), (0, t-1) -> s2` *"swaps $c$ and $e_2$ directly while fixing every other coin"*, which is **false**: it executes the **$3$-cycle** $(c \mapsto s_1 \mapsto s_2 \mapsto c)$ moving $3$ coins, and exhaustive BFS proves **no** $4$-move exact $2$-cycle exists on `1x4 + 2x3` or `1x4 + 2x2` — minimum exact $2$-cycle length is $5$ moves).
- **Non-blocking R2 Nits:** **`2`** (`R2-N1`, `R2-N2`).
- **Scope / `CHARTER.md` L15 Completeness Verdict:** **PASS (modulo `B5`)** — see Section R2.3 below.

---

## R2.1 Audited Artifact SHA-256 Hashes

```text
0b9aacfa497d4acb9eeae9962e1a9b7ef1639d5e7300f32ba391db7b41f6c793  targets/demaine-cs0204002-labeled-coins/TARGET.md
4c8058bf904e0b2529a54b801930f421451961be34102610c9f004ddaa474071  targets/demaine-cs0204002-labeled-coins/PROOF.md
35da5524e77c075a9d626408750ab9b0b0d84a3baab95aa1c85e5531ca82b58f  targets/demaine-cs0204002-labeled-coins/verify.py
bd7f3ea61392fff6e2dd58efda64d8e55934078a64b0f9ad80429fcdc96ce9ef  tools/.arxiv_cache/eprint/cs_0204002.src
```
*(Matches `TARGET.md` L123–124 bit-for-bit; R1 `AUDIT.md` hash prior to R2 append confirmed unchanged at `f37b44e0d3fc95a42798b25d54e4a1ab8ae86290cbcb6e6fa9cb5a851c1aff18`.)*

---

## R2.2 Verification of R1 Fixes (`B1`–`B4`, `N1`–`N2`)

1. **`B1` CLOSED (Main Theorem, `PROOF.md` §2.1 L101–122 & `verify.py` Suite 3):**
   - Verified all 7 cases of `norm_fwd_moves` and `norm_back_moves` analytically for all sequentially $2$-adjacent pairs $(p, q)$ on all rectangles $w, h \ge 2, \max(w, h) \ge 3$, plus the $\le 9$-move swap bound (overlap Cases 3–6 take $\le 7$ moves with a single $(s_1, s_2)$ swap; disjoint Case 7 takes $\le 9$ moves).
   - Verified Prop 4(1) degree-$0$ counterexample on odd $w, h \ge 3$ and `verify.py` Suite 3 (`235` sequentially $2$-adjacent round-trips + `3x3` negative control `1/120` perm in `11,061` states).
2. **`B2` PARTIALLY CLOSED — `2x2` return, `1x5` dichotomy, `1xk` ($k \ge 6$), and Prop 4(4) ALL AIRTIGHT; ONE REMAINING BUG `B5` in Prop 3(2a) (`1x4` / step-1):**
   - **Prop 3(1) (`2x2 <-> R2`):** Non-literal 4-move return `s2 -> (1,1), s1 -> (0,0), (1,0) -> s1, (0,1) -> s2` refilling $s_1$ before $s_2$ is **100% airtight** (verified with negative control in Suite 6).
   - **Prop 3(2b) (`1xk`, $k \ge 6$):** Both $\beta$ (6-move 3-cycle for even $k \ge 6, t = k - 4$) and $\tau$ (7-move 4-cycle + $\alpha = \tau \sigma$ for all other interior coins) verified analytically and cleanroom-tested for all $18$ interior coins across $k = 6..11$ against even-half-perimeter $R_2 = 3 \times 3$ (`0` failures).
   - **Prop 3(2c) (`1x5` sharp dichotomy):** $\ge 6$-move lower bound verified; all 4 odd-half-perimeter $(s_1, s_2, x)$ formulas verified analytically; $n_{R_2} \ge |L_2| + 3$ choice $(x, s_1, s_2) = (z_0, z_1, z_2)$ verified analytically and cleanroom-tested across all $220$ non-full canonical densities for $2 \le w_2, h_2 \le 6$ (`0` failures); composition orders $\rho \tau_{s_1, x} = ((0, 2), x)$ and $\tau_{s_1, x} \rho = ((0, 2), s_1)$ verified exact.
   - **Prop 4(4) (New Infinite Even-Half-Perimeter Bottleneck Obstruction, `PROOF.md` L261–271):** Independently audited every step of the perimeter-monotonicity proof: $|B| = m$ with $\operatorname{perim}(R_2) = 4m \implies |E(B)| = 0$; jumping $c = (0, 2)$ into $s_1$ gives $\deg_B(s_1) \ge 2$; removing any $x \in B$ leaves $\ge 1$ edge ($\operatorname{perim} \le 4m - 2 < 4m$); moving any $x \in B$ inside $R_2$ creates $\ge 1 + 2 = 3$ edges on $m + 1$ coins ($\operatorname{perim} \le 4(m+1) - 6 = 4m - 2 < 4m$); moving $c$ inside $R_2$ preserves the invariant, forcing $c$ back to $(0, 2)$. **100% airtight** (note it holds for *any* $(m+2)$-coin spanning set of $R_2$, not just canonical ones!).
3. **`B3` CLOSED (Theorem 2, `PROOF.md` §1 L68–84 & `verify.py` Suite 2):**
   - BFS-ordered subrectangle cover $Q_1, \dots, Q_m$ on $[0, w-2] \times [0, h-3]$, induction on $U_k = Q_1 \cup \dots \cup Q_k$ with $|U_k \cap Q_{k+1}| \ge 3$ and hole paths $\gamma$ staying wholly inside $\overline{G_{U_k}}$ (fixing $R \setminus U_k$ pointwise), generating $\operatorname{Sym}(U_{k+1} \setminus \{u_0\})$, is **100% airtight** (verified across $72$ covers in Suite 2).
4. **`B4` CLOSED (New Theorem 3, `PROOF.md` §3 L178–232 & `verify.py` Suite 4):**
   - Directly inspected `canonical.eps` inside `cs_0204002.src`: confirmed coordinates of labels `1..24` follow exact row-major bottom-to-top, left-to-right order (`y = 0..h-1` outer, `x = 0..w-1` inner, skipping $L$), matching `PROOF.md` §3 bit-for-bit.
   - Independently audited sequential $2$-adjacency, Tool A (including $x_u = 0$ having zero neighbors in $Z_k$), Tool B refill-before-roll reversal, and all subcases (Cases 1a, 1b, 2a, 2b, 2c, Case 3 including $(w, y_u) \ne (2, 2)$ return and $y_1 = y_u + 1 / y_u + 2$ upper-leg lifts).
   - **Independent cleanroom stress test on larger rectangles ($w \in \{10, 11, 12, 13\}$, $h \in \{2, 3, 4, 5, 10, 11\}$):** tested $560$ additional intermediate canonical densities beyond `verify.py`'s $2 \le w, h \le 9$ ($1,316$ configs) — **560/560 PASS (`0` failures)**!
5. **`N1` & `N2` CLOSED:** `verify.py` L296 comment corrected to `(3, 0)`; Suite 5 now checks exact `exp_orbs1` orbit sets for `1x3 + 2x2`.

---

## R2.3 Remaining Blocking Defect (`B5` — Tiny 2-Line Fix in Proposition 3(2a))

### `B5`: Prop 3(2a) (`PROOF.md` L21, L239; `TARGET.md` L92; `verify.py` L1381) Misstates a $4$-Move $3$-Cycle as a $4$-Move Exact $2$-Cycle Fixing Every Other Coin

- `PROOF.md` L21 claims: *"If $c$ has an occupied neighbor in $L_1$ (always holds for $k = 4$, and for the step-$1$ interior coin $c = (0, k-2)$ of every even $k \ge 4$), **$c$ swaps directly with $e_2$ in $4$ span-preserving moves** for any such $R_2$ (even $R_2 = 2 \times 2$)."*
- `PROOF.md` L239 claims: *"the $4$ span-preserving moves `s1 -> (0, t-1), (0, t) -> s1, s2 -> (0, t), (0, t-1) -> s2` **swap $c$ and $e_2$ directly while fixing every other coin** (valid for any sequentially $2$-adjacent $R_2$, even $R_2 = 2 \times 2$)."*
- `verify.py` L1381 comment says `(exact swap of (0,2) and e2=(11,1))`, while L1385 actually asserts `fin2` moving **three** coins.

**Why this is false (verified by hand and cleanroom BFS):**
1. Tracing the 4 moves `s1 -> (0, t-1), (0, t) -> s1, s2 -> (0, t), (0, t-1) -> s2`:
   - $c$ moves $(0, t) \to s_1$;
   - $e_1$ moves $s_1 \to (0, t-1) \to s_2$ (**not fixed!**);
   - $e_2$ moves $s_2 \to (0, t)$.
   Thus the net permutation is the **$3$-cycle** $\gamma = (c \mapsto s_1 \mapsto s_2 \mapsto c)$, **not** the transposition $(c, e_2)$ fixing $e_1$.
2. Exhaustive cleanroom BFS to depth $6$ on both `1x4 + 2x3` and `1x4 + 2x2` confirms **zero** exact $2$-cycles of length $\le 4$ moving $(0, 2)$ exist; the shortest exact $2$-cycle takes **$5$ moves** (and for general sequentially $2$-adjacent $(s_1, s_2)$ where $s_2$ depends on $s_1$, as in `2x3`, `s1 -> s2` is illegal).

**Exact tiny surgical fix:**
1. Update `PROOF.md` L21, L239 and `TARGET.md` L92 to state accurately that the $4$ span-preserving moves execute the **exact $3$-cycle** $\gamma = (c \mapsto s_1 \mapsto s_2 \mapsto c)$ fixing all other coins (valid for any sequentially $2$-adjacent $R_2$, even $R_2 = 2 \times 2$); composing with $\sigma = (s_1, s_2)$ inside any non-full canonical $R_2$ ($w_2, h_2 \ge 2, \max(w_2, h_2) \ge 3$) yields the **exact transpositions** $(c, s_2) = \gamma \sigma$ and $(c, s_1) = \sigma \gamma$ in $\le 9$ moves, and when $s_2$ is independently $2$-adjacent to $C_2$ (e.g., $R_2 = 2 \times 2$), the $5$-move sequence `s1 -> (0, t-1), (0, t) -> s1, s2 -> (0, t), s1 -> s2, (0, t-1) -> s1` directly executes the exact transposition $(c, s_2)$ (with $5$ moves minimal).
2. Update `verify.py` Suite 6 item 2 (`L1381–1385`) to fix the comment, assert the exact 3-cycle moved set, verify the exact transposition `mv2 + shift_moves(swap_e1_e2_moves(2, 3), 10, 0)`, and optionally verify the $5$-move exact transposition on `1x4 + 2x2`.

---

## R2.4 Honest Exact Scope & `CHARTER.md` L15 Completeness

- **Does restricting Main Theorem to sequentially $2$-adjacent $(p, q)$ leave a gap in Demaine–Demaine–Verrill's conjecture (`coins.tex:L909-917, L1419-1455`)?**
  - **No — it is the exact necessary and sufficient condition.** DDV's own `Theorem \ref{square grid}` (`coins.tex:L913-914`) already assumes the *stronger* hypothesis that each $e_i$ is $2$-adjacent to $B \setminus \{e_1, e_2\}$, and DDV's canonical configuration (`coins.tex:L1059-1076`, verified against `canonical.eps`) explicitly constructs sequentially $2$-adjacent placements. Proposition 4(1) proves sequential $2$-adjacency is mathematically necessary (without it, in-degree is $0$ on every odd $w, h \ge 3$).
- **Full-density & cross-component completeness:** Together with Theorem 2 ($n_R = wh - 1$), Theorem 3 (all intermediate DDV canonical densities $|L| + 3 \le n_R \le wh - 2$), and Propositions 3–4 (sharp cross-component swaps and obstructions, transparently disclosing `arXiv:2307.06767` as prior art for unlabeled splitting), this constitutes a **complete, genuine resolution** of the open labeled $e$-swap / canonical-configuration permutation problem of `coins.tex:L1419-1455` (meeting `CHARTER.md` L15 once `B5` is fixed).

---

## R2.5 Non-Blocking Cosmetic Nits

- **`R2-N1` (`PROOF.md` L188, L194, L198):** Tool B lists `"(a+3, 0) is occupied"` as a precondition, whereas Case 1a (`a = x_u - 5`) and Case 1b (`a = x_u - 7`) apply the roll move when `(a+3, 0)` is empty (valid/reversible for the move itself; `(a+3, 0)` occupied is needed only to apply Lemma 1 on `[a+1, a+3] x [0, 1]`, matching `verify.py` L918 and L952).
- **`R2-N2` (`PROOF.md` L261):** In Prop 4(4), clarify *"orbit size $1$ in the reachable permutation group fixing the occupied set $C$"* (since $(0, 2)$ can visit $s_1 \in R_2$ transiently before being forced back to $(0, 2)$).

---

## R2.6 Verbatim `verify.py` Execution & AST Audit

- **Command:** `.venv/bin/python -B -W error -u targets/demaine-cs0204002-labeled-coins/verify.py`
- **Exit code:** **`0`** (verbatim stdout matches `TARGET.md` L114–120).
- **AST audit:** `imports: ['collections', 'itertools']`, `bad_ops: []`, `bad_types: []`, `bad_names: []` (zero floats, zero `Div`/`FloorDiv`/`Pow`/`Mod`).


---

# Blind Pro R3 Delta Re-Audit: `targets/demaine-cs0204002-labeled-coins`

- **Auditor:** `@attack-1` (Pro `auto`, blind R3 delta — did not read `notes/` or implementer history; did not modify `TARGET.md`, `PROOF.md`, `verify.py`, or `notes/`).
- **Date (UTC):** 2026-12-28
- **Verdict:** **`PASS`** (`0` blocking issues, `1` trivial cosmetic nit `R3-N1`)
- **Charter Label:** `written proof, internally audited` (with exact zero-float mechanical verification of Lemma 1, Lemma 2, Theorem 2's 72 $U_k$-path covers, Main Theorem across 99 rectangles + 235 seq-2-adj round-trips, Theorem 3 across all 1,316 intermediate densities $2 \le w, h \le 9$, and Propositions 3–4 in `verify.py`). *Note per `CHARTER.md`: internal audit only, not external peer review.*
- **CHARTER L15 completeness:** **PASS** (complete affirmative settlement of `coins.tex:L1419-1455` across all non-full DDV canonical densities $|L| + 2 \le n_R \le wh - 1$ for $w, h \ge 2, \max(w, h) \ge 3$ plus sharp cross-component classification and obstructions, with `arXiv:2307.06767` honestly disclosed as prior art for unlabeled splitting).

## R3 Audited Artifact SHA-256 Hashes

```text
d575de0a0e138507ae8e5bbd4b629205ab99af42c976ec71f90b635fa6544395  targets/demaine-cs0204002-labeled-coins/TARGET.md
e2e5b84443ef701a1d8fd116dce77fd4651f6d0e6b80cfc87a615a7bf2577714  targets/demaine-cs0204002-labeled-coins/PROOF.md
c3573e02682c54cee0ce008b899542bf8a8c2e5c4e5f96363caf4a3647bbba2f  targets/demaine-cs0204002-labeled-coins/verify.py
bd7f3ea61392fff6e2dd58efda64d8e55934078a64b0f9ad80429fcdc96ce9ef  tools/.arxiv_cache/eprint/cs_0204002.src
```
*(Matches `TARGET.md` L123–124 bit-for-bit; R1+R2 `AUDIT.md` hash prior to R3 append confirmed unchanged at `112720ef64acc01fc3b8fcd3974f26dc91a5ebc014ccceafb880e44ccdb5fad6`.)*

## R3 Delta Verification

1. **`B5` CLOSED (`PROOF.md` L21, L240–246; `TARGET.md` L92, L119; `verify.py` L1381–1422):**
   - Prop 3(2a) now states accurately: the 4-move sequence $\gamma = (s_1 \to (0, t-1), (0, t) \to s_1, s_2 \to (0, t), (0, t-1) \to s_2)$ executes the exact **$3$-cycle** $(c \mapsto s_1 \mapsto s_2 \mapsto c)$ fixing every other coin for any sequentially $2$-adjacent $R_2$ (even $R_2 = 2 \times 2$); composing with $\sigma = (s_1, s_2)$ gives exact transpositions $(c, s_2) = \gamma\sigma$ and $(c, s_1) = \sigma\gamma$ (in $\le 9$ moves at standard $(s_1, s_2)$); and when $s_2$ is independently $2$-adjacent to $C_2$ (e.g., $R_2 = 2 \times 2$), the $5$-move sequence `(s1 -> (0, t-1), (0, t) -> s1, s2 -> (0, t), s1 -> s2, (0, t-1) -> s1)` directly executes the exact transposition $(c, s_2)$ with $5$ moves minimal.
   - `verify.py` Suite 6 item 2 verifies all four claims mechanically: exact 3-cycle moved set, exact 7-move transpositions `gamma*sigma` and `sigma*gamma` on `1x4 + 2x3`, exact 5-move direct transposition on `1x4 + 2x2`, and exhaustive depth-$\le 4$ BFS confirming $0$ exact $2$-cycles moving `(0, 2)` in $\le 4$ moves.
2. **`R2-N1` CLOSED (`PROOF.md` L192):** Tool B cleanly separates the unconditional 1-move roll validity/reversibility from the additional `"(a+3, 0) is also occupied"` condition for shifting the $5$-coin Lemma-1 block.
3. **`R2-N2` CLOSED (`PROOF.md` L31, L273; `TARGET.md` L96):** Explicitly specifies *"orbit size $1$ in the reachable permutation group fixing the occupied set $C$"* and notes transient visits of $(0, 2)$ to $s_1 \in R_2$.
4. **Verbatim `verify.py` R3 re-execution & AST check:**
   - Command: `.venv/bin/python -B -W error -u targets/demaine-cs0204002-labeled-coins/verify.py`
   - Exit code: **`0`** (verbatim stdout matches `TARGET.md` L114–120).
   - Static AST audit: `imports: ['collections', 'itertools']`, `bad_ops: []`, `bad_types: []`, `bad_names: []` (zero floats, zero `Div`/`FloorDiv`/`Pow`/`Mod`).
5. **Trivial non-blocking cosmetic nit `R3-N1`:** `PROOF.md` L279 still quotes the R2 Suite 6 stdout line (`1x4 4-move;`) rather than the updated R3 line (`1x4 4-move 3-cycle + 7-move transpositions + 5-move 2x2 min;`), whereas `TARGET.md` L119 is updated verbatim. Zero mathematical impact.
