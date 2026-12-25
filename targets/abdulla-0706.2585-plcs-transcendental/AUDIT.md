# Adversarial Blind Audit: `abdulla-0706.2585-plcs-transcendental`

- **Auditor:** `audit-3` (blind Pro audit; read only `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and the primary-source PDF `arXiv:0706.2585` / LMCS 3(4:7), 2007).
- **Date (UTC):** 2026-12-25
- **Target:** `targets/abdulla-0706.2585-plcs-transcendental/`
- **Verdict:** **`PASS`**

---

## 1. Primary-Source Statement, Definitions, Quantifiers, and Hypotheses

Verified directly against the LMCS Version of Record PDF `arXiv:0706.2585` (P. A. Abdulla, N. Ben Henda, and R. Mayr, *"Decisive Markov Chains"*, *Logical Methods in Computer Science* **3**(4:7):1–32, 2007, `doi:10.2168/LMCS-3(4:7)2007`).

- **Exact open question (Section 9, p. 30):** Matches `TARGET.md` and `PROOF.md` verbatim (up to benign LaTeX macro rendering: the published PDF prints `Prob^M(s_init |= \Diamond F)` where `TARGET.md` prints `\mathcal{P}^{\mathcal{M}}(s_0 \models \Diamond F)`):
  > *"The following three scenarios are not ruled out for PVASS, PLCS, or PNTM. It is an open question which of them is true for each class of models.*
  > *(1) The probability $\mathrm{Prob}^{\mathcal{M}}(s_{\mathrm{init}} \models \Diamond F)$ is effectively expressible in $(\mathbb{R}, +, *, \le)$, but not in a uniform way. ...*
  > *(2) The probability $\mathrm{Prob}^{\mathcal{M}}(s_{\mathrm{init}} \models \Diamond F)$ is expressible in $(\mathbb{R}, +, *, \le)$, but the formula is not effectively constructible.*
  > *(3) The probability $\mathrm{Prob}^{\mathcal{M}}(s_{\mathrm{init}} \models \Diamond F)$ is not generally expressible in $(\mathbb{R}, +, *, \le)$, i.e., there is no corresponding formula at all."*
- **Exact PLCS model check (Section 4.2, Definition 4.5, pp. 11–12):**
  - $\mathcal{L} = (S, C, M, T, \lambda, w)$ with finite control states $S$, finite FIFO channels $C$, finite message alphabet $M$, transitions $T$ of form $s \xrightarrow{op} s'$ ($op \in \{c!m, c?m, \mathrm{nop}\}$), message loss rate $0 < \lambda < 1$, and strictly positive integer weights $w : T \to \mathbb{N}_{>0}$ (`PROOF.md` uses $\Delta$ for $T$ — harmless).
  - $\mathcal{L}_\lambda$ has $|S| = 4$, $|C| = 1$, $|M| = 1$, $6$ distinct valid transitions, positive integer weights ($b - a, a, 1 > 0$ for $\lambda = a/b \in (0, 1)$, and **all weights $= 1$** at $\lambda = \frac{1}{2}$), and is deadlock-free (every control-state has an always-enabled `nop` transition).
  - Discrete transition probability $P_d$ normalizes by the sum of weights of currently enabled transitions (p. 11); loss transition probability $P_l((s, x), (s, x')) = a \cdot \lambda^b \cdot (1 - \lambda)^c$ (p. 12) specializes on unary words $\mathtt{m}^n \to \mathtt{m}^k$ to $\binom{n}{k}\lambda^{n-k}(1-\lambda)^k = \mathbb{P}(\mathrm{Bin}(n, q) = k)$ with $q = 1 - \lambda$.
  - Alternating Markov chain semantics $\to_l (\to_d \to_l)^*$ (p. 12) is followed literally: one loss transition before the first discrete step and one loss transition after every discrete step. Moreover, because the initial configuration $(q_0, \varepsilon)$ has an empty channel, the initial $\to_l$ step is the identity, so the proof yields the exact same probability under both the LMCS 2007 model $\to_l (\to_d \to_l)^*$ and the earlier [AR03, BS03, Rab03] model $(\to_d \to_l)^*$.
  - Target set $F = \{q_{\mathrm{acc}}\}\text{-states}$ is a control-state set (matching Theorem 9.3 and Tables 1–2; simultaneously upward-closed, downward-closed, and effectively representable). Because $q_{\mathrm{acc}}$ is absorbing with a `nop` self-loop and $\lambda > 0$, the exact same transcendental probability $p(\lambda)$ also holds for repeated reachability $\Box\Diamond F$ and for the singleton target configuration $\{(q_{\mathrm{acc}}, \varepsilon)\}$ (cf. Remarks 9.2, 9.5).
- **Scope honesty:** Properly scopes the result to **PLCS**, explicitly noting that PVASS and PNTM remain open.

---

## 2. Step-by-Step Mathematical Audit of `PROOF.md`

Every proof step was independently re-derived and checked for hidden assumptions and edge cases; no mathematical errors or gaps were found.

1. **Lemma 1 ($K_s \stackrel{d}{=} \sum_{j=1}^s \mathrm{Bernoulli}(q^j)$):**
   - Base $K_0 = 0$ (empty channel after initial $\to_l$ on $(q_0, \varepsilon)$).
   - Inductive step: `c!m` adds one message ($K_s + 1$), and the subsequent binomial thinning $\mathrm{Bin}(K_s + 1, q)$ acts independently on the new message ($\mathrm{Bern}(q)$) and each of the $s$ previous independent Bernoulli indicators ($\mathrm{Bern}(q^j) \cdot \mathrm{Bern}(q) = \mathrm{Bern}(q^{j+1})$). Equivalently, in terms of probability generating functions, $G_{K_{s+1}}(z) = (1 - q + qz) G_{K_s}(1 - q + qz)$, giving $G_{K_s}(z) = \prod_{j=1}^s (1 - q^j + q^j z)$ immediately. Airtight.

2. **Lemma 2 ($p(\lambda) = \frac{1}{2} + \frac{1 - q - (q; q)_\infty}{2q^2}$):**
   - At $q_0$, both (1) `c!m` (weight $b - a$) and (2) `nop` (weight $a$) are always enabled regardless of channel length, so the loop count $S$ before entering $q_1$ is independent of message losses and satisfies $\mathbb{P}(S = s) = q^s(1 - q)$ for $s \ge 0$, with $\mathbb{P}(S = \infty) = 0$.
   - Conditioned on $S = s$, transition (2) enters $(q_1, K_s)$ and the mandatory following loss step $\to_l$ thins $K_s$ to $K'_s$ with $G_{K'_s}(z) = \prod_{j=2}^{s+1}(1 - q^j + q^j z)$, so $\mathbb{P}(K'_s = 0) = \prod_{j=2}^{s+1}(1 - q^j) = \frac{(q; q)_{s+1}}{1 - q}$ (exact for $s = 0$ too, where both equal $1$).
   - At $(q_1, K'_s)$, transition (3) (`c?m`) is disabled iff $K'_s = 0$, giving absorption into $q_{\mathrm{acc}}$ with probability $1$ if $K'_s = 0$ and $\frac{1}{2}$ if $K'_s \ge 1$. Hence $\mathbb{P}(\Diamond F \mid S = s) = \frac{1}{2} + \frac{(q; q)_{s+1}}{2(1 - q)}$.
   - Summing over $s \ge 0$ with $m = s + 1$:
     $$p(\lambda) = \frac{1}{2} + \frac{1}{2}\sum_{m=1}^\infty q^{m-1}(q; q)_m = \frac{1}{2} + \frac{1}{2q^2}\sum_{m=1}^\infty q^{m+1}(q; q)_m = \frac{1}{2} + \frac{1 - q - (q; q)_\infty}{2q^2},$$
     using the exact telescoping identity $q^{m+1}(q; q)_m = (q; q)_m - (q; q)_{m+1}$ and monotone convergence $(q; q)_m \downarrow (q; q)_\infty \in (0, 1 - q) \subset (0, 1)$ (since $\sum_{j=1}^\infty q^j < \infty$). At $\lambda = q = \frac{1}{2}$, $p(\frac{1}{2}) = \frac{3}{2} - 2(\frac{1}{2}; \frac{1}{2})_\infty \approx 0.922423809826795\ldots$. Airtight.
   - The enclosure inequality in §5 ($\prod_{j > M+1}(1 - q^j) > 1 - \frac{q^{M+2}}{1 - q}$) is strictly valid by Weierstrass's product inequality.

3. **Lemma 3 (Transcendence of $(q; q)_\infty$ and $p(\lambda)$):**
   - **Nesterenko's theorem (1996, *Sb. Math.* 187(9):1319–1348; *Mat. Sb.* 187(9):65–96):** Citation and exact statement verified: for every $q \in \mathbb{C}$ with $0 < |q| < 1$, $\mathrm{tr.deg}_{\mathbb{Q}}\,\mathbb{Q}(q, P(q), Q(q), R(q)) \ge 3$ for the normalized Eisenstein series $P(q) = 1 - 24\sum \sigma_1(n)q^n$, $Q(q) = 1 + 240\sum \sigma_3(n)q^n$, $R(q) = 1 - 504\sum \sigma_5(n)q^n$.
   - For algebraic $q \in (0, 1)$, $P(q), Q(q), R(q)$ — in particular $Q(q)$ and $R(q)$ — are algebraically independent over $\mathbb{Q}$.
   - Algebraic deduction: if $\alpha = Q(q)^3 - R(q)^2$ satisfied a nonzero $g(t) \in \mathbb{Q}[t]$, then $h(x, y) := g(x^3 - y^2) \in \mathbb{Q}[x, y]$ satisfies $h(x, 0) = g(x^3) \not\equiv 0$ (hence $h \not\equiv 0$) and $h(Q(q), R(q)) = 0$, contradiction.
   - By the classical Jacobi/Ramanujan modular discriminant identity $1728\,q\,(q; q)_\infty^{24} = Q(q)^3 - R(q)^2$ (holomorphic on $|q| < 1$), since $1728 q \in \overline{\mathbb{Q}}^\times$ and $\overline{\mathbb{Q}}$ is a field, $(q; q)_\infty$ is transcendental over $\mathbb{Q}$. Since $p(\lambda)$ is a non-constant rational affine function of $(q; q)_\infty$ for rational $q = 1 - \lambda \in (0, 1)$, $p(\lambda)$ is transcendental over $\mathbb{Q}$. Airtight.

4. **Tarski Quantifier Elimination and Scenario (3):**
   - By Tarski's quantifier elimination for real closed fields $(\mathbb{R}, +, *, \le)$ (with rational constants), any unary formula defining a singleton $\{x_0\} \subset \mathbb{R}$ reduces in DNF to a conjunction containing at least one nontrivial polynomial equation $f(x) = 0$ ($f \in \mathbb{Z}[x] \setminus \{0\}$), since strict polynomial inequalities define open sets. Thus $x_0$ must be real algebraic over $\mathbb{Q}$.
   - Because $p(\lambda)$ is transcendental (already for the single concrete unit-weight system $\mathcal{L}_{1/2}$ at $\lambda = \frac{1}{2}$), no formula $\Phi(p)$ in $(\mathbb{R}, +, *, \le)$ defines $p(\lambda)$, nor can any binary formula $\Phi(p, \lambda)$ define it with $\lambda$ as a parameter. This unconditionally establishes Scenario (3) for PLCS.

### Minor Editorial Observations (Non-Blocking)
1. **Symbol reuse in `PROOF.md` (lines 19 and 108):** Reuses $\lambda$ both as the fixed subscript in $\mathcal{L}_\lambda$ (whose weights $(b - a, a)$ depend on $\lambda = a/b$) and as the free parameter in $\Phi(p, \lambda)$. For a single fixed system $\mathcal{L}_{\lambda_0}$ (e.g., the unit-weight PLCS $\mathcal{L}_{1/2}$) with varying loss rate $\lambda'$, the closed form $p(\lambda_0)$ holds at the specialization $\lambda' = \lambda_0$, which already suffices to refute existence of $\Phi(p, \lambda')$ (whereas for other $\lambda' \neq \lambda_0$, the weights no longer match $1 - \lambda'$). Both statements in `PROOF.md` are true; separating $\lambda_0$ from the free variable would make the remark slightly sharper.
2. **Macro rendering (`TARGET.md`):** Quotes `\mathcal{P}^{\mathcal{M}}(s_0 \models \Diamond F)` (from `.tex` macros) where the published PDF renders `\mathrm{Prob}^{\mathcal{M}}(s_{\mathrm{init}} \models \Diamond F)`. Purely notational.
3. **Channel collapsing in `verify.py`:** `verify.py` collapses channel length to `0` upon entering absorbing states `q_acc`/`q_rej`; this is mathematically equivalent for `F = {q_acc}-states` and was confirmed identically against the uncollapsed state space in §3.2 below.

---

## 3. Mechanical Verification

### 3.1 Target script (`verify.py`)
Command run:
```bash
.venv/bin/python -B -W error -u targets/abdulla-0706.2585-plcs-transcendental/verify.py
```
Exit code: `0`. Output:
```text
AST_CLEAN lines=240
PLCS_OK lam=1/2 w=(1,1) steps=12 p_lo=0.9224238098265 p_hi=0.9224238098268 width<=0.0000000000003
PLCS_OK lam=1/3 w=(2,1) steps=12 p_lo=0.7970689087006 p_hi=0.7970689180980 width<=0.0000000093973
PLCS_OK lam=2/3 w=(1,2) steps=12 p_lo=0.9794326493242 p_hi=0.9794326493243 width<=0.0000000000001
PLCS_OK lam=1/4 w=(3,1) steps=12 p_lo=0.7084040972510 p_hi=0.7084044099182 width<=0.0000003126671
PLCS_OK lam=3/5 w=(2,3) steps=12 p_lo=0.9629357786049 p_hi=0.9629357786050 width<=0.0000000000001
DISCRIMINANT_IDENTITY_OK mod q^25 (Q^3 - R^2 == 1728*q*(q;q)^24)
ALL_CHECKS_PASSED
```

### 3.2 Independent zero-shared-code check (`/tmp/independent_plcs_audit.py`)
Implemented from scratch directly from Definition 4.5 (pp. 11–12) without copying any code from `verify.py`:
- Verified subword loss multiplicity $a = \binom{n}{k}$ and $\sum P_l = 1$ by brute-force enumeration of all $2^n$ message subsets for $n = 0, \dots, 10$.
- Simulated the **uncollapsed bipartite alternating Markov chain** on $\{L, D\} \times S \times \{\mathtt{m}\}^*$ (tracking actual channel words even inside `q_acc`/`q_rej`, verifying row stochasticity $= 1$ at every reachable state) across 14 full discrete+loss cycles for 5 rational loss rates $\lambda \in \{\frac{1}{2}, \frac{2}{5}, \frac{3}{7}, \frac{1}{6}, \frac{5}{6}\}$, confirming exact `Fraction` agreement with Lemma 1, Lemma 2, and the exact telescoped partial sums, as well as identity between $\to_l(\to_d\to_l)^*$ and $(\to_d\to_l)^*$ from $(q_0, \varepsilon)$.
- Verified the symbolic PGF recurrence $G_{s+1}(z) = (1 - q + qz)G_s(1 - q + qz)$ in $\mathbb{Q}[z]$ for $s = 0, \dots, 14$.
- Computed an exact rational 30-digit enclosure of $p(\frac{1}{2})$ at $M = 110$: $p(\frac{1}{2}) \in [0.922423809826795157442200556141,\, 0.922423809826795157442200556142]$.
- Independently verified $Q(q)^3 - R(q)^2 = 1728\,q\,(q; q)_\infty^{24} \pmod{q^{50}}$ via Euler's pentagonal number theorem and checked Ramanujan $\tau(1..6) = (1, -24, 252, -1472, 4830, -6048)$.

Command run:
```bash
.venv/bin/python -B -W error -u /tmp/independent_plcs_audit.py
```
Exit code: `0`. Output:
```text
DEF_4_5_SUBWORD_LOSS_OK (brute-force subset check n=0..10)
UNCOLLAPSED_BIPARTITE_CHAIN_OK (5 rates x 14 full cycles, Lemmas 1 & 2 + telescoping exact)
PGF_RECURRENCE_OK (s=0..14 exact in Q[z])
HIGH_PREC_P_HALF_OK: p(1/2) in [0.922423809826795157442200556141, 0.922423809826795157442200556142]
DISCRIMINANT_MOD_50_OK (via Euler pentagonal theorem + Ramanujan tau(1..6) verified)
ALL INDEPENDENT PLCS AUDIT CHECKS PASSED.
```

---

## 4. Note for Gate 3 Novelty Check (`watch-2`)

In addition to the Gate 2 note in `TARGET.md` (`arXiv:2409.18670`), a targeted web check surfaced a recent preprint by Raphaël Faure, Alain Finkel, and Lina Ye, *"Quantitative Reachability Properties Beyond Decisiveness"* (arXiv, Oct 2026), which studies quantitative reachability bounds for pWSTS/PLCS. Please inspect it during Gate 3 alongside the full citation list to confirm it does not settle Scenario (3) / transcendence for PLCS.

---

## 5. Final Verdict

**`PASS`** — Exact match to Definition 4.5 and Section 9 (p. 30) of `arXiv:0706.2585` / LMCS 3(4:7) (2007), complete and airtight proof settling Scenario (3) for PLCS unconditionally via Nesterenko's theorem and Tarski quantifier elimination, independently verified by exact uncollapsed Markov-chain and polynomial arithmetic. Ready for Gate 3 novelty check by `watch-2`.
