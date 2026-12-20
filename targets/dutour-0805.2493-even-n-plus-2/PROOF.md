# Disproof: Non-Extensible Combinatorial Torus Cube Packings with $n+2$ Cubes

**Theorem** (Disproves `arXiv:0805.2493v2`, Section 5, unnumbered Conjecture, `PackingProbability.tex` lines 1342–1345). *For every even integer $n \ge 4$ and every non-extensible combinatorial torus cube packing $\mathcal{CP}$ with $m = n + 2$ cubes,*
$$N(\mathcal{CP}) \ge \frac{n(n + 2) - \max\!\left(6,\, \lfloor (n + 2)/2 \rfloor\right)}{2}.$$
*In particular, for every even integer $n \ge 8$,*
$$N(\mathcal{CP}) > \frac{n(n + 1)}{2}$$
*(with $N(\mathcal{CP}) \ge 37 > 36$ for $n = 8$, $N(\mathcal{CP}) \ge 57 > 55$ for $n = 10$, and $N(\mathcal{CP}) \ge \frac{n(n+2)}{2} - \frac{n+2}{4} > \frac{n(n+1)}{2}$ for all even $n \ge 12$). Moreover, for $n = 2$ we have $n + 2 = 4 = 2^2$, so no non-extensible packing with $4$ cubes exists by definition (non-extensible packings have strictly fewer than $2^n$ cubes). Hence the conjecture is **`FALSE`** (the asserted packings exist only for $n \in \{4, 6\}$).*

---

## Setup and Notation

Let $\mathcal{CP} = (z^i + [0,1]^n)_{1 \le i \le m}$ be a combinatorial torus cube packing with $m$ cubes in $n$ dimensions (`PackingProbability.tex`, lines 225–247). Each entry $z^i_j$ ($1 \le i \le m$, $1 \le j \le n$) equals either $t$ or $t + 1$ for some parameter $t$ belonging to coordinate $j$, and distinct coordinates have distinct parameters (lines 227–228). Let $P_j$ be the set of parameters belonging to coordinate $j$, and put $r_j := |P_j|$, so $N(\mathcal{CP}) = \sum_{j=1}^n r_j$.

For each coordinate $j \in \{1, \dots, n\}$ and each parameter $t \in P_j$, define the two disjoint subsets of cubes
$$A_{j,t} := \{i \in \{1, \dots, m\} : z^i_j = t\}, \qquad B_{j,t} := \{i \in \{1, \dots, m\} : z^i_j = t + 1\}.$$
We call any such set $A_{j,t}$ or $B_{j,t}$ an *option* of coordinate $j$, and say that the choice $w_j := t + 1$ *realizes* $A_{j,t}$ while $w_j := t$ *realizes* $B_{j,t}$. Observe that:
1. If $w = (w_1, \dots, w_n)$ has $w_j$ realizing an option $O_j$, then for every $i \in O_j$ the entries $w_j$ and $z^i_j$ depend on the same parameter $t$ and satisfy $w_j \ne z^i_j$ (i.e., $w_j \equiv z^i_j + 1 \pmod 2$), so the cube $w + [0,1]^n$ is non-overlapping with $z^i + [0,1]^n$ (for every real or discrete assignment of the parameters).
2. For each coordinate $j$, the family $\{A_{j,t}, B_{j,t} : t \in P_j\}$ consists of pairwise disjoint sets whose union is $\{1, \dots, m\}$. In particular, for every cube $i \in \{1, \dots, m\}$ and every coordinate $j \in \{1, \dots, n\}$, there exists an option of coordinate $j$ containing $i$.

---

## Lemma 1 (Universal Union-Size Bound)

Let $\mathcal{CP}$ be a non-extensible combinatorial torus cube packing with $m$ cubes in $n$ dimensions. Then for every nonempty subset $S \subseteq \{1, \dots, n\}$ of size $q$ and every choice of one option $O_j$ of coordinate $j$ for each $j \in S$,
$$\left|\bigcup_{j \in S} O_j\right| \le m - n + q - 1.$$

**Proof.** Suppose for contradiction that $\left|\bigcup_{j \in S} O_j\right| \ge m - n + q$. Then the set of uncovered cubes $R := \{1, \dots, m\} \setminus \bigcup_{j \in S} O_j$ satisfies $|R| \le n - q = |\{1, \dots, n\} \setminus S|$. Enumerate $R = \{i_1, \dots, i_\ell\}$ with $0 \le \ell \le n - q$, and pick $\ell$ distinct coordinates $j_1, \dots, j_\ell \in \{1, \dots, n\} \setminus S$.

Define a cube $w + [0,1]^n$ coordinate by coordinate:
- For each $j \in S$, let $w_j$ be the value realizing $O_j$.
- For each $k \in \{1, \dots, \ell\}$, by Observation 2 there is an option $O'_{j_k}$ of coordinate $j_k$ containing $i_k$; let $w_{j_k}$ be the value realizing $O'_{j_k}$.
- For every remaining coordinate $j \notin S \cup \{j_1, \dots, j_\ell\}$, set $w_j := t$ for any parameter $t \in P_j$ (since $m \ge 1$, $P_j \ne \emptyset$).

By Observation 1, for every $i \in \{1, \dots, m\}$, either $i \in O_j$ for some $j \in S$ (so $w_j \equiv z^i_j + 1 \pmod 2$) or $i = i_k \in O'_{j_k}$ for some $k \in \{1, \dots, \ell\}$ (so $w_{j_k} \equiv z^{i_k}_{j_k} + 1 \pmod 2$). Thus $w + [0,1]^n$ is non-overlapping with every cube of $\mathcal{CP}$ (and in particular distinct from every $z^i + [0,1]^n$, and non-overlapping in every real or discrete realization of $\mathcal{CP}$). Hence $\mathcal{CP} \cup \{w + [0,1]^n\}$ is a combinatorial torus cube packing with $m + 1$ cubes, contradicting the non-extensibility of $\mathcal{CP}$. $\square$

---

## Lemma 2 (Column Parity Bound)

Let $n \ge 4$ be even, and let $\mathcal{CP}$ be a non-extensible combinatorial torus cube packing with $m = n + 2$ cubes. For each coordinate $j \in \{1, \dots, n\}$, let $\mathcal{F}_j$ be the set of all options of coordinate $j$ of size $2$, and set $s_j := |\mathcal{F}_j|$. Then:
1. Every option of coordinate $j$ has size at most $2$, and $\mathcal{F}_j$ consists of $s_j$ pairwise disjoint $2$-element subsets of $\{1, \dots, n + 2\}$.
2. Putting $T := \{j \in \{1, \dots, n\} : s_j \ge 2\}$, we have
$$n(n + 2) - 2N(\mathcal{CP}) \le \sum_{j \in T} s_j.$$

**Proof.** Applying Lemma 1 with $q = 1$ gives $|O_j| \le (n + 2) - n + 1 - 1 = 2$ for every option $O_j$ of every coordinate $j$. By Observation 2, the sets in $\mathcal{F}_j$ are pairwise disjoint, proving (1).

Fix $j \in \{1, \dots, n\}$. Since $0 \le |A_{j,t}|, |B_{j,t}| \le 2$ for every $t \in P_j$, classify the parameters $t \in P_j$ by the unordered multiset $\{|A_{j,t}|, |B_{j,t}|\}$: let $a_j, b_j, w_j, c_j, u_j, z_j \ge 0$ be the numbers of parameters of types $\{2,2\}$, $\{2,1\}$, $\{2,0\}$, $\{1,1\}$, $\{1,0\}$, $\{0,0\}$, respectively. (Typically $z_j = 0$, as unused parameters do not occur, though allowing $z_j \ge 0$ handles any convention.) Counting cubes, parameters, and $2$-element options in coordinate $j$ yields
$$\begin{aligned}
n + 2 &= 4a_j + 3b_j + 2w_j + 2c_j + u_j, \\
r_j   &= a_j + b_j + w_j + c_j + u_j + z_j, \\
s_j   &= 2a_j + b_j + w_j.
\end{aligned}$$
Subtracting twice the second equation from the first gives
$$n + 2 - 2r_j = 2a_j + b_j - u_j - 2z_j = s_j - w_j - u_j - 2z_j.$$
Furthermore, since $n + 2$ is even, reducing the first equation modulo $2$ gives $b_j + u_j \equiv 0 \pmod 2$, so $b_j \equiv u_j \pmod 2$.

We now bound $n + 2 - 2r_j$ in terms of $s_j$:
- If $s_j = 0$, then $a_j = b_j = w_j = 0$, so $n + 2 - 2r_j = -u_j - 2z_j \le 0$.
- If $s_j = 1$, then $2a_j + b_j + w_j = 1$ with nonnegative integers forces $a_j = 0$ and either:
  - $(b_j, w_j) = (0, 1)$, giving $n + 2 - 2r_j = -u_j - 2z_j \le 0$; or
  - $(b_j, w_j) = (1, 0)$, in which case $u_j \equiv b_j = 1 \pmod 2$ and $u_j \ge 0$ force $u_j \ge 1$, giving $n + 2 - 2r_j = 1 - u_j - 2z_j \le 0$.
- If $s_j \ge 2$, then $n + 2 - 2r_j = s_j - w_j - u_j - 2z_j \le s_j$.

Summing over all $j = 1, \dots, n$ and recalling $N(\mathcal{CP}) = \sum_{j=1}^n r_j$ gives
$$n(n + 2) - 2N(\mathcal{CP}) = \sum_{j=1}^n (n + 2 - 2r_j) \le \sum_{j \in T} s_j. \qquad \square$$

---

## Lemma 3 (Cross-Intersecting Matchings Bound)

Under the hypotheses and notation of Lemma 2,
$$\sum_{j \in T} s_j \le \max\!\left(6,\, \left\lfloor \frac{n + 2}{2} \right\rfloor\right).$$

**Proof.** First, let $j_1 \ne j_2$ be any two distinct coordinates and let $P \in \mathcal{F}_{j_1}$, $Q \in \mathcal{F}_{j_2}$. Applying Lemma 1 with $S = \{j_1, j_2\}$ ($q = 2$) yields $|P \cup Q| \le (n + 2) - n + 2 - 1 = 3$. Since $|P| = |Q| = 2$, we have $|P \cap Q| = |P| + |Q| - |P \cup Q| \ge 1$, so $P \cap Q \ne \emptyset$. Thus the families $\{\mathcal{F}_j\}_{j \in T}$ are pairwise cross-intersecting.

We consider three cases according to $|T|$:
- **Case 1: $|T| = 0$.** Then $\sum_{j \in T} s_j = 0 \le 6$.
- **Case 2: $|T| = 1$.** Write $T = \{j_1\}$. By Lemma 2.1, $\mathcal{F}_{j_1}$ consists of $s_{j_1}$ pairwise disjoint $2$-element subsets of $\{1, \dots, n + 2\}$, so $2s_{j_1} \le n + 2$, i.e., $s_{j_1} \le \lfloor (n + 2)/2 \rfloor$.
- **Case 3: $|T| \ge 2$.**
  - First, $s_j = 2$ for every $j \in T$. Indeed, suppose some $j_1 \in T$ had $s_{j_1} \ge 3$, and pick three pairwise disjoint $2$-sets $P_1, P_2, P_3 \in \mathcal{F}_{j_1}$. Choose any $j_2 \in T \setminus \{j_1\}$ and any $Q \in \mathcal{F}_{j_2}$ (possible since $s_{j_2} \ge 2$). By cross-intersection, $Q$ intersects each of the three pairwise disjoint sets $P_1, P_2, P_3$, forcing $|Q| \ge 3$, contradicting $|Q| = 2$.
  - Next, fix $j_1 \in T$ and write $\mathcal{F}_{j_1} = \{\{x_1, x_2\}, \{x_3, x_4\}\}$, where $x_1, x_2, x_3, x_4$ are four distinct elements of $\{1, \dots, n + 2\}$. For any $j \in T \setminus \{j_1\}$, write $\mathcal{F}_j = \{Q_1, Q_2\}$ with $Q_1, Q_2$ disjoint $2$-sets. Since each $Q_\ell$ must intersect both $\{x_1, x_2\}$ and $\{x_3, x_4\}$, each $Q_\ell$ contains exactly one element of $\{x_1, x_2\}$ and exactly one element of $\{x_3, x_4\}$. Because $Q_1 \cap Q_2 = \emptyset$, we have $Q_1 \cup Q_2 = \{x_1, x_2, x_3, x_4\}$, so $\mathcal{F}_j$ belongs to the $3$-element set of partitions of $\{x_1, x_2, x_3, x_4\}$ into two pairs:
    $$M_1 := \{\{x_1, x_2\}, \{x_3, x_4\}\}, \quad M_2 := \{\{x_1, x_3\}, \{x_2, x_4\}\}, \quad M_3 := \{\{x_1, x_4\}, \{x_2, x_3\}\}.$$
  - Finally, the map $j \mapsto \mathcal{F}_j$ on $T$ is injective: if two distinct coordinates $j, j' \in T$ satisfied $\mathcal{F}_j = \mathcal{F}_{j'} = \{P, P'\}$, then $P \in \mathcal{F}_j$ and $P' \in \mathcal{F}_{j'}$ would be disjoint, contradicting cross-intersection.
  - Hence $|T| \le 3$, and therefore $\sum_{j \in T} s_j = 2|T| \le 6$.

Combining Cases 1–3 completes the proof. $\square$

---

## Proof of the Theorem

For $n = 2$, $n + 2 = 4 = 2^2$, so by definition (`PackingProbability.tex`, lines 97–99) no non-extensible packing with $4$ cubes exists. For every even $n \ge 4$ and every non-extensible combinatorial torus cube packing $\mathcal{CP}$ with $m = n + 2$ cubes, Lemmas 2 and 3 yield
$$2N(\mathcal{CP}) \ge n(n + 2) - \max\!\left(6,\, \left\lfloor \frac{n + 2}{2} \right\rfloor\right),$$
so
$$N(\mathcal{CP}) \ge \frac{n(n + 2) - \max\!\left(6,\, \lfloor (n + 2)/2 \rfloor\right)}{2} = \frac{n(n + 1)}{2} + \frac{n - \max\!\left(6,\, \lfloor (n + 2)/2 \rfloor\right)}{2}.$$
For every even $n \ge 8$, we have both $n > 6$ and $n - \frac{n + 2}{2} = \frac{n - 2}{2} \ge 3 > 0$, so $N(\mathcal{CP}) > \frac{n(n + 1)}{2}$ strictly. Therefore no non-extensible combinatorial torus cube packing with $n + 2$ cubes and $\frac{n(n + 1)}{2}$ parameters exists for any even $n \ge 8$ (nor for $n = 2$), refuting the conjecture. $\square$
