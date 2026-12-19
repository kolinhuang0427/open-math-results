# Recognition of Unit Tolerance Graphs Is NP-Complete

## Theorem Statement & Scope

**Theorem 1.** *The recognition problem for unit tolerance graphs (`UnitTol-Rec`) is **NP-complete**.*

- **Exact problem settled:** Martin C. Golumbic and Ann N. Trenk, *Tolerance Graphs* (Cambridge University Press, 2004), Chapter 14; George B. Mertzios, Ignasi Sau, and Shmuel Zaks, *"The recognition of tolerance and bounded tolerance graphs"*, `arXiv:1001.3251v2` (*STACS 2010* / *SIAM J. Comput.* **40**(5):1234–1257, 2011), §5; explicitly re-confirmed open on October 1, 2026 in Abdul Basit, David Suter, and Erchuan Zhang, `arXiv:2609.12293v2`, §1 and §5.
- **Scope note:** This proof settles `UnitTol-Rec` completely and unconditionally as **NP-complete**. The recognition complexity of the strictly larger class of proper tolerance graphs (`ProperTol-Rec`, where intervals have arbitrary lengths without proper containment, so left and right reaches need not be symmetric around a single center) remains open.

---

## 1. Preliminaries & Characterization

A finite simple undirected graph $G = (V, E)$ is a *unit tolerance graph* ($G \in \mathsf{UnitTol}$) if there exist intervals $I_u = [a_u, a_u + 1]$ of unit length and positive real tolerances $t_u > 0$ ($u \in V$) such that for all distinct $u, v \in V$,
$$uv \in E \iff |I_u \cap I_v| \ge \min\{t_u, t_v\}.$$

By Bogart, Fishburn, Isaak, and Langley (1995) (*Discrete Appl. Math.* **60**:99–117, Theorem 3; equivalently `2609.12293v2`, Fact 2.1(ii) and Observation 2.2(ii)), $\mathsf{UnitTol}$ coincides with the class of $50\%$-tolerance graphs and admits the following symmetric center–radius characterization:

**Proposition 1 (Center–Radius Characterization).** *A finite simple graph $G = (V, E)$ lies in $\mathsf{UnitTol}$ if and only if there exist centers $c : V \to \mathbb{R}$ and positive radii $r : V \to \mathbb{R}_{>0}$ such that for all distinct $u, v \in V$,*
$$uv \in E \iff |c_u - c_v| \le \max\{r_u, r_v\}. \tag{1}$$

*Proof (self-contained).* If $|V| \le 1$ or $G$ is complete, then $c_u := 0$, $r_u := 1$ (and $I_u := [0, 1]$, $t_u := \frac{1}{2}$) represent $G$ trivially. Assume $|V| \ge 2$ and $G$ has at least one non-edge.
- $(\Rightarrow)$ Given a unit tolerance representation $(I_u = [a_u, a_u + 1], t_u)_{u \in V}$ with $t_u > 0$, let $\eta_0 := \min(\{t_u : u \in V\} \cup \{\min\{t_u, t_v\} - |I_u \cap I_v| : uv \notin E\}) > 0$. First replace each $t_u$ by $t_u' := t_u - \frac{1}{2}\eta_0 > 0$: every non-edge remains strict ($|I_u \cap I_v| < \min\{t_u', t_v'\}$) and every edge becomes strict ($|I_u \cap I_v| > \min\{t_u', t_v'\}$). Second, let $\mu := \min_{u \neq v} \bigl||I_u \cap I_v| - \min\{t_u', t_v'\}\bigr| > 0$, choose $\eta_1 \in (0, \frac{1}{2}\mu)$, perturb $a_u$ to pairwise distinct $c_u$ with $|c_u - a_u| < \eta_1/2$ (setting $I_u' := [c_u, c_u + 1]$), and set $t_u'' := t_u' + \eta_1/2$ if $t_u' = 1$ and $t_u'' := t_u'$ otherwise. For every distinct $u, v$, $|I_u' \cap I_v'| - \min\{t_u'', t_v''\}$ differs from $|I_u \cap I_v| - \min\{t_u', t_v'\}$ by less than $\frac{3}{2}\eta_1 < \frac{3}{4}\mu$, so all strict edge and non-edge inequalities are preserved, all $c_u$ are distinct, and no $t_u'' = 1$. Now set $r_u := 1 - t_u'' > 0$ when $t_u'' < 1$, and $r_u := \frac{1}{2} \min_{w \neq u} |c_u - c_w| > 0$ when $t_u'' > 1$. For any distinct $u, v$:
  - If $t_u'', t_v'' > 1$, then $|I_u' \cap I_v'| \le 1 < \min\{t_u'', t_v''\}$ so $uv \notin E$, and $|c_u - c_v| > \max\{r_u, r_v\}$ by definition of $r_u, r_v$.
  - If $\min\{t_u'', t_v''\} < 1$, then $uv \in E \iff 1 - |c_u - c_v| > \min\{t_u'', t_v''\} \iff |c_u - c_v| < 1 - \min\{t_u'', t_v''\} = \max\{1 - t_u'', 1 - t_v''\}$. Since any vertex $w$ with $t_w'' > 1$ satisfies $r_w < |c_u - c_v|$, replacing $1 - t_w'' < 0$ by $r_w$ leaves the inequality $|c_u - c_v| \le \max\{r_u, r_v\}$ equivalent to $uv \in E$.
- $(\Leftarrow)$ Conversely, given $(c, r) \in \mathbb{R}^V \times \mathbb{R}_{>0}^V$ satisfying (1), let $M := 2 \max_{u \in V} r_u + 1 > 0$. Define $a_u := c_u / M$, $I_u := [a_u, a_u + 1]$, and $t_u := 1 - r_u / M \in (\frac{1}{2}, 1)$. Then for all distinct $u, v \in V$, since $\min\{t_u, t_v\} > \frac{1}{2} > 0$, we have $|I_u \cap I_v| \ge \min\{t_u, t_v\} \iff 1 - |a_u - a_v| \ge \min\{t_u, t_v\} \iff |a_u - a_v| \le \max\{r_u/M, r_v/M\} \iff |c_u - c_v| \le \max\{r_u, r_v\}$. Thus $(I_u, t_u)$ is a unit tolerance representation of $G$. $\square$

We denote the closed *ball* of vertex $u$ by $B(u) := [c_u - r_u, c_u + r_u]$. We say that *$u$ catches $v$* if $c_v \in B(u)$ (i.e., $|c_u - c_v| \le r_u$). Thus $uv \in E$ iff $u$ catches $v$ or $v$ catches $u$, and $uv \notin E$ iff neither catches the other (which forces $c_u \neq c_v$ since $r_u, r_v > 0$). Notice that (1) is invariant under every invertible affine map $c_u \mapsto \alpha c_u + \beta$, $r_u \mapsto |\alpha| r_u$ ($\alpha \in \mathbb{R} \setminus \{0\}$, $\beta \in \mathbb{R}$).

---

## 2. Membership in NP

**Proposition 2.** *$\mathsf{UnitTol\text{-}Rec} \in \mathsf{NP}$.*

*Proof.* Let $G = (V, E)$ have $n = |V|$ vertices and suppose $G$ admits a real representation $(c, r) \in \mathbb{R}^n \times \mathbb{R}_{>0}^n$ satisfying (1). If $n \le 1$ or $G$ is complete, then $(c', r') = (\mathbf{0}, \mathbf{1})$ is a trivial integer witness. Otherwise $G$ has at least one non-edge: first choose $\eta_1 > 0$ with $2\eta_1 < \min_{uv \notin E} (|c_u - c_v| - \max\{r_u, r_v\})$, and replace each $r_u$ by $r_u + \eta_1$; then every edge satisfies $|c_u - c_v| < \max\{r_u, r_v\}$ strictly while all non-edges remain strict. Second, choose $\eta_2 > 0$ small enough that shifting each $c_u$ by distinct multiples of $\eta_2$ preserves all strict inequalities; now all centers are pairwise distinct and all edge and non-edge inequalities are strict.

Let $\pi$ be the strict ordering $c_{\pi(1)} < c_{\pi(2)} < \dots < c_{\pi(n)}$, and for each edge $uv \in E$ with $c_u < c_v$, choose $\sigma(u, v) \in \{u, v\}$ such that $c_v - c_u < r_{\sigma(u, v)}$. Then the vector $x = (c, r) \in \mathbb{R}^{2n}$ satisfies the strict homogeneous linear system $A x < 0$ consisting of:
- $c_{\pi(i)} - c_{\pi(i+1)} < 0$ for $1 \le i \le n - 1$,
- $-r_u < 0$ for $u \in V$,
- $c_v - c_u - r_{\sigma(u, v)} < 0$ for each $uv \in E$ with $c_u < c_v$,
- $r_u - (c_v - c_u) < 0$ and $r_v - (c_v - c_u) < 0$ for each $uv \notin E$ with $c_u < c_v$.

Every row of $A$ has entries in $\{-1, 0, +1\}$ with at most $3$ nonzero entries, hence Euclidean norm at most $\sqrt{3}$. By shifting $c$ so that $c_{\pi(1)} = 0$ and scaling $x$ by a sufficiently large positive constant, the closed polyhedron
$$P := \bigl\{x \in \mathbb{R}^{2n} : A x \le -\mathbf{1},\ c_{\pi(1)} = 0\bigr\}$$
is nonempty. Moreover, $P$ is pointed because $c_{\pi(1)} = 0$, $c_{\pi(i+1)} \ge c_{\pi(i)} + 1 \ge 0$, and $r_u \ge 1 > 0$ for all $u$. Therefore $P$ has an extreme point $x^* \in \mathbb{Q}^{2n}$ obtained as the unique solution to $B x^* = b$, where $B$ is a nonsingular $2n \times 2n$ submatrix of $[A;\ e_{\pi(1)}^\top]$ and $b \in \{0, -1\}^{2n}$.

By row-wise Hadamard's inequality (every row of $B$, including $e_{\pi(1)}^\top$, has Euclidean norm at most $\sqrt{3}$), $D := |\det(B)| \in \mathbb{Z}_{>0}$ satisfies $D \le (\sqrt{3})^{2n} = 3^n$. For each coordinate $i$, let $B_i$ be obtained by replacing column $i$ of $B$ by $b \in \{0, -1\}^{2n}$, and let $B^{(j, i)}$ denote the $(2n-1) \times (2n-1)$ submatrix obtained by deleting row $j$ and column $i$ of $B$. Expanding $\det(B_i)$ by cofactors along column $i$ and applying row-wise Hadamard's inequality to each minor $B^{(j, i)}$ (every row of $B^{(j, i)}$ still has Euclidean norm at most $\sqrt{3}$) gives
$$|\det(B_i)| \;\le\; \sum_{j=1}^{2n} |b_j| \cdot |\det(B^{(j, i)})| \;\le\; 2n \cdot (\sqrt{3})^{2n-1} \;<\; 2n \cdot 3^n \;<\; 2^{4n}.$$
Setting $(c', r') := D \cdot x^* \in \mathbb{Z}_{\ge 0}^n \times \mathbb{Z}_{>0}^n$ yields an exact integer representation satisfying $A(c', r') \le -D \mathbf{1} < 0$, hence satisfying (1), with all coordinates in $\{0, 1, \dots, 2n \cdot 3^n\} \subset [0, 2^{4n}]$. This witness has $O(n^2)$ bits and is verified in polynomial time by checking (1) on all $\binom{n}{2}$ pairs. $\square$

---

## 3. Elementary Ordering & Pinning Lemmas

All soundness arguments below rest on three elementary lemmas that hold in **every** center–radius representation $(c, r)$ of **any** graph $G \in \mathsf{UnitTol}$.

**Lemma 1 (Betweenness & Propagation).** *Let $(c, r)$ be a representation of $G \in \mathsf{UnitTol}$.*
1. *(Betweenness)* *If $xy \notin E$ with $c_x < c_y$, and $v \in V$ satisfies $vx \in E$ and $vy \notin E$, then $c_v < c_y$. Symmetrically, if $vy \in E$ and $vx \notin E$, then $c_v > c_x$.*
2. *(Connected Propagation)* *If $S \subseteq V \setminus N[v]$ induces a connected subgraph of $G$, then either $c_w < c_v$ for all $w \in S$, or $c_w > c_v$ for all $w \in S$.*
3. *(Forced Catch via Blocking Non-Neighbor)* *If $c_a < c_b < c_d$ with $ab \notin E$ and $ad \in E$, then $a$ cannot catch $d$, so $d$ must catch $a$ ($r_d \ge c_d - c_a$, hence $[c_a, c_d] \subseteq B(d)$). Symmetrically, if $c_a < c_b < c_d$ with $bd \notin E$ and $ad \in E$, then $a$ must catch $d$ ($[c_a, c_d] \subseteq B(a)$).*

*Proof.*
(1) If $c_v \ge c_y$, then $c_v > c_y > c_x$ (as $vy \notin E$). Since $vx \in E$, either $r_v \ge c_v - c_x > c_v - c_y$ (so $v$ catches $y$) or $r_x \ge c_v - c_x > c_y - c_x$ (so $x$ catches $y$), contradicting $vy \notin E$ or $xy \notin E$. The symmetric statement follows by reflection.
(2) No vertex in $S$ has center equal to $c_v$ (as $S \cap N[v] = \emptyset$). If $wu \in E$ with $w, u \in S$ and $c_w < c_v < c_u$, then whichever of $w, u$ catches the other must also catch $v$, contradicting $w, u \notin N[v]$. Connectedness of $G[S]$ propagates the sign of $c_w - c_v$ across $S$.
(3) Since $ab \notin E$ and $c_a < c_b < c_d$, we have $r_a < c_b - c_a < c_d - c_a$, so $a$ cannot catch $d$; as $ad \in E$, $d$ must catch $a$. $\square$

**Lemma 2 (Zero-Circularity Order Lemma).** *Suppose $c_{Z_L} < c_{Z_{ML}} < \min\{c_u, c_v\}$ with $Z_L Z_{ML} \notin E$ and $u Z_{ML} \notin E$. Let $P \in V$ satisfy $P Z_L \in E$, $P u \in E$, and $P v \notin E$.*
1. *Always $c_P < c_v$.*
2. *If $uv \notin E$, then $c_u < c_v$.*

*(Symmetrically, if $\max\{c_u, c_v\} < c_{Z_{MR}} < c_{Z_R}$ with $Z_{MR} Z_R \notin E$, $u Z_{MR} \notin E$, $P Z_R \in E$, $P u \in E$, $P v \notin E$, and $uv \notin E$, then $c_P > c_v$ and $c_v < c_u$.)*

*Proof.*
(1) If $c_P \le c_{Z_{ML}}$, then $c_P \le c_{Z_{ML}} < c_v$. If $c_P > c_{Z_{ML}}$, then $c_{Z_L} < c_{Z_{ML}} < c_P$ with $Z_L Z_{ML} \notin E$ and $P Z_L \in E$, so by Lemma 1(3), $[c_{Z_L}, c_P] \subseteq B(P)$. Because $c_v > c_{Z_{ML}} > c_{Z_L}$ and $Pv \notin E$, we cannot have $c_v \le c_P$; hence $c_P < c_v$.
(2) Suppose $uv \notin E$ and for contradiction $c_u \ge c_v$. Then $c_u > c_v > c_P$ (strict since $uv \notin E$). Because $c_P < c_v < c_u$ and $uv \notin E$, Lemma 1(3) (with $v$ blocking $u$ from catching $P$) implies $P$ must catch $u$, so $[c_P, c_u] \subseteq B(P)$. Since $c_P < c_v < c_u$, $P$ catches $v$, contradicting $Pv \notin E$. $\square$

**Lemma 3 (Universal One-Sided Pinning Lemma).** *Suppose $c_{Z_L} < c_{Z_{ML}} < c_{a_1} < c_{a_2}$ and $c_v > c_{Z_{ML}}$, with $Z_L Z_{ML} \notin E$ and $a_1 a_2 \notin E$. Let $P \in V$ satisfy $P Z_L \in E$, $P a_2 \in E$, and $P v \notin E$. Then $c_v > c_{a_1}$.*

*(Symmetrically, if $c_{a_1} < c_{a_2} < c_{Z_{MR}} < c_{Z_R}$, $c_v < c_{Z_{MR}}$, $Z_{MR} Z_R \notin E$, $a_1 a_2 \notin E$, $P Z_R \in E$, $P a_1 \in E$, and $P v \notin E$, then $c_v < c_{a_2}$.)*

*Proof.* By Lemma 2(1) (note its proof uses only $c_{Z_L} < c_{Z_{ML}} < c_v$, $Z_L Z_{ML} \notin E$, $P Z_L \in E$, $Pv \notin E$), we have $c_P < c_v$.
- *Case 1 ($c_P > c_{a_1}$):* Then $c_v > c_P > c_{a_1}$.
- *Case 2 ($c_P \le c_{a_1}$):* Then $c_P \le c_{a_1} < c_{a_2}$ and $a_1 a_2 \notin E$, so $r_{a_2} < c_{a_2} - c_{a_1} \le c_{a_2} - c_P$; hence $a_2$ cannot catch $P$. Since $P a_2 \in E$, $P$ must catch $a_2$, giving $[c_P, c_{a_2}] \subseteq B(P)$. Since $c_P < c_v$ and $Pv \notin E$, we must have $c_v > c_{a_2} > c_{a_1}$. $\square$

---

## 4. Polynomial-Time Reduction from 3-SAT to `UnitTol-Rec`

Let $\phi = C_0 \land C_1 \land \dots \land C_{m-1}$ be an arbitrary 3-SAT instance on $n \ge 1$ Boolean variables $x_0, \dots, x_{n-1}$ and $m \ge 1$ clauses, where each clause is $C_r = (\ell_{r,1} \lor \ell_{r,2} \lor \ell_{r,3})$ with $\ell_{r,a} \in \{x_j, \neg x_j : 0 \le j < n\}$ (repeated or complementary literals within a clause are permitted).

### 4.1 Global Parameters and Five Disjoint Zones

Set the ruler length, far-pinner scale, shrinker depth, and cluster half-width as follows:
$$K := 30n + 14m + 4, \qquad S := 50K, \qquad L := \lceil \log_2(10^5 K^2) \rceil,$$
$$\delta := 2^{-(L + 18)}, \qquad \tau := \frac{\delta}{100}.$$
Notice that $K = \Theta(n + m)$, $L = O(\log(n + m))$, and $\delta^{-1}, \tau^{-1} = \mathrm{poly}(n + m)$, so every rational coordinate below has denominator dividing $100 \cdot 2^{L+20}$ (bit-length $O(\log(n + m))$).

We allocate five pairwise disjoint coordinate zones inside $[0, K]$:
- **Zone 1 (Positive variables $u_j, w_j$):** unit $s_j^+ := 2j \in [0, 2n - 2]$ for $0 \le j < n$.
- **Zone 2 (Inverter/copy wire centers):** inside $[5n, 7n]$.
- **Zone 3 (Negative variables $v_j^-$):** unit $s_j^- := 10n + 2j \in [10n, 12n - 2]$ for $0 \le j < n$.
- **Zone 4 (Clause wire centers):** inside $[15n + 5m, 21n + 7m]$.
- **Zone 5 (Clauses $C_r$):** three consecutive units $t_r, t_r + 1, t_r + 2$ where $t_r := 30n + 10m + 4r \in [30n + 10m, 30n + 14m - 4]$ for $0 \le r < m$.

For every $n, m \ge 1$, the five zones satisfy
$$[0, 2n] \;<\; [5n, 7n] \;<\; [10n, 12n] \;<\; [15n + 5m, 21n + 7m] \;<\; [30n + 10m, 30n + 14m],$$
with adjacent zone gaps at least $3n \ge 3$ (and at least $9n + 3m$ between Zones 4 and 5).

For any literal $\ell$, define its home unit $s(\ell) := s_j^+$ if $\ell = x_j$ and $s(\ell) := s_j^-$ if $\ell = \neg x_j$, and let $v(\ell) := u_j$ if $\ell = x_j$ and $v(\ell) := v_j^-$ if $\ell = \neg x_j$.

### 4.2 Exact Dyadic Constants

All variable positions, clause positions, and wire-center offsets are exact dyadic rationals with denominator dividing $128 = 2^7$:
- Literal offsets inside unit $s(\ell)$:
  $$U_T := \frac{3}{64}, \quad U_F := \frac{31}{64}, \qquad W_T := \frac{33}{64}, \quad W_F := \frac{61}{64}.$$
- Inverter/copy wire-center offsets (relative to $\frac{s_j^+ + s_j^-}{2} = 5n + 2j$):
  $$M_1 := \frac{33}{128}, \qquad M_2 := \frac{35}{128}, \qquad M_3 := \frac{63}{128}.$$
- Clause wire-center offsets (relative to $\frac{s(\ell) + t_r}{2}$) and wire slack $\varepsilon_w := \frac{1}{128}$:
  $$MC_1 := \frac{40}{128}, \qquad MC_2 := \frac{190}{128} = 1 + \frac{31}{64}, \qquad MC_3 := \frac{99}{128}.$$

### 4.3 Vertex Set and Assignment-Free Construction of $G_\phi$

We define the vertex set $V(G_\phi)$ together with a canonical reference ball $(c_v^{\mathrm{ref}}, r_v^{\mathrm{ref}}) \in \mathbb{Q} \times \mathbb{Q}_{>0}$ for each vertex $v \in V(G_\phi)$, completely independent of any truth assignment:

1. **Backbone $P_{11}$ and Enclosing Box $B_{\mathrm{box}}$ (9 vertices, plus $A_0^-, A_K^-$ below):**
   - Far anchors: $Z_L = (-3S, \tau)$, $Z_{ML} = (-S, \tau)$, $Z_{MR} = (S, \tau)$, $Z_R = (3S, \tau)$.
   - Backbone connectors: $C_L = (-2S, S)$, $C_{ML} = (\frac{-S-\delta}{2}, \frac{S-\delta}{2})$, $C_{MR} = (\frac{S+K-\delta}{2}, \frac{S-K+\delta}{2})$, $C_R = (2S, S)$.
   - Enclosing box: $B_{\mathrm{box}} = (\frac{K}{2}, \frac{K}{2} + 2)$.

2. **Cluster & Exponential Shrinker Module `Cluster(tag, p)` (for any rational anchor coordinate $p \in [0, K]$):**
   - **4-point anchor cluster** (radius $\tau$ each):
     $$p^- = p - \delta, \qquad p^{--} = p - \frac{3}{4}\delta, \qquad p^{++} = p + \frac{3}{4}\delta, \qquad p^+ = p + \delta.$$
   - **Left pinners** (when requested, centered at $-2S$):
     $PL(p^\star) = (-2S,\ 2S + p^\star)$ for each $\star \in \{-, --, ++, +\}$.
   - **Right pinners** (when requested, centered at $+2S$):
     $PR(p^{++}) = (2S,\ 2S - p^{++})$ and $PR(p^-) = (2S,\ 2S - p^-)$.
   - **Exponential shrinker of depth $L$** (when requested): define offsets recursively by $a_0 := 3\delta$, and for $0 \le k < L$,
     $$b_k := 2a_k + \frac{5}{4}\delta, \qquad a_{k+1} := b_k + \frac{1}{4}\delta = 2a_k + \frac{3}{2}\delta.$$
     Add vertices:
     - $x_k = (p + a_k,\ a_k + \delta)$ and left pinner $q_k = (-2S,\ 2S + p + a_k)$ for $0 \le k \le L$;
     - $y_k = (p + b_k,\ \tau)$ and left pinner $p_k = (-2S,\ 2S + p + b_k)$ for $0 \le k < L$.

     Note that $a_k + \frac{3}{2}\delta = \frac{9}{2}\cdot 2^k \delta$, so $a_L < 5 \cdot 2^L \delta = 5 \cdot 2^{-18}$ and the rightmost edge of $B(x_L)$ is at $p + 2a_L + \delta < p + 2^{-14} \ll p + 2^{-7}$.

3. **Main Rigid 1D Ruler $A_0, A_1, \dots, A_K$:**
   - For each $0 \le i \le K$, instantiate `Cluster(A_i, i)` with shrinker and left pinners for $i < K$, and right pinners for $i > 0$.
   - For each $1 \le i < K$, add the **midpoint equal-spacing pair**:
     $$M_{A_i}^+ = \Bigl(i - \frac{\delta}{2},\ 1 - \frac{3}{2}\delta\Bigr), \qquad M_{A_i}^- = \Bigl(i + \frac{\delta}{2},\ 1 - \frac{3}{2}\delta\Bigr).$$

4. **Dyadic Bisection Tree for Wire Centers:**
   Let $\mathcal{W}_{\mathrm{pts}}$ be the set of all exact dyadic wire-center coordinates:
   - for each $0 \le j < n$: $\frac{s_j^+ + s_j^-}{2} + M_1$, $\frac{s_j^+ + s_j^-}{2} + M_2$, $\frac{s_j^+ + s_j^-}{2} + M_3$ (all in Zone 2);
   - for each $0 \le r < m$: $\frac{s(\ell_{r,1}) + t_r}{2} + MC_1$, $\frac{s(\ell_{r,2}) + t_r}{2} + MC_2$, $\frac{s(\overline{\ell_{r,3}}) + t_r}{2} + MC_3$ (all in Zone 4).

   Every $p \in \mathcal{W}_{\mathrm{pts}}$ is a dyadic rational $p = a / 2^d$ with $1 \le d \le 7$ and $a$ odd. Recursively close $\mathcal{W}_{\mathrm{pts}}$ under taking dyadic parents $(a-1)/2^d$ and $(a+1)/2^d$ until reaching integer ruler points $A_k$. For each non-integer dyadic node $p = a/2^d$ in this closure:
   - Instantiate `Cluster(D_{a,2^d}, p)` with shrinker, left pinners, and right pinners.
   - Add the **bisection midpoint pair** (with half-span $h := 2^{-d}$):
     $$M_{D_{a,2^d}}^+ = \Bigl(p - \frac{\delta}{2},\ h - \frac{3}{2}\delta\Bigr), \qquad M_{D_{a,2^d}}^- = \Bigl(p + \frac{\delta}{2},\ h - \frac{3}{2}\delta\Bigr).$$
   Since every shrinker has total ball overhang $< 2^{-14}$ while distinct dyadic nodes are separated by at least $2^{-7}$, no shrinker touches any other cluster.

5. **Variables, Clauses, and Wires (with Canonical Reference Balls):**
   - For each variable $0 \le j < n$:
     - $u_j^{\mathrm{ref}} = (s_j^+ + U_T,\ \tau)$, $w_j^{\mathrm{ref}} = (s_j^+ + W_T,\ \frac{61}{128})$, $(v_j^-)^{\mathrm{ref}} = (s_j^- + U_F,\ \tau)$;
     - $W_{\mathrm{inv1}, j}^{\mathrm{ref}} = (c_{1,j},\ c_{1,j} - (s_j^+ + U_T))$ where $c_{1,j} = \frac{s_j^+ + s_j^-}{2} + M_1$;
     - $W_{\mathrm{inv2}, j}^{\mathrm{ref}} = (c_{2,j},\ (s_j^- + U_F) - c_{2,j})$ where $c_{2,j} = \frac{s_j^+ + s_j^-}{2} + M_2$;
     - $W_{\mathrm{copy}, j}^{\mathrm{ref}} = (c_{3,j},\ c_{3,j} - (s_j^+ + W_T))$ where $c_{3,j} = \frac{s_j^+ + s_j^-}{2} + M_3$.
   - For each clause $0 \le r < m$ with $C_r = (\ell_{r,1} \lor \ell_{r,2} \lor \ell_{r,3})$:
     - $q_{r,1}^{\mathrm{ref}} = (t_r + 2MC_1 - U_T - \varepsilon_w,\ \tau) = (t_r + \frac{73}{128},\ \tau)$;
     - $q_{r,2}^{\mathrm{ref}} = (t_r + 2MC_3 - U_F + \varepsilon_w,\ 1) = (t_r + 1 + \frac{9}{128},\ 1)$;
     - $b_{r,2}^{\mathrm{ref}} = (t_r + 2MC_2 - U_T - \varepsilon_w,\ \tau) = (t_r + 2 + \frac{117}{128},\ \tau)$;
     - $W_{r,1}^{\mathrm{ref}} = (cw_{r,1},\ q_{r,1}^{\mathrm{ref}} - cw_{r,1})$ where $cw_{r,1} = \frac{s(\ell_{r,1}) + t_r}{2} + MC_1$;
     - $W_{r,2}^{\mathrm{ref}} = (cw_{r,2},\ b_{r,2}^{\mathrm{ref}} - cw_{r,2})$ where $cw_{r,2} = \frac{s(\ell_{r,2}) + t_r}{2} + MC_2$;
     - $W_{r,3}^{\mathrm{ref}} = (cw_{r,3},\ cw_{r,3} - (s(\overline{\ell_{r,3}}) + U_F))$ where $cw_{r,3} = \frac{s(\overline{\ell_{r,3}}) + t_r}{2} + MC_3$.

6. **Edge Set $E(G_\phi)$ (Assignment-Free):**
   Start with the threshold graph of the canonical reference balls: include $ab$ whenever $|c_a^{\mathrm{ref}} - c_b^{\mathrm{ref}}| \le \max\{r_a^{\mathrm{ref}}, r_b^{\mathrm{ref}}\}$. Then, for each clause $0 \le r < m$, enforce the six literal–wire–clause endpoint statuses explicitly:
   $$W_{r,1} v(\ell_{r,1}) \notin E,\quad W_{r,1} q_{r,1} \in E,\qquad W_{r,2} v(\ell_{r,2}) \notin E,\quad W_{r,2} b_{r,2} \in E,\qquad W_{r,3} v(\overline{\ell_{r,3}}) \in E,\quad W_{r,3} q_{r,2} \notin E.$$
   *(No other pair is modified.)*

**Size and Running Time.** There are $K + 1 = O(n + m)$ main ruler clusters and at most $7(3n + 3m) = O(n + m)$ dyadic bisection clusters. Each cluster adds $4L + 13 = O(\log(n + m))$ vertices, and the variables, clauses, and wires add $6n + 6m$ vertices. Thus $|V(G_\phi)| = O((n + m) \log(n + m))$, every reference coordinate is an exact rational of bit-length $O(\log(n + m))$, and $G_\phi$ is constructed in time polynomial in $n + m$.

---

## 5. Completeness: $\phi$ Satisfiable $\implies G_\phi \in \mathsf{UnitTol}$

**Proposition 3 (Completeness).** *If $\phi$ has a satisfying truth assignment $\alpha : \{x_0, \dots, x_{n-1}\} \to \{\mathrm{T}, \mathrm{F}\}$, then $G_\phi \in \mathsf{UnitTol}$.*

*Proof.* Keep the exact coordinates $(c_v^{\mathrm{ref}}, r_v^{\mathrm{ref}})$ for all static vertices (backbone, $B_{\mathrm{box}}$, main ruler, dyadic bisection trees). For each variable $0 \le j < n$, set:
- If $\alpha(x_j) = \mathrm{T}$: $u_j = (s_j^+ + U_T, \tau)$, $w_j = (s_j^+ + W_T, \frac{61}{128})$, $v_j^- = (s_j^- + U_F, \tau)$.
- If $\alpha(x_j) = \mathrm{F}$: $u_j = (s_j^+ + U_F, \frac{61}{128})$, $w_j = (s_j^+ + W_F, \tau)$, $v_j^- = (s_j^- + U_T, \tau)$.
- Inverter/copy wires: keep the exact centers $c_{1,j}, c_{2,j}, c_{3,j}$ and set $r_{W_{\mathrm{inv1},j}} := c_{1,j} - c_{u_j}$, $r_{W_{\mathrm{inv2},j}} := c_{v_j^-} - c_{2,j}$, $r_{W_{\mathrm{copy},j}} := c_{3,j} - c_{w_j}$.

For each literal $\ell$, let $x(\ell) := c_{v(\ell)} - s(\ell) \in \{U_T, U_F\}$ (note $x(\ell) = U_T$ iff $\alpha(\ell) = \mathrm{T}$). For each clause $0 \le r < m$:
- Set $q_{r,1} = (t_r + 2MC_1 - x(\ell_{r,1}) - \varepsilon_w,\ \tau)$, $b_{r,2} = (t_r + 2MC_2 - x(\ell_{r,2}) - \varepsilon_w,\ \tau)$, and $q_{r,2} = (t_r + 2MC_3 - x(\overline{\ell_{r,3}}) + \varepsilon_w,\ r_{q_{r,2}})$, where $r_{q_{r,2}}$ is chosen as the midpoint of
  $$I_r := \Bigl[\max\bigl(c_{q_{r,2}} - c_{q_{r,1}},\ t_r + 2 + \tfrac{1}{64} - c_{q_{r,2}}\bigr),\ \min\bigl(c_{q_{r,2}} - (t_r + \tfrac{1}{64}),\ c_{b_{r,2}} - c_{q_{r,2}}\bigr)\Bigr).$$
- Set the clause wire radii (at their exact centers $cw_{r,1}, cw_{r,2}, cw_{r,3}$):
  $r_{W_{r,1}} := c_{q_{r,1}} - cw_{r,1}$, $r_{W_{r,2}} := c_{b_{r,2}} - cw_{r,2}$, $r_{W_{r,3}} := cw_{r,3} - c_{v(\overline{\ell_{r,3}})}$.

We verify that this realization $(c^\alpha, r^\alpha)$ generates **precisely** $E(G_\phi)$:

1. **Variable discretizer & inverter/copy checks:**
   In both $\alpha(x_j) = \mathrm{T}$ and $\alpha(x_j) = \mathrm{F}$, we have $c_{w_j} - c_{u_j} = \frac{30}{64} < \frac{61}{128}$, so $u_j w_j \in E$, while the larger ball of $\{u_j, w_j\}$ is $[s_j^+ + \frac{5}{128}, s_j^+ + \frac{127}{128}]$ (when $\mathrm{T}$) or $[s_j^+ + \frac{1}{128}, s_j^+ + \frac{123}{128}]$ (when $\mathrm{F}$). Both lie strictly inside $(s_j^+ + 2^{-14}, s_j^+ + 1 - \delta)$, so $u_j, w_j$ always miss $A_{s_j^+}^+$, all shrinker vertices of unit $s_j^+$, and $A_{s_j^+ + 1}^-$, and are always covered by $M_{A_{s_j^+}}^\pm, M_{A_{s_j^+ + 1}}^\pm, B_{\mathrm{box}}$, and the same far pinners.
   Moreover, $(c_{u_j} - s_j^+) + (c_{v_j^-} - s_j^-) = \frac{34}{64}$ and $(c_{w_j} - s_j^+) + (c_{v_j^-} - s_j^-) = 1$ in both truth states:
   - $W_{\mathrm{inv1},j}$ catches $u_j$ and misses $v_j^-$ because $c_{v_j^-} - c_{1,j} = (c_{1,j} - c_{u_j}) + \frac{1}{64} > r_{W_{\mathrm{inv1},j}}$;
   - $W_{\mathrm{inv2},j}$ catches $v_j^-$ and misses $u_j$ because $c_{2,j} - c_{u_j} = (c_{v_j^-} - c_{2,j}) + \frac{1}{64} > r_{W_{\mathrm{inv2},j}}$;
   - $W_{\mathrm{copy},j}$ catches $w_j$ and misses $v_j^-$ because $c_{v_j^-} - c_{3,j} = (c_{3,j} - c_{w_j}) + \frac{1}{64} > r_{W_{\mathrm{copy},j}}$.

2. **Clause interval $I_r$ non-emptiness for all 7 satisfying assignments:**
   Write $\tilde{q}_1 := c_{q_{r,1}} - t_r \in \{\frac{17}{128}\ (\mathrm{F}),\ \frac{73}{128}\ (\mathrm{T})\}$, $\tilde{q}_2 := c_{q_{r,2}} - t_r \in \{1 + \frac{9}{128}\ (\mathrm{T}),\ 1 + \frac{65}{128}\ (\mathrm{F})\}$, $\tilde{b}_2 := c_{b_{r,2}} - t_r \in \{2 + \frac{61}{128}\ (\mathrm{F}),\ 2 + \frac{117}{128}\ (\mathrm{T})\}$. Evaluating the endpoints of $I_r$ directly across all 7 satisfying triples $(\alpha(\ell_{r,1}), \alpha(\ell_{r,2}), \alpha(\ell_{r,3}))$:
   - $(\mathrm{T}, \mathrm{F}, \mathrm{F})$: $I_r = [\frac{120}{128}, \frac{124}{128})$ (width $\frac{1}{32}$);
   - $(\mathrm{F}, \mathrm{T}, \mathrm{F})$: $I_r = [\frac{176}{128}, \frac{180}{128})$ (width $\frac{1}{32}$);
   - $(\mathrm{F}, \mathrm{F}, \mathrm{T})$: $I_r = [\frac{121}{128}, \frac{135}{128})$ (width $\frac{7}{64}$);
   - $(\mathrm{T}, \mathrm{T}, \mathrm{F})$: $I_r = [\frac{120}{128}, \frac{180}{128})$; and $(\mathrm{T}, \mathrm{F}, \mathrm{T}), (\mathrm{F}, \mathrm{T}, \mathrm{T}), (\mathrm{T}, \mathrm{T}, \mathrm{T})$: $I_r = [\frac{121}{128}, \frac{135}{128})$.

   Hence $I_r$ is nonempty whenever $\alpha$ satisfies $C_r$, and for $r_{q_{r,2}} \in I_r$: $q_{r,2}$ always catches $q_{r,1}$, $A_{t_r+1}^\pm$, $A_{t_r+2}^\pm$, and all shrinkers of units $t_r + 1, t_r + 2$, and always misses $A_{t_r}^+$, all shrinkers of unit $t_r$, $b_{r,2}$, and $A_{t_r+3}^-$.

3. **Clause wire endpoint checks:**
   By definition of $q_{r,1}, b_{r,2}, q_{r,2}$, we have $cw_{r,1} - c_{v(\ell_{r,1})} = r_{W_{r,1}} + \varepsilon_w > r_{W_{r,1}}$ (so $W_{r,1}$ catches $q_{r,1}$ and misses $v(\ell_{r,1})$), $cw_{r,2} - c_{v(\ell_{r,2})} = r_{W_{r,2}} + \varepsilon_w > r_{W_{r,2}}$ (so $W_{r,2}$ catches $b_{r,2}$ and misses $v(\ell_{r,2})$), and $c_{q_{r,2}} - cw_{r,3} = r_{W_{r,3}} + \varepsilon_w > r_{W_{r,3}}$ (so $W_{r,3}$ catches $v(\overline{\ell_{r,3}})$ and misses $q_{r,2}$).

4. **Sweep-zone invariance (identical adjacency to all other vertices):**
   - For every wire $W$, its center is fixed inside Zone 2 or Zone 4, and its radius satisfies $r_W \le K \ll S$, so its adjacencies to all far pinners ($PL, PR$ at $\pm 2S$) and backbone vertices are constant.
   - Every Zone-2 wire has center in $[5n, 7n]$ and radius $\ge 5n - 1$, covering $[2n, 10n] \supset [5n, 7n]$, so all Zone-2 wires form a clique and cover every dyadic node in Zone 2.
   - Every Zone-4 wire has center in $[15n + 5m, 21n + 7m]$ and left endpoint in $[0, 12n]$; hence every Zone-4 wire covers $[12n, 30n + 10m] \supset [15n + 5m, 21n + 7m]$, so all Zone-4 wires form a clique and cover every dyadic node in Zone 4. Between a Zone-2 wire $W_a$ (ball $\subseteq [0, 12n]$) and a Zone-4 wire $W_b$ (center $\ge 15n + 5m$), $W_b$ always catches $W_a$ if $W_b$'s left endpoint is in Zone 1 ($\le 2n < 5n$), and $W_a, W_b$ are always non-adjacent if $W_b$'s left endpoint is in Zone 3 ($\ge 10n > 7n$).
   - Every wire's left endpoint moves exclusively within $[s(\ell) + \frac{3}{64}, s(\ell) + \frac{32}{64}]$ (or $[s_j^+ + \frac{33}{64}, s_j^+ + \frac{61}{64}]$ for $W_{\mathrm{copy},j}$), which contains **only** its target vertex $v(\ell)$ (or $w_j$): because $U_F = \frac{31}{64} < \frac{33}{64} = W_T$, every wire targeting $u_j$ always covers $w_j$, and $W_{\mathrm{copy},j}$ always misses $u_j$; all shrinkers end before $+2^{-14} < \frac{3}{64}$.
   - Similarly, every clause wire's right endpoint moves exclusively within $[t_r + \frac{17}{128}, t_r + \frac{73}{128}]$ (for $W_{r,1}$, containing only $q_{r,1}$), $[t_r + 1 + \frac{8}{128}, t_r + 1 + \frac{64}{128}]$ (for $W_{r,3}$, shifted left by $\varepsilon_w = \frac{1}{128}$ relative to $q_{r,2}$, always missing $q_{r,2}$ and containing no other vertex), or $[t_r + 2 + \frac{61}{128}, t_r + 2 + \frac{117}{128}]$ (for $W_{r,2}$, containing only $b_{r,2}$).

Thus every pair of vertices has identical adjacency in $(c^\alpha, r^\alpha)$ and in $G_\phi$, proving $G_\phi \in \mathsf{UnitTol}$. $\square$

---

## 6. Soundness: $G_\phi \in \mathsf{UnitTol} \implies \phi$ Satisfiable

Let $(c, r)$ be **any** center–radius representation of $G_\phi$. We derive a satisfying assignment $\alpha$ of $\phi$ in five steps.

### Step 1: Backbone Order & Global Enclosing

Inspecting the reference balls verifies that the $11$ vertices
$$Z_L - C_L - Z_{ML} - C_{ML} - A_0^- - B_{\mathrm{box}} - A_K^- - C_{MR} - Z_{MR} - C_R - Z_R$$
form an induced path $P_{11}$ in $G_\phi$. Reflect $c \mapsto -c$ if necessary so that $c_{Z_L} < c_{Z_R}$. By Lemma 1(2) applied sequentially along the induced $P_{11}$:
- $S_1 := \{Z_{ML}, C_{ML}, A_0^-, B_{\mathrm{box}}, A_K^-, C_{MR}, Z_{MR}, C_R, Z_R\}$ is connected, disjoint from $N[Z_L]$, and contains $Z_R > Z_L$, so $c_{Z_L} < c_w$ for all $w \in S_1$.
- Symmetrically, $\{Z_L, \dots, Z_{MR}\}$ is connected, disjoint from $N[Z_R]$, and contains $Z_L < Z_R$, so $c_w < c_{Z_R}$ for all $w$ in this set.
- $\{A_0^-, B_{\mathrm{box}}, A_K^-, C_{MR}, Z_{MR}, C_R, Z_R\}$ is connected, disjoint from $N[Z_{ML}]$, and contains $Z_R > Z_{ML}$, so $c_{Z_{ML}} < c_w$ for all $w$ in this set (in particular $c_{Z_{ML}} < c_{A_0^-}, c_{B_{\mathrm{box}}}, c_{A_K^-}, c_{Z_{MR}}$).
- Symmetrically, $\{Z_L, C_L, Z_{ML}, C_{ML}, A_0^-, B_{\mathrm{box}}, A_K^-\}$ lies strictly to the left of $Z_{MR}$.
- $\{A_K^-, C_{MR}, Z_{MR}, C_R, Z_R\}$ is connected, disjoint from $N[A_0^-]$, and contains $Z_R > A_0^-$, so $c_{A_0^-} < c_{A_K^-}$.

Hence $c_{Z_L} < c_{Z_{ML}} < c_{A_0^-} < c_{A_K^-} < c_{Z_{MR}} < c_{Z_R}$ and $c_{Z_{ML}} < c_{B_{\mathrm{box}}} < c_{Z_{MR}}$. Now every interior vertex $v \in V(G_\phi)$ (all cluster points, shrinker vertices $x, y$, midpoint spacers $M^\pm$, variables $u_j, w_j, v_j^-$, clause vertices $q_{r,1}, q_{r,2}, b_{r,2}$, and all wires $W$) is adjacent to $B_{\mathrm{box}}$ and non-adjacent to $Z_{ML}$ and $Z_{MR}$. By Lemma 1(1) applied to $(Z_{ML}, B_{\mathrm{box}})$ and $(B_{\mathrm{box}}, Z_{MR})$,
$$c_{Z_{ML}} \;<\; c_v \;<\; c_{Z_{MR}} \qquad \text{for every interior vertex } v. \tag{2}$$

By affine invariance, normalize $c$ (preserving orientation $c_{Z_L} < c_{Z_R}$) so that
$$c_{A_0^-} = 0, \qquad c_{A_1^-} = 1.$$
(Strict inequality $c_{A_0^-} < c_{A_1^-}$ follows immediately from Lemma 2(2) using $PL(A_0^-)$ catching $Z_L, A_0^-$ and missing $A_1^-$, since $A_0^- A_1^- \notin E$.)

### Step 2: Exponential Shrinker Bound

**Lemma 4 (Shrinker Rigidity).** *Let $C$ be any cluster (main ruler $A_i$ for $i < K$, or any dyadic bisection node $D_{a,2^d}$) with 4-point cluster $C^-, C^{--}, C^{++}, C^+$, shrinker vertices $x_0, y_0, \dots, x_L$, and immediate right target cluster $R$ (so $R = A_{i+1}$ for $A_i$, or $R = D_{a+1, 2^d}$ for $D_{a, 2^d}$). Then:*
1. $c_{C^-} < c_{C^{--}} < c_{C^{++}} < c_{C^+} < c_{x_0} < c_{y_0} < c_{x_1} < \dots < c_{x_L} < c_{R^-}$;
2. *the cluster width $\delta(C) := c_{C^+} - c_{C^-}$ satisfies*
   $$\delta(C) \;<\; 2^{-L} \cdot (c_{R^-} - c_{C^-}). \tag{3}$$

*Proof.*
- Because $C^-, C^{--}, C^{++}, C^+, y_0, \dots, y_{L-1}, R^-$ are pairwise non-adjacent and ordered monotonically by their left pinners $PL(C^-), PL(C^{--}), PL(C^{++}), PL(C^+), p_0, \dots, p_{L-1}$, repeated application of Lemma 2(2) gives $c_{C^-} < c_{C^{--}} < c_{C^{++}} < c_{C^+}$ and $c_{C^+} < c_{y_0} < \dots < c_{y_{L-1}} < c_{R^-}$.
- For $x_0$: $PL(C^{++})$ catches $Z_L$ and $C^{++}$ and misses $x_0$, while $c_{C^-} < c_{C^{--}} < c_{C^{++}}$ with $C^{--} C^{++} \notin E$, so Lemma 3 applied to $(C^{--}, C^{++})$ gives $c_{x_0} > c_{C^{--}} > c_{C^-}$. Since $x_0 C^- \in E$ and $C^- C^{--} \notin E$, Lemma 1(3) forces $[c_{C^-}, c_{x_0}] \subseteq B(x_0)$. Now $PL(C^+)$ catches $Z_L$ and misses $x_0$, so Lemma 2(1) gives $c_{PL(C^+)} < c_{x_0}$; since $PL(C^+) x_0 \notin E$ and $[c_{C^-}, c_{x_0}] \subseteq B(x_0)$, we must have $c_{PL(C^+)} < c_{C^-}$. Then $c_{PL(C^+)} < c_{C^-} < c_{C^+}$ with $C^- C^+ \notin E$ and $PL(C^+) C^+ \in E$, so Lemma 1(3) forces $[c_{PL(C^+)}, c_{C^+}] \subseteq B(PL(C^+))$; as $PL(C^+) x_0 \notin E$ and $c_{PL(C^+)} < c_{x_0}$, we obtain **$c_{C^+} < c_{x_0}$**.
- For each $0 \le k < L$: $x_k y_k \notin E$ and $q_k$ catches $Z_L, x_k$ and misses $y_k$, so Lemma 2(2) gives $c_{x_k} < c_{y_k}$. Similarly, $q_L$ catches $Z_L, x_L$ and misses $R^-$ with $x_L R^- \notin E$, so $c_{x_L} < c_{R^-}$.
- For $c_{y_k} < c_{x_{k+1}}$ ($0 \le k < L$): by Lemma 3 applied to $(C^-, C^{--})$ and $PL(C^{--})$ (missing $x_{k+1}$) we have $c_{x_{k+1}} > c_{C^-}$, and applied to $(C^{--}, C^{++})$ we have $c_{x_{k+1}} > c_{C^{--}}$, so Lemma 1(3) gives $[c_{C^-}, c_{x_{k+1}}] \subseteq B(x_{k+1})$. Since $p_k$ catches $Z_L$ and misses $x_{k+1}$, Lemma 2(1) gives $c_{p_k} < c_{x_{k+1}}$, and $p_k x_{k+1} \notin E$ forces $c_{p_k} < c_{C^-}$. Now $c_{p_k} < c_{C^-} < c_{y_k}$ with $C^- y_k \notin E$ and $p_k y_k \in E$, so Lemma 1(3) forces $[c_{p_k}, c_{y_k}] \subseteq B(p_k)$; as $p_k x_{k+1} \notin E$ and $c_{p_k} < c_{x_{k+1}}$, we conclude **$c_{y_k} < c_{x_{k+1}}$**.
- Finally, for every $0 \le k < L$, since $c_{C^-} < c_{C^+} < c_{x_k}$, $C^- C^+ \notin E$, and $x_k C^- \in E$, Lemma 1(3) gives $r_{x_k} \ge c_{x_k} - c_{C^-}$. Because $x_k y_k \notin E$ and $c_{x_k} < c_{y_k}$, we get
  $$c_{x_{k+1}} - c_{C^-} \;>\; c_{y_k} - c_{C^-} \;=\; (c_{y_k} - c_{x_k}) + (c_{x_k} - c_{C^-}) \;>\; r_{x_k} + (c_{x_k} - c_{C^-}) \;\ge\; 2(c_{x_k} - c_{C^-}).$$
  Induction over $k = 0, \dots, L-1$ yields $c_{R^-} - c_{C^-} > c_{x_L} - c_{C^-} > 2^L (c_{x_0} - c_{C^-}) > 2^L (c_{C^+} - c_{C^-})$, proving (3). $\square$

### Step 3: Main Rigid 1D Ruler & Dyadic Bisection Error Bounds

Let $\eta := 2^{-L} \le 10^{-5} K^{-2}$. For $1 \le i \le K$, define the ruler step $d_i := c_{A_i^-} - c_{A_{i-1}^-} > 0$ (with $d_1 = 1$), and for $0 \le i < K$, let $\delta_i := \delta(A_i) = c_{A_i^+} - c_{A_i^-} < \eta d_{i+1}$ by Lemma 4.

For every $1 \le i < K$:
- Applying Lemma 3 to $(A_i^-, A_i^{--})$ with $PL(A_i^{--})$ (missing $M_{A_i}^\pm$) and its right symmetric version to $(A_i^{++}, A_i^+)$ with $PR(A_i^{++})$ (missing $M_{A_i}^\pm$) yields
  $$c_{A_i^-} \;<\; c_{M_{A_i}^+},\ c_{M_{A_i}^-} \;<\; c_{A_i^+}.$$
- Since $c_{A_{i-1}^+} < c_{A_i^-} < c_{M_{A_i}^+}$ with $A_{i-1}^+ A_i^- \notin E$ and $M_{A_i}^+ A_{i-1}^+ \in E$, Lemma 1(3) forces $r_{M_{A_i}^+} \ge c_{M_{A_i}^+} - c_{A_{i-1}^+}$. As $M_{A_i}^+ A_{i+1}^- \notin E$ and $c_{M_{A_i}^+} < c_{A_{i+1}^-}$,
  $$d_{i+1} \;>\; c_{A_{i+1}^-} - c_{M_{A_i}^+} \;>\; r_{M_{A_i}^+} \;\ge\; c_{M_{A_i}^+} - c_{A_{i-1}^+} \;>\; c_{A_i^-} - c_{A_{i-1}^+} \;=\; d_i - \delta_{i-1}.$$
  Since $\delta_{i-1} < \eta d_i$, we get $d_{i+1} > (1 - \eta) d_i$.
- Symmetrically, $c_{M_{A_i}^-} < c_{A_i^+} < c_{A_{i+1}^-}$ with $A_i^+ A_{i+1}^- \notin E$ and $M_{A_i}^- A_{i+1}^- \in E$ forces $r_{M_{A_i}^-} \ge c_{A_{i+1}^-} - c_{M_{A_i}^-}$, while $M_{A_i}^- A_{i-1}^+ \notin E$ gives
  $$d_i + \delta_i \;>\; c_{M_{A_i}^-} - c_{A_{i-1}^+} \;>\; r_{M_{A_i}^-} \;\ge\; c_{A_{i+1}^-} - c_{M_{A_i}^-} \;>\; c_{A_{i+1}^-} - c_{A_i^+} \;=\; d_{i+1} - \delta_i,$$
  hence $d_{i+1} < d_i + 2\delta_i < d_i + 2\eta d_{i+1}$, so $d_{i+1} < (1 - 2\eta)^{-1} d_i$.

By induction from $d_1 = 1$, for all $1 \le i \le K$ (strict for $i \ge 2$),
$$(1 - \eta)^{i-1} \;\le\; d_i \;\le\; (1 - 2\eta)^{-(i-1)}.$$
Using $2K\eta \le 2 \cdot 10^{-5} K^{-1} < 10^{-3}$ and Bernoulli's inequality $(1 - x)^r \ge 1 - rx$ (so $(1 - \eta)^K \ge 1 - K\eta$ and $(1 - 2\eta)^{-K} \le (1 - 2K\eta)^{-1} \le 1 + 4K\eta$), we obtain $|d_i - 1| < 4K\eta$ for all $1 \le i \le K$. Summing $c_{A_k^-} = \sum_{i=1}^k d_i$ gives $|c_{A_k^-} - k| < 4K^2 \eta \le 4 \times 10^{-5}$ for every $0 \le k \le K$, and for every $0 \le k < K$,
$$\delta_k \;<\; \eta d_{k+1} \;<\; 2\eta \;<\; 10^{-5}, \qquad |c_{A_k^+} - k| \;<\; 5 \times 10^{-5}.$$

Now consider any dyadic bisection cluster $C = D_{a, 2^d}$ ($1 \le d \le 7$, target coordinate $p_C = a/2^d$) with left parent $X$ (target $p_X$) and right parent $Y$ (target $p_Y$), so $p_C = \frac{p_X + p_Y}{2}$. Let $\mathrm{err}(Q) := \max\{|c_{Q^-} - p_Q|, |c_{Q^+} - p_Q|\}$. Exactly as above, $M_C^+, M_C^-$ are pinned in $(c_{C^-}, c_{C^+})$ by $PL(C^{--}), PR(C^{++})$; $M_C^+$ catches $X^+$ and misses $Y^-$, giving $2 c_{C^-} < 2 c_{M_C^+} < c_{X^+} + c_{Y^-}$; and $M_C^-$ catches $Y^-$ and misses $X^+$, giving $2 c_{C^+} > 2 c_{M_C^-} > c_{X^+} + c_{Y^-}$. Therefore
$$\frac{c_{X^+} + c_{Y^-}}{2} - \delta(C) \;<\; c_{C^-} \;<\; c_{C^+} \;<\; \frac{c_{X^+} + c_{Y^-}}{2} + \delta(C).$$
By Lemma 4, $\delta(C) < \eta (c_{Y^-} - c_{C^-}) < 2\eta$ (since $c_{Y^-} - c_{C^-} < c_{A_{k+1}^-} - c_{A_k^-} = d_{k+1} < 2$). By the triangle inequality,
$$\mathrm{err}(C) \;<\; \frac{\mathrm{err}(X) + \mathrm{err}(Y)}{2} + 2\eta \;\le\; \max\{\mathrm{err}(X), \mathrm{err}(Y)\} + 2\eta.$$
Induction over depth $d \le 7$ starting from $\mathrm{err}(A_k) < 5 \times 10^{-5}$ yields, for every ruler cluster and every dyadic cluster $C$ in $G_\phi$,
$$\mathrm{err}(C) \;<\; 5 \times 10^{-5} + 14\eta \;<\; \varepsilon := 10^{-4}. \tag{4}$$

### Step 4: Pinning of Moving Vertices and Wire Inequalities

1. **Wire centers:** Every wire $W$ (with target dyadic center $c_W^*$) is missed by $PL(C^{--})$ and $PR(C^{++})$ of its dyadic cluster $C$, so Lemma 3 pins $c_{C^-} < c_W < c_{C^+}$. By (4),
   $$|c_W - c_W^*| \;<\; \varepsilon \qquad \text{for every wire } W. \tag{5}$$
2. **Variable & clause ranges:**
   - Every $v \in \{u_j, w_j, v_j^-, q_{r,1}, b_{r,2}\}$ in unit $k$ is non-adjacent to $A_k^+, PL(A_k^+), A_{k+1}^-, PR(A_{k+1}^-)$, so Lemma 2(2) (left and right) forces $c_{A_k^+} < c_v < c_{A_{k+1}^-}$.
   - For $q_{r,2}$ in unit $t_r + 1$: $PL(A_{t_r+1}^+)$ catches $Z_L, A_{t_r+1}^+$ and misses $q_{r,2}$ (with $A_{t_r+1}^- < A_{t_r+1}^+$, $A_{t_r+1}^- A_{t_r+1}^+ \notin E$), and $PR(A_{t_r+2}^-)$ catches $Z_R, A_{t_r+2}^-$ and misses $q_{r,2}$ (with $A_{t_r+2}^- < A_{t_r+2}^+$, $A_{t_r+2}^- A_{t_r+2}^+ \notin E$). Hence Lemma 3 (left and right) forces $c_{A_{t_r+1}^-} < c_{q_{r,2}} < c_{A_{t_r+2}^+}$.
3. **Wire metric inequalities:** Let $W$ be any wire with left endpoint $a$ (in unit $s_a$) and right endpoint $b$ (in unit $s_b > s_a$). Note $c_W$ lies strictly between $A_{s_a+1}^-$ and $A_{s_b}^-$ (by (4) and (5), since $s_a + 1 < c_W^* < s_b$).
   - **Case $Wa \in E$ and $Wb \notin E$** (wires $W_{\mathrm{inv1},j}$, $W_{\mathrm{copy},j}$, and $W_{r,3}$, including $b = q_{r,2}$): by Step 4(2), $c_a < c_{A_{s_a+1}^-} < c_W < c_{A_{s_b}^-} < c_b$ and $a A_{s_a+1}^- \notin E$. By Lemma 1(3), $W$ must catch $a$ ($r_W \ge c_W - c_a$). Since $c_W < c_b$ and $Wb \notin E$, we have $c_b - c_W > r_W \ge c_W - c_a$, yielding $c_a + c_b > 2c_W > 2c_W^* - 2\varepsilon$.
   - **Case $Wa \notin E$ and $Wb \in E$** (wires $W_{\mathrm{inv2},j}$, $W_{r,1}$, and $W_{r,2}$, where always $b \in \{v_j^-, q_{r,1}, b_{r,2}\}$, never $q_{r,2}$): by Step 4(2), $c_a < c_{A_{s_a+1}^-} < c_W < c_{A_{s_b}^+} < c_b$ and $b A_{s_b}^+ \notin E$. By Lemma 1(3), $W$ must catch $b$ ($r_W \ge c_b - c_W$). Since $c_a < c_W$ and $Wa \notin E$, we have $c_W - c_a > r_W \ge c_b - c_W$, yielding $c_a + c_b < 2c_W < 2c_W^* + 2\varepsilon$.

### Step 5: Discretizer, Inverter, and Clause Soundness

For each variable $0 \le j < n$, define local offsets $\tilde{u}_j := c_{u_j} - s_j^+$, $\tilde{w}_j := c_{w_j} - s_j^+$, and $\tilde{v}_j^- := c_{v_j^-} - s_j^-$. Applying Step 4(3) to $W_{\mathrm{inv1},j}$, $W_{\mathrm{inv2},j}$, and $W_{\mathrm{copy},j}$ gives:
$$\tilde{u}_j + \tilde{v}_j^- \;>\; \frac{33}{64} - 2\varepsilon, \qquad \tilde{u}_j + \tilde{v}_j^- \;<\; \frac{35}{64} + 2\varepsilon, \qquad \tilde{w}_j + \tilde{v}_j^- \;>\; \frac{63}{64} - 2\varepsilon. \tag{6}$$
Subtracting the second inequality from the third gives
$$\tilde{w}_j - \tilde{u}_j \;>\; \frac{28}{64} - 4\varepsilon \;>\; 0 \quad (\text{in particular, } c_{u_j} < c_{w_j}). \tag{7}$$

Since $u_j w_j \in E$, either $u_j$ catches $w_j$ or $w_j$ catches $u_j$:
- **Case 1 ($u_j$ catches $w_j$):** Define $\alpha(x_j) := \mathrm{F}$. Because $c_{A_{s_j^+}^+} < c_{u_j}$ and $u_j A_{s_j^+}^+ \notin E$, we have $c_{u_j} - c_{A_{s_j^+}^+} > r_{u_j} \ge c_{w_j} - c_{u_j} > \frac{28}{64} - 4\varepsilon$. Since $c_{A_{s_j^+}^+} > s_j^+ - \varepsilon$ by (4),
  $$\tilde{u}_j \;>\; \frac{28}{64} - 5\varepsilon, \qquad \tilde{v}_j^- \;<\; \Bigl(\frac{35}{64} + 2\varepsilon\Bigr) - \Bigl(\frac{28}{64} - 5\varepsilon\Bigr) \;=\; \frac{7}{64} + 7\varepsilon.$$
- **Case 2 ($w_j$ catches $u_j$):** Define $\alpha(x_j) := \mathrm{T}$. Because $c_{w_j} < c_{A_{s_j^+ + 1}^-}$ and $w_j A_{s_j^+ + 1}^- \notin E$, we have $c_{A_{s_j^+ + 1}^-} - c_{w_j} > r_{w_j} \ge c_{w_j} - c_{u_j} > \frac{28}{64} - 4\varepsilon$. Since $c_{A_{s_j^+ + 1}^-} < s_j^+ + 1 + \varepsilon$ by (4), $\tilde{w}_j < \frac{36}{64} + 5\varepsilon$, so by (7) and (6),
  $$\tilde{u}_j \;<\; \tilde{w}_j - \Bigl(\frac{28}{64} - 4\varepsilon\Bigr) \;<\; \frac{8}{64} + 9\varepsilon, \qquad \tilde{v}_j^- \;>\; \Bigl(\frac{33}{64} - 2\varepsilon\Bigr) - \Bigl(\frac{8}{64} + 9\varepsilon\Bigr) \;=\; \frac{25}{64} - 11\varepsilon.$$

Consequently, for **every** literal $\ell \in \{x_j, \neg x_j\}$, writing $\tilde{v}(\ell) := c_{v(\ell)} - s(\ell)$:
$$\alpha(\ell) = \mathrm{T} \implies \tilde{v}(\ell) < \frac{8}{64} + 9\varepsilon, \qquad\qquad \alpha(\ell) = \mathrm{F} \implies \tilde{v}(\ell) > \frac{25}{64} - 11\varepsilon. \tag{8}$$

Now suppose for contradiction that $\alpha$ falsifies some clause $C_r = (\ell_{r,1} \lor \ell_{r,2} \lor \ell_{r,3})$, so $\alpha(\ell_{r,1}) = \alpha(\ell_{r,2}) = \alpha(\ell_{r,3}) = \mathrm{F}$ and $\alpha(\overline{\ell_{r,3}}) = \mathrm{T}$. Set $\tilde{q}_1 := c_{q_{r,1}} - t_r$, $\tilde{q}_2 := c_{q_{r,2}} - t_r$, and $\tilde{b}_2 := c_{b_{r,2}} - t_r$. By Step 4(3) and (8):
- $W_{r,1}$: $\tilde{q}_1 < \frac{40}{64} + 2\varepsilon - \tilde{v}(\ell_{r,1}) < \frac{15}{64} + 13\varepsilon$;
- $W_{r,2}$: $\tilde{b}_2 < 2 + \frac{62}{64} + 2\varepsilon - \tilde{v}(\ell_{r,2}) < 2 + \frac{37}{64} + 13\varepsilon$;
- $W_{r,3}$: $\tilde{q}_2 > 1 + \frac{35}{64} - 2\varepsilon - \tilde{v}(\overline{\ell_{r,3}}) > 1 + \frac{27}{64} - 11\varepsilon$.

Finally, by Step 4(2), $c_{q_{r,1}} < c_{A_{t_r+1}^-} < c_{q_{r,2}} < c_{A_{t_r+2}^+} < c_{b_{r,2}}$. Since $q_{r,1} A_{t_r+1}^- \notin E$ and $q_{r,1} q_{r,2} \in E$, Lemma 1(3) forces $q_{r,2}$ to catch $q_{r,1}$ ($r_{q_{r,2}} \ge c_{q_{r,2}} - c_{q_{r,1}}$). Since $q_{r,2} b_{r,2} \notin E$, we have $c_{b_{r,2}} - c_{q_{r,2}} > r_{q_{r,2}} \ge c_{q_{r,2}} - c_{q_{r,1}}$, i.e., $2\tilde{q}_2 < \tilde{q}_1 + \tilde{b}_2$. Substituting the three wire bounds gives
$$2 + \frac{54}{64} - 22\varepsilon \;<\; 2\tilde{q}_2 \;<\; \tilde{q}_1 + \tilde{b}_2 \;<\; 2 + \frac{52}{64} + 26\varepsilon \implies \frac{2}{64} \;<\; 48\varepsilon.$$
With $\varepsilon = 10^{-4}$, we have $48\varepsilon = \frac{48}{10000} < \frac{2}{64} = \frac{312.5}{10000}$, a contradiction. Hence $\alpha$ satisfies every clause of $\phi$, completing the proof of Theorem 1. $\square$

---

## 7. Verification Summary

The accompanying exact zero-float verification script `verify.py` (audited by AST check to contain zero floating-point literals, zero `float` calls, zero `/` divisions, and zero negative powers) independently verifies:
1. **Z3 soundness with zero external order constraints** on the exact 4-point cluster shrinker ($L=2, 3$), rigid 1D ruler ($K=3, L=2$), and dyadic bisection gadget ($L=2$);
2. **Z3 soundness of the variable discretizer, bijective inverter, 3-SAT clause gadget, and UNSAT 3-SAT formula** $(x_0 \lor x_0 \lor x_0) \land (\neg x_0 \lor \neg x_0 \lor \neg x_0)$ under worst-case adversarial anchor drift $\varepsilon = 10^{-4}$ (and even $20\times$ larger drift $\varepsilon = \frac{1}{500}$), plus exact rational verification of every error-budget inequality in §§4–6;
3. **Assignment-free full graph construction and exact completeness invariance** (including induced-$P_{11}$ check and edge-for-edge agreement between the assignment-free constructor $G_\phi$ and the exact integer/rational realization $(c^\alpha, r^\alpha)$ across all satisfying assignments) on 1-clause 3-SAT (7/7 SAT), 2-clause 3-SAT (6/6 SAT), repeated/complementary literals (3/3 SAT), and high-clause-ratio $n=1, m=5$ instances;
4. **NP-membership Hadamard bound** and exact integer realization checks.
