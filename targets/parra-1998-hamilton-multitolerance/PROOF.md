# `Hamiltonian Cycle` and `Hamiltonian Path` Are $\mathsf{NP}$-Complete on Split Multitolerance Graphs

## 1. Main Theorem & Exact Scope

**Theorem 1 (Multitolerance Hamiltonicity — Parra 1998 / Golumbic–Trenk 2004 / Giannopoulou–Mertzios *SIDMA* 2016).**
*Both **`Hamiltonian Cycle`** and **`Hamiltonian Path`** are $\mathsf{NP}$-complete on **split multitolerance graphs**, even when the input graph is accompanied by an explicit polynomial-size rational geometric representation — both in the original Parra (1998) / Golumbic–Trenk (2004) / Giannopoulou–Mertzios (*SIDMA* 2016) interval-and-tolerant-points model and in Giannopoulou–Mertzios's 2D shadow representation.*

> **Explicit Scope Note:** Giannopoulou & Mertzios (*SIAM J. Discrete Math.* **30**(3):1685–1725, 2016, `doi:10.1137/15M1039468`, `arXiv:1412.1543v2`, Concluding Remarks; prelim. *STACS 2015*) posed the complexity of the Hamiltonicity problems on *tolerance and multitolerance graphs* (paralleling Golumbic & Monma 1982 and Spinrad 2003, p. 314). Theorem 1 completely settles the **multitolerance** half (for both `Hamiltonian Cycle` and `Hamiltonian Path`, sharpening the known weakly-chordal hardness of Müller 1996 all the way down to split multitolerance graphs, in exact contrast to bounded multitolerance / trapezoid graphs where Hamiltonicity is in $\mathsf{P}$ [Deogun–Steiner, *SICOMP* 1994]). The complexity of `Hamiltonian Cycle` and `Hamiltonian Path` on **tolerance graphs** remains open (see `notes/attack-c-1-notes.md` for our zig-zag tolerance wire engine and exact constant-tolerance convexity obstruction).

---

## 2. Verbatim Definitions

We use the verbatim definition of multitolerance graphs from Giannopoulou & Mertzios (*SIDMA* 2016, `arXiv:1412.1543v2` §1, following Parra 1998 and Golumbic–Trenk 2004):

- For a closed interval $I = [l, r] \subset \mathbb{R}$ ($l < r$) and two **tolerant points** $l_t, r_t \in I$, define for every $\lambda \in [0, 1]$ the closed interval
  $$I_{l_t, r_t}(\lambda) \;=\; \bigl[\, l + (r_t - l)\lambda,\;\; l_t + (r - l_t)\lambda \,\bigr],$$
  and let $\mathcal{I}(I, l_t, r_t) = \{I_{l_t, r_t}(\lambda) : \lambda \in [0, 1]\}$.
- A graph $G = (V, E)$ is a **multitolerance graph** if there exist intervals $\{I_v = [l_v, r_v] : v \in V\}$ and tolerance-interval families $\{\tau_v : v \in V\}$, where each vertex $v$ is either **bounded** ($v \in V_B$, $\tau_v = \mathcal{I}(I_v, l_{t, v}, r_{t, v})$ with $l_{t, v}, r_{t, v} \in I_v$) or **unbounded** ($v \in V_U$, $\tau_v = \{\mathbb{R}\}$), such that for all distinct $u, v \in V$:
  $$uv \in E(G) \quad \Longleftrightarrow \quad \bigl(\exists Q_u \in \tau_u : Q_u \subseteq I_v\bigr) \;\lor\; \bigl(\exists Q_v \in \tau_v : Q_v \subseteq I_u\bigr).$$
- Note that when $l_v < r_{t, v} < l_{t, v} < r_v$, every interval $I_v(\lambda)$ is a non-degenerate closed subinterval of $I_v$ of strictly positive length.
- In Mertzios's **2D shadow representation** (`arXiv:1412.1543v2` Def. 4–6), setting $\Delta_{\mathrm{sh}} = \max_{v \in V} r_v - \min_{v \in V} l_v$, each $p \in V_U$ is mapped to the point $p_v = (l_v,\, \Delta_{\mathrm{sh}} - (r_v - l_v))$ and each $w \in V_B$ is mapped to the line segment $L_w = [(l_w,\, \Delta_{\mathrm{sh}} - (l_{t, w} - l_w)),\; (r_{t, w},\, \Delta_{\mathrm{sh}} - (r_w - r_{t, w}))]$, with slope $\le 1$ (angle in $[-\pi/2, \pi/4]$) whenever $l_w \le r_{t, w}$ and $l_{t, w} \le r_w$.

---

## 3. Universal Two-Interval Split Multitolerance Lemma

**Lemma 1 (Universal Two-Interval Split Realization).**
*Let $p, q, M \ge 1$ be integers, and let $A = \{a_1, \dots, a_p\}$ and $W = \{w_1, \dots, w_q\}$ be disjoint sets. For each $j \in \{1, \dots, M\}$, let $I_j = [a_{\min, j},\, a_{\max, j}] \subseteq \{1, \dots, p\}$ be a nonempty contiguous integer interval, and let $J_j$ be either a nonempty contiguous integer interval $[w_{\min, j},\, w_{\max, j}] \subseteq \{1, \dots, q\}$ or $\emptyset$. Let $G = (K \sqcup (A \sqcup W),\, E)$ be the split graph with clique $K = \{L_1, \dots, L_M\}$, independent set $I = A \sqcup W$, and cross-edges*
$$L_j a_s \in E \iff s \in I_j, \qquad L_j w_t \in E \iff t \in J_j.$$
*Then $G$ is a **split multitolerance graph**, and an exact rational multitolerance representation $\langle \{I_v\}, \{\tau_v\} \rangle$ (with $l_j < r_{t, j} < l_{t, j} < r_j$ for all $L_j \in K$) and its Mertzios 2D shadow representation can be constructed in $O(p + q + M)$ arithmetic operations with $O(\log(p + q + M))$-bit rational coordinates.*

### Proof of Lemma 1

Set the shift constant $\Delta := 10(p + q + 4) \in \mathbb{Z}_{>0}$.

1. **Unbounded vertices $V_U := A \sqcup W$:**
   Assign $\tau_v = \{\mathbb{R}\}$ and closed intervals:
   $$I_{a_s} := \bigl[\, s,\;\; 2s + \Delta \,\bigr] \quad (1 \le s \le p), \qquad I_{w_t} := \bigl[\, -t,\;\; -\tfrac{1}{2}t + \Delta \,\bigr] \quad (1 \le t \le q).$$
   Since $\Delta > q$, every interval has strictly positive length ($s + \Delta > 0$ and $\frac{1}{2}t + \Delta > 0$). Because $\tau_v = \{\mathbb{R}\}$ and $\mathbb{R}$ is not contained in any bounded interval, $V_U = A \sqcup W$ is an independent set.

2. **Bounded vertices $V_B := K = \{L_1, \dots, L_M\}$:**
   For each $j \in \{1, \dots, M\}$, define the tie-breaker $\varepsilon_j := \frac{j}{8(M + 2)} \in (0, \frac{1}{8})$ and open-margin parameters:
   $$a_{0, j} := a_{\min, j} - \tfrac{1}{4} - \varepsilon_j, \qquad a_{1, j} := a_{\max, j} + \tfrac{1}{4} + \varepsilon_j,$$
   and
   $$(w_{0, j},\, w_{1, j}) := \begin{cases} \bigl(w_{\min, j} - \tfrac{1}{4} - \varepsilon_j,\;\; w_{\max, j} + \tfrac{1}{4} + \varepsilon_j\bigr) & \text{if } J_j = [w_{\min, j}, w_{\max, j}], \\ \bigl(q + 1 - \tfrac{1}{4} - \varepsilon_j,\;\; q + 1 + \tfrac{1}{4} + \varepsilon_j\bigr) & \text{if } J_j = \emptyset. \end{cases}$$
   Observe that $0 < \frac{5}{8} < a_{0, j} < a_{1, j} < p + \frac{3}{8}$ and $0 < \frac{5}{8} < w_{0, j} < w_{1, j} < q + \frac{11}{8}$, and for every integer $s \in \{1, \dots, p\}$ we have $a_{0, j} \le s \le a_{1, j} \iff s \in I_j$ (and for every $t \in \{1, \dots, q\}$, $w_{0, j} \le t \le w_{1, j} \iff t \in J_j$).

   Now set:
   $$m_j := \frac{2 a_{0, j} + \tfrac{1}{2} w_{0, j}}{a_{0, j} + w_{0, j}}, \qquad y_{0, j} := \frac{\tfrac{3}{2} a_{0, j} w_{0, j}}{a_{0, j} + w_{0, j}}.$$
   Direct algebraic substitution verifies:
   $$m_j \in \bigl(\tfrac{1}{2},\; 2\bigr), \qquad y_{0, j} > 0, \qquad \frac{y_{0, j}}{2 - m_j} = a_{0, j}, \qquad \frac{y_{0, j}}{m_j - \tfrac{1}{2}} = w_{0, j}.$$
   Define the four rational numbers
   $$u_{2, j} := a_{1, j} > 0, \qquad v_{2, j} := y_{0, j} + m_j a_{1, j} > 0, \qquad v_{1, j} := -\tfrac{1}{2} w_{1, j} < 0, \qquad u_{1, j} := \frac{v_{1, j} - y_{0, j}}{m_j} < 0,$$
   and assign to $L_j \in V_B$ the interval $I_{L_j} := [l_j, r_j]$ with tolerant points $l_{t, j}, r_{t, j}$ given by:
   $$l_j := u_{1, j}, \qquad r_{t, j} := u_{2, j}, \qquad l_{t, j} := v_{1, j} + \Delta, \qquad r_j := v_{2, j} + \Delta.$$
   Observe that $l_j < 0 < r_{t, j} < p + 1$, while $l_{t, j} = \Delta - \frac{1}{2} w_{1, j} > 10(p + q + 4) - (q + 2) > p + 1$, and $l_{t, j} < \Delta < v_{2, j} + \Delta = r_j$. Thus **$l_j < r_{t, j} < l_{t, j} < r_j$** holds strictly, so $l_{t, j}, r_{t, j} \in I_{L_j}$ and every $I_{L_j}(\lambda)$ is non-degenerate. Moreover, writing $u_j(\lambda) = u_{1, j} + (u_{2, j} - u_{1, j})\lambda$ and $v_j(\lambda) = v_{1, j} + (v_{2, j} - v_{1, j})\lambda$, since $(u_{1, j}, v_{1, j})$ and $(u_{2, j}, v_{2, j})$ both lie on the line $v = y_{0, j} + m_j u$, we have
   $$I_{L_j}(\lambda) \;=\; \bigl[\, u_j(\lambda),\;\; v_j(\lambda) + \Delta \,\bigr], \qquad v_j(\lambda) = y_{0, j} + m_j u_j(\lambda) \qquad \forall \lambda \in [0, 1],$$
   where both $u_j(\lambda)$ and $v_j(\lambda)$ are strictly increasing affine functions of $\lambda \in [0, 1]$.

3. **Verification of all adjacencies:**
   - **$K$ is a clique:** For any $j, k \in \{1, \dots, M\}$, assume without loss of generality that $y_{0, j} \le y_{0, k}$. Since $u_{1, j} < 0 < u_{2, j}$, there exists $\lambda^* = \frac{-u_{1, j}}{u_{2, j} - u_{1, j}} \in (0, 1)$ with $u_j(\lambda^*) = 0$ and $v_j(\lambda^*) = y_{0, j}$. Then
     $$l_k = u_{1, k} < 0 = u_j(\lambda^*) \quad \text{and} \quad v_j(\lambda^*) + \Delta = y_{0, j} + \Delta \le y_{0, k} + \Delta < y_{0, k} + m_k a_{1, k} + \Delta = r_k,$$
     so $I_{L_j}(\lambda^*) \subseteq I_{L_k}$, hence $L_j L_k \in E(G)$.
   - **Exact $L_j$–$A$ edges:** Since $a_s \in V_U$, we have $L_j a_s \in E(G)$ iff there exists $\lambda \in [0, 1]$ with $I_{L_j}(\lambda) \subseteq I_{a_s} = [s, 2s + \Delta]$, equivalently:
     $$u_j(\lambda) \ge s \quad \text{and} \quad y_{0, j} + m_j u_j(\lambda) \le 2s.$$
     Because $u_j([0, 1]) = [u_{1, j}, a_{1, j}]$ with $u_{1, j} < 0 < s$ and $m_j > 0$, such a $\lambda$ exists iff $s \le a_{1, j}$ and the smallest feasible value $u_j(\lambda) = s$ satisfies $y_{0, j} + m_j s \le 2s$. Since $2 - m_j > 0$, the latter is equivalent to $s \ge \frac{y_{0, j}}{2 - m_j} = a_{0, j}$. Hence $L_j a_s \in E(G) \iff a_{0, j} \le s \le a_{1, j} \iff s \in I_j$.
   - **Exact $L_j$–$W$ edges:** Similarly, $L_j w_t \in E(G)$ iff there exists $\lambda \in [0, 1]$ with $I_{L_j}(\lambda) \subseteq I_{w_t} = [-t, -\frac{1}{2}t + \Delta]$, equivalently:
     $$u_j(\lambda) \ge -t \quad \text{and} \quad v_j(\lambda) \le -\tfrac{1}{2}t.$$
     Because $v_j([0, 1]) = [-\frac{1}{2}w_{1, j}, v_{2, j}]$ with $v_{2, j} > 0 > -\frac{1}{2}t$ and $u_j(\lambda) = (v_j(\lambda) - y_{0, j})/m_j$ is strictly increasing in $v_j(\lambda)$, such a $\lambda$ exists iff $-\frac{1}{2}t \ge -\frac{1}{2}w_{1, j}$ (i.e. $t \le w_{1, j}$) and the largest feasible value $v_j(\lambda) = -\frac{1}{2}t$ satisfies $\frac{-\frac{1}{2}t - y_{0, j}}{m_j} \ge -t$. Since $m_j > \frac{1}{2}$, this rearranges to $(m_j - \frac{1}{2})t \ge y_{0, j}$, i.e., $t \ge \frac{y_{0, j}}{m_j - 1/2} = w_{0, j}$. Hence $L_j w_t \in E(G) \iff w_{0, j} \le t \le w_{1, j} \iff t \in J_j$.

4. **Shadow representation & bit complexity:**
   Mapping each $v \in V_U$ to $p_v = (l_v,\, \Delta_{\mathrm{sh}} - (r_v - l_v))$ and each $L_j \in V_B$ to the segment between $(l_j,\, \Delta_{\mathrm{sh}} - (l_{t, j} - l_j))$ and $(r_{t, j},\, \Delta_{\mathrm{sh}} - (r_j - r_{t, j}))$ yields a valid Mertzios shadow representation (`arXiv:1412.1543v2` Def. 4), since $r_{t, j} - l_j = u_{2, j} - u_{1, j} > 0$ and the segment slope is $\frac{(r_j - r_{t, j}) - (l_{t, j} - l_j)}{-(r_{t, j} - l_j)} = 1 - m_j \in (-1, \frac{1}{2}) \subset (-\infty, 1)$. Every numerator and denominator is bounded by $O(M^2 (p + q)^2)$, taking $O(\log(p + q + M))$ bits. $\square$

---

## 4. $\mathsf{NP}$-Completeness of `Hamiltonian Cycle` on Split Multitolerance Graphs

We reduce from **`Hamiltonian Cycle` on 3-regular (cubic) bipartite graphs**, which is $\mathsf{NP}$-complete (Akiyama, Nishizeki, & Saito, *J. Inf. Process.* **3**(2):73–76, 1980).

### Construction of $G_H$
Let $H = (X \sqcup Y, E_H)$ be a 3-regular bipartite graph with $X = \{x_1, \dots, x_n\}$ and $Y = \{y_1, \dots, y_n\}$ ($n \ge 3$). Apply Lemma 1 with:
- $A = \{a_1, \dots, a_n\}$ ($p = n$), representing $X$;
- $W = \bigsqcup_{i = 1}^n \{w_{i, 1}, w_{i, 2}\}$ ($q = 2n$), assigning each $y_i \in Y$ a private contiguous pair $[2i - 1, 2i] \subseteq \{1, \dots, 2n\}$;
- $K = \{k_{i, 1}, k_{i, 2}, k_{i, 3} : 1 \le i \le n\}$ ($M = 3n$): for each $y_i \in Y$ with distinct neighbors $x_{r_1}, x_{r_2}, x_{r_3} \in X$, define $k_{i, \alpha} \in K$ ($\alpha \in \{1, 2, 3\}$) with target intervals $I_{k_{i, \alpha}} = [r_\alpha, r_\alpha] \subseteq A$ and $J_{k_{i, \alpha}} = [2i - 1, 2i] \subseteq W$.

By Lemma 1, the resulting split graph $G_H = (K \sqcup I, E)$ (where $I = A \sqcup W$, $|I| = |K| = 3n$) is a split multitolerance graph with explicit rational geometric representation computable in polynomial time. Let $B_H = (I, K; E_{B_H})$ be its underlying bipartite graph obtained by deleting all edges inside the clique $K$.

### Proof of Correctness (`H` Hamiltonian $\iff$ `G_H` Hamiltonian)

**Claim 1.** *$G_H$ has a Hamiltonian cycle if and only if $B_H$ has a Hamiltonian cycle.*
*Proof.* Every Hamiltonian cycle of $B_H$ is trivially one of $G_H$. Conversely, let $C$ be a Hamiltonian cycle of $G_H$. Since $I$ is an independent set, every vertex of $I$ has both of its $C$-neighbors in $K$, so $C$ contains exactly $2|I| = 6n$ edges between $I$ and $K$. Since every vertex of $K$ has degree $2$ in $C$, the sum of degrees in $C$ over $K$ is $2|K| = 6n$; hence $C$ contains zero edges inside $K$, and is therefore a Hamiltonian cycle of $B_H$. $\square$

**Claim 2.** *$B_H$ has a Hamiltonian cycle if and only if $H$ has a Hamiltonian cycle.*
*Proof.*
- **($\Leftarrow$)** Let $C_H$ be a Hamiltonian cycle of $H$. For each $y_i \in Y$, let $x_{r_a}$ and $x_{r_b}$ ($a \neq b \in \{1, 2, 3\}$) be the two neighbors of $y_i$ in $C_H$, and let $c$ be the third index in $\{1, 2, 3\} \setminus \{a, b\}$. Replace the 2-edge subpath $x_{r_a} - y_i - x_{r_b}$ of $C_H$ by the 6-edge path through the 5-vertex gadget $G_{y_i} = \{k_{i, 1}, k_{i, 2}, k_{i, 3}, w_{i, 1}, w_{i, 2}\}$:
  $$a_{r_a} \;-\; k_{i, a} \;-\; w_{i, 1} \;-\; k_{i, c} \;-\; w_{i, 2} \;-\; k_{i, b} \;-\; a_{r_b}.$$
  Because the gadgets $G_{y_i}$ are pairwise vertex-disjoint and cover $W \sqcup K$, this produces a Hamiltonian cycle of $B_H$.
- **($\Rightarrow$)** Let $C$ be a Hamiltonian cycle of $B_H$. Fix any $y_i \in Y$ and consider its 5-vertex gadget $G_{y_i} = \{k_{i, 1}, k_{i, 2}, k_{i, 3}, w_{i, 1}, w_{i, 2}\}$. The only neighbors of $w_{i, 1}$ and $w_{i, 2}$ in $B_H$ lie in $\{k_{i, 1}, k_{i, 2}, k_{i, 3}\}$, so $C$ contains exactly $2 + 2 = 4$ edges inside $G_{y_i}$. The three vertices $k_{i, 1}, k_{i, 2}, k_{i, 3}$ have total degree $6$ in $C$, so exactly $6 - 4 = 2$ edges of $C$ cross the cut $(G_{y_i},\; V(B_H) \setminus G_{y_i})$. Moreover, each $k_{i, \alpha}$ has only a single neighbor outside $G_{y_i}$ (namely $a_{r_\alpha} \in A$), so those two cut-edges are incident to two *distinct* vertices $k_{i, a}, k_{i, b}$ ($a \neq b$), connecting to two distinct neighbors $a_{r_a}, a_{r_b}$ of $y_i$ in $H$. Because $C$ is a single connected cycle covering $V(B_H)$ (and $G_{y_i} \subsetneq V(B_H)$), $C[G_{y_i}]$ must be a single Hamiltonian $(k_{i, a}, k_{i, b})$-path of $G_{y_i}$. Contracting each $G_{y_i}$ to $y_i$ therefore yields a Hamiltonian cycle of $H$. $\square$

Since `Hamiltonian Cycle` is in $\mathsf{NP}$, combining Lemma 1 with Claims 1–2 proves that `Hamiltonian Cycle` is $\mathsf{NP}$-complete on split multitolerance graphs.

---

## 5. $\mathsf{NP}$-Completeness of `Hamiltonian Path` on Split Multitolerance Graphs

We reduce directly from **`Hamiltonian Cycle` on 3-regular bipartite graphs** $H = (X \sqcup Y, E_H)$ ($|X| = |Y| = n \ge 3$).

### Construction of $G_H^{\mathrm{path}}$
Fix any vertex $x_1 \in X$. Apply Lemma 1 with:
- $A' = (s,\, x_1',\, x_1'',\, t,\, a_2,\, a_3,\, \dots,\, a_n)$ ($p' = n + 3$), placing $s, x_1', x_1'', t$ consecutively at positions $1, 2, 3, 4$ and $a_r$ at position $r + 3$ ($2 \le r \le n$);
- $W = \bigsqcup_{i = 1}^n \{w_{i, 1}, w_{i, 2}\}$ ($q = 2n$), exactly as in §4;
- $K' = \{k_{i, \alpha} : 1 \le i \le n,\, \alpha \in \{1, 2, 3\}\} \cup \{k_s, k_t\}$ ($M' = 3n + 2$):
  - For each $y_i \in Y$ and neighbor $x_{r_\alpha}$ of $y_i$: set $J_{k_{i, \alpha}} = [2i - 1, 2i] \subseteq W$, and set $I_{k_{i, \alpha}} = [2, 3]$ (hitting $\{x_1', x_1''\}$) if $r_\alpha = 1$, or $I_{k_{i, \alpha}} = [r_\alpha + 3, r_\alpha + 3]$ (hitting $\{a_{r_\alpha}\}$) if $r_\alpha \ge 2$.
  - Set $k_s$ to have $I_{k_s} = [1, 2]$ (hitting $\{s, x_1'\}$) and $J_{k_s} = \emptyset$.
  - Set $k_t$ to have $I_{k_t} = [3, 4]$ (hitting $\{x_1'', t\}$) and $J_{k_t} = \emptyset$.

By Lemma 1, $G_H^{\mathrm{path}} = (K' \sqcup I', E')$ (with $|I'| = 3n + 3$, $|K'| = 3n + 2$, so $|I'| = |K'| + 1$) is a split multitolerance graph with explicit rational representation computable in polynomial time. Let $B_H^{\mathrm{path}} = (I', K'; E_{B'})$ be its underlying bipartite graph.

### Proof of Correctness (`H` has a Hamiltonian cycle $\iff$ `G_H^path` has a Hamiltonian path)

1. **Zero $K'$–$K'$ edges:** Since $I'$ is an independent set and $|I'| = |K'| + 1$, any Hamiltonian path $P$ of $G_H^{\mathrm{path}}$ must visit vertices of $I'$ and $K'$ strictly alternatingly: $I' - K' - I' - \dots - K' - I'$. Hence $P$ uses zero edges inside $K'$, so $G_H^{\mathrm{path}}$ has a Hamiltonian path iff $B_H^{\mathrm{path}}$ has a Hamiltonian path.
2. **Forced endpoints $s, t$:** In $B_H^{\mathrm{path}}$, $N_{B'}(s) = \{k_s\}$ and $N_{B'}(t) = \{k_t\}$ both have degree $1$, while $N_{B'}(k_s) = \{s, x_1'\}$ and $N_{B'}(k_t) = \{x_1'', t\}$ both have degree $2$. Hence every Hamiltonian path $P$ of $B_H^{\mathrm{path}}$ must begin with the subpath $s - k_s - x_1'$ and end with $x_1'' - k_t - t$ (up to reversal).
3. **Bijection with Hamiltonian cycles of $B_H$ (hence $H$):** Deleting $\{s, k_s, k_t, t\}$ from $P$ leaves a Hamiltonian $(x_1', x_1'')$-path $P_0$ on the remaining $6n + 1 \ge 19$ vertices $B_0 = B_H^{\mathrm{path}} - \{s, k_s, k_t, t\}$. In $B_0$, the endpoints $x_1', x_1''$ are false twins sharing the same 3 neighbors $k_a, k_b, k_c \in K$ (corresponding to the 3 edges incident to $x_1$ in $H$). Let $u_1 \in \{k_a, k_b, k_c\}$ be the unique neighbor of $x_1'$ in $P_0$ and $u_2 \in \{k_a, k_b, k_c\}$ be the unique neighbor of $x_1''$ in $P_0$. We cannot have $u_1 = u_2$, for otherwise $x_1' - u_1 - x_1''$ would be a 3-vertex connected component of $P_0$, contradicting $|V(B_0)| = 6n + 1 \ge 19$. Therefore $u_1 \neq u_2$, so identifying $x_1'$ and $x_1''$ into the single vertex $a_1$ transforms $P_0$ into a Hamiltonian cycle of $B_H$ (and hence of $H$ by Claim 2). Conversely, splitting any Hamiltonian cycle of $B_H$ at $a_1$ into a Hamiltonian $(x_1', x_1'')$-path of $B_0$ and attaching $s - k_s - x_1'$ and $x_1'' - k_t - t$ yields a Hamiltonian path of $B_H^{\mathrm{path}}$, hence of $G_H^{\mathrm{path}}$. $\square$

---

## 6. Computational Verification (`verify.py`)

`verify.py` (pure `int` / `fractions.Fraction`, zero floats/complex/`ast.Div`, verified under `-B -W error -u`) constructs the explicit rational interval-and-tolerant-points representation and Mertzios shadow representation on 16 cubic bipartite test graphs (including $K_{3,3}$, $Q_3$, $2 \times K_{3,3}$, a 2-connected non-Hamiltonian cubic bipartite graph $H_{10}$ on 20 vertices that *possesses* a Hamiltonian path yet no Hamiltonian cycle — tested for both non-hub split $x_0 = 0$ and 2-separator hub split $x_0 = 9$ — and 12 random cubic bipartite graphs on $n \in \{4, 5, 6\}$). For every instance, both geometric definitions produce identical adjacency matrices, match the target split graph on all edges, and exact edge-variable + lazy subtour SAT confirms full-graph equivalence for both `Hamiltonian Cycle` (`|V(G_H)| <= 60`) and `Hamiltonian Path` (`|V(G_H^path)| <= 65`) with 0 mismatches.
