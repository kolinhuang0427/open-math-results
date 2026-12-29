# Disproof: No Size-Preserving Divide-and-Conquer Analogue of Theorem 7 for Symmetric NFAs (Existential and Unanimous-Output NDCAs)

**Source:** David A. G. Pritchard, *Efficient Divide-and-Conquer Implementations Of Symmetric FSAs*, `arXiv:0708.0580v3` (v1 August 2007, v3 5 August 2010; published in *Journal of Cellular Automata* **5**(6), 481–490, 2010), `fields-jca2.tex` (**§2 `Preliminaries`**, `eq:dca`, `eq:kobe`, `eq:qe`, Theorem 5 [`thm:compose`], Theorem 7 [`thm:main`], and **§5 `Extensions`**, lines 527–534).

> **Verbatim Open Problem (`fields-jca2.tex`, §5 `Extensions`, lines 527–534):**
> *"Finally, the functional composition view of FSAs (e.g., in the proof of Theorem \ref{thm:compose}) also works for nondeterministic automata and probabilistic automata. A result obtained by Feldman et al.\ \cite{FM+08} shows that an analogue of Theorem \ref{thm:main} for probabilistic automata is false, while the nondeterministic version appears to be an open problem."*

> **Theorem 7 (`thm:main`, `fields-jca2.tex`, lines 287–291):**
> *"Given any symmetric FSA $\mathcal{A} = (\Sigma, Q, q_0, f, O, \beta)$, there is a DCA $\mathcal{A}' = (\Sigma, Q', \alpha, c, O, \beta')$ such that $\nu_{\mathcal{A}} = \nu_{\mathcal{A}'}$ and $|Q'| \le |Q|$."*

---

## 1. Complete Model Hierarchy (Existential and Unanimous-Output NDCAs)

Let $\Sigma$ be a finite alphabet, and let $O = \{\mathrm{accept}, \mathrm{reject}\}$.

A **nondeterministic finite-state automaton (NFA)** is a tuple $\mathcal{A} = (\Sigma, Q, q_0, \delta, F)$ with finite state space $Q$, start state $q_0 \in Q$, transition relation $\delta : Q \times \Sigma \to \mathcal{P}(Q)$, and accepting states $F \subseteq Q$. Extended to $\Sigma^+$ in the standard way, $\mathcal{A}$ accepts $L(\mathcal{A}) := \{w \in \Sigma^+ : \delta(q_0, w) \cap F \neq \emptyset\}$ (equivalently computes $\nu_{\mathcal{A}} : \Sigma^+ \to O$ with $\nu_{\mathcal{A}}(w) = \mathrm{accept} \iff w \in L(\mathcal{A})$). It is **symmetric** if $w \in L(\mathcal{A}) \iff w' \in L(\mathcal{A})$ whenever $w'$ is a permutation of $w$, and **complete** if $\delta(q, \sigma) \neq \emptyset$ for all $(q, \sigma) \in Q \times \Sigma$.

To make the refutation completely model-independent, we formalize **every** natural nondeterministic generalization of Pritchard's divide-and-conquer automaton (DCA). A **nondeterministic divide-and-conquer automaton (NDCA)** is a tuple $\mathcal{A}' = (\Sigma, Q', \alpha, c, F')$ with finite state space $Q'$, nondeterministic input map $\alpha : \Sigma \to \mathcal{P}(Q')$, nondeterministic combining map $c : Q' \times Q' \to \mathcal{P}(Q')$ (possibly partial, i.e., $c(q, r) = \emptyset$ is allowed, and possibly non-symmetric, i.e., $c(q, r) \neq c(r, q)$ is allowed), and accepting subset $F' \subseteq Q'$ (equivalently $\beta' : Q' \to O$ with $F' = (\beta')^{-1}(\mathrm{accept})$).

For any full binary parse tree $T$ whose leaves read a word $w \in \Sigma^+$ left-to-right, define $\chi_T(\mathcal{A}') \subseteq Q'$ recursively:
- if $T$ is a single leaf labeled $\sigma \in \Sigma$, then $\chi_T(\mathcal{A}') := \alpha(\sigma)$;
- if $T = (T_L, T_R)$, then $\chi_T(\mathcal{A}') := \bigcup_{q_L \in \chi_{T_L}(\mathcal{A}'),\, q_R \in \chi_{T_R}(\mathcal{A}')} c(q_L, q_R)$.

Define the union-of-splits state set (directly generalizing Pritchard's `eq:dca`) by $\chi_{\mathcal{A}'}(\sigma) := \alpha(\sigma)$ for $\sigma \in \Sigma$, and for $|w| \ge 2$,
$$\chi_{\mathcal{A}'}(w) := \bigcup_{\substack{(u, v) : uv = w \\ u, v \in \Sigma^+}} \bigcup_{\substack{q_u \in \chi_{\mathcal{A}'}(u) \\ q_v \in \chi_{\mathcal{A}'}(v)}} c(q_u, q_v) = \bigcup_{T \text{ parse tree of } w} \chi_T(\mathcal{A}').$$

This gives six acceptance semantics for computing a language $L \subseteq \Sigma^+$ (i.e. $\nu_L : \Sigma^+ \to O$):
- **Model E2 (Existential union-of-splits NDCA):** $w \in L \iff \chi_{\mathcal{A}'}(w) \cap F' \neq \emptyset$ for all $w \in \Sigma^+$. (Equivalently, a context-free grammar in Chomsky Normal Form with nonterminal set $Q'$, start set $F'$, unary rules $q \to \sigma$ for $q \in \alpha(\sigma)$, and binary rules $q \to q_1 q_2$ for $q \in c(q_1, q_2)$.)
- **Model E1 (Existential every-parse-tree NDCA):** for every $w \in \Sigma^+$ and *every* full binary parse tree $T$ of $w$, $\chi_T(\mathcal{A}') \cap F' \neq \emptyset \iff w \in L$. (The standard nondeterministic divide-and-conquer analogue of Pritchard's tree-independence requirement: existential acceptance holds regardless of how the input is divided.)
- **Model K1 (Partial-$c$ union-of-splits `eq:kobe` NDCA):** for every $w \in \Sigma^+$, $|\{\beta'(q^*) : q^* \in \chi_{\mathcal{A}'}(w)\}| = 1$ (`eq:kobe`) and $\mathrm{the.member}(\{\beta'(q^*) : q^* \in \chi_{\mathcal{A}'}(w)\}) = \nu_L(w)$ (`eq:qe`).
- **Model K2 (Every-parse-tree `eq:kobe` NDCA):** for every $w \in \Sigma^+$ and every parse tree $T$ of $w$, $\chi_T(\mathcal{A}') \neq \emptyset$ and $\beta'(q^*) = \nu_L(w)$ for all $q^* \in \chi_T(\mathcal{A}')$.
- **Model K3 (Total-$c$ `eq:kobe` NDCA):** Model K1 with $c(q, r) \neq \emptyset$ for all $q, r \in Q'$.
- **Model K4 (Deterministic DCA):** $|\alpha(\sigma)| = |c(q, r)| = 1$ for all $\sigma, q, r$, with `eq:kobe` + `eq:qe` (including the deterministic Boolean-matrix functional-composition simulation of NFAs).

**Model inclusion chain.** Every Model E1 NDCA computes the same language under Model E2 (if every parse tree $T$ of $w$ satisfies $\chi_T(\mathcal{A}') \cap F' \neq \emptyset \iff w \in L$, then $\bigcup_T \chi_T(\mathcal{A}') \cap F' \neq \emptyset \iff w \in L$). Likewise, every Model K1 NDCA computes the same language under Model E2 (with $F' = (\beta')^{-1}(\mathrm{accept})$, if $w \in L$ then $\chi_{\mathcal{A}'}(w)$ is nonempty and contained in $F'$, so $\chi_{\mathcal{A}'}(w) \cap F' \neq \emptyset$; if $w \notin L$ then $\chi_{\mathcal{A}'}(w) \cap F' = \emptyset$). Moreover $\text{K4} \subseteq \text{K3} \subseteq \text{K1}$ and $\text{K2} \subseteq \text{K1}$. Hence **Model E2 is strictly the most permissive model in the entire hierarchy**:
$$\text{E1} \subseteq \text{E2}, \qquad \text{K4} \subseteq \text{K3} \subseteq \text{K1} \subseteq \text{E2}, \qquad \text{K2} \subseteq \text{K1} \subseteq \text{E2}.$$

**Proposition 0 (Quadratic Upper Bound for Existential NDCAs).** *For every $n$-state NFA $\mathcal{A} = (\Sigma, Q, q_0, \delta, F)$ (symmetric or not), there is a Model E1 (hence also Model E2) existential NDCA $\mathcal{A}'$ accepting $L(\mathcal{A})$ with $|Q'| = |Q|^2 = n^2$ states.*

*Proof.* Set $Q' := Q \times Q$, $\alpha(\sigma) := \{(p, q) \in Q \times Q : q \in \delta(p, \sigma)\}$, $c((p, q), (r, s)) := \{(p, s)\}$ if $q = r$ and $\emptyset$ otherwise, and $F' := \{(q_0, q_f) : q_f \in F\}$. By induction on the structure of any full binary parse tree $T$ of $w \in \Sigma^+$, we have $(p, q) \in \chi_T(\mathcal{A}') \iff q \in \delta(p, w)$ (base case: leaf $\sigma$ is the definition of $\alpha$; inductive step for $T = (T_L, T_R)$ with yields $u, v$: $(p, s) \in \chi_T(\mathcal{A}') \iff \exists q \in Q,\; (p, q) \in \chi_{T_L}(\mathcal{A}') \land (q, s) \in \chi_{T_R}(\mathcal{A}') \iff \exists q \in Q,\; q \in \delta(p, u) \land s \in \delta(q, v) \iff s \in \delta(p, uv)$). Hence $\chi_T(\mathcal{A}') \cap F' \neq \emptyset \iff \delta(q_0, w) \cap F \neq \emptyset \iff w \in L(\mathcal{A})$ for every parse tree $T$ of $w$. (Adding a single non-accepting sink state $q_{\mathrm{dead}}$ with $c(\cdot, \cdot) := \{q_{\mathrm{dead}}\}$ on unmatched pairs makes $c$ total in $|Q|^2 + 1$ states.) $\square$

Thus existential NDCAs never suffer exponential state blowup over NFAs (at most quadratic $|Q|^2$), unlike `eq:kobe` unanimous-output NDCAs (Theorem 2 below, which exhibit a $2^{\Omega(|Q|)}$ blowup). Nevertheless, Theorem 1 shows that the size-preserving bound $|Q'| \le |Q|$ of Pritchard's Theorem 7 **fails unconditionally even for existential NDCAs (Models E1 and E2)** on symmetric NFAs, by a sharp multiplicative factor of $\frac{3}{\log_2 3} \approx 1.8928$.

---

## 2. Main Disproof for Existential NDCAs (Models E2 and E1, Hence All Models)

### Lemma 1 (Moon–Moser Bound, Self-Contained Pure-Integer Proof)
Let $G = (V, E)$ be a finite simple undirected graph on $m = |V| \ge 0$ vertices, and let $f(G)$ denote the number of maximal independent sets of $G$. Then
$$f(G)^3 \le 3^m.$$

*Proof.* First note that $x^3 \le 3^x$ holds for every integer $x \ge 1$: for $x = 1, 2, 3$ we check $1 \le 3$, $8 \le 9$, $27 = 27$; for $x \ge 3$ inductively, since $x + 1 \le \frac{4}{3} x$, we have $27(x + 1)^3 \le 64 x^3 < 81 x^3 = 27 \cdot 3 x^3 \le 27 \cdot 3^{x+1}$, hence $(x + 1)^3 \le 3^{x+1}$.

We now prove $f(G)^3 \le 3^m$ by strong induction on $m = |V| \ge 0$. For $m = 0$, the empty set is the unique maximal independent set, so $f(\emptyset) = 1$ and $1^3 = 1 = 3^0$. For $m \ge 1$, choose a vertex $v \in V$ of minimum degree $d := \deg_G(v)$, and set $N[v] := \{v\} \cup N_G(v)$ and $x := |N[v]| = d + 1 \in \{1, \dots, m\}$. Every maximal independent set $I$ of $G$ intersects $N[v]$ (otherwise $I \cup \{v\}$ would be a strictly larger independent set). For each fixed $u \in N[v]$, every maximal independent set $I$ of $G$ containing $u$ is disjoint from $N_G(u)$, and $I \mapsto I \setminus \{u\}$ injects the maximal independent sets of $G$ containing $u$ into the maximal independent sets of the induced subgraph $G_u := G - N[u]$ (if $I \setminus \{u\}$ were properly contained in an independent set $J$ of $G_u$, then $J \cup \{u\}$ would be an independent set of $G$ strictly containing $I$). Since $v$ has minimum degree $d$, every $u \in N[v]$ satisfies $|V(G_u)| = m - 1 - \deg_G(u) \le m - x$. Letting $M := \max_{u \in N[v]} f(G_u)$, the inductive hypothesis gives $M^3 \le 3^{m - x}$, and $f(G) \le \sum_{u \in N[v]} f(G_u) \le x M$. Hence
$$f(G)^3 \le x^3 M^3 \le x^3 \cdot 3^{m - x} \le 3^x \cdot 3^{m - x} = 3^m. \qquad \square$$

### Theorem 1 (Disproof of $|Q'| \le |Q|$ for All Existential NDCAs on Symmetric NFAs)
For every integer $r \ge 2$, let $\Sigma_r := \{X \subseteq [r] : |X| = \lfloor r/2 \rfloor\}$ (so $|\Sigma_r| = \binom{r}{\lfloor r/2 \rfloor}$), and define the symmetric regular language
$$L_r^\infty := \bigl\{w \in \Sigma_r^+ : w \text{ contains at least two distinct letters}\bigr\}.$$
Then:
1. **Small complete symmetric NFA:** $L_r^\infty$ is accepted by a **complete**, single-start symmetric NFA $\mathcal{A}_r^\infty$ with $|Q| = r + 2$ states.
2. **Universal lower bound for Model E2 (hence Model E1 and Models K1–K4):** Every existential NDCA $\mathcal{A}' = (\Sigma_r, Q', \alpha, c, F')$ accepting $L_r^\infty$ under Model E2 satisfies
   $$3^{|Q'| - 1} \ge \binom{r}{\lfloor r/2 \rfloor}^3.$$
   In particular:
   - $|Q'| \ge r + 3 > r + 2 = |Q(\mathcal{A}_r^\infty)|$ for **all $r \ge 5$**;
   - concrete separations: $r = 5$ ($|\Sigma_5| = 10$) gives $|Q| = 7 < 8 \le |Q'|$; $r = 6$ ($|\Sigma_6| = 20$) gives $|Q| = 8 < 10 \le |Q'|$; $r = 8$ ($|\Sigma_8| = 70$) gives $|Q| = 10 < 13 \le |Q'|$ (already exceeding $|Q|$ by $+2$ even without counting any state in $F'$); $r = 20$ gives $|Q| = 22 < 35 \le |Q'|$;
   - asymptotically, $|Q'| \ge \frac{3}{\log_2 3}\,|Q| - O(\log |Q|) \approx 1.8928\,|Q|$.
3. **Sharpness (matching Model E1 upper bound):** For any positive integers $s_1, \dots, s_d$ with $\prod_{j=1}^d s_j \ge \binom{r}{\lfloor r/2 \rfloor}$, $L_r^\infty$ is accepted by a Model E1 existential NDCA with $1 + \sum_{j=1}^d s_j$ states. In particular, at $r = 5$ ($s_1 = 4, s_2 = 3$), the minimum existential NDCA size for $L_5^\infty$ is **exactly $8$** (vs. $|Q(\mathcal{A}_5^\infty)| = 7$); and for general $r$ ($s_j = 3$), $L_r^\infty$ has a Model E1 NDCA of size $1 + 3\lceil \log_3 \binom{r}{\lfloor r/2 \rfloor} \rceil = (\frac{3}{\log_2 3} + o(1))|Q|$.

*(Remark: The finite length-2 variant $L_r^{(2)} := \{XY \in \Sigma_r^2 : X \neq Y\}$ obeys the exact same lower bound $3^{|Q'|-1} \ge \binom{r}{\lfloor r/2 \rfloor}^3$ and has an incomplete symmetric NFA of $r + 2$ states and complete symmetric NFA of $r + 3$ states, yielding $|Q'| \ge 10 > 9 > 8$ at $r = 6$.)*

*Proof of Theorem 1.*

#### Part 1: Complete $(r + 2)$-State Symmetric NFA $\mathcal{A}_r^\infty$
Set $Q := \{q_0, q_1, \dots, q_r, q_{\mathrm{acc}}\}$ (so $|Q| = r + 2$), start state $q_0$, and accepting set $F := \{q_{\mathrm{acc}}\}$. For every letter $X \in \Sigma_r$, define:
$$\delta(q_0, X) := \{q_0\} \cup \{q_i : i \in X\}, \qquad \delta(q_i, X) := \begin{cases} \{q_i\} & \text{if } i \in X, \\ \{q_i, q_{\mathrm{acc}}\} & \text{if } i \notin X \end{cases}\;\; (i \in [r]), \qquad \delta(q_{\mathrm{acc}}, X) := \{q_{\mathrm{acc}}\}.$$
Every transition set is nonempty (each state has a self-loop), so $\mathcal{A}_r^\infty$ is complete.

We prove by induction on $\ell = |w| \ge 1$ that for every word $w = X_1 X_2 \cdots X_\ell \in \Sigma_r^+$:
1. $q_0 \in \delta(q_0, w)$;
2. for each $i \in [r]$, $q_i \in \delta(q_0, w) \iff \exists s \in \{1, \dots, \ell\},\; i \in X_s$;
3. $q_{\mathrm{acc}} \in \delta(q_0, w) \iff \exists 1 \le s < t \le \ell,\; \exists i \in [r],\; (i \in X_s \land i \notin X_t)$.

For $\ell = 1$ ($w = X_1$), $\delta(q_0, X_1) = \{q_0\} \cup \{q_i : i \in X_1\}$, which satisfies (1)–(3) immediately (no pair $1 \le s < t \le 1$ exists, and $q_{\mathrm{acc}} \notin \delta(q_0, X_1)$). For the inductive step $w' = w X_{\ell+1}$:
- (1) $q_0$ is reachable only from $q_0$, and $q_0 \in \delta(q_0, w)$ gives $q_0 \in \delta(q_0, w')$.
- (2) $q_i \in \delta(q_0, w') \iff (q_0 \in \delta(q_0, w) \land i \in X_{\ell+1}) \lor q_i \in \delta(q_0, w) \iff i \in X_{\ell+1} \lor (\exists s \le \ell,\, i \in X_s)$.
- (3) $q_{\mathrm{acc}} \in \delta(q_0, w') \iff q_{\mathrm{acc}} \in \delta(q_0, w) \lor \exists i \in [r]\,(q_i \in \delta(q_0, w) \land i \notin X_{\ell+1})$, which by (2) and (3) for $w$ is equivalent to $\exists 1 \le s < t \le \ell + 1,\, \exists i \in [r]\,(i \in X_s \land i \notin X_t)$.

Since every $X_s, X_t \in \Sigma_r$ has the same cardinality $|X_s| = |X_t| = \lfloor r/2 \rfloor$ (an antichain/Sperner family), we have $(\exists i \in [r],\, i \in X_s \land i \notin X_t) \iff X_s \not\subseteq X_t \iff X_s \neq X_t$. Therefore $q_{\mathrm{acc}} \in \delta(q_0, w)$ iff $w$ contains two distinct letters $X_s \neq X_t$, i.e., iff $w \in L_r^\infty$. Since membership depends only on the set of occurring letters, $\mathcal{A}_r^\infty$ is symmetric.

#### Part 2: Moon–Moser Lower Bound for Every Model E2 Existential NDCA
Let $\mathcal{A}' = (\Sigma_r, Q', \alpha, c, F')$ accept $L_r^\infty$ under Model E2.
- For every $X \in \Sigma_r$, since $X \notin L_r^\infty$ and $\chi_{\mathcal{A}'}(X) = \alpha(X)$, we have $\alpha(X) \cap F' = \emptyset$.
- Let $Q'_1 := \bigcup_{X \in \Sigma_r} \alpha(X) \subseteq Q' \setminus F'$ and $m := |Q'_1|$. Since $r \ge 2$, $|\Sigma_r| \ge 2$, so $L_r^\infty \neq \emptyset$ and hence $F' \neq \emptyset$. As $Q'_1 \cap F' = \emptyset$, we have $|Q'| \ge |Q'_1| + |F'| \ge m + 1$.
- For every $X \in \Sigma_r$, the length-2 word $XX \notin L_r^\infty$ has the unique partition $(X, X)$ into nonempty substrings, so $\chi_{\mathcal{A}'}(XX) = \bigcup_{a, b \in \alpha(X)} c(a, b)$ is disjoint from $F'$. Thus $c(a, b) \cap F' = \emptyset$ for all $a, b \in \alpha(X)$ (in particular, $c(a, a) \cap F' = \emptyset$ for every $a \in Q'_1$).
- For every pair of distinct letters $X \neq Y$ in $\Sigma_r$, the length-2 word $XY \in L_r^\infty$ has the unique partition $(X, Y)$, so $\chi_{\mathcal{A}'}(XY) \cap F' \neq \emptyset$; hence there exist $a \in \alpha(X)$ and $b \in \alpha(Y)$ with $c(a, b) \cap F' \neq \emptyset$ (necessarily $a \neq b$).

Define the simple undirected graph $H = (Q'_1, E_H)$ on the $m$ vertices of $Q'_1$ by
$$\{a, b\} \in E_H \iff (a \neq b) \land \bigl(c(a, b) \cap F' \neq \emptyset \;\lor\; c(b, a) \cap F' \neq \emptyset\bigr).$$
- **Independent sets:** For every $X \in \Sigma_r$, $\alpha(X)$ is an independent set of $H$ (if $a, b \in \alpha(X)$ had $\{a, b\} \in E_H$, then $c(a, b) \cap F' \neq \emptyset$ or $c(b, a) \cap F' \neq \emptyset$, contradicting $XX \notin L_r^\infty$).
- **Pairwise non-mergeability:** For every $X \neq Y$ in $\Sigma_r$, $\alpha(X) \cup \alpha(Y)$ is *not* an independent set of $H$ (there exist $a \in \alpha(X)$ and $b \in \alpha(Y)$ with $c(a, b) \cap F' \neq \emptyset$, hence $\{a, b\} \in E_H$).

For each $X \in \Sigma_r$, extend the independent set $\alpha(X)$ to a maximal independent set $M(X)$ of $H$. If $X \neq Y$, then $M(X) \neq M(Y)$ (otherwise $\alpha(X) \cup \alpha(Y) \subseteq M(X)$ would be an independent set of $H$, a contradiction). Hence $f(H) \ge |\Sigma_r| = \binom{r}{\lfloor r/2 \rfloor}$. Applying Lemma 1 and $|Q'| - 1 \ge m$ gives
$$3^{|Q'| - 1} \ge 3^m \ge f(H)^3 \ge \binom{r}{\lfloor r/2 \rfloor}^3.$$

**Proof that $|Q'| \ge r + 3 > |Q(\mathcal{A}_r^\infty)|$ for all $r \ge 5$:** We show $\binom{r}{\lfloor r/2 \rfloor}^3 > 3^{r+1}$ for all $r \ge 5$ by induction on $r$.
- *Base $r = 5$:* $\binom{5}{2}^3 = 10^3 = 1000 > 729 = 3^6$.
- *Step $r \to r + 1$ ($r \ge 2$):* If $r = 2k$ ($k \ge 1$), then $\frac{\binom{2k+1}{k}}{\binom{2k}{k}} = \frac{2k+1}{k+1} \ge \frac{3}{2}$; if $r = 2k + 1$ ($k \ge 1$), then $\frac{\binom{2k+2}{k+1}}{\binom{2k+1}{k}} = \frac{2k+2}{k+1} = 2 > \frac{3}{2}$. Thus $\binom{r+1}{\lfloor (r+1)/2 \rfloor}^3 \ge \frac{27}{8} \binom{r}{\lfloor r/2 \rfloor}^3 > 3 \binom{r}{\lfloor r/2 \rfloor}^3 > 3 \cdot 3^{r+1} = 3^{r+2}$.

Hence $3^{|Q'| - 1} > 3^{r+1}$, so $|Q'| - 1 \ge r + 2$, i.e., $|Q'| \ge r + 3 > r + 2 = |Q(\mathcal{A}_r^\infty)|$ for all $r \ge 5$.

Concrete checks:
- $r = 5$: $10^3 = 1000 > 729 = 3^6 \implies m \ge 7$, $|Q'| \ge 8 > 7 = |Q(\mathcal{A}_5^\infty)|$.
- $r = 6$: $20^3 = 8000 > 6561 = 3^8 \implies m \ge 9$, $|Q'| \ge 10 > 8 = |Q(\mathcal{A}_6^\infty)|$.
- $r = 8$: $70^3 = 343{,}000 > 177{,}147 = 3^{11} \implies m \ge 12$, $|Q'| \ge 13 > 10 = |Q(\mathcal{A}_8^\infty)|$ (note $m \ge 12 > 10$ already beats $|Q|$ even if a root combiner outputs directly without a state in $F'$).
- $r = 20$: $\binom{20}{10} = 184{,}756$, $184{,}756^3 > 3^{33} = 177{,}147^3 \implies m \ge 34$, $|Q'| \ge 35 > 22 = |Q(\mathcal{A}_{20}^\infty)|$.

Asymptotically, $\binom{r}{\lfloor r/2 \rfloor} \ge \frac{2^r}{r+1}$ (as the largest of the $r + 1$ binomial coefficients summing to $2^r$), so $3^{|Q'|-1} \ge \frac{2^{3r}}{(r+1)^3}$, giving $|Q'| \ge 1 + \frac{3}{\log_2 3} r - \frac{3}{\log_2 3} \log_2(r + 1) = \frac{3}{\log_2 3}|Q| - O(\log |Q|)$.

#### Part 3: Matching Model E1 Existential NDCA Upper Bound
Given positive integers $s_1, \dots, s_d$ with $\prod_{j=1}^d s_j \ge |\Sigma_r|$, fix an injection $\phi : \Sigma_r \hookrightarrow \prod_{j=1}^d [s_j]$, writing $\phi(X) = (\phi_1(X), \dots, \phi_d(X))$. Set $Q' := \{(j, a) : j \in [d],\, a \in [s_j]\} \sqcup \{q_{\mathrm{acc}}\}$ (so $|Q'| = 1 + \sum_{j=1}^d s_j$) and $F' := \{q_{\mathrm{acc}}\}$. Define:
- $\alpha(X) := \{(j, \phi_j(X)) : j \in [d]\}$;
- $c((j, a), (j, a)) := \{(j, a)\}$ for all $j \in [d], a \in [s_j]$;
- $c((j, a), (j, b)) := \{q_{\mathrm{acc}}\}$ for all $j \in [d]$ and distinct $a \neq b \in [s_j]$;
- $c(q_{\mathrm{acc}}, q) = c(q, q_{\mathrm{acc}}) := \{q_{\mathrm{acc}}\}$ for all $q \in Q'$;
- $c(q_1, q_2) := \emptyset$ on all remaining pairs.

We check by strong induction on the size $|T|$ of any full binary parse tree $T$ of $w \in \Sigma_r^+$ that:
- if $w = X^\ell$ is monochromatic ($w \notin L_r^\infty$), then $\chi_T(\mathcal{A}') = \alpha(X)$ (disjoint from $F'$);
- if $w$ contains at least two distinct letters ($w \in L_r^\infty$), then $q_{\mathrm{acc}} \in \chi_T(\mathcal{A}')$.

Base $|T| = 1$ ($w = X$): $\chi_T(\mathcal{A}') = \alpha(X)$. Inductive step $T = (T_L, T_R)$ ($|T| \ge 2$):
- If $w = X^\ell$, then both $T_L$ and $T_R$ are monochromatic in $X$, so $\chi_{T_L} = \chi_{T_R} = \alpha(X)$, and $c(\alpha(X), \alpha(X)) = \alpha(X)$.
- If $w \in L_r^\infty$, note first that $\chi_{T_L}$ and $\chi_{T_R}$ are always nonempty (by the inductive hypothesis). If $T_L$ or $T_R$ already contains two distinct letters, then $q_{\mathrm{acc}} \in \chi_{T_L}$ or $q_{\mathrm{acc}} \in \chi_{T_R}$, so $c(q_{\mathrm{acc}}, \cdot)$ or $c(\cdot, q_{\mathrm{acc}})$ puts $q_{\mathrm{acc}} \in \chi_T$. Otherwise $T_L$ is monochromatic in some $X$ and $T_R$ is monochromatic in some $Y \neq X$. Since $\phi$ is injective, $\phi_j(X) \neq \phi_j(Y)$ for some $j \in [d]$, giving $q_{\mathrm{acc}} \in c((j, \phi_j(X)), (j, \phi_j(Y))) \subseteq \chi_T$.

Hence $\mathcal{A}'$ accepts $L_r^\infty$ under Model E1 with $1 + \sum_{j=1}^d s_j$ states. Taking $(s_1, s_2) = (4, 3)$ at $r = 5$ ($12 \ge 10$) gives $1 + 4 + 3 = 8$ states (matching Part 2's lower bound $8$ exactly). Taking $s_1 = \dots = s_d = 3$ with $d = \lceil \log_3 \binom{r}{\lfloor r/2 \rfloor} \rceil$ gives $1 + 3\lceil \log_3 \binom{r}{\lfloor r/2 \rfloor} \rceil = (\frac{3}{\log_2 3} + o(1))|Q|$. $\square$

---

## 3. Exponential Disproof ($2^{\Omega(|Q|)}$) for Unanimous-Output (`eq:kobe`) NDCAs (Models K1–K4)

We now show that if one retains Pritchard's unanimous-output condition `eq:kobe` (Models K1–K4, including deterministic functional-composition DCAs), the state blowup escalates from linear ($\ge 1.8928\,|Q|$) to **exponential** ($2^{\Omega(|Q|)}$).

*(Remark on sequential vs. divide-and-conquer asymmetry: Retaining `eq:kobe` compares an existential NFA against a unanimous-output automaton where any rejecting derivation certifies $w \notin L$; sequentially, that asymmetry already forces $|Q'| \ge 2^k - 1$ on $L'_k$ below. Theorem 2 establishes that allowing divide-and-conquer with partial combining relations $c$ still incurs an exponential $2^{\Omega(k)}$ blowup, while Theorem 1 above already ruled out $|Q'| \le |Q|$ under purely existential acceptance without any acceptance asymmetry.)*

### Theorem 2 (Exponential Blowup for Models K1–K4)
For every integer $k \ge 1$, let $\Sigma_k := \{a_1, \dots, a_k\}$ and define
$$L'_k := \{w \in \Sigma_k^+ : \exists i \in [k] \text{ such that } a_i \text{ does not occur in } w\}.$$
Then:
1. $L'_k$ is symmetric, and is computed by a single-start NFA $\mathcal{A}_k$ with $|Q| = k + 1$ states (or a complete single-start NFA $\widetilde{\mathcal{A}}_k$ with $|Q| = k + 2$ states; or a multi-start NFA with $k$ states).
2. Every Model K1 NDCA $\mathcal{A}' = (\Sigma_k, Q', \alpha, c, O, \beta')$ computing $\nu_{L'_k}$ under `eq:dca` + `eq:kobe` + `eq:qe` (even allowing $c(q, r) = \emptyset$; hence also Models K2, K3, K4) satisfies (for all $k \ge 2$)
   $$|Q'| \ge \min_{\lceil k/3 \rceil \le t \le \lfloor 2k/3 \rfloor} \left\lceil \frac{\binom{k}{t}}{k - t + 1} \right\rceil.$$
   In particular, $|Q'| > |Q|$ holds for all $k \ge 8$ (incomplete NFA: $9 < 10$) and all $k \ge 9$ (complete NFA: $11 < 12$; at $k = 10$: $12 < 30$), and asymptotically $|Q'| \ge \frac{1}{k}\binom{k}{\lceil k/3 \rceil} = 2^{\Omega(k)} = 2^{\Omega(|Q|)}$.
3. For every Model K3 (total-$c$ `eq:kobe`) or Model K4 (deterministic) DCA computing $\nu_{L'_k}$, $|Q'| \ge 2^k - 1$ for all $k \ge 1$ (strictly exceeding $k + 2$ for all $k \ge 3$: $5 < 7$).

*Proof.*

#### Part 1: Small Symmetric NFA
Set $Q := \{q_0, q_1, \dots, q_k\}$, start state $q_0$, and accepting states $F := \{q_1, \dots, q_k\}$. For each $j \in [k]$, define
$$\delta(q_0, a_j) := \{q_i : i \in [k] \setminus \{j\}\}, \qquad \delta(q_i, a_j) := \begin{cases} \{q_i\} & \text{if } j \neq i, \\ \emptyset & \text{if } j = i \end{cases} \quad (i \in [k]).$$
By induction on $|w| \ge 1$, for every $w \in \Sigma_k^+$ and every $i \in [k]$, we have $q_i \in \delta(q_0, w) \iff a_i \notin w$ (and $q_0 \notin \delta(q_0, w)$). Therefore $\delta(q_0, w) \cap F \neq \emptyset \iff w \in L'_k$, and $L'_k$ is symmetric. Adding a rejecting sink $q_{\mathrm{dead}}$ with $\delta(q_{\mathrm{dead}}, a_j) := \{q_{\mathrm{dead}}\}$, replacing $\delta(q_i, a_i) = \emptyset$ by $\{q_{\mathrm{dead}}\}$ (and for $k = 1$, $\delta(q_0, a_1) := \{q_{\mathrm{dead}}\}$) yields a complete symmetric NFA $\widetilde{\mathcal{A}}_k$ with $k + 2$ states. (With multiple start states, starting in $F = \{q_1, \dots, q_k\}$ uses $k$ states on $\Sigma_k^+$.)

#### Part 2: Exponential Lower Bound for Model K1 (`eq:dca` + `eq:kobe`) NDCAs
Assume $k \ge 3$ (for $k = 2$, $t = 1$ gives $\lceil 2/2 \rceil = 1$, which holds trivially since $\chi_{\mathcal{A}'}(a_1) \neq \emptyset$). Let $\mathcal{A}' = (\Sigma_k, Q', \alpha, c, O, \beta')$ compute $\nu_{L'_k}$ under Model K1.

For every permutation $\pi \in S_k$, define $W_\pi := a_{\pi(1)} a_{\pi(2)} \cdots a_{\pi(k)} \in \Sigma_k^+$. Since every symbol occurs in $W_\pi$, $W_\pi \notin L'_k$, so $\nu_{L'_k}(W_\pi) = \mathrm{reject}$. By `eq:kobe` and `eq:qe`, $\chi_{\mathcal{A}'}(W_\pi)$ is nonempty and every $q^* \in \chi_{\mathcal{A}'}(W_\pi)$ has $\beta'(q^*) = \mathrm{reject}$.

Unwinding `eq:dca` for a chosen $q^*_\pi \in \chi_{\mathcal{A}'}(W_\pi)$ produces a labeled full binary **derivation tree** $T_\pi$ with $k$ leaves labeled left-to-right by $a_{\pi(1)}, \dots, a_{\pi(k)}$ such that each leaf labeled $\sigma$ carries a state in $\alpha(\sigma)$, each internal node with child states $q_L, q_R$ carries a state in $c(q_L, q_R)$, and the root carries $q^*_\pi$ (with $\beta'(q^*_\pi) = \mathrm{reject}$). Conversely, for *any* valid labeled full binary derivation tree $T$ with yield $W \in \Sigma_k^+$, induction on $|W|$ shows that its root label belongs to $\chi_{\mathcal{A}'}(W)$.

**Balanced-subtree claim:** For $k \ge 3$, every full binary tree $T$ with $k$ leaves contains a node $u$ whose subtree has $t$ leaves with $\lceil k/3 \rceil \le t \le \lfloor 2k/3 \rfloor$.
*Proof:* Start at the root (which has $k > \lfloor 2k/3 \rfloor$ leaves). While the current node has strictly more than $\lfloor 2k/3 \rfloor$ leaves, it is internal (as $k \ge 3 \implies \lfloor 2k/3 \rfloor \ge 2$), so move to a child with the larger number of leaves. When the walk stops at $u$ with $t$ leaves, $t \le \lfloor 2k/3 \rfloor$, and its parent had $p \ge \lfloor 2k/3 \rfloor + 1 > 2k/3$ leaves. Since $u$ is a heavier child, $2t \ge p > 2k/3$, so $t > k/3$, hence $t \ge \lceil k/3 \rceil$. $\square$

For each $\pi \in S_k$, apply the balanced-subtree claim to $T_\pi$ to select a node $u_\pi$ whose yield $y_\pi$ is a contiguous factor of $W_\pi$ of length $t_\pi \in [\lceil k/3 \rceil, \lfloor 2k/3 \rfloor]$. Let $q_\pi \in Q'$ be the label of $u_\pi$, and $S_\pi \subseteq [k]$ be the set of indices of letters in $y_\pi$. Since all letters of $W_\pi$ are distinct, $|S_\pi| = t_\pi < k$ (so $u_\pi$ is not the root), and the leaves of $T_\pi$ outside $u_\pi$'s subtree contain precisely $\{a_i : i \in [k] \setminus S_\pi\}$.

**Injectivity claim:** For any $\pi, \pi' \in S_k$, if $q_\pi = q_{\pi'}$ then $S_\pi = S_{\pi'}$.
*Proof:* Replace the subtree rooted at $u_\pi$ in $T_\pi$ by the subtree rooted at $u_{\pi'}$ from $T_{\pi'}$. Because $q_\pi = q_{\pi'}$, every node in the resulting tree $T'$ still obeys $\alpha$ and $c$, and its root still carries $q^*_\pi$. Let $W' \in \Sigma_k^+$ be the yield of $T'$ (nonempty since $|W'| = k - t_\pi + t_{\pi'} \ge 1$). By soundness of derivation trees, $q^*_\pi \in \chi_{\mathcal{A}'}(W')$. Since $\beta'(q^*_\pi) = \mathrm{reject}$, condition `eq:kobe` forces $W' \notin L'_k$, so every letter of $\Sigma_k$ occurs in $W'$. The letter index set of $W'$ is $([k] \setminus S_\pi) \cup S_{\pi'}$, so $([k] \setminus S_\pi) \cup S_{\pi'} = [k]$, forcing $S_\pi \subseteq S_{\pi'}$. By symmetry, $S_{\pi'} \subseteq S_\pi$, so $S_\pi = S_{\pi'}$. $\square$

Let $\mathcal{F} := \{S_\pi : \pi \in S_k\}$. By injectivity, $|Q'| \ge |\mathcal{F}|$. Each subset $S \subseteq [k]$ of size $t = |S|$ appears as a contiguous block in exactly $(k - t + 1)\,t!\,(k - t)! = \frac{k - t + 1}{\binom{k}{t}}\,k!$ permutations in $S_k$. Summing over $S \in \mathcal{F}$ yields
$$k! \le \sum_{S \in \mathcal{F}} \frac{k - |S| + 1}{\binom{k}{|S|}}\,k! \le |\mathcal{F}| \cdot k! \cdot \max_{\lceil k/3 \rceil \le t \le \lfloor 2k/3 \rfloor} \frac{k - t + 1}{\binom{k}{t}},$$
whence (since $|Q'|$ is an integer and $\lceil \cdot \rceil$ is nondecreasing)
$$|Q'| \ge |\mathcal{F}| \ge \min_{\lceil k/3 \rceil \le t \le \lfloor 2k/3 \rfloor} \left\lceil \frac{\binom{k}{t}}{k - t + 1} \right\rceil.$$
Writing $k = 3m + r$ ($r \in \{0, 1, 2\}$) confirms $k - \lfloor 2k/3 \rfloor = \lceil k/3 \rceil$ identically for all integers $k$, so $\binom{k}{t} \ge \binom{k}{\lceil k/3 \rceil}$ on $[\lceil k/3 \rceil, \lfloor 2k/3 \rfloor]$ and $|Q'| \ge \frac{1}{k}\binom{k}{\lceil k/3 \rceil} = 2^{\Omega(k)}$.

Direct values and induction:
- $k = 8$: $t \in \{3, 4, 5\}$ gives $\lceil 56/6 \rceil = 10, \lceil 70/5 \rceil = 14, \lceil 56/4 \rceil = 14 \implies |Q'| \ge 10 > 9 = |Q(\mathcal{A}_8)|$.
- $k = 9$: $t \in \{3, 4, 5, 6\}$ gives $\lceil 84/7 \rceil = 12, \lceil 126/6 \rceil = 21, \lceil 126/5 \rceil = 26, \lceil 84/4 \rceil = 21 \implies |Q'| \ge 12 > 11 = |Q(\widetilde{\mathcal{A}}_9)|$.
- $k = 10$: $t \in \{4, 5, 6\}$ gives $\lceil 210/7 \rceil = 30, \lceil 252/6 \rceil = 42, \lceil 210/5 \rceil = 42 \implies |Q'| \ge 30 > 12 = |Q(\widetilde{\mathcal{A}}_{10})|$.
- For all $k \ge 10$, $\binom{k}{\lceil k/3 \rceil} > k(k + 2)$ by induction: base $k = 10$ is $210 > 120$; the ratio $\binom{k+1}{\lceil (k+1)/3 \rceil} / \binom{k}{\lceil k/3 \rceil}$ is $(3m+1)/(m+1) \ge 2$ ($k=3m$), $(3m+2)/(2m+1) > 3/2$ ($k=3m+1$), and $(3m+3)/(2m+2) = 3/2$ ($k=3m+2$), always $\ge 3/2$, whereas $\frac{(k+1)(k+3)}{k(k+2)} = (1 + \frac{1}{k})(1 + \frac{1}{k+2})$ is strictly decreasing in $k > 0$ and hence $\le \frac{11 \cdot 13}{10 \cdot 12} = \frac{143}{120} < \frac{3}{2}$ for all $k \ge 10$. Thus $|Q'| > k + 2 = |Q(\widetilde{\mathcal{A}}_k)|$ for all $k \ge 9$.

#### Part 3: Stronger $2^k - 1$ Bound for Models K3–K4 (Total-$c$ `eq:kobe` and Deterministic DCAs)
Suppose $\mathcal{A}'$ computes $\nu_{L'_k}$ under Model K3 (including Model K4). For each nonempty $S \subseteq [k]$, pick $w_S \in \Sigma_k^+$ with alphabet $S$. If $q \in \chi_{\mathcal{A}'}(w_S) \cap \chi_{\mathcal{A}'}(w_T)$ for distinct nonempty $S \neq T$, assume WLOG $S \setminus T \neq \emptyset$.
- If $S = [k]$, then $w_S \notin L'_k$ and $w_T \in L'_k$, so `eq:kobe` forces $\beta'(q) = \mathrm{reject}$ and $\beta'(q) = \mathrm{accept}$, contradiction.
- If $S \subsetneq [k]$, set $y := w_{[k] \setminus S} \in \Sigma_k^+$ and pick $r \in \chi_{\mathcal{A}'}(y)$ (nonempty by `eq:kobe`). By totality of $c$, pick $s \in c(q, r) \subseteq \chi_{\mathcal{A}'}(w_S y) \cap \chi_{\mathcal{A}'}(w_T y)$. Since $w_S y \notin L'_k$ and $w_T y \in L'_k$, `eq:kobe` gives a contradiction.

Thus the $2^k - 1$ nonempty sets $\chi_{\mathcal{A}'}(w_S)$ are pairwise disjoint, so $|Q'| \ge 2^k - 1$. $\square$

### Corollary 3 (Unary-Alphabet Exponential Separation for Models K3–K4)
For any distinct primes $p_1, \dots, p_m$ ($m \ge 1$), the unary (trivially symmetric) language $L_{p_1, \dots, p_m} := \{a^n \in \{a\}^+ : \exists i \in [m],\; p_i \mid n\}$ is accepted by a complete single-start NFA with $1 + \sum_{i=1}^m p_i$ states, whereas every Model K3 or Model K4 DCA computing $\nu_{L_{p_1, \dots, p_m}}$ satisfies $|Q'| \ge P := \prod_{i=1}^m p_i$.

*Proof.* The complete NFA has start state $q_0$ and disjoint directed cycles $C_i$ of length $p_i$ with vertices $(i, 0), \dots, (i, p_i - 1)$, transitions $\delta(q_0, a) = \{(i, 1 \bmod p_i) : i \in [m]\}$ and $\delta((i, r), a) = \{(i, (r+1) \bmod p_i)\}$, and $F = \{(i, 0) : i \in [m]\}$. For any $1 \le x < y \le P$, pick $i \in [m]$ with $x \not\equiv y \pmod{p_i}$, and by CRT choose $d \ge 1$ with $d \equiv -x \pmod{p_i}$ and $d \equiv 1 - y \pmod{p_j}$ for all $j \neq i$. Then $a^{x+d} \in L_{p_1, \dots, p_m}$ while $a^{y+d} \notin L_{p_1, \dots, p_m}$. By totality of $c$ and `eq:kobe`, $\chi_{\mathcal{A}'}(a^x) \cap \chi_{\mathcal{A}'}(a^y) = \emptyset$, so $|Q'| \ge P$. Examples: $(3, 5)$ gives $9 < 15$; $(2, 3, 5)$ gives $11 < 30$; the first $m$ primes give $|Q| = \Theta(m^2 \log m)$ vs. $|Q'| \ge 2^{\Omega(\sqrt{|Q| \log |Q|})}$. $\square$

---

## 4. Computational Verification

Run:
```bash
.venv/bin/python -B -W error -u targets/pritchard-0708.0580-symmetric-ndca/verify.py
```
The pure-stdlib, zero-float, zero-div, zero-pow, zero-bitop, AST-audited script verifies:
1. **Proposition 0:** $|Q'|=|Q|^2$ relational-composition Model E1 NDCA verified across all parse trees up to length $4$ on both a non-symmetric 3-state NFA and $\mathcal{A}_3^\infty$.
2. **Lemma 1 (Moon–Moser):** Exhaustive verification of $f(G)^3 \le 3^m$ over all $1{,}100$ labeled simple graphs on $m = 0 \dots 5$ vertices, plus $x^3 \le 3^x$ ($x = 1 \dots 50$) and $27(x+1)^3 < 81 x^3$ ($x = 3 \dots 50$).
3. **Theorem 1 ($L_r^\infty$, Models E2 & E1):** Completeness and exact reachable state-set invariant of $\mathcal{A}_r^\infty$ (exhaustive on $r = 2, 3$ lengths $1 \dots 4$ and $r = 4$ lengths $1 \dots 3$; all length-$1, 2$ words and multi-letter checks on $r = 5, 6$); exact pure-integer lower bounds $3^{|Q'|-1} \ge \binom{r}{\lfloor r/2 \rfloor}^3 > 3^{r+1}$ for $r = 5 \dots 30$ and inductive step $8 \cdot \mathrm{next}^3 \ge 27 \cdot \mathrm{cur}^3$ for $r = 2 \dots 30$; exact Model E1 matching upper bounds ($6$ states at $r = 4$ on all parse trees of lengths $1 \dots 4$; $8$ states at $r = 5$ on all $2{,}110$ parse trees of lengths $1 \dots 3$ plus length-$4$ checks).
4. **Theorem 2 ($L'_k$, Models K1–K4) & Corollary 3:** Exact reachability state-set invariant for both $\mathcal{A}_k$ and $\widetilde{\mathcal{A}}_k$ ($k = 1, 2, 3$ exhaustive lengths $1 \dots 4$; $k = 4$ exhaustive lengths $1 \dots 3$; $k = 8, 9, 10$ full/reversed/single-missing/multi-letter checks); balanced-subtree check across all Catalan profiles for $k = 3 \dots 10$; swap injectivity ($k = 5$); exact permutation-contiguity counting ($k = 5, 6$); exact Pascal-triangle lower bounds ($k = 8 \dots 20$) and induction ratios; exact Myhill–Nerode index $2^k - 1$ for $L'_k$ ($k = 1 \dots 6$); and unary corollary NFA + CRT distinguishers for $(3, 5)$ and $(2, 3, 5)$.
