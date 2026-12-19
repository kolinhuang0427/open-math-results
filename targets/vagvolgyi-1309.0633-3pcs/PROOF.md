# Disproof of Conjecture 3.2 (Threefold Post Correspondence System)

**Target:** Conjecture 3.2 (`\label{gpcp}`) in Sándor Vágvölgyi, *"Threefold Post Correspondence System"*, `arXiv:1309.0633v1` [cs.CC, cs.LO] (3 Sep 2013).

> **Theorem 1.** There is a computable mapping sending every pair $(M, x)$ (a deterministic single-tape Turing machine $M$ and input $x$) to a 3PCS $\langle \mathbf{u}, \mathbf{w}, \mathbf{z} \rangle$ of strictly nonempty words over a finite alphabet $\Delta$ such that all four decision problems agree with acceptance of $x$ by $M$:
> $$\mathrm{ACCEPT}(M, x) \iff \mathrm{PCP}(\mathbf{u}, \mathbf{w}) \iff \mathrm{PCP}(\mathbf{u}, \mathbf{z}) \iff \mathrm{PCP}(\mathbf{w}, \mathbf{z}) \iff \mathrm{3PCP}(\mathbf{u}, \mathbf{w}, \mathbf{z}).$$
> Consequently, **Conjecture 3.2 is false** under every reading (even if the algorithm outputs only a single bit that matches at least one of the four problems without identifying which one, and even if empty words are forbidden).

*(Remark: The same holds if one asks for a binary alphabet $\Delta = \{0, 1\}$, by applying a fixed prefix-free encoding $h : \Delta \to \{0, 1\}^+$ to every word of every tile, which preserves word equality and non-equality identically!)*

---

## 1. Normalization of the Turing Machine

Let $M = (Q, \Gamma, \delta, q_0, q_{\mathrm{acc}})$ be a deterministic single-tape Turing machine on a right-infinite tape indexed by $\mathbb{N}$ (with blank symbol $\sqcup \in \Gamma$), and let $x \in (\Gamma \setminus \{\sqcup\})^*$ be an input. By standard computable preprocessing preserving acceptance:
1. Introduce three distinct left-guard symbols $\triangleright_0, \triangleright_1, \triangleright_2 \notin \Gamma \cup Q$, placing $\triangleright_0 \triangleright_1 \triangleright_2$ at cells $0, 1, 2$ and $x$ starting at cell $3$, with initial head at cell $3$. On scanning $\triangleright_2$, $M$ leaves $\triangleright_2$ unchanged and moves right (keeping its state unchanged); thus the head never visits $\triangleright_0$ or $\triangleright_1$ and always has at least $2$ symbols to its left.
2. Make $q_{\mathrm{acc}}$ a unique accepting state (with no transitions defined on $q_{\mathrm{acc}}$), and ensure $M$ never enters $q_{\mathrm{acc}}$ in fewer than $2$ steps (if $M$ accepts in $0$ or $1$ step, insert $2$ dummy right-moves before entering $q_{\mathrm{acc}}$). We assume $\delta$ is total on $(Q \setminus \{q_{\mathrm{acc}}\}) \times (\Gamma \setminus \emptyset)$ (any undefined transition loops instead of halting, without entering $q_{\mathrm{acc}}$).

Let $\Sigma_{\mathrm{tape}} := \Gamma \cup \{\triangleright_0, \triangleright_1, \triangleright_2\}$, let $\#$ be a configuration delimiter, let $\hat{}, \$$ be start/end markers, and let $\bullet$ be a phase-shift separator (all pairwise distinct and disjoint from $\Sigma_{\mathrm{tape}} \cup Q$). Set
$$\Delta := \Sigma_{\mathrm{tape}} \cup Q \cup \{\#, \hat{}, \$, \bullet\}.$$

Define the three dot-wrapping homomorphisms $\mathrm{dot}_u, \mathrm{dot}_w, \mathrm{dot}_z : (\Sigma_{\mathrm{tape}} \cup Q \cup \{\#\})^* \to \Delta^*$ on letters by
$$\mathrm{dot}_u(a) := a\bullet\bullet, \qquad \mathrm{dot}_w(a) := \bullet a\bullet, \qquad \mathrm{dot}_z(a) := \bullet\bullet a.$$
Note that if a string $s_1 \cdots s_m$ is wrapped by $\mathrm{dot}_u$, it equals $s_1 \bullet\bullet s_2 \bullet\bullet \cdots \bullet\bullet s_m \bullet\bullet$; preceded by $\bullet$ and wrapped by $\mathrm{dot}_w$, it yields $\bullet\bullet s_1 \bullet\bullet \cdots \bullet\bullet s_m \bullet$; preceded by $\bullet\bullet$ and wrapped by $\mathrm{dot}_z$, it yields $\bullet\bullet s_1 \bullet\bullet \cdots \bullet\bullet s_m$.

Define the deterministic **1-step rewriting map** $\mathrm{step}$ on strings over $\Sigma_{\mathrm{tape}} \cup Q \cup \{\#\}$ containing exactly one state symbol $q \in Q$:
- If $q \in Q \setminus \{q_{\mathrm{acc}}\}$, $q$ lies immediately left of the scanned symbol $b_0 \in \Gamma \cup \{\triangleright_2\}$:
  - if $b_0 = \triangleright_2$, replace $q \triangleright_2$ by $\triangleright_2 q$;
  - otherwise let $\delta(q, b_0) = (q', b'_0, d)$; if $d = R$, replace $q b_0$ by $b'_0 q'$; if $d = L$, replace $a_1 q b_0$ by $q' a_1 b'_0$.
- If $q = q_{\mathrm{acc}}$:
  - if the symbol immediately left of $q_{\mathrm{acc}}$ is in $\Sigma_{\mathrm{tape}}$ (not $\#$), delete it;
  - else if the symbol immediately right of $q_{\mathrm{acc}}$ is in $\Sigma_{\mathrm{tape}}$ (not $\#$), delete it;
  - else leave $q_{\mathrm{acc}}$ unchanged.

Notice that for $q \ne q_{\mathrm{acc}}$, $\mathrm{step}$ reads/writes only within distance $1$ of $q$, so $\mathrm{step}^2 = \mathrm{step} \circ \mathrm{step}$ reads/writes only within distance $2$ of $q$. Moreover, for $q = q_{\mathrm{acc}}$, $\mathrm{step}$ deletes strictly one symbol per step from $\Sigma_{\mathrm{tape}}$ (first left, then right) until reaching $\# q_{\mathrm{acc}} \#$, which is a fixed point of $\mathrm{step}$.

---

## 2. The 3PCS Construction

Set the initial configuration string $C_0 := \triangleright_0 \triangleright_1 \triangleright_2 q_0 x \sqcup\sqcup$ and $C_1 := \mathrm{step}(C_0)\,\sqcup$. (By normalization, neither $C_0$ nor $C_1$ contains $q_{\mathrm{acc}}$.)

Define the 3PCS $\langle \mathbf{u}, \mathbf{w}, \mathbf{z} \rangle$ over $\Delta$ to consist of the following tiles $(u_i, w_i, z_i)$ (each a triple of nonempty words):

1. **Start tile (index $1$):**
   $$u_1 := \bullet\bullet\hat{}\bullet\bullet\#\bullet\bullet, \qquad
     w_1 := \bullet\bullet\hat{}\bullet\bullet\#\bullet\bullet\,\mathrm{dot}_u(C_0)\,\#\bullet, \qquad
     z_1 := \bullet\bullet\hat{}\bullet\bullet\#\bullet\bullet\,\mathrm{dot}_u(C_0)\,\#\bullet\bullet\,\mathrm{dot}_u(C_1)\,\#.$$
2. **Copy tiles:** For each $s \in \Sigma_{\mathrm{tape}}$,
   $$(\mathrm{dot}_u(s),\; \mathrm{dot}_w(s),\; \mathrm{dot}_z(s)).$$
3. **Delimiter `#` tiles (three variants):**
   - `HASH_GROW`: $(\mathrm{dot}_u(\#),\; \mathrm{dot}_w(\sqcup\#),\; \mathrm{dot}_z(\sqcup\sqcup\#))$,
   - `HASH_HALF`: $(\mathrm{dot}_u(\#),\; \mathrm{dot}_w(\sqcup\#),\; \mathrm{dot}_z(\sqcup\#))$,
   - `HASH_STAY`: $(\mathrm{dot}_u(\#),\; \mathrm{dot}_w(\#),\; \mathrm{dot}_z(\#))$.
4. **Non-accepting 5-symbol window tiles:** For every valid 5-symbol window $v = a_0 a_1 q b_0 b_1$ with $q \in Q \setminus \{q_{\mathrm{acc}}\}$, $b_1 \in \Gamma$, and either $(a_0, a_1, b_0) = (\triangleright_0, \triangleright_1, \triangleright_2)$ or $(a_0, a_1) \in \{(\triangleright_1, \triangleright_2)\} \cup (\{\triangleright_2\} \times \Gamma) \cup \Gamma^2$ with $b_0 \in \Gamma$:
   $$(\mathrm{dot}_u(v),\; \mathrm{dot}_w(\mathrm{step}(v)),\; \mathrm{dot}_z(\mathrm{step}^2(v))).$$
5. **Accepting `q_acc` window tiles:** For every string $v = \alpha\, q_{\mathrm{acc}}\, \beta$ where
   $$\alpha \in \{\#\} \cup (\{\#\}\times\Sigma_{\mathrm{tape}}) \cup \Sigma_{\mathrm{tape}}^2, \qquad
     \beta \in \{\#\} \cup (\Sigma_{\mathrm{tape}}\times\{\#\}) \cup \Sigma_{\mathrm{tape}}^2,$$
   include the tile
   $$(\mathrm{dot}_u(v),\; \mathrm{dot}_w(\mathrm{step}(v)),\; \mathrm{dot}_z(\mathrm{step}^2(v))).$$
6. **End tile (index $f$):**
   $$u_f := q_{\mathrm{acc}}\bullet\bullet\#\bullet\bullet q_{\mathrm{acc}}\bullet\bullet\#\bullet\bullet\$, \qquad
     w_f := \bullet q_{\mathrm{acc}}\bullet\bullet\#\bullet\bullet\$, \qquad
     z_f := \bullet\bullet\$.$$

*(Check: every word in every tile is strictly nonempty. Note also that $\mathrm{step}(v)$ and $\mathrm{step}^2(v)$ are well-defined and preserve the exact number of $\#$ symbols on every window tile.)*

---

## 3. Structural Lemmas (Unique Start, Unique End, Locked Dot-Phase)

Let $\pi_1, \pi_2 \in \{\mathbf{u}, \mathbf{w}, \mathbf{z}\}$ be any two distinct lists among the three, and let $I = (i_1, \dots, i_m)$ ($m \ge 1$) be any match of $\mathrm{PCP}(\pi_1, \pi_2)$.

- **Lemma 1 (Unique start tile).** $i_1 = 1$.
  *Proof.* For every tile $i \ne 1$: $u_i$ starts with a symbol $\ne \bullet$; $w_i$ starts with $\bullet$ followed by a symbol $\ne \bullet$; and $z_i$ starts with $\bullet\bullet$. Hence no two of $u_i, w_i, z_i$ can share a prefix of length $2$ when $i \ne 1$, forcing $i_1 = 1$. $\square$

- **Lemma 2 (Unique end tile and no internal $1$ or $f$).** If $I = (i_1, \dots, i_m)$ is a *shortest* match of $\mathrm{PCP}(\pi_1, \pi_2)$, then $i_1 = 1$, $i_m = f$, and $i_r \notin \{1, f\}$ for all $1 < r < m$.
  *Proof.* We already have $i_1 = 1$ by Lemma 1. For every tile $i \ne f$: $u_i$ ends in $\bullet\bullet$, $w_i$ ends in a non-$\bullet$ followed by $\bullet$, and $z_i$ ends in a symbol $\notin \{\bullet, \$\}$. Hence no two of $u_i, w_i, z_i$ can share a suffix of length $2$ when $i \ne f$, forcing $i_m = f$. Next, $\$$ occurs only as the final symbol of $u_f, w_f, z_f$ (nowhere else in any tile). If $r$ is the smallest index with $i_r = f$, then the first $\$$ in $\pi_1(I)$ sits at position $|\pi_1(i_1\cdots i_r)|$ and the first $\$$ in $\pi_2(I)$ sits at position $|\pi_2(i_1\cdots i_r)|$; equality of $\pi_1(I)$ and $\pi_2(I)$ forces these lengths (and hence the prefixes $\pi_1(i_1\cdots i_r)$ and $\pi_2(i_1\cdots i_r)$) to coincide, so $r = m$ by minimality of $I$. Likewise, $\hat{}$ occurs only at position $3$ (1-indexed, as $\bullet\bullet\hat{}$) of $u_1, w_1, z_1$; if $r > 1$ is the smallest index after $1$ with $i_r = 1$, the second $\hat{}$ forces $\pi_1(i_1\cdots i_{r-1}) = \pi_2(i_1\cdots i_{r-1})$, contradicting minimality of $I$. $\square$

- **Lemma 3 (Locked dot-phase).** For every index sequence $(i_1, \dots, i_m)$ with $i_1 = 1$, $i_m = f$, and $i_r \notin \{1, f\}$ for $1 < r < m$, the strings $u_{i_1}\cdots u_{i_m}$, $w_{i_1}\cdots w_{i_m}$, $z_{i_1}\cdots z_{i_m}$ all lie in $\bullet\bullet (\hat{}\bullet\bullet) ((\Sigma_{\mathrm{tape}} \cup Q \cup \{\#\})\bullet\bullet)^+ \$$.
  *Proof.* Direct check of start/end $\bullet$-counts: $u_1$ ends in $\bullet\bullet$ and every $u_i$ ($i \notin \{1, f\}$) begins with a non-$\bullet$ and ends in $\bullet\bullet$, followed by $u_f$ beginning with $q_{\mathrm{acc}}$ and ending in $\$$; $w_1$ ends in $\bullet$ and every $w_i$ ($i \notin \{1, f\}$) begins with $\bullet$, a non-$\bullet$, and ends in $\bullet$, followed by $w_f$ beginning with $\bullet q_{\mathrm{acc}}$ and ending in $\$$; $z_1$ ends in $\#$ (zero $\bullet$'s) and every $z_i$ ($i \notin \{1, f\}$) begins with $\bullet\bullet$ and ends in a non-$\bullet$, followed by $z_f = \bullet\bullet\$$. $\square$

In particular, deleting the fixed $\bullet\bullet$ separators (and the leading $\bullet\bullet\hat{}\bullet\bullet$ and trailing $\$$) yields a faithful bijection between matched words of any pair $(\pi_1, \pi_2)$ and `#`-delimited histories $\# D_0 \# D_1 \# \cdots \# D_s \#$ over $\Sigma_{\mathrm{tape}} \cup Q$.

---

## 4. Correctness

### ($\Rightarrow$) Completeness (`M` accepts `x` $\implies$ `3PCP(u, w, z)` = YES)

Suppose $M$ accepts $x$ at some first step $T \ge 2$, producing deterministic configurations $C_0, C_1, \dots, C_T$ (where $C_0 = \triangleright_0\triangleright_1\triangleright_2 q_0 x \sqcup\sqcup$, $C_{k+1} = \mathrm{step}(C_k)\sqcup$ for $0 \le k \le T - 2$, $C_T = \mathrm{step}(C_{T-1})\sqcup$ contains $q_{\mathrm{acc}}$). Continue with $C_{k+1} = \mathrm{step}(C_k)$ for $k \ge T$ until reaching $C_N = q_{\mathrm{acc}}$ (for some finite $N > T$), and set $C_{N+1} = C_{N+2} = q_{\mathrm{acc}}$.

Emit tiles step by step starting with $i_1 = 1$ (so after $i_1$: $\mathbf{u}$ has $\hat{}\#$, $\mathbf{w}$ has $\hat{}\# C_0\#$, $\mathbf{z}$ has $\hat{}\# C_0\# C_1\#$ — all in $\mathrm{dot}_u$ phase). For each $k = 0, 1, \dots, N - 1$, tokenize $\# C_k \#$ into copy tiles and the unique window tile containing the state symbol of $C_k$:
- For $0 \le k \le T - 2$: use `HASH_GROW` at the trailing $\#$ (adding $0, 1, 2$ blanks to $\mathbf{u}, \mathbf{w}, \mathbf{z}$). Because $C_0$ starts with $2$ trailing blanks and each step shifts the head right by at most $1$ while adding $1$ blank, the head stays at distance $\ge 2$ from $\#$ for all $0 \le k \le T$ (so $C_T = \mathrm{step}(C_{T-1})\sqcup$ has $b_T \ge 2$ symbols to the right of $q_{\mathrm{acc}}$) and never visits $\triangleright_0, \triangleright_1$.
- For $k = T - 1$: use `HASH_HALF` at the trailing $\#$ (adding $0, 1, 1$ blanks to $\mathbf{u}, \mathbf{w}, \mathbf{z}$). Thus $\mathbf{w}$ outputs $C_T\# = \mathrm{step}(C_{T-1})\sqcup\#$ (with $b_T \ge 2$ symbols to the right of $q_{\mathrm{acc}}$) and $\mathbf{z}$ outputs $C_{T+1}\# = \mathrm{step}^2(C_{T-1})\sqcup\# = \mathrm{step}(C_T)\#$ (matching the blank count that $\mathbf{w}$ outputs for $C_{T+1}$ on the next iteration!).
- For $T \le k \le N - 1$: use `HASH_STAY` at the trailing $\#$ (whenever a `q_acc` window tile starts with $\#$, drop the previous step's trailing `HASH_STAY` so the separating $\#$ is emitted once; whenever it ends with $\#$, omit the trailing `HASH_STAY` for the current step). Note that because $b_T \ge 2$ and `q_acc` erases all symbols to its left before erasing any symbol to its right, $b_k \ge 2$ persists until the left $\#$ is consumed, preventing any collision of two `q_acc` windows sharing a single `#`. Thus $\mathbf{w}$ emits $C_{k+1}\#$ and $\mathbf{z}$ emits $C_{k+2}\#$.

After finishing $k = N - 1$, $\mathbf{u}$ has emitted $H\#\bullet\bullet$, $\mathbf{w}$ has emitted $H\#\bullet\bullet q_{\mathrm{acc}}\bullet\bullet\#\bullet$, and $\mathbf{z}$ has emitted $H\#\bullet\bullet q_{\mathrm{acc}}\bullet\bullet\#\bullet\bullet q_{\mathrm{acc}}\bullet\bullet\#$, where $H = \bullet\bullet\hat{}\bullet\bullet\#\bullet\bullet \mathrm{dot}_u(C_0)\#\bullet\bullet\cdots\bullet\bullet \mathrm{dot}_u(C_{N-1})$. Appending the end tile $f$ brings all three strings to the exact common word
$$H\#\bullet\bullet q_{\mathrm{acc}}\bullet\bullet\#\bullet\bullet q_{\mathrm{acc}}\bullet\bullet\#\bullet\bullet\$.$$
Thus $u_I = w_I = z_I$, so `3PCP(u, w, z)` — and therefore also `PCP(u, w)`, `PCP(u, z)`, and `PCP(w, z)` — all answer YES!

### ($\Leftarrow$) Soundness (if `M` does not accept `x`, ALL FOUR problems answer NO)

Assume $M$ does not accept $x$ (so no configuration reachable from $C_0$ contains $q_{\mathrm{acc}}$). Since `3PCP(u, w, z)` implies `PCP(u, w)`, it suffices to show none of `PCP(u, w)`, `PCP(u, z)`, `PCP(w, z)` has a match. Suppose for contradiction that $(\pi_1, \pi_2) \in \{(\mathbf{u}, \mathbf{w}), (\mathbf{u}, \mathbf{z}), (\mathbf{w}, \mathbf{z})\}$ has a shortest match $I = (i_1, \dots, i_m)$. By Lemmas 1–3, $i_1 = 1$, $i_m = f$, $i_r \notin \{1, f\}$ for $1 < r < m$, and stripping the dot-wrapping produces a single word
$$\# D_0 \# D_1 \# \cdots \# D_s \#$$
(followed by $\$$) equal to both the unwrapped $\pi_1(I)$ and $\pi_2(I)$, where $D_0 = C_0$ (and $D_1 = C_1$ if $\pi_2 = \mathbf{z}$).

Notice that **no tile other than $f$** can introduce $q_{\mathrm{acc}}$ in $\pi_2$ unless either: (a) it is a `q_acc` window tile (which already has $q_{\mathrm{acc}}$ in $\pi_1$, and also in $\pi_2$), or (b) it is a non-accepting window tile $(v, \mathrm{step}(v), \mathrm{step}^2(v))$ whose $\pi_2$-string contains $q_{\mathrm{acc}}$.

We prove by strong induction on $k \ge 0$ that as long as $D_k$ is generated by tiles in $\{1, \dots, f-1\}$ (i.e., before tile $f$ is reached in $\pi_1$):
1. $D_k$ is a valid blank-padded configuration of $M$ reachable from $C_0$ in exactly $k$ steps (in particular, $D_k$ starts with $\triangleright_0 \triangleright_1 \triangleright_2$, contains exactly one state symbol $q_k \in Q \setminus \{q_{\mathrm{acc}}\}$, and has no $q_{\mathrm{acc}}$).
2. The trailing $\#$ of $D_k$ in $\pi_1$ produces a valid step to $D_{k+\Delta}$ in $\pi_2$ ($\Delta = 1$ for $(\mathbf{u}, \mathbf{w})$ and $(\mathbf{w}, \mathbf{z})$, $\Delta = 2$ for $(\mathbf{u}, \mathbf{z})$):
   - Every symbol of $D_k$ outside the unique 5-symbol window containing $q_k$ (and, for $(\mathbf{w}, \mathbf{z})$, outside an optional trailing blank $\sqcup$ immediately before $\#$) must be matched by a copy tile (since no `q_acc` tile matches a word without $q_{\mathrm{acc}}$, every non-accepting window tile contains a state symbol, and every `HASH_*` tile only matches $\#$ or — for `HASH_GROW`/`HASH_HALF` on $\mathbf{w}$ — the trailing $\sqcup\#$), copying it verbatim to $D_{k+\Delta}$.
   - The unique state symbol $q_k$ in $D_k$ must be matched by a non-accepting window tile whose $\pi_1$-string $v_1$ matches the 5-symbol window containing $q_k$ in $D_k$ (for $(\mathbf{u}, \mathbf{w})$ and $(\mathbf{u}, \mathbf{z})$, $v_1 = v$ requires $q_k$ at distance $\ge 2$ from $\#$; for $(\mathbf{w}, \mathbf{z})$, $v_1 = \mathrm{step}(v)$ requires $q_k$ at distance $\ge 1$ from $\#$, since a right-move puts the state at index $3$ of $5$ — in either case, if $q_k$ is too close to $\#$, no tile matches, contradiction! Note also that in $(\mathbf{w}, \mathbf{z})$, if $q_k$ sits at distance $1$ from the right $\#$ and moves right onto the blank immediately before $\#$, then $D_{k+1}$ has $0$ trailing blanks after $q_{k+1}$: it is still the exact non-accepting successor configuration up to trailing blanks, and immediately forces a contradiction at step $k + 1$ since no tile matches $q_{k+1}\#$). Its $\pi_2$-string is $\mathrm{step}^\Delta(v_1)$ (for $(\mathbf{u}, \mathbf{w})$: $\mathrm{step}(v)$; for $(\mathbf{u}, \mathbf{z})$: $\mathrm{step}^2(v)$; for $(\mathbf{w}, \mathbf{z})$: $\mathrm{step}(\mathrm{step}(v)) = \mathrm{step}(v_1)$, because $\mathrm{step}$ is deterministic!).
   - At the trailing $\#$ of $D_k$ in $\pi_1$: for $(\mathbf{u}, \mathbf{w})$ and $(\mathbf{u}, \mathbf{z})$, one of `HASH_GROW`, `HASH_HALF`, `HASH_STAY` matches $\#$ and emits $\sqcup\sqcup\#$ (or $\sqcup\#$), $\sqcup\#$, or $\#$, adding $0, 1$, or $2$ trailing blanks before $\#$; for $(\mathbf{w}, \mathbf{z})$, either `HASH_GROW` matches the trailing $\sqcup\#$ and emits $\sqcup\sqcup\#$ (copying that $\sqcup$ verbatim and adding $1$ extra blank), `HASH_HALF` matches the trailing $\sqcup\#$ and emits $\sqcup\#$ (copying that $\sqcup$ verbatim and adding $0$ extra blanks), or `HASH_STAY` matches $\#$ and emits $\#$ (adding $0$ extra blanks). In every case, this preserves the exact configuration up to trailing blanks!
   - Hence $D_{k+\Delta}$ equals the unique deterministic configuration reachable from $C_0$ in $k + \Delta$ steps (up to trailing blanks), and therefore does **not** contain $q_{\mathrm{acc}}$!

The base cases are supplied directly by tile $1$: $D_0 = C_0$ (for all three pairs), plus $D_1 = C_1 = \mathrm{step}(C_0)\sqcup$ (for both $(\mathbf{u}, \mathbf{z})$ and $(\mathbf{w}, \mathbf{z})$, so in $(\mathbf{w}, \mathbf{z})$ the inductive step runs from $k = 1$ onward with $D_0, D_1$ fixed by $w_1, z_1$). Since $M$ never enters $q_{\mathrm{acc}}$, induction shows that **no** block $D_k$ before tile $f$ ever contains $q_{\mathrm{acc}}$. Yet the end tile $f$ starts with $q_{\mathrm{acc}}$ (after removing $\bullet$'s) in $\pi_1$ (for $(\mathbf{u}, \mathbf{w})$ and $(\mathbf{u}, \mathbf{z})$) or in $w_f$ (for $(\mathbf{w}, \mathbf{z})$), so matching tile $f$ requires $q_{\mathrm{acc}}$ to appear in the already-emitted prefix of $\pi_2$ — a contradiction!

Therefore, if $M$ does not accept $x$, none of $\mathrm{PCP}(\mathbf{u}, \mathbf{w})$, $\mathrm{PCP}(\mathbf{u}, \mathbf{z})$, $\mathrm{PCP}(\mathbf{w}, \mathbf{z})$, $\mathrm{3PCP}(\mathbf{u}, \mathbf{w}, \mathbf{z})$ has a match. $\square$

---

## 5. Verification Receipt

Ran `.venv/bin/python -B -W error -u targets/vagvolgyi-1309.0633-3pcs/verify.py` (exit code `0`):
- `HALTING TM 1 PASS: 1061 tiles, exact 3-way match length |I|=64, |u_I|=360`
- `HALTING TM 2 PASS: 1031 tiles, exact 3-way match length |I|=36, |u_I|=228`
- `LOOPING TM 3 PCP(u,w) PASS: depth 35 clean (93 states, 0 matches)`
- `LOOPING TM 3 PCP(u,z) PASS: depth 35 clean (758 states, 0 matches)`
- `LOOPING TM 3 PCP(w,z) PASS: depth 35 clean (117 states, 0 matches)`
- `LOOPING TM 4 PCP(u,w) PASS: depth 25 clean (66 states, 0 matches)`
- `LOOPING TM 4 PCP(u,z) PASS: depth 25 clean (333 states, 0 matches)`
- `LOOPING TM 4 PCP(w,z) PASS: depth 25 clean (72 states, 0 matches)`
- `PASS`
