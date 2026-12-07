# Adversarial Audit Report: `hemaspaandra-cs0602001-3sat-sld`

- **Auditor:** `audit-48` (blind Pro adversarial audit; `notes/` untouched throughout Pass 1 and Pass 2)
- **Date (UTC):** 2026-12-06
- **Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py`, primary source `tools/.arxiv_cache/pdf/cs_0602001v1.pdf` (`arXiv:cs/0602001v1`)
- **Pass-1 Verdict:** **FAIL** (1 blocking defect B1 in Theorem 3(2), `PROOF.md` L320–L326; Theorems 1, 2, 3(1), 4, and 5 all PASS)
- **Pass-2 Verdict:** **PASS** (Blocking defect B1 and all 6 minor notes verified cleanly resolved; zero remaining defects)

---

## Pass-2 Re-Verification Summary (**PASS**)

Every Pass-1 finding has been independently re-checked against the patched `PROOF.md` and `verify.py`:

1. **Blocking Defect B1 — RESOLVED (`PROOF.md` L320–L326; `verify.py` L892–L953):**
   - `PROOF.md` L320–L326 now restricts $L_D^{(3)}$ and mirror promises (i)–(iii) to $\mathcal{M} := \{4^k : k \ge 1\}$ (computable in $O(|x|)$ time since $|0^{8m}| = 2^{2k+3}$).
   - For all $m < m'$ in $\mathcal{M}$, $m' \ge 4m \implies 11m < 16m \le 4m'$, so the length intervals $[4m, 11m]$ and $[4m', 11m']$ are strictly pairwise disjoint.
   - Within each stage $i$ (choosing the least $m \in \mathcal{M}$ with $4m$ above the relevance ceiling and $(8m)^i + i < 2^m$), the six subintervals $\{4m\}$, $[5m, 6m-1]$, $[7m, 8m-1]$, $[8m+1, 9m]$, $[9m+1, 10m]$, $\{11m\}$ are pairwise disjoint, all inserted strings come in exact mirror pairs inside $[4m, 11m]$, and $A \cap \Sigma^{[4m', 11m']}$ is untouched for every $m' \in \mathcal{M} \setminus \{m\}$ (and empty for unused $m' \in \mathcal{M}$). Hence promises (i)–(iii) hold globally for all $m \in \mathcal{M}$, guaranteeing $L_A^{(3)} \le_{s\text{-}li\text{-}T}^p A \land L_A^{(3)} \le_{s\text{-}ld\text{-}T}^p A \land L_A^{(3)} \not\le_{2\text{-}rtt}^p A$.
   - Independently re-tested with our Pass-1 adversarial $\alpha = 0^{m-1} 1$ cross-stage construction across $\mathcal{M} = \{4, 16, 64, 256, 1024\}$: Promises (i)–(iii) and exact `s-ld == s-li` agreement hold on every $m \in \mathcal{M}$.
   - `verify.py` Suite 4 (L892–L953) now explicitly tests cross-$m$ disjointness, multi-stage mirror promises (i)–(iii), and `s-ld == s-li` agreement across $\mathcal{M} = \{4, 16, 64, 256\}$.

2. **All 6 Minor Notes — RESOLVED:**
   - `PROOF.md` L80: clarifies clauses are duplicate-free literal sets and become distinct-variable sets once Rule 3 deletes tautologies.
   - `PROOF.md` L93, L107: explicitly notes variable-index compression to $\{1, \dots, v\}$ ($O(n \log^2 n)$ preprocessing) behind the $O(K^3)$ deterministic time bound.
   - `PROOF.md` L128: defines $q_k(n)$ piecewise ($0$ for $n \le 1$, $\max(0, \lfloor(n-1)/2\rfloor - k\lfloor\log_2 n\rfloor\lfloor\log_2\log_2 n\rfloor)$ for $n \ge 2$).
   - `PROOF.md` L207, L211: updates Hennie–Stearns simulation overhead to $O(\mathrm{poly}(m) \cdot T \log T)$ and $\mathrm{QP}_2$ closure to $m \le n^d + d \le n^{d+1}$ ($n \ge 2$) with exponent $c(d+1)^2$.
   - `PROOF.md` L429, L431, L432: uses $\ell_0 \le \max(2, p(n)^2)$ (with $\ell_j \le \max(2, p(n)^2)^{2^{t-1}}$) and explicitly notes that $\mathrm{SuppLen}(S_{\mathrm{dexp}}(A))$ and $\mathrm{SuppLen}(S_{\mathrm{pow2}}(A))$ are cofinite subsets of $L_{\mathrm{dexp}}$ and $L_{\mathrm{pow2}}$ respectively (hence in $\mathrm{P}$ for arbitrary $A \notin \{\emptyset, \Sigma^*\}$).
   - `PROOF.md` L253, L450, L452 & `verify.py` L870–L871: §4.2 heading, Suite 4 Prop 3.1(3) + cross-$m$ 3-hop description, and Suite 6 `$k = 2 \dots 10$` range are all synced cleanly with `verify.py`.

3. **Mechanical Verification & Independent AST Audit (Pass 2) — PASS:**
   - Executed `.venv/bin/python -W error -u targets/hemaspaandra-cs0602001-3sat-sld/verify.py`: `EXIT=0`, `ALL_CHECKS_PASS` across Suites 0–6.
   - Independent AST audit of the patched `verify.py`: pure stdlib imports (`__future__`, `ast`, `fractions`, `pathlib`), 0 float literals, 0 complex literals, 0 `ast.Div` nodes, 0 forbidden float/eval/exec calls.

---

## Detailed Section-by-Section Audit (All Sections PASS)

### 1. Primary-Source Match (`arXiv:cs/0602001v1`) — **PASS**
- Checked directly against `tools/.arxiv_cache/pdf/cs_0602001v1.pdf`:
  - **§2 conventions (pp. 4–8):** Shortlex `rank`, pairing function $\langle x_1, \dots, x_k \rangle = 11\beta(x_1)\cdots 11\beta(x_k)$ of length $2(k + \sum |x_j|)$, robust DPTM enumeration $M_i$ ($n^i + i > n$), Definitions 2.2, 2.3, 2.8 all match verbatim.
  - **§3 Robustness (Theorem 3.2, p. 10):** Every $\rho_\alpha$ for $\alpha \in \{lexi, lexd, lexnd, lexni, s\text{-}lexi, s\text{-}lexd, s\text{-}lexnd, s\text{-}lexni\}$ contains $\Sigma^*$, is nonempty-prefix-closed, and is $\mathrm{P}$-decidable; Theorem 3.2 applies cleanly.
  - **§4–5 citations (Theorems 4.2, 4.4, 4.7, 4.9, 4.11, 4.13, 4.14, 4.15, 5.1):** All cited statements match `cs/0602001v1` verbatim.
  - **§6 `Definition 6.2` / `Theorem 6.3` erratum (pp. 35–36):** Confirmed directly! With $w_{a,b} \in \{0s_i, 1s_i\}$ ($|w_{a,b}| = 1 + |s_i|$) and $|\langle z_1, \dots, z_k \rangle| = 2(k + \sum |z_j|)$, the literal pairing definition yields $|h_{\mathrm{bool}}(\phi)| = 2\sum_i N_i(2 + |s_i|)$ ($c_{\mathrm{enc}} = 2$, padding $+12$ bits for $(x_1 \lor \overline{x_1} \lor x_1)$), whereas `cs/0602001v1` pp. 35–36 dropped the polarity bit $+1$ and displayed $2\sum_i N_i(1 + |s_i|)$ and $+6$. Both $c_{\mathrm{enc}} \in \{1, 2\}$ are treated uniformly in Theorem 1.
  - **§6–7 open questions Q1–Q4 (pp. 35, 36–37, 40):** Verbatim match.

### 2. Theorem 1 (Q2 — `3-SAT` Sharpenings, Subexponential Bound, Self-Inclusion, Barrier) — **PASS**
- **Lemma 1.1:** Closed form $M_c(v) = 2((b + c)v - 2^{b+1} + b + 2)$ ($b = \lfloor \log_2 v \rfloor$) and subset bound $L_c(\phi) \ge d \cdot M_c(v^*)$ verified algebraically and computationally.
- **Lemma 1.2 (6-rule DP simplifier):** Checked specifically for resolution blowup! Rule 6 applies **only** to $(1,1)$-variables ($d_+ = d_- = 1$), replacing two clauses $C_+, C_-$ by at most one resolvent $A \cup B$. Even when $|A \cup B| \ge 4$ (tested adversarially up to 6-clauses via chained $(1,1)$-resolutions), $\Phi$ drops by $\ge 2$, every surviving variable's occurrence count $N'_j$ is strictly nonincreasing (both $d_+$ and $d_-$ individually never increase), and equisatisfiability holds. At fixpoint, every clause has size $\ge 2$ and is non-tautological, and every variable has $d_+ \ge 1, d_- \ge 1, d_+ + d_- \ge 3$, forcing $\ge 2$ variables and $\Phi(\mathcal{C}^*) \ge 6$ (tight via $(x \lor y) \land (x \lor \overline{y}) \land (\overline{x} \lor y)$).
- **Lemma 1.3 ($(4,5)$-branching & $\rho \in (2^{2/9}, 2^{9/40})$):** Branching does not require 3-CNF (only clause size $\ge 2$ and non-tautology), so $\Delta \Phi_1 \ge 2d_+ + d_- \ge 5$ and $\Delta \Phi_2 \ge 2d_- + d_+ \ge 4$. Both $g(2^{2/9}) = -(2^{1/9}-1)^2 < 0$ and the exact rational proof of $g(2^{9/40}) > \frac{939887531101887947485587393}{80000000000000000000000000000} > 0$ independently verified.
- **Theorem 1(b):** Even-length parity + surviving $N_j \ge 3$ gives $\le \lfloor(n-1)/2\rfloor - \frac{3}{2} M_c(v_0) + 1$ queries for $n \ge N_k$; verified computationally that $\frac{3}{2} M_c(v_0) - 1 \ge k\lfloor\log_2 n\rfloor\lfloor\log_2\log_2 n\rfloor$ holds already for all $n \ge 16$, $k \ge 1$, $c_{\mathrm{enc}} \in \{1, 2\}$, and piecewise $q_k(n) = 0$ handles $n \le 1$.
- **Theorem 1(c):** Threshold $t = \lfloor n / \lfloor \log_2 n \rfloor^2 \rfloor$ yields $\Phi(\mathcal{C}_\tau) \le K_{\mathrm{hi}}(n) = (\frac{1}{2} + O(\frac{\log\log n}{\log n})) \frac{n}{\log_2 n}$ and total simulation time $O(p(n) n^3 2^t \rho^{K_{\mathrm{hi}}(n)}) \subseteq \mathrm{DTIME}[2^{\frac{9}{80} n/\log_2 n}]$ uniformly via the strict margin $\frac{9}{80} - \frac{\log_2 \rho}{2} > 0$.
- **Theorem 1(d):** Verified on all adversarial edge cases (empty formula, $r=1$, pure $x_r$, tautological clause containing both $x_r$ and $\overline{x_r}$ together, clauses with repeated $x_r$, variable-index gaps, $x_1$-disappearing renaming, equal-length tie-break padding $+6 c_{\mathrm{enc}} < 6 c_{\mathrm{enc}} + 2$) for both $c_{\mathrm{enc}} \in \{1, 2\}$.
- **Theorem 1(e):** Both directions ($\mathrm{P} = \mathrm{NP}$ implication and stage construction of oracle $W$ using $L_W$ at length $3n > n \ge |q| > |z|$) are completely sound.

### 3. Theorem 2 (Q1 — Tight Z-Paddable Sets & 5-Tier Hierarchy) — **PASS**
- Properties **(P1)–(P4)** and tight Z-paddability of $\mathrm{TZ}(A)$ via $\sigma_{\mathrm{TZ}}$ ($|\sigma_{\mathrm{TZ}}(z)| = |z| + 1$) verified.
- **Theorem 2(a):** $A_{\mathrm{E}}$ ($\mathrm{EXP}$-complete), $A_{\mathrm{QP}_2}$ ($\mathrm{QP}_2$-complete), closure of $\mathrm{QP}_2$ under $\le_T^p$, and Deterministic Time Hierarchy Theorem separations for $S_{\mathrm{E}} = \mathrm{TZ}(A_{\mathrm{E}})$ and $S_{\mathrm{QP}_2} = \mathrm{TZ}(A_{\mathrm{QP}_2})$ all hold unconditionally.
- **Theorem 2(b):** All four test languages $L^{(1)}_A, \dots, L^{(4)}_A$ on disjoint length classes mod 4, all four stage types (including Stage $4j-1$'s first-violation-step $t$ argument), relevance ceiling $R_i = \max(n_i + 1, n_i^j + j)$ ensuring $n_\ell - 1 > R_i \ge n_i^j + j$ for all $\ell > i$, and effective decidability of $A$ and $S = \mathrm{TZ}(A)$ are completely airtight.

### 4. Theorem 3 & Theorem 4 (Q4 — `lexi-T`/`lexd-T`, $17 \times 17$ Dichotomy, Class Closures, Relativized $\mathrm{NP}^W$) — **PASS**
- **Proposition 3.1:** Free robustness, consecutive-duplicate caching proof of `lexnd = lexi` and `lexni = lexd`, and strong separation via $L_D = \{0^n \mid 0^n \in D\}$ all **PASS**.
- **Lemmas 3.2, 3.3, 3.4:** All three stage constructions operate within isolated single lengths ($2m$, $n+1$, $n-1$) with no mirror promises; all **PASS**.
- **Theorem 3(1):** Independently verified the transitive closure of the 21 generating edges: exact Hasse diagram (0 redundant edges), antisymmetric 17-element poset, 76 true implications, 213 false implications, and all 15 maximal/strongest non-implications are directly witnessed by cited base separations. **PASS**.
- **Theorem 3(2):** Both directions ($\le_{tt}^p \subsetneq \le_{lexi\text{-}T}^p \cap \le_{lexd\text{-}T}^p$, $\le_{2\text{-}rtt}^p \not\subseteq \le_{lexi\text{-}T}^p \cup \le_{lexd\text{-}T}^p$, and $\le_{s\text{-}li\text{-}T}^p \cap \le_{s\text{-}ld\text{-}T}^p \not\subseteq \le_{2\text{-}rtt}^p$ via sparse $\mathcal{M} = \{4^k : k \ge 1\}$) now **PASS** completely.
- **Theorem 4(a)–(c):** Unique parsing and single-length $2w + p(n) + 3$ monotonicity of $Z = \{\beta(u)11z10^r : z \in B\}$, tight-paddable closures, and the LOW/MIDDLE/HIGH relativized $\mathrm{NP}^W$ diagonalization (all strings at single length $4m$ in $A$ / $8m$ in $W$, disjoint across stages) all **PASS**.

### 5. Theorem 5 (Q3 — $(d,c)$-Gap Paddability, Length-Support Bound, 3-Tier $\mathrm{NP}$-Complete Spectrum) — **PASS**
- **Theorem 5(a):** Forward (`s-li`) and backward disjoint-interval (`ld`) schedules for $(d, c)$-gap paddability, plus $S_{\mathrm{pow}_d}(A) \equiv_m^p A$, $(d, 1)$-gap paddability, and non-tightness for $d \ge 2$, are completely solid.
- **Theorem 5(b):** Length-support counting bounds $\pi_S(n^c + c)$ and $\pi_S(n^c + c) - \pi_S(n)$, and $\pi_S(N) = O(\log N) \implies \mathrm{P}^{S[O(\log n)]} \subseteq \mathrm{R}_{tt}^p(S)$, are completely solid.
- **Theorem 5(c):** All $\le_m^p$ bounds, exact $|L_{\mathrm{dexp}} \cap (n, n^{c+1}]| \le \lfloor \log_2 c \rfloor + 1$ and $|L_{\mathrm{pow2}} \cap [0, n^c+c]| \le \lfloor \log_2(n^c+c) \rfloor$ counting bounds, converse simulations, single-length lex-monotonic closures for tight paddable $A$, specialization to `3-SAT` ($\mathrm{BH}$, $\Theta_2^p$, $\Delta_2^p$, Kadin 1988), and unconditional separation on $S^* = S_{\mathrm{pow2}}(\mathrm{TZ}(D))$ all **PASS**.

---

## Pass-1 Audit History (Archived for Traceability)

- **Pass-1 Blocking Defect B1 (`PROOF.md` L320–L326):** Defining $L_D^{(3)}$ and mirror promises (i)–(iii) for all integers $m \ge 2$ caused stage intervals $[4m, 11m]$ to overlap across distinct $m \neq m'$, violating Promise (i) whenever $\alpha \neq 0^m$ and causing the claimed $\le_{s\text{-}li\text{-}T}^p$ machine to reject $0^{8m'} \in L_A^{(3)}$ at $m' = 2m - j/4$ under an explicit $O(n)$-time 8-query 2-rtt adversary. **Resolved in Pass 2** via $\mathcal{M} = \{4^k : k \ge 1\}$ and verified in `verify.py` Suite 4.
- **Pass-1 Minor Notes 1–6:** All 6 prose/bound/§7-sync cleanups (`PROOF.md` L80, L93, L107, L128, L207, L211, L253, L429, L431, L432, L450, L452) **resolved in Pass 2**.
