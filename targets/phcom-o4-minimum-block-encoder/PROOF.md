# Deterministic $\Sigma_2^p$-Completeness of `MINIMUM BLOCK ENCODER` (`phcom [*O4]`)

## Problem Statement (Verbatim from `phcom.pdf`, p. 29)

> **Primary source:** Marcus Schaefer and Christopher Umans, *Completeness in the Polynomial-Time Hierarchy: A Compendium* (*ACM SIGACT News* 33(3), 2002; updated Oct 5, 2008, `phcom.pdf`), Section 4, Open Problem `[*O4]` **MINIMUM BLOCK ENCODER** (p. 29); originally Larry J. Stockmeyer and Dharmendra S. Modha, *"Links between complexity theory and constrained block coding"*, *IEEE Trans. Inform. Theory* 48(1):59–88, 2002.
>
> **Given:** Directed graph $G$, integers $p$, $q$, and $k$. $G$ is a *DIF*, that is, it is a strongly connected graph whose edges are labeled with $0$ and $1$ such that every vertex has at most one outgoing edge of each label. Define $S(G)$ to be the set of all binary strings that can be obtained by following a directed path in $G$. A DIF $G$ is called *block-feasible*, if there is a set $C \subseteq \{0, 1\}^q$ of size at least $2^p$ whose closure is contained in $S(G)$; that is, there are $2^p$ codewords fulfilling the constraints described by $G$. A circuit $D$ computing an injective function $\{0, 1\}^p \to C$ is called an *encoder*, a circuit $E$ computing an injective function $C \to \{0, 1\}^p$ is called an *decoder*. The *size* of a circuit is the number of gates in the circuit.
>
> **Promise:** $G$ is block-feasible.
>
> **Question:** Is there an encoder $E$ of size at most $k$?
>
> **Comments:** Lies in $\Sigma_2^p$, and is **NP**-hard. The similar `MINIMUM BLOCK DECODER` problem is $\Sigma_3^p$-complete. Finding an encoder and a decoder of total size at most $k$ also lies in $\Sigma_2^p$, with complexity open. Putting separate bounds on the size of decoder and encoder leads to `MINIMUM BLOCK ENCODER AND DECODER` which is $\Sigma_2^p$-complete under randomized reducibility.

*(Notation note: as noted in `TARGET.md`, in the `phcom.pdf` transcription the letters $D$ and $E$ are swapped between the prose definition and the `Question`; throughout we denote the encoder $\{0,1\}^p \to C$ by $E$ and the decoder $C \to \{0,1\}^p$ by $D$, where $C \subseteq \{0,1\}^q$ satisfies $C^+ \subseteq S(G)$.)*

---

## Main Results

**Theorem 1 (`MINIMUM BLOCK ENCODER` is $\Sigma_2^p$-complete).**
*Under the block-feasibility promise, `MINIMUM BLOCK ENCODER` (`phcom [*O4]`) is $\Sigma_2^p$-complete under deterministic polynomial-time many-one reductions ($\le_m^p$).*

**Corollary 1 (Total-Size and Separate-Bound Variants).**
*The exact same deterministic $\le_m^p$ reduction also proves:*
1. *`MINIMUM TOTAL-SIZE BLOCK ENCODER AND DECODER` (asking whether there exist an encoder $E$ and decoder $D$ with $\mathrm{size}(E) + \mathrm{size}(D) \le k$, listed as open in `phcom [*O4]`) is $\Sigma_2^p$-complete under deterministic $\le_m^p$ (under either the exact-inverse requirement $D(E(x)) = x$ or independent injectivity of $E$ and $D$).*
2. *`MINIMUM BLOCK ENCODER AND DECODER` with separate bounds $(k_E, k_D)$ (`phcom [*M1]`, previously $\Sigma_2^p$-complete only under randomized reductions) is $\Sigma_2^p$-complete under deterministic $\le_m^p$ (taking $k_E = k$ and $k_D = 0$).*

**Circuit-Model Robustness.**
*Theorem 1 and Corollary 1 hold simultaneously for every standard unbounded-fanout Boolean circuit convention: any complete gate basis (e.g. $\{\land, \lor, \neg\}$, full binary basis $B_2$, $\{\mathrm{NAND}\}$, $\{\mathrm{NOR}\}$, or arbitrary unbounded-fanin single-output Boolean gates), regardless of whether constants $\{0, 1\}$, input negations $\{\neg x_i\}$, or gate output negations are free or counted as gates. (If input nodes are also counted in circuit size, shifting the threshold to $k' = k + p$ preserves the identical separation.) Because the reduction outputs $p, q, k = O(|I|)$, $\Sigma_2^p$-hardness holds for both unary and binary encodings of $p, q, k$ (with $\Sigma_2^p$-membership holding under the standard unary/polynomial-size encoding of $p, q, k$).*

---

## 1. Exact Invariant-Set Characterization and $\Sigma_2^p$ Membership

For a DIF $G = (V, E)$, let $\delta : V \times \{0, 1\} \rightharpoonup V$ be its deterministic transition partial function, extended to $\delta(u, w)$ for $w \in \{0, 1\}^*$ by sequential transitions. For $C \subseteq \{0, 1\}^q$, let $C^+ = \bigcup_{r \ge 1} C^r$ denote its closure under finite nonempty concatenation.

**Lemma 1 (Invariant-Set Characterization & $\Sigma_2^p$ Membership).**
1. *For any finite DIF $G = (V, E)$ and any nonempty $C \subseteq \{0, 1\}^q$:*
   $$C^+ \subseteq S(G) \iff \exists\,\emptyset \neq U \subseteq V \text{ such that } \forall u \in U,\;\forall w \in C,\;\delta(u, w) \text{ is defined and } \delta(u, w) \in U.$$
2. *Both `MINIMUM BLOCK ENCODER` and `MINIMUM TOTAL-SIZE BLOCK ENCODER AND DECODER` lie in $\Sigma_2^p$.*

*Proof.*
For Part 1, ($\Leftarrow$) follows immediately by induction on concatenation length starting from any $u_0 \in U$. For ($\Rightarrow$), define $U_0 := \{u \in V : \forall y \in C^*,\; \delta(u, y) \text{ is defined}\}$. If $U_0 \neq \emptyset$, then for every $u \in U_0$ and $w \in C$, $\delta(u, w)$ is defined and satisfies $\delta(\delta(u, w), y) = \delta(u, wy)$ defined for all $y \in C^*$, so $\delta(u, w) \in U_0$. Suppose for contradiction that $U_0 = \emptyset$. Enumerate $V = \{v_1, \dots, v_s\}$. Construct words $Y_0, Y_1, \dots, Y_s \in C^*$ inductively: set $Y_0 := \varepsilon$; given $Y_{i-1} \in C^*$, if $\delta(v_i, Y_{i-1})$ is undefined set $Y_i := Y_{i-1}$, and if $v'_i := \delta(v_i, Y_{i-1})$ is defined, pick $y_i \in C^+$ with $\delta(v'_i, y_i)$ undefined (which exists since $v'_i \notin U_0$) and set $Y_i := Y_{i-1} \cdot y_i$. By induction, $\delta(v_j, Y_i)$ is undefined for all $1 \le j \le i$. Taking any $w \in C$, the nonempty word $Y := Y_s \cdot w \in C^+$ has $\delta(v, Y)$ undefined for all $v \in V$, contradicting $C^+ \subseteq S(G)$.

For Part 2, by Part 1 a tuple $(G, p, q, k)$ is a YES instance of `MINIMUM BLOCK ENCODER` iff
$$\exists E \text{ (circuit, } \mathrm{size}(E) \le k\text{)}\;\exists \emptyset \neq U \subseteq V\;\forall x, x' \in \{0, 1\}^p\;\forall u \in U:\;\bigl(x \neq x' \implies E(x) \neq E(x')\bigr) \land \bigl(\delta(u, E(x)) \in U\bigr),$$
and similarly for total-size encoder+decoder (existentially guessing $(E, D, U)$ with $\mathrm{size}(E) + \mathrm{size}(D) \le k$ and universally checking $D(E(x)) = x$ or $x \neq x' \implies D(E(x)) \neq D(E(x'))$, together with $\delta(u, E(x)) \in U$). With $p, q, k$ polynomial in the input length, all witnesses have polynomial size and the inner predicate is decidable in polynomial time, placing both problems in $\Sigma_2^p$. $\square$

---

## 2. Deterministic Polynomial-Time Reduction from $\Sigma_2\text{-3DNF}$

Recall that **$\Sigma_2\text{-3DNF}$** — deciding, given a 3-DNF formula $\psi(a, b) = \bigvee_{r=1}^L T_r(a, b)$ over $a = (a_1, \dots, a_n)$ and $b = (b_1, \dots, b_m)$, whether
$$\exists a \in \{0, 1\}^n\;\forall b \in \{0, 1\}^m\;\psi(a, b) = 1$$
— is $\Sigma_2^p$-complete (being the negation of the canonical $\Pi_2^p$-complete problem $\forall\exists\text{-3SAT}$ via De Morgan's law).

Given an instance $(\psi, n, m)$ of $\Sigma_2\text{-3DNF}$:
- If $L = 0$ ($\psi \equiv \bot$), output a fixed NO instance (e.g. a trivial always-block-feasible instance with $n = 1, m = 5, L = 1, T_1 = a_1 \land \neg a_1 \land a_1$, which is identically false). If $n = 0$, add one unused dummy variable $a_1$ so $n \ge 1$.
- Pad $b$ with dummy universal variables if $m < 5$, setting $p := \max(m, 5) \ge 5$ (dummy variables do not appear in $\psi$, so the truth value of $\exists a\,\forall b\,\psi(a, b)$ is unchanged). Ensure each term $T_r$ has exactly $3$ literals by repeating a literal if needed.
- Set
  $$t := p + 3, \qquad k := p + 2.$$
  Since $p \ge 5$, $\binom{p}{2} = \frac{p(p-1)}{2} \ge 10 > 8 = p + 3$, and in general $\binom{p}{2} \ge p + 3$ for all $p \ge 5$. Fix $t$ distinct unordered pairs $\{i_1, j_1\}, \dots, \{i_t, j_t\} \subseteq \{1, \dots, p\}$ ($1 \le i_r < j_r \le p$), e.g. the first $t$ pairs in lexicographic order.
- Set the payload length and codeword length:
  $$R := \max(n + p + 3L,\; p + t), \qquad q := 2R + 7.$$

### 2.1 Codeword Format and Bit Positions

We index bit positions of a length-$q$ codeword $w = (w_0, w_1, \dots, w_{q-1}) \in \{0, 1\}^q$ from $0$ to $q - 1$. For any payload vector $z = (z_1, \dots, z_R) \in \{0, 1\}^R$, define the two `0`-interleaved encodings with $6$-bit synchronizing headers:
$$\mathrm{enc}_\psi(z) := \mathtt{011000}\; (\mathtt{0}, z_1)\;(\mathtt{0}, z_2)\cdots(\mathtt{0}, z_R)\;\mathtt{0},$$
$$\mathrm{enc}_{\mathrm{hard}}(z) := \mathtt{011010}\; (\mathtt{0}, z_1)\;(\mathtt{0}, z_2)\cdots(\mathtt{0}, z_R)\;\mathtt{0}.$$
In both encodings:
- positions $0, 1, 2, 3, 4, 5$ are the synchronizing mode header (`011000` for $G_\psi$, `011010` for $G_{\mathrm{hard}}$);
- for each $j \in \{1, \dots, R\}$, position $2j + 4$ (even, in $\{6, 8, \dots, 2R + 4\}$) is the separator `0` and position $P_j := 2j + 5$ (odd, in $\{7, 9, \dots, 2R + 5\}$) carries payload bit $z_j$;
- position $q - 1 = 2R + 6$ (even) is the trailer `0`.

Observe that in both $\mathrm{enc}_\psi(z)$ and $\mathrm{enc}_{\mathrm{hard}}(z)$, the substring **`11` occurs uniquely at positions $(1, 2)$**, the substring **`111` never occurs anywhere** (even across word boundaries, since trailer `0` meets position-$0$ `0`), and position $q - 1$ is always `0`.

### 2.2 Construction of the Strongly Connected DIF $G$

We build $G$ as the union of two strongly connected layered rings $G_\psi$ and $G_{\mathrm{hard}}$, linked by two length-$q$ bridges labeled $\mathtt{1}^q$. Every vertex of $G$ has a well-defined **layer depth** $\mathrm{depth}(v) \in \{0, 1, \dots, q - 1\}$, and every directed arc advances depth by $+1 \pmod q$.

Each layered DFA **segment** starts at a root vertex (depth $0$), reads a length-$q$ word through internal states of depths $1, \dots, q - 1$ (kept disjoint across distinct segments and distinct roots), and ends at its destination root(s) at depth $0$. Immediately after building each segment, we trim it to the subset of internal states that are both reachable from its start root and can reach a destination root.

#### Component 1: The $\Sigma_2\text{-3DNF}$ Ring $G_\psi$
In $G_\psi$, a payload $z = (z_1, \dots, z_R)$ is interpreted as
$$z = \bigl(\underbrace{a_1, \dots, a_n}_{z_1 \dots z_n},\;\; \underbrace{b_1, \dots, b_p}_{z_{n+1} \dots z_{n+p}},\;\; \underbrace{t_{1,1}, t_{1,2}, t_{1,3}, \dots, t_{L,1}, t_{L,2}, t_{L,3}}_{z_{n+p+1} \dots z_{n+p+3L}},\;\; \underbrace{\mathrm{pad}}_{z_{n+p+3L+1} \dots z_R}\bigr).$$
$G_\psi$ consists of $S := n + 3L + 2$ sequential ring stages (ring indices $0, 1, \dots, S - 1$ modulo $S$), every segment enforcing the `011000` header, `0` separators, and `0` trailer:
- **Stage $0$ (root $u_0 \to u_1$, 3-DNF & padding checker):** Reads $z_1, \dots, z_{n+p}$ freely; reads the $L$ three-bit blocks $(t_{r,1}, t_{r,2}, t_{r,3})$ maintaining $(\mathrm{sat}, \mathrm{cnt}) \in \{0, 1\} \times \{0, 1, 2\}$ (at most $6$ states per layer) to check whether at least one block equals `111`; verifies all padding bits $z_{n+p+3L+1 \dots R}$ equal `0`; and transitions on trailer `0` to $u_1$ iff $\mathrm{sat} = 1$.
- **Stages $s = 1, \dots, 3L$ (roots $u_s \to u_{s+1}$, with $u_{3L+1} := v_0$, literal consistency checkers):** Stage $s$ corresponds to the $s$-th literal slot $(r, c)$ at payload index $\alpha_s := n + p + s$, whose literal in $T_r$ refers to variable index $\beta_s \in \{1, \dots, n + m\} \subseteq \{1, \dots, n + p\}$ with sign $\sigma_s \in \{0, 1\}$ ($1$ positive, $0$ negated). Since $\beta_s < \alpha_s$, this segment remembers the single bit $z_{\beta_s} \in \{0, 1\}$ from payload index $\beta_s$ to $\alpha_s$ (at most $2$ states per layer), enforces $z_{\alpha_s} = z_{\beta_s}$ (if $\sigma_s = 1$) or $z_{\alpha_s} = 1 - z_{\beta_s}$ (if $\sigma_s = 0$), reads all other payload bits freely, and transitions on trailer `0` to $u_{s+1}$.
- **Stage $3L + 1$ (root $v_0 \to \{v_{1,0}, v_{1,1}\}$, $a_1$-router):** Reads payload bit $z_1$ at position $P_1 = 7$, remembers $z_1 \in \{0, 1\}$ for the remainder of the codeword (at most $2$ states per layer), reads all other payload bits freely, and transitions on trailer `0` to root $v_{1, z_1}$.
- **Stages $3L + 1 + i$ for $i = 1, \dots, n - 1$ (two roots $v_{i, 0}, v_{i, 1} \to \{v_{i+1, 0}, v_{i+1, 1}\}$, $a_i$-checker & $a_{i+1}$-router):** For each $c \in \{0, 1\}$, the segment starting at $v_{i, c}$ reads $z_1, \dots, z_{i-1}$ freely, enforces $z_i = c$ at position $P_i = 2i + 5$, then reads and remembers $z_{i+1} \in \{0, 1\}$ from position $P_{i+1} = 2i + 7$ to the end of the codeword (at most $2$ states per layer), reads all remaining payload bits freely, and transitions on trailer `0` to $v_{i+1, z_{i+1}}$.
- **Stage $3L + 1 + n = S - 1$ (two roots $v_{n, 0}, v_{n, 1} \to u_0$, $a_n$-checker):** For each $c \in \{0, 1\}$, the segment starting at $v_{n, c}$ enforces $z_n = c$ at position $P_n = 2n + 5$, reads all other payload bits freely, and transitions on trailer `0` to $u_0$.

#### Component 2: The Always-Feasible Hard-Codebook Ring $G_{\mathrm{hard}}$
$G_{\mathrm{hard}}$ consists of $t = p + 3$ sequential ring stages with roots $w_0, w_1, \dots, w_{t-1}$ (stage $r \in \{1, \dots, t\}$ going from $w_{r-1}$ to $w_{r \bmod t}$), every segment enforcing the `011010` header, `0` separators, and `0` trailer:
- **Stage $r$ (root $w_{r-1} \to w_{r \bmod t}$, $r$-th AND checker):** Remembers the two payload bits $(z_{i_r}, z_{j_r}) \in \{0, 1\}^2$ (at most $4$ states per layer), enforces $z_{p + r} = z_{i_r} \land z_{j_r}$ at payload index $p + r$, enforces $z_\ell = 0$ for all padding indices $\ell > p + t$, allows all other payload bits freely, and transitions on trailer `0` to $w_{r \bmod t}$.

#### Connecting Bridges
Every root of $G_\psi$ and $G_{\mathrm{hard}}$ uses only outgoing label `0` for its ring segment, leaving outgoing label `1` unused. Add two disjoint directed paths of length $q$, every edge labeled `1`:
- **Bridge 1:** $v_{1, 0} \xrightarrow{\mathtt{1}^q} w_0$ ($q - 1$ internal vertices of depths $1, \dots, q - 1$).
- **Bridge 2:** $w_0 \xrightarrow{\mathtt{1}^q} v_{1, 0}$ ($q - 1$ internal vertices of depths $1, \dots, q - 1$).

Output the instance $(G, p, q, k)$.

---

## 3. Correctness Proofs

**Lemma 2 (DIF Validity, Polynomial Size, and Unconditional Promise).**
1. *$G$ is a strongly connected deterministic graph (a valid DIF) with $|V(G)| = O((n + p + L)^2)$, constructible in deterministic polynomial time.*
2. *Define the canonical hard codebook*
   $$C_{\mathrm{hard}} := \Bigl\{\mathrm{enc}_{\mathrm{hard}}\bigl(y_1, \dots, y_p,\; y_{i_1} \land y_{j_1}, \dots, y_{i_t} \land y_{j_t},\; 0^{R - p - t}\bigr) : y \in \{0, 1\}^p\Bigr\}.$$
   *Then $|C_{\mathrm{hard}}| = 2^p$ and $C_{\mathrm{hard}}^+ \subseteq S(G_{\mathrm{hard}}) \subseteq S(G)$. Hence $G$ unconditionally satisfies the block-feasibility promise.*

*Proof.*
For Part 1: Every segment is deterministic by construction, and the only vertices with outgoing transitions from two components are $v_{1,0}$ (`0` into $G_\psi$, `1` into Bridge 1) and $w_0$ (`0` into $G_{\mathrm{hard}}$, `1` into Bridge 2), so every vertex has at most one outgoing `0`-edge and one outgoing `1`-edge. Each segment has $O(q)$ states, giving $|V(G)| \le (6 + 6L + 2 + 4n + 4t)q + 2(q-1) = O((n + p + L)^2)$. For strong connectivity: in $G_\psi$, Stage $0$ accepts all-`1`s in the first 3-bit block ($L \ge 1$) with `0`-padding, so $u_0$ reaches $u_1$; each literal stage $u_s$ is nonempty so $u_1 \to \cdots \to u_{3L} \to v_0$; $v_0$ reaches both $v_{1,0}$ and $v_{1,1}$ (via $z_1 = 0, 1$); each $v_{i, c}$ ($i < n$) reaches both $v_{i+1, 0}$ and $v_{i+1, 1}$ (via $z_i = c, z_{i+1} = 0, 1$); and each $v_{n, c}$ reaches $u_0$ (via $z_n = c$). In $G_{\mathrm{hard}}$, every $w_{r-1}$ reaches $w_{r \bmod t}$ (via $\mathrm{enc}_{\mathrm{hard}}(0^R)$). Because every internal state was trimmed to be reachable from its start root and to reach a destination root, $G_\psi$ and $G_{\mathrm{hard}}$ are each strongly connected, and Bridges 1 and 2 connect $v_{1, 0} \leftrightarrow w_0$, making all of $G$ strongly connected.

For Part 2: Clearly $|C_{\mathrm{hard}}| = 2^p$, and every $w \in C_{\mathrm{hard}}$ maps $w_{r-1} \mapsto w_{r \bmod t}$ for all $r \in \{1, \dots, t\}$. Thus $U = \{w_0, \dots, w_{t-1}\}$ is $C_{\mathrm{hard}}$-invariant, so $C_{\mathrm{hard}}^+ \subseteq S(G)$ by Lemma 1. $\square$

---

**Lemma 3 (Depth-Slice & Zero-Leakage Bridge Separation).**
*Let $C \subseteq \{0, 1\}^q$ be any codebook with $|C| \ge 2$ and $C^+ \subseteq S(G)$. Then there exist a depth $d \in \{0, 1, \dots, q - 1\}$ and a nonempty $C$-invariant set $U_d \subseteq V(G)$ of vertices all at depth $d$ such that **either** $U_d \subseteq V(G_\psi)$ (with no codeword of $C$ traversing either bridge from $U_d$) **or** $U_d \subseteq V(G_{\mathrm{hard}})$ (with no codeword of $C$ traversing either bridge from $U_d$).*

*Proof.*
By Lemma 1, there exists a nonempty $C$-invariant set $U \subseteq V(G)$. Pick any $u^{(0)} \in U$, let $d := \mathrm{depth}(u^{(0)}) \in \{0, \dots, q - 1\}$, and set $U_d := \{u \in U : \mathrm{depth}(u) = d\}$. Because every arc of $G$ advances depth by $+1 \pmod q$, every length-$q$ word $w \in C$ preserves depth, so $U_d$ is nonempty and $C$-invariant.

1. **Forbidden `1`-runs in $G_\psi \cup G_{\mathrm{hard}}$:**
   - At depth $q - 1$ (even), every vertex of $G_\psi \cup G_{\mathrm{hard}}$ has only trailer `0`-edges (no outgoing `1`-edge).
   - At depth $q - 2$, every outgoing arc enters depth $q - 1$ inside $G_\psi \cup G_{\mathrm{hard}}$, which has only `0`-edges, so no path labeled `11` starts at depth $q - 2$.
   - At any depth $d' \in \{1, \dots, q - 3\}$, the first three steps stay strictly at depths $d', d'+1, d'+2 \in \{1, \dots, q - 1\}$ inside $G_\psi \cup G_{\mathrm{hard}}$ (since bridges originate only at depth $0$). Within depths $1, \dots, q - 1$ of $G_\psi \cup G_{\mathrm{hard}}$, depths $3, 5$ and all even depths $\ge 6$ have only `0`-edges, so the substring `11` occurs **uniquely** at depths $1 \to 2 \to 3$, and **`111` never occurs**.

2. **$U_d$ contains no internal bridge vertex.**
   Suppose $u \in U_d$ lies at depth $d \in \{1, \dots, q - 1\}$ on Bridge 1 or Bridge 2. For any $w \in C$, the first $q - d$ bits of $w$ must be $\mathtt{1}^{q - d}$ (the unique outgoing path from $u$ to depth $0$), and $u' := \delta(u, w) \in U_d$ has depth $d$. If $u' \in V(G_\psi) \cup V(G_{\mathrm{hard}})$, then reading $w$ from $u'$ requires: an outgoing `1`-edge at depth $q - 1$ (if $d = q - 1$), a path labeled `11` at depth $q - 2$ (if $d = q - 2$), or a path labeled `111` at depth $d \in \{1, \dots, q - 3\}$ (if $q - d \ge 3$) — all impossible by (1). Hence $u'$ must also lie at depth $d$ on a bridge, which forces the last $d$ bits of $w$ (from $w_0$ or $v_{1, 0}$ to depth $d$ on a bridge) to be $\mathtt{1}^d$. Thus $w = \mathtt{1}^q$ for every $w \in C$, contradicting $|C| \ge 2$.

3. **No codeword $w \in C$ transitions any $u \in U_d$ onto a bridge.**
   If $d \ge 1$ and reading $w \in C$ from $u \in U_d$ entered a bridge at depth $0$, then $\delta(u, w) \in U_d$ would be an internal bridge vertex at depth $d$, contradicting (2). If $d = 0$ and reading $w \in C$ from $u \in U_0$ entered a bridge, then $\{u, \delta(u, w)\} = \{v_{1, 0}, w_0\} \subseteq U_0$. Every word $w' \in C$ must then be defined from both $v_{1, 0}$ (requiring prefix `011000` or `1^q`) and $w_0$ (requiring prefix `011010` or `1^q`), forcing $w' = \mathtt{1}^q$, contradicting $|C| \ge 2$.

4. **$U_d$ cannot intersect both $V(G_\psi)$ and $V(G_{\mathrm{hard}})$.**
   For any $w \in C$, define its rotation $\mathrm{rot}_d(w) := w_{q-d} \cdots w_{q-1} w_0 \cdots w_{q-d-1}$ (with $\mathrm{rot}_0(w) = w$). By (3), from any $x \in U_d \cap V(G_\psi)$, reading $w^2$ passes through a root of $G_\psi$ at step $q - d$ and reads $\mathrm{rot}_d(w)$ starting at depth $0$ inside $G_\psi$, forcing $\mathrm{rot}_d(w)$ to begin with `011000`. Symmetrically, any $y \in U_d \cap V(G_{\mathrm{hard}})$ forces $\mathrm{rot}_d(w)$ to begin with `011010`, a contradiction.

Thus either $U_d \subseteq V(G_\psi)$ or $U_d \subseteq V(G_{\mathrm{hard}})$, with no bridge transitions. $\square$

---

**Lemma 4 (Exact Codebook Characterization of $G_\psi$ and $G_{\mathrm{hard}}$).**
*Let $C \subseteq \{0, 1\}^q$ have $|C| = 2^p$ and a nonempty $C$-invariant depth-$d$ set $U_d$ ($d \in \{0, \dots, q - 1\}$) using no bridge edges.*
1. *If $U_d \subseteq V(G_\psi)$, then $\exists a^* \in \{0, 1\}^n\;\forall b \in \{0, 1\}^m\;\psi(a^*, b) = 1$.*
2. *If $U_d \subseteq V(G_{\mathrm{hard}})$, then $\mathrm{rot}_d(C) = C_{\mathrm{hard}}$.*

*Proof.*
For any $w \in C$, write $w = w_{\mathrm{suf}} \cdot w_{\mathrm{pref}}$ with $|w_{\mathrm{suf}}| = q - d$ and $|w_{\mathrm{pref}}| = d$, so $\mathrm{rot}_d(w) = w_{\mathrm{pref}} \cdot w_{\mathrm{suf}}$.

**Part 1 ($U_d \subseteq V(G_\psi)$):**
Fix one word $w_0 \in C$ and one state $u^{(0)} \in U_d$, and define $u^{(r+1)} := \delta(u^{(r)}, w_0) \in U_d$ for $r = 0, 1, \dots, S$. Every length-$q$ word advances the ring index by $+1 \pmod S$ while preserving depth $d$, so $\{u^{(0)}, \dots, u^{(S-1)}\} \subseteq U_d$ visits every ring stage $0, 1, \dots, S - 1$ at depth $d$.
- For each $i \in \{1, \dots, n\}$, let $u_{\mathrm{seg}(i)} \in U_d$ be the state among $\{u^{(0)}, \dots, u^{(S-1)}\}$ in Stage $3L + 1 + i$, and let $u_{\mathrm{prev}(i)} \in U_d$ be its predecessor in Stage $3L + i$ (note $\delta(u_{\mathrm{prev}(i)}, w_0) = u_{\mathrm{seg}(i)}$). Let $c_i \in \{0, 1\}$ be the unique bit such that $u_{\mathrm{seg}(i)}$ lies in the sub-DFA rooted at $v_{i, c_i}$.
- **Claim (Constancy of $a_i$ across all $w \in C$):** For every $w \in C$ and every $i \in \{1, \dots, n\}$, the bit at position $P_i = 2i + 5$ of $\mathrm{rot}_d(w)$ equals $c_i$.
  - *Case $d \le P_i$:* Position $P_i$ lies in the suffix $w_{\mathrm{suf}}$ (positions $d, \dots, q - 1$ of $\mathrm{rot}_d(w)$). Since $u_{\mathrm{seg}(i)} \in U_d$ sits at depth $d \le P_i$ inside $v_{i, c_i}$'s sub-DFA, reading $w_{\mathrm{suf}}$ from $u_{\mathrm{seg}(i)}$ traverses position $P_i$ inside $v_{i, c_i}$'s sub-DFA, which accepts only bit $c_i$.
  - *Case $d > P_i$:* Position $P_i$ lies in the prefix $w_{\mathrm{pref}}$ (positions $0, \dots, d - 1$ of $\mathrm{rot}_d(w)$). In Stage $3L + i$ (either $v_0$ for $i = 1$, or $v_{i-1, c_{i-1}}$ for $i \ge 2$), the segment reads payload bit $z_i$ at depth $P_i \to P_i + 1$ and remembers it through depth $q - 1$ to select its destination root $v_{i, \cdot}$. Since $u_{\mathrm{prev}(i)}$ sits at depth $d \ge P_i + 1$ in Stage $3L + i$, every valid continuation from $u_{\mathrm{prev}(i)}$ arrives at the same destination root $v_{i, c'_i}$. Because $\delta(u_{\mathrm{prev}(i)}, w_0) = u_{\mathrm{seg}(i)}$ lies in $v_{i, c_i}$'s sub-DFA, we have $c'_i = c_i$. Therefore, for every $w \in C$, reading $w_{\mathrm{suf}}$ from $u_{\mathrm{prev}(i)}$ arrives at root $v_{i, c_i}$, and then reading $w_{\mathrm{pref}}$ from $v_{i, c_i}$ traverses position $P_i < d$, which accepts only bit $c_i$.
- **Ring acceptance of every $\mathrm{rot}_d(w)$:** Fix any $w \in C$, and iterate $y^{(0)} := u^{(0)}$, $y^{(r+1)} := \delta(y^{(r)}, w) \in U_d$ for $r = 0, \dots, S$. Between the depth-$0$ root crossed during the $r$-th repetition of $w$ and the depth-$0$ root crossed during the $(r+1)$-th repetition of $w$, the walk reads $w_{\mathrm{pref}} \cdot w_{\mathrm{suf}} = \mathrm{rot}_d(w)$ through an entire stage of $G_\psi$. As $r$ runs from $0$ to $S - 1$, this visits Stages $0, 1, \dots, 3L$. Hence $\mathrm{rot}_d(w)$ has the exact form $\mathrm{enc}_\psi(a^*, b(w), \mathrm{lits}(a^*, b(w)), 0^{R - n - p - 3L})$ (where $a^* := (c_1, \dots, c_n)$ is independent of $w$!) and satisfies $\psi(a^*, b(w)|_{[m]}) = 1$.
- Because $\mathrm{rot}_d$ is bijective, $a^*$ is fixed, and $\mathrm{lits}(a^*, b(w))$ is uniquely determined by $(a^*, b(w))$, the map $w \mapsto b(w) \in \{0, 1\}^p$ is injective on $C$. Since $|C| = 2^p$, $b(w)$ ranges over all of $\{0, 1\}^p$, and hence $b(w)|_{[m]}$ ranges over all of $\{0, 1\}^m$. Thus $\forall b \in \{0, 1\}^m\;\psi(a^*, b) = 1$.

**Part 2 ($U_d \subseteq V(G_{\mathrm{hard}})$):**
For any $w \in C$, iterating $w$ for $t + 1$ steps from any $u^{(0)} \in U_d$ visits all $t$ stages $w_0, \dots, w_{t-1}$ of $G_{\mathrm{hard}}$ starting at depth $0$, proving that $\mathrm{rot}_d(w)$ is accepted by every stage $r \in \{1, \dots, t\}$ and hence $\mathrm{rot}_d(w) \in C_{\mathrm{hard}}$. Since $\mathrm{rot}_d$ is injective and $|C| = 2^p = |C_{\mathrm{hard}}|$, we conclude $\mathrm{rot}_d(C) = C_{\mathrm{hard}}$. $\square$

---

**Lemma 5 (Basis-Independent Circuit Size Separation).**
1. *(Completeness)* *If $\exists a^* \in \{0, 1\}^n\;\forall b \in \{0, 1\}^m\;\psi(a^*, b) = 1$, then there exist an injective encoder $E_\psi : \{0, 1\}^p \to \{0, 1\}^q$ of size at most $k = p + 2$ (and size $0$ if input negations and constants are free; size $\le p$ if constants are free) and a $0$-gate projection decoder $D_\psi : \{0, 1\}^q \to \{0, 1\}^p$ with $D_\psi(E_\psi(x)) = x$ for all $x \in \{0, 1\}^p$ and $E_\psi(\{0, 1\}^p)^+ \subseteq S(G)$.*
2. *(Soundness)* *If $\exists a \in \{0, 1\}^n\;\forall b \in \{0, 1\}^m\;\psi(a, b) = 1$ is FALSE, then every injective circuit $E : \{0, 1\}^p \to \{0, 1\}^q$ with $E(\{0, 1\}^p)^+ \subseteq S(G)$ has $\mathrm{size}(E) \ge t = p + 3 > k$ (over every single-output gate basis, even with free constants, free input negations, and free gate output negations).*

*Proof.*
**Part 1 (Completeness):** Fix $a^* \in \{0, 1\}^n$ such that $\psi(a^*, b) = 1$ for all $b \in \{0, 1\}^m$. Define $E_\psi : \{0, 1\}^p \to \{0, 1\}^q$ by
$$E_\psi(x) := \mathrm{enc}_\psi\bigl(a^*,\; x,\; \mathrm{lits}(a^*, x|_{[m]}),\; 0^{R - n - p - 3L}\bigr).$$
Every output wire of $E_\psi(x)$ is either a constant (`0` or `1`), an input variable $x_j$ ($1 \le j \le p$), or a negated input variable $\neg x_j$ ($1 \le j \le p$).
- Using at most $p$ NOT gates (computing $\neg x_1, \dots, \neg x_p$) and at most $2$ gates to synthesize constants $0, 1$ (e.g. $0 = x_1 \land \neg x_1$, $1 = x_1 \lor \neg x_1$; or over $\{\mathrm{NAND}\}$: $\neg x_j = \mathrm{NAND}(x_j, x_j)$, $1 = \mathrm{NAND}(x_1, \neg x_1)$, $0 = \mathrm{NAND}(1, 1)$; symmetrically over $\{\mathrm{NOR}\}$), fanning out each wire to all required output positions yields $\mathrm{size}(E_\psi) \le p + 2 = k$ in every standard circuit model (and $\mathrm{size}(E_\psi) = 0$ if constants and input negations are free).
- The $0$-gate projection $D_\psi(w) := (w_{P_{n+1}}, \dots, w_{P_{n+p}})$ satisfies $D_\psi(E_\psi(x)) = x$ for all $x \in \{0, 1\}^p$, establishing both injectivity of $E_\psi$ and exact decoding of size $0$.
- For every $x \in \{0, 1\}^p$, $E_\psi(x)$ satisfies $\psi(a^*, x|_{[m]}) = 1$, all literal equalities, and $z_i = a^*_i$ for $1 \le i \le n$, so the root set $U_\psi := \{u_0, u_1, \dots, u_{3L}, v_0, v_{1, a^*_1}, \dots, v_{n, a^*_n}\}$ is $E_\psi(\{0, 1\}^p)$-invariant. Hence $E_\psi(\{0, 1\}^p)^+ \subseteq S(G_\psi) \subseteq S(G)$ by Lemma 1.

**Part 2 (Soundness):** Suppose $\exists a\,\forall b\,\psi(a, b) = 1$ is FALSE, and let $E : \{0, 1\}^p \to \{0, 1\}^q$ be any injective circuit with $C := E(\{0, 1\}^p)$ satisfying $C^+ \subseteq S(G)$. Since $|C| = 2^p \ge 32 \ge 2$, Lemmas 3 and 4 imply that there exists $d \in \{0, \dots, q - 1\}$ with $\mathrm{rot}_d(C) = C_{\mathrm{hard}}$ (since $U_d \subseteq V(G_\psi)$ is ruled out by Lemma 4(1)).

Let $E' := \mathrm{rot}_d \circ E$, obtained from $E$ by cyclically relabeling its $q$ output wires; then $\mathrm{size}(E') = \mathrm{size}(E)$ and $E' : \{0, 1\}^p \to C_{\mathrm{hard}}$ is a bijection. Let $\pi : \{0, 1\}^p \to \{0, 1\}^p$ be the map given by the $p$ output wires of $E'$ at positions $P_1, \dots, P_p$, and for each $r \in \{1, \dots, t\}$ let $h_r : \{0, 1\}^p \to \{0, 1\}$ be the Boolean function computed at output position $P_{p + r}$ of $E'$. Since $E'(x) \in C_{\mathrm{hard}}$ for all $x \in \{0, 1\}^p$:
- Every bit of $E'(x)$ is uniquely determined by $\pi(x)$, so injectivity of $E'$ forces $\pi$ to be a bijection on $\{0, 1\}^p$.
- For every $r \in \{1, \dots, t\}$ and every $x \in \{0, 1\}^p$, $h_r(x) = \pi(x)_{i_r} \land \pi(x)_{j_r}$.

Because $\pi$ is a bijection and $i_r \neq j_r$:
1. **Non-triviality:** For every $r \in \{1, \dots, t\}$, the Hamming weight of $h_r$ is
   $$|h_r^{-1}(1)| = |\{y \in \{0, 1\}^p : y_{i_r} = y_{j_r} = 1\}| = 2^{p - 2}.$$
   Since constants have Hamming weight $0$ or $2^p$ and input literals $x_i, \neg x_i$ have Hamming weight $2^{p - 1}$, and $2^{p - 2} \notin \{0, 2^{p - 1}, 2^p\}$, no $h_r$ can be a constant or an input literal. Thus each $h_r$ must be computed by a non-input gate $g_r$ of $E'$.
2. **Pairwise distinctness (even up to negation):** For any $1 \le r < r' \le t$, the unordered pairs $\{i_r, j_r\}$ and $\{i_{r'}, j_{r'}\}$ are distinct. Define $y^* \in \{0, 1\}^p$ with $y^*_{i_r} = y^*_{j_r} = 1$ and $y^*_\ell = 0$ for all $\ell \notin \{i_r, j_r\}$. Then $y^*_{i_r} \land y^*_{j_r} = 1$ while $y^*_{i_{r'}} \land y^*_{j_{r'}} = 0$, so at $x^* := \pi^{-1}(y^*)$ we have $h_r(x^*) = 1 \neq 0 = h_{r'}(x^*)$, giving $h_r \neq h_{r'}$. Moreover, $|\neg h_{r'}^{-1}(1)| = 3 \cdot 2^{p - 2} \neq 2^{p - 2} = |h_r^{-1}(1)|$, so $h_r \neq \neg h_{r'}$ as well.

Therefore $g_1, \dots, g_t$ are $t$ pairwise-distinct non-input gates of $E'$, yielding
$$\mathrm{size}(E) = \mathrm{size}(E') \ge t = p + 3 > k. \quad \square$$

---

## 4. Proof of Theorem 1 and Corollary 1

*Proof.*
Membership in $\Sigma_2^p$ holds by Lemma 1. Given any instance $(\psi, n, m)$ of the $\Sigma_2^p$-complete problem $\Sigma_2\text{-3DNF}$, the deterministic polynomial-time construction of Section 2 produces $(G, p, q, k)$ satisfying the DIF and block-feasibility promise unconditionally (Lemma 2). By Lemma 5, $\exists a\,\forall b\,\psi(a, b) = 1$ holds iff $(G, p, q, k)$ admits an injective encoder $E$ of size $\le k$, proving Theorem 1.

For Corollary 1: on YES instances, $(E_\psi, D_\psi)$ achieves $\mathrm{size}(E_\psi) + \mathrm{size}(D_\psi) \le k + 0 = k$ with $D_\psi(E_\psi(x)) = x$ and $\mathrm{size}(D_\psi) = 0$; on NO instances, every valid pair $(E, D)$ satisfies $\mathrm{size}(E) + \mathrm{size}(D) \ge \mathrm{size}(E) \ge p + 3 > k$. This simultaneously proves deterministic $\le_m^p$ $\Sigma_2^p$-completeness for both `MINIMUM TOTAL-SIZE BLOCK ENCODER AND DECODER` (`phcom [*O4]`) and separate-bound `MINIMUM BLOCK ENCODER AND DECODER` (`phcom [*M1]`, taking $k_E = k, k_D = 0$). $\square$

---

## 5. Verification Summary

The full deterministic reduction, DIF strong-connectivity/determinism checks, unconditional promise verification ($C_{\mathrm{hard}}^+ \subseteq S(G)$), explicit gate-level circuit evaluation of $E_\psi$ and $D_\psi$ on YES instances, exhaustive shift-by-shift bridge-cheat and constant-$a$ soundness checks on NO instances, and exact Hamming-weight / distinctness verification of the circuit lower bound are checked with zero floating-point arithmetic in [`verify.py`](./verify.py).
