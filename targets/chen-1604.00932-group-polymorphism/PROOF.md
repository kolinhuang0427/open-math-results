# NP-Completeness of Deciding Group Polymorphisms and Abelian Heap Polymorphisms

## Exact Primary-Source Statement

From Hubie Chen and Benoît Larose, *"Asking the metaquestions in constraint tractability"*, `arXiv:1604.00932v2` (`metaquestion-paper.tex`, 5 Jan 2017; published in *ACM Transactions on Computation Theory*, Vol. 9, No. 3, Article 11, pp. 11:1–11:27, 2017, DOI `10.1145/3134757`):

- **Input model (§2, *Definitions, Notation and Terminology*, `metaquestion-paper.tex` L477–493):**
  A finite relational structure is a tuple $\mathbb{H} = \langle H; \theta_1, \dots, \theta_s \rangle$ where $H$ is a non-empty finite set and each $\theta_i \subseteq H^{r_i}$ is a relation of arity $r_i \ge 1$ specified by an explicit listing of its tuples. A $k$-ary operation $f : H^k \to H$ is a *polymorphism* of $\mathbb{H}$ if it preserves every relation $\theta_i$ componentwise: whenever $\mathbf{a}^{(1)}, \dots, \mathbf{a}^{(k)} \in \theta_i$, the tuple $f(\mathbf{a}^{(1)}, \dots, \mathbf{a}^{(k)}) = (f(a^{(1)}_1, \dots, a^{(k)}_1), \dots, f(a^{(1)}_{r_i}, \dots, a^{(k)}_{r_i}))$ belongs to $\theta_i$.
- **Open problem (§8, *Open issues*, `metaquestion-paper.tex` L2139–2157):**
  > "A *coset-generating operation* on a set $H$ is an operation of the form $f(x,y,z) = xy^{-1}z$, where the multiplication and inverse are relative to a group structure on $H$. Can anything be said about the complexity of deciding the presence of coset-generating polymorphism? Such polymorphisms are known to imply tractability of the CSP; indeed, each coset-generating operation is a Maltsev operation.
  >
  > Relatedly, a structure $\mathbb{H}$ having a group polymorphism (that is, a polymorphism that is a binary operation giving a group structure on $H$) can be readily verified to have a coset-generating polymorphism. What is the complexity of deciding if a structure $\mathbb{H}$ has a group polymorphism?
  >
  > One can also ask these questions for restricted classes of groups."

In addition, Manuel Bodirsky and Armin Weiß (*"The complexity of finding coset-generating polymorphisms and the promise metaproblem"*, `arXiv:2602.00778v2`, 11 May 2026, §5) proved that deciding the presence of a general (ternary) coset-generating (heap) polymorphism is $\mathsf{NP}$-complete via dihedral groups $D_{4p}$, and explicitly left open the restricted-class problem for abelian heaps (§6 L950–955 & §7 L1003):

> "In particular, the complexity of the following computational problem remains open. Input: A structure $\mathfrak{B}$. Question: Is $\mathfrak{B}$ a coset structure for some abelian group?"
> "What is the complexity of deciding whether a given structure has an abelian heap polymorphism?"

---

## Main Results

For any isomorphism-closed class $\mathcal{C}$ of finite groups, define two decision problems whose input is a finite relational structure $\mathbb{H} = \langle H; \theta_1, \dots, \theta_s \rangle$ specified by explicit tuple lists (with signature/type part of the input, representation size $L(\mathbb{H}) = |H| + s + \sum_{i=1}^s r_i |\theta_i|$):

- **$\mathrm{GroupPoly}(\mathcal{C})$:** Does $\mathbb{H}$ admit a binary polymorphism $\cdot : H^2 \to H$ such that $(H, \cdot)$ is a group belonging to $\mathcal{C}$?
- **$\mathrm{CosetGen}(\mathcal{C})$:** Does $\mathbb{H}$ admit a ternary polymorphism $h : H^3 \to H$ of the form $h(x, y, z) = x \cdot y^{-1} \cdot z$ for some group $(H, \cdot) \in \mathcal{C}$?

Write $\mathrm{GroupPoly}$ for $\mathrm{GroupPoly}(\text{all finite groups})$ and $\mathrm{Meta}(\Sigma_{\mathrm{abheap}})$ for $\mathrm{CosetGen}(\text{abelian groups})$.

> **Theorem 1 (NP-Completeness of Binary Group Polymorphisms).**
> Let $\mathcal{C}$ be any isomorphism-closed class of finite groups such that:
> 1. $\mathcal{C}$ contains all elementary abelian $2$-groups $\{(\mathbb{Z}_2^d, +) : d \ge 1\}$, and
> 2. deciding whether a finite group specified by its explicit multiplication table belongs to $\mathcal{C}$ is in $\mathsf{NP}$.
>
> Then $\mathrm{GroupPoly}(\mathcal{C})$ is **$\mathsf{NP}$-complete** under deterministic logarithmic-space (and $O(|V|^2)$-time) many-one reductions from Graph $3$-Colorability, even when restricted to **unary-only** relational structures whose relations all have cardinality in $\{1, 2, 4, 8\}$.
>
> In particular, $\mathrm{GroupPoly}(\mathcal{C})$ is $\mathsf{NP}$-complete when $\mathcal{C}$ is:
> - the class of **all finite groups** (settling Chen–Larose §8, L2154–2155),
> - **abelian groups**,
> - **elementary abelian $2$-groups**,
> - **$2$-groups**,
> - **nilpotent groups**,
> - **metabelian groups**, or
> - **solvable groups**.

> **Corollary 2 (NP-Completeness of Abelian Heap and Restricted Coset-Generating Polymorphisms).**
> For every isomorphism-closed class $\mathcal{C}$ satisfying conditions (1)–(2) of Theorem 1, $\mathrm{CosetGen}(\mathcal{C})$ is **$\mathsf{NP}$-complete**, even for unary-only structures whose relations all have cardinality in $\{1, 2, 4, 8\}$.
>
> In particular, deciding whether a finite relational structure has an **abelian heap polymorphism** ($\mathrm{Meta}(\Sigma_{\mathrm{abheap}})$) is $\mathsf{NP}$-complete, settling Bodirsky–Weiß (`arXiv:2602.00778v2`, §6 L953–955 and §7 Open Problem 3, L1003).

> **Corollary 3 (Intractability of Creation-Metaproblems).**
> For every isomorphism-closed class $\mathcal{C}$ satisfying condition (1) of Theorem 1 whose multiplication-table membership problem lies in $\mathsf{P}$ (including all seven classes listed in Theorem 1), neither the creation-metaproblem for $\mathcal{C}$-group polymorphisms (computing a group table $(H, \cdot) \in \mathcal{C}$ preserving $\mathbb{H}$ when one exists) nor the creation-metaproblem for $\mathcal{C}$-coset-generating polymorphisms (in particular, abelian heaps) is solvable in polynomial time unless $\mathsf{P} = \mathsf{NP}$.

---

## 1. Algebraic Preliminaries and Membership in $\mathsf{NP}$

### Lemma 1 (Subsemigroup = Subgroup in Finite Powers)
Let $(H, \cdot)$ be a finite group with identity $e$, and let $\theta \subseteq H^r$ ($r \ge 1$) be a non-empty relation. Then $\cdot$ preserves $\theta$ if and only if $\theta$ is a subgroup of the direct product group $(H, \cdot)^r$.

*Proof.*
If $\theta \le (H, \cdot)^r$, then $\theta$ is closed under componentwise multiplication, so $\cdot$ preserves $\theta$. Conversely, suppose $\cdot$ preserves $\theta$ and let $\mathbf{a} \in \theta$ be arbitrary. By induction on $t \ge 1$, the $t$-fold power $\mathbf{a}^t$ belongs to $\theta$. Since $G := (H, \cdot)^r$ is a finite group of order $m := |H|^r \ge 1$, Lagrange's theorem gives $\mathbf{a}^m = \mathbf{e} = (e, \dots, e) \in \theta$. Moreover, if $m = 1$ then $\mathbf{a}^{-1} = \mathbf{e} \in \theta$, and if $m \ge 2$ then $\mathbf{a}^{-1} = \mathbf{a}^{m-1} \in \theta$. Thus $\theta$ contains $\mathbf{e}$ and is closed under products and inverses, i.e., $\theta \le (H, \cdot)^r$. $\square$

### Lemma 2 (Shifted-Group / Pointed-Heap Equivalence)
Let $(H, \cdot)$ be a finite group and let $e \in H$ be any element. Define a binary operation $\star_e : H^2 \to H$ by
$$x \star_e y := x \cdot e^{-1} \cdot y.$$
Then:
1. $(H, \star_e)$ is a group with identity element $e$, isomorphic to $(H, \cdot)$.
2. The ternary heap operation $h(x, y, z) := x \cdot y^{-1} \cdot z$ coincides with the heap operation of $(H, \star_e)$.
3. Let $\mathbb{H} = \langle H; \theta_1, \dots, \theta_s \rangle$ be a finite relational structure such that $(e, \dots, e) \in \theta_i$ for every non-empty relation $\theta_i$. Then for every isomorphism-closed class $\mathcal{C}$ of finite groups, $\mathbb{H}$ admits a $\mathcal{C}$-coset-generating polymorphism if and only if $\mathbb{H}$ admits a $\mathcal{C}$-group polymorphism.

*Proof.*
1. Define $\psi : H \to H$ by $\psi(x) := x \cdot e$. Since right multiplication by $e$ is a bijection on $H$ with inverse $y \mapsto y \cdot e^{-1}$, $\psi$ is a bijection, and for all $x, y \in H$,
   $$\psi(x \cdot y) = x \cdot y \cdot e = (x \cdot e) \cdot e^{-1} \cdot (y \cdot e) = \psi(x) \star_e \psi(y).$$
   By transport of structure along $\psi$, $(H, \star_e)$ is a group isomorphic to $(H, \cdot)$, with identity $\psi(1_{(H,\cdot)}) = 1_{(H,\cdot)} \cdot e = e$ and inverse $x^{-1_{\star_e}} = e \cdot x^{-1} \cdot e$.
2. For all $x, y, z \in H$,
   $$x \star_e y^{-1_{\star_e}} \star_e z = x \cdot e^{-1} \cdot (e \cdot y^{-1} \cdot e) \cdot e^{-1} \cdot z = x \cdot y^{-1} \cdot z = h(x, y, z).$$
3. ($\Leftarrow$) Suppose $\mathbb{H}$ has a binary group polymorphism $(H, \cdot) \in \mathcal{C}$. By Lemma 1, every non-empty $\theta_i$ is a subgroup of $(H, \cdot)^{r_i}$, hence for all $\mathbf{a}, \mathbf{b}, \mathbf{c} \in \theta_i$ we have $\mathbf{a} \cdot \mathbf{b}^{-1} \cdot \mathbf{c} \in \theta_i$. Thus $h(x, y, z) = x \cdot y^{-1} \cdot z$ is a $\mathcal{C}$-coset-generating polymorphism of $\mathbb{H}$.
   ($\Rightarrow$) Conversely, suppose $h(x, y, z) = x \cdot y^{-1} \cdot z$ preserves $\mathbb{H}$ for some $(H, \cdot) \in \mathcal{C}$. By (1), $(H, \star_e) \cong (H, \cdot)$, so $(H, \star_e) \in \mathcal{C}$ because $\mathcal{C}$ is closed under isomorphism. For every non-empty relation $\theta_i$ of $\mathbb{H}$, the constant tuple $\mathbf{e} = (e, \dots, e)$ lies in $\theta_i$ by hypothesis; hence for all $\mathbf{a}, \mathbf{b} \in \theta_i$,
   $$\mathbf{a} \star_e \mathbf{b} = h(\mathbf{a}, \mathbf{e}, \mathbf{b}) \in \theta_i.$$
   Empty relations are preserved vacuously. Therefore $\star_e$ is a binary $\mathcal{C}$-group polymorphism of $\mathbb{H}$. $\square$

### Lemma 3 (Exponent-$2$ Groups are Elementary Abelian $2$-Groups)
Let $(H, \cdot)$ be a finite group with identity $e$ such that $x \cdot x = e$ for every $x \in H$. Then $(H, \cdot)$ is abelian and isomorphic to $(\mathbb{Z}_2^d, +)$ for some integer $d \ge 0$ (with $|H| = 2^d$).

*Proof.*
Every $x \in H$ satisfies $x^{-1} = x$. Hence for all $x, y \in H$,
$$x \cdot y = (x \cdot y)^{-1} = y^{-1} \cdot x^{-1} = y \cdot x,$$
so $(H, \cdot)$ is abelian. Writing the operation additively as $+$ with zero $0 = e$, the scalar multiplication $0 \cdot x := 0$ and $1 \cdot x := x$ equips $H$ with the structure of a finite-dimensional vector space over $\mathbb{F}_2$ (distributivity over $\mathbb{F}_2$ holds because $(1 + 1) \cdot x = 0 = x + x = 1 \cdot x + 1 \cdot x$). Choosing an $\mathbb{F}_2$-basis of size $d = \dim_{\mathbb{F}_2}(H)$ gives $(H, +) \cong (\mathbb{Z}_2^d, +)$ and $|H| = 2^d$. $\square$

### Lemma 4 (Membership in $\mathsf{NP}$)
Let $\mathcal{C}$ be any class of finite groups whose membership problem (given a group by its explicit multiplication table) lies in $\mathsf{NP}$. Then both $\mathrm{GroupPoly}(\mathcal{C})$ and $\mathrm{CosetGen}(\mathcal{C})$ lie in $\mathsf{NP}$. Moreover, multiplication-table membership lies in $\mathsf{P}$ (hence in $\mathsf{NP}$) for each of the seven classes: all finite groups, abelian groups, elementary abelian $2$-groups, $2$-groups, nilpotent groups, metabelian groups, and solvable groups.

*Proof.*
Given $\mathbb{H} = \langle H; \theta_1, \dots, \theta_s \rangle$ with $|H| = n$ and representation size $L = n + s + \sum_{i=1}^s r_i |\theta_i|$, the nondeterministic witness consists of an explicit binary operation table $\cdot : H \times H \to H$ (represented in $O(n^2 \log(n+1))$ bits, polynomial in $L$) together with any polynomial-size certificate for $(H, \cdot) \in \mathcal{C}$.

The verifier checks the following in deterministic polynomial time in $L$:
1. **Group axioms:**
   - Search for an element $e \in H$ satisfying $e \cdot x = x \cdot e = x$ for all $x \in H$ ($O(n^2)$ lookups). Reject if none exists.
   - For each $x \in H$, search for $y \in H$ satisfying $x \cdot y = y \cdot x = e$ ($O(n^2)$ lookups), storing $x^{-1} := y$. Reject if none exists.
   - For all triples $(x, y, z) \in H^3$, verify $(x \cdot y) \cdot z = x \cdot (y \cdot z)$ ($O(n^3)$ lookups).
2. **Polymorphism preservation:**
   - For $\mathrm{GroupPoly}(\mathcal{C})$: for each $i \in \{1, \dots, s\}$ and every pair $\mathbf{a}, \mathbf{b} \in \theta_i$, compute $\mathbf{c} = (a_1 \cdot b_1, \dots, a_{r_i} \cdot b_{r_i})$ in $O(r_i)$ time and scan $\theta_i$ to check $\mathbf{c} \in \theta_i$ in $O(r_i |\theta_i|)$ time. Total time is $O\bigl(\sum_{i=1}^s r_i |\theta_i|^3\bigr) = O(L^3)$.
   - For $\mathrm{CosetGen}(\mathcal{C})$: for each $i \in \{1, \dots, s\}$ and every triple $\mathbf{a}, \mathbf{b}, \mathbf{c} \in \theta_i$, compute $\mathbf{d} = (a_1 \cdot b_1^{-1} \cdot c_1, \dots, a_{r_i} \cdot b_{r_i}^{-1} \cdot c_{r_i})$ and scan $\theta_i$ to check $\mathbf{d} \in \theta_i$. Total time is $O\bigl(\sum_{i=1}^s r_i |\theta_i|^4\bigr) = O(L^4)$.
3. **Class membership $(H, \cdot) \in \mathcal{C}$:** Invoke the $\mathsf{NP}$ verifier for $\mathcal{C}$ on the table $(H, \cdot)$.

For the seven named classes, deterministic polynomial-time recognition from $(H, \cdot)$ is immediate:
- *All finite groups:* always accept once step 1 passes.
- *Abelian groups:* verify $x \cdot y = y \cdot x$ for all $x, y \in H$ in $O(n^2)$ time.
- *Elementary abelian $2$-groups:* verify $x \cdot x = e$ for all $x \in H$ in $O(n)$ time (sufficient by Lemma 3).
- *$2$-groups:* verify $n = 2^d$ for some $d \ge 0$ in $O(\log n)$ time.
- *Nilpotent / metabelian / solvable groups:* Given subsets $A, B \subseteq H$, the commutator subgroup $[A, B] = \langle \{a b a^{-1} b^{-1} : a \in A, b \in B\} \rangle$ is computed in $O(n^3)$ time by forming the set $S$ of at most $n$ commutators and repeatedly closing $S$ under $\cdot$ (in at most $n$ element additions, checking all pairs with newly added elements takes $O(n^2)$ time; computing $S$ itself takes $O(n^2)$ time).
  - For *metabelian*: compute $G^{(1)} = [H, H]$ and check $x \cdot y = y \cdot x$ for all $x, y \in G^{(1)}$.
  - For *nilpotent*: compute the lower central series $G_0 = H$, $G_{t+1} = [G_t, H]$; since $G_{t+1} \le G_t$, either $G_{t+1} = G_t$ (stabilized) or $|G_{t+1}| \le |G_t|/2$ by Lagrange's theorem, so the chain stabilizes in at most $\lfloor \log_2 n \rfloor + 1$ iterations ($O(n^3 \log n)$ total time), and $(H, \cdot)$ is nilpotent iff the stabilized subgroup equals $\{e\}$.
  - For *solvable*: compute the derived series $G^{(0)} = H$, $G^{(t+1)} = [G^{(t)}, G^{(t)}]$ in at most $\lfloor \log_2 n \rfloor + 1$ iterations ($O(n^3 \log n)$ time), and accept iff the stabilized subgroup equals $\{e\}$. $\square$

---

## 2. The Finite-Field Non-Collision Lemma

### Lemma 5 (Pairwise Distinctness of $(x, x^3)$ Sums over $\mathbb{F}_{2^k}$)
Let $k \ge 1$ be an integer, let $\mathbb{F}_{2^k}$ be the finite field of order $2^k$ (characteristic $2$), and let $\alpha_1, \dots, \alpha_N \in \mathbb{F}_{2^k} \setminus \{0\}$ be pairwise distinct nonzero elements ($0 \le N \le 2^k - 1$). Define points in $\mathbb{F}_{2^k} \times \mathbb{F}_{2^k}$ by
$$\pi_0 := (0, 0), \qquad \pi_u := (\alpha_u, \alpha_u^3) \;\; (1 \le u \le N), \qquad \pi_{\{u, v\}} := (\alpha_u + \alpha_v, \; \alpha_u^3 + \alpha_v^3) \;\; (1 \le u < v \le N).$$
Then all $1 + N + \binom{N}{2}$ points $\pi_0$, $\pi_u$ ($1 \le u \le N$), and $\pi_{\{u,v\}}$ ($1 \le u < v \le N$) are **pairwise distinct**.

*Proof.*
Because $\mathbb{F}_{2^k}$ has characteristic $2$, every $x, y \in \mathbb{F}_{2^k}$ satisfies $x + x = 0$ (so $x + y = 0 \iff x = y$) and
$$(x + y)^3 = x^3 + 3 x^2 y + 3 x y^2 + y^3 = x^3 + x^2 y + x y^2 + y^3 = x^3 + y^3 + xy(x + y). \tag{1}$$
We verify all five pairs of point types:

1. **$\pi_u \neq \pi_0$ ($1 \le u \le N$):** Immediate because $\alpha_u \neq 0$.
2. **$\pi_u \neq \pi_v$ ($1 \le u < v \le N$):** Immediate because $\alpha_u \neq \alpha_v$.
3. **$\pi_{\{u,v\}} \neq \pi_0$ ($1 \le u < v \le N$):** Since $\alpha_u \neq \alpha_v$, their first coordinate $\alpha_u + \alpha_v$ is nonzero.
4. **$\pi_{\{u,v\}} \neq \pi_w$ ($1 \le u < v \le N$, any $1 \le w \le N$):** Suppose for contradiction that $\alpha_w = \alpha_u + \alpha_v$ and $\alpha_w^3 = \alpha_u^3 + \alpha_v^3$. Substituting the first equation into the second and expanding via $(1)$ yields
   $$\alpha_u^3 + \alpha_v^3 = (\alpha_u + \alpha_v)^3 = \alpha_u^3 + \alpha_v^3 + \alpha_u \alpha_v (\alpha_u + \alpha_v),$$
   so $\alpha_u \alpha_v (\alpha_u + \alpha_v) = 0$. Since $\mathbb{F}_{2^k}$ is a field (no zero divisors), one of $\alpha_u = 0$, $\alpha_v = 0$, or $\alpha_u = \alpha_v$ must hold, contradicting $\alpha_u, \alpha_v \in \mathbb{F}_{2^k} \setminus \{0\}$ with $\alpha_u \neq \alpha_v$.
5. **$\pi_{\{u,v\}} \neq \pi_{\{u',v'\}}$ for distinct pairs $\{u, v\} \neq \{u', v'\}$ ($1 \le u < v \le N$, $1 \le u' < v' \le N$):** Suppose for contradiction that
   $$s := \alpha_u + \alpha_v = \alpha_{u'} + \alpha_{v'} \qquad \text{and} \qquad t := \alpha_u^3 + \alpha_v^3 = \alpha_{u'}^3 + \alpha_{v'}^3.$$
   Note $s \neq 0$ since $\alpha_u \neq \alpha_v$. Applying $(1)$ to both pairs gives
   $$t + s \cdot (\alpha_u \alpha_v) = s^3 = t + s \cdot (\alpha_{u'} \alpha_{v'}).$$
   Cancelling $t$ yields $s \cdot (\alpha_u \alpha_v + \alpha_{u'} \alpha_{v'}) = 0$. Since $s \neq 0$ and $\mathbb{F}_{2^k}$ is a field, it follows that $\alpha_u \alpha_v = \alpha_{u'} \alpha_{v'} =: p$. Consequently, in the polynomial ring $\mathbb{F}_{2^k}[T]$,
   $$(T + \alpha_u)(T + \alpha_v) = T^2 + s T + p = (T + \alpha_{u'})(T + \alpha_{v'}).$$
   Since a degree-$2$ polynomial over a field has at most two roots (unique factorization in $\mathbb{F}_{2^k}[T]$), $\{\alpha_u, \alpha_v\} = \{\alpha_{u'}, \alpha_{v'}\}$. Because $i \mapsto \alpha_i$ is injective, $\{u, v\} = \{u', v'\}$, a contradiction. $\square$

*(Remark: The pairs $(\alpha_u, \alpha_u^3)$ are the columns of the standard binary $2$-error-correcting BCH parity-check matrix of minimum distance $5$; Lemma 5 is simply the elementary fact that no $1, 2, 3,$ or $4$ distinct columns sum to $(0, 0)$.)*

---

## 3. The Reduction $G \mapsto \mathbb{H}(G)$

We reduce from **Graph $3$-Colorability** ($3\text{-}\mathrm{COL}$), which is $\mathsf{NP}$-complete on simple undirected graphs $G = (V, E)$ with $N = |V| \ge 1$ vertices (Karp 1972; Garey–Johnson GT4). Index $V = \{1, \dots, N\}$ and write $M := |E| \le \binom{N}{2}$.

### Construction of $\mathbb{H}(G)$

1. **Parameters and Domain Size:**
   Let
   $$k := \max\!\bigl(2, \; \lceil \log_2(N + 1) \rceil\bigr), \qquad d := 2k + 2, \qquad n := 2^d = 4 \cdot 2^{2k}.$$
   Then $2^k - 1 \ge N$. Moreover:
   - **Polynomial upper bound:** For $N \in \{1, 2\}$ we have $k = 2$ and $n = 64$. For $N \ge 3$, minimality of $k = \lceil \log_2(N+1) \rceil \ge 2$ gives $2^{k-1} - 1 < N$, i.e., $2^{k-1} \le N$, so $2^k \le 2N$ and hence
     $$n = 4 \cdot 2^{2k} \le 16 N^2.$$
     In all cases ($N \ge 1$), $n \le \max(64, 16 N^2)$.
   - **Active elements fit strictly inside $n$:** Set $A_{\mathrm{cnt}} := 4 + 4N + 2M$. Since $M \le N(N-1)/2$ and $2^k \ge N + 1$,
     $$A_{\mathrm{cnt}} \le 4 + 4N + N(N-1) = N^2 + 3N + 4 < 4N^2 + 8N + 4 = 4(N+1)^2 \le 4 \cdot 2^{2k} = n.$$
     Thus the number of padding elements $D := n - A_{\mathrm{cnt}}$ satisfies $D \ge 3N^2 + 5N \ge 8 > 0$ for every $N \ge 1$.

2. **Domain $H$ (size $n$):**
   Define $H$ as the disjoint union of five blocks:
   $$H := \{e\} \;\sqcup\; \{a, b, c\} \;\sqcup\; \{u_0, u_1, u_2, u_3 : u \in V\} \;\sqcup\; \{m_f, p_f : f \in E\} \;\sqcup\; \{z_1, \dots, z_D\}.$$
   Clearly $|H| = 1 + 3 + 4N + 2M + D = n = 2^d$.

3. **Unary Relations of $\mathbb{H}(G)$:**
   Every relation of $\mathbb{H}(G)$ has arity $1$ (a subset of $H$), contains the designated element $e$, and has cardinality in $\{1, 2, 4, 8\}$:
   - **Identity pin (size $1$):**
     $$R_{\mathrm{id}} := \{e\}.$$
   - **Exponent-$2$ pins (size $2$):** For every $x \in H \setminus \{e\}$,
     $$R_x := \{e, x\}.$$
   - **Color subspace (size $4$):**
     $$R_W := \{e, a, b, c\}.$$
   - **Vertex cosets (size $8$):** For every vertex $u \in V$,
     $$R_{C_u} := \{e, a, b, c, \; u_0, u_1, u_2, u_3\}.$$
   - **Edge inequality gadgets (size $4$):** For every edge $f = \{u, v\} \in E$ (note $u \neq v$ because $G$ is simple),
     $$R_{f, 0} := \{e, \; u_0, \; v_0, \; m_f\}, \qquad R_{f, 1} := \{e, \; u_1, \; v_1, \; p_f\}.$$

   Because the five blocks of $H$ are pairwise disjoint and $u \neq v$ for every edge $f = \{u, v\} \in E$, all elements listed in each relation are pairwise distinct, so $|R_{\mathrm{id}}| = 1$, $|R_x| = 2$, $|R_W| = 4$, $|R_{C_u}| = 8$, and $|R_{f,0}| = |R_{f,1}| = 4$.

### Complexity of the Reduction
The structure $\mathbb{H}(G)$ has $n = O(N^2)$ domain elements, $s = 1 + (n - 1) + 1 + N + 2M = n + N + 2M + 1 = O(N^2)$ unary relations, and total explicit representation size
$$L(\mathbb{H}(G)) = n + s + \bigl(1 + 2(n-1) + 4 + 8N + 8M\bigr) = 4n + 9N + 10M + 4 = O(N^2).$$
Crucially, the reduction algorithm performs **no finite-field arithmetic** (the field $\mathbb{F}_{2^k}$ is used solely in the existence proof of Completeness below). Computing $k$ and $n$ and emitting the domain elements and unary relations requires only integer counters bounded by $O(N^2)$, hence runs in deterministic **$O(\log N)$ space** and **$O(N^2)$ time**.

---

## 4. Correctness of the Reduction

### Lemma 6 (Soundness)
If $\mathbb{H}(G)$ admits a binary group polymorphism $(H, \cdot)$ (for any finite group whatsoever), then $G$ is $3$-colorable.

*Proof.*
Let $(H, \cdot)$ be any binary group polymorphism of $\mathbb{H}(G)$.
1. **Identity forced to $e$:** Since $R_{\mathrm{id}} = \{e\}$ is preserved by $\cdot$, we have $e \cdot e = e$. Multiplying by $e^{-1}$ in the group $(H, \cdot)$ gives $e = 1_{(H,\cdot)}$, so $e$ is the unique identity element of $(H, \cdot)$.
2. **Group forced to be an $\mathbb{F}_2$-vector space:** For every $x \in H \setminus \{e\}$, the relation $R_x = \{e, x\}$ is preserved by $\cdot$, so $x \cdot x \in \{e, x\}$. If $x \cdot x = x$, multiplying by $x^{-1}$ yields $x = e$, contradicting $x \in H \setminus \{e\}$. Thus $x \cdot x = e$ for all $x \in H$ (including $x = e$). By Lemma 3, $(H, \cdot)$ is an $\mathbb{F}_2$-vector space; we write its operation as $+$ and its identity $e$ as $0$. Note that every non-empty relation of $\mathbb{H}(G)$ is an $\mathbb{F}_2$-subspace of $(H, +)$ by Lemma 1.
3. **Color subspace:** $R_W = \{0, a, b, c\}$ is a $4$-element $\mathbb{F}_2$-subspace of $(H, +)$, with $a, b, c \in R_W \setminus \{0\}$ pairwise distinct.
4. **Extracting a $3$-coloring:** For each vertex $u \in V$, $R_{C_u} = R_W \sqcup \{u_0, u_1, u_2, u_3\}$ is an $8$-element $\mathbb{F}_2$-subspace of $(H, +)$ containing the $4$-element subspace $R_W$. Since $[R_{C_u} : R_W] = 8/4 = 2$, the complement $R_{C_u} \setminus R_W = \{u_0, u_1, u_2, u_3\}$ is the unique non-zero coset of $R_W$ in $R_{C_u}$. In particular, $u_0$ and $u_1$ lie in the same coset of $R_W$ and are distinct elements of $H$, so their sum lies in $R_W \setminus \{0\}$:
   $$\chi(u) := u_0 + u_1 \in \{a, b, c\}.$$
5. **Properness on every edge:** Let $f = \{u, v\} \in E$. Since $R_{f, 0} = \{0, u_0, v_0, m_f\}$ is a $4$-element $\mathbb{F}_2$-subspace of $(H, +)$, the sum $u_0 + v_0$ belongs to $\{0, u_0, v_0, m_f\}$. Because $0, u_0, v_0, m_f$ are pairwise distinct:
   - $u_0 + v_0 \neq 0$ (else $u_0 = v_0$),
   - $u_0 + v_0 \neq u_0$ (else $v_0 = 0$),
   - $u_0 + v_0 \neq v_0$ (else $u_0 = 0$).
   Hence $u_0 + v_0 = m_f$. By the exact same argument on $R_{f, 1} = \{0, u_1, v_1, p_f\}$, we obtain $u_1 + v_1 = p_f$.
   Since $m_f$ and $p_f$ are distinct elements of $H$, we have
   $$u_0 + v_0 = m_f \neq p_f = u_1 + v_1.$$
   Adding $v_0 + u_1$ to both sides in $(H, +)$ (where every element has order $2$) yields
   $$\chi(u) = u_0 + u_1 \neq v_0 + v_1 = \chi(v).$$

Thus $\chi : V \to \{a, b, c\}$ is a proper $3$-coloring of $G$. $\square$

### Lemma 7 (Completeness)
If $G$ is $3$-colorable, then $\mathbb{H}(G)$ admits a binary group polymorphism $(H, \cdot)$ isomorphic to the elementary abelian $2$-group $(\mathbb{Z}_2^d, +)$.

*Proof.*
Let $c : V \to \{1, 2, 3\}$ be a proper $3$-coloring of $G$. Let $\mathbb{F}_{2^k}$ be the finite field of order $2^k$ (which exists for every $k \ge 1$), and consider the additive group
$$A := \bigl(\mathbb{F}_2^2 \times \mathbb{F}_{2^k} \times \mathbb{F}_{2^k}, \; +\bigr).$$
Because $(\mathbb{F}_{2^k}, +) \cong (\mathbb{Z}_2^k, +)$, the group $A$ is an elementary abelian $2$-group of order $4 \cdot 2^{2k} = 2^{2k+2} = 2^d = |H|$, isomorphic to $(\mathbb{Z}_2^d, +)$.

Identify the three nonzero vectors of $\mathbb{F}_2^2$ with the colors $\{1, 2, 3\}$ by setting
$$w_0 := (0, 0), \qquad w_1 := (0, 1), \qquad w_2 := (1, 0), \qquad w_3 := (1, 1).$$
Since $|\mathbb{F}_{2^k} \setminus \{0\}| = 2^k - 1 \ge N$, fix $N$ pairwise distinct nonzero field elements $\alpha_1, \dots, \alpha_N \in \mathbb{F}_{2^k} \setminus \{0\}$.

Define a map $\phi$ on the active elements $H_{\mathrm{active}} := H \setminus \{z_1, \dots, z_D\}$ into $A$ as follows:
1. **Identity and color block:**
   $$\phi(e) := (w_0, 0, 0), \quad \phi(a) := (w_1, 0, 0), \quad \phi(b) := (w_2, 0, 0), \quad \phi(c) := (w_3, 0, 0).$$
2. **Vertex blocks:** For each $u \in V$, let $\gamma_1(u) := w_{c(u)} \in \{w_1, w_2, w_3\}$, and let $\gamma_2(u), \gamma_3(u)$ be the remaining two elements of $\{w_1, w_2, w_3\} \setminus \{\gamma_1(u)\}$ (in any fixed order). Set
   $$\phi(u_0) := (w_0, \alpha_u, \alpha_u^3), \quad \phi(u_1) := (\gamma_1(u), \alpha_u, \alpha_u^3), \quad \phi(u_2) := (\gamma_2(u), \alpha_u, \alpha_u^3), \quad \phi(u_3) := (\gamma_3(u), \alpha_u, \alpha_u^3).$$
3. **Edge blocks:** For each edge $f = \{u, v\} \in E$, set
   $$\phi(m_f) := \phi(u_0) + \phi(v_0) = \bigl(w_0, \; \alpha_u + \alpha_v, \; \alpha_u^3 + \alpha_v^3\bigr),$$
   $$\phi(p_f) := \phi(u_1) + \phi(v_1) = \bigl(\gamma_1(u) + \gamma_1(v), \; \alpha_u + \alpha_v, \; \alpha_u^3 + \alpha_v^3\bigr).$$

**Injectivity of $\phi$ on $H_{\mathrm{active}}$:**
Let $\pi : A \to \mathbb{F}_{2^k} \times \mathbb{F}_{2^k}$ be the projection onto the last two coordinates.
- Every element of $\{e, a, b, c\}$ has $\pi$-projection $\pi_0 = (0, 0)$; within this block the four $\mathbb{F}_2^2$-coordinates $w_0, w_1, w_2, w_3$ are pairwise distinct.
- For each $u \in V$, every element of $\{u_0, u_1, u_2, u_3\}$ has $\pi$-projection $\pi_u = (\alpha_u, \alpha_u^3)$; within this block the four $\mathbb{F}_2^2$-coordinates $w_0, \gamma_1(u), \gamma_2(u), \gamma_3(u)$ are pairwise distinct.
- For each edge $f = \{u, v\} \in E$, both $m_f$ and $p_f$ have $\pi$-projection $\pi_{\{u,v\}} = (\alpha_u + \alpha_v, \alpha_u^3 + \alpha_v^3)$. Because $c$ is a proper $3$-coloring, $c(u) \neq c(v)$, so $\gamma_1(u) \neq \gamma_1(v)$ and hence $\gamma_1(u) + \gamma_1(v) \neq w_0$ in $\mathbb{F}_2^2$. Therefore $\phi(m_f) \neq \phi(p_f)$.
- By Lemma 5, the projections $\pi_0$, $\pi_u$ ($u \in V$), and $\pi_{\{u,v\}}$ ($f = \{u, v\} \in E$) are pairwise distinct in $\mathbb{F}_{2^k} \times \mathbb{F}_{2^k}$.

Hence $\phi : H_{\mathrm{active}} \to A$ is injective. Since $|H_{\mathrm{active}}| + D = |H| = |A|$, we extend $\phi$ to a **bijection** $\phi : H \to A$ by mapping the $D$ dummy elements $z_1, \dots, z_D$ bijectively onto $A \setminus \phi(H_{\mathrm{active}})$.

**Transport of group structure and preservation of all relations:**
Define $\cdot : H^2 \to H$ by
$$x \cdot y := \phi^{-1}\bigl(\phi(x) + \phi(y)\bigr).$$
Then $\phi : (H, \cdot) \xrightarrow{\sim} (A, +)$ is a group isomorphism, so $(H, \cdot) \cong (\mathbb{Z}_2^d, +)$ with identity $e = \phi^{-1}(0_A)$. By Lemma 1, a unary relation $R \subseteq H$ is preserved by $\cdot$ iff $\phi(R)$ is a subgroup of $(A, +)$. We check every relation of $\mathbb{H}(G)$:
- $\phi(R_{\mathrm{id}}) = \{(w_0, 0, 0)\} = \{0_A\} \le A$.
- For every $x \in H \setminus \{e\}$, $\phi(R_x) = \{0_A, \phi(x)\}$ is closed under $+$ because $2 \cdot \phi(x) = 0_A$, hence $\phi(R_x) \le A$.
- $\phi(R_W) = \mathbb{F}_2^2 \times \{(0, 0)\} \le A$.
- For every $u \in V$,
  $$\phi(R_{C_u}) = \mathbb{F}_2^2 \times \bigl\{(0, 0), \; (\alpha_u, \alpha_u^3)\bigr\}.$$
  Because $\{(0, 0), (\alpha_u, \alpha_u^3)\}$ is closed under addition in $\mathbb{F}_{2^k} \times \mathbb{F}_{2^k}$ (characteristic $2$), $\phi(R_{C_u})$ is a subgroup of $A$.
- For every edge $f = \{u, v\} \in E$,
  $$\phi(R_{f, 0}) = \bigl\{0_A, \; \phi(u_0), \; \phi(v_0), \; \phi(u_0) + \phi(v_0)\bigr\} = \langle \phi(u_0), \phi(v_0) \rangle \le A,$$
  $$\phi(R_{f, 1}) = \bigl\{0_A, \; \phi(u_1), \; \phi(v_1), \; \phi(u_1) + \phi(v_1)\bigr\} = \langle \phi(u_1), \phi(v_1) \rangle \le A.$$

Therefore $(H, \cdot) \cong (\mathbb{Z}_2^d, +)$ is a binary group polymorphism of $\mathbb{H}(G)$. $\square$

---

## 5. Proofs of Theorem 1, Corollary 2, and Corollary 3

*Proof of Theorem 1.*
Membership $\mathrm{GroupPoly}(\mathcal{C}) \in \mathsf{NP}$ is established by Lemma 4 (including explicit polynomial-time table recognition for all seven named classes). For $\mathsf{NP}$-hardness, the deterministic logspace / $O(N^2)$-time reduction $G \mapsto \mathbb{H}(G)$ of Section 3 produces a unary-only structure whose relations all have size in $\{1, 2, 4, 8\}$.
- If $G$ is $3$-colorable, Lemma 7 gives a binary group polymorphism $(H, \cdot) \cong (\mathbb{Z}_2^d, +)$ of $\mathbb{H}(G)$, which lies in $\mathcal{C}$ because $\mathcal{C}$ is isomorphism-closed and contains all elementary abelian $2$-groups.
- Conversely, if $\mathbb{H}(G)$ admits a binary group polymorphism in $\mathcal{C}$ (in particular, any finite group), Lemma 6 implies that $G$ is $3$-colorable.

Hence $G \in 3\text{-}\mathrm{COL} \iff \mathbb{H}(G) \in \mathrm{GroupPoly}(\mathcal{C})$, proving $\mathsf{NP}$-completeness. $\square$

*Proof of Corollary 2.*
Membership $\mathrm{CosetGen}(\mathcal{C}) \in \mathsf{NP}$ follows from Lemma 4. Every relation of $\mathbb{H}(G)$ is non-empty and contains $e$. By Lemma 2(3), $\mathbb{H}(G) \in \mathrm{CosetGen}(\mathcal{C})$ if and only if $\mathbb{H}(G) \in \mathrm{GroupPoly}(\mathcal{C})$, which by Theorem 1 holds if and only if $G \in 3\text{-}\mathrm{COL}$. Specializing $\mathcal{C}$ to the class of all abelian groups yields $\mathsf{NP}$-completeness of $\mathrm{Meta}(\Sigma_{\mathrm{abheap}})$. $\square$

*Proof of Corollary 3.*
If a polynomial-time algorithm solved the creation-metaproblem for $\mathcal{C}$-group polymorphisms (returning a binary operation table $\cdot : H^2 \to H$), we could decide $\mathrm{GroupPoly}(\mathcal{C})$ in deterministic polynomial time by executing the verifier of Lemma 4 (using polynomial-time membership testing for $\mathcal{C}$) on the output table. Similarly, if a polynomial-time algorithm solved the creation-metaproblem for $\mathcal{C}$-coset-generating polymorphisms (returning a ternary operation table $h : H^3 \to H$), then fixing an arbitrary $e \in H$ and forming the shifted binary table $x \star_e y := h(x, e, y)$ in $O(n^2)$ time, we can deterministically verify in polynomial time via Lemma 2 and Lemma 4 that $(H, \star_e)$ is a group belonging to $\mathcal{C}$, that $h(x, y, z) = x \star_e y^{-1_{\star_e}} \star_e z$ for all $x, y, z \in H$ ($O(n^3)$ time), and that $h$ preserves every relation of $\mathbb{H}$ ($O(L^4)$ time), thereby deciding $\mathrm{CosetGen}(\mathcal{C})$ in $\mathsf{P}$. Either algorithm would therefore imply $\mathsf{P} = \mathsf{NP}$ by Theorem 1 and Corollary 2. $\square$

### Scope Remark on Other Restricted Classes of Groups
Theorem 1 and Corollary 2 settle Chen–Larose's general group polymorphism question (`arXiv:1604.00932v2` §8, L2154–2155), Bodirsky–Weiß's abelian heap question (`arXiv:2602.00778v2` §6 & §7 Open Problem 3), and Chen–Larose's restricted-class question (L2157) for every isomorphism-closed class $\mathcal{C}$ containing $\{\mathbb{Z}_2^d : d \ge 1\}$ with $\mathsf{NP}$-decidable table membership. Restricted classes that do **not** contain $\{\mathbb{Z}_2^d : d \ge 1\}$ (for example, cyclic groups, groups of odd order, or dihedral groups for binary `GroupPoly`) are separate restricted-class problems not determined by the elementary abelian $2$-group reduction above.

---

## 6. Exact Computational Verification (`verify.py`)

The standalone zero-float script `targets/chen-1604.00932-group-polymorphism/verify.py` (pure Python standard library, exact integer and bitmask arithmetic) independently verifies:
1. **Suite 1 (Finite-Field Non-Collision, Lemma 5):** Verifies polynomial irreducibility and all field axioms for $\mathbb{F}_{2^k}$ ($k = 2, 3, 4, 5, 6$), and exhaustively confirms zero collisions among all $1 + (2^k - 1) + \binom{2^k - 1}{2}$ points $(0,0)$, $(\alpha, \alpha^3)$, $(\alpha + \beta, \alpha^3 + \beta^3)$.
2. **Suite 2 (Algebraic Equivalences, Lemmas 1–3):** Exhaustively checks all $12$ groups of order $\le 8$ ($\mathbb{Z}_2, \mathbb{Z}_3, \mathbb{Z}_4, \mathbb{Z}_2^2, \mathbb{Z}_5, \mathbb{Z}_6, S_3, \mathbb{Z}_8, \mathbb{Z}_4 \times \mathbb{Z}_2, \mathbb{Z}_2^3, D_8, Q_8$) for subsemigroup = subgroup, shifted-group isomorphism & pointed-heap equivalence across all choices of $e \in G$ and all subsets $R \ni e$, and exponent-$2 \iff \mathbb{Z}_2^d$.
3. **Suite 3 (End-to-End YES Instances, Lemmas 6–7):** Runs the reduction $G \mapsto \mathbb{H}(G)$ on $K_1, K_2, K_3, C_4, C_5, K_{2,2,2}$ (octahedron), and the Petersen graph (up to $n = 1024$), checks the domain bound $n \le 16 N^2$ ($N \ge 3$), constructs the explicit binary group table $(H, \cdot)$, verifies all group axioms (including exhaustive $O(n^3)$ associativity on $n = 64$), checks preservation of every unary relation under both binary multiplication and the ternary abelian heap operation, and confirms that $\chi(u) = u_0 \cdot u_1$ extracts a valid proper $3$-coloring of $G$.
4. **Suite 4 (Independent Raw-Relation UNSAT on NO Instances):** Verifies exact non-$3$-colorability of $K_4$, the $5$-wheel $W_5$, and the Moser spindle ($7$ vertices, $11$ edges), and independently proves via exact $\mathbb{F}_2$ Gaussian elimination over all active element variables that every coset-closure branch of the raw relations of $\mathbb{H}(G)$ forces a collision $e_x + e_y \in \operatorname{rowspace}(M)$ (with $K_3$ confirmed collision-free as a sanity check).
