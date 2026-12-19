# $\mathsf{NP}$-Hardness of Computing the Correct Quartet Under the Breakpoint Distance

**Target:** `kovac-1112.2172-correct-quartet`  
**Primary Source:** Jakub Kováč, *"On the complexity of rearrangement problems under the breakpoint distance"*, `arXiv:1112.2172v2` (10 Jan 2013; v1 Dec. 9, 2011) / *J. Comput. Biol.* **21**(1):1–15 (Jan. 2014; Epub Nov. 7, 2013, `doi:10.1089/cmb.2013.0004`, `PMID:24200391`, `PMCID:PMC3887456`), §5 (`phylo.tex` L154–157):
> *"It remains an open problem whether computing the correct quartet (without reconstructing the ancestors) is hard."*

---

## Theorem 1 (Main Result)

Computing a most parsimonious unrooted quartet topology among four multichromosomal signed genomes $\pi_1, \pi_2, \pi_3, \pi_4$ over a common gene set $\mathcal{G}$ (with $g = |\mathcal{G}|$ oriented genes, $2g$ extremities) is **$\mathsf{NP}$-hard** in **both** the **general (mixed linear and circular)** breakpoint model and the **purely circular** multichromosomal breakpoint model.

More strongly, there is a deterministic polynomial-time many-one reduction from `Cubic-Max-Cut` (given a finite simple cubic graph $G = (V, E)$ with $|V| = n$, $|E| = m \ge 1$, and an integer $K \in \{1, \dots, m\}$, decide whether $\mathrm{MaxCut}(G) \ge K$) to a quartet $(\pi_1, \pi_2, \pi_3, \pi_4)$ of purely circular genomes (perfect matchings on $2g$ extremities, zero telomeres) such that, letting
$$T_1 = ((\pi_1, \pi_2), (\pi_3, \pi_4)), \qquad T_2 = ((\pi_1, \pi_3), (\pi_2, \pi_4)), \qquad T_3 = ((\pi_1, \pi_4), (\pi_2, \pi_3)),$$
we have in **both** models (`mixed` and `circular`):
- if $\mathrm{MaxCut}(G) \ge K$, then $S(T_1) \ge S(T_2) + 2$ and $S(T_1) > S(T_3)$, so **$T_1$ is the unique most parsimonious quartet**;
- if $\mathrm{MaxCut}(G) \le K - 1$, then $S(T_2) \ge S(T_1) + \frac{3}{2}$ (and $S(T_2) \ge S(T_1) + 2$ in the circular model) and $S(T_2) > S(T_3)$, so **$T_2$ is the unique most parsimonious quartet**.

Consequently, any polynomial-time algorithm that outputs an optimal quartet topology (even without outputting the ancestral genomes $\alpha_1, \alpha_2$ or the parsimony score, and under any tie-breaking rule) implies $\mathsf{P} = \mathsf{NP}$.

*(Remark: The unichromosomal and multilinear breakpoint models, where even the 3-genome median is already $\mathsf{NP}$-hard, are outside the scope of Kováč's open question and are not addressed here.)*

---

## 1. Models, Notation, and Weak LP Duality Lemma

A **gene set** $\mathcal{G}$ of size $g$ yields $2g$ extremities $V(\mathcal{G})$.
- In the **circular** model, a genome $\pi$ is a perfect matching on $V(\mathcal{G})$, and $\mathrm{sim}(\pi, \sigma) = |\pi \cap \sigma|$, with $d(\pi, \sigma) = g - \mathrm{sim}(\pi, \sigma)$.
- In the **mixed** (general, linear + circular) model, a genome $\pi$ is an arbitrary matching on $V(\mathcal{G})$; unmatched vertices form its **telomeres** $T(\pi) \subseteq V(\mathcal{G})$, and
  $$\mathrm{sim}(\pi, \sigma) = |\pi \cap \sigma| + \tfrac{1}{2}|T(\pi) \cap T(\sigma)|, \qquad d(\pi, \sigma) = g - \mathrm{sim}(\pi, \sigma).$$

For a quartet topology $T = ((x_1, x_2), (x_3, x_4))$ with $\{x_1, x_2, x_3, x_4\} = \{\pi_1, \pi_2, \pi_3, \pi_4\}$, minimizing total breakpoint distance $5g - S(T)$ is equivalent to maximizing
$$S_T(\alpha_1, \alpha_2) := \mathrm{sim}(x_1, \alpha_1) + \mathrm{sim}(x_2, \alpha_1) + \mathrm{sim}(\alpha_1, \alpha_2) + \mathrm{sim}(\alpha_2, x_3) + \mathrm{sim}(\alpha_2, x_4)$$
over all pairs of valid genomes $(\alpha_1, \alpha_2)$. We denote the maximum by $S_{\mathrm{circ}}(T)$ (circular) and $S_{\mathrm{mixed}}(T)$ (mixed). Clearly $S_{\mathrm{circ}}(T) \le S_{\mathrm{mixed}}(T)$ whenever all $\pi_i$ are perfect matchings.

Let $\Pi := \pi_1 \cup \pi_2 \cup \pi_3 \cup \pi_4$ be the underlying simple graph of distinct unordered pairs occurring in at least one $\pi_i$. For topology $T = ((x_1, x_2), (x_3, x_4))$ and each $e \in \Pi$, define edge multiplicities
$$w_1(e) := \mathbf{1}[e \in x_1] + \mathbf{1}[e \in x_2], \qquad w_2(e) := \mathbf{1}[e \in x_3] + \mathbf{1}[e \in x_4].$$

### Lemma 1 (Vertex-Potential Weak Duality for General Breakpoint Quartets)

Suppose $\pi_1, \pi_2, \pi_3, \pi_4$ are perfect matchings on an even vertex set $V$. Let $z_1, z_2 : V \to \mathbb{R}_{\ge 0}$ satisfy:
- **(D1)** $z_1(v) + z_2(v) \ge \tfrac{1}{2}$ for every $v \in V$;
- **(D2)** $z_1(a) + z_1(b) \ge w_1(ab)$ for every $ab \in \Pi$;
- **(D3)** $z_2(a) + z_2(b) \ge w_2(ab)$ for every $ab \in \Pi$;
- **(D4)** $z_1(a) + z_1(b) + z_2(a) + z_2(b) \ge w_1(ab) + w_2(ab) + 1$ for every $ab \in \Pi$.

Then for **every** pair of matchings $(\alpha_1, \alpha_2)$ on $V$ (including arbitrary non-$\Pi$ edges and arbitrary telomeres),
$$S_T(\alpha_1, \alpha_2) \;\le\; \sum_{v \in V} \bigl(z_1(v) + z_2(v)\bigr).$$

**Proof.** Since $T(\pi_i) = \emptyset$ for all $i$, we have
$$S_T(\alpha_1, \alpha_2) = \sum_{e \in \alpha_1 \cap \Pi} w_1(e) + \sum_{e \in \alpha_2 \cap \Pi} w_2(e) + |\alpha_1 \cap \alpha_2| + \tfrac{1}{2}|T(\alpha_1) \cap T(\alpha_2)|.$$
First, partition every vertex $v \in V$ according to its status in $\alpha_1$ and $\alpha_2$, attributing the contribution of each edge $e = ab$ and each shared telomere $v \in T(\alpha_1) \cap T(\alpha_2)$ to its endpoints as follows:
- If $e = ab \in \alpha_1 \cap \alpha_2 \cap \Pi$: by **(D4)**, $w_1(e) + w_2(e) + 1 \le (z_1(a) + z_2(a)) + (z_1(b) + z_2(b))$.
- If $e = ab \in (\alpha_1 \cap \alpha_2) \setminus \Pi$: by **(D1)**, $1 = \tfrac{1}{2} + \tfrac{1}{2} \le (z_1(a) + z_2(a)) + (z_1(b) + z_2(b))$.
- If $v \in T(\alpha_1) \cap T(\alpha_2)$: by **(D1)**, $\tfrac{1}{2} \le z_1(v) + z_2(v)$.
- For every edge $e = ab \in (\alpha_1 \setminus \alpha_2) \cap \Pi$: by **(D2)**, $w_1(e) \le z_1(a) + z_1(b)$.
- For every edge $e = ab \in (\alpha_2 \setminus \alpha_1) \cap \Pi$: by **(D3)**, $w_2(e) \le z_2(a) + z_2(b)$.
- Any remaining edge in $(\alpha_1 \triangle \alpha_2) \setminus \Pi$ contributes $0 \le z_j(a) + z_j(b)$, and any vertex in $T(\alpha_j) \setminus T(\alpha_{3-j})$ contributes $0 \le z_j(v)$.

Since $\alpha_1$ and $\alpha_2$ are matchings, each $z_1(v)$ is used at most once (by the unique edge of $\alpha_1$ incident to $v$, or by $v \in T(\alpha_1)$), and each $z_2(v)$ is used at most once (by the unique edge of $\alpha_2$ incident to $v$, or by $v \in T(\alpha_2)$). In particular, edges in $\alpha_1 \cap \alpha_2$ and vertices in $T(\alpha_1) \cap T(\alpha_2)$ consume both $z_1$ and $z_2$ at their endpoints, while edges in $\alpha_1 \setminus \alpha_2$ consume only $z_1$ and edges in $\alpha_2 \setminus \alpha_1$ consume only $z_2$. Summing over all pieces yields $S_T(\alpha_1, \alpha_2) \le \sum_{v \in V} (z_1(v) + z_2(v))$. $\square$

*(Notice that the exact same proof applies if an external matching allows a "half-edge" leaving a component $U \subseteq V$ to contribute at most $\tfrac{1}{2}$ when leaving in both $\alpha_1$ and $\alpha_2$, and $0$ otherwise — because **(D1)** gives $z_1(v) + z_2(v) \ge \tfrac{1}{2}$!)*

---

## 2. The Reduction Construction

Given a `Cubic-Max-Cut` instance $(G, K)$ with simple cubic graph $G = (V_G, E_G)$, $|V_G| = n$, $|E_G| = m \ge 1$, and $K \in \{1, \dots, m\}$:

1. Let $G' = (V', E')$ be the disjoint union of $4$ copies of $G$. Then $G'$ is a finite simple cubic graph with $n' = 4n$ vertices, $m' = 4m$ edges, and $\mathrm{MaxCut}(G') = 4\,\mathrm{MaxCut}(G)$. Fix an arbitrary orientation $(u, v)$ of each edge $e \in E'$, and assign the $3$ edges incident to each vertex $x \in V'$ distinct port indices $p \in \{0, 1, 2\}$.
2. Set the padding count
   $$B := 2m + 2K - 1 \ge 1.$$
3. Construct four perfect matchings $\pi_1, \pi_2, \pi_3, \pi_4$ (red $= \pi_1$, green $= \pi_2$, blue $= \pi_3 \cup \pi_4$) on the disjoint union of vertex sets $V = V_{\mathrm{main}} \sqcup V_{\mathrm{pad}}$:

   - **Left vertex gadgets ($L$-cycles, one per $x \in V'$):** $12$ vertices labeled $(\mathrm{L}, x, p, \tau)$ for $p \in \{0, 1, 2\}$ and $\tau \in \{\mathrm{iv}, c_1, m, c_2\}$, forming a $12$-cycle alternating $\pi_1$ and $\pi_2$:
     $$(\mathrm{iv}_p, c_{1,p}) \in \pi_1,\quad (c_{1,p}, m_p) \in \pi_2,\quad (m_p, c_{2,p}) \in \pi_1,\quad (c_{2,p}, \mathrm{iv}_{p+1 \bmod 3}) \in \pi_2.$$
     The triple $\{c_{1,p}, m_p, c_{2,p}\}$ is a **port** (corners $c_{1,p}, c_{2,p}$ and middle vertex $m_p$); each $\mathrm{iv}_p$ is an **intermediate vertex**.

   - **Right subdivision gadgets ($R$-cycles, one per $e \in E'$):** $8$ vertices labeled $(\mathrm{R}, e, p, \tau)$ for $p \in \{0, 1\}$ and $\tau \in \{\mathrm{iv}, c_1, m, c_2\}$, forming an $8$-cycle alternating $\pi_1$ and $\pi_2$:
     $$(\mathrm{iv}_p, c_{1,p}) \in \pi_1,\quad (c_{1,p}, m_p) \in \pi_2,\quad (m_p, c_{2,p}) \in \pi_1,\quad (c_{2,p}, \mathrm{iv}_{p+1 \bmod 2}) \in \pi_2.$$

   - **Edge gadgets ($2m'$ gadgets, two per edge $e = (u, v) \in E'$):** For each $e = (u, v) \in E'$ (using $u$'s assigned port $p_u$ and $v$'s assigned port $p_v$), add two gadgets joining $L$-ports to $R$-ports:
     - **Twisted (cut-rewarding) gadget $g_e^{\mathrm{tw}}$** between $L_t := (\mathrm{L}, u, p_u)$ and $R_t := (\mathrm{R}, e, 0)$;
     - **Untwisted (equality-rewarding) gadget $g_e^{\mathrm{un}}$** between $L_f := (\mathrm{L}, v, p_v)$ and $R_f := (\mathrm{R}, e, 1)$.

     Each gadget introduces $6$ fresh vertices $\{r_{1t}, r_{1b}, r_{2t}, r_{2b}, a_1, a_2\}$ and adds:
     - Two parallel red-green **rung** edges: $r_{1t} r_{1b}, r_{2t} r_{2b} \in \pi_1 \cap \pi_2$;
     - **Auxiliary** edges: $L.\mathrm{iv}\, a_1 \in \pi_3 \cap \pi_4$, $a_1 a_2 \in \pi_1 \cap \pi_2$, and $a_2\, R.\mathrm{iv} \in \pi_3 \cap \pi_4$;
     - A blue **$10$-cycle** alternating $\pi_3$ (even indices $0, 2, 4, 6, 8$) and $\pi_4$ (odd indices $1, 3, 5, 7, 9$):
       $$\begin{cases}
       (L.c_1,\, r_{1t},\, r_{2t},\, R.c_2,\, R.m,\, R.c_1,\, r_{2b},\, r_{1b},\, L.c_2,\, L.m) & \text{if twisted } (g_e^{\mathrm{tw}}),\\
       (L.c_1,\, r_{1t},\, r_{2t},\, R.c_1,\, R.m,\, R.c_2,\, r_{2b},\, r_{1b},\, L.c_2,\, L.m) & \text{if untwisted } (g_e^{\mathrm{un}}).
       \end{cases}$$

   - **Padding gadgets ($B$ disjoint `PAD4` copies):** For each $q \in \{1, \dots, B\}$, add $4$ fresh vertices $\{a_q, b_q, c_q, d_q\}$ with
     $$a_q b_q,\, c_q d_q \in \pi_1 \cap \pi_3, \qquad a_q c_q,\, b_q d_q \in \pi_2 \cap \pi_4.$$

**Size and validity:** Every vertex in $V$ has degree exactly $1$ in each of $\pi_1, \pi_2, \pi_3, \pi_4$ (so all four are valid perfect matchings — purely circular genomes!). Total number of extremities is
$$|V| = 12 n' + 8 m' + 12 m' + 4 B = 28 m' + 4 B = 112 m + 4(2m + 2K - 1) = 120 m + 8K - 4,$$
using $3n' = 2m'$ (so $12 n' = 8 m'$). Clearly $|V|$ is even (so $g = |V|/2$ oriented genes; arbitrarily pair the $2g$ extremities as $(g_h, g_t)$ — the breakpoint distance depends only on the matching adjacencies and telomeres!), and construction takes $O(m)$ time.

Notice every vertex $L.\mathrm{iv}$ ($x \in V', p \in \{0, 1, 2\}$) and every vertex $R.\mathrm{iv}$ ($e \in E', p \in \{0, 1\}$) participates in **exactly one** edge gadget, so the graph $G_{34} = \pi_3 \cup \pi_4$ is a disjoint union of $2$-cycles (auxiliary double-blue edges), $10$-cycles (edge-gadget blue cycles), and $4$-cycles (`PAD4`), and $G_{12} = \pi_1 \cup \pi_2$ is a disjoint union of $12$-cycles ($L$-cycles), $8$-cycles ($R$-cycles), $2$-cycles (rungs and $a_1 a_2$), and $4$-cycles (`PAD4`).

---

## 3. Exact Scores of $T_2$, $T_3$, and `PAD4` via Pure-Integer Duals

Define the pure-integer vertex potentials $(z_1, z_2) \in \{0, 1, 2\}^2$ by port/gadget type (identical across every copy of each edge $e \in E'$, using the notation `Lt`, `Lf` for the $L$-ports feeding $g_e^{\mathrm{tw}}, g_e^{\mathrm{un}}$, and `Rt`, `Rf` for the $R$-ports):

**Table 1 — Dual $z^{(2)}$ for $T_2 = ((\pi_1, \pi_3), (\pi_2, \pi_4))$ (total per edge of $G'$: $6 + 6 + 5 + 5 + 9 + 9 = 40$):**
| Type | Vertices $(z_1, z_2)$ | Sum |
|---|---|---|
| `Lt` | `iv=(1,1)`, `c1=(0,1)`, `m=(1,1)`, `c2=(1,0)` | $6$ |
| `Lf` | `iv=(1,1)`, `c1=(0,1)`, `m=(1,1)`, `c2=(1,0)` | $6$ |
| `Rt` | `iv=(0,1)`, `c1=(1,0)`, `m=(1,1)`, `c2=(0,1)` | $5$ |
| `Rf` | `iv=(1,0)`, `c1=(0,1)`, `m=(1,1)`, `c2=(1,0)` | $5$ |
| `eg_t` | `r1t=(1,0)`, `r1b=(1,1)`, `r2t=(1,1)`, `r2b=(0,1)`, `a1=(0,1)`, `a2=(1,1)` | $9$ |
| `eg_f` | `r1t=(1,0)`, `r1b=(1,1)`, `r2t=(1,1)`, `r2b=(0,1)`, `a1=(1,0)`, `a2=(0,2)` | $9$ |
| `PAD4` | `a=(0,1)`, `b=(2,0)`, `c=(1,1)`, `d=(1,2)` | $8$ |

**Table 2 — Dual $z^{(3)}$ for $T_3 = ((\pi_1, \pi_4), (\pi_2, \pi_3))$ (total per edge of $G'$: $5 + 5 + 5 + 5 + 10 + 10 = 40$):**
| Type | Vertices $(z_1, z_2)$ | Sum |
|---|---|---|
| `Lt` | `iv=(0,1)`, `c1=(1,0)`, `m=(1,1)`, `c2=(1,0)` | $5$ |
| `Lf` | `iv=(0,1)`, `c1=(1,0)`, `m=(0,2)`, `c2=(1,0)` | $5$ |
| `Rt` | `iv=(1,0)`, `c1=(0,1)`, `m=(1,1)`, `c2=(1,0)` | $5$ |
| `Rf` | `iv=(0,1)`, `c1=(1,0)`, `m=(1,1)`, `c2=(0,1)` | $5$ |
| `eg_t` | `r1t=(1,1)`, `r1b=(1,0)`, `r2t=(0,1)`, `r2b=(1,1)`, `a1=(1,1)`, `a2=(1,1)` | $10$ |
| `eg_f` | `r1t=(1,1)`, `r1b=(1,0)`, `r2t=(0,1)`, `r2b=(1,1)`, `a1=(1,1)`, `a2=(2,0)` | $10$ |
| `PAD4` | `a=(0,1)`, `b=(1,1)`, `c=(1,1)`, `d=(1,0)` | $6$ |

**Table 3 — Dual $z^{(1)}_{\mathrm{pad}}$ on each `PAD4` copy for $T_1 = ((\pi_1, \pi_2), (\pi_3, \pi_4))$:**
| Type | Vertices $(z_1, z_2)$ | Sum |
|---|---|---|
| `PAD4` | `a=(0,1)`, `b=(1,1)`, `c=(1,1)`, `d=(1,0)` | $6$ |

### Lemma 2 (Bounds on $T_2$, $T_3$, and `PAD4`)

1. $S_{\mathrm{circ}}(T_2) = S_{\mathrm{mixed}}(T_2) = 40m' + 8B$.
2. $S_{\mathrm{circ}}(T_3) \le S_{\mathrm{mixed}}(T_3) \le 40m' + 6B$.
3. On each `PAD4` component, its internal score plus $\frac{1}{2}$ per vertex matched outside the component in both $\alpha_1, \alpha_2$ (or shared telomere) is at most $6$ under $T_1$.

**Proof.** Every entry in Tables 1–3 satisfies $z_1, z_2 \ge 0$ and $z_1 + z_2 \ge 1 > \frac{1}{2}$ **(D1)**. Direct verification of **(D2)–(D4)** on all port edges, all four possible inter-port edges `(Lt.c2, Lt.iv), (Lt.c2, Lf.iv), (Lf.c2, Lt.iv), (Lf.c2, Lf.iv)`, both inter-port edges `(Rt.c2, Rf.iv), (Rf.c2, Rt.iv)`, both edge-gadget templates (`eg_t` and `eg_f`), and `PAD4` establishes the upper bounds immediately by Lemma 1. (All three tables are checked exhaustively by `verify.py`, and each edge has $(w_1, w_2) \in \{(2,0),(0,2),(1,1),(1,0),(0,1)\}$.)

- For example, on `Lt` and `Lf` in Table 1 (`T_2`, where $x_1 = \pi_1, x_2 = \pi_3, x_3 = \pi_2, x_4 = \pi_4$):
  - `(iv, c1)` ($\pi_1$, $w=(1,0)$): $(1,1)+(0,1)=(1,2) \ge (1,0)$, sum $3 \ge 2$;
  - `(c1, m)` ($\pi_2 \cap \pi_4$, $w=(0,2)$): $(0,1)+(1,1)=(1,2) \ge (0,2)$, sum $3 \ge 3$;
  - `(m, c2)` ($\pi_1 \cap \pi_3$, $w=(2,0)$): $(1,1)+(1,0)=(2,1) \ge (2,0)$, sum $3 \ge 3$;
  - `(c2, iv_nxt)` ($\pi_2$, $w=(0,1)$): $(1,0)+(1,1)=(2,1) \ge (0,1)$, sum $3 \ge 2$.
- And on `PAD4` in Table 1 (`T_2`): `ab, cd` have $w=(2,0)$, satisfied by `(0,1)+(2,0)=(2,1)` and `(1,1)+(1,2)=(2,3)` (sums $3, 5 \ge 3$); `ac, bd` have $w=(0,2)$, satisfied by `(0,1)+(1,1)=(1,2)` and `(2,0)+(1,2)=(3,2)` (sums $3, 5 \ge 3$).
- And on `PAD4` in Tables 2–3 (`T_3` and `T_1`): all four edges `ab, cd, ac, bd` have $w=(1,1)$ (sum req. $3$); checks: `ab=(1,2)`, `cd=(2,1)`, `ac=(1,2)`, `bd=(2,1)` — all $\ge (1,1)$ with sum $3 \ge 3$!
- Every remaining edge in `Rt`, `Rf`, `eg_t`, `eg_f` is checked identically (see `verify.py` Stage 1; zero violations).

For the matching lower bound $S_{\mathrm{circ}}(T_2) \ge 40m' + 8B$, define the explicit perfect matchings $(\alpha_1^*, \alpha_2^*)$:
- $\alpha_1^* := \pi_1$ (on all of $V$);
- $\alpha_2^* :=$ $\pi_2$ on every $L$-cycle, $\pi_1$ on every $R$-cycle, all rung and auxiliary `R+G` edges ($r_{1t} r_{1b}, r_{2t} r_{2b}, a_1 a_2$ in every edge gadget), and $\{a_q c_q, b_q d_q\}$ on every `PAD4` copy.

Score per edge $e = (u, v) \in E'$:
- `Lt` port in $\alpha_1^*$: `(iv, c1)` ($\pi_1$, $+1$) + `(m, c2)` ($\pi_1 \cap \pi_3$, $+2$) $= 3$. `Lt` port in $\alpha_2^*$: `(c1, m)` ($\pi_2 \cap \pi_4$, $+2$) + `(c2, iv_nxt)` ($\pi_2$, $+1$) $= 3$. Overlap $0$. Total $6$.
- `Lf` port: identically $6$.
- `Rt` port (`tw=True`, so `(m, c2)` is index $3$ in $\pi_4$ and `(c1, m)` is index $4$ in $\pi_3$): $\alpha_1^* \cap \alpha_2^*$ takes both `(iv, c1)` ($\pi_1$, $w=(1,0)$, overlap $+1 \implies 2$) and `(m, c2)` ($\pi_1 \cap \pi_4$, $w=(1,1)$, overlap $+1 \implies 3$). Total $5$.
- `Rf` port (`tw=False`, so `(m, c2)` is index $4$ in $\pi_3$ and `(c1, m)` is index $3$ in $\pi_4$): $\alpha_1^* \cap \alpha_2^*$ takes both `(iv, c1)` ($\pi_1$, $w=(1,0)$, overlap $+1 \implies 2$) and `(m, c2)` ($\pi_1 \cap \pi_3$, $w=(2,0)$, overlap $+1 \implies 3$). Total $5$.
- Each edge gadget's $3$ double `R+G` edges ($r_{1t} r_{1b}, r_{2t} r_{2b}, a_1 a_2$) lie in $\alpha_1^* \cap \alpha_2^*$, each contributing $w_1 + w_2 + 1 = 1 + 1 + 1 = 3$; total $2 \times 9 = 18$.
- Total per edge of $G'$: $6 + 6 + 5 + 5 + 18 = 40$, giving $40m'$.
- Each `PAD4` copy: $\alpha_1^* = \{ab, cd\}$ ($+4$), $\alpha_2^* = \{ac, bd\}$ ($+4$), overlap $0$, giving $+8B$.

Hence $S_{\mathrm{circ}}(T_2) = S_{\mathrm{mixed}}(T_2) = 40m' + 8B$. $\square$

---

## 4. Exact Score of $T_1 = ((\pi_1, \pi_2), (\pi_3, \pi_4))$

### Lemma 3 (Decoupling Telomeres and `PAD4` Cross-Edges)

Let $S_{\mathrm{circ}}(V_{\mathrm{main}}, T_1)$ be the maximum of $S_{T_1}(\alpha_1, \alpha_2)$ over all pairs of perfect matchings $(\alpha_1, \alpha_2)$ restricted to $V_{\mathrm{main}}$. Then
$$S_{\mathrm{circ}}(V_{\mathrm{main}}, T_1) + 6B \;\le\; S_{\mathrm{circ}}(T_1) \;\le\; S_{\mathrm{mixed}}(T_1) \;\le\; S_{\mathrm{circ}}(V_{\mathrm{main}}, T_1) + 6B + \tfrac{1}{2}.$$

**Proof.** The lower bound holds by adding $\{a_q b_q, c_q d_q\}$ in both $\alpha_1$ and $\alpha_2$ on each `PAD4` copy ($w_1 = w_2 = 1$, overlap $+1 \implies 3 \times 2 = 6$ per copy).

For the upper bound, take any optimal pair of matchings $(\alpha_1, \alpha_2)$ on $V = V_{\mathrm{main}} \sqcup V_{\mathrm{pad}}$ in the mixed model. Split the score into: (a) edges wholly inside $V_{\mathrm{main}}$; (b) edges wholly inside each `PAD4` copy $Q_q$; (c) edges crossing between distinct parts among $\{V_{\mathrm{main}}, Q_1, \dots, Q_B\}$ and shared telomeres. Attribute every edge in $\alpha_1 \cap \alpha_2$ crossing between two distinct parts as $\frac{1}{2}$ to each endpoint's part, and every shared telomere $v \in T(\alpha_1) \cap T(\alpha_2)$ as $\frac{1}{2}$ to $v$'s part (note no cross-edge belongs to $\Pi$, so edges in $\alpha_1 \triangle \alpha_2$ crossing between parts contribute $0$).

By Lemma 2(3) (using Table 3 and **(D1)**), each `PAD4` copy $Q_q$ contributes at most $6$. On $V_{\mathrm{main}}$, let $C \subseteq V_{\mathrm{main}}$ be the set of vertices that are either endpoints of $\alpha_1 \cap \alpha_2$ cross-edges or lie in $T(\alpha_1) \cap T(\alpha_2)$; each vertex in $C$ receives $\frac{1}{2}$ from (c). Let $D_1 \subseteq V_{\mathrm{main}} \setminus C$ and $D_2 \subseteq V_{\mathrm{main}} \setminus C$ be the remaining vertices of $V_{\mathrm{main}}$ not matched inside $V_{\mathrm{main}}$ by $\alpha_1$ and $\alpha_2$, respectively. Since $|V_{\mathrm{main}}|$ is even, both $|C| + |D_1|$ and $|C| + |D_2|$ are even.
- Pair up $\lfloor |C|/2 \rfloor$ disjoint pairs of vertices in $C$ and add each pair as an edge to **both** $\alpha_1$ and $\alpha_2$ (replacing $\frac{1}{2} + \frac{1}{2} = 1$ by $+1$, exact loss $0$).
- If $|C|$ is even, pair up the even sets $D_1$ in $\alpha_1$ and $D_2$ in $\alpha_2$ arbitrarily (gain $\ge 0$).
- If $|C|$ is odd, one vertex $u \in C$ remains, and both $|D_1|$ and $|D_2|$ are odd, hence nonempty: pick $v \in D_1, w \in D_2$, add $uv$ to $\alpha_1$ and $uw$ to $\alpha_2$ (losing at most $\frac{1}{2}$ at $u$), and pair up the remaining even sets $D_1 \setminus \{v\}$ in $\alpha_1$ and $D_2 \setminus \{w\}$ in $\alpha_2$ arbitrarily (gain $\ge 0$).

This yields valid perfect matchings $(\alpha_1', \alpha_2')$ on $V_{\mathrm{main}}$ with total score on $V_{\mathrm{main}}$ at least $(\text{parts (a)+(c) on } V_{\mathrm{main}}) - \frac{1}{2}$. Adding $\le 6B$ from the `PAD4` copies gives the lemma. $\square$

### Lemma 4 (Self-Contained Normal Form Lemma for $S_{\mathrm{circ}}(V_{\mathrm{main}}, T_1)$)

Among all optimal pairs of perfect matchings $(\alpha_1, \alpha_2)$ on $V_{\mathrm{main}}$ for $T_1 = ((\pi_1, \pi_2), (\pi_3, \pi_4))$, there exists one such that:
1. $\alpha_1 \subseteq \pi_1 \cup \pi_2$ and $\alpha_2 \subseteq \pi_3 \cup \pi_4$;
2. On every $L$-cycle and every $R$-cycle, $\alpha_1$ is **uniform** (either consists entirely of $\pi_1$-edges, called **red**, or entirely of $\pi_2$-edges, called **green**).

**Proof.** Say an edge of $\alpha_1$ is *supported* if it lies in $\pi_1 \cup \pi_2$, an edge of $\alpha_2$ is *supported* if it lies in $\pi_3 \cup \pi_4$, and an edge is *weakly supported* if it lies in $\Pi$. Partition $V_{\mathrm{main}}$ into vertex classes:
- $I$: intermediate vertices (`iv`) of all $L$- and $R$-cycles;
- $A$: auxiliary vertices ($a_1, a_2$ of all edge gadgets);
- $M$: middle vertices ($m_p$) of all ports;
- $C$: corner vertices ($c_{1,p}, c_{2,p}$) of all ports;
- $L_{\mathrm{r}}$: rung vertices ($r_{1t}, r_{1b}, r_{2t}, r_{2b}$) of all edge gadgets.

We call an edge of $\alpha_1$ or $\alpha_2$ an *$X$-edge* if it is incident to class $X$, and a *$C$–$C$-edge* if both endpoints lie in $C$. We apply six score-nondecreasing transformations in sequence (each verified to preserve all previous invariants and terminate in finitely many steps):

- **Prop. 1 ($\pi_1 \cap \pi_2 \subseteq \alpha_1$ and $\pi_3 \cap \pi_4 \subseteq \alpha_2$).** Let $e = xy \in \pi_1 \cap \pi_2$ with $e \notin \alpha_1$, and let $xa, yb \in \alpha_1$ ($a, b, x, y$ distinct). Since $\pi_1, \pi_2$ are matchings containing $xy$, neither $xa$ nor $yb$ lies in $\pi_1 \cup \pi_2$, so each contributes at most $1$ (via $\alpha_1 \cap \alpha_2$), total $\le 2$. Replacing $\{xa, yb\}$ with $\{xy, ab\}$ in $\alpha_1$ gains at least $2$ from $xy \in \pi_1 \cap \pi_2$ (net $\ge 0$) and strictly increases $|\alpha_1 \cap (\pi_1 \cap \pi_2)|$. By exact symmetry, $\pi_3 \cap \pi_4 \subseteq \alpha_2$. *Consequence:* all rungs and $a_1 a_2$ lie in $\alpha_1$; all $L.\mathrm{iv}\,a_1, a_2\,R.\mathrm{iv}$ lie in $\alpha_2$. In particular, no vertex in $A \cup L_{\mathrm{r}}$ has an unsupported $\alpha_1$-edge, and no vertex in $I \cup A$ has an unsupported $\alpha_2$-edge.

- **Prop. 2 (Every $m \in M$ is matched to a port edge in both $\alpha_1$ and $\alpha_2$).** Take any $m \in M$ in a port $\{c_1, m, c_2\}$.
  - *Case 2a:* Both $m y_1 \in \alpha_1$ and $m y_2 \in \alpha_2$ are unsupported. Then together they contribute at most $1$ (if $y_1 = y_2$). Let $c_1 z_1 \in \alpha_1$ and $c_1 z_2 \in \alpha_2$. Note $z_1 \ne m, z_2 \ne m$, and $c_1 z_1, c_1 z_2$ together contribute at most $2$: if $z_1 = z_2$, then $c_1 z_1$ cannot lie in both $\pi_1 \cup \pi_2$ and $\pi_3 \cup \pi_4$ (no edge incident to $c_1$ other than the port edges lies in both!), so its contribution is at most $1 + 1 = 2$; if $z_1 \ne z_2$, each contributes at most $1$ (total $\le 2$). Also $m y_1, m y_2, c_1 z_1, c_1 z_2$ are distinct from $m c_1$ and from all double edges of Prop. 1 (no double edge touches $M$ or $C$!), and $y_1 \ne c_1, y_2 \ne c_1$ (since $m c_1 \notin \alpha_1, \alpha_2$ by assumption). Replacing $\{m y_1, c_1 z_1\}$ by $\{m c_1, y_1 z_1\}$ in $\alpha_1$ and $\{m y_2, c_1 z_2\}$ by $\{m c_1, y_2 z_2\}$ in $\alpha_2$ replaces contribution $\le 3$ by $+3$ ($w_1(mc_1) + w_2(mc_1) + 1 = 3$, net $\ge 0$)!
  - *Case 2b:* Exactly one ancestor (say $\alpha_1$) uses a port edge $m c_1$, while $\alpha_2$ uses an unsupported edge $m y_2$. Let $c_1 z_2 \in \alpha_2$. Then $m c_1 \notin \alpha_2$, so $m c_1$ gains $+1$ overlap when added to $\alpha_2$, and $m y_2$ contributes $0$ (not in $\alpha_1$ since $m c_1 \in \alpha_1$!). Meanwhile $c_1 z_2$ contributes at most $1$ in $\alpha_2$ (since $m c_1 \in \alpha_1$ prevents $c_1 z_2$ from being common with $\alpha_1$!). Replacing $\{m y_2, c_1 z_2\}$ by $\{m c_1, y_2 z_2\}$ in $\alpha_2$ replaces $\le 1$ by $\ge 2$ (port edge $+1$ plus overlap $+1$!), strictly improving the score! (Symmetrically if $\alpha_2$ uses the port edge and $\alpha_1$ does not.)
  - Each step preserves Prop. 1 and strictly increases the number of supported $M$-edges.

- **Prop. 3 (Every $L_{\mathrm{r}}$-edge in $\alpha_2$ is weakly supported — i.e., a rail edge or a rung edge of its own edge gadget).** By Prop. 1, $\alpha_1$ covers all rungs, so any non-weakly-supported edge $\ell_1 x \in \alpha_2$ ($\ell_1 \in L_{\mathrm{r}}$) contributes $0$. Let $\ell_1 \ell_2$ be the middle rail edge incident to $\ell_1$ (score $+1$ in $\alpha_2$), and let $\ell_2 y \in \alpha_2$ ($y \ne \ell_1$).
  - If $\ell_2 y$ is not weakly supported (score $0$), replace $\{\ell_1 x, \ell_2 y\}$ with $\{\ell_1 \ell_2, xy\}$ in $\alpha_2$ (net $\ge +1$).
  - If $\ell_2 y$ is a rail edge (score $1$), replace $\{\ell_1 x, \ell_2 y\}$ with $\{\ell_1 \ell_2, xy\}$ in $\alpha_2$ (net $\ge 0$, and note $\ell_1$ becomes incident to a weakly supported edge while $\ell_2$ stays incident to a weakly supported edge, strictly dropping the count of $L_{\mathrm{r}}$-vertices incident to a non-weakly-supported edge in $\alpha_2$ by at least $1$).
  - If $\ell_2 y$ is a rung edge (score $1$ via $\alpha_1 \cap \alpha_2$), let $\ell_3 := y$, let $\ell_3 \ell_4$ be the other middle rail edge (score $+1$ in $\alpha_2$), and let $\ell_4 z \in \alpha_2$. Note $x, \ell_1, \ell_2, \ell_3, \ell_4, z$ are distinct ($x = \ell_4$ is impossible since $\ell_1 \ell_4$ is a rung edge, hence weakly supported). By the same check, $\ell_4 z$ is either non-weakly-supported (score $0$) or a rail edge (score $1$). Replace $\{\ell_1 x, \ell_2 \ell_3, \ell_4 z\}$ with $\{\ell_1 \ell_2, \ell_3 \ell_4, xz\}$ in $\alpha_2$: loses at most $2$ ($1$ from rung $\ell_2 \ell_3$ and at most $1$ from $\ell_4 z$) and gains $+2$ from $\{\ell_1 \ell_2, \ell_3 \ell_4\}$ (net $\ge 0$, strictly dropping the count of $L_{\mathrm{r}}$-vertices incident to a non-weakly-supported edge in $\alpha_2$ by at least $1$!).
  - Notice Props. 1–2 remain untouched (no vertex of $A \cup M$ is touched, and double-blue edges are untouched). Termination is immediate since $(-\text{score},\, |\{v \in L_{\mathrm{r}} : v \text{ is incident to a non-weakly-supported edge in }\alpha_2\}|)$ strictly decreases lexicographically.

- **Prop. 4 (No unsupported common $C$–$C$-edge lies in $\alpha_1 \cap \alpha_2$).** By Props. 1–3, the only possible edges in $\alpha_1 \cap \alpha_2$ outside $\Pi$ are unsupported $C$–$C$-edges (since $A \cup L_{\mathrm{r}}$ in $\alpha_1$, $I \cup A$ in $\alpha_2$, and $M$ in both are locked to weakly supported edges). Suppose $xb \in \alpha_1 \cap \alpha_2$ is an unsupported $C$–$C$-edge. Let $b$ belong to port $\{a, m_1, b\}$ of some edge gadget $e$ with opposite port $\{c, m_2, d\}$, where the rails of $e$ are $b - \ell_b - \ell_c - c$ and $a - \ell_a - \ell_d - d$. By Prop. 2, $a m_1 \in \alpha_1 \cap \alpha_2$ (score $+3$). By Prop. 3, $\alpha_2$ matches $\{\ell_a, \ell_b, \ell_c, \ell_d\}$ using only middle rails $\{\ell_a \ell_d, \ell_b \ell_c\}$ or both rungs $\{\ell_a \ell_b, \ell_c \ell_d\}$ (since $a, b$ and one of $c, d$ are covered outside the rails, at most one corner in $\{a, b, c, d\}$ is available to match into the $4$-vertex set $\{\ell_a, \ell_b, \ell_c, \ell_d\}$; by parity, zero outer-rail edges occur, so $\{\ell_a, \ell_b, \ell_c, \ell_d\}$ is matched internally by either two middle rails or two rungs). Note $xb$ cannot join $a$ and $b$ (ruled out by $a m_1 \in \alpha_1 \cap \alpha_2$).
  - **Case 1 ($m_2 d \in \alpha_2$):** Let $cz \in \alpha_2$ (note $cz$ is unsupported in $\alpha_2$; if $x = c$, then $z = b$).
    - *If $x = c$ (so $xb = cb$):* Replace $\{cb, \ell_b \ell_c\}$ (or $\{cb, \ell_a \ell_b, \ell_c \ell_d\}$) in $\alpha_2$ with $\{b \ell_b, \ell_c c\}$ (or $\{b \ell_b, \ell_a \ell_d, \ell_c c\}$). Loss $= 2$ (resp. $3$), gain $= 2$ (resp. $3$), net $= 0$, removing $cb$ from $\alpha_1 \cap \alpha_2$.
    - *If $x \ne c$:* Then $x, b, \ell_b, \ell_c, c, z$ are distinct. In $\alpha_2$, replace $\{xb, \ell_b \ell_c, cz\}$ (or $\{xb, \ell_a \ell_b, \ell_c \ell_d, cz\}$) with $\{b \ell_b, \ell_c c, xz\}$ (or $\{b \ell_b, \ell_a \ell_d, \ell_c c, xz\}$). If $cz \notin \alpha_1$, then $cz$ scored $0$, so net $\ge 0$ and $xb$ is removed. If $cz \in \alpha_1 \cap \alpha_2$, also replace $\{xb, cz\}$ in $\alpha_1$ with $\{bc, xz\}$ (keeping $xz \in \alpha_1 \cap \alpha_2$ for $+1$, net $\ge 0$, removing both $xb$ and $cz$ while adding at most one common unsupported edge $xz$!).
  - **Case 2 ($m_2 c \in \alpha_2$):** Let $dz \in \alpha_2$ (note $x \ne c$ since $m_2 c \in \alpha_2$; if $x = d$, then $z = b$). In all subcases, flip the port edge $a m_1$ to $m_1 b$ in **both** $\alpha_1$ and $\alpha_2$ (changes score by $-3 + 3 = 0$, preserving Prop. 2!).
    - *If $x = d$ (so $xb = db$):* In $\alpha_2$, replace $\{a m_1, db, \ell_a \ell_d\}$ (or with rungs $\ell_a \ell_b, \ell_c \ell_d$) by $\{m_1 b, a \ell_a, \ell_d d\}$ (or with $\ell_b \ell_c$); in $\alpha_1$, replace $\{a m_1, db\}$ by $\{m_1 b, ad\}$. Net $= 0$, removing $db$ from $\alpha_1 \cap \alpha_2$ (since $a, d$ are matched to $\ell_a, \ell_d$ in $\alpha_2$, $ad \notin \alpha_2$).
    - *If $x \ne d$:* In $\alpha_2$, replace $\{a m_1, xb, \ell_a \ell_d, dz\}$ (or with rungs $\ell_a \ell_b, \ell_c \ell_d$) by $\{m_1 b, a \ell_a, \ell_d d, xz\}$ (or with $\ell_b \ell_c$). In $\alpha_1$, if $dz \notin \alpha_1$ replace $\{a m_1, xb\}$ by $\{m_1 b, ax\}$ (net $\ge 0$, removing $xb$); if $dz \in \alpha_1 \cap \alpha_2$ replace $\{a m_1, xb, dz\}$ by $\{m_1 b, ad, xz\}$ (preserving $xz \in \alpha_1 \cap \alpha_2$, net $\ge 0$, removing both $xb$ and $dz$ while adding at most one common unsupported edge $xz$!).
  - Props. 1–3 remain preserved (all changes inside $M$ keep port edges, and inside $L_{\mathrm{r}}$ keep rails/rungs), and the number of unsupported edges in $\alpha_1 \cap \alpha_2$ strictly decreases at every step!
  - **Corollary:** After Props. 1–4, **$\alpha_1 \cap \alpha_2 \subseteq \Pi$** (only port edges and rung edges can be common). Hence every unsupported edge of $\alpha_1$ contributes **$0$**, and every unsupported non-rung edge of $\alpha_2$ contributes **$0$**.

- **Prop. 5 ($\alpha_1 \subseteq \pi_1 \cup \pi_2$, and $\alpha_1$ is uniform on every $L$-cycle and every $R$-cycle).**
  Consider any vertex gadget $W$ (an $L$-cycle of length $12$ with $k = 3$ ports, or an $R$-cycle of length $8$ with $k = 2$ ports). By Prop. 2, $\alpha_1$ picks exactly one port edge in each of the $k$ ports (color red $= \pi_1$ if $(m_p, c_{2,p})$, green $= \pi_2$ if $(c_{1,p}, m_p)$). No two consecutive vertices along $W$ can both be incident to unsupported $\alpha_1$-edges, since by Corollary of Prop. 4 both edges score $0$, so replacing them by the cycle edge between them plus the edge joining their outer endpoints strictly increases the score by $+1$.
  - For each port $p$ and its succeeding port $p' = (p+1) \bmod k$, consider the arc $c_{2,p} - \mathrm{iv}_{p'} - c_{1,p'}$ (edge $c_{2,p} \mathrm{iv}_{p'} \in \pi_2$, edge $\mathrm{iv}_{p'} c_{1,p'} \in \pi_1$):
    - If $p$ is **red** and $p'$ is **red**: $c_{2,p}$ is covered, $c_{1,p'}$ is free $\implies$ $\mathrm{iv}_{p'} c_{1,p'} \in \alpha_1$ (supported, $0$ unsupported vertices on this arc).
    - If $p$ is **green** and $p'$ is **green**: $c_{1,p'}$ is covered, $c_{2,p}$ is free $\implies$ $c_{2,p} \mathrm{iv}_{p'} \in \alpha_1$ (supported, $0$ unsupported vertices).
    - If $p$ is **red** and $p'$ is **green**: both $c_{2,p}$ and $c_{1,p'}$ are covered $\implies$ $\mathrm{iv}_{p'}$ is forced onto an unsupported $I$-edge.
    - If $p$ is **green** and $p'$ is **red**: both $c_{2,p}$ and $c_{1,p'}$ are free $\implies$ by no-adjacent-unsupported, $\alpha_1$ picks exactly one of $\{c_{2,p} \mathrm{iv}_{p'},\, \mathrm{iv}_{p'} c_{1,p'}\}$, forcing exactly one unsupported $C$-edge (at $c_{1,p'}$ or $c_{2,p}$).
  - Thus a uniform gadget ($k$ red or $k$ green ports) has **$0$** unsupported edges and **$2k$** supported edges inside $W$.
  - Since every non-uniform $L$-cycle ($k = 3$) has exactly one transition `red -> green` and one `green -> red`, it has exactly **$2$** unsupported edges (one $I$-edge, one $C$-edge) and **$2k - 1 = 5$** supported edges inside $W$, with a unique **majority color** matching $2$ of its $3$ ports (so switching to uniform in that color changes **only $1$** port edge!).
  - Since every non-uniform $R$-cycle ($k = 2$) has exactly one red port and one green port, it has exactly **$2$** unsupported edges and **$2k - 1 = 3$** supported edges inside $W$; switching to uniform **red** (or uniform **green**) changes **only $1$** port edge!
  - Now **simultaneously** delete all unsupported edges of $\alpha_1$ (all of which score $0$, and by Props. 1–2 every endpoint of every unsupported $\alpha_1$-edge lies in some non-uniform $L$- or $R$-cycle!) and replace the matching inside every non-uniform $L$-cycle by its majority-color uniform matching, and inside every non-uniform $R$-cycle by its uniform red matching! Since distinct vertex gadgets are vertex-disjoint, the result $\alpha_1'$ is a valid perfect matching with $\alpha_1' \subseteq \pi_1 \cup \pi_2$, uniform on every $L$- and $R$-cycle, and preserving $\pi_1 \cap \pi_2 \subseteq \alpha_1'$. On each non-uniform gadget $W$, we gain $+1$ supported edge inside $W$ ($5 \to 6$ on $L$, $3 \to 4$ on $R$) and lose at most $1$ overlap point from the single flipped port edge (net change $\ge 0$ at every $W$ independently!).

- **Prop. 6 ($\alpha_2 \subseteq \pi_3 \cup \pi_4$).** By Props. 1–3, every remaining unsupported edge of $\alpha_2$ is either a rung edge of some edge gadget (score $+1$ via $\alpha_1 \cap \alpha_2$) or an unsupported $C$–$C$-edge (score $0$ by Corollary of Prop. 4). Fix any edge gadget $e$ (either twisted or untwisted), whose blue $10$-cycle has ports $\{u_t, u_m, u_b\}$ and $\{v_t, v_m, v_b\}$ and ladder vertices $\{r_{1t}, r_{1b}, r_{2t}, r_{2b}\}$. By Prop. 2, $\alpha_2$ picks one port edge at $u_m$ (covering $u_t$ or $u_b$) and one at $v_m$ (covering $v_t$ or $v_b$). Let $o_u, o_v \in \{0, 1\}$ denote whether $\alpha_2$'s port edges match $\alpha_1$'s port edges. By Prop. 3, the $4$ ladder vertices are matched using only rails and rungs, giving exactly three cases for the gadget's score contribution:
  - *Case A (0 unsupported $C$–$C$-edges):* $\alpha_2$'s chosen port edges leave both free corners on the **same** rail (top or bottom), joined by $3$ blue rail edges ($2$ outer + $1$ opposite middle rail). Score $= 2 + 3 + o_u + o_v = 5 + o_u + o_v$.
  - *Case B1 (2 rungs $r_{1t} r_{1b}, r_{2t} r_{2b} \in \alpha_2$, both free corners on unsupported $C$–$C$-edges):* Score $= 2 + 2 + o_u + o_v = 4 + o_u + o_v$.
  - *Case B2 (2 middle rails $r_{1t} r_{2t}, r_{1b} r_{2b} \in \alpha_2$, both free corners on unsupported $C$–$C$-edges):* Score $= 2 + 2 + o_u + o_v = 4 + o_u + o_v$.

  Simultaneously delete all unsupported $C$–$C$-edges of $\alpha_2$ (score $0$ each) and, on every Case-B1/B2 edge gadget $e$, replace $\alpha_2$'s matching on $e$'s $10$-cycle by the better of the two Case-A configurations (choosing both covered ports on the top rail, or both on the bottom rail). Call the best Case-A score $A^*(e)$:
  - If $\alpha_1$'s two port edges on $e$ lie on the **same** rail, then $A^*(e) = 5 + 1 + 1 = 7 \ge 4 + o_u + o_v$ always!
  - If $\alpha_1$'s two port edges on $e$ lie on **opposite** rails, then $A^*(e) = 5 + 1 + 0 = 6 \ge 4 + o_u + o_v$ always!

  (Verified exhaustively over all $32/32$ `(twist, pu1, pv1, pu2, pv2)` configurations in `verify.py` Stage 3!) Thus the new $\alpha_2'$ is a valid perfect matching with $\alpha_2' \subseteq \pi_3 \cup \pi_4$, preserving $\alpha_1'$, and with total score $\ge S_{T_1}(\alpha_1, \alpha_2)$. $\square$

### Lemma 5 (Exact Value of $S_{\mathrm{circ}}(V_{\mathrm{main}}, T_1)$)

$$S_{\mathrm{circ}}(V_{\mathrm{main}}, T_1) = 41 m' + \mathrm{MaxCut}(G').$$

**Proof.** By Lemma 4, restrict to normal-form pairs $(\alpha_1, \alpha_2)$. Assigning color $c(x) = 0$ (red, $\pi_1$) or $c(x) = 1$ (green, $\pi_2$) to every $L$-cycle ($x \in V'$) and color $c(w_e) \in \{0, 1\}$ to every $R$-cycle ($e \in E'$) uniquely determines $\alpha_1$ (together with all rungs and $a_1 a_2$ edges, which are fixed by Prop. 1):
- **Fixed $\mathrm{sim}(\pi_1, \alpha_1) + \mathrm{sim}(\pi_2, \alpha_1)$:** Each $L$-port contributes $2$ ($1$ port edge $+ 1$ inter-port edge $\implies 2 \cdot 2m' = 4m'$); each $R$-port contributes $2$ ($\implies 2 \cdot 2m' = 4m'$); each of the $2m'$ edge gadgets has $3$ double `R+G` edges contributing $2$ each ($\implies 6 \cdot 2m' = 12m'$). Subtotal $= 20m'$.
- **Fixed $\mathrm{sim}(\alpha_2, \pi_3) + \mathrm{sim}(\alpha_2, \pi_4)$:** Each of the $2m'$ edge gadgets has $2$ double-blue auxiliary edges contributing $2$ each ($4$) plus $5$ edges of its blue $10$-cycle contributing $1$ each ($5$), subtotal $9 \cdot 2m' = 18m'$.
- **Variable overlap $|\alpha_1 \cap \alpha_2|$:** Only port edges can lie in $\alpha_1 \cap \alpha_2$ (all rungs and $a_1 a_2$ are outside $\pi_3 \cup \pi_4$; all $L.\mathrm{iv}\,a_1, a_2\,R.\mathrm{iv}$ and rail edges are outside $\pi_1 \cup \pi_2$). For each edge gadget $e'$ joining $x \in V'$ and $w_e \in R$, by Case A of Prop. 6, the maximum overlap achieved by choosing $\alpha_2$ on the $10$-cycle is:
  - For twisted $g_e^{\mathrm{tw}}$ (between $u$ and $w_e$): red uses bottom corner $c_2$ (`m-c2`) and green uses top corner $c_1$ (`c1-m`), while the twist puts `u.c1` with `w_e.c2` on the top rail and `u.c2` with `w_e.c1` on the bottom rail! Thus $\alpha_2$'s two matched port edges share the same rail iff $c(u) \ne c(w_e)$: maximum overlap is **$2$ if $c(u) \ne c(w_e)$**, and **$1$ if $c(u) = c(w_e)$**!
  - For untwisted $g_e^{\mathrm{un}}$ (between $v$ and $w_e$): the rails pair `v.c1` with `w_e.c1` and `v.c2` with `w_e.c2`, so $\alpha_2$ matches both iff $c(v) = c(w_e)$: maximum overlap is **$2$ if $c(v) = c(w_e)$**, and **$1$ if $c(v) \ne c(w_e)$**!
- Maximizing over $c(w_e) \in \{0, 1\}$ independently for each edge $e = (u, v) \in E'$:
  - If $c(u) \ne c(v)$, setting $c(w_e) := c(v)$ achieves $2 + 2 = 4$;
  - If $c(u) = c(v)$, either value of $c(w_e)$ achieves $2 + 1 = 3$ (since one of $c(w_e) \ne c(u), c(w_e) = c(v)$ holds and the other fails).

Hence the maximum overlap is $3m' + \mathrm{MaxCut}(G')$, and the grand total is
$$S_{\mathrm{circ}}(V_{\mathrm{main}}, T_1) = 20m' + 18m' + 3m' + \mathrm{MaxCut}(G') = 41m' + \mathrm{MaxCut}(G'). \qquad \square$$

---

## 5. Proof of Theorem 1 (Strict Separation, Zero Ties)

Substitute $m' = 4m$, $\mathrm{MaxCut}(G') = 4\,\mathrm{MaxCut}(G)$, and $B = 2m + 2K - 1$ into Lemmas 2, 3, and 5:
- $S_{\mathrm{circ}}(T_1) = 41(4m) + 4\,\mathrm{MaxCut}(G) + 6(2m + 2K - 1) = 176m + 12K - 6 + 4\,\mathrm{MaxCut}(G)$;
- $S_{\mathrm{circ}}(T_1) \le S_{\mathrm{mixed}}(T_1) \le S_{\mathrm{circ}}(T_1) + \tfrac{1}{2}$;
- $S_{\mathrm{circ}}(T_2) = S_{\mathrm{mixed}}(T_2) = 40(4m) + 8(2m + 2K - 1) = 176m + 16K - 8$;
- $S_{\mathrm{circ}}(T_3) \le S_{\mathrm{mixed}}(T_3) \le 40(4m) + 6(2m + 2K - 1) = 172m + 12K - 6$.

First, in both models, $S(T_1) - S(T_3) \ge 4m + 4\,\mathrm{MaxCut}(G) > 0$ (since $m \ge 1$). Second, compare $T_1$ and $T_2$:
- **YES instance ($\mathrm{MaxCut}(G) \ge K$):**
  $$S_{\mathrm{mixed}}(T_1) - S_{\mathrm{mixed}}(T_2) \ge S_{\mathrm{circ}}(T_1) - S_{\mathrm{circ}}(T_2) = 4\bigl(\mathrm{MaxCut}(G) - K\bigr) + 2 \ge +2 > 0.$$
  Thus $T_1$ strictly beats both $T_2$ and $T_3$ in both models.
- **NO instance ($\mathrm{MaxCut}(G) \le K - 1$):**
  $$S_{\mathrm{circ}}(T_2) - S_{\mathrm{circ}}(T_1) = 4\bigl(K - \mathrm{MaxCut}(G)\bigr) - 2 \ge +2 > 0,$$
  $$S_{\mathrm{mixed}}(T_2) - S_{\mathrm{mixed}}(T_1) \ge 4\bigl(K - \mathrm{MaxCut}(G)\bigr) - 2 - \tfrac{1}{2} \ge +\tfrac{3}{2} > 0,$$
  and $S(T_2) - S(T_3) \ge 4m + 2B = 8m + 4K - 2 > 0$ (since $m, K \ge 1$). Thus $T_2$ strictly beats both $T_1$ and $T_3$ in both models.

Since `Cubic-Max-Cut` is $\mathsf{NP}$-complete (Alimonti–Kann, *Theor. Comput. Sci.* **237**:123–134, 2000; cited as `[maxcut]` in `1112.2172v2`), and the reduction runs in $O(m)$ time with zero ties and pure perfect matchings, computing the Correct Quartet is $\mathsf{NP}$-hard in both the general (mixed linear + circular) and purely circular multichromosomal breakpoint models. $\blacksquare$
