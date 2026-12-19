# Strict Separation $\mathcal{P}(k\text{-OBDD}) \subsetneq \mathcal{P}(\vee_1^1\text{-OBDD})$

**Status:** Written proof, internally audited (Gate 5 approved — Report `#448`; exact-arithmetic computational verification, not externally peer-reviewed or Lean-formalized).  
**Target:** `targets/bollig-1802.04544-kobdd-vs-u1obdd`  
**Primary source:** Beate Bollig and Matthias Buttkus, *"On the Relative Succinctness of Sentential Decision Diagrams"*, `arXiv:1802.04544v1` (13 Feb 2018) / *Theory Comput. Syst.* **63**(6):1250–1277 (2019), DOI `10.1007/s00224-018-9904-z`, Concluding Remarks (`ms.tex` L1927–1929).

---

## 1. Problem Statement and Main Theorem

### Definitions (verbatim from `arXiv:1802.04544v1` §2 & §3)

Let $X = \{x_1, \dots, x_n\}$ and let $B_n$ be the set of all Boolean functions $\{0, 1\}^n \to \{0, 1\}$. Following Bollig and Buttkus (`ms.tex` L496–605, L1143–1151):

1. **BDD and $\vee_1$-BDD (Definition 1, L506–545):** A *binary decision diagram* (BDD) on $X$ is a DAG with one source, sinks labeled $0$ and $1$, and internal (*decision*) nodes labeled by variables in $X$, each having one $0$-edge and one $1$-edge. A *nondeterministic BDD* ($\vee$-BDD) adds unlabeled-out-edge *nondeterministic nodes* ($\vee$-nodes) of arbitrary out-degree (cf. L519–521 and Appendix F, L2239–2258). An input $x \in \{0, 1\}^n$ activates all unlabeled edges and all edges labeled $x_i$ leaving nodes labeled $x_i$; it is accepted if there is a directed activated path from the source to a $1$-sink. The diagram is *unambiguous* ($\vee_1$-BDD) if every $x \in \{0, 1\}^n$ has **at most one** accepting path. The *size* $|G|$ is the number of nodes in $G$.
2. **OBDD, $k$-OBDD, and $\vee_1$-OBDD (Definition 2, L573–605):** An *OBDD* is a BDD for which there is a variable ordering (permutation) $\pi$ of $X$ such that along every directed path, the labels of decision nodes form a subsequence of $x_{\pi(1)}, \dots, x_{\pi(n)}$. A *$k$-OBDD* is a (deterministic) BDD partitioned into $k$ layers $L_1, \dots, L_k$, each an OBDD (possibly with multiple sources) respecting the **same** variable ordering $\pi'$, such that every edge leaving $L_p$ ($1 \le p < k$) goes only to a node in $L_j$ with $j > p$ or to a sink. A $\vee_1$-OBDD is an unambiguous nondeterministic OBDD respecting a single variable ordering $\pi$ on every directed path.
3. **Simple $\vee_1$-OBDD (Definition 7, L1143–1151):** A $\vee_1$-OBDD $\mathcal{F}$ is *simple* if: (a) there are no edges between $\vee$-nodes, (b) every $\vee$-node has at least two children, (c) no $\vee$-node is connected to a sink, and (d) for every inner (non-sink) node $u$, the sub-diagram rooted at $u$ represents neither the constant $\top$ nor the constant $\bot$.
4. **Complexity classes:** For a model $M$, $\mathcal{P}(M)$ denotes the class of Boolean function sequences $g = (g_n)_{n \ge 1}$ ($g_n \in B_n$) admitting $M$-representations of size $n^{O(1)}$. Write $\mathcal{P}(\vee_1^1\text{-OBDD})$ for the complexity class of all Boolean function sequences representable in polynomial size by unambiguous nondeterministic OBDDs with at most (and for $n \ge 2$, exactly) one nondeterministic node, located at the source ("with only one nondeterministic node at the beginning").

### Verbatim Open Question (`ms.tex` L1927–1929)

> *"It is still open whether the complexity class $\mathcal{P}(k\textup{-OBDD})$, where $k$ is a constant, is a proper subset of the complexity class that consists of all Boolean functions representable in polynomial size by unambiguous nondeterministic OBDDs with only one nondeterministic node at the beginning."*

### Main Theorem

> **Theorem 1.** *There is an explicit sequence of Boolean functions $g^* = (g_n^*)_{n \ge 1}$ ($g_n^* \in B_n$, depending essentially on all $n$ variables for every $n \ge 1$) such that:*
> 1. *(Linear-size $\vee_1^1$-OBDDs for $g^*$ and $\overline{g^*}$): For every $n \ge 1$, both $g_n^*$ and $\overline{g_n^*}$ have simple $\vee_1^1$-OBDDs respecting the same variable ordering $\pi_n$ of node size at most $3n + 3$ (and edge count at most $7n + 6$), using $0$ nondeterministic nodes for $n = 1$ and **exactly one** root $\vee$-node (with distinct children) for every $n \ge 2$. In particular, $g^*, \overline{g^*} \in \mathcal{P}(\vee_1^1\text{-OBDD})$.*
> 2. *(Superpolynomial $k$-OBDD lower bound): For every constant integer $k \ge 1$ and every $n \ge 2^{(\max(16k, 16))^3}$, every deterministic $k$-OBDD representing $g_n^*$ (under **any** variable ordering $\pi'$) has size strictly greater than*
>    $$2^{2^b / (k b^2) - 1} - 1 \;=\; 2^{\Omega_k\bigl(2^{(\log_2 n)^{1/3}} / (\log_2 n)^{2/3}\bigr)}, \qquad b := \lfloor (\log_2 n)^{1/3} \rfloor.$$
>    *In particular, $g^* \notin \mathcal{P}(k\text{-OBDD})$ for every constant $k \ge 1$.*
>
> *Combining this with $\mathcal{P}(k\text{-OBDD}) \subseteq \mathcal{P}(\vee_1^1\text{-OBDD})$ for every constant $k \ge 1$ (Bollig–Buttkus, `arXiv:1802.04544v1` Lemma 13, `\label{lem:kOBDDtransform}`, L1874–1878 & Appendix F, L2190–2259), we obtain*
> $$\mathcal{P}(k\text{-OBDD}) \;\subsetneq\; \bigcup_{j \ge 1} \mathcal{P}(j\text{-OBDD}) \;\subsetneq\; \mathcal{P}(\vee_1^1\text{-OBDD}) \qquad \text{for every constant } k \ge 1.$$

**Corollary 2 (Strengthening of Bollig–Buttkus Theorem 3, `thm:kOBDD`).** *By Theorem 1 (`thm:transformation_into_sdd`, `ms.tex` L1406–1410) of Bollig–Buttkus, since both $g_n^*$ and $\overline{g_n^*}$ have $O(n)$-size $\vee_1$-OBDDs respecting the same ordering $\pi_n$, $g_n^*$ has SDDs of size $O(n^2)$ (and hence $g^* \in \mathcal{P}(\mathrm{SDD}) \setminus \bigcup_{k \ge 1} \mathcal{P}(k\text{-OBDD})$).*

### Idea of the Proof

We construct a padded, address-tagged bipartite pointer-jumping function $g_n^*$ (XORed with the remaining padding bits so all $n$ variables are essential):
- Choose $b = \lfloor (\log_2 n)^{1/3} \rfloor$, $m = 2^b$, and odd $t = 2\lfloor b/16 \rfloor + 1 = \Theta(b)$, with $N = 2mb$ and $\ell = \lceil \log_2 N \rceil$. The first $N(\ell + 1) \ll n$ variables form $N$ pairs $(z_i, y_i) \in \{0, 1\}^\ell \times \{0, 1\}$. For each address $a \in \{0, \dots, N-1\}$, $w[a]$ is taken from the **first** index $i$ with $z_i = a$ (or $0$ if none exists), encoding two maps $f_A, f_B : [m] \to [m]$, and we evaluate $\mathrm{lsb}(v_t)$ along the alternating $t$-step walk $v_0 = 0, v_1 = f_A(v_0), v_2 = f_B(v_1), \dots, v_t$, XORed with $d_1 \oplus \dots \oplus d_q$.
- **Why $\vee_1^1$-OBDDs are tiny ($O(n)$):** Under the natural ordering $(z_1, y_1, \dots, z_N, y_N, d_1, \dots, d_q)$, the root $\vee$-node guesses both the consistent trajectory $(u_0, \dots, u_t)$ ($\le m^t = 2^{tb}$ choices) and the first-occurrence index $i^*(a) \in \{1, \dots, N\} \cup \{\bot\}$ for each of the $\le tb$ distinct bits $w[a]$ read along the trajectory ($\le (N+1)^{tb} \le 2^{2tb^2}$ choices). Because $3tb^2 + 4b \le b^3 \le \log_2 n$, the total branch count times $O(N^2)$ per deterministic branch is $O(n)$, and uniqueness of both the trajectory and $i^*(a)$ gives exact unambiguity.
- **Why $k$-OBDDs fail under *every* ordering $\pi'$:** Address-tagging completely decouples the ordering $\pi'$ from the pointer-jumping instance (in the spirit of reordering transformations; cf. Khadiev 2017): hardwiring $d = 0^q$ and setting $z_{j_a} := a - 1$ for the order $(y_{j_1}, \dots, y_{j_N})$ in which $\pi'$ reads the single bits $y_1, \dots, y_N$ restricts $g_n^*$ to standard fixed-partition bipartite pointer jumping $\mathrm{PJ}_{t, m}(f_A, f_B)$ with **all** of $f_A$ preceding **all** of $f_B$ in $\pi'$. A size-$S$ $k$-OBDD thus yields a $(2k-1)$-round deterministic protocol (Alice starts, $C = \lceil \log_2(S+1) \rceil$ bits per message) for $\mathrm{PJ}_{t, m}$ with $t \ge 2k + 1$ odd. A self-contained round-by-round Pinsker/entropy argument (following Nisan–Wigderson 1993) forces $C > 2^b / (k b^2) \gg \log n$.

---

## 2. Construction of the Function Family $g^* = (g_n^*)_{n \ge 1}$

Write $[m] := \{0, 1, \dots, m - 1\}$. For an integer $w \ge 1$, identify $\{0, 1\}^w$ with $[2^w]$ via $\mathrm{int}(u_1, \dots, u_w) := \sum_{s=1}^w u_s 2^{s-1}$, so bit $s \in \{1, \dots, w\}$ of $u$ is $\lfloor u / 2^{s-1} \rfloor \bmod 2$, and $\mathrm{lsb}(u) := u \bmod 2$ is bit $1$.

- **Small $n$ ($1 \le n < 2^{512}$):** Set $g_n^*(x_1, \dots, x_n) := \bigoplus_{j=1}^n x_j$.
- **Large $n$ ($n \ge 2^{512}$):** Define the integer parameters
  $$b := \lfloor (\log_2 n)^{1/3} \rfloor, \quad m := 2^b, \quad t := 2\lfloor b / 16 \rfloor + 1, \quad N := 2mb = 2^{b+1} b, \quad \ell := \lceil \log_2 N \rceil.$$

**Lemma 1 (Parameter bounds for $b \ge 8$).** *For every integer $b \ge 8$ and every $n$ with $2^{b^3} \le n < 2^{(b+1)^3}$:*
1. *$t$ is odd and satisfies $1 \le t \le b / 4$;*
2. *$N + 1 \le 2^{2b}$, $12 \le \ell \le 2b$, $\ell + 1 \le 2^\ell \le 2^{2b}$, and $tb < N$;*
3. *$N(\ell + 1) \le 2^{3b} < 2^{b^3} \le n$, so $q := n - N(\ell + 1) \ge 1$;*
4. *$3tb^2 + 4b \le b^3$.*

*Proof.* (1) Parity is immediate; $4t = 8\lfloor b/16 \rfloor + 4 \le b/2 + 4 \le b$ since $b \ge 8$.  
(2) For $b \ge 3$, $2b < 2^b$ (by induction: $6 < 8$ and $2(b+1) \le 4b < 2^{b+1}$), hence $N = 2^{b+1} b \le 2^{2b} - 1$ (since $2b \le 2^b - 1$ gives $2^{b+1} b \le 2^{2b} - 2^{b+1} \le 2^{2b} - 1$). Thus $N + 1 \le 2^{2b}$, so $\ell = \lceil \log_2 N \rceil \le 2b$ and $2^\ell \le 2^{2b}$. At $b = 8$, $N = 4096 = 2^{12}$, so $\ell \ge 12$, giving $\ell + 1 \le 2^\ell$. Also $tb \le b^2/4 < 2^{b+1} b = N$ since $b < 2^{b+3}$.  
(3) Using $2b + 1 \le 2^b$ (from $2b \le 2^b - 1$), $N(\ell + 1) \le 2^{2b}(2b + 1) \le 2^{3b}$; since $b \ge 8$, $3b < b^3$, so $2^{3b} < 2^{b^3} \le n$.  
(4) Since $t \le b/4$ and $b^2 \ge 64$, $3tb^2 + 4b \le \frac{3}{4} b^3 + \frac{1}{16} b^3 = \frac{13}{16} b^3 \le b^3$. $\square$

For $n \ge 2^{512}$, partition the $n$ input variables in the *natural ordering* $\pi_n$ as
$$z_{1,1}, \dots, z_{1,\ell},\; y_1,\; z_{2,1}, \dots, z_{2,\ell},\; y_2,\; \dots,\; z_{N,1}, \dots, z_{N,\ell},\; y_N,\; d_1, \dots, d_q,$$
where $z_i := \mathrm{int}(z_{i,1}, \dots, z_{i,\ell}) \in [2^\ell]$ and $y_i, d_j \in \{0, 1\}$. Given an input $x = (z, y, d) \in \{0, 1\}^n$:
1. For each address $a \in [N]$, define the *first-occurrence index*
   $$i^*(a) := \begin{cases} \min\{i \in \{1, \dots, N\} : z_i = a\} & \text{if } \{i \in \{1, \dots, N\} : z_i = a\} \neq \emptyset, \\ \bot & \text{otherwise,} \end{cases}$$
   and define the decoded bit $w[a] := y_{i^*(a)}$ if $i^*(a) \neq \bot$, and $w[a] := 0$ if $i^*(a) = \bot$. *(Values $z_i \ge N$ simply match no $a \in [N]$.)*
2. Define functions $f_A, f_B : [m] \to [m]$ from $w = (w[0], \dots, w[N-1])$ by setting, for every $u \in [m]$ and $s \in \{1, \dots, b\}$,
   $$\text{bit } s \text{ of } f_A(u) := w[ub + s - 1], \qquad \text{bit } s \text{ of } f_B(u) := w[mb + ub + s - 1].$$
3. Define the bipartite pointer-jumping function $\mathrm{PJ}_{t, m}(f_A, f_B) := \mathrm{lsb}(v_t)$, where $v_0 := 0$ and for $0 \le p \le t - 1$,
   $$v_{p+1} := \begin{cases} f_A(v_p) & \text{if } p \text{ is even}, \\ f_B(v_p) & \text{if } p \text{ is odd}. \end{cases}$$
4. Set
   $$g_n^*(z, y, d) := \mathrm{PJ}_{t, m}(f_A, f_B) \oplus \bigoplus_{j=1}^q d_j.$$

*(Remark: every variable of $g_n^*$ is essential.)* For $1 \le n < 2^{512}$ this is immediate. For $n \ge 2^{512}$, flipping any $d_j$ flips $g_n^*$. For any fixed $i \in \{1, \dots, N\}$, set $d = 0^q$, set $z_1, \dots, z_N$ to a bijection $\{1, \dots, N\} \to [N]$ with $z_i = 0$, set $y_i = 1$, and set $y_{i'} = 0$ for all $i' \neq i$. Then $w = (1, 0, \dots, 0)$, so $f_A(0) = 1$, $f_A(u) = 0$ for all $u \ge 1$, and $f_B(u) = 0$ for all $u \in [m]$; since $t$ is odd, $v_0 = 0, v_1 = 1, v_2 = 0, \dots, v_t = 1$, giving $g_n^* = 1$. Flipping $y_i$ to $0$ yields $w = 0^N$ and $g_n^* = 0$. Flipping any bit $z_{i, s}$ ($1 \le s \le \ell$) changes $z_i$ from $0$ to $a' := 2^{s-1} \ge 1$, leaving no block with address $0$, so $w[0] = 0$, $w[a] = 0$ for all $a \in [N] \setminus \{a'\}$, and $w[a'] \in \{0, 1\}$ (if $a' < N$). In all cases, since $t$ is odd, $g_n^*$ drops to $0$: if $w[a'] = 0$ or $a' \ge N$ then $v_t = 0$; if $1 \le a' \le b - 1$ and $w[a'] = 1$ then $f_A(0) = 2^{a'}$ and $f_B(2^{a'}) = 0$, so $v_t = 2^{a'}$ is even; if $mb \le a' \le mb + b - 1$ and $w[a'] = 1$ then $f_A(0) = 0, f_B(0) = 2^{a'-mb} \ge 1, f_A(2^{a'-mb}) = 0$, so $v_t = 0$; otherwise $f_A(0) = f_B(0) = 0$, so $v_t = 0$.

---

## 3. Linear-Size Simple $\vee_1^1$-OBDD Upper Bound

**Lemma 2 (Upper bound).** *For every $n \ge 1$, both $g_n^*$ and $\overline{g_n^*}$ admit simple $\vee_1^1$-OBDDs respecting the natural ordering $\pi_n$, of size at most $3n + 3$ (and at most $7n + 6$ edges), with $0$ $\vee$-nodes for $n = 1$ and exactly one root $\vee$-node (with pairwise distinct children) for every $n \ge 2$.*

*Proof.*
- **Case $n = 1$:** A single decision node labeled $x_1$ wired to $\mathrm{sink}_0, \mathrm{sink}_1$ (reversed for $\overline{g_1^*}$) has $3 \le 6$ nodes, $2 \le 13$ edges, and $0$ $\vee$-nodes.
- **Case $2 \le n < 2^{512}$:** Construct a shared deterministic parity chain on $x_2, \dots, x_n$: for each $j \in \{2, \dots, n\}$ and $a \in \{0, 1\}$, create a node $p_j^{(a)}$ labeled $x_j$ with $0$-edge to $p_{j+1}^{(a)}$ and $1$-edge to $p_{j+1}^{(1-a)}$, where $p_{n+1}^{(0)} := \mathrm{sink}_1$ and $p_{n+1}^{(1)} := \mathrm{sink}_0$. By backward induction, $p_j^{(a)}$ accepts iff $\bigoplus_{r=j}^n x_r = a$ (non-constant). For $g_n^*$, attach a single root $\vee$-node to two distinct $x_1$-nodes: $c_0$ ($0$-edge to $p_2^{(1)}$, $1$-edge to $\mathrm{sink}_0$) and $c_1$ ($0$-edge to $\mathrm{sink}_0$, $1$-edge to $p_2^{(0)}$); for $\overline{g_n^*}$, swap $p_2^{(1)}$ and $p_2^{(0)}$. On any $x$, exactly one of $c_0, c_1$ avoids immediate $\mathrm{sink}_0$ and accepts iff $\bigoplus_{j=1}^n x_j = 1$ (resp. $0$). All conditions of simplicity hold, and the size is $1 + 2 + 2 + 2(n - 1) = 2n + 3 \le 3n + 3$ (with $2 + 2(2n) = 4n + 2 \le 7n + 6$ edges).
- **Case $n \ge 2^{512}$ (so $b \ge 8$ and Lemma 1 applies):** Create $\mathrm{sink}_0$, $\mathrm{sink}_1$, a single root $\vee$-node $\rho$, and a shared deterministic parity chain $\{p_j^{(a)} : 1 \le j \le q,\; a \in \{0, 1\}\}$ on $d_1, \dots, d_q$ as above, so $p_1^{(a)}$ accepts iff $\bigoplus_{r=1}^q d_r = a$ ($2q$ nodes).

  A *valid trace* is a pair $\tau = (\mathbf{u}, \mathbf{i})$ where:
  1. $\mathbf{u} = (u_0, u_1, \dots, u_t) \in [m]^{t+1}$ has $u_0 = 0$ and is *consistent*: whenever $0 \le p, p' \le t - 1$ satisfy $p \equiv p' \pmod 2$ and $u_p = u_{p'}$, we have $u_{p+1} = u_{p'+1}$. Let $A_{\mathrm{req}}(\mathbf{u}) \subseteq [N]$ be the set of distinct bit-addresses $u_p b + s - 1$ (for even $p < t$, $1 \le s \le b$) and $mb + u_p b + s - 1$ (for odd $p < t$, $1 \le s \le b$). Note $0 \in A_{\mathrm{req}}(\mathbf{u})$ (since $u_0 = 0, t \ge 1$) and $1 \le |A_{\mathrm{req}}(\mathbf{u})| \le tb$. By consistency, each $a \in A_{\mathrm{req}}(\mathbf{u})$ receives a unique prescribed bit $\beta_a(\mathbf{u}) \in \{0, 1\}$.
  2. $\mathbf{i} = (i_a)_{a \in A_{\mathrm{req}}(\mathbf{u})} \in (\{1, \dots, N\} \cup \{\bot\})^{A_{\mathrm{req}}(\mathbf{u})}$ satisfies: (i) the finite values $\{i_a : i_a \neq \bot\}$ are pairwise distinct, and (ii) whenever $i_a = \bot$, $\beta_a(\mathbf{u}) = 0$.

  For each valid trace $\tau = (\mathbf{u}, \mathbf{i})$, construct a fresh, disjoint deterministic OBDD $D_\tau$ on $(z, y)$ respecting $\pi_n$ with entry node $s_1(\tau)$ and target exit node $s_{N+1}(\tau) := p_1^{(1 - \mathrm{lsb}(u_t))}$ (for $g_n^*$) or $s_{N+1}(\tau) := p_1^{(\mathrm{lsb}(u_t))}$ (for $\overline{g_n^*}$), built backward from $i = N$ down to $1$. For block $i$, let $F_i := \{a \in A_{\mathrm{req}}(\mathbf{u}) : i_a = \bot \text{ or } i < i_a\}$:
  - *Case A (there is a unique $a \in A_{\mathrm{req}}(\mathbf{u})$ with $i_a = i$):* Construct a chain of $\ell + 1$ decision nodes testing $z_{i,1}, \dots, z_{i,\ell}$ against the binary encoding of $a$, followed by $y_i$ against $\beta_a(\mathbf{u})$; any mismatch goes to $\mathrm{sink}_0$, and all $\ell + 1$ matches lead to $s_{i+1}(\tau)$. Set $s_i(\tau)$ to the first node of this chain.
  - *Case B (no $a \in A_{\mathrm{req}}(\mathbf{u})$ has $i_a = i$):* If $F_i = \emptyset$, set $s_i(\tau) := s_{i+1}(\tau)$ ($0$ nodes). If $F_i \neq \emptyset$, take the complete binary decision tree of depth $\ell$ on $z_{i,1}, \dots, z_{i,\ell}$ ($2^\ell - 1$ internal nodes), wire every leaf representing an integer in $F_i$ to $\mathrm{sink}_0$ and every leaf representing an integer in $[2^\ell] \setminus F_i$ to $s_{i+1}(\tau)$, and reduce bottom-up by deleting any node whose $0$- and $1$-children are identical (redirecting incoming edges to that common child). Because $1 \le |F_i| \le tb < N \le 2^\ell$ (Lemma 1(2)), both $F_i$ and $[2^\ell] \setminus F_i$ are nonempty, so at least $1$ (and at most $2^\ell - 1$) decision node survives, and every surviving node reaches both $\mathrm{sink}_0$ and $s_{i+1}(\tau)$. Set $s_i(\tau)$ to the root of this reduced tree.

  Connect the root $\vee$-node $\rho$ to $s_1(\tau)$ for every valid trace $\tau$.

  **Correctness and unambiguity:** For any input $x = (z, y, d)$ and valid trace $\tau = (\mathbf{u}, \mathbf{i})$, the unique deterministic path in $D_\tau$ reaches $s_{N+1}(\tau)$ if and only if for every $i \in \{1, \dots, N\}$: (i) if $i_a = i$ then $z_i = a$ and $y_i = \beta_a(\mathbf{u})$, and (ii) if no $i_a = i$ then $z_i \notin F_i$. Note that in (i), since finite entries of $\mathbf{i}$ are distinct, $a \notin F_i$, so $z_i = a$ automatically entails $z_i \notin F_i$. Hence (i)–(ii) hold for all $i$ iff for every $a \in A_{\mathrm{req}}(\mathbf{u})$, $z_i \neq a$ for all $i < i_a$ (all $i \in \{1, \dots, N\}$ if $i_a = \bot$), and if $i_a \neq \bot$ then $z_{i_a} = a$ and $y_{i_a} = \beta_a(\mathbf{u})$ — which (since $i_a = \bot \implies \beta_a(\mathbf{u}) = 0$) is equivalent to $i_a = i^*(a)$ and $w[a] = \beta_a(\mathbf{u})$ for all $a \in A_{\mathrm{req}}(\mathbf{u})$. By induction on $p = 0, \dots, t$, this holds iff $\mathbf{u}$ equals the unique pointer-jumping trajectory $(v_0, \dots, v_t)$ induced by $(z, y)$ AND $i_a = i^*(a)$ for every $a \in A_{\mathrm{req}}(\mathbf{u})$ (which is indeed a valid trace for every $(z, y)$: $i^*(a) = i^*(a') \neq \bot \implies a = z_{i^*(a)} = a'$, and $i^*(a) = \bot \implies w[a] = 0$). Therefore, on every input $x = (z, y, d)$, **exactly one** valid trace $\tau$ reaches $s_{N+1}(\tau)$ (all others terminate at $\mathrm{sink}_0$), and from $s_{N+1}(\tau) = p_1^{(1 - \mathrm{lsb}(v_t))}$ (resp. $p_1^{(\mathrm{lsb}(v_t))}$) the deterministic parity chain accepts iff $\mathrm{lsb}(v_t) \oplus \bigoplus_{r=1}^q d_r = 1$ (resp. $0$). Thus $G_n$ computes $g_n^*$ (and $\overline{G_n}$ computes $\overline{g_n^*}$) with at most one accepting path per input.

  **Ordering and simplicity:** Every edge inside block $i$ strictly increases the index along $(z_{i,1}, \dots, z_{i,\ell}, y_i)$; edges from block $i$ enter block $i + 1$ (or later), the parity chain on $d_1, \dots, d_q$, or $\mathrm{sink}_0$; parity edges strictly increase $j$. Thus $\pi_n$ is respected on every directed path. There is a single $\vee$-node $\rho$ (so no $\vee$–$\vee$ edges). For every $u_1 \in [m]$, the alternating trace $(0, u_1, 0, u_1, \dots, u_1)$ (using $t$ odd) with the first $|A_{\mathrm{req}}| \le 2b \le N$ indices assigned to $\mathbf{i}$ is valid, giving at least $m = 2^b \ge 2$ distinct valid traces and hence $\ge 2$ pairwise distinct children $s_1(\tau)$ of $\rho$. Because $0 \in A_{\mathrm{req}}(\mathbf{u})$, block $1$ is never skipped (either $i_a = 1$ for some $a$, or $0 \in F_1$), so $s_1(\tau)$ is always a decision node (never a sink or parity node). Every node of the parity chain reaches both sinks, and by backward induction on $i$ every decision node in $D_\tau$ reaches both $\mathrm{sink}_0$ and $s_{N+1}(\tau)$, hence both sinks; since each decision node roots a read-once OBDD, every path to a sink is realizable, so no decision node represents $\top$ or $\bot$. Finally, since $q \ge 1$ and $g_n^*$ flips with $d_1$, $\rho$ itself represents neither $\top$ nor $\bot$.

  **Size bound:** The number of valid traces is at most $m^t \cdot (N + 1)^{tb} \le 2^{tb} \cdot 2^{2tb^2} \le 2^{3tb^2}$ (by Lemma 1(2)). Each $D_\tau$ has at most $N \cdot \max(\ell + 1, 2^\ell - 1) \le N \cdot 2^\ell \le 2^{4b}$ decision nodes. By Lemma 1(3)–(4),
  $$|G_n| \;\le\; 3 + 2q + 2^{3tb^2} \cdot 2^{4b} \;\le\; 3 + 2n + 2^{b^3} \;\le\; 3n + 3,$$
  and the exact same bound holds for $|\overline{G_n}|$. Since $\rho$ has out-degree $\le 2^{3tb^2} \le n$ and every decision node has out-degree $2$, the edge count is at most $n + 2|G_n| \le 7n + 6$. $\square$

---

## 4. From Arbitrary-Ordering $k$-OBDDs to Multi-Round Pointer Jumping

**Lemma 3 (Restriction and communication simulation).** *Let $n \ge 2^{512}$ and let $k \ge 1$. Suppose a deterministic $k$-OBDD $H_n$ of size $S = |H_n|$ represents $g_n^*$ with respect to an arbitrary variable ordering $\pi'$. Then there exists a deterministic $(2k - 1)$-round communication protocol between Alice (holding $A \in [m]^{[m]}$) and Bob (holding $B \in [m]^{[m]}$) in which Alice sends messages $M_1, M_3, \dots, M_{2k-1} \in \{0, 1\}^C$, Bob sends messages $M_2, M_4, \dots, M_{2k-2} \in \{0, 1\}^C$, where $C := \lceil \log_2(S + 1) \rceil$, and Bob outputs $\mathrm{out}(B, M_1, \dots, M_{2k-1}) = \mathrm{PJ}_{t, m}(A, B)$ for every $(A, B) \in [m]^{[m]} \times [m]^{[m]}$.*

*Proof.* Order the $N = 2mb$ variables $y_1, \dots, y_N$ as $y_{j_1}, y_{j_2}, \dots, y_{j_N}$ according to their positions in $\pi'$, so $y_{j_1}$ appears earliest and $y_{j_N}$ latest. Define a partial assignment $\rho$ fixing $d_1 = \dots = d_q = 0$ and setting the $\ell$ bits of $z_{j_a}$ to encode $a - 1 \in [N]$ for every $a \in \{1, \dots, N\}$ (valid since $N \le 2^\ell$). Then $j_a \mapsto a - 1$ is a bijection $\{1, \dots, N\} \to [N]$, so $i^*(a - 1) = j_a$ and $w[a - 1] = y_{j_a}$ for every $a \in \{1, \dots, N\}$. Thus $g_n^*|_\rho$ coincides with $\mathrm{PJ}_{t, m}(A, B)$, where $A$ is encoded by $Y_A := \{y_{j_1}, \dots, y_{j_{mb}}\}$, $B$ is encoded by $Y_B := \{y_{j_{mb+1}}, \dots, y_{j_{2mb}}\}$, and every variable in $Y_A$ strictly precedes every variable in $Y_B$ in $\pi'$.

Restrict $H_n$ by $\rho$: bypass each decision node $u$ labeled by a variable fixed to $\alpha \in \{0, 1\}$ (redirecting all incoming edges, and the source if $u$ is the source, to $u$'s $\alpha$-child) and remove $u$. Since $H_n$ is a DAG, iterating this removes all fixed-variable nodes, yields at most $S$ remaining nodes, preserves the computed function $g_n^*|_\rho$, and (by transitivity of $\pi'$ inside each layer $L_p$ and of layer index $p < j$ across layers) yields a deterministic $k$-OBDD $H'$ on $Y_A \cup Y_B$ computing $\mathrm{PJ}_{t, m}(A, B)$ with layers $L_1, \dots, L_k$ all respecting $\pi'|_{Y_A \cup Y_B}$.

Assign every node $u \in V(H')$ (including all sinks) a distinct $C$-bit identifier (possible since $|V(H')| \le S < 2^C$). Simulate $H'$ on $(A, B)$ by maintaining the current node $u \in V(H')$, initially the source of $H'$, for passes $p = 1, \dots, k$:
1. *(Round $2p - 1$, Alice speaks):* While $u \in L_p$ is labeled by a variable in $Y_A$, Alice replaces $u$ by its outgoing neighbor consistent with $A$. (If $u$ is already in $L_p$ labeled by $Y_B$, in some $L_j$ with $j > p$, or a sink, she takes $0$ steps.) She sends the $C$-bit ID of the resulting node $u'$ to Bob as $M_{2p-1}$.
2. *(Bob's step):* Because all variables of $Y_A$ precede all variables of $Y_B$ in $\pi'|_{Y_A \cup Y_B}$, if $u' \in L_p$ then $u'$ is labeled by $Y_B$ and no edge within $L_p$ leads from a $Y_B$-node to a $Y_A$-node. Starting from $u := u'$, while $u \in L_p$ (necessarily labeled by $Y_B$), Bob replaces $u$ by its outgoing neighbor consistent with $B$, stopping at a node $u''$ that is either in some $L_j$ with $j > p$ or a sink. If $p < k$, Bob sends the $C$-bit ID of $u''$ to Alice as $M_{2p}$ (Round $2p$) and the next pass begins at $u := u''$. If $p = k$, there is no layer $j > k$, so $u''$ is a sink and Bob outputs its label.

By induction on $p$, every message holds a node on the unique computation path of $(A, B)$ in $H'$, and after pass $p$ we have $u'' \in \bigcup_{j > p} L_j \cup \{\text{sinks}\}$. Hence after pass $k$ Bob outputs the exact label of the sink reached by $(A, B)$ in $H'$, namely $\mathrm{PJ}_{t, m}(A, B)$. $\square$

---

## 5. Self-Contained Lower Bound for Multi-Round $\mathrm{PJ}_{t, m}$

Recall standard notation for discrete random variables (logarithms base $2$, with $0 \log_2 0 := 0$): Shannon entropy $H(X) := -\sum_x P(x) \log_2 P(x)$, Kullback–Leibler divergence $D_{\mathrm{KL}}(P \,\|\, Q) := \sum_x P(x) \log_2 \frac{P(x)}{Q(x)}$, mutual information $I(X; Y) := H(X) - H(X \mid Y) = H(Y) - H(Y \mid X)$, and total variation distance $\|P - Q\|_{\mathrm{TV}} := \frac{1}{2}\sum_x |P(x) - Q(x)| \in [0, 1]$. For any two distributions $P, Q$ on a finite set $\Omega$: (i) $|P(E) - Q(E)| \le \|P - Q\|_{\mathrm{TV}}$ for every $E \subseteq \Omega$, (ii) $\sum_x d(x)(P(x) - Q(x)) \le \|P - Q\|_{\mathrm{TV}}$ for every function $d : \Omega \to [0, 1]$ (since $\sum_x d(x)(P(x)-Q(x)) \le \sum_{x : P(x) > Q(x)} (P(x)-Q(x)) = \|P - Q\|_{\mathrm{TV}}$), and (iii) by Pinsker's inequality, $\|P - Q\|_{\mathrm{TV}} \le \sqrt{\frac{\ln 2}{2} D_{\mathrm{KL}}(P \,\|\, Q)} \le \sqrt{\frac{1}{2} D_{\mathrm{KL}}(P \,\|\, Q)}$ (since $\ln 2 < 1$). Write $U$ for the uniform distribution on $[m]$ and $\mathcal{L}(Z \mid W = w)$ for the conditional law of $Z$ given $W = w$ (whenever $\Pr[W = w] > 0$). Note that for any distribution $P$ on $[m]$, $D_{\mathrm{KL}}(P \,\|\, U) = \log_2 m - H(P)$.

**Lemma 4 (Round-limited pointer-jumping lower bound).** *Let $m \ge 2$ be even, $r \ge 1$ be odd, $t$ be odd with $r + 2 \le t < m$, and $C \ge 1$. For any deterministic $r$-round protocol (Alice starts, each message in $\{0, 1\}^C$, Bob outputs $\mathrm{out}(B, M_1, \dots, M_r) \in \{0, 1\}$), if $(A, B)$ is drawn uniformly at random from $[m]^{[m]} \times [m]^{[m]}$, then*
$$\Pr_{A, B}\bigl[\mathrm{out}(B, M_1, \dots, M_r) = \mathrm{PJ}_{t, m}(A, B)\bigr] \;\le\; \frac{1}{2} + \frac{t^3}{4m} + t \sqrt{\frac{r C}{2m}}.$$

*Proof.* Pad the protocol with trivial constant $0$-bit messages $M_{r+1} = \dots = M_{t-1} := \emptyset$ (each ranging over a $1$-element set). For $0 \le j \le t - 1$, let $\Pi_j := (M_1, \dots, M_j)$ (so $\Pi_0 := \emptyset$ and $\Pi_j$ takes at most $2^{\min(j, r) \cdot C}$ values, and $\Pi_{t-1} = (\Pi_r, \emptyset, \dots, \emptyset)$ carries the same information as $\Pi_r$). Let $V_0 := 0$ and $V_{j+1} := A(V_j)$ if $j$ is even, $V_{j+1} := B(V_j)$ if $j$ is odd; write $\mathbf{V}_{\le j} := (V_1, \dots, V_j)$ ($\mathbf{V}_{\le 0} := \emptyset$). Define $P_j := B$ if $j$ is even and $P_j := A$ if $j$ is odd, and set
$$\varepsilon_j := \mathbb{E}\Bigl[\bigl\|\mathcal{L}(V_{j+1} \mid P_j, \Pi_j, \mathbf{V}_{\le j}) - U\bigr\|_{\mathrm{TV}}\Bigr] \qquad (0 \le j \le t - 1).$$

*Base cases $j = 0, 1$:* Since $A$ and $B$ are independent and uniform, $\mathcal{L}(V_1 \mid B = \beta) = \mathcal{L}(A(0)) = U$ for every $\beta$, so $\varepsilon_0 = 0$. For $j = 1$, $M_1 = M_1(A)$ and $V_1 = A(0)$ are functions of $A$ alone, so $\mathcal{L}(V_2 \mid A = \alpha, M_1 = m_1, V_1 = u_1) = \mathcal{L}(B(u_1)) = U$ for every $(\alpha, m_1, u_1)$ with positive probability, giving $\varepsilon_1 = 0$.

*Inductive step ($2 \le j \le t - 1$):* Write $s := \lfloor j / 2 \rfloor \ge 1$. We prove
$$\varepsilon_j \;\le\; \varepsilon_{j-1} + \frac{s^2}{m} + \sqrt{\frac{r C}{2m}}.$$
Recall the combinatorial rectangle property of deterministic protocols: by induction on $\ell \in \{0, \dots, t - 1\}$, each event $\{\Pi_\ell = \pi_\ell\}$ factors as $R_A(\pi_\ell) \times R_B(\pi_\ell) \subseteq [m]^{[m]} \times [m]^{[m]}$; for odd $\ell$, $M_\ell$ is a function of $(A, \Pi_{\ell-1})$ (or constant for $\ell > r$), so $R_B(\pi_\ell) = R_B(\pi_{\ell-1})$; for even $\ell$, $M_\ell$ is a function of $(B, \Pi_{\ell-1})$ (or constant for $\ell > r$), so $R_A(\pi_\ell) = R_A(\pi_{\ell-1})$.

Consider first the case **$j = 2s + 1$ odd** (so $P_j = A$, $V_{j+1} = B(V_j)$, $P_{j-1} = B$; empty products below equal $1$).
1. *Conditional-law decoupling:* Fix any $(\alpha, \pi_j, u_{\le j})$ of positive probability, writing $\pi_j = (\pi_{j-1}, m_j)$, $u_{\le j} = (\mathbf{u}, u_j)$ with $\mathbf{u} = (u_1, \dots, u_{2s})$, and $u_0 := 0$. Define
   $$\mathcal{A}(\pi_{j-1}, \mathbf{u}) := \{\tilde\alpha \in R_A(\pi_{j-1}) : \tilde\alpha(u_{2i}) = u_{2i+1} \;\forall 0 \le i < s\},$$
   $$\mathcal{B}(\pi_{j-1}, \mathbf{u}) := \{\tilde\beta \in R_B(\pi_{j-1}) : \tilde\beta(u_{2i+1}) = u_{2i+2} \;\forall 0 \le i < s\}.$$
   Then $\{\Pi_{j-1} = \pi_{j-1},\; \mathbf{V}_{\le j-1} = \mathbf{u}\} = \mathcal{A}(\pi_{j-1}, \mathbf{u}) \times \mathcal{B}(\pi_{j-1}, \mathbf{u})$. Since $R_B(\pi_j) = R_B(\pi_{j-1})$ and the remaining constraint in $\{\mathbf{V}_{\le j} = (\mathbf{u}, u_j)\}$ is $\tilde\alpha(u_{2s}) = u_{2s+1}$ (on $A$ alone), we have
   $$\{A = \alpha,\; \Pi_j = \pi_j,\; \mathbf{V}_{\le j} = (\mathbf{u}, u_j)\} = \{\alpha\} \times \mathcal{B}(\pi_{j-1}, \mathbf{u})$$
   (since $\alpha$ satisfies all $A$-constraints by positivity of probability). Because $(A, B)$ is uniform, the conditional law of $B$ on both events is $\mathrm{Unif}(\mathcal{B}(\pi_{j-1}, \mathbf{u}))$. Hence, setting $d(w; u) := \|\mathcal{L}(B(u) \mid (\Pi_{j-1}, \mathbf{V}_{\le j-1}) = w) - U\|_{\mathrm{TV}} \in [0, 1]$ for every $w = (\pi_{j-1}, \mathbf{u})$ with $\Pr[w] > 0$ and every $u \in [m]$, we get $\mathcal{L}(V_{j+1} \mid A = \alpha, \Pi_j = \pi_j, \mathbf{V}_{\le j} = (\mathbf{u}, u_j)) = \mathcal{L}(B(u_j) \mid (\Pi_{j-1}, \mathbf{V}_{\le j-1}) = (\pi_{j-1}, \mathbf{u}))$, independent of $\alpha$ and $m_j$. Therefore
   $$\varepsilon_j = \mathbb{E}\bigl[d(\Pi_{j-1}, \mathbf{V}_{\le j-1}; V_j)\bigr].$$

2. *Replacing $V_j$ by a uniform vertex:* For every $w = (\pi_{j-1}, \mathbf{u})$ with $\Pr[w] > 0$, property (ii) of TV distance gives
   $$\sum_{u \in [m]} \Pr[V_j = u \mid w]\, d(w; u) \;\le\; \frac{1}{m} \sum_{u \in [m]} d(w; u) + \bigl\|\mathcal{L}(V_j \mid w) - U\bigr\|_{\mathrm{TV}}.$$
   By the law of total probability and convexity of $\|\cdot\|_{\mathrm{TV}}$ (triangle inequality), $\|\mathcal{L}(V_j \mid w) - U\|_{\mathrm{TV}} = \|\mathbb{E}_{B \mid w}[\mathcal{L}(V_j \mid B, w) - U]\|_{\mathrm{TV}} \le \mathbb{E}_{B \mid w}[\|\mathcal{L}(V_j \mid B, w) - U\|_{\mathrm{TV}}]$. Averaging over $w$ gives
   $$\varepsilon_j \;\le\; \varepsilon_{j-1} + \mathbb{E}_{w = (\Pi_{j-1}, \mathbf{V}_{\le j-1})}\!\left[\frac{1}{m} \sum_{u \in [m]} d(w; u)\right].$$

3. *Separating collision-free ("good") prefixes:* Call $\mathbf{u} = (u_1, \dots, u_{2s}) \in [m]^{2s}$ *good* if $(u_0, u_2, \dots, u_{2s-2})$ are pairwise distinct (with $u_0 = 0$) and $(u_1, u_3, \dots, u_{2s-1})$ are pairwise distinct (leaving $u_{2s}$ unconstrained). For every good $\mathbf{u}$, the event $E_{\mathbf{u}} := \{\mathbf{V}_{\le j-1} = \mathbf{u}\}$ fixes $s$ distinct coordinates of $A$ and $s$ distinct coordinates $S_B(\mathbf{u}) := \{u_1, u_3, \dots, u_{2s-1}\}$ of $B$, so $\Pr[E_{\mathbf{u}}] = m^{-2s} > 0$, and conditioned on $E_{\mathbf{u}}$ the remaining $m - s$ coordinates $B|_{T_B}$ (where $T_B := [m] \setminus S_B(\mathbf{u})$) are i.i.d. uniform on $[m]$. The number of good tuples is $\bigl[\prod_{a=1}^{s-1}(m-a)\bigr] \bigl[\prod_{a=0}^{s-1}(m-a)\bigr] \cdot m = \bigl[\prod_{a=0}^{s-1}(m-a)\bigr]^2$, so using $\prod_a (1 - x_a) \ge 1 - \sum_a x_a$ (for $x_a \in [0, 1]$),
   $$\Pr[\mathbf{V}_{\le j-1} \text{ is not good}] = 1 - \prod_{a=0}^{s-1}\!\left(1 - \frac{a}{m}\right)^2 \;\le\; \frac{2}{m} \sum_{a=0}^{s-1} a = \frac{s(s - 1)}{m}.$$
   Since $d(w; u) \le 1$ for all $(w, u)$, splitting into non-good vs. good $\mathbf{u}$ (with $\Pr[E_{\mathbf{u}}] > 0$) and $u \in S_B(\mathbf{u})$ vs. $u \in T_B$ gives
   $$\varepsilon_j \;\le\; \varepsilon_{j-1} + \frac{s(s - 1)}{m} + \frac{s}{m} + \sum_{\mathbf{u} \text{ good}} \Pr[E_{\mathbf{u}}]\, \mathbb{E}_{\pi_{j-1} \mid E_{\mathbf{u}}}\!\left[\frac{1}{m} \sum_{u \in T_B} d(\pi_{j-1}, \mathbf{u}; u)\right].$$

4. *Pinsker, Jensen, and subadditivity on each fixed good $\mathbf{u}$:* Fix a good $\mathbf{u}$ and write $T_B = [m] \setminus S_B(\mathbf{u})$ ($|T_B| = m - s \ge 1$ since $s < t < m$). For each $\pi_{j-1}$ with $\Pr[\Pi_{j-1} = \pi_{j-1} \mid E_{\mathbf{u}}] > 0$, Pinsker's inequality and Jensen's inequality (concavity of $\sqrt{\cdot}$) give
   $$\frac{1}{m} \sum_{u \in T_B} d(\pi_{j-1}, \mathbf{u}; u) = \frac{m - s}{m} \cdot \frac{1}{m - s} \sum_{u \in T_B} d(\pi_{j-1}, \mathbf{u}; u) \;\le\; \frac{m - s}{m} \sqrt{\frac{1}{2(m - s)} \sum_{u \in T_B} D_{\mathrm{KL}}\bigl(\mathcal{L}(B(u) \mid \Pi_{j-1} = \pi_{j-1}, E_{\mathbf{u}}) \,\|\, U\bigr)}$$
   $$\le\; \sqrt{\frac{1}{2m} \sum_{u \in T_B} \bigl(\log_2 m - H(B(u) \mid \Pi_{j-1} = \pi_{j-1}, E_{\mathbf{u}})\bigr)},$$
   using $\frac{m-s}{m} \cdot \frac{1}{\sqrt{m-s}} = \sqrt{\frac{m-s}{m^2}} \le \sqrt{\frac{1}{m}}$. Taking $\mathbb{E}_{\pi_{j-1} \mid E_{\mathbf{u}}}$ and applying Jensen's inequality again yields
   $$\mathbb{E}_{\pi_{j-1} \mid E_{\mathbf{u}}}\!\left[\frac{1}{m} \sum_{u \in T_B} d(\pi_{j-1}, \mathbf{u}; u)\right] \;\le\; \sqrt{\frac{1}{2m} \sum_{u \in T_B} \bigl(\log_2 m - H(B(u) \mid \Pi_{j-1}, E_{\mathbf{u}})\bigr)}.$$
   Because $\mathcal{L}(B|_{T_B} \mid E_{\mathbf{u}}) = U^{\otimes(m-s)}$, we have $\sum_{u \in T_B} \log_2 m = H(B|_{T_B} \mid E_{\mathbf{u}})$. By subadditivity of conditional entropy ($H(B|_{T_B} \mid \Pi_{j-1}, E_{\mathbf{u}}) \le \sum_{u \in T_B} H(B(u) \mid \Pi_{j-1}, E_{\mathbf{u}})$),
   $$\sum_{u \in T_B} \bigl(\log_2 m - H(B(u) \mid \Pi_{j-1}, E_{\mathbf{u}})\bigr) \;\le\; H(B|_{T_B} \mid E_{\mathbf{u}}) - H(B|_{T_B} \mid \Pi_{j-1}, E_{\mathbf{u}}) = I(B|_{T_B}; \Pi_{j-1} \mid E_{\mathbf{u}}) \;\le\; H(\Pi_{j-1} \mid E_{\mathbf{u}}) \;\le\; r C.$$
   Hence every good $\mathbf{u}$ has conditional expectation at most $\sqrt{r C / (2m)}$. Since $\sum_{\mathbf{u} \text{ good}} \Pr[E_{\mathbf{u}}] \le 1$ and $\frac{s(s-1)}{m} + \frac{s}{m} = \frac{s^2}{m}$, the inductive claim follows for odd $j$.

Now consider the symmetric case **$j = 2s$ even** ($s \ge 1$; so $P_j = B$, $V_{j+1} = A(V_j)$, $P_{j-1} = A$). Swap the roles of $A$ and $B$: $R_A(\pi_j) = R_A(\pi_{j-1})$, and for $\mathbf{u} = (u_1, \dots, u_{2s-1})$ (with $u_0 = 0$), $\{\mathbf{V}_{\le j-1} = \mathbf{u}\}$ constrains $s$ entries $A(u_{2i}) = u_{2i+1}$ ($0 \le i < s$) and $s - 1$ entries $B(u_{2i+1}) = u_{2i+2}$ ($0 \le i < s - 1$), while $\{\mathbf{V}_{\le j} = (\mathbf{u}, u_{2s})\}$ adds only $B(u_{2s-1}) = u_{2s}$ (on $B$ alone). Thus $\{B = \beta, \Pi_j = \pi_j, \mathbf{V}_{\le j} = (\mathbf{u}, u_{2s})\} = \mathcal{A}(\pi_{j-1}, \mathbf{u}) \times \{\beta\}$, giving the exact same decoupling and Step 2 bound. Calling $\mathbf{u}$ *good* when $(u_0, u_2, \dots, u_{2s-2})$ are pairwise distinct and $(u_1, u_3, \dots, u_{2s-3})$ are pairwise distinct (leaving $u_{2s-1}$ unconstrained), each good $\mathbf{u}$ has $\Pr[E_{\mathbf{u}}] = m^{-(2s-1)}$, leaving $A|_{T_A}$ (for $T_A := [m] \setminus S_A(\mathbf{u})$, $S_A(\mathbf{u}) := \{u_0, u_2, \dots, u_{2s-2}\}$, $|S_A(\mathbf{u})| = s$) distributed as $U^{\otimes(m-s)}$, and the number of good tuples is $\bigl[\prod_{a=1}^{s-1}(m-a)\bigr]\bigl[\prod_{a=0}^{s-2}(m-a)\bigr] \cdot m$, so
$$\Pr[\mathbf{V}_{\le j-1} \text{ is not good}] = 1 - \prod_{a=0}^{s-1}\!\left(1 - \frac{a}{m}\right) \prod_{a=0}^{s-2}\!\left(1 - \frac{a}{m}\right) \;\le\; \frac{s(s - 1) + (s - 1)(s - 2)}{2m} = \frac{(s - 1)^2}{m}.$$
Adding $\frac{|S_A(\mathbf{u})|}{m} = \frac{s}{m}$ yields $\frac{(s-1)^2 + s}{m} = \frac{s^2 - s + 1}{m} \le \frac{s^2}{m}$ (since $s \ge 1$). Step 4 applies verbatim with $(A, T_A)$ in place of $(B, T_B)$, completing the induction for all $2 \le j \le t - 1$.

*Conclusion:* Telescoping from $\varepsilon_1 = 0$ to $j = t - 1$, using $\lfloor j/2 \rfloor \le t/2$ for all $j \le t - 1$, gives
$$\varepsilon_{t-1} \;\le\; \sum_{j=2}^{t-1} \left(\frac{\lfloor j/2 \rfloor^2}{m} + \sqrt{\frac{r C}{2m}}\right) \;\le\; (t - 2) \left(\frac{t^2}{4m} + \sqrt{\frac{r C}{2m}}\right) \;\le\; \frac{t^3}{4m} + t \sqrt{\frac{r C}{2m}}.$$
Since $t$ is odd and $t \ge r + 2$, $j := t - 1$ is even, $P_{t-1} = B$, and $\Pi_{t-1} = (\Pi_r, \emptyset, \dots, \emptyset)$ determines $\Pi_r$. For every tuple $z = (\beta, \pi_{t-1}, u_{\le t-1})$ of positive probability, let $\hat y(z) := \mathrm{out}(\beta, \pi_r) \in \{0, 1\}$ and $E_z := \{v \in [m] : \mathrm{lsb}(v) = \hat y(z)\}$. Since $m$ is even, $U(E_z) = \frac{1}{2}$, so by property (i) of TV distance,
$$\Pr[\mathrm{out}(B, \Pi_r) = \mathrm{lsb}(V_t) \mid (B, \Pi_{t-1}, \mathbf{V}_{\le t-1}) = z] \;\le\; \frac{1}{2} + \bigl\|\mathcal{L}(V_t \mid (B, \Pi_{t-1}, \mathbf{V}_{\le t-1}) = z) - U\bigr\|_{\mathrm{TV}}.$$
Taking expectation over $(B, \Pi_{t-1}, \mathbf{V}_{\le t-1})$ yields $\Pr[\mathrm{out}(B, \Pi_r) = \mathrm{PJ}_{t, m}(A, B)] \le \frac{1}{2} + \varepsilon_{t-1} \le \frac{1}{2} + \frac{t^3}{4m} + t\sqrt{\frac{r C}{2m}}$. $\square$

---

## 6. Proof of Theorem 1

Part (1) is Lemma 2 (together with the essentiality check at the end of §2).

For Part (2), fix any constant integer $k \ge 1$ and any $n \ge 2^{(\max(16k, 16))^3}$. Then $n \ge 2^{4096} > 2^{512}$ and $b = \lfloor (\log_2 n)^{1/3} \rfloor \ge \max(16k, 16)$. By Lemma 1, $m = 2^b$ is even, $t = 2\lfloor b/16 \rfloor + 1$ is odd, and $2k + 1 \le t \le b/4 < m$. Suppose $H_n$ is a deterministic $k$-OBDD of size $S$ representing $g_n^*$ under some variable ordering $\pi'$. By Lemma 3, there is a deterministic $r$-round protocol (with $r := 2k - 1$ odd, so $r + 2 = 2k + 1 \le t < m$, and $C := \lceil \log_2(S + 1) \rceil \ge 1$) computing $\mathrm{PJ}_{t, m}(A, B)$ with probability $1$. Applying Lemma 4 gives
$$1 \;\le\; \frac{1}{2} + \frac{t^3}{4m} + t \sqrt{\frac{r C}{2m}}, \qquad\text{so}\qquad \frac{t^3}{4m} + t \sqrt{\frac{r C}{2m}} \;\ge\; \frac{1}{2}.$$
Since $t \le b/4$ and $b \ge 16$, we have $4t^3 \le b^3 / 16 \le 2^b = m$ (at $b = 16$, $16^3 / 16 = 256 \le 65536 = 2^{16}$, and $(b+1)^3 / b^3 \le (17/16)^3 < 2$ for $b \ge 16$), so $\frac{t^3}{4m} \le \frac{t^3}{m} \le \frac{1}{4}$. Therefore $t \sqrt{\frac{r C}{2m}} \ge \frac{1}{4}$, and squaring gives
$$C \;\ge\; \frac{m}{8 r t^2} \;>\; \frac{2^b}{8 (2k) (b/4)^2} \;=\; \frac{2^b}{k b^2}$$
(using $r = 2k - 1 < 2k$ and $t \le b/4$). Since $C = \lceil \log_2(S + 1) \rceil < \log_2(S + 1) + 1$, it follows that $S > 2^{C - 1} - 1 > 2^{2^b / (k b^2) - 1} - 1$.

To see explicitly that $g^* \notin \mathcal{P}(k\text{-OBDD})$, suppose for contradiction that $S \le n^c$ for some constant integer $c \ge 1$ and arbitrarily large $n$. Pick $n \ge 2^{(64 + 16k + 2c)^3}$, so $b \ge 64 + 16k + 2c$. Then $\log_2 n < (b + 1)^3 < 2b^3$ (since $(9/8)^3 = 729/512 < 2$) and $\log_2 n \ge 64^3 > 2$, so
$$C = \lceil \log_2(S + 1) \rceil \le \log_2(n^c + 1) + 1 \le c \log_2 n + 2 \le 2 c \log_2 n < 4 c b^3,$$
giving $2^b < 4 k c b^5$ (in fact $2^b < 128 k c b^5$). On the other hand, writing $2^b = 2^{b/2} \cdot 2^{b/2}$:
- $2^{b/2} > b^5$ for all $b \ge 64$ (at $b = 64$, $2^{32} > 2^{30} = 64^5$, and $(b+1)^5 / b^5 \le (65/64)^5 < \sqrt{2}$ since $65^{10} < 2 \cdot 64^{10}$); and
- $2^{b/2} \ge 2^{32} \cdot 2^{8k} \cdot 2^c > 128 k c$ for all $k, c \ge 1$ (since $2^{8k} > 128k$ and $2^c \ge c$ by induction).

Multiplying gives $2^b > 128 k c b^5 > 4 k c b^5$, a contradiction. Thus $g^* \notin \mathcal{P}(k\text{-OBDD})$ for every constant $k \ge 1$. Together with Bollig–Buttkus Lemma 13 (`lem:kOBDDtransform`, `ms.tex` L1874–1878 & Appendix F, L2190–2259: every size-$S$ $k$-OBDD transforms into an equivalent size-$O(S^{2k-1})$ $\vee_1^1$-OBDD respecting the same ordering), this proves $\mathcal{P}(k\text{-OBDD}) \subsetneq \bigcup_{j \ge 1} \mathcal{P}(j\text{-OBDD}) \subsetneq \mathcal{P}(\vee_1^1\text{-OBDD})$. $\square$

---

## 7. Exact Mechanical Verification

The standalone, zero-float, zero-division (`0 float`, `0 ast.Div`, `0 float_calls`) script `targets/bollig-1802.04544-kobdd-vs-u1obdd/verify.py` is executed via:

```bash
.venv/bin/python -B -W error -u targets/bollig-1802.04544-kobdd-vs-u1obdd/verify.py
```

It verifies:
1. **`[1/4]` Simple $\vee_1^1$-OBDD construction, unambiguity, ordering, size, and essentiality:** Exact construction of $G$ and $\overline{G}$ for $(b, t, q) = (1, 1, 1)$ ($9$ branches, $61$ nodes, exhaustive over all $2^{13} = 8{,}192$ inputs), $(1, 3, 1)$ ($185$ branches, $1{,}865$ nodes, exhaustive over all $8{,}192$ inputs), and $(2, 1, 2)$ ($1{,}025$ branches, $64{,}599$ nodes, $82$ variables, $2{,}000$ deterministic tests including forced address collisions and missing addresses), confirming exact accepting-path count $\in \{0, 1\}$ equal to $g^*$ and $\overline{g^*}$, all four `simple` conditions and strict $\pi$-ordering on every edge (via reverse BFS to both sinks), exact essentiality witnesses for every variable across $6$ parameter triples $(b, t, q) \in \{(1,1,1), (1,3,2), (2,1,1), (2,3,2), (3,1,1), (3,5,1)\}$, and exhaustive verification of the small-$n$ parity $\vee_1^1$-OBDDs of size $2n + 3$ for $n = 2, \dots, 6$.
2. **`[2/4]` Restriction and $k$-OBDD simulation:** Address-hardwiring restriction across $50$ random orderings $\pi'$ on $(b=1, t=3, q=2)$ (all $16$ inputs $(A, B)$ each), plus the $k$-OBDD $\to$ $(2k-1)$-round protocol simulation across $60$ random layered $k$-OBDDs ($k \in \{1, 2, 3\}$, including early sinks, layer-skipping, multiple sinks, and sources in layers $> 1$, all $64$ inputs each).
3. **`[3/4]` Exact `Lemma 4` combinatorial identities:** Exact good-tuple probability counts vs. closed-form products and upper bounds for $m \in \{2, 3\}$ using `fractions.Fraction`, and exact verification of the rectangle/conditional-law decoupling identity and $\varepsilon_0 = \varepsilon_1 = 0$ across $20$ random deterministic $3$-round protocols on $m = 2, t = 5$.
4. **`[4/4]` Exact integer inequalities:** Verification of $65^{10} < 2 \cdot 64^{10}$, $2^{32} > 64^5$, $9^3 < 2 \cdot 8^3$, and every inequality of Lemma 1 and §6 for all $b \in \{8, \dots, 249\}$ and $k, c \in \{1, \dots, 24\}$.

---

## 8. Dependencies, Scope, and What Remains Open

- **External results used:** (1) Bollig–Buttkus (`arXiv:1802.04544v1`, Lemma 13 / `lem:kOBDDtransform`, Appendix F) for the inclusion $\mathcal{P}(k\text{-OBDD}) \subseteq \mathcal{P}(\vee_1^1\text{-OBDD})$ (and Theorem 1 / `thm:transformation_into_sdd` for Corollary 2 only); (2) standard Pinsker's inequality, Jensen's inequality, and subadditivity of discrete Shannon entropy (e.g., Cover and Thomas, *Elements of Information Theory*, 2nd ed., Ch. 2 & Lemma 11.6.1).
- **Exact model conventions:** Following Bollig–Buttkus (`ms.tex` L519–521, L589–595, L2239–2258), the single root $\vee$-node has unbounded (polynomial) fan-out and all $k$ layers of a $k$-OBDD share the same variable ordering $\pi'$. (If the root $\vee$-node were restricted to out-degree $2$, even the paper's own inclusion Lemma 13 would fail; a binary tree of $\vee$-nodes of polynomial size is equivalent to a single root $\vee$-node of polynomial fan-out.)
- **Bonus observation (not part of the open question):** The same proof of Part (2) rules out $\mathrm{poly}(n)$-size $k(n)$-OBDDs for any $1 \le k(n) \le \lfloor b / 16 \rfloor$ (where $b = \lfloor (\log_2 n)^{1/3} \rfloor$, since $t = 2\lfloor b/16 \rfloor + 1 \ge 2k(n) + 1$ and $2^b / (k(n) b^2) \ge 16 \cdot 2^b / b^3 \gg \log_2 n$).
- **Separate open problem NOT touched here:** The second open question in Bollig–Buttkus (`ms.tex` L1930–1943) — whether general $\mathcal{P}(\vee_1\text{-OBDD})$ (allowing arbitrarily many $\vee$-nodes) is closed under negation, separating structured $d$-DNNFs from SDDs — is not addressed by this proof. Likewise, whether $\mathcal{P}(k\text{-OBDD}) \subsetneq \mathcal{P}(\vee_1^1\text{-OBDD})$ admits a **truly exponential** ($2^{\Omega(n^\varepsilon)}$) rather than superpolynomial ($2^{\Omega_k(2^{(\log n)^{1/3}} / (\log n)^{2/3})}$) size gap, or holds against $k$-IBDDs (different orderings per layer), is not claimed here.
