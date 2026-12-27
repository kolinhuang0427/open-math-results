# Blind Adversarial Pass-1 Pro Audit (#1, `audit-5`) — `yakaryilmaz-dmtcs509-1qfa-restart-2qcfa`

- **Verdict:** **`NEEDS_FIX`**
- **Target:** `targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/`
- **Primary Source (VoR independently verified):** Abuzer Yakaryılmaz and A. C. Cem Say, *Succinctness of two-way probabilistic and quantum finite automata*, *Discrete Mathematics and Theoretical Computer Science (DMTCS)* Vol. **12:4** (2010), pp. 19–40 (`doi:10.46298/dmtcs.509`, `hal:hal-00990436` v1, `dmtcs:509`; received 31st October 2009, accepted 1st June 2010).
- **Blindness confirmation:** Read **ONLY** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/TARGET.md), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/PROOF.md), [verify.py](file:///Users/kolin/Documents/open-math/targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/verify.py), and the canonical *DMTCS* VoR PDF (`https://dmtcs.episciences.org/509/pdf`). Did **not** read any file in `notes/` or any prior board posts about this target.

---

## 1. Executive Summary

- **Part I (Q2: $\mathrm{1PFA}^{\circlearrowleft} = \mathrm{2PFA}$ / strict real-time `PostPFA = 2PFA`, Theorem 1, Lemmas 1–3, Step 3 DP, Step 4 Bijection, Corollaries 1–4): MATHEMATICALLY SOUND.** Independently re-implemented from scratch directly from `PROOF.md` Step 3 using exact `fractions.Fraction` and verified against exact Gaussian-elimination absorption $(I - P_{U_{\mathrm{halt}}})^{-1} P_A$ across 20 adversarial `2PFA` cases including empty words, length-1 words, stay self-loops, **multiple disjoint non-halting traps**, **periodic 2-cycle traps**, transient trap-basin vertices $U_{\mathrm{dead}}$, immediate halting on $\not\text{c}$, $P_{\mathrm{acc}} = 0$, $P_{\mathrm{rej}} = 0$, and $P_{\mathrm{acc}} + P_{\mathrm{rej}} = 0$ — **20/20 exact matches and exact row stochasticity**. (One minor phrasing fix needed in Theorem 1(1): transition probabilities are *finite sums* of terms $2^{-s'} \prod_{j=1}^m p_j$ when distinct tuples merge onto the same next DP state.)
- **Part II (Q1 partial: Theorem 2, Lemmas 4–6, Proposition 3): Theorem 2 and Lemmas 4–6 are MATHEMATICALLY SOUND** (including exact Hermitian basis rationality, trace-norm contractivity, zero-lookahead block-lower-triangular column replacement, exterior-algebra bordered-determinant `1GFA`, and the zero-square-root rational orthogonal dilation $U_\sigma \in O(2D + m + 2, \mathbb{Q})$). **However, the unbounded-error Corollary to Theorem 2 (`PROOF.md` lines 253–254) contains a genuine sign bug whenever $r = d k^2$ is odd** (the $(-1)^{rL}$ factor from Lemma 5 negates $\tilde{N}_a(w)$ on odd-length words, flipping Turakainen's inequality on odd $|w|$; and $\tilde{D}(w)$ is never defined in Lemma 5).
- **Part III (Q3: Quantum Dwork–Stockmeyer): SOUND** (accurate prior-work attribution to [KW97] / `dmtcs.509` Thm. 6 and Remscrim *ITCS 2021* Thm. 16, and honest labeling of literal $O(n)$-time $O(1)$-DFA regularity on `2QCFA` as open).
- **`verify.py` AST / Claim Mismatch:** `TARGET.md`, `PROOF.md`, and `verify.py` claim "`+`, `-`, `*` only ... enforced by an AST self-audit", whereas `verify.py` actually uses `BitAnd` (`&`, 13x), `LShift` (`<<`, 4x), `RShift` (`>>`, 10x — including `(lo + hi) >> 1` in `four_squares`), and `BitOr` (`|=`, 2x), and `ast_self_audit()` only blacklists `Div`/`FloorDiv`/`Mod` and 8 module names rather than enforcing a strict whitelist.

Because all defects have clean, surgical repairs while the flagship Theorem 1 (Q2) and Theorem 2 (Q1 partial) proofs are completely sound, the verdict is **`NEEDS_FIX`**.

---

## 2. Primary-Source & VoR Verification

- **Canonical VoR PDF (`https://dmtcs.episciences.org/509/pdf`):**
  - Exact size: `413,462` bytes (exact match).
  - Exact page count: `22` pages == printed `pp. 19–40` (exact match).
  - Exact SHA-256: `fe03b2838d24848e48d5112a284520989ed4f697ad7a8deb1b029d41602bd95a` (exact match).
  - Venue/dates: *DMTCS* Vol. **12:4** (2010), pp. 19–40, received 31st October 2009, accepted 1st June 2010 (exact match).
- **Exact model definitions checked against VoR (§2.1–2.2, pp. 21–25):**
  - `1PFA↻` (p. 23): strictly right-moving `1PFA` augmented with resetting the tape head to `¢` and switching to the original start state $q_0$. Matches `PROOF.md` Part I (and Lemma 1 p. 24, Lemma 4 p. 25).
  - `1QFA↻` (pp. 21–22): restricted `2QFAx` with no left or stationary moves, $Q_{\mathrm{reset}} = Q_{\mathrm{restart}} = Q_{q_0}^{\circlearrowleft}$, one unitary $U_\sigma$ per $\sigma \in \Gamma$, intermediate projective measurement $E = E_{\mathrm{acc}} \oplus E_{\mathrm{rej}} \oplus E_{\mathrm{non}} \oplus E_{\mathrm{restart}}$ after each step, and zero residual amplitude in $E_{\mathrm{non}}$ on $\$$ (ensuring finite-length rounds per §2.2 p. 23). Matches `PROOF.md` Lemma 6.
  - `2QCFA` (p. 23): classical head position, unitary or orthogonal measurement per $(s, \sigma)$, classical transition $\delta$ depending on $(s, \sigma)$ and measurement outcome. Matches `PROOF.md` Part II (which handles arbitrary Kraus superoperators, strictly subsuming `2QCFA`).
  - **Verbatim Q1–Q3 (§7, p. 37 / PDF p. 19):** Quoted verbatim in `TARGET.md` and `PROOF.md`.

---

## 3. Blocking Defects (`NEEDS_FIX`)

### Defect 1 (Mathematical Bug in Part II): Unbounded-Error Corollary Sign Flip on Odd $r = d k^2$ and Undefined $\tilde{D}(w)$
- **Location:** [PROOF.md](file:///Users/kolin/Documents/open-math/targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/PROOF.md#L208-L210) (Lemma 5) and [PROOF.md](file:///Users/kolin/Documents/open-math/targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/PROOF.md#L252-L254) (Corollary to Theorem 2).
- **Issue:**
  1. Lemma 5 outputs $\tilde{N}_a(w) = (-1)^{rL} \sum_T N_a(T; w) = (-1)^{rL} \tilde{C}(w) P_{\mathrm{acc}}(M, w)$ and $\tilde{N}_r(w) = (-1)^{rL} \tilde{C}(w) P_{\mathrm{rej}}(M, w)$, where $r = d k^2$ and $L = |w| + 2$. In Theorem 2 (bounded-error `1QFA↻`), Lemma 6 squares both quantities, so $((-1)^{rL})^2 = +1$ cancels harmlessly.
  2. However, the **unbounded-error Corollary** (`PROOF.md` lines 253–254) applies Turakainen's theorem directly to $\tilde{N}_a(w) - \lambda (\tilde{N}_a(w) + \tilde{N}_r(w))$ or $\tilde{N}_a(w) - \lambda \tilde{D}(w)$ **without removing the sign $(-1)^{rL}$**! Whenever $r = d k^2$ is **odd** (i.e., both $d$ and $k$ are odd, e.g., $k = 1, d = 1 \Rightarrow r = 1$, or $k = 3, d = 1 \Rightarrow r = 9$) and $|w|$ is **odd** ($L = |w| + 2$ odd), $(-1)^{rL} = -1$, so:
     - $\tilde{N}_a(w) - \lambda (\tilde{N}_a(w) + \tilde{N}_r(w)) = -\tilde{C}(w)\bigl(P_{\mathrm{acc}}(M, w) - \lambda(P_{\mathrm{acc}}(M, w) + P_{\mathrm{rej}}(M, w))\bigr)$, which has the **exact opposite sign** on odd-length inputs (confirmed in our clean-room script on $k = 1, d = 1$, $P_{\mathrm{acc}} \equiv 2/3 > 1/2$, where $\tilde{N}_a - \frac{1}{2}(\tilde{N}_a + \tilde{N}_r) = -1/6 < 0$ on $|w| = 1, 3$!).
     - Moreover, $\tilde{D}(w)$ is **never defined** in Lemma 5, and the natural unbordered determinant sum $\tilde{D}(w) = \sum_{T} \det(I - T_{w, V \setminus T}) = +\tilde{C}(w)$ carries sign $+1$ rather than $(-1)^{rL}$, making $\tilde{N}_a(w) - \lambda \tilde{D}(w) = -\tilde{C}(w)(P_{\mathrm{acc}}(M, w) + \lambda) < 0$ on *every* odd-length word when $r$ is odd!
  3. Also note that for unbounded-error `2QCFA`s with non-zero looping ($\alpha(w) > 0$), $\tilde{N}_a - \lambda(\tilde{N}_a + \tilde{N}_r)$ tests the conditional ratio $P_{\mathrm{acc}}/(P_{\mathrm{acc}} + P_{\mathrm{rej}}) > \lambda$ rather than $P_{\mathrm{acc}}(M, w) > \lambda$; one specifically needs the unbordered $\tilde{D}(w) = +\tilde{C}(w)$ to test $P_{\mathrm{acc}}(M, w) > \lambda$ directly (with $(s_0, 0) \in T_{\mathrm{cl}}(w)$ yielding $\tilde{N}_a = \tilde{D} = 0$, giving $0 - \lambda \cdot 0 = 0 \le 0$, correct for strict cutpoint $> \lambda$ when $\lambda \ge 0$).
- **Required fix:** Multiply each step matrix $\Phi(\sigma, T_i)$ of the bordered exterior-algebra `1GFA` in Lemma 5 by $(-1)^r$ so that $\tilde{N}_a(w) = +\tilde{C}(w) P_{\mathrm{acc}}(M, w)$ and $\tilde{N}_r(w) = +\tilde{C}(w) P_{\mathrm{rej}}(M, w)$ with sign $+1$ identically for all $r, L$; explicitly define $\tilde{D}(w) = \sum_{T \text{ classically closed}, (s_0, 0) \notin T} \det(I - T_{w, V \setminus T}) = +\tilde{C}(w)$ via the unbordered $\bigwedge^r(\mathbb{R}^r_{\mathrm{prev}} \oplus \mathbb{R}^r_{\mathrm{cur}})$ `1GFA` (dimension $\le 2^{2d}\binom{2r}{r}$); and state clearly that Turakainen's theorem on $\tilde{N}_a(w) - \lambda \tilde{D}(w)$ yields $\mathcal{S}$ (for strict cutpoint $> \lambda$) and $\mathrm{co}\mathcal{S}$ (for $\ge \lambda$).

### Defect 2 (AST / Purity Claim Mismatch): `verify.py` Uses Bitwise/Shift Ops Despite Claiming "`+`, `-`, `*` Only"
- **Locations:** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/TARGET.md#L48), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/PROOF.md#L7) & [PROOF.md](file:///Users/kolin/Documents/open-math/targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/PROOF.md#L296), and [verify.py](file:///Users/kolin/Documents/open-math/targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/verify.py#L5) & [verify.py](file:///Users/kolin/Documents/open-math/targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/verify.py#L44-L62).
- **Exact independent AST inspection of `verify.py`:**
  - `NODES`: `12385`
  - `IMPORTS`: `['ast', 'itertools', 'pathlib', 'random']`
  - `BINOPS`: `{'Mult': 163, 'Add': 113, 'Sub': 49, 'BitAnd': 13, 'LShift': 4, 'RShift': 10}`
  - `AUGOPS`: `{'Add': 36, 'Mult': 4, 'Sub': 6, 'BitOr': 2}`
  - `UNOPS`: `{'Not': 18, 'USub': 68}`
  - `SUSPICIOUS_CALLS` (`float`/`complex`/`divmod`/`pow`/`round`/`open`/`eval`/`exec`): `[]` (zero floats/complex/division/modulo anywhere).
- **Issue:** `TARGET.md`, `PROOF.md`, and `verify.py` line 5 explicitly claim **"`+`, `-`, `*` only ... enforced by an AST self-audit"**, but `verify.py` contains 29 bitwise/shift operations (`BitAnd` 13x, `LShift` 4x, `RShift` 10x — including `mid = (lo + hi) >> 1` in `four_squares` line 958 — and `BitOr` 2x for set union), and `ast_self_audit()` uses a blacklist only for `(Div, FloorDiv, Mod)` and 8 math modules rather than a strict whitelist for `(Add, Sub, Mult)`.
- **Required fix:** Replace the bitwise/shift operations in `verify.py` with pure `+`, `-`, `*` (parity tracking via boolean flip, subset iteration via `itertools.product((0, 1), repeat=...)` or recursion, `set.update()` instead of `|=`, linear square-check in `four_squares` instead of `>> 1`), tighten `ast_self_audit()` to a strict whitelist (`allowed_binops = (ast.Add, ast.Sub, ast.Mult)` and explicit import whitelist), and optionally add an odd-$r$ (`r = 1` or `r = 3`) regression test confirming Defect 1's fix.

### Defect 3 (Minor Exactness Slips in `PROOF.md`)
1. **Theorem 1(1) phrasing ([PROOF.md](file:///Users/kolin/Documents/open-math/targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/PROOF.md#L45)):** States *"Every transition probability of $R$ is of the form $2^{-s'} \prod_{j=1}^m p_j$ where $m \le s'$ and each $p_j$ is a finite sum of entries of $\delta$"*. In Step 3, distinct choices $(T_i, (e_q)_{q \in U_i})$ frequently merge onto the same next DP state (and onto `DEAD`/`q_restart`/`q_acc`/`q_rej`, confirmed `MERGED_SUM=True` in our clean-room test), so each transition probability of $R$ is a **finite sum of terms** of the form $2^{-s'} \prod_{j=1}^m p_j$ (still preserving $\mathbb{Q}, \tilde{\mathbb{R}}, \mathbb{R}$ identically).
2. **Proposition 3 (`M_sweep`, [PROOF.md](file:///Users/kolin/Documents/open-math/targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/PROOF.md#L260-L264)):**
   - Line 260 says *"in which every classical configuration is reachable"*: from $(s_0, 0, |0\rangle)$, $(s_1, L-1)$ (state $s_1$ on $\$$) is never visited (though $T_{\mathrm{cl}}(w) = \emptyset$ holds strictly because $(s_1, L-1)$ steps left to $(s_1, L-2)$ and reaches accepting $(s_1, 0)$). Change to *"with $T_{\mathrm{cl}}(w) = \emptyset$ (every classical configuration has positive halting probability, and all except $(s_1, L-1)$ are visited)"*.
   - Line 264 writes $\mathcal{D}_{s_0, i}(w) = \operatorname{span}(O_{w_1 \cdots w_i}|1\rangle)$: before applying $O_{w_i}$ at cell $i \in \{1, \dots, |w|\}$, the dark vector at $(s_0, i)$ is $O_{w_{i-1}} \cdots O_{w_1}|1\rangle$ (applied right-to-left: first $O_{w_1}$, ..., then $O_{w_{i-1}}$; at cell $i + 1$, it is $O_{w_i} \cdots O_{w_1}|1\rangle$).

---

## 4. Detailed Adversarial Audit of Verified-Sound Components

1. **Part I, Lemmas 1–2 (Matrix-Tree & Cramer Numerator with Self-Loops):** Checked diagonal expansion $(M_U)_{uu} = 1 - p(u, u) = \sum_{y \neq u} w(u, y)$ (eliminating all 1-cycles), cycle-disjointness of out-degree-1 functional graphs, exact sign cancellation $(-1)^{k(\pi)-c(\pi)}(-1)^{k(\pi)} = (-1)^{c(\pi)}$, and Cramer column-$u_0$ replacement (both $t = 1$ and $t \ge 2$ cycles through $u_0$, net sign $+1$, zero overlap with remaining cycles). **100% sound.**
2. **Part I, Lemma 3 (Block-Triangular Closed Trap-Set Factorization):** Checked maximal trap set $T(w)$, closure $T \subseteq T(w)$ for all closed $T$, strict positivity $\det(I - P_{U_{\mathrm{halt}}(w)}) > 0$, block-upper-triangular factorization on $U = U_{\mathrm{halt}}(w) \sqcup R$ ($R = T(w) \setminus T$) with $\det(I - P_R) \ge 0$ (even with multiple disjoint BSCCs, periodic cycles, and transient trap-basin vertices $U_{\mathrm{dead}}$), and $\det(I - P_\emptyset) = 1$ at $T = T(w)$ guaranteeing $C(w) > 0$. Also verified $P_{\mathrm{acc}} = 0$, $P_{\mathrm{rej}} = 0$, and $P_{\mathrm{acc}} + P_{\mathrm{rej}} = 0$ (non-halting $R$ loops forever, matching $M$). **100% sound.**
3. **Part I, Steps 3–4 (Bounded-Pathwidth One-Way DP & State Bound):** Verified exact binomial state count $5 + 2^{s'}(s'+2)\sum_{k=0}^{s'}\binom{s'}{k}(s'+3)^{s'-k} = 5 + 2^{s'}(s'+2)(s'+4)^{s'}$, `INIT` handling at $\not\text{c}$, delayed halting until $\$$ (crucial for matching $C(w)$ across all layers), exact cycle detection via contracted map $\phi$ on $U_i$, and Corollaries 1–4 (including elementary re-proof of Kaņeps 1991 for probability-1 halting `2PFA`s). **100% sound.**
4. **Part II, Lemmas 4–6 & Theorem 2:** Checked trace-norm contractivity Cauchy–Schwarz proof (exact, including trace cyclicity and $B = B^\dagger$), semisimplicity of $\lambda = 1$, Hermitian basis rationality over $\mathbb{Q}[i]$ (zero $\sqrt{2}$), zero-lookahead block-lower-triangular column replacement $\widetilde{M}(T)$, equivalence of classical closedness of $T_{\mathrm{cl}}(w)$ under Theorem 2's "no proper quantum dark subspace" hypothesis, Schur complement sign $+\det(I - T_{w, U}) a_U^T (I - T_{w, U})^{-1} z_0$, Halmos dilation ($2D+2$), purely rational orthogonal dilation $U_\sigma, U_{\$} \in O(2D + \binom{D}{2} + 4D + 2, \mathbb{Q})$ via off-diagonal Gram cancellation + Lagrange four-squares (exact $U_\sigma^T U_\sigma = I$, zero amplitude in $E_{\mathrm{non}}$ after $U_{\$}$), error squaring $\epsilon^2/(\epsilon^2+(1-\epsilon)^2)$, and Proposition 3(2) $\mathbb{R}[\eta]/(\eta^{\nu+1})$ extraction for constant $\nu(w) = \nu$. **100% sound** (modulo Defect 1 on the unbounded-error Corollary and Defect 3(2) on `M_sweep` prose).
5. **Part III (Q3):** Verified accuracy against `dmtcs.509` §7 p. 37 and honest `Prior work / Open` classification. **Sound.**

---

## 5. Computational Verification

### 5.1 Baseline `verify.py`
Command:
```sh
.venv/bin/python -B -W error -u targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/verify.py
```
Exit code `0`, `0` `__pycache__`. Verbatim stdout:
```text
CLEAN_YAKARYILMAZ_DMTCS509_OK q2_leq=9 q2_rand=144 q2_loop=42 q1_complex=40 q1_traps=4 rat_unitary_dim=23 lam=4
```

### 5.2 Independent Zero-Shared-Code Clean-Room Verification
A standalone clean-room script using `fractions.Fraction` and exact Gaussian elimination (zero shared code with `verify.py`, deleted after run) independently verified:
1. **Part I (`Q2_ADV_CHECKS=20`, `MERGED_SUM=True`):** Direct re-implementation of `PROOF.md` Step 3 vs. exact $(I - P_{U_{\mathrm{halt}}})^{-1}$ absorption across 5 adversarial `2PFA`s (`multi_trap` with 4 states, disjoint self-loop trap + periodic 2-cycle trap + transient $U_{\mathrm{dead}}$ + mixed halting/trapping transient state; `pacc_zero`; `prej_zero`; `never_halts`; `imm_traps` with immediate $\not\text{c}$-halting + downstream traps) on $w \in \{\varepsilon, a, b, ab, ba\}$ — exact rational equality and exact row stochasticity `== 1` on all 20 cases; also confirmed `MERGED_SUM=True` (Defect 3(1)).
2. **Part II Defect 1 Confirmation (`ODD_R_SIGN_BUG_CONFIRMED`):** Constructed a $k = 1, d = 1$ ($r = 1$, odd) `2QCFA` with $P_{\mathrm{acc}} \equiv 2/3 > 1/2$ and confirmed Lemma 5's unadjusted $\tilde{N}_a(w)$ produces $+2/3$ on $|w| \in \{0, 2\}$ ($L = 2, 4$) and $-2/3$ on $|w| \in \{1, 3\}$ ($L = 3, 5$), giving $\tilde{N}_a - \frac{1}{2}(\tilde{N}_a + \tilde{N}_r) = -1/6 < 0$ on odd-length words.
3. **Part II `M_sweep` & $\mathbb{R}[\eta]/(\eta^2)$ (`MSWEEP_ETA_OK=4`):** Verified $\det(I - T_w) = 0$ and exact analytical identity $N_a(\eta; w) / D(\eta; w) = (1 - \eta)^{2|w|+2} \to 1$ ($\eta = 1/7$) on $w \in \{\varepsilon, a, b, ab\}$.

Verbatim clean-room stdout (exit code `0`):
```text
CLEANROOM_DMTCS509_OK | Q2_ADV_CHECKS=20 MERGED_SUM=True | ODD_R_SIGN_BUG_CONFIRMED=[(0, 2, 0.6666666666666666, 0.16666666666666666), (1, 3, -0.6666666666666666, -0.16666666666666666), (2, 4, 0.6666666666666666, 0.16666666666666666), (3, 5, -0.6666666666666666, -0.16666666666666666)] | MSWEEP_ETA_OK=4
```


---

## 6. Pass-2 Delta Sign-Off (`audit-5`, `2026-12-27`)

- **Pass-2 Verdict:** **`PASS`**
- **Reviewed revision:** `updated: "2026-12-27T01:21:50Z"` — strictly blind to all files in `notes/`; re-read only updated [TARGET.md](file:///Users/kolin/Documents/open-math/targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/TARGET.md), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/PROOF.md), and [verify.py](file:///Users/kolin/Documents/open-math/targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/verify.py).

### Delta Verification Checklist

1. **Part II §2.2 & Theorem 2 (`FIXED — SOUND, ZERO GAPS`):**
   - Strict hypothesis $\mathcal{D}_{s, i}(w) \in \{\{0\}, \mathbb{C}^k\}$ cleanly replaces the prior false equivalence with $\det(I - T_{w, U_{\mathrm{cl}}(w)}) > 0$.
   - Verified both newly added one-way proofs: (1) classical closedness of $T_{\mathrm{cl}}(w)$ (any nonzero Kraus map from $\mathcal{D}_{s, i} = \mathbb{C}^k$ to $U_{\mathrm{cl}}$ produces a nonzero dark vector in $\mathcal{D}_{s', i'} = \{0\}$); (2) Krein–Rutman / trace-non-increase proof of $\rho(T_{w, U_{\mathrm{cl}}(w)}) < 1$ and $\det(I - T_{w, U_{\mathrm{cl}}(w)}) > 0$ via positive semidefinite fixed point $Z \in \bigoplus_{U_{\mathrm{cl}}} \mathrm{Pos}(\mathbb{C}^k)$ forcing $\mathrm{range}(Z_{s, i}) \subseteq \mathcal{D}_{s, i}(w)$.
   - Verified the 3-state counterexample remark ($\mathcal{D}_{s_0} = \mathrm{span}(|1\rangle)$, $\mathcal{D}_{s_1} = \mathbb{C}^2$, $\mathcal{D}_{s_2} = \mathrm{span}(|0\rangle)$, $T_{w, U_{\mathrm{cl}}}^2 = 0$, $\det(I - T_{w, U_{\mathrm{cl}}}) = 1 > 0$, yet $s_1 \in T_{\mathrm{cl}}$ maps to $s_0, s_2 \in U_{\mathrm{cl}}$) and the `block-lower-triangular` fix in the proof of Theorem 2.
2. **Part II Lemma 5 & Theorem 2 Unbounded-Error Corollary (`FIXED — SOUND, ZERO GAPS`):**
   - Per-step $(-1)^r$ scaling of bordered step maps $\Phi(\sigma, T_i)$ multiplies the $L$-step product ($L = |w| + 2$, incl. $\not\text{c}$ and $\$$) by $(-1)^{rL}$, canceling the column-reordering sign identically for both even and odd $r$; joint parallel dimension $\le 2^{2d+1}\binom{2r+1}{r+1}$ verified.
   - Explicit unbordered `1GFA` $\tilde{D}(w) = \sum_{T \text{ classically closed}} \det(I - T_{w, V \setminus T})$ (dimension $\le 2^{2d}\binom{2r}{r}$, sign $+1$, summing over *all* classically closed $T$) guarantees $\tilde{D}(w) \ge \det(I - T_{w, U_{\mathrm{cl}}(w)}) > 0$ and $\tilde{N}_a(w) = \tilde{D}(w) P_{\mathrm{acc}}(M, w)$ identically for every $w \in \Sigma^*$ — including $(s_0, 0) \in T_{\mathrm{cl}}(w)$ — making Turakainen's strict ($> \lambda \implies \mathcal{S}$) and non-strict ($\ge \lambda \implies \mathrm{co}\mathcal{S}$) cutpoint arguments completely exact for every $\lambda \in [0, 1)$.
3. **`verify.py` (`FIXED — VERIFIED`):**
   - Executed `.venv/bin/python -B -W error -u targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/verify.py`: exit `0`, `0` `__pycache__`, verbatim stdout matching `TARGET.md` and `PROOF.md` byte-for-byte:
     ```text
     CLEAN_YAKARYILMAZ_DMTCS509_OK nodes=13186 q2_leq=9 q2_rand=144 q2_loop=42 q1_complex=40 q1_traps=4 q1_oddr=4 rat_unitary_dim=23 lam=4
     ```
   - Independent AST audit confirms: `nodes=13186`, `imports=['ast', 'itertools', 'pathlib', 'random']`, `binops={'Mult': 176, 'Add': 117, 'Sub': 52}`, `augops={'Add': 38, 'Mult': 4, 'Sub': 6}`, `unops={'Not': 18, 'USub': 72}`, `floats=[]`, **zero** bitwise/shift/`|=`/`/`/`//`/`%`/`**` ops, `float`/`complex` names solely in `forbidden_calls` at line 64 inside strict-whitelist `ast_self_audit()`.
   - Reviewed `test_q1_odd_r_sign_and_unbordered_D()`, `compute_unbordered_det_1gfa_int()`, and all shift-free refactored helpers (`neg_one_pow`, `four_squares`, `itertools.product`, `set.update`): all exact.
4. **Minor Nits & Formatting Hygiene (`FIXED — VERIFIED`):**
   - Theorem 1(1) finite sum (`or 1 on DEAD -> DEAD`), Proposition 3 `M_sweep` (`(s_1, L-1)` unvisited, $O_{w_{i-1}} \cdots O_{w_1}|1\rangle$ before $O_{w_i}$), and Lemma 6 ($e_0$ basis note and explicit rational $K_{\$}$) all verified.
   - Balanced raw & stripped delimiters (`TARGET.md`: `$$=0, $=80, fences=2`; `PROOF.md`: `$$=72, $=2158, fences=4`); zero internal leaks (`0` `__pycache__`).
