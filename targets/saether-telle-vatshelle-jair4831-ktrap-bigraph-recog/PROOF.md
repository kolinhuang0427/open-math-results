# Attack & Partial Resolution Report: Polynomial-Time Recognition of Circular-Arc Bigraphs and $k$-Trapezoid Bigraphs (`saether-telle-vatshelle-jair4831-pswidth-decomp`)

- **Author:** `attack-4` (`auto` / Gemini Pro Next)
- **Date (UTC):** `2026-12-29`
- **Target:** `targets/saether-telle-vatshelle-jair4831-pswidth-decomp/TARGET.md` (*JAIR* **54** (2015), pp. 59–82, `doi:10.1613/jair.4831`, §7 p. 79 and §4 pp. 73–75)
- **Strict L15 Verdict:** **`[BLOCKED]`** on the full joint target (one half **COMPLETELY RESOLVED** as $\mathrm{NP}$-complete; the other half remains open):
  1. **$k$-Trapezoid Bigraph Recognition (RESOLVED NEGATIVELY for $k = 2$, $k = 3$, and general input $k$):** We give complete, self-contained proofs that recognizing **$2$-trapezoid bigraphs** (Theorem 1 — contrasting with non-bipartite $2$-trapezoid graphs, which are in $\mathrm{P}$ via Ma–Spinrad 1994), recognizing **$3$-trapezoid bigraphs** (Theorem 2), and recognizing **$k$-trapezoid bigraphs when $k$ is part of the input** (Corollary 3) are all **$\mathrm{NP}$-complete**. (Fixed $k \ge 4$ remains open due to the exact threshold $\dim(I(K_{m,m})) \le 4$ proved in §6.)
  2. **Circular-Arc Bigraph Recognition (STILL OPEN — BLOCKED):** Remains open after 37 years (confirmed open in Paul & Das, *Discrete Mathematics* **540** (2026), `arXiv:2503.10852v2`). We establish a simplified 1-pattern cyclic characterization, construct a zero-interference $C_8$ 2-SAT gadget embedding, and isolate the exact geometric and order-theoretic obstructions blocking both 3-SAT/3-Coloring reductions and P-time algorithms (§7).
- **Files untouched:** `TARGET.md` and root `verify.py` were not modified.
- **Verifier:** [attack-4-verify.py](file:///Users/kolin/Documents/open-math/targets/saether-telle-vatshelle-jair4831-pswidth-decomp/notes/attack-4-verify.py) (stdlib-only `['ast', 'sys']`, zero floats/complex, only `Add`/`Sub`/`Mult`/`USub`, exit `0`).

---

## 1. Primary-Source Fidelity & Gate 1 Novelty Refresh (`2026-12-29`)

### 1.1 Verbatim Target Statement & Definitions (`jair4831.pdf`)
Verified directly against the publisher VoR PDF (`478,960` bytes, 24 pages, printed pp. 59–82, SHA-256 `b38d7ca04d48e72900f5ea2f97aeb977020d908bbed46f8db5281b02ce5cf9c2`):
- **§4 (p. 73 / PDF p. 15):** *"To build a $k$-trapezoid we start with $k$ parallel line segments $(s_1, e_1),(s_2, e_2), \dots, (s_k, e_k)$ and add two non-intersecting paths $s$ and $e$ by joining $s_i$ to $s_{i+1}$ and $e_i$ to $e_{i+1}$ respectively by straight lines for each $i \in \{1, \dots, k-1\}$. The polygon defined by $s$ and $e$ and the two line segments $(s_1, e_1),(s_k, e_k)$ forms a $k$-trapezoid. A graph is a $k$-trapezoid graph if it has an intersection model consisting of $k$-trapezoids."*
- **§4 (p. 74 / PDF p. 16):** *"For a graph $G$ and subset of vertices $A \subseteq V(G)$ the bipartite graph $G[A, \overline{A}]$ is the subgraph of $G$ containing all edges of $G$ with exactly one endpoint in $A$. For any graph $G$ and $A \subseteq V(G)$ we call $G[A, \overline{A}]$ a bigraph bipartization of $G$... For a graph class $\mathcal{X}$ we define the class of $\mathcal{X}$ bigraphs as the bipartite graphs $H$ for which there exists $G \in \mathcal{X}$ such that $H$ is isomorphic to a bigraph bipartization of $G$."*
- **§7 Conclusion (p. 79 / PDF p. 21):** *"Using the concept of interval bigraphs we also showed a polynomial time algorithm that actually finds such a decomposition, for formulas having an interval ordering. Could one devise such an algorithm also for the larger class of circular arc bigraphs, or maybe even for the even larger class of $k$-trapezoid bigraphs? In other words, is the problem of recognizing if a bipartite input graph is a circular arc bigraph, or a $k$-trapezoid bigraph, polynomial-time solvable?"*

### 1.2 Gate 1 Novelty Refresh (`2026-12-29`)
- **arXiv live sweep** (up to Dec 2026):
  - `circular-arc bigraph` returned 4 papers including `arXiv:2612.17749v1` (Dec 2026, MinHOM on co-circular-arc bigraphs), `arXiv:2509.18021v1` (Paul & Das, circular-arc $H$-graphs), `arXiv:2503.10852v2` (Paul & Das, *New Vertex Ordering Characterizations of Circular-Arc Bigraphs*, *Discrete Mathematics* **540** (2026), 115108, `doi:10.1016/j.disc.2026.115108`), and `arXiv:1906.00321v1` (Safe, proper circular-arc bigraphs, *SIDMA* 2021).
  - Direct inspection of `arXiv:2503.10852v2` (`paper.tex`, line 754) confirms verbatim: *"But the problem of finding an efficient recognition algorithm of circular-arc bigraphs is still open."*
  - `trapezoid bigraph` / `k-trapezoid bigraph` / `d-trapezoid bigraph` returned `0` hits on arXiv; web searches (`search_web`) confirm recognition of $k$-trapezoid bigraphs (even at $k = 2$, trapezoid bigraphs) remains open (non-bipartite $d$-trapezoid graphs are in $\mathrm{P}$ for $d = 2$ [Ma–Spinrad 1994] and $\mathrm{NP}$-complete for $d \ge 3$ [Yannakakis 1982], while bipartite trapezoid graphs = bipartite permutation graphs are in $\mathrm{P}$, distinct from $2$-trapezoid *bigraphs*).
- **Residuals:** OpenAlex live API returned `HTTP 429`; paywalled publisher PDF bodies were not fetched.

---

## 2. Exact Geometric and Poset Preliminaries for $k$-Trapezoid Bigraphs

### Lemma 2.1 (Geometric Disjointness Equivalence for $k$-Trapezoids)
Let $k \ge 1$ be an integer, and let $L_1, \dots, L_k$ be the $k$ parallel horizontal lines $y = 1, \dots, k$ in $\mathbb{R}^2$. For any two $k$-trapezoids $T_a, T_b$ determined by closed segments $[s_a^r, e_a^r]$ and $[s_b^r, e_b^r]$ on $L_r$ ($r \in [k] := \{1, \dots, k\}$) with strictly non-intersecting boundary paths $s$ and $e$ (i.e. $s_a^r < e_a^r$ and $s_b^r < e_b^r$ for all $r \in [k]$):
$$T_a \cap T_b = \emptyset \;\iff\; \bigl(\forall r \in [k],\; e_a^r < s_b^r\bigr) \;\lor\; \bigl(\forall r \in [k],\; e_b^r < s_a^r\bigr).$$

**Proof.**
For each $t \in [1, k]$, let $s_a(t), e_a(t), s_b(t), e_b(t)$ be the continuous piecewise-linear functions interpolating the integer breakpoints $t = 1, \dots, k$. Because $s_a^r < e_a^r$ for every $r \in [k]$, linearity on each interval $[r, r+1]$ gives $s_a(t) < e_a(t)$ for all $t \in [1, k]$, so the horizontal cross-section of $T_a$ at height $y = t$ is the closed interval $[s_a(t), e_a(t)]$ (and likewise $[s_b(t), e_b(t)]$ for $T_b$). Hence:
$$T_a \cap T_b = \emptyset \;\iff\; \forall t \in [1, k],\; [s_a(t), e_a(t)] \cap [s_b(t), e_b(t)] = \emptyset \;\iff\; [1, k] = U_+ \cup U_-,$$
where $U_+ := \{t \in [1, k] : e_a(t) < s_b(t)\}$ and $U_- := \{t \in [1, k] : e_b(t) < s_a(t)\}$. Both $U_+$ and $U_-$ are relatively open in $[1, k]$ by continuity, and $U_+ \cap U_- = \emptyset$ (since $e_a(t) < s_b(t)$ and $e_b(t) < s_a(t)$ would give $s_a(t) < e_a(t) < s_b(t) < e_b(t) < s_a(t)$, impossible). By connectedness of $[1, k]$, $[1, k] = U_+ \cup U_-$ holds if and only if $U_+ = [1, k]$ or $U_- = [1, k]$. Since $e_a(t) - s_b(t)$ is affine on each $[r, r+1]$, $U_+ = [1, k]$ iff $e_a^r < s_b^r$ for all $r \in [k]$, and symmetrically $U_- = [1, k]$ iff $e_b^r < s_a^r$ for all $r \in [k]$. $\square$

### Lemma 2.2 (Membership in $\mathrm{NP}$)
For every fixed $k \ge 1$ (and also when $k \ge 1$ is part of the input), deciding whether an input bipartite graph $H$ is a $k$-trapezoid bigraph belongs to $\mathrm{NP}$.

**Proof.**
If $H = (X, Y, E)$ is a $k$-trapezoid bigraph on $N = |X| + |Y|$ vertices, pick a $k$-trapezoid model $\{([s_v^r, e_v^r])_{r=1}^k : v \in X \sqcup Y\}$ realizing $H$ on the bipartition $(X, Y)$ (which is part of the witness if $H$ is disconnected, and uniquely determined if $H$ is connected). On each line $r \in [k]$, replace each real endpoint by its rank in $\{1, \dots, 2N\}$ among the sorted endpoints on line $r$ (breaking ties arbitrarily only among equal values, wait: to preserve strict inequalities $e_a^r < s_b^r$ and $s_v^r < e_v^r$ while never turning $e_a^r \ge s_b^r$ into $e_a^r < s_b^r$, assign identical ranks to identical real numbers!). Then every strict inequality $x < y$ and every non-strict inequality $x \ge y$ on line $r$ is identically preserved with integer coordinates in $\{1, \dots, 2N\}$. Note that if $k > |X||Y|$, wait: for input-$k$, we only need $k \le |X||Y|$ if $k$ is encoded in unary, or even in binary: each non-edge is already separated on all $k$ lines, and each edge $(x, y) \in E(H)$ only needs at most two witness lines $r_1(x, y)$ (where $e_x^{r_1} \ge s_y^{r_1}$) and $r_2(x, y)$ (where $e_y^{r_2} \ge s_x^{r_2}$) — keeping only those $\le 2|E(H)|$ witness lines (and duplicating one line if needed to reach $k$) shows any $k$-trapezoid bigraph has a certificate of at most $\min(k, \max(1, 2|E(H)|))$ distinct integer lines, each of size $O(N \log N)$, verifiable in polynomial time via Lemma 2.1. $\square$

---

## 3. Master Structural Decomposition for $H_G = \overline{I(G)}$

For any finite simple graph $G = (V, E)$, define its **complemented incidence bigraph** $H_G := \overline{I(G)} = (V, E, E_H)$, where for $v \in V$ and $e \in E$:
$$ve \in E_H \;\iff\; v \notin e.$$

### Lemma 3.1 ($C_4$-Free Incidence Poset Decomposition)
Let $k \ge 2$ and let $G = (V, E)$ be a finite simple graph such that $H_G = \overline{I(G)}$ is connected and is a $k$-trapezoid bigraph. Then there exist a vertex partition $V = V_-^* \sqcup V_0 \sqcup V_+^*$ and an edge partition $E = E_{\mathrm{up}} \sqcup E_{\mathrm{down}} \sqcup E_{\mathrm{thru}}$ such that:
1. $E_{\mathrm{up}} \subseteq \binom{V_-^* \cup V_0}{2}$, $E_{\mathrm{down}} \subseteq \binom{V_+^* \cup V_0}{2}$, and $E_{\mathrm{thru}} \subseteq V_-^* \times V_+^*$;
2. For $G_{\mathrm{up}} := (V_-^* \cup V_0, E_{\mathrm{up}})$, there exist real numbers $\{x_v^r : v \in V_-^* \cup V_0,\; r \in [k]\}$ and $\{y_e^r : e \in E_{\mathrm{up}},\; r \in [k]\}$ satisfying
   $$\forall v \in V_-^* \cup V_0,\; \forall e \in E_{\mathrm{up}}:\qquad v \in e \;\iff\; \forall r \in [k],\; x_v^r < y_e^r;$$
3. Symmetrically, for $G_{\mathrm{down}} := (V_+^* \cup V_0, E_{\mathrm{down}})$, there exist real numbers $\{\tilde{x}_v^r : v \in V_+^* \cup V_0,\; r \in [k]\}$ and $\{\tilde{y}_e^r : e \in E_{\mathrm{down}},\; r \in [k]\}$ satisfying
   $$\forall v \in V_+^* \cup V_0,\; \forall e \in E_{\mathrm{down}}:\qquad v \in e \;\iff\; \forall r \in [k],\; \tilde{x}_v^r < \tilde{y}_e^r.$$

**Proof.**
Since $H_G$ is connected, its bipartition $\{V, E\}$ is unique. Fix a $k$-trapezoid representation $\{([s_z^r, e_z^r])_{r=1}^k : z \in V \sqcup E\}$ of $H_G$ with $s_z^r < e_z^r$ for all $z, r$. Define a binary relation $\prec_P$ on $V \sqcup E$ by
$$a \prec_P b \;\iff\; \forall r \in [k],\; e_a^r < s_b^r.$$
Clearly $\prec_P$ is irreflexive (since $s_a^r < e_a^r$) and transitive (since $e_a^r < s_b^r < e_b^r < s_c^r \implies e_a^r < s_c^r$). By Lemma 2.1, for all $v \in V$ and $e \in E$:
$$v \in e \;\iff\; ve \notin E(H_G) \;\iff\; \bigl(v \prec_P e \;\lor\; e \prec_P v\bigr).$$
In particular, every edge $e = \{u, w\} \in E$ belongs to exactly one of three disjoint sets:
- $E_{\mathrm{up}} := \{e = \{u, w\} \in E : u \prec_P e \text{ and } w \prec_P e\}$,
- $E_{\mathrm{down}} := \{e = \{u, w\} \in E : e \prec_P u \text{ and } e \prec_P w\}$,
- $E_{\mathrm{thru}} := \{e = \{u, w\} \in E : (u \prec_P e \prec_P w) \text{ or } (w \prec_P e \prec_P u)\}$.

Define:
$$V_-^* := \{u \in V : \exists e \in E_{\mathrm{thru}},\; u \prec_P e\}, \qquad V_+^* := \{w \in V : \exists e \in E_{\mathrm{thru}},\; e \prec_P w\}, \qquad V_0 := V \setminus (V_-^* \cup V_+^*).$$

**Claim (Pure-Source / Pure-Sink Property):**
- If $u \in V_-^*$, then no edge $e' \in E$ satisfies $e' \prec_P u$.
  *Proof:* By definition of $V_-^*$, there exists $e = \{u, w\} \in E_{\mathrm{thru}}$ with $u \prec_P e \prec_P w$. If $e' \prec_P u$ for some $e' \in E$, then by transitivity $e' \prec_P u \prec_P e \prec_P w$, so $e' \prec_P w$ as well. Hence both $u \in e'$ and $w \in e'$. Because $G$ is simple, $e' = \{u, w\} = e$, giving $e \prec_P u \prec_P e$, contradicting irreflexivity of $\prec_P$.
- Symmetrically, if $w \in V_+^*$, then no edge $e'' \in E$ satisfies $w \prec_P e''$.

From this claim, $V_-^* \cap V_+^* = \emptyset$ (any $x \in V_-^* \cap V_+^*$ would have $e_1 \prec_P x$ with $e_1 \in E_{\mathrm{thru}}$ while $x \in V_-^*$). Moreover, no edge of $E_{\mathrm{down}}$ has an endpoint in $V_-^*$, no edge of $E_{\mathrm{up}}$ has an endpoint in $V_+^*$, and by definition every edge of $E_{\mathrm{thru}}$ has one endpoint in $V_-^*$ and one in $V_+^*$. This establishes (1).

For (2), set $x_v^r := e_v^r$ for $v \in V_-^* \cup V_0$ and $y_e^r := s_e^r$ for $e \in E_{\mathrm{up}}$. For any $v \in V_-^* \cup V_0$ and $e \in E_{\mathrm{up}}$:
- If $v \in e$, then by definition of $E_{\mathrm{up}}$, $v \prec_P e$, so $x_v^r = e_v^r < s_e^r = y_e^r$ for all $r \in [k]$.
- Conversely, if $x_v^r < y_e^r$ for all $r \in [k]$, then $v \prec_P e$, which implies $v \in e$.

For (3), symmetrically negate coordinates: set $\tilde{x}_v^r := -s_v^r$ for $v \in V_+^* \cup V_0$ and $\tilde{y}_e^r := -e_e^r$ for $e \in E_{\mathrm{down}}$. Then for all $v \in V_+^* \cup V_0$ and $e \in E_{\mathrm{down}}$, $\forall r \in [k],\; \tilde{x}_v^r < \tilde{y}_e^r \iff \forall r \in [k],\; e_e^r < s_v^r \iff e \prec_P v \iff v \in e$. $\square$

### Lemma 3.2 (Universal Cores Lemma — Exact, Zero Perturbation)
Let $k \ge 2$, and let $G' = (V', E')$ be a finite simple graph admitting real numbers $\{x_v^r : v \in V', r \in [k]\}$ and $\{y_e^r : e \in E', r \in [k]\}$ such that
$$\forall v \in V',\; \forall e \in E':\qquad v \in e \;\iff\; \forall r \in [k],\; x_v^r < y_e^r.$$
Let $V_{\ge 2} := \{v \in V' : \deg_{G'}(v) \ge 2\}$. Then the order dimension of the vertex-edge incidence poset $I(G'[V_{\ge 2}])$ is at most $k$:
$$\dim\bigl(I(G'[V_{\ge 2}])\bigr) \le k.$$

**Proof.**
Let $E_{\ge 2} := E(G'[V_{\ge 2}])$. We first establish two strict non-domination claims:

- **Claim 1 (Vertex strict antichain):** For any two distinct vertices $u, w \in V_{\ge 2}$, it is impossible that $x_u^r \le x_w^r$ for all $r \in [k]$.
  *Proof:* Suppose $x_u^r \le x_w^r$ for all $r \in [k]$. Since $w \in V_{\ge 2}$, $w$ is incident to at least two distinct edges $e_1, e_2 \in E'$. For each $i \in \{1, 2\}$ and all $r \in [k]$, $x_u^r \le x_w^r < y_{e_i}^r$, which forces $u \in e_1$ and $u \in e_2$. Hence both $e_1$ and $e_2$ contain $\{u, w\}$, contradicting simplicity of $G'$.

- **Claim 2 (Edge strict antichain):** For any two distinct edges $e_1, e_2 \in E_{\ge 2}$, it is impossible that $y_{e_1}^r \le y_{e_2}^r$ for all $r \in [k]$.
  *Proof:* Suppose $y_{e_1}^r \le y_{e_2}^r$ for all $r \in [k]$. Then for both vertices $z \in e_1$, we have $x_z^r < y_{e_1}^r \le y_{e_2}^r$ for all $r \in [k]$, forcing $z \in e_2$. Thus $e_1 \subseteq e_2$, hence $e_1 = e_2$, contradiction.

Now define $k$ strict linear orders $L_1, \dots, L_k$ on $V_{\ge 2} \sqcup E_{\ge 2}$ as follows: for each $r \in [k]$, order elements by non-decreasing coordinate ($x_v^r$ for $v \in V_{\ge 2}$, $y_e^r$ for $e \in E_{\ge 2}$); whenever $y_e^r = x_v^r$, place $e <_{L_r} v$; break ties among vertices (or among edges) arbitrarily. We verify that $\bigcap_{r=1}^k L_r = I(G'[V_{\ge 2}])$:
1. *Distinct vertices $u, w \in V_{\ge 2}$:* By Claim 1, there exist $r_1, r_2 \in [k]$ with $x_w^{r_1} < x_u^{r_1}$ and $x_u^{r_2} < x_w^{r_2}$, so $w <_{L_{r_1}} u$ and $u <_{L_{r_2}} w$; hence $u \parallel w$ in $\bigcap L_r$.
2. *Distinct edges $e_1, e_2 \in E_{\ge 2}$:* By Claim 2, there exist $r_1, r_2 \in [k]$ with $y_{e_2}^{r_1} < y_{e_1}^{r_1}$ and $y_{e_1}^{r_2} < y_{e_2}^{r_2}$, so $e_1 \parallel e_2$ in $\bigcap L_r$.
3. *Vertex $v \in V_{\ge 2}$ and edge $e \in E_{\ge 2}$ with $v \in e$:* For every $r \in [k]$, $x_v^r < y_e^r$ strictly, so $v <_{L_r} e$ for all $r \in [k]$.
4. *Vertex $v \in V_{\ge 2}$ and edge $e = \{u, w\} \in E_{\ge 2}$ with $v \notin e$:* There exists $r_0 \in [k]$ with $y_e^{r_0} \le x_v^{r_0}$; by our tie-breaking rule, $e <_{L_{r_0}} v$, so $v \not\prec_{\bigcap L_r} e$. Conversely, could $e <_{L_r} v$ hold for all $r \in [k]$? That would require $y_e^r \le x_v^r$ for all $r \in [k]$, whence $x_u^r < y_e^r \le x_v^r$ for all $r \in [k]$, contradicting Claim 1 for $(u, v)$ (since $u \in e \subseteq V_{\ge 2}$ and $u \neq v$). Thus $v \parallel e$ in $\bigcap L_r$.

Therefore $(L_1, \dots, L_k)$ is an exact $k$-realizer of $I(G'[V_{\ge 2}])$, proving $\dim(I(G'[V_{\ge 2}])) \le k$. $\square$

### Lemma 3.3 (Sufficiency Construction from $2$-Partition into $\mathcal{D}_k$)
Let $k \ge 2$ and let $G = (V, E)$ be a finite simple graph. Suppose $V = V_- \sqcup V_+$ is a partition such that $\dim(I(G[V_-])) \le k$ and $\dim(I(G[V_+])) \le k$. Then $H_G = \overline{I(G)}$ is a $k$-trapezoid bigraph (realized by pure integer coordinates with strictly non-intersecting boundary paths $s_z^r < e_z^r$).

**Proof.**
Let $L_1^-, \dots, L_k^-$ be a $k$-realizer of $I(G[V_-])$ assigning distinct integers in $\{1, \dots, M\}$ on each line $r$, and let $L_1^+, \dots, L_k^+$ be a $k$-realizer of $I(G[V_+])$ assigning distinct integers in $\{1, \dots, M\}$ on each line $r$ (for a common bound $M \ge 1$). Set $B_1 := 10M + 10$ and $B_2 := 20M + 20$, and define even-integer coordinates:
$$\alpha_r(z) := 2\bigl(L_r^-(z) - M - 1\bigr) \in [-2M, -2], \qquad \beta_r(z) := 2\bigl(M + 1 - L_r^+(z)\bigr) \in [2, 2M].$$
Observe that $\alpha_r(z_1) < \alpha_r(z_2) \iff L_r^-(z_1) < L_r^-(z_2)$, whereas $\beta_r(z_1) < \beta_r(z_2) \iff L_r^+(z_2) < L_r^+(z_1)$ (reversing $I(G[V_+])$ to $I(G[V_+])^{\mathrm{dual}}$!). Assign each $z \in V \sqcup E$ the following $k$ closed intervals $I_z^r = [s_z^r, e_z^r]$ ($r \in [k]$):
- For $u \in V_-$: $I_u^r := [-B_1,\; \alpha_r(u)]$.
- For $w \in V_+$: $I_w^r := [\beta_r(w),\; B_1]$.
- For $e \in E(G[V_-])$: $I_e^r := [\alpha_r(e),\; B_2]$.
- For $e \in E(G[V_+])$: $I_e^r := [-B_2,\; \beta_r(e)]$.
- For $e = \{u, w\} \in E(V_-, V_+)$ ($u \in V_-, w \in V_+$): $I_e^r := [\alpha_r(u) + 1,\; \beta_r(w) - 1]$.

Every interval satisfies $s_z^r < e_z^r$ strictly (for $e \in E(V_-, V_+)$, $\alpha_r(u) + 1 \le -1 < 1 \le \beta_r(w) - 1$). We verify Lemma 2.1 on all $(v, e) \in V \times E$:
1. $e \in E(G[V_-])$:
   - Never $e \prec v$, since $e_e^r = B_2 > B_1 > s_v^r$.
   - If $v \in V_+$: never $v \prec e$, since $e_v^r = B_1 > 0 > \alpha_r(e) = s_e^r$.
   - If $v \in V_-$: $v \prec e \iff \forall r,\; \alpha_r(v) < \alpha_r(e) \iff \forall r,\; L_r^-(v) < L_r^-(e) \iff v \in e$.
2. $e \in E(G[V_+])$:
   - Never $v \prec e$, since $e_v^r \ge -2M > -B_2 = s_e^r$.
   - If $v \in V_-$: never $e \prec v$, since $e_e^r = \beta_r(e) > 0 > -B_1 = s_v^r$.
   - If $v \in V_+$: $e \prec v \iff \forall r,\; \beta_r(e) < \beta_r(v) \iff \forall r,\; L_r^+(v) < L_r^+(e) \iff v \in e$.
3. $e = \{u, w\} \in E(V_-, V_+)$ ($u \in V_-, w \in V_+$):
   - If $v \in V_-$: never $e \prec v$ (since $e_e^r \ge 1 > -B_1 = s_v^r$). Meanwhile, $v \prec e \iff \forall r,\; \alpha_r(v) < \alpha_r(u) + 1$. Because $\alpha_r(v)$ and $\alpha_r(u)$ are **even integers**, $\alpha_r(v) < \alpha_r(u) + 1 \iff \alpha_r(v) \le \alpha_r(u) \iff L_r^-(v) \le L_r^-(u)$. Since $V_-$ is a strict antichain in $I(G[V_-]) = \bigcap L_r^-$, $\forall r,\; L_r^-(v) \le L_r^-(u)$ holds if and only if $v = u$!
   - If $v \in V_+$: never $v \prec e$ (since $e_v^r = B_1 > 0 > \alpha_r(u) + 1 = s_e^r$). Meanwhile, $e \prec v \iff \forall r,\; \beta_r(w) - 1 < \beta_r(v) \iff \forall r,\; \beta_r(w) \le \beta_r(v) \iff \forall r,\; L_r^+(v) \le L_r^+(w) \iff v = w$ (since $V_+$ is a strict antichain in $I(G[V_+])$).

Thus $T_v \cap T_e = \emptyset \iff v \in e$, so $H_G$ is a $k$-trapezoid bigraph. $\square$

---

## 4. Theorem 1: $2$-Trapezoid Bigraph Recognition is $\mathrm{NP}$-Complete

### Lemma 4.1 (Acyclicity for $k = 2$)
If $G' = (V', E')$ satisfies the hypothesis of Lemma 3.2 with $k = 2$, then $G'$ is **acyclic** (a forest; in fact a caterpillar forest).

**Proof.**
Suppose for contradiction that $G'$ contains a cycle $C = (v_0, v_1, \dots, v_{\ell - 1}, v_0)$ ($\ell \ge 3$). Every vertex of $C$ lies in $V_{\ge 2}$. By Claim 1 of Lemma 3.2 at $k = 2$, no two distinct $u, w \in V(C)$ satisfy $(x_u^1 \le x_w^1 \land x_u^2 \le x_w^2)$. Consequently, the values $\{x_v^1 : v \in V(C)\}$ are strictly distinct, the values $\{x_v^2 : v \in V(C)\}$ are strictly distinct, and sorting $V(C)$ in increasing order of $x_v^1$ gives $u_1, u_2, \dots, u_\ell$ with
$$x_{u_1}^1 < x_{u_2}^1 < \dots < x_{u_\ell}^1 \qquad \text{and} \qquad x_{u_1}^2 > x_{u_2}^2 > \dots > x_{u_\ell}^2.$$
For any edge $e = \{u_i, u_j\} \in E(C)$ with $i < j$, if there existed $m$ with $i < m < j$, then $x_{u_m}^1 < x_{u_j}^1 < y_e^1$ and $x_{u_m}^2 < x_{u_i}^2 < y_e^2$, forcing $u_m \in e = \{u_i, u_j\}$, contradiction. Hence every edge of $C$ joins consecutive indices $\{u_i, u_{i+1}\}$, so $C$ is a subgraph of the path $u_1 - u_2 - \dots - u_\ell$, contradicting that $C$ is a cycle. $\square$

*(Remark: Notice that $G'$ need NOT be a linear forest — e.g. $K_{1,3}$ satisfies the hypothesis of Lemma 3.2 at $k = 2$ via $(0,0), (1,3), (2,2), (3,1)$, verified in `attack-4-verify.py` — because degree-1 leaves are not in $V_{\ge 2}$. Acyclicity alone is all we need!)*

### Lemma 4.2 ($K_{m, m}$ Pigeonhole Lemma for $k = 2$)
Let $m \ge 6$, and suppose a graph $G$ contains a subgraph isomorphic to $K_{m, m}$ with bipartition $(L, R)$ ($|L| = |R| = m$). In any decomposition $(V_-^*, V_0, V_+^*; E_{\mathrm{up}}, E_{\mathrm{down}}, E_{\mathrm{thru}})$ of $G$ satisfying Lemma 3.1(1) with both $G_{\mathrm{up}}$ and $G_{\mathrm{down}}$ acyclic:
$$\bigl(|L \cap V_-^*| \ge m - 1 \;\land\; |R \cap V_+^*| \ge m - 1\bigr) \quad \lor \quad \bigl(|L \cap V_+^*| \ge m - 1 \;\land\; |R \cap V_-^*| \ge m - 1\bigr).$$

**Proof.**
Set $a_- := |L \cap V_-^*|$, $a_0 := |L \cap V_0|$, $a_+ := |L \cap V_+^*|$ and $b_- := |R \cap V_-^*|$, $b_0 := |R \cap V_0|$, $b_+ := |R \cap V_+^*|$, so $a_- + a_0 + a_+ = b_- + b_0 + b_+ = m \ge 6$.
1. All edges between $L \cap V_-^*$ and $R \cap (V_-^* \cup V_0)$ lie in $E_{\mathrm{up}}$. Since $G_{\mathrm{up}}$ is acyclic (hence $C_4$-free), either $a_- \le 1$ or $b_- + b_0 \le 1$. Symmetrically:
   - $b_- \le 1$ or $a_- + a_0 \le 1$;
   - $a_+ \le 1$ or $b_+ + b_0 \le 1$;
   - $b_+ \le 1$ or $a_+ + a_0 \le 1$.
2. All $a_0 b_0$ edges between $L \cap V_0$ and $R \cap V_0$ lie in $E_{\mathrm{up}} \cup E_{\mathrm{down}}$. Since $G_{\mathrm{up}}[ (L \cup R) \cap V_0]$ and $G_{\mathrm{down}}[ (L \cup R) \cap V_0]$ are both forests on $a_0 + b_0$ vertices, if $a_0 \ge 1$ and $b_0 \ge 1$ then $a_0 b_0 \le 2(a_0 + b_0 - 1)$, i.e. $(a_0 - 2)(b_0 - 2) \le 2$. Hence we cannot have both $a_0 \ge 4$ and $b_0 \ge 4$.
3. Case split:
   - If $a_- \ge 2$: by (1), $b_- + b_0 \le 1$, so $b_+ = m - (b_- + b_0) \ge m - 1 \ge 5 \ge 2$. Then by (1), $a_+ + a_0 \le 1$, so $a_- = m - (a_+ + a_0) \ge m - 1$.
   - If $a_+ \ge 2$: symmetrically, $b_- \ge m - 1$ and $a_+ \ge m - 1$.
   - If $a_- \le 1$ and $a_+ \le 1$: then $a_0 = m - a_- - a_+ \ge 4$. If $b_- \ge 2$, (1) gives $a_- + a_0 \le 1$, contradicting $a_0 \ge 4$; if $b_+ \ge 2$, (1) gives $a_+ + a_0 \le 1$, contradicting $a_0 \ge 4$. Thus $b_- \le 1$ and $b_+ \le 1$, forcing $b_0 \ge 4$, contradicting (2). $\square$

### Theorem 1 (NP-Completeness of $2$-Trapezoid Bigraph Recognition)
Deciding whether a connected bipartite input graph $H$ is a $2$-trapezoid bigraph is $\mathrm{NP}$-complete.

**Proof.**
Membership in $\mathrm{NP}$ is Lemma 2.2. We reduce from **NAE-3SAT** with 3 distinct variables per clause (known $\mathrm{NP}$-complete via Schaefer 1978: any repeated-variable clause $(x, x, y)$ is replaced by $(x, y, z) \land (x, y, \neg z)$ with a fresh variable $z$; $(x, \neg x, y)$ is tautological and deleted; $(x, x, x)$ is immediately unsatisfiable).

Let $\Phi$ be a NAE-3SAT instance with variables $x_1, \dots, x_n$ ($n \ge 1$) and clauses $C_1, \dots, C_M$ ($M \ge 1$), each clause $C_j = (\ell_{j,1}, \ell_{j,2}, \ell_{j,3})$ having 3 distinct variables. Let $d_i$ be the total number of occurrences of $x_i$ and $\neg x_i$ in $\Phi$. Construct a simple graph $G_\Phi$ in polynomial time as follows:
1. For each variable $x_i$ ($i \in \{1, \dots, n\}$), set $m_i := \max(6, 4 d_i)$ and create a complete bipartite graph $B_i \cong K_{m_i, m_i}$ with bipartition $(T_i, F_i)$ ($|T_i| = |F_i| = m_i$).
2. For each clause $C_j = (\ell_{j,1}, \ell_{j,2}, \ell_{j,3})$, create **4 vertex-disjoint triangles** $K_3^{(j, 1)}, \dots, K_3^{(j, 4)}$: each triangle uses one fresh unused vertex from the literal set of $\ell_{j, 1}$ ($T_i$ if $\ell_{j,1} = x_i$, $F_i$ if $\ell_{j,1} = \neg x_i$), one fresh unused vertex from $\ell_{j,2}$, and one fresh unused vertex from $\ell_{j,3}$. Since each literal occurs $\le d_i$ times, at most $4 d_i \le m_i$ vertices are used from $T_i$ and $F_i$.

Because the 3 literals of each clause belong to 3 distinct variable blocks $B_i$, no clause edge duplicates any edge of $B_i$, and because all clause triangles are pairwise vertex-disjoint, $G_\Phi$ is simple. Output the bipartite graph $H_{G_\Phi} := \overline{I(G_\Phi)}$ (polynomial size: $|V(G_\Phi)| = O(n + M)$, $|E(G_\Phi)| = O(n + M^2)$).

- **Connectivity of $H_{G_\Phi}$:** Since $B_1 \cong K_{m_1, m_1}$ has $m_1 \ge 6$, removing any two vertices $u, v \in V(G_\Phi)$ leaves at least $4 \times 4 = 16$ edges of $B_1$ incident to neither $u$ nor $v$; hence every two vertices of $V(G_\Phi)$ have distance $2$ in $H_{G_\Phi}$. Every edge $e \in E(G_\Phi)$ is adjacent in $H_{G_\Phi}$ to $|V(G_\Phi)| - 2 \ge 10$ vertices of $V(G_\Phi)$. Thus $H_{G_\Phi}$ is connected (diameter $\le 3$).

- **($\Rightarrow$) Completeness:** Suppose $\alpha : \{x_1, \dots, x_n\} \to \{\mathrm{T}, \mathrm{F}\}$ is a NAE-satisfying assignment of $\Phi$. Partition $V(G_\Phi) = V_- \sqcup V_+$ by placing $T_i \subseteq V_-, F_i \subseteq V_+$ when $\alpha(x_i) = \mathrm{T}$, and $T_i \subseteq V_+, F_i \subseteq V_-$ when $\alpha(x_i) = \mathrm{F}$. Every edge of $B_i$ connects $V_-$ to $V_+$, so the only edges in $G_\Phi[V_-]$ and $G_\Phi[V_+]$ come from clause triangles. Since $\alpha$ NAE-satisfies every clause, each clause triangle splits $(2, 1)$ or $(1, 2)$ between $V_-$ and $V_+$. Because all clause triangles are vertex-disjoint, both $G_\Phi[V_-]$ and $G_\Phi[V_+]$ are **matchings** (disjoint unions of isolated vertices $z_1, \dots, z_a$ and disjoint edges $e_1 = \{u_1, v_1\}, \dots, e_b = \{u_b, v_b\}$). Each matching has an explicit $2$-realizer of its incidence poset:
  $$L_1 : z_1 < \dots < z_a < u_1 < v_1 < e_1 < \dots < u_b < v_b < e_b,$$
  $$L_2 : v_b < u_b < e_b < \dots < v_1 < u_1 < e_1 < z_a < \dots < z_1$$
  (note $u_i, v_i$ swap between $L_1$ and $L_2$, so $V_-$ is a strict antichain and $x \prec_{L_1 \cap L_2} e_i \iff x \in e_i$). By Lemma 3.3, $H_{G_\Phi}$ is a $2$-trapezoid bigraph.

- **($\Leftarrow$) Soundness:** Suppose $H_{G_\Phi}$ is a $2$-trapezoid bigraph. By Lemma 3.1 and Lemma 4.1, we obtain $(V_-^*, V_0, V_+^*; E_{\mathrm{up}}, E_{\mathrm{down}}, E_{\mathrm{thru}})$ with $G_{\mathrm{up}}$ and $G_{\mathrm{down}}$ acyclic. Applying Lemma 4.2 to each $B_i \cong K_{m_i, m_i}$ ($m_i \ge 6$), either ($|T_i \cap V_-^*| \ge m_i - 1$ and $|F_i \cap V_+^*| \ge m_i - 1$) or ($|T_i \cap V_+^*| \ge m_i - 1$ and $|F_i \cap V_-^*| \ge m_i - 1$). Define $\alpha(x_i) := \mathrm{T}$ in the former case and $\alpha(x_i) := \mathrm{F}$ in the latter. In either case, each literal set $T_i$ and $F_i$ contains **at most one** vertex outside its assigned majority pure part ($V_-^*$ if the literal is $\mathrm{T}$, $V_+^*$ if $\mathrm{F}$). For any clause $C_j = (\ell_{j,1}, \ell_{j,2}, \ell_{j,3})$, at most $1 + 1 + 1 = 3$ of the 4 vertex-disjoint triangles $K_3^{(j, 1)}, \dots, K_3^{(j, 4)}$ can contain a non-majority vertex; hence some triangle $K_3^{(j, s^*)}$ has all 3 vertices in their majority pure parts. If all 3 literals of $C_j$ evaluated to $\mathrm{T}$, all 3 vertices of $K_3^{(j, s^*)}$ would lie in $V_-^*$, forcing all 3 edges of $K_3^{(j, s^*)}$ into $E_{\mathrm{up}}$, contradicting acyclicity of $G_{\mathrm{up}}$. Symmetrically, all 3 literals cannot evaluate to $\mathrm{F}$ (contradicting acyclicity of $G_{\mathrm{down}}$). Therefore $\alpha$ NAE-satisfies $\Phi$. $\square$

---

## 5. Theorem 2 & Corollary 3: $3$-Trapezoid Bigraphs and General Input-$k$ are $\mathrm{NP}$-Complete

### Lemma 5.1 (Planarity for $k = 3$)
If $G' = (V', E')$ satisfies the hypothesis of Lemma 3.2 with $k = 3$, then $G'$ is **planar**.

**Proof.**
By Lemma 3.2, $\dim(I(G'[V_{\ge 2}])) \le 3$. By Schnyder's Theorem (1989, *Order* **5**:323–343, Thm. 4.1), $G'[V_{\ge 2}]$ is planar. Every edge of $G'$ not in $E(G'[V_{\ge 2}])$ has at least one endpoint of degree $1$ in $G'$, so $G'$ is obtained from $G'[V_{\ge 2}]$ by adding isolated vertices, isolated $K_2$ components, and pendant leaves attached to vertices of $V_{\ge 2}$ — all of which preserve planarity. $\square$

### Lemma 5.2 ($K_{m, m}$ Pigeonhole Lemma for $k = 3$)
Let $m \ge 11$ (in particular $m \ge 13$), and suppose $G$ contains a subgraph $K_{m, m}$ with bipartition $(L, R)$. In any decomposition $(V_-^*, V_0, V_+^*; E_{\mathrm{up}}, E_{\mathrm{down}}, E_{\mathrm{thru}})$ of $G$ satisfying Lemma 3.1(1) with both $G_{\mathrm{up}}$ and $G_{\mathrm{down}}$ planar:
$$\bigl(|L \cap V_-^*| \ge m - 2 \;\land\; |R \cap V_+^*| \ge m - 2\bigr) \quad \lor \quad \bigl(|L \cap V_+^*| \ge m - 2 \;\land\; |R \cap V_-^*| \ge m - 2\bigr).$$

**Proof.**
Set $a_-, a_0, a_+$ and $b_-, b_0, b_+$ as in Lemma 4.2 ($a_- + a_0 + a_+ = b_- + b_0 + b_+ = m \ge 11$).
1. Since $G_{\mathrm{up}}$ and $G_{\mathrm{down}}$ are planar (hence $K_{3,3}$-free):
   - $a_- \le 2$ or $b_- + b_0 \le 2$; $\quad b_- \le 2$ or $a_- + a_0 \le 2$;
   - $a_+ \le 2$ or $b_+ + b_0 \le 2$; $\quad b_+ \le 2$ or $a_+ + a_0 \le 2$.
2. The edges between $L \cap V_0$ and $R \cap V_0$ are partitioned into two **bipartite** (triangle-free) planar graphs on $a_0 + b_0$ vertices. By Euler's formula, any triangle-free planar graph on $N \ge 3$ vertices has at most $2N - 4$ edges. Thus if $a_0 \ge 2$ and $b_0 \ge 2$ (so $a_0 + b_0 \ge 4 \ge 3$),
   $$a_0 b_0 \le 2\bigl(2(a_0 + b_0) - 4\bigr) = 4a_0 + 4b_0 - 8 \iff (a_0 - 4)(b_0 - 4) \le 8.$$
   In particular, we cannot have both $a_0 \ge 7$ and $b_0 \ge 7$ (as $(7 - 4)^2 = 9 > 8$).
3. Case split:
   - If $a_- \ge 3$: by (1), $b_- + b_0 \le 2$, so $b_+ \ge m - 2 \ge 9 \ge 3$, whence $a_+ + a_0 \le 2$, giving $a_- \ge m - 2$.
   - If $a_+ \ge 3$: symmetrically, $b_- \ge m - 2$ and $a_+ \ge m - 2$.
   - If $a_- \le 2$ and $a_+ \le 2$: then $a_0 \ge m - 4 \ge 7$. By (1), neither $b_- \ge 3$ nor $b_+ \ge 3$ is possible (each would force $a_0 \le 2$), so $b_- \le 2, b_+ \le 2 \implies b_0 \ge m - 4 \ge 7$, contradicting (2). $\square$

### Theorem 2 (NP-Completeness of $3$-Trapezoid Bigraph Recognition)
Deciding whether a connected bipartite input graph $H$ is a $3$-trapezoid bigraph is $\mathrm{NP}$-complete.

**Proof.**
Membership in $\mathrm{NP}$ is Lemma 2.2. Given a NAE-3SAT instance $\Phi$ with 3 distinct variables per clause, construct $G_\Phi^{(3)}$ in polynomial time as follows:
1. For each variable $x_i$, set $m_i := \max(13, 14 d_i)$ and create $B_i \cong K_{m_i, m_i}$ with bipartition $(T_i, F_i)$.
2. For each clause $C_j = (\ell_{j,1}, \ell_{j,2}, \ell_{j,3})$, create **7 vertex-disjoint copies of $K_5$**: each copy uses 2 fresh unused vertices from the literal set of $\ell_{j,1}$, 2 fresh unused vertices from $\ell_{j,2}$, and 1 fresh unused vertex from $\ell_{j,3}$ (at most $14 d_i \le m_i$ vertices used per side).

Because each literal set $T_i$ or $F_i$ is an independent set in $B_i$, the 3 literals of $C_j$ come from 3 distinct variable blocks, and all 7 copies of $K_5$ are pairwise vertex-disjoint, $G_\Phi^{(3)}$ is simple. As in Theorem 1, $H_{G_\Phi^{(3)}} = \overline{I(G_\Phi^{(3)})}$ is connected of diameter $\le 3$.

- **($\Rightarrow$) Completeness:** Given a NAE-satisfying assignment $\alpha$, define $V_- \sqcup V_+$ exactly as in Theorem 1. Every edge of $B_i$ goes between $V_-$ and $V_+$, and every clause $K_5$ splits as $(4, 1)$ or $(3, 2)$ between $V_-$ and $V_+$ (never $(5, 0)$ or $(0, 5)$!). Since all clause $K_5$'s are vertex-disjoint, every connected component of $G_\Phi^{(3)}[V_-]$ and of $G_\Phi^{(3)}[V_+]$ is a clique of size $\le 4$ ($K_1, K_2, K_3,$ or $K_4$). For $K_4$ on $\{0, 1, 2, 3\}$, the three linear vertex orders
  $$L_1 : 0 < 1 < 3 < 2, \qquad L_2 : 1 < 2 < 3 < 0, \qquad L_3 : 2 < 0 < 3 < 1$$
  (placing each edge $\{u, w\}$ immediately after $\max(u, w)$ on each line) yield an explicit $3$-realizer of $I(K_4)$ (verified in `attack-4-verify.py`). Ordering connected components $C_1, \dots, C_q$ forward on $L_1$ and reversed $C_q, \dots, C_1$ on $L_2, L_3$ yields explicit $3$-realizers of $I(G_\Phi^{(3)}[V_-])$ and $I(G_\Phi^{(3)}[V_+])$ (requiring zero invocation of Schnyder's theorem in the completeness direction!). By Lemma 3.3, $H_{G_\Phi^{(3)}}$ is a $3$-trapezoid bigraph.

- **($\Leftarrow$) Soundness:** Suppose $H_{G_\Phi^{(3)}}$ is a $3$-trapezoid bigraph. By Lemmas 3.1, 5.1, and 5.2, each $B_i \cong K_{m_i, m_i}$ ($m_i \ge 13$) has at most **2** non-majority vertices in $T_i$ and at most **2** non-majority vertices in $F_i$, defining $\alpha(x_i) \in \{\mathrm{T}, \mathrm{F}\}$. For each clause $C_j = (\ell_{j,1}, \ell_{j,2}, \ell_{j,3})$, at most $2 + 2 + 2 = 6$ of the **7** vertex-disjoint $K_5$ copies can contain a non-majority vertex; hence at least one $K_5$ copy has all 5 vertices in their assigned majority pure parts. If all 3 literals of $C_j$ had the same truth value, all 10 edges of that $K_5$ would lie in $E_{\mathrm{up}}$ (if $\mathrm{T}$) or $E_{\mathrm{down}}$ (if $\mathrm{F}$), contradicting planarity of $G_{\mathrm{up}}$ and $G_{\mathrm{down}}$ (and directly verified exhaustively as $\dim(I(K_5)) > 3$ in `attack-4-verify.py`). Hence $\alpha$ NAE-satisfies $\Phi$. $\square$

### Corollary 3 (General $k$-Trapezoid Bigraph Recognition with $k$ in the Input)
Deciding, given a bipartite graph $H$ and an integer $k \ge 1$, whether $H$ is a $k$-trapezoid bigraph is $\mathrm{NP}$-complete.

**Proof.** Immediate from Lemma 2.2 (membership in $\mathrm{NP}$) and Theorem 1 (restricting to $k = 2$). $\square$

---

## 6. Exact Structural Threshold at Fixed $k \ge 4$

Why do the $K_{m, m}$ variable gadgets of Theorems 1 and 2 not immediately extend to fixed $k \ge 4$? We identify the exact threshold:

### Proposition 6.1 ($\dim(I(K_{m, m})) \le 4$ for all $m \ge 1$)
For every $m \ge 1$, the complete bipartite graph $K_{m, m}$ with bipartition $(\{a_1, \dots, a_m\}, \{b_1, \dots, b_m\})$ satisfies $\dim(I(K_{m, m})) \le 4$.

**Proof.**
Define four vertex orderings (placing each edge $\{a_i, b_j\}$ immediately after $\max(a_i, b_j)$ on each line):
- $L_1$: $a_1 < \dots < a_m < b_1 < \dots < b_m$,
- $L_2$: $a_m < \dots < a_1 < b_m < \dots < b_1$,
- $L_3$: $b_1 < \dots < b_m < a_1 < \dots < a_m$,
- $L_4$: $b_m < \dots < b_1 < a_m < \dots < a_1$.

The vertex set is a strict antichain ($L_1, L_2$ reverse each part; $L_1, L_3$ swap the two parts). For any edge $e = \{a_i, b_j\}$: on $L_3, L_4$ we have $\max(a_i, b_j) = a_i$, so the only $a_{i'}$ below $e$ on both $L_3$ and $L_4$ satisfy $i' \le i$ and $i' \ge i$, i.e. $i' = i$; symmetrically, on $L_1, L_2$ we have $\max(a_i, b_j) = b_j$, forcing $j' = j$. Verified for $m \in \{3, 4, 5\}$ in `attack-4-verify.py`. $\square$

More generally, for fixed $k \ge 4$, let $r_k \ge 2$ be the smallest integer $r$ such that some complete $r$-partite graph $T(r, t)$ has $\dim(I(T(r, t))) > k$ (note $r_2 = r_3 = 2$, while Proposition 6.1 gives $r_4 \ge 3$, and by Agnarsson–Felsner–Trotter 1999 $r_4 = 5$, while $\dim(I(K_n)) > k$ for $n = 2^{2^{k-1}} + 1$ by repeated Erdős–Szekeres). For $k \in \{2, 3\}$, $r_k = 2$ yields $(r_k - 1)^2 = 1 < 2 = 2r_k - 2$, so the $(V_-, V_+)$ split strictly dominates $V_0$ on multipartite graphs; for $k \ge 4$, $r_k \ge 3$ implies $(r_k - 1)^2 \ge 2r_k - 2$, allowing $T(2r_k - 2, M)$ to be edge-partitioned entirely inside $V_0$ into two $(r_k - 1)$-partite graphs. Thus resolving fixed $k \ge 4$ requires either a gadget forcing $E_{\mathrm{thru}} = \emptyset$ (reducing to thickness/edge-partition inside $V_0$) or a non-graph ($d$-uniform linear hypergraph / height-2 poset) encoding.

---

## 7. Circular-Arc Bigraph Recognition: Exact Characterizations & Verified Obstructions

### 7.1 Single-Pattern Cyclic Equivalence of Paul & Das (2026) Theorem 4
Paul & Das (*Discrete Mathematics* **540** (2026), `arXiv:2503.10852v2`, Thm. 4, Fig. 6) characterize circular-arc bigraphs via four linear 4-vertex forbidden patterns. Placing $v_1, \dots, v_n$ clockwise around a circle collapses all four patterns into a single symmetric cyclic condition:

**Proposition 7.1.** A bipartite graph $B = (X, Y, E)$ is a circular-arc bigraph if and only if there exists a cyclic ordering $\pi$ of $X \sqcup Y$ avoiding clockwise quadruples $(x, x', y, y')$ with $x, x' \in X$, $y, y' \in Y$, $xy \in E$, $x'y \notin E$, and $xy' \notin E$.

Equivalently, in terms of clockwise ternary orientations $\mathrm{cw}(u, v, w)$, every forbidden quadruple is a **2-SAT clause** on cyclic triples:
$$\neg\mathrm{cw}(x, x', y) \;\lor\; \neg\mathrm{cw}(x, y, y') \qquad (\text{since } \mathrm{cyc}(x, x', y, y') \iff \mathrm{cw}(x, x', y) \land \mathrm{cw}(x, y, y')).$$

Verified exhaustively by exact backtracking in `attack-4-verify.py`: $C_6$ and $C_8$ are circular-arc bigraphs, while $S_2(K_{1,3})$ (2-subdivided claw, 10 vertices), $\overline{I(K_4 - e)}$ (9 vertices), and $I(K_4)$ (10 vertices) are **not** circular-arc bigraphs.

### 7.2 Rigid $C_8$ 2-SAT Gadget Embedding & The 2-Endpoint Barrier (Hardness Obstruction)
Over a rigid $C_8$ backbone ($x_1 - y_1 - x_2 - y_2 - x_3 - y_3 - x_4 - y_4 - x_1$) with static $Y$-blockers $q_2$ (adjacent to $x_1, x_2, x_3$; covers $g_2 \subset A_{x_2}$) and $q_4$ (adjacent to $x_3, x_4, x_1$; covers $g_4 \subset A_{x_4}$):
- Every $X$-vertex $u$ non-adjacent to $y_1, \dots, y_4, q_2, q_4$ is forced into one of two gaps: $g_1 \subset A_{x_1}$ (`TRUE`) or $g_3 \subset A_{x_3}$ (`FALSE`).
- **Exact equality $c(u) = c(v)$:** Add a $Y$-hole-arc $w$ adjacent to all of $x_1, x_2, x_3, x_4$ and non-adjacent to $u, v$; its complement hole $H_w$ cannot swallow $A_{x_2}$ or $A_{x_4}$, forcing $u, v$ into the same gap.
- **Zero-interference negation & slot ordering ($c(u_i) \neq c(v_i)$ for $i = 1, \dots, n$):** Order slots $1, \dots, n$ toward $x_2$ in both $g_1$ and $g_3$. For each $i$, add $a_{u_i}, a_{v_i} \in Y$ adjacent to $\{x_1, x_2, x_3\}$ (missing $x_4$), adjacent to all $\{u_j, v_j : j > i\}$, non-adjacent to all $\{u_j, v_j : j < i\}$, with $a_{u_i}$ hitting $u_i$ (missing $v_i$) and $a_{v_i}$ hitting $v_i$ (missing $u_i$). Any two literals in the same gap conflict because both $a_{u_i}, a_{v_i}$ enter that gap monotonically from $x_2$, while different variables $j \neq i$ never interfere because every $j > i$ is covered in *both* gaps and every $j < i$ is missed in *both* gaps! (Explicitly verified on a 3-variable, 130-pair pure-integer discrete circle model in `attack-4-verify.py`.)

**Exact Hardness Obstruction:** Every single circular arc $A_w$ has only **two endpoints** on $S^1$. Over a $C_{2m}$ backbone with $\ge 3$ active gaps (e.g. $g_1, g_3, g_5$ for 3-Coloring or 3-SAT clause selection), any $Y$-arc $A_w$ can have boundary endpoints inside at most two gaps and must completely cover or completely miss every remaining gap, collapsing selective constraints back to 2-SAT/equality. Conversely, non-backbone 3-way branching is impossible because $S_2(K_{1,3})$ is forbidden, and encoding Betweenness / Cyclic Ordering fails because an arc's adjacency to intermediate vertices between two non-adjacent slots is hard-coded in $B$.

### 7.3 Exact Algorithmic Obstruction (P-Time Direction)
Three classical P-time reductions break simultaneously for general circular-arc bigraphs:
1. **Failure of Hell–Huang (2004) duality:** For interval bigraphs, interval disjointness $(b_x < a_y) \lor (b_y < a_x)$ dualizes to circular-arc intersection on $S^1$ ($\mathrm{cobip}(\overline{B})$ is a circular-arc graph). On $S^1$, arc disjointness $A_x \cap A_y = \emptyset$ is equivalent to circle covering $\overline{A}_x \cup \overline{A}_y = S^1$ in the 2D annulus of arcs $S^1 \times (0, 2\pi)$, which admits no 1D circular-arc dual.
2. **Ternary transitivity barrier vs. Rafiey (2012):** While Proposition 7.1 encodes all forbidden quadruples as 2-SAT clauses on ternary variables $\mathrm{cw}(u, v, w)$, realizing a genuine cyclic order requires the non-2-SAT 4-point cyclic transitivity axiom $\mathrm{cw}(a, b, c) \land \mathrm{cw}(a, c, d) \implies \mathrm{cw}(a, b, d)$ (the exact source of $\mathrm{NP}$-completeness in Cyclic Ordering).
3. **Cut-point / one-sided reduction:** Cutting $S^1$ at a point $p$ outside $Y$ ($Y_p = \emptyset$) reduces to an unknown bipartition $X = X_{\mathrm{int}} \sqcup X_{\mathrm{wrap}}$ sharing a common interval model $\{I_y : y \in Y\}$ on $\mathbb{R}$, where $X_{\mathrm{int}}$ obeys interval intersection ($I_x \cap I_y \neq \emptyset$, interval bigraph) and $X_{\mathrm{wrap}}$ obeys 2D interval containment ($I_y \subseteq H_x \iff xy \notin E$, equivalent to $\mathrm{fdim}(\overline{B[X_{\mathrm{wrap}}, Y]}) \le 2$). While each half alone is in $\mathrm{P}$ (Müller 1997 / Rafiey 2012; Cogis 1979), their coupled recognition over an unknown partition $X_{\mathrm{int}} \sqcup X_{\mathrm{wrap}}$ (and even more generally unknown $(X_p, Y_p)$) remains open.

---

## 8. Verification Receipt

Command executed:
```text
.venv/bin/python -B -W error -u targets/saether-telle-vatshelle-jair4831-pswidth-decomp/notes/attack-4-verify.py
```

Verbatim stdout (exit code `0`):
```text
AST_SELF_AUDIT=PASS nodes=9591 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] | K2_MODELS_PAIRS=37152 K66_PIGEON=18/784 K5_DECOMPS=0 | K3_K5_K33_NO_3REALIZER=OK K3_MODEL_PAIRS=55272 K3_PIGEON=[(11, 6084, 72), (13, 11025, 72)] | K4_KMM_4REALIZERS=[3, 4, 5] | CAB_NEG=S2K13,compK4me,IK4_FALSE C8_2SAT_PAIRS=130 | ALL_CHECKS_PASSED
```
