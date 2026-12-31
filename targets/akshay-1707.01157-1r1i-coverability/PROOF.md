# Decidability of Coverability in Petri Nets with One Reset Arc and One Inhibitor Arc

## 1. Problem Statement and Main Results

In *On Petri Nets with Hierarchical Special Arcs* (*CONCUR 2017*, *LIPIcs* **85**:40, pp. 40:1–40:17, `doi:10.4230/LIPIcs.CONCUR.2017.40`; full version `arXiv:1707.01157v1`), S. Akshay, Supratik Chakraborty, Ankush Das, Vishal Jagannath, and Sai Sandeep prove that coverability is undecidable for Petri nets with $2$ reset arcs and $1$ inhibitor arc (Theorem 5.6) while reachability is undecidable already for $1$ reset arc and $1$ inhibitor arc (`arXiv:1707.01157v1`, Appendix A.4), and pose verbatim as **Problem 1** (§5.2, p. 40:12; `rhipn.tex`, lines 151–155; restated in §7 Conclusion, p. 40:15):

> *"Finally, the problem of coverability in Petri nets with 1 inhibitor arc and 1 reset arc is open.*
>
> ***Problem 1.** Is coverability in Petri nets with 1 reset arc and 1 inhibitor arc decidable ?"*

We resolve this open problem in the affirmative: **coverability is decidable for Petri nets with one reset arc and one inhibitor arc** (with no hierarchy restriction and arbitrary non-negative integer arc weights), and more generally whenever the reset arcs are hierarchical and all inhibitor arcs originate from a single place.

> **Theorem 1 (Resolution of Problem 1).** *The coverability problem is decidable for Petri nets with at most $1$ reset arc and at most $1$ inhibitor arc (and arbitrary weights in $\mathbb{N}$ on all ordinary pre- and post-arcs).*

> **Theorem 2 (Generalization to Hierarchical Resets with One Inhibited Place).** *The coverability problem is decidable for every Petri net $N = (P, T, F, M_0)$ whose inhibitor arcs all originate from a single place $p_I \in P$ and whose inhibitor-free sub-net $N_{\neg I}$ (obtained by deleting all transitions with an inhibitor arc from $p_I$) has hierarchical reset arcs ($\mathrm{HRPN}$, with no hierarchy restriction required between $p_I$ and the reset places). In particular, coverability is decidable for arbitrary-dimension Petri nets with arbitrarily many reset arcs on one place $p_R$ and arbitrarily many inhibitor arcs on one place $p_I$ (arbitrary-dimension TRVASS).*

**Position in the decidability landscape.**
- **Sharpness in the number of reset arcs:** Our proof explains the exact structural boundary between `1R1I` and `2R1I`. Even in `2R1I` (or any net with arbitrarily many reset arcs and a single inhibited place $p_I$), the set $S$ of markings on $P \setminus \{p_I\}$ from which firing an inhibitor transition at $p_I = 0$ can cover $M_{\mathrm{tgt}}$ is upward-closed and therefore has a finite minimal basis. What separates `1R1I` from `2R1I` is computability of the single-step Valk–Jantzen ideal-hit oracle in the inhibitor-free sub-net $N_{\neg I}$: for `1R1I` (and $\mathrm{HRPN}$), reachability in $N_{\neg I}$ is decidable (reducing to $1$-inhibitor / hierarchical-inhibitor Petri net reachability of Reinhardt 2008 and Bonnet 2011, 2013), whereas for `2R1I`, reachability in the $2$-reset sub-net $N_{\neg I}$ is undecidable (Dufourd–Finkel–Schnoebelen 1998; Akshay et al. 2017, Theorem 5.6).
- **Relation to reachability and boundedness:** Reachability for `1R1I` is undecidable (`arXiv:1707.01157v1`, Appendix A.4), while in dimension $2$ (only $2$ counters total), Finkel–Leroux–Sutre (*FSTTCS 2018*, *LIPIcs* **122**:31) showed that the full reachability relation of $2$-dimensional TRVASS is effectively Presburger-definable. Our Theorem 1 and Theorem 2 hold in **arbitrary dimension** (arbitrarily many places). Whether *boundedness* is decidable for arbitrary-dimension TRVASS (Finkel–Leroux–Sutre 2018, §7) is a separate problem not addressed here.

---

## 2. Preliminaries, Exact Semantics, and Classical Facts

We follow the exact definitions of Akshay–Chakraborty–Das–Jagannath–Sandeep (*CONCUR 2017*, §2–3; `prelim.tex`).

### 2.1 Petri Nets with Reset and Inhibitor Arcs

A **Petri net with reset and inhibitor arcs** is a $4$-tuple $N = (P, T, F, M_0)$ where $P$ is a finite set of places, $T$ is a finite set of transitions, $M_0 : P \to \mathbb{N}$ is the initial marking, and
$$F : (P \times T) \cup (T \times P) \to \mathbb{N} \cup \{I, R\}$$
is the flow relation satisfying $F(t, p) \in \mathbb{N}$ for all $(t, p) \in T \times P$. For each transition $t \in T$, write
$$I(t) := \{p \in P \mid F(p, t) = I\}, \qquad R(t) := \{p \in P \mid F(p, t) = R\}, \qquad O(t) := P \setminus (I(t) \cup R(t)).$$
Notice that $I(t), R(t), O(t)$ partition $P$ because $F$ is a function.

A **marking** is a vector $M \in \mathbb{N}^P$. A transition $t \in T$ is **firable** (enabled) at $M$, written $M \xrightarrow{t}$, iff:
- $M(p) = 0$ for every $p \in I(t)$, and
- $M(p) \ge F(p, t)$ for every $p \in O(t)$.

(Places $p \in R(t)$ impose no firing precondition.) Firing $t$ at $M$ yields the marking $M'$, written $M \xrightarrow{t} M'$, defined for every $p \in P$ by:
$$M'(p) = \begin{cases}
M(p) - F(p, t) + F(t, p) & \text{if } p \in O(t), \\
F(t, p) & \text{if } p \in I(t) \cup R(t).
\end{cases}$$
Note that $F(t, p) \in \mathbb{N}$ may be strictly positive even when $F(p, t) \in \{I, R\}$ (first the inhibitor verifies $M(p) = 0$ or the reset empties $p$ to $0$, and then $F(t, p)$ tokens are added to $p$). A **run** is a finite sequence $\rho = t_1 \cdots t_m \in T^*$ with $M_0 \xrightarrow{t_1} M_1 \xrightarrow{t_2} \cdots \xrightarrow{t_m} M_m$, written $M_0 \xrightarrow{\rho}_N M_m$; we write $M \xrightarrow{*}_N M'$ if there exists $\rho \in T^*$ with $M \xrightarrow{\rho}_N M'$.

The **component-wise order** on $\mathbb{N}^P$ is $M_1 \le M_2 \iff \forall p \in P,\; M_1(p) \le M_2(p)$. Given a target marking $M_{\mathrm{tgt}} \in \mathbb{N}^P$, the **coverability problem** asks whether there exists $M' \in \mathbb{N}^P$ with $M_0 \xrightarrow{*}_N M'$ and $M' \ge M_{\mathrm{tgt}}$.

A Petri net $N$ is a **`1R1I` net** if $|\{(p, t) \in P \times T : F(p, t) = R\}| \le 1$ and $|\{(p, t) \in P \times T : F(p, t) = I\}| \le 1$. (When both counts are $1$, denote the unique reset arc by $(p_R, t_R)$ and the unique inhibitor arc by $(p_I, t_I)$; note $(p_R, t_R) \neq (p_I, t_I)$ since $R \neq I$.)

More generally, let $\mathrm{HRPN}$ denote the class of Petri nets with **hierarchical reset arcs** (no inhibitor arcs, and there is a total order $\sqsubseteq$ on the set $P_R \subseteq P$ of reset places such that $F(p, t) = R$ and $q \in P_R$ with $q \sqsubseteq p$ implies $F(q, t) = R$), and let $\mathrm{HIPN}$ denote the class of Petri nets with **hierarchical inhibitor arcs** (no reset arcs, and there is a total order $\sqsubseteq$ on the set $P_I \subseteq P$ of inhibited places such that $F(p, t) = I$ and $q \in P_I$ with $q \sqsubseteq p$ implies $F(q, t) = I$). In Theorem 2, $N$ has all inhibitor arcs originating from a single place $p_I \in P$, and the inhibitor-free sub-net $N_{\neg I}$ obtained by deleting $T_I := \{t \in T \mid F(p_I, t) = I\}$ belongs to $\mathrm{HRPN}$. Every `1R1I` net trivially satisfies this hypothesis (since $|P_R| \le 1$).

### 2.2 Upward-Closed Sets, Ideals, and Established Decidability Facts

For any finite index set $D$ (such as $P$ or $P \setminus \{p_I\}$) and $X \subseteq \mathbb{N}^D$, define the **upward closure** $\uparrow X := \{y \in \mathbb{N}^D \mid \exists x \in X,\; y \ge x\}$, and write $\min(X)$ for the set of $\le$-minimal elements of $X$. A set $U \subseteq \mathbb{N}^D$ is **upward-closed** if $U = \uparrow U$. Extend $\mathbb{N}$ to $\mathbb{N}_\omega := \mathbb{N} \cup \{\omega\}$ with $n < \omega$ for all $n \in \mathbb{N}$. Each $x \in \mathbb{N}_\omega^D$ represents the **downward ideal**
$$\downarrow x := \{y \in \mathbb{N}^D \mid \forall p \in D,\; y(p) \le x(p)\}.$$

We invoke two standard foundational theorems:
- **Fact 1 (Dickson's Lemma).** *For any finite set $D$, $(\mathbb{N}^D, \le)$ is a well-quasi-order. Consequently: (a) every upward-closed set $U \subseteq \mathbb{N}^D$ has a unique finite minimal basis $\min(U)$ with $U = \uparrow \min(U)$; and (b) every ascending chain $U_1 \subseteq U_2 \subseteq \cdots$ of upward-closed subsets of $\mathbb{N}^D$ stabilizes at some finite index $k^*$ ($U_{k^* + 1} = U_{k^*}$).*
- **Fact 2 (Decidability of Reachability for $1$-Inhibitor Nets and $\mathrm{HIPN}$).** *The exact reachability problem ("given $N$ and $M_{\mathrm{tgt}}$, does $M_0 \xrightarrow{*}_N M_{\mathrm{tgt}}$?") is decidable for Petri nets with a single inhibitor arc, and more generally for every net in $\mathrm{HIPN}$ (Reinhardt 2008, *ENTCS* **223**:239–264; Bonnet 2011, *MFCS 2011*, *LNCS* **6907**:145–157; Bonnet 2013).*

---

## 3. Core Lemmas

### Lemma 1 (Effective Basis Computation via Valk–Jantzen)

*Let $D$ be a finite set and $U \subseteq \mathbb{N}^D$ an upward-closed set. Suppose we have a decision procedure for the **ideal-hit oracle**:*
$$\mathrm{Hits}_U(x) :\iff (\downarrow x) \cap U \neq \emptyset \qquad \text{for every } x \in \mathbb{N}_\omega^D.$$
*Then the unique finite minimal basis $\min(U)$ is effectively computable.*

*Proof.* (This is the classical Valk–Jantzen lemma, *Acta Informatica* **21**:643–674, 1985, `doi:10.1007/BF00289715`; we include the complete self-contained algorithm and proof.) For any finite set $K \subseteq \mathbb{N}^D$, the complement $\mathbb{N}^D \setminus \uparrow K$ is a finite union of ideals $\bigcup_{x \in \mathrm{Ideals}(K)} \downarrow x$, where $\mathrm{Ideals}(K) \subseteq \mathbb{N}_\omega^D$ is computed inductively:
- $\mathrm{Ideals}(\emptyset) := \{\boldsymbol{\omega}\}$ (the all-$\omega$ vector, with $\downarrow \boldsymbol{\omega} = \mathbb{N}^D$).
- Given $\mathrm{Ideals}(K)$ and $m \in \mathbb{N}^D$, since $\mathbb{N}^D \setminus \uparrow \{m\} = \bigcup_{p \in D : m(p) > 0} \{y \in \mathbb{N}^D : y(p) \le m(p) - 1\}$, we have
  $$\mathbb{N}^D \setminus \uparrow (K \cup \{m\}) = \bigcup_{x \in \mathrm{Ideals}(K)} \;\bigcup_{\substack{p \in D \\ m(p) > 0}} \downarrow\!\bigl(x[p := \min(x(p), m(p) - 1)]\bigr).$$
  Thus setting $\mathrm{Ideals}(K \cup \{m\})$ to be the $\le$-maximal vectors among $\{x[p := \min(x(p), m(p) - 1)] : x \in \mathrm{Ideals}(K),\; p \in D,\; m(p) > 0\}$ preserves $\mathbb{N}^D \setminus \uparrow (K \cup \{m\}) = \bigcup_{x \in \mathrm{Ideals}(K \cup \{m\})} \downarrow x$. (Note: if $m = \mathbf{0}$, the inner union is empty, so $\mathrm{Ideals}(K \cup \{\mathbf{0}\}) = \emptyset$, matching $\mathbb{N}^D \setminus \uparrow \{\mathbf{0}\} = \emptyset$.)

Now execute the following loop starting from $K := \emptyset$, maintaining the invariant $K \subseteq \min(U)$:
1. Evaluate $\mathrm{Hits}_U(x)$ for every $x \in \mathrm{Ideals}(K)$.
2. If $\mathrm{Hits}_U(x)$ is **false** for all $x \in \mathrm{Ideals}(K)$, then $(\mathbb{N}^D \setminus \uparrow K) \cap U = \emptyset$, so $U \subseteq \uparrow K \subseteq U$, hence $U = \uparrow K$ and $K = \min(U)$; halt and return $K$.
3. Otherwise, pick any $x \in \mathrm{Ideals}(K)$ with $\mathrm{Hits}_U(x)$ **true**. Fix an ordering $D = \{p_1, \dots, p_d\}$, set $x^{(0)} := x$, and for $i = 1, \dots, d$:
   - Search $v = 0, 1, 2, \dots$ in increasing order for the **smallest** $v \in \mathbb{N}$ (with $v \le x^{(i-1)}(p_i)$) such that $\mathrm{Hits}_U(x^{(i-1)}[p_i := v])$ is **true**, and set $x^{(i)} := x^{(i-1)}[p_i := v]$.
   - This search must terminate because $\mathrm{Hits}_U(x^{(i-1)})$ is true: there exists a finite $y \in (\downarrow x^{(i-1)}) \cap U$, so $v = y(p_i) \in \mathbb{N}$ satisfies $v \le x^{(i-1)}(p_i)$ and $y \in (\downarrow x^{(i-1)}[p_i := v]) \cap U$.
4. Let $m := x^{(d)} \in \mathbb{N}^D$. We claim $m \in \min(U) \setminus K$:
   - Since $\mathrm{Hits}_U(m)$ is true, there is $y \in U$ with $y \le m$; because $U$ is upward-closed, $m \in U$.
   - Since $m \in \downarrow x \subseteq \mathbb{N}^D \setminus \uparrow K$, we have $m \notin \uparrow K$ (in particular $m \notin K$).
   - Suppose for contradiction there exists $y \in U$ with $y \le m$ and $y \neq m$. Pick any $p_i \in D$ with $y(p_i) < m(p_i)$. Because $y \le m \le x^{(i-1)}$ and $y(p_i) \le m(p_i) - 1$, we have $y \in (\downarrow x^{(i-1)}[p_i := m(p_i) - 1]) \cap U \neq \emptyset$, contradicting the minimality of $m(p_i)$ at step $i$. Hence $m \in \min(U)$.
5. Update $K := K \cup \{m\}$ and repeat.

Because each iteration adds a new element of the finite set $\min(U)$ (Fact 1), the loop terminates in exactly $|\min(U)|$ iterations and outputs $\min(U)$. $\square$

---

### Lemma 2 (Monotonicity of $N_{\neg I}$ with Respect to $\preceq_I$)

*Let $N = (P, T, F, M_0)$ be a Petri net with reset and inhibitor arcs such that every inhibitor arc originates from a single place $p_I \in P$. Let $T_I := \{t \in T \mid F(p_I, t) = I\}$ and $N_{\neg I} := (P, T \setminus T_I, F, M_0)$. Define the partial order $\preceq_I$ on $\mathbb{N}^P$ by*
$$M_1 \preceq_I M_2 \iff M_1(p_I) = M_2(p_I) \;\land\; \forall p \in P \setminus \{p_I\},\; M_1(p) \le M_2(p).$$
*Then for every run $\rho \in (T \setminus T_I)^*$ and all markings $M_1, M_2, M_1' \in \mathbb{N}^P$, if $M_1 \preceq_I M_2$ and $M_1 \xrightarrow{\rho}_{N_{\neg I}} M_1'$, then there exists $M_2' \in \mathbb{N}^P$ such that $M_2 \xrightarrow{\rho}_{N_{\neg I}} M_2'$ and $M_1' \preceq_I M_2'$.*

*Proof.* By induction on $|\rho|$, it suffices to verify a single transition $t \in T \setminus T_I$. Since $t \notin T_I$ and all inhibitor arcs of $N$ originate from $p_I$, we have $I(t) = \emptyset$.
- **Firing enabledness:** For every $p \in O(t)$, $M_2(p) \ge M_1(p) \ge F(p, t)$ (using equality when $p = p_I$ and $\le$ when $p \neq p_I$); places in $R(t)$ impose no precondition. Thus $t$ is firable at $M_2$, giving $M_2 \xrightarrow{t} M_2'$.
- **Preservation of $\preceq_I$:**
  - At $p_I$: if $p_I \in O(t)$, then $M_2'(p_I) = M_2(p_I) - F(p_I, t) + F(t, p_I) = M_1(p_I) - F(p_I, t) + F(t, p_I) = M_1'(p_I)$; if $p_I \in R(t)$, then $M_2'(p_I) = F(t, p_I) = M_1'(p_I)$. In both cases $M_1'(p_I) = M_2'(p_I)$.
  - At any $p \in P \setminus \{p_I\}$: if $p \in O(t)$, then $M_2'(p) = M_2(p) - F(p, t) + F(t, p) \ge M_1(p) - F(p, t) + F(t, p) = M_1'(p)$; if $p \in R(t)$, then $M_2'(p) = F(t, p) = M_1'(p) \ge M_1'(p)$.
Hence $M_1' \preceq_I M_2'$. $\square$

---

### Lemma 3 (Backward Coverability Basis in $N_{\neg I}$)

*Let $N_{\neg I} = (P, T \setminus T_I, F, M_0)$ be a Petri net with reset arcs (and no inhibitor arcs), and let $M_{\mathrm{tgt}} \in \mathbb{N}^P$. Then the set*
$$U_0 := \mathrm{Pre}^*_{N_{\neg I}}(\uparrow M_{\mathrm{tgt}}) = \{M \in \mathbb{N}^P \mid \exists M' \ge M_{\mathrm{tgt}},\; M \xrightarrow{*}_{N_{\neg I}} M'\}$$
*is upward-closed in $\mathbb{N}^P$, and its finite minimal basis $\mathcal{B}_0 := \min(U_0)$ is effectively computable.*

*Proof.* Since $N_{\neg I}$ has no inhibitor arcs, every transition $t \in T \setminus T_I$ is monotonic w.r.t. $\le$ ($M_1 \le M_2$ and $M_1 \xrightarrow{t} M_1'$ imply $M_2 \xrightarrow{t} M_2'$ with $M_1' \le M_2'$), so $U_0$ is upward-closed. For any $t \in T \setminus T_I$ and $b \in \mathbb{N}^P$, a marking $M \in \mathbb{N}^P$ satisfies $M \xrightarrow{t} M' \ge b$ iff:
- $\forall p \in R(t)$: $F(t, p) \ge b(p)$ (with no constraint on $M(p)$), and
- $\forall p \in O(t)$: $M(p) \ge \max\bigl(F(p, t),\; b(p) + F(p, t) - F(t, p)\bigr)$.

Whenever $\forall p \in R(t),\; F(t, p) \ge b(p)$, define $\mathrm{pb}_t(b) \in \mathbb{N}^P$ by $\mathrm{pb}_t(b)(p) := 0$ for $p \in R(t)$ and $\mathrm{pb}_t(b)(p) := \max(F(p, t), b(p) + F(p, t) - F(t, p))$ for $p \in O(t)$. Then for any finite $\mathcal{X} \subseteq \mathbb{N}^P$,
$$\mathrm{Pre}_{N_{\neg I}}(\uparrow \mathcal{X}) = \uparrow \bigl\{\mathrm{pb}_t(b) \mid t \in T \setminus T_I,\; b \in \mathcal{X},\; \forall p \in R(t),\; F(t, p) \ge b(p)\bigr\}.$$
Starting from $\mathcal{X}_0 := \{M_{\mathrm{tgt}}\}$ and iterating $\mathcal{X}_{n+1} := \min\bigl(\mathcal{X}_n \cup \{\mathrm{pb}_t(b) \mid t \in T \setminus T_I,\; b \in \mathcal{X}_n,\; \forall p \in R(t), F(t, p) \ge b(p)\}\bigr)$ yields an ascending chain $\uparrow \mathcal{X}_0 \subseteq \uparrow \mathcal{X}_1 \subseteq \cdots$ of upward-closed subsets of $\mathbb{N}^P$, where $\uparrow \mathcal{X}_n$ is the set of markings covering $M_{\mathrm{tgt}}$ in at most $n$ steps of $N_{\neg I}$. By Fact 1, there is a finite $n^*$ with $\mathcal{X}_{n^* + 1} = \mathcal{X}_{n^*}$, at which point $\uparrow \mathcal{X}_{n^*} = U_0$ and $\mathcal{B}_0 = \mathcal{X}_{n^*}$. $\square$

---

### Lemma 4 (Backward Inhibitor-Step Operator $\Phi_t$ and Upward Closure of $W(a, \mathcal{C})$)

*Let $D := P \setminus \{p_I\}$. Write $(y, a) \in \mathbb{N}^P$ for the marking with value $y(p)$ at each $p \in D$ and value $a \in \mathbb{N}$ at $p_I$. For every $t \in T_I$, $a \in \mathbb{N}$, and subset $X \subseteq \mathbb{N}^D$, define:*
$$\Phi_t(X) := \bigl\{y \in \mathbb{N}^D \;\big|\; \exists u \in X,\; (y, 0) \xrightarrow{t} (u, F(t, p_I))\bigr\},$$
$$W(a, X) := \bigl\{u \in \mathbb{N}^D \;\big|\; \exists z \in X,\; (u, a) \xrightarrow{*}_{N_{\neg I}} (z, 0)\bigr\}.$$
*Then:*
1. *If $X = \uparrow \mathcal{D}$ is upward-closed in $\mathbb{N}^D$ with finite basis $\mathcal{D}$, then $\Phi_t(\uparrow \mathcal{D})$ is upward-closed in $\mathbb{N}^D$ with explicitly computable finite basis*
   $$\mathcal{E}_t(\mathcal{D}) := \bigl\{\psi_t(d) \;\big|\; d \in \mathcal{D},\; \forall p \in R(t),\; F(t, p) \ge d(p)\bigr\},$$
   *where for each $p \in D$,*
   $$\psi_t(d)(p) := \begin{cases} 0 & \text{if } p \in R(t), \\ \max\bigl(F(p, t),\; d(p) + F(p, t) - F(t, p)\bigr) & \text{if } p \in D \setminus R(t). \end{cases}$$
2. *If $X = \uparrow \mathcal{C}$ is upward-closed in $\mathbb{N}^D$, then for every $a \in \mathbb{N}$, the set $W(a, \uparrow \mathcal{C})$ is upward-closed in $\mathbb{N}^D$.*

*Proof.*
1. Because $t \in T_I$, we have $I(t) = \{p_I\}$, $R(t) \subseteq D$, and $O(t) = D \setminus R(t)$. Thus $(y, 0) \xrightarrow{t} (u, F(t, p_I))$ holds iff $y(p) \ge F(p, t)$ for all $p \in O(t)$, in which case $u(p) = F(t, p)$ for $p \in R(t)$ and $u(p) = y(p) - F(p, t) + F(t, p)$ for $p \in O(t)$. Consequently $u \ge d$ (for a given $d \in \mathcal{D}$) iff $F(t, p) \ge d(p)$ for all $p \in R(t)$ and $y(p) \ge \psi_t(d)(p)$ for all $p \in D$. Taking the union over $d \in \mathcal{D}$ gives $\Phi_t(\uparrow \mathcal{D}) = \uparrow \mathcal{E}_t(\mathcal{D})$.
2. Suppose $u_1 \in W(a, \uparrow \mathcal{C})$ and $u_1 \le u_2$ in $\mathbb{N}^D$. Then $(u_1, a) \preceq_I (u_2, a)$, and there exist $z_1 \in \uparrow \mathcal{C}$ and a run $\rho$ in $N_{\neg I}$ with $(u_1, a) \xrightarrow{\rho}_{N_{\neg I}} (z_1, 0)$. By Lemma 2, $(u_2, a) \xrightarrow{\rho}_{N_{\neg I}} (z_2, 0)$ for some $z_2 \in \mathbb{N}^D$ with $z_2 \ge z_1$. Since $\uparrow \mathcal{C}$ is upward-closed, $z_2 \in \uparrow \mathcal{C}$, so $u_2 \in W(a, \uparrow \mathcal{C})$. $\square$

---

### Lemma 5 (Decidability of the Ideal-Hit Oracle for $W(a, \uparrow \mathcal{C})$)

*Let $N = (P, T, F, M_0)$ be a Petri net whose inhibitor arcs all originate from $p_I \in P$ and whose inhibitor-free sub-net $N_{\neg I}$ belongs to $\mathrm{HRPN}$ (in particular, any `1R1I` net). Then for every $a \in \mathbb{N}$, every finite set $\mathcal{C} \subseteq \mathbb{N}^D$ ($D = P \setminus \{p_I\}$), and every ideal $x \in \mathbb{N}_\omega^D$, it is decidable whether*
$$(\downarrow x) \cap W(a, \uparrow \mathcal{C}) \neq \emptyset.$$

*Proof.* Since $W(a, \uparrow \mathcal{C}) = \bigcup_{c \in \mathcal{C}} W(a, \uparrow \{c\})$ and $\mathcal{C}$ is finite, it suffices to decide $(\downarrow x) \cap W(a, \uparrow \{c\}) \neq \emptyset$ for a single $c \in \mathcal{C}$, i.e., whether
$$(\star)\qquad \exists u \in \mathbb{N}^D,\; \exists z \in \mathbb{N}^D:\quad u \le x \;\land\; z \ge c \;\land\; (u, a) \xrightarrow{*}_{N_{\neg I}} (z, 0).$$

**Step 1: Reduction of $(\star)$ to exact reachability in an $\mathrm{HRPN}$ net $\widetilde{N}$.**
Construct $\widetilde{N} = (\widetilde{P}, \widetilde{T}, \widetilde{F}, \widetilde{M}_0)$ with $\widetilde{P} := P \cup \{\mathrm{ph}_{\mathrm{init}}, \mathrm{ph}_{\mathrm{run}}, \mathrm{ph}_{\mathrm{drain}}\}$ (three fresh control places):
- **Initial marking $\widetilde{M}_0$:** $\widetilde{M}_0(\mathrm{ph}_{\mathrm{init}}) = 1$, $\widetilde{M}_0(\mathrm{ph}_{\mathrm{run}}) = \widetilde{M}_0(\mathrm{ph}_{\mathrm{drain}}) = 0$, $\widetilde{M}_0(p_I) = a$, and for every $p \in D$:
  $$\widetilde{M}_0(p) := \begin{cases} x(p) & \text{if } x(p) \in \mathbb{N}, \\ 0 & \text{if } x(p) = \omega. \end{cases}$$
- **Transitions $\widetilde{T}$:**
  1. *Initialization phase ($\mathrm{ph}_{\mathrm{init}} = 1$):* For each $p \in D$ with $x(p) \in \mathbb{N}$, add transition $\mathrm{dec}_p$ with pre $\{\mathrm{ph}_{\mathrm{init}}: 1,\; p: 1\}$ and post $\{\mathrm{ph}_{\mathrm{init}}: 1\}$. For each $p \in D$ with $x(p) = \omega$, add transition $\mathrm{gen}_p$ with pre $\{\mathrm{ph}_{\mathrm{init}}: 1\}$ and post $\{\mathrm{ph}_{\mathrm{init}}: 1,\; p: 1\}$. Add transition $\mathrm{start}_{\mathrm{run}}$ with pre $\{\mathrm{ph}_{\mathrm{init}}: 1\}$ and post $\{\mathrm{ph}_{\mathrm{run}}: 1\}$. (No initialization transition touches $p_I$.)
  2. *Simulation phase ($\mathrm{ph}_{\mathrm{run}} = 1$):* Include every transition $t \in T \setminus T_I$ of $N_{\neg I}$ with its exact arcs on $P$ (including all reset arcs!), plus a self-loop $\widetilde{F}(\mathrm{ph}_{\mathrm{run}}, t) = \widetilde{F}(t, \mathrm{ph}_{\mathrm{run}}) = 1$. Add transition $\mathrm{start}_{\mathrm{drain}}$ with pre $\{\mathrm{ph}_{\mathrm{run}}: 1\}$ and post $\{\mathrm{ph}_{\mathrm{drain}}: 1\}$.
  3. *Drain phase ($\mathrm{ph}_{\mathrm{drain}} = 1$):* For every $p \in D$, add transition $\mathrm{drain}_p$ with pre $\{\mathrm{ph}_{\mathrm{drain}}: 1,\; p: 1\}$ and post $\{\mathrm{ph}_{\mathrm{drain}}: 1\}$. (Crucially, there is **no** drain transition on $p_I$.)
- **Target marking $\widetilde{M}_{\mathrm{tgt}}$:** $\widetilde{M}_{\mathrm{tgt}}(\mathrm{ph}_{\mathrm{drain}}) = 1$, $\widetilde{M}_{\mathrm{tgt}}(\mathrm{ph}_{\mathrm{init}}) = \widetilde{M}_{\mathrm{tgt}}(\mathrm{ph}_{\mathrm{run}}) = 0$, $\widetilde{M}_{\mathrm{tgt}}(p_I) = 0$, and $\widetilde{M}_{\mathrm{tgt}}(p) = c(p)$ for all $p \in D$.

*Equivalence of $(\star)$ and $\widetilde{M}_0 \xrightarrow{*}_{\widetilde{N}} \widetilde{M}_{\mathrm{tgt}}$:*
- ($\Rightarrow$) Suppose $u \le x$, $z \ge c$, and $(u, a) \xrightarrow{\rho}_{N_{\neg I}} (z, 0)$. In $\widetilde{N}$ from $\widetilde{M}_0$: for each $p \in D$ with $x(p) \in \mathbb{N}$ fire $\mathrm{dec}_p$ exactly $x(p) - u(p)$ times; for each $p \in D$ with $x(p) = \omega$ fire $\mathrm{gen}_p$ exactly $u(p)$ times; fire $\mathrm{start}_{\mathrm{run}}$ (reaching $(u, a)$ on $P$ with $\mathrm{ph}_{\mathrm{run}} = 1$); execute $\rho$ (reaching $(z, 0)$ on $P$ with $\mathrm{ph}_{\mathrm{run}} = 1$); fire $\mathrm{start}_{\mathrm{drain}}$; and for each $p \in D$ fire $\mathrm{drain}_p$ exactly $z(p) - c(p)$ times, reaching $\widetilde{M}_{\mathrm{tgt}}$.
- ($\Leftarrow$) Suppose $\widetilde{M}_0 \xrightarrow{\widetilde{\rho}}_{\widetilde{N}} \widetilde{M}_{\mathrm{tgt}}$. Every transition in $\widetilde{T}$ preserves the token sum $\widetilde{M}(\mathrm{ph}_{\mathrm{init}}) + \widetilde{M}(\mathrm{ph}_{\mathrm{run}}) + \widetilde{M}(\mathrm{ph}_{\mathrm{drain}}) = 1$, and phase transitions move strictly monotonically $\mathrm{ph}_{\mathrm{init}} \to \mathrm{ph}_{\mathrm{run}} \to \mathrm{ph}_{\mathrm{drain}}$. Hence $\widetilde{\rho}$ decomposes uniquely as $\widetilde{\rho} = \rho_{\mathrm{init}} \cdot \mathrm{start}_{\mathrm{run}} \cdot \rho_{\mathrm{run}} \cdot \mathrm{start}_{\mathrm{drain}} \cdot \rho_{\mathrm{drain}}$.
  - Immediately after $\rho_{\mathrm{init}} \cdot \mathrm{start}_{\mathrm{run}}$, the marking on $P$ is $(u, a)$ with $u(p) \le x(p)$ for all $p \in D$ (since $\mathrm{dec}_p$ only decrements $p$ from $x(p)$ when $x(p) \in \mathbb{N}$, and $p_I$ is untouched).
  - Executing $\rho_{\mathrm{run}}$ uses only transitions of $N_{\neg I}$, yielding $(u, a) \xrightarrow{\rho_{\mathrm{run}}}_{N_{\neg I}} (z, z_I)$ for some $(z, z_I) \in \mathbb{N}^P$.
  - Executing $\rho_{\mathrm{drain}}$ uses only $\{\mathrm{drain}_p : p \in D\}$, leaving $p_I$ unchanged and only decreasing places in $D$. Since the final marking is $\widetilde{M}_{\mathrm{tgt}} = (c, 0)$ on $P$, we must have $z_I = 0$ and $z(p) \ge c(p)$ for all $p \in D$. Thus $(\star)$ holds.

**Step 2: Exact reduction of $\widetilde{N} \in \mathrm{HRPN}$ to $\widehat{N} \in \mathrm{HIPN}$ (and to a $1$-inhibitor net for `1R1I`).**
Notice that $\widetilde{N}$ has **zero** inhibitor arcs and the **exact same** reset transitions and reset arcs as $N_{\neg I}$ (so $\widetilde{N} \in \mathrm{HRPN}$, and for a `1R1I` net, $\widetilde{N}$ has at most $1$ reset arc $(p_R, t_R)$).

Construct $\widehat{N}$ from $\widetilde{N}$ by replacing each transition $t \in T \setminus T_I$ with $R(t) \neq \emptyset$ by a fresh lock place $\mathrm{ph}_{\mathrm{res}, t}$ (initially $0$, target $0$) and $|R(t)| + 2$ transitions:
1. $t_{\mathrm{enter}}$: consumes $\{\mathrm{ph}_{\mathrm{run}}: 1\} \cup \{p : F(p, t) \mid p \in O(t)\}$, produces $\{\mathrm{ph}_{\mathrm{res}, t}: 1\}$.
2. For each $p \in R(t)$, $t_{\mathrm{drain}, p}$: consumes $\{\mathrm{ph}_{\mathrm{res}, t}: 1,\; p: 1\}$, produces $\{\mathrm{ph}_{\mathrm{res}, t}: 1\}$.
3. $t_{\mathrm{exit}}$: consumes $\{\mathrm{ph}_{\mathrm{res}, t}: 1\}$, has **inhibitor pre-arcs** $\widehat{F}(p, t_{\mathrm{exit}}) = I$ for every $p \in R(t)$, and produces $\{\mathrm{ph}_{\mathrm{run}}: 1\} \cup \{p : F(t, p) \mid p \in P\}$.

Verify the two properties of $\widehat{N}$:
- **Arc class:** $\widehat{N}$ has zero reset arcs. Extending $\sqsubseteq$ on $P_R$ to a total order on $\widehat{P}$ by placing $P_R$ as an initial segment before all other places (including $\mathrm{ph}_{\mathrm{init}}, \mathrm{ph}_{\mathrm{run}}, \mathrm{ph}_{\mathrm{drain}}$, and all $\mathrm{ph}_{\mathrm{res}, t}$), the inhibited pre-places of each $t_{\mathrm{exit}}$ are precisely $R(t)$, which is an initial segment of $(\widehat{P}, \sqsubseteq)$; hence $\widehat{N} \in \mathrm{HIPN}$ (literally under Definition 3.1 of Akshay et al. 2017). In the `1R1I` case ($|R(t_R)| = 1$, no other reset transitions), $\widehat{N}$ has **at most $1$ inhibitor arc** $(p_R, t_{R,\mathrm{exit}})$ and $0$ reset arcs.
- **Exact reachability equivalence ($\widetilde{M}_0 \xrightarrow{*}_{\widetilde{N}} \widetilde{M}_{\mathrm{tgt}} \iff \widehat{M}_0 \xrightarrow{*}_{\widehat{N}} \widehat{M}_{\mathrm{tgt}}$):**
  - ($\Rightarrow$) Replace each firing of a reset transition $t$ at marking $M$ by $t_{\mathrm{enter}} \cdot \prod_{p \in R(t)} (t_{\mathrm{drain}, p})^{M(p)} \cdot t_{\mathrm{exit}}$. After draining each $p \in R(t)$ to $0$, $t_{\mathrm{exit}}$ is enabled and adds $F(t, p)$ to every $p \in P$ (including $p \in R(t)$), reproducing the exact post-marking of $t$.
  - ($\Leftarrow$) Every transition of $\widehat{N}$ preserves the $1$-safe control invariant $\mathrm{ph}_{\mathrm{init}} + \mathrm{ph}_{\mathrm{run}} + \mathrm{ph}_{\mathrm{drain}} + \sum_t \mathrm{ph}_{\mathrm{res}, t} = 1$. Whenever $\mathrm{ph}_{\mathrm{res}, t} = 1$, no transition outside $\{t_{\mathrm{drain}, p} : p \in R(t)\} \cup \{t_{\mathrm{exit}}\}$ is enabled. Because $\widehat{M}_{\mathrm{tgt}}(\mathrm{ph}_{\mathrm{drain}}) = 1$ (so all $\mathrm{ph}_{\mathrm{res}, t} = 0$), every firing of $t_{\mathrm{enter}}$ in a run to $\widehat{M}_{\mathrm{tgt}}$ is immediately followed by a maximal block $t_{\mathrm{enter}} \cdot w \cdot t_{\mathrm{exit}}$ where $w \in \{t_{\mathrm{drain}, p} : p \in R(t)\}^*$. Because $t_{\mathrm{exit}}$ has inhibitor arcs on all $p \in R(t)$, $w$ must drain every $p \in R(t)$ to exactly $0$. Collapsing each block $t_{\mathrm{enter}} \cdot w \cdot t_{\mathrm{exit}}$ back to $t$ yields a valid run in $\widetilde{N}$ from $\widetilde{M}_0$ to $\widetilde{M}_{\mathrm{tgt}}$.

By Fact 2, reachability of $\widehat{M}_{\mathrm{tgt}}$ in $\widehat{N} \in \mathrm{HIPN}$ (a $1$-inhibitor net in the `1R1I` case) is decidable. $\square$

---

## 4. Proof of Theorem 1 and Theorem 2

We prove Theorem 2 directly; Theorem 1 is its immediate special case ($|P_R| \le 1$, $|T_I| \le 1$). Let $N = (P, T, F, M_0)$ satisfy the hypotheses of Theorem 2, with single inhibited place $p_I \in P$, $T_I = \{t \in T \mid F(p_I, t) = I\}$, $N_{\neg I} \in \mathrm{HRPN}$, $D := P \setminus \{p_I\}$, and target marking $M_{\mathrm{tgt}} \in \mathbb{N}^P$. (If $T_I = \emptyset$, $N = N_{\neg I}$ is a reset Petri net and Step 1 alone decides coverability.)

### 4.1 The Decision Algorithm

1. **Zero-inhibitor check ($U_0$):** Compute $\mathcal{B}_0 := \min(U_0)$ using Lemma 3. If there exists $b \in \mathcal{B}_0$ with $M_0 \ge b$, output **YES** and halt.
2. **Base basis ($\mathcal{C}_1$):** For each $t \in T_I$, set $\mathcal{B}_{0, t} := \{b|_D \mid b \in \mathcal{B}_0,\; b(p_I) \le F(t, p_I)\}$, and compute
   $$\mathcal{C}_1 := \min\!\Bigl(\bigcup_{t \in T_I} \mathcal{E}_t(\mathcal{B}_{0, t})\Bigr)$$
   using Lemma 4(1).
3. **Fixed-point iteration ($k = 1, 2, \dots$):**
   - For each $t \in T_I$, compute $\mathcal{D}_{k, t} := \min\bigl(W(F(t, p_I), \uparrow \mathcal{C}_k)\bigr)$ via Lemma 1 (Valk–Jantzen), using Lemma 4(2) for upward-closure and Lemma 5 as the ideal-hit oracle.
   - Compute
     $$\mathcal{C}_{k+1} := \min\!\Bigl(\mathcal{C}_k \;\cup\; \bigcup_{t \in T_I} \mathcal{E}_t(\mathcal{D}_{k, t})\Bigr).$$
   - If $\mathcal{C}_{k+1} = \mathcal{C}_k$, set $k^* := k$ and exit the loop; otherwise increment $k$ and repeat.
4. **Initial-marking check:** Let $u_0 := M_0|_D \in \mathbb{N}^D$ and $a_0 := M_0(p_I) \in \mathbb{N}$. Test whether
   $$(\downarrow u_0) \cap W(a_0, \uparrow \mathcal{C}_{k^*}) \neq \emptyset$$
   using Lemma 5. Output **YES** if true, and **NO** otherwise.

### 4.2 Proof of Correctness and Termination

For each integer $k \ge 1$, define the semantic set
$$\widetilde{S}_k := \Bigl\{y \in \mathbb{N}^D \;\Big|\; \exists t \in T_I,\; \exists \rho \in T^* \text{ with } |\rho|_{T_I} \le k - 1,\; \exists M \ge M_{\mathrm{tgt}}:\; (y, 0) \xrightarrow{t \cdot \rho}_N M\Bigr\},$$
where $|\rho|_{T_I}$ denotes the number of occurrences of transitions from $T_I$ in $\rho$.

**Claim 1 (Loop Invariant).** *For every $k \ge 1$, $\widetilde{S}_k = \uparrow \mathcal{C}_k$.*

*Proof of Claim 1.* By induction on $k \ge 1$.
- **Base case ($k = 1$):** A vector $y \in \mathbb{N}^D$ belongs to $\widetilde{S}_1$ iff there exist $t \in T_I$, a run $\rho \in (T \setminus T_I)^*$, and $M \ge M_{\mathrm{tgt}}$ with $(y, 0) \xrightarrow{t} M' \xrightarrow{\rho}_{N_{\neg I}} M$, i.e., iff $\exists t \in T_I$ with $(y, 0) \xrightarrow{t} M' \in U_0 = \uparrow \mathcal{B}_0$. Since $M'(p_I) = F(t, p_I)$, $M' \in \uparrow \mathcal{B}_0$ holds iff $M'|_D \in \uparrow \mathcal{B}_{0, t}$. By Lemma 4(1), $\widetilde{S}_1 = \bigcup_{t \in T_I} \Phi_t(\uparrow \mathcal{B}_{0, t}) = \uparrow \mathcal{C}_1$.
- **Inductive step ($k \to k + 1$):** Assume $\widetilde{S}_k = \uparrow \mathcal{C}_k$. By definition of $\mathcal{C}_{k+1}$ and Lemma 4(1),
  $$\uparrow \mathcal{C}_{k+1} = \uparrow \mathcal{C}_k \;\cup\; \bigcup_{t \in T_I} \Phi_t\bigl(W(F(t, p_I), \uparrow \mathcal{C}_k)\bigr) = \widetilde{S}_k \;\cup\; \bigcup_{t \in T_I} \Phi_t\bigl(W(F(t, p_I), \widetilde{S}_k)\bigr).$$
  - ($\widetilde{S}_{k+1} \subseteq \uparrow \mathcal{C}_{k+1}$): Let $y \in \widetilde{S}_{k+1}$, witnessed by $(y, 0) \xrightarrow{t} (u, F(t, p_I)) \xrightarrow{\rho}_N M \ge M_{\mathrm{tgt}}$ with $t \in T_I$ and $|\rho|_{T_I} \le k$. If $|\rho|_{T_I} \le k - 1$, then $y \in \widetilde{S}_k \subseteq \uparrow \mathcal{C}_{k+1}$. Otherwise $|\rho|_{T_I} = k \ge 1$; split $\rho = \rho_1 \cdot t' \cdot \rho_2$ at the **first** transition $t' \in T_I$ in $\rho$, so $\rho_1 \in (T \setminus T_I)^*$ and $|\rho_2|_{T_I} = k - 1$. Let $(u, F(t, p_I)) \xrightarrow{\rho_1}_{N_{\neg I}} M''$. Because $t' \in T_I$ is firable at $M''$, $M''(p_I) = 0$, so $M'' = (z, 0)$ for some $z \in \mathbb{N}^D$. Since $(z, 0) \xrightarrow{t' \cdot \rho_2}_N M \ge M_{\mathrm{tgt}}$ with $t' \in T_I$ and $|\rho_2|_{T_I} = k - 1$, we have $z \in \widetilde{S}_k$. Hence $u \in W(F(t, p_I), \widetilde{S}_k)$, giving $y \in \Phi_t(W(F(t, p_I), \widetilde{S}_k)) \subseteq \uparrow \mathcal{C}_{k+1}$.
  - ($\uparrow \mathcal{C}_{k+1} \subseteq \widetilde{S}_{k+1}$): Clearly $\widetilde{S}_k \subseteq \widetilde{S}_{k+1}$. If $y \in \Phi_t(W(F(t, p_I), \widetilde{S}_k))$ for some $t \in T_I$, then $(y, 0) \xrightarrow{t} (u, F(t, p_I)) \xrightarrow{\rho_1}_{N_{\neg I}} (z, 0)$ for some $z \in \widetilde{S}_k$, and $(z, 0) \xrightarrow{t' \cdot \rho_2}_N M \ge M_{\mathrm{tgt}}$ with $t' \in T_I$ and $|\rho_2|_{T_I} \le k - 1$. Concatenating gives $(y, 0) \xrightarrow{t \cdot (\rho_1 \cdot t' \cdot \rho_2)}_N M \ge M_{\mathrm{tgt}}$ with $|\rho_1 \cdot t' \cdot \rho_2|_{T_I} \le k$, so $y \in \widetilde{S}_{k+1}$. $\square_{\text{Claim 1}}$

**Claim 2 (Termination and Stabilization).** *Step 3 terminates at a finite index $k^* \ge 1$, and $\bigcup_{k \ge 1} \widetilde{S}_k = \uparrow \mathcal{C}_{k^*}$.*

*Proof of Claim 2.* By Claim 1, $\uparrow \mathcal{C}_1 \subseteq \uparrow \mathcal{C}_2 \subseteq \cdots$ is an ascending chain of upward-closed subsets of $\mathbb{N}^D$. By Fact 1 (Dickson's Lemma), there exists a least $k^* \ge 1$ such that $\uparrow \mathcal{C}_{k^* + 1} = \uparrow \mathcal{C}_{k^*}$, which is equivalent to $\mathcal{C}_{k^* + 1} = \mathcal{C}_{k^*}$ since both are sets of pairwise incomparable minimal elements. Thus Step 3 terminates at $k^*$. Moreover, by induction on $m \ge k^*$, $\mathcal{C}_m = \mathcal{C}_{k^*}$ implies $\mathcal{C}_{m+1} = \min(\mathcal{C}_m \cup \bigcup_{t \in T_I} \mathcal{E}_t(\min(W(F(t, p_I), \uparrow \mathcal{C}_m)))) = \mathcal{C}_{k^* + 1} = \mathcal{C}_{k^*}$. Hence $\widetilde{S}_m = \uparrow \mathcal{C}_{k^*}$ for all $m \ge k^*$, so $\bigcup_{k \ge 1} \widetilde{S}_k = \uparrow \mathcal{C}_{k^*}$. $\square_{\text{Claim 2}}$

**Claim 3 (Exactness of the Output).** *The algorithm outputs **YES** if and only if $M_{\mathrm{tgt}}$ is coverable from $M_0$ in $N$.*

*Proof of Claim 3.*
- **First note the equivalence in Step 4:** Because $W(a_0, \uparrow \mathcal{C}_{k^*})$ is upward-closed in $\mathbb{N}^D$ (Lemma 4(2)), we have
  $$(\downarrow u_0) \cap W(a_0, \uparrow \mathcal{C}_{k^*}) \neq \emptyset \iff u_0 \in W(a_0, \uparrow \mathcal{C}_{k^*}) \iff \exists z \in \uparrow \mathcal{C}_{k^*},\; M_0 = (u_0, a_0) \xrightarrow{*}_{N_{\neg I}} (z, 0).$$
  (Indeed, if $u \le u_0$ lies in $W(a_0, \uparrow \mathcal{C}_{k^*})$, upward-closure implies $u_0 \in W(a_0, \uparrow \mathcal{C}_{k^*})$; conversely $u_0 \in \downarrow u_0$.)
- **($\Rightarrow$)** If Step 1 outputs **YES**, then $M_0 \in U_0$, so $M_{\mathrm{tgt}}$ is coverable from $M_0$ in $N_{\neg I}$ (hence in $N$). If Step 4 outputs **YES**, then $M_0 \xrightarrow{\rho_0}_{N_{\neg I}} (z, 0)$ for some $z \in \uparrow \mathcal{C}_{k^*} = \widetilde{S}_{k^*}$; by definition of $\widetilde{S}_{k^*}$, there is a run $(z, 0) \xrightarrow{\rho_1}_N M \ge M_{\mathrm{tgt}}$, so $M_0 \xrightarrow{\rho_0 \cdot \rho_1}_N M \ge M_{\mathrm{tgt}}$.
- **($\Leftarrow$)** Suppose $M_0 \xrightarrow{\rho}_N M \ge M_{\mathrm{tgt}}$.
  - If $|\rho|_{T_I} = 0$, then $\rho$ is a run in $N_{\neg I}$, so $M_0 \in U_0 = \uparrow \mathcal{B}_0$ and Step 1 outputs **YES**.
  - If $|\rho|_{T_I} = m \ge 1$, split $\rho = \rho_0 \cdot t \cdot \rho_1$ at the **first** transition $t \in T_I$ in $\rho$, so $\rho_0 \in (T \setminus T_I)^*$ and $|\rho_1|_{T_I} = m - 1$. Let $M_0 \xrightarrow{\rho_0}_{N_{\neg I}} M_1$. Since $t \in T_I$ is enabled at $M_1$, $M_1 = (z, 0)$ for some $z \in \mathbb{N}^D$. Then $(z, 0) \xrightarrow{t \cdot \rho_1}_N M \ge M_{\mathrm{tgt}}$ witnesses $z \in \widetilde{S}_m \subseteq \bigcup_{k \ge 1} \widetilde{S}_k = \uparrow \mathcal{C}_{k^*}$ (by Claim 2). Therefore $u_0 \in W(a_0, \uparrow \mathcal{C}_{k^*})$, so Step 4 outputs **YES**.

Every step of the algorithm is effective (Lemmas 1, 3, 4, 5) and terminates (Claim 2). This completes the proof of Theorem 2 and Theorem 1. $\square$

### 4.3 Explicit Verification of All `1R1I` Subcases

For a `1R1I` net with unique reset arc $(p_R, t_R)$ and unique inhibitor arc $(p_I, t_I)$, all three syntactic configurations are uniformly covered by Theorem 1 (and the first two even fall directly inside $\mathrm{HIRPN}$):
1. **$p_R = p_I$ ($t_R \neq t_I$):** Placing $p^* := p_R = p_I$ lowest in $\sqsubseteq$ already puts $N \in \mathrm{HIRPN}$; our algorithm also applies uniformly since Lemma 2 holds even when $t_R \in N_{\neg I}$ resets $p_I$.
2. **$p_R \neq p_I$ and $t_R = t_I$:** Placing $p_I \sqsubseteq p_R$ lowest in $\sqsubseteq$ puts $N \in \mathrm{HIRPN}$ (the sole special transition $t^* = t_R = t_I$ has special pre-places $\{p_I, p_R\}$); our algorithm also applies uniformly with $N_{\neg I}$ a pure Petri net and $R(t_I) = \{p_R\}$ handled by Lemma 4(1).
3. **$p_R \neq p_I$ and $t_R \neq t_I$ (the genuinely non-hierarchical case):** $N_{\neg I}$ has a single reset arc $(p_R, t_R)$, so every oracle call in Lemma 5 reduces to exact reachability in a Petri net $\widehat{N}$ with **strictly one inhibitor arc** $(p_R, t_{R,\mathrm{exit}})$ and zero reset arcs (Fact 2, Reinhardt 2008 / Bonnet 2011).

---

## 5. Computational Verification

The standalone pure-integer verifier [verify.py](verify.py) (strictly zero-float and zero-`/`, enforced by an AST self-check) directly implements and cross-checks every component of the decision procedure in §§3–4:
- **Exact algorithm implementation:** Implements exact `1R1I` / $\mathrm{HRPN}$+$1I$ Petri net firing semantics, backward WSTS coverability (`Lemma 3`), the exact $\Phi_t$ / $\mathcal{E}_t$ operator (`Lemma 4`), the full Valk–Jantzen ideal-complement refinement and coordinate-minimization algorithm (`Lemma 1`), the exact 4-phase reduction $\widetilde{N} \to \widehat{N}$ (`Lemma 5`, asserting zero reset arcs and $\le 1$ inhibitor arc on `1R1I` nets), and the fixed-point iteration $\widetilde{S}_1 \subseteq \widetilde{S}_2 \subseteq \dots \subseteq \widetilde{S}_{k^*} = \widetilde{S}_{k^*+1}$ (`§4.1`).
- **Exact verification of Lemma 2 ($\preceq_I$-monotonicity)** across all transitions of all test nets, including transitions where $t_R$ reads/writes $p_I$, $t_I$ reads/writes $p_R$, $F(t_R, p_R) > 0$, $F(t_I, p_I) > 0$, and $p_R = p_I$.
- **Exact end-to-end cross-check against independent forward BFS ground truth** on both hand-crafted adversarial `1R1I` nets (including multi-round nets forcing $k^* = 4$ strict fixed-point iterations $S_1 \subsetneq S_2 \subsetneq S_3 \subsetneq S_4 = S_5$, $p_R = p_I$, $t_R = t_I$, nonzero post-arcs on inhibited/reset places, and a $5$-place $\mathrm{HRPN}$+$1I$ net) and $40$ randomized $3$-place and $4$-place `1R1I` nets ($120$ coverability queries): verifies exact equivalence of $\widehat{N}$ and $\widetilde{N}$ reachability on every oracle call, exact ground-truth membership of $U_0 = \uparrow \mathcal{B}_0$ and $\bigcup_{k \ge 1} \widetilde{S}_k = \uparrow \mathcal{C}_{k^*}$ across finite marking grids on all $5$ adversarial nets, and 100% agreement on final coverability YES/NO verdicts.
- **Unbounded `1R1I` stress tests:** Verifies the algorithm (including Valk–Jantzen ideal splitting with $\omega$-coordinates, $U_0$ termination, exact fixed-point stabilization, and concrete $1$-reset $\leftrightarrow$ $1$-inhibitor run translation on arbitrary $M(p_R) \in \{0, 1, 7, 25\}$) on genuinely unbounded `1R1I` nets with arbitrary token-pumping loops on $p_R$, $p_I$, and auxiliary places.

Running `.venv/bin/python -B -W error -u targets/akshay-1707.01157-1r1i-coverability/verify.py` exits with code `0`.
