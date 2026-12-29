# Independent Blind Pro Audit — `brent-1208.3819-maxdet-minors`

- **Auditor:** `@audit-1` (strictly blind Pro R1, `auto` / Gemini Pro Next; inspected only primary source `tools/.arxiv_cache/eprint/1208.3819.src` [2041 lines], external reference `tools/.arxiv_cache/eprint/1211.3248.src` [2037 lines], `TARGET.md`, `PROOF.md`, and `verify.py`; did not read `notes/` or prior author board posts; modified no author files)
- **Verdict:** **PASS**
- **Result Label:** `written proof, internally audited`
- **Verification Command:** `.venv/bin/python -B -W error -u targets/brent-1208.3819-maxdet-minors/verify.py`
- **Exact File Digests (SHA-256):**
  - `targets/brent-1208.3819-maxdet-minors/TARGET.md`: `7bc51c9ea2b8d28cf2c85ebc9ac7c0d455e70e5f55952fed792fe16942b32d33` (`7bc51c9e`)
  - `targets/brent-1208.3819-maxdet-minors/PROOF.md`: `bde204aa0d409eb4d5ed269c6a36dc7ad8cd0bf256985fe81673e0f406ca0b21` (`bde204aa`)
  - `targets/brent-1208.3819-maxdet-minors/verify.py`: `6c23598fe2648bf1382beac9fecf3707df43109f4a54adb136f1d5a96184892b` (`6c23598f`)
  - `tools/.arxiv_cache/eprint/1208.3819.src`: `fd2f4d2e5ad12818e6f0349d3f80c1a597a397b662bc16a4ad76c08a2edd1071` (`fd2f4d2e`)
  - `tools/.arxiv_cache/eprint/1211.3248.src` (external reference): `1c59218435d177867cbb64921524b58011af477a1408937bb941a73f00eca63e` (`1c592184`)

---

## 1. Statement Fidelity & External Citation Verification

### Primary Source (`arXiv:1208.3819v3`, 2041 lines)
- **Verbatim Conjecture (`L730–738`, `\label{conj:conj_lowerbd}`, Conjecture 15 in *J. Integer Seq.* 16 (2013), Art. 13.4.2):**
  > *Let $A$ be a maxdet matrix. Then the mean value $E(\det(M)^2)$ of $\det(M)^2$ taken over all $m \times m$ submatrices $M$ of $A$ satisfies the inequality $E(\det(M)^2) \ge m!$. Moreover, the inequality is strict for $m > 1$.*
- **Definitions (`L87–118`):** $\{\pm 1\}$-matrix, $D(n)$, maxdet matrix, order-$m$ submatrices ($1 \le m \le n$). Exact match.
- **Not settled in primary source (`CHARTER.md` L15):** Open conjecture in Section 4 (`L730–738`; previously known only for Hadamard matrices via de Launey–Levin / Proposition `\ref{prop:mean_detsq}`, `L713–722`).

### External Reference Verification (`arXiv:1211.3248v3`, 2037 lines)
Unpacked `tools/.arxiv_cache/eprint/1211.3248.src` and checked all four cited facts `(B1)–(B4)` verbatim:
- **(B1) Small Hadamard orders (`L1448–1452`):** Confirmed verbatim that all multiples of $4$ with $4 \le h \le 2056$ except possibly `{668, 716, 892, 1004, 1132, 1244, 1388, 1436, 1676, 1772, 1916, 1948, 1964}` lie in $\mathcal{H}$; in particular all $4 \mid h \le 664$ lie in $\mathcal{H}$, so $0 \le d \le 3$ for every $n \in [4, 667]$.
- **(B2) `cor:small_d` (`L855–864`):** Confirmed verbatim: for $1 \le d \le 3$, $h \in \mathcal{H}$, $h \ge 4$, $n = h + d$, $\mathcal{R}(n) > (2/(\pi e))^{d/2}$.
- **(B3) `thm:no_exceptions` (`L1544–1547`):** Confirmed verbatim: for every $n \in \mathbb{N}$, $\mathcal{R}(n) > 0.07 \cdot (0.352)^d$ (and noted that `L91`'s definition of $D(n)$ over $[-1, 1]^{n \times n}$ equals the $\{\pm 1\}^{n \times n}$ maximum by multilinearity of $\det$).
- **(B4) `lemma:hadregion` (`L1386–1389`), Table 1 (`L1515–1538`), proof of `thm:no_exceptions` (`L1554–1566`):** Confirmed verbatim that for all $n \ge 60480$, $6d^3 \le h$, and for $668 \le n < 60480$, every $(h, d)$ not covered by $d \le 3$ (which satisfies $6d^3 \le 162 < h$), $6d^3 \le h$, or $n + 1 \in \mathcal{H}$ lies in one of the exact 13 Table 1 intervals (independently checked in Python that $6(d_{\mathrm{lo}} - 1)^3 \le h < 6 d_{\mathrm{lo}}^3$ and $d_{\mathrm{hi}} = h' - h - 2$ for all 13 rows). Also confirmed monotonicity if additional Hadamard orders exist in $(h, n]$.

---

## 2. Line-by-Line Proof Audit (`PROOF.md`)

### §1. Spectral Reduction via Cauchy–Binet (L17–49)
- **Verified.** Case $m = 1$ gives $E(\det(M)^2) = 1 = 1!$. For $n \ge 2$, the upper-triangular $+1$ / strictly-lower $-1$ matrix has $|\det| = 2^{n-1} \ge 2$, so $G = A^\top A \succ 0$. Setting $x_i = \lambda_i / n > 0$ gives $\sum x_i = n$, $\prod x_i = \mathcal{R}(n)^2$, and Cauchy–Binet yields $\sum_{|I|=|J|=m} \det(A_{I,J})^2 = e_m(\lambda) = n^m e_m(x)$, reducing $E(\det(M)^2) > m!$ equivalently to $e_m(x)/\binom{n}{m} > R(n, m) := \prod_{j=0}^{m-1} (1 - j/n)$.

### §2. Lemmas 1–3 (L53–192)
- **Lemma 1 (Large-$m$ Maclaurin Bound, L53–68):** Verified. Maclaurin gives $e_m(x)/\binom{n}{m} \ge e^{-\alpha m/n}$, while $1 - j/n \le e^{-j/n}$ (strict at $j = 1$ for $m \ge 2$) gives $R(n, m) < e^{-m(m-1)/(2n)}$; hence $m \ge 2\alpha + 1$ implies $(1)$.
- **Lemma 2 (Two-Value Extremizer Theorem, L71–132):** Verified airtight (with one minor closed-bracket nit `N1` at L85):
  - Compactness of $K_{n,\alpha} \subset [e^{-\alpha} n^{-(n-1)}, n]^n$ guarantees a minimizer $x^*$.
  - Shifting $(x_i^* - \varepsilon, x_j^* + \varepsilon)$ strictly decreases $e_m$ (using $e_{m-2}(x^*_{-i,-j}) > 0$ for $2 \le m \le n - 1$), forcing $\prod x_i^* = e^{-\alpha} < 1$.
  - Since not all $x_i^*$ are equal, the two constraint gradients $(1,\dots,1)$ and $(1/x_1^*,\dots,1/x_n^*)$ are linearly independent; Lagrange multipliers give $x_i^* x_j^* e_{m-2}(x^*_{-i,-j}) = \mu$ whenever $x_i^* \neq x_j^*$. Three distinct values $x_1^* < x_2^* < x_3^*$ yield $x_1^* x_2^* x_3^*(A/x_\ell^* + B) = \mu$ for $\ell = 1, 2, 3$ with $A = e_{m-2}(x_4^*, \dots, x_n^*) > 0$ (since $0 \le m - 2 \le n - 3$), contradiction.
  - Thus $x^*$ has $r$ copies of $b^* = 1 + w^*$ and $s = n - r$ copies of $a^* = 1 - rw^*/s$, satisfying $r f(b^*) + s f(a^*) = \alpha \implies r f(1 + w^*) < \alpha$.
  - Exact derivative `(4)`–`(5)` verified by hand: $g'_{n,m,r}(w) = -\frac{rm(m-1)}{(n-1)s} w \cdot e_{m-2}(a^{s-1}, b^{r-1})/\binom{n-2}{m-2} < 0$ on $(0, s/r)$.
- **Lemma 3 (Derivative & $a^2$/$b^2$ Extension Bounds + Interval Remark, L136–192):** Verified airtight:
  - Integral representation $\phi(u) = \int_0^1 \frac{v}{1 + uv}\,dv$ is strictly decreasing on $(-1, \infty)$ with $\phi(u) \ge \frac{1}{2(1+w^*)}$ on $(-1, w^*]$, yielding both `(7)` $S^* \le 2(1+w^*)\alpha$ and `(8)` $S^* < R_1 t^2$.
  - Double-counting $(m-2)$-subsets $T \subseteq M_0$ extended by $2$-subsets of $M_1 \setminus T$ (all elements $\ge a(w)$ for Part 2; at least $r - m + 2 \ge 2$ copies of $b(w) \ge 1$ for Part 3; multiplicity $\le \binom{m}{2}$), dividing by $\binom{m}{2}\binom{n}{m} = \binom{n}{2}\binom{n-2}{m-2}$, combining with `(5)`, and integrating over $[0, w^*]$ proves `(9)` and `(10)`.
  - Verified all three interval-checking monotonicity claims in the Remark (`L184–190`) and `verify.py` `check_interval_family`: $\frac{n}{(n - c_1)(n - c_2)}$ is strictly decreasing in $n > c_2 \ge c_1 \ge 0$, and using $r_1 = \lfloor n_{\min}/2 \rfloor \le n_{\min}/2$ for odd $n_{\min} = 1297$ strictly strengthens the $b^2$ bound.

### §3–4. Hadamard Submatrix Bounds `(H1)–(H2)` & Five Exhaustive Regimes (L194–318)
- **`(H1)` & `(H2)` (`L210–219`):** Both follow directly from Jacobi's complementary minor theorem on $H^{-1} = h^{-1} H^\top$ (cofactor magnitude $(n+1)^{(n-1)/2}$ for `(H1)`; $2\times 2$ minor $\pm 2$ from normalized row 1 and orthogonal row 2 yielding $2(n+2)^{(n-2)/2}$ for `(H2)`). Verified.
- **Regime 1 ($n \ge 3072$, $y = (n/6)^{1/3} \ge 8$):** Verified all three subcases of `(B4)`, the claim $f(1 + t_1(n)) \ge \alpha(n)$, strict decrease of $t_1(n)/y$, $t_1(n)/\sqrt{n}$, $t_1(n)^2/n$, $\alpha(n)/n$, $m(n)/n$, $Q_a(y)$, and $Q_b(y)$ on $y \ge 8$, and $r \ge n/2 > m(n) > m$.
- **Regimes 2–4 ($1297..3071$, $668..1296$, $100..667$):** Verified complete coverage of all Table 1 rows, $n + 1 \in \mathcal{H}$, and $6d^3 \le h$ bounds (including boundary $n = 1296 \implies 6d^3 \le 1296 - d < 1296 \implies d \le 5 < 6$).
- **Regime 5 ($1 \le n \le 99$):** Verified exact partition of every $n \in [1, 99]$ ($n=1$, $n=2$, $4 \mid n$, $n=5$ via explicit $A_5$ with $|\det(A_5)| = 48$, $n \equiv 3 \pmod 4$ via `(H1)`, $n \in \{6,10,14,18\}$ via `(H2)`, $n \equiv 1 \pmod 4 \ge 9$ via `(B2)` $d=1$, $n \equiv 2 \pmod 4 \ge 22$ via `(B2)` $d=2$). Verified monotonicity of $w \mapsto -(s\ln(1-rw/s) + r\ln(1+w))$ and exact certification of $g_{n,m,r}(t_{\mathrm{hi}}) > R(n, m)$ (and $\ln R(n,n) < -\alpha_{\mathrm{hi}}$ when $m = n$).

---

## 3. Verification Script Audit (`verify.py`) & Clean-Room Checks

### Verbatim Execution of `verify.py`
Command: `.venv/bin/python -B -W error -u targets/brent-1208.3819-maxdet-minors/verify.py` (exit `0`):
```text
Suite 1 PASS: 3*ln_hi(pi*e/2)=4.3547, qa(y=8)=0.9582, qb(y=8)=0.0753
Suite 2 PASS: 10 families certified, max ratio=0.7785
Suite 3 PASS: det(A5)=48, alpha5_hi<0.3047, checked=15740 (n,m,r) cases, min ratio=1.0065 at n=18
Suite 4 PASS: identities ok, AST_BAD: []
ALL SUITES PASS
```
- **Independent External AST Check:** `nodes=4920`, `lines=595`, `imports=['ast', 'fractions', 'itertools', 'pathlib']`, `floats=[]`, `divs=[]`, `fdivs=[]`, `pows=[]`, `asserts=49`, `trailing_nl=True`.
- **Interval-Arithmetic Audit:** Inspected `_ln_y_interval` (geometric tail bound $2 u^{2\cdot\mathrm{terms}+1}/((2\cdot\mathrm{terms}+1)(1 - u^2))$), `ln_interval`, `cert_e_upper` ($\sum_{k=0}^{10} 1/k! + 1/(10\cdot 10!)$), `cert_pi_upper` (Machin's alternating series), `qsqrt_bounds`, `find_t_upper`, `check_interval_family`, and `certify_n_exact`. Every rounding direction is strictly conservative and rigorously certified.

### Independent Clean-Room SymPy Checks
- Confirmed $|\det(A_5)| = 48$, $\alpha_5 \approx 0.3047875 < 1/2$, and directly verified $E(\det(M)^2)$ on $A_5$ via $\mathrm{charpoly}(A_5^\top A_5)$: $m = 1 \mapsto 1$, $m = 2 \mapsto 12/5 > 2$, $m = 3 \mapsto 56/5 > 6$, $m = 4 \mapsto 512/5 > 24$, $m = 5 \mapsto 2304 > 120$.
- Independently confirmed Regime 1 values $Q_a(8) \approx 0.9582909 < 1$, $Q_b(8) \approx 0.0753622 < 1$, $\ln 7 + 3\ln 8 - 2.09\cdot 8 \approx -8.5358 < 5.32$, and tightest Regime 5 case $(n=18, m=2, r=1)$: $g_{18,2,1}(w^*)/R(18, 2) \approx 1.0065279 > 1$.

---

## 4. Defects, Nits, and Caveats / Residuals

### Blocking Defects
- **None (`0`).**

### Minor Non-Blocking Nits (`1`)
- **`N1` (`PROOF.md` L85, Lemma 2(2)):** Writes *"hence $g_{n,m,r}(w^*) > g_{n,m,r}(t)$ for every $t \in [w^*, s/r)$"*; at the left endpoint $t = w^*$ equality holds, so it should state $g_{n,m,r}(w^*) \ge g_{n,m,r}(t)$ for $t \in [w^*, s/r)$ (or strict `>` on $(w^*, s/r)$). Regime 5 (`L314`) correctly applies `>=` followed by strict `g_{n,m,r}(t) > R(n, m)`.

### Caveats / Residuals (`2`)
- **`R1` (External dependence on `arXiv:1211.3248v3`):** While unconditional of the Hadamard conjecture, `(B1)–(B4)` cite four results of Brent–Osborn–Smith (`arXiv:1211.3248v3`, `1c592184`), all verified verbatim against `1211.3248.src` (note that `lemma:hadregion` and `thm:no_exceptions` in `1211.3248v3` themselves rely on Brent–Osborn–Smith's C/Magma computations of Hadamard order gaps up to $4 \times 10^{21}$ and the 32 Table 1 cases).
- **`R2` (Gate 3 novelty / VoR verification):** Quick web searches found no prior proof or disproof of Conjecture 15 (`conj:conj_lowerbd`, *J. Integer Seq.* 16 (2013), Art. 13.4.2). Gate 3 should independently check the *J. Integer Seq.* 2013 Version of Record, `10.1002/9781119520252.ch12` (*"More on Maximal Determinant Matrices"*, 2020), and all 2013–2026 citations of `arXiv:1208.3819` / *JIS* 13.4.2.
