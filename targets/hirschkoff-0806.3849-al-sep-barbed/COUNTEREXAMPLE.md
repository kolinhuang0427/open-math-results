# Counterexample: $(1)\text{–}(3)$ (Even with Finite Distribution Laws) Are Not Complete for $\approx$ over $=_L$ on Public `MA`

**Target:** Hirschkoff–Lozes–Sangiorgi, *Separability in the Ambient Logic*, *LMCS* **4**(3:4):1–44 (2008), `doi:10.2168/LMCS-4(3:4)2008`, `arXiv:0806.3849v2`, Open Question on p. 4 (and Theorem 5.1, p. 27).

**Claim:** Let $n$ be any name, and define the two closed public `MA` processes
$$P \;\stackrel{\mathrm{def}}{=}\; \mathrm{in}\ n.\,{!}\,\mathrm{in}\ n.\,0, \qquad Q \;\stackrel{\mathrm{def}}{=}\; {!}\,\mathrm{in}\ n.\,0.$$
Let $\mathcal{E}$ be the smallest congruence on `MA` processes (closed under all constructors $0, \mid, {!}, \mathrm{cap}., m[\,\cdot\,], (x)$ and containing $\equiv$) that includes:
- logical equivalence $=_L$ (equivalently $\simeq_{\mathrm{int}}$, by Corollary 4.20, which already includes $\equiv_E$ by Lemma 3.10),
- the three schemata of Theorem 5.1 (p. 27):
  1. $\mathrm{in}\ m.\,\mathrm{in}\ m.\,0 = \mathrm{in}\ m.\,0 \mid \mathrm{in}\ m.\,0$ (for all names $m$),
  2. $(x)\,(y)\,0 = (x)\,0 \mid (y)\,0$ (for all variables $x, y$),
  3. $(x)\,\{x\} = 0$ (for all variables $x$),
- *and* all finite capability and input distribution laws referenced on p. 27 (`[22]`):
  - $M.(R \mid \underbrace{M.R \mid \dots \mid M.R}_{k\text{ times}}) = \underbrace{M.R \mid \dots \mid M.R}_{k+1\text{ times}}$ for every capability $M$, process $R$, and integer $k \ge 1$,
  - $(x)(R \mid \underbrace{(x)R \mid \dots \mid (x)R}_{k\text{ times}}) = \underbrace{(x)R \mid \dots \mid (x)R}_{k+1\text{ times}}$ for every variable $x$, process $R$, and integer $k \ge 1$.

Then:
1. $P \approx Q$ (in fact, $P$ and $Q$ are strongly barbed congruent);
2. $P \neq_L Q$;
3. $(P, Q) \notin \mathcal{E}$.

Hence `(1)–(3)` do **not** axiomatize $\approx$ over $=_L$ on public `MA` (even after adjoining all finite capability and input distribution laws).

*(Remark: The exact same proof holds for $\mathrm{out}\ n.\,{!}\,\mathrm{out}\ n.\,0$ vs. ${!}\,\mathrm{out}\ n.\,0$ and for $\mathrm{open}\ n.\,{!}\,\mathrm{open}\ n.\,0$ vs. ${!}\,\mathrm{open}\ n.\,0$; we fix $M = \mathrm{in}\ n$ to match schema `(1)`.)*

---

## 0. Canonical Top-Level Decomposition for Structural Congruence $\equiv$

We define the *nesting depth* $\mathrm{td}$ of any (open or closed) `MA` process (Table 2.1, p. 6) by:
$$\mathrm{td}(0) = \mathrm{td}(\{\eta\}) = 0, \qquad \mathrm{td}(A \mid B) = \max(\mathrm{td}(A), \mathrm{td}(B)), \qquad \mathrm{td}({!}\,A) = \mathrm{td}(A),$$
$$\mathrm{td}(\eta[A]) = \mathrm{td}(\mathrm{cap}.A) = \mathrm{td}((x)A) = 1 + \mathrm{td}(A).$$
Every axiom of $\equiv$ (p. 6: $A \mid 0 \equiv A$, AC of $\mid$, ${!}A \equiv {!}A \mid A$, ${!}0 \equiv 0$, ${!}(A \mid B) \equiv {!}A \mid {!}B$, ${!}{!}A \equiv {!}A$) preserves $\mathrm{td}$, so $\equiv$ preserves $\mathrm{td}$ and decomposes strictly by $\mathrm{td}$.

Call a process *prime* if its outermost constructor is one of $\eta[\,\cdot\,]$, $\mathrm{cap}.$, $\{\eta\}$, or $(x)$ (i.e., ambients, capabilities, inputs $(x)$, and messages). By induction on $k = \mathrm{td}(X)$, define $(\mathrm{Rep}(X), \mathrm{Lin}(X))$ where $\mathrm{Rep}(X)$ is a finite set and $\mathrm{Lin}(X)$ is a finite multiset of $\equiv$-equivalence classes of prime terms of nesting depth $\le k$, with $\mathrm{supp}(\mathrm{Lin}(X)) \cap \mathrm{Rep}(X) = \emptyset$:
- $0 \mapsto (\emptyset, \emptyset)$,
- $s$ prime $\mapsto (\emptyset, \{[s]_\equiv\})$,
- $A \mid B \mapsto \bigl(\mathrm{Rep}(A) \cup \mathrm{Rep}(B),\; (\mathrm{Lin}(A) \uplus \mathrm{Lin}(B)) \setminus (\mathrm{Rep}(A) \cup \mathrm{Rep}(B))\bigr)$ (deleting all copies of any class in $\mathrm{Rep}(A) \cup \mathrm{Rep}(B)$),
- ${!}\,A \mapsto (\mathrm{Rep}(A) \cup \mathrm{supp}(\mathrm{Lin}(A)),\; \emptyset)$.

*(Non-circularity: prime terms at depth $\le k$ are compared by $\equiv$, where two prime terms of depth $k$ are $\equiv$-congruent iff they have the same top constructor—up to $\alpha$-conversion for $(x)$—and $\equiv$-congruent bodies of depth $\le k - 1$.)*

**Lemma 1 (Canonical decomposition).**
1. For all `MA` processes $X, Y$, $X \equiv Y$ iff $(\mathrm{Rep}(X), \mathrm{Lin}(X)) = (\mathrm{Rep}(Y), \mathrm{Lin}(Y))$.
2. Every $X$ satisfies $X \equiv \prod_{[t] \in \mathrm{Rep}(X)} {!}\,t \mid \prod_{[u] \in \mathrm{Lin}(X)} u$ (empty product $= 0$).
3. If $s$ is prime and $X \equiv s \mid X'$, then $[s]_\equiv \in \mathrm{Rep}(X) \cup \mathrm{supp}(\mathrm{Lin}(X))$.
   - If $[s]_\equiv \in \mathrm{Rep}(X)$, then $X' \equiv X$.
   - If $[s]_\equiv \in \mathrm{supp}(\mathrm{Lin}(X))$, then $\mathrm{Rep}(X') = \mathrm{Rep}(X)$ and $\mathrm{Lin}(X') = \mathrm{Lin}(X) - \{[s]_\equiv\}$ (multiset difference).
4. In particular, if ${!}\,A \equiv s \mid X'$ with $s$ prime, then $X' \equiv {!}\,A$ and there exists $A'$ with $A \equiv s \mid A'$ and $A' \mid {!}\,A \equiv {!}\,A$.
5. If $A \mid B \equiv s \mid X'$ with $s$ prime, then up to swapping $A$ and $B$ there exists $A'$ such that $A \equiv s \mid A'$ and $X' \equiv A' \mid B$.

*Proof.*
- **(1) & (2):** Checking each of the 7 axioms of $\equiv$ directly confirms $(\mathrm{Rep}, \mathrm{Lin})$ is invariant:
  - $A \mid 0 \equiv A$: $\mathrm{Rep}(0) = \emptyset$, $\mathrm{Lin}(0) = \emptyset$.
  - AC of $\mid$: $\cup$ and $\uplus$ are associative and commutative, and deleting all elements of $R_1 \cup R_2 \cup R_3$ from $L_1 \uplus L_2 \uplus L_3$ equals iterating binary deletion.
  - ${!}A \equiv {!}A \mid A$: both map to $(\mathrm{Rep}(A) \cup \mathrm{supp}(\mathrm{Lin}(A)), \emptyset)$.
  - ${!}0 \equiv 0$: both map to $(\emptyset, \emptyset)$.
  - ${!}(A \mid B) \equiv {!}A \mid {!}B$: since $\mathrm{supp}((L_A \uplus L_B) \setminus (R_A \cup R_B)) \cup R_A \cup R_B = R_A \cup R_B \cup \mathrm{supp}(L_A) \cup \mathrm{supp}(L_B)$, both agree.
  - ${!}{!}A \equiv {!}A$: both map to $(\mathrm{Rep}(A) \cup \mathrm{supp}(\mathrm{Lin}(A)), \emptyset)$.
  By structural induction on $X$, the pair $(\mathrm{Rep}, \mathrm{Lin})$ is preserved by all congruence rules (using the inductive hypothesis at depth $< k$ for prime constructors), giving $\Rightarrow$ of (1). Item (2) follows by structural induction on $X$ using ${!}(U \mid V) \equiv {!}U \mid {!}V$, ${!}0 \equiv 0$, ${!}{!}U \equiv {!}U$, and ${!}t \mid t \equiv {!}t$. Then $\Leftarrow$ of (1) is immediate from (2).
- **(3):** By (1), $\mathrm{Rep}(X) = \mathrm{Rep}(X')$ and $\mathrm{Lin}(X) = (\{[s]_\equiv\} \uplus \mathrm{Lin}(X')) \setminus \mathrm{Rep}(X')$. If $[s]_\equiv \in \mathrm{Rep}(X') = \mathrm{Rep}(X)$, then $\mathrm{Lin}(X) = \mathrm{Lin}(X') \setminus \mathrm{Rep}(X') = \mathrm{Lin}(X')$, so $X' \equiv X$ by (1). Otherwise $[s]_\equiv \notin \mathrm{Rep}(X)$, so $\mathrm{Lin}(X) = \{[s]_\equiv\} \uplus \mathrm{Lin}(X')$, giving $[s]_\equiv \in \mathrm{supp}(\mathrm{Lin}(X))$ and $\mathrm{Lin}(X') = \mathrm{Lin}(X) - \{[s]_\equiv\}$.
- **(4):** Since $\mathrm{Lin}({!}\,A) = \emptyset$, (3) forces $[s]_\equiv \in \mathrm{Rep}({!}\,A) = \mathrm{Rep}(A) \cup \mathrm{supp}(\mathrm{Lin}(A))$ and $X' \equiv {!}\,A$. By (2), removing one copy of $s$ (if $[s]_\equiv \in \mathrm{supp}(\mathrm{Lin}(A))$) or leaving $A$ unchanged (if $[s]_\equiv \in \mathrm{Rep}(A)$, using ${!}s \equiv s \mid {!}s$) yields $A'$ with $A \equiv s \mid A'$. Every class in $\mathrm{Rep}(A') \cup \mathrm{supp}(\mathrm{Lin}(A'))$ lies in $\mathrm{Rep}(A) \cup \mathrm{supp}(\mathrm{Lin}(A)) = \mathrm{Rep}({!}\,A)$, so $A' \mid {!}\,A \equiv {!}\,A$ by (1).
- **(5):** Since $[s]_\equiv \in \mathrm{Rep}(A \mid B) \cup \mathrm{supp}(\mathrm{Lin}(A \mid B)) \subseteq \mathrm{Rep}(A) \cup \mathrm{supp}(\mathrm{Lin}(A)) \cup \mathrm{Rep}(B) \cup \mathrm{supp}(\mathrm{Lin}(B))$, WLOG $[s]_\equiv \in \mathrm{Rep}(A) \cup \mathrm{supp}(\mathrm{Lin}(A))$.
  - If $[s]_\equiv \in \mathrm{Rep}(A)$, take $A' = A$ (since $A \equiv s \mid A$). Then $[s]_\equiv \in \mathrm{Rep}(A \mid B)$, so by (3), $X' \equiv A \mid B = A' \mid B$.
  - If $[s]_\equiv \in \mathrm{supp}(\mathrm{Lin}(A))$, let $A'$ be obtained from (2) by removing one copy of $[s]_\equiv$ from $\mathrm{Lin}(A)$ (keeping $\mathrm{Rep}(A') = \mathrm{Rep}(A)$), so $A \equiv s \mid A'$. Then $\mathrm{Rep}(A' \mid B) = \mathrm{Rep}(A \mid B) = \mathrm{Rep}(X')$. For $\mathrm{Lin}$: if $[s]_\equiv \in \mathrm{Rep}(B)$ (hence $\in \mathrm{Rep}(A \mid B)$), both $\mathrm{Lin}(X')$ and $\mathrm{Lin}(A' \mid B)$ delete all copies of $[s]_\equiv$ and agree on all other classes; if $[s]_\equiv \notin \mathrm{Rep}(A) \cup \mathrm{Rep}(B)$, both have multiplicity of $[s]_\equiv$ reduced by $1$ relative to $A \mid B$ and agree on all other classes. By (1), $X' \equiv A' \mid B$. $\square$

---

## 1. Proof that $P \approx Q$

Define $\mathcal{R}$ to be the smallest binary relation on (open or closed) `MA` processes such that:
- *(Gen)* $(P, Q) \in \mathcal{R}$ and $(Q, P) \in \mathcal{R}$,
- *(Refl)* $(A, A) \in \mathcal{R}$ for every process $A$,
- *(Str)* if $A \equiv A'$, $(A', B') \in \mathcal{R}$, and $B' \equiv B$, then $(A, B) \in \mathcal{R}$,
- *(Cong)* $\mathcal{R}$ is closed under $\mid$, ${!}$, $\eta[\,\cdot\,]$, $\mathrm{cap}.$, and $(x)$ (for all $\eta$, $\mathrm{cap}$, $x$).

Because the generators and rules are symmetric, $\mathcal{R}$ is symmetric; because $P, Q$ are closed and contain no variables, induction on the derivation of $(A, B) \in \mathcal{R}$ shows that $(A\{a/x\}, B\{a/x\}) \in \mathcal{R}$ for every name $a$ and variable $x$ (in the $(x)$ rule, using $\alpha$-conversion when binding $x$).

**Lemma 2 (Prime inversion for $\mathcal{R}$).** Let $A, B$ be closed processes with $(A, B) \in \mathcal{R}$.
- (a) If $A \equiv m[A_1] \mid A_2$, then $\exists B_1, B_2$ with $B \equiv m[B_1] \mid B_2$, $(A_1, B_1) \in \mathcal{R}$, and $(A_2, B_2) \in \mathcal{R}$.
- (b) If $A \equiv \mathrm{open}\ m.\,A_1 \mid A_2$, then $\exists B_1, B_2$ with $B \equiv \mathrm{open}\ m.\,B_1 \mid B_2$, $(A_1, B_1) \in \mathcal{R}$, and $(A_2, B_2) \in \mathcal{R}$.
- (c) If $A \equiv \mathrm{out}\ m.\,A_1 \mid A_2$, then $\exists B_1, B_2$ with $B \equiv \mathrm{out}\ m.\,B_1 \mid B_2$, $(A_1, B_1) \in \mathcal{R}$, and $(A_2, B_2) \in \mathcal{R}$.
- (d) If $A \equiv \mathrm{in}\ m.\,A_1 \mid A_2$, then $\exists B_1, B_2$ with $B \equiv \mathrm{in}\ m.\,B_1 \mid B_2$ and $(A_1 \mid A_2,\, B_1 \mid B_2) \in \mathcal{R}$.
- (e) If $A \equiv \{m\} \mid A_2$, then $\exists B_2$ with $B \equiv \{m\} \mid B_2$ and $(A_2, B_2) \in \mathcal{R}$.
- (f) If $A \equiv (x)A_1 \mid A_2$, then $\exists B_1, B_2$ with $B \equiv (x)B_1 \mid B_2$, $(A_1\{a/x\}, B_1\{a/x\}) \in \mathcal{R}$ for all names $a$, and $(A_2, B_2) \in \mathcal{R}$.

*Proof.* By induction on the derivation of $(A, B) \in \mathcal{R}$.
- *(Refl):* Trivial (take $B_i = A_i$).
- *(Str):* If $A \equiv A'$, $(A', B') \in \mathcal{R}$, $B' \equiv B$, then $A \equiv s \mid A_2 \implies A' \equiv s \mid A_2$, apply IH to $(A', B')$, and replace $B'$ by $B$ using $B' \equiv B$.
- *(Gen), pair $(P, Q)$:* $P = \mathrm{in}\ n.\,Q$ is prime, so (a),(b),(c),(e),(f) are vacuous by Lemma 1(3). For (d), $P \equiv \mathrm{in}\ m.\,A_1 \mid A_2$ implies $m = n$, $A_1 \equiv Q$, $A_2 \equiv 0$. Since $Q = {!}\,\mathrm{in}\ n.\,0 \equiv \mathrm{in}\ n.\,0 \mid Q$, choose $B_1 = 0$, $B_2 = Q$; then $A_1 \mid A_2 \equiv Q \equiv 0 \mid Q = B_1 \mid B_2$, so $(A_1 \mid A_2, B_1 \mid B_2) \in \mathcal{R}$ by *(Refl)* and *(Str)*.
- *(Gen), pair $(Q, P)$:* Since $\mathrm{Rep}(Q) = \{[\mathrm{in}\ n.\,0]_\equiv\}$ and $\mathrm{Lin}(Q) = \emptyset$, (a),(b),(c),(e),(f) are vacuous by Lemma 1(3). For (d), $Q \equiv \mathrm{in}\ m.\,A_1 \mid A_2$ forces $m = n$, $A_1 \equiv 0$, $A_2 \equiv Q$ (by Lemma 1(4)). Choose $B_1 = Q$, $B_2 = 0$; then $P = \mathrm{in}\ n.\,Q \equiv \mathrm{in}\ n.\,B_1 \mid B_2$ and $A_1 \mid A_2 \equiv Q \equiv Q \mid 0 = B_1 \mid B_2$, so $(A_1 \mid A_2, B_1 \mid B_2) \in \mathcal{R}$.
- *(Cong), $0$:* Vacuous.
- *(Cong), $m[A_0] \mathrel{\mathcal{R}} m[B_0]$ (and $\mathrm{cap}.$, $\{m\}$, $(x)$): The LHS is prime, so $A_2 \equiv 0$ and the prime term $s$ is $\equiv A$ (by Lemma 1(3)); take $B_2 = 0$ and apply *(Cong)* / substitution closure (for $(x)$, if $(x)A_0 \equiv (y)A_1$, then $A_1 \equiv A_0\{y/x\}$ with $y$ fresh, so $(y)B_0\{y/x\} \equiv (x)B_0$ satisfies $A_1\{a/y\} \equiv A_0\{a/x\} \mathrel{\mathcal{R}} B_0\{a/x\} = (B_0\{y/x\})\{a/y\}$ for all names $a$). In case (d), $(A_0, B_0) \in \mathcal{R}$ gives $(A_0 \mid 0, B_0 \mid 0) \in \mathcal{R}$.
- *(Cong), $A' \mid A'' \mathrel{\mathcal{R}} B' \mid B''$:* Given $A' \mid A'' \equiv s \mid A_2$, apply Lemma 1(5): WLOG $A' \equiv s \mid A'_2$ and $A_2 \equiv A'_2 \mid A''$. Apply IH to $(A', B')$ to decompose $B'$, then compose the remainder with $(A'', B'')$ via *(Cong)*-$\mid$ and *(Str)*. In case (d), $(A_1 \mid A'_2, B_1 \mid B'_2) \in \mathcal{R}$ and $(A'', B'') \in \mathcal{R}$ yield $(A_1 \mid A'_2 \mid A'', B_1 \mid B'_2 \mid B'') \in \mathcal{R}$, i.e., $(A_1 \mid A_2, B_1 \mid B'_2 \mid B'') \in \mathcal{R}$.
- *(Cong), ${!}\,A_0 \mathrel{\mathcal{R}} {!}\,B_0$:* Given ${!}\,A_0 \equiv s \mid A_2$, Lemma 1(4) gives $A_2 \equiv {!}\,A_0$ and $A_0 \equiv s \mid A'_0$ with $A'_0 \mid {!}\,A_0 \equiv {!}\,A_0$. Apply IH to $(A_0, B_0)$:
  - In cases (a),(b),(c),(e),(f), $B_0 \equiv s' \mid B'_0$ with matching body relation and $({!}\,A_0, {!}\,B_0) \in \mathcal{R}$ by *(Cong)*-${!}$. Since ${!}\,B_0 \equiv B_0 \mid {!}\,B_0 \equiv s' \mid (B'_0 \mid {!}\,B_0) \equiv s' \mid {!}\,B_0$ (by Lemma 1(4)), take $B_2 = {!}\,B_0$.
  - In case (d), $B_0 \equiv \mathrm{in}\ m.\,B_1 \mid B'_0$ with $(A_1 \mid A'_0,\, B_1 \mid B'_0) \in \mathcal{R}$. Again ${!}\,B_0 \equiv \mathrm{in}\ m.\,B_1 \mid {!}\,B_0$ by Lemma 1(4). Taking $B_2 = {!}\,B_0$, by *(Cong)*-$\mid$ with $({!}\,A_0, {!}\,B_0) \in \mathcal{R}$ and *(Str)* using $A'_0 \mid {!}\,A_0 \equiv {!}\,A_0$ and $B'_0 \mid {!}\,B_0 \equiv {!}\,B_0$, we obtain
    $$A_1 \mid A_2 \;\equiv\; A_1 \mid {!}\,A_0 \;\equiv\; A_1 \mid A'_0 \mid {!}\,A_0 \;\mathrel{\mathcal{R}}\; B_1 \mid B'_0 \mid {!}\,B_0 \;\equiv\; B_1 \mid {!}\,B_0 \;=\; B_1 \mid B_2. \qquad \square$$

**Lemma 3 (Strong barbed bisimulation).** The restriction of $\mathcal{R}$ to closed processes is a (strong, hence weak) barbed bisimulation.

*Proof.* Let $A, B$ be closed with $(A, B) \in \mathcal{R}$. Symmetry holds because $\mathcal{R}$ is symmetric.
- *Single-step reduction simulation:* By structural inversion on the reduction rules of Table 2.2 (p. 7 of the *LMCS* `4(3:4)` VoR PDF), if $A \to A'$ then one of five cases holds (we induct on the nesting depth of `Red-Amb`):
  1. `Red-Open`: $A \equiv R_0 \mid \mathrm{open}\ m.\,A_1 \mid m[A_2]$ and $A' \equiv R_0 \mid A_1 \mid A_2$. Apply Lemma 2(b) then Lemma 2(a) to get $B \equiv B_0 \mid \mathrm{open}\ m.\,B_1 \mid m[B_2]$ with $(R_0, B_0), (A_1, B_1), (A_2, B_2) \in \mathcal{R}$. Then $B \to B_0 \mid B_1 \mid B_2$ and $(A', B_0 \mid B_1 \mid B_2) \in \mathcal{R}$.
  2. `Red-In`: $A \equiv R_0 \mid m[\mathrm{in}\ k.\,A_1 \mid A_2] \mid k[A_3]$ and $A' \equiv R_0 \mid k[m[A_1 \mid A_2] \mid A_3]$. Apply Lemma 2(a) twice to get $B \equiv B_0 \mid m[B_m] \mid k[B_3]$ with $(R_0, B_0), (\mathrm{in}\ k.\,A_1 \mid A_2, B_m), (A_3, B_3) \in \mathcal{R}$. Apply Lemma 2(d) to $(\mathrm{in}\ k.\,A_1 \mid A_2, B_m)$ to get $B_m \equiv \mathrm{in}\ k.\,B_1 \mid B_2$ with $(A_1 \mid A_2,\, B_1 \mid B_2) \in \mathcal{R}$. Then $B \to B_0 \mid k[m[B_1 \mid B_2] \mid B_3]$ and $(A', B_0 \mid k[m[B_1 \mid B_2] \mid B_3]) \in \mathcal{R}$.
  3. `Red-Out`: $A \equiv R_0 \mid m[k[\mathrm{out}\ m.\,A_1 \mid A_2] \mid A_3]$ and $A' \equiv R_0 \mid k[A_1 \mid A_2] \mid m[A_3]$. Apply Lemma 2(a) twice and Lemma 2(c) to get $B \equiv B_0 \mid m[k[\mathrm{out}\ m.\,B_1 \mid B_2] \mid B_3] \to B_0 \mid k[B_1 \mid B_2] \mid m[B_3]$, related to $A'$ in $\mathcal{R}$.
  4. `Red-Com`: $A \equiv R_0 \mid \{m\} \mid (x)A_1$ and $A' \equiv R_0 \mid A_1\{m/x\}$. Apply Lemma 2(e) and Lemma 2(f) to get $B \equiv B_0 \mid \{m\} \mid (x)B_1 \to B_0 \mid B_1\{m/x\}$, related to $A'$ in $\mathcal{R}$.
  5. `Red-Amb`: $A \equiv R_0 \mid m[A_1]$, $A' \equiv R_0 \mid m[A'_1]$ with $A_1 \to A'_1$. Apply Lemma 2(a) to get $B \equiv B_0 \mid m[B_1]$ with $(R_0, B_0), (A_1, B_1) \in \mathcal{R}$. By IH, $B_1 \to B'_1$ with $(A'_1, B'_1) \in \mathcal{R}$, so $B \to B_0 \mid m[B'_1]$ with $(A', B_0 \mid m[B'_1]) \in \mathcal{R}$.
  By induction on step count, whenever $A \Rightarrow A'$ there exists $B'$ with $B \Rightarrow B'$ and $(A', B') \in \mathcal{R}$.
- *Barbs:* Suppose $A \Downarrow_m$, so $A \Rightarrow m[A_1] \mid A_2$. By simulation, $B \Rightarrow B'$ with $(m[A_1] \mid A_2, B') \in \mathcal{R}$. By Lemma 2(a), $B' \equiv m[B_1] \mid B_2$, so $B \Downarrow_m$. The converse follows by symmetry. $\square$

**Corollary 4.** $P \approx Q$.
*Proof.* For every closing context $C$, $(C\{|P|\}, C\{|Q|\}) \in \mathcal{R}$ by *(Gen)*, *(Refl)*, and *(Cong)*. By Lemma 3, $C\{|P|\} \mathrel{\dot{\approx}} C\{|Q|\}$. By Definition 2.3 (p. 7), $P \approx Q$. $\square$

---

## 2. Proof that $P \neq_L Q$

Let $\mathbf{1comp} \stackrel{\mathrm{def}}{=} \neg(\neg\mathbf{0} \mid \neg\mathbf{0}) \wedge \neg\mathbf{0}$ (a closed formula of AL, Definition 2.4, p. 8).
- $P = \mathrm{in}\ n.\,{!}\,\mathrm{in}\ n.\,0$ is prime, so $\mathrm{Rep}(P) = \emptyset$, $\mathrm{Lin}(P) = \{[P]_\equiv\}$. Hence $P \not\equiv 0$ (so $P \models \neg\mathbf{0}$), and whenever $P \equiv P_1 \mid P_2$, by Lemma 1(1) one of $P_1, P_2$ has $(\emptyset, \emptyset)$ and is therefore $\equiv 0$ (so $P \not\models \neg\mathbf{0} \mid \neg\mathbf{0}$). Thus $P \models \mathbf{1comp}$.
- $Q = {!}\,\mathrm{in}\ n.\,0 \equiv \mathrm{in}\ n.\,0 \mid {!}\,\mathrm{in}\ n.\,0$. Both $\mathrm{in}\ n.\,0$ and ${!}\,\mathrm{in}\ n.\,0$ have nonempty $(\mathrm{Rep}, \mathrm{Lin})$, so neither is $\equiv 0$. Thus $Q \models \neg\mathbf{0} \mid \neg\mathbf{0}$, so $Q \not\models \mathbf{1comp}$.

Therefore $P \neq_L Q$. (Equivalently, $P \not\simeq_{\mathrm{int}} Q$ by clause (1)–(2) of Definition 3.2 and Corollary 4.20.) $\square$

---

## 3. Proof that $(P, Q) \notin \mathcal{E}$

Define two functions $H, T : \mathrm{MA} \to \{0, 1\}$ by structural induction on (open or closed) `MA` processes:
$$H(0) = H(\{\eta\}) = 0, \quad H(\mathrm{cap}.\,A) = H(\eta[A]) = 1, \quad H((x)A) = H({!}\,A) = H(A), \quad H(A \mid B) = \max(H(A), H(B));$$
$$T(0) = T(\{\eta\}) = T(\mathrm{cap}.\,A) = T(\eta[A]) = T((x)A) = 0, \quad T(A \mid B) = \max(T(A), T(B)), \quad T({!}\,A) = H(A).$$

Clearly $T(A) \le H(A)$ for every process $A$ (by structural induction: base $0 \le 0$; $\mathrm{cap}.$, $\eta[\,\cdot\,]$ give $0 \le 1$; $(x)$ gives $0 \le H(A)$; $\mid$ preserves $\le$; ${!}$ gives $H(A) \le H(A)$). Also $H(A\{a/x\}) = H(A)$ and $T(A\{a/x\}) = T(A)$ for all names $a$ and variables $x$.

Define $A \sim_{HT} B \iff (H(A), T(A)) = (H(B), T(B))$.

**Lemma 5.** $\sim_{HT}$ is a congruence on `MA` containing $\equiv$.
*Proof.* For every constructor, $(H, T)$ depends solely on the $(H, T)$ values of its immediate subterms, so $\sim_{HT}$ is an equivalence relation closed under all constructors. Checking the 7 axioms of $\equiv$ (using $T(A) \le H(A)$):
- $A \mid 0 \equiv A$: $(\max(H(A), 0), \max(T(A), 0)) = (H(A), T(A))$.
- AC of $\mid$: $\max$ is associative and commutative.
- ${!}A \equiv {!}A \mid A$: $(\max(H(A), H(A)), \max(H(A), T(A))) = (H(A), H(A))$ since $T(A) \le H(A)$.
- ${!}0 \equiv 0$: $(0, 0) = (0, 0)$.
- ${!}(A \mid B) \equiv {!}A \mid {!}B$: both give $(\max(H(A), H(B)), \max(H(A), H(B)))$.
- ${!}{!}A \equiv {!}A$: both give $(H(A), H(A))$. $\square$

**Lemma 6.** $\sim_{HT}$ contains the three schemata `(1)–(3)` and all finite capability and input distribution laws from `[22]`.
*Proof.*
- `(1)` $\mathrm{in}\ m.\,\mathrm{in}\ m.\,0$ and $\mathrm{in}\ m.\,0 \mid \mathrm{in}\ m.\,0$: both have $(H, T) = (1, 0)$.
- `(2)` $(x)\,(y)\,0$ and $(x)\,0 \mid (y)\,0$: both have $(H, T) = (0, 0)$.
- `(3)` $(x)\,\{x\}$ and $0$: both have $(H, T) = (0, 0)$.
- Capability distribution $M.(R \mid (M.R)^k)$ and $(M.R)^{k+1}$ ($k \ge 1$): both have $(H, T) = (1, 0)$.
- Input distribution $(x)(R \mid ((x)R)^k)$ and $((x)R)^{k+1}$ ($k \ge 1$): LHS has $(H, T) = (\max(H(R), H(R)), 0) = (H(R), 0)$; RHS has $(\max_{i=1}^{k+1} H(R), \max_{i=1}^{k+1} 0) = (H(R), 0)$.
- Eta law $(x)((x)R \mid \{x\})$ and $(x)R$: both have $(H, T) = (H(R), 0)$. $\square$

**Lemma 7.** For all closed `MA` processes $A, B$, $A =_L B \implies A \sim_{HT} B$.
*Proof.* By Corollary 4.20 (p. 26), $=_L \;=\; \simeq_{\mathrm{int}}$. We first prove $A \simeq_{\mathrm{int}} B \implies H(A) = H(B)$. By symmetry it suffices to show that for all closed $A, B$ with $A \simeq_{\mathrm{int}} B$ and $H(A) = 0$, we have $H(B) = 0$.

Notice that the $\eta$-rewrite rule $(x)((x)R \mid \{x\}) \to_\eta (x)R$ preserves $H$ (Lemma 6), preserves $\simeq_{\mathrm{int}}$ (Lemma 3.10), and preserves $\mathrm{sd}$ (Definition 3.20). Thus we may replace $A, B$ by their unique $\eta$-normal forms (Lemma 3.7) and prove the claim by induction on $\mathrm{sd}(A) \in \mathbb{N}$ (and, at equal $\mathrm{sd}(A)$, structural induction on $A$).

Since $H(A) = 0$, $A$ has no $\mathrm{cap}.$ or $m[\,\cdot\,]$ subterm. Consider the top constructor of $A$ (using Lemma 4.8, p. 21):
- $A = 0$: $B \equiv 0$, so $H(B) = 0$.
- $A = \{m\}$: $B \equiv \{m\}$, so $H(B) = 0$.
- $A = A_1 \mid A_2$: $B \equiv B_1 \mid B_2$ with $A_i \simeq_{\mathrm{int}} B_i$, $H(A_i) = 0$, and $\mathrm{sd}(A_i) \le \mathrm{sd}(A)$. By IH, $H(B_i) = 0$, so $H(B) = 0$.
- $A = {!}\,A_1$: $B \equiv \prod_{i=1}^r {!}\,B_i \mid \prod_{i=r+1}^s B_i$ ($r \ge 1$) with $A_1 \simeq_{\mathrm{int}} B_i$, $H(A_1) = 0$, and $\mathrm{sd}(A_1) = \mathrm{sd}(A)$. By IH, $H(B_i) = 0$ for all $i$, so $H(B) = 0$.
- $A = (x)A_1$: by Lemma 4.8(7), $B \equiv (x)B_1$ and for a fresh name $m \notin \mathrm{fn}(A) \cup \mathrm{fn}(B)$, there exists $A'$ with $A \mid \{m\} \Rightarrow A' \simeq_{\mathrm{int}} B_1\{m/x\}$.
  - We claim $A \mid \{m\} \Rightarrow A'$ cannot have $0$ steps. Otherwise $B_1\{m/x\} \simeq_{\mathrm{int}} (x)A_1 \mid \{m\}$. By Lemma 4.8(3),(6), $B_1\{m/x\} \equiv B_2 \mid \{m\}$ with $B_2 \simeq_{\mathrm{int}} (x)A_1$, and by Lemma 4.8(7), $B_2 \equiv (x)B'_2$. Since $m \notin \mathrm{fn}((x)A_1)$ (by Lemma 4.8(7)) and $B_2 \simeq_{\mathrm{int}} (x)A_1$ (hence $B_2 =_L (x)A_1$), the free-name formula $\text{\textcopyright}m$ (p. 25, Section 4.3 / `expressiveness.tex:259–262`) forces $m \notin \mathrm{fn}((x)B'_2)$. Since $m \notin \mathrm{fn}(B)$, the message $\{m\}$ in $B_1\{m/x\}$ must arise from $\{x\}$ in $B_1$; substituting $x$ back for $m$ (capture-free because $m$ does not occur under a binder $(x)$ in $B_1\{m/x\}$) yields $B_1 \equiv (x)B'_2 \mid \{x\}$ with $x \notin \mathrm{fn}((x)B'_2)$ (up to $\alpha$-renaming the bound variable of $B'_2$ away from $x$), contradicting that $B = (x)B_1$ is $\eta$-normal.
  - Thus $A \mid \{m\} \to A'' \Rightarrow A'$ takes at least one step. Since $A = (x)A_1$ is prime and not an ambient, by inversion on Table 2.2 (p. 7) the unique first step is `Red-Com`: $A'' \equiv A_1\{m/x\}$.
  - Since $H(A \mid \{m\}) = 0$, no $\mathrm{cap}.$ or $m[\,\cdot\,]$ appears anywhere in $A \mid \{m\}$; every reduction step from a $H = 0$ process is `Red-Com`, which only removes a message/abstraction and substitutes names, so $H$ remains $0$ along $A \mid \{m\} \Rightarrow A'$. Hence $H(A') = 0$.
  - By Lemma 4.1(2) and Definition 3.20, since $A$ is $\eta$-normal, $\mathrm{sd}(A') \le \mathrm{sd}(A_1\{m/x\}) = \mathrm{sd}(A_1) = \mathrm{sd}(A) - 1 < \mathrm{sd}(A)$.
  - By IH (after $\eta$-normalizing $A'$ and $B_1\{m/x\}$, which preserves $H$, $\simeq_{\mathrm{int}}$, and $\mathrm{sd}$), $H(B_1\{m/x\}) = 0$. Thus $H(B) = H((x)B_1) = H(B_1) = H(B_1\{m/x\}) = 0$.

Now we prove $A \simeq_{\mathrm{int}} B \implies T(A) = T(B)$. By symmetry it suffices to show $T(A) = 1 \implies T(B) = 1$. If $T(A) = 1$, then by structural induction on $A$ (using $T(\mathrm{cap}.) = T(m[\,\cdot\,]) = T((x)) = T(\{m\}) = T(0) = 0$ and $T({!}\,A_1) = H(A_1)$), there exist $A_1, A_2$ such that $A \equiv {!}\,A_1 \mid A_2$ and $H(A_1) = 1$. By Lemma 4.8(3), $B \equiv B_1 \mid B_2$ with ${!}\,A_1 \simeq_{\mathrm{int}} B_1$. By Lemma 4.8(4), $B_1 \equiv \prod_{i=1}^r {!}\,C_i \mid \prod_{i=r+1}^s C_i$ with $r \ge 1$ and $A_1 \simeq_{\mathrm{int}} C_1$. By the $H$-invariance just proved, $H(C_1) = H(A_1) = 1$. Since $r \ge 1$, $T(B) \ge T({!}\,C_1) = H(C_1) = 1$, so $T(B) = 1$. $\square$

*(For open processes, $A =_L^o B$ is defined by closing substitutions, which preserve $(H, T)$, so $\sim_{HT}$ contains $=_L$ on open processes as well.)*

**Corollary 8.** $(P, Q) \notin \mathcal{E}$.
*Proof.* By Lemmas 5, 6, and 7, $\sim_{HT}$ is a congruence containing $\equiv$, $=_L$, `(1)–(3)`, and all finite capability and input distribution laws. Since $\mathcal{E}$ is the smallest such congruence, $\mathcal{E} \subseteq \sim_{HT}$. However,
$$(H(P), T(P)) = (H(\mathrm{in}\ n.\,{!}\,\mathrm{in}\ n.\,0),\, T(\mathrm{in}\ n.\,{!}\,\mathrm{in}\ n.\,0)) = (1, 0),$$
$$(H(Q), T(Q)) = (H({!}\,\mathrm{in}\ n.\,0),\, T({!}\,\mathrm{in}\ n.\,0)) = (1, 1).$$
Thus $(P, Q) \notin \sim_{HT}$, hence $(P, Q) \notin \mathcal{E}$. $\square$

---

## 4. Verification Summary

[verify.py](verify.py) (zero floats, pure exact AST/integer checks) verifies:
- Canonical `td`-stratified `≡` normal form `(Rep, Lin)` and all 7 axioms of `≡`;
- Exact `(H, T)` congruence algebra on all reachable pairs `{(0,0), (1,0), (1,1)}` (checking `T ≤ H`, all constructors including `!`, all 7 `≡` axioms, `η`-law, `(1)–(3)`, and finite capability/input distribution laws for `k = 1..4` across representative `R`);
- Separation `(H(P), T(P)) = (1, 0) != (1, 1) = (H(Q), T(Q))`;
- `P |= 1comp` vs `Q |= ¬1comp` (witnessing `P ≠_L Q`);
- Exact bounded state-space strong barbed bisimulation checks for `C[P]` vs `C[Q]` across a suite of closing contexts exercising `m[_]`, `n[_]`, `open`, `in`, `out`, `{a}`, `(x)`, and `!`.
