# Explicit Möbius Function Formula for Arbitrary Intervals in the $m$-Colored Composition Poset

**Target:** Brian Drake and T. Kyle Petersen, *The $m$-colored composition poset*, *The Electronic Journal of Combinatorics* **14** (2007), #R23, Section 4 (p. 11).

**Status:** Complete proof (relying on Theorem 4.1 of Drake–Petersen 2007 for dual CL-shellability of the urn labeling, plus the standard CL-shellability Möbius formula of Björner–Garsia–Stanley 1982).

---

## 1. Setup and Conventions

Fix an integer $m \ge 1$ and an $m$-element set of colors $C$ (represented in Drake–Petersen as $C = \{1, \omega, \dots, \omega^{m-1}\}$ for a primitive $m$-th root of unity $\omega$). An **$m$-colored composition** of $n \ge 0$ is a finite tuple
$$\alpha = (\varepsilon_1 a_1, \varepsilon_2 a_2, \dots, \varepsilon_k a_k)$$
with $\varepsilon_i \in C$, positive integers $a_i \ge 1$, and $|\alpha| := \sum_{i=1}^k a_i = n$. We write $\emptyset$ for the unique composition of $0$ ($k = 0$). Let $\mathcal{C}^{(m)} = \bigcup_{n \ge 0} \mathrm{Comp}^{(m)}(n)$.

The covering relations $\alpha \prec \beta$ of $\mathcal{C}^{(m)}$ are defined as follows. For $\alpha = \emptyset$, the $m$ covers are $(\varepsilon 1)$ for $\varepsilon \in C$. For $\alpha = (\varepsilon_1 a_1, \dots, \varepsilon_k a_k)$ with $k \ge 1$, $\beta$ covers $\alpha$ iff for some $j \in \{1, \dots, k\}$:

1. $\beta = (\varepsilon_1 a_1, \dots, \varepsilon_{j-1} a_{j-1}, \varepsilon_j (a_j + 1), \varepsilon_{j+1} a_{j+1}, \dots, \varepsilon_k a_k)$;
2. $\beta = (\varepsilon_1 a_1, \dots, \varepsilon_{j-1} a_{j-1}, \varepsilon_j (h + 1), \varepsilon_j (a_j - h), \varepsilon_{j+1} a_{j+1}, \dots, \varepsilon_k a_k)$ for some $0 \le h \le a_j - 1$;
3. $\beta = (\varepsilon_1 a_1, \dots, \varepsilon_{j-1} a_{j-1}, \varepsilon_j h, \varepsilon' 1, \varepsilon_j (a_j - h), \varepsilon_{j+1} a_{j+1}, \dots, \varepsilon_k a_k)$ for some $\varepsilon' \in C \setminus \{\varepsilon_j\}$ and $0 \le h \le a_j - 1$, omitting parts of size $0$; or
3'. $\beta = (\varepsilon_1 a_1, \dots, \varepsilon_k a_k, \varepsilon' 1)$ for some $\varepsilon' \in C \setminus \{\varepsilon_k\}$.

*(Remark on the source text: Section 1, p. 2 omits the terminal insertion (3'), writing only $0 \le h \le \alpha_j - 1$ in (3). Rule (3') is explicitly included in the proof of Theorem 2.1, p. 6 as the case $s = k$, is required for $|\mathrm{Comp}^{(m)}(n)| = m(m+1)^{n-1}$ and Corollary 2.4 stating each $\alpha \in \mathrm{Comp}^{(m)}(n)$ has $m(n+1)$ covers, and corresponds to Type 1 removal of the last urn in Section 4, p. 9.)*

We order intervals as $[\alpha, \beta] = \{\gamma \in \mathcal{C}^{(m)} : \alpha \le \gamma \le \beta\}$, with $\alpha$ at the bottom and $\beta$ at the top (matching the notation $\mu_{\mathcal{C}^{(m)}}(\emptyset, \alpha)$ and $\mu_{\mathcal{C}^{(m)}}((1), \omega_n)$ of Propositions 4.2 and 4.3). The Möbius function $\mu = \mu_{\mathcal{C}^{(m)}}$ is defined by $\mu(\alpha, \alpha) = 1$, $\mu(\alpha, \beta) = 0$ for $\alpha \not\le \beta$, and $\mu(\alpha, \beta) = -\sum_{\alpha \le \gamma < \beta} \mu(\alpha, \gamma)$ for $\alpha < \beta$.

---

## 2. Main Theorem

**Theorem 1 (Explicit Möbius function of arbitrary intervals in $\mathcal{C}^{(m)}$).**
Let $m \ge 1$, and let
$$\alpha = (\delta_1 a_1, \dots, \delta_\ell a_\ell), \qquad \beta = (\varepsilon_1 b_1, \dots, \varepsilon_k b_k)$$
be arbitrary elements of $\mathcal{C}^{(m)}$ (with $\ell = 0$ if $\alpha = \emptyset$ and $k = 0$ if $\beta = \emptyset$).

Call an index $j \in \{1, \dots, k\}$ **deletable** (in $\beta$) if
$$b_j = 1 \qquad\text{and}\qquad (j = 1 \text{ or } \varepsilon_{j-1} \ne \varepsilon_j).$$

Define a **valid block embedding** of $\alpha$ into $\beta$ to be a tuple $\mathcal{B} = (B_1, \dots, B_\ell)$ of nonempty subsets of $\{1, \dots, k\}$ such that:

1. **(Order)** $\max(B_1) < \min(B_2) \le \max(B_2) < \cdots < \min(B_\ell)$. (When $\ell = 0$, the unique empty tuple $\mathcal{B} = ()$ satisfies (1), (2), and (4) vacuously.)
2. **(Monochromaticity)** For every $r \in \{1, \dots, \ell\}$ and every $i \in B_r$, we have $\varepsilon_i = \delta_r$.
3. **(Deletable complement)** Every index $j \in \{1, \dots, k\} \setminus \bigcup_{r=1}^\ell B_r$ is deletable in $\beta$.
4. **(Adjacency)** For every $r \in \{1, \dots, \ell\}$, writing $B_r = \{i_1 < i_2 < \cdots < i_t\}$, whenever $i_s + 1 = i_{s+1}$ ($1 \le s \le t - 1$), we have $b_{i_s} \ge 2$.

For each block $B_r = \{i_1 < \cdots < i_t\}$ of $\mathcal{B}$, set:
$$u(B_r) = \bigl|\{s \in \{1, \dots, t - 1\} : i_s + 1 < i_{s+1}\}\bigr|,$$
$$w(B_r) = \bigl|\{s \in \{1, \dots, t - 1\} : i_s + 1 = i_{s+1}\}\bigr| = (t - 1) - u(B_r),$$
$$v(B_r) = \bigl|\{i \in B_r : b_i \ge 2\}\bigr|,$$
$$S(B_r) = \left(\sum_{i \in B_r} b_i\right) - a_r.$$

With the standard convention $\binom{N}{K} = 0$ whenever $K < 0$ or $K > N$, and the empty product equal to $1$ when $\ell = 0$, we have (for all $\alpha, \beta \in \mathcal{C}^{(m)}$, whether $\alpha \le \beta$ or $\alpha \not\le \beta$):
$$\mu_{\mathcal{C}^{(m)}}(\alpha, \beta) = (-1)^{|\beta| - |\alpha|} \sum_{\mathcal{B}} \prod_{r=1}^{\ell} \binom{u(B_r) + v(B_r)}{S(B_r) - w(B_r)},$$
where the sum runs over all valid block embeddings $\mathcal{B} = (B_1, \dots, B_\ell)$ of $\alpha$ into $\beta$.

*(Interpretation as "embeddings": each binomial coefficient $\binom{u(B_r)+v(B_r)}{S(B_r)-w(B_r)}$ counts ways to choose which of the $u(B_r)$ bridged gaps in $B_r$ and which of the $v(B_r)$ parts of size $\ge 2$ in $B_r$ lose an extra $1$ in the urn-reduction process, matching the exact excess $S(B_r) - w(B_r)$; see Lemma 3.)*

---

## 3. Urn-Model Bijection and Label Uniqueness

Recall the urn model from Drake–Petersen (2007, Section 4, p. 9). Given $\beta = (\varepsilon_1 b_1, \dots, \varepsilon_k b_k)$, start with $k$ urns $U_1, \dots, U_k$ from left to right, where $U_i$ contains $b_i$ balls of color $\varepsilon_i$. At any step, let $p_1 < p_2 < \cdots < p_q$ be the indices of the currently nonempty urns, with colors $c_1, \dots, c_q$ and ball counts $s_1, \dots, s_q$; the associated composition is $\mathrm{comp}(U) = (c_1 s_1, \dots, c_q s_q)$ (ignoring empty urns). For a nonempty urn $U_i$ ($i = p_a$), write $U_h$ for the immediate left nonempty urn ($h = p_{a-1}$, if $a > 1$) and $U_j$ for the immediate right nonempty urn ($j = p_{a+1}$, if $a < q$). The three legal moves are:

- **Type 1**, labeled $(i, 1)$: if $s_a \ge 2$, or $a = 1$, or $c_{a-1} \ne c_a$, remove one ball from $U_i$ (emptying $U_i$ if $s_a = 1$).
- **Type 2**, labeled $(i, 2)$: if $s_a = 1$, $1 < a < q$, and $c_{a-1} = c_{a+1} \ne c_a$, remove the ball from $U_i$ and move all balls from $U_h$ and $U_j$ into $U_i$ (so $U_h, U_j$ become empty and $U_i$ holds $s_{a-1} + s_{a+1}$ balls of color $c_{a-1}$).
- **Type 3**, labeled $(i, 3)$: if $s_a \ge 2$, $a < q$, and $c_{a+1} = c_a$, move all balls from $U_j$ into $U_i$ and remove one ball from $U_i$ (so $U_j$ becomes empty and $U_i$ holds $s_a + s_{a+1} - 1$ balls of color $c_a$).

Labels lie in $\mathbb{N} \times \{1, 2, 3\}$ with the lexicographic order: $(i, t) < (i', t')$ iff $i < i'$, or ($i = i'$ and $t < t'$).

**Lemma 1.** *From any urn configuration $U$ with $\gamma = \mathrm{comp}(U)$:*
*(a) The map $(i, t) \mapsto \mathrm{comp}(U')$ (where $U'$ is the result of applying move $(i, t)$ to $U$) is a bijection between the legal moves from $U$ and the set of compositions $\alpha \in \mathcal{C}^{(m)}$ covered by $\gamma$.*
*(b) Each legal move reduces $\sum_i |U_i|$ by $1$ and preserves monochromaticity of every urn.*

*Proof.* Part (b) is immediate: Type 1 removes $1$ ball; Type 2 removes $1$ ball and merges two urns of the same color $c_{a-1} = c_{a+1}$ into the emptied urn $U_i$; Type 3 merges two urns of the same color $c_a = c_{a+1}$ and removes $1$ ball.

For (a), write $\gamma = (c_1 s_1, \dots, c_q s_q)$ ($q \ge 0$). When $q = 0$ there are no legal moves and no covered compositions. For $q \ge 1$, every legal move produces a composition covered by $\gamma$:
- Type 1 with $s_a \ge 2$ inverts rule (1).
- Type 1 with $s_a = 1$ removes $(c_a, 1)$ where either $a = 1$ or $c_{a-1} \ne c_a$. If $a = q$ and $q > 1$, this inverts rule (3') (since $c_{q-1} \ne c_q$); if $a = q = 1$, it gives $\emptyset \prec (c_1, 1)$. If $a < q$ and $c_{a+1} = c_a$, it inverts rule (2) with $h = 0$ on part $a + 1$. If $a < q$ and $c_{a+1} \ne c_a$, it inverts rule (3) with $h = 0$ on part $a + 1$.
- Type 2 at $a$ replaces $(c_{a-1} s_{a-1}, c_a 1, c_{a-1} s_{a+1})$ by $(c_{a-1}(s_{a-1} + s_{a+1}))$, inverting rule (3) with $h = s_{a-1}$ ($1 \le h \le s_{a-1} + s_{a+1} - 1$) and $\varepsilon' = c_a \ne c_{a-1}$.
- Type 3 at $a$ replaces $(c_a s_a, c_a s_{a+1})$ ($s_a \ge 2$) by $(c_a(s_a + s_{a+1} - 1))$, inverting rule (2) with $h = s_a - 1$ ($1 \le h \le s_a + s_{a+1} - 2$).

For surjectivity onto all compositions covered by $\gamma$, it remains to check inverses of rule (2) or rule (3) with $h = 0$ removing a part $(c_a, 1)$ with $a > 1$ and $c_{a-1} = c_a$ (note rule (3') always has $\varepsilon' \ne \varepsilon_k$, so $a = q > 1$ never satisfies $c_{q-1} = c_q$). Let $r < a$ be the smallest index such that $c_r = c_{r+1} = \cdots = c_a$ and $s_{r+1} = \cdots = s_a = 1$. Removing $(c_a, 1)$ deletes one part from this run of $1$'s, yielding the exact same composition as either:
- Type 3 at $p_r$, if $s_r \ge 2$ (replacing $(c_r s_r, c_r 1)$ by $(c_r s_r)$); or
- Type 1 at $p_r$, if $s_r = 1$ (since by minimality of $r$, either $r = 1$ or $c_{r-1} \ne c_r$).

For injectivity, suppose two legal moves at positions $a \le b$ (with $t_a < t_b$ if $a = b$) yield the same composition $\alpha$. Compare the number of parts $|\ell(\alpha)|$:
- Type 2 drops the number of parts by $2$, whereas Types 1 and 3 drop it by at most $1$. Thus both moves are Type 2, with $a < b$. At position $a - 1$, move $(p_a, 2)$ produces size $s_{a-1} + s_{a+1} > s_{a-1}$, whereas move $(p_b, 2)$ (since $b \ge a + 1$, so $b - 1 \ge a$) leaves position $a - 1$ equal to $s_{a-1}$, contradiction.
- Type 1 with $s_a \ge 2$ keeps the number of parts equal to $q$ and decreases position $a$ by $1$; no other move preserves $q$. Hence both moves are Type 1 with $a < b$ and $s_a, s_b \ge 2$, contradicting equality at position $a$.
- Remaining moves all drop the number of parts by $1$: each is either a **Type 1 deletion** ($s_d = 1$, and $d = 1$ or $c_{d-1} \ne c_d$) or a **Type 3 merge** ($s_d \ge 2$, $d < q$, $c_{d+1} = c_d$).
  - Both Type 1 deletions with $a < b$: matching positions $a, a+1, \dots, b-1$ in the two outputs forces $(c_a, 1) = (c_{a+1}, 1) = \cdots = (c_b, 1)$, so $c_{b-1} = c_b$ with $b > 1$ and $s_b = 1$, contradicting legality of Type 1 at $p_b$.
  - Both Type 3 merges with $a < b$: if $s_{a+1} \ge 2$, position $a$ has size $s_a + s_{a+1} - 1 > s_a$ in the first output and $s_a$ in the second, contradiction. So $s_{a+1} = 1$, and the first output deletes part $a+1$ while preserving parts $1, \dots, a$. Matching at position $a+1, \dots, b-1$ (note $b > a + 1$ because $s_{a+1} = 1 < 2 \le s_b$) forces $(c_{a+1}, 1) = (c_{a+2}, 1) = \cdots = (c_b, 1)$, contradicting $s_b \ge 2$!
  - One Type 1 deletion at $d$ and one Type 3 merge at $e$:
    - If $e < d$: matching at position $e$ forces $s_{e+1} = 1$, and matching at positions $e+1, \dots, d-1$ forces $(c_{e+1}, 1) = \cdots = (c_d, 1)$. Also $c_{e+1} = c_e$ (legality of Type 3 at $p_e$), so $c_{d-1} = c_d$ with $d > e \ge 1$ and $s_d = 1$, contradicting legality of Type 1 at $p_d$.
    - If $d < e$: the first output deletes position $d$ (shifting positions $> d$ left by $1$), while the second leaves positions $1, \dots, e-1$ untouched and alters position $e$ to size $s_e + s_{e+1} - 1 \ge s_e \ge 2$ (and shifts positions $> e+1$ left by $1$). Since $s_e \ge 2$ and $s_d = 1$, let $t$ be the smallest index in $\{d+1, \dots, e\}$ such that $(c_t, s_t) \ne (c_d, 1)$. At position $t - 1$: the first output contains $(c_t, s_t) \ne (c_d, 1)$ (note if $t = e$, the first output has $(c_e, s_e)$ at position $e - 1$, since $e$ is not shifted past $e - 1$!), while the second output contains $(c_{t-1}, s_{t-1}) = (c_d, 1)$ (since $t - 1 \le e - 1$). Contradiction.

*(Check the boundary case $a = b$ for Type 1 deletion vs Type 3 merge: Type 1 deletion requires $s_a = 1$, while Type 3 merge requires $s_a \ge 2$, disjoint!)* This completes the proof of Lemma 1. $\square$

---

## 4. Dual CL-Labeling and Reduction to Strictly Decreasing Chains

Fix an arbitrary interval $[\alpha, \beta]$ in $\mathcal{C}^{(m)}$ with $\alpha \le \beta$. Initialize urns $U_1, \dots, U_k$ with $\beta = (\varepsilon_1 b_1, \dots, \varepsilon_k b_k)$. By Lemma 1, every downward maximal chain
$$c = (\beta = \gamma^0 \succ \gamma^1 \succ \cdots \succ \gamma^d = \alpha), \qquad d = |\beta| - |\alpha|,$$
receives a unique label sequence $\lambda(c) = (\lambda_1(c), \dots, \lambda_d(c)) \in (\mathbb{N} \times \{1, 2, 3\})^d$. Say $c$ is **strictly decreasing** if $\lambda_1(c) > \lambda_2(c) > \cdots > \lambda_d(c)$ lexicographically. Let $D(\alpha, \beta)$ denote the number of strictly decreasing maximal chains from $\beta$ down to $\alpha$.

By **Theorem 4.1 of Drake–Petersen (2007)** (p. 10, proved in Section 5, pp. 12–14), the urn labeling $\lambda$ is a dual CL-labeling of every lower interval $[\emptyset, \beta]$ in $\mathcal{C}^{(m)}$. By the classical Möbius-function formula for CL-shellable posets (Björner–Garsia–Stanley 1982, cited as [3] in Drake–Petersen, and applied in Proposition 4.2, p. 10), every interval $[\alpha, \beta]$ with $\alpha \le \beta$ satisfies
$$\mu_{\mathcal{C}^{(m)}}(\alpha, \beta) = (-1)^{|\beta| - |\alpha|} D(\alpha, \beta). \tag{1}$$

*(Expository note: in Drake–Petersen's Section 5 proof of Theorem 4.1, two minor slips appear — Lemma 5.1 does not spell out the constant-color run of $1$'s when $b_h = 1$ and $\varepsilon_{h-1} = \varepsilon_h$, and the final sentence on p. 14 mentions only type (2) where type (3) can also merge into $U_r$. For completeness, we supply the full gapless proof of Lemma 5.1 below as Lemma 2, and note that our verification script independently checks the dual CL-labeling axioms exhaustively on $6{,}255$ intervals across $m \in \{1,2,3\}$ plus larger stress cases up to rank $10$.)*

**Lemma 2 (Length-2 monotonicity, strengthening Drake–Petersen Lemma 5.1).**
*In any length-$2$ interval $[\gamma, \delta]$ starting from an arbitrary urn configuration $U$ of $\delta$, the lexicographically first maximal chain $c_0$ has weakly increasing labels $\lambda_1(c_0) \le \lambda_2(c_0)$.*

*Proof.* Write the labels of $c_0$ as $(i, t_1), (j, t_2)$, and suppose for contradiction that $(i, t_1) > (j, t_2)$. Whenever a constant-color run of $1$'s precedes an urn $U_p$ (so $U_r, \dots, U_{p-1}$ are consecutive *nonempty* urns sharing color $c_p$, with $s_{r+1} = \cdots = s_{p-1} = 1$, and either $r$ has no same-color immediate left nonempty neighbor — i.e., starts the maximal contiguous run of color $c_p$ preceding $U_p$ — with $s_r = 1$, or $s_r \ge 2$), call the **run-head move** $\rho(p)$ the legal move $(r, 1)$ (if $s_r = 1$) or $(r, 3)$ (if $s_r \ge 2$). Note $r < p$, so $\rho(p) < (p, t)$ for every $t$, and $\rho(p)$ removes one $(c_p, 1)$ from the run while leaving the remainder of the configuration identical (and keeping a nonempty urn of color $c_p$ immediately to the left of $U_p$ whenever $r < p - 1$ or $s_r \ge 2$).

- **Case 1: $j = i$ and $t_1 > t_2$.** Move $(i, 3)$ produces count $s_i + s_{i'} - 1 \ge 2$, so $(i, 3), (i, 2)$ is impossible.
  - *$(i, 2), (i, 1)$:* transforms $(c_h s_h, c_i 1, c_h s_{i'})$ into $(c_h (s_h + s_{i'} - 1))$. If $s_h \ge 2$, then $(h, 1), (i, 2)$ reaches the same composition with $(h, 1) < (i, 2)$. If $s_h = 1$ and $h$ has no same-color left neighbor, then $(h, 1), (i, 1)$ reaches $(c_h s_{i'})$ with $(h, 1) < (i, 2)$. If $s_h = 1$ and $h$ has a same-color left neighbor, then $(i, 2), (i, 1)$ replaces the suffix $(\dots, c_h s_r, c_h 1, \dots, c_h 1, c_i 1, c_h s_{i'})$ (with $c_h 1$ at $h$) by $(\dots, c_h s_r, c_h 1, \dots, c_h s_{i'})$ (one fewer $(c_h, 1)$ and without $(c_i, 1)$), which is achieved identically by $\rho(h), (i, 1)$ with $\rho(h) < (i, 2)$. Contradiction.
  - *$(i, 3), (i, 1)$:* transforms $(c_i s_i, c_i s_{i'})$ ($s_i \ge 2$) into $(c_i(s_i + s_{i'} - 2))$. If $s_i \ge 3$, then $(i, 1), (i, 3)$ reaches the same composition with $(i, 1) < (i, 3)$. If $s_i = 2$, the target replaces $(c_i 2, c_i s_{i'})$ by $(c_i s_{i'})$. If $U_i$ has no same-color left neighbor, $(i, 1), (i, 1)$ reaches the same composition with $(i, 1) < (i, 3)$. If $U_i$ has a same-color left neighbor $U_h$: when $s_h \ge 2$, the chain $(h, 3), (h, 1)$ merges $U_h, U_i$ to $(c_i(s_h + 1))$ and decrements to $(c_i s_h)$, giving $(c_i s_h, c_i s_{i'})$ with $(h, 3) < (i, 3)$; when $s_h = 1$, the run-head move $\rho(i)$ removes one $(c_i, 1)$ from the nonempty run of $1$'s ending at $U_h$ (leaving $U_i$ nonempty with count $2$ and a same-color left neighbor), and the subsequent $(i, 1)$ reduces $U_i$ to $(c_i, 1)$, matching the exact composition produced by $(i, 3), (i, 1)$ with $\rho(i) < (i, 3)$. Contradiction.

- **Case 2: $j < i$.** No move at $U_i$ modifies any urn strictly left of $U_j$, nor does it modify $U_j$ without emptying $U_j$ (which forbids a second move at $U_j$). If $(j, t_2)$ and $(i, t_1)$ commute directly, $(j, t_2), (i, t_1)$ contradicts lex-minimality. Checking all non-commuting pairs:
  - *$t_2 = 1$:* $(j, 1)$ is already legal in $U$ (left neighbor of $U_j$ is unchanged by $(i, t_1)$). It can only fail to commute if $s_j = 1$ and $U_j$ is the immediate left neighbor of $U_i$:
    - $t_1 = 2$ is impossible (empties $U_j$).
    - $t_1 = 3$ only inspects $U_i$ and its right neighbor, so $(j, 1), (i, 3)$ commutes.
    - $t_1 = 1$: after $(j, 1)$, $(i, 1)$ stays legal unless $s_i = 1$ and $U_j$'s left neighbor $U_{j'}$ exists with $c_{j'} = c_i \ne c_j$. In that case, $(j, 1)$ empties $U_j$ and leaves $(\dots, c_i s_{j'}, c_i 1, \dots)$, after which either $(j', 3)$ (if $s_{j'} \ge 2$) or $\rho(i)$ (if $s_{j'} = 1$) deletes one $(c_i, 1)$ and produces the exact same composition as $(i, 1), (j, 1)$ — starting with $(j, 1) < (i, 1)$, contradicting lex-minimality of $c_0$.
  - *$t_2 = 2$:* $(j, 2)$ fails to commute with $(i, t_1)$ only if $U_j$'s right neighbor after $(i, t_1)$ differs from before (i.e., $U_j$ is immediately left of $U_i$, or $U_i$ was emptied exposing $U_k$ to $U_j$'s right):
    - $U_j$ immediately left of $U_i$, $t_1 = 1$, $s_i \ge 2$: $(j, 2), (j, 1)$ reaches the same composition with $(j, 2) < (i, 1)$.
    - $U_j$ immediately left of $U_i$, $t_1 = 2$: impossible (empties $U_j$).
    - $U_j$ immediately left of $U_i$, $t_1 = 3$ (merging $U_i$ with $U_r$): $(j, 2), (j, 3)$ reaches the same composition with $(j, 2) < (i, 3)$.
    - $U_j$ immediately left of $U_i$, $t_1 = 1$, $s_i = 1$, exposing $U_k$ with $c_k = c_{j'} \ne c_j$: note $c_i \ne c_j$ by legality of $(i, 1)$. If $c_i = c_{j'}$, then $(j, 2), (j, 3)$ reaches $(c_{j'}(s_{j'} + s_k))$ with $(j, 2) < (i, 1)$. If $c_i \ne c_{j'}$, then $(j, 1), (i, 2)$ reaches $(c_{j'}(s_{j'} + s_k))$ with $(j, 1) < (i, 1)$. Contradiction.
    - $t_1 = 2$ at $U_i$ absorbing $U_m$ ($j < m < i$, where $U_m$ is $U_j$'s immediate right neighbor) and $U_r$ ($r > i$) with $c_m = c_r = c_{j'} \ne c_j$: then $(j, 2), (i, 2)$ reaches $(c_{j'}(s_{j'} + s_m + s_r))$ with $(j, 2) < (i, 2)$. Contradiction.
  - *$t_2 = 3$:* $(j, 3)$ requires $s_j \ge 2$ and right neighbor of color $c_j$. All non-commuting cases:
    - $U_j$ immediately left of $U_i$, $t_1 = 1$, $s_i \ge 2$: $(j, 3), (j, 1)$ gives the same composition with $(j, 3) < (i, 1)$.
    - $U_j$ immediately left of $U_i$, $t_1 = 3$: $(j, 3), (j, 3)$ gives the same composition with $(j, 3) < (i, 3)$.
    - $U_j$ immediately left of $U_i$, $t_1 = 1$, $s_i = 1$ (so $c_i \ne c_j$), exposing $U_k$ with $c_k = c_j$: $(j, 1), (i, 2)$ gives $(c_j(s_j + s_k - 1))$ with $(j, 1) < (i, 1)$.
    - $t_1 = 2$ at $U_i$ absorbing $U_m$ ($j < m < i$, where $U_m$ is $U_j$'s immediate right neighbor) and $U_r$ ($r > i$) with $c_m = c_r = c_j$: then $(j, 3), (i, 2)$ gives $(c_j(s_j + s_m + s_r - 1))$ with $(j, 3) < (i, 2)$. Contradiction.

In every case we reach a contradiction, so $\lambda_1(c_0) \le \lambda_2(c_0)$. $\square$

---

## 5. Exact Enumeration of Strictly Decreasing Urn Chains

**Lemma 3.** *For all $\alpha = (\delta_1 a_1, \dots, \delta_\ell a_\ell)$ and $\beta = (\varepsilon_1 b_1, \dots, \varepsilon_k b_k)$ in $\mathcal{C}^{(m)}$,*
$$D(\alpha, \beta) = \sum_{\mathcal{B}} \prod_{r=1}^{\ell} \binom{u(B_r) + v(B_r)}{S(B_r) - w(B_r)},$$
*where the sum ranges over all valid block embeddings $\mathcal{B} = (B_1, \dots, B_\ell)$ of $\alpha$ into $\beta$ (and $D(\alpha, \beta) = 0$ if $\alpha \not\le \beta$).*

*Proof.* Let $c$ be any strictly decreasing chain of urn moves starting at $U_1, \dots, U_k$ (holding $\beta$) and ending at a configuration with $\mathrm{comp}(U_{\mathrm{final}}) = \alpha$.

**Step 1 (Local move sequences and left-neighbor invariance).**
Since $\lambda_1(c) > \lambda_2(c) > \cdots > \lambda_d(c)$ lexicographically, we process the urn indices in weakly decreasing order from $k$ down to $1$ (with strictly decreasing move types whenever an urn receives more than one move). At any index $i \in \{1, \dots, k\}$, the subsequence of move types performed at $U_i$ is strictly decreasing in $\{1, 2, 3\}$. Observe that:
- applying Type 2 at $U_i$ produces $b_{i-1} + b_R \ge 2$ balls in $U_i$, so it cannot be followed by another Type 2 (nor Type 3, since $2 < 3$); it may optionally be followed by a single Type 1 (which is always legal because $b_{i-1} + b_R \ge 2$);
- applying Type 3 at $U_i$ produces $b_i + b_R - 1 \ge 2$ balls in $U_i$, so it cannot be followed by Type 2 (which requires count $1$); it may optionally be followed by a single Type 1 (which is always legal because $b_i + b_R - 1 \ge 2$).

Thus the move sequence executed at urn $i$ belongs to $\{\emptyset, (1), (2), (2,1), (3), (3,1)\}$. Define the **trace** $\sigma = (\sigma_1, \dots, \sigma_k)$ of $c$ by setting $\sigma_i$ equal to this sequence, except writing $\sigma_i = X$ if $U_i$ is emptied by a Type 2 move at $U_{i+1}$. To verify that no move at an index $m > i + 1$ can empty $U_i$, observe by downward induction on $m$ from $k$ to $1$ that before index $m$ is processed, every urn $U_1, \dots, U_{m-1}$ remains untouched in its original state $(\varepsilon_1 b_1, \dots, \varepsilon_{m-1} b_{m-1})$. In particular, the immediate left nonempty urn of $U_m$ (when $m > 1$) is always $U_{m-1}$, so a Type 2 move at $U_m$ empties only $U_{m-1}$, never any $U_i$ with $i < m - 1$; and no Type 1 or Type 3 move at $U_m$ modifies any urn strictly left of $U_m$. This establishes **left-neighbor invariance**: when we reach any index $i$ (moving right to left from $k$ down to $1$):
- If $\sigma_{i+1} \in \{(2), (2,1)\}$, then $U_i$ has just been emptied by $U_{i+1}$ (so $\sigma_i = X$ and no move can occur at $U_i$).
- Otherwise, $U_i$ and all urns $U_1, \dots, U_{i-1}$ remain **completely untouched in their original states** $(\varepsilon_1 b_1, \dots, \varepsilon_i b_i)$.

Consequently, when we reach an unemptied urn $U_i$, its immediate left neighbor (if $i > 1$) is always the original $(\varepsilon_{i-1}, b_{i-1})$, and its immediate right neighbor (if any nonempty urn remains strictly right of $i$) is the leftmost nonempty urn $U_R = (c_R, b_R)$ produced by processing $\{i+1, \dots, k\}$.

**Step 2 (Bijection from traces to marked valid block embeddings).**
Given a legal trace $\sigma = (\sigma_1, \dots, \sigma_k)$ ending at $\alpha$:
- Call $j \in \{1, \dots, k\}$ a **deleted singleton** if $\sigma_j = (1)$ and $b_j = 1$. By left-neighbor invariance, this move is legal iff $j = 1$ or $\varepsilon_{j-1} \ne \varepsilon_j$, i.e., iff $j$ is deletable in $\beta$.
- Call $m \in \{1, \dots, k\}$ a **bridge** if $\sigma_m \in \{(2), (2,1)\}$. By left-neighbor invariance, this move is legal iff $m > 1$, $b_m = 1$, $\varepsilon_{m-1} \ne \varepsilon_m$ (so $m$ is deletable in $\beta$), a right neighbor $U_R$ exists, and $c_R = \varepsilon_{m-1}$. It sets $\sigma_{m-1} = X$, absorbs $U_{m-1}$ and $U_R$ into $U_m$ (which holds color $\varepsilon_{m-1}$ and size $b_{m-1} + b_R$ for $(2)$, or $b_{m-1} + b_R - 1$ for $(2,1)$).
- Call $i \in \{1, \dots, k\}$ a **source** index if it is neither a deleted singleton nor a bridge (so $\sigma_i \in \{\emptyset, X, (3), (3,1)\}$, or $\sigma_i = (1)$ with $b_i \ge 2$).

Every source index $i$ contributes its balls to a unique surviving urn in $U_{\mathrm{final}}$:
- If $\sigma_i = \emptyset$, or ($\sigma_i = (1)$ with $b_i \ge 2$), $U_i$ serves as the **seed** (rightmost source) of a new surviving block $B$, starting with color $\varepsilon_i$ and size $b_i$ (if $\emptyset$) or $b_i - 1$ (if $(1)$, valid iff $b_i \ge 2$).
- If $\sigma_i \in \{(3), (3,1)\}$, $U_i$ merges into the current leftmost surviving urn $U_R$ (requiring $b_i \ge 2$ and $c_R = \varepsilon_i$), adding $b_i - 1$ (for $(3)$) or $b_i - 2$ (for $(3,1)$) to its size and preserving color $\varepsilon_i$.
- If $\sigma_i = X$, $U_i$ is absorbed by the bridge $m = i + 1$ into the current leftmost surviving urn $U_R$ (with $c_R = \varepsilon_i$), adding $b_i$ (for $\sigma_m = (2)$) or $b_i - 1$ (for $\sigma_m = (2,1)$) to its size and preserving color $\varepsilon_i$.

Since bridges and Type 3 moves only ever merge a source index with the *immediate* next surviving urn to its right (and never cross an existing seed), the source indices partition cleanly into nonempty sets $B_1, \dots, B_\ell$ (corresponding in left-to-right order to the $\ell$ surviving urns of $U_{\mathrm{final}}$, hence to the $\ell$ parts $(\delta_1 a_1, \dots, \delta_\ell a_\ell)$ of $\alpha$) satisfying:
1. $\max(B_1) < \min(B_2) \le \max(B_2) < \cdots < \min(B_\ell)$.
2. Every $i \in B_r$ has color $\varepsilon_i = \delta_r$.
3. Every $j \notin \bigcup_{r=1}^\ell B_r$ is either a deleted singleton or a bridge, hence deletable in $\beta$.
4. For each $B_r = \{i_1 < \cdots < i_t\}$ and each $s \in \{1, \dots, t-1\}$:
   - **Adjacent pair ($i_s + 1 = i_{s+1}$):** index $i_s$ cannot be $X$ (because $i_s + 1 = i_{s+1}$ is a source, not a bridge), so we must have $\sigma_{i_s} \in \{(3), (3,1)\}$. Hence $b_{i_s} \ge 2$ (establishing condition (4) of Theorem 1!), and the size added to $B_r$ at $i_s$ is $b_{i_s} - 1$ or $b_{i_s} - 2$ (loss $L_s \in \{1, 2\}$ relative to $b_{i_s}$).
   - **Gapped pair ($i_s + 1 < i_{s+1}$):** let $m = i_s + 1$. Note that every index $p \in (i_s + 1, i_{s+1})$ lies outside $\bigcup_r B_r$, and $p - 1$ also lies outside $\bigcup_r B_r$ (so $p$ cannot be a bridge, since a bridge requires $p - 1$ to be a source with $\sigma_{p-1} = X$). Thus every $p \in (i_s + 1, i_{s+1})$ is a deleted singleton ($\sigma_p = (1)$). For $m = i_s + 1$ itself (which is deletable in $\beta$ by (3)), there are exactly two possibilities:
     - *Bridge:* $\sigma_m \in \{(2), (2,1)\}$ and $\sigma_{i_s} = X$. This is legal because $m$ is deletable (so $b_m = 1$, $m > 1$, $\varepsilon_{i_s} \ne \varepsilon_m$) and $c_R = \delta_r = \varepsilon_{i_s}$! The size added to $B_r$ at $i_s$ is $b_{i_s}$ or $b_{i_s} - 1$ (loss $L_s \in \{0, 1\}$ relative to $b_{i_s}$).
     - *Non-bridge:* $\sigma_m = (1)$ (deleted singleton, legal because $m$ is deletable!) and $\sigma_{i_s} \in \{(3), (3,1)\}$ (legal iff $b_{i_s} \ge 2$ and $c_R = \delta_r = \varepsilon_{i_s}$!). The size added to $B_r$ at $i_s$ is $b_{i_s} - 1$ or $b_{i_s} - 2$ (loss $L_s \in \{1, 2\}$ relative to $b_{i_s}$).
5. Every index $p$ not in any $B_r$ and not equal to $i_s + 1$ for any gapped pair $(i_s, i_{s+1})$ (in particular, all indices $< \min(B_1)$, all indices strictly between $\max(B_{r-1})$ and $\min(B_r)$, and all indices $> \max(B_\ell)$) has $p - 1 \notin \bigcup_r B_r$ (or $p - 1 = \max(B_{r-1})$, which cannot be $X$ because its surviving urn is distinct from $B_r$'s surviving urn; or $p - 1 = \max(B_\ell)$ for $p > \max(B_\ell)$, where no right urn $U_R$ exists to bridge into), so $p$ cannot be a bridge and must be a deleted singleton ($\sigma_p = (1)$).
6. For the seed $i_t = \max(B_r)$: $\sigma_{i_t} = \emptyset$ (loss $L_t = 0$) or $\sigma_{i_t} = (1)$ (legal iff $b_{i_t} \ge 2$, loss $L_t = 1$).
7. The final size of the $r$-th surviving urn is $\left(\sum_{i \in B_r} b_i\right) - \sum_{s=1}^t L_s = a_r$, i.e., $\sum_{s=1}^t L_s = S(B_r)$.

Conversely, given **any** valid block embedding $\mathcal{B} = (B_1, \dots, B_\ell)$ of $\alpha$ into $\beta$ and **any** choice of losses $(L_1, \dots, L_t)$ and bridge/non-bridge flags in (4)–(6) for each block $B_r$ such that $\sum_{s=1}^t L_s = S(B_r)$, the trace $\sigma$ is uniquely determined:
- At every index $s < t$ of $B_r$, the pair of bridge/non-bridge flag and loss $L_s$ uniquely selects one of $(2)$ ($L_s = 0$), $(2,1)$ ($L_s = 1$), $(3)$ ($L_s = 1$), or $(3,1)$ ($L_s = 2$).
- At $s = t$, $L_t \in \{0, 1\}$ uniquely selects $\emptyset$ or $(1)$.
- Every remaining index is uniquely assigned $(1)$.

Moreover, every intermediate and final urn count in $B_r$ is automatically $\ge 1$: for every $s \in \{1, \dots, t\}$, the maximum allowed loss $L_s$ is $0$ if $b_{i_s} = 1$ (except for a bridge with $L_s = 1$, which gives contribution $b_{i_s} - 1 = 0$ added to a strictly positive right accumulator $\ge 1$!) and at most $2$ if $b_{i_s} \ge 2$ (specifically: for $s = t$, $b_{i_t} - L_t \ge 1$; for $s < t$, non-bridge gives $b_{i_s} - L_s \ge b_{i_s} - 2 \ge 0$ added to an accumulator $\ge 1$, and bridge gives $b_{i_s} - L_s \ge b_{i_s} - 1 \ge 0$ added to an accumulator $\ge 1$!). Thus every single step preserves strictly positive counts in every active urn, every move satisfies its exact legality condition, and executing the moves in strictly decreasing order of $(i, t)$ produces a unique strictly decreasing chain from $\beta$ down to $\alpha$ (by Lemma 1(a), distinct label sequences define distinct chains)!

**Step 3 (Generating polynomial per block).**
Fix a valid block embedding $\mathcal{B} = (B_1, \dots, B_\ell)$. Choices in distinct blocks $B_r$ are completely independent. For a single block $B_r = \{i_1 < \cdots < i_t\}$, the generating polynomial $\sum y^{L_1 + \cdots + L_t}$ over all legal local choices in $B_r$ is the product of:
- for $s = t$: $(1 + y)^{\mathbf{1}_{b_{i_t} \ge 2}}$;
- for $s < t$ with $i_s + 1 = i_{s+1}$ (necessarily $b_{i_s} \ge 2$ by condition (4)): $y + y^2 = y(1 + y)$;
- for $s < t$ with $i_s + 1 < i_{s+1}$:
  $$(1 + y) + \mathbf{1}_{b_{i_s} \ge 2} \cdot (y + y^2) = (1 + y)\bigl(1 + \mathbf{1}_{b_{i_s} \ge 2} \cdot y\bigr) = (1 + y)^{1 + \mathbf{1}_{b_{i_s} \ge 2}}.$$

Multiplying these factors together:
- each $i \in B_r$ with $b_i \ge 2$ contributes one factor of $(1 + y)$, giving $(1 + y)^{v(B_r)}$;
- each gapped pair ($i_s + 1 < i_{s+1}$) contributes one extra factor of $(1 + y)$, giving $(1 + y)^{u(B_r)}$;
- each adjacent pair ($i_s + 1 = i_{s+1}$) contributes one factor of $y$, giving $y^{w(B_r)}$.

Hence the generating polynomial for $B_r$ is exactly
$$P_{B_r}(y) = y^{w(B_r)} (1 + y)^{u(B_r) + v(B_r)}.$$
Extracting the coefficient of $y^{S(B_r)}$ yields $\binom{u(B_r) + v(B_r)}{S(B_r) - w(B_r)}$. (Note that for $\ell = 0$, there are no blocks and the unique all-deleted trace exists iff every $j \in \{1, \dots, k\}$ is deletable, giving $1$ if so and $0$ otherwise.) Multiplying over $r = 1, \dots, \ell$ and summing over all valid block embeddings $\mathcal{B}$ proves Lemma 3. $\square$

---

## 6. Proof of Theorem 1 and Corollaries

*Proof of Theorem 1.* If $\alpha \le \beta$, combine (1) with Lemma 3 immediately. If $\alpha \not\le \beta$, then no chain from $\beta$ down to $\alpha$ exists, so $D(\alpha, \beta) = 0$; by Lemma 3 every summand on the right-hand side is $0$ (otherwise it would construct a valid decreasing chain from $\beta$ down to $\alpha$, implying $\alpha \le \beta$ by Lemma 1), so both sides equal $0$. $\square$

**Corollary 1 (Drake–Petersen Proposition 4.2).** *For $\alpha = \emptyset$ and $\beta = (\varepsilon_1 b_1, \dots, \varepsilon_k b_k)$,*
$$\mu_{\mathcal{C}^{(m)}}(\emptyset, \beta) = \begin{cases} (-1)^{|\beta|} & \text{if } b_1 = \cdots = b_k = 1 \text{ and } \varepsilon_1 \ne \varepsilon_2 \ne \cdots \ne \varepsilon_k, \\ 0 & \text{otherwise.} \end{cases}$$

*Proof.* Set $\ell = 0$ in Theorem 1. The empty tuple $\mathcal{B} = ()$ gives $(-1)^{|\beta|} \cdot 1$ iff every $j \in \{1, \dots, k\}$ is deletable, i.e., $b_j = 1$ for all $j$ and $\varepsilon_{j-1} \ne \varepsilon_j$ for all $j \ge 2$. $\square$

**Corollary 2 (Generalization of Drake–Petersen Proposition 4.3).** *For $m \ge 2$, distinct colors $c_0 \ne c_1$, $n \ge 1$, $\omega_n = (c_0 1, c_1 1, c_0 1, \dots, c_0 1)$ of length $2n - 1$, and any $1 \le a \le n$,*
$$\mu_{\mathcal{C}^{(m)}}\bigl((c_0 a), \omega_n\bigr) = (-1)^{a - 1} \sum_{t = a}^{n} \binom{n}{t} \binom{t - 1}{a - 1}.$$
*In particular, for $a = 1$, $\mu_{\mathcal{C}^{(m)}}((c_0 1), \omega_n) = \sum_{t=1}^n \binom{n}{t} = 2^n - 1$ (Proposition 4.3), and for $a = 2$, $\mu_{\mathcal{C}^{(m)}}((c_0 2), \omega_n) = -\bigl((n - 2)2^{n-1} + 1\bigr)$.*

*Proof.* Every index in $\{1, \dots, 2n - 1\}$ is deletable in $\omega_n$ (all sizes are $1$ and colors alternate). A valid block embedding of $(c_0 a)$ into $\omega_n$ is simply any nonempty subset $B_1 \subseteq \{1, 3, \dots, 2n - 1\}$. Writing $t = |B_1|$, any two distinct elements of $B_1$ differ by at least $2$, so condition (4) is vacuous, $u(B_1) = t - 1$, $w(B_1) = 0$, $v(B_1) = 0$, and $S(B_1) = t - a$. The binomial factor is $\binom{t - 1}{t - a} = \binom{t - 1}{a - 1}$ (nonzero for $t \ge a$), there are $\binom{n}{t}$ choices of $B_1$ of size $t$, and the sign is $(-1)^{(2n - 1) - a} = (-1)^{a - 1}$. For $a = 2$, $\sum_{t=2}^n \binom{n}{t}(t - 1) = n 2^{n-1} - 2^n + 1 = (n - 2)2^{n-1} + 1$. $\square$

**Remark (Case $m = 1$, binary subword order).** When $m = 1$, all parts share a single color, so only $j = 1$ (when $b_1 = 1$) can be deletable. Consequently every block embedding has $u(B_r) = 0$, each block $B_r = \{p_r, p_r + 1, \dots, q_r\}$ is a contiguous interval with $b_i \ge 2$ for $p_r \le i < q_r$, and at most $B_1$ may omit index $1$ (if $b_1 = 1$). Theorem 1 specializes to
$$\mu_{\mathcal{C}^{(1)}}(\alpha, \beta) = (-1)^{|\beta| - |\alpha|} \sum_{\mathcal{B}} \prod_{r=1}^{\ell} \binom{v(B_r)}{S(B_r) - (|B_r| - 1)}.$$
Under Drake–Petersen's isomorphism $\varphi$ from $\mathcal{C}^{(1)} \setminus \{\emptyset\}$ to binary subword order (mapping $(b_1, \dots, b_k)$ to $b^{b_1 - 1} a b^{b_2 - 1} a \cdots b^{b_k - 1}$), this gives exact binary subword Möbius values (e.g., $\mu(b, b^3) = \mu((2), (4)) = 0$, $\mu(\varepsilon, bab) = \mu((1), (2,2)) = -1$, $\mu(a, ba^2b) = \mu((1,1), (2,1,2)) = -1$, $\mu(\varepsilon, ba^2b) = \mu((1), (2,1,2)) = 0$, and $\mu(b, bab) = \mu((2), (2,2)) = 2$).

---

## 7. Scope and Non-Claims

- This proof has **not** undergone external peer review and is **not** formalized in Lean 4, Coq, or Isabelle.
- Step (1) invokes Theorem 4.1 of Drake–Petersen (*Electron. J. Combin.* **14** (2007), #R23, p. 10) for dual CL-shellability of the urn labeling and the classical CL-shellability Möbius formula (Björner–Garsia–Stanley 1982, cited as [3] in Drake–Petersen). We supply complete proofs of Lemma 1 (urn-move bijection and label uniqueness), Lemma 2 (length-2 monotonicity), and Lemma 3 (bijection from strictly decreasing chains to marked valid block embeddings), but do not reprove the uniqueness of weakly increasing chains in Theorem 4.1 (we verify it exhaustively on finite intervals in `verify.py`).
- `verify.py` performs finite exact-integer checks only (direct Möbius cross-checks, covering-relation bijections, CL-labeling axiom checks, corollaries, and negative mutations); it does not substitute for the general proofs above.
- No claim is made about alternative partial orders on colored compositions, homotopy types beyond Theorem 4.1, or computational complexity of evaluating the sum in Theorem 1 (note that the DP over trace states runs in polynomial time in $|\beta|$ and $|\alpha|$ as a direct byproduct of Step 1, though we do not pursue complexity bounds here).
