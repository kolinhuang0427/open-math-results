# Proof: Polynomial Time in the Purely Linear Parametric Lambda Calculus (`redmond-tlca2015.288-parametric-lambda`)

**Source problem:** Brian F. Redmond, *"Polynomial Time in the Parametric Lambda Calculus"*, *13th International Conference on Typed Lambda Calculi and Applications (TLCA 2015)*, *LIPIcs* Vol. **38**, pp. `288–301`, Section 5 (*Conclusion*), p. 299 (PDF p. 12):
> *"However, if we change the final clause in the definition of $\Phi$ to specify that $x$ occurs *exactly* once in $P$, we conjecture that this smaller set of input values also characterizes polynomial time. In this case, the encoding of polynomial bounded TMs might follow that in [11]."*

**Answer: YES** (under pure-linear encodings of Booleans and binary strings inside $\Phi_{\mathrm{lin}}$; see the encoding note in Section 1 below).

---

## 1. Setup, Definitions, and Encoding Note

Let $\mathrm{Var}$ be a countably infinite set of variables and let $\Lambda$ be the set of pure untyped $\lambda$-terms $M, N ::= x \mid (MN) \mid (\lambda x. M)$, identified up to $\alpha$-congruence ($\equiv$). Write $M[N/x]$ for capture-free substitution, $\mathrm{FV}(M)$ for the set of free variables of $M$, $s(M)$ for term size ($s(x) = 1$, $s(MN) = s(M) + s(N)$, $s(\lambda x. M) = 1 + s(M)$), and $\#_M(x)$ for the number of free occurrences of $x$ in $M$:
$$\#_y(x) = \begin{cases} 1 & \text{if } y \equiv x,\\ 0 & \text{if } y \not\equiv x, \end{cases} \qquad \#_{MN}(x) = \#_M(x) + \#_N(x), \qquad \#_{\lambda z. M}(x) = \begin{cases} 0 & \text{if } z \equiv x,\\ \#_M(x) & \text{if } z \not\equiv x. \end{cases}$$

Define $\Phi_{\mathrm{lin}}$ to be the smallest subset of $\Lambda$ satisfying:
1. $x \in \mathrm{Var} \implies x \in \Phi_{\mathrm{lin}}$,
2. $M, N \in \Phi_{\mathrm{lin}} \implies (MN) \in \Phi_{\mathrm{lin}}$,
3. $M \in \Phi_{\mathrm{lin}},\; x \in \mathrm{Var},\; \text{and } \#_M(x) = 1 \implies (\lambda x. M) \in \Phi_{\mathrm{lin}}$.

(Notice that, just as in Redmond's pseudo-affine set $\Phi$ on p. 290, *free* variables may occur multiple times inside a term of $\Phi_{\mathrm{lin}}$, e.g. $xx \in \Phi_{\mathrm{lin}}$; only each *bound* variable is required to occur free **exactly once** in the body of its abstraction.)

The one-step reduction $\to_{\Phi_{\mathrm{lin}}}$ is the contextual closure of
$$(\lambda x. M) N \to_{\Phi_{\mathrm{lin}}} M[N/x] \iff N \in \Phi_{\mathrm{lin}},$$
with reflexive–transitive closure $\to_{\Phi_{\mathrm{lin}}}^*$. A redex $(\lambda x. P) Q$ with $Q \in \Phi_{\mathrm{lin}}$ is a *player redex* if $\lambda x. P \in \Phi_{\mathrm{lin}}$, and an *opponent redex* if $\lambda x. P \notin \Phi_{\mathrm{lin}}$. A term is in $\Phi_{\mathrm{lin}}$-normal form ($\Phi_{\mathrm{lin}}$-NF) if it contains no $\Phi_{\mathrm{lin}}$-redexes.

**Encoding note (transparent scope disclosure).** Redmond's affine bit encodings on p. 292 ($\mathrm{zero} \equiv \lambda xyz. y$, $\mathrm{one} \equiv \lambda xyz. z$) and Booleans ($\mathrm{True} \equiv \lambda xy. x$, $\mathrm{False} \equiv \lambda xy. y$) use vacuous abstractions and therefore do **not** lie in $\Phi_{\mathrm{lin}}$; if those exact terms are frozen, any $(\lambda a. B)\,a_i$ inside $W = \lambda fx. f a_1(\cdots(f a_n x)\cdots)$ is permanently blocked (as $a_i \notin \Phi_{\mathrm{lin}}$), making even single-bit inspection impossible. Likewise, $K \equiv \lambda xy. x$ used in Redmond's p. 293 iterator is not in $\Phi_{\mathrm{lin}}$. Following Redmond's explicit pointer to Mairson–Terui (2003, `[11]`, p. 299) — and in the spirit of Footnote 3 (p. 292), which motivates keeping basic data structures inside input values (note that the alternative systems sketched on p. 300 place *binary strings* themselves in the input set, whereas here only the bit encodings $\mathrm{tt}, \mathrm{ff}$ lie in $\Phi_{\mathrm{lin}}$ and $W_{\mathrm{lin}} \notin \Phi_{\mathrm{lin}}$ for $n \neq 1$) — we represent Booleans and binary strings using closed pure-linear terms inside $\Phi_{\mathrm{lin}}$:
$$I := \lambda x. x, \qquad \langle M_1, \dots, M_m \rangle := \lambda p. p M_1 \cdots M_m \;\; (p \text{ fresh}),$$
$$\mathrm{tt} := \lambda xy. \langle x, y \rangle, \qquad \mathrm{ff} := \lambda xy. \langle y, x \rangle,$$
and encode each binary word $w = b_1 \cdots b_n \in \{0, 1\}^*$ by the linear Church string
$$W_{\mathrm{lin}} := \lambda fx. f a_1 (f a_2 (\cdots (f a_n x)\cdots)), \qquad a_i := \begin{cases} \mathrm{ff} & \text{if } b_i = 0,\\ \mathrm{tt} & \text{if } b_i = 1. \end{cases}$$
A predicate $A \subseteq \{0, 1\}^*$ is *representable* in $\lambda_{\Phi_{\mathrm{lin}}}$ if there exists a fixed context $C[\cdot]$ (independent of $w$) such that for every $w \in \{0, 1\}^*$, $C[W_{\mathrm{lin}}] \to_{\Phi_{\mathrm{lin}}}^* \mathrm{tt}$ if $w \in A$ and $C[W_{\mathrm{lin}}] \to_{\Phi_{\mathrm{lin}}}^* \mathrm{ff}$ if $w \notin A$. (For $n = 0$, $W_{\mathrm{lin}} \equiv \lambda fx. x$.)

**Main Theorem.** *$\Phi_{\mathrm{lin}}$ is a valid set of input values, $\to_{\Phi_{\mathrm{lin}}}^*$ is confluent and strongly normalizing, and a predicate $A \subseteq \{0, 1\}^*$ is representable in $\lambda_{\Phi_{\mathrm{lin}}}$ if and only if $A \in \mathsf{PTIME}$.*

---

## 2. Soundness: Valid Input Values, Confluence, Strong Normalization, and $\mathsf{PTIME}$ Upper Bound

**Lemma 1 (Free-occurrence counting under substitution).** *For all $M, Q \in \Lambda$ and $x, y \in \mathrm{Var}$:*
$$\#_{M[Q/y]}(x) = \begin{cases} \#_M(x) + \#_M(y) \cdot \#_Q(x) & \text{if } x \not\equiv y,\\ \#_M(y) \cdot \#_Q(y) & \text{if } x \equiv y. \end{cases}$$

*Proof.* By structural induction on $M$.
- If $M \equiv y$: $M[Q/y] \equiv Q$. For $x \not\equiv y$, $\#_Q(x) = 0 + 1 \cdot \#_Q(x)$; for $x \equiv y$, $\#_Q(y) = 1 \cdot \#_Q(y)$.
- If $M \equiv z \not\equiv y$: $M[Q/y] \equiv z$, and $\#_M(y) = 0$, so both sides equal $\#_z(x)$.
- If $M \equiv M_1 M_2$: both sides are additive in $M_1$ and $M_2$.
- If $M \equiv \lambda w. M_1$: if $w \equiv y$, then $M[Q/y] \equiv M$ and $\#_M(y) = 0$, so both sides equal $\#_M(x)$. Otherwise ($w \not\equiv y$), by $\alpha$-congruence rename $w$ so that $w \notin \{x, y\} \cup \mathrm{FV}(Q)$ (this preserves both $\#_M(x)$ and $\#_M(y)$); then $M[Q/y] \equiv \lambda w. (M_1[Q/y])$ and $\#_{M[Q/y]}(x) = \#_{M_1[Q/y]}(x)$, which matches by the induction hypothesis. $\square$

**Lemma 2 ($\Phi_{\mathrm{lin}}$ is a valid set of input values).** *$\Phi_{\mathrm{lin}}$ satisfies the three closure axioms of Ronchi Della Rocca and Paolini (2004, Thm. 1.2.5): (1) $\mathrm{Var} \subseteq \Phi_{\mathrm{lin}}$; (2) $P, Q \in \Phi_{\mathrm{lin}} \implies P[Q/x] \in \Phi_{\mathrm{lin}}$; (3) $M \in \Phi_{\mathrm{lin}}$ and $M \to_{\Phi_{\mathrm{lin}}} N \implies N \in \Phi_{\mathrm{lin}}$. Hence $\to_{\Phi_{\mathrm{lin}}}^*$ is confluent. Moreover, if $P \notin \Phi_{\mathrm{lin}}$ and $Q \in \Phi_{\mathrm{lin}}$, then $P[Q/x] \notin \Phi_{\mathrm{lin}}$.*

*Proof.*
- **(1)** Immediate from Clause 1.
- **(2)** By induction on $P \in \Phi_{\mathrm{lin}}$. If $P \equiv y$, then $P[Q/x] \in \{Q, y\} \subseteq \Phi_{\mathrm{lin}}$. If $P \equiv P_1 P_2$, apply the IH to $P_1, P_2$. If $P \equiv \lambda z. M$ with $M \in \Phi_{\mathrm{lin}}$ and $\#_M(z) = 1$: if $z \equiv x$, then $P[Q/x] \equiv P \in \Phi_{\mathrm{lin}}$; otherwise choose $z \notin \{x\} \cup \mathrm{FV}(Q)$ by $\alpha$-congruence. By IH, $M[Q/x] \in \Phi_{\mathrm{lin}}$; by Lemma 1, $\#_{M[Q/x]}(z) = \#_M(z) + \#_M(x) \cdot 0 = 1$. Hence $P[Q/x] \equiv \lambda z. (M[Q/x]) \in \Phi_{\mathrm{lin}}$.
- **Occurrence preservation:** We show that if $M \in \Phi_{\mathrm{lin}}$ and $M \to_{\Phi_{\mathrm{lin}}} N$, then $\#_N(x) = \#_M(x)$ for all $x \in \mathrm{Var}$, by induction on the step. At the root, $M \equiv (\lambda y. R) S$ with $R, S \in \Phi_{\mathrm{lin}}$ and $\#_R(y) = 1$, and $N \equiv R[S/y]$. By Lemma 1: if $x \not\equiv y$, $\#_{R[S/y]}(x) = \#_R(x) + 1 \cdot \#_S(x) = \#_M(x)$; if $x \equiv y$, $\#_{R[S/y]}(y) = 1 \cdot \#_S(y) = 0 + \#_S(y) = \#_M(y)$. In application context $M_1 M_2$, both sides add; in abstraction context $\lambda z. P$ ($P \in \Phi_{\mathrm{lin}}$), if $z \equiv x$ both are $0$, else apply IH to $P$.
- **(3)** By induction on $M \in \Phi_{\mathrm{lin}}$. Variable case is vacuous. Application case uses IH for inner steps and (2) for a root step. Abstraction case $M \equiv \lambda z. P \to_{\Phi_{\mathrm{lin}}} \lambda z. P'$ has $P \in \Phi_{\mathrm{lin}}$, $\#_P(z) = 1$, and $P \to_{\Phi_{\mathrm{lin}}} P'$; by IH $P' \in \Phi_{\mathrm{lin}}$, and by occurrence preservation $\#_{P'}(z) = \#_P(z) = 1$, so $\lambda z. P' \in \Phi_{\mathrm{lin}}$.
- **Non-membership preservation:** By induction on $P \notin \Phi_{\mathrm{lin}}$ (with $Q \in \Phi_{\mathrm{lin}}$). Variable case is vacuous. If $P \equiv P_1 P_2$, some $P_i \notin \Phi_{\mathrm{lin}}$, so $P_i[Q/x] \notin \Phi_{\mathrm{lin}}$ by IH, hence $P[Q/x] \notin \Phi_{\mathrm{lin}}$. If $P \equiv \lambda z. M$: if $z \equiv x$, $P[Q/x] \equiv P \notin \Phi_{\mathrm{lin}}$; otherwise choose $z \notin \{x\} \cup \mathrm{FV}(Q)$. Either $M \notin \Phi_{\mathrm{lin}}$ (so $M[Q/x] \notin \Phi_{\mathrm{lin}}$ by IH) or $\#_M(z) \neq 1$ (so $\#_{M[Q/x]}(z) = \#_M(z) \neq 1$ by Lemma 1). In either case, $\lambda z. (M[Q/x]) \notin \Phi_{\mathrm{lin}}$. $\square$

Define the linear degree $d_{\mathrm{lin}}(M)$ inductively by
$$d_{\mathrm{lin}}(M) := 0 \text{ if } M \in \Phi_{\mathrm{lin}}, \qquad d_{\mathrm{lin}}(MN) := d_{\mathrm{lin}}(M) + d_{\mathrm{lin}}(N) \text{ if } MN \notin \Phi_{\mathrm{lin}}, \qquad d_{\mathrm{lin}}(\lambda x. P) := 1 + d_{\mathrm{lin}}(P) \text{ if } \lambda x. P \notin \Phi_{\mathrm{lin}}.$$
Notice immediately by structural induction that $d_{\mathrm{lin}}(M) \le s(M)$ for all $M \in \Lambda$ (in fact $d_{\mathrm{lin}}(M) = 0 \iff M \in \Phi_{\mathrm{lin}}$).

**Lemma 3 (Degree invariance, strong normalization, and size/length bounds).**
1. *For every $P \in \Lambda$ and $Q \in \Phi_{\mathrm{lin}}$, $d_{\mathrm{lin}}(P[Q/x]) = d_{\mathrm{lin}}(P)$.*
2. *If $M \to_{\Phi_{\mathrm{lin}}} M'$ contracts a player redex, then $s(M') = s(M) - 2$ and $d_{\mathrm{lin}}(M') \le d_{\mathrm{lin}}(M)$.*
3. *If $M \to_{\Phi_{\mathrm{lin}}} M'$ contracts an opponent redex, then $d_{\mathrm{lin}}(M') < d_{\mathrm{lin}}(M)$ and $s(M') \le s(M)^2$.*
4. *$\lambda_{\Phi_{\mathrm{lin}}}$ is strongly normalizing; every reduct $M'$ of $M$ satisfies $s(M') \le s(M)^{2^{d_{\mathrm{lin}}(M)}}$, and every reduction sequence from $M$ has length at most $(d_{\mathrm{lin}}(M) + 1) \cdot s(M)^{2^{d_{\mathrm{lin}}(M)}}$.*

*Proof.*
1. If $P \in \Phi_{\mathrm{lin}}$, then $P[Q/x] \in \Phi_{\mathrm{lin}}$ by Lemma 2(2), so both degrees are $0$. If $P \notin \Phi_{\mathrm{lin}}$, then $P[Q/x] \notin \Phi_{\mathrm{lin}}$ by Lemma 2, so the recursive branch of $d_{\mathrm{lin}}$ applies on both sides, and structural induction on $P$ gives equality (choosing bound variable $z \notin \{x\} \cup \mathrm{FV}(Q)$ in the abstraction case).
2. At a player redex $R \equiv (\lambda y. P) Q \in \Phi_{\mathrm{lin}}$, we have $\#_P(y) = 1$, so $s(P[Q/y]) = s(P) + (s(Q) - 1) = s(R) - 2$, and every enclosing term strictly shrinks by $2$. By Lemma 2(3), contracting a player redex inside any subterm preserves membership in $\Phi_{\mathrm{lin}}$, so $d_{\mathrm{lin}}$ cannot increase.
3. At an opponent redex $R \equiv (\lambda x. P) Q$ ($Q \in \Phi_{\mathrm{lin}}$, $\lambda x. P \notin \Phi_{\mathrm{lin}}$): $d_{\mathrm{lin}}(P[Q/x]) = d_{\mathrm{lin}}(P)$ by (1), whereas $d_{\mathrm{lin}}(R) = d_{\mathrm{lin}}(\lambda x. P) + 0 = 1 + d_{\mathrm{lin}}(P) > d_{\mathrm{lin}}(P[Q/x])$. In an application context $M_1 M_2$, note $R$ lies inside some $M_i \notin \Phi_{\mathrm{lin}}$, so $M \notin \Phi_{\mathrm{lin}}$, and $d_{\mathrm{lin}}(M') \le d_{\mathrm{lin}}(M'_1) + d_{\mathrm{lin}}(M'_2) < d_{\mathrm{lin}}(M_1) + d_{\mathrm{lin}}(M_2) = d_{\mathrm{lin}}(M)$. In an abstraction context $\lambda z. N$, $N \notin \Phi_{\mathrm{lin}}$ implies $M \notin \Phi_{\mathrm{lin}}$, so $d_{\mathrm{lin}}(M') \le 1 + d_{\mathrm{lin}}(N') < 1 + d_{\mathrm{lin}}(N) = d_{\mathrm{lin}}(M)$. For size, $\#_P(x) \le s(P)$, so $s(P[Q/x]) = s(P) + \#_P(x)(s(Q) - 1) \le s(P) s(Q) < s(R)^2$, and for any enclosing term $M$ with $R$ inside $M$ of size $s(M) = c + s(R)$ ($c \ge 0$), $s(M') \le c + s(R)^2 \le (c + s(R))^2 = s(M)^2$.
4. The lexicographic pair $(d_{\mathrm{lin}}(M), s(M)) \in \mathbb{N}^2$ strictly decreases at every $\to_{\Phi_{\mathrm{lin}}}$ step by (2)–(3), proving strong normalization. There are at most $d := d_{\mathrm{lin}}(M)$ opponent steps in any reduction sequence; each at most squares the current size while player steps decrease size by $2$, so every reduct has size at most $H := s(M)^{2^d}$. Between consecutive opponent steps (including before the first and after the last), at most $\lfloor (H - 1)/2 \rfloor \le H/2$ player steps occur, yielding total length $\le d + (d + 1)\lfloor (H - 1)/2 \rfloor \le (d + 1) H$ (and for $H = 1$, $d = 0$ and length is $0 \le 1$). $\square$

**Theorem 4 ($\mathsf{PTIME}$ soundness).** *Every predicate $A \subseteq \{0, 1\}^*$ representable in $\lambda_{\Phi_{\mathrm{lin}}}$ belongs to $\mathsf{PTIME}$.*

*Proof.* Instantiate Redmond's call-by-value evaluation relation $M \Downarrow_V N$ (p. 293) with $\Phi_{\mathrm{lin}}$ in place of $\Phi$:
- `(var)`: $M_i \Downarrow_V N_i \implies x M_1 \cdots M_m \Downarrow_V x N_1 \cdots N_m$;
- `(abs)`: $M \Downarrow_V N \implies \lambda x. M \Downarrow_V \lambda x. N$;
- `(head)`: $Q \Downarrow_V Q' \in \Phi_{\mathrm{lin}}$ and $P[Q'/x] M_1 \cdots M_m \Downarrow_V N \implies (\lambda x. P) Q M_1 \cdots M_m \Downarrow_V N$;
- `(block)`: $Q \Downarrow_V Q' \notin \Phi_{\mathrm{lin}}$, $P \Downarrow_V P'$, $M_i \Downarrow_V N_i \implies (\lambda x. P) Q M_1 \cdots M_m \Downarrow_V (\lambda x. P') Q' N_1 \cdots N_m$.

Because every term decomposes uniquely into a spine $h M_1 \cdots M_m$ and $\Phi_{\mathrm{lin}}$-membership is decidable in linear time, the rules are deterministic. Moreover, $\Downarrow_V$ terminates on every $M \in \Lambda$ by well-founded induction on the lexicographic pair $(\mathrm{maxlen}(M), s(M)) \in \mathbb{N}^2$ (where $\mathrm{maxlen}(M)$ is the maximum length of any $\to_{\Phi_{\mathrm{lin}}}$-reduction sequence from $M$, finite by Lemma 3(4)): every premise of `(var)`, `(abs)`, `(block)` and the left premise of `(head)` is a strict subterm of the conclusion (no larger $\mathrm{maxlen}$ and strictly smaller $s$), while the right premise $P[Q'/x] M_1 \cdots M_m$ of `(head)` is a strict $\to_{\Phi_{\mathrm{lin}}}^+$-reduct of $(\lambda x. P) Q M_1 \cdots M_m$ (via $Q \to_{\Phi_{\mathrm{lin}}}^* Q' \in \Phi_{\mathrm{lin}}$ followed by one root step), hence has strictly smaller $\mathrm{maxlen}$. Structural induction on the derivation shows $M \Downarrow_V N \implies M \to_{\Phi_{\mathrm{lin}}}^* N$ with $N$ in $\Phi_{\mathrm{lin}}$-NF; conversely, by termination, strong normalization, and confluence (Lemmas 2–3), every $M$ evaluates under $\Downarrow_V$ to its unique $\Phi_{\mathrm{lin}}$-NF.

Let $\mathcal{D}$ be the derivation tree of $M \Downarrow_V N$, let $\eta$ be the number of `(head)` rules in $\mathcal{D}$, and let $h := s(M)^{2^{d_{\mathrm{lin}}(M)}}$ bound the size of every reduct of $M$. To prove $|\mathcal{D}| \le (\eta + 1) h$, delete the right-premise edge of **every** `(head)` rule in $\mathcal{D}$ (note that Redmond's published proof of Theorem 5, p. 293, writes "minimal `(head)`-rules", which leaves non-minimal `(head)` rules inside left premises $Q \Downarrow_V Q'$ intact and fails on e.g. $I(DI)$). Deleting all $\eta$ right-premise edges partitions $\mathcal{D}$ into exactly $\eta + 1$ disjoint rooted subtrees $T_0, \dots, T_\eta$ whose roots are judgements $L_j \Downarrow_V N_j$ (with $L_0 = M$ and $L_1, \dots, L_\eta$ the right-premise subjects of the $\eta$ `(head)` rules). By structural induction on each $T_j$, $|T_j| \le s(L_j)$: every rule inside $T_j$ retains only disjoint strict subterms of its conclusion ($1 + \sum_{i=1}^m s(M_i) = s(x M_1 \cdots M_m)$ for `(var)`, $1 + s(M') = s(\lambda x. M')$ for `(abs)`, $1 + s(Q) + s(P) + \sum_{i=1}^m s(M_i) = s((\lambda x. P) Q M_1 \cdots M_m)$ for `(block)`, and $1 + s(Q) < s((\lambda x. P) Q M_1 \cdots M_m)$ for `(head)` with its right premise removed). Moreover, left-to-right depth-first traversal of $\mathcal{D}$ produces a single valid $\eta$-step reduction sequence $M = R_0 \to_{\Phi_{\mathrm{lin}}} \cdots \to_{\Phi_{\mathrm{lin}}} R_\eta = N$ (by induction on $\mathcal{D}$, lifting each premise's reduction sequence into its enclosing context and inserting the root $\Phi_{\mathrm{lin}}$-step at each `(head)` rule) in which every $L_j$ occurs as a subterm of some intermediate reduct $R_i$. Hence Lemma 3(4) yields both $\eta \le (d_{\mathrm{lin}}(M) + 1) h$ and $s(L_j) \le s(R_i) \le h$ for every $j \in \{0, \dots, \eta\}$, so $|\mathcal{D}| = \sum_{j=0}^\eta |T_j| \le (\eta + 1) h \le ((d_{\mathrm{lin}}(M) + 1) h + 1) h$. Each node performs only linear-time $\Phi_{\mathrm{lin}}$ testing and polynomial-time capture-free substitution on terms of size $\le h$, so a deterministic Turing machine simulates $M \Downarrow_V N$ in time polynomial in $s(M)^{2^{d_{\mathrm{lin}}(M)}}$.

Now fix a context $C[\cdot]$ representing $A$ and let $w \in \{0, 1\}^n$. For every $n \ge 0$, each $a_i \in \{\mathrm{tt}, \mathrm{ff}\} \subseteq \Phi_{\mathrm{lin}}$, so the body $f a_1 (\cdots (f a_n x)\cdots)$ lies in $\Phi_{\mathrm{lin}}$ and has $\#(x) = 1$, giving $\lambda x. f a_1 (\cdots (f a_n x)\cdots) \in \Phi_{\mathrm{lin}}$ and therefore $d_{\mathrm{lin}}(W_{\mathrm{lin}}) \le 1$ (specifically $0$ if $n = 1$ and $1$ if $n \neq 1$). Also $s(W_{\mathrm{lin}}) = 2 + 1 + n \cdot (1 + s(\mathrm{tt})) = 3 + 7n = O(n + 1)$.

Since $W_{\mathrm{lin}}$ is closed, plugging it into $C[\cdot]$ incurs no variable capture. Let $C[z]$ be the term obtained by placing a fresh variable $z$ in every hole of $C[\cdot]$ (say $c$ holes). By structural induction on $C[\cdot]$, $d_{\mathrm{lin}}(C[W_{\mathrm{lin}}]) \le s(C[z])$:
- at a hole: $d_{\mathrm{lin}}(W_{\mathrm{lin}}) \le 1 = s(z)$;
- at $C_1 C_2$: $d_{\mathrm{lin}}(C_1[W_{\mathrm{lin}}] C_2[W_{\mathrm{lin}}]) \le d_{\mathrm{lin}}(C_1[W_{\mathrm{lin}}]) + d_{\mathrm{lin}}(C_2[W_{\mathrm{lin}}]) \le s(C_1[z]) + s(C_2[z]) = s(C_1[z] C_2[z])$;
- at $\lambda y. C_1$: $d_{\mathrm{lin}}(\lambda y. C_1[W_{\mathrm{lin}}]) \le 1 + d_{\mathrm{lin}}(C_1[W_{\mathrm{lin}}]) \le 1 + s(C_1[z]) = s(\lambda y. C_1[z])$.

Thus $d_{\mathrm{lin}}(C[W_{\mathrm{lin}}]) \le s(C[z]) = O(1)$ (independent of $w$) while $s(C[W_{\mathrm{lin}}]) = s(C[z]) + c(s(W_{\mathrm{lin}}) - 1) = O(n + 1)$. Evaluating $C[W_{\mathrm{lin}}]$ to $\mathrm{tt}$ or $\mathrm{ff}$ and inspecting the resulting constant-size normal form therefore runs in deterministic time polynomial in $n = |w|$. $\square$

---

## 3. Completeness: Pure-Linear Encodings, Horner Iteration, and Oblivious Sweep TMs

### 3.1 Linear Tuples, Booleans, Erasure, Duplication, and Finite Functions

For $m \ge 1$ and $M_1, \dots, M_m \in \Phi_{\mathrm{lin}}$, the tuple $\langle M_1, \dots, M_m \rangle := \lambda p. p M_1 \cdots M_m$ ($p$ fresh) lies in $\Phi_{\mathrm{lin}}$. For any $B \in \Phi_{\mathrm{lin}}$ in which each distinct variable $x_1, \dots, x_m$ occurs free exactly once, define the tuple destructor
$$\lambda \langle x_1, \dots, x_m \rangle. B := \lambda t. t(\lambda x_1 \cdots x_m. B) \in \Phi_{\mathrm{lin}} \;\; (t \text{ fresh}),$$
which satisfies $(\lambda \langle x_1, \dots, x_m \rangle. B) \langle M_1, \dots, M_m \rangle \to_{\Phi_{\mathrm{lin}}}^* B[M_1/x_1, \dots, M_m/x_m]$ for all $M_1, \dots, M_m \in \Phi_{\mathrm{lin}}$.

Define the following closed terms (each readily verified to have every bound variable occurring free exactly once, hence all lie in $\Phi_{\mathrm{lin}}$):
- **Identity / empty stack:** $I := \lambda x. x$.
- **Booleans:** $\mathrm{tt} := \lambda xy. \langle x, y \rangle$, $\mathrm{ff} := \lambda xy. \langle y, x \rangle$.
- **Negation:** $\mathrm{not}_B := \lambda b xy. b y x$. Clearly $\mathrm{not}_B\,\mathrm{tt} \to_{\Phi_{\mathrm{lin}}}^* \mathrm{ff}$ and $\mathrm{not}_B\,\mathrm{ff} \to_{\Phi_{\mathrm{lin}}}^* \mathrm{tt}$.
- **Boolean eraser:** $\mathrm{erase}_B := \lambda b. b\,I\,I\,(\lambda uv. uv)$.
  - $\mathrm{erase}_B\,\mathrm{tt} \to^* \langle I, I \rangle (\lambda uv. uv) \to^* I I \to I$.
  - $\mathrm{erase}_B\,\mathrm{ff} \to^* \langle I, I \rangle (\lambda uv. uv) \to^* I I \to I$.
  (Notice $I M \to_{\Phi_{\mathrm{lin}}} M$ for every $M \in \Phi_{\mathrm{lin}}$, so an erased boolean acts as a zero-weakening multiplicative unit.)
- **Boolean duplicator:** $\mathrm{copy}_B := \lambda b. (\lambda \langle u, v \rangle. \langle u, \mathrm{not}_B\,v \rangle)(b\,\mathrm{tt}\,\mathrm{ff})$.
  - $\mathrm{copy}_B\,\mathrm{tt} \to^* (\lambda \langle u, v \rangle. \langle u, \mathrm{not}_B\,v \rangle) \langle \mathrm{tt}, \mathrm{ff} \rangle \to^* \langle \mathrm{tt}, \mathrm{tt} \rangle$.
  - $\mathrm{copy}_B\,\mathrm{ff} \to^* (\lambda \langle u, v \rangle. \langle u, \mathrm{not}_B\,v \rangle) \langle \mathrm{ff}, \mathrm{tt} \rangle \to^* \langle \mathrm{ff}, \mathrm{ff} \rangle$.
- **Tuple eraser ($\mathrm{Bool}^r$, $r \ge 1$):** $\mathrm{erase}_{B^1} := \mathrm{erase}_B$, and for $r \ge 2$,
  $$\mathrm{erase}_{B^r} := \lambda \langle b_1, \dots, b_r \rangle. (\mathrm{erase}_B\,b_1)\bigl((\mathrm{erase}_B\,b_2)(\cdots ((\mathrm{erase}_B\,b_r)\,I)\cdots)\bigr).$$
  On any $r$-tuple of booleans $\vec{b} \in \{\mathrm{tt}, \mathrm{ff}\}^r$, $\mathrm{erase}_{B^r}\,\vec{b} \to_{\Phi_{\mathrm{lin}}}^* I$.
- **Conditional ($\mathrm{Bool}^r$, $r \ge 1$):** $\mathrm{if}_r := \lambda b t_1 t_2. (\lambda \langle u, v \rangle. (\mathrm{erase}_{B^r}\,v)\,u)(b t_1 t_2)$.
  For any $t_1, t_2 \in \{\mathrm{tt}, \mathrm{ff}\}^r$ (or any $t_1, t_2 \in \Phi_{\mathrm{lin}}$ with $\mathrm{erase}_{B^r}\,t_i \to_{\Phi_{\mathrm{lin}}}^* I$), $\mathrm{if}_r\,\mathrm{tt}\,t_1\,t_2 \to_{\Phi_{\mathrm{lin}}}^* t_1$ and $\mathrm{if}_r\,\mathrm{ff}\,t_1\,t_2 \to_{\Phi_{\mathrm{lin}}}^* t_2$.
- **Conjunction & disjunction (no `copy_B` needed):**
  $$\mathrm{and}_B := \lambda ab. (\lambda \langle u, v \rangle. (\mathrm{erase}_B\,v)\,u)(a\,b\,\mathrm{ff}), \qquad \mathrm{or}_B := \lambda ab. (\lambda \langle u, v \rangle. (\mathrm{erase}_B\,v)\,u)(a\,\mathrm{tt}\,b).$$
  Check: $\mathrm{and}_B\,\mathrm{tt}\,b \to^* (\mathrm{erase}_B\,\mathrm{ff})\,b \to^* b$, $\mathrm{and}_B\,\mathrm{ff}\,b \to^* (\mathrm{erase}_B\,b)\,\mathrm{ff} \to^* \mathrm{ff}$, and symmetrically for $\mathrm{or}_B$.

**Lemma 5 (Universal finite-function compiler).** *For all integers $k \ge 0$, $r \ge 1$, and every function $g : \{0, 1\}^k \to \{0, 1\}^r$, there exists a closed term $\widehat{g} \in \Phi_{\mathrm{lin}}$ such that for all $(b_1, \dots, b_k) \in \{0, 1\}^k$, writing $\overline{0} := \mathrm{ff}$, $\overline{1} := \mathrm{tt}$, and $\overline{(c_1, \dots, c_r)} := \overline{c_1}$ if $r = 1$ or $\langle \overline{c_1}, \dots, \overline{c_r} \rangle$ if $r \ge 2$,*
$$\widehat{g}\,\overline{b_1} \cdots \overline{b_k} \to_{\Phi_{\mathrm{lin}}}^* \overline{g(b_1, \dots, b_k)}.$$

*Proof.* By induction on $k$. For $k = 0$, take $\widehat{g} := \overline{g()} \in \Phi_{\mathrm{lin}}$. For $k = 1$, take $\widehat{g} := \lambda x_1. \mathrm{if}_r\,x_1\,\overline{g(1)}\,\overline{g(0)} \in \Phi_{\mathrm{lin}}$. For $k \ge 2$, let $g_1(\vec{b}) := g(1, \vec{b})$ and $g_0(\vec{b}) := g(0, \vec{b})$, obtain closed $\widehat{g}_1, \widehat{g}_0 \in \Phi_{\mathrm{lin}}$ by IH, and set
$$\widehat{g} := \lambda x_1 x_2 \cdots x_k. \bigl(\lambda \langle p_2, q_2 \rangle. \cdots \bigl(\lambda \langle p_k, q_k \rangle. \mathrm{if}_r\,x_1\,(\widehat{g}_1 p_2 \cdots p_k)\,(\widehat{g}_0 q_2 \cdots q_k)\bigr)(\mathrm{copy}_B\,x_k)\cdots\bigr)(\mathrm{copy}_B\,x_2).$$
Each variable $x_1, \dots, x_k, p_i, q_i$ occurs free exactly once in its scope, every helper lies in $\Phi_{\mathrm{lin}}$, and $\widehat{g}$ evaluates directly to $\overline{g(b_1, \dots, b_k)}$ on all inputs in $\{0, 1\}^k$. $\square$

### 3.2 Pure-Linear Horner Iteration (Replacing $K$)

Write $M^0 N := N$ and $M^{t+1} N := M(M^t N)$. For any polynomial $P \in \mathbb{N}[n]$ represented in Horner normal form (either a constant $a_0 \in \mathbb{N}$, or $P(n) = P_1(n) \cdot n + a_0$ with $a_0 \in \mathbb{N}$), and any term $M$ and string context hole $[\cdot]$, define inductively:
$$\mathrm{Iter}^{\mathrm{lin}}_{a_0, M}[\cdot] := \lambda y. M^{a_0} y,$$
$$\mathrm{Iter}^{\mathrm{lin}}_{P_1 \cdot n + a_0, M}[\cdot] := \lambda y. M^{a_0}\Bigl([\cdot]\,\bigl(\lambda a z. (\mathrm{erase}_B\,a)\,(\mathrm{Iter}^{\mathrm{lin}}_{P_1, M}[\cdot]\,z)\bigr)\,y\Bigr),$$
with fresh bound variables $y, a, z$ at every level.

**Lemma 6 (Linear Horner iteration).** *For every polynomial $P \in \mathbb{N}[n]$ in Horner form, every $M \in \Phi_{\mathrm{lin}}$, and every word $w \in \{0, 1\}^n$ ($n \ge 0$),*
$$\mathrm{Iter}^{\mathrm{lin}}_{P, M}[W_{\mathrm{lin}}] \to_{\Phi_{\mathrm{lin}}}^* \lambda y. M^{P(n)} y \in \Phi_{\mathrm{lin}}.$$

*Proof.* By induction on the Horner structure of $P$. For $P = a_0$, the term is already $\lambda y. M^{a_0} y$, which lies in $\Phi_{\mathrm{lin}}$ because $M \in \Phi_{\mathrm{lin}}$ and $\#_{M^{a_0} y}(y) = 1$. For $P(n) = P_1(n) \cdot n + a_0$, the induction hypothesis gives $\mathrm{Iter}^{\mathrm{lin}}_{P_1, M}[W_{\mathrm{lin}}] \to_{\Phi_{\mathrm{lin}}}^* \lambda z'. M^{P_1(n)} z' \in \Phi_{\mathrm{lin}}$. Applying this inside the step function $F_0 := \lambda a z. (\mathrm{erase}_B\,a)(\mathrm{Iter}^{\mathrm{lin}}_{P_1, M}[W_{\mathrm{lin}}]\,z)$ yields
$$F_0 \to_{\Phi_{\mathrm{lin}}}^* \lambda a z. (\mathrm{erase}_B\,a)(M^{P_1(n)} z) =: F \in \Phi_{\mathrm{lin}},$$
because $\mathrm{erase}_B, M \in \Phi_{\mathrm{lin}}$ and both $a$ and $z$ occur free exactly once. Since $F \in \Phi_{\mathrm{lin}}$ and $y \in \mathrm{Var} \subseteq \Phi_{\mathrm{lin}}$, we have $W_{\mathrm{lin}}\,F\,y \to_{\Phi_{\mathrm{lin}}}^* F a_1 (F a_2 (\cdots (F a_n y)\cdots))$. Each $a_i \in \{\mathrm{ff}, \mathrm{tt}\} \subseteq \Phi_{\mathrm{lin}}$ satisfies $\mathrm{erase}_B\,a_i \to_{\Phi_{\mathrm{lin}}}^* I$, and $M^{P_1(n)} t \in \Phi_{\mathrm{lin}}$ for any $t \in \Phi_{\mathrm{lin}}$, so each application of $F a_i$ multiplies by $M^{P_1(n)}$:
$$F a_1 (\cdots (F a_n y)\cdots) \to_{\Phi_{\mathrm{lin}}}^* M^{P_1(n) \cdot n} y$$
(including the case $n = 0$, where $W_{\mathrm{lin}} F y \to_{\Phi_{\mathrm{lin}}}^* y = M^0 y$). Wrapping in $\lambda y. M^{a_0}(\cdots)$ gives $\lambda y. M^{P_1(n) \cdot n + a_0} y \in \Phi_{\mathrm{lin}}$. $\square$

### 3.3 Oblivious Sweep Turing Machine Simulation (Zero-Leak Cleanup)

**Theorem 7 ($\mathsf{PTIME}$ completeness).** *Every predicate $A \in \mathsf{PTIME}$ is representable in $\lambda_{\Phi_{\mathrm{lin}}}$.*

*Proof.* Let $M = (Q, \Gamma, \delta, q_0, q_{\mathrm{acc}}, q_{\mathrm{rej}})$ be a deterministic single-tape Turing machine deciding $A$ in time at most $P(n)$ on all inputs $w \in \{0, 1\}^n$, where $P \in \mathbb{N}[n]$ satisfies $P(n) \ge 1$ for all $n \ge 0$ (replace $P$ by $P + 1$ if needed), $\Gamma = \{\sqcup, 0, 1\}$, $q_{\mathrm{acc}} \neq q_{\mathrm{rej}}$ are distinct absorbing states ($\delta(q, s) = (q, s, \mathrm{S})$ for $q \in \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$), and directions lie in $\{\mathrm{S}, \mathrm{R}, \mathrm{L}\}$.

To eliminate tape-length uncertainty during garbage erasure, we simulate each step of $M$ by one full **oblivious sweep** (left-to-right across the entire tape, then right-to-left back to cell $0$) over a tape of exact fixed length
$$N(n) := 2P(n) + n + 2.$$
Note that $N(n) \in \mathbb{N}[n]$ is a polynomial in $n$.

**Data encodings (all closed in $\Phi_{\mathrm{lin}}$):**
- **Symbols** $\Gamma \hookrightarrow \mathrm{Bool}^2$: $\sqcup \mapsto \langle \mathrm{ff}, \mathrm{ff} \rangle$, $0 \mapsto \langle \mathrm{ff}, \mathrm{tt} \rangle$, $1 \mapsto \langle \mathrm{tt}, \mathrm{ff} \rangle$.
- **Tape cells** $\mathrm{Cell} = \mathrm{Bool}^3$: $\langle s_0, s_1, h \rangle$, where $(s_0, s_1)$ is the cell symbol and $h \in \{\mathrm{tt}, \mathrm{ff}\}$ is a head-marker flag.
- **States** $\mathrm{State} = \mathrm{Bool}^{r_Q + 4}$ (with $2^{r_Q} \ge |Q|$): $\langle \vec{q}, \mathrm{acted}, \mathrm{carry}_R, \mathrm{move}_L, \mathrm{deliv}_L \rangle$, where $\vec{q}$ encodes a state in $Q$ and the four boolean flags coordinate a single sweep.
- **Stacks** $L, R$: $\mathrm{nil} := I$ and $\mathrm{cons}(c, S) := \langle c, S \rangle \in \Phi_{\mathrm{lin}}$ for $c \in \mathrm{Cell}$ and stack $S \in \Phi_{\mathrm{lin}}$.
- **Machine configuration:** $\langle \sigma, L, R \rangle \in \Phi_{\mathrm{lin}}$ ($\sigma \in \mathrm{State}$, stacks $L, R$).

**Closed $\Phi_{\mathrm{lin}}$ helper terms:**
1. **`push_blank`:** $\lambda r. \langle \langle \mathrm{ff}, \mathrm{ff}, \mathrm{ff} \rangle, r \rangle \in \Phi_{\mathrm{lin}}$.
2. **`pop_erase`:** $\lambda r. (\lambda \langle c, r' \rangle. (\mathrm{erase}_{B^3}\,c)\,r')\,r \in \Phi_{\mathrm{lin}}$. On any nonempty stack $\langle c, S \rangle$ with $c \in \mathrm{Cell}$, $\mathrm{pop\_erase}\,\langle c, S \rangle \to_{\Phi_{\mathrm{lin}}}^* S$ (in particular, popping $k$ cells from a stack of length $k$ reduces it to $\mathrm{nil} = I$).
3. **`set_head`:** $\lambda r. (\lambda \langle c, r' \rangle. (\lambda \langle s_0, s_1, h \rangle. \langle \langle s_0, s_1, (\mathrm{erase}_B\,h)\,\mathrm{tt} \rangle, r' \rangle)\,c)\,r \in \Phi_{\mathrm{lin}}$, which sets $h = \mathrm{tt}$ on the top cell of a nonempty stack.
4. **`write`:** $\mathrm{write}[\cdot] := \lambda r. [\cdot]\,(\lambda a r'. (\lambda \langle a_1, a_2 \rangle. \langle \langle a_1, \mathrm{not}_B\,a_2, \mathrm{ff} \rangle, r' \rangle)(\mathrm{copy}_B\,a))\,r$. Notice $a = \mathrm{ff} \mapsto (0, 1)$ (symbol $0$) and $a = \mathrm{tt} \mapsto (1, 0)$ (symbol $1$). Thus $\mathrm{write}[W_{\mathrm{lin}}]\,S \to_{\Phi_{\mathrm{lin}}}^* \langle c_1, \langle c_2, \cdots \langle c_n, S \rangle \cdots \rangle \rangle$ with $c_i = \langle \mathrm{enc}(b_i), \mathrm{ff} \rangle$ (so $b_1$ lies at the top of the stack).
5. **`cell_step_R` ($\mathrm{Bool}^{r_Q + 7} \to \mathrm{Bool}^{r_Q + 7}$, via Lemma 5):** takes $(\vec{q}, \mathrm{acted}, \mathrm{carry}_R, \mathrm{move}_L, \mathrm{deliv}_L, s_0, s_1, h)$ and returns $(\sigma', c')$:
   - If $h = 1 \land \mathrm{acted} = 0$, compute $(q', s', d) = \delta(q, s)$ and set $\vec{q}' := \mathrm{enc}(q')$, $s' := \mathrm{enc}(s')$, $\mathrm{acted}' := 1$, $\mathrm{deliv}_L' := 0$:
     - if $d = \mathrm{R}$: set $h' := 0, \mathrm{carry}_R' := 1, \mathrm{move}_L' := 0$;
     - if $d = \mathrm{L}$: set $h' := 1, \mathrm{carry}_R' := 0, \mathrm{move}_L' := 1$;
     - if $d = \mathrm{S}$: set $h' := 1, \mathrm{carry}_R' := 0, \mathrm{move}_L' := 0$.
   - Otherwise, leave $\vec{q}, \mathrm{acted}, s, \mathrm{move}_L, \mathrm{deliv}_L$ unchanged, set $h' := h \lor \mathrm{carry}_R$, and set $\mathrm{carry}_R' := 0$.
   Wrap into `step_R` $\in \Phi_{\mathrm{lin}}$: pop top cell $c$ from $R$, unpack $\sigma$ and $c$, apply `cell_step_R` (followed by the trivial linear repackaging wrapper $\lambda \langle \vec{q}', a', c'_R, m'_L, d'_L, s'_0, s'_1, h' \rangle. \langle \langle \vec{q}', a', c'_R, m'_L, d'_L \rangle, \langle s'_0, s'_1, h' \rangle \rangle \in \Phi_{\mathrm{lin}}$ converting the flat $(r_Q + 7)$-tuple output of Lemma 5 into a nested pair) to obtain $\langle \sigma', c' \rangle$, and push $c'$ onto $L$.
6. **`cell_step_L` ($\mathrm{Bool}^{r_Q + 7} \to \mathrm{Bool}^{r_Q + 7}$, via Lemma 5):** takes $(\sigma, c)$ and returns $(\sigma', c')$:
   - If $h = 1 \land \mathrm{move}_L = 1$, set $\mathrm{move}_L' := 0$, $\mathrm{deliv}_L' := 1$, $h' := 0$ (all else unchanged).
   - Otherwise, leave $\vec{q}, \mathrm{acted}, \mathrm{carry}_R, s, \mathrm{move}_L$ unchanged, set $h' := h \lor \mathrm{deliv}_L$, and set $\mathrm{deliv}_L' := 0$.
   Wrap into `step_L` $\in \Phi_{\mathrm{lin}}$: pop top cell $c$ from $L$, apply `cell_step_L` (with the same trivial linear repackaging wrapper converting the flat $(r_Q + 7)$-tuple output of Lemma 5 into a nested pair $\langle \sigma', c' \rangle$) to obtain $\langle \sigma', c' \rangle$, and push $c'$ onto $R$.
7. **`reset`:** unpack $\sigma = \langle \vec{q}, \mathrm{acted}, \mathrm{carry}_R, \mathrm{move}_L, \mathrm{deliv}_L \rangle$, erase the four flags via $\mathrm{erase}_B$, and return $\langle \vec{q}, \mathrm{ff}, \mathrm{ff}, \mathrm{ff}, \mathrm{ff} \rangle \in \Phi_{\mathrm{lin}}$.
8. **`acc_fn`:** apply Lemma 5 to the indicator $\mathbf{1}_{q = q_{\mathrm{acc}}} : \mathrm{Bool}^{r_Q} \to \mathrm{Bool}$ and erase the four flags via $\mathrm{erase}_B$; thus `acc_fn` $\in \Phi_{\mathrm{lin}}$ reduces $\sigma$ to $\mathrm{tt}$ if $\vec{q} = \mathrm{enc}(q_{\mathrm{acc}})$ and to $\mathrm{ff}$ otherwise.

**Sweep invariant.** Say a configuration $\langle \sigma, L, R \rangle$ *represents* the $M$-configuration $(q, p, (t_0, \dots, t_{N-1}))$ (with $1 \le p \le N - 2$) if $\sigma = \langle \mathrm{enc}(q), \mathrm{ff}, \mathrm{ff}, \mathrm{ff}, \mathrm{ff} \rangle$, $L = I$, and $R = [c_0, c_1, \dots, c_{N-1}]$ (with $c_0$ on top) where $c_i = \langle \mathrm{enc}(t_i), \mathrm{tt} \rangle$ if $i = p$ and $\langle \mathrm{enc}(t_i), \mathrm{ff} \rangle$ otherwise.
- Applying $\mathrm{step}_R^{N(n)}$ pops $c_0, c_1, \dots, c_{N-1}$ in order and pushes $c'_0, \dots, c'_{N-1}$ onto $L$ (ending with $R = I$ and $L = [c'_{N-1}, \dots, c'_0]$). For $i < p$, cells pass unchanged. At $i = p$, `cell_step_R` fires $\delta(q, t_p) = (q', t'_p, d)$, writes $t'_p$, and sets $\mathrm{acted} = \mathrm{tt}$ (preventing any second firing during the sweep): if $d = \mathrm{R}$, the head moves to $p + 1$ on the next step (valid since $p + 1 \le N - 1$); if $d = \mathrm{L}$, the head stays at $p$ with $\mathrm{move}_L = \mathrm{tt}$; if $d = \mathrm{S}$, the head stays at $p$ with $\mathrm{move}_L = \mathrm{ff}$.
- Applying $\mathrm{step}_L^{N(n)}$ pops $c'_{N-1}, \dots, c'_0$ from $L$ and pushes $c''_{N-1}, \dots, c''_0$ back onto $R$ (ending with $L = I$ and $R = [c''_0, \dots, c''_{N-1}]$). If $\mathrm{move}_L = \mathrm{ff}$, every cell is unchanged. If $\mathrm{move}_L = \mathrm{tt}$ ($d = \mathrm{L}$), then at $i = p$ `cell_step_L` clears $h$ on $p$ and sets $\mathrm{deliv}_L = \mathrm{tt}$, which sets $h = \mathrm{tt}$ on cell $p - 1$ on the very next step (valid since $p - 1 \ge 0$).
- Applying `reset` clears all four flags, yielding a configuration representing the exact successor configuration of $M$ (with head position in $[0, N - 1]$; since $M$ starts at $p_0 = P(n) + 1$ and we run $P(n)$ sweeps, after $k < P(n)$ sweeps $p_k \in [P(n) + 1 - k, P(n) + 1 + k] \subseteq [2, 2P(n)] \subseteq [1, N(n) - 2]$, so both $p_k - 1 \ge 1$ and $p_k + 1 \le N(n) - 1$ hold at every sweep!).

**Putting the context $C[\cdot]$ together.** Let $\sigma_0 := \langle \mathrm{enc}(q_0), \mathrm{ff}, \mathrm{ff}, \mathrm{ff}, \mathrm{ff} \rangle$ and define the fixed context $C[\cdot]$ (using only the fixed polynomials $P, P + 1, N$ and closed $\Phi_{\mathrm{lin}}$ terms above):
$$\begin{aligned}
C[\cdot] := \Bigl(\lambda u_1 u_2 s_R s_L p_N.\; &\bigl(\lambda \mathrm{sw}.\; \mathrm{finish}_{p_N}\bigl(\mathrm{Iter}^{\mathrm{lin}}_{P, \mathrm{sw}}[\cdot]\,\mathrm{init}_{u_1, u_2}[\cdot]\bigr)\bigr)\bigl(\lambda \gamma.\; \mathrm{apply\_reset}\,(s_L (s_R \gamma))\bigr)\Bigr)\\
&\mathrm{Iter}^{\mathrm{lin}}_{P+1, \mathrm{push\_blank}}[\cdot]\;\;\mathrm{Iter}^{\mathrm{lin}}_{P+1, \mathrm{push\_blank}}[\cdot]\;\;\mathrm{Iter}^{\mathrm{lin}}_{N, \mathrm{step\_R}}[\cdot]\;\;\mathrm{Iter}^{\mathrm{lin}}_{N, \mathrm{step\_L}}[\cdot]\;\;\mathrm{Iter}^{\mathrm{lin}}_{N, \mathrm{pop\_erase}}[\cdot],
\end{aligned}$$
where:
- $\mathrm{init}_{u_1, u_2}[\cdot] := \langle \sigma_0,\; I,\; u_2(\mathrm{set\_head}\,(\mathrm{write}[\cdot]\,(u_1\,I))) \rangle$,
- $\mathrm{apply\_reset} := \lambda \langle \sigma, l, r \rangle. \langle \mathrm{reset}\,\sigma, l, r \rangle \in \Phi_{\mathrm{lin}}$,
- $\mathrm{finish}_{p_N} := \lambda \langle \sigma, l, r \rangle. (l\,(p_N\,r))\,(\mathrm{acc\_fn}\,\sigma)$.

Trace $C[W_{\mathrm{lin}}]$ for any $w \in \{0, 1\}^n$ under $\to_{\Phi_{\mathrm{lin}}}^*$ (evaluating arguments to $\Phi_{\mathrm{lin}}$-NF before substituting, as in CBV):
1. By Lemma 6, the five outer iterator arguments reduce respectively to closed terms $U_1, U_2 \equiv \lambda y. \mathrm{push\_blank}^{P(n)+1} y$, $S_R \equiv \lambda y. \mathrm{step\_R}^{N(n)} y$, $S_L \equiv \lambda y. \mathrm{step\_L}^{N(n)} y$, and $P_N \equiv \lambda y. \mathrm{pop\_erase}^{N(n)} y$, **all in $\Phi_{\mathrm{lin}}$**.
2. Substituting them yields $\mathrm{init}_{U_1, U_2}[W_{\mathrm{lin}}] \to_{\Phi_{\mathrm{lin}}}^* \langle \sigma_0, I, R_0 \rangle \in \Phi_{\mathrm{lin}}$, where $R_0$ has exact length $(P(n) + 1) + n + (P(n) + 1) = N(n)$, holds $P(n) + 1$ left blanks, $w_1 \cdots w_n$, and $P(n) + 1$ right blanks, and has $h = \mathrm{tt}$ uniquely on cell $P(n) + 1$ (since $P(n) + 1 \ge 2$, the stack before `set_head` is nonempty even when $n = 0$).
3. The sweep abstraction reduces to $S_{\mathrm{sw}} := \lambda \gamma. \mathrm{apply\_reset}\,(S_L (S_R \gamma)) \in \Phi_{\mathrm{lin}}$ (every variable occurs free exactly once, and $S_R, S_L, \mathrm{apply\_reset} \in \Phi_{\mathrm{lin}}$).
4. Substituting $S_{\mathrm{sw}}$ for $\mathrm{sw}$ and applying Lemma 6 gives $\mathrm{Iter}^{\mathrm{lin}}_{P, S_{\mathrm{sw}}}[W_{\mathrm{lin}}] \to_{\Phi_{\mathrm{lin}}}^* \lambda y. S_{\mathrm{sw}}^{P(n)} y \in \Phi_{\mathrm{lin}}$. Applying this to $\langle \sigma_0, I, R_0 \rangle$ executes exactly $P(n)$ sweeps, producing $\langle \sigma_{\mathrm{end}}, I, R_{\mathrm{end}} \rangle \in \Phi_{\mathrm{lin}}$, where $\sigma_{\mathrm{end}}$ encodes $M$'s halting state after $P(n)$ steps (since $q_{\mathrm{acc}}, q_{\mathrm{rej}}$ are absorbing and $M$ halts within $P(n)$ steps) and $R_{\mathrm{end}}$ has **exact length $N(n)$**.
5. Finally, $\mathrm{finish}_{P_N}\,\langle \sigma_{\mathrm{end}}, I, R_{\mathrm{end}} \rangle \to_{\Phi_{\mathrm{lin}}}^* (I\,(P_N\,R_{\mathrm{end}}))\,(\mathrm{acc\_fn}\,\sigma_{\mathrm{end}}) \to_{\Phi_{\mathrm{lin}}}^* (I\,I)\,\mathrm{ans} \to_{\Phi_{\mathrm{lin}}}^* \mathrm{ans}$, where $\mathrm{ans} \equiv \mathrm{tt}$ if $w \in A$ and $\mathrm{ans} \equiv \mathrm{ff}$ if $w \notin A$. (Every cell of $R_{\mathrm{end}}$ is popped and erased without ever hitting $\mathrm{nil}$, and $L_{\mathrm{end}} = I$ absorbs the resulting $I$.)

Since $C[\cdot]$ is fixed and depends only on $M$ and $P$ (not on $w$), every predicate $A \in \mathsf{PTIME}$ is representable in $\lambda_{\Phi_{\mathrm{lin}}}$. Combining Theorems 4 and 7 completes the proof. $\square$
