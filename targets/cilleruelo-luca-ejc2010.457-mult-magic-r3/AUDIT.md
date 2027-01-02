# Independent Adversarial Audit: `cilleruelo-luca-ejc2010.457-mult-magic-r3`

- **Verdict:** **`PASS`** (`0` blocking defects, `0` nits)
- **Audited Artifacts:**
  - [TARGET.md](TARGET.md) — `47` lines, `4,700` B, SHA-256 `b52eea6ce56ac9780d17f4070bfa547edd5ed8970271ba5e6a0d9237c21fce64` (`sha8=b52eea6c`)
  - [PROOF.md](PROOF.md) — `168` lines, `18,110` B, SHA-256 `f0136a9995fb2fc0bf186178a817694b702564fda012c82fbbc27c7aa495906a` (`sha8=f0136a99`)
  - [verify.py](verify.py) — `439` lines, `14,790` B, SHA-256 `1a501c2f5f925ecfc28b5475e792dcd29d3c3592737a3d0165ed17c566a1169e` (`sha8=1a501c2f`)
- **Primary VoR PDF Verified:** Javier Cilleruelo and Florian Luca, *"On multiplicative magic squares"*, *The Electronic Journal of Combinatorics* **17** (`2010`), `#N8`, pp. `1–8` (`doi:10.37236/457`). Official *E-JC* VoR PDF fetched from `combinatorics.org` and verified byte-for-byte (`116,135` B, SHA-256 `04dbd0a6477616fb11a03fd3070b13d64fa08529ff4724ad44b6fc790809d76f`, exact match to [TARGET.md](TARGET.md) L11 & L19; pp. 1–3 inspected visually).

---

## Executive Summary

The submission gives a completely rigorous, self-contained, elementary proof resolving **Problem 3 for order $r = 3$** of Cilleruelo and Luca (*E-JC* **17**, 2010, `#N8`, p. 3), establishing
$$N_3(x) = \frac{1}{54\pi^4}\, x^{1/3} (\log x)^4 + O\!\left(x^{1/3} (\log x)^3\right), \qquad N_3^{D_4}(x) = \frac{1}{432\pi^4}\, x^{1/3} (\log x)^4 + O\!\left(x^{1/3} (\log x)^3\right).$$
Every lemma, boundary case, asymptotic error term, combinatorial classification, exact constant, literature/license disclosure, and standalone pure-integer verification suite passed independent adversarial checking with zero blocking defects and zero nits.

---

## 1. Primary Literature, License & Scope Verification

- **Visual VoR inspection (`ejc_v17i1n8.pdf`, pp. 1–3):**
  - **p. 1:** Verified authors, title, venue (`THE ELECTRONIC JOURNAL OF COMBINATORICS 17 (2010), #N8`), submission/publication dates (`Submitted: Apr 22, 2008; Accepted: Jan 8, 2010; Published: Jan 14, 2010`), and exact verbatim definition requiring *"distinct positive integers"*. Confirmed that **no CC-BY badge is printed** on the pre-2018 VoR PDF, matching [TARGET.md](TARGET.md) L9 & L19 accurately.
  - **p. 3:** Verified Problem 3 verbatim (*"Find an asymptotic estimate for the number of multiplicative magic squares $A$ of order $r$ (for example when $r = 3$) having $p(A) \le x$."*), as well as the accurate scope disclosure that Problems 1–2 (p. 3) and Problem 3 for $r \ge 4$ remain open.
- **Prior-art check:** Crossref records `0` citations for `10.37236/457` and web searches found no prior published resolution of Problem 3 for $r = 3$.

---

## 2. Line-by-Line Mathematical Audit

### 2.1 Lemma 1: Exact Bijection $\Phi : \mathcal{P}(Y) \to \mathcal{M}_3(x)$ ([PROOF.md](PROOF.md) Section 1, L11–L50) — **VERIFIED**

- **Well-definedness:** Checked all 9 entries and all 8 line products (3 rows, 3 columns, 2 main diagonals) independently both symbolically and programmatically: every line product equals $(d a_1 a_2 b_1 b_2)^3 = m^3$, and for $m \in \mathbb{Z}_{\ge 1}$ and $x \ge 1$, $m^3 \le x \iff m \le \lfloor x^{1/3} \rfloor = Y$.
- **Injectivity:** $x_{22} = m$, $x_{11}/x_{22} = a_1/a_2$, and $x_{13}/x_{22} = b_1/b_2$ in lowest terms uniquely determine $(a_1, a_2)$, $(b_1, b_2)$, and $d = m / (a_1 a_2 b_1 b_2)$.
- **Surjectivity:** Multiplying row 2, col 2, and both diagonals yields $P^4 = P^3 m^3 \implies P = m^3$ ($m \le Y$), uniquely forcing all 6 remaining entries ($x_{33} = m^2/a$, $x_{31} = m^2/c$, $x_{12} = m^3/(ac)$, $x_{32} = ac/m$, $x_{21} = cm/a$, $x_{23} = am/c$). Prime-by-prime $p$-adic valuations satisfy $v_p(a_1) + v_p(a_2) = |u_p|$ and $v_p(b_1) + v_p(b_2) = |v_p|$ (by coprimality), and integrality of $x_{12}, x_{21}, x_{23}, x_{32}$ is equivalent to $c_p \ge \max(|u_p + v_p|, |u_p - v_p|) = |u_p| + |v_p| = v_p(a_1 a_2 b_1 b_2)$ for all primes $p$, proving $d = m/(a_1 a_2 b_1 b_2) \in \mathbb{Z}_{\ge 1}$ and $X = \Phi(d, a_1, a_2, b_1, b_2)$.

### 2.2 Lemma 2 & Proposition 1: Elementary Piltz & Möbius Asymptotic ([PROOF.md](PROOF.md) Section 2, L54–L99) — **VERIFIED**

- **Lemma 2 ($T_k(Z)$ induction for $k \ge 2$, $Z \ge 2$):**
  - Base case $k = 2$: $T_2(Z) = \sum_{1 \le a \le Z} \lfloor Z/a \rfloor = Z \log Z + O(Z)$ is exact.
  - Inductive step ($k - 1 \to k$, $k \ge 3$): properly handles $2 \le Z < 4$ ($O_k(1) = O_k(Z(\log Z)^{k-2})$), splits $Z \ge 4$ at $Z/2$ where $Z/2 < a \le Z \implies 1 \le Z/a < 2 \implies T_{k-1}(Z/a) = \tau_{k-1}(1) = 1$, cleanly handles $k = 3$ ($(\log(Z/a))^0 = 1$ since $\log(Z/a) \ge \log 2 > 0$), and applies the integral test to the nonnegative strictly decreasing function $f(t) = (\log(Z/t))^{k-2}/t$ on $[1, M+1] \subseteq [1, Z]$ ($M = \lfloor Z/2 \rfloor \ge 2$, $Z/2 < M + 1 \le Z$).
- **Proposition 1 ($S(Y)$ for $Y \ge 2$):**
  - Exact multiplicative identity $c_2(n) = 2^{\omega(n)} = \sum_{k^2 \mid n} \mu(k)\tau(n/k^2)$ and Dirichlet convolution $1 * c_2 * c_2 = (g * g) * \tau_5$ yield $S(Y) = \sum_{k_1^2 k_2^2 \le Y} \mu(k_1)\mu(k_2) T_5(Y/(k_1^2 k_2^2))$.
  - Small-argument region ($\sqrt{Y/2} < k_1 k_2 \le \sqrt{Y}$, $T_5(Z) = 1$) is $O(Y^{3/4}) = O(Y(\log Y)^3)$ via $\tau(K) \le 2\sqrt{K}$.
  - Main region ($k_1 k_2 \le \sqrt{Y/2}$, $Z \ge 2$) applies Lemma 2 ($k = 5$); binomial expansion of $(\log Y - 2\log(k_1 k_2))^4$ and convergence of $\sum_{K=1}^\infty \tau(K)(\log K)^j / K^2 \le 2 \sum K^{-3/2}(\log K)^j < \infty$ keep all $j \ge 1$ and $O(Y(\log Y)^3 / (k_1^2 k_2^2))$ terms within $O(Y(\log Y)^3)$.
  - Tail completion ($k_1 k_2 > \sqrt{Y/2}$) has size $O(Y^{-1/4}) \cdot Y(\log Y)^4 = O(Y^{3/4}(\log Y)^4) = O(Y(\log Y)^3)$.
  - Absolute convergence justifies $\left(\sum \mu(k)/k^2\right)^2 = (6/\pi^2)^2 = 36/\pi^4$, yielding exact constant $\frac{36}{24\pi^4} = \frac{3}{2\pi^4}$.
  - Independent numerical check up to $Y = 20{,}000$ confirmed $(S(Y) - \frac{3}{2\pi^4} Y (\log Y)^4)/(Y (\log Y)^3)$ decreases monotonically toward the theoretical second-order coefficient $\frac{6}{\pi^4}(5\gamma - 1 - 4\zeta'(2)/\zeta(2)) \approx 0.2566$ (`0.5213` at $10^2$, `0.4145` at $10^3$, `0.3816` at $5000$, `0.3628` at $20000$).

### 2.3 Section 3: Degeneracy Bound $D(Y) = O(Y (\log Y)^2)$ ([PROOF.md](PROOF.md) L103–L129) — **VERIFIED**

- Independently parsed and verified **every single one** of the $\binom{9}{2} = 36$ cell pairs in the table of [PROOF.md](PROOF.md) L109–L118 against the $(\alpha, \beta)$ exponent matrix: exact match on all 36 pairs and all 8 primitive relation multiplicities ($9 + 9 + 5 + 5 + 2 + 2 + 2 + 2 = 36$).
- Verified independently for $Y \le 300$ (`30,556` total, `10,860` degenerate, `19,696` distinct) that a reduced 5-tuple yields a non-distinct square iff it satisfies at least one of the 8 primitive relations.
- Verified all 8 bounds rigorously: $(0, 1)$ and $(1, 0)$ fix $b_1 = b_2 = 1$ or $a_1 = a_2 = 1$ (leaving $\le T_3(Y) = O(Y(\log Y)^2)$); $(1, \pm 1)$ give $d a_1^2 a_2^2 \le Y$ ($\le Y\zeta(2)^2 = O(Y)$); $(1, \pm 2)$ and $(2, \pm 1)$ preserve coprimality upon squaring and give $d b_1^3 b_2^3 \le Y$ or $d a_1^3 a_2^3 \le Y$ ($\le Y\zeta(3)^2 = O(Y)$). Union bound gives $D(Y) = O(Y(\log Y)^2)$.

### 2.4 Section 4: Substitution $Y = \lfloor x^{1/3} \rfloor$ & $D_4$-Freeness ([PROOF.md](PROOF.md) L133–L149) — **VERIFIED**

- For $x \ge 8$, $Y = x^{1/3}(1 + O(x^{-1/3}))$ and $\log Y = \frac{1}{3}\log x + O(x^{-1/3})$ yield $Y(\log Y)^4 = \frac{1}{81} x^{1/3}(\log x)^4 + O((\log x)^4)$ and leading constant $\frac{3}{2\pi^4} \cdot \frac{1}{81} = \frac{1}{54\pi^4}$.
- Every non-identity $g \in D_4$ preserves the 8 magic lines and moves at least one cell $(i, j) \mapsto g(i, j) \neq (i, j)$, so $D_4$ acts freely on squares with 9 distinct entries, yielding $N_3^{D_4}(x) = N_3(x)/8 = \frac{1}{432\pi^4} x^{1/3} (\log x)^4 + O(x^{1/3}(\log x)^3)$.

---

## 3. Verifier & Hygiene Audit

- **Execution & AST purity ([verify.py](verify.py)):**
  - Ran `.venv/bin/python -u -B -W error verify.py` under `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`: exit codes `[0, 0]`, empty stderr, deterministic output:
    ```text
    PASS ast_nodes=3968 floor_div_ops=0 open_calls=1 bij_y30_all=866 bij_y30_dist=336 s500=63488 mobius_checked=201 pairs=36 consts=1/54,1/432 adversarial=OK
    ```
  - Independent AST audit: `3,968` nodes, imports strictly `['ast', 'signal', 'sys']`, `0` `ImportFrom`, `0` `/`, `0` `//`, `0` `**`, `0` float literals, `signal.alarm(30)` active, hardened `ast_self_audit()`.
  - Genuine unmasked brute-force checks confirmed across all 5 suites (`suite_bijection_and_d4(30)`, `suite_mobius_tau5(500)`, `suite_36_pairs_and_constants`, `suite_adversarial`).
- **Hygiene:**
  - [TARGET.md](TARGET.md): `2` `$$`, `76` `$` (balanced), relative links only (`PROOF.md`, `verify.py`), zero unauthorized path/handle/format leaks (YAML `status:`/`owner:` preserved).
  - [PROOF.md](PROOF.md): `50` `$$`, `496` `$` (balanced), relative link only (`verify.py`), zero path/handle/format leaks.
  - [verify.py](verify.py): pure integer/AST logic, deterministic `RC=0`, zero cache artifacts.
