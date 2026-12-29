# Disproof of the Givan–McAllester Local Conservative Extension Conjecture

**Target:** `givan-mcallester-cs0007020-local-conservative-ext`
**Source:** Robert Givan and David McAllester, *Polynomial-time Computation via Local Inference Relations*, `arXiv:cs/0007020v2 [cs.LO]` (13 Jul 2000, updated 14 Jul 2000), §8 ("OPEN PROBLEMS"), p. 20; published in *ACM Transactions on Computational Logic* 3(4):521–541 (Oct 2002), `doi:10.1145/566385.566387` (preliminary conference version KR 1992).
**Status:** Disproved (complete, unconditional counterexample).

---

## 1. Exact Conjecture Statement

From `cs/0007020v2`, §2 (pp. 6–8) and §8 (p. 20):

- A *rule set* $R$ is a finite set of first-order Horn clauses of the form $\Psi_1 \wedge \dots \wedge \Psi_n \Rightarrow \Phi$ ($n \ge 0$), where $\Phi$ and each $\Psi_i$ are atomic formulas (no built-in equality symbol; no negation).
- For any finite set $\Sigma$ of ground atomic formulas and any ground atomic formula $\Phi$ (over the signature of $R$ augmented by arbitrary ground constant symbols, as in `cs/0007020v2` eqs. (1), (3), (5) and §§5–7), write $\Sigma \vdash_R \Phi$ iff $\Sigma \cup \mathcal{U}(R) \vdash \Phi$ in first-order logic (equivalently, by Lemma 1, iff there is a ground derivation $\Psi_1, \dots, \Psi_L = \Phi$ from $\Sigma$ using instances of clauses in $R$).
- Write $\Sigma \Vdash_R \Phi$ iff there exists a derivation of $\Phi$ from $\Sigma$ using $R$ in which every term appearing in the derivation appears as a subexpression of $\Phi$ or of some formula in $\Sigma$ (Definition 3).
- A rule set $R$ is *local* iff $\Vdash_R$ coincides with $\vdash_R$ (Definition 4).
- A rule set $R'$ (over a signature $\mathcal{L}' \supseteq \mathcal{L}$, possibly introducing fresh predicate, function, and constant symbols, and optionally requiring $R \subseteq R'$) is a *conservative extension* of $R$ iff for every finite set $\Sigma$ of ground atomic formulas and every ground atomic formula $\Phi$ over $\mathcal{L}$ (plus arbitrary fresh constant symbols), $\Sigma \vdash_{R'} \Phi \iff \Sigma \vdash_R \Phi$. (Our proof below requires only the weaker condition that $\Sigma \vdash_{R'} \Phi \iff \Sigma \vdash_R \Phi$ holds for ground inputs with fresh constants disjoint from $\mathcal{L}'$, and hence also covers the strictly stronger standard condition that $\mathcal{U}(R') \vdash \varphi \iff \mathcal{U}(R) \vdash \varphi$ for all first-order $\mathcal{L}$-sentences $\varphi$; it also works whether or not $R \subseteq R'$ is required.)

**Conjecture (`cs/0007020v2`, §8, p. 20):**
> "We conjecture that for every rule set $R$ such that $\vdash_R$ is polynomial-time decidable there exists a local conservative extension of $R$."

*(Note on reading: As in eqs. (1), (3), (5), and §§5–7 of `cs/0007020v2`, the domain of inputs $(\Sigma, \Phi)$ allows arbitrary fresh constant symbols — e.g., lattice elements in eq. (5) where the rule set itself contains no constants. Note also that restricting inputs to a fixed finite signature with no fresh constants changes the question into one about monotone/positive circuits over term-orderings rather than unordered relational inputs; we disprove the conjecture as formulated in `cs/0007020v2`.)*

---

## 2. The Counterexample Rule Set $R$

Let the single-sorted first-order signature $\mathcal{L}$ consist of:
- constants $0, 1$,
- a binary function symbol $+$ (written infix),
- a binary predicate symbol $\mathrm{eq}$ (ordinary predicate symbol, *not* logical equality),
- two ternary predicate symbols $E_0, E_1$,
- a nullary predicate symbol $\mathrm{BAD}$.

Let $R$ be the following finite set of $11$ Horn clauses over $\mathcal{L}$ (representing $\mathbb{F}_2$-vector space axioms with `3-LIN mod 2` input predicates and an inconsistency detector $\mathrm{BAD}$):

1. $\Rightarrow \mathrm{eq}(x, x)$
2. $\mathrm{eq}(x, y) \Rightarrow \mathrm{eq}(y, x)$
3. $\mathrm{eq}(x, y) \wedge \mathrm{eq}(y, z) \Rightarrow \mathrm{eq}(x, z)$
4. $\mathrm{eq}(x, x') \wedge \mathrm{eq}(y, y') \Rightarrow \mathrm{eq}(x + y, x' + y')$
5. $\Rightarrow \mathrm{eq}((x + y) + z, x + (y + z))$
6. $\Rightarrow \mathrm{eq}(x + y, y + x)$
7. $\Rightarrow \mathrm{eq}(x + 0, x)$
8. $\Rightarrow \mathrm{eq}(x + x, 0)$
9. $E_0(x, y, z) \Rightarrow \mathrm{eq}((x + y) + z, 0)$
10. $E_1(x, y, z) \Rightarrow \mathrm{eq}((x + y) + z, 1)$
11. $\mathrm{eq}(0, 1) \Rightarrow \mathrm{BAD}$

(All clauses are implicitly universally quantified over their variables, with $n \ge 0$ antecedents. Notice `cs/0007020v2` explicitly permits $n = 0$ unit clauses, as in eqs. (3), (5), (11), (16), (19).)

---

## 3. Theorem 1: $\vdash_R$ Is Decidable in Polynomial Time

**Theorem 1.** *Given any finite set $\Sigma$ of ground atomic formulas and any ground atomic formula $\Phi$ (over any signature $\mathcal{L}_{\mathrm{ext}} \supseteq \mathcal{L}$), deciding $\Sigma \vdash_R \Phi$ takes time polynomial in the input DAG representation/bit size of $\Sigma \cup \{\Phi\}$ (specifically, when $\mathcal{L}_{\mathrm{ext}}$ has bounded symbol arity — e.g., $\mathcal{L}$ plus fresh constants — and the input is given as a deduplicated DAG under unit-cost symbol operations, $O((M+1)^3)$ time, where $M$ is the sum of $|\Sigma|$ and the number of distinct subterms in $\Sigma \cup \{\Phi\}$).*

*(In particular, it is also polynomial in the tree/string representation size of $(\Sigma, \Phi)$, since DAG size is at most tree size.)*

### 3.1 Semantic Characterization

Let $\mathcal{T}_{\mathrm{ext}}$ be the Herbrand universe (all ground terms) over $\mathcal{L}_{\mathrm{ext}}$. Define the set of *opaque generators*
$$\mathcal{U} := \{u \in \mathcal{T}_{\mathrm{ext}} : \text{the root symbol of } u \text{ is neither } 0 \text{ nor } +\}.$$
Thus $1 \in \mathcal{U}$, every constant $c \neq 0$ lies in $\mathcal{U}$, and every compound term $g(s_1, \dots, s_r)$ with $g \neq +$ lies in $\mathcal{U}$.

Let $\mathbb{V} := \bigoplus_{u \in \mathcal{U}} \mathbb{F}_2 \cdot e_u$ be the $\mathbb{F}_2$-vector space with basis $\{e_u : u \in \mathcal{U}\}$. Define $v : \mathcal{T}_{\mathrm{ext}} \to \mathbb{V}$ recursively by:
$$v(0) = 0, \qquad v(u) = e_u \text{ for } u \in \mathcal{U}, \qquad v(s + t) = v(s) + v(t) \in \mathbb{V}.$$
(Note that addition in $\mathbb{V}$ is mod $2$, so $a + a = 0$ and $a - b = a + b$.)

Given $\Sigma$, let $W_\Sigma \subseteq \mathbb{V}$ be the finite-dimensional $\mathbb{F}_2$-subspace spanned by the set $G_\Sigma$ of vectors:
- $v(s) + v(t)$ for each $\mathrm{eq}(s, t) \in \Sigma$,
- $v(x) + v(y) + v(z)$ for each $E_0(x, y, z) \in \Sigma$,
- $v(x) + v(y) + v(z) + e_1$ for each $E_1(x, y, z) \in \Sigma$.

**Claim 1.1.** *For every finite set $\Sigma$ of ground atomic formulas and every ground atomic formula $\Phi$ over $\mathcal{L}_{\mathrm{ext}}$:*
1. *If $\Phi = \mathrm{eq}(s, t)$, then $\Sigma \vdash_R \Phi \iff v(s) + v(t) \in W_\Sigma$.*
2. *If $\Phi = \mathrm{BAD}$, then $\Sigma \vdash_R \Phi \iff (\mathrm{BAD} \in \Sigma) \text{ or } (e_1 \in W_\Sigma)$.*
3. *If $\Phi$ has any predicate symbol other than $\mathrm{eq}$ and $\mathrm{BAD}$ (including $E_0, E_1$), then $\Sigma \vdash_R \Phi \iff \Phi \in \Sigma$.*

#### Proof of ($\Rightarrow$) (Soundness)
Define a Herbrand interpretation $\mathcal{M}_\Sigma$ with domain $\mathcal{T}_{\mathrm{ext}}$ (each function/constant symbol interpreted syntactically as itself) by:
- $\mathrm{eq}^{\mathcal{M}_\Sigma}(s, t) \iff v(s) + v(t) \in W_\Sigma$,
- $\mathrm{BAD}^{\mathcal{M}_\Sigma} \iff (\mathrm{BAD} \in \Sigma) \text{ or } (e_1 \in W_\Sigma)$,
- for every predicate symbol $P \notin \{\mathrm{eq}, \mathrm{BAD}\}$, $P^{\mathcal{M}_\Sigma}(\vec{t}) \iff P(\vec{t}) \in \Sigma$.

We check that $\mathcal{M}_\Sigma \models \Sigma \cup \mathcal{U}(R)$:
- Every $\Phi \in \Sigma$ holds in $\mathcal{M}_\Sigma$ directly by definition of $G_\Sigma \subseteq W_\Sigma$ (for $\mathrm{eq}$), of $\mathrm{BAD}^{\mathcal{M}_\Sigma}$ (for $\mathrm{BAD}$), and of $P^{\mathcal{M}_\Sigma}$ (for all other predicates).
- Rule 1: $v(x) + v(x) = 0 \in W_\Sigma$.
- Rule 2: $v(x) + v(y) \in W_\Sigma \implies v(y) + v(x) = v(x) + v(y) \in W_\Sigma$.
- Rule 3: $v(x) + v(y) \in W_\Sigma$ and $v(y) + v(z) \in W_\Sigma \implies v(x) + v(z) = (v(x) + v(y)) + (v(y) + v(z)) \in W_\Sigma$.
- Rule 4: $v(x) + v(x') \in W_\Sigma$ and $v(y) + v(y') \in W_\Sigma \implies v(x + y) + v(x' + y') = (v(x) + v(x')) + (v(y) + v(y')) \in W_\Sigma$.
- Rules 5–8: $(v(x)+v(y))+v(z) = v(x)+(v(y)+v(z))$, $v(x)+v(y) = v(y)+v(x)$, $v(x)+0 = v(x)$, and $v(x)+v(x) = 0$ in $\mathbb{V}$, so LHS $+$ RHS $= 0 \in W_\Sigma$.
- Rule 9: $E_0(x, y, z) \in \Sigma \implies v((x+y)+z) + v(0) = v(x)+v(y)+v(z) \in G_\Sigma \subseteq W_\Sigma$.
- Rule 10: $E_1(x, y, z) \in \Sigma \implies v((x+y)+z) + v(1) = v(x)+v(y)+v(z)+e_1 \in G_\Sigma \subseteq W_\Sigma$.
- Rule 11: $v(0) + v(1) = e_1 \in W_\Sigma \implies \mathrm{BAD}^{\mathcal{M}_\Sigma}$ holds.

Hence $\Sigma \vdash_R \Phi$ implies $\mathcal{M}_\Sigma \models \Phi$, yielding all three ($\Rightarrow$) implications.

#### Proof of ($\Leftarrow$) (Completeness)
Fix a strict total order $<$ on $\mathcal{U}$. For any finite subset $F \subseteq \mathcal{U}$, define its canonical ground term $\mathrm{norm}(F)$ recursively:
$$\mathrm{norm}(\emptyset) := 0, \qquad \mathrm{norm}(\{u_1 < u_2 < \dots < u_r\}) := u_1 + (u_2 + (\dots + (u_r + 0)\dots)) \quad (r \ge 1).$$
Thus for every nonempty finite $F \subseteq \mathcal{U}$ with minimum element $u_1 = \min(F)$ and $F_1 := F \setminus \{u_1\}$, we have $\mathrm{norm}(F) = u_1 + \mathrm{norm}(F_1)$ syntactically (including when $|F| = 1$, where $F_1 = \emptyset$ and $\mathrm{norm}(\{u_1\}) = u_1 + 0$). For any vector $w = \sum_{u \in F} e_u \in \mathbb{V}$, write $\mathrm{supp}(w) := F$ and $\mathrm{term}(w) := \mathrm{norm}(F)$. Denote symmetric difference by $F \triangle F'$.

First, from Rules 1–8 alone (using no premises), the following are derivable for all ground terms $s, t, u$:
- (L1) $\emptyset \vdash_R \mathrm{eq}(0 + t, t)$: Rule 6 gives $\mathrm{eq}(0 + t, t + 0)$, Rule 7 gives $\mathrm{eq}(t + 0, t)$, Rule 3 combines them.
- (L2) $\emptyset \vdash_R \mathrm{eq}(s + (t + u), t + (s + u))$: by Rule 5 and Rule 2, $\mathrm{eq}(s+(t+u), (s+t)+u)$; by Rules 6, 1, 4, $\mathrm{eq}((s+t)+u, (t+s)+u)$; by Rule 5, $\mathrm{eq}((t+s)+u, t+(s+u))$; Rule 3 chains these.
- (L3) $\emptyset \vdash_R \mathrm{eq}(s + (s + t), t)$: by Rules 5 and 2, $\mathrm{eq}(s+(s+t), (s+s)+t)$; by Rules 8, 1, 4, $\mathrm{eq}((s+s)+t, 0+t)$; by (L1), $\mathrm{eq}(0+t, t)$; Rule 3 chains these.
- (L4) For every $u \in \mathcal{U}$ and finite $F \subseteq \mathcal{U}$, $\emptyset \vdash_R \mathrm{eq}(u + \mathrm{norm}(F), \mathrm{norm}(F \triangle \{u\}))$: by induction on $|F|$. If $F = \emptyset$, then $u + \mathrm{norm}(\emptyset) = u + 0 = \mathrm{norm}(\{u\})$ syntactically, so use Rule 1. If $F \neq \emptyset$, write $u_1 = \min(F)$ and $F_1 = F \setminus \{u_1\}$, so $\mathrm{norm}(F) = u_1 + \mathrm{norm}(F_1)$:
  - if $u < u_1$, then $u + \mathrm{norm}(F) = \mathrm{norm}(F \triangle \{u\})$ syntactically, so use Rule 1;
  - if $u = u_1$, then (L3) gives $\mathrm{eq}(u_1 + (u_1 + \mathrm{norm}(F_1)), \mathrm{norm}(F_1)) = \mathrm{eq}(u + \mathrm{norm}(F), \mathrm{norm}(F \triangle \{u\}))$;
  - if $u > u_1$, then (L2) gives $\mathrm{eq}(u + (u_1 + \mathrm{norm}(F_1)), u_1 + (u + \mathrm{norm}(F_1)))$, the IH and Rules 1, 4 give $\mathrm{eq}(u_1 + (u + \mathrm{norm}(F_1)), u_1 + \mathrm{norm}(F_1 \triangle \{u\}))$, and since $u_1$ is strictly smaller than every element of $F_1 \triangle \{u\}$, the RHS is syntactically $\mathrm{norm}(F \triangle \{u\})$; Rule 3 combines them.
- (L5) For all finite $F, F' \subseteq \mathcal{U}$, $\emptyset \vdash_R \mathrm{eq}(\mathrm{norm}(F) + \mathrm{norm}(F'), \mathrm{norm}(F \triangle F'))$: by induction on $|F|$. If $F = \emptyset$, use (L1). If $F \neq \emptyset$, write $u_1 = \min(F)$ and $F_1 = F \setminus \{u_1\}$, so $\mathrm{norm}(F) = u_1 + \mathrm{norm}(F_1)$; then Rule 5 gives $\mathrm{eq}((u_1 + \mathrm{norm}(F_1)) + \mathrm{norm}(F'), u_1 + (\mathrm{norm}(F_1) + \mathrm{norm}(F')))$, the IH with Rules 1, 4 replaces the inner sum by $\mathrm{norm}(F_1 \triangle F')$, and (L4) yields $\mathrm{norm}((F_1 \triangle F') \triangle \{u_1\}) = \mathrm{norm}(F \triangle F')$; Rule 3 chains these.
- (L6) For every ground term $t$, $\emptyset \vdash_R \mathrm{eq}(t, \mathrm{term}(v(t)))$: by structural induction on $t$. For $t = 0$, $\mathrm{term}(v(0)) = 0$ (Rule 1). For $t = u \in \mathcal{U}$, $\mathrm{term}(v(u)) = u + 0$, and Rule 7 with Rule 2 gives $\mathrm{eq}(u, u + 0)$. For $t = t_1 + t_2$, apply the IH to $t_1, t_2$, combine via Rule 4, apply (L5) (noting $\mathrm{supp}(v(t_1) + v(t_2)) = \mathrm{supp}(v(t_1)) \triangle \mathrm{supp}(v(t_2))$), and chain via Rule 3.

Next, for every generator $g \in G_\Sigma$, we have $\Sigma \vdash_R \mathrm{eq}(\mathrm{term}(g), 0)$:
- If $g = v(s) + v(t)$ from $\mathrm{eq}(s, t) \in \Sigma$: Rule 4 with $\mathrm{eq}(t, t)$ (Rule 1) gives $\mathrm{eq}(s + t, t + t)$, Rules 8, 3 give $\mathrm{eq}(s + t, 0)$, and (L6) with Rules 2, 3 gives $\mathrm{eq}(\mathrm{term}(g), 0)$.
- If $g = v(x) + v(y) + v(z)$ from $E_0(x, y, z) \in \Sigma$: Rule 9 gives $\mathrm{eq}((x+y)+z, 0)$, and (L6) with Rules 2, 3 gives $\mathrm{eq}(\mathrm{term}(g), 0)$.
- If $g = v(x) + v(y) + v(z) + e_1$ from $E_1(x, y, z) \in \Sigma$: Rule 10 gives $\mathrm{eq}((x+y)+z, 1)$, Rule 4 with $\mathrm{eq}(1, 1)$ gives $\mathrm{eq}(((x+y)+z)+1, 1+1)$, Rules 8, 3 give $\mathrm{eq}(((x+y)+z)+1, 0)$, and (L6) with Rules 2, 3 gives $\mathrm{eq}(\mathrm{term}(g), 0)$.

Now, by induction on $p \ge 0$, if $w = g_1 + \dots + g_p \in W_\Sigma$ (with $g_j \in G_\Sigma$), then $\Sigma \vdash_R \mathrm{eq}(\mathrm{term}(w), 0)$:
- For $p = 0$, $w = 0$, $\mathrm{term}(0) = 0$, so Rule 1 gives $\mathrm{eq}(0, 0)$.
- For $p \ge 1$, let $w' = g_1 + \dots + g_{p-1}$. From $\mathrm{eq}(\mathrm{term}(w'), 0)$ and $\mathrm{eq}(\mathrm{term}(g_p), 0)$, Rule 4 gives $\mathrm{eq}(\mathrm{term}(w') + \mathrm{term}(g_p), 0 + 0)$, Rule 7 and Rule 3 give $\mathrm{eq}(\mathrm{term}(w') + \mathrm{term}(g_p), 0)$, and (L5) with Rules 2, 3 gives $\mathrm{eq}(\mathrm{term}(w' + g_p), 0) = \mathrm{eq}(\mathrm{term}(w), 0)$.

Finally:
1. If $v(s) + v(t) \in W_\Sigma$, then $\Sigma \vdash_R \mathrm{eq}(\mathrm{term}(v(s+t)), 0)$, so by (L6) and Rule 3, $\Sigma \vdash_R \mathrm{eq}(s + t, 0)$. Rule 4 with $\mathrm{eq}(t, t)$ gives $\mathrm{eq}((s + t) + t, 0 + t)$. By Rule 5, Rule 8, Rule 4, and Rule 7 (with Rules 2, 3), $\emptyset \vdash_R \mathrm{eq}((s + t) + t, s)$, and by (L1), $\emptyset \vdash_R \mathrm{eq}(0 + t, t)$. Chaining with Rules 2, 3 gives $\Sigma \vdash_R \mathrm{eq}(s, t)$.
2. If $\mathrm{BAD} \in \Sigma$, then $\Sigma \vdash_R \mathrm{BAD}$ trivially. If $e_1 \in W_\Sigma$, then since $v(0) + v(1) = e_1 \in W_\Sigma$, part (1) gives $\Sigma \vdash_R \mathrm{eq}(0, 1)$, and Rule 11 yields $\Sigma \vdash_R \mathrm{BAD}$.
3. If $\Phi \in \Sigma$, then $\Sigma \vdash_R \Phi$ trivially. $\square$

### 3.2 Polynomial-Time Algorithm

Given $(\Sigma, \Phi)$ with $N_{\mathrm{atoms}} = |\Sigma|$ and $N_{\mathrm{terms}}$ distinct subterms in $\Sigma \cup \{\Phi\}$, let $M := N_{\mathrm{atoms}} + N_{\mathrm{terms}}$ (note $M \ge 0$, with $M = 0$ when $\Sigma = \emptyset$ and $\Phi = \mathrm{BAD}$). Every step below runs in time polynomial in the full input DAG representation/bit size of $\Sigma \cup \{\Phi\}$; the parenthetical bounds hold when $\mathcal{L}_{\mathrm{ext}}$ has bounded symbol arity on a deduplicated DAG under unit-cost symbol operations:
1. Deduplicate and identify the distinct subterms in the DAG of $\Sigma \cup \{\Phi\}$ in time polynomial in the input DAG/bit size via bottom-up comparison of `(symbol, child_node_ids)` ($O((M+1)^2)$ on a deduplicated bounded-arity DAG).
2. If $\Phi$ has predicate $\notin \{\mathrm{eq}, \mathrm{BAD}\}$, test whether $\Phi \in \Sigma$ in time polynomial in the input DAG/bit size ($O(M+1)$ under bounded arity). If $\Phi = \mathrm{BAD}$ and $\mathrm{BAD} \in \Sigma$, accept immediately.
3. Let $B$ be the set of distinct subterms in $\Sigma \cup \{\Phi\}$ whose root symbol is neither $0$ nor $+$, union $\{1\}$. Then $d := |B| \le N_{\mathrm{terms}} + 1 \le M + 1$.
4. In topological order over the DAG of subterms, compute $v(u) \in \mathbb{F}_2^B$ for every subterm $u$ ($v(0) = \vec{0}$, $v(u) = e_u$ for $u \in B$, $v(u_1 + u_2) = v(u_1) \oplus v(u_2)$). This takes $O(N_{\mathrm{terms}} \cdot d + 1) = O((M+1)^2)$ bit operations.
5. Construct the generator matrix over $\mathbb{F}_2$ with rows corresponding to $G_\Sigma$ (at most $N_{\mathrm{atoms}} \le M$ rows, $d \le M + 1$ columns) in $O((M+1)^2)$ bit operations, and let the target vector be $v(s) \oplus v(t)$ (if $\Phi = \mathrm{eq}(s, t)$) or $e_1$ (if $\Phi = \mathrm{BAD}$).
6. Test whether the target vector lies in the row span $W_\Sigma$ by Gaussian elimination over $\mathbb{F}_2$ in $O(M \cdot d \cdot \min(M, d) + 1) = O((M+1)^3)$ bit operations.

By Claim 1.1, this algorithm decides $\Sigma \vdash_R \Phi$ exactly in time polynomial in the input DAG representation/bit size (and $O((M+1)^3)$ under the bounded-arity, deduplicated-DAG, unit-cost conditions above). $\square$

---

## 4. Theorem 2: $R$ Has No Local Conservative Extension

**Theorem 2.** *There exists no finite local rule set $R'$ (over any signature $\mathcal{L}' \supseteq \mathcal{L}$, with arbitrary fresh predicate, function, and constant symbols) that is a conservative extension of $R$.*

### 4.1 A 3-Regular Connected Graph Family $G_n$

For any integer $K \ge 3$, set $n := 2K + 4$ (so $n \ge 10$ and $n - K = K + 4 > n/2$). Define a graph $G_n = (V, E)$ as follows:
- $V := \{(u, j) : 0 \le u \le n - 1,\; 0 \le j \le n - 2\}$, so $|V| = n(n - 1)$.
- For each $u \in \{0, \dots, n - 1\}$, put a *cycle* $C_u$ of length $n - 1$ on $V_u := \{(u, j) : 0 \le j \le n - 2\}$ with edges $\{(u, j), (u, (j+1) \bmod (n-1))\}$ for $0 \le j \le n - 2$.
- For each pair $0 \le u < w \le n - 1$, put one *inter-cycle edge* connecting $(u, w - 1)$ to $(w, u)$.

**Lemma 2.1 (Structural properties of $G_n$).**
1. $G_n$ is a simple, connected, $3$-regular graph with $|V| = n(n - 1)$ vertices and $|E| = \frac{3}{2} n(n - 1)$ edges.
2. For every subset $S \subseteq E$ with $|S| \le K$, the graph $G_n - S := (V, E \setminus S)$ has a *unique* connected component $C(S)$ with $|C(S)| > |V|/2$. Moreover, $|C(S)| \ge 2$ (in fact $|C(S)| \ge (K+4)(n-1)$), and if $S \subseteq T \subseteq E$ with $|T| \le K$, then $C(T) \subseteq C(S)$.

*Proof.*
(1) Each cycle $C_u$ has length $n - 1 \ge 9 \ge 3$, so it is simple and $2$-regular. For fixed $u$, as $w$ ranges over $\{0, \dots, n-1\} \setminus \{u\}$, the index on $C_u$ of the inter-cycle edge to $C_w$ is $w$ for $w < u$ (covering $\{0, \dots, u-1\}$) and $w - 1$ for $w > u$ (covering $\{u, \dots, n-2\}$). Hence every vertex $(u, j) \in V$ is incident to exactly one inter-cycle edge and two cycle edges, giving degree $3$ everywhere. No self-loops or parallel edges arise because $C_u$ is simple and each unordered pair $\{u, w\}$ receives exactly one inter-cycle edge. Connectedness follows from the proof of (2) with $S = \emptyset$, since all $n$ cycles $C_u$ are clean and connected and are linked pairwise as $K_n$.

(2) Call a cluster $u \in \{0, \dots, n-1\}$ *clean* if no edge of $S$ lies in $C_u$. Since the $n$ cycles $C_0, \dots, C_{n-1}$ are pairwise edge-disjoint and $|S| \le K$, at least $r := n - K = K + 4$ clusters are clean. Form an auxiliary graph $H$ on any $r$ clean clusters where $\{u, w\} \in E(H)$ iff the unique inter-cycle edge between $C_u$ and $C_w$ does not lie in $S$. Then $H$ is obtained from the complete graph $K_r$ by deleting at most $|S| \le K$ edges. If $H$ were disconnected, its vertex set would partition into nonempty sets $A \sqcup B$ with no edge of $H$ between them; the number of edges of $K_r$ between $A$ and $B$ is $|A| \cdot |B| \ge 1 \cdot (r - 1) = K + 3 > K \ge |S|$, a contradiction. Thus $H$ is connected, and since each clean cycle $C_u$ is connected in $G_n - S$, all vertices of all $r$ clean clusters lie in a single connected component $C(S)$ of $G_n - S$. Its size satisfies
$$|C(S)| \ge r(n - 1) = (K + 4)(n - 1) > (K + 2)(n - 1) = \frac{n(n - 1)}{2} = \frac{|V|}{2}.$$
Uniqueness holds because two distinct connected components are disjoint and cannot both contain more than $|V|/2$ vertices. Finally, if $S \subseteq T$ with $|T| \le K$, then $C(T)$ is connected in $G_n - S$, so $C(T)$ lies inside some connected component $D$ of $G_n - S$; since $|D| \ge |C(T)| > |V|/2$, uniqueness forces $D = C(S)$, so $C(T) \subseteq C(S)$. $\square$

### 4.2 The Defect-Sliding Invariant (Existential $K$-Pebble Game)

Fix the distinguished vertex $v_0 := (0, 0) \in V$. For each vertex $v \in V$, fix an ordering $(e_1(v), e_2(v), e_3(v))$ of its three distinct incident edges in $G_n$.

For a subset $S \subseteq E$ with $|S| \le K$ and a function $\alpha : S \to \{0, 1\}$, call the pair $(S, \alpha)$ **good** if there exist a vertex $v^* \in C(S) \setminus \{v_0\}$ and a total assignment $\beta : E \to \{0, 1\}$ such that:
- $\beta|_S = \alpha$;
- for every vertex $v \in V$, $\sum_{e \ni v} \beta(e) \equiv 1 \pmod 2$ if $v \in \{v_0, v^*\}$, and $\sum_{e \ni v} \beta(e) \equiv 0 \pmod 2$ otherwise.

**Lemma 2.2 (Four properties of good pairs).**
- **(P1) Start:** $(\emptyset, \emptyset)$ is good.
- **(P2) Restriction:** If $(T, \alpha')$ is good and $S \subseteq T$, then $(S, \alpha'|_S)$ is good.
- **(P3) Extension:** If $(S, \alpha)$ is good and $S \subseteq T \subseteq E$ with $|T| \le K$, then there exists $\alpha' : T \to \{0, 1\}$ with $\alpha'|_S = \alpha$ such that $(T, \alpha')$ is good.
- **(P4) Local constraint satisfaction:** If $(S, \alpha)$ is good and $v \in V$ has $\{e_1(v), e_2(v), e_3(v)\} \subseteq S$, then
$$\alpha(e_1(v)) + \alpha(e_2(v)) + \alpha(e_3(v)) \equiv \begin{cases} 1 \pmod 2 & \text{if } v = v_0, \\ 0 \pmod 2 & \text{if } v \neq v_0. \end{cases}$$

*Proof.*
**(P1):** Since $G_n$ is connected and $|V| \ge 2$, choose any $v^* \in V \setminus \{v_0\} = C(\emptyset) \setminus \{v_0\}$ and a simple path $P$ from $v_0$ to $v^*$ in $G_n$. Setting $\beta(e) = 1$ iff $e \in E(P)$ gives odd degree in $P$ at exactly $\{v_0, v^*\}$ and even degree ($0$ or $2$) at every other vertex.

**(P2):** Let $(v^*, \beta)$ witness $(T, \alpha')$. By Lemma 2.1(2), $C(T) \subseteq C(S)$, so $v^* \in C(S) \setminus \{v_0\}$ and $\beta|_S = \alpha'|_S$; thus $(v^*, \beta)$ witnesses $(S, \alpha'|_S)$.

**(P3):** By induction on $|T \setminus S|$, it suffices to treat $T = S \cup \{e\}$ for a single edge $e \in E \setminus S$ with $|T| \le K$. Let $(v^*, \beta)$ witness $(S, \alpha)$. If $v^* \in C(T)$, then $(v^*, \beta)$ immediately witnesses $(T, \beta|_T)$. Otherwise $v^* \in C(S) \setminus C(T)$. Since $|C(T)| \ge 2$ (Lemma 2.1(2)), pick any vertex $v^{*'} \in C(T) \setminus \{v_0\}$. Because both $v^*$ and $v^{*'}$ lie in the connected component $C(S)$ of $G_n - S$, there exists a simple path $P$ from $v^*$ to $v^{*'}$ using only edges in $E \setminus S$. Define $\beta' : E \to \{0, 1\}$ by flipping $\beta$ on $E(P)$: $\beta'(f) := 1 - \beta(f)$ for $f \in E(P)$, and $\beta'(f) := \beta(f)$ for $f \notin E(P)$. Then:
- Since $E(P) \cap S = \emptyset$, $\beta'|_S = \beta|_S = \alpha$.
- Flipping along $P$ flips the mod-$2$ incident sum at precisely the two distinct endpoints $v^*$ and $v^{*'}$ (note $v^* \neq v^{*'}$ since $v^* \notin C(T)$ while $v^{*'} \in C(T)$, and $v_0 \notin \{v^*, v^{*'}\}$ since both lie in $C(S) \setminus \{v_0\}$). Thus the mod-$2$ sum becomes $0$ at $v^*$, becomes $1$ at $v^{*'}$, remains $1$ at $v_0$, and remains unchanged at all other vertices.
- Hence $(v^{*'}, \beta')$ witnesses $(T, \beta'|_T)$.

**(P4):** Let $(v^*, \beta)$ witness $(S, \alpha)$. Since all three edges incident to $v$ lie in $S$, vertex $v$ is isolated in $G_n - S$. Because $C(S)$ is connected and $|C(S)| \ge 2$, we have $v \notin C(S)$, so $v \neq v^*$. Thus $\sum_{j=1}^3 \alpha(e_j(v)) = \sum_{j=1}^3 \beta(e_j(v))$ is congruent mod $2$ to $1$ if $v = v_0$ and to $0$ if $v \neq v_0$. $\square$

### 4.3 Proof of Theorem 2

Suppose for contradiction that there exists a finite local rule set $R'$ over some signature $\mathcal{L}' \supseteq \mathcal{L}$ that is a conservative extension of $R$.

Let $k$ be the maximum number of distinct variables appearing in any single clause of $R'$ (with $k := 0$ if $R' = \emptyset$), and set $K := \max(k, 3)$ and $n := 2K + 4$. Let $G_n = (V, E)$ be the graph of §4.1. Identify the edges $E$ with $|E|$ distinct fresh constant symbols not appearing in $\mathcal{L}'$ (in particular, disjoint from $\{0, 1\}$ and from all constants in $R'$).

Define two finite sets of ground atomic formulas over $\mathcal{L} \cup E$:
- $\Sigma_0 := \{\mathrm{eq}(0, 0),\, \mathrm{eq}(1, 1),\, \mathrm{eq}(0 + 0, 0)\}$,
- $\Sigma_G := \Sigma_0 \cup \{E_1(e_1(v_0), e_2(v_0), e_3(v_0))\} \cup \{E_0(e_1(v), e_2(v), e_3(v)) : v \in V \setminus \{v_0\}\}$,
- $\Sigma_{\mathcal{B}} := \Sigma_0 \cup \{E_0(a, b, c) : a, b, c \in \{0, 1\},\; a + b + c \equiv 0 \pmod 2\} \cup \{E_1(a, b, c) : a, b, c \in \{0, 1\},\; a + b + c \equiv 1 \pmod 2\}$.

*(Note: $\Sigma_0$ ensures that every constant, function, and predicate symbol of $\mathcal{L}$ appears in $\Sigma_G \cup \{\mathrm{BAD}\}$ and $\Sigma_{\mathcal{B}} \cup \{\mathrm{BAD}\}$.)*

**Step 1: $\Sigma_G \vdash_R \mathrm{BAD}$.**
In the vector space $\mathbb{V} = \bigoplus_{u \in \mathcal{U}} \mathbb{F}_2 e_u$ of §3.1, the sum of all $|V|$ vectors in $G_{\Sigma_G}$ corresponding to $E_0, E_1$ is
$$\sum_{v \in V} (e_{e_1(v)} + e_{e_2(v)} + e_{e_3(v)}) + e_1 = 2 \sum_{e \in E} e_e + e_1 = e_1 \in W_{\Sigma_G},$$
since each edge $e \in E$ is incident to exactly two vertices of $G_n$. By Claim 1.1(2), $\Sigma_G \vdash_R \mathrm{BAD}$.

**Step 2: $\Sigma_{\mathcal{B}} \not\vdash_R \mathrm{BAD}$.**
In $G_{\Sigma_{\mathcal{B}}}$:
- $v(0) + v(0) = 0$, $v(1) + v(1) = e_1 + e_1 = 0$, $v(0+0) + v(0) = 0$;
- for $(a, b, c) \in \{0, 1\}^3$ with $a + b + c \equiv 0 \pmod 2$, $v(a) + v(b) + v(c) = 0 \cdot e_1 = 0$;
- for $(a, b, c) \in \{0, 1\}^3$ with $a + b + c \equiv 1 \pmod 2$, $v(a) + v(b) + v(c) + e_1 = e_1 + e_1 = 0$.
Thus $W_{\Sigma_{\mathcal{B}}} = \{0\}$, so $e_1 \notin W_{\Sigma_{\mathcal{B}}}$. Since also $\mathrm{BAD} \notin \Sigma_{\mathcal{B}}$, Claim 1.1(2) gives $\Sigma_{\mathcal{B}} \not\vdash_R \mathrm{BAD}$.

**Step 3: $\Sigma_G \Vdash_{R'} \mathrm{BAD}$.**
Since $R'$ is a conservative extension of $R$ over $\mathcal{L}$ and $E \cap \mathcal{L}' = \emptyset$:
- $\Sigma_G \vdash_R \mathrm{BAD} \implies \mathcal{U}(R) \vdash \forall \vec{e}\,(\bigwedge \Sigma_G(\vec{e}) \Rightarrow \mathrm{BAD}) \implies \mathcal{U}(R') \vdash \forall \vec{e}\,(\bigwedge \Sigma_G(\vec{e}) \Rightarrow \mathrm{BAD}) \implies \Sigma_G \vdash_{R'} \mathrm{BAD}$ (where $\vec{e}$ stands as shorthand for distinct fresh variables generalizing the constants in $E$, and the last step substitutes those constants back; if $R \subseteq R'$, $\Sigma_G \vdash_{R'} \mathrm{BAD}$ is immediate).
- Since $R'$ is local, $\Sigma_G \Vdash_{R'} \mathrm{BAD}$.

**Step 4: Transporting the local derivation to $\Sigma_{\mathcal{B}}$.**
Let $\Psi_1, \dots, \Psi_L = \mathrm{BAD}$ be a derivation of $\mathrm{BAD}$ from $\Sigma_G$ using $R'$ in which every term appearing in any $\Psi_t$ belongs to the set of subexpressions of $\Sigma_G \cup \{\mathrm{BAD}\}$, namely
$$Y := \{0,\, 1,\, 0 + 0\} \cup E.$$
For any ground atom $\Psi$ over $Y$, let $\mathrm{edges}(\Psi) \subseteq E$ be the set of edge constants occurring in $\Psi$. For any partial map $\alpha : S \to \{0, 1\}$ with $\mathrm{edges}(\Psi) \subseteq S \subseteq E$, let $\widehat{\alpha} : Y_S \to \{0, 1, 0+0\}$ (where $Y_S := \{0, 1, 0+0\} \cup S$) be the extension fixing $0 \mapsto 0$, $1 \mapsto 1$, $0+0 \mapsto 0+0$, and sending $e \mapsto \alpha(e)$ for $e \in S$, and write $\widehat{\alpha}(\Psi)$ for the result of applying the homomorphism $\widehat{\alpha}$ recursively to the terms in $\Psi$ (i.e., replacing each edge constant $e \in S$ by $\alpha(e)$ while fixing $0$, $1$, and $0 + 0$).

**Claim 2.3.** *For every $t \in \{1, \dots, L\}$, we have $|\mathrm{edges}(\Psi_t)| \le K$, and for every good pair $(S, \alpha)$ with $\mathrm{edges}(\Psi_t) \subseteq S$ (and $|S| \le K$), we have $\Sigma_{\mathcal{B}} \vdash_{R'} \widehat{\alpha}(\Psi_t)$.*

*Proof of Claim 2.3 (by strong induction on $t$).*
Fix $t \in \{1, \dots, L\}$. (If Definition 2 permits $\Psi_t \in \Sigma_G$ directly without a clause, then $|\mathrm{edges}(\Psi_t)| \le 3 \le K$, and $\widehat{\alpha}(\Psi_t) \in \Sigma_{\mathcal{B}}$ by definition of $\Sigma_0$ and Lemma 2.2(P4).) Otherwise, there exist a Horn clause $c = (\Theta_1 \wedge \dots \wedge \Theta_s \Rightarrow \Psi') \in R'$ and a ground substitution $\sigma$ mapping the set $V_c$ of variables of $c$ into $Y$ (since every $x \in V_c$ occurs in some $\Theta_j$ or $\Psi'$, every term of $\sigma(\Theta_j)$ and $\sigma(\Psi')$ lies in $Y$, and $Y$ is closed under subterms) such that $\sigma(\Psi') = \Psi_t$, every term in $\sigma(\Theta_j)$ lies in $Y$ (since every formula in the derivation uses only terms from $Y$), and for each $j \in \{1, \dots, s\}$, either $\sigma(\Theta_j) \in \Sigma_G$ or $\sigma(\Theta_j) = \Psi_{t_j}$ for some $t_j < t$.

Let $T := \{\sigma(x) : x \in V_c\} \cap E \subseteq E$. Since $|V_c| \le k \le K$, we have $|T| \le K$. Because $E$ is disjoint from $\mathcal{L}'$, no edge constant appears syntactically in $c$, so for every atom $A$ in $c$ we have $\mathrm{edges}(\sigma(A)) \subseteq T$. In particular, $|\mathrm{edges}(\Psi_t)| \le |T| \le K$.

Now let $(S, \alpha)$ be any good pair with $\mathrm{edges}(\Psi_t) \subseteq S$. Set $S_0 := \mathrm{edges}(\Psi_t) \subseteq S \cap T$. By Lemma 2.2(P2), $(S_0, \alpha|_{S_0})$ is good; by Lemma 2.2(P3), there exists $\alpha' : T \to \{0, 1\}$ extending $\alpha|_{S_0}$ such that $(T, \alpha')$ is good. Since $\alpha'$ agrees with $\alpha$ on $S_0 = \mathrm{edges}(\Psi_t)$, we have $\widehat{\alpha'}(\Psi_t) = \widehat{\alpha}(\Psi_t)$.

Define the ground substitution $\tau$ on $V_c$ by $\tau(x) := \widehat{\alpha'}(\sigma(x)) \in \{0, 1, 0+0\}$ (well-defined because $\sigma(x) \in Y_T$). We verify by structural induction that $\tau(u) = \widehat{\alpha'}(\sigma(u))$ for every term $u$ occurring in $c$:
- If $u = x \in V_c$: $\tau(x) = \widehat{\alpha'}(\sigma(x))$ by definition.
- If $u = d$ is a constant symbol in $\mathcal{L}'$: since $\sigma(d) = d \in Y$ and $d \notin E$, we have $d \in \{0, 1\}$, so $\tau(d) = d = \widehat{\alpha'}(d) = \widehat{\alpha'}(\sigma(d))$.
- If $u = f(u_1, \dots, u_r)$ with $r \ge 1$: since $\sigma(u) = f(\sigma(u_1), \dots, \sigma(u_r)) \in Y$ and the *only* non-constant term in $Y$ is $0 + 0$, we must have $f = +$, $r = 2$, and $\sigma(u_1) = \sigma(u_2) = 0$. By the structural IH, $\tau(u_1) = \widehat{\alpha'}(0) = 0$ and $\tau(u_2) = \widehat{\alpha'}(0) = 0$, so $\tau(u) = 0 + 0 = \widehat{\alpha'}(0 + 0) = \widehat{\alpha'}(\sigma(u))$.

Consequently, $\tau(A) = \widehat{\alpha'}(\sigma(A))$ for every atom $A$ in $c$. In particular:
- $\tau(\Psi') = \widehat{\alpha'}(\Psi_t) = \widehat{\alpha}(\Psi_t)$.
- For each $j \in \{1, \dots, s\}$:
  - If $\sigma(\Theta_j) \in \Sigma_0$, then $\tau(\Theta_j) = \widehat{\alpha'}(\sigma(\Theta_j)) = \sigma(\Theta_j) \in \Sigma_0 \subseteq \Sigma_{\mathcal{B}}$, so $\Sigma_{\mathcal{B}} \vdash_{R'} \tau(\Theta_j)$.
  - If $\sigma(\Theta_j) = E_i(e_1(v), e_2(v), e_3(v)) \in \Sigma_G$, then $\{e_1(v), e_2(v), e_3(v)\} = \mathrm{edges}(\sigma(\Theta_j)) \subseteq T$, so by Lemma 2.2(P4) applied to $(T, \alpha')$, $\tau(\Theta_j) = E_i(\alpha'(e_1(v)), \alpha'(e_2(v)), \alpha'(e_3(v))) \in \Sigma_{\mathcal{B}}$, hence $\Sigma_{\mathcal{B}} \vdash_{R'} \tau(\Theta_j)$.
  - Otherwise $\sigma(\Theta_j) = \Psi_{t_j}$ for some $t_j < t$. Since $\mathrm{edges}(\Psi_{t_j}) \subseteq T$ and $(T, \alpha')$ is good, the induction hypothesis yields $\Sigma_{\mathcal{B}} \vdash_{R'} \widehat{\alpha'}(\Psi_{t_j}) = \tau(\Theta_j)$.

Applying the ground instance $\tau(\Theta_1) \wedge \dots \wedge \tau(\Theta_s) \Rightarrow \tau(\Psi')$ of $c \in R'$ gives $\Sigma_{\mathcal{B}} \vdash_{R'} \widehat{\alpha}(\Psi_t)$. $\square$

**Step 5: Contradiction.**
Applying Claim 2.3 to $t = L$ (where $\Psi_L = \mathrm{BAD}$ and $\mathrm{edges}(\mathrm{BAD}) = \emptyset$) and the good pair $(\emptyset, \emptyset)$ (Lemma 2.2(P1)) yields $\Sigma_{\mathcal{B}} \vdash_{R'} \mathrm{BAD}$. Since $R'$ is a conservative extension of $R$ over $\mathcal{L}$, this implies $\Sigma_{\mathcal{B}} \vdash_R \mathrm{BAD}$, contradicting Step 2. $\square$

---

## 5. Verification

`verify.py` (strict zero-float, zero-bitwise, pure-integer AST-audited, `imports == {'ast', 'sys'}`, only `+`, `-`, `*` in `ast.BinOp`, and no `ast.Invert` in `ast.UnaryOp`) independently verifies:
1. Rules 1–8 of $R$ hold on the quotient $\mathbb{F}_2^3 / \mathrm{span}\{(1, 0, 1)\}$ (exhaustive over all $8$ vectors for Rules 1, 7, 8; $8^2$ pairs for Rules 2, 6; $8^3$ triples for Rules 3, 5; and filtered quadruples from $8^4$ for Rule 4); Rules 9–11 are exercised directly via `RULES_R` and `decide_R` in items 2–3 below.
2. Explicit ground Horn derivation verification (literal Definition 2 checker `check_derivation`) of `d_l1`–`d_l3` on concrete generators, `d_l4`/`d_l5` on all $64$ pairs of subsets of $\{a, b, c\}$, and $\Sigma_{G_4} \vdash_R \mathrm{BAD}$ (1,750 steps, inlining the normalization of `(e1 + e2) + e3` and `+ 1` via Rules 7, 2, 4 and `d_l5` rather than calling a standalone `d_l6` helper, summing all 12 vertex equations to derive $\mathrm{eq}(0, 1)$ and $\mathrm{BAD}$).
3. Exact pure-integer $\mathbb{F}_2$-Gaussian elimination (`decide_R`) confirming $\Sigma_{G_n} \vdash_R \mathrm{BAD}$ for $n \in \{4, 6, 8, 10\}$ and $\Sigma_{\mathcal{B}} \not\vdash_R \mathrm{BAD}$ and $\Sigma_{\mathcal{B}} \not\vdash_R \mathrm{eq}(0, 1)$, plus mixed $(\mathrm{eq}, E_0, E_1, +)$, extra-predicate $Q$, non-congruent extra-function $g$, direct-$\mathrm{BAD}$, and non-explosion test cases.
4. Exact construction and structural checks of $G_n$ for $n = 4$ ($K=0$), $n = 6$ ($K=1$), $n = 8$ ($K=2$), and $n = 10$ ($K=3$): simple, 3-regular, $|V| = n(n-1)$, $|E| = \frac{3}{2}n(n-1)$ (with full connectedness $|C(\emptyset)| = |V|$ checked for $n \in \{4, 6, 8, 10\}$).
5. Exhaustive verification of Lemma 2.1(2) (unique giant component $C(S)$ with $2|C(S)| > |V|$, $|C(S)| \ge (K+4)(n-1)$, and monotonicity $C(S \cup \{e\}) \subseteq C(S)$ against every single-edge deletion) over ALL subsets $S \subseteq E$ of size $\le K$ for $n=4$ ($K=0$: 1 subset), $n=6$ ($K=1$: 46 subsets), and $n=8$ ($K=2$: all $\binom{84}{0}+\binom{84}{1}+\binom{84}{2} = 3571$ subsets).
6. Verification of Lemma 2.2 (P1)–(P4), including a constructive defect-sliding path flip when $v^* \in C(S) \setminus C(S \cup \{e\})$, on $G_{10}$ ($K=3$) along two 3-edge deletion sequences: isolating $v^* = (0, 1)$ (verifying a forced flip and (P4) parity $0$) and isolating $v_0 = (0, 0)$ (verifying (P4) parity $1$).
7. Concrete check of Claim 2.3 transport on a 6-rule constant-free toy rule set `r_toy` (max $3$ distinct variables per clause, using the binary function symbol `+` in rule 5, not conservative over $R$) on $G_{10}$ ($K=3$), verifying that 4 hardcoded local derivation steps from $\Sigma_{G_{10}}$ (including `S(0+0, 0) => T(0, 0)`) transport via `extend_witness` to valid `r_toy`-derivations from $\Sigma_{\mathcal{B}}$ (this tests individual-step transport rather than full closure, and because `r_toy` is not conservative over $R$, it does not assert or test $\Sigma_{\mathcal{B}} \not\vdash_{\mathrm{r\_toy}} \mathrm{BAD}$).
