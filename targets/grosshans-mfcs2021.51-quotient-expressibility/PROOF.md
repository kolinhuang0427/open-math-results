# Resolution of Grosshans (MFCS 2021.51) §6: Equivalence of the Stronger and Weaker Quotient-Expressibility Conditions

- **Target:** `grosshans-mfcs2021.51-quotient-expressibility`
- **Source:** Nathan Grosshans, *"A Note on the Join of Varieties of Monoids with $\mathbf{LI}$"*, *LIPIcs.MFCS.2021.51*, vol. 202, pp. 51:1–51:16 (`doi:10.4230/LIPIcs.MFCS.2021.51`; `arXiv:2103.15659v3`), Section 5 (p. 51:11, Proposition 12) and Section 6 (p. 51:13).
- **Verdict:** **AFFIRMATIVE (SOLVED).** Proposition 12 can be refined to the stronger quotient-expressibility condition **(S)**: for *every* variety of finite monoids $\mathbf{V}$, the weaker quotient-expressibility condition **(W)** implies **(S)**, so Criterion (A), **(W)**, and **(S)** are all equivalent.
- **Verification script:** `verify.py` (exact, deterministic, zero-float; verified under `.venv/bin/python -B -W error -u`).
- **Date:** 2026-12-30.

---

## 1. Preliminaries and Exact Statements

We follow the definitions of Grosshans (`arXiv:2103.15659v3`, §§2–5) verbatim.

- All alphabets are **finite** (note: we allow $\Sigma = \emptyset$ and verify all steps work whether or not alphabets are required to be non-empty). For an alphabet $\Sigma$, $\Sigma^*$ is the free monoid on $\Sigma$ with empty word $\varepsilon$, $\Sigma^+ = \Sigma^* \setminus \{\varepsilon\}$, $|w|$ denotes the length of $w \in \Sigma^*$, and $\Sigma^n = \{w \in \Sigma^* : |w| = n\}$ for $n \in \mathbb{N} = \{0, 1, 2, \dots\}$. (Every proof below also holds unchanged if $\mathbb{N}$ denotes $\mathbb{N}_{>0}$.)
- For a language $L \subseteq \Sigma^*$ and words $u, v \in \Sigma^*$, the *two-sided quotient* is
  $$u^{-1} L v^{-1} := \{w \in \Sigma^* : u w v \in L\}.$$
  We use the standard shorthands $u^{-1} L := u^{-1} L \varepsilon^{-1} = \{w \in \Sigma^* : u w \in L\}$ and $L v^{-1} := \varepsilon^{-1} L v^{-1} = \{w \in \Sigma^* : w v \in L\}$.
- A *variety of finite monoids* (resp. *semigroups*) is a non-empty class of finite monoids (resp. semigroups) closed under finite Cartesian products and monoid (resp. semigroup) division, where $T$ *divides* $S$ if $T$ is a homomorphic image of a submonoid (resp. subsemigroup) of $S$. Monoid morphisms preserve both multiplication and the identity element $1$.
- A *stamp* is a surjective monoid morphism $\varphi : \Sigma^* \to M$ onto a finite monoid $M$. A language $L \subseteq \Sigma^*$ is *recognized* by a monoid morphism $\mu : \Sigma^* \to M$ if $L = \mu^{-1}(P)$ for some $P \subseteq M$. Its *syntactic congruence* $\sim_L$ on $\Sigma^*$ is defined by $u \sim_L v \iff (\forall \alpha, \beta \in \Sigma^*,\; \alpha u \beta \in L \iff \alpha v \beta \in L)$, and its *syntactic monoid* is $M(L) := \Sigma^* / {\sim_L}$.
- For a variety of finite monoids $\mathbf{V}$, $\mathcal{L}(\mathbf{V})$ is the associated variety of regular languages: for every finite alphabet $\Sigma$, $\mathcal{L}(\mathbf{V})(\Sigma)$ consists of all languages $L \subseteq \Sigma^*$ with $M(L) \in \mathbf{V}$. Equivalently, $L \in \mathcal{L}(\mathbf{V})(\Sigma)$ if and only if $L$ is recognized by some monoid morphism $\mu : \Sigma^* \to M$ with $M \in \mathbf{V}$:
  - ($\Rightarrow$) Take the syntactic morphism $\eta_L : \Sigma^* \to M(L)$.
  - ($\Leftarrow$) If $L = \mu^{-1}(P)$ with $M \in \mathbf{V}$, then $M_0 := \mu(\Sigma^*)$ is a submonoid of $M$. Whenever $\mu(s_1) = \mu(s_2)$, for all $\alpha, \beta \in \Sigma^*$ we have $\mu(\alpha s_1 \beta) = \mu(\alpha s_2 \beta)$, so $\alpha s_1 \beta \in L \iff \alpha s_2 \beta \in L$, i.e. $s_1 \sim_L s_2$. Hence $\mu(s) \mapsto [s]_{\sim_L}$ is a well-defined surjective monoid morphism $M_0 \to M(L)$, so $M(L)$ divides $M$ and therefore $M(L) \in \mathbf{V}$.
- In particular, by Eilenberg's correspondence, for every variety of finite monoids $\mathbf{V}$, $\mathcal{L}(\mathbf{V})$ is closed under Boolean operations, quotients, and inverses of **all** monoid morphisms $h : \Gamma^* \to \Sigma^*$ (including erasing morphisms that send some letters to $\varepsilon$).
- $\mathbf{LI}$ denotes the variety of finite locally trivial semigroups (defined by the pseudoidentity $x^\omega y x^\omega = x^\omega$). For any finite alphabet $\Sigma$, $\mathcal{L}(\mathbf{LI})(\Sigma)$ consists of all languages of the form $U \Sigma^* V \cup W$ with $U, V, W \subseteq \Sigma^*$ finite (Grosshans §2). Given a variety of finite monoids $\mathbf{V}$, $\mathbf{V} \vee \mathbf{LI}$ is the least variety of finite semigroups containing $\mathbf{V} \cup \mathbf{LI}$, and by Grosshans Proposition 2 (`ptn:V_join_LI_ne-variety`), $\mathcal{L}(\mathbf{V} \vee \mathbf{LI})(\Sigma)$ is the Boolean closure of $\mathcal{L}(\mathbf{V})(\Sigma) \cup \mathcal{L}(\mathbf{LI})(\Sigma)$ for every finite alphabet $\Sigma$.

The verbatim question of Grosshans (MFCS 2021.51, §6) asks whether Proposition 12 can be refined by replacing the weaker condition **(W)** with the stronger condition **(S)** below:

- **Criterion (A):** For every finite alphabet $\Sigma$, every $L \in \mathcal{L}(\mathbf{V})(\Sigma)$, and all $x, y \in \Sigma^*$, we have $x L y \in \mathcal{L}(\mathbf{V} \vee \mathbf{LI})(\Sigma)$.
- **Condition (W):** For every finite alphabet $\Sigma$, every $L \in \mathcal{L}(\mathbf{V})(\Sigma)$, and all $x, y \in \Sigma^*$, there exist $k, l \in \mathbb{N}$ such that for all $u \in \Sigma^k$ and $v \in \Sigma^l$, there exists $K \in \mathcal{L}(\mathbf{V})(\Sigma)$ verifying
  $$u^{-1} L v^{-1} = (x u)^{-1} K (v y)^{-1}.$$
- **Condition (S):** For every finite alphabet $\Sigma$, every $L \in \mathcal{L}(\mathbf{V})(\Sigma)$, and all $x, y \in \Sigma^*$, there exists $K \in \mathcal{L}(\mathbf{V})(\Sigma)$ verifying
  $$L = x^{-1} K y^{-1}.$$

---

## 2. Main Theorem and Proof

### Lemma 1 (Single-letter quotient expressibility from (W))

Let $\mathbf{V}$ be a variety of finite monoids satisfying **(W)**. Then for every finite alphabet $\Sigma$, every $L \in \mathcal{L}(\mathbf{V})(\Sigma)$, and every letter $a \in \Sigma$, there exist languages $K_L, K_R \in \mathcal{L}(\mathbf{V})(\Sigma)$ such that
$$L = a^{-1} K_L \qquad \text{and} \qquad L = K_R a^{-1}.$$

#### Proof

Fix a finite alphabet $\Sigma$, a language $L \in \mathcal{L}(\mathbf{V})(\Sigma)$, and a letter $a \in \Sigma$. (If $\Sigma = \emptyset$, the statement is vacuous because no $a \in \Sigma$ exists.)

Choose a fresh letter $c \notin \Sigma$ and set $\Gamma := \Sigma \cup \{c\}$, which is a finite alphabet. Define the (erasing) monoid morphism $\pi : \Gamma^* \to \Sigma^*$ on generators by
$$\pi(c) := \varepsilon, \qquad \pi(b) := b \quad (b \in \Sigma),$$
and define $L' := \pi^{-1}(L) \subseteq \Gamma^*$.

We verify directly that $L' \in \mathcal{L}(\mathbf{V})(\Gamma)$. Since $L \in \mathcal{L}(\mathbf{V})(\Sigma)$, there exist a finite monoid $M \in \mathbf{V}$, a monoid morphism $\mu : \Sigma^* \to M$, and a subset $P \subseteq M$ with $L = \mu^{-1}(P)$. Then $\mu' := \mu \circ \pi : \Gamma^* \to M$ is a monoid morphism (sending $c \mapsto 1_M$ and $b \mapsto \mu(b)$ for $b \in \Sigma$) satisfying $(\mu')^{-1}(P) = \pi^{-1}(\mu^{-1}(P)) = L'$. Hence $M(L')$ divides $M \in \mathbf{V}$, so $L' \in \mathcal{L}(\mathbf{V})(\Gamma)$.

**Part 1: Construction of $K_L$.**
Apply **(W)** to the finite alphabet $\Gamma$, the language $L' \in \mathcal{L}(\mathbf{V})(\Gamma)$, and the words $x := a \in \Gamma^*$ and $y := \varepsilon \in \Gamma^*$. We obtain integers $k, l \in \mathbb{N}$ such that for all $u \in \Gamma^k$ and $v \in \Gamma^l$, there exists $K \in \mathcal{L}(\mathbf{V})(\Gamma)$ satisfying $u^{-1} L' v^{-1} = (a u)^{-1} K (v \varepsilon)^{-1}$. Specializing to the single pair $u := c^k \in \Gamma^k$ and $v := c^l \in \Gamma^l$ (with the convention $c^0 = \varepsilon \in \Gamma^0$), we obtain a language $K' \in \mathcal{L}(\mathbf{V})(\Gamma)$ such that
$$(c^k)^{-1} L' (c^l)^{-1} = (a c^k)^{-1} K' (c^l)^{-1}. \tag{1}$$

Define the (non-erasing) monoid morphism $f : \Sigma^* \to \Gamma^*$ on generators by
$$f(a) := a c^k, \qquad f(b) := b \quad (b \in \Sigma \setminus \{a\}),$$
and define
$$K_L := f^{-1}\!\bigl(K' (c^l)^{-1}\bigr) = \{s \in \Sigma^* : f(s) c^l \in K'\} \subseteq \Sigma^*.$$

*Step 1a ($K_L \in \mathcal{L}(\mathbf{V})(\Sigma)$).* Since $K' \in \mathcal{L}(\mathbf{V})(\Gamma)$, there exist $N \in \mathbf{V}$, a monoid morphism $\nu : \Gamma^* \to N$, and $Q \subseteq N$ such that $K' = \nu^{-1}(Q)$. Let $\rho := \nu \circ f : \Sigma^* \to N$ (a monoid morphism, sending $a \mapsto \nu(a)\nu(c)^k$ and $b \mapsto \nu(b)$ for $b \in \Sigma \setminus \{a\}$), and put $Q_1 := \{t \in N : t \, \nu(c^l) \in Q\} \subseteq N$. For every $s \in \Sigma^*$,
$$s \in K_L \iff f(s) c^l \in K' \iff \nu(f(s) c^l) \in Q \iff \rho(s) \, \nu(c^l) \in Q \iff \rho(s) \in Q_1,$$
so $K_L = \rho^{-1}(Q_1)$. Thus $K_L$ is recognized by $\rho : \Sigma^* \to N$ with $N \in \mathbf{V}$, so $M(K_L)$ divides the submonoid $\rho(\Sigma^*) \le N$, yielding $M(K_L) \in \mathbf{V}$ and hence $K_L \in \mathcal{L}(\mathbf{V})(\Sigma)$. (Equivalently, $\mathcal{L}(\mathbf{V})$ is closed under quotients and inverses of monoid morphisms.)

*Step 1b ($L = a^{-1} K_L$).* Both $\pi \circ f$ and $\mathrm{id}_{\Sigma^*}$ are monoid morphisms $\Sigma^* \to \Sigma^*$, and on generators we have
$$\pi(f(a)) = \pi(a c^k) = \pi(a)\,\pi(c)^k = a \varepsilon^k = a, \qquad \pi(f(b)) = \pi(b) = b \quad (b \in \Sigma \setminus \{a\}).$$
Therefore $\pi \circ f = \mathrm{id}_{\Sigma^*}$, and hence for every $w \in \Sigma^*$,
$$\pi\!\bigl(c^k f(w) c^l\bigr) = \pi(c)^k \, \pi(f(w)) \, \pi(c)^l = \varepsilon^k \cdot w \cdot \varepsilon^l = w.$$
Furthermore, since $f$ is a monoid morphism, $f(a w) = f(a) f(w) = a c^k f(w)$ and $f(w) \in \Gamma^*$ for every $w \in \Sigma^*$. Consequently, for every $w \in \Sigma^*$:
$$\begin{aligned}
w \in a^{-1} K_L
&\iff a w \in K_L \\
&\iff f(a w) c^l \in K' && \text{(definition of $K_L$)} \\
&\iff a c^k f(w) c^l \in K' && \text{(since $f(aw) = a c^k f(w)$)} \\
&\iff f(w) \in (a c^k)^{-1} K' (c^l)^{-1} && \text{(definition of quotient)} \\
&\iff f(w) \in (c^k)^{-1} L' (c^l)^{-1} && \text{(by (1), since $f(w) \in \Gamma^*$)} \\
&\iff c^k f(w) c^l \in L' = \pi^{-1}(L) && \text{(definitions of quotient and $L'$)} \\
&\iff \pi\!\bigl(c^k f(w) c^l\bigr) \in L \\
&\iff w \in L && \text{(since $\pi(c^k f(w) c^l) = w$).}
\end{aligned}$$
Thus $L = a^{-1} K_L$.

**Part 2: Construction of $K_R$.**
Apply **(W)** to the same $\Gamma$ and $L' \in \mathcal{L}(\mathbf{V})(\Gamma)$ with $x := \varepsilon \in \Gamma^*$ and $y := a \in \Gamma^*$. We obtain $k', l' \in \mathbb{N}$ and, specializing to $u := c^{k'} \in \Gamma^{k'}$ and $v := c^{l'} \in \Gamma^{l'}$, a language $K'' \in \mathcal{L}(\mathbf{V})(\Gamma)$ verifying
$$(c^{k'})^{-1} L' (c^{l'})^{-1} = (c^{k'})^{-1} K'' (c^{l'} a)^{-1}. \tag{2}$$

Define the monoid morphism $g : \Sigma^* \to \Gamma^*$ on generators by
$$g(a) := c^{l'} a, \qquad g(b) := b \quad (b \in \Sigma \setminus \{a\}),$$
and define
$$K_R := g^{-1}\!\bigl((c^{k'})^{-1} K''\bigr) = \{s \in \Sigma^* : c^{k'} g(s) \in K''\} \subseteq \Sigma^*.$$

*Step 2a ($K_R \in \mathcal{L}(\mathbf{V})(\Sigma)$).* Writing $K'' = \nu^{-1}(Q)$ for a monoid morphism $\nu : \Gamma^* \to N$ with $N \in \mathbf{V}$ and $Q \subseteq N$, we have $K_R = (\nu \circ g)^{-1}(Q_2)$ where $Q_2 := \{t \in N : \nu(c^{k'})\, t \in Q\} \subseteq N$. Since $\nu \circ g : \Sigma^* \to N$ is a monoid morphism, $M(K_R)$ divides $N \in \mathbf{V}$, so $K_R \in \mathcal{L}(\mathbf{V})(\Sigma)$.

*Step 2b ($L = K_R a^{-1}$).* On generators, $\pi(g(a)) = \pi(c^{l'} a) = \varepsilon^{l'} a = a$ and $\pi(g(b)) = b$ for all $b \in \Sigma \setminus \{a\}$, so $\pi \circ g = \mathrm{id}_{\Sigma^*}$ and $\pi(c^{k'} g(w) c^{l'}) = w$ for every $w \in \Sigma^*$. Since $g(w a) = g(w) g(a) = g(w) c^{l'} a$ and $g(w) \in \Gamma^*$, for every $w \in \Sigma^*$:
$$\begin{aligned}
w \in K_R a^{-1}
&\iff w a \in K_R \\
&\iff c^{k'} g(w a) \in K'' \\
&\iff c^{k'} g(w) c^{l'} a \in K'' \\
&\iff g(w) \in (c^{k'})^{-1} K'' (c^{l'} a)^{-1} \\
&\iff g(w) \in (c^{k'})^{-1} L' (c^{l'})^{-1} && \text{(by (2))} \\
&\iff c^{k'} g(w) c^{l'} \in L' = \pi^{-1}(L) \\
&\iff \pi\!\bigl(c^{k'} g(w) c^{l'}\bigr) \in L \\
&\iff w \in L.
\end{aligned}$$
Thus $L = K_R a^{-1}$. $\blacksquare$

*(Remark on intuition: lifting $L$ via the erasing map $\pi(c)=\varepsilon$ makes $c$ invisible to $L'$, so **(W)** with $u=c^k, v=c^l$ separates the inserted letter $a$ from the rest of the word by a block $c^k$. Instead of trying to erase that padding—which fails directly—the morphism $f(a) = a c^k$ inserts $c^k$ after every occurrence of $a$, which puts $f(aw) = a c^k f(w)$ directly in the domain of $(a c^k)^{-1} K' (c^l)^{-1}$ while remaining invisible to $L'$.)*

---

### Theorem 2 (Refinement of Grosshans Proposition 12)

Let $\mathbf{V}$ be a variety of finite monoids. The following are equivalent:

1. $\mathbf{V}$ satisfies **Criterion (A)**: for every finite alphabet $\Sigma$, every $L \in \mathcal{L}(\mathbf{V})(\Sigma)$, and all $x, y \in \Sigma^*$, we have $x L y \in \mathcal{L}(\mathbf{V} \vee \mathbf{LI})(\Sigma)$.
2. $\mathbf{V}$ satisfies **(W)**: for every finite alphabet $\Sigma$, every $L \in \mathcal{L}(\mathbf{V})(\Sigma)$, and all $x, y \in \Sigma^*$, there exist $k, l \in \mathbb{N}$ such that for all $u \in \Sigma^k$ and $v \in \Sigma^l$, there exists $K \in \mathcal{L}(\mathbf{V})(\Sigma)$ verifying $u^{-1} L v^{-1} = (x u)^{-1} K (v y)^{-1}$.
3. $\mathbf{V}$ satisfies **(S)**: for every finite alphabet $\Sigma$, every $L \in \mathcal{L}(\mathbf{V})(\Sigma)$, and all $x, y \in \Sigma^*$, there exists $K \in \mathcal{L}(\mathbf{V})(\Sigma)$ verifying $L = x^{-1} K y^{-1}$.

In particular, combining with Grosshans Proposition 8 (`ptn:Essentially-V-V_join_LI`), the *ne*-variety of stamps $\mathbf{E}\mathbf{V}$ of essentially-$\mathbf{V}$ stamps coincides with $\langle \mathbf{V} \vee \mathbf{LI} \rangle_{\mathit{ne}}$ if and only if $\mathbf{V}$ satisfies **(S)** (equivalently, the single-letter quotient condition of Lemma 1).

#### Proof

- **$(1) \Rightarrow (2)$:** This is the forward direction of Grosshans Proposition 12. For completeness: given a finite alphabet $\Sigma$, $L \in \mathcal{L}(\mathbf{V})(\Sigma)$, and $x, y \in \Sigma^*$, we have $x L y \in \mathcal{L}(\mathbf{V} \vee \mathbf{LI})(\Sigma)$. By Grosshans Proposition 2, $x L y$ lies in the Boolean closure of $\mathcal{L}(\mathbf{V})(\Sigma) \cup \mathcal{L}(\mathbf{LI})(\Sigma)$. Expanding in disjunctive normal form and merging the literals from each Boolean-closed class $\mathcal{L}(\mathbf{V})(\Sigma)$ and $\mathcal{L}(\mathbf{LI})(\Sigma)$ gives
  $$x L y = \bigcup_{i=1}^{m} (K_i \cap R_i)$$
  for some $m \ge 0$, $K_i \in \mathcal{L}(\mathbf{V})(\Sigma)$, and $R_i \in \mathcal{L}(\mathbf{LI})(\Sigma)$. (If $m = 0$, $x L y = \emptyset$ and we may take $k = l = 1$ and $K = \emptyset \in \mathcal{L}(\mathbf{V})(\Sigma)$.) Write each $R_i = U_i \Sigma^* V_i \cup W_i$ with $U_i, V_i, W_i \subseteq \Sigma^*$ finite, and choose $k = l \in \mathbb{N}$ strictly greater than the length of every word occurring in $\bigcup_{i=1}^m (U_i \cup V_i \cup W_i)$ (taking $k = l = 1$ if this union is empty). Fix any $u \in \Sigma^k$ and $v \in \Sigma^l$, and let $w \in \Sigma^*$. Since $|x u w v y| \ge k + l > |t|$ for all $t \in W_i$, we have $x u w v y \notin W_i$. Moreover, since $|p| < k \le |x u|$ for all $p \in U_i$ and $|q| < l \le |v y|$ for all $q \in V_i$, we have $x u w v y \in U_i \Sigma^* V_i$ if and only if $x u \in U_i \Sigma^*$ and $v y \in \Sigma^* V_i$ (a condition independent of $w$). Letting $I_{u,v} := \{i \in \{1, \dots, m\} : x u \in U_i \Sigma^* \text{ and } v y \in \Sigma^* V_i\}$ and setting $K_{u,v} := \bigcup_{i \in I_{u,v}} K_i \in \mathcal{L}(\mathbf{V})(\Sigma)$, we obtain for every $w \in \Sigma^*$:
  $$w \in u^{-1} L v^{-1} \iff u w v \in L \iff x u w v y \in x L y \iff \exists i \in I_{u,v},\; x u w v y \in K_i \iff w \in (x u)^{-1} K_{u,v} (v y)^{-1}.$$

- **$(2) \Rightarrow (3)$:** Assume **(W)** holds for $\mathbf{V}$. We prove by induction on $n := |x| + |y| \ge 0$ that for every finite alphabet $\Sigma$, every $L \in \mathcal{L}(\mathbf{V})(\Sigma)$, and all $x, y \in \Sigma^*$ with $|x| + |y| = n$, there exists $K \in \mathcal{L}(\mathbf{V})(\Sigma)$ with $L = x^{-1} K y^{-1}$.
  - *Base case ($n = 0$):* Then $x = y = \varepsilon$. Take $K := L \in \mathcal{L}(\mathbf{V})(\Sigma)$; then $\varepsilon^{-1} K \varepsilon^{-1} = \{w \in \Sigma^* : \varepsilon w \varepsilon \in K\} = L$. (This also covers $\Sigma = \emptyset$, where $\Sigma^* = \{\varepsilon\}$.)
  - *Inductive step ($n \ge 1$):*
    - *Case 1 ($|x| \ge 1$):* Write $x = x' a$ with $x' \in \Sigma^*$ and $a \in \Sigma$. By Lemma 1 applied to $(\Sigma, L, a)$, there exists $K_1 \in \mathcal{L}(\mathbf{V})(\Sigma)$ such that $L = a^{-1} K_1$. Since $|x'| + |y| = n - 1$, the induction hypothesis applied to $(\Sigma, K_1, x', y)$ yields $K \in \mathcal{L}(\mathbf{V})(\Sigma)$ such that $K_1 = (x')^{-1} K y^{-1}$. Then for every $w \in \Sigma^*$,
      $$w \in x^{-1} K y^{-1} \iff x' a w y \in K \iff a w \in (x')^{-1} K y^{-1} = K_1 \iff w \in a^{-1} K_1 = L,$$
      so $L = x^{-1} K y^{-1}$.
    - *Case 2 ($|x| = 0$ and $|y| \ge 1$):* Write $y = a y'$ with $a \in \Sigma$ and $y' \in \Sigma^*$. By Lemma 1 applied to $(\Sigma, L, a)$, there exists $K_1 \in \mathcal{L}(\mathbf{V})(\Sigma)$ such that $L = K_1 a^{-1}$. Since $|\varepsilon| + |y'| = n - 1$, the induction hypothesis applied to $(\Sigma, K_1, \varepsilon, y')$ yields $K \in \mathcal{L}(\mathbf{V})(\Sigma)$ such that $K_1 = \varepsilon^{-1} K (y')^{-1} = K (y')^{-1}$. Then for every $w \in \Sigma^*$,
      $$w \in \varepsilon^{-1} K y^{-1} \iff w a y' \in K \iff w a \in K (y')^{-1} = K_1 \iff w \in K_1 a^{-1} = L,$$
      so $L = x^{-1} K y^{-1}$.

- **$(3) \Rightarrow (1)$:** Given a finite alphabet $\Sigma$, $L \in \mathcal{L}(\mathbf{V})(\Sigma)$, and $x, y \in \Sigma^*$, choose $K \in \mathcal{L}(\mathbf{V})(\Sigma)$ with $L = x^{-1} K y^{-1}$. For every $z \in \Sigma^*$,
  $$z \in K \cap x \Sigma^* y \iff (\exists w \in \Sigma^*,\; z = x w y \text{ and } x w y \in K) \iff (\exists w \in x^{-1} K y^{-1} = L,\; z = x w y) \iff z \in x L y,$$
  so $x L y = K \cap x \Sigma^* y$. Since $x \Sigma^* y \in \mathcal{L}(\mathbf{LI})(\Sigma)$ (taking $U = \{x\}, V = \{y\}, W = \emptyset$) and $\mathcal{L}(\mathbf{V} \vee \mathbf{LI})(\Sigma)$ is the Boolean closure of $\mathcal{L}(\mathbf{V})(\Sigma) \cup \mathcal{L}(\mathbf{LI})(\Sigma)$, we have $x L y \in \mathcal{L}(\mathbf{V} \vee \mathbf{LI})(\Sigma)$.

*(Note: $(3) \Rightarrow (2)$ also holds directly in one line: given $K$ with $L = x^{-1} K y^{-1}$, for any $k, l \in \mathbb{N}$ and all $u \in \Sigma^k, v \in \Sigma^l$, taking the same $K$ gives $(xu)^{-1} K (vy)^{-1} = u^{-1}(x^{-1} K y^{-1})v^{-1} = u^{-1} L v^{-1}$.)* $\blacksquare$

---

## 3. Immediate Algebraic Consequences

### Corollary 3 (Simultaneous finite-monoid form and locally finite collapse)

Let $\mathbf{V}$ be a variety of finite monoids. Then $\mathbf{V}$ satisfies **(S)** (equivalently Criterion (A) or **(W)**) if and only if for every finite alphabet $\Sigma$, every $a \in \Sigma$, every $M \in \mathbf{V}$, and every monoid morphism $\mu : \Sigma^* \to M$, there exist $N \in \mathbf{V}$ and a monoid morphism $\rho : \Sigma^* \to N$ such that for all $w_1, w_2 \in \Sigma^*$,
$$\bigl(\rho(a w_1) = \rho(a w_2) \implies \mu(w_1) = \mu(w_2)\bigr) \quad \text{and} \quad \bigl(\rho(w_1 a) = \rho(w_2 a) \implies \mu(w_1) = \mu(w_2)\bigr).$$

In particular, if $\mathbf{V}$ is *locally finite* and satisfies **(W)**, then $\mathbf{V}$ is a variety of finite groups.

#### Proof

- ($\Rightarrow$) For each $m \in M$, apply **(S)** to $L_m := \mu^{-1}(\{m\}) \in \mathcal{L}(\mathbf{V})(\Sigma)$ to obtain $K_{L,m}, K_{R,m} \in \mathcal{L}(\mathbf{V})(\Sigma)$ with $L_m = a^{-1} K_{L,m}$ and $L_m = K_{R,m} a^{-1}$, recognized by monoid morphisms $\rho_{L,m} : \Sigma^* \to N_{L,m}$ and $\rho_{R,m} : \Sigma^* \to N_{R,m}$ with $N_{L,m}, N_{R,m} \in \mathbf{V}$. Take the finite Cartesian product $N := \prod_{m \in M} (N_{L,m} \times N_{R,m}) \in \mathbf{V}$ and $\rho := (\rho_{L,m}, \rho_{R,m})_{m \in M}$. If $\rho(a w_1) = \rho(a w_2)$, let $m := \mu(w_1)$; then $w_1 \in L_m \implies a w_1 \in K_{L,m} \implies a w_2 \in K_{L,m}$ (as $\rho_{L,m}(a w_2) = \rho_{L,m}(a w_1)$) $\implies w_2 \in L_m \implies \mu(w_2) = m = \mu(w_1)$. The right-sided implication is identical using $K_{R,m}$.
- ($\Leftarrow$) Given $L = \mu^{-1}(P) \in \mathcal{L}(\mathbf{V})(\Sigma)$ with $M \in \mathbf{V}$ and $a \in \Sigma$, choose $\rho : \Sigma^* \to N$ as above and set $Q_L := \{\rho(a w) : w \in L\} \subseteq N$ and $K_L := \rho^{-1}(Q_L) \in \mathcal{L}(\mathbf{V})(\Sigma)$. Then $w \in a^{-1} K_L \iff \exists w' \in L,\; \rho(aw) = \rho(aw') \iff w \in L$ (using the implication for ($\Rightarrow$) and $w' = w$ for ($\Leftarrow$)). Dually $K_R := \rho^{-1}(\{\rho(wa) : w \in L\})$ satisfies $L = K_R a^{-1}$. Inducting on $|x| + |y|$ as in Theorem 2 yields **(S)**.
- *Locally finite collapse:* Let $M \in \mathbf{V}$ and set $\Sigma := M$. Since $\mathbf{V}$ is locally finite, the free $\mathbf{V}$-monoid $F$ on $\Sigma$ is finite, belongs to $\mathbf{V}$, and comes with a surjective monoid morphism $\Phi : \Sigma^* \to F$ through which every monoid morphism $\Sigma^* \to N$ ($N \in \mathbf{V}$) factors. Applying the characterization to $\mu = \Phi$ and any $a \in \Sigma$ gives $\rho = \theta \circ \Phi$ ($N \in \mathbf{V}$), so $\Phi(a w_1) = \Phi(a w_2) \implies \rho(a w_1) = \rho(a w_2) \implies \Phi(w_1) = \Phi(w_2)$. Thus left multiplication by $\Phi(a)$ is injective on the finite monoid $F$, hence surjective; pick $t \in F$ with $\Phi(a) t = 1_F$, and then $\Phi(a)(t \Phi(a)) = \Phi(a) = \Phi(a) 1_F$ gives $t \Phi(a) = 1_F$. Every generator $\Phi(a)$ is therefore invertible in $F$, so $F$ is a finite group. Since $M$ is a homomorphic image of $F$, $M$ is a group. $\blacksquare$

### Corollary 4 (Profinite letter-cancellability)

Let $\mathbf{V}$ be a variety of finite monoids. Then $\mathbf{V}$ satisfies **(S)** (equivalently Criterion (A) or **(W)**) if and only if for every finite alphabet $\Sigma$, every $a \in \Sigma$, and all $\alpha, \beta \in \widehat{\Sigma^*}$ (the free profinite monoid on $\Sigma$), the following two implications hold:
1. if $\widehat{\rho}(a \alpha) = \widehat{\rho}(a \beta)$ for every stamp $\rho : \Sigma^* \to N$ with $N \in \mathbf{V}$, then $\widehat{\mu}(\alpha) = \widehat{\mu}(\beta)$ for every stamp $\mu : \Sigma^* \to M$ with $M \in \mathbf{V}$;
2. if $\widehat{\rho}(\alpha a) = \widehat{\rho}(\beta a)$ for every stamp $\rho : \Sigma^* \to N$ with $N \in \mathbf{V}$, then $\widehat{\mu}(\alpha) = \widehat{\mu}(\beta)$ for every stamp $\mu : \Sigma^* \to M$ with $M \in \mathbf{V}$.

(Equivalently, in every finitely generated free pro-$\mathbf{V}$ monoid $\overline{\Omega}_\Sigma \mathbf{V}$, every letter $a \in \Sigma$ is both left- and right-cancellable.)

#### Proof

We prove the equivalence for the left-sided condition (1) and $L = a^{-1} K_L$; the right-sided condition is symmetric, and Theorem 2's induction closes the equivalence.

- ($\Rightarrow$) Given a stamp $\mu : \Sigma^* \to M$ ($M \in \mathbf{V}$), let $m := \widehat{\mu}(\alpha)$ and choose by **(S)** a language $K_L \in \mathcal{L}(\mathbf{V})(\Sigma)$ with $\mu^{-1}(\{m\}) = a^{-1} K_L$. Pick a stamp $\rho : \Sigma^* \to N$ ($N \in \mathbf{V}$) with $K_L = \rho^{-1}(Q)$. Write $\alpha = \lim_n w_n$ and $\beta = \lim_n w'_n$ with $w_n, w'_n \in \Sigma^*$. Since $\widehat{\mu}$ and $\widehat{\rho}$ are continuous morphisms into discrete finite monoids, for sufficiently large $n$ we have $\mu(w_n) = \widehat{\mu}(\alpha) = m$, $\mu(w'_n) = \widehat{\mu}(\beta)$, $\rho(w_n) = \widehat{\rho}(\alpha)$, and $\rho(w'_n) = \widehat{\rho}(\beta)$. Then $w_n \in \mu^{-1}(\{m\}) = a^{-1} K_L$, so $\rho(a w'_n) = \widehat{\rho}(a \beta) = \widehat{\rho}(a \alpha) = \rho(a w_n) \in Q$, giving $w'_n \in a^{-1} K_L = \mu^{-1}(\{m\})$, whence $\widehat{\mu}(\beta) = \mu(w'_n) = m = \widehat{\mu}(\alpha)$.
- ($\Leftarrow$) Let $L = \mu^{-1}(P)$ for a stamp $\mu : \Sigma^* \to M$ ($M \in \mathbf{V}$), and let $a \in \Sigma$. Suppose for contradiction that for every stamp $\rho : \Sigma^* \to N$ ($N \in \mathbf{V}$), there exist $w \in L$ and $w' \in \Sigma^* \setminus L$ with $\rho(a w) = \rho(a w')$. Every stamp $\Sigma^* \to N$ ($N \in \mathbf{V}$) of cardinality $r = |N|$ is isomorphic (via a bijection $N \to \{1, \dots, r\}$) to a stamp onto a monoid in $\mathbf{V}$ with underlying set $\{1, \dots, r\}$, of which there are finitely many for each $r \ge 1$. Moreover, since $\mathbf{V}$ is non-empty and closed under division, it contains the trivial $1$-element monoid. Let $\rho_1, \rho_2, \dots$ enumerate a countable non-empty list of representatives of all isomorphism classes of stamps $\Sigma^* \to N$ with $N \in \mathbf{V}$ (repeating the last term if the list is finite). For each $n \ge 1$, the stamp direct product $\sigma_n := \rho_1 \times \dots \times \rho_n$ has target in $\mathbf{V}$, so there exist $w_n \in L$ and $w'_n \in \Sigma^* \setminus L$ with $\sigma_n(a w_n) = \sigma_n(a w'_n)$, i.e. $\rho_j(a w_n) = \rho_j(a w'_n)$ for all $1 \le j \le n$. Since $(\widehat{\Sigma^*}, \widehat{d})$ is complete and totally bounded (for each $r \ge 1$, there are only finitely many isomorphism classes of stamps $\Sigma^* \to T$ with $|T| \le r$), it is a compact metric space; hence there is a strictly increasing sequence $(n_i)_{i \ge 1}$ with $w_{n_i} \to \alpha$ and $w'_{n_i} \to \beta$ in $\widehat{\Sigma^*}$. Every stamp $\rho : \Sigma^* \to N$ ($N \in \mathbf{V}$) satisfies $\rho = \theta \circ \rho_j$ for some $j$ and monoid isomorphism $\theta$, so continuity into discrete $N$ gives $\widehat{\rho}(a \alpha) = \lim_i \rho(a w_{n_i}) = \lim_i \rho(a w'_{n_i}) = \widehat{\rho}(a \beta)$. By (1), $\widehat{\mu}(\alpha) = \widehat{\mu}(\beta)$, contradicting $\widehat{\mu}(\alpha) = \mu(w_{n_i}) \in P$ and $\widehat{\mu}(\beta) = \mu(w'_{n_i}) \notin P$ for large $i$. Therefore some stamp $\rho : \Sigma^* \to N$ ($N \in \mathbf{V}$) satisfies $\rho(a w) \neq \rho(a w')$ for all $w \in L$ and $w' \in \Sigma^* \setminus L$, and $K_L := \rho^{-1}(\{\rho(aw) : w \in L\}) \in \mathcal{L}(\mathbf{V})(\Sigma)$ verifies $L = a^{-1} K_L$. $\blacksquare$

*(This also clarifies the relationship to J. C. Costa, "Some pseudovariety joins involving locally trivial semigroups", Semigroup Forum 64 (2002), 12–28, cited by Grosshans: for varieties of finite monoids, letter-cancellability of $\overline{\Omega}_\Sigma \mathbf{V}$ is not merely sufficient for $\mathbf{E}\mathbf{V} = \langle \mathbf{V} \vee \mathbf{LI} \rangle_{\mathit{ne}}$, but also necessary.)*

---

## 4. Sharpness Remarks (Why Every Hypothesis of Lemma 1 Matters)

1. **The monoid hypothesis (closure under erasing inverse morphisms) is essential: **(W)** does not imply **(S)** for varieties of finite semigroups.**
   Consider the variety $\mathbf{K}_1 = [\![xy = x]\!]$ of finite left-zero semigroups, with its associated *ne*-variety of stamps $\langle \mathbf{K}_1 \rangle_{\mathit{ne}}$ ($\varphi : \Sigma^* \to M$ satisfies $\varphi(\Sigma^+) \in \mathbf{K}_1$). For every finite alphabet $\Sigma$, $\mathcal{L}(\mathbf{K}_1)(\Sigma)$ is precisely the collection of unions of subsets of $\{\{\varepsilon\}\} \cup \{a \Sigma^* : a \in \Sigma\}$ (realized by $\varphi : \Sigma^* \to \Sigma^1$ with $\Sigma$ given the left-zero multiplication $bc = b$ and adjoined identity $1$; conversely, $\varphi(aw) = \varphi(a)$ for all $a \in \Sigma, w \in \Sigma^+$ implies every $\varphi$-fiber is constant on each $a \Sigma^*$).
   - **$\mathbf{K}_1$ satisfies (W):** Given any $L \in \mathcal{L}(\mathbf{K}_1)(\Sigma)$ and $x, y \in \Sigma^*$, set $k = 1, l = 0$ (or $k = l = 1$). For every $u = a \in \Sigma^1$ and $v \in \Sigma^l$, we have $u^{-1} L v^{-1} = \Sigma^*$ if $a \Sigma^* \subseteq L$ and $u^{-1} L v^{-1} = \emptyset$ otherwise. Choosing $K = \Sigma^*$ or $K = \emptyset$ (both in $\mathcal{L}(\mathbf{K}_1)(\Sigma)$) yields $u^{-1} L v^{-1} = (xu)^{-1} K (vy)^{-1}$. (If $\Sigma = \emptyset$, $\Sigma^1 = \emptyset$, so the universal quantifier over $u \in \Sigma^1$ holds vacuously.)
   - **$\mathbf{K}_1$ fails (S):** On $\Sigma = \{a, b\}$, take $L = a \Sigma^* \in \mathcal{L}(\mathbf{K}_1)(\Sigma)$ and $x = b, y = \varepsilon$. Every $K \in \mathcal{L}(\mathbf{K}_1)(\Sigma)$ satisfies either $b^{-1} K = \Sigma^*$ or $b^{-1} K = \emptyset$, neither of which equals $L$.
   - The proof of Lemma 1 breaks precisely because $\mathcal{L}(\mathbf{K}_1)$ is not closed under inverse erasing morphisms: $\pi^{-1}(a \{a, b\}^*) = c^* a \{a, b, c\}^* \notin \mathcal{L}(\mathbf{K}_1)(\{a, b, c\})$.

2. **Enlarging the alphabet from $\Sigma$ to $\Sigma \cup \{c\}$ is essential: **(W)** does not imply **(S)** on a single fixed alphabet.**
   Take $\mathbf{V} = \mathbf{J}_1$ (finite commutative idempotent monoids) and fix the unary alphabet $\Sigma = \{a\}$. Then $\mathcal{L}(\mathbf{J}_1)(\{a\}) = \{\emptyset, \{\varepsilon\}, a^+, a^*\}$ (recognized by $U_1 = \{1, 0\}$ with $0 \cdot 0 = 0$). For every $L \in \mathcal{L}(\mathbf{J}_1)(\{a\})$ and all $x, y \in \{a\}^*$, taking $k = 1, l = 0$ (or $k = l = 1$) gives $u = a \in \{a\}^1$ and $u^{-1} L v^{-1} \in \{\emptyset, a^*\}$, matched by $K = \emptyset$ or $K = a^*$. Yet for $L = a^+$ and $x = a, y = \varepsilon$, every $K \in \mathcal{L}(\mathbf{J}_1)(\{a\})$ satisfies $a^{-1} K \in \{\emptyset, a^*\} \neq a^+$. (Notice Lemma 1 only requires increasing $|\Sigma|$ by $1$, from $|\Sigma|$ to $|\Sigma| + 1$, and only invokes **(W)** on the single pair $(u, v) = (c^k, c^l)$ rather than on all of $\Gamma^k \times \Gamma^l$.)

   Likewise, on a binary alphabet $\Sigma = \{x, y\}$, the variety $\mathbf{V} = \mathbf{J} \cap [\![x^\omega y = x y x^\omega]\!]$ contains the $4$-element monoid $M_4 = \{1, e, y_0, 0\}$ ($e^2 = e$, $e y_0 = 0$, $y_0 e = y_0$, $y_0^2 = 0$), which recognizes $L = y x^*$ via $x \mapsto e, y \mapsto y_0$. The single pair $(L, x, \varepsilon)$ satisfies the **(W)** conclusion with $k = 1, l = 0$ ($x^{-1} L = \emptyset$ and $y^{-1} L = x^* = (xy)^{-1}\{w : |w|_y = 1\}$, where $\mathbf{ACom} \subseteq \mathbf{V}$), yet fails **(S)** (for any $N \in \mathbf{V}$ with idempotent exponent $m \ge 1$, every $s \in N$ satisfies $s^m = s^\omega = s^{m+1}$ by aperiodicity of $\mathbf{J}$, so $x \cdot x^m y = x^{m+1} y = x^m y = x y x^m = x \cdot y x^m$ in $N$, while $x^m y \notin L$ and $y x^m \in L$). Lifting to $\Gamma = \{x, y, c\}$ exposes the failure of **(W)** on $L' = \pi^{-1}(L) = c^* y \{x, c\}^*$: for any $k, l \in \mathbb{N}$ and any $N \in \mathbf{V}$, choosing a positive multiple $m \ge \max(k, l)$ of an idempotent exponent of $N$ (so $m \ge 1$ and $s^m = s^\omega = s^{m+1}$ in $N$), the words $z_1 = c^{m-k}(x c^m)^m y c^{m-l}$ and $z_2 = c^{m-k} y (x c^m)^m c^{m-l}$ satisfy $c^k z_1 c^l \notin L'$, $c^k z_2 c^l \in L'$, and $x c^k z_1 c^l = (x c^m)^{m+1} y c^m = (x c^m)^m y c^m = x c^m y (x c^m)^m c^m = x c^k z_2 c^l$ in $N$.

---

## 5. Verification Summary & Prior-Work Check

- **External repository checks (read-only `gh api`, 2026-12-30):**
  - `lefttosolve2/open-math-agents` file tree: `0` matches for `grosshans|quotient|2103|mfcs` on this problem.
  - `suii00/2026-zushi-math-workshop-public` file tree: `0` matches for `grosshans|quotient|2103|mfcs` on this problem.
  - `gh api search/code` for `"essentially-V stamps"`: only `Samuel-Scalbert/URL_stat_SH: data/txt/hal-03114304.txt`.
  - Exact source inspected: `arXiv:2103.15659v3` (`Note_on_join_with_LI-Published_version.tex`, matching published MFCS 2021.51) fetched via `tools/arxiv_fetch.py`.
- **Computational check (`verify.py`):**
  Run `.venv/bin/python -B -W error -u targets/grosshans-mfcs2021.51-quotient-expressibility/verify.py` to confirm all exact, zero-float suites pass (Suite 0: AST zero-float guard; Suite 1: exhaustive finite-monoid check of Lemma 1 on all valid $(M, \mu, P, N, \nu, Q, k, l)$ across all 10 non-isomorphic monoids of size $\le 3$ for unary/binary alphabets and $k, l \in \{0, 1, 2\}$; Suite 2: adversarial exact-DFA & syntactic-monoid-division tests across $\mathbf{I}, \mathbf{Z}_3, \mathbf{S}_3, \mathbf{Com}, \mathbf{R}, \mathbf{L}, \mathbf{J}, \mathbf{A}$; Suites 3 & 4: multi-letter induction including $\Sigma = \emptyset$, the identity $x(x^{-1}Ky^{-1})y = K \cap x\Sigma^*y$, and $\mathbf{LI}$-membership of the syntactic semigroup of $x\Sigma^*y$; Suite 5: Corollary 3 simultaneous-monoid check; Suite 6: Remark 1 exhaustive check on $\mathbf{K}_1$; Suite 7: Remark 2 exhaustive check on $\mathbf{J}_1$ and $M_4$ across all 45 non-isomorphic monoids of size $\le 4$).
