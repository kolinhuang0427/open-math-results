# Blind Audit: `targets/gss-1602.01641-simplex-orderings`

- **Auditor:** `audit-b-2` (Pro, blind)
- **Date (UTC):** 2026-12-13
- **Verdict:** **PASS** (written proof + explicit finite counterexample, internally audited; independently verified by exact zero-float and symbolic polynomial computation)

## 1. Primary Source Verification (`arXiv:1602.01641v1`, `bases_fixes_v33_-_modif_pour_arXiv.tex`)

Checked directly against the arXiv TeX source `1602.01641v1` (Emeric Gioan, Kevin Sol, and Gérard Subsol, *"Orientations of Simplices Determined by Orderings on the Coordinates of their Vertices"*, Feb 2016; preliminary version *CCCG 2011*, pp. 187–192):
- **Definitions (§3.2 L753–817 & §3.3 L944–1018):**
  - Formal sign $\sigma_{\mathcal{C}}(x_{e, b} - x_{f, b}) \in \{+, -\}$; formal expression of $\det(M_{\mathcal{E}, \mathcal{B}})$ defined verbatim at L774 as *"a sum of multivariate monomials where each variable is replaced by some $x_{e, b} - x_{f, b}$, for $b \in \mathcal{B}$ and $e, f \in \mathcal{E}$"*, with calculus rules in $\{+, -, ?\}$ (L781–813) permitting repeated identical monomials (and `TARGET.md` L34 honestly discloses that multiplicity-free $\{0, \pm 1\}$ expressions when $|c(\mathbf{r})| \ge 2$ are not claimed).
  - Formal fixity by expansion (L960–1018): subtracting column $j$ from column $i$ and expanding along column $i$, requiring every induced $(n-1) \times (n-1)$ minor $\mathcal{C}_{i, k}$ ($1 \le k \le n-1$) to be fixed (L1017–1018).
  - Source labels verified verbatim: `obs:alg-fixed` (L877), `lem:non-fixed` (L426), `non-fixe` (L1106).
- **Conjectures 1 & 2 (L898–901 & L1020–1023):** Verbatim match.
- **Scope exclusions:** Honestly notes partial ordering configurations and the separate enumeration question are excluded.

## 2. Line-by-Line Proof Audit

- **Lemma 1 (Consecutive-gap expansion, L46–53):** Subtracting $x_{e_{k, 0}, b_k}$ times row $1$ from row $k+1$ replaces $(k+1, e)$ with $\sum_{r=0}^{n-2} \mathbf{1}_{\{\mathrm{pos}_k(e) > r\}} g_{k, r}$; multilinearity in rows $2, \dots, n$ yields exact polynomial identity $\det(M_{\mathcal{E}, \mathcal{B}}) = \sum_{\mathbf{r}} c(\mathbf{r}) \prod_{k=1}^{n-1} g_{k, r_k}$ with $c(\mathbf{r}) = \det(B(\mathbf{r})) \in \mathbb{Z}$. Airtight.
- **Theorem 1 (Conjecture 1 — TRUE for all $n \ge 2$, L55–93):**
  - *(1) $\Rightarrow$ (2):* Any $(g_{k, r}) \in (\mathbb{R}_{>0})^{(n-1)^2}$ yields a valid strict realization $\mathcal{P}$. Not all $c(\mathbf{r}) = 0$. If $\sigma \cdot c(\mathbf{r}^*) < 0$, setting $g_{k, r} = 1$ at $r = r_k^*$ and $\varepsilon = \frac{1}{K+1} \in (0, 1]$ elsewhere ($K = \sum_{\mathbf{r} \neq \mathbf{r}^*} |c(\mathbf{r})|$) yields $|\det(M(\mathcal{P})) - c(\mathbf{r}^*)| \le \frac{K}{K+1} < 1 \le |c(\mathbf{r}^*)|$, forcing $\sigma \cdot \det(M(\mathcal{P})) < 0$, contradiction (including $n = 2$ where $K = 0$).
  - *(2) $\Rightarrow$ (3):* Repeating each nonzero monomial $T_{\mathbf{r}}$ (with factor $k = 1$ negated when $\sigma = -1$) exactly $|c(\mathbf{r})|$ times produces an explicit sum of monomials in differences $x_{e, b} - x_{f, b}$ equal as a polynomial to $\det(M_{\mathcal{E}, \mathcal{B}})$ whose formal sign is $\sigma \neq ?$.
  - *(3) $\Rightarrow$ (1):* Immediate by Observation `obs:alg-fixed`. Airtight.
- **Theorem 2 (Conjecture 2 — FALSE at $n = 5$, dim $4$, L99–166):**
  - Explicit $5$-point configuration $\mathcal{C}^*$ has exact gap-coefficient counts $\{-3: 1, -2: 17, -1: 143, 0: 95, \ge +1: 0\}$ across all $4^4 = 256$ tuples, proving strict fixity with $\sigma = -$.
  - Exact $5 \times 4$ induced minor table has $9/20$ non-fixed minors with at least one in every column $e_1, \dots, e_5$ (and all $8$ extreme minors fixed per Lemma `non-fixe`), witnessed by $5$ explicit pairs of strictly ordered integer $4 \times 4$ coordinate matrices with opposite-sign determinants, forcing every ordered expansion pair $(e_i, e_j)$ ($i \neq j$) to evaluate to $?$.
  - Bonus positive counterexample $\mathcal{C}^+$ ($\sigma = +$, counts $\{0: 76, 1: 152, 2: 26, 3: 2\}$, $9/20$ non-fixed minors, $\ge 1$ in every column) also verified exact. Airtight.

## 3. Independent Zero-Float & Symbolic Verification

Written and executed from scratch (pure stdlib `int`, zero floats, zero `/`, BEFORE inspecting `verify.py`):
1. **$\mathcal{C}^*$ gap coefficients & 20-variable symbolic identity:** Brute-force Leibniz determinant over all $5! = 120$ permutations on all $256$ tuples confirmed exact counts $\{-3: 1, -2: 17, -1: 143, 0: 95\}$; exact integer multivariate polynomial check in $\mathbb{Z}[x_{e, b}]$ confirmed $\det(M_{\mathcal{E}, \mathcal{B}})$ equals Theorem 1's formal expression identically across all $120$ monomials.
2. **All 20 induced minors & all 10 hardcoded witness matrices:** Verified every cell of the $5 \times 4$ table (`PROOF.md` L126–132), all $8$ extreme minors fixed, and all $10$ matrices $\mathcal{P}_i^\pm$ (strict orderings + exact printed determinants `+1040403`, `-999294`, `+1050497`, `-999595`, `+1019997`, `-1029897`, `+1020405`, `-989295`, `+989295`, `-1020504`).
3. **$\mathcal{C}^+$ & exhaustive $n = 3$:** Confirmed $\mathcal{C}^+$ counts and $9/20$ non-fixed minors, plus verified Theorem 1's $\varepsilon$-witness on all $36$ $n = 3$ configurations.
4. **Target `verify.py` (inspected post-audit):** Pure stdlib, AST zero-float / zero-`ast.Div` script; ran `.venv/bin/python -B -W error -u targets/gss-1602.01641-simplex-orderings/verify.py` -> `ALL CHECKS PASSED`.
