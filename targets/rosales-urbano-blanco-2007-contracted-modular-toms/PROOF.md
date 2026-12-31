# Proof: Every Contracted Modular Numerical Semigroup Admits a Toms Decomposition

**Verdict:** **PROVED** (completely elementary, constructive separation by one proportionally modular numerical semigroup per gap, combined with Rosales–García-Sánchez, *Canad. Math. Bull.* **51** (2008), 134–139).

## Definitions and Statement

For integers $a, b, c \ge 0$ with $b \ge 1$, write $ax \bmod b \in \{0, 1, \dots, b - 1\}$ for the least nonnegative residue of $ax$ modulo $b$, and define
$$T(a, b, c) := \{x \in \mathbb{Z} : ax \bmod b \le x - c\}, \qquad S := T(a, b, c) \cup \{0\}.$$
Note that if $x < 0$ and $c \ge 0$, then $x - c < 0 \le ax \bmod b$, so $T(a, b, c) \subseteq \mathbb{N} := \mathbb{Z}_{\ge 0}$ automatically. Moreover, $S$ is a numerical semigroup: $0 \in S$; for any $x, y \in T(a, b, c)$,
$$(a(x + y)) \bmod b \le (ax \bmod b) + (ay \bmod b) \le (x - c) + (y - c) \le (x + y) - c,$$
so $x + y \in T(a, b, c)$; and for all $x \ge b - 1 + c$, $ax \bmod b \le b - 1 \le x - c$, so $\mathbb{N} \setminus S$ is finite.

A **proportionally modular numerical semigroup** is a set of the form
$$S(\alpha, \beta, \gamma) := \{x \in \mathbb{N} : \alpha x \bmod \beta \le \gamma x\}$$
for positive integers $\alpha, \beta, \gamma$ (with $0 < \gamma < \alpha < \beta$ when $S(\alpha, \beta, \gamma) \ne \mathbb{N}$). For any rational interval $[u, v] \subset \mathbb{R}_{>0}$ with $0 < u < v$, write
$$S([u, v]) := \{0\} \cup \Big(\mathbb{N} \cap \bigcup_{k=1}^{\infty} k[u, v]\Big).$$

A numerical semigroup $S$ **admits a Toms decomposition** if there exist positive integers $q_1, \dots, q_n, m_1, \dots, m_n, L$ with $\gcd(q_i, m_i) = \gcd(L, q_i) = \gcd(L, m_i) = 1$ for all $i$ such that $S = \frac{1}{L}\bigcap_{i=1}^n \langle q_i, m_i \rangle$. By Rosales and García-Sánchez (*Canad. Math. Bull.* **51** (2008), 134–139, cited as `\cite{ns-toms}` in `arXiv:1304.6552v1`, line 208), a numerical semigroup admits a Toms decomposition if and only if it is a finite intersection of proportionally modular numerical semigroups.

**Theorem (Conjecture of Rosales–Urbano-Blanco 2007, `doi:10.7153/mia-10-46`; `arXiv:1304.6552v1`, line 210).**
*Every contracted modular numerical semigroup $S = T(a, b, c) \cup \{0\}$ ($a, b, c \in \mathbb{Z}_{\ge 0}$, $b \ge 1$) is a finite intersection of proportionally modular numerical semigroups, and hence admits a Toms decomposition.*

*(Note: we assume $S \ne \mathbb{N}$ in the gap-separation construction below; if $S = \mathbb{N}$, then trivially $S = \frac{1}{1}\langle 1, 2 \rangle$ with $\gcd(1,2) = \gcd(1,1) = 1$, and also $S = S(1, 2, 1)$.)*

## Lemma (Rational intervals give proportionally modular semigroups)

**Lemma 1.** *Let $u, v \in \mathbb{Q}$ satisfy $0 < u < v$, and write $u = p_1/q_1$, $v = p_2/q_2$ with $p_1, q_1, p_2, q_2 \in \mathbb{Z}_{>0}$. Set $\alpha := q_1 p_2$, $\beta := p_1 p_2$, and $\gamma := q_1 p_2 - q_2 p_1$. Then $\alpha, \beta, \gamma \in \mathbb{Z}_{>0}$, $\gamma < \alpha$, and*
$$S([u, v]) = S(\alpha, \beta, \gamma).$$
*Moreover, if $S([u, v]) \ne \mathbb{N}$, setting $\alpha' := \alpha \bmod \beta$ yields $S([u, v]) = S(\alpha', \beta, \gamma)$ with $0 < \gamma < \alpha' < \beta$.*

*Proof.* Since $p_1/q_1 < p_2/q_2$, we have $q_2 p_1 < q_1 p_2$, so $0 < \gamma < \alpha$ and $\beta > 0$. Also $\beta/\alpha = p_1/q_1 = u$ and $\beta/(\alpha - \gamma) = p_2/q_2 = v$. Clearly $0$ belongs to both sets. Take any integer $x \ge 1$.

- ($\subseteq$) Suppose $x \in k[u, v]$ for some integer $k \ge 1$. Then $k \beta/\alpha \le x \le k \beta/(\alpha - \gamma)$, which rearranges to $0 \le \alpha x - k\beta \le \gamma x$. Since $\alpha x \bmod \beta$ is the least nonnegative integer congruent to $\alpha x \pmod{\beta}$, we get $\alpha x \bmod \beta \le \alpha x - k\beta \le \gamma x$, so $x \in S(\alpha, \beta, \gamma)$.
- ($\supseteq$) Suppose $\alpha x \bmod \beta \le \gamma x$. Let $k := \lfloor \alpha x / \beta \rfloor \in \mathbb{Z}_{\ge 0}$, so $\alpha x - k\beta = \alpha x \bmod \beta \le \gamma x$. If $k = 0$, then $\alpha x \le \gamma x$, contradicting $\gamma < \alpha$ and $x \ge 1$. Thus $k \ge 1$, and $0 \le \alpha x - k\beta \le \gamma x$ rearranges to $k \beta/\alpha \le x \le k \beta/(\alpha - \gamma)$, i.e., $x \in k[u, v] \subseteq S([u, v])$.

Finally, replacing $\alpha$ by $\alpha' := \alpha \bmod \beta \in \{0, \dots, \beta - 1\}$ leaves $\alpha x \bmod \beta$ unchanged for all $x \in \mathbb{Z}$, so $S(\alpha, \beta, \gamma) = S(\alpha', \beta, \gamma)$. If $\alpha' \le \gamma$, then $\alpha' x \bmod \beta \le \alpha' x \le \gamma x$ for all $x \in \mathbb{N}$, forcing $S([u, v]) = \mathbb{N}$. Hence $S([u, v]) \ne \mathbb{N}$ implies $0 < \gamma < \alpha' < \beta$. $\square$

*(Remark: for any integer $e \ge 2$, taking $u = e$ and $v = 2e - 1$ gives $S([e, 2e - 1]) = \{0\} \cup [e, \infty)$, because for every $k \ge 1$ we have $k(2e - 1) + 1 - (k + 1)e = (k - 1)(e - 1) \ge 0$, so the intervals $[ke, k(2e-1)]$ cover every integer $\ge e$ while excluding $1, \dots, e - 1$. Thus every ordinary numerical semigroup $\{0\} \cup [e, \infty)$ is proportionally modular.)*

## Main Proof

Let $S = T(a, b, c) \cup \{0\}$ with $a, b, c \in \mathbb{Z}_{\ge 0}$, $b \ge 1$, and assume $S \ne \mathbb{N}$.

**Degenerate parameter cases:**
1. **$a = 0$:** $T(0, b, c) = \{x \in \mathbb{Z} : 0 \le x - c\} = [c, \infty)$, so $S = \{0\} \cup [c, \infty)$ is ordinary (with $c \ge 2$ since $S \ne \mathbb{N}$), hence proportionally modular by Lemma 1 and the remark above.
2. **$a = 1$:** Writing $x = tb + r$ with $0 \le r < b$, the inequality $r \le tb + r - c$ holds iff $tb \ge c$, i.e., $t \ge \lceil c/b \rceil$. Hence $S = \{0\} \cup [\lceil c/b \rceil b, \infty)$ is ordinary, hence proportionally modular.
3. **$c = 0$:** $T(a, b, 0) = \{x \in \mathbb{N} : ax \bmod b \le x\} = S(a, b, 1)$, which is already proportionally modular (and $a \bmod b > 1$ since $S \ne \mathbb{N}$, so $0 < 1 < a \bmod b < b$).

**Main case ($a \ge 2$, $b \ge 1$, $c \ge 1$, $S \ne \mathbb{N}$):**

Let $G := \mathbb{N} \setminus S$ be the finite nonempty set of gaps of $S$ (every $h \in G$ satisfies $h \ge 1$), and let $\{g_1, \dots, g_t\}$ be the finite nonempty minimal generating set of $S$ (with each $g_i \ge 2$). We construct, for each gap $h \in G$, a proportionally modular numerical semigroup $S_h$ such that $S \subseteq S_h$ and $h \notin S_h$. Then
$$S = \bigcap_{h \in G} S_h$$
is a finite intersection of proportionally modular numerical semigroups.

Fix any $h \in G$. Then $ah \bmod b > h - c$. Write $ah = qb + r$ with $q \in \mathbb{Z}_{\ge 0}$ and $0 \le r \le b - 1$, so $r > h - c$.

- **Subcase 1: $q = 0$.**
  Then $ah = r < b$. We claim $h < e := \min\{g_1, \dots, g_t\}$. Suppose for contradiction that some $x \in T(a, b, c)$ satisfies $1 \le x \le h$. Write $ax = kb + r_x$ with $k \in \mathbb{Z}_{\ge 0}$ and $0 \le r_x \le x - c$. Since $a \ge 2$, $x \ge 1$, and $c \ge 1$, we have $r_x < x < ax$, so $kb = ax - r_x > 0$ and thus $k \ge 1$. Hence $b \le kb \le ax \le ah < b$, a contradiction. Therefore $h < e$ (with $e \ge 2$), and by Lemma 1 and the remark, $S_h := S([e, 2e - 1]) = \{0\} \cup [e, \infty)$ is proportionally modular with $S \subseteq S_h$ and $h \notin S_h$.

- **Subcase 2: $q \ge 1$.**
  Consider the open rational interval $J_h := \left(\frac{h}{q + 1},\, \frac{h}{q}\right) \subset \mathbb{R}_{>0}$. We show that for every minimal generator $g \in \{g_1, \dots, g_t\}$, there exists an integer $k_g \ge 1$ such that $\frac{g}{k_g} \in J_h$. Since $g \in S$ and $h \notin S$, we have $g \ne h$.

  - *If $g < h$:* Write $ag = k_g b + r_g$ with $k_g = \lfloor ag/b \rfloor \in \mathbb{Z}_{\ge 0}$ and $0 \le r_g \le g - c$ (since $g \in T(a, b, c)$).
    1. **Positivity ($k_g \ge 1$):** Since $a \ge 2$, $g \ge 1$, and $c \ge 1$, we have $r_g \le g - c < g < ag$, so $k_g b = ag - r_g > 0$, hence $k_g \ge 1$.
    2. **Bound ($k_g \le q$):** Since $g < h$ and $a > 0$, we have $k_g b \le ag < ah = qb + r < (q + 1)b$, so $k_g < q + 1$, hence $k_g \le q$.
    3. **Lower bound ($\frac{h}{q + 1} < \frac{g}{k_g}$):** From $ah < (q + 1)b$ and $k_g b \le ag$, dividing by $a > 0$ yields
       $$\frac{h}{q + 1} < \frac{b}{a} \le \frac{g}{k_g}.$$
    4. **Upper bound ($\frac{g}{k_g} < \frac{h}{q}$):** Rewriting $ag - k_g b = r_g \le g - c$ gives $(a - 1)g \le k_g b - c$, while $ah - qb = r > h - c$ gives $(a - 1)h > qb - c$. Since $1 \le k_g \le q$, $c \ge 1$, and $a - 1 \ge 1$,
       $$\frac{g}{k_g} \le \frac{k_g b - c}{k_g(a - 1)} = \frac{b - c/k_g}{a - 1} \le \frac{b - c/q}{a - 1} = \frac{qb - c}{q(a - 1)} < \frac{(a - 1)h}{q(a - 1)} = \frac{h}{q}.$$
    Thus $\frac{g}{k_g} \in J_h$.

  - *If $g > h$:* Set $k_g := \lfloor qg/h \rfloor + 1 \in \mathbb{Z}_{\ge 1}$. Since $g/h > 1$,
    $$q \frac{g}{h} < k_g \le q \frac{g}{h} + 1 < (q + 1)\frac{g}{h},$$
    which rearranges to $\frac{h}{q + 1} < \frac{g}{k_g} < \frac{h}{q}$, so $\frac{g}{k_g} \in J_h$.

  Now define the rational endpoints
  $$u_h := \frac{1}{2}\left(\frac{h}{q + 1} + \min_{1 \le i \le t} \frac{g_i}{k_{g_i}}\right), \qquad v_h := \frac{1}{2}\left(\max_{1 \le i \le t} \frac{g_i}{k_{g_i}} + \frac{h}{q}\right).$$
  Then $u_h, v_h \in \mathbb{Q}$ satisfy $0 < \frac{h}{q+1} < u_h < \frac{g_i}{k_{g_i}} < v_h < \frac{h}{q}$ for every $i = 1, \dots, t$. Set $S_h := S([u_h, v_h])$.
  - For every $i$, $g_i \in k_{g_i}[u_h, v_h] \subseteq S_h$. Since $S_h$ is a proportionally modular numerical semigroup by Lemma 1 (in particular closed under addition and containing $0$), we have $S = \langle g_1, \dots, g_t \rangle \subseteq S_h$.
  - Moreover, $h \notin S_h$: if $h \in k[u_h, v_h]$ for some integer $k \ge 1$, then $\frac{h}{q + 1} < u_h \le \frac{h}{k} \le v_h < \frac{h}{q}$, forcing $q < k < q + 1$, impossible for integers $k, q$.
  - By Lemma 1, $S_h = S(\alpha'_h, \beta_h, \gamma_h)$ with $0 < \gamma_h < \alpha'_h < \beta_h$.

Intersecting over all $h \in G$ gives $S = \bigcap_{h \in G} S_h$, proving that $S$ is a finite intersection of proportionally modular numerical semigroups and hence admits a Toms decomposition by Rosales–García-Sánchez (2008). $\square$

## Bonus Generalization: All Contracted Proportionally Modular Semigroups ($c \ge 1$)

For **any** nonnegative integers $a, b, c, d$ with $b \ge 1$ and $c \ge 1$, the **contracted proportionally modular** set $P(a, b, c, d) := \{x \in \mathbb{Z} : ax \bmod b \le cx - d\}$ satisfies $P(a, b, c, d) \subseteq \mathbb{N}$ and $S := P(a, b, c, d) \cup \{0\}$ is a numerical semigroup (conductor $\le \lceil (b - 1 + d)/c \rceil$).
- If $c \ge a$: for any $x \in P(a, b, c, d)$,
  $$(a(x + 1)) \bmod b \le (ax \bmod b) + a \le (cx - d) + a \le c(x + 1) - d,$$
  so $x + 1 \in P(a, b, c, d)$. By induction, $P(a, b, c, d) = [e, \infty)$ where $e := \min (P(a, b, c, d) \cap \mathbb{Z}_{\ge 1})$ (or $0 \in P(a,b,c,0)$ when $d=0$, where $1 \in P(a,b,c,0)$ since $a \bmod b \le a \le c$, giving $S = \mathbb{N}$), so $S = \{0\} \cup [e, \infty)$ is ordinary and hence proportionally modular (or $\mathbb{N}$ if $e \le 1$).
- If $d = 0$: $S = S(a, b, c)$ is already proportionally modular.
- If $1 \le c < a$ and $d \ge 1$: the exact same proof applies verbatim (replacing $a - 1$ by $a - c \ge 1$ and $c$ by $d \ge 1$):
  - For $q = 0$: $r_x \le cx - d < cx < ax \implies k \ge 1 \implies b \le ax \le ah < b$, impossible.
  - For $q \ge 1$ and $g < h$: $k_g \ge 1$, $k_g \le q$, $\frac{h}{q+1} < \frac{b}{a} \le \frac{g}{k_g}$, and
    $$\frac{g}{k_g} \le \frac{b - d/k_g}{a - c} \le \frac{b - d/q}{a - c} = \frac{qb - d}{q(a - c)} < \frac{(a - c)h}{q(a - c)} = \frac{h}{q}.$$
  Hence $S = \bigcap_{h \in G} S_h$ is a finite intersection of proportionally modular numerical semigroups (and thus admits a Toms decomposition) for **all** $a, b, c, d \in \mathbb{Z}_{\ge 0}$ with $b, c \ge 1$.

## Verification

```bash
.venv/bin/python -B -W error -u targets/rosales-urbano-blanco-2007-contracted-modular-toms/verify.py
```

Pure Python stdlib (`fractions.Fraction`), zero floating point. Verifies Lemma 1, all degenerate and main cases across $b \in [1, 16]$, $a, c \in [0, 2b + 2]$ (plus larger spot checks up to $b = 101, c = 300$), exact normalized parameters $0 < \gamma < \alpha' < \beta$, exact equality $S = \bigcap_{h \in G} S(\alpha'_h, \beta_h, \gamma_h)$ on $[0, \mathrm{cond} + e]$, bonus $P(a, b, c, d)$ (including $c \ge a$ and $1 \le c < a$), and negative control $\langle 4, 6, 9 \rangle$ (non-Toms at $h = 11$).
