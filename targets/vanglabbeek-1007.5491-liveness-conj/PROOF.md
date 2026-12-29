# Proof of the Liveness Precongruence Conjecture (`arXiv:1007.5491v2`)

- **Source:** Rob van Glabbeek, *The Coarsest Precongruences Respecting Safety and Liveness Properties*, `arXiv:1007.5491v2` (submitted Jul 30, 2010; updated Dec 28, 2018; *Proc. TCS 2010*, IFIP AICT 323, Springer, pp. 32–52, `doi:10.1007/978-3-642-15240-5_3`).
- **Conjecture (Section 4, `Conjecture {liveness}`):**
  > *Any precongruence for $\mathcal{O}$ that respects a single nontrivial liveness property, respects every liveness property.*
- **Result:** **PROVED (affirmatively, unconditionally).**

## 1. Definitions (verbatim from `arXiv:1007.5491v2`)

We work over an **infinite** visible action alphabet $\mathrm{Act}$ (not containing $\tau$), with $\mathrm{Act}_\tau = \mathrm{Act} \cup \{\tau\}$, and a universal LTS $(\mathbb{P}, \to)$ (Section 2 of `arXiv:1007.5491v2`).

- For $p \in \mathbb{P}$ and $\sigma \in \mathrm{Act}^*$, write $p \Rightarrow_\sigma q$ for the least relation with $p \Rightarrow_\epsilon p$, ($p \xrightarrow{\tau} q \implies p \Rightarrow_\epsilon q$), ($p \xrightarrow{a} q, a \in \mathrm{Act} \implies p \Rightarrow_a q$), and ($p \Rightarrow_\sigma q \Rightarrow_\rho r \implies p \Rightarrow_{\sigma\rho} r$).
- $p \not\to$ ($p$ *deadlocks*) iff no $p \xrightarrow{\alpha} q$ exists ($\alpha \in \mathrm{Act}_\tau$).
- $p \Uparrow$ ($p$ *diverges*) iff there exist $p_1, p_2, \dots \in \mathbb{P}$ with $p \xrightarrow{\tau} p_1 \xrightarrow{\tau} p_2 \xrightarrow{\tau} \cdots$.
- $\mathrm{deadlocks}(p) = \{\sigma \in \mathrm{Act}^* \mid \exists q.\; p \Rightarrow_\sigma q \not\to\}$,
- $\mathrm{diverg}(p) = \{\sigma \in \mathrm{Act}^* \mid \exists q.\; p \Rightarrow_\sigma q \Uparrow\}$,
- $\mathrm{inf}(p) = \{a_1 a_2 \cdots \in \mathrm{Act}^\infty \mid \exists p_1, p_2, \dots.\; p \Rightarrow_{a_1} p_1 \Rightarrow_{a_2} p_2 \cdots\}$,
- $\mathrm{ct}(p) = \mathrm{inf}(p) \cup \mathrm{diverg}(p) \cup \mathrm{deadlocks}(p)$ (the *complete traces* of $p$).
- **Liveness property (`Definition {liveness}`):** Specified by a set $G \subseteq \mathrm{Act}^*$; a process $p$ satisfies $\mathit{liveness}(G)$, written $p \models \mathit{liveness}(G)$, iff every $w \in \mathrm{ct}(p)$ has a prefix $\rho \in G$ (i.e., $\rho \le w$). It is *nontrivial* iff $G \neq \emptyset$ and $\epsilon \notin G$. (If $G = \emptyset$, $\mathrm{ct}(p) \neq \emptyset$ for every $p$ by Dependent Choice, so $\mathit{liveness}(\emptyset)$ is identically false; if $\epsilon \in G$, $\epsilon \le w$ for every $w \in \mathrm{Act}^\omega$, so $\mathit{liveness}(G)$ is identically true.)
- **Canonical liveness (`Definition {canonical liveness}`):** For any action $a \in \mathrm{Act}$, $p \models \mathit{liveness}(a)$ iff every $w \in \mathrm{ct}(p)$ contains $a$. (Equivalently, $\mathit{liveness}(G_a)$ for $G_a = \mathrm{Act}^* a$.)
- **Operators $\mathcal{O}$ (Section 2, Table 1):**
  1. *Partially synchronous interleaving* $p \|_S q$ ($S \subseteq \mathrm{Act}$): transitions from $p$ or $q$ with label $\alpha \notin S$ interleave independently; transitions with label $a \in S$ must synchronize.
  2. *Abstraction* $\tau_I(p)$ ($I \subseteq \mathrm{Act}$): transitions with label $a \in I$ become $\tau$; all other labels remain unchanged.
  3. *State operator* $\lambda^m_s(p)$ for $m = (\mathcal{S}, \mathrm{act}, \mathrm{eff})$ with $\mathrm{act}: \mathcal{S} \times \mathrm{Act} \to \mathrm{Act}$ and $\mathrm{eff}: \mathcal{S} \times \mathrm{Act} \to \mathcal{S}$: $\tau$-steps stay $\tau$ and preserve $s$; an $a$-step ($a \in \mathrm{Act}$) becomes $\mathrm{act}(s, a)$ and updates the state to $\mathrm{eff}(s, a)$. A *renaming operator* $\lambda^f$ is the special case $|\mathcal{S}| = 1$ with $\mathrm{act}(\cdot, a) = f(a)$ for any $f: \mathrm{Act} \to \mathrm{Act}$.
- A preorder $\sqsubseteq$ on $\mathbb{P}$ *respects* a property $\phi$ iff $p \sqsubseteq q \land p \models \phi \implies q \models \phi$. It is a *precongruence for $\mathcal{O}$* iff $p \sqsubseteq q \implies C[p] \sqsubseteq C[q]$ for every context $C[\,\cdot\,]$ built from $\mathcal{O}$ and processes in $\mathbb{P}$.

*(Remark on the commented-out proof in `1007.5491v2`: That draft used $(\tau_I(s) \|_\emptyset r_\sigma) \|_{\mathrm{Act}} r_{\sigma a}$, which fails whenever $a$ occurs in $\sigma$ — e.g., for $G = \{aa\}$ and $s = a \cdot \mathrm{DIV}$ (where $\mathrm{DIV} \xrightarrow{\tau} \mathrm{DIV}$), we have $s \models \mathit{liveness}(a)$ yet $(\tau_I(s) \|_\emptyset r_a) \|_{\mathrm{Act}} r_{aa}$ can execute $s$'s action $a$ first and then diverge forever in $\mathrm{DIV}$ before $r_a$ performs its $a$, yielding complete trace $a \notin G$. Using a fresh proxy action $d$ as below eliminates this collision completely.)*

## 2. Proof

Let $\sqsubseteq$ be a precongruence for $\mathcal{O}$ that respects a nontrivial liveness property $\mathit{liveness}(G)$, where $G \subseteq \mathrm{Act}^*$, $G \neq \emptyset$, and $\epsilon \notin G$.

### Step 1: Reduction from $\mathit{liveness}(G)$ to canonical liveness $\mathit{liveness}(a)$

Choose a word $w \in G$ of **minimum length**. Since $\epsilon \notin G$, $|w| \ge 1$, so write $w = \sigma a$ with $\sigma = c_1 c_2 \cdots c_n \in \mathrm{Act}^*$ ($n \ge 0$) and $a \in \mathrm{Act}$. By minimality of $|w|$, **no** prefix $\rho \le \sigma$ belongs to $G$ (as $|\rho| \le n < n + 1 = |w|$).

Since $\mathrm{Act}$ is infinite and $\{a\} \cup \{c_1, \dots, c_n\}$ is finite, choose a fresh visible action
$$d \in \mathrm{Act} \setminus (\{a\} \cup \{c_1, \dots, c_n\}).$$

Define the following operators and process:
- $I := \mathrm{Act} \setminus \{a\}$, so $\tau_I$ turns every visible action except $a$ into $\tau$.
- $f_1 : \mathrm{Act} \to \mathrm{Act}$ swapping $a$ and $d$ and fixing all other actions ($f_1(a) = d$, $f_1(d) = a$, $f_1(x) = x$ for $x \notin \{a, d\}$). *(Notice $f_1$ is even a bijection.)*
- $f_2 : \mathrm{Act} \to \mathrm{Act}$ mapping $d \mapsto a$ and fixing all other actions ($f_2(d) = a$, $f_2(x) = x$ for $x \neq d$). Note that $f_2(\sigma) = \sigma$ and $f_2(\sigma d) = \sigma a$ since $d \notin \{c_1, \dots, c_n\}$. *(Extend $f_1, f_2$ homomorphically to $\mathrm{Act}^\omega$.)*
- $r_{\sigma d}$: a deterministic finite chain with states $v_0, v_1, \dots, v_{n+1}$ and transitions $v_{i-1} \xrightarrow{c_i} v_i$ ($1 \le i \le n$), $v_n \xrightarrow{d} v_{n+1}$, and $v_{n+1} \not\to$, rooted at $v_0$. (By universality of $(\mathbb{P}, \to)$, $r_{\sigma d}$ embeds in $\mathbb{P}$.)

For any $s \in \mathbb{P}$, define
$$t(s) := \lambda^{f_1}(\tau_I(s)), \qquad u(s) := t(s) \|_{\{d\}} r_{\sigma d}, \qquad C[s] := \lambda^{f_2}(u(s)).$$
Clearly $C[\,\cdot\,]$ is a context built exclusively from operators in $\mathcal{O}$ ($\tau_I$, $\|_{\{d\}}$, and renaming instances of $\lambda^m_s$) and the process $r_{\sigma d} \in \mathbb{P}$.

**Lemma 1 (Abstraction + renaming preserves canonical liveness).** For every $s \in \mathbb{P}$:
1. Every visible transition of $t(s)$ has label $d$.
2. $t(s) \models \mathit{liveness}(d) \iff s \models \mathit{liveness}(a)$.
3. Specifically, $t(s) \not\models \mathit{liveness}(d) \iff \epsilon \in \mathrm{deadlocks}(t(s)) \cup \mathrm{diverg}(t(s))$.

*Proof.* (1) $\tau_I(s)$ has only transitions with labels in $\{\tau, a\}$, and $f_1$ maps $a \mapsto d$ and preserves $\tau$.

For (3): by (1), any infinite trace in $\mathrm{inf}(t(s))$ must be $d^\omega$, which contains $d$; and any word in $\mathrm{deadlocks}(t(s)) \cup \mathrm{diverg}(t(s))$ not containing $d$ must equal $\epsilon$. Hence $t(s)$ has a complete trace without $d$ iff $\epsilon \in \mathrm{deadlocks}(t(s)) \cup \mathrm{diverg}(t(s))$.

For (2):
- *($\Leftarrow$, contrapositive):* Suppose $\epsilon \in \mathrm{deadlocks}(t(s)) \cup \mathrm{diverg}(t(s))$. By the operational rules of $\lambda^{f_1}$ (bijection on $\mathrm{Act}$, fixing $\tau$) and $\tau_I$ (turning $I$ into $\tau$, fixing $a$ and $\tau$):
  - If $\epsilon \in \mathrm{deadlocks}(t(s))$, there is a finite sequence $s = s_0 \xrightarrow{\alpha_1} s_1 \cdots \xrightarrow{\alpha_k} s_k$ ($k \ge 0$) with all $\alpha_j \in I \cup \{\tau\}$ and $s_k \not\to$ (any outgoing transition from $s_k$ would yield an outgoing transition of $t' = \lambda^{f_1}(\tau_I(s_k))$). Taking the subsequence $w_0 \in I^*$ of visible actions in $\alpha_1 \cdots \alpha_k$ gives $w_0 \in \mathrm{deadlocks}(s) \subseteq \mathrm{ct}(s)$ with $a \notin w_0$.
  - If $\epsilon \in \mathrm{diverg}(t(s))$, there is an infinite sequence $s = s_0 \xrightarrow{\alpha_1} s_1 \xrightarrow{\alpha_2} \cdots$ with all $\alpha_j \in I \cup \{\tau\}$. If infinitely many $\alpha_j$ lie in $I$, their subsequence is an infinite trace $w_0 \in \mathrm{inf}(s) \subseteq \mathrm{ct}(s)$ with $a \notin w_0$. If only finitely many $\alpha_j$ lie in $I$, let $k$ be the index after the last one (or $k = 0$ if none) and let $w_0 \in I^*$ be the visible subsequence of $\alpha_1 \cdots \alpha_k$; then $s \Rightarrow_{w_0} s_k \Uparrow$, so $w_0 \in \mathrm{diverg}(s) \subseteq \mathrm{ct}(s)$ with $a \notin w_0$.
  In either case $s \not\models \mathit{liveness}(a)$.
- *($\Rightarrow$, contrapositive):* Suppose $s$ has a complete trace $w_0 \in \mathrm{ct}(s)$ not containing $a$.
  - If $w_0 \in \mathrm{deadlocks}(s)$: $s \Rightarrow_{w_0} s' \not\to$ with $w_0 \in I^*$; under $\tau_I$ and $\lambda^{f_1}$ every visible step in $w_0$ becomes $\tau$ and $s'$ remains deadlocked, giving $\epsilon \in \mathrm{deadlocks}(t(s))$.
  - If $w_0 \in \mathrm{diverg}(s)$: $s \Rightarrow_{w_0} s' \Uparrow$ with $w_0 \in I^*$; under $\tau_I$ and $\lambda^{f_1}$ we get $t(s) \Rightarrow_\epsilon t' \Uparrow$, hence $\epsilon \in \mathrm{diverg}(t(s))$ (and in fact $t(s) \Uparrow$).
  - If $w_0 = b_1 b_2 \cdots \in \mathrm{inf}(s)$ with all $b_j \in I$: $s \Rightarrow_{b_1} s_1 \Rightarrow_{b_2} s_2 \cdots$. Each segment $s_{j-1} \Rightarrow_{b_j} s_j$ contains at least one $b_j$-transition (mapped to $\tau$ by $\tau_I$) and otherwise only $\tau$-transitions (preserved by $\tau_I$). Concatenating them yields an infinite $\tau$-sequence from $t(s)$, so $\epsilon \in \mathrm{diverg}(t(s))$.
  In all cases $t(s) \not\models \mathit{liveness}(d)$ by (3). $\square$

**Lemma 2 (Exact equivalence for $C[\,\cdot\,]$).** For every $s \in \mathbb{P}$,
$$C[s] \models \mathit{liveness}(G) \iff s \models \mathit{liveness}(a).$$

*Proof.* By Lemma 1(1), every transition of $t(s)$ has label in $\{\tau, d\}$, while $r_{\sigma d}$ has only transitions $v_{i-1} \xrightarrow{c_i} v_i$ ($1 \le i \le n$, with $c_i \neq d$) and $v_n \xrightarrow{d} v_{n+1}$, and no $\tau$-transitions. Since $u(s) = t(s) \|_{\{d\}} r_{\sigma d}$ synchronizes on $\{d\}$, the reachable states of $u(s)$ have the form $(t', v_i)$ with $0 \le i \le n + 1$, and their transitions are **exclusively**:
1. $(t', v_i) \xrightarrow{\tau} (t'', v_i)$ whenever $t' \xrightarrow{\tau} t''$;
2. $(t', v_{i-1}) \xrightarrow{c_i} (t', v_i)$ for $1 \le i \le n$;
3. $(t', v_n) \xrightarrow{d} (t'', v_{n+1})$ whenever $t' \xrightarrow{d} t''$.

In particular, every visible transition strictly increases $i \in \{0, \dots, n+1\}$, so $\mathrm{inf}(u(s)) = \emptyset$; rule (3) can fire only once (from $i = n$ to $i = n+1$), and any path reaching $i = n+1$ has visible trace exactly $\sigma d$; any path remaining in $i \le n$ uses only rules (1) and (2), so its $t(s)$-component performs only $\tau$-transitions.

Also, because $\lambda^{f_2}$ preserves $\tau$ and relabels every visible action by $f_2$, we have $\mathrm{ct}(C[s]) = \{f_2(\pi') \mid \pi' \in \mathrm{ct}(u(s))\}$.

- *($\Leftarrow$):* Assume $s \models \mathit{liveness}(a)$, so by Lemma 1(2)–(3), $\epsilon \notin \mathrm{deadlocks}(t(s)) \cup \mathrm{diverg}(t(s))$. Take any $\pi = f_2(\pi') \in \mathrm{ct}(C[s])$ with $\pi' \in \mathrm{ct}(u(s))$. Since $\mathrm{inf}(u(s)) = \emptyset$, either $\pi' \in \mathrm{deadlocks}(u(s))$ or $\pi' \in \mathrm{diverg}(u(s))$.
  - If $\pi' \in \mathrm{deadlocks}(u(s))$, there is a path from $(t(s), v_0)$ to some deadlocked state $(t', v_i)$. We cannot have $i < n$ (rule (2) enables $c_{i+1}$). We cannot have $i = n$: then all $t(s)$-steps on the path were $\tau$-steps so $t(s) \Rightarrow_\epsilon t'$, while $(t', v_n) \not\to$ forbids both rule (1) and rule (3), giving $t' \not\to$ and hence $\epsilon \in \mathrm{deadlocks}(t(s))$, a contradiction. Thus $i = n+1$, so $\pi' = \sigma d$ and $\pi = f_2(\sigma d) = \sigma a \in G$.
  - If $\pi' \in \mathrm{diverg}(u(s))$, there is a path from $(t(s), v_0)$ to some $(t', v_i)$ followed by an infinite $\tau$-sequence $(t', v_i) \xrightarrow{\tau} (t_1, v_i) \xrightarrow{\tau} \cdots$. We cannot have $i \le n$: then all $t(s)$-steps on the prefix path and in the infinite tail are $\tau$-steps, giving $t(s) \Rightarrow_\epsilon t' \Uparrow$ and hence $\epsilon \in \mathrm{diverg}(t(s))$, a contradiction. Thus $i = n+1$, so $\pi' = \sigma d$ and $\pi = f_2(\sigma d) = \sigma a \in G$.
  In every case $\pi = \sigma a$ has prefix $\sigma a \in G$, so $C[s] \models \mathit{liveness}(G)$.

- *($\Rightarrow$, contrapositive):* Assume $s \not\models \mathit{liveness}(a)$. By Lemma 1(2)–(3), either $\epsilon \in \mathrm{deadlocks}(t(s))$ or $\epsilon \in \mathrm{diverg}(t(s))$.
  - If $\epsilon \in \mathrm{deadlocks}(t(s))$, pick $t'$ with $t(s) \Rightarrow_\epsilon t' \not\to$. Using rule (2) $n$ times and then rule (1) along $t(s) \Rightarrow_\epsilon t'$ gives $(t(s), v_0) \Rightarrow_\sigma (t', v_n)$. Since $t'$ has neither $\tau$- nor $d$-transitions, $(t', v_n) \not\to$ (neither (1), (2), nor (3) applies). Thus $\sigma \in \mathrm{deadlocks}(u(s)) \subseteq \mathrm{ct}(u(s))$.
  - If $\epsilon \in \mathrm{diverg}(t(s))$, pick $t'$ with $t(s) \Rightarrow_\epsilon t' \Uparrow$. Using rule (2) $n$ times and then rule (1) along $t(s) \Rightarrow_\epsilon t'$ and the infinite $\tau$-path from $t'$ yields $\sigma \in \mathrm{diverg}(u(s)) \subseteq \mathrm{ct}(u(s))$.
  In either case $f_2(\sigma) = \sigma \in \mathrm{ct}(C[s])$. Because no prefix $\rho \le \sigma$ belongs to $G$, we conclude $C[s] \not\models \mathit{liveness}(G)$. $\square$

### Step 2: Reduction from $\mathit{liveness}(a)$ to any liveness property $\mathit{liveness}(G')$

*(This is `Theorem {canonical liveness}` of `arXiv:1007.5491v2`, proved inline for completeness.)*

Let $G' \subseteq \mathrm{Act}^*$ be any liveness property, and let $p, q \in \mathbb{P}$ with $p \sqsubseteq q$ and $p \models \mathit{liveness}(G')$.
- If $\epsilon \in G'$, then $q \models \mathit{liveness}(G')$ trivially (every word in $\mathrm{Act}^\omega$ has prefix $\epsilon$).
- If $G' = \emptyset$, then $\mathrm{ct}(p) = \emptyset$, impossible since every state in an LTS has at least one complete trace (either it reaches a deadlock in finitely many steps, or by Dependent Choice it admits an infinite transition sequence yielding a trace in $\mathrm{inf}(p) \cup \mathrm{diverg}(p)$).
- Otherwise $\epsilon \notin G'$ and $G' \neq \emptyset$. Choose any $e \in \mathrm{Act} \setminus \{a\}$ (exists since $\mathrm{Act}$ is infinite), and define the state operator interface $m' = (\mathrm{Act}^*, \mathrm{act}', \mathrm{eff}')$ by
  $$\mathrm{eff}'(\rho, x) := \rho x, \qquad \mathrm{act}'(\rho, x) := \begin{cases} a & \text{if } \rho x \text{ has a prefix in } G', \\ e & \text{otherwise.} \end{cases}$$
  For every $s \in \mathbb{P}$, the operator $\lambda^{m'}_\epsilon$ preserves $\tau$-transitions, deadlocks, and divergences, and maps each trace $w = x_1 x_2 \cdots \in \mathrm{ct}(s)$ to the trace $w' = y_1 y_2 \cdots$ with $y_k = \mathrm{act}'(x_1 \cdots x_{k-1}, x_k)$ (preserving finiteness/infiniteness and deadlock/divergence status). Since $\epsilon \notin G'$, $w$ has a prefix in $G'$ iff some nonempty prefix $x_1 \cdots x_k$ ($k \ge 1$) has a prefix in $G'$, iff $y_k = a$ for some $k \ge 1$, iff $w'$ contains $a$. Therefore,
  $$\lambda^{m'}_\epsilon(s) \models \mathit{liveness}(a) \iff s \models \mathit{liveness}(G') \qquad (\forall s \in \mathbb{P}).$$

### Step 3: Conclusion

Since $\sqsubseteq$ is a precongruence for $\mathcal{O}$ and respects $\mathit{liveness}(G)$, combining Steps 1 and 2 yields:
$$\begin{aligned}
p \models \mathit{liveness}(G')
&\iff \lambda^{m'}_\epsilon(p) \models \mathit{liveness}(a)
&&\text{(Step 2)} \\
&\iff C[\lambda^{m'}_\epsilon(p)] \models \mathit{liveness}(G)
&&\text{(Lemma 2)} \\
&\implies C[\lambda^{m'}_\epsilon(q)] \models \mathit{liveness}(G)
&&\text{($p \sqsubseteq q$, precongruence, respects $\mathit{liveness}(G)$)} \\
&\iff \lambda^{m'}_\epsilon(q) \models \mathit{liveness}(a)
&&\text{(Lemma 2)} \\
&\iff q \models \mathit{liveness}(G').
&&\text{(Step 2)}
\end{aligned}$$
Thus $\sqsubseteq$ respects every liveness property $\mathit{liveness}(G')$. $\square$

## 3. Independent Verification Receipt

`verify.py` (pure Python stdlib, zero floats, zero `/`, `//`, `%`, `**`, `<<`, `>>`, `&`, `|`, `^`, `~`, AST self-audited) implements exact LTS semantics for $\tau_I$, $\|_{\{d\}}$, $\lambda^f$, $\lambda^{m'}_\epsilon$, $\mathrm{deadlocks}$, $\mathrm{diverg}$ (exact $\tau$-cycle reachability), $\mathrm{inf}$ (exact visible-edge cycle reachability), and $\mathit{liveness}(G)$ checking, and verifies:
1. Counterexample confirmation showing the commented-out draft context $(\tau_I(s) \|_\emptyset r_\sigma) \|_{\mathrm{Act}} r_{\sigma a}$ fails on $G = \{aa\}$ and $s = a \cdot \mathrm{DIV}$ ($s \models \mathit{liveness}(a)$ while $a \in \mathrm{diverg}$ of the draft context, with no prefix in $\{aa\}$).
2. Exact biconditional $C[s] \models \mathit{liveness}(G) \iff s \models \mathit{liveness}(a)$ across 16 diverse finite LTS processes (deadlock, $\mathrm{DIV}$, $a \cdot 0$, $a \cdot \mathrm{DIV}$, $b \cdot a \cdot 0$, $d \cdot 0$, $a \cdot 0 + b \cdot 0$, $a \cdot 0 + \mathrm{DIV}$, $b \cdot \mathrm{DIV}$, $b \cdot a \cdot \mathrm{DIV}$, $b^\omega$, $a \cdot b^\omega$, $b \cdot (a \cdot 0 + b \cdot 0)$, $d \cdot a \cdot 0$, $c \cdot a \cdot d \cdot 0$, $\tau \cdot a \cdot 0$) and 8 nontrivial target sets $G$ (including $\{a\}$, $\{a,b\}$, $\{aa\}$, $\{aaa\}$, $\{ba, aba\}$, $\{ab, ba\}$, $\{aba, bb\}$, $\{ac, bca, aab\}$): $16 \times 8 = 128$ pairs.
3. Exact biconditional $\lambda^{m'}_\epsilon(s) \models \mathit{liveness}(a) \iff s \models \mathit{liveness}(G')$ (finite-horizon history truncation exact for the finite sets $G'$ tested) across all 16 processes and 6 target sets $G'$ (including non-prefix-free $\{a, ab\}$, $\{ab, ba, aa\}$, $\{b, aa\}$, $\{a\}$, $\{ba\}$, $\{c, ab\}$): $16 \times 6 = 96$ pairs.
