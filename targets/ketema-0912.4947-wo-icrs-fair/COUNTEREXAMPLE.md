# Counterexample to Ketema–Simonsen (2010): Weakly Orthogonal iCRSs and Fair Normalising Strategies

## 1. Prior Art Attribution

The 2-rule collapsing TRS $\mathcal{C} = (\{P, S\}, \{P(S(Z)) \to Z, S(P(Z)) \to Z\})$ and the oscillating infinite term $q = P^1 S^2 P^3 S^4 P^5 S^6 \cdots$ were introduced by Endrullis, Grabmayer, Hendriks, Klop, and van Oostrom (*Unique Normal Forms in Infinitary Weakly Orthogonal Term Rewriting*, `arXiv:0911.1009`, RTA 2010; journal version *LMCS* **10**(2:7):1–33, 2014) to refute the infinitary unique normal forms property ($\mathrm{UN}^\infty$). Neither `arXiv:0911.1009` nor the cited van Oostrom (1999) finitary counterexample to outermost-fair head-normalisation treats fair or needed-fair strategies on $(\mathcal{C}, q)$.

Here we show that **all three** main normalisation theorems of Ketema and Simonsen (*LMCS* **6**(1:7), 2010, `arXiv:0912.4947v1`)—Theorems `thm:outermostfair`, `thm:fair`, and `thm:neededfair`—as well as Lemma `lem:outermost_help`, **fail** for fully-extended, weakly orthogonal iCRSs, using $(\mathcal{C}, q)$ and the open leftmost-outermost reduction $T$. (Note: the paper's conjecture does not impose non-collapsingness; the non-collapsing weakly orthogonal case is outside the scope of this refutation.)

## 2. The iCRS $\mathcal{C}$ and Weak Orthogonality

Let $\Sigma = \{P, S\}$ where $P$ and $S$ are unary function symbols (arity $1$), and let $Z$ be a nullary meta-variable. Define $R = \{r_1, r_2\}$ by:
$$r_1 : P(S(Z)) \to Z, \qquad r_2 : S(P(Z)) \to Z.$$

Verify all required properties from `0912.4947v1.tex` Section 2:

- **Valid iCRS:** Both left-hand sides are finite closed patterns with function symbols at the root; all meta-variables in each RHS ($Z$) occur in the corresponding LHS; both RHSs are closed and consist of a single nullary meta-variable $Z$, trivially satisfying the finite chains property.
- **Left-linear:** $Z$ occurs once in each LHS.
- **Fully-extended** (Definition `def:fully_extended`): Vacuously true, since neither LHS contains any abstraction.
- **Weakly orthogonal** (left-linear and all critical pairs trivial): Enumerate all non-variable overlaps between copies of $r_1, r_2$ (with fresh meta-variables $Z_1, Z_2$), excluding root self-overlaps:
  - $r_1$ and $r_2$ at $\epsilon$: impossible since $P \neq S$.
  - $r_1$ at $\epsilon$ overlapped by $r_2$ at position $1$: $S(Z_1) = S(P(Z_2))$ yields $\bar{\sigma}(Z_1) = P(\bar{\sigma}(Z_2))$. For any term $t$, $P(S(P(t)))$ reduces via $r_1$ at $\epsilon$ to $P(t)$, and via $r_2$ at $1$ to $P(t)$. **Trivial critical pair** $\langle P(t), P(t) \rangle$.
  - $r_2$ at $\epsilon$ overlapped by $r_1$ at position $1$: symmetrically, $S(P(S(t)))$ reduces via both rules to $S(t)$. **Trivial critical pair** $\langle S(t), S(t) \rangle$.
  - $r_1$ overlapped by $r_1$ at position $1$: impossible ($S \neq P$).
  - $r_2$ overlapped by $r_2$ at position $1$: impossible ($P \neq S$).

  Note that $\mathcal{C}$ is first-order and has finite right-hand sides (every term is an infinite right-associated string in $\{P, S\}^\omega$, with positions encoded as $1^d$ for $d \in \mathbb{N}$).

## 3. Initial Term $q$ and Two Distinct Normal Forms

Writing unary terms as infinite words over $\{P, S\}$ (dropping right-associated parentheses), define
$$q := P^1 S^2 P^3 S^4 P^5 S^6 \cdots = \prod_{n=1}^{\infty} X_n^n, \qquad X_n := \begin{cases} P & \text{if } n \text{ is odd}, \\ S & \text{if } n \text{ is even}. \end{cases}$$
Clearly $q$ is a valid term in the metric completion of finite terms over $\Sigma$, with positions $\mathcal{P}os(q) = \{1^d : d \in \mathbb{N}\}$.

A term is a normal form iff it contains neither $PS$ nor $SP$ as a factor; thus $P^\omega$ and $S^\omega$ are distinct normal forms (distance $2^0 = 1$).

- **Reduction $D_S : q \twoheadrightarrow^\omega S^\omega$ (using only $r_1$-steps):**
  Group $q = (P^1 S^2)(P^3 S^4)(P^5 S^6)\cdots$. For $k = 1, 2, \dots$, suppose blocks $1, \dots, k-1$ have already been reduced to $S^{k-1}$. Block $k$ is $P^{2k-1} S^{2k}$, starting at depth $k-1$. Applying $r_1$ ($PS \to \varepsilon$) exactly $2k-1$ times inside block $k$ reduces it to the single symbol $S$, leaving prefix $S^k$. Every step in block $k$ contracts a redex at depth $\ge k-1$. Since $k-1 \to \infty$ and every prefix $S^k$ is preserved by all subsequent steps, $D_S$ is strongly convergent of length $\omega$ with final term $S^\omega$. Moreover, **every step of $D_S$ is an $r_1$-step**.

- **Reduction $D_P : q \twoheadrightarrow^\omega P^\omega$ (using only $r_2$-steps):**
  Group $q = P^1 (S^2 P^3)(S^4 P^5)(S^6 P^7)\cdots$. Keeping the leading $P^1$ at depth $0$, for $k = 1, 2, \dots$ reduce block $S^{2k} P^{2k+1}$ (starting at depth $k$) in $2k$ steps of $r_2$ ($SP \to \varepsilon$) to a single $P$, leaving prefix $P^{k+1}$. Every step in block $k$ occurs at depth $\ge k \to \infty$, so $D_P$ is strongly convergent of length $\omega$ with final term $P^\omega$. Moreover, **every step of $D_P$ is an $r_2$-step**.

## 4. The Leftmost-Outermost Reduction $T = (s_t)_{t < \omega}$

Define $T = (s_t)_{t < \omega}$ starting at $s_0 = q$ by contracting, at every step $t \in \mathbb{N}$, the unique outermost redex (i.e., the redex at minimum depth $d_t$). Since every term is unary, all positions are linearly ordered by prefix, so every non-normal term has a unique outermost redex.

**Claim 1 (Exact trajectory).** Every $t \in \mathbb{N}$ lies in a unique interval $[m(m-1),\, m(m+1))$ for an integer $m \ge 1$, and:
1. For $t = m(m-1) + j$ with $0 \le j \le m-1$:
   $$s_t = P^{m-j} S^{2m-j} P^{2m+1} S^{2m+2} P^{2m+3} \cdots,$$
   the unique outermost redex is $r_1$ at depth $d_t = m - j - 1$, and contracting it gives $s_{t+1}$.
2. For $t = m^2 + j$ with $0 \le j \le m-1$:
   $$s_t = S^{m-j} P^{2m+1-j} S^{2m+2} P^{2m+3} S^{2m+4} \cdots,$$
   the unique outermost redex is $r_2$ at depth $d_t = m - j - 1$, and contracting it gives $s_{t+1}$.

*Proof.* By induction on $m$ and $j$. For $m = 1, j = 0$, $s_0 = P^1 S^2 P^3 S^4 \cdots = q$. In case (1), the first two runs are $P^{m-j}$ (length $m-j \ge 1$) and $S^{2m-j}$ (length $2m-j \ge m+1 \ge 2$), so the shallowest occurrence of $PS$ or $SP$ is $PS$ at depth $m-j-1$. Contracting $r_1$ removes one $P$ and one $S$, yielding $P^{m-j-1} S^{2m-j-1} P^{2m+1} \cdots$; at $j = m-1$ ($t+1 = m^2$), the $P$-run vanishes and we obtain $S^m P^{2m+1} S^{2m+2} \cdots$, matching case (2) at $j = 0$. In case (2), the first two runs are $S^{m-j}$ (length $m-j \ge 1$) and $P^{2m+1-j}$ (length $2m+1-j \ge m+2 \ge 3$), so the unique outermost redex is $SP$ at depth $m-j-1$; contracting $r_2$ removes one $S$ and one $P$, and at $j = m-1$ ($t+1 = m^2 + m = m(m+1)$) we obtain $P^{m+1} S^{2m+2} P^{2m+3} \cdots$, matching case (1) for $m+1, j=0$. $\square$

In particular, in **every** term $s_t$, the second maximal run has length $b_2(t) \ge 2$.

## 5. Refutation of Theorems `thm:fair`, `thm:outermostfair`, `thm:neededfair`, and Lemma `lem:outermost_help`

**Claim 2 ($T$ is weakly continuous and $\mathcal{P}_{\mathrm{true}}$-fair).**
- $T$ is an open transfinite reduction of domain $\alpha = \omega > 0$. It is vacuously weakly continuous (Definition in `0912.4947v1.tex`, Section 2.3.2), since there is no limit ordinal $\gamma < \omega$.
- Let $\beta < \omega$ and let $u$ be any redex in $s_\beta$, say at position $1^d$ (depth $d \ge 0$). Track the residual of $u$ across steps $t = \beta, \beta+1, \dots$ while $d_t < d_t(u)$:
  - Because $T$ contracts the minimum-depth redex, $d_t \le d_t(u)$ always holds.
  - If $d_t < d_t(u)$, we cannot have $d_t(u) = d_t + 1$: at depths $d_t, d_t+1, d_t+2$ the term $s_t$ contains $ABB$ (with $A \neq B$, since $b_2(t) \ge 2$), and $BB$ is not a redex. Hence $d_t(u) \ge d_t + 2$.
  - Thus the contracted redex pattern covers only depths $\{d_t, d_t+1\}$, completely disjoint from $\{d_t(u), d_t(u)+1\}$, and $u_t$ lies strictly inside the substitution for the meta-variable $Z$ (at depth $d_t + 2$). Therefore $u_t$ has a unique residual $u_{t+1}$ in $s_{t+1}$, located at depth $d_{t+1}(u) = d_t(u) - 2$.
  - Since depths are non-negative integers and decrease by $2$ at every step where $d_t < d_t(u)$, there must exist $\gamma$ with $\beta \le \gamma \le \beta + \lfloor d/2 \rfloor < \beta + \omega$ such that $d_\gamma = d_\gamma(u)$, i.e., the unique residual of $u$ is contracted at step $\gamma$.

Hence $T$ satisfies clause (1) of Definition `def:pfair` for $\mathcal{P}_{\mathrm{true}}$, so $T$ is **fair**.

**Claim 3 ($T$ is also outermost-fair and needed-fair).**
- For $\mathcal{P}_{\mathrm{outermost}}$, every step $\gamma$ of $T$ contracts the unique minimum-depth (hence outermost) redex $u_\gamma$ of $s_\gamma$; by Claim 2 every redex $u$ in $s_\beta$ has its unique residual contracted at some $\gamma < \beta + \omega$, so clause (1) of Definition `def:pfair` holds directly and $T$ is **outermost-fair**.
- For $\mathcal{P}_{\mathrm{needed}}$, we prove in Section 6 that $\mathcal{P}_{\mathrm{needed}}(s_t) = \emptyset$ for all $t < \omega$, so clause (2) of Definition `def:pfair` holds vacuously for every redex in every $s_\beta$ and $T$ is **needed-fair**.

**Claim 4 ($T$ fails convergence and normalisation).**
By Claim 1, for every $m \ge 1$:
$$\mathrm{root}(s_{m(m-1)}) = P, \qquad \mathrm{root}(s_{m^2}) = S.$$
Since $P \neq S$, the distance between $s_{m(m-1)}$ and $s_{m^2}$ equals $2^0 = 1$ for every $m \ge 1$. Therefore $T$ is **not weakly convergent** (hence not strongly convergent) and does **not** reach a normal form.

Because $q$ admits strongly convergent reductions to normal forms ($D_S : q \twoheadrightarrow^\omega S^\omega$ and $D_P : q \twoheadrightarrow^\omega P^\omega$), the reduction $T$ simultaneously refutes:
- Theorem `thm:fair` (fair reductions are strongly convergent to normal form),
- Theorem `thm:outermostfair` (outermost-fair reductions are strongly convergent to normal form),
- Lemma `lem:outermost_help` (outermost-fair reductions of length $\ge \omega$ converge strongly to the given normal form), and
- Theorem `thm:neededfair` (needed-fair reductions are strongly convergent to normal form).

## 6. Bonus Observation: A Strongly Continuous Needed-Fair Reduction

For every $t < \omega$, Claim 1 writes $s_t$ either as $P^a S^b P^{2m+1} S^{2m+2} \cdots$ with $1 \le a < b < 2m+1$, or symmetrically as $S^a P^b S^{2m+2} P^{2m+3} \cdots$ with $1 \le a < b < 2m+2$. In the first case:
- Grouping $(P^a S^b)(P^{2m+1} S^{2m+2})\cdots$ yields a strongly convergent reduction $s_t \twoheadrightarrow^\omega S^\omega$ using **only $r_1$-steps** (no residual of any $r_2$-redex is ever contracted).
- Grouping $P^a (S^b P^{2m+1})(S^{2m+2} P^{2m+3})\cdots$ yields a strongly convergent reduction $s_t \twoheadrightarrow^\omega P^\omega$ using **only $r_2$-steps** (no residual of any $r_1$-redex is ever contracted).

The second case is symmetric. Consequently, $\mathcal{P}_{\mathrm{needed}}(s_t) = \emptyset$ for every $t < \omega$, so **every** open weakly continuous reduction starting at $q$ whose terms retain this property is vacuously needed-fair. In particular, we can build an open **strongly continuous** reduction $T_{\mathrm{nf}}$ starting at $q$ whose depths tend to $\infty$ and whose strong limit is $(PS)^\omega$:
- Starting from $s'_0 = q = P^1 S^2 P^3 S^4 P^5 S^6 \cdots$:
  - **Stage $0$:** apply $r_2$ once to $S^2 P^3$ (depth $2$), yielding $(PS)^1 P^2 S^4 P^5 S^6 \cdots$.
  - **Stage $k \ge 1$:** starting from $(PS)^k P^{k+1} S^{2k+2} P^{2k+3} S^{2k+4} \cdots$:
    1. Apply $r_1$ exactly $k$ times at depths $\ge 2k+1$ to reduce $P^{k+1} S^{2k+2}$ to $P^1 S^{k+2}$, yielding $(PS)^k P^1 S^{k+2} P^{2k+3} S^{2k+4} \cdots$.
    2. Apply $r_2$ exactly $k+1$ times at depths $\ge 2k+2$ to reduce $S^{k+2} P^{2k+3}$ to $S^1 P^{k+2}$, yielding $(PS)^{k+1} P^{k+2} S^{2k+4} P^{2k+5} \cdots$.
- Every intermediate term $s'_t$ has the form $(PS)^k \cdot w$ with $w = P^a S^b P^c S^{c+1} \cdots$ ($1 \le a < b < c$) or $(PS)^k P \cdot w'$ with $w' = S^a P^b S^c P^{c+1} \cdots$ ($1 \le a < b < c$).
  - Reducing every $PS$ pair inside $(PS)^k$ (using only $r_1$-steps) erases $(PS)^k$ completely and reduces $w$ (or $P w'$) to $S^\omega$ using only $r_1$-steps at depths tending to $\infty$.
  - Grouping $(PS)^k P = P (SP)^k$ (or $(PS)^k P S = P (SP)^k S$) and reducing every $SP$ pair (using only $r_2$-steps) leaves $P$ followed by a tail that reduces to $P^\omega$ using only $r_2$-steps at depths tending to $\infty$.
- Thus every $s'_t$ satisfies $\mathcal{P}_{\mathrm{needed}}(s'_t) = \emptyset$, so $T_{\mathrm{nf}}$ is vacuously needed-fair. Every step in stage $k$ occurs at depth $\ge 2k+1 \to \infty$, so $T_{\mathrm{nf}}$ is **strongly continuous** with strong limit $(PS)^\omega$, which is **not** a normal form (it contains redexes at every depth, and every rewrite step fixes $(PS)^\omega$).

## 7. Verification

Run `.venv/bin/python -B -W error -u targets/ketema-0912.4947-wo-icrs-fair/verify.py`. It uses pure integer/string/tuple arithmetic (zero floats, zero divisions) to verify:
1. All overlaps and critical pairs of $\mathcal{C} = \{P(S(Z)) \to Z, S(P(Z)) \to Z\}$ are strictly trivial, left-linear, and vacuously fully-extended.
2. The exact leftmost-outermost trajectory $T$ on a finite prefix of $q$ (with 200 runs, length $20100$) through $m = 18$ ($t = 342$ steps), verifying Claim 1 ($s_{m(m-1)}$ starts with $P^m S^{2m}$, $s_{m^2}$ starts with $S^m P^{2m+1}$), $b_2(t) \ge 2$, and explicit residual tracking proving every redex at depth $d$ in every $s_\beta$ ($\beta \le 120$) has its unique residual contracted within $2(\gamma - \beta) \le d$ steps.
3. The two normal-form reductions $D_S$ (only $r_1$-steps, depth $\ge k-1$) and $D_P$ (only $r_2$-steps, depth $\ge k$) on $q$ and on every $s_t$ ($t \le 120$), verifying $\mathcal{P}_{\mathrm{needed}}(s_t) = \emptyset$.
4. The bonus strongly continuous needed-fair reduction $T_{\mathrm{nf}}$ through $k = 10$ (reaching frozen prefix $(PS)^{11}$ with step depth strictly increasing across stages and lower-bounded by $2k+1$), verifying every intermediate term **as a whole** admits both an $r_1$-only reduction to $S^\omega$ and an $r_2$-only reduction to $P^\omega$.
