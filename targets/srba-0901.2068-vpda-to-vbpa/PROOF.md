# Proof: Deciding Bisimilarity of Visibly Pushdown Automata to Visibly BPA

## 1. Problem Statement and Definitions

In *Beyond Language Equivalence on Visibly Pushdown Automata* (*LMCS* **5(1:2)**:1–22, 2009, `doi:10.2168/LMCS-5(1:2)2009`), Section 5 (p. 20), Jiří Srba writes:

> "A rather interesting observation is that preorder/equivalence checking on vBPA for preorders/equivalences between simulation and bisimilarity can be polynomially translated to verification problems on finite state systems. On the other hand, the class of vBPA processes strictly contains all finite state processes, hence the question whether for a given vPDA (or v1CA) process there is some equivalent vBPA process is of a particular interest."

We follow Srba's exact definitions (§2, pp. 3–6):
- A partitioned finite action alphabet $\mathit{Act} = \mathit{Act}_c \uplus \mathit{Act}_r \uplus \mathit{Act}_i$ assigns height change $h(a) = +1$ for $a \in \mathit{Act}_c$ (call), $h(a) = -1$ for $a \in \mathit{Act}_r$ (return), and $h(a) = 0$ for $a \in \mathit{Act}_i$ (internal), extended additively to words $w \in \mathit{Act}^*$.
- A **vPDA** is $\Delta = (Q, \mathit{Act}, \Gamma, \delta)$ with finite control states $Q$, finite stack alphabet $\Gamma$, and finite rule set $\delta$ of rules $p X \xrightarrow{a} q \gamma$ where $|\gamma| = 2$ if $a \in \mathit{Act}_c$, $|\gamma| = 0$ if $a \in \mathit{Act}_r$, and $|\gamma| = 1$ if $a \in \mathit{Act}_i$. Semantics: $p X \beta \xrightarrow{a} q \gamma \beta$ for all $\beta \in \Gamma^*$. No rule applies to the empty stack $q \varepsilon$ (no empty-stack returns, Remark 2.2, p. 6).
- A **vBPA** is a single-state vPDA ($|Q| = 1$); we omit its unique control state and write rules $X \xrightarrow{a} \gamma$ and configurations $\beta \in \Gamma_B^*$.
- A **v1CA** is a vPDA with stack alphabet $\Gamma = \{I, Z\}$ whose rules have the form $p I \xrightarrow{a} q \alpha$ or $p Z \xrightarrow{a} q \alpha Z$ with $\alpha \in \{I\}^*$ (Srba §2, p. 5; since $|\alpha Z| \ge 1$, this forbids return rules on the bottom symbol $Z$, so reachable configurations from $p Z$ have the form $p I^n Z$ with $n \ge 0$). If return rules $p Z \xrightarrow{a} q \varepsilon$ (leading to deadlocked $q \varepsilon$) are additionally permitted, Corollary 3 still holds via the reduction noted in its proof.
- Equivalence is taken over the **same action partition** $(\mathit{Act}_c, \mathit{Act}_r, \mathit{Act}_i)$ (cf. Remark 2.4, p. 6). We write $\sim$ for strong bisimilarity.

**Summary of results.**
1. **Theorem 1 (Characterization):** A vPDA process $p_0 Z_0$ is bisimilar to some vBPA process $X_0$ (in fact, to any vBPA configuration $\beta_0 \in \Gamma_B^*$) if and only if the structural condition $(\star)$ below holds. Moreover, when $(\star)$ holds, a witnessing vBPA with stack alphabet $Q \times \Gamma$ and at most $|\delta|$ rules ($|\delta_B| \le |\delta|$; return rules sharing $(p, X, a)$ merge into a single rule $(p, X) \xrightarrow{a} \varepsilon$) is constructible directly.
2. **Theorem 2 ($\mathsf{EXPTIME}$ decidability for vPDA):** Given a vPDA $\Delta$ and initial process $p_0 Z_0$, condition $(\star)$ is decidable in $\mathsf{EXPTIME}$ (time $\mathrm{poly}(|\Gamma|, |\delta|) \cdot 2^{O(|Q|^2)}$), via a completely self-contained saturation + monotone greatest-fixpoint algorithm.
3. **Corollary 3 ($\mathsf{PSPACE}$ decidability for v1CA):** Restricted to v1CA, condition $(\star)$ is decidable in $\mathsf{PSPACE}$ (combining Theorem 1 with Srba 2009 Theorem 3.9).
4. **Proposition 4 (Trace equivalence is universal):** Every vPDA process $p_0 Z_0$ is trace-equivalent to a vBPA process (of stack alphabet size $O(|Q|^2 |\Gamma|)$).

**Explicit non-claims.** We do not resolve decidability of `vBPA`-equivalence for intermediate relations between trace equivalence and bisimilarity (completed trace, failures/readiness, simulation, completed simulation, ready simulation, 2-nested simulation), nor matching $\mathsf{EXPTIME}$-/$\mathsf{PSPACE}$-hardness lower bounds, nor vPDA with empty-stack returns.

---

## 2. Theorem 1: Exact Characterization of vBPA-Bisimilarity

For a vPDA $\Delta = (Q, \mathit{Act}, \Gamma, \delta)$, define for every $(q, X) \in Q \times \Gamma$ the set of **return states**
$$R(q, X) := \{\, r \in Q : \exists w \in \mathit{Act}^*,\; q X \xrightarrow{w} r \varepsilon \,\}.$$
Note that any word $w \in \mathit{Act}^*$ witnessing $q X \xrightarrow{w} r \varepsilon$ satisfies $|w| \ge 1$, $h(w) = -1$, and $h(v) \ge 0$ for every proper prefix $v$ of $w$, because no rule applies to the empty stack $\varepsilon$ and thus the stack stays nonempty until the very last transition of $w$.

Fix an initial process $p_0 Z_0$ of $\Delta$. Define property $(\star)$ as:
> $(\star)$ For every $q \in Q$, $Y \in \Gamma$, and $\alpha \in \Gamma^*$ such that $q Y \alpha$ is reachable from $p_0 Z_0$, and for every pair $r_1, r_2 \in R(q, Y)$, we have $r_1 \alpha \sim r_2 \alpha$.

**Theorem 1.** *The following are equivalent:*
1. *There exists a vBPA $\Delta_B$ over $(\mathit{Act}_c, \mathit{Act}_r, \mathit{Act}_i)$ and a configuration $\beta_0 \in \Gamma_B^*$ such that $p_0 Z_0 \sim \beta_0$.*
2. *There exists a vBPA $\Delta_B$ over $(\mathit{Act}_c, \mathit{Act}_r, \mathit{Act}_i)$ with stack alphabet $\Gamma_B = Q \times \Gamma$ and initial symbol $X_0 = (p_0, Z_0)$ such that $p_0 Z_0 \sim X_0$.*
3. *Condition $(\star)$ holds for $p_0 Z_0$.*

*Proof.* $(2) \Rightarrow (1)$ is immediate.

**$(1) \Rightarrow (3)$ (Necessity).** Assume $p_0 Z_0 \sim \beta_0$ for some vBPA $\Delta_B$ with configuration $\beta_0 \in \Gamma_B^*$. Let $q Y \alpha$ be reachable from $p_0 Z_0$ via some word $u \in \mathit{Act}^*$, and let $r_1, r_2 \in R(q, Y)$ be witnessed by $w_1, w_2 \in \mathit{Act}^*$ with $q Y \xrightarrow{w_1} r_1 \varepsilon$ and $q Y \xrightarrow{w_2} r_2 \varepsilon$.

Since $p_0 Z_0 \sim \beta_0$, Defender can match the moves of $u$ step by step from $\beta_0$, reaching some configuration $\beta \in \Gamma_B^*$ with $q Y \alpha \sim \beta$. Because every action induces the same stack-height change in $\Delta$ and $\Delta_B$, we have $|\beta| = |\beta_0| + h(u)$ and $1 + |\alpha| = |p_0 Z_0| + h(u) = 1 + h(u)$. Moreover, $|\beta| \ge 1$: if $|\beta| = 0$, then $\beta = \varepsilon$ is deadlocked, so $q Y \alpha$ is deadlocked, contradicting the existence of the nonempty sequence $w_1$ enabled from $q Y \alpha$. Write $\beta = B \gamma$ with $B \in \Gamma_B$ and $\gamma \in \Gamma_B^*$.

Now consider the bisimulation game starting from $(q Y \alpha, B \gamma)$. Attacker plays $w_1$ on $q Y \alpha$ reaching $r_1 \alpha$. Defender must respond with $w_1$ from $B \gamma$ reaching some $\delta_1 \in \Gamma_B^*$ with $r_1 \alpha \sim \delta_1$. Because every proper prefix $v$ of $w_1$ satisfies $h(v) \ge 0$, throughout all proper prefixes of $w_1$ the stack height remains at least $|\gamma| + 1$, so the suffix $\gamma$ is never read or modified; the final action of $w_1$ brings the stack height to $|\gamma|$, leaving $\delta_1 = \gamma$. Hence $r_1 \alpha \sim \gamma$.

By the identical argument using $w_2$ from $(q Y \alpha, B \gamma)$, we obtain $r_2 \alpha \sim \gamma$. By symmetry and transitivity of $\sim$, $r_1 \alpha \sim r_2 \alpha$. Thus $(\star)$ holds.

**$(3) \Rightarrow (2)$ (Sufficiency).** Assume $(\star)$ holds. Fix an arbitrary state $q_{\mathrm{dum}} \in Q$. For each $(q, Y) \in Q \times \Gamma$, choose a single representative $r^*(q, Y) \in R(q, Y)$ if $R(q, Y) \neq \emptyset$, and set $r^*(q, Y) := q_{\mathrm{dum}}$ if $R(q, Y) = \emptyset$.

Construct a vBPA $\Delta_B$ over $(\mathit{Act}_c, \mathit{Act}_r, \mathit{Act}_i)$ with stack alphabet $\Gamma_B := Q \times \Gamma$ and finite rule set $\delta_B$ generated by mapping the rules of $\Delta$ onto $\delta_B$ (injective on internal and call rules, while return rules $p X \xrightarrow{a} q_1 \varepsilon$ and $p X \xrightarrow{a} q_2 \varepsilon$ sharing $(p, X, a)$ merge into the single rule $(p, X) \xrightarrow{a} \varepsilon$, so $|\delta_B| \le |\delta|$):
- for each internal rule $p X \xrightarrow{a} q Y$ in $\Delta$, add $(p, X) \xrightarrow{a} (q, Y)$;
- for each return rule $p X \xrightarrow{a} q \varepsilon$ in $\Delta$, add $(p, X) \xrightarrow{a} \varepsilon$;
- for each call rule $p X \xrightarrow{a} q Y Z$ in $\Delta$, add $(p, X) \xrightarrow{a} (q, Y)\,(r^*(q, Y), Z)$.

Define a relation $\mathcal{S} \subseteq (Q \times \Gamma^*) \times \Gamma_B^*$ by placing:
- $(q \varepsilon, \varepsilon) \in \mathcal{S}$ for all $q \in Q$; and
- for $h \ge 1$, $(p_1 X_1 X_2 \cdots X_h,\; (p_1, X_1)(p_2, X_2)\cdots(p_h, X_h)) \in \mathcal{S}$ whenever:
  - **(C1)** for every $j \in \{1, \dots, h\}$ such that $R(p_i, X_i) \neq \emptyset$ for all $1 \le i < j$, the configuration $p_j X_j \cdots X_h$ is reachable from $p_0 Z_0$ in $\Delta$; and
  - **(C2)** for every $j \in \{1, \dots, h - 1\}$ such that $R(p_i, X_i) \neq \emptyset$ for all $1 \le i \le j$, and every $r \in R(p_j, X_j)$, we have $r X_{j+1} \cdots X_h \sim p_{j+1} X_{j+1} \cdots X_h$.

Let $\mathcal{S}' := \{\, (s, u) \in (Q \times \Gamma^*) \times \Gamma_B^* : \exists t \in Q \times \Gamma^*,\; s \sim t \text{ and } (t, u) \in \mathcal{S} \,\}$.

Notice $(p_0 Z_0, (p_0, Z_0)) \in \mathcal{S} \subseteq \mathcal{S}'$: (C1) holds at $j = 1$ since $p_0 Z_0$ is reachable from itself, and (C2) is vacuous.

We verify that $\mathcal{S}'$ is a bisimulation. Fix $(s, u) \in \mathcal{S}'$, witnessed by $t$ with $s \sim t$ and $(t, u) \in \mathcal{S}$. By definition of $\sim$, any move $s \xrightarrow{a} s'$ is matched by a move $t \xrightarrow{a} t'$ with $s' \sim t'$, and any move $t \xrightarrow{a} t'$ is matched by a move $s \xrightarrow{a} s'$ with $s' \sim t'$. Because $\sim$ is transitive, it suffices to show that:
- for every move $t \xrightarrow{a} t'$ in $\Delta$, there exists $u \xrightarrow{a} u'$ in $\Delta_B$ with $(t', u') \in \mathcal{S}'$; and
- for every move $u \xrightarrow{a} u'$ in $\Delta_B$, there exists $t \xrightarrow{a} t'$ in $\Delta$ with $(t', u') \in \mathcal{S}'$.

If $t = q \varepsilon$ and $u = \varepsilon$, neither configuration has any outgoing transitions. Otherwise $t = p_1 X_1 \cdots X_h$ and $u = (p_1, X_1)\cdots(p_h, X_h)$ with $h \ge 1$. Since the rules of $(p_1, X_1)$ in $\Delta_B$ are generated directly from the rules of $p_1 X_1$ in $\Delta$, every transition $t \xrightarrow{a} t'$ corresponds to a transition $u \xrightarrow{a} u'$ and vice versa, arising from some rule of $p_1 X_1$ in $\Delta$:

- **Internal rule $p_1 X_1 \xrightarrow{a} q Y$ (matched with $(p_1, X_1) \xrightarrow{a} (q, Y)$).**
  Then $t' = q Y X_2 \cdots X_h$ and $u' = (q, Y)(p_2, X_2)\cdots(p_h, X_h)$. Note that $R(q, Y) \subseteq R(p_1, X_1)$ (prepending $a$ to any return word for $q Y$ yields a return word for $p_1 X_1$).
  - (C1) for $j = 1$: $p_1 X_1 \cdots X_h$ is reachable (old (C1) at $j = 1$), so its successor $q Y X_2 \cdots X_h$ is reachable.
  - (C1) for $j \ge 2$: if $R(q, Y) \neq \emptyset$ and $R(p_i, X_i) \neq \emptyset$ for $2 \le i < j$, then $R(p_1, X_1) \neq \emptyset$, so old (C1) at $j$ gives reachability of $p_j X_j \cdots X_h$.
  - (C2) for $j = 1$: if $R(q, Y) \neq \emptyset$ and $r \in R(q, Y)$, then $R(p_1, X_1) \neq \emptyset$ and $r \in R(p_1, X_1)$, so old (C2) at $j = 1$ gives $r X_2 \cdots X_h \sim p_2 X_2 \cdots X_h$.
  - (C2) for $j \ge 2$: follows from $R(q, Y) \neq \emptyset \Rightarrow R(p_1, X_1) \neq \emptyset$ and old (C2) at $j$.
  Hence $(t', u') \in \mathcal{S} \subseteq \mathcal{S}'$.

- **Return rule $p_1 X_1 \xrightarrow{a} q \varepsilon$ (matched with $(p_1, X_1) \xrightarrow{a} \varepsilon$).**
  If $h = 1$, then $t' = q \varepsilon$ and $u' = \varepsilon$, so $(t', u') \in \mathcal{S} \subseteq \mathcal{S}'$.
  If $h \ge 2$, then $t' = q X_2 \cdots X_h$ and $u' = (p_2, X_2)\cdots(p_h, X_h)$. Because $p_1 X_1 \xrightarrow{a} q \varepsilon$, we have $q \in R(p_1, X_1)$, hence $R(p_1, X_1) \neq \emptyset$. Set $t'' := p_2 X_2 \cdots X_h$. By old (C2) at $j = 1$, we have $t' = q X_2 \cdots X_h \sim p_2 X_2 \cdots X_h = t''$. Moreover, $(t'', u') \in \mathcal{S}$: both (C1) and (C2) for $u'$ are inherited directly from old (C1) and (C2) at indices $j + 1 \ge 2$ using $R(p_1, X_1) \neq \emptyset$. Hence $(t', u') \in \mathcal{S}'$ (witnessed by $t''$).

- **Call rule $p_1 X_1 \xrightarrow{a} q Y Z$ (matched with $(p_1, X_1) \xrightarrow{a} (q, Y)(r_0, Z)$, where $r_0 := r^*(q, Y)$).**
  Then $t' = q Y Z X_2 \cdots X_h$ and $u' = (q, Y)(r_0, Z)(p_2, X_2)\cdots(p_h, X_h)$. Observe that if $R(q, Y) \neq \emptyset$ and $R(r_0, Z) \neq \emptyset$, then $r_0 \in R(q, Y)$ and every $r' \in R(r_0, Z)$ lies in $R(p_1, X_1)$ (combining $p_1 X_1 \xrightarrow{a} q Y Z$, a return word $q Y \xrightarrow{w_1} r_0 \varepsilon$, and a return word $r_0 Z \xrightarrow{w_2} r' \varepsilon$); in particular $R(p_1, X_1) \neq \emptyset$.
  - (C1) for $j = 1$: $q Y Z X_2 \cdots X_h$ is reachable in one step from $p_1 X_1 \cdots X_h$.
  - (C1) for $j = 2$: if $R(q, Y) \neq \emptyset$, then $r_0 \in R(q, Y)$, so $r_0 Z X_2 \cdots X_h$ is reachable from $q Y Z X_2 \cdots X_h$, hence from $p_0 Z_0$.
  - (C1) for $j \ge 3$: if $R(q, Y) \neq \emptyset$, $R(r_0, Z) \neq \emptyset$, and $R(p_i, X_i) \neq \emptyset$ for $2 \le i < j - 1$, then $R(p_1, X_1) \neq \emptyset$ by the observation above, so old (C1) at $j - 1$ gives reachability of $p_{j-1} X_{j-1} \cdots X_h$.
  - (C2) for $j = 1$: if $R(q, Y) \neq \emptyset$ and $r \in R(q, Y)$, then $r_0 \in R(q, Y)$ and $q Y Z X_2 \cdots X_h$ is reachable from $p_0 Z_0$, so $(\star)$ gives $r Z X_2 \cdots X_h \sim r_0 Z X_2 \cdots X_h$.
  - (C2) for $j = 2$: if $R(q, Y) \neq \emptyset$, $R(r_0, Z) \neq \emptyset$, and $r' \in R(r_0, Z)$, then $R(p_1, X_1) \neq \emptyset$ and $r' \in R(p_1, X_1)$, so old (C2) at $j = 1$ gives $r' X_2 \cdots X_h \sim p_2 X_2 \cdots X_h$.
  - (C2) for $j \ge 3$: if $R(q, Y) \neq \emptyset$, $R(r_0, Z) \neq \emptyset$, and $R(p_i, X_i) \neq \emptyset$ for $2 \le i \le j - 1$, then $R(p_1, X_1) \neq \emptyset$, so old (C2) at $j - 1$ applies directly.
  Hence $(t', u') \in \mathcal{S} \subseteq \mathcal{S}'$.

Therefore $\mathcal{S}'$ is a bisimulation containing $(p_0 Z_0, (p_0, Z_0))$, proving $p_0 Z_0 \sim (p_0, Z_0)$. $\square$

---

## 3. Theorem 2: Self-Contained $\mathsf{EXPTIME}$ Algorithm for vPDA

**Lemma 2.1 (Bottom-up compositionality and summary fixpoint).**
*For any $\alpha \in \Gamma^*$, let $E(\alpha) := \{\, (r_1, r_2) \in Q^2 : r_1 \alpha \sim r_2 \alpha \,\}$ (an equivalence relation on $Q$). Define the operator $\Phi$ on maps $S : \Gamma \times \Gamma \times 2^{Q \times Q} \to 2^{Q \times Q}$ (which preserves $F$-monotonicity and is monotone on the complete lattice $\mathcal{L}$ of $F$-monotone maps, as defined in the proof) by setting $(p, q) \in \Phi(S)(X, Y, F)$ iff:*
1. *For every $a \in \mathit{Act}_i$: every $p X \xrightarrow{a} p' X'$ has some $q Y \xrightarrow{a} q' Y'$ with $(p', q') \in S(X', Y', F)$, and symmetrically.*
2. *For every $a \in \mathit{Act}_r$: every $p X \xrightarrow{a} p' \varepsilon$ has some $q Y \xrightarrow{a} q' \varepsilon$ with $(p', q') \in F$, and symmetrically.*
3. *For every $a \in \mathit{Act}_c$: every $p X \xrightarrow{a} p' X_1 X_2$ has some $q Y \xrightarrow{a} q' Y_1 Y_2$ with $(p', q') \in S\bigl(X_1, Y_1, S(X_2, Y_2, F)\bigr)$, and symmetrically.*

*Let $S^*$ be the greatest fixpoint of $\Phi$ (computed in time $\mathrm{poly}(|\Gamma|, |\delta|) \cdot 2^{O(|Q|^2)}$ by iterating $\Phi$ from the top map $S_\top(X, Y, F) = Q \times Q$). Then for every $\alpha \in \Gamma^*$ and every $X \in \Gamma$,*
$$E(\varepsilon) = Q \times Q, \qquad E(X \alpha) = S^*(X, X, E(\alpha)).$$

*Proof.* Call a map $S : \Gamma \times \Gamma \times 2^{Q \times Q} \to 2^{Q \times Q}$ **$F$-monotone** if $F_1 \subseteq F_2 \implies S(X, Y, F_1) \subseteq S(X, Y, F_2)$ for all $X, Y \in \Gamma$. The set $\mathcal{L}$ of $F$-monotone maps forms a complete lattice under pointwise inclusion, with top element $S_\top(X, Y, F) = Q \times Q$. Notice that $\Phi$ preserves $F$-monotonicity (if $S \in \mathcal{L}$ and $F_1 \subseteq F_2$, then $S(X_2, Y_2, F_1) \subseteq S(X_2, Y_2, F_2)$ and hence $S(X_1, Y_1, S(X_2, Y_2, F_1)) \subseteq S(X_1, Y_1, S(X_2, Y_2, F_2))$) and is monotone on $\mathcal{L}$ (if $S_1 \le S_2$ in $\mathcal{L}$, then $S_1(X_2, Y_2, F) \subseteq S_2(X_2, Y_2, F)$ implies $S_1(X_1, Y_1, S_1(X_2, Y_2, F)) \subseteq S_2(X_1, Y_1, S_1(X_2, Y_2, F)) \subseteq S_2(X_1, Y_1, S_2(X_2, Y_2, F))$ by $F$-monotonicity of $S_2$). The domain $\Gamma \times \Gamma \times 2^{Q \times Q}$ has size $|\Gamma|^2 2^{|Q|^2}$, and each entry holds at most $|Q|^2$ pairs; hence iterating $\Phi$ from $S_\top \in \mathcal{L}$ reaches the exact greatest fixpoint $S^*$ of $\Phi$ on $\mathcal{L}$ in at most $|\Gamma|^2 |Q|^2 2^{|Q|^2}$ iterations (time $\mathrm{poly}(|\Gamma|, |\delta|) \cdot 2^{O(|Q|^2)}$).

For $\alpha = \varepsilon$, every $q \varepsilon$ is deadlocked, so $E(\varepsilon) = Q \times Q$.

For any $X, Y \in \Gamma$ and $F \subseteq Q \times Q$, let $S_0(X, Y, F)$ be the set of pairs $(p, q) \in Q^2$ such that Defender wins the bisimulation game starting from $(p X, q Y)$ modified to end immediately when the stack height first drops to $0$ (at some pair $(r_1 \varepsilon, r_2 \varepsilon)$), with Defender winning iff $(r_1, r_2) \in F$. (Clearly $S_0 \in \mathcal{L}$ is $F$-monotone because enlarging the exit winning set $F$ preserves every winning Defender strategy.)

- **$S_0 \subseteq \Phi(S_0)$:** If $(p, q) \in S_0(X, Y, F)$ with winning Defender strategy $\sigma$:
  - after any internal move, $\sigma$ responds with an internal move keeping height $1$ and winning with exit set $F$;
  - after any return move, height drops to $0$, so $\sigma$ responds with a return move landing in $F$;
  - after any call move $p X \xrightarrow{a} p' X_1 X_2$, $\sigma$ responds with some $q Y \xrightarrow{a} q' Y_1 Y_2$. While height stays $\ge 2$, $X_2$ and $Y_2$ are untouched; whenever height first returns to $1$ at some $(r_1 X_2, r_2 Y_2)$, the continuation of $\sigma$ must win from $(r_1 X_2, r_2 Y_2)$ with exit set $F$, so $(r_1, r_2) \in S_0(X_2, Y_2, F)$. Hence $\sigma$ restricted to the phase above $(X_2, Y_2)$ witnesses $(p', q') \in S_0(X_1, Y_1, S_0(X_2, Y_2, F))$.
  Thus $S_0$ is a post-fixpoint of $\Phi$, so $S_0 \subseteq S^*$.

- **$S^* \subseteq S_0$:** We give a winning Defender strategy for any $(p, q) \in S^*(X, Y, F)$ with exit set $F$. Maintain throughout the game the invariant that the current pair has equal stack height $h \ge 1$, say $(p_1 X_1 \cdots X_h,\; q_1 Y_1 \cdots Y_h)$, with $F_h := F$, $F_j := S^*(X_{j+1}, Y_{j+1}, F_{j+1})$ for $j = h - 1, \dots, 1$, and $(p_1, q_1) \in S^*(X_1, Y_1, F_1)$. Since $S^* = \Phi(S^*)$:
  - internal moves preserve $h$ and $F_1, \dots, F_h$ and keep $(p_1', q_1') \in S^*(X_1', Y_1', F_1)$;
  - return moves pop to $(p_1', q_1') \in F_1$; if $h = 1$ then $(p_1', q_1') \in F$ (Defender wins), and if $h \ge 2$ then $(p_1', q_1') \in S^*(X_2, Y_2, F_2)$ (invariant restored for height $h - 1$);
  - call moves push $(X', X'')$ and $(Y', Y'')$ with $(p_1', q_1') \in S^*(X', Y', S^*(X'', Y'', F_1))$, setting the new top summary relation to $S^*(X'', Y'', F_1)$ (invariant restored for height $h + 1$).
  If the play is infinite, Defender wins by definition. Hence $S^* \subseteq S_0$.

Therefore $S^* = S_0$. Finally, in the ordinary bisimulation game on $(p X \alpha, q X \alpha)$, the suffix $\alpha$ is untouched until the stack height first drops to $|\alpha|$ at some $(r_1 \alpha, r_2 \alpha)$, from which Defender wins iff $r_1 \alpha \sim r_2 \alpha$, i.e., $(r_1, r_2) \in E(\alpha)$. Thus $p X \alpha \sim q X \alpha \iff (p, q) \in S_0(X, X, E(\alpha)) = S^*(X, X, E(\alpha))$, giving $E(X \alpha) = S^*(X, X, E(\alpha))$. $\square$

**Lemma 2.2 (Saturation automaton for $\mathrm{post}^*(p_0 Z_0)$).**
*Define the finite automaton $\mathcal{A}_{\mathrm{post}}$ over $\Gamma$ with states $S_{\mathcal{A}} := Q \cup \{m_{q, Y} : q \in Q, Y \in \Gamma\} \cup \{\mathrm{acc}\}$ and edges initialized to $\{p_0 \xrightarrow{Z_0} \mathrm{acc}\}$, closed under:*
- *(S1) if $p X \xrightarrow{a} q Y \in \delta$ ($a \in \mathit{Act}_i$) and $p \xrightarrow{X} s$, add $q \xrightarrow{Y} s$;*
- *(S2) if $p X \xrightarrow{a} q \varepsilon \in \delta$ ($a \in \mathit{Act}_r$) and $p \xrightarrow{X} s$, add $q \xrightarrow{\varepsilon} s$;*
- *(S3) if $p X \xrightarrow{a} q Y Z \in \delta$ ($a \in \mathit{Act}_c$) and $p \xrightarrow{X} s$, add $q \xrightarrow{Y} m_{q, Y}$ and $m_{q, Y} \xrightarrow{Z} s$;*
- *(S4) if $q \xrightarrow{\varepsilon} u$ and $u \xrightarrow{Z} s$, add $q \xrightarrow{Z} s$.*

*Then for every $q \in Q$, $Y \in \Gamma$, and $\alpha \in \Gamma^*$, the configuration $q Y \alpha$ is reachable from $p_0 Z_0$ in $\Delta$ if and only if there is a path $q \xrightarrow{Y} s \xrightarrow{\alpha} \mathrm{acc}$ in $\mathcal{A}_{\mathrm{post}}$ using only $\Gamma$-labeled edges.*

*Proof.* Note that every target state $s$ of any edge lies in $\{\mathrm{acc}\} \cup \{m_{q', Y'} : q' \in Q, Y' \in \Gamma\}$. Define $\mathrm{head}(\mathrm{acc}) := p_0 Z_0$ and $\mathrm{head}(m_{q', Y'}) := q' Y'$.

- *Soundness.* By induction on insertion order: every $\Gamma$-edge $p \xrightarrow{X} s$ with $p \in Q$ satisfies $\mathrm{head}(s) \to^* p X$; every $\varepsilon$-edge $q \xrightarrow{\varepsilon} s$ satisfies $\mathrm{head}(s) \to^* q \varepsilon$; and every edge $m_{q, Y} \xrightarrow{Z} s$ satisfies $\mathrm{head}(s) \to^* q Y Z$. (Check: base $p_0 Z_0 \to^* p_0 Z_0$; (S1)–(S3) follow in one rewrite step, with $q Y \to^* q Y$ in 0 steps for $q \xrightarrow{Y} m_{q, Y}$; (S4) has $u = m_{q', Y'}$, so $\mathrm{head}(s) \to^* q' Y' Z \to^* q Z$.) Concatenating along a $\Gamma$-path $q \xrightarrow{Y} s_1 \xrightarrow{Z_1} \cdots \xrightarrow{Z_k} \mathrm{acc}$ yields $p_0 Z_0 \to^* q Y Z_1 \cdots Z_k$.
- *Completeness.* By induction on step count $k$ of $p_0 Z_0 \to^k q \gamma$. For $k = 0$, $p_0 \xrightarrow{Z_0} \mathrm{acc}$. For $p_0 Z_0 \to^k p X \beta \xrightarrow{a} q \gamma' \beta$, by IH there is a $\Gamma$-path $p \xrightarrow{X} s \xrightarrow{\beta} \mathrm{acc}$. Internal steps use (S1) to get $q \xrightarrow{Y} s \xrightarrow{\beta} \mathrm{acc}$; call steps use (S3) to get $q \xrightarrow{Y} m_{q, Y} \xrightarrow{Z} s \xrightarrow{\beta} \mathrm{acc}$; return steps use (S2) to get $q \xrightarrow{\varepsilon} s$, and if $\beta = Z \beta'$ (so $s \xrightarrow{Z} t \xrightarrow{\beta'} \mathrm{acc}$) then (S4) gives $q \xrightarrow{Z} t \xrightarrow{\beta'} \mathrm{acc}$. (If $\beta = \varepsilon$, then $q \gamma = q \varepsilon$ has empty stack, so the statement holds vacuously.)

The automaton has $|S_{\mathcal{A}}| = O(|Q||\Gamma|)$ states and is constructed in polynomial time. $\square$

**Theorem 2.** *Given a vPDA $\Delta = (Q, \mathit{Act}, \Gamma, \delta)$ and initial process $p_0 Z_0$, deciding whether $p_0 Z_0$ is bisimilar to some vBPA over the same action partition is in $\mathsf{EXPTIME}$.*

*Proof.* By Theorem 1, it suffices to decide $(\star)$:
1. Compute $R(q, X)$ for all $(q, X) \in Q \times \Gamma$ via least fixpoint in polynomial time: $r \in R(q, X)$ if $q X \xrightarrow{a} r \varepsilon$ ($a \in \mathit{Act}_r$), or $q X \xrightarrow{a} q' Y$ ($a \in \mathit{Act}_i$) with $r \in R(q', Y)$, or $q X \xrightarrow{a} q' Y Z$ ($a \in \mathit{Act}_c$) with some $r' \in R(q', Y)$ such that $r \in R(r', Z)$.
2. Build $\mathcal{A}_{\mathrm{post}}$ in polynomial time (Lemma 2.2) and compute $S^*$ in time $\mathrm{poly}(|\Gamma|, |\delta|) \cdot 2^{O(|Q|^2)}$ (Lemma 2.1).
3. Perform a BFS over pairs $(s, E) \in S_{\mathcal{A}} \times 2^{Q \times Q}$ starting from $(\mathrm{acc}, Q \times Q)$ along reversed $\Gamma$-edges of $\mathcal{A}_{\mathrm{post}}$: from $(s, E)$, for every $\Gamma$-edge $s' \xrightarrow{X} s$ in $\mathcal{A}_{\mathrm{post}}$:
   - if $s' = q \in Q$, check whether $R(q, X) \times R(q, X) \subseteq E$; if not, reject (**NO**);
   - enqueue $(s', S^*(X, X, E))$ if not yet visited.
4. If the BFS completes without rejecting, accept (**YES**).

By Lemmas 2.1 and 2.2, a pair $(s, E)$ is visited by the BFS iff there exists $\alpha \in \Gamma^*$ with a $\Gamma$-path $s \xrightarrow{\alpha} \mathrm{acc}$ in $\mathcal{A}_{\mathrm{post}}$ and $E = E(\alpha)$. Thus step 3 rejects iff there exist $q \in Q$, $X \in \Gamma$, $\alpha \in \Gamma^*$ with $q X \alpha \in \mathrm{post}^*(p_0 Z_0)$, and $r_1, r_2 \in R(q, X)$ with $(r_1, r_2) \notin E(\alpha)$, i.e., iff $(\star)$ fails. The BFS visits at most $|S_{\mathcal{A}}| \cdot 2^{|Q|^2}$ pairs (in fact $|S_{\mathcal{A}}| \cdot B_{|Q|}$, where $B_{|Q|}$ is the $|Q|$-th Bell number, since $E(\alpha)$ is always an equivalence relation), so total time is $\mathrm{poly}(|\Gamma|, |\delta|) \cdot 2^{O(|Q|^2)}$, i.e., $\mathsf{EXPTIME}$. $\square$

---

## 4. Corollary 3: $\mathsf{PSPACE}$ Algorithm for v1CA

**Corollary 3.** *Given a v1CA $\Delta$ over $\Gamma = \{I, Z\}$ and initial process $p_0(0) = p_0 Z$, deciding whether $p_0(0)$ is bisimilar to some vBPA over the same action partition is in $\mathsf{PSPACE}$.*

*Proof.* In a strict v1CA (Srba §2, p. 5), every configuration reachable from $p_0 Z$ has the form $p I^n Z$ ($n \ge 0$); if return rules $p Z \xrightarrow{a} q \varepsilon$ are additionally permitted, $p \varepsilon$ may also be reached (deadlocked), and for $n = 0$ popping $Z$ leaves $\alpha = \varepsilon$, where $r_1 \varepsilon \sim r_2 \varepsilon$ always holds. Thus in both variants, $(\star)$ reduces to checking that for every $k \ge 0$, every $p \in Q$ with $p I^{k+1} Z \in \mathrm{post}^*(p_0 Z)$, and every $r_1, r_2 \in R(p, I)$, we have $(r_1, r_2) \in E(I^k Z)$.

Write $m := |Q|$. Let $\mathcal{A}_{\mathrm{post}}$ be the saturation automaton of Lemma 2.2 ($|S_{\mathcal{A}}| = O(m)$ states). Maintain in polynomial space:
- the current subset $U_k \subseteq S_{\mathcal{A}}$ of states that can reach $\mathrm{acc}$ by a $\Gamma$-path labeled $I^k Z$ (initialized at $U_0 := \{s \in S_{\mathcal{A}} : s \xrightarrow{Z} \mathrm{acc}\}$, updated by $U_{k+1} := \{s' \in S_{\mathcal{A}} : \exists s \in U_k,\; s' \xrightarrow{I} s\}$);
- the current equivalence relation $E_k := E(I^k Z) \subseteq Q \times Q$ ($m^2$ bits):
  - **Base case $E_0 = \{(r_1, r_2) : r_1 Z \sim r_2 Z\}$:** For a strict v1CA, this is directly a height-$1$ v1CA bisimilarity query. If return rules $p Z \xrightarrow{a} q \varepsilon$ are also permitted, form a strict v1CA by adding a fresh deadlocked state $q_{\mathrm{dead}}$ and one fresh internal action $\hat{a} \in \mathit{Act}_i$ per $a \in \mathit{Act}_r$, and replacing each $p Z \xrightarrow{a} q \varepsilon$ with $p Z \xrightarrow{\hat{a}} q_{\mathrm{dead}} Z$. Since stack heights remain synchronized, $\hat{a}$ can fire only at height $1$ on $Z$, and both $q \varepsilon$ and $q_{\mathrm{dead}} Z$ are deadlocked, this preserves $r_1 Z \sim r_2 Z$ for all $r_1, r_2 \in Q$.
  - **Inductive update $E_{k+1} = \{(r_1, r_2) : r_1 I \perp_{E_k} \sim r_2 I \perp_{E_k}\}$:** Form the strict auxiliary v1CA $\Delta_{E_k}$ over stack alphabet $\{I, \perp_{E_k}\}$ by keeping all $I$-rules of $\Delta$ (with $p I \xrightarrow{a} q \varepsilon$ returning to height $1$ on $\perp_{E_k}$) and adding internal self-loops $r \perp_{E_k} \xrightarrow{a_{[r]_{E_k}}} r \perp_{E_k}$ where the internal actions $a_{[r]_{E_k}} \in \mathit{Act}_i$ are **distinct per equivalence class** $[r]_{E_k} \in Q / E_k$ (at most $m$ fresh internal actions). By the exact same height-$0$ exit equivalence as in Lemma 2.1, $E(I^{k+1} Z) = E(I \cdot I^k Z) = \{(r_1, r_2) : r_1 I \perp_{E_k} \sim r_2 I \perp_{E_k}\}$. To reduce each height-$2$ query $r_1 I \perp_{E_k} \sim r_2 I \perp_{E_k}$ to a height-$1$ v1CA process bisimilarity query, add two fresh initial states $r_1^{\mathrm{init}}, r_2^{\mathrm{init}}$ and a fresh call action $c_0 \in \mathit{Act}_c$ with rules $r_j^{\mathrm{init}} \perp_{E_k} \xrightarrow{c_0} r_j I \perp_{E_k}$ ($j = 1, 2$); then $r_1^{\mathrm{init}} \perp_{E_k} \sim r_2^{\mathrm{init}} \perp_{E_k} \iff r_1 I \perp_{E_k} \sim r_2 I \perp_{E_k}$. This yields a strict v1CA of size $O(m + |\delta|)$.

Each base check and update of $E_k$ invokes at most $m^2$ instances of strict height-$1$ v1CA process bisimilarity, each decidable in $\mathsf{PSPACE}$ by Srba 2009, Theorem 3.9 (p. 15). Because $(U_k, E_k)$ takes at most $2^{|S_{\mathcal{A}}| + m^2}$ distinct values, looping for $k = 0, 1, \dots, 2^{|S_{\mathcal{A}}| + m^2} - 1$ (a counter of $|S_{\mathcal{A}}| + m^2$ bits) checks every reachable $(U_k, E_k)$: at step $k$, reject iff there is a $\Gamma$-edge $p \xrightarrow{I} s$ with $p \in Q$, $s \in U_k$, and $R(p, I) \times R(p, I) \not\subseteq E_k$. Since $\mathsf{PSPACE}^{\mathsf{PSPACE}} = \mathsf{PSPACE}$, the procedure runs in $\mathsf{PSPACE}$. $\square$

---

## 5. Proposition 4: Trace Equivalence Is Universal

**Proposition 4.** *For every vPDA $\Delta = (Q, \mathit{Act}, \Gamma, \delta)$ and every initial process $p_0 Z_0$, there exists a vBPA $\Delta_B$ over the same action partition with stack alphabet $\Gamma_B = (Q \times \Gamma \times (Q \cup \{\bot\})) \cup \{X_0\}$ and start symbol $X_0$ such that $p_0 Z_0$ and $X_0$ have the exact same set of finite traces.*

*Proof.* The symbol $\langle p, X, r \rangle$ ($r \in Q$) represents a run from $p X$ that eventually pops $X$ in control state $r$, while $\langle p, X, \bot \rangle$ represents a run from $p X$ that never pops $X$. Fix $q_{\mathrm{dum}} \in Q$. Add rules for all $r \in Q$:
- for $p X \xrightarrow{a} q Y$ ($a \in \mathit{Act}_i$): $\langle p, X, r \rangle \xrightarrow{a} \langle q, Y, r \rangle$ and $\langle p, X, \bot \rangle \xrightarrow{a} \langle q, Y, \bot \rangle$;
- for $p X \xrightarrow{a} q \varepsilon$ ($a \in \mathit{Act}_r$): $\langle p, X, q \rangle \xrightarrow{a} \varepsilon$ (and no rule for $\langle p, X, \bot \rangle$);
- for $p X \xrightarrow{a} q Y Z$ ($a \in \mathit{Act}_c$): for all $s \in Q$, add $\langle p, X, r \rangle \xrightarrow{a} \langle q, Y, s \rangle\langle s, Z, r \rangle$ and $\langle p, X, \bot \rangle \xrightarrow{a} \langle q, Y, s \rangle\langle s, Z, \bot \rangle$; also add $\langle p, X, \bot \rangle \xrightarrow{a} \langle q, Y, \bot \rangle\langle q_{\mathrm{dum}}, Z, \bot \rangle$.

Finally, for every $r \in Q \cup \{\bot\}$ and every rule $\langle p_0, Z_0, r \rangle \xrightarrow{a} \gamma$ added above, add $X_0 \xrightarrow{a} \gamma$.

- *($\mathrm{Tr}(\Delta_B, X_0) \subseteq \mathrm{Tr}(\Delta, p_0 Z_0)$):* Erasing the third component (and mapping $X_0$ to $p_0 Z_0$) projects every transition step of $\Delta_B$ directly to a valid transition step of $\Delta$ with the same action label (indeed, by induction on prefix length, whenever a symbol $\langle q, Y, s \rangle$ is popped to $\varepsilon$ in state $s$, the control state in $\Delta$ matches the first component of the symbol immediately underneath it, because $\langle p, X, r \rangle \xrightarrow{a} \langle q, Y, s \rangle\langle s, Z, r \rangle$ forces equality of the exit state $s$ of $Y$ with the entry state $s$ of $Z$; and $\langle q, Y, \bot \rangle$ can never be popped).
- *($\mathrm{Tr}(\Delta, p_0 Z_0) \subseteq \mathrm{Tr}(\Delta_B, X_0)$):* Given any finite run $\rho$ of $\Delta$ starting at $p_0 Z_0$ labeled $w$, annotate every pushed stack occurrence $(p, X)$ in $\rho$ with the control state $r \in Q$ in which that exact occurrence is popped during $\rho$, or with $\bot$ if it is never popped during $\rho$. Every call, internal, and return step of $\rho$ matches an explicit rule of $\Delta_B$ (and when $p X \xrightarrow{a} q Y Z$ occurs with $X$ annotated $\bot$, either $Y$ is popped in some $s \in Q$ and $Z$ stays $\bot$, or $Y$ is never popped and we use $\langle q, Y, \bot \rangle\langle q_{\mathrm{dum}}, Z, \bot \rangle$). Thus $w \in \mathrm{Tr}(\Delta_B, X_0)$. $\square$
