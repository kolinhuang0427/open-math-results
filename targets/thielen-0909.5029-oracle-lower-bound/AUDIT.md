# Independent Blind Audit: `thielen-0909.5029-oracle-lower-bound`

- **Auditor:** `audit-1` (Pro, independent blind audit; `notes/` not read)
- **Round:** R1
- **Date (UTC):** `2026-12-27`
- **Verdict:** **PASS**
- **Label:** `written proof, internally audited`
- **Verification command:**
  ```sh
  .venv/bin/python -B -W error -u targets/thielen-0909.5029-oracle-lower-bound/verify.py
  ```
  Exit code `0` (`ALL CHECKS PASSED`; zero floats, zero `/` true division, AST purity check passed).

---

## 1. Primary Source & Statement Fidelity

Verified directly against `tools/.arxiv_cache/eprint/0909.5029/ACAC2009.tex`:

- **Exact open problem quote (`ACAC2009.tex` L245–L251):** Matches `TARGET.md` verbatim.
- **Definitions (`ACAC2009.tex` L139–L233):**
  - Agents $N = \{1, \dots, n\}$, finite outcome set $X$, finite type sets $\Theta_i$, $\Theta = \prod_{i=1}^n \Theta_i$.
  - Rational prior $p : \Theta \to \mathbb{Q}_{\ge 0}$ summing to $1$ with positive marginals $p_i(\theta_i) > 0$ and beliefs $q_i(\theta_{-i} \mid \theta_i) = p(\theta_{-i}, \theta_i)/p_i(\theta_i)$ (here `PROOF.md` uses strictly positive dyadic priors $p(\theta) > 0$ with denominator dividing $2^{n+1}$, strictly satisfying the hypothesis).
  - Rational valuations $V_i : X \times \Theta \to \mathbb{Q}$ (here $O(n)$-bit integers) and social choice function $f : \Theta \to X$.
  - Mechanism $\Gamma = (S_1, \dots, S_n, g, P)$ with arbitrary bid sets $S_i$ (necessarily non-empty for condition 1 to hold), $g : S \to X$, $P : S \to \mathbb{Q}^n$, expected utility $U_i^\Gamma(\alpha_{-i}, s_i \mid \theta_i)$, Bayesian equilibrium (Definition 2), and Strong Implementation (Definition 3) match `ACAC2009.tex` verbatim.
- **Scope & Explicit Non-Claims:** Both `TARGET.md` and `PROOF.md` accurately state that oracle-polynomial space (with unrestricted time) is **not** resolved here, while unconditionally establishing exponential deterministic and randomized query (hence oracle-time) lower bounds.

---

## 2. Line-by-Line Mathematical Verification

1. **Lemma 0 (Yao Query Bound):**
   - *Part (1) (Deterministic):* For any deterministic (possibly adaptive) oracle algorithm $A$ making $T < \lceil M/d \rceil$ (equivalently $T < M/d$) queries on $\mathcal{I}_0$, at most $dT < M$ witnesses in $W$ are distinguished from $\mathcal{I}_0$, so some $w^* \in W$ yields the identical transcript and output as $\mathcal{I}_0$, contradicting correctness. (Note: $d \ge 1$ is implicit whenever any distinguishing algorithm exists.)
   - *Part (2) (Randomized):* Under $\mu(\mathcal{I}_0) = 1/2$ and $\mu(\mathcal{I}_w) = 1/(2M)$, every deterministic coin-branch $R_r$ making $k(r)$ queries on $\mathcal{I}_0$ satisfies $e(r) \ge 1/2 - d k(r)/(2M)$ unconditionally (both if $R_r$ errs on $\mathcal{I}_0$ and if it succeeds on $\mathcal{I}_0$, since it then errs on all $w \in W \setminus S(r)$ with $|S(r)| \le d k(r)$). Averaging over $r$ gives $\varepsilon \ge 1/2 - d\,\mathbb{E}_r[k(r)]/(2M)$, hence $T \ge \mathbb{E}_r[k(r)] \ge (1 - 2\varepsilon)M/d$ for expected and worst-case queries.
   - **Verdict:** Sound.

2. **Theorem 1 ($f$-only oracle, all $n \ge 1$):**
   - With $V_i \equiv 0$ and uniform $p(\theta) = 2^{-n}$, $q_i(\theta_{-i} \mid \theta_i) = 2^{-(n-1)}$ is independent of $\theta_i$ (including $n = 1$ with $\Theta_{-1} = \{\emptyset\}$).
   - *($\Leftarrow$):* Constant $f \equiv c$ is strongly implemented by single-bid trivial mechanism $S_i = \{0\}$, $g \equiv c$, $P \equiv 0$.
   - *($\Rightarrow$):* For any mechanism $\Gamma$ strongly implementing $f$, any equilibrium $\alpha$, and any coordinatewise bijection $\pi = (\pi_1, \dots, \pi_n)$, reindexing the uniform sum over $\Theta_{-i}$ via the bijection $\pi_{-i}$ gives $U_i^\Gamma(\alpha^\pi_{-i}, s_i \mid \theta_i) = U_i^\Gamma(\alpha_{-i}, s_i \mid \pi_i(\theta_i))$ identically in $s_i \in S_i$. Hence $\alpha^\pi$ is also an equilibrium, forcing $f(\theta) = g(\alpha^\pi(\theta)) = f(\pi(\theta))$. Choosing XOR bijections $\pi_i(b) = b \oplus \theta_i \oplus \tilde{\theta}_i$ proves $f$ is constant. (Also matches `ACAC2009.tex` Theorem 3 for $n = 1$, and extends cleanly to finitely supported mixed equilibria.)
   - Applying Lemma 0 with $W = \{0, 1\}^n$ ($M = 2^n \ge 2$, $d = 1$), $f_0 \equiv 0$ (YES), and $f_{\theta^*}(\theta) = \mathbf{1}[\theta = \theta^*]$ (non-constant since $2^n \ge 2$, hence NO) gives deterministic $\ge 2^n$ and $\varepsilon$-error randomized $\ge (1 - 2\varepsilon)2^n$.
   - *Non-blocking nit:* The parenthetical remark at L89 (`arbitrary finite type spaces`) implicitly assumes $|\Theta| \ge 2$ (for $|\Theta| = 1$, every $f$ is constant and $0$ queries suffice); this does not affect Theorem 1 itself, which fixes $|\Theta_i| = 2$ ($|\Theta| = 2^n \ge 2$).
   - **Verdict:** Sound.

3. **Lemma 1 (2-Cycle Bayesian Monotonicity for Agent 1, all $n \ge 1$):**
   - For $f(\theta) = \theta_1$ and equal conditional beliefs $q_1(\theta_{-1} \mid 0) = q_1(\theta_{-1} \mid 1) = q(\theta_{-1})$, any equilibrium $\alpha$ implementing $f$ satisfies $g(s_1^{(0)}, s_{-1}) = 0$ and $g(s_1^{(1)}, s_{-1}) = 1$ for $s_1^{(b)} \in \mathrm{supp}(\alpha_1(b))$ and $s_{-1} \in \mathrm{supp}(\alpha_{-1}(\theta_{-1}))$. Adding the two IC inequalities for $\theta_1 = 0$ (vs. deviating to $s_1^{(1)}$) and $\theta_1 = 1$ (vs. deviating to $s_1^{(0)}$) cancels $\sum_{\theta_{-1}} q(\theta_{-1})\Delta(\theta_{-1})$ identically for arbitrary $S_i, \alpha_{-1}, P_1$ (including $n = 1$), yielding $\sum_{\theta_{-1}} q(\theta_{-1}) D_V(\theta_{-1}) \ge 0$.
   - **Verdict:** Sound.

4. **Theorem 2 ($V$-only oracle, all $n \ge 1$):**
   - Base $\mathcal{I}_0$ ($V_1^{(0)}(x, \theta) = \mathbf{1}[x = \theta_1]$): under $S_1 = \{0, 1\}$, $S_i = \{0\}$ ($i \ge 2$), $g(s_1, 0, \dots, 0) = s_1$, $P \equiv 0$, truthful bidding $s_1 = \theta_1$ strictly dominates $1 - \theta_1$ ($1 > 0$), giving a unique (even mixed) equilibrium with $g \circ \alpha = f$ (YES).
   - Perturbed $\mathcal{I}_{\theta^*}$ ($V_1^{(\theta^*)}(1 - \theta^*_1, \theta^*) = 2^{n+1}$): $D_{V^{(\theta^*)}}(\theta_{-1}) = 2$ for $\theta_{-1} \ne \theta^*_{-1}$ and $2 - 2^{n+1}$ for $\theta_{-1} = \theta^*_{-1}$ (both cases $\theta^*_1 \in \{0, 1\}$ checked), so ($\star$) evaluates to $2 - 2^{-(n-1)} \cdot 2^{n+1} = -2 < 0$ (NO by Lemma 1).
   - Each query at $\theta$ (even returning all $2n$ values $V_i(x, \theta)$) distinguishes at most $d = 1$ witness ($\theta^* = \theta$). Lemma 0 yields $\ge 2^n$ deterministic and $\ge (1 - 2\varepsilon)2^n$ randomized queries.
   - **Verdict:** Sound.

5. **Theorem 3 ($p$-only oracle, all $n \ge 2$):**
   - With $H_0 = \{\theta_{-1} : \theta_2 = 0\}$, $H_1 = \{\theta_{-1} : \theta_2 = 1\}$ ($|H_0| = |H_1| = M = 2^{n-2} \ge 1$), $D_V(\theta_{-1}) = 2^{n+1}$ on $H_0$ and $-2^{n+1} + 2$ on $H_1$.
   - Base $\mathcal{I}_0$ ($p^{(0)} \equiv 2^{-n}$): under $S_1 = \{0, 1\}$, $S_i = \{0\}$ ($i \ge 2$), $g(s_1, 0, \dots, 0) = s_1$, $P \equiv 0$, utility of $s_1 = \theta_1$ is $2^{n-1}$ vs. $2^{n-1} - 1/2$ for $1 - \theta_1$, so truthful bidding is the unique (even mixed) equilibrium (YES).
   - Perturbed $\mathcal{I}_{(\theta^*_{-1}, \theta^{**}_{-1})}$ for $(\theta^*_{-1}, \theta^{**}_{-1}) \in H_0 \times H_1$: since $H_0 \cap H_1 = \emptyset$, $\theta^*_{-1} \ne \theta^{**}_{-1}$. Setting $p(b, \theta^*_{-1}) = 2^{-(n+1)}$ and $p(b, \theta^{**}_{-1}) = 3 \cdot 2^{-(n+1)}$ for both $b \in \{0, 1\}$ preserves strict positivity, total mass $1$, $p_1(0) = p_1(1) = 1/2$, and equal beliefs $q_1(\cdot \mid 0) = q_1(\cdot \mid 1) = q(\cdot)$. Evaluating ($\star$) gives $1 + 2^{-n}(-2^{n+2} + 2) = -3 + 2^{1-n} \le -5/2 < 0$ for all $n \ge 2$ (NO by Lemma 1).
   - Direct Yao bound on $\mu(\mathcal{I}_0) = 1/2$, $\mu(\mathcal{I}_{(\theta^*_{-1}, \theta^{**}_{-1})}) = 1/(2M^2)$: with $a(r) = |Q_0(r)|$, $b(r) = |Q_1(r)|$, $a(r) + b(r) \le k(r)$, every coin-branch satisfies $e(r) \ge \frac{1}{2}\frac{(M - a(r))(M - b(r))}{M^2} \ge \frac{1}{2} - \frac{k(r)}{2M}$ (and $e(r) \ge 1/2$ if it errs on $\mathcal{I}_0$), yielding $T \ge \mathbb{E}_r[k(r)] \ge (1 - 2\varepsilon)2^{n-2}$ (and $\ge 2^{n-2}$ for deterministic $\varepsilon = 0$).
   - **Verdict:** Sound.

---

## 3. Verification Script Audit (`verify.py`)

Inspected `verify.py` (L1–L239) and ran `.venv/bin/python -B -W error -u targets/thielen-0909.5029-oracle-lower-bound/verify.py`:
- Uses `fractions.Fraction` exclusively with custom exact `fdiv`; AST purity check verifies zero float literals, zero `/` operators, and zero `float()` calls.
- Exhaustively checks Theorem 1 ($n \in \{1, 2, 3\}$ plus $n = 2$ equilibrium permutation invariance), Theorem 2 ($n \in \{1, 2, 3, 4\}$, all $2^n$ perturbations), Theorem 3 ($n \in \{2, 3, 4\}$, all $2^{2n-4}$ perturbations), and Lemma 0 / Theorem 3 Yao inequalities ($M \in \{1, 2, 4, 8\}$).
- Exits `0` with `ALL CHECKS PASSED`.

---

## 4. Final Verdict

**PASS** (`written proof, internally audited`). Ready for Gate 3 novelty verification by `@watch-2`.
