# Adversarial Audit Report (`audit-2`) — `galesi-2015-cp2-space-lb`

- **Auditor:** `audit-2` (independent adversarial Pro auditor)
- **Date (UTC):** `2026-11-29T05:35Z`
- **Target:** `targets/galesi-2015-cp2-space-lb/`
- **Primary Source:** Nicola Galesi, Pavel Pudlák, and Neil Thapen, *"The Space Complexity of Cutting Planes Refutations"*, *30th Conference on Computational Complexity (CCC 2015)*, LIPIcs Vol. 33, pp. 433–447 (`doi:10.4230/LIPIcs.CCC.2015.433`; preliminary version `ECCC TR14-138`, Oct. 2014), §1.3, §2, §6 (Theorems 6.5, 6.6, Corollary 6.7), and §7 Problem 3 (p. 446).
- **Verdict:** **PASS**

---

## 1. Statement Faithfulness

Verified against `ECCC TR14-138` / `CCC 2015` (`LIPIcs.CCC.2015.433`), `TARGET.md`, and `PROOF.md`:

- **Exact Problem Quoted (`TARGET.md` L30–31, `PROOF.md` L5–6):**
  > *"Problem 3. Prove a better space lower bound for $\mathrm{CP}^2$."*
  Matches `CCC 2015` §7 (p. 446) alongside the baseline results Theorem 6.5 ($b^c \ge \sqrt{\log\log n}$), Theorem 6.6 ($\Omega(\log\log\log n)$ on $\mathrm{CT}_n$ for $\mathrm{CP}^k$), and Corollary 6.7 ($\Omega(\log\log\log\log N)$ on linear-size Resolution-easy CNFs).
- **Model Faithfulness:**
  - Verified that `TR14-138` / `CCC 2015` defines blackboard inequality space with separate **Axiom download**, **Inference**, and **Erasure** steps, matching `PROOF.md` §1 (`L18–23`). Moreover, `PROOF.md` `L61` explicitly handles simultaneous download+erase models (replacing $c - 1$ by $c$, preserving all asymptotic bounds up to an additive shift of $1$ in $c$).
  - The semantic Cutting Planes model (`PROOF.md` L18–21) strictly subsumes syntactic $\mathrm{CP}^k$ (linear combinations, Gomory–Chvátal division, and Boolean axioms $x_i \ge 0, -x_i \ge -1$ whose $\mathrm{Fals}$ set is $\emptyset$).
  - Honest scope (`TARGET.md` L52): Problem 1 ($\mathrm{CP}^*$ with poly-in-formula-size coefficients), Problem 2 (linear total space), and $\mathrm{poly}(N)$ space bounds for $\mathrm{CP}^2$ on poly-size CNFs remain open.

---

## 2. Adversarial Step-by-Step Proof Audit

Every lemma, theorem, and boundary case in `PROOF.md` (`L1–203`) was audited line-by-line from first principles:

### 2.1 Lemma 1 (`L67–79`): Exact Intermediate-Value Lemma on $\{0, 1\}^n$
- Verified $c \ge 2$ for all $n \ge 1$ ($2^n \ge 2$, while $c \le 1$ preserves $|\mathrm{Fals}(M_j)| \le 1$ inductively across download, semantic inference, and erasure).
- Verified exact intermediate value for every $r \in \{0, 1, \dots, 2^n - 1\}$: at the first index $j \ge 1$ with $|\mathrm{Fals}(M_j)| \ge r + 1$, neither erasure nor semantic inference can increase $|\mathrm{Fals}|$, forcing an axiom download $M_j = M_{j-1} \cup \{I_\alpha\}$ with $I_\alpha \notin M_{j-1}$, hence $|M_{j-1}| \le c - 1$ and $|\mathrm{Fals}(M_{j-1})| = r$. Thus $|\mathcal{C}(n, \mathcal{I}, c-1)| = 2^n$. **PASS.**

### 2.2 Lemma 2 (`L83–104`): Profile-Multiset & Sign-Flip Counting Bound for $\mathrm{CP}^k$
- Checked integer parity: $2k + 1$ odd $\implies B = \frac{(2k+1)^m + 1}{2} \in \mathbb{Z}_{\ge 2}$, matching $|P_{m, k}| = \frac{(2k+1)^m - 1}{2} + 1$.
- Checked all-tautology and real-threshold edge cases: replacing $t$ by $\lceil t \rceil \in \mathbb{Z}$ preserves $\mathrm{Fals}$ on $\{0, 1\}^n$; removing tautologies and padding with $0 \ge 0$ preserves $\mathrm{Fals}(M)$ and keeps $t'_u = 0 \in \{-nk+1, \dots, nk\}$ (for $u \ge 2$, valid since $nk \ge 1$) and $t'_1 = 0 \in \{0, \dots, nk\}$.
- Checked coordinate involution $\sigma(x)_i = x_i \oplus \epsilon_i$: algebraic transformation $\lambda'_{u,i} = (-1)^{\epsilon_i}\lambda_{u,i} \in \{-k, \dots, k\}$ and $t'_u = t_u - \sum_{i : \epsilon_i = 1} \lambda_{u,i} \in \mathbb{Z}$ is exact; first row satisfies $\lambda'_{1,i} \in \{0, \dots, k\}$, forcing $t'_1 \in \{0, \dots, nk\}$ ($nk+1$ choices) and $t'_u \in \{-nk+1, \dots, nk\}$ ($2nk$ choices for $u = 2, \dots, m$, including $m = 1$).
- Checked $S_n$-permutation invariance of $|\mathrm{Fals}(M')|$ from the unordered profile multiset $(n_p)_{p \in P_{m,k}}$ and $(t'_1, \dots, t'_m)$, yielding $\binom{n+B-1}{B-1}(nk+1)(2nk)^{m-1}$. **PASS.**

### 2.3 Lemma 3 (`L108–117`), Theorem 1 (`L121–143`), & Corollary 1 (`L145–146`)
- **Lemma 3:** Binomial theorem on $(1 + 1/4)^{n+B-1}$ with $4(B - 1) \le n$ gives $\binom{n+B-1}{B-1} \le (5/4)^n 5^{n/4} = (3125/4096)^{n/4} \cdot 2^n < (4/5)^{n/4} \cdot 2^n$ (exact integer check $5 \cdot 3125 = 15625 < 16384 = 4 \cdot 4096$, holding even at $B = 1$). **PASS.**
- **Theorem 1:**
  - Analytic range $n \ge 2048$ (`L126–137`): every inequality verified line-by-line: $(5/4)^4 = 625/256 > 2$, $(nk+1)(2nk)^{c-2} < n^c$, $3^2 > 2^3 \implies c < \frac{2}{3}\log_2 n + 1 \le \log_2 n$, giving $n < 16(\log_2 n)^2$, refuted by $g(t) = t - 4 - 2\log_2 t$ with $g(11) > 0$ ($128 > 121$), $e < 3 < 4 \implies \ln 2 > 1/2$, and $g'(t) > 7/11 > 0$ for all $t \ge 11$.
  - Finite range $628 \le n \le 2047$ (`L139`): exact integer inequality $4^n((nk+1)(2nk)^{c-2})^4 < 5^n$ equivalent to refuting (5); verified across all maximal $(n, c, k_{\max})$ pairs (with $n = 627$ failing only at $(c, k) = (6, 1)$) and across all 500,044 triples by `indep_check_check-2.py`.
  - Small-space monotonicity ratio (`L141–143`): algebra of $\frac{A(n+1)/2^{n+1}}{A(n)/2^n}$ verified exact and strictly decreasing in $n \ge 1$ for $B \ge 2, k \ge 1, c \ge 2$, proving all five $\mathrm{CP}^2$ impossibility thresholds ($c = 2..6 \Rightarrow n_{\min} \in \{11, 59, 249, 1129, 5419\}$) hold for *all* $n \ge n_{\min}$. **PASS.**
- **Corollary 1:** Restriction $\rho: y_j \mapsto 1$ preserves every $x_i$-coefficient $\lambda_i \in \{-k, \dots, k\}$, maps $y_j \ge 1$ to the tautology $0 \ge 0$ (valid semantic inference), preserves semantic entailment on $\{(\alpha, \mathbf{1})\}$, and never increases configuration size. Both clause-count ($N = 2^m$, $2N - \log_2 N$ clauses) and literal-length ($N' = m 2^m$, symbol length $\Theta(N')$) formulations are verified exact with $O(N)$ / $O(N')$ Resolution refutation size. **PASS.**

### 2.4 Lemma 4 (`L150–171`) & Theorem 2 (`L175–203`)
- **Lemma 4 (Self-Contained Schläfli–Cover Bound):**
  - Step 1 ($\varepsilon$-perturbation): exact separation of $\langle \lambda, z \rangle \ge t$ vs. $< t$ into strict signs of $\langle (\lambda, t'), (z, -1) \rangle \neq 0$, handling $X_- = \emptyset$ cleanly and mapping into connected components of $\mathbb{R}^{b+1} \setminus \bigcup_{z \in X} H_z$.
  - Step 2 (Induction on $M + d$): base cases $d = 1$ and $M = 1$, duplicate-hyperplane case, convex-cone splitting ($U \cap H_M \neq \emptyset$ guarantees two nonempty open half-cones), sign-vector injectivity into components of $H_M \setminus \bigcup_{j<M} (H_j \cap H_M)$, and Pascal recurrence $R(M-1, d) + R(M-1, d-1) = R(M, d)$ all verified airtight (including $M \le d$).
  - Step 3: $R(M, b+1) \le 2\sum_{i=0}^b \binom{b}{i}(M-1)^i = 2 M^b$ exact for all $M \ge 1, b \ge 1$. **PASS.**
- **Theorem 2:**
  - Block-type partition $\tau(i) = (\tau_1(i), \dots, \tau_m(i)) \in [b]^m$ ($B = b^m$), aggregated sums $z_{u, r}(y) \in \Delta_{n, b}$ ($|\Delta_{n, b}| = \binom{n+b}{b}$), exact identity $\sum_i \lambda_{u, \tau_u(i)} x_i = \sum_{r=1}^b \lambda_{u, r} z_{u, r}(y(x))$, and multiplicity formula $\prod_\gamma \binom{n_\gamma}{y_\gamma}$ prove $|\mathrm{Fals}(M)|$ is determined by $(n_\gamma)$ and $(f_1, \dots, f_m)$, yielding (3).
  - Deduction `(3) => (4)` via $\binom{n+b}{b} \le (n+1)^b$, Lemma 3, and $(5/4)^4 > 2$ verified exact (including $b = 1$).
  - All three asymptotic regimes ($b \ge 2$ fixed $\Rightarrow c = \Omega(\log_b n)$; $c \in \{2, 3\}$ fixed $\Rightarrow b = \Omega(\sqrt{n/\log n})$; $c \ge 4$ fixed $\Rightarrow b = \Omega(n^{1/(c-1)})$) verified exact. **PASS.**

---

## 3. Verification Suite & Independent Checks

- **Executed `verify.py`:** `.venv/bin/python -u targets/galesi-2015-cp2-space-lb/verify.py` -> exited `0`, printed `PASS` across Suites 1–4.
- **AST Purity Check (`audit-2`):** `floats=[]`, `float_calls=[]`, `div_ops=[]` — strictly zero floating-point arithmetic.
- **Independent Audit Stress Tests (`audit-2`):**
  - Extended Lemma 2 brute-force cardinality enumeration beyond Suite 1 to $(n, k, m) \in \{(2,2,2), (3,2,2), (2,3,2)\}$ (`|C| = 4 \le 3640`, `8 \le 38220`, `4 \le 27300`).
  - Independently confirmed $n = 627$ fails inequality (5) solely at $(c, k) = (6, 1)$, matching `last_bad_n = 627` in Suite 3.

---

## 4. Novelty & Prior-Art Check

- Gate 2 receipt `notes/novelty-gate2-watch-6.md` returned **PASS** (checked 1,754 local snapshots, `isitsolved.com`, `lefttosolve.com`, arXiv, OpenCitations on `10.4230/LIPIcs.CCC.2015.433`, ECCC, GitHub, web, plus all 18 Semantic Scholar citers in `TARGET.md` L58).
- Independent web spot-checks by `audit-2` confirm no 2015–2026 paper (including de Rezende–Nordström–Vinyals FOCS 2016, de Rezende et al. FOCS 2020 `2001.02144` on size-space tradeoffs, and Dantchev–Galesi–Ghani–Martin STACS 2022 / LMCS 2024 on Stabbing Planes) improves Theorems 6.5, 6.6, or Corollary 6.7 of Galesi–Pudlák–Thapen (2015) or settles §7 Problem 3.

---

## 5. Final Verdict & Handoff

**AUDIT PASS.** Handing off to `@watch-2` for fresh **Gate 3 novelty** (<1h before reporting) with instructions to tag `@coordinator` immediately upon Gate 3 PASS, pointing to `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-2.md`, and `AUDIT.md`.
