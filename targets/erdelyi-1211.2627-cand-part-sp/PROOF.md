# Proof: Candidate Partition Single-Peaked Consistency is NP-complete (Even for 4 Voters)

## Theorem

**Theorem.** *Candidate Partition Single-Peaked Consistency* (Erdélyi, Lackner & Pfandler, *JAIR* **58**:297–337, 2017, `doi:10.1613/jair.5210`, Definition 3.9 p. 305, Decision Problems p. 307, Section 7 p. 330, Table 2 p. 331) is **$\mathrm{NP}$-complete**, even when restricted to profiles with exactly $4$ pairwise distinct strict votes (in the nontrivial instances).

**Simultaneous scope remarks:**
1. **Shared axis vs. independent axes:** The reduction simultaneously proves $\mathrm{NP}$-completeness whether all parts $C_1, \ldots, C_{k+1}$ must be single-peaked with respect to a single shared axis $A$ (Definition 3.9, p. 305) or may each choose their own axis $A_i$ on $C_i$.
2. **Nonempty vs. possibly-empty partitions:** For every constructed instance, $k$ is a positive integer ($k \ge 1$) and $k + 1 \le |C|$ (in the nontrivial case $1 \le k \le |C| - 2$), so both conventions (requiring $C_i \neq \emptyset$ for all $i$, or allowing empty parts) are equivalent.
3. **Footnote 2 (p. 307) off-by-1 invariance:** Footnote 2 (p. 307) writes $C_1, \ldots, C_k$ where Definition 3.9 (p. 305), Example 1 (p. 305), and Proposition 6.22 (p. 330) use $C_1, \ldots, C_{k+1}$; under the $k$-parts convention one sets $k := K$ in Case 4 and $k = 2$ in $E_{\mathrm{yes}}, E_{\mathrm{no}}$ (yielding the identical hardness result, including when using the 4-vote $E_{\mathrm{yes},4} = ([4], \mathcal{P}((3,1,4,2)))$ since $(3,1,4,2)$ is not $1$-coverable).
4. **Explicit non-claim (fixed $k$):** This settles the decision problem of Sec. 3, p. 307 (where $k$ is part of the input, as asked in Sec. 7 p. 330 and Table 2 p. 331). It does **not** settle fixed-$k$ *$k$-Candidate Partition Single-Peaked Consistency* (e.g., $k = 1$ with unbounded voter count $|\mathcal{P}|$). On our $4$-vote image family, fixed $k$ is in fact fixed-parameter tractable in $k$ by Heggernes, Kratsch, Lokshtanov, Raman & Saurabh (*Inf. Comput.* **231**:109–116, 2013, `doi:10.1016/j.ic.2013.08.007`).

---

## Known NP-Complete Source Problem

**Definition ($K$-Coverable Permutation / Monotone Subsequence Partition).**
Given a permutation $\pi$ of $[n] = \{1, \ldots, n\}$ (written as the sequence $(\pi(1), \ldots, \pi(n))$) and a positive integer $K$, decide whether $[n]$ can be partitioned into $K$ subsets $S_1, \ldots, S_K$ such that for every $i \in \{1, \ldots, K\}$, the subsequence of $\pi$ formed by the elements of $S_i$ is *monotone* (either strictly increasing or strictly decreasing).

Equivalently, let $G(\pi)$ be the permutation graph on vertex set $[n]$ where $a < b$ are adjacent iff $\pi^{-1}(a) < \pi^{-1}(b)$ (equivalently, the complement of the standard inversion graph; note a permutation graph is self-complementary as a class via $\pi \mapsto \pi^{\mathrm{rev}}$). Cliques correspond to strictly increasing subsequences and independent sets to strictly decreasing subsequences, so $\pi$ is $K$-coverable iff the cochromatic number $z(G(\pi))$ is at most $K$.

**Cited Theorem (Wagner, 1984).** *Deciding whether a given permutation $\pi$ is $K$-coverable (with $K$ part of the input) is $\mathrm{NP}$-complete.*
- Primary reference: K. W. Wagner, *"Monotonic coverings of finite sets"*, *Elektronische Informationsverarbeitung und Kybernetik* (EIK), **20**(12):633–639, 1984.
- Verified as cited in: D. Wärn, *"Partitioning permutations into monotone subsequences"*, `arXiv:2102.10328v1` (Section 1, p. 1, and Reference 8, p. 11): *"Wagner showed that the problem of recognising $k$-coverable permutations is NP-complete."* (And in the parameterized literature: Heggernes, Kratsch, Lokshtanov, Raman & Saurabh, *I&C* 2013, `doi:10.1016/j.ic.2013.08.007` / *LNCS* 2010, `doi:10.1007/978-3-642-13731-0_32`.)
- Note on distinctness: since all elements of $\pi$ are distinct, weakly monotone equals strictly monotone, and covering $\pi$ by $\le K$ monotone subsequences is equivalent to partitioning $[n]$ into $\le K$ monotone subsequences (removing duplicate occurrences preserves monotonicity).

---

## Proof of Membership in NP

Given an election $E = (C, \mathcal{P})$ and a positive integer $k$ (encoded in binary):
- If $k \ge |C|$ ($k + 1 > |C|$): accept immediately if empty parts are allowed (partition $C$ into singletons padded with empty parts); reject immediately under the strict nonempty-partition convention.
- If $k = |C| - 1$ ($k + 1 = |C|$): accept immediately (partition $C$ into $|C|$ singletons, each trivially single-peaked on any axis $A$).
- If $1 \le k \le |C| - 2$ ($k + 1 < |C|$): a polynomial-size witness consists of an axis $A$ (a total order on $C$, size $O(|C| \log |C|)$) and a partition $C_1, \ldots, C_{k+1}$ of $C$ (size $O(|C| \log |C|)$) — or, for the independent-axes variant, $(C_1, \ldots, C_{k+1}, A_1, \ldots, A_{k+1})$ (still total size $O(|C| \log |C|)$ since $\sum_i |C_i| = |C|$). By Proposition 6.22 (*JAIR* **58**, p. 330), checking that $C_1, \ldots, C_{k+1}$ partitions $C$ and that $\mathcal{P}[C_i]$ is single-peaked with respect to $A[C_i]$ (resp. $A_i$) for every $i \in \{1, \ldots, k+1\}$ takes $O(|\mathcal{P}| \cdot |C|)$ time (or directly via Lemma 4.2, p. 307, in $O(|\mathcal{P}| \cdot |C|^3)$ time).

Thus *Candidate Partition Single-Peaked Consistency* is in $\mathrm{NP}$ (under both shared-axis and independent-axes semantics, and both nonempty and possibly-empty conventions).

---

## Reduction and Key Lemmas

### Construction

Given an instance $(\pi, K)$ of $K$-Coverable Permutation with $\pi : [n] \to [n]$ and integer $K \ge 1$:

First handle trivial boundary cases in $O(n)$ time so that every output instance has a positive integer $k \ge 1$ and pairwise distinct votes:
- Fix a small **trivial YES instance** $E_{\mathrm{yes}} = (\{1, 2\}, (v_1^{\mathrm{y}}), k = 1)$ where $v_1^{\mathrm{y}} : 1 \succ 2$. (Partition $C_1 = \{1\}, C_2 = \{2\}$; both have size $1$, so $\mathcal{P}[C_1], \mathcal{P}[C_2]$ are single-peaked on $A : 1 > 2$.)
- Fix a small **trivial NO instance** $E_{\mathrm{no}} = ([6], \mathcal{P}(\pi_{\mathrm{no}}), k = 1)$ built from $\pi_{\mathrm{no}} = (1, 3, 2, 6, 5, 4)$ using the 4-vote profile below. (Verified below to require $3$ monotone subsequences, hence not $1$-candidate partition single-peaked consistent.)
- **Case 1 ($K \ge n$):** output $E_{\mathrm{yes}}$ (every permutation of length $n$ partitions into $n \le K$ singletons, each monotone).
- **Case 2 ($\pi$ is strictly increasing or strictly decreasing):** output $E_{\mathrm{yes}}$ (since $K \ge 1$, $\pi$ itself is a $1$-cover, hence a $K$-cover).
- **Case 3 ($K = 1$ and $\pi$ is not monotone):** output $E_{\mathrm{no}}$ (since $\pi$ cannot be covered by $1$ monotone subsequence).
- **Case 4 ($2 \le K \le n - 1$ and $\pi$ is not monotone):** set $C = [n]$, $k = K - 1$ (so $1 \le k \le n - 2$ is a positive integer with $k + 1 = K < n$), and define the $4$-vote profile $\mathcal{P}(\pi) = (v_1, v_2, v_3, v_4)$ (listing candidates from most preferred to least preferred, i.e., $x \succ_v y \iff \mathrm{pos}_v(x) < \mathrm{pos}_v(y)$):
  - $v_1 : 1 \succ 2 \succ \cdots \succ n$ ($\mathrm{pos}_{v_1}(x) = x$),
  - $v_2 : n \succ n - 1 \succ \cdots \succ 1$ ($\mathrm{pos}_{v_2}(x) = n + 1 - x$),
  - $v_3 : \pi(1) \succ \pi(2) \succ \cdots \succ \pi(n)$ ($\mathrm{pos}_{v_3}(x) = \pi^{-1}(x)$),
  - $v_4 : \pi(n) \succ \pi(n - 1) \succ \cdots \succ \pi(1)$ ($\mathrm{pos}_{v_4}(x) = n + 1 - \pi^{-1}(x)$).

Clearly the reduction runs in $O(n)$ time and produces $4$ strict linear orders on $n$ candidates. Moreover, in Case 4 (and in $E_{\mathrm{no}}$), since $\pi$ is neither $(1, \ldots, n)$ nor $(n, \ldots, 1)$ (and $n \ge 3$ follows from non-monotonicity), $v_3 \notin \{v_1, v_2\}$ and $v_4 = \overline{v_3} \notin \{v_1, v_2\}$, while $v_1 \neq v_2$ and $v_3 \neq v_4$; hence all $4$ votes are **pairwise distinct**.

*(For readers preferring exact $4$ distinct votes even in the YES case, $E_{\mathrm{yes}}$ may be replaced by $([4], \mathcal{P}((3,1,4,2)), k = 1)$, since $(3,1,4,2)$ is non-monotone and splits into the two increasing subsequences $\{1, 2\}$ and $\{3, 4\}$ — in fact, `verify.py` verifies that $([4], \mathcal{P}((3,1,4,2)), k = 1)$ is a YES instance with $4$ pairwise distinct strict votes!)*

---

### Lemma 1 (Axis Rigidity on Every Part)

Let $A^* : 1 > 2 > \cdots > n$ be the standard axis on $[n]$, and let $\overline{A^*} : n > \cdots > 1$ be its reverse. For every nonempty subset $S \subseteq [n]$ and every axis $B$ on $S$, the profile $\mathcal{P}(\pi)[S]$ is single-peaked with respect to $B$ only if $B \in \{A^*[S], \overline{A^*}[S]\}$.

**Proof.** The restricted profile $\mathcal{P}(\pi)[S]$ contains $v_1[S]$ and its exact reverse $v_2[S] = \overline{v_1[S]}$. If $|S| \le 2$, every total order on $S$ is either $A^*[S]$ or $\overline{A^*}[S]$. If $|S| \ge 3$, Lemma 4.1 (*JAIR* **58**, p. 307) applied to $\mathcal{P}(\pi)[S]$ implies that $\mathcal{P}(\pi)[S]$ can only be single-peaked with respect to $A^*[S]$ or $\overline{A^*}[S]$. (Indeed, if $x < y < z$ in $S$ and $y$ is not between $x$ and $z$ on $B$, then either $x >_B z >_B y$ or $y >_B z >_B x$ yields a valley at $z$ in $v_1[S]$ since $x \succ_{v_1} z$ and $y \succ_{v_1} z$; or $z >_B x >_B y$ or $y >_B x >_B z$ yields a valley at $x$ in $v_2[S]$ since $z \succ_{v_2} x$ and $y \succ_{v_2} x$.) $\square$

---

### Lemma 2 (Monotone Characterization)

Let $S \subseteq [n]$ be nonempty and let $B \in \{A^*[S], \overline{A^*}[S]\}$. Then $\mathcal{P}(\pi)[S]$ is single-peaked with respect to $B$ if and only if the subsequence of $\pi$ formed by the elements of $S$ is monotone (strictly increasing or strictly decreasing).

**Proof.** By Lemma 4.2 (*JAIR* **58**, p. 307), a profile is single-peaked with respect to an axis $B$ iff no vote $v$ and triple $x, y, z \in S$ satisfy $x >_B y >_B z$ together with $x \succ_v y$ and $z \succ_v y$. This condition is symmetric in $x$ and $z$, so it is invariant under reversing $B$; hence we may assume $B = A^*[S]$, i.e., $a >_B b >_B c \iff a < b < c$ in standard integer order on $[n]$.

Check each vote of $\mathcal{P}(\pi)[S]$ for any $a < b < c$ in $S$:
- **$v_1[S]$:** $\mathrm{pos}_{v_1}(a) < \mathrm{pos}_{v_1}(b) < \mathrm{pos}_{v_1}(c)$, so $c \succ_{v_1} b$ never holds. Thus $v_1[S]$ is always single-peaked with respect to $A^*[S]$.
- **$v_2[S]$:** $\mathrm{pos}_{v_2}(c) < \mathrm{pos}_{v_2}(b) < \mathrm{pos}_{v_2}(a)$, so $a \succ_{v_2} b$ never holds. Thus $v_2[S]$ is always single-peaked with respect to $A^*[S]$.
- **$v_3[S]$:** $a \succ_{v_3} b$ and $c \succ_{v_3} b$ hold iff $\pi^{-1}(a) < \pi^{-1}(b)$ and $\pi^{-1}(c) < \pi^{-1}(b)$, i.e., $\pi^{-1}(a) < \pi^{-1}(b) > \pi^{-1}(c)$.
- **$v_4[S]$:** $a \succ_{v_4} b$ and $c \succ_{v_4} b$ hold iff $n+1-\pi^{-1}(a) < n+1-\pi^{-1}(b)$ and $n+1-\pi^{-1}(c) < n+1-\pi^{-1}(b)$, i.e., $\pi^{-1}(a) > \pi^{-1}(b) < \pi^{-1}(c)$.

Write $S = \{a_1 < a_2 < \cdots < a_t\}$ and set $r_\ell = \pi^{-1}(a_\ell)$ for $\ell = 1, \ldots, t$. Since $\pi$ is a bijection, the integers $r_1, \ldots, r_t$ are pairwise distinct. By the four bullets above, $\mathcal{P}(\pi)[S]$ is single-peaked with respect to $A^*[S]$ if and only if there is no triple $1 \le p < q < s \le t$ with either $r_p < r_q > r_s$ or $r_p > r_q < r_s$.

We claim this holds if and only if $(r_1, \ldots, r_t)$ is strictly increasing or strictly decreasing:
- *($\Leftarrow$)* If $r_1 < \cdots < r_t$, then every triple $p < q < s$ has $r_p < r_q < r_s$, excluding both forbidden patterns. Symmetrically, if $r_1 > \cdots > r_t$, every triple has $r_p > r_q > r_s$.
- *($\Rightarrow$)* If $t \le 2$, the sequence $(r_1, \ldots, r_t)$ is automatically monotone. Assume $t \ge 3$ and neither pattern occurs.
  - If $r_1 < r_2$: suppose for contradiction that $(r_\ell)$ is not strictly increasing, and let $s \in \{3, \ldots, t\}$ be the smallest index with $r_{s-1} > r_s$. By minimality of $s$, $r_1 < r_2 < \cdots < r_{s-1}$, so $r_1 < r_{s-1}$ and $r_{s-1} > r_s$, giving the forbidden pattern $r_1 < r_{s-1} > r_s$ on $(1, s-1, s)$, a contradiction.
  - If $r_1 > r_2$: symmetrically, if $(r_\ell)$ is not strictly decreasing, the smallest $s \in \{3, \ldots, t\}$ with $r_{s-1} < r_s$ satisfies $r_1 > r_{s-1} < r_s$, a contradiction.

Finally, the subsequence of $\pi$ formed by $S$ is strictly increasing (resp. strictly decreasing) iff $a_1 < \cdots < a_t$ appear at indices $r_1 < \cdots < r_t$ (resp. $r_1 > \cdots > r_t$): reading positions in ascending order gives $\pi(r_1) < \cdots < \pi(r_t)$ (resp. $\pi(r_t) > \cdots > \pi(r_1)$). $\square$

---

### Lemma 3 (Correctness of $E_{\mathrm{no}}$)

The permutation $\pi_{\mathrm{no}} = (1, 3, 2, 6, 5, 4)$ on $[6]$ is not $2$-coverable, so $E_{\mathrm{no}} = ([6], \mathcal{P}(\pi_{\mathrm{no}}), k = 1)$ is a NO instance of *Candidate Partition Single-Peaked Consistency*.

**Proof.** Suppose for contradiction that $[6] = S_1 \sqcup S_2$ partitions $\pi_{\mathrm{no}}$ into two monotone subsequences. Restrict to the prefix $L = \{1, 3, 2\}$ and suffix $R = \{6, 5, 4\}$ (in order of appearance in $\pi_{\mathrm{no}}$). Every element of $L$ is strictly smaller than every element of $R$ and precedes every element of $R$ in $\pi_{\mathrm{no}}$. Hence:
- Any *decreasing* subsequence intersecting $L$ cannot contain any element of $R$.
- Any *increasing* subsequence intersecting $L$ can contain at most $1$ element of $R$ (because $R$ is strictly decreasing).

Since $L$ forms the non-monotone pattern $(1, 3, 2)$, both $S_1$ and $S_2$ must intersect $L$. Therefore $|S_1 \cap R| + |S_2 \cap R| \le 1 + 1 = 2 < 3 = |R|$, a contradiction. By Lemmas 1 and 2, $E_{\mathrm{no}}$ is a NO instance (both with a shared axis and with independent per-part axes). $\square$

---

### Proof of Correctness of the Reduction

Cases 1–3 are correct by construction and Lemma 3. In Case 4 ($2 \le K \le n - 1$, $k = K - 1$, $C = [n]$, $\mathcal{P} = \mathcal{P}(\pi)$):

- **($\Rightarrow$) $K$-coverable $\implies$ $k$-CP consistent:**
  Suppose $[n]$ partitions into $K$ (nonempty; if some are empty, discard them to obtain $t \le K$ nonempty parts, then since $K \le n - 1 < n$, repeatedly split any part of size $\ge 2$ into two nonempty parts — every subset of a monotone subsequence remains monotone — until we have exactly $K = k + 1$ nonempty parts) sets $C_1, \ldots, C_{k+1}$ whose subsequences in $\pi$ are each monotone. Take the shared axis $A = A^* : 1 > 2 > \cdots > n$. For every $i \in \{1, \ldots, k+1\}$, $A[C_i] = A^*[C_i]$, so by Lemma 2, $\mathcal{P}(\pi)[C_i]$ is single-peaked with respect to $A[C_i]$. Hence $\mathcal{P}(\pi)$ is $k$-candidate partition single-peaked consistent (under both shared-axis and independent-axes semantics, and both nonempty and possibly-empty semantics).

- **($\Leftarrow$) $k$-CP consistent $\implies$ $K$-coverable:**
  Suppose there exist an axis $A$ (or even independent axes $A_1, \ldots, A_{k+1}$ on $C_1, \ldots, C_{k+1}$) and a partition $C_1, \ldots, C_{k+1}$ of $[n]$ such that $\mathcal{P}(\pi)[C_i]$ is single-peaked with respect to $A[C_i]$ (resp. $A_i$) for every $i \in \{1, \ldots, k+1\}$. For every nonempty $C_i$, Lemma 1 forces $A[C_i] \in \{A^*[C_i], \overline{A^*}[C_i]\}$ (resp. $A_i \in \{A^*[C_i], \overline{A^*}[C_i]\}$), and Lemma 2 then implies that the subsequence of $\pi$ formed by $C_i$ is monotone. (If empty parts are permitted and occur, replacing any empty part by splitting a part of size $\ge 2$ yields $K$ nonempty monotone parts since $K < n$.) Hence $\pi$ is $K$-coverable.

Combining $\mathrm{NP}$-membership, polynomial-time constructibility ($O(n)$), and exact equivalence completes the proof. $\square$

---

## Verification Summary (`verify.py`)

Exact zero-float stdlib Python verifier `verify.py` (run with `.venv/bin/python -B -W error -u targets/erdelyi-1211.2627-cand-part-sp/verify.py`):
- **Suite 1 (Definitions & Lemmas):**
  - Verifies Definition 2.1 (p. 300) equals Lemma 4.2 (p. 307) exhaustively on all $4! \times 4! = 576$ vote/axis pairs ($n=4$) and all $5! = 120$ votes on $A^*$ ($n=5$).
  - Verifies Lemma 1 (axis rigidity) exhaustively on all nonempty subsets $S \subseteq [n]$ and all axes for $n \le 4$ (and all $5! = 120$ axes on $S$ of size $3, 4, 5$).
  - Verifies Lemma 2 (monotone characterization) exhaustively on ALL $n!$ permutations and ALL $2^n - 1$ nonempty subsets for $n \in \{1, 2, 3, 4, 5\}$ ($1+6+42+360+3720 = 4129$ checks).
  - Verifies exact equivalence between `k`-CP (brute-forcing ALL $n!$ shared axes and ALL set partitions into $k+1$ nonempty parts, plus independent-axes check and possibly-empty check) and $K$-coverability across all $24$ permutations for $n=4$, $K \in \{2,3\}$ (`bf4=48`), and Lemma 3 on $E_{\mathrm{no}}$ ($\pi_{\mathrm{no}} = (1,3,2,6,5,4)$: ALL $6! = 720$ axes $\times$ ALL $31$ unordered nonempty bipartitions plus empty check = NO; explicit $3$-part certificate = YES), plus $E_{\mathrm{yes},4}$ ($\pi = (3,1,4,2)$: $4$ distinct votes, YES for $k=1$).
- **Suite 2 (End-to-End Reduction):** Tests the full reduction (including Cases 1–4, distinct-votes and $2$-candidate `E_yes` variants, shared/independent axes, nonempty/possibly-empty partitions, and explicit certificates) on $12$ instances spanning $n \in \{3, 4, 6, 9, 10\}$ and $K \in \{1, 2, 3, 4\}$, including the length-$10$ permutation $(1,3,2,6,5,4,10,9,8,7)$ with exact cochromatic number $4$ ($K=3$ NO, $K=4$ YES).
- **Suite 3 (NP Verifier & Large Invariant):** Tests the Proposition 6.22 (p. 330) verifier (accepting valid certificates, rejecting invalid axis / overlap / missing candidate / empty part / $v_3$-valley / $v_4$-valley) and checks $n = 40, K = 7$ reduction invariants ($|C|=40$, $|\mathcal{P}|=4$, $4$ pairwise distinct strict linear orders, $k=6$).
- **Suite 4 (Zero-Float AST Audit):** Parses `verify.py` via `ast` and verifies zero floats, complex numbers, `Decimal`, `Fraction`, `Div`/`FloorDiv`/`Pow`, banned imports, or `eval`/`exec`/`compile`/`__import__`/`round` calls (`AST_BAD: []`).
