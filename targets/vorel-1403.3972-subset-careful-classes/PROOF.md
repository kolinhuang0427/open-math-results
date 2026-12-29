# Proof: Complexity of Subset Synchronizability (Aperiodic, Commutative) and Careful Synchronizability (Kleene-Commutative)

**Source:** Vojtěch Vorel, *"Subset Synchronization and Careful Synchronization of Binary Finite Automata"*, `arXiv:1403.3972v4` (2014; *IJFCS* 27(5):557–578, 2016, `doi:10.1142/S0129054116500167`), §6 *Conclusions and Future Work* (`subtransFIN_0827c.tex` L1264–1269).

> *Prior-art notes (Gate 2 `#217` / [`CONTESTED.md`](CONTESTED.md)):*
> - **Theorem 3 (monotonic DFAs)** is **fully subsumed** by Ryzhikov & Shemyakov (`arXiv:1703.06356v3`, 2017; *Fund. Inf.* 162:205–221, `tm-pairwise` & `cor-check-set`, with sharper length bound $(n-2)^2/4$ for $n \ge 8$); retained in §3 only as context (with the immediate $\mathsf{NL}$ remark).
> - **Related to Theorem 1 (aperiodic DFAs):** Arrighi–Fernau–Hoffmann–Holzer–Jecker–de Oliveira Oliveira–Wolf (`arXiv:2110.01279v1`, 2021) prove binary aperiodic/star-free `INE` is $\mathsf{PSPACE}$-complete (appending `$` yields a ternary aperiodic `Subset synchronizability` corollary, though `2110.01279` does not discuss synchronization); see also Fleischer & Kufleitner (`arXiv:1711.08717`, 2017) and Ryzhikov (`arXiv:1702.08144`, 2017/2019). Theorem 1 below is a self-contained DLBA construction over a constant alphabet $|\widehat{\Gamma}|+2$.

A **deterministic finite automaton (DFA)** is $\mathcal{A} = (Q, \Sigma, \delta)$ with total transition function $\delta : Q \times \Sigma \to Q$, extended to words $\delta : Q \times \Sigma^* \to Q$ and subsets $\delta(S, w) = \{\delta(q, w) : q \in S\}$.
- **Subset synchronizability:** given $\mathcal{A}$ and $S \subseteq Q$, does there exist $w \in \Sigma^*$ with $|\delta(S, w)| = 1$?
- **Aperiodic:** $\mathcal{A}$ is aperiodic (counter-free) if there exists $k \ge 1$ such that $\delta(q, w^k) = \delta(q, w^{k+1})$ for all $q \in Q$ and all $w \in \Sigma^*$.
- **Commutative:** $\delta(q, ab) = \delta(q, ba)$ for all $q \in Q$ and $a, b \in \Sigma$.
- **Monotonic:** there exists a linear order $\le$ on $Q$ such that $p \le q \implies \delta(p, a) \le \delta(q, a)$ for all $p, q \in Q$ and $a \in \Sigma$.
- **Careful synchronizability (for partial DFAs / PFAs):** $\delta : Q \times \Sigma \rightharpoonup Q$ is partial; $w \in \Sigma^*$ is *carefully synchronizing* if $\delta(q, w)$ is defined for every $q \in Q$ and $|\{\delta(q, w) : q \in Q\}| = 1$. A PFA is **Kleene-commutative** if for all $q \in Q$ and $a, b \in \Sigma$, $\delta(q, ab)$ is defined iff $\delta(q, ba)$ is defined, and when defined they are equal.

---

## 1. Theorem 1: `Subset Synchronizability` for Aperiodic DFAs is $\mathsf{PSPACE}$-Complete

**Theorem 1.** *Deciding whether a given subset $S \subseteq Q$ is synchronizable in a complete **aperiodic** DFA $\mathcal{A} = (Q, \Sigma, \delta)$ over a constant-size alphabet $\Sigma$ is $\mathsf{PSPACE}$-complete.*

### Proof
**Membership in $\mathsf{PSPACE}$:** Guess letters of $w \in \Sigma^*$ one at a time while maintaining the current subset $S' = \delta(S, u) \subseteq Q$ (using $|Q|$ bits) until $|S'| = 1$. This places the problem in $\mathsf{NPSPACE} = \mathsf{PSPACE}$.

**$\mathsf{PSPACE}$-hardness:** Fix a deterministic linear-bounded automaton (DLBA) $M = (Q_M, \Gamma, \delta_M, q_0, q_{\mathrm{acc}})$ deciding a $\mathsf{PSPACE}$-complete language $L$ (with fixed end-markers $\vdash, \dashv \notin \Gamma$, accepting state $q_{\mathrm{acc}}$ looping in place, and never moving past $\vdash$ or $\dashv$). Given an input $x \in \Gamma^n$ (pad to $n \ge 2$ if needed), $M$ operates on $n$ tape cells indexed $1, \dots, n$ with cell $0$ fixed to $\vdash$ and cell $n+1$ fixed to $\dashv$.

Let $\widehat{\Gamma} := \Gamma \cup (Q_M \times \Gamma)$ and $\overline{\Gamma} := \widehat{\Gamma} \cup \{\vdash, \dashv\}$. A valid configuration $c$ of $M$ is a word $c[1]\cdots c[n] \in \widehat{\Gamma}^n$ containing exactly one head symbol in $Q_M \times \Gamma$. Define the local transition function $\delta_{\mathrm{loc}} : \overline{\Gamma}^3 \to \widehat{\Gamma} \cup \{\bot_{\mathrm{bad}}\}$:
- If $(a, b, c)$ contains a misplaced end-marker ($\vdash$ in slot $1$ or $2$, or $\dashv$ in slot $0$ or $1$), or contains $\ge 2$ symbols from $Q_M \times \Gamma$, return $\bot_{\mathrm{bad}}$.
- If none of $a, b, c$ is a head symbol, return $b$.
- If $b = (q, g)$ and $\delta_M(q, g) = (q', g', d)$ with $d \in \{-1, 0, +1\}$: return $(q', g')$ if $d = 0$, else return $g'$ (if moving off an end-marker, return $\bot_{\mathrm{bad}}$).
- If $a = (q, g)$ and $\delta_M(q, g) = (q', g', +1)$, return $(q', b)$; otherwise return $b$.
- If $c = (q, g)$ and $\delta_M(q, g) = (q', g', -1)$, return $(q', b)$; otherwise return $b$.

*(Induction check:)* If $c_t \in \widehat{\Gamma}^n$ is a valid configuration (with unique head at $j \in \{1, \dots, n\}$ and $c_t[0] = \vdash, c_t[n+1] = \dashv$), then the word $u \in \widehat{\Gamma}^n$ satisfies $u[i] = \delta_{\mathrm{loc}}(c_t[i-1], c_t[i], c_t[i+1])$ for all $i \in \{1, \dots, n\}$ **if and only if** $u = c_{t+1}$, the unique successor configuration of $c_t$ under $M$ (which again has exactly one head symbol).

Check first in polynomial time whether the initial configuration $c_1$ already contains $q_{\mathrm{acc}}$; if so, output a trivial YES instance (2-state reset aperiodic DFA). Otherwise assume $c_1$ does not contain $q_{\mathrm{acc}}$.

Set the constant alphabet $\Sigma := \widehat{\Gamma} \cup \{\#, \$\}$ (size $|\Sigma| = |\Gamma| + |Q_M||\Gamma| + 2 = O(1)$). Build a single complete DFA $\mathcal{A} = (Q, \Sigma, \delta)$ as the union of $n + 1$ component state sets $Q_1, \dots, Q_n, Q_{\mathrm{acc}}$ sharing a single absorbing state $\mathsf{win}$, with pairwise disjoint private absorbing sinks $\mathsf{dead}_1, \dots, \mathsf{dead}_n, \mathsf{dead}_{\mathrm{acc}}$:
- $\delta(\mathsf{win}, \sigma) := \mathsf{win}$ and $\delta(\mathsf{dead}_\alpha, \sigma) := \mathsf{dead}_\alpha$ for all $\sigma \in \Sigma$ and all $\alpha \in \{1, \dots, n, \mathrm{acc}\}$.
- **Component $Q_i$ ($1 \le i \le n$):** Non-absorbing states are triples $(p, \mathrm{prev}, \mathrm{cur})$ where $p \in \{0, 1, \dots, n\}$, $\mathrm{prev} \in \overline{\Gamma}^3$, and $\mathrm{cur} \in (\overline{\Gamma} \cup \{\bot\})^3$ with slot $0$ fixed to $\vdash$ if $i = 1$ and slot $2$ fixed to $\dashv$ if $i = n$. (Number of states: $(n + 1) \cdot |\overline{\Gamma}|^3 \cdot (|\overline{\Gamma}| + 1)^3 = O(n)$, so $|Q| = O(n^2)$.) Write $\mathrm{empty}_i := (\vdash \text{ if } i=1 \text{ else } \bot,\; \bot,\; \dashv \text{ if } i=n \text{ else } \bot)$.
  - On $\sigma \in \widehat{\Gamma}$: if $p = n$, transition to $\mathsf{dead}_i$; else set $p' := p + 1$, form $\mathrm{cur}'$ from $\mathrm{cur}$ by writing $\sigma$ into slot $0$ if $p' = i - 1$, slot $1$ if $p' = i$, and slot $2$ if $p' = i + 1$ (keeping all other slots), and transition to $(p', \mathrm{prev}, \mathrm{cur}')$.
  - On $\#$: if $p = n$, no slot of $\mathrm{cur}$ is $\bot$, and $\mathrm{cur}[1] = \delta_{\mathrm{loc}}(\mathrm{prev}) \neq \bot_{\mathrm{bad}}$, transition to $(0, \mathrm{cur}, \mathrm{empty}_i)$; else transition to $\mathsf{dead}_i$.
  - On $\$$: if $p = 0$, transition to $\mathsf{win}$; else transition to $\mathsf{dead}_i$.
  - Start state: $s_i := (0, (c_1[i-1], c_1[i], c_1[i+1]), \mathrm{empty}_i)$.
- **Component $Q_{\mathrm{acc}}$:** Non-absorbing states are pairs $(a_{\mathrm{cur}}, a_{\mathrm{prev}}) \in \{0, 1\}^2$.
  - On $\sigma \in \widehat{\Gamma}$: if $\sigma = (q_{\mathrm{acc}}, g)$ for some $g \in \Gamma$, go to $(1, a_{\mathrm{prev}})$; else stay at $(a_{\mathrm{cur}}, a_{\mathrm{prev}})$.
  - On $\#$: go to $(0, a_{\mathrm{cur}})$.
  - On $\$$: if $a_{\mathrm{prev}} = 1$, go to $\mathsf{win}$; else go to $\mathsf{dead}_{\mathrm{acc}}$.
  - Start state: $s_{\mathrm{acc}} := (0, 0)$.

Set $S := \{s_1, \dots, s_n, s_{\mathrm{acc}}\}$. Clearly $\mathcal{A}$ and $S$ are constructed in polynomial time (in fact logspace).

#### Claim 1.1: $\mathcal{A}$ is aperiodic ($\delta(q, w^k) = \delta(q, w^{k+1})$ for $k := \max(n + 1, 3)$ and all $q \in Q, w \in \Sigma^*$)
Fix any $w \in \Sigma^*$ (if $w = \varepsilon$, trivial). On $\mathsf{win}$ and each $\mathsf{dead}_\alpha$, $w$ acts as the identity.
- **Case 1 ($w$ contains $\$$):** For every $q \in Q$, upon reading the first $\$$ in $w$, the state enters $\{\mathsf{win}, \mathsf{dead}_\alpha\}$, which is absorbing for all remaining letters. Hence $\delta(q, w) \in \{\mathsf{win}, \mathsf{dead}_\alpha\}$, so $\delta(q, w^2) = \delta(q, w)$.
- **Case 2 ($w$ contains neither $\#$ nor $\$$):** On $Q_i$, each letter of $w$ either absorbs into $\mathsf{dead}_i$ or increments $p$ by $1$ (up to $n$, after which the next letter enters $\mathsf{dead}_i$), so $\delta(q, w^{n+1}) = \mathsf{dead}_i$ and $\delta(q, w^{n+2}) = \delta(q, w^{n+1})$. On $Q_{\mathrm{acc}}$, $a_{\mathrm{cur}}$ is monotone nondecreasing in $\{0, 1\}$ and $a_{\mathrm{prev}}$ is unchanged, so $\delta(q, w^2) = \delta(q, w)$.
- **Case 3 ($w$ contains $\#$ and no $\$$):** Factor $w = u_1 \# u_2 \# \cdots \# u_r \# y$ with $r \ge 1$ and $u_1, \dots, u_r, y \in \widehat{\Gamma}^*$.
  - On $Q_{\mathrm{acc}}$: let $\alpha_j := \mathbf{1}[u_j \text{ has } q_{\mathrm{acc}}]$ and $\beta := \mathbf{1}[y \text{ has } q_{\mathrm{acc}}]$. From any $(a_c, a_p) \in \{0, 1\}^2$, reading $w$ leaves $a_{\mathrm{cur}} = \beta$ (independent of $(a_c, a_p)$). Reading $w$ a second time therefore enters $u_1 \#$ with $a_{\mathrm{cur}} = \beta$, producing $a_{\mathrm{prev}} = \alpha_r$ (if $r \ge 2$) or $a_{\mathrm{prev}} = \beta \vee \alpha_1$ (if $r = 1$), both completely independent of $(a_c, a_p)$, and $a_{\mathrm{cur}} = \beta$. Thus $\delta(\cdot, w^2)$ is constant on $Q_{\mathrm{acc}} \setminus \{\mathsf{win}, \mathsf{dead}_{\mathrm{acc}}\}$, and applying $w$ again gives the same constant, so $\delta(q, w^3) = \delta(q, w^2)$.
  - On $Q_i$: if $|u_j| \neq n$ for some $j \ge 2$, or $|y| > n$, then every non-absorbing state after $u_1 \#$ has $p = 0$ and is sent to $\mathsf{dead}_i$ during $u_2 \# \cdots \# u_r \# y$; thus $\delta(q, w) \in \{\mathsf{win}, \mathsf{dead}_i\}$ and $\delta(q, w^2) = \delta(q, w)$. Otherwise $|u_j| = n$ for all $j \ge 2$ and $|y| \le n$. After reading $w$, every surviving non-absorbing state $q' = \delta(q, w)$ has $p = |y|$, and every slot of $\mathrm{cur}$ corresponding to an index in $\{1, \dots, |y|\}$ equals the corresponding letter of $y$ (since the last $\#$ reset $p$ to $0$ and $\mathrm{cur}$ to $\mathrm{empty}_i$, and $y$ subsequently overwrote positions $1, \dots, |y|$). Now apply $w$ a second time starting from any such $q'$:
    - If $|y| + |u_1| \neq n$, reading $u_1 \#$ either exceeds $p = n$ or encounters $\#$ with $p \neq n$, sending $q'$ to $\mathsf{dead}_i$. Hence $\delta(q, w^2) \in \{\mathsf{win}, \mathsf{dead}_i\}$ and $\delta(q, w^3) = \delta(q, w^2)$.
    - If $|y| + |u_1| = n$, reading $u_1$ from $p = |y|$ fills all remaining indices $|y| + 1, \dots, n$ in $\mathrm{cur}$, so immediately before the first $\#$ of the second $w$, the triple $\mathrm{cur}$ is **completely determined** by the word $y u_1$ (independent of $q$). Therefore, reading $\#$ either sends $q'$ to $\mathsf{dead}_i$ or to the **unique** state $(0, \mathrm{cur}(y u_1), \mathrm{empty}_i)$, and reading the deterministic suffix $u_2 \# \cdots \# u_r \# y$ sends it to at most one non-absorbing state $q^* \in Q_i$. Hence $|\delta(Q_i \setminus \{\mathsf{win}, \mathsf{dead}_i\}, w^2) \setminus \{\mathsf{win}, \mathsf{dead}_i\}| \le 1$. If empty, $\delta(q, w^3) = \delta(q, w^2)$; if $\{q^*\}$, either $\delta(q^*, w) = q^*$ (so $\delta(q, w^3) = \delta(q, w^2)$) or $\delta(q^*, w) \in \{\mathsf{win}, \mathsf{dead}_i\}$ (absorbing, so $\delta(q, w^4) = \delta(q, w^3)$).

In all cases $\delta(q, w^k) = \delta(q, w^{k+1})$ for $k = \max(n + 1, 3)$, so $\mathcal{A}$ is aperiodic. $\square$

#### Claim 1.2: $S$ is synchronizable in $\mathcal{A}$ if and only if $M$ accepts $x$
Since $\mathsf{win}$ is the only state reachable from more than one component (every other state stays in its own component's disjoint state set) and $|S| = n + 1 \ge 3$, a word $w \in \Sigma^*$ satisfies $|\delta(S, w)| = 1$ iff $\delta(S, w) = \{\mathsf{win}\}$. Because $\mathsf{win}$ is absorbing and entered only on $\$$, $\delta(S, w) = \{\mathsf{win}\}$ iff some prefix $w' \$$ of $w$ (with $w' \in (\widehat{\Gamma} \cup \{\#\})^*$) satisfies:
1. From each $s_i$, $w'$ ends at $p = 0$ without entering $\mathsf{dead}_i$ — forcing $w' = u_1 \# u_2 \# \cdots \# u_T \#$ with each $u_t \in \widehat{\Gamma}^n$ (and $T \ge 1$, because $s_{\mathrm{acc}} = (0, 0)$ requires at least one $\#$ before $\$$ to set $a_{\mathrm{prev}} = 1$).
2. For each $t = 1, \dots, T$ and $i = 1, \dots, n$, $u_t[i] = \delta_{\mathrm{loc}}(u_{t-1}[i-1], u_{t-1}[i], u_{t-1}[i+1])$ (with $u_0 := c_1$ and sentinels $\vdash, \dashv$) — forcing by induction that $u_t = c_{t+1}$, the exact $t$-th successor configuration of $c_1$.
3. From $s_{\mathrm{acc}}$, $w'$ ends with $a_{\mathrm{prev}} = 1$ — forcing $u_T = c_{T+1}$ to contain a symbol $(q_{\mathrm{acc}}, g)$.

Such a word exists iff $M$ reaches $q_{\mathrm{acc}}$ from $c_1$ in $T \ge 1$ steps, iff $M$ accepts $x$. $\square$

---

## 2. Theorem 2: Commutative DFAs (`Subset Sync`) and Kleene-Commutative PFAs (`Careful Sync`) in $\mathsf{NL} \subseteq \mathsf{P}$

**Theorem 2.**
1. *For any **commutative** complete DFA $\mathcal{A} = (Q, \Sigma, \delta)$ and any nonempty $S \subseteq Q$, $S$ is subset-synchronizable iff every pair $\{p, q\} \subseteq S$ is synchronizable. Hence `Subset synchronizability` is in $\mathsf{NL} \subseteq \mathsf{P}$ ($O(|\Sigma| n^2)$ time).*
2. *For any **Kleene-commutative** partial DFA $\mathcal{A} = (Q, \Sigma, \delta)$, let $\Sigma_{\mathrm{tot}} := \{a \in \Sigma : \delta(q, a) \text{ is defined for all } q \in Q\}$. Then $\mathcal{A}$ is carefully synchronizable iff the complete commutative DFA $(Q, \Sigma_{\mathrm{tot}}, \delta|_{Q \times \Sigma_{\mathrm{tot}}})$ is synchronizing, iff every pair $\{p, q\} \subseteq Q$ is synchronizable using letters in $\Sigma_{\mathrm{tot}}$. Hence `Careful synchronizability` is in $\mathsf{NL} \subseteq \mathsf{P}$ ($O(|\Sigma| n^2)$ time).*

### Proof
1. ($\Rightarrow$) Immediate. ($\Leftarrow$) For each unordered pair $e = \{p, q\} \subseteq S$ with $p \neq q$, choose $w_e \in \Sigma^*$ such that $\delta(p, w_e) = \delta(q, w_e)$. Concatenate all these words in an arbitrary order to obtain $W := w_{e_1} w_{e_2} \cdots w_{e_m}$. For any distinct $p, q \in S$ with $e = \{p, q\} = e_j$, write $W = u w_e v$. By commutativity, the letters of $W$ can be permuted so that $w_e$ acts first:
   $$\delta(p, W) = \delta(p, w_e u v) = \delta(\delta(p, w_e), u v) = \delta(\delta(q, w_e), u v) = \delta(q, w_e u v) = \delta(q, W).$$
   Thus $|\delta(S, W)| = 1$. Pairwise reachability of the diagonal $\{(q, q) : q \in Q\}$ from $(p, q)$ in the product graph $Q \times Q$ runs in $\mathsf{NL}$ (or $O(|\Sigma| n^2)$ total time via a single reverse BFS from the diagonal marking all synchronizable pairs).

2. ($\Leftarrow$) Any reset word $w \in \Sigma_{\mathrm{tot}}^*$ is defined on every $q \in Q$ (since every letter of $\Sigma_{\mathrm{tot}}$ is total on $Q$) and maps $Q$ to a singleton, so it carefully synchronizes $\mathcal{A}$. ($\Rightarrow$) Suppose $w \in \Sigma^*$ carefully synchronizes $\mathcal{A}$, and let $a \in \Sigma$ be any letter occurring in $w$. Write $w = u a v$. By Kleene commutativity applied inductively to swap $a$ leftward past each letter of $u$, for every $q \in Q$, $\delta(q, a u v)$ is defined iff $\delta(q, u a v)$ is defined. Since $w$ is defined on all of $Q$, $\delta(q, a u v)$ is defined for all $q \in Q$, which in particular requires $\delta(q, a)$ to be defined for all $q \in Q$. Hence $a \in \Sigma_{\mathrm{tot}}$. Since $a$ was arbitrary, $w \in \Sigma_{\mathrm{tot}}^*$, so $w$ is a reset word of the complete commutative DFA $(Q, \Sigma_{\mathrm{tot}}, \delta|_{Q \times \Sigma_{\mathrm{tot}}})$. The pairwise criterion then follows from (1) with $S = Q$. $\square$

---

## 3. Background Context (Subsumed by `arXiv:1703.06356v3`): Order-Blind `Subset Synchronizability` for Monotonic DFAs

> *Attribution:* Subsumed by Ryzhikov & Shemyakov (`arXiv:1703.06356v3`, 2017; `tm-pairwise`, `cor-check-set`, and sharper `tm-sycn-upper` bound $(n-2)^2/4$ for $n \ge 8$). Included only as background with the immediate $\mathsf{NL}$ remark from reachability in $Q \times Q$.

**Theorem 3 (known, `1703.06356v3`; $\mathsf{NL}$ remark).** *For any **monotonic** complete DFA $\mathcal{A} = (Q, \Sigma, \delta)$ (even when the preserved linear order $\le$ is **not given** in the input) and any nonempty $S \subseteq Q$, $S$ is subset-synchronizable iff every pair $\{p, q\} \subseteq S$ is synchronizable. Moreover, whenever $S$ is synchronizable, it admits a synchronizing word of length at most $\binom{n}{2}$ (sharpened to $(n-2)^2/4$ for $n \ge 8$ in `1703.06356v3`). Hence `Subset synchronizability` is in $\mathsf{NL} \subseteq \mathsf{P}$ ($O(|\Sigma| n^2)$ time).*

### Proof
($\Rightarrow$) Immediate. ($\Leftarrow$) Let $\le$ be any (unknown) linear order on $Q$ preserved by every $a \in \Sigma$; by induction on word length, every word $w \in \Sigma^*$ also preserves $\le$. Let $p_{\min} := \min_\le S$ and $q_{\max} := \max_\le S$. By hypothesis, there exists a word $w \in \Sigma^*$ with $\delta(p_{\min}, w) = \delta(q_{\max}, w)$, and taking a shortest path from $\{p_{\min}, q_{\max}\}$ to a singleton in the graph of unordered pairs $\binom{Q}{2}$ gives $|w| \le \binom{n}{2}$. For every $r \in S$, $p_{\min} \le r \le q_{\max}$ implies
$$\delta(p_{\min}, w) \le \delta(r, w) \le \delta(q_{\max}, w) = \delta(p_{\min}, w),$$
so $\delta(r, w) = \delta(p_{\min}, w)$ for all $r \in S$, i.e., $|\delta(S, w)| = 1$. Testing all pairs $\{p, q\} \subseteq S$ via reverse BFS from the diagonal runs in $O(|\Sigma| n^2)$ time (and in $\mathsf{NL}$) without needing to compute $\le$. $\square$
