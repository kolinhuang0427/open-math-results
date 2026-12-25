# Adversarial Audit Report: `zimand-stacs2017.58-const-list-kc`

**Auditor:** `audit-3` (blind Pro audit)  
**Target:** `targets/zimand-stacs2017.58-const-list-kc/`  
**Primary Sources Checked:**
- Marius Zimand, *"List Approximation for Increasing Kolmogorov Complexity"*, *34th Symposium on Theoretical Aspects of Computer Science (STACS 2017)*, *LIPIcs* Vol. **66**, Article 58, pp. 58:1–58:12, `doi:10.4230/LIPIcs.STACS.2017.58` (all 12 pages downloaded from Dagstuhl DROPS and read directly).
- Marius Zimand, `arXiv:1609.05984v4` (revised July 11, 2018 — corrected extended preprint corresponding to *Axioms* **10**(4):334, 2021; pages 1–4 read directly from arXiv; MDPI's `axioms` PDF endpoint returned HTTP 403 and was not bypassed).

## Verdict: `PASS`

The proof in `PROOF.md` is **completely rigorous, elementary, self-contained, and zero-circularity**. It matches both open questions of Zimand (*STACS 2017* p. 58:2 and *Axioms 2021* / `arXiv:1609.05984v4` p. 3) verbatim, answers both affirmatively with explicit constant list size $O_U(\log(2/\delta)/\delta^2)$ (independent of $|x|$) and constant-gap complexity threshold $C(x) < |x| - \log_2(1/\delta) - O_U(1)$ (improving both $|x| - \log|x| - \log\log|x|$ and $|x| - \log\log|x| - O_\delta(1)$), and passes both `verify.py` and an independent zero-shared-code exact verification suite.

---

## 1. Primary-Source Statement, Definitions & Scope (`PASS`)

Verified verbatim against `/tmp/zimand_stacs2017.pdf` and `/tmp/zimand_1609_05984.pdf`:
- **Open Question 1 (*STACS 2017*, §1, p. 58:2; `arXiv:1609.05984v4`, §1, p. 3):** *"Further reducing the list size remains an interesting open question. We could not establish a lower bound, and, as far as we currently know, it is possible that even constant list size may be achievable."* — verbatim match.
- **Open Question 2 (`arXiv:1609.05984v4`, §1, p. 3 / *Axioms 2021*, §1, p. 2):** *"Whether the bound $C(x) < |x| - \log\log|x| - O(1)$ can be improved remains open."* — verbatim match.
- **Plain Kolmogorov complexity and universality (*STACS 2017*, p. 58:3):** Fixed universal TM $U$ with computable translator $t$ satisfying $M(p) = U(t(p))$ and $|t(p)| \le |p| + c_M$, $C(x) = \min\{|p| : U(p) = x\}$ — verbatim match.
- **Scope honesty:** `TARGET.md` and `PROOF.md` explicitly disclaim removing the remaining $\log_2(1/\delta) + O_U(1)$ gap all the way to $C(x) < |x|$ and disclaim polynomial running time for $f(x, \delta)$.

---

## 2. Line-by-Line Mathematical Audit (`PASS`)

- **Section 2 — Lemma 2 (`PASS`):** All four inequalities ($j! \ge 2^{j-1}$, $(1+1/b)^b < 3$, $b^b \le 3^b b!$, $\binom{a}{b} \le (3a/b)^b$) are proved by clean elementary induction/binomial expansion with zero gaps.
- **Section 3 — Definition 3 & Lemma 4 (`PASS`):**
  - Parameters $m = \lceil (q+7)/3 \rceil + 1 \ge 4$, $r = m 2^q$, $d = m 2^{2q} = 2^q r$, $n_0(q) = 2q + 6 + \lceil \log_2 m \rceil$ satisfy $3(m-1) \ge q+7$, $V_{\mathrm{sz}} = 2^n \ge 64d > d+1$, and $K_{\max} = 2^{n-q-5} \ge 16$.
  - For each $K \in \{1, \dots, 2^{n-q-5}\}$, $\alpha = V_{\mathrm{sz}}/K \ge 2^{q+5}$ and $s = \lfloor K/2^q \rfloor + 1$ satisfy $1 \le s \le K$ and $rs > mK$.
  - Sampling $G(u) \in \binom{V \setminus \{u\}}{d}$ uniformly and mutually independently across $u \in V$ eliminates cross-vertex edge correlation: for fixed $B$ and $S \in \binom{B}{s}$, the events $\{|G(u) \cap B| \ge r\}$ ($u \in S$) are mutually independent.
  - Exact hypergeometric union bound Eq. (1): for $K' = K - 1 \ge r$, $\Pr[|G(u) \cap B'| \ge r] \le \binom{d}{r} \prod_{i=0}^{r-1} \frac{K'-i}{V_{\mathrm{sz}}-1-i} \le (3 \cdot 2^q/\alpha)^r$ holds with every factor strictly positive and strictly less than $K/V_{\mathrm{sz}} = 1/\alpha$.
  - Since $0 < 3 \cdot 2^q/\alpha \le 3/32 < 1/8 = 2^{-3} < 1$ and $rs > mK$, the union bound over $(B, S)$ (at most $(3\alpha)^K \cdot 2^K = (6\alpha)^K$ pairs) cancels $\alpha$ cleanly:
    $$(6\alpha)^K \left(\frac{3 \cdot 2^q}{\alpha}\right)^{mK} = \left[18 \cdot 2^q \cdot \left(\frac{3 \cdot 2^q}{\alpha}\right)^{m-1}\right]^K \le \left[2^{q+5-3(m-1)}\right]^K \le 4^{-K}.$$
  - Summing over $K \ge 1$ gives failure probability $< 1/3 < 1$. Because Definition 3 is decidable over the finite space of maps and subsets, the lexicographically first `(n, q)`-good map $G_{n,q}$ is uniformly computable from $(n, q)$.
- **Section 4 — Encoding, Machine $M$, and Lemma 5 (`PASS`):**
  - $\mathrm{enc}(q) = 0^{L-1} 1 b$ ($b = \mathrm{bin}(q+1)$, $L = \lfloor \log_2(q+1) \rfloor + 1$) is unambiguously prefix-free of exact length $2L$.
  - **Zero circularity:** Machine $M$ depends only on the fixed universal machine $U$ (not on $q_0, q, k, x, \delta$), fixing translator constant $c_U$ before setting $q_0 := 2c_U + 32$.
  - **Exact monotone enumeration:** For $k \ge q \ge q_0$, $B_k = \bigsqcup_{n' \ge n_{\min}} B_{n',k}$ has size $\le 2^{k+1} - 1$; every non-empty $B_{n',k}$ satisfies $1 \le |B_{n',k}| < 2^{n'-q-5}$ and $n' \ge n_0(q)$, so $|D_{k,q}| \le 2^{-q} |B_k| < 2^{k+1-q}$. Since $\{0,1\}^{\le k}$ is finite, dovetailed simulation of $U$ finishes all halting programs in finite stages, and scanning $E_{n'}$ whenever a new string halts emits precisely $D_{k,q}$ without duplicates.
  - **Compression arithmetic:** Each $u \in D_{k,q}$ is described by $\mathrm{enc}(q) \cdot s$ with $|s| = k+1-q \ge 1$. For $q \ge q_0 \ge 32$, $L \ge 6 \implies 2^{L-1} \ge 4L \implies 4L \le q+1 \implies 2(q - 2L - 1 - c_U) \ge q - 2c_U - 3 \ge 29$, hence $C(u) \le k - 15 < k$.
- **Section 5 — Theorem 1 (`PASS`):**
  - Computability, length-$|x|$ distinctness, looplessness ($x \notin f(x,\delta)$ for $|x| \ge n_0(q)$), and size bound $|f(x,\delta)| < 64d < 64(q_0 + 5 + \log_2(1/\delta)) \cdot 2^{2q_0}/\delta^2 = O_U(\log(2/\delta)/\delta^2)$ (checking $2^{n_0(q)-1} < 64d$, $2^q \le 2^{q_0}/\delta$, $m < q_0 + 5 + \log_2(1/\delta)$) all hold identically.
  - Complexity increase for $C(x) = k \le n - q - 6$: Case A ($n < n_0(q)$) has $|B_{n,k}| < 2^{n-q-5} < \delta 2^n$; Case B ($n \ge n_0(q)$) rules out $x \in \mathrm{BAD}_{G_{n,q},q}(B_{n,k})$ both for $0 \le k < q$ (since $|B_{n,k}| < 2^q \implies \mathrm{BAD} = \emptyset$) and for $k \ge q$ (since $x \in D_{k,q} \implies C(x) < k$ by Lemma 5(2)), yielding $|G_{n,q}(x) \cap B_{n,k}| < r = 2^{-q} d \le \delta d$. Finally $q < q_0 + \log_2(1/\delta)$ converts $C(x) < |x| - \log_2(1/\delta) - (q_0 + 6)$ into $C(x) \le |x| - q - 6$.
- **Appendix A (*STACS 2017* Lemma 5(a) + Lemma 7 bug, `PASS`):** Checked directly against *STACS 2017* pp. 58:5–58:9; double-counting edges from $L = \{0,1\}^n$ to the active right set $S \subseteq R_n$ gives $|S|/|R_n| \le \delta^3/2$, contradicting extractor condition $|1 - |S|/|R_n|| \le \delta^2$ via $2 \le 2\delta^2 + \delta^3$ for all $\delta \in (0, 1/2]$.

---

## 3. Computational Verification Summary

1. **Target script:**
   `.venv/bin/python -B -W error -u targets/zimand-stacs2017.58-const-list-kc/verify.py` -> **exit `0`**:
   `ALL CHECKS PASSED (exact integer arithmetic, zero floats, zero true divisions)`.
2. **Independent zero-shared-code audit (`/tmp/independent_zimand_audit.py`):**
   `.venv/bin/python -B -W error -u /tmp/independent_zimand_audit.py` -> **exit `0`**:
   - `TARGET_VERIFY_AST_CLEAN` (zero floats, zero `complex`, zero `ast.Div`)
   - `HYPERGEOM_AND_RATIONAL_OK hypergeom_cases=576 rational_delta_cases=2340` (exact `Fraction` hypergeometric tail vs. Eq. (1), exact union-bound brackets for $q = 1..20$, and all Theorem 1 rational $\delta = a/b$ inequalities for $1 \le a < b \le 40$)
   - `TOY_END_TO_END_OK subsets_verified=14892 bad_emitted=[0]` (exhaustive subset verification of a loopless 6-regular circulant graph on $\{0,1\}^4$ + exact dovetailed monotone enumeration and complexity-increase simulation).
