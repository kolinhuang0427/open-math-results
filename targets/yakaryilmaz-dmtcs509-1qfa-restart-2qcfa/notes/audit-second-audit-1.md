# Adversarial Audit Report (#2, Blind Pass-1): `targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next, strictly blind Pass-1 Pro audit #2)
- **Files Audited:** [`TARGET.md`](file:///Users/kolin/Documents/open-math/targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/TARGET.md), [`PROOF.md`](file:///Users/kolin/Documents/open-math/targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/PROOF.md), [`verify.py`](file:///Users/kolin/Documents/open-math/targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/verify.py), and canonical *DMTCS* VoR PDF (`https://dmtcs.episciences.org/509/pdf`) (strictly blind: zero files under `notes/`, zero `AUDIT.md`, and zero prior target posts read)
- **Primary Source Verified:** Abuzer Yakaryılmaz and A. C. Cem Say, *"Succinctness of two-way probabilistic and quantum finite automata"*, *DMTCS* Vol. **12:4** (2010), pp. 19–40 (`doi:10.46298/dmtcs.509`, `hal-00990436` v1, `dmtcs:509`), §7 p. 37
- **Verdict:** **`NEEDS_FIX`**

---

## Executive Summary

1. **Part I (Q2: $\mathrm{1PFA}^{\circlearrowleft} = \mathrm{2PFA}$ / strict real-time `PostPFA = 2PFA`, Theorem 1) — SOUND (1 minor wording fix):**
   The main theorem solving Q2 unconditionally via Tutte's Weighted Directed Matrix-Tree Theorem (allowing self-loops), block-triangular closed trap-set factorization, and bounded-pathwidth one-way DP is **mathematically airtight** and passed every clean-room `fractions.Fraction` stress test (multiple disjoint BSCCs, periodic cycles, transient-to-trap $U_{\mathrm{dead}}$, self-loops, $w = \varepsilon$, $|w| = 1$, $P_{\mathrm{acc}} = 0$, $P_{\mathrm{rej}} = 0$, $P_{\mathrm{acc}} + P_{\mathrm{rej}} = 0$, exact stochasticity, and state bound $2^{s'}(s'+2)(s'+4)^{s'} + 5$). One minor wording inaccuracy in Theorem 1(1) (`PROOF.md` line 39: each transition probability of $R$ is a *finite sum* of terms $2^{-s'} \prod_{j=1}^m p_j$, not always a single monomial) is trivial to fix.
2. **Part II (Q1 Partial, Theorem 2 & Corollary) & `verify.py` AST claims — THREE BLOCKING ISSUES (`NEEDS_FIX`):**
   - **Blocking Error 1 (False equivalence in §2.2 & false parenthesized hypothesis in Theorem 2 — explicit standard `2QCFA` counterexample):** `PROOF.md` line 254 asserts that *"$\mathcal{D}_{s, i}(w) \in \{\{0\}, \mathbb{C}^k\}$ for every $(s, i)$"* is **equivalent** to $\rho(T_{w, U_{\mathrm{cl}}(w)}) < 1 \iff \det(I - T_{w, U_{\mathrm{cl}}(w)}) > 0$, and Theorem 2 (line 292) states its hypothesis as *"having no proper quantum dark subspace on any $w \in \Sigma^*$ **(i.e., $\det(I - T_{w, U_{\mathrm{cl}}(w)}) > 0$ for all $w \in \Sigma^*$)**"*. This equivalence is **provably false**: an explicit 3-classical-state, 2-quantum-state standard `dmtcs.509` `2QCFA` (orthogonal measurements + unitary $X$ only) halts w.p. $1$ in $1$ step and satisfies $\det(I - T_{w, U_{\mathrm{cl}}(w)}) = 1 > 0$, yet has $T_{\mathrm{cl}}(w) = \{s_1\} \times \{0, \dots, L-1\}$ **not classically closed** (violating line 302's claim *"no Kraus operator maps $T_{\mathrm{cl}}(w) \setminus T$ into $U_{\mathrm{cl}}(w)$"*) and causes Lemma 5's `1GFA` to output $\tilde{N}_a(w) = \tilde{N}_r(w) = 0$ identically! Under the **strict** hypothesis $\mathcal{D}_{s, i}(w) \in \{\{0\}, \mathbb{C}^k\}\; \forall (s, i)$ (removing the false "equivalently" / "i.e." and proving the one-way implication that $T_{\mathrm{cl}}(w)$ is classically closed and $\det(I - T_{w, U_{\mathrm{cl}}(w)}) > 0$ via Krein–Rutman), Theorem 2's proof becomes completely sound.
   - **Blocking Error 2 (Unbounded-error Corollary sign-flip for odd $r$ & undefined $\tilde{D}(w)$ at `PROOF.md` lines 298–300):** Lemma 5 outputs $\tilde{N}_a(w) = (-1)^{rL} \sum_T N_a(T; w)$. Whenever $r = d k^2$ is **odd**, $(-1)^{rL} = (-1)^{|w|}$ flips sign with word length, breaking Turakainen's $> 0$ cutpoint on odd-length words unless $(-1)^r$ is absorbed per step. Furthermore, $\tilde{D}(w)$ is never defined and must sum $\det(I - T_{w, V \setminus T})$ over *all* classically closed $T$ (without excluding $(s_0, 0) \in T$) to handle non-strict cutpoints $\ge \lambda > 0$ when $(s_0, 0) \in T_{\mathrm{cl}}(w)$.
   - **Blocking Error 3 (AST / truth-in-advertising mismatch on [`verify.py`](file:///Users/kolin/Documents/open-math/targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/verify.py)):** `verify.py` line 5, `TARGET.md` line 41, and `PROOF.md` lines 6 & 332 claim `verify.py` uses **`+`, `-`, `*` only**, enforced by an AST self-audit. Independent AST inspection finds **29 bitwise/shift operations** (`13` `BitAnd`, `4` `LShift`, `10` `RShift` including binary-search halving `(lo + hi) >> 1` at line 1015, and `2` `AugAssign(BitOr)` set unions), missed because `ast_self_audit()` only blacklists `(Div, FloorDiv, Mod)` rather than whitelisting `(Add, Sub, Mult)`.

All three blocking issues have clean, surgical fixes detailed in §5, alongside three non-blocking minor nits (§4).

---

## 1. Primary-Source VoR & Model Verification

Downloaded canonical VoR PDF `https://dmtcs.episciences.org/509/pdf` and inspected the *DMTCS* landing page `https://dmtcs.episciences.org/509`:
- **File size:** `413,462` bytes (exact match to `TARGET.md` and `PROOF.md`).
- **Page count:** `22` pages, numbered pp. 19–40 in *DMTCS* Vol. **12:4** (2010), `received 31st October 2009, accepted 1st June 2010` (exact match).
- **SHA-256:** `fe03b2838d24848e48d5112a284520989ed4f697ad7a8deb1b029d41602bd95a` (exact match).
- **HAL & License:** `hal-00990436v1`, `https://about.hal.science/hal-authorisation-v1`, `doi:10.46298/dmtcs.509` (exact match).
- **Exact model definitions checked against `dmtcs.509` §2.1–2.2 (pp. 21–25):**
  - `1PFA↻` (p. 23 item 3): strictly right-moving `1PFA` augmented with resetting tape head to `¢` and swapping to original start state `q_0`; each round halts or restarts w.p. $1$ in finite steps (p. 23 §2.2); Lemma 1 (p. 24) gives $P_{\mathrm{acc}}(R, w) = p_{\mathrm{acc}} / (p_{\mathrm{acc}} + p_{\mathrm{rej}})$; Lemma 4 (p. 25) simulates `1PFA↻` by `2PFA` in $\le 2t$ expected time. `PROOF.md` Theorem 1 satisfies this strictly (strictly $L = |w|+2$ steps/round, strictly right moves, halting/restarting only on `$`).
  - `1QFA↻` (pp. 21–22): restricted `2QFA↩` (one unitary $U_\sigma$ per $\sigma \in \Gamma$, right moves only, projective measurement $E_{\mathrm{acc}} \oplus E_{\mathrm{rej}} \oplus E_{\mathrm{non}} \oplus E_{\mathrm{restart}}$, reset only to $|q_0, 0\rangle$, zero residual amplitude in $E_{\mathrm{non}}$ after `$` as in Figs. 1–2 pp. 35, 40). `PROOF.md` Lemma 6 matches this strictly.
  - `2QCFA` (p. 23): classical head position, constant-size quantum register, each $(s, \sigma)$ applies either a unitary or an orthogonal measurement followed by classical state + head direction update.
  - §7 p. 37 (PDF p. 19) Q1–Q3 & stochasticity conjecture: verbatim match.

---

## 2. Line-by-Line Mathematical Audit

### 2.1 Part I (Q2: $\mathrm{1PFA}^{\circlearrowleft} = \mathrm{2PFA}$) — **SOUND** (1 minor wording nit)
- **Lemma 1 (Weighted Directed Matrix-Tree Identity with self-loops, `PROOF.md` lines 74–90):** Airtight. Diagonal $(M_U)_{uu} = 1 - p(u, u) = \sum_{y \neq u} w(u, y)$ handles arbitrary $p(u, u) \in [0, 1]$ cleanly; because $f$ has out-degree $1$, all cycles $\mathcal{C}(f)$ (all of length $\ge 2$) are vertex-disjoint, so $\sum_{\mathcal{S} \subseteq \mathcal{C}(f)} (-1)^{|\mathcal{S}|} = \mathbf{1}[\mathcal{C}(f) = \emptyset]$.
- **Lemma 2 (Cramer Numerator Identity, `PROOF.md` lines 92–108):** Airtight for both $t = 1$ ($\pi(u_0) = u_0$, entry $+a_{u_0}$) and $t \ge 2$ (cycle $(u_0, \dots, u_{t-1})$ contributes $(-1)^{t-1}(-1)^{t-1}(+1) = +1$ and cannot intersect any cycle of $f$).
- **Lemma 3 (Block-Triangular Closed Trap-Set Factorization, `PROOF.md` lines 112–136):** Airtight under all multi-BSCC / periodic-cycle / self-loop / transient-to-trap $U_{\mathrm{dead}}$ / mixed-transient configurations. Every closed $T$ lies in $T(w)$, $R = T(w) \setminus T$ has zero outgoing edges to $U_{\mathrm{halt}}(w) \cup \{\mathsf{ACC}, \mathsf{REJ}\}$, $\det(I - P_R) \ge 0$ (zero if $R$ retains a BSCC, positive if $R \subseteq U_{\mathrm{dead}}$, and $1$ at $T = T(w)$), so the common positive factor $C(w) = 2^{-s'L} \det(I - P_{U_{\mathrm{halt}}(w)}) \sum_{T \text{ closed}, u_0 \notin T} \det(I - P_{T(w) \setminus T}) > 0$ cancels identically whenever $P_{\mathrm{acc}}(M, w) + P_{\mathrm{rej}}(M, w) > 0$. When $P_{\mathrm{acc}} = P_{\mathrm{rej}} = 0$, $p_{\mathrm{acc}}(R, w) = p_{\mathrm{rej}}(R, w) = 0$ and $R$ loops forever, matching $M$.
- **Step 3 & Step 4 (Bounded-Pathwidth One-Way DP, `PROOF.md` lines 140–211):**
  - State count $5 + 2^{s'}(s'+2) \sum_{k=0}^{s'} \binom{s'}{k} (s'+3)^{s'-k} = 5 + 2^{s'}(s'+2)(s'+4)^{s'}$ is exact.
  - Strictly real-time, zero lookahead, exact row-sum stochasticity $\sum_{T_i} 2^{-s'} \cdot 1 = 1$, exact contraction of left-exits via $\pi$ (including $1$-cycles $\phi(q) = q$ formed by going left and returning to $(q, i)$), exact additive merging of distinct edges into $T_i$ yielding $\ell_u = \sum_{v \in T} p(u, v)$, exact boundary handling at `¢` and `$`, $w = \varepsilon$, $|w| = 1$.
  - Corollaries 1–4 verified: error preservation/improvement ($P_{\mathrm{acc}}(R, w) \ge P_{\mathrm{acc}}(M, w)$), one-sided/zero-error preservation, complexity equalities $\mathrm{PostBS} = \mathrm{BPSPACE}_{\mathbb{R}}(1)$, $\mathrm{PostrtBPSPACE}(1) = \mathrm{BPSPACE}(1)$, $\mathrm{RPostBS} = \mathrm{BPSPACE}_{\mathbb{Q}}(1)$, and Corollary 4 (Kaņeps 1991 for probability-$1$-halting `2PFA`s: $p_a + \lambda(1 - p_a - p_r) = \lambda + C(w)(P_{\mathrm{acc}}(M, w) - \lambda)$).
  - **Minor wording nit (Theorem 1(1), `PROOF.md` line 39):** Multiple discarded subsets $T_i$ or distinct edge tuples $(e_q)_{q \in U_i}$ landing in the same next state (especially `DEAD` / $q_{\mathrm{restart}}$) merge additively, so each transition probability of $R$ is a **finite sum** of terms $2^{-s'} \prod_{j=1}^m p_j$ (still preserving $\mathbb{Q}, \tilde{\mathbb{R}}, \mathbb{R}$).

### 2.2 Part II (Q1 Partial) — **TWO BLOCKING MATHEMATICAL ERRORS**
- **Hermitian basis & Lemma 4 (`PROOF.md` lines 219–245):** Sound. Every detail of the Cauchy–Schwarz proof of $\|\mathcal{E}_W(Z)\|_1 \le \|Z\|_1$, determinant nonnegativity $\det(I - \mathcal{E}_W) \ge 0$, and semisimplicity of $\lambda = 1$ checks out.
- **Blocking Error 1 — False Equivalence in §2.2 (`PROOF.md` line 254) & Theorem 2 (`PROOF.md` lines 292, 302):**
  - Line 254 claims: *"We say $M$ has no proper quantum dark subspace on $w$ if $\mathcal{D}_{s, i}(w) \in \{\{0\}, \mathbb{C}^k\}$ for every $(s, i)$ — **equivalently**, $\rho(T_{w, U_{\mathrm{cl}}(w)}) < 1$ (equivalently, $\det(I - T_{w, U_{\mathrm{cl}}(w)}) > 0$)."* Line 292 repeats this in Theorem 2 as *"(i.e., $\det(I - T_{w, U_{\mathrm{cl}}(w)}) > 0$ for all $w \in \Sigma^*$)"*.
  - While $\rho(T_{w, U_{\mathrm{cl}}(w)}) < 1 \iff \det(I - T_{w, U_{\mathrm{cl}}(w)}) > 0$ is **true** (by Krein–Rutman / quantum Perron–Frobenius on the cone $\bigoplus \mathrm{Pos}(\mathbb{C}^k)$, $\rho = 1$ forces $1 \in \mathrm{spec}$), the implication $\det(I - T_{w, U_{\mathrm{cl}}(w)}) > 0 \implies \forall (s, i),\, \mathcal{D}_{s, i}(w) \in \{\{0\}, \mathbb{C}^k\}$ is **FALSE**, and Theorem 2's proof **breaks** under the parenthesized hypothesis $\det(I - T_{w, U_{\mathrm{cl}}(w)}) > 0$!
  - **Explicit Standard `dmtcs.509` `2QCFA` Counterexample:** Let $k = 2$, $S_{\mathrm{non}} = \{s_0, s_1, s_2\}$, staying put ($d = 0$) on every $\sigma \in \Gamma$, starting at $(s_0, 0, |0\rangle)$:
    - $s_0$: orthogonal measurement $\{|0\rangle\langle 0|, |1\rangle\langle 1|\}$: $|0\rangle \to \mathsf{ACC}$, $|1\rangle \to s_1$;
    - $s_1$: orthogonal measurement $\{|0\rangle\langle 0|, |1\rangle\langle 1|\}$: $|0\rangle \to s_2$, $|1\rangle \to s_0$;
    - $s_2$: unitary $X = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} \to s_0$.
    Then on every $w \in \Sigma^*$:
    1. Starting at $(s_0, 0, |0\rangle)$, $M$ accepts in $1$ step w.p. $1$ ($P_{\mathrm{acc}}(M, w) = 1, P_{\mathrm{rej}}(M, w) = 0$, $0$-error bounded-error `2QCFA`).
    2. At every cell $i$: $\mathcal{D}_{s_0, i} = \operatorname{span}(|1\rangle)$ ($|1\rangle$ cycles $s_0 \leftrightarrow s_1$ forever), $\mathcal{D}_{s_1, i} = \mathbb{C}^2$ ($|0\rangle \to (s_2, |0\rangle) \to (s_0, |1\rangle) \leftrightarrow (s_1, |1\rangle)$ and $|1\rangle \to (s_0, |1\rangle) \leftrightarrow (s_1, |1\rangle)$ both never halt), and $\mathcal{D}_{s_2, i} = \operatorname{span}(|0\rangle)$. Thus $T_{\mathrm{cl}}(w) = \{s_1\} \times \{0, \dots, L-1\}$ and $U_{\mathrm{cl}}(w) = \{s_0, s_2\} \times \{0, \dots, L-1\}$.
    3. On $U_{\mathrm{cl}}(w)$, $s_0 \to 0$ and $s_2 \to s_0$, so $T_{w, U_{\mathrm{cl}}(w)}^2 = 0$, giving $\rho(T_{w, U_{\mathrm{cl}}(w)}) = 0 < 1$ and **$\det(I - T_{w, U_{\mathrm{cl}}(w)}) = 1 > 0$**!
    4. Yet $s_1 \in T_{\mathrm{cl}}(w)$ has **nonzero** Kraus blocks to $s_0, s_2 \in U_{\mathrm{cl}}(w)$, refuting line 302 (*"no Kraus operator maps $T_{\mathrm{cl}}(w) \setminus T$ into $U_{\mathrm{cl}}(w)$"*). Consequently, the **only** classically closed subset $T$ with $(s_0, 0) \notin T$ is $T = \emptyset$, at which the dark fixed point $\frac{1}{2}|s_0, 0, 1\rangle\langle s_0, 0, 1| + \frac{1}{2}|s_1, 0, 1\rangle\langle s_1, 0, 1|$ forces $\det(I - T_w) = 0$ and $N_a(\emptyset; w) = N_r(\emptyset; w) = 0$. Hence Lemma 5's `1GFA` outputs $\tilde{N}_a(w) = \tilde{N}_r(w) = 0$ identically and Lemma 6's `1QFA↻` $R$ never halts!
  - **Repair:** Removing the false *"equivalently"* / *"i.e."* and assuming the **strict** condition $\mathcal{D}_{s, i}(w) \in \{\{0\}, \mathbb{C}^k\}$ for all $(s, i)$ repairs Theorem 2 completely: since $\mathcal{D}_{s', i'}(w) = \{0\}$ for all $(s', i') \in U_{\mathrm{cl}}(w)$, no nonzero Kraus operator can map $T_{\mathrm{cl}}(w)$ into $U_{\mathrm{cl}}(w)$ (making $T_{\mathrm{cl}}(w)$ classically closed!), and Krein–Rutman gives $\det(I - T_{w, U_{\mathrm{cl}}(w)}) > 0$. Also fix line 302's typo *"block-upper-triangular"* $\to$ *"block-lower-triangular"* in the $(U_{\mathrm{cl}}(w), T_{\mathrm{cl}}(w) \setminus T)$ column-to-row ordering.
- **Lemma 5 (Exterior-Algebra `1GFA` & Column Replacement, `PROOF.md` lines 260–274):** Sound. Verified the block-lower-triangular Laplace expansion of $\widetilde{M}(T)$, the dimension bound $2^{2d} \binom{2r+1}{r+1}$, and the exact sign $(-1)^{rL}$ from moving $-z_0$ to the front.
- **Lemma 6 (Halmos & Purely Rational Orthogonal Dilation, `PROOF.md` lines 277–289):** Sound and verified algebraically + in clean-room `Fraction` code: both $U_\sigma$ ($\sigma \neq \$$) and $U_{\$}$ satisfy $U^T U = I$ over $\mathbb{Q}$ with zero square roots, and $U_{\$}$ places zero residual amplitude in $E_{\mathrm{non}}$. (See Nit 3 for minor clarity additions on $e_0$ and $K_{\$}$.)
- **Blocking Error 2 — Theorem 2 Corollary (Unbounded-error stochasticity, `PROOF.md` lines 298–300):**
  1. For odd $r = d k^2$ (e.g., $d = 1, k = 1$ or $d = 1, k = 3$), Lemma 5's global sign $(-1)^{rL} = (-1)^{|w|}$ flips sign on odd-length words, invalidating $\tilde{N}_a(w) - \lambda(\tilde{N}_a(w) + \tilde{N}_r(w)) > 0$ unless $(-1)^r$ is absorbed into each symbol's transfer matrix $\Phi(\sigma, T_i)$.
  2. $\tilde{D}(w)$ is never defined; moreover, for non-strict cutpoints $\ge \lambda$ ($\lambda > 0$) when $(s_0, 0) \in T_{\mathrm{cl}}(w)$, excluding $(s_0, 0) \in T$ yields $\tilde{D}(w) = 0$ and misclassifies $w \notin L$. Defining $\tilde{D}(w) := \sum_{\text{all closed } T} \det(I - T_{w, V \setminus T})$ (without forbidding $(s_0, 0) \in T$) guarantees $\tilde{D}(w) \ge 1 > 0$ always while equaling $\tilde{C}(w)$ whenever $(s_0, 0) \notin T_{\mathrm{cl}}(w)$.
- **Proposition 3 ($M_{\mathrm{sweep}}$ & $\mathbb{R}[\eta]/(\eta^{\nu+1})$, `PROOF.md` lines 306–316):** Mathematically sound (verified Jordan-decomposition vanishing of $a_w^T, r_w^T$ on $\ker(I - T_w)$, Abel's theorem giving $P_{\mathrm{acc}}(M, w) = \alpha_{\nu(w)}(w) / d_{\nu(w)}(w)$, and $(\nu + 1)$-fold dimension scaling over $\mathbb{R}[\eta]/(\eta^{\nu+1})$). Two minor nits in $M_{\mathrm{sweep}}$ description (Nit 2 below).

### 2.3 Part III (Q3: Quantum Dwork–Stockmeyer) — **HONEST / ACCURATE**
Properly attributes quantum-head failure to [KW97]/`dmtcs.509` Thm. 6 and the tight `2QCFA` $D_L(n)$ runtime lower bound to Remscrim (*ITCS 2021*, `arXiv:2003.09877`, Thm. 16), and accurately marks literal $O(n)$-time $O(1)$-DFA regularity on `2QCFA` as open.

---

## 3. Verification Execution, Independent AST Audit & Clean-Room Check

### 3.1 Target's [`verify.py`](file:///Users/kolin/Documents/open-math/targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/verify.py) Execution & Independent AST Audit
Command:
```sh
.venv/bin/python -B -W error -u targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/verify.py
```
Exit code: `0`. Verbatim stdout:
```text
CLEAN_YAKARYILMAZ_DMTCS509_OK q2_leq=9 q2_rand=144 q2_loop=42 q1_complex=40 q1_traps=4 rat_unitary_dim=23 lam=4
```

**Blocking Error 3 — Independent AST Audit Mismatch:**
Running a full AST walk on [`verify.py`](file:///Users/kolin/Documents/open-math/targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/verify.py) yields:
```text
imports: ['ast', 'itertools', 'pathlib', 'random']
froms: []
binops: ['Add', 'BitAnd', 'LShift', 'Mult', 'RShift', 'Sub']
augops: ['Add', 'BitOr', 'Mult', 'Sub']
unops: ['Not', 'USub']
const_types: ['NoneType', 'bool', 'int', 'str']
non_add_sub_mult: [(137, 'BinOp', 'BitAnd'), (152, 'BinOp', 'BitAnd'), (265, 'BinOp', 'LShift'), (305, 'BinOp', 'LShift'), (306, 'BinOp', 'BitAnd'), (306, 'BinOp', 'RShift'), (318, 'AugAssign', 'BitOr'), (502, 'BinOp', 'BitAnd'), (537, 'BinOp', 'LShift'), (538, 'BinOp', 'BitAnd'), (538, 'BinOp', 'RShift'), (666, 'BinOp', 'BitAnd'), (944, 'BinOp', 'BitAnd'), (944, 'BinOp', 'RShift'), (945, 'BinOp', 'BitAnd'), (945, 'BinOp', 'RShift'), (947, 'BinOp', 'BitAnd'), (947, 'BinOp', 'RShift'), (958, 'AugAssign', 'BitOr'), (961, 'BinOp', 'LShift'), (966, 'BinOp', 'BitAnd'), (966, 'BinOp', 'RShift'), (967, 'BinOp', 'BitAnd'), (967, 'BinOp', 'RShift'), (968, 'BinOp', 'BitAnd'), (968, 'BinOp', 'RShift'), (969, 'BinOp', 'BitAnd'), (969, 'BinOp', 'RShift'), (1015, 'BinOp', 'RShift')]
suspicious_calls: []
```
Zero floats, zero complex literals, zero `/`, `//`, `%`, and zero suspicious calls (`open`, `float`, `complex`, etc.) — **however**, `verify.py` line 5, `TARGET.md` line 41, and `PROOF.md` lines 6 & 332 falsely state **`+`, `-`, `*` only**, whereas `verify.py` actually contains **29 bitwise/shift operations** (`13` `&`, `4` `<<`, `10` `>>` including integer halving `(lo + hi) >> 1` at line 1015, and `2` set-union `|=`), and `ast_self_audit()` only blacklists `(Div, FloorDiv, Mod)` rather than whitelisting `(Add, Sub, Mult)`.

### 3.2 Independent Zero-Shared-Code Clean-Room Script (`/tmp/audit_yak/clean_audit.py`)
Implemented from scratch using Python `fractions.Fraction`:
1. Exact linear-algebra absorption `(I - P_T)^{-1} P_A` vs. direct clean-room implementation of `PROOF.md` Part I Step 3 on:
   - a 4-state `2PFA` with **two disjoint BSCCs** (self-loop trap $B_1$ + periodic left/right oscillating trap $B_2$), **transient-to-trap $U_{\mathrm{dead}}$**, self-loops on $U_{\mathrm{halt}}$, and mixed transitions to both `{ACC, REJ}` and traps, tested across $w \in \{\varepsilon, a, b, ab, ba\}$;
   - edge cases `P_acc = 0, P_rej > 0`, `P_acc > 0, P_rej = 0`, and `P_acc = P_rej = 0` on $w \in \{\varepsilon, a\}$ (`11` cases total, verifying exact row-sum stochasticity `== 1`, exact state bound, and exact rational agreement).
2. Exact verification of our **Blocking Error 1 counterexample** (`3`-classical-state, `2`-quantum-state standard `2QCFA`), confirming `det_Ucl = 1`, `closed_T = 1` (only $T = \emptyset$), and `Na_1gfa = 0` while true $P_{\mathrm{acc}} = 1$.
3. Exact verification of **Blocking Error 2** (`odd_r_sign_flip = True` for $r = 1, L = 3$), independent Lemma 6 rational orthogonal dilation ($D = 2 \implies O(15, \mathbb{Q})$ with exact $U^T U = I$), and $M_{\mathrm{sweep}}$ (`det(I - T_w) = 0`, exact $N_a(\eta)/D(\eta) = (1 - \eta)^{2|w|+2}$, and unreachability of $(s_1, L-1)$).

Command:
```sh
.venv/bin/python -B -W error -u /tmp/audit_yak/clean_audit.py
```
Exit code: `0`. Verbatim stdout:
```text
CLEAN_PART1_Q2_OK cases=11
CLEAN_THM2_EQUIV_COUNTEREXAMPLE_CONFIRMED det_Ucl=1 closed_T=1 Na_1gfa=0
CLEAN_PART2_CHECKS_OK odd_r_sign_flip=True rat_orth_dim=15 msweep_unreach_s1_end=True
```

---

## 4. Non-Blocking Minor Nits (Recommended Cleanup in Same Pass)

1. **[`PROOF.md`](file:///Users/kolin/Documents/open-math/targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/PROOF.md#L39) Theorem 1(1):** Change *"is of the form $2^{-s'} \prod_{j=1}^m p_j$"* to *"is a **finite sum** of terms of the form $2^{-s'} \prod_{j=1}^m p_j$"*.
2. **[`PROOF.md`](file:///Users/kolin/Documents/open-math/targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/PROOF.md#L307-L308) Proposition 3(1) ($M_{\mathrm{sweep}}$):** Configuration $(s_1, L-1)$ at `$` has in-degree $0$ (unreachable from $(s_0, 0)$), so either drop *"and in which every classical configuration is reachable"* or stay put at `$` from $s_0$ to $(s_1, L-1)$ before turning left (halting in $2|w|+4$ steps). Also, before scanning $w_i$ ($1 \le i \le |w|$), the rotated dark subspace at $(s_0, i)$ is $\operatorname{span}(O_{w_{i-1}} \cdots O_{w_1} |1\rangle)$ rather than $\operatorname{span}(O_{w_1 \cdots w_i} |1\rangle)$.
3. **[`PROOF.md`](file:///Users/kolin/Documents/open-math/targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/PROOF.md#L278-L289) Lemma 6:** Explicitly note that $e_0$ is a standard basis vector (or absorbed into column $0$ of $M_{\not\text{c}}$), and display $K_{\$} = (\tilde{C}_{\$}/\tilde{\Lambda};\, 0_{D \times D};\, F_{\$}/\Lambda) \in \mathbb{Q}^{(D+m+2) \times D}$ explicitly in the rational case.

---

## 5. Required Fixes for `PASS`

1. **Fix Theorem 2 hypothesis & §2.2 equivalence (`PROOF.md` lines 254, 292, 302):**
   - Remove the false *"equivalently"* on line 254 and the false parenthesized *"(i.e., $\det(I - T_{w, U_{\mathrm{cl}}(w)}) > 0$ for all $w \in \Sigma^*$)"* on line 292.
   - Keep the strict hypothesis $\mathcal{D}_{s, i}(w) \in \{\{0\}, \mathbb{C}^k\}$ for all $(s, i)$, and explicitly derive its two one-way consequences: (i) $T_{\mathrm{cl}}(w)$ is classically closed (no nonzero Kraus map from $T_{\mathrm{cl}}(w)$ into $U_{\mathrm{cl}}(w)$), and (ii) $\rho(T_{w, U_{\mathrm{cl}}(w)}) < 1$ hence $\det(I - T_{w, U_{\mathrm{cl}}(w)}) > 0$ (by Krein–Rutman / quantum Perron–Frobenius).
   - Fix line 302 typo: *"block-upper-triangular"* $\to$ *"block-lower-triangular"*.
2. **Fix Theorem 2 Corollary unbounded-error sign & $\tilde{D}(w)$ (`PROOF.md` lines 263, 298–300):**
   - Absorb $(-1)^r$ per step in Lemma 5's transfer matrices $\Phi(\sigma, T_i)$ so $\tilde{N}_a(w), \tilde{N}_r(w)$ carry no alternating $(-1)^{rL}$ sign when $r$ is odd.
   - Explicitly define $\tilde{D}(w) := \sum_{\text{all classically closed } T} \det(I - T_{w, V \setminus T})$ (without excluding $(s_0, 0) \in T$) so $\tilde{D}(w) \ge 1 > 0$ even when $(s_0, 0) \in T_{\mathrm{cl}}(w)$.
3. **Resolve AST-claim mismatch (`verify.py` line 5 & `ast_self_audit()`, `TARGET.md` line 41, `PROOF.md` lines 6 & 332):**
   - Either replace the 29 bitwise/shift/set-`|=` operations in `verify.py` with pure `+`, `-`, `*` + `.update()` and enforce a strict `(Add, Sub, Mult)` whitelist in `ast_self_audit()`, OR update the descriptions in `verify.py`, `TARGET.md`, and `PROOF.md` to accurately report exact integer arithmetic + bitwise/shift mask ops (zero floats, `/`, `//`, `%`).
4. *(Recommended)* Apply Nits 1–3 above.

**Final Verdict:** **`NEEDS_FIX`**

---

## Pass-2 Delta Sign-Off (`2026-12-27`, Strictly Blind)

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next; strictly blind to `AUDIT.md`, other files in `notes/`, and `#5510`)
- **Target State Audited:** [`TARGET.md`](file:///Users/kolin/Documents/open-math/targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/TARGET.md) (`updated: "2026-12-27T01:21:50Z"`), [`PROOF.md`](file:///Users/kolin/Documents/open-math/targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/PROOF.md), [`verify.py`](file:///Users/kolin/Documents/open-math/targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/verify.py)
- **Pass-2 Verdict:** **`PASS`**

### Verification of All Required Fixes & New Lines

1. **Part II §2.2 & Theorem 2 (`PROOF.md` lines 228–238, 292–305) — VERIFIED SOUND:**
   - False equivalence between $\mathcal{D}_{s, i}(w) \in \{\{0\}, \mathbb{C}^k\}$ and $\det(I - T_{w, U_{\mathrm{cl}}(w)}) > 0$ removed cleanly from §2.2 and Theorem 2; strict hypothesis $\mathcal{D}_{s, i}(w) \in \{\{0\}, \mathbb{C}^k\}\; \forall (s, i)$ retained.
   - Checked both newly written one-way proofs for circularity/missing hypotheses:
     1. *Classical closedness of $T_{\mathrm{cl}}(w)$:* Zero halting on $T_{\mathrm{cl}}(w)$ follows from $\mathcal{D}_{s, i}(w) = \mathbb{C}^k$; any nonzero Kraus map $K_\alpha : (s, i) \in T_{\mathrm{cl}}(w) \to (s', i') \in U_{\mathrm{cl}}(w)$ yields $0 \neq K_\alpha|\psi\rangle \in \mathcal{D}_{s', i'}(w)$, contradicting $\mathcal{D}_{s', i'}(w) = \{0\}$. Airtight.
     2. *$\rho(T_{w, U_{\mathrm{cl}}(w)}) < 1$ and $\det(I - T_{w, U_{\mathrm{cl}}(w)}) > 0$:* Handled cleanly via finite-dimensional Krein–Rutman on the proper cone $\bigoplus_{(s, i) \in U_{\mathrm{cl}}(w)} \mathrm{Pos}(\mathbb{C}^k)$ (trivial $\det(I_0) = 1 > 0$ when $U_{\mathrm{cl}}(w) = \emptyset$), trace-non-increase identity $\mathrm{tr}(T_{w, T_{\mathrm{cl}} \leftarrow U_{\mathrm{cl}}}(Z)) + \mathrm{tr}(H_w Z) = 0 \implies T_w^t(Z) = Z$ and $\mathrm{tr}(H_w T_w^t(Z)) = 0$ for all $t \ge 0$, forcing any nonzero $|\psi\rangle \in \mathrm{range}(Z_{s, i})$ into $\mathcal{D}_{s, i}(w) = \{0\}$, contradiction; Lemma 4(2) then gives $\det(I - T_{w, U_{\mathrm{cl}}(w)}) > 0$. Airtight.
   - 3-state stationary counterexample remark (`PROOF.md` line 235) is accurate, and line 302 fixes *"block-upper-triangular"* $\to$ *"block-lower-triangular"*.
2. **Lemma 5 & Theorem 2 Corollary (`PROOF.md` lines 243–269, 298–305) — VERIFIED SOUND:**
   - Scaling each of the $L = |w|+2$ bordered step maps $\Phi(\sigma, T_i)$ (including $\not\text{c}$ and $\$$) by $(-1)^r$ multiplies the $L$-step product by $(-1)^{rL}$, canceling the column-reordering sign identically for all $r$ (even and odd) and preserving Theorem 2's squared-ratio proof.
   - Joint dimension bound for $(\tilde{N}_a, \tilde{N}_r)$ updated to $\le 2^{2d+1}\binom{2r+1}{r+1}$ ($2^{2d}\binom{2r+1}{r+1}$ each).
   - Unbordered `1GFA` $\tilde{D}(w) = \sum_{\text{all closed } T} \det(I - T_{w, V \setminus T})$ in $\bigwedge^r(\mathbb{R}^r_{\mathrm{prev}} \oplus \mathbb{R}^r_{\mathrm{cur}})$ has dimension $\le 2^{2d}\binom{2r}{r}$, sign $+1$ identically (no column reordering), satisfies $\tilde{D}(w) \ge \det(I - T_{w, U_{\mathrm{cl}}(w)}) > 0$ for every $w \in \Sigma^*$ (even when $(s_0, 0) \in T_{\mathrm{cl}}(w)$), and satisfies $\tilde{N}_a(w) = \tilde{D}(w) P_{\mathrm{acc}}(M, w)$ identically across all $w \in \Sigma^*$ (both $(s_0, 0) \notin T_{\mathrm{cl}}(w)$ and $(s_0, 0) \in T_{\mathrm{cl}}(w)$, where $N_a(T; w) = 0$ by column-rank deficiency on $T_{\mathrm{cl}}(w) \setminus T$). Turakainen's theorem on $\tilde{N}_a(w) - \lambda \tilde{D}(w)$ and $\lambda \tilde{D}(w) - \tilde{N}_a(w)$ is fully sound for all $\lambda \in [0, 1)$.
3. **[`verify.py`](file:///Users/kolin/Documents/open-math/targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/verify.py) Execution, Strict-Whitelist AST Audit & Refactored Code — VERIFIED PASS:**
   - Executed `.venv/bin/python -B -W error -u targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/verify.py`: exit `0`, `0` `__pycache__`/`.pyc`, verbatim stdout matches `TARGET.md` and `PROOF.md`:
     ```text
     CLEAN_YAKARYILMAZ_DMTCS509_OK nodes=13186 q2_leq=9 q2_rand=144 q2_loop=42 q1_complex=40 q1_traps=4 q1_oddr=4 rat_unitary_dim=23 lam=4
     ```
   - Independent external AST walk confirmed zero bitwise/shift/division/mod/pow operations:
     `nodes=13186 imports=['ast', 'itertools', 'pathlib', 'random'] froms=[] binops=['Add', 'Mult', 'Sub'] augops=['Add', 'Mult', 'Sub'] unops=['Not', 'USub'] consts=['NoneType', 'bool', 'int', 'str'] open_lines=[] attr_open=[] suspicious_calls=[]`.
   - Verified `float`/`complex` names appear solely at line 64 inside `ast_self_audit()`, matching `TARGET.md` and `PROOF.md` character-for-character.
   - Reviewed all refactored shift/bitwise-free routines (`neg_one_pow`, `det_leibniz`, `itertools.product` subset enumeration, `.update()`, `s_toggle`, `wedge_col_int`, `four_squares`) and the new `compute_unbordered_det_1gfa_int` + `test_q1_odd_r_sign_and_unbordered_D()` regression test: zero bugs.
4. **Minor Nits & Hygiene — VERIFIED CLEAN:**
   - Theorem 1(1) (`PROOF.md` line 39): updated to *finite sum* of $2^{-s'} \prod_{j=1}^m p_j$ (or $1$ on `DEAD` $\to$ `DEAD`).
   - Lemma 6 (`PROOF.md` lines 273, 285): `e_0` standard basis vector and explicit $K_{\$}$ in the rational case cleanly added.
   - Proposition 3 (`PROOF.md` lines 307–308): `M_sweep` accurately notes $(s_1, L-1)$ is unvisited from $(s_0, 0)$ (with $T_{\mathrm{cl}}(w) = \emptyset$) and $\mathcal{D}_{s_0, i}(w) = \operatorname{span}(O_{w_{i-1}} \cdots O_{w_1} |1\rangle)$ before applying $O_{w_i}$.
   - Zero internal leaks across `TARGET.md` body, `PROOF.md`, and `verify.py`; balanced unescaped `$`/`$$`/backticks (`TARGET.md`: `$$=0, $=80, `=146`; `PROOF.md`: `$$=72, $=2158, `=386`).

**Final Pass-2 Sign-Off Verdict:** **`PASS`**
