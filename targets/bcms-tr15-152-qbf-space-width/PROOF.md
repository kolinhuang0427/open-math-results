# Proof: Space–Width Failures for `QU-Res` and `LD-Q-Res` vs. Positive Bound for `∀Exp+Res`

**Source problem:** Olaf Beyersdorff, Leroy Chew, Meena Mahajan, and Anil Shukla, *Are Short Proofs Narrow? QBF Resolution is not Simple.*, `ECCC TR15-152` (September 16, 2015), §7, p. 20 (*STACS 2016*, *ACM TOCL* 19(1):1:1–1:26, 2018):
> *"For further research it will also be interesting whether size-width or space-width relations apply to any of the stronger QBF resolution systems `QU-Res` [27], `LD-Q-Res` [2], or `IRM-calc` [9]. However, we conjecture that the negative picture also prevails for these systems."*

This note resolves the **space–width** question for **`QU-Res`** (both dag-like on $O(n)$ variables and tree-like on $O(n^2)$ variables), **`LD-Q-Res`** (both tree-like and dag-like, under the exact `L∃R` rule of `TR15-059` Fig. 1 / `TR18-025` §2.3), and **dag-like `∀Exp+Res`** (where the classical Atserias–Dalmau bound *holds*!). All proofs are 100% self-contained. *(We explicitly do **not** resolve `IRM-calc`, dag-like `LD-Q-Res` size-width on $O(n)$ variables, dag-like `∀Exp+Res`/`IR-calc` size-width, or the permissive `z^*`-in-both-premises variant of `LD-Q-Res` noted in the Remark.)*

---

## Preliminaries (matching `TR15-152` §§2–3)

For a closed prenex QBF $\Phi = Q \cdot \varphi$ with CNF matrix $\varphi$:
- The **existential width** $w_\exists(C)$ of a clause $C$ is the number of existential literals in $C$; $w_\exists(\Phi) := \max_{C \in \varphi} w_\exists(C)$, and $w_\exists(S\;\Phi) := \min_\pi \max_{C \in \pi} w_\exists(C)$ over all $S$-refutations $\pi$ of $\Phi$.
- Following `TR15-152` Def. 1, a **space-oriented $S$-refutation** of clause space $k$ is a sequence $M_0, M_1, \dots, M_s$ of clause sets with $M_0 = \emptyset$, $\bot \in M_s$, $|M_i| \le k$ for all $i$, and each $M_{i+1}$ obtained from $M_i$ by: (1) *Erase* ($M_{i+1} = M_i \setminus \{C\}$), (2) *Axiom download* ($M_{i+1} = M_i \cup \{C\}$, $C \in \varphi$), or (3) *Inference* ($M_{i+1} \subseteq M_i \cup \{C\}$ where $C$ follows from premise(s) in $M_i$ by an inference rule of $S$; premises may be erased in the same step). In the **tree-like** version $S_T$, the premise(s) used in every inference step must be erased in that same step.
- **Rules of `QU-Res`:** axiom, existential or universal resolution $\frac{C_1 \cup \{v\}\;\; C_2 \cup \{\neg v\}}{C_1 \cup C_2}$ forbidding tautologous resolvents, and $\forall\text{-Red}$ $\frac{D \cup \{u\}}{D}$ when $u$ is universal and every existential variable in $D$ lies strictly left of $u$ in $Q$.
- **Rules of `LD-Q-Res` (exact rule of `TR15-059` Fig. 1, `TR18-025` §2.3, and *IPL* 2018 pp. 3–4):** axiom, $\forall\text{-Red}$ and $\forall\text{-Red}^*$ (removing $u$ or $u^*$ when every existential variable in $D$ lies strictly left of $u$), and **`L∃R`**:
  $$\frac{C_1 \cup U_1 \cup \{x\} \qquad C_2 \cup U_2 \cup \{\neg x\}}{C_1 \cup C_2 \cup U^*}$$
  where $x$ is existential, no variable appears with conflicting polarities or as a merged literal $z^*$ in both $C_1$ and $C_2$ (*"if $\ell_1 \in C_1, \ell_2 \in C_2, \mathrm{var}(\ell_1) = \mathrm{var}(\ell_2) = z$ then $\ell_1 = \ell_2 \ne z^*$."*), $U_1, U_2$ contain only universal literals with $\mathrm{var}(U_1) = \mathrm{var}(U_2)$ and $\mathrm{ind}(x) < \mathrm{ind}(u)$ for every $u \in \mathrm{var}(U_1)$, and $U^* = \{u^* : u \in \mathrm{var}(U_1)\}$.

---

## Theorem 1a (`QU-Res` dag-like space–width fails on $O(n)$ variables)

Let $\varphi'_n$ ($n \ge 1$) be the QBF of `TR15-152` Theorem 8 ($5n + 1$ variables, $w_\exists(\varphi'_n) = 3$):
$$\varphi'_n \;=\; \exists e_1 \forall u_1 \exists c_1 c_2 \;\dots\; \exists e_n \forall u_n \exists c_{2n-1} c_{2n} \;\exists x_0 \dots x_{2n}\;:\;$$
- **Block clauses (5):** for each $i \in [n]$, $(\neg e_i \lor c_{2i-1}),\; (\neg u_i \lor c_{2i-1}),\; (e_i \lor c_{2i}),\; (u_i \lor c_{2i})$.
- **Chain clauses (6):** $(\neg x_0),\; (x_{k-1} \lor \neg c_k \lor \neg x_k)$ for each $k \in [2n]$, and $(x_{2n})$.

Then:
1. $S(\mathrm{QU\text{-}Res}\;\varphi'_n) \le S(\mathrm{Q\text{-}Res}\;\varphi'_n) \le 9n + 1$,
2. $\mathrm{Space}(\mathrm{QU\text{-}Res}\;\varphi'_n) \le \mathrm{Space}(\mathrm{Q\text{-}Res}\;\varphi'_n) \le 3$, and
3. $w_\exists(\mathrm{QU\text{-}Res}\;\varphi'_n) \ge n$.

*(In particular, no bound of the form $w_\exists(\mathrm{QU\text{-}Res}\; F) \le f(\mathrm{Space}(\mathrm{QU\text{-}Res}\; F), w_\exists(F))$ holds — even with $O(n)$ variables, where Ben-Sasson–Wigderson also fails exponentially, recovering `TR18-025` Prop. 3 without duplicating $u_i$!)*

### Proof of Theorem 1a

**Upper bounds (1)–(2).** Every step below is a valid `Q-Res` (hence `QU-Res`) step:
- *Phase 1 ($2n + 1$ inferences, peak space $2$):* Download $(\neg x_0)$. For $k = 1, \dots, 2n$, download $(x_{k-1} \lor \neg c_k \lor \neg x_k)$, resolve on $x_{k-1}$ and erase both premises, maintaining $\{\neg c_1, \dots, \neg c_k, \neg x_k\}$. Download $(x_{2n})$, resolve on $x_{2n}$ and erase both premises to obtain $D_n := \{\neg c_1, \dots, \neg c_{2n}\}$.
- *Phase 2 ($7$ inferences per block, peak space $3$):* For $i = n, n-1, \dots, 1$, starting with $M = \{D_i\}$ where $D_i = \{\neg c_1, \dots, \neg c_{2i}\}$:
  1. Download $(\neg u_i \lor c_{2i-1})$; resolve with $D_i$ on $c_{2i-1}$, keeping $D_i$ and erasing the axiom $\to t_1 = \{\neg c_1, \dots, \neg c_{2i-2}, \neg c_{2i}, \neg u_i\}$ (space $2$).
  2. Download $(e_i \lor c_{2i})$; resolve with $t_1$ on $c_{2i}$, erasing both $\to t_2 = \{\neg c_1, \dots, \neg c_{2i-2}, \neg u_i, e_i\}$ (space $3 \to 2$).
  3. Apply $\forall\text{-Red}(u_i)$ to $t_2$ (valid: $e_i$ and $c_1, \dots, c_{2i-2}$ lie strictly left of $u_i$), erasing $t_2 \to b_1 = \{\neg c_1, \dots, \neg c_{2i-2}, e_i\}$ (space $2$).
  4. Download $(u_i \lor c_{2i})$; resolve with $D_i$ on $c_{2i}$, erasing both $\to s_1 = \{\neg c_1, \dots, \neg c_{2i-2}, \neg c_{2i-1}, u_i\}$ (space $3 \to 2$).
  5. Download $(\neg e_i \lor c_{2i-1})$; resolve with $s_1$ on $c_{2i-1}$, erasing both $\to s_2 = \{\neg c_1, \dots, \neg c_{2i-2}, u_i, \neg e_i\}$ (space $3 \to 2$).
  6. Apply $\forall\text{-Red}(u_i)$ to $s_2$, erasing $s_2 \to b_2 = \{\neg c_1, \dots, \neg c_{2i-2}, \neg e_i\}$ (space $2$).
  7. Resolve $b_1$ and $b_2$ on $e_i$, erasing both $\to D_{i-1} = \{\neg c_1, \dots, \neg c_{2i-2}\}$ (space $1$).

At $i = 1$ we reach $D_0 = \bot$ in $(2n + 1) + 7n = 9n + 1$ inferences and exact peak clause space $3$ (reached at steps 2, 4, and 5 upon downloading the axiom before erasing both premises in the immediately following resolution step).

**Lower bound (3).** Let $\pi$ be any `QU-Res` refutation of $\varphi'_n$. Treating all variables (including $u_i$) as ordinary Boolean variables, the matrix `(5) ∧ (6)` is propositionally satisfiable via the explicit assignment
$$e_i = u_i = c_{2i-1} = 0,\qquad c_{2i} = 1 \quad (i \in [n]),\qquad x_0 = 0,\qquad x_1 = \dots = x_{2n} = 1$$
(indeed, $\neg e_i, \neg u_i$ satisfy the $c_{2i-1}$ clauses, $c_{2i}$ satisfies the $c_{2i}$ clauses, $\neg x_0$ and $x_{2n}$ are satisfied, and each $(x_{k-1} \lor \neg c_k \lor \neg x_k)$ is satisfied by $\neg c_{2i-1}$ when $k = 2i-1$ and by $x_{2i-1}$ when $k = 2i$). Since resolution alone is propositionally sound, $\pi$ must contain at least one $\forall\text{-Red}$ step. Let $D_j \to D_i$ be the **first** $\forall\text{-Red}$ step in $\pi$ (removing some $u_r$ or $\neg u_r$). Thus the sub-DAG $\pi_{D_j}$ rooted at $D_j$ uses only resolution steps (existential and universal), with no $\forall\text{-Red}$ steps.

Call a clause $D \in \pi_{D_j}$ **$x$-dependent** if $\pi_D$ contains at least one clause of (6), and **$x$-free** otherwise.

- **Lemma 1a.** Every $x$-free clause $E$ derivable from (5) alone by `QU-Res` resolution belongs to
  $$\bigcup_{i=1}^n \bigl\{\,\{\neg e_i, c_{2i-1}\},\; \{\neg u_i, c_{2i-1}\},\; \{e_i, c_{2i}\},\; \{u_i, c_{2i}\},\; \{c_{2i-1}, c_{2i}\}\,\bigr\}.$$
  *Proof.* Distinct blocks $i \ne i'$ share no variables. Within block $i$, $c_{2i-1}$ and $c_{2i}$ appear only positively, so the only possible resolutions are between $\{\neg e_i, c_{2i-1}\}$ and $\{e_i, c_{2i}\}$ on $e_i$, or between $\{\neg u_i, c_{2i-1}\}$ and $\{u_i, c_{2i}\}$ on $u_i$. Both yield $\{c_{2i-1}, c_{2i}\}$, which contains no $e_i, u_i$ and no negative $c$-literal, permitting no further resolutions. $\square$

- **Lemma 1b.** Define the literal-to-subset map $\sigma$ (as in `TR15-152` p. 13) into $2^{[2n]}$:
  $$\sigma(x_0) = \emptyset,\;\; \sigma(x_k) = [k],\;\; \sigma(\neg x_0) = [2n],\;\; \sigma(\neg x_k) = [2n] \setminus [k] \quad (k \in [2n]),$$
  $$\sigma(e_i) = \sigma(u_i) = \sigma(\neg c_{2i}) = \sigma(c_{2i-1}) = \{2i\}, \qquad \sigma(\neg e_i) = \sigma(\neg u_i) = \sigma(\neg c_{2i-1}) = \sigma(c_{2i}) = \{2i-1\} \quad (i \in [n]),$$
  and set $\sigma(D) := \bigcup_{\ell \in D} \sigma(\ell)$. Note $\sigma(v) \cap \sigma(\neg v) = \emptyset$ for every variable $v$. Then every $x$-dependent clause $D \in \pi_{D_j}$ satisfies $\sigma(D) = [2n]$.
  *Proof (induction on $\pi_{D_j}$).*
  - *Base:* $D$ is a clause of (6): $\sigma(\neg x_0) = [2n]$, $\sigma(x_{k-1} \lor \neg c_k \lor \neg x_k) = [k-1] \cup \{k\} \cup ([2n] \setminus [k]) = [2n]$, and $\sigma(x_{2n}) = [2n]$.
  - *Step 1:* $D = \mathrm{Res}_v(A, B)$ with both $A, B$ $x$-dependent (any $v$, existential or universal). By IH $\sigma(A) = \sigma(B) = [2n]$. Since $\sigma(v) \cap \sigma(\neg v) = \emptyset$, we have $\sigma(A \setminus \{v\}) \supseteq [2n] \setminus \sigma(v)$ and $\sigma(B \setminus \{\neg v\}) \supseteq [2n] \setminus \sigma(\neg v)$, whose union is $[2n]$.
  - *Step 2:* $D = \mathrm{Res}_v(A, B)$ with $A$ $x$-dependent ($\sigma(A) = [2n]$) and $B$ $x$-free. By Lemma 1a, the pivot literal $\ell \in B$ belongs to one of the five clauses of block $i$ for some $i \in [n]$: either $B$ is one of $\{\neg e_i, c_{2i-1}\}, \{\neg u_i, c_{2i-1}\}, \{e_i, c_{2i}\}, \{u_i, c_{2i}\}$ (with $\ell \in \{e_i, u_i, \neg e_i, \neg u_i\}$) or $B = \{c_{2i-1}, c_{2i}\}$ (with $\ell \in \{c_{2i-1}, c_{2i}\}$). In **every** case, the unique remaining literal $\ell' \in B \setminus \{\ell\}$ satisfies $\sigma(\ell') = \sigma(\neg \ell)$ (explicitly: $\sigma(c_{2i}) = \{2i-1\} = \sigma(\neg e_i) = \sigma(\neg u_i) = \sigma(\neg c_{2i-1})$ and $\sigma(c_{2i-1}) = \{2i\} = \sigma(e_i) = \sigma(u_i) = \sigma(\neg c_{2i})$). Therefore $\sigma(D) = \sigma(A \setminus \{\neg \ell\}) \cup \sigma(\ell') \supseteq ([2n] \setminus \sigma(\neg \ell)) \cup \sigma(\neg \ell) = [2n]$. $\square$

By Lemma 1a, no $x$-free clause contains an unblocked universal literal (each $u_i, \neg u_i$ is accompanied by $c_{2i}$ or $c_{2i-1}$). Hence $D_j$ is $x$-dependent, so $\sigma(D_j) = [2n]$. Because $D_j$ is $\forall$-reducible on $u_r$ and every $x_k$ lies strictly right of $u_r$, $D_j$ contains no $x$-variables. Every remaining literal has $|\sigma(\ell)| = 1$, so $|D_j| \ge 2n$. Because `QU-Res` forbids tautologies, $D_j$ contains at most $n$ universal literals (at most one polarity of each $u_1, \dots, u_n$), and hence at least $2n - n = n$ existential literals. Thus $w_\exists(\pi) \ge w_\exists(D_j) \ge n$. $\square$

---

## Theorem 1b (`QU-Res_T` tree-like space–width fails on $O(n^2)$ variables)

Let $\Phi'_n$ ($n \ge 1$) be the `TR18-025` Prop. 3 formula:
$$\Phi'_n = \exists x_{1,1}\dots x_{n,n}\, \forall z, z'\, \exists a_1\dots a_n\, b_1\dots b_n\, y_0\dots y_n\, p_0\dots p_n:$$
- $(C_{i,j}):\; (x_{i,j} \lor z \lor z' \lor a_i)$ and $(D_{i,j}):\; (\neg x_{i,j} \lor \neg z \lor \neg z' \lor b_j)$ for $i, j \in [n]$,
- $(\neg y_0),\; (y_{i-1} \lor \neg a_i \lor \neg y_i)$ ($i \in [n]$), $(y_n)$,
- $(\neg p_0),\; (p_{j-1} \lor \neg b_j \lor \neg p_j)$ ($j \in [n]$), $(p_n)$.

Then $w_\exists(\Phi'_n) = 3$, $S(\mathrm{QU\text{-}Res}_T\;\Phi'_n) \le 3n^2 + 5n + 3$, $\mathrm{Space}(\mathrm{QU\text{-}Res}_T\;\Phi'_n) \le 4$, and $w_\exists(\mathrm{QU\text{-}Res}\;\Phi'_n) \ge n$.

*Proof.* The tree-like `Q-Res` refutation maintains `cur_p = {¬p_{j-1}}` ($j = 1 \dots n$; carrying $\{\neg z, \neg z'\}$ from $j = 2$ onward, peak space $1$), downloads $P_j = \{p_{j-1}, \neg b_j, \neg p_j\}$ and resolves erasing both to hold `p_need = {¬b_j, ¬p_j}` (plus $\{\neg z, \neg z'\}$ for $j \ge 2$, space $1$). While holding `p_need`, it freshly derives $\{b_j, \neg z, \neg z'\}$ using at most $3$ additional slots (for $i = 1 \dots n$ chain $\neg y_0, Y_i, C_{i,j}$ to get $\{x_{1,j}, \dots, x_{n,j}, z, z'\}$; apply $\forall\text{-Red}(z)$ and $\forall\text{-Red}(z')$; resolve with $D_{i,j}$ for $i = 1 \dots n$ to get $\{b_j, \neg z, \neg z'\}$), then resolves with `p_need` on $b_j$ erasing both to obtain $\{\neg p_j, \neg z, \neg z'\}$. After $j = n$, resolve with $(p_n)$ and apply $\forall\text{-Red}(z), \forall\text{-Red}(z')$ to reach $\bot$. Every step erases both premises (strictly tree-like), peak clause space is $4$, and the exact inference count is $n(3n + 5) + 3 = 3n^2 + 5n + 3$.

For the lower bound, before the first $\forall\text{-Red}$ step $D_j \to D_i$, no resolution on $z$ or $z'$ is possible because every clause containing $z$ also contains $z'$ (and every clause containing $\neg z$ also contains $\neg z'$), so resolving on one creates a tautology on the other (and $\forall\text{-Red}$ has not yet removed either). Hence $\pi_{D_j}$ is a pure `Q-Res` derivation from $\Phi'_n$ (with $z, z'$ never resolved), so the exact $\sigma$-argument of `TR15-152` Thm. 7 (`p. 11`) yields $w_\exists(D_j) \ge n$. *(Explicitly: $\sigma(a_i) = [n]\setminus\{i\}, \sigma(\neg a_i) = \sigma(x_{i,j}) = \{i\}, \sigma(y_i) = [i], \sigma(\neg y_i) = [n]\setminus[i]$ when $z$ is reduced, symmetric for $b, p, \neg x$ when $\neg z$ is reduced.)* $\square$

---

## Theorem 2 (`LD-Q-Res` tree-like and dag-like space–width fails under `TR15-059` / `TR18-025` `L∃R`)

Define the closed QBF $\Phi'''_n$ ($n \ge 2$, $O(n^2)$ variables, $w_\exists(\Phi'''_n) = 3$) with prefix $\exists x_{1,1}\dots x_{n,n}\, \forall z\, \exists a_1\dots a_n\, b_1\dots b_n\, y_0\dots y_n\, p_0\dots p_n$:
- **$A$-clauses (all contain $z$):** $(x_{i,j} \lor z \lor a_i)$ ($i, j \in [n]$), $(\neg y_0 \lor z)$, $(y_{i-1} \lor \neg a_i \lor \neg y_i \lor z)$ ($i \in [n]$), $(y_n \lor z)$.
- **$B$-clauses (all contain $\neg z$):** $(\neg x_{i,j} \lor \neg z \lor b_j)$ ($i, j \in [n]$), $(\neg p_0 \lor \neg z)$, $(p_{j-1} \lor \neg b_j \lor \neg p_j \lor \neg z)$ ($j \in [n]$), $(p_n \lor \neg z)$.

Then under the exact `L∃R` rule of `TR15-059` Fig. 1 / `TR18-025` §2.3:
1. $S(\mathrm{LD\text{-}Q\text{-}Res}_T\;\Phi'''_n) \le S(\mathrm{Q\text{-}Res}_T\;\Phi'''_n) \le 3n^2 + 4n + 2$,
2. $\mathrm{Space}(\mathrm{LD\text{-}Q\text{-}Res}_T\;\Phi'''_n) \le \mathrm{Space}(\mathrm{Q\text{-}Res}_T\;\Phi'''_n) \le 4$, and
3. $w_\exists(\mathrm{LD\text{-}Q\text{-}Res}\;\Phi'''_n) \ge n$ (for general dag-like `LD-Q-Res` as well as tree-like!).

### Proof of Theorem 2

**Upper bounds (1)–(2).** Identical to Theorem 1b, keeping `z` on every `y`-clause and `¬z` on every `p`-clause (and no $z'$ to reduce): exact inference count $n(3n + 4) + 2 = 3n^2 + 4n + 2$, strictly tree-like (both premises erased at every inference), peak clause space $4$.

**Lower bound (3).** Let $\pi$ be any dag-like `LD-Q-Res` refutation of $\Phi'''_n$, and let $D_j \to D_i$ be the **first** $\forall\text{-Red}$ or $\forall\text{-Red}^*$ step in $\pi$. (Must exist because every axiom contains $z$ or $\neg z$, and `L∃R` never removes variable $z$.)
1. **Persistence of $z$:** Every axiom of $\Phi'''_n$ contains $z$ or $\neg z$, and `L∃R` only resolves on existential pivots (preserving variable $z$ as $z, \neg z$, or $z^*$). Hence every clause in $\pi_{D_j}$ contains a literal from $\{z, \neg z, z^*\}$.
2. **Monotonicity of $\{a, b, y, p\}$-literals past $z^*$:** Consider any `L∃R` step $D = \mathrm{L\exists R}_v(D_1, D_2)$ in $\pi_{D_j}$ where at least one premise contains $z^*$. By (1), the other premise also contains a literal of variable $z$ ($z, \neg z$, or $z^*$). Under the `L∃R` rule of `TR15-059` Fig. 1 / `TR18-025` §2.3 / *IPL* 2018 pp. 3–4 (*"if $\ell_1 \in C_1, \ell_2 \in C_2, \mathrm{var}(\ell_1) = \mathrm{var}(\ell_2) = z$ then $\ell_1 = \ell_2 \ne z^*$"*), $z^*$ cannot reside in $C_1$ or $C_2$; thus $z \in \mathrm{var}(U_1) = \mathrm{var}(U_2)$, which forces $\mathrm{ind}(v) < \mathrm{ind}(z)$. Therefore the pivot $v$ must be some $x_{i, j}$! Consequently, the set of $\{a, b, y, p\}$-literals in $D$ equals the **union** of the $\{a, b, y, p\}$-literals in $D_1$ and $D_2$, and $z^* \in D$.
3. **Pure-$z$ (or pure-$\neg z$) $\sigma$-bound:** Define $\sigma_A(a_i) = [n] \setminus \{i\}$, $\sigma_A(\neg a_i) = \sigma_A(x_{i,j}) = \{i\}$, $\sigma_A(y_0) = \emptyset$, $\sigma_A(\neg y_0) = [n]$, $\sigma_A(y_i) = [i]$, $\sigma_A(\neg y_i) = [n] \setminus [i]$, $\sigma_A(z) = \emptyset$ (and symmetrically $\sigma_B$ on $b, p, \neg x, \neg z$). Every $A$-axiom satisfies $\sigma_A = [n]$ and every $B$-axiom satisfies $\sigma_B = [n]$. Since $\sigma_A(v) \cap \sigma_A(\neg v) = \emptyset$ for every $a$- and $y$-variable $v$, and no $A$-axiom contains $\neg x_{i, j}$, any clause $C \in \pi_{D_j}$ with $z \in C$ is derived purely from $A$-axioms by `Q-Res` (it cannot descend from $z^*$ by (2), nor from a $\neg z$-clause without creating $z^*$), so $\sigma_A(C) = [n]$ and $C$ has no $\neg x$-literals. Symmetrically, any $C \in \pi_{D_j}$ with $\neg z \in C$ has $\sigma_B(C) = [n]$ and no positive $x$-literals.
4. **Conclusion:** Since $D_j$ is $\forall$-reducible on $z, \neg z$, or $z^*$, $D_j$ contains **no** $\{a, b, y, p\}$-literals.
   - If $z \in D_j$ (resp. $\neg z \in D_j$), then by (3) $\sigma_A(D_j) = [n]$ (resp. $\sigma_B(D_j) = [n]$) and $D_j$ contains only positive (resp. negative) $x_{i,j}$-literals, each with $|\sigma_A(x_{i,j})| = 1$, forcing $w_\exists(D_j) \ge n$.
   - If $z^* \in D_j$, trace backward inside $\pi_{D_j}$ to any minimal $z^*$-clause $C_0 = \mathrm{L\exists R}_{x_{i,j}}(A, B)$ (so $z \in A, \neg z \in B$, w.l.o.g.). By repeated application of (2)'s union property along the path from $C_0$ to $D_j$, **no** clause on this path — and neither premise $A$ nor $B$ — contains any $\{a, b, y, p\}$-literals! Therefore $A$ contains $z$, has $\sigma_A(A) = [n]$ by (3), and contains only positive $x_{i,j}$-literals, forcing $w_\exists(\pi) \ge w_\exists(A) \ge n$. $\square$

### Remark (Subtlety in `LD-Q-Res` definitions & `TR18-025` Proposition 4)

In the literature, some papers define `LD-Q-Res` with the **strictly more permissive** rule allowing an already-merged literal $z^*$ to appear in *both* premises ($z^* \in C_1 \cap C_2$) even when $\mathrm{ind}(\mathrm{pivot}) > \mathrm{ind}(z)$. Under that permissive rule, `TR18-025` / *IPL* 2018 Proposition 4's formula $\Phi''_n$ (and even $\Phi'''_n$ above!) admits an **explicit width-4, $O(n^2)$-size, tree-like refutation** for all $n \ge 2$! For $\Phi''_n$:
1. For each $i, j \in [n]$, derive $t_1 = \mathrm{Res}_{a_i}(Y_i, C_{i,j}) = \{y_{i-1}, \neg y_i, x_{i,j}, z\}$ ($w_\exists = 3$) and $t_2 = \mathrm{Res}_{b_j}(P_j, D_{i,j}) = \{p_{j-1}, \neg p_j, \neg x_{i,j}, \neg z\}$ ($w_\exists = 3$), then resolve on $x_{i,j}$ (left of $z$) to get $t_3(i, j) = \{y_{i-1}, \neg y_i, p_{j-1}, \neg p_j, z^*\}$ ($w_\exists = 4$).
2. For each $i$, chain $t_3(i, 1), \dots, t_3(i, n)$ on $p_1, \dots, p_{n-1}$ together with $(\neg p_0), (p_n)$ to derive $\{y_{i-1}, \neg y_i, z^*\}$ ($w_\exists \le 3$).
3. Chain $i = 1, \dots, n$ on $y_1, \dots, y_{n-1}$ with $(\neg y_0), (y_n)$ to derive $\{z^*\}$ ($w_\exists = 0$), and apply $\forall\text{-Red}^*(z^*) \to \bot$.

(The same width-4 pattern refutes $\Phi'''_n$ by absorbing $(\neg p_0 \lor \neg z), (p_n \lor \neg z)$ at $j = 1, n$ and $(\neg y_0 \lor z), (y_n \lor z)$ at $i = 1, n$ *before* introducing $z^*$; verified for $n = 2 \dots 12$ in `verify.py`.) Thus Theorem 2 holds specifically for the exact `TR15-059` Fig. 1 / `TR18-025` §2.3 `L∃R` rule referenced by `TR15-152`, and we explicitly flag the permissive `z^*`-in-both-premises rule as open.

---

## Theorem 3 (dag-like `∀Exp+Res` space–width holds unconditionally)

For every false closed prenex QBF $F$,
$$w(\forall\mathrm{Exp+Res}\; F) \;\le\; \mathrm{Space}(\forall\mathrm{Exp+Res}\; F) + w_\exists(F) - 1.$$

*(Self-contained proof via Atserias–Dalmau 2008, with zero dependence on the number of annotated variables!)*

*Proof.* Let $w_0 := w_\exists(F)$ and $k := \mathrm{Space}(\forall\mathrm{Exp+Res}\; F) \ge 1$. Let $M_0, M_1, \dots, M_s$ be a space-oriented dag-like `∀Exp+Res` refutation of $F$ with $|M_i| \le k$ for all $i$. Every axiom download introduces a purely propositional clause $C^\tau$ over annotated existential variables $V_{\mathrm{ann}}$, obtained by restricting $C \in F$ to its existential literals annotated by a total assignment $\tau$ to the universal variables occurring left of them; hence $|C^\tau| \le w_0$. Let $E \subseteq \mathrm{Exp}(F)$ be the **finite** set of all axioms downloaded in $M_0, \dots, M_s$. Then $M_0, \dots, M_s$ is a classical dag-like Resolution refutation of $E$ of clause space $\le k$.

Suppose for contradiction that $E$ has no classical Resolution refutation of width $\le k + w_0 - 1$. (In particular, $\bot \notin E$ and $w_0 \ge 1$ since $k \ge 1$.) For any partial assignment $\rho$ on $V_{\mathrm{ann}}$, write $C_\rho := \bigvee_{(v \mapsto b) \in \rho} (v \ne b)$ (width $|\mathrm{dom}(\rho)|$), and define $\mathcal{H}$ to be the set of all partial assignments $\rho$ with $|\mathrm{dom}(\rho)| \le k + w_0 - 1$ such that **no subclause $D \subseteq C_\rho$ has a classical Resolution derivation from $E$ of width $\le k + w_0 - 1$**. Then:
1. **$\emptyset \in \mathcal{H}$:** since $C_\emptyset = \bot$ has no derivation from $E$ of width $\le k + w_0 - 1$.
2. **Downward closure:** if $\rho \in \mathcal{H}$ and $\tau \subseteq \rho$, then $C_\tau \subseteq C_\rho$, so $\tau \in \mathcal{H}$.
3. **No falsified axiom:** if $\rho \in \mathcal{H}$ and $A \in E$, then $A \not\subseteq C_\rho$ (since $|A| \le w_0 \le k + w_0 - 1$ and $A$ is a width-$|A|$ axiom derivation), so $\rho$ does not falsify $A$.
4. **One-variable extension:** if $\rho \in \mathcal{H}$ has $|\mathrm{dom}(\rho)| \le k + w_0 - 2$ and $v \in V_{\mathrm{ann}} \setminus \mathrm{dom}(\rho)$, then at least one of $\rho \cup \{v \mapsto 0\}$ or $\rho \cup \{v \mapsto 1\}$ lies in $\mathcal{H}$. *(Otherwise $E$ derives $D_0 \subseteq C_\rho \lor v$ and $D_1 \subseteq C_\rho \lor \neg v$ in width $\le k + w_0 - 1$. If $v \notin D_0$ or $\neg v \notin D_1$, we already have a subclause of $C_\rho$; otherwise resolving $D_0$ and $D_1$ on $v$ produces $D \subseteq C_\rho$ of width $|D| \le |C_\rho| \le k + w_0 - 2 < k + w_0 - 1$, contradicting $\rho \in \mathcal{H}$.)*

We prove by induction on $i = 0, \dots, s$ that there exists $\rho_i \in \mathcal{H}$ with $|\mathrm{dom}(\rho_i)| \le |M_i| \le k$ that **satisfies every clause in $M_i$** (i.e., sets at least one literal of every $C \in M_i$ to $1$):
- *Base ($i = 0$):* $M_0 = \emptyset$; take $\rho_0 = \emptyset \in \mathcal{H}$ by (1).
- *Erase ($M_{i+1} = M_i \setminus \{C\}$):* take $\rho_{i+1} := \rho_i$ (restricting to one satisfied literal per clause in $M_{i+1}$ if desired to maintain $|\mathrm{dom}(\rho_{i+1})| \le |M_{i+1}|$, using (2)).
- *Inference ($M_{i+1} \subseteq M_i \cup \{C\}$):* since Resolution is sound, any assignment satisfying the premise(s) in $M_i$ automatically satisfies $C$, so $\rho_i$ satisfies every clause in $M_{i+1}$. Choose a sub-assignment $\rho_{i+1} \subseteq \rho_i$ picking one satisfied literal per clause of $M_{i+1}$; then $|\mathrm{dom}(\rho_{i+1})| \le |M_{i+1}| \le k$, and $\rho_{i+1} \in \mathcal{H}$ by (2).
- *Axiom download ($M_{i+1} = M_i \cup \{A\}$, $A \in E$, $|A| \le w_0$):* if $A \in M_i$ take $\rho_{i+1} = \rho_i$. Otherwise $|M_i| \le k - 1$, so $|\mathrm{dom}(\rho_i)| \le k - 1$. Starting from $\rho := \rho_i$, iterate through the at most $w_0$ variables of $A$ not yet in $\mathrm{dom}(\rho)$ and extend $\rho$ by property (4) — valid at every step because at most $w_0 - 1$ extensions occur prior to the last, so $|\mathrm{dom}(\rho)| \le (k - 1) + (w_0 - 1) = k + w_0 - 2$. The resulting $\rho' \in \mathcal{H}$ assigns every variable of $A$, so by (3) $\rho'$ satisfies $A$, and since $\rho_i \subseteq \rho'$, $\rho'$ still satisfies all of $M_i$. Selecting one satisfied literal per clause in $M_{i+1}$ yields $\rho_{i+1} \subseteq \rho'$ with $|\mathrm{dom}(\rho_{i+1})| \le |M_{i+1}| \le k$, and $\rho_{i+1} \in \mathcal{H}$ by (2).

At $i = s$, $\bot \in M_s$, contradicting that $\rho_s$ satisfies every clause in $M_s$. Hence $E$ has a classical Resolution refutation of width $\le k + w_0 - 1$, which is a valid dag-like `∀Exp+Res` refutation of $F$ of the same width. $\blacksquare$
