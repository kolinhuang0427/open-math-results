# Adversarial Audit: `targets/kpt-1205.1015-wronskian-roots`

- **Auditor:** `audit-2`
- **Timestamp (UTC):** `2026-11-28T20:49:03Z`
- **Target:** `targets/kpt-1205.1015-wronskian-roots/TARGET.md`
- **Counterexample Audited:** `targets/kpt-1205.1015-wronskian-roots/COUNTEREXAMPLE.md`
- **Primary Source Checked:** `arXiv:1205.1015v3` (`tools/.arxiv_cache/eprint/1205.1015/WronskienArXiv.tex`), Pascal Koiran, Natacha Portier, and Sébastien Tavenas, *"A Wronskian Approach to the Real $\tau$-Conjecture"* (*J. Symbolic Comput.* 68(2):195–214, 2015), Section 2 (Def. of $Z_I$, ll. 255–259; Wronskian, ll. 218–220; Theorem 3 `thm_main3`, ll. 355–362), Section 5 (proof of Theorem 3, ll. 968–1030), and Section 6 (`\begin{open*}`, ll. 1252–1259).
- **Verifier Executed:** `.venv/bin/python targets/kpt-1205.1015-wronskian-roots/verify.py` -> exit `0` (`PASS`).
- **Verdict:** **PASS**

---

## Audit Verification Checklist

1. **Exact primary-source fidelity:**
   - The verbatim Open question in `TARGET.md` (L17–19) and `COUNTEREXAMPLE.md` (L10–12) matches `WronskienArXiv.tex` Section 6 (ll. 1252–1259) word-for-word and symbol-for-symbol.
   - Conventions match Section 2 of `WronskienArXiv.tex`: $Z_I(g)$ counts distinct real roots of $g$ on $I$ (ll. 255–259; moreover all roots in the counterexample are simple, so multiplicity counting yields identical counts), $W(f_1, \dots, f_i) = \det\bigl((f_v^{(u-1)})_{1 \le u,v \le i}\bigr)$ (ll. 218–220), $I = \mathbb{R}$ is an infinite interval, $a_1 = a_2 = a_3 = 1$ are nonzero real constants, and $f_1, f_2, f_3 \in \mathbb{R}[x]$ are real analytic on $\mathbb{R}$ and linearly independent (since $W_3 \not\equiv 0$).

2. **Line-by-line independent verification of primary counterexample ($k = 3$, $I = \mathbb{R}$):**
   - $f_1(x) = x$, $f_2(x) = 1 - x^2$, $f_3(x) = x^4 - 4x^2 - x + 5$, $a_1 = a_2 = a_3 = 1$.
   - $S(x) = f_1(x) + f_2(x) + f_3(x) = x^4 - 5x^2 + 6 = (x^2 - 2)(x^2 - 3)$ has $4$ distinct real roots $\pm\sqrt{2}, \pm\sqrt{3}$, so $Z_{\mathbb{R}}(S) = 4$.
   - $W_1(x) = f_1(x) = x$ has $1$ distinct real root ($x = 0$), so $Z_{\mathbb{R}}(W_1) = 1$.
   - $W_2(x) = \det\begin{pmatrix} x & 1 - x^2 \\ 1 & -2x \end{pmatrix} = -2x^2 - (1 - x^2) = -(x^2 + 1) \le -1 < 0$ on $\mathbb{R}$, so $Z_{\mathbb{R}}(W_2) = 0$.
   - Adding columns $1$ and $2$ to column $3$ in $W_3(x) = W(f_1, f_2, f_3)$ gives $W_3(x) = W(f_1, f_2, S) = -(x^2 + 1)S''(x) + 2x S'(x) - 2 S(x) = -6x^4 - 12x^2 - 2 = -2(3x^4 + 6x^2 + 1) \le -2 < 0$ on $\mathbb{R}$, so $Z_{\mathbb{R}}(W_3) = 0$.
   - Conjectured inequality fails strictly:
     $$\text{LHS} = Z_{\mathbb{R}}(S) = 4 > 3 = (3 - 1) + 1 + 0 + 0 = (k - 1) + \sum_{i=1}^3 Z_{\mathbb{R}}(W_i) = \text{RHS}.$$

3. **Verification of the 2-parameter family (`COUNTEREXAMPLE.md` Section 3, L62–70):**
   - For all real $(a, b)$ with $4 < a < b < a^2/4$ (nonempty for every $a > 4$), $S(x) = x^4 - ax^2 + b$ has discriminant $a^2 - 4b > 0$ and $0 < \frac{a - \sqrt{a^2 - 4b}}{2} < \frac{a + \sqrt{a^2 - 4b}}{2}$, giving $4$ distinct real roots.
   - Direct expansion confirms $W_3(x) = -(x^2+1)(12x^2 - 2a) + 2x(4x^3 - 2ax) - 2(x^4 - ax^2 + b) = -6x^4 - 12x^2 - 2(b - a) \le -2(b - a) < 0$ on $\mathbb{R}$, so $Z_{\mathbb{R}}(W_3) = 0$ and LHS $= 4 > 3 =$ RHS throughout the family.
   - Structural sharpness remark for Theorem 3 (`thm_main3`, `WronskienArXiv.tex` ll. 355–362, 994–995) is accurate: $Z(S) = 4 = 2 + 0 + 0 + 2(1)$ with $Z_0^{-0} = 1$ at $x = 0$.

4. **Mechanical check:** `.venv/bin/python targets/kpt-1205.1015-wronskian-roots/verify.py` exited `0` (`PASS`) using exact SymPy polynomial arithmetic (`Poly.real_roots()`, zero floating-point arithmetic) on both the primary degree-4 instance and four rational/integer samples from the 2-parameter family.

**Conclusion:** Complete, elementary, exact, and airtight refutation of Koiran–Portier–Tavenas (2012/2015) Section 6 Open question. **AUDIT PASS.**
