# Proof of the $\Omega(n^{2-o(1)})$ SETH / OVC Lower Bound for Optimal Hyper-Minimization

**Target:** Maletti–Quernheim (2011), *Optimal Hyper-Minimization*, `arXiv:1104.3007v1` / *IJFCS* **22**(8):1877–1891 (`doi:10.1142/S0129054111009094`), `hyper.tex` `L141–144` & `Corollary~\ref{cor:Main}` (`L911–915`).

## 1. Main Theorem

**Theorem 1.** *Let $\Sigma = \{0,1\}$ and work in the standard $O(\log n)$-bit word-RAM model (matching Hopcroft's $O(n \log n)$ DFA minimization). Assuming the Orthogonal Vectors Conjecture (OVC) — and hence assuming the Strong Exponential Time Hypothesis (SETH) via Williams (2005) — for every $\varepsilon > 0$, there is no $O(n^{2-\varepsilon})$-time algorithm (and in particular no $O(n \log n)$-time algorithm) that, given a minimal binary DFA $M = (Q, \Sigma, q_0, \delta, F)$ with $n = |Q|$ states ($m = 2n$), computes either:*
1. *a hyper-optimal DFA $N$ for $M$ (`hyper.tex L339–342`, `Corollary~\ref{cor:Main}`), or*
2. *merely the scalar optimal error count $e^*(M) = \min_{N \text{ hyper-minimal}} |L(M) \triangle L(N)|$.*

---

## 2. Reduction from Orthogonal Vectors ($\mathrm{OV}_{N, d}$)

Recall $\mathrm{OV}_{N, d}$: given lists $A = (a_0, \dots, a_{N-1})$ and $B = (b_0, \dots, b_{N-1})$ in $\{0,1\}^d$, decide whether there exist $i, j$ with $\langle a_i, b_j \rangle = \sum_{t=0}^{d-1} a_i[t] b_j[t] = 0$. Under SETH (Williams 2005), for every $\varepsilon > 0$ there is $c > 0$ such that $\mathrm{OV}_{N, \lceil c \log_2 N \rceil}$ requires $\Omega(N^{2-\varepsilon})$ time; OVC asserts the same for $d = \omega(\log N)$ (e.g. $d = \lceil \log_2^2 N \rceil$).

### Step 1: Sentinel, Collision-Free Padding, and Weight Equalization

Given $(A, B) \in (\{0,1\}^d)^N \times (\{0,1\}^d)^N$, set $d' = d + 2$ and define:
$$a_i' := (a_i, 1, 0) \in \{0,1\}^{d'}, \qquad b_j' := (b_j, 0, 1) \in \{0,1\}^{d'}, \qquad b^* := (0^d, 1, 1) \in \{0,1\}^{d'}.$$
Then for all $i, j$:
$$\langle a_i', b_j' \rangle = \langle a_i, b_j \rangle \in \mathbb{N}_{\ge 0}, \qquad \langle a_i', b^* \rangle = 1.$$
Let $N' = 2^h$ be the smallest power of $2$ with $N' \ge \max(N+1, 4)$ ($h \ge 2$, $N' < 2(N+4)$). Pad $A' = (a_0', \dots, a_{N'-1}')$ by repeating $a_0'$ for $i \ge N$, and pad $B' = (b_0', \dots, b_{N'-1}')$ by taking $b_0', \dots, b_{N-1}'$ followed by $N' - N$ copies of $b^*$. Clearly $B'$ contains no orthogonal partner for $a_i'$ unless $B$ already does, and $a_0' \in A'$ already appears at $i=0$, so $\mathrm{OV}(A, B)$ holds iff $\exists i, j \in \{0,\dots,N'-1\}$ with $\langle a_i', b_j' \rangle = 0$; otherwise $\min_{j} \langle a_i', b_j' \rangle = 1$ for every $i \in \{0,\dots,N'-1\}$ (attained by $b^*$).

Set $D = 2d'$ and lift every vector to $\{0,1\}^D$:
$$\tilde{a}_i := (a_i',\, 0^{d'}), \qquad \tilde{b}_j := (\overline{b_j'},\, 1^{|b_j'|}\, 0^{d' - |b_j'|}),$$
where $\overline{b_j'} = (1 - b_j'[t])_{t=0}^{d'-1}$ and $|b_j'| = \sum_t b_j'[t] \ge 1$. Two key properties hold for all $i, j$:
1. **Exact affine inner-product identity:**
   $$\mathrm{Hamming}(\tilde{a}_i, \tilde{b}_j) = \mathrm{Hamming}(a_i', \overline{b_j'}) + |b_j'| = (d' - |a_i'| - |b_j'| + 2\langle a_i', b_j'\rangle) + |b_j'| = d' - |a_i'| + 2\langle a_i', b_j' \rangle \le D.$$
2. **Collision-freedom:** Since $|b_j'| \ge 1$ for all $j$, the bit at index $d'$ of $\tilde{b}_j$ is always $1$, whereas bit $d'$ of $\tilde{a}_i$ is always $0$. Hence $\tilde{a}_i \neq \tilde{b}_j$ for all $i, j \in \{0, \dots, N'-1\}$ (even if $a_i = 1^d$ and $b_j = 0^d$).

### Step 2: Binary DFA Construction $M = (Q, \{0,1\}, q_0, \delta, F)$

Let $W = D + 1$. Construct $M$ over $\Sigma = \{0,1\}$ with $n_{\mathrm{raw}} = O(Nd)$ states as follows:
- **Sinks & Tag Gadget:**
  - $\bot \notin F$ with $\delta(\bot, 0) = \delta(\bot, 1) = \bot$ ($L(\bot, M) = \emptyset$);
  - $\top \in F$ with $\delta(\top, 0) = \delta(\top, 1) = \top$ ($L(\top, M) = \Sigma^*$);
  - $\mathrm{one} \in F$ with $\delta(\mathrm{one}, 0) = \delta(\mathrm{one}, 1) = \bot$ ($L(\mathrm{one}, M) = \{\varepsilon\}$);
  - $\mathrm{tag}_0 \notin F$ with $\delta(\mathrm{tag}_0, 0) = \mathrm{chain}_0$, $\delta(\mathrm{tag}_0, 1) = \bot$, and $\mathrm{chain}_0, \dots, \mathrm{chain}_{W-1} \in F$ with $\delta(\mathrm{chain}_k, 0) = \bot$, $\delta(\mathrm{chain}_k, 1) = \mathrm{chain}_{k+1}$ ($k < W-1$), $\delta(\mathrm{chain}_{W-1}, 1) = \bot$. Thus $L(\mathrm{tag}_0, M) = \{0 1^k : 0 \le k < W\}$ and $L(\mathrm{chain}_k, M) = \{1^j : 0 \le j < W - k\}$.
- **Vector Gadgets $s(v)$ for each $v \in \{\tilde{a}_0, \dots, \tilde{a}_{N'-1}, \tilde{b}_0, \dots, \tilde{b}_{N'-1}\}$:**
  - $s(v) \notin F$ has $\delta(s(v), 1) = \mathrm{tag}_0$ and $\delta(s(v), 0) = \mathrm{entry}(v)$.
  - $\mathrm{entry}(v) \notin F$ has $\delta(\mathrm{entry}(v), 1) = \bot$ and $\delta(\mathrm{entry}(v), 0) = \mathrm{vec}_0(v)$.
  - $\mathrm{vec}_t(v) \notin F$ ($0 \le t < D$) has $\delta(\mathrm{vec}_t(v), 1) = \mathrm{one}$ if $v[t] = 1$ else $\bot$, and $\delta(\mathrm{vec}_t(v), 0) = \mathrm{vec}_{t+1}(v)$ ($t < D-1$) or $\bot$ ($t = D-1$).
  - Hence $L(s(v), M) = \{101^k : 0 \le k < W\} \sqcup \{000^t 1 : 0 \le t < D,\, v[t] = 1\}$ is finite of size $\le W + D$, so every pair of finite-language states in $M$ is almost-equivalent ($\sim$).
- **Kernel Cycle $r_0, \dots, r_{N'-1}$ and Anchors $u_0, \dots, u_{N'-1}$ (all non-final):**
  - $\delta(r_j, 0) = r_{(j+1) \bmod N'}$, $\delta(r_j, 1) = u_j$;
  - $\delta(u_j, 0) = s(\tilde{b}_j)$, $\delta(u_0, 1) = \top$, and $\delta(u_j, 1) = \bot$ for $j \in \{1, \dots, N'-1\}$.
- **Preamble Binary Tree $T$ and Initial State $q_0$ (all non-final):**
  - Complete binary tree $T$ of depth $h$ with nodes $v_\pi$ ($\pi \in \{0,1\}^{\le h}$): for $|\pi| < h$, $\delta(v_\pi, \sigma) = v_{\pi\sigma}$; the $N'$ leaves $p_i := v_{\mathrm{bin}_h(i)}$ ($0 \le i < N'$) satisfy $\delta(p_i, 0) = s(\tilde{a}_i)$ and $\delta(p_i, 1) = r_i$.
  - $\delta(q_0, 0) = v_\varepsilon$ (root of $T$) and $\delta(q_0, 1) = r_0$.

Every state is reachable from $q_0$ (`1 0^j 1 0` reaches $s(\tilde{b}_j)$, `0 bin_h(i) 0` reaches $s(\tilde{a}_i)$). Run Hopcroft's algorithm in $O(n_{\mathrm{raw}} \log n_{\mathrm{raw}}) = O(Nd \log(Nd))$ time to obtain the minimal DFA $M_{\min} = (Q_{\min}, \{0,1\}, [q_0], \delta_{\min}, F_{\min})$ with $n = |Q_{\min}| \le n_{\mathrm{raw}} = O(Nd)$.

---

## 3. Structural Verification of $M_{\min}$

We prove five exact invariants (`hyper.tex` `L186–188`, `L236–240`, `L597–600`):

**Lemma 1 (Kernel vs. Preamble).** *In $M_{\min}$, $\Ker(M_{\min})$ consists precisely of $[r_j], [u_j], [s(\tilde{b}_j)], [\mathrm{entry}(\tilde{b}_j)], [\mathrm{vec}_t(\tilde{b}_j)], [\mathrm{tag}_0], [\mathrm{chain}_k], [\mathrm{one}], [\bot], [\top]$, whereas $[q_0]$, every $[v_\pi]$ ($|\pi| \le h$), and $[s(\tilde{a}_i)]$ (plus any $\mathrm{entry}(\tilde{a}_i), \mathrm{vec}_t(\tilde{a}_i)$ not equal to a suffix of some $\tilde{b}_j$) lie in $\Pre(M_{\min})$.*

*Proof.* Every $r_j$ lies on the cycle $r_0 \to \dots \to r_{N'-1} \to r_0$, and every state reachable from $\{r_j\}$ is in $\Ker(M_{\min})$. Conversely, $q_0$ has in-degree $0$; each $v_\pi$ is reached only via its unique prefix $0\pi$ from $q_0$ (so $w_{v_\pi} = 1$); and $s(\tilde{a}_i)$ could only enter $\Ker$ if $s(\tilde{a}_i) \equiv s(\tilde{b}_j)$ for some $j$, impossible because $L(s(v), M) \cap 000^*1$ recovers $v$ uniquely and $\tilde{a}_i \neq \tilde{b}_j$ by collision-freedom. Similarly, if $\tilde{a}_i = \tilde{a}_{i'}$ then Hopcroft merges $s(\tilde{a}_i)$ and $s(\tilde{a}_{i'})$ into a single preamble state $[s(v)] \in \Pre(M_{\min})$ with access path count $w_{[s(v)]} = |\{i : \tilde{a}_i = v\}|$. $\square$

**Lemma 2 (Pairwise Non-Almost-Equivalence on $\{[q_0]\} \cup T \cup \{[r_j]\}$).** *No two distinct states among $\{[q_0]\} \cup \{[v_\pi] : \pi \in \{0,1\}^{\le h}\} \cup \{[r_0], \dots, [r_{N'-1}]\}$ are almost-equivalent ($\sim$) — hence in particular none are Myhill–Nerode equivalent ($\equiv$), so $[q_0]$, all $[v_\pi]$, and all $[r_j]$ remain pairwise distinct in $M_{\min}$ — and none of $[q_0], [v_\pi]$ is almost-equivalent to any state in $\Ker(M_{\min})$.*

*Proof.* All finite-language states (`bot`, `one`, `tag_0`, `chain_k`, `vec_*`, `s(*)`, and `u_j` for $j \ge 1$) have finite languages of string length $\le W + 2$. Meanwhile:
1. **$[r_j] \not\sim [r_{j'}]$ ($j \neq j'$):** For $m \in \mathbb{N}$, $L(r_j) \cap 0^* 11 \Sigma^* = \{0^{((N'-j) \bmod N') + m N'} 11 w : w \in \Sigma^*\}$, which are infinite and pairwise disjoint across $j \in \{0,\dots,N'-1\}$. Thus $r_j \not\sim r_{j'}$ and $r_j$ is not almost-equivalent to any finite-language state, nor to $u_0$ (whose $0^+$-strings have length $\le D + 3$), nor to $\top$ (which accepts $0^{((N'-j+1) \bmod N') + m N'} 11 0^{D+5}$).
2. **Leaves $[p_i] \not\sim [p_{i'}]$ ($i \neq i'$):** $\delta(p_i, 1) = r_i \not\sim r_{i'} = \delta(p_{i'}, 1)$, and $\sim$ is a congruence (`hyper.tex L239`).
3. **Tree nodes $[v_{\pi_1}] \not\sim [v_{\pi_2}]$:** If $|\pi_1| = |\pi_2| < h$ with $\pi_1 \neq \pi_2$, then $0^{h - |\pi_1|} 1$ transitions to distinct leaves' $1$-children $r_i \not\sim r_{i'}$. If $|\pi_1| < |\pi_2| \le h$, let $k_1 = h - |\pi_1| > k_2 = h - |\pi_2| \ge 0$. Following $0^{k_2} 1$ from $v_{\pi_2}$ reaches some $r_j$, and appending $0^{k_1 - k_2 - 1} 1$ reaches $u_{(j + k_1 - k_2 - 1) \bmod N'}$ (finite $0^+$-part); from $v_{\pi_1}$, the same string $0^{k_2} 1 0^{k_1 - k_2 - 1} 1$ has length $k_1 + 1$, reaches a leaf $p_m$ after $k_1$ symbols, and on the final $1$ reaches $r_m$ (infinite $0^+ 11 \Sigma^*$-part).
4. **$[v_\pi]$ ($|\pi| \le h$) vs. $\Ker(M_{\min})$:** Every $v_\pi$ has infinite $0^+$-part (since $0^{h-|\pi|}1$ reaches $r_m$), separating it from all finite-language states and $u_0$, and rejects $0^{h-|\pi|} 1 0^{N'-m+1 + tN'} 1 0^{D+5}$ for all $t \ge 0$, separating it from $\top$. Against $r_j$: if $|\pi| = h$ ($p_i$), $1$-transitions are $r_i \not\sim u_j$; if $k = h - |\pi| \ge 1$, the string $1 0^{k-1} 1$ maps $v_\pi$ to some $r_m$, while $r_j$ moves via $u_j$ either into finite strings (when $j \neq 0$ or $k \ge 2$) or (when $j = 0, k = 1$) via $11 \mapsto \top$ accepting all of $11 0^* 11 \Sigma^*$ where $r_m$ misses infinitely many shifts.
5. **$[q_0]$ vs. $\{[v_\pi]\} \cup \Ker(M_{\min})$:** Against $p_0$ (both have $1$-child $r_0$): on input $0$, $\delta(q_0, 0) = v_\varepsilon$ while $\delta(p_0, 0) = s(\tilde{a}_0)$ (finite language), and $v_\varepsilon \not\sim s(\tilde{a}_0)$ because $0^h 1$ takes $v_\varepsilon$ to $r_0$ (infinite); hence $q_0 \not\sim p_0$. Against $p_i$ ($i \ge 1$): $1$-children are $r_0 \not\sim r_i$. Against $v_\pi$ ($|\pi| < h$): consider the string $w_\pi := 0^{h - |\pi|} 1 0^{|\pi|} 1$ of length $h + 2$ (note $h - |\pi| \ge 1$). From $q_0$, the leading $0$ enters $v_\varepsilon$ (depth $0$), the next $h$ symbols $0^{h - |\pi| - 1} 1 0^{|\pi|}$ reach a leaf $p_{m_1}$ at depth $h$, and the final $1$ reaches $r_{m_1}$ (infinite $0^+ 11 \Sigma^*$-part). From $v_\pi$, the prefix $0^{h - |\pi|} 1$ already reaches a leaf then $r_{m_2}$, $0^{|\pi|}$ steps around the cycle to $r_{(m_2 + |\pi|) \bmod N'}$, and the final $1$ enters $u_{(m_2 + |\pi|) \bmod N'}$ (whose $0^+$-part has finite length $\le D + 3$). Thus $w_\pi 0^{D+5+tN'} 11 \Sigma^*$ separates $L(q_0)$ from $L(v_\pi)$ for all $t \ge 0$. Finally, against $\Ker(M_{\min})$: $q_0$ has infinite $0$-part ($v_\varepsilon$), separating it from finite states and $u_0$; rejects `1 0 1 0^{D+5}`, separating it from $\top$; and has $1$-child $r_0$ vs $r_j$'s $1$-child $u_j$ (finite `0`-part), separating it from every $r_j$. $\square$

**Lemma 3 (Hamming Metric & Margin Separation inside $K_{[s(\tilde{a}_i)]}$).** *Let $K := \{q \in \Ker(M_{\min}) : q \sim [s(\tilde{a}_i)]\}$ (the same kernel block for all $i$). Then:*
1. *$K = \{[s(\tilde{b}_j)] : 0 \le j < N'\} \cup \{[\bot], [\mathrm{one}], [\mathrm{tag}_0], [\mathrm{chain}_k], [\mathrm{vec}_t(\tilde{b}_j)], [\mathrm{entry}(\tilde{b}_j)], [u_j] (j \ge 1)\}$.*
2. *For every $i, j$, $E_{[s(\tilde{a}_i)], [s(\tilde{b}_j)]} = \mathrm{Hamming}(\tilde{a}_i, \tilde{b}_j) \le D$.*
3. *For every $q \in K \setminus \{[s(\tilde{b}_0)], \dots, [s(\tilde{b}_{N'-1})]\}$, $E_{[s(\tilde{a}_i)], q} \ge W = D + 1 > D$.*

*Proof.* Every state in $K$ has finite language, and only $[s(\tilde{b}_j)]$ accepts the $W$ strings $\{101^k : 0 \le k < W\}$ (`tag_0` accepts $\{01^k\}$; `chain_k` accepts $\{1^j\}$; `entry`/`vec_t` accept only strings starting with $0$ or $1$ without `10`; `u_j` ($j \ge 1$) accepts only strings starting with $0$; `one` accepts $\{\varepsilon\}$; `bot` accepts $\emptyset$). Because every $[s(v)]$ shares the exact tag set $\{101^k : 0 \le k < W\}$ and differs only on $\{000^t 1\}$, $E_{[s(\tilde{a}_i)], [s(\tilde{b}_j)]} = \mathrm{Hamming}(\tilde{a}_i, \tilde{b}_j) \le D$, whereas any $q \in K \setminus \{[s(\tilde{b}_j)]\}$ disagrees with $[s(\tilde{a}_i)]$ on all $W = D + 1$ strings $\{101^k : 0 \le k < W\}$. $\square$

---

## 4. Optimality Transfer & Runtime Analysis

By Lemma 2, in $M_{\min}$ we have $K_{[q_0]} = \emptyset$, and $P_\sim = \{B \in [Q_{\min}]_\sim : B \subseteq \Pre(M_{\min})\}$ contains each $[v_\pi]$ ($|\pi| \le h$) as a **singleton block** $\{[v_\pi]\}$ (while any $[s(\tilde{a}_i)]$ and its $\mathrm{entry}$/$\mathrm{vec}_t$ states have nonempty kernel class $K \neq \emptyset$, so they are **not** in $P_\sim$, and once every $\mu([p_i], 0)$ redirects to $\Ker(M_{\min})$ they become unreachable and are pruned). Moreover, every $p_i$ has unique access path $0 \cdot \mathrm{bin}_h(i)$ from $q_0$, so $w_{[p_i]} = 1$.

By `Lemma~\ref{lm:Part}`, `Theorem~\ref{thm:Struc}`, and `Lemma~\ref{lm:Trans}` (`hyper.tex L613–621, L254–268, L794–825`):
- **Outputting a hyper-optimal DFA $N = (P, \{0,1\}, p_0, \mu, G)$:** Because every node in $\{[q_0]\} \cup T$ is a singleton block in $P_\sim$ with $K = \emptyset$ and `Theorem~\ref{thm:Struc}` guarantees $\underline{\mu}(p_0, w) \sim \underline{\delta}_{\min}([q_0], w)$ for all $w$, the state $\hat{p}_i := \underline{\mu}(p_0, 0 \cdot \mathrm{bin}_h(i)) \in \Pre(N)$ is uniquely determined, and hyper-minimality of $N$ forces $\mu(\hat{p}_i, 0) \in \Ker(N)$. Global optimality (`Lemma~\ref{lm:Part}` + `Lemma~\ref{lm:Trans}` with $w_{[p_i]} = 1$) forces $\mu(\hat{p}_i, 0)$ to minimize $E_{[s(\tilde{a}_i)], q}$ over $q \in K$. By Lemma 3, $\mu(\hat{p}_i, 0)$ must be the isomorphic copy of $[s(\tilde{b}_{j^*(i)})]$ minimizing $\mathrm{Hamming}(\tilde{a}_i, \tilde{b}_j) = d' - |a_i'| + 2\langle a_i', b_j'\rangle$. Walking `00 0^t 1` ($0 \le t < D$) from $\mu(\hat{p}_i, 0)$ in $N$ recovers $b_{j^*(i)}'$ in $O(d)$ time per $i$ ($O(Nd)$ total), solving $\mathrm{OV}_{N, d}$.
- **Outputting only the scalar optimal error count $e^*(M_{\min})$:** Every block $B \in P_\sim$ is a singleton $\{[v_\pi]\}$ (so `CompFinality` adds $0$ errors), every internal node $v_\pi$ ($|\pi| < h$) transitions only to $K = \emptyset$ ($0$ errors), every leaf $[p_i]$ has $K_{\delta([p_i], 1)} = \{[r_i]\}$ ($0$ errors), and each $[p_i]$ contributes $\min_{j} \mathrm{Hamming}(\tilde{a}_i, \tilde{b}_j)$ on input $0$. Summing over $i = 0, \dots, N'-1$:
  $$e^*(M_{\min}) = \underbrace{\sum_{i=0}^{N'-1} (d' - |a_i'|)}_{S_0} + 2 \sum_{i=0}^{N'-1} \min_{0 \le j < N'} \langle a_i', b_j' \rangle.$$
  Because $\min_j \langle a_i', b_j'\rangle \in \{0, 1\}$ (attaining $1$ at $b^*$, and $0$ iff $\exists j < N$ with $\langle a_i, b_j\rangle = 0$), we have $e^*(M_{\min}) = S_0 + 2N'$ if $(A,B)$ has **no** orthogonal pair, and $e^*(M_{\min}) \le S_0 + 2N' - 2$ if $(A,B)$ **has** an orthogonal pair. Computing $S_0$ takes $O(Nd)$ time.

**Word-RAM Runtime:** Building $M$ takes $O(Nd)$ time; Hopcroft minimization takes $O(Nd \log(Nd))$ time; all state counts, weights ($w \le N'$), and error counts ($E \le W = O(d)$) fit in $O(\log N)$-bit machine words. When $d = c \log N$ (SETH) or $d = \log^2 N$ (OVC), $n = O(Nd) = \tilde{O}(N)$, so any $O(n^{2-\varepsilon})$ Optimal Hyper-Minimization algorithm yields an $\tilde{O}(N^{2-\varepsilon})$ algorithm for $\mathrm{OV}_{N,d}$, refuting OVC and SETH. $\blacksquare$
