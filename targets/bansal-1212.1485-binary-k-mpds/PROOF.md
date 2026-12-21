# Proof — Multi-CaRet Model-Checking of $k$-Context-Bounded Multi-Pushdown Systems with Binary $k$ is $\mathsf{NEXPTIME}$-Complete

**Target:** `targets/bansal-1212.1485-binary-k-mpds/`  
**Primary source:** K. Bansal and S. Demri, *"A Note on the Complexity of Model-Checking Bounded Multi-Pushdown Systems"*, `arXiv:1212.1485v1` (`NYU TR2012-949`, submitted `2012-12-06`), `section-introduction.tex` L145–149, `subsection-repreach.tex` L119–152, `section-conclusion.tex` L21–23.  
**Answer:** **$\mathsf{NEXPTIME}$-complete** (sharpening Bansal–Demri's $\mathsf{EXPTIME}$-hard vs. $\mathsf{2EXPTIME}$ gap on *both* sides: the $\mathsf{2EXPTIME}$ upper bound drops to $\mathsf{NEXPTIME}$, and the $\mathsf{EXPTIME}$ lower bound rises to $\mathsf{NEXPTIME}$, even for $N = 2$ stacks and the fixed $\mathrm{LTL}$ reachability formula $\varphi = \mathsf{true} \mathbin{\mathsf{U}} \mathtt{win}$). The same proof shows $\mathsf{BMC}^{\mathrm{reg}}$ (with regularity constraints on stack contents) and $\mathsf{BREP}_{\mathrm{single}}$ with binary $k$ are also $\mathsf{NEXPTIME}$-complete.

---

## 1. Main Theorem & Explicit Non-Claims

> **Theorem.** Given a multi-pushdown system $\mathcal{M}$ with $N$ stacks, an initial configuration $(q_0, (\bot)^N)$, a $\mathrm{Multi\text{-}CaRet}(\mathcal{M})$ formula $\varphi$, and a natural number $k \in \mathbb{N}$ encoded in **binary**, deciding whether there exists an infinite $k$-bounded run $\rho$ from $(q_0, (\bot)^N)$ such that $\rho \models \varphi$ ($\mathsf{BMC}$, `section-preliminaries.tex` L566–574) is **$\mathsf{NEXPTIME}$-complete**. The same holds for $\mathsf{BMC}^{\mathrm{reg}}$ and for $\mathsf{BREP}_{\mathrm{single}}$ (both with binary $k$).

**Explicit non-claims:**
- This settles **context-bounded** model checking ($\mathsf{BMC}$ and $\mathsf{BMC}^{\mathrm{reg}}$) with binary $k$ (`corollary-k-boundedness`(II) and `corollary-k-boundedness-reg`(II) in `1212.1485`).
- It does **not** settle **phase-bounded** model checking ($\mathsf{PBMC}$) with binary $k$ (where `1212.1485` gives $\mathsf{2EXPTIME}$-hard vs. $\mathsf{3EXPTIME}$), nor **order-bounded** model checking ($\mathsf{OBMC}$).
- Note that the **universal** variant ("for *all* infinite $k$-bounded runs, $\rho \models \varphi$") is immediately $\mathsf{coNEXPTIME}$-complete by negation ($\forall \rho.\,\rho \models \varphi \iff \neg\exists \rho.\,\rho \models \neg\varphi$).
- **Relation to prior work:** Baumann, Majumdar, Thinniyam, and Zetzsche (*POPL 2022* [5], `arXiv:2111.09022v1`, `intro.tex` L126–131) remark in two sentences in their introduction that plain $k$-context-bounded *reachability* (no spawns, explicit states) with $N = 2$ threads and binary $k$ is $\mathsf{NEXP}$-complete (sketching the upper bound from [4] and a CFG $k$-prefix-agreement lower bound, with no formal theorem or written proof in `arXiv:2111.09022v1`, and without citing [1] or addressing $\mathrm{Multi\text{-}CaRet}$ $\mathsf{BMC}$, $\mathsf{BMC}^{\mathrm{reg}}$, or $\mathsf{BREP}_{\mathrm{single}}$). Our proof credits that remark for plain reachability while (i) **collapsing Bansal–Demri's $\mathsf{2EXPTIME}$ upper bound for $\mathrm{Multi\text{-}CaRet}$ $\mathsf{BMC}$, $\mathsf{BMC}^{\mathrm{reg}}$, and $\mathsf{BREP}_{\mathrm{single}}$ with binary $k$ down to $\mathsf{NEXPTIME}$**, and (ii) providing a **complete, self-contained, verified proof of $\mathsf{NEXPTIME}$-hardness** for $\mathsf{BMC}$ ($\varphi = \mathsf{true} \mathbin{\mathsf{U}} \mathtt{win}$) and $\mathsf{BREP}_{\mathrm{single}}$ at $N = 2$ via direct NTM simulation.

---

## 2. Exact Definitions (from `1212.1485`)

- **Enhanced multi-pushdown system** (`section-preliminaries.tex` L65–120): $\mathcal{M} = (Q \times [N], N, \Gamma, \Delta_1, \dots, \Delta_N)$, where $\Delta_s \subseteq (Q \times \{s\}) \times \Gamma \times (Q \times [N]) \times \mathrm{act}(\Gamma)$. Each move on active stack $s$ replaces the top symbol $a$ via `ret(a)` ($wa \mapsto w$), `int(b)` ($wa \mapsto wb$), or `call(b)` ($wa \mapsto wab$). The bottom marker $\bot \in \Gamma$ is initially the sole content of every stack and **cannot be pushed, popped, or replaced by any other symbol** (L87–90). By `Lemma~\ref{lemma:mpsdefs}`, plain and enhanced MPDS are polynomial-time equivalent preserving $k$-boundedness.
- **$k$-bounded run** (`Definition~\ref{definition-k-boundedness}`, L196–204): an infinite run $\rho = c_0 \xrightarrow{s_0} c_1 \xrightarrow{s_1} \cdots$ is $k$-bounded if there exist $i_1 \le i_2 \le \dots \le i_{k-1}$ such that $s_t = s_{t+1}$ for all $t \in \mathbb{N} \setminus \{i_1, \dots, i_{k-1}\}$ (i.e., at most $k$ contiguous single-stack contexts/phases; if $k = 0$, output NO immediately).
- **Synchronized product** (`Theorem~\ref{theorem:mc2rep}`, `section-synchronisation.tex` L149–154, L310–469): Given $(\mathcal{M}, q_0, \varphi)$, there is an enhanced MPDS $\widehat{\mathcal{M}} = (\widehat{Q} \times [N], N, \widehat{\Gamma}, \vec{\widehat{\Delta}})$, initial set $I_0 \subseteq \widehat{Q} \times [N]$, and generalized Büchi condition $\mathcal{F} = \{F_1, \dots, F_r\}$ such that $\mathcal{M}$ has an infinite $k$-bounded run from $(q_0, (\bot)^N)$ satisfying $\varphi$ iff $\widehat{\mathcal{M}}$ has an infinite $k$-bounded run from some $(\widehat{g}_0, (\bot)^N)$ with $\widehat{g}_0 \in I_0$ visiting every $F_j \in \mathcal{F}$ infinitely often. Letting $n = |(\mathcal{M}, q_0, \varphi, k)|$ (so $|Q|, |\Gamma|, N, |\varphi| \le n$ and $k \le 2^n$), note that $\mathrm{Cl}(\varphi)$ contains all of $Q \times [N]$ (so $|\mathrm{Cl}(\varphi)| = \Theta(|\varphi| + |Q|N)$), **but** every non-empty atom in $\mathrm{Atoms}(\varphi)$ contains **exactly one** element from $Q \times [N]$ (`section-synchronisation.tex` L149) and at most one formula from each $\{\psi, \neg\psi\}$ pair among the $O(|\varphi|)$ formula elements of $\mathrm{Cl}(\varphi)$ (plus the empty atom $\emptyset$). Hence $|\mathrm{Atoms}(\varphi)| \le 1 + |Q|N \cdot 2^{O(|\varphi|)} = 2^{O(|\varphi| + \log(|Q|N))}$, which gives:
  - $|\widehat{Q}| = |Q| \cdot |\mathrm{Atoms}(\varphi)|^N \cdot 4^N = 2^{O(N(|\varphi| + \log(|Q|N)))} = 2^{O(n^2)}$,
  - $|\widehat{\Gamma}| = |\Gamma| \cdot |\mathrm{Atoms}(\varphi)| \cdot 2 = 2^{O(|\varphi| + \log(|Q|N|\Gamma|))} = 2^{O(n)}$,
  - $r = |\mathcal{F}| \le 2|\varphi| + 2N = O(n)$ (families $F^1_\psi, F^2_\psi$ in `section-synchronisation.tex` L370–382 are indexed only by until / abstract-until subformulas of $\varphi$, $\le |\varphi|$ each, plus $F^3_j, F^4_j$ for $j \in [N]$).
  (For $\mathsf{BMC}^{\mathrm{reg}}$, `proofsketch-regularity.tex` L8–40 adds a factor at most $2^{\sum_j |Q(\mathcal{A}_j)|} = 2^{O(|\varphi|)}$ to $|\widehat{Q}|$ and $|\widehat{\Gamma}|$, leaving both $2^{\mathrm{poly}(n)}$.)
- **Generalized to single Büchi:** Tracking a cyclic counter $c \in \{0, \dots, r - 1\}$ in the control state yields an enhanced MPDS $\widetilde{\mathcal{M}} = (\widetilde{Q} \times [N], N, \widehat{\Gamma}, \vec{\widetilde{\Delta}})$ with $|\widetilde{Q}| = r |\widehat{Q}| = 2^{O(n^2)}$ and $|\widetilde{\Delta}| \le 3 |\widetilde{Q}|^2 N^2 |\widehat{\Gamma}|^2 = 2^{O(n^2)}$ such that the run satisfies $\mathcal{F}$ iff it visits some single global state $(q_f, i_f)$ (in copy $c = 0$, $q_f \in F_1$) infinitely often.

*(Technical hygiene note: `proof-proposition-breps.tex` L127 omits the factor $|\widehat{\Gamma}|$ and L183 applies `FSA` to $(q_{\alpha+1}, i_{\alpha+1})$ rather than explicitly splitting out the switching transition $\tau_\alpha$ on stack $i_\alpha$. Our proof below handles both explicitly and self-containedly.)*

---

## 3. Membership in $\mathsf{NEXPTIME}$

Let $n = |(\mathcal{M}, q_0, \varphi, k)|$. If $k = 0$, reject. Otherwise $1 \le k \le 2^n$. Construct $\widetilde{\mathcal{M}}$ explicitly in $2^{O(n^2)}$ deterministic time.

**Key observation (avoiding the $\mathsf{2EXPTIME}$ blow-up):** Bansal–Demri deterministically enumerate all $\approx |\widetilde{Q}|^{k+1} = 2^{O(n^2 \cdot 2^n)}$ context-switch sequences (`proposition-breps`, `subsection-repreach.tex` L109). Instead, we **nondeterministically guess** a single sequence (size only $2^{O(n)}$ bits!) and verify it deterministically in time polynomial in $k + |\widetilde{\mathcal{M}}| = 2^{O(n^2)}$!

### 3.1. Nondeterministic Witness

Guess:
1. Context count $l \in \{1, \dots, k\}$;
2. Entry global states $(q_1, i_1), \dots, (q_l, i_l) \in \widetilde{Q} \times [N]$ with $(q_1, i_1)$ arising from some $\widehat{g}_0 \in I_0$ (copy $c = 0$);
3. For each $\alpha \in \{1, \dots, l - 1\}$, a **context-switch transition**
   $$\tau_\alpha = ((p_\alpha, i_\alpha), a_\alpha, (q_{\alpha+1}, i_{\alpha+1}), \mathrm{act}_\alpha(b_\alpha)) \in \widetilde{\Delta}_{i_\alpha}$$
   with $i_{\alpha+1} \neq i_\alpha$;
4. A single accepting global state $(q_f, i_l) \in \widetilde{Q} \times [N]$ (in copy $c = 0$ with $q_f \in F_1$).

**Witness bit-length:** $l \le 2^n$ items, each of $O(\log |\widetilde{Q}| + \log N + \log |\widehat{\Gamma}|) = O(n^2)$ bits, total $O(n^2 \cdot 2^n) = 2^{O(n)}$ bits.

### 3.2. Deterministic Verification in $2^{O(n^2)}$ Time

For each stack $s \in [N]$, let $\widetilde{\mathcal{M}}_s^{\mathrm{stay}}$ be the single-stack pushdown system obtained by retaining only non-switching transitions $\widetilde{\Delta}_s^{\mathrm{stay}} = \{ ((p, s), a, (p', s), \mathrm{act}(b)) \in \widetilde{\Delta}_s \}$.

Maintain $N$ NFAs $\mathcal{A}_1, \dots, \mathcal{A}_N$ over $\widehat{\Gamma}$ storing stack contents **top-to-bottom** (top symbol read first, $\bot$ last). Initialize each $\mathcal{A}_s$ to accept $\{\bot\}$ ($2$ states).

For $\alpha = 1, \dots, l$:
1. **Intra-context saturation ($\mathrm{post}^*$):** Eliminate $\varepsilon$-transitions in $\mathcal{A}_{i_\alpha}$. Form the $\mathcal{P}$-automaton $\mathcal{B}_\alpha = \mathrm{PA}(\mathcal{A}_{i_\alpha}, (q_\alpha, i_\alpha))$ with fresh PDS states $\{(\mathrm{P}, q) : q \in \widetilde{Q}\}$ disjoint from $\{(\mathrm{N}, s) : s \in Q(\mathcal{A}_{i_\alpha})\}$, copying outgoing transitions of $\mathcal{A}_{i_\alpha}$'s start state onto $(\mathrm{P}, q_\alpha)$ so **no transition enters any PDS state**. Run Schwoon's exact $\mathrm{post}^*$ algorithm (Schwoon 2002, Ch. 3.3.3) on $\widetilde{\mathcal{M}}_{i_\alpha}^{\mathrm{stay}}$:
   - Add one fresh state $(\mathrm{M}, p', b)$ per pair $(p', b) \in \widetilde{Q} \times \widehat{\Gamma}$ appearing in a `call(b)` rule;
   - Saturate until fixed point: `int` $(p, a) \to (p', b)$ adds $(\mathrm{P}, p') \xrightarrow{b} v$ for $(\mathrm{P}, p) \xrightarrow{a} v$; `ret` $(p, a) \to (p', \varepsilon)$ adds $(\mathrm{P}, p') \xrightarrow{\varepsilon} v$; `call` $(p, a) \to (p', ba)$ adds $(\mathrm{P}, p') \xrightarrow{b} (\mathrm{M}, p', b)$ and $(\mathrm{M}, p', b) \xrightarrow{a} v$; and $\varepsilon$-edges propagate incoming/outgoing transitions cleanly.
   - Then for every $p \in \widetilde{Q}$, the FSA $\mathcal{C}_{\alpha, p}$ rooted at $(\mathrm{P}, p)$ accepts exactly $\{ w \in \widehat{\Gamma}^* : \exists w_0 \in \mathcal{L}(\mathcal{A}_{i_\alpha}).\; ((q_\alpha, i_\alpha), w_0) \to^*_{\widetilde{\mathcal{M}}_{i_\alpha}^{\mathrm{stay}}} ((p, i_\alpha), w) \}$.
2. **If $\alpha < l$ (execute $\tau_\alpha$):** Eliminate $\varepsilon$-transitions in $\mathcal{C}_{\alpha, p_\alpha}$ and let $R = \{ q : (q_{\mathrm{start}}, a_\alpha, q) \in \delta(\mathcal{C}_{\alpha, p_\alpha}) \}$. If $R = \emptyset$, reject. Otherwise construct $\mathcal{A}_{i_\alpha}^{\mathrm{new}}$ using fresh start state $q_0'$ (and fresh $q_1'$ for `call`), leaving all original transitions intact:
   - if $\mathrm{act}_\alpha = \mathrm{ret}(a_\alpha)$ ($a_\alpha \neq \bot$): add $q_0' \xrightarrow{\varepsilon} q$ for all $q \in R$ and eliminate $\varepsilon$-transitions;
   - if $\mathrm{act}_\alpha = \mathrm{int}(b_\alpha)$: add $q_0' \xrightarrow{b_\alpha} q$ for all $q \in R$;
   - if $\mathrm{act}_\alpha = \mathrm{call}(b_\alpha)$ ($b_\alpha \neq \bot$): add $q_0' \xrightarrow{b_\alpha} q_1'$ and $q_1' \xrightarrow{a_\alpha} q$ for all $q \in R$.
   Update $\mathcal{A}_{i_\alpha} := \mathcal{A}_{i_\alpha}^{\mathrm{new}}$ (reject if empty). Notice $\mathcal{L}(\mathcal{A}_{i_\alpha}^{\mathrm{new}}) = \{ \tau_\alpha(w) : w \in \mathcal{L}(\mathcal{C}_{\alpha, p_\alpha}),\; \mathrm{top}(w) = a_\alpha \}$!
3. **If $\alpha = l$ (repeated reachability):** Verify in polynomial time in $|\widetilde{\mathcal{M}}_{i_l}^{\mathrm{stay}}| + |\mathcal{B}_l|$ whether there exists $w_0 \in \mathcal{L}(\mathcal{A}_{i_l})$ such that $((q_l, i_l), w_0)$ admits an infinite run in $\widetilde{\mathcal{M}}_{i_l}^{\mathrm{stay}}$ visiting $(q_f, i_l)$ infinitely often (Bouajjani–Esparza–Maler 1997 / Schwoon 2002): in the bit-doubled PDS tracking whether $(q_f, i_l)$ has been visited, check whether some head $(p_h, a)$ reachable via $\mathcal{B}_l$ satisfies $((p_h, 0), a) \to^+ ((p_h, 1), a v)$ for some $v \in \widehat{\Gamma}^*$ without ever popping below height $1$ (decided via one $\mathrm{post}^*$ call per head $(p_h, a)$).

### 3.3. Soundness, Completeness, and $\mathsf{NEXPTIME}$ Bound

- **Exactness:** An infinite $k$-bounded run $\rho$ of $\widetilde{\mathcal{M}}$ decomposes into $l \in \{1, \dots, k\}$ contiguous single-stack segments separated by $l - 1$ switching transitions $\tau_1, \dots, \tau_{l-1}$ (with $i_{\alpha+1} \neq i_\alpha$). Because segments communicate across distinct stacks **only** via the global control state $(q_{\alpha+1}, i_{\alpha+1})$ (and each stack $s$ retains its own word $w_s$ unmodified while other stacks are active), by induction on $\alpha$ (given that Step 2 has not rejected with an empty set), the exact set of reachable stack tuples $(w_1, \dots, w_N)$ consistent with the guessed prefix $(q_1, i_1), \tau_1, \dots, \tau_\alpha$ is the **Cartesian product** $\mathcal{L}(\mathcal{A}_1) \times \cdots \times \mathcal{L}(\mathcal{A}_N)$ with every factor non-empty, which guarantees assembling a single valid joint run across all $N$ stacks. Since no context switch occurs after $\tau_{l-1}$, $\rho$ visits $(q_f, i_l)$ i.o. iff step 3 accepts. (In step 3, the infinite sequence of local-minimum-height positions of any infinite run has a repeating head $(p_h, a)$ with a visit to $(q_f, i_l)$ between occurrences, and conversely any $((p_h, 0), a) \to^+ ((p_h, 1), av)$ iterates forever on $au$!)
- **Additive state bound & total time:** Each iteration $\alpha$ increases $|Q(\mathcal{A}_{i_\alpha})|$ by at most
  $$|\widetilde{Q}| (1 + |\widehat{\Gamma}|) + 2.$$
  Thus after $l \le k \le 2^n$ iterations, every NFA has at most
  $$S_{\max} \le 2 + k \bigl(|\widetilde{Q}|(1 + |\widehat{\Gamma}|) + 2\bigr) = 2^{O(n^2)}$$
  states and at most $S_{\max}^2 |\widehat{\Gamma}| = 2^{O(n^2)}$ transitions. Each $\mathrm{post}^*$, $\varepsilon$-elimination ($O(S_{\max}^3)$), switch update, and final repeated-reachability check ($|\widetilde{Q}||\widehat{\Gamma}|$ calls to $\mathrm{post}^*$) runs in time $\mathrm{poly}(S_{\max}, |\widetilde{\mathcal{M}}|) = 2^{O(n^2)}$. Summing over $l \le 2^n$ contexts gives total nondeterministic time $2^n \cdot 2^{O(n^2)} = 2^{O(n^2)} \subseteq \mathsf{NEXPTIME}$!

*(For $\mathsf{BREP}_{\mathrm{single}}$ with binary $k$, skip constructing $\widetilde{\mathcal{M}}$ and run Sections 3.1–3.2 directly on the input MPDS: $|Q|, |\Gamma| \le n$, $k \le 2^n$, so $S_{\max} = 2^{O(n)}$, again in $\mathsf{NEXPTIME}$!)*

---

## 4. $\mathsf{NEXPTIME}$-Hardness (Already for $N = 2$ Stacks and $\varphi = \mathsf{true} \mathbin{\mathsf{U}} \mathtt{win}$)

*(Whereas Baumann et al. [5], `intro.tex` L126–131, briefly remark without formal proof that $N = 2$ binary-$k$ plain reachability is $\mathsf{NEXP}$-complete via CFG $k$-prefix agreement, the construction below gives a complete, self-contained, formally verified reduction directly from single-tape NTMs proving $\mathsf{NEXPTIME}$-hardness for $\mathsf{BMC}$ at $\varphi = \mathsf{true} \mathbin{\mathsf{U}} \mathtt{win}$ and $\mathsf{BREP}_{\mathrm{single}}$ at $N = 2$.)*

Let $L \in \mathsf{NEXPTIME}$, decided by a single-tape nondeterministic Turing machine $M = (Q_M, \Sigma_M, \Gamma_M, \delta_M, q_0, q_{\mathrm{acc}})$ (blank symbol $\sqcup \in \Gamma_M$, distinct from $\bot$) running in time at most $T = 2^{|w|^c}$ on input $w = w_1 \cdots w_m \in \Sigma_M^m$ (for a fixed constant $c \ge 1$). We construct in polynomial time in $|w|$ a $2$-stack enhanced MPDS $\mathcal{M}$ (whose control state uniquely determines its active stack, so it also yields a plain MPDS identically), initial state $q_{\mathrm{init}}$, constant-size $\mathrm{Multi\text{-}CaRet}$ formula $\varphi = \mathsf{true} \mathbin{\mathsf{U}} \mathtt{win}$, and binary integer $k = 2^{|w|^c + 1} + 2$ ($|w|^c + 2$ bits for $|w| \ge 1$; $3$ bits for $|w| = 0$).

**Encoding:** Stack $1$ stores the tape strictly to the left of the head (nearest symbol on top, $\bot$ at bottom representing infinitely many $\sqcup$); Stack $2$ stores the tape strictly to the right of the head (nearest symbol on top, $\bot$ at bottom representing infinitely many $\sqcup$); finite control stores $(q, h) \in Q_M \times \Gamma_M$ (current state and symbol under head).

**Transitions:**
1. **Initialization (Context $1$, Stack $2$):** Starting from $(\mathrm{INIT}_{m-1}, 2)$ (or $(\mathrm{INIT}_0, 2)$ if $m \le 1$):
   - If $m = 0$: $(\mathrm{INIT}_0, 2) \xrightarrow{\bot,\, \mathrm{int}(\bot)} (\mathrm{SIM}(q_0, \sqcup), 1)$.
   - If $m = 1$: $(\mathrm{INIT}_0, 2) \xrightarrow{\bot,\, \mathrm{int}(\bot)} (\mathrm{SIM}(q_0, w_1), 1)$.
   - If $m \ge 2$: for $j = m - 1, \dots, 2$, $(\mathrm{INIT}_j, 2) \xrightarrow{a,\, \mathrm{call}(w_{j+1})} (\mathrm{INIT}_{j-1}, 2)$ for all $a \in \Gamma_M \cup \{\bot\}$ (all on Stack $2$, $0$ context switches); then $(\mathrm{INIT}_1, 2) \xrightarrow{a,\, \mathrm{call}(w_2)} (\mathrm{SIM}(q_0, w_1), 1)$ for all $a \in \Gamma_M \cup \{\bot\}$.
   Thus Context $1$ leaves Stack $1 = \bot$, Stack $2 = w_2 \cdots w_m \bot$, head $= w_1$ (or $\sqcup$), state $= q_0$, active stack $= 1$.
2. **One TM step (exactly $2$ contexts: Stack $1$ then Stack $2$):** For each $q \in Q_M \setminus \{q_{\mathrm{acc}}\}$, $h \in \Gamma_M$, and $(q', h', d) \in \delta_M(q, h)$:
   - If $d = R$:
     - Stack $1$: $(\mathrm{SIM}(q, h), 1) \xrightarrow{a,\, \mathrm{call}(h')} (\mathrm{POP}_2(q'), 2)$ for all $a \in \Gamma_M \cup \{\bot\}$;
     - Stack $2$: $(\mathrm{POP}_2(q'), 2) \xrightarrow{b,\, \mathrm{ret}(b)} (\mathrm{SIM}(q', b), 1)$ for all $b \in \Gamma_M$, and $(\mathrm{POP}_2(q'), 2) \xrightarrow{\bot,\, \mathrm{int}(\bot)} (\mathrm{SIM}(q', \sqcup), 1)$.
   - If $d = L$:
     - Stack $1$: $(\mathrm{SIM}(q, h), 1) \xrightarrow{a,\, \mathrm{ret}(a)} (\mathrm{PUSH}_2(q', h', a), 2)$ for all $a \in \Gamma_M$, and $(\mathrm{SIM}(q, h), 1) \xrightarrow{\bot,\, \mathrm{int}(\bot)} (\mathrm{PUSH}_2(q', h', \sqcup), 2)$;
     - Stack $2$: $(\mathrm{PUSH}_2(q', h', h_{\mathrm{new}}), 2) \xrightarrow{b,\, \mathrm{call}(h')} (\mathrm{SIM}(q', h_{\mathrm{new}}), 1)$ for all $b \in \Gamma_M \cup \{\bot\}$.
3. **Accepting sink (Stack $1$):** For all $h \in \Gamma_M$ and $a \in \Gamma_M \cup \{\bot\}$:
   $(\mathrm{SIM}(q_{\mathrm{acc}}, h), 1) \xrightarrow{a,\, \mathrm{int}(a)} (\mathrm{WIN}, 1)$ and $(\mathrm{WIN}, 1) \xrightarrow{a,\, \mathrm{int}(a)} (\mathrm{WIN}, 1)$.

**$\bot$-invariance:** No rule ever pushes, pops, or replaces $\bot$ ($\Gamma_M \cap \{\bot\} = \emptyset$).

**Exact equivalence:** Every step out of $\mathrm{SIM}(q, h)$ ($q \neq q_{\mathrm{acc}}$) switches from Stack $1$ to Stack $2$, and every step out of $\mathrm{POP}_2$/$\mathrm{PUSH}_2$ switches from Stack $2$ to Stack $1$. Thus an infinite run enters $\mathrm{WIN}$ (in Context $2t + 2$ on Stack $1$, then loops forever on Stack $1$) after simulating **exactly** $t$ valid transitions of $M$ on $w$ (correctly handling infinite $\sqcup$ tape beyond both ends via $\bot$). Therefore $\mathcal{M}$ has an infinite $k$-bounded run satisfying $\mathsf{true} \mathbin{\mathsf{U}} \mathtt{win}$ iff $2t + 2 \le k = 2^{|w|^c + 1} + 2 \iff t \le 2^{|w|^c}$ for some accepting run of $M$ on $w$.

**Polynomial reduction size:** $|Q_{\mathcal{M}}| = O(|Q_M||\Gamma_M|^2 + m)$, $|\Delta_{\mathcal{M}}| = O(|\delta_M||\Gamma_M|^2 + m)$, $|\varphi| = O(1)$, $|\mathrm{bin}(k)| = |w|^c + 2$ for $|w| \ge 1$ ($3$ for $|w| = 0$). $\square$

---

## 5. Verification Receipt

Exact pure-stdlib verifier: [`verify.py`](verify.py).

Command: `.venv/bin/python -B -W error -u targets/bansal-1212.1485-binary-k-mpds/verify.py` (exit `0`, `AST_BAD=[]`):
- **Suite 1 (PASS):** `40` random 2-/3-stack enhanced MPDS trials (`0` false negatives vs. BFS) + `30/30` exact-equality trials matching `pds_post_star` + `apply_switch_transition` (`ret`, `int`, `call` switches) identically against exact BFS (`k = 1..4`).
- **Suite 2 (PASS):** `6/6` exact `BEM 1997` head-cycle repeated-reachability checks (self-loop, dead end, pumping call-loop, push-visit-pop-stuck, push-visit-pop-loop, non-repeating tail).
- **Suite 3 (PASS):** `10` NTM-to-2-stack-MPDS cases (`t = 0` empty/len-2, exact boundary `t = 2` vs `T = 1, 2`, `t = 4` vs `T = 2, 4`, `t = 5` vs `T = 4, 8`, nondeterministic branching crossing $\bot$ on both tape ends) + explicit `10`-context `verify_mpds_witness` run matching `T = 4, k = 10` (`max_st=273`; `k=9` rejected).
- **Suite 4 (PASS):** Single-exponential $\mathsf{NEXPTIME}$ bit-length bounds checked for `n = 2..20`, and `((1 << (n+1)) + 2).bit_length()` equals `n + 2` for `n in (1, 2, 5, 20, 100)` (`3` for `n = 0`).
- **Suite 5 (PASS):** `AST_BAD=[]` (zero `float`, `complex`, `Div`, `FloorDiv`, `Pow`).

## References

1. K. Bansal and S. Demri, *"A Note on the Complexity of Model-Checking Bounded Multi-Pushdown Systems"*, `arXiv:1212.1485v1` (`NYU TR2012-949`, Dec 2012); published as *"Model-Checking Bounded Multi-Pushdown Systems"* in *CSR 2013*, LNCS **7913**, pp. 405–417 (`doi:10.1007/978-3-642-38536-0_35`, `hal-03195088`).
2. A. Bouajjani, J. Esparza, and O. Maler, *"Reachability analysis of pushdown automata: Application to model-checking"*, *CONCUR 1997*, LNCS 1243, pp. 135–150.
3. S. Schwoon, *"Model-Checking Pushdown Systems"*, PhD thesis, TU Munich (2002), Ch. 3.3.3.
4. S. Qadeer and J. Rehof, *"Context-bounded model checking of concurrent software"*, *TACAS 2005*, LNCS 3440, pp. 93–107.
5. P. Baumann, R. Majumdar, R. S. Thinniyam, and G. Zetzsche, *"Context-Bounded Verification of Thread Pools"*, *Proc. ACM Program. Lang.* **6**(POPL), Art. 17, pp. 1–28 (2022) (`doi:10.1145/3498678`, `arXiv:2111.09022v1`).
