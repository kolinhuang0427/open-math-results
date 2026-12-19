# Proof: An Effective Symbolic Dynamical System with Undecidable, Non-r.e.-Complete Finite-Automata Model Checking (`arXiv:cs/0404021v4`, §6 `paper.tex` L1972–1974)

## Statement

Recall the **model-checking problem for finite automata** $\mathrm{MC}(X, F)$ of an effective symbolic dynamical system $(X, F)$ in Delvenne, Kůrka, and Blondel (`arXiv:cs/0404021v4`, *Fund. Inform.* **74**(4):463–490, 2006, §2.1 L448–470 & §6 Def. `defunivers` L1802–1808): given a finite clopen partition $\mathcal{A} = \{A_1, \dots, A_k\}$ of $X$ (each $A_i$ described as a finite union of cylinder sets) and a finite automaton $M_R$ over alphabet $\mathcal{A}$ accepting a regular language $R \subseteq \mathcal{A}^*$, decide whether
$$\mathcal{L}_{\mathcal{A}}(F) \cap R \neq \emptyset,$$
where $\mathcal{L}_{\mathcal{A}}(F)$ is the set of all finite words $a_0 \dots a_{\ell-1} \in \mathcal{A}^*$ occurring as factors of infinite itineraries $(A(F^t(x)))_{t \ge 0}$ for $x \in X$. As noted in `cs/0404021v4` L1815, $\mathrm{MC}(X, F)$ is always recursively enumerable ($\Sigma_1$).

**Theorem 1 (Main Theorem).** There exists a perfect effective one-sided subshift $X_S \subseteq \{0, 1, \#\}^{\mathbb{N}}$ (hence effectively homeomorphic to the Cantor space $\{0, 1\}^{\mathbb{N}}$, with shift map $\sigma$) whose finite-automata model-checking problem $\mathrm{MC}(X_S, \sigma)$ is **undecidable** and **not r.e.-complete** (not $\Sigma_1$-complete, indeed not even $\Sigma_1$-Turing-hard). More precisely, for any recursively enumerable set $B \subseteq \mathbb{N}$ of strictly intermediate Turing degree ($0 <_T B <_T 0'$, existing by the Friedberg–Muchnik theorem), there is a simple r.e. set $S \equiv_T B$ such that
$$\mathrm{MC}(X_S, \sigma) \;\equiv_T\; S \;\equiv_T\; B, \qquad \text{so } 0 <_T \mathrm{MC}(X_S, \sigma) <_T 0'.$$
In particular, $\mathrm{MC}(X_S, \sigma)$ is even strictly intermediate under many-one reducibility ($\mathrm{MC}(X_S, \sigma) \not\equiv_m \emptyset$ and $\mathrm{MC}(X_S, \sigma) \not\equiv_m 0'$). Moreover, the single fixed 3-cell clopen partition $\mathcal{A}_0 = \{[0], [1], [\#]\}$ already achieves $\mathrm{MC}_{\mathcal{A}_0}(X_S, \sigma) \equiv_T S$.

**Corollary 2 (Devaney-Chaotic Variant).** Adding a fourth symbol $\S$ with the exact same forbidden-word set $F_S$ yields a perfect effective one-sided subshift $X_S^{\mathrm{ch}} \subseteq \{0, 1, \#, \S\}^{\mathbb{N}}$ that is additionally **Devaney chaotic** (infinite, topologically transitive, and with dense periodic points) and still satisfies $\mathrm{MC}(X_S^{\mathrm{ch}}, \sigma) \equiv_T S$.

*(Scope note: this settles `cs/0404021v4` §6 L1972–1974 — "However we have not been able to build a system for which finite-automata properties of trajectories are undecidable, but not r.e.-complete." — unconditionally for effective symbolic systems on Cantor space, and even Devaney-chaotic subshifts. It does not address whether a full-shift cellular automaton has intermediate-degree finite-automata model checking, nor Muller-automata model checking [`defdecidab`].)*

---

## Proof of Theorem 1

### Step 1: An Incomplete Simple r.e. Set (Dekker's Deficiency Set)

By the Friedberg–Muchnik theorem (1956/1957; cited in `cs/0404021v4` L1971–1972), there exists an r.e. set $B \subseteq \mathbb{N}$ such that $0 <_T B <_T 0'$ (i.e., $B$ is non-recursive, and the halting set $0'$ is not Turing-reducible to $B$). Since finite sets are recursive, $B$ is infinite, so it admits a total injective computable enumeration $f : \mathbb{N} \to \mathbb{N}$ with $\mathrm{range}(f) = B$.

Define **Dekker's deficiency set**:
$$S \;:=\; D_f \;=\; \bigl\{\, s \in \mathbb{N} \;:\; \exists t > s,\ f(t) < f(s) \,\bigr\}.$$

**Lemma 1.** $S$ is r.e., co-infinite, **simple** (intersects every infinite r.e. subset of $\mathbb{N}$), and satisfies $S \equiv_T B$ (hence $0 <_T S <_T 0'$).

*Proof.*
1. **r.e.:** Clearly $s \in S \iff \exists t > s,\ f(t) < f(s)$, which is $\Sigma_1$.
2. **Co-infinite:** For every $s_0 \in \mathbb{N}$, the nonempty set $\{f(t) : t \ge s_0\} \subseteq \mathbb{N}$ has a least element $f(s^*)$ with $s^* \ge s_0$. By injectivity of $f$, every $t > s^*$ satisfies $f(t) > f(s^*)$, so $s^* \notin S$. Thus $\overline{S}$ contains arbitrarily large integers.
3. **Simple:** Suppose for contradiction that $W \subseteq \overline{S}$ is an infinite r.e. set. We decide any $x \in \mathbb{N}$ as follows: enumerate $W$ until finding some $s \in W$ with $f(s) > x$. Such an $s$ must exist because $W$ is infinite and $f$ is injective, so $f(W)$ is infinite and cannot lie in $\{0, \dots, x\}$. Since $s \notin S$, every $t > s$ satisfies $f(t) > f(s) > x$; hence $x \in B \iff x \in \{f(0), \dots, f(s)\}$, a finite check. This makes $B$ recursive, contradicting $0 <_T B$.
4. **$S \le_T B$:** Given $s$, query the $B$-oracle on the finitely many values $y \in \{0, 1, \dots, f(s) - 1\}$. Because $f$ is injective with $\mathrm{range}(f) = B$, we have $s \in S \iff \exists y < f(s)$ with $y \in B \setminus \{f(0), \dots, f(s)\}$.
5. **$B \le_T S$:** Given $x$, search $s = 0, 1, 2, \dots$ using the $S$-oracle until finding $s \notin S$ with $f(s) > x$ (guaranteed to terminate by (2) and injectivity of $f$). Then $x \in B \iff x \in \{f(0), \dots, f(s)\}$.

Thus $S \equiv_T B$, so $0 <_T S <_T 0'$. $\square$

### Step 2: The Effective Perfect Subshift $X_S$

Fix a deterministic Turing machine $M_S$ that, on unary input $1^n$ ($n \in \mathbb{N}$):
1. first scans all $n$ input cells to the trailing blank (consuming at least $n + 1$ steps), and
2. computes $f(n)$ and then successively computes $f(n + 1), f(n + 2), \dots$, halting upon the first $t > n$ with $f(t) < f(n)$.

Then $M_S(n)$ halts **iff** $n \in S$, and whenever $M_S(n)$ halts, its step count $h(n)$ satisfies $h(n) \ge n + 1$.

Let $\Gamma := \{0, 1, \#\}$ and define the set of forbidden words
$$F_S \;:=\; \bigl\{\, \# 1^n 0^k \# \;:\; n \in \mathbb{N},\ k \in \mathbb{N}_{\ge 1},\ M_S(n) \text{ does not halt in } < k \text{ steps} \,\bigr\}.$$
Let $X_S \subseteq \Gamma^{\mathbb{N}}$ be the one-sided subshift consisting of all infinite sequences containing no factor in $F_S$, equipped with the left shift $\sigma : X_S \to X_S$.

**Lemma 2 (Basic properties of $X_S$).**
1. *(Characterization of finite factors)* A finite word $w \in \Gamma^*$ lies in the language $\mathcal{L}(X_S)$ iff $w$ contains no factor in $F_S$.
2. *(Effectiveness)* $F_S$ and $\mathcal{L}(X_S)$ are **decidable** (recursive). In particular, $X_S$ is an effective closed subset of $\Gamma^{\mathbb{N}}$ (a clopen set $U = \bigcup_{j=1}^r [u_j]$ is disjoint from $X_S$ iff every $u_j \notin \mathcal{L}(X_S)$), and $\sigma$ is effectively continuous.
3. *(Nonempty and perfect)* $X_S$ is nonempty ($0^\omega \in X_S$) and has no isolated points. Hence, by `cs/0404021v4` L309–310 (*"Every perfect effective symbolic space is effectively homeomorphic to the Cantor space"*), $(X_S, \sigma)$ is effectively conjugate to an effective dynamical system on $\{0, 1\}^{\mathbb{N}}$.

*Proof.*
1. Every factor of a sequence in $X_S$ clearly avoids $F_S$. Conversely, suppose $w \in \Gamma^*$ contains no factor in $F_S$, and set $x := w 0^\omega \in \Gamma^{\mathbb{N}}$. Every word in $F_S$ ends in `#`, whereas $0^\omega$ contains no `#`. Hence any occurrence of a word of $F_S$ in $w 0^\omega$ must end inside $w$ and thus lie completely inside $w$, impossible. Therefore $x \in X_S$ and $w \in \mathcal{L}(X_S)$.
2. To test whether $w \in F_S$, check whether $w$ matches $\# 1^n 0^k \#$ ($n \ge 0, k \ge 1$) and simulate $M_S(n)$ for $k - 1$ steps. A word $w \in \Gamma^*$ avoids $F_S$ iff none of its finitely many factors belongs to $F_S$.
3. $0^\omega$ contains no `#`, so $0^\omega \in X_S$. For any $x \in X_S$ and any prefix $u = x[0..m-1]$, both $u 0^\omega$ and $u 1^\omega$ avoid $F_S$ (every word in $F_S$ ends in `#`, absent from both $0^\omega$ and $1^\omega$), so both lie in $X_S \cap [u]$; at least one differs from $x$. $\square$

### Step 3: Undecidability ($S \le_m \mathrm{MC}_{\mathcal{A}_0}(X_S, \sigma)$)

Consider the fixed 3-cell clopen partition $\mathcal{A}_0 := \{[0], [1], [\#]\}$ of $X_S$ (identifying each cell with its symbol in $\Gamma$). Given $n \in \mathbb{N}$, construct a finite automaton accepting the regular language $R_n := \# 1^n 0^+ \# \subseteq \Gamma^*$. By Lemma 2(1) and shift-invariance of $X_S$,
$$\mathcal{L}_{\mathcal{A}_0}(\sigma) \cap R_n \neq \emptyset \;\iff\; \exists k \ge 1,\ \# 1^n 0^k \# \in \mathcal{L}(X_S) \;\iff\; \exists k \ge 1,\ M_S(n) \text{ halts in } < k \text{ steps} \;\iff\; n \in S.$$
Since $S$ is non-recursive (Lemma 1), both $\mathrm{MC}_{\mathcal{A}_0}(X_S, \sigma)$ and $\mathrm{MC}(X_S, \sigma)$ are **undecidable**.

### Step 4: Upper Bound ($\mathrm{MC}(X_S, \sigma) \le_T S$, Hence Not r.e.-Complete)

Given any instance $(\mathcal{A}, M_R)$ of $\mathrm{MC}(X_S, \sigma)$:
1. If $\varepsilon \in L(M_R)$, output **`YES`** (since $X_S \neq \emptyset$). Assume henceforth $L(M_R) \subseteq \mathcal{A}^+$.
2. Discard any empty cell $A_i \in \mathcal{A}$ (it contributes no itinerary symbol). Each remaining $A_i$ is a finite union of cylinders, so we effectively compute a window width $B \ge 1$ such that membership of $x \in X_S$ in $A_i$ depends only on $x[0..B-1] \in \Gamma^B$, inducing a partition $\{\pi_a\}_{a \in \mathcal{A}}$ of $\Gamma^B$.
3. By shift-invariance of $X_S$ and Lemma 2(1), $\mathcal{L}_{\mathcal{A}}(\sigma) \cap L(M_R) \neq \emptyset$ iff there exists a word $w \in R_B$ containing no factor in $F_S$, where
   $$R_B \;:=\; \bigl\{\, w \in \Gamma^{\ge B} \;:\; \exists a_0 \dots a_{|w|-B} \in L(M_R)\ \forall t \in \{0, \dots, |w|-B\},\ w[t..t+B-1] \in \pi_{a_t} \,\bigr\}.$$
   Construct a finite deterministic automaton $M = (Q, \Gamma, \delta, s_0, F_M)$ accepting $R_B$ (tracking the first $B - 1$ letters during startup, and thereafter pairing the state of a DFA for $L(M_R)$ with the last $B - 1$ symbols read; for $B = 1$ no trailing buffer is needed).

We now decide whether $\exists w \in L(M)$ avoiding $F_S$ using an oracle for $S$. Decompose any word $w \in \Gamma^+$ at all occurrences of `#`:
$$w \;=\; u_0 \, \# \, u_1 \, \# \cdots \# \, u_r \qquad (r \ge 0,\; u_0, \dots, u_r \in \{0, 1\}^*).$$
Because every word of $F_S$ has the form $\# 1^n 0^k \#$ (starting and ending with `#` with no internal `#`), $w$ avoids $F_S$ **if and only if** for every $1 \le i \le r - 1$, $\# u_i \# \notin F_S$.

- **Case $r = 0$ (no `#` in $w$):** Test whether $L(M) \cap \{0, 1\}^+ \neq \emptyset$ (standard decidable DFA emptiness check). If nonempty, output **`YES`**.
- **Case $r \ge 1$ (at least one `#` in $w$):** Effectively compute:
  - $I := \{p \in Q : \exists u_0 \in \{0, 1\}^*,\ \delta^*(s_0, u_0 \#) = p\}$ (states immediately after the first `#`),
  - $T := \{q \in Q : \exists u_r \in \{0, 1\}^*,\ \delta^*(q, u_r) \in F_M\}$ (states that can reach $F_M$ with no further `#`).

  Define a finite directed graph $H_S$ on vertex set $Q$ by placing an edge $p \to p'$ iff there exists $u \in \{0, 1\}^*$ such that $\delta^*(p, u \#) = p'$ and $\# u \# \notin F_S$. Then a `#`-containing word $w \in L(M)$ avoiding $F_S$ exists **if and only if** some vertex of $T$ is reachable from some vertex of $I$ in $H_S$ (including length-$0$ paths, i.e., $I \cap T \neq \emptyset$).

It remains to show that **each edge $(p, p') \in Q \times Q$ of $H_S$ is decidable using an $S$-oracle.** An edge $p \to p'$ exists iff for some $q \in Q$ with $\delta(q, \#) = p'$, the regular language $P(p, q) := \{u \in \{0, 1\}^* : \delta^*(p, u) = q\}$ contains a word $u$ with $\# u \# \notin F_S$. Check the two exhaustive possibilities:

1. **Test (A) — Non-`$1^* 0^+$` words:** Test whether $P(p, q) \cap \bigl(\{0, 1\}^* \setminus 1^* 0^+\bigr) \neq \emptyset$ (decidable regular non-emptiness check, no oracle). Every such word $u$ satisfies $\# u \# \notin F_S$, so if nonempty, include edge $p \to p'$.
2. **Test (B) — Words in $1^* 0^+$:** For each intermediate state $m \in Q$, let
   $$E_m := \{n \in \mathbb{N} : \delta^*(p, 1^n) = m\}, \qquad K_m := \{k \in \mathbb{N}_{\ge 1} : \delta^*(m, 0^k) = q\}.$$
   Clearly $1^n 0^k \in P(p, q)$ ($n \ge 0, k \ge 1$) iff $\exists m \in Q$ with $n \in E_m$ and $k \in K_m$ (since $M$ reads $1^n$ to some state $m$ and then $0^k$ from $m$ to $q$). Both $E_m$ and $K_m$ are unary regular languages whose emptiness, finiteness, and exact element lists (when finite) are effectively computable from $M$ via cycle detection on the `1`- and `0`-transitions. For each $m \in Q$ with $E_m \neq \emptyset$ and $K_m \neq \emptyset$:
   - **Subcase (B1): $K_m$ is infinite.** Then $\exists n \in E_m, \exists k \in K_m$ with $M_S(n)$ halting in $< k$ steps **iff $E_m \cap S \neq \emptyset$** (if $n \in E_m \cap S$ halts in $h(n)$ steps, choose $k \in K_m$ with $k > h(n)$; conversely, halting in $< k$ steps implies $n \in S$).
     - If $E_m$ is **infinite**: since $E_m$ is an infinite regular (hence infinite r.e.) set and $S$ is **simple** (Lemma 1), $E_m \cap S \neq \emptyset$ holds automatically — include edge $p \to p'$!
     - If $E_m$ is **finite**: query the $S$-oracle on each of the finitely many elements $n \in E_m$; if any $n \in S$, include edge $p \to p'$.
   - **Subcase (B2): $K_m$ is finite.** Let $k_{\max} := \max(K_m) \ge 1$. Because $M_S(n)$ runs for at least $n + 1$ steps before halting, "$M_S(n)$ halts in $< k$ steps for some $k \in K_m$" forces $n + 1 < k_{\max}$, i.e., $n \le k_{\max} - 2$. Check the finitely many $n \in E_m \cap \{0, \dots, k_{\max} - 2\}$ by simulating $M_S(n)$ for $k_{\max} - 1$ steps (if $k_{\max} = 1$, no $n$ qualifies); if any halts in $< k_{\max}$ steps, include edge $p \to p'$.

If no $(q, m)$ triggers Tests (A)–(B), omit edge $(p, p')$. Finally run BFS on the finite graph $H_S$ from $I$ to $T$.

Since every step terminates and makes only finitely many queries to the $S$-oracle, $\mathrm{MC}(X_S, \sigma) \le_T S$. Combined with Step 3 ($S \le_m \mathrm{MC}_{\mathcal{A}_0}(X_S, \sigma) \le_m \mathrm{MC}(X_S, \sigma)$), we conclude
$$\mathrm{MC}_{\mathcal{A}_0}(X_S, \sigma) \;\equiv_T\; \mathrm{MC}(X_S, \sigma) \;\equiv_T\; S \;\equiv_T\; B.$$
Because $0 <_T B <_T 0'$, $\mathrm{MC}(X_S, \sigma)$ is undecidable, yet cannot be r.e.-complete (if $0' \le_m \mathrm{MC}(X_S, \sigma)$, then $0' \le_T \mathrm{MC}(X_S, \sigma) \equiv_T B$, contradicting $B <_T 0'$). $\square$

---

## Proof of Corollary 2 (Devaney-Chaotic Variant)

Let $\Gamma_{\mathrm{ch}} := \{0, 1, \#, \S\}$ and let $X_S^{\mathrm{ch}} \subseteq \Gamma_{\mathrm{ch}}^{\mathbb{N}}$ be the one-sided subshift avoiding the **exact same** forbidden set $F_S$.
- **Effective and perfect:** Same proof as Lemma 2 (neither $0^\omega$ nor $1^\omega$ contains `#`).
- **Devaney chaotic** (`cs/0404021v4` L2617–2622): $X_S^{\mathrm{ch}}$ is infinite (contains $\{0, 1\}^{\mathbb{N}}$). For any $v, w \in \mathcal{L}(X_S^{\mathrm{ch}})$, no word of $F_S$ contains $\S$, so $v \S w 0^\omega \in X_S^{\mathrm{ch}}$ connects $[v]$ to $[w]$ under $\sigma^{|v|+1}$ (topological transitivity), and $(w \S)^\omega \in X_S^{\mathrm{ch}} \cap [w]$ is periodic (dense periodic points; sensitivity follows automatically by Banks et al.).
- **Degree $\equiv_T S$:** Lower bound is identical (Step 3). For the upper bound (Step 4), split words $w \in \Gamma_{\mathrm{ch}}^+$ on both `#` and `§`; augment the state of $H_S$ with a single bit $b \in \{0, 1\}$ recording whether the immediately preceding delimiter was `#` ($b = 1$) or `§` ($b = 0$). A segment $u \in \{0, 1\}^*$ is constrained to satisfy $\# u \# \notin F_S$ **only** on transitions from $b = 1$ to $b' = 1$ (read `#` on the right); transitions starting at $b = 0$ or ending at `§` ($b' = 0$) are unconstrained regular checks (since no word of $F_S$ contains `§`). Hence $\mathrm{MC}(X_S^{\mathrm{ch}}, \sigma) \equiv_T S$. $\square$
