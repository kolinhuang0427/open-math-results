# Proof: `SNS`-Existence for `SMI` Is in `P` (`O(|M||W| + |N|^2)`)

## 1. Model
An instance of **Stable Marriages with Incomplete Lists (`SMI`)** viewed as a hedonic game (`arXiv:1507.03474v1`, `tex/2-Preliminaries.tex`, `tex/6-Applications.tex`) consists of a bipartition $N = M \sqcup W$ and, for each agent $i \in N$, a strict linear order $\succ_i$ over a subset $F_i$ of agents on the opposite side (her acceptable partners), with:
- $\{i, j\} \succ_i \{i\}$ for every $j \in F_i$,
- $\{i\} \succ_i S$ for every coalition $S \ni i$ that is neither $\{i\}$ nor $\{i, j\}$ for some $j \in F_i$ (in particular, all coalitions of size $\ge 3$, all same-side pairs, and all pairs $\{i, j\}$ with $j \notin F_i$ are strictly unacceptable to $i$).

Note that this covers **both** standard **mutual** acceptability ($w \in F_m \iff m \in F_w$) and general **non-mutual** acceptability ($w \in F_m$ need not imply $m \in F_w$, as used in the `NP`-completeness of `NS-EXISTENCE` for `SMI` in `arXiv:1507.03474v1`, Appendix B).

Recall from `tex/2-Preliminaries.tex`: a coalition $H \subseteq N$ **can reach** $\pi'$ from $\pi$ if for all $i, j \notin H$, $\pi(i) = \pi(j) \iff \pi'(i) = \pi'(j)$. A partition $\pi$ is **strongly Nash stable (`SNS`)** if no non-empty $H \subseteq N$ can reach a partition $\pi'$ with $\pi'(i) \succ_i \pi(i)$ for all $i \in H$. Note that `SNS` implies both individual rationality (`IR`) and core stability (`CR`).

For any matching $\mu$ of $G_{\mathrm{mut}}$, we abuse notation slightly and write $\mu(i) = \{i\}$ if $i$ is unmatched in $\mu$, and $\mu(i) = j$ (the partner of $i$, or $\{i, j\}$ in context) if $\{i, j\} \in \mu$.

## 2. Main Theorem
Let $G_{\mathrm{mut}} = (M \sqcup W, E_{\mathrm{mut}})$ be the bipartite graph of mutually acceptable pairs $\{m, w\}$ with $w \in F_m$ and $m \in F_w$. Run the Gale–Shapley deferred acceptance algorithm twice on $G_{\mathrm{mut}}$ (with strict preference lists restricted to $E_{\mathrm{mut}}$) to obtain the man-optimal stable matching $\mu_M$ and the woman-optimal stable matching $\mu_W$.

**Theorem 1.** An `SMI` instance admits an `SNS`-stable partition if and only if all four conditions hold:
1. $\mu_M = \mu_W$ (write $\mu := \mu_M = \mu_W$, with matched sets $M_0 \subseteq M$ and $W_0 \subseteq W$).
2. No agent $i \in M \cup W$ has an unmatched acceptable partner $j \in F_i \setminus (M_0 \cup W_0)$ with $\{i, j\} \succ_i \mu(i)$. *(Automatically satisfied when acceptability is mutual, since otherwise $\{i, j\} \in E_{\mathrm{mut}}$ would `CR`-block $\mu$.)*
3. The directed graph $D_M = (M_0, E_M)$ with $(m, m') \in E_M \iff \mu(m') \in F_m$ and $\{m, \mu(m')\} \succ_m \mu(m)$ is acyclic.
4. The directed graph $D_W = (W_0, E_W)$ with $(w, w') \in E_W \iff \mu(w') \in F_w$ and $\{w, \mu(w')\} \succ_w \mu(w)$ is acyclic.

Moreover, whenever conditions (1)–(4) hold, $\mu$ is the **unique** `SNS`-stable partition. All four conditions are testable in polynomial time $O(|N|^2)$ (indeed $O(|N| + \sum_i |F_i|)$).

## 3. Proof

### Lemma 1 (Core-stable partitions of `SMI` = stable matchings of $G_{\mathrm{mut}}$)
A partition $\pi$ of $N$ is `CR`-stable (and `IR`) in the `SMI` instance iff $\pi$ is a standard stable matching of $G_{\mathrm{mut}}$ (consisting of singletons and mutually acceptable pairs with no mutually acceptable blocking pair).

*Proof.* Any coalition $S \in \pi$ of size $\ge 3$, same-side pair, or non-mutually-acceptable pair gives utility $< \{i\}$ to at least one member $i \in S$, violating `IR` (hence `CR`, as $\{i\}$ blocks). Thus every `CR`-stable $\pi$ is a matching of $G_{\mathrm{mut}}$. Any coalition $S$ that `CR`-blocks $\pi$ must strictly improve every member relative to $\pi(i) \succeq_i \{i\}$, so every member strictly prefers $S$ to $\{i\}$; hence $S$ is either a singleton (impossible by `IR`) or a mutually acceptable pair $\{m, w\} \in E_{\mathrm{mut}}$. Conversely, any stable matching of $G_{\mathrm{mut}}$ admits no `IR` or pair blocking coalition, hence no `CR`-blocking coalition. $\square$

### Proof of Necessity (`SNS`-stable $\implies$ (1)–(4))
Let $\pi$ be an `SNS`-stable partition of $N$. Since `SNS` implies `CR`, by Lemma 1 $\pi$ is a stable matching of $G_{\mathrm{mut}}$.

**(1) $\mu_M = \mu_W$:** Suppose for contradiction that $\mu_M \neq \mu_W$. Then $\pi \neq \mu_M$ or $\pi \neq \mu_W$; by symmetry assume $\pi \neq \mu_M$. Recall two classical facts of Gale–Shapley on $G_{\mathrm{mut}}$ (with strict preferences):
- *Man-optimality / woman-pessimality:* for every $m \in M$, $\mu_M(m) \succeq_m \pi(m)$; for every $w \in W$, $\pi(w) \succeq_w \mu_M(w)$.
- *Rural Hospitals Theorem:* $\mu_M$ and $\pi$ match the exact same set of men $M_0$ and the exact same set of women $W_0$.

Define $H = \{m \in M : \mu_M(m) \succ_m \pi(m)\}$. By man-optimality and $\pi \neq \mu_M$, we have $H \neq \emptyset$ and $H \subseteq M_0$ (since unmatched men get $\{m\}$ in both matchings).

We claim that the sets of women $W_1 = \{\mu_M(m) : m \in H\}$ and $W_2 = \{\pi(m) : m \in H\}$ are equal. Indeed, take any $w \in W_1$, so $w = \mu_M(m)$ for some $m \in H$. Then $w \in W_0$, so $w$ is matched in $\pi$ to some $m' \in M_0$. Since $\mu_M(m) \succ_m \pi(m)$, we have $m' \neq m$. Thus $\mu_M(m') \neq \mu_M(m) = w = \pi(m')$, so by man-optimality and strictness of $\succ_{m'}$, we have $\mu_M(m') \succ_{m'} \pi(m')$, i.e., $m' \in H$. Therefore $w = \pi(m') \in W_2$. Thus $W_1 \subseteq W_2$. Since $|W_1| = |H| = |W_2|$ (both $\mu_M$ and $\pi$ are bijections on $H$), we have $W_1 = W_2$.

Now verify that $H$ can reach $\pi' = \mu_M$ from $\pi$. Take any two distinct $i, j \notin H$:
- If $\pi(i) = \pi(j)$, then $\{i, j\} = \{m, w\}$ is a matched pair in $\pi$ with $m \in M \setminus H$. By definition of $H$ and man-optimality, $\mu_M(m) = \pi(m) = w$, so $\mu_M(i) = \mu_M(j)$.
- Conversely, if $\mu_M(i) = \mu_M(j)$, then $\{i, j\} = \{m, w\}$ is a matched pair in $\mu_M$ with $m \in M \setminus H$. Again $\pi(m) = \mu_M(m) = w$, so $\pi(i) = \pi(j)$.

Hence $H$ reaches $\mu_M$ from $\pi$, and every $m \in H$ strictly prefers $\mu_M(m)$ to $\pi(m)$, contradicting `SNS`-stability of $\pi$. Thus $\mu_M = \mu_W = \pi =: \mu$.

**(2) No improving unmatched target:** If some $i \in M \cup W$ has $j \in F_i \setminus (M_0 \cup W_0)$ with $\{i, j\} \succ_i \mu(i)$, let $H = \{i\}$ and let $\pi'$ be obtained from $\mu$ by moving $i$ into $\{j\}$ (leaving $i$'s former partner, if any, as a singleton). Every two distinct non-deviators $u, v \notin H$ were in the same coalition of $\mu$ iff they remain in the same coalition of $\pi'$ (since $j$ was a singleton in $\mu$ and $i$ is in $H$). Thus $H$ `SNS`-blocks $\mu$, contradiction.

**(3) $D_M$ is acyclic:** Suppose $D_M$ contains a simple directed cycle $m_1 \to m_2 \to \cdots \to m_r \to m_1$ ($r \ge 2$, indices mod $r$). Set $H = \{m_1, \dots, m_r\} \subseteq M_0$, and define $\pi'$ from $\mu$ by replacing the pairs $\{m_t, \mu(m_t)\}$ ($t = 1, \dots, r$) with $\{m_t, \mu(m_{t+1})\}$ ($t = 1, \dots, r$), leaving all other coalitions of $\mu$ unchanged. For any two distinct $u, v \notin H$, neither belongs to any newly paired $\{m_t, \mu(m_{t+1})\}$ (since $m_t \in H$), and each woman $\mu(m_{t+1})$ lost her partner $m_{t+1} \in H$, so $\mu(u) = \mu(v) \iff \pi'(u) = \pi'(v)$. Every $m_t \in H$ satisfies $\{m_t, \mu(m_{t+1})\} \succ_{m_t} \mu(m_t)$ by definition of $E_M$, so $H$ `SNS`-blocks $\mu$, contradiction.

**(4) $D_W$ is acyclic:** Symmetric to (3).

### Proof of Sufficiency ((1)–(4) $\implies$ $\mu$ is `SNS`-stable)
Assume (1)–(4), and suppose for contradiction that some non-empty $H \subseteq N$ `SNS`-blocks $\mu$ by reaching a partition $\pi'$ with $\pi'(i) \succ_i \mu(i)$ for all $i \in H$.

Fix any $i \in H$. Since $\mu$ is `IR`, $\pi'(i) \succ_i \mu(i) \succeq_i \{i\}$, so by the `SMI` preference model $\pi'(i)$ must be a pair $\{i, j\}$ with $j \in F_i$ (on the opposite side of $i$) and $\{i, j\} \succ_i \mu(i)$.
- We cannot have $j \in H$: otherwise $\{i, j\} \succ_j \mu(j)$ as well, forcing $i \in F_j$ (so $\{i, j\} \in E_{\mathrm{mut}}$) and making $\{i, j\}$ a `CR`-blocking pair of $\mu$, contradicting stability of $\mu$.
- Thus $j \notin H$.
- By (2), $j$ cannot be unmatched in $\mu$; hence $j \in M_0 \cup W_0$ is matched in $\mu$ to some agent $k = \mu(j)$ (on the **same** side of the bipartition as $i$).
- We cannot have $k \notin H$: otherwise $j, k \notin H$ satisfy $\mu(j) = \mu(k)$ while $\pi'(j) = \{i, j\} \neq \pi'(k)$ (since $k \neq i$, as $\{i, j\} \neq \{k, j\} = \mu(j)$), contradicting that $H$ reaches $\pi'$ from $\mu$.
- Therefore $k = \mu(j) \in H \cap (M_0 \cup W_0)$.

Define a map $\phi : H \to H \cap (M_0 \cup W_0)$ by setting $\phi(i) = \mu(j)$ where $\pi'(i) = \{i, j\}$. Observe:
1. For every $i \in H$, $\phi(i)$ lies on the same side as $i$, $\mu(\phi(i)) = j \in F_i$, and $\{i, \mu(\phi(i))\} \succ_i \mu(i)$; in particular $\phi(i) \neq i$, and $(i, \phi(i))$ is an edge of $D_M$ if $i \in M_0$, or of $D_W$ if $i \in W_0$.
2. $\phi$ is **injective**: if $\phi(i_1) = \phi(i_2)$ with $\pi'(i_1) = \{i_1, j_1\}$ and $\pi'(i_2) = \{i_2, j_2\}$, then $\mu(j_1) = \mu(j_2)$ implies $j_1 = j_2$ (as $\mu$ is a matching). Since $\pi'$ is a partition and $j_1 \in \pi'(i_1) \cap \pi'(i_2)$, we get $\{i_1, j_1\} = \{i_2, j_1\}$, hence $i_1 = i_2$.

Since $H$ is finite and non-empty and $\phi : H \to H \cap (M_0 \cup W_0) \subseteq H$ is injective, we must have $H \subseteq M_0 \cup W_0$ and $\phi : H \to H$ is a bijection. Pick any $i_0 \in H$; since $H$ is finite and $\phi$ preserves the bipartition side, the orbit $i_0, \phi(i_0), \phi^2(i_0), \dots$ contains a directed cycle wholly inside $D_M$ (if $i_0 \in M_0$) or wholly inside $D_W$ (if $i_0 \in W_0$), contradicting (3) or (4). $\square$

## 4. Complexity
- Building $G_{\mathrm{mut}}$ and running Gale–Shapley twice takes $O(|N| + \sum_{i \in N} |F_i|) = O(|M|\cdot|W|)$ time.
- Checking equality $\mu_M = \mu_W$ takes $O(|N|)$ time.
- Checking condition (2) inspects each $i \in N$ and each $j \in F_i$: $O(\sum_i |F_i|)$ time.
- Constructing $D_M, D_W$ and testing acyclicity via DFS takes $O(|N| + \sum_i |F_i|)$ time.
Total running time: **$O(|N| + \sum_{i \in N} |F_i|) = O(|M| \cdot |W| + |N|)$** (linear in the input size!).
