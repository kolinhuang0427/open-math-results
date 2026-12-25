# Proof: Ranked IF Logic Is Strictly More Expressive Than Extended IF Logic (and Upper Bounds for Ranking Depth $d$)

## Target Statement

From Giorgi Japaridze, *From formulas to cirquents in computability logic*, *Logical Methods in Computer Science* **7**(2:1):1–55 (2011), `doi:10.2168/LMCS-7(2:1)2011`, `https://lmcs.episciences.org/1121` (`arXiv:0906.2154v7`, `CC-BY-ND 2.0` p. 55), Section 7, p. 35:

> As we just had a chance to observe, ranked IF logic provides greater syntactic flexibility and convenience than extended IF logic does. This gives us reasons to expect that the former is (not only a more direct and flexible means of expression but also) properly more expressive than the latter, in the same sense as the latter is known to be more expressive than ordinary, non-extended IF logic. [...]
>
> A related and more general question, which we leave unanswered, is about whether various fragments of ranked IF logic, depending on the depth and order of ranking, yield the expressive power of various hierarchical fragments of second-order logic.

In Section 7 (p. 33, bottom paragraph), extended IF logic is explicitly identified with the fragment of ranked IF logic of **ranking depth $\le 2$**.

**Main Theorem (Strict Separation).** Over the class of all nonempty structures in signature $\{R_1, R_2, =\} $ (and equally in the single-binary-relation signature $\{R, =\}$), **ranked IF logic of ranking depth $3$ is strictly more expressive than ranked IF logic of ranking depth $\le 2$** (i.e., extended IF logic). Specifically, the depth-$3$ sentence
$$\Phi \;:=\; \Phi_1(R_1) \;\land^2\; \Phi_2(R_2)$$
defines the class of structures where **$R_1$ is not well-founded AND $R_2$ is well-founded**, and no sentence of ranking depth $\le 2$ defines this class.

**Proposition (Second-Order Upper Bound for All Depths).** For every integer $d \ge 2$ and every ranked IF sentence $E$ of ranking depth $d$ over a relational signature with equality, $E$ is equivalent over all nonempty structures to a sentence in $\Sigma_{d-1}^1 \cup \Pi_{d-1}^1$ (more precisely, $\Sigma_{m-1}^1$ if collapsing adjacent ranks of the same type yields $m \ge 2$ alternating ranks starting with a disjunctive rank, $\Pi_{m-1}^1$ if starting with a conjunctive rank, and $\Sigma_1^0 \cup \Pi_1^0$ if $m = 1$). In particular, every sentence of ranking depth $\le 2$ is equivalent to a sentence in $\Sigma_1^1 \cup \Pi_1^1$.

*(Note: we work in standard first-order structures with nonempty universe $D$ and equality $=$. A binary relation $R \subseteq D \times D$ is **well-founded** ($\mathrm{WF}(R)$) iff every nonempty subset $X \subseteq D$ contains an element $x \in X$ with no $y \in X$ satisfying $R(y, x)$.)*

---

## 1. Preliminaries: Semantics of Ranked IF Logic

Per Section 7 of *LMCS* **7**(2:1):1–55 (2011) (Definitions 7.1–7.3, pp. 29–30; Descriptions 7.4–7.5, pp. 30–31, extended to ranked IF formulas on pp. 33–34), a sentence $E$ of ranked IF logic is a closed formula built from atomic/negated-atomic literals, $\exists^r x/Y$, $\forall^r x/Y$, $\lor^r/Y$, $\land^r/Y$ (with distinct occurrences of quantifiers binding distinct variables, and positive integer superscripts $r \in \{1, \dots, d\}$ covering all of $\{1, \dots, d\}$ such that each rank $r$ is either purely *disjunctive* $\{\exists, \lor\}$ or purely *conjunctive* $\{\forall, \land\}$).

Over a structure $\mathcal{M}$ with nonempty domain $D$:
- Turning $E$ into a tree-like cirquent $E^\circ$ (Description 7.4, pp. 30–31, and p. 33): each gate $g$ originates from a unique syntactic operator occurrence $O$ in $E$ with slash set $Y_O$. Two gates lie in the same cluster iff they originate from the same occurrence $O$ and the paths from the root to the two gates agree on the edge choices at every ancestor gate **not** originating from a variable in $Y_O$ (or, for binary connectives, not in $Y_O$; in all our constructed formulas binary connectives have $Y_O = \emptyset$).
- An $r$-metaselection $f_r$ is a partial function assigning to each cluster $c$ in rank $r$ either an outgoing edge index (in $\{1, \dots, |D|\}$ for quantifiers, $\{1, 2\}$ for binary connectives) or `undefined`.
- **Metatruth** (Definition 7.2, p. 29): a literal port holds iff it is true in $\mathcal{M}$; a resolved gate inherits the metatruth of its chosen child; an unresolved disjunctive gate is **false**; an unresolved conjunctive gate is **true**.
- **Truth** (Definition 7.3, p. 30): $E^{\mathcal{M}} = \mathbf{T}$ iff $\mathcal{Q}_1 f_1 \cdots \mathcal{Q}_d f_d \; \mathrm{Meta}_E(\mathcal{M}, (f_1, \dots, f_d))$, where $\mathcal{Q}_r$ is $\exists$ if rank $r$ is disjunctive and $\forall$ if rank $r$ is conjunctive.

---

## 2. Upper Bound: Depth $d \subseteq \Sigma_{d-1}^1 \cup \Pi_{d-1}^1$ (and Depth $\le 2 \subseteq \Sigma_1^1 \cup \Pi_1^1$)

**Proof of Proposition.** First, if two consecutive ranks $r$ and $r+1$ have the same polarity (both disjunctive or both conjunctive), merging them into a single rank leaves $\mathcal{Q}_r f_r \mathcal{Q}_{r+1} f_{r+1}$ unchanged up to currying. Thus we may assume the ranks $1, \dots, m$ strictly alternate in polarity ($m \le d$).

- If $m = 0$ (a single literal), $E$ is quantifier-free ($\subseteq \Sigma_1^1 \cap \Pi_1^1$).
- If $m = 1$ and rank $1$ is disjunctive, since $E$ is a finite tree, $\exists f_1\, \mathrm{Meta}_E(\mathcal{M}, f_1)$ holds iff there is a finite root-to-leaf path whose literal is true (assigning each quantifier variable along the path a value in $D$), which is a finite disjunction of $\Sigma_1^0$ sentences, hence in $\Sigma_1^0 \subseteq \Sigma_1^1$. By duality, if rank $1$ is conjunctive, $E \in \Pi_1^0 \subseteq \Pi_1^1$.
- Now suppose $m \ge 2$. For each operator occurrence $O$ in any rank $r \in \{1, \dots, m-1\}$, let $\bar w_O$ be the tuple of enclosing quantifier variables **not** in $Y_O$ (and let $\beta$ record the finite branch choices of all enclosing binary connectives, which are never slashed under Description 7.4(2), p. 31). Introducing one relation symbol per combination of enclosing binary-connective branch choices $\beta$, let $a_O$ be the length of $\bar w_O$:
  - If $O$ is a quantifier, encode the partial function $f_r(O, \beta, \cdot) : D^{a_O} \rightharpoonup D$ by an $(a_O + 1)$-ary relation $G_{O, \beta}$ satisfying the first-order functionality sentence
    $$\mathrm{Func}(G_{O, \beta}) \;\equiv\; \forall \bar w, y_1, y_2\; \big(G_{O, \beta}(\bar w, y_1) \land G_{O, \beta}(\bar w, y_2) \to y_1 = y_2\big).$$
  - If $O$ is a binary connective, encode the partial function $f_r(O, \beta, \cdot) : D^{a_O} \rightharpoonup \{1, 2\}$ by two $a_O$-ary relations $P_{O, \beta}, Q_{O, \beta}$ satisfying the first-order disjointness sentence
    $$\mathrm{Disj}(P_{O, \beta}, Q_{O, \beta}) \;\equiv\; \forall \bar w\; \neg\big(P_{O, \beta}(\bar w) \land Q_{O, \beta}(\bar w)\big)$$
    (when $a_O = 0$, these are 0-ary predicates, or equivalently constant unary relations over the nonempty domain $D$ via $\forall u, v\,(P(u) \leftrightarrow P(v))$).
  Let $\vec F_r$ denote the finite tuple of these second-order relation variables for rank $r$, and let $\mathrm{Valid}_r(\vec F_r)$ be the conjunction of their first-order functionality/disjointness sentences.

  Now fix $(\vec F_1, \dots, \vec F_{m-1})$ satisfying $\bigwedge_{r=1}^{m-1} \mathrm{Valid}_r(\vec F_r)$, corresponding to metaselections $(f_1, \dots, f_{m-1})$. We claim that the innermost block $\mathcal{Q}_m f_m\, \mathrm{Meta}_E(\mathcal{M}, (f_1, \dots, f_m))$ is expressed by a **first-order** formula $\chi(\vec F_1, \dots, \vec F_{m-1})$.

  Consider the case where rank $m$ is **disjunctive** ($\mathcal{Q}_m = \exists$). Let $\Pi$ be the finite set of all syntactic **prefixes** $\pi$ of root-to-leaf paths in the syntax tree of $E$ (stopping either at a leaf literal or at some internal node of rank $< m$). Because $E^\circ$ is a tree, **no syntactic operator occurrence $O$ appears twice along any prefix $\pi$**, so the rank-$m$ gates visited along $\pi$ lie in **pairwise distinct** clusters. We claim:
  $$\exists f_m\; \mathrm{Meta}_E(\mathcal{M}, (f_1, \dots, f_m)) \iff \bigvee_{\pi \in \Pi} \exists \bar x_\pi\; \theta_\pi(\vec F_1, \dots, \vec F_{m-1}, \bar x_\pi),$$
  where $\bar x_\pi$ lists the bound variables of all quantifiers strictly before the endpoint of $\pi$, and $\theta_\pi$ asserts:
  1. For every rank-$r$ ($r < m$) quantifier node $O$ (with enclosing branch tuple $\beta$ and unslashed enclosing variables $\bar w_O$) strictly before the endpoint of $\pi$, $G_{O, \beta}(\bar w_O, x_O)$ holds;
  2. For every rank-$r$ ($r < m$) binary connective node $O$ (with branch tuple $\beta$ and unslashed variables $\bar w_O$) strictly before the endpoint of $\pi$ taking child $1$ (resp. $2$) in $\pi$, $P_{O, \beta}(\bar w_O)$ (resp. $Q_{O, \beta}(\bar w_O)$) holds;
  3. At the endpoint $e$ of $\pi$:
     - if $e$ is a leaf literal $L$, then $L(\bar x_\pi)$ holds in $\mathcal{M}$;
     - if $e$ is a rank-$r$ ($r < m$) **conjunctive** quantifier node $O$, then $\neg \exists y\, G_{O, \beta}(\bar w_O, y)$ holds (unresolved conjunctive gate is metatrue);
     - if $e$ is a rank-$r$ ($r < m$) **conjunctive** binary connective node $O$, then $\neg P_{O, \beta}(\bar w_O) \land \neg Q_{O, \beta}(\bar w_O)$ holds;
     - if $e$ is a rank-$r$ ($r < m$) disjunctive node, $\theta_\pi \equiv \mathrm{false}$.

  *($\Rightarrow$)* Given $f_m$ witnessing $\mathrm{Meta}_E(\mathcal{M}, (f_1, \dots, f_m))$, trace from the root downward along resolved children as long as the current node is metatrue; since unresolved disjunctive gates are false, the walk terminates at either a true leaf literal or an unresolved conjunctive gate of rank $< m$ (note: unresolved rank-$m$ gates cannot occur since rank $m$ is disjunctive). The resulting prefix $\pi \in \Pi$ and its variable assignment satisfy (1)–(3).

  *($\Leftarrow$)* Given $\pi \in \Pi$ and $\bar a_\pi \in D^{|\bar x_\pi|}$ satisfying (1)–(3), define a partial $m$-metaselection $f_m$ strictly on the (pairwise distinct!) clusters of rank-$m$ gates strictly before $e$, choosing the child specified by $(\pi, \bar a_\pi)$, and leaving all other rank-$m$ clusters undefined. By bottom-up induction along $\pi$, the endpoint $e$ is metatrue (by (3)), every rank-$m$ gate above $e$ is resolved to its child on $\pi$ (hence metatrue), and every rank-$r$ ($r < m$) gate above $e$ is resolved by $f_r$ to its child on $\pi$ (by (1)–(2), hence metatrue). Thus the root is metatrue.

  For the case where rank $m$ is **conjunctive** ($\mathcal{Q}_m = \forall$), write $\forall f_m\, \mathrm{Meta}_E \equiv \neg \exists f_m\, \neg\mathrm{Meta}_E$ and apply the exact dual condition (stopping at a false literal or an unresolved disjunctive gate of rank $< m$).

  Finally, push all first-order guards $\mathrm{Valid}_r(\vec F_r)$ into the first-order matrix: since $\mathrm{Valid}_r(\vec F_r)$ does not mention $\vec F_{r'}$ for $r' > r$, we have $\exists \vec F_r\, (\mathrm{Valid}_r \land \Psi) \equiv \exists \vec F_r\, \Psi'$ (conjoining $\mathrm{Valid}_r$ inside the matrix) and $\forall \vec F_r\, (\mathrm{Valid}_r \to \Psi) \equiv \forall \vec F_r\, \Psi'$ (disjoining $\neg\mathrm{Valid}_r$ inside the matrix). Thus $E$ is equivalent to a sentence of the form $\mathcal{Q}_1 \vec F_1 \cdots \mathcal{Q}_{m-1} \vec F_{m-1}\, \psi$ with $\psi$ first-order — i.e., in $\Sigma_{m-1}^1$ if $\mathcal{Q}_1 = \exists$, and in $\Pi_{m-1}^1$ if $\mathcal{Q}_1 = \forall$. In particular, for $d \le 2$, $m - 1 \le 1$, so $E \in \Sigma_1^1 \cup \Pi_1^1$. $\square$

---

## 3. Explicit Depth-3 Sentence Defining $\neg\mathrm{WF}(R_1) \land \mathrm{WF}(R_2)$

First define the depth-$2$ sentence $\Phi_1(R_1)$ (rank $1$ disjunctive, rank $2$ conjunctive) over fresh variables $a, c, x, z, u, v, y$:
$$\Phi_1(R_1) \;:=\; \exists^1 a\; \exists^1 c\; \forall^2 x\; \forall^2 z\; \exists^1 u/\{a,c,z\}\; \exists^1 v/\{a,c,x,u\}\; \exists^1 y/\{a,c,z,u,v\}\; M_1,$$
where $M_1 := C_1 \land^2 C_2 \land^2 C_3 \land^2 C_4 \land^2 C_5$ (with all binary connectives unslashed) is the conjunction of five clauses joined by $\lor^1$:
- $C_1$: $(x \neq z) \lor^1 (u \neq c) \lor^1 (v = c)$,
- $C_2$: $(x \neq z) \lor^1 (u = c) \lor^1 (v \neq c)$,
- $C_3$: $(x \neq a) \lor^1 (u = c)$,
- $C_4$: $(u \neq c) \lor^1 (z \neq y) \lor^1 (v = c)$,
- $C_5$: $(u \neq c) \lor^1 R_1(y, x)$.

**Lemma 1.** For every nonempty structure $\mathcal{M} = (D, R_1)$, $\Phi_1(R_1)^{\mathcal{M}} = \mathbf{T} \iff \neg\mathrm{WF}(R_1)$.

*Proof.* Under Description 7.4 (pp. 30–31, and p. 33):
- $a$ has a single gate (choice $a^* \in D$); $c$ depends only on $a$ (so along any winning branch, choice $c^* \in D$).
- $u/\{a,c,z\}$ depends only on $x$; $v/\{a,c,x,u\}$ depends only on $z$; $y/\{a,c,z,u,v\}$ depends only on $x$.
- Every $\lor^1$ gate is unslashed, so for any fixed $(a, c, x, z, u, v, y) \in D^7$, a rank-$1$ choice makes a clause $C_i$ metatrue iff at least one literal of $C_i$ is true at $(a, c, x, z, u, v, y)$.
- Every $\land^2$ gate in $M_1$ is unslashed, so $\forall f_2$ enforces that all five clauses hold for all $(x, z) \in D^2$. Moreover, leaving any of $a, c, u(x), v(z), y(x)$ undefined makes the root metafalse for some $(x, z) \in D^2$ (since unresolved disjunctive gates are false).

Hence $\Phi_1(R_1)^{\mathcal{M}} = \mathbf{T}$ iff there exist $a^*, c^* \in D$ and total functions $u, v, y : D \to D$ such that $C_1$–$C_5$ hold for all $x, z \in D$.

*($\Rightarrow$)* Given such $a^*, c^*, u, v, y$, let $X := \{x \in D : u(x) = c^*\}$. By $C_3$ at $x = a^*$, $a^* \in X$, so $X \neq \emptyset$. By $C_1, C_2$ at $z = x$, $v(x) = c^* \iff x \in X$ for all $x \in D$. For every $x \in X$, $u(x) = c^*$, so $C_5$ gives $R_1(y(x), x)$, and $C_4$ at $z = y(x)$ gives $v(y(x)) = c^*$, i.e. $y(x) \in X$. Thus $X$ has no $R_1$-minimal element, so $\neg\mathrm{WF}(R_1)$.

*($\Leftarrow$)* Given a nonempty $X \subseteq D$ with no $R_1$-minimal element, for each $x \in X$ pick $y_x \in X$ with $R_1(y_x, x)$. Pick $a^* \in X$ and $c^* \in D$; choose $c' \in D \setminus \{c^*\}$ if $|D| \ge 2$, or $c' := c^*$ if $|D| = 1$ (in which case $X = D = \{c^*\}$). Define $u(x) = v(x) := c^*$ for $x \in X$ and $c'$ for $x \notin X$, and $y(x) := y_x$ for $x \in X$ and $c^*$ for $x \notin X$. Then $C_1$–$C_5$ hold for every $(x, z) \in D^2$. *(Check $|D| = 1$: $X = \{c^*\}$, $u = v = y = c^*$, so $C_1$–$C_4$ hold and $C_5$ is $R_1(c^*, c^*)$, matching $\neg\mathrm{WF}(R_1)$.)* $\square$

Next, define $\Phi_2(R_2)$ (rank $2$ conjunctive, rank $3$ disjunctive) over fresh disjoint variables $a', c', x', z', u', v', y'$ by taking the syntactic dual $\neg \Phi_1(R_2)$ (Description 7.5, p. 31, and pp. 33–34: swapping $\exists \leftrightarrow \forall$, $\lor \leftrightarrow \land$, and negating every literal) and shifting ranks $(1, 2) \mapsto (2, 3)$:
$$\Phi_2(R_2) \;:=\; \forall^2 a'\; \forall^2 c'\; \exists^3 x'\; \exists^3 z'\; \forall^2 u'/\{a',c',z'\}\; \forall^2 v'/\{a',c',x',u'\}\; \forall^2 y'/\{a',c',z',u',v'\}\; M_2,$$
where $M_2$ is the $\lor^3$-disjunction of the five $\land^2$-conjunctions $\neg C_1, \dots, \neg C_5$ (with primed variables and $R_2$).

**Lemma 2.** For every nonempty structure $\mathcal{M} = (D, R_2)$, $\Phi_2(R_2)^{\mathcal{M}} = \mathbf{T} \iff \mathrm{WF}(R_2)$.

*Proof.* By structural induction on the syntax tree, for every pair of metaselections $(f_2, f_3)$, $\mathrm{Meta}_{\Phi_2}(\mathcal{M}, (f_2, f_3)) \iff \neg\mathrm{Meta}_{\Phi_1'}(\mathcal{M}, (f_2, f_3))$ (where $\Phi_1'$ is $\Phi_1(R_2)$ with primed variables and ranks $(2, 3)$): literals negate directly; an undefined conjunctive gate in $\Phi_2$ is true while its undefined disjunctive dual in $\Phi_1'$ is false; an undefined disjunctive gate in $\Phi_2$ is false while its undefined conjunctive dual in $\Phi_1'$ is true; resolved gates pass directly to the dual child. Therefore $\forall f_2\, \exists f_3\, \mathrm{Meta}_{\Phi_2} \iff \neg \exists f_2\, \forall f_3\, \mathrm{Meta}_{\Phi_1'} \iff \neg(\neg\mathrm{WF}(R_2)) \iff \mathrm{WF}(R_2)$ by Lemma 1. $\square$

Finally, set
$$\Phi \;:=\; \Phi_1(R_1) \;\land^2\; \Phi_2(R_2).$$

**Lemma 3.** $\Phi$ is a valid ranked IF sentence of ranking depth $3$ (rank $1$: disjunctive; rank $2$: conjunctive; rank $3$: disjunctive), and for every nonempty structure $\mathcal{M} = (D, R_1, R_2)$,
$$\Phi^{\mathcal{M}} = \mathbf{T} \iff \neg\mathrm{WF}(R_1) \land \mathrm{WF}(R_2).$$

*Proof.* All ranks $\{1, 2, 3\}$ appear, each has a single polarity, and $\Phi_1, \Phi_2$ use disjoint bound variables. Since the root $\land^2$ is a singleton rank-$2$ cluster disjoint from the operators of $\Phi_1$ and $\Phi_2$, every $2$-metaselection splits independently as $f_2 = (r_2, f_2^{(1)}, f_2^{(2)})$ with $r_2 \in \{\mathrm{undef}, 1, 2\}$. For $r_2 = \mathrm{undef}$, the root is an unresolved conjunctive gate (metatrue). For $r_2 = 1$, metatruth equals $\mathrm{Meta}_{\Phi_1}(f_1, f_2^{(1)})$ (independent of $f_2^{(2)}, f_3$). For $r_2 = 2$, metatruth equals $\mathrm{Meta}_{\Phi_2}(f_2^{(2)}, f_3)$ (independent of $f_1, f_2^{(1)}$). Hence:
$$\exists f_1\; \forall (r_2, f_2^{(1)}, f_2^{(2)})\; \exists f_3\; \mathrm{Meta}_\Phi \iff \exists f_1\; \Big[\big(\forall f_2^{(1)}\, \mathrm{Meta}_{\Phi_1}(f_1, f_2^{(1)})\big) \land \big(\forall f_2^{(2)}\, \exists f_3\, \mathrm{Meta}_{\Phi_2}(f_2^{(2)}, f_3)\big)\Big]$$
$$\iff \Phi_1(R_1)^{\mathcal{M}} \land \Phi_2(R_2)^{\mathcal{M}} \iff \neg\mathrm{WF}(R_1) \land \mathrm{WF}(R_2)$$
by Lemmas 1 and 2. $\square$

---

## 4. Non-Expressibility in Ranking Depth $\le 2$ (Compactness)

**Lemma 4.** No sentence in $\Sigma_1^1 \cup \Pi_1^1$ is equivalent to $\neg\mathrm{WF}(R_1) \land \mathrm{WF}(R_2)$ over all nonempty $\{R_1, R_2, =\}$-structures — nor over all **countable** nonempty structures (per Section 5, p. 23), nor over the single fixed countably infinite universe $\mathbb{N}^+ = \{1, 2, 3, \dots\}$ (per Section 3, p. 10) — and likewise over $\{R, =\}$ under the quantifier-free encoding $R_1(x,y) :\equiv R(x,x)\land R(y,y)\land R(x,y)\land x\neq y$ and $R_2(x,y) :\equiv \neg R(x,x)\land \neg R(y,y)\land R(x,y)$.

*Proof.*
1. **Not in $\Sigma_1^1$:** Suppose $\neg\mathrm{WF}(R_1) \land \mathrm{WF}(R_2)$ were equivalent to $\exists \vec S\; \psi(R_1, R_2, \vec S)$ with $\psi$ first-order. Consider the countable first-order theory $T$ in signature $\{R_1, R_2, \vec S, a, b, c_0, c_1, \dots\}$ consisting of:
   - $\psi(R_1, R_2, \vec S)$,
   - $R_1(a, b) \land R_1(b, a) \land a \neq b$ (and, for the single-relation encoding, $R(a, a) \land R(b, b)$),
   - $R_2(c_{i+1}, c_i)$ (and $\neg R(c_i, c_i)$) for all $i \in \mathbb{N}$,
   - $c_i \neq c_j$ for all $i < j$ (ensuring every model is infinite, with $a, b \notin \{c_i\}$ also forced whenever $R(a,a), R(b,b), \neg R(c_i,c_i)$ hold; for $\{R_1, R_2, =\}$ add $a \neq c_i, b \neq c_i$ if desired, though infinitude already follows from $c_i \neq c_j$).
   Every finite subset $T_0 \subseteq T$ mentions only $c_0, \dots, c_m$ for some $m$. On the countably infinite structure $D = \mathbb{N}^+ = \{1, 2, 3, \dots\}$ with $a := 1$, $b := 2$, $c_i := i + 3$ ($0 \le i \le m$), $R_1 := \{(1, 2), (2, 1)\}$ (non-well-founded: $\{1, 2\}$ has no minimal element), $R_2 := \{(i+4, i+3) : 0 \le i < m\}$ (finite edge set forming a DAG, with all remaining elements isolated, hence well-founded), and (for the single-relation encoding) $R := R_1 \cup R_2 \cup \{(1, 1), (2, 2)\}$, all axioms of $T_0$ hold and $\neg\mathrm{WF}(R_1) \land \mathrm{WF}(R_2)$ holds, so there exist relations $\vec S$ satisfying $\psi$. By first-order compactness and the Downward Löwenheim–Skolem theorem, $T$ has a **countably infinite** model $\mathcal{M}^*$ (whose domain may be identified with $\mathbb{N}^+ = \{1, 2, 3, \dots\}$). Its reduct to $\{R_1, R_2\}$ satisfies $\exists \vec S\, \psi$, yet $\{c_i^{\mathcal{M}^*} : i \in \mathbb{N}\}$ is a nonempty subset with no $R_2^{\mathcal{M}^*}$-minimal element, contradicting $\mathrm{WF}(R_2^{\mathcal{M}^*})$.

2. **Not in $\Pi_1^1$:** Suppose $\neg\mathrm{WF}(R_1) \land \mathrm{WF}(R_2)$ were equivalent to a $\Pi_1^1$ sentence $\Psi$. Then its negation $\neg\Psi$ is equivalent to a $\Sigma_1^1$ sentence $\exists \vec S\; \chi(R_1, R_2, \vec S)$ ($\chi$ first-order) defining $\mathrm{WF}(R_1) \lor \neg\mathrm{WF}(R_2)$. Consider the countable first-order theory $T'$ consisting of:
   - $\chi(R_1, R_2, \vec S)$,
   - $\forall x, y\; \neg R_2(x, y)$ (so $R_2 = \emptyset$, forcing $\mathrm{WF}(R_2)$ and hence $\mathrm{WF}(R_1)$),
   - $R_1(c_{i+1}, c_i) \land c_{i+1} \neq c_i$ (and $R(c_i, c_i)$ in the single-relation encoding) for all $i \in \mathbb{N}$,
   - $c_i \neq c_j$ for all $i < j$.
   Every finite subset $T'_0 \subseteq T'$ mentions only $c_0, \dots, c_m$, and is satisfied on $D = \mathbb{N}^+ = \{1, 2, 3, \dots\}$ with $c_i := i + 1$ ($0 \le i \le m$), $R_1 := \{(i+2, i+1) : 0 \le i < m\}$ (finite edge set forming a DAG, hence well-founded), $R_2 := \emptyset$, and (for the single-relation encoding) $R := R_1 \cup \{(x, x) : x \in \mathbb{N}^+\}$ (since $\mathrm{WF}(R_1)$ holds, $\exists \vec S\, \chi$ holds). By compactness and Downward Löwenheim–Skolem, $T'$ has a **countably infinite** model $\mathcal{M}^*$ (identifiable with $\mathbb{N}^+ = \{1, 2, 3, \dots\}$) satisfying $\exists \vec S\, \chi$ and $R_2^{\mathcal{M}^*} = \emptyset$ (so $\mathrm{WF}(R_2^{\mathcal{M}^*})$ holds), yet $\{c_i^{\mathcal{M}^*} : i \in \mathbb{N}\}$ has no $R_1^{\mathcal{M}^*}$-minimal element (so $\neg\mathrm{WF}(R_1^{\mathcal{M}^*})$ holds), contradicting $\mathrm{WF}(R_1) \lor \neg\mathrm{WF}(R_2)$. $\square$

*(Remark: for the single-binary-relation encoding $\{R, =\}$, simply replace every literal $R_1(t_1, t_2)$ and $R_2(t_1, t_2)$ in $\Phi$ by its quantifier-free definition in $\{R, =\}$ and convert the resulting quantifier-free matrices $M_1, M_2$ to CNF/DNF using $\land^2, \lor^1$ and $\lor^3, \land^2$ respectively; the ranking depth remains $3$, and Lemma 4 uses the exact same finite-prefix models with $R = R_1 \cup R_2 \cup \{(x, x) : x \in D_1\}$.)*

Combining Section 2 (depth $\le 2 \subseteq \Sigma_1^1 \cup \Pi_1^1$), Lemma 3 ($\Phi$ has depth $3$ and defines $\neg\mathrm{WF}(R_1) \land \mathrm{WF}(R_2)$), and Lemma 4 ($\neg\mathrm{WF}(R_1) \land \mathrm{WF}(R_2) \notin \Sigma_1^1 \cup \Pi_1^1$, over all nonempty structures, all countable nonempty structures, and fixed $\mathbb{N}^+$) proves the **Main Theorem**: ranked IF logic is strictly more expressive than extended IF logic (ranking depth $\le 2$). $\square$

---

## 5. Computational Verification

See [verify.py](verify.py), executed with `.venv/bin/python -B -W error -u targets/japaridze-0906.2154-ranked-if-hierarchy/verify.py` (exit 0, static AST check with zero `float`/`complex`/`Decimal`/`Fraction`/`eval`/`exec` and zero `/` or `//`):
- Exact Definition 7.3 (p. 30) evaluation of Japaridze's Figures 16 & 17 (pp. 34–35) on interpretations $\dagger$ and $\ddagger$.
- Exact path-prefix characterization vs. brute-force partial-metaselection enumeration on slashed depth-2 and depth-3 formulas (48 `(formula, model)` pairs).
- Syntax check of $\Phi_1, \Phi_2, \Phi$, explicit `collect_clusters(build_phi1(), (0, 1))` single-variable dependency assertion (`qa: (), qc: ('a',), qx: ('a', 'c'), qz: ('a', 'c', 'x'), qu: ('x',), qv: ('z',), qy: ('x',)`), regression test confirming the old missing-`u` bug evaluates to `True` on well-founded `D=(0,1), R1={(1,0)}`, AST-driven literal evaluation of `build_phi1()` matching `has_cycle` on all $|D| = 1, 2$ graphs (and exhaustive pairs check across all 4 pairs at $|D| = 1$ and 256 pairs at $|D| = 2$), plus analytical checks on all 512 digraphs at $|D| = 3$.
- Verification of the finite-prefix compactness witness models and single-binary-relation encoding for $m = 1, \dots, 8$.
