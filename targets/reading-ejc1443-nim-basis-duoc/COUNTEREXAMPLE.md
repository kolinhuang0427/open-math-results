# Refutation of Ehrenborg–Steingrímsson Question 9.5 and Reading Questions 1.1 and 4.2

We refute **Question 9.5** of Richard Ehrenborg and Einar Steingrímsson (*"Playing Nim on a Simplicial Complex"*, *The Electronic Journal of Combinatorics* **3** (1996), #R9, p. 31, `doi:10.37236/1233`) and **Question 1.1**, **Question 4.2**, and the **Section 4 Conjecture** of Nathan Reading (*"Nim-Regularity of Graphs"*, *The Electronic Journal of Combinatorics* **6** (1999), #R11, pp. 1, 7–8, `doi:10.37236/1443`). See [TARGET.md](TARGET.md) for verbatim statements and definitions, and [verify.py](verify.py) for exact pure-integer verification.

---

## 1. Self-Contained Preliminaries

Let $\Delta$ be a finite simplicial complex on a finite vertex set $V$. A *circuit* is a minimal non-face of $\Delta$; $\mathcal{C}(\Delta)$ denotes the set of circuits, and $\mathrm{DUOC}(\Delta)$ denotes the set of all disjoint unions of circuits (including $\emptyset$). Recall Definition 2.2 (Reading 1999, pp. 2–3): a family $\mathcal{B} \subseteq 2^V$ is a *Nim-basis* of $\Delta$ if
- **(A)** $\emptyset \in \mathcal{B}$;
- **(B)** no element of $\mathcal{B}$ exceeds another by a nonempty face (i.e., there do not exist $B \subsetneq A$ in $\mathcal{B}$ with $A \setminus B \in \Delta$);
- **(C)** for every face $F \in \Delta$ and every $S \subseteq V$, there exist faces $K, G \in \Delta$ with $K \subseteq F \subseteq G$, $G \setminus F \subseteq S$, and $(S \setminus G) \uplus K \in \mathcal{B}$.

We include brief self-contained proofs of three standard facts used below (Reading 1999, Lemmas 2.3, 2.7, 2.8, Corollaries 2.9, 2.10, and Lemma 3.3).

**Fact 1 (Disjointness reduction, Lemma 2.3).** *Condition (C) holds for all $(F, S) \in \Delta \times 2^V$ if and only if it holds for all $(F, S) \in \Delta \times 2^V$ with $S \cap F = \emptyset$.*
*Proof.* Given arbitrary $F \in \Delta$ and $S \subseteq V$, set $S' = S \setminus F$ (disjoint from $F$). If $K \subseteq F \subseteq G$ satisfy $G \setminus F \subseteq S'$ and $(S' \setminus G) \uplus K \in \mathcal{B}$, then since $F \subseteq G$ we have $S' \setminus G = (S \setminus F) \setminus G = S \setminus G$ and $G \setminus F \subseteq S' \subseteq S$, so $(K, G)$ works for $(F, S)$. $\square$

**Fact 2 (Uniqueness and circuit containment, Corollaries 2.9–2.10).** *If $\mathcal{B}$ is a Nim-basis of $\Delta$, then $\mathcal{B}$ is unique and $\mathcal{C}(\Delta) \subseteq \mathcal{B}$.*
*Proof.* If $A \subseteq V$ does not exceed any $B \in \mathcal{B} \setminus \{A\}$ by a nonempty face, applying (C) to $S = A$ and $F = \emptyset$ gives $K = \emptyset$, a face $G \subseteq A$, and $A \setminus G \in \mathcal{B}$; by hypothesis $G$ cannot be nonempty, so $G = \emptyset$ and $A \in \mathcal{B}$. Every circuit $C \in \mathcal{C}(\Delta)$ has no proper non-face, so no nonempty $B \subsetneq C$ lies in $\mathcal{B}$ (any nonempty proper subset of $C$ is a face, so exceeds $\emptyset \in \mathcal{B}$ by a face, contradicting (B)), and $C \setminus \emptyset = C \notin \Delta$; hence $C \in \mathcal{B}$. If $\mathcal{B}, \mathcal{B}'$ are two Nim-bases and $A \in (\mathcal{B} \triangle \mathcal{B}')$ has minimum cardinality — say $A \in \mathcal{B} \setminus \mathcal{B}'$ — applying (C) in $\mathcal{B}'$ to $(S = A, F = \emptyset)$ gives a nonempty face $G \subseteq A$ with $A \setminus G \in \mathcal{B}'$; by minimality of $|A|$, $A \setminus G \in \mathcal{B}$, violating (B) in $\mathcal{B}$. $\square$

**Fact 3 (Induced-subcomplex heredity, Lemma 2.7; non-Nim-regularity of the shriek and a $4$-vertex minor).**
- If $\Delta$ has Nim-basis $\mathcal{B}$ and $\Gamma$ is the subcomplex induced by $U \subseteq V$, then $\mathcal{B}_\Gamma = \{B \in \mathcal{B} : B \subseteq U\}$ is a Nim-basis of $\Gamma$ (for $F \in \Gamma$ and $S \subseteq U$, any $K, G$ for $(F, S)$ in $\Delta$ satisfy $K \subseteq F \subseteq U$ and $G \subseteq F \cup S \subseteq U$, hence $K, G \in \Gamma$ and $(S \setminus G) \uplus K \in \mathcal{B}_\Gamma$).
- The **$3$-vertex shriek** (vertices $\{x, y, z\}$, single edge $\{x, y\}$ and isolated vertex $z$, circuits $\{x, z\}, \{y, z\}$) is not Nim-regular: if $\mathcal{B}$ were a Nim-basis, then $\{x, z\}, \{y, z\} \in \mathcal{B}$ by Fact 2. Apply Condition (C) to the face $F = \{z\}$ and the disjoint set $S = \{x, y\}$. Because no edge is incident to $z$, $G = \{z\}$ is forced, leaving $S \setminus G = \{x, y\}$. Checking both subsets $K \subseteq \{z\}$: $K = \emptyset$ gives $\{x, y\} \in \Delta$ (exceeds $\emptyset \in \mathcal{B}$), while $K = \{z\}$ gives $\{x, y, z\} = \{x, z\} \uplus \{y\}$ (exceeds $\{x, z\} \in \mathcal{B}$ by face $\{y\}$). Neither can belong to $\mathcal{B}$, contradiction.
- The **$4$-vertex minor $M_1$** (vertices $\{b, c, d, e\}$, facets $\{b, d, e\}, \{c, d\}, \{c, e\}$, circuits $\{b, c\}, \{c, d, e\}$) is not Nim-regular: if $\mathcal{B}$ were a Nim-basis, then $\{b, c\}, \{c, d, e\} \in \mathcal{B}$ by Fact 2. Apply (C) to $F = \{c, d\}$ and $S = \{b, e\}$. Since neither $\{b, c, d\}$ (contains $\{b, c\}$) nor $\{c, d, e\}$ (a circuit) is a face, $G = F = \{c, d\}$ is forced, leaving $S \setminus G = \{b, e\}$. Checking all $4$ subsets $K \subseteq \{c, d\}$:
  - $K = \emptyset$: $\{b, e\} \in \Delta$ exceeds $\emptyset \in \mathcal{B}$;
  - $K = \{d\}$: $\{b, d, e\} \in \Delta$ exceeds $\emptyset \in \mathcal{B}$;
  - $K = \{c\}$: $\{b, c, e\} = \{b, c\} \uplus \{e\}$ exceeds $\{b, c\} \in \mathcal{B}$ by face $\{e\}$;
  - $K = \{c, d\}$: $\{b, c, d, e\} = \{b, c\} \uplus \{d, e\}$ exceeds $\{b, c\} \in \mathcal{B}$ by face $\{d, e\}$.
  None can belong to $\mathcal{B}$, contradiction!

---

## 2. Theorem 1: Explicit Infinite Family of Counterexamples in Every Dimension $d \ge 2$

For every integer $d \ge 2$, fix disjoint sets $X$ and $Y$ with $|X| = |Y| = d + 1$, let $V = X \uplus Y$ ($|V| = 2d + 2$), and define
$$\Delta_d := \bigl\{A \subseteq V : |A| \le d + 1 \text{ and } A \notin \{X, Y\}\bigr\}.$$
For any subset $U \subseteq V$, we define its **type** to be the ordered pair $(|U \cap X|, |U \cap Y|) \in \{0, \dots, d+1\}^2$. Notice that membership in $\Delta_d$ depends solely on type: a set of type $(a, b)$ lies in $\Delta_d$ if and only if $a + b \le d + 1$ and $(a, b) \notin \{(d+1, 0), (0, d+1)\}$.

**Theorem 1.** *For every integer $d \ge 2$:*
1. *$\Delta_d$ is a $d$-dimensional finite simplicial complex on $2d + 2$ vertices.*
2. *Its set of circuits is*
   $$\mathcal{C}(\Delta_d) = \{X, Y\} \cup \bigl\{C \subseteq V : |C| = d + 2,\; 2 \le |C \cap X| \le d\bigr\}$$
   *(equivalently, all subsets of type $(d+1, 0)$, $(0, d+1)$, or $(a, b)$ with $a + b = d + 2$ and $2 \le a, b \le d$).*
3. *Its set of disjoint unions of circuits is*
   $$\mathrm{DUOC}(\Delta_d) = \{\emptyset\} \cup \mathcal{C}(\Delta_d) \cup \{V\},$$
   *where $V = X \uplus Y$.*
4. *$\Delta_d$ is **Nim-regular** with unique Nim-basis*
   $$\mathcal{B}_d = \{\emptyset\} \cup \mathcal{C}(\Delta_d) = \mathrm{DUOC}(\Delta_d) \setminus \{V\} \;\neq\; \mathrm{DUOC}(\Delta_d).$$
5. *For any $d$-subset $F \subseteq V$ of type $(1, d - 1)$ (for $d = 2$, any edge $F = \{x, y\}$ with $x \in X, y \in Y$), $F$ is a nonempty face of $\Delta_d$, $\{X, Y\}$ is a minimal cover of $F$ by disjoint circuits with $D = X \uplus Y = V$, and $D - F$ has type $(d, 2)$, which is a circuit and hence a DUOC of $\Delta_d$.*

*In particular, $\Delta_d$ simultaneously refutes Ehrenborg–Steingrímsson Question 9.5 (1996), Reading Question 1.1 (1999), Reading Question 4.2 (1999), and Reading's Section 4 Conjecture (1999) in every dimension $d \ge 2$.*

*Proof.*

**Part (1).** Clearly $\emptyset \in \Delta_d$, and every singleton $\{v\}$ has size $1 < d + 1$ so $\{v\} \in \Delta_d$. If $A \in \Delta_d$ and $B \subsetneq A$, then $|B| \le |A| - 1 \le d < d + 1$, so $B \notin \{X, Y\}$ and $B \in \Delta_d$. Every $(d+1)$-subset other than $X$ and $Y$ is a maximal face of cardinality $d + 1$ (since $d \ge 2$, $\binom{2d+2}{d+1} - 2 \ge \binom{6}{3} - 2 = 18 > 0$), so $\dim(\Delta_d) = d$.

**Part (2).** Every subset of size $\le d$ is in $\Delta_d$, so no circuit has size $\le d$. Among subsets of size $d + 1$, the non-faces are precisely $X$ and $Y$, and all their proper subsets have size $\le d$ and are faces; thus $X$ and $Y$ are circuits. Among subsets $C$ of size $d + 2$ (none of which is a face), $C$ is a minimal non-face iff every $(d+1)$-subset of $C$ is a face, iff $X \not\subseteq C$ and $Y \not\subseteq C$, iff $|C \cap X| \le d$ and $|C \cap Y| \le d$. Since $|C \cap X| + |C \cap Y| = d + 2$, $|C \cap Y| \le d$ is equivalent to $|C \cap X| \ge 2$, so the circuits of size $d + 2$ are precisely the sets of type $(a, b)$ with $a + b = d + 2$ and $2 \le a, b \le d$. Finally, no subset $U$ with $|U| \ge d + 3$ is a circuit, because any $(d+2)$-subset of $U$ is already a proper non-face of $U$.

**Part (3).** Every circuit in $\mathcal{C}(\Delta_d)$ has cardinality either $d + 1$ (for $X, Y$) or $d + 2$. Since $|V| = 2d + 2 < (d+1) + (d+2) < 2(d+2)$, no circuit of size $d + 2$ is disjoint from any other circuit. The only nonempty disjoint union of two or more circuits is therefore $X \uplus Y = V$. Thus $\mathrm{DUOC}(\Delta_d) = \{\emptyset\} \cup \mathcal{C}(\Delta_d) \cup \{V\}$.

**Part (4).** Let $\mathcal{B}_d = \{\emptyset\} \cup \mathcal{C}(\Delta_d)$. We verify Conditions (A), (B), and (C) of Definition 2.2:

- **(A)** $\emptyset \in \mathcal{B}_d$ by definition.
- **(B)** Suppose $B \subsetneq A$ with $A, B \in \mathcal{B}_d$. Because $\mathcal{C}(\Delta_d)$ is the set of inclusion-minimal non-faces, it is an antichain under inclusion, so $B$ cannot belong to $\mathcal{C}(\Delta_d)$. Thus $B = \emptyset$ and $A \in \mathcal{C}(\Delta_d)$, so $A \setminus B = A \notin \Delta_d$. Hence no element of $\mathcal{B}_d$ exceeds another by a nonempty face.
- **(C)** By Fact 1, let $F \in \Delta_d$ and $S \subseteq V$ be disjoint ($F \cap S = \emptyset$), with types $(f_1, f_2)$ and $(s_1, s_2)$ respectively. Since $F \cap S = \emptyset$, we have $f_1 + s_1 \le d + 1$ and $f_2 + s_2 \le d + 1$. Since $F \in \Delta_d$, we have $|F| = f_1 + f_2 \le d + 1$ and $(f_1, f_2) \notin \{(d+1, 0), (0, d+1)\}$.

  To produce faces $K \subseteq F \subseteq G$ with $G \setminus F \subseteq S$ and $(S \setminus G) \uplus K \in \mathcal{B}_d$, it suffices to specify integers $(h_1, h_2)$ with $0 \le h_1 \le s_1, 0 \le h_2 \le s_2$ and $(k_1, k_2)$ with $0 \le k_1 \le f_1, 0 \le k_2 \le f_2$ (choosing arbitrary subsets $H \subseteq S$ of type $(h_1, h_2)$ and $K \subseteq F$ of type $(k_1, k_2)$, and setting $G = F \uplus H$) such that:
  1. $G$ has type $(f_1 + h_1, f_2 + h_2)$ with $(f_1 + h_1) + (f_2 + h_2) \le d + 1$ and $(f_1 + h_1, f_2 + h_2) \notin \{(d+1, 0), (0, d+1)\}$ (so $G \in \Delta_d$, while $K \subseteq F \in \Delta_d \implies K \in \Delta_d$ automatically), and
  2. $R = (S \setminus H) \uplus K$ has type $(r_1, r_2) = (s_1 - h_1 + k_1, s_2 - h_2 + k_2)$ belonging to
     $$T(\mathcal{B}_d) := \{(0, 0),\, (d+1, 0),\, (0, d+1)\} \cup \{(a, b) : a + b = d + 2,\; 2 \le a \le d,\; 2 \le b \le d\}.$$

  We partition all valid disjoint pairs $(F, S)$ into four exhaustive cases:

  - **Case 1: $|F| + |S| \le d + 1$ and $(f_1 + s_1, f_2 + s_2) \notin \{(d+1, 0), (0, d+1)\}$.**
    Set $(h_1, h_2) = (s_1, s_2)$ and $(k_1, k_2) = (0, 0)$. Then $G = F \uplus S \in \Delta_d$ and $(r_1, r_2) = (0, 0) \in T(\mathcal{B}_d)$.

  - **Case 2: $(f_1 + s_1, f_2 + s_2) \in \{(d+1, 0), (0, d+1)\}$.**
    Set $(h_1, h_2) = (0, 0)$ and $(k_1, k_2) = (f_1, f_2)$. Then $G = F \in \Delta_d$ and $(r_1, r_2) = (f_1 + s_1, f_2 + s_2) \in \{(d+1, 0), (0, d+1)\} \subseteq T(\mathcal{B}_d)$.

  - **Case 3: $|S| \ge d + 3$.**
    Since $s_1 \le d + 1$, $s_2 \le d + 1$, and $s_1 + s_2 \ge d + 3$, we have $s_1 \ge 2$ and $s_2 \ge 2$. Set
    $$r_1 := \max(2,\, d + 2 - s_2), \qquad r_2 := d + 2 - r_1.$$
    Then $r_1 \ge 2$ and $r_1 \le d$ (as $d \ge 2$ and $s_2 \ge 2 \implies d + 2 - s_2 \le d$), whence $2 \le r_2 \le d$ and $(r_1, r_2) \in T(\mathcal{B}_d)$. Also $r_1 \le s_1$ (as $2 \le s_1$ and $d + 2 - s_2 < s_1$), and $r_2 = d + 2 - r_1 \le d + 2 - (d + 2 - s_2) = s_2$. Thus $h_1 := s_1 - r_1 \in [0, s_1]$ and $h_2 := s_2 - r_2 \in [0, s_2]$. Set $(k_1, k_2) = (0, 0)$. Then
    $$|G| = |F| + h_1 + h_2 = |F| + |S| - (d + 2) \le (2d + 2) - (d + 2) = d < d + 1,$$
    so $G \in \Delta_d$, and $R = S \setminus H$ has type $(r_1, r_2) \in T(\mathcal{B}_d)$.

  - **Case 4: $|F| + |S| \ge d + 2$ and $|S| \le d + 2$.**
    (Note that $f_1 + s_1 \le d + 1$ and $f_2 + s_2 \le d + 1$ together with $|F| + |S| \ge d + 2$ force $f_1 + s_1 \ge 1$ and $f_2 + s_2 \ge 1$.) By symmetry between $X$ and $Y$, the following four subcases are exhaustive:
    - *Subcase 4a: $s_1 + f_1 = d + 1$ and $s_2 = 0$* (symmetrically $s_2 + f_2 = d + 1$ and $s_1 = 0$).
      Take $(h_1, h_2) = (0, 0)$ and $(k_1, k_2) = (f_1, 0)$ [symmetrically $(0, f_2)$]. Then $G = F \in \Delta_d$ and $(r_1, r_2) = (d+1, 0)$ [resp. $(0, d+1)$] $\in T(\mathcal{B}_d)$.
    - *Subcase 4b: $s_1 + f_1 = 1$* (symmetrically $s_2 + f_2 = 1$).
      Since $|F| + |S| \ge d + 2$ and $s_2 + f_2 \le d + 1$, necessarily $s_2 + f_2 = d + 1$. If $s_1 = 0$, Subcase 4a applies; otherwise $s_1 = 1$ and $f_1 = 0$. Since $F \in \Delta_d$ and $f_1 = 0$, we have $f_2 \le d$. Set $(h_1, h_2) = (1, 0)$ and $(k_1, k_2) = (0, f_2)$. Then $G$ has type $(1, f_2)$ with $|G| = 1 + f_2 \le d + 1$ and $1 \notin \{0, d+1\}$ (as $d \ge 2$), so $G \in \Delta_d$; and $(r_1, r_2) = (0, s_2 + f_2) = (0, d+1) \in T(\mathcal{B}_d)$. (Symmetrically if $s_2 + f_2 = 1$.)
    - *Subcase 4c: $s_1 = d + 1$* (symmetrically $s_2 = d + 1$).
      Since $s_1 + f_1 \le d + 1$ and $|S| \le d + 2$, we have $f_1 = 0$ and $s_2 \in \{0, 1\}$.
      - If $s_2 = 0$: take $(h_1, h_2) = (0, 0)$ and $(k_1, k_2) = (0, 0)$, giving $G = F \in \Delta_d$ and $(r_1, r_2) = (d+1, 0) \in T(\mathcal{B}_d)$.
      - If $s_2 = 1$ and $f_2 \le d - 1$: take $(h_1, h_2) = (0, 1)$ and $(k_1, k_2) = (0, 0)$. Then $G$ has type $(0, f_2 + 1)$ with $|G| \le d$, so $G \in \Delta_d$, and $(r_1, r_2) = (d+1, 0) \in T(\mathcal{B}_d)$.
      - If $s_2 = 1$ and $f_2 = d$: take $(h_1, h_2) = (1, 0)$ and $(k_1, k_2) = (0, 1)$ (valid since $s_1 = d + 1 \ge 3$ and $f_2 = d \ge 2$). Then $G$ has type $(1, d)$ with $|G| = d + 1$ and $1 \notin \{0, d+1\}$, so $G \in \Delta_d$; and $(r_1, r_2) = (d, 2) \in T(\mathcal{B}_d)$ (since $d \ge 2$). (Symmetrically if $s_2 = d + 1$.)
    - *Subcase 4d (Generic): $s_1 + f_1 \ge 2$, $s_2 + f_2 \ge 2$, $s_1 \le d$, and $s_2 \le d$.*
      Take $(h_1, h_2) = (0, 0)$ (so $G = F \in \Delta_d$) and define
      $$r_1 := \max(2,\, s_1,\, d + 2 - s_2 - f_2), \qquad r_2 := d + 2 - r_1.$$
      Checking all nine lower-vs.-upper inequalities shows $r_1 \le \min(d,\, s_1 + f_1,\, d + 2 - s_2)$:
      - $2 \le d$ (as $d \ge 2$), $2 \le s_1 + f_1$ (assumed), $2 \le d + 2 - s_2$ (as $s_2 \le d$);
      - $s_1 \le d$ (assumed), $s_1 \le s_1 + f_1$ (as $f_1 \ge 0$), $s_1 \le d + 2 - s_2$ (as $|S| \le d + 2$);
      - $d + 2 - s_2 - f_2 \le d$ (as $s_2 + f_2 \ge 2$), $d + 2 - s_2 - f_2 \le s_1 + f_1$ (as $|F| + |S| \ge d + 2$), $d + 2 - s_2 - f_2 \le d + 2 - s_2$ (as $f_2 \ge 0$).
      Therefore $2 \le r_1 \le d$ (hence $2 \le r_2 \le d$ and $(r_1, r_2) \in T(\mathcal{B}_d)$), $k_1 := r_1 - s_1 \in [0, f_1]$, and $k_2 := r_2 - s_2 = (d + 2 - s_2) - r_1 \in [0, f_2]$. Setting $K \subseteq F$ of type $(k_1, k_2)$ yields $R = S \uplus K$ of type $(r_1, r_2) \in T(\mathcal{B}_d)$.

  This completes the verification of (C). By Fact 2, $\mathcal{B}_d$ is the **unique** Nim-basis of $\Delta_d$, and $\mathcal{B}_d = \mathrm{DUOC}(\Delta_d) \setminus \{V\} \neq \mathrm{DUOC}(\Delta_d)$.

**Part (5).** Let $F \subseteq V$ have type $(1, d - 1)$ (possible since $1 \le d + 1$ and $1 \le d - 1 \le d + 1$). Then $|F| = d < d + 1$, so $F$ is a nonempty face of $\Delta_d$. Since $F \subseteq X \uplus Y$, $F \cap X \neq \emptyset$, and $F \cap Y \neq \emptyset$, the pair $\{X, Y\}$ is a minimal cover of $F$ by disjoint circuits with $D = X \uplus Y = V$. Finally, $D \setminus F$ has type $(d, 2)$, which has cardinality $d + 2$ with $2 \le d \le d$ and $2 \le 2 \le d$, so $D \setminus F \in \mathcal{C}(\Delta_d) \subseteq \mathrm{DUOC}(\Delta_d)$. $\square$

---

## 3. Theorem 2: Exact Vertex-Count Minimality ($n = 6$)

**Theorem 2.** *Every Nim-regular finite simplicial complex $\Delta$ on $n \le 5$ vertices has Nim-basis $\mathcal{B} = \mathrm{DUOC}(\Delta)$. Consequently, $\Delta_2$ on $6$ vertices is strictly vertex-minimal among all counterexamples to Questions 1.1, 4.2, and 9.5.*

*Proof.*
Suppose for contradiction that $\Delta$ is a Nim-regular complex on vertex set $V$ with $|V| \le 5$ and unique Nim-basis $\mathcal{B} \neq \mathrm{DUOC}(\Delta)$. By Reading's Lemmas 4.1 and 2.6 (pp. 4, 8), there exist a nonempty face $F \in \Delta$ and a minimal cover $\{D_1, \dots, D_m\}$ of $F$ by disjoint circuits such that $D \setminus F$ is a DUOC, where $D = \biguplus_{i=1}^m D_i \subseteq V$.

First, every vertex $v \in F$ satisfies $\{v\} \in \Delta$, and since each $D_i$ intersects $F$ (by minimality of the cover) and is a non-face, every $D_i$ has $|D_i| \ge 2$. Moreover, because every proper subset of a circuit $D_i$ is a face, every singleton $\{v\}$ with $v \in D$ is a face of $\Delta$; in particular, no singleton in $D$ is a circuit.

Second, $m \ge 2$ (if $m = 1$, then $D_1 \setminus F$ is a nonempty proper subset of the circuit $D_1$ — nonempty since $F \in \Delta$ cannot equal $D_1$ — hence a nonempty face, which cannot be a DUOC). Also $D \setminus F \neq \emptyset$ (else $F = D \supseteq D_1$, contradicting $F \in \Delta$) and $|D \setminus F| \neq 1$ (since every singleton in $D$ is a face, not a circuit). Hence $|D \setminus F| \ge 2$, and since $F$ meets every $D_i$, $|F| \ge m \ge 2$.

Combining $|D| = \sum_{i=1}^m |D_i| \le |V| \le 5$ with $m \ge 2$ and $|D_i| \ge 2$ forces $m = 2$, and up to swapping $D_1, D_2$, there are only two possibilities for $(|D_1|, |D_2|)$:

Note that by Fact 3 (heredity + non-Nim-regularity of the shriek), the $1$-skeleton of $\Delta$ on $D$ (where every vertex is a $0$-face) is shriekless; hence by Reading Proposition 3.4 (p. 6), the non-adjacency relation $u \sim v$ ($u = v$ or $\{u, v\} \notin \Delta$) is an equivalence relation on $D$.

- **Case I: $|D_1| = 2$, $|D_2| = 2$** ($|D| = 4$).
  Write $D_1 = \{a, b\}$ and $D_2 = \{c, d\}$ (both non-edges, so $a \sim b$ and $c \sim d$). Since $|F| \ge 2$ and $|D \setminus F| \ge 2$, we must have $|F| = 2$ and $|D \setminus F| = 2$. Because $F$ meets both $D_1$ and $D_2$, up to relabeling $F = \{a, c\}$ (an edge, so $a \not\sim c$) and $D \setminus F = \{b, d\}$ is a DUOC of size $2$, hence a circuit (non-edge), so $b \sim d$. By transitivity of $\sim$, $a \sim b \sim d \sim c$ gives $a \sim c$, contradicting that $\{a, c\}$ is an edge.

- **Case II: $|D_1| = 2$, $|D_2| = 3$** ($|D| = 5$, so $V = D$).
  Write $D_1 = \{a, b\}$ (non-edge, so $a \sim b$) and $D_2 = \{c, d, e\}$ (a $3$-circuit, so $\{c, d\}, \{c, e\}, \{d, e\} \in \Delta$, meaning $c, d, e$ lie in three distinct $\sim$-classes). Since $|F| \ge 2$, $|D \setminus F| \ge 2$, and $|D| = 5$, we have either $|D \setminus F| = 2$ or $|D \setminus F| = 3$, and in either case $D \setminus F$ must be a single circuit (no $1$-circuits exist in $D$).

  - *Subcase IIa: $|D \setminus F| = 2$ (a non-edge) and $|F| = 3$.*
    Since $F \neq D_2$, we have $D \setminus F \neq D_1$, so $D \setminus F$ contains at least one vertex of $D_2$. Because $c, d, e$ are pairwise adjacent, $D \setminus F$ cannot lie inside $D_2$; hence up to relabeling $D \setminus F = \{a, c\}$ (a non-edge, so $a \sim c$) and $F = \{b, d, e\} \in \Delta$. By transitivity of $\sim$, $b \sim a \sim c$ gives $b \sim c$, so $\{b, c\} \notin \Delta$. Since $c, d, e$ are in distinct $\sim$-classes and $b \sim c$, the edges of the induced subcomplex $\Gamma$ on $\{b, c, d, e\}$ are all pairs except $\{b, c\}$; its $2$-faces include $F = \{b, d, e\}$ and exclude $D_2 = \{c, d, e\}$ (and no $2$-face can contain $\{b, c\}$). Thus $\Gamma$ is isomorphic to the $4$-vertex minor $M_1$, which is not Nim-regular by Fact 3, contradicting induced-subcomplex heredity.

  - *Subcase IIb: $|D \setminus F| = 3$ (a $3$-circuit) and $|F| = 2$ (an edge).*
    Since $F$ meets both $D_1$ and $D_2$, up to relabeling $F = \{a, c\} \in \Delta$ and $D \setminus F = \{b, d, e\}$ is a $3$-circuit. Thus $\{b, d\}, \{b, e\}, \{d, e\} \in \Delta$, so $b \not\sim d$ and $b \not\sim e$. Since $a \sim b$ and $a \not\sim c$ (edge $F$), the $\sim$-classes on $V$ are $\{a, b\}, \{c\}, \{d\}, \{e\}$; hence every pair in $V$ except $\{a, b\}$ is an edge of $\Delta$.
    - If $\{a, d, e\} \in \Delta$, then the induced subcomplex on $\{a, b, d, e\}$ has all edges except $\{a, b\}$, includes $\{a, d, e\}$, and excludes $\{b, d, e\}$, so it is isomorphic to $M_1$, contradicting Fact 3.
    - If $\{a, d, e\} \notin \Delta$, then $\{a, d, e\}$ is a $3$-circuit (all three of its edges belong to $\Delta$), as are $\{b, d, e\}$ and $\{c, d, e\}$, and $\{a, b\}$ is a $2$-circuit; hence all four belong to $\mathcal{B}$ by Fact 2. Apply Condition (C) to the face $F' = \{d, e\}$ and the disjoint set $S' = \{a, b, c\}$. Because $\{a, d, e\}, \{b, d, e\}, \{c, d, e\}$ are all non-faces, the only face $G$ with $F' \subseteq G \subseteq F' \cup S'$ is $G = F'$, forcing $S' \setminus G = \{a, b, c\}$. Checking all $4$ subsets $K \subseteq \{d, e\}$:
      - $K = \emptyset$: $\{a, b, c\} = \{a, b\} \uplus \{c\}$ exceeds $\{a, b\} \in \mathcal{B}$ by face $\{c\}$;
      - $K = \{d\}$: $\{a, b, c, d\} = \{a, b\} \uplus \{c, d\}$ exceeds $\{a, b\} \in \mathcal{B}$ by face $\{c, d\}$;
      - $K = \{e\}$: $\{a, b, c, e\} = \{a, b\} \uplus \{c, e\}$ exceeds $\{a, b\} \in \mathcal{B}$ by face $\{c, e\}$;
      - $K = \{d, e\}$: $\{a, b, c, d, e\} = \{a, d, e\} \uplus \{b, c\}$ exceeds $\{a, d, e\} \in \mathcal{B}$ by face $\{b, c\}$.
      Thus no choice of $K \subseteq F'$ yields $(S' \setminus G) \uplus K \in \mathcal{B}$, contradicting Condition (C).

In every case we reach a contradiction. Hence every Nim-regular complex on $n \le 5$ vertices has $\mathcal{B} = \mathrm{DUOC}(\Delta)$. $\square$

---

## Scope and Non-Claims

- **In scope:** Completely settles and refutes Question 9.5 of Ehrenborg and Steingrímsson (*E-JC* **3**, 1996, #R9, p. 31), Questions 1.1 and 4.2 of Reading (*E-JC* **6**, 1999, #R11, pp. 1, 8), and Reading's Section 4 Conjecture (p. 7) for every dimension $d \ge 2$ via the explicit family $\Delta_d$, and proves that $n = 6$ is the exact minimum vertex count of any counterexample.
- **Non-claims:** We do not classify all Nim-regular complexes of dimension $d \ge 2$ or characterize when $\mathcal{B} = \mathrm{DUOC}(\Delta)$ holds in higher dimensions, nor do we address Questions 9.1–9.4 of Ehrenborg and Steingrímsson (1996). Computational checks in [verify.py](verify.py) independently verify $\Delta_2$ (including the literal Simplicial Nim game tree on all $4^6 = 4,096$ heap vectors in $\{0,1,2,3\}^6$), $\Delta_3$, the constructive proof for $2 \le d \le 15$, and all $1,654$ shriekless complexes on $n \le 5$ vertices using pure integer arithmetic; the general proofs for all $d \ge 2$ and $n \le 5$ are written mathematical proofs, not externally peer-reviewed and not formalized in Lean 4.
