# Complete Complexity-Theoretic Classification of Existential Second-Order Prefix Classes over Finite Bipartite Basic Graphs

## 1. Problem Statement, Definitions, and Main Theorem

### 1.1 Primary Open Problem
In Section 4 (*Conclusion*) of Till Tantau, *"Existential Second-Order Logic Over Graphs: A Complete Complexity-Theoretic Classification"* (`arXiv:1412.6396v1`, 2014; *STACS 2015*, *LIPIcs* **30**:703–715, `doi:10.4230/LIPIcs.STACS.2015.703`, `main.tex` L2018–2020, VoR p. 714), Tantau completely classifies the first-order reduction closures of all syntactic prefix classes of existential second-order logic ($\mathrm{ESO}$) over basic (simple, undirected, loopless), undirected, and directed finite graphs (`Theorem 1`, `main.tex` L276–299), and poses:

> *"The complexity of prefix classes over other special structures is, however, still open, including those of trees, infinite words, and bipartite graphs."*

We completely settle the **bipartite graphs** problem in full generality over **finite bipartite basic graphs**.

**Explicit Non-Claims:** We do **not** claim a classification over trees, infinite words (`main.tex` L2020), or general (non-existential) second-order logic (`main.tex` L2001–2005).

### 1.2 Formal Definitions (Matching Tantau 2015, Section 1.1)
- **Structures:** The vocabulary consists of a single binary relation symbol $E$. A *finite basic graph* is a finite nonempty structure $G = (V, E)$ in which $E$ is irreflexive and symmetric. A *finite bipartite basic graph* is a finite basic graph $G = (V, E)$ admitting a bipartition $V = U \sqcup W$ with $E \subseteq (U \times W) \cup (W \times U)$.
- **Syntactic ESO Prefix Patterns:** Following Gottlob–Kolaitis–Schwentick (2004) and Tantau (2015), a prenex $\mathrm{ESO}$ sentence $\phi$ over vocabulary $\{E\}$ has prefix type over $\{a, e, E, E_1, E_2, \dots\}^*$, where $E$ denotes an existential second-order quantifier of arbitrary positive arity, $E_r$ denotes an existential second-order quantifier of arity $r \ge 1$, $a$ denotes a universal first-order quantifier $\forall$, and $e$ denotes an existential first-order quantifier $\exists$. (Equality $=$ is allowed in the quantifier-free matrix.) A prefix pattern $P$ is a set (regular expression) of prefix types.
- **Prefix Classes and First-Order Reduction Closure:** For a sentence $\phi$, let $\mathrm{MOD}_{\mathrm{bipartite}}(\phi) = \{G \mid G \text{ is a finite bipartite basic graph and } G \models \phi\}$. For a prefix pattern $P$, let
  $$\mathrm{FD}_{\mathrm{bipartite}}(P) = \{\mathrm{MOD}_{\mathrm{bipartite}}(\phi) \mid \phi \text{ has a prefix type in } P\},$$
  and let $\overline{\mathrm{FD}}_{\mathrm{bipartite}}(P) = \{A \mid \exists B \in \mathrm{FD}_{\mathrm{bipartite}}(P)\text{ with } A \le_{\mathrm{fo}} B\}$ be its closure under first-order reductions with access to the bit predicate (equivalently, logarithmic-time-uniform $\mathsf{AC}^0$ reductions; $\mathsf{FO}$ denotes first-order logic with the bit predicate, i.e. $\mathrm{FO}[+,\times] = \text{logtime-uniform }\mathsf{AC}^0$).
- **Order on Prefix Types:** We write $P_1 \preceq P_2$ if every sentence of prefix type $P_1$ is syntactically a special case of (or trivially simulates via dummy quantifiers) a sentence of prefix type $P_2$, i.e., if $P_1$ is obtained from $P_2$ by dropping quantifiers or lowering second-order arities ($E_r \preceq E_{r'}$ for $r \le r'$, and $E_r \preceq E$). Clearly $P_1 \preceq P_2 \implies \overline{\mathrm{FD}}_{\mathrm{bipartite}}(P_1) \subseteq \overline{\mathrm{FD}}_{\mathrm{bipartite}}(P_2)$, and $\mathrm{FD}_{\mathrm{bipartite}}(P) \subseteq \mathrm{FD}_{\mathrm{basic}}(P)$ inherits all upper bounds of Tantau (2015) and Gottlob–Kolaitis–Schwentick (2004).

### 1.3 Main Classification Theorem

**Theorem 1 (Complete Classification of ESO Prefix Classes over Finite Bipartite Basic Graphs).**
*For every syntactic $\mathrm{ESO}$ prefix pattern $P$ over finite bipartite basic graphs, its first-order reduction closure $\overline{\mathrm{FD}}_{\mathrm{bipartite}}(P)$ equals $\mathsf{FO}$, $\mathsf{L}$, $\mathsf{NL}$, or $\mathsf{NP}$, as completely classified by the following table:*

| Minimal lower bound(s) ($\preceq P$) | Maximal upper bound(s) ($P \preceq$) | $\overline{\mathrm{FD}}_{\mathrm{bipartite}}(P)$ | Shift vs. Basic Graphs (Tantau 2015) |
| :--- | :--- | :---: | :--- |
| — | $(ae)^*$, $E^* e^* a$, $E_1 ae$, **$E^* aa$** | **$\mathsf{FO}$** | $E_1 aa \dots E aa$: $\mathsf{L} \to \mathsf{FO}$; $E_1 E_1 aa \dots E^* aa$: $\mathsf{NP} \to \mathsf{FO}$ |
| $E_1 E_1 ae$, $E_2 ae$ | $E^* ae$ | **$\mathsf{L}$** | Unchanged ($\mathsf{L}$) |
| **$E_1 e aa$** | **$E_1 e e aa$** | **$\mathsf{L}$** | $E_1 e aa, E_1 e e aa$: $\mathsf{NL} \to \mathsf{L}$ |
| **$E_1 aaa$** | **$E_1 aaa$** | **$\mathsf{L}$** | $E_1 aaa$: $\mathsf{NP} \to \mathsf{L}$ |
| **$E_1 e e e aa$** | $E_1 e^* aa$ | **$\mathsf{NL}$** | $\mathsf{NL}$ threshold shifts $1 \to 3$ existentials |
| **$E_1 E_1 e aa$**, $E_2 e aa$, **$E_1 e aaa$**, **$E_1 E_1 aaa$**, **$E_2 aaa$**, **$E_1 aaaa$**, $E_1 eae$, $E_1 aee$, $E_1 aea$, $E_1 aae$ | $E^*(ae)^*$ | **$\mathsf{NP}$** | $E_1 E_1 aa, E_1 aaa$ drop out; 10 minimal $\mathsf{NP}$ prefixes |

In particular, just as over basic, undirected, and directed graphs, **no** prefix class over finite bipartite basic graphs has reduction closure $\mathsf{P}$ (unless $\mathsf{P} = \mathsf{NL}$ or $\mathsf{P} = \mathsf{NP}$), yet bipartite structure triggers four dramatic downward complexity collapses:
1. $E^* aa$ collapses from $\mathsf{L}/\mathsf{NP}$ all the way to pure $\mathsf{FO}[E]$ (Theorem 2).
2. $E_1 e aa$ and $E_1 e e aa$ drop from $\mathsf{NL}$ to $\mathsf{L}$, shifting the $\mathsf{NL}$ frontier inside $E_1 e^* aa$ to three first-order existentials $E_1 e e e aa$ (Theorems 3 and 5).
3. $E_1 aaa$ drops from $\mathsf{NP}$ to $\mathsf{L}$ (Theorem 4).
4. The minimal $\mathsf{NP}$-complete frontier shifts to the exact 10 classes in the final row (Theorems 6–11).

### 1.4 Exhaustiveness of the Prefix Lattice

**Lemma 1 (Lattice Coverage).** *Every single syntactic prefix type $\pi = S w$ with $S \in \{E, E_1, E_2, \dots\}^*$ and $w \in \{a, e\}^*$ falls into a unique row of Theorem 1.*

*Proof.* Partition all $\pi = S w$ by $S$ and the number $\#_a(w)$ of universal quantifiers $a$ in $w$:
1. $S = \varepsilon$: $\pi \preceq (ae)^*$ (Row 1, $\mathsf{FO}$).
2. $S \neq \varepsilon$ and $\#_a(w) = 0$: $\pi \preceq E^* e^* a$ (Row 1, $\mathsf{FO}$).
3. $S \neq \varepsilon$ and $\#_a(w) = 1$, so $w = e^p a e^q$:
   - $q = 0$: $\pi \preceq E^* e^* a$ (Row 1, $\mathsf{FO}$).
   - $p = 0, q = 1$: if $S = E_1$, then $\pi = E_1 ae$ (Row 1, $\mathsf{FO}$); otherwise $S$ contains either at least two quantifiers ($E_1 E_1 ae \preceq \pi$) or a quantifier of arity $\ge 2$ ($E_2 ae \preceq \pi$), and $\pi \preceq E^* ae$ (Row 2, $\mathsf{L}$).
   - $p \ge 1, q \ge 1$: $E_1 eae \preceq \pi$ (Row 6, $\mathsf{NP}$).
   - $p = 0, q \ge 2$: $E_1 aee \preceq \pi$ (Row 6, $\mathsf{NP}$).
4. $S \neq \varepsilon$ and $\#_a(w) = 2$:
   - If any $e$ occurs after the first $a$, then either $w$ contains $aea$ ($E_1 aea \preceq \pi$) or $aae$ ($E_1 aae \preceq \pi$) (Row 6, $\mathsf{NP}$).
   - Otherwise $w = e^p aa$ with $p \ge 0$:
     - $p = 0$: $\pi \preceq E^* aa$ (Row 1, $\mathsf{FO}$).
     - $p \ge 1$ and $S \neq E_1$: either $E_1 E_1 e aa \preceq \pi$ or $E_2 e aa \preceq \pi$ (Row 6, $\mathsf{NP}$).
     - $p \in \{1, 2\}$ and $S = E_1$: $E_1 e aa \preceq \pi \preceq E_1 e e aa$ (Row 3, $\mathsf{L}$).
     - $p \ge 3$ and $S = E_1$: $E_1 e e e aa \preceq \pi \preceq E_1 e^* aa$ (Row 5, $\mathsf{NL}$).
5. $S \neq \varepsilon$ and $\#_a(w) = 3$:
   - If any $e$ occurs after the first $a$, then $E_1 aea \preceq \pi$ or $E_1 aae \preceq \pi$ (Row 6, $\mathsf{NP}$).
   - Otherwise $w = e^p aaa$ with $p \ge 0$:
     - $S \neq E_1$: $E_1 E_1 aaa \preceq \pi$ or $E_2 aaa \preceq \pi$ (Row 6, $\mathsf{NP}$).
     - $S = E_1$ and $p = 0$: $\pi = E_1 aaa$ (Row 4, $\mathsf{L}$).
     - $S = E_1$ and $p \ge 1$: $E_1 e aaa \preceq \pi$ (Row 6, $\mathsf{NP}$).
6. $S \neq \varepsilon$ and $\#_a(w) \ge 4$:
   - If any $e$ occurs after the first $a$, then $E_1 aea \preceq \pi$ or $E_1 aae \preceq \pi$; otherwise $E_1 aaaa \preceq \pi$ (Row 6, $\mathsf{NP}$).

Since the six upper-bound families and the corresponding lower-bound sets are mutually consistent (no prefix satisfies both a lower bound of a higher row and an upper bound of a lower row), the classification is complete and gap-free. $\square$

---

## 2. First-Order Classes ($\mathsf{FO}$)

The upper bounds $\mathrm{FD}_{\mathrm{bipartite}}((ae)^*) \subseteq \mathsf{FO}$, $\mathrm{FD}_{\mathrm{bipartite}}(E^* e^* a) \subseteq \mathsf{FO}$ (Gottlob–Kolaitis–Schwentick 2004, Theorem 3.1), and $\mathrm{FD}_{\mathrm{bipartite}}(E_1 ae) \subseteq \mathsf{FO}$ (Tantau 2015, Section 3.3) are inherited directly from basic graphs. We now prove the full collapse of $E^* aa$.

### Theorem 2 ($\overline{\mathrm{FD}}_{\mathrm{bipartite}}(E^* aa) = \mathsf{FO}$)
*Every sentence $\phi \in E^* aa$ is equivalent on finite bipartite basic graphs to a pure first-order sentence in $\mathrm{FO}[E]$ (without even needing the bit predicate).*

*Proof.* **Step 1 (Arity Collapse $E^* aa \equiv E_1^* aa$ on basic graphs; extending Gottlob–Kolaitis–Schwentick 2004, Lemma 3.3).**
Let $\phi = \exists R_1 \dots \exists R_m \forall x \forall y\,\psi(x, y, E, R_1, \dots, R_m)$ where each $R_j$ has arity $a_j \ge 1$. On basic graphs, $E(x, x) \equiv \bot$, $E(y, y) \equiv \bot$, and $E(y, x) \equiv E(x, y)$. For each $j \in \{1, \dots, m\}$, define the monadic predicate $M_j(x) := R_j(x, \dots, x)$. When $x = y$, every atomic formula $R_j(z_1, \dots, z_{a_j})$ with $z_i \in \{x, y\}$ evaluates to $M_j(x)$, yielding a quantifier-free diagonal condition $\psi_=(M_1(x), \dots, M_m(x))$. When $x \neq y$, any off-diagonal tuple $(z_1, \dots, z_{a_j}) \in \{x, y\}^{a_j}$ containing both $x$ and $y$ has support $\{x, y\}$; therefore, the off-diagonal tuples appearing in $\psi(u, v) \land \psi(v, u)$ are pairwise disjoint across distinct unordered pairs $\{u, v\} \in \binom{V}{2}$. Consequently, $R_1, \dots, R_m$ extending $M_1, \dots, M_m$ exist satisfying $\forall x \forall y\,\psi$ if and only if:
1. $\forall x\,\psi_=(M_1(x), \dots, M_m(x))$, and
2. for every distinct pair $\{u, v\}$, there exists a truth assignment to all off-diagonal atoms $\{R_j(w) : 1 \le j \le m,\, w \in \{0, 1\}^{a_j} \setminus \{0^{a_j}, 1^{a_j}\}\}$ satisfying $\psi(u, v) \land \psi(v, u)$ given $E(u, v)$ and $\vec M(u), \vec M(v)$.

Condition (2) depends solely on the finite truth table of $(E(u, v), \vec M(u), \vec M(v))$, so $\phi$ is logically equivalent on all basic graphs to an $E_1^* aa$ sentence $\phi'$.

**Step 2 (Generalized Matrix Partition Formulation).**
Following the matrix-partition framework of Feder–Hell–Klein–Motwani (2003, *SIAM J. Discrete Math.* **16**(3):449–478), let $C = \{0, 1\}^m$ ($|C| = 2^m$) and $S_{\mathrm{diag}} = \{c \in C \mid \psi_=(c) = \top\}$. For each pair $(c, d) \in S_{\mathrm{diag}}^2$, define the symmetric entry $M_{c, d} \in \{\emptyset, 0, 1, *\}$ by recording whether $e = 1$ (edge) and/or $e = 0$ (non-edge) satisfies $\tilde\psi(e, c, d) \land \tilde\psi(e, d, c)$. Then $G \models \phi'$ iff there exists a coloring $f : V(G) \to S_{\mathrm{diag}}$ such that for all distinct $u \neq v \in V(G)$, $E(u, v) \implies M_{f(u), f(v)} \in \{1, *\}$ and $\neg E(u, v) \implies M_{f(u), f(v)} \in \{0, *\}$. (On standard $\{0, 1, *\}$ matrices without $\emptyset$, Feder–Hell–Shklarsky 2014, *DAM* **166**:91–96, Theorem 4.1 independently proved finite bipartite minimal obstructions; our direct proof handles the fourth entry $\emptyset$ uniformly.)

Partition $S_{\mathrm{diag}} = I \sqcup K$ where $I = \{c \in S_{\mathrm{diag}} \mid M_{c, c} \in \{0, *\}\}$ and $K = \{c \in S_{\mathrm{diag}} \mid M_{c, c} \in \{1, \emptyset\}\}$.

- **Case 1:** There exist $c_1, c_2 \in I$ (possibly $c_1 = c_2$) with $M_{c_1, c_2} = *$.
  For every finite bipartite basic graph $G = (U \sqcup W, E)$, setting $f(u) = c_1$ ($u \in U$) and $f(w) = c_2$ ($w \in W$) is valid: every pair within $U$ or within $W$ is a non-edge (allowed since $M_{c_1, c_1}, M_{c_2, c_2} \in \{0, *\}$), and every pair across $U \times W$ is allowed by $M_{c_1, c_2} = *$. Hence $\mathrm{MOD}_{\mathrm{bipartite}}(\phi')$ is the class of all finite bipartite basic graphs, defined by $\top \in \mathrm{FO}[E]$.

- **Case 2:** For every pair $(c_1, c_2) \in I^2$, $M_{c_1, c_2} \in \{0, 1, \emptyset\}$ (no $*$ entry inside $I \times I$).
  In particular, $M_{c, c} = 0$ for every $c \in I$. In any valid coloring $f$ of a bipartite basic graph $G = (V, E)$:
  1. For each $c \in K$: if $M_{c, c} = \emptyset$, then $|f^{-1}(c)| \le 1$; if $M_{c, c} = 1$, then $f^{-1}(c)$ is a clique in $G$, and because $G$ is bipartite (triangle-free), $|f^{-1}(c)| \le 2$. Hence $S_K := f^{-1}(K)$ has cardinality $r := |S_K| \le 2|K| \le 2^{m+1}$.
  2. Set $V' := V \setminus S_K = f^{-1}(I)$. For any distinct $u, v \in V'$, since $M_{f(u), f(v)} \in \{0, 1, \emptyset\}$ and $f$ is valid, we must have $M_{f(u), f(v)} \in \{0, 1\}$ and $E(u, v) \iff M_{f(u), f(v)} = 1$. In particular, if $f(u) = f(v) = c \in I$, then $\neg E(u, v)$ (as $M_{c, c} = 0$) and for every $w \in V' \setminus \{u, v\}$, $E(u, w) \iff M_{c, f(w)} = 1 \iff E(v, w)$. Thus $u$ and $v$ are *false twins* in $G[V']$.
  3. Define the $\mathrm{FO}[E]$-definable equivalence relation $\sim_{V'}$ on $V'$ (with parameters $S_K = \{a_1, \dots, a_r\}$):
     $$u \sim_{V'} v \;\equiv\; (u = v) \lor \Big(\neg E(u, v) \land \forall w \in V'\,\big((w \neq u \land w \neq v) \to (E(u, w) \leftrightarrow E(v, w))\big)\Big).$$
     (Transitivity: if $u \sim_{V'} v$ and $v \sim_{V'} w$ are distinct, then $\neg E(v, w)$ and $E(u, w) \leftrightarrow E(v, w)$ give $\neg E(u, w)$, and all other $z \in V'$ agree.) Every color class $f^{-1}(c)$ ($c \in I$) lies inside a single $\sim_{V'}$-equivalence class, so $G[V']$ has $q \le |I| \le 2^m$ twin classes $T_1, \dots, T_q$, with complete-or-empty adjacency $A_{s, s'} \in \{0, 1\}$ between distinct classes $T_s, T_{s'}$.

  Therefore, $G \models \phi'$ iff there exist fixed finite data $(r, (k_1, \dots, k_r) \in K^r, q \in \{0, \dots, |I|\}, A \in \{0, 1\}^{q \times q}, J_1, \dots, J_q)$ — where $J_1, \dots, J_q$ are nonempty pairwise disjoint subsets of $I$ satisfying $M_{c, c'} = 0$ for all $c, c' \in J_s$ and $M_{c, c'} = A_{s, s'}$ for all $s \neq s'$ and $(c, c') \in J_s \times J_{s'}$ — such that $G$ satisfies the $\mathrm{FO}[E]$ sentence:
  - There exist $r$ distinct vertices $a_1, \dots, a_r \in V$ compatible pairwise with $M_{k_i, k_j}$;
  - If $q = 0$, $V = \{a_1, \dots, a_r\}$; if $q \ge 1$, there exist $q$ pairwise $\not\sim_{V'}$-equivalent representatives $t_1, \dots, t_q \in V' := V \setminus \{a_1, \dots, a_r\}$ covering $V'$ ($\forall v \in V'\,\bigvee_{s=1}^q v \sim_{V'} t_s$) with $E(t_s, t_{s'}) \leftrightarrow (A_{s, s'} = 1)$ for $s < s'$, such that for each $s \in \{1, \dots, q\}$:
    - there exist $|J_s|$ distinct vertices $\{w_c : c \in J_s\}$ in $T_s := \{v \in V' : v \sim_{V'} t_s\}$ with each $w_c$ compatible with $a_1, \dots, a_r$ under color $c$ ($\bigwedge_{i=1}^r \mathrm{compat}(a_i, w_c; M_{k_i, c})$), and
    - every $v \in T_s$ is compatible with $a_1, \dots, a_r$ under at least one color $c \in J_s$.

  ($\Rightarrow$) Given a valid coloring $f$, set $S_K = f^{-1}(K)$, let $T_1, \dots, T_q$ be the $\sim_{V'}$-classes of $V'$, let $J_s = f(T_s)$ (pairwise disjoint since each $f^{-1}(c)$ lies in a single twin class), and pick one witness $w_c \in f^{-1}(c) \subseteq T_s$ per $c \in J_s$.
  ($\Leftarrow$) Given $\mathrm{FO}[E]$ witnesses, set $f(a_i) = k_i$, $f(w_c) = c$, and assign every other $v \in T_s$ any compatible color $c \in J_s$. All diagonal, $S_K \times S_K$, $S_K \times V'$, within-$T_s$ (non-edge, $M_{c,c'} = 0$), and cross-$T_s \times T_{s'}$ ($E \iff A_{s, s'} = 1 \iff M_{c, c'} = 1$) constraints hold. Since there are finitely many choices of the finite data $(r, \vec k, q, A, \vec J)$, their disjunction is a single $\mathrm{FO}[E]$ sentence. $\square$

---

## 3. Logspace-Complete Classes ($\mathsf{L}$)

### 3.1 $E_1 E_1 ae, E_2 ae \dots E^* ae = \mathsf{L}$
The upper bound $\mathrm{FD}_{\mathrm{bipartite}}(E^* ae) \subseteq \mathrm{FD}_{\mathrm{basic}}(E^* ae) \subseteq \mathsf{L}$ is inherited directly from Tantau (2015, Section 3.2). The lower bounds $\overline{\mathrm{FD}}_{\mathrm{bipartite}}(E_1 E_1 ae) \supseteq \mathsf{L}$ and $\overline{\mathrm{FD}}_{\mathrm{bipartite}}(E_2 ae) \supseteq \mathsf{L}$ follow verbatim from Tantau (2015, Lemmas 2.1 and 2.2): reducing the $\mathsf{L}$-complete problem $\mathrm{not\text{-}UFA}$ (Cook–McKenzie 1987: given a forest of two disjoint trees $T_1 \sqcup T_2$ and two vertices $u, v$, decide whether $u$ and $v$ lie in different trees) to $A_3 \in \mathrm{FD}(E_1 E_1 ae)$ (attaching even cycles $C_6$ to $u$ and $v$) and to $A_2 \in \mathrm{FD}(E_2 ae)$ (attaching even cycles $C_4$ to $u$ and $v$) produces strictly bipartite basic graphs.

---

### 3.2 Theorem 3 ($\overline{\mathrm{FD}}_{\mathrm{bipartite}}(E_1 e aa) = \overline{\mathrm{FD}}_{\mathrm{bipartite}}(E_1 e e aa) = \mathsf{L}$)

#### Part A: Lower Bound $\overline{\mathrm{FD}}_{\mathrm{bipartite}}(E_1 e aa) \supseteq \mathsf{L}$
Consider the $E_1 e aa$ sentence
$$\phi_{\text{e1eaa-L}} \;=\; \exists M \exists z \forall x \forall y\,\Big[
  \big((E(x, y) \land x \neq z \land y \neq z) \to (M(x) \leftrightarrow \neg M(y))\big)
  \;\land\;
  \big((x \neq y \land E(z, x) \land E(z, y)) \to (M(x) \leftrightarrow \neg M(y))\big)
\Big].$$
Given an instance $(F, u, v)$ of $\mathrm{not\text{-}UFA}$ ($F = T_1 \sqcup T_2$ a forest of two trees, $u \neq v$), construct a basic graph $G(F, u, v)$ by an $\mathsf{FO}$-reduction:
1. Replace each tree edge $e = \{x, y\} \in E(F)$ by a $4$-cycle $x - a_e - y - b_e - x$ with two fresh vertices $a_e, b_e$.
2. Attach a private $4$-cycle $w - p_{w,1} - q_w - p_{w,2} - w$ to **every** vertex $w \in V(F)$ (eliminating isolated vertices uniformly in $\mathsf{FO}$).
3. Add three fresh vertices $z^*, s_1, s_2$ and four edges $z^* - s_1 - u$ and $z^* - s_2 - v$.

$G(F, u, v)$ is bipartite with bipartition $U = V(F) \cup \{q_w : w \in V(F)\} \cup \{z^*\}$ and $W = \{a_e, b_e : e \in E(F)\} \cup \{p_{w,1}, p_{w,2} : w \in V(F)\} \cup \{s_1, s_2\}$.

*Correctness:* $\phi_{\text{e1eaa-L}}$ asserts that there exists $z \in V(G)$ and a proper $2$-coloring $M$ of $G - z$ such that all neighbors of $z$ receive pairwise distinct colors in $\{0, 1\}$. Thus any satisfying $z$ must have $\deg_G(z) \le 2$, and if $\deg_G(z) = 2$ with $N_G(z) = \{w_1, w_2\}$, then $M(w_1) \neq M(w_2)$.
- Every vertex $w \in V(F)$ with $\deg_F(w) \ge 1$, as well as $u$ and $v$, has $\deg_G(w) \ge 3$ (eliminated by pigeonhole).
- Every vertex $z \in \{a_e, b_e, p_{w,1}, p_{w,2}, q_w\}$ and every isolated vertex $z \in V(F) \setminus \{u, v\}$ has $\deg_G(z) = 2$, and its two neighbors are joined by a $2$-edge path in $G - z$ (the opposite half of its $4$-cycle), forcing $M(w_1) = M(w_2)$ in any $2$-coloring of $G - z$ — contradiction!
- The only remaining candidates are $z \in \{z^*, s_1, s_2\}$:
  - For $z = z^*$: $N_G(z^*) = \{s_1, s_2\}$, $M(s_1) = \neg M(u)$ and $M(s_2) = \neg M(v)$, so $M(s_1) \neq M(s_2) \iff M(u) \neq M(v)$.
  - For $z = s_1$: $N_G(s_1) = \{z^*, u\}$, and $z^* - s_2 - v$ is a $2$-path in $G - s_1$, so $M(z^*) = M(v)$; hence $M(z^*) \neq M(u) \iff M(v) \neq M(u)$.
  - For $z = s_2$: symmetrically $M(z^*) \neq M(v) \iff M(u) \neq M(v)$.

In every surviving case, since $G - \{z^*, s_1, s_2\}$ consists of two connected bipartite components corresponding to $T_1$ and $T_2$ in which all vertices of $V(T_i)$ lie on the same shore $U$, a $2$-coloring with $M(u) \neq M(v)$ exists iff $u$ and $v$ lie in different trees of $F$. Thus $G(F, u, v) \models \phi_{\text{e1eaa-L}} \iff (F, u, v) \in \mathrm{not\text{-}UFA}$.

#### Part B: Upper Bound $\mathrm{FD}_{\mathrm{bipartite}}(E_1 e e aa) \subseteq \mathsf{L}$
We show that every sentence $\phi = \exists M \exists z_1 \exists z_2 \forall x \forall y\,\psi(z_1, z_2, x, y, E, M)$ is decidable in $\mathsf{L}$ over finite bipartite basic graphs $G = (V, E)$.

First, observe that in $\mathsf{L}$ (via Reingold 2008, *JACM* **55**(4), Art. 17: $\mathsf{SL} = \mathsf{L}$), we can compute for each connected component $C$ of $G$ a canonical bipartition $C = L_C \sqcup R_C$ (by testing whether the distance from the least vertex of $C$ to $v$ is even or odd via USTCON on the bipartite double cover). Also, any signed $2$-SAT instance (constraints in $\{\emptyset, \text{full}, \text{unary}, \mathrm{EQ}, \mathrm{NEQ}\}$) lies in $\mathsf{SL} = \mathsf{L}$, and any fixed number of outer existential guesses over vertices $v \in V$ or degree thresholds $k \in \{0, \dots, |V|\}$ preserves $\mathsf{L}$ (since $\mathsf{FO}, \mathsf{TC}^0 \subseteq \mathsf{L}$ and $\mathsf{L}$ is closed under $\mathsf{L}$-computable disjunctions of polynomial size).

Outer loop in $\mathsf{L}$: iterate over all $(z_1, z_2) \in V^2$ and $(m_1, m_2) \in \{0, 1\}^2$ (representing $M(z_1), M(z_2)$), rejecting immediately if $\psi$ fails on $\{z_1, z_2\}^2$. For fixed $(z_1, z_2, m_1, m_2)$, every vertex $x \in V' := V \setminus \{z_1, z_2\}$ receives a neighborhood tag $\tau(x) = (E(z_1, x), E(z_2, x)) \in \{0, 1\}^2$, unary allowed set $U_{\tau} \subseteq \{0, 1\}$ (incorporating $\psi(x, x)$ and constraints with $z_1, z_2$), and symmetric/directed pair relations $E_{\tau, \tau'}$ (on edges) and $N_{\tau, \tau'}$ (on non-edges) between tags.

If $z_1 = z_2$, only two tags $0$ and $1$ occur, which is a special case of Case 1 below (with $R_{01} = R_{11} = \emptyset$). Thus assume $z_1 \neq z_2$. Because $G$ is bipartite, we split into two cases depending on whether $z_1$ and $z_2$ can lie on the same side of a bipartition of $G$:
- If $z_1, z_2$ lie in the same connected component of $G$ at odd distance, they are on opposite sides in every bipartition (Case 2).
- If they lie at even distance in the same component, they are on the same side in every bipartition (Case 1).
- If they lie in different components, fix a bipartition $(L, R)$ of $G$ with $z_1, z_2 \in L$ (Case 1; notice that the formula depends only on $G$ and $(z_1, z_2)$, not on the bipartition, so we may freely pick a bipartition placing $z_1, z_2$ on the same side $L$!).

**Helper Lemma 3.1 (Bipartite 2-Relation Elimination `Check1` $\in \mathsf{L}$).**
*Given a bipartite graph $(A, B, E)$ with arbitrary unary lists $U(a), U(b) \subseteq \{0, 1\}$ and two fixed relations $R_E, R_{\bar E} \subseteq \{0, 1\}^2$ imposed on edges $(a, b) \in E$ and non-edges $(a, b) \notin E$ respectively: (i) deciding whether $(A, B, E)$ admits a valid assignment $M : A \cup B \to \{0, 1\}$ lies in $\mathsf{L}$; and (ii) more strongly, whenever $B$ interacts only with $A$, there is a $\mathsf{TC}^0$-computable family of $O(n^2)$ branches such that in every branch, $B$'s constraint on $A$ either fixes all of $M|_A$ directly, reduces to pure unary constraints on $A$, or is pure signed $2$-SAT on $(A, B)$, while preserving every realizable assignment $M|_A$.*

*Proof of Lemma 3.1.* Let $A_0, A_1, A_?$ partition $A$ into vertices forced to $0$, forced to $1$, and free $\{0, 1\}$ (and similarly $B_0, B_1, B_?$). Exhaustively checking all $256$ ordered pairs $(R_E, R_{\bar E}) \in (2^{\{0, 1\}^2})^2$ (mechanically verified in `verify.py` with $0$ uncovered pairs) partitions them into five exact classes:
1. **Signed $2$-SAT ($144$ pairs):** $R_E, R_{\bar E} \in \{\emptyset, \text{unary-product}, \mathrm{EQ}, \mathrm{NEQ}\}$. Already pure signed $2$-SAT ($\mathsf{SL} = \mathsf{L}$).
2. **Safe-value on $B$ ($24$ pairs):** There exists $c \in \{0, 1\}$ with $(0, c), (1, c) \in R_E \cap R_{\bar E}$ (e.g., one of $R_E, R_{\bar E}$ is $\text{full}$ and the other has size $3$). Setting every free vertex $b \in B_?$ to $c$ imposes zero constraint on $A$ and is monotonically optimal; thus $B$ reduces directly to pure unary constraints on $A$ (induced by $B_{1-c}$) in $\mathsf{FO}$.
3. **$A$-forcing ($72$ pairs):** Whenever $M|_B$ is mixed (contains $b_0, b_1 \in B$ with $M(b_0) = 0, M(b_1) = 1$), every adjacency pattern $(E(a, b_0), E(a, b_1)) \in \{0, 1\}^2$ admits at most one valid color for $M(a)$. Branch on $B$ monochromatic ($2$ choices $\to$ pure unary constraints on $A$) vs. guessing $(b_0, b_1) \in B^2$ ($O(n^2)$ choices $\to$ uniquely determines all of $M|_A$ in $\mathsf{FO}$).
4. **$B$-forcing ($12$ pairs):** Whenever $M|_A$ is mixed (contains $a_0, a_1 \in A$ with $M(a_0) = 0, M(a_1) = 1$), every adjacency pattern $(E(a_0, b), E(a_1, b))$ admits at most one valid color for $M(b)$. Branch on $A$ monochromatic ($2$ choices $\to$ fixes all of $M|_A$) vs. guessing $(a_0, a_1) \in A^2$ ($O(n^2)$ choices $\to$ uniquely determines all of $M|_B$ in $\mathsf{FO}$, leaving pure unary constraints on $A$).
5. **Ferrers ($4$ pairs):** $(R_E, R_{\bar E}) \in \{(\mathrm{IMP}, \mathrm{RIMP}), (\mathrm{RIMP}, \mathrm{IMP}), (\mathrm{NAND}, \mathrm{OR}), (\mathrm{OR}, \mathrm{NAND})\}$ (identical up to $0 \leftrightarrow 1$ flips on $A$ and $B$). For $(\mathrm{IMP}, \mathrm{RIMP})$, $M|_B$ is encoded by $S_1 := \{b \in B : M(b) = 1\}$, and for any fixed assignment $M|_A$ (with $A_1' := \{a \in A : M(a) = 1\}$, $A_0' := A \setminus A_1'$), a valid $S_1$ exists iff $B_1 \subseteq S_1 \subseteq B \setminus B_0$, $N(a) \subseteq S_1$ for all $a \in A_1'$, and $S_1 \subseteq N(a)$ for all $a \in A_0'$.
   *Proof of $M|_A$-preserving $O(n)$ $\mathsf{TC}^0$ candidate family:* Given any valid $(M|_A, S_1)$, replacing $S_1$ by $S_1^{\min} := B_1 \cup \bigcup_{a \in A_1'} N(a)$ satisfies $B_1 \subseteq S_1^{\min} \subseteq S_1 \subseteq B \setminus B_0$ and preserves $N(a) \subseteq S_1^{\min}$ ($a \in A_1'$) and $S_1^{\min} \subseteq N(a)$ ($a \in A_0'$) — keeping $M|_A$ **identically unchanged**. If $A_1' = \emptyset$, then $S_1^{\min} = B_1$. Otherwise let $k := \max_{a \in A_1'} |N(a)|$: for every $a_0 \in A_0'$ and any $a_1 \in A_1'$ with $|N(a_1)| = k$, $N(a_1) \subseteq S_1 \subseteq N(a_0)$ forces $|N(a_0)| \ge k$; thus every $a \in A$ with $|N(a)| < k$ lies in $A_1'$ and every $a \in A$ with $|N(a)| > k$ lies in $A_0'$. If some $a_0 \in A_0'$ has $|N(a_0)| = k$, then $N(a_1) \subseteq S_1 \subseteq N(a_0)$ forces $S_1 = N(a_1)$ exactly; otherwise $A_1' = \{a \in A : |N(a)| \le k\}$ and $S_1^{\min} = B_1 \cup \bigcup_{a \in A,\, |N(a)| \le k} N(a)$. Hence $M|_B$ can always be chosen from the $O(n)$ $\mathsf{TC}^0$-definable family $\{B_1\} \cup \{N(a) : a \in A\} \cup \{B_1 \cup \bigcup_{a \in A, |N(a)| \le k} N(a) : 0 \le k \le |B|\}$ without altering $M|_A$, and each fixed candidate $S_1^*$ imposes purely unary constraints on $A$ ($M(a) = 1 \implies N(a) \subseteq S_1^*$, $M(a) = 0 \implies S_1^* \subseteq N(a)$). Since $\mathsf{TC}^0 \subseteq \mathsf{L}$, both (i) and (ii) hold. $\square$

**Case 1 ($z_1, z_2 \in L$, same shore).**
Then every vertex in $L' := L \setminus \{z_1, z_2\}$ has tag $00$, while $R$ partitions into four independent sets $R_{00}, R_{10}, R_{01}, R_{11}$ by tag.
- Any non-full non-edge constraint inside $L'$ or inside $R_t$ ($t \in \{00, 10, 01, 11\}$) forces that set to be constant up to at most $1$ exception vertex (guessable in $\mathsf{FO}$).
- Any non-full non-edge constraint between $R_t$ and $R_{t'}$ ($t \neq t'$) forbids some $(a, b) \in \{0, 1\}^2$ across $R_t \times R_{t'}$ (all non-edges), so we branch into two $\mathsf{FO}$ cases: $M|_{R_t} \equiv 1-a$ or $M|_{R_{t'}} \equiv 1-b$ (a constant tag becomes purely unary on $L'$).
- Similarly, if $N_{00, 00} \neq \text{full}$, then $L'$ and $R_{00}$ are each constant up to $\le 1$ vertex (fixing $L'$ up to $1$ vertex in $\mathsf{FO}$, leaving independent unary checks on $R$).
- Thus assume $N_{00, 00}$ and all $R_t \times R_{t'}$ non-edge constraints are full, so the four sets $R_{00}, R_{10}, R_{01}, R_{11}$ interact **only** with $L'$ via $(E_{00, t}, N_{00, t})$. Applying Helper Lemma 3.1(ii) sequentially to each non-signed-$2$-SAT tag $R_t$ ($t \in \{00, 10, 01, 11\}$; at most $O(n^2)^4 = O(n^8)$ $\mathsf{TC}^0$ guesses) either fixes all of $M|_{L'}$ directly (leaving independent $\mathsf{FO}$ checks on every $R_t$) or replaces every non-signed-$2$-SAT tag $R_t$ by pure unary constraints on $L'$, leaving a pure signed $2$-SAT instance on $L'$ and the remaining signed-$2$-SAT tags ($\mathsf{SL} = \mathsf{L}$). Hence Case 1 lies in $\mathsf{L}$.

*(Note: Setting $R_{01} = R_{11} = \emptyset$ immediately recovers the complete proof of $\mathrm{FD}_{\mathrm{bipartite}}(E_1 e aa) \subseteq \mathsf{L}$ as well.)*

**Case 2 ($z_1 \in L, z_2 \in R$, opposite shores).**
Because $N(z_1) \subseteq R$ and $N(z_2) \subseteq L$ are disjoint, tag $11$ cannot occur; $V \setminus \{z_1, z_2\}$ partitions into four sets across three tags:
- $L_0 \subseteq L$ and $R_0 \subseteq R$ (tag $00$),
- $T_{01} \subseteq L$ (tag $01$, independent set),
- $T_{10} \subseteq R$ (tag $10$, independent set).

First eliminate all degenerate constraints:
1. If $|U_{00}| \le 1$, then $L_0, R_0$ are constant, leaving `Check1` on $(T_{01}, T_{10})$ ($\mathsf{L}$). If $|U_{01}| \le 1$ or $|U_{10}| \le 1$, one of $T_{01}, T_{10}$ is constant, leaving only one active non-$00$ tag (reducing to $E_1 e aa \subseteq \mathsf{L}$).
2. If $N_{00, 00} \neq \text{full}$, then $L_0$ and $R_0$ (being independent sets) are constant up to $\le 1$ vertex each ($\mathsf{FO}$-guessable), leaving `Check1` on $(T_{01}, T_{10})$ ($\mathsf{L}$). If $N_{01, 01} \neq \text{full}$ or $N_{10, 10} \neq \text{full}$, $T_{01}$ or $T_{10}$ is constant up to $\le 1$ vertex ($\mathsf{FO}$-guessable), reducing to $E_1 e aa \subseteq \mathsf{L}$.
3. If $N_{00, 01} \neq \text{full}$ (forbidding $(a, b)$ on non-edges in $T_{00} \times T_{01}$): since $L_0 \times T_{01} \subseteq L \times L$ consists *entirely* of non-edges, either $M|_{T_{01}} \equiv 1-b$ (reducing to $E_1 e aa \subseteq \mathsf{L}$) or $M|_{L_0} \equiv 1-a$ (leaving only $T_{01}$ active on shore $L$ against $R_0, T_{10}$ on shore $R$, which is identical to Case 1 $\subseteq \mathsf{L}$!). By symmetry, $N_{00, 10} \neq \text{full}$ also lies in $\mathsf{L}$.

Thus we are reduced to the exact 5-tuple $(E_{00}, E_{01}, E_{02}, E_{12}, N_{12})$ on $L_0 \times R_0$ (symmetric $E_{00}$), $R_0 \times T_{01}$ ($E_{01}$), $L_0 \times T_{10}$ ($E_{02}$), and $T_{01} \times T_{10}$ (edges $E_{12}$, non-edges $N_{12}$), with $U_{00} = U_{01} = U_{10} = \{0, 1\}$ and all other non-edge relations full. All $8 \times 16^4 = 524{,}288$ 5-tuples partition exhaustively into five $\mathsf{L}$-decidable buckets (verified mechanically with $0$ remaining tuples in `verify.py`):

1. **Bucket C1 — Constant Solution ($155{,}433$ tuples):** There exists $(c_{L_0}, c_{R_0}, c_{01}, c_{10}) \in \{0, 1\}^4$ satisfying all five relations $E_{00}, E_{01}, E_{02}, E_{12}, N_{12}$. Setting $M$ constantly to these four values satisfies every finite bipartite graph unconditionally ($\mathsf{FO}$).
2. **Bucket C2 — Pure Signed $2$-SAT ($105{,}787$ tuples):** No relation among $(E_{00}, E_{01}, E_{02}, E_{12}, N_{12})$ has size $3$. Every constraint is in $\{\emptyset, \text{full}, \text{unary-product}, \mathrm{EQ}, \mathrm{NEQ}\}$, which is symmetric $2$-SAT ($\mathsf{SL} = \mathsf{L}$).
3. **Bucket C3 — Broken $4$-Cycle ($249{,}524$ tuples):** At least one of $E_{00}, E_{01}, E_{02}$ is a unary product $A \times B$ (including $\emptyset$, size-$1$, and $\text{full}$).
   - If $E_{00} = A \times B$: $E_{00}$ imposes $\mathsf{FO}$-computable unary pins on $L_0$ and $R_0$ (rejecting if $E_{00} = \emptyset$ and any $E_{00}$-edge exists), leaving the three-block chain $R_0 \xleftrightarrow{E_{01}} T_{01} \xleftrightarrow{(E_{12}, N_{12})} T_{10} \xleftrightarrow{E_{02}} L_0$ with arbitrary unary lists. Collapse the two endpoints in $\mathsf{L}$:
     - If $E_{01}$ is a unary product or $|E_{01}| = 3$ (safe value on $R_0$), $R_0$ collapses to pure unary lists on singleton components $\{u\}$ ($u \in T_{01}$); if $E_{01} \in \{\mathrm{EQ}, \mathrm{NEQ}\}$, Reingold ($\mathsf{SL} = \mathsf{L}$) decomposes the bipartite graph $(R_0, T_{01}, E_{01})$ into connected components $K$ whose $T_{01}$-vertices share a single common value $y_K \in U(K) \subseteq \{0, 1\}$ (rejecting if any $U(K) = \emptyset$).
     - Symmetrically, $L_0$ collapses either to unary lists on singletons $\{w\}$ ($w \in T_{10}$) or to bipartite components $C$ of $(L_0, T_{10}, E_{02})$ with common value $z_C \in U(C) \subseteq \{0, 1\}$ (rejecting if any $U(C) = \emptyset$).
     Now apply the exact five-class partition of $(E_{12}, N_{12})$ from Helper Lemma 3.1 to these component variables $(y_K)$ and $(z_C)$:
     - *Signed $2$-SAT ($144$ pairs):* Pure signed $2$-SAT over $\{y_K\} \cup \{z_C\}$ ($\mathsf{SL} = \mathsf{L}$).
     - *Safe-value on $T_{10}$ ($24$ pairs; value $c$ with $(0, c), (1, c) \in E_{12} \cap N_{12}$):* Setting $z_C := c$ for every component $C$ with $c \in U(C)$ is monotonically optimal; only components forced to $U(C) = \{1-c\}$ constrain $T_{01}$, so a solution exists iff every component $K$ retains a valid $y_K \in U(K)$ compatible with all forced-$(1-c)$ components $C$ ($\mathsf{SL} = \mathsf{L}$).
     - *$T_{01}$-forcing ($72$ pairs) or $T_{10}$-forcing ($12$ pairs):* For $T_{01}$-forcing, branch on $T_{10}$ monochromatic ($M|_{T_{10}} \equiv 0$ or $1$, checking each $K$ and $C$ independently in $\mathsf{SL}$) vs. guessing mixed $w_0, w_1 \in T_{10}$ ($M(w_0) = 0, M(w_1) = 1$; $O(n^2)$ choices), which uniquely determines $M|_{T_{01}}$ in $\mathsf{FO}$ and leaves independent consistency checks on every $K$ and $C$ ($\mathsf{SL} = \mathsf{L}$). $T_{10}$-forcing is symmetric (branching on $T_{01}$ monochromatic vs. mixed $u_0, u_1 \in T_{01}$).
     - *Ferrers ($4$ pairs; WLOG $(\mathrm{IMP}, \mathrm{RIMP})$ up to $0 \leftrightarrow 1$ flips on $T_{01}, T_{10}$):* By the exact degree-cut characterization of Bucket C5 below, every valid solution has either $S_1 = \{w \in T_{10} : M(w) = 1\} \in \{\emptyset, T_{10}\} \cup \{N_{T_{10}}(u) : u \in T_{01}\}$ (fixing all of $M|_{T_{10}}$ and every $u \in T_{01}$ outside the unconstrained twin class $N_{T_{10}}^{-1}(S_1)$) or $A_0 = \{u \in T_{01} : |N_{T_{10}}(u)| \ge k\}$ ($0 \le k \le |T_{10}| + 1$, fixing all of $M|_{T_{01}}$ and every $w \in T_{10}$ outside $N_{T_{01}}^{-1}(A_0)$). Checking component consistency over these $O(n)$ $\mathsf{TC}^0$-definable cuts lies in $\mathsf{SL} = \mathsf{L}$.
   - If $E_{01} = A \times B$ (or symmetrically $E_{02} = A \times B$): $E_{01}$ imposes only unary pins on $R_0$ and $T_{01}$, leaving the three-block chain $R_0 \xleftrightarrow{E_{00}} L_0 \xleftrightarrow{E_{02}} T_{10} \xleftrightarrow{(E_{12}, N_{12})} T_{01}$ with arbitrary unary lists (if $E_{00}$ or $E_{02}$ is also a unary product, the chain splits into decoupled `Check1` blocks $\subseteq \mathsf{L}$, so assume both $E_{00}, E_{02}$ are non-unary). Apply Helper Lemma 3.1(ii) to $(T_{10}, T_{01})$:
     - If $(E_{12}, N_{12})$ is *not* signed $2$-SAT (safe-value, forcing, or Ferrers), Helper Lemma 3.1(ii) branches in $\mathsf{TC}^0$ ($O(n^2)$ choices) so that either $M|_{T_{10}}$ is completely fixed (leaving `Check1` on $(L_0, R_0)$ $\implies \mathsf{L}$) or $T_{01}$ collapses to pure unary pins on $T_{10}$ (leaving $(R_0, L_0, T_{10})$, identical to same-side Case 1 $\implies \mathsf{L}$).
     - If $(E_{12}, N_{12})$ *is* signed $2$-SAT and $E_{02} \in \{\mathrm{EQ}, \mathrm{NEQ}\}$: since C2 failed, $E_{00} \in \{\mathrm{NAND}, \mathrm{OR}\}$ forbids $(c, c)$ on edges of $R_0 \times L_0$; setting every free vertex of $R_0$ to the safe value $1-c$ reduces $R_0$ to unary pins on $L_0$, leaving pure signed $2$-SAT on $L_0 - T_{10} - T_{01}$ ($\mathsf{SL} = \mathsf{L}$).
     - If $(E_{12}, N_{12})$ *is* signed $2$-SAT and $|E_{02}| = 3$ (forbidding one pair $(a, b)$ on edges of $L_0 \times T_{10}$):
       - On the left block $R_0 - L_0$: if $E_{00} \in \{\mathrm{NAND}, \mathrm{OR}\}$ (forbidding $(c, c)$), setting free vertices of $R_0$ to $1-c$ yields unary lists on $L_0$; if $E_{00} \in \{\mathrm{EQ}, \mathrm{NEQ}\}$, every connected component $K$ of the bipartite graph $(L_0, R_0, E_{00})$ forces all of $K \cap L_0$ to a single value $y_K \in \{0, 1\}$ (since paths between vertices of $L_0$ have even length), so Reingold ($\mathsf{SL} = \mathsf{L}$) checks local consistency of every $K$ and identifies the set $F_{L_0} \subseteq L_0$ of vertices whose component is forced to $y_K = a$.
       - On the right block $T_{10} - T_{01}$: if both $E_{12}, N_{12} \in \{\mathrm{EQ}, \mathrm{NEQ}\}$, the complete bipartite signed graph on $T_{10} \times T_{01}$ admits at most $2$ global assignments (if $T_{01} = \emptyset$, set $M|_{T_{10}} \equiv 1-b$; otherwise branch on $M(u_0) \in \{0, 1\}$ for one $u_0 \in T_{01}$, fixing all of $M|_{T_{10}}$ and verifying no edge $(l, w) \in E_{02}$ has $l \in F_{L_0}$ and $M(w) = b$). Otherwise, one of $E_{12}, N_{12}$ is a unary product $R_2 = A' \times B'$ (whose $\mathsf{FO}$-computable unary pins eliminate $R_2$ completely) and the other is $R_1 \in \{\mathrm{EQ}, \mathrm{NEQ}\}$ (or both are unary products, already Case 1). Every connected component $C$ of the bipartite $R_1$-graph on $T_{10} \times T_{01}$ forces all of $C \cap T_{10}$ to a single value $z_C \in \{0, 1\}$, so Reingold ($\mathsf{SL} = \mathsf{L}$) checks local consistency of every $C$ and identifies the set $F_{T_{10}} \subseteq T_{10}$ of vertices whose component is forced to $z_C = b$.
       - **Depth-1 Monotonicity:** A valid global assignment exists iff all left and right components are locally consistent **and** no edge $(l, w) \in (L_0 \times T_{10}) \cap E$ satisfies $l \in F_{L_0}$ and $w \in F_{T_{10}}$ (necessity is immediate; for sufficiency, assign every unforced left component $y_K := 1-a$ and every unforced right component $z_C := 1-b$, satisfying every edge of $E_{02}$). Thus every coupled C3 tuple lies in $\mathsf{SL} = \mathsf{L}$.
4. **Bucket C4 — Restricted $E_{12}$ or $N_{12}$ ($13{,}528$ tuples):** All of $E_{00}, E_{01}, E_{02}$ are non-unary signal relations ($\in \{\mathrm{EQ}, \mathrm{NEQ}, \mathrm{OR}, \mathrm{NAND}, \mathrm{IMP}, \mathrm{RIMP}\}$), and at least one of $E_{12}, N_{12}$ is either a unary product (including $\emptyset$ and $\text{full}$) or lies in $\{\mathrm{EQ}, \mathrm{NEQ}\}$. Exhaustively (verified in `verify.py`), all $13{,}528$ tuples fall into four disjoint $\mathsf{L}$-decidable subcases:
   - *Subcase (i) — Both $E_{12}, N_{12}$ are unary products ($7{,}656$ tuples):* Every edge and non-edge in $T_{01} \times T_{10}$ reduces to $\mathsf{FO}$-computable unary pins on $T_{01}$ and $T_{10}$, decoupling them into the three-block chain $T_{01} \xleftrightarrow{E_{01}} R_0 \xleftrightarrow{E_{00}} L_0 \xleftrightarrow{E_{02}} T_{10}$. If $|E_{01}| = 3$ (or $|E_{02}| = 3$), setting every free vertex of $T_{01}$ (or $T_{10}$) to its safe value collapses that endpoint to unary pins on $R_0$ (or $L_0$), reducing to same-side Case 1 ($\mathsf{L}$). Otherwise $E_{01}, E_{02} \in \{\mathrm{EQ}, \mathrm{NEQ}\}$ and $|E_{00}| = 3$ (forbidding $(c, c)$), solved directly in $\mathsf{SL} = \mathsf{L}$ by the exact Depth-1 Monotonicity test above on bipartite components of $(T_{01}, R_0, E_{01})$ vs. $(L_0, T_{10}, E_{02})$!
   - *Subcase (ii) — One of $E_{12}, N_{12}$ is a unary product $R_2 = A \times B \neq \text{full}$ and the other is $R_1 \in \{\mathrm{EQ}, \mathrm{NEQ}\}$ or $|R_1| = 3$ ($5{,}376$ tuples):* Since $R_2 \neq \text{full}$, either $|A| \le 1$ or $|B| \le 1$; assume $|A| \le 1$ by symmetry, and let $I_{01} \subseteq T_{01}$ be the vertices with *no* $R_2$-pair to $T_{10}$ (so every $u \in I_{01}$ has an $R_1$-pair to **every** vertex of $T_{10}$, while every $u \in T_{01} \setminus I_{01}$ is pinned to $A$, rejecting if $A = \emptyset$ and $I_{01} \neq T_{01}$).
     - If $R_1 \in \{\mathrm{EQ}, \mathrm{NEQ}\}$: when $I_{01} = \emptyset$, all of $T_{01}$ is fixed to $A$ (reducing to Case 1 on $R_0, L_0, T_{10}$); when $I_{01} \neq \emptyset$, pick $u^* \in I_{01}$ and branch on $M(u^*) \in \{0, 1\}$ — each branch fixes all of $M|_{T_{10}}$ to a constant (reducing to Case 1 on $T_{01}, R_0, L_0$).
     - If $|R_1| = 3$ (forbidding $(a, b)$): either $M|_{I_{01}} \equiv 1-a$ (fixing **all** of $T_{01} = I_{01} \sqcup (T_{01} \setminus I_{01})$, reducing to Case 1 on $R_0, L_0, T_{10}$), or some $u^* \in I_{01}$ has $M(u^*) = a$, which forces **all** of $M|_{T_{10}} \equiv 1-b$ (reducing to Case 1 on $T_{01}, R_0, L_0$).
   - *Subcase (iii) — Both $E_{12}, N_{12} \in \{\mathrm{EQ}, \mathrm{NEQ}\}$ ($272$ tuples):* If $T_{01} = \emptyset$ or $T_{10} = \emptyset$, reduce to Case 1; otherwise the complete bipartite signed graph on $T_{01} \times T_{10}$ admits at most $2$ global assignments ($M(u_0) \in \{0, 1\}$ for one $u_0 \in T_{01}$ fixes all of $T_{10}$ and $T_{01}$), leaving `Check1` on $(L_0, R_0)$ ($\mathsf{L}$).
   - *Subcase (iv) — One of $E_{12}, N_{12}$ is $R_{\mathrm{eq}} \in \{\mathrm{EQ}, \mathrm{NEQ}\}$ and the other is $R_3$ of size $3$ forbidding $(a, b)$ ($224$ tuples):*
     - If $(a, b) \notin R_{\mathrm{eq}}$ ($32$ tuples): then $(a, b) \notin E_{12} \cup N_{12}$ is forbidden across **all** pairs in $T_{01} \times T_{10}$, so either $M|_{T_{01}} \equiv 1-a$ or $M|_{T_{10}} \equiv 1-b$ ($2$ $\mathsf{FO}$ branches, each reducing to Case 1 $\implies \mathsf{L}$!).
     - If $(a, b) \in R_{\mathrm{eq}}$ ($192$ tuples): let $H = (T_{01}, T_{10}, \text{$R_{\mathrm{eq}}$-pairs})$, let $I_{01}, I_{10}$ be its isolated vertices, and let $C_1, \dots, C_r$ be its nontrivial connected components ($C_k = (A_k, B_k)$). Each $C_k$ has two $R_{\mathrm{eq}}$-states: State $1$ sets $(A_k, B_k) \equiv (a, b)$ and State $0$ sets $(A_k, B_k) \equiv (1-a, 1-b)$. Between distinct components $C_k \neq C_{k'}$, all cross-pairs obey $R_3$ (forbidding $(a, b)$), so **at most one** component $C^*$ can take State $1$, yielding three $\mathsf{L}$-checkable branches (via Reingold on $H$):
       1. Guess the unique State-$1$ component $C^*$ ($r \le n$ choices): all other $C_k$ take State $0$, $I_{01} \equiv 1-a$, and $I_{10} \equiv 1-b$. All of $T_{01} \cup T_{10}$ is fixed, leaving `Check1` on $(L_0, R_0)$ ($\mathsf{L}$).
       2. All $C_k$ take State $0$ and $I_{01} \equiv 1-a$: all of $T_{01}$ is fixed, reducing to Case 1 on $(R_0, L_0, T_{10})$ ($\mathsf{L}$).
       3. All $C_k$ take State $0$ and $I_{10} \equiv 1-b$: all of $T_{10}$ is fixed, reducing to Case 1 on $(T_{01}, R_0, L_0)$ ($\mathsf{L}$).
5. **Bucket C5 — The 16 Ferrers + Signed-$2$-SAT Tuples ($16$ tuples):** Exhaustive search over all $524{,}288$ tuples shows that the *only* 16 remaining tuples have $E_{00}, E_{01}, E_{02} \in \{\mathrm{EQ}, \mathrm{NEQ}\}$ (signed $2$-SAT!) and $(E_{12}, N_{12})$ equal to the Ferrers pair $(\mathrm{IMP}, \mathrm{RIMP})$ or $(\mathrm{NAND}, \mathrm{OR})$ (identical up to flipping $M|_{T_{10}}$). By the exact degree-cut characterization on $(T_{01}, T_{10})$: for every solution $M$, either $B_1 = N_{T_{10}}(a^*)$ for some $a^* \in T_{01}$ (or $\emptyset$ or $T_{10}$), which fixes all of $T_{10}$ and fixes every $a \in T_{01}$ except the single unconstrained false-twin class $\{a \in T_{01} : N_{T_{10}}(a) = B_1\}$; or no vertex of $T_{01}$ has degree $|B_1|$, in which case $A_0 = \{a \in T_{01} : |N_{T_{10}}(a)| \ge k\}$ for some $k \in \{0, \dots, |T_{10}|+1\}$ fixes all of $T_{01}$ and fixes every $w \in T_{10}$ except the single unconstrained twin class $\{w \in T_{10} : N_{T_{01}}(w) = A_0\}$. In either case, trying all $O(n)$ candidates leaves a pure signed $2$-SAT instance ($E_{00}, E_{01}, E_{02} \in \{\mathrm{EQ}, \mathrm{NEQ}\}$ with pinned vertices), solvable in $\mathsf{SL} = \mathsf{L}$.

Every single case lies in $\mathsf{L}$, completing the proof of Theorem 3. $\square$

---

### 3.3 Theorem 4 ($\overline{\mathrm{FD}}_{\mathrm{bipartite}}(E_1 aaa) = \mathsf{L}$)

#### Part A: Lower Bound $\overline{\mathrm{FD}}_{\mathrm{bipartite}}(E_1 aaa) \supseteq \mathsf{L}$
Consider the $P_3$-only $E_1 aaa$ sentence $\phi_{\text{P3-L}}$ forbidding the three induced $P_3$ patterns $(0, 0, 0)$, $(0, 1, 0)$, and $(1, 1, 1)$ (on $x - y - z$ with $x \neq z$, $E(x, y) \land E(y, z)$):
$$\phi_{\text{P3-L}} \;=\; \exists M \forall x \forall y \forall z\,\Big[
  (E(x, y) \land E(y, z) \land x \neq z) \;\to\; \big((M(x) \lor M(z)) \land \neg(M(x) \land M(y) \land M(z))\big)
\Big].$$
**Structural Analysis of $\phi_{\text{P3-L}}$:**
1. At any vertex $u$ with $\deg(u) \ge 3$: if $M(u) = 1$, then at most one neighbor can have $M = 0$ (no $(0, 1, 0)$) and at most one neighbor can have $M = 1$ (no $(1, 1, 1)$), impossible since $\deg(u) \ge 3$. Hence **$M(u) = 0$ is forced**, and at most one neighbor of $u$ can have $M = 0$ (no $(0, 0, 0)$). Letting $b_{u, e} := 1 - M(v) \in \{0, 1\}$ for each edge $e = \{u, v\}$ incident to $u$, we have $\sum_{e \ni u} b_{u, e} \le 1$.
2. Along any length-$L$ path $u = v_0 - v_1 - \dots - v_L = w$ of internal degree-$2$ vertices between two vertices $u, w$ of degree $\ge 3$ (so $M(u) = M(w) = 0$), direct truth-table enumeration of the binary relation $R_L(b_u, b_w)$ yields:
   - $L = 1$: $\{(1, 1)\}$; $L = 2$: $\emptyset$ (UNSAT); $L = 3$: $\{(0, 0)\}$; $L = 4$: $\{(0, 1), (1, 0)\}$ ($\mathrm{NEQ}$); $L = 5$: $\{(1, 1)\}$; $L = 6$: $\{(0, 0)\}$; $L = 7$: $\{(0, 0), (0, 1), (1, 0)\}$ ($\mathrm{NAND}$); $L = 8$: $\{(0, 1), (1, 0), (1, 1)\}$ ($\mathrm{OR}$); $L = 9$: $\{(0, 0), (1, 1)\}$ ($\mathrm{EQ}$); $L = 10$: $\mathrm{NAND}$; $L \ge 11$: $\mathrm{FULL}$ (actually $L=11$ is $\mathrm{FULL}$, and by inductive check every $L \ge 11$ allows $(0, 0)$).
3. At a *cap* vertex $c$ connected to two degree-$1$ leaves $d_1, d_2$ and one path endpoint $v$: $\deg(c) = 3$ forces $M(c) = 0$; setting $M(d_1) = M(d_2) = 1$ ($b = 0$) leaves $b_{c, v} \in \{0, 1\}$ completely free!

**$\mathsf{FO}$-Reduction from $\mathrm{not\text{-}UFA}$:** Given a two-tree forest $(T_1 \sqcup T_2, u, v)$ ($u \neq v$), construct a bipartite basic graph $G$:
1. Replace every edge $\{x, y\}$ of $T_1 \sqcup T_2$ by a length-$4$ path ($x - p_1 - p_2 - p_3 - y$, forcing $b_x + b_y = 1$).
2. Attach a length-$5$ path from $u$ to a fresh cap $c_u$ (forcing $b_{u, e_u} = 1$), and a length-$5$ path from $v$ to a fresh cap $c_v$ (forcing $b_{v, e_v} = 1$).
3. Unconditionally attach three length-$3$ paths to fresh caps at every vertex $x \in V(T_1 \sqcup T_2)$ (pure $\mathsf{FO}$: guarantees $\deg_G(x) \ge 3$ for every tree vertex without counting degree, and imposes $b = 0$ on those three dummy ports).

Since every length-$4$ path has even length, all vertices of $T_1 \sqcup T_2$ lie on shore $U$, and all attached trees ($L=3, 5$ paths + leaves) are bipartite, so $G$ is bipartite. For any tree component $T$ of $T_1 \sqcup T_2$: orienting each length-$4$ edge $\{x, y\}$ toward the unique endpoint with $b = 1$ gives an orientation of $T$ in which every unmarked vertex has in-degree $\le 1$ and every marked vertex ($u$ or $v$, which already spends its $b = 1$ on its length-$5$ path) has in-degree $0$. Since a tree $T$ with $n_T$ vertices has $n_T - 1$ edges and total available in-degree capacity $n_T - k_T$ (where $k_T \in \{0, 1, 2\}$ is the number of $\{u, v\}$ in $T$), such an orientation exists iff $n_T - 1 \le n_T - k_T \iff k_T \le 1$ for both trees (clearly necessary by counting edges vs. capacity, and sufficient by orienting every edge away from the unique marked vertex in $T$). Thus $G \models \phi_{\text{P3-L}} \iff u$ and $v$ lie in different trees.

#### Part B: Upper Bound $\mathrm{FD}_{\mathrm{bipartite}}(E_1 aaa) \subseteq \mathsf{L}$
Let $\phi = \exists M \forall x \forall y \forall z\,\psi(x, y, z, E, M)$ be any $E_1 aaa$ sentence over finite bipartite basic graphs $G = (V, E)$. (Graphs with $|V| \le 2$ are checked in $\mathsf{FO}$, so assume $|V| \ge 3$.) Because $G$ is bipartite (triangle-free), the formula $\phi$ specifies allowed symmetric color patterns on:
- vertices ($U \subseteq \{0, 1\}$; if $|U| \le 1$, $\mathsf{FO}$),
- edges $S_E \subseteq \{00, 01, 11\}$ and non-edges $S_{\bar E} \subseteq \{00, 01, 11\}$,
- induced $P_3$ ($x - y - z$): $S_{P_3} \subseteq \{0{:}00, 0{:}01, 0{:}11, 1{:}00, 1{:}01, 1{:}11\}$ (center:leaves),
- induced $K_2 + K_1$ ($x - y$; isolated $z$): $S_{K_2+K_1} \subseteq \{00;0, 00;1, 01;0, 01;1, 11;0, 11;1\}$,
- induced $3K_1$: $S_{3K_1} \subseteq \{000, 001, 011, 111\}$.

Let $Z := V \setminus M$. We exhaustively classify all possible sentences $\phi$ into $\mathsf{FO}$ and $\mathsf{L}$:

**Case 1 ($S_E \neq \text{full}$ or $S_{\bar E} \neq \text{full}$):**
- If $00 \notin S_{\bar E}$ (or $11 \notin S_{\bar E}$), then $Z$ (or $M$) is a clique in $G$, so $|Z| \le 2$ (or $|M| \le 2$), decidable in $\mathsf{FO}$.
- If $01 \notin S_{\bar E}$, every non-edge is monochromatic, so every connected component of the complement $\bar G$ is monochromatic; for bipartite $G$, $\bar G$ is connected unless $G$ is complete bipartite $K_{a, b}$ (in which case each shore is monochromatic, $\mathsf{FO}$) or $G$ has an isolated vertex ($\bar G$ connected, $M = \emptyset$ or $V$, $\mathsf{FO}$).
- If $00 \notin S_E$ (or $11 \notin S_E$), this implies $00;0 \notin S_{K_2+K_1}$ and $0{:}00 \notin S_{P_3}$ (or $11;1, 1{:}11$ respectively), and never blocks a bipartition shore $M = U$; hence either $M = U$ satisfies all bipartite graphs ($\mathsf{FO}$) or the induced $(S_{P_3}, S_{K_2+K_1})$ falls into Case 3 below (whose proofs handle arbitrary additional $\forall x \forall y \forall z$ constraints, including $00 \notin S_E$ and $11 \notin S_E$).
- If $01 \notin S_E$, every connected component $C$ of $G$ is monochromatic ($M|_C \equiv 0$ or $1$). Each component $C$ has a locally $\mathsf{FO}$-checkable allowed color list $L(C) \subseteq \{0, 1\}$ and belongs to one of three cross-component structural types ($K_1$, $K_2$, or $|C| \ge 3$, since bipartite graphs are triangle-free so $|C| \ge 3$ contains both an edge and a non-edge). Validity of all cross-component $S_{\bar E}, S_{K_2+K_1}, S_{3K_1}$ constraints depends only on the counts of components of each type assigned colors $0$ and $1$, capped at $3$. Computing component counts per `(type, L(C))` (capped at $6$) via Reingold (2008) decides the sentence in $\mathsf{L}$.

**Case 2 ($S_{3K_1} \neq \text{full}$):**
- If $000 \notin S_{3K_1}$ (or $111 \notin S_{3K_1}$): on any bipartition $V = U \sqcup W$, both $U$ and $W$ are independent sets, so $|Z \cap U| \le 2$ and $|Z \cap W| \le 2$, giving $|Z| \le 4$ (or $|M| \le 4$) — pure $\mathsf{FO}$!
- If $001 \notin S_{3K_1}$ (and symmetrically $011 \notin S_{3K_1}$): check $|Z| \le 3$ or $|M| \le 1$ in $\mathsf{FO}$. Otherwise $|Z| \ge 4$ and $|M| \ge 2$. Pick any $m \in M$. The non-neighbors $A := Z \setminus N(m)$ of $m$ in $Z$ cannot contain two non-adjacent vertices $z_1, z_2$ (else $\{z_1, z_2, m\}$ is a forbidden $001$ $3K_1$), so $A$ is a clique in $G$, hence $|A| \le 2$. Since $|Z| \ge 4$, $|Z \cap N(m)| \ge 2$; pick two distinct $z_1, z_2 \in Z \cap N(m)$. Because $N(m)$ is an independent set, every other vertex $w \in N(m) \setminus \{z_1, z_2\}$ is non-adjacent to both $z_1$ and $z_2$, so $w \in M$ would form a forbidden $001$ $3K_1$ with $\{z_1, z_2\}$. Therefore $N(m) \subseteq Z$, which forces **$Z = N(m) \cup A$** with $|A| \le 2$! Guessing $(m, A)$ ($O(n^3)$ choices) uniquely determines $M = V \setminus Z$ and checks $\forall x \forall y \forall z\,\psi$ in pure $\mathsf{FO}$!

**Case 3 ($S_E = S_{\bar E} = S_{3K_1} = \text{full}$).**
Notice that if $\{0{:}00, 00;0\} \subseteq S_{P_3} \cup S_{K_2+K_1}$, then $M = \emptyset$ satisfies every bipartite graph ($\mathsf{FO}$); if $\{1{:}11, 11;1\}$ are allowed, $M = V$ works ($\mathsf{FO}$); if $\{0{:}11, 1{:}00, 01;0, 01;1\}$ are all allowed, any bipartition shore $M = U$ works ($\mathsf{FO}$). Thus, up to $0 \leftrightarrow 1$ symmetry, every nontrivial formula must forbid at least one of the **8 minimal forbidden triples** (mechanically verified across all $4{,}096$ $(S_{P_3}, S_{K_2+K_1})$ pairs in `verify.py`). We prove every strengthening of each of the 8 triples lies in $\mathsf{L}$:

*Structural Lemmas (for any bipartite $G = (U \sqcup W, E)$):*
- **(L-Biclique):** If $00;0 \notin S_{K_2+K_1}$, then $G[Z]$ has no induced $K_2 + K_1$, so $G[Z]$ is either (a) an independent set, or (b) a single complete bipartite graph $K_{a, b}$ ($a, b \ge 1$) with no isolated vertices. (*Proof:* If $G[Z]$ has an edge $(x, y)$ with $x \in U, y \in W$, any $z \in Z \cap U$ is non-adjacent to $x$ and thus must be adjacent to $y$; symmetrically every $z' \in Z \cap W$ is adjacent to $x$, and then $(z, y)$ forces $E(z, z')$.)
- **(L-Twin):** If $01;0 \notin S_{K_2+K_1}$, then all vertices in $Z \cap U$ have the exact same neighborhood in $M \cap W$ (if $w \in M \cap W$ is adjacent to $z_1 \in Z \cap U$ and not $z_2 \in Z \cap U$, then $(z_1, w; z_2)$ is a forbidden $01;0$ $K_2 + K_1$). Symmetrically, all vertices in $Z \cap W$ have identical neighborhoods in $M \cap U$.

Now verify all 8 minimal forbidden triples (with arbitrary additional forbidden patterns in $P_3$ and $K_2 + K_1$):

1. **Triple 1 (`K:00;0, K:01;0, K:11;1`) & Triple 2 (`K:00;0, K:01;0, P3:1:11`):**
   By (L-Biclique), $G[Z]$ is edgeless or $K_{a, b}$ (so all vertices in $Z \cap U$ have identical neighborhoods in $Z \cap W$), and by (L-Twin) they also have identical neighborhoods in $M \cap W$. Hence $Z \cap U$ is contained in a single false-twin class $T_U$ of $G$, and $Z \cap W$ is contained in a single false-twin class $T_W$ of $G$; every vertex outside $T_U \cup T_W$ is forced into $M$. Because vertices within a false-twin class are automorphic, any $\forall x \forall y \forall z$ sentence depends only on the counts $\min(|Z \cap T_U|, 3), \min(|M \cap T_U|, 3), \min(|Z \cap T_W|, 3), \min(|M \cap T_W|, 3)$. Guessing representatives $z_U, z_W$ and those bounded counts decides the sentence in pure $\mathsf{FO}$!

2. **Triple 3 (`K:00;0, K:01;1, P3:1:11`):**
   If there are no $0$-$1$ edges, every component is monochromatic (already handled in Case 1, $\mathsf{L}$). If there is a $0$-$1$ edge $(z_0, m_0)$ with $z_0 \in Z \cap U, m_0 \in M \cap W$, then for every $m \in M \cap U$, $\neg E(m, z_0)$ and $01;1$ forbidden force $E(m, m_0)$; since $G[M]$ has max degree $\le 1$ ($1{:}11$ forbidden), $|M \cap U| \le 1$! By dual (L-Twin), all vertices of $M \cap W$ have the exact same neighborhood in $Z \cap U$, and at most one can be adjacent to the $\le 1$ vertex of $M \cap U$. Thus $M \cap W$ lies in at most two false-twin classes (one of size $\le 1$); guessing their representatives and counts capped at $3$ decides the sentence in pure $\mathsf{FO}$!

3. **Triple 4 (`K:00;0, K:11;1, P3:0:11`):**
   By (L-Biclique), both $G[Z]$ and $G[M]$ are either edgeless or a single biclique. Check all 4 subcases:
   - *(ind, ind):* $M$ and $Z$ are a bipartition of $G$; $0{:}11$ forbidden forces $\deg(z) \le 1$ for all $z \in Z$, so every component of max degree $\ge 2$ has its unique shore forced ($\mathsf{L}$).
   - *(ind, $K_{c, d}$):* $Z$ is an independent set, so all neighbors of $z \in Z$ lie in $M$; $0{:}11$ forbidden forces $\deg(z) \le 1$ for all $z \in Z$, so every vertex of degree $\ge 2$ is forced into $M$ (leaving only degree-$\le 1$ vertices, whose colors are determined by their $\le 1$ neighbor and twin counts in $\mathsf{FO}$).
   - *($K_{a, b}$, ind):* Set $k := |Z \cap U| \ge 1$. Every $w \in Z \cap W$ is adjacent to all $k$ vertices of $Z \cap U$ ($\deg(w) \ge k$), while every $w \in M \cap W$ has $N(w) \subseteq Z \cap U$ (as $G[M]$ is edgeless, so $\deg(w) \le k$); moreover, at most one $w_0 \in M \cap W$ can satisfy $\deg(w_0) = k$ (otherwise any $u \in Z \cap U$ would have two neighbors in $M \cap W$, violating $0{:}11$ forbidden). Thus $Z \cap W$ belongs to the $O(n^2)$ $\mathsf{TC}^0$-definable family $\{\{w \in W : \deg(w) \ge k\}\} \cup \{\{w \in W : \deg(w) \ge k\} \setminus \{w_0\} : \deg(w_0) = k\}$ ($1 \le k \le |U|$). For each candidate $Z \cap W$, every $u \in U$ is forced into $Z$ ($N(u) \supsetneq Z \cap W$), $M$ ($N(u) \subsetneq Z \cap W$), or a single false-twin class $\{u : N(u) = Z \cap W\}$ of which at most $1$ vertex can enter $M$ (by $0{:}11$ forbidden at any $w \in Z \cap W$). Checking any extra $\forall x \forall y \forall z$ rules takes $\mathsf{TC}^0 \subseteq \mathsf{L}$.
   - *($K_{a, b}$, $K_{c, d}$):* On the bipartite complement $H = (U, W, (U \times W) \setminus E)$, every edge of $H$ forbids both endpoints in $Z$ and both in $M$, so within every connected component $C_i$ of $H$ all vertices of $C_i \cap W$ receive the same color (and all of $C_i \cap U$ the opposite color). Once $M \cap W$ (hence $Z \cap W = W \setminus M$) is fixed, every $u \in U$ is forced into $Z$ or $M$ except when $|M \cap W| = 1$, where vertices adjacent to all of $W$ form one false-twin class (of which at most $1$ enters $M$ by $0{:}11$ at any $w \in Z \cap W$), checkable in $\mathsf{FO}$. If $|M \cap W| \le 2$, guess $M \cap W$ directly ($O(n^2)$ choices in $\mathsf{FO}$). Otherwise $|M \cap W| \ge 3$: if $M \cap W$ met $\ge 3$ components of $H$ (including singleton components), or met two components both having $\ge 2$ vertices in $M \cap W$, then every $u \in Z \cap U$ would lie outside at least two vertices of $M \cap W$ (hence be adjacent to them in $G$), violating $0{:}11$ forbidden! Thus $M \cap W$ consists of $C^* \cap W$ for a single component $C^*$ of $H$ plus optionally at most one extra component $C_2$ with $|C_2 \cap W| = 1$ (including isolated $W$-vertices of $H$). Guessing $C^*$ and the optional $C_2$ ($O(n^2)$ choices via Reingold on $H$) determines $M \cap W$ and decides the sentence in $\mathsf{L}$.

4. **Triple 5 (`K:00;0, P3:0:11, P3:1:11`):**
   Every vertex $v \in V$ has $|N(v) \cap M| \le 1$. If $G[Z]$ is edgeless, every vertex of degree $\ge 2$ is forced into $M$ ($\mathsf{FO}$). If $G[Z] = K_{a, b}$, guess one edge $(x, y)$ of $G[Z]$: every vertex outside $N(x) \cup N(y)$ is forced into $M$, while $|N(x) \cap M| \le 1$ and $|N(y) \cap M| \le 1$ allow guessing the $\le 2$ remaining vertices of $M$ in pure $\mathsf{FO}$!

5. **Triple 6 (`K:00;0, P3:1:00, P3:1:11`):**
   Every vertex in $V_{\ge 3} := \{v \in V : \deg_G(v) \ge 3\}$ has $M(v) = 0$ forced (pigeonhole on $1{:}00, 1{:}11$). Any additional forbidden pattern in $\{01;0, 01;1\}$ is already covered by Triples 2–3, leaving at most $\{00;1, 11;0, 11;1\}$ plus extra $P_3$ or $S_E$ rules. By (L-Biclique), $G[Z]$ is either edgeless or $K_{a, b}$ ($a = |Z \cap U| \ge 1, b = |Z \cap W| \ge 1$):
   - *Branch A ($G[Z]$ edgeless):* `00;1` is vacuous; $V_{\ge 3} \subseteq Z$ must be independent and $N(V_{\ge 3}) \subseteq M$. If extra `11;0` or `11;1` is forbidden, branch on no $1$-$1$ edge ($M, Z$ bipartition with $V_{\ge 2} \subseteq Z$ by `1:00`, pure $\mathsf{FO}$) vs. guessing a $1$-$1$ edge $(x, y)$: under `11;1` forbidden, (L-Biclique) + `1:11` forces $M = \{x, y\}$ ($\mathsf{FO}$); under `11;0` forbidden, `1:11` forces $(N(x) \cup N(y)) \setminus \{x, y\} \subseteq Z$ and `11;0` forces $V \setminus (N(x) \cup N(y)) \subseteq M$, uniquely fixing $M$ in pure $\mathsf{FO}$. Without extra `11;0`/`11;1`, $G - V_{\ge 3}$ decomposes into paths and cycles of max degree $\le 2$ whose interior colorings avoiding $0$-$0$ edges, `1:00`, and `1:11` are strictly deterministic period-$3$ ($0, 1, 1, 0, \dots$), checkable (with any extra $P_3$ constraints) in $\mathsf{L}$ via Reingold.
   - *Branch B ($G[Z] = K_{a, b}$, $a, b \ge 1$):* Split into four exact regimes (all decidable in pure $\mathsf{FO}$):
     - *$a \ge 3$ and $b \ge 3$:* Every vertex of $Z$ has degree $\ge 3$, so $Z = V_{\ge 3}$ and $M = V \setminus V_{\ge 3}$ are uniquely fixed ($\mathsf{FO}$).
     - *$a \le 2$ and $b \le 2$:* Guess $Z \cap U$ and $Z \cap W$ ($O(n^4)$ choices), fixing all of $Z$ and $M$ directly ($\mathsf{FO}$).
     - *$a = 2, b \ge 3$ (and symmetrically $a \ge 3, b = 2$):* $Z \cap U = U \cap V_{\ge 3} = \{u_1, u_2\}$ is uniquely fixed; every $w \in Z \cap W$ lies in $N(u_1) \cap N(u_2)$, and conversely every $w \in N(u_1) \cap N(u_2)$ must lie in $Z$ (else $u_1 - w - u_2$ is a forbidden `1:00` $P_3$), uniquely fixing $Z \cap W = N(u_1) \cap N(u_2)$ ($\mathsf{FO}$).
     - *$a = 1, b \ge 3$ (and symmetrically $a \ge 3, b = 1$):* $Z \cap U = U \cap V_{\ge 3} = \{u_1\}$ and $M \cap U = U \setminus \{u_1\}$ are uniquely fixed (requiring $\deg_G(u) \le 2$ for all $u \in M \cap U$), $W \setminus N(u_1) \subseteq M$, and $W \cap V_{\ge 3} \subseteq Z$ (must lie in $N(u_1)$). Every undecided $w \in W_? := N(u_1) \setminus V_{\ge 3}$ has $\deg_G(w) \le 2$, hence degree $\le 1$ in $G - u_1$: thus $W_?$ partitions into disjoint singletons (each with $\le 1$ neighbor in $M \cap U$, imposing purely local unary rules) and pairs $\{w_1, w_2\}$ sharing a common $u \in M \cap U$ (where `1:00` and `1:11` force $M(w_1) \neq M(w_2)$, contributing exactly $1$ vertex to $Z$ and $1$ to $M$ regardless of orientation). For extra $K_2 + K_1$ rules: `00;1` forbidden forces $M \cap U = \emptyset$ and $W \subseteq N(u_1)$ (since any $u \in M \cap U$ has $\deg(u) \le 2 < b$, missing some $w \in Z \cap W$, and any $w' \notin N(u_1)$ misses $u_1$ and $Z \cap W$); `11;0` forbidden forbids all $1$-$1$ edges (for any $1$-$1$ edge $(u, w)$, $\deg(u) \le 2 < b$ misses some $w' \in Z \cap W$); `11;1` forbidden either forbids all $1$-$1$ edges or forces $M = \{x, y\}$ (guessable in $\mathsf{FO}$). After applying all local rules, the remaining undecided vertices in $W_?$ are mutually independent free singletons whose partition into $Z$ and $M$ only affects the $P_3$ patterns centered at $u_1$ via $|Z \cap N(u_1)|$ and $|M \cap N(u_1)|$ capped at $3$, decidable in pure $\mathsf{FO}$.

6. **Triple 7 (`K:01;0, P3:0:00, P3:1:11`):**
   If there are no $0$-$1$ edges, every component is monochromatic of max degree $\le 1$ ($\mathsf{FO}$). If there is a $0$-$1$ edge $(z_1, w_1)$ with $z_1 \in Z \cap U, w_1 \in M \cap W$, then for every $z \in Z \cap W$, $\neg E(z, w_1)$ and $01;0$ forbidden force $E(z_1, z)$; since $G[Z]$ has max degree $\le 1$ ($0{:}00$ forbidden), $|Z \cap W| \le 1$! Guess the $\le 1$ vertex $w^* \in Z \cap W$, so $M \cap W = W \setminus \{w^*\}$. By (L-Twin), all vertices of $Z \cap U$ share one common neighborhood $N_M \subseteq M \cap W$. Every $u \in U$ with $\ge 2$ neighbors in $M \cap W$ is forced into $Z$ (by $1{:}11$ forbidden); if $|N_M| \ge 2$, then every $u \in U$ with $\le 1$ neighbor in $M \cap W$ is forced into $M$; if $|N_M| = 1$ (say $\{w_1\}$), at most $1$ vertex with $N(u) \cap (M \cap W) = \{w_1\}$ can enter $M$ (by $1{:}11$ forbidden at $w_1$). Pure $\mathsf{FO}$!

7. **Triple 8 (`P3:0:00, P3:0:11, P3:1:11`, dual to `P3:0:00, P3:1:00, P3:1:11` = $\phi_{\text{P3-L}}$):**
   Work in the dual form $\phi_{\text{P3-L}}$ ($S_{P_3} \subseteq \{0{:}01, 0{:}11, 1{:}01\}$).
   - If any additional $K_2 + K_1$ pattern in $\{00;0, 11;1, 01;0, 01;1\}$ is forbidden, we are already covered by Triples 1–7!
   - If $00;1 \notin S_{K_2+K_1}$: either no $0$-$0$ edge exists (so $S_{P_3} \subseteq \{0{:}11, 1{:}01\}$, where every degree-$\ge 3$ vertex has $M = 0$ and all its neighbors $M = 1$, giving deterministic period-$3$ paths in $\mathsf{L}$), or we guess a $0$-$0$ edge $(x, y)$: then $00;1$ forces $M = 0$ on $V \setminus (N(x) \cup N(y))$, and $0{:}00$ forces $M = 1$ on $(N(x) \cup N(y)) \setminus \{x, y\}$, uniquely fixing $M$ in pure $\mathsf{FO}$!
   - If $11;0 \notin S_{K_2+K_1}$: either no $1$-$1$ edge exists ($S_{P_3} \subseteq \{0{:}01, 0{:}11\}$, every $1$-vertex has degree $\le 1$, so $V_{\ge 2} \subseteq Z$ and $G[V_{\ge 2}]$ has max degree $\le 1$, $\mathsf{FO}$), or we guess a $1$-$1$ edge $(x, y)$: then $11;0$ forces $M = 1$ on $V \setminus (N(x) \cup N(y))$ (which therefore contains no degree-$\ge 3$ vertex and has max degree $\le 1$), while every $w \in N(x) \setminus \{y\}$ has $M(w) = 0$ (by $1{:}11$ forbidden at $x$) and every $u \in N(y) \setminus \{x\}$ has $M(u) = 0$ (by $1{:}11$ forbidden at $y$), uniquely fixing $M$ in pure $\mathsf{FO}$!
   - Finally, if $S_{K_2+K_1} = \text{full}$ (pure $P_3$): proper subsets of $\{0{:}01, 0{:}11, 1{:}01\}$ either force max degree $\le 2$ ($\mathsf{L}$), force $M = 0$ on degree $\ge 2$ ($\mathsf{FO}$), or give deterministic period-$3$ paths ($\mathsf{L}$). For the full set $S_{P_3} = \{0{:}01, 0{:}11, 1{:}01\}$ ($\phi_{\text{P3-L}}$ itself): cut $G$ at all vertices of degree $\ge 3$ (all forced to $M = 0$ with $\sum_{e \ni u} b_{u, e} \le 1$). Isolated components of max degree $\le 2$ (paths/cycles) are checked by a 4-state automaton in $\mathsf{L}$. Every dangling path to a leaf allows $b_u = 0$ (free; monotonically optimal). For paths of length $L$ between degree-$\ge 3$ vertices:
     - $L = 2$ is immediately UNSAT;
     - $L \in \{3, 6, 7, 9, 10\}$ and $L \ge 11$ all contain $(0, 0)$ in $R_L$, so replacing $(b_u, b_w)$ with $(0, 0)$ only weakens vertex capacity constraints $\sum b \le 1$ — hence all such paths can be **deleted** without changing satisfiability!
     - $L = 8$ ($\mathrm{OR}$) can always be tightened from $(1, 1)$ to $(1, 0)$, so it is **monotonically equivalent** to $L = 4$ ($\mathrm{NEQ}$: $b_u + b_w = 1$)!
     - $L \in \{1, 5\}$ ($\{(1, 1)\}$) marks both endpoints as having remaining capacity $0$ (reject immediately if any vertex is marked twice).
     Let $H$ be the multigraph whose vertices are the degree-$\ge 3$ vertices of $G$ and whose edges are the $L \in \{4, 8\}$ paths (including self-loops if both ends hit the same vertex). Then $G \models \phi_{\text{P3-L}}$ iff every edge of $H$ can be oriented so unmarked vertices have in-degree $\le 1$ and marked vertices have in-degree $0$ iff every connected component $C$ of $H$ satisfies $|E(C)| \le |V(C)| - k_C$ (where $k_C$ is the number of marked vertices in $C$: necessity is by edge-vs-capacity counting; sufficiency follows by orienting any spanning tree away from a marked vertex or cycle vertex, and orienting the at most one remaining cycle edge around the cycle!). Checking $|E(C)| \le |V(C)| - k_C$ for every connected component $C$ of $H$ lies in $\mathsf{L}$ (Reingold 2008 + counting vertices/edges/marks in a component in $\mathsf{L}$).

This completes the proof of Theorem 4. $\square$

---

## 4. Nondeterministic Logspace-Complete Classes ($\mathsf{NL}$)

### Theorem 5 ($\overline{\mathrm{FD}}_{\mathrm{bipartite}}(E_1 e e e aa) = \overline{\mathrm{FD}}_{\mathrm{bipartite}}(E_1 e^* aa) = \mathsf{NL}$)

*Proof.* The upper bound $\mathrm{FD}_{\mathrm{bipartite}}(E_1 e^* aa) \subseteq \mathsf{NL}$ is inherited from Gottlob–Kolaitis–Schwentick (2004, Theorem 3.2).

For the lower bound $\overline{\mathrm{FD}}_{\mathrm{bipartite}}(E_1 e e e aa) \supseteq \mathsf{NL}$, we reduce the $\mathsf{NL}$-complete problem $\mathrm{UNREACH}$ (given a directed graph $D = (V_D, A_D)$ and vertices $s, t \in V_D$, decide whether there is *no* directed path from $s$ to $t$ in $D$; $\mathsf{NL} = \mathsf{coNL}$ by Immerman–Szelepcsényi) to an explicit $E_1 e e e aa$ sentence $\phi_{\text{NL}} = \exists M \exists z_1 \exists z_2 \exists z_3 \forall x \forall y\,\psi(z_1, z_2, z_3, x, y, E, M)$.

**Formula $\phi_{\text{NL}}$:** For $x \notin \{z_1, z_2, z_3\}$, define its tag $\tau(x) := (E(x, z_1), E(x, z_2), E(x, z_3)) \in \{0, 1\}^3$, writing $T_{00} = (0,0,0)$, $T_{01} = (0,1,0)$, $T_{10} = (1,0,0)$, $T_{11} = (1,0,1)$, and $T_{001} = (0,0,1)$. The quantifier-free matrix $\psi$ asserts:
1. **Anchor $P_3$:** $E(z_1, z_2) \land E(z_2, z_3) \land \neg E(z_1, z_3)$ (forces $z_1, z_2, z_3$ pairwise distinct on loopless graphs).
2. **Forbidden tags:** $\tau(x) \notin \{(1,1,0), (0,1,1), (1,1,1)\}$ for all $x \notin \{z_1, z_2, z_3\}$.
3. **Unary forces:** $\tau(x) = T_{11} \to \neg M(x)$ and $\tau(x) = T_{001} \to M(x)$.
4. **Uniqueness & degree pinning:**
   - $(x \neq y \land \tau(x) = T_{001} \land \tau(y) = T_{001}) \to \bot$ (forces $|T_{001}| \le 1$);
   - $(x \neq y \land E(x, z_3) \land E(y, z_3) \land x \neq z_2 \land y \neq z_2) \to (M(x) \leftrightarrow \neg M(y))$ (forces $|N(z_3) \setminus \{z_2\}| \le 2$, hence $\deg(z_3) \le 3$).
5. **Edge rules** for distinct $x, y \notin \{z_1, z_2, z_3\}$ with $E(x, y)$:
   - $\{\tau(x), \tau(y)\} \in \{\{T_{00}\}, \{T_{00}, T_{01}\}, \{T_{00}, T_{10}\}\} \to (M(x) \leftrightarrow \neg M(y))$ ($\mathrm{XOR}$);
   - $\{\tau(x), \tau(y)\} = \{T_{01}, T_{10}\} \to \neg(M(x) \land M(y))$ ($\mathrm{NAND}$);
   - $\{\tau(x), \tau(y)\} \in \{\{T_{00}, T_{11}\}, \{T_{00}, T_{001}\}\} \to (M(x) \leftrightarrow M(y))$ ($\mathrm{EQ}$).

**$\mathsf{FO}$-Reduction $D \mapsto G(D, s, t)$:**
First pad $(D, s, t)$ in $\mathsf{FO}$ by adding six fresh vertices $s_{\mathrm{new}}, t_{\mathrm{dead}}, d_1, d_2, d_3, d_4$ and four arcs $(s_{\mathrm{new}}, s), (t, t_{\mathrm{dead}}), (d_1, d_2), (d_3, d_4)$, replacing $s$ by $s_{\mathrm{new}}$ (preserving reachability to $t$, while ensuring $s_{\mathrm{new}} \neq t$, $\mathrm{outdeg}(t) \ge 1$, and $|A'| \ge 4$). Now construct $G = (L \sqcup R, E)$:
- Anchors: $z_1, z_3 \in L$ and $z_2 \in R$, with edges $z_1 - z_2 - z_3$.
- Vertex nodes: $u_v \in L$ (tag $T_{00}$) for each $v \in V'$.
- Source/sink pins: $s' \in R$ (tag $T_{11}$, adjacent to $z_1, z_3, u_{s_{\mathrm{new}}}$) and $t' \in R$ (tag $T_{001}$, adjacent to $z_3, u_t$).
- Arc gadgets: for each arc $e = (u, v) \in A'$, add three fresh vertices $w_e \in R$ (tag $T_{10}$, adjacent to $z_1$), $a_e \in L$ (tag $T_{01}$, adjacent to $z_2$), $r_e \in R$ (tag $T_{00}$), and edges $u_u - w_e - a_e - r_e - u_v$.
- Degree pads: for every base vertex $b \in \{u_v\} \cup \{w_e, a_e, r_e\} \cup \{s', t'\}$, attach a private $K_{4, 4}$ (3 fresh same-side vertices + 4 fresh opposite-side vertices, all tag $T_{00}$, with $b$ joined to the 4 opposite-side vertices).

Then $G$ is bipartite, $\deg_G(z_3) = 3$ ($N(z_3) = \{z_2, s', t'\}$), $\deg_G(z_1) = 2 + |A'| \ge 6$, $\deg_G(z_2) = 2 + |A'| \ge 6$, and every other vertex has $\deg_G(v) \ge 4$.

**Anti-Cheat Uniqueness Proof for $(z_1', z_2', z_3')$:**
1. By Rule 4, $\deg_G(z_3') \le 3$, so **$z_3' = z_3$** uniquely.
2. Since $z_2' \in N(z_3) = \{z_2, s', t'\}$:
   - If $z_2' = t'$: then $z_1' \in N(t') \setminus \{z_3\} \subseteq L_0$ (not adjacent to $z_2$ or $s'$), so both $z_2$ and $s'$ lie in $T_{001}'$, violating $|T_{001}'| \le 1$.
   - If $z_2' = s'$ and $z_1' \neq z_1$: then $z_1' \in N(s') \setminus \{z_1, z_3\} \subseteq L_0$ is non-adjacent to both $z_2$ and $t'$, putting $\{z_2, t'\} \subseteq T_{001}'$, violating $|T_{001}'| \le 1$.
   - If $z_2' = s'$ and $z_1' = z_1$: then $z_2 \in T_{11}'$ (forces $M(z_2) = 0$) and $t' \in T_{001}'$ (forces $M(t') = 1$). Consider the padded outgoing arc $e_0 = (t, t_{\mathrm{dead}}) \in A'$: its vertices have tags $a_{e_0} \in T_{00}'$, $w_{e_0} \in T_{10}'$, and $u_t \in T_{00}'$. Because $a_{e_0}$ is adjacent to $z_2 \in T_{11}'$, $\mathrm{EQ}$ forces $M(a_{e_0}) = M(z_2) = 0$; the edge $a_{e_0} - w_{e_0}$ ($T_{00}' - T_{10}'$, $\mathrm{XOR}$) forces $M(w_{e_0}) = 1$; the edge $w_{e_0} - u_t$ ($T_{10}' - T_{00}'$, $\mathrm{XOR}$) forces $M(u_t) = 0$; yet $u_t$ is adjacent to $t' \in T_{001}'$, so $\mathrm{EQ}$ forces $M(u_t) = M(t') = 1$ — contradiction!
   Hence **$z_2' = z_2$** uniquely.
3. Since $z_1' \in N(z_2) \setminus \{z_3\} = \{z_1\} \cup \{a_e : e \in A'\}$: if $z_1' = a_e$, then $a_e$ is non-adjacent to both $s'$ and $t'$, putting $\{s', t'\} \subseteq T_{001}'$, violating $|T_{001}'| \le 1$. Hence **$z_1' = z_1$** uniquely!

**Equivalence at $(z_1, z_2, z_3)$:**
- $s' \in T_{11}$ forces $M(s') = 0$, and $s' - u_{s_{\mathrm{new}}}$ ($\mathrm{EQ}$) forces $M(u_{s_{\mathrm{new}}}) = 0$.
- $t' \in T_{001}$ forces $M(t') = 1$, and $t' - u_t$ ($\mathrm{EQ}$) forces $M(u_t) = 1$.
- For each arc $e = (u, v) \in A'$: $M(u_u) = 0 \xrightarrow{\mathrm{XOR}} M(w_e) = 1 \xrightarrow{\mathrm{NAND}} M(a_e) = 0 \xrightarrow{\mathrm{XOR}} M(r_e) = 1 \xrightarrow{\mathrm{XOR}} M(u_v) = 0$, enforcing $M(u_u) = 0 \implies M(u_v) = 0$! Conversely, if $M(u_u) = 1$, setting $M(w_e) = 0, M(a_e) = M(u_v), M(r_e) = 1 - M(u_v)$ satisfies all four edges regardless of $M(u_v) \in \{0, 1\}$.
- Every $K_{4, 4}$ pad on any base vertex $b$ is satisfied by setting its 3 same-side vertices to $M(b)$ (if $b \in T_{00} \cup T_{01} \cup T_{10}$, its edges to the 4 opposite-side $T_{00}$ vertices obey $\mathrm{XOR}$, so set the 4 opposite-side vertices to $1 - M(b)$; if $b \in \{s', t'\}$, its edges to the 4 opposite-side $T_{00}$ vertices obey $\mathrm{EQ}$, so set the 4 opposite-side vertices to $M(b)$ and the 3 same-side $T_{00}$ vertices to $1 - M(b)$!).

Therefore $G(D, s, t) \models \phi_{\text{NL}}$ iff there exists $M : V' \to \{0, 1\}$ with $M(s_{\mathrm{new}}) = 0$, $M(t) = 1$, and $M(u) = 0 \implies M(v) = 0$ for all $(u, v) \in A'$ iff there is no directed path from $s$ to $t$ in $D$. $\square$

---

## 5. $\mathsf{NP}$-Complete Classes (All 10 Minimal Prefixes)

Membership in $\mathsf{NP}$ follows from Fagin's Theorem. We prove $\mathsf{NP}$-hardness for all 10 minimal prefixes in Row 6 of Theorem 1 via explicit $\mathsf{FO}$-reductions producing finite bipartite basic graphs.

### 5.1 Theorem 6 ($\overline{\mathrm{FD}}_{\mathrm{bipartite}}(E_1 E_1 e aa) = \overline{\mathrm{FD}}_{\mathrm{bipartite}}(E_2 e aa) = \mathsf{NP}$)
Represent a color $c(x) \in \{0, 1, 2, 3\}$ by two monadic predicates $(M_1(x), M_2(x))$ for $E_1 E_1 e aa$, and equivalently by $(R(z, x), R(x, z))$ for $E_2 e aa$ (since for all $x \neq z$ the ordered pairs $(z, x)$ and $(x, z)$ are distinct and disjoint across distinct $x \in V \setminus \{z\}$, so $R$ ranges over all pairs of monadic predicates on $V \setminus \{z\}$!). Consider the single sentence
$$\phi_{\text{3col-pin}} \;=\; \exists M_1 \exists M_2 \exists z \forall x \forall y\,\Big[
  (x \neq z \to c(x) \neq 3)
  \;\land\;
  \big((E(x, y) \land x \neq z \land y \neq z) \to c(x) \neq c(y)\big)
  \;\land\;
  \big((E(z, x) \land E(z, y) \land x \neq y) \to c(x) \neq c(y)\big)
\Big].$$
Thus $G \models \phi_{\text{3col-pin}}$ iff there exists $z \in V(G)$ and a proper $3$-coloring $c : V(G) \setminus \{z\} \to \{0, 1, 2\}$ of $G - z$ such that all neighbors of $z$ have pairwise distinct colors (hence $\deg_G(z) \le 3$).

**$\mathsf{FO}$-Reduction from Monotone $\mathrm{NAE\text{-}3SAT}$:** Given variables $x_1, \dots, x_n$ and $3$-clauses $C_1, \dots, C_m$, build a bipartite graph $G = (U \sqcup W, E)$:
1. Anchor $z^* \in U$ adjacent to three palette vertices $p_0, p_1, p_2 \in W$.
2. Fixed color vertices $f_0, f_1, f_2 \in U$, with $f_k$ adjacent to $\{p_j : j \neq k\}$ (forcing $c(f_k) = c(p_k)$).
3. For each variable $x_i$, create five vertices $a_i, b_i', c_i, \bar a_i, b_i \in U$, connected to the palette so that $a_i, \bar a_i$ are adjacent to $p_2$ (avoiding color $2$, list $\{0, 1\}$), $b_i', b_i$ are adjacent to $p_0$ (avoiding color $0$, list $\{1, 2\}$), and $c_i$ is adjacent to $p_1$ (avoiding color $1$, list $\{2, 0\}$). Define the two-vertex transfer link $\mathrm{link}(u, v; f_\alpha, f_\beta)$ by adding $w_1, w_2 \in W$ with $N(w_1) = \{f_\alpha, u, v\}$ and $N(w_2) = \{f_\beta, u, v\}$. Wire:
   - $\mathrm{link}(a_i, b_i'; f_2, f_0)$ (forces $a_i = 0 \iff b_i' = 2$ and $a_i = 1 \iff b_i' = 1$);
   - $\mathrm{link}(b_i', c_i; f_0, f_1)$ (forces $b_i' = 1 \iff c_i = 0$ and $b_i' = 2 \iff c_i = 2$, so $a_i = 0 \iff c_i = 2$ and $a_i = 1 \iff c_i = 0$);
   - $\mathrm{link}(c_i, \bar a_i; f_1, f_2)$ (forces $\bar a_i = 1 - a_i$);
   - $\mathrm{link}(\bar a_i, b_i; f_2, f_0)$ (forces $a_i = 0 \iff b_i = 1$ and $a_i = 1 \iff b_i = 2$).
   Thus $a_i = 0 \iff (a_i, b_i, c_i) = (0, 1, 2)$ and $a_i = 1 \iff (a_i, b_i, c_i) = (1, 2, 0)$.
4. For each clause $C_j = (x_r, x_s, x_t)$, add a vertex $w_{C_j} \in W$ adjacent to $\{a_r, b_s, c_t\}$: $w_{C_j}$ admits a color in $\{0, 1, 2\}$ iff $\{c(a_r), c(b_s), c(c_t)\} \neq \{0, 1, 2\}$ iff $(a_r, a_s, a_t) \notin \{(0, 0, 0), (1, 1, 1)\}$!
5. Attach a fresh $K_{4, 4}$ degree pad (4 same-side + 4 opposite-side vertices, with the target vertex joined to the 4 opposite-side vertices) to every vertex $v \neq z^*$.

Then $\deg_G(z^*) = 3$ while $\deg_G(v) \ge 4$ for every $v \neq z^*$, uniquely pinning $z = z^*$. By $S_3$-symmetry of $3$-coloring, we may assume $c(p_k) = k$ ($k \in \{0, 1, 2\}$). Every $K_{4, 4}$ pad on $v$ is freely $3$-colorable for any $c(v) \in \{0, 1, 2\}$ (color its 4 same-side vertices $c(v)$ and its 4 opposite-side vertices any color $\neq c(v)$). Hence $G \models \phi_{\text{3col-pin}}$ iff the $\mathrm{NAE\text{-}3SAT}$ instance is satisfiable. $\square$

---

### 5.2 Theorem 7 ($\overline{\mathrm{FD}}_{\mathrm{bipartite}}(E_1 e aaa) = \mathsf{NP}$)
Consider the two-rule $E_1 e aaa$ sentence $\phi_{\text{E1eaaa}} = \exists M \exists z \forall x \forall y \forall w\,\psi$, where $V_0 := V \setminus (\{z\} \cup N(z))$ and $W_1 := N(z)$:
- **Rule 1 (on $V_0$):** Every induced $P_3$ ($x - y - w$ with $x, y, w \in V_0$, $x \neq w$) avoids $(0, 0, 0)$, $(0, 1, 0)$, and $(1, 1, 1)$ (identical to $\phi_{\text{P3-L}}$!).
- **Rule 2 (on $W_1 - V_0 - W_1$):** If $x, w \in W_1$ ($x \neq w$), $y \in V_0$, and $E(x, y) \land E(y, w)$, then $M(x) + M(y) + M(w) = 1$.

**$\mathsf{FO}$-Reduction from $\mathrm{Positive\ 1\text{-}in\text{-}3\ SAT}$** (3 distinct variables per clause): Given variables $x_1, \dots, x_n$ and clauses $C_1, \dots, C_m$, build a bipartite graph $G = (U \sqcup W, E)$ with anchor $z^* \in U$:
1. **Unique $z^*$-pinning:** Add two disjoint copies $H_1, H_2$ of $K_{2, 3}$ (sides $A_i \subseteq U$ of size $2$, $B_i \subseteq W$ of size $3$), and connect $z^*$ to exactly one vertex $b_1 \in B_1$ and one vertex $b_1' \in B_2$.
   - *Anti-cheat proof:* Any $z' \neq z^*$ touches at most one of $H_1, H_2$, leaving the other $K_{2, 3}$ intact inside $V_0'$. Under Rule 1, both vertices of $A_i$ have degree $3$ in $K_{2, 3}$ (forcing $M = 0$ on both), so any $b \in B_i$ forms a forbidden $(0, 0, 0)$ or $(0, 1, 0)$ $P_3$ — instant contradiction! Thus **$z = z^*$ is uniquely forced**. For $z = z^*$, $H_i - b_1 \cong C_4$ is satisfied inside $V_0$ by coloring $A_i$ with $(0, 1)$ and $B_i \setminus \{b_1\}$ with $(1, 0)$, and no $W_1 - V_0 - W_1$ $P_3$ touches $H_i$.
2. **Constant-$0$ vertex $z_0 \in W_1$:** Build an $L = 3$ path inside $V_0$: $q_1 - y_1 - r_1 - q_2$ where $q_1 \in W_0$ has two leaves in $U$ and $q_2 \in U$ has two leaves in $W_0$ (forcing $M(y_1) = 1$ by Rule 1!). Connect $y_1 \in U$ to two vertices $z_0, z_0' \in W_1$ (adjacent to $z^*$): Rule 2 forces $M(z_0) + 1 + M(z_0') = 1 \implies M(z_0) = M(z_0') = 0$.
3. **Variable vertices:** Create $v_1, \dots, v_n \in W_1$ (all adjacent to $z^*$).
4. **Clause gadgets:** For each clause $C_j = (x_r, x_s, x_t)$, build a length-$4$ $\mathrm{NEQ}$ path inside $V_0$: $q_{j,1} - y_{j,\mathrm{not}} - r_j - y_j - q_{j,2}$ (where $q_{j,1}, q_{j,2} \in W_0$ each have two leaves in $U$; by Section 3.3, Rule 1 forces $M(y_{j,\mathrm{not}}) \neq M(y_j)$!). Connect $y_{j,\mathrm{not}}$ to $\{z_0, v_s\} \subseteq W_1$ (Rule 2 forces $0 + M(y_{j,\mathrm{not}}) + M(v_s) = 1 \implies M(y_{j,\mathrm{not}}) = 1 - M(v_s)$, hence $M(y_j) = M(v_s)$!), and connect $y_j$ to $\{v_r, v_t\} \subseteq W_1$ (Rule 2 forces $M(v_r) + M(v_s) + M(v_t) = 1$!).

Because every $y \in U$ in Step 4 has at most two neighbors in $W_1$, no unintended $W_1 - V_0 - W_1$ triples arise, and $G \models \phi_{\text{E1eaaa}}$ iff the $\mathrm{Positive\ 1\text{-}in\text{-}3\ SAT}$ instance is satisfiable. $\square$

---

### 5.3 Theorem 8 ($\overline{\mathrm{FD}}_{\mathrm{bipartite}}(E_1 E_1 aaa) = \overline{\mathrm{FD}}_{\mathrm{bipartite}}(E_2 aaa) = \mathsf{NP}$)
Given any basic graph $H = (V_H, E_H)$ (instance of $\mathrm{3\text{-}COLORING}$), first construct in $\mathsf{FO}$ a connected graph $H'$ by adding a $K_{1, 4}$ star ($s^*$ adjacent to $t_1, t_2, t_3, t_4$) and, for each $v \in V_H$, a bridge vertex $b_v$ adjacent to $v$ and $t_1$. Then $H'$ is connected, $\deg_{H'}(s^*) = 4$, and $H'$ is $3$-colorable iff $H$ is $3$-colorable (given a $3$-coloring of $H$, set $c(t_1) = 0, c(s^*) = 1, c(t_2) = c(t_3) = c(t_4) = 0$, and $c(b_v) \in \{1, 2\} \setminus \{c(v)\}$). Now form the **$1$-subdivision** $G(H') = (U \sqcup W, E)$ where $U = V(H')$, $W = E(H')$, and each $w_e \in W$ ($e = \{u, v\}$) is adjacent to $u$ and $v$. Clearly $G(H')$ is a connected bipartite basic graph in which $\deg_{G(H')}(s^*) = 4$ and every $w_e \in W$ has $\deg_{G(H')}(w_e) = 2$.

- **For $E_1 E_1 aaa$:** With $c(x) \in \{0, 1, 2, 3\}$ encoded by $(M_1(x), M_2(x))$, let
  $$\phi_{\text{E1E1aaa}} \;=\; \exists M_1 \exists M_2 \forall x \forall y \forall z\,\Big[
    \big(E(x, y) \to (c(x) = 3 \leftrightarrow c(y) \neq 3)\big)
    \;\land\;
    \big((E(x, y) \land E(y, z) \land x \neq z \land c(y) = 3) \to c(x) \neq c(z)\big)
  \Big].$$
  Because $G(H')$ is connected, the first clause forces either $c^{-1}(3) = W$ (then the second clause enforces $c(u) \neq c(v)$ in $\{0, 1, 2\}$ for every edge $\{u, v\} \in E(H')$, i.e., a $3$-coloring of $H'$) or $c^{-1}(3) = U$ (impossible, since $c(s^*) = 3$ forces its $4$ distinct neighbors in $W$ to receive $4$ pairwise distinct colors from $\{0, 1, 2\}$!).
- **For $E_2 aaa$:** Let $\phi_{\text{E2aaa}} = \exists R \forall x \forall y \forall z\,\psi$ assert:
  1. $E(x, y) \to (R(x, x) \leftrightarrow \neg R(y, y))$ (partitions $G(H')$ into $A := \{v : \neg R(v, v)\}$ and $B := \{v : R(v, v)\}$);
  2. On $A$: $R$ is asymmetric ($\neg(R(x, y) \land R(y, x))$ for $x \neq y$); the relation $x \sim y :\equiv x = y \lor (\neg R(x, y) \land \neg R(y, x))$ is transitive and a congruence for $R$ ($(x \sim y \land R(y, z)) \to R(x, z)$); and $R$ has no transitive triangle ($(R(x, y) \land R(y, z)) \to R(z, x)$);
  3. On every $P_3$ ($x - y - z$, $x \neq z$) with $y \in B$: $R(x, z) \lor R(z, x)$ (i.e., $x \not\sim z$).

  *Correctness:* By (2), $R$ induces a tournament on the quotient $A / {\sim}$ in which every $3$ distinct classes form a directed $3$-cycle. Any tournament on $\ge 4$ vertices has a vertex of out-degree $\ge 2$ (as $\binom{4}{2} = 6 > 4$), yielding a transitive triangle; hence $|A / {\sim}| \le 3$ (conversely, any $3$-coloring $C_0, C_1, C_2$ of $A$ satisfies (2) by orienting $C_0 \to C_1 \to C_2 \to C_0$). By (1) and (3), $B = U$ is impossible (as $s^* \in U$ would force $4$ pairwise non-equivalent classes in $A / {\sim}$), so $B = W$ and $A / {\sim}$ is a proper $3$-coloring of $H'$. $\square$

---

### 5.4 Theorem 9 ($\overline{\mathrm{FD}}_{\mathrm{bipartite}}(E_1 aaaa) = \mathsf{NP}$)
Consider the one-line $E_1 aaaa$ sentence
$$\phi_{\text{E1aaaa}} \;=\; \exists M \forall w \forall x \forall y \forall z\,\Big[
  \big(E(w, x) \land E(w, y) \land E(w, z) \land x \neq y \land y \neq z \land x \neq z\big)
  \;\to\;
  \big(M(x) + M(y) + M(z) = 1\big)
\Big].$$
**$\mathsf{FO}$-Reduction from $\mathrm{Positive\ 1\text{-}in\text{-}3\ SAT}$** (with 3 distinct variables per clause, $m \ge 3$ clauses; pad if $m < 3$ by duplicating $C_1$):
Construct a bipartite graph $G = (U \sqcup W, E)$:
- Real clauses: $c_1, \dots, c_m \in W$.
- For every variable $i \in \{1, \dots, n\}$ and every clause index $j \in \{1, \dots, m\}$, create a variable copy $x_{i, j} \in U$, two auxiliary vertices $a_{i, j}, b_{i, j} \in U$, and two link clauses $L_{i, j}, R_{i, j} \in W$ with $N(L_{i, j}) = \{x_{i, j}, a_{i, j}, b_{i, j}\}$ and $N(R_{i, j}) = \{x_{i, (j \bmod m)+1}, a_{i, j}, b_{i, j}\}$.
- Connect $x_{i, j}$ to $c_j$ iff variable $x_i$ occurs in clause $C_j$.

*Correctness:* Because $G$ is bipartite, $\phi_{\text{E1aaaa}}$ decouples completely into independent constraints on $M|_U$ (from $w \in W$) and $M|_W$ (from $w \in U$).
- On $W$: every real clause $c_j$ and link clause $L_{i, j}, R_{i, j}$ has degree $3$, so $\phi_{\text{E1aaaa}}$ forces $M(x_{i, j}) + M(a_{i, j}) + M(b_{i, j}) = 1 = M(x_{i, (j \bmod m)+1}) + M(a_{i, j}) + M(b_{i, j})$, which forces $M(x_{i, 1}) = \dots = M(x_{i, m})$ (and admits valid $a_{i, j}, b_{i, j}$ for either common value!) and forces every real clause $c_j$ to have exact sum $1$.
- On $U$: every $a_{i, j}, b_{i, j}$ has degree $2$ (no $K_{1, 3}$); every $x_{i, j}$ has degree $2$ (if $x_i \notin C_j$) or degree $3$ with $N(x_{i, j}) = \{c_j, L_{i, j}, R_{i, j-1}\}$ (if $x_i \in C_j$). Setting $M(c_j) = 1$ for all real clauses and $M(L_{i, j}) = M(R_{i, j}) = 0$ for all link clauses unconditionally satisfies every $w \in U$ ($1 + 0 + 0 = 1$).

Hence $G \models \phi_{\text{E1aaaa}}$ iff the $\mathrm{Positive\ 1\text{-}in\text{-}3\ SAT}$ instance is satisfiable. $\square$

---

### 5.5 Theorem 10 ($\overline{\mathrm{FD}}_{\mathrm{bipartite}}(E_1 eae) = \mathsf{NP}$)
Consider the three-line $E_1 eae$ sentence
$$\phi_{\text{3sat-eae}} \;=\; \exists M \exists z \forall x \exists y\,\Big[
  \big(x = z \to (M(z) \land E(z, y) \land M(y))\big)
  \;\land\;
  \big(E(z, x) \to (E(x, y) \land y \neq z \land M(y))\big)
  \;\land\;
  \big((\neg E(z, x) \land x \neq z) \to (E(x, y) \land y \neq z \land \neg M(y) \land (M(x) \to \neg E(z, y)))\big)
\Big].$$
**$\mathsf{FO}$-Reduction from $\mathrm{3SAT}$** ($n \ge 1$ variables, $m \ge 1$ clauses): Build a bipartite graph $G = (U \sqcup W, E)$:
1. Anchor gadget: $z^*, b^* \in U$, $a^*, q^* \in W$, with edges $z^* - a^* - b^* - q^*$, plus two degree-$1$ leaves $\ell_{q, 1}, \ell_{q, 2} \in U$ attached to $q^*$.
2. Literals and variable checks: for each $i \in \{1, \dots, n\}$, create $x_i, \bar x_i \in U$ and $v_i \in W$ adjacent to $\{x_i, \bar x_i\}$. Also create two dummy variable pairs $(d_0^+, d_0^-, v_{d_0})$ and $(d_1^+, d_1^-, v_{d_1})$ identically.
3. Clauses: for each clause $C_j$, create $c_j \in W$ adjacent to $z^*$, its three literals in $U$, and two fresh degree-$1$ leaves $\ell_{c_j, 1}, \ell_{c_j, 2} \in U$.
4. Cyclic traps: for each $u \in \{x_1, \dots, x_n, \bar x_1, \dots, \bar x_n, b^*, d_1^+, d_1^-\}$, attach two trap vertices $t_{u, 1}, t_{u, 2} \in W$ (not adjacent to $z^*$), each with two fresh degree-$1$ leaves in $U$, where $t_{u, 1}$ is also adjacent to $\{u, d_0^+\}$ and $t_{u, 2}$ is also adjacent to $\{u, d_0^-\}$. For each $u \in \{d_0^+, d_0^-\}$, attach the same pair of two-leaf traps targeting $(d_1^+, d_1^-)$.

**Anti-Cheat Proof (Uniqueness of $z = z^*$):**
Call a vertex $w \in W$ a *2-leaf vertex* if it has two degree-$1$ leaves $\ell_1, \ell_2 \in U$ (namely $q^*$, all $c_j$, and all traps $t_{u, 1}, t_{u, 2}$).
1. No 2-leaf vertex $w$ can be $z$: $\ell_1 \in N(w)$ has no neighbor $y \neq w$, failing the $E(z, x)$ clause.
2. No leaf $\ell_1$ of a 2-leaf vertex $w$ can be $z$: $x = z = \ell_1$ forces $M(w) = 1$, whereas $\ell_2 \notin N(\ell_1) \cup \{\ell_1\}$ has unique neighbor $w$, forcing $M(w) = 0$ — contradiction!
3. Consequently, for any valid $z$, every 2-leaf vertex $w$ satisfies $z \notin \{w, \ell_1, \ell_2\}$; then $\ell_1 \notin N(z) \cup \{z\}$ has unique neighbor $w$, forcing **$M(w) = 0$** (and $M(\ell_1) = M(\ell_2) = 0$ if $w \in N(z)$, since $\ell_1$ has no neighbor outside $N(z)$!).
4. No variable-check $v \in \{v_1, \dots, v_n, v_{d_0}, v_{d_1}\}$ can be $z$: $x = z = v$ requires some literal neighbor $u \in N(v)$ with $M(u) = 1$, and then $E(z, u)$ requires $u$ to have a neighbor $y \neq v$ with $M(y) = 1$ — impossible because every other neighbor of $u$ is a 2-leaf vertex (forced to $M = 0$ by Step 3)!
5. $z \neq a^*$: $N(a^*) = \{z^*, b^*\}$, and every neighbor of $z^*$ or $b^*$ other than $a^*$ is a 2-leaf vertex (forced to $M = 0$), so neither $z^*$ nor $b^*$ can satisfy $E(a^*, x)$!
6. No $u \in \{x_i, \bar x_i, b^*, d_0^\pm, d_1^\pm\}$ can be $z$: its two trap vertices $t_{u, 1}, t_{u, 2} \in N(u)$ have leaves with $M = 0$ (Step 3), so $E(u, t_{u, 1})$ and $E(u, t_{u, 2})$ force both target dummy literals ($d_0^+, d_0^-$ or $d_1^+, d_1^-$) to have $M = 1$; then the corresponding $v_{d_k} \notin N(u) \cup \{u\}$ has only those two neighbors (both $M = 1$), failing the third clause!

Thus **$z = z^*$ is uniquely forced**. At $z = z^*$:
- ($\Rightarrow$) Every $c_j \in N(z^*)$ has its leaves forced to $M = 0$ (Step 3), so $E(z^*, c_j)$ forces at least one literal of $C_j$ to have $M = 1$. Every $v_i \notin N(z^*) \cup \{z^*\}$ has only neighbors $\{x_i, \bar x_i\}$, so the third clause forces at least one of $x_i, \bar x_i$ to have $M = 0$ (giving a consistent satisfying assignment by setting $x_i := M(x_i)$).
- ($\Leftarrow$) Given a satisfying assignment $\alpha$, set $M(z^*) = M(a^*) = M(b^*) = 1$, $M(x_i) = \alpha(x_i)$, $M(\bar x_i) = 1 - \alpha(x_i)$, and $M = 0$ on all other vertices ($q^*$, $v_i$, $v_{d_k}$, $d_k^\pm$, $c_j$, traps, and leaves). Every vertex satisfies all three clauses (literals with $M = 1$ use $v_i \notin N(z^*)$ with $M(v_i) = 0$; $b^*$ uses $q^* \notin N(z^*)$ with $M(q^*) = 0$; $a^*$ uses $b^*$; $z^*$ uses $a^*$; all $c_j$ use their true literal; all $v_i$ use their false literal; all $M = 0$ traps/leaves/dummies use each other). $\square$

---

### 5.6 Theorem 11 ($\overline{\mathrm{FD}}_{\mathrm{bipartite}}(E_1 aee) = \overline{\mathrm{FD}}_{\mathrm{bipartite}}(E_1 aea) = \overline{\mathrm{FD}}_{\mathrm{bipartite}}(E_1 aae) = \mathsf{NP}$)
1. **$E_1 aee$ and $E_1 aae$:** Consider the $E_1 aee$ sentence $\phi_{\text{split}}$ and the $E_1 aae$ sentence $\phi_{\text{aae-split}}$:
   - $\phi_{\text{split}} = \exists M \forall c \exists u_1 \exists u_2\,(E(c, u_1) \land E(c, u_2) \land M(u_1) \land \neg M(u_2))$,
   - $\phi_{\text{aae-split}} = \exists M \forall c \forall y \exists z\,(E(c, z) \land (M(y) \leftrightarrow \neg M(z)))$.

   *Logical equivalence on every nonempty finite graph $G = (V, E)$:* For any $M \subseteq V$:
   - ($\Rightarrow$) If $(G, M) \models \forall c \forall y \exists z\,(E(c, z) \land (M(y) \leftrightarrow \neg M(z)))$, pick any $v_0 \in V$; instantiating $(c, y) := (v_0, v_0)$ yields $z_0 \in N(v_0)$ with $M(z_0) = \neg M(v_0)$, so $\{v_0, z_0\}$ contains one vertex $y_0$ with $M(y_0) = 0$ and one vertex $y_1$ with $M(y_1) = 1$. Now for every $c \in V$, instantiating $y := y_0$ yields $u_1 \in N(c)$ with $M(u_1) = 1$ and instantiating $y := y_1$ yields $u_2 \in N(c)$ with $M(u_2) = 0$.
   - ($\Leftarrow$) Conversely, if every $c \in V$ has $u_1(c) \in N(c)$ with $M(u_1(c)) = 1$ and $u_2(c) \in N(c)$ with $M(u_2(c)) = 0$, then for every $(c, y) \in V^2$, choosing $z := u_1(c)$ when $M(y) = 0$ and $z := u_2(c)$ when $M(y) = 1$ satisfies $E(c, z) \land (M(y) \leftrightarrow \neg M(z))$.

   *$\mathsf{FO}$-Reduction from $\mathrm{Set\ Splitting}$ ($\mathrm{NAE\text{-}3SAT}$):* Given a $3$-uniform hypergraph $\mathcal{H} = (X, \mathcal{C})$, build bipartite $G = (U \sqcup W, E)$ with $U = X \cup \{u_0, u_1\}$, $W = \mathcal{C} \cup \{p_1, p_2\}$, edges of $\mathcal{H}$ between $X$ and $\mathcal{C}$, a $K_{2, 2}$ on $\{u_0, u_1\} \times \{p_1, p_2\}$, and all edges $X \times \{p_1, p_2\}$. In any model, $c = u_0$ forces $M(p_1) \neq M(p_2)$ and $c \in \mathcal{C}$ enforces hyperedge splitting on $M|_X$; conversely, given any $2$-coloring splitting $\mathcal{H}$, setting $M(u_0) = 1, M(u_1) = 0, M(p_1) = 1, M(p_2) = 0$ satisfies every vertex in $X \cup \{u_0, u_1, p_1, p_2\}$ automatically.
2. **$E_1 aea$:** Expresses exact-$1$ open neighborhood hitting ($\forall c\,|N(c) \cap M| = 1$):
   $$\phi_{\text{aea}} = \exists M \forall c \exists x \forall y\,\big(E(c, x) \land M(x) \land ((E(c, y) \land y \neq x) \to \neg M(y))\big).$$
   Given a $\mathrm{Positive\ 1\text{-}in\text{-}3\ SAT}$ instance $(X, \mathcal{C})$ (with 3 distinct variables per clause), build bipartite $G = (U \sqcup W, E)$ with $U = X \cup \{e_x : x \in X\}$, $W = \mathcal{C} \cup \{d_x : x \in X\}$, incidence edges between $X$ and $\mathcal{C}$, and a $2$-edge tail $x - d_x - e_x$ for each $x \in X$. Every leaf $e_x$ forces $M(d_x) = 1$; then $|N(x) \cap M| = 1$ forces $M(c) = 0$ for every incident clause $c \in \mathcal{C}$ (and is satisfied by $d_x$); $|N(d_x) \cap M| = 1$ is satisfied uniquely by setting $M(e_x) = 1 - M(x)$; and $|N(c) \cap M| = 1$ enforces exact-$1$ hitting on each clause $c \in \mathcal{C}$. $\square$

---

## 6. Mechanized Verification Summary

The standalone zero-float, stdlib-only script `verify.py` (run with `.venv/bin/python -B -W error -u verify.py`) independently verifies all key combinatorial, logical, and structural claims:
- **Suite 1 (Lattice Exhaustiveness):** Checks Lemma 1 across all syntactic prefix strings up to length $8$ over $\{E_1, E_2, E_3, E\}^* \{a, e\}^*$ (confirming $0$ uncovered prefixes and $0$ row conflicts).
- **Suite 2 (Theorem 2 — $E^* aa = \mathsf{FO}$):** Exhaustively tests the $\mathrm{FO}[E]$ twin-quotient decision procedure against brute-force $E_1 E_1 aa$ evaluation over small bipartite graphs and representative $4 \times 4$ matrices (including $\emptyset$ entries).
- **Suite 3 (Theorem 3 — $E_1 e aa, E_1 e e aa = \mathsf{L}$):**
  - Verifies $\phi_{\text{e1eaa-L}}$ on $\mathrm{not\text{-}UFA}$ (both YES and NO two-tree instances, including isolated $u, v$, exhaustively over all $z \in V$ and $M$);
  - Exhaustively classifies all $256$ ordered `Check1` pairs $(R_E, R_{\bar E})$ (144 signed $2$-SAT, 24 safe-value, 72 $A$-forcing, 12 $B$-forcing, 4 Ferrers; $0$ uncovered) and all $524{,}288$ 5-tuples $(E_{00}, E_{01}, E_{02}, E_{12}, N_{12})$ into Buckets C1–C5 ($155{,}433 / 105{,}787 / 249{,}524 / 13{,}528 / 16$; $0$ unclassified), verifying all $24{,}744$ $E_{00} = A \times B$ coupled C3 tuples, all $5{,}320$ $E_{01} = A \times B$ coupled C3 tuples (including $E_{01} = \emptyset$), and all $13{,}528$ C4 tuples across its four subcases (`7656/5376/272/224`) against exact Tarjan 2-SAT ($0$ mismatches);
  - Independently tests the $\mathsf{TC}^0 + \mathsf{SL}$ Ferrers+XOR algorithm (Bucket C5) against an exact Tarjan 2-SAT solver on $500$ random bipartite graphs ($0$ mismatches).
- **Suite 4 (Theorem 4 — $E_1 aaa = \mathsf{L}$):**
  - Exhaustively enumerates all $4{,}096$ $(S_{P_3}, S_{K_2+K_1})$ pairs and verifies the exact $8$ minimal forbidden triples;
  - Verifies path relations $R_L$ ($L = 1 \dots 11$) for $\phi_{\text{P3-L}}$ and tests the unconditional 3-arm $\mathrm{not\text{-}UFA}$ reduction on YES and NO instances;
  - Verifies the Triple-4 ($K_{a, b}$, ind) degree-cut algorithm ($300/300$), the Triple-4 ($K_{a, b}$, $K_{c, d}$) complement-component algorithm ($300/300$), and the Triple-6 Branch B ($K_{a, b}$) $\mathsf{FO}$ algorithm across $8$ extra forbidden-pattern combinations ($800/800$) against brute force ($0$ mismatches).
- **Suite 5 (Theorem 5 — $E_1 e e e aa = \mathsf{NL}$):** Independently verifies $\phi_{\text{NL}}$ and $G(D, s, t)$ over **all** $(z_1', z_2', z_3') \in V^3$ using an exact stdlib 2-SAT solver across $6$ directed graphs (reachable DAGs, cycle, $s = t$, unreachable DAGs, empty arcs), confirming exact $\mathrm{UNREACH}$ equivalence and unique pinning $(z_1, z_2, z_3)$.
- **Suite 6 (Theorems 6–11 — All 10 Minimal $\mathsf{NP}$ Prefixes):** Exact stdlib backtracking verification (over all $z \in V$ where existential $z$ appears!) of YES and NO instances for $E_1 E_1 e aa / E_2 e aa$, $E_1 e aaa$, $E_1 E_1 aaa / E_2 aaa$, $E_1 aaaa$, $E_1 eae$, $E_1 aee / E_1 aae$ (with literal $\forall c \forall y \exists z$ CNF translation, literal triple-nested evaluator, and exhaustive $2^{12}$ subset equivalence check), and $E_1 aea$ (with literal $\forall c \exists x \forall y$ evaluator), plus bipartiteness and degree-pinning assertions on every generated graph.

---

## 7. References

1. **Till Tantau** (2015). *Existential Second-Order Logic Over Graphs: A Complete Complexity-Theoretic Classification*. In *STACS 2015*, *LIPIcs* **30**, pp. 703–715. `doi:10.4230/LIPIcs.STACS.2015.703`, `arXiv:1412.6396v1`.
2. **Georg Gottlob, Phokion G. Kolaitis, and Thomas Schwentick** (2004). *Existential Second-Order Logic Over Graphs: Charting the Tractability Frontier*. *Journal of the ACM* **51**(2):312–362. `doi:10.1145/972639.972646` (CrossRef short title: *Existential second-order logic over graphs*).
3. **Stephen A. Cook and Pierre McKenzie** (1987). *Problems Complete for Deterministic Logarithmic Space*. *Journal of Algorithms* **8**(3):385–394. `doi:10.1016/0196-6774(87)90018-6`.
4. **Omer Reingold** (2008). *Undirected Connectivity in Log-Space*. *Journal of the ACM* **55**(4), Article 17, pp. 1–24. `doi:10.1145/1391289.1391291`.
5. **Tomás Feder, Pavol Hell, and Oren Shklarsky** (2014). *Matrix Partitions of Split Graphs*. *Discrete Applied Mathematics* **166**:91–96 (`arXiv:1306.1967v2`). `doi:10.1016/j.dam.2013.10.016`.
6. **Tomás Feder, Pavol Hell, Sulamita Klein, and Rajeev Motwani** (2003). *List Partitions*. *SIAM Journal on Discrete Mathematics* **16**(3):449–478. `doi:10.1137/S0895480100384055`.
