# Counterexample: Zero, One, and Two Unfoldings (and Every Fixed Finite Unfolding Bound) Do Not Suffice for Starred Global Types

**Source:** G. Castagna, M. Dezani-Ciancaglini, and L. Padovani, *"On Global Types and Multi-Party Sessions"*, *Logical Methods in Computer Science* **8**(1:24):1–45, 2012 (`doi:10.2168/LMCS-8(1:24)2012`, `arXiv:1203.0780`), Section 5.3 (p. 20) and Appendix C (p. 43).

*(Notation correspondence with the published PDF: we write $\Delta$ for the session environment, $\le$ for trace-based subtyping/implementation, $\mathsf{tr}$ for traces, $(\cdot)^\circ$ for permutation closure, $\boxplus$ for external choice, $\mu$ for recursion, and $p:T$ for role typing, matching the notation of Definitions 2.1–2.2, 3.1–3.4, 4.1–4.2, and 5.1–5.2 and Tables 1–4 of LMCS **8**(1:24)2012.)*

## 1. Conjecture Statement

In Section 5.3 (p. 20), Castagna, Dezani-Ciancaglini, and Padovani write:

> "However, we conjecture that even in the presence of infinitely many traces one may always resort to the finite case by considering only zero, one, and two unfoldings of starred global types. To give a rough idea of the intuition supporting this conjecture consider the global type $\mathcal{G}^* \wedge \mathcal{G}'$: its projectability requires the projectability of $\mathcal{G}'$ (since $\mathcal{G}$ can be iterated zero times), of $\mathcal{G} \wedge \mathcal{G}'$ (since $\mathcal{G}$ can occur only once) and of $\mathcal{G}; \mathcal{G}$ (since the number of occurrences of $\mathcal{G}$ is unbounded). It is enough to require also that either $\mathcal{G}; (\mathcal{G} \wedge \mathcal{G}')$ or $(\mathcal{G} \wedge \mathcal{G}'); \mathcal{G}$ can be projected, since then the projectability of either $\mathcal{G}^n; (\mathcal{G} \wedge \mathcal{G}')$ or $(\mathcal{G} \wedge \mathcal{G}'); \mathcal{G}^n$ for an arbitrary $n$ follows (see Appendix C)."

There are two readings of this passage:
1. **Sentence 1 (main bounded-unfolding conjecture):** replacing each starred subterm $\mathcal{G}^*$ by the **combined finite disjunction** $\mathsf{skip} \vee \mathcal{G} \vee \mathcal{G};\mathcal{G}$ (or more generally $\bigvee_{h=0}^{K} \mathcal{G}^h$ for a fixed finite bound $K \ge 0$) preserves projectability.
2. **Sentences 2–3 (separate-conjuncts sufficiency claim):** projectability of $\mathcal{G}'$, $\mathcal{G} \wedge \mathcal{G}'$, $\mathcal{G};\mathcal{G}$, and $\mathcal{G};(\mathcal{G}\wedge\mathcal{G}')$ (or $(\mathcal{G}\wedge\mathcal{G}');\mathcal{G}$) individually implies projectability of $\mathcal{G}^* \wedge \mathcal{G}'$.

We **disprove both readings unconditionally** — for well-formed global types (Definition 4.2, p. 15), even when $\mathcal{G}^*$ itself is projectable, and for **semantic** projectability (existence of any live session $\Delta$ satisfying $\Delta \le \mathcal{G}$, Definitions 3.3 and 4.1, pp. 11–14) as well as algorithmic projectability (Table 4 and Theorem 5.1, pp. 19–20):
- **Family $\mathcal{G}_{K+1}$ ($K \ge 0$), specifically $\mathcal{G}_3$ ($K = 2$):** refutes **Sentence 1** for $0, 1, 2$ unfoldings — and indeed for **every** fixed finite unfolding bound $K \ge 0$ — and simultaneously refutes Sentences 2–3.
- **Base case $\mathcal{G}_0 := \mathcal{G}_1$ ($K = 0$):** additionally shows that Sentences 2–3 fail even when $\mathcal{H}^n;(\mathcal{H}\wedge\mathcal{G}'_1)$ is algorithmically projectable for **every** $n \ge 0$. (Note that $\mathcal{G}_0^{\le 1} = ((\mathsf{skip} \vee \mathcal{H})\wedge\mathcal{G}'_1);\mathcal{G}_{\mathrm{env}}$ is already unprojectable, so $\mathcal{G}_0$ alone does not refute Sentence 1; $\mathcal{G}_3$ is needed to refute Sentence 1.)

*(Explicit non-claim: The separate $\wedge$-elimination rewriting conjecture in Appendix C, p. 43, which retains the disjunction $\vee\,\mathcal{G}'$ alongside $\mathcal{G}^*$, is **not** refuted by $\mathcal{G}_3$ or $\mathcal{G}_0$, since both types and their Appendix C rewrites are unprojectable.)*

## 2. Counterexample Family $\mathcal{G}_{K+1}$ ($K \ge 0$)

Use three roles $\{\mathtt{a}, \mathtt{b}, \mathtt{c}\}$ and four message labels $\{1, 2, 3, z\}$. Define:
$$
\begin{aligned}
\mathcal{H} &:= (\mathtt{a}\!\to\!\mathtt{b}\!:\!1);\,(\mathtt{b}\!\to\!\mathtt{a}\!:\!2), \\
\mathcal{G}_{\mathrm{env}} &:= (\mathtt{a}\!\to\!\mathtt{b}\!:\!z);\,(\{\mathtt{a},\mathtt{b}\}\!\to\!\mathtt{c}\!:\!z),
\end{aligned}
$$
and for each integer $K \ge 0$ (writing $\mathcal{H}^0 := \mathsf{skip}$ and $\mathcal{H}^{r} := \mathcal{H};\dots;\mathcal{H}$ with $r$ copies):
$$
\begin{aligned}
\mathcal{G}'_{K+1} &:= \bigl(\mathcal{H}^K;\,(\mathtt{a}\!\to\!\mathtt{b}\!:\!1)\bigr) \vee (\mathtt{a}\!\to\!\mathtt{c}\!:\!2;\,\mathtt{c}\!\to\!\mathtt{a}\!:\!3), \\
\mathcal{G}_{K+1} &:= (\mathcal{H}^* \wedge \mathcal{G}'_{K+1});\,\mathcal{G}_{\mathrm{env}}, \\
\mathcal{G}_{K+1}^{\le K} &:= \Bigl(\Bigl(\bigvee_{h=0}^{K} \mathcal{H}^h\Bigr) \wedge \mathcal{G}'_{K+1}\Bigr);\,\mathcal{G}_{\mathrm{env}}.
\end{aligned}
$$
Write $\mathcal{G}_0 := \mathcal{G}_1$ ($K = 0$) and focus on $\mathcal{G}_3$ ($K = 2$) for the $0/1/2$-unfolding conjecture. Equivalently, we consider $\mathcal{H}^* \wedge \mathcal{G}'_{K+1}$ under the continuation environment
$$
\Delta_{\mathrm{env}} = \{\,\mathtt{a} : \mathtt{b}!z.\mathtt{c}!z.\mathsf{end},\;\; \mathtt{b} : \mathtt{a}?z.\mathtt{c}!z.\mathsf{end},\;\; \mathtt{c} : \{\mathtt{a},\mathtt{b}\}?z.\mathsf{end}\,\},
$$
which is the unique algorithmic projection of $\mathcal{G}_{\mathrm{env}}$ from $\Delta_\emptyset = \{\mathtt{a}:\mathsf{end}, \mathtt{b}:\mathsf{end}, \mathtt{c}:\mathsf{end}\}$.

## 3. Well-Formedness of $\mathcal{G}_{K+1}$ (Definition 4.2, p. 15)

Recall Definition 4.2 (p. 15): a trace language $L$ is *well formed* if $u \cdot (\vec{p}\!\to\!q:v) \cdot (\vec{p}'\!\to\!q':v') \cdot w \in L$ implies either $q \in \vec{p}' \cup \{q'\}$ or $u \cdot (\vec{p}'\!\to\!q':v') \cdot (\vec{p}\!\to\!q:v) \cdot w \in L$.

Let $M_{K+1}$ be the $(4K+12)$-state trim **NFA** recognizing $\mathsf{tr}(\mathcal{G}_{K+1})$, tracking `(h, g, e)` where:
- `h ∈ {0, 1}` is the position in $\mathcal{H}^*$ (`0` between iterations, `1` after $\mathtt{a}\!\to\!\mathtt{b}\!:\!1$),
- `g` tracks the position in $\mathcal{G}'_{K+1}$ (`s0` start; left branch `l_1, ..., l_{2K}, ld` of length $2K+1$; right branch `m2, d2` of length $2$),
- `e ∈ {0, 1, 2}` is the position in $\mathcal{G}_{\mathrm{env}}$ (`0` before $\mathcal{G}_{\mathrm{env}}$; transitions to `1` on $\mathtt{a}\!\to\!\mathtt{b}\!:\!z$ iff `h = 0` and `g ∈ {ld, d2}`).

*(Specifically, `trans_g0` for $K = 0$ is a 12-state trim NFA with one nondeterministic branch on $\mathtt{a}\!\to\!\mathtt{b}\!:\!1$ from `(0, s0, 0)`, and `trans_g3` for $K = 2$ is a 20-state trim NFA; their powerset determinizations are 12-state and 20-state trim DFAs respectively. The NFA diamond property directly implies Definition 4.2.)*

Every consecutive pair $s \xrightarrow{\alpha} s_1 \xrightarrow{\beta} s_2$ satisfies either $\mathsf{recv}(\alpha) \in \mathsf{senders}(\beta) \cup \{\mathsf{recv}(\beta)\}$ or the commuting diamond $s \xrightarrow{\beta} s_1' \xrightarrow{\alpha} s_2$:
- Within $\mathcal{H}$ and $\mathcal{H}^K;(\mathtt{a}\!\to\!\mathtt{b}\!:\!1)$: consecutive receivers alternate between $\mathtt{b}$ and $\mathtt{a}$, both in $\{\mathtt{a}, \mathtt{b}\}$.
- Within $(\mathtt{a}\!\to\!\mathtt{c}\!:\!2;\,\mathtt{c}\!\to\!\mathtt{a}\!:\!3)$: $\mathsf{recv}(\mathtt{a}\!\to\!\mathtt{c}\!:\!2) = \mathtt{c} \in \{\mathtt{c}, \mathtt{a}\}$.
- Between $\mathcal{H}^*$ and $\mathcal{G}'_{K+1}$: both interleaving orders occur in the shuffle.
- Into $\mathcal{G}_{\mathrm{env}}$ ($\mathtt{a}\!\to\!\mathtt{b}\!:\!z$): since `h = 0` and `g ∈ {ld, d2}`, the preceding receiver is $\mathtt{a}$ or $\mathtt{b}$, both in $\{\mathtt{a}, \mathtt{b}\}$.
- Within $\mathcal{G}_{\mathrm{env}}$: $\mathsf{recv}(\mathtt{a}\!\to\!\mathtt{b}\!:\!z) = \mathtt{b} \in \{\mathtt{a}, \mathtt{b}, \mathtt{c}\}$.

Hence $\mathcal{G}_{K+1}$ is well-formed for every $K \ge 0$ (verified exhaustively on both the trim NFA and determinized trim DFA for $K = 0$ and $K = 2$ in `verify.py`).

## 4. Combined Finite Unfolding $\mathcal{G}_{K+1}^{\le K}$ (and All Separate Unfoldings) Are Projectable

Define the nested finite unfolding $\mathcal{U}_0 := \mathsf{skip}$, $\mathcal{U}_r := \mathsf{skip} \vee (\mathcal{H};\mathcal{U}_{r-1})$ ($r \ge 1$), so $\mathsf{tr}(\mathcal{U}_K) = \bigcup_{h=0}^{K} \mathsf{tr}(\mathcal{H}^h)$. Let $\ell_{K} := \mathcal{H}^K;\,(\mathtt{a}\!\to\!\mathtt{b}\!:\!1)$ and $r_0 := (\mathtt{a}\!\to\!\mathtt{c}\!:\!2;\,\mathtt{c}\!\to\!\mathtt{a}\!:\!3)$, and define the finite well-formed witness
$$
\mathcal{S}_{K}^{\le K} := (\ell_K;\,\mathcal{U}_K) \vee (r_0;\,\mathcal{U}_K).
$$

**Claim 1 ($\mathcal{S}_K^{\le K};\,\mathcal{G}_{\mathrm{env}} \le \mathcal{G}_{K+1}^{\le K}$ for every $K \ge 0$).**
- *Soundness:* Every trace of $\mathcal{S}_K^{\le K};\,\mathcal{G}_{\mathrm{env}}$ has the form $u \cdot v \cdot w$ with $u \in \{\ell_K, r_0\}$, $v \in \mathsf{tr}(\mathcal{H}^h)$ for some $0 \le h \le K$, and $w \in \mathsf{tr}(\mathcal{G}_{\mathrm{env}})$. Thus $u \cdot v$ is a shuffle of $\mathcal{H}^h$ and $\mathcal{G}'_{K+1}$, so $u \cdot v \cdot w \in \mathsf{tr}(\mathcal{G}_{K+1}^{\le K})$.
- *Permutation completeness:* Every trace of $\mathcal{G}_{K+1}^{\le K}$ is a shuffle of some $v \in \mathsf{tr}(\mathcal{H}^h)$ ($0 \le h \le K$) with some $u \in \{\ell_K, r_0\}$, followed by $w \in \mathsf{tr}(\mathcal{G}_{\mathrm{env}})$, hence is a permutation of $u \cdot v \cdot w \in \mathsf{tr}(\mathcal{S}_K^{\le K};\,\mathcal{G}_{\mathrm{env}})$.

**Claim 2 ($\Delta_\emptyset \vdash_{\mathrm{alg}} \mathcal{S}_K^{\le K};\,\mathcal{G}_{\mathrm{env}}$ for every $K \ge 0$, hence $\mathcal{G}_{K+1}^{\le K}$ is semantically projectable).**
Using Table 4 (p. 19) with continuation $\Delta_{\mathrm{env}}$:
- **Role $\mathtt{a}$ (chooser):** at the top-level $\vee$, the left branch begins with output $\mathtt{b}!1$ and the right branch with output $\mathtt{c}!2$ (distinct outputs, valid internal choice $\oplus$). Inside each $\mathcal{U}_r$ ($1 \le r \le K$), $\mathtt{a}$ chooses between $\mathtt{b}!z.\mathtt{c}!z.\mathsf{end}$ (skip) and $\mathtt{b}!1.\mathtt{b}?2.\cdots$ (continue), again distinct outputs ($z \ne 1$).
- **Role $\mathtt{b}$:** the right branch produces the input tree
  $$R_K := \mathtt{a}?z.\mathtt{c}!z.\mathsf{end} \;\boxplus\; \mathtt{a}?1.\mathtt{a}!2.\bigl(\mathtt{a}?z.\mathtt{c}!z.\mathsf{end} \;\boxplus\; \cdots \;\boxplus\; \mathtt{a}?1.\mathtt{a}!2.\mathtt{a}?z.\mathtt{c}!z.\mathsf{end}\bigr)$$
  (offering $\mathtt{a}?z$ after $0, 1, \dots, K$ rounds of $\mathtt{a}?1.\mathtt{a}!2$). The left branch begins with $(\mathtt{a}?1.\mathtt{a}!2)^K.\mathtt{a}?1.$ followed by $R_K$. Merging the two branches succeeds identically along the common prefix $(\mathtt{a}?1.\mathtt{a}!2)^K$, and at depth $K$ merges $\mathtt{a}?z.\mathtt{c}!z.\mathsf{end}$ with $\mathtt{a}?1.R_K$ (compatible since $z \ne 1$)! Intuitively, because the left branch always emits at least $K+1$ copies of $1$ while the right branch emits at most $K$ copies of $1$, role $\mathtt{b}$ learns which branch was taken upon seeing the $(K+1)$-th $1$ versus $z$.
- **Role $\mathtt{c}$:** merges $\{\mathtt{a},\mathtt{b}\}?z.\mathsf{end}$ with $\mathtt{a}?2.\mathtt{a}!3.\{\mathtt{a},\mathtt{b}\}?z.\mathsf{end}$, compatible by Definition 5.1 (p. 18: pick $\mathtt{a} \in \{\mathtt{a}, \mathtt{b}\}$, noting $z \ne 2$).

Thus $\Delta_\emptyset \vdash_{\mathrm{alg}} \mathcal{S}_K^{\le K};\,\mathcal{G}_{\mathrm{env}}$ produces a live session $\Delta_K^{\le K} \le \mathcal{S}_K^{\le K};\,\mathcal{G}_{\mathrm{env}} \le \mathcal{G}_{K+1}^{\le K}$ (by Theorem 5.1, p. 20, and Theorem 4.1, p. 15).

**Separate-conjuncts conditions on $\mathcal{G}_3$ ($K = 2$) and $\mathcal{G}_0$ ($K = 0$):**
- For $\mathcal{G}_3$ ($K = 2$): $\mathcal{H}^*$ (via `AP-Iteration`, chooser $\mathtt{a}$), $\mathcal{G}'_3$ ($K=0$ part of $\mathcal{S}_2^{\le 2}$), $\mathcal{H};\mathcal{H}$, $\mathcal{H} \wedge \mathcal{G}'_3$ (via $(\ell_2;\mathcal{H}) \vee (r_0;\mathcal{H})$), $\mathcal{H};(\mathcal{H}\wedge\mathcal{G}'_3)$ (via $\mathcal{H};((\ell_2;\mathcal{H}) \vee (r_0;\mathcal{H}))$), **and** the combined 0/1/2-unfolding disjunction $\mathcal{G}_3^{\le 2}$ are all well-formed and algorithmically projectable under $\Delta_{\mathrm{env}}$ (verified in `verify.py`).
- For $\mathcal{G}_0$ ($K = 0$): writing $\mathcal{S}_0^{(0)} := ((\mathtt{a}\!\to\!\mathtt{b}\!:\!1);\mathcal{H}) \vee (r_0;\mathcal{H})$ and $\mathcal{S}_n^{(0)} := \mathcal{H}^n;\mathcal{S}_0^{(0)}$, we have $\mathcal{S}_n^{(0)} \le \mathcal{H}^n;(\mathcal{H}\wedge\mathcal{G}'_1) \le \mathcal{H}^{n+1}\wedge\mathcal{G}'_1$ and $\Delta_{\mathrm{env}} \vdash_{\mathrm{alg}} \mathcal{S}_n^{(0)}$ for **every** $n \ge 0$, together with $\Delta_{\mathrm{env}} \vdash_{\mathrm{alg}} \mathcal{H}^*$, $\mathcal{G}'_1$, and $\mathcal{H};\mathcal{H}$.

## 5. Proof That $\mathcal{G}_{K+1}$ Has No Live Implementation $\Delta \le \mathcal{G}_{K+1}$ (For Every $K \ge 0$)

Suppose for contradiction that $\Delta_\emptyset \vdash \mathcal{G}_{K+1} : \Delta$ (or $\Delta_\emptyset \vdash_{\mathrm{alg}} \mathcal{G}_{K+1} : \Delta$, by Theorem 5.1). Since $\mathcal{G}_{K+1}$ is well-formed (Section 3), Theorem 4.1 (p. 15) guarantees that $\Delta$ is a **live** session (Definition 3.3, p. 11) satisfying
$$
\mathsf{tr}(\Delta) \subseteq \mathsf{tr}(\mathcal{G}_{K+1}) \subseteq \mathsf{tr}(\Delta)^\circ.
$$
Consider the two traces in $\mathsf{tr}(\mathcal{G}_{K+1})$:
$$
\begin{aligned}
t_0 &= (\mathtt{a}\!\to\!\mathtt{b}\!:\!1,\;\mathtt{b}\!\to\!\mathtt{a}\!:\!2)^K \cdot (\mathtt{a}\!\to\!\mathtt{b}\!:\!1,\;\mathtt{a}\!\to\!\mathtt{b}\!:\!z,\;\{\mathtt{a},\mathtt{b}\}\!\to\!\mathtt{c}\!:\!z)
&& (\text{0 copies of }\mathcal{H}^*,\text{ left branch}), \\
t_{K+1} &= (\mathtt{a}\!\to\!\mathtt{c}\!:\!2,\;\mathtt{c}\!\to\!\mathtt{a}\!:\!3) \cdot (\mathtt{a}\!\to\!\mathtt{b}\!:\!1,\;\mathtt{b}\!\to\!\mathtt{a}\!:\!2)^{K+1} \cdot (\mathtt{a}\!\to\!\mathtt{b}\!:\!z,\;\{\mathtt{a},\mathtt{b}\}\!\to\!\mathtt{c}\!:\!z)
&& (K{+}1\text{ copies of }\mathcal{H}^*,\text{ right branch}).
\end{aligned}
$$
Since $t_0, t_{K+1} \in \mathsf{tr}(\mathcal{G}_{K+1}) \subseteq \mathsf{tr}(\Delta)^\circ$ and $\mathsf{tr}(\Delta) \subseteq \mathsf{tr}(\mathcal{G}_{K+1})$, there exist complete terminating executions $e_0, e_{K+1}$ of $\varepsilon \# \Delta$ (ending at $\varepsilon \# \{\mathtt{a}:\mathsf{end}, \mathtt{b}:\mathsf{end}, \mathtt{c}:\mathsf{end}\}$) whose emitted traces $w_0, w_{K+1} \in \mathsf{tr}(\mathcal{G}_{K+1})$ are permutations of $t_0, t_{K+1}$ respectively.

Recall the operational semantics (Section 3.2, pp. 10–11): per-pair FIFO buffers, **silent** output transitions that enqueue a message, and **observable** input transitions that dequeue a message and emit the interaction label.

1. **Exact projection onto $\{\mathtt{a}\!\to\!\mathtt{b}\!:\!1,\, \mathtt{b}\!\to\!\mathtt{a}\!:\!2\}$:**
   - In any permutation $w_0 \in \mathsf{tr}(\mathcal{G}_{K+1})$ of $t_0$, the projection of $w_0$ onto $\{\mathtt{a}\!\to\!\mathtt{b}\!:\!1, \mathtt{b}\!\to\!\mathtt{a}\!:\!2\}$ is forced to be $(\mathtt{a}\!\to\!\mathtt{b}\!:\!1, \mathtt{b}\!\to\!\mathtt{a}\!:\!2)^K \cdot (\mathtt{a}\!\to\!\mathtt{b}\!:\!1)$, followed strictly later by $\mathtt{a}\!\to\!\mathtt{b}\!:\!z$, and $\mathtt{a}$ receives no message from $\mathtt{c}$. (Indeed, every $\mathtt{a}\!\to\!\mathtt{b}\!:\!1$ and $\mathtt{b}\!\to\!\mathtt{a}\!:\!2$ in $t_0$ originates from the left branch $\ell_K$ of $\mathcal{G}'_{K+1}$, which is totally ordered.)
   - In any permutation $w_{K+1} \in \mathsf{tr}(\mathcal{G}_{K+1})$ of $t_{K+1}$, the projection of $w_{K+1}$ onto $\{\mathtt{a}\!\to\!\mathtt{b}\!:\!1, \mathtt{b}\!\to\!\mathtt{a}\!:\!2\}$ is forced to be $(\mathtt{a}\!\to\!\mathtt{b}\!:\!1, \mathtt{b}\!\to\!\mathtt{a}\!:\!2)^{K+1}$, followed strictly later by $\mathtt{a}\!\to\!\mathtt{b}\!:\!z$, and $\mathtt{b}$ receives no message from $\mathtt{c}$. (Indeed, every $\mathtt{a}\!\to\!\mathtt{b}\!:\!1$ and $\mathtt{b}\!\to\!\mathtt{a}\!:\!2$ in $t_{K+1}$ originates from $\mathcal{H}^{K+1}$, which is totally ordered.)

2. **Causal bounds on $\mathtt{a}$'s run $\pi_{\mathtt{a}}$ in $e_0$ and $\mathtt{b}$'s run $\pi_{\mathtt{b}}$ in $e_{K+1}$:**
   - Let $\pi_{\mathtt{a}}$ be the full transition sequence executed by $\mathtt{a}$ in $e_0$ (from $\Delta(\mathtt{a})$ to $\mathsf{end}$). It reads exactly $K$ messages from $\mathtt{b}$ (all labeled $2$), no messages from $\mathtt{c}$, and enqueues $K + 1$ copies of $1$ followed by $z$ on $(\mathtt{a}, \mathtt{b})$ (by FIFO order, since all $\mathtt{a}\!\to\!\mathtt{b}\!:\!1$ precede $\mathtt{a}\!\to\!\mathtt{b}\!:\!z$ in $w_0$) plus $z$ on $(\mathtt{a}, \mathtt{c})$. For each $r \in \{1, \dots, K\}$, let $k_r$ be the number of copies of $1$ enqueued by $\mathtt{a}$ before its $r$-th input $\mathtt{b}?2$. Since the $r$-th $\mathtt{a}\!\to\!\mathtt{b}\!:\!1$ is emitted (by $\mathtt{b}$) before the $r$-th $\mathtt{b}\!\to\!\mathtt{a}\!:\!2$ is emitted (by $\mathtt{a}$'s $r$-th $\mathtt{b}?2$), we must have **$k_r \ge r$** for all $r \in \{1, \dots, K\}$.
   - Let $\pi_{\mathtt{b}}$ be the prefix of $\mathtt{b}$'s transition sequence in $e_{K+1}$ up to and including the output transition that enqueues the $(K+1)$-th message $(\mathtt{b}\!\to\!\mathtt{a}\!:\!2)$. Because the $(K+1)$-th $\mathtt{b}\!\to\!\mathtt{a}\!:\!2$ precedes $\mathtt{a}\!\to\!\mathtt{b}\!:\!z$ in $w_{K+1}$, $\pi_{\mathtt{b}}$ never reads $z$ (and receives nothing from $\mathtt{c}$); its only input transitions read copies of $1$ from $(\mathtt{a}, \mathtt{b})$ (any output to $\mathtt{c}$ is silent and does not block). For each $r \in \{1, \dots, K+1\}$, let $m_r$ be the number of copies of $1$ read by $\mathtt{b}$ before enqueuing the $r$-th message $(\mathtt{b}\!\to\!\mathtt{a}\!:\!2)$. If $m_r \ge r + 1$ for some $r \in \{1, \dots, K\}$, then $\mathtt{b}$'s $(r+1)$-th $\mathtt{a}?1$ would precede $\mathtt{a}$'s $r$-th $\mathtt{b}?2$ in $w_{K+1}$, contradicting the alternating projection above; likewise $m_{K+1} \le K + 1$ since only $K + 1$ copies of $1$ appear in $w_{K+1}$. Thus **$m_r \le r$** for all $r \in \{1, \dots, K+1\}$.

3. **Interleaved replay contradicting liveness (Definition 3.3, p. 11):**
   Starting from $\varepsilon \# \Delta$, execute $\pi_{\mathtt{a}}$ and $\pi_{\mathtt{b}}$ in $2K + 2$ phases (with $\mathtt{c}$ idle):
   - For $r = 1, \dots, K$:
     - Advance $\pi_{\mathtt{a}}$ up to (just before) its $r$-th input $\mathtt{b}?2$. By $k_r \ge r$ and $m_{r-1} \le r - 1$ (with $m_0 := 0$), at least $k_r - m_{r-1} \ge 1$ copies of $1$ have been enqueued and not yet read on $(\mathtt{a}, \mathtt{b})$, and no $z$ precedes them.
     - Advance $\pi_{\mathtt{b}}$ up to and including its output enqueuing the $r$-th $(\mathtt{b}\!\to\!\mathtt{a}\!:\!2)$. This reads $m_r - m_{r-1} \le k_r - m_{r-1}$ copies of $1$ (since $m_r \le r \le k_r$) and enqueues the $r$-th $(\mathtt{b}\!\to\!\mathtt{a}\!:\!2)$ on $(\mathtt{b}, \mathtt{a})$.
   - Phase $2K + 1$: Advance $\pi_{\mathtt{a}}$ to completion (consuming the $K$-th $(\mathtt{b}\!\to\!\mathtt{a}\!:\!2)$, enqueuing the remaining $K + 1 - k_K$ copies of $1$ followed by $z$ on $(\mathtt{a}, \mathtt{b})$, enqueuing $z$ on $(\mathtt{a}, \mathtt{c})$, and entering state $\mathsf{end}$).
   - Phase $2K + 2$: Advance $\pi_{\mathtt{b}}$ to completion (reading the remaining $m_{K+1} - m_K$ copies of $1$ — all available without touching $z$, since $m_{K+1} \le K + 1$ — and enqueuing the $(K+1)$-th message $(\mathtt{b}\!\to\!\mathtt{a}\!:\!2)$ on $(\mathtt{b}, \mathtt{a})$).

   The resulting reachable configuration has $(\mathtt{b}\!\to\!\mathtt{a}\!:\!2)$ in the buffer while $\mathtt{a}$ is already in state $\mathsf{end}$. No subsequent transition can ever dequeue $(\mathtt{b}\!\to\!\mathtt{a}\!:\!2)$, so $\varepsilon \# \{\mathtt{a}:\mathsf{end}, \mathtt{b}:\mathsf{end}, \mathtt{c}:\mathsf{end}\}$ is unreachable — contradicting Definition 3.3. $\square$

*(Remark: The proof holds for arbitrary coinductive/recursive session types and even arbitrary per-role labelled transition systems under Section 3.2's operational semantics. Note also that in the $K = 0$ case, the loop $r = 1, \dots, K$ is empty and phases $1$–$2$ reduce directly to running $\mathtt{a}$ to $\mathsf{end}$ and then running $\pi_{\mathtt{b}}$.)*

## 6. Computational Verification

Run `.venv/bin/python -B -W error -u targets/castagna-1203.0780-star-unfolding-conj/verify.py` (exact integer/tuple/set/dict/string arithmetic; zero floats, zero `complex`, zero `ast.Div`, AST-audited):
1. Checks well-formedness (Definition 4.2) via the exact diamond property on the 12-state trim NFA of $\mathcal{G}_0$ and its 12-state determinized trim DFA, on the 20-state trim NFA of $\mathcal{G}_3$ and its 20-state determinized trim DFA, on $\mathcal{H}^*;\mathcal{G}_{\mathrm{env}}$, and on all finite word sets $\mathcal{S}_K^{\le K};\mathcal{G}_{\mathrm{env}}$ and $\mathcal{G}_{K+1}^{\le K}$ ($K = 0, 1, 2$), $\mathcal{G}'_3;\mathcal{G}_{\mathrm{env}}$, $(\mathcal{H};\mathcal{H});\mathcal{G}_{\mathrm{env}}$, and $\mathcal{S}_n^{(0)};\mathcal{G}_{\mathrm{env}}$ ($n = 0, \dots, 5$).
2. Checks exact trace inclusion and permutation completeness:
   - $\mathcal{S}_K^{\le K};\mathcal{G}_{\mathrm{env}} \le \mathcal{G}_{K+1}^{\le K}$ for $K = 0, 1, 2$ (confirming $|\mathcal{G}_3^{\le 2}| = 46$ traces, $|\mathcal{S}_2^{\le 2};\mathcal{G}_{\mathrm{env}}| = 6$);
   - $\mathcal{H};((\ell_2;\mathcal{H})\vee(r_0;\mathcal{H}));\mathcal{G}_{\mathrm{env}} \le \mathcal{H};(\mathcal{H}\wedge\mathcal{G}'_3);\mathcal{G}_{\mathrm{env}}$ and $((\ell_2;\mathcal{H})\vee(r_0;\mathcal{H}));\mathcal{G}_{\mathrm{env}} \le (\mathcal{H}\wedge\mathcal{G}'_3);\mathcal{G}_{\mathrm{env}}$;
   - $\mathcal{S}_n^{(0)} \le \mathcal{H}^{n+1} \wedge \mathcal{G}'_1$ for $n = 0, \dots, 3$.
3. Runs an exact implementation of Table 4 (`projecta` with coinductive compatibility and merge), confirming projectability of $\mathcal{S}_K^{\le K};\mathcal{G}_{\mathrm{env}}$ ($K = 0, \dots, 4$), $\mathcal{H}^*$, $\mathcal{G}'_3$, $\mathcal{H};\mathcal{H}$, $\mathcal{H}\wedge\mathcal{G}'_3$, $\mathcal{H};(\mathcal{H}\wedge\mathcal{G}'_3)$, and $\mathcal{S}_n^{(0)}$ ($n = 0, \dots, 5$); and confirming `projecta` rejects direct syntactic rewrites of $\mathcal{H}^* \wedge \mathcal{G}'_1$ including the two Appendix C star rules $(\mathcal{H}\wedge\mathcal{G}'_1);\mathcal{H}^* \vee \mathcal{G}'_1$ and $\mathcal{H}^*;(\mathcal{H}\wedge\mathcal{G}'_1) \vee \mathcal{G}'_1$ (while explicitly noting Appendix C's rewriting conjecture is not refuted by these unprojectable instances).
4. Checks the exact operational-semantics projections for $t_0, t_1 \in \mathsf{tr}(\mathcal{G}_0)$ and $t_0, t_3 \in \mathsf{tr}(\mathcal{G}_3)$ (all `28` permutations of $t_3$ in $\mathsf{tr}(\mathcal{G}_3)$ project onto $\{\mathtt{a}\!\to\!\mathtt{b}\!:\!1, \mathtt{b}\!\to\!\mathtt{a}\!:\!2\}$ as $(\mathtt{a}\!\to\!\mathtt{b}\!:\!1, \mathtt{b}\!\to\!\mathtt{a}\!:\!2)^3$ with the third $\mathtt{b}\!\to\!\mathtt{a}\!:\!2$ preceding $\mathtt{a}\!\to\!\mathtt{b}\!:\!z$), plus the exhaustive check of all `32767` finite acyclic session types for $\mathtt{b}$ of depth $\le 3$ on $\mathcal{G}_0$.
