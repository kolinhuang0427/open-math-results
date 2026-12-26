# Disproof of Bender–Williamson (1998), p. 9 Conjecture on Theorem 3.2 Nets

We refute the conjecture on p. 9 of Edward A. Bender and S. Gill Williamson, *Periodic Sorting Using Minimum Delay, Recursively Constructed Merging Networks*, *Electron. J. Combin.* **5** (1998), `#R5`, 21 pp. (`doi:10.37236/1343`), which asserts that every network obtained by Theorem 3.2 is a $k$-pass periodic sorter whenever $|\sigma| = n = 2^k$ and $\sigma \vdash \{\alpha, \beta\}$ is alternating.

## 1. Base Network $\mathrm{CW}_6$ (Corollary 3.1.1)

Set $k = 6$, $n = 2^6 = 64$, $\sigma = \{1, 2, \dots, 64\}$, and the alternating partition
$$\alpha = \{1, 3, 5, \dots, 63\}, \qquad \beta = \{2, 4, 6, \dots, 64\}.$$
Let $\mathrm{CW}_6$ be the minimum-delay ($6$-layer) recursive merging net of Corollary 3.1.1 (p. 6) in which every non-leaf vertex of the recursion tree (p. 9) has label $1$ and none of the optional comparators $c_{1:|\tau|}$ of Theorem 3.1(i) are included. (This is the Canfield–Williamson network explicitly cited on p. 9.)

At each recursive call on a subset $\tau$ of size $m = 2^j$ ($j \ge 2$) with alternating partition $\tau \vdash \{\tau_\alpha, \tau_\beta\}$ (with $\min(\tau_\alpha) < \min(\tau_\beta)$):
- $\tau^{(1)}$ takes the odd-indexed elements of $\tau_\alpha$ and the odd-indexed elements of $\tau_\beta$ (in order);
- $\tau^{(2)}$ takes the even-indexed elements of $\tau_\alpha$ and the even-indexed elements of $\tau_\beta$ (in order);
- both $\min(\tau_\alpha)$ and $\min(\tau_\beta)$ lie in $\tau^{(1)}$, so Theorem 3.1(i) applies.

By direct induction on $k - j$, for each layer $j \in \{1, 2, 3, 4, 5, 6\}$ (counted from the input side, so layer $j$ is the $(7 - j)$-th layer up from the output), the $2^{6-j}$ subnets are indexed by $s \in \{0, 1, \dots, 2^{6-j} - 1\}$ and act on the ordered wire sets
$$W_{j, s} = \bigl\{\, 2s + 1 + q \cdot 2^{7-j},\ 2s + 2 + q \cdot 2^{7-j} \;:\; 0 \le q < 2^{j-1} \,\bigr\}.$$
Thus the base comparators in each layer are:
- **Layer $1$ ($32$ comparators):** $c_{2s+1 : 2s+2}$ for $0 \le s \le 31$.
- **Layer $j \in \{2, 3, 4, 5, 6\}$ ($2^{6-j}(2^{j-1} - 1)$ comparators):** for each $0 \le s < 2^{6-j}$ and $0 \le q < 2^{j-1} - 1$,
  $$c_{\,2s + 2 + q \cdot 2^{7-j} \;:\; 2s + 1 + (q+1) \cdot 2^{7-j}}.$$
  The missing optional comparator of subnet $W_{j,s}$ connects its smallest wire $l_{j,s} = 2s + 1$ to its largest wire $r_{j,s} = 2s + 2 + (2^{j-1} - 1) \cdot 2^{7-j} = 66 - 2^{7-j} + 2s$.

The total number of base comparators is $32 + 16 + 24 + 28 + 30 + 31 = 161 = (6 - 1) \cdot 2^{5} + 1$, matching Corollary 3.1.1's formula $(k - 1)2^{k-1} + 1$ (p. 12). Every layer consists of pairwise disjoint comparators, so the delay is $6$.

## 2. The Single Added Comparator $c_{29:36}$ (Theorem 3.2)

In layer $j = 2$ (the $5$-th layer up from the output, where $2^{7-2} = 32$ and there are $16$ subnets $W_{2,s} = \{2s+1, 2s+2, 2s+33, 2s+34\}$):
- Layer $2$ base comparators are $c_{2s+2 : 2s+33}$ for $s = 0, \dots, 15$:
  $$c_{2:33},\ c_{4:35},\ c_{6:37},\ c_{8:39},\ c_{10:41},\ c_{12:43},\ c_{14:45},\ c_{16:47},\ c_{18:49},\ c_{20:51},\ c_{22:53},\ c_{24:55},\ c_{26:57},\ c_{28:59},\ c_{30:61},\ c_{32:63}.$$
- The left ends of the $16$ missing optional comparators are
  $$\lambda_2 = \{2s + 1 : 0 \le s \le 15\} = \{1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31\}.$$
- The right ends of the $16$ missing optional comparators are
  $$\rho_2 = \{2s + 34 : 0 \le s \le 15\} = \{34, 36, 38, 40, 42, 44, 46, 48, 50, 52, 54, 56, 58, 60, 62, 64\}.$$

Define the network $N^*$ by adding the **single** comparator $c_{29:36}$ to layer $2$ of $\mathrm{CW}_6$ (leaving layers $1, 3, 4, 5, 6$ unchanged).

**Verification that $N^*$ belongs to Theorem 3.2 (and is a delay-$6$ merging net):**
1. **Valid endpoints:** $29 \in \lambda_2$ (from $s = 14$, subnet $W_{2,14} = \{29, 30, 61, 62\}$ with missing optional $c_{29:62}$), $36 \in \rho_2$ (from $s = 1$, subnet $W_{2,1} = \{3, 4, 35, 36\}$ with missing optional $c_{3:36}$), and $29 < 36$.
2. **Disjoint layer / delay $6$:** Neither $29$ nor $36$ participates in any base comparator of layer $2$ (the base comparators touch $\{2, 4, \dots, 32\} \cup \{33, 35, \dots, 63\}$). Thus layer $2$ of $N^*$ has $17$ pairwise disjoint comparators, $N^*$ has $162$ comparators total, and delay remains $6$.
3. **Theorem 3.2 counting family:** This corresponds to choosing $t = 16$ and $i = 1$ (selecting the single pair $(29, 36) \in \lambda_2 \times \rho_2$) at layer $j_{\text{up}} = 5$ up from the output, and $i = 0$ at all other layers, in the product formula on p. 8.
4. **Direct self-contained merging check:** For any input $u = (u_1, \dots, u_{64})$ whose subsequences on $\alpha$ and $\beta$ are sorted, after layer $1$ (which applies $c_{2i-1:2i}$ for $i = 1, \dots, 32$), wire $29$ holds $u'_{29} = \min(u_{29}, u_{30}) \le u_{29}$, while wire $36$ holds $u'_{36} = \max(u_{35}, u_{36}) \ge u_{35}$. Since $29, 35 \in \alpha$ and $29 < 35$, sortedness of $\alpha$ gives $u_{29} \le u_{35}$, and therefore
   $$u'_{29} \le u_{29} \le u_{35} \le u'_{36}.$$
   Hence $c_{29:36}$ never performs a swap on any valid merge input, so $N^*$ computes the exact same merged output as $\mathrm{CW}_6$.

## 3. Explicit Failure of $6$-Pass Periodic Sorting

Consider the $64$-bit binary input $w = (w_1, \dots, w_{64}) \in \{0, 1\}^{64}$:
$$w = 0000001000001111110011100000110100010000010011010100100000001000,$$
which has $43$ zeros and $21$ ones (at $1$-indexed positions $\{7, 13, 14, 15, 16, 17, 18, 21, 22, 23, 29, 30, 32, 36, 42, 45, 46, 48, 50, 53, 61\}$).

Applying $N^*$ repeatedly (each pass runs layers $1, 2, 3, 4, 5, 6$ in order, where each comparator $c_{a:b}$ replaces $(x_a, x_b)$ with $(\min(x_a, x_b), \max(x_a, x_b))$) produces:

- **Input:** `0000001000001111110011100000110100010000010011010100100000001000`
- **After pass $1$:** `0000000000001110100010000000100000000010000011111110111010001110`
- **After pass $2$:** `0000000000001000000000000000111010001000000011101000111111101111`
- **After pass $3$:** `0000000000000000000000000000100000001000100011111110111011111111`
- **After pass $4$:** `0000000000000000000000000000000000001000101011101011111111111111`
- **After pass $5$:** `0000000000000000000000000000000000000000100011111111111111111111`
- **After pass $6$:** `0000000000000000000000000000000000000000001011111111111111111111`

Every pass preserves the exact multiset of $43$ zeros and $21$ ones. After pass $6$, the output is $0^{42}\,1\,0\,1^{20}$: position $43$ holds $1$ and position $44$ holds $0$. Therefore $N^*$ does **not** sort $w$ in $6$ passes, refuting the p. 9 conjecture. $\square$

*(Remark: By contrast, running the unmodified base network $\mathrm{CW}_6$ without $c_{29:36}$ on the same input $w$ yields the sorted output $0^{43}1^{21}$ after pass $6$. The two trajectories first diverge during pass $3$, when $c_{29:36}$ swaps a $1$ at wire $29$ with a $0$ at wire $36$.)*
