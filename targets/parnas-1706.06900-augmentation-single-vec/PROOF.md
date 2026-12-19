# Settlement of Parnas–Shraibman (2017/2018) Open Problem 1 on Single-Vector Augmentation from Source Bases

## 1. Primary-Source Statement and Exact Disambiguation

### Source Citation
- **Authors:** Michal Parnas and Adi Shraibman
- **Title:** *The Augmentation Property of Binary Matrices for the Binary and Boolean Rank*
- **Preprint:** `arXiv:1706.06900v1` [cs.CC, math.CO], submitted 2017-06-21 (local TeX source: `augmentjournalfinal.tex`)
- **Journal:** *Linear Algebra and its Applications*, Vol. 556, pp. 70–99, November 2018, DOI: `10.1016/j.laa.2018.07.001`

### Definitions (Verbatim Formalism from `augmentjournalfinal.tex` §§1–2)
Let $A \in \{0,1\}^{n \times m}$ be a binary matrix.
- **Binary rank** $R_{\mathrm{binary}}(A)$ (`L125–128`, `L556–583`): minimum $k$ such that $A = U V$ with $U \in \{0,1\}^{n \times k}$, $V \in \{0,1\}^{k \times m}$ over $(\mathbb{R}, +, \cdot)$. Equivalently, the minimum size of a **binary base** $U \subseteq \{0,1\}^n$ spanning every column of $A$ as a $\{0,1\}$-sum of pairwise disjoint-support vectors from $U$.
- **Boolean rank** $R_{\mathrm{bool}}(A)$ (`L129–133`, `L556–583`): minimum $k$ such that $A = U V$ with $U \in \{0,1\}^{n \times k}$, $V \in \{0,1\}^{k \times m}$ over the Boolean semiring $(\{0,1\}, \lor, \land)$. Equivalently, the minimum size of a **Boolean base** $U \subseteq \{0,1\}^n$ spanning every column of $A$ as a bitwise OR of a subset of $U$.
- For any set of binary vectors $X \subseteq \{0,1\}^n$, let $\mathrm{span}_{\mathrm{binary}}(X)$ (resp. $\mathrm{span}_{\mathrm{bool}}(X)$) denote the set of all nonzero binary vectors expressible as a disjoint-support sum (resp. bitwise OR) of a nonempty subset of $X$.
- **Augmentation Property** (`L243–248`): $A$ has the Augmentation property for rank function $R$ if whenever $R(A \mid x_i) = R(A)$ for all $1 \le i \le t$, it also holds that $R(A \mid x_1, \dots, x_t) = R(A)$, where $(A \mid x_1, \dots, x_t)$ denotes $A$ augmented with columns $x_1, \dots, x_t \in \{0,1\}^n$.
- **Base Graph $G_A$ and Sources** (`L740–882`): $G_A$ is the directed graph whose vertices are all bases of $A$ (sets $U \subseteq \{0,1\}^n$ of minimum cardinality $R(A)$ spanning the columns of $A$), with a directed edge $U \to V$ ($U \neq V$) if $U$ spans $V$. Parnas and Shraibman prove that for both binary and Boolean rank, $G_A$ is **transitive** (Claim `\ref{transitive}`, `L766–796`) and **acyclic** (Claim `\ref{one direction base}` + Corollary `\ref{acyclic}`, `L802–857`). A vertex of $G_A$ with in-degree $0$ is called a **source**.
- **Theorem 1** (`\label{one spanning base theorem}`, `L889–923`): For $R \in \{R_{\mathrm{binary}}, R_{\mathrm{bool}}\}$, $A$ has the Augmentation property if and only if $G_A$ has a single source. In the proof of the "only if" direction (`L917–921`), the authors pick two sources $U, V$ of $G_A$ and observe that augmenting $A$ with **all** vectors in $U \cup V$ strictly increases the rank: $R(A \mid U, V) > R(A)$.

### Verbatim Statement of Open Problem 1 (Section 6, `augmentjournalfinal.tex` L2257–2267)
> "Many open questions remain. In particular, note that in our proof of Theorem 1, we stated that the augmentation property does not hold when the base graph has two sources. In this case we increased the rank of the matrix by augmenting it with **all** vectors in the bases represented by these two sources. However, all our examples in this paper, and also the constructions presented in Section `\ref{duplicate rows subsection}` and Section `\ref{Boolean rank duplicate}`, in fact use only **one** vector from each source base.
>
> Thus it is interesting to prove if in general when we want to increase the rank of a matrix that does not have the augmentation property, it is indeed necessary to augment the matrix with all vectors in the two sources, or there always exists one vector in each one of the two sources that can be used to augment the matrix and increase its rank."

### Exact Quantifier Readings and Summary of Main Results
When $A$ lacks the Augmentation property, $G_A$ has $s \ge 2$ sources. Because the wording *"the two sources"* refers back to Theorem 1's proof (`L917–921`), there are three natural mathematical readings for $R \in \{R_{\mathrm{binary}}, R_{\mathrm{bool}}\}$:
1. **Exact-2-Source Case ($s = 2$):** If $G_A$ has *exactly* two sources $U_1, U_2$, do there always exist $u_1 \in U_1$ and $u_2 \in U_2$ with $R(A \mid u_1, u_2) > R(A)$?
2. **Universal-Source-Pair Reading ($\forall U_1, U_2$, matching Theorem 1's proof `L917–921`):** Whenever $s \ge 2$, does *every* pair of distinct sources $U_1, U_2$ admit $u_1 \in U_1$ and $u_2 \in U_2$ with $R(A \mid u_1, u_2) > R(A)$?
3. **Existential-Source-Pair Reading ($\exists U_1, U_2$):** Whenever $s \ge 2$, do there exist *some* two distinct sources $U_1, U_2$ and $u_1 \in U_1, u_2 \in U_2$ with $R(A \mid u_1, u_2) > R(A)$?

We settle Open Problem 1 with the following complete picture:

| Reading | Binary Rank ($R_{\mathrm{binary}}$) | Boolean Rank ($R_{\mathrm{bool}}$) |
|---|---|---|
| **(1) Exact 2 sources ($s = 2$)** | **TRUE** (Theorem 1) | **TRUE** (Theorem 1) |
| **(2) Universal source pair ($\forall U_1 \neq U_2$)** | **FALSE** — minimal $5 \times 4$ matrix $A_{\mathrm{bin}}$ & infinite family (Theorem 2, Prop. 2a, Theorem 2b) | **FALSE** — unique minimal $4 \times 3$ matrix $A_{\mathrm{bool}}$ & infinite family (Theorem 3, Prop. 3a); also simultaneous $5 \times 4$ witness $A_{\mathrm{both}}$ (Prop. 3b) |
| **(3) Existential source pair ($\exists U_1 \neq U_2$)** | **FALSE** — minimal $5 \times 4$ matrix $A_{\mathrm{bin}}$ ($3$ sources, $0$ conflicting source-vector pairs) & infinite family $I_t \otimes A_{\mathrm{bin}}$ ($3^t$ sources) (Theorems 2, 2b) | Open beyond $n \le 4$ exhaustive + Boolean Intersection-Shrink obstruction ruling out `A_bin`-type 3-source patterns in all dimensions (Theorem 4 / Prop. 4c) |

In particular, Open Problem 1's general single-vector-per-source question is **answered in the negative**: for **both** binary and Boolean rank under the Theorem 1 universal source-pair reading, and even under the strictest existential source-pair reading for **binary rank**, a single vector from each of two sources does **not** in general suffice to increase the rank — whereas whenever $G_A$ has *exactly* two sources, a single vector from each source **always** suffices for both rank functions.

---

## 2. Theorem 1: Positive Resolution for Exactly Two Sources ($s = 2$)

**Theorem 1.** *Let $R \in \{R_{\mathrm{binary}}, R_{\mathrm{bool}}\}$ and let $A \in \{0,1\}^{n \times m}$ be a binary matrix whose base graph $G_A$ has **exactly two** sources $U_1$ and $U_2$. Then there exist $u_1 \in U_1$ and $u_2 \in U_2$ such that $R(A \mid u_1, u_2) > R(A)$.*

*Proof.* Let $k = R(A)$. Because $U_1$ and $U_2$ are distinct sources of $G_A$, neither spans the other: $U_1 \not\subseteq \mathrm{span}(U_2)$ and $U_2 \not\subseteq \mathrm{span}(U_1)$. Choose any $u_1 \in U_1 \setminus \mathrm{span}(U_2)$ and any $u_2 \in U_2 \setminus \mathrm{span}(U_1)$.

Suppose for contradiction that $R(A \mid u_1, u_2) = k$. Then $(A \mid u_1, u_2)$ admits an optimal decomposition $U \cdot V$ with $U \in \{0,1\}^{n \times k}$. Deleting the last two columns of $V$ shows that the column set $W$ of $U$ is a spanning set of $A$ of cardinality $k = R(A)$, hence a base of $A$ (a vertex of $G_A$) that spans both $u_1$ and $u_2$. Because $G_A$ is a finite acyclic directed graph (Corollary `\ref{acyclic}` of Parnas–Shraibman), walking backwards along incoming edges from $W$ terminates at a source $S$ of $G_A$ with either $S = W$ or a directed path from $S$ to $W$. By transitivity of spanning (Claim `\ref{transitive}`), $S$ spans $W$, and applying transitivity again, $S$ spans both $u_1$ and $u_2$. Since $\{U_1, U_2\}$ are the *only* sources of $G_A$, either $S = U_1$ (forcing $u_2 \in \mathrm{span}(U_1)$) or $S = U_2$ (forcing $u_1 \in \mathrm{span}(U_2)$). Both contradict the choice of $u_1, u_2$. Therefore $R(A \mid u_1, u_2) > k$. $\square$

**Corollary 1.1.** *Any counterexample to Open Problem 1 (for either binary or Boolean rank, under either the universal or existential source-pair reading) must have $|\mathrm{sources}(G_A)| \ge 3$.*

---

## 3. Theorem 2: Strong Existential & Universal Refutation for Binary Rank

Throughout this section and the next, we write column vectors $v = (v_1, v_2, \dots, v_n)^T \in \{0,1\}^n$ compactly as bit strings $v_1 v_2 \cdots v_n$ (row $1$ at left / most significant bit, row $n$ at right / least significant bit).

**Theorem 2 (Minimal Strong Counterexample for Binary Rank).** *Consider the $5 \times 4$ binary matrix*
$$A_{\mathrm{bin}} = \begin{pmatrix} 0 & 1 & 1 & 1 \\ 1 & 0 & 1 & 1 \\ 0 & 0 & 1 & 1 \\ 0 & 1 & 0 & 1 \\ 1 & 1 & 1 & 1 \end{pmatrix}$$
*with columns $c_1 = \texttt{01001}$, $c_2 = \texttt{10011}$, $c_3 = \texttt{11101}$, $c_4 = \texttt{11111}$. Then:*
1. $R_{\mathrm{binary}}(A_{\mathrm{bin}}) = R_{\mathbb{R}}(A_{\mathrm{bin}}) = 4$.
2. *The binary base graph $G_{A_{\mathrm{bin}}}$ has exactly $13$ bases and **exactly $3$ sources**:*
   $$S_0 = \{\texttt{00010},\; \texttt{01001},\; \texttt{01100},\; \texttt{10001}\},$$
   $$S_1 = \{\texttt{00010},\; \texttt{01001},\; \texttt{10001},\; \texttt{10100}\},$$
   $$S_2 = \{\texttt{01001},\; \texttt{01100},\; \texttt{10011},\; \texttt{10100}\}.$$
   *In particular, $A_{\mathrm{bin}}$ does not have the Augmentation property for binary rank.*
3. *For **every** pair of sources $(S_i, S_j)$ ($i, j \in \{0,1,2\}$) and **every** pair of vectors $u \in S_i$ and $v \in S_j$,*
   $$R_{\mathrm{binary}}(A_{\mathrm{bin}} \mid u, v) = 4 = R_{\mathrm{binary}}(A_{\mathrm{bin}}).$$
   *Thus no choice of one vector from each of any two sources increases the binary rank of $A_{\mathrm{bin}}$.*
4. *Augmenting $A_{\mathrm{bin}}$ with the three source vectors $\{\texttt{00010}, \texttt{01100}, \texttt{10100}\}$ (which lie in $S_i \cup S_j$ for every $i \neq j$) yields $R_{\mathrm{binary}}(A_{\mathrm{bin}} \mid \texttt{00010}, \texttt{01100}, \texttt{10100}) = 5 > 4$.*

*Proof.*

**Step 1 (Rank = 4 and exact real column space).** Delete row $5$ of $A_{\mathrm{bin}}$ to obtain the $4 \times 4$ submatrix
$$M = \begin{pmatrix} 0 & 1 & 1 & 1 \\ 1 & 0 & 1 & 1 \\ 0 & 0 & 1 & 1 \\ 0 & 1 & 0 & 1 \end{pmatrix}.$$
Subtracting column $3$ of $M$ from column $4$ yields $(0,0,0,1)^T$ in column $4$, and the top-left $3 \times 3$ minor is $\det\begin{pmatrix} 0 & 1 & 1 \\ 1 & 0 & 1 \\ 0 & 0 & 1 \end{pmatrix} = -1$. Hence $\det(M) = -1 \neq 0$, so $R_{\mathbb{R}}(A_{\mathrm{bin}}) = 4$. Since $4 = R_{\mathbb{R}}(A_{\mathrm{bin}}) \le R_{\mathrm{binary}}(A_{\mathrm{bin}}) \le m = 4$, we obtain $R_{\mathrm{binary}}(A_{\mathrm{bin}}) = 4$.

Let $W := \mathrm{span}_{\mathbb{R}}(c_1, c_2, c_3, c_4) \subseteq \mathbb{R}^5$. Because $\dim(W) = 4$, $W$ is a hyperplane in $\mathbb{R}^5$. Direct inner-product check shows $n = (1, 1, -1, 0, -1)^T$ satisfies $n \cdot c_j = 0$ for all $j \in \{1,2,3,4\}$:
- $n \cdot c_1 = 0 + 1 - 0 + 0 - 1 = 0$,
- $n \cdot c_2 = 1 + 0 - 0 + 0 - 1 = 0$,
- $n \cdot c_3 = 1 + 1 - 1 + 0 - 1 = 0$,
- $n \cdot c_4 = 1 + 1 - 1 + 0 - 1 = 0$.

Therefore,
$$W = \{v \in \mathbb{R}^5 : v_1 + v_2 = v_3 + v_5\}.$$

Now let $B \subseteq \{0,1\}^5$ be **any** binary base of $A_{\mathrm{bin}}$ (so $|B| = 4$ and $B$ spans $c_1, c_2, c_3, c_4$ over $\{0,1\}$ and hence over $\mathbb{R}$). Since $|B| = 4 = \dim(W)$ and $W \subseteq \mathrm{span}_{\mathbb{R}}(B)$, we must have $\mathrm{span}_{\mathbb{R}}(B) = W$, so **every vector of every binary base $B$ lies in $\mathcal{W}_{\{0,1\}} := (W \cap \{0,1\}^5) \setminus \{0\}$**.

Enumerating $(v_1, v_2, v_3, v_5) \in \{0,1\}^4$ with $v_1 + v_2 = v_3 + v_5 \in \{0,1,2\}$ and arbitrary $v_4 \in \{0,1\}$ gives **exactly $11$ nonzero binary vectors**:
- $v_1 + v_2 = 0$: $\texttt{00010}$;
- $v_1 + v_2 = 1$, $v_4 = 0$: $\texttt{01001}$, $\texttt{01100}$, $\texttt{10001}$, $\texttt{10100}$;
- $v_1 + v_2 = 1$, $v_4 = 1$: $\texttt{01011}$, $\texttt{01110}$, $\texttt{10011}$, $\texttt{10110}$;
- $v_1 + v_2 = 2$: $\texttt{11101}$, $\texttt{11111}$.

**Step 2 (Verify $S_0, S_1, S_2$ are binary bases and compute their spans).** Each of $S_0, S_1, S_2$ consists of $4$ distinct vectors in $\mathcal{W}_{\{0,1\}}$ and spans all four columns of $A_{\mathrm{bin}}$ via disjoint-support sums:
- **$S_0 = \{\texttt{00010}, \texttt{01001}, \texttt{01100}, \texttt{10001}\}$:**
  $c_1 = \texttt{01001}$, $c_2 = \texttt{10001} + \texttt{00010}$, $c_3 = \texttt{10001} + \texttt{01100}$, $c_4 = \texttt{10001} + \texttt{01100} + \texttt{00010}$.
  Its exact binary span is $\Sigma_0 := \mathrm{span}_{\mathrm{binary}}(S_0) = \mathcal{W}_{\{0,1\}} \setminus \{\texttt{10100}, \texttt{10110}\}$ ($9$ vectors: the $4$ basis vectors plus $\texttt{01011} = \texttt{01001}+\texttt{00010}$, $\texttt{01110} = \texttt{01100}+\texttt{00010}$, $\texttt{10011} = \texttt{10001}+\texttt{00010}$, $\texttt{11101} = \texttt{10001}+\texttt{01100}$, $\texttt{11111} = \texttt{10001}+\texttt{01100}+\texttt{00010}$).
- **$S_1 = \{\texttt{00010}, \texttt{01001}, \texttt{10001}, \texttt{10100}\}$:**
  $c_1 = \texttt{01001}$, $c_2 = \texttt{10001} + \texttt{00010}$, $c_3 = \texttt{01001} + \texttt{10100}$, $c_4 = \texttt{01001} + \texttt{10100} + \texttt{00010}$.
  Its exact binary span is $\Sigma_1 := \mathrm{span}_{\mathrm{binary}}(S_1) = \mathcal{W}_{\{0,1\}} \setminus \{\texttt{01100}, \texttt{01110}\}$ ($9$ vectors).
- **$S_2 = \{\texttt{01001}, \texttt{01100}, \texttt{10011}, \texttt{10100}\}$:**
  $c_1 = \texttt{01001}$, $c_2 = \texttt{10011}$, $c_3 = \texttt{01001} + \texttt{10100}$, $c_4 = \texttt{10011} + \texttt{01100}$.
  Its exact binary span is $\Sigma_2 := \mathrm{span}_{\mathrm{binary}}(S_2) = \{\texttt{01001}, \texttt{01100}, \texttt{10011}, \texttt{10100}, \texttt{11101}, \texttt{11111}\}$ ($6$ vectors; every pair not yielding $c_3$ or $c_4$ overlaps in some coordinate).

**Step 3 (Every binary base $B$ of $A_{\mathrm{bin}}$ is spanned by $S_0$, $S_1$, or $S_2$).** Let $B \subseteq \mathcal{W}_{\{0,1\}}$ be any binary base of $A_{\mathrm{bin}}$ ($|B| = 4$).
1. *Forced inclusion of $\texttt{01001}$:* Any $v \in \mathcal{W}_{\{0,1\}}$ with $v \le c_1 = \texttt{01001}$ has $v_1 = v_3 = v_4 = 0$, so $v_2 = v_5$ forces $v = \texttt{01001}$. Thus $\texttt{01001} \in B$.
2. *Spanning $c_2 = \texttt{10011}$:* Any $v \in \mathcal{W}_{\{0,1\}}$ with $v \le c_2 = \texttt{10011}$ has $v_2 = v_3 = 0$, so $v_1 = v_5 \in \{0,1\}$ and $v_4 \in \{0,1\}$, leaving only $\{\texttt{00010}, \texttt{10001}, \texttt{10011}\}$. Hence either $\{\texttt{00010}, \texttt{10001}\} \subseteq B$ (Case A) or $\texttt{10011} \in B$ (Case B).
   - **Case A: $\{\texttt{01001}, \texttt{00010}, \texttt{10001}\} \subseteq B$.** Let $b_4 \in \mathcal{W}_{\{0,1\}}$ be the remaining vector of $B$. All three known vectors have row $3$ equal to $0$, whereas $(c_3)_3 = 1$, so $b_4$ must satisfy $(b_4)_3 = 1$ and $b_4 \le c_3 = \texttt{11101}$. The only such vectors in $\mathcal{W}_{\{0,1\}}$ are $\texttt{01100}$ (giving $B = S_0$), $\texttt{10100}$ (giving $B = S_1$), and $\texttt{11101}$ (contained in $\Sigma_0 \cap \Sigma_1$, so $B$ is spanned by both $S_0$ and $S_1$).
   - **Case B: $\{\texttt{01001}, \texttt{10011}\} \subseteq B$.** Write $B = \{\texttt{01001}, \texttt{10011}, b_3, b_4\}$. Suppose $B \not\subseteq \Sigma_0$ and $B \not\subseteq \Sigma_1$. Since $\mathcal{W}_{\{0,1\}} \setminus \Sigma_0 = \{\texttt{10100}, \texttt{10110}\}$ and $\mathcal{W}_{\{0,1\}} \setminus \Sigma_1 = \{\texttt{01100}, \texttt{01110}\}$ are disjoint, we may take $b_3 \in \{\texttt{10100}, \texttt{10110}\}$ and $b_4 \in \{\texttt{01100}, \texttt{01110}\}$. We check the four combinations:
     - $(b_3, b_4) = (\texttt{10110}, \texttt{01110})$: the only vector in $B$ with $v \le c_3 = \texttt{11101}$ is $\texttt{01001}$, which cannot span $c_3$.
     - $(b_3, b_4) = (\texttt{10110}, \texttt{01100})$: the only vectors in $B$ with $v \le c_3 = \texttt{11101}$ are $\texttt{01001}$ and $\texttt{01100}$, both having row $1$ equal to $0$, so they cannot span $c_3$.
     - $(b_3, b_4) = (\texttt{10100}, \texttt{01110})$: to span $c_4 = \texttt{11111}$ disjointly, row $4$ ($=1$) must be covered by either $\texttt{10011}$ (leaving remainder $\texttt{01100}$, unrepresentable from $\{\texttt{01001}, \texttt{10100}, \texttt{01110}\}$) or $\texttt{01110}$ (leaving remainder $\texttt{10001}$, unrepresentable from $\{\texttt{01001}, \texttt{10011}, \texttt{10100}\}$).
     - $(b_3, b_4) = (\texttt{10100}, \texttt{01100})$: this is precisely $B = S_2$.

Thus every binary base of $A_{\mathrm{bin}}$ is spanned by at least one of $S_0, S_1, S_2$. Moreover, $S_0, S_1, S_2$ are pairwise non-spanning: $\texttt{01100} \in S_0 \setminus \Sigma_1$, $\texttt{10100} \in S_1 \setminus \Sigma_0$, $\texttt{00010} \in (S_0 \cap S_1) \setminus \Sigma_2$, $\texttt{10100} \in S_2 \setminus \Sigma_0$, and $\texttt{01100} \in S_2 \setminus \Sigma_1$. Therefore **$S_0, S_1, S_2$ are the exact three sources of $G_{A_{\mathrm{bin}}}$** (and checking all subsets in Case A and Case B yields exactly $13$ binary bases in total).

**Step 4 (Every pair of source vectors preserves binary rank 4).** The union of all source bases has only $6$ vectors:
$$V = S_0 \cup S_1 \cup S_2 = \{\texttt{01001},\; \texttt{10011},\; \texttt{00010},\; \texttt{10001},\; \texttt{01100},\; \texttt{10100}\}.$$
- Both $\texttt{01001}$ and $\texttt{10011} = \texttt{10001} + \texttt{00010}$ lie in $\Sigma_0 \cap \Sigma_1 \cap \Sigma_2$, so pairing either with *any* $v \in V$ is jointly spanned by whichever source $S_k$ contains $v$.
- Among the remaining $4$ vectors $\{\texttt{00010}, \texttt{10001}, \texttt{01100}, \texttt{10100}\}$, all $\binom{4}{2} = 6$ pairs lie inside a single source:
  - $\{\texttt{00010}, \texttt{10001}\} \subseteq S_0$ (and $S_1$),
  - $\{\texttt{00010}, \texttt{01100}\} \subseteq S_0$,
  - $\{\texttt{00010}, \texttt{10100}\} \subseteq S_1$,
  - $\{\texttt{10001}, \texttt{01100}\} \subseteq S_0$,
  - $\{\texttt{10001}, \texttt{10100}\} \subseteq S_1$,
  - $\{\texttt{01100}, \texttt{10100}\} \subseteq S_2$.

Hence for **every** $(u, v) \in V \times V$, some source $S_k$ spans both $u$ and $v$, so $R_{\mathrm{binary}}(A_{\mathrm{bin}} \mid u, v) \le |S_k| = 4 = R_{\mathrm{binary}}(A_{\mathrm{bin}})$.

**Step 5 (Three source vectors suffice).** Let $T = \{\texttt{00010}, \texttt{01100}, \texttt{10100}\}$. Notice $T \not\subseteq \Sigma_0$ (missing $\texttt{10100}$), $T \not\subseteq \Sigma_1$ (missing $\texttt{01100}$), and $T \not\subseteq \Sigma_2$ (missing $\texttt{00010}$). By transitivity, no binary base of $A_{\mathrm{bin}}$ spans $T$, so $R_{\mathrm{binary}}(A_{\mathrm{bin}} \mid \texttt{00010}, \texttt{01100}, \texttt{10100}) \ge 5$ (and equality $= 5$ holds since $S_0 \cup \{\texttt{10100}\}$ spans $(A_{\mathrm{bin}} \mid T)$). $\square$

---

### Proposition 2a (Row- and Rank-Minimality for Binary Rank) and Theorem 2b (Infinite Families)

**Proposition 2a (Row- and Rank-Minimality of $A_{\mathrm{bin}}$).** *Let $A \in \{0,1\}^{n \times m}$ be any binary matrix. Then:*
1. *If $n \le 4$, then $|\mathrm{sources}_{\mathrm{binary}}(G_A)| \le 2$.*
2. *For **arbitrary** dimensions $n, m \ge 1$, if $R_{\mathrm{binary}}(A) \le 3$, then $|\mathrm{sources}_{\mathrm{binary}}(G_A)| \le 2$ (in fact, up to deleting zero/duplicate rows and zero/duplicate columns and permuting rows and columns, Parnas–Shraibman's $4 \times 3$ Example `\ref{2 sources example}` is the unique binary matrix of binary rank $\le 3$ having more than one source).*

*In particular, by Theorem 1, **both** $n = 5$ rows and $R_{\mathrm{binary}}(A) = 4$ are strictly minimal across all dimensions for refuting either the universal or existential source-pair reading of Open Problem 1 for binary rank.*

*Proof.* Duplicate columns and all-zero columns do not change the set of nonzero columns, binary bases, or $G_A$, so throughout we assume $A$ has distinct nonzero columns.

**Part (1) ($n \le 4$).**
- For $n \le 2$: $R_{\mathrm{binary}}(A) \le 2$, and by Parnas–Shraibman (Section 4.2, `L1875`), every matrix of binary rank $\le 2$ has a single source.
- For $n = 3$: if $R_{\mathrm{binary}}(A) = 3$, the identity base $I_3 = \{\texttt{100}, \texttt{010}, \texttt{001}\}$ spans every binary vector in $\{0,1\}^3$ and is therefore the unique source; if $R_{\mathrm{binary}}(A) \le 2$, $G_A$ has a single source.
- For $n = 4$: the $2^{15} - 1 = 32{,}767$ nonempty column subsets partition into exactly $1{,}991$ $S_4$-orbits. Exhaustive zero-float verification (`verify.py`, Suite 5) confirms that **exactly one** $S_4$-orbit has $|\mathrm{sources}_{\mathrm{binary}}(G_A)| \ge 2$, namely Parnas–Shraibman's $4 \times 3$ Example `\ref{2 sources example}` (columns $\texttt{0011}, \texttt{0101}, \texttt{1111}$ up to row permutation), which has $R_{\mathrm{binary}} = 3$, $3$ bases, and **only $2$ sources**.

**Part (2) ($R_{\mathrm{binary}}(A) \le 3$ for arbitrary $n, m \ge 1$).** If $R_{\mathrm{binary}}(A) \le 2$, then $|\mathrm{sources}_{\mathrm{binary}}(G_A)| = 1$ by Parnas–Shraibman (Section 4.2, `L1875`). Suppose now that $R_{\mathrm{binary}}(A) = 3$.
- *Step 2a.1 ($R_{\mathbb{R}}(A) = 3$).* We first verify the elementary fact that every binary matrix $M \in \{0,1\}^{n \times m}$ with $R_{\mathbb{R}}(M) \le 2$ satisfies $R_{\mathrm{binary}}(M) \le 2$:
  - If $R_{\mathbb{R}}(M) = 0$, then $M = 0$ and $R_{\mathrm{binary}}(M) = 0$.
  - If $R_{\mathbb{R}}(M) = 1$, every nonzero row of $M$ is a nonzero real multiple of a fixed nonzero binary row $r_1 \in \{0,1\}^m$, hence equals $r_1$, giving $M = u r_1$ with $u \in \{0,1\}^n$ and $R_{\mathrm{binary}}(M) = 1$.
  - If $R_{\mathbb{R}}(M) = 2$, let $r_1, r_2 \in \{0,1\}^m$ be two linearly independent rows of $M$ with supports $S_1, S_2 \subseteq \{1,\dots,m\}$.
    - If $S_1$ and $S_2$ are incomparable, pick $j_1 \in S_1 \setminus S_2$ and $j_2 \in S_2 \setminus S_1$; then every row $r = \alpha r_1 + \beta r_2$ of $M$ satisfies $\alpha = r(j_1) \in \{0,1\}$ and $\beta = r(j_2) \in \{0,1\}$, yielding $M = U \begin{pmatrix} r_1 \\ r_2 \end{pmatrix}$ with $U \in \{0,1\}^{n \times 2}$ and $R_{\mathrm{binary}}(M) \le 2$.
    - If $S_1$ and $S_2$ are comparable, say $S_1 \subsetneq S_2$, set $v_1 := r_1 \in \{0,1\}^m$ and $v_2 := r_2 - r_1 \in \{0,1\}^m$. Then $v_1, v_2$ are nonzero binary rows with disjoint supports $S_1$ and $S_2 \setminus S_1$, and $\mathrm{span}_{\mathbb{R}}(r_1, r_2) = \mathrm{span}_{\mathbb{R}}(v_1, v_2)$. Picking $j_1 \in S_1$ and $j_2 \in S_2 \setminus S_1$, every row $r = \alpha' v_1 + \beta' v_2$ of $M$ satisfies $\alpha' = r(j_1) \in \{0,1\}$ and $\beta' = r(j_2) \in \{0,1\}$, giving $M = U \begin{pmatrix} v_1 \\ v_2 \end{pmatrix}$ with $U \in \{0,1\}^{n \times 2}$ and $R_{\mathrm{binary}}(M) \le 2$.

  Since $R_{\mathrm{binary}}(A) = 3$, this rules out $R_{\mathbb{R}}(A) \le 2$; combined with $R_{\mathbb{R}}(A) \le R_{\mathrm{binary}}(A) = 3$, we conclude $R_{\mathbb{R}}(A) = 3$.
- *Step 2a.2 (Row deduplication preserves $G_A$).* Let $U \subseteq \{0,1\}^n$ be any binary base of $A$ ($|U| = 3$). Because $\mathrm{col}_{\mathbb{R}}(A) \subseteq \mathrm{span}_{\mathbb{R}}(U)$ and $\dim_{\mathbb{R}}(\mathrm{col}_{\mathbb{R}}(A)) = 3 = |U| \ge \dim_{\mathbb{R}}(\mathrm{span}_{\mathbb{R}}(U))$, we have $\mathrm{span}_{\mathbb{R}}(U) = \mathrm{col}_{\mathbb{R}}(A)$, so every base vector $u \in U$ lies in $\mathrm{col}_{\mathbb{R}}(A)$. Writing $u = A x$ ($x \in \mathbb{R}^m$), we obtain $u_i = 0$ on every zero row $i$ of $A$, and $u_i = u_{i'}$ on every pair of identical rows $i, i'$ of $A$. Thus every binary base of $A$ is contained in $H_A := \{w \in \{0,1\}^n : w_i = 0 \text{ on zero rows of } A,\; w_i = w_{i'} \text{ on identical rows of } A\}$. Let $A' \in \{0,1\}^{n' \times m'}$ be obtained from $A$ by deleting all zero rows and keeping one representative from each identical-row class, with projection $\pi : \{0,1\}^n \to \{0,1\}^{n'}$ ($A' = \pi(A)$) and inverse lift $\sigma : \{0,1\}^{n'} \to H_A$ ($A = \sigma(A')$). Because $\pi|_{H_A}$ and $\sigma$ are mutually inverse bijections preserving disjoint binary sums, any binary spanning set $U'$ of $A'$ lifts to a spanning set $\sigma(U')$ of $A$ of the same size (showing $R_{\mathrm{binary}}(A') \ge R_{\mathrm{binary}}(A) = 3$, while $\pi(U)$ spans $A'$ with size $3$, so $R_{\mathrm{binary}}(A') = 3$), and $U \mapsto \pi(U)$ is a directed-graph isomorphism $G_A \xrightarrow{\sim} G_{A'}$.
- *Step 2a.3 (Finite reduction $3 \le n', m' \le 7$ and exhaustive check).* Write $A' = U V$ with $U \in \{0,1\}^{n' \times 3}$ and $V \in \{0,1\}^{3 \times m'}$ over $\mathbb{R}$. Because $A'$ has distinct nonzero rows, the rows of $U$ are distinct elements of $\{0,1\}^3 \setminus \{000\}$, so $3 \le n' \le 7$; symmetrically, the columns of $V$ are distinct elements of $\{0,1\}^3 \setminus \{000\}$, so $3 \le m' \le 7$. Moreover, $U V \in \{0,1\}^{n' \times m'}$ holds if and only if the row set $R \subseteq \{0,1\}^3 \setminus \{0\}$ of $U$ and column set $C \subseteq \{0,1\}^3 \setminus \{0\}$ of $V$ satisfy $\langle r, c \rangle \le 1$ (at most one overlapping $1$-bit) for all $r \in R$ and $c \in C$. Up to row and column permutations (which preserve $G_{A'}$ up to isomorphism), every deduplicated binary rank-$3$ matrix $A'$ equals the matrix $M(R, C)_{r,c} = \langle r, c \rangle$ for one of the $461$ compatible pairs $(R, C)$ with $|R|, |C| \ge 3$. Filtering to deduplicated matrices with an invertible $3 \times 3$ submatrix yields exactly $184$ distinct column-sets $(n', \mathrm{cols}(A'))$. Exhaustive zero-float verification (`verify.py`, Suite 7) confirms directly that each of these $184$ matrices has $R_{\mathrm{binary}}(A') = 3$, enumerates all of its binary bases over the unrestricted pool $\{u \in \{0,1\}^{n'} \setminus \{0\} : \exists c \in A',\, u \le c\}$, and checks that $181$ have $1$ source, $3$ have $2$ sources (all in the single $S_4$-orbit of Parnas–Shraibman's $4 \times 3$ Example `\ref{2 sources example}`), and **$0$ have $\ge 3$ sources**.

Hence $|\mathrm{sources}_{\mathrm{binary}}(G_A)| = |\mathrm{sources}_{\mathrm{binary}}(G_{A'})| \le 2$ for every matrix of binary rank $\le 3$ in any dimension, and by Theorem 1 both $n = 5$ rows and $R_{\mathrm{binary}}(A) = 4$ are strictly minimal for refuting Open Problem 1 for binary rank. $\square$

**Lemma 2.1 (Block-Diagonal Base-Graph Factorization, Binary and Boolean Rank).** *Let $R \in \{R_{\mathrm{binary}}, R_{\mathrm{bool}}\}$ and let $M = \mathrm{diag}(A_1, \dots, A_t)$ be a block-diagonal binary matrix whose diagonal blocks $A_i \in \{0,1\}^{n_i \times m_i}$ have no all-zero columns. Then:*
1. $R(M) = \sum_{i=1}^t R(A_i)$.
2. *Every base $U$ of $M$ is uniquely of the form $U = \bigsqcup_{i=1}^t \iota_i(U^{(i)})$, where $U^{(i)}$ is a base of $A_i$ and $\iota_i : \{0,1\}^{n_i} \hookrightarrow \{0,1\}^{\sum n_j}$ embeds block $i$ with zeros outside block $i$.*
3. *The base graph factors as the Cartesian product poset $G_M \cong G_{A_1} \times \dots \times G_{A_t}$, so $\mathrm{sources}(G_M) = \{ \bigsqcup_{i=1}^t \iota_i(S^{(i)}) : S^{(i)} \in \mathrm{sources}(G_{A_i}) \}$.*

*Proof.* Let $U$ be any base of $M$ (of size $R(M)$). By minimality of $|U|$, every $u \in U$ is used in representing at least one column $c$ of $M$, which forces $u \le c$ coordinatewise (for both disjoint sums and Boolean OR). Because every column $c$ of $M$ is supported inside a single row block $i \in \{1,\dots,t\}$, every $u \in U$ is supported inside a unique row block $i$, so $U = \bigsqcup_{i=1}^t \iota_i(U^{(i)})$ where $U^{(i)} \subseteq \{0,1\}^{n_i}$ spans the columns of $A_i$. Hence $|U| = \sum_{i=1}^t |U^{(i)}| \ge \sum_{i=1}^t R(A_i)$. Conversely, taking any bases $U^{(i)}$ of $A_i$ yields a spanning set $\bigsqcup_{i=1}^t \iota_i(U^{(i)})$ of size $\sum_{i=1}^t R(A_i)$, proving (1) and (2). Finally, because vectors from distinct blocks have disjoint supports, $\bigsqcup_i \iota_i(U^{(i)})$ spans $\bigsqcup_i \iota_i(V^{(i)})$ if and only if $U^{(i)}$ spans $V^{(i)}$ for every $i = 1, \dots, t$, giving (3). $\square$

**Theorem 2b (Infinite Families Refuting Binary Open Problem 1 at All Ranks $d \ge 4$ and with Exponentially Many Sources).**
1. *For every $d \ge 4$, the $(d+1) \times d$ matrix $A_{\mathrm{bin}} \oplus I_{d-4}$ has binary rank $d$, exactly $3$ sources, and satisfies $R_{\mathrm{binary}}((A_{\mathrm{bin}} \oplus I_{d-4}) \mid u, v) = d$ for every pair of vectors $u, v$ from any two sources.*
2. *For every integer $t \ge 1$, the $5t \times 4t$ block-diagonal matrix $M_t := I_t \otimes A_{\mathrm{bin}} = \mathrm{diag}(A_{\mathrm{bin}}, \dots, A_{\mathrm{bin}})$ has $R_{\mathrm{binary}}(M_t) = 4t$, exactly $3^t$ sources in $G_{M_t}$, and satisfies*
   $$R_{\mathrm{binary}}(M_t \mid u, v) = 4t \qquad \text{for every pair of sources } U, V \in \mathrm{sources}(G_{M_t}) \text{ and every } u \in U,\; v \in V.$$

*Proof.* By Lemma 2.1, since $I_{d-4}$ has unique source $I_{d-4}$ and $A_{\mathrm{bin}}$ has exact sources $\{S_0, S_1, S_2\}$, the sources of $M_t$ are precisely $S_{a_1, \dots, a_t} = \bigsqcup_{r=1}^t \iota_r(S_{a_r})$ for $(a_1, \dots, a_t) \in \{0,1,2\}^t$ ($3^t$ sources). Take any two vectors $u \in S_{a_1, \dots, a_t}$ and $v \in S_{b_1, \dots, b_t}$. By Lemma 2.1(2), $u = \iota_{r_1}(u')$ for some block $r_1$ and $u' \in S_{a_{r_1}}$, and $v = \iota_{r_2}(v')$ for some block $r_2$ and $v' \in S_{b_{r_2}}$.
- If $r_1 \neq r_2$: choose any tuple $(c_1, \dots, c_t) \in \{0,1,2\}^t$ with $c_{r_1} = a_{r_1}$ and $c_{r_2} = b_{r_2}$; then $S_{c_1,\dots,c_t}$ contains both $u$ and $v$.
- If $r_1 = r_2 = r$: by Theorem 2(3), there exists $c \in \{0,1,2\}$ such that $S_c$ spans both $u'$ and $v'$; choosing any tuple with $c_r = c$ gives a source $S_{c_1,\dots,c_t}$ spanning both $u$ and $v$.

In both cases $R_{\mathrm{binary}}(M_t \mid u, v) = 4t$. Part (1) follows identically (noting $I_{d-4}$'s unit vectors lie in every source of $A_{\mathrm{bin}} \oplus I_{d-4}$). $\square$

---

## 4. Theorem 3: Universal-Source-Pair Refutation for Boolean Rank and Simultaneous Dual-Rank Witness

**Theorem 3 (Unique Minimal Universal-Source-Pair Counterexample for Boolean Rank).** *Consider the $4 \times 3$ binary matrix*
$$A_{\mathrm{bool}} = \begin{pmatrix} 0 & 0 & 1 \\ 0 & 1 & 1 \\ 1 & 1 & 1 \\ 1 & 1 & 1 \end{pmatrix}$$
*with columns $c_1 = \texttt{0011}$, $c_2 = \texttt{0111}$, $c_3 = \texttt{1111}$. Then:*
1. $R_{\mathrm{bool}}(A_{\mathrm{bool}}) = 3$.
2. *The two bases*
   $$U_1 = \{\texttt{0011},\; \texttt{0101},\; \texttt{1000}\}, \qquad U_2 = \{\texttt{0011},\; \texttt{0101},\; \texttt{1100}\}$$
   *are distinct **sources** of the Boolean base graph $G_{A_{\mathrm{bool}}}$ (which has $32$ bases and $13$ sources in total, with $8$ of the $\binom{13}{2} = 78$ source pairs failing single-vector augmentation).*
3. *For **every** $u \in U_1$ and **every** $v \in U_2$,*
   $$R_{\mathrm{bool}}(A_{\mathrm{bool}} \mid u, v) = 3 = R_{\mathrm{bool}}(A_{\mathrm{bool}}),$$
   *whereas $R_{\mathrm{bool}}(A_{\mathrm{bool}} \mid U_1, U_2) = 4$ (and indeed $R_{\mathrm{bool}}(A_{\mathrm{bool}} \mid \texttt{0101}, \texttt{1000}, \texttt{1100}) = 4$).*
4. *For every $d \ge 3$, $A_{\mathrm{bool}} \oplus I_{d-3}$ has Boolean rank $d$ and admits two distinct sources $U_1 \oplus I_{d-3}$, $U_2 \oplus I_{d-3}$ with $R_{\mathrm{bool}}((A_{\mathrm{bool}} \oplus I_{d-3}) \mid u, v) = d$ for all $u \in U_1 \oplus I_{d-3}$ and $v \in U_2 \oplus I_{d-3}$.*

*Proof.*

**Step 1 ($R_{\mathrm{bool}}(A_{\mathrm{bool}}) = 3$).** Clearly $R_{\mathrm{bool}}(A_{\mathrm{bool}}) \le 3$. Suppose a 2-element set $\{x, y\} \subseteq \{0,1\}^4$ Boolean-spans $c_1, c_2, c_3$. Because $|\mathrm{span}_{\mathrm{bool}}(x, y)| = |\{x, y, x \lor y\}| \le 3$ and $c_1 < c_2 < c_3$ are three distinct nonzero vectors, we must have $\{c_1, c_2, c_3\} = \{x, y, x \lor y\}$. Since $x, y \le x \lor y$, the maximum element $c_3$ must be $x \lor y$, forcing $\{x, y\} = \{c_1, c_2\}$. But then $x \lor y = c_1 \lor c_2 = c_2 \neq c_3$, contradiction. Hence $R_{\mathrm{bool}}(A_{\mathrm{bool}}) = 3$.

**Step 2 ($U_1$ and $U_2$ are Boolean bases and sources of $G_{A_{\mathrm{bool}}}$).**
Both $U_1$ and $U_2$ span $A_{\mathrm{bool}}$: $c_1 = \texttt{0011}$, $c_2 = \texttt{0011} \lor \texttt{0101}$, and $c_3 = \texttt{0011} \lor \texttt{0101} \lor \texttt{1000} = \texttt{0011} \lor \texttt{0101} \lor \texttt{1100}$.

To prove $U_1$ is a source, let $W = \{w_1, w_2, w_3\}$ be any Boolean base of $A_{\mathrm{bool}}$ spanning $U_1$. Since $\texttt{1000}$ has Hamming weight $1$, we must have $\texttt{1000} \in W$ (say $w_3 = \texttt{1000}$). Neither $\texttt{0011}$ nor $\texttt{0101}$ has a $1$ in row $1$, so $\{w_1, w_2\}$ alone must Boolean-span both $\texttt{0011}$ and $\texttt{0101}$. Because $\texttt{0011}$ and $\texttt{0101}$ are incomparable, if $\{w_1, w_2\} \neq \{\texttt{0011}, \texttt{0101}\}$, then one of them — say $\texttt{0011}$ — must equal $w_1 \lor w_2$; but then $w_1, w_2 \le \texttt{0011}$, so both have row $2$ equal to $0$ and cannot span $\texttt{0101}$ (and symmetrically if $w_1 \lor w_2 = \texttt{0101}$, both have row $3$ equal to $0$ and cannot span $\texttt{0011}$). Hence $W = U_1$, so $U_1$ has in-degree $0$ in $G_{A_{\mathrm{bool}}}$.

To prove $U_2$ is a source, let $W = \{w_1, w_2, w_3\}$ be any Boolean base of $A_{\mathrm{bool}}$ spanning $U_2$. Suppose $\texttt{1100} \notin W$. Since $\texttt{1100}$ has weight $2$ and is spanned by $W$, $W$ must contain both weight-$1$ submasks $\texttt{1000}$ and $\texttt{0100}$ (say $w_2 = \texttt{0100}, w_3 = \texttt{1000}$). Only one vector $w_1$ remains, and since $\texttt{0011}$ has zeros in rows $1$ and $2$, $\texttt{0011}$ cannot use $w_2$ or $w_3$, forcing $w_1 = \texttt{0011}$. Then $\mathrm{span}_{\mathrm{bool}}(W) = \mathrm{span}_{\mathrm{bool}}(\texttt{0011}, \texttt{0100}, \texttt{1000})$ contains no vector with row $3$ equal to $0$ and row $4$ equal to $1$, so $\texttt{0101} \notin \mathrm{span}_{\mathrm{bool}}(W)$, contradiction. Thus $\texttt{1100} \in W$ (say $w_3 = \texttt{1100}$). Because $w_3$ has a $1$ in row $1$, $\{w_1, w_2\}$ must span both $\texttt{0011}$ and $\texttt{0101}$, which as above forces $\{w_1, w_2\} = \{\texttt{0011}, \texttt{0101}\}$ and hence $W = U_2$. Thus $U_2$ is also a source of $G_{A_{\mathrm{bool}}}$.

**Step 3 (Every pair $(u, v) \in U_1 \times U_2$ preserves Boolean rank 3).** Let $u \in U_1$ and $v \in U_2$.
- If $u \in \{\texttt{0011}, \texttt{0101}\}$, then $u, v \in U_2$, so $U_2$ spans $(A_{\mathrm{bool}} \mid u, v)$.
- If $v \in \{\texttt{0011}, \texttt{0101}\}$, then $u, v \in U_1$, so $U_1$ spans $(A_{\mathrm{bool}} \mid u, v)$.
- Otherwise $(u, v) = (\texttt{1000}, \texttt{1100})$. Define the 3-vector set
  $$S_0 = \{\texttt{0011},\; \texttt{0100},\; \texttt{1000}\}.$$
  Then $S_0$ spans $A_{\mathrm{bool}}$ ($c_1 = \texttt{0011}$, $c_2 = \texttt{0011} \lor \texttt{0100}$, $c_3 = \texttt{0011} \lor \texttt{0100} \lor \texttt{1000}$) and spans both $u = \texttt{1000} \in S_0$ and $v = \texttt{1100} = \texttt{1000} \lor \texttt{0100} \in \mathrm{span}_{\mathrm{bool}}(S_0)$.

Therefore $R_{\mathrm{bool}}(A_{\mathrm{bool}} \mid u, v) = 3$ for every $(u, v) \in U_1 \times U_2$. By contrast, augmenting with $T = \{\texttt{0101}, \texttt{1000}, \texttt{1100}\}$ forces any 3-vector Boolean base of $(A_{\mathrm{bool}} \mid T)$ to contain $\texttt{1000}$ and (since $\texttt{0011}, \texttt{0101}$ cannot use $\texttt{1000}$) forces the remaining two vectors to be $\{\texttt{0011}, \texttt{0101}\}$ by Step 2 — giving $U_1$, which fails to span $\texttt{1100}$! Thus $R_{\mathrm{bool}}(A_{\mathrm{bool}} \mid \texttt{0101}, \texttt{1000}, \texttt{1100}) = 4$. Part (4) follows immediately from Lemma 2.1. $\square$

---

### Proposition 3a (Row-Minimality & Uniqueness at $n = 4$) and Proposition 3b (Simultaneous Dual-Rank Witness)

**Proposition 3a (Dimension Minimality and Uniqueness of $A_{\mathrm{bool}}$).**
1. *No binary matrix with $n \le 3$ rows refutes the universal source-pair reading of Open Problem 1 for Boolean rank.*
   *(Remark: Unlike binary rank where $R_{\mathrm{binary}} \le 2$ implies a unique source, Boolean rank $2$ admits $3$ sources already on $3 \times 2$ matrices, namely the three row-permutations of $[\texttt{011}, \texttt{111}]$, with sources $\{\texttt{011},\texttt{100}\}, \{\texttt{011},\texttt{101}\}, \{\texttt{011},\texttt{110}\}$; however, every pair of those sources conflicts via $(\texttt{100},\texttt{101})$, $(\texttt{100},\texttt{110})$, or $(\texttt{101},\texttt{110})$.)*
2. *Across all $2^{15} - 1 = 32{,}767$ nonempty subsets of $\{0,1\}^4 \setminus \{0\}$ ($1{,}991$ $S_4$-orbits), $A_{\mathrm{bool}}$ is the **unique** matrix (up to row/column permutation and duplicate/zero columns) refuting the universal source-pair reading for Boolean rank, and no $n \le 4$ matrix refutes the existential source-pair reading for Boolean rank.*

*Proof.* Exhaustive zero-float verification over all $127$ nonempty column subsets on $n = 3$ rows and all $1{,}991$ $S_4$-orbits on $n = 4$ rows (`verify.py`, Suite 5). $\square$

**Proposition 3b (Single $5 \times 4$ Simultaneous Witness for Both Ranks).** *The $5 \times 4$ matrix*
$$A_{\mathrm{both}} = \begin{pmatrix} 0 & 1 & 1 & 1 \\ 1 & 0 & 1 & 1 \\ 0 & 0 & 1 & 1 \\ 0 & 0 & 0 & 1 \\ 1 & 1 & 1 & 1 \end{pmatrix}$$
*(columns $\texttt{01001}, \texttt{10001}, \texttt{11101}, \texttt{11111}$) satisfies $R_{\mathrm{binary}}(A_{\mathrm{both}}) = R_{\mathrm{bool}}(A_{\mathrm{both}}) = 4$ and simultaneously refutes the universal source-pair reading for **both** binary rank and Boolean rank:*
- *Binary rank:* $14$ bases, $4$ sources, $2/6$ failing source pairs; e.g. $S_0 = \{\texttt{00010}, \texttt{01001}, \texttt{01100}, \texttt{10001}\}$ and $S_2 = \{\texttt{01001}, \texttt{01100}, \texttt{10001}, \texttt{10110}\}$, where the sole non-trivial pair $(\texttt{00010}, \texttt{10110})$ is jointly spanned by source $S_1 = \{\texttt{00010}, \texttt{01001}, \texttt{10001}, \texttt{10100}\}$ ($\texttt{10110} = \texttt{10100} + \texttt{00010}$).
- *Boolean rank:* $128$ bases, $39$ sources, $38/741$ failing source pairs; e.g. $B_1 = \{\texttt{00010}, \texttt{00101}, \texttt{01001}, \texttt{10001}\}$ and $B_{13} = \{\texttt{00101}, \texttt{00110}, \texttt{01001}, \texttt{10001}\}$, where the sole non-trivial pair $(\texttt{00010}, \texttt{00110})$ is jointly spanned by source $B_0 = \{\texttt{00010}, \texttt{00100}, \texttt{01001}, \texttt{10001}\}$ ($\texttt{00110} = \texttt{00100} \lor \texttt{00010}$).

*Proof.* Direct verification of spanning and source status (exhaustively checked in `verify.py`, Suite 3). $\square$

---

## 5. Theorem 4: Structural Laws and the Boolean Intersection-Shrink Obstruction

Why did the $5 \times 4$ binary counterexample $A_{\mathrm{bin}}$ (with $3$ sources where $|S_0 \setminus S_1| = 1$) collapse in Boolean rank? We prove three general structural theorems explaining the exact mechanism separating binary and Boolean rank on the existential source-pair reading.

**Proposition 4a (Intrinsic Unsplittability & Sperner Antichain Law).** *Let $R \in \{R_{\mathrm{binary}}, R_{\mathrm{bool}}\}$ and let $S$ be any source of $G_A$. Then no set $W \subseteq \{0,1\}^n$ with $|W| \le R(A)$ and $W \neq S$ spans $S$. In particular, every source $S$ is a Sperner antichain under coordinatewise order: $u \not\le v$ for all distinct $u, v \in S$.*

*Proof.* If $W$ spans $S$ with $|W| \le R(A)$, then by transitivity of spanning (Claim `\ref{transitive}`), $W$ spans $A$; minimality of $R(A)$ forces $|W| = R(A)$, so $W$ is a base of $A$ spanning $S$. Since $S$ has in-degree $0$ in $G_A$, $W = S$. Now suppose distinct $u, v \in S$ satisfied $u < v$. Replacing $v$ with $v' := v - u \in \{0,1\}^n$ (equivalently $v \land \neg u$) produces $W := (S \setminus \{v\}) \cup \{v'\}$ with $|W| \le R(A)$ and $W \neq S$ (note $v' \notin S$, else $v = u + v' = u \lor v'$ would make $v$ redundant in $S$), and $W$ spans $S$ in both binary and Boolean rank since $u$ and $v'$ are disjoint with $u + v' = u \lor v' = v$, contradiction. $\square$

**Proposition 4b (Exact 3-Source Structure Theorem for Existential Refutation).** *Let $R \in \{R_{\mathrm{binary}}, R_{\mathrm{bool}}\}$, and suppose $A$ has **exactly $3$ sources** $S_0, S_1, S_2$ such that every pair $(u, v) \in (S_0 \cup S_1 \cup S_2)^2$ lies in $\Sigma_k := \mathrm{span}(S_k)$ for some $k \in \{0,1,2\}$. Then $S_i \subseteq \Sigma_j \cup \Sigma_k$ for all permutations $(i,j,k)$ of $(0,1,2)$, and setting $A_{ij} := S_i \setminus \Sigma_k$, we have $A_{ij} = S_j \setminus \Sigma_k \subseteq S_i \cap S_j$ with $A_{01}, A_{02}, A_{12}$ nonempty and pairwise disjoint:*
$$S_0 = A_{01} \sqcup A_{02} \sqcup C_0,\qquad S_1 = A_{01} \sqcup A_{12} \sqcup C_1,\qquad S_2 = A_{02} \sqcup A_{12} \sqcup C_2,$$
*where $C_i := S_i \cap \Sigma_j \cap \Sigma_k$.*

*Proof.* If some $u \in S_0 \setminus (\Sigma_1 \cup \Sigma_2)$ existed, choosing any $v \in S_1 \setminus \Sigma_0$ (nonempty since $S_0$ does not span $S_1$) would yield a pair $(u, v)$ in none of $\Sigma_0, \Sigma_1, \Sigma_2$, contradiction. Hence $S_i \subseteq \Sigma_j \cup \Sigma_k$. Now let $U_0 := S_0 \setminus \Sigma_2 \subseteq \Sigma_1$ and $U_1 := S_1 \setminus \Sigma_2 \subseteq \Sigma_0$ (both nonempty since $S_2$ spans neither $S_0$ nor $S_1$). Suppose for contradiction that the symmetric difference $U_0 \triangle U_1$ is nonempty, and choose $u \in U_0 \triangle U_1$ of **minimum Hamming weight**; by symmetry assume $u \in U_0 \setminus U_1$. Since $u \in \Sigma_1$ and $u \notin S_1$ (as $u \notin U_1$ and $u \notin \Sigma_2$), $u$ is a nontrivial combination $u = w_1 + \dots + w_r$ (resp. $w_1 \lor \dots \lor w_r$) of $r \ge 2$ vectors $w_\ell \in S_1$ with $|w_\ell| < |u|$ for all $\ell$. Not all $w_\ell$ can lie in $\Sigma_2$ (otherwise their disjoint sum / Boolean OR $u$ would lie in $\Sigma_2$, since $\Sigma_2$ is closed under disjoint-support sums and Boolean OR — note that in binary rank, if $w_1, \dots, w_r$ are pairwise disjoint and each $w_\ell = \sum_t z_{\ell,t}$ disjointly in $S_2$, then all $z_{\ell,t}$ are pairwise disjoint and distinct in $S_2$, so $u = \sum_{\ell,t} z_{\ell,t} \in \Sigma_2$). Hence some $w_\ell$ belongs to $U_1 = S_1 \setminus \Sigma_2$. By minimality of $|u|$ in $U_0 \triangle U_1$, $|w_\ell| < |u|$ forces $w_\ell \in U_0 \cap U_1 \subseteq S_0$. But then $w_\ell < u$ with both $w_\ell, u \in S_0$, contradicting Proposition 4a! Thus $U_0 = U_1 =: A_{01} \subseteq S_0 \cap S_1$. Symmetry gives $A_{02}$ and $A_{12}$, and $A_{01} \cap A_{02} = \emptyset$ because $A_{01} \subseteq \Sigma_1$ while $A_{02} \cap \Sigma_1 = \emptyset$. $\square$

**Proposition 4c (Boolean Intersection-Shrink Lemma and Obstruction to `A_bin`-Type 3-Source Boolean Refutations).**
1. *Let $S_0 = B \cup \{u\}$ and $S_1 = B \cup \{v\}$ be two distinct Boolean bases of a binary matrix $A$ differing in a single vector ($u \neq v$). Then $W := B \cup \{u \land v\}$ (where $u \land v$ is the bitwise AND) is also a Boolean base of $A$ (in particular $u \land v \neq 0$).*
2. *Consequently, for Boolean rank, **no** binary matrix $A$ of any dimension $n$ and rank $d$ can refute the existential source-pair reading with exactly $3$ sources of the `A_bin` type (i.e., with $|S_0 \setminus S_1| = 1$, equivalently $|A_{02}| = |A_{12}| = 1$ and $C_0 = C_1$ in Proposition 4b).*

*Proof.*
1. Let $c$ be any column of $A$. If $u \not\le c$, then $c \in \mathrm{span}_{\mathrm{bool}}(B)$ (from $S_0$); if $v \not\le c$, then $c \in \mathrm{span}_{\mathrm{bool}}(B)$ (from $S_1$). Suppose $u \le c$ and $v \le c$, so $u \land v \le c$. Consider any coordinate $r$ with $c_r = 1$:
   - If $u_r = 1$ and $v_r = 1$, then $(u \land v)_r = 1$ covers coordinate $r$ of $c$.
   - If $u_r = 0$, then in $S_0 = B \cup \{u\}$ some $b \in B$ with $b \le c$ must satisfy $b_r = 1$.
   - If $v_r = 0$, then in $S_1 = B \cup \{v\}$ some $b \in B$ with $b \le c$ must satisfy $b_r = 1$.
   Hence the bitwise OR of $\{b \in B : b \le c\} \cup \{u \land v\}$ equals $c$, so $W = B \cup \{u \land v\}$ Boolean-spans $A$. Because $R_{\mathrm{bool}}(A) = |B| + 1$, we must have $u \land v \neq 0$, $u \land v \notin B$, and $|W| = |B| + 1 = R_{\mathrm{bool}}(A)$, so $W$ is a Boolean base of $A$.
2. Suppose for contradiction that $A$ has exactly $3$ Boolean sources $S_0, S_1, S_2$ refuting the existential reading, with $S_0 = B \cup \{u\}$, $S_1 = B \cup \{v\}$, where $B = A_{01} \sqcup C_0$, $A_{02} = \{u\}$, and $A_{12} = \{v\}$. Because $u, v \in S_2$ and $S_2$ is a Sperner antichain (Proposition 4a), $u$ and $v$ are incomparable, so $w := u \land v$ satisfies $w < u$ and $w < v$ strictly. By part (1), $W = B \cup \{w\}$ is a Boolean base of $A$. Walking backwards from $W$ in $G_A$ yields a source $S^* \in \{S_0, S_1, S_2\}$ that spans $W$:
   - $S^* \neq S_2$, because $A_{01} \subseteq B \subseteq W$ is nonempty and $A_{01} \cap \Sigma_2 = \emptyset$.
   - $S^* \neq S_0$: if $S_0 = B \cup \{u\}$ spanned $w$, then since $w < u$, $u$ cannot appear in a Boolean-OR representation of $w$ over $S_0$, forcing $w \in \mathrm{span}_{\mathrm{bool}}(B)$; then $B$ alone would span $W$ and hence $A$, contradicting $|B| = R_{\mathrm{bool}}(A) - 1$.
   - Symmetrically, $S^* \neq S_1$.
   This contradicts $\mathrm{sources}(G_A) = \{S_0, S_1, S_2\}$. $\square$

*(Remark: Proposition 4c fails for binary rank — which is precisely why $A_{\mathrm{bin}}$ exists! In binary rank, replacing $u$ by $u \land v$ fails whenever a vector $b \in B$ with $b \le c$ overlaps $u \land v$, since $1 + 1 = 2$ is forbidden in binary sums.)*

---

## 6. Explicit Scope, Non-Basis Nuance, and Open Follow-Ups

1. **Non-basis augmentation vectors on $A_{\mathrm{bin}}$:** Parnas and Shraibman's Open Problem 1 (`L2264–2267`) specifically asks about augmenting with *one vector from each of the two source bases* ($u \in U_1, v \in U_2$). On $A_{\mathrm{bin}}$, no pair $(u, v)$ from any two source bases increases $R_{\mathrm{binary}}(A_{\mathrm{bin}})$. For completeness, we note that if one allows arbitrary *non-basis* vectors $x, y$ satisfying $R_{\mathrm{binary}}(A_{\mathrm{bin}} \mid x) = R_{\mathrm{binary}}(A_{\mathrm{bin}} \mid y) = 4$ (i.e., $x, y \in \Sigma_0 \cup \Sigma_1 \cup \Sigma_2 = \mathcal{W}_{\{0,1\}}$), then the three pairs $(\texttt{01100}, \texttt{10110})$, $(\texttt{01110}, \texttt{10100})$, and $(\texttt{01110}, \texttt{10110})$ (where $\texttt{01110} = \texttt{01100} + \texttt{00010} \in \Sigma_0 \setminus (\Sigma_1 \cup \Sigma_2)$ and $\texttt{10110} = \texttt{10100} + \texttt{00010} \in \Sigma_1 \setminus (\Sigma_0 \cup \Sigma_2)$) do increase the binary rank to $5$. Thus the *source-vector* augmentation threshold of $A_{\mathrm{bin}}$ is $3$, whereas its *arbitrary-vector* augmentation threshold $\tau_{\mathrm{binary}}(A_{\mathrm{bin}})$ is $2$.
2. **Remaining open follow-up questions:**
   - Does there exist a binary matrix $A$ refuting the **existential** source-pair reading for **Boolean** rank? (We ruled out all $n \le 4$ matrices exhaustively, proved Proposition 4c eliminating `A_bin`-type 3-source patterns in all dimensions, and observed $0$ counterexamples across extensive $n \in \{5, 6, 7, 8\}$ searches.)
   - Does there exist a binary matrix $A$ (for binary or Boolean rank) with arbitrary-vector augmentation threshold $\tau(A) \ge 3$ (no pair of *arbitrary* individually-augmentable vectors increases rank)?
   - Can the source-vector threshold for binary rank be made arbitrarily large (e.g., $\ge k+1$ vectors required from $\bigcup_i S_i$)?
   - Open Problem 2 of Parnas–Shraibman (`L2279–2283`: intrinsic matrix-level / Boolean characterization of the Augmentation property) is an independent problem outside the scope of this proof.
