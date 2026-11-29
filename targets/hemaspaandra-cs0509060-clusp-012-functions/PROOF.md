# Proof: Exact Characterization and Relativization of `0-1-2`-Valued Cluster Counting (`arXiv:cs/0509060v1` §6)

## 1. Definitions and Notation

We use the exact definitions from Hemaspaandra, Homan, and Kosub (`arXiv:cs/0509060v1`, §2 `corr.tex` ll. 1832–2078), with $\Sigma = \{0,1\}$ and lexicographic successor relation $a \prec_{\mathrm{lex}} b$ ($|a|=|b|$, $b$ immediately succeeds $a$ in lexicographic order; also written $\le_{\mathrm{lex}}$ for the linear order on $\Sigma^m$).

For a class $C \subseteq \{f : \Sigma^* \to \mathbb{N}\}$ and $k \in \mathbb{N}^+$, write $\{0,\dots,k\}\text{-F}$ for the set of all total functions $f : \Sigma^* \to \{0,\dots,k\}$; in particular $\mathrm{0\hbox{-}1\hbox{-}F} = \{0,1\}\text{-F}$ and $\mathrm{0\hbox{-}1\hbox{-}2\hbox{-}F} = \{0,1,2\}\text{-F}$. Write $\{1,2\}\text{-F}$ for total functions mapping $\Sigma^*$ to $\{1,2\}$.

Recall:
- $f \in \mathrm{CLU\#P}$ (`Definition d:clusp`) via $(p, M, b, t, \prec)$ if $p$ is a polynomial, $M$ is a $p$-balanced NPTM with $\#\mathrm{acc}_M(x) = f(x)$, $b, t \in \mathrm{FP}_t$ with $|b(x)| = |t(x)| = p(|x|)$, $\prec$ is a 3-argument polynomial-time predicate, and for every $x \in \Sigma^*$ there exists a bijection $h_x : \Sigma^{p(|x|)} \to \Sigma^{p(|x|)}$ with $h_x(b(x)) = 0^{p(|x|)}$, $h_x(t(x)) = 1^{p(|x|)}$, $\prec(x, y, z) \iff h_x(y) \prec_{\mathrm{lex}} h_x(z)$, and if $f(x) \neq 0$ then $h_x(\mathrm{acc}_M(x))$ is a lexicographic interval in $\Sigma^{p(|x|)}$.
- $f \in \mathrm{CLU\#P}_{\mathrm{free}}$ (`Definition d:cluspfree`) drops the requirement that $b, t \in \mathrm{FP}_t$ exist (keeping $h_x$, $\prec(x, y, z) \iff h_x(y) \prec_{\mathrm{lex}} h_x(z)$, and clustering).
- $f \in \mathrm{CLU\#P}_{\mathrm{circular}}$ (`Definition d:circular`) replaces the $\prec$ condition with
  $$\prec(x, y, z) \iff \bigl(h_x(y) \prec_{\mathrm{lex}} h_x(z) \;\lor\; (h_x(y) = 1^{p(|x|)} \land h_x(z) = 0^{p(|x|)})\bigr),$$
  while retaining that if $f(x) \neq 0$, $h_x(\mathrm{acc}_M(x))$ is a lexicographic interval in $\Sigma^{p(|x|)}$.

(Note that for $p(|x|) = 0$, $\Sigma^0 = \{\varepsilon\}$ has $0^0 = 1^0 = \varepsilon$; in $\mathrm{CLU\#P}_{\mathrm{circular}}$ the wrap-around disjunct makes $\prec(x, \varepsilon, \varepsilon)$ true, and every nonempty subset of $\{\varepsilon\}$ is $\{\varepsilon\}$.)

---

## 2. Main Lemma: $\mathrm{CLU\#P} \subseteq \mathrm{CLU\#P}_{\mathrm{circular}}$

**Lemma 1.** *$\mathrm{CLU\#P} \subseteq \mathrm{CLU\#P}_{\mathrm{circular}}$, and the inclusion relativizes to every oracle $O$.*

*Proof.* Let $f \in \mathrm{CLU\#P}$ via $(p, M, b, t, \prec)$. Define $\prec_{\mathrm{circ}}(x, y, z)$ for $|y| = |z| = p(|x|)$ by:
$$\prec_{\mathrm{circ}}(x, y, z) \iff \prec(x, y, z) \;\lor\; \bigl(y = t(x) \land z = b(x)\bigr).$$
Because $b, t \in \mathrm{FP}_t$ and $\prec$ is polynomial-time computable, $\prec_{\mathrm{circ}}$ is polynomial-time computable. For each $x \in \Sigma^*$, keep the same bijection $h_x$ from `Definition d:clusp`. Since $h_x(b(x)) = 0^{p(|x|)}$ and $h_x(t(x)) = 1^{p(|x|)}$, we have
$$(y = t(x) \land z = b(x)) \iff (h_x(y) = 1^{p(|x|)} \land h_x(z) = 0^{p(|x|)}),$$
so $(p, M, \prec_{\mathrm{circ}})$ satisfies Condition 1 of `Definition d:circular`. Conditions 2 and 3 hold identically via $M$ and $h_x$ (including at $p(|x|) = 0$, where $b(x) = t(x) = \varepsilon$). Every step relativizes to any oracle $O$. $\blacksquare$

*(Remark: Note that Lemma 1 is also stated in `cs/0509060v1` Proof of Theorem `t:free-circ-eq` ll. 2990–2991 and Theorem `t:circ_eq_regular_consequence` ll. 3190–3193; we prove it explicitly here to verify the $p(|x|) = 0$ and oracle details needed below.)*

---

## 3. Theorem 1: Exact Characterization for `0-1-2`-Valued Functions

**Theorem 1.** *For every integer $k \ge 2$, the following six statements are equivalent, and all equivalences relativize to every oracle $O$:*
1. $\mathrm{UP} = \mathrm{coUP}$.
2. $\mathrm{CLU\#P}_{\mathrm{free}} = \mathrm{CLU\#P} = \mathrm{CLU\#P}_{\mathrm{circular}}$.
3. $\mathrm{CLU\#P}_{\mathrm{free}} \cap \{0,\dots,k\}\text{-F} = \mathrm{CLU\#P} \cap \{0,\dots,k\}\text{-F}$.
4. $\mathrm{CLU\#P}_{\mathrm{free}} \cap \mathrm{0\hbox{-}1\hbox{-}2\hbox{-}F} = \mathrm{CLU\#P} \cap \mathrm{0\hbox{-}1\hbox{-}2\hbox{-}F}$.
5. $\mathrm{CLU\#P}_{\mathrm{free}} \cap \{1,2\}\text{-F} = \mathrm{CLU\#P} \cap \{1,2\}\text{-F}$.
6. $\mathrm{CLU\#P}_{\mathrm{free}} \cap \{1,2\}\text{-F} \subseteq \mathrm{CLU\#P}_{\mathrm{circular}}$.

*Proof.*
- $(1) \implies (2)$ is Theorem 6.1 (`t:model-collapse`, `corr.tex` ll. 2873–2962) of Hemaspaandra, Homan, and Kosub, whose proof relativizes directly to any oracle $O$.
- $(2) \implies (3) \implies (4) \implies (5)$ are immediate from $\mathrm{CLU\#P} \subseteq \mathrm{CLU\#P}_{\mathrm{free}}$ and $\{1,2\}\text{-F} \subseteq \mathrm{0\hbox{-}1\hbox{-}2\hbox{-}F} \subseteq \{0,\dots,k\}\text{-F}$ for every $k \ge 2$.
- $(5) \implies (6)$ follows immediately from Lemma 1 ($\mathrm{CLU\#P} \subseteq \mathrm{CLU\#P}_{\mathrm{circular}}$).
- $(6) \implies (1)$: Let $L \in \mathrm{coUP}$ be arbitrary, so $\overline{L} \in \mathrm{UP}$. Notice that in Hemaspaandra, Homan, and Kosub's proof of Theorem 6.2 (`t:free-circ-eq`, `corr.tex` ll. 2992–3030), their constructed witness function $f_L(x) = \#\mathrm{acc}_U(x)$ already takes values solely in $\{1, 2\} \subseteq \mathrm{0\hbox{-}1\hbox{-}2\hbox{-}F}$; we directly reuse that construction and explicitly cover the $p'(|x|) \in \{0, 1\}$ cases so the implication holds unconditionally for any polynomial $p'$. Fix a polynomial $p$ and a $p$-balanced NPTM $U'$ deciding $\overline{L}$ such that for every $x \in \Sigma^*$, $|\mathrm{acc}_{U'}(x)| \le 1$; replacing $p(n)$ by $p(n)+2$ and requiring accepting paths of $U'$ to end in `01`, we may assume $p(n) \ge 2$ for all $n \ge 0$ and $0^{p(|x|)}, 1^{p(|x|)} \notin \mathrm{acc}_{U'}(x)$ for all $x \in \Sigma^*$.

  Define the $p$-balanced NPTM $U$ that on input $x$ runs $U'(x)$, except that on path $1^{p(|x|)}$ it unconditionally accepts. Then for every $x \in \Sigma^*$,
  $$f_L(x) := \#\mathrm{acc}_U(x) = \begin{cases} 1 & \text{if } x \in L \ (\mathrm{acc}_{U'}(x) = \emptyset), \\ 2 & \text{if } x \notin L \ (|\mathrm{acc}_{U'}(x)| = 1). \end{cases}$$
  Thus $f_L \in \{1,2\}\text{-F} \subseteq \mathrm{0\hbox{-}1\hbox{-}2\hbox{-}F}$.

  Define the polynomial-time predicate $\prec(x, y, z)$ for $|y| = |z| = p(|x|)$ by:
  - $\{y, z\} \cap \mathrm{acc}_{U'}(x) = \emptyset$ and either (a) $y \prec_{\mathrm{lex}} z$ or (b) $(\exists w \in \mathrm{acc}_{U'}(x))[y \prec_{\mathrm{lex}} w \prec_{\mathrm{lex}} z]$, or
  - $y = 1^{p(|x|)}$ and $z \in \mathrm{acc}_{U'}(x)$.

  Note that clause (b) is polynomial-time decidable because for any $y, z \in \Sigma^{p(|x|)}$, there is a string $w$ satisfying $y \prec_{\mathrm{lex}} w \prec_{\mathrm{lex}} z$ if and only if $z = \mathrm{succ}_{\mathrm{lex}}(\mathrm{succ}_{\mathrm{lex}}(y))$, in which case $w = \mathrm{succ}_{\mathrm{lex}}(y)$ is unique and we simply test $w \in \mathrm{acc}_{U'}(x)$. For each $x$:
  - If $x \in L$, $\mathrm{acc}_{U'}(x) = \emptyset$, so $\prec(x, \cdot, \cdot)$ is $\prec_{\mathrm{lex}}$, and $\mathrm{acc}_U(x) = \{1^{p(|x|)}\}$ is the singleton cluster at the top element $1^{p(|x|)}$.
  - If $x \notin L$, $\mathrm{acc}_{U'}(x) = \{w^*\}$ for a unique $w^* \in \Sigma^{p(|x|)} \setminus \{1^{p(|x|)}\}$. Then $\prec(x, \cdot, \cdot)$ defines the total linear order $h_x^{-1}(0^{p(|x|)}) \to \cdots \to 1^{p(|x|)} \to w^*$ obtained by deleting $w^*$ from $\le_{\mathrm{lex}}$ and placing it immediately after $1^{p(|x|)}$, under which $\mathrm{acc}_U(x) = \{1^{p(|x|)}, w^*\}$ is a 2-element contiguous cluster at the top.
  Hence $f_L \in \mathrm{CLU\#P}_{\mathrm{free}} \cap \{1,2\}\text{-F}$.

  By (6), $f_L \in \mathrm{CLU\#P}_{\mathrm{circular}}$, witnessed by some polynomial $p'$, $p'$-balanced NPTM $M'$, circular predicate $\prec'$, and bijections $\{h'_x\}$. Note that for any $x$ with $p'(|x|) = 0$, we would have $\#\mathrm{acc}_{M'}(x) \le 2^0 = 1$, forcing $f_L(x) = 1$ and $x \in L$.

  Now construct an NPTM $N$ witnessing $L \in \mathrm{UP}$:
  - On input $x$, if $p'(|x|) = 0$, $N$ deterministically accepts on its sole path (since $f_L(x) \le 2^0 \implies f_L(x) = 1 \implies x \in L$).
  - Otherwise $p'(|x|) \ge 1$. $N$ nondeterministically guesses $(y, z, w) \in (\Sigma^{p'(|x|)})^3$ and accepts on that path if and only if
    $$z \in \mathrm{acc}_{M'}(x), \quad y \notin \mathrm{acc}_{M'}(x), \quad w \notin \mathrm{acc}_{M'}(x), \quad \prec'(x, y, z), \quad \prec'(x, z, w).$$
  We verify correctness for both $p'(|x|) = 1$ and $p'(|x|) \ge 2$:
  - If $x \notin L$, then $|\mathrm{acc}_{M'}(x)| = f_L(x) = 2$. Since $p'(|x|) \ge 1$ and $f_L(x) = 2$, $\mathrm{acc}_{M'}(x)$ forms a 2-element contiguous interval on the cycle $( \Sigma^{p'(|x|)}, \prec'(x, \cdot, \cdot) )$:
    - if $p'(|x|) = 1$, then $|\Sigma^{p'(|x|)}| = 2$ and every path accepts, so no rejecting $(y, w)$ exists;
    - if $p'(|x|) \ge 2$, then each of the two accepting paths $z \in \mathrm{acc}_{M'}(x)$ has the other accepting path as either its unique $\prec'$-predecessor or its unique $\prec'$-successor, so no $z \in \mathrm{acc}_{M'}(x)$ has both $y \notin \mathrm{acc}_{M'}(x)$ and $w \notin \mathrm{acc}_{M'}(x)$.
    Thus $\#\mathrm{acc}_N(x) = 0$.
  - If $x \in L$, then $|\mathrm{acc}_{M'}(x)| = f_L(x) = 1$, say $\mathrm{acc}_{M'}(x) = \{z^*\}$. Since $p'(|x|) \ge 1$, $|\Sigma^{p'(|x|)}| \ge 2$, so every element of the cycle has a unique $\prec'$-predecessor $y \neq z^*$ and a unique $\prec'$-successor $w \neq z^*$ (for $p'(|x|)=1$, $y = w$ is the single rejecting path, and both $\prec'(x,y,z^*)$ and $\prec'(x,z^*,y)$ hold on the 2-cycle!). Hence $(y, z^*, w)$ is the unique accepting path of $N(x)$, giving $\#\mathrm{acc}_N(x) = 1$.

  Therefore $N$ witnesses $L \in \mathrm{UP}$. Since $L \in \mathrm{coUP}$ was arbitrary, $\mathrm{coUP} \subseteq \mathrm{UP}$, whence $\mathrm{UP} = \mathrm{coUP}$. Every step of the reduction and verification uses only black-box queries to $O$, so all equivalences relativize to every oracle $O$. $\blacksquare$

*(Note on `Theorem 6.3` vs `0-1-2`-valued functions: Notice that `0-1-F` only tests whether an accepting set of size $\le 1$ is clustered, which holds in every linear order (`prec_lex` suffices), whereas `{1, 2}` already introduces the boundary obstruction noticed in `corr.tex` ll. 3064–3069 in a way that enables the `coUP` encoding of `t:free-circ-eq`!)*

---

## 4. Theorem 2: Relativization Both Ways for `0-1-2`-Valued Functions

**Theorem 2.** *Both outcomes of the `0-1-2`-valued question in `cs/0509060v1` §6 (`L3063`) hold in relativized worlds:*
1. *For $B = \mathrm{TQBF}$, $\mathrm{UP}^B = \mathrm{coUP}^B = \mathrm{PSPACE}$, and hence $\mathrm{CLU\#P}_{\mathrm{free}}^B \cap \mathrm{0\hbox{-}1\hbox{-}2\hbox{-}F} = \mathrm{CLU\#P}^B \cap \mathrm{0\hbox{-}1\hbox{-}2\hbox{-}F}$.*
2. *There exists a recursive oracle $A$ such that $\mathrm{UP}^A \neq \mathrm{coUP}^A$, and hence $\mathrm{CLU\#P}_{\mathrm{free}}^A \cap \mathrm{0\hbox{-}1\hbox{-}2\hbox{-}F} \supsetneq \mathrm{CLU\#P}^A \cap \mathrm{0\hbox{-}1\hbox{-}2\hbox{-}F}$ (explicitly witnessed by a $\{1,2\}$-valued function $f_{L_A}$).*

*Proof.* Part 1 is immediate from Theorem 1 (relativized to $B = \mathrm{TQBF}$), since $\mathrm{P}^{\mathrm{TQBF}} = \mathrm{UP}^{\mathrm{TQBF}} = \mathrm{coUP}^{\mathrm{TQBF}} = \mathrm{PSPACE}$.

For Part 2, we give a self-contained finite-extension diagonalization constructing a recursive oracle $A \subseteq \{0,1\}^*$ satisfying $|A \cap \{0,1\}^n| \le 1$ for all $n \ge 0$ such that
$$L_A := \{ 1^n : A \cap \{0,1\}^n = \emptyset \} \in \mathrm{coUP}^A \setminus \mathrm{UP}^A.$$
First observe that $\overline{L_A} = \{x \in \Sigma^* : x \neq 1^{|x|} \text{ or } A \cap \{0,1\}^{|x|} \neq \emptyset\} \in \mathrm{UP}^A$: on input $x \in \Sigma^*$, define a balanced polynomial-time NPTM $M_{\overline{L_A}}^A$ guessing $u \in \{0,1\}^{|x|}$ as follows:
- If $x \neq 1^{|x|}$ (which implies $|x| \ge 1$, since $\varepsilon = 1^0$), $M_{\overline{L_A}}^A$ deterministically accepts on the single canonical path $u = 0^{|x|}$ and rejects on all other paths $u \neq 0^{|x|}$, yielding $\#\mathrm{acc}_{M_{\overline{L_A}}^A}(x) = 1$.
- If $x = 1^n$ ($n = |x| \ge 0$), $M_{\overline{L_A}}^A$ queries $u \in A$ along path $u \in \{0,1\}^n$ and accepts iff $u \in A$. Because $|A \cap \{0,1\}^n| \le 1$ for all $n$, this yields $1$ accepting path if $A \cap \{0,1\}^n \neq \emptyset$ and $0$ accepting paths if $A \cap \{0,1\}^n = \emptyset$.

Hence $M_{\overline{L_A}}^A$ has at most one accepting path on every $x \in \Sigma^*$ and decides $\overline{L_A}$, so $L_A \in \mathrm{coUP}^A$.

Now let $\{(N_i, p_i)\}_{i \ge 1}$ be an effective enumeration of all oracle polynomial-time NPTMs with polynomial time bounds $p_i(n) = n^i + i$ (each machine appearing infinitely often with arbitrarily large polynomial bounds if desired). We build $A$ in stages $i = 1, 2, \dots$, maintaining a finite length cutoff $\ell_{i-1}$ such that $A$ is already completely decided on $\Sigma^{<\ell_{i-1}}$ ($\ell_0 = 2$).

At stage $i$, pick an integer $n_i \ge \ell_{i-1}$ large enough that $p_i(n_i) < 2^{n_i}$ (e.g., $n_i = \max(\ell_{i-1}, (i+2)^2)$). Fix $A$ to be empty on all lengths $m$ with $\ell_{i-1} \le m < n_i$, and tentatively set $A \cap \{0,1\}^{n_i} = \emptyset$. Simulate $N_i^A(1^{n_i})$ across all computation paths (which makes at most $p_i(n_i)$ queries per path and cannot query strings of length $> p_i(n_i)$):
- **Case 1:** $N_i^A(1^{n_i})$ has $0$ accepting paths. Keep $A \cap \{0,1\}^{n_i} = \emptyset$. Then $1^{n_i} \in L_A$ while $1^{n_i} \notin L(N_i^A)$.
- **Case 2:** $N_i^A(1^{n_i})$ has $\ge 2$ accepting paths. Keep $A \cap \{0,1\}^{n_i} = \emptyset$. Then $N_i^A$ fails to be a $\mathrm{UP}^A$ machine (it has $\ge 2$ accepting paths on $1^{n_i}$).
- **Case 3:** $N_i^A(1^{n_i})$ has a unique accepting path $\rho_0$. Since $\rho_0$ runs in time $\le p_i(n_i) < 2^{n_i}$, $\rho_0$ queries at most $p_i(n_i)$ strings of length $n_i$. Choose the lexicographically least $w^* \in \{0,1\}^{n_i}$ not queried along $\rho_0$, and set $A \cap \{0,1\}^{n_i} = \{w^*\}$. Because $w^*$ was never queried on $\rho_0$, $\rho_0$ remains an accepting path of $N_i^A(1^{n_i})$, so $1^{n_i} \in L(N_i^A)$, whereas $A \cap \{0,1\}^{n_i} \neq \emptyset$ implies $1^{n_i} \notin L_A$.

In all cases, set $\ell_i = p_i(n_i) + 1$ and set $A \cap \{0,1\}^m = \emptyset$ for all $n_i < m < \ell_i$, freezing all queries of length $\le p_i(n_i)$. Thus $N_i^A$ cannot be a $\mathrm{UP}^A$ machine deciding $L_A$. Because stage $i$ is finite and computable, $A$ is recursive, $L_A \in \mathrm{coUP}^A \setminus \mathrm{UP}^A$, and by Theorem 1 (relativized to $A$), the witness $f_{L_A}$ satisfies $f_{L_A} \in (\mathrm{CLU\#P}_{\mathrm{free}}^A \cap \mathrm{0\hbox{-}1\hbox{-}2\hbox{-}F}) \setminus \mathrm{CLU\#P}^A$. $\blacksquare$

---

## 5. Summary and Open Scope

The `arXiv:cs/0509060v1` §6 (`L3063–3069`) question asking whether `Theorem 6.3` holds for `0-1-2`-valued functions is completely answered:
- Unlike `0-1-F` (where `Theorem 6.3` holds unconditionally), equality on `0-1-2-F` (even on `{1,2}-F`) holds **if and only if** $\mathrm{UP} = \mathrm{coUP}$, and hence is equivalent to the full collapse $\mathrm{CLU\#P}_{\mathrm{free}} = \mathrm{CLU\#P} = \mathrm{CLU\#P}_{\mathrm{circular}}$.
- This equivalence relativizes and holds relative to $B = \mathrm{TQBF}$ while failing relative to an explicit recursive oracle $A$, so no relativizing proof can settle it unconditionally in either direction.
- The separate question (`L3034–3038`) of whether $\mathrm{CLU\#P} = \mathrm{CLU\#P}_{\mathrm{circular}}$ alone already implies $\mathrm{UP} = \mathrm{coUP}$ remains open (noting that burying a single $\mathrm{coUP}$-rejecting witness between two fixed $\mathrm{FP}_t$ boundaries inside a linear $\mathrm{CLU\#P}$ order requires knowing whether the witness exists when checking adjacency of those two boundary paths, which is why the free-endpoint argument of Theorem 1 does not immediately adapt to `CLU#P_circular`).
