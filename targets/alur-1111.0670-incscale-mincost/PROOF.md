# Undecidability of the Min-Cost Problem for $\mathrm{reg}(\mathbb{Q}, +c, *d)$

**Target:** Rajeev Alur, Loris D'Antoni, Jyotirmoy V. Deshmukh, Mukund Raghothaman, and Yifei Yuan, *"Regular Functions, Cost Register Automata, and Generalized Min-Cost Problems"*, `arXiv:1111.0670v2` (21 Feb 2012; conf. *LICS 2013*, `doi:10.1109/LICS.2013.65`), §6 (`arxivsub.tex`, L2872–2882):

> *"The class of regular functions for the cost model $(\mathbb{Q}, +c, *d)$ is defined via SSTTs over the inc-scale grammar $\mathcal{G}(+c, *d)$. ... The min-cost problem for this class of functions is still open."*

**Verdict:** **UNDECIDABLE** (with a uniform gap $0$ vs. $\frac{1}{2}$ on total functions $f : \Sigma^* \to \mathbb{Q}$, using 9 copyless registers, increments $c \in \{-4, 0, 1\} \subset \mathbb{Q}$, and strictly positive scaling factors $d \in \{\frac{1}{2}, 2\} \subset \mathbb{Q}_{>0}$). Consequently, deciding $\exists w: f(w) \le K$, $\exists w: f(w) < K$, $\inf_w f(w) \le K$, $\inf_w f(w) < K$, computing $\min_w f(w)$ or $\inf_w f(w)$, and approximating $\inf_w f(w)$ to within additive error $< \frac{1}{2}$ (or any finite multiplicative factor) are all undecidable.

---

## 1. Exact Definitions (`arXiv:1111.0670v2`)

1. **Inc-scale grammar $\mathcal{G}(+c, *d)$ (`L588–592`, `L603–618`):**
   - Complete terms: $t := +(t, c) \mid *(t, d) \mid c$, with constants $c, d \in \mathbb{Q}$.
   - Cost model $(\mathbb{Q}, +c, *d)$: interprets $+$ and $*$ as standard rational addition and multiplication over $\mathbb{Q}$, with unrestricted constants $c, d \in \mathbb{Q}$ (as opposed to the subdomain-restricted model $(\mathbb{Q}^+, +c, [0, 1], *d)$ at `L612`, `L2825`).
2. **Streaming String-to-Tree Transducer (SSTT) over $\mathcal{G}(+c, *d)$ (`L987–1034`):**
   - Parameterized terms $\mathcal{T}_?$: $t' := +(t', c) \mid *(t', d) \mid c \mid \hole$, where each term contains at most one occurrence of the hole parameter $\hole$.
   - A finite set of registers $X$, each storing a parameterized term in $\mathcal{T}_?$.
   - Register update expressions $\mathrm{pexpr}(+c, *d, X)$:
     $$e := +(e, c) \mid *(e, d) \mid c \mid \hole \mid x \mid e[e] \qquad (x \in X, \; c, d \in \mathbb{Q}),$$
     where $e_1[e_2]$ substitutes $e_2$ for the sole $\hole$-labeled leaf of $e_1$.
   - **Copylessness:** on every transition $(q, \sigma)$ and in every output expression $\mu(q)$, each register $x \in X$ occurs at most once across all right-hand sides.
   - Output function $\mu : Q \rightharpoonup \mathrm{pexpr}(+c, *d, X)$ maps states to complete terms (no $\hole$), evaluated in $\mathbb{Q}$. We make $f$ **total** by defining $\mu(q) := 1$ (constant term $1$) on all non-accepting states.

*(Remark: The characterization $\mathbb{F}^c(\mathbb{Q} \times \mathbb{Q}, \underline{\oplus}, \underline{\otimes}c, [\cdot]) = \mathrm{reg}(\mathbb{Q}, +, *d)$ of `L2380–2386` (and Theorem `thm:semiring-exp` at `L2303`) uses **binary** addition $+$, whereas $\mathcal{G}(+c, *d)$ restricts to **unary** $+c$. Every parameterized term in $\mathcal{T}_?$ still defines an affine map $u \mapsto D u + A$, and Lemma 1 below uses hole-conjugation to recover binary addition on $\mathrm{shift}(A)$ directly inside $\mathrm{reg}(\mathbb{Q}, +c, *d)$. We prove all updates directly on literal parameterized trees in $\mathcal{T}_?$ so that the proof requires zero translation lemmas.)*

---

## 2. Parameter-Preserving Affine Lemma

For any parameterized term $t' \in \mathcal{T}_?$ with exactly one $\hole$, its semantic function $\llbracket t' \rrbracket : \mathbb{Q} \to \mathbb{Q}$ (mapping the value $u$ substituted for $\hole$ to the evaluated value of $t'[u]$) is affine: $\llbracket t' \rrbracket(u) = D u + A$ for unique $A, D \in \mathbb{Q}$. Define $\mathrm{shift}(A)$ to be the set of all single-hole parameterized terms $t' \in \mathcal{T}_?$ satisfying $\llbracket t' \rrbracket(u) = u + A$ for all $u \in \mathbb{Q}$ (i.e., $D = 1$).

Define the following macros in $\mathrm{pexpr}(+c, *d, X)$:
$$\mathrm{zero} := \hole, \qquad \mathrm{one} := +(\hole, 1),$$
$$\mathrm{dbl}(e) := (*(e, 2))\big[*(\hole, \tfrac{1}{2})\big], \qquad \mathrm{hlf}(e) := (*(e, \tfrac{1}{2}))\big[*(\hole, 2)\big].$$

**Lemma 1.** *Let $t', t'_1, t'_2 \in \mathcal{T}_?$ with $t' \in \mathrm{shift}(A)$, $t'_1 \in \mathrm{shift}(A_1)$, and $t'_2 \in \mathrm{shift}(A_2)$. Then:*
1. *$\mathrm{zero} \in \mathrm{shift}(0)$ and $\mathrm{one} \in \mathrm{shift}(1)$.*
2. *$\mathrm{dbl}(t') \in \mathrm{shift}(2A)$ and $\mathrm{hlf}(t') \in \mathrm{shift}(A/2)$.*
3. *$t'_1[t'_2] \in \mathrm{shift}(A_1 + A_2)$.*
4. *$t'[0]$ is a complete term evaluating to $A \in \mathbb{Q}$.*
5. *Each macro $\mathrm{dbl}(x)$ and $\mathrm{hlf}(x)$ is a valid expression in $\mathrm{pexpr}(+c, *d, X)$ using register $x$ exactly once, and $e_1[e_2]$ preserves copylessness when $e_1, e_2$ use disjoint registers.*

*Proof.* (1) Immediate from $\llbracket \hole \rrbracket(u) = u$ and $\llbracket +(\hole, 1) \rrbracket(u) = u + 1$.
(2) Substituting $*(\hole, \tfrac{1}{2})$ into the unique $\hole$ leaf of $t'$ gives a single-hole term evaluating at $u$ to $\llbracket t' \rrbracket(\tfrac{1}{2} u) = \tfrac{1}{2} u + A$. Wrapping in $*(\cdot, 2)$ yields a single-hole term evaluating at $u$ to $2(\tfrac{1}{2} u + A) = u + 2A$, so $\mathrm{dbl}(t') \in \mathrm{shift}(2A)$. Replacing $(2, \tfrac{1}{2})$ by $(\tfrac{1}{2}, 2)$ yields $\llbracket \mathrm{hlf}(t') \rrbracket(u) = \tfrac{1}{2}(2u + A) = u + A/2$, so $\mathrm{hlf}(t') \in \mathrm{shift}(A/2)$.
(3) $\llbracket t'_1[t'_2] \rrbracket(u) = \llbracket t'_1 \rrbracket(\llbracket t'_2 \rrbracket(u)) = (u + A_2) + A_1 = u + (A_1 + A_2)$, with a single hole leaf.
(4) $\llbracket t'[0] \rrbracket = \llbracket t' \rrbracket(0) = 0 + A = A$.
(5) Syntactically immediate from $e := +(e, c) \mid *(e, d) \mid c \mid \hole \mid x \mid e[e]$. $\square$

---

## 3. Main Theorem (Reduction from Deterministic 2-Counter Machines)

**Theorem 1.** *There is a computable reduction mapping each deterministic Minsky 2-counter machine $M$ to a copyless SSTT $T_M$ over $\mathcal{G}(+c, *d)$ (with $9$ registers, constants $c \in \{-4, 0, 1\}$ and $d \in \{\frac{1}{2}, 2\}$) computing a total function $f_M : \Sigma^* \to \mathbb{Q}$ such that:*
- *If $M$ halts from $(s_0, 0, 0)$, then $\min_{w \in \Sigma^*} f_M(w) = \inf_{w \in \Sigma^*} f_M(w) = 0$.*
- *If $M$ does not halt from $(s_0, 0, 0)$, then $f_M(w) \ge \frac{1}{2}$ for all $w \in \Sigma^*$ (hence $\inf_{w \in \Sigma^*} f_M(w) \ge \frac{1}{2}$).*

*Hence the min-cost problem for $\mathrm{reg}(\mathbb{Q}, +c, *d)$ (under every standard decision, computation, or $< \frac{1}{2}$-additive / finite-multiplicative approximation formulation) is undecidable.*

### Proof

Recall that the halting problem for deterministic Minsky 2-counter machines (Minsky 1967) is undecidable. Let $M = (S, s_0, s_{\mathrm{halt}}, \delta_M)$ be a deterministic 2-counter machine with counters $c_1, c_2 \in \mathbb{N}$ starting at $(s_0, 0, 0)$, where $s_{\mathrm{halt}}$ has no outgoing transitions and each $s \in S \setminus \{s_{\mathrm{halt}}\}$ executes one deterministic instruction:
- `INC(r, s')` ($r \in \{1, 2\}$): increment counter $r$ by $1$ and move to $s'$;
- `JZDEC(r, s_z, s_p)` ($r \in \{1, 2\}$): if counter $r = 0$, leave counters unchanged and move to $s_z$; otherwise decrement counter $r$ by $1$ and move to $s_p$.

If $s_0 = s_{\mathrm{halt}}$, output the trivial 1-state SSTT with constant output $0$. Assume henceforth that $s_0 \neq s_{\mathrm{halt}}$, so any halting computation has $m \ge 1$ steps.

#### Alphabet and Valid Word Format

Set $\Sigma := S \cup \{a, b, \#, |\}$ (with $a, b, \#, | \notin S$). A word $w \in \Sigma^*$ is *well-formed* if it has the form
$$w = s_0 \# | \; s_1 a^{x_{1,1}} \# b^{x_{2,1}} | \; s_2 a^{x_{1,2}} \# b^{x_{2,2}} | \; \cdots \; | \; s_m a^{x_{1,m}} \# b^{x_{2,m}} |$$
with $m \ge 1$, $x_{1,0} := 0$, $x_{2,0} := 0$, $x_{1,t}, x_{2,t} \in \mathbb{N}$ for all $1 \le t \le m$, such that:
1. $s_m = s_{\mathrm{halt}}$ and $s_t \in S \setminus \{s_{\mathrm{halt}}\}$ for all $0 \le t < m$;
2. For every $0 \le t < m$, letting $z_{r,t} := \mathbf{1}[x_{r,t} = 0] \in \{0, 1\}$, the deterministic rule $\delta_M(s_t, z_{1,t}, z_{2,t}) = (s', \Delta_1, \Delta_2)$ satisfies $s_{t+1} = s'$, where:
   - for `INC(r, s')`: $\Delta_r = +1$, $\Delta_{3-r} = 0$;
   - for `JZDEC(r, s_z, s_p)` with $z_{r,t} = 1$: $s' = s_z$, $\Delta_1 = \Delta_2 = 0$;
   - for `JZDEC(r, s_z, s_p)` with $z_{r,t} = 0$: $s' = s_p$, $\Delta_r = -1$, $\Delta_{3-r} = 0$.

Note that for every well-formed word $w$, the error at step $t \in \{0, \dots, m - 1\}$ on counter $r \in \{1, 2\}$ is the integer
$$e_{r,t} := x_{r,t+1} - x_{r,t} - \Delta_{r,t} \in \mathbb{Z}.$$
Because every valid `DEC` step has $z_{r,t} = 0$ (i.e., $x_{r,t} \ge 1$), the sequence $(s_0, x_{1,0}, x_{2,0}), \dots, (s_m, x_{1,m}, x_{2,m})$ is a valid halting computation of $M$ if and only if $w$ is well-formed and $e_{r,t} = 0$ for all $r \in \{1, 2\}$ and all $0 \le t < m$.

*(Moreover, the set of well-formed words is regular!)*

#### Construction of the 9-Register Copyless SSTT $T_M$

Registers: $X := \{\mathrm{acc}\} \cup \{p_{r,i}, q_{r,i} : r \in \{1, 2\}, \, i \in \{0, 1\}\}$ ($9$ registers).

Finite control states $Q$:
- Initial prefix states: $q_{\mathrm{init}}, q_{0,a}, q_{0,b}$.
- Block-start expectation states: $q_{\mathrm{exp}}(i, s)$ for $i \in \{0, 1\}$ and $s \in S$ (here $i = t \bmod 2$ is the parity of the upcoming block $t \ge 1$, and $s$ is the required state $s_t$).
- Counter-1 reading states: $q_{1}(i, s, z_1)$ for $i \in \{0, 1\}$, $s \in S$, $z_1 \in \{0, 1\}$.
- Counter-2 reading states: $q_{2}(i, s, z_1, z_2)$ for $i \in \{0, 1\}$, $s \in S$, $z_1, z_2 \in \{0, 1\}$.
- Accepting state $q_{\mathrm{acc}}$ and sink state $q_{\mathrm{bad}}$.

All transitions not listed below go to $q_{\mathrm{bad}}$ (leaving registers unchanged). Let $\Delta_{1,0}, \Delta_{2,0}, s_1$ be determined by $\delta_M(s_0, 1, 1) = (s_1, \Delta_{1,0}, \Delta_{2,0})$. Define the helper macro $\mathrm{upd}_\Delta(p, q)$ for $\Delta \in \{-1, 0, +1\}$ by:
$$\mathrm{upd}_{+1}(p, q) := (\mathrm{hlf}(p), \mathrm{dbl}(q)), \quad \mathrm{upd}_{-1}(p, q) := (\mathrm{dbl}(p), \mathrm{hlf}(q)), \quad \mathrm{upd}_{0}(p, q) := (p, q).$$
*(Note: $\mathrm{upd}_\Delta$ shifts the exponent of $p$ by $-\Delta$ and the exponent of $q$ by $+\Delta$.)*

1. **Block $t = 0$ (enforcing $s_0 \# |$):**
   - $q_{\mathrm{init}} \xrightarrow{s_0} q_{0,a}$: identity register update (no dependence on initial register values!).
   - $q_{0,a} \xrightarrow{\#} q_{0,b}$: identity update.
   - $q_{0,b} \xrightarrow{|} q_{\mathrm{exp}}(1, s_1)$: set $\mathrm{acc} := \mathrm{zero}$; for each $r \in \{1, 2\}$, set $(p_{r,0}, q_{r,0}) := \mathrm{upd}_{\Delta_{r,0}}(\mathrm{one}, \mathrm{one})$ and $(p_{r,1}, q_{r,1}) := (\mathrm{one}, \mathrm{one})$.
     *(In particular, $p_{r,0} \in \mathrm{shift}(2^{-\Delta_{r,0}})$, $q_{r,0} \in \mathrm{shift}(2^{\Delta_{r,0}})$, and $p_{r,1}, q_{r,1} \in \mathrm{shift}(1)$, regardless of the SSTT's initial register values.)*

2. **Block $t \ge 1$ with parity $i = t \bmod 2$ and previous parity $\bar{i} = 1 - i$:**
   - $q_{\mathrm{exp}}(i, s) \xrightarrow{s} q_1(i, s, 1)$: identity update.
   - Reading $a$ (counter $r = 1$): $q_1(i, s, z_1) \xrightarrow{a} q_1(i, s, 0)$ with
     $$(p_{1,\bar{i}}, q_{1,\bar{i}}) := (\mathrm{dbl}(p_{1,\bar{i}}), \mathrm{hlf}(q_{1,\bar{i}})), \qquad (p_{1,i}, q_{1,i}) := (\mathrm{hlf}(p_{1,i}), \mathrm{dbl}(q_{1,i})),$$
     and all other 5 registers unchanged.
   - Reading `#`: $q_1(i, s, z_1) \xrightarrow{\#} q_2(i, s, z_1, 1)$ with identity update.
   - Reading $b$ (counter $r = 2$): $q_2(i, s, z_1, z_2) \xrightarrow{b} q_2(i, s, z_1, 0)$ with
     $$(p_{2,\bar{i}}, q_{2,\bar{i}}) := (\mathrm{dbl}(p_{2,\bar{i}}), \mathrm{hlf}(q_{2,\bar{i}})), \qquad (p_{2,i}, q_{2,i}) := (\mathrm{hlf}(p_{2,i}), \mathrm{dbl}(q_{2,i})),$$
     and all other 5 registers unchanged.
   - Reading `|` from $q_2(i, s, z_1, z_2)$:
     - First flush the closing pair $\bar{i}$ into $\mathrm{acc}$ and reset pair $\bar{i}$ to $\mathrm{one}$:
       $$\mathrm{acc} := \mathrm{acc}\Big[p_{1,\bar{i}}\big[q_{1,\bar{i}}\big[p_{2,\bar{i}}\big[q_{2,\bar{i}}[+(\hole, -4)]\big]\big]\big]\Big],$$
       $$p_{1,\bar{i}} := \mathrm{one}, \quad q_{1,\bar{i}} := \mathrm{one}, \quad p_{2,\bar{i}} := \mathrm{one}, \quad q_{2,\bar{i}} := \mathrm{one}.$$
     - If $s = s_{\mathrm{halt}}$: leave pair $i$ unchanged and transition to $q_{\mathrm{acc}}$.
     - If $s \neq s_{\mathrm{halt}}$: let $(s', \Delta_1, \Delta_2) := \delta_M(s, z_1, z_2)$, set $(p_{r,i}, q_{r,i}) := \mathrm{upd}_{\Delta_r}(p_{r,i}, q_{r,i})$ for $r \in \{1, 2\}$, and transition to $q_{\mathrm{exp}}(\bar{i}, s')$.

3. **Output function $\mu$:** $\mu(q_{\mathrm{acc}}) := \mathrm{acc}[0]$ and $\mu(q) := 1$ for all $q \in Q \setminus \{q_{\mathrm{acc}}\}$.

**Copylessness check:** On every transition, each of the 9 registers appears at most once on the right-hand sides. In particular, on the `|` transition for block $t \ge 1$, the flush uses $\{\mathrm{acc}, p_{1,\bar{i}}, q_{1,\bar{i}}, p_{2,\bar{i}}, q_{2,\bar{i}}\}$ (each exactly once), while the $\Delta$-update uses $\{p_{1,i}, q_{1,i}, p_{2,i}, q_{2,i}\}$ (disjoint since $i \neq \bar{i}$), and $\mu(q_{\mathrm{acc}})$ uses $\mathrm{acc}$ once.

**Exactness invariant (by induction on $t \ge 1$):**
For any well-formed prefix $s_0 \# | s_1 a^{x_{1,1}} \# b^{x_{2,1}} | \cdots s_{t-1} a^{x_{1,t-1}} \# b^{x_{2,t-1}} |$ (with $s_{t-1} \neq s_{\mathrm{halt}}$), letting $i = t \bmod 2$ and $\bar{i} = 1 - i$, the machine reaches $q_{\mathrm{exp}}(i, s_t)$ with:
- $\mathrm{acc} \in \mathrm{shift}\!\left(\sum_{\ell=0}^{t-2} \sum_{r=1}^{2} (2^{e_{r,\ell}} + 2^{-e_{r,\ell}} - 2)\right)$ (empty sum $= 0$ for $t = 1$);
- $p_{r,\bar{i}} \in \mathrm{shift}(2^{-x_{r,t-1} - \Delta_{r,t-1}})$ and $q_{r,\bar{i}} \in \mathrm{shift}(2^{x_{r,t-1} + \Delta_{r,t-1}})$ for $r \in \{1, 2\}$;
- $p_{r,i} \in \mathrm{shift}(1)$ and $q_{r,i} \in \mathrm{shift}(1)$ for $r \in \{1, 2\}$.

*Base case $t = 1$ ($i = 1, \bar{i} = 0$):* Holds directly from step 1 since $x_{1,0} = x_{2,0} = 0$.

*Inductive step:* On reading $s_t a^{x_{1,t}} \# b^{x_{2,t}}$ with $i = t \bmod 2$:
- By Lemma 1(2), $p_{r,\bar{i}}$ is doubled $x_{r,t}$ times and $q_{r,\bar{i}}$ is halved $x_{r,t}$ times, giving
  $$p_{r,\bar{i}} \in \mathrm{shift}(2^{x_{r,t} - x_{r,t-1} - \Delta_{r,t-1}}) = \mathrm{shift}(2^{e_{r,t-1}}), \qquad q_{r,\bar{i}} \in \mathrm{shift}(2^{-e_{r,t-1}}).$$
- Simultaneously, $p_{r,i}$ is halved $x_{r,t}$ times and $q_{r,i}$ is doubled $x_{r,t}$ times, giving
  $$p_{r,i} \in \mathrm{shift}(2^{-x_{r,t}}), \qquad q_{r,i} \in \mathrm{shift}(2^{x_{r,t}}).$$
- At `#`, the DFA records $z_{1,t} = \mathbf{1}[x_{1,t} = 0]$; before `|`, it records $z_{2,t} = \mathbf{1}[x_{2,t} = 0]$.
- On reading `|`, by Lemma 1(3), flushing pair $\bar{i}$ adds $\sum_{r=1}^2 (2^{e_{r,t-1}} + 2^{-e_{r,t-1}} - 2)$ to $\mathrm{acc}$ and resets pair $\bar{i}$ to $\mathrm{shift}(1)$. If $s_t \neq s_{\mathrm{halt}}$, applying $\mathrm{upd}_{\Delta_{r,t}}$ to pair $i$ yields $p_{r,i} \in \mathrm{shift}(2^{-x_{r,t} - \Delta_{r,t}})$ and $q_{r,i} \in \mathrm{shift}(2^{x_{r,t} + \Delta_{r,t}})$, maintaining the invariant for $t + 1$. If $s_t = s_{\mathrm{halt}}$, the machine enters $q_{\mathrm{acc}}$ and outputs (by Lemma 1(4)):
  $$f_M(w) = \sum_{\ell=0}^{m-1} \sum_{r=1}^{2} \left(2^{e_{r,\ell}} + 2^{-e_{r,\ell}} - 2\right).$$

#### Gap Analysis

For any integer $e \in \mathbb{Z}$, write $g(e) := 2^e + 2^{-e} - 2 = \frac{(2^{|e|} - 1)^2}{2^{|e|}}$:
- $g(0) = 0$.
- For $e \neq 0$, $|e| \ge 1$ so $t := 2^{|e|} \ge 2$. Since $t + t^{-1} - 2$ is strictly increasing on $[1, \infty)$ (for $t_2 > t_1 \ge 1$, $(t_2 + t_2^{-1}) - (t_1 + t_1^{-1}) = (t_2 - t_1)(1 - \frac{1}{t_1 t_2}) > 0$), we have $g(e) \ge g(1) = 2 + \frac{1}{2} - 2 = \frac{1}{2}$.

Therefore:
- If $M$ halts from $(s_0, 0, 0)$, the unique valid halting run encoding $w^*$ reaches $q_{\mathrm{acc}}$ with all $e_{r,\ell} = 0$, giving $f_M(w^*) = 0$; since $f_M(w) \ge 0$ for all $w \in \Sigma^*$, $\min_w f_M(w) = \inf_w f_M(w) = 0$.
- If $M$ does not halt from $(s_0, 0, 0)$, every word $w \in \Sigma^*$ either fails to reach $q_{\mathrm{acc}}$ (so $f_M(w) = 1 \ge \frac{1}{2}$) or is well-formed and necessarily has some $e_{r,\ell} \neq 0$ (so $f_M(w) \ge g(e_{r,\ell}) \ge \frac{1}{2}$). Hence $\inf_w f_M(w) \ge \frac{1}{2}$. $\square$

---

## 4. Bonus Remark: Non-Negative Increments ($c \in \mathbb{Q}_{\ge 0}, d \in \mathbb{Q}_{>0}$)

**Theorem 2.** *Even when increments are restricted to non-negative rationals $c \in \{0, 1, 2, 3\} \subset \mathbb{Q}_{\ge 0}$ and scaling factors to $d \in \{\frac{1}{4}, \frac{1}{2}, 2, 4\} \subset \mathbb{Q}_{>0}$, deciding whether there exists $w \in \Sigma^*$ attaining $f(w) \le 2$ (equivalently $\min_{w \in \Sigma^*} f(w) = 2$) for a total function $f \in \mathrm{reg}(\mathbb{Q}_{\ge 0}, +c, *d)$ is undecidable.*

*Proof sketch.* First, if $s_0 = s_{\mathrm{halt}}$, output the trivial 1-state SSTT with constant output $\mu(q_0) := 2$ (so $\min_{w \in \Sigma^*} f_M^+(w) = 2$). Otherwise, modify $T_M$ as follows: initialize $\mathrm{acc} := +(\hole, 2)$ on the transition $q_{0,b} \xrightarrow{|} q_{\mathrm{exp}}(1, s_1)$, replace the flush on `|` with
$$\mathrm{acc} := \Big(*\Big(\big(\mathrm{dbl}(\mathrm{acc})\big)\big[p_{1,\bar{i}}\big[q_{1,\bar{i}}\big[p_{2,\bar{i}}\big[q_{2,\bar{i}}\big]\big]\big]\big], \; \tfrac{1}{4}\Big)\Big)\big[*(\hole, 4)\big],$$
and set $\mu(q) := 3$ for all $q \neq q_{\mathrm{acc}}$. By Lemma 1, each flush maps $\mathrm{shift}(S)$ to $\mathrm{shift}\!\left(\frac{2S + A_\ell}{4}\right) = \mathrm{shift}\!\left(2 + \frac{S - 2}{2} + \frac{A_\ell - 4}{4}\right)$, where $A_\ell := \sum_{r=1}^2 (2^{e_{r,\ell-1}} + 2^{-e_{r,\ell-1}}) \ge 4$ with equality iff $e_{1,\ell-1} = e_{2,\ell-1} = 0$. By induction, $f_M^+(w) = 2 + \sum_{\ell=1}^{m} 2^{-(m-\ell)} \cdot \frac{A_\ell - 4}{4} \ge 2$ on all well-formed $w$ (and $3 > 2$ otherwise), with equality $f_M^+(w) = 2$ if and only if $M$ halts and $w$ encodes the halting run. $\square$

*(Prior art & non-claim: Laure Daviaud and Andrew Ryzhikov, "Universality and Forall-Exactness of Cost Register Automata with Few Registers", *MFCS 2023*, LIPIcs 272:40:1–40:15, `doi:10.4230/LIPIcs.MFCS.2023.40`, Theorems 3 and 8, already proved undecidability of universality $\forall w : \mathcal{A}(w) > 1$ — i.e., exact-threshold attainment $\exists w : \mathcal{A}(w) \le 1$ — for 3-register copyless linear CRAs with resets over $(\mathbb{Q}_+, +, \times)$ using binary addition $+$ and exponential-contraction averaging $\varphi(c, d) = \frac{1}{2}(c + d)$. Although D&R do not treat $\mathcal{G}(+c, *d)$ SSTTs or Alur et al. §6, their Theorem 8 updates embed via Lemma 1 into 3-register $\mathrm{reg}(\mathbb{Q}_{\ge 0}, +c, *d)$ with $c \in \{0, 1, 2\}, d \in \{2^{-6}, \dots, 2^6\}$; thus Theorem 2 is an alternative 9-register $d \in \{\frac{1}{4}, \frac{1}{2}, 2, 4\}$ construction on the same machine as Theorem 1 rather than a first undecidability of attainment. Crucially, D&R's exponential decay yields no uniform gap — an error at step 1 followed by $k$ valid `test1` steps gives $1 + 9/2^{k+3} \to 1$ — so it does not settle $\inf_w f(w) \le K$, $\inf_w f(w) < K$, $\exists w : f(w) < K$, computing $\inf_w f(w)$, or approximation. Theorem 1 over $\mathbb{Q}$ resolves all of those formulations via the uniform constant gap $0$ vs. $\frac{1}{2}$. Neither theorem addresses the further restricted subcase $d \in [0, 1]$.)*
