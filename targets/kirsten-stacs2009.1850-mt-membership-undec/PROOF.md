# Undecidability of Membership in the Stabilization Closure $\langle MT(\mathbb{Z}_\omega, A) \rangle_0^\#$

**Target:** Daniel Kirsten and Sylvain Lombardy, *"Deciding Unambiguity and Sequentiality of Polynomially Ambiguous Min-Plus Automata"*, STACS 2009, *LIPIcs* **3**:589–600 (`doi:10.4230/LIPIcs.STACS.2009.1850`), §3.5 (p. 595):
> *"Is the membership problem of $\langle MT(\mathbb{Z}_\omega, A) \rangle_0^\#$ decidable?"*

## 1. Theorem Statement and Definitions

Recall from Kirsten–Lombardy (2009, §2–§3):
- $\mathbb{Z}_\omega = (\mathbb{Z} \cup \{\omega, \infty\}, \min, +, \infty, 0)$, ordered by $\cdots < -1 < 0 < 1 < \cdots < \omega < \infty$, with $m + n$ ordinary on $\mathbb{Z}$ and $\max(m, n)$ if either operand lies in $\{\omega, \infty\}$.
- $\alpha : \mathbb{Z}_\omega \to \mathbb{B} = \{0, 1\}$ maps $\infty \mapsto 0$ and all other elements to $1$.
- For a trim, polynomially ambiguous min-plus automaton $A = [Q, \mu, \lambda, \varrho]$ over finite alphabet $\Sigma$ with $I = \{q \in Q : \lambda[q] \in \mathbb{Z}\}$ and $F = \{q \in Q : \varrho[q] \in \mathbb{Z}\}$, a $P$-clone is $I \cdot \alpha(\mu(v))$ ($v \in \Sigma^*$), an $R$-clone is $\alpha(\mu(v)) \cdot F$ ($v \in \Sigma^*$), and $MT(\mathbb{Z}_\omega, A)$ consists of all induced metatransitions $\langle P_0, \mu(a), R_1 \rangle = \binom{P_0}{R_0} M \binom{P_1}{R_1}$ with $a \in \Sigma$, $P_0$ a $P$-clone, $R_1$ an $R$-clone, and $P_0 \cdot \mu(a) \cdot R_1 \neq \infty$ (where $P_1 = P_0 \cdot \alpha(\mu(a))$, $R_0 = \alpha(\mu(a)) \cdot R_1$, and $M$ is $\mu(a)$ restricted to $(P_0 \cap R_0) \times (P_1 \cap R_1)$).
- $\langle MT(\mathbb{Z}_\omega, A) \rangle_0^\#$ is the least set containing $MT(\mathbb{Z}_\omega, A) \cup \{0\}$, closed under concatenable metatransition product ($P_1 = P_0'$, $R_1 = R_0'$), and closed under stabilization $e \mapsto e^\sharp$ whenever $e = \binom{P}{R} M \binom{P}{R}$ satisfies $\alpha(e) = \alpha(ee)$ and $\mathrm{mind}(M) = \min_{p \in P \cap R} M[p, p] \in \mathbb{Z}$: setting $m = \mathrm{mind}(M)$ and $\bar{M}[p, q] = M[p, q] - m$ (fixing $\omega, \infty$), $M^\sharp[p, q] = \infty$ if $M[p, q] = \infty$; otherwise $M^\sharp[p, q]$ is the minimum weight of an $(\mathrm{S2})$ sequence $p = u_0, \dots, u_r = q$ in $P \cap R$ ($r \ge 1$) with $\bar{M}[u_0, \dots, u_r] \in \mathbb{Z}$ and $\bar{M}[u_\ell, u_\ell] = 0$ for some $0 \le \ell \le r$ (or $\omega$ if no such sequence exists).

*(Note: in §3.4, Kirsten–Lombardy write $k < |P \cap R|$ for the shortest $(\mathrm{S2})$ sequence realizing $M^\sharp[p, q]$; if $p = q$ and $\bar{M}[p, p] = 0$, the length-1 sequence $(p, p)$ gives weight $0$, and in general any minimal $(\mathrm{S2})$ sequence has length $1 \le r \le |P \cap R|$.)*

> **Theorem 1.** The membership problem for $\langle MT(\mathbb{Z}_\omega, A) \rangle_0^\#$ — given a trim, polynomially ambiguous min-plus automaton $A$ over $\mathbb{Z}$ and a metatransition $t^* \in MT(\mathbb{Z}_\omega, Q)$, decide whether $t^* \in \langle MT(\mathbb{Z}_\omega, A) \rangle_0^\#$ — is **undecidable**. This holds even when $A$ is linearly ambiguous (at most $6|w| + 5$ accepting paths on every word $w \in \Sigma^*$), all transition weights lie in $\{-1, 0, +1\}$, and $t^*$ is a fixed $1 \times 5$ all-zero matrix $\langle I, M_0, F \rangle$.

---

## 2. Reduction from Two-Counter Machines

Let $M$ be a deterministic two-counter (Minsky) machine with finite control state set $Q_M^{\mathrm{orig}}$, initial state $q_0^{\mathrm{orig}}$, halting state $q_{\mathrm{halt}}^{\mathrm{orig}}$ (with no outgoing transitions), and transitions of the form $(q, \mathrm{op}, q')$ with $\mathrm{op} \in \{\mathrm{inc}_1, \mathrm{dec}_1, \mathrm{z}_1, \mathrm{inc}_2, \mathrm{dec}_2, \mathrm{z}_2\}$, where $\mathrm{inc}_i$ sets $c_i := c_i + 1$, $\mathrm{dec}_i$ requires $c_i \ge 1$ and sets $c_i := c_i - 1$, and $\mathrm{z}_i$ requires $c_i = 0$. The halting problem — deciding whether $M$ has a finite run from $(q_0^{\mathrm{orig}}, 0, 0)$ to $(q_{\mathrm{halt}}^{\mathrm{orig}}, c_1, c_2)$ — is undecidable (Minsky 1967).

**Preprocessing.** Add four fresh control states $q_0, q_{\mathrm{clr},1}, q_{\mathrm{clr},2}, q_{\mathrm{fin}}$ and transitions:
- $(q_0, \mathrm{z}_1, q_0^{\mathrm{orig}})$, so $q_0$ has no incoming transitions and $q_0 \neq q_{\mathrm{fin}}$;
- $(q_{\mathrm{halt}}^{\mathrm{orig}}, \mathrm{dec}_1, q_{\mathrm{clr},1})$, $(q_{\mathrm{halt}}^{\mathrm{orig}}, \mathrm{z}_1, q_{\mathrm{clr},1})$, $(q_{\mathrm{clr},1}, \mathrm{dec}_1, q_{\mathrm{clr},1})$, $(q_{\mathrm{clr},1}, \mathrm{z}_1, q_{\mathrm{clr},2})$, $(q_{\mathrm{clr},2}, \mathrm{dec}_2, q_{\mathrm{clr},2})$, $(q_{\mathrm{clr},2}, \mathrm{z}_2, q_{\mathrm{fin}})$, so every halting run reaches $q_{\mathrm{fin}}$ with $c_1 = c_2 = 0$, and $q_{\mathrm{fin}}$ has no outgoing transitions.

(Note: adding two transitions from $q_{\mathrm{halt}}^{\mathrm{orig}}$ makes the machine nondeterministic only at the cleanup phase, which preserves the exact halting equivalence: $M$ halts iff the preprocessed machine has a run from $(q_0, 0, 0)$ to $(q_{\mathrm{fin}}, 0, 0)$.)

Let $Q_M$ be the set of control states both reachable from $q_0$ and co-reachable to $q_{\mathrm{fin}}$ in the underlying directed transition graph (computable in polynomial time). If $q_0 \notin Q_M$ (equivalently $q_{\mathrm{fin}} \notin Q_M$), then $M$ trivially does not halt, and we output a fixed trivial NO-instance (e.g., any 1-state automaton with $0$-weight transitions and target matrix $[1]$). Otherwise let $\Delta$ be the set of transitions with both endpoints in $Q_M$.

**Construction of $A(M)$.** Define the state set
$$Q := \{s, q_{\mathrm{fin}}'\} \sqcup Q_M \sqcup B, \qquad B := \{p_1, n_1, p_2, n_2, b_1, b_2, b_{\mathrm{pos},1}, b_{\mathrm{pos},2}\}.$$
Set $\lambda[s] = 0$ (all other entries $\infty$), so $I = \{s\}$, and $\varrho[x] = 0$ for $x \in F := \{q_{\mathrm{fin}}', b_1, b_2, b_{\mathrm{pos},1}, b_{\mathrm{pos},2}\}$ (all other entries $\infty$). Define the alphabet $\Sigma := \{\tau_{\mathrm{init}}, \tau_{\mathrm{halt}}\} \cup \{\tau_k : \tau_k \in \Delta\}$ with transition matrices (unspecified entries are $\infty$):
- $\mu(\tau_{\mathrm{init}})$: $(s, x) \mapsto 0$ for every $x \in \{q_0\} \cup B$.
- For each $\tau = (q, \mathrm{op}, q') \in \Delta$, $\mu(\tau)$ sets $(q, q') \mapsto 0$, $(x, x) \mapsto 0$ for all $x \in \{b_1, b_2, b_{\mathrm{pos},1}, b_{\mathrm{pos},2}\}$, $(p_j, p_j) \mapsto 0$ and $(n_j, n_j) \mapsto 0$ for $j \in \{1, 2\}$, **except** for the following overrides according to $\mathrm{op}$ ($i \in \{1, 2\}$):
  - $\mathrm{op} = \mathrm{inc}_i$: $(p_i, p_i) \mapsto +1$, $(n_i, n_i) \mapsto -1$;
  - $\mathrm{op} = \mathrm{dec}_i$: $(p_i, p_i) \mapsto -1$, $(n_i, n_i) \mapsto +1$, $(p_i, b_{\mathrm{pos},i}) \mapsto -1$;
  - $\mathrm{op} = \mathrm{z}_i$: $(p_i, b_i) \mapsto 0$, $(n_i, b_i) \mapsto 0$.
- $\mu(\tau_{\mathrm{halt}})$: $(q_{\mathrm{fin}}, q_{\mathrm{fin}}') \mapsto 0$, $(p_i, b_i) \mapsto 0$, $(n_i, b_i) \mapsto 0$ for $i \in \{1, 2\}$, and $(x, x) \mapsto 0$ for all $x \in \{b_1, b_2, b_{\mathrm{pos},1}, b_{\mathrm{pos},2}\}$.

Finally, define the target metatransition $t^* := \langle I, M_0, F \rangle \in MT(\mathbb{Z}_\omega, Q)$, where $M_0[s, f] = 0$ for all $f \in F$ (a $1 \times 5$ all-zero matrix; note $P_0 = R_0 = \{s\}$ and $P_1 = R_1 = F$, satisfying MT1–MT3).

---

## 3. Trimness and Linear Ambiguity

**Lemma 1.** $A(M)$ is trim and polynomially ambiguous (in fact, at most $6|w| + 5$ accepting paths exist for every $w \in \Sigma^*$).

*Proof.* **Trimness:** $s \in I$ is accessible, and reaches $q_{\mathrm{fin}}' \in F$ via $\tau_{\mathrm{init}} u \tau_{\mathrm{halt}}$ for any control path $u$ from $q_0$ to $q_{\mathrm{fin}}$. Every $q \in Q_M$ is accessible from $s$ via $\tau_{\mathrm{init}}$ followed by a control path from $q_0$ to $q$, and co-accessible to $q_{\mathrm{fin}}' \in F$ via a control path from $q$ to $q_{\mathrm{fin}}$ followed by $\tau_{\mathrm{halt}}$. Every $x \in B$ is reached from $s$ by $\tau_{\mathrm{init}}$; states $b_i, b_{\mathrm{pos},i} \in F$ are co-accessible via $\varepsilon$, while $p_i, n_i$ reach $b_i \in F$ via $\tau_{\mathrm{halt}}$. State $q_{\mathrm{fin}}' \in F$ is reached from $q_{\mathrm{fin}}$ via $\tau_{\mathrm{halt}}$.

**Ambiguity:** Every letter $a \in \Sigma$ satisfies: (i) no edge enters $s$ and no edge leaves $q_{\mathrm{fin}}'$; (ii) there are no edges between $Q_M$ and $B$ in either direction; (iii) every state $q \in Q_M$ has at most one outgoing transition into $Q_M$ on letter $a$; (iv) inside $B$, the only edges are self-loops and forward edges from $\{p_i, n_i\}$ to $\{b_i, b_{\mathrm{pos},i}\}$. Consequently, no state $x \in Q$ has two distinct paths from $x$ to $x$ on any word $v \in \Sigma^*$. By Theorem 2.1 of Kirsten–Lombardy (2009), $A(M)$ is polynomially ambiguous. (Directly, on any word $w \in \Sigma^*$ of length $n$, there is at most $1$ accepting path ending in $q_{\mathrm{fin}}'$, at most $2n + 1$ ending in each $b_i$, and at most $n + 1$ ending in each $b_{\mathrm{pos},i}$, for a total of at most $6n + 5$ accepting paths.) $\square$

---

## 4. Word Semantics

**Lemma 2.** For any word $w \in \Sigma^+$, we have $\langle I, \mu(w), F \rangle = t^*$ if and only if $w = \tau_{\mathrm{init}} \tau_{k_1} \cdots \tau_{k_L} \tau_{\mathrm{halt}}$ ($L \ge 1$) where $\tau_{k_1} \cdots \tau_{k_L}$ is a valid halting run of the preprocessed machine from $(q_0, 0, 0)$ to $(q_{\mathrm{fin}}, 0, 0)$.

*Proof.* Since $s$ has outgoing edges only on $\tau_{\mathrm{init}}$ and no incoming edges, and $q_{\mathrm{fin}}'$ has incoming edges only from $q_{\mathrm{fin}}$ on $\tau_{\mathrm{halt}}$ and no outgoing edges, any word $w$ with $\mu(w)[s, q_{\mathrm{fin}}'] \neq \infty$ has the form $w = \tau_{\mathrm{init}} u \tau_{\mathrm{halt}}$ with $u = \tau_{k_1} \cdots \tau_{k_L} \in \Delta^+$ (nonempty because $q_0 \neq q_{\mathrm{fin}}$). Moreover, $I \cdot \alpha(\mu(w)) = F$ and $\alpha(\mu(w)) \cdot F = I$, so $\langle I, \mu(w), F \rangle = t^*$ holds iff $\mu(w)[s, f] = 0$ for all $f \in F$.

Write $\tau_{k_t} = (u_t, \mathrm{op}_t, v_t)$ and let $c_i(t)$ ($0 \le t \le L$, $i \in \{1, 2\}$) be the net sum of $+1$ (for $\mathrm{inc}_i$) and $-1$ (for $\mathrm{dec}_i$) over steps $1, \dots, t$ (with $c_i(0) = 0$). By construction:
- $\mu(w)[s, q_{\mathrm{fin}}'] = 0$ iff $(u_1, \dots, u_L, v_L)$ follows the control transitions of $u$ with $u_1 = q_0$, $v_t = u_{t+1}$, and $v_L = q_{\mathrm{fin}}$ (since each $\tau_k$ has exactly one edge in $Q_M \times Q_M$).
- For each $i \in \{1, 2\}$, the paths in $w$ from $s$ to $b_{\mathrm{pos},i}$ are: (a) $s \to b_{\mathrm{pos},i}$ at $\tau_{\mathrm{init}}$ followed by self-loops (weight $0$); and (b) $s \to p_i$ at $\tau_{\mathrm{init}}$, $p_i$ self-loops for steps $1, \dots, t-1$, edge $p_i \to b_{\mathrm{pos},i}$ at step $t$ with $\mathrm{op}_t = \mathrm{dec}_i$, and $b_{\mathrm{pos},i}$ self-loops thereafter (weight $c_i(t-1) - 1 = c_i(t)$). Thus
  $$\mu(w)[s, b_{\mathrm{pos},i}] = \min\!\big(\{0\} \cup \{c_i(t) : 1 \le t \le L,\ \mathrm{op}_t = \mathrm{dec}_i\}\big),$$
  which equals $0$ iff $c_i(t) \ge 0$ after every decrement, i.e., iff $c_i(t) \ge 0$ for all $0 \le t \le L$.
- For each $i \in \{1, 2\}$, the paths in $w$ from $s$ to $b_i$ are: (a) $s \to b_i$ at $\tau_{\mathrm{init}}$ (weight $0$); (b) via $p_i \to b_i$ at a step $t$ with $\mathrm{op}_t = \mathrm{z}_i$ (weight $c_i(t-1)$) or at $\tau_{\mathrm{halt}}$ (weight $c_i(L)$); and (c) via $n_i \to b_i$ at such a step $t$ (weight $-c_i(t-1)$) or at $\tau_{\mathrm{halt}}$ (weight $-c_i(L)$). Thus
  $$\mu(w)[s, b_i] = \min\!\big(\{0\} \cup \{\pm c_i(t-1) : 1 \le t \le L,\ \mathrm{op}_t = \mathrm{z}_i\} \cup \{\pm c_i(L)\}\big),$$
  which equals $0$ iff $c_i(t-1) = 0$ at every zero-test $\mathrm{z}_i$ and $c_i(L) = 0$.

Combining the three conditions gives $\langle I, \mu(w), F \rangle = t^*$ iff $u$ is a valid run from $(q_0, 0, 0)$ to $(q_{\mathrm{fin}}, 0, 0)$. $\square$

---

## 5. Eliminating Stabilization

Set $Q_M^{\mathrm{ext}} := \{s, q_{\mathrm{fin}}'\} \sqcup Q_M$ and $S_{\mathrm{sink}} := \{b_1, b_2, b_{\mathrm{pos},1}, b_{\mathrm{pos},2}\}$.

**Lemma 3 (Support and Entry Invariant).** Every nonzero $t = \binom{P_0}{R_0} M \binom{P_1}{R_1} \in \langle MT(\mathbb{Z}_\omega, A) \rangle_0^\#$ satisfies:
1. $M[x, y] \in \{0, \omega, \infty\}$ for all $(x, y) \in (Q_M^{\mathrm{ext}} \times Q_M^{\mathrm{ext}}) \cup (S_{\mathrm{sink}} \times S_{\mathrm{sink}})$;
2. $M[x, y] = \infty$ whenever $(x \in Q_M, y \in B)$, $(x \in B, y \in Q_M^{\mathrm{ext}})$, $(y = s)$, $(x = q_{\mathrm{fin}}')$, $(x \in \{p_1, n_1, p_2, n_2\}, y \in \{p_1, n_1, p_2, n_2\}, x \neq y)$, $(x \in S_{\mathrm{sink}}, y \in \{p_1, n_1, p_2, n_2\})$, or $(x, y \in S_{\mathrm{sink}}, x \neq y)$.

*Proof.* By structural induction on the generation of $t$ from $MT(\mathbb{Z}_\omega, A)$ via product and stabilization. Both properties hold directly for every generator $\langle P_0, \mu(a), R_1 \rangle$ and are clearly preserved by min-plus matrix multiplication (property (2) ensures no path in $Q_M^{\mathrm{ext}}$ visits $B$ and no path in $S_{\mathrm{sink}}$ leaves its singleton). For stabilization $t = e^\sharp$ with $m = \mathrm{mind}(e) \in \mathbb{Z}$: property (2) is preserved since $e^\sharp[x, y] = \infty$ whenever $e[x, y] = \infty$. For property (1), take any $x, y \in Q_M^{\mathrm{ext}}$ (resp. $S_{\mathrm{sink}}$) with $e^\sharp[x, y] \in \mathbb{Z}$. Then there is an $(\mathrm{S2})$ sequence $x = u_0, \dots, u_r = y$ in $e$ containing some $u_\ell$ with $e[u_\ell, u_\ell] = m$. By property (2), all $u_0, \dots, u_r$ lie in $Q_M^{\mathrm{ext}}$ (resp. $S_{\mathrm{sink}}$), so by inductive hypothesis (1) every finite entry $e[u_{a-1}, u_a]$ and $e[u_\ell, u_\ell]$ equals $0$. Hence $m = 0$, $\bar{M} = M$, and $e^\sharp[x, y] = \bar{M}[u_0, \dots, u_r] = 0$. Therefore all entries in $Q_M^{\mathrm{ext}} \times Q_M^{\mathrm{ext}}$ and $S_{\mathrm{sink}} \times S_{\mathrm{sink}}$ lie in $\{0, \omega, \infty\}$. $\square$

**Lemma 4 (Stabilization Elimination on Control Paths).** Let $t = \binom{P_0}{R_0} M \binom{P_1}{R_1} \in \langle MT(\mathbb{Z}_\omega, A) \rangle_0^\#$ be nonzero such that $B \subseteq P_0 \cap R_0$, $B \subseteq P_1 \cap R_1$, and $M[x, y] = 0$ for some $x, y \in Q_M$. Then there exists a nonempty word $u \in \Delta^+$ inducing $\widehat{t} = \langle P_0, \mu(u), R_1 \rangle \in \langle MT(\mathbb{Z}_\infty, A) \rangle_0$ such that:
1. $\alpha(\widehat{t}) = \alpha(t)$;
2. for all $x', y' \in Q_M \cap (P_0 \cap R_0) \times (P_1 \cap R_1)$, if $t[x', y'] = 0$ then $\widehat{t}[x', y'] = 0$;
3. for $i \in \{1, 2\}$, $\widehat{t}[p_i, p_i] = t[p_i, p_i] \in \mathbb{Z}$, $\widehat{t}[n_i, n_i] = t[n_i, n_i] \in \mathbb{Z}$, and $t[p_i, p_i] + t[n_i, n_i] = 0$;
4. $\widehat{t}[z, z] = t[z, z] = 0$ for all $z \in S_{\mathrm{sink}}$;
5. $\widehat{t}[p_i, z] = t[p_i, z]$ and $\widehat{t}[n_i, z] = t[n_i, z]$ for all $i \in \{1, 2\}$ and $z \in S_{\mathrm{sink}}$.

*Proof.* By structural induction on the derivation tree of $t$ from $MT(\mathbb{Z}_\omega, A)$ via product and stabilization. Note alongside that every nonzero $g \in \langle MT(\mathbb{Z}_\omega, A) \rangle_0^\#$ having a finite entry in $Q_M \times Q_M$ preserves $B$ in $P$ and $R$ (i.e., $B \subseteq P_0(g)$ implies $B \subseteq P_1(g)$, and $B \subseteq R_1(g)$ implies $B \subseteq R_0(g)$): generators $\tau_{\mathrm{init}}, \tau_{\mathrm{halt}}$ have no finite entries in $Q_M \times Q_M$, every generator in $\Delta$ has self-loops on all of $B$, products compose via Lemma 3(2), and stabilizations preserve $P$ and $R$.

- **Base case ($t = \langle P_0, \mu(a), R_1 \rangle$, $a \in \Sigma$):** Since $t[x, y] = 0$ with $x, y \in Q_M$, we cannot have $a = \tau_{\mathrm{init}}$ or $a = \tau_{\mathrm{halt}}$ (neither has any finite entry in $Q_M \times Q_M$). Thus $a \in \Delta$; set $u := a$ and $\widehat{t} := t$. Conditions (1)–(5) hold immediately by the definition of $\mu(a)$.

- **Product case ($t = t_1 t_2$):** Write $P_{\mathrm{mid}} = P_1(t_1) = P_0(t_2)$ and $R_{\mathrm{mid}} = R_1(t_1) = R_0(t_2)$. Since $t[x, y] = 0$ ($x, y \in Q_M$), Lemma 3(2) yields $z \in Q_M \cap P_{\mathrm{mid}} \cap R_{\mathrm{mid}}$ with $t_1[x, z] \neq \infty$ and $t_2[z, y] \neq \infty$, and by Lemma 3(1) both equal $0$. By the $B$-preservation note above applied to $t_1$ and $t_2$, we obtain $B \subseteq P_{\mathrm{mid}} \cap R_{\mathrm{mid}}$. Applying the inductive hypothesis to $t_1$ and $t_2$ gives $u_1, u_2 \in \Delta^+$, and setting $u := u_1 u_2$ (so $\widehat{t} = \widehat{t}_1 \widehat{t}_2$) preserves (1)–(5) by Lemma 3(2) and min-plus multiplication: e.g., for $i \in \{1, 2\}$ and $z \in S_{\mathrm{sink}}$,
  $$\widehat{t}[p_i, z] = \min(\widehat{t}_1[p_i, p_i] + \widehat{t}_2[p_i, z],\, \widehat{t}_1[p_i, z] + \widehat{t}_2[z, z]) = \min(t_1[p_i, p_i] + t_2[p_i, z],\, t_1[p_i, z] + t_2[z, z]) = t[p_i, z],$$
  and similarly for $n_i$, while (2) follows since $t[x', y'] = 0$ implies some $z' \in Q_M$ has $t_1[x', z'] = t_2[z', y'] = 0$ by Lemma 3(1)–(2).

- **Stabilization case ($t = e^\sharp$):** Here $P_0 = P_1$, $R_0 = R_1$, and $\alpha(ee) = \alpha(e)$, with $m = \mathrm{mind}(e) \in \mathbb{Z}$. Since $e^\sharp[x, y] = 0$ ($x, y \in Q_M$), there is an $(\mathrm{S2})$ sequence $x = w_0, \dots, w_r = y$ in $e$ visiting some $w_\ell$ with $e[w_\ell, w_\ell] = m$. By Lemma 3(2), all $w_a \in Q_M$; by Lemma 3(1), $e[w_\ell, w_\ell] = 0$, so $m = 0$ and $\bar{M} = M$. Apply the inductive hypothesis to $e$ (using $B \subseteq P_0 \cap R_0$ and $e[w_\ell, w_\ell] = 0$ with $w_\ell \in Q_M$), obtaining $u_0 \in \Delta^+$ inducing $\widehat{e} = \langle P_0, \mu(u_0), R_0 \rangle$ satisfying (1)–(5) for $e$.

  Because $m = \mathrm{mind}(e) = 0$, we have $e[p_i, p_i] \ge 0$ and $e[n_i, n_i] \ge 0$. Combined with (3) ($e[p_i, p_i] + e[n_i, n_i] = 0$), this forces
  $$e[p_i, p_i] = e[n_i, n_i] = \widehat{e}[p_i, p_i] = \widehat{e}[n_i, n_i] = 0 \qquad (i = 1, 2).$$
  Together with (4) ($e[z, z] = \widehat{e}[z, z] = 0$ for all $z \in S_{\mathrm{sink}}$) and (5) (which yields $e[p_i, z] = \widehat{e}[p_i, z] \in \mathbb{Z} \cup \{\infty\}$ and $e[n_i, z] = \widehat{e}[n_i, z] \in \mathbb{Z} \cup \{\infty\}$, so $\omega$ cannot occur), every finite entry of $e$ on $B \times B$ already lies on a length-1 $(\mathrm{S2})$ sequence (using a $0$-weight diagonal endpoint), and repeating $e$ cannot decrease any entry in $B \times B$ because all diagonal entries of $B$ are $0$ and Lemma 3(2) prohibits intermediate states outside $\{x, y\}$ for any $(x, y) \in B \times B$. Therefore $e^\sharp$ agrees with $e$ on all of $B \times B$.

  Now set $K := |Q_M| + 1$ and $u := u_0^K \in \Delta^+$. By (1) and $\alpha(ee) = \alpha(e)$, we have $\alpha(\widehat{e}) = \alpha(e)$, so $P_0 \cdot \alpha(\mu(u)) = P_0$, $\alpha(\mu(u)) \cdot R_0 = R_0$, $\widehat{t} := \langle P_0, \mu(u), R_0 \rangle = \widehat{e}^K$, and $\alpha(\widehat{t}) = \alpha(\widehat{e})^K = \alpha(e)^K = \alpha(e) = \alpha(e^\sharp)$ (proving (1)). On $B \times B$, since all diagonal entries of $\widehat{e}$ on $B$ are $0$, we have $\widehat{e}^K[p_i, p_i] = \widehat{e}^K[n_i, n_i] = \widehat{e}^K[z, z] = 0$ and $\widehat{e}^K[p_i, z] = \min_{0 \le a < K}(a \cdot 0 + \widehat{e}[p_i, z] + (K - 1 - a) \cdot 0) = \widehat{e}[p_i, z] = e[p_i, z] = e^\sharp[p_i, z]$ (and symmetrically for $n_i$), proving (3)–(5). Finally, for (2), if $e^\sharp[x', y'] = 0$ ($x', y' \in Q_M$), then by antisymmetry of $\le_e$ (Kirsten–Lombardy 2009, §3.3(ii), p. 593) any shortest $(\mathrm{S2})$ sequence $x' = z_0, \dots, z_r = y'$ in $e$ is either a single self-loop ($r = 1$) or simple ($r \le |Q_M| - 1$), so $1 \le r \le |Q_M| < K$ (all $z_a \in Q_M$ by Lemma 3(2)), containing some $z_\ell$ with $e[z_\ell, z_\ell] = 0$ and every step $e[z_{a-1}, z_a] = 0$ (by Lemma 3(1)). By (2) on $e$, $\widehat{e}[z_{a-1}, z_a] = 0$ for every step and $\widehat{e}[z_\ell, z_\ell] = 0$. Repeating $z_\ell$ an additional $K - r \ge 1$ times yields a length-$K$ path from $x'$ to $y'$ of weight $0$ in $\widehat{e}$, so $\widehat{t}[x', y'] = \widehat{e}^K[x', y'] = 0$. $\square$

---

## 6. Proof of Theorem 1

**($\Rightarrow$)** If $M$ halts, then the preprocessed machine has a valid run $u = \tau_{k_1} \cdots \tau_{k_L} \in \Delta^+$ ($L \ge 1$) from $(q_0, 0, 0)$ to $(q_{\mathrm{fin}}, 0, 0)$. Setting $w := \tau_{\mathrm{init}} u \tau_{\mathrm{halt}} \in \Sigma^+$, Lemma 2 gives $\langle I, \mu(w), F \rangle = t^*$. By Lemma 3.1 of Kirsten–Lombardy (2009), $\langle I, \mu(w), F \rangle$ factors as a product of generators in $MT(\mathbb{Z}_\omega, A)$, so $t^* \in \langle MT(\mathbb{Z}_\omega, A) \rangle_0 \subseteq \langle MT(\mathbb{Z}_\omega, A) \rangle_0^\#$.

**($\Leftarrow$)** Suppose $t^* \in \langle MT(\mathbb{Z}_\omega, A) \rangle_0^\#$. Flatten the outermost products of a derivation tree for $t^*$ into $t^* = t_1 t_2 \cdots t_r$, where each $t_j$ is either a generator in $MT(\mathbb{Z}_\omega, A)$ or a stabilization $e_j^\sharp$.
- Factor $t_1$ cannot be a stabilization $e_1^\sharp$, because $P_0(t_1) = \{s\}$ and $\alpha(e_1 e_1) = \alpha(e_1)$ requires $P_0(e_1) \cdot \alpha(e_1) = P_0(e_1)$, impossible since $s$ has no incoming edges in $A(M)$. Since $s$ has outgoing edges only on $\tau_{\mathrm{init}}$, we must have $t_1 = \langle I, \mu(\tau_{\mathrm{init}}), R_1 \rangle$.
- Factor $t_r$ cannot be a stabilization $e_r^\sharp$: since $t^*[s, q_{\mathrm{fin}}'] = 0$ and $q_{\mathrm{fin}}'$ has incoming edges only from $q_{\mathrm{fin}}$ on $\tau_{\mathrm{halt}}$ and no outgoing edges, $t_r$ has an entry $(q, q_{\mathrm{fin}}')$ with $q \in Q_M^{\mathrm{ext}}$ and $t_r[q, q_{\mathrm{fin}}'] = 0$; yet for any idempotent $e_r$, Lemma 3(2) shows $q_{\mathrm{fin}}'$ has no outgoing edges and $q \neq q_{\mathrm{fin}}'$ (as $q_{\mathrm{fin}}'$ has no self-loop), so $\alpha(e_r e_r)[q, q_{\mathrm{fin}}'] = 0 \neq 1 = \alpha(e_r)[q, q_{\mathrm{fin}}']$, a contradiction. Since $q_{\mathrm{fin}}'$ has incoming edges only on $\tau_{\mathrm{halt}}$, we must have $t_r = \langle P_{r-1}, \mu(\tau_{\mathrm{halt}}), F \rangle$.
- Since $q_0 \neq q_{\mathrm{fin}}$, we must have $r \ge 3$. Put $t_{\mathrm{mid}} := t_2 \cdots t_{r-1} \in \langle MT(\mathbb{Z}_\omega, A) \rangle_0^\#$. From $t^*[s, q_{\mathrm{fin}}'] = 0$, $t_1 = \langle I, \mu(\tau_{\mathrm{init}}), R_1 \rangle$, $t_r = \langle P_{r-1}, \mu(\tau_{\mathrm{halt}}), F \rangle$, and Lemma 3(2) on $t_{\mathrm{mid}}$, we have $P_1 = I \cdot \alpha(\mu(\tau_{\mathrm{init}})) = \{q_0\} \cup B$, $R_{r-1} = \alpha(\mu(\tau_{\mathrm{halt}})) \cdot F = \{q_{\mathrm{fin}}\} \cup B$, $q_0 \in P_1 \cap R_1$, $q_{\mathrm{fin}} \in P_{r-1} \cap R_{r-1}$, and $t_{\mathrm{mid}}[q_0, q_{\mathrm{fin}}] = 0$. Every nonzero element of $\langle MT(\mathbb{Z}_\omega, A) \rangle_0^\#$ has a $P$-clone as its $P$-sets and an $R$-clone as its $R$-sets (immediate on generators, preserved by product, and unchanged by stabilization). Since $q_0 \in R_1 = \alpha(\mu(v)) \cdot F$ for some $v \in \Sigma^*$ and $q_0$ only exits along $\Delta$ within $Q_M$ until $\tau_{\mathrm{halt}}$ moves $q_{\mathrm{fin}} \to q_{\mathrm{fin}}' \in F$ (with $F \cap Q_M = \emptyset$ and no edge leaving $q_{\mathrm{fin}}'$), we must have $v = u_R \tau_{\mathrm{halt}}$ for some $u_R \in \Delta^+$; because $\alpha(\mu(\tau_{\mathrm{halt}})) \cdot F = \{q_{\mathrm{fin}}\} \cup B$ and every state in $B$ self-loops on $\Delta$, it follows that $B \subseteq R_1$, hence $P_1 \cap R_1 = \{q_0\} \cup B$. Symmetrically, $q_{\mathrm{fin}} \in P_{r-1} = I \cdot \alpha(\mu(v'))$ forces $v' = \tau_{\mathrm{init}} u_P$ for some $u_P \in \Delta^+$, giving $B \subseteq P_{r-1}$ and hence $P_{r-1} \cap R_{r-1} = \{q_{\mathrm{fin}}\} \cup B$. (In particular, $B \subseteq P_1 \cap R_1$ and $B \subseteq P_{r-1} \cap R_{r-1}$.)

Applying Lemma 4 to $t_{\mathrm{mid}}$ yields a word $u \in \Delta^+$ inducing $\widehat{t}_{\mathrm{mid}} = \langle P_1, \mu(u), R_{r-1} \rangle$ with $\widehat{t}_{\mathrm{mid}}[q_0, q_{\mathrm{fin}}] = 0$ and matching $t_{\mathrm{mid}}$ on all of $B \times B$. Therefore $w := \tau_{\mathrm{init}} u \tau_{\mathrm{halt}} \in \Sigma^+$ satisfies
$$\langle I, \mu(w), F \rangle = t_1 \widehat{t}_{\mathrm{mid}} t_r = t_1 t_{\mathrm{mid}} t_r = t^*.$$
By Lemma 2, $u$ encodes a valid halting run of the preprocessed machine, so $M$ halts. Since the construction of $(A(M), t^*)$ from $M$ is effective (in fact polynomial time), membership in $\langle MT(\mathbb{Z}_\omega, A) \rangle_0^\#$ is undecidable. $\square$

---

## 7. Computational Sanity Verification

The exact zero-float, zero-division, AST-clean script [verify.py](file:///Users/kolin/Documents/open-math/targets/kirsten-stacs2009.1850-mt-membership-undec/verify.py) implements $MT(\mathbb{Z}_\omega, Q)_0$, $\alpha$, $\mathrm{mind}$, normalization, stabilization $(\cdot)^\sharp$, trimness, and the exact Theorem 2.1 conditions, and verifies:
- $A(M)$ is trim and per-letter deterministic in $Q_M$ (satisfying Theorem 2.1 and the $\le 6|w| + 5$ path bound);
- a halting two-counter machine produces $\langle I, \mu(w), F \rangle = t^*$ identically;
- a bad-zero-test run yields $M[s, b_1] = -1 \neq 0$, and a negative-counter run yields $M[s, b_{\mathrm{pos},1}] = -1 \neq 0$;
- idempotent loops with $\Delta_1 = +1$ and $\Delta_1 = -1$ have $\mathrm{mind} = -1$ and stabilize their $Q_M$ diagonal entry to $\omega$;
- an idempotent loop with $\Delta_1 = \Delta_2 = 0$ has $\mathrm{mind} = 0$, preserves all of $B \times B$ identically under stabilization, and matches $\widehat{e}^K$ ($K = |Q_M| + 1$) on $B \times B$ and $0$-entries of $Q_M \times Q_M$, including when an $\omega$-entry in $Q_M \times Q_M$ becomes $0$ via an $(\mathrm{S2})$ shortcut.
