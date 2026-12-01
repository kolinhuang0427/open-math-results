# Proof: Complete Tractability Classification and $\mathrm{NP}$-Completeness of Affine LTL Model-Checking (`arXiv:0805.0498`)

## Theorem

Let $B$ be any finite set of Boolean functions such that $\cL_2 \subseteq [B] \subseteq \cL$ (equivalently $[B \cup \{0, 1\}] = \cL$ in Post's lattice, covering all five affine clones $\cL_2 = [\{x \oplus y \oplus z\}]$, $\cL_3 = [\{x \oplus y \oplus z \oplus 1\}]$, $\cL_1 = [\{\leftrightarrow\}]$, $\cL_0 = [\{\oplus\}]$, and $\cL = [\{\oplus, 1\}]$). For the LTL existential path model-checking problem $\mathrm{MC}(T, B)$ defined in Bauland–Mundhenk–Schneider–Schnoor–Schnoor–Vollmer (`arXiv:0805.0498v1`, `L310–311`, equivalently $\mathrm{MC}(T, B)$ asks, given $\varphi \in \L(T, B)$, a finite total Kripke structure $K = (W, R, \eta)$, and $a \in W$, whether there exists an infinite path $p = (p_0, p_1, \dots)$ in $K$ with $p_0 = a$ and $(S_p, 0) \models \varphi$):

1. **Exact $\mathrm{NP}$-completeness for $\{\F\}, \{\G\}, \{\F,\G\}$:** For every $T \in \{\{\F\}, \{\G\}, \{\F,\G\}\}$ and every finite $B$ with $\cL_2 \subseteq [B] \subseteq \cL$, $\mathrm{MC}(T, B)$ is **$\mathrm{NP}$-complete**.
2. **$\mathrm{NP}$-hardness for $\{\F,\X\}, \{\G,\X\}, \{\F,\G,\X\}$:** For every $T \in \{\{\F,\X\}, \{\G,\X\}, \{\F,\G,\X\}\}$ and every finite $B$ with $\cL_2 \subseteq [B] \subseteq \cL$, $\mathrm{MC}(T, B)$ is **$\mathrm{NP}$-hard**.

In particular, **every** open entry in the $\cL$-column of Table 1 (`tab:overview`, `ltl_modelchecking.tex`, `L160–183`) is intractable ($\mathrm{NP}$-hard), completing the separation of all LTL fragments $\mathrm{MC}(T, B)$ into tractable ($\mathrm{L}$ / $\mathrm{NL}$-complete) and intractable ($\mathrm{NP}$-hard) cases.

---

## Step 1: Logspace Equivalence Across All Five Affine Clones $\cL_2 \subseteq [B] \subseteq \cL$

By Lemma `lemma:const` of `arXiv:0805.0498` (`ltl_modelchecking.tex`, `L353–367`), $\mathrm{MC}(T, B \cup \{0, 1\}) \equiv_m^{\log} \mathrm{MC}(T, B)$ for every temporal operator set $T$ and every finite base $B$. For any finite $B$ with $\cL_2 \subseteq [B] \subseteq \cL$, setting $B' := B \cup \{0, 1\}$ gives a finite base with $[B'] = \cL \supseteq \cL_0$ (with $0 \in B'$ serving directly as $\mathbf{0}_{B'}$). To ensure our hardness reduction applies cleanly even to a single formula tree of $\oplus$-depth $O(\log m)$ over any finite base $B'$ with $\cL_0 \subseteq [B'] \subseteq \cL$ without exponential formula blowup, we prove the following short-formula lemma directly.

**Lemma 1 (Single-occurrence XOR formula over any affine base generating $\cL_0$ or $\cL$).**
Let $B'$ be a finite set of Boolean functions with $\cL_0 \subseteq [B'] \subseteq \cL$. Fix one dummy propositional variable $u$. Then there exist fixed $B'$-formulas $\mathbf{0}_{B'}(u)$ and $\mathrm{xor}_{B'}(x, y)$ (using only propositional connectives from $B'$ and variables $x, y, u$) such that:
1. $\mathbf{0}_{B'}(u) \equiv 0$ under every assignment to $u$;
2. $\mathrm{xor}_{B'}(x, y) \equiv x \oplus y$ under every assignment to $x, y, u$; and
3. Each of the variables $x$ and $y$ occurs **exactly once** in $\mathrm{xor}_{B'}(x, y)$.

*Proof.* Since $0 \in \cL_0 \subseteq [B']$, the constant-$0$ unary function belongs to $[B']$, so some fixed $B'$-formula $\mathbf{0}_{B'}(u)$ over the single variable $u$ computes $0$ identically. Because $[B'] \supseteq \cL_0 \supsetneq \cN$, not every function in $B'$ depends on at most one variable. Hence there exists some $g \in B'$ of arity $r \ge 2$ representing $g(x_1, \dots, x_r) = c_0 \oplus \bigoplus_{j \in S} x_j$ with $|S| \ge 2$ and $c_0 \in \{0, 1\}$. Choose distinct indices $j_1, j_2 \in S$. Define the $B'$-formula $h_2(x, y)$ from $g$ by substituting $x$ at position $j_1$, $y$ at position $j_2$, and $\mathbf{0}_{B'}(u)$ at all positions $j \notin \{j_1, j_2\}$. Then $h_2(x, y) \equiv c_0 \oplus x \oplus y$, and $x$ and $y$ each appear once. If $c_0 = 0$, set $\mathrm{xor}_{B'}(x, y) := h_2(x, y)$. If $c_0 = 1$, define $h_1(z)$ from $g$ by substituting $z$ at position $j_1$ and $\mathbf{0}_{B'}(u)$ at all positions $j \neq j_1$, so $h_1(z) \equiv 1 \oplus z$ with $z$ appearing once; then $\mathrm{xor}_{B'}(x, y) := h_1(h_2(x, y)) \equiv 1 \oplus (1 \oplus x \oplus y) = x \oplus y$, and again $x$ and $y$ each appear exactly once. $\square$

---

## Step 2: Logspace Reduction $\mathrm{3SAT} \le_m^{\log} \mathrm{MC}(\{\F\}, \{\oplus\})$

Let $\psi = C_1 \wedge C_2 \wedge \dots \wedge C_m$ ($m \ge 1$) be an instance of $\mathrm{3SAT}$ over variables $x_1, \dots, x_n$ ($n \ge 1$), where each clause is $C_j = \ell_{j,1} \vee \ell_{j,2} \vee \ell_{j,3}$ with literals $\ell_{j,r} \in \{x_i, \neg x_i : 1 \le i \le n\}$. (Padding $C_1$ with a dummy conjunction or handling $m=1$ directly is trivial; $m \ge 1$ works uniformly below.)

### Construction of the Kripke structure $K(\psi) = (W, R, \eta)$

Define the state set $W$ of size $4m + 3n + 1$:
- For each clause $j \in \{1, \dots, m\}$: a pre-clause junction state $s_{j-1}$ and three literal-choice branch states $b_{j,1}, b_{j,2}, b_{j,3}$.
- For each variable $i \in \{1, \dots, n\}$: a variable junction state $u_{i-1}$ and two valuation states $v_i^T, v_i^F$.
- One sink state $w_{\mathrm{loop}}$.

Set the initial state to $a := s_0$. Define the total transition relation $R \subseteq W \times W$:
- For $j = 1, \dots, m$ and $r \in \{1, 2, 3\}$: $(s_{j-1}, b_{j,r}) \in R$, and $(b_{j,r}, \mathrm{next}_j) \in R$ where $\mathrm{next}_j := s_j$ if $j < m$ and $\mathrm{next}_m := u_0$.
- For $i = 1, \dots, n$: $(u_{i-1}, v_i^T) \in R$, $(u_{i-1}, v_i^F) \in R$, and $(v_i^T, \mathrm{vnext}_i), (v_i^F, \mathrm{vnext}_i) \in R$, where $\mathrm{vnext}_i := u_i$ if $i < n$ and $\mathrm{vnext}_n := w_{\mathrm{loop}}$.
- $(w_{\mathrm{loop}}, w_{\mathrm{loop}}) \in R$.

Clearly every state has at least one $R$-successor, so $R$ is total. Define the atomic propositions and labeling $\eta : W \to 2^{\mathrm{VAR}}$:
- For each $(j, r) \in \{1,\dots,m\} \times \{1,2,3\}$, introduce a variable $\mathrm{sel}_{j,r}$ with $\mathrm{sel}_{j,r} \in \eta(w) \iff w = b_{j,r}$.
- For each $i \in \{1,\dots,n\}$, introduce two variables $x_i^+, x_i^-$ with:
  $$x_i^+ \in \eta(w) \iff w = v_i^T, \qquad x_i^- \in \eta(w) \iff w = v_i^F.$$
  (At $w_{\mathrm{loop}}$, no variable holds: $\eta(w_{\mathrm{loop}}) = \emptyset$.)

Notice that $(W, R)$ is a layered DAG from $s_0$ to $w_{\mathrm{loop}}$ followed by the self-loop $(w_{\mathrm{loop}}, w_{\mathrm{loop}})$. Every infinite path $p = (p_0, p_1, \dots)$ starting at $p_0 = s_0$ has the exact fixed length-$2(m+n)+1$ prefix:
- $p_{2(j-1)} = s_{j-1}$ and $p_{2j-1} = b_{j, r_j}$ for a unique choice $r_j \in \{1,2,3\}$ ($1 \le j \le m$),
- $p_{2m + 2(i-1)} = u_{i-1}$ and $p_{2m + 2i - 1} \in \{v_i^T, v_i^F\}$ ($1 \le i \le n$),
- $p_t = w_{\mathrm{loop}}$ for all $t \ge 2m + 2n$.

Thus infinite paths from $s_0$ correspond bijectively to pairs $((r_1, \dots, r_m), \alpha)$ where $r_j \in \{1,2,3\}$ and $\alpha : \{x_1, \dots, x_n\} \to \{0, 1\}$.

### Construction of the $\{\F, \oplus\}$-formula $\Phi_\psi$

Define the **eventuality commutator**:
$$E(X, Y) := \F X \oplus \F Y \oplus \F(X \oplus Y).$$
For any literal $\ell_{j,r}$ of clause $C_j$, write $\lambda_{j,r}$ for $x_i^+$ if $\ell_{j,r} = x_i$, and for $x_i^-$ if $\ell_{j,r} = \neg x_i$. Define the clause gadget:
$$\Psi_j := E(\mathrm{sel}_{j,1}, \lambda_{j,1}) \oplus E(\mathrm{sel}_{j,2}, \lambda_{j,2}) \oplus E(\mathrm{sel}_{j,3}, \lambda_{j,3}).$$
Finally, let $\Phi_\psi := \mathrm{Tree}_E(\Psi_1, \dots, \Psi_m)$ be the balanced binary tree of $E$-nodes over $(\Psi_1, \dots, \Psi_m)$:
$$\mathrm{Tree}_E([Z]) := Z, \qquad \mathrm{Tree}_E([Z_1, \dots, Z_k]) := E\big(\mathrm{Tree}_E([Z_1, \dots, Z_{\lfloor k/2 \rfloor}]),\; \mathrm{Tree}_E([Z_{\lfloor k/2 \rfloor + 1}, \dots, Z_k])\big) \quad (k \ge 2).$$

### Complexity of the reduction
$K(\psi)$ has $4m + 3n + 1$ states and $6m + 4n + 1$ transitions, clearly constructible in deterministic logspace. In $\mathrm{Tree}_E(\Psi_1, \dots, \Psi_m)$, the binary tree has depth $d = \lceil \log_2 m \rceil$, and each node $E(X, Y)$ duplicates $X$ twice and $Y$ twice (`|E(X,Y)| = 2|X| + 2|Y| + O(1)`), so $|\Phi_\psi| = O(4^d \cdot \max_j |\Psi_j|) = O(m^2)$. Moreover, a recursive tree traversal emitting $\Phi_\psi$ (and even replacing each $\oplus$ by $\mathrm{xor}_{B'}$ from Lemma 1 for $B' := B \cup \{0, 1\}$, since $\mathrm{xor}_{B'}$ has **single** occurrences of its two arguments $x, y$ and constant overhead per $\oplus$ level) uses $O(\log m)$ stack space (`O(1)` choice bits per level of depth $d = \lceil \log_2 m \rceil$). Composing with Lemma `lemma:const` ($\mathrm{MC}(\{\F\}, B') \le_m^{\log} \mathrm{MC}(\{\F\}, B)$), $\psi \mapsto \langle \Phi_\psi, K(\psi), s_0 \rangle$ yields a deterministic logspace reduction into $\mathrm{MC}(\{\F\}, B)$ for every finite $B$ with $\cL_2 \subseteq [B] \subseteq \cL$.

### Proof of Correctness

**Claim 1 (Commutator property).** *For any trace $(S_p, t)$ and any formulas $X, Y$, if $(S_p, t) \models E(X, Y)$, then $(S_p, t) \models \F X$ and $(S_p, t) \models \F Y$.*
*Proof.* Suppose $(S_p, t) \not\models \F X$. Then for every $t' \ge t$, $(S_p, t') \not\models X$, so $(S_p, t') \models X \oplus Y \iff (S_p, t') \models Y$. Therefore $(S_p, t) \models \F(X \oplus Y) \iff (S_p, t) \models \F Y$, which gives $(S_p, t) \models \F X \oplus \F Y \oplus \F(X \oplus Y) \iff 0 \oplus b \oplus b = 0$, contradicting $(S_p, t) \models E(X, Y)$. Symmetrically $(S_p, t) \models \F Y$. $\square$

**Claim 2 (Exact evaluation of $\Psi_j$ along any path $p$).** *Fix any infinite path $p$ from $s_0$ in $K(\psi)$, corresponding to $((r_1, \dots, r_m), \alpha)$. For each $j \in \{1, \dots, m\}$, let $b_j := 1$ if $\alpha(\ell_{j, r_j}) = 1$, and $b_j := 0$ if $\alpha(\ell_{j, r_j}) = 0$. Then for every $t \ge 0$:*
$$(S_p, t) \models \Psi_j \quad \Longleftrightarrow \quad \big(b_j = 1 \text{ and } t \le 2j - 1\big).$$
*Proof.* Fix $j \in \{1, \dots, m\}$. Along $p$, for each $r \neq r_j$, the state $b_{j,r}$ never appears, so $\mathrm{sel}_{j,r}$ is identically $0$ at all $t \ge 0$. By Claim 1 (or direct evaluation $0 \oplus \F\lambda_{j,r} \oplus \F\lambda_{j,r} = 0$), $(S_p, t) \models E(\mathrm{sel}_{j,r}, \lambda_{j,r})$ is $0$ for all $t \ge 0$.

For $r = r_j$: $\mathrm{sel}_{j, r_j}$ holds **uniquely** at time $t = 2j - 1$ (state $b_{j, r_j}$), while $\lambda_{j, r_j}$ holds either at a single time $t^* \ge 2m > 2j - 1$ (namely $t^* = 2m + 2i - 1$ when $\alpha(\ell_{j, r_j}) = 1$, where $i$ is the variable index of $\ell_{j, r_j}$), or **never** (when $\alpha(\ell_{j, r_j}) = 0$).
- If $b_j = 0$: $\lambda_{j, r_j}$ is identically $0$ for all $t \ge 0$, so $\F\lambda_{j, r_j} = 0$ and $\F(\mathrm{sel}_{j, r_j} \oplus \lambda_{j, r_j}) = \F\mathrm{sel}_{j, r_j}$, whence $E(\mathrm{sel}_{j, r_j}, \lambda_{j, r_j}) = 0$ for all $t \ge 0$.
- If $b_j = 1$:
  - For $t \le 2j - 1$: $t \le 2j - 1 < t^*$. At time $2j - 1$, $\mathrm{sel}_{j, r_j} = 1$ and $\lambda_{j, r_j} = 0$, so $(\mathrm{sel}_{j, r_j} \oplus \lambda_{j, r_j}) = 1$. At time $t^*$, $\lambda_{j, r_j} = 1$. Hence at $t$: $\F\mathrm{sel}_{j, r_j} = 1$, $\F\lambda_{j, r_j} = 1$, and $\F(\mathrm{sel}_{j, r_j} \oplus \lambda_{j, r_j}) = 1$, so $E(\mathrm{sel}_{j, r_j}, \lambda_{j, r_j}) = 1 \oplus 1 \oplus 1 = 1$.
  - For $t \ge 2j$: $\mathrm{sel}_{j, r_j}$ is identically $0$ on $[t, \infty)$, so $\F\mathrm{sel}_{j, r_j} = 0$ and $\F(\mathrm{sel}_{j, r_j} \oplus \lambda_{j, r_j}) = \F\lambda_{j, r_j}$, giving $E(\mathrm{sel}_{j, r_j}, \lambda_{j, r_j}) = 0$.

Summing the three XOR terms of $\Psi_j$ yields $(S_p, t) \models \Psi_j \iff (b_j = 1 \text{ and } t \le 2j - 1)$. $\square$

**Soundness ($\langle \Phi_\psi, K(\psi), s_0 \rangle \in \mathrm{MC}(\{\F\}, \{\oplus\}) \implies \psi \in \mathrm{3SAT}$).**
Suppose $(S_p, 0) \models \Phi_\psi$ for some path $p$ from $s_0$ corresponding to $((r_1, \dots, r_m), \alpha)$. By structural induction on $\mathrm{Tree}_E$, using Claim 1 and the fact that $(S_p, t) \models \F Z \implies \exists t' \ge t,\, (S_p, t') \models Z$, every subtree covering clauses $\{a, \dots, c\}$ satisfied at some $t \ge 0$ forces each of its leaves $\Psi_j$ ($a \le j \le c$) to hold at some time $t_j \ge t \ge 0$. By Claim 2, $(S_p, t_j) \models \Psi_j$ implies $b_j = 1$, i.e., $\alpha(\ell_{j, r_j}) = 1$. Hence $\alpha$ satisfies every clause $C_1, \dots, C_m$, so $\psi \in \mathrm{3SAT}$.

**Completeness ($\psi \in \mathrm{3SAT} \implies \langle \Phi_\psi, K(\psi), s_0 \rangle \in \mathrm{MC}(\{\F\}, \{\oplus\})$).**
Suppose $\alpha$ satisfies $\psi$. For each $j \in \{1, \dots, m\}$, pick $r_j \in \{1, 2, 3\}$ such that $\alpha(\ell_{j, r_j}) = 1$, and let $p$ be the unique path in $K(\psi)$ corresponding to $((r_1, \dots, r_m), \alpha)$. By Claim 2, for every $j \in \{1, \dots, m\}$, $\Psi_j$ evaluates along $p$ to the exact step function $\mathbf{1}_{[0, 2j - 1]}$.

Notice that for ANY two step functions $\mathbf{1}_{[0, A]}$ and $\mathbf{1}_{[0, B]}$ with $A < B$:
- If $t \le A$: $\F(\mathbf{1}_{[0, A]})(t) = 1$, $\F(\mathbf{1}_{[0, B]})(t) = 1$, and because $t \le A < B$ implies $(\mathbf{1}_{[0, A]} \oplus \mathbf{1}_{[0, B]})(B) = 0 \oplus 1 = 1$, we have $\F(\mathbf{1}_{[0, A]} \oplus \mathbf{1}_{[0, B]})(t) = 1$; thus $E(\mathbf{1}_{[0, A]}, \mathbf{1}_{[0, B]})(t) = 1 \oplus 1 \oplus 1 = 1$.
- If $t > A$: $\F(\mathbf{1}_{[0, A]})(t) = 0$, so $E(\mathbf{1}_{[0, A]}, \mathbf{1}_{[0, B]})(t) = 0 \oplus \F(\mathbf{1}_{[0, B]})(t) \oplus \F(\mathbf{1}_{[0, B]})(t) = 0$.

Thus $E(\mathbf{1}_{[0, A]}, \mathbf{1}_{[0, B]}) = \mathbf{1}_{[0, A]}$ identically for all $t \ge 0$ whenever $A < B$. By induction on the interval tree $\mathrm{Tree}_E$, every subtree over contiguous clause indices $\{a, \dots, c\}$ evaluates identically to $\mathbf{1}_{[0, 2a - 1]}$ (since every left child $\{a, \dots, \mathrm{mid}\}$ has cutoff $2a - 1 < 2(\mathrm{mid}+1) - 1$, the cutoff of its right sibling). At the root $\{1, \dots, m\}$, $\Phi_\psi$ evaluates to $\mathbf{1}_{[0, 1]}$, so $(S_p, 0) \models \Phi_\psi$. $\square$

---

## Step 3: $\mathrm{NP}$-Hardness of $\{\G\}, \{\F,\G\}, \{\F,\X\}, \{\G,\X\}, \{\F,\G,\X\}$

1. Since $\{\F\} \subseteq T$ for every $T \in \{\{\F\}, \{\F,\G\}, \{\F,\X\}, \{\F,\G,\X\}\}$, we immediately have $\mathrm{MC}(\{\F\}, B) \le_m^{\log} \mathrm{MC}(T, B)$, so all of these are $\mathrm{NP}$-hard for every finite $B$ with $\cL_2 \subseteq [B] \subseteq \cL$.
2. For $T \in \{\{\G\}, \{\G,\X\}\}$ and any finite $B$ with $\cL_2 \subseteq [B] \subseteq \cL$:
   By Lemma `lemma:const` of `arXiv:0805.0498` (`L353–367`), $\mathrm{MC}(T, B \cup \{0, 1\}) \equiv_m^{\log} \mathrm{MC}(T, B)$. Moreover, $\cL = [B \cup \{0, 1\}]$, so Lemma 1 applied to $B' := B \cup \{0, 1\}$ provides a constant-size single-occurrence $\mathrm{xor}_{B'}(x, y)$ and $\mathrm{not}_{B'}(z) := 1 \oplus z$ (since $1 \in B'$). For any formula $\varphi \in \L(\{\F\}, \{\oplus\})$, every occurrence of $\F \alpha$ is logically equivalent to $\mathrm{not}_{B'}(\G(\mathrm{not}_{B'}(\alpha)))$ ($= 1 \oplus \G(1 \oplus \alpha)$). Translating $\Phi_\psi$ top-down (replacing $\oplus$ by $\mathrm{xor}_{B'}$ and each $\F\alpha$ by $1 \oplus \G(1 \oplus \alpha)$ without duplicating $\alpha$) enlarges the $\oplus$-expanded formula by at most a constant factor depending only on $B'$ (at most $5$ over $\{\oplus, 1\}$) and preserves logspace computability. Thus
   $$\mathrm{3SAT} \le_m^{\log} \mathrm{MC}(\{\F\}, \{\oplus\}) \le_m^{\log} \mathrm{MC}(\{\G\}, B \cup \{0, 1\}) \le_m^{\log} \mathrm{MC}(\{\G\}, B) \le_m^{\log} \mathrm{MC}(T, B).$$
   Hence $\mathrm{MC}(\{\G\}, B)$ and $\mathrm{MC}(\{\G,\X\}, B)$ are also $\mathrm{NP}$-hard for every finite $B$ with $\cL_2 \subseteq [B] \subseteq \cL$. $\square$

---

## Step 4: Exact $\mathrm{NP}$ Upper Bound for $\mathrm{MC}(\{\F,\G\}, B)$ (Compressed-Lasso Theorem)

Note that `arXiv:0805.0498` (`L464–466`) observed that Lemma `lemma:subred` does not directly reduce $\mathrm{MC}(T, \{\oplus\})$ to $\mathrm{MC}(T, \{\wedge, \vee, \neg\})$ in logspace because expanding nested $\oplus$ gates as $\{\wedge, \vee, \neg\}$-formulas can blow up exponentially. We therefore prove $\mathrm{MC}(\{\F,\G\}, B) \in \mathrm{NP}$ **directly** for every finite set $B$ of Boolean functions (including $B \subseteq \cL$), without rewriting formulas into $\{\wedge, \vee, \neg\}$.

**Lemma 2 (Small-lasso property for $\mathrm{MC}(\{\F,\G\}, B)$).**
Let $K = (W, R, \eta)$ be a finite total Kripke structure, $a \in W$, and $\varphi \in \L(\{\F,\G\}, B)$ have $k$ distinct temporal subformulas $\theta_1, \dots, \theta_k$ (each of the form $\F\psi_i$ or $\G\psi_i$). Then $\langle \varphi, K, a \rangle \in \mathrm{MC}(\{\F,\G\}, B)$ if and only if there exists an ultimately periodic (lasso) path $p = (q_0, \dots, q_{P-1})(q_P, \dots, q_{P+C-1})^\omega$ in $K$ with $q_0 = a$, $P \le (k+1)|W|$, and $1 \le C \le \max(1, k)|W|$ such that $(S_p, 0) \models \varphi$.

*Proof.* ($\Leftarrow$) Immediate since any lasso path is a valid infinite path in $K$ starting at $a$.

($\Rightarrow$) Suppose $p = (p_0, p_1, \dots)$ is an infinite path in $K$ with $p_0 = a$ and $(S_p, 0) \models \varphi$. For each $t \ge 0$, define the temporal subformula truth vector $v(t) \in \{0, 1\}^k$ by $v_i(t) := 1$ iff $(S_p, t) \models \theta_i$.
- For every $i$ with $\theta_i = \F\psi_i$, $(S_p, t+1) \models \F\psi_i \implies (S_p, t) \models \F\psi_i$, so $v_i(t)$ is monotonically non-increasing in $t$.
- For every $i$ with $\theta_i = \G\psi_i$, $(S_p, t) \models \G\psi_i \implies (S_p, t+1) \models \G\psi_i$, so $v_i(t)$ is monotonically non-decreasing in $t$.

Consequently, each coordinate $v_i(t)$ changes value at most once along $t \ge 0$. Thus there are $r \le k$ indices $0 = t_0 < t_1 < \dots < t_r$ such that $v(t)$ equals a constant vector $v^{(s)} \in \{0,1\}^k$ on each block $B_s := \{t_s, t_s+1, \dots, t_{s+1}-1\}$ ($0 \le s < r$) and equals a constant vector $v^{(r)} = v_\infty$ for all $t \ge t_r$.

Observe that for any subformula $\xi$ of $\varphi$ (in particular, $\xi = \psi_i$), at any time $t$, once the values $v(t)$ of all temporal subformulas of $\varphi$ are fixed, the truth value of $\xi$ at $(S_p, t)$ is determined purely by the atomic labeling $\eta(p_t)$ and $v(t)$: denote this Boolean evaluation by $\widehat{\xi}(\eta(p_t), v(t)) \in \{0,1\}$.

1. **Compressing the tail ($t \ge t_r$):** Let $W_\infty \subseteq W$ be the non-empty set of states appearing infinitely often in $p$. Pick $T_0 \ge t_r$ large enough that $p_t \in W_\infty$ for all $t \ge T_0$. Since every state in $W_\infty$ occurs infinitely often after $T_0$, the induced subgraph $(W_\infty, R \cap (W_\infty \times W_\infty))$ is strongly connected. For each $i \in \{1,\dots,k\}$ such that either ($\theta_i = \F\psi_i$ and $v_{\infty, i} = 1$) or ($\theta_i = \G\psi_i$ and $v_{\infty, i} = 0$), the corresponding witness condition ($\widehat{\psi}_i(\eta(p_t), v_\infty) = 1$ or $0$, respectively) holds infinitely often after $T_0$, hence at some state $w_i \in W_\infty$. On the other hand, if $\theta_i = \F\psi_i$ and $v_{\infty, i} = 0$ (resp. $\theta_i = \G\psi_i$ and $v_{\infty, i} = 1$), then $\widehat{\psi}_i(\eta(w), v_\infty) = 0$ (resp. $= 1$) for **every** $w \in W_\infty$.
   - If there is at least one active witness state $w_{i_1}$, choose $T \ge T_0$ such that $p_T = w_{i_1}$ (possible since $w_{i_1} \in W_\infty$ occurs infinitely often in $p$) and set $q^* := p_T = w_{i_1}$; otherwise, set $T := T_0$ and $q^* := p_T \in W_\infty$.
   - Construct a closed walk $L = (y_0, y_1, \dots, y_{C-1})$ in $W_\infty$ with $y_0 = q^*$ and $(y_{C-1}, y_0) \in R$ visiting all remaining active witness states $w_i$ ($i \neq i_1$, at most $k - 1$ states) and returning to $q^*$ by taking shortest paths inside $W_\infty$ (each segment has length $\le |W_\infty| \le |W|$). If there are at least two distinct witnesses, this uses at most $k$ segments ($C \le k|W|$); if there is at most one distinct witness (so $q^*$ already covers it or $k=0$), take any shortest nontrivial cycle from $q^*$ back to $q^*$ in $W_\infty$, which has length $1 \le C \le |W_\infty| \le |W|$. In all cases, $1 \le C \le \max(1, k)|W|$.

2. **Compressing the prefix ($0 \le t \le T$):**
   - For each block $s \in \{0, \dots, r-1\}$, take a simple path in $K$ obtained by deleting closed cycles inside $p[t_s .. t_{s+1}-1]$, connecting $p_{t_s}$ to $p_{t_{s+1}-1}$ (length $\le |W|$) using only states from $\{p_t : t \in B_s\}$; its final state $p_{t_{s+1}-1}$ transitions via $(p_{t_{s+1}-1}, p_{t_{s+1}}) \in R$ into the next block.
   - For the last prefix segment $B_r \cap [t_r, T]$, if $t_r < T$, delete closed cycles inside $p[t_r .. T-1]$ to obtain a simple path $B'_r$ from $p_{t_r}$ to $p_{T-1}$ (length $\le |W|$) using only states from $\{p_t : t_r \le t < T\}$, transitioning via $(p_{T-1}, p_T) = (p_{T-1}, y_0) \in R$ directly into $L^\omega$; if $t_r = T$ (so $p_{t_r} = q^* = y_0$), set $B'_r$ to be empty so that $B'_{r-1}$ (or the start $a = y_0$ if $r = 0$) enters $y_0$ directly without repeating $(q^*, q^*)$.

   Concatenating $B'_0, \dots, B'_r$ with $L^\omega$ yields a valid infinite path $p'$ in $K$ with prefix length $P \le (r + 1)|W| \le (k + 1)|W|$ and period $1 \le C \le \max(1, k)|W|$.

3. **Exact preservation of $v$ along $p'$:** We check by backward induction across the tail loop and blocks $s = r-1, \dots, 0$ that at every position of the tail loop the temporal subformula vector of $(S_{p'}, t)$ equals $v_\infty$, and at every position of the $s$-th compressed block the temporal subformula vector of $(S_{p'}, t)$ equals $v^{(s)}$:
   - *Tail loop $L^\omega$:* By construction every $w \in W_\infty$ satisfies $\widehat{\psi}_i(\eta(w), v_\infty) = 0$ whenever ($\theta_i = \F\psi_i, v_{\infty,i}=0$) and $= 1$ whenever ($\theta_i = \G\psi_i, v_{\infty,i}=1$); and every active witness $w_i$ appears on $L$, so $\F\psi_i$ holds infinitely often when $v_{\infty,i}=1$ and $\G\psi_i$ fails infinitely often when $v_{\infty,i}=0$. Uniqueness of bottom-up evaluation along the fixed-point $v_\infty$ (by structural induction on subformula height of $\theta_i$) ensures $(S_{p'}, t) \models \theta_i \iff v_{\infty,i}=1$ for all $t \ge P$.
   - *Tail prefix $B_r'$:* Every state $q$ in $B_r'$ came from $\{p_t : t \ge t_r\}$, where $v(t) = v_\infty$. Thus any $i$ with $\theta_i = \F\psi_i, v_{\infty,i}=0$ (or $\theta_i = \G\psi_i, v_{\infty,i}=1$) has $\widehat{\psi}_i(\eta(q), v_\infty) = 0$ (or $1$) at every $q \in B_r'$, matching the loop value $v_\infty$ cleanly; and any $i$ with $\theta_i = \F\psi_i, v_{\infty,i}=1$ (or $\theta_i = \G\psi_i, v_{\infty,i}=0$) already inherits its value from $L^\omega$ at $P$.
   - *Block $B_s'$ ($s = r-1, \dots, 0$):* Assume the claim holds from block $B_{s+1}'$ onward (which starts with $v^{(s+1)}$). Every state $q$ in $B_s'$ belongs to $\{p_t : t \in B_s\}$ and the last state of $B_s'$ is $p_{t_{s+1}-1}$. For each $i \in \{1, \dots, k\}$ (ordered by increasing subformula height of $\theta_i$):
     - If $\theta_i = \F\psi_i$ and $v_i^{(s)} = 0$: then $v_i^{(s+1)} = 0$, and $\widehat{\psi}_i(\eta(q), v^{(s)}) = 0$ for every $q \in \{p_t : t \in B_s\}$, so $\F\psi_i$ evaluates to $0$ throughout $B_s'$.
     - If $\theta_i = \F\psi_i$ and $v_i^{(s)} = 1$: either $v_i^{(s+1)} = 1$ (so $\F\psi_i$ holds throughout $B_s'$ by the future in $B_{s+1}'$), or $v_i^{(s+1)} = 0$ — in which case $t_{s+1}-1$ was the last index in $p$ where $\F\psi_i$ held, forcing $\widehat{\psi}_i(\eta(p_{t_{s+1}-1}), v^{(s)}) = 1$; since $p_{t_{s+1}-1}$ is the last state of $B_s'$, $\F\psi_i$ holds at every state of $B_s'$.
     - Dually, if $\theta_i = \G\psi_i$ and $v_i^{(s)} = 1$: then $v_i^{(s+1)} = 1$ and $\widehat{\psi}_i(\eta(q), v^{(s)}) = 1$ for every $q \in B_s'$, so $\G\psi_i$ holds throughout $B_s'$. If $\theta_i = \G\psi_i$ and $v_i^{(s)} = 0$: either $v_i^{(s+1)} = 0$ (inherited from $B_{s+1}'$), or $v_i^{(s+1)} = 1$, forcing $\widehat{\psi}_i(\eta(p_{t_{s+1}-1}), v^{(s)}) = 0$ at the last state of $B_s'$, so $\G\psi_i$ is $0$ throughout $B_s'$.

   At $t = 0$, $v'(0) = v(0)$ and $p'_0 = p_0 = a$, so $(S_{p'}, 0) \models \varphi$. $\square$

**NP Decision Algorithm for $\mathrm{MC}(\{\F,\G\}, B)$.**
Given $\langle \varphi, K, a \rangle$ with $k \le |\varphi|$ temporal subformulas: nondeterministically guess a lasso path $(q_0, \dots, q_{P+C-1})$ of total length $L = P + C \le (k + 1 + \max(1, k))|W| \le (2k+2)|W| = O(|\varphi|\cdot|W|)$ with $q_0 = a$, check $(q_t, q_{t+1}) \in R$ for $0 \le t < L-1$ and $(q_{L-1}, q_P) \in R$, and evaluate every subformula $\xi$ of $\varphi$ bottom-up at all $L$ positions (each Boolean gate $g \in B$ takes $O_B(1)$ time, and $\F\xi$ / $\G\xi$ takes $O(L)$ time by backward sweep from the loop $[P, L-1]$). Accept iff $\varphi$ evaluates to $1$ at $t = 0$. This runs in nondeterministic polynomial time $\mathrm{poly}(|\varphi|, |K|)$ (specifically $O_B(|\varphi|^2 |W|)$ formula-evaluation steps given random-access transition and labeling tables of size $O(|W|^2 + |W||\mathrm{VAR}(\varphi)|)$).

Combining Steps 1–4 establishes Theorem (1) ($\mathrm{NP}$-completeness for $\{\F\}, \{\G\}, \{\F,\G\}$) and Theorem (2) ($\mathrm{NP}$-hardness for $\{\F,\X\}, \{\G,\X\}, \{\F,\G,\X\}$) for all finite $B$ with $\cL_2 \subseteq [B] \subseteq \cL$. $\blacksquare$
