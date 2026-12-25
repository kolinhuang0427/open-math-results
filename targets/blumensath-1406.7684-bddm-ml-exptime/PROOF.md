# Exact Complexity of $\mathrm{BDD}^1(\mathrm{ML})$: $\mathrm{EXPTIME}$-Complete

**Target:** `targets/blumensath-1406.7684-bddm-ml-exptime/` (*Logical Methods in Computer Science* **10**(3:2):1–43, 2014, `doi:10.2168/LMCS-10(3:2)2014`, `https://lmcs.episciences.org/1225/pdf`, `CC-BY-ND 2.0`, Section 12, Theorem 12.4 & closing paragraph, VoR p. 42 [1]).

## Main Theorem

**Theorem 1.** *The monadic boundedness problem $\mathrm{BDD}^1(\mathrm{ML})$ for basic modal logic over the class of all relational structures (and, identically, $\mathrm{BDD}^1(\mathrm{ML}, \mathrm{Fin})$ over the class of all finite structures) is $\mathrm{EXPTIME}$-complete. Moreover, $\mathrm{EXPTIME}$-hardness holds already for formulae $\varphi(X, x) \in \mathrm{ML}[\tau]$ using a single binary relation symbol $R$ (one modality $\Box, \Diamond$), a single (strictly positive) occurrence of the monadic variable $X$, and modal depth $1$.*

*(Immediate corollary: $\mathrm{BDD}^1(\mathrm{L}_\mu)$ is $\mathrm{EXPTIME}$-hard since $\mathrm{ML} \subseteq \mathrm{L}_\mu$. No upper bound is claimed for $\mathrm{BDD}^1(\mathrm{L}_\mu)$, $\mathrm{BDD}^1(\mathrm{FO}_+(\exists^*))$, $\mathrm{BDD}^1(\mathrm{FO}_-(\forall^*))$, $\mathrm{BDD}(\mathrm{GF})$, or $\mathrm{BDD}(\mu\mathrm{GF})$.)*

---

## 1. Preliminaries & Exact Definition

Following Blumensath–Otto–Weyer [1, Def. 2.1 in §2 (VoR p. 5) & §8.2 (VoR pp. 25–26)]:
- A modal vocabulary $\tau$ consists of unary relation symbols (propositions) and binary relation symbols (accessibility relations).
- $\mathrm{ML}[\tau]$ is the closure of monadic atoms $P(x)$ ($P \in \tau$ unary or a monadic variable $X$) under Boolean connectives $\neg, \land, \lor$ and modal quantifiers $\Diamond_R \psi(x) \equiv \exists y\,(Rxy \land \psi(y))$ and $\Box_R \psi(x) \equiv \forall y\,(Rxy \to \psi(y))$ ($R \in \tau$ binary). We write $\to$ for material implication ($\alpha \to \beta := \neg\alpha \lor \beta$), $\top$ for a tautology, $\bot := \neg\top$, and drop the subscript $R$ when $\tau$ has a single binary symbol $R$.
- For $\varphi(X, x) \in \mathrm{ML}[\tau]$ positive in a monadic variable $X$ and any $\tau$-structure $\mathfrak{A}$ (with non-empty domain $A$), the inductive stages are:
  $$\varphi^0(\mathfrak{A}) = \emptyset, \qquad \varphi^{\alpha+1}(\mathfrak{A}) = \{a \in A \mid (\mathfrak{A}, X \mapsto \varphi^\alpha(\mathfrak{A})) \models \varphi(X, a)\}, \qquad \varphi^\lambda(\mathfrak{A}) = \bigcup_{\alpha < \lambda} \varphi^\alpha(\mathfrak{A})$$
  for limit ordinals $\lambda$, and $\varphi^\infty(\mathfrak{A}) = \bigcup_\alpha \varphi^\alpha(\mathfrak{A})$.
- $\varphi$ is **bounded by $m < \omega$** over a class $\mathcal{C}$ if $\varphi^m(\mathfrak{A}) = \varphi^{m+1}(\mathfrak{A})$ for all $\mathfrak{A} \in \mathcal{C}$; $\varphi$ is **bounded** over $\mathcal{C}$ if it is bounded by some $m < \omega$.
- $\mathrm{BDD}^1(\mathrm{ML})$ asks, given $\varphi(X, x) \in \mathrm{ML}[\tau]$ positive in $X$, whether $\varphi$ is bounded over all $\tau$-structures; $\mathrm{BDD}^1(\mathrm{ML}, \mathrm{Fin})$ restricts to finite $\tau$-structures.
- Note that for every finite $m < \omega$, the $m$-th stage $\varphi^m(\mathfrak{A})$ is defined by a basic modal formula $\varphi^{(m)}(x) \in \mathrm{ML}[\tau]$ (inductively: $\varphi^{(0)} := \bot$, $\varphi^{(m+1)} := \varphi[\varphi^{(m)} / X]$). Hence $\varphi$ fails to be bounded by $m$ over $\mathcal{C}$ iff $\varphi^{(m+1)}(x) \land \neg \varphi^{(m)}(x)$ is satisfiable in $\mathcal{C}$.

---

## 2. Upper Bound and Equality $\mathrm{BDD}^1(\mathrm{ML}) = \mathrm{BDD}^1(\mathrm{ML}, \mathrm{Fin})$

**Lemma 1.** *$\mathrm{BDD}^1(\mathrm{ML}) = \mathrm{BDD}^1(\mathrm{ML}, \mathrm{Fin})$.*

*Proof.* Clearly, if $\varphi$ is bounded over all structures, it is bounded over all finite structures. Conversely, if $\varphi$ is not bounded over all structures, then for every $m < \omega$ the basic modal formula $\varphi^{(m+1)}(x) \land \neg \varphi^{(m)}(x)$ is satisfiable. By the finite model property of basic modal logic $\mathrm{ML}$, it is satisfiable in a finite $\tau$-structure $\mathfrak{A}_m$, so $\varphi^{m+1}(\mathfrak{A}_m) \neq \varphi^m(\mathfrak{A}_m)$. Hence $\varphi$ is not bounded over finite structures. $\square$

**Lemma 2 (Modal Barwise–Moschovakis).** *Let $\varphi(X, x) \in \mathrm{ML}[\tau]$ be positive in $X$. Then $\varphi$ is bounded over all $\tau$-structures if and only if $\mu X.\,\varphi(X, x)$ is equivalent over all $\tau$-structures to some formula $\psi(x) \in \mathrm{ML}[\tau]$.*

*Proof.* ($\Rightarrow$) If $\varphi^m(\mathfrak{A}) = \varphi^{m+1}(\mathfrak{A})$ for all $\mathfrak{A}$, then $\mu X.\,\varphi(X, x) \equiv \varphi^{(m)}(x) \in \mathrm{ML}[\tau]$.

($\Leftarrow$) Suppose $\mu X.\,\varphi(X, x) \equiv \psi(x) \in \mathrm{ML}[\tau]$ over all $\tau$-structures, yet $\varphi$ is unbounded. Then for every $m < \omega$, $\psi(x) \land \neg\varphi^{(m)}(x)$ is satisfiable (by any witness to $\varphi^{m+1}(\mathfrak{A}_m) \setminus \varphi^m(\mathfrak{A}_m)$, since $\varphi^{m+1}(\mathfrak{A}_m) \subseteq \varphi^\infty(\mathfrak{A}_m) = \psi(\mathfrak{A}_m)$). By first-order compactness and the existence of $\omega$-saturated elementary extensions, there exists an $\omega$-saturated $\tau$-structure $\mathfrak{A}$ and an element $w \in A$ such that $\mathfrak{A} \models \psi(w)$ and $\mathfrak{A} \models \neg\varphi^{(m)}(w)$ for all $m < \omega$, i.e., $w \notin \varphi^\omega(\mathfrak{A})$.

We first show by structural induction on any $\mathrm{ML}[\tau]$-formula $\chi(X, x)$ in negation normal form (where $X$ occurs only positively) that for all $a \in A$:
$$(\mathfrak{A}, X \mapsto \varphi^\omega(\mathfrak{A})) \models \chi(X, a) \implies \exists m < \omega,\; (\mathfrak{A}, X \mapsto \varphi^m(\mathfrak{A})) \models \chi(X, a).$$
- Atoms $P(x), \neg P(x), \top, \bot$ ($P \neq X$): take $m = 0$.
- Atom $X(x)$: since $\varphi^\omega(\mathfrak{A}) = \bigcup_{m < \omega} \varphi^m(\mathfrak{A})$, some $m$ satisfies $a \in \varphi^m(\mathfrak{A})$.
- $\chi_1 \land \chi_2$: IH gives $m_1, m_2$; take $m = \max(m_1, m_2)$ using monotonicity in $X$.
- $\chi_1 \lor \chi_2$: apply IH to whichever disjunct holds.
- $\Diamond_R \chi_1$: pick $b$ with $R^\mathfrak{A}(a, b)$ and $\chi_1(\varphi^\omega(\mathfrak{A}), b)$; IH gives $m$ with $\chi_1(\varphi^m(\mathfrak{A}), b)$, hence $\Diamond_R \chi_1(\varphi^m(\mathfrak{A}), a)$.
- $\Box_R \chi_1$: suppose for contradiction that for all $m < \omega$, $\mathfrak{A} \not\models \Box_R \chi_1(\varphi^{(m)}, a)$. Then the 1-type $\Gamma(y) := \{R(a, y)\} \cup \{\neg\chi_1(\varphi^{(m)}, y) \mid m < \omega\}$ (over the single parameter $a$) is finitely satisfiable in $\mathfrak{A}$ (by monotonicity $\varphi^0 \subseteq \varphi^1 \subseteq \dots$, any finite subset is implied by the single largest index $m$). By $\omega$-saturation of $\mathfrak{A}$, some $b \in A$ realizes $\Gamma(y)$. Then $R^\mathfrak{A}(a, b)$ and $(\mathfrak{A}, X \mapsto \varphi^m(\mathfrak{A})) \not\models \chi_1(X, b)$ for all $m < \omega$. By the contrapositive of the IH, $(\mathfrak{A}, X \mapsto \varphi^\omega(\mathfrak{A})) \not\models \chi_1(X, b)$, contradicting $(\mathfrak{A}, X \mapsto \varphi^\omega(\mathfrak{A})) \models \Box_R \chi_1(X, a)$.

Applying this claim to $\varphi(X, x)$ (converted to negation normal form), every $a \in \varphi^{\omega+1}(\mathfrak{A})$ satisfies $a \in \varphi^{m+1}(\mathfrak{A}) \subseteq \varphi^\omega(\mathfrak{A})$ for some $m < \omega$. Thus $\varphi^{\omega+1}(\mathfrak{A}) = \varphi^\omega(\mathfrak{A})$, so $\varphi^\infty(\mathfrak{A}) = \varphi^\omega(\mathfrak{A})$. Since $\mathfrak{A} \models \psi(w)$ and $\psi \equiv \mu X.\,\varphi(X)$, we obtain $w \in \varphi^\infty(\mathfrak{A}) = \varphi^\omega(\mathfrak{A})$, contradicting $w \notin \varphi^\omega(\mathfrak{A})$. $\square$

**Corollary 1 (Upper bound).** *$\mathrm{BDD}^1(\mathrm{ML}) = \mathrm{BDD}^1(\mathrm{ML}, \mathrm{Fin}) \in \mathrm{EXPTIME}$.*

*Proof.* Given $\varphi(X, x) \in \mathrm{ML}[\tau]$ positive in $X$, construct the $\mathrm{L}_\mu$-formula $\mu X.\,\varphi(X, x)$ in linear time. By Lemma 2, $\varphi$ is bounded iff $\mu X.\,\varphi(X, x)$ is equivalent to some $\mathrm{ML}[\tau]$-formula. By Otto [2, Main Theorem] (see also [1, §12, Theorem 12.4(1), VoR p. 42] and the alternative proof of Otto's Lemma 2 in Jung–Kołodziejski [4]), $\mathrm{ML}$-definability of $\mathrm{L}_\mu$-formulae is decidable in $\mathrm{EXPTIME}$. Lemma 1 transfers the bound to $\mathrm{BDD}^1(\mathrm{ML}, \mathrm{Fin})$. $\square$

*(Remark: Note that Otto [2] treats $\mathrm{ML}[\tau]$ over Kripke structures with arbitrary finite sets of binary relations; empty-domain structures satisfy $\varphi^0 = \varphi^1 = \emptyset$ trivially.)*

---

## 3. $\mathrm{EXPTIME}$-Hardness (Single Modality, Modal Depth 1, One Positive $X$)

We reduce from the $\mathrm{EXPTIME}$-complete acceptance problem for linear-space alternating Turing machines ($\mathrm{APSPACE} = \mathrm{EXPTIME}$, Chandra–Kozen–Stockmeyer [3, Thm. 3.4]).

### 3.1. Source Machine Model

Fix a single-tape alternating Turing machine (ATM)
$$M = (Q_\exists, Q_\forall, q_{\mathrm{acc}}, q_{\mathrm{rej}}, q_{\mathrm{init}}, \Gamma, \sqcup, \delta_0, \delta_1)$$
working in tape space $s(n) = \max(n, 1)$ on inputs of length $n$ (indexed $0, \dots, s - 1$, where $s := s(n)$), where:
- $Q := Q_\exists \sqcup Q_\forall \sqcup \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$ is a finite set of states with $q_{\mathrm{acc}} \neq q_{\mathrm{rej}}$ and $q_{\mathrm{init}} \in Q$;
- $\Gamma$ is a finite tape alphabet containing the blank symbol $\sqcup$ (and the input alphabet $\Sigma \subseteq \Gamma$);
- $\delta_0, \delta_1 : (Q_\exists \cup Q_\forall) \times \Gamma \to Q \times \Gamma \times \{-1, 0, +1\}$ are two total transition functions (for a move $d \in \{-1, 0, +1\}$ from cell $i$, the new head position is $\mathrm{clamp}_s(i + d) := \min(\max(i + d, 0), s - 1)$).

A **configuration** is a tuple $c = (q, i, w) \in \mathcal{C}_s := Q \times \{0, \dots, s - 1\} \times \Gamma^s$. For $c = (q, i, w)$ with $q \in Q_\exists \cup Q_\forall$ and $b \in \{0, 1\}$, let $\delta_b(c) = (q', \mathrm{clamp}_s(i + d), w')$ where $(q', a', d) = \delta_b(q, w_i)$ and $w'$ agrees with $w$ everywhere except $w'_i = a'$. The initial configuration on input $x = x_0 \cdots x_{n-1} \in \Sigma^n$ is $c_0(x) := (q_{\mathrm{init}}, 0, x_0 \cdots x_{n-1} \sqcup^{s-n})$.

Define the monotone winning-set (attractor) sequence $W_0 \subseteq W_1 \subseteq \dots \subseteq \mathcal{C}_s$:
$$W_0 := \{(q_{\mathrm{acc}}, i, w) \in \mathcal{C}_s\},$$
$$W_{t+1} := W_t \cup \{c \in \mathcal{C}_s : \mathrm{st}(c) \in Q_\exists \land \exists b \in \{0,1\}\,\delta_b(c) \in W_t\} \cup \{c \in \mathcal{C}_s : \mathrm{st}(c) \in Q_\forall \land \forall b \in \{0,1\}\,\delta_b(c) \in W_t\}.$$
Let $V_{\mathrm{cfg}} := |\mathcal{C}_s| = |Q| \cdot s \cdot |\Gamma|^s$. Since $W_0 \subseteq W_1 \subseteq \dots \subseteq \mathcal{C}_s$, the chain stabilizes at some $t^* \le V_{\mathrm{cfg}} - 1$ (if $W_0 = \emptyset$ it stabilizes at $0$; otherwise each strict step adds at least one element to a set of size $\ge 1$ inside $\mathcal{C}_s$ of size $V_{\mathrm{cfg}}$). Thus $M$ accepts $x$ iff $c_0(x) \in W_\infty = W_{V_{\mathrm{cfg}} - 1}$.

Pick the least integer $K \ge 2$ such that $2^K > V_{\mathrm{cfg}} + 1$ (equivalently $V_{\mathrm{cfg}} - 1 \le 2^K - 3 < 2^K - 1$). Note $K = \lceil \log_2(|Q| s |\Gamma|^s + 2) \rceil = O(\log |Q| + s \log(|\Gamma| + 1))$ is polynomial in $|M| + n$ and computable in polynomial time.

### 3.2. Construction of $\varphi_{M, x}(X, u) \in \mathrm{ML}[\tau]$

Let $\tau$ contain a **single** binary relation symbol $R$ (modalities $\Box, \Diamond$) and the following unary relation symbols (propositions):
- $\mathtt{st}_q$ for each $q \in Q$;
- $\mathtt{hd}_i$ for each $i \in \{0, \dots, s - 1\}$;
- $\mathtt{tp}_{i, a}$ for each $i \in \{0, \dots, s - 1\}$ and $a \in \Gamma$;
- $\mathtt{clk}_0, \dots, \mathtt{clk}_{K-1}$ (encoding a $K$-bit clock value $\mathrm{clk}(w) = \sum_{r=0}^{K-1} 2^r \cdot \mathbf{1}[w \models \mathtt{clk}_r] \in \{0, \dots, 2^K - 1\}$);
- $\mathtt{dir}$ (encoding the transition choice $b \in \{0, 1\}$ that produced the current world from its parent: $\neg\mathtt{dir}$ means $b = 0$, $\mathtt{dir}$ means $b = 1$);
- $p$ (a fresh stopping flag, not appearing in $\theta$);
- $X$ (the single monadic fixed-point variable).

For a finite set $S$ of propositions, let $\mathrm{exact1}(S) := (\bigvee_{q \in S} q) \land \bigwedge_{\{q_1, q_2\} \subseteq S} (\neg q_1 \lor \neg q_2)$. Write:
- $\mathrm{init}(x) := \mathtt{st}_{q_{\mathrm{init}}} \land \mathtt{hd}_0 \land \bigwedge_{i=0}^{s-1} \mathtt{tp}_{i, w^0_i}$ (where $w^0 = x_0 \cdots x_{n-1} \sqcup^{s-n}$);
- $\mathrm{clkZero} := \bigwedge_{r=0}^{K-1} \neg\mathtt{clk}_r$ and $\mathrm{clkMax} := \bigwedge_{r=0}^{K-1} \mathtt{clk}_r$;
- $\mathrm{carry}_0 := \top$, and $\mathrm{carry}_r := \bigwedge_{j=0}^{r-1} \mathtt{clk}_j$ for $1 \le r \le K - 1$;
- $\mathrm{clkInc} := \bigwedge_{r=0}^{K-1} \bigl((\mathrm{carry}_r \land \mathtt{clk}_r \to \Box\neg\mathtt{clk}_r) \land (\mathrm{carry}_r \land \neg\mathtt{clk}_r \to \Box\mathtt{clk}_r) \land (\neg\mathrm{carry}_r \land \mathtt{clk}_r \to \Box\mathtt{clk}_r) \land (\neg\mathrm{carry}_r \land \neg\mathtt{clk}_r \to \Box\neg\mathtt{clk}_r)\bigr)$;
- $\mathrm{dirLit}(0) := \neg\mathtt{dir}$ and $\mathrm{dirLit}(1) := \mathtt{dir}$.

Define $\theta$ as the conjunction of the following modal-depth-$\le 1$ formulae:
1. **Valid configuration:**
   $$\mathrm{exact1}(\{\mathtt{st}_q : q \in Q\}) \;\land\; \mathrm{exact1}(\{\mathtt{hd}_i : 0 \le i < s\}) \;\land\; \bigwedge_{i=0}^{s-1} \mathrm{exact1}(\{\mathtt{tp}_{i, a} : a \in \Gamma\}).$$
2. **No rejection:** $\neg\mathtt{st}_{q_{\mathrm{rej}}}$.
3. **No timeout:** $\neg(\mathrm{clkMax} \land \neg\mathtt{st}_{q_{\mathrm{acc}}})$.
4. **Accepting reset:**
   $$\mathtt{st}_{q_{\mathrm{acc}}} \to \bigl(\Diamond\top \;\land\; \Box(\mathrm{init}(x) \land \mathrm{clkZero})\bigr).$$
5. **Non-halting frame & clock increment:**
   $$\Bigl(\bigvee_{q \in Q_\exists \cup Q_\forall} \mathtt{st}_q\Bigr) \to \Bigl(\mathrm{clkInc} \;\land\; \bigwedge_{i=0}^{s-1} \bigwedge_{\substack{j=0 \\ j \neq i}}^{s-1} \bigwedge_{a \in \Gamma} \bigl((\mathtt{hd}_i \land \mathtt{tp}_{j, a}) \to \Box\mathtt{tp}_{j, a}\bigr)\Bigr).$$
6. **Local transition rule:**
   $$\bigwedge_{q \in Q_\exists \cup Q_\forall} \bigwedge_{i=0}^{s-1} \bigwedge_{a \in \Gamma} \bigwedge_{b \in \{0, 1\}} \Bigl((\mathtt{st}_q \land \mathtt{hd}_i \land \mathtt{tp}_{i, a}) \to \Box\bigl(\mathrm{dirLit}(b) \to (\mathtt{st}_{q'} \land \mathtt{hd}_{i'} \land \mathtt{tp}_{i, a'})\bigr)\Bigr),$$
   where $(q', a', d) = \delta_b(q, a)$ and $i' = \mathrm{clamp}_s(i + d)$.
7. **Branching requirements:**
   $$\Bigl(\bigvee_{q \in Q_\exists} \mathtt{st}_q\Bigr) \to \Diamond\top, \qquad \Bigl(\bigvee_{q \in Q_\forall} \mathtt{st}_q\Bigr) \to \bigl(\Diamond(\neg\mathtt{dir}) \land \Diamond(\mathtt{dir})\bigr).$$

Finally, define:
$$\varphi_{M, x}(X, u) \;:=\; \theta(u) \;\land\; \bigl((p(u) \land \mathtt{st}_{q_{\mathrm{acc}}}(u)) \;\lor\; \Box X(u)\bigr).$$

**Syntactic & complexity check:**
- $\varphi_{M, x}$ is strictly in $\mathrm{ML}[\tau]$ with a single binary relation $R$, modal depth exactly $1$, and a single occurrence of $X$, which is strictly positive (under zero negations).
- Size of $\varphi_{M, x}$ is $O(|Q|^2 + s^2 |\Gamma|^2 + |Q| s |\Gamma| + K^2) = \mathrm{poly}(|M|, n)$, computable in polynomial time (even logarithmic space).
- Observe that whenever $w \models \theta$ satisfies (1) and (5)–(6), and $R(w, w')$ holds with $w'$ also satisfying (1), then if $\mathrm{st}(w) \in Q_\exists \cup Q_\forall$ and $w' \models \mathrm{dirLit}(b)$, we have $\mathrm{cfg}(w') = \delta_b(\mathrm{cfg}(w))$ and $\mathrm{clk}(w') = \mathrm{clk}(w) + 1$ (since Rule 3 ensures $\mathrm{clk}(w) < 2^K - 1$, and for $t < 2^K - 1$ the $r$-th bit of $t + 1$ is $t_r \oplus \prod_{j < r} t_j$, matching $\mathrm{clkInc}$).

### 3.3. Correctness

**Claim A (Soundness: $M$ accepts $x \implies \varphi_{M, x}$ is unbounded over finite structures).**
Suppose $c_0(x) \in W_\infty = W_{V_{\mathrm{cfg}} - 1}$. For each $c \in W_\infty$, let $r(c) := \min\{d \ge 0 : c \in W_d\} \le V_{\mathrm{cfg}} - 1$. Build a finite rooted strategy tree $T_{\mathrm{win}}$ whose nodes carry pairs $(\mathrm{cfg}(u), \mathrm{clk}(u), \mathrm{dir}(u))$:
- Root $u_0$: $\mathrm{cfg}(u_0) = c_0(x)$, $\mathrm{clk}(u_0) = 0$, $\mathrm{dir}(u_0) = \mathrm{false}$.
- For each node $u$ with $r(\mathrm{cfg}(u)) = 0$ (so $\mathrm{st}(\mathrm{cfg}(u)) = q_{\mathrm{acc}}$): $u$ is a leaf of $T_{\mathrm{win}}$.
- For each node $u$ with $r(\mathrm{cfg}(u)) = d > 0$ and $\mathrm{st}(\mathrm{cfg}(u)) \in Q_\exists$: pick $b \in \{0, 1\}$ with $\delta_b(\mathrm{cfg}(u)) \in W_{d-1}$, and attach a single child $v$ with $\mathrm{cfg}(v) = \delta_b(\mathrm{cfg}(u))$, $\mathrm{clk}(v) = \mathrm{clk}(u) + 1$, $\mathrm{dir}(v) = (b = 1)$.
- For each node $u$ with $r(\mathrm{cfg}(u)) = d > 0$ and $\mathrm{st}(\mathrm{cfg}(u)) \in Q_\forall$: attach two children $v_0, v_1$ with $\mathrm{cfg}(v_b) = \delta_b(\mathrm{cfg}(u))$, $\mathrm{clk}(v_b) = \mathrm{clk}(u) + 1$, $\mathrm{dir}(v_b) = (b = 1)$ for $b \in \{0, 1\}$.

Every step strictly decreases $r(\mathrm{cfg}(u))$, so $T_{\mathrm{win}}$ is finite of maximum leaf depth $H \le r(c_0(x)) \le V_{\mathrm{cfg}} - 1 \le 2^K - 3 < 2^K - 1$. In particular, every node $u \in T_{\mathrm{win}}$ satisfies $\mathrm{clk}(u) = \mathrm{depth}(u) \le H < 2^K - 1$, and no node has state $q_{\mathrm{rej}}$.

For any integer $k \ge 1$, form the finite $\tau$-structure $\mathfrak{A}_k$ on domain $V(T_{\mathrm{win}}) \times \{1, \dots, k\}$:
- Propositions other than $p$ at $(u, j)$ are copied from $(\mathrm{cfg}(u), \mathrm{clk}(u), \mathrm{dir}(u))$.
- $p$ holds at $(u, j)$ iff $j = k$ and $u$ is a leaf of $T_{\mathrm{win}}$.
- Edges: $((u, j), (v, j)) \in R^{\mathfrak{A}_k}$ for every tree edge $(u, v)$ of $T_{\mathrm{win}}$ and every $j \in \{1, \dots, k\}$; plus reset edges $((u, j), (u_0, \min(j + 1, k))) \in R^{\mathfrak{A}_k}$ for every leaf $u$ of $T_{\mathrm{win}}$ and every $j \in \{1, \dots, k\}$.

Every element $(u, j) \in \mathfrak{A}_k$ satisfies $\theta$: Rules (1)–(3) hold by construction; Rule (4) holds because each leaf $(u, j)$ has the unique successor $(u_0, \min(j + 1, k))$, which satisfies $\mathrm{init}(x) \land \mathrm{clkZero}$; Rules (5)–(7) hold because each internal node $(u, j)$ has outgoing edges matching $\delta_b$ and $\mathrm{clk} + 1$ (with one edge for $Q_\exists$, and both $\mathrm{dir} = 0, 1$ edges for $Q_\forall$).

Now compute the stage $\mathrm{stg}(u, j) := \min\{m \ge 1 : (u, j) \in \varphi_{M, x}^m(\mathfrak{A}_k)\}$ by backward induction on $(k - j, \max\text{-depth-below } u)$:
- For every leaf $(u, k)$: $p \land \mathtt{st}_{q_{\mathrm{acc}}}$ holds, so $\mathrm{stg}(u, k) = 1$.
- For every internal node $(u, j)$ (for all $1 \le j \le k$): $p$ is false, $\theta$ holds, and $(u, j)$ has children $(v, j)$ in $T_{\mathrm{win}}$, so $\mathrm{stg}(u, j) = 1 + \max_{(u, v) \in E(T_{\mathrm{win}})} \mathrm{stg}(v, j)$.
- In particular, at copy $k$, $\mathrm{stg}(u_0, k) = 1 + H$.
- For every leaf $(u, j)$ with $j < k$: $p$ is false, $\theta$ holds, and the unique successor of $(u, j)$ is $(u_0, j + 1)$, so $\mathrm{stg}(u, j) = 1 + \mathrm{stg}(u_0, j + 1)$.
- By downward induction on $j = k, k - 1, \dots, 1$, letting $\mathrm{ht}(u)$ denote the length of a longest path from $u$ to a leaf in $T_{\mathrm{win}}$ (so $\mathrm{ht}(u_0) = H$ and $\mathrm{ht}(u) = 0$ for every leaf $u$):
  - At copy $j = k$, $\mathrm{stg}(u, k) = 1 + \mathrm{ht}(u)$ for all $u \in V(T_{\mathrm{win}})$, and hence $\mathrm{stg}(u_0, k) = H + 1$.
  - At copy $j < k$, $\mathrm{stg}(u, j) = 1 + \mathrm{ht}(u) + \mathrm{stg}(u_0, j + 1)$ for all $u \in V(T_{\mathrm{win}})$ (for a leaf $u$, $\mathrm{ht}(u) = 0$ and its unique successor is $(u_0, j + 1)$; for an internal node $u$, $\mathrm{ht}(u) = 1 + \max_{(u, v) \in E(T_{\mathrm{win}})} \mathrm{ht}(v)$), and hence $\mathrm{stg}(u_0, j) = 1 + H + \mathrm{stg}(u_0, j + 1) = (k - j + 1)(H + 1)$.
  *(In particular, when $H = 0$, i.e., $q_{\mathrm{init}} = q_{\mathrm{acc}}$, $\mathrm{stg}(u_0, j) = k - j + 1 = (k - j + 1)(0 + 1)$.)*

Therefore $\mathrm{stg}(u_0, 1) = k(H + 1) \ge k$, so $\varphi_{M, x}^{k-1}(\mathfrak{A}_k) \subsetneq \varphi_{M, x}^{k}(\mathfrak{A}_k)$ (in fact $\varphi_{M, x}^{k(H+1)-1}(\mathfrak{A}_k) \subsetneq \varphi_{M, x}^{k(H+1)}(\mathfrak{A}_k)$). Since $\mathfrak{A}_k$ is finite and $k \ge 1$ is arbitrary, $\varphi_{M, x}$ is not bounded over finite structures, and hence not bounded over all structures. $\square$

**Claim B (Completeness: $\varphi_{M, x}$ is unbounded over all structures $\implies M$ accepts $x$).**
Even more strongly, we show that if $\varphi_{M, x}$ is **not bounded by $2^K + 1$** over all structures, then $M$ accepts $x$.

Suppose there exists a $\tau$-structure $\mathfrak{A}$ with $\varphi_{M, x}^{2^K + 2}(\mathfrak{A}) \neq \varphi_{M, x}^{2^K + 1}(\mathfrak{A})$. Pick $w_0 \in \varphi_{M, x}^{2^K + 2}(\mathfrak{A}) \setminus \varphi_{M, x}^{2^K + 1}(\mathfrak{A})$.

*Step 1 (Finding an initial-configuration world inside $\varphi_{M, x}^\infty(\mathfrak{A})$).*
We inductively construct a path $w_0, w_1, \dots, w_{2^K}$ in $\mathfrak{A}$ such that $w_r \in \varphi_{M, x}^{2^K + 2 - r}(\mathfrak{A}) \setminus \varphi_{M, x}^{2^K + 1 - r}(\mathfrak{A})$ for all $0 \le r \le 2^K$.
Given $w_r$ with $0 \le r \le 2^K - 1$, let $m := 2^K + 2 - r \ge 3$. Since $w_r \in \varphi_{M, x}^m(\mathfrak{A})$, we have $w_r \models \theta$. Since $w_r \notin \varphi_{M, x}^{m-1}(\mathfrak{A})$ and $\varphi_{M, x}^1(\mathfrak{A}) \subseteq \varphi_{M, x}^{m-1}(\mathfrak{A})$ (as $m - 1 \ge 2 \ge 1$), we have $w_r \not\models p \land \mathtt{st}_{q_{\mathrm{acc}}}$. Therefore:
- from $w_r \in \varphi_{M, x}^m(\mathfrak{A})$, every $R$-successor of $w_r$ lies in $\varphi_{M, x}^{m-1}(\mathfrak{A})$;
- from $w_r \notin \varphi_{M, x}^{m-1}(\mathfrak{A})$ (and $w_r \models \theta$, $w_r \not\models p \land \mathtt{st}_{q_{\mathrm{acc}}}$), there exists an $R$-successor $w_{r+1}$ of $w_r$ with $w_{r+1} \notin \varphi_{M, x}^{m-2}(\mathfrak{A})$.
Hence $w_{r+1} \in \varphi_{M, x}^{m-1}(\mathfrak{A}) \setminus \varphi_{M, x}^{m-2}(\mathfrak{A})$, completing the step.

Now, could every $w_r$ for $0 \le r \le 2^K - 1$ satisfy $\neg\mathtt{st}_{q_{\mathrm{acc}}}$? If so, then for all $0 \le r \le 2^K - 2$ we have $w_r \not\models \mathtt{st}_{q_{\mathrm{acc}}}$, so by Rules (1), (2), (5), (6) (since $w_{r+1} \in \varphi_{M, x}^\infty(\mathfrak{A})$ satisfies Rule (1)), $\mathrm{clk}(w_{r+1}) = \mathrm{clk}(w_r) + 1$ for all $0 \le r \le 2^K - 2$, yielding $\mathrm{clk}(w_{2^K - 1}) = \mathrm{clk}(w_0) + 2^K - 1 \ge 2^K - 1$. Since $\mathrm{clk}(w_{2^K - 1}) \le 2^K - 1$, we get $w_{2^K - 1} \models \mathrm{clkMax}$, which by Rule (3) forces $w_{2^K - 1} \models \mathtt{st}_{q_{\mathrm{acc}}}$, a contradiction.

Thus there exists $r^* \in \{0, \dots, 2^K - 1\}$ with $w_{r^*} \models \mathtt{st}_{q_{\mathrm{acc}}}$. Then $v_0 := w_{r^* + 1}$ exists (since $r^* + 1 \le 2^K$), lies in $\varphi_{M, x}^\infty(\mathfrak{A})$, and by Rule (4) at $w_{r^*}$ satisfies $v_0 \models \mathrm{init}(x) \land \mathrm{clkZero}$ — i.e., $\mathrm{cfg}(v_0) = c_0(x)$ and $\mathrm{clk}(v_0) = 0$.

*Step 2 (Every world in $\varphi_{M, x}^\omega(\mathfrak{A})$ is winning).*
Notice that in Step 1, $v_0 = w_{r^* + 1} \in \varphi_{M, x}^{2^K + 1 - r^*}(\mathfrak{A}) \subseteq \varphi_{M, x}^\omega(\mathfrak{A})$ (and every $w_r$ lies in $\varphi_{M, x}^\omega(\mathfrak{A})$). We prove by downward induction on $t = 2^K - 1, 2^K - 2, \dots, 0$ that for every $w \in \varphi_{M, x}^\omega(\mathfrak{A})$ with $\mathrm{clk}(w) = t$, we have $\mathrm{cfg}(w) \in W_\infty$.
- Every $w \in \varphi_{M, x}^\omega(\mathfrak{A})$ satisfies $w \in \varphi_{M, x}^m(\mathfrak{A})$ for some finite $m \ge 1$; hence $w \models \theta$, and either $w \models p \land \mathtt{st}_{q_{\mathrm{acc}}}$ or $w \models \Box \varphi_{M, x}^{m-1}(\mathfrak{A}) \subseteq \Box \varphi_{M, x}^\omega(\mathfrak{A})$.
- **Base case ($t = 2^K - 1$):** $w \models \theta$ and Rule (3) force $w \models \mathtt{st}_{q_{\mathrm{acc}}}$, so $\mathrm{cfg}(w) \in W_0 \subseteq W_\infty$.
- **Inductive step ($t < 2^K - 1$):**
  - If $w \models \mathtt{st}_{q_{\mathrm{acc}}}$, then $\mathrm{cfg}(w) \in W_0 \subseteq W_\infty$.
  - Otherwise $w \not\models \mathtt{st}_{q_{\mathrm{acc}}}$, so $w \not\models p \land \mathtt{st}_{q_{\mathrm{acc}}}$, hence every $R$-successor of $w$ lies in $\varphi_{M, x}^\omega(\mathfrak{A})$ (and thus satisfies Rule (1)). By Rules (1)–(2), $\mathrm{st}(\mathrm{cfg}(w)) \in Q_\exists \cup Q_\forall$.
    - If $\mathrm{st}(\mathrm{cfg}(w)) \in Q_\exists$: by Rule (7), $w$ has some $R$-successor $w' \in \varphi_{M, x}^\omega(\mathfrak{A})$. Letting $b \in \{0, 1\}$ be such that $w' \models \mathrm{dirLit}(b)$, Rules (5)–(6) give $\mathrm{cfg}(w') = \delta_b(\mathrm{cfg}(w))$ and $\mathrm{clk}(w') = t + 1$. By IH, $\delta_b(\mathrm{cfg}(w)) \in W_\infty$, so $\mathrm{cfg}(w) \in W_\infty$.
    - If $\mathrm{st}(\mathrm{cfg}(w)) \in Q_\forall$: by Rule (7), $w$ has $R$-successors $w_0', w_1' \in \varphi_{M, x}^\omega(\mathfrak{A})$ with $w_0' \models \neg\mathtt{dir}$ and $w_1' \models \mathtt{dir}$. By Rules (5)–(6), $\mathrm{cfg}(w_b') = \delta_b(\mathrm{cfg}(w))$ and $\mathrm{clk}(w_b') = t + 1$ for both $b \in \{0, 1\}$. By IH, both $\delta_0(\mathrm{cfg}(w))$ and $\delta_1(\mathrm{cfg}(w))$ lie in $W_\infty$, so $\mathrm{cfg}(w) \in W_\infty$.

Applying Step 2 to $v_0 \in \varphi_{M, x}^\omega(\mathfrak{A})$ (with $\mathrm{cfg}(v_0) = c_0(x)$ and $\mathrm{clk}(v_0) = 0$) yields $c_0(x) \in W_\infty$, i.e., $M$ accepts $x$. $\square$

*(Remark: Notice that Step 2 gives an even tighter quantitative dichotomy: if $M$ rejects $x$, then $\varphi_{M, x}$ is bounded by $2^K + 1$ over all structures; if $M$ accepts $x$, then $\varphi_{M, x}$ is unbounded even over finite structures!)*

Combining Corollary 1, Claim A, and Claim B completes the proof of Theorem 1. $\blacksquare$

---

## References

1. A. Blumensath, M. Otto, and M. Weyer, *Decidability Results for the Boundedness Problem*, Logical Methods in Computer Science **10**(3:2), pp. 1–43, 2014, `doi:10.2168/lmcs-10(3:2)2014`, `https://lmcs.episciences.org/1225/pdf`, `CC-BY-ND 2.0`, `arXiv:1406.7684v3`.
2. M. Otto, *Eliminating Recursion in the $\mu$-Calculus*, STACS 1999, LNCS **1563**, pp. 531–540, `doi:10.1007/3-540-49116-3_50`.
3. A. K. Chandra, D. C. Kozen, and L. J. Stockmeyer, *Alternation*, Journal of the ACM **28**(1), pp. 114–133, 1981, `doi:10.1145/322234.322243`.
4. J. C. Jung and J. Kołodziejski, *The Complexity of Defining and Separating Fixpoint Formulae in Modal Logic*, Logical Methods in Computer Science **22**(3:6), 2026, `doi:10.46298/lmcs-22(3:6)2026` (preprint `arXiv:2509.24583v1`, STACS 2025).
