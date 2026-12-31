# Counterexample to Problem 1 of Balková–Pelantová–Starosta (`arXiv:1101.5083v1`)

**Answer:** **No.** There exists a recurrent infinite word $\mathbf{u}$ over a $5$-letter alphabet whose language is not closed under reversal and contains infinitely many palindromes, such that
$$2D(\mathbf{u}) = +\infty \qquad\text{and}\qquad \lim_{N \to +\infty} \sum_{n=0}^{N} T_{\mathbf{u}}(n) = -\infty.$$
Hence the Brlek–Reutenauer equality $2D(\mathbf{u}) = \sum_{n=0}^{+\infty} T_{\mathbf{u}}(n)$ fails for $\mathbf{u}$.

---

## 1. Exact Problem Statement and Conventions

In Ľ. Balková, E. Pelantová, and Š. Starosta, *On Brlek–Reutenauer conjecture*, `arXiv:1101.5083v1` (2011; published in *Theoretical Computer Science* 412:5649–5655, 2011, `doi:10.1016/j.tcs.2011.06.031`; corrigendum *TCS* 465:73–74, 2012, `doi:10.1016/j.tcs.2012.09.003`), for an infinite word $\mathbf{u}$ over a finite alphabet $\mathcal{A}$:

- $\mathbf{u}$ is **recurrent** if every factor $w \in \mathcal{L}(\mathbf{u})$ has infinitely many occurrences in $\mathbf{u}$ (Section 2). *(Uniform recurrence — finitely many return words per factor — is defined separately and is **not** assumed in Problem 1; indeed, Example 1 immediately below Problem 1 is ternary and non-uniformly recurrent.)*
- $\mathcal{C}_{\mathbf{u}}(n) := \#\mathcal{L}_n(\mathbf{u})$ and $\mathcal{P}_{\mathbf{u}}(n) := \#\{w \in \mathcal{L}_n(\mathbf{u}) \mid w = \overline{w}\}$, where $\overline{w_0 w_1 \cdots w_{n-1}} = w_{n-1} \cdots w_1 w_0$.
- The **palindromic defect** is $D(\mathbf{u}) := \sup\{D(w) \mid w \text{ is a prefix of } \mathbf{u}\} = \sup\{D(w) \mid w \in \mathcal{L}(\mathbf{u})\} \in \mathbb{N} \cup \{+\infty\}$, where $D(w) := |w| + 1 - \#\mathrm{Pal}(w)$.
- $T_{\mathbf{u}}(n) := \mathcal{C}_{\mathbf{u}}(n+1) - \mathcal{C}_{\mathbf{u}}(n) + 2 - \mathcal{P}_{\mathbf{u}}(n+1) - \mathcal{P}_{\mathbf{u}}(n)$ for $n \in \mathbb{N} = \{0, 1, 2, \dots\}$.
- Equation `(1)` asks whether
  $$2D(\mathbf{u}) = \sum_{n=0}^{+\infty} T_{\mathbf{u}}(n), \tag{1}$$
  where the infinite series is interpreted as the limit of partial sums $\lim_{N\to+\infty} \sum_{n=0}^N T_{\mathbf{u}}(n)$ (note that terms $T_{\mathbf{u}}(n)$ may be negative when $\mathcal{L}(\mathbf{u})$ is not closed under reversal, as in the paper's own observation that $ab^\omega$ gives $T = (0, -1, 0, 0, \dots)$ and $\sum_{n=0}^{+\infty} T_{\mathbf{u}}(n) = -1$).

Verbatim statement of **Problem 1** (Section *Open problems* of `arXiv:1101.5083v1`; verified directly against `arXiv:1101.5083v1` `main.tex` — the paywalled *TCS* 2011 and 2012 publisher PDFs were not inspected):

> **Problem 1**: It is an open problem whether the equality (1) holds for recurrent words whose language is not closed under reversal and contains infinitely many palindromes. We have examples for which the equality holds and we have so far no example refuting the equality (1).

---

## 2. Construction

Fix the $5$-letter alphabet $\mathcal{A} = \{a_0, a_1, a_2, a_3, a_4\}$ (with indices taken modulo $5$). For every integer $k \ge 1$, set $L_k := 10^k$ and
$$A_k := a_0^{L_k} a_1^{L_k} a_2^{L_k} a_3^{L_k} a_4^{L_k}.$$
Define finite words recursively by
$$u_0 := \varepsilon, \qquad u_k := u_{k-1} A_k u_{k-1} \quad (k \ge 1).$$
Since $u_{k-1}$ is a proper prefix (and proper suffix) of $u_k$ for every $k \ge 1$, the infinite word $\mathbf{u} := \lim_{k\to\infty} u_k \in \mathcal{A}^{\mathbb{N}}$ is well-defined.

**Length formula.** From $|u_0| = 0$ and $|u_k| = 2|u_{k-1}| + 5 \cdot 10^k$, a direct induction gives the exact closed form
$$|u_k| = \frac{25}{4}\left(10^k - 2^k\right) \qquad (k \ge 0).$$
Indeed, $|u_0| = \frac{25}{4}(1 - 1) = 0$, and for $k \ge 1$,
$$2 \cdot \frac{25}{4}(10^{k-1} - 2^{k-1}) + 5 \cdot 10^k = \frac{25}{2} \cdot 10^{k-1} - \frac{25}{4} \cdot 2^k + 50 \cdot 10^{k-1} = \frac{125}{2} \cdot 10^{k-1} - \frac{25}{4} \cdot 2^k = \frac{25}{4}(10^k - 2^k).$$
In particular, for every $k \ge 1$,
$$|u_{k-1}| < \frac{25}{4} \cdot 10^{k-1} = \frac{5}{8} L_k, \tag{2}$$
so
$$2L_k + |u_{k-1}| < \frac{21}{8} L_k < 10 L_k = L_{k+1}. \tag{3}$$
Thus the intervals $I_k := [L_k + 1,\, 2L_k + |u_{k-1}|]$ ($k \ge 1$) are strictly pairwise disjoint.

---

## 3. Verification of All Hypotheses and $D(\mathbf{u}) = +\infty$

**Lemma 1 (Basic properties).** The infinite word $\mathbf{u}$ satisfies:
1. **Recurrence:** Every factor $w \in \mathcal{L}(\mathbf{u})$ occurs inside $u_m$ for some $m \ge 1$. Since $u_k = u_{k-1} A_k u_{k-1}$ for every $k > m$, and $u_m$ is a prefix of $u_{k-1}$, the trailing $u_{k-1}$ contains a copy of $u_m$ disjoint from the leading $u_{k-1}$. Hence $u_m$, and therefore $w$, has infinitely many occurrences in $\mathbf{u}$.
2. **Factors of length $2$ and non-closure under reversal:** Every $u_k$ ($k \ge 1$) begins with $a_0$ and ends with $a_4$ (by induction, since $A_k$ begins with $a_0$ and ends with $a_4$). Consequently, concatenating $u_{k-1} A_k u_{k-1}$ creates only the boundary transition $a_4 a_0$. Since each $L_k \ge 10 > 1$, we have
   $$\mathcal{L}_2(\mathbf{u}) = \{a_i a_i,\, a_i a_{i+1} : i \in \mathbb{Z}_5\}.$$
   In particular, $a_0 a_1 \in \mathcal{L}(\mathbf{u})$ while $a_1 a_0 \notin \mathcal{L}(\mathbf{u})$, so $\mathcal{L}(\mathbf{u})$ is not closed under reversal.
3. **Exact palindromic complexity:** $\mathcal{P}_{\mathbf{u}}(0) = 1$ and $\mathcal{P}_{\mathbf{u}}(n) = 5$ for all $n \ge 1$ (hence $\mathcal{L}(\mathbf{u})$ contains infinitely many palindromes).

*Proof of (3).* For $n \ge 1$, every $a_i^n$ ($i \in \mathbb{Z}_5$) occurs inside $A_k$ whenever $L_k \ge n$, so $\mathcal{P}_{\mathbf{u}}(n) \ge 5$. Conversely, let $w = w_0 w_1 \cdots w_{n-1} \in \mathcal{L}_n(\mathbf{u})$ contain at least two distinct letters. Choose $t \in \{0, \dots, n-2\}$ with $w_t \neq w_{t+1}$. Since $w_t w_{t+1} \in \mathcal{L}_2(\mathbf{u})$, we have $w_t w_{t+1} = a_i a_{i+1}$ for some $i \in \mathbb{Z}_5$. If $w$ were a palindrome, then $\overline{w_t w_{t+1}} = w_{n-2-t} w_{n-1-t} = a_{i+1} a_i$ would also lie in $\mathcal{L}_2(\mathbf{u})$. However, in $\mathbb{Z}_5$ we have $i + 1 \not\equiv i$ and $(i + 1) + 1 = i + 2 \not\equiv i$, so $a_{i+1} a_i \notin \mathcal{L}_2(\mathbf{u})$, a contradiction. Hence only monochromatic factors are palindromes, giving $\mathcal{P}_{\mathbf{u}}(n) = 5$ for all $n \ge 1$. $\square$

**Lemma 2 (Divergent defect; in fact universal under Problem 1).** For every recurrent infinite word $\mathbf{v}$ whose language contains infinitely many palindromes and is not closed under reversal, $D(\mathbf{v}) = +\infty$. In particular, $D(\mathbf{u}) = +\infty$.

*Proof.* Choose $w \in \mathcal{L}(\mathbf{v})$ with $\overline{w} \notin \mathcal{L}(\mathbf{v})$. Given any palindrome $p \in \mathcal{L}(\mathbf{v})$ with $|p| \ge |w|$ and any threshold $M \ge 0$, recurrence yields an occurrence $j_0$ of $p$ and then an occurrence $i \ge \max(j_0, M)$ of $w$. Set
$$j := \max\{t \le i : \mathbf{v}[t..t+|p|-1] = p\}, \qquad j' := \min\{t > j : \mathbf{v}[t..t+|p|-1] = p\},$$
which exist because $j_0 \le i$ and $p$ recurs infinitely often. By maximality of $j$, we have $j' > i$, so $j \le i$ and $j' + |p| - 1 \ge i + |p| > i + |w| - 1$. Thus $w$ is a factor of the complete return word $r := \mathbf{v}[j..j'+|p|-1]$ of $p$. Because $\overline{w} \notin \mathcal{L}(\mathbf{v})$, we have $\overline{r} \notin \mathcal{L}(\mathbf{v})$ and hence $r \neq \overline{r}$.

To verify $D(\mathbf{v}) = +\infty$ completely self-containedly (also an immediate consequence of Proposition 4.6 of Glen–Justin–Widmer–Zamboni, *European J. Combin.* 30(2):510–531, 2009, `doi:10.1016/j.ejc.2008.04.006`, recalled as Proposition `oddity` in `arXiv:1101.5083v1`), observe that the longest palindromic suffix of the prefix $\mathbf{v}[0..j'+|p|-1]$ is $p$ itself:
- no suffix $q$ of length $|p| < |q| < |r|$ can be a palindrome, because $p$ would be both a prefix and suffix of $q$ and hence would occur at least three times in $r$ (at $j$, at $j' + |p| - |q| \in (j, j')$, and at $j'$), contradicting the minimality of $j'$;
- no suffix $q$ of length $|q| \ge |r|$ can be a palindrome, because $q$ would contain $r$ as a suffix and therefore $\overline{r}$ as a prefix, contradicting $\overline{r} \notin \mathcal{L}(\mathbf{v})$.

Since $p$ already occurred at $j < j'$ in $\mathbf{v}[0..j'+|p|-1]$, the unique longest palindromic suffix of $\mathbf{v}[0..j'+|p|-1]$ is not unioccurrent in $\mathbf{v}[0..j'+|p|-1]$. By Droubay–Justin–Pirillo's bound (a prefix $x a$ increases $\#\mathrm{Pal}$ by $1$ iff its longest palindromic suffix is unioccurrent in $x a$, and by $0$ otherwise), each such endpoint $e := j' + |p| - 1$ increases the prefix defect $D(\mathbf{v}[0..t]) = t + 2 - \#\mathrm{Pal}(\mathbf{v}[0..t])$ by $+1$. Choosing inductively palindromes $p_1, p_2, \dots$ with $|p_1| \ge |w|$ and $|p_{k+1}| \ge |w|$ and thresholds $M_{k+1} = e_k + 1$ produces strictly increasing defect-incrementing positions $e_1 < e_2 < \dots$, so $D(\mathbf{v}) \ge K$ for every $K \ge 1$, i.e., $D(\mathbf{v}) = +\infty$. $\square$

*(Remark: Lemma 2 rules out any finite-defect counterexample to Problem 1.)*

---

## 4. Exact Factor Complexity Difference $\Delta\mathcal{C}_{\mathbf{u}}(n)$

Notice the basic structural property of the block decomposition of $\mathbf{u}$: by induction on $k \ge 1$, $u_k$ is a concatenation of blocks $A_m$ ($1 \le m \le k$), where every two consecutive letters between distinct blocks are $a_4$ followed by $a_0$. Therefore:
- Every maximal monochromatic run in $\mathbf{u}$ is one of the five runs $a_i^{L_m}$ inside a unique block occurrence $A_m$ ($m \ge 1$), and thus has length $L_m$ for a unique $m \ge 1$ (since $L_1 < L_2 < \dots$).
- By induction on $k \ge m$ ($m \ge 1$), $u_k$ ends with $u_m$, and every **non-initial** occurrence of $u_m$ inside $u_k$ (i.e., starting at index $> 0$) is immediately preceded by a block $A_{m'}$ with $m' \ge m + 1$.
  *(Proof of the non-initial claim: for $k = m$, $u_m$ has no non-initial occurrence in $u_m$. For $k > m$, write $u_k = u_{k-1} A_k u_{k-1}$. Notice no occurrence of $u_m$ can overlap $A_k$ because $A_k$ contains runs of length $L_k > L_m$ whereas every run inside $u_m$ has length $\le L_m$. Hence every occurrence of $u_m$ in $u_k$ lies wholly inside either the leading $u_{k-1}$ or the trailing $u_{k-1}$. If it is non-initial in its enclosing $u_{k-1}$, the induction hypothesis applies; if it is initial in the trailing $u_{k-1}$, it is immediately preceded by $A_k$, and $k \ge m + 1$.)*
- By the exact same run-length observation, every occurrence of a block $A_m$ in $\mathbf{u}$ is the central block of a unique enclosing occurrence of $u_m = u_{m-1} A_m u_{m-1}$ (if we write $u_k$ as a sequence of blocks $A_j$, every $A_m$ is uniquely generated at the center of a $u_m$-subblock in the recursion $u_j = u_{j-1} A_j u_{j-1}$). In particular, every non-initial occurrence of $A_m$ (starting at index $> 0$) lies inside a non-initial $u_m$ and is immediately preceded by $A_{m'} u_{m-1}$ for some $m' \ge m + 1$.

Now compute $\Delta\mathcal{C}_{\mathbf{u}}(n) := \mathcal{C}_{\mathbf{u}}(n+1) - \mathcal{C}_{\mathbf{u}}(n) = \sum_{w \in \mathcal{L}_n(\mathbf{u})} (\mathrm{outdeg}(w) - 1)$:

- **For $n = 0$:** $\mathcal{L}_0(\mathbf{u}) = \{\varepsilon\}$ has $5$ right extensions, so $\Delta\mathcal{C}_{\mathbf{u}}(0) = 4$ and
  $$T_{\mathbf{u}}(0) = 4 + 2 - \mathcal{P}_{\mathbf{u}}(1) - \mathcal{P}_{\mathbf{u}}(0) = 4 + 2 - 5 - 1 = 0.$$
- **For $n \ge 1$:** By Lemma 1(2), every $w \in \mathcal{L}_n(\mathbf{u})$ ending in $a_i$ has right extensions forming a nonempty subset of $\{a_i, a_{i+1}\}$, so $\mathrm{outdeg}(w) \in \{1, 2\}$. Thus $\Delta\mathcal{C}_{\mathbf{u}}(n) = \#\mathrm{RS}_{\mathbf{u}}(n)$, where $\mathrm{RS}_{\mathbf{u}}(n)$ is the set of factors $w \in \mathcal{L}_n(\mathbf{u})$ with right extensions $\{a_i, a_{i+1}\}$.

**Lemma 3 (Exact classification of $\mathrm{RS}_{\mathbf{u}}(n)$).** For every $n \ge 1$,
$$\Delta\mathcal{C}_{\mathbf{u}}(n) = \#\mathrm{RS}_{\mathbf{u}}(n) = 5 + 4 \cdot \#\{m \ge 1 : L_m + 1 \le n \le 2L_m\} + \#\{m \ge 1 : L_m + 1 \le n \le 2L_m + |u_{m-1}|\}.$$

*Proof.* Partition $\mathrm{RS}_{\mathbf{u}}(n)$ by whether $w$ is monochromatic.

1. **Monochromatic factors ($w = a_i^n$, $i \in \mathbb{Z}_5$).** For every $i \in \mathbb{Z}_5$, choosing $m$ with $L_m > n$, the block $A_m$ contains both $a_i^{n+1}$ and $a_i^n a_{i+1}$, so $a_i^n \in \mathrm{RS}_{\mathbf{u}}(n)$. This contributes exactly **$5$** for every $n \ge 1$.

2. **Non-monochromatic factors.** Let $w \in \mathrm{RS}_{\mathbf{u}}(n)$ end in $a_i$ and contain at least one letter $\neq a_i$. Let $t \in \{1, \dots, n-1\}$ be the length of the maximal suffix of $w$ consisting only of $a_i$. By $\mathcal{L}_2(\mathbf{u})$, the letter immediately preceding this suffix is $a_{i-1}$, so $w = x a_{i-1} a_i^t$ for a unique $x \in \mathcal{A}^{n - 1 - t}$.
   - Because $w a_{i+1} \in \mathcal{L}(\mathbf{u})$, in any occurrence of $w a_{i+1}$ the suffix $a_i^t$ is a maximal $a_i$-run in $\mathbf{u}$, hence $t = L_m$ for a **unique** $m \ge 1$ (with $L_m \le n - 1$).
   - Because $w a_i \in \mathcal{L}(\mathbf{u})$ and $a_{i-1} \neq a_i$, in any occurrence of $w a_i$ the factor $a_i^{L_m}$ is a **proper prefix** of some maximal $a_i$-run $a_i^{L_{m'}}$, so $m' > m$.

   We analyze the two cases for $i \in \mathbb{Z}_5$, fixing $m \ge 1$:

   - **Case 2a ($i \in \{1, 2, 3, 4\}$):**
     - In any occurrence of $w a_{i+1}$, $a_i^{L_m}$ is the $i$-th run of an $A_m$, so it is preceded immediately by $a_{i-1}^{L_m}$; the letter just before $a_{i-1}^{L_m}$ is either absent (only when $i = 1$ and $m = 1$ at position $0$ of $\mathbf{u}$), $a_4$ (when $i = 1$ at any non-initial $A_1$ or any $m \ge 2$, since every non-initial $A_1$ follows an $A_{m'}$ and every $u_{m-1}$ with $m \ge 2$ ends with $a_4$), or $a_{i-2}$ (when $i \ge 2$). In every case, that letter is not $a_{i-1}$.
     - In any occurrence of $w a_i$, $a_i^{L_m}$ starts the $i$-th run of an $A_{m'}$ ($m' > m$), so it is preceded immediately by $a_{i-1}^{L_{m'}}$ with $L_{m'} > L_m$ (so the letter at distance $L_m + 1$ left of $a_i^{L_m}$ is $a_{i-1}$).
     - Comparing the two left contexts before $a_i^{L_m}$, they agree on the suffix $a_{i-1}^{L_m}$ and cannot agree at distance $L_m + 1$. Thus $x a_{i-1}$ must be a suffix of $a_{i-1}^{L_m}$, forcing $n - L_m \in [1, L_m]$ (i.e., $L_m + 1 \le n \le 2L_m$) and uniquely determining $w = a_{i-1}^{n - L_m} a_i^{L_m}$.
     - Conversely, for every $m \ge 1$, every $i \in \{1, 2, 3, 4\}$, and every $n \in [L_m + 1, 2L_m]$, setting $s := n - L_m \in [1, L_m]$, the word $a_{i-1}^s a_i^{L_m} a_{i+1}$ occurs in $A_m a_0$ (which appears in $\mathbf{u}$ since every block $A_m$ is immediately followed by $a_0$) and $a_{i-1}^s a_i^{L_m + 1}$ occurs in $A_{m+1}$ (since $L_{m+1} > L_m \ge s$). So this case contributes exactly **$4$** for each $m \ge 1$ with $L_m + 1 \le n \le 2L_m$.

   - **Case 2b ($i = 0$):**
     - In any occurrence of $w a_1$, $a_0^{L_m}$ is the first run of some $A_m$. Since $w$ contains $a_4$ before $a_0^{L_m}$, that occurrence of $A_m$ cannot start at position $0$ of $\mathbf{u}$ (for $m = 1$, $A_1$ starts at position $0$ only once; for $m \ge 2$, the initial copy of $A_m$ is preceded by $u_{m-1}$ of length $|u_{m-1}|$, leaving no $a_4$ beyond $|u_{m-1}|$ to the left). For every non-initial occurrence of $A_m$, its left context ends with $a_4^{L_{m'}} u_{m-1}$ for some $m' > m$; since $L_{m'} > L_m$, this left context ends with $a_4^{L_m + 1} u_{m-1}$.
     - In any occurrence of $w a_0$, $a_0^{L_m}$ is a proper prefix of the first run of some $A_{m''}$ with $m'' > m$. Immediately before $A_{m''}$ lies $u_{m'' - 1}$. Because $m'' - 1 \ge m$, $u_{m'' - 1}$ ends with $u_m = u_{m-1} A_m u_{m-1}$. Since $A_m$ ends with $a_3 a_4^{L_m}$ (as $L_m \ge 10 > 1$), the left context of $a_0^{L_m}$ ends with $a_3 a_4^{L_m} u_{m-1}$.
     - Comparing the two left contexts: for any non-initial $A_m$ and any $A_{m''}$ ($m'' > m$), both end with $a_4^{L_m} u_{m-1}$ and disagree at distance $L_m + |u_{m-1}| + 1$ ($a_4 \neq a_3$). For the initial $A_m$ ($m \ge 2$), the left context is $u_{m-1}$, which agrees with $a_3 a_4^{L_m} u_{m-1}$ on all of $u_{m-1}$ and terminates at distance $|u_{m-1}| + 1 < L_m + |u_{m-1}| + 1$.
     - Therefore $x a_4$ must be a suffix of $a_4^{L_m} u_{m-1}$, forcing $1 \le n - L_m \le L_m + |u_{m-1}|$ (i.e., $L_m + 1 \le n \le 2L_m + |u_{m-1}|$) and uniquely determining $w = \mathrm{suff}_{n - L_m}(a_4^{L_m} u_{m-1})\, a_0^{L_m}$.
     - Conversely, for every $m \ge 1$ and every $n \in [L_m + 1, 2L_m + |u_{m-1}|]$, let $s := n - L_m \in [1, L_m + |u_{m-1}|]$ and $w := \mathrm{suff}_s(a_4^{L_m} u_{m-1})\, a_0^{L_m}$. In $u_{m+1} = u_m A_{m+1} u_m = (u_{m-1} A_m u_{m-1}) A_{m+1} (u_{m-1} A_m u_{m-1})$:
       - the suffix $w a_1$ occurs across $A_{m+1} u_{m-1} A_m$ (since $A_{m+1}$ ends in $a_4^{L_{m+1}}$ with $L_{m+1} > L_m$, and $A_m$ begins with $a_0^{L_m} a_1$), and
       - the suffix $w a_0$ occurs across $A_m u_{m-1} A_{m+1}$ (since $A_m$ ends in $a_4^{L_m}$, and $A_{m+1}$ begins with $a_0^{L_{m+1}}$ with $L_{m+1} > L_m$).
       *(Note $w$ indeed contains $a_4$ before $a_0^{L_m}$ because $s \ge 1$ and the last letter of $a_4^{L_m} u_{m-1}$ is $a_4$, whether $m = 1$ with $u_0 = \varepsilon$ or $m \ge 2$ with $u_{m-1}$ ending in $a_4$.)*
       Thus this case contributes exactly **$1$** for each $m \ge 1$ with $L_m + 1 \le n \le 2L_m + |u_{m-1}|$.

Summing Type 1, Case 2a, and Case 2b yields the formula (uniqueness of $m$ and $(i, s)$ guarantees no double-counting). $\square$

---

## 5. Divergence of $\sum_{n=0}^{N} T_{\mathbf{u}}(n)$ to $-\infty$

Combining Lemma 1(3) and Lemma 3, since the intervals $I_k = [L_k + 1, 2L_k + |u_{k-1}|]$ ($k \ge 1$) are strictly pairwise disjoint by `(3)`, we have $T_{\mathbf{u}}(0) = 0$ and, for every $n \ge 1$,
$$T_{\mathbf{u}}(n) = \Delta\mathcal{C}_{\mathbf{u}}(n) + 2 - 5 - 5 = \Delta\mathcal{C}_{\mathbf{u}}(n) - 8 = \begin{cases}
+2 & \text{if } L_k + 1 \le n \le 2L_k \text{ for some } k \ge 1, \\
-2 & \text{if } 2L_k + 1 \le n \le 2L_k + |u_{k-1}| \text{ for some } k \ge 2, \\
-3 & \text{otherwise.}
\end{cases}$$

Let $S(N) := \sum_{n=0}^{N} T_{\mathbf{u}}(n)$. Then:
- $S(L_1) = S(10) = 10 \cdot (-3) = -30$, and $S(2L_1) = S(20) = -30 + 10 \cdot 2 = -10$ (since $u_0 = \varepsilon$, the $-2$ subinterval for $k = 1$ is empty).
- For every $k \ge 2$, the interval $[L_k + 1, L_{k+1}]$ splits into:
  - $[L_k + 1, 2L_k]$ ($L_k$ terms equal to $+2$),
  - $[2L_k + 1, 2L_k + |u_{k-1}|]$ ($|u_{k-1}|$ terms equal to $-2$),
  - $[2L_k + |u_{k-1}| + 1, L_{k+1}]$ ($L_{k+1} - 2L_k - |u_{k-1}|$ terms equal to $-3$).
- Therefore, for every $k \ge 2$:
  $$\begin{aligned}
  S(2L_k) - S(2L_{k-1}) &= -2|u_{k-2}| - 3\bigl(L_k - 2L_{k-1} - |u_{k-2}|\bigr) + 2L_k \\
  &= -L_k + 6L_{k-1} + |u_{k-2}| \\
  &= -\frac{27}{8} \cdot 10^{k-1} - \frac{25}{4} \cdot 2^{k-2} \\
  &< -3 \cdot 10^{k-1}.
  \end{aligned}$$
  By induction on $k \ge 1$ (base $S(2L_1) = -10 < -3 \cdot 10^0 = -3$), we have $S(2L_k) < -3 \cdot 10^{k-1}$ for all $k \ge 1$.
- Finally, for every $k \ge 1$ and every $N \in [L_k, L_{k+1}]$, since $T_{\mathbf{u}}(n) = +2 > 0$ on $[L_k + 1, 2L_k]$ and $T_{\mathbf{u}}(n) \le -2 < 0$ on $[2L_k + 1, L_{k+1}]$, the partial sum $S(N)$ attains its maximum on $[L_k, L_{k+1}]$ at $N = 2L_k$:
  $$S(N) \le S(2L_k) < -3 \cdot 10^{k-1} \qquad \text{for all } N \in [L_k, L_{k+1}].$$
  (And for $0 \le N \le 10$, $S(N) = -3N \le 0$.)

Hence
$$\lim_{N \to +\infty} \sum_{n=0}^{N} T_{\mathbf{u}}(n) = -\infty \;\neq\; +\infty = 2D(\mathbf{u}),$$
disproving Problem 1 of `arXiv:1101.5083v1`. $\square$

---

## 6. Remark on Smaller Alphabet ($r = 3$)

With the identical construction on $r = 3$ letters ($A_k = a_0^{L_k} a_1^{L_k} a_2^{L_k}$, $L_k = 10^k$), $\mathcal{P}_{\mathbf{u}}(n) = 3$ for all $n \ge 1$, $T_{\mathbf{u}}(0) = 0$, and for $n \ge 1$: $T_{\mathbf{u}}(n) = +2$ on $[L_k+1, 2L_k]$, $0$ on $[2L_k+1, 2L_k+|u_{k-1}|]$, and $-1$ elsewhere. Its partial sums oscillate between $-\infty$ and $+\infty$ ($\liminf S(N) = -\infty$, $\limsup S(N) = +\infty$), whereas the $r = 5$ construction above diverges strictly to $-\infty$.

---

## 7. Exact Computational Verification

Verified by the zero-float, AST-clean script [verify.py](./verify.py) (run with `.venv/bin/python -B -W error -u targets/balkova-1101.5083-br-nonrev-recurrent/verify.py`, exit `0`, printing `PASS: ALL_CHECKS_PASSED`):

1. Exact length identity $4|u_k| = 25(10^k - 2^k)$, strict interval disjointness $2L_k + |u_{k-1}| < L_{k+1}$, and exact step identity $8(S(2L_k) - S(2L_{k-1})) = -27 \cdot 10^{k-1} - 50 \cdot 2^{k-2}$ for all $k \le 15$ (giving $S(10) = -30$, $S(20) = -10$, $S(100) = -250$, $S(200) = -50$, $S(10^3) = -2400$, $S(2 \cdot 10^3) = -400$, $S(10^4) = -23800$, $S(2 \cdot 10^4) = -3800$, $S(10^5) = -237600$, $S(2 \cdot 10^5) = -37600$, $S(10^6) = -2375200$).
2. Exhaustive exact infinite-word factor-set verification on `Ls = [1, 10, 100, 1000]` (including exact $\mathcal{L}_2(\mathbf{u})$ check, prefix/suffix recurrence, exact $\mathcal{P}_{\mathbf{u}}(n) = 5$, $\Delta\mathcal{C}_{\mathbf{u}}(n) = \#\mathrm{RS}_{\mathbf{u}}(n) = \text{Lemma 3}$ with `0` mismatches for all $n \in \{0, \dots, 269\} \cup \{271, 300, 400, 500, 750, 998\}$, and direct partial-sum match at $N = 269$).
3. Explicit complete-return-word & exact LPS defect witness verification for $L_k \in \{1, 10, 100\}$ on $u_4$ (`Ls = [1, 10, 100, 1000]`): confirming `v_k` starts and ends with $a_0^{L_k}$ with no interior occurrence, contains `ab` and no `ba`, and $a_0^{L_k}$ is the exact longest palindromic suffix of the prefix ending at `v_k`.
4. Direct checkpoints on the actual $L_k = 10^k$ word (`Ls = [10, 100, 1000]`) across $16$ values $n \in \{0, 1, 2, 10, 11, 20, 21, 50, 100, 101, 200, 201, 250, 251, 500, 998\}$ (`0` mismatches).
5. Exact verification of the $r = 3$ oscillating variant across boundary checkpoints on both `Ls = [1, 10, 100, 1000]` ($18$ values) and the $L_k = 10^k$ parameterization `Ls = [10, 100, 1000]` ($16$ values, plus exact partial sums $S(L_k) \to -\infty$ and $S(2L_k) \to +\infty$ for $k \le 7$; `0` mismatches).
