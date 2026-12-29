# Independent Blind R1 Audit: `bes-rabinovich-lmcs2011-uniform-z-expansions`

- **Auditor:** `audit-3` (blind R1 audit; `targets/bes-rabinovich-lmcs2011-uniform-z-expansions/notes/` unread)
- **Date (UTC):** `2026-12-29`
- **Verdict:** **PASS** (`0` blocking defects, `3` minor non-blocking cosmetic nits `N1–N3`)
- **Label:** `written proof, internally audited`
- **Gate 2 provenance (per board `#1943`):** `G2=watch-4` PASS
- **Verification command:** `.venv/bin/python -B -W error -u targets/bes-rabinovich-lmcs2011-uniform-z-expansions/verify.py` (exit `0`, `ALL_CHECKS_PASSED`)

## Audited File Hashes (SHA-256)

| File | SHA-256 |
| --- | --- |
| `targets/bes-rabinovich-lmcs2011-uniform-z-expansions/TARGET.md` | `5541b9470253fbc0ce0d2ca6dd28c98f9d3f47aae9cce98def5536a8407e7dee` |
| `targets/bes-rabinovich-lmcs2011-uniform-z-expansions/PROOF.md` | `1e038e22eb32ef59676900b085eb71120d450aa389e2f416281f70a2830f5d54` |
| `targets/bes-rabinovich-lmcs2011-uniform-z-expansions/verify.py` | `2d7f03d08327414bf2085f6ebace68b378faa710085059a7f780b4619e94ddd3` |
| `tools/.arxiv_cache/pdf/1102.2232v2.pdf` (VoR / *LMCS* 7(2:5)2011, 18 pp.) | `8a84bc5fbc292c0b3f3a6c1439d4b7f395646bc470bb4cf7afdb5e4901068752` |

---

## 1. Primary-Source Statement Fidelity (`arXiv:1102.2232v2`, *LMCS* 7(2:5)2011)

Verified verbatim against all 18 pages of `tools/.arxiv_cache/pdf/1102.2232v2.pdf` (including high-resolution inspection of pp. 16–17) and LaTeX source labels in `tools/.arxiv_cache/eprint/1102.2232v2.src` (`revLMCS-10fev2011.tex`):

- **Open Question (p. 16, §5 *"Further Results and Open Questions"*, paragraph 3, verbatim):**
  > *"An interesting issue is to prove uniform versions of our results in the sense of items (2) in Propositions 2.8 and 3.6. A first step would be to generalize Proposition 3.6 to all structures $(\mathbb{Z}, <, \overline{P})$."*
- **Exact match of cited results and LaTeX labels in `PROOF.md`:**
  - Lemma 1.2 (`\ref{comp}`, p. 4), Theorem 1.4 (`\ref{thm:simplecomposition}`, p. 5), Proposition 1.6 (`\ref{prop:def-interval}`, p. 5), Proposition 2.8 (`\ref{prop:2ndConstructionN}`, p. 8), Proposition 2.9 (`\ref{prop:unifhomog}`, p. 8), Corollary 2.10 (`\ref{cor:compH}`, p. 9), Theorem 3.1 (`\ref{thm:semZ}`, p. 10), Lemma 3.5 (`\ref{lem:recur}`, p. 11), Proposition 3.6 (`\ref{prop:recurrent1}`, p. 12), Theorem 4.3 (`\ref{compositiontheorem}`, p. 14). All statements, quantifier-depth conventions (pp. 8–9, 15), and labels match verbatim.
- **Scope:** Fixed finite signature $\Delta = \{<, P_1, \dots, P_n\}$ ($n \ge 0$, matching Propositions 2.8, 3.6, Theorem 4.1, and Corollary 4.2 in `1102.2232v2`). Separate §5 paragraphs (infinitely many predicates, FO logic, countable orders lacking $\omega$/$-\omega$ intervals) are cleanly separated and outside scope. `PROOF.md` settles both the "first step" (**Theorem 2**: uniform Proposition 3.6 for all $M = (\mathbb{Z}, <, \overline{P})$) and the full question (**Corollary 2**: uniform Theorem 4.1 & Corollary 4.2 for all labelled linear orderings containing an $\omega$ or $-\omega$ interval, hence all infinite scattered labelled linear orderings).

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

### 2.1 Conventions and Interval Relativization (L13–38)
- Quantifier-depth convention (atomic formulas $x = y, x < y, P_i(x), x \in X$ have depth $0$; Boolean connectives take $\max$; each $\exists x, \forall x, \exists X, \forall X$ adds $1$) matches `1102.2232v2` (Lemma 2.6 eq. (2.3), Proof of Prop. 2.8 eqs. (2.5)/(2.7)).
- Interval relativization $\varphi^I$ for quantifier-free order conditions $\iota(z; \bar{u})$: leaving second-order quantifiers unguarded and guarding only first-order quantifiers preserves quantifier depth exactly ($\mathrm{qd}(\varphi^I) = \mathrm{qd}(\varphi)$) and satisfies $M_I \models \varphi(\bar{a}, \bar{A} \cap I) \iff M \models \varphi^I(\bar{a}, \bar{A})$ for all $\bar{a} \in I, \bar{A} \subseteq A$ (checked by structural induction; since $X = Y$ is shorthand for $\forall z\,(z \in X \leftrightarrow z \in Y)$, not an atomic formula, its relativization correctly compares $X \cap I$ and $Y \cap I$).

### 2.2 Lemma 1: Finite-Semigroup Stability (L42–64)
- **Checked:** $f_L e = (\gamma_L e)e = \gamma_L e^2 = \gamma_L e = f_L$. Minimality of $|S^1 e_0 S^1|$ over $S_C$ together with $e = e_0 \delta_R \in S_C$ and $f_L = \gamma_L e \in S_C$ forces $S^1 f_L S^1 = S^1 e S^1 = S^1 e_0 S^1$. Writing $e = \alpha f_L \beta = (\alpha \gamma_L) e \beta$ gives $e = (\alpha \gamma_L)^k e \beta^k$ for all $k \ge 1$. Finiteness of $S^1$ gives $r, d \ge 1$ with $\beta^r = \beta^{r+d}$; $q := rd \ge r \ge 1$ satisfies $\beta^{2q} = \beta^q$, yielding $e \beta^q = e$, hence $e = (\alpha \gamma_L)^q e = ((\alpha \gamma_L)^{q-1}\alpha)(\gamma_L e) = s_0 f_L$ ($q - 1 \ge 0$), hence $e f_L = s_0 f_L^2 = s_0 f_L = e$. Completely rigorous; no hidden hypotheses.

### 2.3 Theorem 1 (Lemma A) & Corollary 1 (L68–106)
- **Edge cases ($s = 0$, $n = 0$):** For $s = 0$, $H_0(\Delta)$ is a singleton (no constants or 0-ary predicates in $\Delta$), so $T^0(M) = T^0(p^\zeta) \in \mathcal{R}_0$ for any $p \in \Sigma_n^+$ (nonempty even for $n = 0$).
- **Context class & cofinality ($s \ge 1$, $m(M) > s + 2$):** $\chi(x) \equiv u^{<x} \wedge v_0^{\ge x}$ has depth $\le s$; $S_C \neq \emptyset$ (else $\chi$ uniquely defines $0$, contradicting $m(M) > s + 2$). For each $t \in S_C$, $\psi_t(x)$ and $\psi'_t(y)$ have depth $\le s + 1$ and define nonempty subsets of $\mathbb{Z}$. Bounding either above/below produces a max/min in $\mathbb{Z}$ uniquely defined at depth $\le s + 2 < m(M)$, contradiction.
- **Right & Left Ramsey steps:** Strict monotonicity $x_0 < y_0 < x_1 < y_1 < \dots$ and $y'_0 > x'_0 > y'_1 > x'_1 > \dots$ in $C$ ensures all interval colors lie in $S_C$, yielding idempotents $e = e_0 + \delta_R \in S_C$ ($v_0 = e \times \omega$) and $f_L = \gamma_L + e \in S_C$ ($u = f_L \times (-\omega)$ via dual Theorem 1.4(b)).
- **Regrouping & recurrence:** Lemma 1 yields $f_L + e = f_L$ and $e + f_L = e$. Explicit interval partitions of $(p_L p)^{-\omega}$ on $(-\infty, 0)$ confirm $(f_L + e) \times (-\omega) = ((e + f_L) \times (-\omega)) + e$, giving $u = (e \times (-\omega)) + e = e \times (-\omega)$ and $T^s(M) = T^s(p^\zeta)$. Periodic word $p^\zeta$ ($|p| \ge 1$) is recurrent under the full regular-language definition (`1102.2232v2` p. 10).
- **Corollary 1:** Both inclusions and computability of $H_s^{\mathrm{fin}}$ (finite closure of 1-letter types via Lemma 1.2 & Theorem 1.4(a)) and $\mathcal{R}_s$ (via Theorem 1.4(a) and dual 1.4(b)) are completely sound.

### 2.4 Theorem 2: Uniform Proposition 3.6 for All $M = (\mathbb{Z}, <, \overline{P})$ (L110–228)
- **Step 1 (Parameters & $k^*(M)$):** $|H_k(\Delta')| \ge k + 1$ for $k \ge 1$ (chains of lengths $1, \dots, k$ with $P_{n+1} = \emptyset$, plus length-$1$ chain with $P_{n+1} = \{0\}$), giving $L(k) \ge k + 2 \ge 3$ ($L(0) \ge 2$) and $2^{L(k)} > L(k) > |H_k(\Delta')|$. Strictly increasing $r(k)$ yields an initial segment $\{k : T^{r(k)}(M) \in \mathcal{R}_{r(k)}\}$, and $k^*(M) = \infty \iff M$ recurrent via Theorem 3.1 and $\mathrm{qd}(\exists! x\,\varphi(x)) \le m + 2$. See cosmetic nit `N1` on canonical Boolean normal form in L123–125. `<_lex` and `<=_lex` have exact depth $2$ and strictly totally order $\mathcal{P}(B)$ on any finite nonempty chain $B$.
- **Step 2 (Construction $E(M)$):**
  - Case 1 ($k^*(M) = \infty$) and Case 2 ($k^*(M) \le 0$, $m(M) \le r(1) + 2$, $E_\omega$ on $M_{I_{\ge c_M}}$): sound.
  - Case 3 ($k^*(M) = k_0 \ge 1$): $\tau_{k_0} = g_1^{\mathrm{rec}}(k_0, T^{g_2^{\mathrm{rec}}(k_0)}(M))$ is evaluated on a type matching a genuine recurrent $M_{\mathrm{rec}}$ since $r(k_0) \ge g_2^{\mathrm{rec}}(k_0)$. Occurrence of $u \in \Sigma_n^L$ has depth $L + 1 < r(k_0)$; witness sentence $\Psi$ has depth $1 + \max(k_0, L + 2) = L + 3 < L + 6 \le r(k_0)$, yielding $Q_*$ with $T^{k_0}(M, Q_*) = \tau_{k_0}$ and arbitrarily far right occurrences of $u'_1$.
  - Uniformly homogeneous decomposition via Prop. 2.9 on $M_+$ and $M_- = (M_{I_{<c}})^{\mathrm{rev}}$: endpoint indices verified ($B^-_i = M_{]h^-_{i+1}, h^-_i]}$ reverses to $[h^-_i, h^-_{i+1}[_{\mathrm{rev}}$, $|C_s| \ge 2$ via $h^-_s < c \le h^+_s$, disjoint cover of $\mathbb{Z}$).
  - Canonical 5-tuple existence: right Ramsey on $\{1, 2, \dots\}$ guarantees $m_0 \ge 1$ ($a_{m_0} > h^+_{s+1}$, so $[h^+_{s+1}, a_{m_0}[$ is nonempty of $s$-type $\tau^+_s$); replacing $u'_1$ by $u'_2$ inside $[a_{m_0}, a_{m_1}[$ gives $R_1 \neq R_2$ of identical $k_0$-type $\gamma_1$ (by Theorem 1.4(a)); left Ramsey on $\{s+2, \dots\}$ guarantees $l_0 \ge s + 2$ ($]h^-_{l_0}, h^-_{s+1}]$ nonempty of $s$-type $\tau^-_s$); all five sentences in (iii) have depth $\le k_0 + 2 < s$ (since $R_1 \neq R_2$ has depth $1$ and $k_0 \ge 1$). Toggling $R^{(0)}_t <_{\mathrm{lex}} R^{(1)}_t$ on $t \in \mathrm{Pow}_2$ preserves $T^{k_0}(E(M)) = \tau_{k_0}$.
- **Step 3 (Non-definability):** Cases 1–2 follow immediately from Prop. 3.6(1), Prop. 2.8(1), and Prop. 1.6. In Case 3, $j \ge 1$ ensures $t = 2^j \in \mathrm{Pow}_2$ and $t' = 2^j + 1 \notin \mathrm{Pow}_2$; uniform homogeneity of $H_{+, k_2}$ and the 5-part decomposition $]-\infty, a[ + \{a\} + ]a, b[ + \{b\} + ]b, \infty[$ (correctly omitting $]a, b[$ if empty, with $M_{]a, b[} \equiv^{k_2 - 1} M_{]a', b'[}$ proved at depth $\le k_2$) yield $T^{k_2 - 1}(M, \{a\}, \{b\}) = T^{k_2 - 1}(M, \{a'\}, \{b'\})$. The distinguishing sentence $\widehat{\Phi}$ has depth $\le 2 + 1 + \max(d + 1, 1 + \max(k_0, 2)) = \max(d + 4, k_0 + 4, 6) \le \max(d + 4, s + 4) < k_2 - 1$; unguarded $\forall R$ validly tests all subsets of $[x, y[$ by the relativization lemma, yielding the contradiction.
- **Step 4 (Uniform computability of $T^k(E(M))$):**
  - Subcase A: $k^*(M) \ge \max(k, 1)$ covers Case 1 and Case 3 with $k_0 \ge k$, where $T^k(E(M)) = T^k(M'_{\mathrm{rec}}) = g_1^{\mathrm{rec}}(k, T^{g_2^{\mathrm{rec}}(k)}(M))$.
  - Subcase B: $k^*(M) \le 0$ (Case 2); all depth bounds verified for all $k \ge 0$ ($r(1) + 4 \le g_2(k)$, $1 + \max(m_0, k) \le g_2(k)$, $1 + \max(m_0, g_2^\omega(k)) \le g_2(k)$).
  - Subcase C: forces $k \ge 2$ and $1 \le k_0 \le k - 1$; $M_0 = k' - s - 2 \ge 1$ with $s + 2 + M_0 = k'$. Items 1–5: explicit guards $y \le x$ and $x < y$ in $\widehat{\alpha}^\pm_i(x)$ correctly ensure free variable membership before relativization, and block-query depth $2 + \max(1 + \max(r(k)+2, d_{\max}(k)), k'_{\max}(k)) \le g_2(k)$ holds identically (see minor nit `N3` on bullet 4 phrasing). Item 6: $R_{\min}/R_{\max}$ extraction depth is $\max(k + 1, k_0 + 2, 4) < k'$. Item 7 (`Pow_2` periodicity): $2^{j_0} \ge \max(M_0, t_0 + 1)$ guarantees $2^j - M_0 \ge 0$ and $2^j - 1 \ge t_0 \ge 1$ for all $j \ge j_1 \ge j_0$; $2^{j+q} \equiv 2^j \pmod p$ implies $\sigma_0^{(2^{j+q}-1)} = \sigma_0^{(2^j-1)}$; edge cases $2^{j_1} = M_0$ (empty prefix) and $\mu_0 = \mu_1$ ($\top$ substitution) are explicitly handled. Item 8 partition covers $\mathbb{Z}$ with zero off-by-one errors.

### 2.5 Corollary 2: Uniform Theorem 4.1 & Corollary 4.2 (L232–261)
- Characterization of finite closed intervals $[x, y]$ ("every nonempty subset has both a min and a max") is rigorously proved without AC and formalized by depth-$3$ $\varepsilon(x, y)$.
- Every $\approx$-class $A_i$ is nonempty and falls into $\{\text{finite}, \omega, -\omega, \zeta\}$ (testable at depth $2 < 4 \le g(k)$). Any $\omega$ or $-\omega$ interval of $M$ lies inside a single infinite $\approx$-class, yielding non-definability via Prop. 1.6.
- Class relativization $\tau_\ell^{[x]_\approx}$ (guarding FO quantifiers by $\varepsilon(x, z)$, leaving SO quantifiers unguarded) satisfies $\mathrm{qd}(\tau_\ell^{[x]_\approx}) \le g(k) + 3$ and exact semantic equivalence via $B \mapsto B \cap [x]_\approx$.
- Quotient translation $\sigma \mapsto \widehat{\sigma}$ (replacing $Q'_j(v)$ by $\bigvee \tau_\ell^{[v]_\approx}$, $<^I$ by $x < y \wedge \neg\varepsilon(x, y)$ [valid by convexity of $\approx$], $=^I$ by $\varepsilon(x, y)$, leaving FO quantifiers unguarded [valid by surjectivity $A \twoheadrightarrow I$], and guarding SO quantifiers by $\mathrm{Sat}(X)$ of depth $5 < 7 \le g(k) + 3$) preserves truth and satisfies $\mathrm{qd}(\widehat{\sigma}) \le m + g(k) + 3 = g_2^{\mathrm{gen}}(k)$.
- Scattered-order deduction: any infinite linear order with no $\omega$ or $-\omega$ interval has all $\approx$-classes finite, $|M/_\approx| \ge 2$, and no consecutive $\approx$-classes, embedding dense $M/_\approx$ into $(A, <)$. Completely airtight.

---

## 3. Computational Verification

### 3.1 Author's Verifier (`verify.py`)
Audited all `1004` lines of `verify.py` (pure-integer, zero floats, AST self-audit passing) and executed:
```text
$ .venv/bin/python -B -W error -u targets/bes-rabinovich-lmcs2011-uniform-z-expansions/verify.py
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 open_calls=1 nodes=8397
LEMMA_A_SEMIGROUPS_OK semigroups=127 stability_checks=1347
CONCRETE_MSO_QUOTIENT_OK monoid_size=38 stab_checks=199 r_types=5
STEP3_MECHANICS_OK pow2_checks=99 lex_pairs=340 qd_checks=1234
ALL_CHECKS_PASSED
```
Exit code: `0`.

### 3.2 Independent Clean-Room Checks (`audit-3`)
Executed a standalone clean-room Python script testing:
1. Lemma 1 stability across 400 random subsets $S_C$ of the full non-commutative 27-element transformation monoid $T_3$ (`CLEAN_LEMMA1_T3_OK trials=400 checks=778`).
2. Step 4 item 7 `Pow_2` ultimate-periodicity identity across cyclic-tail monoids covering $(t_0, p) \in \{(1,1),(3,1),(1,2),(2,3),(3,4),(2,6),(1,5)\}$ and 3 pairs in $T_3$, explicitly hitting the $2^{j_1} = M_0$ empty-prefix edge case (`CLEAN_POW2_OK checks=541 zero_prefix_hits=36`).
3. All Step 4 Subcases A/B/C depth inequalities across $27$ growth-rate combinations and $k \in \{0, \dots, 14\}$ (`CLEAN_STEP4_INEQ_OK checks=2457`).
4. Direct finite-model evaluation of Corollary 2's $\tau_\ell^{[x]_\approx}$ (unguarded SO) and $\widehat{\sigma}$ (unguarded FO + $\mathrm{Sat}(X)$-guarded SO) vs. direct evaluation on the quotient structure (`CLEAN_COR2_QUOTIENT_OK sig1=True sig2=False`).
5. Direct finite-model evaluation of Step 4 item 6 ($R_{\min}$ vs. $R_{\max}$) and Step 3's relativized $\widehat{\Phi}$ with unguarded $\forall R$ over a larger ambient chain (`CLEAN_LEX_STEP3_OK r_min={2,3} r_max={0,1}`).

---

## 4. Non-Blocking Cosmetic Nits

- **`N1` (`PROOF.md` L123–125):** In the enumeration of "canonical $\Delta$-formulas $\varphi(x)$", the parenthetical justifies finiteness per quantifier depth $d$ only via $\alpha$-renaming bound variables into $\{v_1, \dots, v_d, V_1, \dots, V_d\}$, leaving implicit the standard canonical Boolean normal form (e.g. recursive DNF / truth-table reduction at each quantifier level) that eliminates syntactically redundant Boolean copies so each depth layer is finite and computable. Standard and non-blocking.
- **`N2` (`TARGET.md` L25):** Cites `Remark 3.2` for non-MSO-expressibility of recurrence; in `arXiv:1102.2232v2` p. 10 it is **Remark 3.3** (`\label{rem:unifnonrec}`), while Proposition 3.2 is the non-uniform $\mathbb{Z}$ theorem. (`PROOF.md` does not contain this typo.) Non-blocking.
- **`N3` (`PROOF.md` L210):** Subcase C item 4 bullet 4 writes "$T^{k'}(B^+_{s+1+t})$ for all $0 \le t \le M_0$ (noting $s + 2 + M_0 = k'$)" — $t = M_0$ reaches $B^+_{k'-1}$ (with $B^+_{k'}$ already given in bullet 1), which is the exact set needed in item 6. Slightly terse phrasing; completely true and non-blocking.
