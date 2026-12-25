# Proof: Counterexample to the Hypercollapseness + Weak Overlap Confluence Conjecture in Infinitary Combinatory Logic

**Source:** Paula Severi and Fer-Jan de Vries, *Meaningless Sets in Infinitary Combinatory Logic*, *RTA 2012*, *LIPIcs* **15**:288–304, [`doi:10.4230/LIPIcs.RTA.2012.288`](https://doi.org/10.4230/LIPIcs.RTA.2012.288), Definitions 3.1–3.11 (pp. 291–292), Definition 4.1 (p. 294), Definition 7.1 (p. 299), Theorem 7.4 (pp. 299–300), Theorem 7.6 (p. 301), and Section 8 (p. 302).

---

## 1. Preliminaries & Conventions

We use the exact syntax and rules of Severi & de Vries (2012):
- Applicative terms $CL^\infty$ (coinductive over $x, K, S$, binary application written by juxtaposition) and $CL^\infty_\bot$ (adding constant $\bot$).
- $w$-reduction rules: $K M N \to_w M$ and $S M N P \to_w M P (N P)$. Strongly convergent reduction is denoted $\twoheadrightarrow_w$; finite $w$-reduction is $\to_w^*$; head $w$-reduction (Definition 2.5, p. 291) is $\to_h$ (and finite head reduction $\to_h^*$).
- Standard abbreviations (p. 290):
  $$I := SKK, \qquad \Omega := SII(SII).$$
- A *collapsing redex* is a term of the form $KPQ$. A term $M \in CL^\infty$ is *hypercollapsing* ($M \in \mathcal{H}$, Definition 3.1) if every $w$-reduct of $M$ can $w$-reduce to a collapsing redex. A term $M \in CL^\infty$ is *rootactive* ($M \in \mathcal{R}$, Definition 3.4) if every $w$-reduct of $M$ can $w$-reduce to a $K$- or $S$-redex. (Explicitly, $\Omega \in \mathcal{R} \setminus \mathcal{H}$, p. 292.)
- Note the standard property of head reduction in left-linear orthogonal $CL^\infty$: if $M \twoheadrightarrow_w N$ and $N$ has a finite head shape (specifically $N \in \{K, S, KP, SP, KPQ, SPQ\}$), then there is a finite head reduction $M \to_h^* N'$ matching that head shape, followed by strongly convergent internal reductions inside the arguments of $N'$. (Indeed, since $d(M_\xi, N) \to 0$, at some finite ordinal step the depth-$d$ prefix agrees with $N$, and standardizing the finite prefix of steps that contribute to the root-to-head spine yields a finite head reduction to a term with the same head symbol and spine arity.)
- Also recall **Theorem 3.12** (p. 292): since $\mathcal{H}$ is a meaningless set (satisfying hypercollapseness, closure under $w$-reduction, indiscernibility, and overlap), $(CL^\infty, \twoheadrightarrow_w)$ is confluent modulo $\mathcal{H}$: whenever $L_1 \twoheadleftarrow_w M \twoheadrightarrow_w L_2$, there exist $P, Q \in CL^\infty$ with $L_1 \twoheadrightarrow_w P \stackrel{\mathcal{H}}{=} Q \twoheadleftarrow_w L_2$.
- **Definition 7.1 (Weak Overlap, p. 299):** $U \subseteq CL^\infty$ satisfies weak overlap if for all $M, N, P \in CL^\infty$:
  1. If $K$ or $KM \in U$ then $KMN \in U$.
  2. If $S$ or $SM \in U$ then $SMN \in U$ or $SMNP \in U$.
  3. If $SMN \in U$ then $SMNP \in U \cup \mathcal{R}$ or $SMNP \to_w MP(NP) \twoheadrightarrow_w WP$ and $W \in U \cap (\mathcal{AR} \cup \mathcal{A}^\infty)$.

---

## 2. Construction of the Counterexample Set $U$

Define the closed term
$$W_0 := S\,(K\,(SII))\,(K\,(SII)),$$
where $I = SKK$, and define
$$U := \mathcal{H} \;\cup\; \{ M \in CL^\infty \mid M \twoheadrightarrow_w W_0 \}.$$

### Elementary properties of $W_0$
- **($W_0$-NF):** Writing out $W_0 = ((S\,(K\,((S\,((S\,K)\,K))\,((S\,K)\,K))))\,(K\,((S\,((S\,K)\,K))\,((S\,K)\,K))))$, every occurrence of $K$ has at most $1$ argument and every occurrence of $S$ has at most $2$ arguments. Hence $W_0$ is a finite **$w$-normal form** (no $w$-redex occurs anywhere in $W_0$).
- **($W_0$-subterms):** Every proper subterm of $W_0$ is a finite $w$-normal form strictly smaller than $W_0$ (belonging to $\{S, K, SK, I, SI, SII, K(SII), S(K(SII))\}$). Hence no proper subterm of $W_0$ is in $\mathcal{H}$ or equals $W_0$, so **no proper subterm of $W_0$ lies in $U$**.
- **($W_0$-finite-reach):** For any $M \in CL^\infty$, if $M \twoheadrightarrow_w W_0$, then in fact $M \to_w^* W_0$ in finitely many steps. (Indeed, the deepest leaves of $W_0$ sit at depth $7$ — the `S` and `K` inside the left `K(SII)` — so by the Compression Lemma to length $\le \omega$, reaching $d(M_N, W_0) < 2^{-7}$ at some finite step $N$ forces $M_N = W_0$ in $N$ finite steps!)
- **($W_0$-step):** For every term $P \in CL^\infty$,
  $$W_0\,P = S\,(K\,(SII))\,(K\,(SII))\,P \to_w (K\,(SII)\,P)\,(K\,(SII)\,P) \to_w SII\,(K\,(SII)\,P) \to_w SII\,(SII) = \Omega.$$

---

## 3. The $\mathcal{O}^*$-Invariant & Non-Applicability Lemmas

Define
$$\mathcal{Z}_0 := \{ M \in CL^\infty \mid M \twoheadrightarrow_w SII \},$$
and define the single-shape set
$$\mathcal{O}^* := \{ Z_0\,Z_1\,R_1 \cdots R_m \mid m \ge 0,\; Z_0, Z_1 \in \mathcal{Z}_0,\; R_1, \dots, R_m \in CL^\infty \}.$$
For each fixed $m \ge 0$, write $\mathcal{O}^*_m$ for the slice of $\mathcal{O}^*$ with exactly $m$ trailing arguments $R_1, \dots, R_m$.

**Lemma 1 (Closedness of $\mathcal{Z}_0$ and Head Shapes).**
1. *$\mathcal{Z}_0$ is closed under $\twoheadrightarrow_w$ (if $M \in \mathcal{Z}_0$ and $M \twoheadrightarrow_w M'$, then $M' \in \mathcal{Z}_0$).*
2. *Every $Z \in \mathcal{Z}_0$ has head $K$ with $\ge 2$ arguments or head $S$ with $\ge 2$ arguments (in particular, $Z$ cannot be a variable, have an infinite left spine, or lie in $\{K, S, KP, SP\}$). Moreover, $Z \to_h^* S I_1 I_2$ for some $I_1, I_2 \in CL^\infty$ with $I_1, I_2 \twoheadrightarrow_w I$.*

*Proof.*
1. Observe that $SII = S(SKK)(SKK)$ is a finite $w$-normal form whose proper subterms $\{S, K, SK, I, SI\}$ are all finite $w$-normal forms (containing no $w$-redexes), so neither $SII$ nor any proper subterm of $SII$ lies in $\mathcal{H}$. If $M \twoheadrightarrow_w SII$ and $M \twoheadrightarrow_w M'$, Theorem 3.12 yields $P, Q \in CL^\infty$ with $SII \twoheadrightarrow_w P \stackrel{\mathcal{H}}{=} Q \twoheadleftarrow_w M'$. Since $SII$ is a $w$-NF, $P = SII$; since no subterm of $SII$ lies in $\mathcal{H}$, $Q = SII$; hence $M' \twoheadrightarrow_w SII$, i.e., $M' \in \mathcal{Z}_0$.
2. By head standardization on $Z \twoheadrightarrow_w SII$ (since $SII$ has head $S$ and arity $2$), $Z \to_h^* S I_1 I_2$ with $I_1, I_2 \twoheadrightarrow_w I$. In particular, $Z$ cannot be a variable or lie in $\{K, S, KP, SP\}$ (all are head-normal forms not matching $S I_1 I_2$), nor can $Z$ have an infinite left spine (an infinite left spine has no head redex at all, so it cannot head-reduce to $S I_1 I_2$). Thus $Z$ has head $K$ or $S$ with arity $\ge 2$. $\square$

**Lemma 2 (Closure, Exclusion, and Rootactiveness of $\mathcal{O}^*$).**
1. *Every $T \in \mathcal{O}^*$ has head $K$ or $S$ with arity $\ge 3$. In particular, $\mathcal{O}^* \cap \{K, S, KP, SP, KPQ, SPQ\} = \emptyset$ (and $\mathcal{O}^*$ is disjoint from $W_0$ and all $8$ of its proper subterms).*
2. *For every $m \ge 0$, $\mathcal{O}^*_m$ is closed under strongly convergent $\twoheadrightarrow_w$.*
3. *For every $T \in \mathcal{O}^*_0$, we have $T \in \mathcal{R}$ (rootactive); for every $T \in \mathcal{O}^*$, $T$ is not a $w$-normal form.*
4. *For any $M, N \in CL^\infty$ with $M \twoheadrightarrow_w K(SII)$ and $N \twoheadrightarrow_w K(SII)$, any $k \ge 1$, and any $A_1, \dots, A_k \in CL^\infty$, the one-step head reduct $(M A_1)(N A_1) A_2 \cdots A_k$ of $S\,M\,N\,A_1 \cdots A_k$ lies in $\mathcal{O}^*_{k-1}$. In particular, for $k = 1$, $S\,M\,N\,A_1 \in \mathcal{R}$.*

*Proof.*
1. Let $T = Z_0 Z_1 R_1 \cdots R_m \in \mathcal{O}^*_m$. By Lemma 1(2), $Z_0$ has head $K$ or $S$ with arity $a \ge 2$, so $T$ has the same head with arity $a + 1 + m \ge 3$. All terms in $\{K, S, KP, SP, KPQ, SPQ\}$ (which includes $W_0$ and all $8$ of its proper subterms) have head arity $\le 2$.
2. First check 1-step reduction $T \to_w T'$ for $T = Z_0 Z_1 R_1 \cdots R_m \in \mathcal{O}^*_m$.
   - If the contracted redex lies strictly inside $Z_0$, $Z_1$, or some $R_i$, then $Z_0', Z_1' \in \mathcal{Z}_0$ by Lemma 1(1), so $T' \in \mathcal{O}^*_m$.
   - Otherwise the contracted redex overlaps $Z_0$ and $Z_1 R_1 \cdots R_m$. By Lemma 1(2), $Z_0$ has head $K$ or $S$ with arity $a \ge 2$. Any $K$-redex with head in $Z_0$ uses only $2$ arguments (so lies strictly inside $Z_0$), and any $S$-redex with $a \ge 3$ lies strictly inside $Z_0$. Hence the only overlapping case is $Z_0 = S A B$ ($a = 2$) contracting $S A B Z_1 \to_w (A Z_1)(B Z_1)$, giving $T' = (A Z_1)(B Z_1) R_1 \cdots R_m$. Since $S A B = Z_0 \twoheadrightarrow_w SII$ has no head redex, $A, B \twoheadrightarrow_w I$, so $A Z_1, B Z_1 \twoheadrightarrow_w I(SII) = SKK(SII) \to_w K(SII)(K(SII)) \to_w SII$. Thus $A Z_1, B Z_1 \in \mathcal{Z}_0$, so $T' \in \mathcal{O}^*_m$.

   For arbitrary strongly convergent $T \twoheadrightarrow_w T'$, compress the reduction to a sequence $(T_n)_{n \le \omega}$ of length $\le \omega$ (Compression Lemma, p. 290). By induction on finite $n$, every $T_n = Z_0^{(n)} Z_1^{(n)} R_1^{(n)} \cdots R_m^{(n)}$ lies in $\mathcal{O}^*_m$ (with the same $m$). If the length is finite, we are done. If the length is $\omega$, strong convergence gives redex depths $d_n \to \infty$, so there exists finite $N$ such that $d_n > m + 1$ for all $n \ge N$. Since the roots of $Z_0^{(n)}, Z_1^{(n)}, R_1^{(n)}, \dots, R_m^{(n)}$ sit at depths $\le m + 1$, every step for $n \ge N$ takes place strictly inside one of $Z_0^{(N)}, Z_1^{(N)}, R_1^{(N)}, \dots, R_m^{(N)}$. Thus the limit has the form $T' = Z_0' Z_1' R_1' \cdots R_m'$ with $Z_0^{(N)} \twoheadrightarrow_w Z_0'$ and $Z_1^{(N)} \twoheadrightarrow_w Z_1'$. By Lemma 1(1), $Z_0', Z_1' \in \mathcal{Z}_0$, so $T' \in \mathcal{O}^*_m$.
3. For $T = Z_0 Z_1 R_1 \cdots R_m \in \mathcal{O}^*_m$, Lemma 1(2) yields $Z_0 \to_h^* S I_1 I_2$, so $T \to_h^* S I_1 I_2 Z_1 R_1 \cdots R_m$, a head $S$-redex (and a root $S$-redex when $m = 0$). In particular, $T$ is not a $w$-normal form, and when $m = 0$, part (2) ensures every $w$-reduct of $T$ also lies in $\mathcal{O}^*_0$ and therefore reduces to a root $S$-redex, so $T \in \mathcal{R}$.
4. We have $S M N A_1 \cdots A_k \to_w (M A_1)(N A_1) A_2 \cdots A_k$, and $M A_1, N A_1 \twoheadrightarrow_w K(SII) A_1 \to_w SII$, so $M A_1, N A_1 \in \mathcal{Z}_0$ and $(M A_1)(N A_1) A_2 \cdots A_k \in \mathcal{O}^*_{k-1}$. For $k = 1$, consider any strongly convergent $w$-reduct $Q$ of $S M N A_1$: if the root $S$-redex is never contracted, then $Q = S M' N' A'_1$ is already a root $S$-redex; if the root $S$-redex is first contracted at some step, it yields $(M' A'_1)(N' A'_1)$ with $M \twoheadrightarrow_w M'$ and $N \twoheadrightarrow_w N'$. Since $K(SII)$ is a finite $w$-NF with no $\mathcal{H}$-subterms, Theorem 3.12 gives $M', N' \twoheadrightarrow_w K(SII)$, so $(M' A'_1)(N' A'_1) \in \mathcal{O}^*_0$, and the remaining steps keep $Q \in \mathcal{O}^*_0$ by part (2). By part (3), $Q$ reduces to a root $S$-redex. Hence $S M N A_1 \in \mathcal{R}$. $\square$

**Lemma 3 (Non-Applicability Property `★`).**
1. *$K, S, KM, SM \notin U$ for all $M \in CL^\infty$.*
2. *If $SMN \in U$, then $M \twoheadrightarrow_w K(SII)$ and $N \twoheadrightarrow_w K(SII)$.*
3. *For every $T \in U$, every $k \ge 1$, and every $A_1, \dots, A_k \in CL^\infty$, the term $T\,A_1 \cdots A_k$ cannot $\twoheadrightarrow_w$-reduce to any term in $\{K, S, KP, SP, KPQ, SPQ\}$. In particular, $T\,A_1 \cdots A_k \notin U$.*

*Proof.*
1. Every $w$-reduct of $K, S, KM, SM$ has head $K$ or $S$ with at most $1$ argument, so it is neither a collapsing redex $KPQ$ nor $W_0$. Thus none lies in $\mathcal{H}$ or reduces to $W_0$.
2. Every $w$-reduct of $SMN$ has the form $S M' N'$ with $M \twoheadrightarrow_w M'$ and $N \twoheadrightarrow_w N'$ (no head redex exists). Thus $SMN \notin \mathcal{H}$ (it can never reduce to a collapsing redex $KPQ$). Since $SMN \in U$, we must have $SMN \twoheadrightarrow_w W_0 = S(K(SII))(K(SII))$, hence $M \twoheadrightarrow_w K(SII)$ and $N \twoheadrightarrow_w K(SII)$.
3. Suppose for contradiction that $T A_1 \cdots A_k \twoheadrightarrow_w L \in \{K, S, KP, SP, KPQ, SPQ\}$. By standardization, there is a finite head reduction $T A_1 \cdots A_k \to_h^n L'$ where $L'$ has the same head shape as $L$ (hence also belongs to $\{K, S, KP, SP, KPQ, SPQ\}$). We induct on $n$:
   - **$n = 0$:** $T A_1 \cdots A_k = L'$. Since $k \ge 1$, $L'$ cannot be $K$ or $S$. If $L' \in \{KP, SP\}$ (so $k = 1$), then $T \in \{K, S\}$, contradicting (1). If $L' \in \{KPQ, SPQ\}$, then $T \in \{K, S, KP, SP\}$, contradicting (1).
   - **$n > 0$:** Consider the first head step of $T A_1 \cdots A_k \to_h^n L'$.
     - *Case A:* The step occurs inside $T$, i.e., $T \to_h T'$ and $T' A_1 \cdots A_k \to_h^{n-1} L'$. Since $U$ is closed under $w$-reduction (Theorem 1(2) below — proven independently of Lemma 3!), $T' \in U$, contradicting the IH.
     - *Case B:* The step is at the root using a $K$-redex whose head is inside $T$: then either $T \in \{K, KP\}$ (contradicting (1)), or $T = KPQ$ with $T A_1 \cdots A_k \to_h P A_1 \cdots A_k$. In the last case, since $T \in U$ and $T \to_h P$, we have $P \in U$, and $P A_1 \cdots A_k \to_h^{n-1} L'$, contradicting the IH.
     - *Case C:* The step is at the root using an $S$-redex whose head is inside $T$: then either $T \in \{S, SM\}$ (contradicting (1)), or $T = SMN$ with $T \in U$. By part (2), $M \twoheadrightarrow_w K(SII)$ and $N \twoheadrightarrow_w K(SII)$. By Lemma 2(4), the very first head reduct $(M A_1)(N A_1) A_2 \cdots A_k$ lies in $\mathcal{O}^*_{k-1}$. By Lemma 2(2), every subsequent head reduct stays in $\mathcal{O}^*_{k-1}$, which is disjoint from $\{K, S, KP, SP, KPQ, SPQ\}$ by Lemma 2(1), contradicting that we reach $L'$.

   Finally, $T A_1 \cdots A_k \notin U$: membership in $\mathcal{H}$ would imply reducing to some $KPQ$, and reducing to $W_0$ would imply reducing to a term of shape $SPQ$, both ruled out above. $\square$

*(Check circularity: Theorem 1(2), closure of $U$ under $\twoheadrightarrow_w$, uses only Theorem 3.12 and the fact that $W_0$ is a $w$-normal form with no $\mathcal{H}$-subterms — zero dependence on Lemma 3!)*

---

## 4. Verification of All Axioms & Failure of Confluence

**Theorem 1 (Main Counterexample).** *The set $U := \mathcal{H} \cup \{M \in CL^\infty \mid M \twoheadrightarrow_w W_0\}$ satisfies:*
1. *Hypercollapseness ($\mathcal{H} \subseteq U$);*
2. *Closure under $w$-reduction ($M \in U \wedge M \twoheadrightarrow_w N \implies N \in U$);*
3. *Closure under $w$-expansion ($N \in U \wedge M \twoheadrightarrow_w N \implies M \in U$);*
4. *Indiscernibility ($M \xleftrightarrow{U} N \implies (M \in U \iff N \in U)$);*
5. *Closure under $w\bot_U$-expansion from $\bot$ ($M \in CL^\infty \wedge M \twoheadrightarrow_{w\bot_U} \bot \implies M \in U$);*
6. *Closure under substitution ($M \in U \implies M\sigma \in U$);*
7. *Weak overlap (Definition 7.1 verbatim).*

*Yet $(CL^\infty_\bot, \twoheadrightarrow_{w\bot_U})$ is **not** confluent.*

*Proof.*
1. **Hypercollapseness:** Immediate from $\mathcal{H} \subseteq U$.
2. **Closure under $w$-reduction:** Let $M \in U$ and $M \twoheadrightarrow_w N$.
   - If $M \in \mathcal{H}$, then $N \in \mathcal{H} \subseteq U$ by Definition 3.1.
   - If $M \twoheadrightarrow_w W_0$, then by Theorem 3.12 (confluence modulo $\mathcal{H}$), there exist $P, Q \in CL^\infty$ with $W_0 \twoheadrightarrow_w P \stackrel{\mathcal{H}}{=} Q \twoheadleftarrow_w N$. Since $W_0$ is a $w$-normal form, $P = W_0$. Since no subterm of $W_0$ lies in $\mathcal{H}$, $Q = W_0$. Hence $N \twoheadrightarrow_w W_0$, so $N \in U$.
3. **Closure under $w$-expansion:** Let $M \twoheadrightarrow_w N$ with $N \in U$.
   - If $N \twoheadrightarrow_w W_0$, then $M \twoheadrightarrow_w W_0$ by transitivity of $\twoheadrightarrow_w$ (by the Compression Lemma, p. 290, $\twoheadrightarrow_w$ is transitive in $CL^\infty$), so $M \in U$.
   - If $N \in \mathcal{H}$, let $M \twoheadrightarrow_w M'$ be any $w$-reduct of $M$. By Theorem 3.12, $M' \twoheadrightarrow_w P \stackrel{\mathcal{H}}{=} Q \twoheadleftarrow_w N$. Since $N \in \mathcal{H}$, we have $Q \in \mathcal{H}$ (closure of $\mathcal{H}$ under $\twoheadrightarrow_w$), hence $P \in \mathcal{H}$ (indiscernibility of $\mathcal{H}$), so $P$ (and therefore $M'$) can $w$-reduce to a collapsing redex. Thus $M \in \mathcal{H} \subseteq U$.
4. **Indiscernibility:** By symmetry of $\xleftrightarrow{U}$, it suffices to prove that if $M \in U$ and $M \xleftrightarrow{U} N$ (so $M = C[X_p : p \in P]$ and $N = C[Y_p : p \in P]$ for some pairwise disjoint set of positions $P$ and terms $X_p, Y_p \in U$), then $N \in U$.
   - **Key observation:** Trace each step of any finite head reduction $M = C[X_p] \to_h^n L$ with $L \in \{K, S, KP, SP, KPQ, SPQ\}$ (for steps $j = 0, 1, \dots, n$, allowing $j = n$!):
     - Could a position originally in $P$ reach the head at some step $j \le n$ with $r \ge 1$ arguments ($M_j = X'_q A_1 \cdots A_r$)? Since $X_p \in U$ and $X_p \twoheadrightarrow_w X'_q$, part (2) gives $X'_q \in U$, and then $X'_q A_1 \cdots A_r \to_h^{n-j} L \in \{K, S, KP, SP, KPQ, SPQ\}$ contradicts Lemma 3(3)!
     - If at some step $j \le n$ a position originally in $P$ reaches the head with $0$ arguments ($M_j = X'_q$, where $X_p \twoheadrightarrow_w X'_q$ and no $P$-position reached the head before step $j$), then the exact same $j$ head steps on $N = C[Y_p]$ (which never inspect inside any $X_p$) yield $N \to_h^j Y_p$! Since $Y_p \in U$, closure under $w$-expansion (part 3) gives $N \in U$!
     - Otherwise, no position in $P$ reaches the head during any step $j \in \{0, \dots, n\}$. Then the exact same $n$ head steps apply verbatim to $N$, reaching $N' = C'[Y'_q : q \in Q]$ with the exact same head shape as $L = C'[X'_q : q \in Q]$, where each $X'_q$ is a $w$-reduct of some $X_p$ (hence in $U$ by part 2) and each $Y'_q$ is the corresponding $Y_p \in U$.
   - **Case 4a ($M \twoheadrightarrow_w W_0$):** We prove by structural induction on the $9$ subterms $V$ of $W_0$ (namely $W_0$ and its $8$ proper subterms $S, K, SK, I, SI, SII, K(SII), S(K(SII))$) that whenever $A \twoheadrightarrow_w V$ and $A \xleftrightarrow{U} B$: if $V \neq W_0$ then $B \twoheadrightarrow_w V$, and if $V = W_0$ then $B \in U$.
     Since every such $V$ belongs to $\{K, S, KP, SP, KPQ, SPQ\}$, head standardization gives $A \to_h^n h A_1 \cdots A_s$ ($h \in \{K, S\}$, $s \le 2$, $V = h V_1 \cdots V_s$, and $A_i \twoheadrightarrow_w V_i$ for $1 \le i \le s$). Apply the key observation to $A \to_h^n h A_1 \cdots A_s$:
     - If some $P$-position reaches the head with $r = 0$ at step $j \le n$: then $X'_q \in U$ satisfies $X'_q \twoheadrightarrow_w V$. When $V \neq W_0$, this is impossible because $V$ is a finite $w$-NF with no $\mathcal{H}$-subterms and $V \neq W_0$ (so $X'_q \notin \mathcal{H}$ and Theorem 3.12 forbids $X'_q \twoheadrightarrow_w W_0$). When $V = W_0$, we get $B \to_h^j Y_p \in U$, hence $B \in U$ by part (3).
     - Otherwise, $B \to_h^n h B_1 \cdots B_s$ with $A_i \xleftrightarrow{U} B_i$ for each $1 \le i \le s$. Since each $V_i$ is a strictly smaller proper subterm of $W_0$ ($V_i \neq W_0$), the IH yields $B_i \twoheadrightarrow_w V_i$ for all $i$, hence $B \twoheadrightarrow_w h V_1 \cdots V_s = V$ (and in particular $B \in U$ when $V = W_0$).
   - **Case 4b ($M \in \mathcal{H}$):** Construct sequences $M = M_0, M_1, \dots \in \mathcal{H}$ and $N = N_0, N_1, \dots$ with $M_i \xleftrightarrow{U} N_i$:
     - Since $M_i \in \mathcal{H}$, head standardization gives a finite head reduction $M_i \to_h^{n_i} K P_i Q_i$ (a collapsing redex).
     - Apply the key observation to $M_i \to_h^{n_i} K P_i Q_i$ (allowing $0 \le j \le n_i$):
       - If at some step $j \le n_i$ a replaced position reaches the head with $r = 0$, then $N_i \to_h^j Y_p \in U$. Since earlier stages give $N \to_h^* N_i$, we have $N \to_h^* Y_p \in U$, hence $N \in U$ by part (3)!
       - Otherwise, $N_i \to_h^{n_i} K N_{i+1} S'_{i+1}$ with $M_{i+1} := P_i \in \mathcal{H}$ (as $M_i \to_h^{n_i} K P_i Q_i \to_h P_i$ and $\mathcal{H}$ is closed under $\to_w$) and $M_{i+1} \xleftrightarrow{U} N_{i+1}$.
     - If the first branch never occurs for any $i \ge 0$, instead of contracting the root $K$-redexes, apply stage $i$'s finite head reduction $N_i \to_h^{n_i} K N_{i+1} S'_{i+1}$ inside position $(01)^i$ (the left argument of the $i$-th nested $K$, at depth $2i \to \infty$, where $0$ = left child and $1$ = right child of `App`). This yields a strongly convergent reduction of length $\le \omega$ from $N$ to the infinite collapsing tower
       $$W := K\bigl(K\bigl(K(\cdots)\,S'_3\bigr)\,S'_2\bigr)\,S'_1.$$
       Let $\mathcal{T} := \{ K(K(K(\cdots)\,V_3)\,V_2)\,V_1 \mid V_i \in CL^\infty \text{ for all } i \ge 1 \}$ be the set of all infinite left-nested $K$-towers (i.e., $t \in \mathcal{T}$ iff $t = K t' V$ for some $t' \in \mathcal{T}$ and $V \in CL^\infty$). Clearly $W \in \mathcal{T}$, and every term in $\mathcal{T}$ is a collapsing redex $K P Q$. Moreover, $\mathcal{T}$ is closed under 1-step $\to_w$: given $t \in \mathcal{T}$ and a redex at finite position $q$, write $q = (01)^d q'$ with maximal $d \ge 0$ (so $t|(01)^d = K t_d V_{d+1}$ with $t_d \in \mathcal{T}$). If $q' = \epsilon$ (root $K$-redex), the contractum is $t_d \in \mathcal{T}$; if $q'$ starts with $1$, the step modifies only $V_{d+1}$ leaving $t_d \in \mathcal{T}$; if $q'$ starts with $0$, since $q'$ cannot start with $01$ (maximality of $d$) and `K` has no redexes, this case is impossible. Hence replacing the subtree at $(01)^d$ keeps the term in $\mathcal{T}$. For any strongly convergent $W \twoheadrightarrow_w W'$, compressing to length $\le \omega$, every finite prefix stays in $\mathcal{T}$, and (if the length is $\omega$) after redex depths exceed $1$ the top `K _ _` skeleton is frozen, so $W' = K P' Q'$ is a collapsing redex. Thus $W \in \mathcal{H}$, and closure of $\mathcal{H}$ under $w$-expansion (part 3) yields $N \in \mathcal{H} \subseteq U$!
5. **Closure under $w\bot_U$-expansion from $\bot$:** Let $M \in CL^\infty$ with $M = t_0 \to_{w\bot_U} t_1 \to_{w\bot_U} \cdots \to_{w\bot_U} t_\alpha = \bot$ (strongly convergent). By transfinite induction on $\xi \le \alpha$, we maintain a $\bot$-free term $s_\xi \in CL^\infty$ such that $M \twoheadrightarrow_w s_\xi$ and $t_\xi \preceq_U s_\xi$ (Definition 3.2):
   - $\xi = 0$: $s_0 = M$, $t_0 = M \preceq_U M$.
   - $\xi \to \xi + 1$, $w$-step $t_\xi \to_w t_{\xi+1}$ at position $q$: since $\bot$ is a constant, the redex at $q$ is disjoint from all $\bot$-positions in $t_\xi$, so the same rule fires at $q$ in $s_\xi$, giving $s_\xi \to_w s_{\xi+1}$. Every $\bot$-position in $t_{\xi+1}$ is a copy (or shifted survivor) of a $\bot$-position in $t_\xi$, carrying the same $U$-subterm of $s_\xi$, so $t_{\xi+1} \preceq_U s_{\xi+1}$.
   - $\xi \to \xi + 1$, $\bot_U$-step $t_\xi \to_{\bot_U} t_{\xi+1}$ at position $p$ (so $t_\xi|p \in U_\bot$ and $t_{\xi+1} = t_\xi[\bot]_p$): set $s_{\xi+1} := s_\xi$. By Definition 3.2, there is $R \in U$ with $t_\xi|p \preceq_U R$. Since also $t_\xi|p \preceq_U s_\xi|p$, the terms $s_\xi|p$ and $R$ differ only at the exact positions where $t_\xi|p$ has $\bot$ (with $U$-subterms on both sides!), so $s_\xi|p \xleftrightarrow{U} R$. By indiscernibility (part 4), $s_\xi|p \in U$, hence $t_{\xi+1} \preceq_U s_{\xi+1}$.
   - Limit ordinal $\lambda \le \alpha$: since the sequence $(t_\xi)_{\xi < \lambda}$ converges strongly (redex depths $d_\xi \to \infty$), the $w$-steps in $(s_\xi)_{\xi < \lambda}$ occur at the exact same positions (depths $\to \infty$, while $\bot_U$-steps leave $s_\xi$ unchanged), so $(s_\xi)_{\xi < \lambda}$ converges strongly to a limit $s_\lambda \in CL^\infty$ with $M \twoheadrightarrow_w s_\lambda$. For every position $r$ with $t_\lambda|r = \bot$, there is $\xi_0 < \lambda$ such that $t_\xi|r = \bot$ for all $\xi \in [\xi_0, \lambda)$, hence no $w$-step occurs at or above $r$ after $\xi_0$, so $s_\lambda|r = s_{\xi_0}|r \in U$. Thus $t_\lambda \preceq_U s_\lambda$.
   At $\xi = \alpha$, $\bot = t_\alpha \preceq_U s_\alpha$ implies $s_\alpha \in U$. Since $M \twoheadrightarrow_w s_\alpha$, closure under $w$-expansion (part 3) yields $M \in U$. (Note also that $U_\bot$ is closed under arbitrary substitutions $\sigma : \mathrm{Var} \to CL^\infty_\bot$: given $t \in U_\bot$ witnessed by $t \preceq_U R \in U$, let $\hat{\sigma}(v) \in CL^\infty$ replace every $\bot$ in $\sigma(v)$ by $W_0 \in U$; then $t\sigma \preceq_U R\hat{\sigma} \in U$ by part (6) below, so $t\sigma \in U_\bot$. Thus the substitution closure clause of Definition 3.3 adds no new $\bot_U$-redexes!)
6. **Closure under substitution:** Let $M \in U$ and let $\sigma : \mathrm{Var} \to CL^\infty$ be any substitution. If $M \twoheadrightarrow_w W_0$, then since $W_0$ is closed, $M\sigma \twoheadrightarrow_w W_0\sigma = W_0$, so $M\sigma \in U$. If $M \in \mathcal{H}$, iterating head reduction to collapsing redexes yields $M = M_0 \to_h^{n_0} K M_1 S'_1$, $M_1 \to_h^{n_1} K M_2 S'_2$, $\dots$; performing stage $i$'s reduction at position $(01)^i$ yields a strongly convergent reduction $M \twoheadrightarrow_w W := K(K(\cdots) S'_2) S'_1$. Applying $\sigma$ gives $M\sigma \twoheadrightarrow_w W\sigma = K(K(\cdots)(S'_2\sigma))(S'_1\sigma)$, which lies in $\mathcal{H}$ by the exact $\mathcal{T}$-invariant argument in Case 4b. By closure of $\mathcal{H}$ under $w$-expansion (part 3), $M\sigma \in \mathcal{H} \subseteq U$.
7. **Weak overlap (Definition 7.1):**
   - Clauses (1) and (2) hold vacuously by Lemma 3(1) ($K, S, KM, SM \notin U$).
   - Clause (3): if $SMN \in U$, then by Lemma 3(2), $M \twoheadrightarrow_w K(SII)$ and $N \twoheadrightarrow_w K(SII)$. By Lemma 2(4) (with $k = 1, A_1 = P$), $SMNP \in \mathcal{R} \subseteq U \cup \mathcal{R}$.

8. **Failure of confluence of $(CL^\infty_\bot, \twoheadrightarrow_{w\bot_U})$:**
   Fix any variable $x$. Consider the term $M := W_0\,x = S(K(SII))(K(SII))\,x$.
   - **Left branch:** Since $W_0 \in U$, $W_0\,x \to_{\bot_U} \bot\,x$.
     Claim: $\bot\,x$ is a **$w\bot_U$-normal form** (including under the substitution-closure clause of Definition 3.3, p. 292). Indeed, no $w$-rule matches $\bot$, $x$, or $\bot\,x$. For $\bot_U$, neither $\bot$ (excluded by Definition 3.3, $M \neq \bot$) nor $x$ (a $w$-normal form, $x \notin U$) lies in $U_\bot$; and $\bot\,x \notin U_\bot$ because any $N \in CL^\infty$ with $\bot\,x \preceq_U N$ has the form $N = T\,x$ with $T \in U$, which satisfies $T\,x \notin U$ by Lemma 3(3). Since $U_\bot$ is closed under arbitrary substitutions $\sigma : \mathrm{Var} \to CL^\infty_\bot$ (as noted in part 5), no substitution instance $t\sigma$ with $t \in U_\bot$ can equal $\bot$, $x$, or $\bot\,x$ either.
   - **Right branch:** $W_0\,x \to_w (K(SII)x)(K(SII)x) \to_w SII(K(SII)x) \to_w SII(SII) = \Omega$.
     Claim: $\Omega$ cannot $\twoheadrightarrow_{w\bot_U}$-reduce to $\bot\,x$. Indeed, $\mathrm{FV}(\Omega) = \emptyset$, and neither $\to_w$ nor $\to_{\bot_U}$ (nor strongly convergent limits of them) can introduce any free variable $x$, since every $w$-rule has $\mathrm{FV}(r) \subseteq \mathrm{FV}(l)$ and $\bot_U$ replaces subterms by the closed constant $\bot$. Since $\mathrm{FV}(\bot\,x) = \{x\} \neq \emptyset$, $\Omega \not\twoheadrightarrow_{w\bot_U} \bot\,x$.
   - Therefore $\bot\,x$ and $\Omega$ have no common $w\bot_U$-reduct, so $(CL^\infty_\bot, \twoheadrightarrow_{w\bot_U})$ is **not** confluent. $\square$

---

## 5. Diagnosis of the Gap & Scope Note

The exact flaw in Severi & de Vries (2012) lies in allowing $SMNP \in U \cup \mathcal{R}$ (rather than $SMNP \in U$) in Definition 7.1(3) (p. 299). In the proof of Theorem 7.4(3) (p. 300), the authors write *"Suppose $\mathrm{skel}(SMNx)$ is not rootactive..."* and omit the case $SMNx \in \mathcal{R} \setminus U$ (realized here by $W_0\,x \to_w \Omega$, which is rootactive and discards $x$). Under Theorem 7.6's assumption of rootactiveness ($\mathcal{R} \subseteq U$), $U \cup \mathcal{R} = U$, so the gap is invisible.

*(Open note: Whether Theorem 7.6 holds when rootactiveness is weakened to hypercollapseness **and** Definition 7.1(3) is strengthened from $U \cup \mathcal{R}$ to $U$ is not settled by $W_0$ and remains open.)*

---

## 6. Verification

See [verify.py](verify.py) (zero floats, pure Python symbolic combinator AST engine):
1. Verifies $W_0$ and all 8 proper subterms are $w$-normal forms with head arity $\le 2$ and contain no $w$-redexes or $W_0$ subterms.
2. Verifies the exact 3-step reduction $W_0\,x \to_w^3 \Omega$ and checks `FV(Ω) = ∅`, `FV(⊥x) = {x}`, and FV-monotonicity across all $w$-steps and $\bot_U$-steps.
3. Bounded BFS explores the `w`-reduction graph of `Ω`, `W_0 x`, `W_0 a b`, and `W_0 (K a b)` (verifying FV-monotonicity, absence of `{K, S, KP, SP, KPQ, W_0}`, proper subterms of `W_0`, and root `K`-redexes, and head-reachability to an `S`- or `K`-redex — root for `Ω`, `W_0 x`, `W_0 (K a b)`).
4. Verifies the arity-padding invariant for `m ∈ {1, …, 5}` and concrete `(S1) → (S2) → (S3) → (S4)` transitions (instances inside $\mathcal{O}^*_m$) for `m ∈ {0, …, 3}` and `d ∈ {0, 1, 2}`.
5. Verifies the exact `S`-overlap test on `W_0 x`, `W_0 y`, `W_0 (K x y)`, and `W_0 (C_x^ω)`, plus closure/exclusion checks across representative terms in $U$ and $CL \setminus U$.
