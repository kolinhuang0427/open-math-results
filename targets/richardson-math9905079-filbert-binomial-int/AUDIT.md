# Blind Adversarial Audit — `targets/richardson-math9905079-filbert-binomial-int/`

**Auditor:** `audit-1` (`auto` / Gemini Pro Next)  
**Verdict:** **`PASS`** (zero blocking defects, zero minor defects)  
**Target:** Thomas M. Richardson, *"The Filbert Matrix"*, `arXiv:math/9905079v1` (`1999-05-12`, **27.6 yrs**; *The Fibonacci Quarterly* **39**(3):268–275, 2001, `doi:10.1080/00150517.2001.12428733`), Section 5 unnumbered `\begin{conj}` (`math_9905079.src` L501–507).  
**Blindness scope:** Read only `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-2-report.md`, `notes/novelty-gate2-watch-2.md`, and the cached primary source `tools/.arxiv_cache/eprint/math_9905079.src`. Did **not** read any author scratch notes.

---

## 1. Exact Primary Statement & Scope Match (`CHARTER.md` L15)

Verified verbatim against decompressed `tools/.arxiv_cache/eprint/math_9905079.src` (867 lines):
- L85–94 (`\begin{defin}` for $R_n(a_k)$ with $(i, j)$-entry $1/a_{i+j-1}$), L488–490 ($b_k = b_k(r) = \binom{k+r-1}{r}$), and L501–507 (unnumbered `\begin{conj}`: *"Suppose that $r$ is a positive integer. The inverse of the matrix $R_n(b_k(r))$ has integer entries if and only if $n\equiv 0 \pmod q$ or $n\equiv 1 \pmod q$ for all prime powers $q$ that divide $r$."*) match `TARGET.md` and `PROOF.md` verbatim.
- Edge cases (`PROOF.md` L7: $q = p^e$ with $p$ prime, $e \ge 1$; $q=1$ trivial; $r=1$ vacuous Hilbert matrix; $r=2$ always true since $q=2$; $n \ge 1$ positive dimension) are cleanly and accurately addressed.
- Complete unconditional settlement (**`TRUE`** for all positive integers $n, r \ge 1$).

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **Lemma 1 (L14–28 — Beta integral & Gram matrix):** Simultaneous induction on $p \ge 0$ for all $s \ge 1$ is exact; integration by parts boundary term $-x^p(1-x)^s/s$ vanishes at $0, 1$ for $p, s \ge 1$. For $1 \le i, j \le n$, setting $p = i+j-2 \ge 0, s = r \ge 1$ gives $G_{i, j} = \frac{1}{r\binom{i+j+r-2}{r}} = \frac{1}{r} R_n(b_k(r))_{i, j}$, hence $R_n(b_k(r)) = r G(n, r)$. **SOUND.**
- **Lemma 2 (L32–62 — Shifted Jacobi polynomials & orthogonality):**
  1. General Leibniz rule on $w_k(x) = x^k(1-x)^{k+r-1}$ with $a = k - j$ yields $(-1)^k (k!)^{-1} (1-x)^{1-r} w_k^{(k)}(x) = Q_k(x) \in \mathbb{Z}[x]$ for $x \in [0, 1)$ (so $Q_k(x)(1-x)^{r-1} = \frac{(-1)^k}{k!} w_k^{(k)}(x)$ identically as polynomials on $[0, 1]$). Signs $(-1)^{k+a} = (-1)^{k-a}$ and factorial ratios verified.
  2. Leading coefficient $\sum_{a=0}^k \binom{k}{a}\binom{k+r-1}{a} = \binom{2k+r-1}{k} > 0$ (Vandermonde), so $\deg Q_k = k$; $Q_k(0) = (-1)^k$.
  3. For $0 \le t \le k-1$, every Leibniz term of $w_k^{(t)}(x)$ has $x$-exponent $k-j \ge k-t \ge 1$ and $(1-x)$-exponent $k+r-1-(t-j) \ge k-t \ge 1$ (since $r \ge 1, j \ge 0$), so all boundary terms vanish in $k$-fold integration by parts, yielding $\langle f, Q_k \rangle = \frac{1}{k!} \int_0^1 f^{(k)}(x) w_k(x)\,dx$. Orthogonality ($m < k \implies Q_m^{(k)} \equiv 0$) and norm $\langle Q_k, Q_k \rangle = \binom{2k+r-1}{k} I(k, k+r) = \frac{1}{2k+r}$ follow cleanly. **SOUND.**
- **Lemma 3 (L66–80 — Explicit inverse):** Reproducing kernel identity $y^{\ell - 1} = \int_0^1 x^{\ell-1} K_{n, r}(x, y)(1-x)^{r-1}\,dx$ in the degree-basis $\{Q_0, \dots, Q_{n-1}\}$ gives $G(n, r) S(n, r) = I_n$ over $\mathbb{Q}$. Square invertibility yields $R_n(b_k(r))^{-1} = \frac{1}{r} S(n, r)$ with $S(n, r) \in \mathbb{Z}^{n \times n}$, so integrality $\iff r \mid S_{i, j}(n, r)$ for all $1 \le i, j \le n$. **SOUND.**
- **Necessity ($\Longrightarrow$, L86–90):** $S_{1, 1}(n, r) = K_{n, r}(0, 0) = \sum_{k=0}^{n-1} (2k + r) (-1)^{2k} = n(n + r - 1)$. For any prime power $q = p^e \mid r$, $q \mid n(n + r - 1)$ and $q \mid nr \implies q \mid n(n-1)$; since $\gcd(n, n-1) = 1$, either $q \mid n$ or $q \mid (n-1)$. **SOUND.**
- **Sufficiency ($\Longleftarrow$, L92–133):**
  - Three-term recurrence for $(2x - 1) Q_k(x)$ has $\alpha_k = \frac{2(k+1)(k+r)}{(2k+r)(2k+r+1)}$ ($k \ge 0$, denom $\ge 2$) and $\gamma_k = \frac{2k(k+r-1)}{(2k+r-1)(2k+r)}$ ($k \ge 1$, denom $\ge 6$; $\gamma_0 = 0$).
  - With $D_0 = 0, D_k = \frac{2k(k+r-1)}{2k+r-1}$ ($k \ge 1$), $(2k+r)\alpha_k = D_{k+1}$ and $(2k+r)\gamma_k = D_k$, telescoping gives $(2n+r-1)(x-y) K_{n, r}(x, y) = n(n+r-1)(Q_n(x) Q_{n-1}(y) - Q_{n-1}(x) Q_n(y))$ (verified at boundary $n = 1$ as well).
  - Exact termwise divisibility of $x^u y^v - x^v y^u$ by $x - y$ in $\mathbb{Z}[x, y]$ and cancellation in the integral domain $\mathbb{Z}[x, y]$ give $(2n+r-1) S_{i, j}(n, r) = n(n+r-1) c_{i, j}$ with $c_{i, j} \in \mathbb{Z}$.
  - For $r = 1$, trivial. For $r = \prod_{t=1}^s q_t$ ($q_t = p_t^{e_t}$, distinct primes $p_t \ge 2$, $e_t \ge 1$): both $n \equiv 0 \pmod{q_t}$ (yielding $2n+r-1 \equiv -1 \not\equiv 0 \pmod{p_t}$, valid including $p_t = 2$) and $n \equiv 1 \pmod{q_t}$ (yielding $2n+r-1 \equiv 1 \not\equiv 0 \pmod{p_t}$) imply $q_t \mid n(n+r-1)$ and $\gcd(2n+r-1, q_t) = 1$, hence $q_t \mid S_{i, j}(n, r)$ for all $i, j$. Pairwise coprimality gives $r \mid S_{i, j}(n, r)$ for all $i, j$. **SOUND.**

---

## 3. Computational Verification

1. **Author's `verify.py`:** Executed `.venv/bin/python -B -W error -u targets/richardson-math9905079-filbert-binomial-int/verify.py` → exit `0` (`ALL CHECKS PASSED`; `384` pairs $r=1..16, n=1..24$, `160` integer inverses). External AST audit: `IMPORTS: []`, `SUSP: []`, `LINES: 380` (zero imports, zero floats, zero `Div`/`Pow`).
2. **Independent clean-room audit suite (exit `0`):**
   - **Direct `Fraction` Gaussian elimination** on $R_n(b_k(r))$ directly (independent of Jacobi polynomials) + **literal $k$-fold polynomial differentiation** of $w_k(x) = x^k(1-x)^{k+r-1}$ divided by $(1-x)^{r-1}$: verified across all `120` pairs ($r=1..12, n=1..10$; `60` integral inverses), confirming exact equality $R_n^{-1} = \frac{1}{r} S(n, r)$, all denominators divide $r$, and exact match with the conjecture (`0` mismatches).
   - **Composite multi-prime CRT stress test:** Verified $r \in \{12, 18, 20, 24, 30\}$ (up to 3 distinct primes $2 \cdot 3 \cdot 5$) across $n = 1..32$ (`160` pairs, `37` integral inverses including all CRT-mixed congruence classes such as $r=30, n \in \{6, 10, 15, 16, 21, 25, 30, 31\}$, `0` mismatches).
