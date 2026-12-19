# Counterexample to Goldberg (2015) Conjectures A and B (Assuming $\mathrm{PSPACE} \not\subseteq \mathrm{P}^{\mathrm{NP}}$)

## Main Theorem

Under the standard complexity assumption $\mathrm{PSPACE} \not\subseteq \mathrm{P}^{\mathrm{NP}}$ (which follows from $\mathrm{PSPACE} \neq \mathrm{PH}$ or from the Polynomial Hierarchy not collapsing to $\Delta_2^p$), both **Conjecture A** and **Conjecture B** (and the main-paper conjecture in Abstract L124–127 and Section 3 L926–930, PDF p. 11) of Goldberg (`arXiv:1506.04882v1`) are **false** under the paper's exact definitions (`def:reduction`, `def:eotl`, `def:pfa`).

More precisely:

**Theorem 1 (EoL / Conjecture B).** There exists a polynomial-time reduction $(f, g)$ from `EoL` to `EoL` (mapping every valid $n$-bit `EoL` instance $I = (P, S)$ with $n \ge 1$ to a valid $(n+2)$-bit `EoL` instance $f(I) = (P', S')$ of circuit size $O(|P| + |S| + n)$, with a polynomial-time map $g : \{0,1\}^{n+2} \to \{0,1\}^n$ independent of $I$) such that:
1. $G(P', S')$ satisfies `def:eotl` (and even satisfies $P'(\mathbf{0}) = \mathbf{0} \neq S'(\mathbf{0})$, $P'(S'(\mathbf{0})) = \mathbf{0}$, and creates zero spurious dangling pointers, so it is also a valid reduction under the `CDT09`/`FGHS` dangling-pointer formulation of `End-of-Line`).
2. For every solution $y$ of $f(I)$, $g(y)$ is a valid solution of $I$.
3. The unique sink $x^*$ reached by following the path starting at $\mathbf{0}_{n+2}$ in $G(P', S')$ is $x^* = (0, 0, v^*)$ (reached in exactly $2v^*$ steps), and the output of the resulting path-following algorithm $\mathcal{A}$ is $g(x^*) = v^*$, where $v^* \in \{1, \dots, 2^n - 1\}$ is the **lexicographically smallest solution** of $I$.
4. Both $x^*$ and $g(x^*)$ are computable in $\mathrm{FP}^{\mathrm{NP}}$ (in fact, by at most $n$ adaptive queries to an $\mathrm{NP}$ oracle, i.e., in Krentel's $\mathrm{FOptP}$ / $\mathrm{FLexMin}$).

Consequently, if computing the output $g(x^*)$ (or even the raw sink $x^*$, addressing `paper.tex` L997–1000) of $\mathcal{A}$ were $\mathrm{PSPACE}$-hard under polynomial-time Turing reductions, then every language in $\mathrm{PSPACE}$ would lie in $\mathrm{P}^{\mathrm{NP}} = \Delta_2^p$, implying $\mathrm{PSPACE} = \mathrm{PH} = \Delta_2^p$.

**Theorem 2 (All $X \in \mathrm{PPAD}$ / Conjecture A).** For *every* problem $X \in \mathrm{PPAD}$ (with solution set $S_I \subseteq \{0,1\}^{\le m(|I|)}$, matching `paper.tex` L146–148), using the standard `TFNP` reduction convention where $g_X = g_X(I, y)$ may read $I$ (as in `paper.tex` L346–347), there exists a path-following algorithm $\mathcal{A}_X$ (defined by a valid polynomial-time reduction $(f_X, g_X)$ from $X$ to `EoL`) whose output $g_X(I, x^*)$ is the **shortlex-smallest** solution $s^* \in S_I$ (equivalently, the lexicographically smallest solution in the fixed-length case $S_I \subseteq \{0,1\}^m$), and whose raw sink is $x^* = (0, 0, e(s^*))$, where $e : \{0,1\}^{\le m} \to \{1, \dots, 2^{m+1}-1\}$ is the bijective shortlex encoding $e(s) = 2^{|s|} + \mathrm{val}(s)$. Both $x^*$ and $g_X(I, x^*)$ lie in $\mathrm{FP}^{\mathrm{NP}}$ (computable by at most $m + 1$ adaptive queries to an $\mathrm{NP}$ oracle). *(Note that Theorem 1's $g(t, b, v) = v$ is completely independent of $I$ and already refutes both Conjecture B and Conjecture A since `EoL` is `PPAD`-complete.)*

---

## Proof of Theorem 1

Fix an `EoL` instance $I = (P, S)$ on $\{0,1\}^n$ ($n \ge 1$), identifying $\{0,1\}^n$ with $\{0, 1, \dots, 2^n - 1\}$ in standard binary (lexicographic) order, with $\mathbf{0}$ corresponding to $0$. Let $N = 2^n$.

### Local Solution Predicate

For any $v \in \{0,1\}^n$, define the polynomial-size Boolean predicates (making at most 4 evaluations of $P$ and $S$):
- $\mathrm{valid}_0(P, S) \iff S(0) \neq 0 \;\wedge\; P(S(0)) = 0$.
- $\mathrm{hasIn}(v) \iff (v \neq 0) \;\wedge\; (S(P(v)) = v)$.
- $\mathrm{hasOut}(v) \iff (S(v) \neq 0) \;\wedge\; (P(S(v)) = v)$.
- $\mathrm{isSol}_I(v) \iff (v \neq 0) \;\wedge\; (\mathrm{hasIn}(v) \oplus \mathrm{hasOut}(v))$.

**Claim 1.** For every $v \in \{0, \dots, N-1\}$, $\mathrm{hasIn}(v)$ holds iff $v$ has an incoming arc in $G(P, S)$, and $\mathrm{hasOut}(v)$ holds iff $v$ has an outgoing arc in $G(P, S)$. Thus $\mathrm{isSol}_I(v)$ holds iff $v$ is a solution of $I$ under `def:eotl`.

*Proof.* By `def:eotl`, $(u, v)$ is an arc iff $S(u) = v$, $P(v) = u$, and $v \neq 0$.
- For $v = 0$, $v$ has no incoming arc; for $v \neq 0$, there exists $u$ with $S(u) = v$ and $P(v) = u$ iff $u = P(v)$ satisfies $S(P(v)) = v$. Thus $\mathrm{hasIn}(v)$ is exact.
- For any $v$ (including $v = 0$), there exists $w$ with $S(v) = w$, $P(w) = v$, and $w \neq 0$ iff $w = S(v)$ satisfies $S(v) \neq 0$ and $P(S(v)) = v$. Thus $\mathrm{hasOut}(v)$ is exact.
- Note that if $v \neq 0$ has a self-loop ($S(v) = v$ and $P(v) = v$), both $\mathrm{hasIn}(v)$ and $\mathrm{hasOut}(v)$ are true, so $\mathrm{hasIn}(v) \oplus \mathrm{hasOut}(v)$ is false; indeed $v$ is neither a source nor a sink. Hence $\mathrm{isSol}_I(v)$ holds iff $v \neq 0$ is either a source ($\mathrm{in}=0, \mathrm{out}=1$) or a sink ($\mathrm{in}=1, \mathrm{out}=0$). $\square$

*(Remark on the dangling-pointer variant `CDT09`/`FGHS`.)* In the variant where any $v$ with $P(S(v)) \neq v$ or ($v \neq 0 \wedge S(P(v)) \neq v$) is a solution (and $P(0)=0 \neq S(0)$), replacing $\mathrm{isSol}_I(v)$ by $(v \neq 0) \wedge (P(S(v)) \neq v \vee S(P(v)) \neq v)$ makes Claim 1 hold verbatim for that variant as well. Note that for the construction below, zero new dangling pointers are introduced at non-solutions!

### Construction of $(f, g)$

Identify $\{0,1\}^{n+2}$ with $\{0,1\} \times \{0,1\} \times \{0, \dots, N-1\}$ via $(t, b, v) \mapsto t \cdot 2^{n+1} + b \cdot 2^n + v$, so $\mathbf{0}_{n+2} = (0, 0, 0)$. Define $g(t, b, v) = v$.

**Case A: $\mathrm{valid}_0(P, S)$ is false** (only possible on invalid inputs if $0$ is not required to be a source, or if $0$ itself counts as a solution when $\neg \mathrm{valid}_0$). Define $G(P', S')$ to have the single arc $(0,0,0) \to (1,1,0)$ (with $P'(0,0,0) = (0,0,0)$, $S'(0,0,0) = (1,1,0)$, $P'(1,1,0) = (0,0,0)$, $S'(1,1,0) = (1,1,1)$), the 2-cycle $(0,0,1) \leftrightarrow (1,1,1)$, and 2-cycles $x \leftrightarrow x \oplus 1$ on all remaining $x \in \{0,1\}^{n+2}$ (note that the pairs $\{0, 1\}$ and $\{(1,1,0), (1,1,1)\}$ are closed under $x \mapsto x \oplus 1$ on the union, so all remaining vertices partition cleanly into pairs $\{x, x \oplus 1\}$). The unique solution is $(1,1,0)$, and $g(1,1,0) = 0$. *(Under the standard promise `def:eotl` where $\mathbf{0}$ is guaranteed to be a source, Case A never occurs.)*

**Case B: $\mathrm{valid}_0(P, S)$ is true.** Define circuits $P', S'$ on $(t, b, v) \in \{0,1\} \times \{0,1\} \times \{0, \dots, N-1\}$ as follows:

- **Phase $t = 0$ (lexicographic scan with split solutions):**
  - For $(0, 0, 0)$: $P'(0,0,0) = (0,0,0)$, $S'(0,0,0) = (0,1,0)$.
  - For $(0, 1, 0)$: $P'(0,1,0) = (0,0,0)$, $S'(0,1,0) = (0,0,1)$.
  - For $1 \le v \le N-1$, let $\mathrm{nxt}(v) = (0, 0, v+1)$ if $v < N-1$, and $\mathrm{nxt}(N-1) = (1, 0, 0)$:
    - Set $P'(0, 0, v) = (0, 1, v-1)$ and $S'(0, 1, v) = \mathrm{nxt}(v)$.
    - If $\neg \mathrm{isSol}_I(v)$: set $S'(0, 0, v) = (0, 1, v)$ and $P'(0, 1, v) = (0, 0, v)$.
    - If $\mathrm{isSol}_I(v)$: set $S'(0, 0, v) = (0, 0, v)$ and $P'(0, 1, v) = (0, 1, v)$.

- **Phase $t = 1, b = 0$ (shifted copy of $I$ with $\mathbf{0}$ wired to end of Phase 0):**
  - For $(1, 0, 0)$: $P'(1, 0, 0) = (0, 1, N-1)$, $S'(1, 0, 0) = (1, 0, S(0))$.
  - For $1 \le u \le N-1$: $P'(1, 0, u) = (1, 0, P(u))$, $S'(1, 0, u) = (1, 0, S(u))$.

- **Phase $t = 1, b = 1$ (isolated 2-cycles, no self-loops):**
  - For every $u \in \{0, \dots, N-1\}$: $P'(1, 1, u) = (1, 1, u \oplus 1)$, $S'(1, 1, u) = (1, 1, u \oplus 1)$.

### Circuit Size and Runtime

Evaluating $\mathrm{valid}_0(P, S)$ uses 2 calls to $(P, S)$ (and can even be precomputed in polynomial time when constructing $f(I)$). Evaluating $\mathrm{isSol}_I(v)$ uses at most 4 calls to $(P, S)$. All arithmetic ($v \pm 1$, $u \oplus 1$, comparisons with $0$ and $N-1$) takes $O(n)$ gates. Hence $|P'|, |S'| = O(|P| + |S| + n) = \mathrm{poly}(n+2)$, and both $f$ and $g$ are polynomial-time computable.

### Exact Arc & Degree Analysis (Case B)

We verify every vertex's incident arcs in $G(P', S')$:

1. **$(0, 0, 0)$:** By `def:eotl`, it has no incoming arc (and indeed no $x$ has $S'(x) = (0,0,0)$: even $u$ with $S(u)=0$ maps $(1,0,u)$ to $(1,0,0) \neq (0,0,0)$). Since $S'(0,0,0) = (0,1,0)$ and $P'(0,1,0) = (0,0,0)$, it has out-degree $1$. Thus $\mathbf{0}_{n+2}$ is a proper source.
2. **$(0, 1, 0)$:** Incoming arc from $(0,0,0)$; outgoing arc to $(0,0,1)$ (since $P'(0,0,1) = (0,1,0)$ for $n \ge 1$). Degree $(1, 1)$ — not a solution.
3. **$(0, 0, v)$ for $1 \le v \le N-1$:**
   - Incoming: $P'(0,0,v) = (0,1,v-1)$ and $S'(0,1,v-1) = (0,0,v)$ unconditionally (whether or not $v-1$ is a solution). So $\mathrm{in} = 1$.
   - Outgoing: If $\neg\mathrm{isSol}_I(v)$, $S'(0,0,v) = (0,1,v)$ and $P'(0,1,v) = (0,0,v)$, so $\mathrm{out} = 1$ (not a solution). If $\mathrm{isSol}_I(v)$, $S'(0,0,v) = (0,0,v)$ while $P'(0,0,v) = (0,1,v-1) \neq (0,0,v)$, so $\mathrm{out} = 0$ (**sink**; $g(0,0,v) = v$ is a valid solution of $I$).
4. **$(0, 1, v)$ for $1 \le v \le N-1$:**
   - Incoming: If $\neg\mathrm{isSol}_I(v)$, matched with $(0,0,v)$, so $\mathrm{in} = 1$. If $\mathrm{isSol}_I(v)$, $P'(0,1,v) = (0,1,v)$ while $S'(0,1,v) = \mathrm{nxt}(v) \neq (0,1,v)$, so $\mathrm{in} = 0$.
   - Outgoing: $S'(0,1,v) = \mathrm{nxt}(v)$, and $P'(\mathrm{nxt}(v)) = (0,1,v)$ unconditionally (for $v < N-1$, $P'(0,0,v+1) = (0,1,v)$; for $v = N-1$, $P'(1,0,0) = (0,1,N-1)$). So $\mathrm{out} = 1$.
   - Hence $(0,1,v)$ has degree $(1,1)$ when $\neg\mathrm{isSol}_I(v)$, and is a **source** $(0,1)$ when $\mathrm{isSol}_I(v)$ (with $g(0,1,v) = v$, a valid solution of $I$).
5. **$(1, 0, 0)$:**
   - Incoming: $P'(1,0,0) = (0,1,N-1)$ and $S'(0,1,N-1) = (1,0,0)$, so $\mathrm{in} = 1$. (Any $u \neq 0$ with $S(u)=0$ has $S'(1,0,u) = (1,0,0)$, which is rejected because $P'(1,0,0) \neq (1,0,u)$, matching the `def:eotl` exclusion of arcs into $0$.)
   - Outgoing: $S'(1,0,0) = (1,0,S(0))$. Since $\mathrm{valid}_0(P, S)$ holds, $S(0) \neq 0$ and $P(S(0)) = 0$, so $P'(1,0,S(0)) = (1,0,0)$, giving $\mathrm{out} = 1$. Not a solution.
6. **$(1, 0, u)$ for $1 \le u \le N-1$:**
   - Incoming: $P'(1,0,u) = (1,0,P(u))$. If $P(u) = 0$, then $S'(1,0,0) = (1,0,S(0))$ equals $(1,0,u)$ iff $S(0) = u$. If $P(u) \neq 0$, then $S'(1,0,P(u)) = (1,0,S(P(u)))$ equals $(1,0,u)$ iff $S(P(u)) = u$. Thus $\mathrm{in}_{G'}(1,0,u) = \mathrm{in}_G(u)$.
   - Outgoing: $S'(1,0,u) = (1,0,S(u))$. If $S(u) = 0$, then $P'(1,0,0) = (0,1,N-1) \neq (1,0,u)$, so no arc. If $S(u) \neq 0$, then $P'(1,0,S(u)) = (1,0,P(S(u)))$ equals $(1,0,u)$ iff $P(S(u)) = u$. Thus $\mathrm{out}_{G'}(1,0,u) = \mathrm{out}_G(u)$.
   - Hence $(1,0,u)$ is a solution of $f(I)$ iff $u$ is a solution of $I$, and $g(1,0,u) = u$.
7. **$(1, 1, u)$ for all $u \in \{0, \dots, N-1\}$:** Forms a 2-cycle with $(1, 1, u \oplus 1)$ since $n \ge 1$ ensures $u \oplus 1 \neq u$. Degree $(1, 1)$ — not a solution.

Thus the solution set of $f(I)$ is exactly
$$\{ (0,0,v),\, (0,1,v),\, (1,0,v) : v \in S_I \},$$
and $g$ maps every solution of $f(I)$ to a solution of $I$.

### Identification of the Path-Following Output

Since $\mathrm{valid}_0(P, S)$ holds, $I$ has at least one solution $v \in \{1, \dots, N-1\}$ (by the parity/handshaking lemma on $G(P, S)$, since $\mathbf{0}$ has $\mathrm{out} - \mathrm{in} = 1$). Let $v^* = \min S_I \in \{1, \dots, N-1\}$ be the lexicographically smallest solution of $I$.

By items 1–4 above, for every $0 \le v < v^*$, we have $\neg\mathrm{isSol}_I(v)$, so the arcs form the directed chain
$$(0,0,0) \to (0,1,0) \to (0,0,1) \to (0,1,1) \to \dots \to (0,0,v^*).$$
At $(0,0,v^*)$, since $\mathrm{isSol}_I(v^*)$ holds, $(0,0,v^*)$ is a sink ($\mathrm{out} = 0$). Therefore the unique path starting at $\mathbf{0}_{n+2}$ ends at $x^* = (0,0,v^*)$ after exactly $2v^*$ steps, and the algorithm outputs $g(x^*) = v^*$.

### Complexity Upper Bound ($\mathrm{FP}^{\mathrm{NP}}$)

Consider the decision language
$$L_{\mathrm{EoL}} = \{ \langle I, k \rangle : I = (P, S) \text{ has } \mathrm{valid}_0(P,S) \text{ and } \exists v \in \{1, \dots, k\} \text{ with } \mathrm{isSol}_I(v) \}.$$
Given $\langle I, k \rangle$ and a witness $v \in \{0,1\}^n$, checking $1 \le v \le k$ and $\mathrm{isSol}_I(v)$ takes polynomial time (at most 4 evaluations of $P, S$). Hence $L_{\mathrm{EoL}} \in \mathrm{NP}$.

If Case A ($\neg \mathrm{valid}_0(P, S)$) is permitted, an $\mathrm{FP}^{\mathrm{NP}}$ machine first checks $\mathrm{valid}_0(P, S)$ deterministically in polynomial time and outputs $v^* = 0, x^* = (1,1,0)$ with $0$ oracle queries. Otherwise, using binary search over $k \in \{1, \dots, 2^n - 1\}$ with at most $n$ adaptive queries to $L_{\mathrm{EoL}}$ (e.g., $0$ queries when $n = 1$), the $\mathrm{FP}^{\mathrm{NP}}$ machine computes $v^*$ exactly (and hence also $x^* = (0,0,v^*)$). (In fact, $v^*$ is the optimum of a polynomial-time verifiable predicate, placing it in Krentel's $\mathrm{FOptP}$.)

If computing $g(x^*)$ (or $x^*$) were $\mathrm{PSPACE}$-hard under polynomial-time Turing reductions, then every language in $\mathrm{PSPACE}$ would lie in $\mathrm{P}^{\mathrm{FP}^{\mathrm{NP}}} = \mathrm{P}^{\mathrm{NP}} = \Delta_2^p$. Since $\Delta_2^p \subseteq \mathrm{PH} \subseteq \mathrm{PSPACE}$, this implies $\mathrm{PSPACE} = \mathrm{PH} = \Delta_2^p$. $\square$

---

## Proof of Theorem 2 (All $X \in \mathrm{PPAD}$, Conjecture A)

Let $X \in \mathrm{PPAD}$ be any problem with solution set $S_I \subseteq \{0,1\}^{\le m(|I|)}$ where $m = m(|I|) = \mathrm{poly}(|I|)$ (matching `paper.tex` L146–148), polynomial-time verification predicate $R_X(I, s)$ for $s \in \{0,1\}^{\le m}$, and polynomial-time reduction $(f_0, g_0)$ from $X$ to `EoL` where $f_0(I) = (P_0, S_0)$ acts on $\{0,1\}^{n_0(|I|)}$ (under the standard `TFNP` reduction signature where $g_0 = g_0(I, u)$ may read $I$, as in `paper.tex` L346–347).

Define the bijective **shortlex** encoding $e : \{0,1\}^{\le m} \to \{1, \dots, 2^{m+1}-1\}$ by $e(s) = 2^{|s|} + \mathrm{val}(s)$ (i.e., the binary integer whose bit representation is `1` followed by $s$, so $e(\varepsilon) = 1$, $e(0) = 2$, $e(1) = 3$, etc.; notice $e^{-1}(w)$ is self-delimiting and computable in polynomial time without knowing $m$).

Set $k = \max(m + 2, n_0, |I|)$ (so $k \ge 2$ and $2^{m+1} - 1 < 2^k$). Construct $f_X(I) = (P', S')$ on $\{0,1\}^{k+2} \cong \{0,1\} \times \{0,1\} \times \{0, \dots, 2^k - 1\}$ identically to Case B of Theorem 1, except:
- In Phase $t = 0$, index $w = 0$ is always treated as a non-solution ($(0,0,0) \to (0,1,0) \to (0,0,1)$); for $1 \le w \le 2^{m+1} - 1$, test $R_X(I, e^{-1}(w))$; for $w \ge 2^{m+1}$, treat as a non-solution. Define $g_X(I, (0, b, w)) = e^{-1}(w)$ (for $1 \le w \le 2^{m+1} - 1$; arbitrary otherwise, since no other $w$ in Phase 0 is ever a solution).
- In Phase $t = 1, b = 0$: on $u \in \{0, \dots, 2^{n_0} - 1\}$, embed $(P_0, S_0)$ with $P'(1,0,0) = (0,1,2^k - 1)$ and $S'(1,0,0) = (1,0,S_0(0))$ (since $I$ is a valid instance of $X$ and $(f_0, g_0)$ is a reduction to `EoL`, $\mathrm{valid}_0(P_0, S_0)$ holds); on $u \ge 2^{n_0}$, place 2-cycles $u \leftrightarrow u \oplus 1$ (since $2^{n_0} \ge 2$ is even when $n_0 \ge 1$ — if $n_0 = 0$ this cannot yield a valid `EoL` instance — every pair $\{u, u \oplus 1\}$ lies inside $\{2^{n_0}, \dots, 2^k - 1\}$). Define $g_X(I, (1, 0, u)) = g_0(I, u|_{n_0})$ (taking the low $n_0(|I|)$ bits of $u$, using the standard reduction convention that $g_X$ may read $I$).
- In Phase $t = 1, b = 1$: 2-cycles $(1, 1, u) \leftrightarrow (1, 1, u \oplus 1)$.

Since $k \ge |I|$, circuit sizes of $P', S'$ are $\mathrm{poly}(|I|) = \mathrm{poly}(k+2)$ as required by `def:eotl`. Every solution of $f_X(I)$ maps via $g_X$ to a solution of $I$. Because $X$ is total, $S_I \neq \emptyset$; letting $s^* = \arg\min_{s \in S_I} e(s)$ be the shortlex-smallest solution of $I$ (equivalently, lexicographically smallest when all solutions have fixed length $m$), the path from $\mathbf{0}_{k+2}$ terminates at $x^* = (0, 0, e(s^*))$ in $2 e(s^*)$ steps, and outputs $g_X(I, x^*) = s^*$. By binary search over $r \in \{1, \dots, 2^{m+1} - 1\}$ with at most $m + 1$ adaptive queries to the $\mathrm{NP}$ oracle $\{ \langle I, r \rangle : \exists s \in \{0,1\}^{\le m},\; e(s) \le r \wedge R_X(I, s) \}$, both $x^*$ and $s^*$ are computable in $\mathrm{FP}^{\mathrm{NP}}$. $\square$

---

## Remark on Non-Dangling-Pointer Variant

Notice that if one checks `CDT09`/`FGHS`'s dangling-pointer formulation (`P(S(x)) != x or S(P(x)) != x != 0`), then in Theorem 1 (Case B) we simply replace `isSol_I(v)` by `(v != 0) and (P(S(v)) != v or S(P(v)) != v)`. None of the non-solution vertices in $f(I)$ have dangling pointers (as checked in `verify.py`), and every solution vertex $(0,0,v), (0,1,v), (1,0,v)$ is a valid solution with $g$ mapping it to $v$. Thus the counterexample holds under both definitions of `EoL`.

## Verification

Run `.venv/bin/python -B -W error -u targets/goldberg-1506.04882-path-following-pspace/verify.py`, which exhaustively checks all 4 valid `EoL` instances for $n=1$, all 12,288 valid `EoL` instances for $n=2$, and 1,512 random + adversarial instances for $n=3, 4, 5$ (including self-loops, edges targeting $0$, dangling pointers, adjacent solutions, and solution uniquely at $2^n - 1$), plus Case A invalid fallback and Theorem 2's variable-length shortlex encoding $e(s) = 2^{|s|} + \mathrm{val}(s)$. Output: `PASS` (13,804 Theorem 1 verified instances + Case A & Theorem 2 tests).
