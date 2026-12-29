# Proof: A Single Binary Relation Suffices for Meta-Problem `NP`-Hardness

**Target:** Madelaine & Martin, *On the Complexity of the Model Checking Problem*, `arXiv:1210.6893` (*SIAM J. Comput.* 47(3):769–797, 2018, `doi:10.1137/140965715`), Section `sec:meta-problem` (`MMtetra.tex:3602`).

**Theorem.** *For the fixed signature $\sigma = \{R\}$ consisting of a single binary relation symbol (directed graphs with self-loops allowed):*
1. *On input a finite $\sigma$-structure $\mathcal{D} = (D, R)$, deciding whether $\{\exists, \forall, \wedge, \vee\}\text{-}\mathsf{FO}(\mathcal{D})$ is in $\mathsf{NP}$ (respectively, $\mathsf{NP}$-complete, in $\mathsf{coNP}$, $\mathsf{coNP}$-complete) is $\mathsf{NP}$-complete, and deciding whether it is $\mathsf{PSPACE}$-complete is $\mathsf{coNP}$-complete.*
2. *The four-way meta-problem returning $\mathsf{L}$, $\mathsf{NP}$-complete, $\mathsf{coNP}$-complete, or $\mathsf{PSPACE}$-complete is $\mathsf{NP}$-hard (and $\mathsf{coNP}$-hard).*

---

## 1. Preliminaries

For a finite digraph $\mathcal{D} = (D, R)$, a **shop** (surjective total hyper-operation) is a map $f : D \to 2^D \setminus \{\emptyset\}$ with $\bigcup_{x \in D} f(x) = D$. It **preserves** $\mathcal{D}$ if
$$\forall x, y \in D,\quad (x, y) \in R \implies \forall a \in f(x),\; \forall b \in f(y),\; (a, b) \in R.$$
- $f$ is an **`A`-shop** if $\exists u \in D$ with $f(u) = D$ (note this automatically implies surjectivity).
- $f$ is an **`E`-shop** if $\exists c \in D$ with $f^{-1}(c) = D$, i.e., $c \in f(x)$ for all $x \in D$.

Let $\mathrm{In}(y) = \{x \in D : (x, y) \in R\}$, $\mathrm{Out}(x) = \{y \in D : (x, y) \in R\}$,
$$\mathrm{InUniv}(\mathcal{D}) = \{y \in D : \mathrm{In}(y) = D\}, \qquad \mathrm{OutUniv}(\mathcal{D}) = \{x \in D : \mathrm{Out}(x) = D\}.$$
We say $\mathcal{D}$ is **smooth** if $\mathrm{In}(x) \neq \emptyset$ and $\mathrm{Out}(x) \neq \emptyset$ for every $x \in D$.

**Lemma 1 (Smooth `E`-shop characterization).**
*A smooth digraph $\mathcal{D}$ has an `E`-shop preserving $\mathcal{D}$ if and only if $\mathrm{InUniv}(\mathcal{D}) \cap \mathrm{OutUniv}(\mathcal{D}) \neq \emptyset$.*

*Proof.*
$(\Leftarrow)$ If $c \in \mathrm{InUniv}(\mathcal{D}) \cap \mathrm{OutUniv}(\mathcal{D})$, then $f(x) = \{c, x\}$ is total, surjective, has $f^{-1}(c) = D$, and preserves $R$.
$(\Rightarrow)$ Let $g$ be an `E`-shop preserving $\mathcal{D}$ with $g^{-1}(c) = D$. For any $b \in D$, by surjectivity pick $y \in D$ with $b \in g(y)$, and by smoothness pick $x \in D$ with $(x, y) \in R$; since $c \in g(x)$ and $b \in g(y)$, preservation yields $(c, b) \in R$. Hence $c \in \mathrm{OutUniv}(\mathcal{D})$. Dually, for any $a \in D$, pick $x$ with $a \in g(x)$ and $y$ with $(x, y) \in R$; since $a \in g(x)$ and $c \in g(y)$, we obtain $(a, c) \in R$, so $c \in \mathrm{InUniv}(\mathcal{D})$. $\square$

**Lemma 2 (Complement duality).**
*Let $\overline{\mathcal{D}} = (D, D^2 \setminus R)$. A shop $f$ preserves $\mathcal{D}$ if and only if $f^{-1}$ preserves $\overline{\mathcal{D}}$; in particular, $\mathcal{D}$ has an `A`-shop iff $\overline{\mathcal{D}}$ has an `E`-shop, and $\mathcal{D}$ has an `E`-shop iff $\overline{\mathcal{D}}$ has an `A`-shop.*

*Proof.*
If $f$ preserves $R$, take $(a, b) \notin R$ and $x \in f^{-1}(a), y \in f^{-1}(b)$ (i.e., $a \in f(x), b \in f(y)$); if $(x, y) \in R$ then preservation of $R$ would give $(a, b) \in R$, contradiction. Thus $(x, y) \notin R$, so $f^{-1}$ preserves $\overline{R}$. The converse follows from $(f^{-1})^{-1} = f$ and $\overline{\overline{\mathcal{D}}} = \mathcal{D}$. Clearly $f(u) = D \iff (f^{-1})^{-1}(u) = D$. $\square$

---

## 2. Reduction from Graph $3$-Colorability

Let $G = (V, E_G)$ be an instance of undirected graph $3$-colorability. In polynomial time:
- If $G$ contains a self-loop, replace $G$ with $K_4$ (not $3$-colorable).
- Otherwise, delete all isolated vertices of $G$ (preserving $3$-colorability); if the resulting graph has no edges, replace $G$ with $K_2$ ($3$-colorable).

Thus we may assume $G = (V, E_G)$ is loopless, $|E_G| \ge 1$, and every $v \in V$ has at least one neighbor in $G$.

Define the directed graph $\mathcal{D}_G = (D, R)$ with $|D| = |V| + 8$ vertices:
$$D = \{t, s, a, w, u, 0, 1, 2\} \sqcup V,$$
where $R \subseteq D \times D$ consists precisely of the following eight families of directed edges:
1. $(x, t)$ for all $x \in D$ (including $(t, t)$);
2. $(s, x)$ for all $x \in D$ (including $(s, s)$);
3. $(t, i)$ for all $i \in \{0, 1, 2\}$;
4. $(i, s)$ for all $i \in \{0, 1, 2\}$;
5. $(u, a)$, $(w, u)$, $(a, a)$, and $(w, w)$;
6. $(a, v)$ and $(v, w)$ for all $v \in V$;
7. $(i, j)$ for all distinct $i, j \in \{0, 1, 2\}$ (a loopless $K_3$);
8. $(v_1, v_2)$ and $(v_2, v_1)$ for all $\{v_1, v_2\} \in E_G$.

Clearly $\mathcal{D}_G$ is constructed in polynomial time (size $O(|V|^2)$).

---

## 3. Verification of Structural Properties

**Claim 1.** *$\mathcal{D}_G$ is smooth, $\mathrm{InUniv}(\mathcal{D}_G) = \{t\}$, $\mathrm{OutUniv}(\mathcal{D}_G) = \{s\}$, and $\mathcal{D}_G$ has no `E`-shop.*

*Proof.*
Every $x \in D$ satisfies $(s, x) \in R$ (by (2)) and $(x, t) \in R$ (by (1)), so $\mathcal{D}_G$ is smooth, $t \in \mathrm{InUniv}(\mathcal{D}_G)$, and $s \in \mathrm{OutUniv}(\mathcal{D}_G)$.

Check that no other vertex lies in $\mathrm{InUniv}(\mathcal{D}_G)$:
- $(t, s), (t, a), (t, w), (t, u) \notin R$, and $(t, v) \notin R$ for all $v \in V$ (since $\mathrm{Out}(t) = \{t, 0, 1, 2\}$ by (1) and (3));
- $(i, i) \notin R$ for all $i \in \{0, 1, 2\}$.
Hence $\mathrm{InUniv}(\mathcal{D}_G) = \{t\}$.

Check that no other vertex lies in $\mathrm{OutUniv}(\mathcal{D}_G)$:
- $(t, s), (a, s), (w, s), (u, s) \notin R$, and $(v, s) \notin R$ for all $v \in V$ (since $\mathrm{In}(s) = \{s, 0, 1, 2\}$ by (2) and (4));
- $(i, i) \notin R$ for all $i \in \{0, 1, 2\}$.
Hence $\mathrm{OutUniv}(\mathcal{D}_G) = \{s\}$.

Since $s \neq t$, $\mathrm{InUniv}(\mathcal{D}_G) \cap \mathrm{OutUniv}(\mathcal{D}_G) = \emptyset$, so by Lemma 1, $\mathcal{D}_G$ has no `E`-shop. $\square$

---

## 4. Main Equivalence

**Claim 2.** *$\mathcal{D}_G$ has an `A`-shop preserving $R$ if and only if $G$ is $3$-colorable.*

*Proof.*
**$(\Leftarrow)$** Let $c : V \to \{0, 1, 2\}$ be a proper $3$-coloring of $G$. Define $f : D \to 2^D \setminus \{\emptyset\}$ by:
$$f(u) = D, \quad f(a) = f(t) = \{t\}, \quad f(w) = f(s) = \{s\}, \quad f(i) = \{i\} \ (i \in \{0,1,2\}), \quad f(v) = \{c(v)\} \ (v \in V).$$
Clearly $f$ is total and is an `A`-shop (as $f(u) = D$). We check preservation on all eight edge families:
1. $(x, t)$: $f(x) \times \{t\} \subseteq R$ since $t \in \mathrm{InUniv}(\mathcal{D}_G)$.
2. $(s, x)$: $\{s\} \times f(x) \subseteq R$ since $s \in \mathrm{OutUniv}(\mathcal{D}_G)$.
3. $(t, i)$: $\{t\} \times \{i\} \subseteq R$ by (3).
4. $(i, s)$: $\{i\} \times \{s\} \subseteq R$ by (4).
5. $(u, a)$: $D \times \{t\} \subseteq R$ by (1); $(w, u)$: $\{s\} \times D \subseteq R$ by (2); $(a, a)$: $(t, t) \in R$ by (1); $(w, w)$: $(s, s) \in R$ by (2).
6. $(a, v)$: $(t, c(v)) \in R$ by (3); $(v, w)$: $(c(v), s) \in R$ by (4).
7. $(i, j)$ ($i \neq j$): $(i, j) \in R$ by (7).
8. $(v_1, v_2), (v_2, v_1)$ ($\{v_1, v_2\} \in E_G$): since $c$ is proper, $c(v_1) \neq c(v_2)$, so $(c(v_1), c(v_2)), (c(v_2), c(v_1)) \in R$ by (7).

**$(\Rightarrow)$** Suppose $f : D \to 2^D \setminus \{\emptyset\}$ is an `A`-shop preserving $\mathcal{D}_G$, with $f(u') = D$ for some $u' \in D$. Note that for any $x, y \in D$:
- if $(u', y) \in R$, then $D \times f(y) \subseteq R$, so $f(y) \subseteq \mathrm{InUniv}(\mathcal{D}_G) = \{t\}$, hence $f(y) = \{t\}$;
- if $(x, u') \in R$, then $f(x) \times D \subseteq R$, so $f(x) \subseteq \mathrm{OutUniv}(\mathcal{D}_G) = \{s\}$, hence $f(x) = \{s\}$.

We rule out every $u' \neq u$:
- **$u' \in \{t, s\}$:** Since $(u', u') \in R$, we would get $D \times D \subseteq R$, contradicting $(t, s) \notin R$.
- **$u' \in \{0, 1, 2\}$:** Pick $j \in \{0, 1, 2\} \setminus \{u'\}$. Both $(u', j) \in R$ and $(j, u') \in R$ hold by (7), forcing $f(j) = \{t\}$ and $f(j) = \{s\}$, contradicting $s \neq t$.
- **$u' \in V$:** Since $G$ has no isolated vertices, pick $v' \in V$ with $\{u', v'\} \in E_G$. Both $(u', v') \in R$ and $(v', u') \in R$ hold by (8), forcing $f(v') = \{t\}$ and $f(v') = \{s\}$, contradicting $s \neq t$.
- **$u' = a$:** Since $(u, a) \in R$, we get $f(u) = \{s\}$. Since $|E_G| \ge 1$, pick any $v \in V$. By (6), $(a, v) \in R$, forcing $f(v) = \{t\}$. By (6), $(v, w) \in R$ forces $f(w) \subseteq \mathrm{Out}(t) = \{t, 0, 1, 2\}$. By (5), $(w, u) \in R$ forces $f(w) \subseteq \mathrm{In}(s) = \{s, 0, 1, 2\}$. Thus $f(w) \subseteq \{0, 1, 2\}$. Pick any $i \in f(w)$; since $(w, w) \in R$ by (5), preservation forces $(i, i) \in R$, contradicting that $\{0, 1, 2\}$ is loopless.
- **$u' = w$:** Symmetrically, $(w, u) \in R$ forces $f(u) = \{t\}$; picking any $v \in V$, $(v, w) \in R$ forces $f(v) = \{s\}$; $(a, v) \in R$ forces $f(a) \subseteq \mathrm{In}(s) = \{s, 0, 1, 2\}$; $(u, a) \in R$ forces $f(a) \subseteq \mathrm{Out}(t) = \{t, 0, 1, 2\}$. Thus $f(a) \subseteq \{0, 1, 2\}$. Picking any $i \in f(a)$, $(a, a) \in R$ forces $(i, i) \in R$, contradiction.

Therefore **$u' = u$**. Now:
- $(u, a) \in R$ forces $f(a) = \{t\}$;
- $(w, u) \in R$ forces $f(w) = \{s\}$;
- for every $v \in V$, $(a, v) \in R$ forces $f(v) \subseteq \mathrm{Out}(t) = \{t, 0, 1, 2\}$, and $(v, w) \in R$ forces $f(v) \subseteq \mathrm{In}(s) = \{s, 0, 1, 2\}$, hence
  $$\emptyset \neq f(v) \subseteq \{t, 0, 1, 2\} \cap \{s, 0, 1, 2\} = \{0, 1, 2\}.$$

Pick an arbitrary element $c(v) \in f(v) \subseteq \{0, 1, 2\}$ for each $v \in V$. Whenever $\{v_1, v_2\} \in E_G$, we have $(v_1, v_2) \in R$, so preservation yields $(c(v_1), c(v_2)) \in R$. Since $R \cap \{0, 1, 2\}^2 = \{(i, j) : i \neq j\}$, we have $c(v_1) \neq c(v_2)$. Thus $c$ is a proper $3$-coloring of $G$. $\square$

---

## 5. Proof of the Theorem

For membership in $\mathsf{NP}$ (resp., $\mathsf{coNP}$): as in `Proposition~\ref{prop:hard}` (`MMtetra.tex:3627`), one guesses an `A`-shop (resp., `E`-shop) and verifies edge preservation in $O(|D|^2)$ time, and tests the existence of a $\{u\}\text{-}\{x\}$-shop in polynomial time (`Proposition~\ref{prop:easy-L}`). Thus `"is in NP?"`, `"is NP-complete?"`, `"is in coNP?"`, and `"is coNP-complete?"` are all in $\mathsf{NP}$, and `"is PSPACE-complete?"` is in $\mathsf{coNP}$ (by `Theorem~\ref{tetrachotomy}`).

For hardness, given $G$, construct $\mathcal{D}_G$ in polynomial time:
- By Claims 1–2 and `Theorem~\ref{tetrachotomy}`, $\{\exists, \forall, \wedge, \vee\}\text{-}\mathsf{FO}(\mathcal{D}_G)$ is **$\mathsf{NP}$-complete** if $G$ is $3$-colorable, and **$\mathsf{PSPACE}$-complete** if $G$ is not $3$-colorable.
- This proves $\mathsf{NP}$-hardness of `"is in NP?"`, `"is NP-complete?"`, and the four-way meta-problem, as well as $\mathsf{coNP}$-hardness of `"is PSPACE-complete?"`.
- Passing to the complement digraph $\overline{\mathcal{D}_G}$ (Lemma 2), $\{\exists, \forall, \wedge, \vee\}\text{-}\mathsf{FO}(\overline{\mathcal{D}_G})$ is **$\mathsf{coNP}$-complete** if $G$ is $3$-colorable, and **$\mathsf{PSPACE}$-complete** if $G$ is not $3$-colorable. This proves $\mathsf{NP}$-hardness of `"is in coNP?"` and `"is coNP-complete?"`, and $\mathsf{coNP}$-hardness of the four-way meta-problem. $\blacksquare$

---

## 6. Verification Summary

[verify.py](verify.py) (zero floats, AST-clean, exit 0 under `.venv/bin/python -B -W error -u`) exhaustively checks Claims 1–2 and Lemma 2 (all possible centers $u' \in D$, both `A`-shops and `E`-shops, on both $\mathcal{D}_G$ and $\overline{\mathcal{D}_G}$) on 9 graphs: `K2`, `K3`, `diamond`, `K4`, `C5`, `W5`, `K2+K3`, `K2+K4`, and `K33_minus_e`. (Note: exact losslessness of the singleton-extension reduction in `has_A_shop_at` holds because shrinking any nonempty $f(x)$ for $x \neq u'$ preserves totality, surjectivity via $f(u') = D$, and all edge-preservation constraints.)
