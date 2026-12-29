# Counterexample to `Theorem [Conjecture] \label{bounds}` (`arXiv:cs/0510049v1`, `Ohio.tex:L896–901`)

## Claim Disproved

For $q = 2^s$ ($s \ge 1$) and the type-I projective geometry LDPC code $\mathcal{C}_{\mathrm{PG}(2,q)}$ with circulant parity-check matrix $\mathbf{H}_{\mathrm{PG}(2,q)}$ of size $n \times n$ ($n = q^2 + q + 1$), Smarandache and Wauer conjecture (`Ohio.tex:L896–901`):

> If $\boldsymbol{\omega}$ is a minimal pseudo-codeword that is not a codeword, then
> $$w_p(\boldsymbol{\omega}) \le \frac{(2q+1)^2}{q+2}.$$

We disprove this conjecture at $s = 4$, $q = 16$, $n = 273$, where the conjectured upper bound is
$$\frac{(2 \cdot 16 + 1)^2}{16 + 2} = \frac{33^2}{18} = \frac{1089}{18} = \frac{121}{2} = 60.5.$$

## Explicit Construction (Circulant $\mathbf{H}_{\mathrm{PG}(2,16)}$)

Let $\mathbb{F}_{16} = \mathbb{F}_2[\alpha]/(\alpha^4 + \alpha + 1)$, and let $\beta$ be a root of the cubic polynomial $x^3 + \alpha x + \alpha \in \mathbb{F}_{16}[x]$. The powers $1, \beta, \beta^2, \dots, \beta^{272}$ (taken up to $\mathbb{F}_{16}^{\times}$-scaling) traverse all $273$ points of the Desarguesian projective plane $\mathrm{PG}(2, 16) = \mathbb{P}(\mathbb{F}_{16}^3)$ in a single Singer cycle. The line $\{c_0 + c_1 \beta + c_2 \beta^2 : c_2 = 0\}$ yields the Singer difference set
$$D = \{0, 1, 3, 7, 15, 31, 63, 90, 116, 127, 136, 181, 194, 204, 233, 238, 255\} \subset \mathbb{Z}/273\mathbb{Z},$$
with $|D| = 17$ and all $17 \cdot 16 = 272$ nonzero differences $(a - b) \bmod 273$ ($a, b \in D$, $a \ne b$) distinct. Thus the lines of $\mathrm{PG}(2, 16)$ are precisely the $273$ cyclic shifts $\ell_r = \{(d + r) \bmod 273 : d \in D\}$ ($0 \le r < 273$), so $\mathbf{H}_{\mathrm{PG}(2,16)}$ is a $273 \times 273$ circulant matrix of row/column weight $17$, defining the cyclic $[273, 191, 18]$ binary linear code $\mathcal{C}_{\mathrm{PG}(2,16)}$ (verified $\operatorname{rank}_{\mathbb{F}_2}(\mathbf{H}) = 82 = 3^4 + 1$, so $k = 273 - 82 = 191$).

Define the $61$-point subset $S \subset \mathbb{Z}/273\mathbb{Z}$:
```text
S = [
    3, 6, 7, 16, 18, 19, 20, 28, 29, 30, 31, 36, 45, 49, 53, 56,
    71, 82, 84, 92, 94, 98, 99, 100, 102, 111, 113, 114, 117, 118,
    124, 125, 127, 128, 139, 149, 158, 161, 164, 168, 176, 179,
    186, 189, 194, 196, 203, 204, 207, 220, 230, 231, 232, 238,
    240, 246, 249, 253, 261, 267, 270
]
```
Let $\mathbf{1}_S \in \{0, 1\}^{273}$ be its indicator vector, and let $\boldsymbol{\omega} = 2\mathbf{1}_S \in \{0, 2\}^{273}$ be its smallest positive integer rescaling that reduces modulo $2$ to a codeword (per the convention in `Ohio.tex:L454–463`).

## Proof of All Required Properties

### 1. Exact Secant Histogram

Counting $c_r = |\ell_r \cap S|$ across all $273$ lines $\ell_r$ yields:

| $c_r = |\ell_r \cap S|$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Lines | $3$ | **$0$** | $74$ | $58$ | $46$ | $45$ | $29$ | $13$ | $4$ | $1$ |

Checks:
- Total lines: $3 + 0 + 74 + 58 + 46 + 45 + 29 + 13 + 4 + 1 = 273$.
- Total point-line incidences: $74\cdot 2 + 58\cdot 3 + 46\cdot 4 + 45\cdot 5 + 29\cdot 6 + 13\cdot 7 + 4\cdot 8 + 1\cdot 9 = 1037 = 61 \cdot 17$.
- Total point-pair incidences: $\sum_{r=0}^{272} \binom{c_r}{2} = 1830 = \binom{61}{2}$.

### 2. Fundamental Cone Feasibility ($\mathbf{1}_S, 2\mathbf{1}_S \in \mathcal{K}(\mathbf{H}_{\mathrm{PG}(2,16)})$)

For any binary indicator $\mathbf{1}_S$, the nonnegativity inequalities $(\mathbf{1}_S)_i \ge 0$ hold trivially. For each line $\ell_r$ and each $i \in \ell_r$, the fundamental cone inequality is
$$\sum_{i' \in \ell_r \setminus \{i\}} (\mathbf{1}_S)_{i'} - (\mathbf{1}_S)_i = \begin{cases} c_r \ge 0 & \text{if } i \notin S,\\ c_r - 2 & \text{if } i \in S. \end{cases}$$
Because no line has $c_r = 1$ (there are $0$ unisecants), every $i \in \ell_r \cap S$ lies on a line with $c_r \ge 2$, so $c_r - 2 \ge 0$. Hence all $273 + 273 \cdot 17 = 4{,}914$ defining inequalities of $\mathcal{K}(\mathbf{H}_{\mathrm{PG}(2,16)})$ hold for $\mathbf{1}_S$, and by positive homogeneity for $2\mathbf{1}_S$.

### 3. Minimality (Extreme Ray of $\mathcal{K}(\mathbf{H}_{\mathrm{PG}(2,16)})$, $\operatorname{rank}_{\mathbb{R}} = 272 = n - 1$)

Consider the following tight defining equations satisfied by $\mathbf{1}_S$ (and $2\mathbf{1}_S$):
1. For each $i \notin S$ ($273 - 61 = 212$ equations): $\omega_i = 0$.
2. For each $2$-secant line $\ell_r$ with $\ell_r \cap S = \{a, b\}$ ($74$ lines): choosing $i = a$ gives
   $$\sum_{i' \in \ell_r \setminus \{a\}} \omega_{i'} - \omega_a = 0.$$
   For any vector $\mathbf{v} \in \mathbb{R}^{273}$ satisfying all equations in (1), every term with $i' \notin S$ vanishes, reducing this equation to $v_b - v_a = 0$, i.e., $v_a = v_b$.

Let $G_2(S)$ be the graph on vertex set $S$ ($|S| = 61$) whose edges are the $74$ pairs $\{a, b\} = \ell_r \cap S$ coming from $2$-secants. Depth-first search (DFS) from vertex $3 \in S$ visits all $61$ vertices of $S$ (verified explicitly in `verify.py` via a $60$-edge spanning tree). Hence any $\mathbf{v} \in \mathbb{R}^{273}$ satisfying the tight equations has $v_i = 0$ for all $i \notin S$ and $v_u = v_w$ for all $u, w \in S$, so $\mathbf{v} \in \mathbb{R}\mathbf{1}_S$.

Therefore $\dim_{\mathbb{R}} \ker(A_{\mathrm{tight}}) \le 1$, while $\mathbf{1}_S \in \ker(A_{\mathrm{tight}})$ is nonzero, so $\dim_{\mathbb{R}} \ker(A_{\mathrm{tight}}) = 1$ and $\operatorname{rank}_{\mathbb{R}}(A_{\mathrm{tight}}) = 273 - 1 = 272 = n - 1$. (Equivalently, the $212$ nonnegativity rows for $i \notin S$ together with the $60$ spanning-tree $2$-secant rows form $272$ linearly independent tight rows over $\mathbb{R}$.) Thus $\mathbf{1}_S$ and $2\mathbf{1}_S$ generate an extreme ray of $\mathcal{K}(\mathbf{H}_{\mathrm{PG}(2,16)})$ and are minimal pseudo-codewords under `Ohio.tex:L412–416, L448–451`.

### 4. Explicit Membership $\frac{1}{2}\mathbf{1}_S \in \mathcal{P}(\mathbf{H}_{\mathrm{PG}(2,16)})$

To exhibit a literal pseudo-codeword inside the fundamental polytope $\mathcal{P}(\mathbf{H}_{\mathrm{PG}(2,16)})$ on the same extreme ray, take $\mathbf{x} = \frac{1}{2}\mathbf{1}_S$. For every line $\ell_r$ with $c_r = |\ell_r \cap S|$, write $\mathbf{x}|_{\ell_r}$ as an explicit convex combination of local even-weight vectors in $\mathcal{C}_r$:
- **$c_r = 0$ ($3$ lines):** weight $1$ on $\mathbf{0}$ (marginal $0$ on all $j \in \ell_r$).
- **$c_r \ge 2$ even ($74 + 46 + 29 + 4 = 153$ lines):** weight $\frac{1}{2}$ on $\mathbf{1}_{\ell_r \cap S}$ (even weight $c_r$) and weight $\frac{1}{2}$ on $\mathbf{0}$ (even weight $0$). Every $j \in \ell_r \cap S$ has marginal $\frac{1}{2}$; every $j \in \ell_r \setminus S$ has marginal $0$.
- **$c_r \ge 3$ odd ($58 + 45 + 13 + 1 = 117$ lines):** weight $\frac{1}{2(c_r - 1)}$ on each of the $c_r$ vectors $\mathbf{1}_{(\ell_r \cap S) \setminus \{p\}}$ ($p \in \ell_r \cap S$, each of even weight $c_r - 1$), and weight $\frac{c_r - 2}{2(c_r - 1)} > 0$ on $\mathbf{0}$ (even weight $0$). The weights sum to $\frac{c_r + (c_r - 2)}{2(c_r - 1)} = 1$. Each $j \in \ell_r \cap S$ appears in exactly $c_r - 1$ of the $c_r$ subsets, giving marginal $\frac{c_r - 1}{2(c_r - 1)} = \frac{1}{2}$; each $j \in \ell_r \setminus S$ has marginal $0$.

Hence $\frac{1}{2}\mathbf{1}_S \in \bigcap_{r=0}^{272} \operatorname{conv}(\mathcal{C}_r) = \mathcal{P}(\mathbf{H}_{\mathrm{PG}(2,16)})$. (Moreover, $2\mathbf{1}_S \in \mathbb{Z}_{\ge 0}^{273}$ trivially reduces to $\mathbf{0}$ modulo $2$, fulfilling the scaling convention of `Ohio.tex:L454–463`.)

### 5. Not a Codeword (and Not a Scalar Multiple of Any Codeword)

There are $58 + 45 + 13 + 1 = 117$ lines with odd intersection $c_r$ with $S$. Thus $\mathbf{H}\mathbf{1}_S \not\equiv \mathbf{0} \pmod 2$, so $\mathbf{1}_S \notin \mathcal{C}_{\mathrm{PG}(2,16)}$. Since every nonzero codeword lies in $\{0, 1\}^{273}$, the only positive scalar $\alpha$ with $\alpha \mathbf{1}_S \in \{0, 1\}^{273}$ is $\alpha = 1$, so no positive scalar multiple of $\mathbf{1}_S$ (in particular neither $\mathbf{1}_S$ nor $2\mathbf{1}_S$) is a nonzero codeword (or a multiple of a nonzero minimal codeword).

### 6. Exact Pseudo-Weight Violation

Using `Ohio.tex:L483–489`:
- $\|\mathbf{1}_S\|_1 = 61$, $\|\mathbf{1}_S\|_2^2 = 61$, so $w_p(\mathbf{1}_S) = \frac{61^2}{61} = 61$.
- $\|2\mathbf{1}_S\|_1 = 122$, $\|2\mathbf{1}_S\|_2^2 = 244$, so $w_p(2\mathbf{1}_S) = \frac{122^2}{244} = 61$.
- For $q = 16$, the conjectured upper bound is $\frac{(2q+1)^2}{q+2} = \frac{33^2}{18} = \frac{1089}{18} = \frac{121}{2} = 60.5$.
- In exact integer cross-multiplication: $18 \cdot 61^2 = 66{,}978 > 66{,}429 = 1089 \cdot 61$ (equivalently $2 \cdot 61 = 122 > 121$).

Thus $\boldsymbol{\omega} = 2\mathbf{1}_S$ (and every positive multiple $\alpha\mathbf{1}_S$ on its extreme ray) is a minimal pseudo-codeword of $\mathcal{C}_{\mathrm{PG}(2,16)}$ that is not a codeword (nor a multiple of a codeword) and strictly violates `Ohio.tex:L896–901`.

## Verification

Run `python3 -B -W error -u targets/smarandache-cs0510049-pg216-max-pcw/verify.py`. The script uses zero imports and pure integer arithmetic (zero floats, zero complex literals, zero division/power AST nodes) and checks:
1. $\mathbb{F}_{16} = \mathbb{F}_2[\alpha]/(\alpha^4 + \alpha + 1)$ field axioms and irreducibility of $x^3 + \alpha x + \alpha$ over $\mathbb{F}_{16}$.
2. $\mathrm{PG}(2, 16)$ incidence axioms and exact Singer-cycle isomorphism mapping all $273$ projective lines onto the $273$ cyclic shifts of $D$ mod $273$ (plus all $272$ nonzero differences distinct).
3. $\operatorname{rank}_{\mathbb{F}_2}(\mathbf{H}_{\mathrm{PG}(2,16)}) = 82 = 3^4 + 1$ ($k = 191$).
4. Exact secant histogram and all $4{,}914$ fundamental-cone inequalities for both $\mathbf{1}_S$ and $2\mathbf{1}_S$.
5. DFS connectivity of $G_2(S)$ on all $61$ vertices via an explicit $60$-edge spanning tree, confirming $\operatorname{rank}_{\mathbb{R}}(A_{\mathrm{tight}}) = 272 = n - 1$ (and exact kernel dimension $1$).
6. Exact integer-scaled membership $\frac{1}{2}\mathbf{1}_S \in \mathcal{P}(\mathbf{H}_{\mathrm{PG}(2,16)})$ across all $273$ lines.
7. Non-codeword status (`117` odd-weight lines, $2\mathbf{1}_S \equiv \mathbf{0} \pmod 2$).
8. Exact pseudo-weight inequality $w_p(\mathbf{1}_S) = w_p(2\mathbf{1}_S) = 61 > 121/2 = 60.5$.
