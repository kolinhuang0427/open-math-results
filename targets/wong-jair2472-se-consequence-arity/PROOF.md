# Proof: Unbounded-Arity Inference Rules Are Required for SE-Consequence

## Definitions (Wong 2008, Sections 2–4)

Let $\mathcal{A}$ be a fixed set of propositional atoms. A (disjunctive logic program) **rule** is a triple of finite subsets $r = (H(r), B^+(r), B^-(r))$ of $\mathcal{A}$, written
$$H(r) \leftarrow B^+(r),\, \mathrm{not}\, B^-(r).$$
A **logic program** $P$ is a set of rules over $\mathcal{A}$. For $X, Y \subseteq \mathcal{A}$:
- $Y \models r$ iff either $B^+(r) \not\subseteq Y$, or $B^-(r) \cap Y \ne \emptyset$, or $H(r) \cap Y \ne \emptyset$.
- The Gelfond–Lifschitz reduct of $r$ with respect to $Y$ is $r^Y := (H(r) \leftarrow B^+(r))$ if $B^-(r) \cap Y = \emptyset$, and is omitted (always satisfied) if $B^-(r) \cap Y \ne \emptyset$.
- $(X, Y)$ is an **SE-model** of $r$, written $(X, Y) \models r$, iff $X \subseteq Y$, $Y \models r$, and $X \models r^Y$ (where $X \models r^Y$ means either $B^-(r) \cap Y \ne \emptyset$, or $B^+(r) \not\subseteq X$, or $H(r) \cap X \ne \emptyset$).
- $(X, Y) \models P$ iff $(X, Y) \models r$ for every $r \in P$.
- **SE-consequence:** $P \models_s r$ iff every SE-model $(X, Y)$ of $P$ (over $\mathcal{A}$) is also an SE-model of $r$.

Let $m \ge 0$ be an integer. An inference rule instance $s_1, \dots, s_t / r$ (with $s_1, \dots, s_t, r$ rules over $\mathcal{A}$ and $0 \le t \le m$) is **sound** for SE-consequence iff $\{s_1, \dots, s_t\} \models_s r$ (for $t = 0$, this means $\emptyset \models_s r$, i.e., every SE-model $(X, Y)$ with $X \subseteq Y \subseteq \mathcal{A}$ satisfies $r$). A collection $\mathcal{R}$ of sound inference rule instances has **arity at most $m$** if every instance in $\mathcal{R}$ has $t \le m$ premises. A **derivation** of $r$ from $P$ using $\mathcal{R}$ is a finite sequence of rules $d_1, \dots, d_L$ over $\mathcal{A}$ with $d_L = r$ such that each $d_k$ either belongs to $P$ or is the conclusion of an instance in $\mathcal{R}$ whose premises lie in $\{d_1, \dots, d_{k-1}\}$. We write $P \vdash_{\mathcal{R}} r$ if such a derivation exists.

---

## Main Theorem

**Theorem.** *Let $n \ge 1$ be an integer and let $\mathcal{A}$ be any set of atoms containing $n + 1$ distinct atoms $U_n := \{a, x_1, \dots, x_n\}$. Define the $(n + 1)$-rule program*
$$P_n := \{r_i : a \leftarrow \mathrm{not}\, x_i \mid 1 \le i \le n\} \cup \{r_{n+1} : \leftarrow x_1, \dots, x_n\}$$
*and the fact rule $g := (a \leftarrow)$. Then:*
1. *$P_n \models_s g$ (and Wong's `S-HYP` derives $g$ from $P_n$ in a single $(n+1)$-premise step).*
2. *For **every** collection $\mathcal{R}$ of sound SE-consequence inference rule instances over $\mathcal{A}$ of arity at most $n$, we have $P_n \not\vdash_{\mathcal{R}} g$.*

**Proof.**

### Part 1: Entailment and $(n+1)$-ary derivability

Let $(X, Y)$ be any SE-model of $P_n$ over $\mathcal{A}$ (so $X \subseteq Y \subseteq \mathcal{A}$). Because $Y \models r_{n+1}$, we have $\{x_1, \dots, x_n\} \not\subseteq Y$, so there exists $j \in \{1, \dots, n\}$ with $x_j \notin Y$. Then $B^-(r_j) \cap Y = \emptyset$, so $X \models r_j^Y = (a \leftarrow)$, giving $a \in X$ (and hence $a \in Y$). Thus $Y \models g$ and $X \models g^Y$, so $(X, Y) \models g$. Therefore $P_n \models_s g$.

Applying Wong's `S-HYP` with the $n$ negative premises $r_1, \dots, r_n$ ($A_i = \{a\}, B_i = C_i = \emptyset$) and the positive premise $r_{n+1}$ ($A = C = \emptyset$, positive body $\{x_1, \dots, x_n\}$) yields conclusion
$$a; \dots; a \leftarrow,$$
which (as rules are triples of sets) is precisely $g = (a \leftarrow)$.

*(Minimality remark: For each $j \in \{1, \dots, n\}$, $(\emptyset, \{a\} \cup (\{x_1, \dots, x_n\} \setminus \{x_j\}))$ is an SE-model of $P_n \setminus \{r_j\}$ violating $g$; and $(\emptyset, \{x_1, \dots, x_n\})$ is an SE-model of $P_n \setminus \{r_{n+1}\}$ violating $g$.)*

### Part 2: Projection eliminating fresh atoms in $\mathcal{A} \setminus U_n$

Define a map $\theta$ from rules over $\mathcal{A}$ to rules over $U_n$ (intuitively, setting every atom in $\mathcal{A} \setminus U_n$ to $\bot$):
$$\theta(r) := \begin{cases}
(a \leftarrow a) & \text{if } B^+(r) \setminus U_n \ne \emptyset, \\
\bigl(H(r) \cap U_n \leftarrow B^+(r),\, \mathrm{not}\,(B^-(r) \cap U_n)\bigr) & \text{if } B^+(r) \subseteq U_n.
\end{cases}$$

**Lemma 1.** *For every rule $r$ over $\mathcal{A}$ and every pair $X \subseteq Y \subseteq U_n$, we have $(X, Y) \models r \iff (X, Y) \models \theta(r)$.*

*Proof.* Since $X \subseteq Y \subseteq U_n$, no atom in $\mathcal{A} \setminus U_n$ belongs to $X$ or $Y$.
- If $B^+(r) \setminus U_n \ne \emptyset$, then $B^+(r) \not\subseteq Y$ and $B^+(r) \not\subseteq X$, so $(X, Y) \models r$; likewise $(X, Y) \models (a \leftarrow a)$ always holds.
- If $B^+(r) \subseteq U_n$, then $B^-(r) \cap Y = (B^-(r) \cap U_n) \cap Y$, $H(r) \cap Y = (H(r) \cap U_n) \cap Y$, and $H(r) \cap X = (H(r) \cap U_n) \cap X$. Hence $Y \models r \iff Y \models \theta(r)$ and $X \models r^Y \iff X \models \theta(r)^Y$. $\square$

Denote by $\models_{s, U_n}$ SE-consequence evaluated over SE-models $(X, Y)$ with $X \subseteq Y \subseteq U_n$. Lemma 1 immediately implies:
- If $s_1, \dots, s_t \models_s r$ over $\mathcal{A}$, then $\theta(s_1), \dots, \theta(s_t) \models_{s, U_n} \theta(r)$. (Proof: any $(X, Y)$ over $U_n$ satisfying each $\theta(s_\ell)$ also satisfies each $s_\ell$ by Lemma 1, hence satisfies $r$ by soundness over $\mathcal{A}$, hence satisfies $\theta(r)$ by Lemma 1.)
- Since every rule in $P_n$ uses only atoms in $U_n$, $\theta(r) = r$ for all $r \in P_n$, and $\theta(g) = g$.

### Part 3: Forbidden $a$-fact set and invariant closure

Over the vocabulary $U_n$, define the forbidden set of **$a$-facts**:
$$\mathcal{F}_n := \bigl\{ r \text{ over } U_n : B^+(r) = \emptyset,\; B^-(r) = \emptyset,\; a \in H(r) \bigr\},$$
and define the candidate invariant set:
$$\mathcal{C}_n := \bigl\{ r \text{ over } U_n : P_n \models_{s, U_n} r \bigr\} \setminus \mathcal{F}_n.$$

For each $j \in \{1, \dots, n\}$, let $Y_j := U_n \setminus \{x_j\} = \{a\} \cup (\{x_1, \dots, x_n\} \setminus \{x_j\})$. Notice that $(Y_j, Y_j) \models P_n$ (since $a \in Y_j$ satisfies $r_1, \dots, r_n$, and $x_j \notin Y_j$ satisfies $r_{n+1}$), and $(\{a\}, \{a\}) \models P_n$ (since $a \in \{a\}$ satisfies $r_1, \dots, r_n$, and $x_1 \notin \{a\}$ satisfies $r_{n+1}$ as $n \ge 1$).

**Lemma 2.** *Every rule $s' = (A' \leftarrow B',\, \mathrm{not}\, C') \in \mathcal{C}_n$ satisfies:*
- **(a)** *Not both $B' = \emptyset$ and $C' = \emptyset$.*
- **(b)** *If $A' = \emptyset$ and $C' = \emptyset$, then $\{x_1, \dots, x_n\} \subseteq B'$.*
- **(c)** *If $B' \ne \emptyset$, then $(\emptyset, Y_j) \models s'$ for every $j \in \{1, \dots, n\}$.*

*Proof.*
- **(a)** Suppose $B' = C' = \emptyset$. Because $s' \notin \mathcal{F}_n$, we must have $a \notin A'$. Since $(\{a\}, \{a\}) \models P_n$ and $P_n \models_{s, U_n} s'$, we get $\{a\} \models s'$, forcing $a \in A'$, a contradiction.
- **(b)** Suppose $A' = C' = \emptyset$. For every $j \in \{1, \dots, n\}$, $(Y_j, Y_j) \models P_n$ implies $Y_j \models (\leftarrow B')$, so $B' \not\subseteq Y_j = U_n \setminus \{x_j\}$. Since $B' \subseteq U_n$, this forces $x_j \in B'$. Hence $\{x_1, \dots, x_n\} \subseteq B'$.
- **(c)** Suppose $B' \ne \emptyset$, and fix $j \in \{1, \dots, n\}$. Since $(Y_j, Y_j) \models P_n$ and $P_n \models_{s, U_n} s'$, we have $Y_j \models s'$. Since $B' \ne \emptyset$, we have $B' \not\subseteq \emptyset$, so $\emptyset \models (s')^{Y_j}$. Together with $\emptyset \subseteq Y_j$, this yields $(\emptyset, Y_j) \models s'$. $\square$

Also note: **for every $Y \subseteq U_n$ with $a \in Y$ and every $r \in \mathcal{F}_n$, we have $(\emptyset, Y) \not\models r$.** Indeed, $B^+(r) = B^-(r) = \emptyset$ and $a \in H(r) \cap Y$, so $Y \models r$, whereas $r^Y = r$ fails in $\emptyset$ because $B^+(r) = \emptyset \subseteq \emptyset$ and $H(r) \cap \emptyset = \emptyset$.

**Lemma 3 (Closure of $\mathcal{C}_n$ under all sound $n$-ary steps).** *Let $0 \le t \le n$, let $s_1', \dots, s_t' \in \mathcal{C}_n$, and let $r'$ be a rule over $U_n$ such that $\{s_1', \dots, s_t'\} \models_{s, U_n} r'$. Then $r' \in \mathcal{C}_n$.*

*Proof.* Since every $s_\ell'$ satisfies $P_n \models_{s, U_n} s_\ell'$, every SE-model of $P_n$ over $U_n$ satisfies all $s_\ell'$ and therefore satisfies $r'$, so $P_n \models_{s, U_n} r'$. It remains to show $r' \notin \mathcal{F}_n$.

Suppose for contradiction that $r' \in \mathcal{F}_n$. Write $s_\ell' = (A_\ell \leftarrow B_\ell,\, \mathrm{not}\, C_\ell)$ for $1 \le \ell \le t$. We construct a subset $Y \subseteq U_n$ with $a \in Y$ such that $(\emptyset, Y) \models s_\ell'$ for all $1 \le \ell \le t$; this contradicts $\{s_1', \dots, s_t'\} \models_{s, U_n} r'$ because $(\emptyset, Y) \not\models r'$.

- **Case 1: No $s_\ell'$ satisfies $A_\ell = C_\ell = \emptyset$** (this includes the $0$-ary case $t = 0$).
  Set $Y := U_n$ (clearly $a \in U_n$). For each $\ell \in \{1, \dots, t\}$:
  - If $B_\ell = \emptyset$, then Lemma 2(a) gives $C_\ell \ne \emptyset$. Since $C_\ell \subseteq U_n$, we have $C_\ell \cap U_n \ne \emptyset$, so $U_n \models s_\ell'$ and $\emptyset \models (s_\ell')^{U_n}$ (the rule is eliminated from the reduct). Thus $(\emptyset, U_n) \models s_\ell'$.
  - If $B_\ell \ne \emptyset$, then $B_\ell \not\subseteq \emptyset$, so $\emptyset \models (s_\ell')^{U_n}$. Moreover, because $A_\ell \cup C_\ell \ne \emptyset$ and $A_\ell, C_\ell \subseteq U_n$, either $A_\ell \cap U_n \ne \emptyset$ or $C_\ell \cap U_n \ne \emptyset$, so $U_n \models s_\ell'$. Thus $(\emptyset, U_n) \models s_\ell'$.

- **Case 2: At least one $s_\ell'$ satisfies $A_\ell = C_\ell = \emptyset$.**
  Let $I := \{\ell \in \{1, \dots, t\} : (A_\ell, C_\ell) \ne (\emptyset, \emptyset)\}$. Because at least one index lies outside $I$, we have $|I| \le t - 1 \le n - 1$. Define
  $$I_0 := \{\ell \in I : B_\ell = \emptyset \text{ and } a \notin C_\ell\}.$$
  For each $\ell \in I_0$, Lemma 2(a) gives $C_\ell \ne \emptyset$; since $C_\ell \subseteq U_n$ and $a \notin C_\ell$, we have $C_\ell \subseteq \{x_1, \dots, x_n\}$, so we may select one element $u_\ell \in C_\ell \subseteq \{x_1, \dots, x_n\}$. Because $|I_0| \le |I| \le n - 1 < n$, the set $\{u_\ell : \ell \in I_0\}$ cannot cover all of $\{x_1, \dots, x_n\}$. Choose $j \in \{1, \dots, n\}$ such that $x_j \notin \{u_\ell : \ell \in I_0\}$, and set $Y := Y_j = U_n \setminus \{x_j\}$ (clearly $a \in Y_j$).

  Verify $(\emptyset, Y_j) \models s_\ell'$ for every $\ell \in \{1, \dots, t\}$:
  1. If $A_\ell = C_\ell = \emptyset$: by Lemma 2(b), $x_j \in B_\ell$. Since $x_j \notin Y_j$, we have $B_\ell \not\subseteq Y_j$ and $B_\ell \not\subseteq \emptyset$, so $Y_j \models s_\ell'$ and $\emptyset \models (s_\ell')^{Y_j}$.
  2. If $\ell \in I$ and $B_\ell \ne \emptyset$: Lemma 2(c) directly gives $(\emptyset, Y_j) \models s_\ell'$.
  3. If $\ell \in I$, $B_\ell = \emptyset$, and $a \in C_\ell$: since $a \in C_\ell \cap Y_j$, we have $Y_j \models s_\ell'$ and $\emptyset \models (s_\ell')^{Y_j}$.
  4. If $\ell \in I_0$: since $u_\ell \in C_\ell$ and $u_\ell \ne x_j$, we have $u_\ell \in C_\ell \cap Y_j$, so $Y_j \models s_\ell'$ and $\emptyset \models (s_\ell')^{Y_j}$.

In both cases, $(\emptyset, Y) \models s_\ell'$ for all $1 \le \ell \le t$ while $(\emptyset, Y) \not\models r'$, a contradiction. Therefore $r' \notin \mathcal{F}_n$, so $r' \in \mathcal{C}_n$. $\square$

### Part 4: Conclusion

Let $\mathcal{R}$ be any collection of sound SE-consequence inference rule instances over $\mathcal{A}$ of arity at most $n$, and let $d_1, \dots, d_L$ be any derivation from $P_n$ using $\mathcal{R}$. We show by induction on $k = 1, \dots, L$ that $\theta(d_k) \in \mathcal{C}_n$:
- If $d_k \in P_n$, then $\theta(d_k) = d_k \in P_n$. Every rule in $P_n$ satisfies $P_n \models_{s, U_n} d_k$ and has nonempty body ($B^-(r_i) = \{x_i\}$ for $1 \le i \le n$; $B^+(r_{n+1}) = \{x_1, \dots, x_n\}$), so $d_k \notin \mathcal{F}_n$. Hence $\theta(d_k) \in \mathcal{C}_n$.
- If $d_k$ is derived from premises $d_{i_1}, \dots, d_{i_t}$ ($0 \le t \le n$, each $i_\ell < k$) via a sound instance in $\mathcal{R}$, then by induction $\theta(d_{i_\ell}) \in \mathcal{C}_n$ for all $\ell$, and by Lemma 1, $\{\theta(d_{i_1}), \dots, \theta(d_{i_t})\} \models_{s, U_n} \theta(d_k)$. By Lemma 3, $\theta(d_k) \in \mathcal{C}_n$.

Since $\theta(g) = g \in \mathcal{F}_n$ (so $g \notin \mathcal{C}_n$), we cannot have $d_L = g$. Thus $P_n \not\vdash_{\mathcal{R}} g$. $\square$

---

## Corollaries

1. **Answer to Wong's Example 1 ($n = 2$):** For any set of atoms $\mathcal{A}$ with $|\mathcal{A}| \ge 3$ and any sound binary (at most $2$-premise) calculus $\mathcal{R}$ on disjunctive logic programs over $\mathcal{A}$, $P_2 = \{a \leftarrow \mathrm{not}\, x_1,\; a \leftarrow \mathrm{not}\, x_2,\; \leftarrow x_1, x_2\}$ satisfies $P_2 \models_s (a \leftarrow)$ yet $P_2 \not\vdash_{\mathcal{R}} (a \leftarrow)$.
2. **No bounded arity suffices (infinite $\mathcal{A}$):** No collection of sound inference rules on disjunctive logic programs of bounded maximum arity $n$ can be complete for SE-consequence. In particular, restricting **all** rules of Wong's calculus (including `WGPPE` at $k = 1$ and `S-HYP` for every $k \ge 1$) to at most $k$ total premises defines $\vdash_k$ with a strict hierarchy $\vdash_1 \subsetneq \vdash_2 \subsetneq \vdash_3 \subsetneq \cdots \subsetneq \vdash_s$ (witnessed tightly at every step by $P_k$: $P_k \not\vdash_k (a \leftarrow)$ by Part 4 and $P_k \vdash_{k+1} (a \leftarrow)$ via $(k+1)$-ary `S-HYP`).
3. **Exact closure for $P_2$:** For $n = 2$, exhaustive computation in `verify.py` confirms that the closure of $P_2$ under all sound binary SE-consequence rules over $U_2$ equals $\mathcal{C}_2$ verbatim (i.e., $\mathcal{F}_2$ is the exact set of missing SE-consequences); for $n = 1$, $\mathrm{cl}_1(P_1) \subsetneq \mathcal{C}_1$ (also disjoint from $\mathcal{F}_1$).

## Scope and Non-Claims

- Applies strictly to inference rules operating on propositional **disjunctive logic programs** (rules $H \leftarrow B^+, \mathrm{not}\, B^-$ over $\mathcal{A}$), as in Wong (2008). Does not rule out binary/unary calculi over richer logics allowing negative heads or nested formulas (e.g., here-and-there logic or Bochman–Lifschitz rules).
- Requires no assumption of finiteness, computability, or schematic uniformity on $\mathcal{R}$.
- For a fixed finite atom set $\mathcal{A}$ of size $m \ge 2$, taking $n = m - 1$ proves arity at least $m$ is strictly required; it does not rule out complete calculi of arity $\ge m$ tailored to that fixed finite vocabulary.

## References

- K.-S. Wong (2008). *Sound and Complete Inference Rules for SE-Consequence*. Journal of Artificial Intelligence Research 31:205–216. `doi:10.1613/jair.2472`.
