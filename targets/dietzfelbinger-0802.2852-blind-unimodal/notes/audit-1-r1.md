# Blind R1 Independent Audit Report — `dietzfelbinger-0802.2852-blind-unimodal`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next, cross-model blind R1 audit of `n3-atk-12` [Neon])
- **Date (UTC):** `2026-12-29`
- **Verdict:** **R1 PASS**
- **Label:** `written proof, internally audited`
- **Primary source inspected directly:** `arXiv:0802.2852v1` (*STACS 2008*, pp. 241–252, Dietzfelbinger–Rowe–Wegener–Woelfel, *"Tight Bounds for Blind Search on the Integers"*), pp. 1–5 (§1.1–1.2) and pp. 11–12 (§4 Open Problem 2).
- **Blindness:** Audited strictly from `TARGET.md`, the primary source PDF, `notes/n3-atk-12-proof.md`, and `notes/n3-atk-12-verify.py` (no `watch-*` or non-assigned notes read).

## 1. Audited Artifact SHA-256 Hashes

| File | SHA-256 |
|---|---|
| `targets/dietzfelbinger-0802.2852-blind-unimodal/TARGET.md` | `7902bfab95dc62534565c219c0a84993be54e87ac72d500fa5b84c8c89318d6d` |
| `targets/dietzfelbinger-0802.2852-blind-unimodal/notes/n3-atk-12-proof.md` | `9372cdde7d51d3e95b70dc5651e9d085746a15216dee826ce53a8b8939874a04` |
| `targets/dietzfelbinger-0802.2852-blind-unimodal/notes/n3-atk-12-verify.py` | `b93ef1af17dda99afeadec8fc9392c0dcfe138d35f7062be02ac30d4d82c358e` |

## 2. Primary Source Statement Fidelity

- **Verbatim match (`0802.2852v1.pdf`, p. 252, §4 Problem 2):**
  > *"2. It is an open problem whether our method can be used to prove a lower bound of $\Omega((\log n)^2)$ for finding the minimum of an arbitrary unimodal function $f : \{0, \dots, n\} \to \mathbb{R}$ by a scale invariant search strategy."*
- **Unimodal definition (`0802.2852v1.pdf`, p. 242, §1.1):** Strictly decreasing on $\{0, \dots, x_0\}$ and strictly increasing on $\{x_0, \dots, n\}$ for a unique minimum $x_0$, allowing ties across $x_0$. Matches §2 of `n3-atk-12-proof.md` exactly.
- **Model coverage (Definition 2.1 + Remark 2.2):** Subsumes all three blind-search variants:
  - **Model A** (symmetric blind search, $d \sim \mu$, $\sigma \sim \mathrm{Unif}(\{\pm 1\})$): verified that $P_A(u, y) = \frac{1}{2}\mathbf{1}_{y=u} + \frac{1}{2} P_B(u, y)$ for all $u, y \in \mathcal{D}$ (under both strict $<$ and non-strict $\le$ acceptance, since at most one of $x \pm d$ can satisfy $f(x \pm d) \le f(x)$ for $x \ne 0, d \ge 1$). The lazy-chain coupling $R_t^{(A)} = R_{N_t}^{(B)}$ yields $T^{(A)} = \min\{t \ge 0 : N_t \ge T^{(B)}\}$ and $\mathbb{E}[T^{(A)} \mid R^{(B)}] = 2 T^{(B)}$ in $[0, \infty]$ (including $T^{(B)} = 0$ and $T^{(B)} = \infty$).
  - **Model B** (both-sides/direction-aware, $\mu_- = \mu_+ = \mu|_{[1,n]}$).
  - **Model C** (arbitrary signed distribution $\nu$ on $\mathbb{Z}$, $\mu_-(d) = \nu(-d)$, $\mu_+(d) = \nu(d)$, $\mu(d) = \nu(-d) + \nu(d)$).
  - Any fixed position-independent distribution (including all scale-invariant strategies) is covered uniformly with an explicit universal constant independent of $n, f, x_0, \mu$.

## 3. Line-by-Line Mathematical Verification

1. **Lemma 3.1 (Strict sublevel characterization):** Verified. For $x \in [1, m_R]$, unimodality gives $S_<(x) = [-\ell, x-1]$ of size $m(x) = x + \ell \in [x, n]$, so $(x - d \in \mathcal{D} \land f(x - d) < f(x)) \iff 1 \le d \le m(x)$. Symmetry via $\tilde{f}(z) = f(-z)$ handles $x < 0$, and $f(y) < f(x) \implies m(y) \le m(x) - 1$.
2. **Lemma 3.2 (One-step interval partition, strict case):** Verified. For $U = [a, b] \subseteq [1, m_R]$, $M = m(b) \ge b$, $d \in [1, M]$, and $c = \min\{x \in [1, m_R] : m(x) \ge d\}$, we have $1 \le c \le \min(d, b)$. The sets $A_0, A_1, A_2, A_3$ partition $U$ into contiguous intervals with $B_0 = A_0$, $B_1 = A_1 - d \subseteq [-m_L, -1]$, $B_3 = A_3 - d \subseteq [1, m_R]$ all in $\mathcal{I}$ when nonempty, $M(B_i) \le M - 1$ for $i \in \{0, 1, 3\}$, and crucially $M(B_0), M(B_1) \le d - 1$ (for $B_1$, $y_1 = a_1 - d$ satisfies $f(y_1 + d) = f(a_1) > f(y_1)$, hence $y_1 + d \notin S_<(y_1)$ so $m(y_1) \le d - 1$ by Lemma 3.1(2)). Counts in (4) verified in all three regimes of $d$. (Minor wording nit `N3` below when $d > m_R$.)
3. **Lemma 4.1 (Elementary inequalities):** All 7 parts independently checked by exact rational arithmetic (`fractions.Fraction`) and calculus:
   - (1) $1957/720 > 2718/1000$, $1958/720 < 272/100$, $e^3 > 20$, $e^6 < 405$, $e^7 > 404$, $\ln 2 \in (2/3, 3/4)$, $\ln(40/19) < 4/5$ (minor strict-vs-equality typo `N1` below).
   - (2)–(4) $\ln u \le u - 1$, convexity of $x(1+\ln x)^2$ on $[1, \infty)$ ($h''(x) = 2(2+\ln x)/x > 0$) + boundary $s_0=0$ or $s_1=0$, and $L^2 - (1+\ln y)^2 \le 2L \ln(s/y)$.
   - (5) For $s \ge 405 > e^6$, $v = \ln s > 6$, $L > 7$, $\sqrt{s} > 20$, $\phi'(w) = -(w^2 - w - 4)e^{-w/2} < 0$ on $[6, \infty)$ giving $2L(L+1)/\sqrt{s} < 112/20 < 6$, and $(3L^2+6L)/s < 3/5 < 1$.
   - (6)–(7) Quadratic sum identity holds for any finite integer set $J$ (no contiguity needed), and $\sum_{k=1}^\infty (k+2)^2 2^{-k} = 6 + 8 + 4 = 18$.
4. **Lemma 4.2 (Abstract one-step drift bound $\sum_{d \in D_+} \alpha_d H_d \le 916 < 1000$):** Verified every step across all 4 disjoint ranges:
   - Inequalities (1) and (2) exact for all $t(d) \ge 2$.
   - Range 1 ($[1, a-1]$): $s_3 = s \implies H_d = 0$.
   - Range 2 ($[a, a+r]$, $r = \lfloor\sqrt{s}\rfloor \in [20, b-a-1]$): $t \in \{0,1\}$ gives $s_3 \ge 402$ and $H_d < 1$; $t \in [2, r]$ gives $H_d < 1 + 6 = 7$; contribution $\le 7$.
   - Range 3 ($[a+r+1, b]$): $t \ge r \ge 20$, $u_d \in (0, 1)$, $1 + \ln(t/2) > \frac{2}{5}L$, dyadic shelling $J_k = \{d \in D_3 : 2^{-k} < u_d \le 2^{1-k}\}$ (valid without contiguity of $J_k$), square completion $4L(k+2)p_k - \frac{2}{25}L^2 p_k^2 \le 50(k+2)^2$, total $\le 1 + 50\cdot 18 = 901$.
   - Range 4 ($[b+1, M]$): $t \in \{s-1, s\} \ge 404$, $2s/t \le 405/202 < 5/2 < e$, $1 + \ln(t/2) > \frac{4}{5}L$, square completion $2LP - \frac{4}{25}L^2 P^2 \le 25/4$, total $\le 1 + 25/4 < 8$.
   - Grand total $0 + 7 + 901 + 8 = 916 < 1000$ (tightening to $912$ when $s_* = 0$ on $D_4$).
5. **Theorem 1 (Strong induction on $M(U)$ + global bounds):** Verified.
   - Quantifying the IH over all valid instances with $m_L + m_R = n$ validates the WLOG reflection $U \subseteq [1, m_R]$.
   - $T(U) = \infty$ trivial; when $T(U) < \infty$, all $T(x)$ ($x \in U$) and reachable $T(x - d)$ are finite, giving $p_- > 0$, $F(M) \ge p_- > 0$, and $T(x) \ge 1/F(M)$.
   - Case 1 ($1 \le s \le 404$, including base $M = 1$): $g(s) < 64 < 1000 \implies T(U) > \psi(U)/1000$.
   - Case 2 ($s \ge 405$): exact algebra for (6) and (7); for $i \in \{0,1\}$ with $s_i(d) > 0$, $T(B_i(d)) < \infty$ and IH force $F(M(B_i(d))) > 0$, so $1 - q_d = \tilde{F}(d-1) \ge \tilde{F}(M(B_i(d))) > 0 \implies q_d \in [0, 1)$ and $1/\tilde{F}(M(B_i(d))) \ge (1 - q_d)^{-1} \ge 1 + q_d$; when $s_0(d) = s_1(d) = 0$, the middle term is $0$ even if $q_d = 1$. Lemma 4.2 gives $\Delta(U) \le 916 < 1000$, closing the induction.
   - Conclusions (1)–(3) verified for all $n \ge 1$ (including $n = 1$ where $T(U_0) \ge 1$ and $\mathbb{E}[T] \ge 1/2$, and exact $\ln 2 > 2/3 \implies (\ln 2)^2 > 4/9$ yielding denominators $4500, 6750, 2250, 3375$).
6. **Corollary 2 (Non-strict $\le$ acceptance):** Verified. Splitting out $A_{\mathrm{tie}}$ (at most $1$ element by opposite strict monotonicities on opposite sides of $0$) ensures $A_1$ uses strict $m(x) \ge d$, so $y_1 = a_1 - d$ satisfies $f(y_1) < f(a_1) \le f(b)$, preserving BOTH $M_{\le}(B_1) \le M_{\le} - 1$ and $M_{\le}(B_1) \le d - 1$. The first-step Markov equation holds in $[0, \infty]$ despite 2-cycles across $0$, and dropping the finite nonnegative term $T(x - d)$ on $A_{\mathrm{tie}}$ feeds directly into Lemma 4.2 with $s_* = s_2 + s_{\mathrm{tie}}$.

## 4. Verifier Execution & AST Audit

- **Command executed:**
  ```bash
  .venv/bin/python -B -W error -u targets/dietzfelbinger-0802.2852-blind-unimodal/notes/n3-atk-12-verify.py
  ```
- **Exit code:** `0`
- **Verbatim output:**
  ```text
  CHECK 1 PASS: Lemma 4.1(1),(5),(7) exact rational arithmetic
  CHECK 2 PASS: Lemma 3.1, 3.2 & Cor. 2 partitions (n=1..6, all unimodal types, strict & non-strict)
  CHECK 3 PASS: Theorem 1 & Cor. 2 exact rational Markov chains (1004 instance-pairs, min T(U)/psi(U)>=0.439027, max Delta<=3.336475)
  CHECK 4 PASS: Model A/B/C exact rational chains + T^(A)=2*T^(B) (940x2, strict max<=2.784983, non-strict max<=3.267118)
  CHECK 5 PASS: Edge cases (T=inf, F(d-1)=0, ties/2-cycles, n=1, asymmetric nu, support > n)
  CHECK 6 PASS: 25 deterministic exact instances n=8..16 (both < and <=)
  CHECK 7 PASS: Abstract Lemma 4.2 exact rational verification for s in {405, 406, 10^3, 10^4, 10^6, 10^12} (all <= 916 < 1000)
  ALL CHECKS PASSED
  ```
- **AST check:** `845` lines; stdlib-only imports `['fractions', 'math', 'sys']`; `0` floating-point literals; `0` `float()` calls (`Fraction` division and integer `math.isqrt` only).
- **Independent Python stress check:** Verified all Lemma 4.1 constants, Lemma 4.2 Range 1–4 inequalities and square completions, Theorem 1 global constants ($n = 1..100$), and edge cases ($n = 1$, $T = \infty$, $q_d = 1$ with $s_0 = s_1 = 0$, ties/2-cycles).

## 5. Non-Blocking Minor Nits (Editorial Only)

- **N1 (`n3-atk-12-proof.md:181`):** Writes `54 < 20 \cdot 2.7 < e^4`; should be `54 = 20 \cdot 2.7 < e^4` (since $e^4 > 20 \cdot 2.718 = 54.36 > 54 > 42 > (40/19)^5$, the deduced bound $\ln(40/19) < 4/5$ is unaffected).
- **N2 (`n3-atk-12-proof.md:27–29`):** In the §0 summary table, Column 1 omits `($n \ge 2$)` on the header while using strict `>` (`> (\log_2 n)^2 / 2250`, `> (\log_2 n)^2 / 4500`), which degenerates to `0 > 0` at $n = 1$; Theorem 1(1) (line 103) correctly writes `\ge`.
- **N3 (`n3-atk-12-proof.md:148`):** In Lemma 3.2(1), the sentence *"the four intervals $[1, c-1], [c, d-1], \{d\}, [d+1, m_R]$ partition $[1, m_R] \supseteq U$"* is slightly imprecise when $d > m_R$ (their disjoint union is $[1, d] \supsetneq [1, m_R]$); intersecting them with $U \subseteq [1, m_R]$ still gives a partition of $U$ into disjoint contiguous intervals, so the lemma statement holds unconditionally.
- **N4 (`n3-atk-12-verify.py:21` vs `:777,835`):** Top docstring says Check 6 tests `n = 7..25`, whereas `main()` draws `n = randint(8, 16)` and accurately prints `n=8..16` (and `n3-atk-12-proof.md` makes no conflicting range claim).

None of N1–N4 affects the validity of Theorem 1 or Corollary 2. **Verdict: R1 PASS.**
