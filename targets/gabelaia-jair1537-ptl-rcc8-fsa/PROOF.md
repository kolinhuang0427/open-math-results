# Disproof of Open Problem 5 of Gabelaia–Kontchakov–Kurucz–Wolter–Zakharyaschev (*JAIR* 23, 2005)

## Main Theorem

**Theorem.** *The satisfiability problem for $\mathcal{PTL} \times \mathcal{RCC}\text{-}8$-formulas in topological temporal models (tt-models) based on $\langle \mathbb{N}, < \rangle$ or $\langle \mathbb{Z}, < \rangle$ satisfying **FSA** (or even **FCA**), or based on arbitrary finite strict linear orders, is **`EXPSPACE`-complete**. In particular, by the Space Hierarchy Theorem ($\mathrm{PSPACE} \subsetneq \mathrm{EXPSPACE}$), the answer to Open Problem 5 (p. 196) is **no**: $\mathcal{PTL} \times \mathcal{RCC}\text{-}8$ with **FSA** is unconditionally **not** decidable in `PSPACE`.*

*(Note: This uses only the future temporal operator $\mathcal{U}$ on both formulas and region terms, no past operator $\mathcal{S}$, no primitive spatial constants $\mathbf{0}/\mathbf{1}$ or propositional $\bot/\top$ [we set $\top := \mathsf{p}_0 \lor \neg\mathsf{p}_0$ and $\bot := \neg\top$], and only the $\mathcal{RCC}\text{-}8$ predicates $\mathrm{DC}$, $\mathrm{EQ}$, and $\mathrm{P}(\varrho_1, \varrho_2) := \Box_\forall(\varrho_1 \to \varrho_2)$ [plus $\mathbf{E}\varrho = \neg\mathrm{DC}(\varrho,\varrho)$]. In particular, it holds both for the $\mathcal{RCC}\text{-}8$-as-a-fragment-of-$\mathcal{S}4_u$ syntax on p. 176 and for the strict 8-predicate $\mathcal{RCC}\text{-}8$ syntax with empty regions allowed as in Theorem 3.9 and Remark C.3, pp. 217–220, where $\mathrm{P}(X, Y) = \mathrm{DC}(X, X) \lor \mathrm{EQ}(X, Y) \lor \mathrm{TPP}(X, Y) \lor \mathrm{NTPP}(X, Y)$.)*

## 1. Upper Bound

Every $\mathcal{PTL} \times \mathcal{RCC}\text{-}8$-formula is a $\mathcal{PTL} \times \mathcal{BRCC}\text{-}8$-formula (p. 191). By Theorem 3.12 (p. 191), satisfiability for $\mathcal{PTL} \times \mathcal{BRCC}\text{-}8$ in tt-models based on $\langle \mathbb{N}, < \rangle$ or $\langle \mathbb{Z}, < \rangle$ with **FSA**, or based on arbitrary finite strict linear orders, is in `EXPSPACE`. Hence satisfiability for $\mathcal{PTL} \times \mathcal{RCC}\text{-}8$ over each of these model classes is in `EXPSPACE`.

## 2. Exact Boolean-Free Gadgets in $\mathcal{PTL} \times \mathcal{RCC}\text{-}8$

We write each spatial variable $a$ as an abbreviation for its regular-closed atomic region term $\mathbb{C}\mathbb{I}a$, so $\mathfrak{V}(a, w)$ is always a regular-closed subset of $U$ (i.e., $\mathbb{C}\mathbb{I}\mathfrak{V}(a, w) = \mathfrak{V}(a, w)$). We also use the standard $\mathcal{PTL}$ abbreviations on formulas: $\top := \mathsf{p}_0 \lor \neg\mathsf{p}_0$, $\bot := \neg\top$, $\Diamond_F\varphi := \top \mathbin{\mathcal{U}} \varphi$, $\Box_F\varphi := \neg\Diamond_F\neg\varphi$, $\Box_F^+\varphi := \varphi \land \Box_F\varphi$, and $\bigcirc\varphi := \bot \mathbin{\mathcal{U}} \varphi$. Note that on any discrete strict linear order $\mathfrak{F} = \langle W, < \rangle$, $(\mathfrak{M}, w) \models \bigcirc\varphi$ iff $w$ has an immediate successor $w + 1 \in W$ and $(\mathfrak{M}, w + 1) \models \varphi$.

**Lemma 1 (Regular-closed union identity).** *In every topological space $\langle U, \mathbb{I} \rangle$, if $A, B \subseteq U$ are regular closed ($\mathbb{C}\mathbb{I}A = A$ and $\mathbb{C}\mathbb{I}B = B$), then $\mathbb{C}\mathbb{I}(A \cup B) = A \cup B$.*

*Proof.* Since $A$ and $B$ are closed, $A \cup B$ is closed, so $\mathbb{C}\mathbb{I}(A \cup B) \subseteq \mathbb{C}(A \cup B) = A \cup B$. Conversely, by monotonicity of $\mathbb{I}$ and $\mathbb{C}$, $A = \mathbb{C}\mathbb{I}A \subseteq \mathbb{C}\mathbb{I}(A \cup B)$ and $B = \mathbb{C}\mathbb{I}B \subseteq \mathbb{C}\mathbb{I}(A \cup B)$, whence $A \cup B \subseteq \mathbb{C}\mathbb{I}(A \cup B)$. $\square$

**Lemma 2 (Constant regions and future shift on region terms).** *Let $\mathsf{e}$ and $\mathsf{u}$ be fresh spatial variables, and define the region-term shift operator $\bigcirc\varrho := \mathbb{C}\mathbb{I}(\mathsf{e} \mathbin{\mathcal{U}} \varrho)$. Let $\mathfrak{M} = \langle \mathfrak{F}, \langle U, \mathbb{I} \rangle, \mathfrak{V} \rangle$ be any tt-model where $\mathfrak{F} = \langle W, < \rangle$ is $\langle \mathbb{N}, < \rangle$, $\langle \mathbb{Z}, < \rangle$, or a finite strict linear order $\{0, 1, \dots, w_{\max}\}$, and assume $0 \in W$. Suppose $(\mathfrak{M}, 0)$ satisfies:*
$$\Box_F^+ \mathrm{DC}(\mathsf{e}, \mathsf{e}) \;\land\; \Box_F^+\bigl(\Diamond_F\top \to \mathrm{EQ}(\mathsf{u}, \bigcirc\mathsf{u})\bigr). \tag{G0}$$
*Then:*
1. *For every $w \in W$ with $w \ge 0$, $\mathfrak{V}(\mathsf{e}, w) = \emptyset$.*
2. *For every region term $\varrho$ and every $w \in W$ with $w \ge 0$ such that $w + 1 \in W$, $\mathfrak{V}(\bigcirc\varrho, w) = \mathfrak{V}(\varrho, w + 1)$.*
3. *There exists a regular-closed set $U_0 \subseteq U$ such that $\mathfrak{V}(\mathsf{u}, w) = U_0$ for every $w \in W$ with $w \ge 0$.*

*Proof.* (1) $\mathrm{DC}(\mathsf{e}, \mathsf{e}) = \neg\Diamond_\exists(\mathsf{e} \sqcap \mathsf{e})$ holds at $w$ iff $\mathfrak{V}(\mathsf{e}, w) = \emptyset$.

(2) Fix $w \ge 0$ with $w + 1 \in W$. By definition of $\mathcal{U}$ on terms,
$$x \in \mathfrak{V}(\mathsf{e} \mathbin{\mathcal{U}} \varrho, w) \iff \exists v > w\;\bigl(x \in \mathfrak{V}(\varrho, v) \land \forall w' \in (w, v),\, x \in \mathfrak{V}(\mathsf{e}, w')\bigr).$$
For $v = w + 1$, the open interval $(w, w + 1)$ is empty, so the condition reduces to $x \in \mathfrak{V}(\varrho, w + 1)$. For any $v \ge w + 2$, we have $w + 1 \in (w, v)$ and $w + 1 > 0$, so $\mathfrak{V}(\mathsf{e}, w + 1) = \emptyset$ by (1), making the condition false for all $x \in U$. Thus $\mathfrak{V}(\mathsf{e} \mathbin{\mathcal{U}} \varrho, w) = \mathfrak{V}(\varrho, w + 1)$. Since $\varrho$ is a $\mathcal{PTL} \times \mathcal{RCC}\text{-}8$ region term, $\mathfrak{V}(\varrho, w + 1)$ is regular closed, so applying $\mathbb{C}\mathbb{I}$ yields $\mathfrak{V}(\bigcirc\varrho, w) = \mathfrak{V}(\varrho, w + 1)$.

(3) Set $U_0 := \mathfrak{V}(\mathsf{u}, 0)$, which is regular closed. Whenever $w \ge 0$ and $w + 1 \in W$, we have $(\mathfrak{M}, w) \models \Diamond_F\top$, hence $\mathrm{EQ}(\mathsf{u}, \bigcirc\mathsf{u})$ holds at $w$, giving $\mathfrak{V}(\mathsf{u}, w) = \mathfrak{V}(\mathsf{u}, w + 1)$ by (2). Induction on $w$ yields $\mathfrak{V}(\mathsf{u}, w) = U_0$ for all $w \in W$ with $w \ge 0$. $\square$

*(Remark: Writing $\bigcirc^2\varrho := \bigcirc(\bigcirc\varrho)$ and $\bigcirc^3\varrho := \bigcirc(\bigcirc(\bigcirc\varrho))$, repeated application of Lemma 2(2) gives $\mathfrak{V}(\bigcirc^d\varrho, w) = \mathfrak{V}(\varrho, w + d)$ whenever $w \ge 0$ and $w + d \in W$.)*

**Lemma 3 (Boolean-free union, complement, and intersection at time $w$).** *Under (G0), fix any $w \in W$ with $w \ge 0$ and $w + 2 \in W$, and let $a, b, c$ be spatial variables with $\mathfrak{V}(b, w) \subseteq U_0$ (enforced by $\mathrm{P}(b, \mathsf{u})$). For fresh spatial variables $s, q$, define the $\mathcal{PTL} \times \mathcal{RCC}\text{-}8$-formula*
$$\mathrm{UNION}(c, a, b) := \mathrm{EQ}(\bigcirc s, \mathsf{u}) \land \mathrm{EQ}(\bigcirc^2 s, \mathsf{e}) \land \mathrm{EQ}(\bigcirc q, a) \land \mathrm{EQ}(\bigcirc^2 q, b) \land \mathrm{EQ}\bigl(c, \mathbb{C}\mathbb{I}(s \mathbin{\mathcal{U}} q)\bigr).$$
*Then $(\mathfrak{M}, w) \models \mathrm{UNION}(c, a, b)$ implies $\mathfrak{V}(c, w) = \mathfrak{V}(a, w) \cup \mathfrak{V}(b, w)$. Conversely, if $\mathfrak{V}(a, w), \mathfrak{V}(b, w) \subseteq U_0$ and $\mathfrak{V}(c, w) = \mathfrak{V}(a, w) \cup \mathfrak{V}(b, w)$, setting $\mathfrak{V}(s, w+1) = U_0$, $\mathfrak{V}(s, w+2) = \emptyset$, $\mathfrak{V}(q, w+1) = \mathfrak{V}(a, w)$, and $\mathfrak{V}(q, w+2) = \mathfrak{V}(b, w)$ satisfies $(\mathfrak{M}, w) \models \mathrm{UNION}(c, a, b)$ (independently of $\mathfrak{V}(s, w')$ and $\mathfrak{V}(q, w')$ for all $w' \notin \{w+1, w+2\}$).*

*Proof.* By Lemma 2, the first four conjuncts of $\mathrm{UNION}(c, a, b)$ hold at $w$ iff $\mathfrak{V}(s, w+1) = U_0$, $\mathfrak{V}(s, w+2) = \emptyset$, $\mathfrak{V}(q, w+1) = \mathfrak{V}(a, w)$, and $\mathfrak{V}(q, w+2) = \mathfrak{V}(b, w)$. Under these equalities, for any $x \in U$:
$$x \in \mathfrak{V}(s \mathbin{\mathcal{U}} q, w) \iff \exists v > w\;\bigl(x \in \mathfrak{V}(q, v) \land \forall w' \in (w, v),\, x \in \mathfrak{V}(s, w')\bigr).$$
- For $v = w + 1$: $(w, w+1) = \emptyset$, so this holds iff $x \in \mathfrak{V}(q, w+1) = \mathfrak{V}(a, w)$.
- For $v = w + 2$: $(w, w+2) = \{w+1\}$, so this holds iff $x \in \mathfrak{V}(s, w+1) \cap \mathfrak{V}(q, w+2) = U_0 \cap \mathfrak{V}(b, w) = \mathfrak{V}(b, w)$ (using $\mathfrak{V}(b, w) \subseteq U_0$).
- For every $v \ge w + 3$: $w + 2 \in (w, v)$ and $\mathfrak{V}(s, w+2) = \emptyset$, so the condition is false for all $x \in U$.

Hence $\mathfrak{V}(s \mathbin{\mathcal{U}} q, w) = \mathfrak{V}(a, w) \cup \mathfrak{V}(b, w)$. Because $\mathfrak{V}(a, w)$ and $\mathfrak{V}(b, w)$ are regular closed, Lemma 1 gives $\mathfrak{V}(\mathbb{C}\mathbb{I}(s \mathbin{\mathcal{U}} q), w) = \mathfrak{V}(a, w) \cup \mathfrak{V}(b, w)$. Therefore $\mathrm{EQ}(c, \mathbb{C}\mathbb{I}(s \mathbin{\mathcal{U}} q))$ holds at $w$ iff $\mathfrak{V}(c, w) = \mathfrak{V}(a, w) \cup \mathfrak{V}(b, w)$. $\square$

*(Remark: Notice that $\mathfrak{V}(s, w+2) = \emptyset$ acts as a complete firewall at time $w+2$, preventing any later moment $w' \ge w+3$ from influencing $\mathfrak{V}(s \mathbin{\mathcal{U}} q, w)$. Thus arbitrarily many distinct $\mathrm{UNION}(c_i, a_i, b_i)$ formulas can run in parallel inside the same 3-step block $\{3r, 3r+1, 3r+2\}$ using one fresh pair $(s_i, q_i)$ per constraint, with zero interference across blocks.)*

From Lemma 3, we immediately obtain Boolean-free encodings of relative complement and binary intersection (following Remark C.3, p. 220), valid at any $w \ge 0$ with $w + 2 \in W$ whenever all participating variables are subsets of $U_0$:
- **Complement** (with a fresh pair $(s, q)$ for $\mathrm{UNION}$):
  $$\mathrm{COMP}(a', a) := \mathrm{DC}(a, a') \land \mathrm{UNION}(\mathsf{u}, a, a').$$
  This enforces $\mathfrak{V}(a, w) \cap \mathfrak{V}(a', w) = \emptyset$ and $\mathfrak{V}(a, w) \cup \mathfrak{V}(a', w) = U_0$, i.e., $\mathfrak{V}(a', w) = U_0 \setminus \mathfrak{V}(a, w)$.
- **Intersection** (given $b'$ satisfying $\mathfrak{V}(b', w) = U_0 \setminus \mathfrak{V}(b, w)$, and fresh spatial variable $\mathsf{h}$ and fresh pair for $\mathrm{UNION}$):
  $$\mathrm{INTER}(c, a, b; b') := \mathrm{P}(c, a) \land \mathrm{P}(c, b) \land \mathrm{P}(a, \mathsf{h}) \land \mathrm{UNION}(\mathsf{h}, b', c).$$
  Indeed, $\mathfrak{V}(c, w) \subseteq \mathfrak{V}(a, w) \cap \mathfrak{V}(b, w)$ holds from $\mathrm{P}(c, a) \land \mathrm{P}(c, b)$, while $\mathfrak{V}(a, w) \subseteq (U_0 \setminus \mathfrak{V}(b, w)) \cup \mathfrak{V}(c, w)$ implies that every $x \in \mathfrak{V}(a, w) \cap \mathfrak{V}(b, w)$ lies in $\mathfrak{V}(c, w)$. Hence $\mathfrak{V}(c, w) = \mathfrak{V}(a, w) \cap \mathfrak{V}(b, w)$. *(Pure set theory; holds in every topological space!)*
- **Finite chained unions and intersections:** For $L \ge 1$ variables $a_0, \dots, a_{L-1}$, $\mathrm{UNION}_L(c, a_0, \dots, a_{L-1})$ is $\mathrm{EQ}(c, a_0)$ when $L = 1$, and otherwise introduces $L - 2$ fresh intermediate variables $d_1, \dots, d_{L-2}$ (with $d_0 := a_0, d_{L-1} := c$) and asserts $\bigwedge_{j=1}^{L-1} \mathrm{UNION}(d_j, d_{j-1}, a_j)$ (all using distinct fresh $(s, q)$ pairs). Analogously, $\mathrm{INTER}_L(c, a_0, \dots, a_{L-1}; a'_1, \dots, a'_{L-1})$ is $\mathrm{EQ}(c, a_0)$ when $L = 1$, and otherwise chains $L - 1$ binary $\mathrm{INTER}$ formulas with $L - 2$ fresh intermediate variables $d_1, \dots, d_{L-2}$.

Note that $\mathrm{P}(X, Y) := \Box_\forall(\varrho_X \to \varrho_Y)$ holds iff $\mathfrak{V}(X, w) \subseteq \mathfrak{V}(Y, w)$, and in strict $\mathcal{RCC}\text{-}8$ with empty regions permitted it is expressed as $\mathrm{DC}(X, X) \lor \mathrm{EQ}(X, Y) \lor \mathrm{TPP}(X, Y) \lor \mathrm{NTPP}(X, Y)$ (since $\mathrm{DC}(X, X)$ holds iff $X = \emptyset$, while $\mathrm{EQ}, \mathrm{TPP}, \mathrm{NTPP}$ cover all nonempty inclusions $X \subseteq Y$; for $X \neq \emptyset$ it reduces to $\mathrm{EQ} \lor \mathrm{TPP} \lor \mathrm{NTPP}$).

## 3. Polynomial-Time Reduction from $2^n$-Corridor Tiling

Recall the `EXPSPACE`-complete $2^n$-corridor tiling problem (Chlebus 1986; van Emde Boas 1997; cited on p. 216): an instance is $\mathcal{T} = \langle T, t_0, t_1, n \rangle$ where $T$ is a finite nonempty set of tile types (each $t \in T$ having four colors $\mathrm{up}(t), \mathrm{down}(t), \mathrm{left}(t), \mathrm{right}(t)$, with a distinguished color $\mathsf{white}$), $t_0, t_1 \in T$, and $n \ge 1$ is given in unary. The question is whether there exist an integer $m \ge 1$ and a map $\tau : \{0, \dots, m - 1\} \times \{0, \dots, 2^n - 1\} \to T$ such that:
1. $\tau(0, 0) = t_0$ and $\tau(m - 1, 0) = t_1$;
2. $\mathrm{down}(\tau(c, j)) = \mathsf{white}$ for all $c$ with $j = 0$, and $\mathrm{up}(\tau(c, j)) = \mathsf{white}$ for all $c$ with $j = 2^n - 1$;
3. $\mathrm{up}(\tau(c, j)) = \mathrm{down}(\tau(c, j + 1))$ for all $0 \le c < m$ and $0 \le j < 2^n - 1$;
4. $\mathrm{right}(\tau(c, j)) = \mathrm{left}(\tau(c + 1, j))$ for all $0 \le c < m - 1$ and $0 \le j < 2^n$.

Given $\mathcal{T} = \langle T, t_0, t_1, n \rangle$, we build a $\mathcal{PTL} \times \mathcal{RCC}\text{-}8$-formula $\psi_{\mathcal{T}}$ of length $O(n + |T|^2)$ using time-stretching $r \mapsto 3r$.

### 3.1 Vocabulary

Propositional variables and spatial variables occupy disjoint syntactic sorts (we distinguish them by sans-serif vs. italic notation when letters repeat). (In the single-sorted syntax without propositional variables, each propositional variable $\mathsf{x}$ is directly encoded as $\mathbf{E}r_{\mathsf{x}} = \neg\mathrm{DC}(r_{\mathsf{x}}, r_{\mathsf{x}})$ for a fresh spatial variable $r_{\mathsf{x}}$ assigned $U_0$ when $\mathsf{x}$ holds and $\emptyset$ otherwise, preserving **FSA**, **FCA**, and finite flows, as on p. 213.)

- **Propositional variables:** $\mathsf{p}_0, \mathsf{p}_1, \mathsf{p}_2, \mathsf{count}, \mathsf{q}_0, \dots, \mathsf{q}_{n-1}$.
  For $0 \le j < 2^n$ with binary digits $d_{n-1} \dots d_0$, write $\sigma_j := \bigwedge_{i=0}^{n-1} \mathsf{q}_i^{d_i}$ where $\mathsf{q}_i^1 = \mathsf{q}_i$ and $\mathsf{q}_i^0 = \neg\mathsf{q}_i$. Define the macro:
  $$\mathsf{range} := \Diamond_F(\mathsf{p}_0 \land \mathsf{count} \land \sigma_0).$$
- **Core spatial variables:** $\mathsf{e}, \mathsf{u}, \mathsf{equ}, \mathsf{tile}, \mathsf{up}, \mathsf{right}, \mathsf{nu}$ (`nu` stands for `no_equ_U_tile`), $p_0, \dots, p_{n-1}$, $e_0, \dots, e_{n-1}$, and $t, \mathsf{no}_t$ for each $t \in T$.
- **Auxiliary spatial variables (each constrained at $\mathsf{p}_0 \land \mathsf{count}$, except $\mathsf{nt}_t$ and its $\mathrm{INTER}$ helper $\mathsf{h}$ at $\mathsf{p}_0 \land \mathsf{range}$):**
  - Base complement variables $\overline{p}_i, \overline{e}_i$ ($i < n$), $\overline{\mathsf{equ}}, \overline{\mathsf{nu}}, \overline{\mathsf{ut}}, \overline{\mathsf{ant}}$, and $\overline{t}, \overline{\mathsf{no}}_t$ ($t \in T$);
  - Shift variables $p_i^\circ$ ($i < n$), $\mathsf{tile}^\circ, \mathsf{nu}^\circ, \overline{\mathsf{equ}}^\circ$, and $\overline{t}^\circ, \mathsf{no}_t^\circ$ ($t \in T$);
  - Shifted complement variables $\overline{\mathsf{nu}^\circ}$ and $\overline{\mathsf{no}_t^\circ}$ ($t \in T$);
  - Intermediate variables $\mathsf{ut}$ (for $\bigcup_{t \in T} t$), $\mathsf{ant}$ (for $\bigcap_{t \in T} \mathsf{no}_t$), $\mathsf{eu}$ (for $\overline{\mathsf{equ}}^\circ \cap \mathsf{nu}^\circ$), $\mathsf{nt}_t$ (for $\overline{t}^\circ \cap \mathsf{no}_t^\circ$ for each $t \in T$), plus the internal $\mathrm{INTER}$ auxiliary variables $\mathsf{h}$ and chaining variables $d_j$, and the internal firewall pairs $(s, q)$ inside each $\mathrm{UNION}$ macro instance (all pairwise distinct across macro instances).

Let $\mathcal{V}_{\mathrm{dom}}$ denote the finite set of all core spatial variables (other than $\mathsf{e}, \mathsf{u}$), together with all complement, shift, shifted-complement, and intermediate spatial variables above (including $\mathsf{h}, d_j$, and excluding only the internal $(s, q)$ firewall variables). Clearly $|\mathcal{V}_{\mathrm{dom}}| = O(n + |T|)$.

### 3.2 Formulas of $\psi_{\mathcal{T}}$

Define $\psi_{\mathcal{T}}$ as the conjunction of (T1)–(T17):

1. **Global constants and domain containment:**
   - (T1) $\Box_F^+\mathrm{DC}(\mathsf{e}, \mathsf{e}) \;\land\; \Box_F^+(\Diamond_F\top \to \mathrm{EQ}(\mathsf{u}, \bigcirc\mathsf{u})) \;\land\; \bigwedge_{a \in \mathcal{V}_{\mathrm{dom}}} \Box_F^+((\mathsf{p}_0 \land \mathsf{count}) \to \mathrm{P}(a, \mathsf{u}))$.

2. **3-phase clock and $n$-bit binary counter** (with $\chi_3$ denoting the 3-step increment):
   $$\chi_3 := \bigwedge_{k=0}^{n-1}\!\left(\left(\bigwedge_{i=0}^{k-1}\mathsf{q}_i \land \neg\mathsf{q}_k\right) \to \left(\bigwedge_{i=0}^{k-1}\bigcirc^3\neg\mathsf{q}_i \land \bigcirc^3\mathsf{q}_k \land \bigwedge_{i=k+1}^{n-1}(\mathsf{q}_i \leftrightarrow \bigcirc^3\mathsf{q}_i)\right)\right) \land (\sigma_{2^n-1} \to \bigcirc^3\sigma_0).$$
   - (T2) $\mathsf{p}_0 \land \Box_F^+(\mathsf{p}_0 \to (\neg\mathsf{p}_1 \land \neg\mathsf{p}_2)) \land \Box_F^+(\mathsf{p}_1 \to (\neg\mathsf{p}_0 \land \neg\mathsf{p}_2)) \land \Box_F^+(\mathsf{p}_2 \to (\neg\mathsf{p}_0 \land \neg\mathsf{p}_1)) \land \Box_F^+((\mathsf{p}_0 \land \mathsf{count}) \to (\bigcirc\mathsf{p}_1 \land \bigcirc^2\mathsf{p}_2 \land \bigcirc^3\mathsf{p}_0))$.
   - (T3) $\mathsf{count} \land \sigma_0 \land \bigl((\mathsf{p}_0 \to \mathsf{count}) \mathbin{\mathcal{U}} (\mathsf{p}_0 \land \sigma_0 \land \Box_F^+(\mathsf{p}_0 \to \neg\mathsf{count}))\bigr) \land \Box_F^+((\mathsf{p}_0 \land \mathsf{count}) \to \chi_3)$.

3. **Auxiliary definitions (all guarded by $\Box_F^+((\mathsf{p}_0 \land \mathsf{count}) \to \cdots)$):**
   - (T4) Base complements: $\mathrm{COMP}(\overline{p}_i, p_i)$ and $\mathrm{COMP}(\overline{e}_i, e_i)$ ($i < n$), $\mathrm{COMP}(\overline{\mathsf{equ}}, \mathsf{equ})$, $\mathrm{COMP}(\overline{\mathsf{nu}}, \mathsf{nu})$, $\mathrm{COMP}(\overline{\mathsf{ut}}, \mathsf{ut})$, $\mathrm{COMP}(\overline{\mathsf{ant}}, \mathsf{ant})$, and $\mathrm{COMP}(\overline{t}, t), \mathrm{COMP}(\overline{\mathsf{no}}_t, \mathsf{no}_t)$ ($t \in T$).
   - (T5) Shifts: $\mathrm{EQ}(a^\circ, \bigcirc^3 a)$ for each $a \in \{p_0, \dots, p_{n-1}, \mathsf{tile}, \mathsf{nu}, \overline{\mathsf{equ}}\} \cup \{\overline{t}, \mathsf{no}_t : t \in T\}$, together with the shifted complements $\mathrm{COMP}(\overline{\mathsf{nu}^\circ}, \mathsf{nu}^\circ)$ and $\mathrm{COMP}(\overline{\mathsf{no}_t^\circ}, \mathsf{no}_t^\circ)$ ($t \in T$).

4. **Point identifiers (encoding $j \in \{0, \dots, 2^n - 1\}$ permanently in $p_0, \dots, p_{n-1}$):**
   - (T6) $\Box_F^+\!\left((\mathsf{p}_0 \land \mathsf{count}) \to \Big(\mathrm{INTER}_n(\mathsf{equ}, e_0, \dots, e_{n-1}; \overline{e}_1, \dots, \overline{e}_{n-1}) \land \bigwedge_{i=0}^{n-1}\big((\mathsf{q}_i \to \mathrm{EQ}(e_i, p_i)) \land (\neg\mathsf{q}_i \to \mathrm{EQ}(e_i, \overline{p}_i)) \land \mathrm{EQ}(p_i, p_i^\circ)\big)\Big)\right)$.

5. **Sequence of tile points and freshness (`no_t`):** Fix an arbitrary ordering $T = \{\alpha_0, \dots, \alpha_{|T|-1}\}$.
   - (T7) $\mathsf{range} \land \Box_F^+((\mathsf{p}_0 \land \mathsf{range}) \to \mathbf{E}\,\mathsf{tile})$.
   - (T8) $\Box_F^+\!\left((\mathsf{p}_0 \land \mathsf{count}) \to \Big(\mathrm{UNION}_{|T|}\bigl(\mathsf{ut}, \alpha_0, \dots, \alpha_{|T|-1}\bigr) \land \mathrm{INTER}_{|T|}\bigl(\mathsf{ant}, \mathsf{no}_{\alpha_0}, \dots, \mathsf{no}_{\alpha_{|T|-1}}; \overline{\mathsf{no}}_{\alpha_1}, \dots, \overline{\mathsf{no}}_{\alpha_{|T|-1}}\bigr) \land \mathrm{INTER}_3(\mathsf{tile}, \mathsf{equ}, \mathsf{ut}, \mathsf{ant}; \overline{\mathsf{ut}}, \overline{\mathsf{ant}})\Big)\right)$.
     This enforces $\mathfrak{V}(\mathsf{tile}, 3r) = \mathfrak{V}(\mathsf{equ}, 3r) \cap \bigcup_{t \in T}\mathfrak{V}(t, 3r) \cap \bigcap_{t \in T}\mathfrak{V}(\mathsf{no}_t, 3r)$ for every $r$ with $(\mathfrak{M}, 3r) \models \mathsf{p}_0 \land \mathsf{count}$ (including the degenerate case $|T| = 1$, where $\mathrm{UNION}_1$ and $\mathrm{INTER}_1$ reduce to $\mathrm{EQ}$).
   - (T9) For each $t \in T$: $\Box_F^+\!\left((\mathsf{p}_0 \land \mathsf{range}) \to \big(\mathrm{INTER}(\mathsf{nt}_t, \overline{t}^\circ, \mathsf{no}_t^\circ; \overline{\mathsf{no}_t^\circ}) \land \mathrm{P}(\mathsf{no}_t, \mathsf{nt}_t)\big)\right)$.

6. **Neighbor pointers (`up` and `right`):**
   - (T10) $\Box_F^+((\mathsf{p}_0 \land \mathsf{range}) \to \mathrm{EQ}(\mathsf{up}, \mathsf{tile}^\circ))$.
   - (T11) $\Box_F^+((\mathsf{p}_0 \land \mathsf{count}) \to \mathrm{INTER}(\mathsf{right}, \mathsf{equ}, \mathsf{nu}; \overline{\mathsf{nu}}))$.
   - (T12) $\Box_F^+((\mathsf{p}_0 \land \mathsf{count}) \to (\mathrm{INTER}(\mathsf{eu}, \overline{\mathsf{equ}}^\circ, \mathsf{nu}^\circ; \overline{\mathsf{nu}^\circ}) \land \mathrm{UNION}(\mathsf{nu}, \mathsf{tile}^\circ, \mathsf{eu})))$.

7. **Tiling constraints** (taking any empty disjunction in (T16) to be $\bot$):
   - (T14) $\bigwedge_{t, t' \in T,\, t \neq t'} \Box_F^+((\mathsf{p}_0 \land \mathsf{range}) \to \mathrm{DC}(t, t'))$.
   - (T15) $\mathrm{P}(\mathsf{tile}, t_0) \;\land\; \Box_F^+\bigl((\mathsf{p}_0 \land \sigma_0 \land \mathsf{range} \land \neg\Diamond_F(\mathsf{p}_0 \land \sigma_0 \land \mathsf{range})) \to \mathrm{P}(\mathsf{tile}, t_1)\bigr)$.
   - (T16) $\Box_F^+\!\left((\mathsf{p}_0 \land \mathsf{range} \land \sigma_{2^n - 1}) \to \bigvee_{\substack{t \in T \\ \mathrm{up}(t) = \mathsf{white}}} \mathrm{P}(\mathsf{tile}, t)\right) \;\land\; \Box_F^+\!\left((\mathsf{p}_0 \land \mathsf{range} \land \sigma_0) \to \bigvee_{\substack{t \in T \\ \mathrm{down}(t) = \mathsf{white}}} \mathrm{P}(\mathsf{tile}, t)\right)$.
   - (T17) $\bigwedge_{\substack{t, t' \in T \\ \mathrm{up}(t) \neq \mathrm{down}(t')}} \Box_F^+((\mathsf{p}_0 \land \mathsf{range} \land \neg\sigma_{2^n - 1} \land \mathbf{E}\,t) \to \mathrm{P}(\mathsf{up}, \mathsf{no}_{t'})) \;\land\; \bigwedge_{\substack{t, t' \in T \\ \mathrm{right}(t) \neq \mathrm{left}(t')}} \Box_F^+((\mathsf{p}_0 \land \mathsf{range} \land \mathbf{E}\,t) \to \mathrm{P}(\mathsf{right}, \mathsf{no}_{t'}))$.

*(Note: numbering skips `(T13)` solely for readability — `(T14)–(T17)` match the four tiling conditions cleanly.)*

**Size and polynomial-time computability:** There are $O(n + |T|)$ propositional and spatial variables; (T1)–(T12) each have size $O(n + |T|)$ (since $n$ is given in unary and each $\mathrm{UNION}/\mathrm{COMP}/\mathrm{INTER}$ adds $O(1)$ symbols); and (T14)–(T17) have size $O(|T|^2 + n)$. Thus $|\psi_{\mathcal{T}}| = O(n + |T|^2)$ and $\psi_{\mathcal{T}}$ is constructible in polynomial time (in fact logspace). Notice also that $\psi_{\mathcal{T}}$ uses **only** $\mathcal{U}$ (no $\mathcal{S}$), **only** $\mathrm{DC}, \mathrm{EQ}, \mathrm{P}$ (no $\mathrm{EC}, \mathrm{PO}$), and **no** primitive spatial constants $\mathbf{0}/\mathbf{1}$ or propositional $\bot/\top$.

## 4. Soundness

Suppose $\psi_{\mathcal{T}}$ is satisfied at $0$ in a tt-model $\mathfrak{M} = \langle \mathfrak{F}, \langle U, \mathbb{I} \rangle, \mathfrak{V} \rangle$, where $\mathfrak{F}$ is $\langle \mathbb{N}, < \rangle$, $\langle \mathbb{Z}, < \rangle$, or a finite strict linear order (by translating the satisfying point to $0$, assume $0 \in W$). By (T1) and Lemma 2, $\mathfrak{V}(\mathsf{e}, w) = \emptyset$ and $\mathfrak{V}(\mathsf{u}, w) = U_0$ for all $w \in W$ with $w \ge 0$, and $\mathfrak{V}(\bigcirc^d\varrho, w) = \mathfrak{V}(\varrho, w + d)$ whenever $w \ge 0$ and $w + d \in W$.

**Claim 1 (Clock and counter).** *There exists an integer $m \ge 1$ such that, writing $r^* := (m + 1)\cdot 2^n$, we have $\{0, 1, \dots, 3r^*\} \subseteq W$, and for all $0 \le w \le 3r^*$:*
1. *$(\mathfrak{M}, w) \models \mathsf{p}_0$ iff $w = 3r$ for some $0 \le r \le r^*$;*
2. *for all $0 \le r \le r^*$, $(\mathfrak{M}, 3r) \models \mathsf{count}$ iff $r < r^*$; moreover, $(\mathfrak{M}, w) \models \neg\mathsf{count}$ for every $w \ge 3r^*$ with $(\mathfrak{M}, w) \models \mathsf{p}_0$;*
3. *for all $0 \le r \le r^*$, $(\mathfrak{M}, 3r) \models \sigma_{r \bmod 2^n}$ (and $\sigma_j$ is false for $j \neq r \bmod 2^n$);*
4. *for all $0 \le r \le r^*$, $(\mathfrak{M}, 3r) \models \mathsf{range}$ iff $r < m\cdot 2^n$.*

*Proof of Claim 1.* By (T3), there exists $v^* > 0$ in $W$ such that $(\mathfrak{M}, v^*) \models \mathsf{p}_0 \land \sigma_0 \land \Box_F^+(\mathsf{p}_0 \to \neg\mathsf{count})$ and $(\mathfrak{M}, w) \models \mathsf{p}_0 \to \mathsf{count}$ for all $w \in (0, v^*)$. Since $(\mathfrak{M}, 0) \models \mathsf{p}_0 \land \mathsf{count}$, (T2) forces $1, 2, 3 \in W$, $(\mathfrak{M}, 1) \models \mathsf{p}_1 \land \neg\mathsf{p}_0$, $(\mathfrak{M}, 2) \models \mathsf{p}_2 \land \neg\mathsf{p}_0$, and $(\mathfrak{M}, 3) \models \mathsf{p}_0$. Thus $v^* \ge 3$, and if $v^* > 3$ then $3 \in (0, v^*)$ gives $(\mathfrak{M}, 3) \models \mathsf{count}$, allowing induction to continue. By induction, $v^*$ cannot fall at any $3r + 1$ or $3r + 2$ (where $\neg\mathsf{p}_0$ holds), so $v^* = 3r^*$ for some integer $r^* \ge 1$, establishing (1) and (2) (with $\{0, \dots, 3r^*\} \subseteq W$).

For (3), at $r = 0$ we have $(\mathfrak{M}, 0) \models \sigma_0$ by (T3). For each $0 \le r < r^*$, $(\mathfrak{M}, 3r) \models \mathsf{p}_0 \land \mathsf{count}$, so $\chi_3$ holds at $3r$ and increments the $n$-bit assignment $(\mathsf{q}_0, \dots, \mathsf{q}_{n-1})$ modulo $2^n$ from time $3r$ to time $3(r + 1)$. Since $(\mathfrak{M}, 3r^*) \models \sigma_0$, $2^n$ divides $r^*$; write $r^* = (m + 1)\cdot 2^n$ with integer $m \ge 0$.

For (4), $\mathsf{range} = \Diamond_F(\mathsf{p}_0 \land \mathsf{count} \land \sigma_0)$. By (1)–(3) and the fact that $\neg\mathsf{count}$ holds at every $w \ge 3r^*$ satisfying $\mathsf{p}_0$, the moments $w' \in W$ with $w' \ge 0$ satisfying $\mathsf{p}_0 \land \mathsf{count} \land \sigma_0$ are precisely $w' = 3s\cdot 2^n$ for $s \in \{0, 1, \dots, m\}$. Hence $(\mathfrak{M}, 3r) \models \mathsf{range}$ iff $3r < 3m\cdot 2^n$, i.e., $r < m\cdot 2^n$. Finally, $(\mathfrak{M}, 0) \models \mathsf{range}$ by (T7) forces $m \ge 1$. $\square$

**Claim 2 (Exact semantics of gadgets on $0 \le r < r^*$).** *For every $0 \le r < r^*$, we have $3r + 2 < 3r^* \in W$ and $3r + 3 \le 3r^* \in W$. By (T1) and Lemma 3, all equations asserted by $\mathrm{COMP}$, $\mathrm{INTER}$, $\mathrm{INTER}_L$, $\mathrm{UNION}$, $\mathrm{UNION}_L$, and $\mathrm{EQ}(a^\circ, \bigcirc^3 a)$ in (T4)–(T6), (T8), and (T11)–(T12) hold exactly as set equations inside $U_0$ at time $3r$ (and those in (T9)–(T10) hold at time $3r$ for all $0 \le r < m\cdot 2^n$).*

*(Remark: For $\mathrm{INTER}(\mathsf{nt}_t, \overline{t}^\circ, \mathsf{no}_t^\circ; \overline{\mathsf{no}_t^\circ})$ in (T9) at $3r$ with $0 \le r < m\cdot 2^n$, we have $r < m\cdot 2^n < r^*$ and $r + 1 \le m\cdot 2^n < r^*$, so $\mathsf{p}_0 \land \mathsf{count}$ holds at both $3r$ and $3(r+1)$. Therefore (T5) enforces $\mathfrak{V}(\overline{\mathsf{no}_t^\circ}, 3r) = U_0 \setminus \mathfrak{V}(\mathsf{no}_t^\circ, 3r)$, while (T4)–(T5) enforce $\mathfrak{V}(\overline{t}^\circ, 3r) = \mathfrak{V}(\overline{t}, 3(r+1)) = U_0 \setminus \mathfrak{V}(t, 3(r+1))$. Likewise, in (T12), for every $0 \le r < r^*$, $\mathsf{p}_0 \land \mathsf{count}$ holds at $3r$, so (T5) directly enforces $\mathfrak{V}(\overline{\mathsf{nu}^\circ}, 3r) = U_0 \setminus \mathfrak{V}(\mathsf{nu}, 3(r+1))$.)*

**Claim 3 (Point identifiers).** *For all $0 \le r, k < r^*$ and every $y \in \mathfrak{V}(\mathsf{equ}, 3k)$, we have $y \in \mathfrak{V}(\mathsf{equ}, 3r) \iff r \equiv k \pmod{2^n}$.*

*Proof of Claim 3.* By (T6) and Claim 2, $\mathfrak{V}(p_i, 3(s+1)) = \mathfrak{V}(p_i, 3s)$ for all $0 \le s < r^*$ and $i < n$, so $\mathfrak{V}(p_i, 3r) = \mathfrak{V}(p_i, 3k)$ for all $0 \le r, k < r^*$. By Claim 1(3) and (T6), letting $d_{n-1}\dots d_0$ be the binary digits of $k \bmod 2^n$ and $d'_{n-1}\dots d'_0$ those of $r \bmod 2^n$, we have $\mathfrak{V}(e_i, 3k) = \mathfrak{V}(p_i, 3k)$ if $d_i = 1$ and $U_0 \setminus \mathfrak{V}(p_i, 3k)$ if $d_i = 0$ (and analogously at $3r$). Since $y \in \mathfrak{V}(\mathsf{equ}, 3k) = \bigcap_{i=0}^{n-1}\mathfrak{V}(e_i, 3k)$, we get $y \in \mathfrak{V}(p_i, 3k) \iff d_i = 1$. Hence $y \in \mathfrak{V}(e_i, 3r) \iff d'_i = d_i$ for all $i < n$, so $y \in \mathfrak{V}(\mathsf{equ}, 3r) \iff r \equiv k \pmod{2^n}$. $\square$

**Extracting the tiling.** By (T7) and Claim 1(4), for each $k \in \{0, 1, \dots, m\cdot 2^n - 1\}$, $(\mathfrak{M}, 3k) \models \mathbf{E}\,\mathsf{tile}$, so we may choose a point $y_k \in \mathfrak{V}(\mathsf{tile}, 3k) \subseteq U_0$.
- By (T8), $y_k \in \mathfrak{V}(\mathsf{equ}, 3k)$, $y_k \in \bigcup_{t \in T} \mathfrak{V}(t, 3k)$, and $y_k \in \bigcap_{t \in T} \mathfrak{V}(\mathsf{no}_t, 3k)$.
- By (T14), the sets $\mathfrak{V}(t, 3k)$ ($t \in T$) are pairwise disjoint, so there is a **unique** tile type $t_k \in T$ such that $y_k \in \mathfrak{V}(t_k, 3k)$. Define $\tau(c, j) := t_{c\cdot 2^n + j}$ for $0 \le c < m$ and $0 \le j < 2^n$.
- **Freshness (`no_t` propagation):** Fix any $t \in T$ and any $0 \le r < m\cdot 2^n$. If $y \in \mathfrak{V}(\mathsf{no}_t, 3r)$ and $r < s < m\cdot 2^n$, we show by induction on $s - r$ that $y \notin \mathfrak{V}(t, 3s)$ and $y \in \mathfrak{V}(\mathsf{no}_t, 3s)$. At step $s' \in [r, s - 1]$, since $s' < m\cdot 2^n$, (T9) holds at $3s'$ and yields $y \in \mathfrak{V}(\mathsf{nt}_t, 3s') = \mathfrak{V}(\overline{t}, 3(s'+1)) \cap \mathfrak{V}(\mathsf{no}_t, 3(s'+1)) = (U_0 \setminus \mathfrak{V}(t, 3(s'+1))) \cap \mathfrak{V}(\mathsf{no}_t, 3(s'+1))$ (using $s' + 1 < m\cdot 2^n < r^*$ so (T4) holds at $3(s'+1)$). Thus $y \notin \mathfrak{V}(t, 3(s'+1))$ and $y \in \mathfrak{V}(\mathsf{no}_t, 3(s'+1))$.
- **Condition (1):** At $k = 0$, (T15) gives $\mathfrak{V}(\mathsf{tile}, 0) \subseteq \mathfrak{V}(t_0, 0)$, so $y_0 \in \mathfrak{V}(t_0, 0)$, hence $\tau(0, 0) = t_0$. By Claim 1(3)–(4), $\mathsf{p}_0 \land \sigma_0 \land \mathsf{range} \land \neg\Diamond_F(\mathsf{p}_0 \land \sigma_0 \land \mathsf{range})$ holds at $3(m - 1)\cdot 2^n$ (valid even for $m = 1$, since $\mathsf{range}$ fails for all $r \ge m\cdot 2^n$ and $\sigma_0$ fails for all $r \in ((m-1)\cdot 2^n, m\cdot 2^n)$), so (T15) gives $y_{(m-1)\cdot 2^n} \in \mathfrak{V}(t_1, 3(m-1)\cdot 2^n)$, hence $\tau(m - 1, 0) = t_1$.
- **Condition (2):** By (T16) and Claim 1(3)–(4), for $k = c\cdot 2^n$ ($j = 0$) there exists $t \in T$ with $\mathrm{down}(t) = \mathsf{white}$ and $y_k \in \mathfrak{V}(\mathsf{tile}, 3k) \subseteq \mathfrak{V}(t, 3k)$, so by uniqueness $t_k = t$ and $\mathrm{down}(\tau(c, 0)) = \mathsf{white}$. Analogously, for $k = c\cdot 2^n + (2^n - 1)$ ($j = 2^n - 1$), $\mathrm{up}(\tau(c, 2^n - 1)) = \mathsf{white}$.
- **Condition (3) (vertical matching):** Fix $0 \le c < m$, $0 \le j < 2^n - 1$, and set $k := c\cdot 2^n + j$, $t := \tau(c, j)$, $t' := \tau(c, j + 1)$. Since $k < m\cdot 2^n$ and $j < 2^n - 1$, we have $(\mathfrak{M}, 3k) \models \mathsf{p}_0 \land \mathsf{range} \land \neg\sigma_{2^n - 1} \land \mathbf{E}\,t$ (as $y_k \in \mathfrak{V}(t, 3k)$). Also $k + 1 < m\cdot 2^n$, so (T10) gives $y_{k+1} \in \mathfrak{V}(\mathsf{tile}, 3(k+1)) = \mathfrak{V}(\mathsf{up}, 3k)$. If $\mathrm{up}(t) \neq \mathrm{down}(t')$, then (T17) forces $y_{k+1} \in \mathfrak{V}(\mathsf{no}_{t'}, 3k)$, and freshness propagation (with $r = k < s = k + 1 < m\cdot 2^n$) yields $y_{k+1} \notin \mathfrak{V}(t', 3(k+1))$, contradicting $t' = \tau(c, j + 1)$. Hence $\mathrm{up}(t) = \mathrm{down}(t')$.
- **Condition (4) (horizontal matching):** Fix $0 \le c < m - 1$, $0 \le j < 2^n$, and set $k := c\cdot 2^n + j$, $k' := k + 2^n < m\cdot 2^n$, $t := \tau(c, j)$, $t' := \tau(c + 1, j)$. We claim $y_{k'} \in \mathfrak{V}(\mathsf{right}, 3k)$. First, $y_{k'} \in \mathfrak{V}(\mathsf{equ}, 3k')$, so Claim 3 gives $y_{k'} \in \mathfrak{V}(\mathsf{equ}, 3k)$ since $k \equiv k' \pmod{2^n}$. Second, we prove $y_{k'} \in \mathfrak{V}(\mathsf{nu}, 3r)$ by backward induction on $r$ from $k' - 1$ down to $k$:
  - Base $r = k' - 1$: since $k' - 1 < m\cdot 2^n < r^*$, (T12) gives $\mathfrak{V}(\mathsf{tile}, 3k') \subseteq \mathfrak{V}(\mathsf{nu}, 3(k' - 1))$, so $y_{k'} \in \mathfrak{V}(\mathsf{nu}, 3(k' - 1))$.
  - Step $r \in \{k, \dots, k' - 2\}$: assume $y_{k'} \in \mathfrak{V}(\mathsf{nu}, 3(r + 1))$. Since $0 < k' - (r + 1) < 2^n$, we have $r + 1 \not\equiv k' \pmod{2^n}$, so Claim 3 gives $y_{k'} \notin \mathfrak{V}(\mathsf{equ}, 3(r + 1))$, hence $y_{k'} \in U_0 \setminus \mathfrak{V}(\mathsf{equ}, 3(r + 1)) = \mathfrak{V}(\overline{\mathsf{equ}}, 3(r + 1)) = \mathfrak{V}(\overline{\mathsf{equ}}^\circ, 3r)$. Therefore $y_{k'} \in \mathfrak{V}(\mathsf{eu}, 3r) \subseteq \mathfrak{V}(\mathsf{nu}, 3r)$ by (T12).
  Thus $y_{k'} \in \mathfrak{V}(\mathsf{equ}, 3k) \cap \mathfrak{V}(\mathsf{nu}, 3k) = \mathfrak{V}(\mathsf{right}, 3k)$ by (T11). Now $(\mathfrak{M}, 3k) \models \mathsf{p}_0 \land \mathsf{range} \land \mathbf{E}\,t$; if $\mathrm{right}(t) \neq \mathrm{left}(t')$, (T17) forces $y_{k'} \in \mathfrak{V}(\mathsf{no}_{t'}, 3k)$, and freshness propagation (with $r = k < s = k' < m\cdot 2^n$) yields $y_{k'} \notin \mathfrak{V}(t', 3k')$, contradicting $t' = \tau(c + 1, j)$. Hence $\mathrm{right}(t) = \mathrm{left}(t')$.

Therefore $\tau$ is a valid $m \times 2^n$-corridor tiling for $\mathcal{T}$. $\square$

## 5. Completeness (Satisfying FSA, FCA, and Finite Flows)

Conversely, let $\tau : \{0, \dots, m - 1\} \times \{0, \dots, 2^n - 1\} \to T$ ($m \ge 1$) be a valid tiling for $\mathcal{T}$, and set $r^* := (m + 1)\cdot 2^n$. Take the finite discrete topological space $\mathfrak{T} = \langle U, \mathbb{I} \rangle$ with $U = U_0 := \{y_0, \dots, y_{m\cdot 2^n - 1}\}$ (pairwise distinct points) and $\mathbb{I}X = \mathbb{C}X = X$ for all $X \subseteq U$ (so every subset is regular closed). Take $\mathfrak{F} = \langle W, < \rangle$ to be any of $\langle \mathbb{N}, < \rangle$, $\langle \mathbb{Z}, < \rangle$, or the finite order $\{0, 1, \dots, 3r^*\}$. Define:

- **Propositional variables:**
  - $\mathsf{p}_0$ holds at $w$ iff $w = 3r$ for some $0 \le r \le r^*$;
  - $\mathsf{p}_1$ holds at $w$ iff $w = 3r + 1$ for some $0 \le r < r^*$;
  - $\mathsf{p}_2$ holds at $w$ iff $w = 3r + 2$ for some $0 \le r < r^*$;
  - $\mathsf{count}$ holds at $w$ iff $w = 3r$ for some $0 \le r < r^*$;
  - For $i < n$, $\mathsf{q}_i$ holds at $w$ iff $w = 3r$ with $0 \le r \le r^*$ and bit $i$ of $r \bmod 2^n$ is $1$.
  Then (T2), (T3), and $\mathsf{range}$ (true at $3r$ iff $0 \le r < m\cdot 2^n$, with $m \ge 1$) hold immediately at $0$.

- **Core spatial variables** (for $w = 3r$ with $0 \le r < r^*$; for $w = 3r^*$ set $\mathfrak{V}(p_i, 3r^*) := \{y_k \in U_0 : \text{bit } i \text{ of } k \bmod 2^n \text{ is } 1\}$, $\mathsf{tile}(3r^*) = \mathsf{nu}(3r^*) = \mathsf{equ}(3r^*) = t(3r^*) = \emptyset$, and $\mathsf{no}_t(3r^*) = U_0$ for all $t \in T$; for all $w \notin \{3r : 0 \le r \le r^*\}$ set every variable in $\mathcal{V}_{\mathrm{dom}}$ to $\emptyset$):
  - $\mathfrak{V}(\mathsf{e}, w) := \emptyset$ and $\mathfrak{V}(\mathsf{u}, w) := U_0$ for all $w \in W$;
  - $\mathfrak{V}(p_i, 3r) := \{y_k \in U_0 : \text{bit } i \text{ of } k \bmod 2^n \text{ is } 1\}$;
  - $\mathfrak{V}(e_i, 3r) := \mathfrak{V}(p_i, 3r)$ if bit $i$ of $r \bmod 2^n$ is $1$, else $U_0 \setminus \mathfrak{V}(p_i, 3r)$;
  - $\mathfrak{V}(\mathsf{equ}, 3r) := \{y_k \in U_0 : k \equiv r \pmod{2^n}\}$;
  - $\mathfrak{V}(t, 3r) := \{y_r\}$ if $r < m\cdot 2^n$ and $\tau(\lfloor r/2^n \rfloor, r \bmod 2^n) = t$, else $\emptyset$;
  - $\mathfrak{V}(\mathsf{tile}, 3r) := \{y_r\}$ if $r < m\cdot 2^n$, else $\emptyset$;
  - $\mathfrak{V}(\mathsf{no}_t, 3r) := \{y_k \in U_0 : \forall s \text{ with } r < s < m\cdot 2^n,\, y_k \notin \mathfrak{V}(t, 3s)\}$ (which equals $U_0$ whenever $r \ge m\cdot 2^n$);
  - $\mathfrak{V}(\mathsf{up}, 3r) := \mathfrak{V}(\mathsf{tile}, 3(r + 1))$ (for $0 \le r < r^*$);
  - $\mathfrak{V}(\mathsf{nu}, 3r) := \{y_j \in U_0 : r < j \le r + 2^n\}$;
  - $\mathfrak{V}(\mathsf{right}, 3r) := \{y_{r + 2^n}\}$ if $r + 2^n < m\cdot 2^n$, else $\emptyset$.

- **Auxiliary spatial variables** (for $0 \le r < r^*$, and $\emptyset$ at all other $w$):
  - Set each base complement variable $\overline{a}(3r) := U_0 \setminus a(3r)$ for $0 \le r \le r^*$, each shift variable $a^\circ(3r) := a(3(r + 1))$ and shifted complement $\overline{a^\circ}(3r) := U_0 \setminus a^\circ(3r)$ for $0 \le r < r^*$, and (for $0 \le r < r^*$) $\mathsf{ut}(3r) := \bigcup_{t \in T} t(3r)$, $\mathsf{ant}(3r) := \bigcap_{t \in T} \mathsf{no}_t(3r)$, $\mathsf{eu}(3r) := \overline{\mathsf{equ}}^\circ(3r) \cap \mathsf{nu}^\circ(3r)$, $\mathsf{nt}_t(3r) := \overline{t}^\circ(3r) \cap \mathsf{no}_t^\circ(3r)$, plus the exact intermediate chaining sets $d_j$ for $\mathrm{UNION}_L/\mathrm{INTER}_L$ and $\mathsf{h} := b' \cup c$ for each $\mathrm{INTER}(c, a, b; b')$ instance (note $\mathsf{h}(3r) \subseteq U_0$ since $b'(3r), c(3r) \subseteq U_0$).
  - For each $\mathrm{UNION}(c, a, b)$ instance with fresh pair $(s, q)$: set $\mathfrak{V}(s, 3r+1) := U_0$, $\mathfrak{V}(s, 3r+2) := \emptyset$, $\mathfrak{V}(q, 3r+1) := \mathfrak{V}(a, 3r)$, $\mathfrak{V}(q, 3r+2) := \mathfrak{V}(b, 3r)$ for $0 \le r < r^*$, and $\mathfrak{V}(s, w) = \mathfrak{V}(q, w) := \emptyset$ for all other $w \in W$.

**Verification of (T1)–(T17):**
- Every spatial variable is a subset of $U_0$, changes only inside the finite window $[0, 3r^*]$, and is constant outside $[0, 3r^*]$; hence $\mathfrak{M}$ satisfies both **FSA** and **FCA**.
- (T1), (T4), (T5), and (T6) hold immediately by definition and Lemma 3.
- (T7): $\mathsf{range}$ holds at $3r$ iff $0 \le r < m\cdot 2^n$, where $\mathsf{tile}(3r) = \{y_r\} \neq \emptyset$.
- (T8): for $0 \le r < m\cdot 2^n$, $\mathsf{equ}(3r) \cap \mathsf{ut}(3r) \cap \mathsf{ant}(3r)$ contains $y_r$ (since $r \equiv r \pmod{2^n}$, $y_r \in t(3r)$ for $t = \tau(\lfloor r/2^n \rfloor, r \bmod 2^n)$, and for every $s > r$ we have $y_r \neq y_s$ so $y_r \notin t'(3s)$ for all $t' \in T$), and contains no $y_k \neq y_r$ (since $\mathsf{ut}(3r) = \{y_r\}$). For $m\cdot 2^n \le r < r^*$, $\mathsf{ut}(3r) = \emptyset = \mathsf{tile}(3r)$.
- (T9): for $0 \le r < m\cdot 2^n$ and $y_k \in \mathsf{no}_t(3r)$, by definition $y_k \notin t(3s)$ for all $s \in (r, m\cdot 2^n)$. In particular $y_k \notin t(3(r+1))$ (also true when $r+1 = m\cdot 2^n$ since $t(3m\cdot 2^n) = \emptyset$), and $y_k \notin t(3s)$ for all $s \in (r+1, m\cdot 2^n)$, so $y_k \in (U_0 \setminus t(3(r+1))) \cap \mathsf{no}_t(3(r+1)) = \mathsf{nt}_t(3r)$.
- (T10) holds directly by definition.
- (T11): for $0 \le r < r^*$, $\mathsf{equ}(3r) \cap \mathsf{nu}(3r) = \{y_j \in U_0 : j \equiv r \pmod{2^n} \text{ and } r < j \le r + 2^n\} = \mathsf{right}(3r)$.
- (T12): fix $0 \le r < r^*$ and $y_j \in U_0$ ($0 \le j < m\cdot 2^n$). We check $y_j \in \mathsf{nu}(3r) \iff y_j \in \mathsf{tile}(3(r+1)) \cup ((U_0 \setminus \mathsf{equ}(3(r+1))) \cap \mathsf{nu}(3(r+1)))$:
  - If $j = r + 1$: $y_j \in \mathsf{nu}(3r)$ and $y_j \in \mathsf{tile}(3(r+1))$.
  - If $r + 1 < j \le r + 2^n$: $y_j \in \mathsf{nu}(3r)$; also $0 < j - (r+1) < 2^n$ so $j \not\equiv r+1 \pmod{2^n}$ (hence $y_j \notin \mathsf{equ}(3(r+1))$), and $r+1 < j \le (r+1)+2^n$ (hence $y_j \in \mathsf{nu}(3(r+1))$).
  - If $j \le r$: $y_j \notin \mathsf{nu}(3r)$, $y_j \notin \mathsf{tile}(3(r+1))$, and $y_j \notin \mathsf{nu}(3(r+1))$.
  - If $j = r + 2^n + 1$: $y_j \notin \mathsf{nu}(3r)$, $y_j \notin \mathsf{tile}(3(r+1))$, and $j \equiv r + 1 \pmod{2^n}$ so $y_j \in \mathsf{equ}(3(r+1))$.
  - If $j > r + 2^n + 1$: $y_j \notin \mathsf{nu}(3r)$, $y_j \notin \mathsf{tile}(3(r+1))$, and $j > (r+1) + 2^n$ so $y_j \notin \mathsf{nu}(3(r+1))$.
  (Note that for $r = r^* - 1$, $r + 1 = r^* \ge m\cdot 2^n$, so both sides are $\emptyset$.)
- (T14): at every $3r$ ($0 \le r < m\cdot 2^n$), at most one $t \in T$ is nonempty (and has extension $\{y_r\}$).
- (T15)–(T16) follow immediately from tiling conditions (1)–(2).
- (T17): for $0 \le r < m\cdot 2^n$, $\mathbf{E}\,t$ holds at $3r$ iff $t = \tau(\lfloor r/2^n \rfloor, r \bmod 2^n)$. If $r \bmod 2^n \neq 2^n - 1$, then $\mathsf{up}(3r) = \{y_{r+1}\}$, and tiling condition (3) guarantees $\tau(\lfloor r/2^n \rfloor, (r \bmod 2^n) + 1) \neq t'$ whenever $\mathrm{up}(t) \neq \mathrm{down}(t')$, so $y_{r+1} \in \mathsf{no}_{t'}(3r)$ (since $y_{r+1} \notin t'(3s)$ for all $s \neq r+1$). For horizontal matching, either $r + 2^n \ge m\cdot 2^n$ (so $\mathsf{right}(3r) = \emptyset \subseteq \mathsf{no}_{t'}(3r)$), or $r + 2^n < m\cdot 2^n$ (so $\mathsf{right}(3r) = \{y_{r+2^n}\}$, and tiling condition (4) guarantees $y_{r+2^n} \in \mathsf{no}_{t'}(3r)$ whenever $\mathrm{right}(t) \neq \mathrm{left}(t')$).

Thus $(\mathfrak{M}, 0) \models \psi_{\mathcal{T}}$. Combining Sections 1, 4, and 5 yields `EXPSPACE`-completeness, and the Space Hierarchy Theorem unconditionally rules out membership in `PSPACE`. $\square$
