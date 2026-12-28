# Conditional Negative Resolution of Single-Exponential Model Checking for $\mathrm{ETL}$ (Libkin, *LMCS* 2006, §3.1, p. 10)

## 1. Statement and Scope

This proof resolves the open question stated in Leonid Libkin, *"Logics for Unranked Trees: An Overview"*, *Logical Methods in Computer Science*, Vol. **2**(3:2):1–31, 2006 (`doi:10.2168/lmcs-2(3:2)2006`, `lmcs:2244`, `arXiv:cs/0606062`, `Zbl 1126.03039`), §3.1 (*Logic ETL*), p. 10:

> "ETL formulae can thus be evaluated in linear time in the size of the tree, and double exponential time in $\|\phi\|$, by converting Boolean combinations into DNF. It is not known if ETL itself admits a $2^{O(\|\phi\|)} \cdot \|T\|$ model-checking algorithm."

**Framing:** All syntactic claims below are proved strictly under the **exact $\mathrm{ETL}$ grammar printed in Libkin (2006, §3.1, p. 9)** (also verified against the byte-identical `arXiv:cs/0606062` source; the paywalled precursor Neven–Schwentick, *PODS* 2000, `doi:10.1145/335168.335217`, could not be inspected directly).

Recall from Libkin (2006, §2.1 & §3.1, pp. 4, 9) that an ordered unranked $\Sigma$-tree is $T = \langle D, \prec_{\mathrm{ch}}^*, \prec_{\mathrm{ns}}^*, (P_a)_{a\in\Sigma}\rangle$, where $D \subset \mathbb{N}^*$ is a finite prefix-closed sibling-closed tree domain and $(P_a)_{a\in\Sigma}$ partitions $D$. In $\mathrm{ETL}$, atomic formulae are those of $\mathrm{MSO}$ allowing $\prec_{\mathrm{ch}}$ and $\prec_{\mathrm{ch}}^*$ and excluding $\prec_{\mathrm{ns}}^*$, and formulae are closed under:
- arbitrary Boolean combinations ($\neg, \wedge, \vee$);
- guarded first-order quantification: $\exists y\,(x \prec_{\mathrm{ch}} y \wedge \phi(x, y, X))$ and $\exists y\,(x \prec_{\mathrm{ch}}^* y \wedge \phi(x, y, X))$;
- guarded monadic second-order quantification: $\exists X\,(x \prec_{\mathrm{ch}}^* X \wedge \phi(x, X))$, where $x \prec_{\mathrm{ch}}^* X$ requires every element of $X$ to be a descendant of $x$, and $\phi$ contains no vertical path formulae;
- vertical path formulae $e^\downarrow(x, y)$ and horizontal path formulae $e^\rightarrow(x, \bar{X})$.

We prove that **full $\mathrm{ETL}$ does not admit a $2^{O(\|\phi\|)} \cdot \|T\|$ model-checking algorithm** under standard complexity assumptions (matching the conditional framework of Frick–Grohe 2004, cited immediately above §3.1 on p. 9):

- **Theorem 1 (Unbounded alphabet $\Sigma$, symbol-count vs. bit-length $\|\phi\|$):** There is a polynomial-time reduction mapping any 3-SAT instance $\varphi$ on $N \ge 2$ variables and $M \ge 1$ clauses to a $\Sigma$-tree $T_\varphi^{(1)}$ over an alphabet of size $|\Sigma| = k + 5$ ($k = \lceil \log_2 N \rceil$) with $\|T_\varphi^{(1)}\| = O((M + N) \log N)$ nodes, and an $\mathrm{ETL}$ unary formula $\Phi_k^{(1)}(r)$ of size $\|\Phi_k^{(1)}\| = O(\log N)$ symbols (bit-length $O(\log N \cdot \log \log N)$), such that $(T_\varphi^{(1)}, r) \models \Phi_k^{(1)}$ if and only if $\varphi$ is satisfiable. Consequently, a $2^{O(\|\phi\|)} \cdot \|T\|$ model-checking algorithm for $\mathrm{ETL}$ implies:
  - $\mathrm{P} = \mathrm{NP}$ when $\|\phi\|$ counts symbols/AST tokens; and
  - $\mathrm{NP} \subseteq \mathrm{DTIME}(n^{O(\log \log n)})$ when $\|\phi\|$ counts bits (where $n = |\varphi|$).

- **Theorem 2 (Fixed alphabet $|\Sigma| = 8$ and binary alphabet $|\Sigma| = 2$):** There is a polynomial-time reduction mapping any 3-SAT instance $\varphi$ on $N \ge 2$ variables and $M \ge 1$ clauses to a $\Sigma$-tree $T_\varphi^{(2)}$ over a fixed 8-letter alphabet $\Sigma_8 = \{\mathrm{root}, \mathrm{cl}, \mathrm{lit}, \mathrm{var}, \mathrm{pos}, L, R, 1\}$ with max out-degree $\le 4$ and $\|T_\varphi^{(2)}\| = O((M + N) \log N)$ nodes, and an $\mathrm{ETL}$ unary formula $\Phi_k^{(2)}(r)$ of size $\|\Phi_k^{(2)}\| = O(\log N \cdot \log \log N)$ (in both symbol count and bit length), such that $(T_\varphi^{(2)}, r) \models \Phi_k^{(2)}$ if and only if $\varphi$ is satisfiable. The same asymptotic bounds hold over the binary alphabet $\Sigma_2 = \{0, 1\}$. Consequently, a $2^{O(\|\phi\|)} \cdot \|T\|$ model-checking algorithm for $\mathrm{ETL}$ (even restricted to fixed $|\Sigma| = 2$ or $|\Sigma| = 8$) implies $\mathrm{NP} \subseteq \mathrm{DTIME}(n^{O(\log \log n)})$, which contradicts both $\mathrm{NP} \not\subseteq \mathrm{QP}$ and the Exponential Time Hypothesis (ETH).

*(Remark on the minimal fragment used:* Both reductions use only a **single unnested** $\exists X$ quantifier, **zero** $\prec_{\mathrm{ns}}^*$ (so they apply identically to unordered unranked trees), **zero** vertical path formulae $e^\downarrow$, **zero** horizontal path formulae $e^\rightarrow$, and are strictly in **negation normal form (NNF)**: every $\neg$ appears directly before an atom $X(y)$ or a guarded existential formula $\exists$.)

*(Remark on Theorem 3.4 and literal $\mathrm{ETL}^\circ$:* Libkin p. 9 defines $\mathrm{ETL}^\circ$ by replacing Boolean closure with "$\bigvee_i \bigwedge_j \phi'_{ij}$ ... where each $\phi'_{ij}$ is either $\phi_{ij}$ or $\neg \phi_{ij}$" for $\mathrm{ETL}^\circ$ formulae $\phi_{ij}$. Read literally, this recursive rule yields $\neg$, $\vee$, and $\wedge$ directly — both via De Morgan ($i=1, j=1$ gives $\neg \phi$; $i=2, j=1$ gives $\neg \phi_1 \vee \neg \phi_2$) and even without De Morgan or any $\neg$ over compound formulae (taking $i=1, j=0,\dots,k-1$ expresses the NNF conjunction $\mathrm{Match}_k(u, y) = \bigwedge_{i=0}^{k-1} \psi_i$ of DNF clauses $\psi_i$ in a single step). Hence every Boolean combination — including the strictly NNF formulae $\Phi_k^{(1)}$ and $\Phi_k^{(2)}$ — embeds into literal $\mathrm{ETL}^\circ$ with constant-factor blowup. Therefore, for Theorem 3.4 ($2^{O(\|\phi\|)} \cdot \|T\|$ for $\mathrm{ETL}^\circ$) to coexist with standard complexity assumptions, $\mathrm{ETL}^\circ$ must intend **flat DNF**, forbidding *any* compound Boolean combination (both $\neg$ and nested $\vee/\wedge$) from appearing as an argument $\phi_{ij}$ to the DNF constructor (so each $\phi_{ij}$ must be atomic, guarded-quantified, or a path formula). In our construction, the single CNF conjunction $\mathrm{Match}_k(u, y)$ inside $\exists y\,(u \prec_{\mathrm{ch}}^* y \wedge \cdots)$ is the exact source of the $2^k \ge N$ flat-DNF expansion.)

---

## 2. Construction of the 3-SAT Reductions

Let $\varphi = \bigwedge_{m=1}^M C_m$ be a 3-SAT instance over Boolean variables $x_0, \dots, x_{N-1}$, where each clause is $C_m = (\ell_{m,1} \vee \ell_{m,2} \vee \ell_{m,3})$ with $\ell_{m,t} \in \{x_j, \neg x_j : 0 \le j < N\}$.

- **Trivial edge cases:** If $M = 0$, $\varphi$ is satisfiable; if $N = 0$ and $M \ge 1$ (empty clause), it is unsatisfiable; if $N = 1$, evaluate both assignments $x_0 \in \{\mathrm{false}, \mathrm{true}\}$ in $O(M)$ time. Clauses with fewer than $3$ literals are padded to width $3$ by repeating a literal (preserving satisfiability). Hence assume $N \ge 2$ and $M \ge 1$.
- Let $k = \lceil \log_2 N \rceil \ge 1$, so $N \le 2^k < 2N$. For each $j \in \{0, \dots, N-1\}$, let $\mathrm{bit}_0(j), \dots, \mathrm{bit}_{k-1}(j) \in \{0, 1\}$ be the $k$-bit binary representation of $j$.

### 2.1 Shared Spine and Polarity Marker

Define the tree $T_\varphi$ with root $r$ labeled `root` and a single descending spine of length $4M + N$:
$$r \to c_1 \to u_{1,1} \to u_{1,2} \to u_{1,3} \to c_2 \to \cdots \to c_M \to u_{M,1} \to u_{M,2} \to u_{M,3} \to v_0 \to v_1 \to \cdots \to v_{N-1},$$
with labels $\lambda(r) = \mathrm{root}$, $\lambda(c_m) = \mathrm{cl}$, $\lambda(u_{m,t}) = \mathrm{lit}$, and $\lambda(v_j) = \mathrm{var}$. Each literal node $u_{m,t}$ receives one additional leaf child labeled `pos` if and only if $\ell_{m,t}$ is a positive literal $x_j$ (and no `pos` child if $\ell_{m,t}$ is negated $\neg x_j$).

Assign each literal node $u_{m,t}$ the index $\mathrm{idx}(u_{m,t}) = j$ where $\mathrm{var}(\ell_{m,t}) = x_j$, and assign each variable node $v_j$ the index $\mathrm{idx}(v_j) = j$.

### 2.2 Bit-Index Attachments (Variant 1 and Variant 2)

- **Variant 1 ($\Sigma_{k+5} = \{\mathrm{root}, \mathrm{cl}, \mathrm{lit}, \mathrm{var}, \mathrm{pos}, b_0, \dots, b_{k-1}\}$):**
  For each node $w \in \{u_{m,t}\} \cup \{v_j\}$ and each $i \in \{0, \dots, k-1\}$, attach a single leaf child labeled $b_i$ to $w$ if and only if $\mathrm{bit}_i(\mathrm{idx}(w)) = 1$. Define
  $$\alpha_i^{(1)}(x) \;\equiv\; \exists z\,(x \prec_{\mathrm{ch}} z \wedge P_{b_i}(z)).$$
  Because labels $\{\mathrm{cl}, \mathrm{lit}, \mathrm{var}, \mathrm{pos}, b_0, \dots, b_{k-1}\}$ are pairwise disjoint, $T_\varphi^{(1)} \models \alpha_i^{(1)}(w)$ iff $\mathrm{bit}_i(\mathrm{idx}(w)) = 1$. Note that Variant 1 nodes have max out-degree at most $k + 2$ (a literal node with `pos`, spine child, and all $k$ bit leaves).

- **Variant 2 ($\Sigma_8 = \{\mathrm{root}, \mathrm{cl}, \mathrm{lit}, \mathrm{var}, \mathrm{pos}, L, R, 1\}$):**
  Let $d = \lceil \log_2 k \rceil \ge 0$. For each node $w \in \{u_{m,t}\} \cup \{v_j\}$:
  - If $d = 0$ (i.e., $k = 1$, $N = 2$), attach a single leaf child labeled `1` to $w$ iff $\mathrm{bit}_0(\mathrm{idx}(w)) = 1$, and set $\alpha_0^{(2)}(x) \equiv \exists z\,(x \prec_{\mathrm{ch}} z \wedge P_1(z))$.
  - If $d \ge 1$, attach to $w$ a prefix-merged binary tree of depth $d$ whose internal nodes are labeled `L` (encoding `0`) or `R` (encoding `1`): for each $i \in \{0, \dots, k-1\}$ with $d$-bit representation $p_1 \cdots p_d \in \{0, 1\}^d$ (LSB-first), follow the unique path from $w$ taking the `L`-child for `0` and the `R`-child for `1` (creating missing nodes on demand), and attach a single leaf child labeled `1` to the resulting depth-$d$ node iff $\mathrm{bit}_i(\mathrm{idx}(w)) = 1$. Define
    $$\alpha_i^{(2)}(x) \;\equiv\; \exists z_1\,\bigl(x \prec_{\mathrm{ch}} z_1 \wedge P_{p_1}(z_1) \wedge \exists z_2\,\bigl(z_1 \prec_{\mathrm{ch}} z_2 \wedge P_{p_2}(z_2) \wedge \cdots \wedge \exists z_d\,\bigl(z_{d-1} \prec_{\mathrm{ch}} z_d \wedge P_{p_d}(z_d) \wedge \exists z'\,(z_d \prec_{\mathrm{ch}} z' \wedge P_1(z'))\bigr)\cdots\bigr)\bigr),$$
    where $p_s = L$ if $\mathrm{bit}_{s-1}(i) = 0$ and $p_s = R$ if $\mathrm{bit}_{s-1}(i) = 1$, reusing alternating bound variable names $z, z'$ so only two first-order variables appear in scope at any time.

  Every node $w$ has at most one spine child (labeled `cl`, `lit`, or `var`), at most one `pos` child, at most one `L`-child, and at most one `R`-child (hence **max out-degree $\le 4$** in Variant 2). Every internal bit-tree node has at most one `L`-child and at most one `R`-child, and only depth-$d$ bit-tree nodes can have a `1`-child (a leaf). Thus $T_\varphi^{(2)} \models \alpha_i^{(2)}(w)$ iff $\mathrm{bit}_i(\mathrm{idx}(w)) = 1$.

### 2.3 The $\mathrm{ETL}$ Formula $\Phi_k(r)$

For either variant ($v \in \{1, 2\}$, writing $\alpha_i = \alpha_i^{(v)}$), define:
$$\mathrm{pos}(u) \;\equiv\; \exists z\,(u \prec_{\mathrm{ch}} z \wedge P_{\mathrm{pos}}(z)),$$
$$\mathrm{Match}_k(u, y) \;\equiv\; \bigwedge_{i=0}^{k-1} \bigl((\alpha_i(u) \wedge \alpha_i(y)) \vee (\neg \alpha_i(u) \wedge \neg \alpha_i(y))\bigr),$$
$$\mathrm{Eq}(u, y, X) \;\equiv\; (\mathrm{pos}(u) \wedge X(y)) \vee (\neg \mathrm{pos}(u) \wedge \neg X(y)),$$
$$\mathrm{LitSat}(u, X) \;\equiv\; \exists y\,\bigl(u \prec_{\mathrm{ch}}^* y \wedge P_{\mathrm{var}}(y) \wedge \mathrm{Match}_k(u, y) \wedge \mathrm{Eq}(u, y, X)\bigr),$$
$$\mathrm{ClauseSat}(c, X) \;\equiv\; \exists u_1\,\bigl(c \prec_{\mathrm{ch}} u_1 \wedge P_{\mathrm{lit}}(u_1) \wedge \bigl(\mathrm{LitSat}(u_1, X) \vee \exists u_2\,(u_1 \prec_{\mathrm{ch}} u_2 \wedge P_{\mathrm{lit}}(u_2) \wedge (\mathrm{LitSat}(u_2, X) \vee \exists u_3\,(u_2 \prec_{\mathrm{ch}} u_3 \wedge P_{\mathrm{lit}}(u_3) \wedge \mathrm{LitSat}(u_3, X))))\bigr)\bigr),$$
$$\Phi_k(r) \;\equiv\; \exists X\,\bigl(r \prec_{\mathrm{ch}}^* X \wedge \neg \exists c\,(r \prec_{\mathrm{ch}}^* c \wedge P_{\mathrm{cl}}(c) \wedge \neg \mathrm{ClauseSat}(c, X))\bigr).$$

*(Syntax check against Libkin 2006, §3.1, p. 9:*
- $\alpha_i(x)$ and $\mathrm{pos}(u)$ use only $\exists z\,(x \prec_{\mathrm{ch}} z \wedge \phi(x, z))$ and unary labels; free variables are $\{x\}$ and $\{u\}$.
- $\mathrm{Match}_k(u, y)$ is a Boolean combination of unary subformulae $\alpha_i(u)$ and $\alpha_i(y)$; free variables are $\{u, y\}$.
- $\mathrm{Eq}(u, y, X)$ is a Boolean combination of $\mathrm{pos}(u)$ and $X(y)$; free variables are $\{u, y, X\}$.
- $\mathrm{LitSat}(u, X)$ applies $\exists y\,(u \prec_{\mathrm{ch}}^* y \wedge \phi(u, y, X))$; free variables are $\{u, X\}$.
- Each nested $\exists u_t$ in $\mathrm{ClauseSat}(c, X)$ applies $\exists u_t\,(u_{t-1} \prec_{\mathrm{ch}} u_t \wedge \phi(u_{t-1}, u_t, X))$; free variables of $\mathrm{ClauseSat}(c, X)$ are $\{c, X\}$.
- $\Phi_k(r)$ applies $\exists X\,(r \prec_{\mathrm{ch}}^* X \wedge \phi(r, X))$ with no vertical path formulae; free variable is $\{r\}$.
- Neither $\prec_{\mathrm{ns}}^*$, nor $e^\downarrow$, nor $e^\rightarrow$ appears anywhere, and every $\neg$ sits immediately in front of $X(y)$ or an existential subformula.)

---

## 3. Correctness

**Claim:** For both $v \in \{1, 2\}$, $(T_\varphi^{(v)}, r) \models \Phi_k^{(v)}$ if and only if $\varphi$ is satisfiable. (This holds identically whether $\prec_{\mathrm{ch}}^*$ is read as reflexive or irreflexive, because `root`, `cl`, `lit`, and `var` are pairwise disjoint labels.)

**Proof:**
First observe that every formula in $\Phi_k^{(v)}$ evaluates `X(y)` only when $P_{\mathrm{var}}(y)$ holds; hence membership in $X$ of any node outside $V = \{v_0, \dots, v_{N-1}\}$ has no effect. Thus subsets $X \subseteq \mathrm{Desc}(r)$ correspond surjectively to Boolean truth assignments $\tau_X : \{x_0, \dots, x_{N-1}\} \to \{\mathrm{false}, \mathrm{true}\}$ via $\tau_X(x_j) := [v_j \in X]$ (and every assignment $\tau$ arises from $X_\tau = \{v_j : \tau(x_j) = \mathrm{true}\} \subseteq V \subseteq \mathrm{Desc}(r)$).

Fix any $X \subseteq \mathrm{Desc}(r)$:
1. **Clause nodes:** The nodes of $T_\varphi^{(v)}$ labeled `cl` are precisely $c_1, \dots, c_M$, all of which are strict descendants of $r$. Hence $\neg \exists c\,(r \prec_{\mathrm{ch}}^* c \wedge P_{\mathrm{cl}}(c) \wedge \neg \mathrm{ClauseSat}(c, X))$ holds iff $(T_\varphi^{(v)}, c_m, X) \models \mathrm{ClauseSat}$ for every $m \in \{1, \dots, M\}$.
2. **Literal nodes of $c_m$:** Along the spine, the unique `lit`-child of $c_m$ is $u_{m,1}$; the unique `lit`-child of $u_{m,1}$ is $u_{m,2}$; the unique `lit`-child of $u_{m,2}$ is $u_{m,3}$. (No `pos` or bit-tree node is labeled `lit`.) Therefore $(T_\varphi^{(v)}, c_m, X) \models \mathrm{ClauseSat}$ iff $(T_\varphi^{(v)}, u_{m,t}, X) \models \mathrm{LitSat}$ for at least one $t \in \{1, 2, 3\}$.
3. **Unique variable matching:** For each $u_{m,t}$, the strict descendants labeled `var` are precisely $v_0, \dots, v_{N-1}$ (all lying strictly below $u_{m,t}$ on the spine; $u_{m,t}$ itself is labeled `lit`, not `var`, and no bit-tree or `pos` node is labeled `var`). By §2.2, for each $j \in \{0, \dots, N-1\}$,
   $$T_\varphi^{(v)} \models \mathrm{Match}_k(u_{m,t}, v_j) \iff \forall i \in \{0, \dots, k-1\},\ \mathrm{bit}_i(\mathrm{idx}(u_{m,t})) = \mathrm{bit}_i(j) \iff j = \mathrm{idx}(u_{m,t}).$$
   Since the indices $0, \dots, N-1$ are pairwise distinct, there is a unique node $y = v_j$ satisfying $u_{m,t} \prec_{\mathrm{ch}}^* y \wedge P_{\mathrm{var}}(y) \wedge \mathrm{Match}_k(u_{m,t}, y)$, namely $x_j = \mathrm{var}(\ell_{m,t})$.
4. **Literal satisfaction:** At that unique $v_j$, $(T_\varphi^{(v)}, u_{m,t}) \models \mathrm{pos}$ holds iff $\ell_{m,t} = x_j$, and $v_j \in X$ iff $\tau_X(x_j) = \mathrm{true}$. Thus $\mathrm{Eq}(u_{m,t}, v_j, X)$ holds iff $\tau_X$ satisfies $\ell_{m,t}$.

Combining (1)–(4), $(T_\varphi^{(v)}, r, X) \models \neg \exists c\,(r \prec_{\mathrm{ch}}^* c \wedge P_{\mathrm{cl}}(c) \wedge \neg \mathrm{ClauseSat}(c, X))$ holds iff $\tau_X \models C_m$ for all $m = 1, \dots, M$, i.e., $\tau_X \models \varphi$. Quantifying $\exists X\,(r \prec_{\mathrm{ch}}^* X \wedge \cdots)$ yields $(T_\varphi^{(v)}, r) \models \Phi_k^{(v)} \iff \varphi$ is satisfiable. $\square$

---

## 4. Extension to the Binary Alphabet $\Sigma_2 = \{0, 1\}$

To eliminate even the constant $8$-letter alphabet, assign each label $a \in \Sigma_8$ a distinct 3-bit code $\mathrm{enc}(a) = (e_1(a), e_2(a), e_3(a)) \in \{0, 1\}^3$. Transform $T_\varphi^{(2)}$ into a $\{0, 1\}$-labeled ordered unranked tree $T_\varphi^{(\mathrm{bin})}$ by replacing every node $w$ with a `0`-labeled node $w_0$ having two children:
- a `0`-labeled tag root $\mathrm{tag}(w)$, carrying a single unbranching 3-node descending chain $t_1 \to t_2 \to t_3$ labeled $e_1(\lambda(w)), e_2(\lambda(w)), e_3(\lambda(w))$ (with $t_3$ a leaf); and
- a `1`-labeled structural hub $\mathrm{str}(w)$, whose children are $\{w'_0 : w \prec_{\mathrm{ch}} w' \text{ in } T_\varphi^{(2)}\}$.

Every helper node has either at most one child ($\mathrm{tag}(w), t_1, t_2, t_3$) or exclusively `0`-labeled children ($\mathrm{str}(w)$), whereas every original-node representative $w_0$ is `0`-labeled and has both a `0`-child ($\mathrm{tag}(w)$) and a `1`-child ($\mathrm{str}(w)$). Thus the constant-size $\mathrm{ETL}$ formulae
$$\mathrm{isNode}(x) \;\equiv\; P_0(x) \wedge \exists z\,(x \prec_{\mathrm{ch}} z \wedge P_0(z)) \wedge \exists z\,(x \prec_{\mathrm{ch}} z \wedge P_1(z)),$$
$$\widehat{P}_a(x) \;\equiv\; \mathrm{isNode}(x) \wedge \exists z_0\,\bigl(x \prec_{\mathrm{ch}} z_0 \wedge P_0(z_0) \wedge \exists z_1\,(z_0 \prec_{\mathrm{ch}} z_1 \wedge P_{e_1(a)}(z_1) \wedge \exists z_2\,(z_1 \prec_{\mathrm{ch}} z_2 \wedge P_{e_2(a)}(z_2) \wedge \exists z_3\,(z_2 \prec_{\mathrm{ch}} z_3 \wedge P_{e_3(a)}(z_3))))\bigr)$$
identify $w_0$ and its original label $\lambda(w) = a$ exactly. Each original child step $\exists w\,(x \prec_{\mathrm{ch}} w \wedge \psi)$ is replaced by $\exists z\,(x \prec_{\mathrm{ch}} z \wedge P_1(z) \wedge \exists w\,(z \prec_{\mathrm{ch}} w \wedge \mathrm{isNode}(w) \wedge \widehat{\psi}))$ (keeping only two free first-order variables in scope), and each $\exists w\,(x \prec_{\mathrm{ch}}^* w \wedge \psi)$ keeps $\prec_{\mathrm{ch}}^*$ with $\mathrm{isNode}(w)$ conjoined. This increases $\|T_\varphi^{(2)}\|$ by the exact factor $6$ (each original node becomes $6$ nodes: $w_0, \mathrm{tag}(w), t_1, t_2, t_3, \mathrm{str}(w)$) and increases $\|\Phi_k^{(2)}\|$ by a constant factor, yielding $|\Sigma| = 2$, $\|T_\varphi^{(\mathrm{bin})}\| = O((M + N) \log N)$, and $\|\Phi_k^{(\mathrm{bin})}\| = O(\log N \cdot \log \log N)$. *(Note: the binary tree also preserves exact equivalence with $\varphi$ because `X` is read only at `isNode` nodes satisfying $\widehat{P}_{\mathrm{var}}$.)*

---

## 5. Size Bounds and Complexity Consequences

Let $n = |\varphi|$ be the input size of the 3-SAT instance $\varphi$ (with $N \ge 2$, $M \ge 1$, $k = \lceil \log_2 N \rceil$, $d = \lceil \log_2 k \rceil$).

1. **Tree sizes and polynomial-time construction:**
   - *Variant 1:* The spine has $4M + N + 1$ nodes; polarity leaves contribute at most $3M$; bit leaves contribute at most $(3M + N)k$. Thus $\|T_\varphi^{(1)}\| \le (4M + N + 1) + 3M + (3M + N)k = O((M + N) \log N)$ nodes (bit encoding $O((M + N) \log N \log \log N)$).
   - *Variant 2:* Each prefix-merged binary bit-tree of depth $d$ has at most $\sum_{\ell=1}^d 2^\ell = 2^{d+1} - 2 < 4k - 2$ internal nodes (since $2^d < 2k$) and at most $k$ leaf `1`-nodes, i.e., fewer than $5k - 2$ nodes total (for $d = 0, k = 1$, at most $1$ node). Thus $\|T_\varphi^{(2)}\| = O((M + N) \log N)$ nodes, and $\|T_\varphi^{(\mathrm{bin})}\| = 6\|T_\varphi^{(2)}\| = O((M + N) \log N)$ nodes. Both trees and formulae are constructible in time $\mathrm{poly}(M, N)$.

2. **Formula sizes (exact AST token count for $\mathrm{Match}_k$):**
   Counting strictly AST operators, quantifiers, and atoms (no grouping delimiters), each $\alpha_i^{(1)}$ uses $4$ tokens ($\exists z$, $\prec_{\mathrm{ch}}$, $\wedge$, $P_{b_i}$), and each $\alpha_i^{(2)}$ (for $d \ge 1$) uses $5d + 4$ tokens ($d$ outer layers each contributing $5$ tokens $\exists z_s, \prec_{\mathrm{ch}}, \wedge, P_{p_s}, \wedge$, plus the innermost layer contributing $4$ tokens $\exists z', \prec_{\mathrm{ch}}, \wedge, P_1$; at $d = 0$, $5 \cdot 0 + 4 = 4$). Since $\mathrm{Match}_k$ invokes each $\alpha_i$ four times plus $6k - 1$ Boolean connectives ($(k - 1)$ outer $\wedge$, $k$ inner $\vee$, $2k$ inner $\wedge$, and $2k$ inner $\neg$):
   - $\|\mathrm{Match}_k^{(1)}\| = k(4 \cdot 4 + 6) - 1 = 22k - 1 = O(\log N)$ tokens (bit-length $O(k \log k) = O(\log N \cdot \log \log N)$ since $P_{b_i}$ takes $\Theta(\log k)$ bits).
   - $\|\mathrm{Match}_k^{(2)}\| = k(4(5d + 4) + 6) - 1 = k(20d + 22) - 1 = O(k \log k) = O(\log N \cdot \log \log N)$ in **both** token count and bit length (alternating bound names $z, z'$ and fixed $|\Sigma| = 8$).
   - All remaining parts of $\Phi_k^{(v)}$ have constant size $O(1)$, and for $\Phi_k^{(\mathrm{bin})}$ each $\widehat{P}_a$ and child step has constant size $O(1)$, giving $\|\Phi_k^{(\mathrm{bin})}\| = O(\log N \cdot \log \log N)$ in both token count and bit length.
   - *(Comparison with flat DNF:)* Expanding $\mathrm{Match}_k$ into flat DNF yields $2^k \ge N$ conjuncts, each invoking $2k$ copies of $\alpha_i$, for total $\alpha_i$-token count $2^k \cdot 2k(5d + 4) = \Omega(k(d + 1) \cdot 2^k)$ in Variant 2 (e.g., at $k = 8, d = 3, N = 256$: $655$ AST tokens in $\mathrm{Match}_8^{(2)}$ vs. $256$ conjuncts and $77{,}824$ $\alpha_i$-tokens in flat DNF).

3. **Contradictions from a $2^{O(\|\phi\|)} \cdot \|T\|$ model-checking algorithm:**
   Suppose an algorithm decides $(T, r) \models \phi$ in time $2^{C \|\phi\|} \cdot \|T\|$ (or even $2^{O(\|\phi\|)} \cdot \mathrm{poly}(\|T\|)$) for a constant $C > 0$.
   - **From Variant 1 (symbol-count $\|\phi\|$):** On $(T_\varphi^{(1)}, \Phi_k^{(1)}, r)$, the running time is
     $$2^{O(\log N)} \cdot O((M + N) \log N) = N^{O(1)} \cdot (M + N) = \mathrm{poly}(n),$$
     implying $\mathrm{P} = \mathrm{NP}$.
   - **From Variant 2 / Binary (fixed $|\Sigma| = 8$ or $|\Sigma| = 2$, symbol-count *and* bit-length $\|\phi\|$):** On $(T_\varphi^{(2)}, \Phi_k^{(2)}, r)$ (or $(T_\varphi^{(\mathrm{bin})}, \Phi_k^{(\mathrm{bin})}, r)$), the running time is
     $$2^{O(\log N \cdot \log \log N)} \cdot O((M + N) \log N) = n^{O(\log \log n)},$$
     implying $\mathrm{NP} \subseteq \mathrm{DTIME}(n^{O(\log \log n)})$. In particular, this violates $\mathrm{NP} \not\subseteq \mathrm{QP}$ (since $n^{O(\log \log n)} \subseteq 2^{\mathrm{polylog}(n)}$). Moreover, deduplicating repeated clauses in any 3-SAT instance yields $M \le (2N)^3 = 8N^3$ (so $n = O(N^3 \log N)$) in polynomial time without needing the Sparsification Lemma, and the resulting running time $2^{O(\log N \cdot \log \log N)} \cdot O(N^3 \log N) = 2^{o(N)}$ refutes the Exponential Time Hypothesis (ETH). $\square$

---

## 6. Verification Note

The pure-integer script `verify.py` (using only `ast` and `sys`, zero floating-point operations, zero division/modulo/exponentiation, and an embedded AST self-audit) checks:
1. Exact literal AST-level evaluation of $\Phi_k^{(1)}$ and $\Phi_k^{(2)}$ against brute-force 3-SAT on $18$ diverse SAT/UNSAT instances covering $N \in \{2, 3, 4, 5\}$ ($k \in \{1, 2, 3\}$, $d \in \{0, 1, 2\}$), including single-literal-flip pairs and non-power-of-$2$ values of $N$.
2. Full-subset check confirming that ranging $X$ over all subsets of $\mathrm{Desc}(r)$ agrees with ranging $X$ over variable nodes on an $N = 2, M = 1$ instance.
3. Exact out-degree bounds (`≤ 4` in Variant 2, `≤ k + 2` in Variant 1) across all $18$ instances, and exact binary alphabet (`|Σ| = 2`) encoding verification (`isNode`, $\widehat{P}_a$, original child step, and full $\Phi_k^{(\mathrm{bin})}$ evaluation vs. brute-force 3-SAT) on $4$ SAT/UNSAT cases for $N \in \{2, 3, 4\}$.
4. Exact token counts of $\mathrm{Match}_k^{(1)}$, $\mathrm{Match}_k^{(2)}$, and NNF-DNF expansion for $k = 1, \dots, 8$ ($N = 2, \dots, 256$), plus the $16$-assignment De Morgan identity $A \wedge B \equiv \neg(\neg A \vee \neg B)$ on $(a \vee b) \wedge (c \vee d)$.

*Disclaimer:* This is an internally audited mathematical proof with finite computational checks (`verify.py`); it is not externally peer-reviewed and not formalized in Lean 4.
