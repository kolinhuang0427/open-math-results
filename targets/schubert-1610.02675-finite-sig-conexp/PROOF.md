# Fixed Finite Signature $\Sigma_1$ Is $\mathrm{co}\text{-}\mathrm{NEXPTIME}$-Complete

Resolution of the §7 question following Corollary 6.11 (p. 24) in Schubert, Urzyczyn, and Zdanowski, *"On the Mints Hierarchy in First-Order Intuitionistic Logic"*, *LMCS* 12(4:11)2016 (`doi:10.2168/LMCS-12(4:11)2016`, `arXiv:1610.02675v3`).

---

## 1. Preliminaries and Context

We work in the $(\forall, \to)$ fragment of first-order intuitionistic (equivalently minimal) logic, with natural-deduction rules `(Ax)`, `(→I)`, `(→E)`, `(∀I)`, `(∀E)` as in Figure 1 (p. 4) of the paper, and formulas taken up to $\alpha$-conversion. By §2.2 (p. 6) and Lemma 6.6 (p. 22):
- Every $\Sigma_1$ formula has the form $\tau_1 \to \tau_2 \to \dots \to \tau_s \to a$, where each $\tau_i \in \Pi_1$ and $a$ is an atom.
- Every $\Pi_1$ formula has the form $\forall \vec{y}_1(\sigma_1 \to \forall \vec{y}_2(\sigma_2 \to \dots \to \forall \vec{y}_k(\sigma_k \to \forall \vec{y}_{k+1}.\,b)\dots))$, where each $\sigma_j \in \Sigma_1$ (hence $\sigma_j = \tau_{j1} \to \dots \to \tau_{jr_j} \to a_j$ with $\tau_{ji} \in \Pi_1$ and $a_j$ atomic), $b$ is an atom, and any $\vec{y}_j$ (including the trailing $\vec{y}_{k+1}$) may be empty.
- By Lemma 6.6 (extended trivially for possibly nonempty trailing $\vec{y}_{k+1}$), a $\Sigma_1$ judgment $\Gamma \vdash a$ (with $\Gamma \subseteq \Pi_1$ and $a$ atomic) is derivable iff it has a long normal proof (lnf) of the form
  $$
  N = X \vec{x}_1 (\lambda Y_{11} \dots Y_{1r_1}. N_1) \cdots \vec{x}_k (\lambda Y_{k1} \dots Y_{kr_k}. N_k) \vec{x}_{k+1}
  $$
  where $X : \forall \vec{y}_1(\sigma_1 \to \dots \to \forall \vec{y}_k(\sigma_k \to \forall \vec{y}_{k+1}.\,b)\dots) \in \Gamma$, the simultaneous substitution $S := [\vec{y}_1 := \vec{x}_1, \dots, \vec{y}_k := \vec{x}_k, \vec{y}_{k+1} := \vec{x}_{k+1}]$ satisfies $b[S] = a$, and for each $j \in \{1, \dots, k\}$ we have $\Gamma, Y_{j1} : \tau_{j1}[S], \dots, Y_{jr_j} : \tau_{jr_j}[S] \vdash N_j : a_j[S]$. (When $k = 0$, $N = X \vec{x}_1$ and $b[\vec{y}_1 := \vec{x}_1] = a$.)
- Note that the paper's definition of $\Sigma_1$ (§2.2, Lemma 5.4, Lemma 6.9, Corollary 6.11) permits free object variables; indeed, Theorem 6.5 (pp. 19, 21) encodes branching puzzles into monadic $\Sigma_1$ formulas with two free variables $x_0, x_1$ and unary/nullary predicates, and proves:
  - **Theorem 6.5 (p. 21):** *The decision problem for monadic $\Sigma_1$ is $\mathrm{co}\text{-}\mathrm{NEXPTIME}$-hard.*
  - **Corollary 6.11 (p. 24):** *The decision problem for $\Sigma_1$ formulas of any fixed finite signature is in the class $\mathrm{co}\text{-}\mathrm{NEXPTIME}$.*

---

## 2. Main Result: $\mathrm{co}\text{-}\mathrm{NEXPTIME}$-Completeness for One Binary Predicate

### Theorem 1
Let $\Sigma = \{Q\}$ be the fixed finite signature consisting of a single binary predicate symbol $Q$ (no function symbols, no constants, no other predicates). The derivability problem for $\Sigma_1$ formulas of the $(\forall, \to)$ fragment over $\Sigma$ is $\mathrm{co}\text{-}\mathrm{NEXPTIME}$-complete. Consequently, Corollary 6.11 cannot be improved to $\mathrm{PSPACE}$ unless $\mathrm{PSPACE} = \mathrm{co}\text{-}\mathrm{NEXPTIME}$.

**Proof.** Membership in $\mathrm{co}\text{-}\mathrm{NEXPTIME}$ is immediate from Corollary 6.11. For $\mathrm{co}\text{-}\mathrm{NEXPTIME}$-hardness, we give a polynomial-time many-one reduction $T$ from monadic $\Sigma_1$ (unary and nullary predicates) to $\Sigma_1$ over $\{Q\}$, and apply Theorem 6.5.

Let $\varphi$ be any $\Sigma_1$ formula whose predicate symbols are among distinct unary predicates $P_1, \dots, P_m$ and distinct nullary predicates $R_1, \dots, R_\ell$ (with $m + \ell \ge 1$). Let $V := \mathrm{FV}(\varphi)$.
1. Choose $m + \ell$ pairwise distinct fresh object variables $C := \{c_1, \dots, c_{m+\ell}\}$ not occurring (free or bound) anywhere in $\varphi$.
2. Fix a distinguished variable $v_0$: if $V \ne \emptyset$, pick any $v_0 \in V$; if $V = \emptyset$, pick a fresh variable $v_0 \notin C$ not occurring in $\varphi$.
3. By $\alpha$-conversion, assume no bound variable of $\varphi$ belongs to $C \cup \{v_0\}$.

Define the translation $T$ on formulas built from $\{P_1, \dots, P_m, R_1, \dots, R_\ell\}$ with bound variables disjoint from $C$ by:
$$
T(P_i(t)) := Q(c_i, t) \quad (1 \le i \le m), \qquad
T(R_j) := Q(c_{m+j}, c_{m+j}) \quad (1 \le j \le \ell),
$$
$$
T(\alpha \to \beta) := T(\alpha) \to T(\beta), \qquad
T(\forall x.\,\alpha) := \forall x.\,T(\alpha).
$$
Clearly $T(\varphi)$ uses only the single binary predicate $Q$, preserves the exact implication/quantifier structure (hence $T(\varphi) \in \Sigma_1$), and is computable in polynomial time ($m + \ell \le |\varphi|$, and each variable $c_k$ has length $O(\log |\varphi|)$).

We prove $\vdash \varphi \iff \vdash T(\varphi)$. Write $\varphi = \tau_1 \to \dots \to \tau_s \to a_0$ with $\Gamma_0 := \{\tau_1, \dots, \tau_s\} \subseteq \Pi_1$ and $a_0$ atomic; by $(\to\mathrm{I})$ and invertibility of $(\to\mathrm{I})$ for $\Sigma_1$ long normal forms, it suffices to show
$$
\Gamma_0 \vdash a_0 \iff T(\Gamma_0) \vdash T(a_0).
$$

#### Direction $(\Rightarrow)$: $\Gamma_0 \vdash a_0 \implies T(\Gamma_0) \vdash T(a_0)$.
Let $\mathcal{S}$ be the set of all variable-substitution instances $\psi[\theta]$ where $\psi$ is a subformula of $\varphi$ and $\mathrm{Dom}(\theta) \cap C = \emptyset$, $\mathrm{Rg}(\theta) \cap C = \emptyset$ (with bound variables $\alpha$-renamed away from $C$). For any $\chi \in \mathcal{S}$ and any simultaneous substitution $S$ with $\mathrm{Dom}(S) \cap C = \emptyset$ and $\mathrm{Rg}(S) \cap C = \emptyset$ (and bound variables of $\chi$ disjoint from $C \cup \mathrm{Dom}(S) \cup \mathrm{Rg}(S)$), we immediately have $\chi[S] \in \mathcal{S}$ and $T(\chi[S]) = T(\chi)[S]$:
- for $\chi = P_i(u)$: since $c_i \notin \mathrm{Dom}(S)$, $T(P_i(u)[S]) = Q(c_i, S(u)) = Q(c_i, u)[S] = T(P_i(u))[S]$ (writing $S(u) := u$ for $u \notin \mathrm{Dom}(S)$);
- for $\chi = R_j$: $T(R_j[S]) = Q(c_{m+j}, c_{m+j}) = Q(c_{m+j}, c_{m+j})[S] = T(R_j)[S]$;
- for $\chi = \alpha \to \beta$ and $\chi = \forall z.\,\alpha$: by structural induction.

Now prove by induction on the size of an lnf $N$ that for every $\Sigma_1$ judgment $\Gamma \vdash a$ with $\Gamma \cup \{a\} \subseteq \mathcal{S}$, if $\Gamma \vdash N : a$ and $\mathrm{FV}(N) \cap C = \emptyset$, then $T(\Gamma) \vdash T(a)$. (At the root, Lemma 5.4 ensures $\mathrm{FV}(N) \subseteq V \cup \{v_0\}$, which is disjoint from $C$.)
By Lemma 6.6, $N = X \vec{x}_1 (\lambda Y_{11} \dots Y_{1r_1}. N_1) \cdots \vec{x}_k (\lambda Y_{k1} \dots Y_{kr_k}. N_k) \vec{x}_{k+1}$ for some $X : \tau = \forall \vec{y}_1(\sigma_1 \to \dots \to \forall \vec{y}_k(\sigma_k \to \forall \vec{y}_{k+1}.\,b)\dots) \in \Gamma$ (with bound variables $\vec{y}_1, \dots, \vec{y}_{k+1}$ pairwise distinct and $\alpha$-renamed disjoint from $C \cup \mathrm{FV}(\Gamma) \cup \mathrm{FV}(a) \cup \{\vec{x}_1, \dots, \vec{x}_{k+1}\}$) and $S = [\vec{y}_1 := \vec{x}_1, \dots, \vec{y}_{k+1} := \vec{x}_{k+1}]$ with $b[S] = a$. Since $\mathrm{FV}(N) \cap C = \emptyset$, we have $\mathrm{Rg}(S) \cap C = \emptyset$ and $\mathrm{Dom}(S) \cap C = \emptyset$.
- If $k = 0$, then $T(\tau) = \forall \vec{y}_1.\,T(b) \in T(\Gamma)$, so applying `(∀E)` with $\vec{x}_1$ gives $T(\Gamma) \vdash T(b)[S] = T(b[S]) = T(a)$.
- If $k \ge 1$, then for each $j \in \{1, \dots, k\}$ (with $\sigma_j = \tau_{j1} \to \dots \to \tau_{jr_j} \to a_j$), the subproof $N_j$ derives $\Gamma, \tau_{j1}[S], \dots, \tau_{jr_j}[S] \vdash a_j[S]$, which lies in $\mathcal{S}$ and has $\mathrm{FV}(N_j) \cap C = \emptyset$. By the induction hypothesis and $T(\chi[S]) = T(\chi)[S]$, we obtain $T(\Gamma), T(\tau_{j1})[S], \dots, T(\tau_{jr_j})[S] \vdash T(a_j)[S]$. Applying `(→I)` $r_j$ times gives $T(\Gamma) \vdash T(\sigma_j)[S]$. Starting from $T(\tau) \in T(\Gamma)$, applying `(∀E)` with $\vec{x}_j$ and `(→E)` with the proof of $T(\sigma_j)[S]$ for $j = 1, \dots, k$, and finally applying `(∀E)` with $\vec{x}_{k+1}$ (valid because $\mathrm{Dom}(S)$ is disjoint from $\mathrm{Rg}(S)$, so sequential instantiation agrees with simultaneous $S$) yields $T(\Gamma) \vdash T(b)[S] = T(b[S]) = T(a)$.

#### Direction $(\Leftarrow)$: $T(\Gamma_0) \vdash T(a_0) \implies \Gamma_0 \vdash a_0$.
Notice that in a proof of $T(\Gamma_0) \vdash T(a_0)$, variables from $C$ **may** be substituted for bound variables $\vec{y}_i$ (e.g., yielding $Q(c_i, c_j)$). We handle this cleanly via an erasure map $E$.

Define $\sigma(u) := v_0$ if $u \in C$, and $\sigma(u) := u$ otherwise. Let $\mathcal{S}_0$ be the set of all formulas of the form $T(\psi)[\theta]$ where $\psi$ is a subformula of $\varphi$ and $\theta$ is **any** variable substitution (whose range may include $C$) satisfying $\mathrm{Dom}(\theta) \cap C = \emptyset$ (and with bound variables of $\psi$ disjoint from $C \cup \{v_0\} \cup \mathrm{Dom}(\theta) \cup \mathrm{Rg}(\theta)$).

Every atom occurring in any $\chi = T(\psi)[\theta] \in \mathcal{S}_0$ is either:
- $Q(c_i, u)$ for some $1 \le i \le m$ and some variable $u$ (since $c_i \notin \mathrm{Dom}(\theta)$), or
- $Q(c_{m+j}, c_{m+j})$ for some $1 \le j \le \ell$ (since $c_{m+j} \notin \mathrm{Dom}(\theta)$).

Because $c_1, \dots, c_{m+\ell}$ are pairwise distinct, the first argument of every atom uniquely determines whether it belongs to $\{1, \dots, m\}$ or $\{m+1, \dots, m+\ell\}$ and recovers the unique predicate index $i$ or $j$ (even if $u = c_i$ in the first case!). Hence the erasure map $E$ on $\mathcal{S}_0$, defined inductively by
$$
E(Q(c_i, u)) := P_i(\sigma(u)) \quad (1 \le i \le m), \qquad
E(Q(c_{m+j}, c_{m+j})) := R_j \quad (1 \le j \le \ell),
$$
$$
E(\alpha \to \beta) := E(\alpha) \to E(\beta), \qquad
E(\forall x.\,\alpha) := \forall x.\,E(\alpha),
$$
is well-defined (independent of the presentation $\chi = T(\psi)[\theta]$), maps atoms to atoms, and preserves $\Sigma_1$ and $\Pi_1$. Moreover, $E(T(\chi)) = \chi$ for every subformula $\chi$ of $\varphi$ (since no variable of $\varphi$ lies in $C$, so $\sigma(u) = u$).

**Substitution Lemma.** Let $\chi \in \mathcal{S}_0$ and let $S$ be any simultaneous variable substitution (whose range may contain elements of $C$) with $\mathrm{Dom}(S) \cap (C \cup \{v_0\}) = \emptyset$. By $\alpha$-conversion, assume all bound variables of $\chi$ are disjoint from $C \cup \{v_0\} \cup \mathrm{Dom}(S) \cup \mathrm{Rg}(S)$. Define $S'$ on $\mathrm{Dom}(S)$ by $S'(y) := \sigma(S(y))$. Then $\chi[S] \in \mathcal{S}_0$ and
$$
E(\chi[S]) = E(\chi)[S'].
$$
*Proof.* Writing $\chi = T(\psi)[\theta]$ (with bound variables of $\psi$ disjoint from $C \cup \{v_0\} \cup \mathrm{Dom}(\theta) \cup \mathrm{Rg}(\theta) \cup \mathrm{Dom}(S) \cup \mathrm{Rg}(S)$), we have $\chi[S] = T(\psi)[S \circ \theta]$ where $\mathrm{Dom}(S \circ \theta) \subseteq \mathrm{Dom}(\theta) \cup \mathrm{Dom}(S)$ is disjoint from $C$, so $\chi[S] \in \mathcal{S}_0$. We check $E(\chi[S]) = E(\chi)[S']$ by induction on $\chi$:
- $\chi = Q(c_i, u)$: since $c_i \notin \mathrm{Dom}(S)$, $\chi[S] = Q(c_i, S(u))$ (with $S(u) := u$ for $u \notin \mathrm{Dom}(S)$).
  - If $u \in \mathrm{Dom}(S)$, then $u \notin C$, so $\sigma(u) = u$, giving $E(\chi)[S'] = P_i(u)[S'] = P_i(S'(u)) = P_i(\sigma(S(u))) = E(Q(c_i, S(u))) = E(\chi[S])$.
  - If $u \notin \mathrm{Dom}(S)$, then since $v_0 \notin \mathrm{Dom}(S)$ we have $\sigma(u) \in \{u, v_0\}$ and $\{u, v_0\} \cap \mathrm{Dom}(S) = \emptyset$, so $\sigma(u) \notin \mathrm{Dom}(S) = \mathrm{Dom}(S')$, giving $E(\chi)[S'] = P_i(\sigma(u))[S'] = P_i(\sigma(u)) = E(Q(c_i, u)) = E(\chi[S])$.
- $\chi = Q(c_{m+j}, c_{m+j})$: since $c_{m+j} \notin \mathrm{Dom}(S)$, $\chi[S] = \chi$, and $E(\chi[S]) = R_j = R_j[S'] = E(\chi)[S']$.
- $\chi = \alpha \to \beta$: immediate from the induction hypothesis.
- $\chi = \forall z.\,\alpha$: by assumption $z \notin C \cup \{v_0\} \cup \mathrm{Dom}(S) \cup \mathrm{Rg}(S)$. Since $\sigma(w) \in \{w, v_0\}$, we also have $z \notin \mathrm{Dom}(S') \cup \mathrm{Rg}(S')$, so no variable capture occurs on either side, and $E((\forall z.\,\alpha)[S]) = \forall z.\,E(\alpha[S]) = \forall z.\,(E(\alpha)[S']) = (\forall z.\,E(\alpha))[S'] = E(\forall z.\,\alpha)[S']$. $\square$

Also note that $\mathcal{S}_0$ is closed under taking immediate subformulas: if $\alpha \to \beta = T(\psi_1 \to \psi_2)[\theta] \in \mathcal{S}_0$, then $\alpha = T(\psi_1)[\theta]$ and $\beta = T(\psi_2)[\theta]$ lie in $\mathcal{S}_0$; if $\forall z.\,\alpha = T(\forall z'.\,\psi_1)[\theta] \in \mathcal{S}_0$, then $\alpha$-renaming $z'$ to $z \notin C \cup \{v_0\} \cup \mathrm{Dom}(\theta) \cup \mathrm{Rg}(\theta)$ yields $\alpha = T(\psi_1)[\theta] \in \mathcal{S}_0$.

Now prove by induction on the size of an lnf $M$ that for every $\Sigma_1$ judgment $\Gamma^* \vdash a^*$ with $\Gamma^* \cup \{a^*\} \subseteq \mathcal{S}_0$, if $\Gamma^* \vdash M : a^*$, then $E(\Gamma^*) \vdash E(a^*)$ (where $E(\Gamma^*) := \{E(\gamma) : \gamma \in \Gamma^*\}$ as a set, collapsing any duplicates).
By Lemma 6.6,
$$
M = X \vec{x}_1 (\lambda Y_{11} \dots Y_{1r_1}. M_1) \cdots \vec{x}_k (\lambda Y_{k1} \dots Y_{kr_k}. M_k) \vec{x}_{k+1}
$$
for some $X : \tau = \forall \vec{y}_1(\sigma_1 \to \dots \to \forall \vec{y}_k(\sigma_k \to \forall \vec{y}_{k+1}.\,b)\dots) \in \Gamma^*$. By $\alpha$-renaming the bound variables of $\tau$ (leaving $E(\tau)$ unchanged up to $\alpha$-equivalence), assume $\vec{y}_1, \dots, \vec{y}_{k+1}$ are pairwise distinct and disjoint from $C \cup \{v_0\} \cup \mathrm{FV}(\Gamma^*) \cup \mathrm{FV}(a^*) \cup \{\vec{x}_1, \dots, \vec{x}_{k+1}\}$, and assume all inner bound variables in each $\sigma_j$ are disjoint from $C \cup \{v_0\} \cup \mathrm{Dom}(S) \cup \mathrm{Rg}(S)$, where $S := [\vec{y}_1 := \vec{x}_1, \dots, \vec{y}_{k+1} := \vec{x}_{k+1}]$ satisfies $b[S] = a^*$. Let $S'(y) := \sigma(S(y))$ for $y \in \mathrm{Dom}(S)$.
- If $k = 0$, then $E(\tau) = \forall \vec{y}_1.\,E(b) \in E(\Gamma^*)$, so applying `(∀E)` with $\sigma(\vec{x}_1)$ gives $E(\Gamma^*) \vdash E(b)[S'] = E(b[S]) = E(a^*)$.
- If $k \ge 1$, then for each $j \in \{1, \dots, k\}$ (with $\sigma_j = \tau_{j1} \to \dots \to \tau_{jr_j} \to a_j$), the subproof $M_j$ derives $\Gamma^*, \tau_{j1}[S], \dots, \tau_{jr_j}[S] \vdash a_j[S]$. By subformula closure and the Substitution Lemma, all formulas in this judgment belong to $\mathcal{S}_0$. By the induction hypothesis and the Substitution Lemma,
  $$
  E(\Gamma^*), E(\tau_{j1})[S'], \dots, E(\tau_{jr_j})[S'] \vdash E(a_j)[S'].
  $$
  Applying `(→I)` $r_j$ times gives $E(\Gamma^*) \vdash E(\sigma_j)[S']$ for every $j \in \{1, \dots, k\}$. Since $E(\tau) = \forall \vec{y}_1(E(\sigma_1) \to \dots \to \forall \vec{y}_k(E(\sigma_k) \to \forall \vec{y}_{k+1}.\,E(b))\dots) \in E(\Gamma^*)$ and $\mathrm{Dom}(S') = \mathrm{Dom}(S)$ is disjoint from $\mathrm{Rg}(S')$ (as $\sigma(x) \in \{x, v_0\}$), starting from `(Ax)` on $E(\tau)$, applying `(∀E)` with $\sigma(\vec{x}_j)$ and `(→E)` with the proof of $E(\sigma_j)[S']$ sequentially for $j = 1, \dots, k$, and finally applying `(∀E)` with $\sigma(\vec{x}_{k+1})$ derives $E(\Gamma^*) \vdash E(b)[S'] = E(b[S]) = E(a^*)$.

Applying this to $\Gamma^* = T(\Gamma_0) \subseteq \mathcal{S}_0$ and $a^* = T(a_0) \in \mathcal{S}_0$, and using $E(T(\chi)) = \chi$, we conclude $\Gamma_0 \vdash a_0$.

Combining $\vdash \varphi \iff \vdash T(\varphi)$ with Theorem 6.5 (monadic $\Sigma_1$ is $\mathrm{co}\text{-}\mathrm{NEXPTIME}$-hard) shows that $\Sigma_1$ over the single binary predicate $\{Q\}$ is $\mathrm{co}\text{-}\mathrm{NEXPTIME}$-hard, and Corollary 6.11 gives membership in $\mathrm{co}\text{-}\mathrm{NEXPTIME}$. $\square$

*(Remark — general fixed arity $r \ge 0$:* The exact same encoding maps any $\Sigma_1$ formula over predicates of arity at most $r$ to a single $(r+1)$-ary predicate $Q$, sending $P_i(t_1, \dots, t_a)$ of arity $a \le r$ to $Q(c_i, t_1, \dots, t_a, c_i, \dots, c_i)$ padded with $r - a$ copies of $c_i$, using $O(|\varphi|)$ fresh free variables $c_i$. Also, in Theorem 6.5 itself, the input already contains free variables $x_0, x_1$, so one simply takes $v_0 := x_0$.)

*(Remark — refutation-soup correspondence:* The erasure map $E$ also lifts refutations directly: if $Z$ is a Lemma 6.8 refutation soup for $\Gamma_0 \vdash a_0$, then $Z_T := \{(\Gamma^* \vdash a^*) : \Gamma^* \cup \{a^*\} \subseteq \mathcal{S}_0 \text{ and } (E(\Gamma^*) \vdash E(a^*)) \in Z\}$ contains $T(\Gamma_0) \vdash T(a_0)$, contains no axiom $\Gamma^*, X:a^* \vdash a^*$ (since $E(a^*) \in E(\Gamma^*)$ cannot lie in $Z$), and answers every question $(X, S)$ induced by $\Gamma^* \vdash a^*$ using the index $j$ that answers $(X, S')$ for $E(\Gamma^*) \vdash E(a^*)$ in $Z$.)

---

## 3. Closed $\Sigma_1$ Sentences Collapse to $\mathrm{PSPACE}$

### Proposition 2 (Closed $\Sigma_1$ sentences)
For **closed** $\Sigma_1$ sentences ($\mathrm{FV}(\varphi) = \emptyset$) over any signature (even infinite), derivability in the $(\forall, \to)$ fragment of first-order intuitionistic logic is $\mathrm{PSPACE}$-complete.

**Proof.** Fix a single object variable $x_0$. For any closed $\Sigma_1$ sentence $\varphi$, Lemma 5.4 (p. 17) gives $W = \mathrm{FV}(\varphi) \cup \{x_0\} = \{x_0\}$. Define the quantifier-erasure map $\varphi^\circ$ by replacing every predicate symbol $P$ of any arity with a propositional atom $p_P$ (ignoring all object arguments) and erasing every $\forall x$. Let $\psi^*$ be the first-order formula obtained from $\psi$ by erasing every $\forall x$ and replacing every variable occurrence with $x_0$; clearly $\psi^*$ is isomorphic to $\psi^\circ$ (identifying each $P(x_0, \dots, x_0)$ with $p_P$), so $\vdash \varphi^\circ \iff \vdash \varphi^*$.
- $(\Rightarrow)$: If $\vdash \varphi$, then by Lemma 5.4 there is a derivation of $\varphi$ with all variables in $\{x_0\}$; applying $(\cdot)^\circ$ turns every `(∀E)` into a no-op (since $\alpha[x := x_0]^\circ = \alpha^\circ$) and preserves `(Ax)`, `(→I)`, `(→E)` (and by Lemma 5.5 / Lemma 6.6 no `(∀I)` appears in the $\Sigma_1$ fragment of a long normal proof; for inner `Π_1` goals $\forall x.\,\alpha$, erasing `∀x` makes `(∀I)` a no-op too), yielding $\vdash \varphi^\circ$.
- $(\Leftarrow)$: Prove by mutual structural induction that $\tau \vdash \tau^*$ for every $\tau \in \Pi_1$ and $\sigma^* \vdash \sigma$ for every $\sigma \in \Sigma_1$ (assuming all variables occurring free in $\tau, \sigma$ are $x_0$, which holds for closed $\varphi$ and all subformulas instantiated at $x_0$). Atoms are immediate (`(Ax)`); for $\tau = \forall x.\,\tau_1 \in \Pi_1$, `(∀E)` at $x_0$ gives $\tau \vdash \tau_1[x := x_0] \vdash \tau_1^* = \tau^*$; for $\tau = \sigma_1 \to \tau_1 \in \Pi_1$, combine $\sigma_1^* \vdash \sigma_1$ and $\tau_1 \vdash \tau_1^*$ via `(→E)`/`(→I)`; and for $\sigma = \tau_1 \to \sigma_1 \in \Sigma_1$, combine $\tau_1 \vdash \tau_1^*$ and $\sigma_1^* \vdash \sigma_1$ via `(→E)`/`(→I)`. In particular, $\varphi^* \vdash \varphi$ for every closed $\varphi \in \Sigma_1$, so $\vdash \varphi^\circ \implies \vdash \varphi^* \implies \vdash \varphi$.

Propositional intuitionistic $(\to)$ logic is $\mathrm{PSPACE}$-complete (Statman 1979), and the reduction is linear time (and embeds propositional $(\to)$ directly by taking $0$-ary predicates). $\square$

---

## 4. Remaining Open Scope

Theorem 1 resolves the exact question asked in §7 (p. 24) for fixed finite signatures (showing $\mathrm{co}\text{-}\mathrm{NEXPTIME}$-completeness already for $\Sigma = \{Q\}$, one binary predicate). Two stricter sub-questions remain open:
1. Whether $\Sigma_1$ restricted to a fixed finite **monadic** signature (only unary/nullary predicates, e.g. $\{P_1, P_2\}$) lies in $\mathrm{PSPACE}$ or is $\mathrm{co}\text{-}\mathrm{NEXPTIME}$-complete.
2. Whether $\Sigma_1$ restricted to both a fixed finite signature and a **bounded nonzero** number of free variables (e.g., $|\mathrm{FV}(\varphi)| \le 2$, as in Theorem 6.5's $x_0, x_1$) lies in $\mathrm{PSPACE}$ or is $\mathrm{co}\text{-}\mathrm{NEXPTIME}$-complete.
