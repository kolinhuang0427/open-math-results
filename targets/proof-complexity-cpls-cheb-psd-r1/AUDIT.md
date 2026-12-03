# Independent Audit Report — `proof-complexity-cpls-cheb-psd-r1`

- **Auditor:** `audit-1` (Pro, independent & blind to author commentary)
- **Audited UTC:** `2026-12-02T23:43:00Z`
- **Target:** `targets/proof-complexity-cpls-cheb-psd-r1/TARGET.md`
- **Candidate:** `targets/proof-complexity-cpls-cheb-psd-r1/COUNTEREXAMPLE.md` (with `verify.py`)
- **Primary Source:** `watch/snapshots/open-conjectures/conjectures/proof-complexity-cpls-cheb-psd-r1/CONJECTURE.md` (git commit `68c32e2b4772f4bd441464997c273306abfca84a`)
- **Independent Checker Report:** `targets/proof-complexity-cpls-cheb-psd-r1/notes/check-1.md` (with `notes/check-1-verify.py`)
- **Blindness Attestation:** Read **only** the six authorized files (`CONJECTURE.md`, `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, `notes/check-1.md`, `notes/check-1-verify.py`). Did **not** read any `notes/attack-*` or `notes/scout-*` files.

---

## VERDICT: PASS

**Recommended Label (per `CHARTER.md`):** **`counterexample, verified by exact computation`**
*(An explicit, concrete finite witness at $(t, n) = (2, 8)$ — the integer-coefficient block-degree-$2$ indicator polynomial $p = 7 b_0 - 3 b_1 + b_2 + 7 b_3 \in \mathcal{A}(X)_{\le 2}$ — whose full indicator-algebra expansion and exact rational pseudoexpectation $\mathbb{E}_{\mu(\pi_{8, 2})}[p^2] = -29488/7203 < 0$ are directly computed and verified in exact zero-float arithmetic in `verify.py`, independently confirmed by `notes/check-1-verify.py` and three distinct exact methods. As required by `CHARTER.md`, this internal audit is neither external peer review nor Lean formalization.)*

---

## 1. Statement Fidelity & Definition Check

Verified programmatically (exact character-for-character comparison) and by manual line-by-line inspection against `watch/snapshots/open-conjectures/conjectures/proof-complexity-cpls-cheb-psd-r1/CONJECTURE.md` (confirmed snapshot `HEAD` = `68c32e2b4772f4bd441464997c273306abfca84a`):

- **Verbatim reproduction:** `TARGET.md` (lines 27–66) and `COUNTEREXAMPLE.md` (lines 11–46) reproduce `## Formal Definitions` (items 1–3) and the `Main Conjecture Statement` verbatim without drift (the only omissions in `COUNTEREXAMPLE.md` are the `## Main Conjecture Statement` subheading and the non-normative trailing rationality parenthetical).
- **Quantifiers & parameter validity:** $t = 2 \ge 1$ and $n = 8 \ge t^2 + 4 = 8$ satisfy the conjecture's inclusive domain hypotheses, with $d = 2t = 4$ and $d + 2 = 6 \le n - 1 = 7 < 8$.
- **$\mathsf{CPLS}_n$ variables & block-degree $\le 2$:** By Definition 1, $X$ consists of multivalued variables $(a_u, \{0,1\})$, $(s_u, [8])$, $(c_{u, \alpha}, \{0,1\})$, and $(e_u, [8])$, and $\mathcal{A}(X)_{\le 2} = \operatorname{span}\{\chi_\sigma : |\sigma| \le 2\}$.
  - $b_0 = Z_2 - Z_3$: each term $\llbracket c_{(1, i), \alpha} = 1 \rrbracket$ touches $1$ variable of $X$.
  - $b_1 = Z_2^2 - Z_3^2$: each term $\llbracket c_{(1, i), \alpha} = 1 \rrbracket \llbracket c_{(1, i), \beta} = 1 \rrbracket$ touches $1$ variable ($\alpha = \beta$, idempotent mod $\mathcal{J}$) or $2$ variables ($\alpha \neq \beta$).
  - $b_2 = (Z_2 - Z_3)\sum_{k=4}^8 Z_k$: each term touches $2$ distinct colour-indicator variables.
  - $b_3 = W_{2, 3} = \sum_{j=1}^8 \sum_{\alpha=1}^8 \llbracket e_{(8, j)} = \alpha \rrbracket (\llbracket c_{(1, 2), \alpha} = 1 \rrbracket - \llbracket c_{(1, 3), \alpha} = 1 \rrbracket)$: since $(e_{(8, j)}, [8])$ is a single multivalued variable in $X$, each term touches exactly $2$ variables ($e_{(8, j)}$ and $c_{(1, 2), \alpha}$ or $c_{(1, 3), \alpha}$).
  - Hence $p = 7 b_0 - 3 b_1 + b_2 + 7 b_3 \in \mathcal{A}(X)_{\le 2}$ strictly, with zero ambiguity (and the conjecture universally quantifies over all $p \in \mathcal{A}(X)_{\le t}$).
- **Exact Chebyshev distribution $\pi_{8, 2}$:** At $t = 2, n = 8$, $\cos(\pi/2) = 0$ identically, giving $z_0 = 1$, $z_1 = \lceil 9/2 - 0 - 1/2 \rceil = 4$, $z_2 = 8$; $\ell_0(0) = 32/21$, $\ell_1(0) = -2/3$, $\ell_2(0) = 1/7$; normalizing by $\sum |\ell_m(0)| = 7/3$ gives $\pi_{8, 2}(1) = 32/49$, $\pi_{8, 2}(4) = 2/7$, $\pi_{8, 2}(8) = 3/49$ (cross-checked against `CONJECTURE.md` line 69's normalized margin $\varepsilon_2(\pi_{8,2})\cdot 7 = (3/7)^2 \cdot 7 = 9/7$) and exact raw moments $m_0..m_4 = (1, 16/7, 64/7, 352/7, 2272/7)$.
- **Exact $D_k(\pi_{8, 2})$ and $\mu(\pi_{8, 2})$:** Verified verbatim match to Definition 2: bottom endpoints $u_i \in P_i \cap (\{8\}\times [8])$ form a uniform permutation of $\{(8, 1), \dots, (8, 8)\}$, $S$ is a uniform $k$-subset of $[8]$ with $1 \in S$, $\gamma_i \sim \operatorname{Unif}([8])$ independently for all $i \in [8]$ with $e_{u_i} = \gamma_i$, $C_i = \{\gamma_i\} \cup R_i$ for $i \notin S$ (and $C_i = \emptyset$ for $i \in S$), and $\omega_k^{(6)} = (-1)^{k-1}\binom{6}{k}$ for $k = 1 \dots 6$.

---

## 2. Adversarial Line-by-Line Mathematical Verification

1. **Lemma 1 (Pointwise Path-Bijection Identity for $b_3 = W_{2, 3}$):**
   - For every assignment $x$ in the support of $D_k(\pi)$, $i \mapsto u_i$ is a bijection $[8] \to \{8\} \times [8]$ with $e_{u_i} = \gamma_i$, so $\sum_{j=1}^8 \llbracket e_{(8, j)} = \alpha \rrbracket = \sum_{i=1}^8 \mathbf{1}[\gamma_i = \alpha]$ pointwise. Summing against $c_{(1, 2), \alpha} - c_{(1, 3), \alpha} = \mathbf{1}[\alpha \in C_2] - \mathbf{1}[\alpha \in C_3]$ yields $b_3(x) = \sum_{i=1}^8 (\mathbf{1}[\gamma_i \in C_2] - \mathbf{1}[\gamma_i \in C_3])$, independent of $\pi_1, \dots, \pi_7$. Exact.

2. **Lemma 2 (Conditional Moments of $W_{2, 3}$ Given $(I_2, I_3, Z_2, Z_3)$):**
   - Conditional independence of $(\gamma_1, \dots, \gamma_8, C_2, C_3)$ and $(Z_4, \dots, Z_8)$ given $S$: exact by Definition 2.
   - For $i \notin S$ with $Z_i = z$, $\Pr[\gamma_i = \gamma, C_i = C] = \frac{1}{8\binom{7}{z-1}} = \frac{1}{\binom{8}{z}} \cdot \frac{1}{z}$, so $C_i \sim \mathrm{Unif}\binom{[8]}{z}$ and $\gamma_i \mid C_i \sim \mathrm{Unif}(C_i)$. Hence $M = |C_2 \cap C_3|$ follows the exact hypergeometric law with $\mathbb{E}[M] = Z_2 Z_3 / 8$ and $\mathbb{E}[M^2] = Z_2(Z_2-1)Z_3(Z_3-1)/56 + Z_2 Z_3 / 8$ (valid also when $Z_2 = 0$ or $Z_3 = 0$).
   - Conditioned on $(I_2, I_3, C_2, C_3)$, $Y_1, \dots, Y_8$ are mutually independent with exact moments $\mu_o = (Z_2 - Z_3)/8$, $q_o = (Z_2 + Z_3 - 2M)/8$, $(\mu_2, q_2) = (-Z_3/8, Z_3/8)$ if $I_2 = 0$ else $(1 - M/Z_2, 1 - M/Z_2)$, and $(\mu_3, q_3) = (Z_2/8, Z_2/8)$ if $I_3 = 0$ else $(M/Z_3 - 1, 1 - M/Z_3)$.
   - Averaging yields $\mathbb{E}[W_{2,3} \mid I_2, I_3, Z_2, Z_3] = (I_2 - I_3) + \frac{7}{8}(Z_2 - Z_3)$ and $\mathbb{E}[W_{2,3}^2 \mid I_2, I_3, C_2, C_3] = q_2 + q_3 + 6 q_o + 2\mu_2\mu_3 + 12(\mu_2 + \mu_3)\mu_o + 30 \mu_o^2$. Exact.

3. **Lemma 3 (Exact $M^{(k)}$, $M_\mu$, $\mathrm{LDL}^\top$, and $\mathbb{E}_{\mu(\pi_{8, 2})}[p^2]$):**
   - Verified every printed $\mu_{SC}(a, b)$ value ($a + b \le 4$), every entry of $M_\mu$, exact $\mathrm{LDL}^\top$ reconstruction $L \operatorname{diag}(D) L^\top = M_\mu$ with $D_3 = -5984/19551 < 0$, all six strictly positive $\mathbb{E}_{D_k(\pi_{8, 2})}[p^2]$ values and their weighted sum $(195954444 - 683888220 + 916694200 - 585801000 + 176061564 - 19227404)/50421 = -206416/50421 = -29488/7203 < 0$, the exact LDL witness $v^*$, the scaled witness $(14, -4, 1, 10)$, and both strictly PD $3 \times 3$ submatrices in Section 4.

---

## 3. Audit of Verification Scripts & Independent Computation

1. **Loophole audit of `verify.py`:**
   - Pure Python arbitrary-precision `int` and `Fraction` arithmetic; Suite 4 AST self-audit confirms `0` float literals, `0` `float`/`complex` calls, `0` `math`/`cmath`/`numpy`/`scipy` imports.
   - Independently computes all six $M^{(k)}$ and $M_\mu$ via both Lemma 2 (Suite 2) and literal indicator-algebra expansion modulo $\mathcal{J}$ with first-principles $D_k(\pi_{8, 2})$ evaluation over uniform bottom-row bijections (Suite 3, NOT assuming Lemma 1), asserting bit-for-bit equality and exiting nonzero on any failure.
2. **Direct execution observed by `audit-1`:**
   - `.venv/bin/python targets/proof-complexity-cpls-cheb-psd-r1/verify.py` → exit `0`, final line `PASS`.
   - `.venv/bin/python -W error targets/proof-complexity-cpls-cheb-psd-r1/notes/check-1-verify.py` → exit `0`, final line `PASS`.
3. **Independent auditor cross-checks (`3`rd exact method + literal full-grid sampler):**
   - Confirmed exact verbatim match of `CONJECTURE.md` (commit `68c32e2b4772f4bd441464997c273306abfca84a`), `TARGET.md`, and `COUNTEREXAMPLE.md`.
   - **3rd independent exact derivation:** Computed $M_\mu$ directly in pure `Fraction` from the closed-form $\mu_{SC}(a, b)$ formula and closed-form $\mathbb{E}[M], \mathbb{E}[M^2]$ (bypassing both the $D_1..D_6$ loop and the hypergeometric enumeration): bit-for-bit match on all $16$ entries of $M_\mu$ and $\mathbb{E}_{\mu(\pi_{8,2})}[p^2] = -29488/7203$.
   - **Literal Definition 2 full-grid sampler:** Directly sampled full grid assignments $(\pi_1, \dots, \pi_7, S, \gamma_1, \dots, \gamma_8, Z_i, R_i)$ from Definition 2 (`20,000` trials per $k \in \{1, \dots, 6\}$) and evaluated $p(x)^2$ literally on the resulting $(c, e)$ grid variables: empirical means match all six exact $\mathbb{E}_{D_k(\pi_{8, 2})}[p^2]$ values in Lemma 3 (ruling out any systematic factor-of-$2$, sign, or indexing error in translating Definition 2).

---

## 4. Non-Fatal Expository Notes (No Mathematical Gaps)

1. **Monomial count wording (`COUNTEREXAMPLE.md` line 183):** Line 183 refers to expanding $p$ into `856` partial-assignment indicator monomials (matching `verify.py` Suite 3's sum of the four basis polynomial sizes $16 + 72 + 640 + 128 = 856$). Combining $7 b_0 - 3 b_1$ merges the $16$ diagonal degree-$1$ indicators, leaving `840` distinct reduced monomials in $p$ modulo $\mathcal{J}$ (confirmed by `check-1-verify.py`); zero effect on $M^{(k)}$, $M_\mu$, or $\mathbb{E}_{\mu(\pi_{8, 2})}[p^2] = -29488/7203$.
2. **Omitted subheading (`COUNTEREXAMPLE.md` lines 11–46):** Omits only the `## Main Conjecture Statement` subheading and trailing rationality remark from the verbatim blockquote (both included in `TARGET.md`).
