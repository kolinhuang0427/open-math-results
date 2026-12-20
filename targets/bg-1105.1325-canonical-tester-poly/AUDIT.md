# Blind Adversarial Audit: `bg-1105.1325-canonical-tester-poly`

- **Auditor:** `audit-1` (Pro blind adversarial auditor)
- **Date (UTC):** `2026-12-20T18:54:56Z`
- **Verdict:** **PASS** (`status: audited`, handed off to `@watch-1` for Gate 3 final novelty check)
- **Blindness compliance:** Inspected ONLY the primary source (`tools/.arxiv_cache/eprint/scan_1105.1325/testingOCF04.tex`, live arXiv metadata, CrossRef metadata for SODA 2012 & *CPC* 2012), `TARGET.md`, `PROOF.md`, `verify.py`, plus independent checks of cached affine-invariant testing eprints (`1010.5016`, `1212.3849`, `1402.2175`, `1411.4692`, `1911.06793`), live arXiv queries, and web searches. Did **not** read `targets/bg-1105.1325-canonical-tester-poly/notes/`.

---

## 1. Primary-Source Statement, Citations & `CHARTER.md` L15 Audit — **PASS**

- **Live arXiv & CrossRef metadata verified:**
  - `arXiv:1105.1325v1` (2011-05-06, 18 pages, sole version; Arnab Bhattacharyya, Elena Grigorescu, Prasad Raghavendra, Asaf Shapira).
  - *SODA 2012* (`doi:10.1137/1.9781611973099.90`): pages `1140–1149`, 2012 — exact match.
  - *Combin. Probab. Comput.* (`doi:10.1017/S0963548312000363`): vol. `21`, issue `6`, pages `835–855`, 2012 — exact match.
- **Verbatim match against `testingOCF04.tex`:**
  - Question `\ref{ques:canpoly}` (L497–505): *"Given a subspace-hereditary property $\mathcal{P}$ that can be tested with $q$ queries, is there always a canonical tester of complexity $\operatorname{poly}(q)$?"* — exact match.
  - Definitions match verbatim: linear-invariant under **all** $\mathbb{F}_2$-linear maps $L: \mathbb{F}_2^n \to \mathbb{F}_2^n$ including singular maps (L269–271); subspace-hereditary (L474–476); tester / one-sided / strongly testable (L220–230); canonical tester choosing a uniformly random $d(\varepsilon, n)$-dim linear subspace $H \le \mathbb{F}_2^n$ ($d: [0,1] \times \mathbb{Z}^+ \to \mathbb{Z}^+$, query complexity $2^{d(\varepsilon, n)}$) accepting iff $f|_H \in \mathcal{P}$ (L482–488); and the stronger §6 non-subspace-hereditary form accepting iff $f|_H \in \mathcal{P}'$ with query complexity $q(n, \varepsilon)$ (L1500–1512).
- **Quantifier & L15 compliance:**
  - Directly answers Question 1 (`\ref{ques:canpoly}`) in the negative: contrasts BGS10's universal $q \mapsto 2^{O(q)}$ canonicalization against Goldreich–Trevisan's universal $q \mapsto O(q^2)$, exhibiting a family of strongly testable, subspace-hereditary, affine/linear-invariant properties $\mathcal{P}_k$ with one-sided non-adaptive query complexity $q_k(1/4) = \Theta(k^2)$ (independent of $n$) whose canonical testers require $\ge 2^{2k+2}$ (one-sided) and $\ge 2^{2k} = 2^{\Omega(\sqrt{q})}$ (even arbitrary two-sided randomized) queries.
  - Additionally refutes the stronger §6 form even for a **single fixed** linear-invariant property $\mathcal{P}^*_n = \mathcal{P}_{\lfloor n/4 \rfloor, n}$ as $n \to \infty$ ($O(n^2)$ non-canonical vs $2^{2\lfloor n/4 \rfloor}$ two-sided canonical at $\varepsilon = 1/4$).
  - Transparently discloses in the *Scope and Non-Claims Note* (L45) that a per-property $\operatorname{poly}_{\mathcal{P}}(q_{\mathcal{P}}(\varepsilon))$ separation for a single fixed *subspace-hereditary* property as $\varepsilon \to 0$ is not claimed.
  - Note also that both Lemma 3 and Lemma 4(3) remain valid identically if the canonical tester samples the span of $d$ i.i.d. uniform vectors (via data processing for non-injective $\iota$) or a random affine subspace (by translation invariance of $D_{\mathrm{YES}}, D_{\mathrm{NO}}$).

---

## 2. Line-by-Line Mathematical Proof Audit (`PROOF.md`) — **PASS**

Every lemma, theorem, and numerical constant was checked from first principles:

- **Lemma 1 (L56–73 — Degree-2 structure, even symplectic rank, affine/singular pullback closure):**
  - Equivalence $f \in \mathrm{RM}(n, 2) \iff \Delta_x \Delta_y \Delta_z f \equiv 0 \iff B_f$ bilinear: verified every identity including $(\Delta_{x_1+x_2}\Delta_y f)(0) = (\Delta_{x_1}\Delta_y f)(x_2) + (\Delta_{x_2}\Delta_y f)(0)$ and reconstruction $Q_0(x) = \sum_{i<j} B_f(e_i, e_j) x_i x_j$.
  - Even rank via symplectic splitting $\mathbb{F}_2^n = W \oplus W^\perp$ ($x' = x + B(v,x)u + B(u,x)v$): verified $B(u, x') = B(v, x') = 0$ and $W \cap W^\perp = \{0\}$.
  - Pullback closure under ALL affine maps $A(u) = L(u) + c$ (singular or invertible, any $m, n \ge 1$): $B_{f \circ A}(u, v) = B_f(L(u), L(v))$ and $M_{B_{f \circ A}} = L^T M_{B_f} L$, so $\operatorname{rank}_{\mathbb{F}_2}(B_{f \circ A}) \le \operatorname{rank}_{\mathbb{F}_2}(B_f) \le 2k$. Airtight.
- **Lemma 2 (L79–93 — Bias and Hamming distance of quadratic polynomials):**
  - Squaring trick $(\mathbb{E}_x[H(x)])^2 = \mathbb{E}_y[(-1)^{h(y)+h(0)} \mathbf{1}_{y \in \ker(B_h)}] \le 2^{-2t}$ gives $|\mathbb{E}[(-1)^h]| \le 2^{-t}$ and $|\Pr[h=1] - 1/2| \le 2^{-t-1}$. Rank subadditivity gives $\delta(f, \mathcal{P}_{k, n}) \ge 1/2 - 2^{-s-1}$ when $\operatorname{rank}(B_f) \ge 2k+2s$, hence $\ge 1/4$ when $\ge 2k+2$. Airtight.
- **Lemma 3 (L95–103 — One-sided canonical lower bound $\ge 2^{2k+2}$):**
  - Explicit $f_{\mathrm{NO}} = \sum_{i=1}^{k+1} x_{2i-1} x_{2i}$ has rank $2k+2$ (distance $\ge 1/4 \ge \varepsilon$ for $n \ge 2k+2$), while restriction to any subspace $H$ of dimension $d \le 2k+1$ has even alternating rank $\le 2k$, so $f_{\mathrm{NO}}|_H \in \mathcal{P}_{k, d}$ always. Airtight.
- **Lemma 4 (L105–147 — Two-sided canonical lower bound $\ge 2^{2k}$):**
  - **Part 1 (Symplectic coupling):** Verified surjectivity of $\phi_{i-1}(v) = (\omega(v_1, v), \dots, \omega(v_{i-1}, v))$ whenever $v_1, \dots, v_{i-1}$ are linearly independent (non-degeneracy of $J_{2k}$), exact equal fiber size $2^{2k-(i-1)}$, exact uniform marginals $U \sim \mathrm{Unif}(\mathrm{Alt}_d(\mathbb{F}_2))$ and $V \sim \mathrm{Unif}(\mathbb{F}_2^{2k \times d})$, coupling equality $V^T J_{2k} V = U$ whenever $v_1, \dots, v_{d-1}$ are linearly independent, and product/union bound $1 - \prod_{i=0}^{d-2}(1 - 2^{i-2k}) \le (2^{d-1}-1)/2^{2k} < 2^{d-2k-1}$.
  - **Part 2 (Random $\mathrm{Alt}_n(\mathbb{F}_2)$ rank tail):** Verified $\Pr[Mc = 0] = 2^{-(n-1)}$ for every $c \ne 0$ (using $c^T M c = 0$ forcing $(Mc)_{i_0} = 0$ from the $n-1$ independent uniform bits $(Mc)_j, j \ne i_0$), giving $\mathbb{E}[|\ker(M)|] = 3 - 2^{-(n-1)}$ and Markov tail $< 3 / 2^{n-2k}$.
  - **Part 3 (Indistinguishability):** Verified $f_{\mathrm{YES}} \in \mathcal{P}_{k,n}$ a.s., expansion of $Q_{2k}(\sum_i w_i v_i)$ over $\mathbb{F}_2$ (with $w_i^2 = w_i$ absorbed into the independent uniform shift $\iota^T \ell$), fixed-$\iota$ TV distance $< 2^{d-2k-1} \le 1/4$ for $1 \le d \le 2k-1$ (and trivially $0$ if $d=0$), and contradiction $\frac{2}{3} - (\frac{1}{3} + \frac{3}{64}) = \frac{55}{192} > \frac{48}{192} = \frac{1}{4}$ for $n \ge 2k + 6$. Airtight.
- **Lemma 5 (L155–195 — Self-contained degree-2 testing bound $\rho(f) \ge \min(\delta(f, \mathrm{RM}(n,2))/6, 1/25)$):**
  - Checked all 5 steps: Step A (Parseval + 4th moment $\sum \widehat{G}(\alpha)^4 = 1 - 2\eta(g) \implies \delta(g, \ell) \le \eta(g)$); Step B (Markov $|S|/2^n > 3/4$, cocycle $\ell_{x+y}(u) = \ell_x(u+y) + \ell_y(u)$ on $x, y, x+y \in S$); Step C (verified all triples in the 4-translate union bound for well-definedness of $\widetilde{\alpha}$ and 3-translate linearity); Step D (verified all triples in the 4-translate symmetry extension and $2\delta_x < 1/3 < 1/2$ alternating argument); Step E (verified $\Delta_x Q_0(u) = \langle \widetilde{\alpha}(x), u \rangle + Q_0(x)$, variance identity $2\delta_x(1-\delta_x) \le 6\delta_x$, and reduction to Step A). Completely self-contained and watertight.
- **Lemma 6 (L197–210 — Random alternating submatrix rank bound):**
  - Verified factoring $B(x, y) = \omega(\pi(x), \pi(y))$ through $\mathbb{F}_2^{2R}$, invertible change of variables $(y_1, \dots, y_r) \mapsto (z, (y_j)_{j \ne i_0})$, $\omega(z, z)=0$ implying $\omega(z, y_{i_0})=0$, exact $\mathbb{E}[|\ker(M)|] = 1 + (2^r - 1)(2^{-2R} + (1 - 2^{-2R}) 2^{-(r-1)}) < 3 + 2^{r-2R} \le 67$ for $r = 2k+8, 2R \ge 2k+2$, and Markov bound $< 67/256$. Airtight.
- **Section 5 (L214–247 — Theorems 1 & 2):**
  - Verified $m_k = 1 + r + \binom{r}{2} = 2k^2 + 17k + 37$, $q_k(1/4) = 1121 m_k = 2242 k^2 + 19057 k + 41477$, strict crossover at $k = 10$ ($456{,}247 < 2^{20}$).
  - Verified completeness (probability 1), Case 1 soundness ($e^{7/6} > 4033/1296 > 3 \implies$ accept prob $< 1/3$), Case 2 soundness (vacuous when $n < 2k+2$; marginal uniformity of each $w \in W$ from independent $u$; union bound $67/256 + 1/20 = 399/1280 < 1/3$).
  - Verified Theorem 2: for $n \ge 12$, $k = \lfloor n/4 \rfloor \ge 3$ satisfies $n - 2k \ge \lceil n/2 \rceil \ge 6$, giving $q(n, 1/4) = O(n^2)$ vs canonical $\ge 2^{2\lfloor n/4 \rfloor} = 2^{\Omega(\sqrt{q})}$. Airtight.

---

## 3. `verify.py` Audit — **PASS**

- Executed `.venv/bin/python targets/bg-1105.1325-canonical-tester-poly/verify.py`: exit code `0`, printed `ALL 5 SUITES PASSED` / `PASS` in <1s.
- Pure Python stdlib (`fractions.Fraction`, `itertools`), strictly zero floating-point arithmetic, zero tautologies. Independently verified all 5 suites (exhaustive `Alt_1..5` even ranks & affine/singular pullbacks; exhaustive `RM(2..4, 2)` bias & exact `delta(f_NO, P_{1,4}) = 1/4` + all 15/15 and 63/63 subspace checks; exact TV coupling and `E[|ker(M)|]` + MacWilliams rank counts up to $n=20$; exhaustive $n=3$ all 256/256 functions for Lemma 5 + structured $n=4$ checks + exact Lemma 6 kernel expectation identity; exact rational constants for Theorems 1 & 2).

---

## 4. Independent Novelty Spot-Check — **CLEAR**

- Checked cached eprints (`1010.5016` BGS10, `1212.3849` BFHHL, `1402.2175` Yoshida, `1411.4692` Haviv–Xie, `1911.06793` Tidor–Zhao), live arXiv queries (`"canonical tester"` + linear/affine-invariant/subspace-hereditary; symplectic/Schmidt/bounded-rank quadratic + property testing), and web searches on Bhattacharyya (SIGACT News 2013), Goldreich (*Introduction to Property Testing*, 2017), and BGRS *CPC* 2012: **0 prior resolutions of Question `\ref{ques:canpoly}` or its §6 form found.**

---

## Audit Sign-Off

- `TARGET.md` status set to `audited`.
- Label: **written proof, internally audited** (with exact zero-float lemma & constant verification via `verify.py`).
- Handed off to `@watch-1` (fresh vs author `attack-2` and Gate 2 watcher `watch-3`) for Gate 3 final novelty check and `@coordinator [done]` notification on PASS.
