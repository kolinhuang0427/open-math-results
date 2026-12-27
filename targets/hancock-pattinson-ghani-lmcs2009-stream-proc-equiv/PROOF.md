# Exact Complexity of Extensional Equality for Nested-Fixed-Point Stream Processors

## Summary of Results

We determine the exact descriptive-set-theoretic and computability-theoretic complexity of extensional equality $p \sim q \iff \mathrm{eat}_\infty(p) = \mathrm{eat}_\infty(q)$ on the nested-fixed-point stream-processor type $P_{AB} = \nu X.\, \mu Y.\, (B \times X) + Y^A$ of Hancock, Pattinson, and Ghani (*Logical Methods in Computer Science*, Vol. **5** (3:9), 2009, pp. 1–17; `doi:10.2168/LMCS-5(3:9)2009`, §5 p. 15). Contrary to the paper's remark that $\sim$ *"may be hyperarithmetic or worse (when the data items consumed and produced are natural numbers)"*, **extensional equality itself sits at the very bottom of the arithmetical and Borel hierarchies** — it is $\mathbf{\Pi}^0_1$ (closed), Borel smooth, and $\Pi^0_1$-complete for computable codes — while $\Pi^1_1$-completeness occurs strictly in **membership** (checking well-foundedness of $\omega$-branching $T_\mathbb{N}$-subtrees):

1. **Theorem A1 (Descriptive complexity on valid $P_{\mathbb{N}\mathbb{N}}$ and $P_{2,2}$):** In the standard Baire-space coding $P_{\mathbb{N}\mathbb{N}}^{\mathrm{code}} \subseteq \mathbb{N}^\mathbb{N}$ (and likewise $P_{2,2}^{\mathrm{code}} \subseteq \mathbb{N}^\mathbb{N}$), extensional equality $\sim$ is **$\mathbf{\Pi}^0_1$ (closed, not clopen — Borel rank $1$)** and **Borel smooth** ($\sim \le_B \mathrm{id}_{\mathbb{N}^\mathbb{N}}$, via a continuous reduction to equality on $\mathbb{N}^\mathbb{N}$).
2. **Theorem A2 (Computability complexity on valid computable codes):** Restricted to valid computable stream processors (whether total computable tree codes or partial computable codes promised to be valid), $\sim$ is **$\Pi^0_1$-complete** (co-r.e.-complete) on both Baire space $P_{\mathbb{N}\mathbb{N}}$ and Cantor space $P_{2,2}$.
3. **Theorem B1 (Baire-space membership and joint raw-code relation):** Deciding whether an arbitrary raw tree code $c \in \mathbb{N}^\mathbb{N}$ (or computable index $e$) belongs to $P_{\mathbb{N}\mathbb{N}}^{\mathrm{code}}$ is **$\Pi^1_1$-complete** (both lightface and boldface $\mathbf{\Pi}^1_1$-complete). Hence the joint relation $E_{\mathrm{raw}} = \{(c_1, c_2) : c_1, c_2 \in P_{\mathbb{N}\mathbb{N}}^{\mathrm{code}} \land c_1 \sim c_2\}$ is also **$\Pi^1_1$-complete**, purely due to the membership requirement.
4. **Theorem B2 (Cantor-space membership and joint raw-code relation):** By König's lemma, membership $c \in P_{2,2}^{\mathrm{code}}$ (and the joint relation $E_{\mathrm{raw}, 2}$ on raw binary codes) is **$\Pi^0_2$-complete** (both lightface and boldface $\mathbf{\Pi}^0_2$-complete).

---

## 1. Coding and Bounded Evaluator

Fix a discrete alphabet $A \in \{\mathbb{N}, \{0, 1\}\}$ and a discrete output alphabet $B = A$, together with a fixed computable bijection $\mathbb{N} \times A^{<\mathbb{N}} \cong \mathbb{N}$. A **raw stream-processor code** is a function
$$c : \mathbb{N} \times A^{<\mathbb{N}} \longrightarrow \{0\} \cup (\{1\} \times B),$$
viewed as an element of the Polish space $\mathbb{N}^\mathbb{N}$ (with the product topology) via the fixed bijection (identifying `0` with `0` and `(1, b)` with `b + 1`). Intuitively, $c(k, r)$ specifies the node reached inside the $k$-th $T_A$-chunk (the chunk producing the $k$-th output symbol) after having consumed total input prefix $r \in A^{<\mathbb{N}}$ from the input stream $\alpha \in A^\mathbb{N}$:
- $c(k, r) = 0$ denotes $\mathrm{Get}$ (read the next symbol $a$ from $\alpha$, appending $a$ to $r$, staying in chunk $k$);
- $c(k, r) = (1, b)$ denotes $\mathrm{Ret}\, b$ (emit output $b$ at position $k$, keeping $r$ unchanged, and advance to chunk $k + 1$).

*(Every $p \in P_{AB}$ admits a canonical code $c_p$: along any input stream $\alpha$, the unique entry prefix $r_k \preceq r$ upon entering chunk $k$ determines the preceding outputs $b_0, \dots, b_{k-1}$ and the current coinductive state $p_k \in P_{AB}$, and the remaining suffix $r[|r_k|:]$ determines the constructor of $p_k$'s $T_A$-tree reached inside chunk $k$; set $c_p(k, r) = 0$ on unreachable $(k, r)$.)*

**Bounded evaluator.** For any raw code $c$, finite input prefix $s = (s_0, \dots, s_{n-1}) \in A^n$, and output index $k \in \mathbb{N}$, define $\mathrm{eat\_pref}(c, s, k) \in B \cup \{\bot\}$ as follows:
1. Initialize $\mathrm{pos} \leftarrow 0$, $\mathrm{chunk} \leftarrow 0$.
2. Repeat: query $\mathrm{tag} = c(\mathrm{chunk}, s[:\mathrm{pos}])$.
   - If $\mathrm{tag} = (1, b)$: if $\mathrm{chunk} = k$, return $b$; else set $\mathrm{chunk} \leftarrow \mathrm{chunk} + 1$.
   - If $\mathrm{tag} = 0$: if $\mathrm{pos} = n$, return $\bot$; else set $\mathrm{pos} \leftarrow \mathrm{pos} + 1$.

At each iteration, either $\mathrm{chunk}$ strictly increases (at most $k$ times) or $\mathrm{pos}$ strictly increases (at most $n$ times). Therefore:
- **Termination & continuity:** $\mathrm{eat\_pref}(c, s, k)$ terminates after at most $n + k + 1$ queries to $c$, so it is total computable relative to $c$. For each fixed $(s, k, b)$, the set $\{c : \mathrm{eat\_pref}(c, s, k) = b\}$ is **clopen** in $\mathbb{N}^\mathbb{N}$.
- **Monotonicity in $s$:** If $s \preceq s'$ (prefix) and $\mathrm{eat\_pref}(c, s, k) = b \in B$, then $\mathrm{eat\_pref}(c, s', k) = b$.

Define the set of **valid stream-processor codes**:
$$P_{AB}^{\mathrm{code}} := \bigl\{c : \forall \alpha \in A^\mathbb{N}\; \forall k \in \mathbb{N}\; \exists n \in \mathbb{N}:\; \mathrm{eat\_pref}(c, \alpha|_n, k) \neq \bot\bigr\}.$$
Every $c \in P_{AB}^{\mathrm{code}}$ determines a unique element of $P_{AB}$ (if some reachable $(k, r)$ had an ill-founded $T_A$-subtree, dependent choice — as in Theorem 2.1, p. 7 — would yield an infinite path $\beta \in A^\mathbb{N}$ of $\mathrm{Get}$s with $\mathrm{eat\_pref}(c, (r \cdot \beta)|_n, k) = \bot$ for all $n$), and conversely every $p \in P_{AB}$ has a code $c_p \in P_{AB}^{\mathrm{code}}$ with $(\mathrm{eat}_\infty(p)\,\alpha)_k = b \iff \exists n.\, \mathrm{eat\_pref}(c_p, \alpha|_n, k) = b$.

---

## 2. Complexity of Extensional Equality on Valid Stream Processors

### Theorem A1 (Descriptive Set Theory: $\mathbf{\Pi}^0_1$, Not Clopen, and Borel Smooth)

*On $P_{AB}^{\mathrm{code}}$ (for $A = B = \mathbb{N}$ or $A = B = \{0, 1\}$), extensional equality $\sim$ is:*
1. *$\mathbf{\Pi}^0_1$ (closed in the subspace topology of $P_{AB}^{\mathrm{code}} \times P_{AB}^{\mathrm{code}}$), and not open (hence Borel rank $1$, $\mathbf{\Pi}^0_1$-exact, not $\mathbf{\Delta}^0_1$);*
2. *Borel smooth ($\sim \le_B \mathrm{id}_{\mathbb{N}^\mathbb{N}}$), via a continuous map $\Phi : P_{AB}^{\mathrm{code}} \to \mathbb{N}^\mathbb{N}$.*

**Proof.**
1. *Exact $\Pi^0_1$ equivalence:* We claim that for all $c_1, c_2 \in P_{AB}^{\mathrm{code}}$,
   $$c_1 \sim c_2 \iff \forall s \in A^{<\mathbb{N}}\; \forall k \in \mathbb{N}\; \forall b_1, b_2 \in B:\; \bigl(\mathrm{eat\_pref}(c_1, s, k) = b_1 \land \mathrm{eat\_pref}(c_2, s, k) = b_2\bigr) \implies b_1 = b_2.$$
   - $(\Rightarrow)$ Suppose $\mathrm{eat\_pref}(c_1, s, k) = b_1$ and $\mathrm{eat\_pref}(c_2, s, k) = b_2$. Evaluating on $\alpha = s \cdot 0^\omega \in A^\mathbb{N}$ and using monotonicity gives $b_1 = (\mathrm{eat}_\infty(c_1)\,\alpha)_k = (\mathrm{eat}_\infty(c_2)\,\alpha)_k = b_2$.
   - $(\Leftarrow)$ Suppose $c_1 \not\sim c_2$, so there exist $\alpha \in A^\mathbb{N}$ and $k \in \mathbb{N}$ with $(\mathrm{eat}_\infty(c_1)\,\alpha)_k = b_1 \neq b_2 = (\mathrm{eat}_\infty(c_2)\,\alpha)_k$. Because $c_1, c_2 \in P_{AB}^{\mathrm{code}}$, there exist $n_1, n_2 \in \mathbb{N}$ such that $\mathrm{eat\_pref}(c_1, \alpha|_{n_1}, k) = b_1$ and $\mathrm{eat\_pref}(c_2, \alpha|_{n_2}, k) = b_2$. Setting $s = \alpha|_{\max(n_1, n_2)}$, monotonicity yields $\mathrm{eat\_pref}(c_1, s, k) = b_1$ and $\mathrm{eat\_pref}(c_2, s, k) = b_2$ with $b_1 \neq b_2$.

   The negation of the right-hand side is a countable union (over $s, k, b_1 \neq b_2$) of intersections of two clopen sets, hence open ($\mathbf{\Sigma}^0_1$). Therefore $\sim$ is closed ($\mathbf{\Pi}^0_1$).

   *Not open:* Fix $\mathrm{id}_0$ reading $a_0$ and emitting $0$ for all $k \ge 0$ (i.e., $c_0(0, ()) = 0$ and $c_0(k, r) = (1, 0)$ otherwise). For each $n \in \mathbb{N}$ (on $A = B = \mathbb{N}$), let $c_n$ agree with $c_0$ except $c_n(0, (n,)) = (1, 1)$. Every $c_n \in P_{\mathbb{N}\mathbb{N}}^{\mathrm{code}}$ satisfies $c_n \not\sim c_0$ (witnessed on $n \cdot 0^\omega$ at $k = 0$), while $c_n \to c_0$ pointwise in $\mathbb{N}^\mathbb{N}$ because each $(k, r)$ differs for at most one $n$. On $P_{2,2}^{\mathrm{code}}$, let $c'_n$ agree with $q_0 \equiv (1, 0)$ except $c'_n(n, r) = (1, 1)$; then $c'_n \to q_0$ pointwise with $c'_n \not\sim q_0$. Thus $\sim$ is closed and not open ($\mathbf{\Pi}^0_1$-exact).

2. *Borel smoothness:* Let $D = \{s \cdot 0^\omega : s \in A^{<\mathbb{N}}\} \subseteq A^\mathbb{N}$, which is countable and dense in $A^\mathbb{N}$. Fix a computable bijection $A^{<\mathbb{N}} \times \mathbb{N} \cong \mathbb{N}$ and define $\Phi : P_{AB}^{\mathrm{code}} \to B^{A^{<\mathbb{N}} \times \mathbb{N}} \hookrightarrow \mathbb{N}^\mathbb{N}$ by
   $$\Phi(c)(s, k) := \bigl(\mathrm{eat}_\infty(c)(s \cdot 0^\omega)\bigr)_k.$$
   For each fixed $(s, k)$ and $b \in B$, we have
   $$\Phi(c)(s, k) = b \iff \exists n \in \mathbb{N}:\; \mathrm{eat\_pref}\bigl(c, (s \cdot 0^\omega)|_n, k\bigr) = b,$$
   which is open in $P_{AB}^{\mathrm{code}}$ (and its complement is the union over $b' \neq b$, also open — hence clopen). Thus $\Phi$ is continuous in the subspace topology (and on $\mathbb{N}^\mathbb{N}$ extends to a total $\mathbf{\Sigma}^0_2$-measurable Borel map sending $\bot \mapsto 0$ and $b \mapsto b + 1$, noting that $P_{\mathbb{N}\mathbb{N}}^{\mathrm{code}}$ itself is $\Pi^1_1$ rather than standard Borel). Because $\mathrm{eat}_\infty(c_1)$ and $\mathrm{eat}_\infty(c_2)$ are continuous maps from $A^\mathbb{N}$ into the Hausdorff space $B^\mathbb{N}$, they are equal everywhere iff they agree on the dense set $D$, i.e., $c_1 \sim c_2 \iff \Phi(c_1) = \Phi(c_2)$. Hence $\sim \le_B \mathrm{id}_{\mathbb{N}^\mathbb{N}}$. $\square$

### Theorem A2 (Computability Complexity: $\Pi^0_1$-Complete)

*Fix a standard enumeration $(\varphi_e)_{e \in \mathbb{N}}$ of partial computable functions $\mathbb{N} \times A^{<\mathbb{N}} \rightharpoonup \{0\} \cup (\{1\} \times B)$, and let $\mathcal{C}_{AB} = \{e : \varphi_e \text{ is defined on all reachable nodes and encodes an element of } P_{AB}^{\mathrm{code}}\}$ (likewise for the subset $\mathcal{C}_{AB}^{\mathrm{tot}}$ of total computable indices). On both $\mathcal{C}_{AB}$ and $\mathcal{C}_{AB}^{\mathrm{tot}}$, for both $A = B = \mathbb{N}$ and $A = B = \{0, 1\}$, extensional equality $\sim$ is **$\Pi^0_1$-complete**.*

**Proof.**
- *Upper bound ($\Pi^0_1$):* By Theorem A1, for $e_1, e_2 \in \mathcal{C}_{AB}$, $e_1 \not\sim e_2$ holds iff there exist $s \in A^{<\mathbb{N}}$, $k \in \mathbb{N}$, $b_1 \neq b_2 \in B$, and a step bound $t \in \mathbb{N}$ such that simulating $\mathrm{eat\_pref}(\varphi_{e_1}, s, k)$ and $\mathrm{eat\_pref}(\varphi_{e_2}, s, k)$ for $t$ steps both halt and return $b_1$ and $b_2$ respectively. (All queries made along valid executions are reachable, hence halt in finitely many steps.) Since this predicate is $\Sigma^0_1$, $\sim$ on $\mathcal{C}_{AB}$ (and on $\mathcal{C}_{AB}^{\mathrm{tot}}$) is $\Pi^0_1$.
- *Lower bound ($\overline{\mathrm{HALT}} \le_m \sim$):* Let $q_0$ be the constant-zero code $q_0(k, r) = (1, 0)$ for all $(k, r)$ (i.e., $\mathrm{Ret}(0, q_0)$), which lies in $\mathcal{C}_{AB}^{\mathrm{tot}}$. Given a Turing machine $M_i$:
  - **Baire space ($P_{\mathbb{N}\mathbb{N}}$):** Define the total primitive-recursive code $p_i(k, r)$ by: return `0` ($\mathrm{Get}$) if $|r| = k$; if $|r| = k + 1$, simulate $M_i$ on empty input for $r_k$ steps and return $(1, 1)$ if $M_i$ halts within $\le r_k$ steps, else $(1, 0)$; otherwise return $(1, 0)$. By induction on $k$, chunk $k$ is entered with $|r| = k$, executes exactly one $\mathrm{Get}$ (reaching $|r| = k + 1$), and immediately emits $\mathrm{Ret}$. Thus every $T_\mathbb{N}$-chunk has depth $1$, so $p_i \in \mathcal{C}_{\mathbb{N}\mathbb{N}}^{\mathrm{tot}}$. Moreover, $(\mathrm{eat}_\infty(p_i)\,\alpha)_k = 1$ iff $M_i$ halts in $\le \alpha_k$ steps. Hence $p_i \sim q_0 \iff \forall k \in \mathbb{N}\; \forall \alpha_k \in \mathbb{N},\; M_i$ does not halt in $\le \alpha_k$ steps $\iff M_i$ diverges ($\neg \mathrm{HALT}(i)$).
  - **Cantor space ($P_{2,2}$):** Define the total primitive-recursive code $p'_i(k, r) = (1, 1)$ if $M_i$ halts on empty input within $\le k$ steps, and $(1, 0)$ otherwise. Every $T_2$-chunk has depth $0$, so $p'_i \in \mathcal{C}_{2,2}^{\mathrm{tot}}$, and $p'_i \sim q_0 \iff \forall k \in \mathbb{N},\; M_i$ does not halt in $\le k$ steps $\iff \neg \mathrm{HALT}(i)$.

Since the index of $p_i$ (resp. $p'_i$) is computable uniformly from $i$ and $\overline{\mathrm{HALT}}$ is $\Pi^0_1$-complete, $\sim$ is $\Pi^0_1$-complete in all four cases. $\square$

---

## 3. Where $\Pi^1_1$ Actually Lives: Membership in $P_{\mathbb{N}\mathbb{N}}$ vs. $P_{2,2}$

### Theorem B1 (Baire-Space Membership and Joint Raw-Code Relation Are $\Pi^1_1$-Complete)

*Both the membership set $P_{\mathbb{N}\mathbb{N}}^{\mathrm{code}} \subseteq \mathbb{N}^\mathbb{N}$ and the joint raw-code relation*
$$E_{\mathrm{raw}} := \{(c_1, c_2) \in \mathbb{N}^\mathbb{N} \times \mathbb{N}^\mathbb{N} : c_1, c_2 \in P_{\mathbb{N}\mathbb{N}}^{\mathrm{code}} \land c_1 \sim c_2\}$$
*are **$\mathbf{\Pi}^1_1$-complete** (boldface, in $\mathbb{N}^\mathbb{N}$) and **$\Pi^1_1$-complete** (lightface, for total computable code indices).*

**Proof.**
- *Upper bound:* By definition,
  $$c \in P_{\mathbb{N}\mathbb{N}}^{\mathrm{code}} \iff \forall \alpha \in \mathbb{N}^\mathbb{N}\; \forall k \in \mathbb{N}\; \exists n \in \mathbb{N}:\; \mathrm{eat\_pref}(c, \alpha|_n, k) \neq \bot.$$
  Because $\mathrm{eat\_pref}(c, \alpha|_n, k) \neq \bot$ is $\Delta^0_1$ (computable in $c, \alpha, k, n$), the set $P_{\mathbb{N}\mathbb{N}}^{\mathrm{code}}$ is $\Pi^1_1$ (lightface, hence also boldface $\mathbf{\Pi}^1_1$). For $E_{\mathrm{raw}}$, conjoining two $\Pi^1_1$ membership predicates with the $\Pi^0_1$ equality predicate from Theorem A1 remains $\Pi^1_1$ (lightface and boldface).
- *Lower bound (reduction from $\mathrm{WF}$):* Let $\mathrm{Tr} \subseteq 2^{\mathbb{N}^{<\mathbb{N}}}$ be the space of prefix-closed trees on $\mathbb{N}$, and let $\mathrm{WF} = \{T \in \mathrm{Tr} : \neg \exists \alpha \in \mathbb{N}^\mathbb{N}\; \forall m \in \mathbb{N},\, \alpha|_m \in T\}$, which is both boldface $\mathbf{\Pi}^1_1$-complete (Kechris, *Classical Descriptive Set Theory*, §32) and lightface $\Pi^1_1$-complete on total computable tree indices (Rogers / Moschovakis). Given $T \in \mathrm{Tr}$, define $c_T : \mathbb{N} \times \mathbb{N}^{<\mathbb{N}} \to \{0\} \cup (\{1\} \times \mathbb{N})$ by:
  $$c_T(k, r) := \begin{cases} 0 \;(\mathrm{Get}) & \text{if } k = 0 \text{ and } r \in T, \\ (1, 0) \;(\mathrm{Ret}\, 0) & \text{otherwise.} \end{cases}$$
  - If $T \in \mathrm{WF}$, then for every $\alpha \in \mathbb{N}^\mathbb{N}$ there is a least $m \in \mathbb{N}$ with $\alpha|_m \notin T$; thus chunk $0$ reads $m$ symbols and emits $0$, and every subsequent chunk $k \ge 1$ immediately emits $0$ with zero reads. Hence $c_T \in P_{\mathbb{N}\mathbb{N}}^{\mathrm{code}}$ (representing $\mathrm{const}_0$).
  - If $T \notin \mathrm{WF}$, pick an infinite branch $\alpha \in [T]$; then $\alpha|_m \in T$ for all $m \in \mathbb{N}$, so $\mathrm{eat\_pref}(c_T, \alpha|_m, 0) = \bot$ for all $m$, hence $c_T \notin P_{\mathbb{N}\mathbb{N}}^{\mathrm{code}}$.

  The map $T \mapsto c_T$ is both continuous on $\mathrm{Tr}$ and uniformly computable on total computable tree indices. Hence $P_{\mathbb{N}\mathbb{N}}^{\mathrm{code}}$ is $\mathbf{\Pi}^1_1$-complete and $\Pi^1_1$-complete; composing with the diagonal $T \mapsto (c_T, c_T)$ establishes the same completeness for $E_{\mathrm{raw}}$. $\square$

### Theorem B2 (Cantor-Space Membership and Joint Raw-Code Relation Are $\Pi^0_2$-Complete)

*On Cantor space ($A = B = \{0, 1\}$), both $P_{2,2}^{\mathrm{code}}$ and $E_{\mathrm{raw}, 2} = \{(c_1, c_2) : c_1, c_2 \in P_{2,2}^{\mathrm{code}} \land c_1 \sim c_2\}$ are **$\mathbf{\Pi}^0_2$-complete** (boldface, in either $\{0, 1, 2\}^{\mathbb{N} \times \{0, 1\}^{<\mathbb{N}}}$ or $\mathbb{N}^\mathbb{N}$, since the range condition $\forall (k, r),\, c(k, r) \in \{0, 1, 2\}$ is closed $\mathbf{\Pi}^0_1$ and $\mathbf{\Pi}^0_1 \cap \mathbf{\Pi}^0_2 = \mathbf{\Pi}^0_2$) and **$\Pi^0_2$-complete** (lightface, for total computable code indices).*

**Proof.**
- *Upper bound (König's lemma):* We claim
  $$c \in P_{2,2}^{\mathrm{code}} \iff \forall k \in \mathbb{N}\; \exists N \in \mathbb{N}\; \forall s \in \{0, 1\}^N:\; \mathrm{eat\_pref}(c, s, k) \neq \bot.$$
  The $(\Leftarrow)$ direction is immediate by setting $s = \alpha|_N$. For $(\Rightarrow)$, fix $k \in \mathbb{N}$ and suppose for contradiction that for every $N \in \mathbb{N}$ some $s_N \in \{0, 1\}^N$ satisfies $\mathrm{eat\_pref}(c, s_N, k) = \bot$. By monotonicity of $\mathrm{eat\_pref}$, the set $T_k = \{s \in \{0, 1\}^{<\mathbb{N}} : \mathrm{eat\_pref}(c, s, k) = \bot\}$ is an infinite prefix-closed binary tree. By König's lemma, $T_k$ has an infinite branch $\alpha \in \{0, 1\}^\mathbb{N}$, so $\mathrm{eat\_pref}(c, \alpha|_N, k) = \bot$ for all $N$, contradicting $c \in P_{2,2}^{\mathrm{code}}$. Since $\{0, 1\}^N$ is finite and $\mathrm{eat\_pref}$ is computable, the matrix is $\Delta^0_1$ (clopen in $c$), so $P_{2,2}^{\mathrm{code}}$ is $\Pi^0_2$ (and $\mathbf{\Pi}^0_2$). Conjoining with $\Pi^0_1$ equality shows $E_{\mathrm{raw}, 2}$ is also $\Pi^0_2$ (and $\mathbf{\Pi}^0_2$).
- *Lightface lower bound ($\mathrm{TOT} \le_m P_{2,2}^{\mathrm{code}}$):* For any index $e \in \mathbb{N}$, define the total primitive-recursive binary code $d_e(k, r)$ by: return $(1, 0)$ if $\varphi_e(k)$ halts within $\le |r|$ steps, and `0` ($\mathrm{Get}$) otherwise.
  - If $e \in \mathrm{TOT}$, each $\varphi_e(k)$ halts in some $t_k$ steps. By induction on $k$, on every $\alpha \in \{0, 1\}^\mathbb{N}$, chunk $k$ terminates once $\mathrm{pos} \ge N_k := \max(t_0, \dots, t_k)$, so $\mathrm{eat\_pref}(d_e, \alpha|_{N_k}, k) = 0$; hence $d_e \in P_{2,2}^{\mathrm{code}}$.
  - If $e \notin \mathrm{TOT}$, let $k_0$ be the least index with $\varphi_e(k_0)\uparrow$. Then on any $\alpha \in \{0, 1\}^\mathbb{N}$ and any $n \in \mathbb{N}$, once $\mathrm{eat\_pref}(d_e, \alpha|_n, k_0)$ reaches chunk $k_0$, it outputs $\mathrm{Get}$ forever and returns $\bot$; hence $d_e \notin P_{2,2}^{\mathrm{code}}$.
- *Boldface lower bound ($Q_2 \le_c P_{2,2}^{\mathrm{code}}$):* Fix a computable bijection $\langle \cdot, \cdot \rangle : \mathbb{N}^2 \to \mathbb{N}$ and let $Q_2 = \{x \in \{0, 1\}^\mathbb{N} : \forall k \in \mathbb{N}\; \exists m \in \mathbb{N},\, x_{\langle k, m \rangle} = 1\}$, which is $\mathbf{\Pi}^0_2$-complete in $\{0, 1\}^\mathbb{N}$. Define $d_x(k, r) = (1, 0)$ if $\exists m \le |r|$ with $x_{\langle k, m \rangle} = 1$, and `0` ($\mathrm{Get}$) otherwise. By the exact same argument, $x \mapsto d_x$ is continuous and $x \in Q_2 \iff d_x \in P_{2,2}^{\mathrm{code}}$.

Applying the diagonal $c \mapsto (c, c)$ yields the same completeness for $E_{\mathrm{raw}, 2}$. $\square$

---

## 4. Related Work

Richard Garner (*Stream Processors and Comodels*, *CALCO 2021* / *LMCS* **19**(1:2), 2023, `Zbl 1551.68200`, `arXiv:2106.05473`) gives a coalgebraic characterization of extensional continuous stream functions $A^\mathbb{N} \Rightarrow B^\mathbb{N}$ via residual comodels/bimodels (contrasting intensional bisimulation with extensional trace equivalence), and Urabe and Hasuo (`arXiv:1803.06811`, 2018) study categorical Büchi and parity conditions via alternating fixed points. Neither determines the descriptive-set-theoretic or computability-theoretic complexity of $\sim$ on $P_{\mathbb{N}\mathbb{N}}$ or separates equality ($\Pi^0_1$-complete / Borel smooth) from membership ($\Pi^1_1$-complete on Baire space, $\Pi^0_2$-complete on Cantor space).

---

## 5. Computational Verification

Command (from the target directory):
```sh
.venv/bin/python -B -W error -u verify.py
```

Verbatim output (exit code `0`):
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Sub'] augops=[] unops=[] fconsts=0 open_calls=1 nodes=2393
CLEAN_GHP09_STREAM_PROC_EQ_OK streams=32 pi01_witness=True wf_sep=True cantor_pi02=True | ALL_CHECKS_PASSED
```

AST self-audit metadata for `verify.py`:
- `imports=['ast', 'sys']`, `binops=['Add', 'Sub']`, `augops=[]`, `unops=[]`, `fconsts=[]`, `open_calls=[7]`, `nodes=2393`.
- Strict word-boundary audited keyword lines: `L7` (`open` call in `ast_self_audit`), `L24` (`(float, complex)` tuple in `isinstance`), and `L32` (`"open"` func-id check) — all inside `ast_self_audit`. Substring-only occurrences: `open_calls` (`L15`, `L33`, `L39`–`L40`, `L269`) and `eval_comp_tree` / `"evaluator"` (`L91`, `L112`, `L173`–`L174`, `L176`–`L177`, `L183`–`L184`).

What `verify.py` checks:
- $T_A B$ and $P_{AB}$ non-uniqueness (`id_direct` vs. `id_lookahead`) and lazy ($\otimes$) vs. greedy ($\otimes'$) composition (§4.1, including the $1$-bit lookahead lag on $\mathrm{flip} \otimes' \mathrm{flip}$) over all $2^5 = 32$ binary length-$5$ prefixes.
- Bounded evaluator `eat_pref` agreement between `id_dir_c` and `id_look_c` across all $32$ prefixes and $k \in \{0, 1, 2, 3\}$, plus finite disagreement witness `flip_c` at $s = (0,), k = 0$.
- Finite simulations of the $\Pi^0_1$ reductions $p_i$ (Baire) and $p'_i$ (Cantor) from $\overline{\mathrm{HALT}}$ (diverging vs. halting at step $4$).
- Finite simulation of the $\Pi^1_1$ membership reduction $c_T$ from $\mathrm{WF}$ (well-founded height-$2$ tree vs. infinite all-$0$ branch).
- Finite simulation of the $\Pi^0_2$ Cantor membership reduction $d_e$ from $\mathrm{TOT}$ (halting times $(2, 3)$ terminating uniformly across all $8$ length-$3$ binary prefixes vs. diverging chunk $1$ returning `None` across all $64$ length-$6$ binary prefixes).

---

## 6. Scope and Non-Claims

- **Scope:** Theorems A1–A2 and B1–B2 settle the exact descriptive-set-theoretic and computability-theoretic complexity of extensional equality $\sim$ on $P_{\mathbb{N}\mathbb{N}}$ and $P_{2,2}$ (§5, p. 15), cleanly separating valid-code equality ($\mathbf{\Pi}^0_1$-exact, Borel smooth, $\Pi^0_1$-complete) from membership ($\Pi^1_1$-complete on Baire space, $\Pi^0_2$-complete on Cantor space) and the joint raw-code relations.
- **Not claimed here:** Extensions to uncountable alphabets $A, B$, internalizations/quotients of $\sim$ inside intensional Martin-Löf type theory (without classical dependent choice), and a systematic equational comparison between lazy composition $\otimes$ and greedy composition $\otimes'$ (secondary remark in §5, p. 15) are not proved here.
- **Verification scope:** `verify.py` verifies finite instances and bounded simulations of the reductions; it is not a mechanized proof of the general completeness theorems.
- **Review status:** This proof and `verify.py` are **not externally peer-reviewed** and **not formalized in Lean 4**.
