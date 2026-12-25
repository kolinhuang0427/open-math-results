# Adversarial Audit Report: `gimbert-0712.1765-perm-improv-lb`

- **Auditor:** `audit-1` (strictly blind Pro audit; read only `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and primary sources `arXiv:0712.1765` / LMCS 5(2:9) 2009 VoR PDF)
- **Date (UTC):** 2026-12-25 (updated post-fix re-audit)
- **Verdict:** **`PASS`**

## Executive Summary

The **mathematical construction, proof, and exact verifier are sound, complete, and independently verified**: the normalized SSG family $\{G_n\}_{n \ge 1}$ with $|V_R(G_n)| = 2n^2 + 16n + 5$, $|V(G_n)| = 2n^2 + 23n + 12$, and encoding bit-size $\Theta(n^3)$ forces every valid execution of Gimbert–Horn's Algorithm 2 from $f_0$ (independent of all tie-breaking on Line 6) to execute at least $9 \cdot 2^n - 8 = 2^{\Omega(\sqrt{|V_R|})} = 2^{\Omega(|G_n|^{1/3})}$ loop iterations, refuting polynomiality and faithfully settling the verbatim open question of Gimbert–Horn (2009).

### Re-Audit Verification of Fixes (`NEEDS_FIX` $\to$ `PASS`)
All four required fixes (plus the recommended `verify.py` Suite 3 hardening and docstring cleanup) were verified directly via complete `git diff` inspection, full re-read of `PROOF.md` L125–255, and live re-execution of `verify.py`:
1. **Phase B (`PROOF.md` L160–176):** Fixed $\pi_{R1}^B(r_{i-1}) = c_{\min(B_{>i} \cup \{n+1\})}$ (since $i \notin B$), correcting $V_1(r_j) = W_{i-1} - W_j - 1 + U$, $V_1(b_j) = W_{i-1} - 1 + U$, $V_1(c_j) = W_{i-1} - W_{j-1} + U$ ($1 \le j < i$), $V_1(y) = W_{i-1} - W_0 + U$ (all $i \ge 1$), the $b_j$ gap ($+1$), and all downstream inequalities including $-2 + U < -1 + U$ at $j = i - 1$.
2. **Lemma 1(1) (`PROOF.md` L33):** Restricted the $1$-step $V_R$ bound to $v \in V_{\mathrm{Max}} \cup V_R$, then handled $w_{\min}$ explicitly via $\mathrm{val}(w_{\min}) = \min(\mathrm{val}((s_0, a_0)), 1) = \mathrm{val}((s_0, a_0)) \in [\lambda, 1 - \varepsilon/2]$.
3. **Phase A (`PROOF.md` L132, L137, L147):** Fixed $0 \le j \le 2i + 1$, added the $i = n, j \in \{2n, 2n + 1\}$ case in item 5, and changed $j < 2\ell$ to $j \le 2\ell$ (explicitly covering $\ell = i, j = 2i$).
4. **Lemma 2 (`PROOF.md` L105) & Section 4 (`PROOF.md` L130, L164, L190, L234):** Removed dangling `Lemma 3` reference and explicitly verified both lower ($V_1(s) \ge -W_{n-1} - 4n > -(M - 1)$) and upper ($V_1(s) \le M - 1$) bounds across all four phases A–D.
5. **`verify.py` hardening:** Cleaned docstring and extended Suite 3 to assert all closed-form $V_1$ identities and $|V_1| \le M - 1$ across all four phases A–D on all $2^n$ subsets ($n = 1..4$). Live re-run of `.venv/bin/python -B -W error -u targets/gimbert-0712.1765-perm-improv-lb/verify.py`: `EXIT=0`, Suites 1–4 `ALL_CHECKS_PASSED` (AST-clean).

Zero remaining defects; ready for Gate 3 novelty verification (`@watch-1`).

---

## 1. Primary-Source Verification (`arXiv:0712.1765` & *LMCS* 5(2:9) 2009 VoR PDF)

Checked directly against `SSG_gimbert_horn.tex` (`https://arxiv.org/e-print/0712.1765`) and the VoR PDF (`https://lmcs.episciences.org/1119/pdf`, pp. 13–17):
- **Verbatim open question:** Matches *LMCS* 5(2:9) 2009 Section 4.2 (p. 14) verbatim: *"On the other hand, we do not know any non-trivial lower bound on the number of loops in a run of the permutation-improvement algorithm: it may be polynomial."* (Restated in Conclusion, p. 16.)
- **Arbitrary rational transition probabilities:** Verified allowed by Section 1.1 (p. 3): $\delta : V_R \to V \to [0, 1]$ is any distribution with bit-length $|\delta|$ (Introduction p. 2, Proposition 2.2 p. 7, Figures 3 & 6). Not restricted to $1/2$–$1/2$ binary random vertices.
- **Normalised SSG definition (Section 1.3, p. 5):** Target $\target$ is the unique vertex of value $1$; sink $\sink$ is the unique vertex of value $0$; $k = |V_R|$ counts non-sink random vertices (with $\vv_0 = \sink$, $\vv_{k+1} = \target$).
- **Algorithm 2 (Section 4.2, p. 14):**
  - Line 1: `Pick a live permutation f;` (any live initial permutation $f_0$ is valid).
  - Line 3: `if f is self-consistent in G then return sigma_f and tau_f;`
  - Line 6: `else replace f with a live and self-consistent permutation in G[sigma_f];` (verified Line 6 verbatim on p. 14 of the VoR PDF; arbitrary valid choice $g$ is allowed).
- **Internal reference numbers:** Definition 2.1 (`DetAtt`), Definition 3.2 (self-consistency), Definition 3.3 (liveness), and Lemma 3.7 (`lem:correctness`) all match the VoR numbering exactly.
- **No quantifier drift:** Refuting polynomiality requires exhibiting a polynomial-bit-size family of normalized SSGs and valid initial live permutations $f_0$ forcing super-polynomial loop counts under *every* valid execution of Line 6. `PROOF.md` achieves $9 \cdot 2^n - 8 = 2^{\Omega(\sqrt{|V_R|})} = 2^{\Omega(|G_n|^{1/3})}$ uniformly across all tie-breaking rules, with clear disclosure of the $|V_R| = \Theta(n^2)$ and bit-size $\Theta(n^3)$ parameters.

---

## 2. Step-by-Step Adversarial Proof Audit

### Section 1: Reduction Lemma 1 (`PROOF.md` lines 13–62)
- **Defect 2 (must fix, Lemma 1(1), lines 35–36):**
  > *"Hence every play from any $v \in V \setminus \{\odot, \otimes\}$ visits some $r \in V_R$ in at most $1$ step and reaches $\odot$ with probability at least $\lambda$ and $\otimes$ with probability at least $\varepsilon/2$ at the very next step."*
  - **False for $v = w_{\min}$:** Since $E(w_{\min}) = \{(s_0, a_0), \odot\}$, a play choosing $w_{\min} \to \odot$ never visits $V_R$ and reaches $\otimes$ with probability $0$.
  - **Fix:** State that every play from $v \in V_{\mathrm{Max}} \cup V_R$ visits $V_R$ in at most $1$ step and reaches $\odot$ (resp. $\otimes$) with probability $\ge \lambda$ (resp. $\ge \varepsilon/2$) at the next step, giving $\lambda \le \mathrm{val}(v) \le 1 - \varepsilon/2$ for all $v \in V_{\mathrm{Max}} \cup V_R$; then deduce $\mathrm{val}(w_{\min}) = \min(\mathrm{val}((s_0, a_0)), 1) = \mathrm{val}((s_0, a_0)) \in [\lambda, 1 - \varepsilon/2]$.
- **Lemma 1(2)–(5):** Verified completely sound. Every permutation $f$ is live in $G(M)$ and $G(M)[\sigma]$ (since $\delta(r)(\odot) \ge \lambda > 0$); `DetAtt` places $s \in W_f[\max_a f((s,a))]$ with unique attracting move $(s, \pi_f(s))$ and $w_{\min} \in W_f[f((s_0,a_0))]$ with unique trapping move $(s_0, a_0)$; $\phi_f = \mathrm{val}_{\sigma_f} = \frac{\lambda C}{1 - \gamma} + \lambda Q_\gamma^{\pi_f}$ everywhere; and strict uniqueness of $\arg\max_{a \in A_s} Q_\gamma^{\pi_f}(s, a)$ forces $\pi_g(s) = a^*_s$ independent of all tie-breaking on Line 6.

### Section 2: MDP $M_n$ and Size Counts (`PROOF.md` lines 65–92)
- Verified exact state count $|V_{\mathrm{Max}}| = 7n + 4$, $|V_{\mathrm{Min}}| = 1$, $|V_R| = 2n^2 + 16n + 5$, $|V| = 2n^2 + 23n + 12$.
- Verified $r_{\min} = -W_{n-1} - 4n$, $r_{\max} = W_n$, $C = W_{n-1} + 4n + 1 \implies r' \in [1, R_{\mathrm{hi}}]$.
- Verified every transition probability denominator/numerator (including $\gamma q = \frac{D-1}{DM}$ and $\gamma(1-q) = \frac{(D-1)(M-1)}{DM}$, since $M = W_n < R_{\mathrm{hi}}$) is bounded by $2 D R_{\mathrm{hi}} = 2^{O(n)}$, so total bit-size is $\Theta(n^3)$. **Sound.**

### Section 3: Policies $\mathcal{P}_n$ and Lemma 2 (`PROOF.md` lines 95–135)
- Verified acyclicity (modulo $(b_k, b_k)$ self-loops) for all four families $\pi_j^B, \pi_{R1}^B, \pi_{R2}^B, \pi_{R3}^B$.
- Verified hitting-time second-moment bound $\mathbb{E}[G_k^2] = (1-q)(2-q)/q^2 \le 2M^2$, $M = (10n+4)2^n \ge 28n > 7n+3 = L$ for all $n \ge 1$, $\mathbb{E}[\tau(\tau-1)/2] \le (n+1)^2 M^2$, $|r(u, a)| \le M$, Bernoulli's inequality $1 - \gamma^t \le t\varepsilon$, yielding $|V_\gamma^\pi - V_1^\pi| \le \frac{1}{16M}$ and $|Q_\gamma^\pi - Q_1^\pi| \le \frac{1}{8M}$.
- Verified integer quantization: $Q_1^\pi(s, a) \in \frac{1}{M}\mathbb{Z}$, so any nonzero $\gamma = 1$ gap is $\ge \frac{1}{M}$ and gives a $\gamma$-gap $\ge \frac{3}{4M} > 0$.
- **Defect 4 (must fix, line 125 & Section 4):** Line 125 cites `(verified explicitly in Lemma 3 below: $\max |V_1^\pi| = M - 1$)`, but there is **no Lemma 3** in `PROOF.md`. Furthermore, Phase B never states/checks $|V_1(s)| \le M - 1$, and Phases A, C, D only verify $V_1(s) \le M - 1$ without checking the lower bound $V_1(s) \ge -(M - 1)$ (which holds easily because $V_1(b_k) \ge 0$ in all phases implies $V_1(f_k) \ge -W_{n-1} - 4n > -(M - 1)$, and $V_1(x), V_1(r_k), V_1(c_k) \ge -1$). Replace the dangling reference and include the two-sided check across all four phases.

### Section 4: Undiscounted Values and Transitions (`PROOF.md` lines 138–266)
- **Phase A ($\pi_j^B$, lines 140–171):**
  - Closed-form $V_1$ values and items 1–6 verified exact.
  - **Defect 3 (must fix, lines 150, 155, 165):**
    - Line 165 writes `for any $\ell \notin B$ and any $j \le 2i$ with $j < 2\ell$`. This **omits $\ell = i, j = 2i$** (the exact step $\pi_{2i}^B \to \pi_{2i+1}^B$ where $b_i$ switches from $d_{2i-1}$ to $d_{2i}$). The inequality $Q_1(b_\ell, d_{\min(j, 2\ell)}) \ge V_1(b_\ell) + 1$ holds for all $j \le 2\ell$ (at $j = 2\ell \ge 2$, $\min(j-1, 2\ell) = 2\ell - 1$ and $\min(j, 2\ell) = 2\ell$, gap $= 1$). Change `j < 2\ell` to `j \le 2\ell`.
    - Line 150 header says `for $0 \le j \le 2i$` although items 1–7 also cover $j = 2i + 1$ ($\pi_{2i+1}^B \to \pi_{R1}^B$); change to `for $0 \le j \le 2i + 1$`.
    - Line 155 item 5 says `stays at $\pi_{2n}^{\{1,\dots,n\}}(d_k)$ when $B = \{1,\dots,n\}, j = 2n$`; also note that when $B = \{1, \dots, n - 1\}$ ($i = n$) and $j \in \{2n, 2n + 1\}$, all $d_1, \dots, d_{2n}$ stay at $d_{k-1}$, matching $\pi_{2n+1}^B$ and $\pi_{R1}^B$.
- **Phase B ($\pi_{R1}^B \to \pi_{R2}^B$, lines 173–198) — Defect 1 (CRITICAL, must fix):**
  - Line 178 claims: *"since $c_i \mapsto r_i$, we have $V_1(r_{i-1}) = -1 + V_1(c_i) = -2 + U$, so $V_1(b_{i-1}) = W_{i-1} - 2 + U$, $V_1(c_{i-1}) = W_{i-2} - 1 + U$"*, and lines 179–181 give $V_1(b_j) = W_{i-1} - 2 + U$, $V_1(c_j) = W_{i-1} - W_{j-1} - 1 + U$, $V_1(r_j) = W_{i-1} - W_j - 2 + U$ for $1 \le j < i$ and $V_1(y) = W_{i-1} - W_0 - 1 + U$ for $i > 1$.
  - **Why this is wrong:** Because $i \notin B$, $\pi_{R1}^B(r_{i-1}) = \pi^B(r_{i-1}) = c_{\min(B_{>i} \cup \{n+1\})}$ (NOT $c_i$!), which has value $U$ (not $-1 + U$). Indeed, none of $\{c_k, r_k, x, y\} \cup \{b_j : j < i\}$ reaches $b_i$ in $\pi_{R1}^B$, so their $V_1$ values are **identical** to $\pi^B$:
    $$V_1(r_j) = W_{i-1} - W_j - 1 + U, \quad V_1(b_j) = W_{i-1} - 1 + U, \quad V_1(c_j) = W_{i-1} - W_{j-1} + U \quad (1 \le j < i),$$
    and $V_1(y) = S(B) = W_{i-1} - W_0 + U$ uniformly for both $i = 1$ and $i > 1$.
  - **Broken downstream inequalities:**
    - Line 186 ($x$, $m < i$): $V_1(f_m) = W_{i-1} - W_{m-1} - 4n - 1 + U$ (not $-4n - 2 + U$; still $< V_1(f_i)$).
    - Line 188 ($b_j$, $1 \le j < i$): $Q_1(b_j, f_i) = W_{i-1} + U > W_{i-1} - 1 + U = V_1(b_j)$ — the true gap is **$+1$** (not `+2`).
    - Line 191 ($r_j$, $j < i$): writes `$Q_1(r_j, c_i) = -2 + U < W_{i-1} - W_j - 2 + U = V_1(r_j)$`, which at $j = i - 1$ reduces to **`-2 + U < -2 + U` (false!)**. With the corrected value $V_1(r_j) = W_{i-1} - W_j - 1 + U$, it becomes $-2 + U < -1 + U$ at $j = i - 1$ (and strictly larger for $j < i - 1$), which holds cleanly.
    - Line 190 ($c_j$, $j < i$): becomes $W_{i-1} - W_j - 1 + U < W_{i-1} - W_{j-1} + U$.
- **Phase C ($\pi_{R2}^B \to \pi_{R3}^B$, lines 200–242):** Every $V_1$ formula, every $\gamma = 1$ gap, AND the exact $\gamma < 1$ tie-breaking expansion for $b_j$ vs $a_j$ ($1 \le j \le i - 2$) verified completely exact by hand and by exact rational computation.
- **Phase D ($\pi_{R3}^B \to \pi_0^{B'}$, lines 244–266):** Every $V_1$ formula and every decision state (including $V_1(g_j) \le W_i - 1 + U \le M - 1$) verified completely exact.

### Section 5: Counting & Main Theorem (`PROOF.md` lines 269–290)
- Exact sum $\sum_{k=1}^n (2k + 5) 2^{n-k} + 2n = 9 \cdot 2^n - 9$ transitions before reaching $\pi_{2n}^{\{1,\dots,n\}}$, giving $\ge 9 \cdot 2^n - 8$ loop iterations of Algorithm 2 from any live $f_0$ placing $\{(s, \pi_0^\emptyset(s)) : s \in S\}$ above all other random vertices. **Completely sound.**

---

## 3. Verification Execution & Independent Zero-Shared-Code Audit

### Target `verify.py` Execution
Command:
```bash
.venv/bin/python -B -W error -u targets/gimbert-0712.1765-perm-improv-lb/verify.py
```
Raw output (`EXIT=0`):
```text
=== Suite 1: Exact Gimbert-Horn Algorithm 2 on G_1..G_3 ===
  G_1: |V|=37, |V_R|=23, Alg2 loops=11 >= 10, asc==desc, strict_argmax=PASS
  G_2: |V|=66, |V_R|=45, Alg2 loops=29 >= 28, asc==desc, strict_argmax=PASS
  G_3: |V|=99, |V_R|=71, Alg2 loops=65 >= 64, asc==desc, strict_argmax=PASS
=== Suite 2: Closed forms, perturbation bound, and pi_{R2}^B identity (n=1..4) ===
  n=1: max|V1|=27=M-1, |V_R|=23, |V|=37, R2_identities=0, 10 steps PASS
  n=2: max|V1|=95=M-1, |V_R|=45, |V|=66, R2_identities=0, 28 steps PASS
  n=3: max|V1|=271=M-1, |V_R|=71, |V|=99, R2_identities=1, 64 steps PASS
  n=4: max|V1|=703=M-1, |V_R|=101, |V|=136, R2_identities=4, 136 steps PASS
=== Suite 3: Closed-form V_1 formulas across all 2^n subsets (n=1..4) ===
  n=1: ALL closed-form V_1 identities verified on 2 subsets
  n=2: ALL closed-form V_1 identities verified on 4 subsets
  n=3: ALL closed-form V_1 identities verified on 8 subsets
  n=4: ALL closed-form V_1 identities verified on 16 subsets
=== Suite 4: AST purity (0 floats, 0 float names, 0 Div/FloorDiv) PASS ===
ALL_CHECKS_PASSED
```
- **Observation on `verify.py`:** Suite 3 only checked the closed-form $V_1$ table for `pi_B_j` (Phase A), never for `pi_B_R1`, `pi_B_R2`, `pi_B_R3` (which is why Suite 3 missed the Phase B closed-form off-by-1 error in `PROOF.md`). Also lines 10–11 of `verify.py` contain a minor scratchpad comment (`Wait: we call Fraction.__truediv__? No — use...`).

### Independent Zero-Shared-Code Check (`/tmp/audit_gimbert/independent_check.py`)
Built a completely fresh implementation from `PROOF.md` and `SSG_gimbert_horn.tex` (using Proposition 2.2's explicit Markov chain $\mathcal{M}_f$ on $\{0, \dots, k + 1\}$ to compute $\phi_f$, exact `DetAtt` layers, exact liveness/self-consistency checks, randomized initial $f_0$, and 3 random tie-breaking seeds on Line 6 for $G_1, G_2, G_3$, plus checking closed-form $V_1$ across **all four phases** A, B, C, D for $n = 1..4$).

Command:
```bash
.venv/bin/python -B -W error -u /tmp/audit_gimbert/independent_check.py
```
Raw output (`EXIT=0`):
```text
[OK] All 4 phases exact V1 & bounds checked for n=1..4; Phase B PROOF.md off-by-1 confirmed on 16 (B,j) instances!
[OK] Literal Markov-chain Alg 2 on G_1 (3 random tie-break seeds): loops=[11, 11, 11], lb=10
[OK] Literal Markov-chain Alg 2 on G_2 (3 random tie-break seeds): loops=[29, 29, 29], lb=28
[OK] Literal Markov-chain Alg 2 on G_3 (3 random tie-break seeds): loops=[65, 65, 65], lb=64
INDEPENDENT_GIMBERT_AUDIT_COMPLETE
```

---

## 4. Resolution Status of Initial Audit Findings

All items from the initial `NEEDS_FIX` pass are **RESOLVED** (verified via complete `git diff`, full re-read of `PROOF.md` L125–255, and live re-run of `verify.py` -> Suites 1–4 `ALL_CHECKS_PASSED`, AST-clean, `EXIT=0`):
1. **Phase B (`PROOF.md` L160–176):** Resolved (exact $\pi_{R1}^B$ closed forms, $+1$ gap at $b_j$, valid strict inequality at $j = i - 1$).
2. **Lemma 1(1) (`PROOF.md` L33):** Resolved ($V_{\mathrm{Max}} \cup V_R$ vs $w_{\min}$ split).
3. **Phase A (`PROOF.md` L132, L137, L147):** Resolved ($0 \le j \le 2i + 1$, $i = n$ case, $j \le 2\ell$ covering $\ell = i, j = 2i$).
4. **Lemma 2 (`PROOF.md` L105) & Section 4:** Resolved (dangling `Lemma 3` removed; two-sided $|V_1(s)| \le M - 1$ verified across Phases A–D).
5. **`verify.py` hardening:** Resolved (docstring cleaned; Suite 3 asserts all Phase A–D closed forms and $|V_1| \le M - 1$ on all $2^n$ subsets for $n = 1..4$).

**Final Verdict: `PASS`** — ready for Gate 3 novelty verification (`@watch-1`).
