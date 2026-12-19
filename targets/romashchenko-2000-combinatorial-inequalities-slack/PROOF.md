# Exact Slack-Free Combinatorial Translation of All Linear Information Inequalities ($C = 1$)

**Target:** `targets/romashchenko-2000-combinatorial-inequalities-slack/`  
**Primary Sources:**
1. Andrei Romashchenko, Alexander Shen, and Nikolai Vereshchagin, *"Combinatorial Interpretation of Kolmogorov Complexity"*, *Proc. 15th Annual IEEE Conference on Computational Complexity (CCC 2000)*, pp. 131–137 (`DOI:10.1109/CCC.2000.856743`, `ECCC TR00-026`); journal version *Theoretical Computer Science* **271**(1–2):111–123 (2002) (`DOI:10.1016/S0304-3975(01)00034-2`) — **Theorem 3, equations (17)–(18)** and the open problem immediately following (18) (*CCC 2000* p. 5; *TCS 2002* p. 6).
2. Alexander Shen, Vladimir A. Uspensky, and Nikolai Vereshchagin, *Kolmogorov Complexity and Algorithmic Randomness*, AMS Mathematical Surveys and Monographs, vol. 220 (2017) — **Section 10.8, Theorem 213 and Problem 290** (pp. 331–332).
3. Andrei Romashchenko, Alexander Shen, and Marius Zimand, *"27 Open Problems in Kolmogorov Complexity"*, `arXiv:2203.15109v1` (2022) — **Section 2, Question 3** (`main.tex` lines 318–320).

---

## Summary of Result & Scope

**Answer: `YES` — with the optimal exact constant factor $C = 1$ (zero slack factor whatsoever).**

We prove that for **every** valid linear inequality for Kolmogorov complexity / Shannon entropy—whether **Shannon-type** or **non-Shannon** (such as the Zhang–Yeung, Makarychev–Makarychev–Romashchenko–Vereshchagin, or Matúš inequalities), with **conditional or unconditional** terms, and with **arbitrary positive real** coefficients—the combinatorial covering translation of Romashchenko–Shen–Vereshchagin (Theorem 3, eq. (18)) and Shen–Uspensky–Vereshchagin (§10.8, Theorem 213 & Problem 290) holds **without any $n^c$ or $(\log |A|)^d$ slack factor at all**, and in fact produces a **partition** $A = \bigsqcup_{(I, J) \in \mathcal{A}} U_{I, J}$ satisfying
$$n_{I \mid J}(U_{I, J}) \;\le\; \lfloor a_{I, J} \rfloor \;\le\; a_{I, J} \qquad \text{for every } (I, J) \in \mathcal{A},$$
for all finite sets $X_1, \dots, X_s$, every finite $A \subseteq X_1 \times \dots \times X_s$, and all positive reals $(a_{I, J})_{(I, J) \in \mathcal{A}}$ satisfying the projection product hypothesis.

The core proof of `(Shannon entropy inequality) => (exact C = 1 combinatorial partition)` is completely self-contained and takes less than one page: it applies **Brouwer's Fixed-Point Theorem** to an explicit smooth softmax operator $T : \Delta_\varepsilon(A) \to \Delta_\varepsilon(A)$ on a trimmed probability simplex, using only the single diagonal inequality $\mathbb{E}_{x \sim P}[\Phi(P, x)] \ge 0$ implied by the Shannon entropy inequality on $A$. We also include self-contained proofs of the reverse combinatorial-to-entropic implication `(iii) => (ii)` via type classes (establishing a purely combinatorial/entropic equivalence with no Kolmogorov-complexity detour) and of `(i) => (ii)`, as well as a short remark distinguishing **SUV §10.8 / RSV eq. (18)** (settled completely here with $C = 1$) from **SUV §10.9 Theorem 214** (where the *number of covering parts* must grow as $\Omega(\log |A| / \log C)$ even for $K(x) + K(y \mid x) \le K(x, y)$).

**Explicit non-claims:**
- We do **not** claim Question 2 of `arXiv:2203.15109` (whether all linear inequalities, or non-Shannon inequalities, hold up to $O(1)$ additive error for prefix Kolmogorov complexity $KP$), which is a separate problem.
- Note that `arXiv:2203.15109` §2 Q3 informally describes the slack in `[RSV 2000/2002, SUV]` as *"polynomial in the cardinalities"*, whereas the cited statements themselves carry a factor $n^c$ for $A \subseteq (\mathbb{B}^n)^s$ (`RSV` eq. (18)) or $(\log |A|)^d$ (`SUV` §10.8 Theorem 213), corresponding to $O(\log n)$ additive terms in complexity. Because our theorem eliminates the slack completely down to the exact constant $C = 1$ (independent of both $|A|$ and $n$), it resolves Q3 under every reading.

---

## 1. Notation and Main Theorem

Fix an integer $s \ge 1$ and finite sets $X_1, \dots, X_s$. For any subset $I \subseteq \{1, \dots, s\}$ and any tuple $x = (x_1, \dots, x_s) \in X_1 \times \dots \times X_s$, write $x_I := (x_i)_{i \in I}$ (with $x_\emptyset$ the unique empty tuple). For a finite subset $A \subseteq X_1 \times \dots \times X_s$, write $\pi_I(A) := \{x_I : x \in A\}$ and $n_I(A) := |\pi_I(A)|$. For disjoint subsets $I, J \subseteq \{1, \dots, s\}$, define the **maximal fiber projection size** (RSV 2000/2002, §2) by
$$n_{I \mid J}(A) \;:=\; \begin{cases} 0 & \text{if } A = \emptyset, \\ \max\limits_{y \in \pi_J(A)} \bigl|\{z \in \pi_I(A) : \exists x \in A \text{ with } x_I = z \text{ and } x_J = y\}\bigr| & \text{if } A \neq \emptyset. \end{cases}$$
When $J = \emptyset$, $\pi_\emptyset(A)$ has one element (if $A \neq \emptyset$) and $n_{I \mid \emptyset}(A) = n_I(A)$. Note that $n_{I \mid J}(A) \ge 1$ whenever $A \neq \emptyset$, and $n_{I \mid J}(U) \le n_{I \mid J}(V)$ whenever $U \subseteq V$.

Let $\mathcal{A}, \mathcal{B}$ be disjoint finite sets of pairs $(I, J)$ of disjoint subsets of $\{1, \dots, s\}$, with $\mathcal{A} \neq \emptyset$. Let $\alpha_{I, J} > 0$ for all $(I, J) \in \mathcal{A}$ and $\beta_{I, J} > 0$ for all $(I, J) \in \mathcal{B}$ be arbitrary positive real numbers. For binary strings $x_1, \dots, x_s$, let $K(x_I \mid x_J)$ denote plain (or prefix) Kolmogorov complexity (all logarithms $\log$ are base $2$; natural logarithms are written $\ln$). By convention, an empty product ($\mathcal{B} = \emptyset$) equals $1$ and an empty sum equals $0$.

### Theorem 1 (Exact Slack-Free Combinatorial Equivalence)

The following three statements are equivalent:

1. **(Kolmogorov complexity inequality, RSV eq. (17)).** There exists a constant $C_0 > 0$ such that for all binary strings $x_1, \dots, x_s$,
   $$\sum_{(I, J) \in \mathcal{A}} \alpha_{I, J}\, K(x_I \mid x_J) \;\le\; \sum_{(I, J) \in \mathcal{B}} \beta_{I, J}\, K(x_I \mid x_J) \;+\; C_0 \log\!\bigl(2 + K(x_1) + \dots + K(x_s)\bigr). \tag{1}$$

2. **(Shannon entropy inequality).** For every finite-support joint random variable $(X_1, \dots, X_s)$,
   $$\sum_{(I, J) \in \mathcal{A}} \alpha_{I, J}\, H(X_I \mid X_J) \;\le\; \sum_{(I, J) \in \mathcal{B}} \beta_{I, J}\, H(X_I \mid X_J). \tag{2}$$

3. **(Exact slack-free combinatorial partition, RSV eq. (18) with $C = 1$).** For all finite sets $X_1, \dots, X_s$, every finite subset $A \subseteq X_1 \times \dots \times X_s$, and all positive real numbers $(a_{I, J})_{(I, J) \in \mathcal{A}}$ satisfying
   $$\prod_{(I, J) \in \mathcal{B}} \bigl[n_{I \mid J}(A)\bigr]^{\beta_{I, J}} \;\le\; \prod_{(I, J) \in \mathcal{A}} a_{I, J}^{\alpha_{I, J}}, \tag{3}$$
   there exists a partition $A = \bigsqcup_{(I, J) \in \mathcal{A}} U_{I, J}$ (in particular, a covering $A = \bigcup_{(I, J) \in \mathcal{A}} U_{I, J}$) such that
   $$n_{I \mid J}(U_{I, J}) \;\le\; \lfloor a_{I, J} \rfloor \;\le\; a_{I, J} \qquad \text{for every } (I, J) \in \mathcal{A}. \tag{4}$$

In particular, specializing (3)–(4) to $X_1 = \dots = X_s = \mathbb{B}^n$ and positive integers $a_{I, J}$ removes the $n^c$ factor from Romashchenko–Shen–Vereshchagin (2000/2002) Theorem 3 eq. (18) completely, and specializing to $J = \emptyset$ for all $(I, J) \in \mathcal{A} \cup \mathcal{B}$ removes the $(\log |A|)^d$ factor from Shen–Uspensky–Vereshchagin (2017) §10.8 Theorem 213 completely.

---

## 2. Proof of `(2) => (3)` via Brouwer's Fixed-Point Theorem

If $A = \emptyset$, take $U_{I, J} = \emptyset$ for all $(I, J) \in \mathcal{A}$; then $n_{I \mid J}(\emptyset) = 0 \le \lfloor a_{I, J} \rfloor$. Assume henceforth that $N := |A| \ge 1$. Then $n_{I \mid J}(A) \ge 1$ for every $(I, J) \in \mathcal{B}$.

For any $\varepsilon \in (0, 1)$, define the trimmed probability simplex
$$\Delta_\varepsilon(A) \;:=\; \left\{ P \in \mathbb{R}^A \;:\; P(x) \ge \frac{\varepsilon}{N} \text{ for all } x \in A,\;\; \sum_{x \in A} P(x) = 1 \right\}.$$
Let $U_A \in \mathbb{R}^A$ be the uniform distribution $U_A(x) = 1/N$, and let $\Delta(A) := \{Q \in \mathbb{R}_{\ge 0}^A : \sum_{x \in A} Q(x) = 1\}$ be the standard $(N - 1)$-simplex. The affine bijection $Q \mapsto (1 - \varepsilon) Q + \varepsilon U_A$ is a homeomorphism from $\Delta(A)$ onto $\Delta_\varepsilon(A)$, so $\Delta_\varepsilon(A)$ is a non-empty compact convex set homeomorphic to the closed $(N - 1)$-dimensional Euclidean ball.

For any $P \in \Delta_\varepsilon(A)$ and disjoint subsets $I, J \subseteq \{1, \dots, s\}$, define the marginals and conditional probabilities:
$$P_J(y) := \sum_{\substack{x' \in A \\ x'_J = y}} P(x') \;\; (y \in \pi_J(A)), \qquad P_{I, J}(z, y) := \sum_{\substack{x' \in A \\ x'_I = z,\, x'_J = y}} P(x') \;\; ((z, y) \in \pi_{I \cup J}(A)),$$
$$P(x_I \mid x_J) := \frac{P_{I, J}(x_I, x_J)}{P_J(x_J)} \qquad (x \in A).$$
(When $J = \emptyset$, $P_\emptyset(x_\emptyset) = 1$ and $P(x_I \mid x_\emptyset) = P_I(x_I)$.) Because $P(x) \ge \varepsilon / N > 0$ for every $x \in A$, we have
$$\frac{\varepsilon}{N} \;\le\; P_{I, J}(x_I, x_J) \;\le\; P_J(x_J) \;\le\; 1, \qquad \text{hence} \qquad \frac{\varepsilon}{N} \;\le\; P(x_I \mid x_J) \;\le\; 1.$$
Using natural logarithms $\ln$, define $\Phi : \Delta_\varepsilon(A) \times A \to \mathbb{R}$ by
$$\Phi(P, x) \;:=\; \sum_{(I, J) \in \mathcal{A}} \alpha_{I, J}\, \ln\!\bigl(a_{I, J}\, P(x_I \mid x_J)\bigr).$$
Since every $P(x_I \mid x_J)$ is a continuous function on $\Delta_\varepsilon(A)$ bounded away from $0$, the map $P \mapsto \Phi(P, x)$ is continuous on $\Delta_\varepsilon(A)$ for every $x \in A$.

### Lemma 2.1 (Uniform Upper Bound and Diagonal Non-Negativity)

Let $M_0 := \sum_{(I, J) \in \mathcal{A}} \alpha_{I, J} \ln a_{I, J}$. Assuming (2) and (3), we have $M_0 \ge 0$, and for every $P \in \Delta_\varepsilon(A)$:
1. $\Phi(P, x) \le M_0$ for all $x \in A$;
2. $\mathbb{E}_{x \sim P}[\Phi(P, x)] = \sum_{x \in A} P(x) \Phi(P, x) \ge 0$.

*Proof.* Taking natural logarithms of (3) and using $n_{I \mid J}(A) \ge 1$ gives
$$M_0 \;=\; \sum_{(I, J) \in \mathcal{A}} \alpha_{I, J} \ln a_{I, J} \;\ge\; \sum_{(I, J) \in \mathcal{B}} \beta_{I, J} \ln n_{I \mid J}(A) \;\ge\; 0.$$
For (1), since $P(x_I \mid x_J) \le 1$ and $\alpha_{I, J} > 0$, each term satisfies $\alpha_{I, J} \ln(a_{I, J} P(x_I \mid x_J)) \le \alpha_{I, J} \ln a_{I, J}$, so $\Phi(P, x) \le M_0$.

For (2), let $(X_1, \dots, X_s) \sim P$, and let $H^{\mathrm{nat}}_P := (\ln 2) H_P$ denote Shannon entropy in nats. For every pair of disjoint subsets $(I, J)$:
$$\sum_{x \in A} P(x) \ln \frac{1}{P(x_I \mid x_J)} \;=\; \sum_{(z, y) \in \pi_{I \cup J}(A)} \left(\sum_{\substack{x \in A \\ x_I = z,\, x_J = y}} P(x)\right) \ln \frac{P_J(y)}{P_{I, J}(z, y)} \;=\; H^{\mathrm{nat}}_P(X_I \mid X_J).$$
Furthermore, for every $(I, J) \in \mathcal{B}$ and every $y \in \pi_J(A)$, let $F_y := \{z \in \pi_I(A) : \exists x \in A \text{ with } x_I = z \text{ and } x_J = y\}$. We have $|F_y| \le n_{I \mid J}(A)$ and $\sum_{z \in F_y} P(X_I = z \mid X_J = y) = 1$. By concavity of $\ln$ (Jensen's inequality):
$$H^{\mathrm{nat}}_P(X_I \mid X_J = y) \;=\; \sum_{z \in F_y} P(z \mid y) \ln \frac{1}{P(z \mid y)} \;\le\; \ln\!\left(\sum_{z \in F_y} P(z \mid y) \cdot \frac{1}{P(z \mid y)}\right) \;=\; \ln |F_y| \;\le\; \ln n_{I \mid J}(A).$$
Averaging over $y \sim P_J$ gives $H^{\mathrm{nat}}_P(X_I \mid X_J) \le \ln n_{I \mid J}(A)$ for every $(I, J) \in \mathcal{B}$. Multiplying (2) by $\ln 2 > 0$ and combining with (3):
$$\sum_{(I, J) \in \mathcal{A}} \alpha_{I, J}\, H^{\mathrm{nat}}_P(X_I \mid X_J) \;\le\; \sum_{(I, J) \in \mathcal{B}} \beta_{I, J}\, H^{\mathrm{nat}}_P(X_I \mid X_J) \;\le\; \sum_{(I, J) \in \mathcal{B}} \beta_{I, J} \ln n_{I \mid J}(A) \;\le\; M_0.$$
Hence
$$\sum_{x \in A} P(x)\, \Phi(P, x) \;=\; M_0 - \sum_{(I, J) \in \mathcal{A}} \alpha_{I, J}\, H^{\mathrm{nat}}_P(X_I \mid X_J) \;\ge\; 0. \qquad \square$$

### Lemma 2.2 (Elementary Softmax-Minimum Inequality)

For any integer $N \ge 1$, any real $\beta > 0$, and any real numbers $(\phi_1, \dots, \phi_N) \in \mathbb{R}^N$ with $m := \min_{1 \le i \le N} \phi_i$,
$$\frac{\sum_{i = 1}^N \phi_i\, e^{-\beta \phi_i}}{\sum_{i = 1}^N e^{-\beta \phi_i}} \;\le\; m + \frac{N - 1}{e \beta}.$$

*Proof.* Set $\Delta_i := \phi_i - m \ge 0$, and pick $i_0$ with $\Delta_{i_0} = 0$. Canceling $e^{-\beta m} > 0$ from numerator and denominator gives
$$\frac{\sum_{i = 1}^N \phi_i\, e^{-\beta \phi_i}}{\sum_{i = 1}^N e^{-\beta \phi_i}} \;=\; m + \frac{\sum_{i = 1}^N \Delta_i\, e^{-\beta \Delta_i}}{\sum_{i = 1}^N e^{-\beta \Delta_i}}.$$
The denominator satisfies $\sum_{i = 1}^N e^{-\beta \Delta_i} \ge e^{-\beta \Delta_{i_0}} = 1$. For every $u \ge 0$, the standard inequality $e^{t - 1} \ge t$ applied at $t = \beta u$ gives $e^{\beta u} \ge e \beta u$, hence $u e^{-\beta u} \le \frac{1}{e \beta}$. Since $\Delta_{i_0} e^{-\beta \Delta_{i_0}} = 0$ and the remaining $N - 1$ terms are each at most $\frac{1}{e \beta}$, the fraction is at most $\frac{N - 1}{e \beta}$. $\square$

### Proof of `(2) => (3)`

Let $S_\alpha := \sum_{(I, J) \in \mathcal{A}} \alpha_{I, J} > 0$. Because $\lfloor a_{I, J} \rfloor + 1 > a_{I, J} > 0$ for every $(I, J) \in \mathcal{A}$, the quantity
$$\delta \;:=\; \frac{S_\alpha}{2} \min_{(I, J) \in \mathcal{A}} \ln\!\left(\frac{\lfloor a_{I, J} \rfloor + 1}{a_{I, J}}\right)$$
is strictly positive and satisfies
$$a_{I, J}\, e^{\delta / S_\alpha} \;<\; \lfloor a_{I, J} \rfloor + 1 \qquad \text{for every } (I, J) \in \mathcal{A}. \tag{5}$$
Set the explicit constants
$$\varepsilon \;:=\; \frac{\delta}{2(M_0 + \delta)} \;\in\; \left(0, \frac{1}{2}\right], \qquad \beta \;:=\; \frac{2 N}{\delta} \;>\; 0.$$
Because $M_0 \ge 0$ (Lemma 2.1), these satisfy
$$\frac{\varepsilon}{1 - \varepsilon}\, M_0 \;=\; \frac{\delta M_0}{2 M_0 + \delta} \;\le\; \frac{\delta}{2}, \qquad \text{and} \qquad \frac{N - 1}{e \beta} \;<\; \frac{N}{e \beta} \;=\; \frac{\delta}{2 e} \;<\; \frac{\delta}{2}. \tag{6}$$

Define the map $T : \Delta_\varepsilon(A) \to \Delta_\varepsilon(A)$ by
$$T(P)(x) \;:=\; \frac{\varepsilon}{N} \;+\; (1 - \varepsilon)\,\frac{\exp\bigl(-\beta\, \Phi(P, x)\bigr)}{\sum_{x' \in A} \exp\bigl(-\beta\, \Phi(P, x')\bigr)} \qquad (x \in A).$$
For every $P \in \Delta_\varepsilon(A)$, clearly $T(P)(x) \ge \varepsilon / N$ for all $x \in A$ and $\sum_{x \in A} T(P)(x) = \varepsilon + (1 - \varepsilon) = 1$, so $T(P) \in \Delta_\varepsilon(A)$. Because $P \mapsto \Phi(P, x)$ is continuous on $\Delta_\varepsilon(A)$ and the denominator is strictly positive, $T$ is continuous on $\Delta_\varepsilon(A)$. Since $\Delta_\varepsilon(A)$ is homeomorphic to the closed $(N - 1)$-simplex, **Brouwer's Fixed-Point Theorem** yields a distribution $P^* \in \Delta_\varepsilon(A)$ such that $T(P^*) = P^*$.

Let $m := \min_{x \in A} \Phi(P^*, x)$. Using Lemma 2.1 (both parts), $P^* = T(P^*)$, Lemma 2.2, and (6):
$$0 \;\le\; \sum_{x \in A} P^*(x)\, \Phi(P^*, x) \;=\; \frac{\varepsilon}{N} \sum_{x \in A} \Phi(P^*, x) \;+\; (1 - \varepsilon)\,\frac{\sum_{x \in A} \Phi(P^*, x)\, e^{-\beta \Phi(P^*, x)}}{\sum_{x \in A} e^{-\beta \Phi(P^*, x)}}$$
$$\le\; \varepsilon M_0 \;+\; (1 - \varepsilon)\!\left(m + \frac{N - 1}{e \beta}\right).$$
Dividing by $1 - \varepsilon > 0$ and applying (6) gives
$$m \;\ge\; -\frac{\varepsilon}{1 - \varepsilon}\, M_0 \;-\; \frac{N - 1}{e \beta} \;\ge\; -\frac{\delta}{2} - \frac{\delta}{2} \;=\; -\delta.$$
Hence, for **every** $x \in A$,
$$\sum_{(I, J) \in \mathcal{A}} \alpha_{I, J}\, \ln\!\bigl(a_{I, J}\, P^*(x_I \mid x_J)\bigr) \;=\; \Phi(P^*, x) \;\ge\; -\delta. \tag{7}$$

Now define, for each $(I, J) \in \mathcal{A}$,
$$V_{I, J} \;:=\; \left\{ x \in A \;:\; a_{I, J}\, P^*(x_I \mid x_J) \;\ge\; e^{-\delta / S_\alpha} \right\}.$$
We verify that $\{V_{I, J}\}_{(I, J) \in \mathcal{A}}$ is an exact $C = 1$ covering of $A$:
- **Covering:** Fix any $x \in A$. If $a_{I, J} P^*(x_I \mid x_J) < e^{-\delta / S_\alpha}$ held for all $(I, J) \in \mathcal{A}$, then multiplying $\ln(a_{I, J} P^*(x_I \mid x_J)) < -\delta / S_\alpha$ by $\alpha_{I, J} > 0$ and summing over $(I, J) \in \mathcal{A}$ would yield $\Phi(P^*, x) < -\frac{\delta}{S_\alpha} \sum_{\mathcal{A}} \alpha_{I, J} = -\delta$, contradicting (7). Thus $A = \bigcup_{(I, J) \in \mathcal{A}} V_{I, J}$.
- **Fiber bound:** Fix $(I, J) \in \mathcal{A}$. If $V_{I, J} = \emptyset$, then $n_{I \mid J}(V_{I, J}) = 0 \le \lfloor a_{I, J} \rfloor$. Otherwise, fix any $y \in \pi_J(V_{I, J})$, and let $Z_y := \{z \in \pi_I(V_{I, J}) : \exists x \in V_{I, J} \text{ with } x_I = z \text{ and } x_J = y\}$. For every $z \in Z_y$, choosing $x \in V_{I, J}$ with $(x_I, x_J) = (z, y)$ gives $P^*(X_I = z \mid X_J = y) = P^*(x_I \mid x_J) \ge e^{-\delta / S_\alpha} / a_{I, J}$. Since $P^*_J(y) \ge \varepsilon / N > 0$, summing over $z \in Z_y$ yields
  $$1 \;=\; \sum_{z \in \pi_I(A)} P^*(X_I = z \mid X_J = y) \;\ge\; \sum_{z \in Z_y} P^*(X_I = z \mid X_J = y) \;\ge\; |Z_y|\, \frac{e^{-\delta / S_\alpha}}{a_{I, J}}.$$
  Combining with (5) gives
  $$|Z_y| \;\le\; a_{I, J}\, e^{\delta / S_\alpha} \;<\; \lfloor a_{I, J} \rfloor + 1.$$
  Because $|Z_y|$ is a non-negative integer, $|Z_y| \le \lfloor a_{I, J} \rfloor \le a_{I, J}$. Taking the maximum over $y \in \pi_J(V_{I, J})$ yields $n_{I \mid J}(V_{I, J}) \le \lfloor a_{I, J} \rfloor \le a_{I, J}$.
- **Partition refinement:** Order $\mathcal{A}$ arbitrarily and assign each $x \in A$ to the first $(I, J) \in \mathcal{A}$ with $x \in V_{I, J}$, producing pairwise-disjoint subsets $U_{I, J} \subseteq V_{I, J}$ with $A = \bigsqcup_{(I, J) \in \mathcal{A}} U_{I, J}$ and $n_{I \mid J}(U_{I, J}) \le n_{I \mid J}(V_{I, J}) \le \lfloor a_{I, J} \rfloor \le a_{I, J}$. $\blacksquare$

> **Remark 2.3 (Why Brouwer vs. Minimax, and Rationality of $T$).**
> When $J = \emptyset$ for every $(I, J) \in \mathcal{A}$ (the unconditional setting of SUV §10.8 Theorem 213), the map $P \mapsto \Phi(P, x) = \sum_I \alpha_I \ln(a_I P_I(x_I))$ is **concave** in $P$, so Sion's Minimax Theorem already yields $\max_{P \in \Delta(A)} \min_{Q \in \Delta(A)} \sum_x Q(x) \Phi(P, x) = \min_Q \max_P \ge \min_Q \sum_x Q(x) \Phi(Q, x) \ge 0$. For **conditional** terms ($J \neq \emptyset$), however, $\ln(P_{I, J}(x_I, x_J) / P_J(x_J))$ is a difference of two concave functions and is **not** concave in $P$, so Sion's Minimax Theorem does not apply. Brouwer's Fixed-Point Theorem requires only continuity of $\Phi(\cdot, x)$ on $\Delta_\varepsilon(A)$ (equivalently, Ky Fan's 1972 minimax inequality) and therefore handles arbitrary conditional and non-Shannon inequalities uniformly. Moreover, when $\alpha_{I, J} \in \mathbb{Z}_{>0}$ and $\beta \in \mathbb{Z}_{>0}$, writing $R(P, x) := \prod_{(I, J) \in \mathcal{A}} (a_{I, J} P(x_I \mid x_J))^{\alpha_{I, J}}$ turns $e^{-\beta \Phi(P, x)} = R(P, x)^{-\beta}$ into a purely rational function of $P$, enabling exact zero-float rational certification in `verify.py`.

---

## 3. Completing the Full Equivalence Loop: `(1) => (2)` and `(3) => (2)` and `(3) => (1)`

For completeness, we verify all remaining implications of Theorem 1:

### Proof of `(3) => (2)` (Direct Type-Class Proof, No Kolmogorov Complexity)

Suppose for contradiction that (2) fails for some finite-support distribution on $A_0 \subseteq X_1 \times \dots \times X_s$. By continuity of Shannon entropy $P \mapsto H_P(X_I \mid X_J)$ on the probability simplex $\Delta(A_0)$ and density of rational distributions in $\Delta(A_0)$, there exists a rational distribution $P \in \Delta(A_0) \cap \mathbb{Q}_{>0}^{A_0}$ and $\eta > 0$ such that
$$\sum_{(I, J) \in \mathcal{A}} \alpha_{I, J}\, H_P(X_I \mid X_J) \;>\; \sum_{(I, J) \in \mathcal{B}} \beta_{I, J}\, H_P(X_I \mid X_J) + \eta.$$
Let $D \ge 1$ be a common denominator of $\{P(x) : x \in A_0\}$, and for any integer $k \ge 1$ set $M := k D$. Define the **type class** $A_M \subseteq A_0^M$ to be the set of all $M$-tuples $\mathbf{y} = (y^{(1)}, \dots, y^{(M)}) \in A_0^M$ in which each $x \in A_0$ occurs exactly $M P(x)$ times. Identify $A_0^M \subseteq X_1^M \times \dots \times X_s^M$.

We recall two elementary, exact multinomial bounds (no Stirling approximation needed): for any nonnegative integers $m_1 + \dots + m_r = n$ with $p_i = m_i / n$,
$$(n + 1)^{-r}\, 2^{n H(p_1, \dots, p_r)} \;\le\; \binom{n}{m_1, \dots, m_r} \;\le\; 2^{n H(p_1, \dots, p_r)}. \tag{8}$$
Indeed, the upper bound follows from $\binom{n}{m_1, \dots, m_r} \prod_{i} p_i^{m_i} \le (\sum_i p_i)^n = 1$, and the lower bound follows because the multinomial probability $\binom{n}{m'_1, \dots, m'_r} \prod_i p_i^{m'_i}$ under $p^{\otimes n}$ is globally maximized at $m' = m$ (for any $m' \neq m$ with $\sum_i m'_i = n$, picking $i, j$ with $m'_i > m_i$ and $m'_j < m_j$ and moving $1$ unit from $m'_i$ to $m'_j$ multiplies the probability by $\frac{m'_i}{m'_j + 1}\frac{p_j}{p_i} = \frac{m'_i}{m_i}\frac{m_j}{m'_j + 1} > 1$) and there are at most $(n + 1)^r$ distinct compositions summing to $n$, so the maximum is at least $(n + 1)^{-r}$.

Now observe the exact symmetry of $A_M$ under coordinate permutations $\mathcal{S}_M$:
1. For any disjoint $I, J \subseteq \{1, \dots, s\}$, every $y_J \in \pi_J(A_M)$ contains each $v \in \pi_J(A_0)$ exactly $M P_J(v)$ times, so every $J$-fiber of $\pi_{I \cup J}(A_M)$ has the **exact same** cardinality:
   $$n_{I \mid J}(A_M) \;=\; \frac{|\pi_{I \cup J}(A_M)|}{|\pi_J(A_M)|} \;=\; \prod_{v \in \pi_J(A_0)} \binom{M P_J(v)}{\{M P_{I, J}(z, v)\}_{z}}.$$
   By (8) applied to each factor $v \in \pi_J(A_0)$,
   $$M H_P(X_I \mid X_J) - |A_0| \log(M + 1) \;\le\; \log n_{I \mid J}(A_M) \;\le\; M H_P(X_I \mid X_J). \tag{9}$$
2. Similarly, every $(z, y_J) \in \pi_{I \cup J}(A_M)$ extends to the **exact same** number $|A_M| / |\pi_{I \cup J}(A_M)|$ of elements of $A_M$. Therefore, for **any** subset $U \subseteq A_M$ and any $(I, J)$:
   $$|U| \;\le\; \sum_{y_J \in \pi_J(A_M)} n_{I \mid J}(U) \cdot \frac{|A_M|}{|\pi_{I \cup J}(A_M)|} \;=\; |\pi_J(A_M)| \cdot \frac{n_{I \mid J}(U)}{|\pi_{I \cup J}(A_M)|} \cdot |A_M| \;=\; \frac{n_{I \mid J}(U)}{n_{I \mid J}(A_M)}\, |A_M|. \tag{10}$$

Set $S_\alpha := \sum_{\mathcal{A}} \alpha_{I, J} > 0$, and for each $(I, J) \in \mathcal{A}$ choose the positive real number $a_{I, J} := n_{I \mid J}(A_M) \cdot 2^{-M \eta / (2 S_\alpha)}$. By (9),
$$\sum_{(I, J) \in \mathcal{A}} \alpha_{I, J} \log a_{I, J} - \sum_{(I, J) \in \mathcal{B}} \beta_{I, J} \log n_{I \mid J}(A_M) \;\ge\; M \cdot \frac{\eta}{2} - S_\alpha |A_0| \log(M + 1).$$
For $M$ sufficiently large (so that $M \eta / 2 \ge S_\alpha |A_0| \log(M + 1)$ and $2^{M \eta / (2 S_\alpha)} > |\mathcal{A}|$), the hypothesis (3) holds for $(A_M, (a_{I, J}))$. Applying (3) yields sets $U_{I, J}$ covering $A_M$ with $n_{I \mid J}(U_{I, J}) \le a_{I, J}$, and (10) yields
$$|A_M| \;\le\; \sum_{(I, J) \in \mathcal{A}} |U_{I, J}| \;\le\; \sum_{(I, J) \in \mathcal{A}} \frac{a_{I, J}}{n_{I \mid J}(A_M)}\, |A_M| \;=\; |\mathcal{A}| \cdot 2^{-M \eta / (2 S_\alpha)}\, |A_M| \;<\; |A_M|,$$
a contradiction. (If (3) is restricted to integer $a_{I, J}$, enlarge any singleton alphabet $X_i$ by adding a dummy element so $|X_i| \ge 2$ for all $i$, and mix $P$ with tiny uniform weight on $X_1 \times \dots \times X_s$ while preserving the violation $\eta > 0$; then every $(I, J) \in \mathcal{A}$ with $I \neq \emptyset$ satisfies $H_P(X_I \mid X_J) > 0$, so $n_{I \mid J}(A_M)$ grows exponentially in $M$, and setting integer $a_{I, J} := \lceil n_{I \mid J}(A_M) 2^{-M \eta / (2 S_\alpha)} \rceil$ yields $a_{I, J} / n_{I \mid J}(A_M) \to 0$ as $M \to \infty$; any trivial term with $I = \emptyset$ has $H_P(X_\emptyset \mid X_J) = 0$ and can be omitted from $\mathcal{A}$ without affecting (1) or (2).) $\square$

### Proof of `(1) => (2)` and `(3) => (1)`

- **`(1) => (2)`:** Let $P \in \Delta(A_0) \cap \mathbb{Q}_{>0}^{A_0}$ be any rational distribution on a finite set $A_0 \subseteq (\{0, 1\}^b)^s$, and let $A_M = T_M(P)$ ($M = k D$) be its type class as above. For every $\mathbf{y} \in A_M$ and every disjoint $(I, J)$, specifying the fixed constants $(A_0, P)$, the integer $M$ ($O(\log M)$ bits), and the index of $\mathbf{y}_I$ among the $n_{I \mid J}(A_M)$ strings compatible with $\mathbf{y}_J$ gives, via (9),
  $$K(\mathbf{y}_I \mid \mathbf{y}_J) \;\le\; \log n_{I \mid J}(A_M) + O(\log M) \;\le\; M H_P(X_I \mid X_J) + O(\log M). \tag{11}$$
  Pick $\mathbf{y}^* \in A_M$ maximizing $K(\mathbf{y}^*)$, so $K(\mathbf{y}^*) \ge \log |A_M| \ge M H_P(X_1, \dots, X_s) - |A_0| \log(M + 1)$ by (8). For any disjoint $I, J \subseteq \{1, \dots, s\}$, let $R := \{1, \dots, s\} \setminus (I \cup J)$. Describing $\mathbf{y}^*$ via $\mathbf{y}^*_J$, a shortest program for $\mathbf{y}^*_I$ from $\mathbf{y}^*_J$, and a shortest program for $\mathbf{y}^*_R$ from $\mathbf{y}^*_{I \cup J}$ (with self-delimiting lengths, $O(\log M)$ overhead) gives
  $$K(\mathbf{y}^*) \;\le\; K(\mathbf{y}^*_J) + K(\mathbf{y}^*_I \mid \mathbf{y}^*_J) + K(\mathbf{y}^*_R \mid \mathbf{y}^*_{I \cup J}) + O(\log M).$$
  Applying (11) to $K(\mathbf{y}^*_J)$ and $K(\mathbf{y}^*_R \mid \mathbf{y}^*_{I \cup J})$ and using the Shannon chain rule $H_P(X_1, \dots, X_s) = H_P(X_J) + H_P(X_I \mid X_J) + H_P(X_R \mid X_{I \cup J})$ yields
  $$K(\mathbf{y}^*_I \mid \mathbf{y}^*_J) \;\ge\; M H_P(X_I \mid X_J) - O(\log M) \qquad \forall (I, J). \tag{12}$$
  Substituting (11) and (12) into (1) (where $K(\mathbf{y}^*_1) + \dots + K(\mathbf{y}^*_s) = O(M)$), dividing by $M$, and letting $M \to \infty$ gives (2) for every rational $P$, and hence for every finite-support distribution $P$ by continuity of Shannon entropy.
- **`(3) => (1)`:** Statement (3) is strictly stronger than RSV (2000/2002) eq. (18) (it gives $c = 0$ in $n^c$), which implies (1) by Theorem 3 of Romashchenko–Shen–Vereshchagin (2000/2002) (and equally by Hammer–Romashchenko–Shen–Vereshchagin, *JCSS* 60:442–464, 2000, since we just proved `(3) => (2)`). $\square$

---

## 4. Contrast with SUV §10.9 Theorem 214 (Why Multi-Part Almost-Uniform Covers Need $\Omega(\log |A|)$ Parts)

In Shen–Uspensky–Vereshchagin (2017) §10.9 (Theorem 214, p. 333), an *alternative* combinatorial translation is given: covering $A$ by $(\log |A|)^d$ parts $W_1, \dots, W_K$ such that **each** part $W_t$ individually satisfies the projection inequality $\prod_I n_I(W_t)^{\lambda_I} \le (\log |A|)^d$. As already noted in SUV §10.9 (pp. 334–336), the RHS factor per part can be reduced to a constant $C$ depending only on $s$, **but the number of parts $K$ cannot be made constant**, even for the elementary 2-variable chain-rule inequality $K(x) + K(y \mid x) \le K(x, y)$:

### Proposition 4.1 (Logarithmic Lower Bound on the Number of Parts in SUV §10.9)

Fix any real $C \ge 1$ and integer $L \ge 1$. Set $q := 4 \lceil C \rceil + 2 \ge 6$ and $B := q^2 \ge 36$. Let $A_L \subseteq X \times Y$ be the disjoint union $A_L = \bigsqcup_{r = 0}^{L - 1} E_r$, where level $E_r$ consists of $B^{L - 1 - r}$ vertex-disjoint stars of $X$-degree $B^r$ (so $|E_r| = B^{L - 1}$ and $|A_L| = L \cdot B^{L - 1}$). Then **every** covering $A_L = \bigcup_{t = 1}^K W_t$ in which every non-empty part $W_t$ satisfies $n_X(W_t)\, n_{Y \mid X}(W_t) \le C\, |W_t|$ must satisfy
$$K \;\ge\; \frac{3}{5}\, L \;=\; \Omega\!\left(\frac{\log |A_L|}{\log(C + 2)}\right).$$

*Proof.* Fix any non-empty part $W \subseteq A_L$ satisfying $n_X(W)\, n_{Y \mid X}(W) \le C |W|$, and let $d := n_{Y \mid X}(W) \in [1, B^{L - 1}]$. Because the intervals $[B^r / q, B^r q)$ for $r = 0, 1, \dots, L - 1$ partition $[1/q, B^{L - 1} q) \supseteq [1, B^{L - 1}]$, there is a unique $r^* \in \{0, \dots, L - 1\}$ with $B^{r^*} / q \le d < B^{r^*} q$.
1. **High levels ($r > r^*$):** Every $x \in \pi_X(E_r)$ contributes at most $d$ pairs to $W$, and $|\pi_X(E_r)| = B^{L - 1 - r}$, so
   $$\sum_{r = r^* + 1}^{L - 1} |W \cap E_r| \;\le\; \sum_{r = r^* + 1}^{L - 1} B^{L - 1 - r}\, d \;<\; B^{L - 1} \sum_{j = 1}^{\infty} \frac{q}{q^{2j}} \;=\; B^{L - 1} \cdot \frac{q}{q^2 - 1} \;<\; \frac{1}{4}\, B^{L - 1}$$
   (using $q^2 - 1 > 4 q$ for $q \ge 6$).
2. **Low levels ($r < r^*$):** Since $n_X(W) \le C |W| / d$ and every $x \in \pi_X(E_r)$ has total degree $B^r$ in $A_L$,
   $$\sum_{r = 0}^{r^* - 1} |W \cap E_r| \;\le\; \sum_{r = 0}^{r^* - 1} n_X(W)\, B^r \;\le\; C |W| \sum_{j = 1}^{\infty} \frac{q}{q^{2j}} \;=\; |W| \cdot \frac{C q}{q^2 - 1} \;<\; \frac{1}{4}\, |W|$$
   (using $q^2 - 1 - 4 C q = q(q - 4C) - 1 \ge 2q - 1 > 0$).
3. Combining (1), (2), and $|W \cap E_{r^*}| \le |E_{r^*}| = B^{L - 1}$ gives $\frac{3}{4}|W| \le \frac{5}{4} B^{L - 1}$, i.e., $|W| \le \frac{5}{3} B^{L - 1}$. Summing over $t = 1, \dots, K$ yields $L \cdot B^{L - 1} = |A_L| \le \sum_{t = 1}^K |W_t| \le \frac{5}{3} K \cdot B^{L - 1}$, so $K \ge \frac{3}{5} L$. $\square$

Thus the two formulations in RSV (2000/2002) & SUV (2017) behave cleanly and sharply: in the fixed-$|\mathcal{A}|$-part covering formulation of RSV Theorem 3 eq. (18) and SUV §10.8 Theorem 213, the slack factor is **completely eliminated to $C = 1$** (Theorem 1), whereas in the uniform-decomposition formulation of SUV §10.9 Theorem 214, the number of parts necessarily grows as $\Omega(\log |A| / \log C)$.

---

## 5. Exact Zero-Float Verification (`verify.py`)

`verify.py` (100% exact `int`/`Fraction`/`PySAT`, zero floating-point arithmetic, AST-checked) independently verifies:
1. **Exact rational Brouwer witnesses $P^* \in \Delta_\varepsilon(A) \cap \mathbb{Q}_{>0}^A$** satisfying $\prod_{(I, J) \in \mathcal{A}} (a_{I, J} P^*(x_I \mid x_J))^{\alpha_{I, J}} > \max_{(I, J)} \bigl(\frac{a_{I, J}}{a_{I, J} + 1}\bigr)^{S_\alpha}$ for every $x \in A$, and the resulting exact $C = 1$ partitions $A = \bigsqcup U_{I, J}$ with $n_{I \mid J}(U_{I, J}) \le a_{I, J}$ (with **strictly tight** caps $a_{I, J} < n_{I \mid J}(A)$ for every LHS term!) across five inequalities:
   - Basic submodularity $K(x) + K(x, y, z) \le K(x, y) + K(x, z)$ (RSV eq. (11)–(12));
   - Symmetric 2-copy Shannon $K(x) + K(y) + 2 K(x, y, z) \le 2 K(x, y) + K(x, z) + K(y, z)$;
   - 3-cycle pure-conditional identity $K(x \mid y) + K(y \mid z) + K(z \mid x) \le K(y \mid x) + K(z \mid y) + K(x \mid z)$ (all 6 terms conditional, non-concave in $P$!);
   - Unconditional **non-Shannon Zhang–Yeung (1998)** inequality (4 variables, 6 LHS terms, 5 RHS terms) on skewed Ingleton-violating sets;
   - Mixed-conditional **non-Shannon Zhang–Yeung (1998)** inequality (`2H(C)+2H(D)+H(A,B)+4H(C,D|A)+H(C,D|B) <= H(A)+H(B)+3H(C,D)+3H(C|A)+3H(D|A)+H(C|B)+H(D|B)`).
2. **Exact negative controls** proving necessity of `(2)` in Theorem 1:
   - Reversed subadditivity $H(X) + H(Y) \le H(X, Y)$ fails $C = 1$ covering on the 9-matching ($a_X = a_Y = 3$, PySAT `UNSAT`);
   - **Ingleton's inequality** (valid for all linear/abelian distributions, **invalid** for general Shannon distributions!) fails $C = 1$ covering on the type class $T_{160}$ of the 4-point Ingleton violator $\{(0,0,0,0), (0,1,0,1), (0,1,1,0), (1,1,1,1)\}$ (exact integer multinomial verification of $\prod_{\mathcal{B}} n_I(T_{160}) \le \prod_{\mathcal{A}} a_I$ and $\sum_{\mathcal{A}} a_I / n_I(T_{160}) < 1$, proving no $C = 1$ cover exists!).
3. **Exact verification of elementary supporting bounds:** multinomial inequality (8) exhaustively over all compositions for $n \le 8, r \le 4$, and Proposition 4.1 exact arithmetic checks for $C \in \{1, 2, 3\}$.
