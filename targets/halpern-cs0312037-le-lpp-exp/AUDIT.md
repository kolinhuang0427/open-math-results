# Independent Blind Audit — `halpern-cs0312037-le-lpp-exp`

- **Auditor:** `audit-1` (`auto`, Gemini Pro Next)
- **Date (UTC):** 2026-12-27
- **Audited files (blind — no author `notes/` read):**
  - Primary source: `arXiv:cs/0312037v2` (`tools/.arxiv_cache/eprint/cs_0312037/expectationcorr.tex`, Apr 20, 2007; *J. ACM* 54(3), Art. 15, June 2007)
  - `targets/halpern-cs0312037-le-lpp-exp/TARGET.md`
  - `targets/halpern-cs0312037-le-lpp-exp/PROOF.md`
  - `targets/halpern-cs0312037-le-lpp-exp/verify.py`
- **Verdict:** **`PASS`**
- **Label:** `written proof, internally audited`
- **Verification command:**
  ```sh
  .venv/bin/python -B -W error -u targets/halpern-cs0312037-le-lpp-exp/verify.py
  ```

---

## 1. Statement Fidelity Against Primary Source

**Status: PASS.**

Directly verified against `expectationcorr.tex` (Joseph Y. Halpern and Riccardo Pucella, *Characterizing and Reasoning about Probabilistic and Non-Probabilistic Expectation*, `arXiv:cs/0312037v2`):
- **Open question (§3 Expressive Power, `L2611–2640`):** Matches verbatim: *"However, now the translation from $f$ to $f^T$ can cause an exponential blowup in the size of the formula; we do not know if there is a shorter translation."*
- **Definitions verified against primary source:** Belief axioms `B1–B3` (`L1515–1530`), Choquet expectations `Choqueteq'` & `plausex` (`L1653–1676`, `Proposition p:schmeidler`), possibility axioms `Poss1–Poss3` and $E_{\Poss}$ (`L1950–1980`), syntax & semantics of $\mathcal{L}^{QU}$ over $\mathcal{M}^{bel}$ and $\mathcal{M}^{poss}$ (`L2224–2257`, `L2432–2447`), syntax & semantics of $\mathcal{L}^E$ (`L2475–2512`), size measures $|f|$ and $\|f\|$ (`L3305–3311`), and `Lemma l:transf2` (`L4870–4950`).
- **Scope note:** Transparently contrasts the paper's standard binary/unit-symbol integer coefficient model (where $|f_n| = O(n)$, $\|f_n\| = n + 1$, bit-size $O(n^2)$) against the restricted unary-weight regime (where Valiant/AKS polynomial-size monotone threshold formulas eliminate the exponential blowup).

---

## 2. Line-by-Line Logical & Edge-Case Audit

1. **Formula $f_n \in \mathcal{L}^E$ and finite frame $(W_n, \pi)$ ($n \ge 2$, $N := 2^n - 1 \ge 3$):**
   - $\gamma_n = \sum_{i=1}^n 2^{i-1} p_i$ and $f_n :\equiv 2\, e(\gamma_n) \ge 2^n$ are valid $\mathcal{L}^E$ expressions with purely integer coefficients, symbol length $|f_n| = O(n)$, max coefficient bit-length $\|f_n\| = n + 1$, and total bit-size $O(n^2)$.
   - Setting $w_r \models p_i$ iff bit $(i-1)$ of $r$ is $1$ (and $w_r \not\models q$ for all $q \notin \{p_1, \dots, p_n\}$) ensures $\gamma_n(w_r) = r$ for $r \in \{1, \dots, N\}$, $\mathcal{V}(\gamma_n) = \{1, \dots, N\}$, and every propositional formula $\phi$ over $\Phi_0$ (even mentioning propositions outside $\{p_1, \dots, p_n\}$) has event $\llbracket \phi \rrbracket \subseteq W_n$ independent of $\vec{m}$.

2. **Case 1 ($\mathcal{M}^{bel}$):**
   - Nested focal sets $S_s = \{w_s, \dots, w_N\} \neq \emptyset$ ($s = 1, \dots, N$) with positive masses $m_s > 0$, $\sum_{s=1}^N m_s = 1$, define a valid consonant Dempster–Shafer belief function (`B1–B3`) in $\mathcal{M}^{bel}$.
   - Exact suffix-sum identity (1) $\Bel_{\vec{m}}(V) = \sum_{s = \tau_{\mathrm{bel}}(V)}^N m_s$ and Choquet expectation identity (2) $E_{\Bel_{\vec{m}}}(\gamma_n) = 1 + \sum_{t=1}^{N-1} \sum_{s=t+1}^N m_s = \sum_{s=1}^N s \cdot m_s$ hold with zero gaps.

3. **Case 2 ($\mathcal{M}^{poss}$, under both $\Poss$ and dual $\Nec$):**
   - Strictly decreasing possibility distribution $\pi_{\vec{m}}(w_r) = \sum_{s=r}^N m_s$ satisfies `Poss1–Poss3`, giving $M_{\mathrm{poss}}(\vec{m}) \in \mathcal{M}^{poss}$.
   - Exact suffix-sum identity (3) $\Poss_{\vec{m}}(V) = \sum_{s = \tau_{\mathrm{poss}}(V)}^N m_s$, dual necessity $\Nec_{\vec{m}}(V) = 1 - \sum_{s = \tau_{\mathrm{poss}}(W_n \setminus V)}^N m_s$, and possibilistic expectation (4) $E_{\Poss_{\vec{m}}}(\gamma_n) = \sum_{s=1}^N s \cdot m_s$ hold with zero gaps.

4. **Indistinguishability & Counting Bound:**
   - Every propositional formula $\phi$ evaluates to $\ell_{M(\vec{m})}(\phi) = c + \sigma \sum_{s = \tau(\phi)}^N m_s$ with $\tau(\phi) \in \{1, \dots, N + 1\}$ independent of $\vec{m}$ (covering tautologies $\tau = 1$ and contradictions $\tau = N + 1$).
   - If $\psi \in \mathcal{L}^{QU}$ has $K < N - 1 = 2^n - 2$ distinct $\ell(\phi_j)$ subformulas, pigeonhole yields $t^* \in \{2, \dots, N\} \setminus \{\tau(\phi_1), \dots, \tau(\phi_K)\}$ (so $t^* - 1 \in \{1, \dots, N - 1\}$).
   - Perturbing uniform $m_s = 1/N$ to $m'_{t^*-1} = \frac{3}{2N}$, $m'_{t^*} = \frac{1}{2N}$ preserves $\vec{m}' \in \Delta_N^{>0}$, leaves every tail sum $\sum_{s = \tau}^N m_s$ with $\tau \neq t^*$ strictly unchanged (so $M(\vec{m}) \models \psi \iff M(\vec{m}') \models \psi$ even for arbitrary real coefficients and circuit/DAG propositional formulas), while shifting $2E(\gamma_n)$ from $N + 1 = 2^n$ (satisfies $f_n$) to $2^n - 1/N < 2^n$ (falsifies $f_n$). Contradiction proves $K \ge 2^n - 2$ and $|\psi| \ge 2^n - 2$.

---

## 3. Mechanical Verification (`verify.py`)

Executed:
```sh
.venv/bin/python -B -W error -u targets/halpern-cs0312037-le-lpp-exp/verify.py
```
Exit code: `0`. Verified strict zero-import, zero-float, zero-div/mod/pow AST (`IMPORTS: [] FLOATS: [] BAD_OPS: []`). Output:
```text
PASS: n=2(N=3, checks=16), n=3(N=7, checks=768), n=4(N=15, checks=868) all verified.
```
*(Minor non-blocking documentation nit in `PROOF.md` §4: line 101 describes `verify.py` as reducing `(num, den)` via Euclidean `gcd`, whereas `verify.py` stores exact unreduced `(num, den)` integer pairs; exact rational arithmetic is unaffected.)*

---

## 4. Audit Verdict

**`PASS`** — Label: **`written proof, internally audited`** (no gaps; ready for Gate 3 novelty check via `@watch-2`).
