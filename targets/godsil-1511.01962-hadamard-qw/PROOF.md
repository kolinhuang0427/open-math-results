# Proof of the Godsil–Guo–Myklebust Hadamard Graph Conjecture (`arXiv:1511.01962v1`)

## Target Statement

Primary source: Chris Godsil, Krystal Guo, and Tor G. J. Myklebust, *Quantum Walks on Generalized Quadrangles*, `arXiv:1511.01962v1` (`math.CO`, `quant-ph`, 6 November 2015), `main.tex`, Section 1 (lines 198–234).

For a regular graph $X$ of valency $d$, the discrete-time Grover quantum walk transition matrix $U = U(X)$ is indexed by the arcs of $X$ and defined by
$$U_{wx,uv} = \begin{cases} \frac{2}{d} & \text{if } v = w \text{ and } u \ne x, \\ \frac{2}{d} - 1 & \text{if } v = w \text{ and } u = x, \\ 0 & \text{otherwise.} \end{cases}$$
Its positive support $S = S^+(U^3)$ has $(S)_{i,j} = 1$ if $(U^3)_{i,j} > 0$ and $0$ otherwise.

Given an $n \times n$ Hadamard matrix $H \in \{\pm 1\}^{n \times n}$ ($H H^T = H^T H = n I_n$), its *Hadamard graph* $X_H$ has $4n$ vertices $\{r_i^+, r_i^-, c_j^+, c_j^- : i, j \in [n]\}$ with edges $r_i^s \sim c_j^{s H_{ij}}$ for all $i, j \in [n]$ and $s \in \{\pm 1\}$. Thus $X_H$ is bipartite ($V_R \sqcup V_C$) and $n$-regular, with $4n^2$ arcs.

**Conjecture (`main.tex`, line 234).** *Hadamard graphs of order $n$ are also not distinguished by the procedure of Emms et al. [i.e., the spectrum of $S^+(U(X)^3)$] for $n = 4, 8, 16, 20$ and we conjecture that it is true for all $n$.*

---

## Theorem 1 (Exact Spectrum of $S^+(U(X_H)^3)$ for All Orders $n$)

Let $H \in \{\pm 1\}^{n \times n}$ be any Hadamard matrix of order $n$. For $n = 1$ and $n = 2$, $H$ is unique up to equivalence (hence $X_H$ is unique up to isomorphism). For every $n \ge 4$ (i.e. every $n = 4m$ with $m \ge 1$), the $4n^2 \times 4n^2$ matrix $S = S^+(U(X_H)^3)$ is **diagonalizable over $\mathbb{C}$** and has characteristic polynomial
$$\begin{aligned}
\chi_S(t) =\;& \Bigl(t^2 - \bigl((n-1)(\tfrac{n}{2}+1)\bigr)^2\Bigr) \cdot \Bigl(t^2 + \bigl(\tfrac{3n}{2}-1\bigr)\bigl(\tfrac{n}{2}+1\bigr)\Bigr)^{2n-2} \\
&\cdot \Bigl(t^2 - \bigl(\tfrac{n}{2}-1\bigr)^2\Bigr)^{\frac{(n-1)(n-2)}{2}} \cdot \Bigl(t^2 - \bigl(\tfrac{n}{2}+1\bigr)^2\Bigr)^{\frac{n(n-1)}{2}} \\
&\cdot \bigl(t^2 - 1\bigr)^{n(n-2)} \cdot \Bigl(t^2 - \bigl(\tfrac{n-2}{2}(\sqrt{n}-1)\bigr)^2\Bigr)^n \cdot \Bigl(t^2 - \bigl(\tfrac{n-2}{2}(\sqrt{n}+1)\bigr)^2\Bigr)^n.
\end{aligned}$$
In particular, $\chi_S(t)$ (and indeed the similarity class of $S$ over $\mathbb{C}$) depends **only on $n$**, so no pair of Hadamard graphs of the same order is distinguished by the spectrum of $S^+(U^3)$.

*(Note: For $n = 4$, note that $\frac{n}{2}-1 = 1 = \frac{n-2}{2}(\sqrt{n}-1)$ and $\frac{n}{2}+1 = 3 = \frac{n-2}{2}(\sqrt{n}+1)$, so those pairs of factors merge cleanly; the total degree is $2\bigl(1 + (2n-2) + \frac{(n-1)(n-2)}{2} + \frac{n(n-1)}{2} + n(n-2) + 2n\bigr) = 4n^2$.)*

---

## Proof

Assume $n \ge 4$ is the order of a Hadamard matrix $H$ (so $n$ is even and $H H^T = H^T H = n I_n$). Let $A = A(X_H)$ be the adjacency matrix of $X_H$.

### Step 1: Closed form of $S = S^+(U^3)$

First compute $A^2$. Because $X_H$ is bipartite, $(A^2)_{u,v} = 0$ if $u$ and $v$ lie in opposite parts. For $r_i^s, r_{i'}^t \in V_R$, a common neighbor $c_j^\alpha$ exists iff $s H_{ij} = \alpha = t H_{i'j}$, i.e. $H_{ij} H_{i'j} = st$.
- If $i = i'$: this holds for all $n$ indices $j$ when $s = t$ (giving $(A^2)_{r_i^s, r_i^s} = n$), and for $0$ indices when $s = -t$.
- If $i \ne i'$: since $\sum_{j=1}^n H_{ij} H_{i'j} = 0$ and each term is $\pm 1$, exactly $n/2$ indices $j$ satisfy $H_{ij} H_{i'j} = st$, giving $(A^2)_{r_i^s, r_{i'}^t} = n/2$.

By $H^T H = n I_n$, the exact same holds in $V_C$: $(A^2)_{c_j^s, c_{j'}^t} = n/2$ iff $j \ne j'$, $n$ iff $(j, s) = (j', t)$, and $0$ iff $j = j', s = -t$.

Let $U' := U^T$, so $U'_{(a,b),(c,d)} = \frac{2}{n} Q_{(a,b),(c,d)} - P_{(a,b),(c,d)}$, where $Q_{(a,b),(c,d)} = \delta_{b,c}$ and $P_{(a,b),(c,d)} = \delta_{a,d}\delta_{b,c}$. Since $S^+(U^3) = S^+((U')^3)^T$ has the exact same spectrum and diagonalizability as $S' := S^+((U')^3)$, we compute $(U')^3$ and $S'$.

Using $P^2 = I$ and evaluating each monomial on arcs $(a,b)$ and $(c,d)$ ($a \sim b$, $c \sim d$):
- $(Q^2)_{(a,b),(c,d)} = \sum_{(u,v)} \delta_{b,u}\delta_{v,c} = A_{b,c}$;
- $(Q^3)_{(a,b),(c,d)} = \sum_{(u,v)} A_{b,u}\delta_{v,c} = \sum_{u \sim c} A_{b,u} = (A^2)_{b,c}$;
- $(Q^2 P)_{(a,b),(c,d)} = (Q^2)_{(a,b),(d,c)} = A_{b,d}$;
- $(P Q^2)_{(a,b),(c,d)} = (Q^2)_{(b,a),(c,d)} = A_{a,c}$;
- $(Q P)_{(a,b),(u,v)} = Q_{(a,b),(v,u)} = \delta_{b,v}$, so $(Q P Q)_{(a,b),(c,d)} = \sum_{(u,v)} \delta_{b,v}\delta_{v,c} = n\delta_{b,c}$ (as $\deg(c) = n$);
- $(Q P^2)_{(a,b),(c,d)} = (P^2 Q)_{(a,b),(c,d)} = \delta_{b,c}$;
- $(P Q P)_{(a,b),(c,d)} = Q_{(b,a),(d,c)} = \delta_{a,d}$;
- $(P^3)_{(a,b),(c,d)} = P_{(a,b),(c,d)} = \delta_{a,d}\delta_{b,c}$.

Expanding $(U')^3 = (\frac{2}{n} Q - P)^3$, the $\delta_{b,c}$ coefficients cancel ($-\frac{4}{n^2}\cdot n + \frac{2}{n} + \frac{2}{n} = 0$), leaving
$$((U')^3)_{(a,b),(c,d)} = \frac{8}{n^3}(A^2)_{b,c} - \frac{4}{n^2}(A_{b,d} + A_{a,c}) + \frac{2}{n}\delta_{a,d} - \delta_{a,d}\delta_{b,c}.$$
We evaluate the sign across the three possible values of $(A^2)_{b,c} \in \{0, n/2, n\}$ (using $n \ge 4$):
- **$(A^2)_{b,c} = n$ ($b = c$):** Here $A_{b,d} = A_{c,d} = 1$ and $A_{a,c} = A_{a,b} = 1$, so the entry is $\frac{2}{n}\delta_{a,d} - \delta_{a,d} = (\frac{2}{n} - 1)\delta_{a,d} \le 0$.
- **$(A^2)_{b,c} = 0$:** Here $a \ne d$ (since $a = d$ gives the common neighbor $a$ of $b$ and $c$, forcing $(A^2)_{b,c} \ge 1$), so the entry is $-\frac{4}{n^2}(A_{b,d} + A_{a,c}) \le 0$.
- **$(A^2)_{b,c} = n/2$:** The entry is $\frac{4}{n^2}(1 - A_{b,d} - A_{a,c}) + \frac{2}{n}\delta_{a,d}$.
  - If $a = d$: then $A_{b,d} = A_{a,c} = 1$, giving $\frac{2n - 4}{n^2} > 0$ (since $n \ge 4$).
  - If $a \ne d$: the entry is strictly positive iff $A_{b,d} = A_{a,c} = 0$.

Therefore,
$$S'_{(a,b),(c,d)} = \mathbf{1}\Bigl[(A^2)_{b,c} = \tfrac{n}{2} \;\wedge\; \bigl((A_{b,d} = 0 \wedge A_{a,c} = 0) \vee a = d\bigr)\Bigr]. \tag{1}$$

---

### Step 2: Exact orthogonal reduction to $M^+ \oplus M^-$

Partition the $4n^2$ arcs into four ordered blocks of size $n^2$, each indexed by $(i, j) \in [n]^2$:
$$\mathrm{RC}^+(i, j) = (r_i^+, c_j^{H_{ij}}), \quad \mathrm{RC}^-(i, j) = (r_i^-, c_j^{-H_{ij}}), \quad \mathrm{CR}^+(i, j) = (c_j^{H_{ij}}, r_i^+), \quad \mathrm{CR}^-(i, j) = (c_j^{-H_{ij}}, r_i^-).$$
Define $n^2 \times n^2$ matrices indexed by $((i, j), (i', j')) \in [n]^2 \times [n]^2$:
- $J$ (all ones), $(J_r)_{(i,j),(i',j')} = \delta_{i,i'}$, $(J_c)_{(i,j),(i',j')} = \delta_{j,j'}$, $I = I_{n^2}$;
- $R_{(i,j),(i',j')} = H_{ij} H_{i'j}$, $C_{(i,j),(i',j')} = H_{ij'} H_{i'j'} = (R^T)_{(i,j),(i',j')}$, and $X := R \odot C$ (entrywise product, so $X_{(i,j),(i',j')} = H_{ij} H_{i'j} H_{ij'} H_{i'j'}$).

Since $(A^2)_{b,c} = n/2$ holds only when $b$ and $c$ lie in the same part of $X_H$, the matrix $S'$ only connects $\mathrm{RC}^\pm$ to $\mathrm{CR}^\pm$ and vice versa.

For an arc $(a, b) = \mathrm{RC}^s(i, j)$ and $(c, d) = \mathrm{CR}^t(i', j')$ ($s, t \in \{\pm 1\}$; set $\sigma = st \in \{\pm 1\}$):
- $(A^2)_{b,c} = n/2 \iff j \ne j'$;
- $A_{b,d} = 1 \iff s H_{ij} = t H_{i'j} \iff \sigma = R_{(i,j),(i',j')}$;
- $A_{a,c} = 1 \iff t H_{i'j'} = s H_{ij'} \iff \sigma = C_{(i,j),(i',j')}$;
- $a = d \iff i = i' \text{ and } \sigma = +1$.

Hence the $\mathrm{RC}^s \to \mathrm{CR}^t$ block equals $B_1^+$ if $s = t$ and $B_1^-$ if $s = -t$. Setting $A_+ := B_1^+ + B_1^-$ and $A_- := B_1^+ - B_1^-$, check the four cases for $((i, j), (i', j'))$:
- $j = j'$: $B_1^+ = B_1^- = 0$, so $A_+ = 0$, $A_- = 0$.
- $j \ne j',\, i = i'$: here $R = C = +1$, so $B_1^+ = 1$ (via $a = d$) and $B_1^- = 1$ (via $\sigma = -1 \ne R, C$), giving $A_+ = 2$, $A_- = 0$.
- $j \ne j',\, i \ne i'$: $a \ne d$, so $B_1^+ = \mathbf{1}[R = C = -1]$ and $B_1^- = \mathbf{1}[R = C = +1]$. Thus $A_+ = \mathbf{1}[R = C] = \frac{1}{2}(1 + RC)$ and $A_- = -\frac{1}{2}(R + C)$.

Comparing case-by-case yields the exact matrix identities
$$A_+ = \tfrac{1}{2}(J + X) + J_r - J_c - I, \qquad A_- = -\tfrac{1}{2}(R + C) + R \odot J_c + C \odot J_r - I. \tag{2}$$
(Check $A_+$: $i=i',j=j'$ gives $1+1-1-1=0$; $i=i',j\ne j'$ gives $1+1=2$; $i\ne i',j=j'$ gives $1-1=0$; $i\ne i',j\ne j'$ gives $\frac{1+X}{2}$. Check $A_-$: $i=i',j=j'$ gives $-1+1+1-1=0$; $i=i',j\ne j'$ gives $-1+1=0$; $i\ne i',j=j'$ gives $-R+R=0$; $i\ne i',j\ne j'$ gives $-\frac{1}{2}(R+C)$.)

For $\mathrm{CR}^s(i, j) \to \mathrm{RC}^t(i', j')$, the vertices are $a = c_j^{s H_{ij}}, b = r_i^s, c = r_{i'}^t, d = c_{j'}^{t H_{i'j'}}$, which swaps the conditions $(i = i') \leftrightarrow (j = j')$ and $R \leftrightarrow C$, leaving $X$ and $A_-$ unchanged! Thus $B_2^+ + B_2^- = B_+ := \frac{1}{2}(J + X) + J_c - J_r - I$ and $B_2^+ - B_2^- = A_-$.

Conjugating $S' = \bigl(\begin{smallmatrix} 0 & B_1 \\ B_2 & 0 \end{smallmatrix}\bigr)$ by the orthogonal matrix $\frac{1}{\sqrt{2}}\bigl(\begin{smallmatrix} I & I \\ I & -I \end{smallmatrix}\bigr) \oplus \frac{1}{\sqrt{2}}\bigl(\begin{smallmatrix} I & I \\ I & -I \end{smallmatrix}\bigr)$ and swapping the second and third blocks yields an orthogonal similarity
$$S' \sim M^+ \oplus M^-, \qquad \text{where } M^+ = \begin{pmatrix} 0 & A_+ \\ B_+ & 0 \end{pmatrix}, \quad M^- = \begin{pmatrix} 0 & A_- \\ A_- & 0 \end{pmatrix}. \tag{3}$$

---

### Step 3: Exact spectrum and diagonalizability of $M^+$

Using only $H H^T = H^T H = n I_n$ and $H_{ij}^2 = 1$, we compute:
1. $(X^2)_{(i,j),(a,b)} = H_{ij} H_{ab} \Bigl(\sum_{i'=1}^n H_{i'j} H_{i'b}\Bigr)\Bigl(\sum_{j'=1}^n H_{ij'} H_{aj'}\Bigr) = H_{ij} H_{ab}(n\delta_{j,b})(n\delta_{i,a}) = n^2 \delta_{i,a}\delta_{j,b}$, so $X^2 = n^2 I$ (and $X^T = X$).
2. $(X J)_{(i,j),(a,b)} = H_{ij} \sum_{j'=1}^n H_{ij'} \sum_{i'=1}^n H_{i'j} H_{i'j'} = H_{ij} \sum_{j'=1}^n H_{ij'}(n\delta_{j,j'}) = n H_{ij}^2 = n J_{(i,j),(a,b)}$, so $X J = J X = n J$.
3. $(X J_r)_{(i,j),(a,b)} = H_{ij} H_{aj} \sum_{j'=1}^n H_{ij'} H_{aj'} = H_{ij} H_{aj}(n\delta_{i,a}) = n\delta_{i,a} = n (J_r)_{(i,j),(a,b)}$, so $X J_r = J_r X = n J_r$.
4. $(X J_c)_{(i,j),(a,b)} = H_{ij} H_{ib} \sum_{i'=1}^n H_{i'j} H_{i'b} = H_{ij} H_{ib}(n\delta_{j,b}) = n\delta_{j,b} = n (J_c)_{(i,j),(a,b)}$, so $X J_c = J_c X = n J_c$.

Hence the symmetric involution $T := \frac{1}{n} X$ ($T^2 = I$) commutes with the four mutually orthogonal projections summing to $I_{n^2}$:
$$E_{00} = \frac{J}{n^2}, \qquad E_{10} = \frac{J_r}{n} - \frac{J}{n^2}, \qquad E_{01} = \frac{J_c}{n} - \frac{J}{n^2}, \qquad E_{11} = I - \frac{J_r}{n} - \frac{J_c}{n} + \frac{J}{n^2},$$
which have ranks $1$, $n-1$, $n-1$, and $(n-1)^2$, respectively. Identities (2)–(4) show $T E_{00} = E_{00}$, $T E_{10} = E_{10}$, and $T E_{01} = E_{01}$. Since $\operatorname{tr}(T) = \frac{1}{n}\sum_{i,j} H_{ij}^4 = n$, we get
$$\operatorname{tr}(T E_{11}) = n - \bigl(1 + (n-1) + (n-1)\bigr) = -(n - 1).$$
Because $T$ is a symmetric involution restricted to $\operatorname{im}(E_{11})$ (dimension $(n-1)^2$), $\operatorname{im}(E_{11})$ splits orthogonally into a $(+1)$-eigenspace $E_{11}^+$ of dimension $\frac{(n-1)^2 - (n-1)}{2} = \frac{(n-1)(n-2)}{2}$ and a $(-1)$-eigenspace $E_{11}^-$ of dimension $\frac{(n-1)^2 + (n-1)}{2} = \frac{n(n-1)}{2}$.

Rewriting $A_+ = \frac{n^2}{2} E_{00} + \frac{n}{2} T + n E_{10} - n E_{01} - I$ and $B_+ = \frac{n^2}{2} E_{00} + \frac{n}{2} T - n E_{10} + n E_{01} - I$, both $A_+$ and $B_+$ act as scalars $(\alpha, \beta)$ on every one of these five orthogonal subspaces:

| Subspace | Dimension | $\alpha$ (on $A_+$) | $\beta$ (on $B_+$) | $\alpha\beta$ | Eigenvalues of $M^+$ |
|---|---|---|---|---|---|
| $E_{00}$ | $1$ | $(n-1)(\frac{n}{2}+1)$ | $(n-1)(\frac{n}{2}+1)$ | $\bigl((n-1)(\frac{n}{2}+1)\bigr)^2$ | $\pm (n-1)(\frac{n}{2}+1)$ (mult $1$ each) |
| $E_{10}$ | $n-1$ | $\frac{3n}{2}-1$ | $-(\frac{n}{2}+1)$ | $-(\frac{3n}{2}-1)(\frac{n}{2}+1)$ | $\pm i\sqrt{(\frac{3n}{2}-1)(\frac{n}{2}+1)}$ (mult $n-1$ each) |
| $E_{01}$ | $n-1$ | $-(\frac{n}{2}+1)$ | $\frac{3n}{2}-1$ | $-(\frac{3n}{2}-1)(\frac{n}{2}+1)$ | $\pm i\sqrt{(\frac{3n}{2}-1)(\frac{n}{2}+1)}$ (mult $n-1$ each) |
| $E_{11}^+$ | $\frac{(n-1)(n-2)}{2}$ | $\frac{n}{2}-1$ | $\frac{n}{2}-1$ | $(\frac{n}{2}-1)^2$ | $\pm (\frac{n}{2}-1)$ (mult $\frac{(n-1)(n-2)}{2}$ each) |
| $E_{11}^-$ | $\frac{n(n-1)}{2}$ | $-(\frac{n}{2}+1)$ | $-(\frac{n}{2}+1)$ | $(\frac{n}{2}+1)^2$ | $\pm (\frac{n}{2}+1)$ (mult $\frac{n(n-1)}{2}$ each) |

Since $\alpha\beta \ne 0$ in all five rows (as $n \ge 4$), each $2 \times 2$ block $\bigl(\begin{smallmatrix} 0 & \alpha \\ \beta & 0 \end{smallmatrix}\bigr)$ is diagonalizable over $\mathbb{C}$ with distinct eigenvalues $\pm\sqrt{\alpha\beta}$. Hence $M^+$ is diagonalizable over $\mathbb{C}$ with characteristic polynomial equal to the first two lines of $\chi_S(t)$.

---

### Step 4: Exact spectrum and diagonalizability of $M^-$

Note $A_-$ is real symmetric, so $M^- = \bigl(\begin{smallmatrix} 0 & A_- \\ A_- & 0 \end{smallmatrix}\bigr)$ is real symmetric (hence diagonalizable over $\mathbb{R}$) with eigenvalues $\{\pm \lambda : \lambda \in \operatorname{spec}(A_-)\}$.

Conjugate $A_-$ by the diagonal sign involution $D_H := \operatorname{diag}(H_{ij})$ ($D_H^2 = I_{n^2}$):
- $(D_H R D_H)_{(i,j),(i',j')} = H_{ij}^2 H_{i'j} H_{i'j'} = H_{i'j} H_{i'j'} =: W_{(i,j),(i',j')}$;
- $(D_H C D_H)_{(i,j),(i',j')} = H_{ij} H_{ij'} H_{i'j'}^2 = H_{ij} H_{ij'} = (W^T)_{(i,j),(i',j')}$;
- $(D_H (R \odot J_c) D_H)_{(i,j),(i',j')} = H_{ij}^2 H_{i'j}^2 \delta_{j,j'} = (J_c)_{(i,j),(i',j')}$;
- $(D_H (C \odot J_r) D_H)_{(i,j),(i',j')} = \delta_{i,i'} H_{ij} H_{ij'} = (D_H J_r D_H)_{(i,j),(i',j')}$ (since $(C \odot J_r)_{(i,j),(i',j')} = \delta_{i,i'} H_{ij'}^2 = \delta_{i,i'} = (J_r)_{(i,j),(i',j')}$).

Thus $\widetilde{A} := D_H A_- D_H$ satisfies
$$\widetilde{A} + I = J_c + D_H J_r D_H - \tfrac{1}{2}(W + W^T). \tag{4}$$
For each $k \in [n]$, define two vectors $x_k, y_k \in \mathbb{R}^{n^2}$ by
$$(x_k)_{(i,j)} := \frac{1}{\sqrt{n}}\,\delta_{i,k} H_{kj}, \qquad (y_k)_{(i,j)} := \frac{1}{n}\, H_{kj}.$$
By $H H^T = n I_n$ and $H^T H = n I_n$:
1. $\langle x_k, x_\ell \rangle = \delta_{k,\ell}$, $\langle y_k, y_\ell \rangle = \delta_{k,\ell}$, and $\langle x_k, y_\ell \rangle = \frac{1}{n^{3/2}} \sum_{j=1}^n H_{kj} H_{\ell j} = \frac{1}{\sqrt{n}}\,\delta_{k,\ell}$.
2. Direct entrywise checks give
   $$\begin{aligned}
   n\sum_{k=1}^n (y_k y_k^T)_{(i,j),(i',j')} &= \frac{1}{n}\sum_{k=1}^n H_{kj} H_{kj'} = \delta_{j,j'} = (J_c)_{(i,j),(i',j')}, \\
   n\sum_{k=1}^n (x_k x_k^T)_{(i,j),(i',j')} &= \sum_{k=1}^n \delta_{i,k}\delta_{i',k} H_{kj} H_{kj'} = \delta_{i,i'} H_{ij} H_{ij'} = (D_H J_r D_H)_{(i,j),(i',j')}, \\
   n^{3/2}\sum_{k=1}^n (y_k x_k^T)_{(i,j),(i',j')} &= \sum_{k=1}^n H_{kj}\delta_{i',k} H_{kj'} = H_{i'j} H_{i'j'} = W_{(i,j),(i',j')},
   \end{aligned}$$
   and taking transposes gives $n^{3/2} \sum_{k=1}^n x_k y_k^T = W^T$.

Substituting into (4),
$$\widetilde{A} + I = n\sum_{k=1}^n \left(x_k x_k^T + y_k y_k^T - \frac{\sqrt{n}}{2}(x_k y_k^T + y_k x_k^T)\right). \tag{5}$$
The $n$ two-dimensional subspaces $V_k := \operatorname{span}\{x_k, y_k\}$ ($k = 1, \dots, n$) are pairwise orthogonal, and since $|\langle x_k, y_k \rangle| = n^{-1/2} < 1$ (as $n \ge 4$), the vectors $x_k + y_k$ and $x_k - y_k$ are nonzero, orthogonal, and span $V_k$.
- On $\bigl(\bigoplus_{k=1}^n V_k\bigr)^\perp$, which has dimension $n^2 - 2n = n(n-2)$, (5) gives $(\widetilde{A} + I)v = 0$, so $\widetilde{A} v = -v$.
- On each $V_k$, using $x_k^T(x_k \pm y_k) = 1 \pm n^{-1/2}$ and $y_k^T(x_k \pm y_k) = \pm(1 \pm n^{-1/2})$:
  $$\begin{aligned}
  (\widetilde{A} + I)(x_k + y_k) &= n\bigl(1 + n^{-1/2}\bigr)\bigl(1 - \tfrac{\sqrt{n}}{2}\bigr)(x_k + y_k) = \bigl(-\tfrac{n\sqrt{n}}{2} + \tfrac{n}{2} + \sqrt{n}\bigr)(x_k + y_k), \\
  (\widetilde{A} + I)(x_k - y_k) &= n\bigl(1 - n^{-1/2}\bigr)\bigl(1 + \tfrac{\sqrt{n}}{2}\bigr)(x_k - y_k) = \bigl(\tfrac{n\sqrt{n}}{2} + \tfrac{n}{2} - \sqrt{n}\bigr)(x_k - y_k).
  \end{aligned}$$
  Subtracting $1$ yields the eigenvalues of $\widetilde{A}$ (hence of $A_-$):
  $$\lambda_+ = -\frac{n-2}{2}(\sqrt{n}-1) \quad (\text{mult } n), \qquad \lambda_- = \frac{n-2}{2}(\sqrt{n}+1) \quad (\text{mult } n), \qquad -1 \quad (\text{mult } n(n-2)).$$

Hence $M^-$ contributes the factor $(t^2 - 1)^{n(n-2)}\bigl(t^2 - (\frac{n-2}{2}(\sqrt{n}-1))^2\bigr)^n \bigl(t^2 - (\frac{n-2}{2}(\sqrt{n}+1))^2\bigr)^n$. Combining Steps 3 and 4 completes the proof. $\square$

---

## Exact Verification

`verify.py` (pure Python stdlib, exact integer/`Fraction` arithmetic, zero floating point) verifies:
1. Exact agreement between `S^+(U^3)` computed directly from the paper's definition of $U$ (lines 199–203) and closed form (1) on $H_4$, $H_8$, and Paley-$12$ ($H_{12}$).
2. Exact matrix identities (2), (3), (4), (5), $X^2 = n^2 I$, $X J = n J$, $X J_r = n J_r$, $X J_c = n J_c$, $\operatorname{tr}(X E_{11}) = n(1-n)$, and exact eigenvector equations for $x_k \pm y_k$ and all five subspaces of $M^+$ across:
   - $H_4$ (order $4$),
   - $H_8$ (order $8$),
   - Paley-$12$ (order $12$),
   - **4 pairwise inequivalent** Hadamard matrices of order $16$ (with quadrangle invariants $q = 28, 44, 76, 140$),
   - Paley-$20$ (order $20$),
   - **2 inequivalent** Hadamard matrices of order $24$ ($H_2 \otimes \text{Paley-}12$ with $q = 66$ and Paley-$24$ with $q = 0$).
3. Exact minimal-polynomial annihilation and exact trace/rank verification of every multiplicity in $\chi_S(t)$ (including $\mathbb{Q}(\sqrt{n})$ eigenvalues for non-square $n = 8, 12, 20, 24$!).
4. Prints `PASS`.
