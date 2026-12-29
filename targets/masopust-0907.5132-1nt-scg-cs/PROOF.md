# Proof: Every One-Nonterminal Erasing Scattered Context Language Is Context-Sensitive

**Problem source:** T. Masopust and A. Meduna, *"Descriptional Complexity of Three-Nonterminal Scattered Context Grammars: An Improvement"*, `arXiv:0907.5132v1` (*EPTCS* 3, 2009, `doi:10.4204/EPTCS.3.17`), Section 4 (`Conclusion`), following A. Meduna, *"Terminating left-hand sides of scattered context productions"*, *Theoretical Computer Science* 237:423–427 (2000, `doi:10.1016/S0304-3975(99)00292-3`).

**Answer:** **No** — no one-nonterminal scattered context grammar (even allowing erasing productions) can generate a non-context-sensitive language. In fact, every such language lies in $\mathrm{NSPACE}(\max(1, n))$.

---

## 1. Definitions and Notation

A *one-nonterminal scattered context grammar* (1-SCG) is a quadruple $G = (\{S\}, T, P, S)$, where $T$ is a finite terminal alphabet with $S \notin T$, and $P$ is a finite set of productions of the form
$$p : (\underbrace{S, S, \dots, S}_{k_p}) \to (x_{p,1}, x_{p,2}, \dots, x_{p,k_p}),$$
with $k_p \ge 1$ and $x_{p,i} \in (\{S\} \cup T)^*$ for all $1 \le i \le k_p$. (Erasing components $x_{p,i} = \varepsilon$ are allowed.)

A single derivation step $\sigma \Rightarrow_p \tau$ holds for $\sigma, \tau \in (\{S\} \cup T)^*$ if and only if there exist strings $u_1, \dots, u_{k_p + 1} \in (\{S\} \cup T)^*$ such that
$$\sigma = u_1 S u_2 S \cdots u_{k_p} S u_{k_p + 1}, \qquad \tau = u_1 x_{p,1} u_2 x_{p,2} \cdots u_{k_p} x_{p,k_p} u_{k_p + 1}.$$
We call the $k_p$ displayed occurrences of $S$ the *rewritten positions* of the step, the occurrences of $S$ inside the factors $u_1, \dots, u_{k_p + 1}$ the *untouched positions* (each occurrence in $\sigma$ corresponds canonically to its twin occurrence in $\tau$ at the same offset inside the same $u_j$), and the occurrences of $S$ inside $x_{p,1}, \dots, x_{p,k_p}$ the *newly created positions* in $\tau$. Similarly, every terminal occurrence in $\sigma$ lies inside some $u_j$ and persists unchanged in $\tau$ at the same relative order.

Let $L(G) := \{w \in T^* : S \Rightarrow^* w\}$. Note that in any derivation $\sigma_0 \Rightarrow \sigma_1 \Rightarrow \dots \Rightarrow \sigma_L = w$, terminal symbols are never erased or reordered, so $|\sigma_0|_T \le |\sigma_1|_T \le \dots \le |\sigma_L|_T = |w|$.

For any string $\sigma \in (\{S\} \cup T)^*$, write $\sigma$ uniquely as
$$\sigma = S^{c_0} a_1 S^{c_1} a_2 \cdots a_m S^{c_m},$$
where $m = |\sigma|_T \ge 0$, $a_1, \dots, a_m \in T$, and $c_0, \dots, c_m \in \mathbb{N} = \{0, 1, 2, \dots\}$. A *maximal $S$-run* of $\sigma$ is a nonempty block $S^{c_r}$ ($c_r \ge 1$) at a specific index $r \in \{0, \dots, m\}$; we denote its length by $|r| = c_r$. (If $\sigma \in T^*$, then $\sigma$ has no maximal $S$-runs.)

If $P = \emptyset$, then $L(G) = \emptyset$, which is trivially context-sensitive. Assume henceforth $P \neq \emptyset$, and define the grammar constants:
- $K := \max_{p \in P} k_p \ge 1$,
- $D_{\max} := \max_{p \in P,\; 1 \le i \le k_p} |x_{p,i}|_S \ge 0$,
- $P_{\mathrm{pure}} := \{p \in P : |x_{p,i}|_T = 0 \text{ for all } 1 \le i \le k_p\}$ (the *pure-$S$ productions*, i.e., $x_{p,i} \in \{S\}^*$ for all $i$),
- for each $p \in P_{\mathrm{pure}}$, $\Delta_p := \left(\sum_{i=1}^{k_p} |x_{p,i}|_S\right) - k_p \in \mathbb{Z}$.

Notice that every production $p \in P \setminus P_{\mathrm{pure}}$ satisfies $\sum_{i=1}^{k_p} |x_{p,i}|_T \ge 1$, so in any derivation of $w \in T^*$ of length $n = |w|$, productions from $P \setminus P_{\mathrm{pure}}$ are applied **at most $n$ times**.

Furthermore, if $p \in P_{\mathrm{pure}}$ and a maximal $S$-run $r$ in $\sigma$ has length $|r| \ge k_p$, then $p$ can be applied *strictly inside $r$* (choosing all $k_p$ rewritten positions inside $r$): this leaves every terminal and every other maximal $S$-run completely unchanged, and replaces $S^{|r|}$ by $S^{|r| + \Delta_p}$ (since $S^{|r| - k_p} S^{|x_{p,1}|_S} \cdots S^{|x_{p,k_p}|_S} = S^{|r| + \Delta_p}$).

---

## 2. Main Theorem

**Theorem.** *Let $G = (\{S\}, T, P, S)$ be a one-nonterminal scattered context grammar (possibly with erasing productions). There exists a constant $B = B(G) \ge 1$ such that for every $w \in L(G)$ of length $n = |w|$, there exists a derivation $S = \sigma_0 \Rightarrow \sigma_1 \Rightarrow \dots \Rightarrow \sigma_L = w$ in $G$ satisfying*
$$|\sigma_t| \le B \cdot \max(1, n) \qquad \text{for all } 0 \le t \le L.$$
*Consequently, $L(G) \in \mathrm{NSPACE}(\max(1, n))$. By Kuroda's theorem (1964), $L(G) \setminus \{\varepsilon\}$ is context-sensitive (and $L(G)$ itself is context-sensitive under the standard convention permitting a start production $S' \to \varepsilon$ when $\varepsilon \in L(G)$).*

### Proof — Cases 1 and 2 (Easy Linear-Total-Nonterminal Cases)

Let $\pi = (\sigma_0, \sigma_1, \dots, \sigma_L)$ be any derivation of $w \in T^*$ with $n = |w|$.

**Case 1: Every $p \in P_{\mathrm{pure}}$ satisfies $\Delta_p \le 0$** (this includes $P_{\mathrm{pure}} = \emptyset$).  
Every application of $p \in P_{\mathrm{pure}}$ changes $|\sigma|_S$ by $\Delta_p \le 0$. Every application of $p \in P \setminus P_{\mathrm{pure}}$ increases $|\sigma|_S$ by at most $\sum_{i=1}^{k_p} |x_{p,i}|_S - k_p \le K D_{\max}$. Since $|\sigma_0|_S = 1$ and $P \setminus P_{\mathrm{pure}}$ is used at most $n$ times,
$$|\sigma_t|_S \le 1 + n K D_{\max} \qquad (0 \le t \le L).$$
Because $|\sigma_t|_T \le n$, we obtain $|\sigma_t| \le n + 1 + n K D_{\max} \le (K D_{\max} + 2) \cdot \max(1, n)$ for all $t$.

**Case 2: Every $p \in P_{\mathrm{pure}}$ satisfies $\Delta_p \ge 0$.**  
Every application of $p \in P_{\mathrm{pure}}$ changes $|\sigma|_S$ by $\Delta_p \ge 0$. Every application of $p \in P \setminus P_{\mathrm{pure}}$ decreases $|\sigma|_S$ by at most $k_p \le K$. Since $|\sigma_L|_S = |w|_S = 0$ and $P \setminus P_{\mathrm{pure}}$ is used at most $n$ times between step $t$ and step $L$,
$$0 = |\sigma_L|_S \ge |\sigma_t|_S - n K \implies |\sigma_t|_S \le n K \qquad (0 \le t \le L).$$
Hence $|\sigma_t| \le (K + 1) n \le (K + 1) \cdot \max(1, n)$ for all $t$. (In fact, in Case 2 we must have $n \ge 1$ since $|\sigma_0|_S = 1 > 0 = |\sigma_L|_S$.)

---

### Proof — Case 3 (Both Positive and Negative Pure-$S$ Rules Exist)

Assume there exist $p_+, p_- \in P_{\mathrm{pure}}$ with $\Delta_+ := \Delta_{p_+} > 0$ and $\Delta_- := \Delta_{p_-} < 0$. Set $d_- := -\Delta_- = |\Delta_-| \ge 1$,
$$g_0 := \Delta_+ \cdot d_- \ge 1, \qquad B_1 := (K + 1)(K + g_0 + K D_{\max}) + K.$$
Note that $B_1 \ge 2(1 + 1 + 0) + 1 = 5 > 1$, and $B_1$ depends only on $G$ (not on $w$ or $n$).

We first establish two elementary structural lemmas about a single derivation step $\sigma \Rightarrow_p \tau$, where $\sigma = u_1 S u_2 S \cdots u_k S u_{k+1}$ and $\tau = u_1 x_1 u_2 x_2 \cdots u_k x_k u_{k+1}$ ($1 \le k \le K$, $|x_i|_S \le D_{\max}$).

**Lemma 1 (Unique Parent Run — Backward Step).** *Let $r'$ be a maximal $S$-run in $\tau$, and let $U(r')$ be the set of untouched $S$-positions belonging to $r'$ (viewed simultaneously as positions in $\sigma$ and in $\tau$). Then:*
1. *$|U(r')| \ge |r'| - K D_{\max}$.*
2. *All positions of $U(r')$ belong to a single maximal $S$-run of $\sigma$.*

*Proof of Lemma 1.* (1) Every non-untouched $S$-position in $\tau$ lies inside some $x_i$ ($1 \le i \le k$). Since $\sum_{i=1}^k |x_i|_S \le k D_{\max} \le K D_{\max}$, at most $K D_{\max}$ positions of $r'$ are non-untouched.

(2) Let $p_1 < p_2$ be any two positions in $U(r')$, corresponding to untouched occurrences inside $u_{j_1}$ and $u_{j_2}$ ($j_1 \le j_2$). Suppose for contradiction that in $\sigma$ some terminal symbol $a \in T$ lies strictly between the preimages of $p_1$ and $p_2$. Because the rewritten positions of $\sigma$ hold $S \notin T$, the terminal $a$ must lie inside some factor $u_j$ with $j_1 \le j \le j_2$, strictly after $p_1$ (if $j = j_1$) and strictly before $p_2$ (if $j = j_2$). Since $u_1, \dots, u_{k+1}$ occur in the same left-to-right order in $\tau$, that same occurrence of $a$ lies strictly between $p_1$ and $p_2$ in $\tau$, contradicting that $p_1$ and $p_2$ belong to the same maximal $S$-run $r'$ of $\tau$. $\square$

**Lemma 2 (Surviving Sub-block — Forward Step).** *Let $r$ be a maximal $S$-run in $\sigma$ with $|r| \ge B_1$. Then there exist a maximal $S$-run $r'$ in $\tau$ and a subset $V \subseteq r$ of untouched $S$-positions such that $|V| \ge K + g_0$ and all positions of $V$ land inside $r'$ in $\tau$.*

*Proof of Lemma 2.* Let $s \in \{0, \dots, k\}$ be the number of rewritten positions of $\sigma$ that lie inside $r$. Removing these $s$ positions partitions the remaining $|r| - s$ untouched $S$-positions of $r$ into $s + 1$ (possibly empty) contiguous blocks $\alpha_0, \alpha_1, \dots, \alpha_s$ of $S$'s in $\sigma$. Because no rewritten position and no terminal symbol lies inside any $\alpha_\ell$, each $\alpha_\ell$ is a contiguous substring of a single untouched factor $u_j$, and therefore remains a contiguous block of $S$'s in $\tau$; hence all positions of $\alpha_\ell$ lie inside a single maximal $S$-run of $\tau$.

Since $\sum_{\ell=0}^s |\alpha_\ell| = |r| - s$, choosing $\ell^*$ maximizing $|\alpha_\ell|$ yields
$$(s + 1)|\alpha_{\ell^*}| \ge |r| - s \ge B_1 - K = (K + 1)(K + g_0 + K D_{\max}).$$
Because $1 \le s + 1 \le K + 1$, it follows that $|\alpha_{\ell^*}| \ge K + g_0 + K D_{\max} \ge K + g_0$. Taking $V := \alpha_{\ell^*}$ and $r'$ to be the unique maximal $S$-run of $\tau$ containing $\alpha_{\ell^*}$ finishes the proof. $\square$

**Note on freshness.** Given a step $\sigma_{t-1} \Rightarrow_p \sigma_t$ ($1 \le t \le L$) with $\sigma_{t-1} = u_1 S \cdots u_k S u_{k+1}$ and $\sigma_t = u_1 x_1 \cdots u_k x_k u_{k+1}$, call a maximal $S$-run $r$ of $\sigma_t$ *untouched* if all positions of $r$, together with its immediately adjacent left character (if $r$ does not start at position $1$) and its immediately adjacent right character (if $r$ does not end at position $|\sigma_t|$), belong to the same factor $u_j$ (for a single $j \in \{1, \dots, k+1\}$). Otherwise call the pair $(t, r)$ *fresh*. Note that if $r$ is untouched in $\sigma_t$ and $|r| = M(\pi)$ (or more generally if $j = 1$ when $r$ starts at position $1$, and $j = k+1$ when $r$ ends at position $|\sigma_t|$), then the exact same maximal $S$-run $r$ (with the same length $|r|$ and the same flanking terminals or word boundaries) already appears inside $u_j$ in $\sigma_{t-1}$ (for $|r| = M(\pi)$, any rewritten $S$ immediately adjacent to $r$ in $\sigma_{t-1}$ would belong to a maximal $S$-run of length $\ge M(\pi) + 1$, contradicting the definition of $M(\pi)$).

**Main Claim (Run-Length Bound).** *For every $w \in L(G)$, there exists a derivation $\pi = (\sigma_0, \dots, \sigma_L)$ of $w$ such that every maximal $S$-run $r$ in every $\sigma_t$ ($0 \le t \le L$) satisfies $|r| < B_1$.*

*Proof of Main Claim.* Fix $w \in L(G)$. For any derivation $\pi = (\sigma_0, \dots, \sigma_L)$ of $w$ (where each step records its specific production $p_t \in P$ and factorization $u_1, \dots, u_{k_t + 1}$), define:
- $M(\pi) := \max(\{0\} \cup \{|r| : 0 \le t \le L,\; r \text{ is a maximal } S\text{-run of } \sigma_t\})$,
- $C(\pi) := |\{(t, r) : 1 \le t \le L,\; r \text{ is a maximal } S\text{-run of } \sigma_t,\; |r| = M(\pi),\; (t, r) \text{ is fresh}\}|$.

Since $M(\pi), C(\pi) \in \mathbb{N}$ and $\mathbb{N}^2$ is well-ordered lexicographically, choose a derivation $\pi$ of $w$ minimizing $(M(\pi), C(\pi))$.

Suppose for contradiction that $M := M(\pi) \ge B_1$. Let
$$t_0 := \min\{t \in \{0, \dots, L\} : \sigma_t \text{ contains a maximal } S\text{-run of length } M\},$$
and let $r^*$ be a maximal $S$-run of $\sigma_{t_0}$ with $|r^*| = M$. Because $\sigma_0 = S$ has only a run of length $1 < B_1 \le M$ and $\sigma_L = w \in T^*$ has no maximal $S$-runs, we have $1 \le t_0 \le L - 1$. Moreover, $(t_0, r^*)$ is **fresh**: if $r^*$ were untouched at step $t_0$, then $\sigma_{t_0 - 1}$ would already contain a maximal $S$-run of length $M$, contradicting minimality of $t_0$.

We now build a lineage of maximal $S$-runs $r(t)$ in $\sigma_t$ for $t_1 \le t \le t_2$ (with $1 \le t_1 < t_0 < t_2 \le L - 1$) together with untouched witness sets $U_t$ ($t_1 \le t \le t_2 - 1$):

1. **Backward walk ($t = t_0, t_0 - 1, \dots, t_1$).** Start with $r(t_0) := r^*$. As long as $|r(t)| \ge B_1$, apply Lemma 1 to the step $\sigma_{t-1} \Rightarrow_{p_{t-1}} \sigma_t$ and the run $r(t)$. Since
   $$|U(r(t))| \ge |r(t)| - K D_{\max} \ge B_1 - K D_{\max} = (K + 1)(K + g_0) + K^2 D_{\max} + K \ge K + g_0 \ge 1,$$
   $U(r(t))$ is nonempty and lies inside a unique maximal $S$-run of $\sigma_{t-1}$; call this run $r(t - 1)$ and set $U_{t-1} := U(r(t))$. Stop at the first index $t_1 < t_0$ such that $|r(t_1)| < B_1$ (this must occur with $t_1 \ge 0$ because $\sigma_0 = S$ has $|r(0)| = 1 < B_1$). Note that $|r(t_1)| \ge |U_{t_1}| \ge K + g_0 \ge 2 > 1 = |\sigma_0|$, so in fact $t_1 \ge 1$.

2. **Forward walk ($t = t_0, t_0 + 1, \dots, t_2$).** Start with $r(t_0) = r^*$. As long as $|r(t)| \ge B_1$, apply Lemma 2 to the step $\sigma_t \Rightarrow_{p_t} \sigma_{t+1}$ and the run $r(t)$ to obtain a maximal $S$-run $r(t + 1)$ of $\sigma_{t+1}$ and an untouched subset $U_t := V \subseteq r(t)$ with $|U_t| \ge K + g_0$ landing inside $r(t + 1)$. Stop at the first index $t_2 > t_0$ such that $|r(t_2)| < B_1$ (this must occur because $\sigma_L = w \in T^*$ has no maximal $S$-runs; moreover $|r(t_2)| \ge |U_{t_2 - 1}| \ge K + g_0 > 0$, so $t_2 \le L - 1$).

By construction, for every $t \in [t_1, t_2]$:
- $|r(t)| \ge K + g_0$,
- for $t \in \{t_1, t_2\}$, $K + g_0 \le |r(t)| \le B_1 - 1$,
- for $t \in [t_1 + 1, t_2 - 1]$, $B_1 \le |r(t)| \le M$,
- for every $t \in [t_1, t_2 - 1]$, $U_t$ consists of at least $K + g_0 > g_0$ untouched $S$-positions of the step $\sigma_t \Rightarrow_{p_t} \sigma_{t+1}$, all lying in $r(t)$ of $\sigma_t$ and all landing in $r(t + 1)$ of $\sigma_{t+1}$.

**Surgery.** For each $t \in [t_1, t_2]$, let $\sigma'_t$ be the unique string obtained from $\sigma_t$ by deleting exactly $g_0$ symbols $S$ from the maximal $S$-run $r(t)$ (well-defined because $|r(t)| \ge K + g_0 > g_0$, and replacing $S^{|r(t)|}$ with $S^{|r(t)| - g_0}$ yields a nonempty run of length $|r(t)| - g_0 \ge K \ge 1$, leaving all terminals and all other maximal $S$-runs identical). Construct a new sequence $\pi'$ from $\sigma_0$ to $\sigma_L$ as follows:

1. **Prefix:** Keep $\sigma_0 \Rightarrow \sigma_1 \Rightarrow \dots \Rightarrow \sigma_{t_1}$ unchanged.
2. **Down-pump at $t_1$:** Starting at $\sigma_{t_1}$, apply $p_-$ strictly inside run $r(t_1)$ exactly $\Delta_+$ times. After $i$ applications ($0 \le i \le \Delta_+$), the length of run $r(t_1)$ is $h_i := |r(t_1)| - i d_-$. For every $0 \le i < \Delta_+$,
   $$h_i \ge (K + g_0) - (\Delta_+ - 1) d_- = K + d_- > K \ge k_-,$$
   so each application of $p_-$ strictly inside $r(t_1)$ is valid. After $\Delta_+$ applications, $h_{\Delta_+} = |r(t_1)| - \Delta_+ d_- = |r(t_1)| - g_0$, so the resulting string is exactly $\sigma'_{t_1}$.
3. **Shifted middle ($t = t_1, \dots, t_2 - 1$):** Apply step $p_t$ from $\sigma'_t$ to $\sigma'_{t+1}$. To see this is valid, write $\sigma_t = u_1 S \cdots u_{k_t} S u_{k_t + 1}$ and $\sigma_{t+1} = u_1 x_1 \cdots u_{k_t} x_{k_t} u_{k_t + 1}$ for the original step. Choose any $g_0$ positions from $U_t$ (possible since $|U_t| \ge K + g_0 > g_0$), and delete those $g_0$ occurrences of $S$ from the factors $u_1, \dots, u_{k_t + 1}$ to obtain $u'_1, \dots, u'_{k_t + 1}$. Because all $g_0$ deleted occurrences lie in the single run $r(t)$ of $\sigma_t$, we have $u'_1 S \cdots u'_{k_t} S u'_{k_t + 1} = \sigma'_t$ identically (removing any $g_0$ symbols from $S^{|r(t)|}$ yields $S^{|r(t)| - g_0}$). Because all $g_0$ deleted occurrences land in the single run $r(t + 1)$ of $\sigma_{t+1}$, we have $u'_1 x_1 \cdots u'_{k_t} x_{k_t} u'_{k_t + 1} = \sigma'_{t+1}$ identically. Thus $\sigma'_t \Rightarrow_{p_t} \sigma'_{t+1}$ is a valid derivation step!
4. **Up-pump at $t_2$:** Starting at $\sigma'_{t_2}$, apply $p_+$ strictly inside run $r(t_2)$ exactly $d_-$ times. After $j$ applications ($0 \le j \le d_-$), the length of run $r(t_2)$ is $q_j := (|r(t_2)| - g_0) + j \Delta_+$. For every $0 \le j < d_-$,
   $$q_j \ge (K + g_0 - g_0) + 0 = K \ge k_+,$$
   so each application of $p_+$ strictly inside $r(t_2)$ is valid. After $d_-$ applications, $q_{d_-} = |r(t_2)| - g_0 + d_- \Delta_+ = |r(t_2)|$, so the resulting string is exactly $\sigma_{t_2}$.
5. **Suffix:** Keep $\sigma_{t_2} \Rightarrow \sigma_{t_2 + 1} \Rightarrow \dots \Rightarrow \sigma_L$ unchanged.

Hence $\pi'$ is a valid derivation of $w$ in $G$. Finally, we compare $(M(\pi'), C(\pi'))$ with $(M, C(\pi))$:

- **Down-pump steps:** At each step $1 \le i \le \Delta_+$, the modified run $r(t_1)$ has length $h_i < |r(t_1)| \le B_1 - 1 < M$, while every other maximal $S$-run $r' \neq r(t_1)$ is separated from $r(t_1)$ by at least one terminal symbol (which lies untouched inside $u_1$ or $u_{k_- + 1}$ alongside all of $r'$ and its flanking neighbors or word boundary). Thus every $r' \neq r(t_1)$ is **untouched** and has the same length as in $\sigma_{t_1}$ (in fact, $< M$ since $t_1 < t_0$). These steps therefore introduce no run of length $> M$ and contribute $0$ to $C(\pi')$.
- **Up-pump steps:** At each step $1 \le j \le d_-$, the modified run $r(t_2)$ has length $q_j \le |r(t_2)| \le B_1 - 1 < M$, while every other maximal $S$-run $r' \neq r(t_2)$ is untouched (by the same terminal-separation argument) and has the same length as in $\sigma_{t_2}$ ($\le M$). These steps therefore introduce no run of length $> M$ and contribute $0$ to $C(\pi')$.
- **Shifted middle steps ($t = t_1, \dots, t_2 - 1$):** At $\sigma'_{t+1}$, run $r(t + 1)$ has length $|r(t + 1)| - g_0 < M$, so it contributes $0$ to $C(\pi')$. Every other maximal $S$-run $r' \neq r(t + 1)$ has the exact same length as in $\sigma_{t+1}$ ($\le M$). Moreover, if $r'$ was untouched at step $\sigma_t \Rightarrow_{p_t} \sigma_{t+1}$ — meaning $r'$ and its adjacent terminal(s)/boundary lay strictly inside a single factor $u_j$ — then since $U_t$ lands only in $r(t + 1) \neq r'$, none of the $g_0$ deleted occurrences lay in $r'$, so $r'$ and its same adjacent terminal(s)/boundary lie strictly inside $u'_j$; thus $r'$ remains untouched in $\sigma'_t \Rightarrow_{p_t} \sigma'_{t+1}$. Contrapositively, every fresh $(t + 1, r')$ of length $M$ in this segment of $\pi'$ corresponds to a distinct fresh $(t + 1, r')$ of length $M$ in the original derivation $\pi$.
- **Strict drop:** The original pair $(t_0, r^*)$ satisfies $t_0 \in [t_1 + 1, t_2 - 1]$, is fresh in $\pi$, and has length $M$ in $\pi$; in $\pi'$, its length drops to $M - g_0 < M$.
- **Prefix and suffix:** Unchanged from $\pi$, so every run has length $\le M$ and fresh runs of length $M$ match those of $\pi$ one-for-one.

Therefore $M(\pi') \le M$. If $M(\pi') < M$, then $(M(\pi'), C(\pi')) <_{\mathrm{lex}} (M, C(\pi))$; if $M(\pi') = M$, then $C(\pi') \le C(\pi) - 1 < C(\pi)$, again giving $(M(\pi'), C(\pi')) <_{\mathrm{lex}} (M, C(\pi))$. This contradicts the minimality of $\pi$, proving $M(\pi) < B_1$. $\square$

**Completing Case 3.** Let $\pi$ be a derivation of $w \in L(G)$ ($n = |w|$) with $M(\pi) \le B_1 - 1$. For every $0 \le t \le L$, the string $\sigma_t$ contains at most $n$ terminals, hence at most $n + 1$ maximal $S$-runs, each of length at most $B_1 - 1$. Therefore:
$$|\sigma_t| \le n + (n + 1)(B_1 - 1) = n B_1 + (B_1 - 1) \le (2 B_1 - 1) \cdot \max(1, n).$$

Combining Cases 1, 2, and 3, take $B := \max(K D_{\max} + 2,\; K + 1,\; 2 B_1 - 1)$ (or simply $K D_{\max} + 2$ if Case 1 holds, $K + 1$ if Case 2 holds, $2 B_1 - 1$ if Case 3 holds). Then every $w \in L(G)$ has a derivation in $G$ whose sentential forms all have length at most $B \cdot \max(1, |w|)$.

---

## 3. Linear-Space Recognition and Context-Sensitivity

Fix $G = (\{S\}, T, P, S)$ and its constant $B = B(G) \ge 1$. Construct a nondeterministic Turing machine $\mathcal{M}$ with a single work tape over alphabet $T \cup \{S\}$ (plus blank) that, on input $w \in T^*$ of length $n = |w|$:
1. Marks off a workspace of exactly $B \cdot \max(1, n)$ tape cells (easily done in deterministic linear space by copying the input $B$ times, or 1 copy if $n = 0$).
2. Writes $S$ on the tape as the initial sentential form $\sigma$.
3. Repeatedly chooses nondeterministically a production $p = (S^k) \to (x_1, \dots, x_k) \in P$ and $k$ distinct occurrences of $S$ in the current sentential form $\sigma$ (marking them in left-to-right order using a constant-size extended tape alphabet, say $T \cup \{S, \widehat{S}\}$), first checks that $|\sigma| + \sum_{i=1}^k |x_i| - k \le B \cdot \max(1, n)$ (rejecting immediately otherwise), then writes the resulting string $\tau$ onto a second track of the same $B \cdot \max(1, n)$ workspace (avoiding any intermediate shift overflow), and sets $\sigma := \tau$.
4. At any step, $\mathcal{M}$ may nondeterministically check whether $\sigma = w$ (using the input tape read-only) and accept if so.

- **Soundness:** Every accepting run records a valid derivation $S \Rightarrow^* w$ in $G$, so $w \in L(G)$.
- **Completeness:** By the Theorem, every $w \in L(G)$ has a derivation $S = \sigma_0 \Rightarrow \dots \Rightarrow \sigma_L = w$ with $|\sigma_t| \le B \cdot \max(1, |w|)$ for all $t$, so $\mathcal{M}$ can guess this derivation without ever exceeding its workspace and accept.
- **Space bound:** $\mathcal{M}$ uses $B \cdot \max(1, n) = O(\max(1, n))$ cells on a constant-size work-tape alphabet. By linear space compression, $L(G) \in \mathrm{NSPACE}(\max(1, n))$.

By Kuroda's theorem (1964), the class of $\varepsilon$-free languages accepted by linear-bounded automata ($\mathrm{NSPACE}(n)$) equals the class of context-sensitive languages $\mathcal{L}(\mathrm{CS})$. Therefore $L(G) \setminus \{\varepsilon\} \in \mathcal{L}(\mathrm{CS})$ (and $L(G) \in \mathcal{L}(\mathrm{CS})$ under the convention admitting a start rule $S' \to \varepsilon$ for $\varepsilon$-containing context-sensitive languages; note that whether $\varepsilon \in L(G)$ is a single fixed boolean constant depending only on $G$). In particular, no one-nonterminal erasing scattered context grammar generates a non-context-sensitive language. $\blacksquare$

---

## 4. Remarks

- **Tightness with respect to number of nonterminals:** Csuhaj-Varjú and Vaszil (*Inf. Process. Lett.* 110:902–907, 2010) proved that *two*-nonterminal erasing scattered context grammars generate all recursively enumerable languages ($\mathcal{L}(\mathrm{SC}_2^\varepsilon) = \mathcal{L}(\mathrm{RE})$). Together with Meduna (2000) ($\mathcal{L}(\mathrm{SC}_1^\varepsilon) \not\supseteq \mathcal{L}(\mathrm{CS})$) and our theorem ($\mathcal{L}(\mathrm{SC}_1^\varepsilon) \subseteq \mathcal{L}(\mathrm{CS})$, up to $\varepsilon$), this establishes the sharp strict inclusion
  $$\mathcal{L}(\mathrm{SC}_1^\varepsilon) \subsetneq \mathcal{L}(\mathrm{CS}) \subsetneq \mathcal{L}(\mathrm{RE}) = \mathcal{L}(\mathrm{SC}_2^\varepsilon).$$
- **No external unproved claims:** Every lemma is self-contained; the only classical citation is Kuroda (1964) ($\mathrm{NSPACE}(n) = \mathcal{L}(\mathrm{CS})$ for $\varepsilon$-free languages).
