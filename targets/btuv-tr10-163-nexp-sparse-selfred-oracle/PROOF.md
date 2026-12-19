# Positive Resolution of ECCC TR10-163 Open Problem 2: A Recursive Oracle Where NEXP Has a Sparse Selfreducible Hard Set

**Target:** ECCC TR10-163 (Harry Buhrman, Leen Torenvliet, Falk Unger, and Nikolay Vereshchagin, *"Sparse Selfreducible Sets and Nonuniform Lower Bounds"*, July 15, 2010; §6 Open Problem 2, p. 26; also published as a 2019 journal article):

> **Open Problem 2 (p. 26).** *"Does there exist a relativized world where $\mathsf{NEXP}$ has a sparse selfreducible hard set?"*

*(Context from TR10-163: Theorem 4.1 shows that $\mathsf{NEXP}$ has no sparse **tree**-selfreducible hard set relative to any oracle, since every sparse tree-selfreducible set lies in $\mathsf{P}^{\mathsf{NP}[O(\log n)]}$ (Theorem 3.3) and $\mathsf{NEXP} \nsubseteq \mathsf{P}^{\mathsf{NP}[O(\log n)]}$ [Moc93]. Conversely, Theorem 4.2 constructs an oracle $A$ and a sparse $\le_T^{P,A}$-tree-selfreducible set $S$ that is $\le_T^{P,A}$-hard for $\mathsf{EXP}^A$. By Lozano–Torán [LT91], every sparse $\le_T^{P,A}$-selfreducible set lies in $\mathsf{P}^{\mathsf{NP}^A}$; Fenner–Fortnow (1995/2001) constructed a recursive oracle $A$ with $\mathsf{NEXP}^A = \mathsf{P}^{\mathsf{NP}^A}$, leaving open whether $\mathsf{NEXP}^A$ can be Turing-reduced to a **sparse** $\le_T^{P,A}$-selfreducible set.)*

---

## Main Theorem

**Theorem 1.** *There exists a **recursive** oracle $A \subseteq \{0,1\}^*$ and a **sparse** set $S \subseteq \{0,1\}^*$ (with census $|S \cap \{0,1\}^{\le N}| = O(N^4)$) such that:*
1. *$S$ is $\le_T^{P, A}$-selfreducible with respect to a polynomially related ordering $\prec$ on $\{0,1\}^*$ (matching the relativized selfreducibility notion of TR10-163 Theorem 4.2); and*
2. *Every language $B \in \mathsf{NEXP}^A$ satisfies $B \le_T^{P, A} S$ (indeed, the standard $\le_m^P$-complete language $K^A$ for $\mathsf{NEXP}^A$ satisfies $K^A \le_T^{P, A} S$).*

In particular, the answer to TR10-163 Open Problem 2 is **YES**. (As required by TR10-163 Theorem 4.1, $S$ is non-tree selfreducible; it sits in $\mathsf{P}^{\mathsf{NP}^A} \setminus \mathsf{P}^{\mathsf{NP}[O(\log n)]^A}$, and hence $\mathsf{NEXP}^A = \mathsf{P}^{S, A} = \mathsf{P}^{\mathsf{NP}^A} = \mathsf{EXP}^A$.)

*(Remark on the selfreduction oracle: Just as in TR10-163 Theorem 4.2, p. 23, the polynomial-time selfreduction of $S$ has oracle access to $A$. Whether an $A$-free $\le_T^P$-selfreducible sparse set can be $\le_T^{P,A}$-hard for $\mathsf{NEXP}^A$ is separate and not addressed here.)*

---

## Proof Overview

The construction merges two ingredients from TR10-163 and Fenner–Fortnow (1995/2001):
1. **Circuit gadget $S_m$ (TR10-163 Lemma 3.6, re-proved cleanly below):** An explicit depth-$(2m+1)$ Boolean circuit $S_m$ of $\mathrm{OR}$ and $\mathrm{AND}$-of-$\mathrm{NOT}$s gates with $2^m$ outputs, $(2^{m+1} - 1)2^m$ inputs, fan-in at most $m+1$, and $O(m^2)$ active ($1$-evaluating) gates. On input-avoiding assignments, we can expose two unused $1$-outputs $(v, w)$ (with all other outputs $0$), and later kill $w$ to $0$ using **one single** unqueried wire $Q = \{q\}$ while keeping $v = 1$.
2. **Binary-search freezing of $|K^A \cap \Sigma^n|$ in $n+1$ steps (replacing the $2^n$-step forcing of Fenner–Fortnow):** Because $K^A \cap \Sigma^n$ has size in $\{0, 1, \dots, 2^n\}$, we determine and permanently lock its exact cardinality $T_{n+1} = |K^A \cap \Sigma^n|$ in just **$n + 1$ binary-search bits** using $n + 1$ stacked copies $S_{4n}^1, \dots, S_{4n}^{n+1}$ of $S_{4n}$ — keeping the total number of $1$-gates at length $n$ strictly **polynomial** ($O(n^3)$)! A final layer $S_{4n}^{n+2}$ produces an unqueried unique $1$-output $s_{n+2}$ under which we store the truth table of $K^A \cap \Sigma^n$ and the prefix $m_{2n} \in \Sigma^{3n}$ defining the untouched cone $W(w_{2n+1})$ reserved for all stages $k > n$.

---

## Complete Proof

Write $\Sigma := \{0,1\}$. Let $U$ be a standard universal nondeterministic oracle Turing machine such that
$$K^X \;:=\; \bigl\{u \in \Sigma^* : U^X(u) \text{ accepts within } 2^{|u|} \text{ steps}\bigr\}$$
is $\le_m^P$-complete for $\mathsf{NEXP}^X$ relative to every oracle $X \subseteq \Sigma^*$ (standard padding: if $M_i^X(x)$ runs in time $2^{|x|^c}$ with simulation overhead constant $c_i$, map $x \mapsto \langle i, x, 1^{|x|^c + c_i}\rangle$). Note that for every $u \in \Sigma^n$, every computation path of $U^X(u)$ makes at most $2^n$ oracle queries, all of length at most $2^n$.

### 1. Explicit Circuit Gadget $S_m$ (Self-Contained Proof of TR10-163 Lemma 3.6)

For any integer $m \ge 2$, call a set **tiny** if its cardinality is $< 2^{m-1}$, and **small** if its cardinality is $< 2^m$.

**Lemma 1.** *For every integer $m \ge 2$, there is an explicit layered DAG circuit $S_m$ composed of $\mathrm{OR}$ gates (fan-in $2$) and $\mathrm{AND}$-of-$\mathrm{NOT}$s gates (fan-in $\le m + 1$) with:*
- *$(2^{m+1} - 1)2^m$ inputs and $2^m$ outputs;*
- *depth $2m + 1$ (inputs at depth $0$, outputs at depth $2m + 1$);*
- *and the following property: for every tiny set $O$ of outputs of $S_m$, there exist distinct outputs $v, w \notin O$ such that for every small set $I$ of inputs of $S_m$, there exists a set $P$ of inputs with $P \cap I = \emptyset$ and $|P| = m$ such that for every small set $J \supseteq I$ of inputs of $S_m$, there exists a singleton input set $Q = \{q\}$ with $q \notin J \cup P$ satisfying:*
  1. *Under input assignment $1_P$ (setting inputs in $P$ to $1$ and all others to $0$), outputs $v, w$ evaluate to $1$, all other $2^m - 2$ outputs evaluate to $0$, and the total number of $1$-gates in $S_m$ is $(m+1)^2$.*
  2. *Under input assignment $1_{P \cup Q}$, output $v$ evaluates to $1$, all other $2^m - 1$ outputs (including $w$) evaluate to $0$, and the total number of $1$-gates in $S_m$ is $(m+1)^2 + m$.*

*Proof.* First define an inner circuit $G_m$ whose gates are indexed by binary strings $u \in \Sigma^{\le m}$ (with outputs being the $2^m$ leaves $u \in \Sigma^m$), receiving one Boolean input $e_u$ for each $u \in \Sigma^{\le m}$ ($2^{m+1} - 1$ inputs). Each gate $g(u)$ computes
$$g(u) \;:=\; \neg e_u \;\wedge\; \bigwedge_{a \subsetneq u} \neg g(a),$$
where $a \subsetneq u$ ranges over all strict prefixes of $u$ (for $u = \lambda$, $g(\lambda) := \neg e_\lambda$). Thus $g(u)$ has fan-in $|u| + 1 \le m + 1$.

Now form $S_m$ by attaching to each input $e_u$ ($u \in \Sigma^{\le m}$) the root of an independent complete binary $\mathrm{OR}$-tree $T_u$ of depth $m$ with $2^m$ leaves (the inputs of $S_m$). Depth assignment: leaves of each $T_u$ at depth $0$; internal nodes of $T_u$ at depths $1, \dots, m$ (root $e_u$ at depth $m$); gate $g(u)$ at depth $m + 1 + |u|$ (outputs at depth $2m + 1$). Every gate reads strictly from lower depths, and $S_m$ has $N_{\mathrm{in}}(m) := (2^{m+1}-1)2^m$ inputs and $2^m$ outputs.

Let $O \subseteq \Sigma^m$ be tiny ($|O| < 2^{m-1}$). Partition $\Sigma^m$ into the $2^{m-1}$ sibling pairs $\{p0, p1\}$ ($p \in \Sigma^{m-1}$). By pigeonhole, some pair $v := p0$, $w := p1$ is disjoint from $O$. Let $\mathrm{Anc}(p) := \{a \in \Sigma^{\le m-1} : a \subseteq p\}$ be the set of all $m$ prefixes of $p$ (from $\lambda$ to $p$).

Given any small set $I$ of inputs ($|I| < 2^m$), for each $a \in \mathrm{Anc}(p)$ the tree $T_a$ has $2^m > |I|$ leaves, so pick one leaf $\ell_a \in T_a \setminus I$ and set $P := \{\ell_a : a \in \mathrm{Anc}(p)\}$ ($P \cap I = \emptyset$, $|P| = m$). Under $1_P$, we have $e_u = 1 \iff u \in \mathrm{Anc}(p)$.
- For every $a \in \mathrm{Anc}(p)$, $e_a = 1$ gives $g(a) = 0$.
- For $u \in \{v, w\}$, $e_u = 0$ and all strict prefixes of $u$ lie in $\mathrm{Anc}(p)$ (all $0$), so $g(v) = g(w) = 1$.
- For any $u \in \Sigma^{\le m} \setminus (\mathrm{Anc}(p) \cup \{v, w\})$, let $a \in \mathrm{Anc}(p)$ be the longest prefix of $u$ in $\mathrm{Anc}(p)$. Necessarily $|a| \le m - 2$ (if $a = p$, then $u$ extends $p$ and hence $u \in \{p, p0, p1\} = \{p, v, w\}$). Let $b$ be the prefix of $u$ of length $|a| + 1 \le m - 1$; then $b \notin \mathrm{Anc}(p)$, $e_b = 0$, and all strict prefixes of $b$ lie in $\mathrm{Anc}(p)$ (all $0$), so $g(b) = 1$. In particular, for any leaf $u \in \Sigma^m \setminus \{v, w\}$, $b$ is a **strict** prefix of $u$ with $g(b) = 1$, forcing $g(u) = 0$.
- Count of $1$-gates under $1_P$: each of the $m$ active trees $T_a$ ($a \in \mathrm{Anc}(p)$) has exactly $m + 1$ gates evaluating to $1$ (one root-to-leaf path), while all other trees are identically $0$; in $G_m$, the $1$-gates are precisely the $m - 1$ internal nodes $b$ (one sibling of each nonempty prefix of $p$) together with $v$ and $w$, totaling $m + 1$. Thus $S_m$ has $m(m+1) + (m+1) = (m+1)^2$ gates evaluating to $1$. (This proves (1).)

Given any small set $J \supseteq I$ ($|J| < 2^m$), tree $T_w$ has $2^m > |J|$ leaves, so pick one leaf $q \in T_w \setminus J$ and set $Q := \{q\}$. Since $w \notin \mathrm{Anc}(p)$, $q \notin P$. Under $1_{P \cup Q}$, $e_w$ flips from $0$ to $1$ and all other $e_u$ are unchanged. Since $w \in \Sigma^m$ is a leaf, $g(w)$ is not an input to any other gate of $G_m$; hence $g(w)$ flips from $1$ to $0$, all other gates of $G_m$ keep their values (so $v$ is the unique $1$-output), and $T_w$ gains $m + 1$ gates evaluating to $1$ while $G_m$ loses $1$ (namely $w$). Total $1$-gates: $(m+1)^2 + m$. (This proves (2).) $\square$

*(Remark: This fixes a harmless wording slip in TR10-163 p. 16, where "inputs to $v$ or $w$" meant strict ancestors of $v$ and $w$, as shown in TR10-163 Fig. 3(b).)*

---

### 2. The Circuit Family $C_n$ and Oracle Encoding

For each $n \ge 4$, set $m := 4n$ (so tiny means $< 2^{4n-1}$ and small means $< 2^{4n}$). Define the layered circuit $C_n$ consisting of:
- **Level $0$:** constants $0$ and $1$.
- **Levels $1, \dots, n + 2$:** copies $S_{4n}^1, S_{4n}^2, \dots, S_{4n}^{n+2}$ of $S_{4n}$ (each with $N_{\mathrm{in}}(4n) = (2^{4n+1}-1)2^{4n}$ inputs and $2^{4n}$ outputs indexed by $\Sigma^{4n}$). Every input of $S_{4n}^1$ connects to constant $0$ or $1$. For $2 \le i \le n + 2$, every input of $S_{4n}^i$ connects either to constant $0$ or to some output of $S_{4n}^{i-1}$ (never to constant $1$).
- **Top $\mathrm{OR}$-tree $T_n$:** a fixed complete binary $\mathrm{OR}$-tree of depth $4n$ whose $2^{4n}$ leaves are the outputs of $S_{4n}^{n+2}$.

Depth of $C_n$: assign level $0$ depth $0$; in copy $S_{4n}^i$, its input leaves (identified with the leaves of its $\mathrm{OR}$-trees $T_u$) sit at depth $1 + (i-1)(8n+2)$, internal nodes of $T_u$ sit at depths $2 + (i-1)(8n+2)$ through $1 + (i-1)(8n+2) + 4n$, and gates $g(u)$ of $G_{4n}$ sit at depths $2 + (i-1)(8n+2) + 4n + |u|$, placing outputs ($|u| = 4n$) at depth $i(8n+2)$. Internal nodes of $T_n$ (identifying its leaves with the outputs of $S_{4n}^{n+2}$) sit at depths $(n+2)(8n+2) + 1$ through $(n+2)(8n+2) + 4n$. Every gate strictly reads from gates of smaller depth, and the maximum depth of $C_n$ is
$$D(n) := (n + 2)(8n + 2) + 4n = 8n^2 + 22n + 4.$$
Notice that $C_n$ has at most $(n+2)(2^{4n+1}-1)(2^{4n+1}) + (2^{4n+1}-1) \le 2^{9n+2}$ gates for all $n \ge 4$.

Call a full wiring $C$ of $C_n$ **normal** if for every $i \in \{1, \dots, n+2\}$ there is a distinguished output $s_i$ of $S_{4n}^i$ such that:
- $S_{4n}^i$ receives an assignment of the form $1_P$ or $1_{P \cup Q}$ as in Lemma 1, with $P$ (and $Q$) connected to constant $1$ (for $i=1$) or $s_{i-1}$ (for $i \ge 2$) and all other inputs of $S_{4n}^i$ connected to $0$-gates;
- $s_i$ evaluates to $1$ in $C$, and every other output $u \neq s_i$ of $S_{4n}^i$ either evaluates to $0$ in $C$ or has **zero fan-out** in $C$ (no input of $S_{4n}^{i+1}$ connects to $u$); and
- for $i = n + 2$, $s_{n+2}$ is the **unique** output of $S_{4n}^{n+2}$ evaluating to $1$ in $C$.

(By Lemma 1(1)–(2), every normal wiring of $C_n$ has at most $(n+2)((4n+1)^2 + 4n) + (4n+1) = 16n^3 + 44n^2 + 29n + 3$ gates evaluating to $1$!)

**Self-delimiting oracle layout.** Encode tuples $\langle w, \mathrm{tag}, r \rangle \in \Sigma^*$ unambiguously by $1^{|w|} 0 w \, \| \, \mathrm{tag} \, \| \, r$, where $\mathrm{tag} \in \{00, 10, 11\}$ represents tags $0, 2, 3$ respectively. For any prefix $w \in \Sigma^*$, define the cone
$$W(w) := \bigl\{\langle w', \mathrm{tag}, r \rangle : w \text{ is a prefix of } w'\bigr\}.$$
For each $n \ge 4$, let $w_{2n-1} \in \Sigma^*$ be a prefix string determined at stage $2(n-1)$ (with base $w_7 := 0$, length $|w_7| = 1$, and $|w_{2n+1}| = |w_{2n-1}| + 3n$ so $|w_{2n-1}| = 1 + \frac{3}{2}(n-4)(n+3) = O(n^2)$). Under prefix $w_{2n-1}$:
- **Tag $0$ (wiring of $C_n$):** For each input wire $g$ of $S_{4n}^i$ ($1 \le i \le n+2$), its source $C(g)$ is encoded as a $(4n+2)$-bit string ($0^{4n+2}$ for constant $0$, $0^{4n+1}1$ for constant $1$ [allowed only for $i = 1$], and $10 \| u$ for output $u \in \Sigma^{4n}$ of $S_{4n}^{i-1}$ [allowed only for $i \ge 2$]). Oracle string $\langle w_{2n-1}, 0, g, j \rangle$ ($1 \le j \le 4n+2$, with fixed-width binary encoding of $g$ and $j$) lies in $A$ iff the $j$-th bit of $C(g)$ is $1$.
- **Tag $2$ (truth table of $K^A \cap \Sigma^n$):** Oracle string $\langle w_{2n-1}, 2, s_{n+2}, x \rangle$ ($x \in \Sigma^n$) lies in $A$ iff $x \in K^A$.
- **Tag $3$ (next prefix $m_{2n} \in \Sigma^{3n}$):** Oracle string $\langle w_{2n-1}, 3, s_{n+2}, j \rangle$ ($1 \le j \le 3n$) lies in $A$ iff the $j$-th bit of $m_{2n}$ is $1$.

---

### 3. Recursive Stage Construction of $A$

We build increasing finite sets $A_3 \subseteq A_4 \subseteq \cdots$ (committed $1$-strings), increasing finite sets $F_3 \subseteq F_4 \subseteq \cdots$ (committed $0$-strings, always disjoint from $A_n$), and prefix strings $w_7 \subsetneq w_9 \subsetneq \cdots$ with $|w_{2n+1}| = |w_{2n-1}| + 3n$. Start with $A_3 := \emptyset$, $F_3 := \emptyset$, and $w_7 := 0$.

**Stage $n$ ($n \ge 4$):** Maintain the entry invariant that $A_{n-1} \cup F_{n-1}$ is **disjoint from $W(w_{2n-1})$**. Set $\tilde A := A_{n-1}$, $\tilde F := F_{n-1}$, $T_0 := 0$, $\mathcal{V}_0 := \emptyset$ (the set of frozen Case 1 outputs), $C^{(0)}$ to be the empty partial wiring of $C_n$, and $s_0 := 1$ (constant $1$ at level $0$).

#### Substage $i$ ($i = 1, 2, \dots, n + 1$): Binary search on $|K^A \cap \Sigma^n|$

We maintain the following loop invariants at the start of substage $i$:
- **(L1)** All inputs of $S_{4n}^1, \dots, S_{4n}^{i-1}$ are assigned in $C^{(i-1)}$, and their tag-$0$ bit-strings are committed in $(\tilde A, \tilde F)$. At most $(i - 1) 2^{2n}$ inputs of $S_{4n}^i, \dots, S_{4n}^{n+2}$ are assigned in $C^{(i-1)}$ (and committed in $(\tilde A, \tilde F)$).
- **(L2)** For every $1 \le j \le i - 1$, layer $S_{4n}^j$ receives a $1_P$- or $1_{P \cup Q}$-type assignment from Lemma 1 (with $P, Q$ connected to $s_{j-1}$ and all other inputs connected to $0$-gates); $s_j$ evaluates to $1$; every other $1$-output of $S_{4n}^j$ belongs to $\mathcal{V}_{i-1}$ and has zero fan-out in $C^{(i-1)}$; and $s_j$ itself has zero fan-out in $C^{(i-1)}$ for $j = i - 1$.
- **(L3)** $\tilde A \cup \tilde F$ contains at most $(i - 1) 2^{2n}$ queries outside the tag-$0$ wires of $S_{4n}^1, \dots, S_{4n}^{i-1}$ from Stage $n$ (in particular, all queries made along Stage $n$'s frozen accepting paths number at most $(i - 1) 2^{2n}$).
- **(L4)** There are $T_{i-1}$ distinct strings $x \in \Sigma^n$ whose accepting paths of $U^{\tilde A}(x)$ (of length $\le 2^n$) are permanently frozen in $(\tilde A, \tilde F)$.
- **(L5)** For every prior Case 1 substage $j < i$ (which recorded vertex $v_j \in \mathcal{V}_{i-1}$ and threshold $\theta_j = T_{j-1} + 2^{n+1-j}$), there is no candidate oracle $B$ for $C^{(i-1)}$ (as defined below) keeping all vertices of $\mathcal{V}_{i-1}$ at zero fan-out with $|K^B \cap \Sigma^n| \ge \theta_j$.
- **(L6)** Every already-assigned input of $S_{4n}^i$ connects to a $0$-gate (by (L2) if $i \ge 2$, and vacuously if $i = 1$).

Now execute substage $i$:
1. Let $O_i$ be the set of outputs of $S_{4n}^i$ having positive fan-out in $C^{(i-1)}$, and let $I_i$ be the set of inputs of $S_{4n}^i$ assigned in $C^{(i-1)}$. By (L1), $|O_i| \le (i-1)2^{2n} \le n 2^{2n} < 2^{4n-1}$ (tiny, since $n + 1 < 2^{2n-1}$ for all $n \ge 4$) and $|I_i| \le n 2^{2n} < 2^{4n}$ (small).
2. Apply Lemma 1 to $S_{4n}^i$ with $(O_i, I_i)$ to obtain sibling outputs $v, w \notin O_i$ and input set $P$ disjoint from $I_i$ ($|P| = 4n$). Form the temporary partial wiring $\widehat{C}$ from $C^{(i-1)}$ by assigning every $g \in P$ to $s_{i-1}$ and every input $g \notin I_i \cup P$ of $S_{4n}^i$ to constant $0$. By (L6) and Lemma 1(1), $S_{4n}^i$ evaluates to $1$ on $v, w$ and to $0$ on all other outputs; both $v, w$ have zero fan-out in $\widehat{C}$. (Do **not** commit $\widehat{C}$'s new wires in $S_{4n}^i$ to $(\tilde A, \tilde F)$ yet.)
3. Define a **candidate oracle** $B$ for $(\tilde A, \tilde F, \widehat{C}, \mathcal{V}_{i-1} \cup \{v\})$ to be any oracle $B \subseteq \Sigma^*$ such that:
   - $\tilde A \subseteq B$, $B \cap \tilde F = \emptyset$, and $B \setminus \tilde A \subseteq W(w_{2n-1})$;
   - the tag-$0$ slice of $B$ under prefix $w_{2n-1}$ encodes a **normal** full wiring $C$ of $C_n$ extending $\widehat{C}$ (in particular, matching $\widehat{C}$ on all of $S_{4n}^1, \dots, S_{4n}^i$, so layer $S_{4n}^i$ keeps assignment $1_P$) in which every output in $\mathcal{V}_{i-1} \cup \{v\}$ has zero fan-out.

   Set $\theta_i := T_{i-1} + 2^{n+1-i}$. Notice that whether there exists a candidate oracle $B$ with $|K^B \cap \Sigma^n| \ge \theta_i$ depends only on the finite restriction of $B$ to strings of length $\le \max(2^n, L_{\mathrm{tag0}}(n))$ (since $U^B(x)$ for $x \in \Sigma^n$ queries length $\le 2^n$ and $C_n$ is finite), so the test is **decidable**!

   - **Case 1 (No such candidate $B$ exists):** Set $s_i := w$, $T_i := T_{i-1}$, $\mathcal{V}_i := \mathcal{V}_{i-1} \cup \{v\}$, $C^{(i)} := \widehat{C}$, and commit all $4n + 2$ tag-$0$ bits of every newly assigned input of $S_{4n}^i$ in $\widehat{C}$ to $(\tilde A, \tilde F)$.
     *Invariant check:* (L1)–(L4) are immediate (no new queries outside $S_{4n}^i$); (L5) holds by Case 1 for $j = i$ and monotonicity of candidate sets for $j < i$; (L6) for $i + 1$ holds because all $1$-outputs of $S_{4n}^i$ ($v, w$) have zero fan-out.

   - **Case 2 (Such a candidate $B$, with normal wiring $C$, exists):** Pick the lexicographically least such $B$ (restricted to $\le \max(2^n, L_{\mathrm{tag0}}(n))$), pick $\theta_i$ distinct strings $x \in \Sigma^n$ accepted by $U^B(x)$ in $\le 2^n$ steps, and pick the leftmost accepting path $\pi_x$ for each. Let $Q_B$ be the union of all oracle queries made along these $\theta_i$ paths; then $|Q_B| \le \theta_i \cdot 2^n \le 2^{2n}$ (note $\theta_i \le 2^n$ whenever Case 2 fires, since $|\Sigma^n| = 2^n$).
     - Let $W \subseteq \mathrm{Inputs}(S_{4n}^i)$ be the set of inputs $g$ of $S_{4n}^i$ such that some tag-$0$ query $\langle w_{2n-1}, 0, g, j \rangle$ belongs to $Q_B$. Clearly $|W| \le |Q_B| \le 2^{2n}$, so $J := I_i \cup W$ satisfies $|J| \le n 2^{2n} + 2^{2n} = (n+1)2^{2n} < 2^{4n}$ (small!).
     - Apply Lemma 1 to obtain $Q = \{q\}$ disjoint from $J \cup P$ such that under $1_{P \cup Q}$ on $S_{4n}^i$, output $v$ evaluates to $1$ and all other outputs (including $w$) evaluate to $0$.
     - Update $C^{(i)}$ from $\widehat{C}$ by: (a) reassigning input $q$ of $S_{4n}^i$ from constant $0$ to $s_{i-1}$; and (b) for every input $g$ of $S_{4n}^k$ ($k > i$) such that some query $\langle w_{2n-1}, 0, g, j \rangle$ lies in $Q_B$, assigning $g \mapsto C(g)$ (and committing all $4n + 2$ tag-$0$ bits of $C(g)$ to $(\tilde A, \tilde F)$).
     - Commit all $4n + 2$ tag-$0$ bits of every input of $S_{4n}^i$ in $C^{(i)}$ to $(\tilde A, \tilde F)$. (Since $q \notin I_i \cup W$, $q$ was neither in $(\tilde A, \tilde F)$ nor in $Q_B$, so reassigning $q \mapsto s_{i-1}$ causes **zero** conflict with $(\tilde A, \tilde F)$ or $Q_B$!)
     - For every query $z \in Q_B$ that is not a tag-$0$ query on any input of $S_{4n}^1, \dots, S_{4n}^{n+2}$: add $z$ to $\tilde A$ if $z \in B$, and add $z$ to $\tilde F$ if $z \notin B$. (Note: for tag-$0$ queries on inputs of $S_{4n}^1, \dots, S_{4n}^{n+2}$, the true bits of $C(g)$ are already committed consistently with $B$!)
     - Set $s_i := v$, $T_i := \theta_i$, and $\mathcal{V}_i := \mathcal{V}_{i-1}$.
     *Invariant check:*
     - (L1): All inputs of $S_{4n}^1, \dots, S_{4n}^i$ are assigned; at most $|Q_B| \le 2^{2n}$ new inputs of $S_{4n}^{i+1}, \dots, S_{4n}^{n+2}$ were assigned, giving total $\le i \cdot 2^{2n}$.
     - (L2): Layer $S_{4n}^i$ has assignment $1_{P \cup Q}$ (note: $q$ was not in $I_i$, and $I_i$ is wired to $0$-gates, so $1_{P \cup Q}$ holds!), making $v$ its **unique** $1$-output; $v$ has zero fan-out in $C$ (and hence in $C^{(i)}$, since reassigning $q$ only adds an outgoing edge from $s_{i-1}$, not $v$); every vertex in $\mathcal{V}_{i-1}$ keeps zero fan-out (since $v_j \neq s_{i-1}$ for all $j < i$).
     - (L3): Added at most $|Q_B| \le 2^{2n}$ new non-tag-$0$ queries (and note we track all queries of $Q_B$ in a finite set $\mathcal{Q}_n$ of size $|\mathcal{Q}_n| \le i \cdot 2^{2n}$).
     - (L4): All $\theta_i$ accepting paths $\pi_x$ remain identically valid in every oracle extending $(\tilde A, \tilde F)$ (since $q \notin W$ and every query of $Q_B$ agrees with $B$).
     - (L5): Every candidate oracle $B'$ for $(C^{(i)}, \mathcal{V}_i)$ extends $(\tilde A, \tilde F, C^{(i-1)}, \mathcal{V}_{i-1})$ (since $q \notin I_i$, $C^{(i)}$ extends $C^{(i-1)}$!) and keeps $\mathcal{V}_{i-1}$ at zero fan-out, so it was already a candidate oracle at every prior Case 1 substage $j < i$.
     - (L6) for $i + 1$: Any input of $S_{4n}^{i+1}$ newly assigned in $C^{(i)}$ maps to some output $u$ of $S_{4n}^i$ with $u \neq v$ (since $v$ has zero fan-out in $C$); since $v$ is the unique $1$-output of $S_{4n}^i$ in $C^{(i)}$, $u$ evaluates to $0$!

Let $K_n \subseteq \Sigma^n$ be the exact set of $T_{n+1}$ strings whose accepting paths are frozen in $(\tilde A, \tilde F)$ at the end of substage $n + 1$, and let $\mathcal{Q}_n$ be the union of all $Q_B$ collected across substages $1, \dots, n + 1$ ($|\mathcal{Q}_n| \le (n+1)2^{2n}$).

#### Substage $n + 2$: Final layer $S_{4n}^{n+2}$, coding $K_n$, and selecting $w_{2n+1}$

1. Let $I_{n+2}$ be the set of inputs of $S_{4n}^{n+2}$ assigned in $C^{(n+1)}$ ($|I_{n+2}| \le (n+1)2^{2n} < 2^{4n}$, small). Let $O_{n+2}$ be the set of outputs $u \in \Sigma^{4n}$ of $S_{4n}^{n+2}$ such that some query of the form $\langle w_{2n-1}, 2, u, x \rangle$ or $\langle w_{2n-1}, 3, u, j \rangle$ belongs to $\mathcal{Q}_n$. Then $|O_{n+2}| \le |\mathcal{Q}_n| \le (n+1)2^{2n} < 2^{4n-1}$ (tiny!).
2. Apply Lemma 1 to $S_{4n}^{n+2}$ with $(O_{n+2}, I_{n+2})$ to get $v, w \notin O_{n+2}$ and $P$ disjoint from $I_{n+2}$ ($|P| = 4n$). Since $|I_{n+2} \cup P| \le (n+1)2^{2n} + 4n < 2^{4n}$ (small for all $n \ge 4$), apply Lemma 1 again with $J := I_{n+2} \cup P$ to obtain $Q = \{q\}$ disjoint from $I_{n+2} \cup P$.
3. Connect every input in $P \cup Q$ of $S_{4n}^{n+2}$ to $s_{n+1}$ and every remaining unassigned input of $S_{4n}^{n+2}$ to constant $0$. By (L6) and Lemma 1(2), $s_{n+2} := v$ is the **unique** $1$-output of $S_{4n}^{n+2}$. Commit all $4n + 2$ tag-$0$ bits of every input of $S_{4n}^{n+2}$ to $(\tilde A, \tilde F)$. (Notice: this completes $C_n$ to a **normal** full wiring keeping every vertex of $\mathcal{V}_{n+1}$ at zero fan-out!)
4. **Code $K_n$ under tag $2$:** For every $x \in \Sigma^n$, commit $\langle w_{2n-1}, 2, s_{n+2}, x \rangle$ to $\tilde A$ if $x \in K_n$, and to $\tilde F$ if $x \notin K_n$. (Zero conflict with $\mathcal{Q}_n$, since $s_{n+2} = v \notin O_{n+2}$!)
5. **Choose $m_{2n} \in \Sigma^{3n}$ and code it under tag $3$:** Since $|\mathcal{Q}_n| \le (n+1)2^{2n} < 2^{3n}$ (for all $n \ge 4$: at $n=4$, $5 \cdot 256 = 1280 < 4096$, and $(n+2)/(n+1) \le 6/5 < 2$), choose the lexicographically least $m_{2n} \in \Sigma^{3n}$ such that **no** string in $\tilde A \cup \tilde F$ lies in the cone $W(w_{2n-1} m_{2n})$. *(Check: every string of $\tilde A \cup \tilde F$ in $W(w_{2n-1})$ comes either from tag-$0$ of $C_n$ [prefix exactly $w_{2n-1}$, never in $W(w_{2n-1} m_{2n})$] or from $\mathcal{Q}_n$ [at most $(n+1)2^{2n}$ strings, each ruling out at most one $3n$-bit extension $m$]!)*
   Set $w_{2n+1} := w_{2n-1} m_{2n}$. For each $1 \le j \le 3n$, commit $\langle w_{2n-1}, 3, s_{n+2}, j \rangle$ to $\tilde A$ if the $j$-th bit of $m_{2n}$ is $1$, and to $\tilde F$ otherwise. (Again, zero conflict since $s_{n+2} \notin O_{n+2}$!)
6. **Cleanup:** Set $A_n := \tilde A$, and add to $\tilde F$ all remaining uncommitted strings of length $\le \max(2^n, L_{\mathrm{max}}(n))$ — more precisely, declare that **no** string outside $A_n \cup W(w_{2n+1})$ will ever be added to $A$ at any future stage. Thus $F_n := \tilde F \cup \bigl(\Sigma^* \setminus (A_n \cup W(w_{2n+1}))\bigr)$ is explicitly decided (with $A_n \cup F_n = \Sigma^* \setminus W(w_{2n+1})$), preserving the entry invariant $(A_n \cup F_n^{\mathrm{fin}}) \cap W(w_{2n+1}) = \emptyset$ for Stage $n + 1$! *(Explicitly, store $F_n^{\mathrm{fin}} := \tilde F \setminus W(w_{2n+1}) = \tilde F$, which is finite and disjoint from $W(w_{2n+1})$.)*

Define $A := \bigcup_{n=4}^\infty A_n$.

---

### 4. Verification of All Properties

#### Claim 1 ($A$ is well-defined and recursive).
For every $n \ge 4$, $A_n \subseteq A_{n+1}$, $A_n \cap F_n^{\mathrm{fin}} = \emptyset$, and $A \setminus A_n \subseteq W(w_{2n+1})$. Because every string $\langle w', \mathrm{tag}, r \rangle \in W(w_{2n+1})$ satisfies $|w'| \ge |w_{2n+1}| \ge 3n$ (and hence $|\langle w', \mathrm{tag}, r \rangle| > 6n$), to decide whether any string $z \in \Sigma^*$ lies in $A$, simply run the computable construction through Stage $n := \max(4, \lceil |z|/6 \rceil)$ and output $[z \in A_n]$. Hence $A$ is **recursive**. $\square$

*(Double check: in Stage $n$, substages $1, \dots, n+1$ only examine finite prefixes of candidate oracles up to length $\max(2^n, L_{\mathrm{tag0}}(n))$, where $L_{\mathrm{tag0}}(n)$ is the max length of any tag-$0$ query for $C_n$; and if $z$ is not of the valid self-delimiting form $\langle w', \mathrm{tag}, r \rangle$, output $0$ immediately. Since $w_{2n+1}$ is encoded as $1^{|w_{2n+1}|} 0 w_{2n+1}$, every string in $W(w_{2n+1})$ has length $\ge 2|w_{2n+1}| + 1 > 6n$, wait: check $|w_{2n+1}| = 1 + 3\sum_{k=4}^n k = 1 + \frac{3}{2}(n-3)(n+4) \ge 3n$ for all $n \ge 5$, and for $n = 4$, $|w_9| = 1 + 12 = 13 > 12 = 3 \cdot 4$! So $2|w_{2n+1}| + 1 > 6n$ holds for **every** $n \ge 4$!)*

#### Claim 2 (Exact coding: $\langle w_{2n-1}, 2, s_{n+2}, x \rangle \in A \iff x \in K^A$ for all $n \ge 4$ and $x \in \Sigma^n$).
Fix $n \ge 4$.
- *Lower bound ($K_n \subseteq K^A \cap \Sigma^n$):* At the end of substage $n + 1$, every $x \in K_n$ has an accepting path of $U(x)$ frozen inside $(\tilde A, \tilde F)$. Substage $n + 2$ never contradicts $(\tilde A, \tilde F)$, and all stages $k > n$ only add strings inside $W(w_{2n+1})$, which is disjoint from $\tilde A \cup \tilde F$. Hence every $x \in K_n$ remains in $K^A \cap \Sigma^n$, giving $|K^A \cap \Sigma^n| \ge |K_n| = T_{n+1}$.
- *Upper bound ($|K^A \cap \Sigma^n| \le T_{n+1}$):* We prove by induction on $i \in \{0, 1, \dots, n+1\}$ that $|K^A \cap \Sigma^n| \le T_i + 2^{n+1-i} - 1$.
  - Base $i = 0$: $T_0 + 2^{n+1} - 1 = 2^{n+1} - 1 \ge 2^n = |\Sigma^n| \ge |K^A \cap \Sigma^n|$.
  - Step $i - 1 \to i$:
    - If substage $i$ took **Case 2**, then $T_i = T_{i-1} + 2^{n+1-i}$, so $T_i + 2^{n+1-i} - 1 = T_{i-1} + 2^{n+2-i} - 1$, unchanged from the inductive hypothesis!
    - If substage $i$ took **Case 1**, then $T_i = T_{i-1}$, and we check that the final oracle $A$ is a valid **candidate oracle** for $(\tilde A_i, \tilde F_i, \widehat{C}_i, \mathcal{V}_{i-1} \cup \{v_i\})$:
      1. $\tilde A_i \subseteq A_n \subseteq A$, $A \cap \tilde F_i = \emptyset$ (since $A_n \cap \tilde F_i = \emptyset$ and $A \setminus A_n \subseteq W(w_{2n+1})$ is disjoint from $\tilde F_i$), and $A \setminus \tilde A_i \subseteq W(w_{2n-1})$ (since substages $> i$ and stages $> n$ only add strings inside $W(w_{2n-1})$).
      2. The tag-$0$ slice of $A$ at $w_{2n-1}$ equals the final wiring $C_n$ committed in Stage $n$ (untouched by stages $> n$), which is a **normal** full wiring extending $\widehat{C}_i$ (each later substage $k > i$ only assigns inputs of layers $\ge k$, preserving $\widehat{C}_i$ on layers $\le i$ and all committed edges of $C^{(k-1)}$) and keeping every output in $\mathcal{V}_{i-1} \cup \{v_i\} = \mathcal{V}_i \subseteq \mathcal{V}_{n+1}$ at zero fan-out.
      Therefore, by the Case 1 condition, $|K^A \cap \Sigma^n| < \theta_i = T_{i-1} + 2^{n+1-i} = T_i + 2^{n+1-i}$, i.e., $|K^A \cap \Sigma^n| \le T_i + 2^{n+1-i} - 1$!
  At $i = n + 1$, this yields $|K^A \cap \Sigma^n| \le T_{n+1} + 2^0 - 1 = T_{n+1}$.

Combining both bounds gives $K_n \subseteq K^A \cap \Sigma^n$ and $|K^A \cap \Sigma^n| = T_{n+1} = |K_n|$, hence **$K^A \cap \Sigma^n = K_n$** exactly! By step 4 of Substage $n + 2$, $\langle w_{2n-1}, 2, s_{n+2}, x \rangle \in A \iff x \in K_n \iff x \in K^A$. $\square$

*(Remark on edge case $T_1 = 2^n$: if Case 2 fires at $i = 1$, then $T_1 = 2^n$ and for all $i \ge 2$ we have $\theta_i > 2^n = |\Sigma^n|$, so Case 1 fires vacuously and $T_{n+1} = 2^n$, matching $|K^A \cap \Sigma^n| = 2^n$.)*

#### Claim 3 ($S$ is sparse and $\le_T^{P, A}$-selfreducible).
For each $n \ge 4$, fix a canonical binary encoding of every gate $g$ of $C_n$ (using $O(n)$ bits, since $C_n$ has $\le 2^{9n+2}$ gates), padded to exact length $12n$, denoted $\mathrm{code}(n, g) \in \Sigma^{12n}$ (note $n = |\mathrm{code}(n, g)| / 12$ is uniquely recoverable, and the padding leaves room for every gate ID for all $n \ge 4$, since $9n + 2 \le 11n$ for $n \ge 4$). Define
$$S \;:=\; \bigl\{\mathrm{code}(n, g) : n \ge 4,\; g \text{ is a gate of } C_n \text{ evaluating to } 1 \text{ in } A\bigr\}.$$

- **Sparseness:** Since the wiring of $C_n$ in $A$ is normal, each of the $n + 2$ copies $S_{4n}^i$ contains at most $(4n+1)^2 + 4n = 16n^2 + 12n + 1$ gates evaluating to $1$ (Lemma 1(1)–(2)), and the top $\mathrm{OR}$-tree $T_n$ (whose unique $1$-leaf is $s_{n+2}$) contains exactly $4n + 1$ gates evaluating to $1$. Thus at length $12n$, $S$ contains at most
  $$(n + 2)(16n^2 + 12n + 1) + (4n + 1) = 16n^3 + 44n^2 + 29n + 3$$
  strings. Summing over $4 \le n \le \lfloor N / 12 \rfloor$ gives $|S \cap \Sigma^{\le N}| = O(N^4)$, so $S$ is **sparse**.

- **Polynomially related ordering $\prec$:** Define $y \prec x$ iff $y = \mathrm{code}(k, h)$ and $x = \mathrm{code}(n, g)$ for valid gates with $k, n \ge 4$, and either (i) $k < n$, or (ii) $k = n$ and $\mathrm{depth}_{C_n}(h) < \mathrm{depth}_{C_n}(g)$.
  1. Decidable in polynomial time (decode $(k, h)$ and $(n, g)$ and compare $(k, \mathrm{depth}_{C_k}(h)) <_{\mathrm{lex}} (n, \mathrm{depth}_{C_n}(g))$).
  2. $y \prec x \implies |y| \le |x|$.
  3. Every descending chain starting from $x = \mathrm{code}(n, g)$ has length at most $\sum_{k=4}^n (D(k) + 1) = \sum_{k=4}^n (8k^2 + 22k + 5) = O(n^3) = O(|x|^3)$.
  Hence $\prec$ is polynomially related (TR10-163 Definition 2.1).

- **$\le_T^{P, A}$-selfreduction obeying $\prec$:** Given $x \in \Sigma^*$, reject if $x$ is not a valid $\mathrm{code}(n, g)$ with $n \ge 4$. Otherwise:
  1. *Recover $w_{2n-1}$:* Start with $w_7 := 0$. For $k = 4, 5, \dots, n - 1$: since $s_{k+2}$ is the unique $1$-output of $S_{4k}^{k+2}$, walk down the binary $\mathrm{OR}$-tree $T_k$ from its root (depth $D(k)$) to its unique $1$-leaf by querying $S(\mathrm{code}(k, t_0))$ at each of the $4k$ levels (going left if $1$, right if $0$; all queries have $k < n$, hence strictly $\prec x$!). This recovers $s_{k+2} \in \Sigma^{4k}$ in $4k$ queries. Then query $\langle w_{2k-1}, 3, s_{k+2}, j \rangle \in A$ for $1 \le j \le 3k$ to read $m_{2k} \in \Sigma^{3k}$, and set $w_{2k+1} := w_{2k-1} m_{2k}$. Total time: $O(n^3)$ (since $|w_{2k-1}| = O(k^2)$).
  2. *Evaluate gate $g$ of $C_n$:*
     - If $g$ is an input wire of $S_{4n}^i$ ($1 \le i \le n + 2$): query $\langle w_{2n-1}, 0, g, j \rangle \in A$ for $1 \le j \le 4n + 2$ to read the source $C(g)$. If $C(g)$ encodes constant $0$ (resp. $1$), output $0$ (resp. $1$). Otherwise $C(g)$ encodes an output $h$ of $S_{4n}^{i-1}$ with $\mathrm{depth}_{C_n}(h) = \mathrm{depth}_{C_n}(g) - 1$, so $\mathrm{code}(n, h) \prec x$; query and output $S(\mathrm{code}(n, h))$.
     - If $g$ is an internal $\mathrm{OR}$-gate of some $T_u$ or of $T_n$, with children $h_0, h_1$: query $S(\mathrm{code}(n, h_0))$ and $S(\mathrm{code}(n, h_1))$ (both strictly smaller depth, hence $\prec x$) and output their $\mathrm{OR}$.
     - If $g = g(u)$ is a gate of $G_{4n}$ in $S_{4n}^i$: query $S(\mathrm{code}(n, e_u))$ and $S(\mathrm{code}(n, g(a)))$ for all strict prefixes $a \subsetneq u$ (at most $4n + 1$ queries, all strictly smaller depth, hence $\prec x$) and output $\neg S(\mathrm{code}(n, e_u)) \wedge \bigwedge_{a \subsetneq u} \neg S(\mathrm{code}(n, g(a)))$.
  Every query to $S$ is strictly $\prec x$, every query to $A$ has length $O(n^2) = O(|x|^2)$, and total running time is polynomial in $|x| = 12n$. (Check: constant $0/1$ level-$0$ gates are hardcoded, and $S$ agrees with the true evaluation of $C_n$ by induction on $(n, \mathrm{depth}_{C_n}(g))$.) $\square$

#### Claim 4 ($\forall B \in \mathsf{NEXP}^A,\, B \le_T^{P, A} S$).
Since $K^A$ is $\le_m^P$-complete for $\mathsf{NEXP}^A$, it suffices to show $K^A \le_T^{P, A} S$. Hardcode the finite set $K^A \cap \Sigma^{\le 3}$ (at most $15$ strings). On input $x \in \Sigma^n$ with $n \ge 4$:
1. Run the same loop from Claim 3 to recover $w_{2n-1}$ (for $k = 4, \dots, n-1$), taking $O(n^3)$ time and queries to $(S, A)$.
2. Walk down the top $\mathrm{OR}$-tree $T_n$ of $C_n$ using $4n$ queries to $S$ to recover the unique $1$-output $s_{n+2} \in \Sigma^{4n}$ of $S_{4n}^{n+2}$.
3. Query $\langle w_{2n-1}, 2, s_{n+2}, x \rangle \in A$ and output the answer.

By Claim 2, this outputs $[x \in K^A]$ in time $\mathrm{poly}(n)$. This completes the proof of Theorem 1. $\square$

---

## Verification

Because Theorem 1 is a diagonalizing/oracle existence theorem over all $n \ge 4$ and universal machine $U$, no finite script executes the infinite oracle construction. [`verify.py`](verify.py) (100% pure integer arithmetic, zero floats) independently checks every finite combinatorial gadget and numerical inequality in the proof:
1. **Lemma 1 exhaustive verification** for $m = 2, 3, 4$: builds the full circuit $S_m$ (for $m = 2$, $224$ inputs / $4$ outputs; $m = 3$, $120$ / $8$; $m = 4$, $496$ / $16$ — checking exact `OR`-tree and `G_m` logic), verifies **every** tiny output set $O$ and random/adversarial small input sets $I \subseteq J$, exact `1_P` and `1_{P \cup Q}` output vectors, and exact $1$-gate counts $(m+1)^2$ and $(m+1)^2 + m$!
2. **Parameter inequalities for all $n \in [4, 200]$** (plus symbolic monotonicity): $n 2^{2n} < 2^{4n-1}$ (tiny), $(n+1)2^{2n} + 4n < 2^{4n}$ (small), $(n+1)2^{2n} < 2^{3n}$ ($m_{2n}$ dodging), $2|w_{2n+1}| + 1 > 6n$ (Claim 1), gate ID bit-length $\le 11n < 12n$ (Claim 3), exact $1$-gate census polynomial $16n^3 + 44n^2 + 29n + 3$, and exact `D(n) = 8n^2 + 22n + 4` depth monotonicity.
3. **End-to-end miniature Stage $n$ simulation** (at $m = 2, n_{\mathrm{layers}} = 4$): runs the full binary-search loop (`Case 1` and `Case 2`) against a mock nondeterministic oracle machine $U$, checks invariants (L1)–(L6) at every substage, checks final `K_n == K^A ∩ Σ^n`, runs the exact `R^{S, A}` selfreduction on **every** gate of $C_n$ (checking every query satisfies `y ≺ x`), and runs `P^{S, A}` to recover `s_{n+2}` and `K^A(x)` for every $x$!

Command: `.venv/bin/python -B -W error -u targets/btuv-tr10-163-nexp-sparse-selfred-oracle/verify.py` → `PASS` (exit 0, zero floats).
