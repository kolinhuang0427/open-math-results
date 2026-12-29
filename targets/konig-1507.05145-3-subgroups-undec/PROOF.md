# Proof: Undecidability of Membership in a Product of Three Abelian Subgroups of $H_3(\mathbb{Z})^d$

**Target:** `arXiv:1507.05145` (König, Lohrey, Zetzsche, 2015; *AMS Contemporary Mathematics* 677:129–144, 2016), `main.tex:733-738`:
> "In contrast to Theorem~ \ref{thm-4-subgroups}, it was shown in \cite{LeWi79} that a product of two subgroups of a polycyclic group is closed in the profinite topology. Since polycyclic groups are finitely presented it follows that membership in a product of two subgroups of a polycyclic group is decidable. This leaves open whether membership in a product of three subgroups of a polycyclic (or nilpotent) group is decidable."

---

## Theorem

There exist a fixed integer $d \ge 1$ and three fixed finitely generated (free) abelian subgroups $G_1, G_2, G_3 \le H_3(\mathbb{Z})^d$ such that the following decision problem is undecidable:

- **Input:** An element $g \in H_3(\mathbb{Z})^d$.
- **Question:** Does $g \in G_1 G_2 G_3$ hold?

Since $H_3(\mathbb{Z})^d$ is a finitely generated torsion-free nilpotent group of class $2$ (and in particular polycyclic), this settles the open question of `arXiv:1507.05145` (`main.tex:736–737`) negatively and sharpens Theorem~\ref{thm-4-subgroups} from four abelian subgroups to three.

---

## Proof

### 1. Discrete Heisenberg Group Identity

Write elements of the discrete Heisenberg group $H_3(\mathbb{Z}) = \mathsf{UT}_3(\mathbb{Z})$ as triples
$$
(a, b, c) := \begin{pmatrix} 1 & b & c \\ 0 & 1 & a \\ 0 & 0 & 1 \end{pmatrix}, \qquad a, b, c \in \mathbb{Z}.
$$
Direct matrix multiplication gives the group law:
$$
(a_1, b_1, c_1) \cdot (a_2, b_2, c_2) = (a_1 + a_2,\; b_1 + b_2,\; c_1 + c_2 + b_1 a_2),
$$
with identity $(0, 0, 0) = \mathrm{Id}_3$ and central subgroup $Z(H_3(\mathbb{Z})) = \{(0, 0, c) : c \in \mathbb{Z}\} \cong \mathbb{Z}$.

**Lemma 1 (Power formula).** *For every $w \in \mathbb{Z}$,*
$$
(1, 1, 0)^w = \Bigl(w,\; w,\; \frac{w(w-1)}{2}\Bigr).
$$
*Proof.* Note that $w(w-1)$ is always even, so $\frac{w(w-1)}{2} \in \mathbb{Z}$. For $w = 0$, the formula gives $(0, 0, 0) = \mathrm{Id}_3$. For the forward step:
$$
\Bigl(w, w, \frac{w(w-1)}{2}\Bigr) \cdot (1, 1, 0) = \Bigl(w+1, w+1, \frac{w(w-1)}{2} + w\Bigr) = \Bigl(w+1, w+1, \frac{(w+1)w}{2}\Bigr).
$$
Since $(1, 1, 0)^{-1} = (-1, -1, 1)$ (check: $(1, 1, 0)(-1, -1, 1) = (0, 0, 1 - 1) = (0, 0, 0)$), for the backward step:
$$
\Bigl(w, w, \frac{w(w-1)}{2}\Bigr) \cdot (-1, -1, 1) = \Bigl(w-1, w-1, \frac{w(w-1)}{2} + 1 - w\Bigr) = \Bigl(w-1, w-1, \frac{(w-1)(w-2)}{2}\Bigr).
$$
By induction in both directions, the identity holds for all $w \in \mathbb{Z}$. $\square$

**Lemma 2 (Squaring gadget).** *For any integers $u, v, w, z \in \mathbb{Z}$, we have*
$$
(u, 0, z) \cdot (0, v, 0) \cdot (1, 1, 0)^w = (0, 0, 0) \quad \Longleftrightarrow \quad u = -w,\;\; v = -w,\;\; \text{and}\;\; 2z - w = w^2.
$$
*Moreover, for every $w \in \mathbb{Z}$, setting $u = -w$, $v = -w$, and $z = \frac{w(w+1)}{2} \in \mathbb{Z}$ yields an integer solution.*

*Proof.* Using the group law and Lemma 1,
$$
(u, 0, z) \cdot (0, v, 0) \cdot (1, 1, 0)^w = (u, v, z) \cdot \Bigl(w, w, \frac{w(w-1)}{2}\Bigr) = \Bigl(u + w,\; v + w,\; z + \frac{w(w-1)}{2} + vw\Bigr).
$$
This equals $(0, 0, 0)$ iff $u = -w$, $v = -w$, and (substituting $v = -w$ into the third entry)
$$
z + \frac{w(w-1)}{2} - w^2 = 0 \iff 2z + w^2 - w - 2w^2 = 0 \iff 2z - w = w^2.
$$
Since $w^2 + w = w(w+1)$ is always even, $z = \frac{w^2 + w}{2}$ is always an integer. $\square$

---

### 2. Reduction from Hilbert's Tenth Problem via Squaring and Linear Equations

By Matiyasevich's theorem (as cited in `arXiv:1507.05145`, `[Mat93]`, combined with Lagrange's four-square theorem to pass from $\mathbb{N}^m$ to $\mathbb{Z}^{4m}$), there exists a fixed polynomial $P(x_1, \dots, x_n) \in \mathbb{Z}[x_1, \dots, x_n]$ such that deciding, given $a \in \mathbb{N}$, whether there exists $(z_1, \dots, z_n) \in \mathbb{Z}^n$ with $P(z_1, \dots, z_n) = a$ is undecidable.

By introducing auxiliary variables for each sub-expression of a fixed arithmetic circuit/syntax tree computing $P(x_1, \dots, x_n)$, rewrite the equation $P(x_1, \dots, x_n) = a$ as a finite system $\mathcal{S}_a$ over a fixed finite variable set $X$ (containing a distinguished output variable $x_0$) consisting of:
- **$s$ squaring equations** $\mathcal{Q}_i : y_i = x_i^2$ ($i = 1, \dots, s$), where $x_i, y_i \in X$; and
- **$e$ linear equations** $\mathcal{L}_j : \sum_{x \in X} \alpha_{j, x} x = c_j$ ($j = 1, \dots, e$), with fixed integer coefficients $\alpha_{j, x} \in \mathbb{Z}$, fixed $c_j \in \mathbb{Z}$ for $j \ge 2$, and $c_1 = a$ encoding the single input-dependent equation $x_0 = a$.

Specifically, each gate of the syntax tree is compiled as:
- constant $c$: linear equation $t = c$;
- sum $A + B$: linear equation $t - A - B = 0$;
- difference $A - B$: linear equation $t - A + B = 0$;
- product $A \cdot B$: fresh variables $p, q, r, s', t$ with linear equation $p - A - B = 0$, three squaring equations $q = p^2$, $r = A^2$, $s' = B^2$, and linear equation $q - r - s' - 2t = 0$. (Over the integral domain $\mathbb{Z}$, $(A+B)^2 - A^2 - B^2 = 2AB$, so $q - r - s' - 2t = 0 \iff 2t = 2AB \iff t = AB$.)

Then for every $a \in \mathbb{N}$, there exists $(z_1, \dots, z_n) \in \mathbb{Z}^n$ with $P(z_1, \dots, z_n) = a$ **if and only if** $\mathcal{S}_a$ has a solution $\nu : X \to \mathbb{Z}$.

---

### 3. Construction of Three Fixed Abelian Subgroups $G_1, G_2, G_3$

Consider the fixed direct product group
$$
G := H_3(\mathbb{Z})^s \times \mathbb{Z}^s \times \mathbb{Z}^s \times \mathbb{Z}^e.
$$
Write $\mathbf{1}_i(h)$ for the element of $H_3(\mathbb{Z})^s$ having $h \in H_3(\mathbb{Z})$ in coordinate $i \in \{1, \dots, s\}$ and $(0, 0, 0)$ elsewhere. Let $\{\mathbf{f}_1, \dots, \mathbf{f}_s\}$, $\{\mathbf{h}_1, \dots, \mathbf{h}_s\}$, and $\{\mathbf{e}_1, \dots, \mathbf{e}_e\}$ be the standard bases of the three additive abelian factors $\mathbb{Z}^s$, $\mathbb{Z}^s$, and $\mathbb{Z}^e$ respectively (written additively in their slots, with all three $\mathbb{Z}$-factors central in $G$).

Since $\mathbb{Z}$ embeds into the center of $H_3(\mathbb{Z})$ via $m \mapsto (0, 0, m)$, the group $G$ embeds into $H_3(\mathbb{Z})^d$ for the fixed constant $d := 3s + e$.

Define three fixed finitely generated subgroups $G_1, G_2, G_3 \le G$ by their generating sets:
1. $G_1 := \langle\, p_1, \dots, p_s,\; r_1, \dots, r_s,\; q_x\ (x \in X) \,\rangle$, where:
   - $p_i := (\mathbf{1}_i(1, 0, 0),\; 0,\; 0,\; 0)$ for $1 \le i \le s$,
   - $r_i := (\mathbf{1}_i(0, 0, 1),\; 0,\; 2\mathbf{h}_i,\; 0)$ for $1 \le i \le s$,
   - $q_x := \Bigl(1,\; -\sum_{i : x_i = x} \mathbf{f}_i,\; -\sum_{i : y_i = x} \mathbf{h}_i,\; \sum_{j=1}^e \alpha_{j, x} \mathbf{e}_j\Bigr)$ for $x \in X$.
2. $G_2 := \langle\, s_1, \dots, s_s \,\rangle$, where:
   - $s_i := (\mathbf{1}_i(0, 1, 0),\; 0,\; 0,\; 0)$ for $1 \le i \le s$.
3. $G_3 := \langle\, m_1, \dots, m_s \,\rangle$, where:
   - $m_i := (\mathbf{1}_i(1, 1, 0),\; \mathbf{f}_i,\; -\mathbf{h}_i,\; 0)$ for $1 \le i \le s$.

**Commutativity (Abelianness):**
- In $G_1$, all $r_i$ and $q_x$ lie in the center $Z(G)$, and for $i \neq i'$ the elements $p_i, p_{i'}$ have non-identity entries in distinct direct factors $H_3(\mathbb{Z})^{(i)}$ and $H_3(\mathbb{Z})^{(i')}$, so they commute. Hence $G_1$ is abelian (in fact, free abelian of rank $\le 2s + |X|$, with equality when every variable in $X$ appears in at least one equation).
- In $G_2$, the generators $s_i$ act on distinct direct factors $H_3(\mathbb{Z})^{(i)}$, so $G_2$ is free abelian of rank $s$.
- In $G_3$, the generators $m_i$ act on distinct direct factors $H_3(\mathbb{Z})^{(i)}$ (and centrally on the $\mathbb{Z}$-factors), so $G_3$ is free abelian of rank $s$.

*(Notice that $G_1, G_2, G_3$ depend only on the fixed polynomial $P$, not on the input $a$. Also, if $x_i = y_i$ for some $i$, the generator $q_{x_i}$ simply includes both $-\mathbf{f}_i$ and $-\mathbf{h}_i$, which are distinct basis vectors.)*

---

### 4. Exact Equivalence (`IFF`)

For any input $a \in \mathbb{N}$, define the target element
$$
g_a := \Bigl(1,\; 0,\; 0,\; a\,\mathbf{e}_1 + \sum_{j=2}^e c_j\,\mathbf{e}_j\Bigr) \in G.
$$

**Claim.** *$g_a \in G_1 G_2 G_3$ if and only if $\mathcal{S}_a$ has a solution in $\mathbb{Z}^{|X|}$.*

*Proof.* Because $G_1, G_2, G_3$ are abelian, an arbitrary element of $G_1 G_2 G_3$ has the form
$$
\Bigl(\prod_{i=1}^s p_i^{u_i} \prod_{i=1}^s r_i^{z_i} \prod_{x \in X} q_x^{t_x}\Bigr)
\cdot
\Bigl(\prod_{i=1}^s s_i^{v_i}\Bigr)
\cdot
\Bigl(\prod_{i=1}^s m_i^{w_i}\Bigr)
$$
for integer exponents $u_i, z_i, v_i, w_i \in \mathbb{Z}$ ($1 \le i \le s$) and $t_x \in \mathbb{Z}$ ($x \in X$). Computing each direct factor independently (and using that all $\mathbb{Z}$-factors are additive/central):

1. **$H_3(\mathbb{Z})^{(i)}$ factor ($1 \le i \le s$):** equals $(u_i, 0, z_i) \cdot (0, v_i, 0) \cdot (1, 1, 0)^{w_i}$. By Lemma 2, this equals $(0, 0, 0)$ iff
   $$
   u_i = -w_i, \qquad v_i = -w_i, \qquad 2z_i - w_i = w_i^2.
   $$
2. **$\mathbf{f}_i$ coordinate ($1 \le i \le s$):** equals $w_i - t_{x_i}$. This equals $0$ iff $w_i = t_{x_i}$.
3. **$\mathbf{h}_i$ coordinate ($1 \le i \le s$):** equals $2z_i - w_i - t_{y_i}$. This equals $0$ iff $t_{y_i} = 2z_i - w_i$.
4. **$\mathbf{e}_j$ coordinate ($1 \le j \le e$):** equals $\sum_{x \in X} \alpha_{j, x} t_x$. This equals $c_j$ (with $c_1 = a$) iff $\mathcal{L}_j$ holds for $\nu(x) := t_x$.

Therefore:
- ($\Rightarrow$) If $g_a \in G_1 G_2 G_3$, then (1)–(3) yield $t_{y_i} = 2z_i - w_i = w_i^2 = t_{x_i}^2$ for all $1 \le i \le s$, and (4) yields $\sum_x \alpha_{j, x} t_x = c_j$ for all $1 \le j \le e$, so $\nu(x) := t_x$ solves $\mathcal{S}_a$ in $\mathbb{Z}^{|X|}$.
- ($\Leftarrow$) Conversely, if $\nu : X \to \mathbb{Z}$ solves $\mathcal{S}_a$, set $t_x := \nu(x)$, $w_i := \nu(x_i)$, $u_i := -w_i$, $v_i := -w_i$, and $z_i := \frac{w_i(w_i + 1)}{2} \in \mathbb{Z}$ (always an integer). Then $2z_i - w_i = w_i^2 = \nu(x_i)^2 = \nu(y_i) = t_{y_i}$, so all four sets of coordinates agree with $g_a$; hence $g_a \in G_1 G_2 G_3$. $\square$

Embedding $G \hookrightarrow H_3(\mathbb{Z})^{3s+e}$ via $m \mapsto (0, 0, m)$ in the last $2s+e$ copies sends $G_1, G_2, G_3$ to three fixed finitely generated abelian subgroups of $H_3(\mathbb{Z})^{3s+e}$ and maps $a \mapsto g_a$ computably. Since deciding whether $P(z_1, \dots, z_n) = a$ has an integer solution is undecidable, membership in $G_1 G_2 G_3 \subseteq H_3(\mathbb{Z})^{3s+e}$ is undecidable. $\square$

---

## Exact Verification Summary

[`verify.py`](file:///Users/kolin/Documents/open-math/targets/konig-1507.05145-3-subgroups-undec/verify.py) embeds $G$ literally into $3 \times 3$ integer matrix tuples in $H_3(\mathbb{Z})^{3s+e}$ (pure integer arithmetic, AST-verified zero floats, zero `float()`, zero `/`) and verifies:
1. Lemma 1 power identity $(1,1,0)^w = (w, w, w(w-1)//2)$ for all $w \in [-25, 25]$ by literal $3 \times 3$ matrix multiplication.
2. Lemma 2 squaring gadget exact `IFF` over all $(u, v, w, z) \in [-4, 4]^4$ ($6{,}561$ tuples).
3. Full $3 \times 3$ matrix encoding of three concrete systems:
   - $x = x^2$ (tests $x_i = y_i$ self-reference, solutions $x \in \{0, 1\}$),
   - $x_1^2 = a$ (tests SAT $a \in \{0, 1, 4, 9\}$ and UNSAT $a \in \{-1, 2, 3, 5\}$ exhaustively on bounded exponents),
   - $P(x_1, x_2) = x_1 x_2 - x_1^2 + 3 x_2 = a$ (compiles product via $(A+B)^2 - A^2 - B^2 = 2t$, checks pairwise commutativity of ALL generator pairs inside $G_1, G_2, G_3$ via literal matrix multiplication, checks exact matrix equality $g_1 g_2 g_3 = g_a$ across all $(x_1, x_2) \in [-4, 4]^2$), and $x_1^2 + x_2^2 = 3$ vs. $5$ (verifies witness failure across $(x_1, x_2) \in [-5, 5]^2$ for $a = 3$ and witness success at $(-1, 2)$ for $a = 5$; the algebraic `IFF` in Section 4 holds over all of $\mathbb{Z}$).
