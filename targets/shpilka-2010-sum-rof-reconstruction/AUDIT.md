# Blind Adversarial Pro Audit Report: `targets/shpilka-2010-sum-rof-reconstruction`

**Auditor:** `audit-69` (blind Pro audit; read ONLY `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and primary published sources; never accessed `notes/*`)  
**Date (UTC):** `2026-12-07`  
**Verdict:** **FAIL (Repairable — 5 concrete proof/statement errors & gaps; core algorithm, Lemma 5.1, Theorem 5.2, and Theorem 1.1 architecture survive maximal adversarial stress testing and appear sound once patched)**

---

## Executive Summary

I attempted to break every lemma, proposition, complexity bound, and algorithmic step of [`PROOF.md`](./PROOF.md), including exhaustive characteristic-2 checks over $\mathbb{F}_2$ and $\mathrm{GF}(2^{16})$, explicit inseparable quadratic line-lifting constructions, nested $\times$-Branch A Strassen division elimination + projection back to $\mathbb{F}_2$, partial-derivative and co-occurrence-graph cancellations, non-unique $\Sigma^2\text{-}\mathrm{ROF}$ embeddings, and deep/boundary `(NO-MID-CHILD)` tree fuzzing across the Case 1 / Case 2 transition.

**Good news (structural core):** The main combinatorial engine (**Lemma 5.1** and **Theorem 5.2**), the algebraic lifting/peeling engines (**Lemma 2.1**, **Lemma 2.2**, **Propositions 3.2–3.3**, **Lemma 4.1**), and **Proposition 6.1** (Strassen division elimination + base-field projection) **survived every adversarial attack without a structural counterexample**. Theorem 1.1 itself appears genuinely true via this architecture.

**Why the verdict is FAIL as written:** `PROOF.md` currently contains **5 concrete, indisputable mathematical/statement bugs and proof gaps** (including a broken induction constant in Proposition 6.2 that makes the induction inequality fail for $C_0 > 34.6$, an omitted $2^{\Theta(\sqrt{n})}$ query blowup from nested $\times$-Branch A partial derivatives invalidating Eq. (6.1), a false complexity bound in Proposition 3.1 refuted by an explicit $\mathbb{F}_2$ $\Sigma^2\text{-}\mathrm{ROF}$ triggering Case 3b, a false algebraic equivalence + missing $2^\ell$-partition union bound in Lemma 4.2, and undefined uniform sampling over infinite fields). Per `CHARTER.md`, these must be fixed by the author (`attack-95`) before acceptance.

---

## 1. Blocking Bugs & Gaps (Must Fix for PASS)

### Bug 1 — Proposition 6.2 (lines 119 & 127 of §6.2): False Logarithm Conversion Breaking the Main Recurrence Induction
In §6.2, to prove $T(n), S(n) \le F(n) := A \exp(K\sqrt{n}\ln n)$ for recurrence (6.1),
$$T(n) \le T(n-1) + 5\,T\big(n - \lceil\sqrt{n}/6\rceil\big) + 2^{C_0 \sqrt{n}\log_2 n},$$
`PROOF.md` sets
$$K := \max(C_0 \ln 2 + 2,\; 24)$$
and asserts:
$$\frac{2^{C_0 \sqrt{n}\log_2 n}}{F(n)} = \frac{1}{A}\exp\!\big((C_0 \ln 2 - K)\sqrt{n}\ln n\big) \le \exp(-2\sqrt{n}\ln n) \le \frac{1}{n^2}.$$
**Why this is false:** Since $2^{\log_2 n} = n = e^{\ln n}$, the $\ln 2$ and $1/\ln 2$ **cancel**:
$$2^{C_0 \sqrt{n}\log_2 n} = \exp\!\left((\ln 2) \cdot C_0 \sqrt{n} \cdot \frac{\ln n}{\ln 2}\right) = \exp(C_0 \sqrt{n}\ln n),$$
*not* $\exp((C_0 \ln 2)\sqrt{n}\ln n)$. Consequently, whenever $C_0 > 24 / \ln 2 \approx 34.62$, the chosen $K = C_0 \ln 2 + 2 < C_0$ yields
$$\frac{2^{C_0 \sqrt{n}\log_2 n}}{F(n)} = \frac{1}{A}\exp\big((C_0 - K)\sqrt{n}\ln n\big) \longrightarrow +\infty,$$
breaking the induction step. (Verified numerically in scratch: at $C_0 = 50, n = 10^4$, $K = 36.66 < 50$ and the log-ratio is $+12289.0$.)

**Required fix:** Set $K := \max(C_0 + 2, 24)$ and correct the exponent to $(C_0 - K)\sqrt{n}\ln n$. (Also note $C_1$ in the union bound can simply be $2K + 4$ since $2^{C_1 \sqrt{n}\log_2 n} = \exp(C_1 \sqrt{n}\ln n)$.)

---

### Bug 2 — Section 2 (line 35) & Proposition 6.2 (Eq. 6.1): Unaccounted $2^{\Theta(\sqrt{n})}$ Oracle-Query Blowup Under Nested $\times$-Branch A Recursion
Section 2 states that black-box access to partial derivatives is simulated with $O(1)$ queries to $f$, and §6.2 writes the running-time recurrence (6.1) as
$$T(n) \le T(n-1) + 5\,T\big(n - \lceil\sqrt{n}/6\rceil\big) + 2^{C_0 \sqrt{n}\log_2 n}$$
with unit cost per oracle query at every recursion level.

**Why this is false:** In Step 2 ($\times$-Branch A, Eq. (4.3)–(4.4)), three of the six recursive calls are **partial derivatives** of the current subproblem $h$:
- $(\partial_{x_i} h)(\bar{\alpha}, \bar{\beta}, \bar{x}_{\bar{S}})$ — multiplies oracle query cost by **$2\times$**;
- $(\partial_{x_j} h)(\bar{\alpha}, \bar{\beta}, \bar{x}_{\bar{S}})$ — multiplies oracle query cost by **$2\times$**;
- $(\partial_{x_i}\partial_{x_j} h)(\bar{\alpha}, \bar{\beta}, \bar{x}_{\bar{S}})$ — multiplies oracle query cost by **$4\times$**.

When $\times$-Branch A recurses into derivative subproblems $d$ times along a root-to-leaf path, a single evaluation of the subproblem oracle costs up to $4^d$ queries (and $O(4^d)$ field ops) to the original black box $f$. Since each such call shrinks the variable count by $\ell = \lceil\sqrt{n}/2\rceil$, the nesting depth can reach $d = \Theta(\sqrt{n})$ (up to $4\sqrt{n}$), causing a **$2^{\Theta(\sqrt{n})}$ multiplicative blowup** per query! Eq. (6.1) is therefore **not** a valid recurrence for total running time $T(n)$ (though it *is* valid for circuit size $S(n)$, which wires subcircuits directly without query nesting).

**Why this is repairable (and does not break Theorem 1.1):** Crucially, the $2\times$ and $4\times$ query multipliers occur **only** on the size-$(n - \ell)$ calls (never on the size-$(n-1)$ or size-$(n - \lceil\ell/3\rceil)$ calls, which are pure variable restrictions with multiplier $1$). Defining $T_{\mathrm{real}}(n, q)$ as the worst-case time when one query to the current oracle costs $q$ queries/ops to the original $f$, homogeneity $T_{\mathrm{real}}(n, q) \le q\,\widetilde{T}(n)$ yields the valid recurrence:
$$\widetilde{T}(n) \le \widetilde{T}(n-1) + \widetilde{T}\big(n - \lceil\ell/3\rceil\big) + (1 + 2\cdot 2 + 1\cdot 4)\,\widetilde{T}(n - \ell) + W(n) \le \widetilde{T}(n-1) + 10\,\widetilde{T}\big(n - \lceil\sqrt{n}/6\rceil\big) + 2^{C_0 \sqrt{n}\log_2 n}.$$
With coefficient $10$ instead of $5$ (and $K := \max(C_0 + 2, 24)$), the induction still closes cleanly ($10 n^{-K/12} + n^{-2} \le 11/n^2 < \frac{K\ln n}{4\sqrt{n}}$) and gives $T_{\mathrm{real}}(n, 1) \le 2^{O(\sqrt{n}\log n)}$.

**Required fix:** Explicitly track the derivative query multiplier $q$ in §6.2 and replace Eq. (6.1) for running time with the corrected coefficient-$10$ recurrence.

---

### Bug 3 — Proposition 3.1 (lines 105 & 121): False Complexity Bound in Characteristic 2 Inseparable Case ($v \equiv 0$)
Proposition 3.1 states:
> *"a randomized preprocessing step taking $\mathrm{poly}(n)$ field operations (**and at most $6$ scalar quadratic-equation solves in $\mathbb{K}$**) produces at most $6$ deterministic black-box oracles $\mathcal{O}_1, \dots, \mathcal{O}_r$ ($r \le 6$) such that ... at least one oracle $\mathcal{O}_\ell$ computes $\theta(\bar{y}_1)$ exactly ... **using $O(n^2)$ field operations and $O(n)$ queries to $Q$ per evaluation.**"*

**Explicit counterexample over $\mathbb{F}_2$ showing Case 3b ($u \not\equiv 0, v \equiv 0$) ACTUALLY arises on genuine $\Sigma^2\text{-}\mathrm{ROF}(\mathbb{F}_2)$ inputs:**
Take $f = A_1(\bar{b})(a + 1)(b + c) + A_2(\bar{b})(a b + c) \in \Sigma^2\text{-}\mathrm{ROF}(\mathbb{F}_2)$ with $H = (a + 1)(b + c)$ and $Q(\bar{b}; z) = f - z H = (A_1 + z)(ab + ac + b + c) + A_2(ab + c)$. At $z = A_1$, $Q = A_2(ab + c)$ has $\mathrm{rank}\,M_a = \mathrm{rank}\,M_b = 2$ and $\mathrm{rank}\,M_c = 1$, so $M_c$ is the **unique** valid matrix. Its matrix is
$$M_c(Q) = \begin{pmatrix} 0 & A_1 + z & 0 \\ A_1 + z + A_2 & 0 & A_1 + z \end{pmatrix}.$$
Its $(1, 2)$ minor is $(A_1 + z)^2 = z^2 + A_1(\bar{b})^2$, which has $u \equiv 1 \not\equiv 0$ and **$v \equiv 0$ identically**!

In Case 3b (line 121), the proof instructs the oracle to take $2n + 1$ square roots $a_j = \sqrt{d_{2j}}$ in $\mathbb{K}$ **on every single evaluation** of $\mathcal{O}_\ell(\bar{y}_1)$.
1. Over an arbitrary characteristic-2 field $\mathbb{K}$ (e.g. $\mathbb{F}_2(T)$ or $\mathbb{F}_{2^M}$ with $M \gg n^2$), this requires **$\Theta(n)$ scalar square-root solves (or $\Theta(n M)$ squarings) per evaluation**, directly contradicting both *"at most 6 scalar quadratic-equation solves in $\mathbb{K}$"* (in preprocessing only) and *"$O(n^2)$ field operations per evaluation"*.
2. Notice also that in Case 3b, line lifting is unnecessary: since square roots are unique in $\mathrm{char}(\mathbb{K}) = 2$, $\theta(\bar{y}_1) = \sqrt{w(\bar{y}_1)/u(\bar{y}_1)}$ uses **1 query to $Q$ and 1 scalar square-root solve per evaluation** (and over $\mathbb{F}_{2^m}$ with $m = \max(\log_2|\mathbb{F}|, \Theta(\sqrt{n}\log n))$, Frobenius inverse $x \mapsto x^{2^{m-1}}$ costs $m - 1$ field squarings, preserving Theorem 1.1's $2^{O(\sqrt{n}\log n)}\cdot\mathrm{poly}(\log q)$ bit-complexity!).

**Required fix:** Correct Proposition 3.1's statement (and §1 remark 2, line 26, which claims scalar quadratic solves are used *only* to initialize Proposition 3.1) to account for the 1-square-root-per-evaluation direct formula $\theta(\bar{y}_1) = \sqrt{w(\bar{y}_1)/u(\bar{y}_1)}$ in characteristic-2 Case 3b (and explain its $\mathrm{poly}(\log|\mathbb{K}|)$ implementation via Frobenius inverse over finite fields $\mathbb{F}_{2^m}$).

---

### Bug 4 — Lemma 4.2 (lines 186 & 200): False Algebraic Equivalence & Missing $2^\ell$-Partition Union Bound
1. **False equivalence (line 200):** The proof asserts that the shifted-rank-1 multiplicative condition ($\exists P(\bar{x}_A), Q(\bar{x}_B), c : f(\bar{x}_S, \bar{b}) = P Q + c$) is *"equivalent to the vanishing of all $2 \times 2$ minors of the $2^{|A|} \times 2^{|B|}$ coefficient matrix of $f(\bar{x}_S, \bar{b})$ that do not use the $(\emptyset, \emptyset)$ entry."*
   - **Explicit counterexample:** Let $F(\bar{x}_A, \bar{x}_B) = \sum_{u \in A} x_u + \sum_{v \in B} x_v$ ($|A|, |B| \ge 1$). Writing the coefficient matrix as $\begin{pmatrix} c_0 & \mathbf{b}^T \\ \mathbf{a} & N \end{pmatrix}$, we have $N = 0$, so **every** $2 \times 2$ minor avoiding $(\emptyset, \emptyset)$ has a zero row or zero column and vanishes identically — yet $F$ is purely additive and **cannot** be written as $P(\bar{x}_A) Q(\bar{x}_B) + c$.
   - **Fix:** Those minors cut out the Zariski closure $Z_{A,B}^{\mathrm{minors}} = Z_{A,B}^+ \cup Z_{A,B}^\times$. When $Z_{A,B}^{\mathrm{minors}} = \overline{\mathbb{K}}^{|\bar{S}|}$, either $N(\bar{b}) \equiv 0$ (which is $+$-Branch A) or $N(\bar{b}) \not\equiv 0$, in which case over the function field $\mathbb{K}(\bar{x}_{\bar{S}})$ the rank-1 decomposition $N = \mathbf{p}\mathbf{q}^T$ uniquely determines $p_0, q_0 \in \mathbb{K}(\bar{x}_{\bar{S}})$ with $\mathbf{b}^T = p_0 \mathbf{q}^T$, $\mathbf{a} = q_0 \mathbf{p}$, giving $f = P Q + c$ identically.
2. **Missing union bound for generic $\bar{b}_0$ (lines 186 & 198–200):** The proof deduces by irreducibility that *some* partition holds for all $\bar{b}$, and separately states that $(A, B)$ is obtained by greedy grouping of the root gate of $f(\bar{x}_S, \bar{b}_0)$ at a random $\bar{b}_0$. It **omits** proving that a random $\bar{b}_0$ avoids all proper closed sets $Z_{A,B}^+$ and $Z_{A,B}^{\mathrm{minors}}$ (so that the greedy partition at $\bar{b}_0$ is guaranteed to hold *identically* for all $\bar{b}$, rather than accidentally at $\bar{b}_0$). Because there are $2^{m-1} - 1$ partitions and each proper $Z_{A,B}^{\mathrm{minors}}$ has a nonzero minor of degree $\le 2(n-m) < 2n$, the union bound is $O(n \cdot 2^\ell / |\mathbb{K}|)$ (plus $O(n^3 / |\mathbb{K}|)$ for avoiding variable-dropping and proper $Z_{A,B}^+$) — still $\ll 2^{20t}\mathrm{poly}(n)/|\mathbb{K}|$, so Theorem 1.1 survives, but this step must be written out explicitly.

---

### Bug 5 — Theorem 1.1 & Sections 2–6: Undefined Uniform Sampling Over Infinite Fields
Theorem 1.1 asserts the theorem *"for every field $\mathbb{F}$ ... where $\mathbb{K} = \mathbb{F}$ if $|\mathbb{F}| \ge 2^{C_1 \sqrt{n}\log_2 n}$"*, and throughout Lemmas 2.2–2.4, Propositions 3.1–3.3, Lemma 4.2, and Proposition 6.1, the algorithm draws *"uniformly random"* points from $\mathbb{K}^d$ and states failure probabilities $\le \dots / |\mathbb{K}|$. Over an infinite field $\mathbb{F}$ (such as $\mathbb{Q}$, $\mathbb{R}$, $\mathbb{C}$, or $\mathbb{F}_2(T)$), uniform sampling on $\mathbb{K}$ is undefined and $1/|\mathbb{K}|$ is informal.

**Required fix:** Fix an explicit finite sampling subset $E \subseteq \mathbb{K}$ of size $|E| = \lceil 2^{C_1 \sqrt{n}\log_2 n} \rceil$ (taking $E = \mathbb{K}$ when $\mathbb{K}$ is a finite field of size $\ge 2^{C_1 \sqrt{n}\log_2 n}$), sample all random points uniformly from $E$, and replace $|\mathbb{K}|$ with $|E|$ in every Schwartz–Zippel bound. (Verify that all steps—including choosing $\alpha_2, \dots, \alpha_s \in E$ in Prop. 3.3 and shifting $y_{\mathrm{ref}, v}$ to a fresh random $y'_v \in E$ in Prop. 3.2—work verbatim over $E$.)

---

## 2. Minor Rigor, Error-Bound & Citation Slips (Should Also Be Patched)

1. **Lemma 2.1(2) (line 58):** Writes *"Since $\gcd(F_0, F_1) = 1$, $F_0 Q = F_1 P$ implies $F_1 = R \cdot Q$ and $F_0 = R \cdot P$"*; that implication uses $\gcd(P, Q) = 1$ (which is already assumed), not $\gcd(F_0, F_1) = 1$ (and combining both actually forces $R \in \overline{\mathbb{F}}^\times$, immediately contradicting $y$-dependence of $F$).
2. **Lemma 2.3 (line 83):** Claims randomized ROT error $O(m^3 / |\mathbb{K}|)$. For a recursive caterpillar ROF of depth $m$ that checks $\binom{m_j}{2}$ pairs for constancy of $c_{uv}$ (degree $\le 3 m_j$) at each level, the union bound sums to $O(m^4 / |\mathbb{K}|)$ (which in turn makes `Telescope_Peel`'s $s$ ROT calls $O(n^5 / |\mathbb{K}|)$). Harmless relative to $|E| = 2^{\Theta(\sqrt{n}\log n)}$, but the polynomial exponent should be accurate (or justifying-assignment reuse should be cited rigorously).
3. **Lemma 2.4 (line 90):** In the proof, summing $n$ matrix-singularity events of probability $\le n B / |\mathbb{K}|$ gives $O(n^2 B / |\mathbb{K}|)$, not $O(n B / |\mathbb{K}|)$ (still $\le O(n B^2 / |\mathbb{K}|)$ as claimed in the lemma statement since $B = 2n \cdot 2^t > n$).
4. **Proposition 3.1 (line 126):** Summing the degree of $(u z^2 + v z + w)|_{z_{\mathrm{test}}}$ ($\le 2n + 2$) with $u \cdot v \cdot \Delta$ ($\le 2n + 2n + 4n = 8n$) gives $\le 10n + 2$, not $\le 8n + 2$ (still $O(n)/|E|$).
5. **Proposition 3.2 (lines 136–137, 148):**
   - Active-variable perturbation error must include the degree-$\le 4n$ line-lifter singularity locus, giving $O(s n / |E|)$ rather than $O(s^2 / |E|)$ (still absorbed by $O(2^{2s} n^3 / |E|)$).
   - Should explicitly note that the fixed random assignment $\bar{y}_{\mathrm{other}}$ to $S \setminus (D_\ell \cup \{x^*\})$ avoids making the degree-$\le 4n$ bad locus vanish identically in $\bar{u}$ with probability $\ge 1 - 4n / |E|$.
6. **Proposition 3.3 (lines 157–158):**
   - In Step 3, pick $x_{i_1} \in \mathrm{var}(H)$ explicitly (since "non-constant ROF on $S$" does not strictly guarantee $x_{i_1} \in \mathrm{var}(H)$ if $S$ is ordered arbitrarily).
   - In Step 2, explicitly justify why running ROT on the lifted oracle $\mathcal{O}_\ell$ (which matches $A_1(\bar{b})$ outside a degree-$\le 4n$ bad hypersurface $Z$) avoids $Z$ across all $\le 2n$ subtrees of $A_1$ and all randomized derivative queries (error $\le O(n^4 / |E|)$).
7. **Section 5 (line 214) recursive invariant:** `Reconstruct(f, V)` states input $f \in \Sigma^2\text{-}\mathrm{ROF}(\mathbb{F})$, whereas after restricting variables to constants in $\mathbb{K}$ (Steps 2, 3, 4), recursive subproblems lie in $\Sigma^2\text{-}\mathrm{ROF}(\mathbb{K})$. State `Reconstruct`'s recursion invariant over $\Sigma^2\text{-}\mathrm{ROF}(\mathbb{K})$, with Proposition 6.1(2) projecting the final division-free circuit back to $\mathbb{F}$ using $f_{\mathrm{top}} \in \mathbb{F}[\bar{x}]$.
8. **Proposition 6.1(1) (line 88):** Writes *"for a restriction of $f$"*; should say *"for a partial derivative of a restriction of $f$"* (matching line 92), which still has degree $\le 2n$.
9. **Primary-source citations (`PROOF.md` line 26, `TARGET.md` lines 25–27):**
   - `Shpilka–Yehudayoff (2010)` Open Problem 31 is **verified verbatim** from `SY10.pdf` (*"...a sum of read-once formulas, even the sum of two read-once formulas, is still open. Open Problem 31. Give sub-exponential reconstruction algorithm for the sum of a small number [of read-once arithmetic formulas]"*). `PROOF.md` §1 is commendably candid about solving $k = 2$ (not $k \ge 3$), improper (not proper) output, randomized (not deterministic), and requiring degree-$O(\sqrt{n}\log n)$ extension queries over small fields.
   - However, in `Volkovich (COLT 2016, JMLR W&CP 49:1–22)`, the square-root remark for sums of read-once formulas appears in **Section 1.12 (p. 8)** (citing Section 5, Theorem 5, which applies to **proper** / $\Sigma\Pi\Sigma\Pi(k)$ learners, not arbitrary improper circuits), whereas `PROOF.md` line 26 cites *"§6"* and states it without the *proper* qualifier. `TARGET.md` lines 25–27 similarly conflates Section 6 with Section 1.12.

---

## 3. Verification of Surviving Core Components & Adversarial Stress Tests

Every core mathematical pillar was independently verified both analytically and via out-of-tree adversarial scripts (in scratch):

1. **Lemma 2.2 over $\mathbb{F}_2$ (Exhaustive):** Checked all $2^8 = 256$ 3-variable multilinear polynomials over $\mathbb{F}_2$ against explicit structural closure of $\mathrm{ROF}(\mathbb{F}_2)$: exact match on all $256/256$ polynomials ($152$ ROPs, $104$ non-ROPs, $0$ mismatches).
2. **Proposition 3.1 in $\mathrm{char} = 2$ over $\mathrm{GF}(2^{16})$:** Confirmed exact recovery on the explicit $\mathbb{F}_2$ $\Sigma^2\text{-}\mathrm{ROF}$ $f = A_1(\bar{b})(a+1)(b+c) + A_2(\bar{b})(ab + c)$ for **both** Case 3a (Minor $(0,1)$, $v = A_2 \not\equiv 0$, solved via $\mathbb{F}_2$-linear Artin–Schreier solver + causal recurrence) and Case 3b (Minor $(1,2)$, $v \equiv 0$, inseparable Frobenius square root).
3. **Proposition 3.1 edge cases over $\mathbb{F}_p$:** Verified Case 1 ($u \equiv 0$, linear root) and Case 2a ($\Delta \equiv 0$, double root) in addition to Case 2b ($\Delta \not\equiv 0$).
4. **Lemma 4.2 + Proposition 6.1 in $\mathrm{char} = 2$ (Nested divisions + $\mathbb{F}_2$ projection):** Constructed a $\Sigma^2\text{-}\mathrm{ROF}(\mathbb{F}_2)$ on $7$ variables, built a $\times$-Branch A rational circuit over $\mathrm{GF}(2^{16})$ with a **nested division inside a division denominator**, eliminated divisions via Strassen (1973), projected all gates into $16$ $\mathbb{F}_2$-coordinates, and confirmed the $z^0$ output equals $f$ identically while $z^1, \dots, z^{15}$ vanish identically (including at zero-denominator inputs).
5. **Cancellations & Non-Uniqueness (End-to-End):** Verified full reconstruction on an adversarial $n = 8$ $\Sigma^2\text{-}\mathrm{ROF}$ with complete cancellation $\partial_{x_0}\partial_{x_1} \Phi_1 = -\partial_{x_0}\partial_{x_1}\Phi_2 \not\equiv 0$ ($\partial_{x_0}\partial_{x_1} f \equiv 0$ while $x_0, x_1$ remain active) and an $n = 8$ embedding of the non-unique $P_4^{\sqrt{2}}$ family.
6. **Lemma 5.1 & Theorem 5.2 (Combinatorial Completeness):** Independently verified every inequality and LCA case analytically. Stress-tested $150$ randomized deep alternating `(NO-MID-CHILD)` tree pairs (with random $(\times, \times)$ edge cancellations), an explicit $52 \times 52$ transpose pure Case 1 family ($\max \deg_{\overline{G(f)}} = 0$), and an explicit boundary transition family with $t = 4, \ell = 2, 10t = 40$, $\max \deg_{\overline{G(f)}} = 0$, and $|C_1 \cap \mathcal{A}_2| \in \{0, 10, 23, 24, 25, 26, 35, 42\}$ crossing the exact $6t = 24$ boundary between Case 1 and Case 2: **0 counterexamples**, every single instance exposed a giant canonical $\times$-child of size $> 40$.

---

## 4. Audit of `verify.py`

- **Command run:** `.venv/bin/python -W error -u targets/shpilka-2010-sum-rof-reconstruction/verify.py` -> **exit 0, ALL 6 SUITES PASSED 100%**.
- **AST & purity audit:** Imports strictly `itertools`, `random`, `sys` (pure stdlib). Zero `float`, zero `complex`, zero `ast.Div`, zero `ast.Pow`. All arithmetic is exact modular arithmetic over $\mathbb{F}_{10^9+7}$ and $\mathrm{GF}(2^8)$.
- **Non-blocking coverage/implementation notes for hardening during revision:**
  1. `BlackBox.d1` / `BlackBox.d2` (lines 307–320) hardcode fixed offsets `r0=3, r1=7, s0=11, s1=13` rather than randomizing them (in principle vulnerable to an adversarial lifted-oracle denominator $b_i - 3$); randomizing `r0, r1, s0, s1` aligns `verify.py` with `PROOF.md` Lemma 2.3.
  2. `reconstruct_end_to_end` (Suite 6) omits Step 2 (Branch A) and Step 3's `LAGRANGE` branch (adding an extra Step 0e top-level leaf factor rule not listed in `PROOF.md` §5, while Branch A + Strassen is tested standalone in Suite 4).
  3. Suite 2 tests characteristic-2 lifting on a synthetic univariate quadratic rather than an end-to-end $\mathbb{F}_2$ $\Sigma^2\text{-}\mathrm{ROF}$ black box, and Proposition 6.1(2) (projection from $\mathbb{K}$ to $\mathbb{F}$) is not exercised in `verify.py`.

---

## 5. Summary Checklist for Re-Audit

To achieve **PASS** on re-audit, `attack-95` needs to patch:
1. **Prop. 6.2 (lines 119 & 127):** Fix $K := \max(C_0 + 2, 24)$ and the $\log_2 \leftrightarrow \ln$ conversion.
2. **Prop. 6.2 (Eq. 6.1) & §2 (line 35):** Account for the $2\times$/$4\times$ derivative query multipliers in nested $\times$-Branch A calls via the weighted recurrence $\widetilde{T}(n) \le \widetilde{T}(n-1) + 10\,\widetilde{T}(n - \lceil\sqrt{n}/6\rceil) + 2^{C_0 \sqrt{n}\log_2 n}$.
3. **Prop. 3.1 (lines 105 & 121) & §1 remark 2:** Fix the Case 3b ($\mathrm{char} = 2, v \equiv 0$) complexity statement (1 square-root solve per evaluation via $\theta(\bar{y}_1) = \sqrt{w(\bar{y}_1)/u(\bar{y}_1)}$, implemented in $O(\log|\mathbb{K}|)$ squarings over $\mathbb{F}_{2^m}$).
4. **Lemma 4.2 (lines 186 & 200):** Fix the shifted-rank-1 minors characterization ($Z_{A,B}^{\mathrm{minors}} = Z_{A,B}^+ \cup Z_{A,B}^\times$, splitting on $N \equiv 0$ vs $N \not\equiv 0$) and add the $O(n \cdot 2^\ell / |E|)$ union bound ensuring a random $\bar{b}_0$ yields a globally valid partition.
5. **Theorem 1.1 & §§2–6:** Replace uniform sampling over $\mathbb{K}$ with uniform sampling over an explicit finite grid $E \subseteq \mathbb{K}$ of size $\lceil 2^{C_1 \sqrt{n}\log_2 n} \rceil$ so infinite fields are handled rigorously.
6. **Minor slips (§2 above):** Patch the 9 minor rigor/exponent/citation slips (and optionally harden `verify.py` with randomized `d1`/`d2`, char-2 end-to-end $\Sigma^2\text{-}\mathrm{ROF}$ lifting, and Prop. 6.1(2) projection).

---

## Pass-2 Re-Audit (`2026-12-07`, `audit-69`)

**Pass-2 Verdict:** **PASS**

I independently re-audited the patched [`TARGET.md`](./TARGET.md), [`PROOF.md`](./PROOF.md), and [`verify.py`](./verify.py) line by line (still blind to `notes/*`), re-ran the full verifier under `.venv/bin/python -W error -u`, ran an independent AST purity audit, and verified every new inequality and complexity claim out-of-tree. Every single Pass-1 blocker, minor slip, and verifier hardening item has been cleanly and rigorously resolved without introducing any new error.

### Verification of All 5 Pass-1 Blockers

1. **Bug 1 (Prop. 6.2 log conversion & induction closing) — RESOLVED:**
   - `PROOF.md` §6.2 now sets $K := \max(C_0 + 2, 24)$ and $C_1 := 2K + 4$, using the exact identity $2^{C_0 \sqrt{n}\log_2 n} = \exp(C_0\sqrt{n}\ln n)$ so $2^{C_0\sqrt{n}\log_2 n} / F(n) = \frac{1}{A}\exp((C_0 - K)\sqrt{n}\ln n) \le \exp(-2\sqrt{n}\ln n) \le 1/n^2$.
   - The $d = 1$ step uses $e^{-u} \le 1 - \min(u, 1)/2$ (verified valid for all $u > 0$), eliminating the Pass-1 $N_1(K)$ threshold completely: for every $n > N_0 = 400$ and $K \ge 24$, $\frac{11}{n^2} < \min\!\left(\frac{K\ln n}{4\sqrt{n}}, \frac{1}{2}\right)$ holds unconditionally (confirmed out-of-tree across $K \in \{24, 30, 52, 102, 502\}$ and $n \in \{401, \dots, 5000\}$; base-case claim that $24\sqrt{m}\ln m - m\ln 2$ is strictly increasing on $[2, 400]$ with minimum $22.1399 > 22$ at $m=2$ also verified exact).
   - Global union bound at $C_1 = 2K + 4$ verified: $F(n)\cdot O(n^5 \cdot 2^{10\lceil\sqrt{n}\rceil})/|E| + 2n F(n)/|E| = A\cdot O(n^5\cdot 2^{10\lceil\sqrt{n}\rceil})\exp(-(K+4)\sqrt{n}\ln n) \le 2^{-\Omega(\sqrt{n}\log n)}$.
2. **Bug 2 (§2 & Prop. 6.2 nested derivative query multiplier) — RESOLVED:**
   - §2 and §6.2 now explicitly track the oracle query multiplier $q \ge 1$ ($1\times$ restrictions, $2\times$ $\partial_{x_i}$, $4\times$ $\partial_{x_i}\partial_{x_j}$; inductive combination overhead $2q - 2 < 3q$ field ops confirmed exact).
   - Running time $T_{\mathrm{real}}(n, q) \le q\cdot\widetilde{T}(n)$ is proved by induction via the valid coefficient-10 recurrence Eq. (6.1b):
     $$\widetilde{T}(n) := \widetilde{T}(n-1) + 10\,\widetilde{T}\big(n - \lceil\sqrt{n}/6\rceil\big) + 2^{C_0\sqrt{n}\log_2 n},$$
     (crucially exploiting monotonicity of $\widetilde{T}$ under variable stripping and that $2\times$/$4\times$ multipliers occur only on size-$(n-\ell)$ calls), while rational circuit size $S(n)$ cleanly retains the coefficient-5 recurrence Eq. (6.1a) with $S(n) \le \widetilde{T}(n)$.
3. **Bug 3 (Prop. 3.1 & §1 Remark 2 char-2 Case 3b $v \equiv 0$) — RESOLVED:**
   - Prop. 3.1 now explicitly separates separable cases (Case 1, Case 2, char-2 Case 3a: $O(n^2)$ ops, $\le 2n+1$ queries, 0 extra quadratic solves per evaluation) from the characteristic-2 inseparable Case 3b ($u \not\equiv 0, v \equiv 0$), which uses the direct 1-query, $O(1)$-op, 1-scalar-square-root formula $\theta(\bar{y}_1) = \sqrt{w(\bar{y}_1)/u(\bar{y}_1)}$ (unique by injectivity of Frobenius on every char-2 field; computed deterministically over $\mathbb{F}_{2^m}$ via $x \mapsto x^{2^{m-1}}$ in $m - 1 = O(\log|\mathbb{K}|)$ squarings, preserving Theorem 1.1's $2^{O(\sqrt{n}\log n)}\cdot\mathrm{poly}(\log q)$ bit-complexity).
   - §1 Remark 2 and Theorem 1.1 match this statement consistently, and Prop. 3.1's deterministic first-nonzero-minor scan cleanly fixes $B_{\mathrm{pre}}$ before sampling with exact degree $\le 10n + 2$.
4. **Bug 4 (Lemma 4.2 shifted-rank-1 minors & $2^m$-partition union bound) — RESOLVED:**
   - Lemma 4.2 now proves the exact set-theoretic identity $Z_{A,B}^{\mathrm{minors}} = Z_{A,B}^+ \cup Z_{A,B}^\times$ cleanly, and over the function field $L = \mathbb{K}(\bar{x}_{\bar{S}})$ splits on $N(\bar{x}_{\bar{S}}) \equiv 0$ ($+$-Branch A) vs. $N(\bar{x}_{\bar{S}}) \not\equiv 0$ (unique $p_0, q_0 \in L$ yielding $f = PQ + c$ identically).
   - Explicitly proves all three bad-event bounds for uniformly random $\bar{b}_0 \in E^{|\bar{S}|}$ (variable-dropping $\le n^2/|E|$, proper $Z_{A',B'}^+$ $< n^3/|E|$, proper $Z_{A',B'}^{\mathrm{minors}}$ $< n\cdot 2^m/|E|$), giving total error $O((n\cdot 2^m + n^4)/|E|)$.
5. **Bug 5 (Finite sampling grid $E \subseteq \mathbb{K}$ for infinite fields) — RESOLVED:**
   - Theorem 1.1 and §§2–6 now uniformly sample from an explicit finite grid $E \subseteq \mathbb{K}$ of size $|E| = \lceil 2^{C_1\sqrt{n}\log_2 n}\rceil$ ($E = \mathbb{K}$ for large finite fields; deterministic Step 0a interpolation over $\mathbb{F}$ directly for $n \le N_0 = 400$, avoiding $\log_2 1 = 0$ and zero-field-size corner cases), with every Schwartz–Zippel bound expressed rigorously in terms of $|E|$.

### Verification of All 9 Pass-1 Minor Slips

All 9 items from Pass-1 §2 are cleanly fixed: (1) Lemma 2.1(2) uses $\gcd(P, Q) = 1$; (2) Lemma 2.3 ROT error $O(m^4/|E|)$ and Prop. 3.3 `Telescope_Peel` error $O(n^5/|E|)$; (3) Lemma 2.4 $O(n^2 B/|E|)$ in both statement and proof; (4) Prop. 3.1 deterministic scan order and degree $\le 10n + 2$; (5) Prop. 3.2 $O(sn/|E|)$ active-variable bound (correctly including $y'_v = y_{\mathrm{ref},v}$), $2n/|E|$ non-vanishing of $g_Z(\bar{u}, \bar{y}_{\mathrm{other}})$, and $O(2^s n^4/|E|)$ total error; (6) Prop. 3.3 explicit reordering $x_{i_1} \in \mathrm{var}(H)$ and rigorous $O(n^4/|E|)$ lifted-oracle ROT avoidance proof across $\le 2n$ subtrees of $A_1$; (7) §5 recursive invariant over $\Sigma^2\text{-}\mathrm{ROF}(\mathbb{K})$ with Prop. 6.1(2) top-level projection to $\mathbb{F}$; (8) Prop. 6.1(1) *"partial derivative of a restriction of $f$"*; (9) `Volkovich (COLT 2016)` citation corrected in both `TARGET.md` (verbatim quote from Section 1.12, p. 8) and `PROOF.md` (Section 1.12, p. 8, citing Section 5, Theorem 5 for proper / $\Sigma\Pi\Sigma\Pi(k)$ learners).

### Verification of Hardened `verify.py`

- **Command run:** `.venv/bin/python -W error -u targets/shpilka-2010-sum-rof-reconstruction/verify.py` -> **exit 0, `ALL 8 SUITES PASSED 100%!`**
- **Independent AST audit:** Pure stdlib imports strictly `['ast', 'fractions', 'itertools', 'random', 'sys']`; `0` `float`/`complex` literals or identifiers, `0` `ast.Div`, `0` `ast.Pow`.
- **Hardening confirmed:** Randomized finite-difference offsets in `BlackBox.d1`/`d2`; exhaustive irreducibility & primitivity certificate for $\mathrm{GF}(2^{16}) = \mathbb{F}_2[z]/(z^{16}+z^5+z^3+z^2+1)$ (Suite 0); genuine end-to-end $\mathbb{F}_2$ $\Sigma^2\text{-}\mathrm{ROF}$ black-box lifting triggering both char-2 Case 3a & Case 3b + Telescopic Peeling over $\mathrm{GF}(2^{16})$ (Suite 2); $Z_{A,B}^+ \cup Z_{A,B}^\times$ verification + nested-division $\times$-Branch A over $\mathrm{GF}(2^{16})$ -> Strassen -> pure $\mathbb{F}_2$ `{+,*}` circuit projection verified on all $128$ Boolean inputs and over $\mathrm{GF}(2^{16})^7$ incl. zero-denominator points (Suite 4); and exact integer/`Fraction` verification of the coeff-10/coeff-5 Prop. 6.2 recurrences, certified `Fraction` induction checks across 24 $(C_0, n)$ pairs, and DP $n = 1 \dots 600$ (Suite 7).

**Final Audit Status:** **PASS** — ready for promotion per `CHARTER.md`.
