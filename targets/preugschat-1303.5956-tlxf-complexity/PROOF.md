# Proof: The $\{\mathsf{X}, \mathsf{F}\}$-Fragment of LTL is `PSPACE`-Complete

**Target:** Preugschat & Wilke, *Effective Characterizations of Simple Fragments of Temporal Logic Using Carton–Michel Automata*, *LMCS* **9**(2:08):1–22 (2013), `doi:10.2168/LMCS-9(2:8)2013`, `arXiv:1303.5956v1`, **Open Problem (1)** (Section 10, p. 21).

**Theorem.** *Given a finite alphabet $A$ and an $\mathrm{LTL}$ formula $\phi \in \mathrm{TL}_A$, deciding whether $\phi$ is equivalent to a formula in $\mathrm{TL}_A[\mathsf{X}, \mathsf{F}]$ is $\mathsf{PSPACE}$-complete.*

*(More generally, for a given GCMA $\mathcal{A} = (A, Q, I, \cdot, \mathfrak{F})$ with $m = |\mathfrak{F}|$, deciding whether $L(\mathcal{A})$ is $\mathsf{X}\mathsf{F}$-expressible lies in $\mathsf{NSPACE}(O(\log|Q| + m + \log|A|))$ — using Immerman–Szelepcsényi, $\mathsf{NSPACE}(s) = \mathsf{coNSPACE}(s)$ for $s \ge \log n$, to compute `EQUIV` and complement non-expressibility; setting $\mathcal{A} = \mathcal{A}_\phi$ gives $|Q| = 2^{|\mathrm{sub}(\phi)|}$ and $m \le |\mathrm{sub}(\phi)|$, yielding $\mathsf{PSPACE}$ in $|\phi|$ and $\log|A|$.)*

---

## 1. Lower Bound

By **Proposition 9.2 (pp. 19–20)**, the $\{\mathsf{X}, \mathsf{F}\}$-fragment is $\mathsf{PSPACE}$-hard already over a fixed alphabet $F = A_0 \cup \{c, d, e\}$, via the polynomial-time reduction $\phi \mapsto \alpha_\phi$ from $\mathrm{LTL}$ unsatisfiability over $A_0$ (Sistla–Clarke 1985). Hence the problem is $\mathsf{PSPACE}$-hard whether the alphabet is fixed or part of the input.

---

## 2. Preliminaries: $\mathcal{A}_\phi$, Trimming, and `EQUIV` in `PSPACE`

Convert $\phi$ to negation normal form (NNF) in polynomial time: keeping negated letters $\neg b$ as atomic (matching VoR Section 2.8, clause (ii), p. 7) yields $|\mathrm{sub}(\mathrm{NNF}(\phi))| \le 2|\mathrm{sub}(\phi)|$ (whereas expanding $\neg a \equiv \bigvee_{b \neq a} b$ per Section 2.5, Lemma 2.4, p. 5, increases formula length by at most $|A|$ times the number of negated letters). (If $A = \emptyset$, then $A^\omega = \emptyset$, so $L(\phi) = \emptyset$ is trivially $\mathsf{X}\mathsf{F}$-expressible; assume $A \neq \emptyset$ below.) Let $\mathcal{A}_\phi = (A, Q, I, \cdot, \mathfrak{F})$ be the GCMA constructed in Section 2.8 (pp. 7–8), where:
- $Q = 2^{\mathrm{sub}(\phi)}$, so each state is stored in $|\mathrm{sub}(\phi)|$ bits;
- $I = \{\Phi \subseteq \mathrm{sub}(\phi) : \phi \in \Phi\}$;
- $a \cdot \Phi$ is the least fixpoint of clauses (i)–(ix), computable in polynomial time (hence polynomial space) in $|\mathrm{sub}(\phi)|$ for any $a \in A$ and $\Phi \in Q$;
- $\mathfrak{F}$ has size $m = |\mathfrak{F}| \le |\mathrm{sub}(\phi)|$, so any subset of $\mathfrak{F}$ is stored in $m$ bits, and testing $q \in F$ for $F \in \mathfrak{F}$ takes polynomial time in $|\mathrm{sub}(\phi)|$.

By **Proposition 2.7 (p. 8)**, $\mathcal{A}_\phi$ is a GCMA with $L(\mathcal{A}_\phi) = L(\phi)$.

Let $Q' \subseteq Q$ be the set of **active** states (those occurring in some final run of $\mathcal{A}_\phi$). Observe:
1. $Q'$ is closed under $a \cdot \_$ for all $a \in A$: if $r$ is a final run with $r(0) = q$, then $(a \cdot q) r(0) r(1) \cdots$ is a final run starting at $a \cdot q$.
2. Restricting $\mathcal{A}_\phi$ to $Q'$ produces a **trim** GCMA $\mathcal{A}_\phi'$ with $L(\mathcal{A}_\phi') = L(\mathcal{A}_\phi) = L(\phi)$, the exact same left congruence $\equiv_{\mathcal{A}_\phi}$ on $Q'$ (since $Q'$ is closed under $a \cdot \_$), and the exact same anchors $u^\circlearrowleft$ for all $u \in A^+$ (since any loop $u$ at $q$ yields a periodic final run of $u^\omega$ visiting $q$, so $q \in Q'$ automatically).
3. In the transition graph, a run steps from $q = a \cdot p$ to $p$; denote this forward-in-time edge by $q \xrightarrow{a}_{\mathrm{run}} p$.

**Claim 1 (`ACTIVE` and `EQUIV` in `PSPACE`).**
*Given $p, q \in Q$, deciding $q \in Q'$ and deciding $p \equiv_{\mathcal{A}_\phi} q$ are both in $\mathsf{PSPACE}$ (in fact $\mathsf{NSPACE}(O(|\mathrm{sub}(\phi)| + \log|A|))$ for $q \in Q'$ and $p \not\equiv_{\mathcal{A}_\phi} q$).*

*Proof.*
- **$q \in Q'$:** If $q$ occurs at index $i$ of a final run $r$, then $r[i, *)$ is a final run starting at $q$. Since $Q$ is finite, let $q^* \in Q$ appear infinitely often in $r[i, *)$; taking a finite prefix from $q$ to $q^*$ and a subsequent nonempty return from $q^*$ to $q^*$ that meets every $F \in \mathfrak{F}$ yields words $u \in A^*, v \in A^+$ with $q = u \cdot q^*$, $q^* = v \cdot q^*$, and every $F \in \mathfrak{F}$ visited along $v$ (including $q^*$ itself). Conversely, such $(q^*, u, v)$ defines a periodic final run starting at $q$. Nondeterministically guess $q^* \in Q$, verify a $\xrightarrow{\cdot}_{\mathrm{run}}$-path from $q$ to $q^*$, then verify a nonempty $\xrightarrow{\cdot}_{\mathrm{run}}$-cycle from $q^*$ to $q^*$ while maintaining the bitmask $V \subseteq \mathfrak{F}$ of visited final sets (initialized to $\{F \in \mathfrak{F} : q^* \in F\}$, requiring $V = \mathfrak{F}$ on return). Space: $O(|\mathrm{sub}(\phi)| + \log|A|)$ bits.
- **$p \not\equiv_{\mathcal{A}_\phi} q$:** By definition, $p \not\equiv_{\mathcal{A}_\phi} q$ iff $\exists u \in A^*$ with $(u \cdot p \in I) \neq (u \cdot q \in I)$. Nondeterministically guess $u$ letter by letter from right to left, maintaining $(p_{\mathrm{cur}}, q_{\mathrm{cur}})$ initialized to $(p, q)$ and updating $(p_{\mathrm{cur}}, q_{\mathrm{cur}}) \mapsto (a \cdot p_{\mathrm{cur}}, a \cdot q_{\mathrm{cur}})$, accepting when $[p_{\mathrm{cur}} \in I] \neq [q_{\mathrm{cur}} \in I]$. Space: $O(|\mathrm{sub}(\phi)| + \log|A|)$ bits.

By Savitch's theorem ($\mathsf{NPSPACE} = \mathsf{PSPACE}$) and closure of $\mathsf{PSPACE}$ under complementation ($\mathsf{coPSPACE} = \mathsf{PSPACE}$), both `ACTIVE(q)` and `EQUIV(p, q)` are computable in deterministic $\mathsf{PSPACE}$. $\square$

*(Remark: in Preugschat–Wilke's Theorem 9.1 (p. 19) / Theorem 9.3 (p. 20), the proof notes the same `NL`-in-$|\mathcal{A}_\phi|$ check for `(T4)`.)*

---

## 3. Checking Condition (B)(a): Pattern `(T4)` in `PSPACE`

By **Theorem 7.1 (pp. 15–16)**, $L(\mathcal{A}_\phi')$ is $\mathsf{X}\mathsf{F}$-expressible iff:
- **(B)(a):** $\mathrm{T}(\mathcal{A}_\phi' / {\equiv_{\mathcal{A}_\phi}})$ has no subgraph of type `(T4)`, i.e., there are no $p, q \in Q'$ with $p \not\equiv_{\mathcal{A}_\phi} q$ and words $x, y, z \in A^+$ such that $z \circ \bar{p} = \bar{p}$, $z \circ \bar{q} = \bar{q}$, $x \circ \bar{q} = \bar{p}$, and $y \circ \bar{p} = \bar{q}$.
- **(B)(b):** There exists $k \in \mathbb{N}$ such that for all $u, v \in A^+$ with $u \equiv_{k+1} v$, we have $u^\circlearrowleft \equiv_{\mathcal{A}_\phi} v^\circlearrowleft$.

Since $\equiv_{\mathcal{A}_\phi}$ is a left congruence (**Remark 3.1, p. 8**), $w \circ \bar{r} = \overline{w \cdot r}$ for all $w \in A^+$ and $r \in Q'$. Hence `(T4)` holds iff there exist $p, q \in Q$ such that:
1. `ACTIVE(p)`, `ACTIVE(q)`, and `¬EQUIV(p, q)`;
2. $\exists z \in A^+$ with `EQUIV(z \cdot p, p)` and `EQUIV(z \cdot q, q)`;
3. $\exists x \in A^+$ with `EQUIV(x \cdot q, p)`;
4. $\exists y \in A^+$ with `EQUIV(y \cdot p, q)`.

An $\mathsf{NPSPACE}$ machine guesses $p, q \in Q$, verifies (1), and runs three sequential right-to-left guessing phases (each enforcing length $\ge 1$ and calling the deterministic $\mathsf{PSPACE}$ subroutine `EQUIV` at the end): (2) maintaining $(p_{\mathrm{cur}}, q_{\mathrm{cur}})$ for $z$, (3) maintaining $r_{\mathrm{cur}}$ for $x$, and (4) maintaining $s_{\mathrm{cur}}$ for $y$. Space: polynomial in $|\phi|$ and $\log|A|$.

*(Checking the `NPSPACE` bound for `(T4)` takes only $O(|\mathrm{sub}(\phi)| + \log|A|)$ bits plus the `PSPACE` oracle calls to `ACTIVE`/`EQUIV`, which reuse the same polynomial workspace sequentially.)*

---

## 4. Algebraic Reformulation of Condition (B)(b)

### 4.1. The Transition-and-Visit Monoid $M$

Define the finite monoid
$$M := \bigl\{(\tau, \nu) \in (Q \to Q) \times (Q \to 2^{\mathfrak{F}}) : \forall q \in Q,\; \{F \in \mathfrak{F} : q \in F \lor \tau(q) \in F\} \subseteq \nu(q)\bigr\}$$
with multiplication
$$(\tau_1, \nu_1) \cdot (\tau_2, \nu_2) = \bigl(\tau_1 \circ \tau_2,\; q \mapsto \nu_2(q) \cup \nu_1(\tau_2(q))\bigr)$$
and identity $1_M = (\mathrm{id}_Q,\; q \mapsto \{F \in \mathfrak{F} : q \in F\})$.

Define the monoid homomorphism $\pi : A^* \to M$ on letters $a \in A$ by
$$\pi(a) = \bigl(q \mapsto a \cdot q,\; q \mapsto \{F \in \mathfrak{F} : q \in F \lor a \cdot q \in F\}\bigr),$$
and write $\pi(u) = (\tau_u, \nu_u)$.

**Claim 2 (Exact monoid semantics).**
1. *For all $u \in A^*$ and $q \in Q$, $\tau_u(q) = u \cdot q$ and*
   $$\nu_u(q) = \{F \in \mathfrak{F} : \exists v, w \in A^*,\; u = vw \land w \cdot q \in F\}.$$
2. *$M$ is a monoid with two-sided identity $1_M$, and $\pi : A^* \to M$ is a monoid homomorphism.*
3. *For every $u \in A^+$ and $q \in Q$, $u \in S(q) \iff \tau_u(q) = q \land \nu_u(q) = \mathfrak{F}$. By **Lemma 2.2 (p. 4)** (extended to GCMAs in Section 2.3, p. 4), for every $u \in A^+$ there is a unique $q = u^\circlearrowleft \in Q$ satisfying this condition, and $q \in Q'$.*

*Proof.*
(1) By induction on $|u|$. For $u = \epsilon$, $\tau_\epsilon(q) = q$ and the only suffix is $w = \epsilon$, matching $1_M$. For $u = a u'$, $\tau_{a u'}(q) = a \cdot (u' \cdot q) = (au') \cdot q$. Any suffix $w$ of $a u'$ is either a suffix of $u'$ (captured by $\nu_{u'}(q)$) or equals $a u'$ (giving $a \cdot (u' \cdot q) \in F$, captured by $\nu_a(\tau_{u'}(q))$; note the $q' = u' \cdot q$ term in $\nu_a(u' \cdot q)$ is already in $\nu_{u'}(q)$ via the suffix $w = u'$).
(2) Closure: for $(\tau_1, \nu_1), (\tau_2, \nu_2) \in M$ and $q \in Q$, if $q \in F$ then $F \in \nu_2(q)$, and if $\tau_1(\tau_2(q)) \in F$ then $F \in \nu_1(\tau_2(q))$, so $\{F \in \mathfrak{F} : q \in F \lor (\tau_1 \circ \tau_2)(q) \in F\} \subseteq \nu_2(q) \cup \nu_1(\tau_2(q))$. Associativity: for $(\tau_i, \nu_i) \in M$ ($i = 1, 2, 3$), both $((\tau_1,\nu_1)(\tau_2,\nu_2))(\tau_3,\nu_3)$ and $(\tau_1,\nu_1)((\tau_2,\nu_2)(\tau_3,\nu_3))$ yield $\tau_1 \circ \tau_2 \circ \tau_3$ in the first component and $q \mapsto \nu_3(q) \cup \nu_2(\tau_3(q)) \cup \nu_1(\tau_2(\tau_3(q)))$ in the second. Unit: clearly $1_M \in M$, and for every $(\tau, \nu) \in M$, $1_M \cdot (\tau, \nu) = (\tau, q \mapsto \nu(q) \cup \{F : \tau(q) \in F\}) = (\tau, \nu)$ and $(\tau, \nu) \cdot 1_M = (\tau, q \mapsto \{F : q \in F\} \cup \nu(q)) = (\tau, \nu)$. Finally, $\pi(a) \in M$ directly by definition, so $\pi : A^* \to M$ extends uniquely to a monoid homomorphism with $\pi(\epsilon) = 1_M$.
(3) Immediate from the definition of loop in a GCMA (Section 2.3, p. 4) and Lemma 2.2 (if $\mathfrak{F} = \emptyset$, $\nu_u(q) = \emptyset = \mathfrak{F}$ holds vacuously). $\square$

Set $S := \pi(A^+) \subseteq M$ (a finite subsemigroup of $M$, with $S^1 := \pi(A^*) = S \cup \{1_M\}$).

### 4.2. The Syntactic Semigroup $S_f$ and $\mathbf{LJ}_1$

Let $C = Q' / {\equiv_{\mathcal{A}_\phi}}$ (finite) and define $f : A^+ \to C$ by $f(u) = \overline{u^\circlearrowleft}$.
Let $\sim_f$ be the syntactic congruence of $f$ on $A^+$:
$$u \sim_f v \iff \forall \alpha, \beta \in A^*,\; f(\alpha u \beta) = f(\alpha v \beta).$$
Let $S_f = A^+ / {\sim_f}$ be the syntactic semigroup of $f$, with canonical surjection $\rho : A^+ \to S_f$.

For each $c \in C$, let $L_c = f^{-1}(c) \subseteq A^+$, and let $S(L_c) = A^+ / {\sim_{L_c}}$ be its syntactic semigroup.

**Lemma 1 (Local testability $\iff S_f \in \mathbf{LJ}_1$).**
*Condition (B)(b) holds if and only if $S_f$ belongs to the pseudovariety $\mathbf{LJ}_1$ of finite semigroups whose local subsemigroups $e S_f e$ (for every idempotent $e \in E(S_f)$) are semilattices — equivalently, for all $e \in E(S_f)$ and all $x, y \in S_f$:*
- **$\mathrm{(LI)}$** $\quad e x e = e x e x e$,
- **$\mathrm{(LC)}$** $\quad e x e y e = e y e x e$.

*Proof.*
Recall that $\equiv_{k+1}$ refines $\equiv_{k'+1}$ whenever $k \ge k'$, and $C$ is finite. Hence (B)(b) ($\exists k \forall u, v \in A^+,\; u \equiv_{k+1} v \implies f(u) = f(v)$) holds iff each language $L_c \subseteq A^+$ ($c \in C$) is locally testable (taking $k = \max_{c \in C} k_c$ for the reverse direction).

By the classical theorem of Brzozowski–Simon (1973), McNaughton (1974), and Zalcstein (1972), a regular language $L \subseteq A^+$ is locally testable if and only if its syntactic semigroup $S(L)$ satisfies $\mathrm{(LI)}$ and $\mathrm{(LC)}$ for every idempotent $e \in E(S(L))$ and all $x, y \in S(L)$ (i.e., $e S(L) e$ is idempotent and commutative).

Now observe that for all $u, v \in A^+$,
$$u \sim_f v \iff \forall c \in C,\; \forall \alpha, \beta \in A^*,\; (\alpha u \beta \in L_c \leftrightarrow \alpha v \beta \in L_c) \iff \forall c \in C,\; u \sim_{L_c} v.$$
Hence $S_f$ embeds as a subsemigroup of $\prod_{c \in C} S(L_c)$, and each $S(L_c)$ is a homomorphic image of $S_f$ (via the coordinate projection). Since the universal Horn/pseudoidentity class $\mathbf{LJ}_1$ (equivalently defined by the pseudoidentities $s^\omega x s^\omega = s^\omega x s^\omega x s^\omega$ and $s^\omega x s^\omega y s^\omega = s^\omega y s^\omega x s^\omega$) is closed under finite direct products, subsemigroups, and homomorphic images, we have
$$(\forall c \in C,\; S(L_c) \in \mathbf{LJ}_1) \iff S_f \in \mathbf{LJ}_1.$$
Finally, note that in any finite semigroup $T$, $(e x e)^2 = e x e$ and $(e x e)(e y e) = (e y e)(e x e)$ for all $e \in E(T)$ and $x, y \in T$ says precisely that $e T e$ is a semilattice (taking $x = e$ gives $e \in eTe$). $\square$

### 4.3. Conjugacy Lemma and Lifting to $S$

Since $w^\circlearrowleft$ is uniquely determined by $\pi(w) \in S$ (Claim 2(3)), $\pi(u) = \pi(v)$ implies $\pi(\alpha u \beta) = \pi(\alpha v \beta)$ for all $\alpha, \beta \in A^*$, hence $f(\alpha u \beta) = f(\alpha v \beta)$, i.e., $u \sim_f v$. Thus there is a well-defined surjective semigroup homomorphism $\psi : S \to S_f$ satisfying $\rho = \psi \circ \pi$.

**Lemma 2 (Conjugacy Lemma).**
*For all $\alpha \in A^*$ and $w \in A^+$, $(\alpha w)^\circlearrowleft = \alpha \cdot (w \alpha)^\circlearrowleft$.*

*Proof.*
By induction on $|\alpha|$, it suffices to treat a single letter $a \in A$ and $w \in A^+$. Let $q = (wa)^\circlearrowleft$ and $p = a \cdot q$. Then:
1. $(aw) \cdot p = a \cdot (w \cdot (a \cdot q)) = a \cdot ((wa) \cdot q) = a \cdot q = p$.
2. Let $F \in \mathfrak{F}$. Since $wa \in S(q)$, there exist $w_1, w_2 \in A^*$ with $wa = w_1 w_2$ and $w_2 \cdot q \in F$.
   - If $w_2 = \epsilon$, then $q \in F$. Using the factorization $aw = a \cdot w$, we have $w \cdot p = w \cdot (a \cdot q) = (wa) \cdot q = q \in F$.
   - If $w_2 \neq \epsilon$, since $w_2$ is a nonempty suffix of $wa$, write $w_2 = w_2' a$ with $w_2' \in A^*$. Then $w = w_1 w_2'$, so $w_2'$ is a suffix of $w$ and hence of $aw$ (as $aw = (a w_1) w_2'$), and $w_2' \cdot p = w_2' \cdot (a \cdot q) = w_2 \cdot q \in F$.

Thus $aw \in S(p)$. By uniqueness (Lemma 2.2, p. 4), $(aw)^\circlearrowleft = p = a \cdot (wa)^\circlearrowleft$. $\square$

**Lemma 3 (Lifted failure characterization).**
*Condition (B)(b) fails (i.e., $S_f \notin \mathbf{LJ}_1$) if and only if there exist words $e, x, y \in A^+$ with $\pi(e) \in E(S)$ and a word $z \in A^*$ such that at least one of the following holds:*
- **$(\neg\mathrm{LI})$** $\quad (exez)^\circlearrowleft \not\equiv_{\mathcal{A}_\phi} (exexez)^\circlearrowleft$,
- **$(\neg\mathrm{LC})$** $\quad (exeyez)^\circlearrowleft \not\equiv_{\mathcal{A}_\phi} (eyexez)^\circlearrowleft$.

*Proof.*
$(\Leftarrow)$ If $\pi(e) \in E(S)$, then $\rho(e) = \psi(\pi(e)) \in E(S_f)$. Setting $\alpha = \epsilon$ and $\beta = z$ in the definition of $\sim_f$, $(\neg\mathrm{LI})$ implies $\rho(exe) \neq \rho(exexe)$, and $(\neg\mathrm{LC})$ implies $\rho(exeye) \neq \rho(eyexe)$.

$(\Rightarrow)$ Suppose $S_f \notin \mathbf{LJ}_1$. First suppose $e_f x_f e_f \neq e_f x_f e_f x_f e_f$ for some $e_f \in E(S_f)$ and $x_f \in S_f$. Choose $s, x \in A^+$ with $\rho(s) = e_f$ and $\rho(x) = x_f$. Since $S$ is finite, there exists $k \ge 1$ such that $\pi(s)^k \in E(S)$; put $e = s^k \in A^+$. Then $\pi(e) \in E(S)$ and $\rho(e) = \rho(s)^k = e_f^k = e_f$. Hence $\rho(exe) \neq \rho(exexe)$, i.e., $exe \not\sim_f exexe$. Thus there exist $\alpha, \beta \in A^*$ such that
$$(\alpha e x e \beta)^\circlearrowleft \not\equiv_{\mathcal{A}_\phi} (\alpha e x e x e \beta)^\circlearrowleft.$$
Set $z = \beta \alpha \in A^*$. By Lemma 2, $(\alpha e x e \beta)^\circlearrowleft = \alpha \cdot (e x e z)^\circlearrowleft$ and $(\alpha e x e x e \beta)^\circlearrowleft = \alpha \cdot (e x e x e z)^\circlearrowleft$. Since $\equiv_{\mathcal{A}_\phi}$ is a left congruence (Remark 3.1, p. 8), it follows that $(exez)^\circlearrowleft \not\equiv_{\mathcal{A}_\phi} (exexez)^\circlearrowleft$. The case $e_f x_f e_f y_f e_f \neq e_f y_f e_f x_f e_f$ yields $(\neg\mathrm{LC})$ by the identical argument. $\square$

---

## 5. Eliminating Idempotents: The `w^{2k}` Lift Lemma and `NPSPACE` Algorithm

To check $(\neg\mathrm{LI})$ and $(\neg\mathrm{LC})$ without storing a full transformation $\pi(e) \in M$ (which would require exponential space in $|\phi|$), we eliminate the global idempotency constraint $\pi(e) \in E(S)$.

**Lemma 4 (`w^{2k}` Idempotent-Lift Lemma).**
1. *Let $w \in A^+$. Since $S$ is finite, pick $k \ge 1$ such that $\pi(w)^k \in E(S)$, and put $e = w^{2k} \in A^+$. Then $\pi(e) \in E(S)$, and for every pair of states $u, v \in Q$,*
   $$\bigl(\tau_w(u) = v \land \tau_w(v) = v\bigr) \implies \bigl(\tau_e(u) = v \land \tau_e(v) = v \land \nu_e(u) = \nu_w(u) \cup \nu_w(v)\bigr).$$
2. *Conversely, let $e \in A^+$ satisfy $\pi(e) \in E(S)$. For every $u \in Q$, setting $v = \tau_e(u)$ yields $\tau_e(u) = v$, $\tau_e(v) = v$, and $\nu_e(u) = \nu_e(u) \cup \nu_e(v)$.*

*Proof.*
(1) Clearly $\pi(e)^2 = (\pi(w)^k)^4 = \pi(w)^k = (\pi(w)^k)^2 = \pi(e)$, so $\pi(e) \in E(S)$. If $\tau_w(u) = v$ and $\tau_w(v) = v$, an immediate induction on $j \ge 1$ gives $\tau_{w^j}(u) = v$ and $\tau_{w^j}(v) = v$. For the visit set, induction on $j \ge 2$ gives:
- $j = 2$: $\nu_{w^2}(u) = \nu_w(u) \cup \nu_w(\tau_w(u)) = \nu_w(u) \cup \nu_w(v)$;
- $j \ge 3$: $\nu_{w^j}(u) = \nu_{w^{j-1}}(u) \cup \nu_w(\tau_{w^{j-1}}(u)) = (\nu_w(u) \cup \nu_w(v)) \cup \nu_w(v) = \nu_w(u) \cup \nu_w(v)$.
Since $2k \ge 2$, we obtain $\nu_e(u) = \nu_w(u) \cup \nu_w(v)$.

(2) Since $\pi(e)^2 = \pi(e)$, we have $\tau_e(v) = \tau_e(\tau_e(u)) = \tau_e(u) = v$ and $\nu_e(u) = \nu_{e^2}(u) = \nu_e(u) \cup \nu_e(\tau_e(u)) = \nu_e(u) \cup \nu_e(v)$. $\square$

**Lemma 5 (State-tuple witness characterization of $(\neg\mathrm{LI})$ and $(\neg\mathrm{LC})$).**
1. *$(\neg\mathrm{LI})$ holds if and only if there exist states $q_1, p_1, a_1, b_1, q_2, p_2, a_2, b_2, c_2, d_2 \in Q$, subsets $G_1, G_2, K_1, K_2, M_2, U_1, V_1, \dots, U_5, V_5 \subseteq \mathfrak{F}$, and words $w, x \in A^+$, $z \in A^*$ such that:*
   - $q_1 \not\equiv_{\mathcal{A}_\phi} q_2$;
   - $\tau_z(q_i) = p_i$ and $\nu_z(q_i) = G_i$ for $i = 1, 2$;
   - $\tau_x(a_1) = b_1,\; \tau_x(a_2) = b_2,\; \tau_x(c_2) = d_2$, with $\nu_x(a_1) = K_1,\; \nu_x(a_2) = K_2,\; \nu_x(c_2) = M_2$;
   - writing the 5 pairs $(u_1, v_1) = (p_1, a_1)$, $(u_2, v_2) = (b_1, q_1)$, $(u_3, v_3) = (p_2, a_2)$, $(u_4, v_4) = (b_2, c_2)$, $(u_5, v_5) = (d_2, q_2)$, we have for every $j \in \{1, \dots, 5\}$:
     $$\tau_w(u_j) = v_j, \quad \tau_w(v_j) = v_j, \quad \nu_w(u_j) = U_j, \quad \nu_w(v_j) = V_j;$$
   - $G_1 \cup U_1 \cup V_1 \cup K_1 \cup U_2 \cup V_2 = \mathfrak{F}$ and $G_2 \cup U_3 \cup V_3 \cup K_2 \cup U_4 \cup V_4 \cup M_2 \cup U_5 \cup V_5 = \mathfrak{F}$.

2. *$(\neg\mathrm{LC})$ holds if and only if there exist states $q_1, p_1, a_1, b_1, c_1, d_1, q_2, p_2, a_2, b_2, c_2, d_2 \in Q$, subsets $G_1, G_2, K_1, K_2, M_1, M_2, U_1, V_1, \dots, U_6, V_6 \subseteq \mathfrak{F}$, and words $w, x, y \in A^+$, $z \in A^*$ such that:*
   - $q_1 \not\equiv_{\mathcal{A}_\phi} q_2$;
   - $\tau_z(q_i) = p_i$ and $\nu_z(q_i) = G_i$ for $i = 1, 2$;
   - $\tau_x(c_1) = d_1,\; \tau_x(a_2) = b_2$, with $\nu_x(c_1) = M_1,\; \nu_x(a_2) = K_2$;
   - $\tau_y(a_1) = b_1,\; \tau_y(c_2) = d_2$, with $\nu_y(a_1) = K_1,\; \nu_y(c_2) = M_2$;
   - writing the 6 pairs $(u_1, v_1) = (p_1, a_1)$, $(u_2, v_2) = (b_1, c_1)$, $(u_3, v_3) = (d_1, q_1)$, $(u_4, v_4) = (p_2, a_2)$, $(u_5, v_5) = (b_2, c_2)$, $(u_6, v_6) = (d_2, q_2)$, we have for every $j \in \{1, \dots, 6\}$:
     $$\tau_w(u_j) = v_j, \quad \tau_w(v_j) = v_j, \quad \nu_w(u_j) = U_j, \quad \nu_w(v_j) = V_j;$$
   - $G_1 \cup U_1 \cup V_1 \cup K_1 \cup U_2 \cup V_2 \cup M_1 \cup U_3 \cup V_3 = \mathfrak{F}$ and $G_2 \cup U_4 \cup V_4 \cup K_2 \cup U_5 \cup V_5 \cup M_2 \cup U_6 \cup V_6 = \mathfrak{F}$.

*Proof.*
We prove (1); the proof of (2) is completely analogous.

$(\Rightarrow)$ Given $e, x \in A^+$ with $\pi(e) \in E(S)$ and $z \in A^*$ such that $q_1 := (exez)^\circlearrowleft \not\equiv_{\mathcal{A}_\phi} (exexez)^\circlearrowleft =: q_2$, set $w = e$ and define:
$$p_1 = \tau_z(q_1),\; a_1 = \tau_e(p_1),\; b_1 = \tau_x(a_1),$$
$$p_2 = \tau_z(q_2),\; a_2 = \tau_e(p_2),\; b_2 = \tau_x(a_2),\; c_2 = \tau_e(b_2),\; d_2 = \tau_x(c_2).$$
Because $q_1 = (exez)^\circlearrowleft$ and $q_2 = (exexez)^\circlearrowleft$, we have $\tau_e(b_1) = \tau_{exez}(q_1) = q_1$ and $\tau_e(d_2) = \tau_{exexez}(q_2) = q_2$. By Lemma 4(2), every pair $(u_j, v_j)$ satisfies $\tau_e(u_j) = v_j = \tau_e(v_j)$ and $\nu_e(u_j) = \nu_e(u_j) \cup \nu_e(v_j) = U_j \cup V_j$. By Claim 2(2), the union of the visit sets along $q_1 \xleftarrow{e} b_1 \xleftarrow{x} a_1 \xleftarrow{e} p_1 \xleftarrow{z} q_1$ equals $\nu_{exez}(q_1) = \mathfrak{F}$, and along $q_2 \xleftarrow{e} d_2 \xleftarrow{x} c_2 \xleftarrow{e} b_2 \xleftarrow{x} a_2 \xleftarrow{e} p_2 \xleftarrow{z} q_2$ equals $\nu_{exexez}(q_2) = \mathfrak{F}$.

$(\Leftarrow)$ Given a witness tuple and words $w, x \in A^+$, $z \in A^*$, choose $k \ge 1$ such that $\pi(w)^k \in E(S)$ and let $e = w^{2k} \in A^+$. By Lemma 4(1), $\pi(e) \in E(S)$ and for every $j \in \{1, \dots, 5\}$, $\tau_e(u_j) = v_j$ and $\nu_e(u_j) = U_j \cup V_j$. Tracing the monoid product in Claim 2(2):
- $\tau_{exez}(q_1) = \tau_e(\tau_x(\tau_e(\tau_z(q_1)))) = \tau_e(\tau_x(\tau_e(p_1))) = \tau_e(\tau_x(a_1)) = \tau_e(b_1) = q_1$, and
  $$\nu_{exez}(q_1) = \nu_z(q_1) \cup \nu_e(p_1) \cup \nu_x(a_1) \cup \nu_e(b_1) = G_1 \cup U_1 \cup V_1 \cup K_1 \cup U_2 \cup V_2 = \mathfrak{F}.$$
- $\tau_{exexez}(q_2) = \tau_e(\tau_x(\tau_e(\tau_x(\tau_e(\tau_z(q_2)))))) = q_2$, and
  $$\nu_{exexez}(q_2) = G_2 \cup U_3 \cup V_3 \cup K_2 \cup U_4 \cup V_4 \cup M_2 \cup U_5 \cup V_5 = \mathfrak{F}.$$
Since $exez, exexez \in A^+$ (as $e, x \in A^+$), Claim 2(3) gives $(exez)^\circlearrowleft = q_1$ and $(exexez)^\circlearrowleft = q_2$ (hence both automatically lie in $Q'$). Since $q_1 \not\equiv_{\mathcal{A}_\phi} q_2$, $(\neg\mathrm{LI})$ holds.

For (2), the chains are $q_1 \xleftarrow{e} d_1 \xleftarrow{x} c_1 \xleftarrow{e} b_1 \xleftarrow{y} a_1 \xleftarrow{e} p_1 \xleftarrow{z} q_1$ (representing $exeyez$) and $q_2 \xleftarrow{e} d_2 \xleftarrow{y} c_2 \xleftarrow{e} b_2 \xleftarrow{x} a_2 \xleftarrow{e} p_2 \xleftarrow{z} q_2$ (representing $eyexez$), and the identical argument applies verbatim. $\square$

---

## 6. Putting Everything Together: `PSPACE`-Completeness

An $\mathsf{NPSPACE}$ algorithm decides whether $\phi \notin \mathrm{TL}_A[\mathsf{X}, \mathsf{F}]$ as follows:
1. Convert $\phi$ to NNF in polynomial time.
2. Nondeterministically branch into one of three checks:
   - **`(T4)` check** (Section 3);
   - **`(\neg\mathrm{LI})` check** (Lemma 5(1)): guess the 10 endpoint states in $Q$, check `¬EQUIV(q_1, q_2)` via Claim 1, then run three sequential right-to-left guessing phases for $z \in A^*$ ($\ge 0$ letters, tracking 2 states and 2 visit masks in $2^{\mathfrak{F}}$), $x \in A^+$ ($\ge 1$ letter, tracking 3 states and 3 visit masks), and $w \in A^+$ ($\ge 1$ letter, tracking 10 states and 10 visit masks), keeping each visit mask initialized to $\{F \in \mathfrak{F} : s_0 \in F\}$ and updated by $V \leftarrow V \cup \{F \in \mathfrak{F} : a \cdot s \in F\}$ on each guessed letter $a \in A$, verifying the target states match at the end of each phase, and finally verifying the two union equations equal $\mathfrak{F}$.
   - **`(\neg\mathrm{LC})` check** (Lemma 5(2)): identical, guessing 12 endpoint states, checking `¬EQUIV(q_1, q_2)`, and running four sequential right-to-left phases for $z \in A^*$ (2 states), $x \in A^+$ (2 states), $y \in A^+$ (2 states), and $w \in A^+$ (12 states), checking the target states and two union equations equal $\mathfrak{F}$.

By **Theorem 7.1 (pp. 15–16)**, Lemmas 1, 3, and 5, this $\mathsf{NPSPACE}$ machine accepts iff $\phi$ is not equivalent to any formula in $\mathrm{TL}_A[\mathsf{X}, \mathsf{F}]$. Its working space is $O(|\mathrm{sub}(\phi)| + \log|A|)$ bits for the guessed tuples and visit masks plus polynomial workspace for computing $a \cdot q$ and invoking `ACTIVE`/`EQUIV`. By Savitch's theorem ($\mathsf{NPSPACE} = \mathsf{PSPACE}$) and $\mathsf{coPSPACE} = \mathsf{PSPACE}$, deciding the $\{\mathsf{X}, \mathsf{F}\}$-fragment belongs to $\mathsf{PSPACE}$. Combined with Section 1 (**Proposition 9.2, pp. 19–20**), it is $\mathsf{PSPACE}$-complete. $\blacksquare$

---

## 7. Verification Summary

[verify.py](verify.py) (zero floats, AST-clean, exit 0 under `.venv/bin/python -B -W error -u`) executes the exact construction of $\mathcal{A}_\phi$, active trimming $Q'$, left congruence $\equiv_{\mathcal{A}_\phi}$, `(T4)` detection, full transition-and-visit semigroup $S = \pi(A^+)$, syntactic semigroup $S_f$, and exhaustive tests of:
- Claim 2 (monoid law, unique anchor), Lemma 2 (Conjugacy Lemma), and Lemma 4 ($w^{2k}$ Idempotent-Lift Lemma across all $s \in S$),
- Exact agreement among `(1) S_f ∈ LJ_1`, `(2) lifted E(S)×S×S×S^1`, and `(3) 10-state / 12-state witness conditions (no E(S) restriction)` across 15 $\mathrm{LTL}$ formulas (covering `TL[X,F]`-definable cases, `(T4)`-only, `(T4) + ¬LC` with `LI` holding (`a U b` over `{a,b,c}`), and prefix-independent `T4 = False` cases failing both `LI` and `LC`).
