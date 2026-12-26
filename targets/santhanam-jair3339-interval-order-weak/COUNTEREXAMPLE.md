# Counterexample and Complete Characterization: Conjecture 1 of Santhanam, Basu, and Honavar (2011)

We **disprove** Conjecture 1 of Ganesh Ram Santhanam, Samik Basu, and Vasant Honavar (*Journal of Artificial Intelligence Research* **42**, 2011, 211–274, p. 235; Table 5, row 2):

> **Conjecture 1 (p. 235).** *If $\{\succ_i\}$ are total orders and $\triangleright$ is an arbitrary interval order, then $\succ_d$ is a weak order.*

In fact, $\succ_d$ can fail **both** negative transitivity (hence is not a weak order) **and** the Ferrers axiom (hence is not even an interval order), already for $3$ attributes with binary domains $\{0, 1\}$ and the paper's own Remark 2 interval order (p. 228). We also prove the exact **if and only if** characterization of when $\succ_d$ is a weak order for non-trivial total orders $\{\succ'_i\}$.

---

## 1. Definitions (Matching the Paper Verbatim)

From Table 2 (p. 217), Definition 8 (p. 223), Definition 11 (p. 225), and Definition 12 (p. 228, Remarks 1–2):
- A binary relation $\succ$ on a set $S$ is a **strict partial order** (`po`) if it is irreflexive and transitive; an **interval order** (`io`) if it is a strict partial order satisfying the **Ferrers** axiom $(x \succ y \land z \succ w) \implies (x \succ w \lor z \succ y)$; a **weak order** (`wo`) if it is a strict partial order satisfying **negative transitivity** $x \succ y \implies (x \succ z \lor z \succ y)$; and a **total order** (`to`) if it is a weak order satisfying completeness ($x \neq y \implies x \succ y \lor y \succ x$). (Note that Definition 12 p. 228 has a typographical slip writing "reflexive"; Remark 1 immediately states that $\triangleright$ is a strict partial order satisfying Ferrers, i.e., irreflexive, transitive, and Ferrers, and Remark 2 explicitly gives $\triangleright = \{(X_1, X_2)\}$ on $\{X_1, X_2, X_3\}$ as an interval order. The incomparability relation is $X_k \sim_\triangleright X_i :\iff X_k \neq X_i \land X_k \not\triangleright X_i \land X_i \not\triangleright X_k$.)
- For each attribute $X_i \in \mathcal{X} = \{X_1, \dots, X_m\}$ with domain $D_i$ and strict total order $\succ_i$, the worst frontier $\Phi_i(S)$ of a non-empty subset $S \subseteq D_i$ is the set of $\succ_i$-minimal elements of $S$ (a singleton $\{\min_{\succ_i}(S)\}$ when $\succ_i$ is a total order). Under Definition 8,
  $$A \succ'_i B \iff \forall b \in B\,\exists a \in A : a \succ_i b, \qquad A \succeq'_i B \iff A = B \lor A \succ'_i B.$$
  Since $\succ_i$ is a total order on $D_i$, $\succ'_i$ is a total order on $F(X_i) = \{\{d\} : d \in D_i\}$ isomorphic to $(D_i, \succ_i)$.
- By Definition 11 (p. 225), for valuations $\mathcal{U}, \mathcal{V} \in \prod_{i=1}^m F(X_i)$:
  $$\mathcal{U} \succ_d \mathcal{V} \iff \exists X_i \in \mathcal{X} : \mathcal{U}(X_i) \succ'_i \mathcal{V}(X_i) \;\land\; \forall X_k \in \mathcal{X} : (X_k \triangleright X_i \lor X_k \sim_\triangleright X_i) \implies \mathcal{U}(X_k) \succeq'_k \mathcal{V}(X_k).$$

---

## 2. Explicit 3-Attribute Binary Counterexample

Let:
- Attributes: $\mathcal{X} = \{X_1, X_2, X_3\}$.
- Relative importance: $\triangleright := \{(X_1, X_2)\}$ (literally the example of Remark 2, p. 228).
  - *Irreflexive:* no $(X_i, X_i) \in \triangleright$.
  - *Transitive:* vacuously true (no chain $X_a \triangleright X_b \triangleright X_c$).
  - *Ferrers:* the only pair in $\triangleright$ is $(X_1, X_2)$, so $(X_a \triangleright X_b \land X_c \triangleright X_d)$ forces $(a, b) = (c, d) = (1, 2)$, giving $X_1 \triangleright X_2$.
  - *Not a weak order (hence genuinely more general than Theorem 3):* $X_1 \triangleright X_2$, while $X_1 \sim_\triangleright X_3$ and $X_3 \sim_\triangleright X_2$ (violating negative transitivity).
  - Note the upper-or-incomparable sets $C(X_i) := \{X_k \in \mathcal{X} : X_k \triangleright X_i \lor X_k \sim_\triangleright X_i\}$:
    $$C(X_1) = \{X_1, X_3\}, \qquad C(X_2) = \{X_1, X_2, X_3\}, \qquad C(X_3) = \{X_1, X_2, X_3\}.$$
    (By Definition 11, for $X_k = X_i$ we already have $\mathcal{U}(X_i) \succ'_i \mathcal{V}(X_i)$, hence $\mathcal{U}(X_i) \succeq'_i \mathcal{V}(X_i)$; we include $X_i$ in $C(X_i)$ for compactness.)
- Domains and intra-attribute preferences: for each $i \in \{1, 2, 3\}$, let $D_i = \{0, 1\}$ with the strict total order $1 \succ_i 0$. Then $F(X_i) = \{\{0\}, \{1\}\}$ with the total order $\{1\} \succ'_i \{0\}$. (We abbreviate $\{d\}$ as $d$.)
- Compositional system $\langle R, \oplus, \models \rangle$: let $R = \{c_1, c_2, c_3\}$ be three components with attribute vectors $c_1 \mapsto (1, 0, 0)$, $c_2 \mapsto (0, 0, 1)$, $c_3 \mapsto (0, 1, 0)$, satisfaction predicate $\varphi = \top$, and singleton feasible compositions $\mathcal{U} = \{c_1\}$, $\mathcal{V} = \{c_2\}$, $\mathcal{W} = \{c_3\}$. Their complete valuations are:
  $$\mathcal{U} = (1, 0, 0), \qquad \mathcal{V} = (0, 0, 1), \qquad \mathcal{W} = (0, 1, 0).$$

### Verification Against Definition 11

1. **$\mathcal{U} \succ_d \mathcal{W}$ holds:** Choose witness $X_i = X_1$. We have $\mathcal{U}(X_1) = 1 \succ'_1 0 = \mathcal{W}(X_1)$. On $C(X_1) = \{X_1, X_3\}$, we check $\mathcal{U}(X_1) = 1 \succeq'_1 0 = \mathcal{W}(X_1)$ and $\mathcal{U}(X_3) = 0 \succeq'_3 0 = \mathcal{W}(X_3)$. Both hold (and $X_2 \notin C(X_1)$ since $X_1 \triangleright X_2$). Hence $\mathcal{U} \succ_d \mathcal{W}$.
2. **$\mathcal{U} \not\succ_d \mathcal{V}$:** The only attribute $X_i$ with $\mathcal{U}(X_i) \succ'_i \mathcal{V}(X_i)$ is $X_1$. However, $X_3 \in C(X_1)$ (since $X_3 \sim_\triangleright X_1$) and $\mathcal{U}(X_3) = 0 \not\succeq'_3 1 = \mathcal{V}(X_3)$. Hence $\mathcal{U} \not\succ_d \mathcal{V}$.
3. **$\mathcal{V} \not\succ_d \mathcal{W}$:** The only attribute $X_i$ with $\mathcal{V}(X_i) \succ'_i \mathcal{W}(X_i)$ is $X_3$. However, $X_2 \in C(X_3)$ (since $X_2 \sim_\triangleright X_3$) and $\mathcal{V}(X_2) = 0 \not\succeq'_2 1 = \mathcal{W}(X_2)$. Hence $\mathcal{V} \not\succ_d \mathcal{W}$.

Thus $\mathcal{U} \succ_d \mathcal{W}$ holds while neither $\mathcal{U} \succ_d \mathcal{V}$ nor $\mathcal{V} \succ_d \mathcal{W}$ holds, **violating negative transitivity** (Table 2, row 7, p. 217). Therefore **$\succ_d$ is not a weak order**, refuting Conjecture 1.

*(Moreover, $\mathcal{V} \not\succ_d \mathcal{U}$ [only candidate $X_3$ fails at $X_1 \in C(X_3)$] and $\mathcal{W} \not\succ_d \mathcal{V}$ [only candidate $X_2$ fails at $X_3 \in C(X_2)$], so incomparability is not transitive either. Even the **Ferrers axiom** fails on the same instance: $(1, 1, 0) \succ_d (1, 0, 0)$ [witness $X_2$] and $(0, 1, 1) \succ_d (0, 0, 1)$ [witness $X_2$], yet $(1, 1, 0) \not\succ_d (0, 0, 1)$ [candidates $X_1, X_2$ both fail at $X_3$] and $(0, 1, 1) \not\succ_d (1, 0, 0)$ [candidates $X_2, X_3$ both fail at $X_1$]. Hence $\succ_d$ is not even an interval order.)*

---

## 3. Exact Necessary and Sufficient Characterization

Assume $\mathcal{X} = \{X_1, \dots, X_m\}$ is finite, $\triangleright$ is an interval order on $\mathcal{X}$, and each $\succ'_i$ is a total order on a finite set $F(X_i)$ of size $d_i \ge 2$ (identifying $F(X_i)$ with $\{0, 1, \dots, d_i - 1\}$ under standard $>$; attributes with $d_i = 1$ are irrelevant constants and may be removed).

**Theorem.** *Under the above assumptions, $\succ_d$ (Definition 11) is a weak order on $\prod_{i=1}^m F(X_i)$ **if and only if** either:*
1. *$\triangleright$ is a total order (Theorem 3 of Santhanam–Basu–Honavar 2011); or*
2. *$\triangleright$ is a weak order whose unique non-singleton indifference class is its least important tier, consisting of exactly two attributes $X_a, X_b$ with $d_a = d_b = 2$.*

*Proof.*
By Theorem 1 (p. 231), $\succ_d$ is already a strict partial order, so $\succ_d$ is a weak order iff it is negatively transitive ($\mathcal{U} \succ_d \mathcal{W} \implies \mathcal{U} \succ_d \mathcal{V} \lor \mathcal{V} \succ_d \mathcal{W}$).

($\Leftarrow$) Case (1) is Theorem 3 (p. 233). For Case (2), list the attributes so that the tiers of $\triangleright$ from most to least important are $\{X_1\}, \dots, \{X_{m-2}\}, \{X_{m-1}, X_m\}$, with $d_{m-1} = d_m = 2$. Define the rank map $\phi : \prod_{i=1}^m F(X_i) \to \mathbb{Z}^{m-1}$ by
$$\phi(\mathcal{U}) := \bigl(\mathcal{U}(X_1), \dots, \mathcal{U}(X_{m-2}),\; \mathcal{U}(X_{m-1}) + \mathcal{U}(X_m)\bigr).$$
- If $\mathcal{U}$ and $\mathcal{V}$ differ on $\{X_1, \dots, X_{m-2}\}$, let $j^*$ be the least index where they differ. Since $X_1 \triangleright \dots \triangleright X_{j^*}$ and every $X_k$ ($k > j^*$) satisfies $X_{j^*} \triangleright X_k$, we have $\mathcal{U} \succ_d \mathcal{V} \iff \mathcal{U}(X_{j^*}) > \mathcal{V}(X_{j^*}) \iff \phi(\mathcal{U}) >_{\mathrm{lex}} \phi(\mathcal{V})$.
- If $\mathcal{U}$ and $\mathcal{V}$ agree on $\{X_1, \dots, X_{m-2}\}$, then on $\{0, 1\}^2$ with $X_{m-1} \sim_\triangleright X_m$, $\mathcal{U} \succ_d \mathcal{V}$ holds iff $(\mathcal{U}(X_{m-1}), \mathcal{U}(X_m))$ dominates $(\mathcal{V}(X_{m-1}), \mathcal{V}(X_m))$ coordinatewise and strictly in at least one coordinate. On $\{0, 1\}^2$, this holds iff $\mathcal{U}(X_{m-1}) + \mathcal{U}(X_m) > \mathcal{V}(X_{m-1}) + \mathcal{V}(X_m)$ (the only pairs with equal sum are $(1, 0)$ and $(0, 1)$, which are incomparable), i.e., iff $\phi(\mathcal{U}) >_{\mathrm{lex}} \phi(\mathcal{V})$.

Since $>_{\mathrm{lex}}$ on $\mathbb{Z}^{m-1}$ is a weak order, its pullback $\succ_d$ under $\phi$ is a weak order.

($\Rightarrow$) We show that every other interval order $\triangleright$ admits a triple $(\mathcal{U}, \mathcal{V}, \mathcal{W})$ with $\mathcal{U} \succ_d \mathcal{W}$, $\mathcal{U} \not\succ_d \mathcal{V}$, and $\mathcal{V} \not\succ_d \mathcal{W}$. In each case, set all attributes outside the listed subset to $0$ on all three valuations (so they tie and never serve as witnesses or blockers).
- *Case A: $\triangleright$ is not a weak order.* Since $\triangleright$ is a strict partial order failing negative transitivity, there exist distinct $X_1, X_2, X_3 \in \mathcal{X}$ with $X_1 \triangleright X_2$, $X_1 \sim_\triangleright X_3$, and $X_2 \sim_\triangleright X_3$. Set $(\mathcal{U}, \mathcal{V}, \mathcal{W})$ on $(X_1, X_2, X_3)$ to $((1, 0, 0), (0, 0, 1), (0, 1, 0))$. As in Section 2, $\mathcal{U} \succ_d \mathcal{W}$ (witness $X_1$, since $X_2 \notin C(X_1)$), $\mathcal{U} \not\succ_d \mathcal{V}$ (only candidate $X_1$ fails at $X_3 \in C(X_1)$), and $\mathcal{V} \not\succ_d \mathcal{W}$ (only candidate $X_3$ fails at $X_2 \in C(X_3)$).
- *Case B: $\triangleright$ is a weak order with a non-singleton tier that is not least.* Pick distinct $X_a, X_b$ in that tier ($X_a \sim_\triangleright X_b$) and $X_c$ strictly below it ($X_a \triangleright X_c$, $X_b \triangleright X_c$). Set $(\mathcal{U}, \mathcal{V}, \mathcal{W})$ on $(X_a, X_b, X_c)$ to $((1, 0, 1), (0, 1, 0), (1, 0, 0))$. Then $\mathcal{U} \succ_d \mathcal{W}$ (witness $X_c$, all other attributes tie); $\mathcal{U} \not\succ_d \mathcal{V}$ (candidates $X_a, X_c$ both fail at $X_b$, since $X_b \sim_\triangleright X_a$ and $X_b \triangleright X_c$); and $\mathcal{V} \not\succ_d \mathcal{W}$ (only candidate $X_b$ fails at $X_a \sim_\triangleright X_b$).
- *Case C: $\triangleright$ is a weak order whose sole non-singleton tier is the least tier, of size $\ge 3$.* Pick distinct $X_a, X_b, X_c$ in that tier (mutually $\sim_\triangleright$). Set $(\mathcal{U}, \mathcal{V}, \mathcal{W})$ on $(X_a, X_b, X_c)$ to $((1, 1, 0), (0, 0, 1), (1, 0, 0))$. Then $\mathcal{U} \succ_d \mathcal{W}$ (witness $X_b$), $\mathcal{U} \not\succ_d \mathcal{V}$ (candidates $X_a, X_b$ fail at $X_c$), and $\mathcal{V} \not\succ_d \mathcal{W}$ (only candidate $X_c$ fails at $X_a$).
- *Case D: $\triangleright$ is a weak order whose sole non-singleton tier is the least tier $\{X_a, X_b\}$ of size $2$, with $\max(d_a, d_b) \ge 3$ (WLOG $d_b \ge 3$).* Set $(\mathcal{U}, \mathcal{V}, \mathcal{W})$ on $(X_a, X_b)$ to $((1, 1), (0, 2), (1, 0))$. Then $\mathcal{U} \succ_d \mathcal{W}$ (witness $X_b$), $\mathcal{U} \not\succ_d \mathcal{V}$ (only candidate $X_a$ fails at $X_b$), and $\mathcal{V} \not\succ_d \mathcal{W}$ (only candidate $X_b$ fails at $X_a$).

These four cases exhaust all interval orders not satisfying (1) or (2), completing the proof. $\square$
