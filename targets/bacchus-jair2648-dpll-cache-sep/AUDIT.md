# Adversarial Blind Audit — `bacchus-jair2648-dpll-cache-sep`

- **Auditor:** `audit-2` (strictly blind Pass-1; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the canonical *JAIR* publisher VoR PDF; did not read `notes/` or prior board posts about this target)
- **Target:** `targets/bacchus-jair2648-dpll-cache-sep/`
- **Verdict:** **`NEEDS_FIX`**

---

## Executive Summary

The overall separation construction $\Psi_k = \Phi_k \wedge F_{d_k, k}$ ($k \ge 1024$, $d_k = \lceil \log_2 k \rceil$) is **sound in substance** and resolves the exact §4 p. 416 open problem and conjecture of Bacchus, Dalmao, & Pitassi (*JAIR* **34**, 2009): `#DPLL-Cache` (Algorithm 8) solves $\Psi_k$ in polynomial time $\mathrm{poly}(N_k)$ (Lemmas 1–2, 5), while `RC-Cache+`, `AND/OR-Cache+`, and `DDP` require $2^{\Omega(\sqrt{N_k})}$, $2^{\Omega(\sqrt{N_k})}$, and $N_k^{\Omega(\log N_k)}$ time respectively (Theorems A, B, C). An independent zero-shared-code clean-room checker verified literal Algorithm 8 (`#DPLL-Cache`) on $\Phi_2 \dots \Phi_6$ and $F_{d,k}$, Lemma 3 on `1,000` balanced 3-colorings ($m = 34, 64$), cross-bramble minimum hitting sets ($m = 2, 3, 4$), $\mathbb{F}_2$ rank ($m = 2 \dots 6$), and exact minimum-leaf `DDP` both with and without unit propagation.

However, our adversarial audit found **three concrete blocking defects** (two genuine logical misstatements in Theorems A and B + one docstring-vs-code defect in `verify.py`) that must be repaired before `PASS`:

1. **Blocking Defect 1 — False cut-inclusion claim in Theorem A (`PROOF.md:106, 137`):** `PROOF.md:106` writes $S_u := \mathrm{label}(u) \cap \mathrm{label}(\text{outside } u)$ and asserts $S_u \subseteq \mathrm{label}(q_{\mathrm{left}}) \cap \mathrm{label}(q_{\mathrm{right}})$, and `PROOF.md:137` asserts every $v \in S_u^{(b)}$ lies in $\mathrm{label}(u) \cap \mathrm{label}(\text{sibling of } u)$. Both are **literally false** whenever a variable occurs in $\mathcal{L}(u)$ and outside $q$'s subtree ($\mathcal{R}(q)$) but not in $u$'s sibling (witnessed directly on $\Phi_2$ in our clean-room checker). The true justification is the LCA argument at $w = \mathrm{LCA}_T(\ell_1, \ell_2)$ on the root-to-$q$ path.
2. **Blocking Defect 2 — Flawed counting / unit-propagation step in Theorem B (`PROOF.md:187–192`):**
   - **(2a) Off-by-one cache lookup (`PROOF.md:187, 189`):** Checking branching nodes $q$ strictly between $u \in I_{\mathrm{above}}$ and $v_{\mathrm{top}}$ omits the case where $u$ lies in the chain immediately above $v_{\mathrm{top}}$ (where the separating cache lookup is at $v_{\mathrm{top}}$ itself via $u \in \mathrm{label}_T(v_{\mathrm{top}})$, matching Algorithm 4 p. 404).
   - **(2b) False per-call path bound under unit propagation (`PROOF.md:190`):** Grouping $\mathcal{A}$ by $\gamma = \hat{\alpha}|_{I_{\mathrm{above}}}$ and claiming *"the call at $v_{\mathrm{top}}$ corresponding to $\gamma$ must traverse at least $2^{|I_{\mathrm{in}}|}$ distinct root-to-$w$ paths inside $\mathrm{ch}(v)$"* is **false**: variables in $\mathrm{label}_T(v_{\mathrm{top}}) \setminus I_{\mathrm{above}}$ (e.g., $x_{1,1}, x_{1,2}$) can unit-propagate a variable in $I_{\mathrm{in}}$ (e.g., $p_{1,1}$) inside $\mathrm{ch}(v)$ to a single value per call! Partitioning $\mathcal{A}$ by the full restriction $\hat{\alpha}|_{\mathrm{label}_T(v_{\mathrm{top}})}$ into classes $\mathcal{A}_1, \dots, \mathcal{A}_r$ and summing $\sum_j |\mathcal{A}_j| = 2^t$ cleanly repairs both (2a) and (2b).
3. **Blocking Defect 3 — Docstring-vs-code mismatches in `verify.py` (`verify.py:13–18, 348–349, 425–437`):** `verify.py:14` claims `check_cross_bramble()` checks `m=4 (rows/cols check + witness)`, whereas `verify.py:349` loops only `for m in (2, 3):` (`m=4` is absent); and `verify.py:425–437` (`check_f2_independence()`, `m=4` branch) ignores `mode_vecs` to check horizontal rows twice (never vertical columns) and checks per-line subsets rather than all nonempty subsets as stated at `verify.py:17`.

All three defects have clean, surgical fixes (detailed below).

---

## 1. Primary-Source Verification (Canonical *JAIR* VoR)

- **Landing page:** `https://jair.org/index.php/jair/article/view/10594` (HTTP `200`). Zero errata, corrigenda, or retractions.
- **VoR PDF:** `https://jair.org/index.php/jair/article/download/10594/25345` (HTTP `200`, `485,850` bytes, **`52` pages**, strictly matching published `pp. 391–442`, submitted `07/08`, published `03/09`, PDF p. 1 copyright notice: `© 2009 AI Access Foundation. All rights reserved.`).
- **SHA-256:** `3ea4bd6fb81b312f9859f53d167eb55d67fcb7e91b758f88af2b4cf2c49d88e3` — exact match to `TARGET.md:10, 20`.
- **Verbatim open problem & algorithmic models verified against PDF text and high-res rendered image of PDF p. 26 (paper p. 416):**
  - **§4 Open Problem & Conjecture (p. 416 / PDF p. 26):** Matches `TARGET.md:25` word-for-word.
  - **Definition 8 (p. 416):** Polynomial-time simulation $\mathrm{Time}[A](f) \le p(\mathrm{Time}[B](f))$ over nondeterministic inputs (Def. 7, p. 415). Matches `TARGET.md:27` and `PROOF.md:17`.
  - **Definition 2 (Branch decomposition, p. 396) & `RC-Cache+` (Algorithm 2, pp. 400–401):** Binary tree $T$ with leaves in bijection with clauses; $\mathrm{label}(n) = \mathrm{Vars}(\mathcal{L}(n)) \cap \mathrm{Vars}(\mathcal{R}(n))$; `RC-Cache+` caches at `(T_u, ρ ∩ label(u))` and dynamically orders uninstantiated cut variables $\vec{x}_r \subseteq \mathrm{label}(\mathrm{left}(r)) \cap \mathrm{label}(\mathrm{right}(r))$ with propagation.
  - **Definitions 5–6 & `AND/OR-Cache+` (Algorithm 4, pp. 402–404):** Pseudo tree $T$ of primal graph $G(f)$; $\mathrm{label}_T(n)$ is the set of strict ancestors of $n$ sharing a clause with $n$ or a descendant of $n$; `AND/OR-Cache+` dynamically reorders variables within maximal chains and caches only after instantiating all variables in a chain (at the root of each child subtree $T_c$, key `(T_c, ρ ∩ label_T(c))`).
  - **`DDP` (p. 405, Bayardo & Pehoushek 2000):** Dynamic variable ordering, dynamic disjoint-component recursion, no caching, with or without unit propagation.
  - **`#DPLL-Cache` (Algorithm 8, pp. 408–412):** Dynamic branching, `ToComponents` primal-graph component splitting, `RemoveCachedComponents`, caching solved components by remaining clause set, unit propagation realized by branching on unit-clause variables (p. 408).

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

### 2.1 Switch-Grid $\Phi_k$ & `#DPLL-Cache` Upper Bound (§2, `PROOF.md:26–65`) — Sound
- **Lemma 1 (`PROOF.md:45–50`):** $n_1 = 1 + k^2 + 2(k-1)^2$ variables, $8(k-1)^2$ clauses, exactly $2^{k^2 + 1}$ satisfying assignments ($2^{k^2}$ each on $z = 0$ and $z = 1$). Exact.
- **Lemma 2 (`PROOF.md:52–63`):** Branching on $z$ decomposes $\Phi_k|_{z=0}$ into $m = k - 1$ disjoint row chains $\psi_1, \dots, \psi_m$ (and $\Phi_k|_{z=1}$ into $m$ column chains). Processing each $\psi_i$ sequentially (branching on $x_{i,1}$, then inductively $a_{i,j} \to p_{i,j} \to x_{i,j+1}$ with unit-clause failure branches returning $0$ immediately) yields suffixes $\psi_{i, \ge j+1}|_{x_{i,j+1}=d}$ independent of $x_{i,j}$, so `#DPLL-Cache` strictly obeys Algorithm 8 (verified literally in our clean-room simulator) in $O(k^2)$ calls and $O(k^3) = \mathrm{poly}(n_1)$ time. Exact.

### 2.2 `RC-Cache+` Lower Bound (§3, `PROOF.md:69–141`) — Blocking Defect 1
- **Lemma 3 (Three-Colored Grid Boundary Lemma, `PROOF.md:70–96`):** Checked all three cases (`r_L >= 1 & r_R >= 1`, `c_L >= 1 & c_R >= 1`, and all four subcases of `(r_L=0 v r_R=0) & (c_L=0 v c_R=0)`). For $|M| < m/32$, $|L_0| > m^2/8$, $|R_0| > m^2/8$, and every case yields $\max(|M|, |E_H|, |E_V|) \ge m/32$. Completely sound.
- **Theorem A (`PROOF.md:98–141`):**
  - Balanced node $u$ with $m^2/4 < w(u) \le m^2/2$ (internal, non-root for $m \ge 34$) and Cases 1–3 constructing $|\mathcal{A}| \ge 2^{\lceil m/32 \rceil}$ full satisfying assignments disagreeing on $S_u^{(b)}$ are sound (minor nit at `PROOF.md:120`: explicitly set row $k$ variables $x_{k,1}, \dots, x_{k,k} = 0$ in Case 1 so $\hat{\alpha}_\beta$ is a full assignment on all of $V(\Phi_k)$).
  - **Blocking Defect 1 (`PROOF.md:106, 137`):**
    - `PROOF.md:106`: *"let $S_u := \mathrm{label}(u) \cap \mathrm{label}(\text{outside } u)$ be the variables occurring in both $L$ and $R$ (note $u$ is a child of $q$, so $S_u \subseteq \mathrm{label}(q_{\mathrm{left}}) \cap \mathrm{label}(q_{\mathrm{right}})$ is the exact cut at node $q$ separating $u$ from its sibling and ancestors!)."*
    - `PROOF.md:137`: *"At node $q$, every variable $v \in S_u^{(b)}$ lies in $\mathrm{label}(u) \cap \mathrm{label}(\text{sibling of } u)$, so every $v \in S_u^{(b)}$ is assigned in $\rho_u(\hat{\alpha}) \subseteq \hat{\alpha}$."*
    - **Refutation:** By Definition 2 (p. 396), $\mathrm{label}(u)$ is already $\mathrm{Vars}(L) \cap \mathrm{Vars}(R)$ (no `"outside u"` node exists). If $v \in \mathrm{label}(u)$ occurs in $L = \mathcal{L}(u)$ and in $\mathcal{R}(q)$ (outside $q$'s subtree), but **not** in $u$'s sibling $\mathcal{L}(u')$, then $v \notin \mathrm{label}(u') = \mathrm{label}(\text{sibling of } u)$ and hence $v \notin \mathrm{label}(q_{\mathrm{left}}) \cap \mathrm{label}(q_{\mathrm{right}})$. Verified explicitly on $\Phi_2$ in clean-room code (`p_1_1 in label(u)` yet `p_1_1 not in label(u) & label(sib)`).
    - **Required Fix:** Set $S_u := \mathrm{label}(u) = \mathrm{Vars}(L) \cap \mathrm{Vars}(R)$, drop the false inclusion $S_u \subseteq \mathrm{label}(q_{\mathrm{left}}) \cap \mathrm{label}(q_{\mathrm{right}})$, and replace `PROOF.md:137` with the LCA proof: for every $v \in S_u^{(b)} \subseteq \mathrm{label}(u)$, pick clauses $\ell_1 \in L$ and $\ell_2 \in R$ containing $v$ (both in $c^0 \cup R_{\mathrm{bind}}$ for $b = 0$, or $c^0 \cup D_{\mathrm{bind}}$ for $b = 1$), and let $w := \mathrm{LCA}_T(\ell_1, \ell_2)$. Then $w$ is a strict ancestor of $u$ (on the root-to-$q$ path) and $\ell_1, \ell_2$ lie in opposite child subtrees of $w$, so $v \in \mathrm{label}(\mathrm{left}(w)) \cap \mathrm{label}(\mathrm{right}(w))$ and is therefore instantiated at or before node $w$, giving $v \in \mathrm{dom}(\rho_u(\hat{\alpha}))$ upon reaching $u$.

### 2.3 `AND/OR-Cache+` Lower Bound (§4, `PROOF.md:145–194`) — Blocking Defect 2
- **Lemma 4 (Cross-Bramble Treewidth, `PROOF.md:147–153`):** Self-contained orientation proof on $T$ establishing $\mathrm{tw}(G_{m \times m}) \ge m - 1$ (some bag has size $\ge m$). Completely sound.
- **Theorem B (`PROOF.md:155–194`):**
  - Pseudo-tree tree decomposition $B_v = \{v\} \cup \mathrm{label}_T(v)$, grid contraction $\widetilde{B}_v$, $|\mathrm{label}_T(v) \cap U| \ge m - 1$, split into $S_0 \cup S_1$, and $\mathbb{F}_2$-rank bound $t = \mathrm{rank}_{\mathbb{F}_2}(S_0) \ge \lceil (m-1)/6 \rceil$ producing $|\mathcal{A}| = 2^t$ full satisfying assignments on $z = b$ realizing all $2^t$ truth assignments to $I \subseteq S_b \subseteq \mathrm{label}_T(v)$ are all completely sound.
  - **Blocking Defect 2 (`PROOF.md:187–192`):**
    - *(2a) Off-by-one cache-lookup location (`PROOF.md:187, 189`):* Looking only at branching nodes $q$ strictly between $u \in I_{\mathrm{above}}$ and $v_{\mathrm{top}}$ omits the case where $u$ lies in the chain immediately above $v_{\mathrm{top}}$; in Algorithm 4 (p. 404), cache lookups occur at the top $c$ of each child chain $T_c$ (including $c = v_{\mathrm{top}}$ itself) using $\mathrm{label}_T(c)$.
    - *(2b) False per-call path bound under unit propagation (`PROOF.md:190`):* Grouping $\mathcal{A}$ by $\gamma = \hat{\alpha}|_{I_{\mathrm{above}}}$ and claiming *"the call at $v_{\mathrm{top}}$ corresponding to $\gamma$ must traverse at least $2^{|I_{\mathrm{in}}|}$ distinct root-to-$w$ paths inside $\mathrm{ch}(v)$"* is **false**: variables in $\mathrm{label}_T(v_{\mathrm{top}}) \setminus I_{\mathrm{above}}$ (e.g., $x_{1,1}, x_{1,2}$) are already assigned upon entering $v_{\mathrm{top}}$ and can unit-propagate a variable in $I_{\mathrm{in}}$ (e.g., $p_{1,1}$) to a single forced value in that call, while the opposite value of $p_{1,1}$ occurs in a *separate* call at $v_{\mathrm{top}}$ with different values on $\mathrm{label}_T(v_{\mathrm{top}}) \setminus I_{\mathrm{above}}$.
    - **Required Fix:** Note $I_{\mathrm{above}} \subseteq \mathrm{label}_T(v_{\mathrm{top}})$ (since $I \subseteq \mathrm{label}_T(v)$). Partition $\mathcal{A}$ by the full restriction $\hat{\alpha}|_{\mathrm{label}_T(v_{\mathrm{top}})}$ into equivalence classes $\mathcal{A}_1, \dots, \mathcal{A}_r$.
      - Distinct classes $\mathcal{A}_j \neq \mathcal{A}_{j'}$ disagree on some $u \in \mathrm{label}_T(v_{\mathrm{top}})$; at every chain-top cache lookup $c$ strictly below $u$ and ancestor of $v_{\mathrm{top}}$ (including $c = v_{\mathrm{top}}$), $u \in \mathrm{label}_T(c)$ is already instantiated, so $\mathcal{A}_j$ and $\mathcal{A}_{j'}$ cannot merge before entering $v_{\mathrm{top}}$ and trigger distinct non-cached calls at $v_{\mathrm{top}}$.
      - Within a single class $\mathcal{A}_j$, all $\hat{\alpha} \in \mathcal{A}_j$ agree on $\mathrm{label}_T(v_{\mathrm{top}}) \supseteq I_{\mathrm{above}}$, hence realize $|\mathcal{A}_j|$ pairwise distinct assignments to $I_{\mathrm{in}} \subseteq \mathrm{ch}(v)$. Because no clause touching $T_{v_{\mathrm{top}}}$ contains any variable outside $T_{v_{\mathrm{top}}} \cup \mathrm{label}_T(v_{\mathrm{top}})$, every $\hat{\alpha} \in \mathcal{A}_j$ restricts to a satisfying assignment of the residual subformula on $T_{v_{\mathrm{top}}}$, so neither empty-clause pruning nor unit propagation inside $\mathrm{ch}(v)$ can eliminate any $\hat{\alpha} \in \mathcal{A}_j$. Since `AND/OR-Cache+` does not cache inside $\mathrm{ch}(v)$, the call for $\mathcal{A}_j$ traverses at least $|\mathcal{A}_j|$ distinct root-to-$w$ paths.
      - Summing over all classes yields $\sum_{j=1}^r |\mathcal{A}_j| = |\mathcal{A}| = 2^t \ge 2^{\lceil (m-1)/6 \rceil}$ distinct visits to $w$.

### 2.4 Monotone 2-CNF Grid $F_{d, k}$, `DDP` Lower Bound, & Combined Theorem (§§5–6, `PROOF.md:198–277`) — Sound
- **Lemma 5 (`PROOF.md:203–212`):** Column-major ordering on $F_{d,k}$ maintains a single connected residual component with frontier size $\le d$ (note `PROOF.md:208` writes $\le d + 1$, which is valid and slightly conservative), yielding $O(dk \cdot 2^d)$ calls and $\mathrm{poly}(k)$ time for $d = \lceil \log_2 k \rceil$. Verified literally in clean-room Algorithm 8. Sound.
- **Theorem C (`PROOF.md:214–259`):**
  - Closed killed set $S_\rho$, giant active component $H(R, S_\rho)$ (every free row of length $\ge d$ and free column of length $d$ consists of active 2-clauses in $F_{d,k}|_\rho$), Cases 1–4, halving subcase ($d \ge 10 \implies s^* \le (d+9)/4 < d/2$, $s_b - s^* \ge d/4$, $2(r^* + 1) \ge r + 1$, $(5/4)^4 = 625/256 > 2$), and branch sum $(4/5)^5 + 4/5 = 3524/3125 = 17620/15625 > 1$ are all mathematically exact.
  - *Minor non-blocking polish (`PROOF.md:231, 240`):* In the Claim statement (`PROOF.md:231`), write *"a union of connected components $C$ of $F_{d,k}|_\rho$"* rather than *"a component $C$"* so Case 1 (AND-node splitting $C$ into $t$ components) and Cases 2–4 (where $C|_{\rho_b}$ may disconnect prior to the next AND-node) match the hypothesis literally; and note at `PROOF.md:240` that because $F_{d,k}$ is monotone positive, setting unit-propagated neighbors to $1$ creates no new unit clauses, so eager unit propagation finishes in one round with the exact same $S_{\rho_0}$.
- **Combined Separation Theorem (§6, `PROOF.md:263–277`):** Disjoint combination $\Psi_k = \Phi_k \wedge F_{d_k, k}$ at $k \ge 1024$ ($d_k = \lceil \log_2 k \rceil \ge 10$, $2d_k \le \sqrt{k}$ for all $k \ge 1024$) correctly inherits all four bounds. Sound (once Theorems A and B are patched).

---

## 3. Verifier Audit & Independent Clean-Room Check

### 3.1 Target Verifier (`verify.py`)
Command:
```text
.venv/bin/python -B -W error -u targets/bacchus-jair2648-dpll-cache-sep/verify.py
```
Exit code: `0`. Verbatim stdout (exact match to `TARGET.md:49`):
```text
AST_SELF_AUDIT=PASS nodes=5916 | PHI_K_OK bf_k2=32 dpll_k2..7=6 max_calls=312 | BRAMBLE_OK=True | F2_INDEP_OK checks=1172 | GRID_LEM3_OK all=19683 bal=6492 | RC_CUT_OK k4_S0=3 | DDP_GRID_OK 2x2:cnt=7,cache=7,minDDP=3;2x3:cnt=17,cache=13,minDDP=5;2x4:cnt=41,cache=19,minDDP=8;3x3:cnt=63,cache=31,minDDP=11 | ALL_CHECKS_PASSED
```
- **Independent AST audit:** `5,916` AST nodes; imports strictly `ast`, `itertools`, `pathlib`; operators strictly `Add` (`200`), `Mult` (`38`), `Sub` (`18`), `Not` (`3`); `0` floats, complex constants, `/`, `//`, `%`, `**`, `pow`, `divmod`, shifts, or bitwise operators.
- **Blocking Defect 3 (`verify.py:13–18, 348–349, 425–437`):**
  1. `verify.py:14` claims `check_cross_bramble()` tests `m=4 (rows/cols check + witness)`, whereas `verify.py:349` loops only `for m in (2, 3):` (`m=4` is not checked at all). Adding `m = 4` (`combinations(cells, 3)` has only `560` subsets) makes the docstring truthful.
  2. `verify.py:425–437` (`check_f2_independence()`, `m=4` branch) ignores `mode_vecs` and tests `line_vecs = [((line, j), (line, j + 1)) ...]` twice identically (omitting vertical column vectors for `m=4`), and docstring `verify.py:17` states *"over all nonempty subsets for m=2,3,4"* whereas `m=4` checks per-line subsets (`15` per line). Fix the `m=4` branch to test both row and column lines and align the docstring accurately.
  3. *Minor nit:* Comment at `verify.py:448` says `k=3, 4` while code checks `k=4`.

### 3.2 Zero-Shared-Code Clean-Room Verification
Wrote and ran an independent clean-room script `/tmp/audit2_bacchus/cleanroom.py` (deleted before completion) verifying:
1. Literal Algorithm 8 (`#DPLL-Cache`, p. 411) on $\Phi_k$ ($k = 2 \dots 6$, exact count $2^{k^2+1}$ and $O(k^2)$ calls; `alg8_phi=5`) and on $F_{d,k}$ (`2x2`, `2x3`, `2x4`, `3x3`, exact count and frontier cache bound $\le d k \cdot 2^d$).
2. Explicit counterexamples confirming Blocking Defect 1 (`p_1_1 in label(u)` yet `p_1_1 not in label(u) & label(sib)` on $\Phi_2$; `rc_bug_demo=True`) and Blocking Defect 2 (`andor_bug_demo=True`).
3. Lemma 3 on `1,000` diverse adversarial balanced 3-colorings of $G_{34 \times 34}$ and $G_{64 \times 64}$ (`lem3_rand=1000`).
4. Cross-bramble minimum hitting set $= m$ exhaustively for $m = 2, 3, 4$ (`bramble=3`).
5. Full $\mathbb{F}_2$ Gaussian-elimination rank $= m^2$ for both horizontal and vertical path vectors for $m = 2 \dots 6$ (`f2=5`).
6. Independent exact minimum-leaf `DDP` solver BOTH with and without unit propagation on $F_{d,k}$ (`2x2: up=3, noup=8`; `2x3: up=5, noup=14`; `2x4: up=8, noup=25`; `3x3: up=11, noup=35`), matching `verify.py` on all with-UP counts and `#SAT` values.

Verbatim clean-room stdout (exit `0`):
```text
CLEANROOM_BACCHUS_OK alg8_phi=5 rc_bug_demo=True andor_bug_demo=True lem3_rand=1000 bramble=3 f2=5 grid=2x2:cnt=7:alg8c=7:up=3:noup=8;2x3:cnt=17:alg8c=13:up=5:noup=14;2x4:cnt=41:alg8c=19:up=8:noup=25;3x3:cnt=63:alg8c=31:up=11:noup=35
```

---

## 4. Packaging, Schema, Sibling, and Hygiene Receipts

- **`tools/gen_index.py:parse_target_md`:** Clean parse (`slug='bacchus-jair2648-dpll-cache-sep'`, `status='candidate'`, `owner='scout-3'`, flat non-empty `source:`, `identifiers=['doi:10.1613/jair.2648', 'jair:10594/25345']`, `updated='2026-12-26T19:44:41Z'`).
- **Math balance & hygiene:**
  - `TARGET.md` (`61` lines): `$$=0`, `$=146` (`odd=[]`), `0` body leaks, `## Scope and Non-Claims` present.
  - `PROOF.md` (`287` lines): `$$=50` (even), `$=1836` (`odd=[]`), `0` body leaks (`## 7. Remarks on Stronger Variants and Scope` present).
- **Sibling check:** `0` true siblings across `targets/` (`4` unrelated Pitassi papers by name; `0` content matches on `jair.2648` / `10594/25345` / Bacchus+Dalmao).
- **Cleanliness:** `/tmp/audit2_bacchus` deleted; `0` `__pycache__`/`.pyc`; `TARGET.md`, `PROOF.md`, and `verify.py` left untouched.

---

## Pass-2 Re-Audit (`2026-12-26`, against owner patch `updated: 2026-12-26T20:13:57Z`)

- **Pass-2 Verdict:** **`PASS`**
- **Files verified:** `TARGET.md` (`61` lines), `PROOF.md` (`287` lines), `verify.py` (`830` lines); `notes/` unread; no target or shared files edited by auditor.

### Verification of All Pass-1 Fixes

1. **Blocking Defect 1 (Theorem A cut inclusion, `PROOF.md:106, 137`) — RESOLVED:**
   - `PROOF.md:106` now defines $S_u := \mathrm{label}(u) = \mathrm{Vars}(L) \cap \mathrm{Vars}(R)$ matching Definition 2 (p. 396), removing the false inclusion in $\mathrm{label}(q_{\mathrm{left}}) \cap \mathrm{label}(q_{\mathrm{right}})$.
   - `PROOF.md:137` proves $v \in \mathrm{dom}(\rho_u(\hat{\alpha}))$ via $w := \mathrm{LCA}_T(\ell_1, \ell_2)$ on the root-to-$q$ path where $\ell_1 \in L$ and $\ell_2 \in R$ lie in opposite child subtrees of $w$, giving $v \in \mathrm{label}(\mathrm{left}(w)) \cap \mathrm{label}(\mathrm{right}(w))$ (handling our `rc_bug_demo` $\Phi_2$ witness cleanly).
2. **Blocking Defect 2 (Theorem B counting & unit propagation, `PROOF.md:185–192`) — RESOLVED:**
   - `PROOF.md:185` establishes $I_{\mathrm{above}} \subseteq \mathrm{label}_T(v_{\mathrm{top}})$.
   - `PROOF.md:187–192` partitions $\mathcal{A}$ by $\hat{\alpha}|_{\mathrm{label}_T(v_{\mathrm{top}})}$ into $\mathcal{A}_1, \dots, \mathcal{A}_r$ ($\sum_{j=1}^r |\mathcal{A}_j| = 2^t$): distinct classes disagree on some $u \in \mathrm{label}_T(v_{\mathrm{top}})$ and are separated at every chain-top cache-lookup node $c$ strictly below $u$ and ancestor of $v_{\mathrm{top}}$ (including $c = v_{\mathrm{top}}$); within each class $\mathcal{A}_j$, all assignments agree on $\mathrm{label}_T(v_{\mathrm{top}}) \supseteq I_{\mathrm{above}}$ and hence realize $|\mathcal{A}_j|$ distinct assignments to $I_{\mathrm{in}} \subseteq \mathrm{ch}(v)$, none can be pruned by UP or empty clauses on $T_{v_{\mathrm{top}}}$, and any two must branch oppositely inside $\mathrm{ch}(v)$, yielding $\sum_{j=1}^r |\mathcal{A}_j| = 2^t \ge 2^{\lceil (m-1)/6 \rceil}$ visits to $w$ (completely handling `andor_bug_demo`).
   - *Tiny non-blocking typo note (`PROOF.md:189`):* The parenthetical `(since $u$ shares a clause with $v$ or a descendant of $v$, which is a descendant of $c$)` should read `$v_{\mathrm{top}}$ or a descendant of $v_{\mathrm{top}}$` (since $u \in \mathrm{label}_T(v_{\mathrm{top}})$ rather than necessarily $\mathrm{label}_T(v)$); the claim $u \in \mathrm{label}_T(c)$ holds unconditionally because $T_{v_{\mathrm{top}}} \subseteq T_c$.
3. **Blocking Defect 3 (`verify.py` docstring & code alignment, `verify.py:13–17, 349, 424–431, 512`) — RESOLVED:**
   - `check_cross_bramble()` (`verify.py:349`) now genuinely exhausts all subsets of size $< m$ for `m in (2, 3, 4)` (matching `verify.py:13–14`).
   - `check_f2_independence()` (`verify.py:424–431`) now distinguishes `is_horiz = mode_vecs is vecs_h`, testing horizontal rows for `vecs_h` and vertical columns for `vecs_v` at `m = 4` (matching `verify.py:15–17`).
   - Comment at `verify.py:512` aligned to `Phi_4`.
4. **Minor Polish Items — RESOLVED:**
   - `PROOF.md:122` specifies $x_{k, j} := 0$ for all $j \in [k]$ in Theorem A Case 1.
   - `PROOF.md:208` and `TARGET.md:38` tighten the Lemma 5 frontier bound to $\le d$ (and $\le d_k$).
   - `PROOF.md:231` strengthens the Theorem C Claim hypothesis to *"a union of connected components $C$ of $F_{d,k}|_\rho$"*, and `PROOF.md:240` notes monotone 1-round unit propagation leaving $S_{\rho_0}$ invariant.

### Pass-2 Receipts

- **`verify.py` verbatim stdout (exit `0`, matching `TARGET.md:49`):**
  ```text
  AST_SELF_AUDIT=PASS nodes=5958 | PHI_K_OK bf_k2=32 dpll_k2..7=6 max_calls=312 | BRAMBLE_OK=True | F2_INDEP_OK checks=1172 | GRID_LEM3_OK all=19683 bal=6492 | RC_CUT_OK k4_S0=3 | DDP_GRID_OK 2x2:cnt=7,cache=7,minDDP=3;2x3:cnt=17,cache=13,minDDP=5;2x4:cnt=41,cache=19,minDDP=8;3x3:cnt=63,cache=31,minDDP=11 | ALL_CHECKS_PASSED
  ```
- **Independent AST:** `5,958` nodes; imports strictly `ast`, `itertools`, `pathlib`; operators strictly `Add` (`201`), `Mult` (`38`), `Sub` (`18`), `Not` (`3`); `0` floats, complex constants, `/`, `//`, `%`, `**`, `pow`, `divmod`, shifts, or bitwise operators.
- **Schema & hygiene:** `parse_target_md` clean (`updated: 2026-12-26T20:13:57Z`); `TARGET.md` (`61` lines, `$$=0`, `$=146`, `odd=[]`, `0` body leaks, `## Scope and Non-Claims`); `PROOF.md` (`287` lines, `$$=50`, `$=1938`, `odd=[]`, `0` body leaks); `0` `__pycache__`/`.pyc`.
