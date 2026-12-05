# Proof of Kripke Completeness for $\mathbf{LBiKt}$ and $\mathbf{DBiKt}$ (`arXiv:1006.4793v2`)

**Main Theorem (Kripke Completeness of $\mathbf{LBiKt}$ and $\mathbf{DBiKt}$).**
Let $\mathrm{BiKt}$ denote the Kripke semantics of Goré–Postniece–Tiu (`arXiv:1006.4793v2` §7, `semantics.tex` Fig. 5).
1. **Formula completeness:** For every $\mathrm{BiKt}$-formula $A$, $A$ is $\mathrm{BiKt}$-valid if and only if $\emptyset \triangleright A$ is cut-free derivable in $\mathbf{LBiKt}$ (equivalently, derivable in $\mathbf{DBiKt}$).
2. **Nested-sequent completeness:** For every nested sequent $X \triangleright Y$, $X \triangleright Y$ is $\mathrm{BiKt}$-valid if and only if $X \triangleright Y$ is cut-free derivable in $\mathbf{LBiKt}$ (equivalently, derivable in $\mathbf{DBiKt}$).

Formula soundness ($\Leftarrow$ in part 1) is Theorem 7.1 of `arXiv:1006.4793v2` (nested-sequent soundness in part 2 follows by combining Theorem 7.1 with Lemma 2, see §4); equivalence of derivability in $\mathbf{LBiKt}$, cut-free $\mathbf{LBiKt}$, and $\mathbf{DBiKt}$ is Theorems 4.11 and 5.16 of `arXiv:1006.4793v2`. It suffices to prove formula completeness ($\Rightarrow$ in part 1) and Lemma 2 for $\mathbf{LBiKt}$.

---

## 1. Preliminaries & Derived Rules in $\mathbf{LBiKt}$

Recall the $\mathbf{LBiKt}$ grammar (`nested.tex` L26–43) over a set `Atoms` of propositional variables:
$$A ::= p \mid \top \mid \bot \mid A \to A \mid A \prec A \mid A \land A \mid A \lor A \mid \square A \mid \lozenge A \mid \blacksquare A \mid \blacklozenge A,$$
$$X ::= \emptyset \mid A \mid (X, X) \mid X \triangleright X \mid \circ X \mid \bullet X,$$
with `,` associative, commutative, and having unit $\emptyset$. Write $\vdash X \triangleright Y$ for derivability of the nested sequent $X \triangleright Y$ in $\mathbf{LBiKt}$ (Fig. 2 of `1006.4793v2`). Note that $\mathbf{LBiKt}$ includes $id$, $\bot_L$, $\top_R$, weakening ($w_L, w_R$), contraction ($c_L, c_R$), $s_L, s_R, \triangleright_L, \triangleright_R$, the invertible residuation rules $rp_\circ$ ($\bullet X \triangleright Y \iff X \triangleright \circ Y$) and $rp_\bullet$ ($\circ X \triangleright Y \iff X \triangleright \bullet Y$), and $cut$.

**Lemma 1 (Derived $\mathbf{LBiKt}$ Sequent Laws).** All of the following hold in $\mathbf{LBiKt}$ for all formulae $A, B, C, C_i, D, D_j$ and structures $X, Y, Z$:
1. **Conjunction/Disjunction & Intuitionistic Adjunction:**
   - $\vdash X \triangleright A_1 \land A_2 \iff (\vdash X \triangleright A_1 \text{ and } \vdash X \triangleright A_2)$, and $\vdash A_1, A_2 \triangleright A_1 \land A_2$.
   - $\vdash A_1 \lor A_2 \triangleright A_1, A_2$, and $\vdash X, A_1 \lor A_2 \triangleright Y \iff (\vdash X, A_1 \triangleright Y \text{ and } \vdash X, A_2 \triangleright Y)$.
   - $\vdash X, A \triangleright B \iff \vdash X \triangleright A \to B$, and $\vdash \emptyset \triangleright Y \iff \vdash \top \triangleright Y$, and $\vdash X \triangleright \emptyset \iff \vdash X \triangleright \bot$.
2. **Co-implication ($\prec$) Laws:**
   - $\vdash A \triangleright B \lor (A \prec B)$ (and $\vdash A \triangleright B, A \prec B$).
   - If $\vdash A \triangleright B, Y$, then $\vdash X, A \prec B \triangleright Y$.
3. **Modal & Tense Adjunction Counits:**
   - $\vdash \lozenge \blacksquare B \triangleright B$ and $\vdash \blacklozenge \square A \triangleright A$.
4. **Distribution over $\lor$ and $\land$:**
   - $\vdash \lozenge(B_1 \lor \dots \lor B_k) \triangleright \lozenge B_1, \dots, \lozenge B_k$ and $\vdash \blacklozenge(B_1 \lor \dots \lor B_k) \triangleright \blacklozenge B_1, \dots, \blacklozenge B_k$ ($k \ge 1$).
   - $\vdash \square C_1, \dots, \square C_r \triangleright \square(C_1 \land \dots \land C_r)$ and $\vdash \blacksquare C_1, \dots, \blacksquare C_r \triangleright \blacksquare(C_1 \land \dots \land C_r)$ ($r \ge 1$).
   - $\vdash \top \triangleright \square \top$ and $\vdash \top \triangleright \blacksquare \top$.
5. **Monotonicity of $\lozenge, \blacklozenge, \square, \blacksquare$:**
   - If $\vdash A \triangleright B$, then $\vdash \lozenge A \triangleright \lozenge B$ and $\vdash \blacklozenge A \triangleright \blacklozenge B$.
   - If $\vdash A \triangleright B$, then $\vdash \square A \triangleright \square B$ and $\vdash \blacksquare A \triangleright \blacksquare B$.
6. **Mixed Tense–Box Modus Ponens:**
   - $\vdash D, \square(\blacklozenge D \to B) \triangleright \square B$, and $\vdash D, \blacksquare(\lozenge D \to B) \triangleright \blacksquare B$.
   - Consequently, for any $r, s \ge 0$, if $\vdash C_1, \dots, C_r, \blacklozenge D_1, \dots, \blacklozenge D_s \triangleright A$, then $\vdash \square C_1, \dots, \square C_r, D_1, \dots, D_s \triangleright \square A$; symmetrically, if $\vdash C_1, \dots, C_r, \lozenge D_1, \dots, \lozenge D_s \triangleright A$, then $\vdash \blacksquare C_1, \dots, \blacksquare C_r, D_1, \dots, D_s \triangleright \blacksquare A$.

*Proof.*
- **(1):** Standard from $\land_L, \land_R, \lor_L, \lor_R, \to_L, \to_R, \top_R, \bot_L, w_L, w_R, cut$. For the reverse direction of $\to$: cut $\vdash X \triangleright A \to B$ with $\frac{A \triangleright A, B \quad A, B \triangleright B}{A, A \to B \triangleright B}\;{\to_L}$ (where both premises are instances of $id$) to get $\vdash X, A \triangleright B$.
- **(2):** Apply $\prec_R$ to $A \triangleright A, B$ ($id$) and $A, B \triangleright B$ ($id$) to obtain $\vdash A \triangleright A \prec B, B$, hence $\vdash A \triangleright B \lor (A \prec B)$ via $\lor_R$ and $c_R$. The second statement is literally rule $\prec_L$.
- **(3):** From $id: B \triangleright B$, $\blacksquare_L$ yields $\blacksquare B \triangleright \bullet B$; $rp_\bullet$ yields $\circ \blacksquare B \triangleright B$; $\lozenge_L$ yields $\lozenge \blacksquare B \triangleright B$. Symmetrically, $id: A \triangleright A \xrightarrow{\square_L} \square A \triangleright \circ A \xrightarrow{rp_\circ} \bullet \square A \triangleright A \xrightarrow{\blacklozenge_L} \blacklozenge \square A \triangleright A$.
- **(4):** For $\lozenge$, let $S := (\lozenge B_1, \dots, \lozenge B_k)$. For each $i \in \{1, \dots, k\}$, applying $\lozenge_R$ to $id: B_i \triangleright B_i$ gives $\circ B_i \triangleright \lozenge B_i$, and cutting against $id: \lozenge B_i \triangleright S$ gives $\circ B_i \triangleright S$, whence $rp_\bullet$ gives $B_i \triangleright \bullet S$. Repeated $\lor_L$ yields $B_1 \lor \dots \lor B_k \triangleright \bullet S$, and $rp_\bullet$ followed by $\lozenge_L$ yields $\lozenge(B_1 \lor \dots \lor B_k) \triangleright \lozenge B_1, \dots, \lozenge B_k$. The $\blacklozenge$ case is identical using $\blacklozenge_R, rp_\circ, \blacklozenge_L$.
  For $\square$: for each $i \in \{1, \dots, r\}$, $\square_L$ on $C_i \triangleright C_i$ gives $\square C_i \triangleright \circ C_i$, weakening gives $\square C_1, \dots, \square C_r \triangleright \circ C_i$, and $rp_\circ$ gives $\bullet(\square C_1, \dots, \square C_r) \triangleright C_i$. Repeated $\land_R$ gives $\bullet(\square C_1, \dots, \square C_r) \triangleright C_1 \land \dots \land C_r$; then $rp_\circ$ and $\square_R$ give $\square C_1, \dots, \square C_r \triangleright \square(C_1 \land \dots \land C_r)$. For $r = 0$, $\top_R \xrightarrow{w_L} \bullet \top \triangleright \top \xrightarrow{rp_\circ} \top \triangleright \circ \top \xrightarrow{\square_R} \top \triangleright \square \top$. The $\blacksquare$ case is symmetric.
- **(5):** From $A \triangleright B$, $\lozenge_R$ gives $\circ A \triangleright \lozenge B$ and $\lozenge_L$ gives $\lozenge A \triangleright \lozenge B$; $\square_L$ gives $\square A \triangleright \circ B$ and $\square_R$ gives $\square A \triangleright \square B$. Symmetrically for $\blacklozenge, \blacksquare$.
- **(6):** From $id: D \triangleright D$, apply $\blacklozenge_R$ ($\bullet D \triangleright \blacklozenge D$), $rp_\circ$ ($D \triangleright \circ \blacklozenge D$), $w_L$ ($D, \square(\blacklozenge D \to B) \triangleright \circ \blacklozenge D$), and $rp_\circ$ to obtain $\vdash \bullet(D, \square(\blacklozenge D \to B)) \triangleright \blacklozenge D$. On the other hand, $\square_L$ on $id$ gives $\square(\blacklozenge D \to B) \triangleright \circ(\blacklozenge D \to B)$; $w_L$ and $rp_\circ$ give $\vdash \bullet(D, \square(\blacklozenge D \to B)) \triangleright \blacklozenge D \to B$. Cutting both against $\blacklozenge D, (\blacklozenge D \to B) \triangleright B$ (from $\to_L$) and contracting via $c_L$ gives $\vdash \bullet(D, \square(\blacklozenge D \to B)) \triangleright B$; applying $rp_\circ$ and $\square_R$ gives $\vdash D, \square(\blacklozenge D \to B) \triangleright \square B$.
  Now suppose $\vdash C_1, \dots, C_r, \blacklozenge D_1, \dots, \blacklozenge D_s \triangleright A$. Let $C := C_1 \land \dots \land C_r$ if $r \ge 1$, else $C := \top$ (using $w_L$). By $\land_L$, $s$ applications of $\to_R$, and (5), $\vdash \square C \triangleright \square(\blacklozenge D_s \to (\dots \to (\blacklozenge D_1 \to A)\dots))$. Applying $\vdash D_j, \square(\blacklozenge D_j \to E) \triangleright \square E$ repeatedly via $cut$ for $j = s, s-1, \dots, 1$ yields $\vdash \square C, D_1, \dots, D_s \triangleright \square A$. If $r \ge 1$, cutting against $\vdash \square C_1, \dots, \square C_r \triangleright \square C$ from (4) yields $\vdash \square C_1, \dots, \square C_r, D_1, \dots, D_s \triangleright \square A$. If $r = 0$ ($C = \top$), cutting against $\vdash \top \triangleright \square \top$ from (4) and then against $\vdash \emptyset \triangleright \top$ ($\top_R$, equivalently Lemma 1(1)) yields $\vdash D_1, \dots, D_s \triangleright \square A$ (including $r = s = 0$). The $(\lozenge, \blacksquare)$ statement is obtained by exchanging $(\square, \blacklozenge, \circ, \bullet)$ with $(\blacksquare, \lozenge, \bullet, \circ)$. $\square$

*(All derivations in Lemma 1 and the structural translation steps in Lemma 2 are mechanically verified in [`verify.py`](verify.py) `[1]`.)*

**Lemma 2 (Nested Sequent $\tau$-Equivalence).** Extending Fig. 1 of `1006.4793v2` with $\tau^-(\emptyset) = \top$ and $\tau^+(\emptyset) = \bot$ (where `,` is taken modulo ACU, so $\tau^\pm$ is well-defined up to provable ACU equivalence of $\land/\lor$ with units $\top/\bot$, and the lemma holds for any chosen parenthesization/ordering representative), for every nested sequent $X \triangleright Y$,
$$\vdash_{\mathbf{LBiKt}} X \triangleright Y \quad \Longleftrightarrow \quad \vdash_{\mathbf{LBiKt}} \emptyset \triangleright \tau(X \triangleright Y).$$

*Proof.* We prove simultaneously by structural induction on structures $X, Y$ that for all structures $Z$:
(a) $\vdash X \triangleright Z \iff \vdash \tau^-(X) \triangleright Z$, and (b) $\vdash Z \triangleright Y \iff \vdash Z \triangleright \tau^+(Y)$.
- Base $X = \emptyset$ (resp. $Y = \emptyset$): $\vdash \emptyset \triangleright Z \iff \vdash \top \triangleright Z$ and $\vdash Z \triangleright \emptyset \iff \vdash Z \triangleright \bot$ by Lemma 1(1).
- Base $X = A$ (resp. $Y = A$): $\tau^-(A) = \tau^+(A) = A$, trivial.
- Comma $(X_1, X_2)$: notice $\triangleright_R$ ($X_1, X_2 \triangleright Z \implies X_1 \triangleright (X_2 \triangleright Z)$) and $s_R$ with $Y_1 = \emptyset$ ($X_1 \triangleright (X_2 \triangleright Z) \implies X_1, X_2 \triangleright Z$) are mutual inverses in $\mathbf{LBiKt}$. Applying (a) to $X_1$, then $s_R/\triangleright_R$, commutativity of comma, (a) to $X_2$, and $\land_L$ / $\vdash \tau^-(X_1), \tau^-(X_2) \triangleright \tau^-(X_1) \land \tau^-(X_2)$ gives $\vdash X_1, X_2 \triangleright Z \iff \vdash \tau^-(X_1, X_2) \triangleright Z$. Symmetrically, $\triangleright_L$ ($Z \triangleright Y_1, Y_2 \implies (Z \triangleright Y_1) \triangleright Y_2$) and $s_L$ with $X_2 = \emptyset$ ($(Z \triangleright Y_1) \triangleright Y_2 \implies Z \triangleright Y_1, Y_2$) are mutual inverses, reducing $(Y_1, Y_2)$ on the RHS to (b) on $Y_1, Y_2$ and $\lor_R, \lor_L$.
- Nested $\triangleright$:
  - On LHS ($X = X_1 \triangleright X_2$): $s_L$ (with empty side antecedent) and $\triangleright_L$ give $\vdash (X_1 \triangleright X_2) \triangleright Z \iff \vdash X_1 \triangleright X_2, Z$. Applying IH(a) to the strict substructure $X_1$ yields $\vdash \tau^-(X_1) \triangleright X_2, Z$. Isolating $X_2$ via the mutual inverses $\triangleright_L$ and $s_L$ (using commutativity of comma) and applying IH(b) to the strict substructure $X_2$ yields
    $$\vdash \tau^-(X_1) \triangleright X_2, Z \stackrel{\triangleright_L / s_L}{\iff} \vdash (\tau^-(X_1) \triangleright Z) \triangleright X_2 \stackrel{\text{IH(b) on } X_2}{\iff} \vdash (\tau^-(X_1) \triangleright Z) \triangleright \tau^+(X_2) \stackrel{s_L / \triangleright_L}{\iff} \vdash \tau^-(X_1) \triangleright \tau^+(X_2), Z.$$
    By Lemma 1(2) ($\prec_L$ with empty side antecedent, and $cut$ with $\vdash \tau^-(X_1) \triangleright \tau^+(X_2), \tau^-(X_1) \prec \tau^+(X_2)$), this holds iff $\vdash \tau^-(X_1) \prec \tau^+(X_2) \triangleright Z$.
  - On RHS ($Y = Y_1 \triangleright Y_2$): $s_R$ (with empty side succedent) and $\triangleright_R$ give $\vdash Z \triangleright (Y_1 \triangleright Y_2) \iff \vdash Z, Y_1 \triangleright Y_2$. Applying IH(b) to the strict substructure $Y_2$ yields $\vdash Z, Y_1 \triangleright \tau^+(Y_2)$. Isolating $Y_1$ via the mutual inverses $\triangleright_R$ and $s_R$ (using commutativity of comma) and applying IH(a) to the strict substructure $Y_1$ yields
    $$\vdash Z, Y_1 \triangleright \tau^+(Y_2) \stackrel{\triangleright_R / s_R}{\iff} \vdash Y_1 \triangleright (Z \triangleright \tau^+(Y_2)) \stackrel{\text{IH(a) on } Y_1}{\iff} \vdash \tau^-(Y_1) \triangleright (Z \triangleright \tau^+(Y_2)) \stackrel{s_R / \triangleright_R}{\iff} \vdash Z, \tau^-(Y_1) \triangleright \tau^+(Y_2).$$
    By Lemma 1(1), this holds iff $\vdash Z \triangleright \tau^-(Y_1) \to \tau^+(Y_2)$.
- Modal/Tense $\circ, \bullet$:
  - On LHS ($X = \circ X_1$): $\vdash \circ X_1 \triangleright Z \stackrel{rp_\bullet}{\iff} \vdash X_1 \triangleright \bullet Z \stackrel{\text{IH}}{\iff} \vdash \tau^-(X_1) \triangleright \bullet Z \stackrel{rp_\bullet}{\iff} \vdash \circ \tau^-(X_1) \triangleright Z$. By $\lozenge_L$ and $cut$ with $\circ \tau^-(X_1) \triangleright \lozenge \tau^-(X_1)$ ($\lozenge_R$ on $id$), this holds iff $\vdash \lozenge \tau^-(X_1) \triangleright Z$. The $\bullet X_1$ case is symmetric via $rp_\circ, \blacklozenge_L, \blacklozenge_R$.
  - On RHS ($Y = \circ Y_1$): $\vdash Z \triangleright \circ Y_1 \stackrel{rp_\circ}{\iff} \vdash \bullet Z \triangleright Y_1 \stackrel{\text{IH}}{\iff} \vdash \bullet Z \triangleright \tau^+(Y_1) \stackrel{rp_\circ}{\iff} \vdash Z \triangleright \circ \tau^+(Y_1)$. By $\square_R$ and $cut$ with $\square \tau^+(Y_1) \triangleright \circ \tau^+(Y_1)$ ($\square_L$ on $id$), this holds iff $\vdash Z \triangleright \square \tau^+(Y_1)$. The $\bullet Y_1$ case is symmetric via $rp_\bullet, \blacksquare_R, \blacksquare_L$.

Applying (a) and (b) to $X \triangleright Y$ and then Lemma 1(1) ($\vdash \tau^-(X) \triangleright \tau^+(Y) \iff \vdash \emptyset \triangleright \tau^-(X) \to \tau^+(Y)$) yields the lemma. $\square$

---

## 2. Prime Theories and the Prime Extension Lemma

Let $\mathrm{Fm}$ be the set of all $\mathrm{BiKt}$-formulae. For sets of formulae $S, U \subseteq \mathrm{Fm}$, write $S \Vdash_{\mathrm{L}} U$ (syntactic entailment) if there exist finite tuples $B_1, \dots, B_m \in S$ ($m \ge 0$) and $C_1, \dots, C_k \in U$ ($k \ge 0$) such that
$$\vdash_{\mathbf{LBiKt}} (B_1, \dots, B_m \triangleright C_1, \dots, C_k)$$
(where $m = 0$ denotes $\emptyset$ and $k = 0$ denotes $\emptyset$). Write $S \nVdash_{\mathrm{L}} U$ otherwise. We write $S \vdash A$ for $S \Vdash_{\mathrm{L}} \{A\}$.

A set $x \subseteq \mathrm{Fm}$ is a **prime theory** if:
1. $\bot \notin x$ (consistency: $x \nVdash_{\mathrm{L}} \emptyset$),
2. $x$ is deductively closed: if $x \vdash A$ then $A \in x$, and
3. $x$ is prime: if $A \lor B \in x$, then $A \in x$ or $B \in x$.

**Lemma 3 (Prime Extension Lemma).** Let $S, U \subseteq \mathrm{Fm}$ satisfy $S \nVdash_{\mathrm{L}} U$. Then there exists a prime theory $x$ such that $S \subseteq x$ and $x \cap U = \emptyset$.

*Proof.* Let $\mathcal{P}$ be the family of all pairs $(S', U')$ of subsets of $\mathrm{Fm}$ such that $S \subseteq S'$, $U \subseteq U'$, and $S' \nVdash_{\mathrm{L}} U'$, ordered coordinatewise by inclusion. Because any derivation $\vdash_{\mathbf{LBiKt}} B_1, \dots, B_m \triangleright C_1, \dots, C_k$ uses only finitely many formulae, the union of any chain in $\mathcal{P}$ lies in $\mathcal{P}$. By Zorn's Lemma, $\mathcal{P}$ has a maximal element $(x, \bar{x})$.
- **Totality ($x \cup \bar{x} = \mathrm{Fm}$):** If $A \notin x \cup \bar{x}$, by maximality $(x \cup \{A\}, \bar{x}) \notin \mathcal{P}$ and $(x, \bar{x} \cup \{A\}) \notin \mathcal{P}$, so there exist finite $X_1, X_2 \subseteq x$ and $Y_1, Y_2 \subseteq \bar{x}$ with $\vdash_{\mathbf{LBiKt}} X_1, A \triangleright Y_1$ and $\vdash_{\mathbf{LBiKt}} X_2 \triangleright A, Y_2$. Applying $cut$ yields $\vdash_{\mathbf{LBiKt}} X_1, X_2 \triangleright Y_1, Y_2$, contradicting $x \nVdash_{\mathrm{L}} \bar{x}$.
- **Consistency & Closure:** Since $\bot \triangleright \emptyset$ ($\bot_L$), $\bot \notin x$ (so $x \nVdash_{\mathrm{L}} \emptyset$). If $x \vdash A$ and $A \notin x$, then $A \in \bar{x}$, contradicting $x \nVdash_{\mathrm{L}} \bar{x}$.
- **Primality:** If $A \lor B \in x$ and $A, B \notin x$, then $A, B \in \bar{x}$; since $\vdash_{\mathbf{LBiKt}} A \lor B \triangleright A, B$ (by $\lor_L$ on $A \triangleright A, B$ and $B \triangleright A, B$), we obtain $x \Vdash_{\mathrm{L}} \bar{x}$, contradiction.

Thus $x$ is a prime theory with $S \subseteq x$ and $x \cap U = \emptyset$. $\square$

---

## 3. Canonical Model, Truth Lemma, and Frame Conditions $\mathrm{F1}\lozenge, \mathrm{F2}\square$

Define the **canonical model** $\mathcal{M}_{\mathrm{can}} := \langle W_{\mathrm{can}}, \le, R_\lozenge, R_\square, V \rangle$ by:
- $W_{\mathrm{can}} := \{ x \subseteq \mathrm{Fm} \mid x \text{ is a prime theory} \}$ (non-empty: consider the 1-world $\mathrm{BiKt}$-model $W_0 = \{w_0\}$, $\le_0 = \{(w_0, w_0)\}$, $R_\lozenge = R_\square = \emptyset$, $V_0 \equiv \emptyset$, in which $w_0 \not\Vdash \bot$; by Theorem 7.1 (Soundness of $\mathbf{LBiKt}$, `arXiv:1006.4793v2`), $\nvdash_{\mathbf{LBiKt}} \emptyset \triangleright \bot$. Hence $\{\top\} \nVdash_{\mathrm{L}} \emptyset$—since any derivation $\vdash \top, \dots, \top \triangleright \emptyset$ would yield $\vdash \emptyset \triangleright \bot$ via $c_L$ and Lemma 1(1)—so Lemma 3 yields at least one prime theory).
- $x \le y \iff x \subseteq y$ (clearly reflexive and transitive).
- $x R_\lozenge y \iff (\forall C \in \mathrm{Fm}.\; C \in y \Rightarrow \lozenge C \in x) \;\land\; (\forall B \in \mathrm{Fm}.\; \blacksquare B \in y \Rightarrow B \in x)$.
- $x R_\square y \iff (\forall A \in \mathrm{Fm}.\; \square A \in x \Rightarrow A \in y) \;\land\; (\forall D \in \mathrm{Fm}.\; D \in x \Rightarrow \blacklozenge D \in y)$.
- $V(p) := \{ x \in W_{\mathrm{can}} \mid p \in x \}$ for each $p \in \mathrm{Atoms}$. (Persistence holds immediately since $x \le y \iff x \subseteq y$.)

**Lemma 4 (Canonical Frame Conditions $\mathrm{F1}\lozenge$ and $\mathrm{F2}\square$).** The canonical frame $\langle W_{\mathrm{can}}, \le, R_\lozenge, R_\square \rangle$ satisfies both $\mathrm{F1}\lozenge$ and $\mathrm{F2}\square$.

*Proof.*
- **Verification of $\mathrm{F1}\lozenge$:** Suppose $x, y, z \in W_{\mathrm{can}}$ satisfy $x \le y$ (i.e., $x \subseteq y$) and $x R_\lozenge z$. We must find $w \in W_{\mathrm{can}}$ such that $y R_\lozenge w$ and $z \le w$ (i.e., $z \subseteq w$). Set
  $$S := z, \qquad U := \{ C \in \mathrm{Fm} \mid \lozenge C \notin y \} \cup \{ \blacksquare B \in \mathrm{Fm} \mid B \notin y \}.$$
  Suppose for contradiction that $S \Vdash_{\mathrm{L}} U$. Then there exist $A_1, \dots, A_m \in z$ ($m \ge 0$), $C_1, \dots, C_k$ with $\lozenge C_i \notin y$ ($k \ge 0$), and $B_1, \dots, B_r$ with $B_j \notin y$ ($r \ge 0$) such that
  $$\vdash A_1, \dots, A_m \triangleright C_1, \dots, C_k, \blacksquare B_1, \dots, \blacksquare B_r.$$
  Let $A := A_1 \land \dots \land A_m$ if $m \ge 1$, or $A := \top$ if $m = 0$ (since $z$ is deductively closed, $A \in z$). Repeated $\land_L$ and $c_L$ (or $w_L$ if $m = 0$) collapse the antecedent to $A$, and repeated $\lor_R$ and $c_R$ (or $w_R$ if $k = r = 0$) collapse the succedent to obtain
  $$\vdash A \triangleright C_1 \lor \dots \lor C_k \lor \blacksquare B_1 \lor \dots \lor \blacksquare B_r$$
  (or $\vdash A \triangleright \bot$ if $k = r = 0$).
  - If $k = r = 0$, applying Lemma 1(5) gives $\vdash \lozenge A \triangleright \lozenge \bot$, and since $\vdash \lozenge \bot \triangleright \bot$ (from $\bot_L: \bot \triangleright \bullet \bot \xrightarrow{rp_\bullet} \circ \bot \triangleright \bot \xrightarrow{\lozenge_L} \lozenge \bot \triangleright \bot$), we get $\vdash \lozenge A \triangleright \bot$. Since $A \in z$ and $x R_\lozenge z$, $\lozenge A \in x \subseteq y$, so $\bot \in y$, contradicting consistency of $y$.
  - Otherwise ($k + r \ge 1$), by Lemma 1(5), Lemma 1(4), and Lemma 1(3) ($\lozenge \blacksquare B_j \triangleright B_j$):
    $$\vdash \lozenge A \triangleright \lozenge C_1, \dots, \lozenge C_k, B_1, \dots, B_r.$$
    Since $A \in z$ and $x R_\lozenge z$, $\lozenge A \in x \subseteq y$. Because $y$ is deductively closed and prime, either some $\lozenge C_i \in y$ or some $B_j \in y$, contradicting the definition of $U$.

  Hence $S \nVdash_{\mathrm{L}} U$. By Lemma 3, there exists $w \in W_{\mathrm{can}}$ with $z = S \subseteq w$ (so $z \le w$) and $w \cap U = \emptyset$ (so $y R_\lozenge w$).

- **Verification of $\mathrm{F2}\square$:** Suppose $x, y, z \in W_{\mathrm{can}}$ satisfy $x R_\square y$ and $y \le z$ (i.e., $y \subseteq z$). We must find $w \in W_{\mathrm{can}}$ such that $x \le w$ (i.e., $x \subseteq w$) and $w R_\square z$. Set
  $$S := x, \qquad U := \{ \square A \in \mathrm{Fm} \mid A \notin z \} \cup \{ D \in \mathrm{Fm} \mid \blacklozenge D \notin z \}.$$
  Suppose for contradiction that $S \Vdash_{\mathrm{L}} U$. Then there exist $P \in x$ (taking a conjunction via $\land_L, c_L$, or $\top$ via $w_L$), $\square A_1, \dots, \square A_k$ with $A_i \notin z$, and $D_1, \dots, D_r$ with $\blacklozenge D_j \notin z$ such that
  $$\vdash P \triangleright \square A_1, \dots, \square A_k, D_1, \dots, D_r.$$
  - If $k = r = 0$, $\vdash P \triangleright \bot$ (via $w_R$ from $\vdash P \triangleright \emptyset$); by Lemma 1(5) and $\vdash \blacklozenge \bot \triangleright \bot$ (via $\bot_L, rp_\circ, \blacklozenge_L$), $\vdash \blacklozenge P \triangleright \bot$. Since $P \in x$ and $x R_\square y$, $\blacklozenge P \in y \subseteq z$, giving $\bot \in z$, contradiction.
  - Otherwise ($k + r \ge 1$), applying Lemma 1(5), Lemma 1(4) for $\blacklozenge$, and Lemma 1(3) ($\blacklozenge \square A_i \triangleright A_i$) gives
    $$\vdash \blacklozenge P \triangleright A_1, \dots, A_k, \blacklozenge D_1, \dots, \blacklozenge D_r.$$
    Since $P \in x$ and $x R_\square y$, we have $\blacklozenge P \in y \subseteq z$. By deductive closure and primality of $z$, either some $A_i \in z$ or some $\blacklozenge D_j \in z$, contradicting the definition of $U$.

  Hence $S \nVdash_{\mathrm{L}} U$. By Lemma 3, there exists $w \in W_{\mathrm{can}}$ with $x = S \subseteq w$ (so $x \le w$) and $w \cap U = \emptyset$ (so $w R_\square z$). $\square$

**Lemma 5 (Truth Lemma).** For every formula $A \in \mathrm{Fm}$ and every $x \in W_{\mathrm{can}}$,
$$\mathcal{M}_{\mathrm{can}}, x \Vdash A \quad \Longleftrightarrow \quad A \in x.$$

*Proof.* By structural induction on $A$. Note first that $x \not\Vdash B$ in $\mathcal{M}_{\mathrm{can}}$ means $B \notin x$ by the IH and persistence of $x \subseteq y$ (reflexivity $x \le x$ gives $x \not\Vdash B \implies B \notin x$; conversely if $B \notin x$, then $x \le x$ and $x \not\Vdash B$).
- **$\top, \bot, p \in \mathrm{Atoms}$:** Immediate from $\bot \notin x$, $\top \in x$, and definition of $V(p)$.
- **$A \land B, A \lor B$:** By Lemma 1(1) and primality of $x$.
- **$A \to B$:**
  - ($\Leftarrow$): If $A \to B \in x$ and $y \ge x$ ($x \subseteq y$) satisfies $A \in y$, then $A \to B, A \in y$ implies $B \in y$ by Lemma 1(1).
  - ($\Rightarrow$): Suppose $A \to B \notin x$. Then $x \cup \{A\} \nVdash_{\mathrm{L}} \{B\}$ (otherwise $x, A \triangleright B \implies x \triangleright A \to B$ by $\to_R$, so $A \to B \in x$). By Lemma 3, there exists $y \in W_{\mathrm{can}}$ with $x \subseteq y$ ($x \le y$), $A \in y$, and $B \notin y$. By IH, $y \Vdash A$ and $y \not\Vdash B$, so $x \not\Vdash A \to B$.
- **$A \prec B$:**
  - ($\Leftarrow$): If $A \prec B \in x$, suppose for contradiction $\{A\} \Vdash_{\mathrm{L}} \{B\} \cup (\mathrm{Fm} \setminus x)$. Then there exist $C_1, \dots, C_k \notin x$ ($k \ge 0$) with $\vdash A \triangleright B, C_1, \dots, C_k$. By Lemma 1(2) ($\prec_L$), $\vdash A \prec B \triangleright C_1, \dots, C_k$. Since $A \prec B \in x$, primality and deductive closure of $x$ yield some $C_i \in x$ (or $\bot \in x$ if $k=0$), contradiction. By Lemma 3, there exists $y \in W_{\mathrm{can}}$ with $A \in y$, $B \notin y$, and $y \cap (\mathrm{Fm} \setminus x) = \emptyset$ (so $y \subseteq x$, i.e., $y \le x$). By IH, $y \Vdash A$ and $y \not\Vdash B$, hence $x \Vdash A \prec B$.
  - ($\Rightarrow$): If $x \Vdash A \prec B$, there is $y \le x$ ($y \subseteq x$) with $A \in y$ and $B \notin y$ by IH. By Lemma 1(2), $\vdash A \triangleright B \lor (A \prec B)$, so $B \lor (A \prec B) \in y$. Primality of $y$ and $B \notin y$ give $A \prec B \in y \subseteq x$.
- **$\lozenge A$:**
  - ($\Rightarrow$): If $x \Vdash \lozenge A$, there exists $y \in W_{\mathrm{can}}$ with $x R_\lozenge y$ and $y \Vdash A$; by IH $A \in y$, so $\lozenge A \in x$ by definition of $R_\lozenge$.
  - ($\Leftarrow$): Suppose $\lozenge A \in x$. Set $S := \{A\}$ and $U := \{C \in \mathrm{Fm} \mid \lozenge C \notin x\} \cup \{\blacksquare B \in \mathrm{Fm} \mid B \notin x\}$. Exactly as in Lemma 4 ($\mathrm{F1}\lozenge$), if $S \Vdash_{\mathrm{L}} U$, applying Lemma 1(5), 1(4), and 1(3) ($\lozenge \blacksquare B \triangleright B$) yields $\lozenge A \in x \implies \bot \in x$ or some $\lozenge C_i \in x$ or $B_j \in x$, contradiction. By Lemma 3, there exists $y \in W_{\mathrm{can}}$ with $A \in y$ and $y \cap U = \emptyset$ (so $x R_\lozenge y$). By IH, $y \Vdash A$, hence $x \Vdash \lozenge A$.
- **$\blacklozenge A$:**
  - ($\Rightarrow$): If $x \Vdash \blacklozenge A$, there exists $y \in W_{\mathrm{can}}$ with $y R_\square x$ and $A \in y$, so $\blacklozenge A \in x$ by definition of $R_\square$.
  - ($\Leftarrow$): Suppose $\blacklozenge A \in x$. Set $S := \{A\}$ and $U := \{C \in \mathrm{Fm} \mid \blacklozenge C \notin x\} \cup \{\square B \in \mathrm{Fm} \mid B \notin x\}$. As in Lemma 4 ($\mathrm{F2}\square$), $S \Vdash_{\mathrm{L}} U$ would yield $\vdash \blacklozenge A \triangleright \blacklozenge C_1, \dots, \blacklozenge C_k, B_1, \dots, B_r$ via Lemma 1(3) ($\blacklozenge \square B \triangleright B$), contradicting primality/consistency of $x$. Thus Lemma 3 produces $y \in W_{\mathrm{can}}$ with $A \in y$ and $y R_\square x$, giving $x \Vdash \blacklozenge A$.
- **$\square A$:**
  - ($\Leftarrow$): If $\square A \in x$ and $x \le z$ ($x \subseteq z$) and $z R_\square y$, then $\square A \in z$, so $A \in y$ by definition of $R_\square$; by IH $y \Vdash A$, hence $x \Vdash \square A$.
  - ($\Rightarrow$): Suppose $\square A \notin x$. Set $S := \{ C \in \mathrm{Fm} \mid \square C \in x \} \cup \{ \blacklozenge D \in \mathrm{Fm} \mid D \in x \}$ and $U := \{A\}$. If $S \Vdash_{\mathrm{L}} U$, there exist $C_1, \dots, C_r, D_1, \dots, D_s$ with $\square C_i \in x$ and $D_j \in x$ such that $\vdash C_1, \dots, C_r, \blacklozenge D_1, \dots, \blacklozenge D_s \triangleright A$. By Lemma 1(6), $\vdash \square C_1, \dots, \square C_r, D_1, \dots, D_s \triangleright \square A$, so $\square A \in x$, contradiction. By Lemma 3, there exists $y \in W_{\mathrm{can}}$ with $S \subseteq y$ and $A \notin y$. By construction of $S$, $x R_\square y$. Since $x \le x$ and $x R_\square y$ and $y \not\Vdash A$ (by IH), $x \not\Vdash \square A$.
- **$\blacksquare A$:**
  - ($\Leftarrow$): If $\blacksquare A \in x$, $x \le z$, and $y R_\lozenge z$, then $\blacksquare A \in z \implies A \in y$ by definition of $R_\lozenge$, so $x \Vdash \blacksquare A$.
  - ($\Rightarrow$): Suppose $\blacksquare A \notin x$. Set $S := \{ C \in \mathrm{Fm} \mid \blacksquare C \in x \} \cup \{ \lozenge D \in \mathrm{Fm} \mid D \in x \}$ and $U := \{A\}$. By Lemma 1(6), $S \nVdash_{\mathrm{L}} U$ (otherwise $\blacksquare A \in x$). Lemma 3 yields $y \in W_{\mathrm{can}}$ with $S \subseteq y$ (hence $y R_\lozenge x$) and $A \notin y$. Since $x \le x$, $x R_\lozenge^{-1} y$, and $y \not\Vdash A$ by IH, $x \not\Vdash \blacksquare A$. $\square$

---

## 4. Proof of the Main Theorem

Suppose a $\mathrm{BiKt}$-formula $A$ is not derivable in $\mathbf{LBiKt}$ (i.e., $\nvdash_{\mathbf{LBiKt}} \emptyset \triangleright A$). Then $\{\top\} \nVdash_{\mathrm{L}} \{A\}$ (by Lemma 1(1)). By Lemma 3, there exists $x_0 \in W_{\mathrm{can}}$ with $A \notin x_0$. By Lemma 4, $\mathcal{M}_{\mathrm{can}}$ is a valid $\mathrm{BiKt}$-Kripke model, and by Lemma 5, $\mathcal{M}_{\mathrm{can}}, x_0 \not\Vdash A$. Hence $A$ is not $\mathrm{BiKt}$-valid. By contraposition, every $\mathrm{BiKt}$-valid formula $A$ satisfies $\vdash_{\mathbf{LBiKt}} \emptyset \triangleright A$.

For an arbitrary nested sequent $X \triangleright Y$: by definition (`semantics.tex` L36–38), $X \triangleright Y$ is $\mathrm{BiKt}$-valid iff its formula translation $\tau(X \triangleright Y)$ is $\mathrm{BiKt}$-valid, hence iff $\vdash_{\mathbf{LBiKt}} \emptyset \triangleright \tau(X \triangleright Y)$, hence by Lemma 2 iff $\vdash_{\mathbf{LBiKt}} X \triangleright Y$. By Theorems 4.11 and 5.16 of `arXiv:1006.4793v2`, $X \triangleright Y$ is also cut-free derivable in $\mathbf{LBiKt}$ and derivable in $\mathbf{DBiKt}$. $\blacksquare$
