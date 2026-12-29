# Undecidability of Axiom 13 for Bounded Asynchronous Automatic Structures (`arXiv:1010.3039v1`)

**Target:** `monks-1010.3039-async-axioms-undec`
**Primary Source:** Maria Monks, *Closure properties of predicates recognized by deterministic and non-deterministic asynchronous automata*, `arXiv:1010.3039v1` (Oct 2010), Theorem `\ref{Axioms}` (`Asynchronous.tex:517–549`) and Section *Future Work* (`Asynchronous.tex:735`):
> *"It remains to be shown whether all of the Axioms of Theorem \ref{Axioms} are decidable."*

**Answer:** **No.** We prove that **Axiom 13 is $\Pi_1^0$-complete (hence undecidable)** for bounded sorted partial deterministic two-tape automata, **even when restricted to instances $(A, W, \{M_x\}_{x \in A \sqcup \{\epsilon\}})$ that simultaneously satisfy all of Axioms 1–11**, have $L_\epsilon = \Delta_L$ (the synchronous identity relation), have every multiplier automaton $6$-bounded (both for letters in $A$ and when counting end-padding $\$$), and even for the single word $w = ab$ of length $2 \le 2c + 2k$.

*(Scope note: Our proof resolves Monks's question whether every Axiom of Theorem `\ref{Axioms}` is decidable, by proving Axiom 13 is $\Pi_1^0$-complete even under Axioms 1–11. It does **not** claim undecidability of Axiom 13 restricted to instances that also satisfy Axiom 12, i.e., the conjunction of Axioms 1–13.)*

---

## 1. Exact Model Check (`Asynchronous.tex:174–186, 498, 517–549`)

A *sorted partial deterministic two-tape finite automaton* $M$ over finite alphabet $A$ is a partial DFA over $A \sqcup \{\$\}$ whose state set is partitioned into $S_1^\emptyset, S_2^\emptyset, S_1^{\{2\}}, S_2^{\{1\}}, S_f^{\{1,2\}}$ such that:
1. the start state lies in $S_1^\emptyset \cup S_2^\emptyset$;
2. a transition is labeled $\$$ iff it maps a state in $S_i^V$ to a state in $S_j^{V \cup \{i\}}$ with $j \neq i$;
3. non-$\$$ transitions starting in $S_i^V$ end in $S_j^V$ with $j \notin V$;
4. $S_f^{\{1,2\}} = \{s^\$\}$ is the unique accept state, with no outgoing transitions.

$M$ is *$k$-bounded* if it never reads more than $k$ consecutive letters from either tape (equivalently, there is no directed cycle contained in any single $S_i^V$, and every directed path staying within a single $S_i^V$ has at most $k$ transitions).

Given a finite alphabet $A$, a regular language acceptor $W$ with $L = L(W)$, and bounded sorted partial deterministic two-tape automata $M_x$ ($x \in A \sqcup \{\epsilon\}$) with $L_x = L(M_x)$, **Axiom 13** states:
> Let $c = \max_x |Q(M_x)|$ (and $|Q(W)|$), and let $k$ be the largest boundedness factor among all $M_x$. For every word $w \in A^*$ of length $|w| \le 2c + 2k$,
> $$(\exists u)([u]\varphi_w = [u]) \implies (\forall u)([u]\varphi_w = [u]).$$

In our construction, $L_\epsilon = \Delta_L = \{(z, z) : z \in L\}$, so the equivalence classes $X = L / {\sim}$ are singletons $\{z\}$ ($z \in L$). Every $L_x$ ($x \in A$) is the graph of a bijection $\varphi_x : L \to L$, so Axioms 1–11 all hold automatically, and for every $w = \sigma_1 \cdots \sigma_r \in A^*$, $[z]\varphi_w = [z]$ holds iff $\varphi_{\sigma_r}(\cdots \varphi_{\sigma_1}(z)\cdots) = z$. Notice also that under both conventions for the domain of $u$ ($u \in L$ or $u \in \overline{L}$ with $[u] = [uv]\varphi_v^{-1} \in X$), the set of equivalence classes $\{[u]\}$ equals $X = \{\{z\} : z \in L\}$, so the two quantifications are identical.

Since Theorem `\ref{PartiallyDecidable}` already shows that the negation of Axiom 13 is recursively enumerable (when Axiom 9 holds, as it does here), Axiom 13 lies in $\Pi_1^0$. Thus proving $\Pi_1^0$-hardness gives $\Pi_1^0$-completeness.

---

## 2. Explicit Reversible 1-Tape Turing Machine Simulating Any 2-Counter Machine

Let $\mathcal{M} = (S, s_0, s_{\mathrm{halt}}, \delta)$ be an arbitrary deterministic Minsky 2-counter machine (Minsky 1961): $S = \{0, \dots, n-1\}$, $s_0 = 0$, $s_{\mathrm{halt}} = n - 1$, and each $s \in S \setminus \{s_{\mathrm{halt}}\}$ is either $\mathrm{INC}(j, s')$ ($j \in \{0, 1\}$, $s' \in S$) or $\mathrm{DECJZ}(j, s_z, s_p)$ ($j \in \{0, 1\}$, $s_z, s_p \in S$). By prepending a dummy start state if needed, and handling $s_0 = s_{\mathrm{halt}}$ trivially, we assume w.l.o.g. that $s_0 \neq s_{\mathrm{halt}}$ and $s_0$ has in-degree $0$ (no instruction targets $s_0$). Halting of $\mathcal{M}$ from $(s_0, 0, 0)$ is $\Sigma_1^0$-complete.

We construct a **reversible quintuple 1-tape Turing machine** $T_{\mathcal{M}} = (Q, \Gamma, \delta_T, q_{\mathrm{init}}, q_{\mathrm{halt}})$ whose transitions have the form $(q, a) \mapsto (q', b, d)$ with $d \in \{L, R\}$.

### 2.1 Alphabet and Canonical Configurations

Fix fresh symbols $\vdash, \Box, :, \tau_0, \mathtt{1}, \mathtt{2}, M, E, D, I$, and for each $s \in S \setminus \{s_{\mathrm{halt}}\}$ define history symbols:
- $H_{s,i}$ if $s$ is $\mathrm{INC}(j, s')$, with $\mathrm{target}(H_{s,i}) = s'$;
- $H_{s,z}, H_{s,p}$ if $s$ is $\mathrm{DECJZ}(j, s_z, s_p)$, with $\mathrm{target}(H_{s,z}) = s_z$ and $\mathrm{target}(H_{s,p}) = s_p$.

Let $\mathcal{H} = \{\tau_0\} \cup \{H_{s,\alpha}\}$ be all history symbols, $\Gamma_0 = \mathcal{H} \cup \{:, \mathtt{1}, \mathtt{2}, M, E, D, I\}$, and $\Gamma = \Gamma_0 \cup \{\vdash, \Box\}$.

A **canonical configuration** is a word $u q a v \in \Gamma^* Q \Gamma^+$ such that:
1. $u$ starts with $\vdash$ (so $|u| \ge 1$), and $\vdash$ appears nowhere else in $u a v$;
2. $q \in Q$ is the unique state symbol in the word, and $a \in \Gamma_0 \cup \{\Box\}$ is the scanned symbol;
3. if $v \neq \epsilon$, the last symbol of $v$ is not $\Box$.

We define the initial and halting configurations to be the fixed length-$3$ words
$$C_0 := \vdash q_{\mathrm{init}} \Box, \qquad C_{\mathrm{halt}} := \vdash q_{\mathrm{halt}} \Box.$$

For any transition $(q, a) \mapsto (q', b, d)$ (where $a, b \in \Gamma_0 \cup \{\Box\}$ — never $\vdash$):
- If $d = R$:
  $$\mathrm{step}(u q a v) := \begin{cases} u b q' c w & \text{if } v = c w \;(c \in \Gamma_0 \cup \{\Box\}), \\ u b q' \Box & \text{if } v = \epsilon. \end{cases}$$
- If $d = L$ and $u = w c$ with $|u| \ge 2$ (so $w$ starts with $\vdash$ and $c \in \Gamma_0 \cup \{\Box\}$):
  $$\mathrm{step}(w c q a v) := \begin{cases} w q' c b v & \text{if } v \neq \epsilon \text{ or } b \neq \Box, \\ w q' c & \text{if } v = \epsilon \text{ and } b = \Box. \end{cases}$$

Let $\mathrm{dom}(\mathrm{step})$ be the set of all canonical configurations $C = u q a v$ with $q \neq q_{\mathrm{halt}}$ such that $(q, a) \in \mathrm{dom}(\delta_T)$ and, if the transition direction is $L$, $|u| \ge 2$. Note that $|\mathrm{step}(C)| - |C| \in \{-1, 0, +1\}$ for all $C \in \mathrm{dom}(\mathrm{step})$, and $\mathrm{step}(C)$ is always canonical.

### 2.2 Determinism, Co-Determinism, and Injectivity Lemma

We call $\delta_T$ **reversible** if:
1. *(Determinism)* Each $(q, a)$ has at most one transition; no transition reads or writes $\vdash$; $q_{\mathrm{halt}}$ has no outgoing transitions.
2. *(Co-determinism)* For each $q' \in Q$, all transitions entering $q'$ share the same direction $d(q') \in \{L, R\}$ and write pairwise distinct symbols $b \in \Gamma_0 \cup \{\Box\}$; $q_{\mathrm{init}}$ has no incoming transitions.

**Lemma 1 (Bijection onto a regular image).** If $\delta_T$ is reversible, then:
1. $\mathrm{step} : \mathrm{dom}(\mathrm{step}) \to \Gamma^* Q \Gamma^+$ is injective;
2. its image $S_{\mathrm{img}} := \mathrm{step}(\mathrm{dom}(\mathrm{step}))$ is a regular language.

*Proof.* Suppose $D = \mathrm{step}(C)$ with $C \in \mathrm{dom}(\mathrm{step})$. Write $D = u' q' a' v'$, which is canonical. Since $D$ contains a unique state symbol $q'$, the direction $d = d(q')$ is uniquely determined.
- **Case $d(q') = R$:** Since $u' = u b$ with $|u| \ge 1$, we have $|u'| \ge 2$, and the last symbol $b$ of $u'$ is the written symbol. By co-determinism, $(q', b)$ uniquely determines the rule $(q, a) \mapsto (q', b, R)$ and hence $q, a$. Also $u$ is $u'$ with $b$ deleted. By canonicality of $C$, if $a' = \Box$ and $v' = \epsilon$ then $v = \epsilon$ (since $v = \Box$ is forbidden); otherwise $v = a' v'$. Hence $C = u q a v$ is uniquely determined. Conversely, a canonical word $D = u' q' a' v'$ lies in $S_{\mathrm{img}}$ iff $|u'| \ge 2$ and there is a rule $(q, a) \mapsto (q', b, R)$ with $b$ the last symbol of $u'$.
- **Case $d(q') = L$:** Write $D = w q' c r'$ with $|w| \ge 1$ and $c \in \Gamma_0 \cup \{\Box\}$. If $r' = \epsilon$, then by the definition of $\mathrm{step}$ we must have $v = \epsilon$ and $b = \Box$; if $r' \neq \epsilon$, then $r' = b v$ so $b$ is the first symbol of $r'$ and $v$ is the remainder of $r'$ (note $r' = \Box$ is impossible by canonicality of $D$). In both cases $b$ and $v$ are uniquely determined. By co-determinism, $(q', b)$ uniquely determines $(q, a) \mapsto (q', b, L)$, and hence $C = w c q a v$ is uniquely determined. Conversely, a canonical word $D = w q' c r'$ lies in $S_{\mathrm{img}}$ iff $|w| \ge 1$ and there is a rule $(q, a) \mapsto (q', b, L)$ where $b = \Box$ if $r' = \epsilon$ and $b$ is the first symbol of $r'$ if $r' \neq \epsilon$.

In both cases the membership conditions for $S_{\mathrm{img}}$ are finite local checks plus canonicality, so $S_{\mathrm{img}}$ is regular. $\square$

### 2.3 Explicit Reversible Subroutines Simulating $\mathcal{M}$

Between simulated instructions, $T_{\mathcal{M}}$ maintains the tape invariant
$$\vdash \;\tau_0 h_1 \cdots h_m \;:\; \mathtt{1}^{c_0} \;M\; \mathtt{2}^{c_1} \;E$$
with the head scanning $:$ (in state $(\mathrm{fwd}, s)$ during Stage 1, or $(\mathrm{rev}, s)$ during Stage 3), where $(s, c_0, c_1)$ is the exact state and counter tuple of $\mathcal{M}$ after $m$ steps and $h_1 \cdots h_m$ records every instruction executed. We use the following reversible macros (each using a fresh private state namespace `tag`, reading/writing only symbols in $\Gamma_0 \cup \{\Box\}$):

1. **`ins_shift(tag, entry, sym, mrk, allowed, exit_st)`** (head at `mrk` $\notin$ `allowed`): replaces `mrk` with `sym`, shifts `[mrk, ..., E]` right by $1$ cell using carry states `(tag, insR, carry)` carrying `mrk` or an element of `allowed`, writes `E` into $\Box$ at `(tag, insEnd)`, walks left over `allowed` in `(tag, back)` (entered *uniquely* writing `E` $\notin$ `allowed`), steps left across `mrk` to `(tag, onSym)`, and steps right writing `sym` into `exit_st` at the new `mrk`.
   - *Co-determinism:* Every `(tag, insR, x)` is entered moving $R$ with distinct previous `carry`; `(tag, back)` is entered moving $L$ with `E` (from `insEnd`) or `x` $\in$ `allowed` (self-loop), pairwise distinct; `exit_st` is entered moving $R$ writing `sym`.
2. **`del_shift(tag, entry, sym, mrk, allowed, exit_st)`** (head at `sym` immediately left of `mrk`): overwrites `sym` with $\Box$, steps right across `mrk` via `(tag, wR0)` into `(tag, wR)` (entered writing `mrk` $\notin$ `allowed`, self-looping on `allowed`), hits `E`, overwrites `E` with $\Box$ moving $L$ into `(tag, shL, E)`, shifts left using carry states `(tag, shL, carry)` (`carry` $\in \{E\} \cup$ `allowed`), writes `carry` over `mrk` into `(tag, shDone)`, overwrites $\Box$ with `mrk` moving $L$ into `exit_st` at the cell left of the old `sym`.
3. **`ins_after(tag, entry, mrk, sym, allowed, exit_st)`** (head at `mrk`, `sym` $\in$ `allowed`): inserts `sym` immediately right of `mrk` by temporarily writing the fresh marker `I` at `mrk+1` in `(tag, iR0)`, shifting `[allowed..., E]` right by $1$, writing `E` into $\Box$ at `(tag, iEnd)`, walking left over `allowed` in `(tag, bk)` (entered uniquely writing `E`), and upon reading `I` overwriting `I` with `sym` and moving $L$ into `exit_st` at `mrk`.
4. **`del_after(tag, entry, mrk, sym, allowed, exit_st)`** (head at `mrk+1` holding `sym` $\in$ `allowed`): overwrites `sym` with fresh marker `D` moving $R$ into `(tag, wR)` (entered uniquely writing `D` $\notin$ `allowed`), walks right over `allowed` to `E`, shifts `[allowed..., E]` left by $1$ via `(tag, shL, carry)` writing $\Box$ at old `E`, and upon reading `D` overwrites `D` with `carry` moving $L$ into `exit_st` at `mrk`.
5. **`walk_to_mid(tag, entry, exit_st)`** (head at `:`): steps $R$ across `:` into `(tag, w)`, self-loops $R$ on `1`, hits `M` stepping $L$ into `(tag, hit)`, and steps $R$ writing `1` or `:` (distinct) into `exit_st` at `M`.
6. **`walk_mid_to_sep(tag, entry, exit_st)`** (head at `M`): steps $L$ writing `M` into `(tag, bk)`, self-loops $L$ on `1`, hits `:` stepping $L$ writing `:` into `exit_st` at the cell left of `:`.

Using these six macros, $T_{\mathcal{M}}$ operates in three phases:
- **Init:** From $C_0 = \vdash q_{\mathrm{init}} \Box$, write $\tau_0 : M E$ in cells $1$–$4$ and step back to cell $2$ (`:`), entering $(\mathrm{fwd}, s_0)$ moving $R$ writing $\tau_0$.
- **Stage 1 (Forward, from $(\mathrm{fwd}, s)$ at `:`):**
  - For $s = \mathrm{INC}(0, s')$: call `ins_after` on `:, 1` (`allowed = {1, M, 2}`), then `ins_shift` to push $H_{s,i}$ before `:`, entering $(\mathrm{fwd}, s')$.
  - For $s = \mathrm{INC}(1, s')$: call `walk_to_mid`, `ins_after` on `M, 2` (`allowed = {2}`), `walk_mid_to_sep`, step $R$ over the preceding history symbol $h \in \mathcal{H}$, and call `ins_shift` to push $H_{s,i}$ before `:`, entering $(\mathrm{fwd}, s')$.
  - For $s = \mathrm{DECJZ}(0, s_z, s_p)$: step $R$ from `:`. On `M`, step $L$ to `:` and push $H_{s,z}$ entering $(\mathrm{fwd}, s_z)$. On `1`, call `del_after` on `:, 1` (`allowed = {1, M, 2}`) and push $H_{s,p}$ entering $(\mathrm{fwd}, s_p)$.
  - For $s = \mathrm{DECJZ}(1, s_z, s_p)$: call `walk_to_mid`, step $R$ from `M`. On `E`, step $L$ to `M`, `walk_mid_to_sep`, step $R$ over $h \in \mathcal{H}$, and push $H_{s,z}$ entering $(\mathrm{fwd}, s_z)$. On `2`, call `del_after` on `M, 2` (`allowed = {2}`), `walk_mid_to_sep`, step $R$ over $h \in \mathcal{H}$, and push $H_{s,p}$ entering $(\mathrm{fwd}, s_p)$.
  - For $s = s_{\mathrm{halt}}$: step $L$ from `:` to $h \in \mathcal{H}$ (with $\mathrm{target}(h) = s_{\mathrm{halt}}$) and step $R$ back to `:`, entering $(\mathrm{rev}, s_{\mathrm{halt}})$.
- **Stage 3 (Uncompute, from $(\mathrm{rev}, s)$ at `:`):** Step $L$ from `:` to $(\mathrm{revL}, s)$ on the top history symbol $h$:
  - If $s = s_0$ and $h = \tau_0$: the tape is $\vdash \tau_0 : M E$. Erase cells $1, 2, 3, 4$ to $\Box$ moving $R$ (`fin1`–`fin3`), then step $L$ three times (`fin4`, `fin5`, `q_halt`) back to cell $1$, halting in $C_{\mathrm{halt}} = \vdash q_{\mathrm{halt}} \Box$.
  - For each $h \in \mathcal{H} \setminus \{\tau_0\}$ with $\mathrm{target}(h) = s$ and source state `src`: call `del_shift` to remove $h$ before `:`, step $R$ over the preceding history symbol $h' \in \mathcal{H}$ to `:` in $(\mathrm{ru}, h)$, and invert the instruction of $h$:
    - $h = H_{\mathrm{src},i}$: call `del_after` (on `:, 1` if $j=0$; via `walk_to_mid` on `M, 2` and `walk_mid_to_sep` + step $R$ if $j=1$), entering $(\mathrm{rev}, \mathrm{src})$.
    - $h = H_{\mathrm{src},z}$: verify `M` (if $j=0$) and step $L$ writing `M` into $(\mathrm{rev}, \mathrm{src})$; or (if $j=1$) `walk_to_mid`, verify `E`, step $L$ writing `E` into $(\mathrm{rzm}, \mathrm{src})$.
    - $h = H_{\mathrm{src},p}$: call `ins_after` (on `:, 1` if $j=0$, then step $R$ onto `1` and $L$ writing `1` into $(\mathrm{rev}, \mathrm{src})$; or via `walk_to_mid` on `M, 2` if $j=1$, then step $R$ onto `2` and $L$ writing `2` into $(\mathrm{rzm}, \mathrm{src})$).
  - For each $s$ that is $\mathrm{DECJZ}(1, s_z, s_p)$, run `walk_mid_to_sep` from $(\mathrm{rzm}, s)$ and step $R$ over $h' \in \mathcal{H}$ into $(\mathrm{rev}, s)$.

**Co-determinism check:** Every $(\mathrm{fwd}, s')$ is entered moving $R$ writing a distinct history symbol $h \in \mathcal{H}$ (since $\tau_0$ enters only $s_0$, which has in-degree $0$, and each $H_{s,\alpha}$ is unique). Every $(\mathrm{rev}, s)$ is entered either: (i) for $s = s_{\mathrm{halt}}$, uniquely from `fwd_h_exit`; (ii) for $s = \mathrm{INC}(0, s')$, uniquely from `del_after` of $H_{s,i}$; (iii) for $s = \mathrm{INC}(1, s')$, uniquely from `rbh` of $H_{s,i}$ (writing distinct $h' \in \mathcal{H}$); (iv) for $s = \mathrm{DECJZ}(0, s_z, s_p)$, moving $L$ writing `M` (from $H_{s,z}$) or `1` (from $H_{s,p}$), which are disjoint; (v) for $s = \mathrm{DECJZ}(1, s_z, s_p)$, uniquely from `rbh(s)` (writing distinct $h' \in \mathcal{H}$), where `rzm(s)` is entered moving $L$ writing `E` (from $H_{s,z}$) or `2` (from $H_{s,p}$), which are disjoint. All other states belong to private macro namespaces with disjoint incoming write symbols and uniform incoming directions. Thus $T_{\mathcal{M}}$ is reversible.

**Lemma 2 (Halting equivalence).** $T_{\mathcal{M}}$ halts from $C_0$ (in $C_{\mathrm{halt}}$, in $t \ge 1$ steps) if and only if $\mathcal{M}$ halts from $(s_0, 0, 0)$.

*Proof.* By straightforward induction on the instructions of $\mathcal{M}$, Stage 1 maintains the exact tape invariant $\vdash \tau_0 h_1 \cdots h_m : \mathtt{1}^{c_0} M \mathtt{2}^{c_1} E$ with head at `:`, and never steps onto cell $0$ ($\vdash$). If $\mathcal{M}$ never halts, Stage 1 never enters $(\mathrm{fwd}, s_{\mathrm{halt}})$, so $q_{\mathrm{halt}}$ is never reached. If $\mathcal{M}$ halts after $m \ge 1$ steps, Stage 1 enters $(\mathrm{rev}, s_{\mathrm{halt}})$ with exact history $h_1 \cdots h_m$ and final counters $(c_0^{(m)}, c_1^{(m)})$. By reverse induction for $k = m, m-1, \dots, 0$, each Stage 3 iteration pops $h_k$ and applies the exact inverse counter update, restoring $\vdash \tau_0 h_1 \cdots h_{k-1} : \mathtt{1}^{c_0^{(k-1)}} M \mathtt{2}^{c_1^{(k-1)}} E$ at $(\mathrm{rev}, s_{k-1})$. At $k = 0$, the tape is $\vdash \tau_0 : M E$, which `fin1`–`fin5` and `q_halt` erase to $C_{\mathrm{halt}} = \vdash q_{\mathrm{halt}} \Box$. $\square$

---

## 3. Reduction to Axiom 13 for Bounded Deterministic Two-Tape Automata

Let $\Sigma_C := \Gamma \cup Q$, let $\#, \mathtt{0}, \mathtt{1}, +, -, a, b$ be pairwise distinct fresh symbols disjoint from $\Sigma_C$ (using distinct tags `t0`, `t1` in place of `0`, `1` so there is no clash with $\mathtt{1}$ in $\Gamma$; we write `t0`, `t1` below), and set
$$A := \{\mathtt{t0}, \mathtt{t1}, \#, +, -, a, b\} \cup \Sigma_C.$$

Define the regular languages:
- $X := \big\{ D_0 \# D_1 \# \cdots \# D_{t-1} \# D_t \# \;:\; t \ge 1,\; D_0 = C_0,\; D_t = C_{\mathrm{halt}},\; \text{and } D_i \in \mathrm{dom}(\mathrm{step}) \text{ for all } 1 \le i < t \big\}$,
- $Y := (\Sigma_C^+ \#)^+$.

Note that $C_0 \in \mathrm{dom}(\mathrm{step})$ (since $q_{\mathrm{init}}$ transitions right), so $D_i \in \mathrm{dom}(\mathrm{step})$ for every $0 \le i < t$ whenever $u = D_0 \# \cdots \# D_t \# \in X$. Define the two maps $f, g : X \to Y$ by:
$$f(D_0 \# D_1 \# \cdots \# D_{t-1} \# D_t \#) := \mathrm{step}(D_0) \# \mathrm{step}(D_1) \# \cdots \# \mathrm{step}(D_{t-1}) \#,$$
$$g(D_0 \# D_1 \# \cdots \# D_{t-1} \# D_t \#) := D_1 \# D_2 \# \cdots \# D_{t-1} \# D_t \#.$$

**Properties of $f$ and $g$:**
1. **Injectivity:** $g$ strips the fixed prefix $C_0 \#$, so $g$ is injective. If $f(u) = f(u')$, counting $\#$'s gives $t = t'$, Lemma 1(1) gives $D_i = D'_i$ for all $0 \le i < t$, and $D_t = C_{\mathrm{halt}} = D'_{t'}$, so $u = u'$. Thus $f$ is injective.
2. **Regular images:**
   - $f(X) = \{\mathrm{step}(C_0) \#\} \cdot (S_{\mathrm{img}} \#)^*$, which is regular by Lemma 1(2).
   - $g(X) = (\mathrm{dom}(\mathrm{step}) \#)^* \cdot \{C_{\mathrm{halt}} \#\}$, which is regular.
   - Both $Y \setminus f(X)$ and $Y \setminus g(X)$ are regular, and both are nonempty (e.g., $\vdash \# \in Y \setminus (f(X) \cup g(X))$ since $\vdash \#$ contains no state symbol).
3. **Fixed-point equivalence:** Define $H := g^{-1} \circ f$ on $f^{-1}(f(X) \cap g(X)) \subseteq X$. For $u = D_0 \# \cdots \# D_t \# \in X$, $H(u)$ is defined iff $\mathrm{step}(D_i) \in \mathrm{dom}(\mathrm{step})$ for all $0 \le i \le t - 2$ and $\mathrm{step}(D_{t-1}) = C_{\mathrm{halt}}$, in which case
   $$H(D_0 \# D_1 \# \cdots \# D_t \#) = C_0 \# \mathrm{step}(D_0) \# \mathrm{step}(D_1) \# \cdots \# \mathrm{step}(D_{t-1}) \#.$$

**Lemma 3.** For every integer $m \ge 1$, there exists $u \in X$ such that $H^m(u) = u$ if and only if $T_{\mathcal{M}}$ halts from $C_0$.

*Proof.* ($\Leftarrow$) If $T_{\mathcal{M}}$ halts in $t \ge 1$ steps, let $u = C_0 \# C_1 \# \cdots \# C_t \#$ with $C_i = \mathrm{step}^i(C_0)$ and $C_t = C_{\mathrm{halt}}$. Since $q_{\mathrm{halt}}$ has no outgoing transitions, $C_i \in \mathrm{dom}(\mathrm{step})$ for all $0 \le i < t$, so $u \in X$. Then $H(u) = C_0 \# \mathrm{step}(C_0) \# \cdots \# \mathrm{step}(C_{t-1}) \# = u$, and hence $H^m(u) = u$ for every $m \ge 1$.

($\Rightarrow$) Suppose $u = D_0 \# \cdots \# D_t \# \in X$ satisfies $H^m(u) = u$ for some $m \ge 1$. For each $0 \le r \le m$, write $H^r(u) = D_0^{(r)} \# \cdots \# D_t^{(r)} \# \in X$. Then $D_0^{(r)} = C_0$ for all $r$, and $D_i^{(r)} = \mathrm{step}(D_{i-1}^{(r-1)})$ for all $1 \le r \le m$ and $1 \le i \le t$. By induction on $j = 0, 1, \dots, t$:
- $j = 0$: $D_0 = C_0 = \mathrm{step}^0(C_0)$.
- $1 \le j \le m$: $D_j = D_j^{(m)} = \mathrm{step}(D_{j-1}^{(m-1)}) = \cdots = \mathrm{step}^j(D_0^{(m-j)}) = \mathrm{step}^j(C_0)$.
- $m < j \le t$: $D_j = D_j^{(m)} = \mathrm{step}^m(D_{j-m}^{(0)}) = \mathrm{step}^m(D_{j-m}) = \mathrm{step}^m(\mathrm{step}^{j-m}(C_0)) = \mathrm{step}^j(C_0)$.

In particular, $C_{\mathrm{halt}} = D_t = \mathrm{step}^t(C_0)$, so $T_{\mathcal{M}}$ halts from $C_0$. $\square$

### 3.1 The Word Acceptor $W$ and Multiplier Automata $\{M_x\}_{x \in A \sqcup \{\epsilon\}}$

Define the regular language
$$L := \mathtt{t0}\cdot X \;\sqcup\; \mathtt{t1}\cdot Y \;\sqcup\; \mathtt{t1}\cdot (Y \setminus f(X))\cdot +^+ \;\sqcup\; \mathtt{t1}\cdot (Y \setminus g(X))\cdot -^+$$
and let $W$ be a DFA recognizing $L$. (Since $X$, $Y$, $f(X)$, and $g(X)$ are regular, $L$ is regular and $W$ is effectively computable from $\mathcal{M}$.)

Define two fixed-point-free involutions $\varphi_a, \varphi_b : L \to L$:
- $\varphi_a$ swaps:
  1. $\mathtt{t0}\cdot u \leftrightarrow \mathtt{t1}\cdot f(u)$ for every $u \in X$;
  2. $\mathtt{t1}\cdot y \leftrightarrow \mathtt{t1}\cdot y\cdot +$ for every $y \in Y \setminus f(X)$;
  3. $\mathtt{t1}\cdot y\cdot +^{2r} \leftrightarrow \mathtt{t1}\cdot y\cdot +^{2r+1}$ for every $y \in Y \setminus f(X)$ and $r \ge 1$;
  4. $\mathtt{t1}\cdot y\cdot -^{2r-1} \leftrightarrow \mathtt{t1}\cdot y\cdot -^{2r}$ for every $y \in Y \setminus g(X)$ and $r \ge 1$.
- $\varphi_b$ swaps:
  1. $\mathtt{t0}\cdot u \leftrightarrow \mathtt{t1}\cdot g(u)$ for every $u \in X$;
  2. $\mathtt{t1}\cdot y \leftrightarrow \mathtt{t1}\cdot y\cdot -$ for every $y \in Y \setminus g(X)$;
  3. $\mathtt{t1}\cdot y\cdot -^{2r} \leftrightarrow \mathtt{t1}\cdot y\cdot -^{2r+1}$ for every $y \in Y \setminus g(X)$ and $r \ge 1$;
  4. $\mathtt{t1}\cdot y\cdot +^{2r-1} \leftrightarrow \mathtt{t1}\cdot y\cdot +^{2r}$ for every $y \in Y \setminus f(X)$ and $r \ge 1$.

Because $f, g$ are injective, the four pieces of each involution partition $L$ into disjoint $2$-element orbits. Hence $\varphi_a$ and $\varphi_b$ are fixed-point-free involutions (in particular, bijections) on $L$. For every $x \in A \setminus \{a, b\}$, set $\varphi_x := \mathrm{id}_L$, and set $L_\epsilon := \Delta_L = \{(z, z) : z \in L\}$.

**Lemma 4 (Bounded sorted deterministic realizability).** There are effectively computable $6$-bounded sorted partial deterministic two-tape automata $M_\epsilon$ recognizing $\Delta_L$ and $M_x$ recognizing $\{(z, \varphi_x(z)) : z \in L\}$ for every $x \in A$.

*Proof.*
- For $x \in \{\epsilon\} \cup (A \setminus \{a, b\})$: $M_x$ alternates $S_1^\emptyset \leftrightarrow S_2^\emptyset$ reading identical symbols while simulating $W$ to verify membership in $L$, then reads $(\$, \$)$ to $s^\$$. It is $1$-bounded, sorted, and partial deterministic.
- For $M_a$ (and symmetrically $M_b$, exchanging $f \leftrightarrow g$ and $+ \leftrightarrow -$):
  1. Start in $S_1^\emptyset$, branching on the first letter of tape 1 ($\mathtt{t0}$ or $\mathtt{t1}$).
  2. **Branch $\mathtt{t0}$ (pairs $(\mathtt{t0}\cdot u, \mathtt{t1}\cdot f(u))$):** Read $\mathtt{t1}$ on tape 2. Verify the fixed initial block $D_0 \# = \vdash q_{\mathrm{init}} \Box \#$ on tape 1 ($4$ consecutive reads on tape 1) and the fixed word $\mathrm{step}(C_0) \# = \vdash \tau_0 \mathrm{init1} \Box \#$ on tape 2 ($5$ consecutive reads on tape 2). Then loop over blocks $i \ge 1$: read $\vdash$ from tape 1; read the next symbol $y$:
     - If $y = q_{\mathrm{halt}}$: verify the next two symbols on tape 1 are $\Box, \#$ ($4$ consecutive reads on tape 1), then read $\$, \$$ and accept in $s^\$$.
     - Otherwise copy non-state symbols in $\Gamma_0 \cup \{\Box\}$ using a $1$-symbol lookahead buffer `prev` (initially $\vdash$, tracking `at_cell1` = whether only `prev = ⊢` preceded the state), verifying `prev` on tape 2 ($1$-to-$1$). When a state $q \in Q \setminus \{q_{\mathrm{halt}}\}$ arrives on tape 1, read the scanned symbol $a \in \Gamma_0 \cup \{\Box\}$ ($2$ consecutive reads on tape 1), verify $(q, a) \mapsto (q', b, d) \in \delta_T$ (rejecting if $d = L$ and `at_cell1` is true).
       - If $d = R$: verify `prev, b, q'` on tape 2 ($3$ reads on tape 2), then read $c$ from tape 1: if $c = \#$, verify $\Box, \#$ on tape 2 ($2$ reads) and end the block; else verify $c$ on tape 2 and copy the remaining symbols of $\Gamma_0 \cup \{\Box\}$ $1$-to-$1$ until $\#$, verifying the last symbol before $\#$ is $\neq \Box$.
       - If $d = L$: verify `q', prev` on tape 2 ($2$ reads on tape 2), then read $c$ from tape 1: if $c = \#$ and $b = \Box$, verify $\#$ on tape 2 ($1$ read) and end the block; if $c = \#$ and $b \neq \Box$, verify $b, \#$ on tape 2 ($2$ reads) and end the block; else verify $b, c$ on tape 2 ($2$ reads) and copy the remaining symbols of $\Gamma_0 \cup \{\Box\}$ $1$-to-$1$ until $\#$, verifying the last symbol before $\#$ is $\neq \Box$.
     - After each block (except $C_{\mathrm{halt}} \#$), loop to the next block on tape 1.
     Every transition is uniquely determined by the current state and scanned symbol, and no single $S_i^V$ contains a path of more than $5$ transitions (at most $5$ non-$\$$ reads on the fixed block $\mathrm{step}(C_0)\#$, and at most $4$ non-$\$$ reads on all other blocks; in particular, at most $5$ consecutive letters in $A$, and at most $6$ counting $\$$ as a letter).
  3. **Branch $\mathtt{t1}$:** Read the first letter of tape 2:
     - If $\mathtt{t0}$: run the tape-swapped copy ($S_1^V \leftrightarrow S_2^V$) of Branch $\mathtt{t0}$, recognizing $\{(\mathtt{t1}\cdot f(u), \mathtt{t0}\cdot u) : u \in X\}$.
     - If $\mathtt{t1}$: read $y \in Y$ synchronously on both tapes while simulating the product DFA for $(f(X), g(X))$ (and verifying $y \in Y$). Upon completing a block $\#$ and peeking the next symbol on tape 1:
       - If in $\Sigma_C$: continue copying $y$.
       - If $\$$: verify $y \notin f(X)$, then read $+$ and $\$$ on tape 2 and accept.
       - If $+$: verify $y \notin f(X)$. Read tape 2: if $\$$, read $\$$ on tape 1 and accept (pairs $(\mathtt{t1} y +, \mathtt{t1} y)$); if $+$, enter parity mode with `parity = 1` and copy $(+, +)$ pairs toggling `parity`, accepting on $(\$, +\$)$ or $(+\$, \$)$ only when `parity = 0` (pairs $(\mathtt{t1} y +^{2r}, \mathtt{t1} y +^{2r+1})$ and swaps for $r \ge 1$).
       - If $-$: verify $y \notin g(X)$. Read $-$ on tape 2, enter parity mode with `parity = 1`, copy $(-, -)$ pairs toggling `parity`, accepting on $(\$, -\$)$ or $(-\$, \$)$ only when `parity = 1` (pairs $(\mathtt{t1} y -^{2r-1}, \mathtt{t1} y -^{2r})$ and swaps for $r \ge 1$).
     All transitions in this branch are deterministic, sorted, and read at most $2$ consecutive letters (including $\$$).

Since all branches split on the first letter of tape 1 and (for $\mathtt{t1}$) the first letter of tape 2, $M_a$ (and symmetrically $M_b$) is a sorted partial deterministic $6$-bounded (both on letters in $A$ and counting $\$$; specifically $M_a$ is $5$-bounded and $M_b$ is $6$-bounded due to reading `t0`, `C_0#`, and the first symbol of `D_1` consecutively on tape 2) two-tape automaton recognizing $\{(z, \varphi_a(z)) : z \in L\}$. $\square$

---

## 4. Main Theorem

**Theorem ($\Pi_1^0$-completeness of Axiom 13).** Axiom 13 of Theorem `\ref{Axioms}` in `arXiv:1010.3039v1` is $\Pi_1^0$-complete (hence undecidable) for bounded sorted partial deterministic two-tape automata, even when Axioms 1–11 all hold and $L_\epsilon = \Delta_L$.

*Proof.* **Membership in $\Pi_1^0$:** By Theorem `\ref{PartiallyDecidable}` (`Asynchronous.tex:676`), the negation of Axiom 13 (under Axiom 9, which holds here and is decidable by Lemma `\ref{1269}`) is partially decidable (r.e.). More directly, given $(W, \{M_x\})$ satisfying Axioms 1–11, one enumerates all $w \in A^{\le 2c+2k}$ and pairs $(u, v) \in L \times L$ and checks whether $[u]\varphi_w = [u]$ and $[v]\varphi_w \neq [v]$ using the decidable membership test for $M_x$ and $M_\epsilon$ (together with projection regularity as in `Asynchronous.tex:720`). Thus Axiom 13 is in $\Pi_1^0$.

**$\Pi_1^0$-hardness:** Given a 2-counter machine $\mathcal{M}$ (w.l.o.g. $s_0 \neq s_{\mathrm{halt}}$, $s_0$ in-degree $0$), construct $(A, W, \{M_x\}_{x \in A \sqcup \{\epsilon\}})$ as in Sections 2–3. By Lemma 4, all automata are sorted, partial deterministic, and bounded ($k \le 6$, both on $A$ and counting $\$$).

- **Axioms 1–11 hold:**
  - Axiom 1: $\mathtt{t1}\cdot \vdash \# \in L$, so $L \neq \emptyset$.
  - Axiom 2: By construction, $L_\epsilon = \Delta_L \subseteq L \times L$ and $L_x = \{(z, \varphi_x(z)) : z \in L\} \subseteq L \times L$.
  - Axioms 3–5: $L_\epsilon = \Delta_L$ is reflexive, symmetric, and transitive.
  - Axioms 6–11: Each $\varphi_x : L \to L$ is a bijection and $L_\epsilon = \Delta_L$, so each $L_x$ is the graph of a bijection on $X = L$.

- **Axiom 13 holds $\iff$ $\mathcal{M}$ does not halt:**
  Let $w \in A^*$ be any word with $|w| \le 2c + 2k$. Since $\varphi_x = \mathrm{id}_L$ for all $x \in A \setminus \{a, b\}$, we have $\varphi_w = \varphi_{w'}$ where $w' \in \{a, b\}^*$ is obtained from $w$ by deleting all letters in $A \setminus \{a, b\}$. Since $\varphi_a^2 = \varphi_b^2 = \mathrm{id}_L$, canceling adjacent pairs $aa$ and $bb$ reduces $w'$ to a unique alternating word $\tilde{w} \in \{\epsilon, a, b, ab, ba, aba, bab, \dots\}$ with $\varphi_w = \varphi_{\tilde{w}}$.
  1. If $\tilde{w} = \epsilon$: then $\varphi_w = \mathrm{id}_L$, so $(\forall u)([u]\varphi_w = [u])$ holds.
  2. If $|\tilde{w}|$ is odd: then $\tilde{w} = \gamma x \gamma^{-1}$ for some $x \in \{a, b\}$ and $\gamma \in \{a, b\}^*$. Since $\varphi_x$ is fixed-point-free, so is $\varphi_w = \varphi_\gamma \varphi_x \varphi_\gamma^{-1}$; thus $(\exists u)([u]\varphi_w = [u])$ is false and the implication holds vacuously.
  3. If $|\tilde{w}| = 2m$ is even and positive ($m \ge 1$): then $\tilde{w}$ is either $(ab)^m$ or $(ba)^m = ((ab)^m)^{-1}$, so $\varphi_w$ has a fixed point iff $\varphi_{ab}^m$ has a fixed point (where we write $\varphi_{ab} := \varphi_b \circ \varphi_a$, acting on the right as $[z]\varphi_{ab} = \varphi_b(\varphi_a(z))$).
     - Pick $y_0 := \vdash \# \in Y \setminus (f(X) \cup g(X))$. Under the right action of $\varphi_a, \varphi_b$, the orbit of $\mathtt{t1}\cdot y_0$ is the bi-infinite alternating path
       $$\cdots \stackrel{b}{\longleftrightarrow} \mathtt{t1} y_0 -^2 \stackrel{a}{\longleftrightarrow} \mathtt{t1} y_0 - \stackrel{b}{\longleftrightarrow} \mathtt{t1} y_0 \stackrel{a}{\longleftrightarrow} \mathtt{t1} y_0 + \stackrel{b}{\longleftrightarrow} \mathtt{t1} y_0 +^2 \stackrel{a}{\longleftrightarrow} \cdots,$$
       where $\varphi_b(\mathtt{t1} y_0) = \mathtt{t1} y_0 -$, $\varphi_a(\mathtt{t1} y_0 -) = \mathtt{t1} y_0 -^2$, $\varphi_b(\mathtt{t1} y_0 -^2) = \mathtt{t1} y_0 -^3$, etc., and $\varphi_a(\mathtt{t1} y_0) = \mathtt{t1} y_0 +$, $\varphi_b(\mathtt{t1} y_0 +) = \mathtt{t1} y_0 +^2$, $\varphi_a(\mathtt{t1} y_0 +^2) = \mathtt{t1} y_0 +^3$, etc. So $(\mathtt{t1} y_0)\varphi_{ab}^m = \mathtt{t1} y_0 +^{2m} \neq \mathtt{t1} y_0$! Thus $(\forall u)([u]\varphi_w = [u])$ is always **false** for every even positive $|\tilde{w}|$.
     - Next, examine the connected components of the bipartite edge-colored graph $(L, \varphi_a \sqcup \varphi_b)$ (where every vertex has one $a$-edge and one $b$-edge, no self-loops). For every $y \in Y \setminus f(X)$, the vertices $\{\mathtt{t1} y +^r : r \ge 1\}$ form an infinite ray
       $$\mathtt{t1} y \stackrel{a}{\longleftrightarrow} \mathtt{t1} y + \stackrel{b}{\longleftrightarrow} \mathtt{t1} y +^2 \stackrel{a}{\longleftrightarrow} \mathtt{t1} y +^3 \stackrel{b}{\longleftrightarrow} \cdots$$
       with no other edges; symmetrically, for every $y \in Y \setminus g(X)$, the vertices $\{\mathtt{t1} y -^r : r \ge 1\}$ form an infinite ray attached to $\mathtt{t1} y$ by a $b$-edge. Because every component containing a vertex of $\mathtt{t1}(Y \setminus f(X)) +^+$ or $\mathtt{t1}(Y \setminus g(X)) -^+$ is a tree (in fact, a path that is infinite in at least that direction), no finite cycle can visit any vertex outside $\mathtt{t0}\cdot X \sqcup \mathtt{t1}\cdot (f(X) \cap g(X))$.
     - Therefore, $\varphi_{ab}^m(z) = z$ implies $z \in \mathtt{t0}\cdot X$ or $z \in \mathtt{t1}\cdot (f(X) \cap g(X))$. In the second case, $z' := \varphi_a(z) \in \mathtt{t0}\cdot X$ also satisfies $\varphi_{ba}^m(z') = z'$, hence $\varphi_{ab}^m(z') = z'$. Thus $\varphi_{ab}^m$ has a fixed point on $L$ iff it has a fixed point $\mathtt{t0}\cdot u$ with $u \in X$, and every intermediate vertex along the cycle stays in $\mathtt{t0}\cdot X \sqcup \mathtt{t1}\cdot (f(X) \cap g(X))$.
     - On such a cycle, each application of $\varphi_{ab} = \varphi_b \circ \varphi_a$ maps $\mathtt{t0}\cdot u' \mapsto \mathtt{t1}\cdot f(u') \mapsto \mathtt{t0}\cdot g^{-1}(f(u')) = \mathtt{t0}\cdot H(u')$. Hence $\varphi_{ab}^m(\mathtt{t0}\cdot u) = \mathtt{t0}\cdot u$ iff $H^m(u) = u$.
     - By Lemma 3 and Lemma 2, such a $u \in X$ exists iff $\mathcal{M}$ halts!

Finally, note that $w_0 = ab$ has length $2 \le 2c + 2k$ (since $c \ge 2$ and $k \ge 1$). Therefore:
- If $\mathcal{M}$ **halts**, then for $w_0 = ab$ ($|w_0| = 2 \le 2c + 2k$), $(\exists u)([u]\varphi_{ab} = [u])$ is true while $(\forall u)([u]\varphi_{ab} = [u])$ is false, so **Axiom 13 fails**.
- If $\mathcal{M}$ **does not halt**, then for every $w \in A^{\le 2c + 2k}$ (Cases 1, 2, 3), Axiom 13 holds!

Since halting of $\mathcal{M}$ is $\Sigma_1^0$-complete, Axiom 13 is $\Pi_1^0$-complete. $\square$

---

## 5. Mechanical Verification

The pure-stdlib integer script [verify.py](verify.py) (zero floats, zero divisions/powers) checks:
1. **Reversible 1-tape TM compiler** (`build_rev_tm`): verifies determinism, co-determinism (unique entering direction & distinct written symbols per target state), $\vdash$-preservation, and halting/non-halting equivalence on 6 two-counter machines (including both counters $>0$, zero and positive `DECJZ` branches, loops, immediate halt, and non-halting loop), plus exact bijection $\mathrm{step} : \mathrm{dom}(\mathrm{step}) \leftrightarrow S_{\mathrm{img}}$ against the explicit regular recognizer for $S_{\mathrm{img}}$ on all reachable and perturbed canonical configurations.
2. **Explicit sorted partial deterministic bounded two-tape automata** ($W, M_\epsilon, M_a, M_b, M_x$) built directly from the reversible TM $T_{\mathcal{M}}$:
   - verifies Monks's exact sorted partition $S_1^\emptyset, S_2^\emptyset, S_1^{\{2\}}, S_2^{\{1\}}, S_f^{\{1,2\}}$, $\$$-transition rules, partial determinism, and exact longest monochromatic path length ($k = 5$ for $M_a$, $k = 6$ for $M_b$, both on non-$\$$ transitions and including $\$$);
   - checks exact agreement of $L(M_a), L(M_b)$ with $\{(z, \varphi_a(z))\}, \{(z, \varphi_b(z))\}$ on exhaustive test suites (including malformed pairs, invalid transitions, non-canonical trailing blanks, `at_cell1` left-move rejections, $f(X)/g(X)$ boundaries, and $+^r / -^r$ rays for $r = 0..6$);
   - verifies Axioms 1–11 hold on the sampled universe, Axiom 13 fails with $w = ab$ ($|w| = 2 \le 2c + 2k$) on halting machines (producing the exact halting cycle $\mathtt{t0}\cdot u \leftrightarrow \mathtt{t1}\cdot f(u)$), and checks Lemma 3 ($H^m(u) = u \implies$ halting) for $m = 1..5$.
