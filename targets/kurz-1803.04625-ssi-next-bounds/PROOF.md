# Proof of Kurz's Next Two Shapley–Shubik Upper Bounds (`arXiv:1803.04625v2`, §4)

## Statement (Verbatim, `arXiv:1803.04625v2`, §4, L433–437)
> "Of course we may ask for upper bounds for $p_i(v)$, where $p_i(v)<\alpha_p(n)$, and so on. For the Shapley-Shubik index and $n\ge 3$ we conjecture that the next two upper bounds are given by $\frac{n-2}{n-1}=\frac{n-1}{n}-\frac{1}{n(n-1)}$ and $\frac{n^2-2n-1}{n(n-1)}=\frac{n-1}{n}-\frac{2}{n(n-1)}$."

*(Definitions from §2: $N = \{1,\dots,n\}$; a simple game is a surjective monotone map $v: 2^N \to \{0,1\}$, so $v(\emptyset)=0$ and $v(N)=1$; a weighted game $[q; w_1,\dots,w_n]$ has $w_i \in \mathbb{R}_{\ge 0}$, $q \in \mathbb{R}_{>0}$ [null players allowed]; $\operatorname{SSI}_i(v) = \sum_{S\subseteq N\setminus\{i\}} \frac{|S|!(n-1-|S|)!}{n!}(v(S\cup\{i\})-v(S))$; and $\alpha_{\mathrm{SSI}}(n) = \frac{n-1}{n}$ by Theorem 1 of the paper.)*

## Theorem
For every integer $n \ge 3$, let $\mathcal{V}_n := \{\operatorname{SSI}_i(v) : v \text{ is a simple game on } N,\; i \in N\}$. Then the three largest elements of $\mathcal{V}_n \setminus \{1\}$ are strictly ordered and given by
$$\frac{n-1}{n} \;>\; \frac{n-2}{n-1} \;>\; \frac{n^2 - 2n - 1}{n(n-1)},$$
and all three values are attained by **proper weighted** games on $n$ players. That is:
1. If $\operatorname{SSI}_i(v) < \frac{n-1}{n}$, then $\operatorname{SSI}_i(v) \le \frac{n-2}{n-1}$, with equality attained.
2. If $\operatorname{SSI}_i(v) < \frac{n-2}{n-1}$, then $\operatorname{SSI}_i(v) \le \frac{n^2-2n-1}{n(n-1)}$, with equality attained.

## Proof
Fix $n \ge 3$, a simple game $v$ on $N = \{1,\dots,n\}$, and a player $i \in N$ with $\operatorname{SSI}_i(v) < 1$. Without loss of generality assume $i = 1$.

### Step 1: Duality reduction to $v(\{1\}) = 0$
By Lemma 1 of the paper, since $1$ is not a dictator, either $v(\{1\}) = 0$ or $v(N\setminus\{1\}) = 1$. Define the dual game $v^*(S) := 1 - v(N\setminus S)$. Then $v^*(\emptyset) = 1 - v(N) = 0$, $v^*(N) = 1 - v(\emptyset) = 1$, and $v^*$ is monotone, so $v^*$ is a simple game. Under the bijection $S \mapsto T := (N\setminus\{1\}) \setminus S$ on subsets of $N\setminus\{1\}$, we have $|T| = n - 1 - |S|$ and
$$v^*(S\cup\{1\}) - v^*(S) = v(T\cup\{1\}) - v(T),$$
so $\operatorname{SSI}_1(v^*) = \operatorname{SSI}_1(v)$. Moreover, if $v(N\setminus\{1\}) = 1$, then $v^*(\{1\}) = 1 - v(N\setminus\{1\}) = 0$. Hence, replacing $v$ by $v^*$ if necessary, we may assume $v(\{1\}) = 0$.

### Step 2: Non-swing decomposition
For each $s \in \{0, 1, \dots, n-1\}$, let
$$m_s := \bigl|\{S \subseteq N\setminus\{1\} : |S| = s \text{ and } v(S\cup\{1\}) - v(S) = 0\}\bigr| \in \Bigl\{0, \dots, \binom{n-1}{s}\Bigr\}.$$
Since $\sum_{s=0}^{n-1} \binom{n-1}{s} \frac{s!(n-1-s)!}{n!} = \sum_{s=0}^{n-1} \frac{1}{n} = 1$ and $\frac{s!(n-1-s)!}{n!} = \frac{1}{n\binom{n-1}{s}}$, we have
$$1 - \operatorname{SSI}_1(v) = \sum_{s=0}^{n-1} \frac{m_s}{n\binom{n-1}{s}}.$$
Since $v(\emptyset) = 0 = v(\{1\})$, we have $m_0 = 1$, so
$$1 - \operatorname{SSI}_1(v) = \frac{1}{n} + \sum_{s=1}^{n-1} \frac{m_s}{n\binom{n-1}{s}}.$$

### Step 3: Upper bounds
We distinguish two cases:

- **Case 1: $m_s = 0$ for all $s \in \{2, \dots, n-1\}$.**
  Then $1 - \operatorname{SSI}_1(v) = \frac{1}{n} + \frac{m_1}{n(n-1)}$ with $m_1 \in \{0, 1, \dots, n-1\}$.
  - $m_1 = 0$ gives $\operatorname{SSI}_1(v) = \frac{n-1}{n}$;
  - $m_1 = 1$ gives $\operatorname{SSI}_1(v) = \frac{n-1}{n} - \frac{1}{n(n-1)} = \frac{(n-1)^2 - 1}{n(n-1)} = \frac{n-2}{n-1}$;
  - $m_1 = 2$ gives $\operatorname{SSI}_1(v) = \frac{n-1}{n} - \frac{2}{n(n-1)} = \frac{(n-1)^2 - 2}{n(n-1)} = \frac{n^2 - 2n - 1}{n(n-1)}$;
  - $m_1 \ge 3$ gives $\operatorname{SSI}_1(v) \le \frac{n-1}{n} - \frac{3}{n(n-1)} < \frac{n^2 - 2n - 1}{n(n-1)}$.

- **Case 2: $m_s \ge 1$ for some $s \in \{2, \dots, n-1\}$.**
  Pick a subset $S \subseteq N\setminus\{1\}$ with $|S| = s \ge 2$ and $v(S\cup\{1\}) - v(S) = 0$. Since $v$ is monotone and binary, either $v(S) = 1$ or $v(S\cup\{1\}) = 0$:
  - **Subcase 2a: $v(S) = 1$.** By monotonicity, $v(N\setminus\{1\}) = 1 = v(N)$, so $m_{n-1} = 1$. Therefore,
    $$1 - \operatorname{SSI}_1(v) \ge \frac{1}{n} + \frac{1}{n} = \frac{2}{n} = \frac{1}{n} + \frac{n-1}{n(n-1)} \ge \frac{1}{n} + \frac{2}{n(n-1)},$$
    since $n - 1 \ge 2$ for all $n \ge 3$ (with strict inequality for $n \ge 4$, and equality at $n = 3$ where $\frac{n^2-2n-1}{n(n-1)} = \frac{1}{3}$). Hence $\operatorname{SSI}_1(v) \le \frac{n^2-2n-1}{n(n-1)}$.
  - **Subcase 2b: $v(S\cup\{1\}) = 0$.** (This requires $s \le n - 2$, since $v(N) = 1$.) By monotonicity, for every $j \in S$ we have $v(\{1, j\}) = 0 = v(\{j\})$, so $m_1 \ge |S| = s \ge 2$. Since also $m_s \ge 1$,
    $$1 - \operatorname{SSI}_1(v) \ge \frac{1}{n} + \frac{m_1}{n(n-1)} + \frac{m_s}{n\binom{n-1}{s}} \ge \frac{1}{n} + \frac{2}{n(n-1)} + \frac{1}{n\binom{n-1}{s}} > \frac{1}{n} + \frac{2}{n(n-1)}.$$
    Hence $\operatorname{SSI}_1(v) < \frac{n^2-2n-1}{n(n-1)}$.

Combining Cases 1 and 2, every simple game $v$ on $n \ge 3$ players satisfies:
$$\operatorname{SSI}_i(v) \in \Bigl\{1,\; \frac{n-1}{n},\; \frac{n-2}{n-1}\Bigr\} \quad\text{or}\quad \operatorname{SSI}_i(v) \le \frac{n^2 - 2n - 1}{n(n-1)}.$$
Notice $\frac{n-1}{n} > \frac{n-2}{n-1} > \frac{n^2-2n-1}{n(n-1)} > 0$ for all $n \ge 3$ (since $n^2-2n-1 = (n-1)^2 - 2 \ge 2 > 0$).

### Step 4: Tightness (explicit proper weighted games for all $n \ge 3$)
All three bounds are attained by proper weighted games on $n \ge 3$ players:
1. **$\frac{n-1}{n}$:** $v_1^{(n)} = [n; n-1, 1^{n-1}]$ (total weight $2n-2 < 2n$, proper; dual of $[n-1; n-1, 1^{n-1}]$ from Lemma 2). Player $1$ has $m_0 = 1$ and $m_s = 0$ for all $s \ge 1$ (since $w(\{1\}) = n-1 < n$, $w(N\setminus\{1\}) = n-1 < n$, and $w(S\cup\{1\}) \ge n$ for all nonempty $S \subseteq N\setminus\{1\}$). Thus $\operatorname{SSI}_1(v_1^{(n)}) = \frac{n-1}{n}$.
2. **$\frac{n-2}{n-1}$:** $v_2^{(n)} = [2n+1; 2n, 0, 1^{n-2}]$ (total weight $3n-2 < 4n+2 = 2q$, proper; player $2$ is a null player). For $S \subseteq N\setminus\{1\}$: $w(S) \le n-2 < 2n+1$ always, while $w(S\cup\{1\}) \ge 2n+1 \iff S \cap \{3,\dots,n\} \neq \emptyset$. Hence $S$ fails to swing for player $1$ iff $S \in \{\emptyset, \{2\}\}$, giving $m_0 = m_1 = 1$ and $m_s = 0$ for all $s \ge 2$. Thus $\operatorname{SSI}_1(v_2^{(n)}) = \frac{n-2}{n-1}$.
3. **$\frac{n^2-2n-1}{n(n-1)}$:**
   - For $n = 3$: $v_3^{(3)} = [3; 1, 1, 1]$ (total weight $3 < 6 = 2q$, proper; also $[2; 1, 1, 1]$), giving $\operatorname{SSI}_1(v_3^{(3)}) = \frac{1}{3} = \frac{3^2-6-1}{3\cdot 2}$.
   - For $n \ge 4$: $v_3^{(n)} = [2n+1; 2n-1, 1, 1, 2^{n-3}]$ (total weight $4n-5 < 4n+2 = 2q$, proper, **zero null players**). For $S \subseteq N\setminus\{1\}$: $w(S) \le 2 + 2(n-3) = 2n-4 < 2n+1$ always, while $w(S\cup\{1\}) \ge 2n+1 \iff w(S) \ge 2 \iff S \notin \{\emptyset, \{2\}, \{3\}\}$. Hence $m_0 = 1$, $m_1 = 2$, and $m_s = 0$ for all $s \ge 2$. Thus $\operatorname{SSI}_1(v_3^{(n)}) = \frac{n^2-2n-1}{n(n-1)}$. $\square$

*(Remark: As noted in the proof, attaining $\frac{n-2}{n-1}$ forces player $2$ [up to relabeling, or its dual] to be a null player, because $m_0=m_1=1$ and $m_s=0$ for $s\ge 2$ implies $v(S\cup\{2\}) = v(S)$ for all $S\subseteq N\setminus\{2\}$.)*

## Verification
Run `.venv/bin/python -B -W error -u targets/kurz-1803.04625-ssi-next-bounds/verify.py`.
