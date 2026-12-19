# NP-Completeness of `b-Save` and `Max b-Save` on Uniform-Depth Trees (`arXiv:1110.0341`, `dam.tex` L1016)

## 1. Model and Main Theorem

Following Bazgan, Chopin, and Ries (`arXiv:1110.0341v2`, *Discrete Appl. Math.* **161**(7–8):899–908, 2013, `dam.tex` L208–220):
Let $T = (V, E)$ be a finite simple connected tree rooted at an initially burned vertex $s \in V$, let $b \ge 1$ be a fixed integer, and let $S \subseteq V$ be a target set.
- At time $t = 0$, $s$ is *burned* and all vertices in $V \setminus \{s\}$ are *vulnerable*.
- At each step $t = 1, 2, \dots$: the defender chooses a set $\Phi_t \subseteq V$ of at most $b$ currently vulnerable vertices to *protect* (they remain permanently saved); then every vulnerable vertex adjacent to a burned vertex becomes *burned* at the end of step $t$ (i.e., is burned entering step $t + 1$).
- A strategy $\Phi = \bigcup_{t \ge 1} (\Phi_t \times \{t\})$ is *valid* if $|\Phi_t| \le b$ for all $t \ge 1$ and every $(v, t) \in \Phi$ has $v$ vulnerable during step $t$.
- A vertex $v \in V$ is *saved* by $\Phi$ if it is never burned (equivalently, since $T$ is a tree, the unique path in $T$ from $s$ to $v$ contains at least one vertex protected by $\Phi$).

We consider the two decision problems:
- **`b-Save`**: given $(T, s, S)$, is there a valid $b$-firefighter strategy saving all vertices in $S$?
- **`Max b-Save`** (decision version): given $(T, s, S, k)$, is there a valid $b$-firefighter strategy saving at least $k$ vertices in $S$?

Let $\mathrm{dist}_T(u, v)$ denote the edge-distance in $T$. A rooted tree $T'$ with root $s$ has *every leaf at the same level $H$* if every degree-$1$ vertex $u$ of $T'$ satisfies $\mathrm{dist}_{T'}(s, u) = H$. (In our construction, $\deg_{T'}(s) \ge 2$, so $s$ is not a leaf in either the rooted or unrooted sense.)

> **Theorem 1.** For every fixed integer $b \ge 1$:
> 1. **`b-Save`** restricted to rooted trees in which every leaf is at the same level $H$ (with $S' = \mathrm{leaves}(T')$) is **$\mathsf{NP}$-complete**.
> 2. **`Max b-Save`** (decision version) restricted to rooted trees in which every leaf is at the same level $H$ is **$\mathsf{NP}$-complete**, both when $S' = \mathrm{leaves}(T')$ and when $S' = V(T')$.

*(Historical note: for $b = 1$ and $S' = \mathrm{leaves}(T')$, Part 1 was already proved by King and MacGillivray, Discrete Math. **310**(3):614–621, 2010, even with $\Delta = 3$. For all $b \ge 2$, Part 1, and for all $b \ge 1$, both cases of Part 2 — in particular $S' = V(T')$ — settle the uniform-leaf-level open question in `arXiv:1110.0341v2`, `dam.tex` L1016.)*

---

## 2. Construction (Uniform-Depth Star-of-Paths Padding)

Membership in $\mathsf{NP}$ is immediate for both problems: any valid strategy needs at most $|V(T')|$ steps and specifies at most $b |V(T')|$ protected vertex–time pairs, which can be simulated in polynomial time.

To prove $\mathsf{NP}$-hardness for a fixed $b \ge 1$, we reduce from **`b-Save`** on finite rooted trees $(T, s, S)$ with $S = \mathrm{leaves}(T)$:
- For $b \ge 2$, `b-Save` is $\mathsf{NP}$-complete on trees of maximum degree $b + 2$ by Bazgan–Chopin–Ries (`arXiv:1110.0341v2`, Theorem `th:npc`), and by `Remark rem:sleave` (`dam.tex` L345) we may assume $S$ is the set of all leaves of $T$ (deleting the proper subtree below any non-leaf vertex of $S$, and ensuring $\deg_T(s) \ge 2$).
- For $b = 1$, `1-Save` is $\mathsf{NP}$-complete on trees of maximum degree $3$ by Finbow–King–MacGillivray–Rizzi (*Discrete Math.* **307**(16):2094–2105, 2007), and the same `Remark rem:sleave` preprocessing gives $S = \mathrm{leaves}(T)$.

Let $(T, s, S)$ be such an instance with $n := |V(T)|$, $S = \mathrm{leaves}(T)$, and height $h := \max_{v \in V(T)} \mathrm{dist}_T(s, v)$. Handle trivial cases directly: if $s \in S$ (no-instance) or $\deg_T(s) \le 1$ (yes-instance whenever $s \notin S$, since protecting the unique neighbor of $s$ at step $1$ saves all of $S$), map to a fixed constant-size uniform-depth no- or yes-instance, respectively. Thus assume $n \ge 3$, $h \ge 1$, $\deg_T(s) \ge 2$, and $s \notin S$.

Define:
$$H := h + 1, \qquad K := b H + n + 1.$$
For each leaf $\ell \in S$, let $d(\ell) := \mathrm{dist}_T(s, \ell) \in [1, h]$ and $L_\ell := H - d(\ell) \in [1, h]$. Construct a rooted tree $T' = (V', E')$ from $T$ by attaching to each $\ell \in S$ a collection of $K$ pairwise vertex-disjoint pending paths
$$P_{\ell, j} = (\ell = u_{\ell, j, 0} - u_{\ell, j, 1} - \dots - u_{\ell, j, L_\ell}), \qquad j = 1, \dots, K,$$
so that the sets $W_{\ell, j} := \{u_{\ell, j, 1}, \dots, u_{\ell, j, L_\ell}\}$ are pairwise disjoint and disjoint from $V(T)$. Keep the fire source at $s$. Let $S'_{\mathrm{leaf}} := \{u_{\ell, j, L_\ell} : \ell \in S,\; 1 \le j \le K\}$ and define:
$$N_{\mathrm{new}} := |V' \setminus V(T)| = K \sum_{\ell \in S} L_\ell.$$

---

## 3. Structural Properties of $T'$

**Lemma 1 (Tree, uniform leaf level, and polynomial size).**
1. $T'$ is a finite simple connected tree with $\deg_{T'}(s) = \deg_T(s) \ge 2$.
2. The set of degree-$1$ vertices (leaves) of $T'$ is precisely $S'_{\mathrm{leaf}}$, and every vertex $u_{\ell, j, L_\ell} \in S'_{\mathrm{leaf}}$ satisfies $\mathrm{dist}_{T'}(s, u_{\ell, j, L_\ell}) = H$.
3. $|V'| = n + N_{\mathrm{new}} \le n + n \cdot (b(h+1) + n + 1) \cdot h = O(b n^3)$, so $(T', s)$ is constructed in polynomial time for any fixed $b \ge 1$ (and in fact whenever $b = \mathrm{poly}(n)$).

*Proof.* Attaching disjoint pending paths to distinct vertices of a tree preserves simplicity, connectedness, and acyclicity, and leaves $\deg_{T'}(s) = \deg_T(s) \ge 2$ since $s \notin S$. Every internal vertex of $T$ keeps its degree ($\ge 2$); every $\ell \in S$ acquires degree $1 + K \ge 2$; every internal path vertex $u_{\ell, j, r}$ ($1 \le r < L_\ell$) has degree $2$; and every terminal vertex $u_{\ell, j, L_\ell}$ has degree $1$ and distance $d(\ell) + L_\ell = d(\ell) + (H - d(\ell)) = H$ from $s$. The size bound follows from $|S| \le n$ and $L_\ell \le h$. $\blacksquare$

---

## 4. Completeness and Soundness

**Lemma 2 (Restriction preserves validity).** If $\Phi'$ is a valid $b$-firefighter strategy on $(T', s)$, then its restriction $\Phi := \Phi' \cap (V(T) \times \mathbb{Z}_{>0})$ is a valid $b$-firefighter strategy on $(T, s)$, and a vertex $v \in V(T)$ is saved by $\Phi$ in $T$ if and only if $v$ is saved by $\Phi'$ in $T'$.

*Proof.* Clearly $|\Phi_t| \le |\Phi'_t| \le b$ for all $t \ge 1$. Because $T$ is a subtree of $T'$ containing $s$, for every $v \in V(T)$ the unique path from $s$ to $v$ in $T'$ lies entirely in $V(T)$. We show by induction on $t \ge 0$ that the set $B_t \subseteq V(T)$ of vertices burned entering step $t + 1$ under $\Phi$ in $T$ equals $B'_t \cap V(T)$, where $B'_t$ is the set of vertices burned entering step $t + 1$ under $\Phi'$ in $T'$. Base $t = 0$: $B_0 = \{s\} = B'_0 \cap V(T)$. Inductive step $t \ge 1$: since every $u \in V' \setminus V(T)$ is separated from $s$ by some leaf $\ell \in S \subseteq V(T)$ (whose unique neighbor in $V(T)$ is its parent, and whose neighbors in $V' \setminus V(T)$ lie strictly deeper than $\ell$ from $s$), no neighbor $u \in V' \setminus V(T)$ of $\ell$ can be in $B'_{t-1}$ unless $\ell$ itself is already in $B'_{t-1}$. Thus a vertex $v \in V(T) \setminus B'_{t-1}$ has a neighbor in $B'_{t-1}$ in $T'$ if and only if it has a neighbor in $B'_{t-1} \cap V(T) = B_{t-1}$ in $T$. Moreover, $\Phi_t = \Phi'_t \cap V(T)$, so $v \in V(T)$ is vulnerable during step $t$ in $T$ under $\Phi$ iff it is vulnerable during step $t$ in $T'$ under $\Phi'$, and $B_t = B'_t \cap V(T)$. Hence every $(v, t) \in \Phi$ is valid in $T$, and a vertex $v \in V(T)$ is saved by $\Phi$ in $T$ iff it is saved by $\Phi'$ in $T'$. $\blacksquare$

**Lemma 3 (Unburned-leaf forcing).** Let $\Phi'$ be any valid $b$-firefighter strategy on $(T', s)$. If some vertex $\ell \in S$ is burned (not saved) under $\Phi'$, then at least $n + 1$ distinct leaves in $S'_{\mathrm{leaf}}$ (all descending from $\ell$) are burned under $\Phi'$.

*Proof.* Since $\ell$ is burned under $\Phi'$, no vertex on the unique $s$–$\ell$ path in $T$ is protected by $\Phi'$ before fire reaches it. By induction along this path, the vertex at distance $r$ from $s$ ($0 \le r \le d(\ell)$) is burned entering step $r + 1$; in particular, $\ell = u_{\ell, j, 0}$ is burned entering step $d(\ell) + 1$.

Across steps $t = 1, 2, \dots, H$, the strategy $\Phi'$ protects at most $b$ vertices per step, hence at most $b H$ vertices in total. Since the $K = b H + n + 1$ sets $W_{\ell, 1}, \dots, W_{\ell, K}$ are pairwise disjoint, at least $K - b H = n + 1$ indices $j \in \{1, \dots, K\}$ satisfy
$$\Phi' \cap \bigl(W_{\ell, j} \times \{1, \dots, H\}\bigr) = \emptyset.$$
Fix any such index $j$. We prove by induction on $r = 0, 1, \dots, L_\ell$ that $u_{\ell, j, r}$ is burned entering step $d(\ell) + r + 1$. The base $r = 0$ holds because $\ell$ is burned entering step $d(\ell) + 1$. For $1 \le r \le L_\ell$, note that $t_r := d(\ell) + r \le d(\ell) + L_\ell = H$; entering step $t_r$, the neighbor $u_{\ell, j, r-1}$ is burned, and since $u_{\ell, j, r} \in W_{\ell, j}$ is not protected during steps $1, \dots, H$ (in particular not at step $t_r$), $u_{\ell, j, r}$ is burned entering step $t_r + 1$ (either already burned earlier or newly burned at step $t_r$). Setting $r = L_\ell$, the leaf $u_{\ell, j, L_\ell} \in S'_{\mathrm{leaf}}$ is burned entering step $H + 1$. As the $n + 1$ leaves are distinct, at least $n + 1$ leaves in $S'_{\mathrm{leaf}}$ burn under $\Phi'$. $\blacksquare$

### Proof of Theorem 1

- **Part 1 (`b-Save` with $S' = S'_{\mathrm{leaf}}$):** Map $(T, s, S) \mapsto (T', s, S'_{\mathrm{leaf}})$.
  - $(\Rightarrow)$ If a valid strategy $\Phi$ on $(T, s)$ saves every $\ell \in S$, applying $\Phi$ verbatim on $(T', s)$ remains valid (by the same subtree path argument as Lemma 2) and saves every $\ell \in S$, hence separates every $u_{\ell, j, L_\ell} \in S'_{\mathrm{leaf}}$ from $s$.
  - $(\Leftarrow)$ If a valid strategy $\Phi'$ on $(T', s)$ saves all of $S'_{\mathrm{leaf}}$, then $0 < n + 1$ leaves burn, so by Lemma 3 every $\ell \in S$ is saved by $\Phi'$. By Lemma 2, $\Phi := \Phi' \cap (V(T) \times \mathbb{Z}_{>0})$ is a valid strategy on $(T, s)$ saving all of $S$.

- **Part 2a (`Max b-Save` with $S' = S'_{\mathrm{leaf}}$):** Map $(T, s, S) \mapsto (T', s, S'_{\mathrm{leaf}}, k_{\mathrm{leaf}})$ with $k_{\mathrm{leaf}} := |S'_{\mathrm{leaf}}| = K |S|$. Saving at least $|S'_{\mathrm{leaf}}|$ vertices of $S'_{\mathrm{leaf}}$ is identical to saving all of $S'_{\mathrm{leaf}}$, so Part 2a follows immediately from Part 1.

- **Part 2b (`Max b-Save` with $S' = V(T')$):** Map $(T, s, S) \mapsto (T', s, V(T'), k_{\mathrm{all}})$ with $k_{\mathrm{all}} := N_{\mathrm{new}}$. Note $1 \le k_{\mathrm{all}} < |V'|$.
  - $(\Rightarrow)$ If a valid strategy $\Phi$ on $(T, s)$ saves every $\ell \in S$, then applying $\Phi$ verbatim on $(T', s)$ saves every $\ell \in S$ and therefore saves all $N_{\mathrm{new}}$ vertices in $V' \setminus V(T)$ (as every path from $s$ to $w \in W_{\ell, j}$ passes through $\ell$), saving at least $N_{\mathrm{new}} = k_{\mathrm{all}}$ vertices of $V'$.
  - $(\Leftarrow)$ Suppose $(T, s, S)$ is a no-instance of `b-Save`, and let $\Phi'$ be any valid strategy on $(T', s)$. By Lemma 2, $\Phi := \Phi' \cap (V(T) \times \mathbb{Z}_{>0})$ is valid on $(T, s)$, so some $\ell \in S$ burns under $\Phi$ and hence under $\Phi'$. By Lemma 3, at least $n + 1$ distinct leaves in $S'_{\mathrm{leaf}} \subseteq V' \setminus V(T)$ burn under $\Phi'$. In addition, $s \in V(T)$ is burned at $t = 0$. Therefore at least $n + 2$ vertices of $V'$ burn under $\Phi'$, so $\Phi'$ saves at most
    $$|V'| - (n + 2) = (n + N_{\mathrm{new}}) - (n + 2) = N_{\mathrm{new}} - 2 < k_{\mathrm{all}}$$
    vertices of $V'$.

By Lemma 1, all three reductions run in polynomial time and produce trees in which every leaf lies at distance exactly $H$ from $s$. $\blacksquare$

---

## 5. Scope Notes

1. Notice that Theorem 1 does **not** require a maximum-degree bound on $T'$: the reduction answers `dam.tex` L1016 (*"when every leaf is at the same level"*) for `b-Save` ($b \ge 2$, complementing King–MacGillivray 2010 for $b = 1$) and for `Max b-Save` ($b \ge 1$, both $S' = \mathrm{leaves}(T')$ and $S' = V(T')$).
2. The following separate questions from `dam.tex` L1016–1018 remain **open** and are **not** claimed here: (i) the *combined* restriction $\Delta(T') = b + 2$ and uniform leaf depth for $b \ge 2$ (commented out at L1017), (ii) `Max b-Save` ($S = V$) for trees of maximum degree $b + 2$, (iii) variable budget $b = b(|V'|)$ depending on the number of vertices, and (iv) improving the $2$-approximation on trees for $S = V$.
