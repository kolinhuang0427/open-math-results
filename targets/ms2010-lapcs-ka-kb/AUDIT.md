# Blind Audit Report — `targets/ms2010-lapcs-ka-kb`

- **Auditor:** `audit-c-2` (Pro, strictly blind; read ONLY `CHARTER.md`, `TARGET.md`, `PROOF.md`, and the primary sources before completing independent mathematical & pure-integer computational verification; inspected `verify.py` ONLY afterward; never read `notes/` or author commentary)
- **Date (UTC):** `2026-12-14T07:25Z`
- **Target:** `targets/ms2010-lapcs-ka-kb/` (Dániel Marx & Ildikó Schlotter, *WG 2010*, LNCS 6410:244–255, `doi:10.1007/978-3-642-16926-7_23`; *Open Problems for FPT School 2014*, `fptschool.mimuw.edu.pl/opl.pdf`, p. 4)
- **Verdict:** **PASS**

---

## 1. Primary Source & Verbatim Statement Fidelity

Independently fetched and read both `https://fptschool.mimuw.edu.pl/opl.pdf` (p. 4, *"Longest common subsequence for strings with arcs (*)"*, citing `[64]` Marx & Schlotter WG 2010) and `http://www.cs.bme.hu/~ildi/pub/annot_seq.pdf` (Marx & Schlotter WG 2010, pp. 1–3):

1. **Verbatim quote check (*FPT School 2014*, p. 4):**
   > *"A string with arcs is a string over some finite (fixed, constant-size) alphabet $\Sigma$, where additionally some pairs of letters are connected by edges, and every letter is incident to at most one edge. Given two strings with arcs $A$ and $B$, and integers $k_A$ and $k_B$, we would like to delete $k_A$ letters from $A$ and $k_B$ letters from $B$ to obtain equal words (including the edges). Is this problem FPT, parameterized by $k_A + k_B$? In [64] it is shown that it is FPT for the restricted case $k_B = 0$."*
   - Matches `TARGET.md` L16 and `PROOF.md` L8 verbatim.
2. **Model & scope fidelity:** Every letter is incident to at most one edge (matching / `crossing` arc level), arbitrary crossing arcs are permitted, and deleting a letter deletes any incident arc. Theorem 1 solves this exact problem constructively in deterministic $2^{O(k^4 \log k)} \cdot (n_A + n_B)$ time over any alphabet $\Sigma$ (including constant-size and arbitrary unbounded alphabets), and honestly excludes `unlimited` (degree $\ge 2$) annotations and polynomial kernels.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **Section 2 (Two-Sided Fragmentations & Lemma 1, L25–64):** **Sound.**
  - Surviving-index coordinate definitions $a_L, b_L, a_R, b_R, L_F, R_F, \Delta_F$, reversal identity $\Delta_{F^{\mathrm{rev}}}(x^{\mathrm{rev}}, y^{\mathrm{rev}}) = \sigma_F - \Delta_F(x, y)$, and fragment-splitting preservation (skew split strictly increases $m_{\mathrm{nt}} \le k$; $L_F = 0$ with $k_A^F + k_B^F \ge 1$ forces deletion decreasing $k$) verified algebraically with zero off-by-one errors.

- **Section 3 (Stage 1 — `P_T`, `P1`–`P4`, Lemmas 2–3, Corollary 1, L67–134):** **Sound.**
  - **Lemma 2:** Checked every case of `P_T` (Case 0, L94–99: reject / forced deletion / skew split of $H$ with zero left/right splits) and `P1`–`P4` (Case 1, L100–108: skew splits + 1 right split + left-aligned branch leading to reject, forced deletion, or skew split). Branching factor bound $(k_A^F + 1)(k_B^F + 1) + k + 1 \le (k/2 + 1)^2 + k + 1 \le (k + 1)^2 + 1$ verified for all $k \ge 1$.
  - **Lemma 3 (Strict Monotonicity of $\Phi(\mathcal{F}) \in [0, 8k]$):** Carefully verified all 4 properties in BOTH $\mathcal{F}'$ and $(\mathcal{F}')^{\mathrm{rev}}$ under a right split $F \to (F_1, F_2)$ at minimum violating index $t^*$. Crucially:
    - Because `P4` only quantifies over pairs $(x', y')$ that are **both** non-trivial, moving $F_2$ to trivial shrinks the non-trivial position set and preserves all existing `P4` properties in both directions (with identical $\Delta$ and $\sigma$ on $F_1$ and $F_1^{\mathrm{rev}}$).
    - Because `P3(F^{\mathrm{rev}})` checks suffix $[a_R(F, u)+1, a_2^F]$ and $a_2^{F_1} - a_2^F = b_2^{F_1} - b_2^F = -(L_F - t^*)$, `P3(F^{\mathrm{rev}}) => P3(F_1^{\mathrm{rev}})` holds identically.
    - Any newly created `P_T` violation on $F_2$ is handled by Case 0 with zero left/right splits (only reject, $k \to k - 1$, or $m_{\mathrm{nt}} \to m_{\mathrm{nt}} + 1$).
  - **Corollary 1:** At fixed $k$, $\le k(8k + 1)$ splits between deletion commits give $2^{O(k^2 \log k)}$ leaves before $k \to k - 1$.

- **Section 4 (Stage 2 — Periodicity, Boundary Isolation, Lossless Balanced Elimination, Lemmas 4–5, L137–231):** **Sound.**
  - **Lemma 4(1):** Both $\sigma_U < 0$ and $\sigma_U > 0$ verified on both $I_A(U)$ and $I_B(U)$ (non-empty whenever $L_U > \max(k_A^U, k_B^U)$): letters and arc-existence indicators are strictly $p_U$-periodic.
  - **Lemma 4(2):** $L_U(x) \neq R_U(x)$ and matching injectivity force $|\{L_H(z), R_H(z)\}| = 2$, so $\sigma_H \neq 0$ ($H \in \mathcal{U}$).
  - **Lemma 4(3):** Verified $L_U(x + \sigma_U) = R_U(x)$ for both signs of $\sigma_U$, exclusion of $M_A[x + \sigma_U] \in \mathcal{T}$ via `P_T`, and matching rigidity forcing $M_A[x + \sigma_U] = z \pm \sigma_H$ with preserved diagonal (`+`) or anti-diagonal (`-`) type (and symmetric backward step $x - \sigma_U$ and $M_B$ law).
  - **Stage-2 Step 0–2 & Progress Branches (L179–202):** Step 0 eliminates $L_U \le m_U = \max(k_A^U, k_B^U)$ in $\le 4k$ deletion branches; Step 1 isolates `L`- and `R`-arcs from $\mathcal{T}$ cleanly ($t_L^0, t_R^0$); Step 2 scans $\mathcal{B}$-border strips of width $m_U$ ($t_L, t_R$). Checked the right-border progress window (L199: $d_A(U, t) < k_A^U \implies D_A \cap [a_1^U + t + k_A^U, a_2^U] \neq \emptyset$ by counting the last $L_U - t$ positions of $A_U$), and confirmed that $t_L(U) > t_R(U)$ forces every compatible solution into the progress branches.
  - **Lemma 5(1)–(2):** Every boundary inequality in (1) verified (confirming $x \in I_A(U)$ and $L_U(x), R_U(x)$ avoid $\mathcal{T}$ outside the border strips, so Lemma 4(2) forbids arcs to $\mathcal{B}$). Every arc case in (2) verified (including $\mathcal{B} \leftrightarrow \mathcal{U}$ in fixed left prefix / fixed right suffix where `P_T` + $t_L(U) \le t_R(U)$ exclude $\mathcal{T}$-partners, and arcs hitting deleted tails of $\mathcal{B}$).

- **Section 5 (Stage 3 — Elementary Integer `UTVPI` & Cell Invariance, Lemmas 6–7, L234–297):** **Sound.**
  - **Lemma 6 (`UTVPI` Elimination):** Integer Fourier–Motzkin with exact floor halving ($2 y_a \le d \iff y_a \le \lfloor d/2 \rfloor$, $-2 y_a \le d \iff -y_a \le \lfloor d/2 \rfloor$) is exact because all upper/lower bounds evaluated at integer $y_{< r-1}$ are integers. Runs in $O(|\mathcal{S}| + r^3)$ time.
  - **Stage-3 Cells & Lemma 7 (Cell Invariance):** Adversarially stress-tested all subtle edge cases:
    1. *Period cancellation & proximity radius ($M_{\mathrm{buf}} = 2 k_{\mathcal{U}} + 2$, $W = 4 k_{\mathcal{U}} + 6$):* Verified exact cancellation of $(p_i, p_j)$ in `(E3)` ($z' - (a_1^{U_j} + c_{j, t'}) = \varepsilon(m - \varepsilon y_v - \mathrm{shift}_y) p_j + (\mathrm{rem} - \rho_{j, t'})$). Even accounting for $\delta^A \le k_{\mathcal{U}}$ offsets on both ends, adjacent neighborhoods have $|y_u - \varepsilon y_v - \mathrm{shift}_y| \le 4 k_{\mathcal{U}} + 2 < W$.
    2. *Opposite-sign crossings ($\varepsilon_1 = -\varepsilon_2$):* Verified exact crossing coordinate $\gamma_{\mathrm{cross}} \in \mathcal{C}_i$ in `(E1)` (L266): any kept aligned match with $\varepsilon_1 = -\varepsilon_2$ forces $|m_1 - \gamma_{\mathrm{cross}}| \le k_{\mathcal{U}} + 1$, impossible near any floating cut ($|m_1 - \gamma_{\mathrm{cross}}| \ge 2 k_{\mathcal{U}} + 6$).
    3. *Fixed prefix/suffix targets with $\mathcal{T}$-arcs:* Verified that when a floating cut $u \in \mathcal{K}$ of $U_i$ maps via Lemma 4(3) into $[0, t_L(U_j))$ or $[t_R(U_j), L_{U_j})$ of $U_j$ (even if $U_j$'s prefix contains $\mathcal{T}$-arcs on other residue classes), Lemma 4(3) on $U_i$ directly forces $M_B[L_{U_j}(z_q)] \in \{L_{U_i}(x_q), R_{U_i}(x_q)\} \subseteq B_{U_i}$ (and symmetrically for $R_{U_j}(z_q)$), keeping $u'$ in the same floating cluster $\mathcal{K}$ with $\chi(u') = \chi(u)$ without requiring Lemma 4(3) on $U_j$.
    4. *Non-periodic boundary buffers & pinned cuts:* Verified that arcs between non-periodic buffers $[t_L(U_i), t_L(U_i) + M_{\mathrm{buf}})$ and $I^\circ(U_j)$ cannot be crossed by any floating cut of $U_j$ via `(E1)` from the $U_j$-side ($M_{\mathrm{buf}} + k_{\mathcal{U}} + 1 = 3 k_{\mathcal{U}} + 3 < W + 1$).
    5. *Self-ribbons & odd-sign cycles:* Self-anti-diagonal $2 y_u - \mathrm{shift}_y$ is retained in `(E3)` and pins $y_u$ whenever within $[-W, W]$; any odd-sign cycle pins its cluster.
    6. *Pure bulk arcs (Step 4):* Verified that any bulk arc $(x', z')$ with margin $> k_{\mathcal{U}} p_i$ in $s$ and $> k_{\mathcal{U}} p_j$ in $s'$ implies overlap width $\ge 2 k_{\mathcal{U}} + 1 \ge 3$ in residue class $x' \bmod p_i$ in $y$, ruling out opposite-sign coincidences ($\le 1$ solution for fixed $\Delta_{j, s'}$) and giving exact translation invariance.

- **Section 6 (Theorem 1 — Soundness, Completeness, Linear-Time FPT Bound, L300–317):** **Sound.**
  - Combined Stage 1 + Stage 2 depth at fixed $k$ is $\le k(8k + 1)$ (since Stage 2 progress branches strictly increase $m_{\mathrm{nt}} \le k$ or decrease $k$), giving $2^{O(k^3 \log k)}$ across $k$ deletion levels, times $2^{O(k^4 \log k)}$ Stage-3 cells per leaf, times $O(n_A + n_B)$ per node/verification $\implies 2^{O(k^4 \log k)} \cdot (n_A + n_B)$ over any alphabet $\Sigma$.

---

## 3. Independent Pure-Integer Implementation & Stress-Test (BEFORE Reading `verify.py`)

Implemented the entire 3-stage algorithm from scratch strictly from `PROOF.md` in an independent pure-integer Python script (`audit_ms2010_independent.py`, AST-audited: 0 floats, 0 complex literals, 0 `/` true divisions), with direct runtime assertions checking Lemma 3 ($\Phi(\mathcal{F}') \ge \Phi(\mathcal{F}) + 1$), Lemma 4(1)–(3) across full interiors, and Lemma 5(1):

- **Lemma 6 (`UTVPI`):** `250/250` random 1–4 variable integer `UTVPI` systems (`85` SAT, `165` UNSAT) + explicit odd-parity halving trap matched exhaustive brute force 100%.
- **Random `LAPCS(crossing, crossing)` vs exhaustive brute force:** `250/250` random instances (`152` YES, `98` NO; $k_A, k_B \in \{0, 1, 2\}$, $|\Sigma| \in \{1, 2, 3\}$) + `40/40` targeted balanced+unbalanced crossing-arc instances matched exhaustive brute force 100%.
- **Adversarial constructions & constant-node FPT scaling:**
  - Fixed left prefix with 5 unbreakable distinct-letter $\mathcal{T}$-arcs + anti-diagonal ribbons (`kA=3,kB=1` YES; `kA=2,kB=0` YES and hard NO): exact.
  - Unequal-period ($p_0 = 2, p_1 = 1$) simultaneous `+1` & `-1` ribbons (`kA=3, kB=0`, $M = 40, 80$): both YES and hard NO exact with constant node counts (`25` / `13`).
  - Two-sided opposite-sign `(1, 0) <-> (0, 1)` rainbows ($M = 40, 80$) and self-anti-diagonal rainbow (`N = 80, kA = 2, kB = 0`): exact.
  - Direct floating-cluster Cell Invariance verification (YES and NO cells with $\Delta_{\mathcal{K}} = +20$): exact.
  - Direct Stage-3 `UTVPI` scaling on 4-proper anti-diagonal instances across $N \in \{120, 240, 480\}$ (up to 966-char strings): exact solutions found with **strictly constant** counts `stage1_nodes=13, stage2_nodes=1, stage3_leaves=1, utvpi_cells=170` across all $N$.

---

## 4. Post-Audit Inspection of Author's `verify.py`

Inspected and ran `targets/ms2010-lapcs-ka-kb/verify.py` (`python -B -W error -u`) ONLY after completing all independent checks above:
- Exited 0 cleanly: `Stage 0` AST pass; `Stage 1` 200/200 UTVPI; `Stage 2` 300/300 random + 32/32 edge cases vs brute force; `Stage 3A` hard-NO scaling `N=16..256` constant `stage1_nodes=27`; `Stage 3B` unique-midpoint `+1 & -1` `N=80..1280` constant asymptotic nodes `N>=320` (`s1=113, utvpi=1805`; NO `s1=141, utvpi=0`) + 10 full-interior Lemma 4 checks; `Stage 3C` two-sided opposite-sign rainbows `N=40..160`; `Stage 3D` `CE1` Stage-2 Step 0 & non-periodic boundary-strip regressions; `ALL CHECKS PASSED.`
- Also audited the extra pruning optimizations used in `verify.py` (`seg_max_len` with `strip_pad = 2 * max(fa, fb)`, `bulk_pruned`, and `±1` deduplication of `ribbon_pairs`/`const_y`) and confirmed they remain sound within $W = 4 k_{\mathcal{U}} + 6$.

---

## 5. Minor Non-Blocking Editorial Notes (No Impact on Validity)

1. `PROOF.md` L265: Writes `b_{\mathrm{base}}^j` for both $A$- and $B$-ribbons (meaning $a_1^{U_j}$ for $A$-ribbons and $b_1^{U_j}$ for $B$-ribbons, as written `\mathrm{base}_j` in L269).
2. `PROOF.md` L133: Uses looser base `(k + 1)^2 + k + 1` in Corollary 1 than Lemma 2's `(k + 1)^2 + 1` (same $2^{O(k^2 \log k)}$ asymptotic bound).
3. `PROOF.md` L294 (Step 4, pure bulk arcs): Mentioning *two* distinct positions in the same residue class $x' \bmod p_i$ (guaranteed by the $> 2 k_{\mathcal{U}} p_i$ overlap) makes the exclusion of opposite-sign ribbon coincidences ($\varepsilon_1 = -\varepsilon_2$) in Step 4 completely explicit.

---

## 6. Final Verdict

**PASS** — Theorem 1 and Lemmas 1–7 are completely self-contained, mathematically rigorous without gaps, faithfully resolve the verbatim Marx & Schlotter (*WG 2010*) / *FPT School 2014* (p. 4) open problem for `LAPCS(crossing, crossing)` parameterized by $k_A + k_B$ in deterministic $f(k) \cdot (n_A + n_B)$ time, and pass both independent pure-integer implementation testing and the author's verification suite.
