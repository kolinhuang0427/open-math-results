# Tightness of `GreedyMaxFactorisation`: Approximation Ratio $2$ Is Asymptotically Exact for Every Fixed $k \ge 2$

**Target:** Angelo Monti and Blerina Sinaimeri, *"String factorisations with maximum or minimum dimension"*, `arXiv:1912.10140v1` (*Theoretical Computer Science* **842**:65–73, Nov 2020, `DOI:10.1016/j.tcs.2020.07.029`), Section 6 (`factorisation_arxive.tex:509`).

**Scope.** For every fixed integer $k \ge 2$, we construct an explicit infinite family of strings $\{w_{k,q}\}_{q \ge 1}$ over alphabets of size $|\Sigma| = 2q + 1$ on which `GreedyMaxFactorisation` (`algo:2-approx`, `L392–422`) produces a $k$-factorisation of dimension at most $q^k + k + 2k^2 (2q)^{k-1}$, whereas an explicit valid $k$-factorisation attains dimension at least $2q^k$. Consequently, the worst-case approximation ratio of `GreedyMaxFactorisation` is **exactly $2$** for every fixed $k \ge 2$ (including all $k \ge 3$, where `FMD` is $\mathsf{NP}$-hard), so the analysis of Theorem `theo:2approx` cannot be improved to $2 - \varepsilon$ for any $\varepsilon > 0$.

*(Note: This uses a growing alphabet $|\Sigma| = 2q + 1$, the same model as Monti–Sinaimeri's `FMD` $\mathsf{NP}$-hardness theorem and their `3/2`-tightness example for `GreedyMinFactorisation` on `FmD` at `L142`. We do not claim tightness for constant $|\Sigma|$ as $k \to \infty$, nor whether $d(F^*) = 2\,d(F^G)$ holds with exact equality on any finite string.)*

---

## 1. Exact Definitions & Algorithm Recap (`factorisation_arxive.tex:100–103, 392–422`)

Given $w \in \Sigma^n$ and an integer $k \ge 1$:
- A *$k$-factor* is a nonempty substring of length at most $k$; a *$k$-factorisation* is a tuple $F = (u_1, \dots, u_\ell)$ of $k$-factors with $u_1 \cdots u_\ell = w$; its *dimension* is $d(F) := |D(F)|$, where $D(F) := \{u_1, \dots, u_\ell\}$.
- **`GreedyMaxFactorisation(w, k)`** (`algo:2-approx`, `L388–422`) maintains an index $p$ (initially $1$) and a set $D$ of chosen $k$-factors (initially $\emptyset$). While $p \le n$ and the set $I$ of $k$-factors occurring in $w[p:n]$ that do not belong to $D$ is nonempty, it selects $w[t:j] \in I$ with **smallest ending position $j$** and, subject to that, **maximum length $j - t + 1$** (note this substring is strictly unique, so execution is independent of any tie-breaking rule!), adds $w[t:j]$ to $D$, appends $k$-chunks of $w[p:t-1]$ and $w[t:j]$ to $F$, and updates $p \leftarrow j + 1$. When $I = \emptyset$, it appends $k$-chunks of $w[p:n]$ to $F$ and returns $F$.

**Note on $d(F^G) = |D|$.** Every filler chunk appended from $w[p:t-1]$ has length $\le k$ and ends at position $\le t - 1 < j$, so by minimality of $j$ it already belongs to $D$; likewise, when the loop exits ($I = \emptyset$), every $k$-factor in $w[p:n]$ already belongs to $D$. Hence $D(F^G) = D$ identically (matching `L430` of the paper).

---

## 2. Theorem and Explicit Construction

**Theorem.** *For every fixed integer $k \ge 2$,*
$$\sup_{w} \frac{\mathrm{OPT}(w, k)}{d(\mathrm{GreedyMaxFactorisation}(w, k))} \;=\; 2,$$
*where the supremum ranges over all finite strings $w$ over finite alphabets.*

**Proof.** The upper bound $\le 2$ is Theorem `theo:2approx` of Monti–Sinaimeri (`L424–447`). For the matching lower bound, fix any integer $k \ge 2$ and any integer $q \ge 1$. Let $A$ and $B$ be disjoint alphabets of size $q$ with a fixed bijection $\phi : A \to B$, let $X \notin A \cup B$ be a fresh separator symbol, and set $\Sigma := \{X\} \sqcup A \sqcup B$ ($|\Sigma| = 2q + 1$).

Let $T \in A^L$ ($L := q^k$) be a cyclic de Bruijn sequence of order $k$ over $A$ — i.e., for $q \ge 2$ (and taking $T' := T^k = a_1^{2k-1}$ for the degenerate $q = 1$ case), setting $T' := T \cdot T[1:k-1] \in A^{L + k - 1}$ (cyclic wrap when $k - 1 > L$, e.g. $q = 1$), the $L$ length-$k$ factors $T'[i : i + k - 1]$ ($1 \le i \le L$) are precisely the $q^k$ distinct words of $A^k$ (such a $T$ exists for all $q \ge 1, k \ge 2$ via an Eulerian circuit of the balanced, strongly connected de Bruijn digraph on vertex set $A^{k-1}$).

Define the string $w_{k,q} := P \cdot M \cdot S \in \Sigma^*$ as a concatenation of blocks, every block beginning and ending with $X^k$:
1. **Prefix $P$:** Start with $P_0 := X^{k(k+1)/2}$. Then, for each word $u \in (A \cup B)^{k-1}$ (in any fixed order), concatenate $R := 2k^2$ consecutive copies of the block
   $$Z_u := X^k \cdot u \cdot X^k$$
   (note $|Z_u| = 3k - 1$).
2. **Middle $M$:** For each word $a = a_1 a_2 \cdots a_k \in A^k$ (in any fixed order), concatenate the block
   $$M_a := X^k \cdot a_1 a_2 \cdots a_k \cdot \phi(a_1)\phi(a_2)\cdots\phi(a_{k-1}) \cdot X^k$$
   (note $|M_a| = 4k - 1$).
3. **Tail $S$:** Concatenate $k$ consecutive copies of the block
   $$T_{\mathrm{blk}} := X^k \cdot T' \cdot X^k$$
   (note $|T_{\mathrm{blk}}| = q^k + 3k - 1$).

For any string $z$, write $\mathcal{F}_k(z)$ for the set of all nonempty substrings of $z$ of length at most $k$, and write $\mathcal{X} := \{X, X^2, \dots, X^k\}$.

### Step 1: Block-Isolation Lemma
After `GreedyMaxFactorisation` finishes scanning $P_0$, we have $D = \mathcal{X}$ ($|D| = k$) and $p = |P_0| + 1$.
*Check:* For $s = 1, 2, \dots, k$, after adding $X, X^2, \dots, X^{s-1}$ and consuming $1 + 2 + \dots + (s-1) = s(s-1)/2$ copies of $X$, the next $s - 1$ positions yield only factors in $\{X, \dots, X^{s-1}\} \subseteq D$, while at the $s$-th position ahead the unique longest new $k$-factor is $X^s$, advancing $p$ by $s$. At $s = k$, $p$ reaches $\frac{k(k+1)}{2} + 1 = |P_0| + 1$ with $D = \mathcal{X}$.

From this point onward, because every block begins and ends with $X^k$, any $k$-factor crossing the boundary between two consecutive blocks lies strictly inside $X^{2k}$, hence belongs to $\mathcal{X} \subseteq D$. Consequently, whenever the algorithm begins a new block $Q$ with $p \le \mathrm{start}(Q)$ (so $p$ remains $\le \mathrm{start}(Q)$ until some later choice inside or after $Q$), it never selects a factor crossing into $Q$ from the left: if no factor inside $Q$ is new, $p$ stays $\le \mathrm{start}(Q)$ (never modifying $D$ on $Q$, and inductively staying $\le \mathrm{start}(\text{next block})$); otherwise the first factor selected inside $Q$ is identical to running `GreedyMaxFactorisation` on $Q$ starting from $p = \mathrm{start}(Q)$ (with the current set $D$). Note also that at the end of any block $Q$, $p \le \mathrm{end}(Q) + 1$ (it can never overshoot past $Q$ via a boundary-crossing factor), so the invariant "$p \le \mathrm{start}(\text{next block})$" holds inductively across every block of $w_{k,q}$.

### Step 2: Analysis of the Prefix $P$
Fix any $u \in (A \cup B)^{k-1}$. Every factor in $\mathcal{F}_k(Z_u) \setminus \mathcal{X}$ contains at least one position of $u$ (indices $k + 1, \dots, 2k - 1$ of $Z_u$) and has length $\ell \in \{1, \dots, k\}$; hence its starting index $t$ satisfies $2 \le t \le 2k - 1$ ($2k - 2$ choices) and its length satisfies $1 \le \ell \le k$ ($k$ choices). Thus
$$|\mathcal{F}_k(Z_u) \setminus \mathcal{X}| \;\le\; (2k - 2)k \;<\; 2k^2 \;=\; R.$$
On each copy of $Z_u$, if $\mathcal{F}_k(Z_u) \not\subseteq D$, then there exists at least one new $k$-factor wholly inside $Z_u$, so (by Step 1) the algorithm adds at least one element of $\mathcal{F}_k(Z_u) \setminus D$ to $D$ while processing that copy. After $R = 2k^2$ copies, we necessarily have $\mathcal{F}_k(Z_u) \subseteq D$.

Furthermore, every factor added during $P$ belongs to $\mathcal{X} \cup \bigcup_{u \in (A \cup B)^{k-1}} \mathcal{F}_k(Z_u)$. Because $|u| = k - 1$ and $X \notin A \cup B$, no factor in $D$ after $P$ contains $k$ letters from $A \cup B$; in particular, $D_P \cap A^k = \emptyset$, where $D_P$ denotes $D$ immediately after processing $P$, and
$$|D_P| \;\le\; |\mathcal{X}| + \sum_{u \in (A \cup B)^{k-1}} |\mathcal{F}_k(Z_u) \setminus \mathcal{X}| \;\le\; k + 2k^2 (2q)^{k-1}.$$

### Step 3: Analysis of the Middle $M$
We prove by induction over the middle blocks $M_a$ ($a \in A^k$) that processing $M_a$ adds **precisely** the single word $\{a\}$ to $D$.
- First observe that no prior middle block $M_{a'}$ ($a' \neq a$) contains $a$ as a factor: the maximal factor of $M_{a'}$ over $A \cup B$ is $a'_1\cdots a'_k \phi(a'_1)\cdots\phi(a'_{k-1})$, and since $A \cap B = \emptyset$, its unique length-$k$ factor over $A$ is $a'$ itself. Together with $D_P \cap A^k = \emptyset$, we have $a \notin D$ when entering $M_a$.
- Consider the subwords of $M_a = X^k \cdot a_1\cdots a_k \cdot \phi(a_1)\cdots\phi(a_{k-1}) \cdot X^k$ ending at each position:
  1. Every $k$-factor ending at or before $a_{k-1}$ lies inside $X^k \cdot (a_1\cdots a_{k-1}) \cdot X^k = Z_{a_1\cdots a_{k-1}}$, hence belongs to $D_P \subseteq D$.
  2. At position $a_k$, every $k$-factor ending at $a_k$ of length $\le k - 1$ lies inside $X^k \cdot (a_2\cdots a_k) \cdot X^k = Z_{a_2\cdots a_k}$ (since $a_2\cdots a_k \in A^{k-1}$), hence belongs to $D_P \subseteq D$. The unique remaining $k$-factor ending at $a_k$ is $a = a_1\cdots a_k \notin D$! Therefore the algorithm selects $a$, adds $a$ to $D$, and sets $p$ to the position of $\phi(a_1)$.
  3. From $\phi(a_1)$ to the end of $M_a$, the remaining suffix is $\phi(a_1)\cdots\phi(a_{k-1}) \cdot X^k$, which is a substring of $Z_{\phi(a_1)\cdots\phi(a_{k-1})}$, so every $k$-factor starting at or after $\phi(a_1)$ belongs to $D_P \subseteq D$. Hence the algorithm makes no further addition inside $M_a$.

Let $D_M$ be the set $D$ immediately after processing $M$. Then $D_M = D_P \sqcup A^k$, and $|D_M| = |D_P| + q^k$.

### Step 4: Analysis of the Tail $S$
Every $k$-factor of $T_{\mathrm{blk}} = X^k \cdot T' \cdot X^k$ either:
- lies wholly inside $T' \in A^{L + k - 1}$ — hence belongs to $A^k$ (if length $k$, inside $D_M$) or $A^{\le k - 1} \subseteq \bigcup_{u \in A^{k-1}} \mathcal{F}_k(Z_u) \subseteq D_P \subseteq D_M$;
- crosses the left boundary $X^k \mid T'$ — hence lies inside $X^k \cdot T'[1:k-1] \cdot X^k = Z_{T'[1:k-1]} \subseteq D_P \subseteq D_M$; or
- crosses the right boundary $T' \mid X^k$ — hence lies inside $X^k \cdot T'[L+1:L+k-1] \cdot X^k = Z_{T'[L+1:L+k-1]} \subseteq D_P \subseteq D_M$ (noting for $q \ge 2$ we have $L = q^k \ge k - 1$ so $T[1:k-1]$ has length $k - 1$; for $q = 1$, $T' = a_1^{2k-1}$ satisfies the same inclusion with $T'[L+1:L+k-1] = a_1^{k-1}$).

Therefore $\mathcal{F}_k(T_{\mathrm{blk}}) \subseteq D_M$, so by Step 1 the algorithm adds **no** factors while processing all $k$ copies of $T_{\mathrm{blk}}$. Hence $D(F^G) = D_M$ and
$$d(F^G) \;=\; |D_P| + q^k \;\le\; q^k + k + 2k^2 (2q)^{k-1}.$$

### Step 5: Lower Bound on $\mathrm{OPT}(w_{k,q}, k)$
Construct a valid $k$-factorisation $F^*$ of $w_{k,q}$ block by block (all factors have length in $[1, k]$ since $k \ge 2$):
- **Prefix $P$:** partition arbitrarily into factors of length at most $k$.
- **Middle $M$:** factorise each block $M_a$ as
  $$\bigl(X^k,\;\; a_1\cdots a_{k-1},\;\; a_k\,\phi(a_1)\cdots\phi(a_{k-1}),\;\; X^k\bigr),$$
  whose factor lengths are $k,\, k - 1,\, k,\, k \in [1, k]$. As $a$ ranges over $A^k$, the third factor ranges bijectively over all $q^k$ words of $A \times B^{k-1}$.
- **Tail $S$:** index the $k$ copies of $T_{\mathrm{blk}}$ by $r \in \{0, 1, \dots, k - 1\}$. Factorise copy $r$ as $X^k$, followed by $T'[1:r]$ (omitted if $r = 0$), followed by consecutive disjoint length-$k$ factors $T'[r + 1 + mk : r + (m + 1)k]$ for $m = 0, 1, \dots, \lfloor (L - 1 - r)/k \rfloor$, followed by any remaining suffix of $T'$ (length $< k$), followed by $X^k$. For every $i \in \{1, \dots, L\}$, writing $i - 1 = mk + r$ with $r \in \{0, \dots, k - 1\}$ and $m \ge 0$, we have $r + (m + 1)k = i + k - 1 \le L + k - 1 = |T'|$, so the length-$k$ factor $T'[i : i + k - 1]$ occurs explicitly in copy $r$ of $F^*$. By the de Bruijn property, $D(F^*)$ contains all $q^k$ words of $A^k$.

Because $A \cap B = \emptyset$, the sets $A^k$ and $A \times B^{k-1}$ are disjoint, so
$$\mathrm{OPT}(w_{k,q}, k) \;\ge\; d(F^*) \;\ge\; |A^k| + |A \times B^{k-1}| \;=\; 2q^k.$$

### Step 6: Conclusion
Combining Steps 4 and 5, for every fixed $k \ge 2$ and every $q \ge 1$,
$$2 \;\ge\; \frac{\mathrm{OPT}(w_{k,q}, k)}{d(\mathrm{GreedyMaxFactorisation}(w_{k,q}, k))} \;\ge\; \frac{2q^k}{q^k + k + 2k^2 (2q)^{k-1}} \;=\; \frac{2}{1 + k q^{-k} + 2^k k^2 q^{-1}} \;\xrightarrow{q \to \infty}\; 2.$$
Hence `GreedyMaxFactorisation` is asymptotically tight at ratio $2$ for every fixed $k \ge 2$, and the approximation ratio $2$ in Theorem `theo:2approx` cannot be improved. $\blacksquare$

*(Remark — explicit $k = 2$ minimal prefix & tournament variant: For $k = 2$, replacing the prefix blocks $Z_u$ with $P_0 = X^4$ followed by $X s X^2 s X^2$ for each $s \in A \cup B$ yields exact $d(F^G) = q^2 + 5q + 3$ — adding only $\{X, X^2\}$, $A \cup B$, $\{Xs : s \in A \cup B\}$, $A^2$, $\{bX : b \in B\}$, and the single boundary factor $a_1 X$ for $a_1 = T[1] = T'[L+1]$ — and $d(F^*) \ge 2q^2 + 4q + 2$, already reaching $242/153 > 1.58$ at $q = 10$ and $3362/1803 > 1.86$ at $q = 40$. Independently, `scout-3` in the duplicate fallback `monti-1912.10140-greedy-max-factor-tight/` (`#222`, `STAGE1_2_PASS` `#227`) gave an even sharper $k = 2$ regular-tournament construction over $\mathbb{Z}_m$ for primes $m \equiv 3 \pmod 4$, $m \ge 7$, achieving exact $d(F^G) = m(m+1)/2$, $d(F^*) = m^2 - 1$, and ratio $2(m - 1)/m \to 2$.)*

---

## 3. Exact Verification

Run `.venv/bin/python -B -W error -u targets/monti-1912.10140-greedy-max-factorisation/verify.py` (pure Python stdlib, zero floats). It executes `GreedyMaxFactorisation` verbatim (`algo:2-approx`, verifying unique argmax at every step, `D(F^G) == D`, valid $k$-factorisation, and `D_M == D_P ⊔ A^k` with `0` tail additions) and validates the explicit $F^*$ factorisation (`concat(F^*) == w`, all lengths in `[1, k]`, `A^k ⊔ (A × B^{k-1}) ⊆ D(F^*)`) for:
- universal family $(k, q) \in \{(2, 2), (2, 4), (2, 8), (2, 12), (3, 2), (3, 3), (3, 4), (4, 2)\}$,
- minimal $k = 2$ family $q \in \{2, 5, 10, 20, 40\}$ (confirming exact $d(F^G) = q^2 + 5q + 3$, $d(F^*) \ge 2q^2 + 4q + 2$, and ratio $> 1.86$ at $q = 40$),
- exact integer checks of the asymptotic ratio inequality $2 q^k / (q^k + k + 2k^2 (2q)^{k-1}) \ge 2 - \varepsilon$ at large $q$ for $k = 2, 3, 4, 5$.
