# Proof of Kurz's Public Good Index Conjecture (`arXiv:1405.0823v1`, §3)

## Statement (Verbatim, `arXiv:1405.0823v1`, §3, p. 4)
> **Research question 4.** For which power indices do constants $\alpha,\beta,c\in\mathbb{R}_{>0}$ exist, such that
> $$\left\Vert P([q;w_1,\dots,w_n])-(w_1,\dots,w_n)\right\Vert_1\le \frac{c\cdot\Delta^\alpha}{\min(q,1-q)^\beta}$$
> holds for all $n\in \mathbb{N}$, $q\in(0,1)$, $w\in\mathbb{R}_{\ge 0}$ with $\Vert w\Vert_1=1$ and $\Delta=\max_{1\le i\le n}w_i$?
>
> **Conjecture.** The answer to research question 4 is negative for the Public Good Index.

## Definitions
- For a weighted majority game $v = [q; w_1, \dots, w_n]$ on $N = \{1, \dots, n\}$ (with $w_i \ge 0$, $\sum_{i=1}^n w_i = 1$, $q \in (0, 1)$), a coalition $S \subseteq N$ is *winning* iff $\sum_{i \in S} w_i \ge q$ (and *losing* otherwise).
- A coalition $S \subseteq N$ is *minimal winning* ($S \in \mathcal{M}(v)$) iff $S$ is winning and every proper subset $T \subsetneq S$ is losing (equivalently, removing any single $i \in S$ yields a losing coalition).
- The (normalized) **Public Good Index** (Holler 1982; Holler–Packel 1983; Kurz `arXiv:1812.05808v2`, §2) is given by
  $$\operatorname{PGI}_i(v) := \frac{c_i(v)}{\sum_{j \in N} c_j(v)}, \qquad \text{where } c_i(v) := \bigl|\{S \in \mathcal{M}(v) : i \in S\}\bigr|.$$

## Theorem
For every integer $k \ge 1$, there exists a normalized weighted majority game $v^{(k)} = [q; w^{(k)}]$ on $n = 8k$ voters with strictly positive weights, quota $q = \tfrac{1}{2}$, and $\Delta = \max_i w^{(k)}_i = \tfrac{1}{6k}$ such that
$$\operatorname{PGI}_i(v^{(k)}) = \frac{1}{8k} \quad \text{for every } i \in \{1, \dots, 8k\},$$
and consequently
$$\left\Vert \operatorname{PGI}(v^{(k)}) - w^{(k)} \right\Vert_1 = \frac{1}{3}.$$
In particular, no constants $\alpha, \beta, c \in \mathbb{R}_{>0}$ satisfy $\|\operatorname{PGI}([q;w]) - w\|_1 \le c\,\Delta^\alpha / \min(q,1-q)^\beta$ for all normalized weighted majority games.

## Proof
Fix any integer $k \ge 1$, and set $m := 4k$ and $n := 2m = 8k$. Partition $N = \{1, \dots, 8k\}$ into $A := \{1, \dots, 4k\}$ and $B := \{4k+1, \dots, 8k\}$. Define the normalized weight vector $w^{(k)} \in \mathbb{R}_{>0}^{8k}$ and quota $q$ by
$$w^{(k)}_i := \begin{cases} \dfrac{2}{12k} = \dfrac{1}{6k} & \text{if } i \in A, \\[8pt] \dfrac{1}{12k} & \text{if } i \in B, \end{cases} \qquad q := \frac{1}{2} = \frac{6k}{12k}.$$
Then:
1. $w^{(k)}_i > 0$ for all $i \in N$;
2. $\|w^{(k)}\|_1 = 4k \cdot \frac{2}{12k} + 4k \cdot \frac{1}{12k} = \frac{8k + 4k}{12k} = 1$;
3. $\Delta = \max_{i \in N} w^{(k)}_i = \frac{1}{6k}$;
4. $q = \frac{1}{2} \in (0, 1)$, so $\min(q, 1-q) = \frac{1}{2}$.

Let $v^{(k)} := [q; w^{(k)}]$. For any coalition $S \subseteq N$, let $a(S) := |S \cap A| \in \{0, \dots, 4k\}$ and $b(S) := |S \cap B| \in \{0, \dots, 4k\}$, so its scaled weight is $12k \cdot w^{(k)}(S) = 2a(S) + b(S)$, and $S$ is winning iff $2a(S) + b(S) \ge 6k$.

### Step 1: Characterization of minimal winning coalitions
We claim that
$$S \in \mathcal{M}(v^{(k)}) \iff 2a(S) + b(S) = 6k.$$
- If $2a(S) + b(S) < 6k$, then $S$ is losing, so $S \notin \mathcal{M}(v^{(k)})$.
- If $2a(S) + b(S) = 6k$, then $S$ is winning, and removing any $i \in S$ decreases $2a(S) + b(S)$ by $1$ or $2$ (to $6k-1$ or $6k-2 < 6k$), yielding a losing coalition. Thus $S \in \mathcal{M}(v^{(k)})$.
- If $2a(S) + b(S) \ge 6k + 2$, then $S$ is non-empty and removing any $i \in S$ decreases $2a(S) + b(S)$ by at most $2$, leaving scaled weight $\ge 6k$ (still winning). Thus $S \notin \mathcal{M}(v^{(k)})$.
- If $2a(S) + b(S) = 6k + 1$, then $b(S) = 6k + 1 - 2a(S)$ is odd, so $b(S) \ge 1$. Hence $S \cap B \neq \emptyset$; picking any $j \in S \cap B$, the proper subset $S \setminus \{j\}$ has scaled weight $6k$ (still winning). Thus $S \notin \mathcal{M}(v^{(k)})$.

### Step 2: Exact evaluation of $\operatorname{PGI}(v^{(k)})$
Consider the complement map $S \mapsto N \setminus S$. For every $S \subseteq N$,
$$2a(N \setminus S) + b(N \setminus S) = 2(4k - a(S)) + (4k - b(S)) = 12k - (2a(S) + b(S)).$$
By Step 1, $S \in \mathcal{M}(v^{(k)}) \iff N \setminus S \in \mathcal{M}(v^{(k)})$, so complementation is a bijection (involution) on $\mathcal{M}(v^{(k)})$.

Let $M := |\mathcal{M}(v^{(k)})|$. Note $M \ge 1$ because any coalition $S$ with $a(S) = b(S) = 2k$ satisfies $2a(S) + b(S) = 6k$ (indeed, $M = \sum_{a=k}^{3k} \binom{4k}{a}\binom{4k}{6k-2a} \ge \binom{4k}{2k}^2 \ge 1$). For every voter $i \in N$, the complement involution pairs each $S \in \mathcal{M}(v^{(k)})$ containing $i$ bijectively with $N \setminus S \in \mathcal{M}(v^{(k)})$ not containing $i$! Therefore:
$$c_i(v^{(k)}) = \frac{M}{2} \qquad \text{for every } i \in N.$$
*(Even simpler — we didn't even need symmetry within $A$ and $B$!)*

Consequently, $\sum_{j \in N} c_j(v^{(k)}) = 8k \cdot \frac{M}{2} = 4kM > 0$, and
$$\operatorname{PGI}_i(v^{(k)}) = \frac{M/2}{4kM} = \frac{1}{8k} \qquad \text{for every } i \in N.$$

### Step 3: Lower bound on $\|\operatorname{PGI}(v^{(k)}) - w^{(k)}\|_1$
Computing the $\ell_1$-distance directly:
$$\left\Vert \operatorname{PGI}(v^{(k)}) - w^{(k)} \right\Vert_1 = \sum_{i \in A} \left|\frac{1}{8k} - \frac{1}{6k}\right| + \sum_{i \in B} \left|\frac{1}{8k} - \frac{1}{12k}\right| = 4k \cdot \frac{1}{24k} + 4k \cdot \frac{1}{24k} = \frac{1}{6} + \frac{1}{6} = \frac{1}{3}.$$

### Step 4: Contradiction
Suppose for contradiction that there exist constants $\alpha, \beta, c \in \mathbb{R}_{>0}$ such that
$$\left\Vert \operatorname{PGI}([q; w]) - w \right\Vert_1 \le \frac{c \cdot \Delta^\alpha}{\min(q, 1-q)^\beta}$$
for all normalized weighted majority games. Applying this inequality to $v^{(k)}$ gives
$$\frac{1}{3} \le \frac{c \cdot (6k)^{-\alpha}}{(1/2)^\beta} = \frac{c \cdot 2^\beta}{(6k)^\alpha} \qquad \text{for all } k \ge 1.$$
Since $\alpha > 0$, the right-hand side tends to $0$ as $k \to \infty$ (specifically, taking any integer $k > \frac{1}{6}\bigl(3c \cdot 2^\beta\bigr)^{1/\alpha}$ yields $\frac{c \cdot 2^\beta}{(6k)^\alpha} < \frac{1}{3}$), a contradiction. Hence the answer to Research question 4 is negative for the Public Good Index. $\square$

### Remarks
1. **Strict quota convention ($w(S) > q$):** If winning coalitions are instead defined by strict inequality $w(S) > q$, taking $q_k := \frac{1}{2} - \frac{1}{24k} = \frac{6k - 1/2}{12k}$ yields the exact same simple game $v^{(k)}$ (since all coalition weights are integer multiples of $\frac{1}{12k}$), with $\min(q_k, 1-q_k) = \frac{1}{2} - \frac{1}{24k} \ge \frac{11}{24}$, so the same contradiction holds.
2. **Unnormalized Public Good Index:** If $\operatorname{PGI}^{\mathrm{unnorm}}_i(v) := c_i(v)/2^{n-1}$ is used instead, then $\operatorname{PGI}^{\mathrm{unnorm}}_i(v^{(k)}) = \frac{M/2}{2^{8k-1}} = \frac{M}{2^{8k}} = \Pr_{S\subseteq N}[2a(S)+b(S)=6k]$. Since $2a(S)+b(S)$ has mean $6k$ and variance $4(4k\cdot\frac{1}{4}) + 4k\cdot\frac{1}{4} = 5k$ for uniform $S\subseteq N$, the local CLT gives $M/2^{8k} \sim (10\pi k)^{-1/2}$ (so $\sum_i \operatorname{PGI}^{\mathrm{unnorm}}_i(v^{(k)}) = 8k M / 2^{8k} \sim 8\sqrt{k/(10\pi)} \to +\infty$), and by the triangle inequality $\|\operatorname{PGI}^{\mathrm{unnorm}}(v^{(k)}) - w^{(k)}\|_1 \ge 8k M / 2^{8k} - 1 \to +\infty$ as well.
3. **Proper, decisive, constant-sum version (Proposition below):** Kurz's Research question 4 does not impose properness ($v(S)+v(N\setminus S)\le 1$), but the exact same negative answer holds even if we restrict to *proper, decisive, constant-sum* weighted majority games (with no ties between $\ge q$ and $> q$).

## Proposition (Proper and Decisive Version)
For every integer $k \ge 1$, the normalized weighted majority game $u^{(k)} = \bigl[\frac{6k+1}{12k+1};\, (\frac{2}{12k+1})^{4k},\, (\frac{1}{12k+1})^{4k+1}\bigr]$ on $n = 8k+1$ voters is proper and decisive ($u^{(k)}(S) + u^{(k)}(N\setminus S) = 1$ for every $S \subseteq N$, and identical under $\ge q$ and $> q - \frac{1}{2(12k+1)}$), has $\Delta = \frac{2}{12k+1}$, $\min(q, 1-q) = \frac{6k}{12k+1} \ge \frac{6}{13}$, and satisfies
$$\left\Vert \operatorname{PGI}(u^{(k)}) - w \right\Vert_1 > \frac{2}{15}.$$
*(Numerically, $\|\operatorname{PGI}(u^{(k)}) - w\|_1$ rises from $0.3092$ at $k=1$ toward $\frac{1}{3}$.)*

### Proof
Partition $N = A \sqcup B$ with $|A| = 4k$, $|B| = 4k+1$. Scaled integer weights are $2$ on $A$ and $1$ on $B$ (sum $12k+1$), quota $6k+1$. Since $12k+1$ is odd, $w(S) \ge 6k+1 \iff w(N\setminus S) \le 6k$, so $u^{(k)}$ is proper and decisive.

For any coalition $S$ with $a = |S\cap A|$, $b = |S\cap B|$, we have $S \in \mathcal{M}(u^{(k)})$ iff either (i) $2a+b = 6k+1$ (necessarily $b \ge 1$, and deleting any voter drops the weight to $6k$ or $6k-1$), or (ii) $(a,b) = (3k+1, 0)$ (weight $6k+2$, and deleting any voter from $A$ drops the weight to $6k$). Indeed, if $2a+b = 6k+2$ with $b \ge 1$ then deleting a voter from $B$ leaves $6k+1$; if $2a+b \ge 6k+3$ then deleting any voter leaves $\ge 6k+1$.

Define the polynomial $P(x) := (1+x^2)^{4k-1}(1+x)^{4k} = \sum_{j=0}^{12k-2} p_j x^j$. It is palindromic of degree $12k-2$, so $p_{6k-2} = p_{6k}$ (and $p_{6k} \ge \binom{4k-1}{2k}\binom{4k}{2k} \ge 1$). Counting $S \setminus \{i\}$ for a fixed $i \in A$ and $S \setminus \{j\}$ for a fixed $j \in B$ yields
$$c_B = [x^{6k}]\bigl((1+x^2)P(x)\bigr) = p_{6k} + p_{6k-2} = 2p_{6k},$$
$$c_A = [x^{6k-1}]\bigl((1+x)P(x)\bigr) + \binom{4k-1}{3k} = p_{6k-1} + p_{6k-2} + \binom{4k-1}{3k} = p_{6k-1} + \frac{1}{2}c_B + \binom{4k-1}{3k}.$$
In $p_{6k-1} = \sum_{2a+b=6k-1} \binom{4k-1}{a}\binom{4k}{b}$ (over $0 \le a \le 4k-1$, $0 \le b \le 4k$), $b$ is odd, so either $1 \le b \le 2k-1$ or $2k+1 \le b \le 4k-1$:
- For $1 \le b \le 2k-1$, $\binom{4k}{b} = \frac{b+1}{4k-b}\binom{4k}{b+1} \le \frac{2k}{2k+1}\binom{4k}{b+1}$; since $2a + (b+1) = 6k$, summing over these terms yields at most $\frac{2k}{2k+1} p_{6k}$.
- For $2k+1 \le b \le 4k-1$, $\binom{4k}{b} = \frac{4k-b+1}{b}\binom{4k}{b-1} \le \frac{2k}{2k+1}\binom{4k}{b-1}$; since $2a + (b-1) = 6k-2$, summing over these terms yields at most $\frac{2k}{2k+1} p_{6k-2} = \frac{2k}{2k+1} p_{6k}$.

Adding the two halves gives $p_{6k-1} \le \frac{2k}{2k+1}(2p_{6k}) = \frac{2k}{2k+1} c_B$. Moreover, the single term $(a,b) = (3k-1, 2)$ in $p_{6k}$ satisfies
$$p_{6k} \ge \binom{4k-1}{3k-1}\binom{4k}{2} = 3 \cdot 2k(4k-1)\binom{4k-1}{3k} = 6k(4k-1)\binom{4k-1}{3k},$$
so $\binom{4k-1}{3k} \le \frac{1}{12k(4k-1)} c_B$. Since $12k(4k-1) - (2k+1) = 48k^2 - 14k - 1 = k(48k-14) - 1 \ge 33 > 0$ for all $k \ge 1$,
$$\frac{c_A}{c_B} \le \frac{1}{2} + \frac{2k}{2k+1} + \frac{1}{12k(4k-1)} = \frac{3}{2} - \left(\frac{1}{2k+1} - \frac{1}{12k(4k-1)}\right) < \frac{3}{2}.$$
Setting $r := c_A/c_B \in (0, 3/2)$, we obtain $\operatorname{PGI}_B = \frac{1}{4kr + 4k + 1} > \frac{1}{10k + 1}$, hence
$$\operatorname{PGI}_B - w_B > \frac{1}{10k+1} - \frac{1}{12k+1} = \frac{2k}{(10k+1)(12k+1)} > 0.$$
Since $\sum_{i\in A}(w_i - \operatorname{PGI}_i) = \sum_{j\in B}(\operatorname{PGI}_j - w_j)$,
$$\left\Vert \operatorname{PGI}(u^{(k)}) - w \right\Vert_1 = 2(4k+1)(\operatorname{PGI}_B - w_B) > \frac{4k(4k+1)}{(10k+1)(12k+1)} > \frac{2}{15},$$
as $15 \cdot 4k(4k+1) - 2(10k+1)(12k+1) = 16k - 2 \ge 14 > 0$ for all $k \ge 1$. $\square$

## Verification
Run `.venv/bin/python targets/kurz-1405.0823-pgi-explicit-bound/verify.py`.
