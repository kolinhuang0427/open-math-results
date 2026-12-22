# Proof: Doubly-Exponential Lower Bound for Downward Interiors over a Fixed 3-Letter Alphabet

**Target:** `arXiv:1406.0690v4` (Prateek Karandikar, Matthias Niewerth, Philippe Schnoebelen, *On the state complexity of closures and interiors of regular languages with subwords and superwords*, *Theoretical Computer Science* **610**:91–107, 2016, `doi:10.1016/j.tcs.2015.09.028`), `sec-interior.tex` L241–245:

> *"The doubly-exponential lower bounds exhibited in Propositions 5.3 and 5.4 rely on alphabets of exponential size. It is an open question whether, in the case of a fixed alphabet, the nondeterministic state complexity of downward or upward interiors is still doubly-exponential."* *(Labels `\ref{prop-nfa-downint}` and `\ref{prop-nfa-upint}` in the LaTeX source.)*

**Answer:** **YES.** Over the fixed $3$-letter alphabet $\Sigma = \{a, b, c\}$, there exists a family of regular languages $(L_n)_{n \ge 26}$ with $\mathrm{nNFA}(L_n) \le n$ (witnessed by $\varepsilon$-free NFAs with a single initial state) such that $\mathrm{nNFA}(\mathrm{downint}\, L_n)$ is doubly-exponential:
- **Self-contained elementary bound:** $\mathrm{nNFA}(\mathrm{downint}\, L_n) \ge 2^{2^{\lfloor \sqrt{n/10} \rfloor - 2}} = 2^{2^{\Omega(\sqrt{n})}}$ for all $n \ge 262{,}440$.
- **Chebyshev sharpening:** $\mathrm{nNFA}(\mathrm{downint}\, L_n) \ge 2^{2^{\Omega(\sqrt{n \ln n})}}$ (using $\theta(x) = \Omega(x)$ and $\pi(x) = O(x / \ln x)$).
- **Immediate AFA corollary (`sec-interior.tex` L283–291):** Over the same $3$-letter alphabet, $L'_n := \Sigma^* \setminus L_n$ satisfies $\mathrm{nAFA}(L'_n) \le n$ and $\mathrm{nAFA}({\uparrow} L'_n) \ge 2^{\lfloor \sqrt{n/10} \rfloor - 2}$ for all $n \ge 262{,}440$ ($2^{\Omega(\sqrt{n \ln n})}$ via Chebyshev), also settling the fixed-alphabet ${\uparrow} L$ (AFA to AFA) entry of `table-results.tex`.

*(Convention note: in `arXiv:1406.0690v4` itself — `sec-intro.tex` L101–103 and `table-results.tex` — the bounds $2^{\Omega(n^{1/2})}$ and $2^{\Omega(n^{1/3})}$ over $|\Sigma|=2$ are called exponential lower bounds for fixed-alphabet closures; here $2^{2^{\Omega(\sqrt{n \ln n})}}$ exceeds $2^{2^{\Omega(n^{1/2})}}$ for downward interiors over $|\Sigma|=3$.)*

*(Explicit non-claims: This proof does **not** settle fixed-alphabet upward interiors $\mathrm{nNFA}(\mathrm{upint}\, L)$, fixed-alphabet $\mathrm{nAFA}({\downarrow} L)$, the binary alphabet $|\Sigma| = 2$, or whether a $2^{2^{\Omega(n)}}$ bound with inner exponent linear in $n$ holds over a fixed alphabet.)*

---

## Theorem

Fix $\Sigma = \{a, b, c\}$. For every integer $r \ge 1$, let $p_1 < p_2 < \cdots < p_r$ be the first $r$ **odd** primes ($p_1 = 3, p_2 = 5, \dots$), and set
$$M_r := \prod_{t=1}^r p_t, \qquad K_r := \frac{M_r - 1}{2}, \qquad I_r := \{1, 3, 5, \dots, 2K_r - 1\} = \{1, 3, \dots, M_r - 2\}.$$
Define the bad-word language
$$B_r := \left\{ a^{i_1} b^{j_1} c \, a^{i_2} b^{j_2} \;\middle|\; i_1, j_1, i_2, j_2 \ge 1,\; i_1 \equiv i_2 \!\!\pmod{M_r},\; j_1 \equiv j_2 \!\!\pmod{M_r},\; i_1 + j_1 \equiv 0 \!\!\pmod{M_r},\; i_1 \equiv 1 \!\!\pmod{2} \right\},$$
and let $L^{(r)} := \Sigma^* \setminus B_r$. Then:
1. $\mathrm{nNFA}(L^{(r)}) \le 11 + 5 \sum_{t=1}^r p_t$, witnessed by an $\varepsilon$-free NFA with a single initial state.
2. $\mathrm{nNFA}(\mathrm{downint}\, L^{(r)}) \ge 2^{K_r} = 2^{(M_r - 1)/2}$.

Consequently, defining $L_n := L^{(r)}$ for $n \ge 26$ by choosing $r \ge 1$ as the number of odd primes $\le 2m$ where $m := \lfloor \sqrt{n/10} \rfloor$ (for $n \ge 40$; and $r = 1$ for $26 \le n \le 39$), we obtain $\mathrm{nNFA}(L_n) \le n$ and $\mathrm{nNFA}(\mathrm{downint}\, L_n) \ge 2^{2^{\lfloor \sqrt{n/10} \rfloor - 2}}$ for all $n \ge 262{,}440$ (and $2^{2^{\Omega(\sqrt{n \ln n})}}$ via Chebyshev).

---

## 1. NFA Upper Bound (Proof of Part 1)

Fix $r \ge 1$ and write $M := M_r$, $B := B_r$, $L := L^{(r)}$. Since $p_1, \dots, p_r$ are distinct odd primes, they are pairwise coprime and $\prod_{t=1}^r p_t = M$. By the Chinese Remainder Theorem, for all integers $i_1, j_1, i_2, j_2 \ge 1$:
- $i_1 \equiv i_2 \pmod{M} \iff \forall t \in \{1, \dots, r\},\; i_1 \equiv i_2 \pmod{p_t}$;
- $j_1 \equiv j_2 \pmod{M} \iff \forall t \in \{1, \dots, r\},\; j_1 \equiv j_2 \pmod{p_t}$;
- $i_1 + j_1 \equiv 0 \pmod{M} \iff \forall t \in \{1, \dots, r\},\; i_1 + j_1 \equiv 0 \pmod{p_t}$.

Hence $L = \Sigma^* \setminus B$ equals the union of the following languages:
- $C_0 := \Sigma^* \setminus (a^+ b^+ c a^+ b^+)$;
- $C_1 := (aa)^+ b \Sigma^*$ (contains every word of $a^+ b^+ c a^+ b^+$ with $i_1$ even, and is disjoint from $B$ since every word of $B$ has $i_1$ odd);
- for each $t \in \{1, \dots, r\}$, languages $C_{2,t}, C_{3,t}, C_{4,t}$ that are disjoint from $B$ and contain every $w = a^{i_1} b^{j_1} c a^{i_2} b^{j_2} \in a^+ b^+ c a^+ b^+$ satisfying $i_1 \not\equiv i_2 \pmod{p_t}$, $j_1 \not\equiv j_2 \pmod{p_t}$, and $i_1 + j_1 \not\equiv 0 \pmod{p_t}$, respectively.

We build an $\varepsilon$-free NFA $\mathcal{A}_r = (\Sigma, Q, \delta, \{q_0\}, F)$ recognizing $L$ by sharing a single accepting initial state $q_0$ (accepting $\varepsilon \notin B$) with no incoming transitions, together with five disjoint component sub-automata (sharing only one absorbing state $z_{\mathrm{acc}}$ across $C_{4,1}, \dots, C_{4,r}$):

1. **Component 0 ($6$ states: $s_1, s_2, s_3, s_4, s_5, s_\bot$; accepting: $s_1, s_2, s_3, s_4, s_\bot$).**
   - From $q_0$: $q_0 \xrightarrow{a} s_1$, $q_0 \xrightarrow{b,c} s_\bot$.
   - $s_1 \xrightarrow{a} s_1$, $s_1 \xrightarrow{b} s_2$, $s_1 \xrightarrow{c} s_\bot$; $\quad$ $s_2 \xrightarrow{b} s_2$, $s_2 \xrightarrow{c} s_3$, $s_2 \xrightarrow{a} s_\bot$;
   - $s_3 \xrightarrow{a} s_4$, $s_3 \xrightarrow{b,c} s_\bot$; $\quad$ $s_4 \xrightarrow{a} s_4$, $s_4 \xrightarrow{b} s_5$, $s_4 \xrightarrow{c} s_\bot$;
   - $s_5 \xrightarrow{b} s_5$, $s_5 \xrightarrow{a,c} s_\bot$; $\quad$ $s_\bot \xrightarrow{a,b,c} s_\bot$.

   This is the standard complete DFA for $a^+ b^+ c a^+ b^+$ with accepting states complemented (and $q_0$ serving as its initial state). On every $w \in \Sigma^+$, Component 0 accepts $w$ iff $w \notin a^+ b^+ c a^+ b^+$.

2. **Component 1 ($3$ states: $e_0, e_1, e_{\mathrm{acc}}$; accepting: $e_{\mathrm{acc}}$).**
   - From $q_0$: $q_0 \xrightarrow{a} e_0$.
   - $e_0 \xrightarrow{a} e_1$, $e_1 \xrightarrow{a} e_0$, $e_1 \xrightarrow{b} e_{\mathrm{acc}}$, $e_{\mathrm{acc}} \xrightarrow{a,b,c} e_{\mathrm{acc}}$.

   A word $w$ is accepted here iff $w$ begins with $(aa)^+ b$. Thus it accepts every $a^{i_1} b^{j_1} c a^{i_2} b^{j_2}$ with $i_1$ even (since $j_1 \ge 1$), and rejects every $w \in B$ (since $i_1$ is odd and $w$ starts with $a^{i_1} b$).

3. **Component $2,t$ for each $t \in \{1, \dots, r\}$ ($2p_t$ states: $u_{t,d}, v_{t,d}$ for $0 \le d < p_t$; accepting: $\{v_{t,d} : 1 \le d < p_t\}$).**
   - From $q_0$: $q_0 \xrightarrow{a} u_{t,1}$ (note $p_t \ge 3$, so $1 \bmod p_t = 1$).
   - For all $0 \le d < p_t$: $u_{t,d} \xrightarrow{a} u_{t,(d+1)\bmod p_t}$, $u_{t,d} \xrightarrow{b} u_{t,d}$, $u_{t,d} \xrightarrow{c} v_{t,d}$, $v_{t,d} \xrightarrow{a} v_{t,(d-1)\bmod p_t}$, $v_{t,d} \xrightarrow{b} v_{t,d}$.

   This component is deterministic. On any $w = a^{i_1} b^{j_1} c a^{i_2} b^{j_2} \in a^+ b^+ c a^+ b^+$, its unique run visits $u_{t, i_1 \bmod p_t}$ after $a^{i_1} b^{j_1}$, moves to $v_{t, i_1 \bmod p_t}$ on $c$, and ends at $v_{t, (i_1 - i_2) \bmod p_t}$ after $a^{i_2} b^{j_2}$. Therefore it accepts $w$ iff $i_1 \not\equiv i_2 \pmod{p_t}$. In particular, it rejects every word in $B$.

4. **Component $3,t$ for each $t \in \{1, \dots, r\}$ ($2p_t$ states: $x_{t,d}, y_{t,d}$ for $0 \le d < p_t$; accepting: $\{y_{t,d} : 1 \le d < p_t\}$).**
   - From $q_0$: $q_0 \xrightarrow{a} x_{t,0}$.
   - For all $0 \le d < p_t$: $x_{t,d} \xrightarrow{a} x_{t,d}$, $x_{t,d} \xrightarrow{b} x_{t,(d+1)\bmod p_t}$, $x_{t,d} \xrightarrow{c} y_{t,d}$, $y_{t,d} \xrightarrow{a} y_{t,d}$, $y_{t,d} \xrightarrow{b} y_{t,(d-1)\bmod p_t}$.

   This component is deterministic. On any $w = a^{i_1} b^{j_1} c a^{i_2} b^{j_2} \in a^+ b^+ c a^+ b^+$, its unique run ends at $y_{t, (j_1 - j_2) \bmod p_t}$. Therefore it accepts $w$ iff $j_1 \not\equiv j_2 \pmod{p_t}$, and rejects every word in $B$.

5. **Component $4,t$ for each $t \in \{1, \dots, r\}$ ($p_t$ states: $z_{t,d}$ for $0 \le d < p_t$; plus one shared accepting state $z_{\mathrm{acc}}$).**
   - From $q_0$: $q_0 \xrightarrow{a} z_{t,1}$.
   - For all $0 \le d < p_t$: $z_{t,d} \xrightarrow{a,b} z_{t,(d+1)\bmod p_t}$; for all $1 \le d < p_t$: $z_{t,d} \xrightarrow{c} z_{\mathrm{acc}}$ (no $c$-transition leaves $z_{t,0}$).
   - On $z_{\mathrm{acc}}$: $z_{\mathrm{acc}} \xrightarrow{a,b} z_{\mathrm{acc}}$.

   On any $w = a^{i_1} b^{j_1} c a^{i_2} b^{j_2} \in a^+ b^+ c a^+ b^+$, the unique run in Component $4,t$ reaches $z_{t, (i_1 + j_1) \bmod p_t}$ after $a^{i_1} b^{j_1}$; on $c$ it enters $z_{\mathrm{acc}}$ iff $i_1 + j_1 \not\equiv 0 \pmod{p_t}$ (otherwise it has no transition), and then loops in $z_{\mathrm{acc}}$ on $a^{i_2} b^{j_2}$. Therefore it accepts $w$ iff $i_1 + j_1 \not\equiv 0 \pmod{p_t}$, and rejects every word in $B$.

**Correctness.** Since no transition enters $q_0$ or crosses between distinct components (except into the shared state $z_{\mathrm{acc}}$, which only transitions to itself on $a, b$), a word $w \in \Sigma^*$ is accepted by $\mathcal{A}_r$ iff it is accepted by at least one component (or $w = \varepsilon$, accepted at $q_0$).
- If $w \in B$, then $w \in a^+ b^+ c a^+ b^+$ with $i_1$ odd, $i_1 \equiv i_2 \pmod{p_t}$, $j_1 \equiv j_2 \pmod{p_t}$, and $i_1 + j_1 \equiv 0 \pmod{p_t}$ for all $t$, so every component rejects $w$ (and $w \ne \varepsilon$). Thus $w \notin L(\mathcal{A}_r)$.
- If $w \notin B$, then either $w = \varepsilon$ (accepted at $q_0$), or $w \in \Sigma^+ \setminus a^+ b^+ c a^+ b^+$ (accepted by Component 0), or $w = a^{i_1} b^{j_1} c a^{i_2} b^{j_2}$ fails at least one of the conditions $i_1 \equiv 1 \pmod{2}$, $i_1 \equiv i_2 \pmod{p_t}$, $j_1 \equiv j_2 \pmod{p_t}$, $i_1 + j_1 \equiv 0 \pmod{p_t}$ (accepted by Component 1, $2,t$, $3,t$, or $4,t$, respectively). Thus $w \in L(\mathcal{A}_r)$.

Hence $L(\mathcal{A}_r) = \Sigma^* \setminus B = L$.

**State count:** $|Q| = 1 + 6 + 3 + 1 + \sum_{t=1}^r (2p_t + 2p_t + p_t) = 11 + 5 \sum_{t=1}^r p_t$. $\square$

---

## 2. Subword-Encoding Lemma and Fooling Set (Proof of Part 2)

For a word $w \in \Sigma^*$ and $\sigma \in \Sigma$, write $|w|_\sigma$ for the number of occurrences of $\sigma$ in $w$. Recall that $u \preceq w$ denotes that $u$ is a (scattered) subword of $w$.

For each subset $S \subseteq I_r = \{1, 3, \dots, 2K_r - 1\}$, define a word $u_S \in \{a, b\}^*$ by
$$u_S := b \, w_0 \, w_1 \cdots w_{K_r - 1}, \qquad w_t := \begin{cases} aabb & \text{if } 2t + 1 \in S, \\ baba & \text{if } 2t + 1 \notin S, \end{cases} \qquad (0 \le t < K_r).$$

**Lemma 1.** For every $S \subseteq I_r$:
1. $|u_S|_a = 2K_r = M_r - 1$ and $|u_S|_b = 2K_r + 1 = M_r$.
2. For every odd integer $i \in I_r$, $a^i b^{M_r - i} \preceq u_S \iff i \in S$.

*Proof.* (1) Each block $w_t$ contains exactly two $a$'s and two $b$'s, and the leading $b$ adds one $b$.

(2) For any word $u \in \{a, b\}^*$ with $|u|_b = M_r$ and any $i \in \{1, \dots, M_r - 1\}$, we have $a^i b^{M_r - i} \preceq u$ if and only if $u$ can be factored as $u = pq$ with $|p|_a \ge i$ and $|q|_b \ge M_r - i$. Since $|p|_b + |q|_b = |u|_b = M_r$, the condition $|q|_b \ge M_r - i$ is equivalent to $|p|_b \le i$. Thus:
$$a^i b^{M_r - i} \preceq u_S \iff \exists \text{ prefix } p \text{ of } u_S \text{ such that } |p|_b \le i \le |p|_a.$$

Let $q_t := b \, w_0 \cdots w_{t-1}$ for $0 \le t \le K_r$. By (1) applied to the first $t$ blocks, $|q_t|_a = 2t$ and $|q_t|_b = 2t + 1$. Check every prefix $p$ of $u_S$:
- For $p = \varepsilon$: $(|p|_a, |p|_b) = (0, 0)$, so no $i \in I_r$ (since $i \ge 1$) satisfies $|p|_b \le i \le |p|_a$.
- For $p = q_0 = b$: $(|p|_a, |p|_b) = (0, 1)$, so $|p|_a < |p|_b$ and no $i$ qualifies.
- For $p = q_t v$ where $0 \le t < K_r$ and $v$ is a nonempty prefix of $w_t$:
  - If $2t + 1 \notin S$, then $w_t = baba$, so for $v \in \{b, ba, bab, baba\}$ the pairs $(|p|_a, |p|_b)$ are $(2t, 2t+2)$, $(2t+1, 2t+2)$, $(2t+1, 2t+3)$, and $(2t+2, 2t+3)$. In all four cases $|p|_a < |p|_b$, so no integer $i$ qualifies.
  - If $2t + 1 \in S$, then $w_t = aabb$, so for $v \in \{a, aa, aab, aabb\}$ the pairs $(|p|_a, |p|_b)$ are $(2t+1, 2t+1)$, $(2t+2, 2t+1)$, $(2t+2, 2t+2)$, and $(2t+2, 2t+3)$. The sets of integers $i$ satisfying $|p|_b \le i \le |p|_a$ are $\{2t+1\}$, $\{2t+1, 2t+2\}$, $\{2t+2\}$, and $\emptyset$, whose union is $\{2t+1, 2t+2\}$. The **unique odd integer** in this union is $2t + 1$.

Therefore, an odd integer $i \in I_r$ satisfies $|p|_b \le i \le |p|_a$ for some prefix $p$ of $u_S$ if and only if $i \in S$. $\square$

**Lemma 2.** For all subsets $S, T \subseteq I_r$, writing $\overline{T} := I_r \setminus T$,
$$u_S \, c \, u_{\overline{T}} \in \mathrm{downint}\, L^{(r)} \iff S \subseteq T.$$

*Proof.* By definition, $w \in \mathrm{downint}\, L^{(r)}$ iff no subword $u \preceq w$ lies in $B_r$. Write $w := u_S c u_{\overline{T}}$. Since $u_S, u_{\overline{T}} \in \{a, b\}^*$, the word $w$ contains **exactly one** occurrence of $c$, and every word $u = a^{i_1} b^{j_1} c a^{i_2} b^{j_2} \in B_r$ also contains exactly one occurrence of $c$. Therefore any subword embedding of $u$ into $w$ must match the unique $c$'s, giving
$$a^{i_1} b^{j_1} c \, a^{i_2} b^{j_2} \preceq u_S \, c \, u_{\overline{T}} \iff a^{i_1} b^{j_1} \preceq u_S \;\text{ and }\; a^{i_2} b^{j_2} \preceq u_{\overline{T}}.$$

Suppose $a^{i_1} b^{j_1} c a^{i_2} b^{j_2} \in B_r$ embeds into $w$. By Lemma 1(1), $|u_S|_a = |u_{\overline{T}}|_a = M_r - 1$ and $|u_S|_b = |u_{\overline{T}}|_b = M_r$, so
$$1 \le i_1, i_2 \le M_r - 1 \qquad\text{and}\qquad 1 \le j_1, j_2 \le M_r.$$
- Since $i_1 \equiv i_2 \pmod{M_r}$ and $|i_1 - i_2| \le M_r - 2 < M_r$, we must have $i_1 = i_2$.
- Since $j_1 \equiv j_2 \pmod{M_r}$ and $|j_1 - j_2| \le M_r - 1 < M_r$, we must have $j_1 = j_2$.
- Since $i_1 + j_1 \equiv 0 \pmod{M_r}$ and $2 \le i_1 + j_1 \le 2M_r - 1 < 2M_r$, we must have $i_1 + j_1 = M_r$, i.e., $j_1 = M_r - i_1$.
- Since $i_1$ is odd, $1 \le i_1 \le M_r - 1$, and $M_r$ is odd (so $M_r - 1$ is even), we have $i_1 \in \{1, 3, \dots, M_r - 2\} = I_r$.

Conversely, for every $i \in I_r$, setting $i_1 = i_2 = i$ and $j_1 = j_2 = M_r - i$ satisfies $i_1, i_2 \ge 1$, $j_1, j_2 = M_r - i \ge 2 \ge 1$, $i_1 \equiv i_2$, $j_1 \equiv j_2$, $i_1 + j_1 = M_r \equiv 0 \pmod{M_r}$, and $i_1$ odd, so $a^i b^{M_r - i} c a^i b^{M_r - i} \in B_r$.

Applying Lemma 1(2) to both $u_S$ and $u_{\overline{T}}$, we obtain:
$$w \notin \mathrm{downint}\, L^{(r)} \iff \exists i \in I_r:\; (a^i b^{M_r - i} \preceq u_S \text{ and } a^i b^{M_r - i} \preceq u_{\overline{T}}) \iff \exists i \in I_r:\; (i \in S \text{ and } i \in \overline{T}) \iff S \not\subseteq T.$$
Taking negations yields Lemma 2. $\square$

**Proof of Part 2.** Let $\mathcal{A} = (\Sigma, Q, \delta, I, F)$ be any NFA recognizing $\mathrm{downint}\, L^{(r)}$ (allowing multiple initial states). For each $S \subseteq I_r$, Lemma 2 gives $u_S c u_{\overline{S}} \in \mathrm{downint}\, L^{(r)}$ (since $S \subseteq S$). Fix an accepting run of $\mathcal{A}$ on $u_S c u_{\overline{S}}$, and let $q_S \in Q$ be the state visited immediately after reading the prefix $u_S$.

Suppose $q_S = q_T$ for some $S, T \subseteq I_r$. Splicing the prefix run of $u_S$ (from an initial state in $I$ to $q_S$) with the suffix run of $c u_{\overline{T}}$ (from $q_T = q_S$ to an accepting state in $F$) yields an accepting run on $u_S c u_{\overline{T}}$, so $u_S c u_{\overline{T}} \in \mathrm{downint}\, L^{(r)}$, giving $S \subseteq T$ by Lemma 2. Symmetrically, splicing $u_T$ with $c u_{\overline{S}}$ yields $T \subseteq S$. Hence $S = T$.

Therefore the $2^{K_r}$ states $\{q_S : S \subseteq I_r\}$ are pairwise distinct, so $|Q| \ge 2^{K_r} = 2^{(M_r - 1)/2}$. $\square$

---

## 3. Asymptotic and Explicit Doubly-Exponential Bounds

For every integer $n \ge 40$, set $m := \lfloor \sqrt{n/10} \rfloor \ge 2$, let $r \ge 1$ be the number of odd primes in $[3, 2m]$ (note $3 \le 4 \le 2m$, so $r \ge 1$), and define $L_n := L^{(r)}$. (For $26 \le n \le 39$, set $r = 1$, $L_n := L^{(1)}$, giving $\mathrm{nNFA}(L_n) \le 11 + 5 \cdot 3 = 26 \le n$.)

**State-size bound.** There are exactly $m - 1$ odd integers in $[3, 2m]$ (namely $3, 5, \dots, 2m - 1$), so $r \le m - 1$ and each $p_t \le 2m$. By Part 1, for every $n \ge 40$,
$$\mathrm{nNFA}(L_n) \le 11 + 5 \sum_{t=1}^r p_t \le 11 + 5(m - 1)(2m) = 10m^2 - 10m + 11 \le 10m^2 \le n,$$
where $-10m + 11 \le 0$ holds because $m \ge 2$.

**Self-contained elementary lower bound on $M_r$.**
For any integer $m \ge 2$, the binomial theorem yields $4^m = \sum_{k=0}^{2m} \binom{2m}{k} \le (2m + 1)\binom{2m}{m}$, so $\binom{2m}{m} \ge \frac{4^m}{2m+1}$. By Legendre's formula, for every prime $p$,
$$v_p\!\left(\binom{2m}{m}\right) = \sum_{k \ge 1} \left(\left\lfloor \frac{2m}{p^k} \right\rfloor - 2\left\lfloor \frac{m}{p^k} \right\rfloor\right).$$
Each summand lies in $\{0, 1\}$ and vanishes whenever $p^k > 2m$. Setting $s := \lfloor \sqrt{2m} \rfloor \ge 2$:
- For every prime $p \le s$, let $k_0 \ge 1$ be maximal with $p^{k_0} \le 2m$; then $v_p \le k_0$, so $p^{v_p} \le p^{k_0} \le 2m$. There are at most $s$ such primes (in fact at most $s - 1$).
- For every prime $p$ with $s < p \le 2m$, we have $p \ge 3$ (since $s \ge 2$) and $p^2 \ge (s + 1)^2 > 2m$, so all terms with $k \ge 2$ vanish and $v_p \le 1$. Thus $\prod_{s < p \le 2m} p^{v_p}$ divides $M_r = \prod_{3 \le p \le 2m} p$.

Combining these gives
$$\frac{4^m}{2m + 1} \le \binom{2m}{m} \le (2m)^s \cdot M_r \implies M_r \ge \frac{4^m}{(2m + 1)(2m)^s}.$$

**Claim.** For all integers $s \ge 18$, $(s + 1)^{4(s+1)} \le 2^{s^2}$.

*Proof by induction on $s$.*
- *Base case ($s = 18$):* $19^4 = 130{,}321 < 131{,}072 = 2^{17}$, so $19^{76} = (19^4)^{19} < (2^{17})^{19} = 2^{323} < 2^{324} = 2^{18^2}$.
- *Auxiliary bound:* For all $s \ge 18$, $(s + 2)^4 \le 2^{2s - 6}$. Base case $s = 18$: $20^4 = 160{,}000 < 2^{18} < 2^{30}$. Step ($s \to s+1$): since $2(s+2)^2 - (s+3)^2 = s^2 + 2s - 1 > 0$, we have $(s+3)^4 < 4(s+2)^4 \le 4 \cdot 2^{2s-6} = 2^{2(s+1)-6}$.
- *Inductive step ($s \to s+1$):* By the binomial theorem, for every integer $k \ge 1$, $(1 + 1/k)^k = 1 + 1 + \sum_{j=2}^k \binom{k}{j} k^{-j} \le 2 + \sum_{j=2}^k \frac{1}{j!} \le 2 + \sum_{j=2}^k \frac{1}{j(j-1)} = 3 - \frac{1}{k} < 3$. Taking $k = s + 1$ gives $\left(\frac{s+2}{s+1}\right)^{4(s+1)} < 3^4 = 81 < 128 = 2^7$. Therefore,
  $$(s + 2)^{4(s+2)} = (s+1)^{4(s+1)} \cdot \left(\frac{s+2}{s+1}\right)^{4(s+1)} \cdot (s+2)^4 < 2^{s^2} \cdot 2^7 \cdot 2^{2s - 6} = 2^{(s+1)^2}. \quad\square$$

Now for any $n \ge 262{,}440$, we have $m = \lfloor \sqrt{n/10} \rfloor \ge 162$, hence $2m \ge 324 = 18^2$ and $s = \lfloor \sqrt{2m} \rfloor \ge 18$. Since $s^2 \le 2m \le (s + 1)^2 - 1$, we have $2m + 1 \le (s + 1)^2$ and $(2m)^s < (s + 1)^{2s}$, so
$$\big((2m + 1)(2m)^s\big)^2 \le (s + 1)^{4(s+1)} \le 2^{s^2} \le 2^{2m} = (2^m)^2,$$
whence $(2m + 1)(2m)^s \le 2^m$ and $M_r \ge 4^m / 2^m = 2^m$. Therefore $K_r = (M_r - 1)/2 \ge (2^m - 1)/2 \ge 2^{m - 2}$ (as $2^{m-2} \ge 1/2$ for $m \ge 1$), and Part 2 gives
$$\mathrm{nNFA}(\mathrm{downint}\, L_n) \ge 2^{K_r} \ge 2^{2^{\lfloor \sqrt{n/10} \rfloor - 2}} = 2^{2^{\Omega(\sqrt{n})}} \qquad (\forall n \ge 262{,}440).$$

**Chebyshev sharpening.** By Chebyshev's bounds $\pi(x) = O(x / \ln x)$ and $\theta(x) = \sum_{p \le x} \ln p = \Omega(x)$, choose a sufficiently small constant $c > 0$ and take $x = c\sqrt{n \ln n}$ (for sufficiently large $n$), letting $p_1, \dots, p_r$ be all odd primes $\le x$. Then
$$11 + 5 \sum_{t=1}^r p_t \le 11 + 5 x \pi(x) = 11 + O\!\left(\frac{c^2 n \ln n}{\ln(c\sqrt{n \ln n})}\right) = O(c^2 n) \le n,$$
while $\ln M_r = \theta(x) - \ln 2 = \Omega(\sqrt{n \ln n})$, yielding $K_r = (M_r - 1)/2 = 2^{\Omega(\sqrt{n \ln n})}$ and thus
$$\mathrm{nNFA}(\mathrm{downint}\, L_n) \ge 2^{2^{\Omega(\sqrt{n \ln n})}}.$$

---

## 4. Corollary: Fixed-Alphabet Lower Bound for $\mathrm{nAFA}({\uparrow} L)$

Repeating `sec-interior.tex` L283–291 verbatim with $L'_n := \Sigma^* \setminus L_n$ over $\Sigma = \{a, b, c\}$:
1. $\mathrm{nAFA}(L'_n) = \mathrm{nAFA}(L_n) \le \mathrm{nNFA}(L_n) \le n$ (since every NFA is an AFA and AFAs are complemented with zero state increase).
2. Let $A$ be an $\ell$-state AFA recognizing ${\uparrow} L'_n$. Complementing $A$ yields an $\ell$-state AFA recognizing $\Sigma^* \setminus {\uparrow}(\Sigma^* \setminus L_n) = \mathrm{downint}\, L_n$. Converting this AFA into an NFA via the powerset construction yields a $2^\ell$-state NFA recognizing $\mathrm{downint}\, L_n$.
3. Hence $2^\ell \ge \mathrm{nNFA}(\mathrm{downint}\, L_n) \ge 2^{K_r}$, giving $\ell \ge K_r \ge 2^{\lfloor \sqrt{n/10} \rfloor - 2}$ for all $n \ge 262{,}440$ (and $\ell \ge 2^{\Omega(\sqrt{n \ln n})}$ via Chebyshev). $\blacksquare$

---

## Related Work

In the preliminary conference version (*DCFS 2014*, Theorem 4.3; `arXiv:1406.0690v1`, `sec-rest-up-int.tex`), Karandikar and Schnoebelen proved a $2^{2^{\Omega(\sqrt{n})}}$ lower bound over the $3$-letter alphabet $\{0, 1, \#\}$ for **restricted** upward interiors $\mathrm{upint}_{\{\#\}}(L)$ (where only $\#$ may be inserted/deleted while $0, 1$ remain fixed). As noted in Prateek Karandikar's 2015 PhD thesis (`tel-01157502`, Section 3.4.4, pp. 37–38), that result does not settle unrestricted interiors, and the authors' Simon-congruence candidate $P_n = \Sigma^* \setminus \{w\#w : |w|=n\}$ also did not yield a doubly-exponential lower bound. By contrast, our construction settles the **unrestricted** downward interior $\mathrm{downint}\, L_n$ (and hence $\mathrm{nAFA}({\uparrow}(\Sigma^* \setminus L_n))$) over $\Sigma = \{a, b, c\}$.

---

## Verification

Running `.venv/bin/python -B -W error -u targets/karandikar-1406.0690-interior-fixed-alpha/verify.py` (pure stdlib, exact integer arithmetic, AST-audited free of `float`/`complex` constants, banned names/attrs, and true division) checks:
- **Suite 1:** Exhaustive $\mathcal{A}_1$ ($M=3$, $n=26$) exactness on all $9{,}841$ words in $\Sigma^{\le 8}$ plus longer wrapped-mod-$3$ words; structured $\mathcal{A}_2$ ($M=15$, $n=51$) and non-pattern checks; $\mathcal{A}_3$ ($M=105$, $n=86$) state count and boundary witnesses.
- **Suite 2:** Exhaustive verification of Lemmas 1 and 2 for odd $M \in \{3, 5, 7, 9\}$ and full $r = 2$ ($M=15$, $K=7$, all $128 \times 128 = 16{,}384$ pairs), plus `in_B` verification on the full $44{,}100$-tuple box $[1,14]\times[1,15]\times[1,14]\times[1,15]$ and direct `nfa_accepts(nfa2, ...)` checks on `B15` and $9{,}044$ structured box tuples (all $(i_1+j_1)\equiv 0 \pmod{15}$, all matching mod $3$, and all matching mod $5$) confirming the exact link between `build_nfa` and Lemma 2.
- **Suite 3:** Pure-integer checks of the inductive claim $(s+1)^{4(s+1)} \le 2^{s^2}$, Legendre bound, $n_r \le 10m^2 \le n$, and $K_r \ge 2^{m-2}$ for $m \ge 162$ ($n \ge 262{,}440$).
- **Suite 4:** Non-tautological duality check for $r=1$ ($M=3$, $n=26$) evaluating `nfa_accepts(nfa1, sub)` across all $2^{|w|}$ scattered subwords of every $w \in \Sigma^{\le 7}$ ($3{,}280$ words) and of all $4$ length-$11$ fooling-set words $u_S c u_{\overline{T}}$ ($S, T \subseteq \{1\}$), comparing directly against `not any(is_subword(b, w) for b in B1)` and `S <= T`.

---

## References

- P. Karandikar, M. Niewerth, Ph. Schnoebelen, *On the state complexity of closures and interiors of regular languages with subwords and superwords*, `arXiv:1406.0690v4` (2014–2015); *Theoretical Computer Science* **610**:91–107 (2016), `doi:10.1016/j.tcs.2015.09.028`.
- P. Karandikar, Ph. Schnoebelen, *On the State Complexity of Closures and Interiors of Regular Languages with Subwords*, in *Descriptional Complexity of Formal Systems (DCFS 2014)*, *LNCS* **8614**, pp. 234–245, Springer (2014), `doi:10.1007/978-3-319-09704-6_21`.
- P. Karandikar, *Subwords: automata, embedding problems, and verification* (PhD thesis, Chennai Mathematical Institute & ENS Cachan, 2015), `tel-01157502`.
