# Proof: `T_1 + Ind` Is TC-Complete for Trees (`arXiv:0904.4902`)

**Target:** Lev-Ami, Immerman, Reps, Sagiv, Srivastava, Yorsh, *Simulating Reachability using First-Order Logic with Applications to Verification of Linked Data Structures*, *LMCS* 5(2:12), 2009 (`arXiv:0904.4902v2`), `conclusions.tex:35-36`:
> *"Additional work should be done on the theoretical power of $T_1 + \mathrm{Ind}$ and related axiomatizations of transitive closure. We conjecture, for example, that $T_1 + \mathrm{Ind}$ is TC-complete for trees."*

**Verdict:** **PROVED** in the exact sense of Section 3.1 (`nelson.tex:72-78`, matching Theorem `theorem:complete-word` in `words.tex:27-30`): $\Gamma := \{T_1[down]\} \cup \{\mathrm{Ind}[Z, P, down]\}$ is **TC-complete with respect to the first-order tree axiomatization $A_{\Sigma t}$** (all TC-models of $A_{\Sigma t}$, finite or infinite). We also prove a **Remark** that under the alternative "finite trees only" reading, *no* r.e. TC-sound axiom system (and in particular not $\Gamma$) is complete.

---

## 1. Formal Setting (matching `coloraxioms.tex:104-113`, `words.tex:6-26`, `nelson.tex:72-78`)

Fix a finite nonempty set of selectors $Sel = \{s_1, \dots, s_B\}$ ($B \ge 1$) and a finite nonempty label alphabet $\Sigma$. Define the vocabulary
$$\mathrm{vocab}(\Sigma, Sel) := \langle r;\; (s^2)_{s \in Sel},\; down^2,\; \stc{down}^2,\; (P_\sigma^1)_{\sigma \in \Sigma} \rangle.$$
(Unlabeled trees are the special case $|\Sigma| = 1$. Any finite collection of unary predicates $Q_1, \dots, Q_p$ reduces to $\Sigma = 2^{\{Q_1, \dots, Q_p\}}$ by taking Boolean atoms as $P_\sigma$. For trees without a distinguished root constant $r$, $r$ is uniquely FO-definable from (T1)–(T2).)

Let $A_{\Sigma t}$ be the conjunction of the following first-order axioms:
- **(T1) Root has in-degree 0:** $\forall x\, \neg down(x, r)$.
- **(T2) Reachable from root:** $\forall x\, \stc{down}(r, x)$.
- **(T3) Unique parent for non-roots:** $\forall x\, (x \neq r \to \exists y\, down(y, x))$ and $\forall x, y, z\, (down(x, z) \land down(y, z) \to x = y)$.
- **(T4) Disjoint partial-function selectors:** For each $s \in Sel$, $\forall x, y, z\, (s(x, y) \land s(x, z) \to y = z)$; and for all distinct $s_1 \neq s_2 \in Sel$, $\forall x, y\, \neg(s_1(x, y) \land s_2(x, y))$.
- **(T5) Definition of $down$:** $\forall x, y\, \bigl(down(x, y) \leftrightarrow \bigvee_{s \in Sel} s(x, y)\bigr)$.
- **(T6) Unique label per node:** $\forall x\, \bigvee_{\sigma \in \Sigma} \bigl(P_\sigma(x) \land \bigwedge_{\tau \neq \sigma} \neg P_\tau(x)\bigr)$.

*(Remark on variants: The proof below holds verbatim if $A_{\Sigma t}$ is strengthened with any fixed FO sentence $\psi$ over $\mathrm{vocab}(\Sigma, Sel)$ — for instance full branching $\forall x\, (\mathrm{Leaf}(x) \lor \bigwedge_{s \in Sel} \exists y\, s(x, y))$ or "every node reaches a leaf" $\forall x\, \exists l\, (\mathrm{Leaf}(l) \land \stc{down}(x, l))$ — by choosing $k \ge \max(\mathrm{qr}(\phi), \mathrm{qr}(\psi), 1)$. Likewise, if $\stc{s}$ is added for each $s \in Sel$ with $T_1[s]$ and $\mathrm{Ind}[Z, P, s]$, then in every model of $\Gamma \cup A_{\Sigma t}$ the predicate $\stc{s}$ is FO-definable from $s$ and $\stc{down}$, as verified in Section 2.)*

Recall from `completeness.tex:53-54,132-138` that:
$$T_1[f] \equiv \forall u, v\, \bigl(\stc{f}(u, v) \leftrightarrow (u = v) \lor \exists w\, (f(u, w) \land \stc{f}(w, v))\bigr),$$
$$\mathrm{Ind}[Z, P, f] \equiv \bigl((\forall w\, Z(w) \to P(w)) \land (\forall u, v\, P(u) \land f(u, v) \to P(v))\bigr) \to \forall u, w\, (Z(w) \land \stc{f}(w, u) \to P(u)).$$
Let $\Gamma := \{T_1[down]\} \cup \{\mathrm{Ind}[Z, P, down] : Z, P \text{ FO formulas in } \mathrm{vocab}(\Sigma, Sel)\}$.

**Main Theorem.** $\Gamma$ is TC-complete wrt $A_{\Sigma t}$: for every sentence $\phi \in \mathcal{L}(\mathrm{vocab}(\Sigma, Sel))$, if $\phi$ holds in every TC-model of $A_{\Sigma t}$, then $\Gamma \cup \{A_{\Sigma t}\} \vdash \phi$.

*(Note: By Gödel's completeness theorem for first-order logic, it suffices to prove the contrapositive: given any structure $\mathcal{B} \models \Gamma \cup \{A_{\Sigma t}\} \cup \{\phi\}$, there exists a TC-model $\mathcal{T}_0$ of $A_{\Sigma t}$ such that $\mathcal{T}_0 \models \phi$. Note also that $\Gamma$ is TC-sound, as verified in `completeness.tex:149-151`.)*

---

## 2. Basic Consequences of $\Gamma \cup \{A_{\Sigma t}\}$

Let $\mathcal{B} \models \Gamma \cup \{A_{\Sigma t}\}$. Recall from `completeness.tex:160-179` that $\Gamma$ implies both $T_2[down]$ and $\mathrm{trans}[down]$ (and $\mathrm{NoExit}[A, down]$ from `coloraxioms.tex:34-38`). We derive the tree properties directly from $\Gamma \cup \{A_{\Sigma t}\}$ (with parameters allowed in $Z, P$):

1. **Acyclicity:** $\mathcal{B} \models \forall x, y\, (down(x, y) \to \neg\stc{down}(y, x))$.
   *Proof.* Apply $\mathrm{Ind}[Z, P, down]$ with $Z(w) \equiv (w = r)$ and $P(w) \equiv \forall x\, (down(x, w) \to \neg\stc{down}(w, x))$.
   - Base ($w = r$): vacuous by (T1).
   - Step: assume $P(u)$ and $down(u, v)$. Suppose for contradiction that $down(x, v) \land \stc{down}(v, x)$. By (T3), $x = u$, so $\stc{down}(v, u)$. If $v = u$, then $down(u, u) \land \stc{down}(u, u)$, contradicting $P(u)$ at $x = u$. If $v \neq u$, by $T_2[down]$ there exists $w$ with $\stc{down}(v, w) \land down(w, u)$. Since $down(u, v)$, $T_1[down]$ yields $\stc{down}(u, w)$, contradicting $P(u)$ at $x = w$.
   - By (T2), every $v$ satisfies $\stc{down}(r, v)$, hence $P(v)$. $\square$

2. **Antisymmetry:** $\mathcal{B} \models \forall u, v\, (\stc{down}(u, v) \land \stc{down}(v, u) \to u = v)$.
   *Proof.* If $u \neq v$, then $T_1[down]$ yields $w$ with $down(u, w) \land \stc{down}(w, v)$; by $\mathrm{trans}[down]$, $\stc{down}(w, u)$, contradicting acyclicity. $\square$

3. **Ancestors are linearly ordered (`order_up`):** $\mathcal{B} \models \forall u_1, u_2, x\, (\stc{down}(u_1, x) \land \stc{down}(u_2, x) \to \stc{down}(u_1, u_2) \lor \stc{down}(u_2, u_1))$.
   *Proof.* Fix $u_1, u_2$ and suppose $\neg\stc{down}(u_1, u_2) \land \neg\stc{down}(u_2, u_1)$. Apply $\mathrm{Ind}[Z, P, down]$ with $Z(w) \equiv (w = u_1)$ and $P(w) \equiv \stc{down}(u_1, w) \land \neg\stc{down}(u_2, w)$.
   - Base ($w = u_1$): $\stc{down}(u_1, u_1)$ by $T_1[down]$ and $\neg\stc{down}(u_2, u_1)$ by assumption.
   - Step: assume $P(a)$ and $down(a, b)$. Then $\stc{down}(u_1, b)$ by $T_2[down]$ and $\mathrm{trans}[down]$. If $\stc{down}(u_2, b)$ held: either $b = u_2$, giving $\stc{down}(u_1, u_2)$ (contradiction), or $b \neq u_2$, in which case $T_2[down]$ gives $c$ with $\stc{down}(u_2, c) \land down(c, b)$; by (T3), $c = a$, giving $\stc{down}(u_2, a)$ (contradicting $P(a)$).
   - Thus $\forall x\, (\stc{down}(u_1, x) \to \neg\stc{down}(u_2, x))$. $\square$

4. **Disjoint subtrees (`coloraxioms.tex:112-113`):** For $s_1 \neq s_2 \in Sel$,
   $$\mathcal{B} \models \forall v, v_1, v_2, w\, \neg\bigl(s_1(v, v_1) \land s_2(v, v_2) \land \stc{down}(v_1, w) \land \stc{down}(v_2, w)\bigr).$$
   *Proof.* If all four conjuncts hold, by `order_up` WLOG $\stc{down}(v_1, v_2)$. If $v_1 = v_2$, this contradicts (T4) (disjoint selectors). If $v_1 \neq v_2$, by $T_2[down]$ there is $c$ with $\stc{down}(v_1, c) \land down(c, v_2)$; since $down(v, v_2)$ by (T5), (T3) forces $c = v$, so $\stc{down}(v_1, v)$, contradicting acyclicity with $down(v, v_1)$. $\square$

5. **Unique entry into every subtree:** For all $a, c, b \in \mathcal{B}$, if $\stc{down}(a, b)$, $\neg\stc{down}(c, a)$, and $\stc{down}(c, b)$, then $\stc{down}(a, c)$. (In particular, if $c \neq r$ has parent $p$, then $\stc{down}(a, p)$.)
   *Proof.* Apply $\mathrm{Ind}[w = a, P, down]$ with $P(w) \equiv \stc{down}(a, w) \land (\stc{down}(c, w) \to \stc{down}(a, c))$.
   - Base ($w = a$): holds since $\neg\stc{down}(c, a)$.
   - Step: assume $P(u)$ and $down(u, v)$. Then $\stc{down}(a, v)$ by $T_2[down]$ + $\mathrm{trans}[down]$. Suppose $\stc{down}(c, v)$. If $v = c$, then $\stc{down}(a, c)$ directly (and if $down(p, c)$, then $u = p$ by (T3), giving $\stc{down}(a, p)$). If $v \neq c$, then $T_2[down]$ gives $e$ with $\stc{down}(c, e) \land down(e, v)$; by (T3), $e = u$, so $\stc{down}(c, u)$, and $P(u)$ yields $\stc{down}(a, c)$.
   - Setting $w = b$ gives $\stc{down}(a, c)$. For the parenthetical, apply the same claim to $p$ with $b = c$: if $\stc{down}(a, c)$ and $\neg\stc{down}(c, a)$, then $a \neq c$, so $T_2[down]$ gives $e$ with $\stc{down}(a, e) \land down(e, c)$, forcing $e = p$ by (T3). $\square$

6. **Subtrees are downward-closed models of $\Gamma \cup \{A_{\Sigma t}\}$:** For any $v \in \mathcal{B}$, let $\mathcal{B}_v$ be the substructure on domain $\{w \in \mathcal{B} : \stc{down}(v, w)\}$ with root constant $v$ and restricted relations. By $\mathrm{trans}[down]$ and $T_1[down]$, $\mathcal{B}_v$ is closed under $down$ and all $s \in Sel$. Thus (T1) holds by acyclicity, (T2) by definition, (T3) by $T_2[down]$ + (T3) of $\mathcal{B}$, (T4)–(T6) by restriction, $T_1[down]$ by downward-closure, and $\mathrm{Ind}[Z, P, down]$ by relativizing $Z'(w) \equiv \stc{down}(v, w) \land Z^{\mathcal{B}_v}(w)$ and $P'(w) \equiv \stc{down}(v, w) \land P^{\mathcal{B}_v}(w)$.

7. **Existence and uniqueness of $\mathrm{lca}(a, b)$:** For any $v \in \mathcal{B}$ and $a, b \in \mathcal{B}_v$, define $\mathrm{Anc}(w) \equiv \stc{down}(w, a) \land \stc{down}(w, b)$. There exists a unique $c \in \mathcal{B}_v$ such that $\mathrm{Anc}(c)$ and $\forall d\, (\mathrm{Anc}(d) \to \stc{down}(d, c))$.
   *Proof.* Uniqueness follows from `order_up` and antisymmetry. For existence, note first that by `order_up`, any $c$ maximal in $\mathrm{Anc}$ under $\stc{down}$ satisfies $\forall d\, (\mathrm{Anc}(d) \to \stc{down}(d, c))$. Suppose for contradiction no maximal element exists: for every $c$ with $\mathrm{Anc}(c)$, there is $d' \neq c$ with $\stc{down}(c, d') \land \mathrm{Anc}(d')$, hence by $T_1[down]$ and $\mathrm{trans}[down]$ some $d$ with $down(c, d) \land \mathrm{Anc}(d)$. Apply $\mathrm{Ind}[w = v, P, down]$ with $P(w) \equiv \stc{down}(w, a) \to \mathrm{Anc}(w)$.
   - Base ($w = v$): $\mathrm{Anc}(v)$ holds since $a, b \in \mathcal{B}_v$.
   - Step: assume $P(u)$ and $down(u, w)$. If $\stc{down}(w, a)$, then $\stc{down}(u, a)$ by $T_1[down]$ + $\mathrm{trans}[down]$, so $\mathrm{Anc}(u)$ holds by $P(u)$. By hypothesis there is $d$ with $down(u, d) \land \mathrm{Anc}(d)$. Both $w$ and $d$ are ancestors of $a$, so by `order_up` WLOG $\stc{down}(w, d)$. If $w \neq d$, then $T_2[down]$ gives $e$ with $\stc{down}(w, e) \land down(e, d)$, so $e = u$ by (T3), giving $\stc{down}(w, u)$ and contradicting acyclicity with $down(u, w)$. Thus $d = w$, so $\mathrm{Anc}(w)$ holds.
   - At $w = a$, since $\stc{down}(a, a)$ we obtain $\mathrm{Anc}(a)$, i.e. $\stc{down}(a, b)$. By antisymmetry, $a$ is maximal in $\mathrm{Anc}$, contradiction. $\square$

   Moreover, the ultrametric identity holds for all $x, y, z \in \mathcal{B}_v$: among $c_{xy} = \mathrm{lca}(x, y)$, $c_{xz} = \mathrm{lca}(x, z)$, and $c_{yz} = \mathrm{lca}(y, z)$, at least two are equal. (Proof: $c_{xy}, c_{xz}$ both precede $x$, so WLOG $\stc{down}(c_{xy}, c_{xz})$. Then $\mathrm{Anc}_{y,z}(c_{xy})$, so $\stc{down}(c_{xy}, c_{yz})$. Both $c_{xz}, c_{yz}$ precede $z$: if $\stc{down}(c_{xz}, c_{yz})$ then $\mathrm{Anc}_{x,y}(c_{xz})$ forces $c_{xz} = c_{xy}$, while if $\stc{down}(c_{yz}, c_{xz})$ then $\mathrm{Anc}_{x,y}(c_{yz})$ forces $c_{yz} = c_{xy}$.) Hence for any finite nonempty $X \subseteq \mathcal{B}_v$ containing $v$, the set $S := X \cup \{\mathrm{lca}(x, y) : x, y \in X\}$ is already closed under $\mathrm{lca}$. Every element $c \in S \setminus X$ is $\mathrm{lca}(x, y)$ for incomparable $x, y \in X$, so by $T_1[down]$ and maximality of $c$ it has at least two distinct children in $\mathcal{B}_v$ reaching $x$ and $y$, hence out-degree $\ge 2$ in the induced tree order $(S, \prec_S)$ (where $(p, q)$ is an edge iff $p \neq q$, $\stc{down}(p, q)$, and no $s \in S \setminus \{p, q\}$ satisfies $\stc{down}(p, s) \land \stc{down}(s, q)$). Standard leaf/branching counting in a finite rooted tree yields $|S| \le 2|X| - 1$.

   *(Check on $\stc{s}$ if present: if $T_1[s]$ and $\mathrm{Ind}[Z, P, s]$ are included for $s \in Sel$, then $\stc{s}(a, b) \leftrightarrow \stc{down}(a, b) \land \forall w\, (\stc{down}(a, w) \land \stc{down}(w, b) \land w \neq b \to \exists z\, (s(w, z) \land \stc{down}(z, b)))$ holds in $\mathcal{B}$, with $\to$ by $\mathrm{Ind}[w=a, \cdot, s]$ + unique entry and $\leftarrow$ by $\mathrm{Ind}[w=a, \cdot, down]$ + $T_2[s]$.)*

---

## 3. Path Word Lemma

**Lemma 1.** Let $\mathcal{B} \models \Gamma \cup \{A_{\Sigma t}\}$ and let $a, b \in \mathcal{B}$ satisfy $\stc{down}(a, b)$. Let $\Gamma_{\mathrm{path}}$ be any finite nonempty alphabet whose unary predicates $(Q_\lambda)_{\lambda \in \Gamma_{\mathrm{path}}}$ are FO-definable in $\mathcal{B}$ and partition the interval $W(a, b) := \{w \in \mathcal{B} : \stc{down}(a, w) \land \stc{down}(w, b)\}$. Equip $W(a, b)$ with constants $0 := a$, $\mathrm{max} := b$, relations $s_{\mathrm{path}} := down|_{W(a, b)}$ and $\stc{s}_{\mathrm{path}} := \stc{down}|_{W(a, b)}$, and predicates $(Q_\lambda)_{\lambda \in \Gamma_{\mathrm{path}}}$. Then $W(a, b) \models \{A_{\Gamma_{\mathrm{path}} w}, T_1[s_{\mathrm{path}}]\} \cup \{\mathrm{Ind}[Z, P, s_{\mathrm{path}}]\}$.

*Proof.*
- **(A1):** No $w \in W(a, b)$ has $down(w, a)$ (else $\stc{down}(a, w) \land down(w, a)$ violates acyclicity); similarly no $down(b, w)$ holds. If $w \in W(a, b)$ and $w \neq a$, by $T_2[down]$ there is $y$ with $\stc{down}(a, y) \land down(y, w)$, and $\mathrm{trans}[down]$ gives $\stc{down}(y, b)$, so $y \in W(a, b)$. If $w \in W(a, b)$ and $w \neq b$, by $T_1[down]$ there is $y$ with $down(w, y) \land \stc{down}(y, b)$, and $T_2[down]$/$\mathrm{trans}[down]$ gives $\stc{down}(a, y)$, so $y \in W(a, b)$.
- **(A2):** In-degree $\le 1$ follows from (T3). For out-degree $\le 1$, suppose $w, y, z \in W(a, b)$ with $down(w, y) \land down(w, z)$. Since $\stc{down}(y, b) \land \stc{down}(z, b)$, `order_up` gives WLOG $\stc{down}(y, z)$. If $y \neq z$, then $T_2[down]$ gives $e$ with $\stc{down}(y, e) \land down(e, z)$, so $e = w$ by (T3), giving $\stc{down}(y, w)$, contradicting acyclicity with $down(w, y)$. Hence $y = z$.
- **(A3):** Immediate from the definition of $W(a, b)$.
- **(A4):** By hypothesis on $(Q_\lambda)$.
- **$T_1[s_{\mathrm{path}}]$:** For $u, v \in W(a, b)$, if $\stc{down}(u, v)$ and $u \neq v$, then $T_1[down]$ yields $w$ with $down(u, w) \land \stc{down}(w, v)$; by $\mathrm{trans}[down]$, $\stc{down}(a, w) \land \stc{down}(w, b)$, so $w \in W(a, b)$. The converse holds by $T_1[down]$.
- **$\mathrm{Ind}[Z, P, s_{\mathrm{path}}]$:** Assume $W(a, b)$ satisfies the premises for $Z(w), P(w)$. For each $w_0 \in W(a, b)$ with $Z^{W(a,b)}(w_0)$, apply $\mathrm{Ind}[w = w_0, P', down]$ in $\mathcal{B}$ with $P'(w) \equiv \stc{down}(w_0, w) \land (\stc{down}(w, b) \to P^{W(a,b)}(w))$. Base $w = w_0$ holds since $w_0 \in W(a, b)$ and $Z^{W(a,b)}(w_0)$ implies $P^{W(a,b)}(w_0)$. For the step, assume $P'(u)$ and $down(u, v)$. Then $\stc{down}(w_0, v)$ holds; if $\stc{down}(v, b)$, then $\stc{down}(u, b)$ by $T_1[down]$ + $\mathrm{trans}[down]$, so both $u, v \in W(a, b)$, whence $P^{W(a,b)}(u)$ holds by $P'(u)$ and $P^{W(a,b)}(v)$ follows from the step premise in $W(a, b)$. $\square$

Consequently, by Theorem `theorem:complete-word` (`words.tex:27-30`, specifically Lemma `lemma:completeness`, `words.tex:373-404`), **every FO sentence in $\mathcal{L}(\mathrm{vocab}(\Gamma_{\mathrm{path}}))$ satisfied by $W(a, b)$ is satisfied by some finite standard word over $\Gamma_{\mathrm{path}}$.**

---

## 4. Feferman–Vaught Context Replacement Lemma

Fix $k \ge 1$. For any $r \ge 0$ and $m \ge 0$, let $\mathbf{T}_{r, m}$ denote the finite set of quantifier-rank-$r$ Hintikka types of structures $(\mathcal{S}, \mathrm{root}, x_1, \dots, x_m)$ in the vocabulary $\mathrm{vocab}(\Sigma, Sel)$ (where $\mathrm{root}$ replaces $r$; every $\theta \in \mathbf{T}_{r, m}$ is represented by a single FO formula of quantifier rank $r$ with free variables $\mathrm{root}, x_1, \dots, x_m$). Let $R_k \subseteq \mathbf{T}_{k, 0}$ be the finite set of rank-$k$ Hintikka types realized by subtrees $(\mathcal{B}_v, v)$ for $v \in \mathcal{B}$. Each $t \in R_k$ is FO-definable in $\mathcal{B}$ as a unary formula $\mathrm{Type}_t(v)$ by relativizing all quantifiers to $\{w : \stc{down}(v, w)\}$ and substituting $v$ for $\mathrm{root}$.

**Define the finite context alphabet**
$$\Gamma_{\mathcal{B}} := \bigl\{(\sigma, d, \vec t) : \sigma \in \Sigma,\; d \in Sel,\; \vec t : (Sel \setminus \{d\}) \to (R_k \cup \{\bot\})\bigr\} \;\cup\; \{\mathrm{END}\}.$$
Also define the context vocabulary $\mathrm{vocab}_{\mathrm{ctx}}(\Sigma, Sel) := \langle 0, \mathrm{max};\; (s^2)_{s \in Sel},\; down^2,\; \stc{down}^2,\; (P_\sigma^1)_{\sigma \in \Sigma} \rangle$, and let $\mathbf{T}^{\mathrm{ctx}}_{r, m}$ be its finite set of rank-$r$ Hintikka types of tuples $(0, \mathrm{max}, x_1, \dots, x_m)$.

Now take any $p \in \mathcal{B}$, any selector $j \in Sel$ with child $c_j(p)$ of $p$, and any $q \in \mathcal{B}_{c_j(p)}$ with $c_j(p) \neq q$. Define the **open-at-$q$ context**
$$\mathcal{C}_{p, q}^- := \mathcal{B}_{c_j(p)} \setminus \mathcal{B}_q, \qquad \mathcal{C}_{p, q} := \mathcal{C}_{p, q}^- \cup \{q\},$$
equipped with constants $0 := c_j(p)$ and $\mathrm{max} := q$, restrictions of $s \in Sel$, $down$, $\stc{down}$ (with all outgoing edges from $q$ removed), and $P_\sigma$ (cleared at $q$, i.e., $\neg P_\sigma(q)$ for all $\sigma \in \Sigma$).

**Partition of $\mathcal{C}_{p, q}$.** Every $x \in \mathcal{C}_{p, q}$ falls into exactly one of three cases:
1. $x = q$;
2. $x \in W(c_j(p), q) \setminus \{q\}$ (the *spine*);
3. $x \in \mathcal{B}_{c_l(w)}$ for a unique spine node $w \in W(c_j(p), q) \setminus \{q\}$ and a unique selector $l \in Sel \setminus \{d_w\}$ for which $w$ has an $l$-child $c_l(w)$ (where $d_w \in Sel$ is the unique selector connecting $w$ to its unique successor $w'$ in $W(c_j(p), q)$ by Lemma 1 (A1) and (T4)–(T5)).

*Verification.* For $x \in \mathcal{C}_{p, q}^-$, we have $\neg\stc{down}(q, x)$. Let $w := \mathrm{lca}(x, q)$ in $\mathcal{B}_{c_j(p)}$. Then $w \in W(c_j(p), q)$ and $w \neq q$. If $x = w$, case (2). If $x \neq w$, by $T_1[down]$ and (T5) there is a child $c_l(w)$ with $\stc{down}(c_l(w), x)$. We must have $l \neq d_w$, else $w' = c_{d_w}(w)$ would satisfy $\mathrm{Anc}_{x, q}(w')$, contradicting maximality of $w$. Uniqueness of $(w, l)$ follows from disjoint subtrees and `order_up` (if $x \in \mathcal{B}_{c_{l_1}(w_1)} \cap \mathcal{B}_{c_{l_2}(w_2)}$ with $w_1 \neq w_2$, WLOG $\stc{down}(w_1, w_2)$ so $\stc{down}(c_{d_{w_1}}(w_1), w_2)$ and thus $\stc{down}(c_{d_{w_1}}(w_1), x)$, contradicting disjoint subtrees for $l_1 \neq d_{w_1}$).

**Labeling of $W(c_j(p), q)$ over $\Gamma_{\mathcal{B}}$.** Label $q$ by $\mathrm{END}$. Label each spine node $w \in W(c_j(p), q) \setminus \{q\}$ by $(\sigma_w, d_w, \vec t_w)$, where $\sigma_w$ is the unique label of $w$ (by (T6)), $d_w$ is the unique selector with $s_{d_w}(w, w')$ for the unique $w' \in W(c_j(p), q)$ with $down(w, w')$, and for each $l \neq d_w$, $t_{w, l} = \bot$ if $\neg\exists y\, s_l(w, y)$ and otherwise $t_{w, l} = \tau_k(\mathcal{B}_{c_l(w)}) \in R_k$ (for the unique $y = c_l(w)$ with $s_l(w, y)$). Clearly these finitely many unary predicates are FO-definable in $\mathcal{B}$ and partition $W(c_j(p), q)$.

**Exact atomic rules in $\mathcal{C}_{p, q}$.** Represent any element $x \in \mathcal{C}_{p, q}$ by its spine position $w \in W(c_j(p), q)$ and slot $\ell \in \{\mathrm{spine}, \mathrm{END}\} \cup Sel$ (with $\ell = \mathrm{END} \iff w = q$, and $\ell \in Sel \implies w \neq q \land \ell \neq d_w \land t_{w, \ell} \neq \bot$). For any $x_a$ at $(w_a, \ell_a)$ and $x_b$ at $(w_b, \ell_b)$:
- **$x_a = x_b$:** iff $w_a = w_b$, $\ell_a = \ell_b$, and (if $\ell_a \in Sel$) $x_a = x_b$ inside $\mathcal{B}_{c_{\ell_a}(w_a)}$.
- **$P_\sigma(x_a)$:** if $\ell_a = \mathrm{spine}$, iff $\sigma_{w_a} = \sigma$; if $\ell_a \in Sel$, iff $P_\sigma(x_a)$ inside $\mathcal{B}_{c_{\ell_a}(w_a)}$; if $\ell_a = \mathrm{END}$, false.
- **$s_i(x_a, x_b)$:**
  - $\ell_a = \ell_b = \mathrm{spine}$: iff $s_{\mathrm{path}}(w_a, w_b) \land (d_{w_a} = i)$;
  - $\ell_a = \mathrm{spine}, \ell_b = \mathrm{END}$: iff $s_{\mathrm{path}}(w_a, \mathrm{max}) \land (d_{w_a} = i)$;
  - $\ell_a = \mathrm{spine}, \ell_b \in Sel$: iff $(w_a = w_b) \land (\ell_b = i) \land (x_b = \mathrm{root}_{w_b, \ell_b})$;
  - $\ell_a, \ell_b \in Sel$: iff $(w_a = w_b) \land (\ell_a = \ell_b) \land s_i(x_a, x_b)$ inside $\mathcal{B}_{c_{\ell_a}(w_a)}$;
  - all other pairs: false.
  *(Check: no edge goes from a hanging subtree back to the spine or to another hanging subtree, by downward-closure of $\mathcal{B}_{c_l(w)}$ and acyclicity; no edge goes from $w_a$ on the spine to $w_b$ on the spine except its unique $d_{w_a}$-edge by Lemma 1 (A2) and (T4)–(T5); no edge leaves $q$ in $\mathcal{C}_{p, q}$.)*
- **$down(x_a, x_b)$:** iff $\bigvee_{i \in Sel} s_i(x_a, x_b)$.
- **$\stc{down}(x_a, x_b)$:**
  - $\ell_a = \ell_b = \mathrm{spine}$: iff $\stc{s}_{\mathrm{path}}(w_a, w_b)$;
  - $\ell_a = \mathrm{spine}, \ell_b = \mathrm{END}$: always true (since $\stc{s}_{\mathrm{path}}(w_a, \mathrm{max})$);
  - $\ell_a = \mathrm{spine}, \ell_b \in Sel$: iff $\stc{s}_{\mathrm{path}}(w_a, w_b)$ (by $\mathrm{trans}[down]$ and unique entry into $\mathcal{B}_{c_{\ell_b}(w_b)}$);
  - $\ell_a = \ell_b = \mathrm{END}$: always true;
  - $\ell_a, \ell_b \in Sel$: iff $(w_a = w_b) \land (\ell_a = \ell_b) \land \stc{down}(x_a, x_b)$ inside $\mathcal{B}_{c_{\ell_a}(w_a)}$;
  - all other pairs: false (by downward-closure, disjoint subtrees, and acyclicity).
  *(Note: for any $x_a, x_b \in \mathcal{C}_{p, q}$, $\stc{down}(x_a, x_b)$ holds in $\mathcal{C}_{p, q}$ iff it holds in $\mathcal{B}$: if $x_a = q$ and $x_b \neq q$, then $\neg\stc{down}(q, x_b)$ since $x_b \notin \mathcal{B}_q$.)*

**Lemma 2 (Context Reduction).** For every $0 \le r \le k$, every $m \ge 0$, every $\gamma \in \mathbf{T}^{\mathrm{ctx}}_{r, m}$, and every **placement scheme** $\Pi = (I_{\mathrm{sp}}, I_{\mathrm{end}}, \{(A_\alpha, l_\alpha, \theta_\alpha)\}_{\alpha=1}^g)$ partitioning $\{1, \dots, m\}$ (with each $A_\alpha \neq \emptyset$, $l_\alpha \in Sel$, and $\theta_\alpha \in \mathbf{T}_{r, |A_\alpha|}$), there exists an FO formula $\Phi_{\gamma, \Pi}((w_a)_{a \in I_{\mathrm{sp}}}, (w_\alpha)_{\alpha=1}^g)$ in $\mathcal{L}(\mathrm{vocab}(\Gamma_{\mathcal{B}}))$ with the following property: for every structure $\mathcal{C}$ arising from a valid word $W$ over $\Gamma_{\mathcal{B}}$ (meaning $0 \neq \mathrm{max}$, $P_{\mathrm{END}}(w) \leftrightarrow w = \mathrm{max}$, and $W \models \{A_{\Gamma_{\mathcal{B}} w}, T_1[s_{\mathrm{path}}]\} \cup \mathrm{Ind}$ — in particular either $W = W(c_j(p), q)$ in $\mathcal{B}$ or any finite standard word in $\Gamma_{\mathcal{B}}^+ \cdot \{\mathrm{END}\}$) with each slot $(w, l)$ having $t_{w, l} = t \in R_k$ populated by a tree $\mathcal{S}_{w, l}$ satisfying $\tau_k(\mathcal{S}_{w, l}) = t$, and for every tuple $\bar x = (x_1, \dots, x_m) \in \mathcal{C}^m$ realizing $\Pi$ at spine positions $\bar w$ (meaning: $x_a = w_a$ for $a \in I_{\mathrm{sp}}$; $x_a = \mathrm{max}$ for $a \in I_{\mathrm{end}}$; for each $\alpha$, all $x_a$ ($a \in A_\alpha$) lie in the distinct slot $(w_\alpha, l_\alpha)$ with $\tau_r(\mathcal{S}_{w_\alpha, l_\alpha}, \mathrm{root}, (x_a)_{a \in A_\alpha}) = \theta_\alpha$; and $(w_\alpha, l_\alpha) \neq (w_\beta, l_\beta)$ for $\alpha \neq \beta$), we have
$$(\mathcal{C}, 0, \mathrm{max}, \bar x) \models \gamma \iff W \models \Phi_{\gamma, \Pi}(\bar w).$$

*Proof.* By induction on $r = 0, \dots, k$.
- **Base ($r = 0$):** $\gamma$ is a complete quantifier-free atomic type of $(0, \mathrm{max}, \bar x)$. By the exact atomic rules above (with $0$ placed on the spine at position $0$ and $\mathrm{max}$ placed in $\mathrm{END}$ at position $\mathrm{max}$), every atomic formula among $(0, \mathrm{max}, \bar x)$ translates to a quantifier-free formula on $\bar w$ in $\mathrm{vocab}(\Gamma_{\mathcal{B}})$ (using the fixed facts from $\Pi$ and the atomic types implied by each $\theta_\alpha \in \mathbf{T}_{0, |A_\alpha|}$).
- **Step ($r \to r + 1$, with $r + 1 \le k$):** A type $\gamma \in \mathbf{T}^{\mathrm{ctx}}_{r+1, m}$ is determined by its rank-$0$ restriction $\gamma|_0$ and the exact subset $E(\gamma) \subseteq \mathbf{T}^{\mathrm{ctx}}_{r, m+1}$ of rank-$r$ types of $(0, \mathrm{max}, \bar x, x_{m+1})$ realized in $\mathcal{C}$. Thus $\Phi_{\gamma, \Pi}(\bar w)$ is the conjunction of $\Phi_{\gamma|_0, \Pi|_0}(\bar w)$ with $\bigwedge_{\gamma' \in E(\gamma)} \Psi_{\gamma', \Pi}(\bar w) \land \bigwedge_{\gamma' \notin E(\gamma)} \neg\Psi_{\gamma', \Pi}(\bar w)$, where $\Psi_{\gamma', \Pi}(\bar w)$ expresses $\exists x_{m+1}\, \gamma'(0, \mathrm{max}, \bar x, x_{m+1})$ by taking the disjunction over the four exhaustive placements of $x_{m+1}$ (downgrading every $\theta_\alpha \in \mathbf{T}_{r+1, |A_\alpha|}$ to $\theta_\alpha|_r \in \mathbf{T}_{r, |A_\alpha|}$):
  1. **$x_{m+1} = \mathrm{max}$:** $\Phi_{\gamma', \Pi_1}(\bar w)$, adding $m + 1$ to $I_{\mathrm{end}}$.
  2. **$x_{m+1}$ on the spine ($W \setminus \{\mathrm{max}\}$):** $\exists w_{m+1}\, (w_{m+1} \neq \mathrm{max} \land \Phi_{\gamma', \Pi_2}(\bar w, w_{m+1}))$, adding $m + 1$ to $I_{\mathrm{sp}}$.
  3. **$x_{m+1}$ in an active slot $(w_\alpha, l_\alpha)$:** $\bigvee_{\alpha=1}^g \bigvee_{\theta'_\alpha \in \mathrm{Ext}(\theta_\alpha)} \Phi_{\gamma', \Pi_{3,\alpha,\theta'_\alpha}}(\bar w)$, where $\mathrm{Ext}(\theta_\alpha) \subseteq \mathbf{T}_{r, |A_\alpha|+1}$ is the set of rank-$r$ types extending $\theta_\alpha \in \mathbf{T}_{r+1, |A_\alpha|}$ (completely determined by $\theta_\alpha$).
  4. **$x_{m+1}$ in a fresh slot $(w_{\mathrm{new}}, l)$:**
     $$\bigvee_{l \in Sel} \bigvee_{t \in R_k} \bigvee_{\theta' \in \mathrm{Real}_r(t)} \exists w_{\mathrm{new}}\, \Bigl(w_{\mathrm{new}} \neq \mathrm{max} \land Q_{l \mapsto t}(w_{\mathrm{new}}) \land \bigwedge_{\alpha : l_\alpha = l} w_{\mathrm{new}} \neq w_\alpha \land \Phi_{\gamma', \Pi_{4, l, \theta'}}(\bar w, w_{\mathrm{new}})\Bigr),$$
     where $Q_{l \mapsto t}(w)$ is the finite disjunction of $P_{(\sigma, d, \vec t)}(w)$ with $d \neq l$ and $t_l = t$, and $\mathrm{Real}_r(t) := \{\theta' \in \mathbf{T}_{r, 1} : t \models \exists x\, \theta'(\mathrm{root}, x)\}$ (well-defined because $\mathrm{qr}(\exists x\, \theta') = r + 1 \le k$, so $t \in R_k$ uniquely decides it!). $\square$

**Corollary 3 (Finite Context Replacement).** For every $p \in \mathcal{B}$, selector $j \in Sel$, and $q \in \mathcal{B}_{c_j(p)}$ with $c_j(p) \neq q$, there exists a finite standard word $w_{p, q} \in \Gamma_{\mathcal{B}}^+ \cdot \{\mathrm{END}\}$ of length $L \ge 2$ such that for any choice of $\mathcal{B}$-subtrees $\mathcal{S}_{i, l}$ of type $t_{i, l} \in R_k$ plugged into each hanging slot $(i, l)$ ($0 \le i \le L - 2$, $l \neq d_i$, $t_{i, l} \neq \bot$), the resulting context $\mathcal{C}_{w_{p, q}}$ satisfies
$$(\mathcal{C}_{w_{p, q}}, 0, \mathrm{max}) \equiv_k (\mathcal{C}_{p, q}, c_j(p), q).$$

*Proof.* Let $\gamma := \tau_k(\mathcal{C}_{p, q}, c_j(p), q) \in \mathbf{T}^{\mathrm{ctx}}_{k, 0}$. Applying Lemma 2 with $r = k, m = 0, \Pi = \emptyset$ yields an FO sentence $\Phi_{\gamma, \emptyset}$ in $\mathcal{L}(\mathrm{vocab}(\Gamma_{\mathcal{B}}))$ satisfied by $W(c_j(p), q)$. Conjoin $\Phi_{\gamma, \emptyset}$ with $(0 \neq \mathrm{max}) \land P_{\mathrm{END}}(\mathrm{max}) \land \forall w\, (w \neq \mathrm{max} \to \neg P_{\mathrm{END}}(w))$, which also holds in $W(c_j(p), q)$ (since $c_j(p) \neq q$). By Lemma 1 and Theorem `theorem:complete-word` (`words.tex:27-30`), there is a finite standard word $w_{p, q}$ over $\Gamma_{\mathcal{B}}$ satisfying this sentence; thus $w_{p, q} \in \Gamma_{\mathcal{B}}^+ \cdot \{\mathrm{END}\}$ with length $L \ge 2$. By the converse direction of Lemma 2 on $w_{p, q}$, $(\mathcal{C}_{w_{p, q}}, 0, \mathrm{max}) \models \gamma$, i.e., $(\mathcal{C}_{w_{p, q}}, 0, \mathrm{max}) \equiv_k (\mathcal{C}_{p, q}, c_j(p), q)$. $\square$

**Lemma 4 (3-Way Pasting).** Let $\mathcal{T}$ be a model of $\Gamma \cup \{A_{\Sigma t}\}$ (with root $r_{\mathcal{T}}$), let $p \in \mathcal{T}$, $s_j(p, c_j(p))$, and $q \in \mathcal{T}_{c_j(p)}$ with $c_j(p) \neq q$. Decompose $\mathcal{T}$ into three disjoint parts: $\mathrm{Rest} := \mathcal{T} \setminus \mathcal{T}_{c_j(p)}$ (containing $r_{\mathcal{T}}$ and $p$), $\mathcal{C}^- := \mathcal{T}_{c_j(p)} \setminus \mathcal{T}_q$, and $\mathrm{Sub} := \mathcal{T}_q$ (containing $q$). Form $\mathcal{T}'$ by replacing $\mathcal{C} = \mathcal{C}^- \cup \{q\}$ with a context $\mathcal{C}' = (\mathcal{C}')^- \cup \{q\}$ (identifying $q$ with the root of $\mathrm{Sub}$, attaching $0'$ of $\mathcal{C}'$ to $p$ via $s_j$, and keeping $\mathrm{Rest}$ and $\mathrm{Sub}$ untouched). If $(\mathcal{C}', 0', q) \equiv_k (\mathcal{C}, c_j(p), q)$, then for every finite tuple $\bar a$ of elements in $\mathrm{Rest} \cup \mathrm{Sub}$,
$$(\mathcal{T}', r_{\mathcal{T}}, \bar a) \equiv_k (\mathcal{T}, r_{\mathcal{T}}, \bar a).$$

*Proof.* In the $k$-round Ehrenfeucht–Fraïssé game on $(\mathcal{T}, r_{\mathcal{T}}, \bar a)$ vs $(\mathcal{T}', r_{\mathcal{T}}, \bar a)$, Duplicator copies moves in $\mathrm{Rest}$ and $\mathrm{Sub}$ identically, and matches moves in $\mathcal{C}^-$ vs $(\mathcal{C}')^-$ using a winning $k$-round strategy $\sigma_{\mathcal{C}}$ for $(\mathcal{C}, c_j(p), q) \equiv_k (\mathcal{C}', 0', q)$. (Because $q$ is a distinguished constant preserved by $\sigma_{\mathcal{C}}$, $\sigma_{\mathcal{C}}$ restricts to a bijection between $\mathcal{C}^-$ and $(\mathcal{C}')^-$.) Every atomic relation between any two pebbled elements $(x_1, x_2)$ is preserved:
- `=`, $P_\sigma$: same part; preserved identically in $\mathrm{Rest}$/$\mathrm{Sub}$ and by $\sigma_{\mathcal{C}}$ in $\mathcal{C}^-$/$(\mathcal{C}')^-$.
- $s_i(x_1, x_2)$ (and hence $down = \bigvee_i s_i$): within a single part preserved immediately. Cross-part:
  - $\mathrm{Rest} \to \mathcal{C}^-$: holds iff $x_1 = p \land i = j \land x_2 = c_j(p)$ (resp. $0'$), preserved because $\sigma_{\mathcal{C}}$ preserves the constant $c_j(p) \leftrightarrow 0'$.
  - $\mathcal{C}^- \to \mathrm{Sub}$: holds iff $x_2 = q \land s_i(x_1, q)$ in $\mathcal{C}$ (resp. $\mathcal{C}'$), preserved because $q$ is a constant in $\mathcal{C}$ and $\mathcal{C}'$.
  - $\mathrm{Rest} \to \mathrm{Sub}$: false (since $c_j(p) \neq q$, so $p$ has no edge into $\mathcal{T}_q$).
  - Reverse directions: false (downward-closure and acyclicity).
- $\stc{down}(x_1, x_2)$: within a single part preserved immediately (no path leaves $\mathcal{C}^-$ and re-enters it, since $\mathrm{Sub}$ is downward-closed). Cross-part:
  - $\mathrm{Rest} \to \mathcal{C}^-$ or $\mathrm{Rest} \to \mathrm{Sub}$: by Section 2 item 5 (unique entry into $\mathcal{T}_{c_j(p)}$), holds iff $\stc{down}(x_1, p)$ in $\mathrm{Rest}$, preserved identically.
  - $\mathcal{C}^- \to \mathrm{Sub}$: by Section 2 item 5 (unique entry into $\mathcal{T}_q$) and $\mathrm{trans}[down]$, holds iff $\stc{down}(x_1, q)$ in $\mathcal{C}$ (resp. $\mathcal{C}'$), preserved by $\sigma_{\mathcal{C}}$.
  - Reverse directions: false (downward-closure and acyclicity). $\square$

*(Remark: The same proof holds if $\mathcal{T}'$ is any tree formed by replacing $\mathcal{C}$ with a context $\mathcal{C}' = \mathcal{C}_{w_{p,q}}$ built from a finite word $w_{p,q}$ and arbitrary tree models plugged into its hanging slots; we only use that $\mathrm{Rest}, \mathcal{C}', \mathrm{Sub}$ satisfy the same cross-part rules, which holds whenever $\mathcal{C}'$ is a tree context with root $0'$, no edges leaving $q$, and every element of $(\mathcal{C}')^-$ reachable from $0'$.)*

---

## 5. Limit TC-Tree Construction

Let $\mathcal{B} \models \Gamma \cup \{A_{\Sigma t}\} \cup \{\phi\}$, and set $k := \max(\mathrm{qr}(\phi), 1)$. Construct a rooted tree $\mathcal{T}_0$ (finite or $\omega$-height) in BFS order of **frontier nodes** stamped with types in $R_k$:

- Initialize $\mathcal{T}_0$ with a single frontier node $\mathrm{root}$, stamped $L(\mathrm{root}) := \tau_k(\mathcal{B}_r) \in R_k$ with witness $v_{\mathrm{root}} := r$.
- While an unexpanded frontier node $u$ exists (selecting nodes in FIFO/BFS order), let $v_0 := v_u \in \mathcal{B}$ satisfy $\tau_k(\mathcal{B}_{v_0}) = L(u)$. Assign $u$ the label $\sigma_{v_0} \in \Sigma$, and expand $u$ into a **finite patch** $P_u$ with interior $I_u$ and fresh frontier children $F_u$ as follows:
  - **Leaf case:** If $v_0$ is a leaf of $\mathcal{B}$ ($\bigwedge_{l \in Sel} \neg\exists y\, s_l(v_0, y)$), set $I_u := \{u\}$ and $F_u := \emptyset$.
  - **Non-leaf case:**
    1. Pick one witness $x_m \in \mathcal{B}_{v_0}$ for each rank-$(k-1)$ type $\alpha_m \in \mathbf{T}_{k-1, 1}$ realized by $(\mathcal{B}_{v_0}, v_0, x)$ in $\mathcal{B}_{v_0}$ (giving finitely many $x_1, \dots, x_M$, $M \le |\mathbf{T}_{k-1, 1}|$).
    2. Set $X := \{v_0\} \cup \{c_j(v_0) : j \in Sel,\, \mathcal{B} \models \exists y\, s_j(v_0, y)\} \cup \{x_1, \dots, x_M\}$ and form its `lca`-closure $S := X \cup \{\mathrm{lca}(x, y) : x, y \in X\}$ (Section 2 item 7: finite, $|S| \le 2(1 + B + M) - 1$).
    3. Create a fresh node $s'$ for each $s \in S$ (identifying $v_0'$ with $u$), labeled $\sigma_s$. Note that distinct edges $(p, q_1), (p, q_2)$ leaving $p$ in the induced tree order $(S, \prec_S)$ exit $p$ through *distinct* selectors (otherwise $\mathrm{lca}(q_1, q_2) \in S$ would lie strictly below $p$, contradicting that $(p, q_1)$ is a direct edge of $(S, \prec_S)$).
    4. For each edge $(p, q)$ of $(S, \prec_S)$ exiting $p$ via selector $j$ (so $down(p, c_j(p)) \land \stc{down}(c_j(p), q)$):
       - If $c_j(p) = q$: add the direct edge $s_j(p', q')$.
       - If $c_j(p) \neq q$: invoke Corollary 3 to obtain a finite word $w_{p, q} = \lambda_0 \dots \lambda_{L-2} \mathrm{END} \in \Gamma_{\mathcal{B}}^+ \cdot \{\mathrm{END}\}$ ($L \ge 2$). Add fresh interior spine nodes $z_0, \dots, z_{L-2}$ labeled $\sigma(\lambda_i)$, edges $s_j(p', z_0)$, $s_{d(\lambda_i)}(z_i, z_{i+1})$ ($0 \le i < L - 2$), and $s_{d(\lambda_{L-2})}(z_{L-2}, q')$. For each $0 \le i \le L - 2$ and each $l \in Sel \setminus \{d(\lambda_i)\}$ with $t_l(\lambda_i) = t' \in R_k$, pick a witness $v_{f} \in \mathcal{B}$ with $\tau_k(\mathcal{B}_{v_f}) = t'$, add a fresh frontier node $f$ attached via $s_l(z_i, f)$, stamp $L(f) := t'$, set $v_f$ as its witness, and place $f$ in $F_u$.
    5. For each $s \in S$ and each $l \in Sel$ such that $s$ has an $l$-child $c_l(s)$ in $\mathcal{B}_{v_0}$ whose subtree $\mathcal{B}_{c_l(s)}$ is disjoint from $S$: add a fresh frontier node $f$ attached via $s_l(s', f)$, stamp $L(f) := \tau_k(\mathcal{B}_{c_l(s)}) \in R_k$, set $v_f := c_l(s)$, and place $f$ in $F_u$. (Note: $s \neq v_0$ because all direct children of $v_0$ lie in $X \subseteq S$; thus every $f \in F_u$ has depth $\ge 2$ strictly below $u$.)
    6. Set $I_u := P_u \setminus F_u$ (note $S' \subseteq I_u$, and in particular $x'_1, \dots, x'_M \in I_u$).

Define $s_l^{\mathcal{T}_0}$ as the union of all $s_l$-edges added, $down^{\mathcal{T}_0} := \bigcup_{l \in Sel} s_l^{\mathcal{T}_0}$, and $(\stc{down})^{\mathcal{T}_0} := (down^{\mathcal{T}_0})^*$ (the genuine reflexive-transitive closure).

**Claim 5.1 ($\mathcal{T}_0$ is a TC-model of $A_{\Sigma t}$).**
By construction: $(\stc{down})^{\mathcal{T}_0} = (down^{\mathcal{T}_0})^*$ so $\mathcal{T}_0$ is a TC-model; $\mathrm{root}$ has no incoming edge (T1); every node is added at finite depth below $\mathrm{root}$ so is genuinely reachable from $\mathrm{root}$ (T2); every non-root node receives a unique parent when created and no incoming edges when later expanded as a frontier root (T3); each node receives at most one outgoing $s_l$-edge per selector $l$ with distinct targets for distinct selectors (T4); (T5) holds by definition; and every node receives a unique label in $\Sigma$ (when created in $I_u$ or when expanded as a frontier node $f$ with its witness label $\sigma_{v_f}$) (T6). $\square$

**Claim 5.2 (Patch Equivalence).** For every expanded node $u$ with witness $v_0$, let $P_u[\mathcal{B}_{v_f}]$ denote the tree obtained by identifying each $f \in F_u$ with the root $v_f$ of a fresh copy of $\mathcal{B}_{v_f}$. (In the leaf case, $P_u[\mathcal{B}_{v_f}] = \{u\} \cong \mathcal{B}_{v_0}$.) In the non-leaf case,
$$(P_u[\mathcal{B}_{v_f}], u, x'_1, \dots, x'_M) \equiv_k (\mathcal{B}_{v_0}, v_0, x_1, \dots, x_M).$$

*Proof.* Order the edges $(p, q)$ of $(S, \prec_S)$ with $c_j(p) \neq q$ bottom-up (reverse topological order). Starting from $\mathcal{T}^{(0)} := \mathcal{B}_{v_0}$, at step $e = (p, q)$ replace the untouched context $\mathcal{C}_{p, q}$ (since $S$ is `lca`-closed, $\mathcal{C}_{p, q}^- \cap S = \emptyset$, so all hanging subtrees inside $\mathcal{C}_{p, q}$ are disjoint from $S$ and remain untouched $\mathcal{B}$-subtrees of matching types $t_{w, l} \in R_k$) by $\mathcal{C}_{w_{p, q}}$ populated with fresh copies of the corresponding $\mathcal{B}_{v_f}$ subtrees (note that in step 5, all hanging subtrees of nodes $s \in S$ are already $\mathcal{B}_{c_l(s)}$). Because all of $X \subseteq S$ lies in $\mathrm{Rest} \cup \mathrm{Sub}$ at every step, Corollary 3 and Lemma 4 give $(\mathcal{T}^{(e)}, v_0, x_1, \dots, x_M) \equiv_k (\mathcal{T}^{(e-1)}, v_0, x_1, \dots, x_M)$. The final tree is isomorphic to $P_u[\mathcal{B}_{v_f}]$ (sending $v_0 \mapsto u$ and $x_m \mapsto x'_m$). $\square$

---

## 6. Ehrenfeucht–Fraïssé Equivalence $\mathcal{T}_0 \equiv_k \mathcal{B}$

First note an immediate **Subtree Substitution Lemma**: let $P$ be a finite tree with root $r_P$ and distinct leaves $F = \{f_1, \dots, f_h\} \subseteq P \setminus \{r_P\}$. For any $j \ge 0$, if $(A_i, a_i, \bar y_i) \equiv_j (B_i, b_i, \bar z_i)$ as rooted trees for each $i = 1, \dots, h$, then for every tuple $\bar c$ in $P \setminus F$,
$$(P[A_1, \dots, A_h], r_P, \bar c, \bar y_1, \dots, \bar y_h) \equiv_j (P[B_1, \dots, B_h], r_P, \bar c, \bar z_1, \dots, \bar z_h).$$
*(Proof: copy moves in $P \setminus F$ identically and play the winning $j$-round strategy $\sigma_i$ on each $A_i$ vs $B_i$, preserving $a_i \leftrightarrow b_i$; every cross-part atomic relation is determined by the attachment edge $(p_i, l_i, a_i)$ and $down^*_P(\cdot, p_i)$, just as in Lemma 4.)*

**Lemma 6.1.** For every $j \in \{0, 1, \dots, k\}$, every node $u$ of $\mathcal{T}_0$ that originated as a frontier node (or $\mathrm{root}$) stamped $L(u) \in R_k$, and every $v \in \mathcal{B}$ with $\tau_k(\mathcal{B}_v) = L(u)$,
$$((\mathcal{T}_0)_u, u) \equiv_j (\mathcal{B}_v, v).$$

*Proof.* By induction on $j = 0, \dots, k$. Let $v_0 = v_u$ be the witness used to expand $u$, so $\tau_k(\mathcal{B}_{v_0}) = L(u) = \tau_k(\mathcal{B}_v)$.
- **Leaf case:** Since $k \ge 1$, the sentence $\bigwedge_{l \in Sel} \neg\exists y\, s_l(\mathrm{root}, y)$ is preserved by $\equiv_k$. So if $v_0$ is a leaf, then $v$ is a leaf too, and $(\mathcal{T}_0)_u = \{u\} \cong \{v\} = \mathcal{B}_v$ (same label $\sigma_{v_0} = \sigma_v$), hence $((\mathcal{T}_0)_u, u) \equiv_j (\mathcal{B}_v, v)$ for all $j$. Assume henceforth $v_0$ is not a leaf.
- **Base ($j = 0$):** At the single constant $\mathrm{root}$, `=` and $\stc{down}$ are true in both, $s_l$ and $down$ are false in both (by acyclicity), and $P_\sigma(\mathrm{root})$ agrees because $L(u) = \tau_k(\mathcal{B}_v)$ fixes the root label.
- **Step ($j - 1 \to j$, for $1 \le j \le k$):** We verify both forth and back moves of round 1 in the $j$-round EF game:
  - **Forth (Spoiler plays $x \in \mathcal{B}_v$):** Since $(\mathcal{B}_v, v) \equiv_k (\mathcal{B}_{v_0}, v_0)$ and $j \le k$, there exists $x_0 \in \mathcal{B}_{v_0}$ with $(\mathcal{B}_v, v, x) \equiv_{j-1} (\mathcal{B}_{v_0}, v_0, x_0)$. By step 1 of Section 5, some $x_m \in \{x_1, \dots, x_M\}$ has $(\mathcal{B}_{v_0}, v_0, x_0) \equiv_{k-1} (\mathcal{B}_{v_0}, v_0, x_m)$. Since $x'_m \in I_u = P_u \setminus F_u$, Duplicator responds with $x'_m \in (\mathcal{T}_0)_u$. By the outer IH at $j - 1$, $((\mathcal{T}_0)_f, f) \equiv_{j-1} (\mathcal{B}_{v_f}, v_f)$ for every $f \in F_u$. Applying the Subtree Substitution Lemma at rank $j - 1$ (with $\bar c = (x'_m)$ in $P_u \setminus F_u$) and Claim 5.2 (since $j - 1 \le k - 1 < k$) gives
    $$((\mathcal{T}_0)_u, u, x'_m) \equiv_{j-1} (P_u[\mathcal{B}_{v_f}], u, x'_m) \equiv_{j-1} (\mathcal{B}_{v_0}, v_0, x_m) \equiv_{j-1} (\mathcal{B}_{v_0}, v_0, x_0) \equiv_{j-1} (\mathcal{B}_v, v, x).$$
  - **Back (Spoiler plays $x' \in (\mathcal{T}_0)_u$):** We prove by inner induction on the **patch depth** $d \ge 0$ of $x'$ below $u$ (meaning $x' \in I_{u_d}$ along a finite chain $u = u_0, u_1, \dots, u_d$ with $u_{i+1} \in F_{u_i}$) that for every stamped $u$ and every $v \in \mathcal{B}$ with $\tau_k(\mathcal{B}_v) = L(u)$, there exists $y \in \mathcal{B}_v$ such that $((\mathcal{T}_0)_u, u, x') \equiv_{j-1} (\mathcal{B}_v, v, y)$.
    - *Base ($d = 0$):* $x' \in I_u = P_u \setminus F_u$. By the outer IH at $j - 1$ and the Subtree Substitution Lemma, $((\mathcal{T}_0)_u, u, x') \equiv_{j-1} (P_u[\mathcal{B}_{v_f}], u, x')$. By Claim 5.2 and $(\mathcal{B}_{v_0}, v_0) \equiv_k (\mathcal{B}_v, v)$, we have $(P_u[\mathcal{B}_{v_f}], u) \equiv_k (\mathcal{B}_v, v)$, so (since $j \le k$) there exists $y \in \mathcal{B}_v$ with $(P_u[\mathcal{B}_{v_f}], u, x') \equiv_{j-1} (\mathcal{B}_v, v, y)$.
    - *Step ($d \ge 1$):* $x' \in (\mathcal{T}_0)_{f_1}$ at patch depth $d - 1$ below some $f_1 \in F_u$. By the inner IH applied to $(f_1, v_{f_1})$, there exists $y_1 \in \mathcal{B}_{v_{f_1}}$ with $((\mathcal{T}_0)_{f_1}, f_1, x') \equiv_{j-1} (\mathcal{B}_{v_{f_1}}, v_{f_1}, y_1)$. Combining this with the outer IH $((\mathcal{T}_0)_f, f) \equiv_{j-1} (\mathcal{B}_{v_f}, v_f)$ for all $f \in F_u \setminus \{f_1\}$ via the Subtree Substitution Lemma yields $((\mathcal{T}_0)_u, u, x') \equiv_{j-1} (P_u[\mathcal{B}_{v_f}], u, y_1)$. Since $(P_u[\mathcal{B}_{v_f}], u) \equiv_k (\mathcal{B}_v, v)$ and $j \le k$, there exists $y \in \mathcal{B}_v$ with $(P_u[\mathcal{B}_{v_f}], u, y_1) \equiv_{j-1} (\mathcal{B}_v, v, y)$.

  This completes both the inner induction and the induction on $j$. $\square$

Applying Lemma 6.1 at $j = k$, $u = \mathrm{root}$, and $v = r$ gives $(\mathcal{T}_0, \mathrm{root}) \equiv_k (\mathcal{B}, r)$. Since $k \ge \mathrm{qr}(\phi)$ and $\mathcal{B} \models \phi$, we obtain $\mathcal{T}_0 \models \phi$. By Claim 5.1, $\mathcal{T}_0$ is a TC-model of $A_{\Sigma t}$. This proves the Main Theorem. $\blacksquare$

---

## 7. Remark: Refutation of the Finite-Trees-Only Reading

If "TC-complete for trees" were instead read as *"complete for all **finite** trees only"*, the statement would be **false** for *every* recursively enumerable TC-sound axiom system (and in particular for $\Gamma$).

Indeed, consider the sentence (over $Sel = \{L, R\}$; similarly for any $B \ge 1$) asserting that there exists a non-leaf node all of whose proper descendants are leaves:
$$\phi_{\mathrm{max}} := \exists x\, \Bigl(\neg\mathrm{Leaf}(x) \land \forall y\, \bigl((\stc{down}(x, y) \land y \neq x) \to \mathrm{Leaf}(y)\bigr)\Bigr),$$
where $\mathrm{Leaf}(x) \equiv \bigwedge_{s \in Sel} \neg\exists z\, s(x, z)$. On every finite tree with at least $2$ nodes (so the premise $\neg\mathrm{Leaf}(r) \to \phi_{\mathrm{max}}$ holds on *all* finite trees), a non-leaf node of maximum depth witnesses $\phi_{\mathrm{max}}$. However, the infinite comb $T_{\mathrm{comb}}$ (spine $s_0, s_1, s_2, \dots$ with $R(s_i, s_{i+1})$ and leaf children $L(s_i, \ell_i)$, and $\stc{down} = down^*$) is a genuine TC-model of $A_{\Sigma t}$ (and even satisfies full branching $\forall x\, (\mathrm{Leaf}(x) \lor \bigwedge_{s \in Sel} \exists y\, s(x, y))$ and $\forall x\, \exists l\, (\mathrm{Leaf}(l) \land \stc{down}(x, l))$), hence satisfies every TC-sound axiom system including $\Gamma$, yet falsifies $\neg\mathrm{Leaf}(r) \to \phi_{\mathrm{max}}$ because every non-leaf node $s_i$ has the non-leaf proper descendant $s_{i+1}$.
