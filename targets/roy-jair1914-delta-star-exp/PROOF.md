# $\delta^*(1, 3)$-SAT is $\mathrm{EXPTIME}$-complete

**Target:** Amitabha Roy, *Fault Tolerant Boolean Satisfiability*, *JAIR* 25:503–527 (2006), `doi:10.1613/jair.1914`, `arXiv:1109.6348v1`, Section 5 (*Future Work*, `roy06a.tex:1850–1852`):
> *"At present, we do not also know if $\delta^*(r, s)$-SAT can be decided in polynomial space when $r, s$ are fixed constants."*

**Answer:** **No** (assuming $\mathrm{PSPACE} \neq \mathrm{EXPTIME}$). We prove:
1. **Theorem 1 ($\mathrm{EXPTIME}$ upper bound):** For all fixed constants $r, s \in \mathbb{N}_0$, $\delta^*(r, s)\text{-SAT} \in \mathrm{EXPTIME}$ (improving Roy's $\mathrm{NEXP}$ upper bound).
2. **Theorem 2 ($\mathrm{EXPTIME}$-completeness):** $\delta^*(1, 3)\text{-SAT}$ is $\mathrm{EXPTIME}$-complete under deterministic polynomial-time many-one reductions. Every formula produced by the reduction satisfies all of Roy's global assumptions (`roy06a.tex:470–476`): clausal form (CNF), no unit clauses, no variable appearing more than once in any clause, and every variable occurring both positively and negatively.

*(The cases $(r, s) \in \{(1, 1), (1, 2)\}$ remain open.)*

---

## 1. Preliminaries and Stable-Set Characterization

For a Boolean formula $\phi$ over $N$ variables indexed by $[N] = \{1, \dots, N\}$ and a subset $T \subseteq [N]$, write $X \oplus T \in \{0, 1\}^N$ for the assignment obtained from $X$ by flipping all coordinates in $T$. Roy (`roy06a.tex:496–502, 543–546`) defines $\delta^0(r, s)$-models to be $\mathrm{Models}(\phi)$; for $k \ge 1$, a $\delta^k(r, s)$-model is a $\delta^{k-1}(r, s)$-model $X$ such that for every $B \subseteq [N]$ with $|B| \le r$, there exists $R \subseteq [N] \setminus B$ with $|R| \le s$ such that $X \oplus B \oplus R$ is a $\delta^{k-1}(r, s)$-model; and a $\delta^*(r, s)$-model is an assignment that is a $\delta^k(r, s)$-model for every $k \ge 0$.

Define the monotone operator $\mathcal{F}_{r,s} : 2^{\{0,1\}^N} \to 2^{\{0,1\}^N}$ by
$$\mathcal{F}_{r,s}(S) = \bigl\{\, X \in S : \forall B \subseteq [N],\; |B| \le r,\; \exists R \subseteq [N] \setminus B,\; |R| \le s,\; X \oplus B \oplus R \in S \,\bigr\}.$$
Call a subset $S \subseteq \mathrm{Models}(\phi)$ *$(r, s)$-stable* if $S \subseteq \mathcal{F}_{r,s}(S)$.

**Lemma 1 (Greatest fixed point equivalence).** Set $S_0 = \mathrm{Models}(\phi)$ and $S_{k+1} = \mathcal{F}_{r,s}(S_k)$ for $k \ge 0$.
1. For every $k \ge 0$, $S_k$ is precisely the set of $\delta^k(r, s)$-models of $\phi$.
2. There exists $k^* \le 2^N$ such that $S_{k^* + 1} = S_{k^*}$, and hence $\bigcap_{k \ge 0} S_k = S_{k^*}$ is precisely the set of $\delta^*(r, s)$-models of $\phi$.
3. $\phi \in \delta^*(r, s)\text{-SAT}$ if and only if $\phi$ possesses a nonempty $(r, s)$-stable set $S \subseteq \mathrm{Models}(\phi)$.

*Proof.* (1) Induction on $k$: the base case $k = 0$ is definitional, and the inductive step rewrites the definition of $\delta^{k+1}(r, s)$-model verbatim as $X \in \mathcal{F}_{r,s}(S_k)$.
(2) We have $S_0 \supseteq S_1 \supseteq \cdots$ and $|S_0| \le 2^N$. If $S_{k+1} \subsetneq S_k$ for all $k < 2^N$, then $|S_{2^N}| \le 0$, forcing $S_{2^N + 1} = S_{2^N} = \emptyset$. Thus some $k^* \le 2^N$ satisfies $S_{k^* + 1} = S_{k^*}$, and by induction $S_k = S_{k^*}$ for all $k \ge k^*$.
(3) If $S \subseteq \mathrm{Models}(\phi)$ is $(r, s)$-stable, monotonicity of $\mathcal{F}_{r,s}$ gives by induction $S \subseteq S_k$ for all $k \ge 0$, so $S \subseteq S_{k^*}$. Conversely, $S_{k^*} = \mathcal{F}_{r,s}(S_{k^*})$ is itself $(r, s)$-stable. $\square$

---

## 2. Theorem 1: $\delta^*(r, s)\text{-SAT} \in \mathrm{EXPTIME}$

**Theorem 1.** For any fixed constants $r, s \in \mathbb{N}_0$, $\delta^*(r, s)\text{-SAT} \in \mathrm{EXPTIME}$.

*Proof.* By Lemma 1, compute $S_0 = \mathrm{Models}(\phi)$ as a bit array of length $2^N$ in time $O(2^N |\phi|)$ (where $|\phi|$ is the input encoding length, so $N \le |\phi|$). Repeatedly replace $S_k$ by $S_{k+1} = \mathcal{F}_{r,s}(S_k)$ until $S_{k+1} = S_k$, and accept iff $S_{k^*} \neq \emptyset$. For each $X \in S_k$, there are $\sum_{i=0}^r \binom{N}{i} = O(N^r)$ break sets $B$ and $\sum_{j=0}^s \binom{N}{j} = O(N^s)$ repair sets $R$; checking disjointness and array membership of $X \oplus B \oplus R$ takes $O(N)$ time on a RAM (or $O(2^N)$ on a deterministic Turing machine). Hence each iteration takes $O(2^N N^{r+s+1})$ time on a RAM (or $O(2^{2N} N^{r+s})$ on a deterministic TM). Since there are at most $2^N + 1$ iterations, total deterministic time is $2^{O(|\phi|)} \in \mathrm{EXPTIME}$ (as $r, s$ are constants). Note also that for $B = \emptyset$, choosing $R = \emptyset$ always succeeds for any $X \in S_k$. $\square$

---

## 3. Theorem 2: $\delta^*(1, 3)\text{-SAT}$ is $\mathrm{EXPTIME}$-hard

We reduce from an arbitrary language $\mathcal{L} \in \mathrm{EXPTIME} = \mathrm{APSPACE}$ (Chandra–Kozen–Stockmeyer 1981).

### 3.1. Clocked Alternating Turing Machine and Transition Circuit

Let $M$ be an alternating Turing machine deciding $\mathcal{L}$ in deterministic space $S(n) = n^c$ ($c \ge 1$) on inputs $x$ of length $n$. Without loss of generality, every existential (`EX`) and universal (`FA`) configuration has exactly two successor configurations $\mathrm{next}_0(\gamma), \mathrm{next}_1(\gamma)$ (duplicating a successor if needed), and accepting (`ACC`) and rejecting (`REJ`) states are halting.

The number of distinct unclocked configurations $\gamma$ of $M$ on input $x$ (encoding control state, read-only input-head position in $\{0, \dots, n+1\}$, work-head position in $\{0, \dots, S(n)+1\}$, and work-tape contents over a fixed finite alphabet $\Gamma$) satisfies
$$C_M \le |Q| \cdot (n + 2) \cdot (S(n) + 2) \cdot |\Gamma|^{S(n)} \le 2^{q(n)} - 1$$
for an explicitly computable polynomial $q(n) = c_0 S(n) + c_1 = \mathrm{poly}(n)$ (with $q(n) \ge 1$). Set $T = 2^{q(n)} - 1$.

Encode a *clocked configuration* as a bitstring $c = (\mathrm{type}, t, \gamma) \in \{0, 1\}^m$ with $m = 2 + q(n) + \ell(n) = \mathrm{poly}(n)$, where:
- $\mathrm{type} = (c_1, c_2) \in \{0, 1\}^2$ encodes `EX = 00`, `FA = 01`, `ACC = 10`, `REJ = 11`;
- $t \in \{0, 1\}^{q(n)}$ encodes a binary integer $t(c) \in \{0, \dots, T\}$;
- $\gamma \in \{0, 1\}^{\ell(n)}$ encodes an unclocked configuration of $M$ on $x$.

Say $c$ is *valid* if $\gamma$ encodes a well-formed configuration of $M$ on $x$ whose state type matches $\mathrm{type}$. Let $c_0 = (\mathrm{type}(\gamma_0), 0, \gamma_0)$ be the initial clocked configuration on $x$, and let $c_{\mathrm{rej}} = (11, T, 0^{\ell(n)})$. Define the total transition function $\widehat{g}_d : \{0, 1\}^m \to \{0, 1\}^m$ for $d \in \{0, 1\}$ by:
$$\widehat{g}_d(c) = \begin{cases}
c_0 & \text{if } c \text{ is valid and } \mathrm{type}(c) = 10 \text{ (accepting)}, \\
c_{\mathrm{rej}} & \text{if } c \text{ is invalid, or } \mathrm{type}(c) = 11, \text{ or } t(c) = T, \\
(\mathrm{type}(\mathrm{next}_d(\gamma)),\, t(c) + 1,\, \mathrm{next}_d(\gamma)) & \text{if } c \text{ is valid, } \mathrm{type}(c) \in \{00, 01\},\text{ and } t(c) < T.
\end{cases}$$

Define the set $W \subseteq \{0, 1\}^m$ of *winning* configurations inductively in decreasing order of $t(c) \in \{T, T-1, \dots, 0\}$ (ignoring the reset edge $\mathrm{ACC} \to c_0$):
- All valid `ACC` configurations are in $W$.
- Valid `EX` configs with $t(c) < T$ are in $W$ iff $\widehat{g}_0(c) \in W$ or $\widehat{g}_1(c) \in W$.
- Valid `FA` configs with $t(c) < T$ are in $W$ iff both $\widehat{g}_0(c) \in W$ and $\widehat{g}_1(c) \in W$.
- All `REJ` configs, all invalid configs, and all non-`ACC` configs with $t(c) = T$ are not in $W$.

Since any finite accepting computation tree of $M$ on $x$ can be pruned of any repeated unclocked configuration along a root-to-leaf path (yielding depth at most $C_M - 1 < T$), we have:
$$x \in \mathcal{L} \iff M \text{ accepts } x \iff c_0 \in W.$$

Because $(c, d) \mapsto \widehat{g}_d(c)$ is computable in deterministic polynomial time in $m + n = \mathrm{poly}(n)$ (given $x$), we construct in $\mathrm{poly}(n)$ time a fan-in-2 Boolean circuit (allowing constant $0/1$, unary, and binary gates) with $P$ gates in topological order $g_1, \dots, g_P$ over inputs $(c, d) \in \{0, 1\}^{m+1}$ such that:
- $P \ge \max(2m, 2)$ and $P$ is **even** (pad with dummy constant-$0$ gates at the beginning if needed);
- the last $m$ gates compute the output: $(g_{P-m+1}(c, d), \dots, g_P(c, d)) = \widehat{g}_d(c)$.

Write $G(c, d) = (g_1(c, d), \dots, g_P(c, d)) \in \{0, 1\}^P$ and $\mathrm{out}(B) = (B_{P-m+1}, \dots, B_P) \in \{0, 1\}^m$ for $B \in \{0, 1\}^P$. Set
$$K = 2P + 5.$$
Since $P$ is even and $P \ge \max(2m, 2)$, we have $K \equiv 1 \pmod 4$, $K \ge 9$, and $K - 3m \ge 5$ (for $m = 2$, $P = 4, K = 13$ already gives $K - 3m = 7 \ge 5$).

---

### 3.2. Variable Encoding: $H(2, 1)$ Adversary Pairs and Free XOR Pairs

Our formula $\phi$ uses two kinds of paired raw Boolean variables:

1. **$H(2, 1)$ pairs (adversary-owned):** For each $\alpha \in \{b, p, q\}$, introduce two raw variables $(\alpha_0, \alpha_1)$ constrained by the two clauses
   $$(\alpha_0 \lor \alpha_1) \land (\neg \alpha_0 \lor \neg \alpha_1).$$
   Thus every model satisfies $\alpha_1 = \neg \alpha_0$. Define the logical value $\mathrm{val}(\alpha) := \alpha_0 \in \{0, 1\}$. If a single bit $\alpha_c$ ($c \in \{0, 1\}$) is broken, any disjoint repair must flip its partner $\alpha_{1-c}$ (cost $1$), leaving at most $3 - 1 = 2$ remaining flips, and $\mathrm{val}(\alpha)$ flips to $1 - \mathrm{val}(\alpha)$.
   Encode the 2-bit Gray-code clock $y \in \{0, 1, 2, 3\}$ by $(p, q)$ via
   $$\mathrm{Gray}(0) = (0, 0), \quad \mathrm{Gray}(1) = (0, 1), \quad \mathrm{Gray}(2) = (1, 1), \quad \mathrm{Gray}(3) = (1, 0).$$
   Breaking any single bit among $p_0, p_1, q_0, q_1$ forces flipping its partner (leaving $2$ flips) and changes $y$ by **exactly** $+1$ or $-1 \pmod 4$ (never $0$ or $2 \pmod 4$).

2. **Free XOR pairs (prover-owned):** For every logical variable $z$ in the list
   $$v_1, v_2, v_3,\; w_1, w_2, w_3,\; u_1, \dots, u_K,\; A^{(1)}_{1..m},\; A^{(2)}_{1..m},\; A^{(3)}_{1..m},\; B^{(1)}_{1..P},\; B^{(2)}_{1..P},\; D^{(1)}, D^{(2)},\; L_1, L_2, L_3,$$
   introduce two raw variables $(z_0, z_1)$ with **no** coupling clause between them, and define $\mathrm{val}(z) := z_0 \oplus z_1$.

The total number of raw variables is $N = 6 + 2(K + 3m + 2P + 11) = 8P + 6m + 38 = \mathrm{poly}(n)$. *(Three copies of $A$ ensure that changing any logical bit of $A$ costs at least $3 > 2$, so $A$ stays immutable even under a $b$-flip where the remaining repair budget is $2$.)*

**Lemma 2 (Raw-to-logical flip correspondence).** Let $X \in \mathrm{Models}(\phi)$ and let $i \in [N]$ be any single broken coordinate, giving $X' = X \oplus \{i\}$.
1. *(XOR-pair break.)* If $i$ is $z_c$ for a free XOR pair $(z_0, z_1)$, then flipping the disjoint coordinate $z_{1-c}$ (cost $1 \le 3$) restores $\mathrm{val}(z)$ and all other logical variables identically, yielding a model $Y$ with identical logical projection.
2. *($H(2, 1)$ break.)* If $i$ is $\alpha_c$ for $\alpha \in \{b, p, q\}$, then every repair $R \subseteq [N] \setminus \{i\}$ with $|R| \le 3$ such that $Y = X' \oplus R \in \mathrm{Models}(\phi)$ must contain $\alpha_{1-c}$, so $R' = R \setminus \{\alpha_{1-c}\}$ satisfies $|R'| \le 2$. Moreover:
   - Changing any *other* $\beta \in \{b, p, q\} \setminus \{\alpha\}$ requires flipping both $\beta_0$ and $\beta_1$ (consuming both remaining flips in $R'$), leaving all XOR-pair logical variables unchanged. Since $y$ is uniquely determined by $(v, w, k)$ (Section 3.3), changing $p$ or $q$ without changing $(v, w, k)$ is impossible. Hence $R'$ **cannot** flip any other $\beta \in \{b, p, q\}$.
   - Therefore, after flipping $\alpha_{1-c}$, the remaining budget $|R'| \le 2$ acts exclusively on free XOR pairs, changing at most $2$ logical variables (i.e., $d_H(\mathrm{val}_{\mathrm{xor}}(X), \mathrm{val}_{\mathrm{xor}}(Y)) \le 2$). Conversely, any target logical assignment $\ell$ at Hamming distance $\le 2$ from $\mathrm{val}_{\mathrm{xor}}(X)$ (with $\alpha$ flipped and the other two $H(2, 1)$ pairs unchanged) is realized by flipping $\alpha_{1-c}$ plus at most $2$ raw variables (one $z_0$ per changed XOR variable), for total cost $\le 3$.

*Proof.* Immediate from the definitions of $H(2, 1)$ and $z_0 \oplus z_1$. (A change to $\mathrm{val}(z) = z_0 \oplus z_1$ flips at least one of $z_0, z_1$, so distinct logical changes require disjoint raw flips.) $\square$

---

### 3.3. Control-Graph Geometry $\mathcal{G}_K$

Restrict the mode triples $v = (v_1, v_2, v_3)$ and $w = (w_1, w_2, w_3)$ to the monotone set $\mathcal{M} = \{000, 001, 011, 111\}$ (via $v_1 \le v_2 \le v_3$ and $w_1 \le w_2 \le w_3$), and restrict $u = (u_1, \dots, u_K)$ to thermometer vectors $u_1 \ge u_2 \ge \cdots \ge u_K$, encoding $k = \sum_{i=1}^K u_i \in \{0, \dots, K\}$. Note that $|k - k'| = d_H(u, u')$.

Define the control graph node set $\mathcal{G}_K \subseteq \mathcal{M} \times \mathcal{M} \times \{0, \dots, K\}$ (of size $4K + 14$) and its clock label $Y : \mathcal{G}_K \to \{0, 1, 2, 3\}$ as follows (using $K \equiv 1 \pmod 4$):

| Region | Nodes $(v, w, k)$ | $Y(v, w, k) \pmod 4$ | $\sigma(n)$ |
|---|---|---|---|
| `UP_fwd` | $(000, 000, k)$, $0 \le k \le K$ | $k \bmod 4$ | $+1$ |
| `Top1`, `Top2` | $(000, 001, K)$, $(000, 011, K)$ | $2, 3$ | $+1$ |
| `DN_fwd` | $(000, 111, k)$, $0 \le k \le K$ | $(K - k) \bmod 4$ | $+1$ |
| `Bot2`, `Bot1` | $(000, 011, 0)$, $(000, 001, 0)$ | $2, 3$ | $+1$ |
| Bridge (`UP_rev_0`, `UP_rev_1`) | $(001, 000, 0)$, $(011, 000, 0)$ | $3, 2$ | $-1$ |
| `UP_rev` | $(111, 000, k)$, $0 \le k \le K$ | $(1 - k) \bmod 4$ | $-1$ |
| `Top_rev1`, `Top_rev2` | $(111, 001, K)$, $(111, 011, K)$ | $3, 2$ | $-1$ |
| `DN_rev` | $(111, 111, k)$, $0 \le k \le K$ | $k \bmod 4$ | $-1$ |
| `Bot_rev2`, `Bot_rev1` | $(111, 011, 0)$, $(111, 001, 0)$ | $3, 2$ | $-1$ |

For $n = (v, w, k)$ and $n' = (v', w', k')$ in $\mathcal{G}_K$, write $d_{\mathcal{G}}(n, n') = d_H(v, v') + d_H(w, w') + |k - k'|$.

**Lemma 3 (Diode geometry).** For every $K \equiv 1 \pmod 4$ with $K \ge 9$:
1. *(Unique $\sigma$-successor.)* For every $n \in \mathcal{G}_K$, there is a **unique** $n' \in \mathcal{G}_K$ with $d_{\mathcal{G}}(n, n') \le 2$ and $Y(n') \equiv Y(n) + \sigma(n) \pmod 4$. Moreover, $d_{\mathcal{G}}(n, n') = 1$, and $n'$ is the next node in the natural cycle:
   - Main cycle ($v = 000$): $\mathrm{UP}_{\mathrm{fwd}}(0) \to \cdots \to \mathrm{UP}_{\mathrm{fwd}}(K) \to \mathrm{Top}_1 \to \mathrm{Top}_2 \to \mathrm{DN}_{\mathrm{fwd}}(K) \to \cdots \to \mathrm{DN}_{\mathrm{fwd}}(0) \to \mathrm{Bot}_2 \to \mathrm{Bot}_1 \to \mathrm{UP}_{\mathrm{fwd}}(0)$.
   - Bridge ($w = 000, k = 0$): $\mathrm{UP}_{\mathrm{rev},0} \to \mathrm{UP}_{\mathrm{rev},1} \to \mathrm{UP}_{\mathrm{rev}}(0)$.
   - Reverse cycle ($v = 111$): $\mathrm{UP}_{\mathrm{rev}}(0) \to \cdots \to \mathrm{UP}_{\mathrm{rev}}(K) \to \mathrm{Top}_{\mathrm{rev},1} \to \mathrm{Top}_{\mathrm{rev},2} \to \mathrm{DN}_{\mathrm{rev}}(K) \to \cdots \to \mathrm{DN}_{\mathrm{rev}}(0) \to \mathrm{Bot}_{\mathrm{rev},2} \to \mathrm{Bot}_{\mathrm{rev},1} \to \mathrm{UP}_{\mathrm{rev}}(0)$.
2. *(Exact $\Delta y = 0$ pairs.)* The only unordered pairs of distinct nodes $\{n_1, n_2\} \subseteq \mathcal{G}_K$ with $d_{\mathcal{G}}(n_1, n_2) \le 2$ and $Y(n_1) = Y(n_2)$ are $\{(000, 001, 0), (001, 000, 0)\}$ and $\{(011, 000, 0), (111, 001, 0)\}$. In particular, the two entry nodes $\mathrm{UP}_{\mathrm{fwd}}(0) = (000, 000, 0)$ and $\mathrm{UP}_{\mathrm{rev}}(0) = (111, 000, 0)$ have **no** distinct neighbor at distance $\le 2$ with equal $Y$.

*Proof.* Verify all cases of $d_{\mathcal{G}}(n_1, n_2) \le 2$:
- Any $n_1$ with $v = 000$ and $n_2$ with $v = 111$ satisfy $d_H(v_1, v_2) = 3 > 2$, so there are no edges between the main and reverse cycles.
- Within the main cycle ($v = 000$), any jump in $k$ by $\pm 2$ shifts $Y$ by $\pm 2 \pmod 4$. Since $K \ge 9$, pairs between `UP_fwd` ($w = 000$) and `DN_fwd` ($w = 111$) have $d_H(w_1, w_2) = 3 > 2$. Between `UP_fwd(k)` ($w = 000$) and `Top1, Top2` ($k' = K, w' \in \{001, 011\}$): for $k = K$, `Top1` has $d=1, \Delta Y = +1$ (the unique $\sigma$-step) and `Top2` has $d=2, \Delta Y = +2$; for $k = K-1$, `Top1` has $d=2, \Delta Y = +2$ and `Top2` has $d=3$; for $k \le K-2$, $d \ge 3$ unless $k=K-2$ with `Top2` ($d=4$). By exact symmetry, `DN_fwd` vs `Top1/Top2` and both sides vs `Bot2/Bot1` have only the cycle edges with $\Delta Y = \pm 1$, and zero pairs with $\Delta Y = 0$.
- Within the reverse cycle ($v = 111$), the exact same argument holds with signs negated ($\sigma = -1$).
- Between the bridge ($v \in \{001, 011\}, w = 000, k = 0$) and the rest of $\mathcal{G}_K$:
  - `UP_rev_0` $(001, 000, 0, Y=3)$: distance $\le 2$ nodes are `UP_fwd(0)` $(d=1, Y=0)$, `UP_fwd(1)` $(d=2, Y=1)$, `Bot1` $(d=2, Y=3)$, `UP_rev_1` $(d=1, Y=2)$, `UP_rev_2` $(d=2, Y=1)$. The unique $\Delta Y = -1$ ($Y=2$) neighbor is `UP_rev_1`; the unique $\Delta Y = 0$ ($Y=3$) neighbor is `Bot1`. (Note `Bot2` has $d_H(v) + d_H(w) = 1 + 2 = 3 > 2$.)
  - `UP_rev_1` $(011, 000, 0, Y=2)$: distance $\le 2$ nodes are `UP_fwd(0)` $(d=2, Y=0)$, `UP_rev_0` $(d=1, Y=3)$, `UP_rev(0)` $(d=1, Y=1)$, `UP_rev(1)` $(d=2, Y=0)$, `Bot_rev1` $(d=2, Y=2)$. The unique $\Delta Y = -1$ ($Y=1$) neighbor is `UP_rev(0)`; the unique $\Delta Y = 0$ ($Y=2$) neighbor is `Bot_rev1`.
  - Notice `UP_rev_0` and `UP_rev_1` have distance $d=2$ to `UP_fwd(0)` and `UP_rev(0)` only with $\Delta Y = 2$ (and `UP_fwd(0)` has $d=1, Y=0$ to `UP_rev_0`, which is $\Delta Y = -1$, NOT $\sigma = +1$!). $\square$

*(Double-check `UP_rev(0)` $(111, 000, 0, Y=1)$: `UP_rev(1)` has $d=1, Y=0$; `Bot_rev1` has $d=1, Y=2$; `UP_rev_1` has $d=1, Y=2$; `Bot_rev2` has $d=2, Y=3$; `UP_rev_0` has $d=2, Y=3$; `UP_rev(2)` has $d=2, Y=3$. So the unique $Y=0$ neighbor is `UP_rev(1)`, and there are NO $Y=1$ neighbors!)*

---

### 3.4. Logical Constraints and Polynomial-Size CNF Encoding

Write $\mathrm{FA}(a) \iff (a_1, a_2) = (0, 1)$ and $\mathrm{REJ}(a) \iff (a_1, a_2) = (1, 1)$. For `UP` nodes ($w = 000$), define the *effective counter* $e(v, w, k) = 0$ if $v \in \{001, 011\}$ or $k = 0$, and $e(v, w, k) = k$ if $v \in \{000, 111\}$ and $k \ge 1$.
For $e \ge 5$, set $j_1(e) = \min(P, \lfloor (e - 3)/2 \rfloor)$ and $j_2(e) = \min(P, \lfloor (e - 4)/2 \rfloor)$ (so $e = 2j + 3$ adds $B^{(1)}_j$ and $e = 2j + 4$ adds $B^{(2)}_j$, finishing at $e = 2P + 4$, with $e = 2P + 5 = K$ holding all $P$ gates).
For `DN` nodes ($w = 111$), set $r_1(k) = \min(m, \lfloor (K - k + 2)/3 \rfloor)$, $r_2(k) = \min(m, \lfloor (K - k + 1)/3 \rfloor)$, and $r_3(k) = \min(m, \lfloor (K - k)/3 \rfloor)$ (so $k = K - (3i - 2)$ locks $A^{(1)}_i$, $k = K - (3i - 1)$ locks $A^{(2)}_i$, and $k = K - 3i$ locks $A^{(3)}_i$ to $\mathrm{out}_i(B^{(1)})$, finishing at $k = K - 3m \ge 5$).

The logical constraints of $\phi$ (in addition to $H(2, 1)$ on $b, p, q$, monotonicity on $v, w$, thermometer on $u$, $(v, w, k) \in \mathcal{G}_K$, and $y = Y(v, w, k)$) are:

1. **UP ($w = 000$):**
   - $A^{(1)} = A^{(2)} = A^{(3)}$.
   - If $e = 0$: $L_1 = L_2 = L_3$, and $(L_1 = 0 \land \mathrm{FA}(A^{(1)})) \implies D^{(1)} = b$.
   - If $e = 1$: $L_1 = L_2 = L_3$, and $(L_1 = 0 \land \mathrm{FA}(A^{(1)})) \implies (D^{(1)} = b \land D^{(2)} = b)$.
   - If $e = 2$: $L_1 = L_2 = L_3$, and $D^{(1)} = D^{(2)}$.
   - If $e = 3$: $L_2 = L_3$, and $D^{(1)} = D^{(2)}$.
   - If $e \ge 4$: $D^{(1)} = D^{(2)}$.
   - If $e \ge 5$: for all $1 \le j \le j_1(e)$, $B^{(1)}_j = g_j(A^{(1)}, D^{(1)}, B^{(1)}_{<j})$; for all $1 \le j \le j_2(e)$, $B^{(2)}_j = B^{(1)}_j$.
2. **Top ($k = K$, $w \in \{001, 011\}$):**
   - $A^{(1)} = A^{(2)} = A^{(3)}$, $D^{(1)} = D^{(2)}$, $B^{(1)} = B^{(2)} = G(A^{(1)}, D^{(1)})$ (encoded gate-by-gate).
3. **DN ($w = 111$):**
   - $D^{(1)} = D^{(2)}$ and $B^{(1)} = B^{(2)}$.
   - If $k = K$: $A^{(1)} = A^{(2)} = A^{(3)}$ and $B^{(1)} = G(A^{(1)}, D^{(1)})$ (encoded gate-by-gate).
   - For $1 \le i \le r_1(k)$: $A^{(1)}_i = \mathrm{out}_i(B^{(1)})$; for $1 \le i \le r_2(k)$: $A^{(2)}_i = \mathrm{out}_i(B^{(1)})$; for $1 \le i \le r_3(k)$: $A^{(3)}_i = \mathrm{out}_i(B^{(1)})$.
   - If $k = 0$: $\neg \mathrm{REJ}(A^{(1)})$ and $L = (0, 0, 0)$.
4. **Bot ($k = 0$, $w \in \{001, 011\}$):**
   - $A^{(1)} = A^{(2)} = A^{(3)} = \mathrm{out}(B^{(1)})$, $B^{(1)} = B^{(2)}$, $D^{(1)} = D^{(2)}$, $\neg \mathrm{REJ}(A^{(1)})$, and $L = (0, 0, 0)$.

**Polynomial-size CNF & Roy's global assumptions.** Because $v, w \in \mathcal{M}$, the region tests are $O(1)$-bit predicates: $w = 000 \iff \neg w_3$, $w = 111 \iff w_1$, $w \in \{001, 011\} \iff \neg w_1 \land w_3$ (and analogously for $v$). Thermometer predicates $k = 0 \iff \neg u_1$, $k = K \iff u_K$, $k = t \iff u_t \land \neg u_{t+1}$, $k \ge t \iff u_t$, $k \le t \iff \neg u_{t+1}$ use at most $2$ logical bits. Moreover, since $(v, w, k) \in \mathcal{G}_K$ excludes bridge nodes at $k \ge 1$, on `UP` ($w_3 = 0$) the tests $e = 0$ and $e = 1$ simplify to $w_3 = 0 \land \neg u_1$ and $w_3 = 0 \land u_1 \land \neg u_2$ (omitting $v$ altogether!). Each gate constraint $B^{(1)}_j = g_j(\cdot, \cdot)$ uses at most $3$ logical bits (fan-in $\le 2$). Every single constraint above therefore forbids a finite family of partial assignments over at most $8$ logical variables (at most $7$ XOR variables and $1$ $H(2, 1)$ variable). Expanding a logical literal $z$ (resp. $\neg z$) for a free XOR pair into its 2-clause CNF $(z_0 \lor z_1) \land (\neg z_0 \lor \neg z_1)$ (resp. $(z_0 \lor \neg z_1) \land (\neg z_0 \lor z_1)$) and distributing produces at most $2^7 = 128$ raw clauses of width at most $15$ per logical clause. Total clause count is $O(K + m + P) = O(P) = \mathrm{poly}(n)$, constructible in deterministic $\mathrm{poly}(n)$ time.

Moreover, all three global assumptions of Roy (`roy06a.tex:470–476`) hold:
- *No unit clauses:* every $H(2, 1)$ clause has length $2$, and every expanded logical clause contains at least one XOR pair (length $\ge 2$).
- *No repeated variable in a clause:* every logical constraint names distinct logical variables, whose raw pairs are disjoint.
- *Both polarities for every variable:* each $H(2, 1)$ pair appears in $(x_0 \lor x_1) \land (\neg x_0 \lor \neg x_1)$; every free XOR variable appears in at least one logical clause ($v, w$ in monotonicity; $u_1, \dots, u_K$ in thermometer; $A^{(1)}, A^{(2)}, A^{(3)}$ in `UP` equality; $B^{(1)}, B^{(2)}$ in `DN` equality; $D^{(1)}, D^{(2)}$ in `DN` equality; $L_1, L_2, L_3$ in `DN(0)`), and every XOR literal expansion introduces both positive and negative occurrences of both $z_0$ and $z_1$.

---

### 3.5. Completeness ($x \in \mathcal{L} \implies \phi \in \delta^*(1, 3)\text{-SAT}$)

Assume $M$ accepts $x$, so $c_0 \in W$. For each valid `EX` configuration $c \in W$ (with $t(c) < T$), fix a witness choice $d^*(c) \in \{0, 1\}$ such that $\widehat{g}_{d^*(c)}(c) \in W$. Note that for every $c \in W$:
- if $c$ is valid `ACC`, $\widehat{g}_0(c) = \widehat{g}_1(c) = c_0 \in W$;
- if $c$ is valid `FA` ($t(c) < T$), $\widehat{g}_0(c), \widehat{g}_1(c) \in W$;
- if $c$ is valid `EX` ($t(c) < T$), $\widehat{g}_{d^*(c)}(c) \in W$.

Define $S \subseteq \mathrm{Models}(\phi)$ to be all models whose logical projection $(n, b, A^{(1)}, A^{(2)}, A^{(3)}, B^{(1)}, B^{(2)}, D^{(1)}, D^{(2)}, L)$ (with $n = (v, w, k) \in \mathcal{G}_K$, $y = Y(n)$) satisfies:
- **On UP ($w = 000$), with $e = e(n)$:** $A^{(1)} = A^{(2)} = A^{(3)} \in W$, and:
  - $e = 0$: no further restriction (beyond CNF clauses);
  - $e = 1$: if `EX`$(A^{(1)})$, then $D^{(1)} = d^*(A^{(1)})$;
  - $e = 2$: if `EX`$(A^{(1)})$, then $D^{(1)} = d^*(A^{(1)})$; if `FA`$(A^{(1)})$ and $L = (0, 0, 0)$, then $D^{(1)} = b$;
  - $e = 3$: if `EX`$(A^{(1)})$, then $D^{(1)} = d^*(A^{(1)})$; if `FA`$(A^{(1)})$ and $L_2 = 0$, then $D^{(1)} = b$;
  - $e \ge 4$: if `EX`$(A^{(1)})$, then $D^{(1)} = d^*(A^{(1)})$; if `FA`$(A^{(1)})$ and $D^{(1)} \neq b$, then $\mathrm{wt}(L) \ge \max(0, 6 - e)$ (where $\mathrm{wt}(L) = L_1 + L_2 + L_3$).
- **On Top ($k = K, w \in \{001, 011\}$):** $A^{(1)} = A^{(2)} = A^{(3)} \in W$; if `EX`$(A^{(1)})$, then $D^{(1)} = d^*(A^{(1)})$; $L \in \{0, 1\}^3$ arbitrary.
- **On DN ($w = 111$):** $\mathrm{out}(B^{(1)}) \in W$; $\mathrm{wt}(L) \le k$ for all $k \le 5$ (in particular $L = 000$ at $k = 0$); and there exists $c \in W$ such that (a) if `EX`$(c)$ then $D^{(1)} = d^*(c)$, (b) $B^{(1)} = B^{(2)} = G(c, D^{(1)})$, and (c) $A^{(t)}_i = c_i$ for all $t \in \{1, 2, 3\}$ and $r_t(k) < i \le m$.
- **On Bot ($k = 0, w \in \{001, 011\}$):** $\mathrm{out}(B^{(1)}) \in W$, $L = (0, 0, 0)$, and there exists $c \in W$ such that (a) if `EX`$(c)$ then $D^{(1)} = d^*(c)$ and (b) $B^{(1)} = B^{(2)} = G(c, D^{(1)})$.

Notice $S$ is **nonempty**: the logical state $(n = \mathrm{UP}_{\mathrm{fwd}}(0), b = 0, A^{(1)} = A^{(2)} = A^{(3)} = c_0, B^{(1)} = B^{(2)} = 0^P, D^{(1)} = D^{(2)} = 0, L = 000)$ lies in $S$.

By Lemma 1(3) and Lemma 2, to prove $S$ is $(1, 3)$-stable it suffices to verify that from every logical state in $S$, each of the three adversary moves ($b \mapsto 1 - b$, $y \mapsto y + 1 \bmod 4$, $y \mapsto y - 1 \bmod 4$) admits a move to a node $n'$ with $Y(n')$ equal to the new $y$ and total logical distance $d_{\mathcal{G}}(n, n') + d_H(\mathrm{other}, \mathrm{other}') \le 2$ landing in $S$:

1. **Adversary flips $b \mapsto \bar{b} = 1 - b$ (keep $n' = n$; budget $2$):**
   - Outside `UP`, or when $\neg \mathrm{FA}(A^{(1)})$: no constraint mentions $b$; change $0$ bits.
   - On `UP` with `FA`$(A^{(1)})$:
     - $e = 0, L = 000$: set $D^{(1)} := \bar{b}$ (cost $1$).
     - $e \in \{1, 2\}, L = 000$: set $D^{(1)}, D^{(2)} := \bar{b}$ (cost $2$; $B$ is unconstrained).
     - $e = 3, L_2 = 0$: set $D^{(1)}, D^{(2)} := \bar{b}$ (cost $2$; $B$ is unconstrained).
     - $e = 4, D^{(1)} \neq \bar{b}, \mathrm{wt}(L) < 2$: set $D^{(1)}, D^{(2)} := \bar{b}$ (cost $2$; $B$ is unconstrained).
     - $e = 5, D^{(1)} \neq \bar{b}, \mathrm{wt}(L) = 0$: set $L_1 := 1$ (cost $1$, giving $\mathrm{wt}(L) = 1 \ge 6 - 5$).
     - $e \ge 6$, or $D^{(1)} = \bar{b}$, or all remaining `FA` cases: condition already holds (cost $0$).

2. **Adversary shifts $y \mapsto y \pm 1 \pmod 4$:** Choose $n'$ to be the adjacent cycle/bridge node along the completeness graph (always $d_{\mathcal{G}}(n, n') = 1$, leaving budget **$1$** for non-$(v, w, k)$ logical variables; note that at $\mathrm{UP}_{\mathrm{fwd}}(0)$ with $y: 0 \to 3$ we take $\mathrm{UP}_{\mathrm{rev},0}$, at $\mathrm{UP}_{\mathrm{rev}}(0)$ with $y: 1 \to 2$ we take $\mathrm{UP}_{\mathrm{rev},1}$, at $\mathrm{DN}_{\mathrm{fwd}}(K)$ with $y: 0 \to 3$ we take $\mathrm{Top}_2$, and at $\mathrm{DN}_{\mathrm{rev}}(K)$ with $y: 1 \to 2$ we take $\mathrm{Top}_{\mathrm{rev},2}$):
   - **`UP` $\to$ `UP` with $e' = e$:** Keep all other variables unchanged (cost $0$).
   - **`UP` $\to$ `UP` with $e' = e + 1$:**
     - $e' = 1$: if `FA` and $L = 000$, set $D^{(2)} := b$ (cost $\le 1$); if `EX`, set $D^{(1)} := d^*(A^{(1)})$ (cost $\le 1$).
     - $e' = 2$: set $D^{(2)} := D^{(1)}$ (cost $\le 1$). (When `FA` and $L = 000$, $D^{(1)} = b$ already holds; when `EX`, $D^{(1)} = d^*(A^{(1)})$ already holds.)
     - $e' \in \{3, 4\}$: already valid (cost $0$; note at $e = 3 \to 4$ with `FA`, $D^{(1)} \neq b$, we had $L_2 = L_3 = 1$, so $\mathrm{wt}(L) \ge 2 = 6 - 4$).
     - $e' \ge 5$: if $j_1(e') = j_1(e) + 1$, set $B^{(1)}_{j_1(e')} := g_{j_1(e')}(A^{(1)}, D^{(1)}, B^{(1)}_{<j_1(e')})$ (cost $\le 1$); else if $j_2(e') = j_2(e) + 1$, set $B^{(2)}_{j_2(e')} := B^{(1)}_{j_2(e')}$ (cost $\le 1$); else cost $0$. ($\mathrm{wt}(L)$ requirement only weakens.)
   - **`UP` $\to$ `UP` with $e' = e - 1$:**
     - $e' \ge 6$: already valid (cost $0$; fewer gates constrained).
     - $e' = 5$: if `FA`, $D^{(1)} \neq b$, and $\mathrm{wt}(L) = 0$, set $L_1 := 1$ (cost $1$).
     - $e' = 4$: if `FA`, $D^{(1)} \neq b$, and $\mathrm{wt}(L) < 2$ (from $e = 5$ we have $\mathrm{wt}(L) \ge 1$), flip one $0$-bit of $L$ to $1$ (cost $1$).
     - $e' = 3$: if $L_2 \neq L_3$, set $L_2$ or $L_3$ to $t$ where $t = 1$ if (`FA` and $D^{(1)} \neq b$) else $0$ (cost $1$). Notice if `FA` and $D^{(1)} \neq b$, then from $e = 4$ we had $\mathrm{wt}(L) \ge 2$, so at least one of $L_2, L_3$ is already $1$, hence flipping the other to $1$ costs $\le 1$ and yields $L_2 = L_3 = 1$. Otherwise ($D^{(1)} = b$ or $\neg \mathrm{FA}$), either choice of $L_2 = L_3$ is valid (in fact setting $t = 0$ works always because `FA` with $D^{(1)} = b$ allows $L_2 = L_3 = 0$).
     - $e' = 2$: if $L_1 \neq L_2$, set $L_1 := L_2$ (cost $1$). (If `FA` and $D^{(1)} \neq b$, then $L_2 = L_3 = 1$, giving $L = 111$.)
     - $e' \in \{0, 1\}$: already valid (cost $0$).
   - **`UP`$(K)$ $\leftrightarrow$ `Top` $\leftrightarrow$ `DN`$(K)$:** At all these nodes $A^{(1)} = A^{(2)} = A^{(3)} \in W$, $D^{(1)} = D^{(2)}$ ($= d^*(A^{(1)})$ if `EX`), $B^{(1)} = B^{(2)} = G(A^{(1)}, D^{(1)})$, and $\mathrm{out}(B^{(1)}) \in W$ (taking witness $c = A^{(1)}$ at `DN`$(K)$). Cost $0$.
   - **`DN`$(k)$ $\to$ `DN`$(k - 1)$:**
     - If $r_t(k - 1) = r_t(k) + 1$ for some (unique) $t \in \{1, 2, 3\}$ (so $k - 1 \ge K - 3m \ge 5$), set $A^{(t)}_{r_t(k-1)} := \mathrm{out}_{r_t(k-1)}(B^{(1)})$ (cost $\le 1$).
     - Else if $k - 1 \le 5$ and $\mathrm{wt}(L) > k - 1$ (so $\mathrm{wt}(L) = k$), flip one $1$-bit of $L$ to $0$ (cost $1$). (Since $K - 3m \ge 5$, the $A$-copying phase and $L$-draining phase never overlap!) At $k - 1 = 0$, $A^{(1)} = A^{(2)} = A^{(3)} = \mathrm{out}(B^{(1)}) \in W$, so $\neg \mathrm{REJ}(A^{(1)})$, and $L = 000$.
   - **`DN`$(k)$ $\to$ `DN`$(k + 1)$:** Pick a witness $c \in W$ witnessing $n$ in $S$. If $r_t(k + 1) < r_t(k)$ for some (unique) $t \in \{1, 2, 3\}$, set $A^{(t)}_{r_t(k)} := c_{r_t(k)}$ (cost $\le 1$); else cost $0$ ($\mathrm{wt}(L) \le k < k + 1$).
   - **`DN`$(0)$ $\leftrightarrow$ `Bot2` $\leftrightarrow$ `Bot1`:** Identical logical state (same witness $c \in W$, $L = 000$); cost $0$.
   - **`Bot1` $\to$ `UP_fwd(0)` and `Bot_rev1` $\to$ `UP_rev(0)`:** Both land at $e' = 0$ with $A^{(1)} = A^{(2)} = A^{(3)} = \mathrm{out}(B^{(1)}) \in W$ and $L = 000$. If `FA`$(A^{(1)})$ and $D^{(1)} \neq b$, set $D^{(1)} := b$ (cost $1$); else cost $0$.

Every single attack is repaired within total budget $3$. Hence $S$ is a nonempty $(1, 3)$-stable set, and $\phi \in \delta^*(1, 3)\text{-SAT}$. $\square$

---

### 3.6. Soundness ($\phi \in \delta^*(1, 3)\text{-SAT} \implies x \in \mathcal{L}$)

Assume for contradiction that $M$ rejects $x$ (so $c_0$ is not winning), yet $\phi$ has a nonempty $(1, 3)$-stable set $S \subseteq \mathrm{Models}(\phi)$. Identify each $X \in S$ with its logical projection $(n, b, A^{(1)}, A^{(2)}, A^{(3)}, B^{(1)}, B^{(2)}, D^{(1)}, D^{(2)}, L)$ where $n = (v, w, k) \in \mathcal{G}_K$.

**Key forcing rule (pushing along $\sigma$).** For any $X \in S$ at node $n \in \mathcal{G}_K$, the adversary breaks a bit of $p$ or $q$ so that $y$ shifts from $Y(n)$ to $Y(n) + \sigma(n) \pmod 4$. By Lemmas 2(2) and 3(1), any repair in $S$ must land at the **unique** $\sigma$-successor $n'$ of $n$ (with $d_{\mathcal{G}}(n, n') = 1$), leave $b$ unchanged, and modify at most **$1$** logical variable among $(A^{(1)}, A^{(2)}, A^{(3)}, B^{(1)}, B^{(2)}, D^{(1)}, D^{(2)}, L)$. Consequently:
- Whenever $A^{(1)} = A^{(2)} = A^{(3)}$ holds at both $n$ and $n'$, $A^{(1)}$ cannot change (changing a bit of all three copies costs $3 > 1$, and even under a $b$-flip where the remaining budget is $2$, $3 > 2$).
- Whenever $D^{(1)} = D^{(2)}$ holds at both $n$ and $n'$, $D^{(1)}$ cannot change (cost $2 > 1$).
- Whenever $B^{(1)} = B^{(2)}$ holds at both $n$ and $n'$, $B^{(1)}$ cannot change (cost $2 > 1$).
- Whenever $L_1 = L_2 = L_3$ holds at both $n$ and $n'$, $L$ cannot change (cost $3 > 1$, and even under a $b$-flip, $3 > 2$).

Call a state $X$ at node $n$ an *entry state* if $n \in \{\mathrm{UP}_{\mathrm{fwd}}(0), \mathrm{UP}_{\mathrm{rev}}(0)\}$ and $L = (0, 0, 0)$. Define the current configuration of $X$:
$$\mathrm{cfg}(X) = \begin{cases}
A^{(1)} & \text{if } n \text{ is in } \mathrm{UP},\; \mathrm{Top},\; \text{or } \mathrm{DN}(K), \\
\mathrm{out}(B^{(1)}) & \text{if } n \text{ is in } \mathrm{DN}(k)\; (0 \le k < K)\; \text{or } \mathrm{Bot}.
\end{cases}$$

**Lemma 4 (Forced cycle step).**
1. From any $X \in S$ at any node $n$, repeatedly applying the $\sigma$-push reaches an entry state $X' \in S$ (in at most $2K + 8$ pushes) with $\mathrm{cfg}(X') = \mathrm{cfg}(X)$ if $n$ is in $\mathrm{DN}(k)$ ($k < K$) or $\mathrm{Bot}$, and $\mathrm{cfg}(X') = \widehat{g}_d(\mathrm{cfg}(X))$ for some $d \in \{0, 1\}$ if $n$ is in $\mathrm{UP}$, $\mathrm{Top}$, or $\mathrm{DN}(K)$.
2. From any entry state $X \in S$ with $c = \mathrm{cfg}(X)$:
   - If `FA`$(c)$, then for **every** choice $b^* \in \{0, 1\}$, repeatedly applying the $b$-flip (if $b \neq b^*$) followed by $\sigma$-pushes reaches an entry state $X' \in S$ with $\mathrm{cfg}(X') = \widehat{g}_{b^*}(c)$.
   - Otherwise, repeatedly applying $\sigma$-pushes reaches an entry state $X' \in S$ with $\mathrm{cfg}(X') = \widehat{g}_d(c)$ for some $d \in \{0, 1\}$.

*Proof.* By Lemma 3(1), following $\sigma$ moves strictly around the main cycle (or from the bridge into the reverse cycle and then strictly around the reverse cycle).
- While traversing `UP` and `Top` to `DN(K)`, $A^{(1)} = A^{(2)} = A^{(3)}$ holds everywhere, so $A^{(1)}$ stays fixed; from $e = 2$ onward, $D^{(1)} = D^{(2)}$ holds everywhere, so some fixed $d \in \{0, 1\}$ stays fixed; at `Top` and `DN(K)`, $B^{(1)} = B^{(2)} = G(A^{(1)}, d)$ is enforced, so $\mathrm{out}(B^{(1)}) = \widehat{g}_d(A^{(1)})$.
- While traversing `DN(K)` to `DN(0)` and `Bot` to `Bot1`, $B^{(1)} = B^{(2)}$ holds everywhere, so $\mathrm{out}(B^{(1)})$ stays fixed; at `DN(0)` and `Bot`, $A^{(1)} = A^{(2)} = A^{(3)} = \mathrm{out}(B^{(1)})$ and $L = 000$ are enforced.
- On the final push `Bot1` $\to$ `UP_fwd(0)` (resp. `Bot_rev1` $\to$ `UP_rev(0)`), $A^{(1)} = A^{(2)} = A^{(3)}$ holds at both endpoints (preserving $A^{(1)} = \mathrm{out}(B^{(1)})$) and $L_1 = L_2 = L_3$ holds at both endpoints (preserving $L = 000$). Thus the landing state $X'$ is an entry state with $\mathrm{cfg}(X') = \mathrm{out}(B^{(1)})$.
This proves (1) and the second bullet of (2).

For the first bullet of (2), let $X \in S$ be an entry state at $n_0 \in \{\mathrm{UP}_{\mathrm{fwd}}(0), \mathrm{UP}_{\mathrm{rev}}(0)\}$ with `FA`$(c)$, $L = 000$, and let $b^* \in \{0, 1\}$. If $b \neq b^*$, break a bit of $b$; by Lemmas 2(2) and 3(2), $n_0$ has no distinct $\Delta y = 0$ neighbor at distance $\le 2$, so the repaired state $X_0 \in S$ stays at $n_0$ with $b = b^*$ and at most $2$ XOR variables flipped. Since $A^{(1)} = A^{(2)} = A^{(3)}$ and $L_1 = L_2 = L_3$ hold at $n_0$, neither $A^{(1)}$ nor $L$ can change (each costs $3 > 2$), so $X_0$ still has $A^{(1)} = c$ and $L = 000$, and the CNF clause at $e = 0$ forces $D^{(1)} = b^*$. Now push along $\sigma$ to $e = 1$: $b = b^*$, $A^{(1)} = c$, and $L = 000$ stay fixed, so the clause at $e = 1$ forces $D^{(1)} = D^{(2)} = b^*$. Push along $\sigma$ to $e = 2$: $D^{(1)} = D^{(2)} = b^*$ stays fixed (cost $2 > 1$ to change). Continuing along $\sigma$ to the next entry state preserves $D^{(1)} = b^*$ all the way to `DN(K)`, yielding $\mathrm{cfg}(X') = \widehat{g}_{b^*}(c)$. $\square$

**Lemma 5 (Emptiness of $S$).** Note that no non-winning configuration $c \in \{0, 1\}^m \setminus W$ is a valid `ACC` configuration (since all valid `ACC` configurations lie in $W$). Define the loss height $h(c) \in \mathbb{N}_0$ for every $c \in \{0, 1\}^m \setminus W$:
- $h(c) = 0$ if $\mathrm{type}(c) = 11$ (`REJ`);
- $h(c) = 1$ if $c$ is invalid, or if $c$ is valid with $\mathrm{type}(c) \in \{00, 01\}$ and $t(c) = T$ (since $\widehat{g}_0(c) = \widehat{g}_1(c) = c_{\mathrm{rej}}$ has $h = 0$);
- $h(c) = 1 + \min\{h(\widehat{g}_b(c)) : \widehat{g}_b(c) \text{ non-winning}\}$ if $c$ is valid `FA` with $t(c) < T$ (non-empty since $c$ is non-winning);
- $h(c) = 1 + \max_{d \in \{0, 1\}} h(\widehat{g}_d(c))$ if $c$ is valid `EX` with $t(c) < T$ (both successors are non-winning).

1. *(No `REJ` anywhere.)* No $X \in S$ has $\mathrm{type}(\mathrm{cfg}(X)) = 11$. Indeed, for any such $X$, $\widehat{g}_0(\mathrm{cfg}(X)) = \widehat{g}_1(\mathrm{cfg}(X)) = c_{\mathrm{rej}}$ (still `REJ`), so repeatedly pushing along $\sigma$ reaches `DN(0)` with $\mathrm{REJ}(A^{(1)})$, contradicting the CNF clause $\neg \mathrm{REJ}(A^{(1)})$ at `DN(0)`.
2. *(Induction on $h$.)* By induction on $h \ge 0$, no entry state $X \in S$ has $\mathrm{cfg}(X) = c$ with $h(c) = h$.
   - Base $h = 0$: immediate from (1).
   - Step $h \ge 1$: assume for contradiction $X \in S$ is an entry state with $c = \mathrm{cfg}(X)$ and $h(c) = h$.
     - If $c$ is invalid or $t(c) = T$: Lemma 4(2) (using any $b^*$ if `FA`(c)) gives an entry state $X' \in S$ with $\mathrm{cfg}(X') = c_{\mathrm{rej}}$ ($h = 0$), contradicting (1).
     - If $c$ is valid `FA` with $t(c) < T$: pick $b^* \in \{0, 1\}$ with $c' = \widehat{g}_{b^*}(c)$ non-winning and $h(c') < h$. Lemma 4(2) gives an entry state $X' \in S$ with $\mathrm{cfg}(X') = c'$, contradicting the induction hypothesis.
     - If $c$ is valid `EX` with $t(c) < T$: Lemma 4(2) gives an entry state $X' \in S$ with $\mathrm{cfg}(X') = \widehat{g}_d(c)$ for some $d \in \{0, 1\}$; since $c$ is non-winning, $h(\widehat{g}_d(c)) < h$, contradicting the induction hypothesis.
3. *(Elimination of $c_0$, valid `ACC`, invalid, and all remaining states.)* Because $M$ rejects $x$, $c_0$ is non-winning and not valid `ACC`, so $h(c_0)$ is defined; by (2), no entry state $X \in S$ has $\mathrm{cfg}(X) = c_0$.
   - No $X \in S$ has $\mathrm{cfg}(X)$ valid `ACC`: otherwise Lemma 4(1) (applied once if $X$ is in `UP`/`Top`/`DN(K)`, or twice if $X$ is in `DN`$(k<K)$/`Bot`) produces an entry state with $\mathrm{cfg} = c_0$, contradiction.
   - No $X \in S$ has $\mathrm{cfg}(X)$ invalid: otherwise Lemma 4(1) (applied once or twice) produces an entry state with $\mathrm{cfg} = c_{\mathrm{rej}}$, contradicting (1).
   - Finally, no $X \in S$ has $\mathrm{cfg}(X)$ valid `EX` or `FA`: prove by backward induction on $t = t(\mathrm{cfg}(X)) \in \{T, T-1, \dots, 0\}$. By Lemma 4(1) (once if in `UP`/`Top`/`DN(K)`, or twice if in `DN`$(k<K)$/`Bot`), we obtain an entry state $X' \in S$ with $\mathrm{cfg}(X') = \widehat{g}_d(\mathrm{cfg}(X))$ for some $d \in \{0, 1\}$. If $t = T$, then $\widehat{g}_d(\mathrm{cfg}(X)) = c_{\mathrm{rej}}$, contradicting (1). If $t < T$, then $\widehat{g}_d(\mathrm{cfg}(X))$ is either `REJ`, invalid, valid `ACC` (all already ruled out), or valid `EX`/`FA` with clock $t + 1$ (ruled out by the backward induction hypothesis).

Since every $c \in \{0, 1\}^m$ is `REJ`, invalid, valid `ACC`, valid `EX`, or valid `FA`, we conclude $S = \emptyset$, contradicting nonemptiness of $S$. $\square$

Combining Theorem 1, completeness (Section 3.5), and soundness (Section 3.6) proves that $\delta^*(1, 3)\text{-SAT}$ is $\mathrm{EXPTIME}$-complete. $\square$

---

## 4. Verification Summary

`verify.py` (pure stdlib, zero floats, zero divisions, zero modulo, zero bitops, AST self-audited) independently verifies:
1. `AST_SELF_AUDIT`: strict syntactic audit of `verify.py`.
2. `EXPTIME_GFP_SANITY`: exact monotone GFP algorithm on Roy's Example 1 ($H(4, 1)$), Example 3 ($n = 6$, weights $\{0, 2, 4\}$: $\delta^1$ size $4$, $\delta^*$ empty), and Roy's twin-pair $\delta^*(1, 1)$ formula ($n = 6$: all $8$ models survive).
3. `GEO_AUDIT`: Gray-code single-bit flip bijection, unique $\sigma$-successor with $d_{\mathcal{G}} = 1$, exact $\Delta y = 0$ pair classification, and rank decrease for $K \in \{13, 17, 21\}$.
4. `COMPLETENESS_WITNESS_AUDIT`: explicit constructive proof-rule repairs (all within budget $2$ after $H(2, 1)$ partner flip) keeping the analytic winning set $S$ closed under all three adversary moves for `FA_EX_WIN`, `EX_FA_WIN`, `FA_FA_WIN`, `ACC_START_WIN` ($m = 2, P = 4, K = 13$, exhaustive), and a clock-carrying ATM `M3_CLOCK_WIN` ($m = 3, P = 4, K = 13$).
5. `SOUNDNESS_GFP_AUDIT`: exact greatest fixed point over all distance-$\le 2$ logical repairs (including $\Delta y = 0$ jumps) for `FA_LOSE_1step`, `FA_EX_LOSE`, `EX_FA_LOSE`, `EX_EX_LOSE` (all yield $|S^*| = 0$), and `FA_EX_WIN`, `FA_FA_WIN` (both keep $c_0$ alive at $\mathrm{UP}_{\mathrm{fwd}}(0)$ with $L = 000$).
6. `LITERAL_CNF_AUDIT`: explicit CNF formula for `FA_EX_WIN` ($m = 2, P = 4, K = 13, N = 82$ raw variables, $14158$ clauses, max width $15$, with 3-copy $A = (A^{(1)}, A^{(2)}, A^{(3)})$), confirming all three Roy global assumptions, exact clause equivalence on $1888$ sampled and mutated assignments, all $82$ single-bit raw breaks on $32$ representative states ($2624$ checks) across every region of $\mathcal{G}_{13}$ with explicit disjoint $\le 3$-bit repairs, and exhaustive search over all disjoint $\le 3$-bit raw repairs to breaks of $b_0, q_0, p_0$ at $\mathrm{UP}_{\mathrm{fwd}}(0)$ and $b_0, q_0$ at $\mathrm{UP}_{\mathrm{rev}}(0)$ (`exh_repairs=(38, 34, 40, 38, 34)`).
