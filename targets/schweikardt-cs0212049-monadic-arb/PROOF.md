# Disproof: `Theorem collapse_Monadic_UU` Fails for Arbitrary Structures

**Theorem (Negative answer to `arXiv:cs/0212049v1`, `L3312–3314`).**
`Theorem~\ref{theorem:collapse_Monadic_UU}` (`L2666–2672`) is **false** when replacing `$\mathbb{Z}$-embeddable structures` with `arbitrary structures`. Specifically, for the infinite linearly ordered universe $\langle \mathbf{U}, < \rangle := \langle \mathbb{R}, < \rangle$, the empty finite subset $\mathrm{Mon}' := \emptyset \subseteq \mathrm{Mon}$ (hence also for any $\mathrm{Mon}' \subseteq \mathrm{Mon}$), the single-unary-symbol signature $\tau := \{R\}$, and $k := 3$ rounds:
there exist two structures $\mathcal{A}, \mathcal{B}$ over $\langle \mathbb{R}, \tau \rangle$ such that:
1. For **every** $r \in \mathbb{N}$, Duplicator wins the $r$-round $\mathrm{FO}_{\mathrm{adom}}(<)$-game:
   $$\langle \mathrm{adom}(\mathcal{A}), <, R^{\mathcal{A}} \rangle \;\equiv_r\; \langle \mathrm{adom}(\mathcal{B}), <, R^{\mathcal{B}} \rangle.$$
2. For **every** pair of strictly increasing (in particular, every pair of $<$-preserving) mappings $\alpha : \mathrm{adom}(\mathcal{A}) \to \mathbb{R}$ and $\beta : \mathrm{adom}(\mathcal{B}) \to \mathbb{R}$, Spoiler wins the $3$-round $\mathrm{FO}(<)$-game (hence also the $3$-round $\mathrm{FO}(<, \mathrm{Mon}')$-game):
   $$\langle \mathbb{R}, <, \alpha(R^{\mathcal{A}}) \rangle \;\not\equiv_3\; \langle \mathbb{R}, <, \beta(R^{\mathcal{B}}) \rangle.$$

Equivalently, by `Theorem~\ref{theorem:EF-Collapse}` (`L2102–2118`), the natural generic collapse $\mathrm{OrderGen}\,\mathrm{FO}(<, \mathrm{Mon}) = \mathrm{FO}_{\mathrm{adom}}(<)$ **fails** on the class $\mathcal{C}_{\mathrm{arb}}$ of arbitrary structures over $\langle \mathbb{R}, <, \mathrm{Mon} \rangle$ (indeed, even $\mathrm{OrderGen}\,\mathrm{FO}(<) \neq \mathrm{FO}_{\mathrm{adom}}(<)$ on $\mathcal{C}_{\mathrm{arb}}$ over $\langle \mathbb{R}, < \rangle$).

---

## 1. The Counterexample Structures

Set $\langle \mathbf{U}, < \rangle := \langle \mathbb{R}, < \rangle$ and $\tau := \{R\}$ with $R$ unary. Define:
- $\mathcal{A}$:
  $$R^{\mathcal{A}} = \mathrm{adom}(\mathcal{A}) := \mathbb{Z} \subseteq \mathbb{R},$$
  which has order type $\mathbb{Z} = \omega^* + \omega$.
- $\mathcal{B}$:
  $$C_1 := \mathbb{Z}_{\le -1} \cup \Bigl\{-\tfrac{1}{n} : n \in \mathbb{Z}_{\ge 2}\Bigr\} \subseteq (-\infty, 0), \qquad C_2 := \Bigl\{1 + \tfrac{1}{n} : n \in \mathbb{Z}_{\ge 2}\Bigr\} \cup \mathbb{Z}_{\ge 2} \subseteq (1, +\infty),$$
  $$R^{\mathcal{B}} = \mathrm{adom}(\mathcal{B}) := C_1 \cup C_2 \subseteq \mathbb{R}.$$
  Verify the exact order type of $C_1$ and $C_2$:
  - $C_1$: $\cdots < -3 < -2 < -1 < -\frac{1}{2} < -\frac{1}{3} < -\frac{1}{4} < \cdots$, which is order-isomorphic to $\mathbb{Z}$ via the explicit bijection $\iota_1(m) := m$ for $m \le -1$ and $\iota_1(m) := -\frac{1}{m+2}$ for $m \ge 0$ (check: $\iota_1(-1) = -1 < -\frac{1}{2} = \iota_1(0) < -\frac{1}{3} = \iota_1(1) < \cdots$).
  - $C_2$: $\cdots < 1 + \frac{1}{4} < 1 + \frac{1}{3} < 1 + \frac{1}{2} < 2 < 3 < 4 < \cdots$, which is order-isomorphic to $\mathbb{Z}$ via $\iota_2(m) := 1 + \frac{1}{2 - m}$ for $m \le 0$ and $\iota_2(m) := m + 1$ for $m \ge 1$ (check: $\cdots < 1 + \frac{1}{3} = \iota_2(-1) < 1 + \frac{1}{2} = \iota_2(0) < 2 = \iota_2(1) < 3 = \iota_2(2) < \cdots$).
  - Every element of $C_1$ is strictly below $0$, and every element of $C_2$ is strictly above $1$; hence $C_1 < C_2$ and $(R^{\mathcal{B}}, <) \cong (\mathbb{Z} + \mathbb{Z}, <)$.

Both $\mathcal{A}$ and $\mathcal{B}$ are valid structures over $\langle \mathbb{R}, \tau \rangle$ (with active domains $\subseteq \mathbb{R}$), and both are fixed independently of $r$ and $\mathrm{Mon}'$.

---

## 2. Duplicator Wins the $r$-Round $\mathrm{FO}_{\mathrm{adom}}(<)$-Game for Every $r \in \mathbb{N}$

**Lemma 1.** For every $r \in \mathbb{N}$, $\langle \mathrm{adom}(\mathcal{A}), <, R^{\mathcal{A}} \rangle \equiv_r \langle \mathrm{adom}(\mathcal{B}), <, R^{\mathcal{B}} \rangle$.

*Proof.* Write $A := \mathrm{adom}(\mathcal{A}) \cong \mathbb{Z}$ and $B := \mathrm{adom}(\mathcal{B}) \cong \mathbb{Z} + \mathbb{Z}$. For any two elements $u \le v$ in $A$ (resp. in $B$), define the directed distance
$$d(u, v) := |\{z : u \le z < v\}| \in \mathbb{Z}_{\ge 0} \cup \{\infty\}.$$
Notice:
- $d(u, v) = 0 \iff u = v$, and $d(u, v) \ge 1 \iff u < v$.
- For any $u \le w \le v$: $d(u, v) = d(u, w) + d(w, v)$ (with $\infty + t = t + \infty = \infty$).
- For every element $u$ and every $s \in \mathbb{Z}_{\ge 1}$, $u$ has a unique $s$-th successor $u^{(+s)}$ (with $u < u^{(+s)}$ and $d(u, u^{(+s)}) = s$) and a unique $s$-th predecessor $u^{(-s)}$ (with $u^{(-s)} < u$ and $d(u^{(-s)}, u) = s$), staying within the same $\mathbb{Z}$-copy.
- In $B$, $d(u, v) = \infty$ if and only if $u \in C_1$ and $v \in C_2$.

We prove by induction on the number $m \ge 0$ of remaining rounds that Duplicator preserves the following invariant on the currently pebbled tuples $(a_1, \dots, a_t) \in A^t$ and $(b_1, \dots, b_t) \in B^t$:
- *(Order)* For all $i, j \in \{1, \dots, t\}$: $a_i < a_j \iff b_i < b_j$ and $a_i = a_j \iff b_i = b_j$.
- *(Truncated distance)* For all $i, j \in \{1, \dots, t\}$ with $a_i < a_j$:
  $$\text{either } d(a_i, a_j) = d(b_i, b_j) < 2^m, \qquad \text{or both } d(a_i, a_j) \ge 2^m \text{ and } d(b_i, b_j) \ge 2^m.$$

*(Base case $t = 0$, $m = r$.)* Both conditions hold vacuously.

*(Atomic isomorphism at $m = 0$.)* By *(Order)*, the map $a_i \mapsto b_i$ is a partial isomorphism for $<$, and since $R^A = A$ and $R^B = B$, both $R(a_i)$ and $R(b_i)$ are always true.

*(Inductive step from $m \ge 1$ to $m - 1$.)* By symmetry between the two structures (every property used below holds identically in both $A$ and $B$), write $(X, Y)$ for either $(A, B)$ or $(B, A)$, $(x_i, y_i)$ for the pebbled pairs, and let Spoiler pick $x \in X$.
- **Case 0 ($t = 0$):** Duplicator picks any $y \in Y$. Vacuously preserves both conditions.
- **Case 1 ($x = x_i$ for some $i$):** Duplicator sets $y := y_i$. All distances involving $x, y$ agree with those involving $x_i, y_i$, and $d < 2^m$ implies either $d < 2^{m-1}$ (still equal) or $d \ge 2^{m-1}$ (both $\ge 2^{m-1}$).
- **Case 2 ($x < x_{\min}$, where $x_{\min} = \min_i x_i$, matched with $y_{\min} = \min_i y_i$):** If $d(x, x_{\min}) < 2^{m-1}$, Duplicator sets $y := y_{\min}^{(-d(x, x_{\min}))}$; then $d(y, y_{\min}) = d(x, x_{\min}) < 2^{m-1}$. Otherwise ($d(x, x_{\min}) \ge 2^{m-1}$), Duplicator sets $y := y_{\min}^{(-2^{m-1})}$; then $d(y, y_{\min}) = 2^{m-1} \ge 2^{m-1}$. For every other $x_j > x_{\min}$, $d(x, x_j) = d(x, x_{\min}) + d(x_{\min}, x_j)$ and $d(y, y_j) = d(y, y_{\min}) + d(y_{\min}, y_j)$: if both terms match exactly and sum $< 2^{m-1}$ they stay equal; otherwise both sums are $\ge 2^{m-1}$ (check: if $d(x, x_{\min}) < 2^{m-1}$ and $d(x_{\min}, x_j) \neq d(y_{\min}, y_j)$, then by the $m$-invariant both $d(x_{\min}, x_j), d(y_{\min}, y_j) \ge 2^m > 2^{m-1}$, so both sums exceed $2^{m-1}$; if $d(x, x_{\min}) \ge 2^{m-1}$, then both $d(x, x_{\min}), d(y, y_{\min}) \ge 2^{m-1}$, so both sums are $\ge 2^{m-1}$!).
- **Case 3 ($x > x_{\max}$):** Completely symmetric to Case 2 using $(+s)$ successors.
- **Case 4 ($x_L < x < x_R$, where $x_L$ is the largest pebbled element $< x$ and $x_R$ is the smallest pebbled element $> x$, matched with $y_L < y_R$):**
  - If $d(x_L, x_R) = d(y_L, y_R) < 2^m$: set $s := d(x_L, x)$ ($1 \le s < d(x_L, x_R)$) and choose $y := y_L^{(+s)}$. Then $y_L < y < y_R$, $d(y_L, y) = d(x_L, x)$, and $d(y, y_R) = d(y_L, y_R) - s = d(x_L, x_R) - s = d(x, x_R)$.
  - If both $d(x_L, x_R) \ge 2^m$ and $d(y_L, y_R) \ge 2^m$:
    - *Subcase 4a ($d(x_L, x) < 2^{m-1}$):* set $y := y_L^{(+d(x_L, x))}$. Then $d(y_L, y) = d(x_L, x) < 2^{m-1} < 2^m \le d(y_L, y_R)$, so $y_L < y < y_R$. Moreover $d(x, x_R) = d(x_L, x_R) - d(x_L, x) > 2^m - 2^{m-1} = 2^{m-1}$, and identically $d(y, y_R) > 2^{m-1}$ (if $d(y_L, y_R) = \infty$, $d(y, y_R) = \infty \ge 2^{m-1}$).
    - *Subcase 4b ($d(x, x_R) < 2^{m-1}$):* symmetric to 4a, setting $y := y_R^{(-d(x, x_R))}$.
    - *Subcase 4c ($d(x_L, x) \ge 2^{m-1}$ and $d(x, x_R) \ge 2^{m-1}$):* set $y := y_L^{(+2^{m-1})}$. Then $d(y_L, y) = 2^{m-1} \ge 2^{m-1}$ and $d(y, y_R) = d(y_L, y_R) - 2^{m-1} \ge 2^m - 2^{m-1} = 2^{m-1}$ (and $y < y_R$ since $2^{m-1} \ge 1$).
  - Distances to any pebbled $x_j \le x_L$ or $x_j \ge x_R$ satisfy the $(m-1)$-invariant by additivity of $d$, just as in Case 2: if $d(x_j, x_L) + d(x_L, x) < 2^{m-1}$, then both summands are $< 2^{m-1}$, hence match identically in $Y$, so the sums are equal; otherwise both sums are $\ge 2^{m-1}$.

This completes the induction. $\square$

---

## 3. Spoiler Wins the $3$-Round $\mathrm{FO}(<)$-Game for Every Pair of Strictly Increasing Embeddings

Consider the $\mathrm{FO}(<, \tau)$-sentence (using NO monadic predicates at all):
$$\begin{aligned}
\varphi \;:=\; \exists x \Bigl(&\neg R(x) \;\land\; \bigl(\exists a\,(R(a) \land a < x)\bigr) \;\land\; \bigl(\exists b\,(R(b) \land x < b)\bigr) \\
&\land\; \bigl(\forall a\,((R(a) \land a < x) \to \exists a'\,(R(a') \land a < a' \land a' < x))\bigr) \\
&\land\; \bigl(\forall b\,((R(b) \land x < b) \to \exists b'\,(R(b') \land x < b' \land b' < b))\bigr)\Bigr).
\end{aligned}$$
Its quantifier rank is $1 + \max(0, 1, 1, 2, 2) = 3$.

**Lemma 2.** Let $\alpha : A \to \mathbb{R}$ and $\beta : B \to \mathbb{R}$ be **any** strictly increasing mappings (in particular, any $<$-preserving mappings in the sense of `Definition~\ref{definition:KleinerPreserving}`, `L1283–1294`). Then:
$$\langle \mathbb{R}, <, \alpha(R^{\mathcal{A}}) \rangle \not\models \varphi \qquad\text{and}\qquad \langle \mathbb{R}, <, \beta(R^{\mathcal{B}}) \rangle \models \varphi.$$
Consequently, Spoiler wins the $3$-round $\mathrm{FO}(<)$-game (and hence the $3$-round $\mathrm{FO}(<, \mathrm{Mon}')$-game) on $\langle \mathbb{R}, <, \mathrm{Mon}', \alpha(R^{\mathcal{A}}) \rangle$ and $\langle \mathbb{R}, <, \mathrm{Mon}', \beta(R^{\mathcal{B}}) \rangle$.

*Proof.*
- **($\langle \mathbb{R}, <, \alpha(R^{\mathcal{A}}) \rangle \not\models \varphi$):** Suppose for contradiction that some $x \in \mathbb{R} \setminus \alpha(\mathbb{Z})$ witnesses $\varphi$. Then there exist $m, M \in \mathbb{Z}$ such that $\alpha(m) < x < \alpha(M)$. Because $\alpha$ is strictly increasing, $m < M$, and the set $S := \{j \in \mathbb{Z} : \alpha(j) < x\}$ is nonempty ($m \in S$) and bounded above by $M$ (if $j \ge M$, then $\alpha(j) \ge \alpha(M) > x$). Therefore $m^* := \max S \in \mathbb{Z}$ exists. Setting $a := \alpha(m^*) \in \alpha(R^{\mathcal{A}})$, we have $a < x$, yet there is **no** $a' = \alpha(j) \in \alpha(R^{\mathcal{A}})$ with $a < a' < x$ (since $\alpha(j) < x$ implies $j \le m^*$, hence $\alpha(j) \le \alpha(m^*) = a$). This contradicts $\varphi$.
- **($\langle \mathbb{R}, <, \beta(R^{\mathcal{B}}) \rangle \models \varphi$):** Because $\beta$ is strictly increasing and $C_1 < C_2$, the nonempty set $\beta(C_1) \subseteq \mathbb{R}$ is bounded above by every element of the nonempty set $\beta(C_2)$. By Dedekind completeness of $\mathbb{R}$, $x := \sup_{\mathbb{R}} \beta(C_1) \in \mathbb{R}$ exists.
  - For every $u \in C_1$, let $u^+ \in C_1$ be its immediate successor in $C_1$; then $\beta(u) < \beta(u^+) \le x$, so $\beta(u) < x$ strictly, and setting $a' := \beta(u^+) \in \beta(C_1)$ satisfies $\beta(u) < a' < x$ (since $\beta(u^+) < \beta((u^+)^+) \le x$).
  - For every $v \in C_2$, let $v^- \in C_2$ be its immediate predecessor in $C_2$; since every element of $\beta(C_2)$ is an upper bound of $\beta(C_1)$, we have $x \le \beta(v^-) < \beta(v)$, so $x < \beta(v)$ strictly, and setting $b' := \beta(v^-) \in \beta(C_2)$ satisfies $x < b' < \beta(v)$ (since $x \le \beta((v^-)^-) < \beta(v^-)$).
  - Since $\beta(R^{\mathcal{B}}) = \beta(C_1) \cup \beta(C_2)$ and every element of $\beta(C_1)$ is $< x$ while every element of $\beta(C_2)$ is $> x$, we have $x \notin \beta(R^{\mathcal{B}})$.
  - Both $\beta(C_1)$ and $\beta(C_2)$ are nonempty. Hence $x$ witnesses $\langle \mathbb{R}, <, \beta(R^{\mathcal{B}}) \rangle \models \varphi$.

Since $\mathrm{qr}(\varphi) = 3$, the Ehrenfeucht–Fraïssé theorem (or the direct 3-round Spoiler play: Round 1 play $x = \sup_{\mathbb{R}}\beta(C_1)$, forcing $y \in \mathbb{R} \setminus \alpha(\mathbb{Z})$ with some $\alpha(m) < y < \alpha(M)$; Round 2 play $y' = \alpha(m^*)$ for $m^* = \max\{j : \alpha(j) < y\}$, forcing $x' = \beta(u) \in \beta(C_1)$; Round 3 play $x'' = \beta(u^+)$ with $x' < x'' < x$, leaving no $y'' \in \alpha(\mathbb{Z})$ with $y' < y'' < y$) gives $\langle \mathbb{R}, <, \alpha(R^{\mathcal{A}}) \rangle \not\equiv_3 \langle \mathbb{R}, <, \beta(R^{\mathcal{B}}) \rangle$. $\square$

---

## 4. Verification That $\varphi$ Is Strictly $<$-Generic (`Definition~\ref{definition:kleiner-generic}`)

For completeness (confirming the failure of $\mathrm{OrderGen}\,\mathrm{FO}(<, \mathrm{Mon}) = \mathrm{FO}_{\mathrm{adom}}(<)$ in `Theorem~\ref{theorem:EF-Collapse}`, `L2102–2118`), we verify that $\varphi$ is $<$-generic on $\mathcal{C}_{\mathrm{arb}}$ over $\langle \mathbb{R}, < \rangle$.

Let $\mathcal{S}_1, \mathcal{S}_2$ be any two $<$-isomorphic $\langle \mathbb{R}, \tau \rangle$-structures, witnessed by an isomorphism
$$h : \bigl\langle \overline{\mathrm{adom}(\mathcal{S}_1)}, <, R^{\mathcal{S}_1}, \overline{\mathrm{adom}(\mathcal{S}_1)} \setminus \mathbb{R} \bigr\rangle \xrightarrow{\;\sim\;} \bigl\langle \overline{\mathrm{adom}(\mathcal{S}_2)}, <, R^{\mathcal{S}_2}, \overline{\mathrm{adom}(\mathcal{S}_2)} \setminus \mathbb{R} \bigr\rangle.$$
Suppose $\langle \mathbb{R}, <, R^{\mathcal{S}_1} \rangle \models \varphi$ with witness $x \in \mathbb{R} \setminus R^{\mathcal{S}_1}$. Let $L := \{a \in R^{\mathcal{S}_1} : a < x\}$ (nonempty, no max) and $G := \{b \in R^{\mathcal{S}_1} : b > x\}$ (nonempty, no min); then $R^{\mathcal{S}_1} = L \cup G$. Let $s := \sup_{\mathbb{R}} L \in \mathbb{R}$, and partition $\mathrm{adom}(\mathcal{S}_1)$ into $P := \{u \in \mathrm{adom}(\mathcal{S}_1) : u < s\}$ and $Q := \{u \in \mathrm{adom}(\mathcal{S}_1) : u \ge s\}$. Then $L \subseteq P$ (since $L$ has no max) and $G \subseteq Q$ (since $s \le x < b$ for all $b \in G$), and $P$ has no max (by definition of $s = \sup_{\mathbb{R}} L$). Thus there is an element $c \in \overline{\mathrm{adom}(\mathcal{S}_1)} \cap \mathbb{R}$ satisfying $L < c < G$ and $c \notin R^{\mathcal{S}_1}$ (namely $c = s$ if $s \in \mathrm{adom}(\mathcal{S}_1)$, or the Dedekind gap $(P, Q)$ of $\mathrm{adom}(\mathcal{S}_1)$ otherwise, which lies strictly between $P \neq \emptyset$ and $Q \neq \emptyset$ and hence in $\mathbb{R}$ rather than $\{-\infty, +\infty\}$).

Set $y := h(c) \in \overline{\mathrm{adom}(\mathcal{S}_2)}$. Since $c \notin \overline{\mathrm{adom}(\mathcal{S}_1)} \setminus \mathbb{R}$, we have $y \in \mathbb{R}$. Because $h$ is an order isomorphism mapping $R^{\mathcal{S}_1}$ onto $R^{\mathcal{S}_2}$, we have $y \notin R^{\mathcal{S}_2}$, $\{a' \in R^{\mathcal{S}_2} : a' < y\} = h(L)$ (nonempty, no max), and $\{b' \in R^{\mathcal{S}_2} : b' > y\} = h(G)$ (nonempty, no min). Thus $y$ witnesses $\langle \mathbb{R}, <, R^{\mathcal{S}_2} \rangle \models \varphi$. By symmetry, $\langle \mathbb{R}, <, R^{\mathcal{S}_1} \rangle \models \varphi \iff \langle \mathbb{R}, <, R^{\mathcal{S}_2} \rangle \models \varphi$. $\square$

---

## 5. Proof of the Main Theorem & Scope Remarks

Combining Lemmas 1 and 2 directly refutes `Definition~\ref{definition:TranslatingStrategies}` (`L2051–2095`) for $\langle \mathbf{U}, < \rangle = \langle \mathbb{R}, < \rangle$, $\mathcal{N} = \mathrm{Mon}$, $\mathcal{N}' = \emptyset$, $\tau = \{R\}$, and $k = 3$: no $r(3) \in \mathbb{N}$ can exist, since $(\mathcal{A}, \mathcal{B})$ satisfies $\langle \mathrm{adom}(\mathcal{A}), <, R^{\mathcal{A}} \rangle \equiv_{r(3)} \langle \mathrm{adom}(\mathcal{B}), <, R^{\mathcal{B}} \rangle$ yet fails $\langle \mathbb{R}, <, \alpha(R^{\mathcal{A}}) \rangle \equiv_3 \langle \mathbb{R}, <, \beta(R^{\mathcal{B}}) \rangle$ for every pair of $<$-preserving embeddings $\alpha, \beta$. Hence `Theorem~\ref{theorem:collapse_Monadic_UU}` (`L2666–2672`) is **false** for arbitrary structures. $\square$

**Remarks.**
1. Notice that even the weaker-looking structure $\mathcal{B}_0 = \omega + \omega^*$ from `L3304–3310` has a Dedekind gap in $\mathbb{R}$, and comparing $\omega + \omega^*$ (1 gap) with $\omega + \mathbb{Z} + \omega^*$ (2 gaps) similarly breaks `FO_adom(<)` equivalence vs. `FO(<)`! Our pair $(\mathbb{Z}, \mathbb{Z} + \mathbb{Z})$ is the simplest possible discrete counterexample.
2. This disproves `L3312–3314` (`Theorem~\ref{theorem:collapse_Monadic_UU}` for arbitrary structures, equivalently `OrderGen FO(<, Mon) = FO_adom(<)` on $\mathcal{C}_{\mathrm{arb}}$). It does **not** settle the distinct open question at `L8631–8633` asking whether `OrderGen FO(<, Mon) = OrderGen FO(<)` on $\mathcal{C}_{\mathrm{arb}}$ over every $\langle \mathbf{U}, <, \mathrm{Mon} \rangle$, since $\varphi$ already lies in $\mathrm{FO}(<)$.
3. The same failure shows that any potential extension of `Theorem~\ref{theorem:collapse_Monadic_UU}` to arbitrary structures over non-discrete orders would necessarily have to replace $\mathrm{adom}(\mathcal{A})$ in `(*)` (`L2683–2685`) by the Dedekind completion $\overline{\mathrm{adom}(\mathcal{A})}$ (as already done in `Definition~\ref{definition:kleiner-generic}`, `L1257`, though not in `Definition~\ref{definition:TranslatingStrategies}`, `L2075`, or `Theorem~\ref{theorem:EF-Collapse}`, `L2115`).
