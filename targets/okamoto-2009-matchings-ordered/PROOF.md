# `#P`-Completeness of Counting All Matchings in Bipartite Permutation, Interval Bigraph, Proper Interval, and Interval Graphs

**Target:** `targets/okamoto-2009-matchings-ordered` — Y. Okamoto, R. Uehara, and T. Uno, *"Counting the Number of Matchings in Chordal and Chordal Bipartite Graph Classes"*, *WG 2009*, LNCS 5911, pp. 296–307 (`matchchordal.pdf`, p. 2; 17.5 years open).

**Main Theorem.** Computing $\mu(G) = |\{M \subseteq E(G) : M \text{ is a matching (not necessarily perfect)}\}|$ for a finite simple unweighted graph $G$ is **$\#\mathsf{P}$-complete** (under deterministic polynomial-time Turing reductions) on all four graph classes left open by Okamoto–Uehara–Uno (2009):
1. **bipartite permutation graphs** (equivalently monotone graphs / proper interval bigraphs),
2. **interval bigraphs**,
3. **proper interval graphs** (equivalently unit interval graphs), and
4. **interval graphs**.

*(In fact, every query graph is produced together with an explicit bipartite permutation ordering and explicit interval-bigraph representation in (1)–(2), and an explicit equal-length integer-endpoint interval representation in (3)–(4).)*

**Dependency Disclosure (Explicit).** Following `arXiv:2609.18132v1` (*"Hidden Circuits and Exact Counting in Ordered Graphs"*, Sep. 16, 2026 — a public preprint, not yet peer-reviewed), we invoke **Theorem `thm:word-hard`** (Sections 3–8): the layered evaluation problem $\mathrm{PairEval}$ is $\#\mathsf{P}$-hard under deterministic polynomial-time Turing reductions. Everything else — the entire reduction from $\mathrm{PairEval}$ to $\mu(G)$ on all four graph classes, the probe identities, the exact $\mathbb{Z}[s]$ recurrences, the coprimality/$2$-adic valuation lemmas, the unconditional polynomial-query full-rank recovery theorem, the boundary-probe augmentation $(P_0, Q_0)$ for monotone graphs, and the explicit interval-bigraph representation — is **100% self-contained** below.

*(Note: `arXiv:2609.18132v1` proves $\#\mathsf{P}$-completeness only for `#PM` [perfect matchings], not for $\mu(G)$ [all matchings]. We adapt its layer geometries of Sections 9–10 with a fundamentally new non-perfect matching probe algebra evaluated at $(s, M_s, M_{s-1}) = (-1, 1, 0)$ for bipartite probes and $(s, I_s, I_{s-1}) = (-1, 1, 1)$ for clique probes.)*

---

## 1. Preliminaries & $\mathrm{PairEval}$ Interface

Let $N = 2p$ ($p \ge 1$) and $\mathcal{S}_{N, p} = \binom{\{0, \dots, N-1\}}{p}$. For an $N \times N$ Boolean matrix $M$, define $\mathcal{A}_M[S, T] = \operatorname{per}(M[S, [N] \setminus T])$ for $S, T \in \mathcal{S}_{N, p}$ (where $[N] = \{0, \dots, N - 1\}$). Let $U_{uv} = \mathbf{1}[u \le v]$, $L_{uv} = \mathbf{1}[u \ge v]$, and for $0 \le i \le N - 2$ let $V_i$ be obtained from $U$ by setting entry $(i+1, i)$ to $1$, and $Z_i$ be obtained from $U$ by setting entry $(i, i)$ to $0$. Let
$$\mathcal{P}_N = \{(U, L),\; (V_i, L),\; (Z_i, L),\; (U, V_i^{\mathsf T}),\; (U, Z_i^{\mathsf T}) : 0 \le i \le N - 2\}.$$
An instance of **$\mathrm{PairEval}$** consists of $N = 2p$, boundary states $S, T \in \mathcal{S}_{N, p}$, and $h \ge 1$ pairs $(M_1, H_1), \dots, (M_h, H_h) \in \mathcal{P}_N$; its output is
$$Z = (\mathcal{A}_{M_1} \mathcal{A}_{H_1} \cdots \mathcal{A}_{M_h} \mathcal{A}_{H_h})[S, T].$$
Equivalently, take layers $C_0, C_1, \dots, C_{2h}$ where $C_a = \{v_{a, 0}, \dots, v_{a, N-1}\}$ for $1 \le a \le 2h - 1$, $C_0 = \{v_{0, i} : i \in S\}$ ($|C_0| = p$), and $C_{2h} = \{v_{2h, i} : i \in [N] \setminus T\}$ ($|C_{2h}| = p$), with consecutive cut matrices $M_1, H_1, \dots, M_h, H_h$ (rows indexed by the earlier layer, columns by the later layer, restricted to retained boundary vertices). The retained vertex set has size $n_0 = 4ph$, every perfect matching places exactly $p$ edges on every cut $1, \dots, 2h$ (tracking at each internal layer the $p$-subset of vertices reserved for the next cut), and the total number of perfect matchings equals $Z$ (`arXiv:2609.18132v1`, eqs. `eq:transfer` and `eq:paired-value`).

Membership in $\#\mathsf{P}$ is immediate for all four graph classes: guess a subset $M \subseteq E(G)$ and verify in polynomial time that no two edges of $M$ share an endpoint.

For any finite simple graph $G$, write $\mu(G)$ for its number of matchings (including $\emptyset$). For any graph $B$ on $V(B)$ with edge weights $w : \binom{V(B)}{2} \to \mathbb{Z}$, write
$$\operatorname{PM}(K_{V(B)}; w) = \sum_{\substack{M \subseteq \binom{V(B)}{2} \\ M \text{ perfect matching}}} \prod_{e \in M} w(e).$$
We use the falling factorial $(s)_a = s(s-1)\cdots(s-a+1)$ (with $(s)_0 = 1$).

---

## 2. Exact Probe Algebras & Evaluation at $s = -1$

### 2.1. Bipartite Probes (for Bipartite Permutation & Interval Bigraphs)

For $u, v \in \mathbb{Z}_{\ge 0}$, let $M_{u, v} := \mu(K_{u, v}) = \sum_{j=0}^{\min(u, v)} \binom{u}{j} \binom{v}{j} j!$, and set $M_s := M_{s, s}$ (with $M_0 = 1, M_1 = 2$). Its exponential generating function is
$$\sum_{u, v \ge 0} M_{u, v} \frac{x^u y^v}{u!\, v!} = e^{x + y + xy}.$$
Expanding $(u, v)$ by whether the last vertex on the left or right is matched yields:
1. $M_{u, v} = M_{u-1, v} + v M_{u-1, v-1}$ ($u \ge 1, v \ge 0$; with $M_{u-1, -1} = 0$),
2. $M_{u, v} = M_{u, v-1} + u M_{u-1, v-1}$ ($u \ge 0, v \ge 1$),
3. **3-term row recurrence:** from $\partial_y \big((1+y)^u e^y\big) = \big(1 + \frac{u}{1+y}\big)(1+y)^u e^y$, multiplying by $(1+y)$ and extracting $[y^v]\,v!$ gives
   $$M_{u, v+1} = (u + 1 - v) M_{u, v} + v M_{u, v-1} \qquad (u \ge 0,\; v \ge 1),$$
4. **3-term diagonal recurrence:** setting $u = v = s$ in (1)–(2) gives $M_{s, s} = M_{s-1, s} + s M_{s-1, s-1}$ and $M_{s-1, s} = M_{s-1, s-1} + (s-1) M_{s-2, s-1}$; eliminating $M_{s-2, s-1}$ via $M_{s-1, s-1} = M_{s-2, s-1} + (s-1) M_{s-2, s-2}$ gives
   $$M_s = 2s M_{s-1} - (s - 1)^2 M_{s-2} \qquad (s \ge 2).$$

*(Double-check (4): $M_2 = 4(2) - 1(1) = 7$; $M_3 = 6(7) - 4(2) = 34$; $M_4 = 8(34) - 9(7) = 209$. Check (3) at $u = 2, v = 1$: $M_{2,0} = 1, M_{2,1} = 3, M_{2,2} = 7 = (2+1-1)\cdot 3 + 1\cdot 1$. Exact!)*

**Lemma 1 (Bipartite Probe Identity).**
For all $a, b \in \mathbb{Z}_{\ge 0}$, there exist unique polynomials $P_{a, b}, R_{a, b} \in \mathbb{Z}[s]$ with $\deg P_{a, b}, \deg R_{a, b} \le a + b + 1$ such that:
1. For every integer $s \ge \max(a, b, 1)$,
   $$(s)_a (s)_b M_{s - a, s - b} = P_{a, b}(s) M_s + R_{a, b}(s) M_{s - 1}.$$
2. At $s = -1$,
   $$P_{a, b}(-1) = f_{a, b} := [x^a y^b]\, a!\, b!\, e^{-x - y - xy} = \sum_{j=0}^{\min(a, b)} \binom{a}{j} \binom{b}{j} j!\, (-1)^{a + b - j}.$$

*Proof.* Define $(P_{a, b}, R_{a, b}) \in \mathbb{Z}[s]^2$ symmetrically ($P_{b, a} = P_{a, b}, R_{b, a} = R_{a, b}$) by:
- **Base:** $(P_{0,0}, R_{0,0}) = (1, 0)$ and $(P_{1,1}, R_{1,1}) = (0, s^2)$.
- **Diagonal ($a \ge 1$):** $X_{a+1, a+1} := 2(s - a + 1) X_{a, a} - (s - a + 1)^2 X_{a-1, a-1}$ for $X \in \{P, R\}$.
- **First off-diagonal ($a \ge 0$):** $X_{a, a+1} := (s - a) X_{a, a} - X_{a+1, a+1}$.
- **Remaining off-diagonals ($0 \le a$, $b \ge a + 2$):** $X_{a, b} := (s - b + 2) X_{a, b-2} - (b - a) X_{a, b-1}$.

*Part (1):* The base cases are trivial ($(s)_0^2 M_{s, s} = M_s$ and $(s)_1^2 M_{s-1, s-1} = s^2 M_{s-1}$).
- For the diagonal ($a \ge 1, s \ge a + 1$), substitute $s - a + 1$ for $s$ in recurrence (4) to get $(s - a)^2 M_{s-a-1, s-a-1} = 2(s - a + 1) M_{s-a, s-a} - M_{s-a+1, s-a+1}$, and multiply both sides by $(s)_a^2 = (s - a + 1)^2 (s)_{a-1}^2$.
- For $b = a + 1$ ($s \ge a + 1$), substitute $u = v = s - a$ into (2) to get $M_{s-a, s-a-1} = M_{s-a, s-a} - (s - a) M_{s-a-1, s-a-1}$, and multiply by $(s)_a (s)_{a+1} = (s - a)(s)_a^2$.
- For $b \ge a + 2$ ($s \ge b$), substitute $u = s - a$ and $v = s - b + 1$ (note $v \ge 1$) into (3) to get $(s - b + 1) M_{s-a, s-b} = M_{s-a, s-b+2} - (b - a) M_{s-a, s-b+1}$, and multiply by $(s)_a (s)_{b-1} = (s - b + 2)(s)_a (s)_{b-2}$.

*Degree bound:* By induction, $\deg X_{a, a} \le 2a$ (base $0 \le 0, 2 \le 2$; step $\max(1 + 2a, 2 + 2(a-1)) = 2a + 1 \le 2a + 2$); hence $\deg X_{a, a+1} \le 2a + 2 = (a + (a+1)) + 1$; and for $b \ge a + 2$, $\max(1 + (a + b - 2 + 1),\, a + b - 1 + 1) = a + b \le a + b + 1$.

*Part (2):* Set $q_{a, b} := P_{a, b}(-1)$. Plugging $s = -1$ into the defining recurrences gives $q_{0,0} = 1$, $q_{1,1} = 0$, $q_{b,a} = q_{a,b}$, and:
- $q_{a+1, a+1} = -2a\, q_{a, a} - a^2\, q_{a-1, a-1}$ ($a \ge 1$),
- $q_{a, a+1} = -(a + 1) q_{a, a} - q_{a+1, a+1}$ ($a \ge 0$),
- $q_{a, b} = -(b - 1) q_{a, b-2} - (b - a) q_{a, b-1}$ ($0 \le a$, $b \ge a + 2$).

Now consider $\Phi(x, y) := e^{-x - y - xy}$. Clearly $f_{0,0} = 1$, $f_{1,1} = (-1)(-1) + (-1) = 0$, and $f_{b,a} = f_{a,b}$. Differentiating gives $\partial_y \Phi = -(1 + x)\Phi$; extracting $[x^a y^{b-1}]\,a!(b-1)!$ yields the fundamental relation
$$f_{a, b} = -f_{a, b-1} - a f_{a-1, b-1} \qquad (a \ge 0,\; b \ge 1,\text{ with } f_{-1, \cdot} = 0). \tag{$\star$}$$
- Applying ($\star$) at $(a+1, a+1)$ (with symmetry $f_{a+1, a} = f_{a, a+1}$) gives $f_{a, a+1} = -(a + 1) f_{a, a} - f_{a+1, a+1}$.
- Substituting ($\star$) at $(a, a+1)$ into the previous identity gives $f_{a+1, a+1} = -a f_{a, a} + a f_{a-1, a}$, and applying ($\star$) at $(a, a)$ (using symmetry $f_{a, a-1} = f_{a-1, a}$) gives $f_{a-1, a} = -f_{a, a} - a f_{a-1, a-1}$, yielding $f_{a+1, a+1} = -2a\, f_{a, a} - a^2 f_{a-1, a-1}$ ($a \ge 1$).
- For $b \ge a + 2$: when $a = 0$, $f_{0, b} = (-1)^b$ directly satisfies $-(b - 1)(-1)^{b-2} - b(-1)^{b-1} = (-1)^b$; when $a \ge 1$, compare (i) $f_{a, b} + f_{a, b-1} = -a f_{a-1, b-1}$ (from ($\star$) at $(a, b)$), (ii) $f_{a, b-1} + f_{a-1, b-1} = -(b-1) f_{a-1, b-2}$ (from ($\star$) transposed at $(b-1, a)$), and (iii) $f_{a, b-1} + f_{a, b-2} = -a f_{a-1, b-2}$ (from ($\star$) at $(a, b-1)$). Computing $a\cdot\text{(ii)} - (b-1)\cdot\text{(iii)}$ gives $a f_{a, b-1} + a f_{a-1, b-1} = (b-1) f_{a, b-1} + (b-1) f_{a, b-2}$; substituting (i) yields $f_{a, b} = -(b - 1) f_{a, b-2} - (b - a) f_{a, b-1}$.

Thus $q_{a, b}$ and $f_{a, b}$ obey the same initial values and recurrences, so $P_{a, b}(-1) = f_{a, b}$ for all $a, b \ge 0$. Uniqueness of $(P_{a, b}, R_{a, b})$ follows from Lemma 4 below (and is not needed for existence). $\square$

---

### 2.2. Clique Probes (for Proper Interval & Interval Graphs)

For $s \in \mathbb{Z}_{\ge 0}$, let $I_s := \mu(K_s) = \sum_{j=0}^{\lfloor s/2 \rfloor} \binom{s}{2j} (2j - 1)!!$ (telephone numbers: $I_0 = 1, I_1 = 1, I_2 = 2, I_3 = 4, I_4 = 10, \dots$), satisfying
$$I_s = I_{s-1} + (s - 1) I_{s-2} \qquad (s \ge 2).$$

**Lemma 2 (Clique Probe Identity).**
For all $k \in \mathbb{Z}_{\ge 0}$, there exist polynomials $P_k, R_k \in \mathbb{Z}[s]$ with $\deg P_k \le \lfloor k/2 \rfloor$ and $\deg R_k \le \lceil k/2 \rceil$ such that:
1. For every integer $s \ge \max(k, 1)$,
   $$(s)_k I_{s - k} = P_k(s) I_s + R_k(s) I_{s - 1}.$$
2. At $s = -1$,
   $$P_k(-1) + R_k(-1) = g_k := [x^k]\, k!\, e^{-x - x^2/2} = \sum_{j=0}^{\lfloor k/2 \rfloor} \binom{k}{2j} (2j - 1)!!\, (-1)^{k - j}.$$

*Proof.* Define $(P_0, R_0) = (1, 0)$, $(P_1, R_1) = (0, s)$, and for $k \ge 2$:
$$X_k := (s - k + 2) X_{k-2} - X_{k-1} \qquad (X \in \{P, R\}).$$
*Part (1):* Base cases $k = 0, 1$ are immediate. For $k \ge 2$ and $s \ge k$, substituting $s - k + 2$ for $s$ in the telephone recurrence gives $(s - k + 1) I_{s-k} = I_{s-k+2} - I_{s-k+1}$; multiplying by $(s)_{k-1} = (s - k + 2)(s)_{k-2}$ yields $(s)_k I_{s-k} = (s - k + 2)[(s)_{k-2} I_{s-k+2}] - [(s)_{k-1} I_{s-k+1}]$.

*Degree bound:* Immediate induction: for $k \ge 2$, $\deg P_k \le \max(1 + \lfloor(k-2)/2\rfloor,\, \lfloor(k-1)/2\rfloor) = \lfloor k/2 \rfloor$ and $\deg R_k \le \max(1 + \lceil(k-2)/2\rceil,\, \lceil(k-1)/2\rceil) = \lceil k/2 \rceil$.

*Part (2):* Set $q_k := P_k(-1) + R_k(-1)$. Then $q_0 = 1$, $q_1 = -1$, and for $k \ge 2$,
$$q_k = -(k - 1) q_{k-2} - q_{k-1}.$$
For $\Psi(x) := e^{-x - x^2/2}$, we have $g_0 = 1$, $g_1 = -1$, and $\Psi'(x) = -(1 + x)\Psi(x)$; extracting $[x^{k-1}]\,(k-1)!$ yields $g_k = -g_{k-1} - (k - 1) g_{k-2}$. Hence $q_k = g_k$ for all $k \ge 0$. $\square$

---

## 3. Coprimality, $2$-Adic Valuation, and Unconditional Polynomial-Query Recovery

**Lemma 3 (Greatest Common Divisors & Growth).**
1. For every integer $s \ge 1$, $\gcd(M_s, M_{s-1}) = 1$ and $M_{s-1} \ge (s - 1)!$.
2. For every integer $s \ge 1$, $\gcd(I_s, I_{s-1})$ is a power of $2$. Moreover, writing $s = 4m + r$ with $m \ge 0$ and $r \in \{0, 1, 2, 3\}$,
   $$v_2(I_{4m+r}) = m + \begin{cases} 0 & r \in \{0, 1\}, \\ 1 & r = 2, \\ 2 & r = 3, \end{cases}$$
   so $v_2(\gcd(I_s, I_{s-1})) \le s/4 + 1$ and $\dfrac{I_{s-1}}{\gcd(I_s, I_{s-1})} \ge \dfrac{\lfloor (s-1)/2 \rfloor!}{2^{s/4 + 1}}$.

*Proof.*
1. Keeping only the $j = s - 1$ term in $M_{s-1} = \sum_{j=0}^{s-1} \binom{s-1}{j}^2 j!$ gives $M_{s-1} \ge (s - 1)!$. For $p = 2$, induction on $M_s = 2s M_{s-1} - (s-1)^2 M_{s-2}$ gives $M_s \equiv s + 1 \pmod 2$ ($M_0 = 1, M_1 = 2$), so $2 \nmid \gcd(M_s, M_{s-1})$. For any odd prime $p$, in $M_p = \sum_{j=0}^p \binom{p}{j}^2 j!$ we have $p \mid \binom{p}{j}$ for $1 \le j \le p - 1$ and $p \mid p!$, so $M_p \equiv 1 = M_0 \pmod p$; also $M_{p+1} = 2(p+1) M_p - p^2 M_{p-1} \equiv 2 = M_1 \pmod p$. By induction on $m \ge 2$ using the recurrence mod $p$, $M_{m+p} \equiv M_m \pmod p$ for all $m \ge 0$. If $p \mid \gcd(M_s, M_{s-1})$, write $r = s \bmod p \in \{0, \dots, p-1\}$. If $r = 0$ then $p \mid M_0 = 1$, impossible; if $r = 1$ then $p \mid M_1 = 2$, impossible since $p$ is odd. If $2 \le r \le p - 1$, then $p \mid M_r, M_{r-1}$; since $p \nmid (k - 1)$ for all $2 \le k \le r$, downward induction via $(k-1)^2 M_{k-2} = 2k M_{k-1} - M_k$ gives $p \mid M_0 = 1$, contradiction.

2. Keeping only $j = \lfloor (s-1)/2 \rfloor$ in $I_{s-1}$ gives $I_{s-1} \ge (2j - 1)!! \ge j!$ (as $2i - 1 \ge i$ for $i \ge 1$). For any odd prime $p$, in $I_p = \sum_{j=0}^{(p-1)/2} \binom{p}{2j} (2j-1)!!$ every term with $j \ge 1$ has $1 \le 2j \le p - 1$ and hence $p \mid \binom{p}{2j}$, so $I_p \equiv 1 = I_0 \pmod p$; also $I_{p+1} = I_p + p I_{p-1} \equiv 1 = I_1 \pmod p$. Thus $I_{m+p} \equiv I_m \pmod p$ for all $m \ge 0$. If $p \mid \gcd(I_s, I_{s-1})$, let $r = s \bmod p$: $r \in \{0, 1\}$ gives $p \mid 1$, while $2 \le r \le p - 1$ yields $p \mid I_0 = 1$ by downward induction using $p \nmid (k - 1)$ for $2 \le k \le r$. Hence $\gcd(I_s, I_{s-1})$ is a power of $2$.

   For the exact $2$-adic valuation, $m = 0$ checks directly: $(I_0, I_1, I_2, I_3) = (1, 1, 2, 4)$ have $v_2 = (0, 0, 1, 2)$, and $I_4 = 10$ has $v_2 = 1$. Assume for $m \ge 1$ that $v_2(I_{4m}) = m$ (write $I_{4m} = 2^m u$ with $u$ odd) and $v_2(I_{4m-1}) \ge m + 1$. Then:
   - $I_{4m+1} = I_{4m} + 4m I_{4m-1} = 2^m u + 4m I_{4m-1}$; since $v_2(4m I_{4m-1}) \ge m + 3$, we have $v_2(I_{4m+1}) = m$.
   - $I_{4m+2} = I_{4m+1} + (4m+1) I_{4m} = 2^{m+1}(2m+1) u + 4m I_{4m-1}$; since $(2m+1)u$ is odd and $v_2(4m I_{4m-1}) \ge m + 3$, we have $v_2(I_{4m+2}) = m + 1$.
   - $I_{4m+3} = I_{4m+2} + (4m+2) I_{4m+1} = 2^{m+2}(2m+1) u + 4m(4m+3) I_{4m-1}$; since $v_2(4m(4m+3) I_{4m-1}) \ge m + 3 > m + 2$, we have $v_2(I_{4m+3}) = m + 2$ (which also satisfies $v_2(I_{4(m+1)-1}) \ge (m+1) + 1$).
   - $I_{4m+4} = I_{4m+3} + (4m+3) I_{4m+2}$ has $v_2(I_{4m+3}) = m + 2 > m + 1 = v_2((4m+3) I_{4m+2})$, so $v_2(I_{4m+4}) = m + 1$.

   By induction this holds for all $m \ge 0$. Checking each residue $s \bmod 4$ gives $v_2(\gcd(I_s, I_{s-1})) = \min(v_2(I_s), v_2(I_{s-1})) \le s/4 + 1$ for all $s \ge 1$. $\square$

**Lemma 4 (Unconditional Full-Rank Recovery).**
Let $(x_s, y_s)$ be either $(M_s, M_{s-1})$ or $(I_s, I_{s-1})$. Fix integers $b, D, s_0 \ge 1$, and set
$$S_{\max} := s_0 + (b + 1)\big(D + 2b^3(D + b) + 1\big) + D + 2.$$
Then the matrix $V$ with rows indexed by $s \in \{s_0, \dots, S_{\max}\}$ and columns indexed by $(j, d) \in \{0, \dots, b\} \times \{0, \dots, D\}$ with entry
$$V_{s,\, (j, d)} = s^d\, x_s^j\, y_s^{b - j}$$
has **full column rank $(b + 1)(D + 1)$ over $\mathbb{Q}$**.

*Proof.* Note that $r_s := x_s / y_s > 0$ for all $s \ge 1$ and satisfies the Riccati shift $r_{s+1} = \Phi_s(r_s) := \frac{\alpha(s) r_s + \beta(s)}{r_s}$, where:
- for $(M_s, M_{s-1})$: $\alpha(s) = 2(s + 1)$, $\beta(s) = -s^2$ ($\deg \alpha = 1, \deg \beta = 2$);
- for $(I_s, I_{s-1})$: $\alpha(s) = 1$, $\beta(s) = s$ ($\deg \alpha = 0, \deg \beta = 1$).

Suppose for contradiction that there exist $A_0, \dots, A_b \in \mathbb{Q}[s]$ of degree $\le D$, not all zero, such that $\sum_{j=0}^b A_j(s) x_s^j y_s^{b-j} = 0$ for all $s \in [s_0, S_{\max}]$. Clearing denominators in $\mathbb{Z}$, set $P(s, z) = \sum_{j=0}^b A_j(s) z^j \in \mathbb{Z}[s, z] \setminus \{0\}$, so $P(s, r_s) = 0$ for all $s \in [s_0, S_{\max}]$.

Factor $P(s, z) = c(s) \prod_{i=1}^t H_i(s, z)^{e_i}$ in the UFD $\mathbb{Z}[s, z]$, where $c(s) \in \mathbb{Z}[s] \setminus \{0\}$ has $\deg c \le D$, each $H_i \in \mathbb{Z}[s][z]$ is primitive and irreducible of $z$-degree $m_i \ge 1$, and $e_i \ge 1$. Clearly $t \le \sum m_i \le b$ and $\deg_s H_i \le D$. If $t = 0$, then $P(s, z) = c(s)$ has at most $D < S_{\max} - s_0 + 1$ roots, contradiction; thus $t \ge 1$.

For each $j \in [t]$, define
$$\widetilde{H}_j(s, z) := z^{m_j} H_j\big(s + 1, \Phi_s(z)\big) = \sum_{\ell=0}^{m_j} h_{j, \ell}(s + 1)\, \big(\alpha(s) z + \beta(s)\big)^\ell z^{m_j - \ell} \in \mathbb{Z}[s, z].$$
Since $(s, z) \mapsto (s + 1, \Phi_s(z))$ is invertible over $\mathbb{Q}(s, z)$ (with inverse $(s, z) \mapsto (s - 1, \beta(s - 1)/(z - \alpha(s - 1)))$), $\widetilde{H}_j$ is not the zero polynomial; moreover $\deg_z \widetilde{H}_j \le m_j$ and $\deg_s \widetilde{H}_j \le D + 2 m_j$.

Form a directed graph $\mathcal{D}$ on $[t]$ by placing an arc $i \to j$ whenever $\deg_z \widetilde{H}_j \ge 1$ and the Sylvester resultant $\mathrm{Res}_z(H_i(s, z), \widetilde{H}_j(s, z)) \in \mathbb{Z}[s]$ is identically zero.
- **Arc property:** If $i \to j$, then $H_i$ and $\widetilde{H}_j$ share a nonconstant factor in $\mathbb{Q}(s)[z]$. Since $H_i$ is irreducible over $\mathbb{Q}(s)$ and primitive in $\mathbb{Z}[s][z]$, Gauss's lemma implies $H_i(s, z) \mid \widetilde{H}_j(s, z)$ in $\mathbb{Z}[s, z]$. Consequently, for every integer $s \ge 1$, $H_i(s, r_s) = 0 \implies \widetilde{H}_j(s, r_s) = 0 \implies r_s^{m_j} H_j(s + 1, r_{s+1}) = 0 \implies H_j(s + 1, r_{s+1}) = 0$ (since $r_s > 0$).
- **Non-arc bound:** For any pair $(i, j)$ that is not an arc, let $B_{ij} := \{s \in [s_0, S_{\max} - 1] : H_i(s, r_s) = 0 \text{ and } H_j(s + 1, r_{s+1}) = 0\}$. If $\deg_z \widetilde{H}_j = 0$, then $\widetilde{H}_j \in \mathbb{Z}[s] \setminus \{0\}$ vanishes on $B_{ij}$, so $|B_{ij}| \le D + 2m_j \le 2b(D + b)$. If $m_j' := \deg_z \widetilde{H}_j \ge 1$, then by the universal Sylvester Bézout identity over $\mathbb{Z}[s]$, there exist $u, v \in \mathbb{Z}[s, z]$ such that $\mathrm{Res}_z(H_i, \widetilde{H}_j) = u H_i + v \widetilde{H}_j$; evaluating at $(s, r_s)$ for each $s \in B_{ij}$ gives $\mathrm{Res}_z(H_i, \widetilde{H}_j)(s) = u(s, r_s)\cdot 0 + v(s, r_s)\cdot 0 = 0$ unconditionally (with no leading-coefficient edge case). Since $\mathrm{Res}_z(H_i, \widetilde{H}_j) \in \mathbb{Z}[s] \setminus \{0\}$ has $s$-degree at most $m_j' D + m_i (D + 2 m_j) \le 2b(D + b)$, we again have $|B_{ij}| \le 2b(D + b)$.

For every $s \in [s_0, S_{\max}]$ with $c(s) \neq 0$, choose an index $i(s) \in [t]$ such that $H_{i(s)}(s, r_s) = 0$. Delete from the path $s_0 - (s_0 + 1) - \cdots - S_{\max}$ all vertices $s$ with $c(s) = 0$ (at most $D$ vertices) and all edges $(s, s + 1)$ whose endpoints survive and for which $(i(s), i(s+1))$ is not an arc of $\mathcal{D}$ (at most $t^2 \cdot 2b(D + b) \le 2b^3(D + b)$ edges). This leaves at most $1 + D + 2b^3(D + b)$ contiguous components containing at least $(S_{\max} - s_0 + 1) - D > b\big(1 + D + 2b^3(D + b)\big)$ vertices in total. By the pigeonhole principle, some contiguous component contains at least $b + 1$ consecutive integers $s_*, s_* + 1, \dots, s_* + b$. Since $t \le b$, there exist $s_* \le s' < s' + c \le s_* + b$ ($1 \le c \le b$) with $i(s') = i(s' + c)$, forming a directed cycle in $\mathcal{D}$.

Iterating the arc property around this cycle from $s'$ yields an irreducible polynomial $H := H_{i(s')}(s, z) = \sum_{\ell=0}^m h_\ell(s) z^\ell \in \mathbb{Z}[s, z]$ ($m \ge 1$, $h_m \in \mathbb{Z}[s] \setminus \{0\}$, $\deg h_m \le D$) such that
$$H(s' + k c,\, r_{s' + k c}) = 0 \qquad \text{for all } k \in \mathbb{Z}_{\ge 0}.$$
Write $r_s = p_s / q_s$ in lowest terms, where $q_s = y_s / \gcd(x_s, y_s)$. For every $k \ge 0$ with $h_m(s' + kc) \neq 0$, multiplying $H(s, p_s / q_s) = 0$ by $q_s^m$ shows $q_s \mid h_m(s) p_s^m$, hence $q_s \mid h_m(s)$ (as $\gcd(p_s, q_s) = 1$), so $q_s \le |h_m(s)| = O(s^D)$. This contradicts Lemma 3, since both $M_{s-1} \ge (s - 1)!$ and $I_{s-1} / \gcd(I_s, I_{s-1}) \ge \lfloor (s-1)/2 \rfloor! / 2^{s/4 + 1}$ grow super-exponentially in $s$. $\square$

*(Remark on polynomial-time execution: Since $V$ has dimensions $\mathrm{poly}(b, D) \times (b+1)(D+1)$ and integer entries of bit-length $O(b S_{\max} \log S_{\max}) = \mathrm{poly}(b, D)$, exact Gaussian elimination on $V^{\mathsf T}$ selects a subset $S \subseteq \{s_0, \dots, S_{\max}\}$ of size $(b + 1)(D + 1)$ for which the square submatrix $V_S$ is invertible over $\mathbb{Q}$. Given the oracle outputs $\mu(G_s)$ for $s \in S$ (each on $v = O(n_0 + b S_{\max}) = \mathrm{poly}(b, D)$ vertices, hence of bit-length $O(v \log v)$), Bareiss fraction-free elimination solves $V_S \mathbf{c} = \mathbf{y}_S$ in deterministic $\mathrm{poly}(b, D)$ time and bit-length.)*

---

## 4. Proof for Bipartite Permutation Graphs & Interval Bigraphs

**Theorem 1.** $\mathrm{PairEval} \le_T^{\mathrm{poly}} \#\mathrm{Matchings}(\mathrm{Bipartite\ Permutation})$ and $\mathrm{PairEval} \le_T^{\mathrm{poly}} \#\mathrm{Matchings}(\mathrm{Interval\ Bigraph})$. Hence counting all matchings is $\#\mathsf{P}$-complete on both classes.

*Proof.* Fix a $\mathrm{PairEval}$ instance with $N = 2p$, $h \ge 1$, $S, T \in \mathcal{S}_{N, p}$, and $(M_r, H_r) \in \mathcal{P}_N$ ($1 \le r \le h$). Let $B$ be the independent-layer bipartite graph of Section 1 on $n_0 = 4ph$ vertices with layers $C_0, \dots, C_{2h}$, first cuts $M_r$ (between $C_{2r-2}$ and $C_{2r-1}$), and **complemented** second cuts $\mathbf{1} - H_r$ (between $C_{2r-1}$ and $C_{2r}$). Its bipartition is $X = \bigcup_{a \text{ even}} C_a$ and $Y = \bigcup_{a \text{ odd}} C_a$.

We attach $h' := h + 1$ disjoint probe pairs $(P_r, Q_r)$ for $r = 0, 1, \dots, h$, each with $|P_r| = |Q_r| = s$ independent vertices, $P_r \subseteq Y$, $Q_r \subseteq X$, and complete bipartite edges $P_r \times Q_r$, $P_r \times A_r$, $Q_r \times B_r$ (and no other edges incident to probes), where:
- For $r = 0$ (new boundary probe covering $C_0$): $A_0 := C_0 \subseteq X$, $B_0 := \emptyset \subseteq Y$.
- For $1 \le r \le h$ (exact probes of `arXiv:2609.18132v1` §9): $A_r := C_{2r} \subseteq X$, $B_r := C_{2r-1} \subseteq Y$.

Denote the resulting simple unweighted bipartite graph by $G_s$. Notice that $\{A_r\}_{r=0}^h$ partitions $X$ and $\{B_r\}_{r=0}^h$ partitions $Y$ — so **every vertex of $B$ belongs to exactly one probe neighborhood**.

**Step 1: Bipartite permutation & interval bigraph representations.**
Writing $a_i := v_{2r-2, i}$, $b_i := v_{2r-1, i}$, $c_i := v_{2r, i}$ within pair $r$ (`arXiv:2609.18132v1` §9, `eq:monotone-top-block`–`eq:monotone-swaps`), start from the ordinary blocks
$$T_r = (b_{N-1}, a_{N-1}, \dots, b_0, a_0), \qquad D_r = (b_{N-1}, c_{N-1}, \dots, b_0, c_0),$$
and apply the single adjacent transposition $(a_{i+1}, b_i)$ in $T_r$ if $M_r = V_i$, $(b_i, a_i)$ in $T_r$ if $M_r = Z_i$, $(c_{i+1}, b_i)$ in $D_r$ if $H_r = V_i^{\mathsf T}$, or $(b_i, c_i)$ in $D_r$ if $H_r = Z_i^{\mathsf T}$. Define the upper and lower linear orders (putting each $P_r, Q_r$ in the same internal order on both lines, then deleting unwanted boundary vertices from $C_0, C_{2h}$):
$$\text{Upper:}\quad P_0, Q_0,\; T_1, P_1, Q_1,\; T_2, P_2, Q_2,\; \dots,\; T_h, P_h, Q_h,\; v_{2h, N-1}, \dots, v_{2h, 0},$$
$$\text{Lower:}\quad Q_0, v_{0, N-1}, \dots, v_{0, 0}, P_0,\; Q_1, D_1, P_1,\; Q_2, D_2, P_2,\; \dots,\; Q_h, D_h, P_h.$$
Check every crossing:
- Within pairs $r = 1, \dots, h$, the cuts between original layers and probe pairs $P_r, Q_r$ are identical to `arXiv:2609.18132v1` Lemma `lem:monotone-representation`: cut $2r - 1$ realizes $M_r$, cut $2r$ realizes $\mathbf{1} - H_r$, $P_r \times Q_r$, $P_r \times C_{2r}$, and $Q_r \times C_{2r-1}$ are complete, and no other edges occur (each layer and each probe block has consistent internal order on both lines, hence is independent).
- For $r = 0$: $P_0$ precedes $Q_0$ on the upper line and follows $Q_0$ on the lower line ($P_0 \times Q_0$ complete); $P_0$ precedes $C_0$ on the upper line and follows $C_0$ on the lower line ($P_0 \times C_0$ complete); $Q_0$ precedes $C_0$ on both lines (no edges); both $P_0$ and $Q_0$ precede all remaining vertices $C_1, \dots, C_{2h}, P_1, Q_1, \dots, P_h, Q_h$ on both lines (no other edges).

Hence the diagram is a valid bipartite permutation representation of $G_s$ (with vertices ordered by their upper endpoints forming a strong ordering $x_1 < \dots < x_m$ of $X$ and $y_1 < \dots < y_m$ of $Y$).

*Interval bigraph representation (explicit, self-contained):* In any bipartite permutation strong ordering $(x_1 < \dots < x_m,\, y_1 < \dots < y_m)$, if $x_i y_j, x_i y_k \in E$ with $j < k$ and $j < \ell < k$, then $x_i y_\ell \in E$ (for if $x_i$ crosses $y_j$ and $y_k$ between the two lines, then $y_\ell$, sitting strictly between $y_j$ and $y_k$ on both lines, must also be crossed by $x_i$). Moreover, for $s \ge 1$ every $x_i \in X$ has nonempty neighborhood $N(x_i) = \{y_j : \ell_i \le j \le r_i\}$. Setting $I(y_j) := [j, j]$ for $y_j \in Y$ and $I(x_i) := [\ell_i, r_i]$ for $x_i \in X$ gives $I(x_i) \cap I(y_j) \neq \emptyset \iff \ell_i \le j \le r_i \iff x_i y_j \in E(G_s)$, explicitly exhibiting $G_s$ as an interval bigraph (bipartite permutation graphs are in fact equivalently proper interval bigraphs).

**Step 2: Matching decomposition & evaluation at $(s, M_s, M_{s-1}) = (-1, 1, 0)$.**
Fix any integer $s \ge s_0 := 2p$. Every matching of $G_s$ restricts to a matching of $B$ together with pairwise disjoint subsets $X_r \subseteq A_r$ and $Y_r \subseteq B_r$ (disjoint from the matched vertices of $B$) matched into $P_r$ and $Q_r$, respectively. Since $|X_r| \le |A_r| \le 2p \le s$ and $|Y_r| \le |B_r| \le 2p \le s$, the number of extensions through probe pair $r$ is $(s)_{|X_r|} (s)_{|Y_r|} M_{s - |X_r|, s - |Y_r|}$. By Lemma 1(1),
$$\mu(G_s) = \sum_{\substack{X_r \subseteq A_r,\, Y_r \subseteq B_r}} \mu\!\left(B - \bigcup_{r=0}^h (X_r \cup Y_r)\right) \prod_{r=0}^h \Big(P_{|X_r|, |Y_r|}(s) M_s + R_{|X_r|, |Y_r|}(s) M_{s-1}\Big).$$
Expanding the product expresses $\mu(G_s) = \sum_{j=0}^{h'} A_j(s) M_s^j M_{s-1}^{h' - j}$ for all $s \ge s_0$, where $A_j \in \mathbb{Z}[s]$ have degree at most $D := \sum_{r=0}^h (|A_r| + |B_r| + 1) = n_0 + h + 1 = 4ph + h + 1$.

Applying Lemma 4 with $b = h' = h + 1$, $D = 4ph + h + 1$, and $s_0 = 2p$, we recover $A_{h'}(s)$ in exact polynomial time using $(h' + 1)(D + 1)$ unweighted $\#\mathrm{Matchings}$ queries $\mu(G_s)$ with $s \le S_{\max} = \mathrm{poly}(p, h)$. Setting $s = -1$ picks out the coefficient of $M_s^{h'}$ (where $M_s = 1, M_{s-1} = 0$), so by Lemma 1(2):
$$A_{h'}(-1) = \sum_{X_r \subseteq A_r,\, Y_r \subseteq B_r} \mu\!\left(B - \bigcup_{r=0}^h (X_r \cup Y_r)\right) \prod_{r=0}^h f_{|X_r|, |Y_r|}.$$

**Step 3: Exact cancellation to $(-1)^{ph} Z$.**
Recall that $f_{a, b} = \sum_{j=0}^{\min(a, b)} \binom{a}{j} \binom{b}{j} j!\, (-1)^j (-1)^{a - j} (-1)^{b - j}$ is the total weight of all matchings on a complete bipartite graph between $a$ vertices of $A_r$ and $b$ vertices of $B_r$ in which every edge has weight $-1$ and every unmatched vertex has weight $-1$. Thus $A_{h'}(-1)$ equals the sum, over all partial matchings $M$ of $K_{X, Y}$ (with edge weight $w_B(xy) = \mathbf{1}[xy \in E(B)] - \sum_{r=0}^h \mathbf{1}[x \in A_r, y \in B_r]$) and all choices of unmatched vertices $v \in V(B) \setminus V(M)$, of:
$$\left(\prod_{e \in M} w_B(e)\right) \prod_{v \in V(B) \setminus V(M)} \big(1 + (-1)\big).$$
Since every vertex $v \in V(B)$ lies in exactly one set $A_r$ or $B_r$, leaving $v$ unmatched contributes weight $1 + (-1) = 0$! Hence **only perfect matchings** of $K_{X, Y}$ survive. For every pair $(x, y) \in X \times Y$:
- on each first cut $C_{2r-2} \times C_{2r-1}$ ($1 \le r \le h$), $w_B(xy) = M_{r}(x, y)$ (unchanged, as $A_r, B_r$ do not both meet this cut);
- on each second cut $C_{2r-1} \times C_{2r}$ ($1 \le r \le h$), $w_B(xy) = (1 - H_r(x, y)) - 1 = -H_r(x, y)$;
- on all nonconsecutive pairs, $w_B(xy) = 0$.

Every surviving perfect matching uses exactly $p$ edges on each of the $h$ second cuts, so every surviving term carries sign $(-1)^{ph}$. Therefore
$$(-1)^{ph} A_{h'}(-1) = Z.$$
Since $S_{\max} = \mathrm{poly}(p, h)$ and all query sizes and bit-lengths are polynomial in $p + h$, this gives a deterministic polynomial-time Turing reduction from $\mathrm{PairEval}$. By `arXiv:2609.18132v1` Theorem `thm:word-hard`, counting all matchings is $\#\mathsf{P}$-complete on bipartite permutation graphs and interval bigraphs. $\square$

---

## 5. Proof for Proper (Unit) Interval Graphs & Interval Graphs

**Theorem 2.** $\mathrm{PairEval} \le_T^{\mathrm{poly}} \#\mathrm{Matchings}(\mathrm{Proper\ Interval})$ and $\mathrm{PairEval} \le_T^{\mathrm{poly}} \#\mathrm{Matchings}(\mathrm{Interval})$. Hence counting all matchings is $\#\mathsf{P}$-complete on both classes.

*Proof.* Fix a $\mathrm{PairEval}$ instance with $N = 2p$, $h \ge 1$, $S, T \in \mathcal{S}_{N, p}$, and $(M_r, H_r) \in \mathcal{P}_N$. Take the exact equal-length interval construction of `arXiv:2609.18132v1` §10: set $\delta := 1000(h+1)$, $\Lambda := (N+2)\delta$, initial offsets $a_v^{(0)} := (v+1)\delta$, and across each pair $r = 1, \dots, h$ with input/middle/output profiles $(a, b, c)$, put ordinary $c := a$, $b_v := \lfloor (a_v + a_{v+1})/2 \rfloor$ ($v < N-1$), $b_{N-1} := a_{N-1} + \delta/2$, modifying only $(b_i, c_{i+1}) = (a_{i+1}+1, a_{i+1}+2)$ for $(V_i, L)$, $(b_i, c_i) = (a_i-1, a_i-2)$ for $(Z_i, L)$, $(b_i, c_{i+1}) = (a_{i+1}-1, a_{i+1}-2)$ for $(U, V_i^{\mathsf T})$, or $(b_i, c_i) = (a_i+1, a_i+2)$ for $(U, Z_i^{\mathsf T})$. Assigning intervals $I_{j, v} = [j\Lambda + a_v^{(j)},\, (j+1)\Lambda + a_v^{(j)}]$ (deleting unwanted boundary vertices in $C_0, C_{2h}$) yields $2h + 1$ clique layers $C_0, \dots, C_{2h}$ ($n_0 = 4ph$ retained vertices) with first cuts $\mathbf{1} - M_r$ and second cuts $H_r$. Now attach $b := h + 1$ pairwise disjoint probe cliques $Q_0, \dots, Q_h$, each consisting of $s$ identical copies of $[(2j+1)\Lambda, (2j+2)\Lambda]$ ($0 \le j \le h$). The original neighborhood of $Q_j$ is $A_j := C_{2j} \cup C_{2j+1}$ for $0 \le j < h$ and $A_h := C_{2h}$, so $\{A_j\}_{j=0}^h$ **partitions all of $V(B)$** (every layer belongs to exactly one probe neighborhood). Write $U_s$ for this unweighted unit interval graph (hence also an interval graph).

Fix any integer $s \ge s_0 := 4p$ (so $|A_j| \le 4p \le s$ for all $j$). Every matching of $U_s$ fixes a matching of $B$ and pairwise disjoint subsets $X_j \subseteq A_j$ matched into $Q_j$, with $(s)_{|X_j|} I_{s - |X_j|}$ extensions through $Q_j$. By Lemma 2(1),
$$\mu(U_s) = \sum_{X_j \subseteq A_j} \mu\!\left(B - \bigcup_{j=0}^h X_j\right) \prod_{j=0}^h \Big(P_{|X_j|}(s) I_s + R_{|X_j|}(s) I_{s-1}\Big) = \sum_{j=0}^{b} A_j(s) I_s^j I_{s-1}^{b - j}$$
for all $s \ge s_0$, where $A_j \in \mathbb{Z}[s]$ have degree at most $D := \sum_{j=0}^h \lceil |A_j| / 2 \rceil \le 2ph + h + 1$.

Applying Lemma 4 with $(x_s, y_s) = (I_s, I_{s-1})$, $b = h + 1$, $D = 2ph + h + 1$, and $s_0 = 4p$, we recover $A_0(s), \dots, A_b(s)$ in exact polynomial time from $(b + 1)(D + 1)$ unweighted queries $\mu(U_s)$ with $s \le S_{\max} = \mathrm{poly}(p, h)$. Evaluating at $(s, I_s, I_{s-1}) = (-1, 1, 1)$ computes $\sum_{j=0}^b A_j(-1)$, which by Lemma 2(2) equals
$$\sum_{j=0}^b A_j(-1) = \sum_{X_j \subseteq A_j} \mu\!\left(B - \bigcup_{j=0}^h X_j\right) \prod_{j=0}^h g_{|X_j|}.$$
Here $g_k = \sum_{r=0}^{\lfloor k/2 \rfloor} \binom{k}{2r} (2r - 1)!!\, (-1)^r (-1)^{k - 2r}$ is the total weight of all matchings on $K_k$ with edge weight $-1$ and unmatched-vertex weight $-1$. Expanding gives the sum over all partial matchings $M$ of $K_{V(B)}$ (with edge weight $w_B(uv) = \mathbf{1}[uv \in E(B)] - \sum_{j=0}^h \mathbf{1}[u, v \in A_j]$) weighted by $\prod_{v \in V(B) \setminus V(M)} (1 + (-1))$.

Since every vertex of $B$ belongs to a unique $A_j$, every unmatched vertex contributes factor $0$, so only perfect matchings survive. Each probe set $A_j$ ($0 \le j < h$) equals $C_{2j} \cup C_{2j+1}$, so it covers the two intralayer cliques $C_{2j}, C_{2j+1}$ and the first cut $C_{2j} \times C_{2j+1}$ (and $A_h = C_{2h}$ covers the last intralayer clique), while no $A_j$ touches any second cut $C_{2j+1} \times C_{2j+2}$. Thus all intralayer edges cancel ($1 - 1 = 0$), every first cut $\mathbf{1} - M_r$ becomes $-M_r$, every second cut $H_r$ stays $H_r$, and no other edges exist. Every surviving perfect matching uses $p$ edges on each of the $h$ first cuts, so
$$(-1)^{ph} \sum_{j=0}^b A_j(-1) = Z.$$
Since all query sizes, query counts, and intermediate bit-lengths are polynomial in $p + h$, this gives a deterministic polynomial-time Turing reduction $\mathrm{PairEval} \le_T^{\mathrm{poly}} \#\mathrm{Matchings}(\mathrm{Proper\ Interval})$, and hence also for interval graphs. By `arXiv:2609.18132v1` Theorem `thm:word-hard`, counting all matchings is $\#\mathsf{P}$-complete on both classes. $\square$

---

## 6. Verification & Scope Notes

- **What is proved unconditionally here:** $\mathrm{PairEval} \le_T^{\mathrm{poly}} \#\mathrm{Matchings}(\mathcal{C})$ for all four classes $\mathcal{C} \in \{\text{bipartite permutation}, \text{interval bigraph}, \text{proper interval}, \text{interval}\}$ (Lemmas 1–4, Theorems 1–2), with explicit representations in every class.
- **Explicit prerequisite invoked:** $\#\mathsf{P}$-hardness of $\mathrm{PairEval}$ from `arXiv:2609.18132v1` (Theorem `thm:word-hard`, Sep. 16, 2026 preprint, not yet peer-reviewed).
- **What is not claimed:** Does not address approximate counting (FPRAS / switch-chain mixing), fixed-size matching counts $\mu_k(G)$ beyond what follows via $\#\mathrm{PM}$, or non-interval / non-permutation superclasses (already settled or separate).
- **Exact computation (`verify.py`, pure stdlib, zero floats/complex/`ast.Div`, run under `-B -W error -u`):** verifies Lemmas 1–3, Lemma 4 full-rank matrices, and end-to-end Theorems 1–2 directly on constructed bipartite permutation / interval bigraph / unit interval graphs covering ordinary and all four special gates $\mathsf{R}_i, \mathsf{D}_i, \mathsf{B}_i, \mathsf{E}_i$.
