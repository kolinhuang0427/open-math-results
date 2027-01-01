# Exact Semantic Space of the Two-XOR-Clause Formula Family $T_n$

- **Target:** [TARGET.md](TARGET.md) — O. Beyersdorff and O. Kullmann, *Hardness measures and resolution lower bounds*, `arXiv:1310.7627v2` [cs.CC] (2014-02-17), §6.1, Question `que:2xor` (`main.tex`, L2848–2850) and §9.1, Theorem `thm:2xor` (L3171–3178); encoding $X_1$ from M. Gwynne and O. Kullmann, *On SAT representations of XOR constraints*, `arXiv:1309.3060v4`, Definition `def:1softxor` (L2374–2385).
- **Verifier:** [verify.py](verify.py) (standalone, pure-integer, zero-float Python verification script; also cross-checked by an unbundled auxiliary symmetry-free C++20 verifier, §8).
- **Epistemic status:** Computer-assisted proof (Theorem 3 relies on an exact finite prime-implicate breadth-first closure of $554{,}924$ clause-sets, checked via $7{,}555$ symmetry orbits in [verify.py](verify.py) and independently without symmetry in C++20). All claims have been checked internally; this proof has **not** been externally peer-reviewed or formalized in a proof assistant such as Lean or Coq.

---

## 1. Problem Statement and Verbatim Definitions

Following `arXiv:1310.7627v2` (`main.tex`, L79–80, L241–242, L1901–1903), $\mathbb{N} = \{1, 2, 3, \dots\}$ and $\mathbb{N}_0 = \{0, 1, 2, \dots\}$. Let $\mathrm{Va}$ be the set of Boolean variables and $\mathrm{Lit} = \mathrm{Va} \cup \overline{\mathrm{Va}}$ the set of literals, with $\overline{\overline{v}} = v$. A *clause* is a finite non-tautological set $C \subset \mathrm{Lit}$ ($C \cap \overline{C} = \emptyset$); $\mathrm{Cl}$ is the set of all clauses and $\bot := \emptyset \in \mathrm{Cl}$ is the empty clause. A *clause-set* is a finite subset $F \subseteq \mathrm{Cl}$; $\mathrm{Cls}$ is the set of all clause-sets, $\top := \emptyset \in \mathrm{Cls}$ is the empty clause-set, $c(F) := |F|$ is the number of clauses in $F$, and $\mathrm{USAT} \subset \mathrm{Cls}$ is the set of unsatisfiable clause-sets. Semantic entailment $F \models G$ means every total assignment satisfying every clause of $F$ satisfies every clause of $G$.

### Verbatim Definitions from the Primary Sources

**Semantic space** (`arXiv:1310.7627v2`, `main.tex` L2081–2092):

```latex
\begin{defi}\label{def:spaceres}
  Consider $F \in \Cls$ and $k \in \NN$. A \textbf{semantic $k$-sequence for $F$} is a sequence $F_1, \dots, F_p \in \Cls$, $p \in \NN$, fulfilling the following conditions:
  \begin{enumerate}
  \item For all $i \in \tb 1p$ holds $c(F_i) \le k$.
  \item $F_1 = \top$, and for $i \in \tb 2p$ either holds
    \begin{enumerate}
    \item $F_{i-1} \models F_i$ (inference), or
    \item there is $C \in F$ with $F_i = F_{i-1} \cup \set{C}$ (axiom download).
    \end{enumerate}
  \end{enumerate}
  A semantic sequence is called \textbf{complete} if $F_p \in \Usat$. For $F \in \Usat$ the \textbf{semantic-space complexity} of $F$, denoted by $\bmm{\semspace(F)} \in \NN$, is the minimal $k \in \NN$ such there is a complete semantic $k$-sequence for $F$.
\end{defi}
```

Note that inference steps integrate simultaneous clause erasure and impose **no restriction on clause width**; every clause in every $F_i$ is simply an element of $\mathrm{Cl}$. (See also Lemma `lem:standsemseq`, L2138–2150, and Corollary `cor:semspacegek`, L2173; for resolution-space complexity $\mathrm{rs}(F)$, Definition `def:spaceresprop`, L2201–2212, restricts inferences to adding a single binary resolvent with simultaneous erasure and requires $\bot \in F_p$, so $\mathrm{ss}(F) \le \mathrm{rs}(F)$ for all $F \in \mathrm{USAT}$.)

**Question `que:2xor`** (`arXiv:1310.7627v2`, `main.tex` L2848–2850):

```latex
\begin{quest}\label{que:2xor}
  What is the semantic space of the (unsatisfiable) example of 2 XOR-clauses (Theorem \ref{thm:2xor})?
\end{quest}
```

**Theorem `thm:2xor`** (`arXiv:1310.7627v2`, `main.tex` L3171–3178):

```latex
\begin{thm}\label{thm:2xor}
  For $n \in \NN$ and (different) variables $v_1,\dots,v_n$ consider the system
  \begin{eqnarray*}
    v_1 \oplus v_2 \oplus \dots \oplus v_n &=& 0 \\
    v_1 \oplus v_2 \oplus \dots \oplus \ol{v_n} &=& 0,
  \end{eqnarray*}
  that is, consider the XOR-clauses $C_1 := \set{v_1,\dots,v_n}$ and $C_2 := \set{v_1,\dots,v_{n-1},\ol{v_n}}$. ... Now let $T_n := X_1(\set{C_1,C_2})$ ...
\end{thm}
```

**Natural splitting $X_1$** (`arXiv:1309.3060v4`, `main.tex` L2374–2385, `exp:xortrans` L2393–2397, and L2409):

```latex
\begin{defi}\label{def:1softxor}
  Consider an XOR-clause $C = \set{x_1,\dots,x_n} \in \Cl$. The \textbf{natural splitting} of $C$ is the XOR-clause-set $F'$ obtained as follows, using $n := \abs{C}$:
  \begin{itemize}
  \item If $n \le 2$, then $F' := \set{C}$.
  \item Otherwise choose pairwise different new variables $y_2, \dots, y_{n-1} \in \Va \sm \var(C)$, and let
    \begin{displaymath}
      F' := \set{x_1 \oplus x_2 = y_2} \cup \set{y_{i-1} \oplus x_i = y_i}_{i \in \tb 3{n-1}} \cup \set{y_{n-1} \oplus x_n = 0}
    \end{displaymath}
    (i.e., $F' = \set{\set{x_1,x_2,y_2}} \cup \set{\set{y_{i-1},x_i,y_{i}}}_{i \in \tb 3{n-1}} \cup \set{\set{y_{n-1},x_n}}$).
  \end{itemize}
  Then $F'$ as XOR-clause-set is a representation of $\set{C}$. Let $\bmm{X_1(C)} := X_0(F')$.
\end{defi}
```

Here $X_0$ converts each linear constraint $\ell_1 \oplus \dots \oplus \ell_m = b$ ($b \in \{0, 1\}$) into the $2^{m-1}$ clauses forbidding all assignments with $\ell_1 \oplus \dots \oplus \ell_m \neq b$; for instance, $X_0(x_1 \oplus x_2 = y_2) = \{\{x_1, x_2, \overline{y_2}\}, \{x_1, \overline{x_2}, y_2\}, \{\overline{x_1}, x_2, y_2\}, \{\overline{x_1}, \overline{x_2}, \overline{y_2}\}\}$. For an XOR-clause-set $F$, $X_1(F) := \bigcup_{C \in F} X_1(C)$ with pairwise disjoint fresh variables for distinct $C \in F$.

### Explicit Definition of $T_n$ and Canonical Ordering

Following the canonical shared variable ordering $(v_1, \dots, v_n)$ written in `thm:2xor` (whose proof sets $v_2, \dots, v_{n-1}$ to obtain a 2-CNF) and Corollary `cor:hdTs` (two parallel binary-XOR chains on $v_1, \dots, v_n$ and $v_1, \dots, v_{n-1}, \overline{v_n}$)—and confirmed explicitly as a parallel-chain Tseitin ladder (with all vertex charges $0$ except the rightmost $v_n$-side vertex) in `arXiv:1309.3060v4`, Example `exp:twoxorts` (L2507–2515)—and choosing pairwise distinct auxiliary variables $y_2, \dots, y_{n-1}$ for $C_1$ and $z_2, \dots, z_{n-1}$ for $C_2$, the clause-set $T_n := X_1(\{C_1, C_2\})$ is:
- $T_1 = \{\{\overline{v_1}\}, \{v_1\}\}$ ($1$ variable, $2$ clauses);
- $T_2 = A_2 := \{\{v_1, v_2\}, \{v_1, \overline{v_2}\}, \{\overline{v_1}, v_2\}, \{\overline{v_1}, \overline{v_2}\}\}$ ($2$ variables, $4$ clauses);
- For $n \ge 3$, on the $3n - 4$ variables $\{v_1, \dots, v_n, y_2, \dots, y_{n-1}, z_2, \dots, z_{n-1}\}$, $T_n$ consists of the $8n - 12$ clauses encoding via $X_0$ the $2n - 2$ parity constraints:
  $$\begin{aligned}
    v_1 \oplus v_2 \oplus y_2 &= 0, & y_{i-1} \oplus v_i \oplus y_i &= 0 \;\;(3 \le i \le n-1), & y_{n-1} \oplus v_n &= 0,\\
    v_1 \oplus v_2 \oplus z_2 &= 0, & z_{i-1} \oplus v_i \oplus z_i &= 0 \;\;(3 \le i \le n-1), & z_{n-1} \oplus v_n &= 1,
  \end{aligned}$$
  using $z_{n-1} \oplus \overline{v_n} = 0 \iff z_{n-1} \oplus v_n = 1$.

*(Scope note on ordering and $n = 0$: Strictly speaking, Definition `def:1softxor` depends on the enumeration order of the literals of each XOR-clause; an arbitrary mismatched permutation of $C_1$ and $C_2$ need not be isomorphic to $T_n$ and is not what `thm:2xor`/`cor:hdTs` defines. Our theorem applies to the canonical shared ordering $(v_1, \dots, v_n)$ above. Also, `thm:2xor` quantifies over $n \in \mathbb{N} = \{1, 2, \dots\}$, as forming $C_2$ requires a variable $v_n$ to complement.)*

---

## 2. Main Theorem

**Theorem 1 (Exact semantic space of $T_n$).** *For every $n \in \mathbb{N} = \{1, 2, 3, \dots\}$,*
$$\mathrm{ss}(T_n) = \begin{cases} 2 & \text{if } n = 1,\\ 3 & \text{if } n = 2,\\ 4 & \text{if } n \in \{3, 4, 5\},\\ 5 & \text{if } n \ge 6. \end{cases}$$

**Corollary 1.** *For all $n \ge 6$, $\mathrm{ss}(T_n) = \mathrm{rs}(T_n) = 5$.*

*(Proof of Corollary 1: immediate from Theorem 1 and the uniform upper bound $\mathrm{ss}(T_n) \le \mathrm{rs}(T_n) \le 5$ proved in §7. Note on $n = 5$: we show $\mathrm{ss}(T_5) = 4$, while $\mathrm{rs}(T_5) \in \{4, 5\}$ is left open as it lies outside Question `que:2xor`.)*

---

## 3. Substitution Monotonicity and Reduction to $D_4$

Let $\mathrm{lit}(W) := W \cup \overline{W}$ for any set of variables $W \subseteq \mathrm{Va}$.

**Lemma 1 (Substitution monotonicity).** *Let $F \in \mathrm{USAT}$, let $W \subseteq \mathrm{Va}$ be a set of variables, and let $\sigma : \mathrm{var}(F) \to \mathrm{lit}(W) \cup \{0, 1\}$. Extend $\sigma$ to all variables $w \in \mathrm{Va} \setminus \mathrm{var}(F)$ by $\sigma(w) := 0$, and to complemented literals by $\sigma(\overline{v}) := \overline{\sigma(v)}$ (with $\overline{0} = 1$, $\overline{1} = 0$, $\overline{\overline{u}} = u$). For each clause $C \in \mathrm{Cl}$, write $L_C := \{\sigma(\ell) : \ell \in C\}$ and set (using $\top$ locally to mark a tautological/satisfied clause, distinct from the empty clause-set $\top \in \mathrm{Cls}$)*
$$\sigma(C) := \begin{cases} \top & \text{if } 1 \in L_C \text{ or } \{u, \overline{u}\} \subseteq L_C \text{ for some } u \in W,\\ L_C \cap \mathrm{lit}(W) & \text{otherwise.} \end{cases}$$
*For each $H \in \mathrm{Cls}$, define $\sigma(H) := \{\sigma(C) : C \in H,\; \sigma(C) \neq \top\} \in \mathrm{Cls}$. Then $\sigma(F) \in \mathrm{USAT}$ and $\mathrm{ss}(\sigma(F)) \le \mathrm{ss}(F)$. Moreover, $\sigma(F)$ admits a complete semantic $k$-sequence with $k = \mathrm{ss}(F)$ whose clauses all satisfy $\mathrm{var}(C) \subseteq W$.*

*Proof.* Clearly every $\sigma(C) \neq \top$ is a finite non-tautological clause over $W$, so $\sigma(H) \in \mathrm{Cls}$ and $\mathrm{var}(\sigma(H)) \subseteq W$. Given any total assignment $\alpha : W \to \{0, 1\}$, lift it to $\tilde{\alpha} : \mathrm{Va} \to \{0, 1\}$ by setting $\tilde{\alpha}(v) := \sigma(v)$ when $\sigma(v) \in \{0, 1\}$, and $\tilde{\alpha}(v) := \alpha(\sigma(v))$ otherwise (with $\alpha(\overline{u}) := 1 - \alpha(u)$). For every literal $\ell \in \mathrm{Lit}$, we have $\tilde{\alpha} \models \ell$ iff either $\sigma(\ell) = 1$ or ($\sigma(\ell) \in \mathrm{lit}(W)$ and $\alpha \models \sigma(\ell)$). Hence for every $C \in \mathrm{Cl}$,
$$\tilde{\alpha} \models C \iff \big(\sigma(C) = \top \;\text{ or }\; \alpha \models \sigma(C)\big),$$
since if $\{u, \overline{u}\} \subseteq L_C$ then at least one of $u, \overline{u}$ is satisfied by $\alpha$. Taking the conjunction over $C \in H$ gives $\tilde{\alpha} \models H \iff \alpha \models \sigma(H)$ for every $H \in \mathrm{Cls}$. Consequently, for all $H, H_1, H_2 \in \mathrm{Cls}$ and $C \in F$:
1. $|\sigma(H)| \le |H|$ and $\sigma(\top) = \top$;
2. $H \in \mathrm{USAT} \implies \sigma(H) \in \mathrm{USAT}$ (any $\alpha \models \sigma(H)$ yields $\tilde{\alpha} \models H$);
3. $H_1 \models H_2 \implies \sigma(H_1) \models \sigma(H_2)$ ($\alpha \models \sigma(H_1) \implies \tilde{\alpha} \models H_1 \implies \tilde{\alpha} \models H_2 \implies \alpha \models \sigma(H_2)$);
4. If $H_2 = H_1 \cup \{C\}$, then either $\sigma(C) = \top$, in which case $\sigma(H_2) = \sigma(H_1)$ (a valid inference step $\sigma(H_1) \models \sigma(H_1)$), or $\sigma(H_2) = \sigma(H_1) \cup \{\sigma(C)\}$ with $\sigma(C) \in \sigma(F)$ (an axiom download).

Applying $\sigma$ entrywise to a complete semantic $k$-sequence $(F_1, \dots, F_p)$ for $F$ yields a complete semantic $k$-sequence $(\sigma(F_1), \dots, \sigma(F_p))$ for $\sigma(F)$ supported entirely on $W$. $\square$

### The 12-Variable Tseitin Ladder $D_4$

Let $V := \{v_1, v_2, y_2, z_2, v_3, y_3, z_3, v_4, y_4, z_4, v_5, v_6\}$ ($|V| = 12$). Define $D_4 := B_0 \sqcup B_1 \sqcup B_2 \sqcup B_3$, consisting of $32$ width-$3$ clauses ($8$ per block, $4$ per parity equation via $X_0$):
$$\begin{aligned}
  B_0 &: \quad v_1 \oplus v_2 \oplus y_2 = 0, \qquad v_1 \oplus v_2 \oplus z_2 = 0,\\
  B_1 &: \quad y_2 \oplus v_3 \oplus y_3 = 0, \qquad z_2 \oplus v_3 \oplus z_3 = 0,\\
  B_2 &: \quad y_3 \oplus v_4 \oplus y_4 = 0, \qquad z_3 \oplus v_4 \oplus z_4 = 0,\\
  B_3 &: \quad y_4 \oplus v_5 \oplus v_6 = 0, \qquad z_4 \oplus v_5 \oplus v_6 = 1.
\end{aligned}$$

**Lemma 2 (Reductions from $T_n$).**
1. *For every $n \ge 6$, $\mathrm{ss}(D_4) \le \mathrm{ss}(T_n)$.*
2. *For every $n \ge 3$, $\mathrm{ss}(A_3) \le \mathrm{ss}(T_n)$, where $A_3$ is the set of all $8$ full width-$3$ clauses on $\{v_1, v_2, v_3\}$.*

*Proof.*
1. Define $\sigma_n : \mathrm{var}(T_n) \to \mathrm{lit}(V) \cup \{0, 1\}$ fixing $v_1, \dots, v_5, y_2, y_3, y_4, z_2, z_3, z_4$, and setting
   $$\sigma_n(v_i) = 0 \;\;(6 \le i \le n-1),\qquad \sigma_n(v_n) = v_6,\qquad \sigma_n(y_i) = v_6,\qquad \sigma_n(z_i) = \overline{v_6} \;\;(5 \le i \le n-1).$$
   - The first six parity equations map identically to $B_0 \cup B_1 \cup B_2$.
   - At $i = 5$, $y_4 \oplus v_5 \oplus y_5 = 0$ and $z_4 \oplus v_5 \oplus z_5 = 0$ become $y_4 \oplus v_5 \oplus v_6 = 0$ and $z_4 \oplus v_5 \oplus \overline{v_6} = 0$, i.e., $X_0(y_4 \oplus v_5 \oplus v_6 = 0) \cup X_0(z_4 \oplus v_5 \oplus v_6 = 1) = B_3$. (Note the four clauses of $z_4 \oplus v_5 \oplus \overline{v_6} = 0$ are $\{z_4, v_5, v_6\}, \{z_4, \overline{v_5}, \overline{v_6}\}, \{\overline{z_4}, v_5, \overline{v_6}\}, \{\overline{z_4}, \overline{v_5}, v_6\}$, identical to $X_0(z_4 \oplus v_5 \oplus v_6 = 1)$.)
   - For each $6 \le i \le n-1$ (empty when $n = 6$), the four clauses of $y_{i-1} \oplus v_i \oplus y_i = 0$ are $\{y_{i-1}, v_i, \overline{y_i}\}$, $\{y_{i-1}, \overline{v_i}, y_i\}$, $\{\overline{y_{i-1}}, v_i, y_i\}$, $\{\overline{y_{i-1}}, \overline{v_i}, \overline{y_i}\}$. Under $\sigma_n$, the two containing $\overline{v_i}$ acquire $1$, and the two containing $v_i$ acquire $\{v_6, \overline{v_6}\}$, so all four map to $\top$. The same holds for $z_{i-1} \oplus v_i \oplus z_i = 0$.
   - The final four clauses $\{y_{n-1}, \overline{v_n}\}, \{\overline{y_{n-1}}, v_n\}, \{z_{n-1}, v_n\}, \{\overline{z_{n-1}}, \overline{v_n}\}$ all contain $\{v_6, \overline{v_6}\}$ under $\sigma_n$ and map to $\top$.

   Thus $\sigma_n(T_n) = D_4$, and Lemma 1 gives $\mathrm{ss}(D_4) \le \mathrm{ss}(T_n)$.

2. For $n \ge 3$, map $v_1 \mapsto v_1$, $v_2 \mapsto v_2$, $v_i \mapsto 0$ ($3 \le i \le n-1$), $v_n \mapsto v_3$, and $y_i \mapsto v_3$, $z_i \mapsto \overline{v_3}$ ($2 \le i \le n-1$). The first two equations become $v_1 \oplus v_2 \oplus v_3 = 0$ and $v_1 \oplus v_2 \oplus v_3 = 1$, whose union under $X_0$ is $A_3$; every remaining clause (for $3 \le i \le n-1$ and the final width-$2$ clauses) maps to $\top$ exactly as above. Apply Lemma 1. $\square$

*(Remark: Setting $y_4 \mapsto v_5, z_4 \mapsto \overline{v_5}$ in $T_5$ likewise yields the 9-variable, 24-clause 3-rung ladder $D_3$, which satisfies $\mathrm{ss}(D_3) \le \mathrm{ss}(T_5) = 4$ and serves as our non-vacuity control in §5.)*

### Block-Deleted Solution Spaces and the Left–Right Involution $\tau$

Each of the $12$ variables in $V$ appears in exactly two of the eight equations of $D_4$. Summing all eight equations modulo $2$ gives $0 = 1$, so $D_4 \in \mathrm{USAT}$. For each $b \in \{0, 1, 2, 3\}$, define
$$S_b := \mathrm{Sat}(D_4 \setminus B_b) \subseteq \mathbb{F}_2^{12}.$$
Because $D_4 \in \mathrm{USAT}$, the sets $S_0, S_1, S_2, S_3$ are pairwise disjoint, and $S_b \subseteq \mathrm{Sat}(D)$ whenever $D \in B_j$ with $j \neq b$. For $b = 3$, solving the six equations of $B_0 \cup B_1 \cup B_2$ expresses $(y_2, z_2, y_3, z_3, y_4, z_4)$ uniquely in terms of the free coordinates $(v_1, v_2, v_3, v_4, v_5, v_6) \in \mathbb{F}_2^6$:
$$y_2 = z_2 = v_1 \oplus v_2,\qquad y_3 = z_3 = v_1 \oplus v_2 \oplus v_3,\qquad y_4 = z_4 = v_1 \oplus v_2 \oplus v_3 \oplus v_4.$$
Hence $S_3$ is a $6$-dimensional $\mathbb{F}_2$-linear subspace of $\mathbb{F}_2^{12}$ with $|S_3| = 64$. (Likewise $|S_b| = 64$ for all $b \in \{0, 1, 2, 3\}$.) For any clause-set $H$ over $V$, write $S_b(H) := S_b \cap \mathrm{Sat}(H)$.

Define the signed-variable involution $\tau$ on $\mathrm{lit}(V)$ by
$$v_1 \leftrightarrow v_5,\quad v_2 \leftrightarrow v_6,\quad y_2 \leftrightarrow y_4,\quad z_2 \leftrightarrow \overline{z_4},\quad v_3 \leftrightarrow v_4,\quad y_3 \leftrightarrow y_3,\quad z_3 \leftrightarrow \overline{z_3},$$
extended to negative literals via $\tau(\overline{\ell}) = \overline{\tau(\ell)}$, to clauses and clause-sets elementwise, and to total assignments $\alpha \in \mathbb{F}_2^{12}$ by $(\tau\alpha)(\tau(\ell)) := \alpha(\ell)$ (so $\alpha \models C \iff \tau\alpha \models \tau(C)$). Direct inspection gives $\tau^2 = \mathrm{id}$, and:
- $\tau(B_0) = X_0(\{v_5 \oplus v_6 \oplus y_4 = 0,\; v_5 \oplus v_6 \oplus \overline{z_4} = 0\}) = B_3$,
- $\tau(B_1) = X_0(\{y_4 \oplus v_4 \oplus y_3 = 0,\; \overline{z_4} \oplus v_4 \oplus \overline{z_3} = 0\}) = B_2$.

Since $\tau^2 = \mathrm{id}$, we have $\tau(B_b) = B_{3-b}$ for all $b \in \{0, 1, 2, 3\}$, $\tau(D_4) = D_4$, and $\tau(S_b(H)) = S_{3-b}(\tau(H))$.

---

## 4. $\mathbb{F}_2$-Affine Covering and Entry Rigidity

**Lemma 3 ($\mathbb{F}_2$-affine hyperplane covering).** *Let $A$ be a $d$-dimensional $\mathbb{F}_2$-affine space, and let $U_1, \dots, U_r \subseteq A$ ($r \in \mathbb{N}_0$) be (possibly empty) affine subspaces such that $A \setminus \bigcup_{i=1}^r U_i \neq \emptyset$. Then $|A \setminus \bigcup_{i=1}^r U_i| \ge 2^{d-r}$.*

*Proof.* Choose $p \in A \setminus \bigcup_{i=1}^r U_i$ and translate by $-p$ to identify $A$ with $\mathbb{F}_2^d$ so that $0 \notin U_i$ for every $i$. For each nonempty $U_i$, write $U_i = u_i + W_i$ where $W_i \le \mathbb{F}_2^d$ is a linear subspace and $u_i \notin W_i$. Because $u_i + W_i \neq 0$ in the $\mathbb{F}_2$-vector space $\mathbb{F}_2^d / W_i$, there exists a linear functional $\varphi_i : \mathbb{F}_2^d \to \mathbb{F}_2$ vanishing on $W_i$ with $\varphi_i(u_i) = 1$, whence $U_i \subseteq \{x \in \mathbb{F}_2^d : \varphi_i(x) = 1\}$. Therefore
$$\mathbb{F}_2^d \setminus \bigcup_{i=1}^r U_i \;\supseteq\; \bigcap_{U_i \neq \emptyset} \ker(\varphi_i),$$
which is a linear subspace of $\mathbb{F}_2^d$ of codimension at most $r$, and hence has cardinality at least $2^{d-r}$. $\square$

Let $\mathcal{M}_3 := \{M \in \mathrm{Cls} : \mathrm{var}(M) \subseteq V \text{ and } |M| \le 3\}$ denote the set of all clause-sets of size at most $3$ over $V$ (allowing arbitrary clause widths $0 \dots 12$).

**Theorem 2 (One-step entry rigidity).** *Suppose $M \in \mathcal{M}_3$ satisfies $S_0(M) \neq \emptyset$ and $S_3(M) \neq \emptyset$, and let $D \in B_3$ satisfy $S_3(M \cup \{D\}) = \emptyset$. Then $|M| = 3$, $\bot \notin M$, and $\mathrm{var}(M) \subseteq \{y_4, z_4, v_5, v_6\}$.*

*Proof.* Let $X_D := S_3 \setminus \mathrm{Sat}(D)$ be the set of assignments in $S_3$ falsifying $D$. Every $D \in B_3$ is a width-$3$ clause on either $\{y_4, v_5, v_6\}$ or $\{z_4, v_5, v_6\}$. Since $y_4 = z_4 = v_1 \oplus v_2 \oplus v_3 \oplus v_4$ everywhere on $S_3$, $X_D$ is the solution set on $S_3$ of prescribing exact values in $\mathbb{F}_2^3$ for the three linear forms
$$\lambda_1 := v_1 \oplus v_2 \oplus v_3 \oplus v_4,\qquad \lambda_2 := v_5,\qquad \lambda_3 := v_6.$$
These three forms are $\mathbb{F}_2$-linearly independent in the free coordinates $(v_1, \dots, v_6)$ of $S_3 \cong \mathbb{F}_2^6$, so $|X_D| = 2^{6-3} = 8$.

Write $M = \{C_1, \dots, C_r\}$ with $0 \le r \le 3$. Because $S_3(M) \neq \emptyset$, we have $\bot \notin M$. For each $i \in \{1, \dots, r\}$, the set $X_i := S_3 \setminus \mathrm{Sat}(C_i)$ is the intersection of $S_3$ with the affine subspace of $\mathbb{F}_2^{12}$ falsifying every literal of $C_i$, hence a (possibly empty) affine subspace of $S_3$. The hypothesis $S_3(M \cup \{D\}) = \emptyset$ says precisely that $S_3(M) = S_3 \setminus \bigcup_{i=1}^r X_i \subseteq X_D$. Applying Lemma 3 on $S_3$ ($d = 6$) yields
$$2^{6-r} \le |S_3(M)| \le |X_D| = 8 = 2^3,$$
forcing $r = 3$ and $S_3(M) = X_D$.

Suppose for contradiction that some clause of $M$, say $C_1$, contains a literal $\ell$ whose underlying variable $x$ lies in $V \setminus \{y_4, z_4, v_5, v_6\} = \{v_1, v_2, y_2, z_2, v_3, y_3, z_3, v_4\}$. Restricted to $S_3$, the eight variables in this set realize the six nonzero linear forms
$$v_1,\quad v_2,\quad v_1 \oplus v_2,\quad v_3,\quad v_1 \oplus v_2 \oplus v_3,\quad v_4.$$
Since $\mathrm{span}_{\mathbb{F}_2}(\lambda_1, \lambda_2, \lambda_3) \cap \mathrm{span}_{\mathbb{F}_2}(v_1, v_2, v_3, v_4) = \{0, v_1 \oplus v_2 \oplus v_3 \oplus v_4\}$ contains none of these six forms, $x$ is $\mathbb{F}_2$-linearly independent of $(\lambda_1, \lambda_2, \lambda_3)$ on $S_3$. Let $P := \{a \in S_3 : a \models \ell\}$. Then $P$ is a $5$-dimensional affine subspace of $S_3$, and by linear independence of $(x, \lambda_1, \lambda_2, \lambda_3)$,
$$|X_D \cap P| = 2^{6-4} = 4.$$
On the other hand, since $\ell \in C_1$, every assignment in $P$ satisfies $C_1$, so $X_1 \cap P = \emptyset$, and therefore
$$P \setminus \big((X_2 \cap P) \cup (X_3 \cap P)\big) = \Big(S_3 \setminus \bigcup_{i=1}^3 X_i\Big) \cap P = S_3(M) \cap P = X_D \cap P.$$
Each $X_j \cap P$ ($j = 2, 3$) is a (possibly empty) affine subspace of $P$, and $X_D \cap P \neq \emptyset$. Applying Lemma 3 on $P$ ($d = 5, r = 2$) gives $|X_D \cap P| \ge 2^{5-2} = 8$, contradicting $|X_D \cap P| = 4$. Thus $\mathrm{var}(M) \subseteq \{y_4, z_4, v_5, v_6\}$. $\square$

---

## 5. Prime-Implicate Closure and Safety of $\mathcal{R}_L$

### Prime Implicates and Blake–Quine Consensus

For any $H \in \mathrm{Cls}$, a *prime implicate* of $H$ is an inclusion-minimal clause $C \in \mathrm{Cl}$ such that $H \models C$; let $\mathrm{PI}(H)$ denote the set of all prime implicates of $H$. Every $C \in \mathrm{PI}(H)$ satisfies $\mathrm{var}(C) \subseteq \mathrm{var}(H)$ (dropping any literal on a variable outside $\mathrm{var}(H)$ preserves entailment from $H$), and every implicate $C' \in \mathrm{Cl}$ of $H$ is subsumed ($p \subseteq C'$) by at least one $p \in \mathrm{PI}(H)$ (as $C'$ is finite).

**Proposition 1 (Blake 1937; Quine 1955).** *For any $H \in \mathrm{Cls}$, start with $U := H$, delete subsumed clauses, and repeatedly choose two clauses $C, D \in U$ with a unique complementary variable ($C \cap \overline{D} = \{x\}$), form their resolvent $R = (C \setminus \{x\}) \cup (D \setminus \{\overline{x}\})$, and—if no clause in $U$ subsumes $R$—add $R$ to $U$ and remove all clauses in $U$ properly subsumed by $R$. This terminates with $U = \mathrm{PI}(H)$.*

*Proof.* Every clause inserted lies in $\mathrm{Cl}$ over the finite set $\mathrm{var}(H)$, and the set of clauses over $\mathrm{var}(H)$ subsumed by at least one element of $U$ strictly increases on each insertion, so the procedure terminates. Soundness of resolution ensures $H \models C$ for all $C \in U$, and $U$ is subsumption-free. It remains to show every implicate $C \in \mathrm{Cl}$ of $H$ over $\mathrm{var}(H)$ is subsumed by some clause in $U$ (which then implies every $p \in \mathrm{PI}(H)$ lies in $U$ and no non-minimal clause lies in $U$). Suppose for contradiction some implicate of $H$ over $\mathrm{var}(H)$ is not subsumed by $U$, and choose one, $C^*$, of maximal cardinality $|C^*|$. If $\mathrm{var}(C^*) = \mathrm{var}(H)$, the unique assignment to $\mathrm{var}(H)$ falsifying $C^*$ must falsify $H$ (since $H \models C^*$), hence must falsify some $D \in H$; since $U \equiv H$ and $H$ is subsumed by $U$, some $E \in U$ satisfies $E \subseteq D \subseteq C^*$, contradiction. Thus some $x \in \mathrm{var}(H) \setminus \mathrm{var}(C^*)$ exists. By maximality of $|C^*|$, there exist $E_1, E_2 \in U$ with $E_1 \subseteq C^* \cup \{x\}$ and $E_2 \subseteq C^* \cup \{\overline{x}\}$. Since neither subsumes $C^*$, we have $x \in E_1$, $\overline{x} \in E_2$, and $(E_1 \setminus \{x\}) \cup (E_2 \setminus \{\overline{x}\}) \subseteq C^* \in \mathrm{Cl}$. Hence $E_1 \cap \overline{E_2} = \{x\}$, and by termination some $E_3 \in U$ subsumes their resolvent $(E_1 \setminus \{x\}) \cup (E_2 \setminus \{\overline{x}\}) \subseteq C^*$, contradiction. $\square$

### Definition of $\mathrm{Entry}_L$ and $\mathcal{R}_L$

Let $\mathcal{T}_L$ be the set of all pairs $(M, D)$ such that:
- $M$ is a $3$-element subset of the $3^4 - 1 = 80$ nonempty clauses in $\mathrm{Cl}$ over $\{y_4, z_4, v_5, v_6\}$,
- $S_0(M) \neq \emptyset$ and $S_3(M) \neq \emptyset$, and
- $D \in B_3$ satisfies $S_3(M \cup \{D\}) = \emptyset$.

For every $(M, D) \in \mathcal{T}_L$, because $D \in B_3$ implies $S_0 \subseteq \mathrm{Sat}(D)$, we have $S_0(M \cup \{D\}) = S_0(M) \neq \emptyset$; hence $M \cup \{D\}$ is satisfiable and therefore **$\bot \notin \mathrm{PI}(M \cup \{D\})$** (every clause in $\mathrm{PI}(M \cup \{D\})$ is nonempty).

Define the seed set $\mathrm{Entry}_L \subseteq \mathcal{M}_3$ by
$$\mathrm{Entry}_L := \big\{\tilde{M}' \subseteq \mathrm{PI}(M \cup \{D\}) : (M, D) \in \mathcal{T}_L,\; 1 \le |\tilde{M}'| \le 3,\; S_3(\tilde{M}') = \emptyset\big\}.$$
Define $\mathcal{R}_L \subseteq \mathcal{M}_3$ to be the smallest subset of $\mathcal{M}_3$ containing $\mathrm{Entry}_L$ such that for every $M \in \mathcal{R}_L$ and every $D \in D_4$,
$$\forall\, \tilde{M}' \subseteq \mathrm{PI}(M \cup \{D\}),\quad \big(1 \le |\tilde{M}'| \le 3 \;\wedge\; S_3(\tilde{M}') = \emptyset\big) \implies \tilde{M}' \in \mathcal{R}_L.$$
Since $\mathcal{M}_3$ is finite, $\mathcal{R}_L$ is finite and is generated by breadth-first search starting from $L_0 := \mathrm{Entry}_L$, taking $L_{d+1}$ to be all newly discovered $\tilde{M}'$ at step $d$, and stopping at the first $d_{\max}$ with $L_{d_{\max}} = \emptyset$.

### Symmetry-Reduced Computation via $\mathrm{Aut}_+(D_4)$

Let $H_4 \in \mathbb{F}_2^{8 \times 12}$ be the homogeneous parity-check matrix of the eight equations of $D_4$. Since the underlying $8$-vertex, $12$-edge $3$-regular multigraph is connected, $\mathrm{rank}(H_4) = 7$ and $|\ker(H_4)| = 2^{12-7} = 32$ (the cycle space). For any $w \in \ker(H_4)$, flipping the sign of every variable with $w_v = 1$ preserves the parity of every equation of $D_4$, hence fixes each $B_b$ ($b = 0, 1, 2, 3$) setwise. Consider the three additional signed-variable involutions:
- $s_{12}$: swaps $v_1 \leftrightarrow v_2$ (fixing all other variables);
- $s_{56}$: swaps $v_5 \leftrightarrow v_6$ (fixing all other variables);
- $s_{yz}$: swaps $y_i \leftrightarrow z_i$ for $i \in \{2, 3, 4\}$ **and** flips $v_5 \leftrightarrow \overline{v_5}$ (restoring the $(0, 1)$ right-hand sides of $B_3$ without affecting $B_0, B_1, B_2$).

Let $G \le \mathrm{Aut}(\mathrm{lit}(V))$ be the set of the $8 \times 32 = 256$ signed-variable bijections obtained by composing any element of $\langle s_{12}, s_{56}, s_{yz} \rangle$ (size $8$) with any flip in $\ker(H_4)$ (size $32$). Checking directly that all $256$ elements are pairwise distinct, fix each block $B_0, B_1, B_2, B_3$ setwise, and are closed under right-multiplication by the generating set $S_{\mathrm{gen}} := \{s_{12}, s_{56}, s_{yz}\} \cup \ker(H_4)$ (which implies closure under arbitrary products of elements of $G$ by induction on word length in $S_{\mathrm{gen}}$, and hence that $G$ is a subgroup of the finite signed-permutation group of $\mathrm{lit}(V)$) establishes that $G$ is an order-$256$ group of block-preserving automorphisms of $D_4$.

Because every $g \in G$ fixes each $B_b$ setwise, it preserves $D_4$, $S_0$, $S_3$, $\{y_4, z_4, v_5, v_6\}$, entailment, and $\mathrm{PI}(\cdot)$. Hence $G$ preserves $\mathcal{T}_L$ and $\mathrm{Entry}_L$, and for every $M \in \mathcal{M}_3$, $D \in D_4$, and $g \in G$:
$$|S_0(g(M) \cup \{D\})| = |S_0(M \cup \{g^{-1}(D)\})|, \qquad \mathrm{PI}(g(M) \cup \{D\}) = g\big(\mathrm{PI}(M \cup \{g^{-1}(D)\})\big).$$
Since $D \mapsto g^{-1}(D)$ is a bijection on $D_4$, running the BFS by expanding one canonical representative per $G$-orbit against all $32$ axioms of $D_4$ and inserting the complete $G$-orbit of each newly discovered state into the visited set computes the **exact** set $\mathcal{R}_L$, its exact cardinality $\sum_{[M]} |G \cdot M|$, its exact depth, and the exact minimum $\min_{(M, D) \in \mathcal{R}_L \times D_4} |S_0(M \cup \{D\})|$.

**Theorem 3 (Exact closure and $S_0$-safety of $\mathcal{R}_L$).** *The set $\mathcal{R}_L$ satisfies:*
1. *$|\mathcal{T}_L| = 1{,}456$ and $|\mathrm{Entry}_L| = 55$ (comprising $9$ orbits under $G$), with $\bot \notin \mathrm{PI}(M \cup \{D\})$ for every $(M, D) \in \mathcal{T}_L$;*
2. *The BFS terminates after $d_{\max} = 17$ layers with exactly $|\mathcal{R}_L| = 554{,}924$ clause-sets (comprising $7{,}555$ orbits under $G$, giving $17{,}757{,}568 = 554{,}924 \times 32$ pairs $(M, D) \in \mathcal{R}_L \times D_4$);*
3. *For every $M \in \mathcal{R}_L$ and every $D \in D_4$, $|S_0(M \cup \{D\})| \ge 14 > 0$. In particular, $M \cup \{D\}$ is satisfiable and $\bot \notin \mathrm{PI}(M \cup \{D\})$.*

*Proof (computer-assisted).* Verified in two independent implementations (exact run commands and scope in §8):
- The standalone, pure-integer, zero-float Python verifier [verify.py](verify.py) implements Proposition 1 directly on 24-bit integer-packed clauses `(pos << 12) | neg`, checks all structural properties of $D_4$, verifies $|G| = 256$ (distinctness, block preservation, and group closure under $S_{\mathrm{gen}}$) and $\tau$, enumerates all $\binom{80}{3}$ triples for $\mathcal{T}_L$ (confirming $|\mathcal{T}_L| = 1{,}456$, $|\mathrm{Entry}_L| = 55$, and $\bot \notin \mathrm{PI}(M \cup \{D\})$), and executes the complete $G$-canonicalized BFS, obtaining $|\mathrm{Entry}_L / G| = 9$, $|\mathcal{R}_L / G| = 7{,}555$, $\sum_{[M]} |G \cdot M| = 554{,}924$, depth $17$, and $\min |S_0(M \cup \{D\})| = 14$.
- An independent auxiliary C++20 verification run executes the **unreduced, symmetry-free** BFS directly for both $\mathcal{R}_L$ and the mirrored closure $\mathcal{R}_R$ (seeded on $\{v_1, v_2, y_2, z_2\}$ with $S_0 = \emptyset$), confirming $|\mathrm{Entry}_L| = |\mathrm{Entry}_R| = 55$, $|\mathcal{R}_L| = |\mathcal{R}_R| = 554{,}924$, $\tau(\mathcal{R}_L) = \mathcal{R}_R$, depth $17$, $17{,}757{,}568$ transitions each, and $\min |S_0(M \cup \{D\})| = \min |S_3(M' \cup \{D\})| = 14$. As descriptive diagnostics not used in Lemma 4 or Theorem 1, that auxiliary C++20 run—as well as [verify.py](verify.py) (`max_w=10 max_pi=13`) and the independent audit wrapper over all $243{,}216$ calls recorded in [AUDIT.md](AUDIT.md)—also confirms maximum clause width $10$ across all prime implicates of $\mathrm{Entry}_L$ and $\mathcal{R}_L$ (hence across all stored clauses of $\mathcal{R}_L$) and maximum $|\mathrm{PI}(M \cup \{D\})| = 13$. (It also verifies non-vacuity on $D_3$, where the identical closure from $|\mathrm{Entry}_L(D_3)| = 55$ breaches $S_0 = \emptyset$ on the $12$-th axiom expansion, i.e., from a state at $0$-indexed BFS depth $11$ from $\mathrm{Entry}_L(D_3)$.) $\square$

---

## 6. Inductive Invariant and Proof of $\mathrm{ss}(D_4) \ge 5$

Define the upward-entailment closures inside $\mathcal{M}_3$:
$$\widetilde{\mathcal{R}}_L := \big\{M' \in \mathcal{M}_3 : S_3(M') = \emptyset \text{ and } \exists\, M \in \mathcal{R}_L,\; M \models M'\big\}, \qquad \widetilde{\mathcal{R}}_R := \tau(\widetilde{\mathcal{R}}_L),$$
and define the invariant set $\mathcal{I} \subseteq \mathcal{M}_3$ by
$$\mathcal{I} := \mathcal{I}_0 \cup \widetilde{\mathcal{R}}_L \cup \widetilde{\mathcal{R}}_R, \qquad \text{where } \mathcal{I}_0 := \big\{M \in \mathcal{M}_3 : S_0(M) \neq \emptyset \;\wedge\; S_3(M) \neq \emptyset\big\}.$$

**Lemma 4 (Macro-step invariance of $\mathcal{I}$).** *For every $M' \in \mathcal{I}$ and every $D \in D_4$:*
1. *$M' \cup \{D\}$ is satisfiable; and*
2. *For every $M'' \in \mathcal{M}_3$ with $M' \cup \{D\} \models M''$, we have $M'' \in \mathcal{I}$.*

*Proof.* We analyze the three components of $\mathcal{I}$.

- **Case 1: $M' \in \mathcal{I}_0$.**
  - *Subcase 1a: $D \in B_1 \cup B_2$.* Then $S_0, S_3 \subseteq \mathrm{Sat}(D)$, so $S_0(M' \cup \{D\}) = S_0(M') \neq \emptyset$ and $S_3(M' \cup \{D\}) = S_3(M') \neq \emptyset$. Thus $M' \cup \{D\}$ is satisfiable, and $M' \cup \{D\} \models M''$ gives $S_0(M'') \neq \emptyset$ and $S_3(M'') \neq \emptyset$, so $M'' \in \mathcal{I}_0$.
  - *Subcase 1b: $D \in B_3$.* Then $S_0 \subseteq \mathrm{Sat}(D)$, so $S_0(M' \cup \{D\}) = S_0(M') \neq \emptyset$; thus $M' \cup \{D\}$ is satisfiable and $S_0(M'') \neq \emptyset$. If $S_3(M'') \neq \emptyset$, then $M'' \in \mathcal{I}_0$. Suppose instead $S_3(M'') = \emptyset$. Then $S_3(M' \cup \{D\}) \subseteq S_3(M'') = \emptyset$, so Theorem 2 yields $|M'| = 3$, $\bot \notin M'$, and $\mathrm{var}(M') \subseteq \{y_4, z_4, v_5, v_6\}$, i.e., $(M', D) \in \mathcal{T}_L$. Moreover, $M'' \neq \emptyset$ because $S_3(\emptyset) = S_3 \neq \emptyset$. For each clause $C'' \in M''$, we have $C'' \in \mathrm{Cl}$ and $M' \cup \{D\} \models C''$, so choose a prime implicate $p_{C''} \in \mathrm{PI}(M' \cup \{D\})$ with $p_{C''} \subseteq C''$, and set $\tilde{M}'' := \{p_{C''} : C'' \in M''\}$. Then $\tilde{M}'' \subseteq \mathrm{PI}(M' \cup \{D\})$, $1 \le |\tilde{M}''| \le |M''| \le 3$, $\tilde{M}'' \models M''$, and hence $S_3(\tilde{M}'') \subseteq S_3(M'') = \emptyset$. By definition, $\tilde{M}'' \in \mathrm{Entry}_L \subseteq \mathcal{R}_L$, so $M'' \in \widetilde{\mathcal{R}}_L$.
  - *Subcase 1c: $D \in B_0$.* Since $\tau$ swaps $S_0 \leftrightarrow S_3$ and sends $B_0$ to $B_3$, we have $\tau(M') \in \mathcal{I}_0$, $\tau(D) \in B_3$, $\tau(M'') \in \mathcal{M}_3$, and $\tau(M') \cup \{\tau(D)\} \models \tau(M'')$. By Subcase 1b, $\tau(M') \cup \{\tau(D)\}$ is satisfiable and $\tau(M'') \in \mathcal{I}_0 \cup \widetilde{\mathcal{R}}_L$. Applying $\tau$ (using $\tau^2 = \mathrm{id}$ and $\tau(\mathcal{I}_0) = \mathcal{I}_0$) shows $M' \cup \{D\}$ is satisfiable and $M'' \in \mathcal{I}_0 \cup \widetilde{\mathcal{R}}_R$.

- **Case 2: $M' \in \widetilde{\mathcal{R}}_L$.**
  Choose $M \in \mathcal{R}_L$ with $M \models M'$. Then $M \cup \{D\} \models M' \cup \{D\}$. By Theorem 3(3), $S_0(M \cup \{D\}) \neq \emptyset$, whence $S_0(M' \cup \{D\}) \neq \emptyset$; thus $M' \cup \{D\}$ is satisfiable and $S_0(M'') \neq \emptyset$. If $S_3(M'') \neq \emptyset$, then $M'' \in \mathcal{I}_0$. Suppose instead $S_3(M'') = \emptyset$ (so $M'' \neq \emptyset$). By transitivity, $M \cup \{D\} \models M' \cup \{D\} \models M''$. For each $C'' \in M''$, pick $p_{C''} \in \mathrm{PI}(M \cup \{D\})$ with $p_{C''} \subseteq C''$, and set $\tilde{M}'' := \{p_{C''} : C'' \in M''\}$. Then $\tilde{M}'' \subseteq \mathrm{PI}(M \cup \{D\})$, $1 \le |\tilde{M}''| \le |M''| \le 3$, $\tilde{M}'' \models M''$, and $S_3(\tilde{M}'') \subseteq S_3(M'') = \emptyset$. By the closure definition of $\mathcal{R}_L$, $\tilde{M}'' \in \mathcal{R}_L$, so $M'' \in \widetilde{\mathcal{R}}_L$.

- **Case 3: $M' \in \widetilde{\mathcal{R}}_R$.**
  Then $\tau(M') \in \widetilde{\mathcal{R}}_L$ and $\tau(D) \in D_4$, with $\tau(M') \cup \{\tau(D)\} \models \tau(M'')$. Applying Case 2 and then applying $\tau$ back shows $M' \cup \{D\}$ is satisfiable and $M'' \in \mathcal{I}_0 \cup \widetilde{\mathcal{R}}_R$. $\square$

**Proposition 2.** *$\mathrm{ss}(D_4) \ge 5$, and consequently $\mathrm{ss}(T_n) \ge 5$ for all $n \ge 6$.*

*Proof.* Suppose for contradiction that $(F_1, \dots, F_p)$ is a complete semantic $4$-sequence for $D_4$. Applying Lemma 1 with $\sigma|_{V} = \mathrm{id}_V$ (mapping any auxiliary variable outside $V$ to $0$), we may assume $\mathrm{var}(F_i) \subseteq V$ for every $i \in \{1, \dots, p\}$. (Note this also follows from Lemma `lem:standsemseq`(1).)

Call a transition $F_{i-1} \to F_i$ ($2 \le i \le p$) a *strict download* if $F_i = F_{i-1} \cup \{D\}$ for some $D \in D_4 \setminus F_{i-1}$. Every other transition is either an inference $F_{i-1} \models F_i$ or a redundant download $F_i = F_{i-1} \cup \{D\}$ with $D \in F_{i-1}$, which satisfies $F_i = F_{i-1}$ and hence $F_{i-1} \models F_i$. Notice that whenever $F_{i-1} \to F_i$ is a strict download, $|F_{i-1}| = |F_i| - 1 \le 4 - 1 = 3$, so $F_{i-1} \in \mathcal{M}_3$.

Let $2 \le a_1 < a_2 < \dots < a_s \le p$ ($s \ge 0$) be the indices of all strict downloads, and set $a_0 := 1$ and $a_{s+1} := p + 1$. Thus for every $m \in \{0, 1, \dots, s\}$, the block $[a_m, b_m]$ with $b_m := a_{m+1} - 1 \ge a_m$ consists solely of entailments $F_{a_m} \models F_{a_m + 1} \models \dots \models F_{b_m}$ (allowing arbitrary intermediate runs of size-$4$ states $4 \to 4 \to \dots \to 3$, as well as trivial runs $b_m = a_m$). By transitivity of $\models$, $F_{a_m} \models F_i$ for all $i \in [a_m, b_m]$.

We prove by induction on $m \in \{0, 1, \dots, s\}$ that $F_{a_m}$ is satisfiable and, if $m < s$, that $F_{b_m} \in \mathcal{I}$:
- *Base case ($m = 0$):* $F_{a_0} = F_1 = \top$ is satisfiable. Since $\top \models F_{b_0}$ and $F_{b_0}$ consists of non-tautological clauses, $F_{b_0} = \top \in \mathcal{I}_0 \subseteq \mathcal{I}$.
- *Inductive step ($1 \le m \le s$):* By the inductive hypothesis, $F_{a_m - 1} = F_{b_{m-1}} \in \mathcal{I}$, and $F_{a_m} = F_{a_m - 1} \cup \{D\}$ for some $D \in D_4$. By Lemma 4(1), $F_{a_m}$ is satisfiable. If $m < s$, then $F_{b_m} \to F_{a_{m+1}}$ is a strict download, so $|F_{b_m}| \le 3$, i.e., $F_{b_m} \in \mathcal{M}_3$; since $F_{a_m - 1} \cup \{D\} = F_{a_m} \models F_{b_m}$, Lemma 4(2) gives $F_{b_m} \in \mathcal{I}$.

Taking $m = s$, $F_{a_s}$ is satisfiable and $F_{a_s} \models F_{b_s} = F_p$, so $F_p$ is satisfiable, contradicting $F_p \in \mathrm{USAT}$. Hence $\mathrm{ss}(D_4) \ge 5$, and Lemma 2(1) yields $\mathrm{ss}(T_n) \ge 5$ for all $n \ge 6$. $\square$

---

## 7. Proof of Theorem 1: Remaining Lower Bounds and Matching Upper Bounds

First recall that for every $k \in \mathbb{N}_0$, the full clause-set $A_k$ of all $2^k$ width-$k$ clauses on $\{v_1, \dots, v_k\}$ satisfies $\mathrm{ss}(A_k) \ge k + 1$ (Corollary `cor:semspacegek`, `arXiv:1310.7627v2` L2173; directly via Lemma 3, any satisfiable $M$ with $|M| \le k - 1$ has $|\mathrm{Sat}(M)| \ge 2^{k-(k-1)} = 2 > 1 = |\mathbb{F}_2^k \setminus \mathrm{Sat}(D)|$ for every $D \in A_k$, so no strict download into a size-$k$ state can ever be unsatisfiable).

1. **$n = 1$ ($\mathrm{ss}(T_1) = 2$):** $T_1 = \{\{\overline{v_1}\}, \{v_1\}\} = A_1 \in \mathrm{USAT}$, so $\mathrm{ss}(T_1) \ge 2$. Conversely, $\top \to \{\{\overline{v_1}\}\} \to \{\{\overline{v_1}\}, \{v_1\}\}$ is a complete semantic $2$-sequence.

2. **$n = 2$ ($\mathrm{ss}(T_2) = 3$):** $T_2 = A_2 \in \mathrm{USAT}$, so $\mathrm{ss}(T_2) \ge 3$. Conversely,
   $$\top \to \{\{v_1, v_2\}\} \to \{\{v_1, v_2\}, \{v_1, \overline{v_2}\}\} \to \{\{v_1\}\} \to \{\{v_1\}, \{\overline{v_1}, v_2\}\} \to \{\{v_1\}, \{\overline{v_1}, v_2\}, \{\overline{v_1}, \overline{v_2}\}\}$$
   is a complete semantic $3$-sequence (the third transition is an inference; the rest are axiom downloads; the final set is unsatisfiable).

3. **Uniform upper bound $\mathrm{ss}(T_n) \le \mathrm{rs}(T_n) \le 5$ for all $n \ge 3$ (and $\mathrm{ss}(T_3) \le 4$):**
   For any $n \ge 3$, construct a resolution sequence starting from $F_1 = \top$ in three phases. Below, $\mathrm{dl}(C)$ adds axiom $C \in T_n$, $\mathrm{res}(A, B \to R;\; \mathrm{drop}\; S)$ replaces the current memory $M$ (containing $A, B$ with resolvent $R$) by $(M \cup \{R\}) \setminus S$ (a valid inference $M \models M'$ under both `def:spaceres` and `def:spaceresprop`), and bracketed integers give the resulting clause count $|M'|$.

   - *Phase 1 ($14$ steps, peak $4$): derive $E_2 := \{\{\overline{y_2}, z_2\}, \{y_2, \overline{z_2}\}\}$.*
     1. $\mathrm{dl}(\{v_1, v_2, \overline{y_2}\})$ `[1]`, 2. $\mathrm{dl}(\{\overline{v_1}, v_2, z_2\})$ `[2]`, 3. $\mathrm{res} \to \{v_2, \overline{y_2}, z_2\}$ (drop both) `[1]`;
     4. $\mathrm{dl}(\{\overline{v_1}, \overline{v_2}, \overline{y_2}\})$ `[2]`, 5. $\mathrm{dl}(\{v_1, \overline{v_2}, z_2\})$ `[3]`, 6. $\mathrm{res} \to \{\overline{v_2}, \overline{y_2}, z_2\}$ (drop both) `[2]`;
     7. $\mathrm{res}(\{v_2, \overline{y_2}, z_2\}, \{\overline{v_2}, \overline{y_2}, z_2\} \to \{\overline{y_2}, z_2\}$; drop both) `[1]`;
     8. $\mathrm{dl}(\{v_1, v_2, \overline{z_2}\})$ `[2]`, 9. $\mathrm{dl}(\{\overline{v_1}, v_2, y_2\})$ `[3]`, 10. $\mathrm{res} \to \{v_2, y_2, \overline{z_2}\}$ (drop both) `[2]`;
     11. $\mathrm{dl}(\{\overline{v_1}, \overline{v_2}, \overline{z_2}\})$ `[3]`, 12. $\mathrm{dl}(\{v_1, \overline{v_2}, y_2\})$ `[4]`, 13. $\mathrm{res} \to \{\overline{v_2}, y_2, \overline{z_2}\}$ (drop both) `[3]`;
     14. $\mathrm{res}(\{v_2, y_2, \overline{z_2}\}, \{\overline{v_2}, y_2, \overline{z_2}\} \to \{y_2, \overline{z_2}\}$; drop both) `[2]`.

   - *Phase 2 ($18$ steps per $i \in \{3, \dots, n-1\}$, peak $5$; empty for $n = 3$): advance $E_{i-1}$ to $E_i$.*
     Abbreviate $y = y_{i-1}$, $z = z_{i-1}$, $v = v_i$, $y' = y_i$, $z' = z_i$; starting memory is $\{\{\overline{y}, z\}, \{y, \overline{z}\}\}$ `[2]`.
     1. $\mathrm{dl}(\{\overline{y}, \overline{v}, \overline{y'}\})$ `[3]`;
     2. $\mathrm{res}(\{\overline{y}, \overline{v}, \overline{y'}\}, \{y, \overline{z}\} \to \{\overline{v}, \overline{y'}, \overline{z}\}$; drop $\{\overline{y}, \overline{v}, \overline{y'}\})$ `[3]`;
     3. $\mathrm{dl}(\{z, \overline{v}, z'\})$ `[4]`;
     4. $\mathrm{res}(\{\overline{v}, \overline{y'}, \overline{z}\}, \{z, \overline{v}, z'\} \to \{\overline{v}, \overline{y'}, z'\}$; drop both) `[3]`;
     5. $\mathrm{dl}(\{y, v, \overline{y'}\})$ `[4]`;
     6. $\mathrm{res}(\{y, v, \overline{y'}\}, \{\overline{y}, z\} \to \{v, \overline{y'}, z\}$; drop $\{y, v, \overline{y'}\})$ `[4]`;
     7. $\mathrm{dl}(\{\overline{z}, v, z'\})$ `[5]`;
     8. $\mathrm{res}(\{v, \overline{y'}, z\}, \{\overline{z}, v, z'\} \to \{v, \overline{y'}, z'\}$; drop both) `[4]`;
     9. $\mathrm{res}(\{\overline{v}, \overline{y'}, z'\}, \{v, \overline{y'}, z'\} \to \{\overline{y'}, z'\}$; drop both) `[3]`;
     10. $\mathrm{dl}(\{\overline{y}, v, y'\})$ `[4]`;
     11. $\mathrm{res}(\{\overline{y}, v, y'\}, \{y, \overline{z}\} \to \{v, y', \overline{z}\}$; drop both) `[3]`;
     12. $\mathrm{dl}(\{z, v, \overline{z'}\})$ `[4]`;
     13. $\mathrm{res}(\{v, y', \overline{z}\}, \{z, v, \overline{z'}\} \to \{v, y', \overline{z'}\}$; drop both) `[3]`;
     14. $\mathrm{dl}(\{y, \overline{v}, y'\})$ `[4]`;
     15. $\mathrm{res}(\{y, \overline{v}, y'\}, \{\overline{y}, z\} \to \{\overline{v}, y', z\}$; drop both) `[3]`;
     16. $\mathrm{dl}(\{\overline{z}, \overline{v}, \overline{z'}\})$ `[4]`;
     17. $\mathrm{res}(\{\overline{v}, y', z\}, \{\overline{z}, \overline{v}, \overline{z'}\} \to \{\overline{v}, y', \overline{z'}\}$; drop both) `[3]`;
     18. $\mathrm{res}(\{v, y', \overline{z'}\}, \{\overline{v}, y', \overline{z'}\} \to \{y', \overline{z'}\}$; drop both) `[2]`.

     Memory is now $\{\{\overline{y'}, z'\}, \{y', \overline{z'}\}\} = E_i$. Every downloaded clause has $1$ or $3$ negated literals, hence belongs to $X_0(y \oplus v \oplus y' = 0) \cup X_0(z \oplus v \oplus z' = 0) \subseteq T_n$.

   - *Phase 3 ($10$ steps, peak $4$): refute from $E_{n-1}$.*
     Abbreviate $y = y_{n-1}$, $z = z_{n-1}$, $v = v_n$; starting memory is $\{\{\overline{y}, z\}, \{y, \overline{z}\}\}$ `[2]`.
     1. $\mathrm{dl}(\{y, \overline{v}\})$ `[3]`;
     2. $\mathrm{res}(\{y, \overline{v}\}, \{\overline{y}, z\} \to \{z, \overline{v}\}$; drop $\{y, \overline{v}\})$ `[3]`;
     3. $\mathrm{dl}(\{\overline{z}, \overline{v}\})$ `[4]`;
     4. $\mathrm{res}(\{z, \overline{v}\}, \{\overline{z}, \overline{v}\} \to \{\overline{v}\}$; drop both) `[3]`;
     5. $\mathrm{dl}(\{\overline{y}, v\})$ `[4]`;
     6. $\mathrm{res}(\{\overline{y}, v\}, \{\overline{v}\} \to \{\overline{y}\}$; drop $\{\overline{y}, v\})$ `[4]`;
     7. $\mathrm{res}(\{\overline{y}\}, \{y, \overline{z}\} \to \{\overline{z}\}$; drop both) `[3]`;
     8. $\mathrm{dl}(\{z, v\})$ `[4]`;
     9. $\mathrm{res}(\{\overline{z}\}, \{z, v\} \to \{v\}$; drop both) `[3]`;
     10. $\mathrm{res}(\{\overline{v}\}, \{v\} \to \bot$; drop both) `[2]`.

     All four downloaded clauses belong to $X_0(y \oplus v = 0) \cup X_0(z \oplus v = 1) \subseteq T_n$, and the final state contains $\bot$.

   In total this uses $14 + 18(n - 3) + 10 = 18n - 30$ transitions ($p = 18n - 29$ states including $F_1 = \top$). For $n = 3$, Phase 2 is omitted and the peak space is $4$, giving $\mathrm{ss}(T_3) \le \mathrm{rs}(T_3) \le 4$. For all $n \ge 4$, the peak space is $5$, giving $\mathrm{ss}(T_n) \le \mathrm{rs}(T_n) \le 5$.

4. **$n \in \{3, 4, 5\}$ ($\mathrm{ss}(T_n) = 4$):**
   For each $n \in \{3, 4, 5\}$, Lemma 2(2) and $\mathrm{ss}(A_3) \ge 4$ give $\mathrm{ss}(T_n) \ge 4$ (with no reliance on unproved conjectures). Matching upper bounds:
   - $n = 3$: $\mathrm{ss}(T_3) \le 4$ by the $24$-step sequence above (also machine-checked in [verify.py](verify.py)).
   - $n = 4$: $\mathrm{ss}(T_4) \le \mathrm{rs}(T_4) \le 4$ via an explicit $89$-step resolution $4$-sequence embedded and checked line-by-line in [verify.py](verify.py).
   - $n = 5$: $\mathrm{ss}(T_5) \le 4$ via an explicit $36$-macro-step semantic $4$-sequence embedded and checked in [verify.py](verify.py) over all $2^{11} = 2{,}048$ truth assignments (each macro-step downloads one axiom of $T_5$ to a set of size $\le 4$ and performs one semantic inference to a non-tautological clause-set of size $\le 3$—or $\{\bot\}$ at step $36$—passing through $\top \leadsto \{\{\overline{y_3}, z_3\}\} \leadsto \{\{\overline{y_3}\}, \{z_3\}\} \leadsto \{\{y_2, z_2\}, \{\overline{y_2}, \overline{z_2}\}\} \leadsto \{\bot\}$).

   Thus $\mathrm{ss}(T_3) = \mathrm{ss}(T_4) = \mathrm{ss}(T_5) = 4$.

5. **$n \ge 6$ ($\mathrm{ss}(T_n) = 5$):**
   Combining $\mathrm{ss}(T_n) \ge 5$ (Proposition 2) with $\mathrm{ss}(T_n) \le \mathrm{rs}(T_n) \le 5$ (Item 3 above) yields $\mathrm{ss}(T_n) = \mathrm{rs}(T_n) = 5$ for every $n \ge 6$.

This completes the proof of Theorem 1 and Corollary 1. $\square$

---

## 8. Computational Verification Summary

1. **Primary standalone verifier:** [verify.py](verify.py) (SHA-256 `4277ec9e0dc0d202959daf886f38be8414fff643a1b5dbbb10cab019b1834872`) is a self-contained, pure-integer, zero-float Python script (imports restricted to `ast`, `signal`, and `sys`, running an AST self-audit rejecting floating-point/complex literals, true division, and disallowed imports/names, and using a deterministic pure-integer linear congruential generator for prime-implicate checks). Running with no flags:
   ```sh
   .venv/bin/python -u -B -W error targets/beyersdorff-1310.7627-2xor/verify.py
   ```
   exits with code `0` and prints:
   ```text
   AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=13483
   SUITE1_BASE_AND_RS5=PASS whd=1,2,3,3,3 ss_exact=2,3,4,4,4 rs5_n=3,4,5,10,20 t5_steps=36
   SUITE2_SUBS=PASS T2_A2=OK T3_5_A3=OK T5_D3=OK T6_12_D4=OK
   SUITE3_BLAKE_LCG=PASS checks=500
   SUITE4_D4_FULL_BFS=PASS Sb=64 aut=256 hits=1456 entry=55 entry_orb=9 rl_orb=7555 sum_orb=554924 depth=17 min_s0=14 max_w=10 max_pi=13
   SUITE5_D3_NEG_CTRL=PASS Sb=32 entry=55 breach_depth=11 min_s0=0
   ALL_CHECKS_PASSED
   ```
   Specifically, it independently checks:
   - Exact $T_1 \dots T_5$ bounds ($T_1 = A_1$, $T_2 = A_2$, $24$-step $T_3$ and $89$-step $T_4$ resolution $4$-sequences, $36$-macro-step $T_5$ semantic $4$-sequence over all $2{,}048$ assignments) and concrete instances of the $(18n - 30)$-step $\mathrm{rs}(T_n) \le 5$ proof for $n \in \{3, 4, 5, 10, 20\}$;
   - Exact substitution identities $T_n \to A_3$ ($n \in \{3, 4, 5\}$), $T_5 \to D_3$, and $T_n \to D_4$ ($n \in \{6, 7, 8, 9, 10, 11, 12\}$), plus $D_4$ unsatisfiability, $|S_b| = 64$, pairwise disjointness, and Theorem 2 linear independence on $S_3$;
   - $500$ deterministic pure-integer LCG $5$-variable completeness checks of the packed-integer Blake–Quine prime-implicate routine against exhaustive truth-table prime implicates;
   - Involution $\tau$ ($\tau^2 = \mathrm{id}$, $\tau(B_b) = B_{3-b}$) and group $G \le \mathrm{Aut}_+(D_4)$ ($256$ distinct elements fixing each $B_b$ setwise and closed under right-multiplication by the generators);
   - Exhaustive enumeration of $\mathcal{T}_L$ ($1{,}456$ triggering pairs, $|\mathrm{Entry}_L| = 55$, $\bot \notin \mathrm{PI}$, $|\mathrm{Entry}_L / G| = 9$) and the **complete** $G$-canonicalized BFS of $\mathcal{R}_L$ ($|\mathcal{R}_L / G| = 7{,}555$, $\sum_{[M]} |G \cdot M| = 554{,}924$, depth $17$, $\min |S_0(M \cup \{D\})| = 14 > 0$);
   - Non-vacuity negative control on the $3$-rung ladder $D_3$ ($\mathrm{ss}(D_3) = 4$, $|S_b| = 32$, $|\mathrm{Entry}_L(D_3)| = 55$, breaching $S_0 = \emptyset$ from $0$-indexed BFS depth `11`, i.e., the $12$-th axiom expansion).

2. **Auxiliary symmetry-free C++20 cross-check (unbundled):** An independent C++20 implementation (compiled with `-O3 -std=c++20 -march=native -Wall -Wextra`, zero warnings, not bundled as a tracked file) verified the exact same closure **without** any symmetry reduction for both $\mathcal{R}_L$ and the mirrored $\mathcal{R}_R$ ($554{,}924$ states each, $\tau(\mathcal{R}_L) = \mathcal{R}_R$, depth $17$, $17{,}757{,}568$ transitions each, `min_alive = 14`, plus the descriptive diagnostics `max_w = 10` across all stored clauses/prime implicates and `max_pi = 13`, also asserted directly by [verify.py](verify.py) and confirmed in [AUDIT.md](AUDIT.md), and not required by the proof), confirmed Blake–Quine completeness exhaustively on $2{,}000$ random $6$-variable CNFs (all $3^6 = 729$ clauses) and differentially on $5{,}000$ random $12$-variable $4$-clause CNFs against a separate batch-resolution routine, verified $|G| = 256$ ($|\mathrm{Entry}_L / G| = 9$, $|\mathcal{R}_L / G| = 7{,}555$), and verified the $D_3$ non-vacuity breach on the $12$-th axiom expansion ($1$-indexed `breach_depth=12`, matching $0$-indexed `11` above; $|\mathrm{Entry}_L(D_3)| = 55$) in $12.99\,\mathrm{s}$ total.
