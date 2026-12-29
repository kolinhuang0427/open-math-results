# Disproof: $(x \triangleleft y \triangleright z) \notin_{\mathrm{wm}} T_C^{1,2}(X)$

**Target:** J. A. Bergstra and A. Ponse, *Proposition Algebra with Projective Limits*, `arXiv:0807.3648v5` [cs.LO] (v1 Jul 2008, v5 Feb 2010), Section 12, p. 30 (also journal version *Proposition Algebra*, ACM Trans. Comput. Logic 12(3), Article 21, May 2011, `doi:10.1145/1929954.1929958`).

**Question (`0807.3648v5`, §12, p. 30):**
> *"We leave it as an open question whether $(x \triangleleft y \triangleright z) \in_{wm} T_C^{1,2}(X)$."*

(Also §12, p. 25 asks whether conditional composition is definable from $\neg$, left-sequential conjunction, and one of $T, F$ modulo weakly memorizing valuation congruence; since $T_{TND}(X) \subseteq_{wm} T_C^{1,2}(X)$, a negative answer to the p. 30 question refutes the p. 25 question as well.)

**Answer:** **No.** For any set of atoms $A$ with $|A| \ge 5$ (in particular, any countably infinite set $A$), there is no term $t \in T_C^{1,2}(X)$ such that $t =_{\mathrm{wm}} x \triangleleft y \triangleright z$. In fact, fixing five distinct atoms $a_0, a_1, b, c_0, c_1 \in A$ and setting
$$P := a_0 \circ \neg a_1, \qquad Q := b, \qquad R := c_0 \circ \neg c_1,$$
there is no term $t \in T_C^{1,2}(\{x, y, z\})$ whose closed substitution instance $t(P, Q, R)$ is weakly memorizing valuation congruent to $P \triangleleft Q \triangleright R$ (or even to any of the four sign variants $\varepsilon_1 P \triangleleft b \triangleright \varepsilon_2 R$ with $\varepsilon_1, \varepsilon_2 \in \{+, -\}$).

---

## 1. Definitions and Notation

We follow `0807.3648v5`, §§3–5, 7, 12 verbatim:

- Let $A$ be a set of atoms with $|A| \ge 5$, and $X$ a countable set of variables.
- $\Sigma_{\mathrm{CP}}(A) = \{T, F, \_\triangleleft\_\triangleright\_\} \cup A$, where $x \triangleleft y \triangleright z$ reads "if $y$ then $x$ else $z$".
  Derived abbreviations (pp. 5–6, 21–22): $\neg x := F \triangleleft x \triangleright T$ and $x \circ y := y \triangleleft x \triangleright y$.
  (Also left-sequential conjunction $x \mathbin{\wedge_\ell} y := y \triangleleft x \triangleright F$ and disjunction $x \mathbin{\vee_\ell} y := T \triangleleft x \triangleright y$.)
- $T_C(X)$ is the set of terms over $X, T, F, \_\triangleleft\_\triangleright\_$; $T_C(A)$ is the set of closed terms over $\Sigma_{\mathrm{CP}}(A)$.
- $T_C^{1,2}(X)$ is the smallest set $V$ of terms such that: (i) $T, F \in V$; (ii) if $x \in X$ and $t \in T_C(\{x\})$ then $t \in V$; (iii) if $x, y \in X$ and $t \in T_C(\{x, y\})$ then $t \in V$; (iv) $V$ is closed under substitution.
- A **basic form** over $A$ is given by $P ::= T \mid F \mid P_1 \triangleleft a \triangleright P_2$ ($a \in A$). Every $P \in T_C(A)$ is $\mathrm{CP}$-provably equal to a basic form $\mathrm{bf}(P)$ (Lemma 3.2 of `0807.3648v5`; uniqueness is Proposition 3.3) computed inductively by:
  $$\mathrm{bf}(T) = T, \quad \mathrm{bf}(F) = F, \quad \mathrm{bf}(a) = T \triangleleft a \triangleright F, \quad \mathrm{bf}(P_1 \triangleleft P_2 \triangleright P_3) = \mathrm{bf}(P_2)[T \mapsto \mathrm{bf}(P_1), F \mapsto \mathrm{bf}(P_3)],$$
  where leaf replacement $[T \mapsto U, F \mapsto V]$ on basic forms is defined by $T[T \mapsto U, F \mapsto V] = U$, $F[T \mapsto U, F \mapsto V] = V$, and $(B_1 \triangleleft a \triangleright B_2)[T \mapsto U, F \mapsto V] = B_1[T \mapsto U, F \mapsto V] \triangleleft a \triangleright B_2[T \mapsto U, F \mapsto V]$.
  We write $\equiv$ for syntactic equality of basic forms, and $\mathrm{root}(B) = a$ when $B = B_1 \triangleleft a \triangleright B_2$.
  Analogously, for variables $v, v_1, v_2$, every term $u \in T_C(\{v\})$ (resp. $f \in T_C(\{v_1, v_2\})$) is $\mathrm{CP}$-provably equal to a basic form over $\{v\}$ (resp. $\{v_1, v_2\}$).
- A **valuation algebra (VA)** over $A$ is a two-sorted algebra over sorts $\mathbb{B} = \{T, F\}$ and $\mathrm{Val}$ with constants $T_{\mathrm{Val}}, F_{\mathrm{Val}}$ and operations $y_a : \mathrm{Val} \to \mathbb{B}$, $\partial_a : \mathrm{Val} \to \mathrm{Val}$ ($a \in A$) satisfying $y_a(T_{\mathrm{Val}}) = T$, $y_a(F_{\mathrm{Val}}) = F$, $\partial_a(T_{\mathrm{Val}}) = T_{\mathrm{Val}}$, $\partial_a(F_{\mathrm{Val}}) = F_{\mathrm{Val}}$.
  Evaluation $P/H$ and generalized derivative $\partial_P(H)$ are defined mutually inductively as in §4 (p. 7):
  $T/H = T$, $F/H = F$, $a/H = y_a(H)$, $(P_1 \triangleleft P_2 \triangleright P_3)/H = P_1/\partial_{P_2}(H)$ if $P_2/H = T$ else $P_3/\partial_{P_2}(H)$; and $\partial_T(H) = \partial_F(H) = H$, $\partial_{P_1 \triangleleft P_2 \triangleright P_3}(H) = \partial_{P_1}(\partial_{P_2}(H))$ if $P_2/H = T$ else $\partial_{P_3}(\partial_{P_2}(H))$.
- The variety $\mathrm{wm}$ of **weakly memorizing valuation algebras** (§5, p. 9) consists of all VAs satisfying, for all $a, b \in A$ and all $x \in \mathrm{Val}$:
  1. $y_a(x) = y_a(\partial_a(x))$ (repetition-proof),
  2. $\partial_a(\partial_a(x)) = \partial_a(x)$ (contractive),
  3. $y_b(\partial_a(x)) = y_a(x) \implies \bigl[\partial_a(\partial_b(\partial_a(x))) = \partial_b(\partial_a(x)) \;\land\; y_a(\partial_b(\partial_a(x))) = y_a(x)\bigr]$.
- Two closed terms $S_1, S_2 \in T_C(A)$ satisfy $S_1 \equiv_{\mathrm{wm}} S_2$ iff $S_1/H = S_2/H$ for all $\mathbb{A} \in \mathrm{wm}$ and $H \in \mathbb{A}$. **Weakly memorizing valuation congruence** $=_{\mathrm{wm}}$ is the largest congruence on $T_C(A)$ contained in $\equiv_{\mathrm{wm}}$ (Definition 5.1, p. 10).
- Two open terms $t_1, t_2 \in T_C(X)$ satisfy $t_1 =_{\mathrm{wm}} t_2$ iff $\sigma(t_1) =_{\mathrm{wm}} \sigma(t_2)$ for every closed substitution $\sigma : X \to T_C(A)$ (note Theorem 7.1 establishes completeness of $\mathrm{CP}_{\mathrm{wm}}$ for closed terms, and by soundness any equational derivation $\mathrm{CP}_{\mathrm{wm}} \vdash t_1 = t_2$ implies $\sigma(t_1) =_{\mathrm{wm}} \sigma(t_2)$ for every closed substitution $\sigma$, since $\mathrm{CP}_{\mathrm{wm}}$ axioms are valid in every $\mathbb{A} \in \mathrm{wm}$).
  We write $t \in_{\mathrm{wm}} T_C^{1,2}(X)$ iff there exists $r \in T_C^{1,2}(X)$ with $r =_{\mathrm{wm}} t$.
  (Notice: interpreting $r =_{\mathrm{wm}} t$ as holding across all $\mathbb{A} \in \mathrm{wm}$ under closed-term substitutions, or as $\mathrm{CP}_{\mathrm{wm}} \vdash r = t$, either implies $\sigma(r) =_{\mathrm{wm}} \sigma(t)$ for every $\sigma : X \to T_C(A)$, so refuting the latter refutes all three interpretations simultaneously.)

---

## 2. Self-Contained Characterization of $=_{\mathrm{wm}}$

We give a completely self-contained state-machine normal form $\mathcal{W}(S, q)$ for $=_{\mathrm{wm}}$ (which matches the `wm`-basic forms of §7, pp. 14–15, and removes any reliance on the unproved Proposition 7.3).

Define the set of **$\mathrm{wm}$-states**
$$\mathcal{Q} := \{(\bot, \emptyset)\} \cup \bigl\{(B, M) \mid B \in \{T, F\},\; M \subseteq A \text{ finite and nonempty}\bigr\}.$$
For $q = (B, M) \in \mathcal{Q}$, write $B(q) := B$ and $M(q) := M$. For $q = (B, M) \in \mathcal{Q}$, $a \in A$, and $v \in \{T, F\}$, define the state transition
$$\delta((B, M), a, v) := \begin{cases} (v, M \cup \{a\}) & \text{if } v = B,\\ (v, \{a\}) & \text{if } v \neq B. \end{cases}$$
(Note that if $B = \bot$, then $v \neq B$, so $\delta((\bot, \emptyset), a, v) = (v, \{a\})$; in all cases $\delta(q, a, v) \in \mathcal{Q}$ and $a \in M(\delta(q, a, v))$.)

Define $\mathcal{W}(S, q)$ on basic forms $S$ and states $q = (B, M) \in \mathcal{Q}$ by structural recursion on $S$:
$$\mathcal{W}(T, q) := T, \qquad \mathcal{W}(F, q) := F,$$
$$\mathcal{W}(S_1 \triangleleft a \triangleright S_2, (B, M)) := \begin{cases}
\mathcal{W}(S_1, (T, M)) & \text{if } a \in M \text{ and } B = T,\\
\mathcal{W}(S_2, (F, M)) & \text{if } a \in M \text{ and } B = F,\\
\mathcal{W}(S_1, \delta(q, a, T)) \triangleleft a \triangleright \mathcal{W}(S_2, \delta(q, a, F)) & \text{if } a \notin M.
\end{cases}$$
For arbitrary $S \in T_C(A)$, define $\mathcal{W}(S, q) := \mathcal{W}(\mathrm{bf}(S), q)$ and $\mathcal{W}(S) := \mathcal{W}(S, (\bot, \emptyset))$.

Say that a basic form $U$ is **valid at $q$** if $\mathcal{W}(U, q) \equiv U$ (equivalently: no atom $a \in M(q)$ occurs at the root of $U$, or along any branch of $U$ where all preceding replies equal $B(q)$). Clearly $\mathcal{W}(S, q)$ is always valid at $q$. For $q = (\bot, \emptyset)$, validity at $q$ is precisely the definition of a `wm`-basic form (p. 14–15): $a \notin \mathrm{pos}(U_1) \cup \mathrm{neg}(U_2)$ at every node $U_1 \triangleleft a \triangleright U_2$.

### Lemma 1 (Exact Characterization of $=_{\mathrm{wm}}$)
For any set of atoms $A$ with $|A| \ge 2$ and all $S_1, S_2 \in T_C(A)$:
$$S_1 =_{\mathrm{wm}} S_2 \iff \mathcal{W}(S_1) \equiv \mathcal{W}(S_2).$$

**Proof.**
*($\Leftarrow$) Soundness:* We show that for every $\mathbb{A} \in \mathrm{wm}$, every $H \in \mathbb{A}$, and every state $q = (B, M) \in \mathcal{Q}$, if $H$ satisfies the **state invariant**
$$\text{if } B \in \{T, F\}, \text{ then } \forall a \in M,\; y_a(H) = B \text{ and } \partial_a(H) = H, \tag{$\star$}$$
then for every basic form $S$ we have
$$S/H = \mathcal{W}(S, q)/H \qquad \text{and} \qquad \partial_S(H) = \partial_{\mathcal{W}(S, q)}(H).$$
First note that the $\mathrm{wm}$ axioms preserve ($\star$) under $\partial_a$: suppose $H$ satisfies ($\star$) at $q = (B, M)$, let $a \in A$, $v = y_a(H)$, and $H' = \partial_a(H)$.
- If $a \in M$, then $v = B$ and $H' = H$, so $H'$ still satisfies ($\star$) at $q$.
- If $a \notin M$ and $v = B$: we must verify ($\star$) for $H'$ at $(B, M \cup \{a\})$. For $a$: $y_a(\partial_a(H)) = y_a(H) = B$ (repetition-proof) and $\partial_a(\partial_a(H)) = \partial_a(H)$ (contractive). For any $c \in M$: by ($\star$) for $H$, $y_c(H) = B = y_a(H)$ and $\partial_c(H) = H$, hence $y_a(\partial_c(H)) = y_a(H) = y_c(H)$; applying the $\mathrm{wm}$ axiom (3) with $(c, a)$ in place of $(a, b)$ gives
  $$y_c(\partial_a(H)) = y_c(\partial_a(\partial_c(H))) = y_c(H) = B \quad \text{and} \quad \partial_c(\partial_a(H)) = \partial_c(\partial_a(\partial_c(H))) = \partial_a(\partial_c(H)) = \partial_a(H).$$
- If $a \notin M$ and $v \neq B$ (including $B = \bot$): we must verify ($\star$) for $H'$ at $(v, \{a\})$, which is immediate from repetition-proof and contractive axioms for $a$.

Now induct on the structure of the basic form $S$. Base cases $S \in \{T, F\}$ are trivial. For $S = S_1 \triangleleft a \triangleright S_2$:
- If $a \in M$ and $B = T$, then by ($\star$), $a/H = T$ and $\partial_a(H) = H$, so $S/H = S_1/H = \mathcal{W}(S_1, q)/H = \mathcal{W}(S, q)/H$ and $\partial_S(H) = \partial_{S_1}(H) = \partial_{\mathcal{W}(S, q)}(H)$ by IH. The case $a \in M, B = F$ is symmetric.
- If $a \notin M$, then $\partial_a(H)$ satisfies ($\star$) at $\delta(q, a, y_a(H))$, so the IH applies to $S_1$ (when $y_a(H) = T$) and $S_2$ (when $y_a(H) = F$), yielding both equalities.

Finally, define $S_1 \sim S_2$ iff $S_1/H = S_2/H$ and $\partial_{S_1}(H) = \partial_{S_2}(H)$ for all $\mathbb{A} \in \mathrm{wm}$ and $H \in \mathbb{A}$. Clearly $\sim \subseteq \equiv_{\mathrm{wm}}$, and $\sim$ is a congruence for $\_\triangleleft\_\triangleright\_$ directly from the inductive definitions of $P/H$ and $\partial_P(H)$ (if $S_i \sim S_i'$ for $i = 1, 2, 3$, then $(S_1 \triangleleft S_2 \triangleright S_3)/H$ and $\partial_{S_1 \triangleleft S_2 \triangleright S_3}(H)$ depend only on $S_2/H$, $H' := \partial_{S_2}(H)$, and the evaluations/derivatives of $S_1, S_3$ at $H'$). Since $=_{\mathrm{wm}}$ is the largest congruence contained in $\equiv_{\mathrm{wm}}$, we have $\sim \subseteq =_{\mathrm{wm}}$. By soundness of $\mathrm{CP}$ (for every $\mathbb{A} \in \mathrm{wm}$ and $H \in \mathbb{A}$, $S/H = \mathrm{bf}(S)/H$ and $\partial_S(H) = \partial_{\mathrm{bf}(S)}(H)$) and the fact that every $H \in \mathbb{A} \in \mathrm{wm}$ vacuously satisfies ($\star$) at $(\bot, \emptyset)$, $\mathcal{W}(S_1) \equiv \mathcal{W}(S_2)$ implies $S_1 \sim S_2$, hence $S_1 =_{\mathrm{wm}} S_2$.

*($\Rightarrow$) Completeness:* Construct a concrete valuation algebra $\mathbb{A}_{\mathrm{wm}}$ as follows. Define $\mathrm{Val}_{\mathrm{wm}} := \{T_{\mathrm{Val}}, F_{\mathrm{Val}}\} \cup \{(q, \tau) \mid q \in \mathcal{Q},\; \tau : A^* \times A \to \{T, F\} \text{ admissible at } q\}$, where $\tau$ is **admissible at $q$** if, defining the state $\hat{q}(\sigma)$ along $\sigma \in A^*$ inductively by $\hat{q}(\varepsilon) := q$ and $\hat{q}(\sigma a) := \delta(\hat{q}(\sigma), a, \tau(\sigma, a))$, we have:
- for all $\sigma \in A^*$ and $a \in M(\hat{q}(\sigma))$: $\tau(\sigma, a) = B(\hat{q}(\sigma))$ and $\tau(\sigma a w, c) = \tau(\sigma w, c)$ for all $w \in A^*$, $c \in A$.

Equivalently, $\tau$ is freely determined on every $a \notin M(\hat{q}(\sigma))$ and skips every redundant query $a \in M(\hat{q}(\sigma))$. Concretely, any function $g : A^+ \to \{T, F\}$ induces an admissible $\tau = \mathrm{adm}_q(g)$ at $q$ via a reduced word $\rho(\sigma) \in A^*$ defined by induction on $|\sigma|$ with $\rho(\varepsilon) := \varepsilon$: if $a \in M(\hat{q}(\sigma))$, set $\tau(\sigma, a) := B(\hat{q}(\sigma))$ and $\rho(\sigma a) := \rho(\sigma)$; if $a \notin M(\hat{q}(\sigma))$, set $\tau(\sigma, a) := g(\rho(\sigma) a)$ and $\rho(\sigma a) := \rho(\sigma) a$. Indeed, whenever $a \in M(\hat{q}(\sigma))$, induction on $|w|$ shows $\hat{q}(\sigma a w) = \hat{q}(\sigma w)$, $\rho(\sigma a w) = \rho(\sigma w)$, and $\tau(\sigma a w, c) = \tau(\sigma w, c)$ for all $w \in A^*, c \in A$ (the base case $w = \varepsilon$ holds because $\delta(q', a, B(q')) = q'$ for $a \in M(q')$), so $\tau$ is admissible at $q$.

On $\mathrm{Val}_{\mathrm{wm}}$, set $y_a(T_{\mathrm{Val}}) = T$, $y_a(F_{\mathrm{Val}}) = F$, $\partial_a(T_{\mathrm{Val}}) = T_{\mathrm{Val}}$, $\partial_a(F_{\mathrm{Val}}) = F_{\mathrm{Val}}$, and for $(q, \tau)$:
$$y_a(q, \tau) := \tau(\varepsilon, a), \qquad \partial_a(q, \tau) := \bigl(\delta(q, a, \tau(\varepsilon, a)),\; (\sigma, c) \mapsto \tau(a\sigma, c)\bigr).$$
The constants $T_{\mathrm{Val}}, F_{\mathrm{Val}}$ trivially satisfy all VA and $\mathrm{wm}$ axioms (since $y_a$ is constant and $\partial_a$ is the identity on each). Check all VA and $\mathrm{wm}$ axioms on $(q, \tau)$:
- Admissibility is preserved: letting $q' = \delta(q, a, \tau(\varepsilon, a))$ and $\tau'(\sigma, c) = \tau(a\sigma, c)$, we have $\hat{q}'(\sigma) = \hat{q}(a\sigma)$, so admissibility of $\tau'$ at $q'$ is literally the restriction of admissibility of $\tau$ at $q$ to words starting with $a$.
- Repetition-proof: at $q' = \delta(q, a, v)$ ($v = \tau(\varepsilon, a)$), we have $a \in M(q')$ and $B(q') = v$, so $y_a(q', \tau') = \tau(a, a) = B(q') = v = y_a(q, \tau)$.
- Contractive: since $a \in M(q')$, $\delta(q', a, B(q')) = q'$ and $\tau'(a\sigma, c) = \tau(aa\sigma, c) = \tau(a\sigma, c) = \tau'(\sigma, c)$ by admissibility. Thus $\partial_a(q', \tau') = (q', \tau')$.
- Weakly memorizing: suppose $y_b(\partial_a(q, \tau)) = y_a(q, \tau) = v$. Let $(q_1, \tau_1) = \partial_a(q, \tau)$, so $B(q_1) = v$ and $a \in M(q_1)$. Let $(q_2, \tau_2) = \partial_b(q_1, \tau_1)$. Since $\tau_1(\varepsilon, b) = v = B(q_1)$, we have $B(q_2) = v$ and $M(q_2) = M(q_1) \cup \{b\} \ni a$. Hence $y_a(q_2, \tau_2) = B(q_2) = v = y_a(q, \tau)$, and by admissibility $\delta(q_2, a, v) = q_2$ and $\tau_2(a\sigma, c) = \tau_2(\sigma, c)$, so $\partial_a(q_2, \tau_2) = (q_2, \tau_2) = \partial_b(q_1, \tau_1)$.
Hence $\mathbb{A}_{\mathrm{wm}} \in \mathrm{wm}$.

Furthermore, notice that any function $g : A^+ \to \{T, F\}$ determines an admissible $\tau = \mathrm{adm}_q(g)$ at $q$. We now prove by structural induction on $(U, V)$ that for every $q = (B, M) \in \mathcal{Q}$ and all basic forms $U, V$ valid at $q$, if $U \not\equiv V$, then there exist an admissible $\tau$ at $q$ and a context $C[\cdot]$ of the form either $C[W] = W$ or $C[W] = W \circ a$ (for some $a \in A$) such that $C[U]/(q, \tau) \neq C[V]/(q, \tau)$ (which, since $=_{\mathrm{wm}}$ is a congruence contained in $\equiv_{\mathrm{wm}}$, implies $U \neq_{\mathrm{wm}} V$ when $q = (\bot, \emptyset)$):

1. **$U \equiv T, V \equiv F$ (or vice versa):** Take $C[W] = W$ and any admissible $\tau$ at $q$. Then $T/(q, \tau) = T \neq F = F/(q, \tau)$.
2. **$U \equiv c \in \{T, F\}, V \equiv V_1 \triangleleft d \triangleright V_2$ (or vice versa):** Since $V$ is valid at $q$, $d \notin M$. Since $|A| \ge 2$, choose $e \in A \setminus \{d\}$. Put $v_0 := B$ if $B \in \{T, F\}$, else $v_0 := T$. Define $g : A^+ \to \{T, F\}$ by $g(e) := v_0$ and $g(w) := \neg v_0$ for all $w \in A^+ \setminus \{e\}$, and let $\tau = \mathrm{adm}_q(g)$ and $C[W] = W \circ e$.
   - For $U \circ e$: $U$ leaves state $q$ unchanged; if $e \in M$ then $B \in \{T, F\}$ and $y_e(q, \tau) = B = v_0$, while if $e \notin M$ then $y_e(q, \tau) = g(e) = v_0$. Thus $(U \circ e)/(q, \tau) = v_0$.
   - For $V \circ e$: since $d \notin M$, $d$ returns $g(d) = \neg v_0$ (as $d \neq e$), moving to state $q_1 = \delta(q, d, \neg v_0)$ with $B(q_1) = \neg v_0$ and reduced prefix $d$. Every subsequent reduced word starts with $d$ (hence $\neq e$), so by induction along subsequent transitions every query in $V$ and the final query $e$ returns $\neg v_0$ (whether forced by $B(q') = \neg v_0$ or given by $g = \neg v_0$). Thus $(V \circ e)/(q, \tau) = \neg v_0 \neq v_0$.
3. **$U \equiv U_1 \triangleleft d_1 \triangleright U_2, V \equiv V_1 \triangleleft d_2 \triangleright V_2$ with $d_1 \neq d_2$:** By validity at $q$, $d_1, d_2 \notin M$. Put $v_0 := B$ if $B \in \{T, F\}$, else $v_0 := T$. Define $g : A^+ \to \{T, F\}$ by $g(d_1) := \neg v_0$, $g(d_2) := \neg v_0$, $g(d_1 w) := \neg v_0$ for all $w \in A^+$, and $g(d_2 w) := v_0$ for all $w \in A^+$ (and $g$ arbitrary elsewhere); set $\tau = \mathrm{adm}_q(g)$ and $C[W] = W \circ d_1$.
   - For $U \circ d_1$: $d_1 \notin M$ returns $\neg v_0$, entering $(\neg v_0, \{d_1\})$ (since $v_0 = B$ whenever $B \in \{T, F\}$, so $\neg v_0 \neq B$) with reduced prefix $d_1$. Every subsequent query (and final $d_1$) has reduced prefix starting with $d_1$ and returns $\neg v_0$, so $(U \circ d_1)/(q, \tau) = \neg v_0$.
   - For $V \circ d_1$: $d_2 \notin M$ returns $\neg v_0$, entering $q' = (\neg v_0, \{d_2\})$ with reduced prefix $d_2$. Let $V'$ be the corresponding branch of $V$ ($V_1$ if $\neg v_0 = T$, $V_2$ if $\neg v_0 = F$). Since $V$ is valid at $q$, $V'$ is valid at $q'$, so if $V'$ is a leaf then $d_1 \neq d_2$ implies $d_1 \notin \{d_2\}$ and $d_1$ returns $g(d_2 d_1) = v_0$; if $V'$ is non-leaf then its root $a$ satisfies $a \notin \{d_2\}$, so $a$ returns $g(d_2 a) = v_0$, switching the sign to $v_0$, after which every subsequent query (and final $d_1$) has reduced prefix starting with $d_2$ of length $\ge 2$ and returns $v_0$. Thus $(V \circ d_1)/(q, \tau) = v_0 \neq \neg v_0$.
4. **$U \equiv U_1 \triangleleft d \triangleright U_2, V \equiv V_1 \triangleleft d \triangleright V_2$:** Since $U \not\equiv V$, either $U_1 \not\equiv V_1$ or $U_2 \not\equiv V_2$. Suppose $U_1 \not\equiv V_1$ (the case $U_2 \not\equiv V_2$ is symmetric with $T$ replaced by $F$). Since $U, V$ are valid at $q$, $d \notin M$ and $U_1, V_1$ are valid at $q_1 := \delta(q, d, T)$. By the IH, there exist $\tau_1$ admissible at $q_1$ and a context $C[\cdot]$ (either $W$ or $W \circ a$) with $C[U_1]/(q_1, \tau_1) \neq C[V_1]/(q_1, \tau_1)$. Define $g : A^+ \to \{T, F\}$ by $g(d) := T$, $g(dw'c) := \tau_1(w', c)$ for all $w' \in A^*, c \in A$, and $g$ arbitrary on words not starting with $d$; set $\tau = \mathrm{adm}_q(g)$. Induction on $|w'|$ shows $\hat{q}(dw') = \hat{q}_1(w')$, $\rho(dw') = d\,\rho_1(w')$, and $\tau(dw', c) = \tau_1(w', c)$ for all $w' \in A^*, c \in A$ (where $\rho_1(w')$ removes redundant letters with respect to $\tau_1$; if $c \in M(\hat{q}_1(w'))$ both yield $B(\hat{q}_1(w'))$, and if $c \notin M(\hat{q}_1(w'))$ then $\tau(dw', c) = g(d\,\rho_1(w')c) = \tau_1(\rho_1(w'), c) = \tau_1(w', c)$ by admissibility of $\tau_1$). Hence $\partial_d(q, \tau) = (q_1, \tau_1)$ and $y_d(q, \tau) = T$, so $C[U]/(q, \tau) = C[U_1]/(q_1, \tau_1) \neq C[V_1]/(q_1, \tau_1) = C[V]/(q, \tau)$ (since $(U \circ a)/(q, \tau) = a/\partial_U(q, \tau) = a/\partial_{U_1}(q_1, \tau_1) = (U_1 \circ a)/(q_1, \tau_1)$, and likewise for $C[W] = W$).

Applying this at $q = (\bot, \emptyset)$ to $U = \mathcal{W}(S_1)$ and $V = \mathcal{W}(S_2)$: if $\mathcal{W}(S_1) \not\equiv \mathcal{W}(S_2)$, then $S_1 =_{\mathrm{wm}} \mathcal{W}(S_1) \neq_{\mathrm{wm}} \mathcal{W}(S_2) =_{\mathrm{wm}} S_2$ (using the soundness direction), so $S_1 \neq_{\mathrm{wm}} S_2$. $\square$

---

## 3. Auxiliary Lemmas for $\mathcal{W}$

### Lemma 2 (Composition / Leaf-State Lemma)
Let $A, X, Y$ be basic forms over $A$ and let $q = (B, M) \in \mathcal{Q}$.
1. If $\mathcal{W}(A, q) \equiv c \in \{T, F\}$, then $\mathcal{W}(A[T \mapsto X, F \mapsto Y], q) \equiv \mathcal{W}(X, q)$ if $c = T$, and $\equiv \mathcal{W}(Y, q)$ if $c = F$.
2. If $\mathcal{W}(A, q) \equiv U_1 \triangleleft d \triangleright U_2$, then $\mathcal{W}(A[T \mapsto X, F \mapsto Y], q) \equiv W_1 \triangleleft d \triangleright W_2$, where $W_1 = \mathcal{W}(A'[T \mapsto X, F \mapsto Y], \delta(q, d, T))$ and $W_2 = \mathcal{W}(A''[T \mapsto X, F \mapsto Y], \delta(q, d, F))$ for the corresponding subterms $A', A''$ of $A$ with $\mathcal{W}(A', \delta(q, d, T)) \equiv U_1$ and $\mathcal{W}(A'', \delta(q, d, F)) \equiv U_2$.
   In particular, $\mathrm{root}(\mathcal{W}(A[T \mapsto X, F \mapsto Y], q)) = \mathrm{root}(\mathcal{W}(A, q)) = d$, and replacing $A$ by any basic form with $\mathcal{W}(A, q) \equiv U_1 \triangleleft d \triangleright U_2$ acts on each leaf $\ell$ of $\mathcal{W}(A, q)$ (reached in state $q_\ell$ along the unique path from $q$ to $\ell$) by substituting $\mathcal{W}(X, q_\ell)$ if $\ell = T$, or $\mathcal{W}(Y, q_\ell)$ if $\ell = F$.

**Proof.** Immediate structural induction on $A$: any contracted step $a \in M$ reduces $A = A_1 \triangleleft a \triangleright A_2$ to $A_1$ (if $B = T$) or $A_2$ (if $B = F$) without changing $q$, and commutes with $[T \mapsto X, F \mapsto Y]$. At $A \in \{T, F\}$ (part 1) or at the first uncontracted atom $d \notin M$ (part 2), the statement holds directly by definition. $\square$

### Lemma 3 (Constant Closure)
Let $q \in \mathcal{Q}$, let $S_1, \dots, S_m \in T_C(A)$ satisfy $\mathcal{W}(S_i, q) \in \{T, F\}$ for all $i \in \{1, \dots, m\}$, and let $u \in T_C(\{v_1, \dots, v_m\})$. Then $\mathcal{W}(u(S_1, \dots, S_m), q) \in \{T, F\}$.

**Proof.** Replace $u$ by its basic form $\mathrm{bf}(u)$ (preserving $\mathrm{bf}(u(S_1, \dots, S_m))$ by Lemma 3.2 and Proposition 3.3, or equivalently by associativity of leaf replacement below) and induct on $\mathrm{bf}(u)$. Base cases $T, F$ are immediate. If $\mathrm{bf}(u) = u_1 \triangleleft v_i \triangleright u_2$, then $\mathrm{bf}(u(S_1, \dots, S_m)) = \mathrm{bf}(S_i)[T \mapsto \mathrm{bf}(u_1(\vec S)), F \mapsto \mathrm{bf}(u_2(\vec S))]$. By Lemma 2(1), since $\mathcal{W}(S_i, q) \in \{T, F\}$, this reduces to $\mathcal{W}(u_1(\vec S), q)$ or $\mathcal{W}(u_2(\vec S), q)$, both in $\{T, F\}$ by IH. $\square$

---

## 4. The Counterexample Substitution and Main Proof

Fix five distinct atoms $a_0, a_1, b, c_0, c_1 \in A$, and define the closed terms
$$P := a_0 \circ \neg a_1, \qquad Q := b, \qquad R := c_0 \circ \neg c_1.$$
Notice their basic forms:
$$\mathrm{bf}(P) = (F \triangleleft a_1 \triangleright T) \triangleleft a_0 \triangleright (F \triangleleft a_1 \triangleright T), \quad \mathrm{bf}(Q) = T \triangleleft b \triangleright F, \quad \mathrm{bf}(R) = (F \triangleleft c_1 \triangleright T) \triangleleft c_0 \triangleright (F \triangleleft c_1 \triangleright T).$$
Let $\sigma_0 : \{x, y, z\} \to T_C(A)$ be the substitution $\sigma_0(x) = P$, $\sigma_0(y) = b$, $\sigma_0(z) = R$.
For $\varepsilon \in \{+, -\}$ and $U \in T_C(A)$, write $+U := U$ and $-U := \neg U$. Define the four-element target set of $\mathrm{wm}$-basic forms
$$\mathcal{T} := \bigl\{ \mathcal{W}(\varepsilon_1 P \triangleleft b \triangleright \varepsilon_2 R) \;\big|\; \varepsilon_1, \varepsilon_2 \in \{+, -\} \bigr\}.$$
Every tree $T^* \in \mathcal{T}$ is already a $\mathrm{wm}$-basic form of the exact shape
$$T^* = \bigl((\overline{\varepsilon_1} \triangleleft a_1 \triangleright \varepsilon_1) \triangleleft a_0 \triangleright (\overline{\varepsilon_1} \triangleleft a_1 \triangleright \varepsilon_1)\bigr) \triangleleft b \triangleright \bigl((\overline{\varepsilon_2} \triangleleft c_1 \triangleright \varepsilon_2) \triangleleft c_0 \triangleright (\overline{\varepsilon_2} \triangleleft c_1 \triangleright \varepsilon_2)\bigr),$$
identifying $+ \leftrightarrow T$ and $- \leftrightarrow F$, so $\varepsilon_i \in \{T, F\}$ and $\overline{\varepsilon_i} = \neg \varepsilon_i$. (Check validity: $a_1 \notin \emptyset$; $a_0 \notin \{a_1\}$; $c_1 \notin \emptyset$; $c_0 \notin \{c_1\}$; $b \notin \{a_0, a_1, c_0, c_1\}$.)

Record the eight leaf states of any $T^* \in \mathcal{T}$ starting from $q_0 = (\bot, \emptyset)$:
- Left branch ($b = T$, state $q_T := (T, \{b\})$):
  - $q_3 = (T, \{b, a_0, a_1\})$ along $(bT, a_0 T, a_1 T)$,
  - $q_1 = (F, \{a_1\})$ along $(bT, a_0 T, a_1 F)$ (leaf $\varepsilon_1$),
  - $q_2 = (T, \{a_1\})$ along $(bT, a_0 F, a_1 T)$ (leaf $\overline{\varepsilon_1}$),
  - $q_4 = (F, \{a_0, a_1\})$ along $(bT, a_0 F, a_1 F)$.
- Right branch ($b = F$, state $q_F := (F, \{b\})$):
  - $q_7 = (T, \{c_0, c_1\})$ along $(bF, c_0 T, c_1 T)$,
  - $q_5 = (F, \{c_1\})$ along $(bF, c_0 T, c_1 F)$ (leaf $\varepsilon_2$),
  - $q_6 = (T, \{c_1\})$ along $(bF, c_0 F, c_1 T)$ (leaf $\overline{\varepsilon_2}$),
  - $q_8 = (F, \{b, c_0, c_1\})$ along $(bF, c_0 F, c_1 F)$.

The crucial property of $q_1, q_2, q_5, q_6$ is that
$$M(q_1) = M(q_2) = \{a_1\}, \qquad M(q_5) = M(q_6) = \{c_1\}, \qquad \{a_0, b, c_0\} \cap \{a_1, c_1\} = \emptyset. \tag{$\dagger$}$$

### Lemma 4 (Structural Invariant under $\sigma_0$)
For every term $s \in T_C^{1,2}(\{x, y, z\})$, the basic form $B = \mathrm{bf}(\sigma_0(s))$ satisfies:
1. Every internal node of $B$ is labeled by an atom in $\{a_0, a_1, b, c_0, c_1\}$.
2. Every internal node of $B$ labeled $a_0$ has both its left and right children as internal nodes labeled $a_1$.
3. Every internal node of $B$ labeled $c_0$ has both its left and right children as internal nodes labeled $c_1$.
4. If $B \notin \{T, F\}$, then $\mathrm{root}(B) \in \{a_0, b, c_0\}$.

**Proof.** Properties (1)–(4) hold for $T, F$ (vacuously) and for $\mathrm{bf}(P), \mathrm{bf}(b), \mathrm{bf}(R)$ by inspection. They are closed under leaf replacement $(X, Y, Z) \mapsto X[T \mapsto Y, F \mapsto Z]$: internal nodes coming from $Y, Z$ retain their children; internal nodes coming from $X$ retain their child labels whenever those children are internal (which holds for both children of every $a_0$-node and $c_0$-node by (2)–(3)); and if $X[T \mapsto Y, F \mapsto Z] \notin \{T, F\}$, its root is $\mathrm{root}(X)$ (if $X \notin \{T, F\}$), $\mathrm{root}(Y)$ (if $X = T$), or $\mathrm{root}(Z)$ (if $X = F$), all in $\{a_0, b, c_0\}$. By structural induction on any basic form over variables $v_1, \dots, v_k$, substituting basic forms satisfying (1)–(4) yields a basic form satisfying (1)–(4). Since $\mathrm{bf}(\sigma_0(s))$ is obtained by iterated substitutions into terms of $T_C(\{v\})$ and $T_C(\{v_1, v_2\})$, the lemma follows by induction on the formation of $T_C^{1,2}(\{x, y, z\})$. $\square$

### Lemma 5 (Shape of a Subtree Prefix of $T^*$)
Let $s \in T_C^{1,2}(\{x, y, z\})$ and let $B = \mathrm{bf}(\sigma_0(s))$. Suppose $\mathcal{W}(B, q_T)$ is the top part of some tree $\mathcal{W}(\varepsilon_1 P, q_T)$ (in the sense that replacing each leaf $\ell$ of $\mathcal{W}(B, q_T)$ at its leaf state $q_\ell$ by some tree yields $\mathcal{W}(\varepsilon_1 P, q_T)$). Then either:
- $\mathcal{W}(B, q_T) \in \{T, F\}$ (depth $0$), or
- $\mathcal{W}(B, q_T) = (w_3 \triangleleft a_1 \triangleright w_1) \triangleleft a_0 \triangleright (w_2 \triangleleft a_1 \triangleright w_4)$ for some $w_1, w_2, w_3, w_4 \in \{T, F\}$ (depth $2$, with leaves at states $q_3, q_1, q_2, q_4$ respectively).

Symmetrically, if $\mathcal{W}(B, q_F)$ is the top part of some $\mathcal{W}(\varepsilon_2 R, q_F)$, then either $\mathcal{W}(B, q_F) \in \{T, F\}$ (depth $0$), or $\mathcal{W}(B, q_F) = (w_7 \triangleleft c_1 \triangleright w_5) \triangleleft c_0 \triangleright (w_6 \triangleleft c_1 \triangleright w_8)$ for some $w_5, w_6, w_7, w_8 \in \{T, F\}$ (depth $2$, with leaves at states $q_7, q_5, q_6, q_8$ respectively).

**Proof.** Suppose $\mathcal{W}(B, q_T) \notin \{T, F\}$. Since it is the top part of $\mathcal{W}(\varepsilon_1 P, q_T)$, its root must be $a_0$. Trace the execution of $\mathcal{W}(B, q_T)$ to the first uncontracted node $B_0$ of $B$ (at state $q_T = (T, \{b\})$): it has label $a_0$. By Lemma 4(2), its left and right children $B_L, B_R$ are both internal nodes labeled $a_1$.
- On the left branch of $a_0$, the state is $\delta((T, \{b\}), a_0, T) = (T, \{b, a_0\})$. Since $a_1 \notin \{b, a_0\}$, the root $a_1$ of $B_L$ is not contracted, yielding left child $B_{LL}$ at state $q_3 = (T, \{b, a_0, a_1\})$ and right child $B_{LR}$ at state $q_1 = (F, \{a_1\})$.
- On the right branch of $a_0$, the state is $\delta((T, \{b\}), a_0, F) = (F, \{a_0\})$. Since $a_1 \notin \{a_0\}$, the root $a_1$ of $B_R$ is not contracted, yielding left child $B_{RL}$ at state $q_2 = (T, \{a_1\})$ and right child $B_{RR}$ at state $q_4 = (F, \{a_0, a_1\})$.
Finally, each of $\mathcal{W}(B_{LL}, q_3), \mathcal{W}(B_{LR}, q_1), \mathcal{W}(B_{RL}, q_2), \mathcal{W}(B_{RR}, q_4)$ must be a leaf in $\{T, F\}$, since the corresponding position in $\mathcal{W}(\varepsilon_1 P, q_T)$ is a leaf (any uncontracted atom would give depth $\ge 3$, impossible). The $q_F$ statement is identical with $c_0, c_1, q_5, q_6, q_7, q_8$. $\square$

### Theorem (Main Result)
There is no term $t \in T_C^{1,2}(\{x, y, z\})$ such that $\mathcal{W}(\sigma_0(t)) \in \mathcal{T}$. Consequently, for any set of atoms $A$ with $|A| \ge 5$, $(x \triangleleft y \triangleright z) \notin_{\mathrm{wm}} T_C^{1,2}(X)$.

**Proof.** Every term $t \in T_C^{1,2}(\{x, y, z\})$ can be built from $T, F, x, y, z$ by applying primitive unary constructors $s \mapsto u(s)$ ($u \in T_C(\{v\})$) and primitive binary constructors $(s_1, s_2) \mapsto f(s_1, s_2)$ ($f \in T_C(\{v_1, v_2\})$): indeed, the set $V'$ of terms having such a derivation contains $T, F$, every $u(x)$ for $u \in T_C(\{x\})$, every $f(x, y)$ for $f \in T_C(\{x, y\})$, and is manifestly closed under substitution, so $V' = T_C^{1,2}(X)$ (and replacing any variable outside $\{x, y, z\}$ by $T$ restricts to $T_C^{1,2}(\{x, y, z\})$). Define the binary-count complexity $c(t) \in \mathbb{N}$ of $t \in T_C^{1,2}(\{x, y, z\})$ as the minimum over all such derivations of the number of binary constructor applications:
on a derivation tree, constants/variables have count $0$, a unary constructor adds $0$, and a binary constructor adds $1$ (so $c(T) = c(F) = c(x) = c(y) = c(z) = 0$, $c(u(s)) \le c(s)$, and $c(f(s_1, s_2)) \le 1 + c(s_1) + c(s_2)$).

Suppose for contradiction that some $t \in T_C^{1,2}(\{x, y, z\})$ satisfies $\mathcal{W}(\sigma_0(t)) = T^* \in \mathcal{T}$ (say with signs $\varepsilon_1, \varepsilon_2 \in \{T, F\}$), and choose such a $t$ minimizing $c(t)$.

First, peel off all outermost unary constructors to write $t = r(t_0)$, where $r \in T_C(\{v\})$ is a composition of unary constructors (possibly $r(v) = v$) and $t_0$ is not formed by a unary constructor. Clearly $t_0 \notin \{T, F\}$ (else $\mathcal{W}(\sigma_0(t)) \in \{T, F\}$) and $t_0 \notin \{x, y, z\}$ (else $\sigma_0(t)$ contains atoms from only one of $\{a_0, a_1\}$, $\{b\}$, $\{c_0, c_1\}$, whereas $T^*$ contains all five). Hence $t_0 = f(s_1, s_2)$ for some $f \in T_C(\{v_1, v_2\})$ and $s_1, s_2 \in T_C^{1,2}(\{x, y, z\})$, with
$$c(t) = 1 + c(s_1) + c(s_2).$$
In particular, $c(s_1), c(s_2) < c(t)$, and for every $w \in T_C(\{v\})$, $c(w(s_i)) \le c(s_i) < c(t)$ for $i \in \{1, 2\}$.

For any basic form $C$ over variables $\{v_1, \dots, v_m\}$ and closed basic forms $\vec{S} = (S_1, \dots, S_m)$, define the substituted basic form $C[\vec{S}]$ inductively by $T[\vec{S}] := T$, $F[\vec{S}] := F$, and $(C_1 \triangleleft v_i \triangleright C_2)[\vec{S}] := S_i[T \mapsto C_1[\vec{S}], F \mapsto C_2[\vec{S}]]$. By associativity of leaf replacement, $\mathrm{bf}(u(\vec{S})) \equiv \mathrm{bf}(u)[\vec{S}]$ for all $u \in T_C(\{v_1, \dots, v_m\})$.

Let $B_r := \mathrm{bf}(r(v))$ and $B_f := \mathrm{bf}(f(v_1, v_2))$, and write $S_1 := \mathrm{bf}(\sigma_0(s_1))$, $S_2 := \mathrm{bf}(\sigma_0(s_2))$, and $M := B_f[S_1, S_2]$. Then $\mathrm{bf}(\sigma_0(t)) \equiv B_r[M]$, so $\mathcal{W}(\sigma_0(t)) \equiv \mathcal{W}(B_r[M], q_0)$.
- $B_r \notin \{T, F\}$ (else $\mathcal{W}(\sigma_0(t)) \in \{T, F\}$), so $B_r = R_T \triangleleft v \triangleright R_F$ for basic forms $R_T, R_F$ over $\{v\}$.
- $B_f \notin \{T, F\}$ (else $B_r[B_f] \in \{T, F\}$). Without loss of generality (swapping $s_1, s_2$ and $v_1, v_2$ if necessary), $B_f = G \triangleleft v_1 \triangleright H$ for basic forms $G, H$ over $\{v_1, v_2\}$.
- $S_1 \notin \{T, F\}$: otherwise, putting $k := S_1 \in \{T, F\}$, the term $t' := r(f(k, s_2)) \in T_C^{1,2}(\{x, y, z\})$ satisfies $\mathcal{W}(\sigma_0(t')) = T^*$ and $c(t') \le c(s_2) < c(t)$ (since $v_2 \mapsto r(f(k, v_2)) \in T_C(\{v_2\})$), contradicting minimality.
- $S_2 \notin \{T, F\}$: symmetrically, $r(f(s_1, S_2))$ would contradict minimality.

Notice that by associativity of leaf replacement,
$$B_r[M] \equiv M[T \mapsto R_T[M], F \mapsto R_F[M]] \equiv S_1\bigl[T \mapsto G[S_1, S_2][T \mapsto R_T[M], F \mapsto R_F[M]],\; F \mapsto H[S_1, S_2][T \mapsto R_T[M], F \mapsto R_F[M]]\bigr].$$
By Lemma 4(4), $\mathrm{root}(S_1), \mathrm{root}(S_2) \in \{a_0, b, c_0\}$. Applying Lemma 2(2) at $q_0 = (\bot, \emptyset)$ gives $\mathrm{root}(S_1) = \mathrm{root}(T^*) = b$ (and hence $\mathrm{root}(M) = b$). Write
$$\mathcal{W}(S_1, q_0) = U_T \triangleleft b \triangleright U_F,$$
where $U_T = \mathcal{W}(S_1, q_T)$ and $U_F = \mathcal{W}(S_1, q_F)$. By Lemma 2(2), $U_T$ is the top part of $\mathcal{W}(\varepsilon_1 P, q_T)$ and $U_F$ is the top part of $\mathcal{W}(\varepsilon_2 R, q_F)$. By Lemma 5, each of $U_T, U_F$ has depth $0$ or depth $2$, giving four cases.

**Key Observation (Leaf-Rigidity at $q_1, q_2, q_5, q_6$).**
Let $q \in \{q_1, q_2, q_5, q_6\}$, and suppose a basic form $K$ over $\{v_1, v_2\}$ satisfies
$$\mathcal{W}\bigl(K[S_1, S_2][T \mapsto R_T[M], F \mapsto R_F[M]],\; q\bigr) \equiv \varepsilon \in \{T, F\}.$$
Since $\mathrm{root}(S_1), \mathrm{root}(S_2) \in \{a_0, b, c_0\}$ and $\{a_0, b, c_0\} \cap M(q) = \emptyset$ by ($\dagger$), Lemma 2(2) implies that $K$ cannot have root $v_1$ or $v_2$ (else the resulting tree at $q$ would have root in $\{a_0, b, c_0\}$). Thus $K \equiv k \in \{T, F\}$ is a syntactic constant, reducing the equation to $\mathcal{W}(R_k[M], q) \equiv \varepsilon$. Since $\mathrm{root}(M) = b \notin M(q)$, Lemma 2(2) again forces $R_k$ to be a syntactic constant, namely $R_k \equiv \varepsilon$.

We now rule out all four depth pairs $(\mathrm{depth}(U_T), \mathrm{depth}(U_F)) \in \{0, 2\}^2$:

**Case (2, 2).** $U_T$ has leaves $w_3, w_1, w_2, w_4 \in \{T, F\}$ at $q_3, q_1, q_2, q_4$ and $U_F$ has leaves $w_7, w_5, w_6, w_8 \in \{T, F\}$ at $q_7, q_5, q_6, q_8$.
Let $K_1 := G$ if $w_1 = T$ else $H$, and $K_2 := G$ if $w_2 = T$ else $H$. By Lemma 2(2), evaluating $B_r[M]$ at leaf state $q_1$ (target $\varepsilon_1$) yields $\mathcal{W}(K_1[S_1, S_2][T \mapsto R_T[M], F \mapsto R_F[M]], q_1) \equiv \varepsilon_1$, and at leaf state $q_2$ (target $\overline{\varepsilon_1}$) yields $\mathcal{W}(K_2[S_1, S_2][T \mapsto R_T[M], F \mapsto R_F[M]], q_2) \equiv \overline{\varepsilon_1}$.
By Leaf-Rigidity, $K_1 \equiv k_1 \in \{T, F\}$ with $R_{k_1} \equiv \varepsilon_1$, and $K_2 \equiv k_2 \in \{T, F\}$ with $R_{k_2} \equiv \overline{\varepsilon_1}$.
Since $\varepsilon_1 \neq \overline{\varepsilon_1}$, we have $R_{k_1} \neq R_{k_2}$, so $k_1 \neq k_2$, hence $w_1 \neq w_2$.
Thus $\{w_1, w_2\} = \{T, F\}$ and $\{k_1, k_2\} = \{T, F\}$. Therefore $G, H, R_T, R_F$ are *all* syntactic constants in $\{T, F\}$ with $G \neq H$ and $R_T \neq R_F$.
Consequently, $B_r[M] \equiv S_1[T \mapsto R_G, F \mapsto R_H]$ equals either $S_1$ (if $R_G = T$) or $\neg S_1$ (if $R_G = F$, since $\mathcal{W}(S_1[T \mapsto F, F \mapsto T], q_0) \equiv \mathcal{W}(\neg S_1, q_0)$). Thus $\mathcal{W}(\sigma_0(s_1)) = T^*$ or $\mathcal{W}(\sigma_0(\neg s_1)) = T^*$. Since $c(s_1) < c(t)$ and $c(\neg s_1) \le c(s_1) < c(t)$, this contradicts minimality of $c(t)$.

**Case (2, 0).** $U_T$ has depth $2$ (with leaves $w_3, w_1, w_2, w_4$ at $q_3, q_1, q_2, q_4$) and $U_F \equiv w_F \in \{T, F\}$.
By the exact same argument at $q_1, q_2$ as in Case (2, 2), all four of $G, H, R_T, R_F$ are syntactic constants in $\{T, F\}$ with $G \neq H$ and $R_T \neq R_F$, so $B_r[M] \equiv S_1[T \mapsto R_G, F \mapsto R_H]$.
Then at $q_F = (F, \{b\})$, since $\mathcal{W}(S_1, q_F) = w_F \in \{T, F\}$, Lemma 2(1) gives $\mathcal{W}(B_r[M], q_F) \in \{R_G, R_H\} \subseteq \{T, F\}$. This contradicts $\mathcal{W}(\sigma_0(t), q_F) = \mathcal{W}(\varepsilon_2 R, q_F)$, which has root $c_0$.

**Case (0, 2).** Symmetric to Case (2, 0), applying Leaf-Rigidity at $q_5, q_6$ (targets $\varepsilon_2, \overline{\varepsilon_2}$) to conclude $G, H, R_T, R_F \in \{T, F\}$ with $G \neq H$ and $R_T \neq R_F$, and then evaluating at $q_T = (T, \{b\})$ where $U_T \equiv w_T \in \{T, F\}$ gives a constant, contradicting $\mathrm{root}(\mathcal{W}(\varepsilon_1 P, q_T)) = a_0$.

**Case (0, 0).** $U_T \equiv u_T \in \{T, F\}$ and $U_F \equiv u_F \in \{T, F\}$.
For any $u \in \{T, F\}$, let $K_u$ be the first basic form over $\{v_1, v_2\}$ reached from $G$ (if $u = T$) or $H$ (if $u = F$) by following the $v_1 = u$ branch repeatedly until reaching a constant in $\{T, F\}$ or a node with root $v_2$. Since $G, H$ are finite basic forms over $\{v_1, v_2\}$, $K_u$ is well-defined. Moreover, for any $q \in \{q_T, q_F\}$ with $\mathcal{W}(S_1, q) \equiv u$ and any closed basic forms $X, Y$, induction on the number of $v_1$-steps to $K_u$ using Lemma 2(1) yields
$$\mathcal{W}\bigl(M[T \mapsto X, F \mapsto Y],\; q\bigr) \equiv \mathcal{W}\bigl(K_u[S_1, S_2][T \mapsto X, F \mapsto Y],\; q\bigr). \tag{$\ddagger$}$$
(Indeed, if $C = C_1 \triangleleft v_1 \triangleright C_2$, then $C[S_1, S_2][T \mapsto X, F \mapsto Y] \equiv S_1[T \mapsto C_1[S_1, S_2][T \mapsto X, F \mapsto Y], F \mapsto C_2[S_1, S_2][T \mapsto X, F \mapsto Y]]$, which reduces by Lemma 2(1) at $q$ to $C_u[S_1, S_2][T \mapsto X, F \mapsto Y]$.)

Apply ($\ddagger$) with $X = R_T[M]$ and $Y = R_F[M]$ at $q_T$ (keeping $M$ intact inside $R_T[M], R_F[M]$):
$$\mathcal{W}(\sigma_0(t), q_T) \equiv \mathcal{W}(B_r[M], q_T) \equiv \mathcal{W}\bigl(K_{u_T}[S_1, S_2][T \mapsto R_T[M], F \mapsto R_F[M]],\; q_T\bigr).$$
- $K_{u_T}$ cannot be a constant $k \in \{T, F\}$: otherwise ($\ddagger$) with $X = T, Y = F$ gives $\mathcal{W}(M, q_T) \equiv k \in \{T, F\}$, so Lemma 3 applied to $B_r$ and $M$ gives $\mathcal{W}(B_r[M], q_T) \in \{T, F\}$, contradicting $\mathrm{root}(\mathcal{W}(\varepsilon_1 P, q_T)) = a_0$.
- Therefore $K_{u_T} = G_T \triangleleft v_2 \triangleright G_F$ for basic forms $G_T, G_F$ over $\{v_1, v_2\}$.
- Also $\mathcal{W}(S_2, q_T) \notin \{T, F\}$: otherwise Lemma 3 applied to $K_{u_T}$ and $(S_1, S_2)$ at $q_T$ gives $\mathcal{W}(M, q_T) \equiv \mathcal{W}(K_{u_T}[S_1, S_2], q_T) \in \{T, F\}$, and then Lemma 3 applied to $B_r$ and $M$ gives $\mathcal{W}(B_r[M], q_T) \in \{T, F\}$, contradiction.
- By associativity, $K_{u_T}[S_1, S_2][T \mapsto R_T[M], F \mapsto R_F[M]] \equiv S_2\bigl[T \mapsto G_T[S_1, S_2][T \mapsto R_T[M], F \mapsto R_F[M]],\; F \mapsto G_F[S_1, S_2][T \mapsto R_T[M], F \mapsto R_F[M]]\bigr]$. Thus by Lemma 2(2) at $q_T$, $\mathrm{root}(\mathcal{W}(S_2, q_T)) = \mathrm{root}(\mathcal{W}(\sigma_0(t), q_T)) = a_0$.

By the exact same argument at $q_F$, we obtain $K_{u_F} = H_T \triangleleft v_2 \triangleright H_F$ for basic forms $H_T, H_F$ over $\{v_1, v_2\}$, and $\mathrm{root}(\mathcal{W}(S_2, q_F)) = c_0$.

Now determine $\mathrm{root}(S_2)$: we know $\mathrm{root}(S_2) \in \{a_0, b, c_0\}$ by Lemma 4(4).
- If $\mathrm{root}(S_2) = a_0$, then since $a_0 \notin M(q_F) = \{b\}$, $\mathrm{root}(\mathcal{W}(S_2, q_F)) = a_0 \neq c_0$, contradiction.
- If $\mathrm{root}(S_2) = c_0$, then since $c_0 \notin M(q_T) = \{b\}$, $\mathrm{root}(\mathcal{W}(S_2, q_T)) = c_0 \neq a_0$, contradiction.
Therefore $\mathrm{root}(S_2) = b$. Write $\mathcal{W}(S_2, q_0) = V_T \triangleleft b \triangleright V_F$, where $V_T = \mathcal{W}(S_2, q_T)$ and $V_F = \mathcal{W}(S_2, q_F)$.

By Lemma 2(2) applied to the expressions above at $q_T$ and $q_F$, $V_T$ is the top part of $\mathcal{W}(\varepsilon_1 P, q_T)$ and $V_F$ is the top part of $\mathcal{W}(\varepsilon_2 R, q_F)$. Since $\mathrm{root}(V_T) = a_0$ and $\mathrm{root}(V_F) = c_0$, Lemma 5 gives that *both* $V_T$ and $V_F$ have depth $2$:
- $V_T$ has leaves $z_3, z_1, z_2, z_4 \in \{T, F\}$ at $q_3, q_1, q_2, q_4$;
- $V_F$ has leaves $z_7, z_5, z_6, z_8 \in \{T, F\}$ at $q_7, q_5, q_6, q_8$.

Apply Leaf-Rigidity at $q_1$ (target $\varepsilon_1$) and $q_2$ (target $\overline{\varepsilon_1}$):
$$\mathcal{W}\bigl(G_{z_1}[S_1, S_2][T \mapsto R_T[M], F \mapsto R_F[M]],\; q_1\bigr) \equiv \varepsilon_1, \qquad \mathcal{W}\bigl(G_{z_2}[S_1, S_2][T \mapsto R_T[M], F \mapsto R_F[M]],\; q_2\bigr) \equiv \overline{\varepsilon_1}.$$
Hence $G_{z_1} \equiv k_1 \in \{T, F\}$ with $R_{k_1} \equiv \varepsilon_1$, and $G_{z_2} \equiv k_2 \in \{T, F\}$ with $R_{k_2} \equiv \overline{\varepsilon_1}$. Since $\varepsilon_1 \neq \overline{\varepsilon_1}$, we have $k_1 \neq k_2$ and $z_1 \neq z_2$. Thus **all four** of $G_T, G_F, R_T, R_F$ are syntactic constants in $\{T, F\}$ with $G_T \neq G_F$ and $R_T \neq R_F$.

Identically, Leaf-Rigidity at $q_5, q_6$ (targets $\varepsilon_2, \overline{\varepsilon_2}$) forces **all four** of $H_T, H_F, R_T, R_F$ to be syntactic constants in $\{T, F\}$ with $H_T \neq H_F$ and $R_T \neq R_F$.

Substituting the syntactic constants $G_T, G_F, R_T, R_F$ back into the expression for $\mathcal{W}(\sigma_0(t), q_T)$ gives
$$\mathcal{W}(\varepsilon_1 P, q_T) \equiv \mathcal{W}(\sigma_0(t), q_T) \equiv \mathcal{W}\bigl(S_2[T \mapsto R_{G_T}, F \mapsto R_{G_F}],\; q_T\bigr).$$
Since $R_{G_T} \neq R_{G_F}$, this maps $V_T = \mathcal{W}(S_2, q_T)$ either identically to $V_T$ (if $R_{G_T} = T$) or to $V_T[T \mapsto F, F \mapsto T] \equiv \mathcal{W}(\neg V_T, q_T)$ (if $R_{G_T} = F$; note $\mathcal{W}(S_2[T \mapsto F, F \mapsto T], q_T) \equiv V_T[T \mapsto F, F \mapsto T]$ by Lemma 2(2)). Hence $V_T \in \{\mathcal{W}(P, q_T), \mathcal{W}(\neg P, q_T)\}$.

Identically, substituting the syntactic constants $H_T, H_F, R_T, R_F$ (with $R_{H_T} \neq R_{H_F}$) into the expression for $\mathcal{W}(\sigma_0(t), q_F)$ yields $V_F \in \{\mathcal{W}(R, q_F), \mathcal{W}(\neg R, q_F)\}$.

Therefore $\mathcal{W}(\sigma_0(s_2)) = V_T \triangleleft b \triangleright V_F \in \mathcal{T}$, with $c(s_2) < c(t)$, contradicting the minimality of $c(t)$.

All four cases yield a contradiction. Hence no $t \in T_C^{1,2}(\{x, y, z\})$ satisfies $\mathcal{W}(\sigma_0(t)) \in \mathcal{T}$.

Finally, for pairwise distinct $x, y, z \in X$, if $(x \triangleleft y \triangleright z) \in_{\mathrm{wm}} T_C^{1,2}(X)$, there exists $t \in T_C^{1,2}(X)$ with $t =_{\mathrm{wm}} x \triangleleft y \triangleright z$. Substituting $T$ for all variables in $X \setminus \{x, y, z\}$ yields $t' \in T_C^{1,2}(\{x, y, z\})$ with $t' =_{\mathrm{wm}} x \triangleleft y \triangleright z$. In particular, $\sigma_0(t') =_{\mathrm{wm}} P \triangleleft b \triangleright R$, so by Lemma 1, $\mathcal{W}(\sigma_0(t')) = \mathcal{W}(P \triangleleft b \triangleright R) \in \mathcal{T}$, a contradiction. $\square$

---

## 5. Verification

The companion script [`verify.py`](./verify.py) (zero floats, pure integer arithmetic, AST-audited with `imports == {'ast', 'sys'}`) mechanically verifies:
1. Exact agreement of $\mathcal{W}(S, (\bot, \emptyset))$ with the syntactic saturation-and-retraction `wm`-basic form normalization from Proposition 7.2 of `0807.3648v5` on all 202 distinct basic forms of depth $\le 2$ over `('a', 'b')` (`210` list entries, duplicating depth-1 trees) and all 590 distinct basic forms of depth $\le 2$ over `('a', 'b', 'c')` (`602` list entries, yielding `302` distinct / `314` list-entry `wm`-basic forms).
2. Soundness of `CP1`–`CP4`, `CPcr1`–`CPcr2`, and `CPwm1`–`CPwm2` under $\mathcal{W}$.
3. Construction and $\mathrm{wm}$-VA axiom verification of $\mathbb{A}_{\mathrm{wm}}$ (all 3 axioms checked on all 64 Boolean assignments on the 6 words of length $\le 2$ over `('a', 'b')` with constant tail $T$ or $F$ — i.e., 128 tables $g$ — across all 7 states in $\mathcal{Q}$ and all 4 atom pairs, $64 \times 2 \times 7 \times 4 = 3{,}584$ checks), plus explicit separation of every pair of distinct `wm`-basic forms of depth $\le 2$ over `('a', 'b')` (`74` forms, `2,701` pairs) and depth $\le 1$ over `('a', 'b', 'c')` (`14` forms, `91` pairs) using the Cases 1–4 construction of Lemma 1 (note `verify.py` sets $v_0 = c$ when $B = \bot$, equally valid alongside $v_0 = T$).
4. Exact reproduction of the `0807.3648v5` p. 27 identity $a \triangleleft b \triangleright c =_{\mathrm{wm}} (\neg b \mathbin{\vee_\ell} a) \mathbin{\wedge_\ell} (b \mathbin{\vee_\ell} c)$, failure of that formula on $(\neg a, b, c)$, success of $(b \mathbin{\wedge_\ell} \neg a) \mathbin{\vee_\ell} (\neg b \mathbin{\wedge_\ell} c)$ on $(\neg a, b, c)$ and its failure on $(a, b, c)$, and failure of both on $\sigma_0 = (a_0 \circ \neg a_1, b, c_0 \circ \neg c_1)$.
5. Exact verification of all 4 trees in $\mathcal{T}$, all 8 leaf states $q_1, \dots, q_8$, disjointness ($\dagger$), Lemma 4 (structural invariant), and non-membership in $\mathcal{T}$ on all generated $c(t) = 0$ (`14`) and $c(t) = 1$ (`230`) terms over a representative unary/binary basis, plus a `1,120`-term slice of $c(t) = 2$ terms (`binaries[:7] × c1_sample[:20] × c0_list[:8]`) under $\sigma_0$. *(Lemma 5 itself is proved purely analytically above; Step 6 directly enumerates the 18 depth-0/depth-2 candidate shapes asserted by Lemma 5.)*
6. Exhaustive case-check of Cases `(2, 2)`, `(2, 0)`, `(0, 2)`, and `(0, 0)` across all basic forms $B_r$ of depth $\le 2$ over `('v',)` with root `'v'` (`36` distinct / `40` list entries), all basic forms $B_f$ of depth $\le 2$ over `('v1', 'v2')` with root `'v1'` (`100` distinct / `104` list entries), and all 18 candidate depth-0/depth-2 `U_T, U_F` (resp. `V_T, V_F`) leaf patterns, confirming that every solution forces $\mathcal{W}(\sigma_0(s_1)) \in \mathcal{T}$ (Case `(2, 2)`) or $\mathcal{W}(\sigma_0(s_2)) \in \mathcal{T}$ (Case `(0, 0)`), and zero solutions exist in Cases `(2, 0)` and `(0, 2)`.

### Scope & Non-Claims
- **Proved:** $(x \triangleleft y \triangleright z) \notin_{\mathrm{wm}} T_C^{1,2}(X)$ (and non-definability from $\neg, \wedge_\ell$ and one of $T, F$ modulo $=_{\mathrm{wm}}$) for all atom sets $A$ with $|A| \ge 5$ and pairwise distinct $x, y, z \in X$.
- **Not claimed:** Atom cardinalities $|A| \in \{2, 3, 4\}$ ($|A| = 1$ is excluded by `0807.3648v5` §3); closed-term definability $T_C^{1,2}(A)$ when atom constants from $A$ are allowed; direct verification of the paywalled *ACM TOCL* 12(3) (May 2011) VoR PDF (quoted verbatim from `arXiv:0807.3648v5`); Lean formalization or external peer review.
