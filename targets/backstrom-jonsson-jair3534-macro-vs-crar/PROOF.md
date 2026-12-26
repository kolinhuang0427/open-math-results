# Proof: Unconditional Separation of Polynomial Macro Plans and CRARs

> **Disclaimer:** This proof has not been externally peer-reviewed and has not been formalized in Lean 4. It is a self-contained combinatorial and complexity-theoretic proof submitted for internal audit.

## Statement (§7.5, pp. 172–173)

Following Bäckström and Jonsson (*JAIR* **44**, 2012, pp. 141–177), recall:
- A **propositional $\mathrm{Strips}$ instance** $p = \langle V, A, I, G \rangle$ has finite variable set $V$, actions $a : X \Rightarrow Y$ with consistent literal sets $X, Y$ over $V$ (precondition $X$, postcondition $Y$), initial state $I \subseteq V$, and goal literal set $G$ (§2.2, pp. 145–146). An instance is *deterministic* if every state reachable from $I$ has at most one applicable action (p. 145).
- A **$f$-compact random-access representation ($f$-$\mathrm{Crar}$)** of an action sequence $\omega \in A^*$ for a frame $\mathfrak{f} = \langle V, A \rangle$ (Definition 18, p. 154) is a DTM $\rho$ with size $\|\rho\| \le f(\|\mathfrak{f}\|)$ running in $f(\|\mathfrak{f}\|)$ space (including input and output tapes) that, given any $1$-indexed position $i \in \{1, \dots, |\omega|\}$ in binary, outputs the $i$-th action of $\omega$ in $f(\|\mathfrak{f}\|)$ time. (By the paper's convention on p. 155, this applies interchangeably to instances $p$ with $\|\mathfrak{f}\| \le \|p\|$.)
- A **macro plan** $\mu$ for a single action sequence $\omega \in A^*$ (p. 163) is an acyclic context-free grammar (compressed grammar / straight-line program) with terminal alphabet $A$, nonterminal set $N$, start symbol $S \in N$, and production rules $R$ generating the singleton language $L(\mu) = \{\omega\}$. Let $\|\mu\|$ be its size under any standard encoding (we only use $\|\mu\| \ge \sum_{A \to \beta \in R} |\beta|$, where each right-hand-side symbol occurrence contributes at least $1$).

**Open Question (§7.5, pp. 172–173).** *Can a plan have a polynomial $\mathrm{Crar}$ but no polynomial macro plan? Equivalently, is the inclusion $\text{polynomial macro plans} \subseteq \mathrm{Crar}$ strict?*

**Theorem.** *Unconditionally (with no complexity-theoretic assumptions), there exists an explicit family $\{p_n\}_{n \ge 1}$ of deterministic, pure positive-precondition propositional $\mathrm{Strips}$ instances with $|V_n| = 5n + 4$, $|A_n| = 4n + 2$, description size $\|p_n\| = \Theta(n^2 \log n)$ (or $\Theta(n^2)$ in symbol count), and a unique plan $\omega_n$ such that:*
1. *$\omega_n$ admits a (uniform) polynomial $\mathrm{Crar}$ $\rho_n$ with $\|\rho_n\| = O(\log n)$, space $O(n)$, and per-query time $O(n^3)$ on a multi-tape DTM (or $O(n^4)$ on a single-tape DTM) — hence an $f$-$\mathrm{Crar}$ for a single fixed polynomial $f(m) = c\,m^2$ for all $n \ge 1$;*
2. *every macro plan $\mu$ generating $\omega_n$ satisfies $\|\mu\| \ge 2^n - 1 = 2^{\Omega(\sqrt{\|p_n\|/\log\|p_n\|})}$, which is super-polynomial (indeed exponential in $n$) in $\|p_n\|$.*

*Consequently, $\text{polynomial macro plans} \subsetneq \mathrm{Crar}$ unconditionally.*

*(Context note: Bäckström, Jonsson, and Jonsson [*JAIR* **51**, 2014, `doi:10.1613/jair.4391`] subsequently proved $\mathrm{AUTRUE} \sqsubseteq_p \mathrm{Crar}$ [Thm. 1] and $\mathrm{MACR} \sqsubset_p \mathrm{AUTRUE}$ unless $\mathrm{P} = \Pi_2^p$ [Thm. 3], yielding a conditional separation for polynomial-time translatability. The theorem above separates $\text{polynomial macro plans}$ from $\mathrm{Crar}$ unconditionally and directly in terms of representation size on an explicit $\mathrm{Strips}$ family.)*

---

## Step 1: The $\mathrm{Strips}$ Family $p_n$

For each integer $n \ge 1$, define $p_n = \langle V_n, A_n, I_n, G_n \rangle$ with dual-rail binary counters $x \in \{0, \dots, 2^n - 1\}$ and $y \in \{0, \dots, 2^n - 1\}$ (least-significant bit index $0$, most-significant bit index $n - 1$).

**Variables $V_n$** ($5n + 4$ variables):
$$V_n := \{x_j^0, x_j^1, y_j^0, y_j^1 : 0 \le j \le n - 1\} \cup \{\mathsf{cp}_0, \dots, \mathsf{cp}_n\} \cup \{\mathsf{copy}, \mathsf{dec}, \mathsf{goal}\}.$$
For $b \in \{0, \dots, 2^n - 1\}$, write $b_j \in \{0, 1\}$ for the $j$-th bit of $b$, so $b = \sum_{j=0}^{n-1} b_j 2^j$. A state $s$ is *well-formed* if $x_j^0 + x_j^1 = 1$ and $y_j^0 + y_j^1 = 1$ for every $0 \le j < n$ (encoding unique integers $x(s), y(s) \in \{0, \dots, 2^n - 1\}$), and:
- either *copy mode*: $\mathsf{copy} = 1$, $\mathsf{dec} = 0$, $\mathsf{goal} = 0$, and exactly one $\mathsf{cp}_j = 1$ ($0 \le j \le n$);
- or *dec mode*: $\mathsf{copy} = 0$, $\mathsf{dec} = 1$, $\mathsf{goal} = 0$, and all $\mathsf{cp}_j = 0$;
- or *done mode*: $\mathsf{copy} = 0$, $\mathsf{dec} = 0$, $\mathsf{goal} = 1$, and all $\mathsf{cp}_j = 0$.

**Initial state $I_n$:** well-formed copy mode with $x(I_n) = 1$ ($x_0^1 = 1$ and $x_j^0 = 1$ for $1 \le j < n$), $y(I_n) = 0$ ($y_j^0 = 1$ for all $j$), and $\mathsf{cp}_0 = 1$.

**Goal $G_n$:** $\{\mathsf{goal}\}$.

**Actions $A_n$** ($4n + 2$ actions, all with **purely positive preconditions**):
1. *Copy actions* ($0 \le j \le n - 1$):
   $$\mathsf{copy1}_j : \{\mathsf{copy}, \mathsf{cp}_j, x_j^1, y_j^0\} \Rightarrow \{\mathsf{cp}_{j+1}, y_j^1, \neg\mathsf{cp}_j, \neg y_j^0\},$$
   $$\mathsf{copy0}_j : \{\mathsf{copy}, \mathsf{cp}_j, x_j^0, y_j^0\} \Rightarrow \{\mathsf{cp}_{j+1}, \neg\mathsf{cp}_j\}.$$
2. *Start decrement action*:
   $$\mathsf{start\_dec} : \{\mathsf{copy}, \mathsf{cp}_n\} \Rightarrow \{\mathsf{dec}, \neg\mathsf{copy}, \neg\mathsf{cp}_n\}.$$
3. *Decrement actions* ($0 \le j \le n - 1$):
   $$\mathsf{dec}_j : \{\mathsf{dec}, y_j^1, y_{j-1}^0, \dots, y_0^0\} \Rightarrow \{y_j^0, y_{j-1}^1, \dots, y_0^1, \neg y_j^1, \neg y_{j-1}^0, \dots, \neg y_0^0\}.$$
4. *Increment counter-$x$ actions* ($0 \le j \le n - 1$):
   $$\mathsf{inc}_j : \{\mathsf{dec}, y_0^0, \dots, y_{n-1}^0, x_j^0, x_{j-1}^1, \dots, x_0^1\} \Rightarrow \{\mathsf{copy}, \mathsf{cp}_0, x_j^1, x_{j-1}^0, \dots, x_0^0, \neg\mathsf{dec}, \neg x_j^0, \neg x_{j-1}^1, \dots, \neg x_0^1\}.$$
5. *Termination action*:
   $$\mathsf{finish} : \{\mathsf{dec}, y_0^0, \dots, y_{n-1}^0, x_0^1, \dots, x_{n-1}^1\} \Rightarrow \{\mathsf{goal}, \neg\mathsf{dec}\}.$$

**Instance size:** $|V_n| = 5n + 4$, $|A_n| = 4n + 2$, and the total number of literal occurrences across all action preconditions/postconditions is
$$8n + 6n + 5 + \sum_{j=0}^{n-1} (3j + 4) + \sum_{j=0}^{n-1} (n + 3j + 7) + (2n + 3) = 4n^2 + 24n + 8 = \Theta(n^2)$$
(or $\Theta(n^2 \log n)$ bits with binary-encoded atom names). Note we also have $\|\mathfrak{f}_n\| = \Theta(n^2 \log n)$ for the underlying frame $\mathfrak{f}_n = \langle V_n, A_n \rangle$.

---

## Step 2: Determinism and Exact Structure of the Unique Plan $\omega_n$

For any positive integer $m \ge 1$, let $\nu_2(m) \in \mathbb{N}_0$ denote the $2$-adic valuation of $m$ (the index of the least significant $1$-bit in the binary representation of $m$).

**Lemma 1.** *For every $n \ge 1$, $p_n$ is deterministic, every reachable state is well-formed, the goal state has zero applicable actions, and $p_n$ has a unique plan $\omega_n = \beta_1 \beta_2 \cdots \beta_{2^n - 1}$, where for each $k \in \{1, \dots, 2^n - 1\}$ the block $\beta_k$ has length $L_k := k + n + 2$ and equals:*
$$\beta_k := \mathsf{copy}(k_0)_0 \cdots \mathsf{copy}(k_{n-1})_{n-1} \;\cdot\; \mathsf{start\_dec} \;\cdot\; \underbrace{\mathsf{dec}_{\nu_2(k)} \mathsf{dec}_{\nu_2(k-1)} \cdots \mathsf{dec}_{\nu_2(1)}}_{B_k,\; |B_k| = k} \;\cdot\; \mathsf{exit}_k,$$
*where $\mathsf{exit}_k := \mathsf{inc}_{\nu_2(k+1)}$ for $k < 2^n - 1$ and $\mathsf{exit}_{2^n - 1} := \mathsf{finish}$.*

**Proof.** We track the unique reachable execution starting at $I_n$ (which is in copy mode with $x = 1$, $y = 0$, $\mathsf{cp}_0 = 1$). Suppose we enter copy mode with $x = k \in \{1, \dots, 2^n - 1\}$, $y = 0$, and $\mathsf{cp}_0 = 1$:
- *Copy phase:* While $\mathsf{copy} = 1$, only actions in groups 1 and 2 can apply. For $j = 0, \dots, n - 1$, inductively $y_0, \dots, y_{j-1}$ equal $k_0, \dots, k_{j-1}$, $y_j = \dots = y_{n-1} = 0$, and $\mathsf{cp}_j = 1$ (all other $\mathsf{cp}_{j'} = 0$). Thus only $\mathsf{copy1}_j$ (if $k_j = 1$) or $\mathsf{copy0}_j$ (if $k_j = 0$) is applicable; it leaves $x$ unchanged, sets $y_j := k_j$ (maintaining well-formedness), and moves the token to $\mathsf{cp}_{j+1}$. After $j = n - 1$, we have $y = k$ and $\mathsf{cp}_n = 1$, where only $\mathsf{start\_dec}$ is applicable; it transitions to well-formed dec mode with $x = k$, $y = k$, and all $\mathsf{cp}_{j'} = 0$.
- *Decrement phase:* While $\mathsf{dec} = 1$, only actions in groups 3, 4, and 5 can apply.
  - Whenever $y > 0$, at least one $y_j^1$ is $1$, so $y_0^0, \dots, y_{n-1}^0$ do not all hold and no action in group 4 or 5 applies. Moreover, there is a unique least index $j = \nu_2(y) \in \{0, \dots, n - 1\}$ with $y_j^1 = 1$ (and $y_{j-1}^0 = \dots = y_0^0 = 1$). Hence $\mathsf{dec}_j$ is the **unique** applicable action. Since $y_j = 1$ and $y_{j-1} = \dots = y_0 = 0$, flipping bit $j$ to $0$ and bits $0, \dots, j - 1$ to $1$ decreases $y$ by $2^j - (2^j - 1) = 1$, preserving well-formedness and leaving $x = k$ untouched. Iterating from $y = k$ down to $y = 0$ applies exactly the $k$ actions $B_k = \mathsf{dec}_{\nu_2(k)} \mathsf{dec}_{\nu_2(k-1)} \cdots \mathsf{dec}_{\nu_2(1)}$ and ends in dec mode with $x = k$, $y = 0$.
  - When $y = 0$, all $y_j^0$ hold and no $y_j^1$ holds, so no $\mathsf{dec}_j$ applies.
    - If $k < 2^n - 1$, not all $x_j^1$ hold, so $\mathsf{finish}$ does not apply, and there is a unique least index $j = \nu_2(k + 1) \in \{0, \dots, n - 1\}$ with $x_j^0 = 1$ (and $x_{j-1}^1 = \dots = x_0^1 = 1$). Thus $\mathsf{inc}_j$ is the **unique** applicable action; it flips bit $j$ to $1$ and bits $0, \dots, j - 1$ to $0$ (increasing $x$ by $2^j - (2^j - 1) = 1$ to $k + 1$), leaves $y = 0$, and enters copy mode with $\mathsf{cp}_0 = 1$.
    - If $k = 2^n - 1$, all $x_j^1$ hold, so no $\mathsf{inc}_j$ applies, and $\mathsf{finish}$ is the **unique** applicable action; it enters done mode ($\mathsf{goal} = 1$, $\mathsf{copy} = \mathsf{dec} = 0$, all $\mathsf{cp}_j = 0$).
- *Done mode:* Since every action requires either $\mathsf{copy} = 1$ or $\mathsf{dec} = 1$, no action is applicable once $\mathsf{goal} = 1$.

By induction on $k = 1, \dots, 2^n - 1$, $\omega_n = \beta_1 \beta_2 \cdots \beta_{2^n - 1}$ is the unique maximal execution from $I_n$, hits $\mathsf{goal}$ only at its final state, and is therefore the unique plan for $p_n$. $\square$

---

## Step 3: Polynomial $\mathrm{Crar}$ for $\omega_n$

**Lemma 2.** *There is a fixed polynomial $f(m) = c\,m^2$ (for a universal constant $c > 0$) such that for every $n \ge 1$, $\omega_n$ admits an $f$-$\mathrm{Crar}$ $\rho_n$ (in fact of size $O(\log n)$, space $O(n)$, and query time $O(n^3)$).*

**Proof.** For $1 \le k \le 2^n$, the total length of blocks $\beta_1, \dots, \beta_{k-1}$ is the exact integer
$$S_n(k) := \sum_{r=1}^{k-1} (r + n + 2) = \frac{(k - 1)(k + 2n + 4)}{2}.$$
(Notice $k - 1$ and $k + 2n + 4$ differ by the odd integer $2n + 5$, so their product is always even.) Clearly $S_n(1) = 0$, $S_n(k + 1) - S_n(k) = k + n + 2 > 0$, and the total plan length is
$$|\omega_n| = S_n(2^n) = \frac{(2^n - 1)(2^n + 2n + 4)}{2} < 2^{2n + 2},$$
so every valid $1$-indexed query $i \in \{1, \dots, |\omega_n|\}$ has binary length at most $2n + 2$.

Define the DTM $\rho_n$ as a fixed constant-size algorithm with the binary representation of $n$ stored in its description ($\|\rho_n\| = O(\log n)$). Given $i \in \{1, \dots, |\omega_n|\}$ in binary:
1. Binary-search $k \in \{1, \dots, 2^n - 1\}$ for the unique integer satisfying $S_n(k) < i \le S_n(k + 1)$ (maintain $\mathrm{lo} = 1, \mathrm{hi} = 2^n - 1$; each of the $\le n$ iterations computes the upper midpoint $\mathrm{mid} = \lfloor (\mathrm{lo} + \mathrm{hi} + 1)/2 \rfloor$, evaluates $S_n(\mathrm{mid})$ using one multiplication of $(n + 3)$-bit integers, one shift right by $1$ bit, and one comparison, and updates $\mathrm{lo} \leftarrow \mathrm{mid}$ if $S_n(\mathrm{mid}) < i$ or $\mathrm{hi} \leftarrow \mathrm{mid} - 1$ otherwise — $O(n^2)$ time and $O(n)$ space per iteration, so $O(n^3)$ total time and $O(n)$ space).
2. Compute the offset $t := i - S_n(k) \in \{1, \dots, k + n + 2\}$ ($O(n)$ time and space).
3. Output the $t$-th action of $\beta_k$ (each action label has length $O(\log n)$ bits):
   - If $1 \le t \le n$: set $j := t - 1$, read bit $k_j$ of $k$, and output $\mathsf{copy1}_j$ if $k_j = 1$ or $\mathsf{copy0}_j$ if $k_j = 0$.
   - If $t = n + 1$: output $\mathsf{start\_dec}$.
   - If $n + 2 \le t \le n + 1 + k$: compute $y := k - (t - n - 2) \in \{1, \dots, k\}$, scan from the least-significant bit of $y$ to find $j := \nu_2(y)$, and output $\mathsf{dec}_j$.
   - If $t = k + n + 2$: if $k < 2^n - 1$, scan from the least-significant bit of $k$ to find the first $0$-bit $j := \nu_2(k + 1)$ and output $\mathsf{inc}_j$; otherwise ($k = 2^n - 1$) output $\mathsf{finish}$.

Correctness follows directly from Lemma 1. Total machine description size is $O(\log n)$, total workspace (including input, work, and output tapes) is $O(n)$, and total running time per query is $O(n^3)$ on a multi-tape DTM (and simulating an $O(n^3)$-time, $O(n)$-space multi-tape DTM on a single-tape DTM takes $O(T \cdot S) = O(n^4)$ time). Since $\|\mathfrak{f}_n\| = \Omega(n^2)$ (and $\|p_n\| = \Omega(n^2)$), both $O(n^3)$ and $O(n^4)$ are bounded by $f(\|\mathfrak{f}_n\|)$ for a single fixed quadratic polynomial $f(m) = c\,m^2$ (for a sufficiently large universal constant $c > 0$). Thus $\rho_n$ is an $f$-$\mathrm{Crar}$ for $\omega_n$. $\square$

---

## Step 4: Exponential Lower Bound for Every Macro Plan

Let $\Sigma_{\mathrm{dec}} := \{\mathsf{dec}_0, \dots, \mathsf{dec}_{n-1}\} \subset A_n$, and note that $\mathsf{start\_dec} \notin \Sigma_{\mathrm{dec}}$ and $\mathsf{exit}_k \notin \Sigma_{\mathrm{dec}}$ for every $k \in \{1, \dots, 2^n - 1\}$.

**Lemma 3.** *Every macro plan (acyclic CFG) $\mu$ generating $L(\mu) = \{\omega_n\}$ satisfies $\|\mu\| \ge 2^n - 1$.*

**Proof.** Let $\mu = (N, A_n, R, S)$ be any acyclic CFG with $L(\mu) = \{\omega_n\}$. Apply standard two-step useless-symbol elimination (neither step can increase $\|\mu\|$ or change $L(\mu)$):
1. First discard all **non-generating** (unproductive) nonterminals $U \in N$ with $L(U) = \emptyset$, together with all production rules mentioning them ($S$ survives since $L(\mu) = \{\omega_n\} \ne \emptyset$).
2. Then discard all nonterminals unreachable from $S$ in the resulting grammar, together with their rules.

Every remaining (*useful*) nonterminal $U \in N$ is both generating ($L(U) \ne \emptyset$) and reachable from $S$ via a sentential form $\alpha U \beta$ whose every symbol is generating ($\alpha \Rightarrow^* \alpha' \in A_n^*$, $\beta \Rightarrow^* \beta' \in A_n^*$). Hence every useful $U \in N$ derives a **unique** string $\mathrm{val}(U) \in A_n^*$: indeed, if some useful $U$ derived two distinct strings $u_1 \ne u_2$, then substituting both into $\alpha' U \beta'$ would yield two distinct strings $\alpha' u_1 \beta' \ne \alpha' u_2 \beta'$ in $L(\mu)$, contradicting $L(\mu) = \{\omega_n\}$. (In particular, we may assume each $U \in N$ has a single production rule $U \to \gamma_U$ with $\gamma_U \in (N \cup A_n)^*$, and write $\mathrm{val}(a) := a$ for terminals $a \in A_n$.)

For any string $w \in A_n^*$, define:
- $\mathrm{lead}(w) \in \mathbb{N}_0$: the length of the longest prefix of $w$ in $\Sigma_{\mathrm{dec}}^*$;
- $\mathrm{trail}(w) \in \mathbb{N}_0$: the length of the longest suffix of $w$ in $\Sigma_{\mathrm{dec}}^*$.

Fix a derivation tree $T$ of $\omega_n$ from $S$ (viewing every production $U \to X_1 \cdots X_r$ as an internal node labeled $U$ with ordered children labeled $X_1, \dots, X_r$; leaves carry the symbols of $\omega_n$ in order, left to right; if any $X_t$ has $\mathrm{val}(X_t) = \varepsilon$, its subtree contains zero leaves).

For each $k \in \{1, \dots, 2^n - 1\}$, consider block $\beta_k$ in $\omega_n$ (Lemma 1): let $\ell_k$ be the leaf of $T$ corresponding to its $\mathsf{start\_dec}$ action, and let $r_k$ be the leaf of $T$ corresponding to its $\mathsf{exit}_k$ action. Thus $\ell_k < r_k$ in left-to-right order, the leaves strictly between $\ell_k$ and $r_k$ spell exactly $B_k \in \Sigma_{\mathrm{dec}}^*$, and there are exactly $|B_k| = k$ of them.

Let $v_k$ be the **lowest common ancestor** of $\ell_k$ and $r_k$ in $T$, labeled by some nonterminal $U_k \in N$ with unique production $U_k \to X_1 \cdots X_r$. Because $\ell_k \ne r_k$ and $v_k$ is their lowest common ancestor, there exist distinct child indices $1 \le i_k < j_k \le r$ such that $\ell_k$ lies in the subtree of $X_{i_k}$ and $r_k$ lies in the subtree of $X_{j_k}$. Now partition the $k$ leaves of $B_k$ according to which child of $v_k$ contains them:
1. **In child $X_{i_k}$:** every leaf strictly to the right of $\ell_k$ inside $X_{i_k}$ lies strictly between $\ell_k$ and $r_k$ (hence is in $\Sigma_{\mathrm{dec}}$), while leaf $\ell_k$ itself is $\mathsf{start\_dec} \notin \Sigma_{\mathrm{dec}}$. Thus the number of leaves of $B_k$ in $X_{i_k}$ equals exactly $\mathrm{trail}(\mathrm{val}(X_{i_k}))$.
2. **In children $X_t$ for $i_k < t < j_k$:** every leaf of $X_t$ lies strictly between $\ell_k$ and $r_k$, so $\mathrm{val}(X_t) \in \Sigma_{\mathrm{dec}}^*$, and $X_t$ contributes exactly $|\mathrm{val}(X_t)|$ leaves of $B_k$.
3. **In child $X_{j_k}$:** every leaf strictly to the left of $r_k$ inside $X_{j_k}$ lies strictly between $\ell_k$ and $r_k$ (hence is in $\Sigma_{\mathrm{dec}}$), while leaf $r_k$ itself is $\mathsf{exit}_k \notin \Sigma_{\mathrm{dec}}$. Thus the number of leaves of $B_k$ in $X_{j_k}$ equals exactly $\mathrm{lead}(\mathrm{val}(X_{j_k}))$.

Consequently,
$$k = \mathrm{trail}(\mathrm{val}(X_{i_k})) + \sum_{t = i_k + 1}^{j_k - 1} |\mathrm{val}(X_t)| + \mathrm{lead}(\mathrm{val}(X_{j_k})). \tag{$*$}$$
Furthermore, $j_k$ is **uniquely determined** by the pair $(U_k, i_k)$: since $\mathrm{val}(X_t) \in \Sigma_{\mathrm{dec}}^*$ for every $i_k < t < j_k$ whereas $\mathrm{val}(X_{j_k})$ contains $\mathsf{exit}_k \notin \Sigma_{\mathrm{dec}}$, $j_k$ is precisely the **smallest** index $j > i_k$ such that $\mathrm{val}(X_j) \notin \Sigma_{\mathrm{dec}}^*$.

Hence the right-hand side of $(*)$ is a single deterministic function of the pair $(U_k, i_k)$ alone! Since $k$ ranges over the $2^n - 1$ distinct integers $\{1, \dots, 2^n - 1\}$, the pairs $(U_k, i_k)$ must all be pairwise distinct. Because $U_k \in N$ and $1 \le i_k \le |\gamma_{U_k}| - 1 < |\gamma_{U_k}|$, it follows that
$$2^n - 1 \le \sum_{U \in N : |\gamma_U| \ge 1} (|\gamma_U| - 1) \le \sum_{U \in N} |\gamma_U| \le \|\mu\|. \qquad \square$$

*(Remark: Even if one keeps redundant production rules in $R$ rather than pruning to one rule per useful (generating and reachable) nonterminal, the exact same bound holds over pairs $(r, i_k)$ with $r \in R$, since uniqueness of $\mathrm{val}(X)$ for every useful symbol $X$ still forces $j_k$ and the value of $(*)$ to depend solely on $(r, i_k)$.)*

---

## Proof of the Theorem

Combine Lemmas 1–3: for every $n \ge 1$, the deterministic $\mathrm{Strips}$ instance $p_n$ has size $\|p_n\| = \Theta(n^2 \log n)$ (with $\|\mathfrak{f}_n\| \le \|p_n\|$), unique plan $\omega_n$, an $f$-$\mathrm{Crar}$ for a single fixed quadratic polynomial $f(m) = c\,m^2$ (Lemma 2), and no macro plan of size strictly less than $2^n - 1$ (Lemma 3). Since $2^n - 1$ grows faster than every polynomial in $\|p_n\| = \Theta(n^2 \log n)$, no polynomial $q$ satisfies $\|\mu_n\| \le q(\|p_n\|)$ for all $n$. Hence $\text{polynomial macro plans} \subsetneq \mathrm{Crar}$ unconditionally. $\square$

---

## Scope and Non-Claims

- This proof resolves Open Question 1 of §7.5 (pp. 172–173) of Bäckström and Jonsson (*JAIR* **44**, 2012), proving unconditionally that $\text{polynomial macro plans} \subsetneq \mathrm{Crar}$ over propositional $\mathrm{Strips}$ (even with deterministic instances, purely positive preconditions, unique plans, and uniform $O(\log n)$-size $\mathrm{Crar}$s).
- It does **not** resolve the other open questions in §7.5: whether every solvable $\mathrm{Strips}$ instance has a polynomial $\mathrm{Csar}$ (i.e., whether $\mathrm{Csar} \subset \mathrm{Strips}$), whether reversible systems have polynomial $\mathrm{Crar}$s, or whether Theorem 15's hypothesis $\mathrm{P} \ne \mathrm{NP}$ can be strengthened to $\mathrm{P} \ne \mathrm{PSPACE}$.
- Consistent with p. 163 of the paper, a *macro plan* denotes an acyclic context-free grammar (compressed grammar / straight-line program). The lower bound does **not** apply to stronger compression formalisms such as LZ77 (where each suffix $B_k$ of the Ruler sequence can be copied in $O(1)$ phrases from a later/larger block) or parameterized automaton plans (`AUTRUE`, Bäckström–Jonsson–Jonsson *JAIR* **51**, 2014).
- Nothing in this proof has been externally peer-reviewed or formalized in Lean 4.
