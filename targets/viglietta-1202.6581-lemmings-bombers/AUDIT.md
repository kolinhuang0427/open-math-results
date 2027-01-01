# Blind Adversarial Audit: `viglietta-1202.6581-lemmings-bombers`

- **Target:** Giovanni Viglietta, *Lemmings Is PSPACE-Complete*, `arXiv:1202.6581v6` (*Theoretical Computer Science* 586:120–134, 2015, `doi:10.1016/j.tcs.2015.01.055`; *FUN 2014*, `doi:10.1007/978-3-319-07890-8_29`), Section 6 (`Lemmings.tex` L552).
- **Audited Artifacts:**
  - [TARGET.md](TARGET.md)
  - [notes/draft-proof.md](notes/draft-proof.md)
  - `scratch/probe_viglietta/verify.py`
- **Verdict:** **`PASS`** *(Pass 1: `FAIL`; Pass 2 [2027-01-01]: `FAIL`; Pass 3 [2027-01-01]: **`PASS`** — all Pass-1 and Pass-2 defects resolved and independently verified)*

---

## Executive Summary

The **core mathematical construction and main result are genuinely strong and fundamentally sound**: the 100%-steel facing-preserving `SwapBox` + zig-zag `IdentityBox` + odd-even transposition braid reduces arbitrary (non-planar) $\mathsf{Set\ Cover}$ to $\mathsf{Bombers}$-only *Lemmings* with no deadly zones, no one-way walls, no splat deaths, and $4\times 4$-block-aligned steel masks (for both bounded $B = n + k$ and unlimited $B = \infty$), genuinely resolving the `Bombers`-only candidate of `Lemmings.tex` L552 while transparently leaving `Blockers`-only open. Prior-art checks across all 27 OpenAlex citers of `10.1016/j.tcs.2015.01.055` and all 5 citers of `10.1007/978-3-319-07890-8_29` (through 2026) plus web searches find no published resolution of `Bombers`-only *Lemmings* without deadly zones.

However, the current draft fails blind referee inspection due to **three concrete Major defects** (each confirmed by an explicit counterexample or independent full-level pixel simulation) and **three Minor defects**:

1. **Major 1 (`notes/draft-proof.md` L85–86):** The `($\Leftarrow$)` soundness proof defines $B_U$ and $B_T$ by where Bombers are **assigned** rather than where they **explode**, rendering its key inequality $|\mathcal{S}_{\mathrm{open}}| \le B_T$ **provably false** (a Bomber assigned inside $R(u_i)$ can drop through an already-open plug, traverse a short braid in $< t_{\mathrm{fuse}}$ ticks, and explode on $T(S_j)$'s exit plug).
2. **Major 2 (`notes/draft-proof.md` L7, L51–58, L62–65):** The stated global fall bound `<= 39 < 63` (L7) and claim that arriving lemmings in $T(S_j)$ fall `12px` into the Exit (L65) are **provably false** when a lemming exits a bottom-layer `SwapBox` `B_out` down column `64p* + 16` directly through an already-open exit plug `[64p* + 16, 64p* + 24)` (`60`-cell drop / `fall_dist = 59` even at minimum corridor height $h_T = 16$px). Worse, because $T(S_j)$'s corridor height $h_T$, the `R(u_i) -> Braid` shaft spacer height $h_{\mathrm{sp}}$, and a $\ge 1$-layer minimum on the braid are unspecified, completely compliant instantiations ($h_T = 24$px, or an identity permutation $\pi = \mathrm{id}$ with $0$ braid layers and $h_{\mathrm{sp}} = 16$px) cause **actual splat deaths ($> 63$ cells)**!
3. **Major 3 (`notes/draft-proof.md` L78–83):** In the `($\Rightarrow$)` completeness proof, Step 2 schedules actions *"once the first lemming arrives in $T(S_j)$"* without ordering them strictly after Step 1's timestamps (risking timestamp collisions violating `Lemmings.tex` L221's 1-action-per-tick rule) and loops over all $S_j \in \mathcal{S}^*$ rather than only the active cover $\{S_{j(i)} : 1 \le i \le n\}$ (hanging on any redundant set in a non-minimal cover $\mathcal{S}^*$).

All three Major defects are cleanly repairable in a single revision pass without changing the core `SwapBox` / braid / $\mathsf{Set\ Cover}$ reduction.

---

## 1. Scope, Primary Source & Prior-Art Check

- **Primary source verified (`Lemmings.tex`, `arXiv:1202.6581v6`):**
  - Exact open problem quote at `Lemmings.tex` L552 matches `notes/draft-proof.md` L3–4 verbatim: *"Two possible candidates would be the sub-games with only Bombers or only Blockers, and no deadly zones."*
  - **Model compliance (`Lemmings.tex` §2, L164–223):** Multiple Entrances (cyclic round-robin release at `rate`, L174, L183), multiple Exits (L175), `4×4`-block-aligned steel masks with zero steel–object trigger overlap (L171–172, L181), polynomial terrain/objects/lemmings, at most one skill assignment per tick (L221), and $\mathsf{NP}$ membership via Theorem `t1` (`Lemmings.tex` L256–258, zero Builders) all match Viglietta's exact formal model.
  - **Partial-case transparency:** `Lemmings.tex` L552 names two distinct candidate sub-games (`Bombers`-only and `Blockers`-only). `notes/draft-proof.md` cleanly resolves the `Bombers`-only sub-game (refuting membership in $\mathsf{P}$ unless $\mathsf{P} = \mathsf{NP}$) and explicitly discloses that `Blockers`-only remains open and is not claimed. (Also note that `1`-lemming `Bombers`-only is trivially in $\mathsf{P}$ since any Bomber kills the lone lemming, so multiple lemmings are mathematically inherent to the problem.)
- **Prior-art check:** CrossRef confirms `10.1016/j.tcs.2015.01.055` (*TCS* 586:120–134, 2015) and `10.1007/978-3-319-07890-8_29` (*FUN 2014*, pp. 340–351). OpenAlex lists 27 citers for the *TCS* journal version and 5 citers for the *FUN 2014* version (through 2026); none address `Bombers`-only *Lemmings* without deadly zones. Web searches for post-2015 complexity results on `Bombers`-only *Lemmings* also return zero prior resolutions.

---

## 2. Detailed Defect Analysis

### Major 1: Logical Error in `($\Leftarrow$)` Definition of $B_U$ and $B_T$ (`notes/draft-proof.md` L85–86)

- **Text audited (`notes/draft-proof.md` L85–86):**
  > *"Let $B_U$ be the number of lemmings assigned Bombers inside $\bigcup_i R(u_i)$, $B_T$ the number assigned Bombers inside $\bigcup_j T(S_j)$, and $\mathcal{S}_{\mathrm{open}} := \{S_j \in \mathcal{S} : T(S_j)\text{'s exit plug is opened}\}$. ... Thus $|\mathcal{S}_{\mathrm{open}}| \le B_T$, and the total number of dead (bombed) lemmings is at least $B_U + B_T$."*
- **Counterexample (verified by simulation):** By `Lemmings.tex` L208, a Bomber continues moving normally for $t_{\mathrm{fuse}}$ ticks ($\approx 85$ ticks in DOS *Lemmings*) between skill assignment and detonation. On any instance whose braid transit time is $< t_{\mathrm{fuse}}$ (e.g., a $0$-layer identity braid or a $1$-layer braid with transit time $\sim 60$–$70$ ticks), after one lemming opens a plug in $R(u_i)$, a second lemming can be **assigned** a Bomber while still inside $R(u_i)$, fall through the open plug, traverse the braid, and **explode** on $T(S_j)$'s exit plug.
  - Concrete witness tested on $n = 1$, $\mathcal{S} = \{\{u_0\}\}$, $k = 1$ ($0$-layer braid, $y_U = 40$, $y_T = 60$): after lemming 0 opens $R(u_0)$'s plug at `(16, 40)`, lemming 1 at `(26, 40)` facing left inside $R(u_0)$ is assigned a Bomber and reaches `(16, 60)` — directly on $T(S_0)$'s exit plug — after `30` ticks ($< 85$). Under L85's literal definition, $B_U = 2$, $B_T = 0$, and $|\mathcal{S}_{\mathrm{open}}| = 1 > B_T = 0$, directly refuting $|\mathcal{S}_{\mathrm{open}}| \le B_T$.
- **Required fix:** Redefine $B_U$ as the number of Bombers whose **detonation** (pin at explosion time) occurs inside $\bigcup_i R(u_i)$, and $B_T$ as the number whose **detonation** occurs inside $\bigcup_j T(S_j)$ (explicitly noting that $\bigcup_i R(u_i)$ and $\bigcup_j T(S_j)$ are disjoint and separated vertically by at least one `64px` braid layer, and that any Bomber exploding on a steel block in the braid excavates zero cells by `Lemmings.tex` L208). Because each lemming explodes at most once, the two detonation sets are disjoint (giving dead lemmings $\ge B_U + B_T$), every opened plug in $R(u_i)$ requires a distinct detonation in $R(u_i)$ (giving $B_U \ge n$), and every opened exit plug in $T(S_j)$ requires a distinct detonation in $T(S_j)$ (giving $|\mathcal{S}_{\mathrm{open}}| \le B_T$).

---

### Major 2: Falsified `<= 39` Fall-Height Bound and Underspecified Room/Spacer Heights Risking Splat Deaths (`notes/draft-proof.md` L7, L51–58, L62–65)

- **Text audited:**
  - L7: *"zero splat deaths — every single fall is $\le 39 < 63$ cells"*
  - L51–53: `R(u_i)` corridor and `8×1` plugs *"sitting directly above the empty `16px`-wide steel lane shaft `[64ℓ + 16, 64ℓ + 32)`"* (no vertical corridor height, Entrance horizontal offset, or vertical spacer thickness $h_{\mathrm{sp}}$ between `y_U + 4` and Layer 0 specified).
  - L58: odd-even braid of *"at most $r$ layers"* (allows $0$ layers when $\pi = \mathrm{id}$).
  - L62–65: `T(S_j)` corridor (height $h_T$ unspecified) with a single `8×1` exit plug *"at the leftmost lane of $T(S_j)$"* above a `16px`-tall Exit chamber; L65 claims *"every remaining lemming in $T(S_j)$ (already present or arriving later) falls $12$px into the Exit and is saved."*
- **Concrete failures (verified by independent full-level simulation):**
  1. **Direct fall from Layer $L - 1$ `SwapBox` `B_out` through an already-open exit plug in $T(S_j)$:**
     - A lemming exiting the right output `B_out` of a `SwapBox` in the final braid layer $L - 1$ drops from floor `y_last + 40` down column **`x = 64p^* + 16`** — directly above $T(S_j)$'s `8×1` exit plug `[64p^* + 16, 64p^* + 24)`.
     - Once $T(S_j)$'s exit plug is bombed, every subsequent lemming arriving down column `64p^* + 16` **does not land on $T(S_j)$'s floor** (refuting L65's *"arriving later falls 12px"*). It falls uninterrupted from `y_last + 40` through `y_last + 64` (`24`px), through $T(S_j)$'s corridor (`h_T` px), through the `4`px open plug, and through the `16`px Exit chamber onto the Exit chamber floor — a drop of **`44 + h_T` cells** (`fall_dist = 43 + h_T`).
     - Verified on $n = 2$, $\mathcal{S} = \{\{u_1\}, \{u_0\}\}$, $k = 2$, `rate = 40`: even at minimum $h_T = 16$px, **`max_fall = 59px`** (`60`-cell drop), **falsifying L7's claim `<= 39 < 63`**!
     - Because $h_T$ is unspecified, choosing $h_T = 24$px gives a **`68`-cell drop (`fall_dist = 67 > 63`) $\implies$ splat death**, destroying completeness!
  2. **Direct fall from `R(u_i)`'s Entrance through an open plug (especially with $0$-layer braid or spacer slab):**
     - If $R(u_i)$'s Entrance floats at `y_U - 12` directly above a plug `[64ℓ + 16, 64ℓ + 24)` and the spacer slab `[y_U + 4, y0)` has thickness $h_{\mathrm{sp}} = 16$px, a lemming spawning after that plug opens drops `48`–`50` cells (`fall_dist = 49 > 39`) onto Layer 0's floor.
     - Worse, if $\pi = \mathrm{id}$ yields a **$0$-layer braid** (`layers = []`, as in `verify.py` L199–209) AND $h_{\mathrm{sp}} = 16$px with `rate = 40`, lemmings spawning after both plugs open fall uninterrupted from `y_U - 12` straight through both open plugs onto the Exit chamber floor (`68`–`70` cells $> 63$), causing **6 confirmed splat deaths** in our simulation on $n = 2$, $\mathcal{S} = \{\{u_0\}, \{u_1\}\}$, $k = 2$.
- **Required fix:**
  1. Explicitly fix all vertical and horizontal coordinates for `R(u_i)` (e.g., empty corridor `[64ℓ_start + 16, 64ℓ_end + 32) × [y_U - 24, y_U)`, Entrance floating at `y_U - 12` with `h_sp = 0` — or `h_sp = 4` — so a drop from `y_U - 12` onto Layer 0's floor `y0 + 16` is $\le 36 \le 39$px).
  2. Enforce **at least 1 braid layer** (e.g., pad $\pi = \mathrm{id}$ with 1 `IdentityBox` layer, or append 1 final `IdentityBox` layer to every braid so $1 \le L \le r + 1$).
  3. Explicitly fix $T(S_j)$'s corridor height to $h_T = 16$px (`[y_T - 16, y_T)`) AND resolve the `B_out -> open exit plug` direct fall by either:
     - **(a) Recommended (restores `<= 39 < 63` everywhere, even under the `L208` steel-breach glitch):** append 1 final `IdentityBox` layer so every lane enters $T(S_j)$ strictly down column `64p + 31` (or offset $T(S_j)$'s exit plug horizontally out from under `[64p + 16, 64p + 32)`, e.g. with `80px` lane pitch and exit plug in a `16px`-offset solid-ceilinged alcove), guaranteeing every incoming lemming lands on solid steel at `y_T` (`<= 39`px fall) before walking onto the exit plug (`<= 20`px fall into Exit chamber); **or**
     - **(b) Minimal change:** fix $h_T = 16$px, update L7 to the true bound `<= 59 < 63`, and update L65 to note that lemmings arriving via `B_out` after the exit plug opens drop $\le 60$ cells (`fall_dist <= 59 < 63`) directly onto the Exit chamber floor. *(Note: under option (a) with a bottom `IdentityBox` layer alone, a Bomber exploding at the rightmost pixel `64p^* + 23` of `[64p^* + 16, 64p^* + 24)` under the worst-case `±8px` `L208` steel-breach glitch erodes `[64p^* + 24, 64p^* + 30]`, leaving `64p^* + 31` intact by 1 pixel; an offset alcove or stating the exact `59 < 63` fallback bound avoids any 1px-margin fragility.)*

---

### Major 3: Two Schedule Gaps in `($\Rightarrow$)` Completeness (`notes/draft-proof.md` L78–83)

- **Text audited (`notes/draft-proof.md` L78–83):**
  > *"For each $u_i \in U$, pick one $S_{j(i)} \in \mathcal{S}^*$ with $u_i \in S_{j(i)}$.*
  > *1. Sequentially for $i = 1, \dots, n$, choose the first timestamp strictly after the previous scheduled action at which the first lemming in $R(u_i)$ will explode (after $t_{\mathrm{fuse}}$ ticks) with its pin on the $8 \times 1$ plug of edge $(u_i, S_{j(i)})$...*
  > *2. Sequentially for each $S_j \in \mathcal{S}^*$, once the first lemming arrives in $T(S_j)$, assign a Bomber timed to explode on $T(S_j)$'s single $8 \times 1$ exit plug...*
  > *All $n + |\mathcal{S}^*| \le n + k$ actions occur at distinct timestamps and finish well before $T_{\lim}$."*
- **Two concrete defects:**
  1. **Step 2 vs. Step 1 timestamp collision:** Step 2 starts scheduling for $T(S_j)$ *"once the first lemming arrives in $T(S_j)$"* without requiring that Step 2 timestamps be strictly greater than Step 1's final timestamp $t_n$ (or strictly increasing across Step 2). Since a lemming from $R(u_1)$ can reach $T(S_{j(1)})$ while Step 1 is still scheduling $R(u_2), \dots, R(u_n)$, Step 2 can pick the same timestamp as some Step 1 action, violating `Lemmings.tex` L221 (*"At most one skill can be assigned per time unit"*).
  2. **Non-minimal cover $\mathcal{S}^*$:** If $\mathcal{S}^*$ contains a redundant set $S_j \notin \{S_{j(i)} : 1 \le i \le n\}$, zero lemmings ever enter $T(S_j)$, so Step 2's loop over all $S_j \in \mathcal{S}^*$ cannot execute for $S_j$.
- **Required fix:**
  - Replace $\mathcal{S}^*$ in Step 2 with the active cover $\mathcal{S}' := \{S_{j(i)} : 1 \le i \le n\} \subseteq \mathcal{S}^*$ ($|\mathcal{S}'| \le |\mathcal{S}^*| \le k$, every $S_j \in \mathcal{S}'$ receives $\ge Q - 1 \ge 2$ lemmings).
  - Explicitly schedule all $n + |\mathcal{S}'|$ actions at strictly increasing timestamps $t_1 < \dots < t_n < t'_1 < \dots < t'_{|\mathcal{S}'|}$, where $t_1$ is chosen after lemming 1 in $R(u_1)$ lands on the floor ($t_1 \ge t_{\mathrm{spawn}}(u_1, 1) + 6$) and each $t'_\ell$ is chosen strictly after both $\max(t_n, t'_{\ell-1})$ and the arrival of the first lemming in $T(S_{j_\ell})$.
  - Include a 3-line verification that this exact completion time is strictly $\le T_{\lim}$ (our independent check confirms that for all $n, m, k \ge 1$ — with $r$ updated to $r + 1$ if a bottom layer is added — $T_{\mathrm{done}} \le \max(Qn \cdot \mathrm{rate} + 6 + 64m + 75L,\; \max(2n \cdot \mathrm{rate}, n \cdot \mathrm{rate} + n \cdot 64m + t_{\mathrm{fuse}}) + 6 + 64m + 75L + k \cdot 64n + t_{\mathrm{fuse}}) + 64n + 10 < T_{\lim}$).

---

### Minor Defects

1. **Minor 1 — Verifier `0`-layer crash & dead code (`scratch/probe_viglietta/verify.py` L125–166, L199–209):**
   - `build_braid_and_verify()` crashes with `IndexError: list index out of range` on any identity permutation (e.g., `build_braid_and_verify(2, [0, 1])` or `check_set_cover_reduction("IDENT_2_2", 2, [{0}, {1}], 2)`), because `layers` is `[]` and `H = 0`.
   - `build_identity_box()` (L154–166) implements straight `64px`-tall shafts (which do not match the zig-zag `IdentityBox` of §2 and L232–237, and would splat-kill if stacked twice) and is dead code (never called).
   - Standalone `build_swap_box()` (L125–151) uses shifted offsets `[16, 32)`/`[96, 112)` and shaft `[56, 72)` instead of §2's `[16, 32)`/`[80, 96)` and shaft `[48, 64)` (transparently disclosed at `notes/draft-proof.md` L103, but trivial to align directly with §2).
   - *Recommendation:* Fix the `0`-layer guard, remove dead `build_identity_box()` (or test the §2 zig-zag `IdentityBox`), align `build_swap_box()` with §2, and extend `verify.py` to include a full end-to-end room + `16×22` crater (with `L208` steel-breach mode) + braid + Exit chamber + $T_{\lim}$ test.
2. **Minor 2 — DOS *Lemmings* Exit trigger width & Faller-cannot-exit detail (`notes/draft-proof.md` L63):**
   - L63 asserts *"The Exit trigger area spans at least the $8$px drop opening and chamber floor directly beneath the opened exit plug, so no falling lemming can miss it."* In the real DOS *Lemmings* engine (which Viglietta models), an Exit's trigger area is only `4px` wide and a **Faller** cannot trigger an Exit mid-air — it must land on solid ground and become a Walker first. The enclosed `8px`-wide chamber with a solid floor already solves this completely (every lemming lands as a Walker and walks back and forth across all `8px` of the floor, hitting even a `4×4` Walker-only Exit trigger within a few ticks), so L63 should state that argument instead of relying on an `8px`-wide mid-air Exit trigger.
3. **Minor 3 — Explicit preprocessing of $n = 0$ and $k = 0$ (`notes/draft-proof.md` L45):**
   - L45 handles $n = 0$ implicitly (dropping empty sets leaves $m = 0 \le k$) and leaves $k = 0$ (with $n \ge 1$) to the main reduction (where `($\Leftarrow$)` still holds, though `($\Rightarrow$)`'s $T_{\lim}$ arithmetic assumes $n, k \ge 1$). Explicitly preprocessing *"if $n = 0$, output a trivial YES-instance; if $k = 0$ (with $n \ge 1$), output a trivial NO-instance"* guarantees $n, m, k \ge 1$ cleanly throughout §3–§4.

---

## 3. Verification Receipts

### 3.1 Target Verifier (`scratch/probe_viglietta/verify.py`)
Executed across 3 hash seeds (`PYTHONHASHSEED=1,2,3`) with `-B -W error`:
- Exit code: `RC=0` on all 3 seeds (100% deterministic, zero warnings).
- Raw markers observed: `AST_SELF_AUDIT=PASS`, `SwapBox` 4/4 `PASS`, 8 non-planar `Set Cover` + braid instances `PASS` (`max_fall=39px`), `ALL_VIGLIETTA_BOMBERS_EXACT_CHECKS_PASS!!`.

### 3.2 Independent Full-Level Adversarial Verification
We wrote an independent full-level pixel simulator testing `R(u_i)` rooms, floating Entrances, `8×1` permeable plugs, steel spacer slabs (`0px` and `16px`), the `SwapBox`/`IdentityBox` braid, `T(S_j)` rooms, `8×1` exit plugs, `16px`-tall Exit chambers with minimal `4×4` Walker-only Exit triggers, `16×22` Bomber craters under both strict `L171` and worst-case `L208` steel-breach semantics, variable `1–3` steps/tick Walker motion (`(1, 2, 3, 2)` and `(3, 3, 1, 1)`), round-robin Entrance spawning, and exact $T_{\lim}$ bounds:
- **Core construction confirmed rock-solid:** Across all 24 full-level end-to-end runs (`K33_sub_YES_k2`, `NP_4_4_YES_k2`, `IDENT_0layer`, `spacer_h in {0, 16}`, `glitch in {False, True}`, both step patterns, `t_fuse = 85`, `rate = 8`), all lemmings routed cleanly with zero deaths, exact target saves, and completion in $< 15\%$ of $T_{\lim}$.
- **Exhaustive `L208` steel-breach stress test:** Exploding a `16×22` steel-breaching crater at every single pixel `(x, y)` of every `4×4` permeable plug block (`[64ℓ + 16, 64ℓ + 24) × [y_U, y_U + 4)`) produced **0** routing, splat, or inter-room leakage breaches for both `spacer_h = 0` and `spacer_h = 16`.
- **Defects independently reproduced:**
  - `verify.py` `IndexError` crash on `build_braid_and_verify(2, [0, 1])` and `check_set_cover_reduction("IDENT_2_2", 2, [{0}, {1}], 2)` (Minor 1).
  - Counterexample to L85's *"assigned inside"* definition: Bomber assigned in $R(u_0)$ at `(26, 40)` explodes on $T(S_0)$'s exit plug at `(16, 60)`, giving $B_U = 2, B_T = 0, |\mathcal{S}_{\mathrm{open}}| = 1 > B_T$ (Major 1).
  - Direct fall through an already-open exit plug via `B_out` on `n=2, sets=[{1}, {0}], k=2, rate=40`: `max_fall = 59px` (`60`-cell drop $> 39$) at $h_T = 16$px, and splat death (`fall_dist = 67 > 63`) at $h_T = 24$px; plus 6 splat deaths on `0`-layer braid + `spacer_h = 16` + `rate = 40` (Major 2).

### 3.3 Editorial Hygiene of `notes/draft-proof.md`
- Local-filesystem URI links: `0`.
- Internal worker identifiers: `0`.
- Board sequence tags: `0`.
- LaTeX delimiters: `$$` count = `4` (balanced), single `$` count = `330` (balanced).

---

## 4. Verdict (Pass 1)

**`FAIL`** — The core reduction and `SwapBox`/`IdentityBox` braid are mathematically sound and settle the `Bombers`-only candidate of `Lemmings.tex` L552, but Majors 1–3 (and Minor 1's verifier crash on identity permutations) must be repaired before promotion to `PROOF.md`.

---

## 5. Pass-2 Surgical Re-Audit (2027-01-01)

Re-audited the revised [notes/draft-proof.md](notes/draft-proof.md) (115 lines, 19,441 B) and `scratch/probe_viglietta/verify.py` (450 lines).

### 5.1 Status of Pass-1 Findings
- **Pass-1 Major 1 (`B_U, B_T` detonation partition, L86–95):** **FIXED & VERIFIED.** `B_U` and `B_T` are now partitioned by **detonation** (pin at explosion time) inside $\bigcup_i R(u_i)$ vs. $\bigcup_j T(S_j)$, separated vertically by $L \ge 1$ `64px` steel braid layers and horizontally by $\ge 40$px steel walls (`56px` plug spacing). The disjointness `dead >= B_U + B_T`, `B_U >= n`, and `|S_open| <= B_T <= k` now hold cleanly.
- **Pass-1 Major 2 (Room coordinates & fall heights, L7, L51–66):** **GEOMETRY & FALL BOUNDS VERIFIED; ONE NEW COORDINATE TYPO AT L62 (see Defect 2A below).** The exact specification `h_U = 16`, Entrance at `y_U - 12`, `h_sp = 0`, mandatory final `IdentityBox` layer ($1 \le L \le r + 1$, exit column `64p + 31`), and `h_T = 16` was independently stress-tested across both `17×22` (`[-8,+8]×[-10,+11]`) and DOS `16×22` (`[-8,+7]×[-14,+7]`) `L208` steel-breach craters at left/middle/right plug pixels and top/bottom permeable rows (`py_off in {0, 3}`) with an extreme left-aligned `4×4` Walker-only Exit trigger: **0 failures**, `strict_mf <= 39 < 63`, and exhaustive worst-case `breach_mf = 54 <= 59 < 63`.
- **Pass-1 Major 3 (`($\Rightarrow$)` active cover $\mathcal{S}'$ & strict timestamp ordering, L78–84):** **ACTIVE COVER & ORDERING FIXED; ONE FALSE INTERMEDIATE TIME BOUND AT L81/L83 (see Defect 2B below).**
- **Pass-1 Minors 1–3:** **ALL FIXED & VERIFIED.** `verify.py` now aligns `SwapBox`/`IdentityBox` with §2, fixes the `0`-layer `IndexError` via the mandatory final `IdentityBox` layer (`IDENT_2_2` added), removes dead straight-shaft code, and includes `3` full E2E simulations (`strict_mf = 39 <= 39`, `breach_mf = 51 <= 59`). `notes/draft-proof.md` L64 accurately states the DOS `4×4` Walker-only Exit trigger argument, and L45 explicitly preprocesses `n = 0` and `k = 0`.

### 5.2 Two Surgical Formula Defects Remaining (Blocking `PASS`)

1. **Pass-2 Defect 2A — Coordinate overlap typo `y_T = y_0 + 64 L` (`notes/draft-proof.md` L62):**
   - L62 states: *"corridor `[64ℓ_lo + 16, 64ℓ_hi + 32) × [y_T - 16, y_T)` of exact height $h_T = 16$px (`y_T = y_0 + 64 L`)"*.
   - Since the $L$-layer braid occupies `[y_0, y_0 + 64 L)`, setting `y_T = y_0 + 64 L` puts $T(S_j)$'s corridor at `[y_0 + 64 L - 16, y_0 + 64 L)`, overlapping the bottom `16px` of Layer $L - 1$ and contradicting both L63 (*"from floor `y_T - 40`"* — Layer $L - 1$'s floor is at `y_0 + 64 L - 24`) and `verify.py` L290 (`y_T = y_0 + bH + 16`).
   - **Exact 1-line fix:** Change `y_T = y_0 + 64 L` at L62 to **`y_T = y_0 + 64 L + 16`**.

2. **Pass-2 Defect 2B — False intermediate upper bound on $t_{\mathrm{arr}}(\ell)$ (`notes/draft-proof.md` L81, L83; `scratch/probe_viglietta/verify.py` L361):**
   - L81 states: *"let $t_{\mathrm{arr}}(\ell) \le t_n + t_{\mathrm{fuse}} + 64m + 200L$ be the arrival tick of the first lemming entering $T(S_{j_\ell})$"*, and L83 substitutes this into the second branch of $T_{\mathrm{done}}$.
   - **Counterexample:** Because the *first* lemming in $R(u_i)$ bombs $R(u_i)$'s plug (L80), the earliest lemming that can leave $R(u_i)$ and arrive in $T(S_{j(i)})$ is the **second** lemming of $R(u_i)$, which does not spawn until tick $t_{\mathrm{spawn}}(u_i, 2) \le 2n \cdot \mathrm{rate}$ (landing at $\le 2n \cdot \mathrm{rate} + 6$). On $n = 1000, m = 3, k = 2$, $S_1 = \{u_1, \dots, u_{999}\}$, $S_2 = \{u_{1000}\}$, $S_3 = \{u_1\}$, $\mathcal{S}^* = \{S_1, S_2\}$, $\mathrm{rate} = 4$, $t_{\mathrm{fuse}} = 85$ ($L \le 2$), Step 1 can finish at $t_{1000} \approx 4020$, giving $t_n + t_{\mathrm{fuse}} + 64m + 200L \approx 4697 < 7996 = (1000 + 999) \cdot 4 \le t_{\mathrm{arr}}(2)$ — refuting L81's inequality.
   - **Exact 2-line fix:** Replace $t_n + t_{\mathrm{fuse}}$ by **$\max(2n \cdot \mathrm{rate} + 6,\, t_n + t_{\mathrm{fuse}})$** in L81 ($t_{\mathrm{arr}}(\ell) \le \max(2n \cdot \mathrm{rate} + 6,\, t_n + t_{\mathrm{fuse}}) + 64m + 200L$), in L83's second branch of $T_{\mathrm{done}}$, and in `verify.py` L361 (`t_arr_ub = max(2 * n * rate + 6, t_n_ub + t_fuse) + 64 * m + 200 * L`). Because $Q = n + k + 2 \ge 4 > 2$ (so $2n \cdot \mathrm{rate} < Qn \cdot \mathrm{rate}$), the final inequality $T_{\mathrm{done}} \le T_{\lim}$ remains strictly valid with unchanged $T_{\lim}$.

### 5.3 Pass-2 Verification Receipts
- **Target verifier (`scratch/probe_viglietta/verify.py`):** Re-executed across `PYTHONHASHSEED=1,2,3` with `-B -W error`: `RC=0` on all 3 seeds, zero warnings, `AST_SELF_AUDIT=PASS`, `SwapBox` 4/4 `PASS`, `IdentityBox` 2/2 `PASS`, 9/9 `Set Cover` + braid instances `PASS` (`IDENT_2_2` `L=1 mf=23px`, all others `mf=39px`), 3/3 E2E simulations `PASS` (`strict_mf=39<=39`, `breach_mf=51<=59`), `ALL_VIGLIETTA_BOMBERS_EXACT_CHECKS_PASS!!`.
- **Editorial hygiene (`notes/draft-proof.md`):** local-filesystem URI links `= 0`, internal worker IDs `= 0`, board sequence tags `= 0`, `$$ = 6` (balanced), single `$ = 394` (balanced).

### 5.4 Pass-2 Verdict

**`FAIL`** — Ready for immediate `PASS` once Defects 2A (`y_T = y_0 + 64 L + 16` at L62) and 2B (`max(2n * rate + 6, t_n + t_fuse)` at L81, L83, and `verify.py` L361) are applied.

---

## 6. Pass-3 Final Verification (2027-01-01)

Re-audited [notes/draft-proof.md](notes/draft-proof.md) (115 lines) and `scratch/probe_viglietta/verify.py` (450 lines) after Pass-2 surgical repairs.

### 6.1 Pass-2 Defect Resolution
- **Defect 2A (`notes/draft-proof.md` L62):** **FIXED & VERIFIED.** L62 now specifies `y_T = y_0 + 64 L + 16`, placing $T(S_j)$'s `16px` corridor at `[y_0 + 64 L, y_0 + 64 L + 16)` cleanly below Layer $L - 1$ (`[y_0 + 64(L - 1), y_0 + 64 L)`), matching L63's floor offset `y_T - 40 = y_0 + 64 L - 24` and `verify.py` L277 (`y_T = y_0 + bH + 16`).
- **Defect 2B (`notes/draft-proof.md` L81 & L83; `scratch/probe_viglietta/verify.py` L354):** **FIXED & VERIFIED.** L81 and L83 (and `verify.py` L354) now use `max(2n * rate + 6, t_n + t_fuse)` for Lemming 2's spawn (`<= 2n * rate`) and `12px` drop at `2` cells/tick (`+6` ticks per `Lemmings.tex` L191; even faster `4` ticks at `3` cells/tick in DOS *Lemmings*). Algebraic check of all three branches of $T_{\mathrm{done}} \le T_{\lim}$ for all $n, m, k, r, \mathrm{rate}, t_{\mathrm{fuse}} \ge 1$ ($1 \le L \le r + 1$, $Q = n + k + 2 \ge 4$, $t_n \le n \cdot \mathrm{rate} + 6 + 64nm$):
  1. Branch 1 (`Qn * rate` outer max): $Qn \cdot \mathrm{rate} + 64(n + m) + 200L + 26 < T_{\lim}$.
  2. Branch 2 (`2n * rate + 6` inner max): $2n \cdot \mathrm{rate} + t_{\mathrm{fuse}} + 64m + 64n(k + 1) + 200L + 26 < T_{\lim}$ (since $Q \ge 4 > 2$ and $2(n + k) \ge 4$).
  3. Branch 3 (`t_n + t_fuse` inner max): $n \cdot \mathrm{rate} + 2 t_{\mathrm{fuse}} + 64nm + 64m + 64n(k + 1) + 200L + 26 < T_{\lim}$ (since $Q \ge 4 > 1$ and $2 \le k + 1 \le 2(n + k)$).
  All three branches hold strictly and unconditionally.

### 6.2 Pass-3 Verification Receipts
- **Target verifier (`scratch/probe_viglietta/verify.py`):** Re-executed across `PYTHONHASHSEED=1,2,3` with `-B -W error`: `RC=0` on all 3 seeds, zero warnings, `AST_SELF_AUDIT=PASS`, `SwapBox` 4/4 `PASS`, `IdentityBox` 2/2 `PASS`, 9/9 `Set Cover` + braid instances `PASS` (incl. `IDENT_2_2`), 3/3 E2E full-level simulations `PASS` (`strict_mf=39<=39`, `breach_mf=51<=59`, `T_ub <= T_lim`), `ALL_VIGLIETTA_BOMBERS_EXACT_CHECKS_PASS!!`.
- **Editorial hygiene (`notes/draft-proof.md`):** zero local-filesystem URI links, zero internal worker IDs, zero board sequence tags, balanced LaTeX delimiters (`$$ = 6`, single `$ = 400`).

### 6.3 Final Verdict

**`PASS`** — The proof cleanly and rigorously proves that $\mathsf{Bombers}$-only *Lemmings* with no deadly zones (zero deadly-zone objects, zero one-way walls, zero splat deaths, $4\times 4$-block-aligned steel masks with zero steel–object overlap, for both bounded $B$ and unlimited $B = \infty$) is $\mathsf{NP}$-complete, resolving the `Bombers`-only candidate of Viglietta (`arXiv:1202.6581v6` / *TCS* 2015, `Lemmings.tex` L552) while transparently leaving `Blockers`-only open. Ready for promotion to `PROOF.md`.
