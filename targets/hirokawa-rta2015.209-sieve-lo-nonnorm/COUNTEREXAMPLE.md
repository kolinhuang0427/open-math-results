# Counterexample: Leftmost-Outermost Is Not Normalizing for the Sieve-of-Eratosthenes TRS

This note answers the explicitly stated open question in Nao Hirokawa, Aart Middeldorp, and Georg Moser, *"Leftmost Outermost Revisited"*, *RTA 2015*, *LIPIcs* **36**:209–222 (`doi:10.4230/LIPIcs.RTA.2015.209`), §1, p. 210, in the **negative**:

> **Question (p. 210).** Is the leftmost-outermost strategy normalizing for the 8-rule sieve-of-Eratosthenes term rewrite system $\mathcal{R}_{\mathrm{sieve}}$?

**Answer: NO.**

---

## 1. Exact System and Definitions (from §1–§2, pp. 209–211)

The signature $\mathcal{F}$ consists of constructors $\{0, \mathsf{nil}\}$ (arity $0$), $\{\mathsf{s}\}$ (arity $1$), $\{:\}$ (arity $2$, written infix, right-associative), and defined symbols $\{\mathsf{primes}, \mathsf{sieve}, \mathsf{from}\}$ (arity $1$), $\{\mathsf{take}\}$ (arity $2$), $\{\mathsf{filter}\}$ (arity $3$). The term rewrite system $\mathcal{R}_{\mathrm{sieve}}$ consists of the eight rules:
$$\begin{aligned}
(r_1)\quad \mathsf{primes}(n) &\to \mathsf{take}(n, \mathsf{sieve}(\mathsf{from}(\mathsf{s}(\mathsf{s}(0))))) \\
(r_2)\quad \mathsf{sieve}(0 : y) &\to \mathsf{sieve}(y) \\
(r_3)\quad \mathsf{sieve}(\mathsf{s}(x) : y) &\to \mathsf{s}(x) : \mathsf{sieve}(\mathsf{filter}(x, y, x)) \\
(r_4)\quad \mathsf{from}(x) &\to x : \mathsf{from}(\mathsf{s}(x)) \\
(r_5)\quad \mathsf{filter}(0, y : z, w) &\to 0 : \mathsf{filter}(w, z, w) \\
(r_6)\quad \mathsf{filter}(\mathsf{s}(x), y : z, w) &\to y : \mathsf{filter}(x, z, w) \\
(r_7)\quad \mathsf{take}(0, y) &\to \mathsf{nil} \\
(r_8)\quad \mathsf{take}(\mathsf{s}(n), x : y) &\to x : \mathsf{take}(n, y).
\end{aligned}$$

Notice that $\mathcal{R}_{\mathrm{sieve}}$ is **orthogonal** (left-linear and critical-pair-free): every defined symbol heads rules with pairwise non-unifiable patterns, and no proper non-variable subterm of any left-hand side is headed by a defined symbol. In particular, $\mathcal{R}_{\mathrm{sieve}}$ is confluent, so every term has at most one normal form.

Following Definitions 1–2 (p. 211), positions are finite strings of positive integers (with $\varepsilon$ the root, and concatenation written by juxtaposition or dots). For positions $p, q$:
- $p <_{\mathrm{l}} q$ iff $p = u i p'$ and $q = u j q'$ for some position $u$ and integers $i < j$;
- $p <_{\mathrm{lo}} q$ iff either $p <_{\mathrm{l}} q$ or $p$ is a strict prefix of $q$ ($p < q$).

For a term $t$ that is not in normal form, $\mathsf{lo}(t)$ is the unique $<_{\mathrm{lo}}$-least redex position in $t$, and $t \xrightarrow{\mathsf{lo}} u$ denotes $t \to_{\mathsf{lo}(t)} u$. A strategy $\mathcal{S}$ is *normalizing* for $\mathcal{R}$ if for every term $t$ that possesses a normal form, every (here, the unique) $\mathcal{S}$-reduction sequence starting from $t$ terminates in a normal form.

*(Remark on left-normality, Definition 3, p. 211.)* The non-left-normal rules of $\mathcal{R}_{\mathrm{sieve}}$ are precisely $(r_6)$ ($\mathsf{filter}\,\mathsf{s}\,x\,{:}\,y\,z\,w$, where $x$ precedes $:$) and $(r_8)$ ($\mathsf{take}\,\mathsf{s}\,n\,{:}\,x\,y$, where $n$ precedes $:$).

---

## 2. Main Counterexample (9 Nodes, Ground)

Define the ground term (size $9$, counting function-symbol occurrences):
$$t_0 \;:=\; \mathsf{take}\bigl(\mathsf{s}(0),\; \mathsf{take}(\mathsf{s}(\mathsf{from}(0)),\; \mathsf{from}(0))\bigr).$$

### Theorem 1 (Normalization failure)
1. $t_0$ has the unique normal form $0 : \mathsf{nil}$ in $\mathcal{R}_{\mathrm{sieve}}$.
2. The unique leftmost-outermost reduction sequence starting from $t_0$ is infinite.

**Proof.**

**(1) Existence and uniqueness of normal form.** We exhibit a 4-step $\mathcal{R}_{\mathrm{sieve}}$-reduction to a constructor term (hence normal form):
$$\begin{aligned}
t_0 &= \mathsf{take}\bigl(\mathsf{s}(0),\; \mathsf{take}(\mathsf{s}(\mathsf{from}(0)),\; \mathsf{from}(0))\bigr) \\
&\xrightarrow{(r_4),\, 2.2} \mathsf{take}\bigl(\mathsf{s}(0),\; \mathsf{take}(\mathsf{s}(\mathsf{from}(0)),\; 0 : \mathsf{from}(\mathsf{s}(0)))\bigr) \\
&\xrightarrow{(r_8),\, 2} \mathsf{take}\bigl(\mathsf{s}(0),\; 0 : \mathsf{take}(\mathsf{from}(0),\; \mathsf{from}(\mathsf{s}(0)))\bigr) \\
&\xrightarrow{(r_8),\, \varepsilon} 0 : \mathsf{take}\bigl(0,\; \mathsf{take}(\mathsf{from}(0),\; \mathsf{from}(\mathsf{s}(0)))\bigr) \\
&\xrightarrow{(r_7),\, 2} 0 : \mathsf{nil}.
\end{aligned}$$
Since $0 : \mathsf{nil}$ contains only constructors, it is in normal form. By orthogonality (confluence), $0 : \mathsf{nil}$ is the unique normal form of $t_0$.

**(2) Divergence of leftmost-outermost reduction.** Define the sequence of ground terms $(u_k)_{k \ge 0}$ and $(t_k)_{k \ge 0}$ inductively by:
$$\begin{aligned}
u_0 &:= \mathsf{from}(0), & u_{k+1} &:= u_k\bigl[\mathsf{s}^k(0) : \mathsf{from}(\mathsf{s}^{k+1}(0))\bigr]_{2^k}, \\
t_k &:= \mathsf{take}\bigl(\mathsf{s}(0),\; \mathsf{take}(\mathsf{s}(u_k),\; \mathsf{from}(0))\bigr).
\end{aligned}$$
Explicitly, $u_k = 0 : \mathsf{s}(0) : \cdots : \mathsf{s}^{k-1}(0) : \mathsf{from}(\mathsf{s}^k(0))$ (with right-associated `$:$`), so $u_k$ contains the unique redex $\mathsf{from}(\mathsf{s}^k(0))$ at position $2^k$ (the string of $k$ twos; $2^0 = \varepsilon$), and all other subterms of $u_k$ are constructor-headed with no defined symbols outside position $2^k$.

We verify by induction on $k \ge 0$ that $\mathsf{Red}(t_k) = \{2112^k,\, 22\}$:
- At $\varepsilon$: root is $\mathsf{take}$, argument $2$ is headed by $\mathsf{take} \notin \{:\}$, so $\varepsilon$ is not a redex (rules $(r_7),(r_8)$ fail).
- At $1$ and $11$: term is $\mathsf{s}(0)$ and $0$, constructor-headed, no redexes.
- At $2$: root is $\mathsf{take}$, argument $1$ is $\mathsf{s}(u_k)$ (not $0$), argument $2$ is $\mathsf{from}(0)$ (not headed by `$:$`), so $2$ is not a redex.
- At $21$: term is $\mathsf{s}(u_k)$, constructor-headed.
- Inside $211$ (which holds $u_k$): every position except $2^k$ is headed by a constructor ($:$, $\mathsf{s}$, or $0$), while position $2112^k$ holds $\mathsf{from}(\mathsf{s}^k(0))$, which matches $(r_4)$ with $x \mapsto \mathsf{s}^k(0)$. Hence the only redex inside $21$ is at $2112^k$.
- At $22$: term is $\mathsf{from}(0)$, matching $(r_4)$ with $x \mapsto 0$. Its proper subterm $221 = 0$ is a constructor.
- No other positions exist in $t_k$.

Comparing the two redex positions $2112^k$ and $22$ under $<_{\mathrm{lo}}$: they share prefix $2$ and diverge at their second coordinate with $1 < 2$, so $2112^k <_{\mathrm{l}} 22$, hence $2112^k <_{\mathrm{lo}} 22$. Therefore
$$\mathsf{lo}(t_k) = 2112^k \qquad \text{for every } k \ge 0.$$
Contracting $(r_4)$ at $2112^k$ replaces $\mathsf{from}(\mathsf{s}^k(0))$ with $\mathsf{s}^k(0) : \mathsf{from}(\mathsf{s}^{k+1}(0))$, transforming $u_k$ into $u_{k+1}$ and hence $t_k$ into $t_{k+1}$. Thus $t_0 \xrightarrow{\mathsf{lo}} t_1 \xrightarrow{\mathsf{lo}} t_2 \xrightarrow{\mathsf{lo}} \cdots$ is an infinite leftmost-outermost reduction sequence. $\blacksquare$

*(Note: the parameter $n$ in the outer $\mathsf{s}(n)$ must be $0$ for $(r_7)$ to erase the inner $\mathsf{take}$ and yield a normal form; the first occurrence of $0$ inside $\mathsf{from}(0)$ (at position $2111$) may be replaced by an arbitrary term or variable, whereas the second occurrence (at position $221$) may be replaced by any normalizing term—in particular, any constructor term or variable—since replacing position $221$ by a non-normalizing term such as $\mathsf{from}(0)$ yields $\mathsf{from}(0):\mathsf{nil}$, which has no normal form.)*

---

## 3. Bounded Ground Minimality Check

While Theorem 1 already completely refutes leftmost-outermost normalization for $\mathcal{R}_{\mathrm{sieve}}$, we also check small ground terms exhaustively in `verify.py`: over the full signature $\{0, \mathsf{nil}, \mathsf{s}, :, \mathsf{from}, \mathsf{take}, \mathsf{filter}, \mathsf{sieve}, \mathsf{primes}\}$, none of the $282$ ground terms of size $\le 4$ (counting function-symbol occurrences) has a normal form while failing to normalize under $\xrightarrow{\mathsf{lo}}$ (within $40$ $\mathsf{lo}$-steps / $30$-node BFS; $166$ diverge under $\mathsf{lo}$, and none reaches a normal form in the BFS bound). The two size-$8$ boundary terms $\mathsf{take}(\mathsf{s}(0), \mathsf{sieve}(0 : \mathsf{from}(0)))$ and $\mathsf{filter}(0, \mathsf{take}(\mathsf{s}(0), \mathsf{from}(0)), 0)$ also normalize under $\xrightarrow{\mathsf{lo}}$.

---

## 4. Remark: Second Non-Left-Normal Rule ($\mathsf{filter}_s$)

The exact same failure occurs for the other non-left-normal rule $(r_6)$ ($\mathsf{filter}(\mathsf{s}(x), y : z, w) \to y : \mathsf{filter}(x, z, w)$), via the 10-node ground term
$$t'_0 \;:=\; \mathsf{take}\bigl(\mathsf{s}(0),\; \mathsf{filter}(\mathsf{s}(\mathsf{from}(0)),\; \mathsf{from}(0),\; 0)\bigr),$$
which normalizes in $4$ steps to $0 : \mathsf{nil}$ ($2.2$ by $(r_4)$, $2$ by $(r_6)$, $\varepsilon$ by $(r_8)$, $2$ by $(r_7)$), yet diverges under $\mathsf{lo}$ by contracting $\mathsf{from}(\mathsf{s}^k(0))$ at position $2112^k$ for every $k \ge 0$.

---

## 5. Verification Summary

`verify.py` (pure integer/tuple stdlib Python, zero floats, zero divisions, AST-clean) verifies:
1. **Orthogonality** of $\mathcal{R}_{\mathrm{sieve}}$ (left-linearity and zero overlaps between all 64 ordered rule pairs at all non-variable positions).
2. **Non-left-normality** classification under Definition 3 (precisely $(r_6)$ and $(r_8)$ fail left-normality).
3. **Normalizing 4-step reduction** from $t_0$ to the normal form $0 : \mathsf{nil}$, checking exact rule matching and substitution at each step.
4. **Leftmost-outermost divergence** on $t_0$ for $k = 0, \dots, 30$: explicitly enumerates **all** redex positions in $t_k$, checks $\mathsf{Red}(t_k) = \{2112^k, 22\}$, confirms $2112^k <_{\mathrm{lo}} 22$ by Definition 1, contracts $\mathsf{lo}(t_k)$, and checks exact equality with $t_{k+1}$.
5. **Same checks on $t'_0$** ($\mathsf{filter}_s$ variant, $k = 0, \dots, 30$) and a **positive sanity check** that $\mathsf{primes}(\mathsf{s}(0))$ normalizes under $\mathsf{lo}$ to $\mathsf{s}(\mathsf{s}(0)) : \mathsf{nil}$ (and $\mathsf{primes}(\mathsf{s}(\mathsf{s}(0)))$ to $\mathsf{s}(\mathsf{s}(0)) : \mathsf{s}(\mathsf{s}(\mathsf{s}(0))) : \mathsf{nil}$).
6. **Exhaustive bounded minimality check** over all $282$ ground terms of size $\le 4$ over $\{0, \mathsf{nil}, \mathsf{s}, :, \mathsf{from}, \mathsf{take}, \mathsf{filter}, \mathsf{sieve}, \mathsf{primes}\}$ (plus two size-$8$ boundary terms $\mathsf{take}(\mathsf{s}(0), \mathsf{sieve}(0 : \mathsf{from}(0)))$ and $\mathsf{filter}(0, \mathsf{take}(\mathsf{s}(0), \mathsf{from}(0)), 0)$): $0$ counterexamples found (within 40 $\mathsf{lo}$-steps / 30-node BFS).
