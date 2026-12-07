# Refutation of Zhuk's Binary and Coordinate-Projection-Closed Conjectures for Surjective CSPs

## 1. Problem Statement and Main Results

Let $A$ be a finite domain and $\Gamma$ a finite constraint language (a finite set of finitary relations on $A$).
- The **Constraint Satisfaction Problem** $\mathsf{CSP}(\Gamma)$ asks, given a finite set of variables $V$ and a conjunction $\Phi$ of atomic constraints $R(v_1,\dots,v_k)$ ($R \in \Gamma$, $v_i \in V$), whether there exists an assignment $\phi : V \to A$ satisfying all constraints in $\Phi$.
- The **Surjective Constraint Satisfaction Problem** $\mathsf{SCSP}(\Gamma)$ asks, given the same input $(V,\Phi)$ (where isolated variables in $V$ not appearing in any constraint are permitted), whether there exists a **surjective** satisfying assignment $\phi : V \to A$ ($\phi(V) = A$).
- When $\Gamma = \{H\}$ consists of a single binary relation $H \subseteq A^2$ (equivalently, a finite directed graph $H = (A, E_H)$ possibly with self-loops), $\mathsf{SCSP}(\{H\})$ is the **Surjective Digraph Homomorphism Problem** $\mathsf{SurjHom}(H)$ (also called **Vertex-Compaction** or **Surjective $H$-Coloring**). The associated constant-expanded problem $\mathsf{CSP}(\{H\} \cup \{\{a\} \mid a \in A\})$ is polynomial-time equivalent to the **Digraph Retraction Problem** $\mathsf{Ret}(H)$.

A $k$-ary operation $w : A^k \to A$ ($k \ge 2$) is a **weak near-unanimity (WNU) operation** if
$$
w(y, x, \dots, x) = w(x, y, x, \dots, x) = \dots = w(x, \dots, x, y) \qquad \text{for all } x, y \in A,
$$
and is **idempotent** if $w(x, \dots, x) = x$ for all $x \in A$. It is **conservative** if $w(x_1,\dots,x_k) \in \{x_1,\dots,x_k\}$ for all $x_1,\dots,x_k \in A$.

In `arXiv:2003.11764v4` (*LICS 2021*, §1.4 & §2), Dmitriy Zhuk recalled Hubie Chen's equivalence conjectures:

> **Conjecture 1 (Chen / Zhuk `arXiv:2003.11764v4` Conjecture 1):** For any constraint language $\Gamma$, the problems $\mathsf{CSP}(\Gamma \cup \{\{a\} \mid a \in A\})$ and $\mathsf{SCSP}(\Gamma)$ are polynomially equivalent.
>
> **Conjecture 2 (Zhuk `arXiv:2003.11764v4` Conjecture 2):** For any constraint language $\Gamma$, $\mathsf{SCSP}(\Gamma)$ is solvable in polynomial time if there exists an idempotent WNU polymorphism of $\Gamma$, and is $\mathsf{NP}$-complete otherwise.

Zhuk refuted Conjectures 1 and 2 in general using a single $5$-ary relation $R \subseteq \{0,1,2\}^5$ (`arXiv:2003.11764v4`, Theorem 2), noting that arity $5$ was essential for his proof and posing four explicit open problems (`arXiv:2003.11764v4` §2, Problems 1–4):
- **Problem 1:** Do Conjectures 1 and 2 hold for $\Gamma = \{H\}$, where $H$ is a binary relation?
- **Problem 2:** Do Conjectures 1 and 2 hold for $\Gamma$ consisting of binary relations?
- **Problem 3:** Do Conjectures 1 and 2 hold for $\Gamma$ that is closed under projections (adding existential quantifiers)?
- **Problem 4:** Do Conjectures 1 and 2 hold for $\Gamma$ such that $\Gamma = \mathrm{Inv}(\mathbf{A})$ for some algebra $\mathbf{A}$?

### Summary of Unconditional Results Proved Here

1. **Theorem 1 (Negative Resolution of Zhuk Problems 1, 2, and Coordinate-Projection Problem 3):**
   There exists an explicit $7$-vertex, $16$-edge binary relation (digraph) $H_7 \subseteq A_7^2$ on $A_7 = \{0,1,2,3,4,5,6\}$ such that:
   - **(a)** $H_7$ admits **no** idempotent WNU polymorphism of any arity $k \ge 2$, and $\mathsf{CSP}(\{H_7, \{1\}, \{2\}, \{3\}\})$ — hence $\mathsf{CSP}(\{H_7\} \cup \{\{a\} \mid a \in A_7\})$ and the retraction problem $\mathsf{Ret}(H_7)$ — is $\mathsf{NP}$-complete (even when restricted to simple loopless $3$-layer DAGs for $\mathsf{CSP}$);
   - **(b)** $\mathsf{SCSP}(\{H_7\}) = \mathsf{SurjHom}(H_7)$ is solvable in **polynomial time** $O(n^4(n+m))$ (for both arbitrary input digraphs allowing self-loops and simple loopless input digraphs);
   - **(c)** For the coordinate-projection closure $\Gamma_7^+ := \{H_7, B_7, A_7\}$, where $B_7 = \mathrm{proj}_1(H_7) = \{0,1,2,3\}$ and $A_7 = \mathrm{proj}_2(H_7)$ are all nonempty coordinate projections of $H_7$, $\mathsf{SCSP}(\Gamma_7^+)$ is also solvable in $O(n^4(n+m))$ time.

   Consequently, assuming $\mathsf{P} \neq \mathsf{NP}$, Conjectures 1 and 2 **fail** for a single binary relation (**Problem 1**), for binary constraint languages (**Problem 2**), and for constraint languages closed under coordinate projections of their relations (**coordinate-projection Problem 3**), and $\mathsf{SurjHom}(H_7)$ is not polynomially equivalent to $\mathsf{Ret}(H_7)$. All proofs are completely elementary and self-contained (requiring neither Bulatov–Zhuk's CSP dichotomy nor Post's lattice).

2. **Theorem 2 (General Out-Universal Sink-Collapse Criterion):**
   A general structural sufficient condition explaining Theorem 1: whenever a finite digraph $H = (A, E_H)$ has non-sink set $B = \mathrm{proj}_1(E_H)$ containing a vertex $u_0 \in B$ with $\{u_0\} \times A \subseteq E_H$ and the induced subdigraph $H[B]$ admits a conservative semilattice polymorphism (more generally, $\mathsf{LHom}(H[B]) \in \mathsf{P}$), the problem $\mathsf{SCSP}(\{H, B, A\})$ lies in $\mathsf{P}$.

3. **Theorem 3 (5-Element Binary Counterexample to Problem 2 & Polymorphism Non-Characterization for Binary Languages):**
   On a smaller $5$-element domain $A_5 = \{0,1,2,3,4\}$, an explicit $4$-relation binary language $\Gamma_5 = \{F_5, E_{1,5}, E_{2,5}, E_{3,5}\}$ (and its coordinate-projection closure $\Gamma_5^+ = \Gamma_5 \cup \{\{1,2,3\}, A_5\}$) satisfies:
   - **(a)** $\Gamma_5$ admits no idempotent WNU polymorphism and $\mathsf{CSP}(\Gamma_5 \cup \{\{2\}\})$ is $\mathsf{NP}$-complete (using a single constant $\{2\}$);
   - **(b)** $\mathsf{SCSP}(\Gamma_5^+)$ is solvable in $O(n^3(n+m))$ time via a direct reduction to $2$-$\mathsf{SAT}$;
   - **(c)** For the pp-definable ternary relation $T_5 \in \mathrm{Inv}(\mathrm{Pol}(\Gamma_5))$, the languages $\Gamma_5$ and $\Gamma_5 \cup \{T_5\}$ have the **identical polymorphism clone** $\mathrm{Pol}(\Gamma_5) = \mathrm{Pol}(\Gamma_5 \cup \{T_5\})$, yet $\mathsf{SCSP}(\Gamma_5) \in \mathsf{P}$ while $\mathsf{SCSP}(\{F_5, T_5\})$ (and hence $\mathsf{SCSP}(\Gamma_5 \cup \{T_5\})$) is $\mathsf{NP}$-complete. Thus polymorphisms do not determine the complexity of $\mathsf{SCSP}(\Gamma)$ even when $\Gamma$ is binary.

4. **Proposition 4 (Structural Obstructions and Exact Scope of Remaining Open Frontier):**
   - **(a)** Any symmetric (undirected) graph $H$ satisfying $\{u_0\} \times A \subseteq E_H$ automatically admits the idempotent $2$-ary WNU $w(x,y) = x$ if $x=y$ else $u_0$, showing why asymmetry is necessary for Theorem 2.
   - **(b)** On $|A| = 3$, for any algebra $\mathbf{A}$ without an idempotent WNU whose clone $\mathcal{C} = \mathrm{Clo}(\mathbf{A})$ either lies in the Słupecki clone $\mathcal{S}_3$, preserves a $2$-element subset $U$ with $\mathcal{C}|_U$ essentially unary, or preserves a $2$-block equivalence relation $\theta$ with $\mathcal{C}/\theta$ essentially unary, $\mathrm{Inv}(\mathbf{A})$ contains a finite subset $\Gamma_0$ with $\mathsf{SCSP}(\Gamma_0)$ $\mathsf{NP}$-complete.
   - **Honest Scope (Open Problems Remaining):** The following questions remain open: (i) Conjectures 1–2 for undirected (symmetric) graphs $H$, reflexive digraphs, and irreflexive digraphs; (ii) domain sizes $|A| \in \{4,5,6\}$ for Problem 1 and $|A| \in \{3,4\}$ for Problem 2 (recall $|A| \le 3$ for Problem 1 holds by Larose–Martin–Paulusma 2019); (iii) Problem 3 under *strong* primitive-positive closure (closing under existential quantification over arbitrary *conjunctions* of relations in $\Gamma$) and Problem 4 ($\Gamma = \mathrm{Inv}(\mathbf{A})$); and (iv) the general $|A| \ge 3$ $\mathsf{SCSP}$ dichotomy.

---

## 2. Elementary Algebraic Preliminary: Partition Obstruction for Idempotent WNUs

To keep all non-existence proofs completely self-contained without appealing to Post's lattice or Bulatov–Zhuk, we record a short elementary lemma.

**Lemma 2.1 (No Idempotent WNU Preserves 1-in-3).**
Let $D = \{a, b\}$ be a $2$-element set ($a \neq b$) and let
$$
T_{\mathrm{1in3}}(D; a, b) := \{(a, a, b), (a, b, a), (b, a, a)\} \subseteq D^3.
$$
Then there is no idempotent WNU operation $w : D^k \to D$ of any arity $k \ge 2$ that preserves $T_{\mathrm{1in3}}(D; a, b)$.

*Proof.* Suppose for contradiction that $w : D^k \to D$ ($k \ge 2$) is an idempotent WNU preserving $T := T_{\mathrm{1in3}}(D; a, b)$. For every subset $I \subseteq [k] := \{1,\dots,k\}$, define $\chi_I \in D^k$ by $(\chi_I)_i = b$ if $i \in I$ and $(\chi_I)_i = a$ if $i \notin I$. Define the family
$$
\mathcal{F} := \{ I \subseteq [k] \mid w(\chi_I) = b \}.
$$
Observe that for any triple $(I_1, I_2, I_3)$ of subsets of $[k]$, the coordinatewise triples $((\chi_{I_1})_i, (\chi_{I_2})_i, (\chi_{I_3})_i)$ belong to $T$ for all $i \in [k]$ if and only if $[k] = I_1 \sqcup I_2 \sqcup I_3$ is a partition of $[k]$ into three pairwise disjoint (possibly empty) sets. Since $w$ preserves $T$, for every partition $[k] = I_1 \sqcup I_2 \sqcup I_3$, the output triple $(w(\chi_{I_1}), w(\chi_{I_2}), w(\chi_{I_3}))$ lies in $T$, meaning **exactly one** of $I_1, I_2, I_3$ belongs to $\mathcal{F}$.

From this single property we deduce four immediate consequences:
1. By idempotence, $w(\chi_\emptyset) = w(a,\dots,a) = a$ and $w(\chi_{[k]}) = w(b,\dots,b) = b$, so $\emptyset \notin \mathcal{F}$ and $[k] \in \mathcal{F}$.
2. For every $I \subseteq [k]$, applying the partition $(I, [k] \setminus I, \emptyset)$ and using $\emptyset \notin \mathcal{F}$ shows that **exactly one** of $I$ and $[k] \setminus I$ belongs to $\mathcal{F}$.
3. For any disjoint $I, J \subseteq [k]$, if $I \notin \mathcal{F}$ and $J \notin \mathcal{F}$, then applying the partition $(I, J, [k] \setminus (I \cup J))$ gives $[k] \setminus (I \cup J) \in \mathcal{F}$, and hence $I \cup J \notin \mathcal{F}$ by (2).
4. By the WNU identities $w(b, a, \dots, a) = w(a, b, a, \dots, a) = \dots = w(a, \dots, a, b)$, either every singleton $\{i\}$ lies in $\mathcal{F}$ or no singleton lies in $\mathcal{F}$:
   - If $\{i\} \notin \mathcal{F}$ for all $i \in [k]$, repeated application of (3) gives $[k] = \{1\} \cup \dots \cup \{k\} \notin \mathcal{F}$, contradicting (1).
   - If $\{i\} \in \mathcal{F}$ for all $i \in [k]$, then since $k \ge 2$, the partition $(\{1\}, \{2\}, [k] \setminus \{1,2\})$ has at least two parts in $\mathcal{F}$ ($\{1\}$ and $\{2\}$), contradicting that exactly one part lies in $\mathcal{F}$. $\square$

---

## 3. Proof of Theorem 2 (General Out-Universal Sink-Collapse Criterion)

We first prove the general algorithmic criterion, then specialize it to $H_7$.

**Lemma 3.1 (Arc-Consistency Completeness for Conservative Semilattices).**
Let $B$ be a finite set linearly ordered by $<$, and let $E \subseteq B^2$ be a binary relation preserved by the binary operation $\min : B^2 \to B$ (with respect to $<$). Let $(U, \mathcal{A})$ be a finite directed graph (possibly with self-loops) equipped with initial lists $L_0(u) \subseteq B$ for every $u \in U$. Consider the procedure that iteratively updates lists $L(u) \subseteq B$ (initialized to $L(u) := L_0(u)$) as follows:
1. For every self-loop $(u, u) \in \mathcal{A}$, set $L(u) \leftarrow L(u) \cap \{x \in B \mid (x, x) \in E\}$.
2. While there exists a directed edge $(u, v) \in \mathcal{A}$ ($u \neq v$) such that either some $x \in L(u)$ has no $y \in L(v)$ with $(x, y) \in E$, or some $y \in L(v)$ has no $x \in L(u)$ with $(x, y) \in E$, delete all such unsupported elements from $L(u)$ and $L(v)$.

Then there exists a homomorphism $\phi : (U, \mathcal{A}) \to (B, E)$ satisfying $\phi(u) \in L_0(u)$ for all $u \in U$ **if and only if** the final lists $L(u)$ are all nonempty; moreover, when all final lists are nonempty, the map $\phi^*(u) := \min(L(u))$ is such a homomorphism. The procedure runs in $O(|B|^3 (|U| + |\mathcal{A}|))$ time (i.e., $O(|U| + |\mathcal{A}|)$ for fixed $B$).

*Proof.*
- **($\Rightarrow$)** Suppose $\phi : U \to B$ satisfies $\phi(u) \in L_0(u)$ for all $u \in U$ and $(\phi(u), \phi(v)) \in E$ for all $(u, v) \in \mathcal{A}$. We verify by induction on the steps of the algorithm that $\phi(u) \in L(u)$ for all $u \in U$. Initially $\phi(u) \in L_0(u)$. In step (1), for any self-loop $(u, u) \in \mathcal{A}$, $(\phi(u), \phi(u)) \in E$, so $\phi(u)$ is retained. In step (2), for any $(u, v) \in \mathcal{A}$, the induction hypothesis guarantees $\phi(v) \in L(v)$ supports $\phi(u) \in L(u)$ and vice versa, so neither is deleted. Hence every final list $L(u)$ contains $\phi(u)$ and is nonempty.
- **($\Leftarrow$)** Suppose every final list $L(u)$ is nonempty, and define $\phi^*(u) := \min(L(u)) \in L(u) \subseteq L_0(u)$.
  - For any self-loop $(u, u) \in \mathcal{A}$, every element $x \in L(u)$ satisfies $(x, x) \in E$ by step (1); in particular $(\phi^*(u), \phi^*(u)) \in E$.
  - For any edge $(u, v) \in \mathcal{A}$ with $u \neq v$, define the finite set of supporting pairs $S := (L(u) \times L(v)) \cap E$. At termination of step (2), every $x \in L(u)$ appears as the first coordinate of some pair in $S$, and every $y \in L(v)$ appears as the second coordinate of some pair in $S$. Hence $S \neq \emptyset$, $\mathrm{proj}_1(S) = L(u)$, and $\mathrm{proj}_2(S) = L(v)$. Since $\min$ is associative, commutative, idempotent, and preserves $E$, iterating $\min$ componentwise over all pairs in the nonempty finite set $S$ yields
    $$
    \left( \min_{(x, y) \in S} x,\; \min_{(x, y) \in S} y \right) = \big( \min L(u),\; \min L(v) \big) = (\phi^*(u), \phi^*(v)) \in E.
    $$
- **Running time:** Each deletion strictly decreases $\sum_{u \in U} |L(u)| \le |B| \cdot |U|$. Maintaining a queue of edges whose endpoint list shrunk processes each edge at most $2|B| + 1$ times, each check inspecting $L(u) \times L(v)$ in $O(|B|^2)$ time, giving total time $O(|B|^3(|U| + |\mathcal{A}|))$ (which is $O(|U| + |\mathcal{A}|)$ for fixed $B$). $\square$

**Theorem 2 (Out-Universal Sink-Collapse Criterion).**
Let $H = (A, E_H)$ be a finite digraph with $k = |A| \ge 2$, non-sink set $B := \mathrm{proj}_1(E_H) = \{x \in A \mid \exists y \in A,\,(x,y) \in E_H\}$, and sink set $C := A \setminus B$. Assume:
1. There exists $u_0 \in B$ such that $\{u_0\} \times A \subseteq E_H$;
2. The induced subdigraph $H[B] = (B, E_H \cap B^2)$ admits a conservative semilattice polymorphism $\min$ for some linear order $<$ on $B$ (more generally, the list homomorphism problem $\mathsf{LHom}(H[B])$ is solvable in time $T_{\mathrm{LHom}}(n, m)$).

Let $\Gamma_H^+ := \{H, B, A\}$ be the closure of $\{H\}$ under nonempty coordinate projections (noting $\mathrm{proj}_1(H) = B$ and $\mathrm{proj}_2(H) = A$ by (1)). Then $\mathsf{SCSP}(\Gamma_H^+)$ (and hence $\mathsf{SCSP}(\{H\}) = \mathsf{SurjHom}(H)$) is solvable in polynomial time $O\big(k^{k-2} \cdot n^{|B|} \cdot (n + m)\big) = O\big(n^{|B|}(n + m)\big)$ (or $O(n^{|B|} T_{\mathrm{LHom}}(n, m))$ in general), where $n = |V|$ and $m$ is the number of constraints.

*Proof.* Let $\mathcal{I} = (V, \Phi)$ be an instance of $\mathsf{SCSP}(\Gamma_H^+)$ with $n = |V|$ variables and $m$ constraints. Any unary constraint $A(v)$ is identically satisfied by every map $V \to A$ and may be discarded. Let $E_G \subseteq V^2$ be the set of directed pairs $(u, v)$ appearing in constraints $H(u, v) \in \Phi$, and let $U_B \subseteq V$ be the set of variables appearing in unary constraints $B(u) \in \Phi$. Partition $V$ into
$$
V_{\mathrm{out}} := \{u \in V \mid \exists v \in V,\,(u, v) \in E_G\} \cup U_B, \qquad V_{\mathrm{free}} := V \setminus V_{\mathrm{out}}.
$$
Notice two immediate structural invariants for **every** satisfying assignment $\phi : V \to A$ of $\mathcal{I}$:
- Every $u \in V_{\mathrm{out}}$ either satisfies $B(u)$ or has an outgoing edge $(u, v) \in E_G$, so $\phi(u) \in \mathrm{proj}_1(E_H) = B$.
- No vertex $w \in V_{\mathrm{free}}$ appears in $U_B$ or as the first coordinate of any edge in $E_G$; hence $w$ can appear only as the second coordinate of edges $(u, w) \in E_G$ with $u \in V_{\mathrm{out}}$, or not at all.

We decide $\mathcal{I}$ in four exhaustive cases:

- **Case 0 ($V_{\mathrm{out}} = \emptyset$):** Then $E_G = \emptyset$ and $U_B = \emptyset$, so $\mathcal{I}$ imposes no restrictions. A surjective map $\phi : V \to A$ exists if and only if $n \ge k$.
- **Case 1 ($V_{\mathrm{out}} \neq \emptyset$ and $|V_{\mathrm{free}}| \ge k - 1$):** The answer is **always YES**. Indeed, define $\phi(u) := u_0$ for every $u \in V_{\mathrm{out}}$, and choose any surjection from $V_{\mathrm{free}}$ onto $A \setminus \{u_0\}$ (which exists since $|V_{\mathrm{free}}| \ge k - 1 = |A \setminus \{u_0\}|$). Because $V_{\mathrm{out}} \neq \emptyset$, we have $\phi(V) = \{u_0\} \cup (A \setminus \{u_0\}) = A$. Every $B(u)$ constraint has $u \in V_{\mathrm{out}}$ and $u_0 \in B$, and every $H(u, v) \in \Phi$ has $u \in V_{\mathrm{out}}$, hence $(\phi(u), \phi(v)) = (u_0, \phi(v)) \in \{u_0\} \times A \subseteq E_H$.
- **Case 2 ($V_{\mathrm{out}} \neq \emptyset$ and $|V_{\mathrm{free}}| < |C|$):** The answer is **always NO**. Indeed, since $\phi(V_{\mathrm{out}}) \subseteq B = A \setminus C$, every element of $C$ must lie in $\phi(V_{\mathrm{free}})$, which is impossible when $|V_{\mathrm{free}}| < |C|$.
- **Case 3 ($V_{\mathrm{out}} \neq \emptyset$ and $|C| \le |V_{\mathrm{free}}| \le k - 2$):**
  Enumerate all functions $\alpha : V_{\mathrm{free}} \to A$ such that $C \subseteq \alpha(V_{\mathrm{free}})$. Since $|V_{\mathrm{free}}| \le k - 2$, there are at most $k^{k-2} = O(1)$ such functions. For each $\alpha$:
  1. Let $M := B \setminus \alpha(V_{\mathrm{free}}) \subseteq B$ be the set of domain elements not yet covered by $\alpha$. If $|V_{\mathrm{out}}| < |M|$, skip $\alpha$.
  2. For each $u \in V_{\mathrm{out}}$, form the base list
     $$
     L_{\alpha}(u) := B \cap \bigcap_{\substack{w \in V_{\mathrm{free}} \\ (u, w) \in E_G}} N_H^-(\alpha(w)),
     $$
     where $N_H^-(a) := \{x \in A \mid (x, a) \in E_H\}$.
  3. Enumerate all injective tuples $(v_b)_{b \in M} \in V_{\mathrm{out}}^{|M|}$ (at most $n^{|M|} \le n^{|B|}$ choices). For each choice, set initial lists $L_0(v_b) := L_{\alpha}(v_b) \cap \{b\}$ for $b \in M$ and $L_0(u) := L_{\alpha}(u)$ for $u \in V_{\mathrm{out}} \setminus \{v_b \mid b \in M\}$, and run the $\mathsf{LHom}(H[B])$ algorithm (Lemma 3.1 when $H[B]$ admits $\min$) on the induced digraph $(V_{\mathrm{out}}, E_G \cap V_{\mathrm{out}}^2)$ with lists $(L_0(u))_{u \in V_{\mathrm{out}}}$.
  4. Return **YES** if any pair $(\alpha, (v_b)_{b \in M})$ succeeds; otherwise return **NO**.

*Correctness of Case 3:*
- **($\Leftarrow$ Soundness):** If $(\alpha, (v_b)_{b \in M})$ yields a list homomorphism $\phi_B : V_{\mathrm{out}} \to B$ to $H[B]$ with $\phi_B(u) \in L_0(u)$ for all $u \in V_{\mathrm{out}}$, define $\phi : V \to A$ by $\phi|_{V_{\mathrm{free}}} := \alpha$ and $\phi|_{V_{\mathrm{out}}} := \phi_B$.
  - Every constraint $B(u)$ holds since $u \in V_{\mathrm{out}}$ and $\phi(u) \in B$.
  - Every edge $(u, v) \in E_G$ with $u, v \in V_{\mathrm{out}}$ satisfies $(\phi(u), \phi(v)) \in E_H \cap B^2 \subseteq E_H$.
  - Every edge $(u, w) \in E_G$ with $u \in V_{\mathrm{out}}, w \in V_{\mathrm{free}}$ satisfies $\phi(u) \in L_0(u) \subseteq L_{\alpha}(u) \subseteq N_H^-(\alpha(w))$, hence $(\phi(u), \phi(w)) \in E_H$.
  - No edge $(w, v) \in E_G$ has $w \in V_{\mathrm{free}}$ by definition of $V_{\mathrm{free}}$.
  - Surjectivity: $\phi(V) \supseteq \alpha(V_{\mathrm{free}}) \cup \{\phi_B(v_b) \mid b \in M\} = \alpha(V_{\mathrm{free}}) \cup M = A$, because $C \subseteq \alpha(V_{\mathrm{free}})$ and $\phi_B(v_b) \in L_0(v_b) \subseteq \{b\}$.
- **($\Rightarrow$ Completeness):** Suppose $\psi : V \to A$ is a surjective solution of $\mathcal{I}$. Then $\psi(V_{\mathrm{out}}) \subseteq B$, so $\alpha := \psi|_{V_{\mathrm{free}}}$ satisfies $C \subseteq \alpha(V_{\mathrm{free}})$. For every $b \in M = B \setminus \alpha(V_{\mathrm{free}})$, surjectivity of $\psi$ provides a vertex $v_b \in V_{\mathrm{out}}$ with $\psi(v_b) = b$, and these $v_b$ are pairwise distinct. For this $\alpha$ and $(v_b)_{b \in M}$, $\psi|_{V_{\mathrm{out}}}$ satisfies $\psi(u) \in L_0(u)$ for every $u \in V_{\mathrm{out}}$ and preserves every edge in $E_G \cap V_{\mathrm{out}}^2$, so Lemma 3.1 (or the $\mathsf{LHom}(H[B])$ oracle) accepts and the algorithm returns YES.

*Complexity:* Cases 0–2 run in $O(n + m)$ time. In Case 3, there are at most $k^{k-2}$ maps $\alpha$ and at most $n^{|B|}$ tuples $(v_b)_{b \in M}$, each invoking Lemma 3.1 in $O(n + m)$ time (for fixed $H$), giving total time $O(n^{|B|}(n + m))$. $\square$

---

## 4. Proof of Theorem 1 (The 7-Vertex Digraph $H_7$)

Define the finite domain $A_7 := \{0, 1, 2, 3, 4, 5, 6\}$ and the single binary relation (digraph) $H_7 \subseteq A_7^2$ consisting of the following $16$ directed edges:
$$
\begin{aligned}
E(H_7) :=\; &\{(0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6)\} \\
&\cup \{(1, 1), (1, 2), (1, 3)\} \\
&\cup \{(1, 4), (1, 6), (2, 4), (2, 5), (3, 5), (3, 6)\}.
\end{aligned}
$$
Equivalently, the out-neighborhoods in $H_7$ are:
- $N_{H_7}^+(0) = \{0, 1, 2, 3, 4, 5, 6\} = A_7$,
- $N_{H_7}^+(1) = \{1, 2, 3, 4, 6\}$,
- $N_{H_7}^+(2) = \{4, 5\}$,
- $N_{H_7}^+(3) = \{5, 6\}$,
- $N_{H_7}^+(4) = N_{H_7}^+(5) = N_{H_7}^+(6) = \emptyset$.

Thus the non-sink set is $B_7 := \mathrm{proj}_1(H_7) = \{0, 1, 2, 3\}$, the sink set is $C_7 := A_7 \setminus B_7 = \{4, 5, 6\}$, and $\mathrm{proj}_2(H_7) = A_7$. Let $\Gamma_7^+ := \{H_7, B_7, A_7\}$.

### 4.1 Proof of Theorem 1(b) and 1(c): Polynomial-Time Tractability of $\mathsf{SCSP}(\{H_7\})$ and $\mathsf{SCSP}(\Gamma_7^+)$

The induced subdigraph $H_7[B_7]$ on $B_7 = \{0, 1, 2, 3\}$ has exactly $7$ edges:
$$
E(H_7[B_7]) = \{(0, 0), (0, 1), (0, 2), (0, 3), (1, 1), (1, 2), (1, 3)\}.
$$

**Claim 4.1.** The conservative binary semilattice operation $\min : B_7^2 \to B_7$ (under the standard order $0 < 1 < 2 < 3$) is a polymorphism of $H_7[B_7]$.

*Proof.* Let $(u_1, v_1), (u_2, v_2) \in E(H_7[B_7])$. Then $u_1, u_2 \in \{0, 1\}$.
- If $u_1 = 0$ or $u_2 = 0$, then $\min(u_1, u_2) = 0$, and $(0, \min(v_1, v_2)) \in \{0\} \times B_7 \subseteq E(H_7[B_7])$.
- Otherwise $u_1 = u_2 = 1$, so $v_1, v_2 \in \{1, 2, 3\}$, hence $\min(v_1, v_2) \in \{1, 2, 3\}$ and $(1, \min(v_1, v_2)) \in E(H_7[B_7])$. $\square$

Since $\{0\} \times A_7 \subseteq E(H_7)$ and Claim 4.1 holds, **Theorem 2** applies directly to $H_7$ with $u_0 = 0$, $B = B_7$ ($|B_7| = 4$), and $C = C_7$ ($|C_7| = 3$), establishing that **$\mathsf{SCSP}(\Gamma_7^+)$ and $\mathsf{SCSP}(\{H_7\}) = \mathsf{SurjHom}(H_7)$ are solvable in time $O(n^4(n + m))$**. This holds both for arbitrary input digraphs (allowing self-loops) and when inputs are restricted to simple loopless digraphs. $\square$

### 4.2 Proof of Theorem 1(a): No Idempotent WNU and $\mathsf{NP}$-Completeness of $\mathsf{CSP}(\{H_7, \{1\}, \{2\}, \{3\}\})$ and $\mathsf{Ret}(H_7)$

We construct an explicit, completely elementary chain of primitive-positive definitions over $\{H_7, \{1\}, \{2\}, \{3\}\}$ reaching both $\mathrm{NAE}_3$ and $T_{\mathrm{1in3}}$ on $\{1, 2\}$.

**Step 1 (pp-definition of No-Rainbow $N$ on $\{1, 2, 3\}$).**
Define the ternary relation $N \subseteq A_7^3$ over $\{H_7, \{1\}\}$ by
$$
N(x_1, x_2, x_3) :\equiv H_7(1, x_1) \wedge H_7(1, x_2) \wedge H_7(1, x_3) \wedge \exists z \in A_7 \;\big( H_7(x_1, z) \wedge H_7(x_2, z) \wedge H_7(x_3, z) \big).
$$

**Claim 4.2.** $N = \{ (a, b, c) \in \{1, 2, 3\}^3 \mid \{a, b, c\} \neq \{1, 2, 3\} \}$ (the $21$-tuple No-Rainbow relation on $\{1, 2, 3\}$).

*Proof.* For any $(x_1, x_2, x_3) \in N$ with witness $z \in A_7$, each $x_i$ satisfies both $H_7(1, x_i)$ (so $x_i \in N_{H_7}^+(1) = \{1, 2, 3, 4, 6\}$) and $H_7(x_i, z)$ (so $x_i \in \mathrm{proj}_1(H_7) = \{0, 1, 2, 3\}$). Therefore $x_i \in \{1, 2, 3, 4, 6\} \cap \{0, 1, 2, 3\} = \{1, 2, 3\}$ for each $i \in \{1, 2, 3\}$.

Now let $(x_1, x_2, x_3) \in \{1, 2, 3\}^3$. A witness $z \in A_7$ exists if and only if $\bigcap_{i=1}^3 N_{H_7}^+(x_i) \neq \emptyset$. Using $N_{H_7}^+(1) = \{1,2,3,4,6\}$, $N_{H_7}^+(2) = \{4,5\}$, $N_{H_7}^+(3) = \{5,6\}$:
- If $\{x_1, x_2, x_3\} \subseteq \{1, 2\}$, then $z = 4 \in N_{H_7}^+(1) \cap N_{H_7}^+(2)$ is a witness.
- If $\{x_1, x_2, x_3\} \subseteq \{2, 3\}$, then $z = 5 \in N_{H_7}^+(2) \cap N_{H_7}^+(3)$ is a witness.
- If $\{x_1, x_2, x_3\} \subseteq \{1, 3\}$, then $z = 6 \in N_{H_7}^+(1) \cap N_{H_7}^+(3)$ is a witness.
- If $\{x_1, x_2, x_3\} = \{1, 2, 3\}$, then $N_{H_7}^+(1) \cap N_{H_7}^+(2) \cap N_{H_7}^+(3) = \{4\} \cap \{5, 6\} = \emptyset$, so no witness exists. $\square$

**Step 2 (pp-definitions of $2$-element domains, bijections, $\mathrm{NAE}_3$, and $T_{\mathrm{1in3}}$ over $\{N, \{1\}, \{2\}, \{3\}\}$).**
Using $N$ and the constants $1, 2, 3$, define:
1. **Binary domains:**
   - $U_{12}(x) :\equiv N(x, 1, 2) = \{1, 2\}$,
   - $U_{23}(x) :\equiv N(x, 2, 3) = \{2, 3\}$,
   - $U_{13}(x) :\equiv N(x, 1, 3) = \{1, 3\}$.
   (Proof: For $x \in \{1, 2, 3\}$, $\{x, a, b\} \neq \{1, 2, 3\} \iff x \in \{a, b\}$ whenever $a \neq b$.)
2. **Domain-shifting bijections:**
   - $B_1(x, x') :\equiv U_{12}(x) \wedge U_{23}(x') \wedge N(x, 1, x') \wedge N(x, 3, x')$,
   - $B_2(x, x'') :\equiv U_{12}(x) \wedge U_{13}(x'') \wedge N(x, 2, x'') \wedge N(x, 3, x'')$.
   Checking all $4$ pairs in each product directly:
   - On $\{1, 2\} \times \{2, 3\}$: $(1, 2)$ fails $N(1, 3, 2)$; $(2, 3)$ fails $N(2, 1, 3)$; $(1, 3)$ and $(2, 2)$ satisfy both. Hence $B_1 = \{(1, 3), (2, 2)\}$.
   - On $\{1, 2\} \times \{1, 3\}$: $(1, 3)$ fails $N(1, 2, 3)$; $(2, 1)$ fails $N(2, 3, 1)$; $(1, 1)$ and $(2, 3)$ satisfy both. Hence $B_2 = \{(1, 1), (2, 3)\}$.
3. **Asymmetric not-all-equal relation $R \subseteq \{1, 2\}^3$:**
   $$
   R(x, y, z) :\equiv U_{12}(x) \wedge \exists y', z'' \;\big( B_1(y, y') \wedge B_2(z, z'') \wedge N(x, y', z'') \big).
   $$
   For $(x, y, z) \in \{1, 2\}^3$, the uniquely determined triple $(x, y', z'') \in \{1, 2\} \times \{2, 3\} \times \{1, 3\}$ is rainbow (i.e., equals $\{1, 2, 3\}$ as a set) if and only if either:
   - $x = 1$, $y' = 2$ ($y = 2$), $z'' = 3$ ($z = 2$), giving $(x, y, z) = (1, 2, 2)$; or
   - $x = 2$, $y' = 3$ ($y = 1$), $z'' = 1$ ($z = 1$), giving $(x, y, z) = (2, 1, 1)$.
   Hence $R = \{1, 2\}^3 \setminus \{(1, 2, 2), (2, 1, 1)\}$.
4. **Boolean disequality $\mathrm{NEQ} \subseteq \{1, 2\}^2$, $\mathrm{NAE}_3 \subseteq \{1, 2\}^3$, and $T_{\mathrm{1in3}} \subseteq \{1, 2\}^3$:**
   - $\mathrm{NEQ}(x, \bar{x}) :\equiv R(1, x, \bar{x}) \wedge R(2, x, \bar{x})$.
     Indeed, on $\{1, 2\}^2$, $R(1, x, \bar{x})$ forbids only $(2, 2)$ and $R(2, x, \bar{x})$ forbids only $(1, 1)$, so $\mathrm{NEQ} = \{(1, 2), (2, 1)\}$.
   - $\mathrm{NAE}_3(x, y, z) :\equiv \exists \bar{x} \;\big( \mathrm{NEQ}(x, \bar{x}) \wedge R(\bar{x}, y, z) \big)$.
     Since $\bar{x} = 3 - x$ on $\{1, 2\}$, $(\bar{x}, y, z) \in \{(1, 2, 2), (2, 1, 1)\} \iff (x, y, z) \in \{(2, 2, 2), (1, 1, 1)\}$, so $\mathrm{NAE}_3 = \{1, 2\}^3 \setminus \{(1, 1, 1), (2, 2, 2)\}$.
   - $T_{\mathrm{1in3}}(x, y, z) :\equiv \mathrm{NAE}_3(x, y, z) \wedge R(1, x, y) \wedge R(1, y, z) \wedge R(1, x, z)$.
     Here $R(1, u, v)$ forbids $(u, v) = (2, 2)$, so the last three conjuncts force at most one coordinate of $(x, y, z) \in \{1, 2\}^3$ to equal $2$, while $\mathrm{NAE}_3$ forbids $(1, 1, 1)$. Hence $T_{\mathrm{1in3}} = \{(1, 1, 2), (1, 2, 1), (2, 1, 1)\}$.

**Step 3 (No idempotent WNU polymorphism of $H_7$).**
Let $w : A_7^k \to A_7$ ($k \ge 2$) be any idempotent polymorphism of $H_7$. Since $w$ is idempotent, it preserves the singleton relations $\{1\}, \{2\}, \{3\}$. Because primitive-positive definitions preserve polymorphisms, Steps 1–2 imply that $w$ preserves $T_{\mathrm{1in3}} = \{(1, 1, 2), (1, 2, 1), (2, 1, 1)\}$ and therefore preserves its projection $\{1, 2\}$. Thus the restriction $w|_{\{1,2\}^k} : \{1, 2\}^k \to \{1, 2\}$ is an idempotent WNU preserving $T_{\mathrm{1in3}}(\{1, 2\}; 1, 2)$, contradicting **Lemma 2.1**. Hence $H_7$ admits no idempotent WNU polymorphism of any arity $k \ge 2$.

**Step 4 ($\mathsf{NP}$-completeness of $\mathsf{CSP}(\{H_7, \{1\}, \{2\}, \{3\}\})$ on simple loopless DAGs and of $\mathsf{Ret}(H_7)$).**
Given an instance $\mathcal{I}$ of $\mathrm{NAE}_3$-$\mathsf{SAT}$ with variables $u_1,\dots,u_n$ and clauses $\mathcal{C} \subseteq \{1,\dots,n\}^3$, build a digraph $G_{\mathcal{I}}$ as follows:
- Introduce three constant-pinned vertices $c_1, c_2, c_3$ (pinned to $1, 2, 3$ respectively), and for each $i \in \{1,\dots,n\}$ introduce five fresh middle-layer vertices $x_i, \bar{x}_i, x_i', x_i'', \bar{x}_i''$.
- Add the directed edges $(c_1, v)$ for every middle-layer vertex $v \in \{x_i, \bar{x}_i, x_i', x_i'', \bar{x}_i'' \mid i \in [n]\}$.
- For each triple $(p, q, r)$ in the following list, introduce a fresh sink vertex $z$ and add the three directed edges $(p, z), (q, z), (r, z)$ (implementing $N(p, q, r)$):
  - for each $i \in [n]$:
    - $(x_i, c_1, c_2)$ and $(\bar{x}_i, c_1, c_2)$ (enforcing $x_i, \bar{x}_i \in \{1, 2\}$);
    - $(x_i', c_2, c_3)$, $(x_i'', c_1, c_3)$, and $(\bar{x}_i'', c_1, c_3)$ (enforcing $x_i' \in \{2, 3\}$ and $x_i'', \bar{x}_i'' \in \{1, 3\}$);
    - $(x_i, c_1, x_i')$ and $(x_i, c_3, x_i')$ (enforcing $B_1(x_i, x_i')$);
    - $(x_i, c_2, x_i'')$, $(x_i, c_3, x_i'')$, $(\bar{x}_i, c_2, \bar{x}_i'')$, and $(\bar{x}_i, c_3, \bar{x}_i'')$ (enforcing $B_2(x_i, x_i'')$ and $B_2(\bar{x}_i, \bar{x}_i'')$);
    - $(c_1, x_i', \bar{x}_i'')$ and $(c_2, x_i', \bar{x}_i'')$ (enforcing $R(1, x_i, \bar{x}_i) \wedge R(2, x_i, \bar{x}_i)$, i.e., $\mathrm{NEQ}(x_i, \bar{x}_i)$);
  - for each clause $(a, b, c) \in \mathcal{C}$:
    - $(\bar{x}_a, x_b', x_c'')$ (enforcing $R(\bar{x}_a, x_b, x_c)$, i.e., $\mathrm{NAE}_3(x_a, x_b, x_c)$).

Notice that:
1. Every triple $(p, q, r)$ in the list uses three pairwise distinct vertices (even if a clause $(a, b, c) \in \mathcal{C}$ repeats variables, $\bar{x}_a, x_b', x_c''$ lie in three disjoint families), and every middle-layer vertex $v$ has both $(c_1, v)$ and an outgoing edge $(v, z)$, forcing $\phi(v) \in \{1, 2, 3\}$ whenever $\phi(c_1) = 1$.
2. The digraph $G_{\mathcal{I}}$ has **zero self-loops**, **zero parallel edges**, and **zero edges between $\{c_1, c_2, c_3\}$**; every directed edge goes either from $\{c_1\}$ to the middle layer or from $\{c_1, c_2, c_3\} \cup (\text{middle layer})$ to the fresh sink layer $Z$, so $G_{\mathcal{I}}$ is a simple loopless $3$-layer DAG with $3 + 18n + |\mathcal{C}|$ vertices and $44n + 3|\mathcal{C}|$ edges.
3. By Steps 1–2, $\mathcal{I}$ is satisfiable in $\mathrm{NAE}_3$-$\mathsf{SAT}$ if and only if $G_{\mathcal{I}}$ admits a homomorphism to $H_7$ sending $c_1 \mapsto 1, c_2 \mapsto 2, c_3 \mapsto 3$. Since $\mathrm{NAE}_3$-$\mathsf{SAT}$ is $\mathsf{NP}$-complete (Schaefer 1978), $\mathsf{CSP}(\{H_7, \{1\}, \{2\}, \{3\}\})$ is $\mathsf{NP}$-complete even on simple loopless $3$-layer DAGs.
4. For $\mathsf{Ret}(H_7)$, add four vertices $c_0, c_4, c_5, c_6$ to $G_{\mathcal{I}}$ and add the $16$ edges of $H_7$ on $\{c_0, c_1, c_2, c_3, c_4, c_5, c_6\}$. Because $G_{\mathcal{I}}$ has no edges among $\{c_1, c_2, c_3\}$ and no edges incident to $\{c_0, c_4, c_5, c_6\}$, the vertices $\{c_0,\dots,c_6\}$ induce an exact copy of $H_7$, and retractions onto this copy are in bijection with solutions of the $\mathsf{CSP}(\{H_7, \{1\}, \{2\}, \{3\}\})$ instance $G_{\mathcal{I}}$. Thus $\mathsf{Ret}(H_7)$ is $\mathsf{NP}$-complete.

This completes the proof of Theorem 1. $\square$

---

## 5. Proof of Theorem 3 (5-Element Binary Language $\Gamma_5$ & Polymorphism Non-Characterization)

Let $A_5 := \{0, 1, 2, 3, 4\}$, $B_5 := \{1, 2, 3\}$, and $C_5 := \{0, 4\}$. Define four binary relations on $A_5$:
$$
\begin{aligned}
F_5 &:= \{(1, 1), (2, 2), (2, 3), (3, 2), (3, 3)\} = \{1\}^2 \cup \{2, 3\}^2, \\
E_{1,5} &:= (\{1\} \times A_5) \cup \{(2, 0), (2, 4), (3, 1)\}, \\
E_{2,5} &:= (\{1\} \times A_5) \cup \{(2, 0), (3, 4), (2, 1)\}, \\
E_{3,5} &:= (\{1\} \times A_5) \cup \{(3, 0), (2, 4), (2, 1)\}.
\end{aligned}
$$
Let $\Gamma_5 := \{F_5, E_{1,5}, E_{2,5}, E_{3,5}\}$. The nonempty coordinate projections of relations in $\Gamma_5$ are $\mathrm{proj}_1(F_5) = \mathrm{proj}_2(F_5) = \mathrm{proj}_1(E_{i,5}) = B_5$ and $\mathrm{proj}_2(E_{i,5}) = A_5$ ($i = 1, 2, 3$), so the coordinate-projection closure is $\Gamma_5^+ := \Gamma_5 \cup \{B_5, A_5\}$.

Also define the pp-definable ternary relation $T_5 \subseteq B_5^3$ by
$$
T_5(x_1, x_2, x_3) :\equiv \exists z \in A_5 \;\big( E_{1,5}(x_1, z) \wedge E_{2,5}(x_2, z) \wedge E_{3,5}(x_3, z) \big).
$$

### 5.1 Proof of Theorem 3(a): No Idempotent WNU and $\mathsf{NP}$-Completeness of $\mathsf{CSP}(\Gamma_5 \cup \{\{2\}\})$

**Claim 5.1.**
1. $\{x \in A_5 \mid (2, x) \in F_5\} = \{2, 3\}$.
2. $T_5 \cap \{2, 3\}^3 = \{(2, 2, 3), (2, 3, 2), (3, 2, 2)\} = T_{\mathrm{1in3}}(\{2, 3\}; 2, 3)$.

*Proof.* Part (1) is immediate from $F_5 = \{1\}^2 \cup \{2, 3\}^2$. For part (2), let $(x_1, x_2, x_3) \in \{2, 3\}^3$ and inspect each possible witness $z \in A_5 = \{0, 1, 2, 3, 4\}$:
- $z = 0$: $x_1 = 2, x_2 = 2, x_3 = 3 \implies (2, 2, 3)$.
- $z = 4$: $x_1 = 2, x_2 = 3, x_3 = 2 \implies (2, 3, 2)$.
- $z = 1$: $x_1 = 3, x_2 = 2, x_3 = 2 \implies (3, 2, 2)$.
- $z \in \{2, 3\}$: no pair $(x, z) \in E_{i,5}$ has $x \in \{2, 3\}$, so no triple in $\{2, 3\}^3$ is witnessed. $\square$

Consequently:
- Any idempotent polymorphism $w : A_5^k \to A_5$ ($k \ge 2$) of $\Gamma_5$ preserves $\{2\}$, hence preserves $\{2, 3\}$ and $T_5 \cap \{2, 3\}^3 = T_{\mathrm{1in3}}(\{2, 3\}; 2, 3)$, so by **Lemma 2.1** $w$ cannot be an idempotent WNU.
- Replacing every constraint $T_{\mathrm{1in3}}(u, v, w)$ of a $1$-in-$3$ $\mathsf{SAT}$ instance by $F_5(c_2, u) \wedge F_5(c_2, v) \wedge F_5(c_2, w) \wedge E_{1,5}(u, z_e) \wedge E_{2,5}(v, z_e) \wedge E_{3,5}(w, z_e)$ with a single constant variable $c_2 = 2$ and fresh $z_e$ gives a linear-size many-one reduction from $1$-in-$3$ $\mathsf{SAT}$ to $\mathsf{CSP}(\Gamma_5 \cup \{\{2\}\})$. Hence $\mathsf{CSP}(\Gamma_5 \cup \{\{2\}\})$ (and $\mathsf{CSP}(\Gamma_5 \cup \{\{a\} \mid a \in A_5\})$) is $\mathsf{NP}$-complete. $\square$

### 5.2 Proof of Theorem 3(b): Polynomial-Time Tractability of $\mathsf{SCSP}(\Gamma_5^+)$ via $2$-$\mathsf{SAT}$

Let $\mathcal{I} = (V, \Phi)$ be an instance of $\mathsf{SCSP}(\Gamma_5^+)$ with $n = |V|$ variables and $m$ constraints (discarding vacuous $A_5(v)$ constraints). Partition $V$ into:
- $V_B$: all variables appearing in any $F_5(\cdot, \cdot)$, $B_5(\cdot)$, or as the **first** coordinate of any $E_{i,5}(\cdot, \cdot)$;
- $V_{\mathrm{free}} := V \setminus V_B$: variables appearing only as the **second** coordinate of $E_{i,5}$ constraints or in no constraints at all.

In every satisfying assignment $\phi : V \to A_5$, we have $\phi(V_B) \subseteq B_5 = \{1, 2, 3\}$, so $C_5 = \{0, 4\}$ can be hit only on $V_{\mathrm{free}}$.
- **Case 0 ($V_B = \emptyset$):** YES iff $n \ge 5$.
- **Case 1 ($V_B \neq \emptyset$ and $|V_{\mathrm{free}}| \ge 4$):** Always **YES**: set $\phi(u) := 1$ for all $u \in V_B$ and map $V_{\mathrm{free}}$ surjectively onto $\{0, 2, 3, 4\}$. Every $F_5(u, v)$ gets $(1, 1) \in F_5$, every $B_5(u)$ gets $1 \in B_5$, and every $E_{i,5}(u, v)$ has $u \in V_B$, hence gets $(1, \phi(v)) \in \{1\} \times A_5 \subseteq E_{i,5}$.
- **Case 2 ($V_B \neq \emptyset$ and $|V_{\mathrm{free}}| \le 1$):** Always **NO**, since $|C_5| = 2 > |V_{\mathrm{free}}|$.
- **Case 3 ($V_B \neq \emptyset$ and $|V_{\mathrm{free}}| \in \{2, 3\}$):**
  Enumerate all maps $\alpha : V_{\mathrm{free}} \to A_5$ covering $C_5 = \{0, 4\}$ (at most $5^3 = 125$ maps). For each $\alpha$, let $M := B_5 \setminus \alpha(V_{\mathrm{free}})$ ($|M| \le 3$). If $|V_B| < |M|$, skip $\alpha$. Otherwise, for each injective choice $(v_b)_{b \in M} \in V_B^{|M|}$ (at most $n^3$ choices), we must decide whether there exists $\phi_B : V_B \to B_5$ satisfying:
  1. Unary domain constraints $\phi_B(u) \in D_u \subseteq \{1, 2, 3\}$ for each $u \in V_B$, given by intersecting $\{x \in B_5 \mid (x, \alpha(w)) \in E_{i,5}\}$ over all $E_{i,5}(u, w) \in \Phi$ with $w \in V_{\mathrm{free}}$, and intersecting with $\{b\}$ at $u = v_b$ ($b \in M$).
  2. Binary constraints on $V_B$: $F_5(u, v)$ and the restricted relations $E_{i,5}|_{B_5 \times B_5}(u, v)$:
     - $E_{1,5}|_{B_5 \times B_5} = (\{1\} \times B_5) \cup \{(3, 1)\}$,
     - $E_{2,5}|_{B_5 \times B_5} = E_{3,5}|_{B_5 \times B_5} = (\{1\} \times B_5) \cup \{(2, 1)\}$.

  **Direct $2$-$\mathsf{SAT}$ Reduction on $V_B$:**
  Encode each $\phi_B(u) \in \{1, 2, 3\}$ by two Boolean variables $(p_u, q_u) \in \{\mathsf{F}, \mathsf{T}\}^2$ via the surjection
  $$
  (p_u = \mathsf{F}) \mapsto 1, \qquad (p_u = \mathsf{T},\, q_u = \mathsf{F}) \mapsto 2, \qquad (p_u = \mathsf{T},\, q_u = \mathsf{T}) \mapsto 3.
  $$
  Every constraint on $V_B$ is exactly equivalent to a conjunction of $2$-$\mathsf{SAT}$ clauses:
  - **Unary domain $D_u \subseteq \{1, 2, 3\}$:**
    - $1 \notin D_u \iff (p_u)$,
    - $2 \notin D_u \iff (\neg p_u \vee q_u)$,
    - $3 \notin D_u \iff (\neg p_u \vee \neg q_u)$.
    (Note: if $D_u = \emptyset$, the three clauses $(p_u) \wedge (\neg p_u \vee q_u) \wedge (\neg p_u \vee \neg q_u)$ are unsatisfiable.)
  - **$F_5(u, v)$** (i.e., $\phi_B(u) = 1 \iff \phi_B(v) = 1$): $(\neg p_u \vee p_v) \wedge (\neg p_v \vee p_u)$.
  - **$E_{1,5}|_{B_5 \times B_5}(u, v)$** (i.e., $\phi_B(u) \neq 2$ and $\phi_B(u) = 3 \implies \phi_B(v) = 1$):
    $$
    (\neg p_u \vee q_u) \;\wedge\; (\neg p_u \vee \neg p_v).
    $$
    *Verification (including self-loops $u = v$):* If $p_u = \mathsf{F}$ ($\phi_B(u) = 1$), both clauses hold for all $(p_v, q_v)$ (matching $\{1\} \times B_5$). If $p_u = \mathsf{T}$, the first clause forces $q_u = \mathsf{T}$ ($\phi_B(u) = 3$) and the second forces $p_v = \mathsf{F}$ ($\phi_B(v) = 1$), matching $\{(3, 1)\}$ (and for $u = v$, $p_u = \mathsf{T}$ contradicts $\neg p_u$, leaving only $(1, 1)$).
  - **$E_{i,5}|_{B_5 \times B_5}(u, v)$ for $i \in \{2, 3\}$** (i.e., $\phi_B(u) \neq 3$ and $\phi_B(u) = 2 \implies \phi_B(v) = 1$):
    $$
    (\neg p_u \vee \neg q_u) \;\wedge\; (\neg p_u \vee \neg p_v).
    $$
    *Verification:* Identical, matching $(\{1\} \times B_5) \cup \{(2, 1)\}$ (and $\{(1, 1)\}$ when $u = v$).

  (Remark: Algebraically, the reason this $2$-$\mathsf{SAT}$ encoding exists is that $\Gamma_5[B_5]$ is preserved by the conservative majority operation $m : B_5^3 \to B_5$ returning the majority value when two arguments coincide and $2$ when all three are distinct.)

  Since $2$-$\mathsf{SAT}$ on $2|V_B|$ variables and $O(n + m)$ clauses is solvable in $O(n + m)$ linear time (Aspvall–Plass–Tarjan 1979), Case 3 runs in $O(125 \cdot n^3 \cdot (n + m)) = O(n^3(n + m))$ time. Soundness and completeness follow identically to Theorem 2. $\square$

### 5.3 Proof of Theorem 3(c): Polymorphism Non-Characterization for Binary Languages

Because $T_5$ is pp-definable from $\Gamma_5$, every polymorphism of $\Gamma_5$ preserves $T_5$; hence $\mathrm{Pol}(\Gamma_5) = \mathrm{Pol}(\Gamma_5 \cup \{T_5\})$. We prove $\mathsf{SCSP}(\{F_5, T_5\})$ (and therefore $\mathsf{SCSP}(\Gamma_5 \cup \{T_5\})$) is $\mathsf{NP}$-complete by reducing from $1$-in-$3$ $\mathsf{SAT}$ on instances $\mathcal{I} = (X, \mathcal{C})$ with $|X| = n \ge 2$ and $|\mathcal{C}| \ge 1$ (instances with $|\mathcal{C}| = 0$ or $n \le 1$ are decided in $O(1)$ time and mapped to fixed YES/NO instances).

Given $\mathcal{I} = (X, \mathcal{C})$ ($X = \{x_1,\dots,x_n\}$, $n \ge 2$, $|\mathcal{C}| \ge 1$), form the instance $\mathcal{J}$ of $\mathsf{SCSP}(\{F_5, T_5\})$ on variable set $V := X \cup \{d_0, d_1, d_4\}$ (adding three isolated dummy variables $d_0, d_1, d_4$) with constraints:
$$
\bigwedge_{i=1}^{n-1} F_5(x_i, x_{i+1}) \;\wedge\; \bigwedge_{(a, b, c) \in \mathcal{C}} T_5(x_a, x_b, x_c).
$$
- **($\Rightarrow$)** If $\psi : X \to \{2, 3\}$ satisfies every $1$-in-$3$ clause in $\mathcal{C}$, then since $|\mathcal{C}| \ge 1$ and every tuple in $T_{\mathrm{1in3}}(\{2, 3\}; 2, 3)$ contains both $2$ and $3$, we have $\psi(X) = \{2, 3\}$. Extending $\psi$ by $\phi(d_0) = 0, \phi(d_1) = 1, \phi(d_4) = 4$ yields a surjective assignment $\phi : V \to A_5$ satisfying all $F_5$ constraints (as $\psi(X) \subseteq \{2, 3\}$) and all $T_5$ constraints (by Claim 5.1(2)).
- **($\Leftarrow$)** Suppose $\phi : V \to A_5$ is a surjective satisfying assignment of $\mathcal{J}$. Because $n \ge 2$, every $x_i \in X$ appears in some $F_5$-constraint, so $\phi(X) \subseteq B_5 = \{1, 2, 3\}$. Since $0, 4 \notin B_5$, surjectivity forces at least two of the three dummy variables $\{d_0, d_1, d_4\}$ to map to $0$ and $4$. The single remaining dummy variable can cover at most one element of $B_5 = \{1, 2, 3\}$, so $|\phi(X)| \ge 2$. Since $F_5 = \{1\}^2 \cup \{2, 3\}^2$ connects all of $X$ in a path, either $\phi(X) = \{1\}$ (contradicting $|\phi(X)| \ge 2$) or $\phi(X) \subseteq \{2, 3\}$. Hence $\phi(x_i) \in \{2, 3\}$ for all $i \in [n]$, and by Claim 5.1(2) every constraint $T_5(x_a, x_b, x_c)$ restricts to $T_{\mathrm{1in3}}(\{2, 3\}; 2, 3)$, so $\phi|_X$ satisfies $\mathcal{I}$. $\square$

---

## 6. Proof of Proposition 4 (Structural Obstructions and Open Frontier)

### 6.1 Proposition 4(a): Symmetry Obstruction for Undirected Graphs

**Proposition 4(a).** Let $H = (A, E_H)$ be a symmetric binary relation ($(x, y) \in E_H \iff (y, x) \in E_H$) containing a vertex $u_0 \in A$ such that $\{u_0\} \times A \subseteq E_H$. Then $H$ admits an idempotent $2$-ary WNU polymorphism (and hence $\mathsf{CSP}(\{H\} \cup \{\{a\} \mid a \in A\}) \in \mathsf{P}$).

*Proof.* By symmetry, both $\{u_0\} \times A \subseteq E_H$ and $A \times \{u_0\} \subseteq E_H$. Define $w : A^2 \to A$ by $w(x, x) := x$ and $w(x, y) := u_0$ for all $x \neq y$. Clearly $w$ is an idempotent commutative binary operation (a $2$-ary WNU). For any $(a, b), (c, d) \in E_H$:
- if $a = c$ and $b = d$, then $(w(a, c), w(b, d)) = (a, b) \in E_H$;
- if $a \neq c$, then $w(a, c) = u_0$ and $(u_0, w(b, d)) \in \{u_0\} \times A \subseteq E_H$;
- if $b \neq d$, then $w(b, d) = u_0$ and $(w(a, c), u_0) \in A \times \{u_0\} \subseteq E_H$.
Thus $w$ preserves $H$. $\square$

### 6.2 Proposition 4(b): Three-Element Algebra Cases for Zhuk's Problem 4

**Proposition 4(b).** Let $\mathbf{A}$ be a finite algebra on $A = \{0, 1, 2\}$ with clone $\mathcal{C} = \mathrm{Clo}(\mathbf{A})$ and no idempotent WNU term operation. If $\mathcal{C}$ satisfies any of the following three conditions, then there exists a finite subset $\Gamma_0 \subseteq \mathrm{Inv}(\mathbf{A})$ such that $\mathsf{SCSP}(\Gamma_0)$ is $\mathsf{NP}$-complete:
1. $\mathcal{C} \subseteq \mathcal{S}_3 = \mathrm{Pol}(N)$ (the Słupecki clone);
2. $\mathcal{C}$ preserves a $2$-element subset $U \subset A$ and every operation in $\mathcal{C}|_U$ is essentially unary;
3. $\mathcal{C}$ preserves a nontrivial equivalence relation $\theta$ on $A$ (with $2$ equivalence classes) and every induced operation in $\mathcal{C}/\theta$ on $A/\theta$ is essentially unary.

*Proof.*
- **Case (1):** $N \in \mathrm{Inv}(\mathcal{S}_3) \subseteq \mathrm{Inv}(\mathbf{A})$, and $\mathsf{SCSP}(\{N\})$ is $\mathsf{NP}$-complete by Zhuk (`arXiv:2003.11764v4`, Theorem 3).
- **Case (2):** Without loss of generality let $U = \{1, 2\}$. Define the ternary relation
  $$
  Q_3(U) := \{(a, b, c) \in \{1, 2\}^3 \mid b = c \implies a = b\} = \{1, 2\}^3 \setminus \{(1, 2, 2), (2, 1, 1)\}.
  $$
  Since $(1, 1, 1), (2, 2, 2) \in Q_3(U)$ and $Q_3(U)$ is invariant under swapping $1 \leftrightarrow 2$, every unary operation $U \to U$ (hence every essentially unary operation on $U$) preserves $Q_3(U)$. Since $\mathcal{C}$ preserves $U$ and $\mathcal{C}|_U$ is essentially unary, $Q_3(U) \in \mathrm{Inv}(\mathbf{A})$.
  Moreover, $Q_3(U)$ is not preserved by $\min$ ($\min((2,2,1),(2,1,2)) = (2,1,1)$), $\max$ ($\max((1,1,2),(1,2,1)) = (1,2,2)$), $\mathrm{maj}$ ($\mathrm{maj}((1,1,2),(1,2,1),(2,2,2)) = (1,2,2)$), or ternary XOR ($(1,1,1) \oplus (1,1,2) \oplus (1,2,1) = (1,2,2)$). By Creignou–Hébrard (1997), $\mathsf{SCSP}_U(\{Q_3(U)\})$ is $\mathsf{NP}$-complete. Reducing $\mathsf{SCSP}_U(\{Q_3(U)\})$ to $\mathsf{SCSP}_A(\{Q_3(U)\})$ is immediate: given an instance $(V, \Phi)$ over $U$ (assuming every variable appears in at least one constraint; isolated variables can be pruned after checking if $V = \emptyset$, or by adding a dummy constraint $Q_3(v, v, v)$ for every $v \in V$, since $(1,1,1),(2,2,2) \in Q_3(U)$!), add one fresh isolated variable $d$. Every variable in $V$ is forced into $U = \{1, 2\}$, so any surjective map $V \cup \{d\} \to \{0, 1, 2\}$ must send $d \mapsto 0$ and map $V$ surjectively onto $U$, and conversely. Thus $\mathsf{SCSP}_A(\{Q_3(U)\})$ is $\mathsf{NP}$-complete.
- **Case (3):** Without loss of generality let $\theta = \{0\}^2 \cup \{1, 2\}^2$ with quotient projection $\pi_\theta : A \to \{0, 1\}$ sending $0 \mapsto 0$ and $1, 2 \mapsto 1$. Define the pullback relation
  $$
  Q_\theta := \{(x, y, z) \in A^3 \mid (\pi_\theta(x), \pi_\theta(y), \pi_\theta(z)) \in Q_3(\{0, 1\})\}.
  $$
  Since $\mathcal{C}$ preserves $\theta$ and $\mathcal{C}/\theta$ consists of essentially unary operations on $\{0, 1\}$, both $\theta$ and $Q_\theta$ belong to $\mathrm{Inv}(\mathbf{A})$. Given an instance $(X, \Phi)$ of $\mathsf{SCSP}_{\{0,1\}}(\{Q_3(\{0, 1\})\})$, construct an instance $(X \sqcup X', \Psi)$ of $\mathsf{SCSP}_A(\{Q_\theta, \theta\})$ by introducing a disjoint copy $X' = \{x' \mid x \in X\}$ and setting
  $$
  \Psi := \bigwedge_{x \in X} \theta(x, x') \;\wedge\; \bigwedge_{Q_3(x,y,z) \in \Phi} Q_\theta(x, y, z).
  $$
  - ($\Rightarrow$) If $\psi : X \to \{0, 1\}$ is a surjective solution of $(X, \Phi)$, set $\phi(x) = \phi(x') = 0$ whenever $\psi(x) = 0$, and $\phi(x) = 1, \phi(x') = 2$ whenever $\psi(x) = 1$. Since $\psi(X) = \{0, 1\}$, we get $\phi(X \sqcup X') = \{0, 1, 2\}$, and all $\theta$ and $Q_\theta$ constraints hold.
  - ($\Leftarrow$) If $\phi : X \sqcup X' \to A$ is a surjective solution of $(X \sqcup X', \Psi)$, define $\psi(x) := \pi_\theta(\phi(x))$ for $x \in X$. Because $\theta(x, x')$ enforces $\pi_\theta(\phi(x')) = \pi_\theta(\phi(x))$ for all $x \in X$, surjectivity of $\phi$ onto $\{0, 1, 2\}$ implies $\psi(X) = \pi_\theta(\phi(X \sqcup X')) = \{0, 1\}$, and each $Q_\theta(x, y, z)$ gives $Q_3(\psi(x), \psi(y), \psi(z))$.
  Hence $\mathsf{SCSP}_A(\{Q_\theta, \theta\})$ is $\mathsf{NP}$-complete. $\square$

*Remark on the remaining Problem 4 frontier on $|A| = 3$:*
Proposition 4(b) isolates the exact obstacle remaining for Zhuk's Problem 4 on a $3$-element domain: clones $\mathcal{C} = \mathrm{Clo}(\mathbf{A})$ with no idempotent WNU that lie outside $\mathcal{S}_3$ and whose non-idempotent operations break every $2$-element subalgebra and $2$-block congruence of $\mathcal{C}^{\mathrm{id}}$ (for example, $\mathcal{C} = \mathrm{Clo}(\{0,1,2\}; f_0, \eta_1, \eta_2, c_1, c_2)$ where $f_0(x,y) = 0$ if $x=0$ or $y=0$ else $x$, $\eta_1(0)=\eta_1(1)=0, \eta_1(2)=2$, $\eta_2(0)=\eta_2(2)=0, \eta_2(1)=1$, $c_1 \equiv 1$, $c_2 \equiv 2$, whose invariant $W_2 = \{0,1,2\}^3 \setminus \{(1,1,0),(1,1,2),(1,2,0),(2,1,0),(2,2,0),(2,2,1)\}$ fails Chen's unary $F$-stability even at $|W| = 1$). Whether such clones admit a finite $\Gamma_0 \subseteq \mathrm{Inv}(\mathbf{A})$ with $\mathsf{SCSP}(\Gamma_0)$ $\mathsf{NP}$-complete remains open.
