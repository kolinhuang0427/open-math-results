# Proof: $\dim_{\mathrm{PD}}(S) \ge \frac{1}{2}\dim_{\mathrm{FS}}(S)$ for All Sequences (Negative Answer to Question 2 of `arXiv:cs/0504047`)

## 1. Main Theorem

In David Doty and Jared Nichols, *Pushdown dimension* (`arXiv:cs/0504047`, `pdg-conf.tex` L556–558; *Theoretical Computer Science* **381**(1–3):105–123, Aug 2007), Question 2 asks:

> **Question.** Is there a sequence $S$ such that $\dim_{PD}(S) < \frac{1}{2} \dim_{FS}(S)$?

We prove that the answer is **NO**:

**Theorem.** For every finite alphabet $\Sigma$ with $|\Sigma| \ge 2$ and every infinite sequence $S \in \Sigma^\infty$,
$$\dim_{\mathrm{PD}}(S) \ge \frac{1}{2} \dim_{\mathrm{FS}}(S).$$
Consequently, the $\frac{1}{2}$ separation factor established by Doty and Nichols (`Theorem thm-main`, `L536–539`) is tight.

---

## 2. Preliminaries and Exact Log-Loss Formulation

Fix a finite alphabet $\Sigma$ (`|\Sigma| \ge 2`) and a sequence $S \in \Sigma^\infty$. By Doty–Nichols `Lemma lem-dim-h-eq` (`L420–425`, Dai–Lathrop–Lutz–Mayordomo 2004),
$$\dim_{\mathrm{FS}}(S) = H(S) = \lim_{l \to \infty} H_l(S), \qquad H_l(S) := \frac{1}{l \log_2 |\Sigma|} \liminf_{N \to \infty} \sum_{w \in \Sigma^l} \mathrm{freq}(w, S_N) \log_2 \frac{1}{\mathrm{freq}(w, S_N)}.$$

Let $P = (Q, \Sigma, \Gamma, \delta, \beta, q_0, z) \in \mathrm{PDG}$ be any pushdown gambler (`L304–314`) that $s$-succeeds on $S$ (`s \ge 0`), i.e., $\limsup_{N \to \infty} d_P^{(s)}(S_N) = \infty$. By `L368` ($\beta : Q \times \Gamma \to \Delta_{\mathbb{Q}}(\Sigma)$) and `L167, L383, L397`,
$$d_P^{(s)}(S_N) = |\Sigma|^{s N} \prod_{t=1}^N \beta(\delta^{**}(S_{t-1}))(S[t]).$$
Define the cumulative log-loss (in base-`|\Sigma|` digits) along any prefix $S_N$ on which $d_P^{(s)}(S_N)$ is defined ($\delta^{**}(S_{t-1}) \neq \bot$):
$$L_P(S_N) := \sum_{t=1}^N -\log_{|\Sigma|} \beta(\delta^{**}(S_{t-1}))(S[t]) \ge 0,$$
where every summand satisfies $-\log_{|\Sigma|} \beta(\cdot)(S[t]) \ge 0$ since $\beta(\cdot)(a) \in [0, 1]$. Along the infinite subsequence $(N_k)_{k \ge 1}$ where $d_P^{(s)}(S_{N_k}) \ge 1$, we have
$$L_P(S_{N_k}) \le s \cdot N_k.$$

Let $W := \max \{ |w| : \delta(q, \gamma, a) = (q', w) \} < \infty$. Because $P$ is deterministic (`L321–326`) and defined everywhere along $S$, consider any valid $\lambda$-chain starting at stack height $h_0$ that never decreases stack height strictly below $h_0$. Let $h_{\max}$ be the maximum height reached during this $\lambda$-chain. For each intermediate height $y \in \{h_0, \dots, h_{\max} - 1\}$, at the **last** step $t_y$ of the chain (prior to first reaching $h_{\max}$) where stack height is $\le y$, the pair `(state, top)` uniquely determines the entire excursion until stack height returns to $\le y$ (which never occurs before reaching $h_{\max}$). Since a repeated pair `(state, top)` among such last-exit steps would produce an infinite $\lambda$-loop ($\delta^{**} = \bot$), and each step increases height by at most $W$, we have $h_{\max} - h_0 \le H_P := |Q| \cdot |\Gamma| \cdot W$. Moreover, since the stack above $h_0 - 1$ never drops below $h_0$, two steps in the chain with identical `(state, stack above h_0 - 1)` would likewise cycle forever; hence the length of any valid non-descending $\lambda$-chain is bounded by the $P$-only constant $T_P := |Q| \cdot \sum_{k=1}^{H_P + 1} |\Gamma|^k \le |Q| \cdot |\Gamma|^{H_P + 2} = O_P(1)$.

---

## 3. Stack-Minimum Block Split and Disjoint Stack-Chunk Theorem

Fix any block length $l \ge 1$, any offset $r \in \{0, \dots, l-1\}$, and any $N = N_k > r + l$. Write $m := \lfloor (N - r) / l \rfloor$ and partition $S[r+1 \dots r + m l]$ into $m$ aligned blocks $B_1, \dots, B_m \in \Sigma^l$.

Let $M_0 = (q_{\mathrm{init}}, \sigma_{\mathrm{init}})$ be the configuration reached after reading $S[1 \dots r]$ (including trailing $\lambda$-transitions), with initial stack height $H_0(r) := |\sigma_{\mathrm{init}}|$ (a constant independent of $N$). Trace the execution of $P$ on $B_1 \dots B_m$ as a sequence of individual micro-steps $u = 1, 2, \dots, U$, where each micro-step executes either one $\lambda$-transition (`L345–352`) or one input transition (`L354–363`), producing configuration $M_u = (q_u, \sigma_u)$ of stack height $h(u) := |\sigma_u| \ge 1$ (`L328`: bottom marker $z$ is never popped).

Let $u_0 := 0$, and for $j = 1, \dots, m$, let $u_j$ be the micro-step index immediately completing the $l$-th input character of $B_j$. Then $(u_{j-1}, u_j]$ consumes precisely $B_j$ (plus any leading $\lambda$-transitions between $B_{j-1}$'s last character and $B_j$'s first character). For each block $j \in \{1, \dots, m\}$:
- Let $h_{\min}(j) := \min_{u_{j-1} \le u \le u_j} h(u)$, and let $u_j^* := \max \{ u \in [u_{j-1}, u_j] : h(u) = h_{\min}(j) \}$ be the **last** micro-step in $[u_{j-1}, u_j]$ achieving $h_{\min}(j)$.
- Partition block $B_j$'s input characters into $B_j = B_j^{\mathrm{pop}} B_j^{\mathrm{push}}$ of lengths $l_1(j) + l_2(j) = l$, where $B_j^{\mathrm{pop}}$ consists of all input steps in $(u_{j-1}, u_j^*]$ and $B_j^{\mathrm{push}}$ consists of all input steps in $(u_j^*, u_j]$.

### Lemma 1 (Stack Ownership and Monotone Write Invariant)
Maintain for each $j \in \{0, \dots, m\}$ and each $1$-indexed stack level $y \in \{1, \dots, h(u_j)\}$ the **last** micro-step $w(j, y) \in [0, u_j]$ that wrote height $y$ (i.e., $|\sigma_{u-1}| \le y \le |\sigma_u|$ at $u = w(j, y)$), and its block owner $\mathrm{own}(j, y) \in \{0, \dots, m\}$ (`0` if written at $u=0$, `i` if $u_{i-1} < w(j, y) \le u_i$). Then:
1. If $\mathrm{own}(j-1, y) = i \ge 1$, then $y \ge h_{\min}(i)$. Moreover, $w(j-1, y) \le u_i^*$ holds **only if** $y = h_{\min}(i)$ (at most one level per block $i$); every level $y > h_{\min}(i)$ owned by $i$ satisfies $w(j-1, y) > u_i^*$.
2. If $y_1 < y_2$ satisfy $\mathrm{own}(j-1, y_1) = \mathrm{own}(j-1, y_2) = i \ge 1$ with $w(j-1, y_1) > u_i^*$, then $u_i^* < w(j-1, y_1) \le w(j-1, y_2) \le u_i$, and for every micro-step $u \in (w(j-1, y_1), w(j-1, y_2)]$, the stack height satisfies $h(u-1) > y_1$.

*Proof.*
(1) Every micro-step in $(u_{i-1}, u_i]$ has height $\ge h_{\min}(i)$, so it cannot write at $y < h_{\min}(i)$. By definition of $u_i^*$, all micro-steps in $(u_i^*, u_i]$ have height $> h_{\min}(i)$, so every height $y \ge h_{\min}(i) + 1$ present at $u_i$ was last written in $(u_i^*, u_i]$. (2) If $s_1 = w(j-1, y_1)$ and $s_2 = w(j-1, y_2)$ with $y_1 < y_2$, then $s_2 < s_1$ is impossible because at $s_1$ the stack had $|\sigma_{s_1-1}| \le y_1 < y_2$, which would have destroyed any symbol at height $y_2$ written prior to $s_1$. Moreover, if any $u \in (s_1, u_i)$ had $h(u) \le y_1$, then either $h(u) < y_1$ (destroying level $y_1$, impossible) or $h(u) = y_1$ (causing $u+1 \le u_i$ to pop and overwrite level $y_1$, contradicting $s_1$ being the last write to $y_1$). Thus $h(u-1) > y_1$ for all $u \in (s_1, s_2]$. $\square$

### Lemma 2 (Chunk Decomposition and $2m$ Bound)
Decompose the stack suffix $\sigma_{u_{j-1}}[h_{\min}(j)+1 \dots h(u_{j-1})]$ into contiguous chunks by owner $i$:
- at most one `"init"` chunk of levels $\le H_0(r)$ (total symbols across all $j$ at most $H_0(r)$),
- `"lit"` single-symbol chunks at $y = h_{\min}(i)$ with $w(j-1, y) \le u_i^*$ (at most one per $i$, hence $\le m$ total across $j=1..m$),
- `"sim"` chunks of levels $[y_1, y_2]$ with common owner $i \ge 1$ and $u_i^* < s_1 \le s_2 \le u_i$ (where $s_1 = w(j-1, y_1)$, $s_2 = w(j-1, y_2)$).

Then:
1. Across all $j = 1, \dots, m$, the total number of `"sim"` chunks satisfies $n_{\mathrm{sim}} \le 2m$.
2. Across all `"sim"` chunks, the open micro-step intervals $(s_1, s_2)$ are **pairwise disjoint**.

*Proof.*
(1) Each block $i$ pushes at most one contiguous stack run $R_i = (h_{\min}(i), h(u_i)]$ strictly above $h_{\min}(i)$ (at most $m$ runs created). Because $B_j^{\mathrm{pop}}$ pops a contiguous top suffix of the stack, at most one `"sim"` chunk of $B_j^{\mathrm{pop}}$ can be partial (its bottom-most chunk, where $h_{\min}(j)+1$ lands inside some $R_i$; at most $m$ such chunks), and every other `"sim"` chunk completely exhausts its entire run $R_i$ (at most one exhausting chunk per $R_i$, hence at most $m$). Thus $n_{\mathrm{sim}} \le 2m$.
(2) Distinct `"sim"` chunks pop disjoint sets of stack levels $[y_1, y_2]$, each belonging to a unique $(i, w(j-1, y))$. By Lemma 1(2), if $y_1 < y_2 < y_1' < y_2'$ all belong to $R_i$, then $s_1 \le s_2 \le s_1' \le s_2'$, so the open intervals $(s_1, s_2)$ and $(s_1', s_2')$ cannot overlap. $\square$

---

## 4. Prefix-Free Per-Block Encoding and Entropy Bound

For each block $j \in \{1, \dots, m\}$, construct an explicitly self-delimiting binary packet $D_j$ that reconstructs $B_j \in \Sigma^l$ **standalone** (without access to $j$ or $B_1, \dots, B_{j-1}$):

1. **Block header:** $l_1(j) \in \{0, \dots, l\}$ ($\lceil \log_2(l+1) \rceil$ bits); $q_{u_{j-1}} \in Q$, base symbol $\sigma_{u_{j-1}}[h_{\min}(j)] \in \Gamma$ ($O_P(1)$ bits); the visit index $v_j^* \in \{1, \dots, |Q|\cdot|\Gamma|\}$ identifying when the $\lambda$-chain after input step $l_1(j)$ hits height $h_{\min}(j)$ ($O_P(1)$ bits); and Elias-gamma prefix code for the chunk count $k_j \ge 0$ ($O(\log(k_j + 2))$ bits).
2. **Each chunk (from $h_{\min}(j)+1$ upward):**
   - If `"init"`: $O_P(1)$ tag + Elias-gamma length prefix ($O(\log(\mathrm{len} + 2))$ bits) + explicit $\Gamma$-symbols ($O_P(1)$ bits per symbol, $\le O_{P, r}(1)$ total across $j=1..m$).
   - If `"lit"`: $O_P(1)$ tag + single symbol $\sigma_{u_{j-1}}[h_{\min}(i)] \in \Gamma$ ($O_P(1)$ bits).
   - If `"sim"` with interval $[s_1, s_2]$:
     - $q_{s_1}$, pushed suffix of $\sigma_{s_1}$ above height $y_1 - 1$ ($\le W$ symbols), optional final transition at $s_2$ ($c_{s_2} \in \Sigma \cup \{\lambda\}$, $w_{s_2} \in \Gamma^{\le W}$), target height offset $y_2 - y_1 \le l \cdot (H_P + W)$ ($\log_2 l + O_P(1)$ bits), input length $r_{\mathrm{chunk}} \in \{0, \dots, l\}$ ($\lceil \log_2(l+1) \rceil$ bits), and (when $s_2$ is a $\lambda$-step) the $\lambda$-step offset $t_\lambda \ge 1$ after the $r_{\mathrm{chunk}}$-th input character inside $(s_1, s_2)$ encoded in Elias-gamma; since stack height never exceeds $y_1 + l(H_P + W)$ or drops below $y_1 + 1$ during $(s_1, s_2)$, each decrement of the running floor takes $\le T_P$ steps, giving $t_\lambda \le (l(H_P + W) + 1) T_P$ and bit cost $O(\log l) + O_P(1)$.
     - Using Shannon–Fano–Elias / Kraft coding on the sub-probability distribution $p(x) = \prod_t \beta(\cdot)(x_t)$ induced by simulating $P$ on valid $r_{\mathrm{chunk}}$-character strings from $(q_{s_1}, \sigma_{s_1}[y_1 \dots])$ (which sum to $\le 1$ because $\beta \in \Delta_{\mathbb{Q}}(\Sigma)$ and $P$ never drops below $y_1$), the input characters $x_{\mathrm{chunk}}$ in $(s_1, s_2)$ are encoded in $\le L_P(x_{\mathrm{chunk}}) \log_2 |\Sigma| + 2$ bits.
   Replaying these chunks reconstructs the exact stack suffix $\sigma_{u_{j-1}}[h_{\min}(j) \dots h(u_{j-1})]$.
3. **Decoding $B_j^{\mathrm{pop}}$:** Given $(q_{u_{j-1}}, \sigma_{u_{j-1}}[h_{\min}(j) \dots])$, $P$ never pops below height $h_{\min}(j)$ during $(u_{j-1}, u_j^*]$, inducing a sub-probability distribution of total mass $\le 1$ on $\Sigma^{l_1(j)}$. Shannon–Fano–Elias coding encodes $B_j^{\mathrm{pop}}$ in $\le L_P(B_j^{\mathrm{pop}}) \log_2 |\Sigma| + 2$ bits and recovers $(q_{u_j^*}, \sigma_{u_j^*}[h_{\min}(j)])$.
4. **Decoding $B_j^{\mathrm{push}}$:** Starting from $(q_{u_j^*}, \sigma_{u_j^*}[h_{\min}(j)])$, $P$ never goes below height $h_{\min}(j)$ during $(u_j^*, u_j]$, encoding $B_j^{\mathrm{push}}$ in $\le L_P(B_j^{\mathrm{push}}) \log_2 |\Sigma| + 2$ bits. Concatenating $B_j^{\mathrm{pop}} B_j^{\mathrm{push}}$ uniquely yields $B_j$.

Summing over $j = 1, \dots, m$, since $\sum_{j=1}^m k_j \le 2m + m + H_0(r)$, Jensen's inequality gives $\sum_{j=1}^m O(\log(k_j + 2)) = O(m) + O_{P,r}(1)$, and Lemma 2(2) gives $\sum_{(i,j)} L_P(x_{\mathrm{chunk}}) \le L_P(S_N)$. Hence:
$$\sum_{j=1}^m |D_j| \le 2\, L_P(S_N) \log_2 |\Sigma| + O(m \log l) + O_P(m) + O_{P, r}(1).$$

For each $l$-block $b \in \Sigma^l$ appearing among $\{B_1, \dots, B_m\}$, pick $D_{\min}(b)$ to be the shortest packet $D_j$ with $B_j = b$. Because every valid packet is self-delimiting for a single fixed decoder, $\{D_{\min}(b)\}$ is an injective prefix-free code on $\Sigma^l$. By Shannon's source coding theorem,
$$m \cdot l \cdot (\log_2 |\Sigma|) \cdot H_l^{(r)}(S_N) \le \sum_{j=1}^m |D_{\min}(B_j)| \le \sum_{j=1}^m |D_j|,$$
so dividing by $m l \log_2 |\Sigma|$ yields for every offset $r \in \{0, \dots, l-1\}$:
$$H_l^{(r)}(S_N) \le 2\, \frac{L_P(S_N)}{N} + O\left(\frac{\log l}{l}\right) + O_P\left(\frac{1}{l}\right) + \frac{O_{P, r}(l)}{N}.$$

---

## 5. Conclusion

The sliding-window empirical distribution of $l$-blocks in $S_N$ equals $\frac{1}{l}\sum_{r=0}^{l-1} H_l^{(r)}(S_N)$ up to a mixture term $\frac{\log_2 l}{l}$ and boundary fraction $O(l^2 / N)$. Evaluating along the subsequence $N = N_k$ where $L_P(S_{N_k}) \le s N_k$, taking $\liminf_{k \to \infty}$ gives:
$$H_l(S) \le \liminf_{k \to \infty} H_l(S_{N_k}) \le 2s + O\left(\frac{\log l}{l}\right) + O_P\left(\frac{1}{l}\right).$$
Letting $l \to \infty$, `Lemma lem-dim-h-eq` gives $\dim_{\mathrm{FS}}(S) = \lim_{l \to \infty} H_l(S) \le 2s$. Taking the infimum over all $s > \dim_{\mathrm{PD}}(S)$ proves
$$\dim_{\mathrm{PD}}(S) \ge \frac{1}{2} \dim_{\mathrm{FS}}(S) \quad \text{for every } S \in \Sigma^\infty,$$
answering Question 2 of Doty and Nichols (`arXiv:cs/0504047`, `pdg-conf.tex` L556–558) completely in the negative.
