# Disproof of the Conjectured Failure-Preorder Axiomatization for $\mathrm{BCCS}^{p*}$

**Target:** `afi-brics9849-bccspstar-failure-preorder`  
**Source:** L. Aceto, W. Fokkink, and A. Ingólfsdóttir, *A Cook's Tour of Equational Axiomatizations for Prefix Iteration*, BRICS Report Series RS-98-49 (December 1998 per PDF cover & p. 17; `tidsskrift.dk` OJS metadata lists June 1998; also *FoSSaCS '98*, LNCS 1378, pp. 20–34, `doi:10.1007/BFb0053539`), §5, printed p. 13 / PDF p. 15 (**28.0 yr**).  
**Exact Conjecture (p. 13 / PDF p. 15; labels `(F1)`–`(F5)` added, unlabeled in original):**
> *"To our mind, the most important omission is a complete proof system for failures semantics [4] over BCCS with prefix iteration. We conjecture that a complete axiomatization for the failure preorder can be obtained by adding the laws*
> $$\begin{aligned}
> a.(x + y) &\le a.x + a.(y + z) && \text{(F1)} \\
> a.a^*(x + y) &\le a.a^* x + a.a^*(y + z) && \text{(F2)} \\
> a.a^* x &\le a^* a.(x + y) && \text{(F3)} \\
> a^*(x + y + a.(y + z)) &\le a^*(x + a.(y + z)) + y && \text{(F4)} \\
> a^* x &\le a^*(x + a.y) && \text{(F5)}
> \end{aligned}$$
> *to those for bisimulation equivalence (cf. Table 2), and we are currently working on the details of such a proof."*

**Outcome:** **DISPROVED (even strengthened to include all of $\mathcal{E}_R$!).** We exhibit a **3-element** ordered commutative idempotent monoid $M_3 = \{0, 1, 2\}$ with operations $a., a^*$ (for every $a \in \mathrm{Act}$) satisfying **all** axioms of $\mathcal{F} \cup \{\mathrm{F1}\text{–}\mathrm{F5}\}$ — and in fact also **all** axioms $\mathrm{RS1}, \mathrm{RS2}, \mathrm{R1}, \mathrm{R2}, \mathrm{R3}$ of the ready-preorder system $\mathcal{E}_R$ — yet **refuting**:
1. For **every** non-empty alphabet $\mathrm{Act}$ (including $|\mathrm{Act}| = 1$), the **closed** failure-preorder-sound inequality
   $$a^* \mathbf{1} + a.a^* \mathbf{0} \;\sqsubseteq_F\; a^*(\mathbf{1} + a.\mathbf{0}),$$
   and
2. For **every** alphabet $\mathrm{Act}$ with $|\mathrm{Act}| \ge 2$, even the **$\mathbf{1}$-free closed** failure-preorder-sound inequality
   $$a^*(b.\mathbf{0}) + a.a^* \mathbf{0} \;\sqsubseteq_F\; a^*(b.\mathbf{0} + a.\mathbf{0}) \qquad (b \in \mathrm{Act} \setminus \{a\}).$$

Both are instances of the general failure-preorder-sound law $a^* x + a.a^* y \le a^*(x + a.y)$.

---

## 1. Preliminaries (from `BRICS-RS-98-49`, §§2–4)

Let $\mathrm{Act}$ be any non-empty set of actions, and let $\mathrm{Lab} := \mathrm{Act} \cup \{\checkmark\}$. The language $\mathrm{BCCS}^{p*}$ has grammar
$$P ::= \mathbf{0} \mid \mathbf{1} \mid a.P \mid P + P \mid a^* P \qquad (a \in \mathrm{Act}).$$
The operational semantics (Table 1, p. 5) is given by:
- $a.P \xrightarrow{a} P$, $\quad \mathbf{1} \xrightarrow{\checkmark} \mathbf{0}$,
- $P \xrightarrow{\xi} P' \implies P + Q \xrightarrow{\xi} P'$ and $Q + P \xrightarrow{\xi} P'$ ($\xi \in \mathrm{Lab}$),
- $a^* P \xrightarrow{a} a^* P$, and $P \xrightarrow{\xi} P' \implies a^* P \xrightarrow{\xi} P'$ ($\xi \in \mathrm{Lab}$).

For a state $s$, $\mathrm{initials}(s) := \{\ell \in \mathrm{Lab} : \exists s'\, s \xrightarrow{\ell} s'\}$. (`BRICS-RS-98-49` defers the formal definition of failures to [4], while defining $\mathrm{readies}(s)$ over $\varsigma \in \mathrm{Lab}^*, X \subseteq \mathrm{Lab}$ in Defn. 2.2, p. 4; the direction of `(F1)`–`(F5)` fixes direct inclusion.) The **failures** of $s$ are
$$\mathrm{failures}(s) := \{(\varsigma, X) : \varsigma \in \mathrm{Lab}^*,\; X \subseteq \mathrm{Lab},\; \exists s'\,(s \xrightarrow{\varsigma} s' \text{ and } X \cap \mathrm{initials}(s') = \emptyset)\},$$
and the **failure preorder** is defined by $P \sqsubseteq_F Q \iff \mathrm{failures}(P) \subseteq \mathrm{failures}(Q)$. (Lemma 1 below holds equally under all four combinations of $\varsigma \in \mathrm{Lab}^*$ vs. $\mathrm{Act}^*$ and $X \subseteq \mathrm{Lab}$ vs. $X \subseteq \mathrm{Act}$, as well as for finite refusal sets.)

The bisimulation axiom system $\mathcal{F}$ (Table 2, p. 6) consists of:
- **(A1)** $x + y = y + x$, $\quad$ **(A2)** $(x + y) + z = x + (y + z)$, $\quad$ **(A3)** $x + x = x$, $\quad$ **(A4)** $x + \mathbf{0} = x$,
- **(PA1)** $a.(a^* x) + x = a^* x$, $\quad$ **(PA2)** $a^*(a^* x) = a^* x$ $\qquad (a \in \mathrm{Act})$.

The ready-preorder system $\mathcal{E}_R$ (pp. 7, 9) additionally includes:
- **(RS1)** $a.x \le a.x + a.y$, $\quad$ **(RS2)** $a^* x \le a^*(x + a.y)$ (identical to **(F5)**),
- **(R1)** $a.(b.x + b.y + v) \le a.(b.x + v) + a.(b.y + w)$,
- **(R2)** $a.a^*(b.x + b.y + v) \le a.a^*(b.x + v) + a.a^*(b.y + w)$,
- **(R3)** $a^*(b.x + b.y + v + a.(b.y + w)) = a^*(b.x + v + a.(b.y + w)) + b.y$.

Derivability $\mathcal{T} \vdash P \le Q$ uses the rules of inequational logic: reflexivity, transitivity, antisymmetry (for $=$), substitutivity, and monotonicity/congruence with respect to $+$, $a.$, and $a^*$.

---

## 2. Soundness of the Separating Inequalities

**Lemma 1.** For all closed terms $P, Q \in \mathrm{BCCS}^{p*}$ and every $a \in \mathrm{Act}$,
$$a^* P + a.a^* Q \;\sqsubseteq_F\; a^*(P + a.Q).$$

*Proof.* Set $L := a^* P + a.a^* Q$ and $R := a^*(P + a.Q)$. Let $(\varsigma, X) \in \mathrm{failures}(L)$, witnessed by $L \xrightarrow{\varsigma} s$ with $X \cap \mathrm{initials}(s) = \emptyset$. We find a state $t$ with $R \xrightarrow{\varsigma} t$ and $\mathrm{initials}(t) \subseteq \mathrm{initials}(s)$ (which implies $X \cap \mathrm{initials}(t) = \emptyset$, so $(\varsigma, X) \in \mathrm{failures}(R)$):
1. **$\varsigma = \varepsilon$:** Then $s = L$, with $\mathrm{initials}(L) = \{a\} \cup \mathrm{initials}(P) = \mathrm{initials}(R)$. Take $t = R$.
2. **$\varsigma = a^k$ ($k \ge 1$) staying in the $a^* P$ branch:** Then $s = a^* P$, with $\mathrm{initials}(s) = \{a\} \cup \mathrm{initials}(P) = \mathrm{initials}(R)$. Take $t = R$ (since $R \xrightarrow{a^k} R$ via the $a^*$-loop).
3. **$\varsigma = a^k \varsigma'$ ($k \ge 0$, $|\varsigma'| \ge 1$) leaving $a^* P$ into $P$:** Then $P \xrightarrow{\varsigma'} s$. Since $R \xrightarrow{a^k} R \xrightarrow{\varsigma'} s$ (via the $P$ summand of $P + a.Q$), take $t = s$.
4. **$\varsigma = a^k$ ($k \ge 1$) entering $a.a^* Q$ and remaining in $a^* Q$:** Then $s = a^* Q$, with $\mathrm{initials}(s) = \{a\} \cup \mathrm{initials}(Q) \supseteq \mathrm{initials}(Q)$. In $R$, execute $k - 1$ loops $R \xrightarrow{a^{k-1}} R$ followed by $R \xrightarrow{a} Q$ (via the $a.Q$ summand of $P + a.Q$). Take $t = Q$; then $\mathrm{initials}(t) = \mathrm{initials}(Q) \subseteq \mathrm{initials}(s)$.
5. **$\varsigma = a^k \varsigma'$ ($k \ge 1$, $|\varsigma'| \ge 1$) entering $a.a^* Q$ and leaving $a^* Q$ into $Q$:** Then $Q \xrightarrow{\varsigma'} s$. In $R$, execute $R \xrightarrow{a^{k-1}} R \xrightarrow{a} Q \xrightarrow{\varsigma'} s$, and take $t = s$.

(Note: in cases 3 and 5, $\varsigma'$ may contain $\checkmark$ — in particular, $\varsigma = \checkmark$ falls under case 3 with $k = 0$ and $\varsigma' = \checkmark$, where $P \xrightarrow{\checkmark} \mathbf{0}$ yields $R \xrightarrow{\checkmark} \mathbf{0}$ — and the exact same matching transition exists in $R$; since $\mathrm{initials}(t) \subseteq \mathrm{initials}(s)$ holds over all of $\mathrm{Lab}$, the argument works equally for $\varsigma \in \mathrm{Lab}^*$ or $\mathrm{Act}^*$ and $X \subseteq \mathrm{Lab}$ or $\mathrm{Act}$.) Thus $\mathrm{failures}(L) \subseteq \mathrm{failures}(R)$, i.e., $L \sqsubseteq_F R$. $\square$

In particular, setting $(P, Q) = (\mathbf{1}, \mathbf{0})$ yields **$a^* \mathbf{1} + a.a^* \mathbf{0} \sqsubseteq_F a^*(\mathbf{1} + a.\mathbf{0})$** (valid for every non-empty $\mathrm{Act}$), and setting $(P, Q) = (b.\mathbf{0}, \mathbf{0})$ yields the $\mathbf{1}$-free instance **$a^*(b.\mathbf{0}) + a.a^* \mathbf{0} \sqsubseteq_F a^*(b.\mathbf{0} + a.\mathbf{0})$** (valid for every $|\mathrm{Act}| \ge 2$ with $b \neq a$).

---

## 3. The 3-Element Separating Algebra $M_3$

Fix an arbitrary action $a \in \mathrm{Act}$. Define the 3-element poset $(M_3, \le)$ with carrier $M_3 := \{0, 1, 2\}$ and partial order generated by
$$0 < 1, \qquad 2 < 1$$
($0$ and $2$ are incomparable; $1$ is the top element). Explicitly, $x \le y \iff (x = y \text{ or } y = 1)$.

Define the constants and operations on $M_3$:
- **Constants:** $\mathbf{0}_{M_3} := 0$, $\quad \mathbf{1}_{M_3} := 2$.
- **Choice $+_{M_3}$:** defined by the explicit Cayley table below — equivalently, the binary join of the **auxiliary** linear order $0 \prec 2 \prec 1$ (note that $+_{M_3}$ is **not** the join of $\le$, since $0 \not\le 2$ and $0 + 2 = 2 \neq 1 = 0 \vee_{\le} 2$):

  | $+$ | $0$ | $1$ | $2$ |
  |---|---|---|---|
  | $0$ | $0$ | $1$ | $2$ |
  | $1$ | $1$ | $1$ | $1$ |
  | $2$ | $2$ | $1$ | $2$ |

- **Prefix and prefix iteration for $a$:**
  $$f_a(0) = 0, \quad f_a(1) = 1, \quad f_a(2) = 0; \qquad s_a(0) = 1, \quad s_a(1) = 1, \quad s_a(2) = 2.$$
- **Prefix and prefix iteration for every $b \in \mathrm{Act} \setminus \{a\}$:**
  $$f_b(0) = 2, \quad f_b(1) = 1, \quad f_b(2) = 2; \qquad s_b(0) = 2, \quad s_b(1) = 1, \quad s_b(2) = 2.$$

### 3.1 Verification of Soundness of Inequational Logic and All Axioms
1. **Partial order, (A1)–(A4), and monotonicity (congruence):** Clearly $\le$ is reflexive, antisymmetric, and transitive (with top $1$ and $0, 2$ incomparable). Since $+$ is the binary join of the auxiliary linear order $0 \prec 2 \prec 1$ with least element $0$, it is immediately commutative (**A1**), associative (**A2**), idempotent (**A3**), and has $0 = \mathbf{0}_{M_3}$ as identity (**A4**). Notice also that $1$ is absorbing for $+$ ($1 + z = z + 1 = 1$ for all $z \in M_3$), so for any $u, v \in M_3$, $u + v = 1 \iff (u = 1 \text{ or } v = 1)$, and both $\{0, 1\} + \{0, 1\} \subseteq \{0, 1\}$ and $\{1, 2\} + M_3 \subseteq \{1, 2\}$. For monotonicity of $+$ with respect to $\le$, suppose $x \le y$: if $x = y$, then $x + z = y + z$ and $z + x = z + y$ trivially; if $x < y$, then $y = 1$, so $x + z \le 1 = y + z$ and $z + x \le 1 = z + y$ because $1$ is both $+$-absorbing and the top of $(M_3, \le)$. For $f_a, s_a, f_b, s_b$, monotonicity w.r.t. $\le$ requires only $g(0) \le g(1)$ and $g(2) \le g(1)$, which hold immediately because $g(1) = 1$ is the top element for all four functions.
2. **Bisimulation axioms (PA1) and (PA2):**
   - For $a$: $f_a(s_a(0)) + 0 = f_a(1) = 1 = s_a(0)$; $f_a(s_a(1)) + 1 = 1 = s_a(1)$; $f_a(s_a(2)) + 2 = f_a(2) + 2 = 0 + 2 = 2 = s_a(2)$. Also $s_a(s_a(x)) = s_a(x)$ since $s_a(1) = 1$ and $s_a(2) = 2$.
   - For $b \neq a$: $f_b(s_b(0)) + 0 = f_b(2) + 0 = 2 = s_b(0)$; $f_b(s_b(1)) + 1 = 1 = s_b(1)$; $f_b(s_b(2)) + 2 = 2 = s_b(2)$. Also $s_b = f_b$ is idempotent ($s_b(1) = 1, s_b(2) = 2$), so $s_b(s_b(x)) = s_b(x)$.
3. **Conjectured failure axioms (F1)–(F5) for $a$:**
   - **(F1) $f_a(x + y) \le f_a(x) + f_a(y + z)$:** Since $\mathrm{im}(f_a) = \{0, 1\}$ is closed under $+$, both sides lie in $\{0, 1\}$ (never $2$). If LHS $= 0$, then $0 \le$ RHS holds because $0 \le 0$ and $0 \le 1$. If LHS $= 1$, then $x + y = 1$, so either $x = 1$ (giving $f_a(x) = 1$) or $y = 1$ (giving $y + z = 1$ and $f_a(y + z) = 1$); in both cases RHS $= 1$.
   - **(F2) $f_a(s_a(x + y)) \le f_a(s_a(x)) + f_a(s_a(y + z))$:** Observe $f_a(s_a(0)) = f_a(s_a(1)) = 1$ and $f_a(s_a(2)) = 0$, so $f_a(s_a(u)) = 1 \iff u \neq 2$ and $\mathrm{im}(f_a \circ s_a) = \{0, 1\}$. Since $\{0, 1\}$ is closed under $+$, both sides lie in $\{0, 1\}$ (never $2$). If LHS $= 0$, then $0 \le$ RHS (as $0 \le 0, 1$). If LHS $= 1$, then $x + y \neq 2$, so either $x \neq 2$ (giving $f_a(s_a(x)) = 1$) or $x = 2$, which forces $y = 1$ (since $2 + 0 = 2 + 2 = 2$), giving $y + z = 1 \neq 2$ and $f_a(s_a(y + z)) = 1$; in both cases RHS $= 1$.
   - **(F3) $f_a(s_a(x)) \le s_a(f_a(x + y))$:** Since $f_a(u) \in \{0, 1\}$ and $s_a(0) = s_a(1) = 1$, the RHS is identically $1$ (the top element).
   - **(F4) $s_a(x + y + f_a(y + z)) \le s_a(x + f_a(y + z)) + y$:** Note $\mathrm{im}(s_a) = \{1, 2\}$ with $s_a(u) = 2 \iff u = 2$, and $\{1, 2\} + M_3 \subseteq \{1, 2\}$, so RHS $\in \{1, 2\}$ (never $0$). If RHS $= 1$, the inequality holds trivially. Otherwise RHS $= 2$, which forces $s_a(x + f_a(y + z)) = 2$ (hence $x + f_a(y + z) = 2$) and $y \in \{0, 2\}$. Then $x + y + f_a(y + z) = 2 + y = 2$, so LHS $= s_a(2) = 2 =$ RHS.
   - **(F5) $s_a(x) \le s_a(x + f_a(y))$:** Both sides lie in $\mathrm{im}(s_a) = \{1, 2\}$ (never $0$). If RHS $= 1$, trivial. If RHS $= 2$, then $x + f_a(y) = 2$; since $f_a(y) \in \{0, 1\}$, this forces $f_a(y) = 0$ and $x = 2$, so LHS $= s_a(2) = 2 =$ RHS.
4. **Conjectured failure axioms (F1)–(F5) for $b \neq a$:** Note $f_b(u) = s_b(u) = 1$ iff $u = 1$, and $2$ otherwise, with $\mathrm{im}(f_b) = \mathrm{im}(s_b) = \{1, 2\}$ and $\{1, 2\} + M_3 \subseteq \{1, 2\}$ (so in every case below, RHS $\in \{1, 2\}$, never $0$, and hence $2 \le$ RHS holds unconditionally):
   - **(F1) & (F2):** Both reduce to $f_b(x + y) \le f_b(x) + f_b(y + z)$. If $x + y = 1$, then $x = 1$ or $y = 1$, so RHS $= 1$; if $x + y \neq 1$, then LHS $= 2 \le$ RHS.
   - **(F3):** Reduces to $f_b(x) \le f_b(f_b(x + y)) = f_b(x + y)$. If $x = 1$, then $x + y = 1$ so RHS $= 1$; otherwise LHS $= 2 \le$ RHS.
   - **(F4):** Reduces to $f_b(x + y + f_b(y + z)) \le f_b(x + f_b(y + z)) + y$. Since RHS $\in \{1, 2\}$, if RHS $= 1$ this is trivial. Else RHS $= 2$, forcing $y \in \{0, 2\}$ and $f_b(x + f_b(y + z)) = 2$ (hence $x + f_b(y + z) \neq 1$, so $x \in \{0, 2\}$ and $f_b(y + z) = 2$), whence $x + y + f_b(y + z) = 2 \neq 1$ and LHS $= f_b(2) = 2 =$ RHS.
   - **(F5):** Reduces to $f_b(x) \le f_b(x + f_b(y))$. If $x = 1$, then $x + f_b(y) = 1$ so RHS $= 1$; otherwise LHS $= 2 \le$ RHS.
5. **Bonus: All of $\mathcal{E}_R$ ($\mathrm{RS1}, \mathrm{RS2}, \mathrm{R1}, \mathrm{R2}, \mathrm{R3}$) also hold in $M_3$** for all $(a', b') \in \mathrm{Act}^2$ and all $x, y, v, w \in M_3$. Because $f_b = s_b = (2, 1, 2)$ is identical for every $b \in \mathrm{Act} \setminus \{a\}$, checking $(a', b') \in \{a, b\}^2$ (for a single $b \neq a$, or $(a, a)$ alone when $|\mathrm{Act}| = 1$) covers all $\mathrm{Act}$ (including $|\mathrm{Act}| \ge 3$ and infinite $\mathrm{Act}$):
   - **(RS1) $f_{a'}(x) \le f_{a'}(x) + f_{a'}(y)$:** Both $\mathrm{im}(f_a) = \{0, 1\}$ and $\mathrm{im}(f_b) = \{1, 2\}$ are chains under $\le$ ($0 < 1$ and $2 < 1$) on which $+$ coincides with the $\le$-join, so $f_{a'}(x) \le f_{a'}(x) + f_{a'}(y)$ holds directly (even though $x \le x + y$ fails on $M_3$ at $(0, 2)$).
   - **(RS2):** Identical to **(F5)**.
   - **(R1) $f_{a'}(f_{b'}(x) + f_{b'}(y) + v) \le f_{a'}(f_{b'}(x) + v) + f_{a'}(f_{b'}(y) + w)$:** Write $\mathrm{im}(f_{a'}) = \{c_{a'}, 1\}$ ($c_a = 0, c_b = 2$); this set is $+$-closed with $c_{a'} < 1$, and $f_{a'}(u) = 1 \iff u = 1$. If LHS $= c_{a'}$, then $c_{a'} \le$ RHS. If LHS $= 1$, then $f_{b'}(x) + f_{b'}(y) + v = 1$, so $1 \in \{f_{b'}(x), f_{b'}(y), v\}$, forcing either $f_{b'}(x) + v = 1$ or $f_{b'}(y) + w = 1$, and hence RHS $= 1$.
   - **(R2) $f_{a'}(s_{a'}(f_{b'}(x) + f_{b'}(y) + v)) \le f_{a'}(s_{a'}(f_{b'}(x) + v)) + f_{a'}(s_{a'}(f_{b'}(y) + w))$:** For $a' = b \neq a$, $f_b \circ s_b = f_b$, reducing to **(R1)**. For $a' = a$, both sides lie in $\mathrm{im}(f_a) = \{0, 1\}$ and $f_a(s_a(u)) = 0 \iff u = 2$. If RHS $= 0$, then $f_{b'}(x) + v = 2$ and $f_{b'}(y) + w = 2$, so $f_{b'}(y) \in \{0, 2\}$ and hence $f_{b'}(x) + f_{b'}(y) + v = 2 + f_{b'}(y) = 2$, giving LHS $= 0$.
   - **(R3) $s_{a'}(f_{b'}(x) + f_{b'}(y) + v + f_{a'}(f_{b'}(y) + w)) = s_{a'}(f_{b'}(x) + v + f_{a'}(f_{b'}(y) + w)) + f_{b'}(y)$:** Let $t := f_{b'}(x) + v + f_{a'}(f_{b'}(y) + w)$; both sides lie in $\{1, 2\}$ (as $\mathrm{im}(s_{a'}) = \{1, 2\}$ and $\{1, 2\} + M_3 \subseteq \{1, 2\}$). For $a' = b \neq a$, $s_b(u) = 1 \iff u = 1$, so LHS $= s_b(t + f_{b'}(y)) = 1 \iff (t = 1 \text{ or } f_{b'}(y) = 1) \iff s_b(t) + f_{b'}(y) = 1 =$ RHS (whence LHS $=$ RHS). For $a' = a$, $s_a(u) = 2 \iff u = 2$, so RHS $= s_a(t) + f_{b'}(y) = 2 \iff (t = 2 \text{ and } f_{b'}(y) \in \{0, 2\})$, while LHS $= s_a(t + f_{b'}(y)) = 2 \iff t + f_{b'}(y) = 2$. Clearly ($t = 2, f_{b'}(y) \in \{0, 2\}$) implies $t + f_{b'}(y) = 2$; conversely, if $t + f_{b'}(y) = 2$, then $f_{b'}(y) \in \{0, 2\}$ and $t \in \{0, 2\}$, and we cannot have $t = 0$ (else $f_{b'}(y) = 2$, forcing $b' \neq a$ since $\mathrm{im}(f_a) = \{0, 1\}$, whence $f_{b'}(x) \in \{1, 2\}$ and $t \in \{1, 2\}$), so $t = 2$. Thus LHS $=$ RHS.
   All of **(RS1)–(R3)** are also confirmed exhaustively in [`verify.py`](verify.py).

### 3.2 Refutation of the Sound Failure-Preorder Inequalities
By soundness of inequational logic, every inequality provable from $\mathcal{F} \cup \{\mathrm{F1}\text{–}\mathrm{F5}\}$ (and even from $\mathcal{E}_R \cup \{\mathrm{F1}\text{–}\mathrm{F5}\}$) holds in $M_3$. Yet in $M_3$:
- **For every non-empty $\mathrm{Act}$ (including $|\mathrm{Act}| = 1$):**
  $$(a^* \mathbf{1} + a.a^* \mathbf{0})_{M_3} \;=\; s_a(2) + f_a(s_a(0)) \;=\; 2 + f_a(1) \;=\; 2 + 1 \;=\; 1,$$
  $$(a^*(\mathbf{1} + a.\mathbf{0}))_{M_3} \;=\; s_a(2 + f_a(0)) \;=\; s_a(2 + 0) \;=\; s_a(2) \;=\; 2.$$
  Since $1 \not\le 2$ in $M_3$, we have $\mathcal{E}_R \cup \{\mathrm{F1}\text{–}\mathrm{F5}\} \not\vdash a^* \mathbf{1} + a.a^* \mathbf{0} \le a^*(\mathbf{1} + a.\mathbf{0})$.
- **For every $\mathrm{Act}$ with $|\mathrm{Act}| \ge 2$ and $b \in \mathrm{Act} \setminus \{a\}$ ($\mathbf{1}$-free):**
  Since $(b.\mathbf{0})_{M_3} = f_b(0) = 2 = \mathbf{1}_{M_3}$, the identical calculation yields
  $$(a^*(b.\mathbf{0}) + a.a^* \mathbf{0})_{M_3} \;=\; 1 \;\not\le\; 2 \;=\; (a^*(b.\mathbf{0} + a.\mathbf{0}))_{M_3},$$
  so $\mathcal{E}_R \cup \{\mathrm{F1}\text{–}\mathrm{F5}\} \not\vdash a^*(b.\mathbf{0}) + a.a^* \mathbf{0} \le a^*(b.\mathbf{0} + a.\mathbf{0})$.

Together with Lemma 1, this **disproves** the conjecture of `BRICS-RS-98-49` (§5, p. 13 / PDF p. 15) for **every** non-empty alphabet $\mathrm{Act}$ (and even on the $\mathbf{1}$-free fragment whenever $|\mathrm{Act}| \ge 2$, and even if all axioms of $\mathcal{E}_R$ are included alongside $\mathcal{F} \cup \{\mathrm{F1}\text{–}\mathrm{F5}\}$). $\blacksquare$

---

## 4. Verification

[`verify.py`](verify.py) (pure Python stdlib, zero floats, zero banned operators, AST-self-audited) exhaustively verifies:
1. All poset, monoid (**A1–A4**), and monotonicity/congruence axioms on $M_3$ for $+$, $f_a, s_a, f_b, s_b$.
2. **PA1**, **PA2**, **F1–F5**, **RS1**, **RS2**, **R1**, **R2**, **R3** (equality!) for all action combinations in $\{a, b\}$ and all variable assignments in $M_3$.
3. Failure of both $a^* \mathbf{1} + a.a^* \mathbf{0} \le a^*(\mathbf{1} + a.\mathbf{0})$ and $a^*(b.\mathbf{0}) + a.a^* \mathbf{0} \le a^*(b.\mathbf{0} + a.\mathbf{0})$ in $M_3$ ($1 \not\le 2$).
4. Exact finite-automaton failure-preorder soundness checks across all four combinations of trace alphabet ($\mathrm{Lab}^*$ vs. $\mathrm{Act}^*$) and refusal alphabet ($\mathcal{P}(\mathrm{Lab})$ vs. $\mathcal{P}(\mathrm{Act})$) for **F1–F5** (note **RS2** = **F5**), **RS1** (over `pool[:7]`$^3$), **R1**, **R2**, **R3** (checked as exact mutual inclusion, over `pool[:4]`$^4$ and $b' \in \{a, b\}$), Lemma 1 ($a^* P + a.a^* Q \sqsubseteq_F a^*(P + a.Q)$, over `pool`$^2$), and strict inclusion (forward holds, reverse fails) of both closed counterexample inequalities over closed $\mathrm{BCCS}^{p*}$ terms in $\{a, b, c\}$, together with an exact readiness-preorder check (per `BRICS-RS-98-49` Defn. 2.2: $\mathrm{Lab}^*$ traces and $\mathrm{Lab}$ ready sets) confirming both closed counterexamples are incomparable under $\sqsubseteq_R$ (hence neither is ready-sound or bisimilar), and a sanity check that $a.\mathbf{1} \not\sqsubseteq_F a.\mathbf{0}$ under $(\mathrm{Lab}^*, \mathcal{P}(\mathrm{Lab}))$.

---

## 5. Non-Claims

- **$\mathbf{1}$-free fragment for $|\mathrm{Act}| = 1$:** Not settled by $M_3$ (the $0$-generated $\{a\}$-subalgebra of $M_3$ is $\{0, 1\}$, missing $2$) and not claimed.
- **Failure equivalence and alternative complete axiomatizations:** We do not claim whether $\mathcal{F} \cup \{\mathrm{F1}\text{–}\mathrm{F5}\}$ extended with $a^* x + a.a^* y \le a^*(x + a.y)$ (or any other finite set of axioms) is complete for $\sqsubseteq_F$ or failure equivalence $\simeq_F$, nor whether $\mathcal{F} \cup \{\mathrm{F1}\text{–}\mathrm{F5}\}$ fails to prove a valid failure *equivalence* (both witnesses are strict inequalities).
- **Finer decorated-trace semantics:** Lemma 1 is not claimed to hold for readiness ($\sqsubseteq_R$) or failure-trace ($\sqsubseteq_{FT}$) preorders (both witnesses fail $\sqsubseteq_R$).
- **Reverse-inclusion (CSP refinement) preorder:** Not addressed; `(F1)`–`(F5)` are stated for direct inclusion $\mathrm{failures}(P) \subseteq \mathrm{failures}(Q)$.
- **Verification scope:** This is a written proof backed by exact finite-model and finite-state computational checks (not mechanized in a proof assistant and not externally peer-reviewed).
