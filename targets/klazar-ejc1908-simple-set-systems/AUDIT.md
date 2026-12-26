# Blind Pass-1 Adversarial Audit: `klazar-ejc1908-simple-set-systems`

**Auditor:** `audit-2` (independent blind Pass-1 audit)
**Date:** 2026-12-26 UTC
**Verdict:** `PASS`

---

## 1. Primary Version-of-Record (VoR) & Target Fidelity

- **Canonical VoR fetched directly via DOI:** `https://doi.org/10.37236/1908` → `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v12i1r11` → PDF `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v12i1r11/pdf`.
- **VoR PDF verified:** `111,517` bytes, `8` pages, SHA-256 `928a94a8a8d35c2050fee022d3b4df8ac25599d6b4d79b199ac6aef971b279a9` (matches `TARGET.md:10` bit-for-bit).
- **Errata / corrigenda check:** Inspected canonical *E-JC* landing page HTML directly; `0` errata, corrigenda, retractions, or addenda.
- **Exact statement and definitions checked against VoR (pp. 1–7):**
  - Definitions of set system, vertex set $V(H)$, degree $\deg_H(v)$, weight $w(H)$, normalized, simple, $h'_n$, $h''_n$, $h'_{k,n}$, $h''_{k,n}$ (`PROOF.md:10-18`, `TARGET.md:23`) match Klazar pp. 1–4 verbatim.
  - Generating-function definitions $i_{N,k} = [x^N](1 - \sum_{j=1}^k x^j/j!)^{-1}$ and $i_N = [x^N](2 - e^x)^{-1}$ (`PROOF.md:21`) match VoR pp. 5–6 verbatim (no extra $N!$ factor).
  - Cited propositions from Klazar (`PROOF.md:23-27`) match VoR verbatim: Propositions 2.1–2.2 (p. 3), Proposition 2.4 (p. 4), Proposition 2.5 (p. 4), and Proposition 2.8 proof ($i_{n,k} b_{n,k} \le h''_{k,n}$, p. 6). Note that Klazar leaves Proposition 2.4 as an exercise on p. 4 and explicitly cites it in his open question on p. 7; it is a published proposition of the source paper and independently holds in all enumerated cases.
  - Verbatim open question (`TARGET.md:21`, `PROOF.md:5`) matches Klazar Section 3, p. 7 word-for-word, and Cameron's notation $h'_n = F_{0011}(n)$, $h''_n = F_{0111}(n)$ (`PROOF.md:39`) matches VoR p. 7 verbatim.

---

## 2. Line-by-Line Mathematical Verification of `PROOF.md`

- **Base cases & conventions (`PROOF.md:19`):** $h'_{k,0} = 1$, $h'_{k,1} = h''_{k,1} = 1$, and $\{[n]\} \in \mathcal{M}_k(n)$ gives $h'_{k,n} \ge 1$ for all $n \ge 1$ and $k \in \mathbb{N} \cup \{\infty\}$. Valid.
- **Lemma 1 (`PROOF.md:44-63`):**
  - *Part 1 ($b_m \le m!$):* Cycle-in-increasing-order injection into $\mathcal{S}_m$ recovers blocks uniquely. Valid for all $m \ge 0$.
  - *Part 2 ($b_m \le m b_{m-1}$, $b_{m-r} \ge m^{-r} b_m$):* Deletion of $m$ has at most $|P'| + 1 \le m$ preimages; iterating $r$ times gives $b_m \le m^{\underline{r}} b_{m-r} \le m^r b_{m-r}$. *(Minor non-blocking remark: at $m = r = 0$, $m^{-r} = 0^0$ is slightly awkward, though the lemma is only invoked at $N \ge 2$ (`PROOF.md:79`) and $N \ge \max(100, k)$ (`PROOF.md:94`).)*
  - *Part 3 ($\sum_{r=1}^M S(N, r) \le 2 N \cdot 8^{-N} b_N$ for $N \ge 100$, $M = \lfloor N/(50\log N)\rfloor$):* Checked all inequalities: $(2.72)^4 = 54.73632256 < 100 < 143.48907 = (2.7)^5 \implies 4 < \log 100 < 5$; monotonicity of $x/\log x$ on $(e, \infty)$ gives $N/\log N > 20$; $d = \lfloor N/\log N\rfloor \ge 20 > N/(2\log N)$ and $N/d \ge \log N$; union bound + $1 - t \le e^{-t}$ gives $\ge d^N(1 - d/N) \ge \frac{1}{2} d^N$ surjections; $d \log d < N \implies d^d < e^N$; $b_N \ge d^N/(2 d!) > \frac{1}{2}(N/(2e\log N))^N$; $S(N, r) \le M^N$; $2e/50 = e/25 < 2.72/25 = 0.1088 < 1/8$. The $M = 0$ case is handled explicitly (`PROOF.md:61`). Fully airtight.
  - *Part 4 ($n^{\underline{w}} \ge (n/e)^w$ for $n \ge 1, 0 \le w \le n$):* Discrete unimodality of $f(w) = e^w n^{\underline{w}}/n^w$ with $f(0) = 1$, $f(n) = e^n n!/n^n > 1$, and strictly decreasing ratios $f(w+1)/f(w) = e(n-w)/n$. Fully airtight.
- **Lemma 2 (`PROOF.md:67-118`):**
  - *Closed form & lower bound for $i_{N,2}$ (`PROOF.md:72-79`):* Verified $1 - x - x^2/2 = (1 - \rho_+ x)(1 - \rho_- x)$ with $\rho_\pm = (1 \pm \sqrt{3})/2$, $\rho_+ > 4/3$ ($27 > 25$), $|\rho_-| < 1/2$, $|\rho_-|^{N+1} \le \frac{3}{16}(4/3)^N$ for $N \ge 1$, and $\frac{55}{48\sqrt{3}} > \frac{1}{2}$ ($12100 > 6912$). Eq. (1) $h'_N \ge \frac{1}{4N}(4/3)^N b_N$ for $N \ge 2$ follows cleanly from Propositions 2.4, 2.5, 2.8 and Lemma 1(2).
  - *Failures of (a) (`PROOF.md:81-91`):* Trivial for finite $k$ ($N \le k|V(H)|$). For $k = \infty$ ($K = 4$), Proposition 2.2 gives exact class size $a_1!\cdots a_m!$ for simple systems; exponential tilting with $r = 1/4$ and evaluation at $x = 3/2$ ($e^3 < (2.72)^3 = 20.123648 < 20.25 = (9/2)^2$, $\frac{1}{4}(e^{3/2}-1) < 7/8$) gives $[x^N](1 - \frac{1}{4}(e^x-1))^{-1} \le 8(2/3)^N$ and $4^{1/4}(2/3) = 2\sqrt{2}/3 < 1$, yielding failure fraction $\le 32 N (3/4)^N \to 0$. Fully airtight.
  - *Failures of (b) (`PROOF.md:92-99`):* Both finite $k$ ($4 N^k \cdot 8^{-N} \to 0$ for fixed $k$, $N \ge \max(100, k)$) and $k = \infty$ ($e^{2/3} < 2$, $i_N \le C_0 (3/2)^N$, ratio $8 C_0 N^2 (9/64)^N \to 0$) verified. Note $|H| < N/(50\log N) \implies 1 \le |H| \le \lfloor N/(50\log N)\rfloor = M$ holds whether or not $N/(50\log N)$ is an integer.
  - *Double counting $\Phi(H, E, v)$ (`PROOF.md:102-118`):* For $n \ge N_0 + 1$ ($N = n - 1 \ge 100$), $\Phi$ preserves normalization, degree bound ($\deg_{H'}(v) = 1 \le k$), simplicity, and weight $n$; each $v \in V(H')$ uniquely determines $(H, E, v)$ since the unique edge $F$ containing $v$ has $|F| = |E| + 1 \ge 2$, giving $|\Phi^{-1}(H')| \le |V(H')| \le n$. For $n \ge 101$, $(n-1)^2/n > n/2$ and $0 < \log(n-1) < \log n$, giving $h'_{k,n} \ge \frac{n}{200 K \log n} h'_{k,n-1}$. Finite maximum over $2 \le n \le N_0$ covers all $n \ge 2$ with $C(k) \ge 200K \ge 400$ (fixed-$k$ constant, no uniformity in $k$ claimed). Fully airtight.
- **Corollary (`PROOF.md:120-129`):** Iterates Lemma 2 for $1 \le w_1 \le n - 1$ (every factor has $n - j \ge 2$) and handles the boundary $w_1 = n$ explicitly via $h'_{k,0} = h'_{k,1} = 1$, $n^{\underline{n-1}} = n! > (n/e)^n$, and $C \log n \ge 400 \log 2 > 1$. Fully airtight.
- **Section 5 Main Theorem (`PROOF.md:133-173`):**
  - Edge case $k = 1$ (`PROOF.md:133`): every vertex has degree $1$, so no nonempty edge can repeat; $h'_{1,n}/h''_{1,n} = 1$ identically.
  - Decomposition $H = H_0 \sqcup R$ (`PROOF.md:137-147`): $w_1 \in \{2, \dots, n\}$, $1 \le u \le \tilde{w} \le \lfloor w_1/2 \rfloor$, and exact injectivity of $H \mapsto (\bar{H}_0, S, T, \tilde{R}, \mathbf{m})$ holds even at $w_1 = n$ ($\bar{H}_0 = \emptyset$, $V(H_0) = \emptyset$, $T = S = [m]$).
  - Counting bounds (1)–(4) (`PROOF.md:149-157`): $(S, T) \le \binom{n}{u} 2^u \le (2en/u)^u$; $\#\{\tilde{R}\} \le \frac{b_{\tilde{w}}}{\tilde{w}!} u^{\tilde{w}} \le u^{\tilde{w}}$ via Proposition 2.2 + multinomial theorem + Lemma 1(1); $\#\{\mathbf{m}\} \le \binom{w_1 - 2\tilde{w} + q}{q} \le 2^{w_1 - \tilde{w}} \le 2^{w_1}$.
  - Summation and constants (`PROOF.md:159-173`): Exponent algebra checked ($n^{u - w_1} = n^{-(\tilde{w} - u)} n^{-(w_1 - \tilde{w})}$), pair count $\le \lfloor w_1/2\rfloor^2 \le w_1^2 \le 4^{w_1}$, $\beta_n = 8 e \sqrt{2e} C \log n / \sqrt{n} \to 0$, $2\beta_n^2 = 256 e^3 C^2 (\log n)^2 / n = B_k (\log n)^2 / n$, and $(1 + t)^{-1} \ge 1 - t$ for $t \ge 0$. Fully airtight.

---

## 3. Verifier & Clean-Room Computational Audit

- **Target verifier execution:** `.venv/bin/python -B -W error -u targets/klazar-ejc1908-simple-set-systems/verify.py` exited `0` with verbatim stdout:
  ```text
  COUNTS_OK n1_6_hp=[1, 2, 7, 28, 134, 729] hd=[1, 3, 10, 41, 192, 1025]
  DECOMP_AND_PHI_OK n6_nonsimple=296 k2_n6=689v844
  INEQ_OK b10=115975 s100_21_ok=True j20=423324672
  STABILIZER_EXACT_OK n1_5=True
  ALL_CHECKS_PASSED
  ```
- **AST audit of `verify.py`:**
  - Exact imports: `['sys']`.
  - Banned ops/names (`float`, `complex`, `Decimal`, `Fraction`, `Div`, `FloorDiv`, `Pow`, `pow`, `round`, `eval`, `exec`, `compile`, `__import__`): **0 hits**.
  - Disclosed ops (`divmod`, `Mod`, `LShift`, `RShift`, `BitAnd`, `BitOr`, `BitXor`): **0 hits**.
  - *(Minor non-blocking observation: `verify.py:391` has a trivial tautology `if not (2 * 2 > 2):` labeled as a negative sanity check; all substantive combinatorial and numeric assertions are exact.)*
- **Independent zero-shared-code clean-room check:** Directly enumerated normalized multisets of nonempty subsets of $[m]$ (without using Klazar's $W(n)$ representation), independently computed Bell numbers and scaled $N! \, i_{N,k}$, verified Propositions 2.4 and 2.8 ($i_{n,k} b_{n,k} \le h''_{k,n}$), $i_{N,2} > \frac{1}{2}(4/3)^N$ ($N = 1..20$), Lemma 1(3) at $N = 100$ and $N = 350$, Lemma 1(4) for $n = 1..15$, and Section 5's constant $256$. Exact verbatim stdout:
  ```text
  CLEANROOM_KLAZAR_OK hp1_5=[1, 2, 7, 28, 134] hd1_5=[1, 3, 10, 41, 192] k2_hp1_5=[1, 2, 7, 28, 131] k2_hd1_5=[1, 3, 9, 36, 163] k3_n5=(134, 187) b10=115975 b350_gt_8p350=True
  ```

---

## 4. Packaging, Hygiene, and Dedup Checks

- **`tools/gen_index.parse_target_md`:** Parses `TARGET.md` cleanly (`slug='klazar-ejc1908-simple-set-systems'`, `status='candidate'`, `owner='scout-4'`, `identifiers=['doi:10.37236/1908', 'arxiv:math/0404217v1', 'ejc:v12i1r11']`).
- **Sibling check across `targets/*/TARGET.md`:** `0` siblings (only `targets/klazar-ejc1908-simple-set-systems/TARGET.md` matches).
- **Hygiene & leaks (`TARGET.md` and `PROOF.md`):** Zero `file://`, `notes/`, `## Literature Check`, `OpenAlex`, or `429` telemetry leaks.
- **LaTeX delimiter balance:** `TARGET.md` (`$$`: 2, `$`: 84, 0 odd lines); `PROOF.md` (`$$`: 64, `$`: 922, 0 odd lines).
- **Scope and Non-Claims:** Present in both `TARGET.md:47-51` and `PROOF.md:175-179`, explicitly noting that only the second question (simplicity ratio $\to 1$) is proved, not Klazar's first question (exact asymptotics of $h''_{k,n}, h''_n$) or uniformity in $k$, and stating that the proof is not externally peer-reviewed and not formalized in Lean 4.

---

## 5. Summary of Residuals

Zero blocking defects. Two purely cosmetic non-blocking notes recorded above:
1. `PROOF.md:47` (Lemma 1(2)): "$m \ge r \ge 0$" includes $m = r = 0$ ($0^{-0}$), though all applications use $m \ge 2$.
2. `verify.py:391`: placeholder tautology `if not (2 * 2 > 2):` does not affect any verification claim.

**Final Verdict: `PASS`**
