# Proof: An Oracle Relative to Which $\mathrm{C}_{=}\mathrm{P}$ Contains a Simultaneously $\mathrm{C}_{=}\mathrm{P}$-Simple and $\mathrm{P}$-Immune Language

**Target:** Open question in Jörg Rothe, *"Immunity and Simplicity for Exact Counting and Other Counting Classes"*, `arXiv:cs/9809001v1` (1998) / *RAIRO Theor. Inform. Appl.* 33(2):159–176 (1999), Section 5 (`tools/.arxiv_cache/eprint/cs_9809001/main.tex`, ll. 2150–2154).

## 1. Theorem Statement

For any complexity class $\mathcal{C}$, a language $L \subseteq \Sigma^*$ ($\Sigma = \{0,1\}$) is **$\mathcal{C}$-immune** if $L$ is infinite and contains no infinite subset in $\mathcal{C}$, and **$L$ is $\mathcal{C}$-simple** if $L \in \mathcal{C}$ and its complement $\overline{L} := \Sigma^* \setminus L$ is $\mathcal{C}$-immune.

**Theorem 1.** *There exists an oracle $A \subseteq \Sigma^*$ (explicitly in $\Delta_2^0$) such that $\mathrm{C}_{=}\mathrm{P}^A$ contains a language $S_A$ that is simultaneously $\mathrm{C}_{=}\mathrm{P}^A$-simple and $\mathrm{P}^A$-immune (equivalently: $S_A \in \mathrm{C}_{=}\mathrm{P}^A$, $S_A$ is infinite and contains no infinite $\mathrm{P}^A$ subset, and $\overline{S_A}$ is infinite and contains no infinite $\mathrm{C}_{=}\mathrm{P}^A$ subset).*

*Remark on computability of $A$.* Our construction builds $A$ in $\omega$ stages where each stage checks a $\Sigma_1^0$ existence condition on finite prefixes of $A$, yielding an explicit $\Delta_2^0$ oracle $A$. Whether $A$ can additionally be made recursive (like Torenvliet and van Emde Boas's 1989 oracle for $\mathrm{NP}$) is not claimed here.

---

## 2. Witness Language and Preliminaries

For every nonempty string $x \in \Sigma^+$ with $|x| = n \ge 1$, define the block
$$B_x := \{ xy : y \in \Sigma^{2n} \} \subseteq \Sigma^{3n}, \qquad |B_x| = 2^{2n}.$$
Because every string $z \in B_x$ has length $|z| = 3|x|$ and $x$ is the unique prefix of $z$ of length $|z|/3$, the blocks $\{B_x : x \in \Sigma^+\}$ are pairwise disjoint.

For any oracle $A \subseteq \Sigma^*$, define
$$S_A := \{ x \in \Sigma^+ \mid |A \cap B_x| = 2^{2|x|-1} \}.$$

**Lemma 1.** *For every oracle $A \subseteq \Sigma^*$, $S_A \in \mathrm{C}_{=}\mathrm{P}^A$.*

*Proof.* Define a polynomial-time nondeterministic oracle Turing machine $M_0^{(\cdot)}$ as follows. On the empty input $x = \varepsilon$, $M_0^A$ branches once, accepts on that single path, and has $0$ rejecting paths ($\mathrm{acc}_{M_0^A}(\varepsilon) = 1 \neq 0 = \mathrm{rej}_{M_0^A}(\varepsilon)$, so $\varepsilon \notin S_A$). On input $x \in \Sigma^+$ of length $n \ge 1$, $M_0^A$ nondeterministically guesses $y \in \Sigma^{2n}$ (with $2^{2n}$ total computation paths), queries $xy \in A$, and accepts along path $y$ if $xy \in A$ and rejects along path $y$ if $xy \notin A$. Then $\mathrm{acc}_{M_0^A}(x) = |A \cap B_x|$ and $\mathrm{rej}_{M_0^A}(x) = 2^{2n} - |A \cap B_x|$, so
$$\mathrm{acc}_{M_0^A}(x) = \mathrm{rej}_{M_0^A}(x) \iff |A \cap B_x| = 2^{2n-1} \iff x \in S_A. \qquad \square$$

Fix standard effective enumerations:
- $P_1^{(\cdot)}, P_2^{(\cdot)}, \dots$ of clocked polynomial-time deterministic oracle Turing machines (DTMs), where $P_j^X$ halts in at most $p_j(n) := n^j + j$ steps on every input of length $n \ge 1$ (and thus makes at most $p_j(n)$ queries, all of length at most $p_j(n)$), arranged via padding so that infinitely many indices $j$ satisfy $L(P_j^X) = \Sigma^*$ for every oracle $X$.
- $N_1^{(\cdot)}, N_2^{(\cdot)}, \dots$ of clocked polynomial-time nondeterministic oracle Turing machines (NPOTMs), where every computation path of $N_i^X$ on an input of length $n \ge 1$ halts in at most $q_i(n) := n^i + i$ steps (making at most $q_i(n)$ queries, all of length at most $q_i(n)$), under $\mathrm{C}_{=}\mathrm{P}$-acceptance: $x \in L(N_i^X) \iff \mathrm{acc}_{N_i^X}(x) = \mathrm{rej}_{N_i^X}(x)$.

For each $k \ge 1$ and $n \ge 1$, set
$$t_{\max}(k, n) := \max\!\Big(3n,\; p_k(n),\; \max_{1 \le i \le k} q_i(n)\Big).$$
Let $N_{\min}(k) \ge 3$ be the least integer such that for all $n \ge N_{\min}(k)$:
$$\begin{aligned}
\text{(S1)} &\quad t_{\max}(k, n) < 2^{n/k}, \\
\text{(S2)} &\quad 2^{2n-1} > p_k(n) + \sum_{i=1}^k q_i(n), \\
\text{(S3)} &\quad n^{k+1} > 2 p_k(n).
\end{aligned}$$
Since $t_{\max}(k, n) = O(n^k) = o(2^{n/k})$, $p_k(n) + \sum_{i=1}^k q_i(n) = O(n^k) = o(2^{2n-1})$, and $p_k(n) = n^k + k < \frac{1}{2}n^{k+1}$ for all $n \ge 3$, $N_{\min}(k)$ is finite for every $k \ge 1$.

---

## 3. Multilinear Degree-Avoidance Lemma

**Lemma 2 (Multilinear Degree Avoidance).** *Let $U$ be a finite set of size $M$, and let $Q(u) \in \mathbb{Z}[u_z : z \in U]$ be a multilinear polynomial of total degree at most $d$. Suppose $w^*$ is an integer with $d < w^* < M$ such that $Q(u) \neq 0$ for every $u \in \{0,1\}^U$ of Hamming weight $|u| = w^*$. Then there exists $u \in \{0,1\}^U$ with $|u| \neq w^*$ (in fact, with $|u| \le d$) such that $Q(u) \neq 0$.*

*Proof.* Write $Q(u) = \sum_{S \subseteq U,\, |S| \le d} c_S \prod_{z \in S} u_z$ with $c_S \in \mathbb{Z}$. For contradiction, suppose $Q(u) = 0$ for every $u \in \{0,1\}^U$ with $|u| \neq w^*$. Since $d < w^*$, every subset $T \subseteq U$ with $|T| \le d$ has $|1_T| = |T| \neq w^*$ (where $1_T \in \{0,1\}^U$ is the indicator vector of $T$), and hence
$$0 = Q(1_T) = \sum_{S \subseteq T} c_S \qquad \text{for all } T \subseteq U \text{ with } |T| \le d.$$
By induction on $|T| = 0, 1, \dots, d$, it follows immediately that $c_T = 0$ for all $|T| \le d$ (equivalently, by Möbius inversion on the Boolean lattice, $c_T = \sum_{S \subseteq T} (-1)^{|T \setminus S|} Q(1_S) = 0$). Hence $Q$ is the zero polynomial, contradicting $Q(u) \neq 0$ for $|u| = w^*$. Thus $Q(1_T) \neq 0$ for some $|T| \le d < w^*$. $\square$

---

## 4. Stage Construction of the Oracle $A$

Given integers $0 \le t < t'$ and a string $x \in \Sigma^n$ with $3n > t$, we say that a finite set $E \subseteq \Sigma^{> t} \cap \Sigma^{\le t'}$ is **$(t, t', x)$-valid** if for every string $x' \in \Sigma^+ \setminus \{x\}$ with $t < 3|x'| \le t'$,
$$|E \cap B_{x'}| = 2^{2|x'|-1}$$
(that is, extending $A_{\le t}$ by $E$ places every such $x' \neq x$ into $S$).

We build $A$ in stages $s = 0, 1, 2, \dots$, maintaining:
- a threshold $t_s \in \mathbb{N}$ ($t_0 = 0$) and a decided prefix $A_s \subseteq \Sigma^{\le t_s}$ ($A_0 = \emptyset$),
- a set $\mathcal{U}_{\mathrm{P}} \subseteq \mathbb{N}_{\ge 1}$ of currently unsatisfied $P$-requirements (initially $\mathcal{U}_{\mathrm{P}} = \mathbb{N}_{\ge 1}$),
- a set $\mathcal{U}_{\mathrm{C}} \subseteq \mathbb{N}_{\ge 1}$ of currently unsatisfied $\mathrm{C}_{=}\mathrm{P}$-requirements (initially $\mathcal{U}_{\mathrm{C}} = \mathbb{N}_{\ge 1}$).

**Stage $s \ge 1$.** Search for the smallest index $k \in \mathcal{U}_{\mathrm{P}}$ with $k \le s$ for which there exist an integer $n \ge N_{\min}(k)$ with $3n > t_{s-1}$, a string $x \in \Sigma^n$, and a $(t_{s-1}, t', x)$-valid extension $E_0 \subseteq \Sigma^{> t_{s-1}} \cap \Sigma^{\le t'}$ (where $t' := t_{\max}(k, n)$) such that
$$P_k^{A_{s-1} \cup E_0}(x) \text{ accepts.}$$

- **Idle Step (no such $k \le s$ exists):** Set $t_s := t_{s-1} + 3$. Define $A_s$ to extend $A_{s-1}$ to $\Sigma^{\le t_s}$ by putting the lexicographically first $2^{2|x'|-1}$ strings of $B_{x'}$ into $A_s$ for every $x' \in \Sigma^+$ with $t_{s-1} < 3|x'| \le t_s$ (and adding no strings of length not divisible by $3$). Leave $\mathcal{U}_{\mathrm{P}}$ and $\mathcal{U}_{\mathrm{C}}$ unchanged.

- **Active Step (such a $k$ exists):** Choose the smallest such $k$, and fix the canonically (length-lexicographically) least witnessing triple $(n, x, E_0)$ (note $N_{\min}(k)$ is computable—hence $\mathbf{0}'$-computable—from $k$ by testing the explicit inequalities (S1)–(S3)). Let $\mathcal{C} := \{i \in \mathcal{U}_{\mathrm{C}} : i \le k\} = \{i_1, \dots, i_m\}$.
  - **If $m = 0$ ($\mathcal{C} = \emptyset$):** Let $U \subseteq B_x$ be the set of strings in $B_x$ not queried during the computation $P_k^{A_{s-1} \cup E_0}(x)$. Since $|B_x| = 2^{2n} > p_k(n)$, $U \neq \emptyset$. Pick the lexicographically least $z_0 \in U$, and define $E_1$ from $E_0$ either equal to $E_0$ if $|E_0 \cap B_x| \neq 2^{2n-1}$, or equal to $E_0 \triangle \{z_0\}$ if $|E_0 \cap B_x| = 2^{2n-1}$. Set $A_s := A_{s-1} \cup E_1$, $t_s := t'$, remove $k$ from $\mathcal{U}_{\mathrm{P}}$, and label Stage $s$ a **Case-2 stage** with witness $x_s := x$.
  - **If $m \ge 1$:** Let $U \subseteq B_x$ be the set of strings in $B_x$ not queried by $P_k^{A_{s-1} \cup E_0}(x)$, let $M := |U| \ge 2^{2n} - p_k(n)$, let $a := |E_0 \cap (B_x \setminus U)| \le p_k(n)$, and set $w^* := 2^{2n-1} - a$. By (S2), $w^* \ge 2^{2n-1} - p_k(n) > \sum_{i=1}^k q_i(n) \ge \sum_{r=1}^m q_{i_r}(n) \ge 1$, and $M - w^* = 2^{2n-1} - (|B_x \setminus U| - a) \ge 2^{2n-1} - p_k(n) > 0$, so $d := \sum_{r=1}^m q_{i_r}(n) < w^* < M$.

    For each $u \in \{0,1\}^U$, let $E(u)$ agree with $E_0$ on $(\Sigma^{> t_{s-1}} \cap \Sigma^{\le t'}) \setminus U$ and with $u$ on $U$. Then for every $u \in \{0,1\}^U$:
    1. $E(u)$ is $(t_{s-1}, t', x)$-valid (since $U \subseteq B_x$ is disjoint from $B_{x'}$ for all $x' \neq x$);
    2. $P_k^{A_{s-1} \cup E(u)}(x)$ follows the exact same computation path as $P_k^{A_{s-1} \cup E_0}(x)$ and therefore accepts;
    3. $x \in S_{A_{s-1} \cup E(u)} \iff |u| = w^*$.

    For each $r \in \{1, \dots, m\}$, consider $f_r(u) := \mathrm{acc}_{N_{i_r}^{A_{s-1} \cup E(u)}}(x) - \mathrm{rej}_{N_{i_r}^{A_{s-1} \cup E(u)}}(x)$. For each fixed sequence of nondeterministic choices of $N_{i_r}$ on input $x$ (runtime $\le q_{i_r}(n)$), the consistent complete query traces (which make at most $q_{i_r}(n)$ queries, all of length $\le q_{i_r}(n) \le t'$) partition $\{0,1\}^U$; along each trace $\tau$, consistency with $E(u)$ is the product of indicators $u_z$ (for queried $z \in U$ answered $1$) and $(1 - u_z)$ (for queried $z \in U$ answered $0$), where repeated queries to the same $z$ either match (reducing $u_z^a \mapsto u_z$, $(1-u_z)^a \mapsto 1-u_z$ modulo $(u_z^2 - u_z)$) or conflict ($u_z(1-u_z) \equiv 0 \pmod{u_z^2 - u_z}$). Summing $+1$ over accepting traces and $-1$ over rejecting traces yields a **multilinear** polynomial $f_r(u) \in \mathbb{Z}[u_z : z \in U]$ of total degree $\le q_{i_r}(n)$ such that $f_r(u) = 0 \iff N_{i_r}^{A_{s-1} \cup E(u)}(x)$ accepts for every $u \in \{0,1\}^U$. Define the formal product $Q(u) := \prod_{r=1}^m f_r(u)$, and let $\widetilde{Q}(u) \in \mathbb{Z}[u_z : z \in U]$ be the unique **multilinear** polynomial obtained by reducing $Q(u)$ modulo the ideal $\langle u_z^2 - u_z : z \in U \rangle$ (replacing each $u_z^a$ with $a \ge 1$ by $u_z$). Because this reduction never increases total degree, $\deg(\widetilde{Q}) \le \deg(Q) \le \sum_{r=1}^m q_{i_r}(n) = d < w^* < M$, and for every $u \in \{0,1\}^U$, $\widetilde{Q}(u) = Q(u) = 0 \iff \exists r \in \{1,\dots,m\}$ such that $N_{i_r}^{A_{s-1} \cup E(u)}(x)$ accepts.

    - **Case 1:** There exists $u \in \{0,1\}^U$ with $|u| = w^*$ and $\widetilde{Q}(u) = 0$.
      Pick the lexicographically least such $u$ and least $r \in \{1,\dots,m\}$ with $f_r(u) = 0$, set $A_s := A_{s-1} \cup E(u)$, $t_s := t'$, and remove $i_r$ from $\mathcal{U}_{\mathrm{C}}$ (keeping $k \in \mathcal{U}_{\mathrm{P}}$). Label Stage $s$ a **Case-1 stage**.
    - **Case 2:** For every $u \in \{0,1\}^U$ with $|u| = w^*$, $\widetilde{Q}(u) \neq 0$.
      By Lemma 2 applied to the multilinear polynomial $\widetilde{Q}(u)$, there exists $u \in \{0,1\}^U$ with $|u| \neq w^*$ and $\widetilde{Q}(u) \neq 0$; pick the lexicographically least such $u$. Set $A_s := A_{s-1} \cup E(u)$, $t_s := t'$, remove $k$ from $\mathcal{U}_{\mathrm{P}}$, and label Stage $s$ a **Case-2 stage** with witness $x_s := x$.

Finally, define $A := \bigcup_{s \ge 0} A_s$.

---

## 5. Verification of All Properties

**Observation 1 (Well-definedness and preservation).** At every stage $s \ge 1$, $t_s > t_{s-1}$ strictly (in Active Steps, $t_s \ge 3n > t_{s-1}$; in Idle Steps, $t_s = t_{s-1} + 3$), so $\lim_{s \to \infty} t_s = \infty$. Moreover, $A_s \setminus A_{s-1} \subseteq \Sigma^{> t_{s-1}} \cap \Sigma^{\le t_s}$, so $A \cap \Sigma^{\le t_s} = A_s$ for every $s \ge 0$. Consequently:
1. For any $x' \in \Sigma^+$ with $3|x'| \le t_s$, membership $x' \in S_A \iff x' \in S_{A_s}$ is permanently fixed at Stage $s$.
2. Outside Case-2 witness strings, every string enters $S_A$: specifically, if $s \ge 1$ and $t_{s-1} < 3|x'| \le t_s$, then $x' \in \overline{S_A}$ if and only if Stage $s$ is a Case-2 stage and $x' = x_s$. Thus
   $$\overline{S_A} = \{\varepsilon\} \cup \{ x_s : s \ge 1 \text{ is a Case-2 stage} \},$$
   and all Case-2 witnesses $x_s$ are strictly increasing in length ($3|x_s| > t_{s-1}$ and $3|x_s| \le t_s \le t_{s'-1} < 3|x_{s'}|$ for $s < s'$), hence pairwise distinct.
3. Every Active-Step decision on $P_k(x)$ (or on $N_{i_r}(x)$ in Case 1 / Case 2) only queries strings of length $\le t' = t_s$, so $P_k^A(x) = P_k^{A_s}(x)$ and $N_{i_r}^A(x) = N_{i_r}^{A_s}(x)$ are permanently preserved.

**Lemma 3 (Finite Activity).** *For each $k \ge 1$, the index $k$ is chosen as the active index in at most $k + 1$ stages.*

*Proof.* Whenever $k$ is chosen at an Active Step, either Case 2 happens (removing $k$ permanently from $\mathcal{U}_{\mathrm{P}}$, which can happen at most once), or Case 1 happens (removing one index $i_r \in \mathcal{U}_{\mathrm{C}}$ with $i_r \le k$ permanently, which can happen at most $k$ times). Hence $k$ acts at most $k + 1$ times in total. $\square$

**Proposition 1 ($S_A$ is $\mathrm{P}^A$-immune and $S_A$ is infinite).**
First, $S_A$ is infinite: at every stage $s \ge 1$, if $t_s \ge t_{s-1} + 3$ (or across at most 3 stages, at least one multiple of $3$ lies in $(t_{s-1}, t_s]$), every string $x'$ of length $m$ with $3m \in (t_{s-1}, t_s]$ except at most the single string $x_s$ has $x' \in S_A$ (and for $m \ge 1$, $|\Sigma^m| = 2^m \ge 2$, leaving at least one $x' \in \Sigma^m \cap S_A$). Since $t_s \to \infty$, $S_A$ is infinite.

Now let $j \ge 1$ be any index. If $j$ is removed from $\mathcal{U}_{\mathrm{P}}$ at some Case-2 stage $s$, then $x_s \in L(P_j^A) \cap \overline{S_A}$, so $L(P_j^A) \not\subseteq S_A$.

Suppose instead that $j$ is never removed from $\mathcal{U}_{\mathrm{P}}$. We show $L(P_j^A)$ is finite. By Lemma 3, there exists a stage $s_1 \ge j$ such that in every stage $s > s_1$, no index $k \le j$ is ever chosen at an Active Step. Suppose for contradiction that $L(P_j^A)$ is infinite. Choose $x \in L(P_j^A)$ of length $n := |x|$ large enough that
$$n \ge N_{\min}(j), \qquad 3n > t_{s_1}, \qquad \text{and} \qquad \frac{j+1}{2}\log_2 n > \frac{t_{s_1}}{3}.$$
Let $S_{\mathrm{small}}$ be the set of all Case-2 stages $s > s_1$ whose witness $x_s$ satisfies $|x_s| \le \frac{j+1}{2}\log_2 n$, and put
$$s^* := \max(\{s_1\} \cup S_{\mathrm{small}}).$$
Note that $S_{\mathrm{small}}$ is finite because the lengths $|x_s|$ are strictly increasing, so $s^*$ is well-defined. We claim $t_{s^*} < 3n$:
- If $s^* = s_1$, then $t_{s^*} = t_{s_1} < 3n$ by choice of $n$.
- If $s^* > s_1$, then Stage $s^*$ was a Case-2 stage for some active index $k > j$ (by definition of $s_1$), so $k \ge j + 1$. By (S1) for $k$ at Stage $s^*$,
  $$t_{s^*} = t_{\max}(k, |x_{s^*}|) < 2^{|x_{s^*}| / k} \le 2^{\frac{1}{j+1} \cdot \frac{j+1}{2}\log_2 n} = \sqrt{n} < 3n.$$

Now consider Stage $s^* + 1$. Set $t' := t_{\max}(j, n) \ge \max(3n, p_j(n))$, which satisfies both $t' \ge p_j(n)$ and $t' \ge 3n > t_{s^*}$, and let $E_{\mathrm{raw}} := A \cap (\Sigma^{> t_{s^*}} \cap \Sigma^{\le t'})$. Since $P_j^A(x)$ accepts in time $\le p_j(n) \le t'$ and $A \cap \Sigma^{\le t_{s^*}} = A_{s^*}$, $P_j^{A_{s^*} \cup E_{\mathrm{raw}}}(x)$ accepts while making at most $p_j(n)$ oracle queries in total. Construct a $(t_{s^*}, t', x)$-valid extension $E \subseteq \Sigma^{> t_{s^*}} \cap \Sigma^{\le t'}$ as follows:
- On strings not in $\bigcup_{x' \neq x,\, t_{s^*} < 3|x'| \le t'} B_{x'}$, set $E$ equal to $E_{\mathrm{raw}}$.
- For each $x' \in \Sigma^+ \setminus \{x\}$ with $t_{s^*} < 3|x'| \le t'$ and $|x'| \le \frac{j+1}{2}\log_2 n$: by maximality of $s^*$, Stage $s$ for $x'$ ($s > s^*$) was not a Case-2 stage with witness $x'$. By Observation 1(2), $x' \in S_A$, so already $|E_{\mathrm{raw}} \cap B_{x'}| = 2^{2|x'|-1}$. Keep $E \cap B_{x'} := E_{\mathrm{raw}} \cap B_{x'}$.
- For each $x' \in \Sigma^+ \setminus \{x\}$ with $t_{s^*} < 3|x'| \le t'$ and $|x'| > \frac{j+1}{2}\log_2 n$: by (S3), $|B_{x'}| = 2^{2|x'|} > 2^{(j+1)\log_2 n} = n^{j+1} > 2 p_j(n)$, so $2^{2|x'|-1} > p_j(n)$. Let $Q_{x'} \subseteq B_{x'}$ be the subset of strings in $B_{x'}$ queried during the computation $P_j^A(x)$, with $q_1 := |E_{\mathrm{raw}} \cap Q_{x'}|$ and $q_0 := |Q_{x'} \setminus E_{\mathrm{raw}}|$; then $q_0 + q_1 = |Q_{x'}| \le p_j(n) < 2^{2|x'|-1}$. Hence $q_1 \le 2^{2|x'|-1}$ and $|B_{x'} \setminus Q_{x'}| = 2^{2|x'|} - q_0 - q_1 \ge 2^{2|x'|-1} - q_1$. Choose $E \cap B_{x'}$ to agree with $E_{\mathrm{raw}}$ on $Q_{x'}$ together with exactly $2^{2|x'|-1} - q_1$ strings from $B_{x'} \setminus Q_{x'}$, giving $|E \cap B_{x'}| = 2^{2|x'|-1}$.

Because $E$ agrees with $E_{\mathrm{raw}}$ on every string queried by $P_j^A(x)$, $P_j^{A_{s^*} \cup E}(x)$ still accepts, and $E$ is $(t_{s^*}, t', x)$-valid. Moreover, $j \in \mathcal{U}_{\mathrm{P}}$ and $j \le s_1 < s^* + 1$, with $n \ge N_{\min}(j)$ and $3n > t_{s^*}$. Thus at Stage $s^* + 1$, $j$ satisfies the search criterion for Active Step, so Stage $s^* + 1$ must choose some active index $k \le j$, contradicting the choice of $s_1$. Therefore $L(P_j^A)$ is finite for every $j$ not removed from $\mathcal{U}_{\mathrm{P}}$, proving that $S_A$ is $\mathrm{P}^A$-immune. $\square$

**Proposition 2 ($\overline{S_A}$ is infinite and $\mathrm{C}_{=}\mathrm{P}^A$-immune, so $S_A$ is $\mathrm{C}_{=}\mathrm{P}^A$-simple).**
First, $\overline{S_A}$ is infinite: by construction of our enumeration, infinitely many indices $j \ge 1$ satisfy $L(P_j^A) = \Sigma^*$ (which is infinite). By Proposition 1, every such $j$ must eventually be removed from $\mathcal{U}_{\mathrm{P}}$ at some Case-2 stage $s(j)$, producing infinitely many distinct Case-2 witnesses $x_{s(j)} \in \overline{S_A}$.

Second, let $i \ge 1$ be any index.
- If $i$ is removed from $\mathcal{U}_{\mathrm{C}}$ at some Case-1 stage $s$ with witness $x$, then $N_i^{A_s}(x)$ accepts and $x \in S_{A_s}$, so by Observation 1(1,3), $x \in L(N_i^A) \cap S_A$. Hence $L(N_i^A) \not\subseteq \overline{S_A}$.
- If $i$ is never removed from $\mathcal{U}_{\mathrm{C}}$, then for every Case-2 stage $s$ whose active index $k$ satisfies $k \ge i$, we have $i \in \mathcal{C}$ at Stage $s$, so Case 2 ensures $\widetilde{Q}(u) = Q(u) \neq 0$ and in particular $f_r(u) \neq 0$ for $i_r = i$; thus $N_i^{A_s}(x_s)$ rejects, and by Observation 1(3) $N_i^A(x_s)$ rejects. By Observation 1(2) and Lemma 3, the only elements of $\overline{S_A}$ are $\varepsilon$ together with the Case-2 witnesses $x_s$; at most $i - 1$ Case-2 stages have active index $k < i$ (at most one per $k \in \{1,\dots,i-1\}$). Therefore $|L(N_i^A) \cap \overline{S_A}| \le i$, so $L(N_i^A)$ is not an infinite subset of $\overline{S_A}$.

Hence $\overline{S_A}$ is $\mathrm{C}_{=}\mathrm{P}^A$-immune, so $S_A$ is $\mathrm{C}_{=}\mathrm{P}^A$-simple. Combining Lemma 1, Proposition 1, and Proposition 2 proves Theorem 1. $\square$

---

## 6. Relation to `verify.py`

The script `targets/rothe-1998-cep-simultaneous-simple-p-immune/verify.py` executes four exact-arithmetic checks (zero floats) covering the combinatorial and finite ingredients of the proof:
1. `verify_block_disjointness_and_cep_semantics()`: verifies block disjointness of $B_x$ over all $x \in \Sigma^+$ of length $1 \le |x| \le 4$ and exhaustively checks $\mathrm{acc}_{M_0^A}(x) = \mathrm{rej}_{M_0^A}(x) \iff |A \cap B_x| = 2^{2|x|-1}$ on all $2^4$ subsets at $n=1$.
2. `verify_degree_avoidance_and_mobius()`: verifies Lemma 2 and exact Möbius coefficient recovery $c_T = \sum_{S \subseteq T} (-1)^{|T \setminus S|} Q(1_S)$ exhaustively on all $2^M$ inputs for concrete Case-2 polynomials of degrees $d = 2, 3$ on $M = 8, 9$ variables.
3. `verify_size_thresholds_and_query_extension()`: computes explicit witnesses for $N_{\min}(k)$ ($k=1,\dots,6$) satisfying (S1)–(S3) and exhaustively checks the unqueried half-set extension property on $|B| = 16$ with $q = 5$ queries.
4. `verify_finite_priority_simulation()`: simulates the Case-1 / Case-2 priority loop on a finite family of 3 $P$-machines and 3 $\mathrm{C}_{=}\mathrm{P}$-machines (including a $S_A$-mirroring machine $N_2$ and an empty-count machine $N_1$) over $M = 8$, confirming Case-1 cancellation at $|u|=4$ and Case-2 satisfaction of all $P_k$.
