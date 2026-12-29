# Disproof of the All-Distributions Average-Case Subjective PAR Conjecture for Yao's Millionaires Problem (`arXiv:0910.5714v2`)

## 1. Exact Setup and Definitions (from `apfq-arxiv-v2.tex`)

Let $k \ge 1$ and $n := 2^k$. Write $[n] := \{0, 1, \ldots, n - 1\}$.

1. **Yao's Millionaires Problem ($\mathrm{2MP}_k$, L800–806):**
   Two parties hold private inputs $x_1, x_2 \in [n]$ and compute $f : [n] \times [n] \to \{1, 2\}$ defined by
   $$f(x_1, x_2) = \begin{cases} 1 & \text{if } x_1 \ge x_2, \\ 2 & \text{if } x_1 < x_2 \end{cases}$$
   (breaking ties lexicographically in favor of party $1$).

2. **Deterministic communication protocols and tilings (L423–425, L470–515):**
   Every deterministic communication protocol $P$ computing $f$ induces a partition (tiling) of $[n] \times [n]$ into pairwise disjoint monochromatic rectangles. For each $(x_1, x_2) \in [n]^2$, write $R^P(x_1, x_2) = A \times B$ for the unique rectangle in this tiling containing $(x_1, x_2)$.

3. **Ideal and induced $j$-partitions (L662–690):**
   For a region $R \subseteq [n]^2$:
   - Its $1$-partition consists of the row slices $R_{x_1} := \{x_1\} \times \{x_2 \in [n] : (x_1, x_2) \in R\}$.
   - Its $2$-partition consists of the column slices $R^{x_2} := \{x_1 \in [n] : (x_1, x_2) \in R\} \times \{x_2\}$.

   Let $R^I_j(x_1, x_2)$ be the rectangle containing $(x_1, x_2)$ in the $j$-ideal monochromatic partition (obtained by $j$-partitioning the maximal monochromatic regions $f^{-1}(1)$ and $f^{-1}(2)$), and let $R^P_j(x_1, x_2)$ be the rectangle containing $(x_1, x_2)$ in the $j$-induced tiling of $P$ (obtained by $j$-partitioning each rectangle of $P$).

4. **Cardinality and average-case subjective PAR (L611–613, L724–738):**
   The size $|R|$ of a region $R \subseteq [n]^2$ is its **cardinality** (number of pairs in $R$; note Section `sec-discussion`, L1301–1326, explicitly distinguishes and rejects replacing $|R|$ with probability mass $\Pr_D(R)$). For any probability distribution $D$ over $[n]^2$ and any deterministic protocol $P$ computing $f$,
   $$\mathsf{PAR}_j(P, D) := \mathbb{E}_{(x_1, x_2) \sim D}\!\left[\frac{|R^I_j(x_1, x_2)|}{|R^P_j(x_1, x_2)|}\right] \quad (j \in \{1, 2\}),$$
   $$\mathsf{PAR}_{\mathrm{subj}}(P, D) := \max\!\left\{\mathsf{PAR}_1(P, D),\; \mathsf{PAR}_2(P, D)\right\},$$
   $$\mathsf{PAR}_{\mathrm{subj}}(\mathrm{2MP}_k, D) := \min_{P} \mathsf{PAR}_{\mathrm{subj}}(P, D),$$
   where the minimum ranges over **all** deterministic communication protocols $P$ computing $\mathrm{2MP}_k$ (with no bound on communication complexity).

5. **Conjecture (`apfq-arxiv-v2.tex` L95–101, L286–296, L1349–1352):**
   Having proved that the bisection protocol achieves $\mathsf{PAR}_{\mathrm{subj}}(\mathrm{2MP}_k, U_k) \le \frac{k}{2} + 1$ for the uniform distribution $U_k$ on $[n]^2$ (Theorem `thm:mp-bp-spar`, L871–875), the authors conjecture that this upper bound (and more generally a linear-in-$k$ bound $O(k)$) is achievable for **every** probability distribution $D$ over $[n]^2$. *(Note L1309 explicitly considers correlated joint distributions $D$ on $[n]^2$.)*

---

## 2. Main Theorem (Disproof)

**Theorem 1.** *Let $k \ge 2$, $n = 2^k$, and let $D_k$ be the uniform distribution on the diagonal $\Delta_n := \{(i, i) : i \in [n]\}$, i.e., $D_k(i, i) = 1/n$ for all $i \in [n]$ and $D_k(x_1, x_2) = 0$ for $x_1 \neq x_2$. Then for **every** deterministic communication protocol $P$ computing $\mathrm{2MP}_k$,*
$$\mathsf{PAR}_{\mathrm{subj}}(P, D_k) > \frac{2^{k/2}}{32} = 2^{k/2 - 5}.$$
*In particular:*
1. *For every $k \ge 18$, $\mathsf{PAR}_{\mathrm{subj}}(\mathrm{2MP}_k, D_k) > \frac{k}{2} + 1$ (e.g., at $k = 18$, $2^{k/2 - 5} = 16 > 10$).*
2. *For every constant $C > 0$, $\mathsf{PAR}_{\mathrm{subj}}(\mathrm{2MP}_k, D_k) > Ck$ for all sufficiently large $k$.*
3. *For every fixed $\varepsilon \in (0, 1)$, the **full-support** distribution $D_{k,\varepsilon} := (1 - \varepsilon)D_k + \varepsilon U_k$ satisfies $\mathsf{PAR}_{\mathrm{subj}}(P, D_{k,\varepsilon}) > (1 - \varepsilon)\,2^{k/2 - 5}$ for all $k \ge 2$ and all deterministic protocols $P$ (exceeding $\frac{k}{2} + 1$ for all $k \ge 20$ when $\varepsilon = 1/2$).*

### Proof

Fix $k \ge 2$, let $n = 2^k \ge 4$, and let $P$ be any deterministic communication protocol computing $\mathrm{2MP}_k$. For each $i \in [n]$, write $R^P(i, i) = A_i \times B_i$, where $A_i, B_i \subseteq [n]$. Since $(i, i) \in A_i \times B_i$, we have $i \in A_i$ and $i \in B_i$, so $|A_i| \ge 1$ and $|B_i| \ge 1$.

**Step 1 (Pairwise disjointness).**
For any $i, j \in [n]$ with $i < j$, we claim $(A_i \times B_i) \cap (A_j \times B_j) = \emptyset$. Indeed, since the tiling induced by $P$ is a partition of $[n]^2$, a nonempty intersection would force $A_i \times B_i = A_j \times B_j =: A \times B$. Then $i \in A$ and $j \in B$, so $(i, j) \in A \times B$. Because $i < j$, we have $f(i, j) = 2 \neq 1 = f(i, i)$, contradicting monochromaticity of $A \times B$. Hence the $n$ rectangles $\{A_i \times B_i : i \in [n]\}$ are pairwise disjoint subsets of $[n]^2$.

**Step 2 (Ideal and induced slice sizes).**
For each $i \in [n]$, since $f(i, i) = 1$, the maximal monochromatic region containing $(i, i)$ is $f^{-1}(1) = \{(x_1, x_2) \in [n]^2 : x_1 \ge x_2\}$. Therefore:
- $R^I_1(i, i) = \{i\} \times \{0, 1, \ldots, i\}$, so $|R^I_1(i, i)| = i + 1$, while $R^P_1(i, i) = \{i\} \times B_i$, so $|R^P_1(i, i)| = |B_i|$.
- $R^I_2(i, i) = \{i, i+1, \ldots, n-1\} \times \{i\}$, so $|R^I_2(i, i)| = n - i$, while $R^P_2(i, i) = A_i \times \{i\}$, so $|R^P_2(i, i)| = |A_i|$.

*(Remark: if ties were broken in favor of party $2$, then $f(i, i) = f(j, j) = 2 \neq 1 = f(j, i)$ for $i < j$, giving the exact same disjointness with $|R^I_1(i, i)| = n - i$ and $|R^I_2(i, i)| = i + 1$, leaving all bounds below identical.)*

**Step 3 (Markov + AM–GM volume bound).**
Define
$$\bar{T} := \frac{\mathsf{PAR}_1(P, D_k) + \mathsf{PAR}_2(P, D_k)}{2},$$
so that $\mathsf{PAR}_{\mathrm{subj}}(P, D_k) = \max\{\mathsf{PAR}_1(P, D_k), \mathsf{PAR}_2(P, D_k)\} \ge \bar{T}$. Since every summand is strictly positive, $\bar{T} > 0$, and
$$\frac{1}{n} \sum_{i=0}^{n-1} \frac{i + 1}{|B_i|} + \frac{1}{n} \sum_{i=0}^{n-1} \frac{n - i}{|A_i|} = \mathsf{PAR}_1(P, D_k) + \mathsf{PAR}_2(P, D_k) = 2\bar{T}.$$
Let $I := \{i \in \mathbb{Z} : n/4 \le i \le 3n/4 - 1\}$. Because $k \ge 2$, $4 \mid n$ and $|I| = n/2 \ge 2$. For every $i \in I$,
$$i + 1 \ge \frac{n}{4} + 1 > \frac{n}{4} \qquad \text{and} \qquad n - i \ge \frac{n}{4} + 1 > \frac{n}{4}.$$
Substituting these strict inequalities (on the nonempty set $I$, with $|A_i|, |B_i| \ge 1$) gives
$$\frac{1}{4} \sum_{i \in I} \left(\frac{1}{|A_i|} + \frac{1}{|B_i|}\right) < \frac{1}{n} \sum_{i \in I} \left(\frac{n - i}{|A_i|} + \frac{i + 1}{|B_i|}\right) \le 2\bar{T}.$$
Multiplying by $4$ yields
$$\sum_{i \in I} \left(\frac{1}{|A_i|} + \frac{1}{|B_i|}\right) < 8\bar{T}.$$
Define
$$S := \left\{i \in I : \frac{1}{|A_i|} + \frac{1}{|B_i|} \ge \frac{32\bar{T}}{n}\right\}, \qquad J := I \setminus S.$$
By Markov's inequality,
$$|S| \cdot \frac{32\bar{T}}{n} \le \sum_{i \in S} \left(\frac{1}{|A_i|} + \frac{1}{|B_i|}\right) \le \sum_{i \in I} \left(\frac{1}{|A_i|} + \frac{1}{|B_i|}\right) < 8\bar{T}.$$
Dividing by $32\bar{T}/n > 0$ gives $|S| < n/4$, and therefore
$$|J| = |I| - |S| > \frac{n}{2} - \frac{n}{4} = \frac{n}{4} > 0.$$
For every $i \in J$, the AM–GM inequality gives
$$\frac{2}{\sqrt{|A_i|\,|B_i|}} \le \frac{1}{|A_i|} + \frac{1}{|B_i|} < \frac{32\bar{T}}{n},$$
so $\sqrt{|A_i|\,|B_i|} > \frac{n}{16\bar{T}}$, and squaring both sides (both positive) yields
$$|A_i \times B_i| = |A_i|\,|B_i| > \frac{n^2}{256\,\bar{T}^2}.$$
By Step 1, the rectangles $\{A_i \times B_i : i \in J\}$ are pairwise disjoint subsets of $[n]^2$, which has cardinality $n^2$. Since $J$ is nonempty,
$$n^2 \ge \sum_{i \in J} |A_i \times B_i| > |J| \cdot \frac{n^2}{256\,\bar{T}^2} > \frac{n}{4} \cdot \frac{n^2}{256\,\bar{T}^2} = \frac{n^3}{1024\,\bar{T}^2}.$$
Multiplying both sides by $1024\,\bar{T}^2 / n^2 > 0$ gives $1024\,\bar{T}^2 > n = 2^k$, i.e., $\bar{T}^2 > 2^{k - 10}$, and taking positive square roots yields
$$\mathsf{PAR}_{\mathrm{subj}}(P, D_k) \ge \bar{T} > 2^{k/2 - 5} = \frac{2^{k/2}}{32}.$$

**Consequences (1)–(3).**
1. For $k \ge 18$, $\bar{T}^2 > 2^{k-10} > \left(\frac{k}{2} + 1\right)^2$ is equivalent to $2^k > 256(k + 2)^2$. At $k = 18$, $2^{18} = 262{,}144 > 102{,}400 = 256 \cdot 20^2$. For the induction step ($k \ge 18$), $2^{k+1} = 2 \cdot 2^k > 2 \cdot 256(k+2)^2 > 256(k+3)^2$ since $2(k+2)^2 - (k+3)^2 = k^2 + 2k - 1 > 0$ for all $k \ge 1$.
2. For any constant $C > 0$, $2^{k - 10} / (C^2 k^2) \to \infty$ as $k \to \infty$, so $\bar{T} > Ck$ for all sufficiently large $k$.
3. For any $\varepsilon \in (0, 1)$, since every summand $|R^I_j(x_1, x_2)|/|R^P_j(x_1, x_2)| \ge 1 > 0$, we have $\mathsf{PAR}_j(P, D_{k,\varepsilon}) \ge (1 - \varepsilon)\,\mathsf{PAR}_j(P, D_k)$ for each $j \in \{1, 2\}$, hence $\mathsf{PAR}_{\mathrm{subj}}(P, D_{k,\varepsilon}) \ge \frac{1}{2}(\mathsf{PAR}_1(P, D_{k,\varepsilon}) + \mathsf{PAR}_2(P, D_{k,\varepsilon})) \ge (1 - \varepsilon)\,\bar{T} > (1 - \varepsilon)\,2^{k/2 - 5}$. For $\varepsilon = 1/2$, $\left((1-\varepsilon)\bar{T}\right)^2 > 2^{k-12} > ((k+2)/2)^2$ holds whenever $2^k > 1024(k+2)^2$; at $k = 20$, $2^{20} = 1{,}048{,}576 > 495{,}616 = 1024 \cdot 22^2$, and the same induction step $2(k+2)^2 > (k+3)^2$ holds for all $k \ge 20$. $\square$

---

## 3. Corollaries & Remarks

- **Randomized protocols:** By linearity of expectation and the stronger average bound $\frac{1}{2}(\mathsf{PAR}_1(P_r, D_k) + \mathsf{PAR}_2(P_r, D_k)) > 2^{k/2 - 5}$ proved in Step 3, for any public-coin randomized protocol (a probability distribution $\nu$ over deterministic protocols $P_r$ computing $\mathrm{2MP}_k$),
  $$\max_{j \in \{1, 2\}} \mathbb{E}_{r \sim \nu}[\mathsf{PAR}_j(P_r, D_k)] \ge \mathbb{E}_{r \sim \nu}\!\left[\frac{\mathsf{PAR}_1(P_r, D_k) + \mathsf{PAR}_2(P_r, D_k)}{2}\right] > 2^{k/2 - 5}.$$
- **Public-Good Problem ($\mathrm{PG}_k$, $c = 2^k - 1$):** Per `apfq-arxiv-v2.tex` Section `ssec:pg` (L949–951), the bijection $(x_1, x_2) \mapsto (x_1, 2^k - 1 - x_2)$ preserves monochromatic rectangles, slices, and cardinalities and maps $\mathrm{2MP}_k$ to $\mathrm{PG}_k$. Thus the anti-diagonal distribution $D_{\mathrm{PG}, k} = \mathrm{Unif}(\{(i, 2^k - 1 - i) : i \in [n]\})$ (and its full-support mixture $(1 - \varepsilon)D_{\mathrm{PG}, k} + \varepsilon U_k$) yields the exact same $> 2^{k/2 - 5}$ lower bound for $\mathrm{PG}_k$.
- **Note on correctness on $\mathrm{supp}(D)$ only:** For the full-support distribution $D_{k,\varepsilon}$ ($\varepsilon \in (0,1)$), $\mathrm{supp}(D_{k,\varepsilon}) = [n]^2$, so the lower bound applies even if protocol correctness is only demanded on the support of the distribution.
- **Note on narrower variants not claimed in the conjecture:**
  1. For $\mathrm{2SPA}_k$ (second-price Vickrey auction), the ascending-price English auction induces the ideal monochromatic partition (Observation `obs_privacy=maximal`), achieving worst-case objective and subjective PAR $= 1$ (hence average-case PAR $= 1$ for *every* distribution $D$) when communication complexity is unbounded ($\Omega(2^k)$ bits). Whether an $O(k)$-communication protocol achieves $O(k)$ average-case PAR for all $D$ on $\mathrm{2SPA}_k$ is a separate question.
  2. Whether $\mathrm{2MP}_k$ admits $O(k)$ average-case subjective PAR when $D$ is restricted to **independent product** distributions $D = \mu_1 \times \mu_2$ is also a separate narrower question (the conjecture at L99–101, L291–296, L1349–1352 quantifies over all probability distributions on $[n]^2$, matching L725 and L1309).
