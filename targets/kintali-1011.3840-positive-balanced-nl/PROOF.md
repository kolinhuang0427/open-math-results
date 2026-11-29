# Proof: $\mathbf{1SLogCFL} = \mathbf{L}$, $\mathbf{1SLogCFL} = \mathbf{1LogCFL} \iff \mathbf{L} = \mathbf{NL}$, and $\mathbf{NL}$-Completeness of Length-$n$ (Positive) Balanced $ST$-Connectivity

**Target:** `arXiv:1011.3840v1` (Shiva Kintali, *"Realizable Paths and the NL vs L Problem"*, ECCC `TR10-158`, Section 8 Open Problems, Bullet 6, p. 20).

---

## Main Results

1. **Theorem 1 ($\mathbf{1SLogCFL} = \mathbf{L}$).** Every language in $\mathbf{1SLogCFL}$—under both the graph-realizability definition (§4.2.2) and the equivalent $1$-stack-symbol symmetric AuxPDA model (§3.2, §4.2, Appendix A)—is decidable in deterministic logarithmic space $\mathbf{L}$. Since $\mathbf{L} \subseteq \mathbf{1SLogCFL}$ (Corollary 4.5) and $\mathbf{1LogCFL} = \mathbf{NL}$ (Theorem 4.4), we obtain unconditionally:
   $$\mathbf{1SLogCFL} = \mathbf{L}, \qquad\text{and}\qquad \mathbf{1SLogCFL} = \mathbf{1LogCFL} \iff \mathbf{L} = \mathbf{NL}.$$
   In particular, unlike $\mathbf{SLogCFL} = \mathbf{LogCFL}$ (Allender–Lange 2010/2014 for $k \ge 2$ stack symbols), symmetry with $k = 1$ stack symbol collapses down to $\mathbf{L}$ rather than rising to $\mathbf{NL}$ (unless $\mathbf{L} = \mathbf{NL}$).

2. **Theorem 2 ($\mathbf{1SGSLogCFL}_{\mathrm{walk}} = \mathbf{L}$).** For the walk semantics of symmetric-gap $1$-symbol realizability (without the conflicting "simple path" typo in §4.2.3 that contradicts Appendix C Fig. 2 and Kintali–Shapira `arXiv:1204.0816v1`), $\mathbf{1SGSLogCFL}_{\mathrm{walk}} = \mathbf{L}$, sharpening Kintali's $\mathbf{DSPACE}(\log n \log \log n)$ upper bound (Theorem 7.1) for $k = 1$ to $\mathbf{L}$.

3. **Theorem 3 (Resolution of the §4.4 Length-$n$ vs. Unbounded Split).**
   - *(a) Unbounded walk length (matching `1SLogCFL` and `arXiv:1204.0816v1`):* Both $\mathrm{POSITIVE\text{ }BALANCED\text{ }ST\text{-}CONNECTIVITY}_{\infty}$ and $\mathrm{BALANCED\text{ }ST\text{-}CONNECTIVITY}_{\infty}$ are $\mathbf{L}$-complete under logspace reductions.
   - *(b) Literal length bound $\le n = |V|$ (§4.4 boxes):* Both $\mathrm{POSITIVE\text{ }BALANCED\text{ }ST\text{-}CONNECTIVITY}_{\le n}$ and $\mathrm{BALANCED\text{ }ST\text{-}CONNECTIVITY}_{\le n}$ are $\mathbf{NL}$-complete under logspace reductions. Moreover, explicit positive-balanced analogues of Appendix C Fig. 2 require shortest walk length $\Theta(n^2) > n$. Hence Theorem 4.7 (asserting $\mathbf{1SLogCFL}$-completeness of the $\le n$-bounded problem) holds if and only if $\mathbf{L} = \mathbf{NL}$, and Theorem 4.6's $\le n$ statement contradicts Theorem 7.1 unless $\mathbf{NL} \subseteq \mathbf{DSPACE}(\log n \log\log n)$.

---

## Proof of Theorem 1: $\mathbf{1SLogCFL} = \mathbf{L}$

Recall from §4.2.2 (`1011.3840v1`, p. 9) that an instance of `1SLogCFL`-reachability is an undirected graph $\mathcal{G} = (V, E)$ on $n = |V|$ vertices with symmetric edge labels $L_E : E \to \{\mathrm{push}, \mathrm{pop}, \epsilon\}$ (so $L_E(u, v) = \mathrm{push} \iff L_E(v, u) = \mathrm{pop}$, and $L_E(u, v) = \epsilon \iff L_E(v, u) = \epsilon$), together with $s, t \in V$. A pair $(s, t)$ is realizable iff there exists a walk $P = (v_0, v_1, \dots, v_m)$ with $v_0 = s$, $v_m = t$ whose edge-label string belongs to the Dyck grammar $S \to S S \mid \mathrm{push}\, S\, \mathrm{pop} \mid \epsilon \mid \emptyset$. Equivalently, writing $\Delta(u, v) \in \{+1, -1, 0\}$ for $\mathrm{push}, \mathrm{pop}, \epsilon$ and $h_i = \sum_{j=1}^i \Delta(v_{j-1}, v_j)$ for the stack height after $i$ steps ($h_0 = 0$), $(s, t)$ is realizable iff there exists such a walk satisfying $h_i \ge 0$ for all $0 \le i \le m$ and $h_m = 0$.

More generally, in an $O(\log n)$-space symmetric AuxPDA $M$ with $k = 1$ stack symbol $\alpha_1$ and bottom-of-stack marker $\$$ (§3.2, Appendix A; Allender–Lange 2014 Def. 2.1), let $V_{\mathrm{surf}}$ be the set of surface configurations of $M$ on input $w$, with $N = |V_{\mathrm{surf}}| = n^{O(1)}$. Each configuration is uniquely determined by $(v, h) \in V_{\mathrm{surf}} \times \mathbb{Z}_{\ge 0}$ where $v$ determines the top-of-stack symbol ($\$$ iff $h = 0$, $\alpha_1$ iff $h \ge 1$). Transitions at $h = 0$ may move between $(v, 0)$ and $(v', 0)$ (no stack change) or push $\alpha_1$ to $(v', 1)$ (symmetrically, popping $\alpha_1$ from height $1$ returns to height $0$). Crucially, **every valid transition at height $h \ge 1$ depends only on $v$ (since $\mathrm{top} = \alpha_1$) and shifts uniformly with $h$ for all $h \ge 1$**. For the pure graph realizability problem (§4.2.2), shift invariance even holds for $h \ge 0$.

### Lemma 1 (Shift-Invariant Height Excision)
*Suppose there exists an accepting walk $P = ((v_0, h_0), \dots, (v_m, h_m))$ from $(s, 0)$ to $(t, 0)$ in the height-expanded undirected configuration graph $\widehat{\mathcal{G}}_\infty$ (with $h_i \ge 0$ everywhere and shift invariance for $h \ge 1$; in the graph-realizability case, for $h \ge 0$). Choose $P$ of **minimum total length $m$**. Then the peak height $H^* := \max_{0 \le i \le m} h_i$ satisfies $H^* \le N^2 + 1$ (and $H^* \le n^2$ when shift invariance holds down to $h = 0$).*

*Proof.* Assume toward a contradiction that $H^* \ge N^2 + 2$ (resp. $H^* \ge n^2 + 1$ for §4.2.2). Pick an index $i_{\mathrm{peak}} \in \{0, \dots, m\}$ with $h_{i_{\mathrm{peak}}} = H^*$. Since $h_0 = h_m = 0$ and $|h_{i+1} - h_i| \le 1$ at every step, for every integer $h \in \{1, 2, \dots, H^* - 1\}$ (resp. $\{0, 1, \dots, H^* - 1\}$), the sets $\{i < i_{\mathrm{peak}} : h_i = h\}$ and $\{j > i_{\mathrm{peak}} : h_j = h\}$ are both nonempty. Define
$$L(h) := \max\{i < i_{\mathrm{peak}} : h_i = h\}, \qquad R(h) := \min\{j > i_{\mathrm{peak}} : h_j = h\}.$$
By maximality of $L(h)$ and minimality of $R(h)$, we have $h_{L(h)} = h_{R(h)} = h$, and every intermediate index $k$ with $L(h) < k < R(h)$ satisfies $h_k \ge h + 1$ (since $h_k$ never returns to $h$ on $(L(h), i_{\mathrm{peak}}]$ or $[i_{\mathrm{peak}}, R(h))$, and $h_{i_{\mathrm{peak}}} = H^* > h$).

Notice there are $H^* - 1 \ge N^2 + 1$ choices for $h \in \{1, \dots, H^* - 1\}$ (resp. $H^* \ge n^2 + 1$ choices in $\{0, \dots, H^* - 1\}$), while $|V_{\mathrm{surf}} \times V_{\mathrm{surf}}| = N^2$ (resp. $n^2$). By the Pigeonhole Principle, there exist $1 \le h_1 < h_2 \le H^* - 1$ (resp. $0 \le h_1 < h_2 \le H^* - 1$) such that
$$(v_{L(h_1)}, v_{R(h_1)}) = (v_{L(h_2)}, v_{R(h_2)}) =: (x, y).$$
Note that $L(h_1) < L(h_2) < i_{\mathrm{peak}} < R(h_2) < R(h_1)$. Consider the middle segment $M := ((v_k, h_k))_{k=L(h_2)}^{R(h_2)}$. Every height $h_k$ along $M$ satisfies $h_k \ge h_2 > h_1 \ge 1$ (resp. $\ge 0$). Let $\delta := h_2 - h_1 \ge 1$, and define the shifted segment $M - \delta := ((v_k, h_k - \delta))_{k=L(h_2)}^{R(h_2)}$. Every vertex along $M - \delta$ has height $h_k - \delta \ge h_2 - (h_2 - h_1) = h_1 \ge 1$ (resp. $\ge 0$). Since $\widehat{\mathcal{G}}_\infty$ is shift-invariant at heights $\ge 1$ (resp. $\ge 0$), every edge of $M$ shifts to a valid undirected edge of $M - \delta$, connecting $(x, h_1)$ to $(y, h_1)$. Splicing prefix $P[0..L(h_1)]$, shifted middle $M - \delta$, and suffix $P[R(h_1)..m]$ yields a valid walk from $(s, 0)$ to $(t, 0)$ of strictly smaller length
$$m - (L(h_2) - L(h_1)) - (R(h_1) - R(h_2)) \le m - 2\delta < m,$$
contradicting the minimality of $m$. Thus $H^* \le N^2 + 1$ (resp. $n^2$). $\square$

### Reduction to Undirected $ST$-Connectivity (`USTCON`) in $\mathbf{L}$
Given an instance $(\mathcal{G}, s, t)$ of `1SLogCFL`-reachability (or input $w$ to a logspace $k=1$ symmetric AuxPDA $M$):
1. Set $H := n^2$ (or $N^2 + 1$ for $M$, where $N = |w|^{O(1)}$).
2. Construct the finite undirected graph $\widehat{\mathcal{G}}_H$ on vertex set $V \times \{0, 1, \dots, H\}$ (or $V_{\mathrm{surf}} \times \{0, \dots, H\}$), with undirected edges between $(u, h)$ and $(v, h + \Delta)$ whenever $0 \le h, h + \Delta \le H$ and $u \to v$ has stack transition $\Delta \in \{-1, 0, +1\}$. Because $\mathcal{G}$ (and $M$) is symmetric, every edge in $\widehat{\mathcal{G}}_H$ is undirected.
3. By Lemma 1, $(s, t)$ is realizable in $\mathcal{G}$ (resp. $M$ accepts $w$, automatically within polynomial time $\le N(N^2+2) = |w|^{O(1)}$ since any simple path in $\widehat{\mathcal{G}}_H$ has length $< |V(\widehat{\mathcal{G}}_H)|$) **if and only if** $(s, 0)$ and $(t, 0)$ lie in the same connected component of $\widehat{\mathcal{G}}_H$.
4. The graph $\widehat{\mathcal{G}}_H$ has $|V| \cdot (H + 1) = \mathrm{poly}(n)$ vertices and is implicitly computable from the input in deterministic $O(\log n)$ space (storing a vertex takes $O(\log n)$ bits; checking adjacency runs the local check of $\mathcal{G}$ or $M$).
5. By Reingold's theorem ($\mathbf{USTCON} \in \mathbf{L}$, Reingold 2008) and closure of $\mathbf{L}$ under logspace reductions, deciding connectivity of $(s, 0)$ and $(t, 0)$ in $\widehat{\mathcal{G}}_H$ lies in $\mathbf{L}$. Hence $\mathbf{1SLogCFL} \subseteq \mathbf{L}$.

Combining with $\mathbf{L} = \mathbf{SL} \subseteq \mathbf{1SLogCFL}$ (`Corollary 4.5`) yields $\mathbf{1SLogCFL} = \mathbf{L}$. Together with $\mathbf{1LogCFL} = \mathbf{NL}$ (`Theorem 4.4`), we conclude $\mathbf{1SLogCFL} = \mathbf{1LogCFL} \iff \mathbf{L} = \mathbf{NL}$. $\square$

---

## Proof of Theorem 2: $\mathbf{1SGSLogCFL}_{\mathrm{walk}} = \mathbf{L}$

In symmetric-gap $1$-symbol realizability (§4.1–§4.2.3, replacing the erroneous word "simple" by walk, matching §4.4 and `arXiv:1204.0816v1`), a walk may visit negative heights $h \in \mathbb{Z}$. Let $P$ be a minimum-length walk from $(s, 0)$ to $(t, 0)$ in $V \times \mathbb{Z}$, with $H_{\min} = \min_i h_i \le 0$ and $H_{\max} = \max_i h_i \ge 0$. If $H_{\max} - H_{\min} \ge n^2 + 1$, pick $i_{\mathrm{peak}}$ attaining $H_{\max}$ (or $H_{\min}$, whichever differs from $0$ by more, or split relative to $0$: actually both $\max\{i < i_{\mathrm{peak}} : h_i = h\}$ and $\min\{j > i_{\mathrm{peak}} : h_j = h\}$ exist for every $h \in \{0, \dots, H_{\max} - 1\}$ if $H_{\max} > 0$, giving $H_{\max} \le n^2$, and symmetrically applying the same $(L(h), R(h))$ excision around $i_{\mathrm{trough}}$ where $h_{i_{\mathrm{trough}}} = H_{\min} < 0$ for $h \in \{H_{\min} + 1, \dots, 0\}$ gives $-H_{\min} \le n^2$). Even more simply, $P$ is valid iff $(s, 0)$ and $(t, 0)$ are connected in the undirected finite cylinder $\widehat{\mathcal{G}}_{[-n^2, n^2]}$ on $V \times \{-n^2, \dots, n^2\}$ (no positivity boundary exists, so shift invariance holds at all $h \in \mathbb{Z}$!). Since $|V \times [-n^2, n^2]| = n(2n^2 + 1)$ and $\widehat{\mathcal{G}}_{[-n^2, n^2]}$ is logspace-constructible, Reingold's theorem gives $\mathbf{1SGSLogCFL}_{\mathrm{walk}} = \mathbf{L}$. $\square$

*(Remark: Under the literal word "simple" in §4.2.3, `Theorem 4.6` fails because `arXiv:1204.0816v1` Fig. 2 exhibits a `BALANCED ST-CONNECTIVITY` instance with no simple balanced path.)*

---

## Proof of Theorem 3: Complexity of (Positive) Balanced $ST$-Connectivity

### Part (a): Unbounded-length versions are $\mathbf{L}$-complete
Membership in $\mathbf{L}$ follows directly from Theorems 1–2 (since symmetric `{+1, -1, 0}` edges match `{push, pop, eps}`). Conversely, any undirected graph $H$ (with all edges undirected/neutral, weight $0$) is an instance of `USTCON`, giving $\mathbf{L}$-hardness under logspace (even $\mathbf{AC}^0$) projections. $\square$

### Part (b): Literal `(of length at most n)` versions (§4.4) are $\mathbf{NL}$-complete

1. **Membership in $\mathbf{NL}$:** An $\mathbf{NL}$-machine nondeterministically guesses a walk $v_0 = s, v_1, \dots, v_\ell = t$ of length $\ell \le n = |V|$, tracking step count $\ell \in [0, n]$ and net balance $h \in [-n, n]$ (requiring $h \ge 0$ at every step in the positive variant) in $O(\log n)$ space, accepting iff $h = 0$ at $t$.

2. **$\mathbf{NL}$-hardness:** We first reduce $\mathbf{NL}$-complete directed `ST-CONNECTIVITY` on a layered DAG $D = (V_0 \sqcup V_1 \sqcup \dots \sqcup V_d, A)$ ($s \in V_0, t \in V_d$, all edges $V_i \to V_{i+1}$, padded with isolated vertices if needed so $m = |V(D)| > d \ge 1$) to undirected bounded distance `dist_H(s, t) <= d` (`H` = underlying undirected graph of $D$): any walk in $H$ from $V_0$ to $V_d$ changes layer index by $\pm 1$ per step, so it has length $\ge d$, and achieves length $\le d$ iff it steps strictly forward $V_0 \to V_1 \to \dots \to V_d$, i.e., iff $s \leadsto t$ in $D$.

   Now, given $(H, s, t, d)$ with $m = |V(H)| > d \ge 1$:
   - Pad $H$ with $r \in \{0, 1, 2\}$ isolated vertices so $m' := m + r$ satisfies $m' + 2 - d \equiv 0 \pmod 3$, and set
     $$B := \frac{m' + 2 - d}{3} \ge 1.$$
   - Construct the directed graph $G = (V_G, E_G)$ as follows:
     - All edges of $H$ are undirected (neutral, weight $0$): both $(u, v)$ and $(v, u)$ lie in $E_G$.
     - Add a directed chain of $B$ new vertices $p_0, p_1, \dots, p_{B-1}$ with directed edges $p_0 \to p_1 \to \dots \to p_{B-1} \to s$ (so each step $p_{i-1} \to p_i$ is forward/$+1$, and backward is $-1$; set $p_B := s$, source $S := p_0$).
     - At $t$, attach two new vertices $u_1, u_2$ forming a triangle $T_3$ with $u_0 := t$: undirected (neutral) edges $u_0 \leftrightarrow u_1$ and $u_1 \leftrightarrow u_2$, and a single **directed** edge $u_0 \to u_2$ (so $u_0 \to u_2$ is forward/$+1$ and $u_2 \to u_0$ is backward/$-1$). Set target $T := u_0 = t$.
   - Notice $N := |V_G| = m' + B + 2 = 4B + d$.

   **Correctness ($\implies$):** If $\mathrm{dist}_H(s, t) \le d$, take $p_0 \to p_1 \to \dots \to p_B = s$ ($B$ steps, height $+B$), follow a shortest $s$–$t$ path in $H$ ($\mathrm{dist}_H(s, t)$ neutral steps, height stays $+B$), and traverse $u_0 \to u_1 \to u_2 \to u_0$ $B$ times ($3B$ steps, height drops $B \to B-1 \to \dots \to 0$). This walk is positive balanced (every prefix height $\in [0, B]$) and has length $4B + \mathrm{dist}_H(s, t) \le 4B + d = N$.

   **Correctness ($\impliedby$):** Let $W$ be **any** balanced (not even necessarily positive) walk from $S = p_0$ to $T = u_0$ in $G$ of length $|W| \le N$. Define the vertex potential $\Phi(p_i) := i$ ($0 \le i \le B$) and $\Phi(v) := B$ for all $v \in V(H_{\mathrm{pad}}) \cup \{u_1, u_2\}$. Every edge not equal to $(u_0, u_2)$ satisfies $\Delta h = \Delta \Phi$ when traversed in either direction, while $u_0 \to u_2$ has $\Delta h = +1, \Delta \Phi = 0$ and $u_2 \to u_0$ has $\Delta h = -1, \Delta \Phi = 0$. Letting $N_+$ and $N_-$ denote the counts of traversals of $u_0 \to u_2$ and $u_2 \to u_0$ respectively along $W$:
   $$0 = h_{\mathrm{end}} - h_{\mathrm{start}} = \Phi(T) - \Phi(S) + N_+ - N_- = B + N_+ - N_- \implies N_- = B + N_+ \ge B.$$
   Partition the edges of $W$ into three disjoint sets:
   1. *Chain edges $\{p_{i-1}, p_i\}$:* Since $W$ starts at $p_0$ and reaches $p_B = s$ (indeed, it reaches $u_2 \in T_3$), $W$ traverses $\ge B$ chain edges.
   2. *$H$-edges:* Since $s = p_B$ separates the chain from $H \cup T_3$ and $t = u_0$ separates $T_3$ from $H$, $W$ must cross $H$ from $s$ to $t$ at least once, using $\ge \mathrm{dist}_H(s, t)$ edges of $H$.
   3. *Triangle $T_3$ edges:* $W$ enters $T_3$ at $u_0$ and terminates at $u_0$, performing $N_-$ traversals of $u_2 \to u_0$. Preceding each of these $N_-$ traversals of $u_2 \to u_0$, the walk must traverse a subwalk inside $T_3$ from $u_0$ to $u_2$; each such $u_0 \leadsto u_2$ excursion either uses $u_0 \to u_2$ directly ($\ge 1$ edge, contributing to $N_+$) or avoids $u_0 \to u_2$ ($\ge 2$ edges via $u_0 \to u_1 \to u_2$). Letting $K_1 \le N_+$ and $K_2$ be the counts of these two types of excursions ($K_1 + K_2 \ge N_-$), the total number of $T_3$-steps in $W$ is at least
      $$N_- + K_1 + 2K_2 \ge N_- + 2N_- - K_1 \ge 3N_- - N_+ = 3(B + N_+) - N_+ = 3B + 2N_+ \ge 3B.$$
   Summing all three disjoint edge sets gives
   $$|W| \ge B + \mathrm{dist}_H(s, t) + 3B = 4B + \mathrm{dist}_H(s, t).$$
   Since $|W| \le N = 4B + d$, it follows that $\mathrm{dist}_H(s, t) \le d$.

   The construction of $G$ runs in $O(\log n)$ deterministic space. Therefore both $\mathrm{POSITIVE\text{ }BALANCED\text{ }ST\text{-}CONNECTIVITY}_{\le n}$ and $\mathrm{BALANCED\text{ }ST\text{-}CONNECTIVITY}_{\le n}$ are $\mathbf{NL}$-complete. Finally, for the positive-balanced Fig. 2 witness ($k$-edge push chain $0 \to \dots \to k$ followed by a $k$-cycle at $k$ with $k-1$ neutral edges and $1$ pop edge), $n = 2k$, a positive balanced walk from $0$ to $k$ exists (via $k$ laps, length $k^2 + k = \Theta(n^2)$), yet no positive balanced walk of length $\le n$ exists. $\square$
