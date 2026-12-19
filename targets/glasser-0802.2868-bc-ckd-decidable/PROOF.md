# Proof: Uniform Decidability of `BC(C_k^d)` for All `k ≥ 0` and `d ≥ 1`

**Target:** `targets/glasser-0802.2868-bc-ckd-decidable`
**Primary Source:** Christian Glaßer, Heinz Schmitz, and Victor L. Selivanov, *"Efficient Algorithms for Membership in Boolean Hierarchies of Regular Languages"*, `arXiv:0802.2868v1` [cs.CC], STACS 2008 (`ECCC TR07-094`; journal *Theoret. Comput. Sci.* 646, 2016, `doi:10.1016/j.tcs.2016.07.017`), §2.2, lines 618–619:

> For $d > 1$ it is not known whether $\mathrm{BC}(\mathcal{C}_k^d)$ is decidable. However, we expect that this can be shown by generalizing the proof in [stern85].

## Main Theorem

**Theorem 1.** Let $A$ be a finite alphabet ($|A| \ge 1$). There is an explicit algorithm that, given integers $k \ge 0$, $d \ge 1$, and a complete deterministic finite automaton (DFA) $M = (A, Z, \delta, s_0, F)$ accepting a regular language $L = L(M) \cap A^+ \subseteq A^+$, decides whether $L \in \mathrm{BC}(\mathcal{C}_k^d)$.

The result holds identically under **both** definitions of $\le_k^d$ in the literature:
- **Variant A** (Selivanov, *RAIRO-ITA* 43:95–132, 2009, Def. 6.1): for $u, v \in A^{>k}$, $u \le_k^d v$ requires $|u| \equiv |v| \pmod d$ in addition to $p_k(u) = p_k(v)$, $s_k(u) = s_k(v)$, and the existence of a $(k,d)$-embedding $f : u \to v$.
- **Variant B** (`arXiv:0802.2868v1`, Def. `pap_kd`): the condition $|u| \equiv |v| \pmod d$ is omitted.

Moreover, for fixed $k$ and $|A|$, the algorithm runs in time polynomial in $|M|$ and $d$ (and for fixed $k, d, |A|$, in time polynomial in $|M|$).

*(Remark: The proof is completely self-contained apart from Higman's Lemma and König's Lemma. It does not invoke Stern [1985] or external separability theorems; instead, it directly generalizes piecewise-testable separability / synchronizability [Czerwiński–Martens–Masopust 2013] via a sliding-window residue embedding.)*

---

## Definitions and Notation

For a word $u = u_0 u_1 \cdots u_{m-1} \in A^+$ (0-indexed; note $f(i) \equiv i \pmod d$ is identical under 0- and 1-indexing), write $|u| = m$, $u[i..j] = u_i u_{i+1} \cdots u_j$, and for $m > k$ let $p_k(u) = u[0..k-1]$ and $s_k(u) = u[m-k..m-1]$ (with $p_0(u) = s_0(u) = \varepsilon$).

For $k \ge 0$ and $d \ge 1$, a *$(k,d)$-embedding* $f : u \to v$ (for $|u| = m > k$, $|v| = n > k$) is a strictly increasing function $f : \{0, \dots, m-1\} \to \{0, \dots, n-1\}$ such that:
1. $u[i..i+k] = v[f(i)..f(i)+k]$ for all $0 \le i < m - k$;
2. $f(i) \equiv i \pmod d$ for all $0 \le i < m$ (equivalently, $P_d^r(i) \implies P_d^r(f(i))$ for all $i < m$ and $r < d$).

Then $u \le_k^d v$ holds iff either $u = v \in A^{\le k}$, or $u, v \in A^{>k}$ with $p_k(u) = p_k(v)$, $s_k(u) = s_k(v)$ (and $|u| \equiv |v| \pmod d$ in Variant A), and there exists a $(k,d)$-embedding $f : u \to v$.

Let $\mathcal{C}_k^d$ denote the class of all upper sets in $(A^+; \le_k^d)$ (including $\emptyset$ and $A^+$). For $n \ge 1$, $\mathcal{C}_k^d(n)$ is the class of all sets of the form $\bigcup_{i \ge 0} (L_{2i} \setminus L_{2i+1})$ where $L_0 \supseteq L_1 \supseteq \cdots$ are in $\mathcal{C}_k^d$ and $L_i = \emptyset$ for all $i \ge n$. (This equals $\{L_1 - (L_2 - (\cdots - L_n)) : L_1 \supseteq \cdots \supseteq L_n \text{ in } \mathcal{C}_k^d\}$.) An *alternating $\le_k^d$-chain of length $n$* for $L$ is a sequence $x_0 \le_k^d \cdots \le_k^d x_n$ in $A^+$ with $x_i \in L \iff x_{i+1} \notin L$ for all $i < n$; it is *1-alternating* if $x_0 \in L$. An *$\omega$-alternating chain* is an infinite sequence $x_0 \le_k^d x_1 \le_k^d \cdots$ with $x_i \in L \iff x_{i+1} \notin L$ for all $i \ge 0$.

For any finite alphabet $\Gamma$, let $\le_0$ denote the scattered-subsequence order on $\Gamma^*$: $x \le_0 y$ iff there exists a strictly increasing $g : \{0, \dots, |x|-1\} \to \{0, \dots, |y|-1\}$ with $x_i = y_{g(i)}$ for all $i < |x|$. For $w \in \Gamma^*$, let $\operatorname{alph}(w) \subseteq \Gamma$ be the set of letters occurring in $w$.

---

## Step 1: Reduction to Absence of $\omega$-Alternating Chains in Fibers

**Lemma 1 (Boolean closure and $\omega$-alternating chains).** Let $(P; \le)$ be a well partial order (no infinite strictly descending chains and no infinite antichains), and let $\mathcal{U}$ be the collection of all upper sets in $(P; \le)$. For any $L \subseteq P$:
1. For every $n \ge 1$, $L \in \mathcal{U}(n)$ iff $L$ has no 1-alternating chain of length $n$.
2. $\mathrm{BC}(\mathcal{U}) = \bigcup_{n \ge 1} \mathcal{U}(n)$.
3. $L \in \mathrm{BC}(\mathcal{U})$ iff $L$ has no $\omega$-alternating chain.

*Proof.*
(1) If $L = \bigcup_{i \ge 0} (L_{2i} \setminus L_{2i+1}) \in \mathcal{U}(n)$ with $L_0 \supseteq L_1 \supseteq \cdots$ upper sets and $L_n = \emptyset$, and $(x_0, \dots, x_n)$ is a 1-alternating chain, then by induction $x_t \in L_t$ for all $t \le n$. Base $t = 0$: $x_0 \in L \subseteq L_0$. Step $t \to t+1$: by upward closure, $x_t \in L_t$ and $x_t \le x_{t+1}$ give $x_{t+1} \in L_t$. If $t = 2i$ is even, then $x_{t+1} \notin L$, so $x_{t+1} \notin L_{2i} \setminus L_{2i+1}$, forcing $x_{t+1} \in L_{2i+1} = L_{t+1}$. If $t = 2i-1$ is odd, then $x_{t+1} \in L$, so $x_{t+1} \in L_{2j} \setminus L_{2j+1}$ for some $j \ge 0$; we cannot have $j < i$ (else $2j+1 \le 2i-1$, giving $x_{t+1} \in L_{2i-1} \subseteq L_{2j+1}$, contradiction), so $j \ge i$ and hence $x_{t+1} \in L_{2j} \subseteq L_{2i} = L_{t+1}$. At $t = n$ this gives $x_n \in L_n = \emptyset$, contradiction.

Conversely, if $L$ has no 1-alternating chain of length $n$, define $L_t = \{x \in P : \exists\text{ 1-alternating chain }(x_0, \dots, x_t)\text{ with }x_t \le x\}$ for $t \ge 0$. Clearly each $L_t$ is an upper set, $L_0 \supseteq L_1 \supseteq \cdots$, and $L_n = \emptyset$. If $x \in L$, then $x \in L_0$, and if $x \in L_{2i+1}$ with witness $(x_0, \dots, x_{2i+1})$ and $x_{2i+1} \le x$, then $(x_0, \dots, x_{2i+1}, x)$ is 1-alternating (since $x_{2i+1} \notin L$ and $x \in L$), so $x \in L_{2i+2}$; thus the least $t$ with $x \notin L_t$ is odd, so $x \in L_{t-1} \setminus L_t$. If $x \notin L$ and $x \in L_0$, then similarly $x \in L_{2i} \implies x \in L_{2i+1}$, so the least $t$ with $x \notin L_t$ is even, hence $x \notin \bigcup_i (L_{2i} \setminus L_{2i+1})$. Thus $L \in \mathcal{U}(n)$.

(2) Clearly $\mathcal{U} = \mathcal{U}(1) \subseteq \bigcup_{n \ge 1} \mathcal{U}(n) \subseteq \mathrm{BC}(\mathcal{U})$, so it suffices to check closure of $\bigcup_{n \ge 1} \mathcal{U}(n)$ under complement and union (intersection follows by De Morgan).
- If $L \in \mathcal{U}(n)$ has no 1-alternating chain of length $n$, then $P \setminus L$ has no 1-alternating chain of length $n+1$ (dropping its first element yields a 1-alternating chain for $L$ of length $n$), so $P \setminus L \in \mathcal{U}(n+1)$.
- If $L \in \mathcal{U}(n)$ and $L' \in \mathcal{U}(n')$, then along any chain $x_0 \le \cdots \le x_r$ in $P$, the indicator $\mathbf{1}_L$ changes value at most $n$ times (if $x_0 \in L$ at most $n-1$ times; if $x_0 \notin L$, dropping $x_0$ leaves a 1-alternating chain so at most $n$ times), and $\mathbf{1}_{L'}$ changes value at most $n'$ times. Every flip of $\mathbf{1}_{L \cup L'}$ forces a flip of $\mathbf{1}_L$ or $\mathbf{1}_{L'}$, so $L \cup L'$ has no 1-alternating chain of length $n + n' + 1$; by (1), $L \cup L' \in \mathcal{U}(n + n' + 1)$.

(3) If $L \in \mathrm{BC}(\mathcal{U})$, then $L \in \mathcal{U}(n)$ for some $n$ by (2), so (1) precludes any $\omega$-alternating chain (whose prefix of length $n$ or $n+1$ contains a 1-alternating chain of length $n$). Conversely, suppose $L$ has alternating chains of arbitrarily large finite length. Since $(P; \le)$ is a WPO, every nonempty subset $S \subseteq P$ has a finite, nonempty set of minimal elements, and every $u \in S$ lies above some minimal element of $S$. Define a rooted tree $T$ on finite sequences $\sigma \in \omega^*$ labeled by elements $v(\sigma) \in P$:
- Level 0 nodes enumerate the minimal elements of $L$.
- A node $\sigma$ at even (resp. odd) depth has children enumerating the minimal elements of $\{w \in P \setminus L : v(\sigma) \le w\}$ (resp. $\{w \in L : v(\sigma) \le w\}$).

Every node has finitely many children. Given any 1-alternating chain $u_0 \le \cdots \le u_m$ for $L$, inductively choose $v_0$ minimal in $L$ with $v_0 \le u_0$, and $v_{t+1}$ minimal in $\{w : v_t \le w,\; w \in L \iff t+1\text{ even}\}$ with $v_{t+1} \le u_{t+1}$. This produces a path of length $m$ in $T$. Since $T$ is finitely branching and contains arbitrarily long paths, $T$ is infinite; by König's Lemma, $T$ has an infinite path, whose labels form an $\omega$-alternating chain for $L$. $\square$

*(Remark: Note that for a WPO, if $L$ has an $\omega$-alternating chain $x_0 \le x_1 \le \cdots$, dropping $x_0$ if $x_0 \notin L$ ensures $x_{2i} \in L$ and $x_{2i+1} \in P \setminus L$ for all $i \ge 0$.)*

---

## Step 2: Sliding-Window Residue Encoding and Fiber DFAs

Set $\Gamma = A^{k+1} \times \{0, \dots, d-1\}$, a finite alphabet of size $|A|^{k+1} d$. Define the *sliding-window residue map* $\tau_{k,d} : A^{>k} \to \Gamma^+$ by sending $u = u_0 \cdots u_{m-1}$ ($m > k$) to
$$\tau_{k,d}(u) = (u[0..k],\, 0 \bmod d)\;(u[1..k+1],\, 1 \bmod d)\;\cdots\;(u[m-k-1..m-1],\, (m-k-1) \bmod d).$$
Notice $\tau_{k,d}$ is injective: from $y = (w_0, j_0) \cdots (w_{t-1}, j_{t-1}) = \tau_{k,d}(u)$, $u$ is uniquely recovered as $w_0 \cdot w_1(k) \cdot w_2(k) \cdots w_{t-1}(k)$ (of length $t + k$).

Partition $A^+$ into $A^{\le k}$ and the finitely many fibers $F_\alpha \subseteq A^{>k}$, where:
- in **Variant A**, $\alpha = (p, s, r) \in A^k \times A^k \times \{0, \dots, d-1\}$ and $F_\alpha = \{u \in A^{>k} : p_k(u) = p,\; s_k(u) = s,\; |u| \equiv r \pmod d\}$;
- in **Variant B**, $\alpha = (p, s) \in A^k \times A^k$ and $F_\alpha = \{u \in A^{>k} : p_k(u) = p,\; s_k(u) = s\}$.

*(For $k = 0$, $A^0 = \{\varepsilon\}$, $A^{\le 0} \cap A^+ = \emptyset$, and $p_0(u) = s_0(u) = \varepsilon$.)*

**Lemma 2 (Order isomorphism on fibers and WPO).**
1. For every fiber $\alpha$ and all $u, v \in F_\alpha$,
   $$u \le_k^d v \iff \tau_{k,d}(u) \le_0 \tau_{k,d}(v).$$
2. $(A^+; \le_k^d)$ is a well partial order.
3. A language $L \subseteq A^+$ belongs to $\mathrm{BC}(\mathcal{C}_k^d)$ iff for every fiber $\alpha$, there is no $\omega$-alternating $\le_0$-chain between $K_\alpha = \tau_{k,d}(L \cap F_\alpha)$ and $K'_\alpha = \tau_{k,d}(F_\alpha \setminus L)$ in $\Gamma^+$.

*Proof.*
(1) Let $|u| = m > k$ and $|v| = n > k$.
- ($\Rightarrow$) Suppose $f : \{0, \dots, m-1\} \to \{0, \dots, n-1\}$ is a $(k,d)$-embedding $u \to v$. For $i = m - k - 1$, $v[f(i)..f(i)+k]$ lies inside $v$, so $f(m-k-1) \le n - k - 1$. Restricting $f$ to $g = f|_{\{0, \dots, m-k-1\}}$ gives a strictly increasing map $\{0, \dots, m-k-1\} \to \{0, \dots, n-k-1\}$ with $u[i..i+k] = v[g(i)..g(i)+k]$ and $i \equiv g(i) \pmod d$ for all $0 \le i < m - k$, i.e., $\tau_{k,d}(u) \le_0 \tau_{k,d}(v)$.
- ($\Leftarrow$) Suppose $g : \{0, \dots, m-k-1\} \to \{0, \dots, n-k-1\}$ is strictly increasing with $\tau_{k,d}(u)_i = \tau_{k,d}(v)_{g(i)}$ for all $0 \le i < m - k$. Extend $g$ to $f : \{0, \dots, m-1\} \to \{0, \dots, n-1\}$ by setting $f(i) = g(i)$ for $0 \le i \le m - k - 1$, and $f(m - k - 1 + t) = g(m - k - 1) + t$ for $1 \le t \le k$. Then $f$ is strictly increasing, maps into $\{0, \dots, n-1\}$ (since $g(m-k-1) + k \le n - 1$), preserves all $(k+1)$-windows $u[i..i+k] = v[f(i)..f(i)+k]$ for $i < m - k$, and satisfies $f(m-k-1+t) = g(m-k-1) + t \equiv (m-k-1) + t \pmod d$. Since $u, v \in F_\alpha$, the prefix, suffix (and length mod $d$ in Variant A) conditions already hold, so $u \le_k^d v$.

(2) By Higman's Lemma, $(\Gamma^*; \le_0)$ is a WPO. By (1), $\tau_{k,d}$ embeds each $(F_\alpha; \le_k^d)$ order-isomorphically into $(\Gamma^+; \le_0)$, so each $(F_\alpha; \le_k^d)$ is a WPO. Since $A^+$ is a finite disjoint union of the finite antichain $A^{\le k}$ and the incomparable fibers $F_\alpha$ (no $\le_k^d$-relation holds across distinct parts), $(A^+; \le_k^d)$ is a WPO.

(3) Every $\le_k^d$-chain lies entirely in one part of the partition. Elements of $A^{\le k}$ are only comparable to themselves, so cannot alternate. Thus $L$ has an $\omega$-alternating $\le_k^d$-chain iff some $L \cap F_\alpha$ has an $\omega$-alternating $\le_k^d$-chain inside $F_\alpha$, which by (1) and injectivity of $\tau_{k,d}$ holds iff there is an $\omega$-alternating $\le_0$-chain between $K_\alpha$ and $K'_\alpha$ (note $K_\alpha \cap K'_\alpha = \emptyset$ and $K_\alpha \cup K'_\alpha = \tau_{k,d}(F_\alpha)$). Apply Lemma 1(3). $\square$

**Lemma 3 (Effective DFAs for $K_\alpha$ and $K'_\alpha$).** Given $M = (A, Z, \delta, s_0, F)$, $k \ge 0$, $d \ge 1$, and a fiber index $\alpha$, we effectively construct complete DFAs $D_\alpha^+$ and $D_\alpha^-$ over $\Gamma$ accepting $K_\alpha$ and $K'_\alpha$, respectively, each with at most $2 + |Z| d |A|^k$ states.

*Proof.* Define the state set $Q = \{\bot_{\mathrm{dead}}, q_{\mathrm{init}}\} \cup (Z \times \{0, \dots, d-1\} \times A^k)$ with start state $q_{\mathrm{init}}$ (representing $(s_0, 0, p)$ before reading any letter). On symbol $(w, j) \in \Gamma$:
- From $\bot_{\mathrm{dead}}$, go to $\bot_{\mathrm{dead}}$.
- From $q_{\mathrm{init}}$: if $j \ne 0$ or ($k > 0$ and $w[0..k-1] \ne p$), go to $\bot_{\mathrm{dead}}$; otherwise go to $(\delta(s_0, w),\, 1 \bmod d,\, w[1..k])$ (with $w[1..0] = \varepsilon$ for $k = 0$).
- From $(q, \rho, x)$: if $j \ne \rho$ or ($k > 0$ and $w[0..k-1] \ne x$), go to $\bot_{\mathrm{dead}}$; otherwise go to $(\delta(q, w(k)),\, (\rho+1) \bmod d,\, w[1..k])$.

By immediate induction on $t = |y|$, for $y = (w_0, j_0) \cdots (w_{t-1}, j_{t-1}) \in \Gamma^*$:
- $t = 0$ stays at $q_{\mathrm{init}}$.
- For $t \ge 1$, the run avoids $\bot_{\mathrm{dead}}$ iff $j_i = i \bmod d$ for all $i < t$, $w_0[0..k-1] = p$, and $w_i[0..k-1] = w_{i-1}[1..k]$ for all $1 \le i < t$ — i.e., iff $y = \tau_{k,d}(u)$ for a unique word $u \in A^{>k}$ with $p_k(u) = p$ and $|u| = t + k$. In that case, the reached state is $(\delta(s_0, u),\, t \bmod d,\, s_k(u))$.

Set the accepting states of $D_\alpha^+$ (resp. $D_\alpha^-$) to be those $(q, \rho, x)$ with $x = s$, $(\rho + k) \bmod d = r$ (in Variant A; unconstrained in Variant B), and $q \in F$ (resp. $q \notin F$). Then $L(D_\alpha^+) = K_\alpha$ and $L(D_\alpha^-) = K'_\alpha$. $\square$

---

## Step 3: Self-Contained Characterization of $\omega$-Alternating $\le_0$-Chains via Synchronizability

Fix a finite alphabet $\Gamma$ and two complete DFAs $\mathcal{A} = (\Gamma, Q_A, \delta_A, q_0^A, F_A)$ and $\mathcal{B} = (\Gamma, Q_B, \delta_B, q_0^B, F_B)$ recognizing disjoint languages $K = L(\mathcal{A})$ and $K' = L(\mathcal{B})$ in $\Gamma^+$.

### 3.1. Ideals and Simple Regular Expressions

A *simple regular expression (SRE)* over $\Gamma$ is a finite concatenation $e = e_1 e_2 \cdots e_s$ ($s \ge 0$) of *atoms*, where each atom $e_j$ is either $a?$ (representing $L(a?) = \{\varepsilon, a\}$, for $a \in \Gamma$) or $\Delta^*$ (representing $L(\Delta^*) = \Delta^*$, for $\emptyset \ne \Delta \subseteq \Gamma$). For $s = 0$, $L(\varepsilon) = \{\varepsilon\}$. Every $L(e)$ is downward closed under $\le_0$ (a finite concatenation of downward-closed sets is downward closed).

**Lemma 4 (Ideal representation).** Every nonempty downward-closed directed subset $I \subseteq \Gamma^*$ under $\le_0$ satisfies $I = L(e)$ for some SRE $e$. *(Here directed means: for all $u, v \in I$ there exists $w \in I$ with $u \le_0 w$ and $v \le_0 w$.)*

*Proof.* We establish three elementary facts:
1. *For every $w = a_1 \cdots a_m \in \Gamma^+$, $\Gamma^* \setminus {\uparrow_0} w = L\big((\Gamma \setminus \{a_1\})^* a_1? (\Gamma \setminus \{a_2\})^* a_2? \cdots a_{m-1}? (\Gamma \setminus \{a_m\})^*\big)$* (dropping any $\emptyset^*$ atom, which denotes $\{\varepsilon\}$).
   - ($\subseteq$) If $w \not\le_0 x$, greedily match $a_1, a_2, \dots$ from left to right in $x$: let $i_1$ be the first position with $x_{i_1} = a_1$, $i_2 > i_1$ the first after $i_1$ with $x_{i_2} = a_2$, etc. The scan fails at some $a_r$ ($1 \le r \le m$); the prefix before $i_1$ lies in $(\Gamma \setminus \{a_1\})^*$, each segment strictly between $i_{t-1}$ and $i_t$ lies in $(\Gamma \setminus \{a_t\})^*$, the tail after $i_{r-1}$ (or all of $x$ if $r = 1$) lies in $(\Gamma \setminus \{a_r\})^*$, and all remaining atoms choose $\varepsilon$.
   - ($\supseteq$) Suppose $x = u_1 c_1 u_2 c_2 \cdots c_{m-1} u_m$ with $u_t \in (\Gamma \setminus \{a_t\})^*$ and $c_t \in \{\varepsilon, a_t\}$. If $w \le_0 x$ via $f(1) < \cdots < f(m)$ with $x_{f(t)} = a_t$, induction on $t$ shows $f(t)$ lies strictly after $u_t$ (since $f(t-1)$ is at $c_{t-1}$ or later, $f(t) > f(t-1)$ starts in $u_t$ or later, and $a_t$ does not occur in $u_t$). For $t = m$, this contradicts that $x$ ends with $u_m$.
   (Also $\Gamma^* \setminus {\uparrow_0}\varepsilon = \emptyset$.)

2. *For any two SREs $e, f$, $L(e) \cap L(f)$ is a finite union of SRE languages.*
   Proof by induction on $|e| + |f|$ (number of atoms). If $|e| = 0$ or $|f| = 0$, $L(e) \cap L(f) = \{\varepsilon\} = L(\varepsilon)$. Otherwise write $e = e_1 e'$, $f = f_1 f'$:
   - $e_1 = a?$, $f_1 = b?$: any $w \in L(e) \cap L(f)$ either skips $e_1$, skips $f_1$, or has $a = b$ and begins with $a$. Hence $L(e) \cap L(f) = (L(e') \cap L(f)) \cup (L(e) \cap L(f')) \cup T$, where $T = a?(L(e') \cap L(f'))$ if $a = b$ and $\emptyset$ otherwise.
   - $e_1 = a?$, $f_1 = \Delta^*$ (and symmetrically swapped): if $w = xu = yv$ with $x \in \{\varepsilon, a\}$, $y \in \Delta^*$, either $x = \varepsilon$ ($w \in L(e') \cap L(f)$), or $y = \varepsilon$ ($w \in L(e) \cap L(f')$), or $x = a$ and $|y| \ge 1$, so $a = y_0 \in \Delta$ and $y = ay'$ ($y' \in \Delta^*$), giving $u = y'v \in L(e') \cap L(f)$ and $w \in a?(L(e') \cap L(f))$. Conversely, when $a \in \Delta$, $a?(L(e') \cap L(f)) \subseteq L(e) \cap L(f)$ because $a\Delta^* \subseteq \Delta^*$. Hence $L(e) \cap L(f) = (L(e') \cap L(f)) \cup (L(e) \cap L(f')) \cup T'$, where $T' = a?(L(e') \cap L(f))$ if $a \in \Delta$ and $\emptyset$ otherwise.
   - $e_1 = \Delta_1^*$, $f_1 = \Delta_2^*$: if $w = xu = yv$ with $x \in \Delta_1^*$, $y \in \Delta_2^*$, then if $|x| \le |y|$ we have $x \in (\Delta_1 \cap \Delta_2)^*$ and $y = xt$ ($t \in \Delta_2^*$), so $u = tv \in L(e') \cap L(f)$; symmetrically if $|y| < |x|$, $w \in (\Delta_1 \cap \Delta_2)^*(L(e) \cap L(f'))$. The reverse inclusion holds because $(\Delta_1 \cap \Delta_2)^* \Delta_i^* \subseteq \Delta_i^*$. (Drop $(\Delta_1 \cap \Delta_2)^*$ if $\Delta_1 \cap \Delta_2 = \emptyset$.)
   Distributing atom concatenation over finite unions and applying the IH yields a finite union of SREs.

3. By Higman's Lemma, the upper set $\Gamma^* \setminus I$ has finitely many $\le_0$-minimal elements $w_1, \dots, w_r$, so $I = \bigcap_{i=1}^r (\Gamma^* \setminus {\uparrow_0} w_i)$. (If $r = 0$, $I = \Gamma^* = L(\Gamma^*)$.) By (1), (2), and distributivity, $I = L(e^{(1)}) \cup \cdots \cup L(e^{(q)})$ for finitely many SREs $e^{(j)}$. Since $I \ne \emptyset$, $q \ge 1$. If $I \not\subseteq L(e^{(j)})$ for every $j$, pick $u_j \in I \setminus L(e^{(j)})$; by directedness, some $w \in I$ satisfies $u_j \le_0 w$ for all $j$. Since each $L(e^{(j)})$ is downward closed, $w \notin L(e^{(j)})$ for all $j$, contradicting $w \in I$. Hence $I = L(e^{(j)})$ for some $j$. $\square$

### 3.2. Synchronizability Relation and Exact Equivalence

Define the *synchronizability step relation* $\to_{\mathrm{sync}}$ on $Q_A \times Q_B$ by letting $(p_A, p_B) \to_{\mathrm{sync}} (q_A, q_B)$ hold if either:
- **(Letter step)** There exists $a \in \Gamma$ such that $\delta_A(p_A, a) = q_A$ and $\delta_B(p_B, a) = q_B$; or
- **(Pumped-subset step)** There exist a nonempty subset $\Delta \subseteq \Gamma$, states $r_A \in Q_A$ and $r_B \in Q_B$, and words $u_A, w_A, v_A, u_B, w_B, v_B \in \Delta^*$ such that:
  - $\operatorname{alph}(w_A) = \operatorname{alph}(w_B) = \Delta$,
  - $\delta_A(p_A, u_A) = r_A$, $\delta_A(r_A, w_A) = r_A$, $\delta_A(r_A, v_A) = q_A$,
  - $\delta_B(p_B, u_B) = r_B$, $\delta_B(r_B, w_B) = r_B$, $\delta_B(r_B, v_B) = q_B$.

Say $(\mathcal{A}, \mathcal{B})$ is *synchronizable* if $(q_0^A, q_0^B) \to_{\mathrm{sync}}^* (f_A, f_B)$ for some $(f_A, f_B) \in F_A \times F_B$.

**Lemma 5 (Synchronizability equivalence).** For complete DFAs $\mathcal{A}, \mathcal{B}$ accepting disjoint languages $K, K' \subseteq \Gamma^+$:
$$\text{There is an }\omega\text{-alternating }\le_0\text{-chain between }K\text{ and }K' \iff (\mathcal{A}, \mathcal{B})\text{ is synchronizable.}$$

*Proof.*
($\Leftarrow$) Suppose $(q_0^A, q_0^B) = (p_0^A, p_0^B) \to_{\mathrm{sync}} (p_1^A, p_1^B) \to_{\mathrm{sync}} \cdots \to_{\mathrm{sync}} (p_s^A, p_s^B) \in F_A \times F_B$. For each step $j \in \{1, \dots, s\}$ and each integer $m \ge 1$:
- If step $j$ is a letter step $a_j \in \Gamma$, set $x_j(m) = y_j(m) = a_j$.
- If step $j$ is a pumped-subset step with $\Delta_j$ and witnesses $(u_j^A, w_j^A, v_j^A)$, $(u_j^B, w_j^B, v_j^B)$, set $x_j(m) = u_j^A (w_j^A)^m v_j^A$ and $y_j(m) = u_j^B (w_j^B)^m v_j^B$.

Put $X(m) = x_1(m) \cdots x_s(m)$ and $Y(m) = y_1(m) \cdots y_s(m)$. By construction, $X(m) \in L(\mathcal{A}) = K$ and $Y(m) \in L(\mathcal{B}) = K'$ for all $m \ge 1$. Let
$$C = 1 + \max_{j} \big(|u_j^A| + |w_j^A| + |v_j^A| + |u_j^B| + |w_j^B| + |v_j^B|\big)$$
(with $C = 1$ if there are no pumped-subset steps). For any $m \ge 1$ and $M \ge Cm$: in every letter step $a_j \le_0 a_j$, and in every pumped-subset step, $|x_j(m)| = |u_j^A| + m|w_j^A| + |v_j^A| \le Cm \le M$ while every letter of $x_j(m)$ belongs to $\Delta_j = \operatorname{alph}(w_j^B)$, so $x_j(m) \le_0 (w_j^B)^M \le_0 y_j(M)$. Concatenating gives $X(m) \le_0 Y(M)$, and symmetrically $Y(m) \le_0 X(M)$. Setting $m_0 = 1$ and $m_{t+1} = C m_t$ produces the $\omega$-alternating chain
$$X(m_0) \le_0 Y(m_1) \le_0 X(m_2) \le_0 Y(m_3) \le_0 \cdots$$
between $K$ and $K'$ (since $K \cap K' = \emptyset$, consecutive elements alternate).

($\Rightarrow$) Suppose $z_0 \le_0 z_1 \le_0 z_2 \le_0 \cdots$ is an $\omega$-alternating chain with $z_{2i} \in K$ and $z_{2i+1} \in K'$ (dropping $z_0$ if $z_0 \in K'$). Let $I = \{w \in \Gamma^* : \exists t \ge 0,\; w \le_0 z_t\}$. Clearly $I$ is nonempty (contains $z_0$), downward closed, and directed (given $w \le_0 z_t$ and $w' \le_0 z_{t'}$, both lie below $z_{\max(t,t')} \in I$). By Lemma 4, $I = L(e)$ for some SRE $e$.

For any SRE $e$, define its rank tuple
$$\operatorname{rank}(e) = \big(c_{|\Gamma|}(e),\, c_{|\Gamma|-1}(e),\, \dots,\, c_1(e),\, c_0(e)\big) \in \mathbb{N}^{|\Gamma|+1},$$
where $c_\ell(e)$ ($\ell \ge 1$) counts the atoms $\Delta^*$ in $e$ with $|\Delta| = \ell$, and $c_0(e)$ counts the atoms $a?$ in $e$. Since the lexicographic order on $\mathbb{N}^{|\Gamma|+1}$ is well-founded, choose an SRE $e = e_1 \cdots e_s$ with $L(e) = I$ minimizing $\operatorname{rank}(e)$.

Set $M = \max(|Q_A|, |Q_B|)$. For each star atom $e_j = \Delta_j^*$ ($\Delta_j \ne \emptyset$), fix a word $\pi_j$ listing all $|\Delta_j|$ letters of $\Delta_j$ exactly once. Call a word $z \in I$ *good* if it admits a factorization $z = z_1 \cdots z_s$ with $z_j \in L(e_j)$ such that:
- whenever $e_j = a_j?$, we have $z_j = a_j$;
- whenever $e_j = \Delta_j^*$, we have $\pi_j^M \le_0 z_j$.

**Claim.** All but finitely many $z_t$ are good.

*Proof of Claim.* Suppose for contradiction that infinitely many $z_t$ are not good. For each such $t$, fix one factorization $z_t = z_{t,1} \cdots z_{t,s}$ with $z_{t,j} \in L(e_j)$. It violates at least one of the finitely many conditions above. By the pigeonhole principle, there is a single index $j \in \{1, \dots, s\}$ such that infinitely many $z_t$ satisfy:
- **Case 1 ($e_j = a_j?$):** $z_{t,j} = \varepsilon$. Let $e'$ be obtained from $e$ by deleting $e_j$. Then $L(e') \subseteq L(e) = I$, $L(e')$ is downward closed, and $z_t \in L(e')$ for infinitely many $t$. Since $(z_t)$ is a $\le_0$-chain, every $z_r$ lies below some such $z_t$, hence $z_r \in L(e')$ for all $r$, giving $I \subseteq L(e') \subseteq I$, so $L(e') = I$. Yet $\operatorname{rank}(e') <_{\mathrm{lex}} \operatorname{rank}(e)$ (only $c_0$ drops by $1$), contradiction.
- **Case 2 ($e_j = \Delta_j^*$, $|\Delta_j| = \ell \ge 1$):** $\pi_j^M \not\le_0 z_{t,j}$. Write $\pi_j^M = b_1 b_2 \cdots b_{\ell M}$ ($b_i \in \Delta_j$). By Fact 1 of Lemma 4 applied to alphabet $\Delta_j$,
  $$z_{t,j} \in L(f_j), \qquad f_j = (\Delta_j \setminus \{b_1\})^* b_1? (\Delta_j \setminus \{b_2\})^* b_2? \cdots b_{\ell M - 1}? (\Delta_j \setminus \{b_{\ell M}\})^*$$
  (dropping any $\emptyset^*$ atom when $\ell = 1$). Let $e'$ be obtained from $e$ by replacing $e_j$ with $f_j$. Then $L(e') \subseteq L(e) = I$ is downward closed and contains infinitely many $z_t$, hence all $z_t$, so $L(e') = I$. Yet every star atom introduced in $f_j$ has alphabet size $\ell - 1 < \ell$, so $c_m(e') = c_m(e)$ for all $m > \ell$ and $c_\ell(e') = c_\ell(e) - 1$; thus $\operatorname{rank}(e') <_{\mathrm{lex}} \operatorname{rank}(e)$, contradiction. $\square$

By the Claim, choose an even $t_A$ and an odd $t_B$ such that both $z_{t_A} \in K = L(\mathcal{A})$ and $z_{t_B} \in K' = L(\mathcal{B})$ are good, with factorizations $z_{t_A} = x_1 \cdots x_s$ and $z_{t_B} = y_1 \cdots y_s$. Let $q_0^A = p_0^A, p_1^A, \dots, p_s^A \in F_A$ and $q_0^B = p_0^B, p_1^B, \dots, p_s^B \in F_B$ be the states visited at the factorization boundaries during the accepting runs of $\mathcal{A}$ on $z_{t_A}$ and $\mathcal{B}$ on $z_{t_B}$.

We verify $(p_{j-1}^A, p_{j-1}^B) \to_{\mathrm{sync}} (p_j^A, p_j^B)$ for each $j \in \{1, \dots, s\}$:
- If $e_j = a_j?$, then $x_j = y_j = a_j$, giving a letter step.
- If $e_j = \Delta_j^*$, then $x_j \in \Delta_j^*$ satisfies $\pi_j^M \le_0 x_j$. Greedily partition $x_j = \alpha_1 \alpha_2 \cdots \alpha_M \alpha_{M+1}$ so that each $\alpha_i$ ($1 \le i \le M$) contains $\pi_j$ as a subsequence (hence $\operatorname{alph}(\alpha_i) = \Delta_j$). Let $\sigma_1, \dots, \sigma_{M+1} \in Q_A$ be the states of $\mathcal{A}$ reached after reading $\varepsilon, \alpha_1, \alpha_1\alpha_2, \dots, \alpha_1 \cdots \alpha_M$ starting from $p_{j-1}^A$. Since $M + 1 \ge |Q_A| + 1$, by the pigeonhole principle there exist $1 \le i < i' \le M + 1$ with $\sigma_i = \sigma_{i'}$. Setting $r_A = \sigma_i$, $u_A = \alpha_1 \cdots \alpha_{i-1}$, $w_A = \alpha_i \cdots \alpha_{i'-1}$, and $v_A = \alpha_{i'} \cdots \alpha_{M+1}$ yields $u_A, w_A, v_A \in \Delta_j^*$, $\operatorname{alph}(w_A) = \Delta_j$ (since $\alpha_i$ is a factor of $w_A$ and $i \le M$), and $\delta_A(p_{j-1}^A, u_A) = r_A$, $\delta_A(r_A, w_A) = r_A$, $\delta_A(r_A, v_A) = p_j^A$. The identical argument on $y_j$ in $\mathcal{B}$ (since $M \ge |Q_B|$) yields $(r_B, u_B, w_B, v_B)$ witnessing a pumped-subset step with $\Delta_j$.

Hence $(q_0^A, q_0^B) \to_{\mathrm{sync}}^* (p_s^A, p_s^B) \in F_A \times F_B$, so $(\mathcal{A}, \mathcal{B})$ is synchronizable. $\square$

---

## Step 4: Polynomial-Time Greatest-Fixed-Point Test for $\to_{\mathrm{sync}}$

**Lemma 6 (Deciding a single pumped-subset step).** For fixed states $p_A, q_A \in Q_A$ and $p_B, q_B \in Q_B$, there exists a nonempty $\Delta \subseteq \Gamma$ witnessing a pumped-subset step $(p_A, p_B) \to_{\mathrm{sync}} (q_A, q_B)$ iff there exists a pair $(r_A, r_B) \in Q_A \times Q_B$ for which the following iteration terminates with a nonempty set $\Delta$:
1. Initialize $\Delta_0 = \Gamma$.
2. At step $t$: check whether $r_A$ is $\Delta_t$-reachable from $p_A$, $q_A$ is $\Delta_t$-reachable from $r_A$, $r_B$ is $\Delta_t$-reachable from $p_B$, and $q_B$ is $\Delta_t$-reachable from $r_B$. If any fails, reject this $(r_A, r_B)$.
3. Otherwise let $C_A$ (resp. $C_B$) be the strongly connected component of $r_A$ in $\mathcal{A}$ (resp. of $r_B$ in $\mathcal{B}$) using only transitions labeled in $\Delta_t$. Let
   $$\Delta_{t+1} = \Delta_t \cap \operatorname{alph}_{\Delta_t}(C_A) \cap \operatorname{alph}_{\Delta_t}(C_B),$$
   where $\operatorname{alph}_{\Delta_t}(C) = \{a \in \Delta_t : \exists u, v \in C,\; \delta(u, a) = v\}$.
4. If $\Delta_{t+1} = \Delta_t$, terminate and output $\Delta = \Delta_t$ (accepting iff $\Delta_t \ne \emptyset$).

*(Note: Since $\mathcal{A}, \mathcal{B}$ are complete DFAs with dead states, restricting to the live/trimmed states reachable from start and co-reachable to $F$ ensures no accidental loop on dead states — wait: actually a loop on a dead state cannot reach $q_A$ in a trimmed automaton anyway, so trimming $\mathcal{A}, \mathcal{B}$ first guarantees every $u \in C_A$ is live, though even without trimming, $q_A \in F_A$ or reaching $F_A$ rules out dead states!)*

*Proof.* The sequence $\Delta_0 \supseteq \Delta_1 \supseteq \cdots$ strictly shrinks until stabilizing, so it terminates in at most $|\Gamma| + 1$ iterations.

- **Soundness:** Suppose it terminates with $\Delta = \Delta_t \ne \emptyset$. Then there exist $u_A, v_A \in \Delta^*$ with $\delta_A(p_A, u_A) = r_A$ and $\delta_A(r_A, v_A) = q_A$. For every $a \in \Delta$, there is an edge $x_a \xrightarrow{a} y_a$ with $x_a, y_a \in C_A$; since $C_A$ is strongly connected via $\Delta$-edges, there are $\Delta$-walks $r_A \xrightarrow{\gamma_a} x_a$ and $y_a \xrightarrow{\eta_a} r_A$ inside $C_A$. Concatenating $\gamma_a \, a \, \eta_a$ over all $a \in \Delta$ gives a closed walk $w_A \in \Delta^+$ at $r_A$ with $\operatorname{alph}(w_A) = \Delta$. Identically, $\mathcal{B}$ has $(u_B, w_B, v_B)$ with $u_B, v_B, w_B \in \Delta^*$, $\operatorname{alph}(w_B) = \Delta$, and $\delta_B(p_B, u_B) = r_B$, $\delta_B(r_B, w_B) = r_B$, $\delta_B(r_B, v_B) = q_B$. Thus $(p_A, p_B) \to_{\mathrm{sync}} (q_A, q_B)$ via $\Delta$.

- **Completeness:** Suppose $\Delta^* \ne \emptyset$ and $(r_A, r_B, u_A, w_A, v_A, u_B, w_B, v_B)$ witness a pumped-subset step $(p_A, p_B) \to_{\mathrm{sync}} (q_A, q_B)$. We prove $\Delta^* \subseteq \Delta_t$ by induction on $t$. Base $t = 0$: $\Delta^* \subseteq \Gamma = \Delta_0$. Step: assume $\Delta^* \subseteq \Delta_t$. Then $\Delta^*$-reachability implies $\Delta_t$-reachability, so step 2 succeeds for $(r_A, r_B)$. Every state visited by the closed walk $w_A$ is both $\Delta^*$-reachable from $r_A$ and can $\Delta^*$-reach $r_A$, hence lies in $C_A$. Since $\operatorname{alph}(w_A) = \Delta^*$, every $a \in \Delta^*$ labels a transition inside $C_A$, so $\Delta^* \subseteq \operatorname{alph}_{\Delta_t}(C_A)$; identically $\Delta^* \subseteq \operatorname{alph}_{\Delta_t}(C_B)$. Therefore $\Delta^* \subseteq \Delta_{t+1}$. At termination, $\Delta = \Delta_t \supseteq \Delta^* \ne \emptyset$. $\square$

---

## Proof of Theorem 1 (Putting Everything Together)

Given $(M, k, d)$:
1. Enumerate the finitely many fiber indices $\alpha \in A^k \times A^k \times \{0, \dots, d-1\}$ (Variant A) or $\alpha \in A^k \times A^k$ (Variant B).
2. For each $\alpha$, construct the complete DFAs $D_\alpha^+$ and $D_\alpha^-$ over $\Gamma = A^{k+1} \times \{0, \dots, d-1\}$ by Lemma 3 (note $L(D_\alpha^+) = K_\alpha$ and $L(D_\alpha^-) = K'_\alpha$ are disjoint subsets of $\Gamma^+$).
3. Test whether $(D_\alpha^+, D_\alpha^-)$ is synchronizable by running BFS/reachability from $(q_0^A, q_0^B)$ to $F_A \times F_B$ under $\to_{\mathrm{sync}}$ (using Lemma 6 for pumped-subset steps).
4. Accept ($L \in \mathrm{BC}(\mathcal{C}_k^d)$) iff **no** fiber $\alpha$ is synchronizable.

Correctness follows directly from Lemmas 2(3), 3, 5, and 6. Each fiber has $|Q_A|, |Q_B| \le 2 + |Z| d |A|^k$ and $|\Gamma| = |A|^{k+1} d$; testing synchronizability takes time polynomial in $|Q_A|, |Q_B|, |\Gamma|$, and there are at most $|A|^{2k} d$ fibers. Thus the total runtime is polynomial in $|M|$ and $d$ for every fixed $k$ and $|A|$ (and decidable uniformly in all inputs $(M, k, d)$). $\square$

---

## Verification and Edge Cases

See `verify.py` (pure exact Python, zero floats, passing `.venv/bin/python -B -W error -u verify.py`), which verifies:
1. Exact order isomorphism $u \le_k^d v \iff \text{fiber match} \land \tau_{k,d}(u) \le_0 \tau_{k,d}(v)$ exhaustively on all pairs of words over $\{a, b\}$ of length $\le 6$ for $k \in \{0, 1, 2\}$, $d \in \{1, 2, 3\}$, in both Variant A and Variant B.
2. Exactness of the fiber DFAs $D_\alpha^+, D_\alpha^-$ on all words of length $\le 6$ for multiple test DFAs.
3. Exact equivalence of the polynomial GFP pumped-subset step (Lemma 6) with brute-force enumeration over all $2^{|\Gamma|} - 1$ nonempty subsets $\Delta \subseteq \Gamma$ on random DFAs.
4. Correctness of the full algorithm on classic separating/boundary DFAs (even length differentiating Variant A vs Variant B, modular-position membership, modular-position parity, $(ab)^+$, modular-position bigram parity, modular-position bigram membership, and unary alphabet $|A| = 1$), plus non-minimal DFA invariance.
5. Explicit witness reconstruction: whenever the algorithm returns `False` (`∉ BC(C_k^d)`), it extracts an actual sync path and builds concrete words $X(m_0) \le_k^d Y(m_1) \le_k^d X(m_2) \le_k^d \cdots$, independently verifying the exact $(k,d)$-embeddings and alternating membership in $L(M)$.
6. The subtle non-trivial `u_A, v_A ≠ ε` pumped-subset case $0(01)^*1$ vs $(10)^*$ from Czerwiński–Martens–Masopust (2013).
