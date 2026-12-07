# Adversarial Blind Audit: `targets/chandra-1983-nof-exact-n`

- **Auditor:** `audit-77` (strictly blind — read ONLY `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and primary sources `arXiv:2309.06554`, `LIPIcs.ITCS.2024.58`, `arXiv:2504.07006v2`; read ZERO files inside `notes/`).
- **Date (UTC):** 2026-12-07
- **Verdict:** **FAIL (3 localized, repairable mathematical blockers in Section 3 + minor citation/notation cleanup; core Theorems 1–3 and Lemmas 1–4, 6–7 survive adversarial attack intact).**

---

## Executive Summary

The core mathematical architecture of `PROOF.md` is **genuinely strong, novel, and mathematically sound**:
- **Theorem 1** (shell-truncated dyadic replicated-Hamming wrap-corner-free sets $B_m(2^s)$, full corner-free core $B_m^{\mathrm{core}}(2^s)$, exact Markov factorization even for unequal fibers, conditional uniformity Lemma 3, universal $1 - \frac{2(L_0+2)(L_0+1)}{m} - 2 \cdot 2^{-\lfloor m/3 \rfloor}$ bound for $m \ge 128$, strict domination of `HPSSS24` for all $m \ge 126$ / $m' \ge 64$, matching upper bound $\rho_m(q) \le 1 - \frac{1-(1-\delta/q)^m-(\delta/q)^m}{m+1}$, and exact single-level limit $\lim_{k\to\infty}(\alpha^*(k))^{1/\lceil\log k\rceil} = 1/2$) is **100% airtight**.
- **Lemma 4** (Base-$q$ Carry-Lock Lemma) and the core corner-free set / $k$-$\mathrm{PP}_2$ reduction of **Theorem 2** are **sound**, and the **statements** of Theorem 2(1)–(2) hold for all $k \ge 127, N \ge 2$.
- **Lemmas 6–7** (one-sided boundary set $B_m^{(L)}(2^s)$, explicit constant witness $w^*$, self-contained Nisan ROBP PRG proof, and width-$(2^d+1)$ ROBP decomposition) and **Theorem 3** (explicit bottom-chunk carry isolation + Nisan PRG block-shift + top-digit carry fix + NIH Rankin completion) are **mathematically sound**.
- **`verify.py`** passes 7/7 checks under `.venv/bin/python -W error -u` and is AST-pure stdlib (0 `float`, 0 `complex`, 0 `ast.Div`, 0 negative `ast.Pow`; only `math.comb` imported from `math`).

**However, `PROOF.md` cannot pass audit as written** because Section 3 (Lemmas 5 and Theorem 2) contains **three literally false intermediate inequalities / unclosed induction steps** (Blockers 1–3 below), plus wrong `HPSSS24` theorem numbers and a variable collision (`d`) in Section 4.3. All blockers are cleanly repairable without altering the main theorems.

---

## 1. Primary-Source Fidelity & `CHARTER.md` Scope Check

Verified directly against primary sources `arXiv:2309.06554` (`fullpaper.tex`), `LIPIcs.ITCS.2024.58` (ITCS 2024 camera-ready), and `arXiv:2504.07006v2` (`math_version.tex`):

1. **Verbatim quotes in `TARGET.md`:**
   - `2504.07006v2` (`math_version.tex` lines 196–198, 266, 279): **exact verbatim match**.
   - `HPSSS24` (`arXiv:2309.06554` `fullpaper.tex` lines 851–867; identical in `LIPIcs.ITCS.2024.58` pp. 58:20–21):
     - **Open Problem 1:** *"Give a completely explicit protocol that matches the performance of the NOF protocol from Theorem 1."* — **exact verbatim match**.
     - **Open Problem 3:** *"Give a corner-free set construction whose advantage over Rankin's construction improves as $k$ grows."* — **exact verbatim match**.
   - `LIPIcs.ITCS.2024.58` Remark 3 (p. 58:6) indeed adds the $k \to k' := 2^{t-1} + 1$ communication-free reduction; since $k \ge 127 \implies t = \lceil\log k\rceil \ge 7 \implies m' = k' - 1 \ge 64$, comparing against $m' \ge 64$ in Theorem 1(1) is exact.
2. **Scope vs. `CHARTER.md`:**
   - **Open Problem 3** is genuinely resolved: replacing `HPSSS24`'s exponentially decaying saving $c_{k'}/t \sim \frac{2}{t\ln 2}(2/\pi)^{k'} \to 0$ with a saving $1 - \alpha_k^{1/t} = \frac{1}{2} - O(\frac{\log\log k}{\log k}) \to 50\%$ (beating Rankin, `HPSSS24` even with Remark 3, and Green's $35.6\%$ at $k=3,4$) plus proving the matching upper bound $\lim_{k\to\infty}(\alpha^*(k))^{1/t} = 1/2$ is a major structural theorem, not a minor numerical record.
   - **Open Problem 1** is resolved honestly in the **asymptotic regime** ($k \ge k_1$, where $\alpha_k^{\mathrm{expl}} = O((\log k)^4/k) < 1 - c_{k'}$, matching and beating `HPSSS24` Theorem 1 completely explicitly; small $k < k_1$ remain open and are transparently disclosed in `TARGET.md` and `PROOF.md`).
   - Remaining `CFL83` / `2504.07006v2` lower-bound gaps are honestly scoped in Section 6.

---

## 2. Numbered Blockers (Must Fix Before PASS)

### Blocker 1 — Lemma 5(1) Proof (`PROOF.md` lines 258–268): False Rounding Inequality & Unclosed Small-$M$ Induction
Although the **statement** of Lemma 5(1) (`C(k, p, M) <= t' 2^{(t'-1)/2} (p^{t'-1} \log M)^{1/t'} + O(t' k^2 \log\log(M+2) + t' k)` for all $k \ge 3$, $1 \le p \le k - 1$, $M \ge 2$) is true, its written proof on lines 266–268 fails in two places:
1. **Literally false inequality on line 268:** Line 268 claims
   $$p + i 2^{(i-1)/2} (2p)^{(i-1)/i} \big((2p)^{1/i} + (\log d')^{1/i}\big) \;=\; O\!\big(k + (\log\log M)^{1/i}\big).$$
   This is **false** as an asymptotic in $(k, M)$. Counterexample: take $i = 2$, $p = \lfloor k/5 \rfloor$ (so $\lceil \log(k/p) \rceil = 3 = i + 1$), and $\log\log M = k^2$. Then the cross term is $2 \sqrt{2} (2p)^{1/2} (\log d')^{1/2} = \Theta(\sqrt{k} \cdot \sqrt{\log\log M}) = \Theta(k^{3/2})$, whereas the stated RHS is $O(k + (\log\log M)^{1/2}) = O(k)$. Using $2p < 2k/2^i$, one gets $i 2^{(i-1)/2} (2p)^{(i-1)/i} \le O(k^{(i-1)/i})$, so by Young's inequality the cross term is $O(k + \log d') = O(k + \log\log(M + 2))$ — which still fits inside the theorem's $O(t' k^2 \log\log(M+2) + t' k)$ error term, but line 268's stated RHS is false.
2. **Unclosed induction for small $M$ (and induction inside big-$O$):** Lemma 5(1) is quantified over **all** $M \ge 2$, yet lines 266–268 recurse unconditionally on $M_{\mathrm{next}} = (q')^2 d'$ without checking $(q')^2 d' \le M$ and without fixing an explicit inductive constant $C$ outside $O(\cdot)$. For small $M$ (e.g., $M = 2$ and large $k$), the divisibility requirement $2^p \mid q'$ forces $q' \ge 2^p$, so as $p$ doubles toward $k/2$, $(q')^2 d' \ge 2^{\Theta(k)} \gg M = 2$; hence $\log\log((q')^2 d' + 2) = \Theta(\log k) \gg \log\log(M + 2) = 1$, and the recursive term $C i k^2 \log\log((q')^2 d' + 2)$ strictly exceeds $C(i+1) k^2 \log\log(M + 2) + C'(i+1) k$.
   - *Required repair:* Add the small-$M$ base cutoff (e.g., whenever $\log M < 16 k$, run the trivial Equality protocol in $\lceil \log M \rceil + k - 1 \le 17 k$ bits; when $\log M \ge 16 k$, verify $d'_* \ge 4 \implies (q')^2 d' \le M$, so $\log\log((q')^2 d' + 2) \le \log\log(M + 2)$), justify $\log q' \le \log q'_* + p$ explicitly, fix explicit constants $(C_1, C_2)$ in the induction hypothesis, and replace the false $O(k + (\log\log M)^{1/i})$ bound with the true $O(k + \log\log(M+2))$ bound.

### Blocker 2 — Theorem 2 Proof, Steps 1 & 4 (`PROOF.md` lines 280, 301–306): False Small-$N$ Claim $\log N = O(k)$, False Inequality $s < s^* + 1$, and Unjustified $\log\log(M+2) \to \log\log N$
1. **False bound on line 280:** Line 280 states:
   > `d <= d^* + 1 (if s^* >= 2, else \log N = O(k) and the theorem holds trivially by adjusting the O(t k^2) error term), and s < s^* + 1.`
   Solving $s^* = 2^{-(t-1)/2} \alpha_k^{(t-1)/t} (\log N)^{(t-1)/t} < 2$ yields
   $$\log N \;<\; 2^{\frac{t(t+1)}{2(t-1)}} \alpha_k^{-1} \;=\; \Theta\!\left(\frac{k^{3/2}}{(\log k)^2}\right),$$
   which is **not** $O(k)$. Furthermore, when $s^* < 1$, $s = \max(2, \lceil s^* \rceil) = 2 > s^* + 1$, contradicting `s < s^* + 1`.
2. **Missing explicit trivial construction when $s^* < 2$:** Saying "the theorem holds trivially" hides a real trap: a single point $\{0\} \subseteq [N]^{k-1}$ has density $2^{-(k-1)\log N} = 2^{-\Theta(k^{5/2}/(\log k)^2)}$, which is **not** absorbed by $O(t k^2)$! To close $s^* < 2$ validly, one must explicitly exhibit a codimension-$1$ hyperplane such as $\{x \in [N]^{k-1} : x_1 = 0\}$ (corner-free of size $N^{k-2} = N^{k-1} 2^{-\log N}$) and the trivial NOF protocol (Player 1 announces $N - \sum_{i=2}^k x_i$, Player 2 checks equality with $x_1$, costing $\lceil \log N \rceil + 2$ bits), and note $\log N = O(k^{3/2}/(\log k)^2) = O(t k^2)$.
3. **Unjustified $\log\log(M+2) \le \log\log N + O(1)$ on line 302:** When $N = 2$, $M \ge k^4$ gives $\log\log(M+2) = \Theta(\log\log k)$ whereas $\log\log N = 0$. Splitting cleanly on $s^* < 2$ (handled by the hyperplane/trivial protocol) vs. $s^* \ge 2$ fixes this immediately, because $s^* \ge 2 \implies \log N = \Omega(k^{3/2}/(\log k)^2)$ and hence $\log M \le 2s + \log(k^4 d) = O(\log N) \implies \log\log(M + 2) = \log\log N + O(1)$.

### Blocker 3 — Theorem 2 Proof, Step 5 (`PROOF.md` line 308): False Intermediate Coloring Bound (Missing $2^{k-1}$ Factor)
Line 308 states:
> `an (k-1)-dimensional corner-free set A \subseteq [N]^{k-1} implies a corner-free coloring of [N]^{k-1} with c_{k-1}^\angle(N) <= O(k N^{k-1} (\log N) / |A|) colors (covering [N]^{k-1} by random translates of A in [-(N-1), N-1]^{k-1})`

This bound is **false** as $k$ grows (missing a factor of $2^{k-1}$): the translate box $[-(N-1), N-1]^{k-1}$ has size $(2N - 1)^{k-1}$, so a uniform random translate covers a fixed $x \in [N]^{k-1}$ with probability $|A| / (2N - 1)^{k-1} > 2^{-(k-1)} |A| / N^{k-1}$. The probabilistic covering union bound therefore gives
$$c_{k-1}^\angle(N) \;\le\; O\!\left(k \cdot 2^{k-1} \frac{N^{k-1} \log N}{|A|}\right)$$
colors (in `HPSSS24` Appendix A.7, $2^k$ was absorbed into $O(\cdot)$ only because $k$ was fixed, whereas Theorem 2 tracks $k$ explicitly). Taking $\log_2$ converts $2^{k-1}$ into $+(k - 1) = O(k)$, so the final communication complexity bound $D_k(\mathrm{Exact}_N) \le \log(N^{k-1}/|A|) + \log\log N + O(k)$ remains true — **but the false intermediate bound on $c_{k-1}^\angle(N)$ must be corrected**.

---

## 3. Non-Blocking Citation, Notation & Clarity Issues (Fix in Same Revision)

1. **Wrong `HPSSS24` theorem numbers:**
   - `PROOF.md` lines 258 and 382 cite ``HPSSS24` Theorem 5`. In `arXiv:2309.06554`, the explicit Rankin NIH theorem (`\label{thm:nihcomplexities}`) is **Theorem 10** (and in `LIPIcs.ITCS.2024.58`, **Theorem 11**); there is no Theorem 5 in either version (shared counter with Definition/Remark/Observation).
   - `PROOF.md` line 308 cites ``HPSSS24` Theorems 10 & 12`. In `arXiv:2309.06554` Appendix A, NOF $\mathrm{Exact}_N \leftrightarrow c_{k-1}^\angle(N)$ (`\label{thm:nof_equiv_corner_coloring}`, Sec. A.3) is **Theorem 17**, and $c_k^\angle(N) \leftrightarrow r_k^\angle(N)$ (Sec. A.7) is **Theorem 22** (neither Appendix A theorem appears in the ITCS 2024 proceedings version).
2. **Variable collision (`d`) in Section 4.3 (`PROOF.md` lines 318, 386, 396–416):** The symbol $d$ is used simultaneously for the Hamming parity-check dimension ($H \in \mathbb{F}_2^{d \times m}$, $W = 2^d + 1$) and for the number of base-$q$ digits ($q^d \ge N$). Rename one of them (e.g., $d_H$ for Hamming dimension or $D_{\mathrm{dig}}$ for digits, matching `verify.py`).
3. **Minor notation slips:**
   - Line 11 defines $[m] := \{0, \dots, m-1\}$, yet lines 238, 403 (`[m] \times [b_\ell]`), and 412 (`\sum_{j \in [m] \setminus \{a\}}`) use $[m]$ for $\{1, \dots, m\}$.
   - Symbol $\alpha_k$ is defined twice with slightly different values on line 62 ($\sup_{s\ge 2}\log(2^{s(k-1)}/|B_{k-1}(2^s)|)$) and line 68 ($\log(1/\rho_{\mathrm{lb}}(m))$).
   - Line 412 references $P_0$ in Section 4.3 without explicitly writing $P_0 := x = (x_1, \dots, x_m)$ on line 399.
   - Line 382 uses Lemma 5 with $p = 1$ for bounded $k$ without mentioning the 0-cost CFL reduction from NOF $\mathrm{Exact}_N$ to NIH $k$-$\mathrm{PP}_1^{\mathrm{cc}}(k^2 N)$.
4. **Threshold clarity in Theorem 3 / Section 4.3 (line 382):** While $\widetilde{\varepsilon}_m < 1/4$ (giving $b \ge 1$) holds at $k_0 = 3001$, at $k = 3001$ one still has $\alpha_k^{\mathrm{expl}} \approx 6000 > 1$. Independent calculation confirms $\alpha_k^{\mathrm{expl}} < 1$ (and hence strictly beating Rankin and `HPSSS24` Theorem 1) kicks in around $k_1 = 2^{28}$ ($\alpha_{2^{28}}^{\mathrm{expl}} \approx 0.7355$, $(\alpha_{2^{28}}^{\mathrm{expl}})^{1/28} \approx 0.9891$). Theorem 3's literal statement holds because $O(\frac{\log\log k}{\log k})$ absorbs bounded $k$ via explicit Rankin, but clarifying $k_0$ vs. the crossover $k_1$ avoids misleading readers into thinking $k = 3001$ already beats Rankin explicitly.

---

## 4. Detailed Verification Audit (What Passed Adversarial Attack)

### Section 2 (Lemmas 1–3 & Theorem 1) — ALL PASS
- **Lemma 1:** Checked all three $\delta$-cases ($\delta = 2^{s-1}$, $1 \le \delta < 2^{s-1}$, $2^{s-1} < \delta \le 2^s - 1$), modular quotient parity invariance ($2 \mid 2^r$ for $r \ge 1$), and $W_r$-membership of all $m+1$ corner points including $P_{b^*}$ and $P_{a_0}$. Zero wrap-corners in $B_m(2^s)$, zero $\mathbb{Z}_{2^s}^m$-corners in $B_m^{\mathrm{core}}(2^s)$.
- **Lemma 2:** Verified exact Markov product $(1 - p_e(m, d))^{r_0}$ and spanning of $\mathbb{F}_2^d \setminus \{0, z\}$ for $d \ge 2$. Independently verified exact equality on **unequal fibers** $(m, d) \in \{(7, 2), (8, 2)\}$ across multiple scales $s \in \{2, 3, 4\}$ (note `verify.py` only tested unequal fibers at $s = 2$, which has just 1 scale).
- **Lemma 3:** Verified $r = 2$ edge case ($J_2 = \{1, \dots, m\}$, $\mathrm{Bin}(m, 1) = m \ge j_{\max}$ gives trivial upper bound $\ge 1$), subspace-avoidance spanning bound $j_{\max} = K \cdot 2^{d-1}$, and exact conditional uniformity $\Pr[E^{(r)} \mid W_r, |J_r| < j_{\max}] = p_e(m, d)$.
- **Theorem 1(1):** Verified universal closed form for all $m \ge 128$ (including power-of-two jumps $m = 128, 129, 256, 257$, and checked all intermediate inequalities in Python for every $m \in [128, 10000]$). Re-derived the Fourier series of $\frac{E_{m'}}{2(m')!}$ from scratch and confirmed $\frac{E_{m'}}{2(m')!} < (2/3)^{m'} < 10^{-11}$ for $m' \ge 64$. Verified exact rational minimum on $[126, 600]$ is at $m = 126$ ($d = 4, r_0 = 8$) with value $0.5002368\dots \ge 0.5002 > 1/2 + 1/10000$.
- **Theorem 1(2)–(3):** Verified double-counting upper bound for all $q \ge 2$ and hypercube fiber bound for even $q$, and exact limit $\lim_{k\to\infty}(\alpha^*(k))^{1/\lceil\log k\rceil} = 1/2$.

### Section 3.1 (Lemma 4) — PASS
- Verified induction on $j = 0, \dots, d-1$ for both $D > 0$ and $D < 0$, handling negative $\Delta_j$ via $\delta = \Delta_j \bmod q \in \{0, \dots, q-1\}$, and nontrivial $k$-$\mathrm{PP}_2$ construction $y(P_r) = \|v(P_0) + r b\|_2^2$ with $\|b\|_2^2 > 0$.

### Section 4 (Lemmas 6–7 & Theorem 3) — ALL MATHEMATICALLY SOUND
- **Lemma 6:** Verified all three $\delta$-ranges including the sharp boundary $\delta = 2^s - 2^{s-L}$ ($\delta' = 2^{s-L} \in [2^{s-L}, 2^{s-L+1})$ for $r = L - 1$), the bound $\widetilde{\varepsilon}_m \le 4(L_0+1)^2/m$, and explicit constant witness $w^* \in B_m^{(L)}(2^s)$. Independently verified Lemma 6(1) exhaustively on $(m, d, L, s) = (6, 2, 2, 2)$ and $(6, 2, 3, 3)$ (262,144 tuples, 0 violations).
- **Lemma 7:** Verified every step of the self-contained Nisan ROBP PRG proof ($\ell_\infty$ submultiplicativity, pairwise independence of $\mathcal{H}_u$ over $\mathbb{F}_{2^u}$, variance $\le \frac{1}{4} 2^{-u} \le 2^{-u}$, Chebyshev + union bound over $2^{T-t} W^3$ events, induction $\mathrm{err}_T \le (2^T - 1) W^2 \eta$, final bound $2^{T+2} W^3 2^{-u/3}$) and exact width-$(2^d + 1)$ ROBP decomposition with $N_{\mathrm{robp}} \le L m \le 2 L m$. Independently implemented Nisan's $G_1$ over $\mathbb{F}_{16}$ (exact equality) and $G_2$ over $\mathbb{F}_8$ (within bound).
- **Theorem 3:** Verified Step 1a bottom-chunk carry isolation ($B_{\mathrm{bot}} \mid q$ preserves mod-$B_{\mathrm{bot}}$ residues, leaving $r_a^{(j)} \le B_{\mathrm{bot}} - 2$), Step 1b zero-carry-leak addition into top $L$ bits, Step 2 top-digit carry bound $c_{d,a} \in \{0, 1\}$ and exact replacement by $w^*$, Step 3 player views and YES/NO correctness for all inputs in $[N]^k$ (including $x'_a < 0$ or $x'_a \ge q^{d+1}$ caught by the 1-bit range check), and communication cost accounting.

### Verifier Audit (`verify.py`) — PASS (Pure Stdlib, Exact Arithmetic)
- Executed `.venv/bin/python -W error -u targets/chandra-1983-nof-exact-n/verify.py`: **exit code 0, 7/7 checks PASSED**.
- AST inspection confirmed: imports are strictly `fractions.Fraction`, `itertools.{combinations, product}`, `math.comb` (pure integer), `random`; **0 `ast.Div`**, **0 `float`**, **0 `complex`**, **0 negative `ast.Pow`**.
- Coverage observation (non-blocking): `verify.py` Check 1 only tests unequal fibers at $s = 2$ (single scale), and Check 7 Part C samples $\tau$ uniformly via `rng` rather than evaluating Nisan's $\widetilde{G}_T(S)$ (both gaps were independently tested by the auditor and passed).

---

# Adversarial Blind Audit — Pass-2 Re-Verification: `targets/chandra-1983-nof-exact-n`

- **Auditor:** `audit-82` (strictly blind — read ONLY `CHARTER.md`, `TARGET.md`, `PROOF.md`, `AUDIT.md`, `verify.py`, and primary sources `arXiv:2309.06554` / `LIPIcs.ITCS.2024.58`; read ZERO files inside `notes/`).
- **Date (UTC):** 2026-12-07
- **Verdict:** **FAIL (narrow localized failure in patched Lemma 5(1) lines 274, 276, 286 — 2 literally false inequalities at $p = 1$ / $i = 1$, repairable by a 4-character edit; Blockers 2 & 3, all §3 polishes, Theorems 1–3, and `verify.py` are otherwise 100% verified and airtight).**

---

## 1. Status of Prior Blockers & Polishes

| Item | Pass-2 Status | Summary |
|---|---|---|
| **Blocker 1** (Lemma 5(1), `PROOF.md` §3.2) | **FAIL (residual 2-line defect)** | Architecture (`(C_1, C_2) = (2, 17)`, base case $t'=1$, small-$M$ cutoff $\log M < 16k$, $d'_* > 8$, $\log q'_* > 4p$, $\log q' < \log q'_* + 1$, $M_{\mathrm{next}} < M$, $+(k-1)$ mismatch bits, Young's inequality $i(k+2+\log d') < 2k^2 \log\log(M+2)$) is sound, **but two newly introduced intermediate inequalities on lines 274/276 and 286 are literally false at $p = 1$ and $i = 1$** (details in §2 below). |
| **Blocker 2** (Theorem 2 Steps 1 & 4, `PROOF.md` §3.3) | **PASS** | Clean $s^* < 2$ vs. $s^* \ge 2$ split verified algebraically and via parameter sweep: $s^* < 2 \implies \log N < 2^{\frac{t(t+1)}{2(t-1)}}\alpha_k^{-1} = 2^{t/2}\cdot 2^{\frac{t}{t-1}}\alpha_k^{-1} \le 4\sqrt{k}\,\alpha_k^{-1} \le 4 k^{3/2} \le t k^2$ (since $2^{1/2 + t/(t-1)} \le 2^{5/3} < 4$ for $t \ge 7$ and $\alpha_k \ge (1 - 2^{-(k-2)})/(k\ln 2) \ge 1/k$); explicit hyperplane $A = \{x_1 = 0\}$ ($|A| = N^{m-1}$) and $\lceil \log N \rceil + 2$-bit NOF protocol verified; $s^* \ge 2 \implies s^* \le s < s^*+1$, $d \le d^*+1$, $d^* > 2^{t/2 + 1/(t-1)} > \sqrt{k} > 11$, $2s < 3s^* < 3\log N$, $4\log k \le 4t < 2\cdot 2^{t/2+1} < 2\log N$, $d < 2d^* < 2\log N$, $\log M < 6\log N \implies \log\log(M+2) \le \log\log N + 4$; Step 4 exponent and rounding terms exact. |
| **Blocker 3** (Theorem 2 Step 5, `PROOF.md` §3.3) | **PASS** | Translate box $[-(N-1), N-1]^{k-1}$ size $(2N-1)^{k-1} < 2^{k-1} N^{k-1}$, covering probability $> 2^{-(k-1)}|A|/N^{k-1}$, coloring bound $c_{k-1}^\angle(N) \le O(k \cdot 2^{k-1} N^{k-1}(\log N)/|A|)$, and absorption of $2^{k-1}$ into $+(k-1) = O(k)$ in $D_k(\mathrm{Exact}_N)$ are exact. |
| **§3 Polishes & Citations** | **PASS** | Verified `HPSSS24` citations (`arXiv:2309.06554` Thm 10 / `LIPIcs.ITCS.2024.58` Thm 11; Appendix A Thms 17 & 22); $D_{\mathrm{dig}}$ cleanly resolves all Section 4.3 `d`-collisions; $\alpha_{\mathrm{exact}}(k) \le \alpha_k$ cleanly distinguished (line 62); `P_0 := x` explicitly defined (line 429); zero `[m]`-for-`{1,...,m}` slips remain in `PROOF.md`; zero-cost `CFL83` reduction (line 412) verified to satisfy $\max y_a - \min y_a \le (k-1)^2(N-1) < k^2 N$ for all $k \ge 3, N \ge 2$; $k_0 = 3001$ vs. crossover $k_1 \approx 2^{28}$ verified numerically (exact permanent crossover at $k_1 = 234{,}880{,}997 \approx 2^{27.81}$). |
| **`verify.py` & AST Purity** | **PASS** | Re-ran `.venv/bin/python -W error -u targets/chandra-1983-nof-exact-n/verify.py`: exit code 0, 7/7 checks PASSED (`min_lb = 0.5002368... >= 0.5002` at $m = 126$). Independent AST check confirmed `0` `ast.Div`, `0` `float`/`complex` literals or calls, `0` negative `ast.Pow`, pure stdlib (`fractions.Fraction`, `itertools.{combinations,product}`, `math.comb`, `random`). |

---

## 2. Residual Blocker (Must Fix Before PASS)

### Residual Blocker B1a — Literally False Inequalities in Patched Lemma 5(1) (`PROOF.md` lines 274, 276, 286)

1. **Lines 274 & 276 (False at $p = 1$, with explicit Subcase-B counterexample):**
   - Line 274 writes:
     > `so $\log q'_* > 4p \ge 4$ and $q'_* > 2^{4p} \ge 16 \cdot 2^p$.`
   - Line 276 writes:
     > `From $q'_* > 16 \cdot 2^p$ we get $q' < \frac{17}{16} q'_* < 2 q'_*$, hence $\log q' < \log q'_* + 1 = \frac{\log M}{d'_*} + 1 < \frac{\log M}{8} + 1$.`
   - **Why it is literally false:** At $p = 1$, $2^{4p} = 2^4 = 16$, whereas $16 \cdot 2^p = 32$, so $2^{4p} \ge 16 \cdot 2^p$ fails ($16 < 32$). Moreover, inside Lemma 5(1)'s own hypotheses (`k >= 3, 1 <= p <= k - 1, M >= 2`; note Theorem 3 line 412 explicitly invokes Lemma 5(1) at $p = 1$), take $k = 3$, $p = 1$ ($t' = 2$, $i = 1$), and $M = \lceil 2^{48.2} \rceil$ (Subcase B: $\log M \ge 48 = 16 k$). Direct evaluation gives
     $$d'_* \approx 9.8184, \qquad \log q'_* \approx 4.9092, \qquad q'_* \approx 30.0475 < 32 = 16 \cdot 2^1,$$
     $$c = \lceil q'_*/2 \rceil = 16, \qquad q' = 32 > 31.9255 \approx \frac{17}{16} q'_*.$$
     Thus **all three** inequalities $2^{4p} \ge 16 \cdot 2^p$, $q'_* > 16 \cdot 2^p$, and $q' < \frac{17}{16} q'_*$ fail concretely in Subcase B.
   - **Exact repair:** For all $p \ge 1$, $2^{4p} = 2^{3p} \cdot 2^p \ge 8 \cdot 2^p$, so $q'_* > 2^{4p} \ge 8 \cdot 2^p$ (line 274), which yields $q' < q'_* + 2^p < \frac{9}{8} q'_* < 2 q'_*$ (line 276) and preserves $\log q' < \log q'_* + 1$ and every downstream step unchanged.

2. **Line 286 (False strict inequality at $i = 1$):**
   - Line 286 writes:
     > `From $2p < k / 2^{i-1}$, we have $2^{(i-1)/2} (2p)^{(i-1)/i} < 2^{(i-1)(2-i)/(2i)} k^{(i-1)/i} \le k^{(i-1)/i}$ for every integer $i \ge 1$.`
   - **Why it is literally false:** At $i = 1$, the exponent $(i - 1)/i$ is $0$, so both sides equal $1$ and strict `<` fails ($1 < 1$).
   - **Exact repair:** Replace `<` with `$\le$` (strict `<` holds for $i \ge 2$; only `$\le$` is needed by the subsequent weighted AM-GM step).

---

## 3. Full-Proof Spot-Check Confirmation

Re-audited Sections 1, 2, 3, 4, 5, and 6 end-to-end (including all edge cases $m = 6, 126, 128, 550, 3000$, $s = 2$, $r = 2$, $k = 3, 127, 3001, 2^{28}$, $N = 2$, negative $D$ in Lemma 4, and carry/range bounds in Theorem 3 Steps 1–3 and the `CFL83` reduction). **No other mathematical or notational defects were found anywhere in `PROOF.md`, `TARGET.md`, or `verify.py`.** Once the two localized edits in Lemma 5(1) lines 274, 276, and 286 are made, the entire proof is ready to PASS.

---

# Adversarial Blind Audit — Pass-3 Final Verification: `targets/chandra-1983-nof-exact-n`

- **Auditor:** `audit-82` (strictly blind — read ONLY `CHARTER.md`, `TARGET.md`, `PROOF.md`, `AUDIT.md`, `verify.py`, and primary sources; read ZERO files inside `notes/`).
- **Date (UTC):** 2026-12-07
- **Verdict:** **PASS (all prior blockers `B1`–`B3`, Residual Blocker `B1a`, and all §3 polishes are completely resolved; Theorems 1–3, Lemmas 1–7, `TARGET.md`, and `verify.py` are verified mathematically sound and publication-grade).**

## Pass-3 Verification Summary

1. **Residual Blocker `B1a` (`PROOF.md` lines 274, 276, 286) — RESOLVED:**
   - Line 274 now proves $q'_* > 2^{4p} = 2^{3p} \cdot 2^p \ge 8 \cdot 2^p$ (valid for all integers $p \ge 1$).
   - Line 276 now deduces $q' < q'_* + 2^p < \frac{9}{8} q'_* < 2 q'_*$ and $\log q' < \log q'_* + 1 = \frac{\log M}{d'_*} + 1 < \frac{\log M}{8} + 1$ (valid for all $p \ge 1$, including the previous $k = 3, p = 1, M = \lceil 2^{48.2} \rceil$ counterexample).
   - Line 286 now states $2^{(i-1)/2} (2p)^{(i-1)/i} \le 2^{(i-1)(2-i)/(2i)} k^{(i-1)/i} \le k^{(i-1)/i}$ for every integer $i \ge 1$ (with equality at $i = 1$, and strict inequality for $i \ge 2$). Verified across all $(k, p, M)$ regimes with zero failures.
2. **Mechanical Verification (`verify.py`) — PASS:** Re-executed `.venv/bin/python -W error -u targets/chandra-1983-nof-exact-n/verify.py` (exit code 0, 7/7 checks PASSED; AST-pure stdlib with `0` `ast.Div`, `0` `float`/`complex`, `0` negative `ast.Pow`).
3. **Final Sign-off:** `targets/chandra-1983-nof-exact-n` clears blind Pro Gate 4 audit with **PASS** (`written proof, internally audited`, paired with exact rational/integer `verify.py` certification of key combinatorial and algebraic lemmas).
