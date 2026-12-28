# Polynomial-Time Type Inference and Single Principal Type Scheme for Propositional Dual Light Affine Logic

**Target:** `targets/atassi-baillot-terui-lmcs2007-propositional-dlal-inference`  
**Source:** Vincent Atassi, Patrick Baillot, and Kazushige Terui, *Verification of Ptime Reducibility for System F Terms: Type Inference in Dual Light Affine Logic*, *Logical Methods in Computer Science* **3**(4:10), 2007, pp. 1–32 (`doi:10.2168/LMCS-3(4:10)2007`, `arXiv:0710.1153v2`, `lmcs:1234`; published `2007-11-15`), §8 pp. 30–31.

**Verbatim open problem (§8, pp. 30–31):**
> *"However, the bound on this procedure given by Theorem 5.5 is polynomial w.r.t. the size of the principal simple type derivation of $t$, and not w.r.t. the size $|t|$ of the untyped term $t$ itself.*
> *Still, we strongly believe that our method can be adapted in order to give an algorithm performing type inference in propositional DLAL for an untyped term $t$ in time polynomial in $|t|$. ... We also believe that in this way we would obtain a notion of principal propositional DLAL type. This would be analogous to the work of [CRdR03] for EAL, but could give a single principal type scheme instead of a finite family of principal type schemes.*
> *... The case of polynomial time type inference for propositional DLAL is left for future work."*

---

## Main Results

Let $t$ be an arbitrary untyped $\lambda$-term (closed or with free variables) of structural size $|t|$.

1. **Theorem 1 (Completeness of the principal simple-type derivation).** $t$ is typable in propositional $\mathrm{DLAL}$ (with some context $\Gamma; \Delta$ and type $A$) if and only if its principal simple-type derivation $\pi_0$ admits a well-structured regular decoration $\hat{t}$ in the sense of Theorem 3.6 (`lmcs1234.pdf` p. 14). *(Proved self-containedly via a structural stripping map $\mathrm{strip}_T$, without relying on external citation `[Bai04]`.)*
2. **Theorem 2 (Exact DAG-collapsed constraint system $\mathrm{Const}_{\mathrm{DAG}}(t)$).** Given a simply-typable term $t$, let $G = (V, \ell, r)$ be the minimal shared acyclic DAG of its principal simple-type derivation $\pi_0$ (computed in polynomial time via first-order DAG unification with occurs check). We define a shared constraint system $\mathrm{Const}_{\mathrm{DAG}}(t)$ with at most $6|t| + |V_t|$ parameters (actually $\le 7|t|$ including prefix-sum door variables $d_u$), $O(|t|^2)$ constraints, every constraint having at most $3$ nonzero entries, coefficients in $\{-1, 0, +1\}$, and right-hand sides in $\{0, 1\}$ (total encoding size $O(|t|^2 \log |t|)$ bits). We prove:
   - $\mathrm{Const}_{\mathrm{DAG}}(t)$ is solvable (in $\{0,1\} \times \mathbb{Z}$) if and only if $t$ is typable in propositional $\mathrm{DLAL}$ (equivalently, if and only if the potentially exponentially larger unshared system $\mathrm{Const}(M)$ of `lmcs1234.pdf` §4 is solvable).
3. **Theorem 3 (`PTIME` algorithm).** There is a deterministic algorithm running in time **polynomial in $|t|$** that decides whether an untyped $\lambda$-term $t$ is typable in propositional $\mathrm{DLAL}$ and, if so, outputs the **succinct (binary-exponent)** representation of a concrete regular decoration $\tilde{t}$ ($O(|t|)$ AST nodes annotated with $\mathrm{poly}(|t|)$-bit binary integer door counts) together with a succinct shared-DAG representation ($O(|t|)$ DAG nodes annotated with $\mathrm{poly}(|t|)$-bit binary integer modality counts; total output size $\mathrm{poly}(|t|)$ bits) of a valid propositional $\mathrm{DLAL}$ typing judgement $\Gamma; \Delta \vdash_{\mathrm{DLAL}} t : A$.
4. **Corollary 4 (Single principal propositional $\mathrm{DLAL}$ type scheme).** For every simply-typable term $t$, the tuple
   $$\mathcal{S}(t) := \bigl(G,\; \tau(t),\; \mathrm{out\_c}(t),\; \{x \mapsto (b_x, c_x, \tau(x))\}_{x \in \mathrm{FV}(t)},\; \mathrm{Const}_{\mathrm{DAG}}(t)\bigr)$$
   has size $O(|t|^2)$, is computable in time polynomial in $|t|$, and is a **single** principal propositional $\mathrm{DLAL}$ type scheme: a propositional $\mathrm{DLAL}$ judgement $\Gamma; \Delta \vdash_{\mathrm{DLAL}} t : A$ with $\mathrm{dom}(\Gamma \cup \Delta) = \mathrm{FV}(t)$ is derivable if and only if it is obtained from $\mathcal{S}(t)$ by choosing an admissible integer-boolean solution $\varphi$ of $\mathrm{Const}_{\mathrm{DAG}}(t)$ and a uniform substitution $\sigma$ mapping each variable node $\alpha \in V$ to a non-$\S$ linear propositional $\mathrm{DLAL}^\star$ type $G_\alpha$. (Arbitrary derivable judgements with unused variables outside $\mathrm{FV}(t)$ are obtained by applying `(Weak)`.)

---

## 1. Preliminaries and Syntax

We follow `lmcs1234.pdf` §§2–4 restricted to the propositional (quantifier-free) fragment. Propositional $\mathrm{DLAL}$ types are given by
$$A, B ::= \alpha \mid A \multimap B \mid A \Rightarrow B \mid \S A,$$
and propositional $\mathrm{DLAL}^\star$ types are given by
$$A ::= \alpha \mid D \multimap A \mid \S A, \qquad D ::= A \mid !A.$$
The translation $(-)^\star$ maps $(A \Rightarrow B)^\star = !A^\star \multimap B^\star$ and commutes with $\multimap$ and $\S$; note that $(-)^\star$ is a bijection between propositional $\mathrm{DLAL}$ types and linear propositional $\mathrm{DLAL}^\star$ types. Recall that $D^\circ := \S A$ if $D = !A$, and $D^\circ := D$ otherwise. The erasure map $(-)^{-}$ forgets $\S$ and $!$ and turns $\multimap, \Rightarrow$ into $\to$.

An untyped $\lambda$-term $t$ is generated by $t ::= x \mid \lambda x. t_1 \mid (t_1) t_2$. We alpha-rename all bound variables uniquely (distinct from each other and from all free variables $\mathrm{FV}(t)$) and index every subterm occurrence $u$ of $t$ by a distinct node ID $i \in \{1, \dots, |V_t|\}$, where $|V_t| = |t|$ is the number of AST nodes of $t$. For each subterm occurrence $u$, write $u = x$, $u = \lambda x. t_1$, or $u = (t_1) t_2$, and write $\mathrm{var}(t)$ for the set of all bound and free variables of $t$ ($|\mathrm{var}(t)| \le |t|$).

Because propositional $\mathrm{DLAL}$ has no $\Lambda\alpha$ or $(t)B$ constructs, the eigenvariable condition (Local typing (iii)) and the $\Lambda$-scope condition of `lmcs1234.pdf` §3 are vacuous. Thus Theorem 3.6 (`lmcs1234.pdf` p. 14) specializes to:

> **Specialization of Theorem 3.6.** *A propositional judgement $x_1 : A_1, \dots, x_m : A_m;\; y_1 : B_1, \dots, y_n : B_n \vdash_{\mathrm{DLAL}} t : C$ is derivable if and only if there exists a regular pseudo-term $\tilde{t}$ erasing to $t$, with output type $C^\star$ and free variables $x_1^{!A_1^\star}, \dots, x_m^{!A_m^\star}, y_1^{B_1^\star}, \dots, y_n^{B_n^\star}$, satisfying Local typing (i)–(ii), Bracketing, and Bang.*

*(Regularity means $\tilde{t}$ is generated by $w ::= x^D \mid \lambda x^D. s \mid (s) s$ and $s ::= \S^m w$ with $m \in \mathbb{Z}$, where $\S^m$ denotes $m$ copies of $\S$ if $m \ge 0$ and $-m$ copies of $\bar\S$ if $m < 0$.)*

---

## 2. Proof of Theorem 1 (Completeness of Principal Simple Types)

Let $t$ be an untyped $\lambda$-term. Suppose $\Gamma; \Delta \vdash_{\mathrm{DLAL}} t : C$ is derivable in propositional $\mathrm{DLAL}$, erasing to a simple-type derivation $\pi : \Gamma^- \vdash_{\mathrm{STLC}} t : C^-$. In particular, $t$ is simply typable, so it admits a principal simple-type derivation $\pi_0$, and there exists a simple-type substitution $\sigma$ mapping each type variable $\alpha$ occurring in $\pi_0$ to a simple type $\sigma(\alpha)$ such that $\pi = \sigma(\pi_0)$. That is, every subterm occurrence $u$ of $t$ has simple type $\sigma(\tau_0(u))$ in $\pi$, and every variable $x \in \mathrm{var}(t)$ has simple type $\sigma(\tau_0(x))$ in $\pi$.

By the Specialization of Theorem 3.6, $\Gamma; \Delta \vdash_{\mathrm{DLAL}} t : C$ corresponds to a well-structured regular pseudo-term $\tilde{t}$ erasing to $t$, where every subterm $s$ of $\tilde{t}$ has a linear $\mathrm{DLAL}^\star$ output type $A_s$ and every variable $x \in \mathrm{var}(t)$ has a $\mathrm{DLAL}^\star$ binding type $D_x$ with $D_x^- = \sigma(\tau_0(x))$.

Every linear propositional $\mathrm{DLAL}^\star$ type $A$ decomposes uniquely as $A = \S^k G$ with $k \ge 0$ and $G$ non-$\S$ (either an atom or $D_1 \multimap A_2$); every bang propositional $\mathrm{DLAL}^\star$ type $D$ is either linear ($\S^k G$, $k \ge 0$) or of the form $!\S^{k-1} G$ ($k \ge 1$) with $G$ non-$\S$. For each simple type $T$ occurring in $\pi_0$, define a map $\mathrm{strip}_T$ sending any propositional $\mathrm{DLAL}^\star$ type $E$ with $E^- = \sigma(T)$ to one with erasure $T$ by structural recursion on $T$:
- **Base case $T = \alpha$ (type variable):**
  $$\mathrm{strip}_\alpha(\S^k G) := \S^k \alpha \quad (k \ge 0), \qquad \mathrm{strip}_\alpha(!\S^{k-1} G) := !\S^{k-1} \alpha \quad (k \ge 1).$$
- **Inductive case $T = T_1 \to T_2$:** Since $G^- = \sigma(T_1) \to \sigma(T_2)$, $G$ must be $D_1 \multimap A_2$ with $D_1^- = \sigma(T_1)$ and $A_2^- = \sigma(T_2)$; set
  $$\mathrm{strip}_{T_1 \to T_2}(\S^k (D_1 \multimap A_2)) := \S^k \bigl(\mathrm{strip}_{T_1}(D_1) \multimap \mathrm{strip}_{T_2}(A_2)\bigr),$$
  $$\mathrm{strip}_{T_1 \to T_2}(!\S^{k-1} (D_1 \multimap A_2)) := !\S^{k-1} \bigl(\mathrm{strip}_{T_1}(D_1) \multimap \mathrm{strip}_{T_2}(A_2)\bigr).$$

We verify the exact structural properties of $\mathrm{strip}_T$ (each by immediate case check on $T$):
1. **Erasure:** $(\mathrm{strip}_T(E))^- = T$.
2. **Linearity/bang preservation:** $\mathrm{strip}_T(E)$ is a bang type ($!(-)$) iff $E$ is a bang type.
3. **Commutation with $(-)^\circ$:** For $D = \S^k G$, $\mathrm{strip}_T(D^\circ) = \mathrm{strip}_T(D) = (\mathrm{strip}_T(D))^\circ$. For $D = !\S^{k-1} G$ ($k \ge 1$), $D^\circ = \S^k G$, so $\mathrm{strip}_\alpha(D^\circ) = \S^k \alpha = (!\S^{k-1}\alpha)^\circ = (\mathrm{strip}_\alpha(D))^\circ$, and similarly for $T = T_1 \to T_2$.
4. **Commutation with $\S$ and $\bar\S$:** $\mathrm{strip}_T(\S A) = \S\,\mathrm{strip}_T(A)$ (incrementing $k$ by $1$), and if $A = \S A'$, then $\mathrm{strip}_T(A) = \S\,\mathrm{strip}_T(A')$ (decrementing $k$ by $1$).

Now obtain $\hat{t}$ from $\tilde{t}$ by leaving all term constructors and all $\S, \bar\S$ doors untouched, replacing each variable annotation $x^D$ by $x^{\mathrm{strip}_{\tau_0(x)}(D)}$, and replacing each subterm output type $A_s$ by $\mathrm{strip}_{\tau_0(s)}(A_s)$ (note that $\S$ and $\bar\S$ do not change the underlying simple type). Then:
- **Local typing (i):** Holds at every rule by properties (3) and (4) and functoriality of $\mathrm{strip}_{T_1 \to T_2}$ on $\multimap$: at an application $(s_1) s_2$ with $\tau_0(s_1) = T_2 \to T$, $\tau_0(s_2) = T_2$, $s_1 : D_1 \multimap A_2$, $s_2 : A_2'$, and $D_1^\circ = A_2'$, we have $\mathrm{strip}_{T_2}(A_2') = \mathrm{strip}_{T_2}(D_1^\circ) = (\mathrm{strip}_{T_2}(D_1))^\circ$.
- **Local typing (ii), Regularity, Bracketing, and Bang:** Depend only on the term structure, the $\S/\bar\S$ doors, and which types are bang types; all are preserved verbatim by property (2).

Hence $\hat{t}$ is a well-structured regular decoration of $\pi_0$. The converse is immediate since any decoration of $\pi_0$ is already a propositional $\mathrm{DLAL}$ derivation of $t$. $\square$

---

## 3. Shared Simple-Type DAG and Constraint System $\mathrm{Const}_{\mathrm{DAG}}(t)$

### 3.1. Step 0: Polynomial-Time Shared Simple-Type DAG

Using standard union-find first-order DAG unification with an explicit DFS cycle check (occurs check):
1. Allocate a fresh `VAR` node for every $x \in \mathrm{var}(t)$ (call it $v_x$) and every subterm occurrence $u$ of $t$ (call it $v_u$).
2. For each variable occurrence $u = x$, unify $v_u$ with $v_x$.
3. For each abstraction $u = \lambda x. t_1$, allocate an `ARR` node $\mathrm{arr}(v_x, v_{t_1})$ and unify $v_u$ with it.
4. For each application $u = (t_1) t_2$, allocate an `ARR` node $\mathrm{arr}(v_{t_2}, v_u)$ and unify $v_{t_1}$ with it.

Whenever two `ARR` nodes $\mathrm{arr}(a_1, b_1)$ and $\mathrm{arr}(a_2, b_2)$ are unified, merge their equivalence classes and push $(a_1, a_2)$ and $(b_1, b_2)$ onto the unification worklist; after the worklist finishes (or at each step), verify acyclicity via 3-color DFS on representative nodes.

*Size and correctness:* The total number of allocated nodes is at most $3|t|$ (at most $|t|$ variables, $|t|$ subterms, and $|t|$ fresh `ARR` nodes). Every equivalence-class merge strictly decreases the number of classes, so the worklist pushes at most $2|t|$ child pairs. Running time is polynomial in $|t|$ (in fact $O(|t|^2)$ even with naive DFS cycle checks). If unification fails (cycle detected), then $t$ is not simply typable and therefore not typable in propositional $\mathrm{DLAL}$.

Otherwise, let $G = (V, \ell, r)$ be the resulting acyclic DAG of class representatives, where each $v \in V$ is either a `VAR` node (labeled with a distinct atom $\alpha_v$) or an `ARR` node with children $\ell(v), r(v) \in V$. Denote by $\tau(u) \in V$ and $\tau(x) \in V$ the representatives of $v_u$ and $v_x$. Unfolding $\tau(u)$ yields the exact principal simple type $\tau_0(u)$ of $u$ in $\pi_0$. Note $|V| \le 3|t|$ and $|V_{\mathrm{arr}}| \le |t|$.

### 3.2. Parameters of $\mathrm{Const}_{\mathrm{DAG}}(t)$

Introduce the following parameters (boolean parameters range over $\{0, 1\}$, integer parameters over $\mathbb{Z}$):
- **Shared DAG arrow parameters:** For each `ARR` node $v \in V_{\mathrm{arr}}$, introduce one boolean parameter $b^{\mathrm{dom}}_v$ and two integer parameters $c^{\mathrm{dom}}_v, c^{\mathrm{cod}}_v$ (at most $3|t|$ parameters).
- **Variable binding parameters:** For each $x \in \mathrm{var}(t)$, introduce one boolean parameter $b_x$ and one integer parameter $c_x$ (at most $2|t|$ parameters).
- **Term door and prefix-sum parameters:** For each subterm occurrence $u$ of $t$ (with ID $i$), introduce two integer parameters $m_u$ (the door count in $\S^{m_u} u_0$) and $d_u$ (the cumulative door sum from the root of $t$ through $m_u$, inclusive; $2|t|$ parameters).

Total parameter count: $\le 7|t|$ (linear in $|t|$). *(Without the auxiliary $d_u$ variables, the parameter count is $\le 5|t|$; keeping $d_u$ keeps every constraint sparse with $\le 3$ nonzero entries and total bit-length $O(|t|^2 \log |t|)$.)*

### 3.3. Constraints of $\mathrm{Const}_{\mathrm{DAG}}(t)$

We partition $\mathrm{Const}_{\mathrm{DAG}}(t) = \mathrm{Const}_{\mathrm{DAG}}^b(t) \sqcup \mathrm{Const}_{\mathrm{DAG}}^i(t) \sqcup \mathrm{Const}_{\mathrm{DAG}}^m(t)$:

1. **Admissibility ($\mathrm{Adm}$):**
   - For each $v \in V_{\mathrm{arr}}$: $c^{\mathrm{dom}}_v \ge 0$, $c^{\mathrm{cod}}_v \ge 0$, and $(b^{\mathrm{dom}}_v = 1 \Rightarrow c^{\mathrm{dom}}_v \ge 1)$.
   - For each $x \in \mathrm{var}(t)$: $c_x \ge 0$ and $(b_x = 1 \Rightarrow c_x \ge 1)$.

2. **Prefix-sum door definitions ($\mathrm{Pref}$):**
   - For the root node $r_0$ of $t$: $d_{r_0} - m_{r_0} = 0$.
   - For every child subterm $w$ of a parent subterm $u$: $d_w - d_u - m_w = 0$.

   *(Hence for any ancestor $p$ of $w$ and the parent $\mathrm{par}(p)$ of $p$, $d_w - d_{\mathrm{par}(p)}$ equals the sum of door parameters $m_s$ along the path from $p$ (inclusive) to $w$ (inclusive), i.e., $s(\mathrm{doors}(p, w_0))$; taking $d_{\mathrm{par}(r_0)} := 0$ handles the root.)*

3. **Shared Local typing ($\mathrm{Ltype}_{\mathrm{DAG}}$):** Define the linear expression $\mathrm{out\_c}(u)$ inductively (actually locally, at most 2 terms!) and emit:
   - If $u = x$: $\mathrm{out\_c}(u) := m_u + c_x$; emit $m_u + c_x \ge 0$.
   - If $u = \lambda x. t_1$ (with $v := \tau(u) \in V_{\mathrm{arr}}$): $\mathrm{out\_c}(u) := m_u$; emit
     $$m_u \ge 0, \qquad b_x = b^{\mathrm{dom}}_v, \qquad c_x - c^{\mathrm{dom}}_v = 0, \qquad \mathrm{out\_c}(t_1) - c^{\mathrm{cod}}_v = 0.$$
     If $x$ occurs at least twice in $t_1$, emit $b_x = 1$.
   - If $u = (t_1) t_2$ (with $v_1 := \tau(t_1) \in V_{\mathrm{arr}}$): $\mathrm{out\_c}(u) := m_u + c^{\mathrm{cod}}_{v_1}$; emit
     $$\mathrm{out\_c}(t_1) = 0, \qquad c^{\mathrm{dom}}_{v_1} - \mathrm{out\_c}(t_2) = 0, \qquad m_u + c^{\mathrm{cod}}_{v_1} \ge 0.$$
   - For each free variable $x \in \mathrm{FV}(t)$ occurring at least twice in $t$: emit $b_x = 1$.

   *(Notice every equation in $\mathrm{Ltype}_{\mathrm{DAG}}$ has at most $3$ nonzero entries! Indeed, $\mathrm{out\_c}(w)$ is either $m_w$ or $m_w + c_y$ or $m_w + c^{\mathrm{cod}}_{v'}$, so $\mathrm{out\_c}(t_1) - c^{\mathrm{cod}}_v$ and $c^{\mathrm{dom}}_{v_1} - \mathrm{out\_c}(t_2)$ each have at most $3$ terms, all coefficients in $\{-1, 0, +1\}$.)*

4. **Bracketing ($\mathrm{Bracket}$):** Identical to `lmcs1234.pdf` §4.3 (p. 19), expressed via $d_u$:
   - *(i)* For each free variable occurrence $u = x$ of $x \in \mathrm{FV}(t)$: emit $d_a \ge 0$ for every ancestor $a$ of $u$ (including $u$), and $d_u = 0$.
   - *(ii.a)* For each abstraction occurrence $u = \lambda x. t_1$: emit $d_a \ge 0$ for every ancestor $a$ of $u$ (including $u$).
   - *(ii.b)* For each abstraction occurrence $u = \lambda x. t_1$ and each occurrence $w = x$ of $x$ inside $t_1$: emit $d_a - d_u \ge 0$ for every strict descendant $a$ of $u$ on the path to $w$ (including $w$), and $d_w - d_u = 0$.

5. **Bang ($\mathrm{Bang}$):** Identical to `lmcs1234.pdf` §4.3 (p. 19) and Lemma 3.3 (p. 12), expressed via $d_u$. For each application occurrence $u = (t_1) t_2$, let $b := b^{\mathrm{dom}}_{\tau(t_1)}$ be the critical parameter of the bang subterm $t_2$ (whose parent is $u$, so the cumulative door sum before $m_{t_2}$ is $d_u$):
   - If $t_2$ contains $\ge 2$ occurrences of variables free in $t_2$: emit $b = 0$.
   - If $t_2$ contains exactly $1$ occurrence $w_x$ of a variable $x$ free in $t_2$: emit
     $$b = 1 \Rightarrow b_x = 1, \qquad b = 1 \Rightarrow d_{w_x} - d_u = 0,$$
     and, if $t_2$ is not a bare variable node (i.e., $t_2 = \S^{m_{t_2}} u_0$ with $u_0 \notin \mathrm{var}(t)$), for every subterm occurrence $s$ inside $t_2$ (with parent $p_s$):
     - if $s \neq t_2$, emit $b = 1 \Rightarrow d_{p_s} - d_u \ge 1$ (covering the wrapper subterm $\S^{m_s} s_0$);
     - if $s \neq w_x$, emit $b = 1 \Rightarrow d_s - d_u \ge 1$ (covering the body subterm $s_0$).
   - If $t_2$ contains $0$ occurrences of variables free in $t_2$: if $t_2$ is not a bare variable node, emit $b = 1 \Rightarrow d_{p_s} - d_u \ge 1$ (for $s \neq t_2$) and $b = 1 \Rightarrow d_s - d_u \ge 1$ (for all $s$ in $t_2$).

   *(Exact check on the edge case $t_2 = \S^{m_{t_2}} x$: here $t_2$ is a bare variable node, so the only constraint is $b = 1 \Rightarrow b_x = 1$ and $b = 1 \Rightarrow m_{t_2} = 0$, matching Lemma 3.3 and `Proof of Theorem 3.6` p. 15: "$t''$ is either the variable $x_i$ or of the form $\S u$." For $t_2 = \S^{m_{t_2}} (\lambda y. \S^{m_y} x)$ with $x$ free and $y$ bound: $s = t_2$ gives $m_{t_2} \ge 1$; $s = w_x$ gives $s \neq t_2 \implies m_{t_2} \ge 1$ and $d_{w_x} - d_u = m_{t_2} + m_y = 0$, forcing $m_{t_2} \ge 1, m_y = -m_{t_2} \le -1$, i.e., $\S(\lambda y. \bar\S x)$!)*

**Classification of constraints:**
- $\mathrm{Const}_{\mathrm{DAG}}^b(t)$: $b_1 = b_2$, $b = 1$, $b = 0$, $b = 1 \Rightarrow b' = 1$.
- $\mathrm{Const}_{\mathrm{DAG}}^i(t)$: linear equations $a^T z = 0$ and inequalities $a^T z \ge 0$ with $a \in \{-1, 0, 1\}^n$, $\|a\|_0 \le 3$.
- $\mathrm{Const}_{\mathrm{DAG}}^m(t)$: $b = 1 \Rightarrow a^T z = 0$ and $b = 1 \Rightarrow a^T z \ge 1$ with $a \in \{-1, 0, 1\}^n$, $\|a\|_0 \le 2$.

**Size bound:** $|\mathrm{Adm}| \le 3|V_{\mathrm{arr}}| + 2|t| \le 5|t|$; $|\mathrm{Pref}| = |t|$; $|\mathrm{Ltype}_{\mathrm{DAG}}| \le 5|t|$; $|\mathrm{Bracket}| \le 2|t|^2$; $|\mathrm{Bang}| \le 2|t|^2$. Every constraint has $\le 3$ nonzero entries, coefficients in $\{-1, 0, 1\}$, and RHS in $\{0, 1\}$ over $\le 7|t|$ parameters. Hence $\mathrm{Const}_{\mathrm{DAG}}(t)$ is constructed in time $O(|t|^2)$ and has encoding size $O(|t|^2 \log |t|)$ bits.

---

## 4. Proofs of Theorem 2, Theorem 3, and Corollary 4

### Proof of Theorem 2

**($\Rightarrow$) Completeness.** Suppose $t$ is typable in propositional $\mathrm{DLAL}$. By Theorem 1, its principal simple-type derivation $\pi_0$ admits a well-structured regular decoration $\hat{t}$. For each subterm occurrence $u$ of $t$, write $\hat{t}_u = \S^{\mu_u} w_u$ ($\mu_u \in \mathbb{Z}$, $w_u$ non-$\S$) with linear $\mathrm{DLAL}^\star$ output type $\S^{\kappa_u} G_u$ ($G_u$ non-$\S$, $\kappa_u \ge 0$). For each $x \in \mathrm{var}(t)$, write its binding type in $\hat{t}$ as $\S^{\beta_x, \kappa_x} H_x$ (meaning $\S^{\kappa_x} H_x$ if $\beta_x = 0$, and $!\S^{\kappa_x - 1} H_x$ with $\kappa_x \ge 1$ if $\beta_x = 1$; $H_x$ non-$\S$, $\kappa_x \ge 0$).

**Key Claim (Uniqueness of non-$\S$ body per DAG class).** *For any well-structured regular pseudo-term $\tilde{t}$ erasing to $t$ (in particular, $\hat{t}$), define a relation $\approx$ on all simple-type node pointers created during Step 0 (`v_u`, `v_x`, and `arr` nodes) as the equivalence relation generated by Step 0's unifications. For every node pointer $p$, define its associated non-$\S$ linear $\mathrm{DLAL}^\star$ type $\mathcal{G}(p)$ by: $\mathcal{G}(v_u) := G_u$, $\mathcal{G}(v_x) := H_x$, and $\mathcal{G}(\mathrm{arr}(a, b)) := (\S^{\beta_a, \kappa_a} \mathcal{G}(a)) \multimap (\S^{\kappa_b} \mathcal{G}(b))$ (where for the `arr` nodes created at $\lambda x. t_1$ and $(t_1) t_2$, we assign the concrete domain/codomain modalities of $\tilde{t}_{\lambda x. t_1}$ and $\tilde{t}_{t_1}$ respectively). Then $p \approx q \implies \mathcal{G}(p) = \mathcal{G}(q)$ (and when both are arrows, their domain $(\beta, \kappa)$ and codomain $\kappa$ agree identically).*

*Proof of Key Claim.* Every generator of $\approx$ preserves $\mathcal{G}$:
1. For a variable occurrence $u = x$: $\hat{t}_u = \S^{\mu_u} x$ has output type $\S^{\mu_u + \kappa_x} H_x$, so $G_u = H_x$, i.e. $\mathcal{G}(v_u) = \mathcal{G}(v_x)$.
2. For an abstraction $u = \lambda x. t_1$: the output type of $\lambda x. \hat{t}_{t_1}$ is $(\S^{\beta_x, \kappa_x} H_x) \multimap (\S^{\kappa_{t_1}} G_{t_1})$, and wrapping in $\S^{\mu_u}$ does not change the non-$\S$ body $G_u$; thus $\mathcal{G}(v_u) = \mathcal{G}(\mathrm{arr}(v_x, v_{t_1}))$ with exact domain $(\beta_x, \kappa_x)$ and codomain $\kappa_{t_1}$.
3. For an application $u = (t_1) t_2$: Local typing (i) requires $w_{t_1}$ to have output type $\S^0 (D \multimap B)$ (so $\kappa_{t_1} = 0$ and $G_{t_1} = D \multimap B$), where $D = \S^{\beta, \kappa} G_D$ satisfies $D^\circ = \S^\kappa G_D = \S^{\kappa_{t_2}} G_{t_2}$ (so $\kappa = \kappa_{t_2}$ and $G_D = G_{t_2}$), and $B = \S^{\kappa_B} G_B$ satisfies $\kappa_u = \mu_u + \kappa_B$ and $G_u = G_B$. Thus $\mathcal{G}(v_{t_1}) = \mathcal{G}(\mathrm{arr}(v_{t_2}, v_u))$ with exact domain $(\beta, \kappa)$ and codomain $\kappa_B$.
4. Congruence under $\mathrm{arr}$: whenever Step 0 merges two `ARR` nodes $p_1 = \mathrm{arr}(a_1, b_1)$ and $p_2 = \mathrm{arr}(a_2, b_2)$ with equal $\mathrm{DLAL}^\star$ types $D_1 \multimap A_1 = D_2 \multimap A_2$, syntactic injectivity of $\multimap$, $\S$, and $!$ forces $D_1 = D_2$ and $A_1 = A_2$, hence equal domain $(\beta, \kappa)$, equal codomain $\kappa'$, $\mathcal{G}(a_1) = \mathcal{G}(a_2)$, and $\mathcal{G}(b_1) = \mathcal{G}(b_2)$.

By induction on the order in which Step 0 adds equivalence pairs (since every `ARR` merge enforces (4) immediately, and (1)–(3) hold initially), every equivalence class $v \in V$ has a single well-defined non-$\S$ linear type $\mathcal{G}_v$, and every `ARR` class $v \in V_{\mathrm{arr}}$ has a single well-defined triple $(\beta^{\mathrm{dom}}_v, \kappa^{\mathrm{dom}}_v, \kappa^{\mathrm{cod}}_v)$ such that $\mathcal{G}_v = (\S^{\beta^{\mathrm{dom}}_v, \kappa^{\mathrm{dom}}_v} \mathcal{G}_{\ell(v)}) \multimap (\S^{\kappa^{\mathrm{cod}}_v} \mathcal{G}_{r(v)})$. $\square_{\text{Claim}}$

Now define the instantiation $\varphi = (\varphi^b, \varphi^i)$ for $\mathrm{Const}_{\mathrm{DAG}}(t)$ by:
- $\varphi^b(b^{\mathrm{dom}}_v) := \beta^{\mathrm{dom}}_v$, $\varphi^i(c^{\mathrm{dom}}_v) := \kappa^{\mathrm{dom}}_v$, $\varphi^i(c^{\mathrm{cod}}_v) := \kappa^{\mathrm{cod}}_v$ for all $v \in V_{\mathrm{arr}}$;
- $\varphi^b(b_x) := \beta_x$, $\varphi^i(c_x) := \kappa_x$ for all $x \in \mathrm{var}(t)$;
- $\varphi^i(m_u) := \mu_u$, $\varphi^i(d_u) := \sum_{a \text{ anc. of } u} \mu_a$ (including $u$) for all subterms $u$ of $t$.

Then $\varphi(\mathrm{out\_c}(u)) = \kappa_u$ for every subterm $u$ (by immediate bottom-up induction on $u$). Every constraint of $\mathrm{Adm}$ holds because $\hat{t}$ carries valid $\mathrm{DLAL}^\star$ types ($\kappa \ge 0$, and $\beta = 1 \implies \kappa \ge 1$). $\mathrm{Pref}$ holds by definition of $\varphi^i(d_u)$. $\mathrm{Ltype}_{\mathrm{DAG}}$ holds by items (1)–(3) of the Key Claim and Local typing (ii) of $\hat{t}$. $\mathrm{Bracket}$ holds because $\hat{t}$ satisfies Bracketing (i), (ii.a), (ii.b). $\mathrm{Bang}$ holds because for each application $u = (t_1) t_2$, $\varphi^b(b^{\mathrm{dom}}_{\tau(t_1)}) = 1$ iff $\hat{t}_{t_2}$ is a bang subterm of $\hat{t}$, and the conditions match Bang (i) and (ii) verbatim (via Lemma 3.3 and Remark 4.5 of `lmcs1234.pdf`). Thus $\varphi$ solves $\mathrm{Const}_{\mathrm{DAG}}(t)$.

**($\Leftarrow$) Soundness.** Conversely, let $\varphi = (\varphi^b, \varphi^i)$ be any $\{0,1\} \times \mathbb{Z}$-solution of $\mathrm{Const}_{\mathrm{DAG}}(t)$. Because $G$ is acyclic, define a non-$\S$ linear propositional $\mathrm{DLAL}^\star$ type $F_v$ for every node $v \in V$ by bottom-up recursion on $G$:
- If $v$ is a `VAR` node: $F_v := \alpha_v$ (or, for Corollary 4, any chosen non-$\S$ linear propositional $\mathrm{DLAL}^\star$ type $G_v$).
- If $v \in V_{\mathrm{arr}}$ with children $\ell(v), r(v)$:
  $$F_v := \bigl(\varphi(\S^{b^{\mathrm{dom}}_v, c^{\mathrm{dom}}_v} F_{\ell(v)})\bigr) \multimap \bigl(\varphi(\S^{c^{\mathrm{cod}}_v} F_{r(v)})\bigr).$$
This is a valid $\mathrm{DLAL}^\star$ type at every $v \in V$ by $\mathrm{Adm}$. Define the pseudo-term $\tilde{t}$ by setting each variable $x \in \mathrm{var}(t)$ to $x^{D_x}$ with $D_x := \varphi(\S^{b_x, c_x} F_{\tau(x)})$, and wrapping each subterm occurrence $u$ in $\S^{\varphi^i(m_u)}$ (producing $\tilde{t}_u = \S^{\varphi^i(m_u)} w_u$ with output type $A_u := \varphi(\S^{\varphi(\mathrm{out\_c}(u))} F_{\tau(u)})$).

Check all hypotheses of the Specialization of Theorem 3.6:
- *Regularity:* Each $w_u$ is a variable, abstraction, or application, so adjacent $\S$/$\bar\S$ symbols come only from a single $\S^{\varphi^i(m_u)}$ block; hence no $\S\bar\S$ or $\bar\S\S$ subterm exists.
- *Local typing (i):*
  - $u = x$: $x^{D_x} : D_x^\circ = \S^{\varphi^i(c_x)} F_{\tau(x)}$, so $\S^{\varphi^i(m_u)} x : \S^{\varphi^i(m_u + c_x)} F_{\tau(x)} = A_u$ (valid since $\varphi^i(m_u + c_x) \ge 0$).
  - $u = \lambda x. t_1$ ($v = \tau(u)$): by $\mathrm{Ltype}_{\mathrm{DAG}}$, $b_x = b^{\mathrm{dom}}_v$, $c_x = c^{\mathrm{dom}}_v$, and $\mathrm{out\_c}(t_1) = c^{\mathrm{cod}}_v$ under $\varphi$, so $D_x \multimap A_{t_1} = F_v$, and $\S^{\varphi^i(m_u)}(\lambda x. \tilde{t}_{t_1}) : \S^{\varphi^i(m_u)} F_v = A_u$ (valid since $\varphi^i(m_u) \ge 0$).
  - $u = (t_1) t_2$ ($v_1 = \tau(t_1)$, $\ell(v_1) = \tau(t_2)$, $r(v_1) = \tau(u)$): by $\mathrm{Ltype}_{\mathrm{DAG}}$, $\varphi(\mathrm{out\_c}(t_1)) = 0$ so $A_{t_1} = F_{v_1} = D^{\mathrm{dom}}_{v_1} \multimap \S^{\varphi^i(c^{\mathrm{cod}}_{v_1})} F_{\tau(u)}$, and $\varphi^i(c^{\mathrm{dom}}_{v_1}) = \varphi(\mathrm{out\_c}(t_2))$ so $(D^{\mathrm{dom}}_{v_1})^\circ = A_{t_2}$. Thus $(\tilde{t}_{t_1}) \tilde{t}_{t_2} : \S^{\varphi^i(c^{\mathrm{cod}}_{v_1})} F_{\tau(u)}$, and $\S^{\varphi^i(m_u)}((\tilde{t}_{t_1}) \tilde{t}_{t_2}) : \S^{\varphi^i(m_u + c^{\mathrm{cod}}_{v_1})} F_{\tau(u)} = A_u$ (valid since $\varphi^i(m_u + c^{\mathrm{cod}}_{v_1}) \ge 0$).
- *Local typing (ii):* Every $x$ occurring $\ge 2$ times satisfies $\varphi^b(b_x) = 1$, hence $D_x$ is a bang type.
- *Bracketing:* Directly implied by $\mathrm{Bracket}$ and $\mathrm{Pref}$ (since $\varphi^i(d_w - d_{\mathrm{par}(p)}) = s(\mathrm{doors}(\tilde{t}_p, w_0))$).
- *Bang:* Suppose $\tilde{t}_{t_2}$ is a bang subterm in $u = (t_1) t_2$, i.e. $\varphi^b(b^{\mathrm{dom}}_{\tau(t_1)}) = 1$. Then $\mathrm{Bang}$ rules out $\ge 2$ free variable occurrences; if there is $1$ free variable occurrence $w_x$ of $x$, $\varphi^b(b_x) = 1$ (so $D_x$ is a bang type) and $s(\mathrm{doors}(\tilde{t}_{t_2}, x)) = \varphi^i(d_{w_x} - d_u) = 0$; and every door-extreme subterm $v$ of $\tilde{t}_{t_2}$ with $v \neq \tilde{t}_{t_2}, v \neq x$ satisfies $s(\mathrm{doors}(\tilde{t}_{t_2}, v)) \ge 1$. In particular, if $t_2$ is non-variable, then setting $s = t_2$ enforces $\varphi^i(m_{t_2}) = \varphi^i(d_{t_2} - d_u) \ge 1$, so $\tilde{t}_{t_2} = \S u'$ and every door-extreme subterm $v \neq \tilde{t}_{t_2}$ corresponds to either a wrapper $s \neq t_2$ or a body $s_0$ with $s \neq w_x$, both constrained $\ge 1$; if $t_2$ is a bare variable node $\S^{m_{t_2}} x$, then $\varphi^i(m_{t_2}) = 0$, so $\tilde{t}_{t_2} = x$, which satisfies Bang (ii) vacuously. By Lemma 3.3 (`lmcs1234.pdf` p. 12), $\tilde{t}_{t_2}$ satisfies Bang (ii).

By the Specialization of Theorem 3.6, $\Gamma; \Delta \vdash_{\mathrm{DLAL}} t : C$ is derivable (with $C^\star = A_{r_0}$, $\Gamma$ containing $x : \S^{\varphi^i(c_x) - 1} F_{\tau(x)}$ when $\varphi^b(b_x) = 1$, and $\Delta$ containing $x : \S^{\varphi^i(c_x)} F_{\tau(x)}$ when $\varphi^b(b_x) = 0$). $\square$

### Proof of Theorem 3 (`PTIME` Algorithm)

Given an untyped $\lambda$-term $t$ of size $|t|$:
1. Alpha-rename $t$ uniquely and run Step 0 (DAG unification with occurs check) in time $O(|t|^2)$. If it fails, output **NO**.
2. Construct $\mathrm{Const}_{\mathrm{DAG}}(t)$ in time $O(|t|^2)$ ($\le 7|t|$ parameters, $O(|t|^2)$ constraints, $\le 3$ nonzero entries per constraint, coefficients in $\{-1, 0, 1\}$, RHS in $\{0, 1\}$, bit-length $O(|t|^2 \log |t|)$).
3. Solve the boolean system $\mathrm{Const}_{\mathrm{DAG}}^b(t)$ by the exact fixpoint closure of Lemma 5.1 (`lmcs1234.pdf` p. 21) in time polynomial in $|\mathrm{Const}_{\mathrm{DAG}}^b(t)| = O(|t|^2)$. If inconsistent, output **NO**; otherwise let $\psi^b$ be the unique minimal boolean solution.
4. Form the linear system $\mathcal{L}_{\psi^b} := \psi^b \mathrm{Const}_{\mathrm{DAG}}^m(t) \cup \mathrm{Const}_{\mathrm{DAG}}^i(t)$ (where $I \in \psi^b \mathrm{Const}_{\mathrm{DAG}}^m(t)$ iff $(b = 1 \Rightarrow I) \in \mathrm{Const}_{\mathrm{DAG}}^m(t)$ and $\psi^b(b) = 1$). By the exact argument of Lemma 5.2 (`lmcs1234.pdf` p. 22), $\mathrm{Const}_{\mathrm{DAG}}(t)$ is solvable iff $\mathcal{L}_{\psi^b}$ is solvable in $\mathbb{Z}$ (since $\psi^b \le \varphi^b \implies \psi^b \mathrm{Const}_{\mathrm{DAG}}^m(t) \subseteq \varphi^b \mathrm{Const}_{\mathrm{DAG}}^m(t)$).
5. Decide feasibility of $\mathcal{L}_{\psi^b}$ over $\mathbb{Q}$ using a polynomial-time linear programming algorithm (Khachiyan `[Kac79]` / Karmarkar `[Kar84]`; polynomial in the bit-length $O(|t|^2 \log |t|)$ of $\mathcal{L}_{\psi^b}$). If infeasible, output **NO**.
6. If feasible, LP returns a rational solution $z \in \mathbb{Q}^n$ of polynomial bit-length (every denominator $q_j$ has bit-length bounded by a polynomial in $|t|$). Compute $K := \mathrm{lcm}(q_1, \dots, q_n) \ge 1$ (whose bit-length is at most $\sum_j \log_2 q_j$, still polynomial in $|t|$) and set $\psi^i := K z \in \mathbb{Z}^n$. Exactly as in Lemma 5.3 (`lmcs1234.pdf` p. 22), every $a^T z = 0$ stays $0$, every $a^T z \ge 0$ stays $\ge 0$, and every $a^T z \ge 1$ becomes $\ge K \ge 1$. Output **YES** along with $(\psi^b, \psi^i)$ and the **succinct (binary-exponent)** representations of the regular decoration $\tilde{t}$ ($O(|t|)$ AST nodes carrying $\mathrm{poly}(|t|)$-bit binary integer door counts) and the shared DAG $(G, \{F_v\}_{v \in V})$ ($O(|t|)$ DAG nodes carrying $\mathrm{poly}(|t|)$-bit binary integer modality counts; total output size $\mathrm{poly}(|t|)$ bits).

Every step runs in time strictly polynomial in $|t|$, and correctness follows from Theorem 2. $\square$

### Proof of Corollary 4 (Single Principal Propositional $\mathrm{DLAL}$ Type Scheme)

Soundness is built into the ($\Leftarrow$) proof of Theorem 2 (since the `VAR` node substitution $v \mapsto G_v$ for any non-$\S$ linear propositional $\mathrm{DLAL}^\star$ types preserves all typing, admissibility, bracketing, and bang constraints). For completeness, take any derivable propositional $\mathrm{DLAL}$ judgement $\Gamma; \Delta \vdash_{\mathrm{DLAL}} t : C$ with $\mathrm{dom}(\Gamma \cup \Delta) = \mathrm{FV}(t)$, and let $\tilde{t}$ be a corresponding well-structured regular pseudo-term erasing to $t$ (Specialization of Theorem 3.6). The Key Claim in Theorem 2 ($\Rightarrow$) applies directly to $\tilde{t}$ itself (none of its steps assumes that `VAR` nodes are stripped to atoms $\alpha_v$), yielding a single well-defined non-$\S$ linear propositional $\mathrm{DLAL}^\star$ body type $G_v := \mathcal{G}_v$ for every `VAR` node $v \in V$ shared across all occurrences of $v$ in $\tilde{t}$, together with unique $(\beta^{\mathrm{dom}}_v, \kappa^{\mathrm{dom}}_v, \kappa^{\mathrm{cod}}_v)$ per `ARR` node $v \in V_{\mathrm{arr}}$. Setting $\sigma(\alpha_v) := G_v$ and defining $\varphi$ directly from $\tilde{t}$ as in Theorem 2 ($\Rightarrow$) recovers $(\Gamma, \Delta, C)$ exactly from $\mathcal{S}(t)$. (Arbitrary derivable judgements with unused assumptions outside $\mathrm{FV}(t)$ follow by applying `(Weak)`.) Note that we retain the full boolean system $\mathrm{Const}_{\mathrm{DAG}}^b(t)$ in $\mathcal{S}(t)$ (not only $\psi^b$) so that non-minimal bang annotations $\varphi^b \ge \psi^b$ are captured as well. $\square$

---

## 5. Verification Summary (`verify.py`)

`verify.py` is a zero-float, pure-stdlib (`ast`, `sys`), AST-self-audited script using exact integer arithmetic (`BinOp` restricted to `Add`/`Sub`/`Mult`, `UnaryOp` restricted to `Not`/`USub`, no `AugAssign`, single `open` call) that checks:
1. `CHECK_1`: AST self-audit.
2. `CHECK_2`: Independent, from-scratch Theorem 3.6 checker (`Regularity`, `Local typing (i)+(ii)`, `Bracketing (i)+(ii.a)+(ii.b)`, `Bang (i)+(ii)`) + full `Const_DAG` constraint verification on embedded exact integer witnesses for **15 named terms**: `I`, `K`, `S`, `C0`, `C1`, `C2`, `C3`, `SUCC`, `EXP`, `MULT`, `C2_I`, and the exponential-simple-type family `Exp_1..Exp_4` (plus `Exp_0 = I`).
3. `CHECK_3`: Exact equivalence between `Const_DAG` witnesses and the **unshared** `Const(M)` system of `lmcs1234.pdf` §§4.2–4.3 (pp. 18–19) on `I`, `K`, `S`, `C0..C3`, `SUCC`, `EXP`, `MULT`, `C2_I`, and `Exp_1..Exp_3`.
4. `CHECK_4`: Infeasibility certificates:
   - Boolean contradiction (Lemma 5.1 fixpoint closure) for `C2 C2`, `C2 C3`, `C2 C2 C2`, and `P_2` (`let p0=I in let p1=λf.f p0 p0 in let p2=λf.f p1 p1 in p2`);
   - Exact integer **Farkas certificate** proving linear infeasibility (after boolean closure succeeds!) for `DUP (DUP (λa. F0))` — capturing the exact 4-row contradiction $(d_{18} - d_9 = 0) - (d_{18} = 0) + (d_9 - d_1 \ge 1) + (d_1 \ge 0) \implies 0 \ge 1$.
5. `CHECK_5`: Exponential simple-type blowup vs. linear DAG size for `Exp_k` ($k = 0..8$): verifies exact unshared principal simple-type tree size $T(k) = 8 \cdot 2^k - 5$ (reaching $2043$ at $k = 8$) vs. DAG node count $D(k) = 4k + 2$ ($34$ at $k = 8$), term size $|t| = 8k + 2$, parameter count $\le 7|t|$, and `max_nnz <= 3` across all generated constraints.
6. `CHECK_6`: Direct test of the `strip_T` construction (Theorem 1) on a non-principal decoration of `C2` (`σ(α) = (β -> β)` decorated with `§(β ⊸ β)` / `!(β ⊸ β)`), verifying the stripped pseudo-term passes the independent Theorem 3.6 checker.

---

## 6. Scope and Non-Claims

- **Output representation:** Both the unshared principal simple type of a term such as $\mathrm{Exp}_k$ (size $\Theta(2^{|t|})$) and unary $\S^m$ runs after multiplying a rational LP solution by a $\mathrm{poly}(|t|)$-bit LCM $K$ may be exponentially large. Accordingly, the `PTIME` algorithm outputs the **succinct** (binary-exponent) representation of the regular pseudo-term $\tilde{t}$ ($O(|t|)$ AST nodes with $\mathrm{poly}(|t|)$-bit binary door counts) and the **shared-DAG** representation of the `DLAL` type ($O(|t|)$ DAG nodes with $\mathrm{poly}(|t|)$-bit binary modality counts; total size $\mathrm{poly}(|t|)$ bits). Expanding either the shared type DAG or unary $\S^m$ runs may take exponential time in the worst case.
- **Scope:** Addresses propositional (quantifier-free) $\mathrm{DLAL}$ only (second-order $\mathrm{DLAL}$ from untyped terms is undecidable, as even System F typability is undecidable `[Wel99]`). Does not address `EAL`, `LAL`, or `SLL` type inference, nor does it optimize the polynomial exponent beyond proving membership in `PTIME`.
- **Single-scheme notion:** Corollary 4 characterizes all propositional $\mathrm{DLAL}$ typings of $t$ via a single constrained DAG type scheme $\mathcal{S}(t)$ (up to uniform substitution of non-$\S$ linear types for `VAR` nodes). It does not assert that the constraint system has a unique minimal *integer* solution.
- **Verification boundaries:** `verify.py` checks finite benchmarks, exact witnesses, unshared equivalence on small terms, infeasibility certificates, and the `Exp_k` scaling recurrence. Theorems 1–3 and Corollary 4 are analytic proofs, not externally peer-reviewed, and not formalized in Lean 4.
