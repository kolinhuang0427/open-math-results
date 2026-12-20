# Blind Adversarial Audit — `targets/durr-cs9903020-bar-tiling-tomo/`

**Auditor:** `audit-1` (`auto` / Gemini Pro Next)  
**Verdict:** **`PASS`**  
**Target:** Dürr–Goles–Rapaport–Rémila (`arXiv:cs/9903020v3`, *TCS* 2003, `bars02.tex` Table L147–155 & §Definitions L162–204) and Dürr–Guíñez–Matamala (`arXiv:0904.3169v1`, *SIDMA* 2012, `nphard3Gutter.tex` §Tiling Tomography L613–626 & §Rectangular tiles L645–683).  
**Blindness scope:** Read only `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-3-report.md`, `notes/novelty-gate2-watch-3.md`, and the cached primary `.src` archives (`tools/.arxiv_cache/eprint/cs_9903020.src`, `tools/.arxiv_cache/eprint/0904.3169.src`). Did **not** read author scratch or Step-0 notes (`notes/triage-brief.md`, `notes/lit-report-watch-2-cs9903020.md`).

---

## 1. Exact Primary Statement & Scope Match (`CHARTER.md` L15)

Verified directly against extracted `bars02.tex` (`cs_9903020.src`) and `nphard3Gutter.tex` (`0904.3169.src`):
- `bars02.tex` L147–155 (Table), L164–204 (§Definitions), L243–248 (Theorem `prop:unif-torus`), and L720–729 (§Concluding remarks) match `TARGET.md` verbatim.
- `nphard3Gutter.tex` L80–86 (`eq:sum=ok` for 3-Color Tomography), L438–441 (Theorem 1: 3-Color Tomography $\mathsf{NP}$-hardness), L613–626 (§Tiling Tomography), and L647–683 (§Rectangular tiles) match `TARGET.md` verbatim.
- **Full settlement verified:** All three `open` cells of `bars02.tex` Table L147–155 (general rectangle, general torus, and torus with uniform $\mathbf{m}$) and the sole open case $p_1 = q_2 = 1, p_2 \ge 2, q_1 \ge 3$ of the two-rectangular-tile classification in `nphard3Gutter.tex` L672–676 are completely settled. Explicit non-claims (`(h=1,v)` and `(2,2)` on rectangles, non-uniform `(2,2)`/`(1,v)` on tori, non-rectangular tile conjecture) are accurate.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

### §1 & Lemma 1 (L11–30) — **SOUND**
- Exact equivalence between the 2-vector formulation $(\mathbf{m}, \mathbf{n})$ (`cs/9903020v3`) and the 4-vector start-projection formulation $(r^1, s^1, r^2, s^2) = (\mathbf{n}, \mathbf{c}, \mathbf{d}, \mathbf{m})$ (`0904.3169v1`) for $T_1 = 1 \times h, T_2 = v \times 1$ verified directly against `nphard3Gutter.tex` L613–626, L647–650.
- Column and row linear recurrences uniquely determine $c_0, \dots, c_{a-1}$ and $d_0, \dots, d_{b-1}$ from $(\mathbf{m}, \mathbf{n})$ (holding through boundary indices $i > a - h$, $h = 1$, $v = 1$, and $h > a$), and the separation criteria $\sum_{k=i-h+2}^i c_k = 0$ and $\sum_{k=j-v+2}^j d_k = 0$ are exact.

### §2.1 & Lemma 2 (L39–124) — **SOUND**
- For every $h \ge 3$ and $v \ge 2$: $0 < 2 \le h - 1 < h < h + 1 < 2h$ and $0 < 1 \le v - 1 < v < 2v - 1$ hold with strict inequalities at the boundary $(h, v) = (3, 2)$. Interval intersections $H_L \cap H_M = [2, h-1] \ne \emptyset$, $H_M \cap H_R = \{h+1\} \ne \emptyset$, $H_L \cap H_R = \emptyset$, and $V_0 \cap V_1 = [1, v-1] \ne \emptyset$, $V_1 \cap V_v = \{v\} \ne \emptyset$, $V_0 \cap V_v = \emptyset$ are exact; columns $0, h, 2h$ lie exclusively in $H_L, H_M, H_R$ respectively.
- All three explicit block tilings $\bar{M}^R, \bar{M}^Y, \bar{M}^G$ are disjoint partitions of $R_{(2h+1) \times 2v}$ with every listed projection $(m_i, n_j, c_i, d_j)$ and $\Psi(\bar{M}^c) = 0$ verified.
- **Lemma 2:** Under (S1)–(S2), the 5 pairwise-disjoint subsets of $\{V_0, V_1, V_v\}$ yield exactly the 5 distinct column profiles $\mathcal{P} = \{\mathbf{1}, \mathbf{0}, \mathbf{u}_1, \mathbf{u}_0, \mathbf{u}_v\}$, satisfying (F1) and (F2). Because $(x, y, z)$ determines all horizontal bars under (S1) and each vertical column complement of height $2v$ tiles uniquely into $v$-bars, $(x, y, z)$ determines $B$ uniquely. All five cases of $y \in \mathcal{P}$ (L118–122) check out with zero gaps, proving $\Psi(B) \ge 0$ with equality iff $B \in \{\bar{M}^R, \bar{M}^Y, \bar{M}^G\}$.

### §2.2 Theorem 1 & Corollary 1 (L126–173) — **SOUND**
- **$\mathsf{NP}$ membership:** Input length is $\ge a + b$, so $ab \le (a+b)^2$ even under binary encoding; verification is polynomial time.
- **Completeness & Soundness:** Cross-boundary induction for Lemma 1 holds exactly: for block $y \ge 1$ and $0 \le i < u \le h - 1$, column $(y-1)(2h+1) + (2h + 1 + i - u)$ has local index in $\{h+2, \dots, 2h\}$, disjoint from $\{0, 2, h+1\}$, where $c^*$ vanishes; symmetrically for rows, $2v + j - t \in \{v+1, \dots, 2v-1\}$, disjoint from $\{0, 1, v\}$, where $d^*$ vanishes. Thus block boundaries are strictly separated, every block $B_{x, y}$ inherits (S1)–(S2) by nonnegativity of start counts, global $\sum_{x, y} \Psi(B_{x, y}) = \sum_c N_c \Psi(\bar{M}^c) = 0$ forces $B_{x, y} \in \{\bar{M}^R, \bar{M}^Y, \bar{M}^G\}$ everywhere, and the linear system from $(n_v, n_{2v-1}, m_0, m_h)$ recovers $(\rho, \sigma)$ uniquely.
- **Corollary 1:** Exhaustive case check over all coprime $(p_1, q_1, p_2, q_2)$ up to tile swap and transpose confirms the entire two-rectangular-tile dichotomy is closed.

### §3 Lemma 3 & Theorem 2 (L176–191) — **SOUND**
- **Lemma 3:** With $h \mid a'$ and $v \mid b'$ ($a', b' \ge 1$), $a = a'+1 > a' \ge h$ and $b = b'+v \ge 2v$. In any torus tiling with $m_{a'} = b/v$ and $n_j = a'/h$ ($b' \le j < b$), the $b/v$ disjoint vertical bars in column $a'$ cover all $b$ cells of column $a'$ (regardless of cyclic shift), blocking all horizontal wrap-around; then the $a'/h$ disjoint horizontal bars in each wall row $j \in [b', b-1]$ cover all $a'$ remaining cells $\{0, \dots, a'-1\} \times \{j\}$, blocking all vertical wrap-around in columns $\{0, \dots, a'-1\}$. Restriction gives an exact rectangle tiling of $R_{a' \times b'}$ with $(\mathbf{m}', \mathbf{n}')$.
- **Theorem 2:** Padding $q = (-Q) \bmod h$ all-$R$ columns preserves 3-Color Tomography balance equations and feasibility, makes $h \mid a' = Q'(2h+1)$ and $v \mid b' = P(2v)$, and applies Lemma 3 in polynomial time.

### §4 Theorem 3 (L194–262) — **SOUND** (with 2 minor non-blocking expositional notes)
- **Case 1 ($m = 0$):** Exact across all edge cases (including $h > a$ and $v > b$).
- **Case 2 ($m \ge 1$):**
  - Step 1 necessity of (C1), $v \le vm \le b$, $(\star)$, and $\sum_j r_j = a v m$ ($\sum_j y_j = am$) is exact.
  - Step 2 equivalence $(\star) \iff (\dagger) + (\sum_{u=0}^{v-1} y_u = r_{v-1})$ holds across boundary cases $v = 1$ and $v = b$. Telescoping $(\dagger)$ yields $\Delta_{c, q} = R_c - R_{(c-1)\bmod g}$, giving (C2) when combined with $\sum_c R_c = avm$. Under (C1)–(C2), $v \le vm \le b$ holds automatically (L220), and the Bézout proof ($p T = D \in \mathbb{Z}$, $q T = am - \sum \Delta_{c, t} \in \mathbb{Z}$, $\gcd(p, q) = 1 \implies T \in \mathbb{Z}$) is completely rigorous. Existence of $y \in \mathbb{Z}_{\ge 0}^b$ solving $(\star)$ with $\sum y_j = am$ is equivalent to (C3).
  - Step 3 cyclic-modular placement $V(k \bmod a, s_k)$ verified across every boundary case ($j \ge v - 1$, $j < v - 1$ where $b + j - v + 1 \ge j + 1 > j$ and $P_j \le r_j$, $r_j \in \{0, a\}$, $P_j = 0$, $m = 1$, $v = 1$, $v = b$, $h > a$ with $n_j = 0$): $I_j = \{(P_j - r_j + \ell) \bmod am : 0 \le \ell < r_j\}$ holds unconditionally, $a \mid am$ and $r_j \le a$ guarantee pairwise distinct column residues mod $a$ (disjointness + contiguous arc $V_j$), and $\mathbb{Z}_a \setminus V_j = \{(P_j + \ell) \bmod a : 0 \le \ell < h n_j\}$ tiles cleanly into $n_j$ disjoint horizontal bars.
  - Complexity: $O(a + b)$ integer ops for decision (walking $c, t$ fills $\Delta$ indexed by $u$ directly in $O(b)$ without modular inversion; $v > b$ or $m > b$ or $h n_j > a$ reject immediately so intermediate integers have $O(\log(ab))$ bits) and $O(ab)$ reconstruction.
  - Remark (L260–261): Exact recovery of `bars02.tex` Theorem `prop:unif-torus`.
- **Minor non-blocking expositional notes (zero logical defect):**
  1. `PROOF.md` L204: In the statement of (C3), $T = \frac{1}{p}(r_{v-1} - \sum_{u=0}^{v-1} \Delta_{u\bmod g, t(u)})$ assumes $v \le b$ so that $r_{v-1}$ and $t(u)$ ($0 \le u < v$) are in range; as L220 explicitly proves, (C1)–(C2) already force $v \le vm \le b$, so (C3) is evaluated conditional on (C1)–(C2) (consistent with the parenthetical in L204).
  2. `PROOF.md` L219: The subheading of Step 2 writes "solvability of $(\star)$ in $\mathbb{Z}_{\ge 0}^b$" where the body (L217, L220, L230, L234) actually establishes equivalence between (C2)–(C3) and solvability of $(\star)$ in $\mathbb{Z}_{\ge 0}^b$ **with $\sum_{j=0}^{b-1} y_j = am$** (equivalently $\sum_{j=0}^{b-1} r_j = avm$). Both directions of Theorem 3 itself are proved rigorously without gap.

---

## 3. Computational Verification

1. **Author's `verify.py`:** Re-executed `.venv/bin/python -B -W error -u targets/durr-cs9903020-bar-tiling-tomo/verify.py` → exit `0` (`ALL SUITES PASSED!`). External AST inspection confirmed `IMPORTS: ['math', 'random']` (solely `math.gcd` and fixed-seed `random.Random(20261220)`), zero floats, zero `Div`/`Pow` nodes (`SUSP: []`).
2. **Independent clean-room zero-float audit suite (exit `0`):**
   - **Block gadgets & Lemma 2:** Checked all three tilings $\bar{M}^R, \bar{M}^Y, \bar{M}^G$, projections, and Lemma 1 recurrences across all $90$ pairs $(h, v) \in [3, 12] \times [2, 10]$; independently enumerated all $5^{2v}$ row patterns under (S1)–(S2) for $(3,2), (3,3), (4,2), (4,3), (5,2)$, confirming all $35$ valid tilings satisfy $\Psi \ge 0$ with unique zeros $\{\bar{M}^R, \bar{M}^Y, \bar{M}^G\}$.
   - **Lemma 3 (direct torus-vs-rectangle backtracking):** `1,518` instances (`482` YES, `1,036` NO, `0` mismatches) with unconstrained wrap-around torus backtracking.
   - **Theorem 1 (raw rectangle backtracking without block-separation assumption):** Verified `1x2` YES (`14x4`), `1x3` YES (`21x4`), and `2x2` NO (`14x8`) directly.
   - **Theorem 3 (exhaustive clean-room torus backtracking):** `3,146` exhaustive instances over all $ab \le 12$, $h \in [1, a+2]$, $v \in [1, b+2]$ (`1,820` YES, `1,326` NO, `134` failing strictly at (C3), `406` with $v > b$, `567` with $h > a$, `0` mismatches), plus `7,211` exhaustive $g > 1, p > 1, q > 1$ instances (`(2,6,1,4,1), (3,6,1,4,1), (3,6,2,4,1), (2,10,1,6,1)`, `2,030` failing strictly at (C3), `0` mismatches).
