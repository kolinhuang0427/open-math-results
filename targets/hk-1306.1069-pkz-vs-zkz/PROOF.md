# Proof: Nondeterministic $\mathcal{P}(\mathcal{Z})$ Cannot Be Simulated by Nondeterministic $\mathcal{Z}(\mathcal{Z})$

**Target:** Heußner & Kartzow, *"Reachability in Higher-Order-Counters"*, `arXiv:1306.1069v1` (*MFCS 2013*, LNCS 8087), Appendix A (`\label{app:Storage_Equivs_Long}`), **Problem 1, Item 1** (`paper.tex` lines 3082–3086):
> *Is there some nondeterministic $\mathcal{P}^k(\mathcal{Z})$ automaton that cannot be simulated by any nondeterministic $\mathcal{Z}^k(\mathcal{Z})$ automaton?*

**Answer:** **YES** (proved at level $k = 1$, i.e., $\mathcal{P}(\mathcal{Z})$ vs. $\mathcal{Z}(\mathcal{Z})$).

Specifically, we exhibit a concrete 5-state **1-way deterministic, $\varepsilon$-free** $\mathcal{P}(\mathcal{Z})$ automaton $\mathcal{M}$ accepting a language $L^*_{\$}$ (and accepting with minimal outer stack height $1$ in its single final state $q_f$) such that **no 1-way nondeterministic** $\mathcal{Z}(\mathcal{Z})$ automaton (with any finite state set, arbitrary $\varepsilon$-transitions, and final-state acceptance) accepts $L^*_{\$}$.

Since simulation in the paper (`paper.tex` lines 2935–2938) requires recognizing the same language *and* generating the same configuration graph after $\varepsilon$-contraction, ruling out language acceptance is strictly stronger than ruling out simulation (and in particular rules out $\mathcal{P}(\mathcal{Z}) \preceq_N \mathcal{Z}(\mathcal{Z})$ and answers Item 1 for $r = 1$ in the affirmative).

*(Scope note: Item 1 is settled at $k = 1$ for 1-way automata under the paper's standard final-state acceptance model in Definition 2, lines 440–457. For $k = 0$, $\mathcal{P}^0(\mathcal{Z}) = \mathcal{Z} = \mathcal{Z}^0(\mathcal{Z})$ trivially; we do not separately prove the $k \ge 2$ fixed-$k$ separation or the 2-way case, nor Item 2.)*

---

## 1. Storage Models and Separating Language

Fix the input alphabet $\Sigma = \{a, 0, 1, \#, c, \$\}$ and define
$$
L^*_{\$} := \bigl\{\, a^n u \# c^d u^R \$ \;\big|\; n, d \in \mathbb{N},\; u \in \{0,1\}^*,\; d \le n \,\bigr\},
$$
where $u^R$ denotes the reversal of $u$ and $\mathbb{N} = \{0, 1, 2, \dots\}$.

Recall from `paper.tex` lines 409–492 that $\mathcal{Z} = \mathcal{P}_{\{\bot\}}$ has configurations $\{\bot\}^+$, initial configuration $\bot$, single trivial test $\mathsf{top}_\bot$, and operations $\mathsf{push}_\bot$, $\mathsf{pop}$ (undefined on $\bot$), and $\mathsf{id}$. Identifying $\bot^{v+1} \leftrightarrow v \in \mathbb{N}$ gives:
- $\mathcal{Z}$ has configuration set $\mathbb{N}$, initial configuration $0$, trivial test $\mathsf{top}_\bot \equiv \mathrm{true}$, and operations $\mathsf{inc}(v) = v+1$, $\mathsf{dec}(v) = v-1$ (undefined for $v = 0$), and $\mathsf{id}(v) = v$.
- $\mathcal{P}(\mathcal{Z}) = \mathcal{P}_{\{\bot, 0, 1\}}(\mathcal{Z})$ has configurations $(\{\bot, 0, 1\} \times \mathbb{N})^+$, initial configuration $(\bot, 0)$, tests $\mathsf{top}_\sigma$ ($\sigma \in \{\bot, 0, 1\}$) and $\mathit{test}(\mathsf{top}_\bot) \equiv \mathrm{true}$, and operations $\mathsf{push}_{\tau, f}$, $\mathsf{stay}_f$ ($f \in \{\mathsf{id}, \mathsf{inc}, \mathsf{dec}\}$), and $\mathsf{pop}$ (undefined on height $1$).
- $\mathcal{Z}(\mathcal{Z}) = \mathcal{P}_{\{\bot\}}(\mathcal{Z})$ (dropping the redundant first component $\bot$) has configurations $\mathbb{N}^+$, initial configuration $(0)$, tests $\mathsf{top}_\bot \equiv \mathrm{true}$ and $\mathit{test}(\mathsf{top}_\bot) \equiv \mathrm{true}$ (so $\mathcal{Z}(\mathcal{Z})$ is **test-free**), and the seven operations
  $$
  F' = \bigl\{\, \mathsf{stay}_{\mathsf{id}},\, \mathsf{stay}_{\mathsf{inc}},\, \mathsf{stay}_{\mathsf{dec}},\, \mathsf{push}_{\bot, \mathsf{id}},\, \mathsf{push}_{\bot, \mathsf{inc}},\, \mathsf{push}_{\bot, \mathsf{dec}},\, \mathsf{pop} \,\bigr\}.
  $$
  For $\sigma = \beta(v)$ with $\beta \in \mathbb{N}^*$ and $v \in \mathbb{N}$: $\mathsf{stay}_f(\beta(v)) = \beta(f(v))$, $\mathsf{push}_{\bot, f}(\beta(v)) = \beta(v)(f(v))$ (undefined when $f(v)$ is undefined), and $\mathsf{pop}(\beta(v)) = \beta$ when $\beta \neq \varepsilon$ (undefined when $\beta = \varepsilon$). We write $|\sigma| = h$ for the height (length) of $\sigma = (v_1, \dots, v_h)$, with $\sigma[1] = v_1$ (bottom) and $\sigma[h] = v_h$ (top).

---

## 2. Upper Bound: $L^*_{\$} \in L(\mathcal{P}(\mathcal{Z}))$

Define the 5-state $\mathcal{P}(\mathcal{Z})$ automaton $\mathcal{M} = (Q, q_0, q_f, \Delta)$ with $Q = \{q_0, q_1, q_2, q_3, q_f\}$, initial configuration $(q_0, (\bot, 0))$, final state $q_f$, and transitions (ignoring the trivial test $\mathit{test}(\mathsf{top}_\bot) = \mathrm{true}$ and leaving $\mathsf{top}_\sigma$ unconstrained where omitted):

1. $(q_0, \text{any}, a, q_0, \mathsf{stay}_{\mathsf{inc}})$
2. $(q_0, \text{any}, b, q_1, \mathsf{push}_{b, \mathsf{id}})$ and $(q_1, \text{any}, b, q_1, \mathsf{push}_{b, \mathsf{id}})$ for each $b \in \{0, 1\}$
3. $(q_0, \text{any}, \#, q_2, \mathsf{stay}_{\mathsf{id}})$ and $(q_1, \text{any}, \#, q_2, \mathsf{stay}_{\mathsf{id}})$
4. $(q_2, \text{any}, c, q_2, \mathsf{stay}_{\mathsf{dec}})$
5. $(q_2, \mathsf{top}_b, b, q_3, \mathsf{pop})$ and $(q_3, \mathsf{top}_b, b, q_3, \mathsf{pop})$ for each $b \in \{0, 1\}$
6. $(q_2, \mathsf{top}_\bot, \$, q_f, \mathsf{stay}_{\mathsf{id}})$ and $(q_3, \mathsf{top}_\bot, \$, q_f, \mathsf{stay}_{\mathsf{id}})$

There are no outgoing transitions from $q_f$ and no $\varepsilon$-transitions. Moreover, for each pair `(state, top symbol)` and input symbol, at most one transition is defined, so $\mathcal{M}$ is deterministic.

**Correctness.** The state transitions enforce that any accepted word has the form $a^n u \# c^d v \$$ with $n, d \in \mathbb{N}$ and $u, v \in \{0, 1\}^*$.
- If $u = \varepsilon$: after reading $a^n \#$, the configuration is $(q_2, (\bot, n))$. Reading $c^d$ succeeds iff $d \le n$, leaving $(q_2, (\bot, n-d))$. The top symbol is $\bot$, so no transition on $\{0, 1\}$ is applicable, and reading $\$$ enters $q_f$ iff $v = \varepsilon = u^R$. The accepting stack is $(\bot, n-d)$ (height $1$).
- If $u = b_1 \cdots b_t$ ($t \ge 1$): after reading $a^n u \#$, the configuration is $(q_2, (\bot, n)(b_1, n) \cdots (b_t, n))$. Reading $c^d$ decrements only the top entry and succeeds iff $d \le n$, leaving $(q_2, (\bot, n)(b_1, n) \cdots (b_t, n-d))$. Transitions of type (5) match and pop $b_t, b_{t-1}, \dots, b_1$ in reverse order; since $\bot$ appears exclusively at the bottom entry, type (6) fires precisely after all $t$ symbols of $u$ have been popped, i.e., iff $v = u^R$. The accepting configuration is $(q_f, (\bot, n))$ (height $1$).

Thus $L(\mathcal{M}) = L^*_{\$}$. $\square$

---

## 3. Structural Lemmas for $\mathcal{Z}(\mathcal{Z})$ Automata

Let $\mathcal{A} = (Q, q_0, F, \Delta)$ be any 1-way nondeterministic $\mathcal{Z}(\mathcal{Z})$ automaton (with single final state $F = \{q_f\}$ in the paper, or more generally any nonempty $F \subseteq Q$) and let $s := |Q| \ge 1$. Because $\mathcal{Z}(\mathcal{Z})$ is test-free, we discard transitions requiring any test to be $\mathrm{false}$ and write transitions as $(q, \lambda, p, o) \in Q \times (\Sigma \cup \{\varepsilon\}) \times Q \times F'$.

A run of length $\ell \ge 0$ is a sequence $\rho = ((q_0', \xi_0), (q_1', \xi_1), \dots, (q_\ell', \xi_\ell))$ together with transitions $\delta_i = (q_{i-1}', \lambda_i, q_i', o_i) \in \Delta$ such that $o_i(\xi_{i-1}) = \xi_i$ for all $1 \le i \le \ell$; the word read by $\rho$ is $\lambda_1 \cdots \lambda_\ell$. We denote the state and storage at index $i$ by $q_\rho(i)$ and $\xi_\rho(i)$ (omitting $\rho$ when clear), and write $\rho[i..j]$ for the subrun from index $i$ to index $j$ (reading $\lambda_{i+1} \cdots \lambda_j$).

### Lemma 1 (Suffix-Aligned Monotonicity)
For $\sigma = (v_1, \dots, v_h)$ and $\sigma' = (w_1, \dots, w_{h'})$ in $\mathbb{N}^+$, define $\sigma \preceq \sigma'$ iff $h \le h'$ and $v_{h-r} \le w_{h'-r}$ for all $0 \le r < h$. Then for every $o \in F'$, whenever $\sigma \preceq \sigma'$ and $o(\sigma)$ is defined, $o(\sigma')$ is also defined and $o(\sigma) \preceq o(\sigma')$. Consequently, if $\mathcal{A}$ has a run from $(q, \sigma)$ to $(p, \tau)$ reading $w$, and $\sigma \preceq \sigma'$, then applying the same sequence of transitions yields a run from $(q, \sigma')$ to $(p, \tau')$ reading $w$ with $\tau \preceq \tau'$.

*Proof.* Assume $\sigma \preceq \sigma'$ and $o(\sigma)$ is defined. Setting $r = 0$ gives $v_h \le w_{h'}$.
- $\mathsf{stay}_{\mathsf{id}}, \mathsf{stay}_{\mathsf{inc}}$: heights remain $h \le h'$, non-top entries are unchanged, and $v_h \le w_{h'}$, $v_h + 1 \le w_{h'} + 1$.
- $\mathsf{stay}_{\mathsf{dec}}$: definedness on $\sigma$ gives $v_h \ge 1$, so $w_{h'} \ge v_h \ge 1$; thus $o(\sigma')$ is defined and $v_h - 1 \le w_{h'} - 1$.
- $\mathsf{push}_{\bot, f}$ ($f \in \{\mathsf{id}, \mathsf{inc}, \mathsf{dec}\}$): definedness on $\sigma$ ensures $f(v_h)$ is defined, hence $f(w_{h'})$ is defined and $f(v_h) \le f(w_{h'})$ as above. Heights become $h+1 \le h'+1$, the new top entries ($r = 0$) satisfy $f(v_h) \le f(w_{h'})$, and for $1 \le r < h+1$ the entries are $v_{h-(r-1)} \le w_{h'-(r-1)}$.
- $\mathsf{pop}$: definedness on $\sigma$ gives $h \ge 2$, hence $h' \ge h \ge 2$, so $\mathsf{pop}(\sigma')$ is defined. Heights become $h-1 \le h'-1$, and for $0 \le r < h-1$, $v_{(h-1)-r} = v_{h-(r+1)} \le w_{h'-(r+1)} = w_{(h'-1)-r}$.

The run statement follows by induction on run length since tests are trivial. $\square$

### Lemma 2 (Prefix Replacement and Value Shift)
For $\eta = (y_1, \dots, y_m) \in \mathbb{N}^+$ and $\Delta \in \mathbb{N}$, write $\eta + \Delta := (y_1 + \Delta, \dots, y_m + \Delta)$. Suppose $\rho$ is a run of length $\ell$ reading $w$ from $(q_0', \alpha \eta_0)$ to $(q_\ell', \alpha \eta_\ell)$ such that $\xi_\rho(i) = \alpha \eta_i$ with $\eta_i \in \mathbb{N}^+$ (equivalently $|\xi_\rho(i)| \ge |\alpha| + 1$) for all $0 \le i \le \ell$, where $\alpha \in \mathbb{N}^*$. Then for every $\alpha' \in \mathbb{N}^*$ and every $\Delta \in \mathbb{N}$, applying the same sequence of transitions yields a valid run reading $w$ from $(q_0', \alpha'(\eta_0 + \Delta))$ to $(q_\ell', \alpha'(\eta_\ell + \Delta))$, with configuration $(q_\rho(i), \alpha'(\eta_i + \Delta))$ at each step $i$.

*Proof.* Check each step $1 \le i \le \ell$. Write $\eta_{i-1} = \gamma(v)$ with $\gamma \in \mathbb{N}^*$ and $v \in \mathbb{N}$.
- If $o_i = \mathsf{stay}_f$: $\eta_i = \gamma(f(v))$. Since $f(v)$ is defined and $\Delta \ge 0$, $f(v + \Delta)$ is defined and equals $f(v) + \Delta$ (for $f = \mathsf{dec}$, $v \ge 1 \implies v + \Delta \ge 1$). Thus $o_i(\alpha'(\gamma + \Delta)(v + \Delta)) = \alpha'(\gamma + \Delta)(f(v) + \Delta) = \alpha'(\eta_i + \Delta)$.
- If $o_i = \mathsf{push}_{\bot, f}$: $\eta_i = \gamma(v)(f(v))$. As above, $f(v + \Delta) = f(v) + \Delta$ is defined, so $o_i(\alpha'(\gamma + \Delta)(v + \Delta)) = \alpha'(\gamma + \Delta)(v + \Delta)(f(v) + \Delta) = \alpha'(\eta_i + \Delta)$.
- If $o_i = \mathsf{pop}$: since $|\alpha \eta_i| = |\alpha \eta_{i-1}| - 1$ and $|\eta_i| \ge 1$, we have $|\gamma| = |\eta_i| \ge 1$ and $\eta_i = \gamma$. Hence $\alpha'(\gamma + \Delta)$ is nonempty, so $\mathsf{pop}(\alpha'(\gamma + \Delta)(v + \Delta)) = \alpha'(\gamma + \Delta) = \alpha'(\eta_i + \Delta)$.

(Here $\gamma + \Delta$ denotes the empty tuple $\varepsilon$ when $\gamma = \varepsilon$.) $\square$

### Notation for Run Phases
For any word $a^n u \# c^n u^R \$$ ($n \ge 1$, $u \in \{0,1\}^t$) and any accepting run $\rho$ of $\mathcal{A}$ on it of length $T_4$, define configuration indices $0 \le T_1 < T_2 < T_3 < T_4$ by:
- $T_1$: immediately after the $n$-th $a$ is read (so $\rho[0..T_1]$ reads $a^n$);
- $T_2$: immediately after $\#$ is read (so $\rho[T_1..T_2]$ reads $u \#$);
- $T_3$: immediately after the $n$-th $c$ is read (so $\rho[T_2..T_3]$ reads $c^n$);
- $T_4$: the final index of $\rho$ (so $\rho[T_3..T_4]$ reads $u^R \$$ and $q_\rho(T_4) \in F$).

### Lemma 3 (One-Way Barrier Lemma)
Suppose $L(\mathcal{A}) = L^*_{\$}$. For every $t \ge 1$ and $C \in \mathbb{N}$, there exists $B(C, t) \in \mathbb{N}_{\ge 1}$ with the following property: for every $u \in \{0,1\}^t$, every $n \ge 2 B(C, t)$, every accepting run $\rho$ of $\mathcal{A}$ on $a^n u \# c^n u^R \$$, and every index $\tau \in [T_1, T_3]$ such that $\xi_\rho(\tau)[j] \le C$ where $j := |\xi_\rho(\tau)|$, if either
1. $\tau \in [T_1, T_2]$, or
2. $\tau \in (T_2, T_3]$ and $\rho[T_2..\tau]$ reads at most $\lfloor n/2 \rfloor$ copies of $c$,

then there exists $i \in (\tau, T_3]$ with $|\xi_\rho(i)| < j$.

*Proof.* Fix $t \ge 1$ and $C \in \mathbb{N}$. For each tuple $\theta = (u, q, v, w_1, w_2, q')$ where $u \in \{0,1\}^t$, $q, q' \in Q$, $v \in \{0, \dots, C\}$, $w_1$ is a suffix of $u \#$ (possibly $\varepsilon$), and $w_2$ is a prefix of $u^R \$$ (possibly $\varepsilon$), define $S_{\mathrm{pop}}(\theta) \subseteq \mathbb{N}$ to be the set of $d \in \mathbb{N}$ for which $\mathcal{A}$ has a run reading $w_1 c^d w_2$ from $(q, (v))$ to $(q', (w))$ (for some $w \in \mathbb{N}$) staying at height $\ge 1$ throughout. Similarly, for each tuple $\psi = (u, q, v, w_1)$ as above, define $S_{\mathrm{fin}}(\psi) \subseteq \mathbb{N}$ to be the set of $d \in \mathbb{N}$ for which $\mathcal{A}$ has a run reading $w_1 c^d u^R \$$ from $(q, (v))$ to $(q', \eta)$ (for some $q' \in F$ and $\eta \in \mathbb{N}^+$) staying at height $\ge 1$ throughout.

There are only finitely many such tuples $\theta$ and $\psi$. Define
$$
B(C, t) := 1 + \max\Bigl(\{0\} \cup \bigcup_{\substack{\theta \\ S_{\mathrm{pop}}(\theta)\text{ finite}}} S_{\mathrm{pop}}(\theta) \;\cup\; \bigcup_{\substack{\psi \\ S_{\mathrm{fin}}(\psi)\text{ finite}}} S_{\mathrm{fin}}(\psi)\Bigr) \in \mathbb{N}_{\ge 1}.
$$

Now suppose for contradiction that some $u \in \{0,1\}^t$, $n \ge 2 B(C, t)$, accepting run $\rho$, and $\tau \in [T_1, T_3]$ satisfy (1) or (2), with $j := |\xi_\rho(\tau)|$, $v := \xi_\rho(\tau)[j] \le C$, and $|\xi_\rho(i)| \ge j$ for all $i \in [\tau, T_3]$. Write $\xi_\rho(\tau) = \alpha (v)$ with $|\alpha| = j - 1$. Let $w_1$ be the word read by $\rho[\tau..T_2]$ if $\tau \in [T_1, T_2]$ (so $w_1$ is a suffix of $u \#$, and let $d_{\mathrm{rem}} := n$), or $w_1 := \varepsilon$ if $\tau \in (T_2, T_3]$ (let $d_1 \le \lfloor n/2 \rfloor$ be the number of $c$'s read by $\rho[T_2..\tau]$, and let $d_{\mathrm{rem}} := n - d_1$). In either case, $\rho[\tau..T_3]$ reads $w_1 c^{d_{\mathrm{rem}}}$, and $d_{\mathrm{rem}} \ge n - \lfloor n/2 \rfloor \ge B(C, t)$.

- **Case 1:** $|\xi_\rho(i)| \ge j$ for all $i \in [T_3, T_4]$. Then $\rho[\tau..T_4]$ stays at height $\ge j = |\alpha| + 1$ throughout and ends in $(q_\rho(T_4), \alpha \eta)$ with $q_\rho(T_4) \in F$ and $\eta \in \mathbb{N}^+$. Applying Lemma 2 with $\alpha' = \varepsilon$ and $\Delta = 0$ shows $d_{\mathrm{rem}} \in S_{\mathrm{fin}}(u, q_\rho(\tau), v, w_1)$. Since $d_{\mathrm{rem}} \ge B(C, t)$, this set cannot be finite, so it contains some $d' > d_{\mathrm{rem}}$. Taking a witness run for $d'$ and applying Lemma 2 with $\alpha' = \alpha$ and $\Delta = 0$ yields a run from $(q_\rho(\tau), \alpha(v))$ to some $(q', \alpha \eta')$ ($q' \in F$) reading $w_1 c^{d'} u^R \$$. Concatenating with $\rho[0..\tau]$ gives an accepting run on $a^n u \# c^{n - d_{\mathrm{rem}} + d'} u^R \$$. Since $n - d_{\mathrm{rem}} + d' > n$, this word is not in $L^*_{\$}$, a contradiction.

- **Case 2:** There is a least index $\tau' \in (T_3, T_4]$ with $|\xi_\rho(\tau')| = j - 1$. Then $j \ge 2$ (so $|\alpha| = j - 1 \ge 1$), $|\xi_\rho(i)| \ge j$ for all $i \in [\tau, \tau'-1]$, $|\xi_\rho(\tau'-1)| = j$ (so $\xi_\rho(\tau'-1) = \alpha(w)$ for some $w \in \mathbb{N}$), and transition $\tau'$ has operation $\mathsf{pop}$ yielding $\xi_\rho(\tau') = \alpha$. Let $w_2$ be the word read by $\rho[T_3..\tau'-1]$ (a prefix of $u^R \$$, possibly $\varepsilon$). Applying Lemma 2 to $\rho[\tau..\tau'-1]$ with $\alpha' = \varepsilon$ and $\Delta = 0$ shows $d_{\mathrm{rem}} \in S_{\mathrm{pop}}(u, q_\rho(\tau), v, w_1, w_2, q_\rho(\tau'-1))$. Since $d_{\mathrm{rem}} \ge B(C, t)$, this set is infinite and hence contains some $d' > d_{\mathrm{rem}}$. Applying Lemma 2 to a witness run for $d'$ with $\alpha' = \alpha$ and $\Delta = 0$ produces a run from $(q_\rho(\tau), \alpha(v))$ to $(q_\rho(\tau'-1), \alpha(w'))$ (for some $w' \in \mathbb{N}$) reading $w_1 c^{d'} w_2$. Since $|\alpha| \ge 1$ and $\mathcal{Z}(\mathcal{Z})$ is test-free, transition $\tau'$ ($\mathsf{pop}$) is applicable to $(q_\rho(\tau'-1), \alpha(w'))$ and leads directly to $(q_\rho(\tau'), \alpha) = (q_\rho(\tau'), \xi_\rho(\tau'))$. Concatenating $\rho[0..\tau]$, the witness run, transition $\tau'$, and $\rho[\tau'..T_4]$ yields an accepting run on $a^n u \# c^{n - d_{\mathrm{rem}} + d'} u^R \$$ with $n - d_{\mathrm{rem}} + d' > n$, again contradicting $L(\mathcal{A}) = L^*_{\$}$. $\square$

### Cell Lineage and Lemma 4 (Lineage Pumping Lemma)
Given any run $\rho$ and any cell position $j \in \{1, \dots, |\xi(T)|\}$ at an index $T$, define the **lineage** $(j_i, i)$ for $i = T, T-1, \dots, 0$ backwards by: $j_T := j$, and for each $i \in \{1, \dots, T\}$:
- if transition $i$ is $\mathsf{push}_{\bot, f}$ and $j_i = |\xi(i)|$, set $j_{i-1} := j_i - 1$ (and call $i$ an *active push step*);
- if transition $i$ is $\mathsf{stay}_f$ and $j_i = |\xi(i)|$, set $j_{i-1} := j_i$ (and call $i$ an *active stay step*);
- otherwise, set $j_{i-1} := j_i$ (the transition leaves cell $j_i$ completely unchanged, so $\xi(i)[j_i] = \xi(i-1)[j_{i-1}]$).

Notice that $1 \le j_i \le |\xi(i)|$ is maintained inductively: if $o_i = \mathsf{pop}$ then $|\xi(i)| = |\xi(i-1)| - 1$ so $j_i \le |\xi(i-1)|$; if $o_i = \mathsf{push}_{\bot, f}$ and $j_i = |\xi(i)| \ge 2$ then $j_{i-1} = |\xi(i-1)| \ge 1$; in all other cases $j_i \le |\xi(i-1)|$. In particular, $j_i$ is non-decreasing with $i$, and $|\xi(i)| \ge j_i$ for all $i$.

### Lemma 4 (Positive Lineage-Cycle Pumping)
Let $\rho$ be a run from $(q_0, (0))$ to $(p, \pi(b))$ of length $t_0 \ge 0$, where $\pi \in \mathbb{N}^*$ and $b \in \mathbb{N}$. If $b \ge s = |Q|$, then there exist indices $0 \le t_a < t_c \le t_0$, a positive integer $D \ge 1$, and a decomposition $\pi(b) = \alpha_0 \mu \zeta$ (with $\alpha_0, \mu \in \mathbb{N}^*$, $\zeta \in \mathbb{N}^+$) such that:
1. $q_\rho(t_a) = q_\rho(t_c)$, $|\alpha_0| = |\xi_\rho(t_a)| - 1$, $|\mu| = |\xi_\rho(t_c)| - |\xi_\rho(t_a)| \ge 0$, and $\xi_\rho(t_c)[|\xi_\rho(t_c)|] - \xi_\rho(t_a)[|\xi_\rho(t_a)|] = D \ge 1$.
2. For every integer $K_a \ge 0$, if $m_a \ge 0$ is the length of the word read by $\rho[t_a..t_c]$ (which lies within the input read by $\rho$), then replacing $\rho[t_a..t_c]$ by $K_a + 1$ shifted copies via Lemma 2 produces a valid run from $(q_0, (0))$ to
   $$
   \bigl(p,\; \alpha_0\, (\mu + 0)(\mu + D) \cdots (\mu + K_a D)\, (\zeta + K_a D)\bigr) = \bigl(p,\; \pi' (b + K_a D)\bigr)
   $$
   reading the original input with $K_a$ extra copies of the subword from $\rho[t_a..t_c]$. (Here $\mu + \ell D = \varepsilon$ if $\mu = \varepsilon$.)
3. In particular, writing $\pi'$ as above:
   - if $|\mu| = 0$, then $|\pi'| = |\pi|$ and $\pi'[r] \ge \pi[r]$ for all $1 \le r \le |\pi|$;
   - if $|\mu| \ge 1$, then $|\pi'| = |\pi| + K_a |\mu| \ge |\pi|$, and whenever $K_a \ge |\pi|$, every one of the top $|\pi|$ entries of $\pi'$ is at least $(K_a - |\pi|) D$.

*Proof.* Trace the lineage $(j_i, i)$ backwards from $(|\pi(b)|, t_0)$ to $i = 0$ (since $|\xi_\rho(0)| = 1$, we have $j_0 = 1$). Let $0 = \tau_0 < \tau_1 < \dots < \tau_L \le t_0$ consist of $\tau_0 = 0$ together with all active push and active stay steps along the lineage. Set $h_k := j_{\tau_k} = |\xi_\rho(\tau_k)|$ and $v_k := \xi_\rho(\tau_k)[h_k]$. Then:
- $h_0 = 1$, $v_0 = 0$;
- $h_L = |\pi(b)|$ and $v_L = b$ (every step in $(\tau_L, t_0]$ leaves cell $j_i = |\pi(b)|$ unchanged);
- for each $0 \le k < L$, $h_k \le h_{k+1}$ and $|v_{k+1} - v_k| \le 1$ (since every step in $(\tau_k, \tau_{k+1})$ leaves the lineage cell unchanged, so transition $\tau_{k+1}$ applies $\mathsf{id}$, $\mathsf{inc}$, or $\mathsf{dec}$ to $v_k$);
- for each $0 \le k \le L$ and every $i \in [\tau_k, t_0]$, $|\xi_\rho(i)| \ge j_i \ge j_{\tau_k} = h_k$.

If there were no $0 \le a < c \le L$ with $q_\rho(\tau_a) = q_\rho(\tau_c)$ and $v_c > v_a$, then by induction on $k \in \{0, \dots, L\}$ we would have $v_k \le |\{q_\rho(\tau_0), \dots, q_\rho(\tau_k)\}| - 1 \le s - 1$: for $k = 0$, $v_0 = 0$; for $k \ge 1$, if $q_\rho(\tau_k)$ appeared earlier at some $a < k$ then $v_k \le v_a \le |\{q_\rho(\tau_0), \dots, q_\rho(\tau_a)\}| - 1 \le |\{q_\rho(\tau_0), \dots, q_\rho(\tau_k)\}| - 1$, and if $q_\rho(\tau_k)$ is new then $v_k \le v_{k-1} + 1 \le |\{q_\rho(\tau_0), \dots, q_\rho(\tau_{k-1})\}| = |\{q_\rho(\tau_0), \dots, q_\rho(\tau_k)\}| - 1$. This contradicts $v_L = b \ge s$.

Thus choose $0 \le a < c \le L$ with $q_\rho(\tau_a) = q_\rho(\tau_c)$ and $D := v_c - v_a \ge 1$, and set $t_a := \tau_a$, $t_c := \tau_c$. Since $|\xi_\rho(i)| \ge h_a$ for all $i \in [t_a, t_0]$ and $|\xi_\rho(i)| \ge h_c$ for all $i \in [t_c, t_0]$:
- $\xi_\rho(t_a) = \alpha_0 (v_a)$ with $|\alpha_0| = h_a - 1$;
- $\xi_\rho(t_c) = \alpha_0 \mu (v_c)$ with $|\mu| = h_c - h_a \ge 0$;
- $\xi_\rho(t_0) = \pi(b) = \alpha_0 \mu \zeta$ with $|\zeta| = |\pi(b)| - h_c + 1 \ge 1$ and top entry $b$.

This proves (1). For (2), start from $\rho[0..t_a]$, which ends at $(q_\rho(t_a), \alpha_0(v_a))$. Inductively for $\ell = 0, 1, \dots, K_a$, apply Lemma 2 to $\rho[t_a..t_c]$ with prefix $\alpha_\ell := \alpha_0 (\mu + 0) \cdots (\mu + (\ell-1)D)$ and shift $\Delta = \ell D \ge 0$: since $v_c + \ell D = v_a + (\ell + 1)D$, this transitions from $(q_\rho(t_a), \alpha_\ell(v_a + \ell D))$ to $(q_\rho(t_c), \alpha_\ell (\mu + \ell D)(v_a + (\ell + 1)D)) = (q_\rho(t_a), \alpha_{\ell+1}(v_a + (\ell + 1)D))$. After iteration $\ell = K_a$, the stack is $\alpha_{K_a+1}(v_c + K_a D)$. Finally, apply Lemma 2 to $\rho[t_c..t_0]$ with prefix $\alpha_{K_a+1}$ and shift $\Delta = K_a D \ge 0$, reaching $(p, \alpha_{K_a+1}(\zeta + K_a D)) = (p, \alpha_0(\mu + 0)\cdots(\mu + K_a D)(\zeta + K_a D))$. Since $|\zeta| \ge 1$, the top entry is $b + K_a D$.

For (3): write $\zeta = \zeta'(b)$ with $|\zeta'| = |\zeta| - 1 \ge 0$, so $\pi = \alpha_0 \mu \zeta'$ and $\pi' = \alpha_0(\mu + 0)\cdots(\mu + K_a D)\zeta'$ (with $\zeta' + K_a D$).
- If $|\mu| = 0$, then $\pi' = \alpha_0 (\zeta' + K_a D)$, which has length $|\pi|$ and satisfies $\pi'[r] \ge \pi[r]$ everywhere.
- If $|\mu| \ge 1$, then $|\pi'| = |\pi| + K_a |\mu| \ge |\pi|$. Suppose $K_a \ge |\pi|$. Consider the rightmost $|\pi|$ entries of $\pi'$: the rightmost $|\zeta'|$ lie in $\zeta' + K_a D$, so each is $\ge K_a D \ge (K_a - |\pi|)D$; the remaining $r := |\pi| - |\zeta'| \le |\pi|$ entries (if $r > 0$) lie at the right end of $(\mu + 0) \cdots (\mu + K_a D)$. Because $|\mu| \ge 1$ and $K_a \ge |\pi| \ge r$, those $r$ entries lie entirely within the blocks $(\mu + \ell D)$ for $\ell \ge K_a - r + 1 > K_a - |\pi|$ (since $(K_a - (K_a - r + 1) + 1)|\mu| = r |\mu| \ge r$), so each is at least $(K_a - |\pi|)D$. $\square$

---

## 4. Main Contradiction: $L^*_{\$} \notin L(\mathcal{Z}(\mathcal{Z}))$

Suppose for contradiction that a nondeterministic $\mathcal{Z}(\mathcal{Z})$ automaton $\mathcal{A} = (Q, q_0, F, \Delta)$ with $s := |Q| \ge 1$ accepts $L^*_{\$}$.

Set $t := 4s + 4 \ge 8$ and $n := 2 B(s - 1, t) \ge 2$ (from Lemma 3 with $C = s - 1$). Note that
$$
s^2(s + 1)(t + 3) = s^2(s + 1)(4s + 7) < 2^{4s+4} = 2^t
$$
for all $s \ge 1$. Indeed, by induction on $s$: for $s = 1$, $1^2 \cdot 2 \cdot 11 = 22 < 256 = 2^8$; for the step $s \to s + 1$, since $(s+1)/s \le 2$, $(s+2)/s \le 3$, and $(4s+11)/(4s+7) \le 15/11 < 2$, we have
$$
(s+1)^2(s+2)(4s+11) < 2 \cdot 3 \cdot 2 \cdot s^2(s+1)(4s+7) = 12\, s^2(s+1)(4s+7) < 16 \cdot 2^{4s+4} = 2^{4(s+1)+4}.
$$

For each word $u \in \{0,1\}^t$, fix an accepting run $\rho_u$ of $\mathcal{A}$ on $a^n u \# c^n u^R \$$ with phase indices $0 \le T_1(u) < T_2(u) < T_3(u) < T_4(u)$. Define:
- $K_u := \min\bigl\{ |\xi_{\rho_u}(i)| : T_1(u) \le i \le T_3(u) \bigr\} \ge 1$;
- $t_0(u) := \max\bigl\{ i \in [0, T_1(u)] : |\xi_{\rho_u}(i)| = K_u \bigr\}$;
- $t_{\mathrm{dip}}(u) := \min\bigl\{ i \in [T_1(u), T_3(u)] : |\xi_{\rho_u}(i)| = K_u \bigr\}$.

Since $|\xi_{\rho_u}(0)| = 1 \le K_u \le |\xi_{\rho_u}(T_1(u))|$ and stack height changes by at most $1$ per step, $t_0(u)$ is well-defined and $|\xi_{\rho_u}(i)| \ge K_u$ for all $i \in [t_0(u), T_3(u)]$ (in fact $> K_u$ for all $i \in (t_0(u), t_{\mathrm{dip}}(u))$). Consequently:
- writing $\xi_{\rho_u}(t_0(u)) = \pi_u (b_u)$ with $|\pi_u| = K_u - 1$ and $b_u \in \mathbb{N}$, the prefix $\pi_u$ is untouched on $[t_0(u), T_3(u)]$;
- cell $K_u$ is untouched on $[t_0(u), t_{\mathrm{dip}}(u)]$, so $\xi_{\rho_u}(t_{\mathrm{dip}}(u)) = \pi_u (b_u)$ as well (if $t_0(u) < t_{\mathrm{dip}}(u)$, step $t_0(u)+1$ pushes onto $K_u$, intermediate steps stay at height $\ge K_u + 1$, and step $t_{\mathrm{dip}}(u)$ pops back to $K_u$; if $t_0(u) = t_{\mathrm{dip}}(u)$, this is trivial);
- at $T_3(u)$, write $\xi_{\rho_u}(T_3(u)) = \pi_u \tau_u$ with $\tau_u \in \mathbb{N}^+$ and $M_u := |\tau_u| \ge 1$.

Let $p_u := q_{\rho_u}(t_0(u))$, $r_u := q_{\rho_u}(T_3(u))$, and let $n_u \in \{0, \dots, n\}$ be the number of $a$'s read by $\rho_u[0..t_0(u)]$. Partition $\{0, 1\}^t = U_{\mathrm{small}} \sqcup U_{\mathrm{big}}$ by
$$
U_{\mathrm{small}} := \{ u \in \{0,1\}^t : b_u \le s - 1 \}, \qquad U_{\mathrm{big}} := \{ u \in \{0,1\}^t : b_u \ge s \}.
$$

### Claim 1: $|U_{\mathrm{small}}| \le s^3$.
For each $u \in U_{\mathrm{small}}$, we have $\xi_{\rho_u}(t_{\mathrm{dip}}(u))[K_u] = b_u \le s - 1$, $t_{\mathrm{dip}}(u) \in [T_1(u), T_3(u)]$, and $|\xi_{\rho_u}(i)| \ge K_u$ for all $i \in [t_{\mathrm{dip}}(u), T_3(u)]$. By Lemma 3 (with $C = s - 1$), $t_{\mathrm{dip}}(u)$ cannot lie in $[T_1(u), T_2(u)]$ (nor in the first $\lfloor n/2 \rfloor$ $c$'s of Phase 3), so $t_{\mathrm{dip}}(u) \in (T_2(u), T_3(u)]$. Let $d_1(u) \in \{0, \dots, n\}$ be the number of $c$'s read by $\rho_u[T_2(u)..t_{\mathrm{dip}}(u)]$; then $\rho_u[t_0(u)..t_{\mathrm{dip}}(u)]$ reads $a^{n - n_u} u \# c^{d_1(u)}$ and $\rho_u[t_{\mathrm{dip}}(u)..T_4(u)]$ reads $c^{n - d_1(u)} u^R \$$.

Suppose $|U_{\mathrm{small}}| > s^3$. Since $(p_u, q_{\rho_u}(t_{\mathrm{dip}}(u)), b_u) \in Q \times Q \times \{0, \dots, s-1\}$ takes at most $s^3$ values, there exist distinct $u_1, u_2 \in U_{\mathrm{small}}$ with the same triple $(p, q_{\mathrm{dip}}, b)$. Apply Lemma 2 (with $\alpha' = \pi_{u_2}$, $\Delta = 0$) to $\rho_{u_1}[t_0(u_1)..t_{\mathrm{dip}}(u_1)]$: since it starts at $(p, \pi_{u_1}(b))$, ends at $(q_{\mathrm{dip}}, \pi_{u_1}(b))$, and stays at height $\ge K_{u_1} = |\pi_{u_1}| + 1$, it replays from $(p, \pi_{u_2}(b))$ to $(q_{\mathrm{dip}}, \pi_{u_2}(b))$ reading $a^{n - n_{u_1}} u_1 \# c^{d_1(u_1)}$. Concatenating $\rho_{u_2}[0..t_0(u_2)]$, this replayed subrun, and $\rho_{u_2}[t_{\mathrm{dip}}(u_2)..T_4(u_2)]$ yields an accepting run on
$$
a^{n_{u_2} + n - n_{u_1}} u_1 \# c^{d_1(u_1) + n - d_1(u_2)} u_2^R \$.
$$
Since $u_1 \neq u_2$ (and both lie in $\{0,1\}^t$), this word is not in $L^*_{\$}$, contradicting $L(\mathcal{A}) = L^*_{\$}$. Thus $|U_{\mathrm{small}}| \le s^3$.

### Claim 2: $|U_{\mathrm{big}}| \le s^2 (t + 2)(s + 1)$.
For each $u \in U_{\mathrm{big}}$, trace the lineage $(j_i, i)$ of the top cell at $T_3(u)$ backwards from $(|\pi_u \tau_u|, T_3(u))$ to $t_{\mathrm{dip}}(u)$. Because $|\xi_{\rho_u}(i)| \ge K_u$ for all $i \in [t_{\mathrm{dip}}(u), T_3(u)]$, the lineage never drops below $K_u$ (a push from height $K_u$ to $K_u+1$ has parent $K_u$, and no pop removes cell $K_u$), so $j_{t_{\mathrm{dip}}(u)} = K_u$ and $j_{T_3(u)} = K_u + M_u - 1$. Let $P_u \subseteq (t_{\mathrm{dip}}(u), T_3(u)]$ be the set of active push steps along this lineage; each increases $j_i$ by $1$ (all other steps keep $j_i$ unchanged), so $|P_u| = M_u - 1$.

Since $t_{\mathrm{dip}}(u) \ge T_1(u)$, the subrun $\rho_u[t_{\mathrm{dip}}(u)..T_3(u)]$ reads a suffix of $u \# c^n$, which contains at most $t + 1$ transitions reading letters from $\{0, 1, \#\}$. Deleting those transitions partitions $(t_{\mathrm{dip}}(u), T_3(u)]$ into at most $t + 2$ contiguous intervals in which every transition reads only a symbol from $\{\varepsilon, c\}$. Call $u \in U_{\mathrm{big}}$ **growable** if at least one of these intervals contains at least $s + 1$ elements of $P_u$, and **bounded** otherwise. If $u$ is bounded, then
$$
M_u - 1 = |P_u| \le (t + 1) + (t + 2)s \implies M_u \le (t + 2)(s + 1).
$$

Partition $U_{\mathrm{big}} = \bigsqcup_{(p, r) \in Q^2} F_{p, r}$ where $F_{p, r} := \{ u \in U_{\mathrm{big}} : (p_u, r_u) = (p, r) \}$. We show $|F_{p, r}| \le (t + 2)(s + 1)$ for every $(p, r) \in Q^2$.

- **Subcase 2a (a fiber contains a growable word and another word):** Suppose there exist distinct $u_1, u_2 \in F_{p, r}$ with $u_1$ growable. Let $I \subseteq (t_{\mathrm{dip}}(u_1), T_3(u_1)]$ be a contiguous interval reading only $\{\varepsilon, c\}$ that contains $s + 1$ active push steps $i_1 < i_2 < \dots < i_{s+1}$ of $P_{u_1}$. By Pigeonhole on $|Q| = s$, pick $1 \le \alpha < \beta \le s + 1$ with $q_{\rho_{u_1}}(i_\alpha) = q_{\rho_{u_1}}(i_\beta)$, and set $i_a := i_\alpha$, $i_b := i_\beta$. Then:
  - $t_0(u_1) \le t_{\mathrm{dip}}(u_1) < i_a < i_b \le T_3(u_1)$, and $\rho_{u_1}[i_a..i_b]$ reads only letters in $\{\varepsilon, c\}$ (say containing $m_c \ge 0$ copies of $c$);
  - since $i_a, i_b \in P_{u_1}$, we have $|\xi_{\rho_{u_1}}(i_a)| = j_{i_a} < j_{i_b} = |\xi_{\rho_{u_1}}(i_b)|$, so $\delta_h := |\xi_{\rho_{u_1}}(i_b)| - |\xi_{\rho_{u_1}}(i_a)| \ge 1$;
  - $|\xi_{\rho_{u_1}}(i)| \ge |\xi_{\rho_{u_1}}(i_a)|$ for all $i \in [i_a, T_3(u_1)]$, and $|\xi_{\rho_{u_1}}(i)| \ge |\xi_{\rho_{u_1}}(i_b)|$ for all $i \in [i_b, T_3(u_1)]$.

  Thus we decompose $\tau_{u_1} = \beta_1 \mu_1 \zeta_1$ (where $\xi_{\rho_{u_1}}(i_a) = \pi_{u_1} \beta_1 (v_1)$ with $v_1 \in \mathbb{N}$, $\xi_{\rho_{u_1}}(i_b) = \pi_{u_1} \beta_1 \mu_1 (v_2)$ with $|\mu_1| = \delta_h \ge 1$ and $v_2 \in \mathbb{N}$, and $\zeta_1 \in \mathbb{N}^+$ starts at height $|\xi_{\rho_{u_1}}(i_b)|$). Let $\Delta_v := v_2 - v_1 \in \mathbb{Z}$.

  Since $u_2 \in U_{\mathrm{big}}$ has $b_{u_2} \ge s$, apply Lemma 4 to $\rho_{u_2}[0..t_0(u_2)]$ to obtain a positive lineage cycle with $D \ge 1$ and $m_a \ge 0$ copies of $a$ read on the cycle. Write $H_{u_2} := |\pi_{u_2} \tau_{u_2}|$ and $V_{u_2} := \max(\pi_{u_2} \tau_{u_2})$ (the maximum entry in $\pi_{u_2} \tau_{u_2}$, well-defined since $|\tau_{u_2}| \ge 1$). First choose
  $$
  K_c := \max(0,\, H_{u_2} - M_{u_1}) \in \mathbb{N},
  $$
  and *then* choose
  $$
  K_a := b_{u_1} + K_c |\Delta_v| + V_{u_2} \in \mathbb{N}.
  $$
  Set $\Delta_\ell := K_a D + b_{u_2} - b_{u_1} + \ell \Delta_v$ for each $\ell \in \{0, \dots, K_c\}$. Since $D \ge 1$, $b_{u_2} \ge 0$, and $|\ell \Delta_v| \le K_c |\Delta_v|$, we have
  $$
  \Delta_\ell \ge K_a - b_{u_1} - K_c |\Delta_v| = V_{u_2} \ge 0 \qquad \text{for all } \ell \in \{0, \dots, K_c\}.
  $$

  Now construct an accepting run of $\mathcal{A}$ as follows:
  1. Pump $\rho_{u_2}[0..t_0(u_2)]$ by Lemma 4 with parameter $K_a$: reads $a^{n_{u_2} + K_a m_a}$ and reaches $(p, \pi'_{u_2}(b_{u_2} + K_a D))$.
  2. Apply Lemma 2 to $\rho_{u_1}[t_0(u_1)..i_a]$ with prefix $\pi'_{u_2}$ and shift $\Delta_0 \ge 0$: starts at $(p, \pi'_{u_2}(b_{u_1} + \Delta_0)) = (p, \pi'_{u_2}(b_{u_2} + K_a D))$ and ends at $(q_*, \pi'_{u_2} (\beta_1 + \Delta_0)(v_1 + \Delta_0))$, where $q_* := q_{\rho_{u_1}}(i_a) = q_{\rho_{u_1}}(i_b)$.
  3. Inductively for $\ell = 0, \dots, K_c$, apply Lemma 2 to $\rho_{u_1}[i_a..i_b]$ with prefix $\gamma_\ell := \pi'_{u_2}(\beta_1 + \Delta_0)(\mu_1 + \Delta_0) \cdots (\mu_1 + \Delta_{\ell-1})$ and shift $\Delta_\ell \ge 0$: since $v_2 + \Delta_\ell = v_1 + \Delta_v + \Delta_\ell = v_1 + \Delta_{\ell+1}$, iteration $\ell$ transitions from $(q_*, \gamma_\ell (v_1 + \Delta_\ell))$ to $(q_*, \gamma_{\ell+1}(v_1 + \Delta_{\ell+1}))$, reading only $\{\varepsilon, c\}$ with $m_c$ copies of $c$. After iteration $K_c$, the stack is $\gamma_{K_c+1}(v_2 + \Delta_{K_c})$.
  4. Apply Lemma 2 to $\rho_{u_1}[i_b..T_3(u_1)]$ with prefix $\gamma_{K_c+1}$ and shift $\Delta_{K_c} \ge 0$: reaches $(r, \pi'_{u_2} \tau'_{u_1})$ where
     $$
     \tau'_{u_1} := (\beta_1 + \Delta_0)(\mu_1 + \Delta_0) \cdots (\mu_1 + \Delta_{K_c})(\zeta_1 + \Delta_{K_c}).
     $$
  (Note that $\rho_{u_1}[t_0(u_1)..i_a]$, $\rho_{u_1}[i_a..i_b]$, and $\rho_{u_1}[i_b..T_3(u_1)]$ satisfy the height hypotheses of Lemma 2 because $|\xi_{\rho_{u_1}}(i)| \ge K_{u_1}$ on $[t_0(u_1), i_a]$, $\ge |\xi_{\rho_{u_1}}(i_a)|$ on $[i_a, i_b]$, and $\ge |\xi_{\rho_{u_1}}(i_b)|$ on $[i_b, T_3(u_1)]$.)

  The total length of $\tau'_{u_1}$ is $|\beta_1| + (K_c + 1)|\mu_1| + |\zeta_1| = M_{u_1} + K_c \delta_h \ge M_{u_1} + K_c \ge H_{u_2} = |\pi_{u_2} \tau_{u_2}|$. Moreover, every entry of $\tau_{u_1}$ is $\ge 0$ and every shift $\Delta_\ell$ ($\ell = 0, \dots, K_c$) is $\ge V_{u_2} = \max(\pi_{u_2} \tau_{u_2})$, so every entry of $\tau'_{u_1}$ is at least $\max(\pi_{u_2} \tau_{u_2})$. Hence $\pi_{u_2} \tau_{u_2} \preceq \tau'_{u_1} \preceq \pi'_{u_2} \tau'_{u_1}$.
  5. By Lemma 1, $\rho_{u_2}[T_3(u_2)..T_4(u_2)]$ (reading $u_2^R \$$) replays from $(r, \pi'_{u_2} \tau'_{u_1})$ to an accepting state in $F$.

  The accepted word is $a^{n_{u_2} + K_a m_a + n - n_{u_1}} u_1 \# c^{n + K_c m_c} u_2^R \$$. Since $u_1 \neq u_2$, this word is not in $L^*_{\$}$, contradicting $L(\mathcal{A}) = L^*_{\$}$.

- **Subcase 2b (all words in a fiber of size $\ge 2$ are bounded):** If $|F_{p, r}| > (t + 2)(s + 1)$, then since every $u \in F_{p, r}$ has $M_u \in \{1, \dots, (t + 2)(s + 1)\}$, Pigeonhole yields distinct $u_1, u_2 \in F_{p, r}$ with $M_{u_1} = M_{u_2}$. Apply Lemma 4 to $\rho_{u_2}[0..t_0(u_2)]$ (getting cycle shift $D \ge 1$, cycle length $|\mu_{u_2}| \ge 0$, and $m_a \ge 0$ copies of $a$). Write $V_{u_2} := \max(\pi_{u_2} \tau_{u_2})$ and set
  $$
  K_a := |\pi_{u_2}| + b_{u_1} + V_{u_2} \in \mathbb{N}, \qquad \Delta_0 := K_a D + b_{u_2} - b_{u_1}.
  $$
  Since $D \ge 1$ and $b_{u_2} \ge 0$, we have $\Delta_0 \ge K_a - b_{u_1} = |\pi_{u_2}| + V_{u_2} \ge V_{u_2} \ge 0$.
  1. Pump $\rho_{u_2}[0..t_0(u_2)]$ by Lemma 4 with parameter $K_a$ to reach $(p, \pi'_{u_2}(b_{u_2} + K_a D))$, reading $a^{n_{u_2} + K_a m_a}$.
  2. Apply Lemma 2 to $\rho_{u_1}[t_0(u_1)..T_3(u_1)]$ with prefix $\pi'_{u_2}$ and shift $\Delta_0 \ge 0$: it starts at $(p, \pi'_{u_2}(b_{u_1} + \Delta_0)) = (p, \pi'_{u_2}(b_{u_2} + K_a D))$, stays at height $\ge K_{u_1}$, reads $a^{n - n_{u_1}} u_1 \# c^n$, and ends at $(r, \pi'_{u_2}(\tau_{u_1} + \Delta_0))$.
  3. We verify $\pi_{u_2} \tau_{u_2} \preceq \pi'_{u_2}(\tau_{u_1} + \Delta_0)$. Since $|\tau_{u_1} + \Delta_0| = M_{u_1} = M_{u_2} = |\tau_{u_2}|$ and $|\pi'_{u_2}| \ge |\pi_{u_2}|$, the total length satisfies $|\pi'_{u_2}(\tau_{u_1} + \Delta_0)| \ge |\pi_{u_2} \tau_{u_2}|$. On the rightmost $M_{u_2}$ entries, every entry of $\tau_{u_1} + \Delta_0$ is $\ge \Delta_0 \ge V_{u_2} \ge \max(\tau_{u_2})$. On the next $|\pi_{u_2}|$ entries (moving left from the top), Lemma 4(3) gives:
     - if $|\mu_{u_2}| = 0$, then $|\pi'_{u_2}| = |\pi_{u_2}|$ and $\pi'_{u_2}[j] \ge \pi_{u_2}[j]$ for all $1 \le j \le |\pi_{u_2}|$;
     - if $|\mu_{u_2}| \ge 1$, then since $K_a \ge |\pi_{u_2}|$, every one of the top $|\pi_{u_2}|$ entries of $\pi'_{u_2}$ is at least $(K_a - |\pi_{u_2}|)D \ge b_{u_1} + V_{u_2} \ge V_{u_2} \ge \max(\pi_{u_2})$.
     Thus $\pi_{u_2} \tau_{u_2} \preceq \pi'_{u_2}(\tau_{u_1} + \Delta_0)$ in all cases (including when $|\pi_{u_2}| = 0$).
  4. By Lemma 1, $\rho_{u_2}[T_3(u_2)..T_4(u_2)]$ (reading $u_2^R \$$) replays from $(r, \pi'_{u_2}(\tau_{u_1} + \Delta_0))$ to an accepting state in $F$.

  The accepted word is $a^{n_{u_2} + K_a m_a + n - n_{u_1}} u_1 \# c^n u_2^R \$$, which is not in $L^*_{\$}$ since $u_1 \neq u_2$, contradicting $L(\mathcal{A}) = L^*_{\$}$.

Therefore $|F_{p, r}| \le (t + 2)(s + 1)$ for all $(p, r) \in Q^2$, and hence $|U_{\mathrm{big}}| \le s^2 (t + 2)(s + 1)$.

### Conclusion
Combining Claims 1 and 2 yields
$$
2^t = |U_{\mathrm{small}}| + |U_{\mathrm{big}}| \le s^3 + s^2(t + 2)(s + 1) < s^2(s + 1)(t + 3) = s^2(s + 1)(4s + 7) < 2^t,
$$
a contradiction. Thus no nondeterministic $\mathcal{Z}(\mathcal{Z})$ automaton accepts $L^*_{\$}$, and in particular no nondeterministic $\mathcal{Z}(\mathcal{Z})$ automaton simulates $\mathcal{M}$. Hence Problem 1, Item 1 of `arXiv:1306.1069v1` is **YES** (at $k = 1$). $\square$
