# Disproof of the Guessing-Entropy Adaptive Secrecy Capacity Conjecture

**Status:** Complete, unconditional disproof (elementary finite counterexamples and unbounded family)  
**Target:** [TARGET.md](TARGET.md) — Michele Boreale and Francesca Pampaloni, *Quantitative Information Flow under Generic Leakage Functions and Adaptive Adversaries*, *Logical Methods in Computer Science* **11**(4:5):1–31 (2015), `doi:10.2168/LMCS-11(4:5)2015`, `lmcs:1606`, published `2015-11-10` (VoR PDF SHA-256 `11da20731ef2f7cbe5576687db9e5450408dd91aeb00c161d8ade16107a36dd4`; arXiv eprint `arXiv:1507.05766` SHA-256 `23a231f091f109eb92479fc5c3ff644ea82dc205b4f8953e9e797691a1b95151`).  
**Verification script:** [verify.py](verify.py) (independently verified pure-integer exact rational verifier, `ast`/`signal`/`sys` only, `414` lines, `3,639` AST nodes, SHA-256 `210e92ab711201ed5d6babed3a379669c061e6e76d089abfa17dc5ee0e71f772`, exit `0`, `DET=True`, `ALL_CHECKS_PASSED`).

---

## Theorem (Disproof)

Let $K \ge 2$ be any integer. The conjecture printed on VoR PDF p. 16 (Section 5) states that for every action-based randomization mechanism $\mathcal{S}$ with $K = |\mathcal{X}/{\equiv}|$ indistinguishability classes, the adaptive secrecy capacity under guessing entropy satisfies $C(\mathcal{S}) = \frac{K-1}{2}$.

**This conjecture is false for every $K \ge 2$.** Moreover, $C(\mathcal{S})$ is not bounded by any function of $K$ alone:

$$\sup\{\, C(\mathcal{S}) : \mathcal{S} \text{ finite deterministic } 1\text{-action mechanism with } |\mathcal{X}/{\equiv}| = K \,\} = +\infty.$$

The refutation holds **simultaneously** under:
1. the standard guessing entropy $G_{\mathrm{std}}(q) = \sum_{i=1}^{|q|} i\, q_{(i)}$ (where $q_{(1)} \ge \dots \ge q_{(|q|)}$), and
2. the literal formula printed in Example 2.3 (VoR PDF p. 4), $G_{\mathrm{lit}}(q) = \sum_{i=1}^{|q|-1} i\, q_{(i)}$ (with the empty-sum convention $\sum_{i=1}^{0} = 0$ on singleton distributions, matching the authors' commented-out calculation in the arXiv v1 source),

and holds even when restricted to **strictly positive, strictly decreasing (tie-free) rational priors**.

---

## 1. Exact Problem Setup and Definitions

Following [TARGET.md](TARGET.md) and the VoR PDF (*LMCS* **11**(4:5):1–31, 2015):

- **Mechanism (Definition 2.1, VoR PDF p. 3):** A 4-tuple $\mathcal{S} = (\mathcal{X}, \mathcal{Y}, \mathrm{Act}, \{M_a : a \in \mathrm{Act}\})$ of finite nonempty sets with $|\mathcal{X}| \times |\mathcal{Y}|$ stochastic matrices $M_a$. It is *deterministic* if every entry of every $M_a$ is in $\{0, 1\}$. No upper bound on class sizes (such as singleton classes) is assumed anywhere in the paper.
- **Indistinguishability classes (Definition 5.1 & Lemma 5.2, VoR PDF p. 14):** $x \equiv x'$ iff $p_a(\cdot \mid x) = p_a(\cdot \mid x')$ for all $a \in \mathrm{Act}$, with $K = |\mathcal{X}/{\equiv}|$.
- **Leakage and adaptive secrecy capacity (Definition 2.8 & Definition 2.9, VoR PDF p. 7):** For a prior $p \in \mathcal{P}$ on $\mathcal{X}$, a finite strategy $\sigma$ inducing observation $Y$, and an uncertainty function $U$:
  $$U(X) = U(p), \qquad U_\sigma(X \mid Y) = \sum_{y^l : p_\sigma(y^l) > 0} p_\sigma(y^l)\, U\bigl(p_\sigma(\cdot \mid y^l)\bigr), \qquad I_\sigma(\mathcal{S}, p) = U(X) - U_\sigma(X \mid Y),$$
  $$I_\star(\mathcal{S}, p) = \sup_\sigma I_\sigma(\mathcal{S}, p), \qquad C(\mathcal{S}) = \sup_{p \in \mathcal{P}} I_\star(\mathcal{S}, p).$$
  The measure $I_\sigma$ is strictly **additive**, with no normalization by $|\mathcal{X}|$, class size, or $U(X)$.
- **Conjecture (Section 5, VoR PDF p. 16):**
  > "Concerning capacity, we do not have a general formula for the maximizing distribution. In what follows, we limit our discussion to two important cases for $U(\cdot)$, Shannon entropy and error entropy. In both cases, capacity only depends on the number $K$ of indistinguishability classes. For guessing entropy, we conjecture that $C(\mathcal{S}) = \frac{K-1}{2}$, but at the moment a proof of this fact escapes us."

  The quoted text explicitly specifies that $K$ is the number of indistinguishability classes (not $n = |\mathcal{X}|$), matching Theorem 5.6 (VoR PDF pp. 16–17), which defines $K = |\mathcal{X}/{\equiv}|$. *(The arXiv v1 LaTeX source also carries the author-only comment `\mik{Controllare congettura G.E.}` immediately preceding this sentence.)*

- **Single-action deterministic lower bound (valid for both $G_{\mathrm{std}}$ and $G_{\mathrm{lit}}$):** Whenever $\mathrm{Act} = \{a\}$ and $\mathcal{S}$ is deterministic with $M_a(x, y) = \mathbf{1}[y = f(x)]$ for a surjection $f : \mathcal{X} \to \mathcal{Y}$, the indistinguishability classes are the fibers $c_y = f^{-1}(y)$ ($|\mathcal{X}/{\equiv}| = |\mathcal{Y}| = K$), and the single-step strategy $\sigma = [a]$ reveals $[X]$ deterministically. Hence for every prior $p \in \mathcal{P}$ and **either** choice of $U \in \{G_{\mathrm{std}}, G_{\mathrm{lit}}\}$,
  $$C(\mathcal{S}) \ge I_\star(\mathcal{S}, p) \ge I_{[a]}(\mathcal{S}, p) = I(X; [X]) = U(p) - \sum_{y \in \mathcal{Y} : p(c_y) > 0} p(c_y)\, U\bigl(p(\cdot \mid c_y)\bigr). \tag{1}$$
  Inequality (1) follows **directly from Definition 2.8(3) and Definition 2.9** and does *not* require concavity of $U$ (nor Proposition 5.4 / Theorem 5.5). In particular, this handles $G_{\mathrm{lit}}$ cleanly despite the fact that $G_{\mathrm{lit}}$ fails concavity (Remark 3.1).

---

## 2. Explicit Counterexamples and Unbounded Separation

### 2.1. The deterministic family $\mathcal{S}_{K, m}$

For any integers $K \ge 2$ and $m \ge 1$, set $n = Km$ and define the finite deterministic $1$-action mechanism $\mathcal{S}_{K, m} = (\mathcal{X}, \mathcal{Y}, \mathrm{Act}, \{M_a\})$ by:
- $\mathcal{X} = \{1, 2, \dots, Km\}$, $\mathcal{Y} = \{1, 2, \dots, K\}$, $\mathrm{Act} = \{a\}$;
- $M_a(x, y) = 1$ if $y \equiv x \pmod K$ (with representatives $y \in \{1, \dots, K\}$), and $0$ otherwise.

Every row of $M_a$ is a standard basis vector, so $\mathcal{S}_{K, m}$ satisfies Definition 2.1. Its indistinguishability classes are the $K$ residue classes
$$c_r = \{\, r + K(j - 1) : j = 1, \dots, m \,\} \qquad (r = 1, \dots, K),$$
each of size $m$, so $|\mathcal{X}/{\equiv}| = K$.

### 2.2. Minimal-size counterexample ($n = 3, K = 2$, block sizes $(2, 1)$)

Let $\mathcal{X} = \{1, 2, 3\}$, $\mathcal{Y} = \{1, 2\}$, $\mathrm{Act} = \{a\}$, with $f(1) = 1$ and $f(2) = f(3) = 2$ (classes $c_1 = \{1\}$, $c_2 = \{2, 3\}$, so $K = 2$ and $\frac{K-1}{2} = \frac{1}{2}$).

- **Strictly positive, strictly decreasing (tie-free) prior $p = (\frac{4}{9}, \frac{3}{9}, \frac{2}{9})$:** Here $p(c_1) = \frac{4}{9}$ with conditional $(1)$, and $p(c_2) = \frac{5}{9}$ with conditional $(\frac{3}{5}, \frac{2}{5})$.
  - *Standard $G_{\mathrm{std}}$:*
    $$G_{\mathrm{std}}(X) = \frac{1 \cdot 4 + 2 \cdot 3 + 3 \cdot 2}{9} = \frac{16}{9}, \qquad G_{\mathrm{std}}(X \mid [X]) = \frac{4}{9} \cdot 1 + \frac{5}{9}\!\left(1 \cdot \frac{3}{5} + 2 \cdot \frac{2}{5}\right) = \frac{11}{9},$$
    $$C_{\mathrm{std}}(\mathcal{S}) \ge I_{\mathrm{std}}(X; [X]) = \frac{16}{9} - \frac{11}{9} = \frac{5}{9} > \frac{1}{2} = \frac{K-1}{2}.$$
  - *Literal $G_{\mathrm{lit}}$ (with $\sum_{i=1}^0 = 0$ on $c_1$):*
    $$G_{\mathrm{lit}}(X) = \frac{1 \cdot 4 + 2 \cdot 3}{9} = \frac{10}{9}, \qquad G_{\mathrm{lit}}(X \mid [X]) = \frac{4}{9} \cdot 0 + \frac{5}{9}\!\left(1 \cdot \frac{3}{5}\right) = \frac{3}{9} = \frac{1}{3},$$
    $$C_{\mathrm{lit}}(\mathcal{S}) \ge I_{\mathrm{lit}}(X; [X]) = \frac{10}{9} - \frac{3}{9} = \frac{7}{9} > \frac{1}{2} = \frac{K-1}{2}.$$
- **Uniform prior $u = (\frac{1}{3}, \frac{1}{3}, \frac{1}{3})$:** With $c_1 = \{1, 2\}, c_2 = \{3\}$, one gets $G_{\mathrm{std}}(X) = 2$, $G_{\mathrm{std}}(X \mid [X]) = \frac{2}{3} \cdot \frac{3}{2} + \frac{1}{3} \cdot 1 = \frac{4}{3}$, so $I_{\mathrm{std}} = \frac{2}{3} > \frac{1}{2}$, and similarly $G_{\mathrm{lit}}(X) = 1$, $G_{\mathrm{lit}}(X \mid [X]) = \frac{2}{3} \cdot \frac{1}{2} + \frac{1}{3} \cdot 0 = \frac{1}{3}$, so $I_{\mathrm{lit}} = \frac{2}{3} > \frac{1}{2}$.

### 2.3. Balanced tie-free counterexample ($\mathcal{S}_{2, 2}$, $n = 4, K = 2$)

Take $\mathcal{S}_{2, 2}$ with $c_1 = \{1, 3\}$, $c_2 = \{2, 4\}$, and the strictly positive, strictly decreasing prior $p = (\frac{4}{10}, \frac{3}{10}, \frac{2}{10}, \frac{1}{10})$. Then $p(c_1) = \frac{6}{10}$ with conditional $(\frac{2}{3}, \frac{1}{3})$, and $p(c_2) = \frac{4}{10}$ with conditional $(\frac{3}{4}, \frac{1}{4})$.

- *Standard $G_{\mathrm{std}}$:*
  $$G_{\mathrm{std}}(X) = \frac{1\cdot 4 + 2\cdot 3 + 3\cdot 2 + 4\cdot 1}{10} = \frac{20}{10} = 2,$$
  $$G_{\mathrm{std}}(X \mid [X]) = \frac{6}{10}\!\left(1\cdot\frac{2}{3} + 2\cdot\frac{1}{3}\right) + \frac{4}{10}\!\left(1\cdot\frac{3}{4} + 2\cdot\frac{1}{4}\right) = \frac{8}{10} + \frac{5}{10} = \frac{13}{10},$$
  $$C_{\mathrm{std}}(\mathcal{S}_{2, 2}) \ge I_{\mathrm{std}}(X; [X]) = 2 - \frac{13}{10} = \frac{7}{10} > \frac{1}{2} = \frac{K-1}{2}.$$
- *Literal $G_{\mathrm{lit}}$:*
  $$G_{\mathrm{lit}}(X) = \frac{1\cdot 4 + 2\cdot 3 + 3\cdot 2}{10} = \frac{16}{10} = \frac{8}{5}, \qquad G_{\mathrm{lit}}(X \mid [X]) = \frac{6}{10}\!\left(1\cdot\frac{2}{3}\right) + \frac{4}{10}\!\left(1\cdot\frac{3}{4}\right) = \frac{7}{10},$$
  $$C_{\mathrm{lit}}(\mathcal{S}_{2, 2}) \ge I_{\mathrm{lit}}(X; [X]) = \frac{16}{10} - \frac{7}{10} = \frac{9}{10} > \frac{1}{2} = \frac{K-1}{2}.$$

*(Even under a multiplicative ratio, $G_{\mathrm{std}}(X) / G_{\mathrm{std}}(X \mid [X]) = \frac{20}{13} > \frac{1}{2}$ and $G_{\mathrm{lit}}(X) / G_{\mathrm{lit}}(X \mid [X]) = \frac{16}{7} > \frac{1}{2}$.)*

### 2.4. Unbounded separation for every $K \ge 2$ ($\mathcal{S}_{K, m}$ as $m \to \infty$)

**Uniform prior.** On $\mathcal{S}_{K, m}$ with the uniform prior $u(x) = \frac{1}{Km}$, every conditional distribution $u(\cdot \mid c_r)$ is uniform on $m$ elements. Using $\sum_{i=1}^{t} i = \frac{t(t+1)}{2}$ and $\sum_{i=1}^{t-1} i = \frac{(t-1)t}{2}$:
- *Standard $G_{\mathrm{std}}$:* $G_{\mathrm{std}}(X) = \frac{Km + 1}{2}$ and $G_{\mathrm{std}}(X \mid [X]) = \frac{m + 1}{2}$, so
  $$C_{\mathrm{std}}(\mathcal{S}_{K, m}) \ge I_{\mathrm{std}}(X; [X]) = \frac{(K - 1)m}{2}.$$
- *Literal $G_{\mathrm{lit}}$:* $G_{\mathrm{lit}}(X) = \frac{Km - 1}{2}$ and $G_{\mathrm{lit}}(X \mid [X]) = \frac{m - 1}{2}$, so
  $$C_{\mathrm{lit}}(\mathcal{S}_{K, m}) \ge I_{\mathrm{lit}}(X; [X]) = \frac{(K - 1)m}{2}.$$

For every fixed $K \ge 2$ and every $m \ge 2$, $\frac{(K-1)m}{2} > \frac{K-1}{2}$, and $\frac{(K-1)m}{2} \to +\infty$ as $m \to \infty$.

**Strictly positive, strictly decreasing (tie-free) prior $p_\varepsilon$.** To rule out any tie-breaking objection, fix $K \ge 2$, $m \ge 2$, set $n = Km$, and for any $0 < \varepsilon < \frac{1}{K^2 m^2}$ define
$$p_\varepsilon(x) = \frac{1}{n} + \varepsilon(n + 1 - 2x) \qquad (x = 1, \dots, n).$$
Then:
- $\sum_{x=1}^{n} p_\varepsilon(x) = 1 + \varepsilon\bigl(n(n+1) - n(n+1)\bigr) = 1$;
- $p_\varepsilon(x) - p_\varepsilon(x + 1) = 2\varepsilon > 0$ for all $x < n$, so the global ordering $1, 2, \dots, n$ and the within-class ordering $r + K(j-1)$ ($j = 1, \dots, m$) for each class $c_r$ are both unique (zero ties);
- $p_\varepsilon(n) = \frac{1}{n} - \varepsilon(n - 1) > \frac{1}{n} - \frac{n-1}{n^2} = \frac{1}{n^2} > 0$, so $p_\varepsilon$ has full support.

By direct summation of $\sum_{i=1}^{t} i(t + 1 - 2i) = \frac{t(t+1)}{2}\bigl((t+1) - \frac{2(2t+1)}{3}\bigr) = -\frac{t(t^2 - 1)}{6}$:
$$G_{\mathrm{std}}(X) = \frac{n + 1}{2} - \varepsilon \frac{n(n^2 - 1)}{6}.$$
Within each class $c_r$, summing the linear term across $r = 1, \dots, K$ gives
$$\sum_{r=1}^{K}\bigl(Km + 1 - 2(r + K(j-1))\bigr) = K(Km + 1) - K(K + 1) - 2K^2(j - 1) = K^2(m + 1 - 2j),$$
so
$$G_{\mathrm{std}}(X \mid [X]) = \sum_{j=1}^{m} j\left(\frac{1}{m} + \varepsilon K^2(m + 1 - 2j)\right) = \frac{m + 1}{2} - \varepsilon K^2 \frac{m(m^2 - 1)}{6}.$$
Subtracting yields the exact closed form
$$I_{\mathrm{std}}(X; [X]) = \frac{(K - 1)m}{2} - \frac{\varepsilon Km}{6}\bigl(K^2 m^2 - 1 - Km^2 + K\bigr) = \frac{(K - 1)m}{2} - \varepsilon \frac{Km(K - 1)(Km^2 + 1)}{6}. \tag{2}$$
In particular, choosing the explicit rational parameter $\varepsilon = \frac{1}{2K^2 m^2}$ gives
$$I_{\mathrm{std}}(X; [X]) = \frac{(K - 1)m}{2} - \frac{(K - 1)(Km^2 + 1)}{12Km} = \frac{(K - 1)m}{2} - \frac{(K - 1)m}{12} - \frac{K - 1}{12Km} > \frac{(K - 1)m}{3} > \frac{K - 1}{2},$$
since $Km^2 > 1$ implies $\frac{1}{12Km} < \frac{m}{12}$, and $m \ge 2$ implies $\frac{(K-1)m}{3} \ge \frac{2(K-1)}{3} > \frac{K-1}{2}$. (For example, at $K=2, m=2, \varepsilon = \frac{1}{32}$, Eq. (2) gives $I_{\mathrm{std}} = \frac{13}{16} > \frac{1}{2}$; at $K=2, m=10, \varepsilon = \frac{1}{800}$, it gives $I_{\mathrm{std}} = \frac{333}{80} = 4.1625 > \frac{1}{2}$.)

For the literal formula $G_{\mathrm{lit}}$, subtracting the last term from each sum gives $G_{\mathrm{lit}}(X) = G_{\mathrm{std}}(X) - n\,p_\varepsilon(n)$ and $G_{\mathrm{lit}}(X \mid [X]) = G_{\mathrm{std}}(X \mid [X]) - m\sum_{r=1}^{K} p_\varepsilon(r + K(m-1))$, hence
$$I_{\mathrm{lit}}(X; [X]) - I_{\mathrm{std}}(X; [X]) = m \sum_{r=1}^{K}\bigl(p_\varepsilon(r + K(m-1)) - p_\varepsilon(Km)\bigr) > 0,$$
because $p_\varepsilon$ is strictly decreasing and $r + K(m-1) < Km$ for all $1 \le r \le K - 1$. Therefore, for every $K \ge 2$ and $m \ge 2$ at $\varepsilon = \frac{1}{2K^2 m^2}$,
$$C_{\mathrm{lit}}(\mathcal{S}_{K, m}) \ge I_{\mathrm{lit}}(X; [X]) > I_{\mathrm{std}}(X; [X]) > \frac{(K - 1)m}{3} > \frac{K - 1}{2},$$
and both diverge to $+\infty$ as $m \to \infty$. $\square$

### 2.5. General deterministic partition lower bound

For any deterministic mechanism $\mathcal{S}$ whose $K$ indistinguishability classes have sizes $m_1, \dots, m_K$ summing to $n = \sum_{j=1}^{K} m_j$, the uniform prior $u(x) = \frac{1}{n}$ satisfies:
- $G_{\mathrm{std}}(X) = \frac{n+1}{2}$ and $G_{\mathrm{std}}(X \mid [X]) = \sum_{j=1}^{K} \frac{m_j}{n} \frac{m_j + 1}{2} = \frac{\sum_{j=1}^K m_j^2}{2n} + \frac{1}{2}$,
- $G_{\mathrm{lit}}(X) = \frac{n-1}{2}$ and $G_{\mathrm{lit}}(X \mid [X]) = \sum_{j=1}^{K} \frac{m_j}{n} \frac{m_j - 1}{2} = \frac{\sum_{j=1}^K m_j^2}{2n} - \frac{1}{2}$,

so under **both** $G_{\mathrm{std}}$ and $G_{\mathrm{lit}}$,
$$C(\mathcal{S}) \ge I(X; [X]) = \frac{n^2 - \sum_{j=1}^{K} m_j^2}{2n}. \tag{3}$$
*(Formula (3) reproduces $I = \frac{K-1}{2}$ when $m_1 = \dots = m_K = 1$ ($n = K$), $I = \frac{2}{3}$ for $(2, 1)$, and $I = \frac{(K-1)m}{2}$ for $\mathcal{S}_{K, m}$.)*

---

## 3. Remarks and Primary-Source Diagnosis

1. **Non-concavity of $G_{\mathrm{lit}}$ (confirming Example 2.3's `n-1` is a typo):** On $|\mathcal{X}| = 2$, $G_{\mathrm{lit}}(p) = \max(p_1, p_2)$ is convex rather than concave: for $p = (1, 0)$ and $q = (0, 1)$, $\frac{1}{2}(G_{\mathrm{lit}}(p) + G_{\mathrm{lit}}(q)) = 1 > \frac{1}{2} = G_{\mathrm{lit}}(\frac{1}{2}, \frac{1}{2})$. An author-only comment in the arXiv v1 LaTeX source (absent from the VoR PDF) explicitly flags the `n-1` sum bound in Example 2.3 (VoR PDF p. 4). As noted in Section 1, our disproof applies to $G_{\mathrm{lit}}$ directly from Definition 2.8(3) without assuming concavity.
2. **Why the authors conjectured $C(\mathcal{S}) = \frac{K-1}{2}$:** The arXiv v1 LaTeX source (absent from the VoR PDF) contains a commented-out `\ifmai` attempted proof right after Theorem 5.6. It attempts mass-concentration moves, stalls at `\mik{Qui, non so come andare avanti.}`, and then erroneously equates unconstrained partial derivatives of $I(X; [X])$ to $0$ (ignoring the simplex constraint $\sum_x p(x) = 1$), concluding $i_l = l$ and hence at most one support element per class—which is the injective special case $m_1 = \dots = m_K = 1$ ($n = K$), where indeed $I(u) = \frac{K-1}{2}$.
3. **The paper's own database example (`Example 3.1`, Fig. 2, VoR PDF p. 8):** The medical database has $n = 10$ records forming $K = 8$ indistinguishability classes under `(ZIP, Age, Date)` — two classes of size $2$ (`{1, 2}` and `{4, 5}`) and six singleton classes (`{3}, {6}, {7}, {8}, {9}, {10}`). By Eq. (3), the uniform prior already achieves
   $$I_{\mathrm{std}} = I_{\mathrm{lit}} = \frac{10^2 - (2^2 + 2^2 + 6 \cdot 1^2)}{20} = \frac{86}{20} = \frac{43}{10} = 4.3 > 3.5 = \frac{8 - 1}{2}.$$
   The paper never noticed this because Example 5.7 (VoR PDF p. 17) computes only $U = H$ ($C = \log 8 = 3$) and $U = E$ ($C = \frac{7}{8} = 0.875$), omitting $U = G$.
4. **Multiplicative variant:** Even for the multiplicative ratio $G_{\mathrm{std}}(X) / G_{\mathrm{std}}(X \mid [X])$, uniform $\mathcal{S}_{K, m}$ achieves $\frac{Km + 1}{m + 1} > \frac{K - 1}{2}$ for all $K \ge 2, m \ge 1$ (since $2Km + 2 > Km + K - m - 1 \iff (K+1)m + 3 > K$), approaching $K$ as $m \to \infty$.
5. **Novelty disclosure:** An independent novelty check (`2027-01-01`) inspected `23/23` OpenAlex `xpac` citers, `11/11` OpenCitations v2 citers, all `7` 2026 arXiv/Zenodo citers directly, plus CrossRef, GitHub/Zenodo, and web searches, finding no prior disproof. *(Coverage note: the full PDF texts of `Boreale–Corradi`, *IJAR* 2016, and *The Science of Quantitative Information Flow*, Springer 2020, were not inspected.)*
