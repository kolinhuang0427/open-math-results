# Complete Proof of Conjecture 1: `R'(1,1,b) >= 2b` for All `b >= 3` (Mishra & Pal 2013)

> **Disclaimer:** This proof and accompanying computational check are **not externally peer-reviewed and not formalized in Lean 4**.
>
> **Verification note:** `verify.py` performs **finite pure-integer sanity checks only** (the paper's `b = 3` and `b = 4` examples, the explicit simple `2-(6,3,2)` design giving `R'(1,1,3) = 7`, the `b = 2` boundary, the inductive construction for `b = 3..30` with exhaustive `K_{1,1,b}` enumeration for `b <= 7`, Case-2 cyclic-gap disjointness for even `b = 4..200`, handshaking parity for even `b = 4..30`, and the arithmetic divisibility conditions for the Dehon (1983) context remark for `b = 3..200`). The proof for **all** integers $b \ge 3$ is the analytical argument below.

## 1. Problem Statement and Definitions

From Tapas Kumar Mishra and Sudebkumar Prasant Pal, *"Lower bounds for Ramsey numbers for complete bipartite and 3-uniform tripartite subgraphs"*, *Journal of Graph Algorithms and Applications* (JGAA) **17**(6):671–688, 2013 (`doi:10.7155/jgaa.00311`, §4, pp. 683–685):

- A *simple $3$-uniform hypergraph* $G = (V, E)$ has edge set $E \subseteq \binom{V}{3}$. Its *complement* is $G' = (V, E^c)$, where $E^c = \binom{V}{3} \setminus E$.
- The *complete tripartite $3$-uniform hypergraph* $K_{a,b,c}$ has pairwise disjoint vertex sets $A, B, C$ of sizes $a, b, c$, respectively, and consists of all $abc$ hyperedges $\{u, v, w\}$ with $u \in A$, $v \in B$, and $w \in C$.
- $R'(a, b, c)$ is the minimum positive integer $n$ such that for every $n$-vertex simple $3$-uniform hypergraph $G = (V, E)$, either $G$ or $G'$ contains a copy of $K_{a,b,c}$.

The authors prove $R'(1,1,1) = 3$, $R'(1,1,2) = 4$ (`Theorem 7`), and $R'(1,1,b) \le 2b + 1$ (`Theorem 8`), exhibit examples establishing $R'(1,1,3) > 5$ (`Figure 3`) and $R'(1,1,4) > 6$, and state (`§4`, p. 685, for all integers $b \ge 3$):

> **Conjecture 1.** $R'(1,1,b) \ge 2b$.
>
> *(Note that settling this conjecture positively would require showing that for some $(2b-1)$-vertex $3$-uniform hypergraph $G$, neither $G$ nor $G'$ has a $K_{1,1,b}$.)*

## 2. Main Theorem

**Theorem.** *For every integer $b \ge 3$, there exists a simple $3$-uniform hypergraph $G_b = (V_b, E_b)$ on $|V_b| = 2b - 1$ vertices such that neither $G_b$ nor its complement $G_b'$ contains a copy of $K_{1,1,b}$. Consequently, $R'(1,1,b) \ge 2b$ for all integers $b \ge 3$.*

*(For $b = 1, 2$, the inequality $R'(1,1,b) \ge 2b$ also holds directly from $R'(1,1,1) = 3$ and `Theorem 7`, $R'(1,1,2) = 4$.)*

### Proof

#### Step 1: Codegree characterization

For any simple $3$-uniform hypergraph $G = (V, E)$ and any unordered pair $\{u, v\} \in \binom{V}{2}$, define the *codegree*
$$d_G(u, v) := \bigl|\{w \in V \setminus \{u, v\} : \{u, v, w\} \in E\}\bigr|.$$
A copy of $K_{1,1,b}$ in $G$ consists precisely of an unordered pair $\{u, v\} \in \binom{V}{2}$ together with $b$ distinct vertices $w_1, \dots, w_b \in V \setminus \{u, v\}$ such that $\{u, v, w_i\} \in E$ for every $1 \le i \le b$. Hence $G$ is $K_{1,1,b}$-free if and only if $d_G(u, v) \le b - 1$ for all $\{u, v\} \in \binom{V}{2}$.

When $|V| = 2b - 1$, every pair $\{u, v\} \in \binom{V}{2}$ satisfies
$$d_G(u, v) + d_{G'}(u, v) = |V \setminus \{u, v\}| = 2b - 3.$$
Therefore, neither $G$ nor $G'$ contains a $K_{1,1,b}$ if and only if both $d_G(u, v) \le b - 1$ and $(2b - 3) - d_G(u, v) \le b - 1$ hold for every pair, i.e.,
$$d_G(u, v) \in \{b - 2, b - 1\} \qquad \text{for all } \{u, v\} \in \tbinom{V}{2}. \tag{$*_b$}$$

Observe that $(*_b)$ is invariant under complementation $G \mapsto G'$, since $(2b - 3) - (b - 2) = b - 1$ and $(2b - 3) - (b - 1) = b - 2$.

We construct a simple $3$-uniform hypergraph $G_b = (V_b, E_b)$ on $|V_b| = 2b - 1$ vertices satisfying $(*_b)$ by induction on $b \ge 3$.

#### Step 2: Base case ($b = 3$, $|V_3| = 5$)

Let $V_3 = \mathbb{Z}_5$ and $E_3 = \{\{i, i+1, i+2\} : i \in \mathbb{Z}_5\}$ (addition modulo $5$). These $5$ sets are distinct $3$-subsets of $\mathbb{Z}_5$. Every unordered pair in $\binom{\mathbb{Z}_5}{2}$ can be written as $\{a, a+r\}$ with $a \in \mathbb{Z}_5$ and $r \in \{1, 2\}$ (if $r \in \{3, 4\}$, swap the two endpoints to obtain $5 - r \in \{1, 2\}$). Checking the $3$ choices of $w \in \mathbb{Z}_5 \setminus \{a, a+r\}$:

- If $r = 1$: $\{a, a+1, w\} \in E_3$ for $w = a+2$ (triple $\{a, a+1, a+2\}$) and $w = a+4$ (triple $\{a+4, a, a+1\}$), while $\{a, a+1, a+3\}$ has cyclic gaps $(1, 2, 2)$ modulo $5$ and does not lie in $E_3$. Thus $d_{G_3}(a, a+1) = 2 \in \{1, 2\}$.
- If $r = 2$: $\{a, a+2, w\} \in E_3$ for $w = a+1$ (triple $\{a, a+1, a+2\}$), while $\{a, a+2, a+3\}$ (cyclic gaps $(2, 1, 2)$) and $\{a, a+2, a+4\}$ (cyclic gaps $(2, 2, 1)$) do not lie in $E_3$. Thus $d_{G_3}(a, a+2) = 1 \in \{1, 2\}$.

Hence $G_3$ satisfies $(*_3)$. (Mishra & Pal's `Figure 3` also exhibits a $5$-triple hypergraph satisfying $(*_3)$.)

#### Step 3: Inductive step ($b \to b + 1$, for $b \ge 3$)

Assume $G_b = (V, E_b)$ is a simple $3$-uniform hypergraph on $|V| = 2b - 1$ vertices satisfying $(*_b)$. Introduce two distinct new vertices $x, y \notin V$ and set $V' := V \cup \{x, y\}$, so $|V'| = 2b + 1 = 2(b + 1) - 1$. We construct $G_{b+1} = (V', E_{b+1})$ satisfying $(*_{b+1})$, i.e., $d_{G_{b+1}}(p, q) \in \{b - 1, b\}$ for all $\{p, q\} \in \binom{V'}{2}$.

##### Case 1: $b$ is odd ($b \ge 3$)

Set $k := (b - 1)/2 \in \mathbb{Z}$. Since $b \ge 3$ is odd, $k \ge 1$ and $2k = b - 1 < 2b - 1$. Identify $V$ with $\mathbb{Z}_{2b-1}$ and define the circulant graph $H = (V, E_H)$ by
$$E_H := \{\{u, u + j\} : u \in \mathbb{Z}_{2b-1},\ 1 \le j \le k\} \pmod{2b - 1}.$$
Because $k < 2b - 1 - k$ (equivalently $2k < 2b - 1$), the $2k$ offsets $\{1, \dots, k\} \cup \{2b - 1 - k, \dots, 2b - 2\}$ are pairwise distinct and nonzero modulo $2b - 1$. Hence $H$ is a simple $(b - 1)$-regular graph on $V$.

Since $0 \le b - 1 \le 2b - 1$, fix any subset $S \subseteq V$ of size $b - 1$ (e.g., $S = \{0, 1, \dots, b - 2\}$), and define
$$E_{b+1} := E_b \;\cup\; \{\{u, v, x\} : \{u, v\} \in E_H\} \;\cup\; \{\{u, v, y\} : \{u, v\} \in \tbinom{V}{2} \setminus E_H\} \;\cup\; \{\{u, x, y\} : u \in S\}.$$
The four constituent families are pairwise disjoint (distinguished by their intersections with $\{x, y\}$, which are $\emptyset$, $\{x\}$, $\{y\}$, and $\{x, y\}$, respectively), and every element is a $3$-subset of $V'$. Checking every unordered pair $\{p, q\} \in \binom{V'}{2}$:

1. **$p, q \in V$:** Exactly one of $\{p, q, x\}$ and $\{p, q, y\}$ lies in $E_{b+1}$ (according as $\{p, q\} \in E_H$ or not), and no triple containing $\{x, y\}$ contains $\{p, q\}$. Thus $d_{G_{b+1}}(p, q) = d_{G_b}(p, q) + 1 \in \{b - 1, b\}$.
2. **$p = u \in V$, $q = x$:** The triples containing $\{u, x\}$ are $\{u, v, x\}$ for $v \in N_H(u)$, plus $\{u, x, y\}$ iff $u \in S$. Thus
   $$d_{G_{b+1}}(u, x) = \deg_H(u) + \mathbf{1}[u \in S] = (b - 1) + \mathbf{1}[u \in S] \in \{b - 1, b\}.$$
3. **$p = u \in V$, $q = y$:** The triples containing $\{u, y\}$ are $\{u, v, y\}$ for $v \in (V \setminus \{u\}) \setminus N_H(u)$, plus $\{u, x, y\}$ iff $u \in S$. Since $|V \setminus \{u\}| = 2b - 2$ and $\deg_H(u) = b - 1$,
   $$d_{G_{b+1}}(u, y) = \bigl((2b - 2) - (b - 1)\bigr) + \mathbf{1}[u \in S] = (b - 1) + \mathbf{1}[u \in S] \in \{b - 1, b\}.$$
4. **$p = x$, $q = y$:** The triples containing $\{x, y\}$ are $\{u, x, y\}$ for $u \in S$, so $d_{G_{b+1}}(x, y) = |S| = b - 1 \in \{b - 1, b\}$.

Hence $G_{b+1}$ satisfies $(*_{b+1})$.

##### Case 2: $b$ is even ($b \ge 4$)

By $(*_b)$ and its invariance under complementation, we may assume $G_b$ contains at least one pair $\{w_1, w_2\} \in \binom{V}{2}$ with $d_{G_b}(w_1, w_2) = b - 1$ (if every pair has codegree $b - 2$ in $G_b$, replace $G_b$ by $G_b'$, in which every pair has codegree $(2b - 3) - (b - 2) = b - 1$).

Fix such a pair $\{w_1, w_2\}$ and identify $V$ with $\mathbb{Z}_{2b-1}$ via a bijection sending $w_2 \mapsto 0$ and $w_1 \mapsto b - 1$. Set $m := (b - 2)/2 \in \mathbb{Z}$; since $b \ge 4$ is even, $m \ge 1$ and $2m = b - 2 < 2b - 1$.

- Let $C = (V, E_C)$ be the circulant graph on $\mathbb{Z}_{2b-1}$ with $E_C := \{\{u, u + j\} : u \in \mathbb{Z}_{2b-1},\ 1 \le j \le m\}$ (modulo $2b - 1$). Its offset set $F := \{1, \dots, m\} \cup \{2b - 1 - m, \dots, 2b - 2\}$ has size $2m = b - 2$ and excludes $0$, so $C$ is a simple $(b - 2)$-regular graph on $V$.
- Let $M := \{\{i, i + b - 1\} : 1 \le i \le b - 1\}$. Its endpoints partition $\{1, \dots, b - 1\} \cup \{b, \dots, 2b - 2\} = \mathbb{Z}_{2b-1} \setminus \{0\}$, so $M$ is a matching of size $b - 1$ covering $V \setminus \{0\}$ and avoiding $0$.

For disjointness, observe that
$$m = \frac{b - 2}{2} < b - 1 < b < \frac{3b}{2} = (2b - 1) - \frac{b - 2}{2} = 2b - 1 - m,$$
since $b - 2 < 2b - 2 \iff b > 0$ and $2b < 3b \iff b > 0$. Thus neither $b - 1$ nor $(2b - 1) - (b - 1) = b$ lies in $F$. Every edge in $M$, as well as $\{0, b - 1\}$, has residue difference $\pm(b - 1) \equiv b - 1 \text{ or } b \pmod{2b - 1}$, so $E_C \cap M = \emptyset$ and $\{0, b - 1\} \notin E_C$. Because $0$ is not incident to any edge of $M$, also $\{0, b - 1\} \notin M$.

Set $E_H := E_C \cup M$ and $H := (V, E_H)$. Then $H$ is a simple graph with $\{w_1, w_2\} = \{0, b - 1\} \notin E_H$, $\deg_H(w_2) = \deg_H(0) = b - 2$, and $\deg_H(u) = (b - 2) + 1 = b - 1$ for every $u \in V \setminus \{0\}$ (in particular, $\deg_H(w_1) = b - 1$).

Since $b \ge 4$, we have $b - 3 \ge 1$ and $b - 1 < 2b - 1$; set $S := \{0, 1, \dots, b - 3\} \cup \{b - 1\} \subseteq V$. Then $|S| = b - 1$ and $\{w_1, w_2\} = \{0, b - 1\} \subseteq S$. Define
$$E_{b+1} := E_b \;\cup\; \{\{u, v, x\} : \{u, v\} \in E_H\} \;\cup\; \{\{u, v, y\} : \{u, v\} \in \tbinom{V}{2} \setminus (E_H \cup \{\{w_1, w_2\}\})\} \;\cup\; \{\{u, x, y\} : u \in S\}.$$
Again the four families are pairwise disjoint sets of $3$-subsets of $V'$. Checking every unordered pair $\{p, q\} \in \binom{V'}{2}$:

1. **$\{p, q\} = \{w_1, w_2\}$:** Neither $\{w_1, w_2, x\}$ nor $\{w_1, w_2, y\}$ belongs to $E_{b+1}$ (since $\{w_1, w_2\} \notin E_H$ and is explicitly excluded from the third family). Thus $d_{G_{b+1}}(w_1, w_2) = d_{G_b}(w_1, w_2) = b - 1 \in \{b - 1, b\}$.
2. **$p, q \in V$, $\{p, q\} \neq \{w_1, w_2\}$:** Exactly one of $\{p, q, x\}$ and $\{p, q, y\}$ belongs to $E_{b+1}$, so $d_{G_{b+1}}(p, q) = d_{G_b}(p, q) + 1 \in \{b - 1, b\}$.
3. **$p = w_2$, $q = x$:** Since $w_2 \in S$, $d_{G_{b+1}}(w_2, x) = \deg_H(w_2) + 1 = (b - 2) + 1 = b - 1 \in \{b - 1, b\}$.
4. **$p = w_2$, $q = y$:** Since $\{w_1, w_2\} \notin E_H$ and $w_2 \in S$, the number of $v \in V \setminus \{w_2\}$ with $\{w_2, v\} \notin E_H \cup \{\{w_1, w_2\}\}$ is $(2b - 2) - \deg_H(w_2) - 1 = 2b - 3 - (b - 2) = b - 1$. Thus $d_{G_{b+1}}(w_2, y) = (b - 1) + 1 = b \in \{b - 1, b\}$.
5. **$p = w_1$, $q = x$:** Since $w_1 \in S$, $d_{G_{b+1}}(w_1, x) = \deg_H(w_1) + 1 = (b - 1) + 1 = b \in \{b - 1, b\}$.
6. **$p = w_1$, $q = y$:** Since $\{w_1, w_2\} \notin E_H$ and $w_1 \in S$, the number of $v \in V \setminus \{w_1\}$ with $\{w_1, v\} \notin E_H \cup \{\{w_1, w_2\}\}$ is $(2b - 2) - \deg_H(w_1) - 1 = 2b - 3 - (b - 1) = b - 2$. Thus $d_{G_{b+1}}(w_1, y) = (b - 2) + 1 = b - 1 \in \{b - 1, b\}$.
7. **$p = u \in V \setminus \{w_1, w_2\}$, $q = x$:** $d_{G_{b+1}}(u, x) = \deg_H(u) + \mathbf{1}[u \in S] = (b - 1) + \mathbf{1}[u \in S] \in \{b - 1, b\}$.
8. **$p = u \in V \setminus \{w_1, w_2\}$, $q = y$:** Neither $\{u, w_1\}$ nor $\{u, w_2\}$ equals $\{w_1, w_2\}$, so $d_{G_{b+1}}(u, y) = (2b - 2 - \deg_H(u)) + \mathbf{1}[u \in S] = (b - 1) + \mathbf{1}[u \in S] \in \{b - 1, b\}$.
9. **$p = x$, $q = y$:** $d_{G_{b+1}}(x, y) = |S| = b - 1 \in \{b - 1, b\}$.

Thus $G_{b+1}$ satisfies $(*_{b+1})$ in both cases. By induction, $G_b$ exists for all integers $b \ge 3$, establishing $R'(1,1,b) \ge 2b$ for all $b \ge 3$. $\square$

## 3. Exact Value for Even `b >= 2` and Explicit Case `R'(1,1,3) = 7`

**Corollary.** *For every even integer $b \ge 2$, $R'(1,1,b) = 2b$.*

**Proof.** For $b = 2$ this is `Theorem 7` of Mishra & Pal ($R'(1,1,2) = 4$). For even $b \ge 4$, the main theorem gives $R'(1,1,b) \ge 2b$. Conversely, suppose some simple $3$-uniform hypergraph $G = (V, E)$ on $|V| = 2b$ vertices has neither $G$ nor $G'$ containing $K_{1,1,b}$. For every $\{u, v\} \in \binom{V}{2}$, we have $d_G(u, v) \le b - 1$ and $d_{G'}(u, v) = (2b - 2) - d_G(u, v) \le b - 1$, forcing $d_G(u, v) = b - 1$. Fix any vertex $u \in V$; its link graph $(V \setminus \{u\}, \{\{v, w\} : \{u, v, w\} \in E\})$ is a simple $(b - 1)$-regular graph on $2b - 1$ vertices. By the handshaking lemma, $(2b - 1)(b - 1)$ must be even, contradicting that $b$ even implies both $2b - 1$ and $b - 1$ are odd. $\square$

**Proposition (`b = 3`).** *$R'(1,1,3) = 7$.*

**Proof.** `Theorem 8` of Mishra & Pal gives $R'(1,1,3) \le 7$. On vertex set $\{0, 1, 2, 3, 4, 5\}$, let $E$ consist of the $10$ triples
$$\{\{i, i+1, 5\} : i \in \mathbb{Z}_5\} \;\cup\; \{\{i, i+1, i+3\} : i \in \mathbb{Z}_5\}$$
(arithmetic modulo $5$ on $\{0, 1, 2, 3, 4\}$). These $10$ triples are distinct (the first $5$ contain $5$; the last $5$ do not and have distinct cyclic gaps $(1, 2, 2)$). Every pair $\{i, 5\}$ lies in $\{i-1, i, 5\}$ and $\{i, i+1, 5\}$ (codegree $2$). Every pair $\{i, i+1\}$ lies in $\{i, i+1, 5\}$ and $\{i, i+1, i+3\}$ (codegree $2$). Every pair $\{i, i+2\}$ lies in $\{i-1, i, i+2\}$ and $\{i+2, i+3, i\}$ (codegree $2$). Thus $E$ is a simple $2$-$(6, 3, 2)$ design; every pair has codegree $2$ in $G$ and $(6 - 2) - 2 = 2$ in $G'$, so neither contains $K_{1,1,3}$. Hence $R'(1,1,3) \ge 7$. $\square$

## 4. Prior Combinatorial-Design Context (`Dehon 1983`) and Non-Claims

By **M. Dehon (1983)**, *"On the existence of 2-designs $S_\lambda(2, 3, v)$ without repeated blocks"*, *Discrete Mathematics* **43**(2–3):155–171, a simple $2$-$(v, 3, \lambda)$ design exists if and only if $1 \le \lambda \le v - 2$, $\lambda(v - 1) \equiv 0 \pmod 2$, and $\lambda v(v - 1) \equiv 0 \pmod 6$. Checking those three conditions shows that Dehon (1983) also yields `Conjecture 1` indirectly across all residue classes modulo $6$:

- **$b \equiv 1, 2 \pmod 3$:** With $(v, \lambda) = (2b - 1, b - 1)$, we have $b - 1 \le 2b - 3$ (for $b \ge 2$), $2 \mid 2(b - 1)^2$, and $6 \mid 2(b - 1)^2(2b - 1)$ (since $3 \mid b - 1$ or $3 \mid 2b - 1$). Thus a simple $2$-$(2b - 1, 3, b - 1)$ design exists, implying $R'(1,1,b) \ge 2b$ via Mishra & Pal's `Lemma 2`. (For $b \equiv 0 \pmod 3$, $3 \nmid (b - 1)(2b - 1)$, so `Lemma 2` does not apply.)
- **Odd $b \ge 3$ (in particular $b \equiv 3 \pmod 6$):** With $(v, \lambda) = (2b, b - 1)$, we have $b - 1 \le 2b - 2$ (for $b \ge 1$), $2 \mid (b - 1)(2b - 1)$ (since $b$ is odd), and $6 \mid 2b(b - 1)(2b - 1)$ (since one of $b, b - 1, 2b - 1$ is divisible by $3$). A simple $2$-$(2b, 3, b - 1)$ design has codegree $b - 1$ in both $G$ and $G'$; deleting any single vertex yields codegrees in $\{b - 2, b - 1\}$ on $2b - 1$ vertices (hence $R'(1,1,b) \ge 2b$), and keeping all $2b$ vertices together with `Theorem 8` ($R'(1,1,b) \le 2b + 1$) implies $R'(1,1,b) = 2b + 1$ for all odd $b \ge 3$.
- **$b \equiv 0 \pmod 6$ ($b \ge 6$):** With $(v, \lambda) = (2b - 2, b - 2)$, we have $b - 2 \le 2b - 4$ (for $b \ge 2$), $2 \mid (b - 2)(2b - 3)$ (since $b$ is even), and $6 \mid 2(b - 1)(b - 2)(2b - 3)$ (since $3 \mid b \implies 3 \mid 2b - 3$). Adding one vertex $x$ and all triples $\{u, v, x\}$ for edges $uv$ of a simple $(b - 2)$-regular graph on $2b - 2$ vertices (which exists since $b - 2$ is even and $0 < b - 2 < 2b - 3$) gives codegrees in $\{b - 2, b - 1\}$ on $2b - 1$ vertices.

No published paper was found that cites Mishra & Pal (2013) or applies Dehon (1983) to state or resolve `Conjecture 1`. The proof in §2 is completely self-contained, elementary, and constructive, and does not invoke Dehon (1983).

**Scope and non-claims:** Our unconditional self-contained proof establishes $R'(1,1,b) \ge 2b$ for all integers $b \ge 3$, $R'(1,1,b) = 2b$ for all even integers $b \ge 2$, and $R'(1,1,3) = 7$. It does **not** self-containedly establish $R'(1,1,b) = 2b + 1$ for odd $b \ge 5$ (which depends on Dehon 1983, not re-proved here), and it does not address $R'(a, b, c)$ for $(a, b) \neq (1, 1)$.

## 5. Finite Sanity Verification (`verify.py`)

Command: `/usr/bin/time -p .venv/bin/python -B -W error -u targets/mishra-pal-jgaa311-ramsey-k11b/verify.py` (exit `0`; `303` lines, `11,718` B, SHA-256 `25acc248951d610a102473cd8612434c62aeb42f73a39488daea4e5383e60121`):

```text
AST_SELF_AUDIT=PASS imports=['__future__', 'ast', 'itertools', 'pathlib'] binops=['Add', 'BitOr', 'FloorDiv', 'Mod', 'Mult', 'Sub'] augops=['Add'] unops=['Not'] fconsts=0 cconsts=0 open_calls=0 bad_names=0 bad_attrs=0 nodes=3328
PAPER_EXAMPLES_OK b=3_fig3 b=4_n6 exact_R113_eq_7
INDUCTION_VERIFIED b=3..30 (exhaustive_K11b_b<=7, even_parity_checks=14)
CASE2_GAP_DISJOINTNESS_VERIFIED even_b=4..200
DEHON_DIVISIBILITY_CHECKED b=3..200 ALL_CHECKS_PASSED
real 0.13
user 0.12
sys 0.00
```
