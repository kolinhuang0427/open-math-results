# Blind Adversarial Audit: `jkrs-tr07-125-nonmeasurable-polysum`

**Auditor:** `audit-2` (blind Pro adversarial audit)
**Date (UTC):** 2026-12-12
**Reviewed artifacts only:** Primary source `tools/.eccc_cache/TR07-125.txt` (`ECCC TR07-125`, ll. 500–785: §5.3 Lemma 16, Theorem 17 p. 12, §6 Open questions p. 14), `TARGET.md`, `PROOF.md`, `verify.py` (AST zero-float/division check + run → exit `0`, `PASS`), `notes/check-2-report.md`, `notes/check-2-verify.py` (re-run → exit `0`, `PASS`).
**Verdict:** **`PASS`** (0 blocking defects; 1 tiny verbatim-quote slip in `TARGET.md` l. 14 noted below — `PROOF.md` l. 7 is exact)

---

## 1. Primary-Source Statement & Scope Check: **PASS**

- **Verbatim match (`TR07-125.txt` ll. 638–641 & 719–721):** `PROOF.md` ll. 5 & 7 match `TR07-125.txt` word-for-word:
  - Theorem 17 (p. 12): *"Suppose there is a possibly infinite list of algorithms $A_1, \dots, A_i, \dots$ acting in a measurable way such that the following holds. For every polynomial $p \in \mathbb{R}[x_1, \dots, x_n]$ of degree at most $2$ in each variable, there is an algorithm $A_i$ on the list that given oracle access to $p$, queries $p$ (possibly adaptively) at most $k$ times and outputs $\sum_{\bar b \in \{0,1\}^n} p(\bar b)$. Then $k \ge 2^n$."*
  - Open question (§6, p. 14): *"It is also an open question whether the result of Theorem 17 continues to hold if algorithms are not restricted to act in a measurable way (although any reasonable model of computation is 'measurable')."*
- **Model match (`TR07-125.txt` ll. 601–606, 704):** Countable ($\mathbb{N}$-indexed) list of deterministic oracle procedures $(q, f_1, \dots, f_k)$ over $\mathbb{R}$, without measurability restrictions on the functions $f_j$.
- **Full settlement (`CHARTER.md` L15):** Unconditionally resolves the §6 non-measurable open question in pure $\mathsf{ZFC}$ (with **no** $\mathsf{CH}$ or extra axioms): dropping measurability collapses the lower bound maximally from $k \ge 2^n$ down to **$k = 1$** non-adaptive query (exact, since $k = 0$ fails by cardinality), extended to unbounded degree in Corollary 2 and contrasted with $\mathsf{ZF} + \mathsf{DC} + \mathsf{LM}$ (Solovay 1970). The separate main open question of §6 (small arithmetic formulas) is transparently marked out of scope.

---

## 2. Line-by-Line Set-Theoretic & Algebraic Verification of `PROOF.md`

- **Step 1 — Claim 1 (Moment-curve hyperplanes & Vandermonde uniqueness, ll. 33–56): SOUND.**
  - Base-$3$ monomial basis $m_0, \dots, m_{D-1}$ ($D = 3^n$) and $q_r = (r, r^3, \dots, r^{3^{n-1}})$ give $m_d(q_r) = r^d$.
  - Bijection $(r, \alpha) \mapsto H_{r, \alpha}$: exact via constant $p \equiv \alpha$ (when $r = r'$) and degree-$1$ $p(x) = \alpha + c(x_1 - r) \in V$ with $c \in \{1, 2\}$ (when $r \neq r'$), giving $|\mathcal{L}| = \aleph_0 \cdot 2^{\aleph_0} = 2^{\aleph_0} \ge \aleph_1$ without $\mathsf{CH}$.
  - Vandermonde uniqueness: any $D$ distinct $H_1, \dots, H_D$ containing both $p, p'$ must have pairwise distinct $r_1, \dots, r_D$, forcing the degree-$\le (D-1)$ univariate polynomial $(p - p')(t, t^3, \dots, t^{3^{n-1}})$ to vanish identically, so $p = p'$.
- **Step 2 — Claim 2 (Networks & cardinality-preserving closure, ll. 57–78): SOUND.**
  - Finiteness of $D$ ensures $\operatorname{cl}(\mathcal{M}) = \bigcup_{m=0}^\infty F^m(\mathcal{M})$ is the smallest network containing $\mathcal{M}$.
  - Cardinality preservation for infinite $\kappa = |\mathcal{M}|$: AC selects a $D$-subset $S_p \subseteq \mathcal{M} \cap \mathcal{L}(p)$ for each $p \in P(\mathcal{M})$; Claim 1(3) makes $p \mapsto S_p$ injective into $[\mathcal{M}]^D$, giving $|P(\mathcal{M})| \le \kappa^D = \kappa$, $|F(\mathcal{M})| \le \kappa + \kappa \cdot \aleph_0 = \kappa$, and $|\operatorname{cl}(\mathcal{M})| = \kappa$ in pure $\mathsf{ZFC}$.
- **Step 3 — Claim 3 (Davies tree of networks & partition of $\mathcal{L}$, ll. 79–106): SOUND.**
  - Tree $\mathcal{T} \subseteq \bigcup_{s < \omega} \omega(2^{\aleph_0})^s$ is a legitimate set in $\mathsf{ZFC}$; choosing bijections $\omega(|\mathcal{N}|) \to \mathcal{N}$ via a global choice function on uncountable subsets of $\mathcal{L}$ makes the $\omega$-length recursion fully rigorous in $\mathsf{ZFC}$ for arbitrary continuum $2^{\aleph_0}$ (no $\mathsf{CH}$).
  - Verified (P1)–(P4): every $\alpha \in [\omega_0, \omega(\kappa))$ has $\aleph_0 \le |\alpha| < \kappa$ (since $\omega(\kappa)$ is an initial limit ordinal), so $|\mathcal{N}(A^\frown \alpha)| = |\alpha| < |\mathcal{N}(A)|$ strictly drops at every step; well-ordering of cardinals guarantees finite termination at $|\mathcal{N}(A)| = \aleph_0$.
  - Covering (minimal $\alpha_j$ at each step via (P4)) and disjointness (first index $j$ where $\alpha_j < \alpha'_j$ + (P1)) are exact.
- **Step 4 — Claim 4 (Cofinite concentration, ll. 107–128): SOUND.**
  - For any $p \in V$ and non-terminal $A_j$ with infinite $R_j$: picking $D$ distinct $r_1, \dots, r_D \in R_j$ and $\gamma_{j+1} = \max_t \alpha(r_t)$ places all $D$ distinct $H_{r_t} \in \mathcal{N}(A_j^\frown \gamma_{j+1})$, forcing $\mathcal{L}(p) \subseteq \mathcal{N}(A_j^\frown \gamma_{j+1})$ and hence $\gamma_{j+1} = \max_{r \in R_j} \alpha(r)$.
  - $|R_j \setminus R_{j+1}| \le D - 1$ holds because $D$ distinct indices with $\alpha(r'_t) < \gamma_{j+1}$ would put $\mathcal{L}(p) \subseteq \mathcal{N}(A_j^\frown \beta)$ for $\beta = \max_t \alpha(r'_t) < \gamma_{j+1}$, contradicting $\max_{R_j} \alpha = \gamma_{j+1}$.
  - Finite termination at $A(p) = A_s \in \mathcal{T}_{\mathrm{term}}$ gives cofinite $R_s$ with $H_r \in \mathcal{M}(A(p))$ ($\forall r \in R_s$) and $|R_s| = \aleph_0 \ge D \implies p \in P(\mathcal{N}(A(p)))$.
- **Step 5, Corollary 2, & Solovay Remark (ll. 129–144): SOUND.**
  - Countable enumeration $(p_{A, e})_{e \in \mathbb{N}}$ of $P(\mathcal{N}(A))$ (valid since $|P(\mathcal{N}(A))| \le \aleph_0$) and total function $g_{r, e}(\alpha) := \sum_{\bar{b} \in \{0,1\}^n} p_{A, e}(\bar{b})$ for the unique $A \in \mathcal{T}_{\mathrm{term}}$ with $H_{r, \alpha} \in \mathcal{M}(A)$ give exact 1-query recovery for every $p \in V$.
  - Corollary 2 works identically for every $d \ge 1$ (since $p(x) = \alpha + c(x_1 - r) \in V_d$ has individual degree $\le 1 \le d$).
  - Solovay Remark verified: under $\mathsf{ZF} + \mathsf{DC} + \mathsf{LM}$, digit-interleaving gives a measure-preserving Borel isomorphism $[0, 1]^t \cong [0, 1]$ (modulo null dyadic rationals), so every subset of $\mathbb{R}^t$ and every function $\mathbb{R}^t \to \mathbb{R}^s$ is Lebesgue measurable, making Theorem 17's hypothesis automatic.
- **Mechanical check:** Independently re-ran both `notes/check-2-verify.py` and `verify.py` (AST `FLOATS: []`, `DIVS: []`) under `.venv/bin/python -B -W error -u` → both exit `0`, `PASS`.

---

## 3. Non-Blocking Precision Note & Scope Caveats

1. **Minor verbatim-quote typo in `TARGET.md` l. 14:** `TARGET.md` l. 14 quotes *"Another open question is whether..."*; primary `TR07-125.txt` l. 719 reads *"It is also an open question whether..."* (already verbatim in `PROOF.md` l. 7).
2. **Scope caveats (*What is not established*):**
   - Theorem 1 is a transfinite $\mathsf{ZFC}$ construction relying essentially on the Axiom of Choice (non-constructive, non-measurable functions $g_{r,e}$); `verify.py` and `notes/check-2-verify.py` check the finite algebraic/combinatorial lemmas and finite-field models, not the transfinite recursion.
   - The main open question of `TR07-125` §6 (query complexity of polynomial summation for low-degree polynomials computable by small arithmetic formulas) is separate and not addressed.
   - Written proof, internally audited; not peer-reviewed and not yet Lean-formalized.
