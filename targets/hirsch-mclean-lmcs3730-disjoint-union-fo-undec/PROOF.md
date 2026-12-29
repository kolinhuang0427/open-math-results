# Undecidability and Exact Complexity of LMCS 13(2:10) Problem 7.4

- **Problem:** Robin Hirsch and Brett McLean, *"Disjoint-union partial algebras"*, *Logical Methods in Computer Science* **13**(2:10):1–31 (2017; `doi:10.23638/LMCS-13(2:10)2017`, `lmcs:3730`, `arXiv:1612.00252v2`, Section 7, p. 30, **Problem 7.4**):
  > *"Consider the set $\Sigma$ of all first-order $\mathcal{L}(J)$-formulas satisfiable over some disjoint-union partial algebras of sets. Is this language decidable and if so, what is its complexity?"*
- **Answer:** **No — $\Sigma$ is undecidable.** Specifically, $\Sigma$ is **$\Pi^0_1$-complete** (co-r.e.-complete) under computable many-one reductions. Moreover, the finite-model analogue $\Sigma_{\mathrm{fin}}$ (formulas satisfiable over some *finite* disjoint-union partial algebra of sets) is **$\Sigma^0_1$-complete** (r.e.-complete), hence also undecidable. Both completeness results hold unchanged whether or not $\emptyset \in A$ is required, whether or not the empty partial algebra is admitted, whether formulas or only sentences are considered, and (by Proposition 2.9(1) of Hirsch and McLean 2017) for domain-disjoint-union partial algebras of partial functions.

> **Disclaimer:** Not externally peer-reviewed and not formalized in Lean 4.
>
> **Verification note:** The accompanying script `verify.py` is a **finite-check sanity verifier only** (checking the directed-to-simple-graph encoding on all `530` directed graphs on $n = 1, 2, 3$, the graph-to-algebra encoding on `17` simple graphs totaling `1,660` algebra elements, the converse graph extraction on all `68` with-zero and `68` without-zero disjoint-union partial algebras of sets on a $3$-element base set, and Proposition 2.9(1) on $K_3$ and $C_4$). The proof for **all** finite and infinite structures is the complete argument below.

---

## 1. Preliminaries and Exact Definitions

Following Hirsch and McLean (2017, Definitions 2.1, 2.5, and Section 2, p. 6):

- A **disjoint-union partial algebra of sets** $\mathfrak{A} = (A, \mathbin{\dot{\cup}})$ consists of a family of sets $A \subseteq \wp(X)$ (for some base set $X$) closed under the partial operation $\mathbin{\dot{\cup}}$ wherever defined: for all $a, b \in A$, if $a \cap b = \emptyset$, then $a \cup b \in A$. It is a **disjoint-union partial algebra of sets with zero** if additionally $\emptyset \in A$. The paper explicitly allows the empty partial algebra ($A = \emptyset$).
- Let $\mathcal{J}$ denote the isomorphic closure of the class of all disjoint-union partial algebras of sets, and $\mathcal{J}_{\mathrm{fin}}$ the subclass of finite structures in $\mathcal{J}$. Let $\mathcal{J}^0$ and $\mathcal{J}^0_{\mathrm{fin}}$ denote the corresponding subclasses in which $\emptyset \in A$ is required (so every algebra in $\mathcal{J}^0$ is nonempty and contains the unique element $z$ with $J(z, z, z)$).
- The first-order relational language $\mathcal{L}(J)$ consists of equality ($=$) and a single ternary relation symbol $J$ (no function symbols and no constants). A disjoint-union partial algebra of sets $\mathfrak{A} = (A, \mathbin{\dot{\cup}})$ is viewed as an $\mathcal{L}(J)$-structure by setting
  $$J^{\mathfrak{A}}(a, b, c) \iff (a \cap b = \emptyset \text{ and } a \cup b = c).$$
  In every disjoint-union partial algebra of sets $\mathfrak{A}$:
  1. $J^{\mathfrak{A}}(z, z, z) \iff (z \cap z = \emptyset \text{ and } z \cup z = z) \iff z = \emptyset$;
  2. $J^{\mathfrak{A}}(a, b, c) \iff J^{\mathfrak{A}}(b, a, c)$ (symmetry in the first two coordinates).
- A first-order $\mathcal{L}(J)$-formula $\psi$ with free variables $\bar{x} = (x_1, \dots, x_k)$ is **satisfiable** over $\mathfrak{A}$ if there exists a variable assignment $\alpha : \mathrm{Vars} \to A$ with $\mathfrak{A}, \alpha \models \psi$ (equivalently, when $A \neq \emptyset$, $\mathfrak{A} \models \exists x_1 \dots \exists x_k\, \psi$). When $\psi$ is a sentence ($k = 0$), $\psi$ is satisfiable over $\mathfrak{A}$ iff $\mathfrak{A} \models \psi$. (On the empty structure $A = \emptyset$, free variables cannot be assigned; sentences evaluate bottom-up with $\forall x\,\chi \mapsto \top$ and $\exists x\,\chi \mapsto \bot$.)
- Let $\mathcal{L}(R)$ be the first-order language with equality and a single binary relation symbol $R$, and let $\mathcal{L}(E)$ be the first-order language with equality and a single binary relation symbol $E$. A **simple graph** is a nonempty $\mathcal{L}(E)$-structure $G = (V, E)$ in which $E$ is irreflexive ($\forall x\,\neg E(x, x)$) and symmetric ($\forall x\,\forall y\,(E(x, y) \to E(y, x))$). We write edges as unordered pairs $\{u, v\} \in E$ (with $u \neq v$).

We use two classical theorems for $\mathcal{L}(R)$:
- **Church's theorem / reduction to a single binary relation** (Church 1936; Kalmár 1936; see e.g. Börger, Grädel, and Gurevich, *The Classical Decision Problem*, Springer, 1997): the set $\mathrm{SAT}_{\mathrm{gen}}(\mathcal{L}(R))$ of first-order $\mathcal{L}(R)$-sentences satisfiable in some nonempty $\mathcal{L}(R)$-structure is **$\Pi^0_1$-complete** (its complement, validity over nonempty $\mathcal{L}(R)$-structures, is $\Sigma^0_1$-complete).
- **Trakhtenbrot's theorem** (Trakhtenbrot 1950): the set $\mathrm{SAT}_{\mathrm{fin}}(\mathcal{L}(R))$ of first-order $\mathcal{L}(R)$-sentences satisfiable in some nonempty finite $\mathcal{L}(R)$-structure is **$\Sigma^0_1$-complete** (its complement, finite validity, is $\Pi^0_1$-complete).

---

## 2. Lemma 1: Interpreting Arbitrary Binary Relations in Simple Graphs

**Lemma 1.** *There is a computable translation $\theta \mapsto \theta^\dagger$ from first-order $\mathcal{L}(R)$-sentences to first-order $\mathcal{L}(E)$-sentences such that for every $\mathcal{L}(R)$-sentence $\theta$:*
1. *$\theta$ has a nonempty $\mathcal{L}(R)$-model iff $\theta^\dagger$ has a simple graph model;*
2. *$\theta$ has a nonempty finite $\mathcal{L}(R)$-model iff $\theta^\dagger$ has a finite simple graph model.*

*Proof.* By $\alpha$-renaming, assume without loss of generality that $\theta$ uses only variables from $\{v_0, v_1, v_2, \dots\}$, and fix distinct reserved variables $p_0, q_0, r_0, r_1, r_2, r_3, r_4 \notin \{v_i\}$. Define the $\mathcal{L}(E)$-formulas:
$$\mathrm{dom}(p) :\equiv \exists q_0\,\big(E(p, q_0) \land \forall r_0\,(E(q_0, r_0) \to r_0 = p)\big),$$
$$\mathrm{rel}_{=}(p_1, p_2) :\equiv (p_1 = p_2) \land \exists r_1\,\exists r_2\,\big(\neg \mathrm{dom}(r_1) \land \neg \mathrm{dom}(r_2) \land E(p_1, r_1) \land E(p_1, r_2) \land E(r_1, r_2)\big),$$
$$\mathrm{rel}_{\neq}(p_1, p_2) :\equiv (p_1 \neq p_2) \land \exists r_1\,\exists r_2\,\exists r_3\,\exists r_4\,\Big(\bigwedge_{i=1}^4 \neg \mathrm{dom}(r_i) \land E(p_1, r_1) \land E(r_1, r_2) \land E(r_2, p_2) \land E(r_1, r_3) \land E(r_1, r_4) \land E(r_3, r_4)\Big),$$
$$\mathrm{rel}(p_1, p_2) :\equiv \mathrm{rel}_{=}(p_1, p_2) \lor \mathrm{rel}_{\neq}(p_1, p_2).$$
Because $q_0, r_0$ are disjoint from $\{r_1, r_2, r_3, r_4\} \cup \{v_i\}$ and all seven reserved variables are disjoint from $\{v_i\}$, no variable capture occurs when substituting any variable from $\{v_i\} \cup \{r_1, r_2, r_3, r_4\}$ into $\mathrm{dom}(p)$ or any variable from $\{v_i\}$ into $\mathrm{rel}(p_1, p_2)$.

Define $\widetilde{\psi}$ recursively on subformulas $\psi$ of $\theta$:
- $\widetilde{x = y} := (x = y)$, $\widetilde{R(x, y)} := \mathrm{rel}(x, y)$;
- $\widetilde{\cdot}$ commutes with the Boolean connectives $\neg, \land, \lor, \to, \leftrightarrow$;
- $\widetilde{\exists x\,\psi} := \exists x\,(\mathrm{dom}(x) \land \widetilde{\psi})$, $\widetilde{\forall x\,\psi} := \forall x\,(\mathrm{dom}(x) \to \widetilde{\psi})$.

Finally, set $\theta^\dagger := \exists p_0\,\mathrm{dom}(p_0) \land \widetilde{\theta}$. Clearly $\theta \mapsto \theta^\dagger$ is computable.

**($\Leftarrow$)** Suppose $G = (V, E)$ is a simple graph with $G \models \theta^\dagger$. Set
$$W_G := \{u \in V : G \models \mathrm{dom}(u)\}, \qquad R_G := \{(u, v) \in W_G \times W_G : G \models \mathrm{rel}(u, v)\}.$$
Since $G \models \exists p_0\,\mathrm{dom}(p_0)$, $W_G$ is nonempty; if $G$ is finite, then $W_G \subseteq V$ is finite. By a direct structural induction on subformulas $\psi(\bar{x})$ of $\theta$, for every tuple $\bar{u} \in W_G^{|\bar{x}|}$,
$$(W_G, R_G) \models \psi(\bar{u}) \iff G \models \widetilde{\psi}(\bar{u}).$$
(The base cases $x = y$ and $R(x, y)$ hold by definition of $R_G$; Boolean connectives are immediate; the quantifier cases hold because quantification over $W_G$ is precisely relativized quantification via $\mathrm{dom}$.) Since $G \models \widetilde{\theta}$ and $\theta$ is a sentence, $(W_G, R_G) \models \theta$.

**($\Rightarrow$)** Suppose $(W, R)$ is a nonempty $\mathcal{L}(R)$-structure with $(W, R) \models \theta$. Construct a simple graph $G = (V, E)$ whose vertex set $V$ is the disjoint union (realized via distinct integer tags so all pieces are guaranteed pairwise disjoint regardless of set-theoretic representations of $W$) of:
- $W$ (the original elements),
- $\{a_w, a'_w : w \in W\}$ (two pendant leaves per element),
- $\{l_{u,1}, l_{u,2} : (u, u) \in R\}$ (two loop-gadget vertices per self-loop),
- $\{x_{u,v}, y_{u,v}, z_{u,v}, t_{u,v} : (u, v) \in R,\ u \neq v\}$ (four arc-gadget vertices per non-loop pair),

with undirected edge set $E$ given by:
- $\{w, a_w\}$ and $\{w, a'_w\}$ for each $w \in W$;
- $\{u, l_{u,1}\}$, $\{u, l_{u,2}\}$, and $\{l_{u,1}, l_{u,2}\}$ for each $(u, u) \in R$;
- $\{u, x_{u,v}\}$, $\{x_{u,v}, y_{u,v}\}$, $\{x_{u,v}, z_{u,v}\}$, $\{y_{u,v}, z_{u,v}\}$, $\{x_{u,v}, t_{u,v}\}$, and $\{t_{u,v}, v\}$ for each $(u, v) \in R$ with $u \neq v$.

Every edge joins two distinct vertices, so $G$ is a simple graph (irreflexive and symmetric). Since $W \neq \emptyset$, $V$ is nonempty; if $W$ is finite, then
$$|V| = 3|W| + 2|\{(u, u) \in R\}| + 4|\{(u, v) \in R : u \neq v\}| < \infty,$$
so $G$ is finite.

*Claim 1a:* $\{p \in V : G \models \mathrm{dom}(p)\} = W$.
Indeed, $\mathrm{dom}(p)$ states precisely that $p$ has a neighbor of degree $1$.
- Every $w \in W$ has neighbor $a_w$, whose unique neighbor in $G$ is $w$, so $G \models \mathrm{dom}(w)$.
- Every $w \in W$ has at least two distinct neighbors ($a_w$ and $a'_w$), so $\deg_G(w) \ge 2$. Every other vertex has degree $\deg_G(a_w) = \deg_G(a'_w) = 1$, $\deg_G(l_{u,1}) = \deg_G(l_{u,2}) = 2$, $\deg_G(x_{u,v}) = 4$, $\deg_G(y_{u,v}) = \deg_G(z_{u,v}) = 2$, and $\deg_G(t_{u,v}) = 2$.
- For any $p \in V \setminus W$, every neighbor of $p$ lies either in $W$ (degree $\ge 2$) or in $\{l_{u,1}, l_{u,2}, x_{u,v}, y_{u,v}, z_{u,v}, t_{u,v}\}$ (all degree $\ge 2$), since no edge joins two pendant leaves $a_w, a'_w$. Hence no $p \in V \setminus W$ has a degree-$1$ neighbor, so $G \not\models \mathrm{dom}(p)$.

*Claim 1b:* For all $u, v \in W$, $G \models \mathrm{rel}(u, v) \iff (u, v) \in R$.
For any $u \in W$, its non-$W$ neighborhood $N_G(u) \setminus W$ is the disjoint union of $\{a_u, a'_u\}$, $\{l_{u,1}, l_{u,2}\}$ (if $(u, u) \in R$), $\{x_{u,w} : (u, w) \in R,\ w \neq u\}$, and $\{t_{w,u} : (w, u) \in R,\ w \neq u\}$. Distinct gadgets share no vertices in $V \setminus W$ and have no edges between them.
- *Case $u = v$:* Only $\mathrm{rel}_{=}(u, u)$ can hold. If $(u, u) \in R$, taking $r_1 = l_{u,1}, r_2 = l_{u,2} \in V \setminus W$ witnesses $\mathrm{rel}_{=}(u, u)$. Conversely, if $r_1, r_2 \in N_G(u) \setminus W$ are adjacent, then irreflexivity forces $r_1 \neq r_2$, and the only edge in the induced subgraph on $N_G(u) \setminus W$ is $\{l_{u,1}, l_{u,2}\}$ when $(u, u) \in R$ (since $a_u, a'_u$ have no edges in $V \setminus W$, and each non-loop gadget puts only one vertex — $x_{u,w}$ or $t_{w,u}$ — into $N_G(u) \setminus W$). Hence $(u, u) \in R$.
- *Case $u \neq v$:* Only $\mathrm{rel}_{\neq}(u, v)$ can hold. If $(u, v) \in R$, taking $(r_1, r_2, r_3, r_4) = (x_{u,v}, t_{u,v}, y_{u,v}, z_{u,v})$ witnesses $\mathrm{rel}_{\neq}(u, v)$. Conversely, suppose $r_1, r_2, r_3, r_4 \in V \setminus W$ witness $\mathrm{rel}_{\neq}(u, v)$. Then $r_1 \in N_G(u) \setminus W$ has two neighbors $r_3, r_4 \in V \setminus W$ with $\{r_3, r_4\} \in E$; since $E$ is irreflexive, $r_3 \neq r_4$, so $|N_G(r_1) \setminus W| \ge 2$. Checking all elements of $N_G(u) \setminus W$:
  - $|N_G(a_u) \setminus W| = |N_G(a'_u) \setminus W| = 0$;
  - $N_G(l_{u,1}) \setminus W = \{l_{u,2}\}$ and $N_G(l_{u,2}) \setminus W = \{l_{u,1}\}$, each of size $1$;
  - $N_G(t_{w,u}) \setminus W = \{x_{w,u}\}$, of size $1$;
  - $N_G(x_{u,w}) \setminus W = \{y_{u,w}, z_{u,w}, t_{u,w}\}$, of size $3$.
  Hence $r_1 = x_{u,w}$ for some $(u, w) \in R$ with $w \neq u$. Now $r_2 \in N_G(x_{u,w}) \setminus W = \{y_{u,w}, z_{u,w}, t_{u,w}\}$ must satisfy $\{r_2, v\} \in E$ with $v \in W$. Since $N_G(y_{u,w}) \cap W = N_G(z_{u,w}) \cap W = \emptyset$ and $N_G(t_{u,w}) \cap W = \{w\}$, we must have $r_2 = t_{u,w}$ and $v = w$. Therefore $(u, v) \in R$.

By Claims 1a and 1b, the structure $(W_G, R_G)$ extracted from $G$ equals $(W, R)$ identically. Therefore, since $W \neq \emptyset$ and $(W, R) \models \theta$, we obtain $G \models \theta^\dagger$. $\square$

---

## 3. Lemma 2: Interpreting Simple Graphs in Disjoint-Union Partial Algebras of Sets

**Lemma 2.** *There is a computable translation $\varphi \mapsto \varphi^*$ from first-order $\mathcal{L}(E)$-sentences to first-order $\mathcal{L}(J)$-sentences such that for every $\mathcal{L}(E)$-sentence $\varphi$:*
1. *$\varphi$ has a simple graph model iff $\varphi^*$ has a model in $\mathcal{J}$ (equivalently, in $\mathcal{J}^0$, and equivalently, a nonempty model in $\mathcal{J}$);*
2. *$\varphi$ has a finite simple graph model iff $\varphi^*$ has a model in $\mathcal{J}_{\mathrm{fin}}$ (equivalently, in $\mathcal{J}^0_{\mathrm{fin}}$, and equivalently, a nonempty model in $\mathcal{J}_{\mathrm{fin}}$).*

*Proof.* By $\alpha$-renaming, assume without loss of generality that $\varphi$ uses only variables from $\{v_0, v_1, v_2, \dots\}$, and pick distinct reserved variables $u_0, u_1, u_2, u_3, u_4 \notin \{v_i\}$. Define the $\mathcal{L}(J)$-formulas:
$$\mathrm{atom}(x) :\equiv \neg J(x, x, x) \land \forall u_1\,\forall u_2\,\Big(J(u_1, u_2, x) \to \big(J(u_1, u_1, u_1) \lor J(u_2, u_2, u_2)\big)\Big),$$
$$\tilde{E}(x, y) :\equiv (x \neq y) \land \neg \exists u_3\, J(x, y, u_3).$$
Define $\widehat{\psi}$ recursively on subformulas $\psi$ of $\varphi$:
- $\widehat{x = y} := (x = y)$, $\widehat{E(x, y)} := \tilde{E}(x, y)$;
- $\widehat{\cdot}$ commutes with the Boolean connectives $\neg, \land, \lor, \to, \leftrightarrow$;
- $\widehat{\exists x\,\psi} := \exists x\,(\mathrm{atom}(x) \land \widehat{\psi})$, $\widehat{\forall x\,\psi} := \forall x\,(\mathrm{atom}(x) \to \widehat{\psi})$.

Finally, set the $\mathcal{L}(J)$-sentence
$$\varphi^* :\equiv \exists u_0\, J(u_0, u_0, u_0) \land \exists u_4\, \mathrm{atom}(u_4) \land \widehat{\varphi}.$$
Clearly $\varphi \mapsto \varphi^*$ is computable, and no variable capture occurs because $u_0, u_1, u_2, u_3, u_4$ do not occur in $\varphi$. Note also that no empty partial algebra satisfies $\varphi^*$ (since $\exists u_0\, J(u_0, u_0, u_0)$ is false in the empty structure), and every $\mathfrak{A} \in \mathcal{J}$ satisfying $\varphi^*$ contains a zero element (hence belongs to $\mathcal{J}^0$).

**($\Leftarrow$)** Suppose $\mathfrak{A} \in \mathcal{J}$ satisfies $\varphi^*$. Since $\mathcal{L}(J)$-satisfaction is isomorphism-invariant, we may assume $\mathfrak{A} = (A, \mathbin{\dot{\cup}})$ is a concrete disjoint-union partial algebra of sets with $A \subseteq \wp(X)$ for some base set $X$. Define
$$V_{\mathfrak{A}} := \{a \in A : \mathfrak{A} \models \mathrm{atom}(a)\}, \qquad E_{\mathfrak{A}} := \{\{a, b\} \subseteq V_{\mathfrak{A}} : \mathfrak{A} \models \tilde{E}(a, b)\}.$$
- Because $\mathfrak{A} \models \exists u_4\, \mathrm{atom}(u_4)$, $V_{\mathfrak{A}}$ is nonempty.
- Because $\tilde{E}(a, b)$ includes $a \neq b$, $E_{\mathfrak{A}}$ contains no self-loops (is irreflexive).
- Because $J^{\mathfrak{A}}(a, b, c) \iff J^{\mathfrak{A}}(b, a, c)$ in every disjoint-union partial algebra of sets, $\mathfrak{A} \models \tilde{E}(a, b) \iff \mathfrak{A} \models \tilde{E}(b, a)$, so $E_{\mathfrak{A}}$ is well-defined and symmetric.
- If $\mathfrak{A}$ is finite, then $V_{\mathfrak{A}} \subseteq A$ is finite.

Hence $G_{\mathfrak{A}} = (V_{\mathfrak{A}}, E_{\mathfrak{A}})$ is a simple graph (finite if $\mathfrak{A}$ is finite). By structural induction on subformulas $\psi(\bar{x})$ of $\varphi$, for every tuple $\bar{a} \in V_{\mathfrak{A}}^{|\bar{x}|}$,
$$G_{\mathfrak{A}} \models \psi(\bar{a}) \iff \mathfrak{A} \models \widehat{\psi}(\bar{a}).$$
Since $\mathfrak{A} \models \widehat{\varphi}$ and $\varphi$ is a sentence, $G_{\mathfrak{A}} \models \varphi$.

**($\Rightarrow$)** Suppose $G = (V, E)$ is a simple graph (so $V \neq \emptyset$) with $G \models \varphi$. Define the tagged base set
$$X := (\{0\} \times V) \cup (\{1\} \times E).$$
For each vertex $v \in V$, set
$$S_v := \{(0, v)\} \cup \{(1, e) : e \in E,\ v \in e\} \subseteq X.$$
For each finite subset $I \subseteq V$, set $A_I := \bigcup_{v \in I} S_v \subseteq X$ (with $A_\emptyset = \emptyset$). Define
$$A_G := \{A_I : I \subseteq V \text{ is a finite independent set of } G\} \subseteq \wp(X),$$
where $I \subseteq V$ is an independent set of $G$ if no edge $e \in E$ satisfies $e \subseteq I$.

*Claim 2a:* $\mathfrak{A}_G = (A_G, \mathbin{\dot{\cup}})$ is a disjoint-union partial algebra of sets with zero (so $\mathfrak{A}_G \in \mathcal{J}^0 \subseteq \mathcal{J}$), is nonempty, and is finite whenever $G$ is finite.
- $\emptyset = A_\emptyset \in A_G$, so $\mathfrak{A}_G$ contains $\emptyset$ (and is nonempty), giving $\mathfrak{A}_G \models \exists u_0\, J(u_0, u_0, u_0)$.
- Suppose $A_I, A_J \in A_G$ satisfy $A_I \cap A_J = \emptyset$. If some $v \in I \cap J$, then $(0, v) \in S_v \subseteq A_I \cap A_J$, a contradiction; thus $I \cap J = \emptyset$. If some $u \in I$ and $v \in J$ satisfy $e = \{u, v\} \in E$, then $(1, e) \in S_u \cap S_v \subseteq A_I \cap A_J$, a contradiction; thus no edge joins a vertex of $I$ to a vertex of $J$. Since $I$ and $J$ are finite independent sets, $I \cup J$ is a finite independent set of $G$, so $A_I \cup A_J = A_{I \cup J} \in A_G$. Hence $A_G$ is closed under $\mathbin{\dot{\cup}}$ wherever defined.
- If $G$ is finite, then $|A_G| \le 2^{|V|} < \infty$.

*Claim 2b:* The map $I \mapsto A_I$ is injective on finite subsets of $V$.
For any $u, v \in V$, $(0, v) \in S_u \iff u = v$. Hence $I = \{v \in V : (0, v) \in A_I\}$, so $A_I = A_J \implies I = J$.

*Claim 2c:* $\{a \in A_G : \mathfrak{A}_G \models \mathrm{atom}(a)\} = \{A_{\{v\}} : v \in V\}$.
Recall that in $\mathfrak{A}_G$, $J(b, b, b) \iff b = \emptyset = A_\emptyset$.
- If $I = \emptyset$: $A_\emptyset = \emptyset$ fails $\neg J(a, a, a)$.
- If $|I| = 1$, say $I = \{v\}$: $(0, v) \in A_{\{v\}}$, so $A_{\{v\}} \neq \emptyset$, i.e. $\mathfrak{A}_G \models \neg J(A_{\{v\}}, A_{\{v\}}, A_{\{v\}})$. If $A_J, A_K \in A_G$ satisfy $J^{\mathfrak{A}_G}(A_J, A_K, A_{\{v\}})$, then $A_J \cap A_K = \emptyset$ and $A_J \cup A_K = A_{\{v\}}$. Inspecting elements of the form $(0, w)$ gives $J \cap K = \emptyset$ and $J \cup K = \{v\}$, so either $J = \emptyset$ (whence $A_J = \emptyset$ and $J(A_J, A_J, A_J)$) or $K = \emptyset$ (whence $A_K = \emptyset$ and $J(A_K, A_K, A_K)$). Thus $\mathfrak{A}_G \models \mathrm{atom}(A_{\{v\}})$.
- If $|I| \ge 2$ (and $I$ is finite): choose any $v \in I$ and set $J = \{v\}$, $K = I \setminus \{v\}$. Both $J$ and $K$ are nonempty finite independent sets (subsets of the independent set $I$), with $J \cap K = \emptyset$ and no edge between $J$ and $K$. Thus $A_J, A_K \in A_G$, $A_J \neq \emptyset$, $A_K \neq \emptyset$, $A_J \cap A_K = \emptyset$, and $A_J \cup A_K = A_I$, so $J^{\mathfrak{A}_G}(A_J, A_K, A_I)$ holds while both $J(A_J, A_J, A_J)$ and $J(A_K, A_K, A_K)$ fail. Hence $\mathfrak{A}_G \not\models \mathrm{atom}(A_I)$.

*Claim 2d:* The map $v \mapsto A_{\{v\}}$ is a graph isomorphism from $G = (V, E)$ to $G_{\mathfrak{A}_G} = (V_{\mathfrak{A}_G}, E_{\mathfrak{A}_G})$.
By Claims 2b and 2c, $v \mapsto A_{\{v\}}$ is a bijection from $V$ onto $V_{\mathfrak{A}_G}$. For any $u, v \in V$:
- If $u = v$: $\{u, v\} \notin E$ and $\mathfrak{A}_G \not\models \tilde{E}(A_{\{u\}}, A_{\{v\}})$ (since $A_{\{u\}} = A_{\{v\}}$).
- If $u \neq v$ and $e = \{u, v\} \in E$: $(1, e) \in S_u \cap S_v$, so $A_{\{u\}} \cap A_{\{v\}} \neq \emptyset$, hence $\mathfrak{A}_G \models \neg \exists u_3\, J(A_{\{u\}}, A_{\{v\}}, u_3)$ and thus $\mathfrak{A}_G \models \tilde{E}(A_{\{u\}}, A_{\{v\}})$ (since $A_{\{u\}} \neq A_{\{v\}}$ by Claim 2b).
- If $u \neq v$ and $\{u, v\} \notin E$: $S_u \cap S_v = \emptyset$ (every element $(0, w)$ belongs to a unique $S_w$, and any $(1, e) \in S_u \cap S_v$ would satisfy $u, v \in e$ and hence $e = \{u, v\} \in E$, impossible). Moreover, $\{u, v\}$ is a finite independent set of $G$, so $A_{\{u, v\}} \in A_G$ witnesses $J^{\mathfrak{A}_G}(A_{\{u\}}, A_{\{v\}}, A_{\{u, v\}})$. Hence $\mathfrak{A}_G \not\models \tilde{E}(A_{\{u\}}, A_{\{v\}})$.

Since $V \neq \emptyset$, Claim 2c gives $\mathfrak{A}_G \models \exists u_4\, \mathrm{atom}(u_4)$. Since $G_{\mathfrak{A}_G} \cong G \models \varphi$, the structural induction from the ($\Leftarrow$) direction yields $\mathfrak{A}_G \models \widehat{\varphi}$. Combined with $\mathfrak{A}_G \models \exists u_0\, J(u_0, u_0, u_0)$, we obtain $\mathfrak{A}_G \models \varphi^*$. $\square$

---

## 4. Main Theorem: Exact Complexity of Problem 7.4 and Its Variants

**Theorem.** *Let $\Sigma$ be the set of all first-order $\mathcal{L}(J)$-formulas satisfiable over some disjoint-union partial algebra of sets, and let $\Sigma^0$ be the corresponding set when $\emptyset \in A$ is required in every algebra. Let $\Sigma_{\mathrm{fin}}$ and $\Sigma^0_{\mathrm{fin}}$ be the corresponding sets restricted to finite algebras. Then, whether or not the empty partial algebra is included in the class:*
1. *$\Sigma$ and $\Sigma^0$ are **$\Pi^0_1$-complete** (in particular, **undecidable**).*
2. *$\Sigma_{\mathrm{fin}}$ and $\Sigma^0_{\mathrm{fin}}$ are **$\Sigma^0_1$-complete** (in particular, **undecidable**).*
3. *The same completeness results hold if each set is restricted to $\mathcal{L}(J)$-sentences.*

*Proof.*

### Lower bounds
Consider the composed computable map $\theta \mapsto (\theta^\dagger)^*$ from $\mathcal{L}(R)$-sentences to $\mathcal{L}(J)$-sentences. By Lemmas 1 and 2:
- For every $\mathcal{L}(R)$-sentence $\theta$, $\theta \in \mathrm{SAT}_{\mathrm{gen}}(\mathcal{L}(R)) \iff (\theta^\dagger)^* \in \Sigma \iff (\theta^\dagger)^* \in \Sigma^0$ (and since $(\theta^\dagger)^*$ is a sentence falsified by the empty structure, including or excluding the empty partial algebra makes no difference). Since $\mathrm{SAT}_{\mathrm{gen}}(\mathcal{L}(R))$ is $\Pi^0_1$-complete, $\Sigma$ and $\Sigma^0$ (and their sentence restrictions) are **$\Pi^0_1$-hard**.
- For every $\mathcal{L}(R)$-sentence $\theta$, $\theta \in \mathrm{SAT}_{\mathrm{fin}}(\mathcal{L}(R)) \iff (\theta^\dagger)^* \in \Sigma_{\mathrm{fin}} \iff (\theta^\dagger)^* \in \Sigma^0_{\mathrm{fin}}$ (again unaffected by the empty partial algebra). Since $\mathrm{SAT}_{\mathrm{fin}}(\mathcal{L}(R))$ is $\Sigma^0_1$-complete, $\Sigma_{\mathrm{fin}}$ and $\Sigma^0_{\mathrm{fin}}$ (and their sentence restrictions) are **$\Sigma^0_1$-hard**.

### Upper bounds
1. **$\Sigma, \Sigma^0 \in \Pi^0_1$:** By Theorem 4.5 (and Lemma 4.4, pp. 13–14) of Hirsch and McLean (2017), the class $\mathcal{J}$ is axiomatised by the computable set of first-order $\mathcal{L}(J)$-sentences $T_{\mathcal{J}} := \{\rho_n : n < \omega\}$ (where $\rho_0 = \top$, $\mu_0(V, W)$ is a finite conjunction of $\neg\exists c\,J(v, v', c)$ and $v \neq w$, and $\mu_{n+1}, \rho_{n+1}$ are constructed primitive-recursively from $\mu_n$). For $\mathcal{J}^0$, an algebra $\mathfrak{A} \in \mathcal{J}$ is isomorphic to a disjoint-union partial algebra of sets containing $\emptyset$ iff $\mathfrak{A} \models \exists z\, J(z, z, z)$, since under any representation $\theta : \mathfrak{A} \cong \mathfrak{B} \subseteq \wp(X)$ we have $J^{\mathfrak{A}}(z, z, z) \iff z^\theta \cap z^\theta = \emptyset \iff z^\theta = \emptyset$. Thus $\mathcal{J}^0$ is axiomatised by the computable theory $T_{\mathcal{J}^0} := T_{\mathcal{J}} \cup \{\exists z\, J(z, z, z)\}$.

   Given any $\mathcal{L}(J)$-formula $\psi$ with free variables $\bar{x} = (x_1, \dots, x_k)$, let $\overline{\psi} := \exists x_1 \dots \exists x_k\, \psi$ be its existential closure.
   - Over nonempty models (standard classical first-order semantics), $\psi$ is satisfiable in some nonempty $\mathfrak{A} \in \mathcal{J}$ iff $T_{\mathcal{J}} \cup \{\overline{\psi}\}$ is consistent, which by Gödel's completeness theorem holds iff $T_{\mathcal{J}} \not\vdash \neg \overline{\psi}$. Since $T_{\mathcal{J}}$ is computable, the set of proofs from $T_{\mathcal{J}}$ is computably enumerable, so $\{\psi : T_{\mathcal{J}} \vdash \neg \overline{\psi}\}$ is $\Sigma^0_1$, and its complement is **$\Pi^0_1$**.
   - If the empty partial algebra $\emptyset$ is also admitted (note $\emptyset \in \mathcal{J}$, while $\emptyset \notin \mathcal{J}^0$ since $\emptyset$ does not contain $\emptyset$), then for $k \ge 1$ no variable assignment exists on $\emptyset$, while for $k = 0$ (sentences) the condition $\emptyset \models \psi$ is decidable by bottom-up evaluation replacing $\forall x\,\chi \mapsto \top$ and $\exists x\,\chi \mapsto \bot$. The union of a $\Pi^0_1$ set and a decidable set is $\Pi^0_1$.
   - The identical argument with $T_{\mathcal{J}^0}$ yields $\Sigma^0 \in \Pi^0_1$. Restricting to sentences intersects with a decidable set, preserving membership in $\Pi^0_1$.

2. **$\Sigma_{\mathrm{fin}}, \Sigma^0_{\mathrm{fin}} \in \Sigma^0_1$:** Enumerate all finite $\mathcal{L}(J)$-structures $\mathfrak{A}$ on domains $\{0, \dots, n-1\}$ ($n \ge 1$; plus $n = 0$ for $\mathcal{J}$ if empty algebras are allowed). For each candidate $\mathfrak{A}$:
   - Test whether $\mathfrak{A} \in \mathcal{J}$ (decidable, indeed in **NP**, by Theorem 7.1, p. 29, or directly by testing Lemma 4.2 on all subsets $U \subseteq \{0, \dots, n-1\}$; for $\mathcal{J}^0$, also test $\exists z \in A\, J^{\mathfrak{A}}(z, z, z)$).
   - Test whether there exists an assignment $\alpha : \mathrm{FV}(\psi) \to A$ with $\mathfrak{A}, \alpha \models \psi$ (decidable by finite search over $A^{|\mathrm{FV}(\psi)|}$ and recursive evaluation over the finite domain $A$).
   Accept iff some finite $\mathfrak{A}$ passes both checks. This semi-decision procedure puts $\Sigma_{\mathrm{fin}}$ and $\Sigma^0_{\mathrm{fin}}$ (and their sentence restrictions) in **$\Sigma^0_1$**. $\square$

---

## 5. Remark: Partial Functions and Domain-Disjoint Union

By Proposition 2.9(1) of Hirsch and McLean (2017, p. 5), a partial algebra is $\mathbin{\dot{\cup}}$-representable by sets iff it is $\mathbin{\dot{\frown}}$-representable by partial functions (under the exact same ternary relation $J(a, b, c) \iff a \mathbin{\dot{\frown}} b = c$). Thus the exact same $\Pi^0_1$-completeness (arbitrary models) and $\Sigma^0_1$-completeness (finite models) hold for first-order $\mathcal{L}(J)$-satisfiability over domain-disjoint-union partial algebras of partial functions (with or without requiring $\emptyset \in A$).

*(Note also that the dual validity problem — formulas valid in all disjoint-union partial algebras of sets — is $\Sigma^0_1$-complete for arbitrary algebras and $\Pi^0_1$-complete for finite algebras, and we do not address the variant in which $\emptyset \in A$ is strictly forbidden.)*

## References

- E. Börger, E. Grädel, and Y. Gurevich, *The Classical Decision Problem*, Springer, 1997.
- A. Church, *A note on the Entscheidungsproblem*, J. Symbolic Logic **1**(1):40–41, 1936 (and correction, **1**(3):101–102, 1936).
- R. Hirsch and B. McLean, *Disjoint-union partial algebras*, Logical Methods in Computer Science **13**(2:10):1–31, 2017 (`doi:10.23638/LMCS-13(2:10)2017`, `arXiv:1612.00252v2`).
- L. Kalmár, *Zurückführung des Entscheidungsproblems auf den Fall von Formeln mit einer einzigen, binären, Funktionsvariablen*, Compositio Mathematica **4**:137–144, 1936.
- B. A. Trakhtenbrot, *Impossibility of an algorithm for the decision problem in finite classes*, Dokl. Akad. Nauk SSSR **70**:569–572, 1950 (AMS Transl., Ser. 2, **23**:1–5, 1963).
