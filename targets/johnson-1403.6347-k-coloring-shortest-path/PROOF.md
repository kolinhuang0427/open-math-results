# Single-Exponential FPT Algorithm for Fixed-$k$ Shortest $k$-Colouring Reconfiguration

- **Target:** [`targets/johnson-1403.6347-k-coloring-shortest-path/`](TARGET.md)
- **Open Question:** Matthew Johnson, Dieter Kratsch, Stefan Kratsch, Viresh Patel, and Daniël Paulusma, *"Finding Shortest Paths Between Graph Colourings"*, `arXiv:1403.6347v4` (*IPEC 2014*, LNCS 8894, pp. 221–233; *Algorithmica* 75(2):295–321, 2016, `DOI:10.1007/s00453-015-0009-7`), Section 5 Conclusions (`L910–914`).
- **Verification Scripts:** [`verify.py`](verify.py) (deterministic, zero-float, `PASS`), [`notes/indep_check_check-1.py`](notes/indep_check_check-1.py) (`PASS`).

---

## 1. Problem Statement & Prior Bounds

In `arXiv:1403.6347v4` (`main.tex`, §1 `L54–56`, `L81–91`, §5 `L910–914`), for each fixed positive integer $k \ge 1$, the **$k$-Colouring Reconfiguration** problem takes as input a finite simple graph $G = (V, E)$, two proper $k$-colourings $\alpha, \beta : V \to [k] := \{1, \dots, k\}$, and an integer $\ell \ge 0$, and asks whether there exists a sequence of proper $k$-colourings
$$R = (\gamma_0, \gamma_1, \dots, \gamma_{\ell'}), \qquad \ell' \le \ell, \quad \gamma_0 = \alpha, \quad \gamma_{\ell'} = \beta,$$
such that successive colourings $\gamma_{i-1}, \gamma_i$ differ on at most (equivalently, without stutter steps, exactly) one vertex of $G$.

- **Known bounds:** Johnson et al. (`1403.6347v4`, Theorems `t-ptime`, `t-fpt`, `t-ker`) proved polynomial-time solvability ($O(n+m)$) for $k \le 3$, non-existence of a polynomial kernel in $\ell$ for $k \ge 4$ (unless $\mathsf{NP \subseteq coNP/poly}$), and an FPT algorithm running in time $O((k\ell)^{\ell^2+\ell} \cdot \ell n^2)$ for fixed $k \ge 4$, asking in Section 5 (`L912–914`):
  > *"It is a natural question to ask whether a single-exponential \FPT\ algorithm can be achieved for this problem."*
- Independently, Bonsma and Mouawad (`arXiv:1404.0337v2`; Bonsma, Mouawad, Nishimura, Raman, *IPEC 2014*, LNCS 8894, pp. 110–121) gave a two-stage algorithm (`Algorithm 1: ListRecolor` + `Algorithm 2: Recolor`) running in time $O(2^{k(\ell+1)} \cdot \ell^\ell \cdot \operatorname{poly}(n))$, which remains super-exponential ($2^{O(\ell \log \ell)}$) due to the unmemoized depth-$\ell$ branching in `ListRecolor`.

We prove that replacing `ListRecolor`'s recursive branching with breadth-first search over the $L$-colouring configuration graph of the active set $B$ yields a **deterministic single-exponential FPT algorithm** for every fixed $k \ge 1$.

---

## 2. Main Theorem

**Theorem.** *For every fixed integer $k \ge 3$, `$k$-Colouring Reconfiguration` parameterized by $\ell$ can be solved deterministically in single-exponential time*
$$O\!\left(r_k^\ell \cdot \ell^2 (n + m)\right) = 2^{O_k(\ell)} \cdot (n + m),$$
*where $n = |V(G)|$, $m = |E(G)|$, and $r_k > 1$ is the unique positive real root of $(1 + 1/r)^{k-2}(1 + k/r) = 2$. In particular:*
- $r_3 = 2 + \sqrt{7} < 4.6458$ *(though $k \le 3$ is already in $\mathsf{P}$)*,
- $r_4 < 7.3067$ *(giving $O(7.31^\ell \cdot \ell^2(n+m))$ for $k=4$)*,
- $r_k < 2.668\,k$ *for every integer $k \ge 3$.*

*(For $k \in \{1, 2\}$, reachability and shortest distance are trivial in $O(n+m)$ time.)*

---

## 3. Algorithm `SingleExpRecolor(G, k, \alpha, \beta, \ell)`

Let $S := \{v \in V(G) : \alpha(v) \neq \beta(v)\}$.
- If $|S| > \ell$, return `NO`.
- If $|S| = 0$, return `YES`.
- Otherwise, invoke `Recurse(S, \emptyset, \emptyset, 0)` defined as follows.

### Stage 1: `Recurse(A, B, L, cost)`
Here $A, B \subseteq V(G)$ are disjoint, $L : B \to 2^{[k]}$, and $\text{cost} = \sum_{u \in B} (|L(u)| - 1)$.
1. **Budget prune:** If $\text{cost} + |A| > \ell$, return `NO`.
2. **Base / Leaf:** If $A = \emptyset$, return `BFSListRecolor(G[B], L, \alpha|_B, \beta|_B, \ell)`.
3. **Branch on a vertex $v \in A$:** Fix $v := \min A$ (in any fixed vertex ordering, so no branching over vertex choice). Set $A_{\mathrm{rem}} := A \setminus \{v\}$ and $B' := B \cup \{v\}$.
4. For every subset $U \subseteq [k]$ satisfying
   $$\{\alpha(v), \beta(v)\} \subseteq U, \qquad 2 \le |U| \le \ell - \text{cost} - |A_{\mathrm{rem}}| + 1:$$
   - Let $L'(v) := U$ and $L'(u) := L(u)$ for $u \in B$.
   - Let $A' := A_{\mathrm{rem}} \cup \{u \in N_G(v) \setminus (A \cup B') : \alpha(u) \in U\}$.
   - Let $\text{cost}' := \text{cost} + (|U| - 1)$.
   - If $\text{cost}' + |A'| \le \ell$ and `Recurse(A', B', L', \text{cost}')` returns `YES`, return `YES`.
5. Return `NO`.

### Stage 2: `BFSListRecolor(G[B], L, \alpha|_B, \beta|_B, \ell)`
Construct the induced subgraph $G[B]$ in $O(n + m)$ time. Run standard unweighted breadth-first search starting from $\alpha|_B$ in the configuration graph $\mathcal{C}(G[B], L)$ whose vertices are all proper $L$-colourings $c \in \prod_{v \in B} L(v)$ of $G[B]$ and whose edges connect pairs differing on a single vertex $v \in B$. Halt at depth $\ell$ (or immediately if $\beta|_B$ is reached), returning `YES` iff $\operatorname{dist}_{\mathcal{C}(G[B], L)}(\alpha|_B, \beta|_B) \le \ell$.

*(Note on the $\ell=1$ boundary case in `1404.0337`: Bonsma and Mouawad's `Algorithm 2, Line 11` (`FPTrecol12_clean.tex` L796) wrote $2 \le |U| \le \ell$, which evaluates to an empty range when $\ell = 1$ even on YES-instances such as a single differing vertex $S = \{v\}$ with $\alpha(v) \neq \beta(v)$ requiring $|U| = 2 = \ell + 1$. Using $2 \le |U| \le \ell - \text{cost} - |A_{\mathrm{rem}}| + 1 \le \ell + 1$ resolves $\ell = 1$ uniformly alongside all $\ell \ge 2$.)*

---

## 4. Proof of Correctness (Soundness and Completeness)

### Lemma 1 (Stage-1 Invariant and Soundness)
*For every call `Recurse(A, B, L, cost)` reached by the algorithm:*
1. *$A \cap B = \emptyset$, $\text{cost} = \sum_{u \in B} (|L(u)| - 1) \le \ell$, and $|L(u)| \ge 2$ with $\{\alpha(u), \beta(u)\} \subseteq L(u)$ for every $u \in B$.*
2. *For every $u \in V(G) \setminus B$, $u \in A$ if and only if either (a) $\alpha(u) \neq \beta(u)$, or (b) there exists $w \in B \cap N_G(u)$ with $\alpha(u) \in L(w)$.*

*Consequently, if `SingleExpRecolor` returns `YES`, then $(G, \alpha, \beta, \ell)$ is a YES-instance.*

**Proof.** At the root call `Recurse(S, \emptyset, \emptyset, 0)`, property (1) holds trivially and (2) holds because $B = \emptyset$ and $S = \{u \in V : \alpha(u) \neq \beta(u)\}$. Inductively, when branching on $v \in A$ with $U$, we exclude $v$ from $A_{\mathrm{rem}}$ and add only vertices in $N_G(v) \setminus (A \cup B')$ to $A'$, preserving $A' \cap B' = \emptyset$. For any $u \in V \setminus B'$, $u$ already satisfied (a) or (b) for $B$ iff $u \in A_{\mathrm{rem}}$, while adding $v$ to $B$ with $L'(v) = U$ adds the new condition $u \in N_G(v)$ with $\alpha(u) \in U$; hence (2) is preserved. The branch guard enforces $\text{cost}' \le \text{cost}' + |A'| \le \ell$, and $U$ always contains $\{\alpha(v), \beta(v)\}$ with $|U| \ge 2$.

If `YES` is returned at a leaf ($A = \emptyset$), then `BFSListRecolor` certifies a sequence $c_0, \dots, c_{\ell'}$ ($\ell' \le \ell$) of proper $L$-colourings of $G[B]$ with $c_0 = \alpha|_B$, $c_{\ell'} = \beta|_B$, changing one vertex per step. Extend each $c_i$ to $\widehat{c}_i : V(G) \to [k]$ by setting $\widehat{c}_i(w) := \alpha(w)$ for all $w \in V(G) \setminus B$. Since $A = \emptyset$, property (2)(a) implies $\alpha(w) = \beta(w)$ for every $w \in V \setminus B$, so $\widehat{c}_0 = \alpha$ and $\widehat{c}_{\ell'} = \beta$. Moreover:
- Edges inside $B$ are properly coloured in $\widehat{c}_i$ because $c_i$ is proper on $G[B]$.
- Edges inside $V \setminus B$ are properly coloured because $\alpha$ is proper.
- For any crossing edge $uw$ with $u \in B$ and $w \in V \setminus B$, property (2)(b) with $A = \emptyset$ gives $\alpha(w) \notin L(u)$, whereas $\widehat{c}_i(u) = c_i(u) \in L(u)$ and $\widehat{c}_i(w) = \alpha(w)$, so $\widehat{c}_i(u) \neq \widehat{c}_i(w)$.

Thus $(\widehat{c}_0, \dots, \widehat{c}_{\ell'})$ is a valid $k$-recolouring sequence of length $\ell' \le \ell$ in $G$. $\blacksquare$

---

### Lemma 2 (Completeness Under Multi-Recolourings and Detour Colours)
*Suppose $(G, \alpha, \beta, \ell)$ admits a valid $k$-recolouring sequence $R = (\gamma_0, \gamma_1, \dots, \gamma_{\ell'})$ with $\ell' \le \ell$, $\gamma_0 = \alpha$, and $\gamma_{\ell'} = \beta$. Then `SingleExpRecolor` returns `YES`.*

**Proof.** If $|S| = 0$, the algorithm immediately returns `YES`. Assume $|S| \ge 1$ (so $\ell' \ge |S| \ge 1$). For every vertex $v \in V(G)$, define its exact used-colour set in $R$:
$$U_R(v) := \{\gamma_i(v) : 0 \le i \le \ell'\} \subseteq [k],$$
and let $B^* := \{v \in V(G) : |U_R(v)| \ge 2\}$ be the set of vertices recoloured at least once in $R$. Note that $B^*$ correctly includes vertices that return to their initial colour ($\alpha(v) = \beta(v)$) as well as intermediate detour colours outside $\{\alpha(v), \beta(v)\}$. Because each step $i \in \{1, \dots, \ell'\}$ changes the colour of a single vertex $v_i$, a vertex $v$ attaining $|U_R(v)|$ distinct colours along $R$ must be recoloured at least $|U_R(v)| - 1$ times. Summing over $B^*$:
$$\sum_{v \in B^*} \bigl(|U_R(v)| - 1\bigr) \le \sum_{v \in V(G)} |\{i \in [\ell'] : \gamma_{i-1}(v) \neq \gamma_i(v)\}| \le \ell' \le \ell.$$

We claim by induction on $|B^* \setminus B|$ that if a recursive call `Recurse(A, B, L, cost)` satisfies
$$B \subseteq B^* \qquad \text{and} \qquad \forall u \in B,\; L(u) = U_R(u), \tag{$\star$}$$
then `Recurse(A, B, L, cost)` returns `YES`. Since the root `(S, \emptyset, \emptyset, 0)` trivially satisfies $(\star)$, this proves the lemma.

Assume $(\star)$ holds at `(A, B, L, cost)`. First, every $u \in A$ belongs to $B^* \setminus B$: either $\alpha(u) \neq \beta(u)$ (so $u$ changes colour in $R$), or by Lemma 1(2)(b) some neighbour $w \in B$ has $\alpha(u) \in L(w) = U_R(w)$, meaning $\gamma_i(w) = \alpha(u)$ for some $i \in [\ell']$; since $\gamma_i$ is proper, $\gamma_i(u) \neq \alpha(u)$, forcing $|U_R(u)| \ge 2$ and hence $u \in B^*$. Because $A \subseteq B^* \setminus B$ and each vertex in $B^* \setminus B$ satisfies $|U_R(u)| - 1 \ge 1$, we obtain
$$\text{cost} + |A| = \sum_{u \in B}(|U_R(u)| - 1) + |A| \le \sum_{u \in B^*}(|U_R(u)| - 1) \le \ell.$$
Thus Step 1 does not prune this call.

- **Case $A = \emptyset$:** By Lemma 1(2), every $u \in V \setminus B$ has $\alpha(u) = \beta(u)$ and $\alpha(u) \notin L(w) = U_R(w)$ for all $w \in B \cap N(u)$. Restricting each $\gamma_i$ in $R$ to $B$ yields a sequence $(\gamma_0|_B, \dots, \gamma_{\ell'}|_B)$ of proper $L$-colourings of $G[B]$ from $\alpha|_B$ to $\beta|_B$ in which consecutive colourings differ in at most one vertex of $B$ (omitting any consecutive identical restrictions yields a valid path of length $\le \ell' \le \ell$ in $\mathcal{C}(G[B], L)$). Therefore `BFSListRecolor` finds a path of length $\le \ell$ and returns `YES`.
- **Case $A \neq \emptyset$:** Let $v = \min A \in B^* \setminus B$ and $U := U_R(v)$. Then $\{\alpha(v), \beta(v)\} \subseteq U$ and $|U| \ge 2$. By the exact same containment $A' \subseteq B^* \setminus B'$ (from Lemma 1(2) applied to $(A', B', L')$ since $L'(v) = U_R(v)$), we have
  $$\text{cost}' + |A'| = \sum_{u \in B'}(|U_R(u)| - 1) + |A'| \le \sum_{u \in B^*}(|U_R(u)| - 1) \le \ell,$$
  so $|U| - 1 \le \ell - \text{cost} - |A_{\mathrm{rem}}|$, meaning $U$ lies within the loop bounds of Step 4 and passes the Step 4 pruning check $\text{cost}' + |A'| \le \ell$. By the induction hypothesis on `(A', B', L', cost')` (with $|B^* \setminus B'| = |B^* \setminus B| - 1$), the recursive call returns `YES`. $\blacksquare$

---

### Lemma 3 (Stage-2 State-Space Bound)
*At every leaf $(A = \emptyset)$ of `Recurse`, the configuration graph $\mathcal{C}(G[B], L)$ has at most $2^\ell$ vertices and every vertex has degree at most $\ell$. Consequently, `BFSListRecolor` runs in time $O\bigl(n + m + \ell^2 \prod_{v \in B} |L(v)|\bigr) \le O\bigl(n + m + \ell^2 2^\ell\bigr)$.*

**Proof.** Let $x_v := |L(v)| - 1$ for each $v \in B$. By Lemma 1(1), every $x_v$ is a positive integer ($x_v \ge 1$) and $\sum_{v \in B} x_v = \text{cost} \le \ell$. For every integer $x \ge 1$, we have $1 + x \le 2^x$ (equality at $x = 1$, and $1 + (x+1) \le 2^x + 1 \le 2^{x+1}$ inductively). Multiplying over all $v \in B$:
$$|V(\mathcal{C}(G[B], L))| \le \prod_{v \in B} |L(v)| = \prod_{v \in B} (1 + x_v) \le \prod_{v \in B} 2^{x_v} = 2^{\sum_{v \in B} x_v} \le 2^\ell.$$
From any state $c \in \mathcal{C}(G[B], L)$, there are $\sum_{v \in B} (|L(v)| - 1) \le \ell$ candidate single-vertex colour changes $(v, \gamma)$ with $\gamma \in L(v) \setminus \{c(v)\}$. Checking properness against $G[B]$-neighbours of $v$ takes $O(|B|) = O(\ell)$ time per candidate transition (since $|B| \le \sum_{v \in B} x_v \le \ell$). With a hash table / index array over $\prod_{v \in B} |L(v)|$ states, BFS takes $O\bigl(n + m + \ell^2 \prod_{v \in B} |L(v)|\bigr)$ time. $\blacksquare$

---

## 5. Exact Recurrence & Single-Exponential Time Complexity

### Lemma 4 (Joint Work Recurrence)
*For fixed $k \ge 3$ and remaining budget $s := \ell - \text{cost} \ge 0$, let $W_k(s)$ denote the maximum, over all inputs $(A, B, L, \text{cost})$ reachable in Stage 1, of the sum of $1$ per internal Stage-1 recursive call plus $\prod_{v \in B_{\mathrm{leaf}} \setminus B} |L(v)|$ over all Stage-1 leaves ($A = \emptyset$) in that subtree. Then for all $s \ge 0$:*
$$W_k(s) \le \frac{4}{3}\, r_k^s - \frac{1}{3},$$
*where $r_k > 1$ is the unique positive root of $(1 + 1/r)^{k-2}(1 + k/r) = 2$.*

**Proof.** When $s = 0$, no further branching can increase $\text{cost}$ without exceeding $\ell$, so the subtree consists of a single leaf (if $A = \emptyset$, contributing $1 = \prod_{\emptyset}$) or prunes immediately (if $A \neq \emptyset$, contributing $1$ call); hence $W_k(0) = 1 = \frac{4}{3} r_k^0 - \frac{1}{3}$.

For $s \ge 1$, if $A = \emptyset$ the subtree is a leaf contributing $1$; if $A \neq \emptyset$, Step 4 branches on $v = \min A$ over subsets $U \subseteq [k]$ with $\{\alpha(v), \beta(v)\} \subseteq U$ and $c := |U| - 1 \in \{1, \dots, \min(s, k-1)\}$. For fixed $c$, the number of choices for $U$ is:
- $\binom{k-1}{c}$ if $\alpha(v) = \beta(v)$,
- $\binom{k-2}{c-1} = \frac{c}{k-1}\binom{k-1}{c} \le \binom{k-1}{c}$ if $\alpha(v) \neq \beta(v)$.

Each child increases the leaf factor product $\prod |L(\cdot)|$ by $|U| = c + 1$ and reduces the remaining budget to $s - c$. Counting $1$ for the current call gives
$$W_k(s) \le 1 + \sum_{c=1}^{\min(s, k-1)} \binom{k-1}{c}(c+1)\,W_k(s - c).$$

Consider the generating polynomial for $x > 0$:
$$P_k(x) := \sum_{c=1}^{k-1} \binom{k-1}{c}(c+1) x^c = \left(\sum_{c=0}^{k-1}\binom{k-1}{c}x^c + x\frac{d}{dx}\sum_{c=0}^{k-1}\binom{k-1}{c}x^c\right) - 1 = (1 + x)^{k-2}(1 + kx) - 1.$$
Since $P_k(0) = 0$, $P_k(x)$ is strictly increasing on $(0, \infty)$, and $P_k(1) = (k+1)2^{k-2} - 1 \ge 7 > 1$ for $k \ge 3$, there is a unique positive root $x_k = 1/r_k \in (0, 1)$ of $P_k(x) = 1$, equivalently $(1 + 1/r_k)^{k-2}(1 + k/r_k) = 2$ with $r_k > 1$.

Now prove $W_k(s) \le \frac{4}{3} r_k^s - \frac{1}{3}$ by strong induction on $s \ge 0$. Base $s = 0$ is exact ($1 \le 1$). For $s \ge 1$, notice that the $c = 1$ term has coefficient $\binom{k-1}{1}\cdot 2 = 2(k-1) \ge 4$ for $k \ge 3$, so $\sum_{c=1}^{\min(s,k-1)} \binom{k-1}{c}(c+1) \ge 4$. By the induction hypothesis:
$$\begin{aligned}
W_k(s) &\le 1 + \sum_{c=1}^{\min(s, k-1)} \binom{k-1}{c}(c+1)\left(\frac{4}{3} r_k^{s-c} - \frac{1}{3}\right) \\
&\le 1 - \frac{4}{3} + \frac{4}{3} r_k^s \sum_{c=1}^{k-1} \binom{k-1}{c}(c+1) r_k^{-c} \\
&= -\frac{1}{3} + \frac{4}{3} r_k^s \cdot P_k(1/r_k) = \frac{4}{3} r_k^s - \frac{1}{3}. \qquad \blacksquare
\end{aligned}$$

---

### Lemma 5 (Uniform Linear Upper Bound $r_k < 2.668\,k$)
*For every integer $k \ge 3$, $r_k < \frac{2668}{1000}\,k = 2.668\,k$. Specifically, $r_3 = 2 + \sqrt{7} < 4.6458$, $r_4 < 7.3067$, $r_5 < 9.9712$.*

**Proof.** Let $\alpha := \frac{1}{2.668} = \frac{250}{667}$ and evaluate $P_k(\alpha/k) + 1 = (1 + \alpha/k)^{k-2}(1 + \alpha)$ for any $k \ge 3$. Since $1 + y < e^y$ for all $y > 0$ and $\frac{k-2}{k} < 1$,
$$\left(1 + \frac{\alpha}{k}\right)^{k-2}(1 + \alpha) < e^{\alpha (k-2)/k}(1 + \alpha) < e^{\alpha}(1 + \alpha).$$
Using the exact Taylor remainder for $0 < \alpha < 1$,
$$e^\alpha < \sum_{j=0}^{7} \frac{\alpha^j}{j!} + \frac{\alpha^8}{8!\,(1 - \alpha/9)},$$
at $\alpha = \frac{250}{667}$ we obtain $e^{\alpha}(1+\alpha) < 1.99999 < 2$ (verified in exact `Fraction` arithmetic in `verify.py`). Thus $P_k(\alpha/k) < 1 = P_k(1/r_k)$. Because $P_k$ is strictly increasing on $(0, \infty)$, $1/r_k > \alpha/k$, i.e., $r_k < k/\alpha = 2.668\,k$ for every $k \ge 3$.

For $k = 3$, $(1 + x)(1 + 3x) = 2 \iff 3x^2 + 4x - 1 = 0 \implies x_3 = \frac{-2 + \sqrt{7}}{3} \implies r_3 = 2 + \sqrt{7} \approx 4.645751$. $\blacksquare$

---

### Proof of the Main Theorem
Correctness follows directly from Lemma 1 and Lemma 2. Every Stage-1 internal call inspects $N_G(v)$ in $O(n+m)$ time (at most $2^k$ subsets $U$, or $O(n+m)$ per branching step since we charge $O(n+m)$ edge work to each child or node; for fixed $k$, `|U|` choices are $O_k(1)$ per node and creating $L', A'$ takes $O(n+m)$). Each leaf $A = \emptyset$ has $\text{cost} \le \ell$ and incurs $O(n + m + \ell^2 \prod_{v \in B}|L(v)|)$ time by Lemma 3. Summing over the entire recursion tree and applying Lemma 4 gives total deterministic runtime
$$O\!\left(\left(n + m + \ell^2\right) W_k(\ell)\right) = O\!\left(r_k^\ell \cdot \ell^2 (n + m)\right),$$
which for every fixed $k \ge 3$ is $2^{O(\ell)} \cdot \operatorname{poly}(n)$. $\blacksquare$

---

## 6. Verification Receipts

- **[`verify.py`](verify.py)** (`AST floats=[], truedivs=[]`, zero `random`, pure integer + `fractions.Fraction`):
  - **Suite 1 (`Fraction` exact bounds):** Exact Taylor bound $e^{250/667}(1 + 250/667) < 2$, proving $r_k < \frac{2668}{1000} k$ for all $k \ge 3$; exact bisection bracketing of $r_k$ and exact verification of $W_k(s) \le \frac{4 r_k^s - 1}{3}$ for $k = 3 \dots 10$, $s = 0 \dots 20$.
  - **Suite 2 (Deterministic exhaustive graph verification):** Cross-checked `SingleExpRecolor` against independent exact BFS on $R_k(G)$ over all labelled graphs on $n=4$ (`64` graphs, $k=3,4$) and deterministic families of $n=5,6$ graphs (`K_2..K_5`, cycles, paths, wheels, hypercube minus edges, bipartite graphs) across $\ell \in \{0..5\}$, including the $\ell = 1$ boundary case (`2K_1`, `K_2`) missed by `1404.0337` L796.
  - **Suite 3 (Adversarial gadgets):** Verified $K_4$-anchored blocking chains (`2L+3` steps up to $\ell = 9$) and forced multi-colour / re-visited vertex detour gadgets (`dist = 5`, $|S| = 2 < \ell$) plus Stage-1 invariants, $\prod_{v \in B}|L(v)| \le 2^\ell$, and measured work $\le W_k(\ell)$.
- **[`notes/indep_check_check-1.py`](notes/indep_check_check-1.py)** (Gate 2 independent verifier by `check-1`, exit `0`, AST zero-float): independently verified `4,014` exhaustive instances + `16` adversarial gadget runs + `Fraction` recurrence bounds.
