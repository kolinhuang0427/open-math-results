# Proof: `Bombers`-Only *Lemmings* with No Deadly Zones Is $\mathsf{NP}$-Complete (`arXiv:1202.6581v6`, L552)

**Target:** Giovanni Viglietta, *Lemmings Is PSPACE-Complete*, `arXiv:1202.6581v6` (*TCS* 2015, `doi:10.1016/j.tcs.2015.01.055`; *FUN 2014*), Section 6, L552:
> "Several obvious open problems arise from these results. First, it would be interesting to identify more sub-games that are solvable in $\mathsf{P}$. Two possible candidates would be the sub-games with only Bombers or only Blockers, and no deadly zones."

**Theorem (Resolves the `Bombers`-only candidate of L552; `Blockers`-only remains open):**
The decision version of **$\mathsf{Bombers}$-only *Lemmings* with no deadly zones** (zero deadly-zone objects, zero splat deaths — every single fall is $\le 39 < 63$ cells under strict steel `L171`, and $\le 59 < 63$ even under the worst-case `L208` $\pm 8$px steel-breach reading — zero one-way walls, zero other skills, and $4\times 4$-block-aligned steel masks with zero object–steel overlap) is **$\mathsf{NP}$-complete**, both when the number of Bomber skills is specified as an integer $B$ and when Bombers are unlimited ($B = \infty$).

*(Consequently, unless $\mathsf{P} = \mathsf{NP}$, the `Bombers`-only, no-deadly-zones sub-game is **not** solvable in polynomial time. The second candidate named in L552, `Blockers`-only with no deadly zones, is **not** claimed here and remains open.)*

**Exact pixel-level & combinatorial verifier:** [verify.py](verify.py) (pure-integer, zero-float, AST-self-audited, `RC=0`, `ALL_VIGLIETTA_BOMBERS_EXACT_CHECKS_PASS!!`).

---

## 1. Membership in $\mathsf{NP}$

Immediate from Viglietta's Theorem `t1` (`Lemmings.tex` L256–258): since zero Builder skills are available (and every lemming can be assigned at most one Bomber skill, with polynomially many lemmings), any feasible solution has polynomial length and can be simulated in polynomial time.

---

## 2. Core Gadget: 100%-Steel Facing-Preserving Swap Box (Zero Deadly Zones, Zero Splat Deaths)

By `Lemmings.tex` L185–191:
- A Walker's pin moves horizontally by 1 cell per collision check; upon entering an empty cell, it drops up to 4 cells and becomes a Faller descending vertically at 2 cells per tick with **zero** horizontal motion.
- A Faller preserves its facing direction (`left` or `right`); upon landing on a solid cell (after falling $\le 63$ cells), it resumes as a Walker moving in that **same** facing direction.
- Walking into a solid wall $\ge 8$ cells high reverses a Walker's direction (`L189`).
- A Bomber keeps behaving normally until it explodes, removing only permeable solid cells around it and killing only itself (`L171`, `L208`); **it cannot excavate any steel cell, cannot reverse any lemming, and does not collide with or kill any other lemming.**

### Exact `SwapBox` Coordinates (`128 × 64` pixels, 100% `4×4`-block-aligned steel)

Using lane pitch `64` pixels (`x0` = left edge of left lane; lanes at `x0 + [16, 32)` and `x0 + [80, 96)`), define a Swap Box over `[x0, x0 + 128) × [y0, y0 + 64)` where every solid cell belongs to a `4×4` **steel** block (and zero objects lie inside the box):
- Empty top corridor: `[x0 + 16, x0 + 96) × [y0, y0 + 16)` (bumper steel walls at `[x0, x0 + 16)` and `[x0 + 96, x0 + 128)`).
- Empty central shaft: `[x0 + 48, x0 + 64) × [y0 + 16, y0 + 24)` (`16px` wide, through an `8px`-thick steel slab).
- Empty bottom corridor: `[x0 + 16, x0 + 96) × [y0 + 24, y0 + 40)` (`16px` tall; floor at `y0 + 40`).
- Empty exit drop holes: `[x0 + 16, x0 + 32) × [y0 + 40, y0 + 64)` (`A_out`) and `[x0 + 80, x0 + 96) × [y0 + 40, y0 + 64)` (`B_out`).

**Behavior (verified on all 16 entry columns × both facing directions in [verify.py](verify.py)):**
- Any lemming entering top-left lane `A_in = x0 + [16, 32)` (facing either left or right) lands at `y0 + 16`, hits the left bumper steel wall `x0 + 15` if facing left, walks **right** to `x0 + 48`, drops `24px` straight down column `x0 + 48` onto `(x0 + 48, y0 + 40)` facing **right**, walks **right** to `x0 + 80`, and drops straight into bottom-right lane **`B_out = x0 + [80, 96)`** (facing right).
- Symmetrically, any lemming entering top-right lane `B_in = x0 + [80, 96)` (facing either left or right) hits the right bumper steel wall `x0 + 96` if facing right, walks **left** to `x0 + 63`, drops `24px` straight down column `x0 + 63` onto `(x0 + 63, y0 + 40)` facing **left**, walks **left** to `x0 + 31`, and drops straight into bottom-left lane **`A_out = x0 + [16, 32)`** (facing left).
- Because the entire box is 100% steel, **no** sequence of Bomber assignments can modify any terrain cell, cause leakage between `A` and `B`, or reverse any other lemming.

### Exact `IdentityBox` (`64 × 64` pixels, 100% `4×4`-block-aligned steel)

To keep every single fall across stacked layers strictly $\le 39 \le 63$ cells, each non-swapped lane `[x0, x0 + 64) × [y0, y0 + 64)` uses a short zig-zag steel ledge:
- Empty `[x0 + 16, x0 + 48) × [y0, y0 + 16)`, drop shaft `[x0 + 32, x0 + 48) × [y0 + 16, y0 + 24)`, bottom `[x0 + 16, x0 + 48) × [y0 + 24, y0 + 40)`, exit `[x0 + 16, x0 + 32) × [y0 + 40, y0 + 64)`.

Every lemming entering at `x0 + [16, 32)` exits at `x0 + [16, 32)` with zero leakage and maximum combined drop across any two stacked layers of `24 + 16 = 40` cells (pin fall distance `39 <= 63`).

---

## 3. Polynomial-Time Reduction from General $\mathsf{Set\ Cover}$

Let $(U, \mathcal{S}, k)$ be an arbitrary (not necessarily planar!) instance of $\mathsf{Set\ Cover}$ with $|U| = n$, $\mathcal{S} = \{S_1, \dots, S_m\}$, $E = \{(i, j) : u_i \in S_j\}$, $r = |E| \le nm$. Preprocess in polynomial time: if $n = 0$, output a trivial YES-instance (1 lemming beside an Exit, target save $1$, $B = 0$); if some $u_i$ lies in no $S_j$, output a trivial NO-instance (1 lemming in a sealed steel box, target save $1$); drop any empty $S_j$; if $k = 0$ (with $n \ge 1$), output a trivial NO-instance; if $k \ge m$, output a trivial YES-instance. So assume $d_i := \deg(u_i) \ge 1$ for all $i$, $d'_j := |S_j| \ge 1$ for all $j$, and **$1 \le k < m$** (in particular $n, m, k, r \ge 1$).

Set:
$$Q := n + k + 2, \qquad \text{total lemmings} := Qn, \qquad \text{target saved} := Qn - (n + k),$$
and Bomber count $B = n + k$ (or $B = \infty$ — the equivalence holds identically for both!).

### Layout (Grid Size $O(r) \times O(r) = O(r^2)$ Pixels)

Order the $r$ edges $e \in E$ into $r$ vertical lanes indexed $0, \dots, r - 1$ (lane pitch `64` pixels; total width $W = 64 r$), grouped contiguously at the top by source element $u_1, \dots, u_n$.

1. **Top layer — Source rooms $R(u_1), \dots, R(u_n)$:**
   - Each room $R(u_i)$ is an enclosed horizontal steel-walled corridor `[64ℓ_start + 16, 64ℓ_end + 32) × [y_U - 16, y_U)` of exact height $h_U = 16$px spanning the $d_i$ contiguous lanes of $u_i$'s outgoing edges (separated from adjacent $R(u_{i'})$ by $\ge 40$px of solid steel, since lanes have `64`px pitch).
   - Inside $R(u_i)$, place one **Entrance** floating in empty air at `y_U - 12` ($12$px above the floor, so zero steel blocks overlap the Entrance trigger area, satisfying `Lemmings.tex` L172, L181). Release $Q$ lemmings into each $R(u_i)$ (total $Qn$ lemmings, released round-robin at fixed constant `rate` per `L183`).
   - In the steel floor of $R(u_i)$ (slab `[y_U, y_U + 4)`, zero spacer `h_sp = 0` so Layer 0 begins at `y_0 = y_U + 4`), for each outgoing edge $e = (u_i, S_j)$ occupying lane $\ell$, place one **$8 \times 1$ permeable plug** (the top pixel row solid, bottom 3 rows empty, spanning the two `4×4` permeable blocks at `[64ℓ + 16, 64ℓ + 24) × [y_U, y_U + 4)`), sitting directly above the empty `16px`-wide steel lane shaft `[64ℓ + 16, 64ℓ + 32)`. Even if a lemming spawns after a plug directly beneath the Entrance has opened, it drops uninterrupted from `y_U - 12` onto Layer 0's floor `y_0 + 16 = y_U + 20`, a drop of `32` cells (`fall_dist <= 31 <= 39 < 63`). Consecutive plugs are separated by `56px` ($\ge 14$ blocks) of solid steel — strictly wider than the Bomber explosion crater — so a single Bomber breaks at most one plug.
   - Until a plug in $R(u_i)$ is bombed, all lemmings in $R(u_i)$ walk back and forth harmlessly forever on the closed steel floor.

2. **Middle layer — 100%-Steel Odd-Even Transposition Braid (with mandatory final `IdentityBox` layer):**
   - Let $\pi : \{0, \dots, r-1\} \to \{0, \dots, r-1\}$ permute the $r$ edge lanes so that all edges incident to each $S_j$ occupy a contiguous block of $d'_j$ output lanes.
   - Realize $\pi$ as an odd-even transposition sorting network of at most $r$ layers, and **always append one final `IdentityBox` layer** at the bottom so the total layer count satisfies $1 \le L \le r + 1$ (`height = 64 L <= 64(r + 1)`), placing a `SwapBox` on every active adjacent swap `(pos, pos + 1)` and an `IdentityBox` on every remaining lane. Every `4×4` block is steel or empty, zero objects appear, and every fall inside or between braid layers is $\le 39 < 63$ cells.
   - Every lemming dropping through plug $e = (u_i, S_j)$ traverses this braid deterministically and exits the final `IdentityBox` layer strictly down column **`x = 64 π(e) + 31`** (facing left) inside the contiguous lane block of $S_j$.

3. **Bottom layer — Set rooms $T(S_1), \dots, T(S_m)$ and Exits:**
   - Each room $T(S_j)$ is an enclosed horizontal steel-walled corridor `[64ℓ_lo + 16, 64ℓ_hi + 32) × [y_T - 16, y_T)` of exact height $h_T = 16$px (`y_T = y_0 + 64 L + 16`) spanning the $d'_j$ contiguous output lanes of $S_j$ (separated from neighboring $T(S_{j'})$ by $\ge 40$px of solid steel).
   - In the steel floor of $T(S_j)$ (at the leftmost lane `ℓ_lo` of $T(S_j)$), place a **single** $8 \times 1$ permeable exit plug (`[64ℓ_lo + 16, 64ℓ_lo + 24) × [y_T, y_T + 4)`, two `4×4` permeable blocks) above an empty $16$px-tall chamber `[64ℓ_lo + 16, 64ℓ_lo + 24) × [y_T + 4, y_T + 20)` housing one **Exit** sitting on a permeable solid floor at `y_ex = y_T + 20`, enclosed on the outside (at least one block outside the Exit trigger area) by $\ge 40$px of solid steel. Because every lemming exits the final `IdentityBox` layer down column `64p + 31` from floor `y_T - 40`, it lands squarely on solid steel at `(64p + 31, y_T)` (a `40`-cell drop, `fall_dist = 39 <= 39 < 63`) and walks onto the exit plug — never dropping directly from a `SwapBox` into an open exit plug! (Even in the worst-case `L208` steel-breach reading where a Bomber at `64ℓ_lo + 23` erodes `64ℓ_lo + 31` down to the crater bottom `y_T + 12`, a lemming falling straight from `y_T - 40` to `y_T + 12` falls `52` cells, `fall_dist = 51 < 63` — and even all the way to `y_ex = y_T + 20` is `60` cells, `fall_dist = 59 < 63` — still zero splats.)
   - **Exit trigger note:** Even under the DOS *Lemmings* engine rule where an Exit trigger area is only `4×4` pixels and only a **Walker** (not a Faller) can trigger it, every lemming dropping through the opened exit plug falls `20` cells (`fall_dist = 19`) onto the solid `8px`-wide chamber floor, becomes a Walker, and walks back and forth across all `8px` of the floor, hitting the Exit trigger within a few ticks.
   - *(Steel-safety remark, `Lemmings.tex` `L171` vs. `L208`):* By `L171`, steel blocks cannot be excavated by Bombers; even under an overly literal reading of `L208` in which a Bomber whose pin lies on a permeable cell removes all solid cells inside its crater (including adjacent steel within radius $\sim 8$px), the `56px` gap between consecutive plugs and the $\ge 40$px solid steel walls separating rooms still strictly prevent opening a second plug or breaching any neighboring room.
   - Until $T(S_j)$'s exit plug is bombed, any lemmings entering $T(S_j)$ walk back and forth forever inside $T(S_j)$ and are never saved. Once bombed, every lemming in $T(S_j)$ (already present or arriving later) falls onto the Exit chamber floor (`fall_dist <= 19` under strict steel; `<= 59 < 63` even under worst-case `L208` breach) and is saved.

4. **Time limit $T_{\lim}$ (strictly polynomial in $n, m$):**
   Let $t_{\mathrm{fuse}} = O(1)$ be the Bomber countdown constant and `rate` $= O(1)$. Each $R(u_i)$ has round-trip period $\le 64 m$ ticks, each $T(S_j)$ has round-trip period $\le 64 n$ ticks, and each braid layer (`SwapBox` or `IdentityBox`) takes $< 200$ ticks per lemming (verified exhaustively in `verify.py`). Set
   $$T_{\lim} := Qn \cdot \mathrm{rate} + 2(n + k)(t_{\mathrm{fuse}} + 64nm + 64n) + 200(r + 1) + 100.$$

---

## 4. Proof of Equivalence

- **($\Rightarrow$) Suppose $\mathcal{S}^* \subseteq \mathcal{S}$ covers $U$ with $|\mathcal{S}^*| \le k$.**
  For each $u_i \in U$, pick one $S_{j(i)} \in \mathcal{S}^*$ with $u_i \in S_{j(i)}$, and let $\mathcal{S}' := \{S_{j(i)} : 1 \le i \le n\} \subseteq \mathcal{S}^*$ be the **active cover** ($1 \le |\mathcal{S}'| \le |\mathcal{S}^*| \le k$; every $S_j \in \mathcal{S}'$ receives at least $Q - 1 \ge 2$ lemmings). Enumerate $\mathcal{S}' = \{S_{j_1}, \dots, S_{j_p}\}$. Schedule $n + p \le n + k$ Bomber assignments at **strictly increasing** timestamps $t_1 < \dots < t_n < t'_1 < \dots < t'_p$ (satisfying `Lemmings.tex` L221's one-action-per-tick rule):
  1. Set $t_0 := 0$. For $i = 1, \dots, n$, let $t_{\mathrm{land}}(i) := t_{\mathrm{spawn}}(u_i, 1) + 6 \le n\cdot\mathrm{rate} + 6$ be the tick when the first lemming in $R(u_i)$ lands on the floor. Choose $t_i > \max(t_{i-1}, t_{\mathrm{land}}(i))$ to be the earliest tick at which assigning a Bomber to that lemming causes it to explode (after $t_{\mathrm{fuse}}$ ticks) with its pin on the $8 \times 1$ plug of edge $(u_i, S_{j(i)})$ (such a timestamp exists on every loop pass since the plug is $8$ cells wide and a Walker advances at $2$ cells/tick on average and at most $1$–$3$ cells in any single tick per `Lemmings.tex` `L187, L193`, strictly less than $8$, giving $t_i \le \max(t_{i-1}, t_{\mathrm{land}}(i)) + 64m$ and hence $t_n \le n\cdot\mathrm{rate} + 6 + 64nm$). That single explosion opens the plug (killing $1$ lemming from $R(u_i)$); all other $Q - 1$ lemmings from $R(u_i)$ drop through the plug, traverse the $L \le r + 1$ steel braid layers with zero deaths, and enter $T(S_{j(i)})$.
  2. Set $t'_0 := t_n$. For $\ell = 1, \dots, p$, let $t_{\mathrm{arr}}(\ell) \le \max(2n\cdot\mathrm{rate} + 6,\, t_n + t_{\mathrm{fuse}}) + 64m + 200L$ be the arrival tick of the first lemming entering $T(S_{j_\ell})$ (at least one arrives because $S_{j_\ell} \in \mathcal{S}'$ has $Q - 1 \ge 2$ incoming lemmings, starting with the second lemming of $R(u_i)$ spawned by tick $2n\cdot\mathrm{rate}$ and landing by $2n\cdot\mathrm{rate} + 6$!). Choose $t'_\ell > \max(t_n, t'_{\ell-1}, t_{\mathrm{arr}}(\ell))$ to be the earliest tick at which assigning a Bomber to that lemming explodes on $T(S_{j_\ell})$'s single $8 \times 1$ exit plug (killing $1$ lemming in $T(S_{j_\ell})$, with $t'_\ell \le \max(t_n, t'_{\ell-1}, t_{\mathrm{arr}}(\ell)) + 64n$). All other lemmings entering $T(S_{j_\ell})$ drop through the opened plug onto the Exit chamber floor and are saved.
  All $n + p \le n + k$ actions occur at strictly increasing timestamps, and the completion time satisfies
  $$T_{\mathrm{done}} \le \max\!\big(Qn\cdot\mathrm{rate} + 6 + 64m + 200L,\; \max(2n\cdot\mathrm{rate} + 6,\, t_n + t_{\mathrm{fuse}}) + 64m + 200L + 64nk + t_{\mathrm{fuse}}\big) + 64n + 20 \le T_{\lim}.$$
  Thus at least $Qn - (n + p) \ge Qn - (n + k)$ lemmings are saved, using at most $n + k$ Bombers, zero deadly zones, and zero splat deaths.

- **($\Leftarrow$) Suppose some feasible solution (even with $B = \infty$ Bombers!) saves at least $Qn - (n + k)$ lemmings.**
  Let $B_U$ be the number of Bombers whose **detonation** (pin at explosion time) occurs inside $\bigcup_i R(u_i)$, $B_T$ the number whose **detonation** occurs inside $\bigcup_j T(S_j)$, and $\mathcal{S}_{\mathrm{open}} := \{S_j \in \mathcal{S} : T(S_j)\text{'s exit plug is opened}\}$.
  - Because $\bigcup_i R(u_i)$ and $\bigcup_j T(S_j)$ are disjoint (separated vertically by $L \ge 1$ `64px`-tall steel braid layers, and rooms within each layer are separated horizontally by $\ge 40$px of solid steel, while plugs are spaced by `56px` of steel), each lemming explodes at most once, inside at most one room, and opens at most one plug (any Bomber exploding inside the 100%-steel braid excavates zero cells by `Lemmings.tex` L171, L208). Thus the detonation sets counted by $B_U$ and $B_T$ are strictly disjoint, giving **total dead (bombed) lemmings $\ge B_U + B_T$**, and every opened exit plug in $T(S_j)$ requires a distinct detonation in $T(S_j)$, giving **$|\mathcal{S}_{\mathrm{open}}| \le B_T$**.
  - Since total lost lemmings is at most $n + k$, we have $B_U + B_T \le n + k$.
  - Every lemming originating in $R(u_i)$ can only leave $R(u_i)$ via a bombed plug $(u_i, S_j)$ (which requires a distinct detonation in $R(u_i)$), can only reach $T(S_j)$ through the unbreakable 100%-steel braid, and can only be saved if $S_j \in \mathcal{S}_{\mathrm{open}}$.
  - If some $u_i \in U$ had **no** edge to any $S_j \in \mathcal{S}_{\mathrm{open}}$ (or no bombed plug in $R(u_i)$), then **all** $Q$ lemmings from $R(u_i)$ would be lost, giving at most $Qn - Q = Qn - (n + k + 2) < Qn - (n + k)$ saved — contradiction!
  - Therefore: (a) every $R(u_i)$ has at least one bombed plug (requiring a distinct detonation in $R(u_i)$), so $B_U \ge n$; hence $|\mathcal{S}_{\mathrm{open}}| \le B_T \le (n + k) - B_U \le k$; and (b) every $u_i \in U$ has at least one edge to $\mathcal{S}_{\mathrm{open}}$.
  - Thus $\mathcal{S}_{\mathrm{open}}$ is a $\mathsf{Set\ Cover}$ of $U$ of size at most $k$. $\square$

---

## 5. Exact Verifier Receipt ([verify.py](verify.py), `RC=0`)

- `AST_SELF_AUDIT=PASS` (zero floats, zero divisions).
- Exact §2 `SwapBox` (`[16, 32)`/`[80, 96)`, shaft `[48, 64)`): 4/4 (`A_in_R`, `A_in_L`, `B_in_L`, `B_in_R`), exact direction preservation, `max_fall=23px <= 63px`, `< 200` ticks.
- Exact §2 zig-zag `IdentityBox` (`[16, 48)`, shaft `[32, 48)`, exit `[16, 32)`): 2/2 (`in_R`, `in_L`), exits at `x=31`, `max_fall=23px <= 63px`, `< 200` ticks.
- `9` `Set Cover` instances (including identity permutation `IDENT_2_2` and non-planar `K_{3,3}` / `K_{3,3}`-subgraph instances), with mandatory final `IdentityBox` layer (`L >= 1`), testing all 16 lane columns × both initial facing directions per wire continuously across all braid layers: 100% exact exit at `64p + 31`, `4×4` steel block alignment verified, `max_fall=39px`, `< 200` ticks/layer, exact saved-lemming equivalence `yes_lemmings == yes_cover` on all `9/9` instances.
- `3` full end-to-end level simulations (`IDENT_2_2`, `NP_4_4`, `K33_sub`) covering `R(u_i)` (`h_U=16`, Entrance at `y_U-12`, `8×1` plug, `h_sp=0`), braid (`L >= 1`), `T(S_j)` (`h_T=16`, `8×1` exit plug), and `16px` Exit chamber with minimal `4×4` Walker-only Exit trigger: both strict `L171` (`strict_mf <= 39`) and worst-case `L208` `±8px` steel-breach craters (`breach_mf <= 51 <= 59 < 63`) pass with zero splats and exact exit routing, plus verified `T_done_ub <= T_lim` (`ALL_VIGLIETTA_BOMBERS_EXACT_CHECKS_PASS!!`).
- *Verifier scope disclosure:* `verify.py` verifies exact pin-physics routing, `16×22` crater geometry (both `L171` and `L208`), `4×4` steel alignment, `4×4` Walker-only Exit triggering, fall distances, single-layer transit ticks, `T_done <= T_lim`, and combinatorial `Set Cover` equivalence; the multi-lemming round-robin release and `t_fuse` countdown scheduling are proved directly in §4.
