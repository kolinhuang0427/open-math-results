# `para-NP`-Completeness of `mSAT` Parameterised by `splits` (and `splits + arity`) in Propositional Dependence Logic (arXiv:1904.06107v2, Table 1)

- **Source:** Yasir Mahmood and Arne Meier, *Parametrised Complexity of Model Checking and Satisfiability in Propositional Dependence Logic*, `arXiv:1904.06107v2` (submitted `2019-04-12`, updated `2020-06-13`; *Annals of Mathematics and Artificial Intelligence* 2021, `doi:10.1007/s10472-021-09730-w`; *FoIKS 2020*, `doi:10.1007/978-3-030-39951-1_10`), Table 1 (`\splits` row, `\mSAT` column = `?`) and Conclusion (line 816: *"Here, we leave the cases for `splits` and `formulatw` open for further research."*). Age: **7.7 yr** (`arXiv:1904.06107v1`).
- **Explicit scope statement (`CHARTER.md` L15):**
  - **Settled completely here:** **`mSAT` parameterised by `splits`** is **`para-NP`-complete** (in fact, $\mathrm{NP}$-complete even for **`splits = 0`**, **dependence arity `= 2`**, **constant team size $m = 3$**, **zero negations**, and **zero literals** — hence also `para-NP`-complete parameterised by **`splits + arity`**, **`splits + team-size`**, and **`splits + arity + team-size`**, under both lax and strict semantics, explaining why the authors commented out the draft `FPT` row for `\arity + \splits` at `content.tex:139–142`!).
  - **Not settled here:** `mSAT` parameterised by `formulatw` (the other `?` entry in Table 1).

---

## 1. Definitions (verbatim from `1904.06107v2`, §2.1 & §4)

- A **team** $T$ over a finite variable set $\mathcal{X} \subset \mathrm{VAR}$ is a set of Boolean assignments $t : \mathcal{X} \to \{0, 1\}$.
- For a dependence atom $\mathrm{dep}(P; Q)$ ($P, Q \subseteq \mathcal{X}$ finite), $T \models \mathrm{dep}(P; Q)$ iff
  $$\forall t, t' \in T: \Bigl(\bigwedge_{p \in P} t(p) = t'(p)\Bigr) \implies \Bigl(\bigwedge_{q \in Q} t(q) = t'(q)\Bigr).$$
  The *arity* of $\mathrm{dep}(P; Q)$ is $|P|$ (here every atom has $|P| = 2$ and $|Q| = 1$).
- For conjunction, $T \models \varphi \land \psi \iff T \models \varphi$ and $T \models \psi$.
- The parameter **`splits`** counts the number of occurrences of the split-junction $\lor$ in $\Phi$.
- **$\mathrm{mSAT}$:** Given a $\mathrm{PDL}$-formula $\Phi$ and a unary integer $1^m$ with $m \ge 2$, decide whether there exists a team $T \subseteq \{0, 1\}^{\mathrm{Var}(\Phi)}$ of **exact size $|T| = m$** such that $T \models \Phi$. (Since $\mathrm{splits}(\Phi) = 0$ contains no $\lor$, lax and strict semantics coincide identically.)

---

## 2. Main Theorem

**Theorem 1.** *$\mathrm{mSAT}$ for propositional dependence logic is $\mathrm{NP}$-complete even when restricted to split-free formulas ($\mathrm{splits}(\Phi) = 0$) of dependence arity $2$ (with no $\lor$, no negations, and no propositional literals) and fixed team size $m = 3$. Consequently, $\mathrm{mSAT}$ parameterised by $\mathrm{splits}$ (and even by $\mathrm{splits} + \mathrm{arity}$, $\mathrm{splits} + m$, or $\mathrm{splits} + \mathrm{arity} + m$) is $\mathrm{para}\text{-}\mathrm{NP}$-complete.*

---

## 3. Proof

**Membership in $\mathrm{NP}$.** Given $(\Phi, 1^m)$ with $\mathrm{splits}(\Phi) = 0$ (and in general for arbitrary $\Phi \in \mathrm{PDL}$), nondeterministically guess a set $T$ of $m$ pairwise distinct assignments on $\mathrm{Var}(\Phi)$ (total size $O(m \cdot |\mathrm{Var}(\Phi)|)$, polynomial in $|\Phi| + m$ since $m$ is given in unary), and verify $T \models \Phi$ (for $\mathrm{splits}(\Phi) = 0$, directly check all literals and $\mathrm{dep}(P; Q)$ atoms across all $\binom{m}{2}$ pairs in $O(m^2 |\Phi|)$ time; for general $\Phi$, model checking $\mathrm{PDL}$ is in $\mathrm{NP}$ per `1904.06107v2` §3, so guessing both $T$ and the $\mathrm{MC}$ witness gives $\mathrm{mSAT} \in \mathrm{NP}$). Thus $\mathrm{mSAT}$ parameterised by $\mathrm{splits}$ (or any superset) lies in $\mathrm{para}\text{-}\mathrm{NP}$.

**$\mathrm{NP}$-hardness of the $\mathrm{splits} = 0$ slice (reduction from Graph $3$-Colouring).**
Let $G = (V, E)$ be an undirected simple graph. Remove any isolated vertices (which can be coloured arbitrarily); if $E = \emptyset$, output a fixed trivial YES-instance (e.g., $\Phi = \mathrm{dep}(a_0, a_1; a_2)$, $m = 3$). Assume now $E \neq \emptyset$ and every $v \in V$ is incident to at least one edge in $E$ (so $|V| \ge 2$).

Introduce three fresh anchor variables $a_0, a_1, a_2 \notin V$, and set $\mathcal{X} := V \cup \{a_0, a_1, a_2\}$. Define the split-free, arity-$2$, negation-free, literal-free $\mathrm{PDL}$-formula
$$\Phi_G \;:=\; \bigwedge_{\substack{0 \le i < j \le 2 \\ z \in \mathcal{X} \setminus \{a_i, a_j\}}} \mathrm{dep}(\{a_i, a_j\}; z) \;\;\land\;\; \bigwedge_{\substack{\{u, v\} \in E \\ i \in \{0, 1, 2\}}} \mathrm{dep}(\{u, v\}; a_i),$$
and set $m := 3$ (unary input $111$). Note that $\Phi_G$ has $3(|\mathcal{X}| - 2) + 3|E| = 3(|V| + |E| + 1)$ dependence atoms, each of arity $2$ (left-hand side size $2$, right-hand side size $1$), and zero $\lor$ operators ($\mathrm{splits}(\Phi_G) = 0$). Clearly $(\Phi_G, 1^3)$ is constructed in polynomial time.

*(Helper observation on $3$-row Boolean columns.)* Let $T = \{t_0, t_1, t_2\} \subseteq \{0, 1\}^{\mathcal{X}}$ be any team of size $3$ (so $t_0, t_1, t_2$ are pairwise distinct). Say a variable $x \in \mathcal{X}$ *separates* a pair $\{r, r'\} \subset \{0, 1, 2\}$ ($r \neq r'$) if $t_r(x) \neq t_{r'}(x)$. Because $t_0(x), t_1(x), t_2(x) \in \{0, 1\}$, by the pigeonhole principle a variable $x$ is either:
- *constant* on $T$ (separating $0$ pairs), or
- *non-constant* on $T$, in which case there is a **unique** index $\mathrm{idx}(x) \in \{0, 1, 2\}$ whose value differs from the other two (so $t_{\mathrm{idx}(x)}(x) \neq t_r(x) = t_{r'}(x)$, where $\{\mathrm{idx}(x), r, r'\} = \{0, 1, 2\}$, and $x$ separates precisely the two pairs containing $\mathrm{idx}(x)$).

In particular, two variables $x, y \in \mathcal{X}$ jointly separate all three pairs $\{\{0, 1\}, \{0, 2\}, \{1, 2\}\}$ (equivalently, the three pairs $(t_r(x), t_r(y))$ for $r = 0, 1, 2$ are pairwise distinct) **if and only if** both $x$ and $y$ are non-constant and $\mathrm{idx}(x) \neq \mathrm{idx}(y)$. (Indeed, if either is constant then at most $2$ pairs are separated; if both are non-constant with $\mathrm{idx}(x) = \mathrm{idx}(y) = k$, then the pair $\{0, 1, 2\} \setminus \{k\}$ is separated by neither; if both are non-constant with $\mathrm{idx}(x) \neq \mathrm{idx}(y)$, then $\{0, 1, 2\} = \{\mathrm{idx}(x), \mathrm{idx}(y), s\}$ and every pair contains at least one of $\mathrm{idx}(x), \mathrm{idx}(y)$.)

**($\Rightarrow$) Proper $3$-colouring $\implies$ $(\Phi_G, 1^3) \in \mathrm{mSAT}$.**
Let $c : V \to \{0, 1, 2\}$ be a proper $3$-colouring of $G$. Define $T = \{t_0, t_1, t_2\} \subseteq \{0, 1\}^{\mathcal{X}}$ by setting, for each $r \in \{0, 1, 2\}$:
$$t_r(a_i) := \begin{cases} 1 & \text{if } i = r, \\ 0 & \text{if } i \neq r \end{cases} \quad (i \in \{0, 1, 2\}), \qquad t_r(v) := \begin{cases} 1 & \text{if } c(v) = r, \\ 0 & \text{if } c(v) \neq r \end{cases} \quad (v \in V).$$
Then every $a_i$ is non-constant with $\mathrm{idx}(a_i) = i$, and every $v \in V$ is non-constant with $\mathrm{idx}(v) = c(v)$.
- For $r \neq r'$, $t_r(a_r) = 1 \neq 0 = t_{r'}(a_r)$, so $t_0, t_1, t_2$ are pairwise distinct and $|T| = 3$.
- For every $0 \le i < j \le 2$, $\mathrm{idx}(a_i) = i \neq j = \mathrm{idx}(a_j)$, so $(t_r(a_i), t_r(a_j))$ are pairwise distinct across $r \in \{0, 1, 2\}$; hence every atom $\mathrm{dep}(\{a_i, a_j\}; z)$ holds vacuously.
- For every edge $\{u, v\} \in E$, since $c$ is proper, $\mathrm{idx}(u) = c(u) \neq c(v) = \mathrm{idx}(v)$, so $(t_r(u), t_r(v))$ are pairwise distinct across $r \in \{0, 1, 2\}$; hence every atom $\mathrm{dep}(\{u, v\}; a_i)$ holds vacuously.
Therefore $T \models \Phi_G$ and $|T| = 3$.

**($\Leftarrow$) $(\Phi_G, 1^3) \in \mathrm{mSAT}$ $\implies$ proper $3$-colouring.**
Suppose $T = \{t_0, t_1, t_2\} \subseteq \{0, 1\}^{\mathcal{X}}$ has $|T| = 3$ and $T \models \Phi_G$.
1. *Anchor separation:* Fix any $0 \le i < j \le 2$. If $(t_r(a_i), t_r(a_j)) = (t_{r'}(a_i), t_{r'}(a_j))$ for some distinct $r, r' \in \{0, 1, 2\}$, then the atoms $\mathrm{dep}(\{a_i, a_j\}; z)$ force $t_r(z) = t_{r'}(z)$ for every $z \in \mathcal{X} \setminus \{a_i, a_j\}$, yielding $t_r = t_{r'}$ on all of $\mathcal{X}$, contradicting $|T| = 3$. Hence $\{a_i, a_j\}$ jointly separates all three pairs of rows. By the helper observation, $a_0, a_1, a_2$ are all non-constant and $\mathrm{idx}(a_0), \mathrm{idx}(a_1), \mathrm{idx}(a_2)$ are pairwise distinct, so $\{\mathrm{idx}(a_0), \mathrm{idx}(a_1), \mathrm{idx}(a_2)\} = \{0, 1, 2\}$.
2. *Edge separation and colouring:* Let $\{u, v\} \in E$ be any edge. If $(t_r(u), t_r(v)) = (t_{r'}(u), t_{r'}(v))$ for some distinct $r, r' \in \{0, 1, 2\}$, then the atoms $\mathrm{dep}(\{u, v\}; a_i)$ force $t_r(a_i) = t_{r'}(a_i)$ for all $i \in \{0, 1, 2\}$. However, by Step 1 there is a unique $i^* \in \{0, 1, 2\}$ with $\mathrm{idx}(a_{i^*}) = r$, and for this $i^*$ we have $t_r(a_{i^*}) \neq t_{r'}(a_{i^*})$, a contradiction. Therefore $\{u, v\}$ jointly separates all three pairs of rows, so by the helper observation both $u$ and $v$ are non-constant and $\mathrm{idx}(u) \neq \mathrm{idx}(v)$.

Since every vertex $v \in V$ belongs to at least one edge in $E$, the map $c(v) := \mathrm{idx}(v) \in \{0, 1, 2\}$ is well-defined on all of $V$ and satisfies $c(u) \neq c(v)$ for every $\{u, v\} \in E$. Thus $G$ is $3$-colourable. $\square$

*(Remark: Note that this also establishes $\mathrm{para}\text{-}\mathrm{NP}$-completeness for $\mathrm{splits} + \mathrm{arity}$ with slice $(\mathrm{splits} = 0, \mathrm{arity} = 2)$, and for $\mathrm{splits} + \mathrm{team\text{-}size}$ with slice $(\mathrm{splits} = 0, m = 3)$.)*
