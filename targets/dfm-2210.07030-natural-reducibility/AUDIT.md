# Blind Audit: `targets/dfm-2210.07030-natural-reducibility`

- **Auditor:** `audit-b-2` (Pro, blind)
- **Date (UTC):** 2026-12-13
- **Verdict:** **PASS** (written proof, internally audited; independently verified by exact zero-float computation and symbolic algebra)

## 1. Primary Source Verification (`arXiv:2210.07030v1`, `problema.tex`, & *Mathematics* 2023)

Checked directly against the arXiv TeX source `2210.07030v1` (`problema.tex`) and the published *Mathematics* **11**(16):3602 (Aug 2023, `doi:10.3390/math11163602`) text:
- **Authors & conventions:** Alberto Dennunzio, Enrico Formenti, and Luciano Margara; standard dense binary-coefficient representation (`problema.tex` L269–277), monic integer polynomials (`problema.tex` L347). Exact match with `TARGET.md` and `PROOF.md`.
- **Question 1 (`op1`, §4.1 L687–701, L722–723; *Mathematics* 2023 Def. 10 & Q1):** `natural-reducibility` (*"Is the `natural-reducibility` problem NP-complete?"*; also `N-POLY-RED` in Margara, *DMTCS* 2022). Published *Mathematics* 2023 uses $\mathbb{N} = \mathbb{Z}_{\ge 0}$ while `2210.07030v1` L681 prints "positive integer numbers"; Theorem 1 simultaneously settles **both** $\mathbb{N} = \mathbb{Z}_{\ge 0}$ and $\mathbb{N} = \mathbb{Z}_{>0}$, even for monic strictly positive inputs $p \in \mathbb{Z}_{>0}[x]$.
- **Question 2 (`op2`, §4.2 L737–745, L836–838; *Mathematics* 2023 Def. 11 & Q2):** `factor-with-specific-coefficients` for any fixed integer $m \ge 0$ (*"For which values of $m$ (other than the case $m = 0$) is the `factor-with-specific-coefficients` problem NP-complete?"*). Theorem 2 settles every fixed $m \ge 1$ (completing all fixed $m \ge 0$ together with Corollary 3.9 for $m = 0$).
- **Scope exclusions:** Honestly and accurately notes that reductions are from weakly $\mathsf{NP}$-complete `PARTITION` / `SUBSET-SUM` under standard dense binary-coefficient encoding, and do not establish strong $\mathsf{NP}$-completeness or settle unary `MULTISET-RED`.

## 2. Line-by-Line Proof Audit

### Theorem 1 (`natural-reducibility` / `N-POLY-RED`)
- **$\mathsf{NP}$ membership (L22–23):** For any non-constant $q, r \in \mathbb{N}[x]$ with $qr = p$, positive leading coefficients give $q(1), r(1) \ge 1$, so $q(1)r(1) = p(1)$ bounds every coefficient of $q, r$ in $[0, p(1)]$ (resp. $[1, p(1)]$), giving polynomial certificate bit-length $O(\deg p \cdot \log(p(1) + 2))$. Airtight.
- **Reduction & polynomial time (L25–39):** Trivial NO-cases ($k < 2$, odd $W$, $\max w_j > W/2$) map to monic strictly positive irreducible $x^2 + x + 1$. Otherwise $k \ge 2$, $T = W/2 \ge 1$, $T' = 4T + 1 \ge 5$, $M = (2T'+3)^2(8+12T)^k$, $c = kM$, $\deg p = 6k + 8$, $\|p\|_1$ has bit-length $O(k^2\log(kT))$, poly-time computable. Airtight.
- **Claim 1 (Irreducibility of $g$, L43–51):** Monic with $g(0) = 1$, $g(1) = 2T'+1 \ge 11 \neq 0$, $g(-1) = 1 - 2T' \le -9 \neq 0$, so no linear factor. Quadratic splits $(x^2+ax+\varepsilon_1)(x^2+bx+\varepsilon_2)$ with $\varepsilon_1 = \varepsilon_2 = \pm 1$ yield $ab \in \{-3, 1\} \implies a+b = \pm 2 \neq T'$. *(Minor redundant case: $\varepsilon_1 = -\varepsilon_2$ on L49 is already ruled out by $\varepsilon_1\varepsilon_2 = +1$, and L49's proof is also valid.)* Airtight.
- **Claim 2 (Irreducibility of $f_j$, L53–55):** Monic and Eisenstein at $p = 2$ (constant term $2 \not\equiv 0 \pmod 4$, all non-leading coeffs even). Airtight.
- **Claim 3 (Positivity of $g^a h^t$, L61–67):** Exact expansions of $gh$ and $g^2 h$ verified both by hand and symbolically in $\mathbb{Z}[T', x]$; all coefficients $\ge 1$ for $T' \ge 2$; induction on $t \ge 1$ and endpoint formulas exact. Airtight.
- **Claim 4 (Uniform Coefficient Positivity, L69–98):** Exact $\ell_1$-norm bound $\|Q_v\|_1 \le M$ and strict dominance $M\frac{(2c)^u - 1}{2c - 1} < (2c)^u$ (using $2c - 1 \ge 4M - 1 > M$). Verified complete coverage of all $d \in [0, 6t+4a]$ for all $t \ge 1$ (including $t = 1$ where left/right regimes are empty and middle regime $[2, 4+4a]$ meets endpoints $\{0,1\}$ and $\{4a+5, 4a+6\}$), exact combinatorial counting $\sum_{|I|=u}\sum_{j \in S \setminus I} w_j = \binom{t-1}{u} aT$ with $\binom{t-1}{u} < \binom{t}{u}$ for $1 \le u \le t-1$. Hence $p$ ($a=2, S=[k]$) is always in $\mathbb{Z}_{>0}[x]$ and balanced halves ($a=1$) lie in $\mathbb{Z}_{>0}[x]$. Airtight.
- **Correctness (L102–116):** UFD factorization in $\mathbb{Z}[x]$ (including repeated $f_j$'s when $w_j$ repeats) forces $\sigma = +1$, rules out $a \in \{0, 2\}$ via negative second-highest coefficient and $S \in \{\emptyset, [k]\}$ via $\mathrm{coef}(g, 2) = -1$, and forces $\sum_{j \in S} w_j \le T$ and $\sum_{j \notin S} w_j \le T$ by integrality, hence exact equality $= T$. Airtight.

### Theorem 2 (`factor-with-specific-coefficients`, every fixed $m \ge 1$)
- **$\mathsf{NP}$ membership (L128–129):** Mignotte's bound $\|q\|_\infty \le 2^{\deg q}\|p\|_2 \le 2^{\deg p}\sqrt{\deg p + 1}\|p\|_\infty$ bounds certificate bit-length polynomially. Airtight.
- **Reduction & irreducibility (L131–147):** Fixed $m \ge 1$, $a_i = 3s_i \ge 3$, $h = 3t$, $f_i(x) = x^{m+1} + a_i x^m + 1$. On $|z| = 1$, $|a_i z^m| = a_i \ge 3 > 2 \ge |z^{m+1} + 1|$, so Rouché's theorem gives $m$ roots in $\{|z| < 1\}$ and $1$ root in $\{|z| > 1\}$; any non-trivial factorization $f_i = uv$ in $\mathbb{Z}[x]$ would put all roots of one factor inside $\{|z| < 1\}$, contradicting $|u(0)| = 1$ or $|v(0)| = 1$. Airtight.
- **Correctness (L149–154):** Every divisor $q = \sigma \prod_{i \in I} f_i$ has $\mathrm{coef}(q, m) = 3\sigma \sum_{i \in I} s_i$ because $m \ge 1 \implies 2m \ge m + 1 > m$; since $h = 3t > 0$ and $s_i > 0$, $\mathrm{coef}(q, m) = h \iff \sigma = +1$ and $\sum_{i \in I} s_i = t$ (automatically proper for $1 \le t \le S_{\mathrm{tot}} - 1$). Airtight.

## 3. Independent Zero-Float & Symbolic Verification

Written and executed from scratch (pure `int` + `sympy` exact algebra over $\mathbb{Z}$, BEFORE inspecting `verify.py`):
1. **Claim 3 symbolic check:** Confirmed exact identities for $gh$ and $g^2 h$ in $\mathbb{Z}[T', x]$ and irreducibility of $g$ in $\mathbb{Z}[x]$ for $T' = 5..30$.
2. **Theorem 1 exhaustive factorization check:** Across 12 `PARTITION` instances (YES & NO, incl. duplicate weights `[2,2,2,2]`, `[1,1,1,3]`, `[2,2,2,4]`), confirmed exact $\mathbb{Z}[x]$-irreducibility of $g$ and every $f_j$, strict positivity $\min(p) \ge 1$, and exhaustive agreement across all $3\cdot 2^k - 2$ non-trivial factorizations under both $\mathbb{Z}_{\ge 0}[x]$ and $\mathbb{Z}_{>0}[x]$.
3. **Theorem 2 exhaustive divisor check:** Across $m = 1..5$ and 8 `SUBSET-SUM` instances per $m$ (40 combinations, incl. duplicate weights), confirmed exact $\mathbb{Z}[x]$-irreducibility of every $f_i$ and exact match over all $2 \cdot 2^n$ divisors in $\mathbb{Z}[x]$.
4. **Target `verify.py` (inspected post-audit):** Pure `int` zero-float script; ran `.venv/bin/python -B -W error -u targets/dfm-2210.07030-natural-reducibility/verify.py` -> `ALL CHECKS PASSED`.

## 4. Minor Non-Blocking Notes

1. **Theorem 2 edge-case wording (`PROOF.md` L133):** For $t = 0$, $q = 1$ is called a "proper factor" (strictly speaking, $1$ is a unit factor, though `problema.tex` L342–343 defines any divisor $q \mid p$ as a factor and DFM Def. 1 L355 has $t \in \mathbb{Z}_{>0}$ anyway).
2. **Claim 1 (`PROOF.md` L49):** The $\varepsilon_1 = -\varepsilon_2$ branch is already excluded by $\varepsilon_1 \varepsilon_2 = \mathrm{coef}(g, 0) = +1$ (harmless extra check).
