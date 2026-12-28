# Exact Data Complexity and Expressive Power of $\mathrm{WSA}_\emptyset$ (`arXiv:0807.4620v1`)

**Answer:** Let $\mathrm{WSA}_\emptyset$ be World-Set Algebra (`arXiv:0807.4620v1`, *ICDT '09* pp. 127–140, `doi:10.1145/1514894.1514911`) with $\poss_{\vec{A}}$ replaced by $\poss := \poss_\emptyset$. We settle the question at `L2444–2455` exactly:

1. **Theorem 1 (Upper bound, with or without `let`):** For every fixed $\mathrm{WSA}_\emptyset$ query $Q$ (with or without `let`-definitions, ordered or unordered), its data complexity over finite single-world databases $\mathcal{W} = \{\mathcal{D}\}$ — and more generally over any compactly represented finite nonempty world-set $\mathcal{W}$ whose worlds have polynomial-size witnesses verifiable in $\mathrm{P}$ (e.g., BID tables, U-relations, or `c`-tables) — lies in
   $$\Theta^{\mathrm{P}}_2 = \mathrm{P}^{\mathrm{NP}}_{\parallel} = \mathrm{P}^{\mathrm{NP}[O(\log n)]}$$
   (both for possible-tuple, certain-tuple, and Boolean query evaluation). This strictly improves the $\Delta^{\mathrm{P}}_2 = \mathrm{P}^{\mathrm{NP}}$ upper bound conjectured at `L2454–2455` (unless $\Theta^{\mathrm{P}}_2 = \Delta^{\mathrm{P}}_2$).
2. **Theorem 2 (Lower bound, with `let`, unordered):** There is a fixed $\mathrm{WSA}_\emptyset$ query $Q_{\mathrm{par}}$ (using `let` and $\poss_\emptyset$-nesting depth $2$, **no** order relation $<$) that decides the $\Theta^{\mathrm{P}}_2$-complete problem $\mathrm{Parity-3SAT}$ on finite unordered single-world databases, outputting $\{\{()\}\}$ on YES-instances and $\{\emptyset\}$ on NO-instances (so possible and certain semantics coincide). Hence data complexity of $\mathrm{WSA}_\emptyset$ (with `let`) is **$\Theta^{\mathrm{P}}_2$-complete** (strictly above $\mathrm{NP} \cup \mathrm{coNP}$ unless $\Theta^{\mathrm{P}}_2 = \mathrm{NP} \cup \mathrm{coNP}$).
3. **Theorem 3 (Exact capture on ordered structures, with `let`):** Over finite ordered databases $(\mathcal{D}, <)$, a Boolean or $k$-ary relational query is expressible in $\mathrm{WSA}_\emptyset$ (with `let`) **if and only if** it is computable in $\Theta^{\mathrm{P}}_2$. Indeed, $\poss_\emptyset$-nesting depth $2$ suffices.

*(Non-claim: We do not prove $\Theta^{\mathrm{P}}_2$-hardness for definition-free `WSA_∅`, only the $\Theta^{\mathrm{P}}_2$ upper bound for that subset; combined/expression complexity is not addressed.)*

---

## Preliminaries: Exact Semantics of $\poss_\emptyset$ and Nonemptiness

By `L595–599`, for any query $E$, finite nonempty world-set $\mathcal{W}$, and world $\mathcal{A} \in \mathcal{W}$:
$$\llbracket \poss_\emptyset(E) \rrbracket^{\mathcal{A}}_{\mathcal{W}} = \Bigl\{ \bigcup\bigl\{ R' \mid \mathcal{B} \in \mathcal{W},\; R' \in \llbracket E \rrbracket^{\mathcal{B}}_{\mathcal{W}},\; \pi_\emptyset(R) = \pi_\emptyset(R') \bigr\} \;\Big|\; R \in \llbracket E \rrbracket^{\mathcal{A}}_{\mathcal{W}} \Bigr\}.$$
Since $\pi_\emptyset(R) = \emptyset$ iff $R = \emptyset$, and $\pi_\emptyset(R) = \{()\}$ iff $R \neq \emptyset$, define the **world-independent** relation
$$U(E, \mathcal{W}) := \bigcup_{\mathcal{B} \in \mathcal{W},\; R' \in \llbracket E \rrbracket^{\mathcal{B}}_{\mathcal{W}}} R'.$$
Then for every $\mathcal{A} \in \mathcal{W}$ and every $R \in \llbracket E \rrbracket^{\mathcal{A}}_{\mathcal{W}}$, the inner union equals $U(E, \mathcal{W})$ when $R \neq \emptyset$ and $\emptyset$ when $R = \emptyset$.

*(Remark: Under the alternative unconditional-union semantics $\llbracket \poss_\emptyset(E) \rrbracket^{\mathcal{A}}_{\mathcal{W}} = \{U(E, \mathcal{W})\}$, Theorem 1 holds verbatim with an even simpler case, and Theorems 2–3 hold verbatim since our queries wrap every $\poss_\emptyset(E)$ argument in the nonemptiness guard $E^+ := (E \times \{1\}) \cup \{(\bar{0}, 0)\}$ followed by $\sigma_{\mathrm{tag}=1}$!)*

**Lemma 0 (Nonemptiness).** For every finite nonempty $\mathcal{W}$, every $\mathcal{A} \in \mathcal{W}$, and every $\mathrm{WSA}_\emptyset$ query $Q$, the set $\llbracket Q \rrbracket^{\mathcal{A}}_{\mathcal{W}}$ is nonempty.

*Proof.* By structural induction on $Q$: constants $\{\mathtt{t}\}$ and base relations $R$ produce singleton sets; unary/binary relational operators preserve nonemptiness; for $\rk_{\vec{A}}(Q_1)$, picking any $R \in \llbracket Q_1 \rrbracket^{\mathcal{A}}_{\mathcal{W}}$ and selecting one tuple from $R$ per key value in $\pi_{\vec{A}}(R)$ produces a valid maximal repair $R' \in \llbracket \rk_{\vec{A}}(Q_1) \rrbracket^{\mathcal{A}}_{\mathcal{W}}$; $\poss_\emptyset(Q_1)$ and `let` $R := Q_1$ `in` $Q_2$ are indexed over nonempty sets and output nonempty sets. $\square$

---

## Proof of Theorem 1 ($\mathrm{WSA}_\emptyset \subseteq \Theta^{\mathrm{P}}_2$)

Fix a $\mathrm{WSA}_\emptyset$ query $Q$ (possibly with `let`-definitions) over input schema $\sigma$. Since $Q$ is fixed, its AST size $|Q|$, maximum relation arity $a_{\max}$, number of constant tuples $c_Q$, and number of $\poss_\emptyset$ sub-expressions $d$ are all constants independent of the input size $n = \|\mathcal{W}\|$.

**Step 1 (Active domain and polynomial-size witnesses).** Every tuple appearing in any intermediate relation of $Q$ over $\mathcal{W}$ has coordinates in $\mathrm{adom}(\mathcal{W}) \cup \mathrm{const}(Q)$, of size $N \le n + c_Q = O(n)$. Hence every intermediate relation (including every `let`-bound relation and every `rk` input/output) has arity $\le a_{\max} = O(1)$ and at most $N^{a_{\max}} = \mathrm{poly}(n)$ tuples.

Every world $\mathcal{B} \in \mathcal{W}$ has a $\mathrm{poly}(n)$-bit witness verifiable in $\mathrm{P}$ (for a single-world database $\mathcal{W} = \{\mathcal{D}\}$, the witness is empty). For any sub-expression $E$ evaluated in an ambient world $\mathcal{B}$ belonging to a world-set $\mathcal{W}_E$ defined by its enclosing `let`-chain, a **local execution transcript** $\tau$ specifies:
- a witness for $\mathcal{B} \in \mathcal{W}$,
- for each enclosing `let` $R_j := F_j$ (in outer-to-inner order), a local execution transcript for $F_j$ in the corresponding world (producing a concrete relation $R_j$ of size $\mathrm{poly}(n)$), and
- for each $\rk_{\vec{A}}(F)$ node in $E$, a chosen subset $R' \subseteq R$ of its evaluated input $R$.

Every transcript $\tau$ has length $\mathrm{poly}(n)$.

**Step 2 (Deterministic evaluation given inner $U$-tables).** Observe from `L606` that each `let` $R := F$ `in` $G$ transforms the global world-set $\mathcal{W} \mapsto \mathcal{W}' = \{(\mathcal{B}, R') \mid \mathcal{B} \in \mathcal{W},\; R' \in \llbracket F \rrbracket^{\mathcal{B}}_{\mathcal{W}}\}$ **deterministically**, independent of the current world $\mathcal{A}$! Hence each sub-expression $E$ of $Q$ has a unique, fixed ambient world-set $\mathcal{W}_E$, and therefore each $\poss_\emptyset(E)$ node $p$ of $Q$ has a unique, fixed deterministic table $U_p := U(E, \mathcal{W}_E)$ of size at most $N^{\mathrm{arity}(E)} = \mathrm{poly}(n)$.

Order the $d$ occurrences of $\poss_\emptyset$ in $Q$ in a topological order of the strict acyclic **dependency relation** $q \prec p$ (defined whenever $q$ occurs either syntactically inside $p$'s body $E$, or inside the right-hand side $F_j$ of any `let` $R_j := F_j$ enclosing $p$), partitioning them into layers $L_1, L_2, \ldots, L_h$ with $h \le d = O(1)$, so every $\poss_\emptyset$-node needed to evaluate $p \in L_r$ or its enclosing `let`-chain lies in $L_1 \cup \cdots \cup L_{r-1}$.

Given the already-computed deterministic tables $\{U_q : q \in L_1 \cup \cdots \cup L_{r-1}\}$, we can evaluate any sub-expression $E$ of a node $p \in L_r$ on a given transcript $\tau$ in **deterministic polynomial time** $\mathrm{poly}(n)$:
- relational algebra operations ($\sigma, \pi, \rho, \times, \cup, -$) take $\mathrm{poly}(n)$ time on $\mathrm{poly}(n)$-size relations;
- $\rk_{\vec{A}}(F)$ checks in $\mathrm{poly}(n)$ time that the subset $R'$ named in $\tau$ satisfies $R' \subseteq R$, $\pi_{\vec{A}}(R') = \pi_{\vec{A}}(R)$, and that $\vec{A}$ is a key for $R'$;
- each inner $\poss_\emptyset(F)$ node $q \in L_1 \cup \cdots \cup L_{r-1}$ returns $U_q$ if its evaluated body $R_F$ is nonempty, and $\emptyset$ if $R_F = \emptyset$ (both tested in $O(1)$ time);
- each `let` binding evaluates its right-hand side and binds the resulting $\mathrm{poly}(n)$-size relation to the world extension.

**Step 3 (Evaluating each layer in parallel $\mathrm{NP}$).** For each node $p = \poss_\emptyset(E) \in L_r$ and each candidate tuple $t \in (\mathrm{adom}(\mathcal{W}) \cup \mathrm{const}(Q))^{\mathrm{arity}(E)}$ (at most $N^{a_{\max}} = \mathrm{poly}(n)$ tuples):
$$t \in U_p \iff \exists \text{ valid transcript } \tau \text{ for } (E, \mathcal{W}_E) \text{ such that } t \in \mathrm{eval}(E, \tau, \{U_q\}_{q \prec p}).$$
(By Lemma 0, every enclosing `let` produces a nonempty set of extensions, so validity of $\tau$ means precisely that every `rk` check inside $\tau$ and every witness for $\mathcal{B} \in \mathcal{W}$ passes.) Since $|\tau| = \mathrm{poly}(n)$ and both validity and evaluation run in $\mathrm{poly}(n)$ time, deciding $t \in U_p$ is an $\mathrm{NP}$ predicate given the tables from layers $< r$.

Thus computing all tables in layer $L_r$ requires at most $|L_r| \cdot N^{a_{\max}} = \mathrm{poly}(n)$ **parallel** (non-adaptive) $\mathrm{NP}$ oracle queries!

Finally, once all $U$-tables are computed (after $h \le d = O(1)$ rounds), in round $h+1$:
- testing $t \in \bigcup_{\mathcal{A} \in \mathcal{W}, R \in \llbracket Q \rrbracket^{\mathcal{A}}_{\mathcal{W}}} R$ (possible answer) or $\exists \mathcal{A}, R : R \neq \emptyset$ (possible Boolean answer) is one $\mathrm{NP}$ query;
- testing $\forall \mathcal{A}, R : t \in R$ (certain answer) or $\forall \mathcal{A}, R : R \neq \emptyset$ (certain Boolean answer) is one $\mathrm{coNP}$ query (negated $\mathrm{NP}$ query);
- enumerating all possible or certain tuples is $N^{a_{\max}} = \mathrm{poly}(n)$ parallel $\mathrm{NP}$ queries.

*(Wait: what about checking $\exists$ possible world $R \in \llbracket Q \rrbracket^{\mathcal{A}}_{\mathcal{W}}$ inside an enclosing `let` where `let R := F in G` has `F` containing `poss_\emptyset`? Since `F`'s inner `poss_\emptyset` nodes are in strictly earlier layers, their $U$-tables are already computed, so evaluating `F` inside `tau` still takes $\mathrm{poly}(n)$ time!)*

**Step 4 (Self-contained round collapse to $\Theta^{\mathrm{P}}_2 = \mathrm{P}^{\mathrm{NP}}_{\parallel}$).** We show that any polynomial-time computation making $s = O(1)$ adaptive rounds of $\mathrm{poly}(n)$ parallel $\mathrm{NP}$ queries can be simulated in $\mathrm{P}^{\mathrm{NP}}_{\parallel}$ (1 parallel round), which equals $\Theta^{\mathrm{P}}_2 = \mathrm{P}^{\mathrm{NP}[O(\log n)]}$.

By induction on $s$, it suffices to collapse $2$ rounds into $1$. Suppose Round 1 asks $m = \mathrm{poly}(n)$ parallel $\mathrm{NP}$ queries $q_1, \ldots, q_m$ (with true answer vector $y^* \in \{0,1\}^m$ and $c^* := \sum_{j=1}^m y^*_j \in \{0, \ldots, m\}$), and Round 2 computes a polynomial-time function $g(x, y^*)$ issuing parallel $\mathrm{NP}$ queries $r_1(x, y^*), \ldots, r_{m'}(x, y^*)$ followed by a polynomial-time decision $h(x, y^*, z_1, \ldots, z_{m'})$. In a **single** parallel round of $\mathrm{NP}$ queries, ask:
1. $E_c$ for $c = 0, \ldots, m$: *"$\exists S \subseteq [m]$ with $|S| = c$ such that $\forall j \in S$, $q_j$ has an accepting $\mathrm{NP}$ witness."* (In $\mathrm{NP}$: guess $S$ and the $c$ witnesses.)
2. $F_{c, k}$ for $c = 0, \ldots, m$ and $k = 1, \ldots, m'$: *"$\exists S \subseteq [m]$ with $|S| = c$ such that $\forall j \in S$, $q_j$ has an accepting $\mathrm{NP}$ witness, and setting $y_j = 1_{j \in S}$, the $\mathrm{NP}$ query $r_k(x, y)$ has an accepting witness."* (In $\mathrm{NP}$: guess $S$, witnesses for $j \in S$, and a witness for $r_k(x, y)$.)
3. $q_1, \ldots, q_m$ (Wait: we need $y^*$ for $h(x, y^*, z)$ too! Ask $q_1, \ldots, q_m$ in the same parallel round!).

In polynomial time after this single parallel round: find the maximum $c \in \{0, \ldots, m\}$ for which $E_c = 1$; this equals $c^*$. Any subset $S \subseteq [m]$ of size $c^*$ whose elements all have accepting $\mathrm{NP}$ witnesses must be **uniquely** $S^* = \{j : y^*_j = 1\}$! Therefore $F_{c^*, k} = r_k(x, y^*)$ for every $k = 1, \ldots, m'$. Finally compute the polynomial-time state/output $w = h(x, y^*, F_{c^*, 1}, \ldots, F_{c^*, m'})$. (For the induction on $s > 2$, take $w$ to be the state fed into Round 3: replacing Rounds 1 and 2 by the single parallel round above plus computing $w$ yields an $(s-1)$-round computation with $\mathrm{poly}(n)$ parallel $\mathrm{NP}$ queries per round.)

The number of queries increases from $m + m'$ to $(m + 1)(m' + 1) + m = \mathrm{poly}(n)$, and for each fixed $s = h + 1 \le d + 1 = O(1)$, iterating this collapse $s - 1$ times yields a $\mathrm{P}^{\mathrm{NP}}_{\parallel}$ algorithm. (Note also that $\mathrm{P}^{\mathrm{NP}}_{\parallel} = \mathrm{P}^{\mathrm{NP}[O(\log n)]}$ by the same binary search for $c^*$ using $\lceil \log_2(m+1) \rceil$ adaptive queries to $E_c$, followed by $1$ query to an $\mathrm{NP}$ predicate verifying $c^*$ witnesses and running $h$.) Hence every fixed $\mathrm{WSA}_\emptyset$ query has data complexity in $\Theta^{\mathrm{P}}_2$. $\square$

---

## Proof of Theorem 2 ($\Theta^{\mathrm{P}}_2$-Hardness of Unordered $\mathrm{WSA}_\emptyset$ with `let`)

**Lemma 1 ($\mathrm{Parity-3SAT}$ is $\Theta^{\mathrm{P}}_2$-complete).** Define $\mathrm{Parity-3SAT}$: given $m$ 3-CNF formulas $\Phi_1, \ldots, \Phi_m$ (encoded as a finite unordered relational database $\mathcal{D}$ over schema $(I, V, C, \mathrm{Clause}, \mathrm{Pos}, \mathrm{Neg})$ where $I = \{1, \ldots, m\}$, $V$ is the variable set, $C$ is the clause set, $\mathrm{Clause}(i, c)$ asserts $c$ is a clause of $\Phi_i$, and $\mathrm{Pos}(i, c, v)$ / $\mathrm{Neg}(i, c, v)$ mark positive/negative occurrences of variable $v$ in clause $(i, c)$), decide whether $|\{i \in I : \Phi_i \in \mathrm{SAT}\}|$ is odd. Then $\mathrm{Parity-3SAT}$ is $\Theta^{\mathrm{P}}_2$-complete under polynomial-time (indeed logspace) many-one reductions.

*Proof.* Membership in $\mathrm{P}^{\mathrm{NP}}_{\parallel}$ is immediate: ask in parallel whether each $\Phi_i \in \mathrm{SAT}$ and output the parity of the count.

For hardness, take any $L \in \mathrm{P}^{\mathrm{NP}}_{\parallel}$: on input $x$, a $\mathrm{P}$ machine computes $m = \mathrm{poly}(|x|)$ parallel $\mathrm{NP}$ queries $q_1, \ldots, q_m$ (with true answer vector $y^* \in \{0, 1\}^m$ and $c^* = \sum_{j=1}^m y^*_j$), then outputs $h(x, y^*) \in \{0, 1\}$. For each $k \in \{0, \ldots, m\}$, define two $\mathrm{NP}$ statements:
- $A_{2k}$: *"$\exists S \subseteq [m]$ with $|S| = k$ such that $q_j$ is YES for all $j \in S$."*
- $A_{2k+1}$: *"$\exists S \subseteq [m]$ with $|S| = k$ such that $q_j$ is YES for all $j \in S$, and setting $y_j = 1_{j \in S}$ gives $h(x, y) = 0$."*

For each $t \in \{0, \ldots, 2m + 1\}$, define $B_t := \bigvee_{s=t}^{2m+1} A_s$ (which is in $\mathrm{NP}$). By Cook–Levin, construct in polynomial time a 3-CNF formula $\Phi_t$ that is satisfiable iff $B_t$ holds, and encode $\{\Phi_0, \ldots, \Phi_{2m+1}\}$ as an unordered database $\mathcal{D}_x$.

Check the exact truth vector of $(B_0, \ldots, B_{2m+1})$:
- For all $k < c^*$: $A_{2k} = 1$, so $B_{2k} = 1$; and since $2k + 1 < 2k + 2 \le 2c^*$, $A_{2k+2} = 1$ implies $B_{2k+1} = 1$.
- For $k = c^*$: $A_{2c^*} = 1$, so $B_{2c^*} = 1$.
- For all $k > c^*$: no subset of size $k$ consists entirely of YES queries, so $A_{2k} = A_{2k+1} = 0$.
- Therefore $B_s = 0$ for all $s \ge 2c^* + 2$, and $B_{2c^*+1} = A_{2c^*+1} = 1 - h(x, y^*)$ (since the unique size-$c^*$ subset of YES queries is $S^* = \{j : y^*_j = 1\}$).

Hence:
- If $h(x, y^*) = 1$, then $B_t = 1 \iff 0 \le t \le 2c^*$, so $|\{t : \Phi_t \in \mathrm{SAT}\}| = 2c^* + 1$ (**odd**).
- If $h(x, y^*) = 0$, then $B_t = 1 \iff 0 \le t \le 2c^* + 1$, so $|\{t : \Phi_t \in \mathrm{SAT}\}| = 2c^* + 2$ (**even**).

Thus $x \in L \iff (\Phi_0, \ldots, \Phi_{2m+1}) \in \mathrm{Parity-3SAT}$. $\square$

**Lemma 2 (Fixed $\mathrm{WSA}_\emptyset$ query for $\mathrm{Parity-3SAT}$).** Using the shorthand $\pws(R) = \pi_{\mathrm{sch}(R)}(\sigma_{A=1}(\rk_{\mathrm{sch}(R)}(R \times \rho_A(\{0,1\}))))$ from `L883` and writing $\pi_\emptyset$ for projection onto the empty attribute list (returning $\{()\}$ on nonempty relations and $\emptyset$ on $\emptyset$), define the fixed constant-size $\mathrm{WSA}_\emptyset$ query $Q_{\mathrm{par}}$ (using `let`, two nested $\poss_\emptyset$ operators, and constant tuples $\{0\}, \{1\}, \{()\}$):

```text
let F := repair-key_{I, V}(I × V × {0, 1}) in
let SatC := π_{I, C}(σ_{B=1}(Pos ⋈ F)) ∪ π_{I, C}(σ_{B=0}(Neg ⋈ F)) in
let Q1 := I - π_I(Clause - SatC) in
let U1 := π_1(σ_{2=1}(poss((Q1 × {1}) ∪ {(0, 0)}))) in
let M := pws(U1 × U1) in
let Bad := π_∅(σ_{1=2}(M))
         ∪ π_∅(M - ρ_{1↔2}(M))
         ∪ π_∅(U1 - π_1(M))
         ∪ π_∅(σ_{1=3 ∧ 2≠4}(M × M)) in
let Q2 := {()} - Bad in
{()} - π_∅(σ_{1=1}(poss((Q2 × {1}) ∪ {(0)})))
```
*(Here joins $\bowtie$, $\sigma_{1=3\wedge 2\neq 4}$, and attribute renamings are standard shorthands for $\sigma, \pi, \rho, \times$; note the second coordinate of `Q1 × {1}` and `{(0, 0)}` tags real vs. dummy tuples, working even if `0 ∈ I`!)*

*Correctness.* Let $\mathcal{D}$ be any finite unordered single-world database encoding $\Phi_1, \ldots, \Phi_m$, and let $S := \{i \in I : \Phi_i \in \mathrm{SAT}\}$.
1. **Assignment generation (`F`, `SatC`, `Q1`):** Each repair $F$ assigns a unique truth value $B(i, v) \in \{0, 1\}$ to every pair $(i, v) \in I \times V$. Then $(i, c) \in \mathrm{SatC}$ iff clause $(i, c)$ contains a satisfied literal under $F(i, \cdot)$ (in particular, an empty clause is never in $\mathrm{SatC}$). Thus $i \in Q_1$ iff every clause of $\Phi_i$ is satisfied by $F(i, \cdot)$ (vacuously true if $\Phi_i$ has no clauses).
2. **Exact guarded $\poss_\emptyset$ (`U1`):** Because $(0, 0)$ is always present in $Q_1^+ := (Q_1 \times \{1\}) \cup \{(0, 0)\}$, the relation $Q_1^+$ is **nonempty in every world**. Hence $\llbracket \poss_\emptyset(Q_1^+) \rrbracket^{\mathcal{A}}_{\mathcal{W}}$ is the singleton $\{ \{(i, 1) : \exists F,\; i \in Q_1(F)\} \cup \{(0, 0)\} \}$ in **every** world $\mathcal{A}$! Selecting coordinate $2 = 1$ and projecting onto coordinate $1$ yields $U_1 = S$ deterministically in every world (because $i \in S \iff$ some satisfying assignment $a_i$ of $\Phi_i$ exists, which extends arbitrarily to all other $i' \in I$ to yield a repair $F$ with $i \in Q_1(F)$).
3. **Parity test via fixed-point-free involution (`M`, `Bad`, `Q2`):** A finite set $S$ has even cardinality iff there exists a fixed-point-free involution $M \subseteq S \times S$, i.e., a binary relation that is:
   - irreflexive: $\sigma_{1=2}(M) = \emptyset$;
   - symmetric: $M - \rho_{1\leftrightarrow 2}(M) = \emptyset$;
   - total on $S$: $S - \pi_1(M) = \emptyset$;
   - functional: $\sigma_{1=3 \wedge 2 \neq 4}(M \times M) = \emptyset$.
   (Indeed, these four conditions partition $S$ into unordered pairs $\{u, v\}$ with $u \neq v$; when $S = \emptyset$, $M = \emptyset$ satisfies all four vacuously, matching that $0$ is even.) Thus $\mathrm{Bad} = \emptyset$ and $Q_2 = \{()\}$ iff $M$ is a fixed-point-free involution on $S$; otherwise $\mathrm{Bad} = \{()\}$ and $Q_2 = \emptyset$.
4. **Exact guarded $\poss_\emptyset$ (`P_even`, output):** Because $Q_2^+ := (Q_2 \times \{1\}) \cup \{(0)\}$ (arity $1$) is nonempty in every world (containing $(0)$), $\poss_\emptyset(Q_2^+)$ equals $\{(1), (0)\}$ in every world if $|S|$ is even, and $\{(0)\}$ in every world if $|S|$ is odd. Selecting coordinate $1 = 1$, projecting onto $\emptyset$, and subtracting from $\{()\}$ outputs:
   - $\llbracket Q_{\mathrm{par}} \rrbracket_{\{\mathcal{D}\}} = \{\{()\}\}$ if $|S|$ is **odd**, and
   - $\llbracket Q_{\mathrm{par}} \rrbracket_{\{\mathcal{D}\}} = \{\emptyset\}$ if $|S|$ is **even**.

Since $Q_{\mathrm{par}}$ is fixed, $\mathrm{WSA}_\emptyset$ (with `let`) is $\Theta^{\mathrm{P}}_2$-hard (even on unordered single-world inputs and with $\poss_\emptyset$-nesting depth $2$). Together with Theorem 1, data complexity is **$\Theta^{\mathrm{P}}_2$-complete**. $\square$

---

## Proof of Theorem 3 (Exact Capture of $\Theta^{\mathrm{P}}_2$ on Ordered Finite Databases)

By Theorem 1, every fixed $\mathrm{WSA}_\emptyset$ query has data complexity in $\Theta^{\mathrm{P}}_2$. Conversely, let $Q^*$ be any $k$-ary (or Boolean, $k=0$) query computable in $\Theta^{\mathrm{P}}_2 = \mathrm{P}^{\mathrm{NP}}_{\parallel}$ on finite ordered databases $(\mathcal{D}, <)$ of domain size $n$ (where $D := \mathrm{adom}(\mathcal{D})$ is definable in $\mathrm{RA}$ as the union of all single-column projections of input relations; $n \le 1$ is handled by finitely many constant-case branches via union/difference with $\sigma$-checks of $|D| = 0, 1$, including the empty-domain case where $D = \emptyset$).

Let $M$ be the $\mathrm{P}^{\mathrm{NP}}_{\parallel}$ machine computing $Q^*$ on $(\mathcal{D}, <)$: it issues $m = n^c$ parallel $\mathrm{NP}$ queries $q(\bar{i})$ indexed by $\bar{i} \in D^c$ (for a constant $c$), receives the exact $c$-ary answer table $U_1 = \{\bar{i} \in D^c : q(\bar{i}) = 1\}$, and then computes the output relation $Q^*(\mathcal{D}, <) \subseteq D^k$ in deterministic polynomial time from $(\mathcal{D}, <, U_1)$.

1. **First $\poss_\emptyset$ layer (`U_1`):** The predicate $q(\bar{i})$ on $(\mathcal{D}, <, \bar{i})$ is in $\mathrm{NP}$. By Fagin's theorem (existential second-order logic captures $\mathrm{NP}$ on finite structures), there is an $\mathrm{ESO}$ formula $\exists R_1 \cdots \exists R_s\,\varphi(\mathcal{D}, <, \bar{i}, R_1, \ldots, R_s)$ defining $q(\bar{i})$, where $\varphi$ is first-order (hence expressible in relational algebra $\mathrm{RA}$). Binding `let R_j := pws(D^{r_j})` for $j = 1, \ldots, s$ (each world guesses a tuple of relations $(R_1, \ldots, R_s)$), letting $Q_1$ be the $\mathrm{RA}$ query returning $\{\bar{i} \in D^c : \varphi(\mathcal{D}, <, \bar{i}, R_1, \ldots, R_s)\}$, and applying the guarded tag trick $\pi_{1,\ldots,c}(\sigma_{c+1=1}(\poss_\emptyset((Q_1 \times \{1\}) \cup \{(\bar{0}, 0)\})))$ computes the exact relation $U_1$ deterministically in every world!
2. **Second $\poss_\emptyset$ layer (`Q*`):** Given $(\mathcal{D}, <, U_1)$, the deterministic polynomial-time check "$\bar{t} \in Q^*(\mathcal{D}, <)$" lies in $\mathrm{P} \subseteq \mathrm{NP}$. By Fagin's theorem again (or standard polynomial-time Turing machine tableau encoding using the linear order $<$ to index time steps and tape cells in $D^p$), there is an $\mathrm{ESO}$ formula $\exists T_1 \cdots \exists T_{s'}\,\psi(\mathcal{D}, <, U_1, \bar{t}, T_1, \ldots, T_{s'})$ defining $\bar{t} \in Q^*(\mathcal{D}, <)$. Binding `let T_j := pws(D^{q_j})` for $j = 1, \ldots, s'$, letting $Q_2$ be the $\mathrm{RA}$ query for $\psi$ (arity $k$), and applying the guarded $\poss_\emptyset$ (`Q_2^+ = (Q_2 × {1}) ∪ {(0^{k}, 0)}`, i.e., `(Q_2 × {1}) ∪ {(0)}` when $k = 0$) returns the exact deterministic relation $Q^*(\mathcal{D}, <)$ in every world!

*(Notice the query has fixed $\poss_\emptyset$-nesting depth $2$!)* Thus $\mathrm{WSA}_\emptyset$ (with `let`) captures $\Theta^{\mathrm{P}}_2$ identically on finite ordered databases. $\blacksquare$

---

## Verification Summary (`verify.py`)

Pure-stdlib zero-float, zero-import, zero-`ast.Div`, zero-`ast.Pow` script implementing the exact `L575–608` world-set semantics of $\mathrm{WSA}_\emptyset$ (`const`, `rel`, `σ`, `π`, `ρ`, `×`, `∪`, `-`, `rk`, `poss_∅`, `let`, `pws`) and checking:
1. Exact execution of $Q_{\mathrm{par}}$ on 10 unordered $\mathrm{Parity-3SAT}$ databases (0, 1, 2, 3 formulas; empty formula set; 0-clause satisfiable formula; empty-clause unsatisfiable formula; tautological clause; mixed SAT/UNSAT; odd and even $|S|$), verifying output is strictly $\{\{()\}\}$ (odd) or $\{\emptyset\}$ (even).
2. Explicit witness that removing the `∪ {(0, 0)}` nonemptiness guard breaks determinism (returning both $\emptyset$ and $\{()\}$ across worlds on a satisfiable instance), while the guarded version is strictly singleton in every world.
3. Exact verification of the `let`-pulling / nonemptiness invariant (Lemma 0) and exact `L595–599` $\poss_\emptyset$ characterization on small branching `WSA_\emptyset` queries with nested `let`, `rk`, `-`, and `poss_\emptyset`.
4. Exact verification of the $\mathrm{Parity-3SAT}$ reduction (`A_{2k}, A_{2k+1}, B_t`) for all $2^m$ truth vectors $y \in \{0, 1\}^m$ and representative Boolean functions $h$ ($m = 1, 2, 3, 4$).
5. Exact verification of the Buss–Hay round-collapse simulation (Step 4 of Theorem 1) for $2$ rounds on all $2^m$ truth vectors ($m = 1, 2, 3, 4$) and all $8$ truth vectors for a $3$-round parallel-oracle dependency ($m = 3$).
