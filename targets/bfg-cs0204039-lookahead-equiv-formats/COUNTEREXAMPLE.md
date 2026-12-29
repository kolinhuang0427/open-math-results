# Counterexample: The Proposed Lookahead Equivalence Formats Fail for `RS`, `RT`, and `R`

We answer negatively the open question of Bard Bloom, Wan Fokkink, and Rob J. van Glabbeek (*Precongruence Formats for Decorated Trace Semantics*, `arXiv:cs/0204039v1`, *ACM Trans. Comput. Logic* 5(1):26–78, 2004, `winter.tex`, lines 3979–4012), which asks whether the four lookahead-extended equivalence formats (`ready simulation`, `ready trace`, `readiness`, and `failure trace` equivalence formats) are congruence formats for ready simulation equivalence, ready trace equivalence, readiness equivalence, failure trace equivalence, and failure equivalence.

> **Theorem.** None of the **ready simulation equivalence format**, the **ready trace equivalence format**, or the **readiness equivalence format** (as defined in `winter.tex`, lines 3982–4007) is a congruence format for its corresponding equivalence (nor for any coarser decorated trace equivalence among $\equiv_{\mathit{RT}}, \equiv_{\mathit{R}}, \equiv_{\mathit{FT}}, \equiv_{\mathit{F}}$).
>
> - Counterexample $P_1$ (Section 2) is a finite, standard, complete (stratified of height $3$), pure, well-founded `ntyft` TSS with lookahead depth $1$ (occurring strictly on frozen source arguments) that lies in all three formats yet breaks $\equiv_{\mathit{RS}}$, $\equiv_{\mathit{RT}}$, $\equiv_{\mathit{R}}$, $\equiv_{\mathit{FT}}$, and $\equiv_{\mathit{F}}$.
> - Counterexample $P_2$ (Section 3) is a finite, *positive* (no negative premises), pure, well-founded `ntyft` TSS with lookahead depth $1$ (occurring strictly on frozen source arguments) that lies in all three formats yet breaks $\equiv_{\mathit{RT}}$, $\equiv_{\mathit{R}}$, $\equiv_{\mathit{FT}}$, and $\equiv_{\mathit{F}}$.

**Scope note.** This refutes the joint claim that the four formats are congruence formats by disproving three of the four (`ready simulation`, `ready trace`, `readiness`). It does **not** settle the fourth format (`failure trace equivalence format`, lines 4000–4002), which additionally requires every polled occurrence of a $\Lambda$-floating variable to be at a $\Lambda$-liquid position in a positive premise.

## 1. Root Cause and Ambiguity Check

In the original lookahead-free definitions (`winter.tex`, lines 1066–1076), `ready trace safe` and `readiness safe` placed $\Lambda$-liquidity restrictions only on *propagated* occurrences of $\Lambda$-floating variables, not on *polled* occurrences (whereas `failure trace safe`, lines 1077–1082, required polled occurrences to be at $\Lambda$-liquid positions in positive premises). Without lookahead, passing a $\Lambda$-floating variable $y$ into a frozen position of an auxiliary operator $g_1(y)$ inside a premise could only inspect $y$'s immediate initial actions. Once lookahead is allowed for frozen source arguments (lines 3981–4007), $g_1$ can inspect multi-step branching structure of its frozen argument $y$, and an outer operator $h_1(x)$ can pass a $\Lambda$-floating derivative $y$ (from $x \xrightarrow{a} y$) into the frozen position of $g_1(y)$, bypassing the restriction against lookahead on floating variables.

Because `winter.tex` lines 3982–3985 redefine *propagated* without explicitly restating *polled*, we verify all safety checks under **both** possible readings of *polled*:
- **Reading A** (`L1021–1023` verbatim): an occurrence of a variable in an `ntytt` rule is *polled* if it lies in the left-hand side of a premise whose right-hand side does not occur in the target.
- **Reading B** (natural companion to `L3983–3985`): an occurrence of a variable in an `ntytt` rule is *polled* if it lies in the left-hand side of a negative premise, or in the left-hand side of a positive premise whose right-hand side is neither polled nor propagated.

(Every negative premise has no right-hand side, so every variable occurrence in the left-hand side of a negative premise is polled under both readings.)

## 2. Counterexample $P_1$ (Refutes `RS`, `RT`, `R` Equivalence Formats)

Fix any action set $A \supseteq \{a, b, c, d, e, f\}$ (six distinct actions; taking $A = \{a, b, c, d, e, f\}$ suffices, and the argument works verbatim for any superset $A$ because no reachable state from $p, q$ ever performs an action outside $\{a, b, c, d\}$).

### Signature and rules

Define $P_1 = (\Sigma_1, R_1)$ where $\Sigma_1$ consists of:
- constant (arity $0$): $0$,
- unary operators (arity $1$): $a., b., c., d., e., f., g_1, h_1$,
- binary operator (arity $2$): $+$.

The rule set $R_1$ consists of:
1. **Action prefixes** (for each $\alpha \in \{a, b, c, d, e, f\}$):
   $$\frac{}{\alpha.x \xrightarrow{\alpha} x}$$
2. **Choice** (for each $\alpha \in \{a, b, c, d, e, f\}$):
   $$\frac{x_1 \xrightarrow{\alpha} y}{x_1 + x_2 \xrightarrow{\alpha} y}, \qquad \frac{x_2 \xrightarrow{\alpha} y}{x_1 + x_2 \xrightarrow{\alpha} y}$$
3. **Two-step detector $g_1$:**
   $$\frac{y \xrightarrow{b} u \qquad u \xrightarrow{d} v}{g_1(y) \xrightarrow{e} 0}$$
4. **Lookahead wrapper $h_1$:**
   $$\frac{x \xrightarrow{a} y \qquad g_1(y) \not\xrightarrow{e}}{h_1(x) \xrightarrow{f} 0}$$

### Verification of all syntactic hypotheses (`winter.tex`, lines 732, 820–824, 936–960, 3982–4007)

Set $\Lambda = \emptyset$ (every argument of every function symbol in $\Sigma_1$ is **frozen**).

1. **Standard, `ntyft`, pure, well-founded, bounded lookahead:**
   - Every rule has a positive conclusion, so $P_1$ is *standard*.
   - Every rule's source has exactly one function symbol and no repeated variables, and the right-hand sides of its positive premises are pairwise distinct variables not occurring in the source:
     - (1): source $\alpha.x$, no premises.
     - (2): source $x_1 + x_2$, single positive premise RHS $y \notin \{x_1, x_2\}$.
     - (3): source $g_1(y)$, positive premise RHSs $u, v$ with $u \neq v$ and $u, v \notin \{y\}$.
     - (4): source $h_1(x)$, single positive premise RHS $y \notin \{x\}$.
     Thus every rule is in `ntyft` format (hence $P_1$ is in `ntyft/ntyxt` format).
   - No rule contains free variables (in (1)–(4), every variable in the rule occurs in the source or as a positive-premise RHS), and the premise dependency graphs are acyclic ($y \to u \to v$ in (3), $x \to y$ in (4), empty in (1), $x_i \to y$ in (2)). Thus $P_1$ is *pure*, *well-founded*, and has bounded lookahead (maximum forward chain length $1$).
   - Note that even the informal motivation on `L3981` (*"allow lookahead for frozen arguments of the source"*) is satisfied: the only positive premise with lookahead in (3) is $y \xrightarrow{b} u$ with $y$ frozen in $g_1(y)$, and the only positive premise with lookahead in (4) is $x \xrightarrow{a} y$ with $x$ frozen in $h_1(x)$.

2. **Completeness (unique 2-valued transition relation, lines 791–824):**
   $P_1$ is strictly stratified in three strata: actions $\{a, b, c, d\}$ (stratum $0$), action $e$ (stratum $1$), and action $f$ (stratum $2$). Directly from Definition `wsp` (lines 791–811), for every closed term $t \in \mathbb{T}(\Sigma_1)$:
   - *Actions $\alpha \in \{a, b, c, d\}$:* Rules with conclusion action $\alpha$ belong to (1)–(2), are positive, and have premises strictly smaller in term size. By structural induction on $t$, either $P_1 \vdash t \xrightarrow{\alpha} t'$ (hence $P_1 \vdash_{ws} t \xrightarrow{\alpha} t'$) or no proof of $t \xrightarrow{\alpha} t'$ exists from any set $N$ of negative literals (since no rule in (1)–(2) contains negative premises and no rule has a negative conclusion, any proof $P_1 \vdash \frac{N}{\gamma}$ of a positive literal in stratum $0$ uses no hypotheses from $N$), giving $P_1 \vdash_{ws} t \not\xrightarrow{\alpha}$ by clause 2 of `wsp` with $K = \emptyset$.
   - *Action $e$:* Rules with conclusion action $e$ belong to (1), (2), and (3), all of which are positive and whose premises have action $e$ on a strictly smaller term or actions $b, d$ (stratum $0$). Hence for any set $N$ of negative literals, $P_1 \vdash \frac{N}{t \xrightarrow{e} t'}$ holds iff $P_1 \vdash t \xrightarrow{e} t'$. Thus either $P_1 \vdash_{ws} t \xrightarrow{e} t'$ (when $P_1 \vdash t \xrightarrow{e} t'$) or $P_1 \vdash_{ws} t \not\xrightarrow{e}$ by clause 2 of `wsp` with $K = \emptyset$.
   - *Action $f$:* By structural induction on $t$:
     - For $t = 0$ or $t = \alpha.s$ ($\alpha \neq f$) or $t = g_1(s)$: no rule matches $t \xrightarrow{f} t'$, so $P_1 \vdash_{ws} t \not\xrightarrow{f}$ with $K = \emptyset$.
     - For $t = f.s$: $P_1 \vdash_{ws} f.s \xrightarrow{f} s$.
     - For $t = t_1 + t_2$: immediate from the induction hypothesis on $t_1, t_2$.
     - For $t = h_1(s)$: Note the set $D(s) = \{s' : P_1 \vdash s \xrightarrow{a} s'\}$ is finite (rules (1)–(2) yield at most $|s|$ transitions). If there exists $s' \in D(s)$ such that $P_1 \not\vdash g_1(s') \xrightarrow{e} 0$, then $P_1 \vdash_{ws} g_1(s') \not\xrightarrow{e}$ by stratum $1$, so rule (4) gives $P_1 \vdash_{ws} h_1(s) \xrightarrow{f} 0$. Otherwise, for every $s' \in D(s)$ we have $P_1 \vdash_{ws} g_1(s') \xrightarrow{e} 0$. Set $K = \{g_1(s') \xrightarrow{e} 0 : s' \in D(s)\}$. For any set $N$ of negative closed literals with $P_1 \vdash \frac{N}{h_1(s) \xrightarrow{f} t'}$, the root rule must be (4), yielding $t' = 0$, $P_1 \vdash \frac{N}{s \xrightarrow{a} s'}$ (hence $s' \in D(s)$ by stratum $0$), and $P_1 \vdash \frac{N}{g_1(s') \not\xrightarrow{e}}$ (hence $g_1(s') \not\xrightarrow{e} \in N$, since no rule has a negative conclusion). Then $g_1(s') \xrightarrow{e} 0 \in K$ denies a literal in $N$, so clause 2 of `wsp` yields $P_1 \vdash_{ws} h_1(s) \not\xrightarrow{f}$.

   Therefore $P_1$ is *complete*, and its specified LTS transitions are exactly the $ws$-provable transitions above (which coincide on strata $0$–$1$ with ordinary provability from the positive rules (1)–(3), and on $h_1(s)$ yield $h_1(s) \xrightarrow{f} 0$ iff $\exists s'$ with $s \xrightarrow{a} s'$ and $g_1(s') \not\xrightarrow{e}$).

3. **Safety under $\Lambda = \emptyset$ (`ready simulation`, `ready trace`, `readiness` equivalence formats):**
   Because $\Lambda = \emptyset$, no source variable is $\Lambda$-floating; the $\Lambda$-floating variables of each rule are exactly the right-hand sides of its positive premises. Under both Reading A and Reading B:
   - **(1) Prefix rules ($\alpha.x \xrightarrow{\alpha} x$):** $\Lambda$-floating variables: $\emptyset$. Vacuously safe for all four formats.
   - **(2) Choice rules ($x_i \xrightarrow{\alpha} y / x_1 + x_2 \xrightarrow{\alpha} y$):** $\Lambda$-floating variables: $\{y\}$. The only occurrence of $y$ outside the premise RHS is the entire target term $y$, which is $\Lambda$-liquid (`L1052`: $t = y$). Thus $y$ has $1$ propagated occurrence (at a $\Lambda$-liquid position, not in any positive premise with lookahead) and $0$ polled occurrences. Safe for all four formats.
   - **(3) Rule $g_1$ ($(y \xrightarrow{b} u,\; u \xrightarrow{d} v) / (g_1(y) \xrightarrow{e} 0)$):** $\Lambda$-floating variables: $\{u, v\}$.
     - $v$ does not occur in the target $0$ or in any premise LHS: $0$ propagated, $0$ polled.
     - $u$ occurs in the LHS of $u \xrightarrow{d} v$, whose RHS $v$ is neither in the target nor polled nor propagated. Thus $u$ has $0$ propagated occurrences and $1$ polled occurrence (at the $\Lambda$-liquid position $u$, in a positive premise). Safe for all four formats.
   - **(4) Rule $h_1$ ($(x \xrightarrow{a} y,\; g_1(y) \not\xrightarrow{e}) / (h_1(x) \xrightarrow{f} 0)$):** $\Lambda$-floating variables: $\{y\}$.
     - $y$ does not occur in the target $0$, and its only LHS occurrence is inside the *negative* premise $g_1(y) \not\xrightarrow{e}$ (not a positive premise). Thus $y$ has **$0$ propagated occurrences** and $1$ polled occurrence (inside $g_1(y)$).
     - `$\Lambda$-ready simulation equivalence safe` (`L3990–3993`): every $\Lambda$-floating variable is only propagated at $\Lambda$-liquid positions and not in positive premises with lookahead — **PASS** ($0$ propagated occurrences).
     - `$\Lambda$-ready trace equivalence safe` (`L3994–3995`): moreover propagated at most once, at a $\Lambda$-liquid position — **PASS** ($0 \le 1$).
     - `$\Lambda$-readiness equivalence safe` (`L3997–3998`): moreover not both propagated and polled — **PASS** ($0$ propagated, $1$ polled).
     - (`$\Lambda$-failure trace equivalence safe`, `L4000–4002`: **FAIL**, since $y$ is polled in a negative premise and at a frozen position of $g_1$.)

   Hence $P_1$ belongs simultaneously to the **ready simulation**, **ready trace**, and **readiness** equivalence formats!

### Failing equivalent pair

Consider the closed terms
$$p = a.(b.c.0) + a.(b.c.0 + b.d.0), \qquad q = a.(b.c.0 + b.d.0).$$

- **Exact transitions of $p$ and $q$:**
  - $p \xrightarrow{a} b.c.0$ and $p \xrightarrow{a} b.c.0 + b.d.0$; $\mathrm{initials}(p) = \{a\}$.
  - $q \xrightarrow{a} b.c.0 + b.d.0$; $\mathrm{initials}(q) = \{a\}$.
  - $b.c.0 \xrightarrow{b} c.0$; $\mathrm{initials}(b.c.0) = \{b\}$.
  - $b.c.0 + b.d.0 \xrightarrow{b} c.0$ and $b.c.0 + b.d.0 \xrightarrow{b} d.0$; $\mathrm{initials}(b.c.0 + b.d.0) = \{b\}$.
  - $c.0 \xrightarrow{c} 0$, $d.0 \xrightarrow{d} 0$, and $0$ has no transitions; $\mathrm{initials}(c.0) = \{c\}$, $\mathrm{initials}(d.0) = \{d\}$, $\mathrm{initials}(0) = \emptyset$.

- **Proof that $p \equiv_{\mathit{RS}} q$ (and hence $p \equiv_{\mathit{RT}} q, p \equiv_{\mathit{R}} q, p \equiv_{\mathit{FT}} q, p \equiv_{\mathit{F}} q$):**
  Define the binary relation
  $$R = \{(p, q),\; (q, p),\; (b.c.0, b.c.0 + b.d.0),\; (b.c.0 + b.d.0, b.c.0 + b.d.0),\; (c.0, c.0),\; (d.0, d.0),\; (0, 0)\}.$$
  We check Definition `simulation` (lines 483–487) for every pair $(s, t) \in R$:
  - $(p, q)$: $\mathrm{initials}(p) = \{a\} = \mathrm{initials}(q)$; $p \xrightarrow{a} b.c.0$ is matched by $q \xrightarrow{a} b.c.0 + b.d.0$ with $(b.c.0, b.c.0 + b.d.0) \in R$, and $p \xrightarrow{a} b.c.0 + b.d.0$ is matched by $q \xrightarrow{a} b.c.0 + b.d.0$ with $(b.c.0 + b.d.0, b.c.0 + b.d.0) \in R$.
  - $(q, p)$: $\mathrm{initials}(q) = \{a\} = \mathrm{initials}(p)$; $q \xrightarrow{a} b.c.0 + b.d.0$ is matched by $p \xrightarrow{a} b.c.0 + b.d.0$ with $(b.c.0 + b.d.0, b.c.0 + b.d.0) \in R$.
  - $(b.c.0, b.c.0 + b.d.0)$: $\mathrm{initials}(b.c.0) = \{b\} = \mathrm{initials}(b.c.0 + b.d.0)$; the unique transition $b.c.0 \xrightarrow{b} c.0$ is matched by $b.c.0 + b.d.0 \xrightarrow{b} c.0$ with $(c.0, c.0) \in R$.
  - All remaining pairs have the form $(s, s)$, matching trivially.

  Therefore $R$ is a ready simulation containing both $(p, q)$ and $(q, p)$, so $p \sqsubseteq_{\mathit{RS}} q$ and $q \sqsubseteq_{\mathit{RS}} p$, i.e., $p \equiv_{\mathit{RS}} q$. Moreover, for any ready simulation $R$ and any $(s, t) \in R$, every transition sequence $s = s_0 \xrightarrow{a_1} s_1 \cdots \xrightarrow{a_k} s_k$ is matched by $t = t_0 \xrightarrow{a_1} t_1 \cdots \xrightarrow{a_k} t_k$ with $(s_i, t_i) \in R$ and hence $\mathrm{initials}(s_i) = \mathrm{initials}(t_i)$ for all $0 \le i \le k$; consequently $s$ and $t$ have the exact same ready traces, ready pairs, failure traces, and failure pairs (over any action set $A \supseteq \{a, b, c, d, e, f\}$).

- **Proof that $h_1(p) \not\equiv_{\mathit{F}} h_1(q)$ (hence breaking all five equivalences):**
  - For $h_1(p)$: $p \xrightarrow{a} b.c.0$. The only $b$-transition of $b.c.0$ is $b.c.0 \xrightarrow{b} c.0$, and $c.0$ has no $d$-transition. Thus rule (3) cannot fire on $g_1(b.c.0)$, so $g_1(b.c.0) \not\xrightarrow{e}$ is $ws$-provable. Rule (4) therefore yields $h_1(p) \xrightarrow{f} 0$, so $f \in \mathrm{initials}(h_1(p))$.
  - For $h_1(q)$: the unique $a$-transition of $q$ is $q \xrightarrow{a} b.c.0 + b.d.0$. Since $b.c.0 + b.d.0 \xrightarrow{b} d.0$ and $d.0 \xrightarrow{d} 0$, rule (3) yields $g_1(b.c.0 + b.d.0) \xrightarrow{e} 0$. Thus $g_1(b.c.0 + b.d.0) \not\xrightarrow{e}$ is not $ws$-provable, so rule (4) cannot fire for $h_1(q)$. Hence $h_1(q)$ has no outgoing transitions, i.e., $\mathrm{initials}(h_1(q)) = \emptyset$.

  Consequently, $(\varepsilon, \{f\})$ is a failure pair of $h_1(q)$ but not of $h_1(p)$ (and $\emptyset f \emptyset$ is a failure trace of $h_1(p)$ but not of $h_1(q)$, $\{f\} f \emptyset$ is a ready trace of $h_1(p)$ but not of $h_1(q)$, $(\varepsilon, \{f\})$ is a ready pair of $h_1(p)$ but not of $h_1(q)$, and $h_1(p) \not\equiv_{\mathit{RS}} h_1(q)$). Thus none of $\equiv_{\mathit{RS}}, \equiv_{\mathit{RT}}, \equiv_{\mathit{R}}, \equiv_{\mathit{FT}}, \equiv_{\mathit{F}}$ is a congruence for $P_1$. $\blacksquare$

## 3. Bonus Positive Counterexample $P_2$ (Refutes `RT`, `R` Without Negative Premises)

Even if restricted to **positive** TSSs (no negative premises at all), the `ready trace` and `readiness` equivalence formats (and `ready simulation` equivalence format as a syntactic format for `RT, R, FT, F`) fail. Replace $g_1, h_1$ in $P_1$ by $g, h$ with positive `ntyft` rules (still with $\Lambda = \emptyset$):
$$\frac{y \xrightarrow{b} u_1 \qquad u_1 \xrightarrow{c} v_1 \qquad y \xrightarrow{b} u_2 \qquad u_2 \xrightarrow{d} v_2}{g(y) \xrightarrow{e} 0}, \qquad \frac{x \xrightarrow{a} y \qquad g(y) \xrightarrow{e} z}{h(x) \xrightarrow{f} 0}.$$
- **Syntactic checks:** In $g$, the RHSs $u_1, v_1, u_2, v_2$ are pairwise distinct and disjoint from $\{y\}$; $u_1, u_2$ are polled once each (at liquid positions in positive premises) and $v_1, v_2$ are neither polled nor propagated; $0$ propagated variables. In $h$, the RHSs $y, z$ are distinct and disjoint from $\{x\}$; $z$ is neither polled nor propagated, so $y$ is polled once (at a frozen position of $g$) and $0$ times propagated (under both Reading A and Reading B). Lookahead depth is $1$, strictly on frozen source arguments ($y$ in $g(y)$ and $x$ in $h(x)$). Thus $P_2$ is positive, pure, well-founded, `ntyft`, and in all three formats (`RS`, `RT`, `R`).
- **Failing pair:** Take $p_2 = a.(b.c.0 + b.d.0)$ and $q_2 = a.b.c.0 + a.b.d.0$. Both have exact ready traces
  $$\{\{a\}a\{b\}b\{c\}c\emptyset,\; \{a\}a\{b\}b\{d\}d\emptyset\} \quad (\text{and their prefixes}),$$
  so $p_2 \equiv_{\mathit{RT}} q_2$ (and hence $p_2 \equiv_{\mathit{R}} q_2, p_2 \equiv_{\mathit{FT}} q_2, p_2 \equiv_{\mathit{F}} q_2$ over any $A \supseteq \{a, b, c, d, e, f\}$).
- **Separation:** $p_2 \xrightarrow{a} b.c.0 + b.d.0$ satisfies both $b.c.0 + b.d.0 \xrightarrow{b} c.0 \xrightarrow{c} 0$ and $b.c.0 + b.d.0 \xrightarrow{b} d.0 \xrightarrow{d} 0$, so $g(b.c.0 + b.d.0) \xrightarrow{e} 0$ and hence $h(p_2) \xrightarrow{f} 0$. By contrast, the $a$-derivatives of $q_2$ are $b.c.0$ (no $bd$ trace) and $b.d.0$ (no $bc$ trace), so neither fires $g$ and $h(q_2)$ has no outgoing transitions. Thus $h(p_2) \not\equiv_{\mathit{F}} h(q_2)$, breaking $\equiv_{\mathit{RT}}, \equiv_{\mathit{R}}, \equiv_{\mathit{FT}}, \equiv_{\mathit{F}}$. $\blacksquare$
