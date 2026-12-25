# Resolution of Question 12.4 in Fernández-Duque (LMCS 2018)

## 1. Main Theorem

Following David Fernández-Duque (*Logical Methods in Computer Science* **14**(3:3), 2018, pp. 1–35), let $\mathcal{L}^\mathrm{I}$ denote the full intuitionistic temporal language over connectives $\bot, \land, \lor, \Rightarrow$ and modalities $\circ, \diamond, \Box, \exists, \forall$ (with $\sim \phi := \phi \Rightarrow \bot$), and let $\mathcal{L}^\mathrm{I}_\diamond := \mathcal{L}^\mathrm{I} \upharpoonright \{\circ, \diamond, \forall\}$. Denote by:
- $\mathrm{ITL}^e$ (resp. $\mathrm{ITL}^e_\diamond$) the set of $\mathcal{L}^\mathrm{I}$-formulas (resp. $\mathcal{L}^\mathrm{I}_\diamond$-formulas) valid over all Alexandroff dynamical systems (expanding frames);
- $\mathrm{ITL}^r$ (resp. $\mathrm{ITL}^r_\diamond$) the set of $\mathcal{L}^\mathrm{I}$-formulas (resp. $\mathcal{L}^\mathrm{I}_\diamond$-formulas) valid over all Poincaré recurrent dynamical systems (every nonempty open set $U$ contains some $x \in U$ and $n > 0$ with $f_X^n(x) \in U$);
- $\mathrm{ITL}^m$ (resp. $\mathrm{ITL}^m_\diamond$) the set of $\mathcal{L}^\mathrm{I}$-formulas (resp. $\mathcal{L}^\mathrm{I}_\diamond$-formulas) valid over all minimal dynamical systems (no proper nonempty closed $f_X$-invariant subset; equivalently, every forward orbit $\{f_X^n(x) : n < \omega\}$ is dense in $|X|$ by Proposition 11.3, p. 28).

**Theorem 1 (Complete Resolution of Question 12.4, p. 32).**
1. **$\mathrm{ITL}^e \not\subseteq \mathrm{ITL}^r$ and $\mathrm{ITL}^e_\diamond \not\subseteq \mathrm{ITL}^r_\diamond$.** In fact, the $\mathcal{L}^\mathrm{I}_\diamond$-formula
   $$\varphi_{3.6} := \forall(\sim p \lor \diamond p) \Rightarrow (\sim \diamond p \lor \diamond p)$$
   belongs to $\mathrm{ITL}^e_\diamond \subseteq \mathrm{ITL}^e$, yet is falsified on a countable metric dynamical system $(X, f_X)$ in $\mathbb{R}^2$ whose transition map $f_X$ is a probability-preserving homeomorphism of which every point is periodic (hence Poincaré recurrent).
2. **$\mathrm{ITL}^e \subsetneq \mathrm{ITL}^m$ and $\mathrm{ITL}^e_\diamond \subsetneq \mathrm{ITL}^m_\diamond$.** Every $\mathcal{L}^\mathrm{I}$-formula valid on all Alexandroff dynamical systems is valid on all minimal dynamical systems (and the inclusion is strict in both languages because $\exists p \Rightarrow \diamond p \in \mathrm{ITL}^m_\diamond \setminus \mathrm{ITL}^e_\diamond$, where $\exists p := \sim \forall \sim p$).

In Figure 9 (p. 33) of Fernández-Duque (2018), this resolves the only two remaining open arrows: the inclusion $\mathrm{ITL}^e \subseteq \mathrm{ITL}^m$ holds (both in $\mathcal{L}^\mathrm{I}$ and in $\mathcal{L}^\mathrm{I}_\diamond$), whereas $\mathrm{ITL}^e \subseteq \mathrm{ITL}^r$ fails (both in $\mathcal{L}^\mathrm{I}$ and in $\mathcal{L}^\mathrm{I}_\diamond$).

---

## 2. Proof of Part 1: $\mathrm{ITL}^e_\diamond \not\subseteq \mathrm{ITL}^r_\diamond$ (and hence $\mathrm{ITL}^e \not\subseteq \mathrm{ITL}^r$)

### 2.1. Validity of $\varphi_{3.6}$ in $\mathrm{ITL}^e_\diamond$ (self-contained recap of Example 3.6, p. 8)

Let $A = (|A|, \mathcal{D}_\preceq, f_A, \llbracket \cdot \rrbracket^A)$ be any Alexandroff dynamical model, and suppose $w \in \llbracket \forall(\sim p \lor \diamond p) \rrbracket^A$, so $\llbracket \sim p \lor \diamond p \rrbracket^A = |A|$. If $w \in \llbracket \sim \diamond p \rrbracket^A$, then $w \in \llbracket \sim \diamond p \lor \diamond p \rrbracket^A$. Otherwise, by Lemma 3.2(1) there exists $v \preceq w$ with $v \in \llbracket \diamond p \rrbracket^A$, hence $f_A^n(v) \in \llbracket p \rrbracket^A$ for some $n < \omega$. Because $f_A$ is continuous with respect to $\mathcal{D}_\preceq$, $f_A$ is monotone (Lemma 2.5), so $f_A^n(v) \preceq f_A^n(w)$. Thus $f_A^n(w) \notin \llbracket \sim p \rrbracket^A$. Since $|A| = \llbracket \sim p \rrbracket^A \cup \llbracket \diamond p \rrbracket^A$, we obtain $f_A^n(w) \in \llbracket \diamond p \rrbracket^A$, so $f_A^{n+m}(w) \in \llbracket p \rrbracket^A$ for some $m < \omega$, whence $w \in \llbracket \diamond p \rrbracket^A$. Therefore $\llbracket \varphi_{3.6} \rrbracket^A = |A|$, so $\varphi_{3.6} \in \mathrm{ITL}^e_\diamond \subseteq \mathrm{ITL}^e$.

### 2.2. Countermodel: a periodic probability-preserving homeomorphism falsifying $\varphi_{3.6}$

Define a countable subset $|X| \subseteq \mathbb{R}^2$, endowed with the subspace topology $\mathcal{T}_X$ induced by the $\ell_\infty$ norm $\|(x, y)\|_\infty := \max(|x|, |y|)$ (which generates the standard Euclidean topology on $\mathbb{R}^2$):
$$|X| := \{(0, 0)\} \;\cup\; \big\{ p_{k, j} : k \in \mathbb{Z}_{\ge 1},\; j \in \{0, 1, \dots, 2k - 1\} \big\},$$
where for each $k \ge 1$ and $0 \le j < 2k$,
$$p_{k, j} := \begin{cases} \left(\dfrac{j}{k},\; \dfrac{1}{k}\right) & \text{if } 0 \le j \le k, \\[8pt] \left(\dfrac{2k - j}{k},\; -\dfrac{1}{k}\right) & \text{if } k < j < 2k. \end{cases}$$

**Claim 2.1 (Distinctness and isolated points).** *All points listed in $|X|$ are pairwise distinct, and every singleton $\{p_{k, j}\}$ is open in $(|X|, \mathcal{T}_X)$.*

*Proof.* Every $p_{k, j}$ has $|y(p_{k, j})| = 1/k > 0$, so $p_{k, j} \neq (0, 0)$ and points with distinct indices $k \neq k'$ have distinct $|y|$-coordinates. For fixed $k$, points with $0 \le j \le k$ have $y = +1/k$ and strictly increasing $x = j/k$, while points with $k < j < 2k$ have $y = -1/k$ and strictly decreasing $x = (2k - j)/k$. Hence all points are distinct. Moreover, for any fixed $p_{k, j}$ and any $q \in |X| \setminus \{p_{k, j}\}$:
- if $q = (0, 0)$ or $q = p_{k', j'}$ with $k' \neq k$, then $|y(q) - y(p_{k, j})| \ge \frac{1}{k} - \frac{1}{k+1} = \frac{1}{k(k+1)}$;
- if $q = p_{k, j'}$ with opposite sign of $y$, then $|y(q) - y(p_{k, j})| = \frac{2}{k} > \frac{1}{k(k+1)}$;
- if $q = p_{k, j'}$ with the same sign of $y$ and $j' \neq j$, then $|x(q) - x(p_{k, j})| \ge \frac{1}{k} > \frac{1}{k(k+1)}$.

Thus the open $\ell_\infty$-ball of radius $\frac{1}{k(k+1)}$ around $p_{k, j}$ intersects $|X|$ solely in $\{p_{k, j}\}$, so $\{p_{k, j}\} \in \mathcal{T}_X$. $\square$

Now define $f_X : |X| \to |X|$ by
$$f_X(0, 0) := (0, 0), \qquad f_X(p_{k, j}) := p_{k,\, (j + 1) \bmod 2k} \quad (k \ge 1,\; 0 \le j < 2k).$$

**Claim 2.2 ($f_X$ is a homeomorphism and $(X, f_X)$ is Poincaré recurrent and probability preserving).**

*Proof.* Clearly $f_X$ is a bijection with inverse $f_X^{-1}(0, 0) = (0, 0)$ and $f_X^{-1}(p_{k, j}) = p_{k, (j - 1) \bmod 2k}$. Every point $p_{k, j}$ is isolated in $|X|$, so $f_X$ and $f_X^{-1}$ are continuous at every $p_{k, j}$. For continuity at $(0, 0)$, inspect $|x(f_X(p_{k, j}))|$ and $|y(f_X(p_{k, j}))| = 1/k$:
- If $0 \le j < k$: $x(f_X(p_{k, j})) = (j + 1)/k = x(p_{k, j}) + 1/k$.
- If $j = k$ and $k = 1$: $f_X(p_{1, 1}) = p_{1, 0} = (0, 1)$, so $x(f_X(p_{1, 1})) = 0 < 1 = x(p_{1, 1})$.
- If $j = k$ and $k \ge 2$: $f_X(p_{k, k}) = p_{k, k+1} = ((k - 1)/k, -1/k)$, so $x(f_X(p_{k, k})) = x(p_{k, k}) - 1/k$.
- If $k < j < 2k - 1$: $x(f_X(p_{k, j})) = (2k - j - 1)/k = x(p_{k, j}) - 1/k$.
- If $j = 2k - 1$ ($k \ge 2$): $f_X(p_{k, 2k-1}) = p_{k, 0} = (0, 1/k)$, so $x(f_X(p_{k, 2k-1})) = 0 < 1/k = x(p_{k, 2k-1})$.

In every case $0 \le x(f_X(p_{k, j})) \le x(p_{k, j}) + 1/k = x(p_{k, j}) + |y(p_{k, j})| \le 2\|p_{k, j}\|_\infty$ and $|y(f_X(p_{k, j}))| = 1/k \le \|p_{k, j}\|_\infty$, so $\|f_X(z)\|_\infty \le 2\|z\|_\infty$ for all $z \in |X|$. By the same case check on $j - 1 \bmod 2k$, $\|f_X^{-1}(z)\|_\infty \le 2\|z\|_\infty$ for all $z \in |X|$. Hence both $f_X$ and $f_X^{-1}$ are continuous at $(0, 0)$, so $f_X$ is a homeomorphism.

Every point of $|X|$ is periodic: $f_X^1(0, 0) = (0, 0)$ and $f_X^{2k}(p_{k, j}) = p_{k, j}$ ($2k \ge 2 > 0$). Thus every nonempty open subset of $|X|$ consists entirely of recurrent points, so $X = (|X|, \mathcal{T}_X, f_X)$ is Poincaré recurrent. Moreover, defining the discrete probability measure $\pi$ on $\mathcal{P}(|X|)$ by $\pi(\{(0, 0)\}) := 1/2$ and $\pi(\{p_{k, j}\}) := \frac{1}{k \cdot 2^{k+2}}$ satisfies $\pi(|X|) = \frac{1}{2} + \sum_{k=1}^\infty 2k \cdot \frac{1}{k \cdot 2^{k+2}} = \frac{1}{2} + \sum_{k=1}^\infty 2^{-(k+1)} = 1$, gives strictly positive measure to every nonempty open set, and satisfies $\pi(f_X^{-1}(Y)) = \pi(Y)$ for every $Y \subseteq |X|$ because $f_X$ is a bijection preserving $k$; hence $X$ is even probability preserving (Definition 11.11, p. 29). $\square$

**Claim 2.3 ($X \not\models \varphi_{3.6}$).**

*Proof.* Define the valuation $\llbracket p \rrbracket^X := U := \{ p_{k, k} = (1, 1/k) : k \ge 1 \}$ (and $\llbracket q \rrbracket^X := \emptyset$ for $q \neq p$). By Claim 2.1, every singleton $\{p_{k, k}\}$ is open in $|X|$, so $U \in \mathcal{T}_X$ is a valid open valuation. We compute each subformula of $\varphi_{3.6}$:

1. **$\llbracket \diamond p \rrbracket^X = |X| \setminus \{(0, 0)\}$:** For any $k \ge 1$ and $0 \le j < 2k$, setting $n := (k - j) \bmod 2k \in \{0, \dots, 2k - 1\}$ gives $f_X^n(p_{k, j}) = p_{k, k} \in U$, so $p_{k, j} \in \llbracket \diamond p \rrbracket^X$. Conversely, $f_X^n(0, 0) = (0, 0) \notin U$ for all $n < \omega$, so $(0, 0) \notin \llbracket \diamond p \rrbracket^X$.
2. **$(0, 0) \in \llbracket \sim p \rrbracket^X$:** Every point $p_{k, k} \in U$ has $x(p_{k, k}) = 1$, so the open ball $\{z \in |X| : \|z\|_\infty < 1/2\}$ is an open neighborhood of $(0, 0)$ disjoint from $U$. Thus $(0, 0) \in (|X| \setminus U)^\circ = \llbracket \sim p \rrbracket^X$.
3. **$\llbracket \forall(\sim p \lor \diamond p) \rrbracket^X = |X|$:** Combining (1) and (2), $\llbracket \sim p \lor \diamond p \rrbracket^X = \llbracket \sim p \rrbracket^X \cup \llbracket \diamond p \rrbracket^X \supseteq \{(0, 0)\} \cup (|X| \setminus \{(0, 0)\}) = |X|$, so $\llbracket \forall(\sim p \lor \diamond p) \rrbracket^X = |X|$.
4. **$\llbracket \sim \diamond p \rrbracket^X = \emptyset$:** By (1), $|X| \setminus \llbracket \diamond p \rrbracket^X = \{(0, 0)\}$. For every $\varepsilon > 0$, choosing $k > 1/\varepsilon$ gives $p_{k, 0} = (0, 1/k) \in \llbracket \diamond p \rrbracket^X$ with $\|p_{k, 0} - (0, 0)\|_\infty = 1/k < \varepsilon$. Hence $\{(0, 0)\}$ contains no nonempty open set, so $\llbracket \sim \diamond p \rrbracket^X = \{(0, 0)\}^\circ = \emptyset$.
5. **Falsification:** By (1) and (4), $\llbracket \sim \diamond p \lor \diamond p \rrbracket^X = |X| \setminus \{(0, 0)\}$. Together with (3),
   $$\llbracket \varphi_{3.6} \rrbracket^X = \big((|X| \setminus |X|) \cup (|X| \setminus \{(0, 0)\})\big)^\circ = |X| \setminus \{(0, 0)\} \neq |X|.$$

Thus $\varphi_{3.6} \notin \mathrm{ITL}^r_\diamond$ (and $\varphi_{3.6} \notin \mathrm{ITL}^r$), proving $\mathrm{ITL}^e_\diamond \not\subseteq \mathrm{ITL}^r_\diamond$ and $\mathrm{ITL}^e \not\subseteq \mathrm{ITL}^r$. $\square$

---

## 3. Proof of Part 2: $\mathrm{ITL}^e \subsetneq \mathrm{ITL}^m$ (and hence $\mathrm{ITL}^e_\diamond \subsetneq \mathrm{ITL}^m_\diamond$)

We prove the contrapositive: if $\varphi \in \mathcal{L}^\mathrm{I}$ is falsifiable on some minimal dynamical model $X = (|X|, \mathcal{T}_X, f_X, \llbracket \cdot \rrbracket^X)$, then $\varphi$ is falsifiable on an Alexandroff dynamical model $A = (|A|, \mathcal{D}_{\preceq_A}, g_A, \llbracket \cdot \rrbracket^A)$. Note that $|X| \neq \emptyset$, since every formula is vacuously valid on the empty space.

### Lemma 3.1 ($\exists$-elimination)
*Without loss of generality we may assume $\varphi \in \mathcal{L}^\mathrm{I} \upharpoonright \{\circ, \diamond, \Box, \forall\}$.*

*Proof.* By Lemma 3.7 (p. 8) of Fernández-Duque (2018), $\llbracket \exists \psi \rrbracket^Y = \llbracket \sim \forall \sim \psi \rrbracket^Y$ holds in every dynamical model $Y$ and for every $\psi \in \mathcal{L}^\mathrm{I}$. Recursively replacing each $\exists \psi$ by $\sim \forall \sim \psi$ produces $\varphi' \in \mathcal{L}^\mathrm{I} \upharpoonright \{\circ, \diamond, \Box, \forall\}$ with $\llbracket \varphi' \rrbracket^Y = \llbracket \varphi \rrbracket^Y$ in every dynamical model $Y$ (both minimal and Alexandroff). $\square$

### Lemma 3.2 (Minimal $\Box$-Dichotomy, Exact Local Fixed-Point, and Density)
*Let $X = (|X|, \mathcal{T}_X, f_X, \llbracket \cdot \rrbracket^X)$ be any minimal dynamical model, and let $\alpha \in \mathcal{L}^\mathrm{I}$. Write $U := \llbracket \alpha \rrbracket^X$ and $V := \llbracket \Box \alpha \rrbracket^X = \left(\bigcap_{n < \omega} f_X^{-n}(U)\right)^\circ$. Then:*
1. *If $V \neq \emptyset$, then $V = \bigcap_{n < \omega} f_X^{-n}(U)$ (the interior operation is redundant).*
2. *In all cases (whether $V = \emptyset$ or $V \neq \emptyset$), $f_X(V) \subseteq V$ and*
   $$V = U \cap f_X^{-1}(V), \qquad\text{i.e.,}\qquad \llbracket \Box \alpha \rrbracket^X = \llbracket \alpha \rrbracket^X \cap f_X^{-1}\llbracket \Box \alpha \rrbracket^X.$$
3. *If $V \neq \emptyset$, then $V$ is dense in $|X|$ (i.e., $\overline{V} = |X|$).*

*Proof.*
1. Suppose $V \neq \emptyset$. The inclusion $V \subseteq \bigcap_{n < \omega} f_X^{-n}(U)$ holds by definition. For the reverse inclusion, let $x \in \bigcap_{n < \omega} f_X^{-n}(U)$. Because $X$ is minimal and $V$ is a nonempty open set, by Proposition 11.3 (p. 28) the forward orbit of $x$ enters $V$: there exists $m < \omega$ such that $f_X^m(x) \in V$. Define
   $$N := f_X^{-m}(V) \;\cap\; \bigcap_{0 \le n < m} f_X^{-n}(U)$$
   (where the empty intersection for $m = 0$ is $|X|$, so $N = V$). Since $V$ and $U$ are open and $f_X$ is continuous, $N$ is a finite intersection of open sets and hence open. Clearly $x \in N$, because $f_X^m(x) \in V$ and $f_X^n(x) \in U$ for all $0 \le n < m$. For every $z \in N$ and every $n < \omega$:
   - if $n < m$, then $z \in f_X^{-n}(U)$, so $f_X^n(z) \in U$;
   - if $n \ge m$, then $f_X^m(z) \in V \subseteq \bigcap_{k < \omega} f_X^{-k}(U)$, so $f_X^n(z) = f_X^{n - m}(f_X^m(z)) \in U$.
   Therefore $N \subseteq \bigcap_{n < \omega} f_X^{-n}(U)$. Since $N$ is open, $x \in N \subseteq V$. Thus $V = \bigcap_{n < \omega} f_X^{-n}(U)$.

2. If $V = \emptyset$, then $f_X(\emptyset) = \emptyset \subseteq \emptyset$ and $U \cap f_X^{-1}(\emptyset) = \emptyset = V$ hold trivially. If $V \neq \emptyset$, then by Part 1,
   $$x \in V \iff \forall n < \omega,\, f_X^n(x) \in U \iff \big(x \in U \text{ and } \forall k < \omega,\, f_X^k(f_X(x)) \in U\big) \iff x \in U \cap f_X^{-1}(V),$$
   which gives both $V = U \cap f_X^{-1}(V)$ and $V \subseteq f_X^{-1}(V)$, i.e., $f_X(V) \subseteq V$.

3. If $V \neq \emptyset$, then $\overline{V}$ is a nonempty closed subset of $|X|$. By continuity of $f_X$ and Part 2, $f_X(\overline{V}) \subseteq \overline{f_X(V)} \subseteq \overline{V}$, so $\overline{V}$ is closed under $f_X$. By minimality of $X$ (Definition 11.1, p. 27), $\overline{V} = |X|$. $\square$

### Lemma 3.3 ($\Box$-extended finite $\Sigma$-quasimodel $Q = X/\Sigma$)
*Let $\varphi \in \mathcal{L}^\mathrm{I} \upharpoonright \{\circ, \diamond, \Box, \forall\}$ be falsified on a minimal dynamical model $X$, and let $\Sigma := \mathrm{sub}(\varphi)$ (finite, closed under subformulas). Extend Definitions 5.1–5.3 (pp. 12–13) to $\Sigma$ by adding:*
- *to the definition of a $\Sigma$-type $\Phi \subseteq \Sigma$: (6) if $\Box \psi \in \Sigma$ and $\Box \psi \in \Phi$, then $\psi \in \Phi$;*
- *to the definition of a sensible pair $(\Phi, \Psi)$: (4) for all $\Box \psi \in \Sigma$, $\Box \psi \in \Phi$ if and only if $\psi \in \Phi$ and $\Box \psi \in \Psi$.*

*Keep Definitions 7.1–10.5 verbatim with respect to this extended notion of $\Sigma$-type and sensibility (identifying irreducible moments in $I_\Sigma$ via their canonical representation $\begin{bmatrix}\Phi \\ A\end{bmatrix}$ as in Definition 7.7 and Lemma 9.10). Then $Q := X/\Sigma := I_\Sigma \upharpoonright \mathrm{dom}(\chi^*)$ together with $\chi_0^* := \chi^* \upharpoonright I_\Sigma \subseteq |Q| \times |X|$ satisfies:*
1. *$|Q|$ is finite and nonempty, $\ell_Q : (|Q|, \mathcal{D}_{\preceq_Q}) \to (T_\Sigma, \mathcal{U}_\subseteq)$ is continuous and honest, and $Q$ falsifies $\varphi$.*
2. *$\chi_0^* \subseteq |Q| \times |X|$ is a total, surjective, label-preserving, continuous, dynamic simulation (so $f_X \circ \chi_0^* \subseteq \chi_0^* \circ S_Q$).*
3. *$S_Q$ is serial, sensible (for $\circ, \diamond, \Box, \forall$), and forward-confluent with respect to $\preceq_Q$: whenever $v_0 \preceq_Q w_0$ and $w_0 S_Q w_1$ in $|Q|$, there exists $v_1 \in |Q|$ with $v_0 S_Q v_1$ and $v_1 \preceq_Q w_1$.*

*Proof.* View $X$ as a $\Sigma$-labelled system via $\ell_X(x) := \{\psi \in \Sigma : x \in \llbracket \psi \rrbracket^X\}$ and $S_X := f_X$:
- Every $\ell_X(x)$ is a $\Sigma$-type (clause (6) holds because $\llbracket \Box \psi \rrbracket^X \subseteq \llbracket \psi \rrbracket^X$).
- $\ell_X$ is continuous because $\llbracket \psi \rrbracket^X \in \mathcal{T}_X$ is open for every $\psi \in \Sigma$ (including $\Box \psi$), and honest for $\forall$.
- Every pair $(x, f_X(x))$ is sensible: clauses (1)–(3) hold in every dynamical model, and **clause (4) holds by Lemma 3.2(2)** ($\llbracket \Box \psi \rrbracket^X = \llbracket \psi \rrbracket^X \cap f_X^{-1}\llbracket \Box \psi \rrbracket^X$)!

Now every step of Sections 7–10 of Fernández-Duque (2018) depends only on the finite set $\Sigma$, the continuity and honesty of $\ell_X$, the sensibility of $(x, f_X(x))$, and the continuity of $f_X$:
- Lemmas 7.4, 7.6, and 7.9 (properties of $M_\Sigma$, $S_\Sigma$, kits, and successor kits) use only the abstract binary sensibility predicate on $T_\Sigma \times T_\Sigma$; hence $M_\Sigma$ is a weak $\Sigma$-quasimodel with forward-confluent $S_\Sigma$.
- Lemmas 8.2, 8.4, 9.2, 9.4, 9.6, 9.7, 9.10, and 9.12 (simulations, reductions, irreducibles, finiteness $\#I_\Sigma \le 2^{s^2+s}_{s+1}$ where $s = \#\Sigma$, and reductive closure) depend only on finite labelled trees and the sensibility predicate; hence $I_\Sigma$ is a finite weak $\Sigma$-quasimodel.
- Lemma 10.1 yields the greatest (reductive) simulation $\chi^* \subseteq M_\Sigma \times |X|$. Lemma 10.2 and Proposition 10.3 use only open neighborhoods of points and implication defects $\partial \Phi$, proving $\chi^*$ is surjective onto $|X|$. Proposition 10.4 uses only continuity of $f_X$, continuity of $\ell_X$, sensibility of $(x_*, f_X(x_*))$ (including clause (4) via Lemma 3.2(2)), and Lemma 7.9(2), proving $\chi^*$ is dynamic.
- By Lemma 9.12(2a)–(2b), $\chi_0^* := \chi^* \upharpoonright I_\Sigma \subseteq |Q| \times |X|$ is surjective and dynamic onto $X$ (hence total on $|Q| = I_\Sigma \cap \mathrm{dom}(\chi^*)$). Since $f_X$ is total, $S_Q$ is serial; by Lemma 8.2, $\ell_Q$ is honest; since $X$ falsifies $\varphi$ and $\chi_0^*$ is surjective and label-preserving, $Q$ falsifies $\varphi$.
- For forward confluence of $S_Q$: let $v_0, w_0, w_1 \in |Q|$ with $v_0 \preceq_Q w_0$ and $w_0 S_Q w_1$. By Lemma 7.4(2), there exists $v_1 \in M_\Sigma$ with $v_0 S_\Sigma v_1$ and $v_1 \preceq_\Sigma w_1$. Because $w_1 \in I_\Sigma$, Lemma 9.4(2) gives $v_1 \in I_\Sigma$. Because $\chi^*$ is continuous and $|X|$ is open, $\mathrm{dom}(\chi^*) = (\chi^*)^{-1}(|X|)$ is a down-set in $M_\Sigma$; hence $w_1 \in \mathrm{dom}(\chi^*)$ and $v_1 \preceq_\Sigma w_1$ give $v_1 \in \mathrm{dom}(\chi^*)$. Thus $v_1 \in |Q|$ with $v_0 S_Q v_1$ and $v_1 \preceq_Q w_1$. $\square$

### Lemma 3.4 (Maximal-type leaf moment $m_{\max}$, universal reachability, and witness loop $L$)
*Under the hypotheses of Lemma 3.3, choose any $\subseteq$-maximal $\Sigma$-type $\Phi_{\max}$ in $\{\ell_X(z) : z \in |X|\}$ (which exists because $\Sigma$ is finite and $|X| \neq \emptyset$), and define*
$$W_1 := \bigcap_{\psi \in \Phi_{\max}} \llbracket \psi \rrbracket^X \qquad (\text{with } W_1 := |X| \text{ if } \Phi_{\max} = \emptyset).$$
*Then:*
1. *$W_1$ is nonempty and open in $X$, and $\ell_X(z) = \Phi_{\max}$ for every $z \in W_1$.*
2. *$\Phi_{\max}$ has no implication defects ($\partial \Phi_{\max} = \emptyset$), so the single-node irreducible moment $m_{\max} := \begin{bmatrix}\Phi_{\max} \\ \emptyset\end{bmatrix}$ belongs to $|Q|$, is minimal in $(|Q|, \preceq_Q)$ ($\downarrow_Q m_{\max} = \{m_{\max}\}$), and satisfies $W_1 \subseteq \chi_0^*(m_{\max})$.*
3. *For every $v \in |Q|$ and every $z \in W_1$, if $v \chi_0^* z$, then $v = m_{\max}$.*
4. *For every $w \in |Q|$, there exists a finite $S_Q$-path $(w = w_0, w_1, \dots, w_r)$ ($r \ge 0$) in $Q$ with $w_r = m_{\max}$; moreover, there exists a nontrivial $S_Q$-loop from $m_{\max}$ back to $m_{\max}$ of length $\ge 1$.*
5. *For every $\Box \alpha \in \Sigma$:*
   - *if $\llbracket \Box \alpha \rrbracket^X \neq \emptyset$, then $\Box \alpha \in \Phi_{\max} = \ell_Q(m_{\max})$;*
   - *if $\llbracket \Box \alpha \rrbracket^X = \emptyset$, then there exists a finite $S_Q$-loop in $Q$ starting and ending at $m_{\max}$ that visits some $u_\alpha \in |Q|$ with $\alpha \notin \ell_Q(u_\alpha)$.*
6. *For every $\diamond \psi \in \Sigma$ with $\llbracket \psi \rrbracket^X \neq \emptyset$, there exists a finite $S_Q$-loop in $Q$ starting and ending at $m_{\max}$ that visits some $u_\psi \in |Q|$ with $\psi \in \ell_Q(u_\psi)$.*

*Proof.*
1. By choice of $\Phi_{\max}$, some $z_0 \in |X|$ satisfies $\ell_X(z_0) = \Phi_{\max}$, so $z_0 \in W_1$. Since $\Sigma$ is finite, $W_1$ is a finite intersection of open sets and hence open. For every $z \in W_1$, by definition $\Phi_{\max} \subseteq \ell_X(z)$, so $\subseteq$-maximality of $\Phi_{\max}$ forces $\ell_X(z) = \Phi_{\max}$.

2. Suppose $\alpha \Rightarrow \beta \in \Sigma \setminus \Phi_{\max}$. Since $z_0 \notin \llbracket \alpha \Rightarrow \beta \rrbracket^X = ((|X| \setminus \llbracket \alpha \rrbracket^X) \cup \llbracket \beta \rrbracket^X)^\circ$, the open neighborhood $W_1$ of $z_0$ must contain some $z_1 \in \llbracket \alpha \rrbracket^X \setminus \llbracket \beta \rrbracket^X$. By Part 1, $\ell_X(z_1) = \Phi_{\max}$, so $\alpha \in \Phi_{\max}$. Hence $\alpha \Rightarrow \beta \notin \partial \Phi_{\max}$, proving $\partial \Phi_{\max} = \emptyset$. Therefore $(\Phi_{\max}, \emptyset)$ is a $\Sigma$-kit (Definition 7.8(1)), so $m_{\max} = \begin{bmatrix}\Phi_{\max} \\ \emptyset\end{bmatrix} \in I_\Sigma$ is a single-node irreducible moment, hence minimal under $\preceq_\Sigma$ ($\downarrow_{M_\Sigma} m_{\max} = \{m_{\max}\}$). Consider $\zeta := \{m_{\max}\} \times W_1 \subseteq M_\Sigma \times |X|$: it is label-preserving by Part 1, and for any open $U \subseteq |X|$, $\zeta^{-1}(U)$ is either $\{m_{\max}\}$ or $\emptyset$, both of which are down-sets in $M_\Sigma$. Thus $\zeta$ is a simulation, so by maximality of $\chi^*$ (Lemma 10.1), $\zeta \subseteq \chi^*$; hence $W_1 \subseteq \chi_0^*(m_{\max})$ and $m_{\max} \in |Q|$.

3. Suppose $v \in |Q| \subseteq I_\Sigma$ and $v \chi_0^* z$ with $z \in W_1$. Let $u \in |v|$ be any node of the finite tree $v$. Then $v[u] \preceq_\Sigma v$ (Definition 7.2). Because $\chi^*$ is continuous and $W_1$ is open, $(\chi^*)^{-1}(W_1)$ is a down-set in $M_\Sigma$; since $v \in (\chi^*)^{-1}(W_1)$, we have $v[u] \in (\chi^*)^{-1}(W_1)$, so there exists $z_u \in W_1$ with $v[u] \chi^* z_u$. By label-preservation of $\chi^*$ and Part 1, $\ell_v(u) = \ell_\Sigma(v[u]) = \ell_X(z_u) = \Phi_{\max}$. Taking $u = r_v$ also gives $\ell_v(r_v) = \Phi_{\max}$. Since $v \in I_\Sigma$ is irreducible and $u \preceq_v r_v$ has $\ell_v(u) = \ell_v(r_v)$, Lemma 9.7 (p. 23) forces $u = r_v$. Thus $|v| = \{r_v\}$ and $\ell_v(r_v) = \Phi_{\max}$, i.e., $v = \begin{bmatrix}\Phi_{\max} \\ \emptyset\end{bmatrix} = m_{\max}$.

4. Let $w \in |Q|$ and choose $x \in \chi_0^*(w)$ (using totality of $\chi_0^*$). Since $X$ is minimal and $W_1$ is nonempty open, Proposition 11.3 yields $r \ge 0$ with $f_X^r(x) \in W_1$. Applying dynamicity of $\chi_0^*$ inductively along $(x, f_X(x), \dots, f_X^r(x))$ produces an $S_Q$-path $(w = w_0, w_1, \dots, w_r)$ in $Q$ with $w_r \chi_0^* f_X^r(x) \in W_1$. By Part 3, $w_r = m_{\max}$. For a nontrivial loop from $m_{\max}$ back to $m_{\max}$ of length $\ge 1$, pick $z_0 \in W_1 \subseteq \chi_0^*(m_{\max})$; by minimality of $X$, the forward orbit of $f_X(z_0)$ enters $W_1$, so $f_X^{r + 1}(z_0) \in W_1$ for some $r \ge 0$. Lifting $(z_0, f_X(z_0), \dots, f_X^{r + 1}(z_0))$ via $\chi_0^*$ from $m_{\max} \chi_0^* z_0$ yields an $S_Q$-path of length $r + 1 \ge 1$ starting at $m_{\max}$ and ending at some $v \in |Q|$ with $v \chi_0^* f_X^{r + 1}(z_0) \in W_1$, whence $v = m_{\max}$ by Part 3.

5. Let $\Box \alpha \in \Sigma$.
   - If $\llbracket \Box \alpha \rrbracket^X \neq \emptyset$, then by Lemma 3.2(3), $\llbracket \Box \alpha \rrbracket^X$ is dense in $|X|$. Since $W_1$ is nonempty open, there exists $z \in W_1 \cap \llbracket \Box \alpha \rrbracket^X$, so by Part 1, $\Box \alpha \in \ell_X(z) = \Phi_{\max} = \ell_Q(m_{\max})$.
   - If $\llbracket \Box \alpha \rrbracket^X = \left(\bigcap_{n < \omega} f_X^{-n}\llbracket \alpha \rrbracket^X\right)^\circ = \emptyset$, then the nonempty open set $W_1$ cannot be contained in $\bigcap_{n < \omega} f_X^{-n}\llbracket \alpha \rrbracket^X$. Hence there exist $y_\alpha \in W_1 \subseteq \chi_0^*(m_{\max})$ and $k < \omega$ such that $f_X^k(y_\alpha) \notin \llbracket \alpha \rrbracket^X$. Lifting $(y_\alpha, f_X(y_\alpha), \dots, f_X^k(y_\alpha))$ via $\chi_0^*$ from $m_{\max} \chi_0^* y_\alpha$ gives a finite $S_Q$-path in $Q$ from $m_{\max}$ to some $u_\alpha \in |Q|$ with $u_\alpha \chi_0^* f_X^k(y_\alpha)$, so $\alpha \notin \ell_Q(u_\alpha)$. By Part 4, extend this path from $u_\alpha$ back to $m_{\max}$ to obtain the required $S_Q$-loop.

6. Let $\diamond \psi \in \Sigma$ with $\llbracket \psi \rrbracket^X \neq \emptyset$. Pick $z_0 \in W_1 \subseteq \chi_0^*(m_{\max})$. Since $\llbracket \psi \rrbracket^X$ is nonempty open and $X$ is minimal, Proposition 11.3 yields $t < \omega$ with $f_X^t(z_0) \in \llbracket \psi \rrbracket^X$. Lifting $(z_0, f_X(z_0), \dots, f_X^t(z_0))$ via $\chi_0^*$ from $m_{\max} \chi_0^* z_0$ gives a finite $S_Q$-path from $m_{\max}$ to some $u_\psi \in |Q|$ with $\psi \in \ell_Q(u_\psi)$; extending back to $m_{\max}$ via Part 4 gives the required $S_Q$-loop. $\square$

### Lemma 3.5 (Constructive countable Alexandroff unwinding $A$ and Truth Lemma)
*Concatenate the nontrivial loop of Lemma 3.4(4), one loop of Lemma 3.4(6) for each $\diamond \psi \in \Sigma_\diamond^+ := \{\diamond \psi \in \Sigma : \llbracket \psi \rrbracket^X \neq \emptyset\}$, and one loop of Lemma 3.4(5) for each $\Box \alpha \in \Sigma_\Box^0 := \{\Box \alpha \in \Sigma : \llbracket \Box \alpha \rrbracket^X = \emptyset\}$, into a single finite $S_Q$-loop*
$$L = (\ell_0, \ell_1, \dots, \ell_P), \qquad \ell_0 = \ell_P = m_{\max}, \quad P \ge 1.$$
*Define the countable set of ultimately $L$-periodic $S_Q$-paths:*
$$|A| := \big\{ \vec{w} = (w_i)_{i < \omega} \in |Q|^\omega : (\forall i < \omega,\, w_i S_Q w_{i+1}) \text{ and } (\exists r < \omega,\, \forall j < \omega,\, w_{r + j} = \ell_{j \bmod P}) \big\}.$$
*Equip $|A|$ with the coordinatewise partial order $\vec{v} \preceq_A \vec{w} :\iff \forall i < \omega,\, v_i \preceq_Q w_i$, the down-set (Alexandroff) topology $\mathcal{T}_A := \mathcal{D}_{\preceq_A}$, the shift map $g_A((w_i)_{i < \omega}) := (w_{i + 1})_{i < \omega}$, and the valuation $\llbracket p \rrbracket^A := \{\vec{w} \in |A| : p \in \ell_Q(w_0)\}$ for $p \in \Sigma$ (and $\emptyset$ for $p \notin \Sigma$). Then:*
1. *$A = (|A|, \mathcal{T}_A, g_A, \llbracket \cdot \rrbracket^A)$ is a well-defined Alexandroff dynamical model, and every $w_0 \in |Q|$ occurs as the initial coordinate of at least one $\vec{w} \in |A|$.*
2. **(Down-Shadow Lemma)** *For every $\vec{w} \in |A|$ and every $v_0 \in |Q|$ with $v_0 \preceq_Q w_0$, there exists $\vec{v} \in |A|$ with initial coordinate $v_0$ and $\vec{v} \preceq_A \vec{w}$.*
3. **(Truth Lemma)** *For every $\psi \in \Sigma$ and every $\vec{w} \in |A|$, $\vec{w} \in \llbracket \psi \rrbracket^A \iff \psi \in \ell_Q(w_0)$.*

*Proof.*
1. **Model well-definedness & surjectivity onto $|Q|$:**
   - If $\vec{w} \in |A|$ satisfies $w_{r + j} = \ell_{j \bmod P}$ for all $j < \omega$, then $g_A(\vec{w})$ satisfies $(g_A(\vec{w}))_{r' + j} = \ell_{j \bmod P}$ for all $j < \omega$, where $r' := r - 1$ if $r \ge 1$ and $r' := P - 1$ if $r = 0$. Hence $g_A(|A|) \subseteq |A|$.
   - If $\vec{v} \preceq_A \vec{w}$, then $v_{i + 1} \preceq_Q w_{i + 1}$ for all $i < \omega$, so $g_A(\vec{v}) \preceq_A g_A(\vec{w})$; by Lemma 2.5, $g_A$ is continuous with respect to $\mathcal{D}_{\preceq_A}$.
   - For each atom $p \in \Sigma$, if $\vec{v} \preceq_A \vec{w}$ and $\vec{w} \in \llbracket p \rrbracket^A$, then $v_0 \preceq_Q w_0$ and $p \in \ell_Q(w_0) \subseteq \ell_Q(v_0)$ (by continuity of $\ell_Q$), so $\vec{v} \in \llbracket p \rrbracket^A$; hence $\llbracket p \rrbracket^A \in \mathcal{D}_{\preceq_A}$.
   - For any $w_0 \in |Q|$, Lemma 3.4(4) gives a finite $S_Q$-path $(w_0, \dots, w_r)$ with $w_r = m_{\max} = \ell_0$; setting $w_{r + j} := \ell_{j \bmod P}$ for $j < \omega$ defines $\vec{w} \in |A|$ starting at $w_0$.

2. **Down-Shadow Lemma:** Let $\vec{w} \in |A|$ with $w_{r + j} = \ell_{j \bmod P}$ for all $j < \omega$ (so $w_r = \ell_0 = m_{\max}$), and let $v_0 \preceq_Q w_0$. If $r = 0$, then $v_0 \preceq_Q m_{\max}$ forces $v_0 = m_{\max} = w_0$ by minimality of $m_{\max}$ (Lemma 3.4(2)), so $\vec{v} := \vec{w} \in |A|$ works immediately. If $r \ge 1$, apply forward confluence of $S_Q$ (Lemma 3.3(3)) inductively for $i = 0, 1, \dots, r - 1$ to obtain $v_0, v_1, \dots, v_r \in |Q|$ with $v_i S_Q v_{i + 1}$ ($0 \le i < r$) and $v_i \preceq_Q w_i$ ($0 \le i \le r$). At $i = r$, $v_r \preceq_Q w_r = m_{\max}$ forces **$v_r = m_{\max} = w_r$** by Lemma 3.4(2). Now set $v_{r + j} := w_{r + j} = \ell_{j \bmod P}$ for all $j < \omega$. Then $\vec{v} = (v_i)_{i < \omega}$ is a valid $S_Q$-path in $|A|$ (with the same index $r$) starting at $v_0$ and satisfying $\vec{v} \preceq_A \vec{w}$.

3. **Truth Lemma:** Proceed by structural induction on $\psi \in \Sigma$. The cases $\bot$, atoms $p$, $\land$, and $\lor$ follow immediately from the definition of $\llbracket \cdot \rrbracket^A$ and the $\Sigma$-type conditions.
   - **Case $\psi = \alpha \Rightarrow \beta$:**
     - ($\Leftarrow$) Suppose $\alpha \Rightarrow \beta \in \ell_Q(w_0)$. Let $\vec{v} \preceq_A \vec{w}$ with $\vec{v} \in \llbracket \alpha \rrbracket^A$. By IH, $\alpha \in \ell_Q(v_0)$. Since $v_0 \preceq_Q w_0$, continuity of $\ell_Q$ gives $\alpha \Rightarrow \beta \in \ell_Q(w_0) \subseteq \ell_Q(v_0)$, so $\Sigma$-type clause (4a) gives $\beta \in \ell_Q(v_0)$, hence $\vec{v} \in \llbracket \beta \rrbracket^A$ by IH. By Lemma 3.2(1) (for Alexandroff models), $\vec{w} \in \llbracket \alpha \Rightarrow \beta \rrbracket^A$.
     - ($\Rightarrow$) Suppose $\alpha \Rightarrow \beta \notin \ell_Q(w_0)$. If $\alpha \in \ell_Q(w_0)$, then $\beta \notin \ell_Q(w_0)$ by $\Sigma$-type clause (4b), so by IH $\vec{w} \in \llbracket \alpha \rrbracket^A \setminus \llbracket \beta \rrbracket^A$, whence $\vec{w} \notin \llbracket \alpha \Rightarrow \beta \rrbracket^A$. If $\alpha \notin \ell_Q(w_0)$, then $\alpha \Rightarrow \beta \in \partial \ell_Q(w_0)$ is a defect; since $Q$ is a $\Sigma$-labelled space with down-set topology $\mathcal{D}_{\preceq_Q}$, there exists $v_0 \preceq_Q w_0$ with $\alpha \in \ell_Q(v_0)$ and $\beta \notin \ell_Q(v_0)$. By Part 2 (Down-Shadow Lemma), there exists $\vec{v} \in |A|$ starting at $v_0$ with $\vec{v} \preceq_A \vec{w}$. By IH, $\vec{v} \in \llbracket \alpha \rrbracket^A \setminus \llbracket \beta \rrbracket^A$, so by Lemma 3.2(1), $\vec{w} \notin \llbracket \alpha \Rightarrow \beta \rrbracket^A$.
   - **Case $\psi = \circ \alpha$:**
     $\vec{w} \in \llbracket \circ \alpha \rrbracket^A \iff g_A(\vec{w}) \in \llbracket \alpha \rrbracket^A \stackrel{\text{IH}}{\iff} \alpha \in \ell_Q(w_1) \iff \circ \alpha \in \ell_Q(w_0)$, by sensibility of $(w_0, w_1) \in S_Q$.
   - **Case $\psi = \diamond \alpha$:**
     - ($\Rightarrow$) If $\vec{w} \in \llbracket \diamond \alpha \rrbracket^A$, then $g_A^k(\vec{w}) \in \llbracket \alpha \rrbracket^A$ for some $k < \omega$, so $\alpha \in \ell_Q(w_k)$ by IH; backward induction along $(w_0, \dots, w_k)$ using $\diamond$-sensibility gives $\diamond \alpha \in \ell_Q(w_0)$.
     - ($\Leftarrow$) Suppose $\diamond \alpha \in \ell_Q(w_0)$. Pick $x \in \chi_0^*(w_0)$: then $x \in \llbracket \diamond \alpha \rrbracket^X$, so $\llbracket \alpha \rrbracket^X \neq \emptyset$, i.e., $\diamond \alpha \in \Sigma_\diamond^+$. By definition of $|A|$, $\vec{w}$ traverses the full loop $L$ starting at some $r < \omega$, hence visits $u_\alpha$ with $\alpha \in \ell_Q(u_\alpha)$ at some index $k \ge r \ge 0$. By IH, $g_A^k(\vec{w}) \in \llbracket \alpha \rrbracket^A$, so $\vec{w} \in \llbracket \diamond \alpha \rrbracket^A$.
   - **Case $\psi = \Box \alpha$:** Because $A$ is Alexandroff, Lemma 3.2(3) gives
     $$\vec{w} \in \llbracket \Box \alpha \rrbracket^A \iff \forall k < \omega,\; g_A^k(\vec{w}) \in \llbracket \alpha \rrbracket^A \stackrel{\text{IH}}{\iff} \forall k < \omega,\; \alpha \in \ell_Q(w_k).$$
     - ($\Leftarrow$) If $\Box \alpha \in \ell_Q(w_0)$, then by forward induction on $k$ using $\Box$-sensibility ($\Box \alpha \in \ell_Q(w_i) \implies \alpha \in \ell_Q(w_i)$ and $\Box \alpha \in \ell_Q(w_{i+1})$), we obtain $\alpha \in \ell_Q(w_k)$ for all $k < \omega$, so $\vec{w} \in \llbracket \Box \alpha \rrbracket^A$.
     - ($\Rightarrow$) Suppose $\Box \alpha \notin \ell_Q(w_0)$, and let $r < \omega$ be such that $w_{r + j} = \ell_{j \bmod P}$ for all $j < \omega$.
       - If $\llbracket \Box \alpha \rrbracket^X = \emptyset$, then $\Box \alpha \in \Sigma_\Box^0$, so the loop $L$ visits $u_\alpha$ with $\alpha \notin \ell_Q(u_\alpha)$ at some $k \in \{r, r + 1, \dots, r + P - 1\}$; thus $\alpha \notin \ell_Q(w_k)$, so $\vec{w} \notin \llbracket \Box \alpha \rrbracket^A$.
       - If $\llbracket \Box \alpha \rrbracket^X \neq \emptyset$, then by Lemma 3.4(5), $\Box \alpha \in \Phi_{\max} = \ell_Q(m_{\max}) = \ell_Q(w_r)$. Note $r \ge 1$ (since $\Box \alpha \notin \ell_Q(w_0)$). If $\alpha \in \ell_Q(w_i)$ held for every $0 \le i < r$, then backward induction from $i = r - 1$ down to $0$ using $\Box$-sensibility ($\alpha \in \ell_Q(w_i)$ and $\Box \alpha \in \ell_Q(w_{i+1}) \implies \Box \alpha \in \ell_Q(w_i)$) would give $\Box \alpha \in \ell_Q(w_0)$, a contradiction. Hence there exists $k \in \{0, \dots, r - 1\}$ with $\alpha \notin \ell_Q(w_k)$, so $\vec{w} \notin \llbracket \Box \alpha \rrbracket^A$.
   - **Case $\psi = \forall \alpha$:** By Part 1, $\{w_0 : \vec{w} \in |A|\} = |Q|$. Because $\ell_Q$ is honest,
     $$\forall \alpha \in \ell_Q(w_0) \iff \forall u \in |Q|,\, \alpha \in \ell_Q(u) \iff \forall \vec{u} \in |A|,\, \alpha \in \ell_Q(u_0) \stackrel{\text{IH}}{\iff} \forall \vec{u} \in |A|,\, \vec{u} \in \llbracket \alpha \rrbracket^A \iff \vec{w} \in \llbracket \forall \alpha \rrbracket^A.$$

This completes the induction. $\square$

### Completion of Proof of Part 2
By Lemma 3.3(1), there exists $w^* \in |Q|$ with $\varphi \notin \ell_Q(w^*)$. By Lemma 3.5(1), choose $\vec{w}^* \in |A|$ with initial coordinate $w^*$. By Lemma 3.5(3), $\vec{w}^* \notin \llbracket \varphi \rrbracket^A$, so the Alexandroff dynamical model $A$ falsifies $\varphi$, proving $\varphi \notin \mathrm{ITL}^e$. Therefore $\mathrm{ITL}^e \subseteq \mathrm{ITL}^m$, and restricting to $\mathcal{L}^\mathrm{I}_\diamond$ immediately yields $\mathrm{ITL}^e_\diamond \subseteq \mathrm{ITL}^m_\diamond$.

Finally, both inclusions are strict: by Theorem 11.9 (p. 29), $\exists p \Rightarrow \diamond p$ (i.e., $(\sim \forall \sim p) \Rightarrow \diamond p \in \mathcal{L}^\mathrm{I}_\diamond$) is valid on every minimal dynamical system, but fails on the $2$-point discrete Alexandroff system $(\{0, 1\}, \mathcal{P}(\{0, 1\}), \mathrm{id})$ with $\llbracket p \rrbracket = \{0\}$ (at point $1$). Thus $\mathrm{ITL}^e \subsetneq \mathrm{ITL}^m$ and $\mathrm{ITL}^e_\diamond \subsetneq \mathrm{ITL}^m_\diamond$. $\square$

---

## 4. Computational Verification

The standalone pure-integer script [verify.py](verify.py) can be run via:

```sh
python3 -B -W error -u verify.py
```

It verifies:
1. Exact integer-scaled geometry, pairwise distinctness, isolation gaps, exact period $2k$, exact $2$-Lipschitz bounds $\|f_X(z)\|_\infty \le 2\|z\|_\infty$ and $\|f_X^{-1}(z)\|_\infty \le 2\|z\|_\infty$, orbit hits into $U = \{p_{k,k}\}$, and separation $B_{1/2}(0, 0) \cap U = \emptyset$ for $(X, f_X)$ on cycles $1 \le k \le 30$.
2. Exhaustive validity of $\varphi_{3.6}$ over all finite Alexandroff dynamical models (all posets, monotone maps, and open valuations) on $n \in \{1, 2, 3\}$ worlds.
3. Exact verification of Lemma 3.2 (Minimal $\Box$-Dichotomy, Local Fixed-Point $\llbracket \Box \alpha \rrbracket = \llbracket \alpha \rrbracket \cap f^{-1}\llbracket \Box \alpha \rrbracket$, and Density) across all open valuations of Fernández-Duque's non-open disconnected Alexandroff minimal system $\mathfrak{m}$ (Figure 7, p. 29) and all finite minimal Alexandroff systems on $n \in \{1, 2, 3\}$ worlds.
4. Explicit finite-quasimodel verification of Lemmas 3.3–3.5 on the $3$-world quasimodel $Q$ of the irrational rotation $(S^1, R_\alpha)$ with $\llbracket p \rrbracket = S^1 \setminus \{0\}$, $\llbracket q \rrbracket = S^1 \setminus \{1/2\}$ (confirming $\Box$-sensibility, $m_{\max}$ leaf collapse, witness loop $L$, and the Down-Shadow Lemma on finite-prefix unwound paths), contrasted against Example 5.6 (Figure 2, p. 14) where non-minimality causes the Down-Shadow Lemma to fail.

## 5. Scope and Non-Claims

- **Proved:** Complete resolution of Question 12.4 (p. 32) in both $\mathcal{L}^\mathrm{I}$ and $\mathcal{L}^\mathrm{I}_\diamond$: $\mathrm{ITL}^e_\diamond \not\subseteq \mathrm{ITL}^r_\diamond$, $\mathrm{ITL}^e \not\subseteq \mathrm{ITL}^r$, $\mathrm{ITL}^e_\diamond \subsetneq \mathrm{ITL}^m_\diamond$, and $\mathrm{ITL}^e \subsetneq \mathrm{ITL}^m$, completing Figure 9 (p. 33).
- **Not claimed:** This target does not address Questions 12.1, 12.2, 12.3, 12.5, or 12.6, does not establish a finite Alexandroff model property for $\mathrm{ITL}^m$ (our Alexandroff countermodel $A$ is countable, not finite), and does not claim that $\mathrm{ITL}^r$ is falsified by a *compact* Poincaré recurrent space (our countermodel $X$ is a countable metric subspace of $\mathbb{R}^2$ with a probability-preserving homeomorphism).
