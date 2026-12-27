# Symmetric Reusable $r$-Copy Replication-vs-Communication Tradeoff for Hypercube SpMV

- **Source problem:** Giovanni Manzini, *Lower bounds for sparse matrix vector multiplication on hypercubic networks*, *Discrete Mathematics and Theoretical Computer Science* **2** (1998), pp. 35–47 (`doi:10.46298/dmtcs.249`; `Zbl 0947.68070`; `hal-00958901v1`; §5 Concluding Remarks, printed pp. 45–46 / PDF pp. 11–12).
- **Verdict:** **PROVED** (sharp replication-vs-communication phase transition for symmetric reusable $r$-copy hypercube SpMV: **NO** — $\Omega((n/p)\log p)$ persists — for all $r = O(1)$ and all $\Omega(\log p) \le r \le p - \Omega(\log p)$; **YES** — tightly $\Theta((p-r)n/p)$ on 1-port weak hypercube — for all $r = p - o(\log p)$; plus asymmetric single-shot `YES` at $r = d_0$ and $K$-periodic memoryless lower bound for $A \sim \mathcal{M}_3$, $d_3 = 20$; explicit residual sharpenings in §6).

*(Non-peer-reviewed research proof; mechanized checks are in pure-integer `verify.py`, not Lean 4.)*

---

## 1. Model and Exact Problem Statement

Let $Q_d$ be the $d$-dimensional hypercube on $p = 2^d$ processors labeled $\{0, 1\}^d$, with standard basis vectors $e_1, \dots, e_d$ (coordinate bit-flips). Following Manzini (1998, §1 p. 35, §3 p. 40, §5 p. 45), we measure **communication time** $T = T_{\mathrm{comm}}$: the number of packet-routing steps, ignoring local computation cost (including local computation cost is flagged by Manzini on p. 45 as a separate extension). In the **1-port weak hypercube** model (Manzini 1998, p. 36), at each step every processor performs bounded local computation or sends at most one bounded-length packet (carrying one real number) to an adjacent processor; thus at most $p$ packet traversals occur per step across all links of $Q_d$. (In **full-duplex** 1-port mode, an edge $(u, v)$ may carry one packet in each direction in the same step; in **half-duplex** 1-port mode, at most one direction per step. Every lower bound below holds identically in both modes; upper bounds note both factors, and full-duplex vs. half-duplex for all-port mode.) Because a $p$-processor weak hypercube simulates any $\Theta(p)$-processor butterfly, cube-connected cycles (CCC), mesh of trees, or shuffle-exchange network with constant slowdown (Manzini 1998, p. 36), all lower bounds extend directly to those networks.

**Open problem (Manzini 1998, §5, printed pp. 45–46, verbatim):**
> *"Another interesting open problem is whether we can break the $\Omega((n/p)\log p)$ lower bound by allowing processors to contain multiple copies of the components of $\mathbf{x}$. To be fair, our algorithm should produce multiple copies of the components of $\mathbf{y}$ so that it can be used to compute sequences of the kind $\mathbf{x}^{(k+1)} = A\mathbf{x}^{(k)}$."*

**Formalization of reusable $r$-copy SpMV.** Fix $n \ge 2p$ and $1 \le r \le p$. A **balanced symmetric $r$-copy layout** assigns to each index $i \in \{1, \dots, n\}$ a set $S_i \subseteq V(Q_d)$ of exactly $r$ distinct processors such that each processor $u \in V(Q_d)$ stores $P_u := \{i \in \{1, \dots, n\} : u \in S_i\}$ of size $|P_u| \in \{\lfloor rn/p \rfloor, \lceil rn/p \rceil\}$. (Note that requiring the same layout for $\mathbf{x}$ and $\mathbf{y}$ directly generalizes Manzini's Theorem 4.6 condition $F_x \equiv F_y$ for iterating $\mathbf{x}^{(k+1)} = A\mathbf{x}^{(k)}$.)

We prove lower bounds for arbitrary **$\mathbb{R}$-linear algorithms**: every packet transmitted during the execution is an arbitrary $\mathbb{R}$-linear combination of the initial input coordinates $\mathbf{x} = (x_1, \dots, x_n)$, and the algorithm may have complete advance knowledge of $A$ and $(S_i)$. This strictly generalizes Manzini's partial-sum model (p. 41, where a partial sum $p_j$ may be used only for computing $y_j$). Also, following Manzini (p. 36), nonzero entries of $A$ are generic real numbers (taken algebraically independent over $\mathbb{Q}$).

Throughout, for a directed graph $G$ on $[n]$ and $U \subseteq [n]$, $\mathrm{Adj}_G(U) := \{v \in [n] : \exists u \in U,\; (u, v) \in E(G)\}$. For an $n \times n$ matrix $A$, $G(A)$ has directed edge $(i, j)$ iff $a_{ji} \neq 0$ (so $y_j$ depends on $x_i$), and $G(A^T)$ has directed edge $(j, i)$ iff $a_{ji} \neq 0$ (so $\mathrm{Adj}_{G(A^T)}(U)$ is the set of column indices appearing in rows $U$).

---

## 2. Vertex Expansion and Generic Cut-Rank

### Lemma 1 (Existence of a Sparse $\frac{1}{2}$-Vertex-Expander, $d_0 = 16$)
Call a digraph $G$ on $[n]$ a **$\frac{1}{2}$-vertex-expander** if $|\mathrm{Adj}_G(U) \setminus U| > \frac{1}{2}|U|$ for every $U \subseteq [n]$ with $1 \le |U| \le \lfloor n/2 \rfloor$. For every $n \ge 2$ and $d_0 = 16$, let $\pi_1, \dots, \pi_{d_0} \in S_n$ be independent uniform permutations, and let $A$ be an $n \times n$ matrix whose support is $\bigcup_{a=1}^{d_0} \{(\pi_a(i), i) : i \in [n]\}$ (at most $d_0 n$ nonzeros) with algebraically independent real entries over $\mathbb{Q}$. Then **both** $G(A)$ and $G(A^T)$ are $\frac{1}{2}$-vertex-expanders with probability at least $1 - \frac{2}{3} = \frac{1}{3}$ (and $1 - O(n^{-15})$ as $n \to \infty$).

**Proof.** Fix $s \in \{1, \dots, \lfloor n/2 \rfloor\}$, $U \subseteq [n]$ with $|U| = s$, and $W \subseteq [n] \setminus U$ with $|W| = \lfloor s/2 \rfloor$ (valid since $n - s \ge s \ge \lfloor s/2 \rfloor$, and $\binom{n-s}{\lfloor s/2 \rfloor} \le \binom{n}{\lfloor s/2 \rfloor}$). Then $|U \cup W| = s + \lfloor s/2 \rfloor \le \frac{3}{2} s$. Notice $|\mathrm{Adj}_{G(A)}(U) \setminus U| \le \frac{1}{2}|U|$ implies there exists $W \subseteq [n] \setminus U$ of size $\lfloor s/2 \rfloor$ such that $\pi_a(U) \subseteq U \cup W$ for every $a \in \{1, \dots, d_0\}$. (If $s = 1$, then $\lfloor s/2 \rfloor = 0$ and $W = \emptyset$.) For a single uniform $\pi_a \in S_n$,
$$\Pr[\pi_a(U) \subseteq U \cup W] = \frac{\binom{s + \lfloor s/2 \rfloor}{s}}{\binom{n}{s}} = \prod_{j=0}^{s-1} \frac{s + \lfloor s/2 \rfloor - j}{n - j} \le \left(\frac{3s}{2n}\right)^s,$$
since $s + \lfloor s/2 \rfloor \le \frac{3}{2} s \le n$ implies each factor is at most $\frac{3s}{2n}$. By independence of $\pi_1, \dots, \pi_{16}$, the union bound over $(U, W)$ is at most
$$f(s, n) := \binom{n}{s}\binom{n}{\lfloor s/2 \rfloor}\left(\frac{3s}{2n}\right)^{16 s}.$$
Using $\binom{n}{k} \le (en/k)^k$ for $k \ge 1$ and noting that $k \mapsto (en/k)^k$ is strictly increasing on $(0, n]$ (derivative $\ln(n/k) \ge 0$), we have $\binom{n}{\lfloor s/2 \rfloor} \le (2en/s)^{s/2}$ for all $s \ge 1$ (for $s = 1$, $\binom{n}{0} = 1 \le (2en)^{1/2}$ holds trivially). Since $s/n \le 1/2$,
$$f(s, n) \le \left[e \cdot \sqrt{2e} \cdot \left(\frac{3}{2}\right)^{16} \left(\frac{s}{n}\right)^{14.5}\right]^s \le \left[e^{1.5} 2^{0.5} \left(\frac{3}{2}\right)^{1.5} \left(\frac{3}{4}\right)^{14.5}\right]^s.$$
Let $B$ denote the base inside brackets. Then
$$B^2 = e^3 \cdot 2 \cdot \frac{3^3}{2^3} \cdot \frac{3^{29}}{2^{58}} = \frac{e^3 \cdot 3^{32}}{2^{60}} < \frac{272^3 \cdot 3^{32}}{100^3 \cdot 2^{60}} < \frac{1}{16},$$
using $e < 272/100$; the exact integer inequality $16 \cdot 272^3 \cdot 3^{32} < 100^3 \cdot 2^{60}$ is verified directly in `verify.py`. Hence $B < 1/4$ and $f(s, n) < 4^{-s}$ for all $s \in \{1, \dots, \lfloor n/2 \rfloor\}$. Because $\pi_a^{-1}$ is also uniform in $S_n$, the same bound holds for $G(A^T)$. Summing over both graphs and all $s$ yields failure probability at most $2 \sum_{s=1}^{\lfloor n/2 \rfloor} 4^{-s} < \frac{2}{3}$. Moreover, setting $C := e^{1.5} 2^{0.5} (3/2)^{16}$ so that $f(s, n) \le \bigl(C (s/n)^{14.5}\bigr)^s$: for $s = 1$, the exact probability is at most $2n \cdot n^{-16} = 2n^{-15}$; for $s = 2$, $f(2, n) \le (C (2/n)^{14.5})^2 = O(n^{-29})$; for $3 \le s \le n^{1/2}$, $C(s/n)^{14.5} \le C n^{-7.25} < 1$ for sufficiently large $n$, so $\sum_{3 \le s \le n^{1/2}} f(s, n) \le n^{1/2} (C n^{-7.25})^3 = O(n^{-21.25})$; and for $s > n^{1/2}$, $\sum_{s > n^{1/2}} f(s, n) \le \sum_{s > n^{1/2}} 4^{-s} = O(4^{-n^{1/2}})$. Combining all four ranges gives asymptotic failure probability $O(n^{-15})$. $\square$

### Lemma 2 (Generic Cut-Rank via König's Theorem)
Suppose $A$ is an $n \times n$ matrix with algebraically independent nonzero real entries such that both $G(A)$ and $G(A^T)$ are $\frac{1}{2}$-vertex-expanders. For any subset of processors $Q \subseteq V(Q_d)$ with initial (and final) index set $U_Q := \bigcup_{u \in Q} P_u$, let $m_{\mathrm{in}}(Q)$ be the total number of packets entering $Q$ from $V(Q_d) \setminus Q$ during any $\mathbb{R}$-linear algorithm computing $\mathbf{y} = A\mathbf{x}$ with symmetric layout $(S_i)$. Then
$$m_{\mathrm{in}}(Q) \ge \mathrm{rank}\!\left(A_{U_Q,\; [n] \setminus U_Q}\right) \ge \frac{1}{3} \min\!\left(|U_Q|,\; n - |U_Q|\right).$$

**Proof.** Initially $Q$ knows only $\{x_i : i \in U_Q\}$. During execution, every linear form produced inside $Q$ lies in $\mathrm{span}(\{x_i : i \in U_Q\} \cup \{L_1, \dots, L_{m_{\mathrm{in}}(Q)}\})$, where $L_1, \dots, L_{m_{\mathrm{in}}(Q)}$ are the linear forms carried by packets crossing into $Q$ across $\partial Q$. Since $Q$ outputs $\{y_j : j \in U_Q\}$ at termination, projecting modulo $\mathrm{span}\{x_i : i \in U_Q\}$ shows that the row space of $A_{U_Q, [n] \setminus U_Q}$ has dimension at most $m_{\mathrm{in}}(Q)$, i.e., $m_{\mathrm{in}}(Q) \ge \mathrm{rank}(A_{U_Q, [n] \setminus U_Q})$.

If $|U_Q| \in \{0, n\}$, the right-hand side is $0$ and the claim is trivial. Otherwise let $H$ be the bipartite graph between $U_Q$ and $[n] \setminus U_Q$ with edge $(j, i)$ iff $a_{ji} \neq 0$. Because the nonzero entries of $A$ are algebraically independent over $\mathbb{Q}$, $\mathrm{rank}(A_{U_Q, [n] \setminus U_Q})$ equals the maximum matching size $\mu(H)$ (every matching of size $m$ yields a nonzero determinant term in the corresponding $m \times m$ minor, and no larger minor has a nonzero term). By König's theorem, $\mu(H) = |C_U| + |C_V|$ for a minimum vertex cover $C_U \subseteq U_Q$, $C_V \subseteq [n] \setminus U_Q$.
- *Case 1: $|U_Q| \le \lfloor n/2 \rfloor$.* Set $S := U_Q \setminus C_U$. Then $|S| \le \lfloor n/2 \rfloor$. Every edge of $G(A^T)$ leaving $S$ into $[n] \setminus U_Q$ belongs to $H$ and is covered by $C_V$ (since $S \cap C_U = \emptyset$), so $\mathrm{Adj}_{G(A^T)}(S) \setminus S \subseteq C_U \cup C_V$. By $\frac{1}{2}$-vertex-expansion of $G(A^T)$ (trivially also if $S = \emptyset$),
  $$|C_U| + |C_V| \ge \frac{1}{2}|S| = \frac{1}{2}(|U_Q| - |C_U|) \ge \frac{1}{2}|U_Q| - \frac{1}{2}(|C_U| + |C_V|),$$
  hence $|C_U| + |C_V| \ge \frac{1}{3}|U_Q|$.
- *Case 2: $|U_Q| > \lfloor n/2 \rfloor$.* Then $n - |U_Q| \le \lfloor n/2 \rfloor$. Set $S := ([n] \setminus U_Q) \setminus C_V$. Every edge of $G(A)$ leaving $S$ into $U_Q$ corresponds to an edge of $H$ incident to $S$ and is covered by $C_U$, so $\mathrm{Adj}_{G(A)}(S) \setminus S \subseteq C_U \cup C_V$. By $\frac{1}{2}$-vertex-expansion of $G(A)$,
  $$|C_U| + |C_V| \ge \frac{1}{2}|S| = \frac{1}{2}(n - |U_Q| - |C_V|) \ge \frac{1}{2}(n - |U_Q|) - \frac{1}{2}(|C_U| + |C_V|),$$
  hence $|C_U| + |C_V| \ge \frac{1}{3}(n - |U_Q|)$. $\square$

---

## 3. Main Theorem: Symmetric Reusable $r$-Copy Tradeoff on $Q_d$

### Theorem 1
Let $p = 2^d \ge 4$, $n \ge 2p$, and let $A$ be any $n \times n$ matrix satisfying Lemma 1 ($d_0 = 16$). Let $T = T_{\mathrm{comm}}$ be the **communication time** (number of packet-routing steps, ignoring local computation cost; see §1) of any $\mathbb{R}$-linear algorithm computing $\mathbf{y} = A\mathbf{x}$ on a 1-port weak hypercube $Q_d$ under a balanced symmetric $r$-copy layout $(S_i)$.

1. **Singleton lower bound ($1 \le r \le p - 1$):** For every balanced symmetric $r$-copy layout,
   $$T \ge \frac{1}{3} \min\!\left(\left\lfloor \frac{rn}{p} \right\rfloor,\; \left\lfloor \frac{(p-r)n}{p} \right\rfloor\right) \ge \frac{n}{6p}\min(r,\; p - r).$$
2. **Subcube-cut lower bound ($1 \le r \le p/4$):** For every balanced symmetric $r$-copy layout,
   $$T \ge \frac{n}{12 p} \cdot \frac{\log_2 p}{\lceil \log_2(4r) \rceil}.$$
3. **Near-full replication upper bound ($r = p - k$, $1 \le k \le d$, *every* $n \times n$ matrix $A$ including dense):** There exists a symmetric $r$-copy layout $(S_i)$ with exact multiplicity $r = p - k$ for every $x_i$ and $y_i$ and load $|P_u| \in [\lfloor rn/p \rfloor - k,\; \lceil rn/p \rceil + k]$ (exact $|P_u| = rn/p$ whenever $p \mid n$; if $p \nmid n$, padding with at most $p - 1$ zero rows/columns yields a padded $n' \times n'$ instance with $n' = p \lceil n/p \rceil$ and exact load $|P_u| = rn'/p$) on which $\mathbf{y} = A\mathbf{x}$ completes in communication time
   - $T \le k \lceil n/p \rceil = O\!\left(\frac{(p - r) n}{p}\right)$ steps on the full-duplex 1-port weak hypercube (and $T \le 2k \lceil n/p \rceil$ in half-duplex 1-port mode);
   - $T \le \lceil n/p \rceil$ steps on the **full-duplex** all-port hypercube (and $T \le 2\lceil n/p \rceil$ in half-duplex all-port mode).

**Consequences (sharp phase transition for communication time $T = T_{\mathrm{comm}}$):**
- **$r = O(1)$ (constant replication):** Part 2 gives $T = \Omega((n/p)\log p)$ — **NO**, constant copies cannot break Manzini's bound.
- **$\Omega(\log p) \le r \le p - \Omega(\log p)$:** Part 1 gives $T = \Omega((n/p)\min(r, p - r)) = \Omega((n/p)\log p)$ — **NO** (and strictly worse for $\omega(\log p) \le r \le p - \omega(\log p)$, peaking at $\Omega(n)$ at $r = p/2$).
- **$r = p - o(\log p)$ (near-full replication):** Part 3 gives $T = O((p-r)n/p) = o((n/p)\log p)$ (down to $O(n/p)$ at $r = p - 1$ and $0$ at $r = p$), tightly matching Part 1 — **YES**.
- **$2 \le r = o(\log p)$:** On their common domain $1 \le r \le p/4$ (where $\min(r, p - r) = r$), combining Parts 1 and 2 gives $T \ge \frac{n}{p}\max\!\left(\frac{\log_2 p}{12 \lceil \log_2(4r) \rceil},\; \frac{r}{6}\right)$, within at most an $O(\log\log p)$ factor of $\frac{n}{p}\log p$. Equivalently, $\frac{12pT}{n} \ge \max\!\left(\frac{\log_2 p}{\lceil \log_2(4r) \rceil},\; 2r\right)$ for $1 \le r \le p/4$ (and indeed for $1 \le r \le p/2$, since $2r > \log_2 p$ whenever $r > p/4$). For $p = 2^{20}$, the minimum of this lower bound across all $1 \le r \le p/4$ (and $1 \le r \le p/2$) is $6$ (at $r = 3$) versus $10$ at $r = 1$; for $p = 2^{64}$, it is $64/5 = 12.8$ (at $r \in \{5, 6\}$) versus $32$ at $r = 1$. (For $r = p - 1$, Part 2 does not apply and Part 1 alone gives $\frac{12pT}{n} \ge 2$.)

*(By constant-slowdown simulation on $Q_d$, Parts 1 and 2 hold up to constant factors on every $\Theta(p)$-processor butterfly, CCC, mesh of trees, and shuffle-exchange network.)*

**Proof.**
*Part 1.* Apply Lemma 2 to each singleton $Q = \{u\}$ ($U_{\{u\}} = P_u$). Each packet sent across an edge enters exactly one processor, and in $T$ steps at most $pT$ packets are sent. Since $|P_u| \in \{\lfloor rn/p \rfloor, \lceil rn/p \rceil\}$, we have $n - |P_u| \in \{\lfloor (p-r)n/p \rfloor, \lceil (p-r)n/p \rceil\}$. Thus
$$pT \ge \sum_{u \in V(Q_d)} m_{\mathrm{in}}(\{u\}) \ge \frac{p}{3} \min\!\left(\left\lfloor \frac{rn}{p} \right\rfloor,\; \left\lfloor \frac{(p-r)n}{p} \right\rfloor\right).$$
Because $n \ge 2p$ and $\min(r, p - r) \ge 1$, both arguments of $\lfloor \cdot \rfloor$ are at least $2$, and $\lfloor x \rfloor > x - 1 \ge x/2$ holds for all real $x \ge 2$. Dividing by $p$ yields Part 1.

*Part 2.* Set $t := \lceil \log_2(4r) \rceil$. Since $1 \le r \le p/4 = 2^{d-2}$, we have $2 \le t \le d$ and $4r \le 2^t < 8r$. Let $L_k$ denote the total number of packets traversing dimension-$k$ links (in either direction) during the algorithm, so $\sum_{k=1}^d L_k \le pT$.

Fix any subset $D \subseteq \{1, \dots, d\}$ of size $t$. Removing all links in dimensions $D$ partitions $V(Q_d)$ into $2^t$ pairwise disjoint subcubes $Q_w$ ($w \in \{0, 1\}^t$), each containing $p / 2^t$ processors. For every $w \in \{0, 1\}^t$:
- Each processor holds at least $\lfloor rn/p \rfloor$ indices and each index appears in at most $r$ processors of $Q_w$, so
  $$|U_{Q_w}| \ge \frac{1}{r} \cdot \frac{p}{2^t} \left\lfloor \frac{rn}{p} \right\rfloor \ge \frac{1}{r} \cdot \frac{p}{2^t} \cdot \frac{rn}{2p} = \frac{n}{2^{t+1}}$$
  (using $rn/p \ge 2$).
- Summing over all $2^t$ subcubes, each index $i$ belongs to $U_{Q_w}$ for at most $|S_i| = r$ subcubes $Q_w$, so $\sum_{w \in \{0,1\}^t} |U_{Q_w}| \le rn$. By Markov's inequality, fewer than $2^{t-1}$ subcubes have $|U_{Q_w}| > \frac{2rn}{2^t}$, so at least $2^{t-1}$ *good* subcubes satisfy
  $$|U_{Q_w}| \le \frac{2rn}{2^t} \le \frac{n}{2}$$
  (since $2^t \ge 4r$), and hence $|U_{Q_w}| \le \lfloor n/2 \rfloor$ because $|U_{Q_w}|$ is an integer.

For every good subcube $Q_w$, Lemma 2 gives $m_{\mathrm{in}}(Q_w) \ge \frac{1}{3}|U_{Q_w}| \ge \frac{n}{3 \cdot 2^{t+1}}$. Every packet crossing a dimension-$k$ link with $k \in D$ enters exactly one subcube $Q_w$, so
$$\sum_{k \in D} L_k \ge \sum_{w \in \{0,1\}^t} m_{\mathrm{in}}(Q_w) \ge 2^{t-1} \cdot \frac{n}{3 \cdot 2^{t+1}} = \frac{n}{12}.$$
Summing over all $\binom{d}{t}$ subsets $D \subseteq \{1, \dots, d\}$ of size $t$, each $L_k$ appears exactly $\binom{d-1}{t-1}$ times:
$$\binom{d-1}{t-1} \sum_{k=1}^d L_k \ge \binom{d}{t} \cdot \frac{n}{12} \implies pT \ge \sum_{k=1}^d L_k \ge \frac{d}{t} \cdot \frac{n}{12} = \frac{n \log_2 p}{12 \lceil \log_2(4r) \rceil}.$$

*Part 3.* Partition $[n] = X_0 \sqcup \dots \sqcup X_{p-1}$ with $|X_v| \in \{\lfloor n/p \rfloor, \lceil n/p \rceil\}$ (exact $n/p$ when $p \mid n$). Identify $V(Q_d) = \{0, 1\}^d$, and for $1 \le k \le d$ set
$$P_u := [n] \setminus \bigcup_{b=1}^k X_{u \oplus e_b}, \qquad S_i := \{u \in V(Q_d) : i \in P_u\}.$$
For every $i \in X_v$, we have $u \notin S_i \iff u \in \{v \oplus e_1, \dots, v \oplus e_k\}$, which consists of $k$ distinct processors; hence $|S_i| = p - k = r$ for every $i$. Since $P_u$ omits $k$ distinct blocks $X_{u \oplus e_b}$, $|P_u| = rn/p$ exactly whenever $p \mid n$, and in general $|P_u| \in [\lfloor rn/p \rfloor - k, \lceil rn/p \rceil + k]$ (as $\sum_{b=1}^k |X_{u \oplus e_b}|$ differs from $kn/p$ by at most $k$).

Protocol: run phases $b = 1, \dots, k$. In phase $b$, every processor $v$ sends its block $X_v$ across the dimension-$b$ link to $v \oplus e_b$. This is valid because $v \oplus e_{b'} \neq v$ for all $b'$, so $X_v \subseteq P_v$ initially; and $\{v \mapsto v \oplus e_b\}$ is a perfect matching of $Q_d$, so each processor sends and receives one block of size $\le \lceil n/p \rceil$ (taking $\le \lceil n/p \rceil$ steps in full-duplex 1-port mode, or $\le 2\lceil n/p \rceil$ in half-duplex 1-port mode). After phase $k$, every processor $u$ has received $\bigcup_{b=1}^k X_{u \oplus e_b} = [n] \setminus P_u$ and therefore holds all of $\mathbf{x}$. Each processor $u$ locally computes $y_i = \sum_j a_{ij} x_j$ for all $i \in P_u$ (zero communication steps) and discards the borrowed blocks, reproducing the exact layout $(S_i)$. In full-duplex all-port mode, all $k$ phases execute simultaneously in $\le \lceil n/p \rceil$ communication steps (and $\le 2\lceil n/p \rceil$ in half-duplex all-port mode). $\square$

---

## 4. Bonus A: Why the $\mathbf{x}^{(k+1)} = A\mathbf{x}^{(k)}$ Fairness Clause Is Essential

If $\mathbf{y}$ is **not** required to use the same layout as $\mathbf{x}$ (single-shot asymmetric layouts $S_i \neq T_j$), then even constant replication breaks $\Omega((n/p)\log p)$ down to $O(n/p)$:

**Proposition 1.** Let $A$ be any $n \times n$ matrix with at most $d_0$ nonzeros per row and per column ($d_0 \ge 1$; e.g., $d_0 = 3$ for Manzini's Theorem 4.5 matrix $\tilde{A} = \pi_1 + \pi_2 + \pi_3$), and let $p = 2^d$ satisfy $d \ge d_0 - 1$ (so $p \ge 4$ for $d_0 = 3$). Assign $F(j) := j \bmod p$, store each $x_i$ in $S_i := \{F(j) : a_{ji} \neq 0\}$ (at most $d_0$ copies per $x_i$, at most $d_0 \lceil n/p \rceil$ entries per processor), and require each $y_j$ at the radius-1 cluster $T_j := \{F(j)\} \cup \{F(j) \oplus e_b : 1 \le b \le d_0 - 1\}$ (exact $d_0$ copies per $y_j$, balanced $|T^{-1}(u)| \in [d_0 \lfloor n/p \rfloor, d_0 \lceil n/p \rceil]$). Then $\mathbf{y} = A\mathbf{x}$ completes in communication time $T_{\mathrm{comm}} \le (d_0 - 1)\lceil n/p \rceil$ steps in full-duplex 1-port mode (at most $2(d_0 - 1)\lceil n/p \rceil$ in half-duplex mode; ignoring local computation cost) — i.e., $O(n/p) = o((n/p)\log p)$ for constant $d_0$.

**Proof.** Every processor $u$ initially stores $\{x_i : \exists j,\; F(j) = u \text{ and } a_{ji} \neq 0\}$, so it computes every $y_j$ with $F(j) = u$ locally with zero communication. Then in phase $b = 1, \dots, d_0 - 1$, each processor $u$ sends its $\le \lceil n/p \rceil$ computed outputs $\{y_j : F(j) = u\}$ to $u \oplus e_b$. Every $y_j$ finishes at all $d_0$ nodes of $T_j$. $\square$

---

## 5. Bonus B: $K$-Periodic Memoryless Layouts ($S^{(0)} \to S^{(1)} \to \dots \to S^{(K-1)} \to S^{(0)}$)

Even if an algorithm rotates through $K \ge 1$ distinct balanced $r$-copy layouts $(S^{(0)}, \dots, S^{(K-1)})$ to compute $\mathbf{x}^{(\ell)} = A \mathbf{x}^{(\ell-1)}$ — where each memoryless stage $\ell$ is required to compute the full linear map $\mathbf{v} \mapsto A\mathbf{v}$ on all $\mathbf{v} \in \mathbb{R}^n$, reading only $\mathbf{v}$ from $S^{(\ell-1)}$ and outputting $A\mathbf{v}$ at $S^{(\ell \bmod K)}$ (not merely on $\mathrm{im}(A^{\ell-1})$, since $A \sim \mathcal{M}_3$ has empty columns with positive probability so $\mathrm{rank}(A) < n$) — the communication lower bound persists with **zero** $K$-loss:

**Theorem 2.** Let $p = 2^d \ge 32$, $n \ge 8p$, $1 \le r \le p/32$, and $d_3 = 20$. Let $A$ be drawn from Manzini's measure $\mathcal{M}_3$ (each row chooses $d_3$ distinct columns uniformly at random) with algebraically independent nonzero real entries. Then with probability $> 2/3$ (and $1 - O(n^{-52})$ as $n \to \infty$), for every $K \ge 1$, every sequence of $K$ balanced $r$-copy layouts $(S^{(0)}, \dots, S^{(K-1)})$, and every $K$-periodic memoryless $\mathbb{R}$-linear algorithm (with each stage computing $\mathbf{v} \mapsto A\mathbf{v}$ on all $\mathbf{v} \in \mathbb{R}^n$) taking total communication time $T_{\mathrm{tot}} = \sum_{\ell=1}^K T_\ell$ on the 1-port weak hypercube $Q_d$ (ignoring local computation cost),
$$\frac{T_{\mathrm{tot}}}{K} \ge \frac{3n}{64 p} \cdot \frac{\log_2 p}{\lceil \log_2(32 r) \rceil}.$$

**Proof.** Say $A$ is *good* if for every $s \in \{1, \dots, \lfloor n/8 \rfloor\}$, every $U' \subseteq [n]$ with $|U'| = s$, and every $W \subseteq [n]$ with $|W| = w_s := \lfloor 5s/2 \rfloor$, fewer than $s/2$ rows $j \in U'$ satisfy $\mathrm{Adj}_{G(A^T)}(j) \subseteq W$. By independence of rows in $\mathcal{M}_3$, for fixed $U', W$, and $B \subseteq U'$ of size $b_s := \lceil s/2 \rceil$,
$$\Pr[\forall j \in B,\; \mathrm{Adj}_{G(A^T)}(j) \subseteq W] = \left(\frac{\binom{w_s}{d_3}}{\binom{n}{d_3}}\right)^{b_s} \le \left(\frac{w_s}{n}\right)^{d_3 b_s} \le \left(\frac{5s}{2n}\right)^{10 s}$$
(noting $w_s \le \frac{5}{2}s \le n$ and $b_s \ge s/2$; if $w_s < d_3$ the probability is $0$). By a union bound over $U', W, B$, using $\binom{s}{b_s} \le 2^s$, monotonicity of $k \mapsto (en/k)^k$ on $(0, n]$, and $s/n \le 1/8$,
$$\Pr[\text{bad at } s] \le \binom{n}{s}\binom{n}{w_s}\binom{s}{b_s}\left(\frac{5s}{2n}\right)^{10 s} \le \left[2 e^{3.5}\left(\frac{5}{2}\right)^{7.5}\left(\frac{s}{n}\right)^{6.5}\right]^s \le \left[\frac{e^{3.5}\cdot 5^{7.5}}{2^{26}}\right]^s.$$
Squaring the base gives $e^7 \cdot 5^{15} / 2^{52} < (272^7 \cdot 5^{15}) / (100^7 \cdot 2^{52}) = 0.00746\dots < 1/16$ (exact integer inequality $16 \cdot 272^7 \cdot 5^{15} < 100^7 \cdot 2^{52}$ verified in `verify.py`). Thus $\Pr[\text{bad}] < \sum_{s=1}^{\lfloor n/8 \rfloor} 4^{-s} < 1/3$. (Moreover, when $w_s < 20$, i.e., $s \le 7$, the probability is $0$, and for $s = 8$ we get $\binom{n}{8}\binom{n}{20}\binom{8}{4}\binom{20}{20}^4 / \binom{n}{20}^4 = O(n^{-52})$.)

Now assume $A$ is good, and set $t := \lceil \log_2(32 r) \rceil \in [5, d]$ (so $32 r \le 2^t < 64 r$). Fix any $D \subseteq [d]$ of size $t$, yielding $2^t$ disjoint subcubes $Q_w$ ($w \in \{0, 1\}^t$). Let $U_w(\ell) := \bigcup_{u \in Q_w} P_u^{(\ell \bmod K)}$ and $s_\ell := |U_w(\ell)|$. As in Theorem 1.2, since $rn/p \ge 8 \ge 2$, every $(w, \ell)$ satisfies $s_\ell \ge n / 2^{t+1}$. Also $\sum_{w, \ell} s_{\ell-1} \le K r n$, so letting $H_w := \{\ell \in [K] : s_{\ell-1} > \lfloor n/8 \rfloor\}$ (and noting $s_{\ell-1}$ is an integer, so $s_{\ell-1} \ge \lfloor n/8 \rfloor + 1 > n/8$), Markov gives
$$\sum_{w \in \{0,1\}^t} |H_w| < \frac{K r n}{n/8} = 8 K r \le \frac{1}{4} K 2^t.$$

For each $w$, define $a_w(\ell) := \min(s_\ell, \lfloor n/8 \rfloor)$, and partition $[K] \setminus H_w$ into
$$B_w := \left\{\ell \notin H_w : s_\ell < \frac{1}{2} s_{\ell-1}\right\}, \qquad G_w := \left\{\ell \notin H_w : s_\ell \ge \frac{1}{2} s_{\ell-1}\right\}.$$
Let $\tilde{\rho}_\ell := a_w(\ell) / s_{\ell-1}$ for $\ell \in G_w$.
- For $\ell \in H_w$, $a_w(\ell-1) = \lfloor n/8 \rfloor \ge a_w(\ell)$, so $a_w(\ell)/a_w(\ell-1) \le 1$.
- For $\ell \in B_w$, $a_w(\ell-1) = s_{\ell-1}$ and $a_w(\ell) \le s_\ell < \frac{1}{2}s_{\ell-1}$, so $a_w(\ell)/a_w(\ell-1) < \frac{1}{2}$.
- For $\ell \in G_w$, $a_w(\ell-1) = s_{\ell-1}$, so $a_w(\ell)/a_w(\ell-1) = \tilde{\rho}_\ell$.

Multiplying around the cycle ($a_w(K) = a_w(0)$) gives $1 \le 2^{-|B_w|} \prod_{\ell \in G_w} \tilde{\rho}_\ell$, so taking $\log_2$ and using $\log_2 x < x$ for all $x > 0$ yields $|B_w| \le \sum_{\ell \in G_w} \log_2 \tilde{\rho}_\ell \le \sum_{\ell \in G_w} \tilde{\rho}_\ell$. Therefore
$$|G_w| + |B_w| \le \sum_{\ell \in G_w} (1 + \tilde{\rho}_\ell) \le 2 \sum_{\ell \in G_w} \max(1, \tilde{\rho}_\ell).$$

Next we claim that for every $\ell \in G_w$, the number $m_{\mathrm{in}}^{(\ell)}(Q_w)$ of packets entering $Q_w$ during step $\ell$ satisfies $m_{\mathrm{in}}^{(\ell)}(Q_w) > \frac{1}{2} a_w(\ell)$. Fix any subset $U' \subseteq U_w(\ell)$ of size $s := a_w(\ell) \in [1, \lfloor n/8 \rfloor]$. We check both subcases:
- *Subcase 1 ($s_\ell \ge s_{\ell-1}$):* If $s_\ell > \lfloor n/8 \rfloor$, then $s = \lfloor n/8 \rfloor \ge s_{\ell-1}$ (since $\ell \notin H_w$); if $s_\ell \le \lfloor n/8 \rfloor$, then $s = s_\ell \ge s_{\ell-1}$. In either case $s_{\ell-1} \le s \le 2s$.
- *Subcase 2 ($s_\ell \in [s_{\ell-1}/2, s_{\ell-1})$):* Since $\ell \notin H_w$, we have $s_\ell < s_{\ell-1} \le \lfloor n/8 \rfloor$, so $s = a_w(\ell) = s_\ell$ and $s_{\ell-1} \le 2s_\ell = 2s$.

Suppose for contradiction that $m_{\mathrm{in}}^{(\ell)}(Q_w) \le s/2$. By cut-rank and König's theorem on $G(A^T)[U', [n] \setminus U_w(\ell-1)]$, there exist $C_U \subseteq U'$ and $C_V \subseteq [n] \setminus U_w(\ell-1)$ covering all edges between $U'$ and $[n] \setminus U_w(\ell-1)$ with $|C_U| + |C_V| \le \lfloor s/2 \rfloor$. Then $|U' \setminus C_U| \ge s - \lfloor s/2 \rfloor = \lceil s/2 \rceil \ge s/2$, and every row $j \in U' \setminus C_U$ has all $d_3$ neighbors in $W_0 := U_w(\ell-1) \cup C_V$. Since $|W_0| \le 2s + \lfloor s/2 \rfloor \le \lfloor 5s/2 \rfloor = w_s$ (integer bound!), extending $W_0$ to any set $W$ of size $w_s$ contradicts goodness of $A$! Hence $m_{\mathrm{in}}^{(\ell)}(Q_w) > s/2 = \frac{1}{2} a_w(\ell)$.

Moreover, for every $\ell \in G_w$, either $a_w(\ell) = \lfloor n/8 \rfloor \ge s_{\ell-1}$ (so $\tilde{\rho}_\ell \ge 1$) or $a_w(\ell) = s_\ell \ge \frac{1}{2}s_{\ell-1}$ (so $\tilde{\rho}_\ell \ge \frac{1}{2}$). In both cases $\tilde{\rho}_\ell \ge \frac{1}{2}\max(1, \tilde{\rho}_\ell)$, so
$$m_{\mathrm{in}}^{(\ell)}(Q_w) > \frac{1}{2} a_w(\ell) = \frac{1}{2} \tilde{\rho}_\ell s_{\ell-1} \ge \frac{1}{4} \max(1, \tilde{\rho}_\ell) \cdot \frac{n}{2^{t+1}} = \frac{n}{2^{t+3}} \max(1, \tilde{\rho}_\ell).$$
Summing over $\ell \in G_w$ and all $w \in \{0, 1\}^t$ gives
$$\sum_{\ell=1}^K \sum_{k \in D} L_k^{(\ell)} \ge \frac{n}{2^{t+3}} \sum_{w} \frac{|G_w| + |B_w|}{2} \ge \frac{n}{2^{t+4}} \cdot \frac{3}{4} K 2^t = \frac{3 K n}{64}.$$
Double-counting over all $\binom{d}{t}$ subsets $D \subseteq \{1, \dots, d\}$ of size $t$ yields
$$p T_{\mathrm{tot}} \ge \sum_{\ell=1}^K \sum_{k=1}^d L_k^{(\ell)} \ge \frac{d}{t} \cdot \frac{3 K n}{64} = \frac{3 K n \log_2 p}{64 \lceil \log_2(32 r) \rceil}. \quad \square$$

---

## 6. Explicit Scope and Residual Open Refinements

The theorem resolves Manzini's question across constant replication ($r = O(1)$: **NO**), intermediate replication ($\Omega(\log p) \le r \le p - \Omega(\log p)$: **NO**, peaking at $\Omega(n)$ at $r = p/2$), near-full replication ($r = p - o(\log p)$: **YES**, tightly $\Theta((p-r)n/p)$ on 1-port weak hypercube), asymmetric single-shot ($r = d_0$: **YES**, $O(n/p)$), and $K$-periodic memoryless layouts ($A \sim \mathcal{M}_3, d_3 = 20, r \le p/32$: **NO**). The following refinements remain explicitly open:
1. **Window $2 \le r = o(\log p)$:** Closing the $O(\log\log p)$ gap between $\Omega\!\left(\frac{n}{p}\frac{\log p}{\log(4r)}\right)$ (combined with $\Omega(rn/p)$) and $\Omega\!\left(\frac{n}{p}\log p\right)$.
2. **Minimum sparsity $d_0$:** Tightening $d_0 = 16$ (Theorem 1; note Manzini §2, p. 40, after Theorem 2.6, gives an example requiring $d_i \ge 15.08$) and $d_3 = 20$ (Theorem 2) down to $3n$ nonzeros (Manzini §4's $\tilde{A} = \pi_1 + \pi_2 + \pi_3$) or to arbitrary constants in $\mathcal{M}_1, \mathcal{M}_2, \mathcal{M}_4$.
3. **Non-memoryless multi-step caching, non-periodic layouts, and all-port optimality:** Bounding algorithms that retain earlier vectors $\mathbf{x}^{(0)}, \dots, \mathbf{x}^{(\ell-2)}$ across iterations (using extra memory beyond $rn/p$ per processor), non-periodic layout sequences, or exact all-port optimality for $r = p - k$ with $k = \omega(1)$ (where $k = \log_2 p$ attains $\lceil n/p \rceil$ communication steps in full-duplex all-port mode vs. $\frac{n}{p}\log_2 p$ in 1-port mode).
4. **Nonlinear coding:** Extending Lemma 2 beyond $\mathbb{R}$-linear algorithms (note smooth/differentiable algorithms satisfy the same cut-rank bound via the Jacobian matrix, whereas arbitrary bit-packing of bounded-length real words lies outside the algebraic model).
