# Disproof of the Labeled Matroid Homomorphism Characterization Question in Bhattacharyya–Grigorescu–Nordström–Xie (`arXiv:1008.4401v2`, 2010)

## 1. Exact Problem Statement

In A. Bhattacharyya, E. Grigorescu, J. Nordström, and N. Xie, *"Separations of Matroid Freeness Properties"* (`arXiv:1008.4401v2 [cs.CC]`, 2010-08-27; `ECCC TR10-136`, August 2010), let $\mathbb{F} = \mathbb{F}_2$ and $\mathcal{R} = \{0, 1\}$. Recall the paper's exact definitions:

- **Definition 1.1 (Matroid freeness, p. 2):** Given $M = \{\mathbf{v}_1, \dots, \mathbf{v}_k\} \subseteq \mathbb{F}_2^r$ and $\sigma \in \{0, 1\}^k$, a function $f : \mathbb{F}_2^n \to \{0, 1\}$ is *$(M, \sigma)$-free* if there does not exist any $\mathbb{F}_2$-linear map $L : \mathbb{F}_2^r \to \mathbb{F}_2^n$ such that $f(L(\mathbf{v}_i)) = \sigma_i$ for all $i \in [k]$.
- **Definition 2.1 (Separation, p. 5):** Property $\mathcal{Q}$ is *$\delta$-separated* from $\mathcal{P}$ if for infinitely many $n$ there exist $f_n : \mathbb{F}_2^n \to \{0, 1\}$ in $\mathcal{Q}$ with $\operatorname{dist}(f_n, \mathcal{P}) \ge \delta$, where $\operatorname{dist}(f, g) = \Pr_{\mathbf{x} \in \mathbb{F}_2^n}[f(\mathbf{x}) \neq g(\mathbf{x})]$.
- **Definitions 2.3–2.4 (Labeled matroid homomorphism, p. 6):** Given $M = \{\mathbf{v}_1, \dots, \mathbf{v}_k\} \subseteq \mathbb{F}_2^{k'}$ and $N = \{\mathbf{w}_1, \dots, \mathbf{w}_m\} \subseteq \mathbb{F}_2^{m'}$, a *labeled matroid homomorphism* $\phi : (M, \sigma) \to (N, \tau)$ is an $\mathbb{F}_2$-linear map $\phi : \mathbb{F}_2^{k'} \to \mathbb{F}_2^{m'}$ such that for every $i \in [k]$, $\phi(\mathbf{v}_i) = \mathbf{w}_j$ for some $j \in [m]$ with $\sigma_i = \tau_j$. We write $(M, \sigma) \hookrightarrow (N, \tau)$ if such a $\phi$ exists, and $(M, \sigma) \not\hookrightarrow (N, \tau)$ otherwise.
- **Definition 2.5 (Standard binary matroid representation, p. 7):** $M = \{\mathbf{v}_1, \dots, \mathbf{v}_k\} \subseteq \mathbb{F}_2^d$ satisfies $\mathbf{v}_i = \mathbf{e}_i$ for $1 \le i \le d$, and each remaining $\mathbf{v}_j$ ($j > d$) is an $\mathbb{F}_2$-linear combination of $\mathbf{e}_1, \dots, \mathbf{e}_d$.

**Section 6 "Concluding Remarks" (printed p. 19 / PDF p. 19), verbatim:**
> "Perhaps the most obvious open problem is in what generality our method of characterizing matroid freeness properties in terms of labeled homomorphisms can be made to work, and in particular whether it can be extended to arbitrary labeled graphic matroids, or even arbitrary linear matroids. That is, is it always true that $(M, \sigma)$-freeness is contained in $(N, \tau)$-freeness if and only if there is a labeled matroid homomorphism from $(M, \sigma)$ to $(N, \tau)$, and that the two properties must be well separated otherwise?"

(See also Section 3, p. 9: *"We note that it remains an intriguing open problem whether this connection holds in general for any pair of binary matroids $(M, \sigma)$ and $(N, \tau)$."*)

## 2. Main Result

**Theorem.** The answer is **No**, even for simple loopless binary graphic cycle matroids $(M(C_k), 0^{k-1}1)$ in standard binary representation over $\mathbb{F}_2$ (and with $\mathcal{R} = \{0, 1\}$):

1. **(Strict containment without homomorphism; also survives requiring $L$ injective.)** Let
   $$(M, \sigma) = (M(C_3), (0, 0, 1)) \quad\text{and}\quad (N, \tau) = (M(C_4), (0, 0, 0, 1)).$$
   Then for every $n \ge 1$:
   - Every $(M, \sigma)$-free function $f : \mathbb{F}_2^n \to \{0, 1\}$ is $(N, \tau)$-free, i.e., $(M, \sigma)\text{-freeness} \subseteq (N, \tau)\text{-freeness}$. (The same inclusion holds if Definition 1.1 is strengthened to require $L$ to be injective.)
   - Neither $(M, \sigma) \hookrightarrow (N, \tau)$ nor $(N, \tau) \hookrightarrow (M, \sigma)$.
   - Consequently, $(M, \sigma)$-freeness is **not** $\delta$-separated from $(N, \tau)$-freeness for any $\delta > 0$ (every $(M, \sigma)$-free function has distance $0$ from $(N, \tau)$-freeness).
   - The containment is strict and quantitatively separated in the reverse direction: the parity function $f_n(\mathbf{x}) = 1 - (\sum_{i=1}^n x_i \bmod 2)$ is $(N, \tau)$-free and satisfies $\operatorname{dist}(f_n, g) \ge 1/2$ for every $(M, \sigma)$-free function $g : \mathbb{F}_2^n \to \{0, 1\}$ (and $\ge 1/2 - 2^{-n} \ge 3/8$ for all $n \ge 3$ if $L$ is required to be injective).

2. **(Exact equality without bidirectional homomorphisms.)** Let
   $$(M, \sigma) = (M(C_3), (0, 0, 1)) \quad\text{and}\quad (N_5, \tau_5) = (M(C_5), (0, 0, 0, 0, 1)).$$
   Then for every $n \ge 1$, under Definition 1.1,
   $$(M, \sigma)\text{-freeness} = (N_5, \tau_5)\text{-freeness}$$
   (both equal the set of functions $f : \mathbb{F}_2^n \to \{0, 1\}$ whose zero-set $f^{-1}(0)$ is either $\emptyset$ or a linear subspace of $\mathbb{F}_2^n$), yet $(M, \sigma) \not\hookrightarrow (N_5, \tau_5)$ (while $(N_5, \tau_5) \hookrightarrow (M, \sigma)$). In particular, neither property is $\delta$-separated from the other for any $\delta > 0$.

3. **(Infinite families.)** For every integer $k \ge 3$, let $C_k$ be the simple $k$-cycle graph and define
   $$M(C_k) = \{\mathbf{e}_1, \dots, \mathbf{e}_{k-1}, \mathbf{e}_1 + \dots + \mathbf{e}_{k-1}\} \subseteq \mathbb{F}_2^{k-1}, \qquad \sigma^{(k)} = (\underbrace{0, \dots, 0}_{k-1}, 1).$$
   - For all $m \ge 1$, $(M(C_{2m+1}), \sigma^{(2m+1)})$-freeness equals $(M(C_3), \sigma^{(3)})$-freeness (zero-set is $\emptyset$ or a linear subspace of $\mathbb{F}_2^n$).
   - For all $m \ge 2$, $(M(C_{2m}), \sigma^{(2m)})$-freeness equals $(M(C_4), \sigma^{(4)})$-freeness (zero-set is $\emptyset$ or an affine subspace of $\mathbb{F}_2^n$).
   - For all $k \ge 4$, $(M(C_3), \sigma^{(3)})\text{-freeness} \subsetneq (M(C_{2m}), \sigma^{(2m)})\text{-freeness}$ (for $2m \ge 4$) and $(M(C_3), \sigma^{(3)}) \not\hookrightarrow (M(C_k), \sigma^{(k)})$.
   - For all $m \ge 3$, $(M(C_4), \sigma^{(4)}) \not\hookrightarrow (M(C_{2m}), \sigma^{(2m)})$.

*(Note: By flipping outputs $0 \leftrightarrow 1$, the dual patterns $(1, \dots, 1, 0)$ yield the exact same counterexamples.)*

## 3. Proofs

### 3.1 Well-definedness of $(M(C_k), \sigma^{(k)})$

For any $k \ge 3$, the simple cycle graph $C_k$ has $k$ edges and a unique cycle consisting of all $k$ edges. Any $k - 1$ edges form a spanning tree (a basis of $M(C_k)$ over $\mathbb{F}_2$), and the unique remaining edge is the $\mathbb{F}_2$-sum of those $k - 1$ basis edges. Hence $M(C_k) = \{\mathbf{e}_1, \dots, \mathbf{e}_{k-1}, \mathbf{e}_1 + \dots + \mathbf{e}_{k-1}\} \subseteq \mathbb{F}_2^{k-1}$ is a loopless binary graphic matroid in standard binary representation (Definition 2.5), and up to relabeling (since $C_k$ is edge-transitive) the labeled matroid $(M(C_k), \sigma^{(k)})$ is independent of which single edge receives label $1$ and which $k - 1$ edges form the basis.

### 3.2 Proof of Characterization and Containments

Let $f : \mathbb{F}_2^n \to \{0, 1\}$ and write $Z = f^{-1}(0)$.

**Claim A (Odd cycles).** For every $m \ge 1$ and $n \ge 1$, $f$ is $(M(C_{2m+1}), \sigma^{(2m+1)})$-free if and only if $Z = \emptyset$ or $Z$ is a linear subspace of $\mathbb{F}_2^n$.

*Proof.* By Definition 1.1, $f$ is $(M(C_{2m+1}), \sigma^{(2m+1)})$-free iff
$$\forall \mathbf{x}_1, \dots, \mathbf{x}_{2m} \in \mathbb{F}_2^n:\quad \big(f(\mathbf{x}_1) = \dots = f(\mathbf{x}_{2m}) = 0\big) \implies f(\mathbf{x}_1 + \dots + \mathbf{x}_{2m}) = 0,$$
i.e., $Z$ is closed under sums of $2m$ (not necessarily distinct) elements.
- If $Z$ is $\emptyset$ or a linear subspace, then clearly $Z$ is closed under sums of $2m$ elements.
- Conversely, suppose $Z$ is closed under sums of $2m$ elements and $Z \neq \emptyset$. For any $\mathbf{x}, \mathbf{y} \in Z$, setting $\mathbf{x}_1 = \mathbf{x}$ and $\mathbf{x}_2 = \dots = \mathbf{x}_{2m} = \mathbf{y}$ gives $\mathbf{x}_1 + \dots + \mathbf{x}_{2m} = \mathbf{x} + (2m - 1)\mathbf{y} = \mathbf{x} + \mathbf{y}$ in $\mathbb{F}_2^n$ (since $2m - 1$ is odd). Thus $\mathbf{x} + \mathbf{y} \in Z$. Taking $\mathbf{y} = \mathbf{x}$ also gives $\mathbf{0} = \mathbf{x} + \mathbf{x} \in Z$. Since the only scalars in $\mathbb{F}_2$ are $0$ and $1$, $Z$ is a linear subspace of $\mathbb{F}_2^n$. $\square$

**Claim B (Even cycles).** For every $m \ge 2$ and $n \ge 1$, $f$ is $(M(C_{2m}), \sigma^{(2m)})$-free if and only if $Z = \emptyset$ or $Z$ is an affine subspace of $\mathbb{F}_2^n$.

*Proof.* By Definition 1.1, $f$ is $(M(C_{2m}), \sigma^{(2m)})$-free iff $Z$ is closed under sums of $2m - 1$ elements of $Z$.
- Over $\mathbb{F}_2$, an affine subspace $A = \mathbf{a} + S$ (where $S \le \mathbb{F}_2^n$ is a linear subspace) satisfies: for any $\mathbf{a} + \mathbf{s}_1, \dots, \mathbf{a} + \mathbf{s}_{2m-1} \in A$, their sum is $(2m-1)\mathbf{a} + \sum_{i=1}^{2m-1} \mathbf{s}_i = \mathbf{a} + \sum_{i=1}^{2m-1} \mathbf{s}_i \in A$ since $2m - 1$ is odd.
- Conversely, suppose $Z$ is closed under sums of $2m - 1$ elements and $Z \neq \emptyset$. Pick $\mathbf{a} \in Z$ and set $S = Z + \mathbf{a} = \{\mathbf{x} + \mathbf{a} : \mathbf{x} \in Z\}$. Clearly $\mathbf{0} = \mathbf{a} + \mathbf{a} \in S$. For any $\mathbf{s}_1, \mathbf{s}_2 \in S$, write $\mathbf{s}_1 = \mathbf{x} + \mathbf{a}$ and $\mathbf{s}_2 = \mathbf{y} + \mathbf{a}$ with $\mathbf{x}, \mathbf{y} \in Z$. Applying closure to the $2m - 1$ elements $\mathbf{x}, \mathbf{y}, \mathbf{a}, \dots, \mathbf{a}$ (with $2m - 3 \ge 1$ copies of $\mathbf{a}$, an odd number) yields $\mathbf{x} + \mathbf{y} + \mathbf{a} \in Z$, so $\mathbf{s}_1 + \mathbf{s}_2 = (\mathbf{x} + \mathbf{y} + \mathbf{a}) + \mathbf{a} \in S$. Hence $S$ is a linear subspace and $Z = \mathbf{a} + S$ is an affine subspace. $\square$

Since every linear subspace is an affine subspace, Claims A and B immediately imply:
- $(M(C_3), \sigma^{(3)})\text{-freeness} = (M(C_{2m+1}), \sigma^{(2m+1)})\text{-freeness}$ for all $m \ge 1$ and $n \ge 1$.
- $(M(C_4), \sigma^{(4)})\text{-freeness} = (M(C_{2m}), \sigma^{(2m)})\text{-freeness}$ for all $m \ge 2$ and $n \ge 1$.
- $(M(C_3), \sigma^{(3)})\text{-freeness} \subseteq (M(C_4), \sigma^{(4)})\text{-freeness}$ for all $n \ge 1$.

**Direct proof for injective $L$ on $(M(C_3), \sigma^{(3)})$ vs $(M(C_4), \sigma^{(4)})$:** Suppose $f : \mathbb{F}_2^n \to \{0, 1\}$ contains $(M(C_4), \sigma^{(4)})$ via an injective linear map $L : \mathbb{F}_2^3 \to \mathbb{F}_2^n$. Let $\mathbf{x} = L(\mathbf{e}_1)$, $\mathbf{y} = L(\mathbf{e}_2)$, $\mathbf{z} = L(\mathbf{e}_3)$. Then $\mathbf{x}, \mathbf{y}, \mathbf{z}$ are linearly independent over $\mathbb{F}_2$, $f(\mathbf{x}) = f(\mathbf{y}) = f(\mathbf{z}) = 0$, and $f(\mathbf{x} + \mathbf{y} + \mathbf{z}) = 1$.
- If $f(\mathbf{x} + \mathbf{y}) = 1$, define $L' : \mathbb{F}_2^2 \to \mathbb{F}_2^n$ by $L'(\mathbf{e}_1) = \mathbf{x}$, $L'(\mathbf{e}_2) = \mathbf{y}$. Then $L'$ is injective and maps $(M(C_3), \sigma^{(3)})$ to $(\mathbf{x}, \mathbf{y}, \mathbf{x}+\mathbf{y})$ with labels $(0, 0, 1)$.
- If $f(\mathbf{x} + \mathbf{y}) = 0$, define $L' : \mathbb{F}_2^2 \to \mathbb{F}_2^n$ by $L'(\mathbf{e}_1) = \mathbf{x} + \mathbf{y}$, $L'(\mathbf{e}_2) = \mathbf{z}$. Since $\mathbf{x}, \mathbf{y}, \mathbf{z}$ are linearly independent, so are $\mathbf{x} + \mathbf{y}$ and $\mathbf{z}$; thus $L'$ is injective and maps $(M(C_3), \sigma^{(3)})$ to $(\mathbf{x}+\mathbf{y}, \mathbf{z}, \mathbf{x}+\mathbf{y}+\mathbf{z})$ with labels $(0, 0, 1)$.

Hence $(M(C_3), \sigma^{(3)})\text{-freeness} \subseteq (M(C_4), \sigma^{(4)})\text{-freeness}$ holds for all $n \ge 1$ even under the injective-$L$ variant.

### 3.3 Proof of Non-Existence of Labeled Matroid Homomorphisms

**Claim C.**
1. For every $k \ge 4$, $(M(C_3), \sigma^{(3)}) \not\hookrightarrow (M(C_k), \sigma^{(k)})$.
2. For every $m \ge 3$, $(M(C_4), \sigma^{(4)}) \not\hookrightarrow (M(C_{2m}), \sigma^{(2m)})$.
3. $(M(C_4), \sigma^{(4)}) \not\hookrightarrow (M(C_3), \sigma^{(3)})$.
4. $(M(C_5), \sigma^{(5)}) \hookrightarrow (M(C_3), \sigma^{(3)})$ (for completeness).

*Proof.* For any $\mathbf{v} \in \mathbb{F}_2^d$, let $|\mathbf{v}|$ denote its Hamming weight (number of $1$-coordinates). Over $\mathbb{F}_2$, $|\mathbf{u} + \mathbf{v}| \le |\mathbf{u}| + |\mathbf{v}|$ and $|\mathbf{u} + \mathbf{v}| \equiv |\mathbf{u}| + |\mathbf{v}| \pmod 2$.

1. Suppose $\phi : \mathbb{F}_2^2 \to \mathbb{F}_2^{k-1}$ is a labeled matroid homomorphism $(M(C_3), \sigma^{(3)}) \to (M(C_k), \sigma^{(k)})$. Label preservation forces $\phi(\mathbf{e}_1), \phi(\mathbf{e}_2) \in \{\mathbf{e}_1, \dots, \mathbf{e}_{k-1}\}$ (each of weight $1$) and $\phi(\mathbf{e}_1 + \mathbf{e}_2) = \mathbf{e}_1 + \dots + \mathbf{e}_{k-1}$ (weight $k - 1$). By linearity, $|\phi(\mathbf{e}_1 + \mathbf{e}_2)| = |\phi(\mathbf{e}_1) + \phi(\mathbf{e}_2)| \in \{0, 2\}$, contradicting $k - 1 \ge 3$.
2. Suppose $\phi : \mathbb{F}_2^3 \to \mathbb{F}_2^{2m-1}$ is a labeled matroid homomorphism $(M(C_4), \sigma^{(4)}) \to (M(C_{2m}), \sigma^{(2m)})$. Then $\phi(\mathbf{e}_1), \phi(\mathbf{e}_2), \phi(\mathbf{e}_3) \in \{\mathbf{e}_1, \dots, \mathbf{e}_{2m-1}\}$ (weight $1$), so $|\phi(\mathbf{e}_1 + \mathbf{e}_2 + \mathbf{e}_3)| \le 3$, contradicting $|\mathbf{e}_1 + \dots + \mathbf{e}_{2m-1}| = 2m - 1 \ge 5$.
3. Suppose $\phi : \mathbb{F}_2^3 \to \mathbb{F}_2^2$ is a labeled matroid homomorphism $(M(C_4), \sigma^{(4)}) \to (M(C_3), \sigma^{(3)})$. Then $\phi(\mathbf{e}_1), \phi(\mathbf{e}_2), \phi(\mathbf{e}_3) \in \{\mathbf{e}_1, \mathbf{e}_2\}$ (each of weight $1$). By linearity, $|\phi(\mathbf{e}_1 + \mathbf{e}_2 + \mathbf{e}_3)| \equiv 1 + 1 + 1 \equiv 1 \pmod 2$, contradicting $|\mathbf{e}_1 + \mathbf{e}_2| = 2$.
4. Define $\phi : \mathbb{F}_2^4 \to \mathbb{F}_2^2$ by $\phi(\mathbf{e}_1) = \phi(\mathbf{e}_2) = \phi(\mathbf{e}_3) = \mathbf{e}_1$ and $\phi(\mathbf{e}_4) = \mathbf{e}_2$. Then $\phi(\mathbf{e}_1 + \mathbf{e}_2 + \mathbf{e}_3 + \mathbf{e}_4) = 3\mathbf{e}_1 + \mathbf{e}_2 = \mathbf{e}_1 + \mathbf{e}_2$, preserving all labels. $\square$

*(Remark on graph-theoretic wording, p. 6:)* The paper notes informally that for graphic matroids $(M(G), \sigma)$ and $(M(H), \tau)$, a labeled matroid homomorphism maps edges to edges of the same label sending cycles to cycles. For $C_3 \to C_k$ ($k \ge 4$), the unique cycle of $C_3$ has length $3$ while the unique cycle of $C_k$ has length $k > 3$, and no multiset of $3$ edges of $C_k$ forms a nonempty even-degree subgraph (every $3$-edge subgraph of a graph of girth $\ge 4$ has at least one vertex of degree $1$ or $3$). Likewise for $C_4 \to C_3$, any $3$ edges of $C_3$ assigned to $C_3$'s two $0$-edges have an odd-cardinality sum in $\mathbb{F}_2^2$ and cannot equal $\mathbf{e}_1 + \mathbf{e}_2$.

### 3.4 Strictness and Distance Lower Bound for the Parity Separator

For each $n \ge 1$, define $f_n : \mathbb{F}_2^n \to \{0, 1\}$ by
$$f_n(\mathbf{x}) = \begin{cases} 0 & \text{if } |\mathbf{x}| \text{ is odd,} \\ 1 & \text{if } |\mathbf{x}| \text{ is even.} \end{cases}$$
Let $O_n = f_n^{-1}(0)$ and $E_n = f_n^{-1}(1)$. Translation by $\mathbf{e}_1$ bijects $E_n$ with $O_n$, so $|O_n| = |E_n| = 2^{n-1}$.

- **$f_n$ is $(M(C_4), \sigma^{(4)})$-free:** For any $\mathbf{x}, \mathbf{y}, \mathbf{z} \in O_n$, $|\mathbf{x} + \mathbf{y} + \mathbf{z}| \equiv 1 + 1 + 1 \equiv 1 \pmod 2$, so $\mathbf{x} + \mathbf{y} + \mathbf{z} \in O_n$, i.e., $f_n(\mathbf{x} + \mathbf{y} + \mathbf{z}) = 0$.
- **Distance from $(M(C_3), \sigma^{(3)})$-freeness:** Let $g : \mathbb{F}_2^n \to \{0, 1\}$ be any $(M(C_3), \sigma^{(3)})$-free function, and let $S = g^{-1}(0)$. By Claim A, $S = \emptyset$ or $S$ is a linear subspace of $\mathbb{F}_2^n$. The number of disagreements between $f_n$ and $g$ is $|S \triangle O_n| = |S| + |O_n| - 2|S \cap O_n|$.
  - If $S = \emptyset$: $|S \triangle O_n| = 2^{n-1}$.
  - If $S$ is a linear subspace and $S \subseteq E_n$: $S \cap O_n = \emptyset$, so $|S \triangle O_n| = |S| + 2^{n-1} \ge 2^{n-1}$.
  - If $S$ is a linear subspace and $S \not\subseteq E_n$: pick $\mathbf{v} \in S \cap O_n$. Translation by $\mathbf{v}$ bijects $S \cap E_n$ with $S \cap O_n$, so $|S \cap O_n| = |S|/2$, giving $|S \triangle O_n| = |S| + 2^{n-1} - |S| = 2^{n-1}$.
  In all cases, $\operatorname{dist}(f_n, g) \ge 2^{n-1}/2^n = 1/2$.
- **Injective-$L$ variant:** If $g$ avoids injective copies of $(M(C_3), \sigma^{(3)})$, then $S' = g^{-1}(0) \cup \{\mathbf{0}\}$ is a linear subspace of $\mathbb{F}_2^n$ (any two distinct nonzero vectors over $\mathbb{F}_2$ are linearly independent, so $\mathbf{x}, \mathbf{y} \in S' \setminus \{\mathbf{0}\}$, $\mathbf{x} \neq \mathbf{y}$ forces $g(\mathbf{x}+\mathbf{y}) = 0$; the remaining cases $\mathbf{x}=\mathbf{0}$, $\mathbf{y}=\mathbf{0}$, or $\mathbf{x}=\mathbf{y}$ trivially land in $S'$). By the exact same argument, $|S' \triangle O_n| \ge 2^{n-1}$, so $|g^{-1}(0) \triangle O_n| \ge 2^{n-1} - 1$, giving $\operatorname{dist}(f_n, g) \ge 1/2 - 2^{-n} \ge 3/8$ for all $n \ge 3$ (and $f_n$ contains an injective copy of $(M(C_3), \sigma^{(3)})$ via $\mathbf{e}_1 \mapsto \mathbf{e}_1, \mathbf{e}_2 \mapsto \mathbf{e}_2$ for all $n \ge 2$).

## 4. Scope Remark

Our counterexamples refute Section 6's question for arbitrary labeled graphic matroids (and hence arbitrary linear/binary matroids), as well as the Section 3 question for binary matroids and Section 6's identical-property characterization. They do **not** refute the narrower complete-graph sub-question of characterizing $(M(K_d), \sigma)$-freeness containment in terms of labeled matroid homomorphisms between complete graphs (which remains open here, as $C_4$ and $C_5$ are not complete graphs).

## 5. Computational Verification

`verify.py` (pure Python stdlib, zero floats, zero banned operators `/`, `//`, `%`, `**`, `<<`, `>>`, `&`, `|`, `^`, `~`, AST-self-audited) independently verifies:
- All $\mathbb{F}_2$-linear maps for $(M(C_3), \sigma^{(3)}) \to (M(C_k), \sigma^{(k)})$ ($k = 4, 5, 6, 7$), $(M(C_4), \sigma^{(4)}) \to (M(C_3), \sigma^{(3)})$, $(M(C_4), \sigma^{(4)}) \to (M(C_6), \sigma^{(6)})$ return zero homomorphisms, and verifies the explicit witness $(M(C_5), \sigma^{(5)}) \hookrightarrow (M(C_3), \sigma^{(3)})$.
- Exhaustive check of all $2^8 = 256$ Boolean functions $f : \mathbb{F}_2^3 \to \{0, 1\}$ confirming:
  - $C_3$-free count $= 17$ (matching $\emptyset$ + the $16$ linear subspaces of $\mathbb{F}_2^3$),
  - $C_5$-free count $= 17$ (exact set equality with $C_3$-free),
  - $C_4$-free count $= 52$ (matching $\emptyset$ + the $51$ affine subspaces of $\mathbb{F}_2^3$),
  - $C_3$-free $\subsetneq$ $C_4$-free with $0$ violations,
  - Parity separator $f_3 \in C_4\text{-free} \setminus C_3\text{-free}$ with minimum Hamming distance $4$ of $8$ from all $17$ $C_3$-free functions,
  - Injective-$L$ variant on all $256$ functions: $\text{inj-}C_3\text{-free} \subsetneq \text{inj-}C_4\text{-free}$ with $0$ violations and $f_3$ at minimum Hamming distance $3$ of $8$ from all $\text{inj-}C_3\text{-free}$ functions.
- Exhaustive check on $n = 4$ ($16$ domain points) of parity separator $f_4$ avoiding $(M(C_4), \sigma^{(4)})$ across all $16^3 = 4096$ linear maps, hitting $(M(C_3), \sigma^{(3)})$ injectively, and having Hamming distance $\ge 8$ of $16$ from all $68$ subspace-or-empty functions.
- Graph-theoretic cycle/Eulerian edge-multiset check for $C_3 \not\to C_4$, $C_3 \not\to C_5$, $C_4 \not\to C_3$.
