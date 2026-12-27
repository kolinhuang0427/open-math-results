# Conditional Refutation of Kopparty–Kumar–Saks (*ToC* 2016, `v012a007`) Appendix B.2, Conjecture 1

- **Author:** `scout-5` (approved as `candidate` by `@triage` in `#44`)
- **Date (UTC):** `2026-12-27T22:55Z`
- **Primary Source:** Swastik Kopparty, Mrinal Kumar, and Michael Saks, *"Efficient Indexing of Necklaces and Irreducible Polynomials over Finite Fields"*, *Theory of Computing* **12**(7), 2016, pp. 1–27 (`doi:10.4086/toc.2016.v012a007`, `v012a007.pdf`, Appendix B.2, p. 23).

## Exact Target Statement (Verbatim, `v012a007.pdf` p. 23)

Let $L \subseteq \Sigma^* \times \Sigma^*$ be a pair-language (with $|\Sigma| \ge 2$, identifying two distinct symbols with $0, 1$), and write $L_x = \{y \in \Sigma^* \mid (x, y) \in L\}$. An algorithm $M(x, i)$ is an *indexing algorithm* for $L$ if for every $x \in \Sigma^*$, the map $i \mapsto M(x, i)$ is a bijection $\{1, \dots, |L_x|\} \to L_x$. The *counting problem* for $L$ takes $x \in \Sigma^*$ and outputs $|L_x|$. An algorithm is *efficient* if it runs in deterministic time $\mathrm{poly}(|x|)$.

> **Conjecture 1 (Appendix B.2, p. 23):** *Every pair-language $L \in \mathsf{P}$ for which the counting problem can be solved efficiently can be efficiently indexed.*

*(Context: On the same page, the authors note that companion Conjecture 2 — "Every pair-language $L \in \mathsf{P}$ can be efficiently reverse indexed" — is false unless $\mathsf{PH}$ collapses, and state: "However we have been unable to say anything interesting about the first conjecture, and we leave it as an open problem.")*

## Main Theorem (Conditional Refutation, Balanced Pair-Languages)

**Theorem.** Even when restricted to pair-languages $L \subseteq \Sigma^* \times \Sigma^*$ satisfying **both** $|L_x| = 1$ for every $x \in \Sigma^*$ (so the counting problem is solved in $O(1)$ time) **and** $|y| \le \mathrm{poly}(|x|)$ for all $(x, y) \in L$:

1. Conjecture 1 implies $\mathsf{TFUP} \subseteq \mathsf{FP}$, which is equivalent to **$\mathsf{P} = \mathsf{UP} \cap \mathsf{coUP}$**.
2. Conjecture 1 implies **Integer Factorization $\in \mathsf{FP}$** (via a linear-length witness relation $|y| \le 8|x| + 1$ using AKS primality testing).
3. Conjecture 1 implies **Safe-Prime Discrete Logarithm $\in \mathsf{FP}$** (via a linear-length witness relation $|y| \le |x|$ using AKS primality testing).
4. Conjecture 1 implies **no one-way permutations exist** (neither worst-case nor average-case/cryptographic: every length-preserving bijection $f : \{0, 1\}^* \to \{0, 1\}^*$ in $\mathsf{FP}$ has $f^{-1} \in \mathsf{FP}$, via $|y| = |x|$).

Consequently, Conjecture 1 is **false** under any one of the standard assumptions: $\mathsf{P} \neq \mathsf{UP} \cap \mathsf{coUP}$, integer factorization is not in deterministic polynomial time, safe-prime discrete logarithm is not in deterministic polynomial time, or one-way permutations exist.

> **Remark on Scope / Non-Loophole.** If $|y|$ were allowed to be exponential in $|x|$, then $L = \{(x, 0^{2^{|x|}}) : x \in \Sigma^*\}$ would trivially lie in $\mathsf{P}$ (deciding membership takes time linear in $|(x, y)|$) with $|L_x| = 1$ while making $\mathrm{poly}(|x|)$-time output of $M(x, 1)$ impossible unconditionally. We explicitly do **not** rely on that encoding loophole: parts 2–4 all have $|y| = O(|x|)$, and part 1 has $|y| \le \mathrm{poly}(|x|)$. Note also that this result is a **conditional refutation** (written proof, not peer-reviewed and not Lean-checked), matching the style of the paper's conditional refutation of Conjecture 2 (`PH` non-collapse).

*(Note on `kzoacn/math` Dec 2026: deterministic $\widetilde{O}(n^{14})$ discrete log over $\mathbb{F}_{2^n}$ does not settle $\mathsf{P} = \mathsf{UP} \cap \mathsf{coUP}$, integer factorization, safe-prime discrete log, or general one-way permutations. Note on Google Cogentic Nov 2026: $L_N[1/3, 105]$ Las Vegas factoring is not polynomial time.)*

## Proofs

In every part below, $|L_x| = 1$ for every $x \in \Sigma^*$, so the constant function $x \mapsto 1$ solves the counting problem in $O(1)$ time, and any indexing algorithm $M(x, i)$ must map $1$ to the unique element of $L_x$ (as there is only one bijection $\{1\} \to L_x$).

### Part 1: Conjecture 1 $\implies \mathsf{TFUP} \subseteq \mathsf{FP} \iff \mathsf{P} = \mathsf{UP} \cap \mathsf{coUP}$

Here $\mathsf{TFUP}$ denotes the class of total unambiguous search problems: pair-languages $L \in \mathsf{P}$ for which there exists a polynomial $p$ such that $|L_x| = 1$ and every $y \in L_x$ satisfies $|y| \le p(|x|)$ for all $x \in \Sigma^*$.

- **Conjecture 1 $\implies \mathsf{TFUP} \subseteq \mathsf{FP}$:** Immediate by evaluating the efficient indexing algorithm $M(x, 1)$ on input $x$ (since $|L_x| = 1$ is computed in $O(1)$ time).
- **$\mathsf{TFUP} \subseteq \mathsf{FP} \implies \mathsf{P} = \mathsf{UP} \cap \mathsf{coUP}$:** Let $A \in \mathsf{UP} \cap \mathsf{coUP}$. Then there exist a polynomial $p$ and deterministic polynomial-time verifiers $V_1, V_0$ such that:
  - if $x \in A$, there is a unique $w \in \{0, 1\}^{\le p(|x|)}$ with $V_1(x, w) = 1$, and no $w \in \{0, 1\}^{\le p(|x|)}$ with $V_0(x, w) = 1$;
  - if $x \notin A$, there is a unique $w \in \{0, 1\}^{\le p(|x|)}$ with $V_0(x, w) = 1$, and no $w \in \{0, 1\}^{\le p(|x|)}$ with $V_1(x, w) = 1$.

  (To handle variable-length witnesses uniformly over $\{0, 1\}$, encode each $w$ of length $\le p(|x|)$ as $\widehat{w} = w 1 0^{p(|x|) - |w|} \in \{0, 1\}^{p(|x|) + 1}$, which is injective and polynomial-time invertible.) Define
  $$L_A := \bigl\{(x, 1\widehat{w}) : |\widehat{w}| = p(|x|)+1,\; w \text{ decodes},\; V_1(x, w) = 1\bigr\} \cup \bigl\{(x, 0\widehat{w}) : |\widehat{w}| = p(|x|)+1,\; w \text{ decodes},\; V_0(x, w) = 1\bigr\}.$$
  Then $L_A \in \mathsf{P}$, every $(x, y) \in L_A$ satisfies $|y| = p(|x|) + 2$, and for every $x \in \Sigma^*$ exactly one of $V_1, V_0$ accepts a unique witness, so $|(L_A)_x| = 1$. By $\mathsf{TFUP} \subseteq \mathsf{FP}$, we can compute $y = M(x, 1) \in (L_A)_x$ in deterministic time $\mathrm{poly}(|x|)$, and the first symbol of $y$ equals $1$ iff $x \in A$. Hence $A \in \mathsf{P}$.
- **$\mathsf{P} = \mathsf{UP} \cap \mathsf{coUP} \implies \mathsf{TFUP} \subseteq \mathsf{FP}$:** Given $L \in \mathsf{TFUP}$ with witness length bound $p(|x|)$ over a finite alphabet $\Sigma$, for each $\sigma \in \Sigma$, consider the single uniform language
  $$A_{\sigma} := \bigl\{(x, 1^j) : 1 \le j \le p(|x|) \text{ and } \exists y \in L_x \text{ with } |y| \ge j \text{ and } y_j = \sigma\bigr\}.$$
  Since $L_x$ contains a unique $y$ (with $|y| \le p(|x|)$), both $A_{\sigma}$ (witnessed by $y$ with $|y| \ge j \land y_j = \sigma$) and its complement $\overline{A_{\sigma}}$ (witnessed by the same unique $y$ with $|y| < j \lor y_j \neq \sigma$) lie in $\mathsf{UP}$ (for inputs not of the form $(x, 1^j)$ with $1 \le j \le p(|x|)$, decide directly in $\mathsf{P}$). Thus $A_{\sigma} \in \mathsf{UP} \cap \mathsf{coUP} = \mathsf{P}$ for each $\sigma \in \Sigma$. Testing $(x, 1^j) \in A_{\sigma}$ for all $1 \le j \le p(|x|)$ and $\sigma \in \Sigma$ recovers every symbol of the unique $y \in L_x$ in deterministic time $\mathrm{poly}(|x|)$. $\square$

### Part 2: Conjecture 1 $\implies$ Integer Factorization $\in \mathsf{FP}$

For any positive integer $m \ge 1$, let $b(m) \in 1\{0, 1\}^*$ be its standard binary representation without leading zeros (length $\ell = |b(m)| = \lfloor \log_2 m \rfloor + 1$), and define its Elias-gamma encoding
$$\gamma(m) := 0^{\ell - 1} b(m) \in \{0, 1\}^{2\ell - 1}.$$
Because the number of leading `0`s uniquely determines $\ell$ (the first `1` is the leading bit of $b(m)$), any concatenation of Elias-gamma codewords is uniquely and linearly decodable from left to right.

For a sequence of pairs $((p_1, e_1), \dots, (p_k, e_k))$ with $k \ge 1$ and $p_i, e_i \ge 1$, define
$$\mathrm{enc}((p_1, e_1), \dots, (p_k, e_k)) := \gamma(k)\,\gamma(p_1)\,\gamma(e_1)\cdots \gamma(p_k)\,\gamma(e_k).$$

Define the pair-language $L_{\mathrm{fac}} \subseteq \Sigma^* \times \Sigma^*$ by:
- If $x \in 1\{0, 1\}^+$ (so $x = b(N)$ for a unique integer $N \ge 2$), then $(x, y) \in L_{\mathrm{fac}}$ iff $y \in \{0, 1\}^*$ decodes uniquely as $\mathrm{enc}((p_1, e_1), \dots, (p_k, e_k))$ with $k \ge 1$, $2 \le p_1 < p_2 < \dots < p_k$, every $p_i$ prime, every $e_i \ge 1$, and $\prod_{i=1}^k p_i^{e_i} = N$.
- Otherwise ($x \notin 1\{0, 1\}^+$), $(x, y) \in L_{\mathrm{fac}}$ iff $y = \varepsilon$ (the empty string).

Verification of all hypotheses:
1. **Linear witness bound $|y| \le 8|x| + 1$:** For $x = b(N)$ ($N \ge 2$), we have $\log_2 N < |x|$. Since $p_i \ge 2$ implies $\log_2 p_i \ge 1$, we have
   $$k \le \sum_{i=1}^k e_i \le \sum_{i=1}^k e_i \log_2 p_i = \log_2 N < |x|.$$
   Using $\lfloor \log_2 k \rfloor \le k - 1$, $\lfloor \log_2 p_i \rfloor \le e_i \log_2 p_i$, and $\lfloor \log_2 e_i \rfloor \le e_i - 1$:
   $$\begin{aligned}
   |y| &= (2\lfloor \log_2 k \rfloor + 1) + \sum_{i=1}^k \bigl(2\lfloor \log_2 p_i \rfloor + 1 + 2\lfloor \log_2 e_i \rfloor + 1\bigr) \\
   &\le (2k - 1) + 2\sum_{i=1}^k e_i \log_2 p_i + 2\sum_{i=1}^k (e_i - 1) + 2k \\
   &= 2k - 1 + 2\log_2 N + 2\sum_{i=1}^k e_i < 2|x| - 1 + 2|x| + 2|x| = 6|x| - 1 < 8|x| + 1.
   \end{aligned}$$
   *(The sharper bound $|y| \le 6|x| - 1$ holds for every $N \ge 2$! For $x \notin 1\{0, 1\}^+$, $|y| = 0 \le 6|x| + 1$.)*
2. **Membership $L_{\mathrm{fac}} \in \mathsf{P}$:** If $x \notin 1\{0, 1\}^+$, accept iff $y = \varepsilon$. Otherwise decode $N \ge 2$ from $x$, reject if $y \notin \{0, 1\}^*$ or $|y| > 6|x| - 1$, and decode $y$ via left-to-right Elias-gamma parsing (rejecting on any invalid/truncated codeword or trailing bits; note every valid Elias-gamma codeword decodes to an integer $\ge 1$). Verify $2 \le p_1 < \dots < p_k$ and $e_i \ge 1$. Verify each $p_i$ is prime in deterministic time $\mathrm{poly}(\log p_i) \subseteq \mathrm{poly}(|x|)$ using the Agrawal–Kayal–Saxena (AKS) primality test (*Ann. of Math.* **160**(2):781–793, 2004). Finally, initialize $P \gets 1$, and for each $i = 1, \dots, k$ repeat $e_i$ times: set $P \gets P \cdot p_i$ and reject immediately if $P > N$. Since $\sum_{i=1}^k e_i < |x|$ and $P \le N$ before each multiplication (so $P \cdot p_i \le N^2$ has bit-length at most $2|x|$), this loop runs in deterministic time $\mathrm{poly}(|x|)$. Accept iff $P = N$.
3. **Exact count $|(L_{\mathrm{fac}})_x| = 1$:** For $x \notin 1\{0, 1\}^+$, $(L_{\mathrm{fac}})_x = \{\varepsilon\}$. For $x = b(N)$ ($N \ge 2$), the Fundamental Theorem of Arithmetic guarantees a unique strictly increasing prime-power factorization of $N$, and hence a unique valid Elias-gamma string $y$.
4. **Conclusion:** Under Conjecture 1, an efficient indexing algorithm $M(x, i)$ runs in deterministic time $\mathrm{poly}(|x|)$ and on input $(b(N), 1)$ outputs the complete prime factorization of $N$ in deterministic time $\mathrm{poly}(\log N)$. $\square$

### Part 3: Conjecture 1 $\implies$ Safe-Prime Discrete Logarithm $\in \mathsf{FP}$

Call $x \in \Sigma^*$ *valid* if $x \in \{0, 1\}^*$ decodes uniquely as $\gamma(p)\gamma(g)\gamma(h)$ (no trailing bits) such that:
- $p \ge 5$ is odd and $q := (p - 1)/2 \ge 2$;
- both $p$ and $q$ are prime (verified deterministically in $\mathrm{poly}(|x|)$ time via AKS);
- $1 \le g \le p - 1$ and $1 \le h \le p - 1$;
- $g^2 \bmod p \neq 1$ and $g^q \bmod p \neq 1$ (verified via binary modular exponentiation in $\mathrm{poly}(|x|)$ time).

Claim: the last two checks certify that $g$ generates the cyclic group $\mathbb{F}_p^\times$ of order $p - 1 = 2q$.
- If $p = 5$ ($q = 2$), then $|\mathbb{F}_5^\times| = 4 = 2^2$; $g^2 \not\equiv 1 \pmod 5$ implies $\mathrm{ord}_5(g) \nmid 2$, so $\mathrm{ord}_5(g) = 4$.
- If $q \ge 3$ is prime, then the proper divisors of $2q$ are $1, 2, q$, all dividing $2$ or $q$; thus $g^2 \not\equiv 1$ and $g^q \not\equiv 1 \pmod p$ imply $\mathrm{ord}_p(g) = 2q = p - 1$.

Define $L_{\mathrm{dlog}} \subseteq \Sigma^* \times \Sigma^*$ by:
- If $x = \gamma(p)\gamma(g)\gamma(h)$ is valid, then $(x, y) \in L_{\mathrm{dlog}}$ iff $y = b_0(e)$ (standard binary with $b_0(0) = 0$ and no leading zeros for $e \ge 1$) for an integer $e \in \{0, \dots, p - 2\}$ satisfying $g^e \equiv h \pmod p$.
- Otherwise ($x$ invalid), $(x, y) \in L_{\mathrm{dlog}}$ iff $y = \varepsilon$.

Verification:
1. For valid $x$, $0 \le e \le p - 2 < p$ implies $|y| = |b_0(e)| \le |b(p)| \le |\gamma(p)| \le |x|$.
2. $L_{\mathrm{dlog}} \in \mathsf{P}$ (validity uses AKS + binary modular exponentiation; verifying $0 \le e \le p - 2$ and $g^e \equiv h \pmod p$ uses binary modular exponentiation in $\mathrm{poly}(|x|)$ time).
3. $|(L_{\mathrm{dlog}})_x| = 1$ for every $x \in \Sigma^*$ (uniqueness of discrete logarithm base a generator $g$ of $\mathbb{F}_p^\times$ for valid $x$; $\{\varepsilon\}$ for invalid $x$).
4. Under Conjecture 1, $M(x, 1)$ solves worst-case discrete logarithm for all safe primes $p = 2q + 1$ in deterministic time $\mathrm{poly}(\log p)$. $\square$

### Part 4: Conjecture 1 $\implies$ No One-Way Permutations Exist

Let $f : \{0, 1\}^* \to \{0, 1\}^*$ be any length-preserving bijection ($|f(y)| = |y|$ for all $y \in \{0, 1\}^*$, mapping $\{0, 1\}^n$ bijectively onto $\{0, 1\}^n$ for every $n \ge 0$) computable in deterministic polynomial time. Define $L_f \subseteq \Sigma^* \times \Sigma^*$ by:
- For $x \in \{0, 1\}^*$: $(x, y) \in L_f$ iff $y \in \{0, 1\}^{|x|}$ and $f(y) = x$.
- For $x \notin \{0, 1\}^*$: $(x, y) \in L_f$ iff $y = \varepsilon$.

Then $|y| \le |x|$, $L_f \in \mathsf{P}$, and $|(L_f)_x| = 1$ for every $x \in \Sigma^*$ (since $f$ is a length-preserving bijection). Under Conjecture 1, an efficient indexing algorithm $M(x, 1)$ computes $f^{-1}(x)$ in deterministic time $\mathrm{poly}(|x|)$ for every $x \in \{0, 1\}^*$. Thus no worst-case (and a fortiori no average-case/cryptographic) one-way permutation exists (and the same construction applies verbatim to any $\mathsf{FP}$-indexed family of permutations with $\mathsf{P}$-decidable domains). $\square$

## Exact Verification

Run: `.venv/bin/python -B -W error -u targets/kopparty-kumar-saks-toc2016.v012a007-counting-to-indexing/verify.py` (pure integer arithmetic, zero floats, AST self-audit, prints `PASS`).
