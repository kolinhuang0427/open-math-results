# Resolution of Szymańska (2013) Conjecture 1.4 (`szymanska-dmtcs596-conj1.4-2col-hyp`)

- **Date:** 2026-12-31
- **Verdict:** **PROVED TRUE** (Complete, 100% self-contained deterministic polynomial-time proof of **Conjecture 1.4** for **all** $r \ge 3$, **all** $1 \le l < r$, and **all** $c \in (1 - 2^{-(r-l-1)}, 1]$, together with constructive $2$-coloring and exact counting $\#\Pi^{r,l}(2,c) \in \mathsf{P}$.)
- **Standalone Exact Verifier:** [`verify.py`](verify.py) (zero-float AST-verified; executed under `.venv/bin/python -B -W error -u`, exiting `0` with `ALL_SZYMANSKA_CONJ1_4_PROBES_PASSED`).

---

## 1. Verbatim Problem Statement & Prior-Art Check

From **Edyta Szymańska**, *"The Complexity of 2-Coloring and Strong Coloring in Uniform Hypergraphs of High Minimum Degree"*, *Discrete Mathematics and Theoretical Computer Science* (**DMTCS**), vol. **15**:2 (2013), pp. 121–138 (`doi:10.46298/dmtcs.596`, `HAL hal-00980762v1`), Definition 1.1 & Conjecture 1.4 (p. 122):

> **Definition 1.1.** For fixed integers $r$, $1 \le l \le r - 1$ and $k$, and a real number $0 \le c \le 1$, define the problem $\Pi^{r,l}(k, c)$ *(also written $\Pi_{r,l}(k, c)$)* as follows:
> - **Input:** $r$-graph $H = (V, E)$ with $|V(H)| = n$ and $\delta_l(H) \ge c \binom{n-l}{r-l}$.
> - **Output:** Is $H$ $k$-colorable ($\chi(H) \le k$)?

Here an $r$-graph is an $r$-uniform hypergraph $H = (V, E)$ with $E \subseteq \binom{V}{r}$, $\delta_l(H) := \min_{S \in \binom{V}{l}} |\{e \in E : S \subseteq e\}|$ is the minimum $l$-wise degree, and a $2$-coloring (proper $2$-coloring) is a function $\chi : V \to \{0, 1\}$ such that no edge $e \in E$ is monochromatic.

> **Conjecture 1.4.** For every $r \ge 3$ and $1 \le l < r$, the problem $\Pi^{r,l}(2, c)$ is in $\mathbf{P}$, for $c > 1 - \frac{1}{2^{r-l-1}}$.

Szymańska proved (Theorem 1.3 & Lemma 3.1, pp. 122, 125–126) that $\Pi^{r,l}(2, c)$ is $\mathsf{NP}$-complete for $c < 1 - 2^{-(r-l-1)}$ for **all** $r \ge 3$ and $1 \le l < r$, and proved membership in $\mathsf{P}$ for $c > 1 - 2^{-(r-l-1)}$ only for $l \in \{1, 2\}$ (Theorem 1.3 & Lemma 4.5, pp. 122, 130). In §6 (p. 135) she wrote:
> *"While the hardness result holds for any $r \ge 3$ and $1 \le l < r$, the idea of the polynomial algorithm breaks down for $l > 2$ since the reduction to 2-SAT does not carry over. As we believe that Conjecture 1.4 is true, a new algorithmic idea is presumably needed to prove it."*

### Prior-Art Verification Summary
- `doi:10.46298/dmtcs.596` (`HAL hal-00980762v1`): OpenAlex `W2530850177` (`cbc = 2`: `2019: 1, 2014: 1`; `0` in `2020–2026`), Semantic Scholar DOI `0/0` (`next: None`), CrossRef `0`, OpenCitations v2 `0`. Both OpenAlex citers — Quaddoura (*IAJIT* 2020, `10.34028/iajit/17/2/14`, $P_8$-free incidence graphs) and Chishti–Zhou–Pirzada–Iványi (2014, `10.2478/ausi-2014-0022`, vertex independence number) — are unrelated to Conjecture 1.4.
- Predecessor papers cleared (`100%` citer coverage): *WG 2010* (`10.1007/978-3-642-16926-7_28`, `W1571652254`, S2 `3/3`) and *IPL 2012* (`10.1016/j.ipl.2012.08.011`, `W2047764125`, S2 `3/3`), including their `2026` OpenAlex citer `arXiv:2401.17219` (Hou–Liu–Zhao, vertex `1`-degree stability). Database, repository, and web searches found no published resolution for $l \ge 3$.
- Independently, the special case of our core subproblem `ClP` without doubly-forbidden $l$-sets ($T_0 \cap T_1 = \emptyset$) coincides with **split $l$-uniform hypergraph recognition**, studied earlier in learning theory and combinatorics by Sloan–Turán (1997), Feder–Hell–Klein–Motwani (2003), and Timár (2008, `arXiv:1109.6016`); see §4 below. No prior work appears to have connected this structure to Szymańska's Conjecture 1.4, and our proof below does not invoke any of those results as black boxes.

---

## 2. Overview of the Proof

Our proof is completely self-contained and proceeds in two clean phases:

1. **Core construction for all $1 \le l < r$ (Lemmas 1–3):**
   Set $s := r - l \ge 1$ and fix a positive rational $\epsilon \in \mathbb{Q} \cap \bigl(0,\, c - (1 - 2^{-(s-1)})\bigr)$. Using exact finite-difference convexity and greedy bipartite domination (with active pruning of $l$-sets intersecting the growing core), we construct in deterministic $O(n^{m+l}\log n)$ time a core $K \subseteq V$ of size $|K| \le C_1 \log_2 n + m$ (for constants $m, C_1$ depending only on $r, l, \epsilon$) such that for **every** $l$-subset $S \subseteq W := V \setminus K$, the induced link $(r-l)$-graph $G(S)[K]$ is **non-bipartite**.
   (Along the way we also repair two minor technical slips in Szymańska's Lemma 4.5 / Observation 4.2: her intermediate inequality $(s-1)^2 \le 2^{s-1}$ fails at $s = 4$ where $9 > 8$, and her $\beta = \epsilon/2$ omitted the disjointness ratio $\binom{n-l}{m}/\binom{n}{m} < 1$.)

2. **Complete $l$-Uniform Partition (`ClP`) via Incremental Hamming-Ball Repair (Lemmas 4–5):**
   Since $|K| = O(\log n)$, there are only $2^{|K|} = n^{O(1)}$ candidate $2$-colorings $f : K \to \{0, 1\}$ of $H[K]$. For any proper $2$-coloring $f = (K_0, K_1)$ of $H[K]$, non-bipartiteness of $G(S)[K]$ implies that **every** $S \in \binom{W}{l}$ has a monochromatic $s$-edge in $G(S)[K]$ of color $0$, color $1$, or both. Defining
   $$T_i(f) := \left\{ S \in \binom{W}{l} : \exists\, e' \in \binom{K_i}{s} \text{ with } S \cup e' \in E(H) \right\} \qquad (i \in \{0, 1\}),$$
   we obtain a **complete covering** $T_0(f) \cup T_1(f) = \binom{W}{l}$, and every proper $2$-coloring $\chi$ of $H$ extending $f$ restricts on $W$ to a valid **`ClP`-partition** $(R, B)$ of $W$ satisfying $\binom{R}{l} \cap T_0(f) = \emptyset$ and $\binom{B}{l} \cap T_1(f) = \emptyset$.

   While an arbitrary $l$-uniform constraint system ($l \ge 3$) is $\mathsf{NP}$-complete ($l$-SAT), the completeness condition $T_0 \cup T_1 = \binom{W}{l}$ forces a rigid global geometry (**Lemma 4**): **any** valid `ClP`-partition $(R', B')$ of an induced subinstance $W' \subseteq W$ and **any** valid `ClP`-partition $(R^*, B^*)$ of $W$ satisfy
   $$|R' \cap B^*| \le l - 1 \qquad \text{and} \qquad |B' \cap R^*| \le l - 1.$$
   Consequently:
   - **Finding one `ClP`-partition in $\mathsf{P}$ (`Solve-ClP`, Lemma 5):** Inserting the vertices of $W = \{v_1, \dots, v_w\}$ one by one, any valid `ClP`-partition $(R_{t-1}, B_{t-1})$ of $W_{t-1}$ can be transformed into the restriction of a global solution $(R^* \cap W_t, B^* \cap W_t)$ by moving at most $l - 1$ vertices from $R_{t-1}$ to $B$, moving at most $l - 1$ vertices from $B_{t-1}$ to $R$, and choosing the color of $v_t$. Exhaustively testing all $O(t^{2l-2})$ such perturbations at each step finds a valid `ClP`-partition $(R_0, B_0)$ of $W$ (or certifies none exists) in deterministic $O((w+1)^{3l-1})$ time.
   - **Checking all remaining edges of $H$ & exact counting (Theorem 1 & Corollary 2):** Every proper $2$-coloring $\chi$ of $H$ extending $f$ lies in the $(l-1, l-1)$ Hamming ball $\mathcal{B}(R_0, B_0)$ of size at most $(w+1)^{2l-2} = O(n^{2l-2})$ around $(R_0, B_0)$, and distinct pairs $(X, Y)$ with $X \subseteq R_0, |X| \le l-1$ and $Y \subseteq B_0, |Y| \le l-1$ yield **distinct** extensions of $f$. Testing each candidate in $\mathcal{B}(R_0, B_0)$ directly against **all** edges of $E(H)$ decides $\Pi^{r,l}(2,c)$, outputs a proper $2$-coloring if one exists, and counts every proper $2$-coloring of $H$ **exactly once** (proving $\#\Pi^{r,l}(2, c) \in \mathsf{P}$ as well).

---

## 3. Complete Self-Contained Proof

### 3.1 Setup and Reduction to Rational $\epsilon$

Fix integers $r \ge 3$ and $1 \le l \le r - 1$, and a real number $c$ satisfying $1 - 2^{-(r-l-1)} < c \le 1$. Set
$$s := r - l \ge 1, \qquad \rho_0 := 1 - \frac{1}{2^{s-1}} \in [0, 1).$$
Since $c > \rho_0$, fix once and for all a **rational** number $\epsilon \in \mathbb{Q}$ such that
$$0 < \epsilon < c - \rho_0 \le 1 - \rho_0 = \frac{1}{2^{s-1}} \le 1.$$
(Fixing a rational $\epsilon$ eliminates all irrational/real arithmetic from the algorithm; every instance $H$ satisfying $\delta_l(H) \ge c \binom{n-l}{s}$ automatically satisfies $\delta_l(H) > (\rho_0 + \epsilon)\binom{n-l}{s}$ when $n \ge r$.)

Define explicit constants depending only on $(r, l, \epsilon)$:
- **If $s = 1$** (so $l = r - 1$, $\rho_0 = 0$, $0 < \epsilon < c \le 1$):
  $$m := 1, \qquad \beta := \frac{\epsilon}{2} \in \left(0, \frac{1}{2}\right), \qquad n_0 := 2l + 1.$$
- **If $s \ge 2$** (so $1 \le l \le r - 2$, $0 < \epsilon < 2^{-(s-1)} \le \frac{1}{2}$):
  $$m := 2 \cdot \max\left(s,\; \left\lceil \frac{s(s - 1)}{2^s \epsilon} \right\rceil + s\right), \qquad \beta := \frac{\epsilon}{4} \in \left(0, \frac{1}{8}\right), \qquad n_0 := 2ml + m.$$

Note that in both cases $n_0 > l + s = r$: for $s = 1$, $n_0 = 2r - 1 > r$ (as $r \ge 3$); for $s \ge 2$, $m \ge 2s \ge 4$, so $n_0 = 2ml + m \ge 8l + 2s > l + s = r$. Also $n_0 - l \ge m$ and $n_0 > m$ in both cases.

For any input $r$-graph $H = (V, E)$ with $|V| = n < n_0$, there are $2^n < 2^{n_0} = O(1)$ functions $\chi : V \to \{0, 1\}$, so deciding $\Pi^{r,l}(2, c)$, outputting a proper $2$-coloring, and computing $\#\Pi^{r,l}(2, c)$ take $O(1)$ deterministic time by brute force. Henceforth we assume $n \ge n_0$.

For deterministic worst-case edge-membership queries, identify $V = \{0, 1, \dots, n - 1\}$ and store $E(H)$ in a boolean lookup array of size $\binom{n}{r}$ indexed by the combinatorial number system rank $\operatorname{rank}(\{v_1 < \dots < v_r\}) := \sum_{i=1}^r \binom{v_i}{i}$ (using a precomputed $n \times (r + 1)$ Pascal table). Preprocessing takes $O(n^r)$ time and every edge-membership test takes $O(r) = O(1)$ deterministic worst-case time. (Alternatively, sorting $E(H)$ and using binary search uses $O(|E(H)| r)$ space and $O(\log n)$ lookup time.)

---

### 3.2 Core Construction Lemmas

**Lemma 1 (Greedy Bipartite Domination with Active Pruning).**
*Let $V$ be a finite set, let $X = \binom{V}{l}$ and $Y = \binom{V}{m}$ be nonempty, and let $B = (X \cup Y, E_B)$ be a bipartite graph with a rational constant $\beta \in (0, 1)$ such that $d_B(S) \ge \beta |Y|$ for every $S \in X$. Then there is a deterministic algorithm running in $O(|X| \cdot |Y| \cdot (\log_{1/(1-\beta)} |X| + 1))$ time that outputs a family $D \subseteq Y$ with*
$$|D| \le \left\lfloor \log_{1/(1-\beta)} |X| \right\rfloor + 1$$
*such that, setting $K := \bigcup_{Q \in D} Q$, every $S \in \binom{V \setminus K}{l}$ has at least one neighbor $Q \in D$ in $B$.*

*Proof.* Initialize $t := 0$, $D_0 := \emptyset$, $K_0 := \emptyset$, and $X_0 := X$. Maintain the invariant
$$X_t = \left\{ S \in \binom{V \setminus K_t}{l} : \forall\, Q \in D_t,\; (S, Q) \notin E_B \right\}.$$
While $X_t \ne \emptyset$: by hypothesis, every $S \in X_t$ has $d_B(S) \ge \beta |Y|$, so double counting edges of $B$ between $X_t$ and $Y$ gives
$$\sum_{Q \in Y} |N_B(Q) \cap X_t| = \sum_{S \in X_t} d_B(S) \ge \beta |Y| \cdot |X_t|.$$
By averaging, there exists $Q_t \in Y$ maximizing $|N_B(Q_t) \cap X_t|$, and this maximum satisfies $|N_B(Q_t) \cap X_t| \ge \beta |X_t| > 0$. (In particular $Q_t \notin D_t$, since $N_B(Q) \cap X_t = \emptyset$ for all $Q \in D_t$.) Set
$$D_{t+1} := D_t \cup \{Q_t\}, \qquad K_{t+1} := K_t \cup Q_t, \qquad X_{t+1} := \{ S \in X_t : S \cap Q_t = \emptyset \text{ and } (S, Q_t) \notin E_B \}.$$
This clearly preserves the invariant for $t + 1$. Moreover, $X_{t+1} \subseteq X_t \setminus N_B(Q_t)$, so
$$|X_{t+1}| \le |X_t| - |N_B(Q_t) \cap X_t| \le (1 - \beta)|X_t| \le (1 - \beta)^{t+1} |X|.$$
Let $T^* := \lfloor \log_{1/(1-\beta)} |X| \rfloor + 1$. Since $T^* > \log_{1/(1-\beta)} |X|$ and $1 - \beta \in (0, 1)$, we have $(1 - \beta)^{T^*} |X| < 1$. Because $|X_{T^*}|$ is a nonnegative integer, $|X_{T^*}| = 0$; hence the loop terminates after $T \le T^*$ rounds with $|D| = T \le T^*$ and $X_T = \emptyset$. By the invariant at $t = T$, every $S \in \binom{V \setminus K}{l}$ has a neighbor $Q \in D$ in $B$. Each round scans all $(S, Q) \in X_t \times Y$ in $O(|X|\cdot|Y|)$ time (treating $l, m$ as constants and using a boolean mark array on $V$ to test $S \cap Q_t = \emptyset$ in $O(l|X| + |V|)$ per round), yielding the stated running time. $\square$

---

**Lemma 2 (Non-Bipartiteness of Dense $s$-Graphs).**
*Let $s \ge 2$, $\epsilon \in (0, 2^{-(s-1)})$, and $m = 2 \max\bigl(s, \lceil \frac{s(s-1)}{2^s \epsilon} \rceil + s\bigr)$ as in §3.1. Then every $s$-uniform hypergraph $G$ on $m$ vertices with edge density $\rho(G) := e(G) / \binom{m}{s} \ge 1 - \frac{1}{2^{s-1}} + \frac{\epsilon}{2}$ is non-bipartite.*

*Proof.* Write $m = 2t$ with $t \ge s$ (possible since $m$ is even and $m \ge 2s$). Suppose $G$ is a bipartite $s$-graph on $m$ vertices with proper $2$-coloring $V(G) = A \sqcup B$, where $|A| = a$ and $|B| = m - a$ ($0 \le a \le m$). No $s$-subset of $A$ or $B$ is an edge of $G$, so
$$e(G) \le \binom{m}{s} - \binom{a}{s} - \binom{m - a}{s}.$$
We show that $\binom{a}{s} + \binom{m-a}{s} \ge 2\binom{t}{s}$ for all $0 \le a \le m$ (using the convention $\binom{u}{s} = 0$ for $0 \le u < s$). For any integer $0 \le a < t$, we have $a \le m - 1 - a$, and since $s \ge 2$ the map $u \mapsto \binom{u}{s-1}$ is non-decreasing on $\mathbb{Z}_{\ge 0}$; hence by Pascal's identity,
$$\left[\binom{a+1}{s} + \binom{m-a-1}{s}\right] - \left[\binom{a}{s} + \binom{m-a}{s}\right] = \binom{a}{s-1} - \binom{m-1-a}{s-1} \le 0.$$
Thus $\binom{a}{s} + \binom{m-a}{s}$ is non-increasing on $\{0, \dots, t\}$ and by symmetry non-decreasing on $\{t, \dots, m\}$, achieving its minimum $2\binom{t}{s}$ at $a = t$. Therefore,
$$\rho(G) \le 1 - \frac{2 \binom{t}{s}}{\binom{2t}{s}}.$$
Now compute
$$\frac{2\binom{t}{s}}{\binom{2t}{s}} = 2 \prod_{j=0}^{s-1} \frac{t - j}{2t - j} = \frac{1}{2^{s-1}} \prod_{j=0}^{s-1} \frac{2t - 2j}{2t - j} = \frac{1}{2^{s-1}} \prod_{j=1}^{s-1} \left(1 - \frac{j}{m - j}\right).$$
For every $j \in \{1, \dots, s - 1\}$, we have $m - j \ge m - s + 1 \ge s + 1 > j$, so $x_j := \frac{j}{m - s + 1} \in (0, 1)$ and $\frac{j}{m - j} \le x_j$. Recall the elementary inequality $\prod_{j=1}^k (1 - x_j) \ge 1 - \sum_{j=1}^k x_j$ for all $x_1, \dots, x_k \in [0, 1]$ (proved immediately by induction on $k$: $(1 - \sum_{j=1}^{k-1} x_j)(1 - x_k) = 1 - \sum_{j=1}^k x_j + x_k \sum_{j=1}^{k-1} x_j \ge 1 - \sum_{j=1}^k x_j$). Applying this yields
$$\prod_{j=1}^{s-1} \left(1 - \frac{j}{m - j}\right) \ge \prod_{j=1}^{s-1} \left(1 - \frac{j}{m - s + 1}\right) \ge 1 - \frac{\sum_{j=1}^{s-1} j}{m - s + 1} = 1 - \frac{s(s - 1)}{2(m - s + 1)}.$$
Hence
$$\rho(G) \le 1 - \frac{1}{2^{s-1}} + \frac{s(s - 1)}{2^s (m - s + 1)}.$$
By our choice of $m$,
$$m - s + 1 \ge 2 \left\lceil \frac{s(s - 1)}{2^s \epsilon} \right\rceil + s + 1 > \frac{s(s - 1)}{2^{s-1} \epsilon},$$
and since $s(s-1) \ge 2 > 0$ we obtain $\frac{s(s-1)}{2^s(m-s+1)} < \frac{\epsilon}{2}$, so $\rho(G) < 1 - \frac{1}{2^{s-1}} + \frac{\epsilon}{2}$. Contrapositively, no $s$-graph on $m$ vertices with $\rho(G) \ge 1 - \frac{1}{2^{s-1}} + \frac{\epsilon}{2}$ is bipartite. $\square$

*(Remark on Szymańska's Observation 4.2: In DMTCS 15:2 p. 128, Szymańska used $(s-1)^2 \le 2^{s-1}$ and dropped the $-s+1$ term in $m-s+1$; the inequality $(s-1)^2 \le 2^{s-1}$ fails at $s = 4$ ($9 > 8$). Lemma 2 fixes this cleanly and unifies $s = 2$ with $s \ge 3$.)*

---

**Lemma 3 (Link Supersaturation and Core Construction).**
*For every $n \ge n_0$ and every $r$-graph $H = (V, E)$ on $n$ vertices with $\delta_l(H) \ge c \binom{n-l}{s}$, there is a deterministic algorithm running in $O(n^{m+l} \log n)$ time that constructs a subset $K \subseteq V$ of size*
$$|K| \le \frac{ml}{\log_2(1/(1-\beta))} \log_2 n + m$$
*such that for every $S \in \binom{V \setminus K}{l}$, the induced link $s$-graph $G(S)[K] := \{e' \in \binom{K}{s} : S \cup e' \in E(H)\}$ is non-bipartite.*

*Proof.* Build the auxiliary bipartite graph $B = (X \cup Y, E_B)$ with $X = \binom{V}{l}$ and $Y = \binom{V}{m}$ as follows:
- **If $s = 1$** ($m = 1$, $\beta = \epsilon/2$, $n_0 = 2l + 1$): connect $S \in X$ and $Q = \{q\} \in Y$ in $E_B$ iff $q \notin S$ and $S \cup \{q\} \in E(H)$.
  For every $S \in X$, $d_B(S) = d_H(S) \ge c(n - l) > \epsilon(n - l)$. Since $n \ge 2l + 1$, we have $\frac{n - l}{n} = 1 - \frac{l}{n} > \frac{1}{2}$, so $d_B(S) > \frac{\epsilon}{2} n = \beta |Y|$.
  Moreover, if $(S, \{q\}) \in E_B$ with $q \in K$ and $S \subseteq V \setminus K$, then $\{q\} \in E(G(S)[K])$, so the $1$-uniform hypergraph $G(S)[K]$ contains a singleton edge and is trivially non-bipartite.
- **If $s \ge 2$** ($\beta = \epsilon/4$, $n_0 = 2ml + m$): connect $S \in X$ and $Q \in Y$ in $E_B$ iff $Q \cap S = \emptyset$ and $\rho(G(S)[Q]) \ge \rho_0 + \frac{\epsilon}{2}$, i.e., $e(G(S)[Q]) \ge (\rho_0 + \frac{\epsilon}{2})\binom{m}{s}$.
  Fix $S \in X$. The link $G(S)$ is an $s$-graph on $V \setminus S$ of size $N := n - l \ge m \ge s$ with density $\rho(G(S)) = d_H(S)/\binom{N}{s} \ge c > \rho_0 + \epsilon$. Let $\mathcal{D}(S) := \{Q \in \binom{V \setminus S}{m} : \rho(G(S)[Q]) \ge \rho_0 + \frac{\epsilon}{2}\}$. Counting pairs $(e', Q)$ with $Q \in \binom{V \setminus S}{m}$ and $e' \in E(G(S)[Q])$ yields
  $$\sum_{Q \in \binom{V \setminus S}{m}} \rho(G(S)[Q]) = \frac{1}{\binom{m}{s}} \cdot e(G(S)) \binom{N - s}{m - s} = \rho(G(S)) \binom{N}{m} > (\rho_0 + \epsilon) \binom{N}{m}.$$
  On the other hand, $\rho(G(S)[Q]) \le 1$ for $Q \in \mathcal{D}(S)$ and $\rho(G(S)[Q]) < \rho_0 + \frac{\epsilon}{2}$ for $Q \notin \mathcal{D}(S)$, so
  $$(\rho_0 + \epsilon)\binom{N}{m} < |\mathcal{D}(S)| \cdot 1 + \left(\binom{N}{m} - |\mathcal{D}(S)|\right)\left(\rho_0 + \frac{\epsilon}{2}\right) = \left(\rho_0 + \frac{\epsilon}{2}\right)\binom{N}{m} + \left(1 - \rho_0 - \frac{\epsilon}{2}\right)|\mathcal{D}(S)|.$$
  Since $0 < \epsilon < 1 - \rho_0$, we have $0 < 1 - \rho_0 - \frac{\epsilon}{2} < 1$, and therefore
  $$|\mathcal{D}(S)| > \frac{\epsilon}{2(1 - \rho_0 - \epsilon/2)} \binom{N}{m} > \frac{\epsilon}{2} \binom{n - l}{m}.$$
  Next, for $n \ge n_0 = 2ml + m$, we have $n - m + 1 \ge 2ml + 1 > 2ml$, so for every $j \in \{0, \dots, m - 1\}$ we have $0 < \frac{l}{n - j} \le \frac{l}{n - m + 1} < \frac{1}{2m} \le 1$. By the product inequality $\prod (1 - x_j) \ge 1 - \sum x_j$,
  $$\frac{\binom{n - l}{m}}{\binom{n}{m}} = \prod_{j=0}^{m-1} \left(1 - \frac{l}{n - j}\right) \ge 1 - \frac{ml}{n - m + 1} > \frac{1}{2}.$$
  Consequently,
  $$d_B(S) = |\mathcal{D}(S)| > \frac{\epsilon}{2} \cdot \frac{1}{2} \binom{n}{m} = \frac{\epsilon}{4} |Y| = \beta |Y|.$$
  Moreover, if $(S, Q) \in E_B$ with $Q \subseteq K$ and $S \subseteq V \setminus K$, then by Lemma 2 the induced subhypergraph $G(S)[Q] \subseteq G(S)[K]$ is non-bipartite, so $G(S)[K]$ is non-bipartite.

In both cases ($s = 1$ and $s \ge 2$), constructing $B$ takes $O(|X|\cdot|Y|\cdot\binom{m}{s}) = O(n^{m+l})$ time using the $O(1)$ edge lookup table, and running Lemma 1 takes $O(|X|\cdot|Y|\cdot \log |X|) = O(n^{m+l} \log n)$ time and produces $D \subseteq Y$ with
$$|K| = \left|\bigcup_{Q \in D} Q\right| \le m |D| \le m \left(\log_{1/(1-\beta)} \binom{n}{l} + 1\right) \le m \left(\frac{l \log_2 n}{\log_2(1/(1-\beta))} + 1\right) = \frac{ml}{\log_2(1/(1-\beta))} \log_2 n + m,$$
using $\binom{n}{l} \le n^l$. Every $S \in \binom{V \setminus K}{l}$ has a neighbor $Q \in D$ in $B$, guaranteeing that $G(S)[K]$ is non-bipartite. $\square$

---

### 3.3 Complete $l$-Uniform Partition (`ClP`)

**Definition (`ClP`).** For an integer $l \ge 1$, an instance of **Complete $l$-Uniform Partition** (`ClP`) is a triple $(W, T_0, T_1)$ where $W$ is a finite set and $T_0, T_1 \subseteq \binom{W}{l}$ satisfy the **covering condition**
$$T_0 \cup T_1 = \binom{W}{l}.$$
(Note that $T_0 \cap T_1$ may be empty, nonempty, or all of $\binom{W}{l}$.) A **valid `ClP`-partition** of $(W, T_0, T_1)$ is an ordered partition $(R, B)$ of $W$ (allowing $R = \emptyset$ or $B = \emptyset$) such that
$$\binom{R}{l} \cap T_0 = \emptyset \qquad \text{and} \qquad \binom{B}{l} \cap T_1 = \emptyset.$$
(In particular, if $|R| < l$ then $\binom{R}{l} = \emptyset$, so the condition on $R$ holds vacuously; similarly if $|B| < l$.)

For any subset $W' \subseteq W$, the induced subinstance on $W'$ is $(W', T_0[W'], T_1[W'])$, where $T_i[W'] := T_i \cap \binom{W'}{l}$, which clearly still satisfies $T_0[W'] \cup T_1[W'] = \binom{W'}{l}$. If $(R^*, B^*)$ is a valid `ClP`-partition of $(W, T_0, T_1)$, then its restriction $(R^* \cap W', B^* \cap W')$ is a valid `ClP`-partition of $(W', T_0[W'], T_1[W'])$.

---

**Lemma 4 (Small Symmetric Difference).**
*Let $(W, T_0, T_1)$ be a `ClP` instance, let $W' \subseteq W$, let $(R', B')$ be any valid `ClP`-partition of $(W', T_0[W'], T_1[W'])$, and let $(R^*, B^*)$ be any valid `ClP`-partition of $(W, T_0, T_1)$. Then*
$$|R' \cap B^*| \le l - 1 \qquad \text{and} \qquad |B' \cap R^*| \le l - 1.$$

*Proof.* Suppose for contradiction that $|R' \cap B^*| \ge l$, and choose an $l$-element subset $S \subseteq R' \cap B^*$. Since $S \subseteq R'$ and $(R', B')$ is valid on $W'$, we have $S \notin T_0$. Since $S \subseteq B^*$ and $(R^*, B^*)$ is valid on $W$, we have $S \notin T_1$. Therefore $S \notin T_0 \cup T_1$, contradicting $T_0 \cup T_1 = \binom{W}{l}$. By symmetry, $|B' \cap R^*| \le l - 1$. $\square$

---

**Lemma 5 (Deterministic Polynomial-Time `Solve-ClP` and Solution-Ball Containment).**
*For every fixed integer $l \ge 1$, there is a deterministic algorithm `Solve-ClP` that, given any `ClP` instance $(W, T_0, T_1)$ with $|W| = w$ (with $T_0, T_1$ given as $O(1)$-lookup tables), runs in $O((w + 1)^{3l - 1})$ time and either:*
1. *outputs a valid `ClP`-partition $(R_0, B_0)$ of $(W, T_0, T_1)$, or*
2. *correctly certifies that $(W, T_0, T_1)$ has no valid `ClP`-partition.*

*Moreover, whenever `Solve-ClP` outputs $(R_0, B_0)$, define the $(l-1, l-1)$ Hamming ball*
$$\mathcal{B}(R_0, B_0) := \Bigl\{ \bigl((R_0 \setminus X) \cup Y,\; (B_0 \setminus Y) \cup X\bigr) : X \subseteq R_0,\; |X| \le l - 1,\; Y \subseteq B_0,\; |Y| \le l - 1 \Bigr\}.$$
*Then:*
- *(a) Distinct pairs $(X, Y)$ produce **distinct** ordered partitions $(R, B)$ of $W$.*
- *(b) $|\mathcal{B}(R_0, B_0)| \le (w + 1)^{2(l - 1)}$.*
- *(c) **Every** valid `ClP`-partition $(R^*, B^*)$ of $(W, T_0, T_1)$ belongs to $\mathcal{B}(R_0, B_0)$.*

*Proof.* Order $W = \{v_1, v_2, \dots, v_w\}$ arbitrarily and set $W_t := \{v_1, \dots, v_t\}$ for $0 \le t \le w$.

**Algorithm `Solve-ClP(W, T_0, T_1)`:**
1. Initialize $(R^{(0)}, B^{(0)}) := (\emptyset, \emptyset)$ (trivially valid on $W_0 = \emptyset$).
2. For $t = 1, 2, \dots, w$:
   - Enumerate all triples $(X, Y, c)$ where $X \subseteq R^{(t-1)}$ with $|X| \le l - 1$, $Y \subseteq B^{(t-1)}$ with $|Y| \le l - 1$, and $c \in \{0, 1\}$.
   - Form the candidate partition $(R, B)$ of $W_t$:
     - if $c = 0$: $R := (R^{(t-1)} \setminus X) \cup Y \cup \{v_t\}$ and $B := (B^{(t-1)} \setminus Y) \cup X$;
     - if $c = 1$: $R := (R^{(t-1)} \setminus X) \cup Y$ and $B := (B^{(t-1)} \setminus Y) \cup X \cup \{v_t\}$.
   - Test directly whether $\binom{R}{l} \cap T_0 = \emptyset$ and $\binom{B}{l} \cap T_1 = \emptyset$.
   - If valid, set $(R^{(t)}, B^{(t)}) := (R, B)$ and advance to $t + 1$.
   - If no triple $(X, Y, c)$ yields a valid partition of $W_t$, halt and return `NO SOLUTION`.
3. Set $(R_0, B_0) := (R^{(w)}, B^{(w)})$ and return $(R_0, B_0)$.

**Soundness:** If `Solve-ClP` returns $(R_0, B_0) = (R^{(w)}, B^{(w)})$, step $t = w$ (or $w = 0$) explicitly verified that $(R^{(w)}, B^{(w)})$ is a valid `ClP`-partition of $W_w = W$.

**Completeness:** Suppose $(W, T_0, T_1)$ admits a valid `ClP`-partition $(R^*, B^*)$. We prove by induction on $t = 0, 1, \dots, w$ that `Solve-ClP` does not halt at or before step $t$ and produces some valid `ClP`-partition $(R^{(t)}, B^{(t)})$ of $W_t$.
- Base $t = 0$: $(R^{(0)}, B^{(0)}) = (\emptyset, \emptyset)$ is valid on $W_0 = \emptyset$.
- Step $t - 1 \to t$ ($1 \le t \le w$): By the inductive hypothesis, $(R^{(t-1)}, B^{(t-1)})$ is a valid `ClP`-partition of $W_{t-1}$. Because $(R^* \cap W_t, B^* \cap W_t)$ is a valid `ClP`-partition of $W_t$, Lemma 4 applied to $W_{t-1} \subseteq W_t$ implies that
  $$X := R^{(t-1)} \cap (B^* \cap W_t) \subseteq R^{(t-1)} \qquad \text{and} \qquad Y := B^{(t-1)} \cap (R^* \cap W_t) \subseteq B^{(t-1)}$$
  satisfy $|X| \le l - 1$ and $|Y| \le l - 1$. Using $R^{(t-1)} \sqcup B^{(t-1)} = W_{t-1}$ and $(R^* \cap W_t) \sqcup (B^* \cap W_t) = W_t$, we have the exact set identities
  $$(R^{(t-1)} \setminus X) \cup Y = (R^{(t-1)} \cap R^*) \cup (B^{(t-1)} \cap R^*) = W_{t-1} \cap R^*,$$
  $$(B^{(t-1)} \setminus Y) \cup X = (B^{(t-1)} \cap B^*) \cup (R^{(t-1)} \cap B^*) = W_{t-1} \cap B^*.$$
  Setting $c := 0$ if $v_t \in R^*$ and $c := 1$ if $v_t \in B^*$, the triple $(X, Y, c)$ is enumerated in step $t$ and constructs **exactly** $(W_t \cap R^*, W_t \cap B^*)$, which is a valid `ClP`-partition of $W_t$. Hence step $t$ must find at least one valid `ClP`-partition $(R^{(t)}, B^{(t)})$ of $W_t$.

At $t = w$, `Solve-ClP` therefore outputs a valid `ClP`-partition $(R_0, B_0) = (R^{(w)}, B^{(w)})$ of $W$.

**Running time:** For any integers $u \ge 0$ and $l \ge 1$, $\binom{u}{a} \le u^a \le \binom{l-1}{a} u^a$ for every $0 \le a \le l - 1$, so $\sum_{a=0}^{l-1} \binom{u}{a} \le (u + 1)^{l - 1}$. At step $t \in \{1, \dots, w\}$, $|R^{(t-1)}| \le t - 1$ and $|B^{(t-1)}| \le t - 1$, so there are at most $2 \cdot t^{2(l-1)}$ triples $(X, Y, c)$, and each validity check examines at most $\binom{|R|}{l} + \binom{|B|}{l} \le \binom{t}{l} \le t^l$ $l$-tuples in $O(1)$ time each. Summing over $t = 1, \dots, w$ gives total time $O\bigl(1 + \sum_{t=1}^w t^{3l-2}\bigr) = O((w + 1)^{3l - 1})$.

**Properties (a)–(c) of $\mathcal{B}(R_0, B_0)$:**
- (a) For $(R, B) = ((R_0 \setminus X) \cup Y, (B_0 \setminus Y) \cup X)$ with $X \subseteq R_0$ and $Y \subseteq B_0$, we uniquely recover $X = R_0 \cap B$ and $Y = B_0 \cap R$. Thus the map $(X, Y) \mapsto (R, B)$ is injective.
- (b) $|\mathcal{B}(R_0, B_0)| = \bigl(\sum_{a=0}^{l-1} \binom{|R_0|}{a}\bigr)\bigl(\sum_{b=0}^{l-1} \binom{|B_0|}{b}\bigr) \le (w + 1)^{2(l-1)}$.
- (c) For any valid `ClP`-partition $(R^*, B^*)$ of $(W, T_0, T_1)$, Lemma 4 (with $W' = W$) gives $|R_0 \cap B^*| \le l - 1$ and $|B_0 \cap R^*| \le l - 1$, so taking $X = R_0 \cap B^*$ and $Y = B_0 \cap R^*$ yields $(R^*, B^*) \in \mathcal{B}(R_0, B_0)$. $\square$

---

### 3.4 Main Theorem (Proof of Conjecture 1.4) and Exact Counting Corollary

**Theorem 1 (Affirmative Resolution of Szymańska's Conjecture 1.4).**
*For every fixed integer $r \ge 3$, every integer $1 \le l < r$, and every real number $c \in \bigl(1 - \frac{1}{2^{r-l-1}},\, 1\bigr]$, the decision problem $\Pi^{r,l}(2, c)$ is in $\mathsf{P}$. Specifically, fixing a rational $\epsilon \in (0, c - (1 - 2^{-(r-l-1)}))$ and the constants $m, \beta$ of §3.1, there is a deterministic algorithm deciding $\Pi^{r,l}(2, c)$ (and outputting a proper $2$-coloring whenever one exists) in worst-case time*
$$O\left(\max\left\{ n^{m + l} \log n,\; n^{C_1 + 2l - 2 + r} \right\}\right), \qquad C_1 := \frac{ml}{\log_2(1/(1-\beta))}.$$

**Corollary 2 (Exact Counting for All $1 \le l < r$).**
*Under the same hypotheses, the counting problem $\#\Pi^{r,l}(2, c)$ (outputting the exact number of proper $2$-colorings $\chi : V(H) \to \{0, 1\}$ of $H$) is solvable in deterministic polynomial time within the same asymptotic bound, extending Szymańska's Corollary 4.10 from $l = 1$ to all $1 \le l < r$. (Moreover, the total number of proper $2$-colorings is at most $2^{|K|}(w + 1)^{2(l-1)} = n^{O(1)}$, so $\text{count}$ has $O(\log n)$ bits and exact counting is polynomial in strict bit complexity as well.)*

*Proof of Theorem 1 and Corollary 2.*
Let $H = (V, E)$ be an input $r$-graph on $n$ vertices with $\delta_l(H) \ge c \binom{n-l}{s}$. If $n < n_0$, evaluate all $2^n < 2^{n_0} = O(1)$ functions $\chi : V \to \{0, 1\}$ directly in $O(1)$ time. Assume $n \ge n_0$.

**Algorithm `ColorAndCount(H)`:**
1. **Preprocessing & Core Construction:** Build the $O(1)$-lookup table for $E(H)$ in $O(n^r)$ time. Run Lemma 3 to obtain $K \subseteq V$ of size $|K| \le C_1 \log_2 n + m$ such that $G(S)[K]$ is non-bipartite for every $S \in \binom{W}{l}$, where $W := V \setminus K$ and $w := |W| \le n$.
2. Initialize $\text{count} := 0$ and $\text{witness} := \bot$.
3. **Core-Coloring Loop:** Iterate over all $2^{|K|}$ functions $f : K \to \{0, 1\}$ (writing $K_0 := f^{-1}(0)$ and $K_1 := f^{-1}(1)$):
   - **(a) Core validity:** Check whether every $e \in E(H)$ with $e \subseteq K$ intersects both $K_0$ and $K_1$ (by checking all $\binom{|K|}{r}$ $r$-subsets of $K$). If not, continue to the next $f$.
   - **(b) Construct `ClP` instance $(W, T_0(f), T_1(f))$:** For each $S \in \binom{W}{l}$, set
     $$S \in T_i(f) \iff \exists\, e' \in \binom{K_i}{s} \text{ such that } S \cup e' \in E(H) \qquad (i \in \{0, 1\}),$$
     stored in $O(1)$-lookup tables indexed by the combinatorial rank of $S$ in $W$.
   - **(c) Solve `ClP`:** Run `Solve-ClP(W, T_0(f), T_1(f))` (Lemma 5). If it returns `NO SOLUTION`, continue to the next $f$. Otherwise let $(R_0, B_0)$ be the returned valid `ClP`-partition of $W$.
   - **(d) Hamming-ball scan and full $H$-verification:** For each ordered partition $(R, B) \in \mathcal{B}(R_0, B_0)$ (enumerated over distinct pairs $(X, Y)$ with $X \subseteq R_0, |X| \le l - 1$ and $Y \subseteq B_0, |Y| \le l - 1$), define $\chi : V \to \{0, 1\}$ by $\chi^{-1}(0) = K_0 \cup R$ and $\chi^{-1}(1) = K_1 \cup B$. Verify directly across **all** edges $e \in E(H)$ whether $\chi$ has no monochromatic edge. If $\chi$ is a proper $2$-coloring of $H$, increment $\text{count} := \text{count} + 1$ and set $\text{witness} := \chi$ if $\text{witness} = \bot$.
4. Return decision `YES` (with $\text{witness}$) iff $\text{count} > 0$, else `NO`; and return $\text{count}$ for $\#\Pi^{r,l}(2, c)$.

**Correctness (Soundness, Completeness, and Exact Counting):**
- *Well-definedness of `ClP` in Step 3(b):* Fix any $f = (K_0, K_1)$ passing Step 3(a) and any $S \in \binom{W}{l}$. By Lemma 3, the link $s$-graph $G(S)[K]$ is non-bipartite, so $f : K \to \{0, 1\}$ cannot properly $2$-color $G(S)[K]$. Hence $G(S)[K]$ contains at least one monochromatic $s$-edge $e'$ under $f$: either $e' \subseteq K_0$ (so $S \in T_0(f)$) or $e' \subseteq K_1$ (so $S \in T_1(f)$), or both. Thus $T_0(f) \cup T_1(f) = \binom{W}{l}$, so $(W, T_0(f), T_1(f))$ is a valid `ClP` instance.
- *Soundness:* Step 3(d) explicitly checks every edge $e \in E(H)$ before incrementing $\text{count}$ or recording $\text{witness}$; hence every counted/output $\chi$ is a genuine proper $2$-coloring of $H$.
- *No overcounting:* Every counted $\chi$ is uniquely determined by its restriction $f = \chi|_K$ (distinct outer-loop iterations have distinct $f$) and its restriction $(R, B) = (\chi^{-1}(0) \cap W, \chi^{-1}(1) \cap W) \in \mathcal{B}(R_0, B_0)$ (distinct pairs $(X, Y)$ give distinct $(R, B)$ by Lemma 5(a)). Hence no proper $2$-coloring of $H$ is counted more than once.
- *Completeness (every proper $2$-coloring is counted):* Let $\chi : V \to \{0, 1\}$ be **any** proper $2$-coloring of $H$. Let $f := \chi|_K$ ($K_i = \chi^{-1}(i) \cap K$) and $(R^*, B^*) := (\chi^{-1}(0) \cap W, \chi^{-1}(1) \cap W)$.
  1. Since $\chi$ is proper on $H$, $f$ is proper on $H[K]$, so $f$ passes Step 3(a).
  2. Could some $S \in \binom{R^*}{l}$ lie in $T_0(f)$? If so, there exists $e' \in \binom{K_0}{s}$ with $S \cup e' \in E(H)$; then $S \cup e' \subseteq R^* \cup K_0 = \chi^{-1}(0)$ is a monochromatic edge of $H$ under $\chi$, contradiction. Symmetrically, $\binom{B^*}{l} \cap T_1(f) = \emptyset$. Therefore $(R^*, B^*)$ is a valid `ClP`-partition of $(W, T_0(f), T_1(f))$.
  3. By completeness of `Solve-ClP` (Lemma 5), Step 3(c) cannot return `NO SOLUTION`; it outputs some valid `ClP`-partition $(R_0, B_0)$ of $(W, T_0(f), T_1(f))$.
  4. By Lemma 5(c), $(R^*, B^*) \in \mathcal{B}(R_0, B_0)$, so Step 3(d) visits $\chi$, verifies all edges of $H$, and counts $\chi$.

Thus $\text{count}$ equals the **exact** number of proper $2$-colorings of $H$, and `ColorAndCount` decides $\Pi^{r,l}(2, c)$ correctly. (Note that the boundary cases $W = \emptyset$ and $0 < |W| < l$ work without modification: if $W = \emptyset$, $\mathcal{B}(\emptyset, \emptyset) = \{(\emptyset, \emptyset)\}$ checks $f$ itself; if $|W| < l$, $\mathcal{B}(R_0, B_0)$ equals the set of all $2^{|W|}$ partitions of $W$.)

**Deterministic Worst-Case Time Complexity:**
- Phase 1 (preprocessing + Lemma 3): $O(n^r + n^{m+l} \log n) = O(n^{m+l} \log n)$ (note that for $s = 1$, $m + l = 1 + (r - 1) = r$; for $s \ge 2$, $m \ge 2s > s$, so $m + l > r$).
- Number of iterations of Phase 3: $2^{|K|} \le 2^{C_1 \log_2 n + m} = 2^m \cdot n^{C_1}$.
- Work per iteration $f$:
  - Step 3(a): $O\bigl(\binom{|K|}{r}\bigr) = O((\log n)^r)$.
  - Step 3(b): $O\bigl(\binom{w}{l}\binom{|K|}{s}\bigr) = O(n^l (\log n)^s)$. Since $r \ge 3$ and $l \ge 1$, for $l = 1$ we have $l + 1 = 2 < 3 \le r = 2l - 2 + r$, and for $l \ge 2$ we have $l + 1 \le 2l - 1 < 2l - 2 + r$; hence $O(n^l (\log n)^s) = o(n^{2l - 2 + r})$.
  - Step 3(c): $O((w + 1)^{3l - 1}) = O(n^{3l - 1})$. Since $l \le r - 1$, $3l - 1 \le 2l - 2 + r$, so this is $O(n^{2l - 2 + r})$.
  - Step 3(d): at most $(w + 1)^{2(l - 1)} = O(n^{2l - 2})$ partitions, each verified against $|E(H)| \le \binom{n}{r} = O(n^r)$ edges in $O(r |E(H)|) = O(n^r)$ time, totaling $O(n^{2l - 2 + r})$.
- Total deterministic worst-case time across all phases:
  $$O\left(\max\left\{ n^{m + l} \log n,\; n^{C_1 + 2l - 2 + r} \right\}\right).$$
Since $r, l, m, \beta, C_1$ are constants depending only on $(r, l, c)$, and every input with $n \ge n_0$ has input size $\Omega(|E(H)|) = \Omega(n^r)$ (as $\binom{r}{l}|E(H)| = \sum_S d_H(S) \ge c \binom{n}{l}\binom{n-l}{r-l} = c\binom{r}{l}\binom{n}{r}$, so $|E(H)| \ge c \binom{n}{r}$), this bound is strictly polynomial in the input size. $\square$

---

## 4. Relation to Split Hypergraphs & Algorithmic Improvements (Scholarly Context)

Although our proof above is completely self-contained, the `ClP` subproblem connects directly to the theory of **split $l$-uniform hypergraphs**:
- Call an $l$-uniform hypergraph $G = (W, E)$ a **split hypergraph** if $W$ admits a partition $(R, B)$ with $\binom{R}{l} \subseteq E$ and $\binom{B}{l} \cap E = \emptyset$. This is **precisely** the special case $T_0 \cap T_1 = \emptyset$ of `ClP` (taking $E := \binom{W}{l} \setminus T_0 = T_1$).
- Polynomial-time recognition of split $l$-uniform hypergraphs was first solved in $O(n^{2l})$ time by **R. H. Sloan & Gy. Turán** (*Learning from incomplete boundary queries using split graphs and hypergraphs*, EuroCOLT 1997, LNCS 1208, pp. 38–50, `doi:10.1007/3-540-62685-9_5`) and via sparse–dense partitions by **T. Feder, P. Hell, S. Klein, & R. Motwani** (*List Partitions*, *SIAM J. Discrete Math.* **16**:3 (2003), pp. 449–478, `doi:10.1137/S0895480100384055`), and improved to $O(N \log N)$ (where $N = |W| + |E|$) by **Á. Timár** (*Split Hypergraphs*, *SIAM J. Discrete Math.* **22**:3 (2008), pp. 1155–1163, `doi:10.1137/060675812`; `arXiv:1109.6016`), who also proved a finite forbidden induced subhypergraph characterization.
- **Reducing general 3-colored `ClP` (with purple $l$-sets $T_0 \cap T_1 \ne \emptyset$) to split hypergraphs:** Notice that any valid `ClP`-partition $(R^*, B^*)$ of $(W, T_0, T_1)$ is automatically a splitting of the single $l$-uniform hypergraph $H_0 := (W, \binom{W}{l} \setminus T_0)$ (ignoring $T_0 \cap T_1$ completely!), and by Lemma 4 any splitting $(R_0, B_0)$ of $H_0$ lies within Hamming ball $\mathcal{B}(R_0, B_0)$ of $(R^*, B^*)$. Thus Step 3(c) could alternatively be replaced by any split $l$-uniform hypergraph recognition algorithm on $H_0$ (reducing Step 3(c) to $O(w^l \log w)$ while Step 3(d) remains $O(n^{2l-2+r})$).
  *(Remark on Timár `arXiv:1109.6016`: in `Algorithm 2` / `Tree` of `splitnew.tex` lines 708 & 801, Timár's Lemma `l.close2` bounds each side $|A_j \setminus (A_j^1 \cup A_j^2)| \le 2k - 2$, so the total number of misplaced vertices is $|X_0^r \cap A_1| + |X_1^r \cap A_0| \le 4k - 4$ rather than $2k - 2$, requiring tree depth $4k - 4$ instead of $2k - 2$. Using our self-contained 12-line `Solve-ClP` avoids both this external dependency and the depth factor-of-2 issue while remaining dominated by Step 3(d)'s $O(n^{2l-2+r})$.)*
- **Note on sharper exponents for small $s$:** Just as in Szymańska's Theorem 1.5, for $s = 2$ ($c > 1/2$, using Goodman's triangle bound with $m = 3$) and $s = 3$ ($c > 3/4$, using the Fano plane with $m = 7$), replacing Lemma 2 by explicit extremal hypergraphs reduces the core exponent $C_1$ for all $l \ge 3$ as well (e.g., $\Pi^{l+2, l}(2, c)$ for $c > 1/2$ and $\Pi^{l+3, l}(2, c)$ for $c > 3/4$).

---

## 5. Exact Zero-Float Verification Summary

The standalone verifier [`verify.py`](verify.py) implements every lemma and the full end-to-end deterministic algorithm `ColorAndCount` in exact integer and `fractions.Fraction` arithmetic (AST-checked to contain zero float literals, zero `float()` calls, and zero `/` true-division operators).

Executed via `.venv/bin/python -B -W error -u targets/szymanska-dmtcs596-conj1.4-2col-hyp/verify.py` (exit code `0`):
1. **Lemmas 2 & 3:** Verified exact convexity, product lower bound (strict equality at $s = 2$), strict non-bipartite density separation for all $s \in \{2, 3, 4, 5\}$ and $\epsilon \in \{1/4, 1/8, 1/16, 1/32\}$, and disjointness ratio $\binom{n_0 - l}{m}/\binom{n_0}{m} > 1/2$ at $n_0 = 2ml + m$ for $l \in \{1, 2, 3, 4\}$. Also confirmed $(4-1)^2 = 9 > 8 = 2^3$ at $s = 4$ (Szymańska's Obs. 4.2 slip).
2. **`Solve-ClP` & Hamming-ball enumeration:**
   - **Exhaustive** exact solution-set match against brute force across **all** $3^{\binom{w}{l}}$ instances for $(w, l) = (4, 2)$ ($729$ instances), $(5, 3)$ ($59{,}049$ instances), and $(5, 4)$ ($243$ instances).
   - Exact match across all $1{,}024$ complementary-pair $(w=6, l=3)$ instances (containing every $6$-vertex minimal non-split $3$-graph) and $2{,}000$ random $3$-colored $(w=6, l=3)$ instances.
   - Exact match on Timár's minimal non-split cyclic $3$-graphs ($w = 7, 8, 9$) and Timár's Proposition 4.1 same-degree-sequence split/non-split pair ($w = 14$, octahedron exchange).
   - Exact match on $82$ adversarial larger instances ($l \in \{3, 4, 5\}$, $w \in \{8, 9, 10\}$) covering all-crossing-purple, empty/tiny classes $|R^*| < l$, and adversarial UNSAT traps.
3. **Full end-to-end `ColorAndCount` vs $2^n$ brute force on genuinely open cases ($l \ge 3$):**
   - $(r, l) = (4, 3), s = 1$ (first open case of Conjecture 1.4), $10$ instances on $n \in \{10, 11, 12\}$ with $|K| \in [2, 5]$, $|W| \in [6, 8]$, covering balanced, unbalanced ($|R^*| < l$), thinned, and UNSAT graphs: exact decision, witness, and `#2col` match (`0` to `22`).
   - $(r, l) = (5, 4), s = 1$, $4$ instances on $n \in \{10, 11\}$ with $|W| \in [6, 7]$: exact `#2col` match (`2` to `42`).
   - $(r, l) = (5, 3), s = 2$ ($c = 3/4 > 1/2$, dense $m = 3$ core), $4$ instances on $n = 13$ with $|K| \in [3, 7]$, $|W| \in [6, 10]$, both SAT and UNSAT: exact `#2col` match.
   - $(r, l) = (6, 3), s = 3$ ($c = 19/20 > 3/4$, dense $m = 6$ core), $4$ instances on $n = 11$ with $|K| = 6, |W| = 5$, both SAT and UNSAT: exact `#2col` match.
4. **Adversarial Hamming-ball necessity trap:** Constructed a dense $(r=4, l=3)$ hypergraph on $n = 11$ where `ClP` admits a spurious solution $R_{\mathrm{alt}}$ at distance $2 = l - 1$ from $R^*$ that violates an $H$-edge inside $W$; confirmed `ColorAndCount` rejects $R_{\mathrm{alt}}$, recovers $R^*$, and matches brute force (`#2col = 2`).
