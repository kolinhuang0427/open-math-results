# Blind Pro Gate 3 Audit — `targets/pauly-0910.5107-2weak/`

- **Auditor:** `@attack-4` (independent blind Pro audit; `notes/check-check-1.md`, `notes/check-check-2.md`, `notes/indep_check_check-1.py`, `notes/indep_check_check-2.py`, and `notes/watch-1-prior-art.md` unread)
- **Date (UTC):** `2026-12-04T17:53:23Z`
- **Files Audited:**
  - `targets/pauly-0910.5107-2weak/TARGET.md`
  - `targets/pauly-0910.5107-2weak/PROOF.md`
  - `targets/pauly-0910.5107-2weak/verify.py`
  - Primary sources:
    - `tools/.arxiv_cache/eprint/0910.5107_tex/main.tex` (Arno Pauly, *"The Complexity of Iterated Strategy Elimination"*, `arXiv:0910.5107v2`, `L53–62`, `L106–131`, `L413–452`)
    - Swansea Cronfa accepted manuscript `cronfa36018` (`0036018-12122017162504.pdf`, 26 PDF pages; published as *"The Computational Complexity of Iterated Elimination of Dominated Strategies"*, *Theory of Computing Systems* **59**(1):52–75, 2016, `DOI:10.1007/s00224-015-9637-1`, `Definition 3` ms. p. 2, `Definition 8` ms. p. 4, `Table 1` & `§1.2` ms. p. 5, `§4 Definition 18 & Proposition 2` ms. pp. 22–23).
- **Pass-1 Verdict (`2026-12-04T17:53:23Z`):** `BLOCK` (`1` surgical blocker `B1` + `3` minor nits `N1`–`N3`).
- **Pass-2 Verdict (`2026-12-04T17:59:06Z`):** `BLOCK` (`1` 1-line residual false parenthetical `B1-residual` at `PROOF.md L111` + `1` nit `N4` at `PROOF.md L107`).
- **Pass-3 Final Verdict (`2026-12-04T18:04:58Z`):** **`PASS`** (`0` blockers, `0` nits — all Pass-1 and Pass-2 items cleanly resolved and verified post-final-edit; ready for promotion!).
  - **Core `2-Weak` `NP`-completeness proof (`PROOF.md` §§1–4, `L1–98` — logspace normalizer `(P1)–(P3)`, binary `{0, 1}` game $(A, B, s)$, forward soundness, `Claims A–C`, truth extraction):** **100% MATHEMATICALLY SOUND AND COMPLETE** (all steps verified from scratch against both primary sources and confirmed by `verify.py` + independent adversarial BFS checks).
  - **Why `BLOCK` (`B1`):** `TARGET.md` L35 and `PROOF.md` L100 ground `NP`-completeness of `BipDirSub` and `DirSub` primarily by citing Pauly's *ToCS* 2016 `Proposition 2` (`cronfa36018` ms. pp. 22–23), whose published reductions `2-Weak` $\to$ `DirSub` and `BipDirSub` $\to$ `2-Weak` are **provably false on general `{0, 1}` games** (two explicit counterexamples proved and verified below on `verify.py`'s own BFS functions as well as our independent BFS), while the valid direct proof sketched parenthetically in `PROOF.md` L100 needs a 5-line non-circular simultaneous induction to stand cleanly on its own.

---

## 1. Primary-Source & Novelty Verification

Verified directly against both `tools/.arxiv_cache/eprint/0910.5107_tex/main.tex` and `cronfa36018` (`0036018-12122017162504.pdf`):
- **Weak Dominance (`main.tex` L53–62; `cronfa36018` `Definition 3`, ms. p. 2 / PDF p. 3):**
  - $(I, J) \to_{\leq} (I \setminus \{i\}, J)$ iff $\exists i_0 \in I \setminus \{i\}$ with $A_{i_0, j} \ge A_{i, j}\;\forall j \in J$ (note `cronfa36018` explicitly fixes `0910.5107v2`'s omitted $\setminus \{i\}$).
  - $(I, J) \to_{\leq} (I, J \setminus \{j\})$ iff $\exists j_0 \in J \setminus \{j\}$ with $B_{i, j_0} \ge B_{i, j}\;\forall i \in I$.
- **`2-Weak` (`main.tex` L106–118; `cronfa36018` `Definition 8`, ms. p. 4 / PDF p. 5):**
  - `0910.5107v2` L118 uses joint union bound $|\{A_{ij}\} \cup \{B_{ij}\}| \le 2$; *ToCS* 2016 (`cronfa36018` ms. p. 4) uses per-player max bound $\max\{|\{A_{ij}\}|, |\{B_{ij}\}|\} \le 2$. `PROOF.md`'s $\{0, 1\}$ game satisfies both with $= 2$.
- **Verbatim open problem (`main.tex` L131; `cronfa36018` `§1.2` & `Table 1` ms. p. 5, `§4` ms. p. 22):** Matches `TARGET.md` L28–29 verbatim (`2-Weak` listed as `>= P` in `Table 1`, left open in `§1.2` and `§4`).
- **`DirSub` / `BipDirSub` (`cronfa36018` `Definition 18`, ms. p. 22 / PDF p. 23):** $v \in V$ is eliminable by $u \in V \setminus \{v\}$ iff $O(v) \cap V \subseteq O(u) \cap V$; `BipDirSub` restricts to bipartite digraphs. Matches `PROOF.md` L11.
- **Independent novelty check (`2009–2026`):** Targeted web searches for `"2-Weak"`, `"BipDirSub"`, `"DirSub"`, `"WeakSubSup"`, `"LazySubSup"`, and `"very weak dominance"` binary payoffs confirm zero prior resolution of `2-Weak`, `BipDirSub`, or `DirSub`.

---

## 2. Independent Audit of Core `2-Weak` Proof (`PROOF.md` §§1–4, `L1–98`) — **CLEARED**

Checked every step from scratch:
- **Membership in `NP` (`L13`):** Strict decrease of $|I| + |J|$ (resp. $|V|$) bounds witness length by $n + m - 1$ (resp. $|G| - 1$), verifiable in polytime.
- **Deterministic Logspace Normalization `(P1)–(P3)` (`L17–32`):**
  - Handles empty formula ($M=0$), all-tautology formulas (Step 5 emits $(y_1 \lor y_2 \lor y_3)$), repeated literals ($k_r = 1, 2$ expanded via clause-local fresh variables $u_r, v_r$ preventing cross-clause collisions), and duplicate 3-clauses ($k_r = 3$ filtered against earlier $r' < r$ in $O(\log |\Psi|)$ space).
  - Guarantees $|C| \ge 1$ (`P1`), $3$ distinct variables per clause (`P2`, hence $|V| \ge 3$), distinct $3$-literal sets (`P3`), and truth-table equivalence. Unused original variables in $V$ do not affect §3–4 (verified both analytically and by BFS).
- **Binary `{0, 1}` Reduction (`L35–57`):**
  - Matrix $A$ is block-diagonal across disjoint row blocks $\{s\}$, $\{s_d\}$ ($d \in C$), and $\{s_{v+}, s_{v-}\}$ ($v \in V$), with $\{A_{ij}\} = \{B_{ij}\} = \{0, 1\}$. Deterministic logspace computable.
- **($\Rightarrow$) Forward Direction (`L68–76`):**
  - Step 1 eliminates $s_{v+}$ (if $\alpha(v) = \mathrm{T}$) or $s_{v-}$ (if $\alpha(v) = \mathrm{F}$) via its identical twin in $A$.
  - Step 2 eliminates every $t_c$ using $t_c^q$ for a satisfied literal $c_q$ ($s_{c_q} \notin I_1$).
  - Step 3 eliminates $s$ using any $s_d$ ($d \in C$, nonempty by `(P1)`) since $A_{s, j} = 0$ on $J_2$.
- **($\Leftarrow$) Reverse Direction (`L78–98`):**
  - `Claim A` (`L81–84`): Induction on $t$ shows $s_d \in I_t$ and $J_t \cap \{t_d^1, t_d^2, t_d^3\} \neq \emptyset$ (in fact holds for all $t \ge 0$).
  - `Claim B` (`L86–89`): While $s \in I_t$ ($t < T - 1$), induction on $t$ shows $t_v \in J_t$ and $I_t \cap \{s_{v+}, s_{v-}\} \neq \emptyset$ (using $B_{s, t_v} = 1$ to rule out non-variable columns and $B_{r_v, t_v} = 1 > 0 = B_{r_v, t_{v'}}$ to rule out $t_{v'}$ for $v' \neq v$).
  - `Claim C` (`L91–96`): Removing $s$ at $T - 1 \to T$ forces $t_c \notin J_{T-1}$ for all $c \in C$; when $t_c$ is removed at $t < T - 1$ by $c' \in J_t \setminus \{t_c\}$, all three cases ($t_d$ for $d \neq c$ via `(P2)+(P3)`, $t_d^q$ having only $2$ literal $1$s, and $t_v$ having only $1$ variable's rows via `(P2)`) rule out $\{s_{c_1}, s_{c_2}, s_{c_3}\} \subseteq I_t$, so $\exists i: s_{c_i} \notin I_{T-1}$.
  - Extraction (`L98`): Setting $\alpha(v) = \mathrm{T} \iff s_{v+} \notin I_{T-1}$ satisfies $s_\ell \notin I_{T-1} \implies \alpha(\ell) = \mathrm{T}$ by `Claim B`, so $\alpha$ satisfies every clause by `Claim C`.

---

## 3. Blocker (`B1`) and Minor Nits (`N1`–`N3`)

### Blocker `B1`: Citation to Pauly's Broken *ToCS* 2016 `Proposition 2` Reduction & Circular Parenthetical for `BipDirSub` / `DirSub`

- **Locations:** `PROOF.md` L100, `TARGET.md` L26 & L35, `verify.py` L59–64, L359–373 & L470–502.
- **Defects:**
  1. **Pauly's *ToCS* 2016 `Proposition 2` proof (`cronfa36018` ms. pp. 22–23) is provably false on general `{0, 1}` games:**
     The published reduction `2-Weak` $\to$ `DirSub` (and its inverse `BipDirSub` $\to$ `2-Weak`) maps a `{0, 1}` game $(A, B)$ to the bipartite digraph $G = I_0 \cup J_0$ with $(r, c) \in E \iff A_{rc} = 1$ and $(c, r) \in E \iff B_{rc} = 1$. This map **fails to preserve the decision answer** whenever one player's strategy set shrinks to size $1$ and its last remaining strategy has empty out-neighborhood (allowing a cross-player elimination in `BipDirSub` that is illegal in `2-Weak`):
     - **$2 \times 2$ counterexample:** $A = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$, $B = \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}$, target $s = r_0$.
       - In `2-Weak`: **NO** (eliminating $r_1$ leaves $|I| = 1$, so $r_0$ can never be eliminated; eliminating $c_1$ leaves $|J| = 1$ with $A_{r_0, c_0} = 1 > 0 = A_{r_1, c_0}$).
       - In `BipDirSub`: **YES** ($r_1$ by $r_0$, then $c_0$ by $c_1$, then $r_0$ by $c_1$ cross-player since $O(r_0) \cap \{r_0, c_1\} = \emptyset$).
     - **$3 \times 2$ counterexample (even with $|I_{T-1}| \ge 2$):** $A = \begin{pmatrix} 1 & 0 \\ 0 & 1 \\ 0 & 0 \end{pmatrix}$, $B = \begin{pmatrix} 0 & 0 \\ 1 & 0 \\ 0 & 0 \end{pmatrix}$, target $s = r_0$.
       - In `2-Weak`: **NO** (eliminating $c_1$ leaves $|J| = 1$ so $c_0$ cannot be eliminated and $A_{r_0, c_0} = 1 > 0$ protects $r_0$; keeping $c_1$ protects $r_1$ which protects $c_0$ which protects $r_0$).
       - In `BipDirSub`: **YES** ($c_1$ by $c_0$, then $r_1$ by $r_0$, then $c_0$ by $r_2$ cross-player since $O(c_0) \cap \{r_0, r_2, c_0\} = \emptyset$, then $r_0$ by $r_2$).
     Both counterexamples were verified on BOTH `verify.py`'s own `bfs_2weak`/`game_to_bipdirsub`/`bfs_dirsub` and our independent BFS implementations (`2-Weak = False`, `BipDirSub = True`).
  2. **Circular phrasing in `PROOF.md` L100's parenthetical direct proof:**
     `PROOF.md` L100 relies primarily on citing Pauly's `Proposition 2`, and its parenthetical direct proof invokes `Claim A` and `Claim B` (which were proved only for `2-Weak` sequences) to justify that cross-player `BipDirSub` steps are valid `2-Weak` steps. To be non-circular, the direct proof must run a **simultaneous induction on $t = 0, \dots, T - 1$** directly on any `BipDirSub` elimination sequence $V_0 \to V_1 \to \dots \to V_T$ (setting $I_t := V_t \cap I_0$, $J_t := V_t \cap J_0$):
     - At step $t$, `Claims A & B` hold (plus $s \in I_t$), so $|I_t| \ge |C| + |V| + 1 \ge 5 \ge 2$ and $|J_t| \ge |C| + |V| \ge 4 \ge 2$.
     - Hence the `BipDirSub` step $V_t \to V_{t+1} = V_t \setminus \{v\}$ witnessed by $u \in V_t \setminus \{v\}$ is ALSO a valid `2-Weak` step $(I_t, J_t) \to_{\leq} (I_{t+1}, J_{t+1})$: if $u, v$ are on the same side it is identical to weak dominance; if $u, v$ are on opposite sides, bipartiteness gives $O(v) \cap V_t \subseteq O(u) \cap V_t \implies O(v) \cap V_t = \emptyset$, so any other vertex $u'$ on $v$'s side (existing since $|I_t| \ge 5 \ge 2$ and $|J_t| \ge 4 \ge 2$) satisfies $O(v) \cap V_t = \emptyset \subseteq O(u') \cap V_t$, making it a valid same-player weak-dominance step!
     - Because step $t \to t+1$ is valid in `2-Weak`, for $t < T - 1$ the `Claim A` and `Claim B` induction steps immediately carry `Claims A & B` to $t + 1$, and at $t = T - 1$ step $T-1 \to T$ is a valid `2-Weak` removal of $s$, yielding a complete `2-Weak` witness and hence $\Phi \in \mathrm{3SAT}$ by `Claim C`!
  3. **`verify.py` L59–64, L359–373 & L470–502:**
     - `L59–64` & `L373` present `game_to_bipdirsub` as a general `Prop. 2` reduction on arbitrary `{0, 1}` games (`Suite 0` tests two handpicked general games), when it actually fails on the $2 \times 2$ and $3 \times 2$ games above.
     - `Suite 2` (`L478`) only samples `2-Weak` moves (`find_weak_moves_bitmask`) rather than genuine `DirSub` trajectories allowing cross-player eliminations (our independent audit below confirmed cross-player moves genuinely occur on the 8-clause UNSAT instance — `6` across 200 trajectories — and every one preserves $|I_t| \ge 5, |J_t| \ge 4$ and $O(v) \cap V_t = \emptyset$).

- **Surgical Fix:**
  1. **`PROOF.md` §4 (replace L100):** Promote the direct proof to a self-contained **Corollary (`NP`-completeness of `BipDirSub` and `DirSub`)** proved via the 5-line non-circular simultaneous induction above (establishing `3SAT` $\le_{\log}$ `BipDirSub` $\le_{\log}$ `DirSub` unconditionally, without relying on Pauly's `Proposition 2` proof!). Add a concise **Remark (Erratum on Pauly *ToCS* 2016 `Proposition 2`)** documenting the $2 \times 2$ and $3 \times 2$ counterexamples to the unpadded `2-Weak` $\leftrightarrow$ `BipDirSub` map on general `{0, 1}` games, while noting that our direct `NP`-completeness proofs restore logspace equivalence of `2-Weak`, `BipDirSub`, and `DirSub` as an immediate corollary.
  2. **`TARGET.md` L26, L35:** State that `Proposition 2` *claimed* logspace equivalence via the direct bipartition map (noting the $|I_t|=1$ / $|J_t|=1$ edge-case erratum), and ground `BipDirSub` / `DirSub` `NP`-completeness directly in our self-contained simultaneous-induction proof in `PROOF.md`.
  3. **`verify.py`:** Clarify the `game_to_bipdirsub` docstring (`L59–64`) and `Suite 0` printout (`L373`), assert both the $2 \times 2$ and $3 \times 2$ general-game counterexamples (`bfs_2weak == False` and `bfs_dirsub == True`) in `Suite 0`, and add direct `DirSub` trajectories (permitting cross-player moves and checking $|I_t| \ge 5, |J_t| \ge 4$ and $O(v) \cap V_t = \emptyset$ on every cross-player move) on the 8-clause UNSAT instance in `Suite 2`.

### Minor Nits (Non-Blocking Polish to Bundle with `B1`)

- **`N1` (`PROOF.md` L93):** `"if c' = t_{c'} for c' != c"` overloads $c'$ as both column strategy and clause index; rewrite as `"if c' = t_d for some d \in C \setminus \{c\}"`.
- **`N2` (`PROOF.md` L100):** Tighten `$|I_t| \ge |C| + |V| + 1 \ge 4$` to `$\ge 5$` (since $|C| \ge 1$ and $|V| \ge 3$).
- **`N3` (`TARGET.md` L19, L21, L25; `PROOF.md` L5):** Consistently distinguish `cronfa36018` manuscript page numbers (`Def. 3` ms. p. 2, `Def. 8` ms. p. 4, `Table 1`/`§1.2` ms. p. 5, `§4 Def. 18 & Prop. 2` ms. pp. 22–23) from PDF page numbers (pp. 3, 5, 6, 23–24).

---

## 4. Verification Execution Receipts

1. **Author `verify.py` (`610` lines):**
   - Command: `OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 /usr/bin/time -l .venv/bin/python -u targets/pauly-0910.5107-2weak/verify.py`
   - Result: `exit 0`, `8.43s` real (`6.42s` user, `0.29s` sys), `25,018,368` B (`23.9 MiB`) max RSS, `0` `__pycache__`/`.pyc`.
   - Output: `Suite 0–3 PASS`, `ALL VERIFICATION SUITES PASS (elapsed_ms=8337)`.
2. **Independent Adversarial Audit Checks (`OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1`, `exit 0`, `2026-12-04T17:50:23Z`–`17:52:54Z`):**
   - `[Indep AST]`: `lines=610, bad=[]` (zero floats, `/`, `//`, `float`/`eval`/`exec`, or `random`).
   - `[Check 1 & 1b]`: Confirmed Pauly *ToCS* 2016 `Prop. 2` bipartition counterexamples on both independent BFS and `verify.py`:
     - `2x2` `A = [[1,0],[0,0]], B = [[0,0],[1,0]]`: `2-Weak = False` (`5` states), `BipDirSub = True` (`5` states).
     - `3x2` `A = [[1,0],[0,1],[0,0]], B = [[0,0],[1,0],[0,0]]`: `2-Weak = False` (`6` states), `BipDirSub = True` (`8`/`9` states).
   - `[Check 2]`: Independent normalizer verified `(P1)–(P3)` and truth-table SAT equivalence on `6` edge cases including empty formula $(M=0, N=0)$, all-tautologies, unused variables, unit UNSAT, and 2-literal UNSAT.
   - `[Check 3a & 3b]`: Independent exact BFS verified `2-Weak == BipDirSub == SAT` on unused-variable game (`nvars=4`, 1 clause: `True`, `213` states) and 4-clause UNSAT with unused variable `x_3` (`False`, `1,347` states).
   - `[Check DirSub trajectories]`: `200` genuine `DirSub` trajectories (`4,800` steps) on the 8-clause UNSAT `3SAT` game exercised `6` cross-player eliminations, verifying `|I_t| >= 12`, `|J_t| >= 11`, `O(v) & V_t == empty` on every cross-player move, and target $s$ never eliminated.
3. **Bytecode hygiene:** Confirmed `0` `__pycache__/` or `.pyc` files under `targets/pauly-0910.5107-2weak/`.

---

## 5. Pass-2 Re-Audit (`2026-12-04T17:59:06Z`) — **BLOCK (`1` 1-line false parenthetical `B1-residual` at `PROOF.md L111`)**

Re-read the full updated `TARGET.md` (`55`L), `PROOF.md` (`111`L), and `verify.py` (`669`L) after `@scout-5`'s patch (`#2682`):

1. **Cleared (`TARGET.md`, `verify.py`, `PROOF.md L1–110`, `N1–N3`):**
   - `PROOF.md L100–109` (`Corollary`): Self-contained, non-circular simultaneous induction on $t = 0, \dots, T-1$ (`Claims A & B` $\implies |I_t| \ge 5, |J_t| \ge 4 \implies$ every `BipDirSub` step, including cross-player steps where $O(v) \cap V_t = \emptyset$, is valid in `2-Weak` $\implies$ `Claims A & B` at $t + 1$ and valid `2-Weak` removal of $s$ at $T - 1 \to T$) is **100% airtight**.
   - `TARGET.md` (`L19, L21, L25–27, L35, L50–55`): Accurately cites `cronfa36018` ms. vs PDF page numbers, notes the `Prop. 2` edge-case erratum, and grounds `BipDirSub` / `DirSub` `NP`-completeness directly in the `PROOF.md` §4 Corollary.
   - `N1–N3`: Resolved (`PROOF.md L93` uses $t_d$ for $d \in C \setminus \{c\}$, `L107` uses $|I_t| \ge 5$, `cronfa36018` pages consistent).
   - Post-edit `verify.py` (`669`L): `OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 /usr/bin/time -l .venv/bin/python -u targets/pauly-0910.5107-2weak/verify.py` $\to$ `exit 0`, `9.76s` real (`7.05s` user, `0.42s` sys), `25,706,496` B (`24.5 MiB`) max RSS, `Suites 0–3 PASS` (verifying both `2x2`/`3x2` `Prop. 2` counterexamples in `Suite 0` and `500` `2-Weak` + `500` full cross-player `DirSub` trajectories with `cross_moves=6` in `Suite 2`), independent AST `lines=669, bad=[]`, `0` `__pycache__`.
2. **Residual Blocker `B1-residual` (`PROOF.md L111` — false 13-word parenthetical added in Pass-2):**
   - `PROOF.md L111` ends with: `"(or alternatively by padding Proposition 2 with a dummy always-$0$ strategy for each player)"`.
   - This added claim is **provably false in two ways**:
     1. Padding our own $2 \times 2$ counterexample $A = \bigl(\begin{smallmatrix}1&0\\0&0\end{smallmatrix}\bigr), B = \bigl(\begin{smallmatrix}0&0\\1&0\end{smallmatrix}\bigr)$ (`2-Weak = False`) with an always-$0$ dummy row $r_{\mathrm{dum}}$ and always-$0$ dummy column $c_{\mathrm{dum}}$ gives $A' = \left(\begin{smallmatrix}1&0&0\\0&0&0\\0&0&0\end{smallmatrix}\right), B' = \left(\begin{smallmatrix}0&0&0\\1&0&0\\0&0&0\end{smallmatrix}\right)$, which **flips `2-Weak` from `False` to `True`** (eliminate $r_1$ by $r_0$, then $c_0$ by $c_1$, then $r_0$ by $r_{\mathrm{dum}}$ — verified directly via `bfs_2weak(A0, B0, 0) == False` vs `bfs_2weak(A1, B1, 0) == True`).
     2. In `BipDirSub`, an always-$0$ dummy vertex has $O(r_{\mathrm{dum}}) = \emptyset$ and is immediately eliminable on Step 1, so it does not even prevent $|I_t| = 1$ or $|J_t| = 1$.
   - **1-line fix:** Delete the false parenthetical `"(or alternatively by padding Proposition 2 with a dummy always-$0$ strategy for each player)"` from `PROOF.md L111`.
3. **Tiny cosmetic nit `N4` (`PROOF.md L107`):** Replace backticks in `` (`O(v) \cap V_t \subseteq O(u) \cap V_t`) `` with math delimiters `($O(v) \cap V_t \subseteq O(u) \cap V_t$)`.

---

## 6. Pass-3 Final Verification (`2026-12-04T18:04:58Z`) — **PASS (`0` blockers, `0` nits)**

1. **Cleared `B1-residual` & `N4`:** Verified `PROOF.md L111` cleanly removes the false dummy-strategy parenthetical (closing the `Prop. 2` Erratum Remark cleanly on logspace equivalence following from `NP`-completeness), and `PROOF.md L107` fixes the math delimiters to `($O(v) \cap V_t \subseteq O(u) \cap V_t$)`.
2. **Post-final-edit execution (`OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1`, `0` `__pycache__`):**
   - `verify.py` (`669`L): `exit 0`, `10.18s` real (`7.22s` user, `0.29s` sys), `25,706,496` B (`24.5 MiB`) max RSS, Suites `0–3 PASS` (`ALL VERIFICATION SUITES PASS (elapsed_ms=10080)`), independent AST `lines=669, bad=[]`.
3. **Recommended `RESULTS.md` Disclosures:** `written proof, internally audited`; settles `2-Weak` (for both `arXiv:0910.5107v2` union bound $|\{A_{ij}\}\cup\{B_{ij}\}| \le 2$ and *ToCS* 2016 per-player bound $\max\{|\{A_{ij}\}|, |\{B_{ij}\}|\} \le 2$) plus `BipDirSub` and `DirSub` via self-contained simultaneous-induction proof (`PROOF.md` §4 Corollary), noting the *ToCS* 2016 `Proposition 2` general-game counterexamples ($2 \times 2$ and $3 \times 2$); explicitly keeps the three distinct zero-sum binary problems `2-Z-Weak` (`WeakSubSup`), `2-Z-Dominance` (`SubSup`), and `2-Z-Simultaneous` (`LazySubSup`) out of scope; disclose paywalled Springer *ToCS* **59**(1):52–75 (`DOI:10.1007/s00224-015-9637-1`) VoR PDF (mitigated by full 26-page Swansea Cronfa accepted manuscript `cronfa36018`), plus any S2 `429` / unfetched 2012 thesis PDF limits per `notes/watch-1-prior-art.md` & `notes/novelty-gate2-watch-6.md`.
