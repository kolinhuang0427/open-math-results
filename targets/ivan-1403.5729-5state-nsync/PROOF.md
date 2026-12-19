# Undecidability of 4-State (and Hence 5-State) $\mathbb{N}$-Synchronizability

**Target:** Conjecture in Section 5 of Szabolcs Iván, *"Synchronizing weighted automata"*, `arXiv:1403.5729v3` [cs.FL] (AFL 2014, EPTCS 151, pp. 301–313, `doi:10.4204/EPTCS.151.21`), asking whether $\mathbb{N}$-synchronizability of $5$-state automata is undecidable.

> **Theorem 1.** For every fixed integer $n \ge 4$, the $\mathbb{N}$-synchronizability problem for $n$-state weighted automata (i.e., deciding whether a finite set $\mathcal{M} \subseteq \mathbb{N}^{n\times n}$ generates a synchronizing matrix in its multiplicative subsemigroup $\langle \mathcal{M} \rangle$) is undecidable. In fact, it is undecidable even for sets of $k + 2$ matrices (hence $9$ matrices using the $7$-tile undecidability of FPCP), and more generally for $\mathbb{K}$-synchronizability in every semiring $\mathbb{K}$ into which $\mathbb{N}$ embeds (i.e., where $1$ has infinite order in $(K, +, 0)$).

*(This confirms Iván's conjecture for $n = 5$ and strengthens his Theorem 2 from $n = 6$ down to $n = 4$.)*

---

## 1. Setup and Conventions

Recall that a matrix $M \in \mathbb{N}^{n\times n}$ is **synchronizing** if there exist a column index $q \in [n]$ and an integer $K \in \mathbb{N}$ with $K \ge 1$ such that $M_{i,q} = K$ for all $i \in [n]$ and $M_{i,j} = 0$ for all $i \in [n]$ and all $j \ne q$. A finite set $\mathcal{M} \subseteq \mathbb{N}^{n\times n}$ is **synchronizable** if some nonempty product $M_1 \cdots M_m$ ($m \ge 1$, $M_r \in \mathcal{M}$) is synchronizing.

We reduce from the **Fixed Post Correspondence Problem (FPCP)** with the *last* tile fixed (as defined in Section 4.2 of `arXiv:1403.5729v3`): given $k \ge 1$ pairs $\{(u_i, v_i) : i \in [k]\}$ of nonempty binary words, does there exist $t \ge 1$ and indices $i_1, \dots, i_t \in [k]$ with $i_t = 1$ such that $u_{i_1} \cdots u_{i_t} = v_{i_1} \cdots v_{i_t}$?

Relabeling the binary alphabet $\{0, 1\}$ to $\{1, 2\}$, assume $u_i, v_i \in \{1, 2\}^+$ for all $i \in [k]$. For any word $w = a_0 a_1 \cdots a_{m-1} \in \{1, 2\}^*$ ($m = |w| \ge 0$), define its **little-endian base-$4$ value**:
$$\mathrm{int}(w) := \sum_{j=0}^{m-1} a_j 4^j \in \mathbb{N},$$
with $\mathrm{int}(\varepsilon) = 0$ for the empty word $\varepsilon$ ($|\varepsilon| = 0$).

**Elementary properties of $\mathrm{int}$:**
1. **Concatenation:** For all $w, z \in \{1, 2\}^*$, $\mathrm{int}(wz) = \mathrm{int}(w) + 4^{|w|} \mathrm{int}(z)$.
2. **Positivity:** For all $w \in \{1, 2\}^+$, $\mathrm{int}(w) \ge 1$.
3. **Injectivity:** For all $w, z \in \{1, 2\}^*$, $\mathrm{int}(w) = \mathrm{int}(z) \iff w = z$. *(Proof by induction on $\min(|w|, |z|)$: $\mathrm{int}(w) = 0 \iff w = \varepsilon$; otherwise both words are nonempty, comparing $\mathrm{int}(w) \equiv \mathrm{int}(z) \pmod{4}$ matches the first letters $a_0 = b_0 \in \{1, 2\}$, and subtracting $a_0$ and dividing by $4$ finishes the induction.)*

---

## 2. The $4 \times 4$ Construction

For any pair of words $(u, v) \in \{1, 2\}^* \times \{1, 2\}^*$, define the $4 \times 4$ matrix over $\mathbb{N}$:
$$A(u, v) := \begin{pmatrix}
4^{|u|} & 0 & \mathrm{int}(u) & 0 \\
0 & 4^{|v|} & \mathrm{int}(v) & 0 \\
0 & 0 & 1 & 0 \\
0 & 0 & 0 & 1
\end{pmatrix}.$$

Note that $A(\varepsilon, \varepsilon) = I_4$, and by Property 1:
$$A(u, v) A(w, z) = \begin{pmatrix}
4^{|u|+|w|} & 0 & 4^{|u|}\mathrm{int}(w) + \mathrm{int}(u) & 0 \\
0 & 4^{|v|+|z|} & 4^{|v|}\mathrm{int}(z) + \mathrm{int}(v) & 0 \\
0 & 0 & 1 & 0 \\
0 & 0 & 0 & 1
\end{pmatrix} = A(uw, vz).$$
Hence $(u, v) \mapsto A(u, v)$ is a monoid homomorphism from $(\{1, 2\}^* \times \{1, 2\}^*, \cdot)$ into $\mathbb{N}^{4\times 4}$.

Given an FPCP instance $\{(u_i, v_i) : i \in [k]\}$ with $u_i, v_i \in \{1, 2\}^+$, define $\mathcal{M} := \{A_1, \dots, A_k, B, C\} \subseteq \mathbb{N}^{4\times 4}$ (total $|\mathcal{M}| = k + 2$) by:
$$A_i := A(u_i, v_i) \quad (i \in [k]), \qquad
B := \begin{pmatrix}
1 & 0 & 0 & 0 \\
0 & 1 & 0 & 0 \\
1 & 0 & 0 & 0 \\
1 & 0 & 0 & 1
\end{pmatrix}, \qquad
C := \begin{pmatrix}
\mathrm{int}(u_1) & 0 & 0 & 0 \\
\mathrm{int}(v_1) & 0 & 0 & 0 \\
1 & 0 & 0 & 0 \\
0 & 0 & 0 & 0
\end{pmatrix}.$$

Clearly $\mathcal{M}$ is computable from the FPCP instance in polynomial time.

---

## 3. Correctness ($\{(u_i, v_i)\}$ is a YES-instance $\iff$ $\mathcal{M}$ is synchronizable)

### ($\Rightarrow$) Completeness

Suppose $u_{i_1} \cdots u_{i_{t-1}} u_1 = v_{i_1} \cdots v_{i_{t-1}} v_1$ for some $t \ge 1$ and $i_1, \dots, i_{t-1} \in [k]$. Set $w := u_{i_1} \cdots u_{i_{t-1}}$ and $z := v_{i_1} \cdots v_{i_{t-1}}$ (with $w = z = \varepsilon$ if $t = 1$). Then $A_{i_1} \cdots A_{i_{t-1}} = A(w, z)$, and direct multiplication yields:
$$A(w, z) C = \begin{pmatrix}
4^{|w|}\mathrm{int}(u_1) + \mathrm{int}(w) & 0 & 0 & 0 \\
4^{|z|}\mathrm{int}(v_1) + \mathrm{int}(z) & 0 & 0 & 0 \\
1 & 0 & 0 & 0 \\
0 & 0 & 0 & 0
\end{pmatrix}
= \begin{pmatrix}
\mathrm{int}(w u_1) & 0 & 0 & 0 \\
\mathrm{int}(z v_1) & 0 & 0 & 0 \\
1 & 0 & 0 & 0 \\
0 & 0 & 0 & 0
\end{pmatrix},$$
and therefore
$$B A_{i_1} \cdots A_{i_{t-1}} C = B A(w, z) C = \begin{pmatrix}
\mathrm{int}(w u_1) & 0 & 0 & 0 \\
\mathrm{int}(z v_1) & 0 & 0 & 0 \\
\mathrm{int}(w u_1) & 0 & 0 & 0 \\
\mathrm{int}(w u_1) & 0 & 0 & 0
\end{pmatrix}.$$
Since $w u_1 = z v_1 \in \{1, 2\}^+$, we have $\mathrm{int}(w u_1) = \mathrm{int}(z v_1) \ge 1$, so $B A_{i_1} \cdots A_{i_{t-1}} C \in \langle \mathcal{M} \rangle$ is synchronizing (with column $q = 1$).

### ($\Leftarrow$) Soundness

Suppose $\langle \mathcal{M} \rangle$ contains a synchronizing matrix $P$.

**Step 1 ($C$ must occur in $P$).** Every generator $M \in \{A_1, \dots, A_k, B\}$ satisfies $M_{1,1} \ge 1$ and $M_{2,2} \ge 1$. Since all entries are nonnegative, induction on word length gives $X_{1,1} \ge 1$ and $X_{2,2} \ge 1$ for every $X \in \langle \{A_1, \dots, A_k, B\} \rangle$. Because these positive entries lie in two distinct columns ($1$ and $2$), no product without $C$ is even location-synchronizing. Hence $C$ occurs at least once in $P$.

**Step 2 (Truncate at the first occurrence of $C$).** Factor $P = X C Y$, where $X \in \langle \{A_1, \dots, A_k, B\} \rangle \cup \{I_4\}$ contains no occurrence of $C$, and $Y \in \langle \mathcal{M} \rangle \cup \{I_4\}$. We claim $X C$ is synchronizing.

This is immediate if $Y = I_4$. Otherwise, since columns $2, 3, 4$ of $C$ are all zero, columns $2, 3, 4$ of $XC$ are also all zero. Write $c = (c_1, c_2, c_3, c_4)^T \in \mathbb{N}^4$ for column $1$ of $XC$. Then for all $i, j \in [4]$,
$$(X C Y)_{i, j} = c_i \cdot Y_{1, j}.$$
Since $P = X C Y$ is synchronizing, there exist $q \in [4]$ and $K \ge 1$ such that $c_i \cdot Y_{1, q} = K$ for every $i \in [4]$. In particular $Y_{1, q} \ge 1$, and cancelling $Y_{1, q}$ in $\mathbb{N}$ gives $c_1 = c_2 = c_3 = c_4 \ge 1$. Since columns $2, 3, 4$ of $XC$ are zero, $XC$ is synchronizing.

**Step 3 ($B$ must occur in $X$).** If $X$ contains no occurrence of $B$, then $X = A(u, v)$ for some $u, v \in \{1, 2\}^*$, so column $1$ of $XC$ is $(\mathrm{int}(u u_1), \mathrm{int}(v v_1), 1, 0)^T$. Its $4$th entry is $0$, contradicting that $XC$ is synchronizing.

**Step 4 (Exact form of $XC$ when $B$ occurs $n \ge 1$ times).** Write
$$X = A(u', v') \cdot B A(w_n, z_n) \cdot B A(w_{n-1}, z_{n-1}) \cdots B A(w_1, z_1),$$
where $n \ge 1$ is the number of occurrences of $B$ in $X$, each $(w_r, z_r)$ is the product of a (possibly empty) sequence of tiles from $\{(u_i, v_i) : i \in [k]\}$, and $(u', v') = (u_{j_1} \cdots u_{j_\ell}, v_{j_1} \cdots v_{j_\ell})$ for some $\ell \ge 0$ and $j_1, \dots, j_\ell \in [k]$.

For $r = 1, \dots, n$, set $M_r := B A(w_r, z_r) \cdots B A(w_1, z_1) C$. Since columns $2, 3, 4$ of $C$ are zero, columns $2, 3, 4$ of every $M_r$ are zero.

**Claim.** For every $r \ge 1$, column $1$ of $M_r$ has the form $(x_r, y_r, x_r, x_r + d_r)^T$ with integers $x_r, y_r \ge 1$ and $d_r \ge 0$, where $d_1 = 0$ and $d_r \ge 1$ for all $r \ge 2$.

*Proof by induction on $r$.*
- **Base case ($r = 1$):** From the completeness calculation, column $1$ of $M_1 = B A(w_1, z_1) C$ is $(\mathrm{int}(w_1 u_1), \mathrm{int}(z_1 v_1), \mathrm{int}(w_1 u_1), \mathrm{int}(w_1 u_1))^T$, so $x_1 = \mathrm{int}(w_1 u_1) \ge 1$, $y_1 = \mathrm{int}(z_1 v_1) \ge 1$, and $d_1 = 0$.
- **Inductive step ($r \to r + 1$):** For $M_{r+1} = B A(w_{r+1}, z_{r+1}) M_r$, first multiplying by $A(w_{r+1}, z_{r+1})$ gives column $1$:
  $$\begin{pmatrix}
  4^{|w_{r+1}|} x_r + \mathrm{int}(w_{r+1}) x_r \\
  4^{|z_{r+1}|} y_r + \mathrm{int}(z_{r+1}) x_r \\
  x_r \\
  x_r + d_r
  \end{pmatrix}.$$
  Multiplying on the left by $B$ yields column $1$ of $M_{r+1}$:
  $$\begin{pmatrix}
  x_{r+1} \\
  y_{r+1} \\
  x_{r+1} \\
  x_{r+1} + x_r + d_r
  \end{pmatrix},$$
  where $x_{r+1} := (4^{|w_{r+1}|} + \mathrm{int}(w_{r+1})) x_r \ge x_r \ge 1$, $y_{r+1} := 4^{|z_{r+1}|} y_r + \mathrm{int}(z_{r+1}) x_r \ge y_r \ge 1$, and $d_{r+1} := x_r + d_r \ge x_r \ge 1$. $\blacksquare$

Now $XC = A(u', v') M_n$ has columns $2, 3, 4$ equal to zero and column $1$ equal to:
$$\begin{pmatrix}
(4^{|u'|} + \mathrm{int}(u')) x_n \\
4^{|v'|} y_n + \mathrm{int}(v') x_n \\
x_n \\
x_n + d_n
\end{pmatrix}.$$
Since $XC$ is synchronizing, all four entries are equal:
1. Comparing entries $1$ and $3$: $(4^{|u'|} + \mathrm{int}(u')) x_n = x_n$. Since $x_n \ge 1$, dividing by $x_n$ gives $4^{|u'|} + \mathrm{int}(u') = 1$. Since $4^{|u'|} \ge 1$ with equality iff $|u'| = 0$, and $\mathrm{int}(u') \ge 0$, we must have $|u'| = 0$, i.e., $u' = \varepsilon$. Because every tile word $u_i$ is nonempty, this forces $\ell = 0$ and hence $v' = \varepsilon$.
2. Comparing entries $3$ and $4$: $x_n = x_n + d_n$, so $d_n = 0$. By the Claim, this forces $n = 1$.
3. Thus $XC = M_1$, and comparing entries $1$ and $2$ yields $\mathrm{int}(w_1 u_1) = \mathrm{int}(z_1 v_1)$. By injectivity of $\mathrm{int}$ on $\{1, 2\}^*$, we conclude $w_1 u_1 = z_1 v_1$.

Writing $(w_1, z_1) = (u_{i_1} \cdots u_{i_{t-1}}, v_{i_1} \cdots v_{i_{t-1}})$ ($t \ge 1$), the sequence $(i_1, \dots, i_{t-1}, 1)$ is a solution to the FPCP instance.

---

## 4. Extension to Every $n \ge 4$ (Including $n = 5$) and Every Semiring Containing $\mathbb{N}$

For any $M \in \mathbb{N}^{m \times m}$ ($m \ge 1$), define $\Phi(M) \in \mathbb{N}^{(m+1)\times(m+1)}$ by appending a zero last column and duplicating the first row as the last row:
$$\Phi(M) := \begin{pmatrix} M & \mathbf{0} \\ M_{1, *} & 0 \end{pmatrix}.$$
Then for all $M, N \in \mathbb{N}^{m \times m}$,
$$\Phi(M)\Phi(N) = \begin{pmatrix} MN & \mathbf{0} \\ M_{1, *} N & 0 \end{pmatrix} = \begin{pmatrix} MN & \mathbf{0} \\ (MN)_{1, *} & 0 \end{pmatrix} = \Phi(MN),$$
so $\Phi$ is a semigroup homomorphism. Moreover, $\Phi(P)$ is synchronizing if and only if $P$ is synchronizing (the appended column is all zero, and the appended row equals row $1$, so all entries in a column of $\Phi(P)$ are equal and positive iff the same holds for $P$). Iterating $\Phi$ from $m = 4$ gives a polynomial-time reduction from $4$-state $\mathbb{N}$-synchronizability to $n$-state $\mathbb{N}$-synchronizability for every fixed $n \ge 4$ (in particular $n = 5$).

Finally, in any semiring $\mathbb{K} = (K, +, \cdot, 0, 1)$ into which $\mathbb{N}$ embeds (i.e., the canonical semiring homomorphism $\iota : \mathbb{N} \to K$, $m \mapsto \underbrace{1 + \cdots + 1}_{m}$, is injective), every matrix in $\langle \iota(\mathcal{M}) \rangle$ equals $\iota(P)$ for the corresponding $P \in \langle \mathcal{M} \rangle \subseteq \mathbb{N}^{n\times n}$. Because $\iota$ is injective and maps $0 \mapsto 0$, $\iota(P)$ is synchronizing over $\mathbb{K}$ if and only if $P$ is synchronizing over $\mathbb{N}$. Hence the exact same $n \times n$ matrices ($n \ge 4$) show that $\mathbb{K}$-synchronizability is undecidable for every fixed $n \ge 4$.

*(Remark: The $n$-state construction preserves the number of generators $|\mathcal{M}| = k + 2$, so using the $k = 7$ undecidability of FPCP cited in Section 4.2 of `arXiv:1403.5729v3`, $\mathbb{N}$-synchronizability is already undecidable for $9$ matrices of size $4 \times 4$ — and for $9$ matrices of size $n \times n$ for every $n \ge 4$.)* $\square$
