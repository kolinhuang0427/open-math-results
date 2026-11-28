# Proof of Liberatore's Conjecture 1 (Exponential Exact Formulae)

- **Target ID:** `liberatore-cs0209032-conj1`
- **Primary Source:** Paolo Liberatore, *"Complexity Results on DPLL and Resolution"*, `arXiv:cs/0209032v3` (31 Mar 2004; *ACM Trans. Comput. Logic* 7(2), 2006), §2 (`main.tex` L777–792, L824–828) and §3 Conjecture 1 (`conjecture-exact`, `main.tex` L1533–1540).
- **Verdict:** **TRUE (Settled Affirmatively for all integers $m \ge 0$).**

---

## 1. Exact Statement and Definitions

Following Liberatore (`arXiv:cs/0209032v3` §2, `main.tex` L777–792, L824–828):

- A **CNF formula** $F$ is a finite set of clauses (sets of literals). For a literal $\ell$, the restriction $F|\{\ell\}$ removes all clauses containing $\ell$ and removes $\bar{\ell}$ from all remaining clauses.
- A **backtracking search tree (BST)** of a formula $F$ (no unit propagation, no monotone literal rule, no subsumption) is:
  1. the empty tree $()$ if $\emptyset \in F$;
  2. a non-empty tree $(x\; T_1\; T_2)$ otherwise, where $x \in \operatorname{var}(F)$ and $T_1, T_2$ are BSTs of $F|\{\neg x\}$ and $F|\{x\}$, respectively.
- The **size** $|T|$ of a BST $T$ is the number of internal (branching) nodes: $|()| = 0$ and $|(x\; T_1\; T_2)| = 1 + |T_1| + |T_2|$ (matching `main.tex` L1100–1102, L1608, L1611–1612). Let $s(F) := \min \{|T| : T \text{ is a BST of } F\}$ be the optimal BST size of an unsatisfiable CNF $F$, and let
  $$\ell(F) := s(F) + 1$$
  be the minimum number of leaves of a BST of $F$. Thus $\ell(F) = 1$ if $\emptyset \in F$, and otherwise
  $$\ell(F) = \min_{x \in \operatorname{var}(F)} \big(\ell(F|\{\neg x\}) + \ell(F|\{x\})\big).$$

**Conjecture 1 (Exponential Exact Formulae, `main.tex` L1533–1540):**
> *There exists a polynomial-time algorithm that takes an integer $m$ in unary notation and gives a formula $L_m$ whose optimal BSTs have size equal to $2^m$.*

---

## 2. Main Theorem and Explicit Construction

**Theorem 1.** *There is an explicit $O(m^2 \log^2 m)$-time algorithm that, given an integer $m \ge 0$ in unary notation, constructs an unsatisfiable CNF formula $L_m$ with $O(m \log m)$ variables, at most $m(m+1)+1$ clauses (for $m \ge 1$; $2$ clauses for $m = 0$), maximum clause width at most $\lfloor \log_2 m \rfloor + 2$, and exact optimal BST size*
$$s(L_m) = 2^m \qquad (\text{equivalently, } \ell(L_m) = 2^m + 1).$$

### Construction of $L_m$

- **Case $m = 0$:** Output $L_0 := \{\{z\}, \{\neg z\}\}$, which has $s(L_0) = 1 = 2^0$.
- **Case $m \ge 1$:**
  1. Let $d := \lfloor \log_2 m \rfloor \ge 0$, so $2^d \le m < 2^{d+1}$, and let
     $$c := m - 2^d + 1 \in \{1, 2, \dots, 2^d\},$$
     so that $2^d - 1 + c = m$.
  2. Define the simple connected graph $G_{d,c} = (V, E)$ as a spanning subgraph of the $(d+1)$-dimensional hypercube $Q_{d+1}$ on vertex set $V := \{0,1\}^d \times \{0,1\}$ ($|V| = 2^{d+1}$):
     - include all $d \cdot 2^{d-1}$ edges of the lower subcube $Q_d \times \{0\}$,
     - include all $d \cdot 2^{d-1}$ edges of the upper subcube $Q_d \times \{1\}$,
     - include the $c$ matching edges $\{(u, 0), (u, 1)\}$ for the first $c$ vertices $u \in \{0,1\}^d$ in lexicographic order.
     Note that $|E| = d \cdot 2^d + c$, and every vertex of $G_{d,c}$ has degree either $d$ (for $2(2^d - c)$ vertices) or $d + 1$ (for $2c$ vertices). Since $c \ge 1$ and $Q_d$ is connected, $G_{d,c}$ is connected.
  3. Define the charge vector $b : V \to \{0,1\}$ by $b(0^d, 0) = 1$ and $b(v) = 0$ for all $v \ne (0^d, 0)$, so $\sum_{v \in V} b(v) = 1 \equiv 1 \pmod 2$.
  4. Construct the canonical **Tseitin CNF** $F_m := \operatorname{Tseitin}(G_{d,c}, b)$ on edge variables $\{x_e : e \in E\}$: for each vertex $v \in V$ with incident edge set $E(v)$ and each subset $S \subseteq E(v)$ with $|S| \not\equiv b(v) \pmod 2$, include the clause
     $$C_{v, S} := \bigvee_{e \in S} \neg x_e \;\vee\; \bigvee_{e \in E(v) \setminus S} x_e.$$
     (Equivalently, the clauses at $v$ forbid exactly those assignments $\alpha : E(v) \to \{0,1\}$ with $\sum_{e \in E(v)} \alpha(e) \not\equiv b(v) \pmod 2$.)
  5. Introduce one fresh variable $z \notin \{x_e : e \in E\}$ and output
     $$L_m := F_m +_z \bot \;=\; \{C \cup \{z\} : C \in F_m\} \cup \{\{\neg z\}\}.$$

**Size and polynomial runtime ($m \ge 1$):**
- Number of variables: $|E| + 1 = d \cdot 2^d + c + 1 \le m \lfloor \log_2 m \rfloor + m + 1 = O(m \log m)$.
- Number of clauses (noting that when $d = 0$, $c = 1 = 2^0$, so all $2$ vertices have degree $d+1=1$ and no vertex has degree $d=0$):
  $$|L_m| = 1 + 2c \cdot 2^{d} + 2(2^d - c) \cdot 2^{d-1} = 1 + (2^d + c) 2^d = 1 + (m+1) 2^d \le m(m+1) + 1 = O(m^2).$$
- Maximum clause width: $(d + 1) + 1 = \lfloor \log_2 m \rfloor + 2 = O(\log m)$.
- Each literal takes $O(\log m)$ bits to write, so generating $L_m$ from unary $1^m$ runs in $O(m^2 \log^2 m) = \operatorname{poly}(m)$ time.

---

## 3. Exact Structural Reductions

### Lemma 1 (Exact $+_z \bot$ Shift)
*For every unsatisfiable CNF $F$ and every variable $z \notin \operatorname{var}(F)$,*
$$\ell(F +_z \bot) = \ell(F) + 1 \qquad (\text{equivalently, } s(F +_z \bot) = s(F) + 1).$$

*Proof.*
- **Upper bound:** Branching on $z \in \operatorname{var}(F +_z \bot)$ at the root gives $(F +_z \bot)|\{z\} \ni \emptyset$ (from $\{\neg z\}$), a leaf of $1$ leaf, and $(F +_z \bot)|\{\neg z\} = F$, hence $\ell(F +_z \bot) \le 1 + \ell(F)$.
- **Lower bound:** Let $T$ be an optimal BST of $F +_z \bot$. Since $\emptyset \notin F +_z \bot$, every leaf path $\rho$ of $T$ falsifies either $\{\neg z\}$ (setting $z=1$) or $C \cup \{z\}$ for some $C \in F$ (setting $z=0$). Hence $T$ queries $z$ at $r \ge 1$ internal nodes. Replace every internal node querying $z$ by its $z = 0$ subtree (discarding its $z = 1$ subtree, which contains at least $1$ leaf). The resulting tree $T'$ has at most $|\operatorname{leaves}(T)| - r \le |\operatorname{leaves}(T)| - 1$ leaves, and every remaining leaf path $\rho'$ came from a path $\rho$ of $T$ that set $z = 0$ whenever it queried $z$ (and never set $z = 1$); therefore $\rho$ must have falsified some $C \cup \{z\}$ ($C \in F$), so $\rho'$ falsifies $C \in F$. Finally, traverse $T'$ top-down and prune any subtree at a node whose partial assignment already falsifies a clause of $F$, or replace any node querying a variable not in the current restricted formula by its left subtree; pruning only decreases the leaf count and produces a valid BST of $F$. Hence $\ell(F) \le |\operatorname{leaves}(T')| \le \ell(F +_z \bot) - 1$. $\square$

*(Remark: This also follows from Liberatore's Lemma `add-variable`, `main.tex` L1073–1105.)*

---

### Lemma 2 (Exact Edge-Deletion/Bridge Recurrence for Tseitin Formulae)
*For any finite simple graph $H = (V, E)$ and any charge vector $b : V \to \{0,1\}$, define $\operatorname{Tseitin}(H, b)$ as in Section 2 (so if $v$ has degree $0$ and $b(v) = 1$, then $C_{v,\emptyset} = \emptyset \in \operatorname{Tseitin}(H, b)$; if $v$ has degree $0$ and $b(v) = 0$, vertex $v$ contributes no clauses).*
1. *(Restriction identity)* *For every edge $e = \{u, w\} \in E$,*
   $$\operatorname{Tseitin}(H, b)|\{\neg x_e\} = \operatorname{Tseitin}(H - e, b), \qquad \operatorname{Tseitin}(H, b)|\{x_e\} = \operatorname{Tseitin}(H - e, b \oplus \mathbf{1}_u \oplus \mathbf{1}_w).$$
2. *(Charge invariance)* *If $H$ is connected and $b_1, b_2 : V \to \{0,1\}$ both satisfy $\sum_{v \in V} b_i(v) \equiv 1 \pmod 2$, then $\ell(\operatorname{Tseitin}(H, b_1)) = \ell(\operatorname{Tseitin}(H, b_2))$. Denote this common value by $L(H)$.*
3. *(Exact graph recurrence)* *$L(K_1) = 1$, and for every connected simple graph $H = (V, E)$ with $|E| \ge 1$,*
   $$L(H) = \min_{e \in E} \begin{cases} 2\, L(H - e) & \text{if } e \text{ is not a bridge of } H, \\ L(H_1) + L(H_2) & \text{if } e \text{ is a bridge of } H \text{ with } H - e = H_1 \sqcup H_2. \end{cases}$$

*Proof.*
1. For any vertex $v \notin \{u, w\}$, $x_e$ does not appear in $v$'s clauses. For $v \in \{u, w\}$, restricting $x_e = 0$ satisfies (deletes) all clauses $C_{v,S}$ with $e \in S$ and strips $x_e$ from all $C_{v,S}$ with $e \notin S$, leaving exactly the Tseitin clauses of $v$ in $H - e$ with charge $b(v)$. Restricting $x_e = 1$ satisfies all $C_{v,S}$ with $e \notin S$ and strips $\neg x_e$ from all $C_{v,S}$ with $e \in S$; setting $S' := S \setminus \{e\}$, the condition $|S| \not\equiv b(v)$ becomes $|S'| \not\equiv b(v) \oplus 1 \pmod 2$, giving exactly the Tseitin clauses of $v$ in $H - e$ with charge $b(v) \oplus 1$.
2. For any edge $f = \{p, q\} \in E$, the literal-negation involution $\tau_f(x_f) = \neg x_f$ (fixing all other variables) maps $\operatorname{Tseitin}(H, b)$ bijectively onto $\operatorname{Tseitin}(H, b \oplus \mathbf{1}_p \oplus \mathbf{1}_q)$, and preserves $\ell$ (by swapping the two children of every BST node branching on $x_f$). Since $b_1 \oplus b_2$ has even Hamming weight, we can pair its nonzero entries into pairs $\{p_j, q_j\}$, take a path $P_j$ between $p_j$ and $q_j$ in connected $H$, and let $P := \bigoplus_j P_j \subseteq E$ be their symmetric difference. Then $\bigoplus_{f \in P} (\mathbf{1}_{p_f} \oplus \mathbf{1}_{q_f}) = b_1 \oplus b_2$, so $\prod_{f \in P} \tau_f$ maps $\operatorname{Tseitin}(H, b_1)$ bijectively onto $\operatorname{Tseitin}(H, b_2)$, giving $\ell(\operatorname{Tseitin}(H, b_1)) = \ell(\operatorname{Tseitin}(H, b_2))$.
3. If $|V| = 1$ ($H = K_1$), then $E = \emptyset$ and $b(v) = 1$, so $\operatorname{Tseitin}(K_1, b) = \{\emptyset\}$ and $L(K_1) = 1$. Now suppose $H$ is connected with $|E| \ge 1$. Then every vertex has degree $\ge 1$, so $\emptyset \notin \operatorname{Tseitin}(H, b)$ and every $x_e$ ($e \in E$) occurs in $\operatorname{Tseitin}(H, b)$ (each endpoint $v$ of $e$ has $2^{d(v)-1} \ge 1$ clauses, all containing $x_e$ or $\neg x_e$). Hence $\operatorname{var}(\operatorname{Tseitin}(H, b)) = \{x_e : e \in E\}$.
   - If $e = \{u, w\}$ is **not a bridge** of $H$, then $H - e$ is connected and both $b$ and $b' := b \oplus \mathbf{1}_u \oplus \mathbf{1}_w$ still have odd sum $\sum_v b(v) \equiv \sum_v b'(v) \equiv 1 \pmod 2$. By (1) and (2), both branches have optimal leaf count $L(H - e)$, contributing $2 L(H - e)$.
   - If $e = \{u, w\}$ **is a bridge** of $H$, then $H - e = H_1 \sqcup H_2$ with $u \in V(H_1), w \in V(H_2)$. Since $\sum_{V(H)} b \equiv 1 \pmod 2$, one component (say $H_1$) has odd charge sum under $b$ and the other ($H_2$) has even charge sum. Under $b' = b \oplus \mathbf{1}_u \oplus \mathbf{1}_w$, these parities swap ($H_1$ even, $H_2$ odd). Let $A_i := \operatorname{Tseitin}(H_i, b|_{H_i})$. Because $H_2$ is connected and $\sum_{V(H_2)} b \equiv 0 \pmod 2$, pairing the $1$-charged vertices of $H_2$ by paths as in (2) gives a satisfying assignment $\alpha_2$ of $A_2$. Since $A_1$ and $A_2$ are variable-disjoint, $\ell(A_1 \cup A_2) \le \ell(A_1)$ trivially; conversely, restricting any BST $T$ of $A_1 \cup A_2$ by $\alpha_2$ (replacing each node querying $x \in \operatorname{var}(A_2)$ by its $\alpha_2(x)$-child, and pruning redundant nodes as in Lemma 1) yields a valid BST of $A_1$ with at most $|\operatorname{leaves}(T)|$ leaves, because $\alpha_2$ falsifies no clause of $A_2$. Hence $\ell(\operatorname{Tseitin}(H - e, b)) = \ell(A_1) = L(H_1)$, and symmetrically $\ell(\operatorname{Tseitin}(H - e, b')) = L(H_2)$, contributing $L(H_1) + L(H_2)$.

Taking the minimum over $e \in E$ yields (3). $\square$

---

## 4. Upper Bound: $L(G_{d,c}) \le 2^{2^d - 1 + c} = 2^m$

### Lemma 3 (Upper Bound on $Q_d$ and $G_{d,c}$)
1. *For every integer $d \ge 0$, $L(Q_d) \le 2^{2^d - 1}$.*
2. *For every integer $d \ge 0$ and $1 \le c \le 2^d$, $L(G_{d,c}) \le 2^{2^d - 1 + c}$.*

*Proof.*
1. Induction on $d \ge 0$. For $d = 0$, $Q_0 = K_1$ and $L(K_1) = 1 = 2^{2^0 - 1}$. For $d \ge 1$, $Q_d$ consists of two vertex-disjoint copies of $Q_{d-1}$ joined by $2^{d-1}$ matching edges $e_1, \dots, e_{2^{d-1}}$. Applying Lemma 2(3) successively to $e_1, \dots, e_{2^{d-1}-1}$ (each is a non-bridge because $e_{2^{d-1}}$ still connects the two connected copies of $Q_{d-1}$) and then to the bridge $e_{2^{d-1}}$ gives
   $$L(Q_d) \le 2^{2^{d-1} - 1} \big(L(Q_{d-1}) + L(Q_{d-1})\big) \le 2^{2^{d-1}} \cdot 2^{2^{d-1} - 1} = 2^{2^d - 1}.$$
2. $G_{d,c}$ consists of two vertex-disjoint copies of $Q_d$ joined by $c$ matching edges $f_1, \dots, f_c$. Deleting $f_1, \dots, f_{c-1}$ (each is a non-bridge since $f_c$ connects the two copies of $Q_d$) and then splitting on the bridge $f_c$ gives
   $$L(G_{d,c}) \le 2^{c - 1} \big(L(Q_d) + L(Q_d)\big) \le 2^c \cdot 2^{2^d - 1} = 2^{2^d - 1 + c}. \quad \square$$

---

## 5. Lower Bound: $L(H) \ge 2^{|E(H)| - F(|V(H)|)}$ for Every Connected Subgraph $H \subseteq Q_D$

We first record the elementary edge-density bound for subgraphs of hypercubes (self-contained, after Graham 1970 / Hart 1976).

### Lemma 4 (Hypercube Edge-Density Bound)
*For any $D \ge 0$ and any subgraph $H = (S, E_H)$ of $Q_D$ with $k = |S| \ge 1$ vertices:*
$$|E_H| \le e_{\max}(k) := \begin{cases} 2 & \text{if } k = 3, \\ 5 & \text{if } k = 5, \\ \frac{k}{2} \log_2 k & \text{if } k \notin \{3, 5\}. \end{cases}$$

*Proof.*
- **General bound $|E_H| \le \frac{k}{2} \log_2 k$ for all $k \ge 1$:** Induct on $D \ge 0$. For $D = 0$, $k = 1$ and $|E_H| = 0 = \frac{1}{2}\log_2 1$. For $D \ge 1$, partition $S = S_0 \sqcup S_1$ according to the $D$-th coordinate, with $a = |S_0|$, $b = |S_1|$, $a + b = k$, and WLOG $a \le b$. If $a = 0$, $H$ embeds in $Q_{D-1}$ and the claim holds by induction. If $a \ge 1$, the edges between $S_0$ and $S_1$ form a matching so there are at most $\min(a, b) = a$ cross-edges. By induction on $Q_{D-1}$,
  $$|E_H| \le \frac{a}{2} \log_2 a + \frac{b}{2} \log_2 b + a.$$
  Setting $p := \frac{a}{k} \in (0, \tfrac{1}{2}]$ and $H_2(p) := -p \log_2 p - (1-p)\log_2(1-p)$, we compute
  $$\frac{k}{2}\log_2 k - \left(\frac{a}{2}\log_2 a + \frac{b}{2}\log_2 b + a\right) = k \left(\frac{1}{2} H_2(p) - p\right) \ge 0,$$
  because $p \mapsto \frac{1}{2} H_2(p) - p$ is concave on $[0, \tfrac{1}{2}]$ (as $H_2''(p) = -\frac{1}{p(1-p)\ln 2} < 0$) and vanishes at both endpoints $p = 0$ and $p = \tfrac{1}{2}$.
- **Sharp cases $k = 3$ and $k = 5$:** Since $Q_D$ is bipartite (partition by parity of Hamming weight), $Q_D$ is triangle-free; hence any $3$-vertex subgraph has at most $2$ edges. Moreover, any two distinct vertices $u, v \in \{0,1\}^D$ have $2$ common neighbors if they differ in exactly $2$ coordinates and $0$ common neighbors otherwise, so $Q_D$ contains no $K_{2,3}$. Any bipartite graph on $5$ vertices has color classes of sizes $(0,5)$, $(1,4)$, or $(2,3)$, with maximum edge counts $0$, $4$, or $6$ (uniquely $K_{2,3}$); excluding $K_{2,3}$ gives $|E_H| \le 5$. $\square$

---

### Lemma 5 (Analytic Inequality)
*Define $F_0(x) := \frac{x}{2}\log_2 x - x + 1$ for $x > 0$, and for integers $k \ge 1$ define*
$$F(k) := \begin{cases} \log_2(4/3) & \text{if } k = 3, \\ \log_2(32/9) & \text{if } k = 5, \\ F_0(k) & \text{if } k \notin \{3, 5\}. \end{cases}$$
*Then for every integer $k \ge 6$ and all positive integers $a, b$ with $a + b = k$,*
$$S(k, a, b) := \frac{1}{2}\, 2^{\,F(k) - F(a) - e_{\max}(b)} + \frac{1}{2}\, 2^{\,F(k) - F(b) - e_{\max}(a)} \ge 1.$$

*Proof.* By symmetry of $a$ and $b$, assume $1 \le a \le b$. Note that $F(k) = F_0(k)$ since $k \ge 6$.

**Step 1: Pure continuous inequality.** For every integer $k \ge 6$ and integer $a$ with $1 \le a \le k/2$, set $p := a/k \in [\frac{1}{k}, \frac{1}{2}]$ and define
$$g(k, p) := \frac{1}{2}\, 2^{\,F_0(k) - F_0(pk) - \frac{(1-p)k}{2}\log_2((1-p)k)} + \frac{1}{2}\, 2^{\,F_0(k) - F_0((1-p)k) - \frac{pk}{2}\log_2(pk)}.$$
Direct cancellation of $\log_2 k$ and constants gives, with $t := \frac{1}{2} - p \in [0, \frac{1}{2} - \frac{1}{k}]$:
$$F_0(k) - F_0(pk) - \frac{(1-p)k}{2}\log_2((1-p)k) = k\left(\frac{1}{2} H_2(p) - (1-p)\right) = -\frac{k}{2}\big(1 - H_2(\tfrac{1}{2}-t)\big) - kt,$$
$$F_0(k) - F_0((1-p)k) - \frac{pk}{2}\log_2(pk) = k\left(\frac{1}{2} H_2(p) - p\right) = -\frac{k}{2}\big(1 - H_2(\tfrac{1}{2}-t)\big) + kt.$$
Therefore
$$g(k, \tfrac{1}{2} - t) = \exp\!\left(-\frac{k}{2} D(t)\right) \cosh(k t \ln 2),$$
where $D(t) := (\ln 2)\big(1 - H_2(\frac{1}{2} - t)\big) = (\frac{1}{2}-t)\ln(1-2t) + (\frac{1}{2}+t)\ln(1+2t)$. Thus $g(k, \frac{1}{2} - t) \ge 1$ is equivalent to $\phi_k(t) \ge 0$, where for any real $N > 0$ and $t \in [0, \frac{1}{2})$ we define
$$\phi_N(t) := \frac{\ln\cosh(N t \ln 2)}{N} - \frac{1}{2} D(t).$$

We prove $\phi_k(t) \ge 0$ for all integers $k \ge 6$ and all $t = \frac{1}{2} - \frac{a}{k} \in [0, \frac{1}{2} - \frac{1}{k}]$ via three elementary observations:
1. *Monotonicity in $N$:* Let $h(u) := \frac{\ln\cosh u}{u}$ for $u > 0$. Then $h'(u) = \frac{u\tanh u - \ln\cosh u}{u^2}$. Since $(u\tanh u - \ln\cosh u)' = u\operatorname{sech}^2 u > 0$ for $u > 0$ and the numerator vanishes at $u = 0$, we have $h'(u) > 0$ for all $u > 0$. Writing $\frac{\ln\cosh(Nt\ln 2)}{N} = (t\ln 2)\, h(Nt\ln 2)$, we see that $N \mapsto \phi_N(t)$ is strictly increasing on $(0, \infty)$ for every fixed $t > 0$.
2. *Strict monotonicity of $\phi_N''(t)$:* Differentiating $D(t)$ twice on $[0, \frac{1}{2})$ gives $D'(t) = \ln\frac{1+2t}{1-2t}$ and $D''(t) = \frac{4}{1 - 4t^2}$, hence
   $$\phi_N''(t) = N(\ln 2)^2 \operatorname{sech}^2(N t \ln 2) - \frac{2}{1 - 4t^2}.$$
   As $t$ increases on $[0, \frac{1}{2})$, $\operatorname{sech}^2(N t \ln 2)$ is strictly decreasing and $\frac{2}{1-4t^2}$ is strictly increasing, so $\phi_N''(t)$ is strictly decreasing on $[0, \frac{1}{2})$. Moreover, $\ln 2 = \sum_{j=1}^\infty \frac{1}{j 2^j} > \frac{1}{2} + \frac{1}{8} + \frac{1}{24} + \frac{1}{64} = \frac{131}{192} > \frac{2}{3}$, so for $N \ge 6$:
   $$\phi_N''(0) = N(\ln 2)^2 - 2 > 6 \cdot \frac{4}{9} - 2 = \frac{2}{3} > 0.$$
   Since $\phi_N(0) = \phi_N'(0) = 0$, $\phi_N''(0) > 0$, and $\phi_N''$ is strictly decreasing on $[0, \frac{1}{2})$, on any interval $[0, T] \subset [0, \frac{1}{2})$ the derivative $\phi_N'$ can cross zero at most once (from positive to negative). Consequently, $\phi_N$ achieves its minimum on $[0, T]$ at an endpoint: if $\phi_N(T) \ge 0$, then $\phi_N(t) \ge 0$ for all $t \in [0, T]$.
3. *Three regimes covering all integers $k \ge 6$ and $t = \frac{1}{2} - \frac{a}{k} \in [0, \frac{1}{2} - \frac{1}{k}]$:*
   - **Regime A ($t \in [0, \frac{1}{3}]$):** By monotonicity in $N$, $\phi_k(t) \ge \phi_6(t)$. By (2), it suffices to check $\phi_6(\frac{1}{3}) \ge 0$, i.e., $\cosh(2\ln 2) \ge \exp(3 D(\frac{1}{3}))$. Since $\cosh(2\ln 2) = \frac{4 + 1/4}{2} = \frac{17}{8}$ and $3 D(\frac{1}{3}) = \frac{1}{2}\ln\frac{1}{3} + \frac{5}{2}\ln\frac{5}{3}$, this is equivalent to
     $$\frac{17}{8} \ge \frac{5^{5/2}}{3^3} \iff 17^2 \cdot 3^6 = 210{,}681 \ge 200{,}000 = 8^2 \cdot 5^5,$$
     which holds strictly.
   - **Regime B ($t \in (\frac{1}{3}, \frac{5}{14}]$):** Since $t = \frac{1}{2} - \frac{a}{k} > \frac{1}{3}$ for integers $k \ge 6$ and $a \ge 1$, we have $\frac{a}{k} < \frac{1}{6}$, so $k > 6a \ge 6$, hence $k \ge 7$. By monotonicity in $N$, $\phi_k(t) \ge \phi_7(t)$. By (2), it suffices to check $\phi_7(\frac{5}{14}) \ge 0$, i.e., $\cosh(\frac{5}{2}\ln 2) \ge \exp(\frac{7}{2} D(\frac{5}{14}))$. Since $\cosh(\frac{5}{2}\ln 2) = \frac{2^{5/2} + 2^{-5/2}}{2} = \frac{33}{8\sqrt{2}}$ and $\frac{7}{2} D(\frac{5}{14}) = \frac{1}{2}\ln\frac{2}{7} + 3\ln\frac{12}{7}$, this is equivalent to
     $$\frac{33}{8\sqrt{2}} \ge \frac{\sqrt{2}\cdot 12^3}{7^{7/2}} \iff 33^2 \cdot 7^7 = 896{,}838{,}327 \ge 764{,}411{,}904 = 16^2 \cdot 12^6,$$
     which holds strictly.
   - **Regime C ($t \in (\frac{5}{14}, \frac{1}{2} - \frac{1}{k}]$):** Here $p = \frac{1}{2} - t \in [\frac{1}{k}, \frac{1}{7})$, so $k \ge \frac{1}{p}$. By monotonicity in $N$ and the elementary inequality $\ln\cosh u = \ln\frac{e^u + e^{-u}}{2} > u - \ln 2$ (for all $u > 0$),
     $$\phi_k(t) \ge \phi_{1/p}(t) = p \ln\cosh\!\left(\frac{(1-2p)\ln 2}{2p}\right) - \frac{\ln 2}{2}\big(1 - H_2(p)\big) > (\ln 2)\left(\frac{1-2p}{2} - p - \frac{1 - H_2(p)}{2}\right) = \frac{\ln 2}{2}\big(H_2(p) - 4p\big).$$
     Since $p \mapsto H_2(p) - 4p$ is concave on $[0, \frac{1}{7}]$, vanishes at $p = 0$, and at $p = \frac{1}{7}$ satisfies
     $$H_2(\tfrac{1}{7}) > \frac{4}{7} \iff 7 H_2(\tfrac{1}{7}) = \log_2\!\left(\frac{7^7}{6^6}\right) > 4 \iff 7^7 = 823{,}543 > 746{,}496 = 16 \cdot 6^6,$$
     we have $\phi_k(t) > 0$ for all $p \in (0, \frac{1}{7}]$.

Thus $g(k, a/k) \ge 1$ for every integer $k \ge 6$ and every $1 \le a \le k - 1$.

**Step 2: Handling the exceptional values $a, b \in \{3, 5\}$.**
Recall $1 \le a \le b$ and $k = a + b \ge 6$. There are three exhaustive cases:
- **Case (i): $a, b \notin \{3, 5\}$.** Then $F(a) = F_0(a)$, $F(b) = F_0(b)$, $e_{\max}(a) = \frac{a}{2}\log_2 a$, $e_{\max}(b) = \frac{b}{2}\log_2 b$, so $S(k, a, b) = g(k, a/k) \ge 1$ by Step 1.
- **Case (ii): $a \in \{3, 5\}$ and $b \notin \{3, 5\}$.** Here $a < b$. Let $E_1 := F_0(k) - F_0(a) - \frac{b}{2}\log_2 b$ and $E_2 := F_0(k) - F_0(b) - \frac{a}{2}\log_2 a$; note $E_2 - E_1 = b - a > 0$, so $2^{E_2} > 2^{E_1}$. Define $\Delta(a) := F(a) - F_0(a)$ and $\delta(a) := \frac{a}{2}\log_2 a - e_{\max}(a)$. Exact integer comparisons verify $\delta(a) > \Delta(a) > 0$:
  - For $a = 3$: $\Delta(3) = \frac{1}{2}\log_2\frac{256}{243} > 0$, $\delta(3) = \frac{1}{2}\log_2\frac{27}{16} > 0$, and $\delta(3) - \Delta(3) = \log_2\frac{81}{64} > 0$.
  - For $a = 5$: $\Delta(5) = \frac{1}{2}\log_2\frac{262144}{253125} > 0$, $\delta(5) = \frac{1}{2}\log_2\frac{3125}{1024} > 0$, and $\delta(5) - \Delta(5) = \log_2\frac{28125}{16384} > 0$.

  Hence
  $$2\big(S(k,a,b) - g(k, a/k)\big) = 2^{E_2}(2^{\delta(a)} - 1) - 2^{E_1}(1 - 2^{-\Delta(a)}) > 2^{E_1}\big(2^{\delta(a)} + 2^{-\Delta(a)} - 2\big) > 2^{E_1}\big(2^{\Delta(a)} + 2^{-\Delta(a)} - 2\big) > 0,$$
  by AM-GM, so $S(k, a, b) > g(k, a/k) \ge 1$.
- **Case (iii): $b \in \{3, 5\}$.** Since $1 \le a \le b$ and $a + b \ge 6$, the only possible triples $(k, a, b)$ are the six finite cases:
  - $(6, 3, 3)$: $S = 2^{3\log_2 6 - 5 - \log_2(4/3) - 2} = \frac{6^3 \cdot 3}{2^9} = \frac{81}{64} > 1$.
  - $(6, 1, 5)$: $S = \frac{1}{2}\big(\frac{6^3}{2^{10}} + \frac{6^3 \cdot 9}{2^{10}}\big) = \frac{270}{256} = \frac{135}{128} > 1$.
  - $(7, 2, 5)$: $S = \frac{1}{2}\big(\frac{7^{7/2}}{2^{11}} + \frac{7^{7/2} \cdot 9}{2^{12}}\big) = \frac{11 \cdot 7^{7/2}}{8192} > 1$ since $11^2 \cdot 7^7 = 99{,}648{,}703 > 67{,}108{,}864 = 8192^2$.
  - $(8, 3, 5)$: $S = \frac{1}{2}\big(2^{5 - \log_2(4/3) - 5} + 2^{5 - \log_2(32/9) - 2}\big) = \frac{1}{2}\big(\frac{3}{4} + \frac{9}{4}\big) = \frac{3}{2} > 1$.
  - $(9, 4, 5)$: $S = \frac{1}{2}\big(\frac{3^9}{2^{14}} + \frac{3^9 \cdot 9}{2^{17}}\big) = \frac{17 \cdot 3^9}{2^{18}} = \frac{334{,}611}{262{,}144} > 1$.
  - $(10, 5, 5)$: $S = 2^{5\log_2 10 - 9 - \log_2(32/9) - 5} = \frac{10^5 \cdot 9}{2^{19}} = \frac{28{,}125}{16{,}384} > 1$.

This exhausts all pairs $(a, b)$ and proves Lemma 5. $\square$

---

### Lemma 6 (Universal Hypercube-Subgraph Lower Bound)
*For every $D \ge 0$ and every connected subgraph $H = (V_H, E_H)$ of $Q_D$,*
$$L(H) \ge 2^{\,|E_H| - F(|V_H|)}.$$

*Proof.* We first observe that for every tree $T$, every edge is a bridge, so an immediate induction on $|V(T)|$ using Lemma 2(3) gives $L(T) = |V(T)|$. We now prove Lemma 6 by induction on $(|V_H|, |E_H|)$ in lexicographic order.

- **Base cases $|V_H| \le 5$:** Let $k = |V_H|$ and $e = |E_H|$. By Lemma 4 (bipartiteness, triangle-freeness, and $K_{2,3}$-freeness of $Q_D$):
  - $k = 1$: $e = 0$, $F(1) = 0$, $L(K_1) = 1 = 2^{0 - 0}$.
  - $k = 2$: $e = 1$, $F(2) = 0$, $L(K_2) = 2 = 2^{1 - 0}$.
  - $k = 3$: $H \cong P_3$ ($e = 2$), $L(P_3) = 3 = 2^{2 - \log_2(4/3)} = 2^{e - F(3)}$.
  - $k = 4$: $F(4) = 1$ and $e \in \{3, 4\}$. If $e = 3$, $H$ is a tree so $L(H) = 4 = 2^{3-1}$. If $e = 4$, $H \cong C_4$; every edge is a non-bridge leaving $P_4$, so $L(C_4) = 2 L(P_4) = 8 = 2^{4-1}$.
  - $k = 5$: $F(5) = \log_2(32/9)$ and $e \in \{4, 5\}$. If $e = 4$, $H$ is a tree so $L(H) = 5 > \frac{9}{2} = 2^{4 - \log_2(32/9)}$. If $e = 5$, $H$ is connected, bipartite, and unicyclic, so $H$ consists of a $4$-cycle plus one pendant edge (a $5$-cycle is non-bipartite). Deleting the pendant bridge gives $L(C_4) + L(K_1) = 9$; deleting any cycle edge gives $2 L(T_5) = 10$; thus $L(H) = \min(9, 10) = 9 = 2^{5 - \log_2(32/9)}$.
- **Inductive step ($k = |V_H| \ge 6$):** Let $e^* \in E_H$ attain the minimum in Lemma 2(3).
  - *Subcase 1: $e^*$ is not a bridge of $H$.* Then $H - e^*$ is a connected subgraph of $Q_D$ with $k$ vertices and $|E_H| - 1$ edges. By the induction hypothesis,
    $$L(H) = 2\, L(H - e^*) \ge 2 \cdot 2^{(|E_H| - 1) - F(k)} = 2^{|E_H| - F(k)}.$$
  - *Subcase 2: $e^*$ is a bridge of $H$.* Then $H - e^* = H_1 \sqcup H_2$, where $H_1, H_2$ are connected subgraphs of $Q_D$ with $a := |V(H_1)| \ge 1$, $b := |V(H_2)| \ge 1$, $a + b = k$, and $e_1 + e_2 = |E_H| - 1$ (where $e_i := |E(H_i)|$). By the induction hypothesis (since $a, b < k$), Lemma 4 ($e_1 \le e_{\max}(a)$, $e_2 \le e_{\max}(b)$), and Lemma 5,
    $$\begin{aligned}
    L(H) = L(H_1) + L(H_2) &\ge 2^{e_1 - F(a)} + 2^{e_2 - F(b)} \\
    &= 2^{(e_1 + e_2 + 1) - F(k)} \left(\frac{1}{2}\, 2^{\,F(k) - F(a) - e_2} + \frac{1}{2}\, 2^{\,F(k) - F(b) - e_1}\right) \\
    &\ge 2^{|E_H| - F(k)} \cdot S(k, a, b) \;\ge\; 2^{|E_H| - F(k)}. \quad \square
    \end{aligned}$$

---

## 6. Proof of Theorem 1 (Completion)

- For $m = 0$, $L_0 = \{\{z\}, \{\neg z\}\}$ has $\ell(L_0) = 2$, so $s(L_0) = 1 = 2^0$.
- For any integer $m \ge 1$, let $d = \lfloor \log_2 m \rfloor \ge 0$ and $c = m - 2^d + 1 \in \{1, \dots, 2^d\}$. Since $G_{d,c}$ is a connected subgraph of $Q_{d+1}$ with $|V(G_{d,c})| = 2^{d+1} \notin \{3, 5\}$ and $|E(G_{d,c})| = d \cdot 2^d + c$, we have
  $$F(2^{d+1}) = F_0(2^{d+1}) = \frac{2^{d+1}}{2}(d+1) - 2^{d+1} + 1 = (d - 1) 2^d + 1.$$
  Applying Lemma 6 gives
  $$L(G_{d,c}) \ge 2^{\,(d \cdot 2^d + c) - ((d - 1) 2^d + 1)} = 2^{2^d - 1 + c} = 2^m.$$
  Combining this with Lemma 3(2) ($L(G_{d,c}) \le 2^{2^d - 1 + c} = 2^m$) yields
  $$\ell(F_m) = L(G_{d,c}) = 2^m.$$
  Finally, Lemma 1 applied to $L_m = F_m +_z \bot$ gives $\ell(L_m) = \ell(F_m) + 1 = 2^m + 1$, hence
  $$s(L_m) = \ell(L_m) - 1 = 2^m.$$
  Since $L_m$ is constructed from $1^m$ in $O(m^2 \log^2 m) = \operatorname{poly}(m)$ time, Liberatore's Conjecture 1 holds. $\square$

### Consequence (Liberatore §3)
Combining Theorem 1 with Liberatore's two conditional theorems in §3 (`arXiv:cs/0209032v3`, `Theorem 3` at `main.tex` L1563–1568 and `Theorem 4` at L1631–1636) immediately discharges their sole unproven hypothesis (Conjecture 1), yielding unconditional $\mathbf{D}^P$-hardness and $\Delta_2^p[\log n]$-hardness of `OTS` for backtracking and DPLL (modulo Liberatore's reductions in §3).

---

## 7. Verification Receipt

The standalone exact-arithmetic (zero-float, pure Python stdlib) script [`verify.py`](verify.py) independently verifies:
1. All exact integer inequalities in Lemma 5 ($\ln 2 > \frac{131}{192} > \frac{2}{3}$, $\phi_6(\frac{1}{3}) > 0$, $\phi_7(\frac{5}{14}) > 0$, $H_2(\frac{1}{7}) > \frac{4}{7}$, $\delta(a) > \Delta(a) > 0$ for $a \in \{3,5\}$, and all $6$ finite triples $(6,3,3), (6,1,5), (7,2,5), (8,3,5), (9,4,5), (10,5,5)$).
2. Explicit BST witness construction and direct verification against Liberatore's exact BST definition (`x in var(F)`, `empty clause in F` at every leaf, zero unit propagation, exact node count $2^m$) for all $m = 0, 1, \dots, 12$, plus formula-size formulas for $m = 0, \dots, 64$.
3. Exact raw-CNF optimal BST dynamic programming (directly on $L_m$, without any graph reduction) confirming $s(L_m) = 2^m$ for $m = 0, 1, 2, 3, 4, 5$.
4. Exact Tseitin edge-recurrence (Lemma 2(3)) verification directly on $G_{d,c}$ confirming $L(G_{d,c}) = 2^m$ for $m = 1, \dots, 7$ and exact Harper recurrence $\psi(2^d) = 2^{2^d - 1}$ for $d = 0, \dots, 7$.
