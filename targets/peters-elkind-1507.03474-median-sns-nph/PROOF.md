# Proof: `NP`-Hardness of `SNS`-Existence for Cardinal Median Hedonic Games

## 1. Model and Definitions
Fix a finite set of agents $N$ and a cardinal utility profile $(v_i : N \to \mathbb{Z})_{i \in N}$. Under the **cardinal Median hedonic game** rule on $S$ (Peters & Elkind, `arXiv:1507.03474v1`, `tex/6-Applications.tex` L153–158), for every coalition $S \subseteq N$ with $i \in S$, sort the multiset $\{v_i(j) : j \in S\}$ as $y_1 \le y_2 \le \cdots \le y_s$ ($s = |S|$), and define
$$
u_i(S) = \begin{cases}
y_{(s+1)/2} & \text{if } s \text{ is odd}, \\
(y_{s/2} + y_{s/2 + 1}) / 2 & \text{if } s \text{ is even}.
\end{cases}
$$
To keep all comparisons integer-valued, work with $2 u_i(S) \in \mathbb{Z}$.

A partition $\pi$ of $N$ is **strongly Nash stable (`SNS`)** if no coalition $H \subseteq N$ can reach a partition $\pi'$ (meaning for all $i, j \notin H$, $\pi(i) = \pi(j) \iff \pi'(i) = \pi'(j)$) such that $u_i(\pi'(i)) > u_i(\pi(i))$ for all $i \in H$ (`tex/2-Preliminaries.tex`).

Given a complete transitive order $\ge_i$ over $N$ with $F_i = \{j \neq i : j \ge_i i\}$ (friends) and $E_i = \{j \neq i : j <_i i\}$ (enemies), recall from `tex/3-PropertiesOfPreferences.tex`:
- **Consistent on pairs:** $\{i, j\} \succeq_i \{i, k\} \iff j \ge_i k$ for all $j, k \in F_i \cup \{i\}$.
- **$\{a, b\}$-toxic:** $|S \cap F_i| = a$ and $|S \cap E_i| \ge b$ implies $\{i\} \succeq_i S$ (weak inequality).
- **Weakly $\{a, b\}$-toxic:** $|S \cap F_i| = a$ and $|S \cap E_i| \ge b$ implies $\{i, j\} \succ_i S$ for all $j \in F_i$.

## 2. Main Theorem
**Theorem 1.** Deciding whether a cardinal Median hedonic game (on $S$ including $i$) admits an `SNS`-stable partition is **`NP`-hard**, even when restricted to:
1. non-negative ("social") integer weights $v_i(j) \in \{0, 1, 2, 3\}$ with $v_i(i) = 0$ (or strictly positive weights $\{1, 2, 3, 4\}$ with $v_i(i) = 1$), or
2. strictly self-separating integer weights $v_i(j) \in \{-1, 0, 1, 2, 3\}$ with $v_i(e) = -1 < v_i(i) = 0 < v_i(f)$ for all $e \in E_i, f \in F_i$.

Moreover, the problem lies in $\Sigma_2^p$ (guess a partition $\pi$ and check via a $\mathsf{coNP}$ oracle that no $H \subseteq N$ and reachable $\pi'$ strictly improve all members of $H$).

## 3. Proof

### Step 1: Sufficient toxicity conditions (`arXiv:1507.03474v1`, Theorem 1 & Appendix A)
In `tex/Appendix.tex` (Section A, lines 1–193), Peters & Elkind reduce `(3, B2)-SAT` (3-SAT where every variable occurs twice positively and twice negatively) in polynomial time to a mutual collection of orderings $(\ge_i)_{i \in N}$ with:
- $|F_i| \le 3$ for every $i \in N$ (and strictly fewer than $3$ distinct indifference classes among $F_i$, since $x_a : x_1 \sim \overline{x}_1 > x_a'$ and $x_b : x_2 \sim \overline{x}_2 > x_b'$ have only 2 ranks),
- mutual friendship ($j \in F_i \iff i \in F_j$),
- girth $6$ (no triangles, no $4$-cycles, no $5$-cycles).

By the exact proof in `tex/Appendix.tex` Section A (the $\langle \cdots \rangle$-bracketed `SNS` clauses), any game $G = \langle N, (\succeq_i)_{i \in N} \rangle$ realizing $(\ge_i)_{i \in N}$ that is:
1. **consistent on pairs**,
2. **$\{0, 1\}$-toxic**,
3. **$\{1, 1\}$-toxic**, and
4. **weakly $\{1, 1, 2, 2\}$-toxic**

satisfies: $\varphi$ is satisfiable $\iff$ $G$ admits an `SNS`-stable partition.

We briefly verify the exact `SNS` places in Appendix A where $\{1,1\}$-toxicity is invoked (and confirm no stronger property such as strict $\{1,1\}$-toxicity is used):
- In **Satisfiable $\Rightarrow$ Stable**, the constructed partition $\pi$ matches true literals with their clause player, matches $x_a, x_b$ with false occurrences, matches $x_a', x_a''$ and $x_b', x_b''$, and pairs up remaining clause players leaving at most one lonely player per clause (distance $\ge 5$ between any two lonely players).
  - *Lemma (`lemma:2-friends`):* If a matched deviator $i$ lands in $S$ with exactly $2$ friends, weak $\{2,2\}$-toxicity forces $|S| \in \{3, 4\}$. For $|S| = 3$ ($j$--$i$--$k$), one of $j, k$ (say $j$) must deviate; since $j$ has an enemy in $S$, weak $\{1,1\}$-toxicity forbids $j$ from being matched, so $j$ is lonely and by exact **$\{1,1\}$-toxicity** satisfies $u_j(\{j\}) \ge u_j(S)$, contradicting strict improvement for deviator $j$. For $|S| = 4$ ($j$--$i$--$k$ plus $\ell$), if $\ell$ has no friend in $S$ then $\{0,1\}$-toxicity prevents $\ell$ from deviating, forcing both $j, k$ to be lonely (impossible); otherwise $\ell$ is adjacent to exactly one of $j, k$ (say $k$), so $j, \ell$ are enemies and one (say $j$) deviates, cannot be matched by weak $\{1,1\}$-toxicity, so is lonely and not strictly improved by exact **$\{1,1\}$-toxicity**.
  - *Lemma (3 friends):* Uses only weak $\{1,1\}$-toxicity and weak $\{2,2\}$-toxicity together with the degree-3 structure (no triangle, girth 6) to show no matched deviator has $3$ friends in $S$.
  - *1 friend:* By weak $\{1,1\}$-toxicity, $S$ is a pair $\{i, k\}$; by consistency on pairs and case analysis on all agent types, no matched player can deviate.
  - *Lonely deviator $i$:* Since no matched player deviates, $S \in \pi'$ consists of lonely players (mutually enemies, distance $\ge 5$) and at most one matched pair $\{a, b\}$ (adjacent in the friendship graph). If no pair is present, $\{0,1\}$-toxicity prevents strict improvement for $i$. If a pair $\{a, b\}$ is present, triangle-freeness gives $|S \cap F_i| \le 1$ and $|S \cap E_i| \ge 1$; either $\{0,1\}$-toxicity (0 friends) or exact **$\{1,1\}$-toxicity** (1 friend) yields $u_i(S) \le u_i(\{i\})$, contradicting that $i$ strictly improves.
- In **Stable $\Rightarrow$ Satisfiable**, every `SNS`-stable partition is core-stable (a core-blocking coalition $S$ defines an `SNS`-deviation with $H = S$), and the Appendix A core proof uses only consistency on pairs, $\{0,1\}$-toxicity, and weakly $\{1,1, 2,2\}$-toxicity.

### Step 2: Realizing all four properties in cardinal Median games with constant integer weights
Fix any mutual collection $(\ge_i)_{i \in N}$ from Step 1 (so $|F_i| \le 3$ for every $i \in N$) and fix a base value $c \in \mathbb{Z}$ and enemy value $e \le c$ (take $(c, e) = (0, 0)$ for $\{0,1,2,3\}$-weights, $(c, e) = (1, 1)$ for strictly positive $\{1,2,3,4\}$-weights, or $(c, e) = (0, -1)$ for strictly self-separating $\{-1,0,1,2,3\}$-weights).

For each agent $i \in N$:
- Set $v_i(i) = c$.
- Set $v_i(j) = e$ for every enemy $j \in E_i$.
- Assign values in $\{c + 1, c + 2, c + 3\}$ to $F_i$ preserving $\ge_i$: if $f, g \in F_i$, then $v_i(f) > v_i(g) \iff f >_i g$ and $v_i(f) = v_i(g) \iff f \sim_i g$. Since $|F_i| \le 3$, three levels $\{c+1, c+2, c+3\}$ always suffice (and construction takes linear time in $|N|$).

Now check every required property for an arbitrary agent $i \in N$:
1. **Consistent on pairs.** For $j = i$, $u_i(\{i\}) = c$. For any $j \in F_i$, $v_i(j) \ge c + 1 > c$, so $u_i(\{i, j\}) = (c + v_i(j)) / 2 > c = u_i(\{i\})$. For $j, k \in F_i$, $u_i(\{i, j\}) \ge u_i(\{i, k\}) \iff (c + v_i(j))/2 \ge (c + v_i(k))/2 \iff v_i(j) \ge v_i(k) \iff j \ge_i k$.
2. **$\{a, a\}$-toxicity for all $a \ge 0$ (in particular $\{0,1\}$-, $\{1,1\}$-, and $\{2,2\}$-toxicity).** Let $S \ni i$ satisfy $|S \cap F_i| = a$ and $|S \cap E_i| = m \ge a$. Write $s = |S| = 1 + a + m$. In the sorted list $y_1 \le y_2 \le \cdots \le y_s$ of $\{v_i(j) : j \in S\}$, the first $m + 1$ entries are $\le c$ (namely $m$ copies of $e \le c$ and one copy of $v_i(i) = c$), and the last $a$ entries are $> c$. Since $m \ge a$:
   - If $s = 1 + a + m$ is odd, then $(s + 1)/2 = (2 + a + m)/2 = 1 + (a + m)/2 \le 1 + m$, because $a \le m$. Hence $y_{(s+1)/2} \le c$, so $u_i(S) \le c = u_i(\{i\})$.
   - If $s = 1 + a + m$ is even, then $a + m$ is odd; since $a \le m$ and $a \not\equiv m \pmod{2}$, we have $a \le m - 1$, hence $s/2 + 1 = (1 + a + m)/2 + 1 \le (2m)/2 + 1 = m + 1$. Thus both $y_{s/2} \le c$ and $y_{s/2 + 1} \le c$, so $u_i(S) = (y_{s/2} + y_{s/2 + 1})/2 \le c = u_i(\{i\})$.
   (For $a = 0, m \ge 1$, the exact same inequality holds with $m + 1 \ge 2$ and $0$ entries $> c$, giving $u_i(S) \le c$.)
3. **Weak $\{a, a\}$-toxicity for all $a \ge 1$ (in particular weak $\{1,1, 2,2\}$-toxicity).** For every $j \in F_i$, $u_i(\{i, j\}) = (c + v_i(j))/2 \ge c + 1/2 > c = u_i(\{i\}) \ge u_i(S)$.

Combining Step 1 and Step 2 proves that `SNS-EXISTENCE` is `NP`-hard for all three weight regimes (`{0,1,2,3}`, `{1,2,3,4}`, and `{-1,0,1,2,3}`). $\square$

## 4. Remarks on Scope
- For the variant using the median of $S \setminus \{i\}$, let $S = \{i, f, e\}$ with $v_i(f) = 1, v_i(e) = 0$: then $u_i(S) = 1/2 > 0 = u_i(\{i\})$, failing $\{1,1\}$-toxicity (and even with $v_i(e) = -1$ and $v_i(f) \ge 2$, $u_i(S) = (v_i(f) - 1)/2 > 0$, failing $\{1,1\}$-toxicity; only $v_i(f) = 1$ avoids this, which cannot strictly order $3$ friends). Thus Theorem 1 applies specifically to the primary cardinal Median definition on $S$ (including $i$) in `arXiv:1507.03474v1`.
- For the purely ordinal lower-median variant on $S$, $u_i(\{i, j\}) = v_i(i)$ for all $j \in F_i$, failing consistency on pairs.
- Exact `verify.py` confirms all toxicity conditions across all $a \in \{0,1,2,3\}$, $m \in \{0,\dots,10\}$ and all three weight regimes, plus checks the `SNS` reduction gadgets and `Satisfiable <=> SNS-stable` on a concrete `(3, B2)-SAT` clause/variable gadget using pure integer arithmetic (`2 * u_i(S)`).
