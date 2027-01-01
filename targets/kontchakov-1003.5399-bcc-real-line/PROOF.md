# $\mathsf{PSPACE}$-Completeness of $\mathrm{Sat}(\mathcal{B}cc, \mathrm{RC}(\mathbb{R}))$

- **Target:** [TARGET.md](TARGET.md) — R. Kontchakov, I. Pratt-Hartmann, F. Wolter, and M. Zakharyaschev, *"Spatial logics with connectedness predicates"*, *Logical Methods in Computer Science* **6**(3:7), 2010 (`arXiv:1003.5399v3`, `doi:10.2168/LMCS-6(3:7)2010`; `LMCS-connect-6.tex` L4208–4211, `cor:hisLastBow` L4408–4410, `table:theBigBoard` L4471).
- **Answer:** **$\mathrm{Sat}(\mathcal{B}cc, \mathrm{RC}(\mathbb{R}))$ is $\mathsf{PSPACE}$-complete** (with the standard binary encoding of component bounds $k \ge 1$ in $c^{\le k}$), matching the $\mathsf{PSPACE}$ upper bound of Theorem `thm:R:PSpace` (`LMCS-connect-6.tex` L4213).
- **Scope and disclaimer:** Complete, self-contained logspace/polynomial-time many-one reduction from $\mathrm{TQBF}$ covering $\mathrm{Sat}(\mathcal{B}cc, \mathrm{RC}(\mathbb{R}))$ strictly with binary-encoded $c^{\le k}$. Does **not** address $\mathcal{RCC}\text{-}8c$, $\mathcal{RCC}\text{-}8cc$, higher dimensions $\mathbb{R}^n$ ($n \ge 2$), or unary encoding of $c^{\le k}$. **Not** externally peer-reviewed, **not** published, and **not** formalized in Lean 4.

---

## 1. Syntax, Semantics, and Main Theorem

Recall the exact definitions from `arXiv:1003.5399v3` (`LMCS-connect-6.tex`):
- **Domain $\mathrm{RC}(\mathbb{R})$ (`L308–312, L379, L4040`):** The Boolean algebra of all regular closed subsets of $\mathbb{R}$ (subsets equal to the closure of their interior, including unbounded sets such as $\mathbb{R}$ and half-lines), with operations $X + Y = X \cup Y$, $X \cdot Y = \overline{\mathrm{int}(X \cap Y)}$, $-X = \overline{\mathbb{R} \setminus X}$, $\mathbf{0} = \emptyset$, and $\mathbf{1} = \mathbb{R}$. A nonempty regular closed subset of $\mathbb{R}$ is connected iff it is a non-degenerate closed interval (possibly unbounded).
- **Syntax and binary encoding of $\mathcal{B}cc$ (`L1235–1245, L1250–1258, L4183–4197`):** Terms are built from region variables and constants $\mathbf{0}, \mathbf{1}$ using $+, \cdot, -$. Formulas are built from equations $\tau_1 = \tau_2$ and component-count atoms $c^{\le k}(\tau)$ ($k \ge 1$) using $\wedge, \vee, \neg$. Verbatim (`L1235–1237`):
  > *"The predicate $c$ can be generalized in the following way. Let $c^{\leq k}$ be a unary predicate, where $k \geq 1$ is represented in binary."*
  Semantics (`L1251–1252`): $\mathfrak{M} \models c^{\le k}(\tau)$ iff $\tau^{\mathfrak{M}}$ has at most $k$ connected components in $\mathbb{R}$ (so $\emptyset$ has $0 \le k$ components). We use the standard abbreviations $\tau_1 \neq \tau_2 := \neg(\tau_1 = \tau_2)$, $c^{\ge k+1}(\tau) := \neg c^{\le k}(\tau)$, $c^{=1}(\tau) := c^{\le 1}(\tau) \wedge (\tau \neq \mathbf{0})$, $c^{=k}(\tau) := c^{\le k}(\tau) \wedge c^{\ge k}(\tau)$ (for $k \ge 2$), and $\tau_1 \oplus \tau_2 := (\tau_1 \cdot -\tau_2) + (-\tau_1 \cdot \tau_2)$. Every predicate $c^{\le K}$ constructed below has $K \ge 1$.

> **Theorem.** *$\mathrm{Sat}(\mathcal{B}cc, \mathrm{RC}(\mathbb{R}))$ is $\mathsf{PSPACE}$-complete.*

Membership in $\mathsf{PSPACE}$ is already proved in `arXiv:1003.5399v3` (`LMCS-connect-6.tex` L4213, Theorem `thm:R:PSpace`, and L4408–4410, Corollary `cor:hisLastBow`). To prove $\mathsf{PSPACE}$-hardness, we reduce from $\mathrm{TQBF}$. Given any prenex quantified Boolean formula $Q_1 z_1 \cdots Q_m z_m\, \theta$, padding with dummy unused variables in linear time produces an equivalent strictly alternating formula ($k \ge 1$):
$$\Psi = \forall x_1 \exists y_1 \forall x_2 \exists y_2 \cdots \forall x_k \exists y_k \; \theta(x_1, y_1, \dots, x_k, y_k),$$
where $\theta$ is a Boolean formula (represented with connectives $+, \cdot, -$, constants $\mathbf{0}, \mathbf{1}$, and variables $x_1, \dots, x_k, y_1, \dots, y_k$). We construct in polynomial time a $\mathcal{B}cc$-formula $\varphi_\Psi$ of size $O(k^2 + |\theta|)$ using $11k + 8$ region variables such that $\varphi_\Psi$ is satisfiable over $\mathrm{RC}(\mathbb{R})$ iff $\Psi$ is true.

---

## 2. Recursive Padded Snake $P_k \subseteq \{0, 1\}^{4k+3}$

Define sequences of binary tuples $S_m \subseteq \{0, 1\}^{4m+1}$ recursively for $m \ge 0$:
- $S_0 := \bigl((0),\; (1)\bigr)$ (so $\mathrm{start}(S_0) = (0)$, $\mathrm{end}(S_0) = (1)$, $|S_0| = 2$).
- For $m \ge 1$, letting $e := \mathrm{end}(S_{m-1})$, define $S_m$ as the concatenation
  $$S_m := (S_{m-1}, 0000) \;\cdot\; \bigl((e, 0001),\; (e, 0011),\; (e, 0111)\bigr) \;\cdot\; (\mathrm{rev}(S_{m-1}), 1111),$$
  where $(A, w)$ appends the 4-bit block $w$ to every tuple of $A$ and $\mathrm{rev}(S_{m-1})$ reverses the order of $S_{m-1}$.

For $k \ge 1$, pad $S_k$ with two endpoint coordinates $(s_{\mathrm{pad}}, e_{\mathrm{pad}})$ to obtain $P_k \subseteq \{0, 1\}^p$ with $p := 4k + 3$:
$$P_k := \bigl(\mathrm{start}(S_k), 1, 0\bigr) \;\cdot\; (S_k, 0, 0) \;\cdot\; \bigl(\mathrm{end}(S_k), 0, 1\bigr).$$
Order the $p$ coordinates as $(x_0, \mathbf{b}_1, \dots, \mathbf{b}_k, s_{\mathrm{pad}}, e_{\mathrm{pad}})$, where each 4-bit block is $\mathbf{b}_j = (u_j, v_j, w_j, z_j)$. Write $d_H(\cdot, \cdot)$ for Hamming distance on $\{0, 1\}^p$.

**Lemma 1 (Induced Path and Exact Flip Counts).** *For every integer $k \ge 1$:*
1. *$|S_m| = 5 \cdot 2^m - 3$ for all $m \ge 0$, and $N := |P_k| = 5 \cdot 2^k - 1$.*
2. *$\mathrm{start}(S_m) = (0, 0000^m)$ for all $m \ge 0$, and $\mathrm{end}(S_m) = (0, 0000^{m-1}, 1111)$ for all $m \ge 1$.*
3. *$P_k = (P_k[0], \dots, P_k[N - 1])$ is an induced path (snake-in-the-box) in the hypercube $\{0, 1\}^p$: $d_H(P_k[t], P_k[t']) = 1$ if $|t - t'| = 1$, and $d_H(P_k[t], P_k[t']) \ge 2$ if $|t - t'| \ge 2$.*
4. *For each coordinate $r \in \{x_0, u_j, v_j, w_j, z_j, s_{\mathrm{pad}}, e_{\mathrm{pad}}\}$ and the parity bit $b := \bigoplus_r r$ (sum mod $2$ of all $p$ snake coordinates), define $\mathrm{flip}_k(r) := |\{t \in \{0, \dots, N - 2\} : r(P_k[t]) \neq r(P_k[t + 1])\}|$. Then:*
   - *$\mathrm{flip}_k(x_0) = 2^k$,*
   - *$\mathrm{flip}_k(u_j) = \mathrm{flip}_k(v_j) = \mathrm{flip}_k(w_j) = \mathrm{flip}_k(z_j) = 2^{k-j}$ for $1 \le j \le k$,*
   - *$\mathrm{flip}_k(s_{\mathrm{pad}}) = \mathrm{flip}_k(e_{\mathrm{pad}}) = 1$,*
   - *$\mathrm{flip}_k(b) = N - 1 = 5 \cdot 2^k - 2$.*

   *Moreover, $K_r := \frac{1}{2}\bigl(r(P_k[0]) + r(P_k[N - 1]) + \mathrm{flip}_k(r)\bigr)$ is a positive integer for every $r \in \{x_0, u_j, v_j, w_j, z_j, b\}$: specifically, $K_{x_0} = 2^{k-1}$, $K_{u_j} = K_{v_j} = K_{w_j} = K_{z_j} = 2^{k-j-1}$ ($1 \le j < k$), $K_{u_k} = K_{v_k} = K_{w_k} = K_{z_k} = 1$, and $K_b = 5 \cdot 2^{k-1}$.*

*Proof.*
1. $|S_0| = 2 = 5 \cdot 2^0 - 3$, and $|S_m| = 2|S_{m-1}| + 3 = 5 \cdot 2^m - 3$, giving $|P_k| = |S_k| + 2 = 5 \cdot 2^k - 1$.
2. For $m \ge 1$, $\mathrm{start}(S_m) = (\mathrm{start}(S_{m-1}), 0000)$ and $\mathrm{end}(S_m) = (\mathrm{start}(S_{m-1}), 1111)$; induction yields (2).
3. We prove by induction on $m$ that $S_m$ is an induced path in $\{0, 1\}^{4m+1}$. The base $S_0 = ((0), (1))$ is immediate. In $S_m$, consecutive tuples differ in exactly one coordinate (the transition $(e, 0000) \to (e, 0001) \to (e, 0011) \to (e, 0111) \to (e, 1111)$ flips one bit of $\mathbf{b}_m$ at a time, and both halves inherit unit steps from $S_{m-1}$). For non-consecutive pairs: pairs inside $(S_{m-1}, 0000)$ or inside $(\mathrm{rev}(S_{m-1}), 1111)$ inherit $d_H \ge 2$; pairs between those two halves differ on all 4 bits of $\mathbf{b}_m$ ($d_H \ge 4$); the three bridge tuples $(e, 0001), (e, 0011), (e, 0111)$ have non-consecutive distance $2$; and for any $a' \in S_{m-1}$, $d_H((e, 0001), (a', 0000)) = d_H(e, a') + 1 \ge 2$ when $a' \neq e$, $d_H((e, 0001), (a', 1111)) \ge 3$, $d_H((e, 0011), (a', \beta)) \ge 2$ for $\beta \in \{0000, 1111\}$, and symmetrically for $(e, 0111)$. Finally, appending $(1, 0)$ to $\mathrm{start}(S_k)$ and $(0, 1)$ to $\mathrm{end}(S_k)$ increases distances to $(S_k, 0, 0)$ by $1$ (leaving only the adjacent endpoint at distance $1$) and yields $d_H(P_k[0], P_k[N - 1]) = 6 \ge 2$.
4. In $S_m$, doubling duplicates every flip of $S_{m-1}$ and each bit of $\mathbf{b}_m$ flips exactly once across the bridge $0000 \to 0001 \to 0011 \to 0111 \to 1111$ (yielding $\mathrm{flip}_k(x_0) = 2^k$ and $\mathrm{flip}_k(u_j) = \dots = \mathrm{flip}_k(z_j) = 2^{k-j}$); padding adds one flip each to $s_{\mathrm{pad}}$ and $e_{\mathrm{pad}}$. Because every consecutive step flips exactly one coordinate, $b$ flips on every step, giving $\mathrm{flip}_k(b) = N - 1 = 5 \cdot 2^k - 2$. At the endpoints, $P_k[0] = (0, 0000^k, 1, 0)$ has weight $1$ ($b = 1$) and $P_k[N - 1] = (0, 0000^{k-1}, 1111, 0, 1)$ has weight $5$ ($b = 1$), yielding every listed $K_r \ge 1$. $\square$

---

## 3. Construction of the $\mathcal{B}cc$-Formula $\varphi_\Psi$

The formula $\varphi_\Psi$ uses $11k + 8$ region variables:
- $p = 4k + 3$ snake variables $r_0, \dots, r_{p-1}$ enumerating $(x_0, \mathbf{b}_1, \dots, \mathbf{b}_k, s_{\mathrm{pad}}, e_{\mathrm{pad}})$ with $r_0 = x_0$;
- $p = 4k + 3$ parity-chain Tseitin variables $p_0, \dots, p_{p-1}$ (abbreviate $b := p_{p-1}$);
- $2k + 2$ prefix/endpoint Tseitin variables $\mathrm{pref}_0, \dots, \mathrm{pref}_k$ and $e_0, \dots, e_k$;
- $k$ quantifier variables $y_1, \dots, y_k$.

Write $\mathrm{in\_core} := (-s_{\mathrm{pad}}) \cdot (-e_{\mathrm{pad}})$, $[\mathbf{b}_j = \alpha]$ for the 4-literal conjunction fixing $\mathbf{b}_j = \alpha \in \{0, 1\}^4$, $B_j^{\mathrm{end}} := [\mathbf{b}_j = 0000] + [\mathbf{b}_j = 1111]$, and $B_j^{\mathrm{br}} := [\mathbf{b}_j = 0001] + [\mathbf{b}_j = 0111]$. Define $\varphi_\Psi$ as the conjunction of the following six groups:

1. **Tseitin definitions:**
   - $p_0 \oplus x_0 = \mathbf{0}$, and $p_\ell \oplus (p_{\ell-1} \oplus r_\ell) = \mathbf{0}$ for $\ell = 1, \dots, p - 1$;
   - $\mathrm{pref}_0 \oplus (-x_0) = \mathbf{0}$ and $e_0 \oplus x_0 = \mathbf{0}$;
   - $\mathrm{pref}_j \oplus (\mathrm{pref}_{j-1} \cdot [\mathbf{b}_j = 0000]) = \mathbf{0}$ and $e_j \oplus (\mathrm{pref}_{j-1} \cdot [\mathbf{b}_j = 1111]) = \mathbf{0}$ for $j = 1, \dots, k$.
2. **Snake membership ($\sigma = \mathbf{0}$):**
   - $s_{\mathrm{pad}} \cdot e_{\mathrm{pad}} = \mathbf{0}$, $\; s_{\mathrm{pad}} \cdot (-\mathrm{pref}_k) = \mathbf{0}$, $\; e_{\mathrm{pad}} \cdot (-e_k) = \mathbf{0}$;
   - for each $j = 1, \dots, k$:
     $$\mathrm{in\_core} \cdot -\Bigl(B_j^{\mathrm{end}} + e_{j-1} \cdot \bigl([\mathbf{b}_j = 0001] + [\mathbf{b}_j = 0011] + [\mathbf{b}_j = 0111]\bigr)\Bigr) = \mathbf{0}.$$
3. **Endpoint pinning:** For each $e \in \{s_{\mathrm{pad}}, e_{\mathrm{pad}}\}$,
   $$(e \neq \mathbf{0}) \;\wedge\; c^{\le 1}(e) \;\wedge\; c^{\le 1}(-e).$$
4. **Exact component counts:** $c^{=K_r}(r)$ for every $r \in \{x_0, u_j, v_j, w_j, z_j, b\}$ ($1 \le j \le k$).
5. **Skolem constancy constraints ($i = 1, \dots, k$):** Set
   $$I_i := \mathrm{in\_core} \cdot \prod_{j=k-i+1}^{k} B_j^{\mathrm{end}}, \qquad R_i := \mathrm{in\_core} \cdot B_{k-i+1}^{\mathrm{br}} \cdot \prod_{j=k-i+2}^{k} B_j^{\mathrm{end}}, \qquad L_i := s_{\mathrm{pad}} + e_{\mathrm{pad}} + \sum_{j=k-i+2}^{k} B_j^{\mathrm{br}}$$
   (with empty product $\mathbf{1}$ and empty sum $\mathbf{0}$ when $i = 1$), and assert
   $$c^{\le 2^i}\bigl(L_i + (y_i \cdot I_i)\bigr) \;\wedge\; c^{\le 2^i}\bigl(R_i + (y_i \cdot I_i)\bigr).$$
6. **Leaf matrix constraint:** $I_k \cdot -\theta(u_k, y_1, u_{k-1}, y_2, \dots, u_1, y_k) = \mathbf{0}$ (substituting $x_i \mapsto u_{k+1-i}$).

**Polynomial size and logspace constructibility.** Every Tseitin equation nests $\oplus$ to depth at most $2$ (constant size), so group (1) has size $O(k)$. Groups (2)–(4) have $O(k)$ conjuncts, each with terms of size $O(1)$ and binary bounds $K_r \le 5 \cdot 2^{k-1}$ of at most $k + 3$ bits, giving size $O(k^2)$. Group (5) has $2k$ conjuncts, each with terms of size $O(k)$ and binary bounds $2^i$ of at most $k + 1$ bits, giving size $O(k^2)$. Group (6) substitutes single variables into $\theta$ and multiplies by $I_k$ (size $O(k)$), giving size $O(k + |\theta|)$. Thus $|\varphi_\Psi| = O(k^2 + |\theta|)$, and $\varphi_\Psi$ is clearly computable in polynomial time (in fact logarithmic space).

---

## 4. Block Structure, Soundness, and Completeness

**Lemma 2 (Block Structure of $L_i, R_i, I_i$ on $P_k$).** *For every $k \ge 1$ and every $i \in \{1, \dots, k\}$:*
1. *The terms $L_i, R_i, I_i$ are pairwise disjoint on $P_k$.*
2. *Along $P_k[0], \dots, P_k[N - 1]$, the maximal contiguous runs of $I_i$ are $2^i$ copies $I_{i,1}, \dots, I_{i,2^i}$ of $S_{k-i}$ or $\mathrm{rev}(S_{k-i})$, indexed bijectively by $(u_k, \dots, u_{k-i+1}) \in \{0, 1\}^i$ (constant throughout each $I_{i,m}$). Every vertex of $L_i$ and every vertex of $R_i$ forms a singleton run. Writing $\cdot$ for a spacer vertex (having $\mathbf{b}_j = 0011$ for some $j \ge k - i + 1$, lying in none of $L_i, R_i, I_i$), the compressed sequence of labels in $\{L_i, I_i, R_i, \cdot\}$ along $P_k$ is exactly:*
   $$L_1\, I_1\, R_1 \;\cdot\; R_2\, I_2\, L_2 \;\cdot\; L_3\, I_3\, R_3 \;\cdot\; R_4\, I_4\, L_4 \;\cdots\; L_{2^i-1}\, I_{2^i-1}\, R_{2^i-1} \;\cdot\; R_{2^i}\, I_{2^i}\, L_{2^i}$$
   *(with $L_m, R_m$ denoting the unique vertices of $L_i, R_i$ flanking $I_{i,m}$).*
3. *In particular, $I_k$ consists of the $2^k$ leaf pairs (copies of $S_0$), one for each $(u_k, \dots, u_1) \in \{0, 1\}^k$.*

*Proof.*
1. For any vertex of $P_k$ with `in_core` $= 1$, at most one block $\mathbf{b}_j$ can lie outside $\{0000, 1111\}$: if $\mathbf{b}_j \in \{0001, 0011, 0111\}$, then in $S_k$ we must have $e_{j-1} = 1$, forcing $\mathbf{b}_1 = \dots = \mathbf{b}_{j-2} = 0000$ (and $\mathbf{b}_{j-1} = 1111$ when $j \ge 2$), while no higher block $\mathbf{b}_{j'}$ ($j' > j$) can satisfy $e_{j'-1} = 1$ (since $e_{j'-1} = 1$ requires $\mathbf{b}_j = 0000$). Moreover, $s_{\mathrm{pad}} + e_{\mathrm{pad}} = 1$ forces `in_core` $= 0$. Hence $L_i, R_i, I_i$ are pairwise disjoint on $P_k$.
2. Fix $i \ge 1$ and induct on $k \ge i$ (equivalently, induct on $i \ge 1$ simultaneously for all $k \ge i$):
   - **Base $i = 1$ (any $k \ge 1$):** Here $I_1 = \mathrm{in\_core} \cdot B_k^{\mathrm{end}}$, $R_1 = \mathrm{in\_core} \cdot B_k^{\mathrm{br}}$, and $L_1 = s_{\mathrm{pad}} + e_{\mathrm{pad}}$. Along $P_k = (\mathrm{start}(S_k), 1, 0) \cdot (S_{k-1}, 0000, 0, 0) \cdot (e, 0001, 0, 0) \cdot (e, 0011, 0, 0) \cdot (e, 0111, 0, 0) \cdot (\mathrm{rev}(S_{k-1}), 1111, 0, 0) \cdot (\mathrm{end}(S_k), 0, 1)$, the label sequence compresses directly to $L_1\, I_1\, R_1 \cdot R_2\, I_2\, L_2$, with $I_{1,1}$ carrying $u_k = 0$ and $I_{1,2}$ carrying $u_k = 1$, and spacer $(e, 0011, 0, 0)$ having $\mathbf{b}_k = 0011$.
   - **Step $i - 1 \to i$ (for any $k \ge i \ge 2$):** Apply the IH to $(i - 1, k - 1)$ on $P_{k-1}$, obtaining the compressed sequence $L'_1\, I'_1\, R'_1 \cdots R'_{2^{i-1}}\, I'_{2^{i-1}}\, L'_{2^{i-1}}$ (with $2^{i-1}$ even and $I'_m$ indexed bijectively by $(u_{k-1}, \dots, u_{k-i+1}) \in \{0, 1\}^{i-1}$, since $(k - 1) - (i - 1) + 1 = k - i + 1$). In $P_k$, the first segment $(\mathrm{start}(S_k), 1, 0) \cdot (S_{k-1}, 0000, 0, 0) \cdot (e, 0001, 0, 0)$ matches $P_{k-1}$ with $s_{\mathrm{pad}}$ staying in $L_i$, $e_{\mathrm{pad}}$ replaced by $(e, 0001, 0, 0) \in B_k^{\mathrm{br}} \subseteq L_i$, and $B_k^{\mathrm{end}} = 1$ throughout $(S_{k-1}, 0000, 0, 0)$ (all having $u_k = 0$); the middle vertex $(e, 0011, 0, 0)$ is a spacer $\cdot$ (having $\mathbf{b}_k = 0011$); and the final segment $(e, 0111, 0, 0) \cdot (\mathrm{rev}(S_{k-1}), 1111, 0, 0) \cdot (\mathrm{end}(S_k), 0, 1)$ matches $\mathrm{rev}(P_{k-1})$ with $e_{\mathrm{pad}}$ replaced by $(e, 0111, 0, 0) \in L_i$, $s_{\mathrm{pad}}$ replaced by $e_{\mathrm{pad}} \in L_i$, and $B_k^{\mathrm{end}} = 1$ throughout $(\mathrm{rev}(S_{k-1}), 1111, 0, 0)$ (all having $u_k = 1$). Because $2^{i-1}$ is even, reversing the sequence starts with $L'_{2^{i-1}}\, I'_{2^{i-1}}\, R'_{2^{i-1}}$ and ends with $R'_1\, I'_1\, L'_1$, producing the exact alternating pattern of length $2^i$.
3. Immediate from (2) at $i = k$, since $S_0$ has length $2$ and $k - k + 1 = 1$. $\square$

### Soundness ($\varphi_\Psi$ satisfiable $\implies \Psi$ true)

Let $\mathfrak{M}$ be any model of $\varphi_\Psi$ over $\mathrm{RC}(\mathbb{R})$.

1. **Finite snake partition.** Each $r \in \{x_0, u_j, v_j, w_j, z_j, b\}$ satisfies $c^{\le K_r}(r)$ (group (4)) and each $r \in \{s_{\mathrm{pad}}, e_{\mathrm{pad}}\}$ satisfies $c^{\le 1}(r)$ (group (3)), so every $r \in \{x_0, u_j, v_j, w_j, z_j, s_{\mathrm{pad}}, e_{\mathrm{pad}}, b\}$ satisfies a finite component bound $c^{\le K}(r)$ with $K \ge 1$. Because every connected component of a regular closed subset of $\mathbb{R}$ is a non-degenerate closed interval (at most $2$ boundary points), $B := \bigcup_r \partial(r^{\mathfrak{M}})$ is finite. Write $\mathbb{R} \setminus B = O_0 \cup O_1 \cup \dots \cup O_{L-1}$ as the ordered union of disjoint open intervals $O_0 = (-\infty, \alpha_1)$, $O_t = (\alpha_t, \alpha_{t+1})$ ($1 \le t \le L - 2$), and $O_{L-1} = (\alpha_{L-1}, +\infty)$. Each $O_t$ is connected and disjoint from $\partial(r^{\mathfrak{M}})$, so either $O_t \subseteq \mathrm{int}(r^{\mathfrak{M}})$ (set $r(a_t) := 1$) or $O_t \cap r^{\mathfrak{M}} = \emptyset$ (set $r(a_t) := 0$). This defines tuples $a_0, \dots, a_{L-1} \in \{0, 1\}^p$ (plus values $b(a_t) \in \{0, 1\}$).

   For consecutive intervals, $a_t \neq a_{t+1}$ (taking $b$ together with the $p$ snake variables; and step (2) shows $b(a_t)$ is determined by $a_t$): indeed, if every $r \in \{x_0, u_j, v_j, w_j, z_j, s_{\mathrm{pad}}, e_{\mathrm{pad}}, b\}$ agreed on $O_t$ and $O_{t+1}$, then for each $r$ either both $O_t, O_{t+1} \subseteq \mathrm{int}(r^{\mathfrak{M}})$ (forcing $\alpha_{t+1} \in \mathrm{int}(r^{\mathfrak{M}})$ because $r^{\mathfrak{M}}$ is closed and contains $(\alpha_t, \alpha_{t+2}) \setminus \{\alpha_{t+1}\}$) or both $O_t, O_{t+1}$ miss $r^{\mathfrak{M}}$ (forcing $\alpha_{t+1} \notin r^{\mathfrak{M}}$ by regularity $r^{\mathfrak{M}} = \overline{\mathrm{int}(r^{\mathfrak{M}})}$), contradicting $\alpha_{t+1} \in B$. Because $s_{\mathrm{pad}}$ and $e_{\mathrm{pad}}$ are disjoint and nonempty, $L \ge 2$. Moreover, for every Boolean term $\tau$ built from these variables (and Tseitin variables, which satisfy equations below), regular-closed operations agree with pointwise Boolean evaluation on every open $O_t$, and removing the finite set $B$ cannot alter the closure of an open set; hence $\tau^{\mathfrak{M}} = \bigcup\{\overline{O_t} : \tau(a_t) = 1\}$.

2. **Tseitin definitions and snake membership.** Group (1) enforces $p_\ell^{\mathfrak{M}} = (p_{\ell-1} \oplus r_\ell)^{\mathfrak{M}}$, $\mathrm{pref}_j^{\mathfrak{M}} = (\mathrm{pref}_{j-1} \cdot [\mathbf{b}_j = 0000])^{\mathfrak{M}}$, and $e_j^{\mathfrak{M}} = (\mathrm{pref}_{j-1} \cdot [\mathbf{b}_j = 1111])^{\mathfrak{M}}$ in $\mathrm{RC}(\mathbb{R})$, so these variables introduce no boundary points outside $B$ and take their exact pointwise values on every $O_t$.

   We verify that an assignment $a \in \{0, 1\}^p$ (completed uniquely by group (1)) satisfies group (2) iff $a \in P_k$. First, by induction on $j = 0, \dots, k$, we show: if `in_core` $= 1$ and group (2) holds at $a$, then $(x_0, \mathbf{b}_1, \dots, \mathbf{b}_j) \in S_j$, $\mathrm{pref}_j(a) = 1 \iff (x_0, \dots, \mathbf{b}_j) = \mathrm{start}(S_j)$, and $e_j(a) = 1 \iff (x_0, \dots, \mathbf{b}_j) = \mathrm{end}(S_j)$. Base $j = 0$ is immediate from $(x_0) \in S_0 = \{(0), (1)\}$, $\mathrm{pref}_0 = \neg x_0$, and $e_0 = x_0$. For $j - 1 \to j$, the core conjunct forces either $\mathbf{b}_j \in \{0000, 1111\}$ (placing $(x_0, \dots, \mathbf{b}_j)$ in $(S_{j-1}, 0000) \cup (\mathrm{rev}(S_{j-1}), 1111) \subseteq S_j$) or $e_{j-1}(a) = 1$ and $\mathbf{b}_j \in \{0001, 0011, 0111\}$ (placing it on the bridge of $S_j$ by IH); and the Tseitin equations for $\mathrm{pref}_j, e_j$ match Lemma 1(2). Now handle $(s_{\mathrm{pad}}, e_{\mathrm{pad}})$: if `in_core` $= 1$ then $a \in (S_k, 0, 0)$; if $s_{\mathrm{pad}} = 1$ then $e_{\mathrm{pad}} = 0$ and $\mathrm{pref}_k = 1$, forcing $a = (\mathrm{start}(S_k), 1, 0) = P_k[0]$; if $e_{\mathrm{pad}} = 1$ then $s_{\mathrm{pad}} = 0$ and $e_k = 1$, forcing $a = (\mathrm{end}(S_k), 0, 1) = P_k[N - 1]$. Conversely, every tuple of $P_k$ satisfies group (2). Because each $O_t$ is nonempty open, $a_t \in P_k$ for all $t = 0, \dots, L - 1$.

3. **Endpoint pinning.** In $P_k$, $s_{\mathrm{pad}}$ holds solely at $P_k[0]$. Since $a_t \neq a_{t+1}$, no two adjacent intervals $O_t, O_{t+1}$ both satisfy $s_{\mathrm{pad}}$. Thus $s_{\mathrm{pad}} \neq \mathbf{0}$ and $c^{\le 1}(s_{\mathrm{pad}})$ force $s_{\mathrm{pad}}(a_t) = 1$ for a unique index $t^*$. Moreover, $e_{\mathrm{pad}} \neq \mathbf{0}$ and $s_{\mathrm{pad}} \cdot e_{\mathrm{pad}} = \mathbf{0}$ imply some $O_{t'} \neq O_{t^*}$ satisfies $-s_{\mathrm{pad}}$. If $0 < t^* < L - 1$, then $O_0$ and $O_{L-1}$ both satisfy $-s_{\mathrm{pad}}$ and are separated by the open interval $O_{t^*}$ (disjoint from $(-s_{\mathrm{pad}})^{\mathfrak{M}}$), forcing $c(-s_{\mathrm{pad}}) \ge 2$ and contradicting $c^{\le 1}(-s_{\mathrm{pad}})$. Hence $t^* \in \{0, L - 1\}$. Symmetrically, $e_{\mathrm{pad}}$ holds at a unique endpoint in $\{0, L - 1\}$, distinct from $t^*$. Applying the auto-homeomorphism $x \mapsto -x$ of $\mathbb{R}$ if needed (preserving $\mathrm{RC}(\mathbb{R})$ and component counts), we have $a_0 = P_k[0]$ and $a_{L-1} = P_k[N - 1]$, and hence $T(s_{\mathrm{pad}}) = T(e_{\mathrm{pad}}) = 1$, where $T(\tau) := |\{t \in \{0, \dots, L - 2\} : \tau(a_t) \neq \tau(a_{t+1})\}|$.

4. **Chord elimination and unique walk.** For any term $\tau$ in the snake variables, $\tau^{\mathfrak{M}} = \bigcup\{\overline{O_t} : \tau(a_t) = 1\}$ has connected components in bijection with maximal contiguous runs of `1`s in $(\tau(a_0), \dots, \tau(a_{L-1}))$. Counting left and right endpoints of these runs gives the exact identity $2 c(\tau^{\mathfrak{M}}) = \tau(a_0) + \tau(a_{L-1}) + T(\tau)$. Since $a_0 = P_k[0]$ and $a_{L-1} = P_k[N - 1]$, group (4) and Lemma 1(4) enforce $T(r) = \mathrm{flip}_k(r)$ for every $r \in \{x_0, u_j, v_j, w_j, z_j, b\}$; together with $T(s_{\mathrm{pad}}) = T(e_{\mathrm{pad}}) = 1$,
   $$\sum_{t=0}^{L-2} \Bigl(d_H(a_t, a_{t+1}) - \bigl(b(a_t) \oplus b(a_{t+1})\bigr)\Bigr) = \sum_{r \in \text{snake}} \mathrm{flip}_k(r) - \mathrm{flip}_k(b) = 0.$$
   Because $a_t \neq a_{t+1}$, each term has $d_H(a_t, a_{t+1}) \ge 1$: it equals $0$ if $d_H(a_t, a_{t+1}) = 1$ (since $b(a_t) \oplus b(a_{t+1}) = 1$) and is at least $2 - 1 = 1$ if $d_H(a_t, a_{t+1}) \ge 2$. Therefore $d_H(a_t, a_{t+1}) = 1$ for every $t = 0, \dots, L - 2$, and $L - 1 = T(b) = \mathrm{flip}_k(b) = N - 1$, so $L = N$. By Lemma 1(3), $(a_0, \dots, a_{N-1})$ is a walk of length $N - 1$ in the path graph $P_k$ from $P_k[0]$ to $P_k[N - 1]$, forcing $a_t = P_k[t]$ for all $t = 0, \dots, N - 1$.

5. **Skolem constancy (arbitrary $y_i^{\mathfrak{M}} \in \mathrm{RC}(\mathbb{R})$, without assuming finite $\partial y_i^{\mathfrak{M}}$).** Fix $i \in \{1, \dots, k\}$. By Lemma 2, $I_i^{\mathfrak{M}}$ is the disjoint union of $2^i$ non-degenerate closed intervals $\overline{I_m^\circ}$ ($m = 1, \dots, 2^i$, where $I_m^\circ := \mathrm{int}(I_{i,m}^{\mathfrak{M}})$), each flanked on its two sides by the closed intervals $L_m \subseteq L_i^{\mathfrak{M}}$ and $R_m \subseteq R_i^{\mathfrak{M}}$ (with $L_m$ on the left and $R_m$ on the right for odd $m$, and $R_m$ on the left and $L_m$ on the right for even $m$), and $I_m^\circ \cap (L_m \cup R_m) = \emptyset$. For each $m$,
   $$(y_i \cdot I_i)^{\mathfrak{M}} \cap \overline{I_m^\circ} = \overline{\mathrm{int}(y_i^{\mathfrak{M}}) \cap I_m^\circ} \subseteq y_i^{\mathfrak{M}} \cap \overline{I_m^\circ}.$$
   Write $Y_m := \overline{\mathrm{int}(y_i^{\mathfrak{M}}) \cap I_m^\circ}$, $A_m := L_m \cup Y_m$, and $B_m := R_m \cup Y_m$. By the alternating pattern $L_1\, I_1\, R_1 \cdot R_2\, I_2\, L_2 \cdot L_3\, I_3\, R_3 \cdots$ of Lemma 2, any two distinct sets $A_m, A_{m'}$ are strictly separated by at least one non-degenerate open interval (either a spacer $\cdot$ or an $R$-interval) disjoint from $(L_i + (y_i \cdot I_i))^{\mathfrak{M}} = \bigcup_{m=1}^{2^i} A_m$. Because each $A_m \supseteq L_m$ is nonempty, $c^{\le 2^i}(L_i + (y_i \cdot I_i))$ forces every $A_m$ to be connected. Symmetrically, any two distinct $B_m, B_{m'}$ are strictly separated by at least one non-degenerate open interval (either a spacer $\cdot$ or an $L$-interval), so $c^{\le 2^i}(R_i + (y_i \cdot I_i))$ forces every $B_m$ to be connected.

   Now suppose for contradiction that for some $m$, $I_m^\circ \not\subseteq \mathrm{int}(y_i^{\mathfrak{M}})$ and $I_m^\circ \cap y_i^{\mathfrak{M}} \neq \emptyset$. Because $I_m^\circ$ is open, $I_m^\circ \subseteq y_i^{\mathfrak{M}}$ would imply $I_m^\circ \subseteq \mathrm{int}(y_i^{\mathfrak{M}})$; hence there exists $v \in I_m^\circ \setminus y_i^{\mathfrak{M}}$. Because $y_i^{\mathfrak{M}} = \overline{\mathrm{int}(y_i^{\mathfrak{M}})}$ and $I_m^\circ$ is an open set meeting $y_i^{\mathfrak{M}}$, there exists $u \in I_m^\circ \cap \mathrm{int}(y_i^{\mathfrak{M}})$. Then $u \in Y_m \subseteq A_m \cap B_m$, whereas $v \notin y_i^{\mathfrak{M}}$ and $I_m^\circ \cap (L_m \cup R_m) = \emptyset$ imply $v \notin A_m \cup B_m$. Since $u, v \in I_m^\circ$ with $u \neq v$:
   - if $m$ is odd ($L_m$ on the left, $R_m$ on the right), then $v < u$ disconnects $A_m$ (separating $L_m$ from $u$), while $u < v$ disconnects $B_m$ (separating $u$ from $R_m$);
   - if $m$ is even ($R_m$ on the left, $L_m$ on the right), the roles swap: $v < u$ disconnects $B_m$ and $u < v$ disconnects $A_m$.

   Contradiction in every case. Hence for each $i \in \{1, \dots, k\}$ and each prefix $\vec{x}_{\le i} = (x_1, \dots, x_i) \in \{0, 1\}^i$ (corresponding bijectively via Lemma 2(2) to a block $I_{i,m}$), there exists a bit $f_i(\vec{x}_{\le i}) \in \{0, 1\}$ such that $I_m^\circ \subseteq \mathrm{int}(y_i^{\mathfrak{M}})$ if $f_i(\vec{x}_{\le i}) = 1$, and $I_m^\circ \cap y_i^{\mathfrak{M}} = \emptyset$ if $f_i(\vec{x}_{\le i}) = 0$.

6. **Truth of $\Psi$.** For any $\vec{x} = (x_1, \dots, x_k) \in \{0, 1\}^k$, Lemma 2(3) gives a leaf interval $O_t \subseteq \mathrm{int}(I_k^{\mathfrak{M}})$ with $(u_k, \dots, u_1) = \vec{x}$. For every $i \in \{1, \dots, k\}$, $O_t$ lies inside the unique block $I_{m_i(\vec{x}_{\le i})}^\circ$, so $y_i$ evaluates uniformly to $f_i(\vec{x}_{\le i})$ on $O_t$. Because $I_k \cdot -\theta = \mathbf{0}$ and $O_t$ is nonempty open, $\theta(\vec{x}, f_1(\vec{x}_{\le 1}), \dots, f_k(\vec{x}_{\le k})) = 1$. Thus $(f_1, \dots, f_k)$ are winning Skolem functions, and $\Psi$ is true.

### Completeness ($\Psi$ true $\implies \varphi_\Psi$ satisfiable)

Let $f_i : \{0, 1\}^i \to \{0, 1\}$ ($i = 1, \dots, k$) be winning Skolem functions for $\Psi$. Cover $\mathbb{R}$ by the $N = 5 \cdot 2^k - 1$ non-degenerate closed intervals $C_0 := (-\infty, 1]$, $C_t := [t, t + 1]$ ($1 \le t \le N - 2$), and $C_{N-1} := [N - 1, +\infty)$. For each $t \in \{0, \dots, N - 1\}$, assign the snake variables to $P_k[t]$, the Tseitin variables $p_\ell, \mathrm{pref}_j, e_j$ to their unique Boolean values determined by $P_k[t]$, and each $y_i$ to $f_i(u_k, \dots, u_{k-i+1})$ if $P_k[t] \in I_i$ (and to $0$ otherwise). Interpret every region variable as the union of the closed intervals $C_t$ on which it equals $1$; each is a finite union of non-degenerate closed intervals, hence lies in $\mathrm{RC}(\mathbb{R})$.

By construction and Lemmas 1 and 2, groups (1)–(4) and (6) hold immediately (for group (4), $2 c(r^{\mathfrak{M}}) = r(P_k[0]) + r(P_k[N - 1]) + \mathrm{flip}_k(r) = 2 K_r$). For group (5), on each block $I_{i,m}$ the variable $y_i$ is constant ($0$ or $1$), so $L_m \cup (y_i \cdot I_m)$ is either $L_m$ or $L_m \cup I_m$, each a single closed interval; the $2^i$ intervals are mutually separated by spacers or $R$-intervals, giving $c(L_i + (y_i \cdot I_i)) = 2^i \le 2^i$. Identically, $c(R_i + (y_i \cdot I_i)) = 2^i \le 2^i$. Thus $\varphi_\Psi$ is satisfiable over $\mathrm{RC}(\mathbb{R})$. $\blacksquare$

---

## 5. Computational Verification

Companion pure-integer verification checks are provided in [verify.py](verify.py) (testing Lemmas 1 and 2 for $k = 1..5$, exact $\sigma$-membership over all assignments for $k = 1, 2$, end-to-end $\mathrm{TQBF} \to \mathcal{B}cc$ AST evaluation for all $16$ $k = 1$ formulas including split-vertex checks and $k = 2$ true/false batteries, polynomial formula-size scaling, and adversarial partial-$y_i$ split-interval negative controls).
