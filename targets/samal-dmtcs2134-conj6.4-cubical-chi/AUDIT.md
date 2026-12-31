# Blind Adversarial Pro Audit — `samal-dmtcs2134-conj6.4-cubical-chi`

> **Pre-promotion addendum (`2026-12-31`):** Both 1-line mathematical fixes (`§1` `$x(G) \le 2 - 1/\lceil \chi(G)/2 \rceil$`; `§0`/`Thm 3b` dense `$\bigcup [r, r+\delta_r)$` containing open dense `$\bigcup (r, r+\delta_r)$`) and all 4 minor wording nits were applied in `PROOF.md`, `verify.py` differs from `notes/verify_audit1.py` only in 2 docstring lines, and `audit-3` has not re-read the 2-line packaging diff yet; full Gate 3 remains pending the `2026-12-31T04:40Z` OpenAlex reset.


- **Auditor:** `audit-3` (independent blind review)
- **Date:** `2026-12-31`
- **Audited Files:**
  - [pro-attempt-audit-1-20261231.md](file:///Users/kolin/Documents/open-math/targets/samal-dmtcs2134-conj6.4-cubical-chi/notes/pro-attempt-audit-1-20261231.md)
  - [verify_audit1.py](file:///Users/kolin/Documents/open-math/targets/samal-dmtcs2134-conj6.4-cubical-chi/notes/verify_audit1.py)
- **Independent Probe:** [audit3_probe_samal.py](file:///Users/kolin/Documents/open-math/targets/samal-dmtcs2134-conj6.4-cubical-chi/notes/audit3_probe_samal.py) (pure-stdlib, AST-enforced zero-float & zero-`/`, exit `0`)

## Executive Verdict

| Component | Verdict | Summary |
|---|---|---|
| **Theorem 1** (1a, Lemma 1, Lemma 2, 1b — rational $s > 2$) | **`PASS`** *(with 1 mandatory 1-line fix in §1 Preliminaries)* | Core proof (LP BFS/Hadamard, mutual-induction Krawtchouk bound, half-cube tensor-power dictator theorem, elementary quotient reduction from Positive `1-in-3-SAT`) is **completely airtight**. **Mandatory §1 fix before promotion:** §1 line 45 asserts the false inequality $x(G) \le 2 - 2/\chi(G)$ (counterexample: $K_3$ has $x(K_3) = 3/2 > 4/3 = 2 - 2/3$; $K_5$ has $5/3 > 8/5$); replace with Šámal Corollary 2.3's $x(G) \le 2 - 1/\lceil \chi(G)/2 \rceil$. |
| **Theorem 2** (2a, 2b — literal real & computable-real refutation) | **`PASS`** | Both non-computable undecidability (2a) and finite-step diagonalization yielding dense computable irrationals (in fact transcendentals) with $L_s \notin \mathsf{NP}$ (2b) are **100% airtight**. |
| **Theorem 3** (3a, Lemma 3, 3b — gap hardness & irrational intervals) | **`FAIL`** *(trivial 1-line topological fix in Thm 3b)* | Theorem 3a (constant-gap hardness, no PTAS), Lemma 3 (exact odd-subdivision identity), and the $(2, 2 + \delta_0)$ part of Theorem 3b are **100% airtight**. **Blocking misstatement in Theorem 3b (and §0 item 3b):** the union $U := \bigcup_{r \in \mathbb{Q} \cap (2, \infty)} [r, r + \delta_r)$ is called an **"open dense subset"** of $(2, \infty)$, which is **mathematically false** (proved below: $3 \notin \operatorname{int}(U)$ since $\mu(U \cap (3 - \epsilon, 3)) < \epsilon / 1000$ for all $\epsilon \in (0, 1]$). Replacing with *"dense subset $U$ (containing the open dense subset $\bigcup_{r \in \mathbb{Q} \cap (2, \infty)} (r, r + \delta_r)$)"* resolves the flaw completely. |

---

## 1. Primary Source & Exact Definitions Verification

Verified live via `.venv/bin/python tools/arxiv_fetch.py eprint 0911.2589` (`chiq-a.tex`, 1,238 lines) and CrossRef API (`doi:10.46298/dmtcs.2134`, *DMTCS* vol. 17:2, issued `2015-11-18`, `is-referenced-by-count = 0`):

- **Verbatim Conjecture 6.4** (`chiq-a.tex` L1200–1203):
  > *"For any $s>2$ determining if an input graph $G$ satisfies $\chi_q(G) \le s$ is NP-complete."*
  Matches `TARGET.md` and `pro-attempt-audit-1-20261231.md` verbatim.
- **Graph conventions** (`chiq-a.tex` L231–237): undirected, loopless, non-edgeless simple graphs (terminology per Diestel). Parallel edges do not change $x(G)$ anyway, and outputting simple graphs in Theorem 1b is strictly stronger.
- **Exact definitions & numbering** (`chiq-a.tex` L239–250, L337–380, L440–469):
  - $x(G) = \inf\{n/k : \exists\text{ cut } n/k\text{-cover of } G\} \in [1, 2)$, $\chi_q(G) = \frac{2}{2 - x(G)} \in [2, \infty)$, so $\chi_q(G) \le s \iff x(G) \le t(s) := 2 - 2/s \in (1, 2)$.
  - All numbered citations to Šámal (`Observation 1.1`, `Lemma 1.2` / `xTT`, `(eq:LP1)`, `(eq:LP2)`, `Corollary 2.2` / `xvalues`, `Conjecture 6.4`) match `chiq-a.tex` exactly.
- **Mandatory §1 Fix (Error #1):**
  - `pro-attempt-audit-1-20261231.md` §1 (line 45) states:
    > *"(specifically, $x(G) \le 2 - 2/\chi(G) < 2$, or directly via $x(G) \le x(K_n) = 2 - 1/\lceil n/2 \rceil < 2$)"*
  - The bound $x(G) \le 2 - 2/\chi(G)$ is **false for odd chromatic numbers**: for $G = K_3$ ($\chi = 3$), $x(K_3) = 3/2 > 4/3 = 2 - 2/3$; for $G = K_5$ ($\chi = 5$), $x(K_5) = 5/3 > 8/5 = 2 - 2/5$ (Šámal himself commented out `2 - 2/\chi(G)` at `chiq-a.tex` L465 and proved $x(G) \le 2 - 1/\lceil \chi(G)/2 \rceil$ in Corollary 2.3 / `xbounds`).
  - **Impact:** Non-fatal to Theorems 1–3 (the adjacent bound $x(G) \le x(K_n) = 2 - 1/\lceil n/2 \rceil < 2$ is true and suffices for $x(G) < 2$), but **must be corrected** before promotion to `PROOF.md`.

---

## 2. Adversarial Audit of Theorem 1

### 2.1 Theorem 1a ($\mathsf{NP}$ Membership) — **PASS**
- Rewriting `(eq:LP1)` as $A w - u = \mathbf{1}_m$ ($w, u \ge 0$) gives full row rank $m$ (via $-I_m$), feasibility (e.g., weight $1$ on every cut since every loopless edge $uv$ lies in $\delta(\{u\})$), and lower bound $1$ (since $m \ge 1$). Hence a basic feasible solution $(w^*, u^*)$ exists with $1 \le r \le m$ active cuts (note $r = 0$ is impossible since $-u = \mathbf{1}_m$ violates $u \ge 0$).
- Permuting rows puts the basis into lower block-triangular form with invertible $B_{11} \in \{0, 1\}^{r \times r}$. Cramer's rule + Hadamard's bound give $1 \le D \le r^{r/2} \le m^{m/2}$ and $0 \le N_i \le m^{m/2}$, with binary bit-length $\le \lceil \frac{m}{2}\log_2 m \rceil + 1 \le m\lceil \log_2(m+1) \rceil$ (checked down to $m = 1$: $1 \le 1$).
- Total witness size is $O(m(n + m\log m)) = O(n^4 \log n)$, exact integer verification of coverage and $S < 2D$ runs in $\mathrm{poly}(n + m)$ time, and polynomial-time comparison with $s$ covers all rationals and algebraic reals (via isolating interval + sign of $Q^d f(P/Q)$). Edgeless graphs are excluded per Šámal; bipartite graphs ($S = D$, $\chi_q = 2 < s$) pass cleanly.

### 2.2 Lemma 1 (Mutual-Induction Krawtchouk Spectral Bound) — **PASS**
- Re-derived by hand: both complement symmetry $\mu(p - r, k; p) = (-1)^k \mu(r, k; p)$ and the two-coordinate conditioning identity (4) hold identically for all $p \ge 4$, $2 \le r \le p - 2$, $1 \le k \le p - 1$.
- Base case $p = 2$ and all inductive boundaries ($k \in \{1, p-1\}$, $r = 0$, $r = 1$) checked explicitly; sign for $r > p/2$ is properly handled via $|1 - 2r/p|$ in (6) (while §0 explicitly restricts to $1 \le r < p/2$ where $1 - 2r/p > 0$).
- All three interior subcases verified algebraically by hand:
  - **Subcase A ($r = p/2$, $p = 2r \ge 4$):** Works down to $p = 4, r = 2$ ($B(2; 2) = B(0; 2) = 1$, giving $\frac{2+2}{12} = \frac{1}{3} = B(2; 4)$).
  - **Subcase B ($r = p/2 - 1$, $p = 2r + 2 \ge 6$):** Exact algebra $\frac{5r^2 - 3r + 4}{2(r+1)(4r^2 - 1)} = \frac{1}{r+1} - \frac{3(r-1)(r+2)}{2(r+1)(4r^2 - 1)} < \frac{1}{r+1}$ for $r \ge 2$.
  - **Subcase C ($2 \le r \le p/2 - 2$, $p \ge 8$):** Exact algebra gives slack $\frac{2r(p-r)(p-2r)}{p(p-1)(p-2)} > 0$.
- Independently verified in `audit3_probe_samal.py` directly against subset expectation over $\binom{[p]}{r}$ for $p \in \{2, 4, 6, 8\}$ and exhaustively over all even $p \le 40$, $0 \le r \le p$, $1 \le k \le p - 1$.
- Also verified against `arXiv:0904.4600v3` (`wg.tex` Lemma `lem:ineq`, L1238–1300): Engström–Färnqvist–Jonsson–Thapper proved the one-sided non-strict inequality $N_o(n, k, x) \le \binom{n-1}{k-1}$, so `audit-1`'s characterization of Lemma 1 as strengthening it to strict two-sided magnitude separation is accurate.

### 2.3 Lemma 2 (Half-Cube Tensor-Power Dictator Theorem) — **PASS**
- For even $p \ge 6$ and even $q \in [p/2 + 1, p - 2]$, $r = p - q \in [2, p/2 - 1]$ is even, $H_{p, q} = \mathrm{Cay}(A, W_q)$ is simple, loopless, connected, and non-bipartite (verified on $H_{6, 4}$ via BFS + odd cycle).
- Because $q$ is even, $\mu(q, p - k; p) = \mu(q, k; p)$ is well-defined on $\mathcal{F} = 2^{[p]}/(S \sim [p]\setminus S)$, and $\Lambda(\vec{S}) = \prod_{j=1}^m \mu(q, |S_j|^*; p)$ achieves its strict minimum $-\alpha = -(2q/p - 1)$ uniquely on $\mathcal{D}_1$ (all five $(m_1, m_{\ge 2})$ cases verified).
- Parseval cut bound $\frac{|\mathrm{cut}(f)|}{|E|} \le \frac{1+\alpha}{2} = \frac{q}{p}$ has exact equality iff $f$ lies in $\mathrm{span}\{\chi_{e_{j,i}}\}$.
- **Sharpness of $p \ge 6$ checked:** At $p = 4$, $[\{1,2\}] = [\{3,4\}]$ in $\mathcal{F}$, and `audit3_probe_samal.py` explicitly verifies that the **non-dictator** $f(x) = \frac{1}{2}(\chi_{\{1\}} + \chi_{\{2\}} + \chi_{\{3\}} - \chi_{\{4\}})$ is $\{\pm 1\}$-valued on all of $A_4$. For $p \ge 6$, $p - 2 \ge 4 > 2$ ensures all $\binom{mp}{2}$ product characters $\chi_{e_{j,i} \oplus e_{j',i'}}$ are nontrivial and pairwise distinct in $\widehat{A^m}$ (verified via full $16 \times 16$ orthogonality on $A_6$), forcing $c_{j,i} c_{j',i'} = 0$ and unique coordinate dictator $f = \pm \chi_{\{i^*\}}(x_{j^*})$.
- Explicit $p/q$-cover by the $p$ coordinate cuts + weak duality with $y \equiv 1$ gives $x(H_{p,q}) = p/q$ and $\chi_q(H_{p,q}) = \frac{2q}{2q - p}$.

### 2.4 Theorem 1b (Quotient Reduction $\Phi \mapsto G(\Phi)$) — **PASS**
- **Parameters & fallback clique:** For any rational $s > 2$, $t = 2 - 2/s = a/b$ with $1 \le b < a < 2b$ automatically forces $b \ge 2, a \ge 3$, hence even $p = 2a \ge 6$, even $q = 2b \ge 4$, and $p/2 + 1 \le q \le p - 2$. Fallback $K_{2m_0}$ ($m_0 = \lfloor \frac{q}{2q-p} \rfloor + 1$) satisfies $x(K_{2m_0}) = 2 - 1/m_0 > p/q$.
- **`3-SAT` $\to$ `Positive 1-in-3-SAT` gadget:** Verified across all 8 values of $(L_1, L_2, L_3) \in \{0, 1\}^3$.
- **Unconditional looplessness (stronger structural check):** Define the invariant $\psi$ on $\widetilde{V}$ by $\psi(v; a, a) = \psi(c; a, a, a) = \mathrm{const}(a)$, $\psi(v; a, b) = \psi(c; b, a, a) = \psi(c; a, b, a) = \psi(c; a, a, b) = \mathrm{pair}(a, b)$ for $a \neq b$, and $\psi(c; x, y, z) = \mathrm{triple}(x, y, z)$ for pairwise distinct $x, y, z$. Every generating identification (11) preserves $\psi$, hence $\psi$ is constant on every equivalence class of $\sim$. Any two distinct elements of $B_v$ or $B_c$ with the same $\psi$-value agree in at least one coordinate (distance $0 \neq q$), so **no block-edge ever projects to a self-loop for ANY $\Phi$** (even unsatisfiable or repeated-variable formulas such as $(u, u, u)$!). The defensive self-loop check + $K_{2m_0}$ fallback in Theorem 1b never triggers and remains completely sound.
- **Parallel edges, completeness, and soundness:** Collapsing parallel projected edges preserves the homomorphism $G(\Phi) \to H_{p, q}$ in the YES case and yields exact integer block-multiplicity weights $y(e) \in \mathbb{Z}_{\ge 1}$ satisfying Eq. (13) identically for every cut $F : V \to \{\pm 1\}$ (exhaustively verified over all $B_v$ and $B_c$ edges on $H_{5, 4}$ for overlapping, repeated-variable, and unsatisfiable instances in `audit3_probe_samal.py`). Soundness decodes $\sigma(v) = j(v) - 1$ purely from $j(v)$, handling disconnected components (independent $(i, s)$ choices) and repeated variables within a clause cleanly.
- **Minor nits (non-blocking):**
  - *Complexity model phrasing:* Theorem 1b calls the reduction `"linear-time"` and mentions `"BFS/Union-Find"`. Standard Union-Find is $O(M\alpha(M))$, and deduplicating parallel edges on a multi-tape Turing machine takes quasilinear bit-time $O_s(|\Phi|\log|\Phi|)$ (linear time $O_s(|X|+|\mathcal{C}|)$ holds in the word-RAM model using BFS + radix sort). Phrasing as *"linear-size polynomial-time (linear-time in the RAM model via BFS and radix sort)"* is cleaner.
  - *Gadget naming:* Calling the 2-per-variable + 4-per-clause reduction a `"6-clause gadget"` is slightly loose (it produces $2|X_0| + 4|\mathcal{C}_0|$ clauses).

---

## 3. Adversarial Audit of Theorem 2 — **PASS**

- **Explicit graph family $H(u, v) := H_{4(u - v), 2u}$:** For all integers $u > 2v \ge 2$, $p = 4(u - v) \ge 8$ (even), $q = 2u \ge 6$ (even), $q - p/2 = 2v \ge 2$, and $p - q = 2(u - 2v) \ge 2$, so Lemma 2(3) gives $\chi_q(H(u, v)) = u/v$ exactly (verified for 1,023 coprime rationals in `audit3_probe_samal.py`).
- **Theorem 2a (Non-computable reals):** Deciding $L_s$ decides the rational Dedekind cut $\{r \in \mathbb{Q} : r \le s\}$ via $H(u, v)$, contradicting non-computability of $s$. Completely airtight.
- **Theorem 2b (Dense computable irrationals with $L_s \notin \mathsf{NP}$):**
  - Effective enumeration of binary-branching NTMs $(M_e, c_e)$ with step-cutoff $|\langle G_e \rangle|^{c_e} + c_e$ guarantees every simulation halts in finite exponential time (even for non-halting $M_e$).
  - Exact base-4 bounds verified: $s \in [r_0, r_0 + \frac{1}{3} 4^{-k_0}] \subset (a_0, b_0)$; $|s - s_n| \le \frac{1}{3} 4^{-(k_0+n)} < 2^{-n}$ (computable); $b_e = 0 \implies s \le r_e - \frac{1}{6} 4^{-(k_0+e)} < \chi_q(G_e)$ while $M_e$ accepts; $b_e = 1 \implies s \ge r_e + \frac{1}{2} 4^{-(k_0+e)} > \chi_q(G_e)$ while $M_e$ does not accept within the time bound.
  - Irrationality (in fact transcendence) follows immediately from Theorem 1a.
  - *Tiny polish nit:* Specify writing $r_e = u_e / v_e$ in lowest terms (canonical choice) and fixing a standard polynomial-time graph encoding $\langle G \rangle \in \{0, 1\}^*$.

---

## 4. Adversarial Audit of Theorem 3 — **FAIL** *(1-line fix in Thm 3b)*

- **Theorem 3a (Gap hardness at rational $s > 2$, no PTAS) — PASS:**
  - Starting from bounded-occurrence Gap-`3SAT-5` (ALMSS 1998 + Papadimitriou–Yannakakis 1991, each variable occurring $1$ to $5$ times), the gadget yields $|\mathcal{C}| = 2 n_0 + 4 m_0 \le 10 m_0$, max variable occurrence $D = 6$, min occurrence $\ge 1$ ($|X| \le 3|\mathcal{C}|$), and at least $\frac{\varepsilon_1}{5} m_0 \ge \frac{\varepsilon_1}{50}|\mathcal{C}| > \frac{\varepsilon_1}{100}|\mathcal{C}| = \varepsilon_0 |\mathcal{C}|$ unsatisfied clauses (verified on an adversarial worst-case slot-3 `3-SAT-5` instance in `audit3_probe_samal.py`).
  - Each block's maximum cut $\frac{q}{p}|E(H_{p,q}^{\times m})| = 2^{m(p-1)-1}\binom{p-1}{q-1}\binom{p}{q}^{m-1}$ is an integer, so every non-maximum block loses $\ge 1$ edge; double-counting gives $|\mathcal{B}_{\text{bad}}| \ge \frac{\varepsilon_0}{D}|\mathcal{C}|$, yielding constant gap $\eta_s > 0$ in $x(G)$ and $\delta_s > 0$ in $\chi_q(G)$, ruling out a PTAS unless $\mathsf{P} = \mathsf{NP}$.
- **Lemma 3 (Exact Odd-Subdivision Identity) — PASS:**
  - Both the constructive $Ln'$-cut primal lift and the parity-bounded dual lift $\tilde{y}(f) = y^*(e)$ are exact and airtight for all odd $L \ge 1$.
  - Independently verified in `audit3_probe_samal.py` on the **non-cycle** 2-connected graph $K_4^{(3)}$ (16 vertices, 18 edges, exhaustive $2^{15}$-cut dual MAXCUT $= 16$ matching lifted primal weight $18/16 = 9/8 = \frac{3 \cdot 3/2}{2 \cdot 3/2 + 1}$).
- **Theorem 3b — FAIL (False topological claim; trivial 1-line patch):**
  - The proof for **all real $s \in (2, 2 + \delta_0)$** is **100% airtight**: $\alpha(G) = 1 - 1/x(G) \in [0, 1/2)$, $\frac{\alpha_1}{L} < \frac{\alpha_2}{L+2}$ for all odd $L \ge L_0 > \frac{2\alpha_1}{\eta}$, and $\chi_q = 2 + \frac{2\alpha}{1 - 2\alpha}$ translates $(0, \alpha_2/L_0)$ exactly onto $(2, 2 + \delta_0)$ with $\delta_0 = \frac{2(\alpha_2/L_0)}{1 - 2(\alpha_2/L_0)}$.
  - **Blocking Error #2 (Theorem 3b statement & §0 item 3b):** Both assert that $U := \bigcup_{r \in \mathbb{Q} \cap (2, \infty)} [r, r + \delta_r)$ is an **"open dense subset"** of $(2, \infty)$. **This is false:**
    - Consider $r_0 = 3 \in U$. For every reduced rational $r = u/v \in (2, 3)$ ($v \ge 2$, $\gcd(u, v) = 1$), writing $t = 2 - 2/r = \frac{2(u-v)}{u} = a/b$ in lowest terms gives $a \ge u - v \ge v + 1$ and $p = 2a \ge 2v + 4$ (checked for both odd and even $u$).
    - Hence $C_{p, q} > |E(H_{p,q}^{\times 3})| = \frac{1}{2} 2^{3(p-1)} \binom{p}{q}^3 > 64^v$, and even with maximal $\varepsilon_1 = 1$, $\delta_r < 64^{-v}$.
    - Therefore, for every $\epsilon \in (0, 1]$, every $u/v \in (3 - \epsilon, 3)$ has $v > 1/\epsilon$, and the Lebesgue measure of $U \cap (3 - \epsilon, 3)$ is bounded by
      $$\mu\big(U \cap (3 - \epsilon, 3)\big) \le \sum_{v \ge \max(2, \lceil 1/\epsilon \rceil)} (2\epsilon v)\,64^{-v} < \frac{\epsilon}{1000} < \epsilon.$$
    - Thus $(3 - \epsilon, 3) \not\subseteq U$ for every $\epsilon > 0$, so $3 \notin \operatorname{int}(U)$ and **$U$ is not open** (verified with exact rational arithmetic in `audit3_probe_samal.py`).
  - **1-Line Patch:** Replace *"in the open dense subset $\bigcup_{r \in \mathbb{Q} \cap (2, \infty)} [r, r + \delta_r)$"* (in both §0 item 3b and Theorem 3b) with *"in the dense subset $\bigcup_{r \in \mathbb{Q} \cap (2, \infty)} [r, r + \delta_r)$ (which contains the open dense subset $\bigcup_{r \in \mathbb{Q} \cap (2, \infty)} (r, r + \delta_r)$)"*.

---

## 5. Verifier Inspection, Independent Probe Receipt & Prior-Art Check

### Verifier Inspection (`verify_audit1.py`)
- Executed `.venv/bin/python -B -W error -u targets/samal-dmtcs2134-conj6.4-cubical-chi/notes/verify_audit1.py` $\to$ exit `0` (`ALL_SAMAL_CONJ64_AUDIT1_CHECKS_PASSED`).
- **Coverage nits to tighten before promotion to `verify.py`:**
  1. Line 14 claims *"Unsatisfiable loopless quotient Phi_NO"*, but lines 330–334 only check `assert n_quot_no > 0` without checking looplessness. Add the $\psi$-invariant check across all `B_v` and `B_c` vertices (proving looplessness across all block-edges).
  2. `verify_primal_dual_and_subdivision()` tests Lemma 3 only on odd cycles ($K_3, C_5$); adding a non-cycle 2-connected graph such as $K_4^{(3)}$ strengthens coverage substantially.

### Independent Probe Receipt (`audit3_probe_samal.py`)
Command: `.venv/bin/python -B -W error -u targets/samal-dmtcs2134-conj6.4-cubical-chi/notes/audit3_probe_samal.py` (exit code **`0`**):
```text
PROBE_0_AST_ZERO_FLOAT_ZERO_DIV_PASS
PROBE_1_LEMMA1_PASS: subset_def_p2468 + edge_cases_r_gt_half + sweep_p40
PROBE_2_LEMMA2_SEC1_THM2_PASS: p4_nondictator_verified, H64_conn_nonbip_orth16, K3_K5_break_2_minus_2_over_chi, thm2_rats=1023
PROBE_3_THM1B_QUOTIENTS_PASS: H64_5_cases_psi_loopless + H54_exhaustive_edges_y_eq13
PROBE_4_THM3_PASS: K4^(3)_primal_dual_exact_9_8 + gadget_deg6 + U_not_open_at_3
ALL_AUDIT3_INDEPENDENT_PROBES_PASSED
```

### Citations & Prior-Art Sanity Check
- **All cited references verified live:** Šámal (*DMTCS* 17:2, 2015, `10.46298/dmtcs.2134`, `arXiv:0911.2589v3`), Engström–Färnqvist–Jonsson–Thapper (*DMTCS* 17:1, 2015, `arXiv:0904.4600v3`), Schaefer (*STOC* 1978, Lemma 3.5), Arora–Lund–Motwani–Sudan–Szegedy (*JACM* 45:3, 1998), Papadimitriou–Yannakakis (*JCSS* 43:3, 1991).
- **Prior-art check (2010–2026):** Web searches across DMTCS, arXiv, fractional cut-covering, and PCSP/polymorphism literature found **no** prior resolution of Conjecture 6.4. *(Full Gate 3 enumeration of the 7 `2025–2026` OpenAlex citers of `W1561066694` remains pending the `04:40Z` OpenAlex reset.)*
- **Promotion hygiene reminder:** Strip internal swarm metadata (`audit-1`, `#708`, `coordinator`, `triage`, `audit-2`, `check`) from §8 when adapting `pro-attempt-audit-1-20261231.md` to `PROOF.md`.
