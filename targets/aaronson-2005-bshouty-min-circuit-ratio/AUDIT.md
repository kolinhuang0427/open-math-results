# Adversarial Audit Report: `targets/aaronson-2005-bshouty-min-circuit-ratio`

- **Auditor:** `audit-54` (strictly blind Pro adversarial audit; `notes/` was not accessed in either pass)
- **Target:** Scott Aaronson, *"Oracles Are Subtle But Not Malicious"*, *CCC 2005* / *Theory of Computing* 2(4):67–94 (2006), `arXiv:cs/0504048v1` (`tools/.arxiv_cache/eprint/cs_0504048/subtle.tex`, §8 Problem 3, L1577–1586; companion remark on Problem 4, L1588–1593)
- **Audited Files:** `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `tools/.arxiv_cache/eprint/cs_0504048/subtle.tex`
- **Pass-1 Verdict:** `FAIL` (two localized statement-vs-proof gaps + two minor nits; core proof architecture sound)
- **Pass-2 Final Verdict:** **PASS** *(All Pass-1 gaps and nits cleanly closed; full proof and exact verifier independently verified)*

---

## Executive Summary

After a full two-pass blind adversarial audit, `targets/aaronson-2005-bshouty-min-circuit-ratio/PROOF.md` and `verify.py` **PASS** all mathematical, primary-source, quantifier, and mechanical verification checks.

Theorem 1 unconditionally settles **Aaronson (2005) §8 Problem 3** in the relativization-barrier direction: there exists a single oracle $A \subseteq \{0,1\}^*$ relative to which, under *both* standard oracle-circuit size conventions (fan-in/wire size $\mathrm{size}_W^A$ and unit-cost gate size $\mathrm{size}_G^A$), no worst-case or expected-polynomial-time $\mathsf{BPP}^{\mathsf{NP}^A}$ (hence no $\mathsf{ZPP}^{\mathsf{NP}^A}$ or $\mathsf{P}^{\mathsf{NP}^A}$) algorithm achieves any approximation ratio $\alpha(n) = o(n/\log n)$ for (1) black-box exact learning in $\mathsf{BPP}^{\mathsf{NP}^{A,f}}$, (2) search circuit minimization in $\mathsf{BPP}^{\mathsf{NP}^A}$ (simultaneously on $\langle C_n \rangle$ and $\langle C_n, 0^s \rangle$), or (3) gap-decision circuit minimization in $\mathsf{BPP}^{\mathsf{NP}^A}$. Companion **Proposition 2** (§7) is valid and explicitly leaves Problem 4 open.

---

## 1. Pass-2 Verification of Closed Pass-1 Gaps & Nits

All four issues flagged in Pass 1 were re-audited line-by-line in the patched `PROOF.md` and `verify.py` and are **completely resolved**:

1. **Pass-1 Blocking Gap 1 — Expected-Time Monte Carlo $\mathsf{BPP}^{\mathsf{NP}}$ Reduction & Truncation-Before-Padding Order (`CLOSED`):**
   - Verified `PROOF.md` §2.3 (L50–66) and §5.3 (L317, L327).
   - Syntactic time truncation is now explicitly applied **before** $K^A$/$K^{A,f}$ query padding (avoiding any $\mathbb{E}[T^{c_L+1}]$ moment blowup and guaranteeing worst-case $L_{\mathrm{in}}^d$ runtime on *every* oracle, so stage-$u$ behavior is frozen by $R_u$ while Markov's inequality applies cleanly on the final limit oracle $A$).
   - *Items 1–2 (L57–59):* Truncating $M$ at $20 L_{\mathrm{in}}^{d_1}$ steps yields $\Pr[M \text{ succeeds}] \le \Pr[M_{\mathrm{trunc}} \text{ succeeds}] + 1/20 < 1/400 + 1/20 = 21/400 < 1/10$.
   - *Item 3 (L60–63):* Replacing $\bot$ with a uniform bit (if zero-error $\mathsf{ZPP}$), amplifying via 3-run majority $M^{(3)}$ (expected time $\le 3 L_{\mathrm{in}}^{d_1}$, completeness $\ge 20/27$, soundness $\le 7/27$), and syntactically truncating at $100 L_{\mathrm{in}}^{d_1}$ steps (aborting to $0$) gives $\Pr[M_{\mathrm{trunc}}^A = 1] \ge 20/27 - 3/100 = 1919/2700 > 2/3$ on YES and $\le 7/27 < 1/3$ (even $\le 7/27 + 3/100 = 781/2700 < 1/3$) on NO.
   - Verified exact `Fraction` assertions in `verify.py` Suite 4 (L700–703).
2. **Pass-1 Blocking Gap 2 — Literal Quantifier Mismatch in Theorem 1 Item 2 (`CLOSED`):**
   - Verified `PROOF.md` §5.1 (L255–264), §5.2 (L272, L281–300), and §5.3 (L317, L327).
   - $\mathsf{Search}_0$ and $\mathsf{Search}_s$ are merged into a single mode $\mathsf{Search}$ with $\mathcal{I}_u = \{I_{u,0}\} \cup \{I_{u,s} : 1 \le s \le s_{\mathrm{YES}}\}$ ($|\mathcal{I}_u| \le 9 n_u^2 + 1 < 10 n_u^2$). Stage condition 3 is bumped to `10000` (L272), giving $\mathbb{E}[\max_{I \in \mathcal{I}_u} P_I] < \frac{1}{1024} + \frac{1}{1000} + \frac{10}{256^3} < \frac{1}{400}$ (L299), establishing a single simultaneous $C_n$ at infinitely many $n$.
   - Verified matching updates in `verify.py` Suite 4 (L624, L698–699).
3. **Pass-1 Minor Nit 1 — Header Bit-Length for Powers of 2 (`CLOSED`):**
   - Verified `PROOF.md` §2.2 (L45): header encodes $n - 1$, $V - 1$, and $\mathrm{out}$, each lying in $\{0, \dots, 2^{b_V} - 1\}$ ($\le b_V$ bits), making $6 b_V + 6$ literally exact for all $V \ge n \ge 1$.
4. **Pass-1 Minor Nit 2 — Primary-Source Definition Numbering (`CLOSED`):**
   - Verified `PROOF.md` §1 (L14) now cites `Aaronson Definition 9, subtle.tex L1328–1338` (matching `subtle.tex`'s shared `[theorem]` counter).
5. **Regression Check on Untouched Core (§§3–4, §6–8):** Confirmed zero unintended alterations to Theorem 1, §4.1–4.4 (Lemmas 1, 2a, 2b), §6, or §7.

---

## 2. Component-by-Component Adversarial Audit (All Verified Sound)

### 2.1. Primary-Source Fidelity & Quantifier Order
- **Verbatim match:** Quotes of Problem 3 (`subtle.tex` L1577–1586) and Problem 4 (`subtle.tex` L1588–1593) match the LaTeX source verbatim.
- **Parameter semantics:** Verified against `subtle.tex` L319–335, L396–405, and L1328–1338: $n$ is the input bit-length of $f : \{0,1\}^n \to \{0,1\}$, and $s = s_{\mathrm{YES}}(n) \in \{5n+1, 9n^2\}$ is polynomial in $n$ (so $\log s = \Theta(\log n)$ and $O(n/\log n) = O(n/\log(n+s))$).
- **Diagonalization quantifier order ($\exists A\ \forall M\ \forall \alpha = o(n/\log n)\ \exists^\infty n$):** Verified sound. Fixing $M$ fixes $M'$ and its polynomial time exponent $d$, which fixes $c = 8d + 5$ across all stages $\ell_u = 1, 2, 3, \dots$ with $n_u \ge 2^{\ell_u} \to \infty$. Along this sequence, the size-ratio threshold is $\ge \frac{2 q_u}{9} \ge \frac{1}{72(8d+5)} \frac{n_u}{\log_2 n_u} = \Omega_d(n_u / \log n_u)$, which strictly exceeds any $\alpha(n_u) = o(n_u / \log n_u)$ for all sufficiently large $\ell_u$.

### 2.2. Lemma 1 (Two-Sided Coupling for Adaptive $\mathsf{P}^{\mathsf{NP}}$ Machines) — SOUND
Checked against adaptive queries, direct $A$/$f$ queries, and exponentially branching $\mathsf{NP}^{A,f}$ witnesses:
- $f(x) = C_{\mathrm{big}}^A(x)$ depends solely on $B$, identical in $A_{\mathrm{NO}}$ and $A_{\mathrm{YES}}$ and independent of $(r^*, E)$.
- Length disjointness $n < L^B < 2n < 3n < L^T < 4n$ holds for all $n \ge 256$ with $q \ge 2$ (which forces $n \ge 1040 > 832$).
- At the first differing query index $t^*$, $Q_{t^*}^{\mathrm{NO}} = Q_{t^*}^{\mathrm{YES}}$ deterministically.
  - **Case A ($1 \to 0$):** The lex-first accepting path $w_{t^*}^{\mathrm{NO}}$ on $(A_{\mathrm{NO}}, f)$ must hit a differing entry $T(i, r_i^*, x)$. Crucially, $R_{\mathrm{NO}}(A_{\mathrm{NO}})$ unions over *all* accepting $t \le k$ (not just $t^*$), has size $\le T^2$, and depends solely on $(B, E)$, completely independent of $r^* \sim \mathrm{Unif}((\{0,1\}^{2n})^{s_0})$, giving $\Pr[\text{Case A}] \le T^2 / 2^{2n}$.
  - **Case B ($0 \to 1$):** The lex-first accepting path $w_{t^*}^{\mathrm{YES}}$ on $(A_{\mathrm{YES}}, f)$ must hit a differing entry $T(i, r_i^*, x)$ where $E(i, r_i^*, x) = 1$. Conditioned on $r^* = \rho$, $E$ partitions deterministically into $E_{\mathrm{other}}(\rho)$ and $E_{\mathrm{secret}}(\rho)$; $(A_{\mathrm{YES}}, r^*)$ is a deterministic function of $(B, r^*, E_{\mathrm{other}})$, completely independent of $E_{\mathrm{secret}} \sim \mathrm{Bernoulli}(p)^{\otimes s_0 2^n}$. Since $|X_{\mathrm{YES}}(A_{\mathrm{YES}}, r^*)| \le T^2$, $\Pr[\text{Case B}] \le T^2 p$.
- Direct queries to $A$ are cleanly subsumed as 1-path $\mathsf{NP}$ queries; invalid $K^{A,f}$ queries always reject under both oracles.

### 2.3. Lemma 2a (Adaptive Parity-of-Noisy-Blocks Error Lower Bound) — SOUND
- Duplicate-query elimination preserves the computed function without increasing depth.
- Every leaf $\ell \in \mathcal{L}$ of a deterministic decision tree of depth $\le s_0 q - 1$ satisfies $\sum_i (b_i(\ell) + t_i(\ell)) \le s_0 q - 1$, forcing a leaf-dependent block $i^*(\ell)$ with $b_{i^*}(\ell) + t_{i^*}(\ell) \le q - 1 < K$.
- Rectangle factorization $\{\text{reach }\ell\} = \bigcap_{i=0}^{s_0-1} F_i(\ell)$ is exact for deterministic adaptive trees, preserving conditional independence of $\Omega_{i^*}$ and $\Omega_{-i^*}$ given $\{\text{reach }\ell\}$.
- Because $b < K$, flipping an unqueried $B_{i^*}(j_0)$ is a measure-preserving involution fixing the $b$ queried $B_{i^*}$ bits while flipping $h_{i^*}$, giving prior $\Pr[h_{i^*} = 0 \mid B\text{-queries}] = 1/2$.
- Conditioned on $h_{i^*}$, the $t \le q - 1$ distinct $T_{i^*}$ queries are i.i.d. noisy copies of $h_{i^*}$; exact Bayes rule gives posterior error $\ge \frac{1}{1 + ((1-p)/p)^{|2w-t|}} \ge \frac{1}{1 + ((1-p)/p)^{q-1}} = \frac{p^{q-1}}{p^{q-1} + (1-p)^{q-1}} \ge \frac{p^{q-1}}{2}$ for all $p \in (0, 1/2]$ and $q \ge 1$. Multi-row majority voting cannot evade this bound because total queries to block $i^*(\ell)$ are $\le q - 1$.

### 2.4. Lemma 2b (Multi-Column Stopping-Set Decoupling & Circuit Counting) — SOUND
- **Step 1:** Every $D \in \mathcal{D}$ has at most $S_{\mathrm{or}} = 2nq - 1$ stage-$u$ oracle gates under both $\mathrm{size}_G \le 2nq - 1$ and $\mathrm{size}_W \le 2n^2 q - 1$ (since $L^B \ge n + 1$ and $L^T > 3n$, $(2nq)(n+1) = 2n^2 q + 2nq > 2n^2 q - 1$). Non-stage-$u$ oracle gates have fan-in $< 2n^3 \le R_u$ and return fixed values ($A_{\mathrm{prev}}$ or $0$).
- **Step 2:** Verified exact stopping-set product-measure preservation: if $\Pr[\mathcal{R}_t = R, A_{\mathrm{NO}}|_R = \omega_R] > 0$, tracing steps $1, \dots, t$ on $\omega_R$ deterministically reproduces $(x^{(1)}, Q_1), \dots, (x^{(t)}, Q_t)$ and $\mathcal{R}_t = R$ regardless of $\omega_{\bar{R}}$, so $\{\mathcal{R}_t = R, A_{\mathrm{NO}}|_R = \omega_R\} = \{A_{\mathrm{NO}}|_R = \omega_R\} \times \Omega_{\bar{R}}$. Further conditioning on $\omega_{\mathrm{other}}$ reduces $\mathcal{T}_{D, x^{(t)}}$ to a depth-$(s_0 q - 1)$ tree querying *only* column $x^{(t)}$, yielding $\Pr[G_t \mid \mathcal{F}_{t-1}] \le 1 - \delta$. Measurability of $G_1, \dots, G_{t-1} \in \mathcal{F}_{t-1}$ yields $\Pr[\bigcap_{t=1}^M G_t] \le (1 - \delta)^M$.
- **Step 3:** Exact integer/Bernoulli algebra verified: $r = 1/\delta = 2 n^{c(q-1)} \in \mathbb{Z}_{\ge 2}$, $(1-\delta)^r < (1+\delta)^{-r} \le 1/2$, $c(q-1)\lceil\log_2 n\rceil < \lfloor n/4\rfloor$, $M \ge 2^n / (4n^2)$, $n - \lfloor n/4\rfloor = \lceil 3n/4\rceil$, giving $\lfloor M/r \rfloor \ge 2^{\lceil 3n/4\rceil}/(8n^2) - 1$.
- **Step 4:** Exact circuit count verified under both $\mathrm{size}_G$ ($w_{\mathrm{in}} \le S_G^2 < 4n^4 = W$) and $\mathrm{size}_W$ ($v \le S_W < 3n^3 = V$, $w_{\mathrm{in}} \le 2 S_W < 4n^4 = W$): $|\mathcal{D}| \le V^2 \cdot 17^V \cdot \binom{W+v-n}{v-n} \cdot V^W \le 34^V (2V)^{W+2} \le 2^{20 n^4 \lceil\log_2 n\rceil}$, and $(\star)$ gives $\Pr[\mathcal{E}_{\mathrm{ckt}}] \le 2^{-10} = 1/1024$.

### 2.5. Stage Construction (§4.2, §5), Tightness (§6), and Proposition 2 (§7) — SOUND
- $C_{\mathrm{big}}$ and $C_{\mathrm{small}}$ node/wire counts, exact encoding length $L_{\mathrm{in}} < n^4$, and upper bounds $s_{\mathrm{YES}, G} = 5n+1$, $s_{\mathrm{YES}, W} = 9n^2$ (even for gates + wires) are exact.
- Case 1 ($\mathcal{E}_{\mathrm{hit}}(I)$, independence of $(D_{\mathrm{NO}}, x_0)$ from $r^*$, topological induction on $D_{\mathrm{NO}}$ at $x_0$, $\mathbb{E}[\max_I P_I] < 1/400$) and Case 2 ($\Delta(\omega) \le \Pr_z[\mathcal{E}_{\mathrm{coup}}(I_u) \mid \omega]$, Markov $\Pr[\Delta \ge 1/3] < 3/1000$, $3/1000 + 1/1024 < 1$) are completely airtight.
- Stage non-interference ($n_v > R_u = \max(4 n_u, T_u, 2 n_u^3)$) permanently freezes $M'$, every $K^{A,f}$-query (length $\le T_u \le R_u$), $C_{\mathrm{big}}$, $C_{\mathrm{small}}$, and every $D \in \mathcal{D}_u$.
- Section 6's tightness comparison to Bshouty et al.'s $\varepsilon = n^{-c}$ halving threshold and $(4\varepsilon)^{k/2} < 2^{-n}$ bound is exact.
- Section 7's Proposition 2 (Buss–Hay 1-round census collapse via $U_k, V_k, V_0$) is completely valid and honestly leaves Problem 4 open.

---

## 3. Mechanical & Independent Adversarial Verification (Pass 1 & Pass 2)

1. **Repository verifier (Pass 2 re-run):** `.venv/bin/python -W error -u targets/aaronson-2005-bshouty-min-circuit-ratio/verify.py` exited with code `0` (`PASS`, 7/7 suites).
2. **Independent AST audit of patched `verify.py`:** Confirmed pure stdlib imports `['ast', 'fractions', 'itertools', 'pathlib']`, `0` `ast.Div` nodes, `0` float/complex constants or calls, `0` negative power exponents (`Name:float`/`Name:complex` occur solely in `isinstance(node.value, ...)` checks on lines 970 & 972 inside `suite_7_ast_self_audit`).
3. **Independent in-memory adversarial stress tests (no files left on disk):**
   - *Lemma 2a majority-voting regimes ($q = 4, 5$, depth up to $7$):* Exact `Fraction` DP confirmed `opt_err >= p^(q-1)/2` for `(s0=1,K=5,q=4,p=1/5)` (`13/125 >= 1/250`), `(1,6,5,1/4)` (`5/32 >= 1/512`), `(2,4,3,1/5)` (`1/5 >= 1/50`), `(2,5,4,1/5)` (`1649/15625 >= 1/250`).
   - *Lemma 2b truly random data-dependent stopping set $\mathcal{R}_1$:* Exhaustive exact `Fraction` enumeration of an adaptive 2-query cross-column circuit whose step-1 stopping set $\mathcal{R}_1$ varies randomly between `{0, 1}` and `{0, 2}` confirmed all 16 $\mathcal{F}_1$ atoms obey $\Pr[G_2 \mid \text{atom}] \le 17/18 = 1 - \delta$ and $\Pr[G_1 \cap G_2] = 1/3 \le (17/18)^2$.
   - *Lemma 1 simultaneous Case A + Case B adaptive $\mathsf{P}^{\mathsf{NP}}$ machine (`s0=1, m=3, n=1, p=1/20, T=2`):* Exact enumeration over all $524{,}288$ atoms gave `CaseA = 0.036036 <= 0.5` and `CaseB = 0.001885 <= 0.2`, both strictly nonzero and strictly obeying Lemma 1.
   - *Pass-2 patched inequalities:* Confirmed in exact `Fraction` arithmetic `1/1024 + 1/1000 + 10/256^3 < 1/400`, `1/400 + 1/20 = 21/400 < 1/10`, `20/27 - 3/100 = 1919/2700 > 2/3`, and `7/27 + 3/100 = 781/2700 < 1/3`.

---

## 4. Final Verdict

**PASS** — All mathematical arguments, quantifier orders, primary-source citations, expected-time reductions, and exact mechanical checks in `targets/aaronson-2005-bshouty-min-circuit-ratio/PROOF.md` and `verify.py` are verified sound.
