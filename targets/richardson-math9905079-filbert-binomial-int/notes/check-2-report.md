# `check-2` Report — `richardson-math9905079-filbert-binomial-int`

**Verdict: `PASS`** (zero blocking defects, zero minor defects).

## 1. Primary Source & Statement Verification

Decompressed `tools/.arxiv_cache/eprint/math_9905079.src` (7,039 bytes gzip → 867 lines `paper.tex`):

- **Title & author (`paper.tex` L16–22):** *The Filbert Matrix*, Thomas M. Richardson.
- **Numbering (`paper.tex` L8, L443, L501–507):** `\newtheorem{conj}{Conjecture}[section]`. Section 5 (`\section{Reciprocal Hankel matrices based on ...}`, L443) contains the unnumbered `\begin{conj}` at L501–507:
  > Suppose that $r$ is a positive integer. The inverse of the matrix $R_n(b_k(r))$ has integer entries if and only if $n\equiv 0 \pmod q$ or $n\equiv 1 \pmod q$ for all prime powers $q$ that divide $r$.
  Exact verbatim match with `TARGET.md` L34–40 and `PROOF.md` L3–5.
- **Definitions (`paper.tex` L85–94, L488–490):** `\begin{defin}` for $R_n(a_k)$ (L85–94) and $b_k = b_k(r) = \binom{k+r-1}{r}$ (L488–490) match `TARGET.md` L18–31 verbatim.
- **`CHARTER.md` L15 compliance:** **YES.** Complete, unconditional exact-statement proof (**TRUE**) for all positive integers $n, r \ge 1$.

## 2. Line-by-Line Analytical Verification

- **Edge cases (`PROOF.md` L7):** $q = p^e$ ($p$ prime, $e \ge 1$; $q=1$ is trivial); vacuous for $r=1$; $i+j+r-2 \ge r \ge 1$ ensures $b_{i+j-1}(r) \ge 1$. **Exact.**
- **Lemma 1 (`PROOF.md` L14–28):** Induction on $p \ge 0$ simultaneously for all $s \ge 1$ gives $I(p,s) = p!(s-1)!/(p+s)!$ (boundary term $-x^p(1-x)^s/s$ vanishes at $0,1$ for $p,s \ge 1$). Setting $p = i+j-2 \ge 0, s = r \ge 1$ gives $G_{i,j} = \frac{1}{r} R_n(b_k(r))_{i,j}$. **Exact.**
- **Lemma 2 (`PROOF.md` L32–62):**
  1. Leibniz rule on $w_k(x) = x^k(1-x)^{k+r-1}$ with $a = k-j$ yields $k!(1-x)^{r-1} Q_k(x) = (-1)^k w_k^{(k)}(x)$ (valid on $[0,1)$ and by polynomial continuity on $[0,1]$). **Exact.**
  2. Leading coefficient $\sum_{a=0}^k \binom{k}{a}\binom{k+r-1}{a} = \binom{2k+r-1}{k} > 0$ (Vandermonde), so $\deg Q_k = k$; $Q_k(0) = (-1)^k$. **Exact.**
  3. For $0 \le t \le k-1$, every Leibniz term of $w_k^{(t)}(x)$ contains $x^{k-j}(1-x)^{k+r-1-(t-j)}$ with both exponents $\ge k-t \ge 1$, so $k$-fold integration by parts gives $\langle f, Q_k \rangle = \frac{1}{k!} \int_0^1 f^{(k)}(x) w_k(x)\,dx$. Hence $\langle Q_k, Q_m \rangle = 0$ for $k \neq m$ and $\langle Q_k, Q_k \rangle = \binom{2k+r-1}{k} I(k, k+r) = 1/(2k+r)$. **Exact.**
  4. Parenthetical remark $Q_k(x) = P_k^{(r-1,0)}(2x-1)$ verified against endpoint values $Q_k(1) = \binom{k+r-1}{k}$, $Q_k(0) = (-1)^k$, and norm $2^r / (2k+r)$ under $t = 2x-1$. **Exact.**
- **Lemma 3 (`PROOF.md` L66–80):** Expanding $x^{\ell-1}$ in the orthogonal basis $\{Q_0, \dots, Q_{n-1}\}$ yields $y^{\ell-1} = \sum_{j=1}^n (\sum_{i=1}^n G_{\ell,i} S_{i,j}(n,r)) y^{j-1}$, so $G(n,r) S(n,r) = I_n$ and $R_n(b_k(r))^{-1} = \frac{1}{r} S(n,r)$ with $S(n,r) \in \mathbb{Z}^{n\times n}$. **Exact.**
- **Necessity (`PROOF.md` L86–90):** $S_{1,1}(n,r) = K_{n,r}(0,0) = \sum_{k=0}^{n-1}(2k+r) = n(n+r-1)$. For any prime power $q = p^e \mid r$, $q \mid n(n+r-1)$ and $q \mid nr$ imply $q \mid n(n-1)$; since $\gcd(n,n-1)=1$, $q \mid n$ or $q \mid (n-1)$. **Exact.**
- **Sufficiency (`PROOF.md` L92–133):**
  - Three-term recurrence for $(2x-1)Q_k(x)$ has $\alpha_k = \frac{2(k+1)(k+r)}{(2k+r)(2k+r+1)}$ ($k \ge 0$, denom $\ge 1$) and $\gamma_k = \frac{2k(k+r-1)}{(2k+r-1)(2k+r)}$ ($k \ge 1$, denom $\ge 1$; $\gamma_0 = 0$). **Exact.**
  - With $D_0 = 0$, $D_k = \frac{2k(k+r-1)}{2k+r-1}$ ($k \ge 1$), $(2k+r)\alpha_k = D_{k+1}$ and $(2k+r)\gamma_k = D_k$, telescoping gives $(2n+r-1)(x-y)K_{n,r}(x,y) = n(n+r-1)(Q_n(x)Q_{n-1}(y) - Q_{n-1}(x)Q_n(y))$ (checked explicitly at $n=1$ too). **Exact.**
  - Termwise division of $x^u y^v - x^v y^u$ by $x-y$ in $\mathbb{Z}[x,y]$ yields $(2n+r-1)S_{i,j}(n,r) = n(n+r-1)c_{i,j}$ with $c_{i,j} \in \mathbb{Z}$. **Exact.**
  - For $r=1$, trivial. For $r = \prod_{t=1}^s q_t$ ($q_t = p_t^{e_t}, e_t \ge 1$), both $n \equiv 0 \pmod{q_t}$ (giving $2n+r-1 \equiv -1 \pmod{p_t}$) and $n \equiv 1 \pmod{q_t}$ (giving $2n+r-1 \equiv 1 \pmod{p_t}$) yield $q_t \mid n(n+r-1)$ and $\gcd(2n+r-1, q_t) = 1$, hence $q_t \mid S_{i,j}(n,r)$ and by pairwise coprimality $r \mid S_{i,j}(n,r)$. **Exact.**

## 3. Independent Zero-Float Verification & Author Script

- **Independent script:** `/Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_richardson99.py` (written purely from `paper.tex` and `PROOF.md`, before reading `verify.py`). Uses pure exact integer polynomials and lcm-scaled exact integer row products (zero `fractions`, zero floats): verifies Lemma 1 ($p=0..12, s=1..12$), Lemma 2 Rodrigues/degree/leading/$Q_k(0)$/orthogonality and 3-term recurrence ($r=1..10, k=0..10$; Rodrigues $r,k \le 8$), and Lemma 3 + Christoffel–Darboux + exact $R_n S = r I_n$ + iff condition across all $272$ pairs ($r=1..10, n=1..20$; $r=11..16, n=1..12$; $122$ integral inverses).
- **Run command:** `.venv/bin/python -B -W error -u` on both scripts — **both exit code `0`**:
  ```text
  [PASS] Lemma 1: Beta integral recurrence & closed form (p=0..12, s=1..12)
  [PASS] Lemma 2 & 3-term recurrence: Rodrigues, deg, leading, Q_k(0), orthogonality (r=1..10, k=0..10)
  [PASS] Lemma 3 + CD + exact R_n*S=rI + iff characterization: 272 (r,n) pairs (122 integral inverses)
  ALL INDEPENDENT CHECK-2 SUITES PASSED
  === AUTHOR VERIFY ===
  Lemma 1 Beta integral OK (p=0..16, s=1..12+16-p)
  Lemma 2 Rodrigues-Leibniz, degree, leading, Q(0), orthogonality OK (r=1..8, 0<=m<=k<=8)
  3-term recurrence & Christoffel-Darboux OK (r=1..8, n=1..8)
  Inverse, S_11, and conjecture OK (384 pairs r=1..16, n=1..24; 160 integer inverses)
  ALL CHECKS PASSED
  ```
- **External AST audit** (checking for `float` constants/calls, `ast.Div`, `ast.Pow`, `pow`, and `math`/`random`/`numpy`/`scipy`/`decimal`/`fractions`/`cmath`/`statistics` imports):
  ```text
  check2_richardson99.py: bad=[]
  verify.py: bad=[]
  ```
