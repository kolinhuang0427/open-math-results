# Complete Realizability of $\mathbb{Q}_{\ge 1}$ as Critical Threshold Values of Two-Type, Single-Shift-Minimal Complete Simple Games

**Theorem.** For all positive integers $p \ge q \ge 1$, there exists a complete simple game $\chi$ with exactly two non-null equivalence classes of voters ($N_1 \succ N_2$) and a unique shift-minimal winning vector whose critical threshold value is $\mu(\chi) = \frac{p}{q}$.

This settles both questions posed in Section 7 of Freixas and Kurz, *"On $\alpha$-roughly weighted games"* (`arXiv:1112.2861v2`; *Int. J. Game Theory* **43**(3):659–692, 2014).

---

## 1. Definitions (Matching `arXiv:1112.2861v2`, Section 2)

A *simple game* on $N$ is a monotone function $\chi : 2^N \to \{0, 1\}$ with $\chi(\emptyset) = 0$ and $\chi(N) = 1$. Its *critical threshold value* $\mu(\chi)$ is the optimal value of the linear program:
$$\min \alpha \quad \text{subject to} \quad \alpha \ge 1,\;\; w_i \ge 0 \;\;(\forall i \in N),\;\; w(S) \ge 1 \;\;(\chi(S) = 1),\;\; w(T) \le \alpha \;\;(\chi(T) = 0)$$
(by Lemma 2 and Proposition 1 of `arXiv:1112.2861v2`, restricting to $w_i \ge 0$ is without loss of generality because any representation $w \in \mathbb{R}^N$ can be replaced by $w_i' = \max(w_i, 0)$ without decreasing $w(S)$ on winning coalitions or exceeding $\alpha$ on losing coalitions).

Isbell's desirability relation is $i \sqsupset j$ iff $\chi((S \setminus \{j\}) \cup \{i\}) \ge \chi(S)$ for all $j \in S \subseteq N \setminus \{i\}$. A simple game is *complete* if $\sqsupset$ is a total preorder. Writing the equivalence classes in strictly decreasing desirability order as $N_1 \succ \dots \succ N_t$ with $n_h := |N_h|$, a coalition $S$ is represented by its vector $\widetilde{a}(S) = (|S \cap N_1|, \dots, |S \cap N_t|)$. The shift preorder is $\widetilde{a} \preceq \widetilde{b}$ iff $\sum_{r=1}^k a_r \le \sum_{r=1}^k b_r$ for all $1 \le k \le t$. A winning vector $\widetilde{m}$ is *shift-minimal* if every vector $\widetilde{m}' \prec \widetilde{m}$ is losing. A voter $j \in N$ is *null* if $\chi(S \cup \{j\}) = \chi(S)$ for all $S \subseteq N \setminus \{j\}$.

---

## 2. Construction and Proof

Replace $p/q$ by its reduced form so that $p \ge q \ge 1$ and $\gcd(p, q) = 1$.

### Case 1: $p = q = 1$

Let $N = N_1 \sqcup N_2$ with $n_1 = 1$, $n_2 = 2$, and define $\chi(S) = 1 \iff |S \cap N_1| \ge 1 \text{ and } |S| \ge 2$ (equivalently, the weighted voting game $[3; 2, 1, 1]$).
- Clearly $\chi(\emptyset) = 0$, $\chi(N) = 1$, and $\chi$ is monotone.
- Voters within $N_2$ are symmetric. For $i \in N_1, j \in N_2$, swapping $j$ for $i$ preserves $|S|$ and increases $|S \cap N_1|$, so $i \sqsupset j$. Taking $S = \{i, j\}$ ($\chi(S) = 1$) and swapping $i$ for the other voter $j' \in N_2$ yields $\{j, j'\}$ ($\chi(\{j, j'\}) = 0$), so $j \not\sqsupset i$. Thus $N_1 \succ N_2$ are exactly two equivalence classes, and $\chi$ is complete.
- Neither class is null since $\chi(\{i\}) = 0 < 1 = \chi(\{i, j\})$.
- A vector $(a_1, a_2)$ is winning iff $a_1 \ge 1$ and $a_1 + a_2 \ge 2$, i.e., iff $(1, 1) \preceq (a_1, a_2)$. Hence $(1, 1)$ is the unique shift-minimal winning vector.
- Setting $w_i = \frac{2}{3}$ ($i \in N_1$) and $w_j = \frac{1}{3}$ ($j \in N_2$) gives $w(S) \ge 1$ for all winning $S$ and $w(T) \le \frac{2}{3} \le 1$ for all losing $T$ (namely $\emptyset, N_1, N_2$ and singletons of $N_2$). Since $\alpha \ge 1$ by definition, $\mu(\chi) = 1 = \frac{p}{q}$.

### Case 2: $p > q \ge 1$ with $\gcd(p, q) = 1$

Since $\gcd(q, p - q) = \gcd(q, p) = 1$, there exists a unique integer $s_1 \in \{1, \dots, q\}$ such that
$$-s_1(p - q) \equiv 1 \pmod q.$$
Define
$$s_2 := 1 + \frac{s_1(p - q) + 1}{q}.$$
Since $s_1 \ge 1$ and $p - q \ge 1$, the fraction $\frac{s_1(p - q) + 1}{q}$ is a positive integer, so $s_2 \in \mathbb{Z}$ and $s_2 \ge 2$. Note the fundamental identity:
$$q(s_2 - 1) - s_1(p - q) = 1 \iff q(s_1 + s_2 - 1) = p s_1 + 1. \tag{1}$$

Now define
$$n_1 := s_1 + s_2 - 1, \qquad n_2 := p s_2^2.$$
Observe that $s_1 \ge 1$, $s_2 \ge 2$, $n_1 = s_1 + s_2 - 1 \ge s_1 + 1 > s_1$, and $n_2 = p s_2^2 \ge 2 s_2^2 > s_2$ (as $p > q \ge 1$ implies $p \ge 2$). Let $N = N_1 \sqcup N_2$ with $|N_1| = n_1$ and $|N_2| = n_2$, and define $\chi : 2^N \to \{0, 1\}$ by
$$\chi(S) = 1 \iff |S \cap N_1| \ge s_1 \quad \text{and} \quad |S| \ge s_1 + s_2.$$

#### Step 1: $\chi$ is a complete simple game with two non-null types and one shift-minimal winning vector.

- **Simple game:** $\chi(\emptyset) = 0$ (since $0 < s_1$); $\chi(N) = 1$ (since $n_1 > s_1$ and $n_1 + n_2 > s_1 + s_2$); and $\chi$ is manifestly monotone since both $|S \cap N_1|$ and $|S|$ are monotone under inclusion.
- **Equivalence classes ($N_1 \succ N_2$) and completeness:** Permutations preserving $N_1$ and $N_2$ preserve $\chi$, so voters within $N_1$ are mutually equivalent under $\square$ and voters within $N_2$ are mutually equivalent under $\square$. For any $i \in N_1$, $j \in N_2$, and $j \in S \subseteq N \setminus \{i\}$, let $S' := (S \setminus \{j\}) \cup \{i\}$; then $|S'| = |S|$ and $|S' \cap N_1| = |S \cap N_1| + 1 > |S \cap N_1|$, so $\chi(S') \ge \chi(S)$. Thus $i \sqsupset j$. Conversely, since $n_1 \ge s_1$ and $n_2 > s_2$, pick $S \subseteq N$ with $|S \cap N_1| = s_1$ and $|S \cap N_2| = s_2$, choose $i \in S \cap N_1$ and $j \in N_2 \setminus S$, and set $S'' := (S \setminus \{i\}) \cup \{j\}$. Then $\chi(S) = 1$ while $|S'' \cap N_1| = s_1 - 1 < s_1$ so $\chi(S'') = 0$. Hence $j \not\sqsupset i$. Therefore $\sqsupset$ is a total preorder with exactly two equivalence classes $N_1 \succ N_2$, so $\chi$ is complete.
- **No null voters:** Since $n_1 \ge s_1$ and $n_2 \ge s_2$, pick $S_0 \subseteq N$ with $|S_0 \cap N_1| = s_1$ and $|S_0 \cap N_2| = s_2 - 1$, and pick $j \in N_2 \setminus S_0$. Then $\chi(S_0) = 0$ and $\chi(S_0 \cup \{j\}) = 1$, so $j$ is not null. Since $i \sqsupset j$ for all $i \in N_1$, no voter in $N$ is null.
- **Unique shift-minimal winning vector:** For any coalition $S$ with vector $(a_1, a_2) = (|S \cap N_1|, |S \cap N_2|)$, we have
  $$\chi(S) = 1 \iff (a_1 \ge s_1 \;\text{ and }\; a_1 + a_2 \ge s_1 + s_2) \iff (s_1, s_2) \preceq (a_1, a_2).$$
  Since $s_1 \le n_1$ and $s_2 \le n_2$, the vector $(s_1, s_2)$ is realized and is winning; every vector $\widetilde{m}' \prec (s_1, s_2)$ violates $(s_1, s_2) \preceq \widetilde{m}'$ and is therefore losing; and every winning vector $\widetilde{m} \neq (s_1, s_2)$ satisfies $(s_1, s_2) \prec \widetilde{m}$ and is therefore not shift-minimal. Hence $(s_1, s_2)$ is the unique shift-minimal winning vector.

#### Step 2: Upper bound $\mu(\chi) \le \frac{p}{q}$.

Define the weights
$$w_i := w_1 := \frac{p}{p s_1 + 1} \quad (\forall i \in N_1), \qquad w_j := w_2 := \frac{1}{s_2(p s_1 + 1)} \quad (\forall j \in N_2),$$
and set $\alpha := \frac{p}{q}$. Clearly $\alpha > 1$ and $w_1 > w_2 > 0$ (since $p s_2 \ge 4 > 1$). Let $S \subseteq N$ have vector $(a_1, a_2)$:
- **If $\chi(S) = 1$:** then $a_1 \ge s_1$ and $a_1 + a_2 \ge s_1 + s_2$. Using $w_1 - w_2 > 0$ and $w_2 > 0$,
  $$w(S) = a_1 w_1 + a_2 w_2 = (s_1 w_1 + s_2 w_2) + (a_1 - s_1)(w_1 - w_2) + (a_1 + a_2 - s_1 - s_2) w_2 \ge s_1 w_1 + s_2 w_2 = \frac{p s_1 + 1}{p s_1 + 1} = 1.$$
- **If $\chi(S) = 0$:** either $a_1 \le s_1 - 1$ or $a_1 + a_2 \le s_1 + s_2 - 1$.
  - If $a_1 \le s_1 - 1$, then since $a_2 \le n_2 = p s_2^2$ and by identity (1),
    $$w(S) \le (s_1 - 1) w_1 + n_2 w_2 = \frac{p(s_1 - 1) + p s_2}{p s_1 + 1} = \frac{p(s_1 + s_2 - 1)}{p s_1 + 1} = \frac{p}{q}.$$
  - If $a_1 + a_2 \le s_1 + s_2 - 1$, then since $w_1 > w_2 > 0$ and by identity (1),
    $$w(S) = a_1 w_1 + a_2 w_2 \le (a_1 + a_2) w_1 \le (s_1 + s_2 - 1) w_1 = \frac{p(s_1 + s_2 - 1)}{p s_1 + 1} = \frac{p}{q}.$$

Thus $(w, \frac{p}{q})$ is feasible for the LP, proving $\mu(\chi) \le \frac{p}{q}$.

#### Step 3: Lower bound $\mu(\chi) \ge \frac{p}{q}$.

Let $(w, \alpha)$ be any feasible solution to the LP (with $w_i \ge 0$ for all $i \in N$). Set the class averages
$$\overline{w}_1 := \frac{1}{n_1} \sum_{i \in N_1} w_i, \qquad \overline{w}_2 := \frac{1}{n_2} \sum_{j \in N_2} w_j.$$
Consider three non-empty families of coalitions:
1. $\mathcal{F}_W := \{S \subseteq N : |S \cap N_1| = s_1,\; |S \cap N_2| = s_2\}$ (size $\binom{n_1}{s_1}\binom{n_2}{s_2} \ge 1$). Every $S \in \mathcal{F}_W$ is winning, so $w(S) \ge 1$. Each $i \in N_1$ lies in a $\frac{s_1}{n_1}$-fraction of $\mathcal{F}_W$ and each $j \in N_2$ lies in a $\frac{s_2}{n_2}$-fraction of $\mathcal{F}_W$. Averaging $w(S) \ge 1$ over $\mathcal{F}_W$ gives
   $$s_1 \overline{w}_1 + s_2 \overline{w}_2 \ge 1. \tag{2}$$
2. $\mathcal{F}_{L_1} := \{T \subseteq N : |T \cap N_1| = s_1 - 1,\; |T \cap N_2| = n_2\}$ (size $\binom{n_1}{s_1 - 1} \ge 1$, since $0 \le s_1 - 1 < n_1$). Every $T \in \mathcal{F}_{L_1}$ is losing (as $s_1 - 1 < s_1$), so $w(T) \le \alpha$. Each $i \in N_1$ lies in a $\frac{s_1 - 1}{n_1}$-fraction of $\mathcal{F}_{L_1}$ and every $j \in N_2$ lies in every $T \in \mathcal{F}_{L_1}$. Averaging $w(T) \le \alpha$ over $\mathcal{F}_{L_1}$ gives
   $$(s_1 - 1) \overline{w}_1 + n_2 \overline{w}_2 \le \alpha. \tag{3}$$
3. $T_2 := N_1$ (vector $(n_1, 0) = (s_1 + s_2 - 1, 0)$). Since $|T_2| = s_1 + s_2 - 1 < s_1 + s_2$, $T_2$ is losing, so $w(T_2) \le \alpha$, i.e.,
   $$n_1 \overline{w}_1 \le \alpha. \tag{4}$$

Define
$$v_1 := \frac{1}{q s_2}, \qquad v_2 := 1 - \frac{1}{q s_2}.$$
Since $q \ge 1$ and $s_2 \ge 2$, we have $v_1 > 0$, $v_2 > 0$, and $v_1 + v_2 = 1$. Multiplying (3) by $v_1$ and (4) by $v_2$ and adding gives:
- Coefficient of $\overline{w}_2$: $v_1 n_2 = \frac{1}{q s_2} \cdot p s_2^2 = \frac{p}{q} s_2$.
- Coefficient of $\overline{w}_1$:
  $$v_1 (s_1 - 1) + v_2 n_1 = n_1 - v_1(n_1 - s_1 + 1) = (s_1 + s_2 - 1) - \frac{s_2}{q s_2} = \frac{q(s_1 + s_2 - 1) - 1}{q} \overset{(1)}{=} \frac{p s_1}{q} = \frac{p}{q} s_1.$$

Combining with (2) yields
$$\alpha = (v_1 + v_2)\alpha \ge \frac{p}{q}\bigl(s_1 \overline{w}_1 + s_2 \overline{w}_2\bigr) \ge \frac{p}{q}.$$
Since $(w, \alpha)$ was arbitrary, $\mu(\chi) \ge \frac{p}{q}$. Together with Step 2, $\mu(\chi) = \frac{p}{q}$. $\blacksquare$
