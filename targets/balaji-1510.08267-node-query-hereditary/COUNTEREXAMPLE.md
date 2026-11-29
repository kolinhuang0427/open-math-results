# Counterexample to Question 1 of Balaji–Datta–Kulkarni–Podder (`arXiv:1510.08267v1`)

- **Target:** `targets/balaji-1510.08267-node-query-hereditary/`
- **Primary Source:** Nikhil Balaji, Samir Datta, Raghav Kulkarni, and Supartha Podder, *"Graph properties in node-query setting: effect of breaking symmetry"*, `arXiv:1510.08267v1` (`cs.CC`, 28 Oct 2015 / *MFCS 2016*), `intro.tex` lines 47–53 & 129–135, `prelims.tex` lines 20–27.
- **Result:** **Counterexample (NO):** There exists an explicit hereditary graph property $\mathcal{P}$ (closed under isomorphism and deletion of vertices and edges) such that for every integer $n \ge 481$, there is an $n$-vertex graph $G_n$ all of whose vertices are relevant for $\mathcal{P}$ satisfying
  $$\mathrm{cost}(\mathcal{P}, G_n) \le O(\log^2 n),$$
  so $\mathrm{min\text{-}cost}_n(\mathcal{P}) = O(\log^2 n) = o(n^{1/K})$ for every integer $K > 0$. This refutes Question 1 (`question:exponential`, `intro.tex` L131–135).
- **Exact Verification:** `.venv/bin/python targets/balaji-1510.08267-node-query-hereditary/verify.py` (prints `PASS`).

---

## 1. Recursive Monotone Boolean Functions $f_m$ with $O(\log m)$ Decision Tree Depth

For every integer $m \ge 1$, define a monotone Boolean function $f_m : \{0,1\}^m \to \{0,1\}$ inductively:
- $f_1(z_1) := z_1$.
- $f_2(z_1, z_2) := z_1 \land z_2$.
- $f_3(z_1, z_2, z_3) := (z_1 \land z_2) \lor (z_2 \land z_3) \lor (z_1 \land z_3)$.
- For $m \ge 4$: split $\{1, \dots, m\} = \{1, 2\} \sqcup A \sqcup B$ with $m_A = \lceil (m-2)/2 \rceil = \lfloor (m-1)/2 \rfloor \ge 1$ and $m_B = \lfloor (m-2)/2 \rfloor \ge 1$, and define
  $$f_m(z_1, \dots, z_m) := \big(z_1 \land (z_2 \lor f_{m_A}(z_A))\big) \lor \big(z_2 \land f_{m_B}(z_B)\big).$$

**Lemma 1.** *For every $m \ge 1$:*
1. *$f_m$ is monotone increasing and non-constant.*
2. *Every variable $z_i$ ($i \in [m]$) is relevant for $f_m$: there exists $z \in \{0,1\}^m$ with $z_i = 1$ such that $f_m(z) = 1$ and $f_m(z \setminus \{i\}) = 0$.*
3. *The deterministic decision tree complexity satisfies $D(f_m) \le 2 \lceil \log_2 m \rceil + 1$ (and $D(f_1)=1, D(f_2)=2, D(f_3)=3$).*

*Proof.* By induction on $m$. Base cases $m \in \{1, 2, 3\}$ are immediate (`MAJ_3` has depth $3$ and all 3 variables relevant). For $m \ge 4$:
1. $f_m$ is built purely with $\land, \lor$ from monotone functions $f_{m_A}, f_{m_B}$, hence is monotone increasing ($f_m(0^m)=0, f_m(1^m)=1$).
2. Relevance:
   - For $z_1$: set $z_2 = 0$, $z_A = 1^{m_A}$, $z_B = 0^{m_B}$; then $f_m = z_1 \land 1 = z_1$.
   - For $z_2$: set $z_1 = 0$, $z_A = 0^{m_A}$, $z_B = 1^{m_B}$; then $f_m = z_2 \land 1 = z_2$.
   - For $i \in A$: set $z_1 = 1, z_2 = 0$; then $f_m$ restricts to $f_{m_A}(z_A)$, in which $z_i$ is relevant by induction.
   - For $i \in B$: set $z_1 = 0, z_2 = 1$; then $f_m$ restricts to $f_{m_B}(z_B)$, in which $z_i$ is relevant by induction.
3. Decision tree: query $z_1$, then $z_2$.
   - If $(z_1, z_2) = (1, 1)$, output $1$.
   - If $(z_1, z_2) = (0, 0)$, output $0$.
   - If $(z_1, z_2) = (1, 0)$, evaluate $f_{m_A}(z_A)$.
   - If $(z_1, z_2) = (0, 1)$, evaluate $f_{m_B}(z_B)$.
   Since $\max(m_A, m_B) = \lceil (m-2)/2 \rceil \le \lfloor m/2 \rfloor$, we have $\lceil \log_2 \max(m_A, m_B) \rceil \le \lceil \log_2 m \rceil - 1$, giving $D(f_m) \le 2 + (2(\lceil \log_2 m \rceil - 1) + 1) = 2\lceil \log_2 m \rceil + 1$. $\square$

Let $\mathcal{M}_m \subseteq 2^{[m]}$ denote the collection of minimal 1-inputs (minterms) of $f_m$, so $f_m(1_S) = 1 \iff \exists M \in \mathcal{M}_m,\ M \subseteq S$.

---

## 2. Rigid Unicyclic Gadgets and Odd-Cycle Padders

For each integer $k \ge 1$ and integer $u \in \{1, \dots, 2^{8k}\}$, define the **variable gadget** $T^{(k)}_u$ as follows:
- Start with a cycle $C_{18k}$ on vertices $v_0, v_1, \dots, v_{18k-1}$ in cyclic order.
- Attach a pendant path of length $3$ to $v_0$ and a pendant path of length $2$ to $v_1$.
- Let $(b_0, \dots, b_{8k-1}) \in \{0,1\}^{8k}$ be the binary expansion of $u - 1$. For each $j \in \{0, \dots, 8k-1\}$, attach $1$ pendant leaf to $v_{2+j}$ if $b_j = 1$, or to $v_{2+8k+j}$ if $b_j = 0$. (Since $2 + 16k \le 18k$ for all $k \ge 1$, these attachment vertices are distinct and disjoint from $\{v_0, v_1\}$.)

Thus $T^{(k)}_u$ is a connected, bipartite, unicyclic graph with:
- $|V(T^{(k)}_u)| = 18k + 3 + 2 + 8k = 26k + 5$ (always **odd**),
- $|E(T^{(k)}_u)| = 26k + 5$,
- unique cycle of even length $18k$.

Similarly, for each integer $k \ge 1$ and $m \in \{1, \dots, 2^{8k}\}$, define the **size-indicator gadget** $I_{k, m}$ identically, except replacing the cycle $C_{18k}$ by a cycle $C_{18k+2}$ of even length $18k + 2$ (and encoding $m - 1$ in $\{0,1\}^{8k}$). Thus $I_{k, m}$ is connected, bipartite, unicyclic with:
- $|V(I_{k, m})| = |E(I_{k, m})| = 26k + 7$ (always **odd**),
- unique cycle of even length $18k + 2$.

Finally, for any odd integer $L \ge 3$, let $P_L := C_L$ be the single odd cycle on $L$ vertices.

**Lemma 2 (No Unintended Subgraph Embeddings).** *Let $\mathcal{U}$ be the union of all $T^{(k)}_u$ ($k \ge 1, 1 \le u \le 2^{8k}$), all $I_{k, m}$ ($k \ge 1, 1 \le m \le 2^{8k}$), and all odd cycles $P_L$ ($L \ge 3$ odd). No graph $A \in \mathcal{U}$ is isomorphic to a subgraph of a distinct graph $B \in \mathcal{U} \setminus \{A\}$.*

*Proof.* Consider cases on $(A, B)$:
1. **$A$ or $B$ is an odd cycle $P_L$:** $P_L$ is not bipartite, whereas every $T^{(k)}_u$ and $I_{k, m}$ is bipartite, so neither $P_L \hookrightarrow T^{(k)}_u$ nor $P_L \hookrightarrow I_{k, m}$ is possible. Conversely, $T^{(k)}_u$ and $I_{k, m}$ contain vertices of degree $3$, whereas $P_L$ has maximum degree $2$, so neither embeds into $P_L$. Between two odd cycles $P_L \hookrightarrow P_{L'}$, since every vertex of $P_L$ has degree $2$ and $P_{L'}$ is connected $2$-regular, $L = L'$.
2. **$A, B \in \{T^{(k)}_u, I_{k, m}\}$:** Every such graph is connected and unicyclic, so any subgraph embedding $\phi: A \hookrightarrow B$ must map the unique cycle of $A$ onto the unique cycle of $B$. Comparing unique cycle lengths ($18k$ for $T^{(k)}_u$ vs $18k + 2$ for $I_{k, m}$, strictly increasing and disjoint across $k \ge 1$ since $18k < 18k+2 < 18(k+1)$) forces $A$ and $B$ to belong to the same type and same level $k$. Hence $|V(A)| = |V(B)|$ and $|E(A)| = |E(B)|$, so $\phi$ must be a graph isomorphism. Now $v_0$ is the unique cycle vertex of $A$ (and of $B$) carrying a pendant path of length $3$, so $\phi(v_0) = v'_0$. Then $v_1$ is the unique neighbor of $v_0$ on the cycle carrying a pendant path of length $2$, so $\phi(v_1) = v'_1$. This fixes the orientation and identity of the cycle pointwise ($\phi(v_i) = v'_i$ for all $i$), forcing the pendant leaves at positions $2+j$ ($0 \le j < 8k$) to match identically, hence $A = B$. $\square$

---

## 3. Definition of the Hereditary Property $\mathcal{P}$ and Base Graphs $G_n$

For each integer $k \ge 1$, define
$$N_{\min}(k) := 200\,k^2 + (26k + 7) + (26k + 5)\,2^{3k}.$$
For $k = 1$, $N_{\min}(1) = 200 + 33 + 31 \cdot 8 = 481$.

Given any integer $n \ge 481$:
1. Let $k \ge 1$ be the unique integer with $N_{\min}(k) \le n < N_{\min}(k + 1)$.
2. Write $n - (26k + 7) - 200k^2 = m_0 (26k + 5) + r$ with $0 \le r < 26k + 5$.
   - If $r$ is odd, set $m := m_0$ and $L := 200k^2 + r$.
   - If $r$ is even, set $m := m_0 - 1$ and $L := 200k^2 + r + (26k + 5)$.
   Since $26k + 5$ is odd, $L$ is **always odd**, $L \in [200k^2 + 1,\, 200k^2 + 52k + 9]$, and
   $$(26k + 7) + m(26k + 5) + L = n.$$
   Moreover, $m \ge 2^{3k} - 1 \ge 7 \ge 4$, and $m \le \frac{N_{\min}(k+1)}{26k+5} \le 2^{8k}$ for all $k \ge 1$ (at $k=1$: $N_{\min}(2) = 800 + 59 + 57 \cdot 64 = 4507 < 31 \cdot 2^8 = 7936$, and inductively $N_{\min}(k+1)/(26k+5) \ll 2^{8k}$).
3. Also note that the intervals $J_k := [200k^2 + 1,\, 200k^2 + 52k + 9]$ are pairwise disjoint across $k \ge 1$, since $200(k+1)^2 + 1 - (200k^2 + 52k + 9) = 348k + 192 > 0$.

Now define the forbidden subgraph family $\mathcal{F}$ (up to graph isomorphism) by:
$$\mathcal{F} := \big\{ P_L : L \in \bigcup_{k \ge 1} J_k,\ L \text{ odd} \big\} \;\cup\; \Big\{ I_{k, m} \sqcup \bigsqcup_{u \in M} T^{(k)}_u \;:\; k \ge 1,\ 4 \le m \le 2^{8k},\ M \in \mathcal{M}_m \Big\},$$
and define $\mathcal{P}$ to be the collection of all graphs containing **no subgraph isomorphic to any graph in $\mathcal{F}$**.
By definition, $\mathcal{P}$ is closed under graph isomorphism and closed under deletion of vertices and edges (hence **hereditary**).

For every $n \ge 481$, with parameters $(k, m, L)$ determined as above, define the $n$-vertex base graph $G_n$ as the disjoint union:
$$G_n := I_{k, m} \;\sqcup\; \bigsqcup_{u=1}^{m} T^{(k)}_u \;\sqcup\; P_L.$$

---

## 4. Proof of Equivalence, Full Relevance, and $O(\log^2 n)$ Query Complexity

Let $S \subseteq V(G_n)$ be any queried subset of vertices. Let $X_I \in \{0,1\}$ indicate whether $V(I_{k, m}) \subseteq S$, let $X_P \in \{0,1\}$ indicate whether $V(P_L) \subseteq S$, and for each $u \in \{1, \dots, m\}$, let $z_u \in \{0,1\}$ indicate whether $V(T^{(k)}_u) \subseteq S$.

**Lemma 3 (Exact Characterization of $G_n[S] \in \mathcal{P}$).**
$$G_n[S] \notin \mathcal{P} \iff \big(X_P = 1\big) \;\lor\; \big(X_I = 1 \;\land\; f_m(z_1, \dots, z_m) = 1\big).$$

*Proof.* ($\Leftarrow$) If $X_P = 1$, then $P_L \subseteq G_n[S]$, and $P_L \in \mathcal{F}$. If $X_I = 1$ and $f_m(z_1, \dots, z_m) = 1$, then there is a minterm $M \in \mathcal{M}_m$ with $z_u = 1$ for all $u \in M$, so $I_{k, m} \sqcup \bigsqcup_{u \in M} T^{(k)}_u \subseteq G_n[S]$, which belongs to $\mathcal{F}$.

($\Rightarrow$) Suppose $F \in \mathcal{F}$ embeds as a subgraph $\phi: F \hookrightarrow G_n[S]$. Each connected component $C$ of $F$ is in $\mathcal{U}$ and must map into a single connected component of $G_n$, which is also in $\mathcal{U}$. By Lemma 2, $\phi(C)$ must equal the exact connected component of $G_n$ isomorphic to $C$ (so all vertices of that component lie in $S$).
- If $F = P_{L'}$, then $P_{L'}$ must equal $P_L$, forcing $X_P = 1$.
- If $F = I_{k', m'} \sqcup \bigsqcup_{u \in M} T^{(k')}_u$, then $I_{k', m'}$ must map onto $I_{k, m}$ (the only $I$-component of $G_n$), forcing $k' = k$, $m' = m$, $X_I = 1$, and $T^{(k)}_u \subseteq G_n[S]$ (hence $z_u = 1$) for every $u \in M \in \mathcal{M}_m$, so $f_m(z_1, \dots, z_m) = 1$. $\square$

**Lemma 4 (Every Vertex of $G_n$ is Relevant).**
- For any $v \in V(P_L)$, take $S = V(P_L)$: $G_n[S] \notin \mathcal{P}$ (since $X_P = 1$), while $G_n[S \setminus \{v\}] \in \mathcal{P}$ (since $X_P = X_I = 0$).
- For any $v \in V(I_{k, m})$, pick any minterm $M \in \mathcal{M}_m$ and take $S = V(I_{k, m}) \cup \bigcup_{u \in M} V(T^{(k)}_u)$: $G_n[S] \notin \mathcal{P}$ ($X_I = 1, f_m = 1$), while $G_n[S \setminus \{v\}] \in \mathcal{P}$ ($X_I = X_P = 0$).
- For any $v \in V(T^{(k)}_u)$, by Lemma 1(2) there is an assignment $z \in \{0,1\}^m$ with $z_u = 1$ such that $f_m(z) = 1$ and $f_m(z \setminus \{u\}) = 0$. Taking $S = V(I_{k, m}) \cup \bigcup_{i: z_i = 1} V(T^{(k)}_i)$, we have $G_n[S] \notin \mathcal{P}$ and $G_n[S \setminus \{v\}] \in \mathcal{P}$ (removing $v$ sets $z_u$ to $0$ while $X_P = 0$).

Hence $G_n$ is relevant for $\mathcal{P}$ for every $n \ge 481$. $\square$

**Theorem (Upper Bound on Query Cost).** *For every $n \ge 481$, $\mathrm{min\text{-}cost}_n(\mathcal{P}) \le \mathrm{cost}(\mathcal{P}, G_n) = O(\log^2 n)$.*

*Proof.* By Lemma 3, the following deterministic decision tree decides $G_n[S] \in \mathcal{P}$:
1. Query the vertices of $I_{k, m}$ (stopping immediately with $X_I = 0$ if any vertex is absent): at most $26k + 7$ queries.
2. If $X_I = 1$, simulate the depth-$D(f_m)$ decision tree of Lemma 1(3), implementing each query to $z_u$ by querying the vertices of $T^{(k)}_u$ (stopping as soon as a vertex is absent): at most $D(f_m) \cdot (26k + 5) \le (2\lceil \log_2 m \rceil + 1)(26k + 5)$ queries. If $f_m(z) = 1$, output FAIL (`G_n[S] \notin \mathcal{P}`).
3. Otherwise, query the vertices of $P_L$ (stopping if any is absent): at most $L \le 200k^2 + 52k + 9$ queries. Output FAIL iff $X_P = 1$.

Since $m \le 2^{8k}$, we have $\lceil \log_2 m \rceil \le 8k$, and since $n \ge N_{\min}(k) \ge 2^{3k}$, we have $k \le \frac{1}{3} \log_2 n$. Thus the total worst-case number of queries is at most
$$(26k + 7) + (16k + 1)(26k + 5) + (200k^2 + 52k + 9) = 616k^2 + 184k + 21 \le 821\,k^2 \le 92\,(\log_2 n)^2 = O(\log^2 n).$$
Therefore, for every integer $k_{\mathcal{P}} > 0$, $\mathrm{min\text{-}cost}_n(\mathcal{P}) = O(\log^2 n) = o(n^{1/k_{\mathcal{P}}})$, refuting Question 1 (`question:exponential`) of Balaji–Datta–Kulkarni–Podder (`arXiv:1510.08267v1`). $\square$
