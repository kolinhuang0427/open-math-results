# Proof: Unbounded Popping Does Not Generalize to $\mathrm{vPDA}_\bot$ (Equivalence Splitting and $\mathsf{PSPACE}$-Hardness)

**Target:** `arXiv:0901.2068v1` (*LMCS* 5(1:2):1–28, 2009, `doi:10.2168/lmcs-5(1:2)2009`), `0901.2068v1.tex`, L1803–1806.

## Preliminaries ($\mathrm{vPDA}_\bot$ and $\mathrm{v1CA}_\bot$)

Following `0901.2068v1.tex` L456–500 (with empty-stack returns as in Alur–Madhusudan 2004, `\cite{AM:vPDA:04}`), let $\mathit{Act} = \mathit{Act}_c \uplus \mathit{Act}_r \uplus \mathit{Act}_i$ be finite disjoint sets of call, return, and internal actions. A **visibly one-counter automaton with empty-stack returns** ($\mathrm{v1CA}_\bot$, a subclass of $\mathrm{vPDA}_\bot$) has finite state set $Q$, stack alphabet $\Gamma = \{I, Z\}$ (where $Z$ is the permanent bottom-of-stack marker), and rules of the form:
- **call** ($a \in \mathit{Act}_c$): $pI \xrightarrow{a} qII$ or $pZ \xrightarrow{a} qIZ$;
- **return** ($a \in \mathit{Act}_r$): $pI \xrightarrow{a} q\epsilon$ or $pZ \xrightarrow{a} qZ$;
- **internal** ($a \in \mathit{Act}_i$): $pI \xrightarrow{a} qI$ or $pZ \xrightarrow{a} qZ$.

(Equivalently, omitting $Z$, empty-stack configurations $p\epsilon$ obey $p\epsilon \xrightarrow{a} qI$ for calls, $p\epsilon \xrightarrow{a} q\epsilon$ for returns, and $p\epsilon \xrightarrow{a} q\epsilon$ for internals; the two labelled transition systems are isomorphic via $pI^k Z \leftrightarrow pI^k$.)

We use the standard definitions of behavioral equivalences from `0901.2068v1.tex` L271–417 and van Glabbeek's spectrum:
- $\mathrm{Traces}(s) = \{w \in \mathit{Act}^* : \exists s'.\, s \xrightarrow{w} s'\}$, and $s \equiv_{\mathrm{tr}} t$ iff $\mathrm{Traces}(s) = \mathrm{Traces}(t)$.
- $\mathrm{CompletedTraces}(s) = \{w \in \mathit{Act}^* : \exists s'.\, s \xrightarrow{w} s' \text{ and } I(s') = \emptyset\}$, and $s \equiv_{\mathrm{ct}} t$ iff $\mathrm{Traces}(s) = \mathrm{Traces}(t)$ and $\mathrm{CompletedTraces}(s) = \mathrm{CompletedTraces}(t)$.
- $\mathrm{Failures}(s) = \{(w, X) \in \mathit{Act}^* \times 2^{\mathit{Act}} : \exists s'.\, s \xrightarrow{w} s' \text{ and } I(s') \cap X = \emptyset\}$, and $s \equiv_{\mathrm{f}} t$ iff $\mathrm{Failures}(s) = \mathrm{Failures}(t)$.
- $\mathrm{Ready}(s) = \{(w, Y) \in \mathit{Act}^* \times 2^{\mathit{Act}} : \exists s'.\, s \xrightarrow{w} s' \text{ and } I(s') = Y\}$, and $s \equiv_{\mathrm{r}} t$ iff $\mathrm{Ready}(s) = \mathrm{Ready}(t)$.
- Simulation ($\equiv_{\mathrm{sim}}$), ready simulation ($\equiv_{\mathrm{rs}}$), 2-nested simulation ($\equiv_{\mathrm{2s}}$), and bisimilarity ($\sim$) are defined exactly as in `0901.2068v1.tex` L287–349.

A process $s$ is **$\equiv$-regular** if there exists a finite-state LTS $F = (S_F, \mathit{Act}, \to_F)$ and $f_0 \in S_F$ such that $s \equiv f_0$ (in the disjoint-union LTS).

Note the standard inclusions (all contained between $\equiv_{\mathrm{tr}}$ and $\sim$):
$$\sim \;\subseteq\; \equiv_{\mathrm{2s}} \;\subseteq\; \equiv_{\mathrm{rs}} \;\subseteq\; \equiv_{\mathrm{r}} \;\subseteq\; \equiv_{\mathrm{f}} \;\subseteq\; \equiv_{\mathrm{ct}} \;\subseteq\; \equiv_{\mathrm{tr}}, \qquad \equiv_{\mathrm{rs}} \;\subseteq\; \equiv_{\mathrm{sim}} \;\subseteq\; \equiv_{\mathrm{tr}}.$$
(In particular, if $s$ is **not** $\equiv_1$-regular and $\equiv_2 \subseteq \equiv_1$, then $s$ is **not** $\equiv_2$-regular; indeed, $s \equiv_2 f_0$ would imply $s \equiv_1 f_0$.)

---

## Theorem 1 (Failure of Unbounded Popping and of Any Equivalence-Independent Generalization)

### Part (a): Original unbounded popping fails on a 1-state deterministic $\mathrm{v1CA}_\bot$

Let $Q = \{p\}$, $\mathit{Act}_c = \{c\}$, $\mathit{Act}_r = \{r\}$, $\mathit{Act}_i = \emptyset$, and rules:
$$pZ \xrightarrow{c} pIZ, \quad pI \xrightarrow{c} pII, \quad pI \xrightarrow{r} p\epsilon, \quad pZ \xrightarrow{r} pZ.$$
For every $d \in \mathbb{N}$, $pZ \xrightarrow{c^d} pI^d Z \xrightarrow{r^d} pZ$ with $h(r^d) = -d$, so $pZ$ satisfies Srba's original unbounded popping property (`0901.2068v1.tex` L1424–1430). Yet $R = \{(pI^k Z, s_0) : k \ge 0\}$ is a bisimulation between $pZ$ and the 1-state LTS $s_0 \xrightarrow{c} s_0,\; s_0 \xrightarrow{r} s_0$. Hence $pZ$ is $\sim$-regular (and $\equiv$-regular for every equivalence $\equiv$ between $\equiv_{\mathrm{tr}}$ and $\sim$).

### Part (b): Regularity classes strictly separate on a 3-state total-return $\mathrm{v1CA}_\bot$

Let $Q = \{p_0, p_1, p_u\}$, $\mathit{Act}_c = \{c\}$, $\mathit{Act}_r = \{r\}$, $\mathit{Act}_i = \{a\}$, and rules:
- From $p_0$: $p_0 Z \xrightarrow{c} p_0 IZ$, $p_0 I \xrightarrow{c} p_0 II$, $p_0 Z \xrightarrow{r} p_u Z$, $p_0 I \xrightarrow{r} p_u \epsilon$, $p_0 I \xrightarrow{r} p_1 \epsilon$.
- From $p_1$: $p_1 I \xrightarrow{r} p_1 \epsilon$, $p_1 Z \xrightarrow{r} p_1 Z$, $p_1 Z \xrightarrow{a} p_1 Z$.
- From $p_u$: $p_u Z \xrightarrow{c} p_u IZ$, $p_u I \xrightarrow{c} p_u II$, $p_u Z \xrightarrow{r} p_u Z$, $p_u I \xrightarrow{r} p_u \epsilon$, $p_u Z \xrightarrow{a} p_u Z$, $p_u I \xrightarrow{a} p_u I$.

Consider the 2-state finite LTS $F_2 = (\{s_0, s_u\}, \{a, c, r\}, \to)$ with transitions $s_0 \xrightarrow{c} s_0$, $s_0 \xrightarrow{r} s_u$, and $s_u \xrightarrow{x} s_u$ for all $x \in \{a, c, r\}$.

1. **$p_0 Z$ is simulation-regular (hence trace-regular):**
   - $R_1 := \{(p_0 I^k Z, s_0) : k \ge 0\} \cup \{(p_1 I^k Z, s_u) : k \ge 0\} \cup \{(p_u I^k Z, s_u) : k \ge 0\}$ is a simulation witnessing $p_0 Z \preceq_{\mathrm{sim}} s_0$ (every transition of $p_0 I^k Z$ on $c$ goes to $p_0 I^{k+1} Z$ matched by $s_0 \xrightarrow{c} s_0$, and on $r$ goes to $p_1$ or $p_u$ matched by $s_0 \xrightarrow{r} s_u$; every transition of $p_1$ or $p_u$ is matched by $s_u$'s universal self-loops).
   - $R_2 := \{(s_0, p_0 I^k Z) : k \ge 0\} \cup \{(s_u, p_u I^k Z) : k \ge 0\}$ is a simulation witnessing $s_0 \preceq_{\mathrm{sim}} p_0 Z$ ($s_0 \xrightarrow{c} s_0$ matched by $p_0 I^k Z \xrightarrow{c} p_0 I^{k+1} Z$; $s_0 \xrightarrow{r} s_u$ matched by $p_0 I^k Z \xrightarrow{r} p_u I^{\max(k-1, 0)} Z$; $s_u \xrightarrow{x} s_u$ matched by $p_u I^m Z$ for all $x \in \{a, c, r\}$ and all $m \ge 0$).
   Thus $p_0 Z \equiv_{\mathrm{sim}} s_0$ and hence also $p_0 Z \equiv_{\mathrm{tr}} s_0$.

2. **$p_0 Z$ is NOT failures-regular (hence NOT readiness-, NOT ready-simulation-, NOT 2-nested-simulation-, and NOT bisimulation-regular):**
   Consider any pair $(c^d r^j, \{a\})$ with $d \ge 1$ and $j \ge 1$. The configurations reachable from $p_0 Z$ via $c^d r^j$ are:
   - for $1 \le j < d$: $p_1 I^{d-j} Z$ (with $I = \{r\}$, which satisfies $I \cap \{a\} = \emptyset$) and $p_u I^{d-j} Z$ (with $I = \{a, c, r\}$);
   - for $j \ge d$: $p_1 Z$ (with $I = \{a, r\}$) and $p_u Z$ (with $I = \{a, c, r\}$).
   Thus $(c^d r^j, \{a\}) \in \mathrm{Failures}(p_0 Z)$ iff $1 \le j < d$.

   Suppose for contradiction that $p_0 Z \equiv_{\mathrm{f}} f_0$ for some finite-state LTS $F = (S_F, \{a, c, r\}, \to_F)$ with $f_0 \in S_F$. Define the language
   $$L_{\{a\}} := \{w \in \{a, c, r\}^* : (w, \{a\}) \in \mathrm{Failures}(F, f_0)\}.$$
   Since $F$ is finite-state, $L_{\{a\}}$ is regular (accepted by the NFA obtained from $F$ by taking initial state $f_0$ and accepting states $\{f \in S_F : a \notin I(f)\}$). By closure of regular languages under intersection,
   $$L_{\{a\}} \cap c^+ r^+ = \{c^d r^j : 1 \le j < d\}$$
   would be regular, contradicting the pumping lemma (for pumping length $p \ge 1$, take $c^{p+1} r^p$; pumping the $c$-prefix down to $c^{p+1-|v|} r^p$ violates $j < d$ since $|v| \ge 1$).

   Hence $p_0 Z$ is not failures-regular. Since $\sim \;\subseteq\; \equiv_{\mathrm{2s}} \;\subseteq\; \equiv_{\mathrm{rs}} \;\subseteq\; \equiv_{\mathrm{r}} \;\subseteq\; \equiv_{\mathrm{f}}$, it is also not regular w.r.t. readiness, ready simulation, 2-nested simulation, or bisimilarity.

   *(Direct verification for ready simulation, for completeness:* if $p_0 Z \equiv_{\mathrm{rs}} f_0$ with $|S_F| = n$, replay $p_0 Z \xrightarrow{c^{n+2} r} p_1 I^{n+1} Z \xrightarrow{r^{n+1}} p_1 Z$ in $F$ via $p_0 Z \preceq_{\mathrm{rs}} f_0$ to obtain $f_0 \xrightarrow{c^{n+2} r}_F f_{n+1} \xrightarrow{r}_F f_n \cdots \xrightarrow{r}_F f_0'$ with $I(f_k) = \{r\}$ for $1 \le k \le n+1$ and $I(f_0') = \{a, r\}$. By $f_0 \preceq_{\mathrm{rs}} p_0 Z$, the trace $c^{n+2} r$ reaching $f_{n+1}$ must be matched by a configuration with $I = \{r\}$, uniquely $p_1 I^{n+1} Z$, so $f_{n+1} \preceq_{\mathrm{rs}} p_1 I^{n+1} Z$. By pigeonhole, $f_j = f_i$ for some $1 \le i < j \le n + 1$, giving $f_{n+1} \xrightarrow{r^{n+1-(j-i)}}_F f_0'$, which $p_1 I^{n+1} Z$ must match with its unique $r^{n+1-(j-i)}$-successor $p_1 I^{j-i} Z$ — impossible since $I(p_1 I^{j-i} Z) = \{r\} \neq \{a, r\} = I(f_0')$.)

### Part (c): Completed-trace separation

In Part (b), delete the two empty-stack rules $p_1 Z \xrightarrow{r} p_1 Z$ and $p_1 Z \xrightarrow{a} p_1 Z$ (so $I(p_1 Z) = \emptyset$). Still $p_0 Z \equiv_{\mathrm{sim}} s_0$ (the exact same relations $R_1, R_2$ are simulations, since $p_1 Z$ has no outgoing transitions to match in $R_1$, and $R_2$ never visits $p_1$), hence $p_0 Z$ remains simulation-regular and trace-regular. However, $\mathrm{CompletedTraces}(p_0 Z) = \{c^d r^d : d \ge 1\}$ (since $p_u$ and $p_0$ and $p_1 I^m Z$ for $m \ge 1$ all have non-empty initial action sets), which is not regular! Thus $p_0 Z$ is not completed-trace-regular either.

*(Note: Part (b) requires no deadlocks at all — every configuration has an outgoing transition and every empty-stack configuration accepts all return actions — and already separates trace and simulation equivalence from failures, readiness, ready simulation, 2-nested simulation, and bisimilarity.)*

### Corollary 1

Unlike Theorem `thm:popping` (`0901.2068v1.tex` L1489–1495), no equivalence-independent property $\mathcal{P}$ of a $\mathrm{vPDA}_\bot$ process can satisfy "$pZ$ has $\mathcal{P}$ iff $pZ$ is not $\equiv$-regular" for all equivalences $\equiv$ between trace equivalence and bisimilarity. $\square$

---

## Theorem 2 ($\mathsf{PSPACE}$-Hardness of Regularity Checking on $\mathrm{v1CA}_\bot$ and $\mathrm{vPDA}_\bot$)

Even if one fixes a single equivalence $\equiv$, regularity checking on $\mathrm{v1CA}_\bot$ (and hence on $\mathrm{vPDA}_\bot$) is $\mathsf{PSPACE}$-hard under log-space many-one reductions for $\equiv \;\in \{\equiv_{\mathrm{tr}}, \equiv_{\mathrm{ct}}, \equiv_{\mathrm{f}}, \equiv_{\mathrm{r}}\}$. Consequently, no polynomial-time algorithm analogous to Srba's Lemma `lem:inP` (`NL`-complete for $\mathrm{v1CA}$, `P`-complete for $\mathrm{vPDA}$) exists unless $\mathsf{P} = \mathsf{PSPACE}$.

### Generic Log-Space Reduction

Let $F_A = (Q_A, \Sigma, \to_A, q_A)$ and $F_B = (Q_B, \Sigma, \to_B, q_B)$ be two finite-state LTSs over a finite alphabet $\Sigma$ (with $Q_A, Q_B$ disjoint). Pick three fresh actions $c \in \mathit{Act}_c$, $r \in \mathit{Act}_r$, $a_0 \in \mathit{Act}_i$ disjoint from $\Sigma$, and let all actions in $\Sigma$ be internal ($\mathit{Act}_i := \Sigma \cup \{a_0\}$). Pick two fresh states $p_0, t$ disjoint from $Q_A \cup Q_B$. Construct the $\mathrm{v1CA}_\bot$ $\Delta(F_A, F_B)$ with state set $Q := \{p_0, t\} \cup Q_A \cup Q_B$, stack alphabet $\{I, Z\}$, and rules:
- $p_0 Z \xrightarrow{c} p_0 IZ$, $p_0 I \xrightarrow{c} p_0 II$, $p_0 I \xrightarrow{r} t\epsilon$, $p_0 Z \xrightarrow{r} tZ$;
- $tI \xrightarrow{r} t\epsilon$, $tZ \xrightarrow{r} tZ$, $tI \xrightarrow{a_0} q_A I$, $tZ \xrightarrow{a_0} q_B Z$;
- for every $(q, \sigma, q') \in {\to_A} \cup {\to_B}$: $qI \xrightarrow{\sigma} q'I$ and $qZ \xrightarrow{\sigma} q'Z$.

Clearly $\Delta(F_A, F_B)$ is a valid $\mathrm{v1CA}_\bot$ (hence $\mathrm{vPDA}_\bot$) constructible in log space. Note that from any $qI^m Z$ ($q \in Q_A \cup Q_B$, $m \ge 0$), the stack height never changes and the generated sub-LTS is isomorphic to $(F_A, q)$ or $(F_B, q)$.

### Correctness Lemma: $p_0 Z$ is $\equiv$-regular $\iff$ $q_A \equiv q_B$ (for $\equiv \;\in \{\equiv_{\mathrm{tr}}, \equiv_{\mathrm{ct}}, \equiv_{\mathrm{f}}, \equiv_{\mathrm{r}}\}$)

Let $s_0$ be the root of the finite-state LTS $G_B$ formed from the disjoint union of $F_B$ with two fresh states $\{s_0, s_t\}$ and transitions $s_0 \xrightarrow{c} s_0$, $s_0 \xrightarrow{r} s_t$, $s_t \xrightarrow{r} s_t$, $s_t \xrightarrow{a_0} q_B$.

**($\Leftarrow$) Suppose $q_A \equiv q_B$.** Compare the reachable transitions of $p_0 Z$ and $s_0$:
- Traces in $c^*$ reach $p_0 I^d Z$ (resp. $s_0$), both with initial set $I = \{c, r\}$;
- Traces $c^d r^j$ ($d \ge 0$, $j \ge 1$) reach $tI^{\max(d-j, 0)} Z$ (resp. $s_t$), both with initial set $I = \{r, a_0\}$;
- Traces $c^d r^j a_0 w$ ($d \ge 0$, $j \ge 1$, $w \in \Sigma^*$) lead to states whose behavior is isomorphic to $q_A$ (if $1 \le j < d$) or $q_B$ (if $j \ge d$) in $\Delta(F_A, F_B)$, versus $q_B$ in $G_B$;
- No other action sequences are enabled from $p_0 Z$ or $s_0$.

Since $q_A \equiv q_B$ (so $q_A$ and $q_B$ have identical traces, completed traces, failures, or ready pairs respectively), it follows immediately that $p_0 Z \equiv s_0$. (For $\equiv_{\mathrm{ct}}$: $p_0 I^d Z, s_0, t I^m Z, s_t$ all have non-empty initial sets, so completed traces are precisely $\{c^d r^j a_0 w : w \in \mathrm{CompletedTraces}(q_A)\}$ for $1 \le j < d$ and with $q_B$ for $j \ge d$. For $\equiv_{\mathrm{f}}$ and $\equiv_{\mathrm{r}}$: after any $c^d$ or $c^d r^j$, the initial action sets coincide identically with those of $s_0$ and $s_t$, and after $c^d r^j a_0 w$ they coincide with those of $q_A$ vs. $q_B$.) Thus $p_0 Z$ is $\equiv$-regular.

**($\Rightarrow$) Suppose $q_A \not\equiv q_B$.**
- *Trace ($\equiv_{\mathrm{tr}}$):* Pick $w \in \mathrm{Traces}(q_A) \triangle \mathrm{Traces}(q_B)$. For any $d \ge 1$ and $j \ge 1$, $c^d r^j a_0 w \in \mathrm{Traces}(p_0 Z)$ holds iff $1 \le j < d$ (if $w \in \mathrm{Traces}(q_A) \setminus \mathrm{Traces}(q_B)$) or iff $j \ge d$ (if $w \in \mathrm{Traces}(q_B) \setminus \mathrm{Traces}(q_A)$). Thus $\mathrm{Traces}(p_0 Z) \cap c^+ r^+ a_0 w$ is either $\{c^d r^j a_0 w : 1 \le j < d\}$ or $\{c^d r^j a_0 w : j \ge d \ge 1\}$, neither of which is regular by the pumping lemma (since if $\mathrm{Traces}(p_0 Z) = \mathrm{Traces}(F, f_0)$ for a finite-state LTS $F$, then $\mathrm{Traces}(F, f_0)$ would be regular, contradiction).
- *Completed trace ($\equiv_{\mathrm{ct}}$):* If $\mathrm{Traces}(q_A) \neq \mathrm{Traces}(q_B)$, apply the trace argument (since $\equiv_{\mathrm{ct}}$ requires equal trace sets as well). Otherwise pick $w \in \mathrm{CompletedTraces}(q_A) \triangle \mathrm{CompletedTraces}(q_B)$; then $\mathrm{CompletedTraces}(p_0 Z) \cap c^+ r^+ a_0 w$ is either $\{c^d r^j a_0 w : 1 \le j < d\}$ or $\{c^d r^j a_0 w : j \ge d \ge 1\}$, whereas for any finite-state LTS $F$, $\mathrm{CompletedTraces}(F, f_0)$ is regular (accept at states with $I(f) = \emptyset$), contradiction.
- *Failures ($\equiv_{\mathrm{f}}$):* Pick $(w, X) \in \mathrm{Failures}(q_A) \triangle \mathrm{Failures}(q_B)$. If $p_0 Z \equiv_{\mathrm{f}} f_0$ for a finite-state LTS $F$, then $L_X := \{u \in \mathit{Act}^* : (u, X) \in \mathrm{Failures}(F, f_0)\}$ is regular (accept at states with $I(f) \cap X = \emptyset$), yet $L_X \cap c^+ r^+ a_0 w$ is either $\{c^d r^j a_0 w : 1 \le j < d\}$ or $\{c^d r^j a_0 w : j \ge d \ge 1\}$, contradiction.
- *Readiness ($\equiv_{\mathrm{r}}$):* Pick $(w, Y) \in \mathrm{Ready}(q_A) \triangle \mathrm{Ready}(q_B)$. If $p_0 Z \equiv_{\mathrm{r}} f_0$ for a finite-state LTS $F$, then $L_Y := \{u \in \mathit{Act}^* : (u, Y) \in \mathrm{Ready}(F, f_0)\}$ is regular (accept at states with $I(f) = Y$), yet $L_Y \cap c^+ r^+ a_0 w$ is either $\{c^d r^j a_0 w : 1 \le j < d\}$ or $\{c^d r^j a_0 w : j \ge d \ge 1\}$, contradiction.

### Instantiating $\mathsf{PSPACE}$-Hardness

1. **Trace and completed-trace equivalence (self-contained from NFA universality):** Given an NFA $A = (Q_0, \{a, b\}, \delta_A, q_0, F_A)$, complete it by adding a sink state $q_{\mathrm{sink}}$ with self-loops on $a, b$ (routing every missing $(q, \sigma)$ transition to $q_{\mathrm{sink}}$), add a fresh action $\$$, add $q \xrightarrow{\$} q_{\mathrm{dead}}$ for every $q \in F_A$ (where $q_{\mathrm{dead}}$ has no outgoing edges), and let $F_B$ be the 2-state LTS $q_B \xrightarrow{a, b} q_B$, $q_B \xrightarrow{\$} q_{\mathrm{dead}}'$. Then:
   - $\mathrm{Traces}(q_0) = \{a, b\}^* \cup L(A)\$$ and $\mathrm{Traces}(q_B) = \{a, b\}^* \cup \{a, b\}^*\$$;
   - $\mathrm{CompletedTraces}(q_0) = L(A)\$$ and $\mathrm{CompletedTraces}(q_B) = \{a, b\}^*\$$.
   Hence $L(A) = \{a, b\}^* \iff q_0 \equiv_{\mathrm{tr}} q_B \iff q_0 \equiv_{\mathrm{ct}} q_B$. Since NFA universality is $\mathsf{PSPACE}$-complete (Meyer–Stockmeyer 1973), both trace-regularity and completed-trace-regularity of $\mathrm{v1CA}_\bot$ (hence $\mathrm{vPDA}_\bot$) are $\mathsf{PSPACE}$-hard.
2. **Failures and readiness equivalence:** Finite-LTS failures equivalence and readiness equivalence are $\mathsf{PSPACE}$-complete (Kanellakis–Smolka 1990). By the generic log-space reduction $\Delta(F_A, F_B)$ above, both failures-regularity and readiness-regularity of $\mathrm{v1CA}_\bot$ (hence $\mathrm{vPDA}_\bot$) are $\mathsf{PSPACE}$-hard.

*(Remark on simulation/bisimilarity in $\Delta(F_A, F_B)$: For bisimilarity $\sim$, the exact same proof gives $p_0 Z$ is $\sim$-regular $\iff q_A \sim q_B$ via the pigeonhole argument of Theorem 1(b), though finite-LTS bisimilarity is in $\mathsf{P}$.)* $\square$
