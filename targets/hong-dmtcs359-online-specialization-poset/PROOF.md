# Competitive Ratio of the Online Specialization Problem on General Partial Orders and Rooted Trees

**Target:** `hong-dmtcs359-online-specialization-poset`
**Primary Source:** Edwin S. Hong, *"The Online Specialization Problem"*, *Discrete Mathematics and Theoretical Computer Science* (DMTCS) Vol. **8** (2006), pp. 97–120 (`doi:10.46298/dmtcs.359`, `hal-00961104v1`, Section 6, p. 118; 20.8 years since acceptance).

---

## 1. Exact Problem Statement and Summary of Results

An instance $P = (F, c, p, \preceq)$ of the **online specialization problem** consists of:
- a finite set $F = \{f_1, \dots, f_n\}$ of $n \ge 1$ methods equipped with a partial order $\preceq$ (strict part $\prec$);
- a setup (creation) cost function $c : F \to [0, \infty)$;
- a processing cost function $p : F \to (0, \infty)$.

A finite input sequence $\sigma = (I_1, \dots, I_T)$ arrives online, where each input $I_t$ reveals a specialization level $\mathrm{lev}(I_t) \in F$. When $I_t$ arrives, the online algorithm may create any subset of previously uncreated methods (paying $c(g)$ once per newly created method $g$; created methods persist forever) and must process $I_t$ using some currently created method $g$ with $g \preceq \mathrm{lev}(I_t)$, paying $p(g)$.

Write $D(u) := \{g \in F : g \preceq u\}$ for the downward-closed set of methods able to process an input of level $u$, and for any nonempty $X \subseteq F$ with $X \cap D(u) \neq \emptyset$, write
$$p_X(u) := \min_{g \in X \cap D(u)} p(g).$$
The total cost of an algorithm $A$ creating set $X_A$ is $\mathrm{TOT}_A(\sigma) = \mathrm{CRE}_A(\sigma) + \mathrm{PROC}_A(\sigma)$ where $\mathrm{CRE}_A(\sigma) = \sum_{g \in X_A} c(g)$. The optimal offline algorithm chooses $X^* \subseteq F$ minimizing
$$\mathrm{OPT}^P(\sigma) = \sum_{g \in X^*} c(g) + \sum_{t=1}^{T} p_{X^*}(\mathrm{lev}(I_t))$$
subject to $X^* \cap D(\mathrm{lev}(I_t)) \neq \emptyset$ for all $1 \le t \le T$. (For the empty sequence $T=0$, $\mathrm{OPT}^P(\sigma)=0$ and any algorithm creating nothing pays $0$.)

We call $(F, c, p, \preceq)$ **monotone** if $g \prec f$ implies $c(g) \le c(f)$ and $p(g) > p(f)$. (Note that if $g \prec f$, $c(g) \le c(f)$, and $p(g) \le p(f)$, then $f$ is strictly dominated by $g$ and can always be replaced by $g$ at no greater cost.)

Hong (2006) proved that for monotone linearly ordered posets the optimal deterministic competitive ratio is $\Theta(\log n)$ (Theorem 2.1: $1 + 13\log_2 n$ upper; Theorem 2.2: $(\log_2 n)/4$ lower) and asked to eliminate the restriction on the partial ordering (Section 6, p. 118).

We resolve the asymptotic deterministic competitive ratio across both general posets and rooted trees, establishing a strict separation between trees and height-3 posets:

- **Theorem 1 (General posets — upper bound).** There is a deterministic online algorithm $\mathrm{GPOSA}$ that, for *every* finite poset $(F, c, p, \preceq)$ of size $n \ge 1$ (no monotonicity required, arbitrary $c : F \to [0,\infty)$ and $p : F \to (0,\infty)$, arbitrary sequence length $T$), achieves competitive ratio
  $$\mathrm{TOT}_{\mathrm{GPOSA}}(\sigma) \le \bigl(1 + 4\ln(n+1) + 8\ln(n+1)\,(8\ln(2n) + 2\ln 2)\bigr)\,\mathrm{OPT}(\sigma) = O(\log^2 n)\,\mathrm{OPT}(\sigma).$$
  (For $n=1$ it is $1$-competitive; the factor above is $\le 64\ln^2(2n) + 20\ln(2n) + 1$ for all $n \ge 2$.)

- **Theorem 2 (General posets — lower bound).** Any unweighted online set cover instance with $m$ sets and $r$ elements embeds in a strictly monotone height-3 poset of size $n = 1 + m + r$ with a unique minimum element $f_0$ ($c(f_0)=0, p(f_0)=1$), preserving deterministic competitive ratio up to factor $5/6$ (and capped below at $n/2$). Combined with the deterministic online set cover lower bound of Alon, Awerbuch, Azar, Buchbinder, and Naor (*SIAM J. Comput.* **39**(2):361–370, 2009), every deterministic online algorithm has competitive ratio
  $$\Omega\!\left(\frac{\log^2 n}{\log\log n}\right)$$
  already on strictly monotone height-3 posets. In particular, Hong's $O(\log n)$ bound does **not** extend to general posets, and closing the remaining $O(\log\log n)$ gap from the lower-bound side follows immediately from any corresponding improvement to the deterministic online set cover lower bound.

- **Theorem 3 (Monotone rooted trees and forests — tight $\Theta(\log n)$).** On any monotone rooted forest $(F, c, p, \preceq)$ of size $n \ge 2$, the deterministic centroid-subtree algorithm $\mathrm{TMLSA}$ (built on a corrected 4-threshold variant $\mathrm{ESA}_4$ of Hong's $\mathrm{ESA}$) achieves competitive ratio
  $$\mathrm{TOT}_{\mathrm{TMLSA}}(\sigma) \le (16 + 14\log_2 n)\,\mathrm{OPT}(\sigma) = O(\log n)\,\mathrm{OPT}(\sigma),$$
  matching Hong's $\Omega(\log n)$ lower bound on chains (Theorem 2.2) up to constants.

---

## 2. Proof of Theorem 1 (General Posets: Deterministic $O(\log^2 n)$ Upper Bound)

If $T = 0$, do nothing (cost $0$). If $n = 1$, buy $f_1$ on $I_1$ (cost equals $\mathrm{OPT}$). Assume $n \ge 2$ and $T \ge 1$.

### 2.1 Threshold-Covering Reformulation

For each $u \in F$, let the distinct processing costs among $\{p(g) : g \in D(u)\}$ be sorted strictly descending:
$$p_{u,1} > p_{u,2} > \dots > p_{u,r_u} > 0 \qquad (1 \le r_u \le |D(u)| \le n).$$
For $1 \le j \le r_u$, define the downward-threshold subset and step cost:
$$S(u, j) := \{g \in D(u) : p(g) \le p_{u,j}\}, \qquad \Delta_{u,j} := \begin{cases} 0 & \text{if } j = 1, \\ p_{u,j-1} - p_{u,j} & \text{if } 2 \le j \le r_u. \end{cases}$$
Observe that $D(u) = S(u,1) \supset S(u,2) \supset \dots \supset S(u,r_u) \neq \emptyset$.

**Lemma 1.1 (Telescoping identity).** *For any $u \in F$ and any $X \subseteq F$ with $X \cap D(u) \neq \emptyset$,*
$$p_X(u) = p_{u,r_u} + \sum_{j=2}^{r_u} \Delta_{u,j} \cdot \mathbf{1}[X \cap S(u,j) = \emptyset].$$

*Proof.* Let $k = \max\{j \in \{1,\dots,r_u\} : X \cap S(u,j) \neq \emptyset\}$. By nestedness of $S(u,j)$, we have $p_X(u) = p_{u,k}$ and $X \cap S(u,j) = \emptyset \iff j > k$. Thus the right-hand side is $p_{u,r_u} + \sum_{j=k+1}^{r_u} (p_{u,j-1} - p_{u,j}) = p_{u,k}$ (with an empty sum equal to $0$ when $k = r_u$). $\square$

Let $\mathcal{C} := \{(u, j) : u \in F,\; 1 \le j \le r_u\}$. Then $1 \le M := |\mathcal{C}| = \sum_{u \in F} r_u \le n^2$. Set
$$\beta := \ln(4M) \le 2\ln(2n).$$

### 2.2 The Algorithm $\mathrm{GPOSA}$

Maintain a monotonically growing set $X \subseteq F$ of created methods. Initially (before $I_1$), buy every method $g \in F$ with $c(g) = 0$ at cost $0$ and place it in $X$.

When $I_1$ arrives with $u_1 = \mathrm{lev}(I_1)$, set
$$B_0 := \min_{g \in D(u_1)} (c(g) + p(g)) > 0$$
(strictly positive since $p(g) > 0$ for all $g \in F$). Notice $\mathrm{OPT}(\sigma) \ge B_0$. Define phase budgets $B_k := 2^k B_0$ for integers $k = 0, 1, 2, \dots$, and initialize phase $k = 0$.

At the start of phase $k$, initialize:
- $F_k := \{g \in F : 0 < c(g) \le B_k\}$, with normalized weights $w_g := c(g)/B_k \in (0, 1]$ for all $g \in F_k$;
- $X_k := \emptyset$ (the methods added to $X$ *during* phase $k$);
- fractional variables $x^{(k)}_g := 0$ for all $g \in F_k$;
- dual variables $y^{(k)}_C := 0$ for all $C \in \mathcal{C}$, and $Y_k := \sum_{C \in \mathcal{C}} y^{(k)}_C = 0$.

For any state $(X, X_k, x^{(k)})$ in phase $k$, define the potential functions (writing $x^{(k)}(A) := \sum_{g \in A} x^{(k)}_g$):
$$\Phi_1 := \exp\!\left(\frac{1}{2}\sum_{g \in X_k} w_g - 2\beta \sum_{g \in F_k} w_g x^{(k)}_g\right), \qquad \Phi_2 := \sum_{\substack{C \in \mathcal{C} \\ X \cap S(C) = \emptyset}} \exp\!\Bigl(2\beta\bigl(x^{(k)}(S(C) \cap F_k) - 1\bigr)\Bigr),$$
$$\Phi := \frac{1}{2}\Phi_1 + \Phi_2, \qquad \Phi_2(g) := \sum_{\substack{C \in \mathcal{C}:\, g \in S(C) \\ X \cap S(C) = \emptyset}} \exp\!\Bigl(2\beta\bigl(x^{(k)}(S(C) \cap F_k) - 1\bigr)\Bigr).$$

Define the **flush** subroutine: while there exists $g \in F_k \setminus X$ satisfying
$$\Phi_2(g) \ge \frac{1}{2} w_g \Phi_1,$$
add $g$ to $X$ and to $X_k$ (breaking ties deterministically by smallest index $g \in \{f_1, \dots, f_n\}$, and keeping all $x^{(k)}$ unchanged). Since $|X|$ strictly increases and $|F_k| \le n$, flush terminates in at most $n$ additions.

When input $I_t$ arrives with level $u = \mathrm{lev}(I_t)$, process $j = 1, 2, \dots, r_u$ sequentially as follows:
- Set $C := (u, j)$. If $j \ge 2$, initialize $\Delta_{\mathrm{rem}} := \Delta_{u,j}$.
- Loop while $X \cap S(C) = \emptyset$ and ($j = 1$ or $\Delta_{\mathrm{rem}} > 0$):
  1. Run **flush**. If $X \cap S(C) \neq \emptyset$, exit the loop.
  2. Set $S := S(C) \cap F_k$.
  3. **If $j = 1$ and $S = \emptyset$:** end phase $k$, increment $k \leftarrow k+1$, initialize phase $k$, and continue the loop.
  4. Set $t_{\max} := \frac{1}{2}B_k - Y_k$ if $j = 1$, and $t_{\max} := \min(\Delta_{\mathrm{rem}}, \frac{1}{2}B_k - Y_k)$ if $j \ge 2$. If $t_{\max} = 0$, end phase $k$, increment $k \leftarrow k+1$, initialize phase $k$, and continue the loop.
  5. **If $j \ge 2$ and $S = \emptyset$:** set $y^{(k)}_C \leftarrow y^{(k)}_C + t_{\max}$, $Y_k \leftarrow Y_k + t_{\max}$, $\Delta_{\mathrm{rem}} \leftarrow \Delta_{\mathrm{rem}} - t_{\max}$, and continue the loop.
  6. **Otherwise ($S \neq \emptyset$ and $t_{\max} > 0$):** for $s \in [0, t_{\max}]$, define the continuous trajectory
     $$x_g(s) := \begin{cases} (x^{(k)}_g + 1/n) e^{s / c(g)} - 1/n & \text{if } g \in S, \\ x^{(k)}_g & \text{if } g \in F_k \setminus S, \end{cases}$$
     and let $\Phi_1(s)$, $\Phi_2(s)$, $\Phi_2(g; s)$ be evaluated at $x(s)$. For every $g \in F_k \setminus X$, define
     $$h_g(s) := \Phi_2(g; s) - \frac{1}{2} w_g \Phi_1(s).$$
     Let
     $$s^* := \min\!\Bigl(\{t_{\max}\} \cup \{s \in [0, t_{\max}] : \exists g \in F_k \setminus X \text{ with } h_g(s) = 0\}\Bigr).$$
     Update $x^{(k)}_g \leftarrow x_g(s^*)$ for all $g \in F_k$, $y^{(k)}_C \leftarrow y^{(k)}_C + s^*$, $Y_k \leftarrow Y_k + s^*$, and (if $j \ge 2$) $\Delta_{\mathrm{rem}} \leftarrow \Delta_{\mathrm{rem}} - s^*$. (Note: if $s^* = \frac{1}{2}B_k - Y_k$ or $s^* = \Delta_{\mathrm{rem}}$, the next iteration handles phase advance or exits.)

After completing $j = 1, \dots, r_u$, we have $X \cap S(u, 1) = X \cap D(u) \neq \emptyset$. Process $I_t$ using $\arg\min_{g \in X \cap D(u)} p(g)$.

*(Remark on exactness and computability: Each $h_g(s)$ is smooth and strictly increasing on $[0, t_{\max}]$ with $h_g(0) < 0$ after flush, so $s^*$ is uniquely determined and computable to arbitrary precision by bisection. Theorem 1 is proved above in the standard exact real-arithmetic online model without a formal bit-complexity analysis. As a brief sketch, if one lowers the flush threshold to $\frac{1}{4}w_g\Phi_1$ (stopping as soon as $h_g(s) \in [-\frac{1}{4}w_g\Phi_1(s), 0]$ so $d\Phi/ds \le 0$ still holds), preserving $\Delta\Phi \le 0$ on flush also requires lowering the coefficient of $\sum_{g \in X_k} w_g$ in $\Phi_1$'s exponent from $\frac{1}{2}$ to $\frac{1}{4}$, since $\frac{1}{2}(e^{w/4} - 1) \le \frac{1}{4}w$ for all $w \in [0, 1]$ by concavity and $e < 3 < (3/2)^4$ — whereas keeping the $\frac{1}{2}$ exponent breaks $\Delta\Phi \le 0$ at $w_g = 1$ with $\Phi_2(g) = \frac{1}{4}\Phi_1$, giving $\Delta\Phi = (\frac{1}{2}(e^{1/2} - 1) - \frac{1}{4})\Phi_1 > 0$. We do not carry out a full discretization or rounding-error analysis here.)*

### 2.3 Correctness, Invariants, and Termination

**Lemma 1.2 (Potential invariant).** *Throughout every phase $k$, $\Phi < 1$. Consequently, for every $C \in \mathcal{C}$ with $X \cap S(C) = \emptyset$, we have $x^{(k)}(S(C) \cap F_k) < 1$, and for every $g \in F_k$, we have $x^{(k)}_g < 1$.*

*Proof.* At the start of phase $k$, $X_k = \emptyset$ and $x^{(k)} = 0$, so $\Phi_1 = 1$ and $\Phi_2 \le M e^{-2\beta} = M/(16M^2) = 1/(16M) < 1/2$, whence $\Phi < 1$.

When **flush** adds $g \in F_k \setminus X$ to $X$ and $X_k$, we have $w_g \in (0, 1]$ and $\Phi_2(g) \ge \frac{1}{2}w_g \Phi_1$. For $f(w) := w - (e^{w/2} - 1)$, we have $f(0) = 0$, $f(1) = 2 - \sqrt{e} > 0$ (since $e < 4$), and $f''(w) = -\frac{1}{4}e^{w/2} < 0$; by concavity, $e^{w/2} - 1 \le w$ for all $w \in [0, 1]$. Thus the change in $\Phi$ when adding $g$ is
$$\Delta\Phi = \frac{1}{2}\Phi_1\,(e^{w_g/2} - 1) - \Phi_2(g) \le \frac{1}{2}\Phi_1 w_g - \frac{1}{2}\Phi_1 w_g = 0.$$

In step 5 ($S = \emptyset$), $x^{(k)}$ and $X$ do not change, so $\Phi$ is unchanged.

In step 6 ($S \neq \emptyset$), since $X \cap S(C) = \emptyset$, we have $S \subseteq F_k \setminus X$. After flush, $h_g(0) < 0$ for all $g \in F_k \setminus X$. Along $x(s)$, $x'_g(s) = (x_g(s) + 1/n)/c(g) > 0$ for $g \in S$ and $x'_g(s) = 0$ for $g \notin S$. Hence $\Phi_1(s)$ is strictly decreasing and each $\Phi_2(g; s)$ is nondecreasing, so every $h_g(s)$ is continuous and strictly increasing on $[0, t_{\max}]$, yielding $s^* > 0$ and $h_g(s) \le 0$ for all $s \in [0, s^*]$ and all $g \in S$. Differentiating $\Phi(s) = \frac{1}{2}\Phi_1(s) + \Phi_2(s)$ on $[0, s^*]$ gives:
$$\frac{d}{ds}\Phi(s) = \frac{1}{2}\Phi_1(s)\!\left(-2\beta\sum_{g \in S} w_g x'_g(s)\right) + \sum_{\substack{D \in \mathcal{C} \\ X \cap S(D) = \emptyset}} 2\beta \exp\!\Bigl(2\beta\bigl(x(S(D)\cap F_k; s) - 1\bigr)\Bigr) \sum_{g \in S(D)\cap S} x'_g(s)$$
$$= 2\beta \sum_{g \in S} x'_g(s)\Bigl(\Phi_2(g; s) - \tfrac{1}{2}w_g\Phi_1(s)\Bigr) = 2\beta \sum_{g \in S} x'_g(s)\,h_g(s) \le 0.$$
Therefore $\Phi(s^*) \le \Phi(0) < 1$.

Finally, if $X \cap S(C) = \emptyset$, then $\exp(2\beta(x^{(k)}(S(C)\cap F_k) - 1)) \le \Phi_2 < \Phi < 1$, forcing $x^{(k)}(S(C)\cap F_k) < 1$. Since $x^{(k)}_g$ starts at $0$ and is only incremented during step 6 when $g \in S(C) \cap F_k$ for some uncovered $C$, it follows that $x^{(k)}_g \le x^{(k)}(S(C)\cap F_k) < 1$ at all times (it can never reach $1$ without violating the uncovered-set bound). $\square$

**Termination.** In step 6, either $s^* = t_{\max}$ (ending the phase or finishing $j$), or $h_g(s^*) = 0$ for some $g \in F_k \setminus X$, in which case the very next flush adds $g$ to $X$. Since $|X|$ can increase at most $n$ times across the entire execution, and phase $k$ terminates at most once before $\mathrm{OPT} \ge B_k/(2\ln(n+1))$ (Lemma 1.4 below), the loop terminates in finitely many steps on every input.

### 2.4 Cost and Competitive-Ratio Bounds

**Lemma 1.3 (Per-phase cost).** *In every phase $k$, $Y_k \le \frac{1}{2}B_k$ and*
$$\sum_{g \in X_k} c(g) < (4\beta + 2\ln 2)\,B_k.$$

*Proof.* By step 4, $Y_k \le \frac{1}{2}B_k$ throughout phase $k$. During every step 6 update ($S \neq \emptyset$), by Lemma 1.2 we have $x(S; s) < 1$ on $[0, s^*]$ and $|S| \le |F_k| \le n$, so
$$\frac{d}{ds}\!\left(\sum_{g \in F_k} c(g)\,x_g(s)\right) = \sum_{g \in S} c(g)\,\frac{x_g(s) + 1/n}{c(g)} = x(S; s) + \frac{|S|}{n} < 1 + 1 = 2.$$
Integrating over phase $k$ yields $\sum_{g \in F_k} c(g) x^{(k)}_g \le 2Y_k \le B_k$, i.e., $\sum_{g \in F_k} w_g x^{(k)}_g \le 1$. By Lemma 1.2,
$$\frac{1}{2}\exp\!\left(\frac{1}{2}\sum_{g \in X_k} w_g - 2\beta\right) \le \frac{1}{2}\Phi_1 < \Phi < 1,$$
taking logarithms yields $\frac{1}{2}\sum_{g \in X_k} w_g < 2\beta + \ln 2$, and multiplying by $2B_k$ gives $\sum_{g \in X_k} c(g) < (4\beta + 2\ln 2)B_k$. $\square$

**Lemma 1.4 (Offline lower bound per completed phase).** *If phase $k$ terminates (advancing to phase $k+1$), then*
$$\mathrm{OPT}(\sigma) \ge \frac{B_k}{2\ln(n+1)}.$$

*Proof.* Let $X^* \subseteq F$ be an optimal offline solution for $\sigma$.

- *Case A:* Phase $k$ terminates at step 3 while processing $C = (u, 1)$ for some input $I_t$ of level $u$. Then $X \cap D(u) = \emptyset$ and $D(u) \cap F_k = \emptyset$. Since all zero-cost methods are already in $X$, every $g \in D(u)$ has $c(g) > B_k$. Because $X^* \cap D(u) \neq \emptyset$, we get $\mathrm{OPT}(\sigma) > B_k > B_k/(2\ln(n+1))$ (since $n \ge 2 \implies 2\ln(n+1) \ge 2\ln 3 > 1$).

- *Case B:* Phase $k$ terminates at step 4 because $Y_k = \frac{1}{2}B_k$. If $X^*$ contains any method $g$ with $c(g) > B_k$, then $\mathrm{OPT}(\sigma) > B_k > B_k/(2\ln(n+1))$. Otherwise, every $g \in X^*$ has $c(g) \le B_k$, so either $c(g) = 0$ (hence $g \in X$ since time $0$, so $y^{(k)}_C = 0$ for every $C$ with $g \in S(C)$) or $g \in F_k$.

  For every $g \in F_k$, whenever any $C \in \mathcal{C}$ with $g \in S(C)$ increases $y^{(k)}_C$ by $ds$ in step 6, $x^{(k)}_g$ satisfies $dx^{(k)}_g/ds = (x^{(k)}_g + 1/n)/c(g)$ (and $g$ is not yet in $X$). Once $g$ enters $X$, no constraint $C$ with $g \in S(C)$ ever increases $y^{(k)}_C$ again. Separating variables from $x^{(k)}_g = 0$ to its final value $x^{\mathrm{end}}_g < 1$ (Lemma 1.2) yields
  $$\frac{1}{c(g)}\sum_{\substack{C \in \mathcal{C} \\ g \in S(C)}} y^{(k)}_C = \int_0^{x^{\mathrm{end}}_g} \frac{dx}{x + 1/n} = \ln(nx^{\mathrm{end}}_g + 1) < \ln(n + 1).$$

  For each $u \in F$, let $N_u^{(k)}$ be the number of inputs $I_t$ of level $u$ whose processing enters phase $k$ (so $N_u^{(k)} \le N_u$, the total count of level-$u$ inputs in $\sigma$).
  - For $C = (u, 1)$: if $y^{(k)}_C > 0$, then $N_u \ge N_u^{(k)} \ge 1$, so $X^* \cap S(u, 1) \neq \emptyset$, giving $y^{(k)}_C \le \sum_{g \in X^* \cap S(C) \cap F_k} y^{(k)}_C$.
  - For $C = (u, j)$ with $j \ge 2$: if $X^* \cap S(C) \neq \emptyset$, then $y^{(k)}_C \le \sum_{g \in X^* \cap S(C) \cap F_k} y^{(k)}_C$; otherwise $X^* \cap S(C) = \emptyset$, and since each level-$u$ input entering phase $k$ initializes $\Delta_{\mathrm{rem}} = \Delta_{u,j}$ and increases $y^{(k)}_C$ by at most $\Delta_{u,j}$, we have $y^{(k)}_C \le N_u^{(k)}\Delta_{u,j}$.

  Summing over all $C \in \mathcal{C}$ and applying Lemma 1.1 (with $p_{u,r_u} > 0$) and $\ln(n+1) > 1$:
  $$\frac{1}{2}B_k = Y_k \le \sum_{g \in X^* \cap F_k} \sum_{\substack{C \in \mathcal{C} \\ g \in S(C)}} y^{(k)}_C + \sum_{u \in F} N_u^{(k)} \sum_{\substack{j=2 \\ X^* \cap S(u,j) = \emptyset}}^{r_u} \Delta_{u,j}$$
  $$\le \ln(n+1)\sum_{g \in X^*} c(g) + \sum_{\substack{u \in F \\ N_u \ge 1}} N_u\, p_{X^*}(u) \le \ln(n+1)\,\mathrm{OPT}(\sigma)$$
  (where every term with $N_u = 0$ already has $N_u^{(k)} = 0$, and every $u$ with $N_u \ge 1$ satisfies $X^* \cap D(u) \neq \emptyset$ so $p_{X^*}(u)$ is well-defined).
  Hence $\mathrm{OPT}(\sigma) \ge B_k/(2\ln(n+1))$. $\square$

*Proof of Theorem 1.* Let $K \ge 0$ be the final phase reached on $\sigma$. If $K = 0$, then $B_K = B_0 \le \mathrm{OPT}(\sigma) < 4\ln(n+1)\,\mathrm{OPT}(\sigma)$. If $K \ge 1$, then phase $K-1$ terminated, so by Lemma 1.4, $B_{K-1} \le 2\ln(n+1)\,\mathrm{OPT}(\sigma)$ and thus $B_K = 2B_{K-1} \le 4\ln(n+1)\,\mathrm{OPT}(\sigma)$. In either case,
$$\sum_{k=0}^{K} B_k = (2^{K+1} - 1)B_0 < 2B_K \le 8\ln(n+1)\,\mathrm{OPT}(\sigma).$$

By Lemma 1.3 and $\beta = \ln(4M) \le 2\ln(2n)$, the total creation cost satisfies
$$\mathrm{CRE}_{\mathrm{GPOSA}}(\sigma) = \sum_{k=0}^{K} \sum_{g \in X_k} c(g) \le (4\beta + 2\ln 2)\sum_{k=0}^{K} B_k \le 8\ln(n+1)\,(8\ln(2n) + 2\ln 2)\,\mathrm{OPT}(\sigma).$$

For the processing cost, let $X^{(t)}$ denote $X$ at the end of processing input $I_t$ (with $u = \mathrm{lev}(I_t)$). By Lemma 1.1, $\mathrm{GPOSA}$ pays
$$p_{X^{(t)}}(u) = p_{u,r_u} + \sum_{j=2}^{r_u} \Delta_{u,j}\,\mathbf{1}[X^{(t)} \cap S(u,j) = \emptyset].$$
First, $\sum_{t=1}^{T} p_{\mathrm{lev}(I_t), r_{\mathrm{lev}(I_t)}} \le \sum_{t=1}^{T} p_{X^*}(\mathrm{lev}(I_t)) \le \mathrm{OPT}(\sigma)$. Second, whenever $X^{(t)} \cap S(u,j) = \emptyset$ ($j \ge 2$), the loop for $(u,j)$ terminated only when $\Delta_{\mathrm{rem}}$ reached $0$, so $\sum_{k=0}^{K} y^{(k)}_{u,j}$ increased by the full amount $\Delta_{u,j}$ during the processing of $I_t$. Summing over all $t$ and $(u,j)$ and applying Lemma 1.3 gives
$$\mathrm{PROC}_{\mathrm{GPOSA}}(\sigma) \le \mathrm{OPT}(\sigma) + \sum_{k=0}^{K} Y_k \le \mathrm{OPT}(\sigma) + \frac{1}{2}\sum_{k=0}^{K} B_k \le \bigl(1 + 4\ln(n+1)\bigr)\,\mathrm{OPT}(\sigma).$$

Adding creation and processing costs yields Theorem 1. $\square$

---

## 3. Proof of Theorem 2 (General Posets: $\Omega(\log^2 n / \log\log n)$ Lower Bound)

Recall the **unweighted online set cover** problem: given a ground set $U$ of size $r$ and a family $\mathcal{S} \subseteq 2^U$ of $m$ subsets (covering $U$, with $U \cap \mathcal{S} = \emptyset$) known upfront, a sequence of elements $u_1, \dots, u_\ell \in U$ arrives online; upon each arrival of an uncovered element $u_t$, the algorithm must irrevocably add at least one set $S \in \mathcal{S}$ containing $u_t$ to its cover $\mathcal{A}$, aiming to minimize $|\mathcal{A}|$ relative to the minimum offline cover size $\mathrm{OPT}_{\mathrm{OSC}}$ of $\{u_1, \dots, u_\ell\}$.

**Lemma 2.1 (Reduction to strictly monotone height-3 posets).** *Given any unweighted online set cover instance $(U, \mathcal{S})$ with $|U| = r \ge 1$, $|\mathcal{S}| = m \ge 1$, a fresh element $f_0 \notin \mathcal{S} \cup U$, and $n := 1 + m + r$, define the strictly monotone height-3 poset $P = (F, c, p, \preceq)$ with $F = \{f_0\} \cup \mathcal{S} \cup U$ by setting $f_0 \prec S$ for all $S \in \mathcal{S}$, $S \prec u$ iff $u \in S$ (and $f_0 \prec u$ by transitivity), with costs:*
$$c(f_0) = 0, \quad c(S) = 1, \quad c(u) = n^2; \qquad p(f_0) = 1, \quad p(S) = \varepsilon := \frac{1}{10n}, \quad p(u) = \frac{\varepsilon}{2}.$$
*For any deterministic online algorithm $A$ for $P$, there is a deterministic online algorithm $A_{\mathrm{OSC}}$ for $(U, \mathcal{S})$ such that on every input sequence $(u_1, \dots, u_\ell)$ with $\mathrm{OPT}_{\mathrm{OSC}} \ge 1$, there exists a corresponding input sequence $\sigma$ for $P$ with*
$$\frac{\mathrm{TOT}_A(\sigma)}{\mathrm{OPT}^P(\sigma)} \ge \min\!\left(\frac{n}{2},\; \frac{5}{6}\,\frac{|\mathcal{A}|}{\mathrm{OPT}_{\mathrm{OSC}}}\right).$$

*Proof.* Clearly $c(f_0) < c(S) < c(u)$ and $p(f_0) > p(S) > p(u) > 0$, so $P$ is strictly monotone of height $3$.

$A_{\mathrm{OSC}}$ initializes $\mathcal{A} := \emptyset$ and simulates $A$ on $P$. When an element $u \in U$ arrives:
- If $u$ is already covered by $\mathcal{A}$, do nothing.
- Otherwise, feed two copies of level-$u$ inputs $(u, u)$ to $A$. Add to $\mathcal{A}$ every set $S \in \mathcal{S}$ that $A$ creates during these two steps. If $A$ still has not created any set $S \in \mathcal{S}$ covering $u$, pick the first set $S_0 \in \mathcal{S}$ with $u \in S_0$ under a fixed ordering of $\mathcal{S}$ and add $S_0$ to $\mathcal{A}$ (such an $S_0$ exists because $\mathcal{S}$ covers $U$). Thus $A_{\mathrm{OSC}}$ covers every arriving element upon arrival and is a valid deterministic online set cover algorithm for $(U, \mathcal{S})$.

Let $\sigma$ be the resulting sequence of level-$u$ inputs fed to $A$. Since each distinct element $u \in U$ triggers $(u, u)$ at most once, $|\sigma| \le 2r$. Let $\mathcal{S}^* \subseteq \mathcal{S}$ be an optimal offline cover of $\{u_1, \dots, u_\ell\}$ ($|\mathcal{S}^*| = \mathrm{OPT}_{\mathrm{OSC}}$). Then $\mathcal{S}^*$ is a valid offline solution for $\sigma$ of cost
$$\mathrm{OPT}^P(\sigma) \le |\mathcal{S}^*| + |\sigma|\,\varepsilon \le \mathrm{OPT}_{\mathrm{OSC}} + \frac{2r}{10n} < \mathrm{OPT}_{\mathrm{OSC}} + \frac{1}{5} \le \frac{6}{5}\,\mathrm{OPT}_{\mathrm{OSC}}.$$
Also $\mathrm{OPT}^P(\sigma) < n + 1/5 < 2n$.

- If $A$ ever creates any method $u' \in U$, then $\mathrm{TOT}_A(\sigma) \ge c(u') = n^2$, so $\mathrm{TOT}_A(\sigma)/\mathrm{OPT}^P(\sigma) > n^2/(2n) = n/2$.
- Otherwise, $A$ only ever creates methods in $\{f_0\} \cup \mathcal{S}$. Each element added to $\mathcal{A}$ is either (a) a set $S \in \mathcal{S}$ actually created by $A$ (contributing $1$ to $\mathrm{CRE}_A(\sigma)$), or (b) a fallback set $S_0$ added when $u$ triggered $(u, u)$ and $A$ created no set covering $u$ (hence processed both copies using $f_0$, contributing $2p(f_0) = 2 > 1$ to $\mathrm{PROC}_A(\sigma)$ for this distinct $u$). Therefore $|\mathcal{A}| \le \mathrm{CRE}_A(\sigma) + \mathrm{PROC}_A(\sigma) = \mathrm{TOT}_A(\sigma)$, and
  $$\frac{\mathrm{TOT}_A(\sigma)}{\mathrm{OPT}^P(\sigma)} \ge \frac{5}{6}\,\frac{|\mathcal{A}|}{\mathrm{OPT}_{\mathrm{OSC}}}. \quad \square$$

*Proof of Theorem 2.* Alon, Awerbuch, Azar, Buchbinder, and Naor (*"The Online Set Cover Problem"*, *SIAM J. Comput.* **39**(2):361–370, 2009) prove that for unweighted online set cover with $r$ elements and $m$ sets, every deterministic online algorithm has competitive ratio $\Omega\!\bigl(\frac{\log m \log r}{\log\log m + \log\log r}\bigr)$ on a nonempty adversarial sequence (so $\mathrm{OPT}_{\mathrm{OSC}} \ge 1$). Taking $m = \Theta(r)$ — specifically $m = r$ and $m = r + 1$ (or padding $P$ with one never-requested element $u_{\mathrm{pad}}$ satisfying $f_0 \prec u_{\mathrm{pad}}$, $c(u_{\mathrm{pad}}) = n^2$, $p(u_{\mathrm{pad}}) = \varepsilon/2$, which preserves strict monotonicity, height $3$, and the unique minimum $f_0$) — covers all sufficiently large $n$ (both parities) with $m, r = \Theta(n)$, giving $\Omega(\log^2 n / \log\log n)$. Applying Lemma 2.1 yields the lower bound $\min(n/2, \Omega(\log^2 n / \log\log n)) = \Omega(\log^2 n / \log\log n)$ on strictly monotone height-3 posets of size $n$. $\square$

---

## 4. Proof of Theorem 3 (Monotone Rooted Trees and Forests: Tight $\Theta(\log n)$)

A poset $(F, \preceq)$ is a **rooted forest** if for every $u \in F$, the downward set $D(u) = \{g \in F : g \preceq u\}$ is totally ordered. Since different connected components (rooted trees) share no methods and incur strictly additive costs for both online and offline algorithms — and any singleton component $\{f_1\}$ of size $1$ is trivially $1$-competitive (buy $f_1$ on its first request) — it suffices to prove the $(16 + 14\log_2 n)$ bound for a single monotone rooted tree $\mathcal{T}$ of size $n \ge 2$ with unique root $f_1$. (We write $T = |\sigma|$ for the sequence length; if $T = 0$, do nothing.)

By monotonicity, if $g \prec f$ and $p(g) \le p(f)$, then $c(g) \le c(f)$ and $p(g) \le p(f)$, so redirecting any use of $f$ to its ancestor $g$ never increases cost. Thus we assume without loss of generality that $g \prec f \implies c(g) \le c(f)$ and $p(g) > p(f)$. For $q \preceq u$ in $\mathcal{T}$, let $P(q, u) := \{g \in \mathcal{T} : q \preceq g \preceq u\}$ denote the unique tree path from $q$ to $u$.

### 4.1 Corrected 4-Threshold Subroutine $\mathrm{ESA}_4$

*(Note: Hong's proof of Lemma 3.5 for $\mathrm{ESA}$ writes $c(f^*) > \mathrm{PROC}(k_{z-1}-1) + p(f^*)$ in eq. (4) from the threshold $c(f) < 2\mathrm{PROC}(k-1) + p(f)$; replacing the threshold by $c(f) < 4\mathrm{PROC}(k-1)$ yields a completely elementary geometric doubling factor of $2$ with zero subtleties.)*

Given a finite totally ordered set $E = \{e_1, \dots, e_d\}$ with $0 = c'(e_1) \le c'(e_2) \le \dots \le c'(e_d)$ and $p(e_1) > p(e_2) > \dots > p(e_d) > 0$, define $\mathrm{ESA}_4(E, c', p)$ on $k \ge 0$ identical inputs as follows:
- For $k = 0$: do nothing ($\mathrm{PROC}(0) = \mathrm{CRE}(0) = 0$).
- For $k = 1$: create and use $g_1 := \arg\min_{f \in E}(c'(f) + p(f))$ (breaking ties by smallest $p(f)$).
- For step $t \ge 2$: let $f_b$ be the method used at step $t - 1$. Check the condition
  $$\mathrm{PROC}(t - 1) + p(f_b) > \mathrm{OPT}(t) := \min_{f \in E}\bigl(c'(f) + t\,p(f)\bigr). \tag{$\star$}$$
  If $(\star)$ is false, use $f_b$ on step $t$. If $(\star)$ is true, let
  $$f_x := \arg\min\bigl\{p(f) : f \in E,\; c'(f) < 4\,\mathrm{PROC}(t - 1)\bigr\}$$
  (breaking ties by smallest $c'(f)$), create $f_x$ if not yet created, and use $f_x$ on step $t$.

**Lemma 3.1 (Properties of $\mathrm{ESA}_4$).** *For any instance $\mathrm{ES}(E, c', p)$ as above:*
1. *(Well-definedness & processing bound)* *For every $t \ge 1$, $\mathrm{PROC}(t) \le \mathrm{OPT}(t)$. Whenever $(\star)$ holds at step $t \ge 2$, the candidate set is nonempty and $f_x$ satisfies $p(f_x) \le p(f^*) < p(f_b)$, where $f^*$ is optimal for $t$ inputs.*
2. *(Subadditivity)* *For all $k, j \ge 0$, $\mathrm{PROC}(k + j) \le \mathrm{PROC}(k) + \mathrm{PROC}(j)$.*
3. *(Creation bound)* *If $\mathrm{ESA}_4$ creates $m \ge 2$ distinct methods during steps $1, \dots, k$, then $\mathrm{CRE}(k) < 9\,\mathrm{PROC}(k - 1)$.*
4. *(Prefix monotonicity)* *Let $E_\ell = \{e_1, \dots, e_r\} \subset E$ ($1 \le r < d$) and $E_r = \{e_r, \dots, e_d\}$. Let $k^*$ be the first step at which $\mathrm{ESA}_4$ on $E$ creates a method in $E_r$ (or $\infty$), and let $k'$ be the first step at which $\mathrm{ESA}_4$ on $E_\ell$ creates $e_r$ (or $\infty$). Then:*
   - *(a) $\mathrm{PROC}_E(k) \le \mathrm{PROC}_{E_\ell}(k)$ for all $k \ge 0$;*
   - *(b) $k^* \le k'$, and $\mathrm{PROC}_E(k) = \mathrm{PROC}_{E_\ell}(k)$ for all $0 \le k < k^*$;*
   - *(c) If $k^* \ge 2$, then $\mathrm{CRE}_{E_\ell}(k) = \mathrm{CRE}_E(k^* - 1)$ for all $k^* - 1 \le k \le k' - 1$.*

*Proof.*
(1) At $t=1$, $\mathrm{PROC}(1) = p(g_1) \le c'(g_1) + p(g_1) = \mathrm{OPT}(1)$. Assume $\mathrm{PROC}(t-1) \le \mathrm{OPT}(t-1)$. If $(\star)$ is false, $\mathrm{PROC}(t) = \mathrm{PROC}(t-1) + p(f_b) \le \mathrm{OPT}(t)$. If $(\star)$ is true, let $f^*$ achieve $\mathrm{OPT}(t) = c'(f^*) + t p(f^*)$. Since $\mathrm{PROC}(t-1) \le \mathrm{OPT}(t-1) \le c'(f^*) + (t-1)p(f^*)$, subtracting from $(\star)$ yields $p(f^*) < p(f_b)$. Also $f_b$ was used on step $t-1$, so $p(f_b) \le \mathrm{PROC}(t-1)$, whence
$$c'(f^*) < c'(f^*) + t p(f^*) = \mathrm{OPT}(t) < \mathrm{PROC}(t-1) + p(f_b) \le 2\,\mathrm{PROC}(t-1) < 4\,\mathrm{PROC}(t-1).$$
Thus $f^*$ lies in the candidate set, so $f_x$ exists and satisfies $p(f_x) \le p(f^*) < p(f_b)$ (hence $f_x$ is strictly more specialized than all previously created methods). Then $\mathrm{PROC}(t) = \mathrm{PROC}(t-1) + p(f_x) \le \mathrm{OPT}(t-1) + p(f^*) \le c'(f^*) + t p(f^*) = \mathrm{OPT}(t)$.

(2) By (1), the per-step processing costs $p_1 \ge p_2 \ge \dots$ are nonincreasing, so $\sum_{t=1}^{k+j} p_t = \sum_{t=1}^k p_t + \sum_{t=k+1}^{k+j} p_t \le \sum_{t=1}^k p_t + \sum_{t=1}^j p_t$.

(3) Let $g_1, \dots, g_m$ ($m \ge 2$) be the methods created at steps $1 = k_1 < k_2 < \dots < k_m \le k$. Let $f^*$ be optimal at step $k_2$; then $c'(g_1) + p(g_1) \le c'(f^*) + p(f^*) \le \mathrm{OPT}(k_2) < \mathrm{PROC}(k_2 - 1) + p(g_1)$, so $c'(g_1) < \mathrm{PROC}(k_2 - 1)$. By definition of the candidate set, $c'(g_z) < 4\,\mathrm{PROC}(k_z - 1)$ for all $2 \le z \le m$. For each $3 \le z \le m$, let $f^*$ be optimal at step $k_z$. By (1), $p(f^*) < p(g_{z-1})$, so $f^*$ was excluded from the candidate set at step $k_{z-1}$, giving $c'(f^*) \ge 4\,\mathrm{PROC}(k_{z-1} - 1)$. On the other hand, $c'(f^*) < \mathrm{OPT}(k_z) < \mathrm{PROC}(k_z - 1) + p(g_{z-1}) \le 2\,\mathrm{PROC}(k_z - 1)$ (since $g_{z-1}$ was used on step $k_z - 1$). Combining gives $\mathrm{PROC}(k_z - 1) > 2\,\mathrm{PROC}(k_{z-1} - 1)$ for all $3 \le z \le m$. By induction, $\mathrm{PROC}(k_z - 1) \le 2^{-(m-z)}\mathrm{PROC}(k_m - 1)$ for $2 \le z \le m$. Therefore
$$\mathrm{CRE}(k) = c'(g_1) + \sum_{z=2}^{m} c'(g_z) < \mathrm{PROC}(k_2 - 1) + 4\sum_{z=2}^{m} \mathrm{PROC}(k_z - 1) < (1 + 4\cdot 2)\,\mathrm{PROC}(k_m - 1) \le 9\,\mathrm{PROC}(k - 1).$$

(4) Before step $k^*$, $\mathrm{ESA}_4$ on $E$ uses only methods in $E_\ell$. At $t=1$, if $k^* > 1$, then $g_1 \in E_\ell$ minimizes $c'(f)+p(f)$ over $E$, hence also over $E_\ell$ (with identical tie-breaking). By induction for $2 \le t < k^*$, if both executions match through step $t-1$, then $\mathrm{OPT}_E(t) \le \mathrm{OPT}_{E_\ell}(t)$:
- if $E_\ell$ triggers $(\star)$, then $E$ triggers $(\star)$ and picks $f_x \in E_\ell$ (since $t < k^*$), which also minimizes $p$ in $\{f \in E_\ell : c'(f) < 4\mathrm{PROC}(t-1)\}$ (identical tie-breaking);
- if $E$ triggers $(\star)$ and $E_\ell$ does not, then the optimal $f^*$ for $E$ at step $t$ cannot lie in $E_\ell$ (else $\mathrm{OPT}_E(t) = \mathrm{OPT}_{E_\ell}(t)$), so by (1), $p(f_x) \le p(f^*) \le p(e_r)$ and $f_x \in E_r$, forcing $t = k^*$.

Hence both executions agree completely on steps $1, \dots, k^* - 1$, proving the equality in (b).

For (a), when $k \ge k^*$ (so $k^* < \infty$), at step $k^*$ execution $E$ creates some $f_x \in E_r$, so for every $t \ge k^*$ it pays at most $p(f_x) \le p(e_r)$, while execution $E_\ell$ pays at least $p(e_r)$. Summing from $t=1$ to $k$ gives $\mathrm{PROC}_E(k) \le \mathrm{PROC}_{E_\ell}(k)$.

For $k^* \le k'$ and (c): if $k^* = 1$, then $k^* \le k'$ holds trivially (as $k' \ge 1$). If $k^* = \infty$, then both executions agree in lockstep on all steps $t \ge 1$ and never create a method in $E_r$, so $k' = \infty$ (hence $k^* \le k'$) and (c) is vacuous. For $2 \le k^* < \infty$, at step $k^*$ execution $E$ creates $f_x \in E_r$, so
$$c'(e_r) \le c'(f_x) < 4\,\mathrm{PROC}_E(k^* - 1) = 4\,\mathrm{PROC}_{E_\ell}(k^* - 1).$$
Since $\mathrm{PROC}_{E_\ell}(t - 1)$ is nondecreasing in $t$, at every step $t \ge k^*$ where $E_\ell$ triggers $(\star)$, $e_r$ belongs to the candidate set $\{f \in E_\ell : c'(f) < 4\,\mathrm{PROC}_{E_\ell}(t-1)\}$ and uniquely minimizes $p(f)$ over $E_\ell$. Thus $E_\ell$ creates *no* new method during steps $k^*, \dots, k'-1$, and creates $e_r$ on its first firing at $k' \ge k^*$. Hence $\mathrm{CRE}_{E_\ell}(k) = \mathrm{CRE}_E(k^* - 1)$ for all $k^* - 1 \le k \le k' - 1$. $\square$

*(Remark: restricting (c) to $k^* \ge 2$ avoids the boundary case $k^* = 1$ in which $E_\ell$ may create a single method $f \in E_\ell \setminus \{e_1\}$ at step $1$; Section 4.3 invokes (c) solely in Subcase 2a where $k^* \ge 2$, handling $k^* = 1$ directly in Subcase 2b.)*

### 4.2 The Tree Algorithm $\mathrm{TMLSA}$

Given a nonempty subtree $S \subseteq \mathcal{T}$ (with root $\mathrm{root}(S)$) and an already-created proper ancestor $q$ of $\mathrm{root}(S)$, define the **centroid subtree** $S_r \subseteq S$ as follows: starting at $x := \mathrm{root}(S)$, while $x$ has a child $y \in S$ whose subtree $S_y := \{z \in S : y \preceq z\}$ satisfies $2|S_y| > |S|$, replace $x \leftarrow y$; set $r := x$ and $S_r := \{z \in S : r \preceq z\}$. Observe:
1. $2|S_r| > |S|$, hence $|S \setminus S_r| < |S|/2$;
2. every child $y \in S$ of $r$ satisfies $|S_y| \le |S|/2$;
3. if $S \setminus S_r \neq \emptyset$, it is a connected subtree of $S$ with root $\mathrm{root}(S)$, so $q$ is still a proper ancestor of all nodes in $S \setminus S_r$.

Define $\mathrm{decompose}(q, S)$ recursively:
- If $S = \emptyset$, return.
- Find the centroid node $r \in S$ and split into $S_r$ and $S \setminus S_r$.
- Spawn worker $W = (q, r, S_r)$ responsible for all inputs with level in $S_r$.
- Recursively call $\mathrm{decompose}(q, S \setminus S_r)$.

**Initialization.** On the first input $I_1$, create the root $f_1$, spawn a fixed worker $(f_1, f_1, \{f_1\})$ (which processes level-$f_1$ inputs with $f_1$ forever and never quits), and call $\mathrm{decompose}(f_1, \mathcal{T}_y)$ for every child $y$ of $f_1$. (The active worker domains always partition $\mathcal{T}$.)

**Worker execution.** Each non-fixed worker $W = (q, r, S_r)$ maintains local counters $N_W[u] := 0$ for $u \in S_r$ and a processed-input count $M_W := 0$. For any $u \in S_r$, let $N_W(u) := \sum_{x \in S_r:\, u \preceq x} N_W[x]$. For any $u \in S_r$, let $\mathrm{ES}(q, u)$ denote $\mathrm{ES}(P(q, u), c'_q, p)$ where $c'_q(q) = 0$ and $c'_q(f) = c(f)$ for $f \neq q$.

When an input $I$ of level $u \in S_r$ is routed to $W$:
1. Increment $N_W[u] \leftarrow N_W[u] + 1$.
2. **Quit step:** Check if there exists $i \in S_r$ with $N_W(i) \ge 1$ such that $\mathrm{ESA}_4$ on $\mathrm{ES}(q, i)$ at step $N_W(i)$ uses some method $f$ with $r \preceq f$ (i.e., $f \in P(r, i)$).
   - If so, **create $r$** (if not yet created), retire $W$ (leaving $I$ unprocessed by $W$), spawn fixed worker $(r, r, \{r\})$, call $\mathrm{decompose}(r, S_y)$ for every child $y \in S_r$ of $r$, and re-route $I$ to the newly active worker covering $u$.
3. **Process step:** Otherwise, increment $M_W \leftarrow M_W + 1$, let $f^*$ be the method used by $\mathrm{ESA}_4$ on $\mathrm{ES}(q, r)$ at step $M_W$, create $f^*$ if not yet created, and process $I$ using $f^*$.

*(Since each re-routing moves $I$ from a worker spawned by $\mathrm{decompose}(q, S)$ into either the fixed worker $\{r\}$ or a child subtree $S_y$ with $|S_y| \le |S|/2$, and the initial child subtrees of $f_1$ have size $\le n - 1$, every input triggers at most $1 + \lfloor\log_2(n - 1)\rfloor \le 1 + \lfloor\log_2 n\rfloor$ quits before being processed.)*

### 4.3 Analysis of $\mathrm{TMLSA}$

Fix an optimal offline solution $X^* \subseteq \mathcal{T}$ for $\sigma$ (with sequence length $T \ge 1$, so $X^*$ is nonempty, and every input $I \in \sigma$ has a unique deepest ancestor in $X^*$, which serves $I$ in $\mathrm{OPT}$ because $p$ strictly decreases down paths). Note that $f_1$ need not lie in $X^*$. For each $v \in X^*$, let $V(v) \subseteq \mathcal{T}$ be the set of nodes that have an ancestor in $X^*$ and whose deepest such ancestor is $v$ (nodes with no ancestor in $X^*$ lie in no $V(v)$ and receive no inputs of $\sigma$), let $I(v)$ be the set of inputs processed by $v$ in $\mathrm{OPT}$ (so $\mathrm{lev}(I) \in V(v)$, and the sets $\{I(v)\}_{v \in X^*}$ partition $\sigma$), and let $\mathrm{OPT}(v) := c(v) + p(v)|I(v)|$, so $\sum_{v \in X^*} \mathrm{OPT}(v) = \mathrm{OPT}(\sigma)$.

For each created worker $W = (q, r, S_r)$, let $I(W)$ be the set of inputs *processed* by $W$ (excluding any input on which $W$ quit), write $\mathrm{ES}(W) := \mathrm{ES}(q, r)$, and let $\mathrm{CRE}(W)$ be the cost of methods newly created by $W$ (including $r$ if $W$ quit). Note that $\mathrm{PROC}_{\mathrm{TMLSA}}(I(W)) = \mathrm{PROC}_{\mathrm{ES}(W)}(|I(W)|)$ and, because per-step processing costs of $\mathrm{ESA}_4$ are nonincreasing, for any subset $J \subseteq I(W)$,
$$\mathrm{PROC}_{\mathrm{TMLSA}}(J) \le \mathrm{PROC}_{\mathrm{ES}(W)}(|J|). \tag{1}$$

For a fixed $v \in X^*$ and a created worker $W = (q, r, S_r)$ (or fixed worker $(r, r, \{r\})$):
- $W$ is **non-cost-bearing** for $v$ if $S_r \cap V(v) = \emptyset$;
- $W$ is **low-cost-bearing** for $v$ if $S_r \cap V(v) \neq \emptyset$ and $v \preceq q$;
- $W$ is **high-cost-bearing** for $v$ if $S_r \cap V(v) \neq \emptyset$ and $q \prec v$ (in which case $W$ cannot be fixed, since a fixed worker has $q = r$ and $S_r = \{r\}$, so $r \in V(v) \implies v \preceq r = q$).

For a high-cost-bearing worker $W = (q, r, S_r)$ of $v$, pick any $u \in S_r \cap V(v)$; then $v \preceq u$ and $r \preceq u$, so in the rooted tree $\mathcal{T}$ the nodes $v$ and $r$ are comparable. Thus either $q \prec v \preceq r$ ($W$ is **inactive**) or $q \prec r \prec v$ ($W$ is **active**, and since $S_r$ is connected and contains $r$ and $u$, we have $v \in S_r$).

**Lemma 3.2 (Worker processing bound).** *Let $v \in X^*$, let $W$ be a created worker, and let $k := |I(W) \cap I(v)|$.*
1. *If $W$ is non-cost-bearing for $v$, then $\mathrm{PROC}_{\mathrm{ES}(W)}(k) = 0$.*
2. *If $W$ is low-cost-bearing for $v$, then $\mathrm{PROC}_{\mathrm{ES}(W)}(k) \le k\,p(v)$.*
3. *If $W$ is high-cost-bearing for $v$, then $\mathrm{PROC}_{\mathrm{ES}(W)}(k) \le c(v) + k\,p(v)$.*

*Proof.* (1) is immediate ($k = 0$). For (2), $v \preceq q$ implies $p(q) \le p(v)$, and $W$ pays at most $p(q)$ per input. For (3):
- If $W$ is inactive ($q \prec v \preceq r$), then $P(q, v) \subseteq P(q, r)$, so $\mathrm{PROC}_{\mathrm{ES}(q,r)}(k) \le \mathrm{PROC}_{\mathrm{ES}(q,v)}(k) \le \mathrm{OPT}_{\mathrm{ES}(q,v)}(k) \le c(v) + k p(v)$ (the first inequality is an equality when $v = r$, and follows from Lemma 3.1(4)(a) when $q \prec v \prec r$; the second is Lemma 3.1(1)).
- If $W$ is active ($q \prec r \prec v$), then $v \in S_r$ and $P(q, r) \subset P(q, v)$. Every input in $I(W) \cap I(v)$ had level in $V(v) \cap S_r \subseteq \{x \in S_r : v \preceq x\}$ and was processed without triggering $W$'s quit step. Letting $k^*$ be the first step where $\mathrm{ESA}_4$ on $\mathrm{ES}(q, v)$ creates a method in $P(r, v)$, we therefore have $k < k^*$. By Lemma 3.1(4)(b) and 3.1(1), $\mathrm{PROC}_{\mathrm{ES}(q,r)}(k) = \mathrm{PROC}_{\mathrm{ES}(q,v)}(k) \le \mathrm{OPT}_{\mathrm{ES}(q,v)}(k) \le c(v) + k p(v)$. $\square$

**Lemma 3.3 (High-cost-bearing worker count).** *For every $v \in X^*$, the total number of high-cost-bearing workers of $v$ created during the entire run is at most $1 + \lfloor\log_2(n - 1)\rfloor \le 1 + \lfloor\log_2 n\rfloor$.*

*Proof.* If $v = f_1$, every worker has $q \succeq f_1 = v$, so there are $0$ high-cost-bearing workers. Otherwise $v$ lies in a unique child subtree $\mathcal{T}_{y_0}$ of $f_1$ with $|\mathcal{T}_{y_0}| \le n - 1$. We prove by strong induction on $s = |S| \ge 1$ that for any call $\mathrm{decompose}(q, S)$ (with $q$ already created and $q \prec v$), the number of high-cost-bearing workers of $v$ spawned inside $\mathrm{decompose}(q, S)$ and all its descendants is at most $H(s) := 1 + \lfloor\log_2 s\rfloor$ if $S \cap V(v) \neq \emptyset$, and $0$ otherwise.

Suppose $S \cap V(v) \neq \emptyset$. Let $r$ be the centroid of $S$, splitting $S$ into $S_r$ (worker $W = (q, r, S_r)$) and $R := S \setminus S_r$ (with $|R| < s/2$). Notice that $v$ is comparable to every node of $S \cap V(v)$, so $v \in S$ or $v \prec \mathrm{root}(S)$:
- *Case 1: $v \prec r$.* Then $W$ is inactive for $v$; if $W$ quits, all its replacements have ancestor $r \succ v$, so they are low-cost-bearing or non-cost-bearing ($0$ further high-cost-bearing workers). Meanwhile $R$ has size $|R| \le \lfloor s/2 \rfloor$ (and if $R = \emptyset$, contributes $0$). Total: $\le 1 + H(\lfloor s/2 \rfloor) \le H(s)$ (note $s \ge 2$ if $R \neq \emptyset$).
- *Case 2: $v = r$.* Then $W$ is inactive ($0$ further high-cost-bearing workers if $W$ quits), and $R$ contains no node with ancestor $v$ (since $S_r$ is the entire subtree of $r$ in $S$), so $R \cap V(v) = \emptyset$. Total: $1 \le H(s)$.
- *Case 3: $r \prec v$.* Then $v \in S_r$, so $R \cap V(v) = \emptyset$. Worker $W$ is active; if $W$ quits, all replacements except the unique child subtree $S_y$ containing $v$ are disjoint from $V(v)$, and $|S_y| \le \lfloor s/2 \rfloor$. Total: $\le 1 + H(\lfloor s/2 \rfloor) \le H(s)$ (again $s \ge 2$ since $r \prec v$ in $S$).
- *Case 4: $v$ and $r$ are incomparable.* Then $S_r \cap V(v) = \emptyset$ ($W$ is non-cost-bearing), and $R$ has size $|R| \le \lfloor s/2 \rfloor$. Total: $\le H(\lfloor s/2 \rfloor) \le H(s)$.

(For $s=1$, $R=\emptyset$ and $r$ cannot strictly precede $v$, giving $\le 1 = H(1)$.) Since $|\mathcal{T}_{y_0}| \le n - 1$, the total is at most $1 + \lfloor\log_2(n - 1)\rfloor$. $\square$

**Processing cost bound.** Combining (1), Lemma 3.2, and Lemma 3.3, for every $v \in X^*$:
$$\sum_{W} \mathrm{PROC}_{\mathrm{ES}(W)}(|I(W) \cap I(v)|) \le \sum_{W} p(v)|I(W) \cap I(v)| + (1 + \lfloor\log_2 n\rfloor)\,c(v) \le (1 + \log_2 n)\,\mathrm{OPT}(v).$$
Summing over all $v \in X^*$ gives both
$$\mathrm{PROC}_{\mathrm{TMLSA}}(\sigma) \le (1 + \lfloor\log_2 n\rfloor)\,\mathrm{OPT}(\sigma) \qquad\text{and}\qquad \sum_{W} \mathrm{PROC}_{\mathrm{ES}(W)}(|I(W)|) \le (1 + \lfloor\log_2 n\rfloor)\,\mathrm{OPT}(\sigma), \tag{2}$$
where the second inequality follows from Lemma 3.1(2) ($\mathrm{PROC}_{\mathrm{ES}(W)}(|I(W)|) \le \sum_{v \in X^*} \mathrm{PROC}_{\mathrm{ES}(W)}(|I(W) \cap I(v)|)$).

**Creation cost bound.** Write $\mathrm{CRE}_{\mathrm{TMLSA}}(\sigma) \le c(f_1) + \sum_{W} \mathrm{CRE}(W)$ (where fixed workers have $\mathrm{CRE}(W) = 0$). For each non-fixed worker $W = (q, r, S_r)$, split $\mathrm{CRE}(W) = \mathrm{CRE}_{\mathrm{ES}(W)}(|I(W)|) + c_{\mathrm{quit}}(W)$, where $c_{\mathrm{quit}}(W) = c(r)$ if $W$ quits and $0$ otherwise. (If $r$ — or any method chosen by $W$ — was already created earlier, $\mathrm{TMLSA}$ pays $0$ for it, so this only overcounts.)

1. *Root cost:* Since $T \ge 1$, $X^*$ is nonempty; pick any $v \in X^*$. By monotonicity, $c(f_1) \le c(v) \le \mathrm{OPT}(\sigma)$.
2. *Quit cost $c(r)$:* Suppose $W$ quits upon receiving input $I$ of level $u \in S_r$, triggered by node $i \in S_r$ at count $k^* := N_W(i) \ge 1$, where $\mathrm{ESA}_4$ on $\mathrm{ES}(q, i)$ creates some $f_h \in P(r, i)$.
   - **Subcase 2a ($k^* \ge 2$):** Let $k'$ be the first step where $\mathrm{ESA}_4$ on $\mathrm{ES}(q, r)$ creates $r$ (or $\infty$). Since $W$ processed $|I(W)|$ inputs without quitting, $|I(W)| < k'$. Also $k^* - 1 = N_W(i) - 1 \le N_W(r) - 1 = |I(W)|$. Thus $k^* - 1 \le |I(W)| \le k' - 1$. (When $i = r$, we have $P(q, i) = P(q, r)$, $k' = k^*$, $|I(W)| = k^* - 1$, and $f_h = r$, so the relations below hold directly; when $r \prec i$, Lemma 3.1(4) applies.) By Lemma 3.1(4)(c), $c(r) \le c(f_h)$, Lemma 3.1(3) (applicable since $k^* \ge 2$ means at least $2$ methods were created in $\mathrm{ES}(q, i)$), Lemma 3.1(4)(b), and monotonicity of $\mathrm{PROC}$:
     $$\mathrm{CRE}(W) = \mathrm{CRE}_{\mathrm{ES}(q,r)}(|I(W)|) + c(r) \le \mathrm{CRE}_{\mathrm{ES}(q,i)}(k^* - 1) + c(f_h) = \mathrm{CRE}_{\mathrm{ES}(q,i)}(k^*)$$
     $$< 9\,\mathrm{PROC}_{\mathrm{ES}(q,i)}(k^* - 1) = 9\,\mathrm{PROC}_{\mathrm{ES}(q,r)}(k^* - 1) \le 9\,\mathrm{PROC}_{\mathrm{ES}(W)}(|I(W)|).$$
     (So in Subcase 2a, the *entire* $\mathrm{CRE}(W)$ is absorbed into $9\,\mathrm{PROC}_{\mathrm{ES}(W)}(|I(W)|)$!)
   - **Subcase 2b ($k^* = 1$):** Here $f_h \in P(r, i)$ minimized $c'_q(f) + p(f)$ over $P(q, i)$, so $c(r) \le c(f_h) \le c(f_h) + p(f_h) \le c'_q(f) + p(f)$ for every $f \in P(q, i)$. Let $v \in X^*$ be the method serving the triggering input $I$ in $\mathrm{OPT}$ (so $v \preceq u$, and since $i \preceq u$ and $r \preceq i$, $v$ is comparable to $q$ and $r$).
     - If $v \preceq q$: then $c(r) \le c'_q(q) + p(q) = p(q) \le p(v)$. Since each input $I$ moves from a worker spawned by $\mathrm{decompose}(q, S)$ into either the fixed worker $\{r\}$ or a child subtree $S_y$ with $|S_y| \le |S|/2$ every time a worker quits on $I$, $I$ triggers at most $1 + \lfloor\log_2(n - 1)\rfloor \le 1 + \lfloor\log_2 n\rfloor$ quits total. Summing over all $I \in \sigma$ gives at most $(1 + \lfloor\log_2 n\rfloor)\sum_{v \in X^*} p(v)|I(v)| \le (1 + \lfloor\log_2 n\rfloor)\,\mathrm{OPT}(\sigma)$.
     - If $q \prec v$: then $W$ is high-cost-bearing for $v$ (since $u \in S_r \cap V(v)$). If $r \preceq v$, then $c(r) \le c(v) \le \mathrm{OPT}(v)$ by monotonicity; if $q \prec v \prec r$, then $v \in P(q, i)$, so $c(r) \le c(v) + p(v) \le \mathrm{OPT}(v)$ (as $I \in I(v) \implies |I(v)| \ge 1$). By Lemma 3.3, summing over all such workers gives at most $(1 + \lfloor\log_2 n\rfloor)\,\mathrm{OPT}(\sigma)$.
3. *Remaining $\mathrm{CRE}_{\mathrm{ES}(W)}(|I(W)|)$ (for workers that do not quit, or quit with $k^* = 1$):*
   - If $W$ created $0$ methods in $\mathrm{ES}(W)$ (or only $q$): $\mathrm{CRE}_{\mathrm{ES}(W)}(|I(W)|) = 0$.
   - If $W$ created $\ge 2$ distinct methods in $\mathrm{ES}(W)$: by Lemma 3.1(3), $\mathrm{CRE}_{\mathrm{ES}(W)}(|I(W)|) < 9\,\mathrm{PROC}_{\mathrm{ES}(W)}(|I(W)|)$.
   - If $W$ created exactly $1$ method $f_k \in P(q, r) \setminus \{q\}$: then $|I(W)| \ge 1$ and $\mathrm{CRE}_{\mathrm{ES}(W)}(|I(W)|) = c(f_k)$.
     - If $c(f_k) \le p(f_k)$: then $c(f_k) \le p(f_k) = \mathrm{PROC}_{\mathrm{ES}(W)}(1) \le \mathrm{PROC}_{\mathrm{ES}(W)}(|I(W)|) \le 9\,\mathrm{PROC}_{\mathrm{ES}(W)}(|I(W)|)$.
     - If $c(f_k) > p(f_k)$: let $I_1 \in I(W)$ be the first input *processed* by $W$, and let $v \in X^*$ serve $I_1$ in $\mathrm{OPT}$. Since $f_k$ minimized $c'_q(f) + p(f)$ over $P(q, r)$, we have $c(f_k) \le c(f_k) + p(f_k) \le c'_q(f) + p(f)$ for all $f \in P(q, r)$.
       - If $v \preceq q$: then $c(f_k) \le p(q) \le p(v)$. Because each input $I_1$ is *processed* by a unique worker $W$, summing over all such workers gives at most $\sum_{v \in X^*} p(v)|I(v)| \le \mathrm{OPT}(\sigma)$.
       - If $q \prec v$: then $W$ is high-cost-bearing for $v$. If $f_k \preceq v$, then $c(f_k) \le c(v) \le \mathrm{OPT}(v)$; if $q \prec v \prec f_k$, then $v \in P(q, r)$, so $c(f_k) \le c(v) + p(v) \le \mathrm{OPT}(v)$. By Lemma 3.3, summing over all such workers gives at most $(1 + \lfloor\log_2 n\rfloor)\,\mathrm{OPT}(\sigma)$.

Combining items 1–3 (without double-counting any worker's $9\,\mathrm{PROC}_{\mathrm{ES}(W)}(|I(W)|)$ term) and substituting (2):
$$\mathrm{CRE}_{\mathrm{TMLSA}}(\sigma) \le \bigl(1 + (1 + \lfloor\log_2 n\rfloor) + (1 + \lfloor\log_2 n\rfloor) + 1 + (1 + \lfloor\log_2 n\rfloor) + 9(1 + \lfloor\log_2 n\rfloor)\bigr)\,\mathrm{OPT}(\sigma) = (14 + 12\lfloor\log_2 n\rfloor)\,\mathrm{OPT}(\sigma).$$
Adding $\mathrm{PROC}_{\mathrm{TMLSA}}(\sigma) \le (1 + \lfloor\log_2 n\rfloor)\,\mathrm{OPT}(\sigma)$ yields
$$\mathrm{TOT}_{\mathrm{TMLSA}}(\sigma) \le (15 + 13\lfloor\log_2 n\rfloor)\,\mathrm{OPT}(\sigma) \le (15 + 13\log_2 n)\,\mathrm{OPT}(\sigma) \le (16 + 14\log_2 n)\,\mathrm{OPT}(\sigma). \quad \square$$

---

## 5. Related Work and Explicit Non-Claims

### 5.1 Related Work (Online Non-Metric Facility Location & Online Set Cover)

The online specialization problem is closely related to **online non-metric facility location (ONFL)** (viewing methods $F$ as facilities with opening cost $c$ and connection cost $p(g)$ if $g \preceq u$, else $\infty$):
- **Alon, Awerbuch, Azar, Buchbinder, and Naor** (*"A General Approach to Online Network Optimization Problems"*, *ACM Trans. Algorithms* **2**(4):640–660, 2006) give the primal-dual / randomized framework for ONFL and online network design (in addition to their deterministic online set cover paper, *SIAM J. Comput.* **39**(2):361–370, 2009, used in Theorem 2).
- **Bienkowski, Feldkord, and Schmidt** (*"A Nearly Optimal Deterministic Online Algorithm for Non-Metric Facility Location"*, *STACS 2021*, `arXiv:2007.07025v2`) achieve deterministic polynomial-time ratio $O(\log |F|\,(\log |C| + \log\log |F|))$ on instances $(G = (F, C, E, \mathrm{cost}), A)$ where $A \subseteq C$ is a subset of *distinct* active clients. Because a naive reduction of an arbitrary-length sequence $\sigma = (I_1, \dots, I_T)$ creates a distinct client per arrival, it yields a bound depending on $T$ rather than $n$ alone (eliminating the $T$-dependence under unbounded repeated requests requires separate batching/doubling machinery such as `GPOSA`'s threshold-covering phases); moreover, ONFL does not recover Theorem 3's tight $\Theta(\log n)$ bound on monotone rooted trees and forests.
- **Korman** (*"On the Use of Randomization in the Online Set Cover Problem"*, M.Sc. thesis, Weizmann Institute of Science, 2004) establishes an $\Omega(\log m \log r)$ lower bound for polynomial-time online set cover under the complexity-theoretic assumption $\mathrm{NP} \not\subseteq \mathrm{BPP}$; by Lemma 2.1, this yields a corresponding conditional $\Omega(\log^2 n)$ lower bound on strictly monotone height-3 posets.

### 5.2 Explicit Non-Claims

- **Closing the $O(\log\log n)$ gap:** On general posets (and already on strictly monotone height-3 posets), the unconditional deterministic competitive ratio is bounded between $\Omega(\log^2 n / \log\log n)$ and $O(\log^2 n)$; closing the remaining $O(\log\log n)$ factor unconditionally is not claimed and matches the open deterministic online set cover gap.
- **Non-monotone rooted trees and forests:** Theorem 3 applies only to *monotone* rooted trees and forests; non-monotone rooted trees are covered only by Theorem 1's general-poset $O(\log^2 n)$ upper bound.
- **Randomized, bit-complexity, and alternative Hong (2006) models:** Randomized competitive ratios, a formal polynomial-time bit-complexity / discretization analysis of `GPOSA` (Theorem 1 is proved in the exact real-arithmetic online model with exact $s^*$), and Hong's alternative Section 6 extensions (statistical arrivals, expiring or bounded-memory methods) are not claimed.
- **Verification status:** This is a written proof accompanied by exact rational computational verification (`verify.py`); it is not mechanized in a proof assistant and has not undergone external journal peer review.
