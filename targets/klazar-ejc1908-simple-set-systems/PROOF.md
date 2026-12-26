# Proof That $h'_{k,n}/h''_{k,n} \to 1$ and $h'_n/h''_n \to 1$

**Target:** Martin Klazar, *Counting set systems by weight*, *The Electronic Journal of Combinatorics* **12** (2005), #R11 (`doi:10.37236/1908`, `arxiv:math/0404217v1`), Section 3, p. 7:

> By Propositions 2.3 and 2.4, $1/2 \le h'_{k,n}/h''_{k,n} \le 1$ and $1/2 \le h'_n/h''_n \le 1$. Do these ratios go to $1$ as $n \to \infty$?

## 1. Notation and Conventions

Throughout, $\log$ denotes the natural logarithm, $e = 2.71828\dots$ (we use only $2.7 < e < 2.72$), $[m] = \{1, 2, \dots, m\}$, $b_n$ is the $n$-th Bell number (with $b_0 = 1$), $S(n, r)$ is the Stirling number of the second kind (number of set partitions of $[n]$ into $r$ nonempty blocks), and $n^{\underline{w}} = \prod_{j=0}^{w-1} (n - j)$ is the falling factorial (with $n^{\underline{0}} = 1$).

Following Klazar (2005, pp. 2–4), a *set system* $H$ is a finite multiset of nonempty finite subsets (edges) of $\mathbb{N}$, with vertex set $V(H) = \bigcup_{E \in H} E$, degree $\deg_H(v) = \#\{E \in H : v \in E\}$ (counted with multiplicity), and weight $w(H) = \sum_{E \in H} |E| = \sum_{v \in V(H)} \deg_H(v)$. It is *normalized* if $V(H) = [m]$ for some $m$, and *simple* if every edge has multiplicity $1$.

For $k \in \{1, 2, 3, \dots\} \cup \{\infty\}$ and $n \ge 1$:
- $\mathcal{L}_k(n)$ is the set of normalized set systems of weight $n$ with $\max_{v \in V(H)} \deg_H(v) \le k$ (no degree bound if $k = \infty$);
- $\mathcal{M}_k(n) \subseteq \mathcal{L}_k(n)$ is the subset of simple set systems, and $\mathcal{N}_k(n) = \mathcal{L}_k(n) \setminus \mathcal{M}_k(n)$ is the subset of non-simple ones;
- $h''_{k,n} = |\mathcal{L}_k(n)|$ and $h'_{k,n} = |\mathcal{M}_k(n)|$ (writing $h''_{\infty,n} = h''_n$ and $h'_{\infty,n} = h'_n$).

For $n = 0$, put $\mathcal{M}_k(0) = \{\emptyset\}$ (with $V(\emptyset) = \emptyset$, weight $0$), so $h'_{k,0} = 1$. For $n = 1$, $\mathcal{M}_k(1) = \mathcal{L}_k(1) = \{\{\{1\}\}\}$, so $h'_{k,1} = h''_{k,1} = 1$. For every $n \ge 1$, the single-edge system $\{[n]\}$ lies in $\mathcal{M}_k(n)$, so $h'_{k,n} \ge 1$.

Also define $i_{N,k} = [x^N] \bigl(1 - \sum_{j=1}^k x^j / j!\bigr)^{-1}$ for finite $k$, and $i_{N,\infty} = i_N = [x^N] (2 - e^x)^{-1}$, matching Klazar's Section 2.

We cite the following results directly from Klazar (2005):
- **Propositions 2.1 and 2.2 (p. 3):** $\mathcal{L}(n)$ is in bijection with $W(n)/\!\sim$, where $W(n)$ consists of pairs $(Q, P)$ of an interval partition $Q = (I_1 < \dots < I_m)$ of $[n]$ and an orthogonal set partition $P$ of $[n]$. For $H = H(Q, P)$, we have $|V(H)| = m$, $\deg_H(j) = |I_j|$ for all $j \in [m]$, and $|H| = |P|$. The equivalence class of $(Q, P)$ has size at most $|I_1|! \cdots |I_m|!$, with **equality if and only if $H$ is simple**.
- **Proposition 2.4 (p. 4):** $h'_{k,n} \le h''_{k,n} \le 2 h'_{k,n}$ for all $k, n \in \mathbb{N}$.
- **Proposition 2.5 (p. 4):** For $1 \le k \le n$, the number $b_{n,k}$ of $k$-sparse partitions of $[n]$ equals $b_{n-k+1}$.
- **Proposition 2.8 proof (p. 6):** $i_{n,k} b_{n,k} \le h''_{k,n}$ for all $k, n \in \mathbb{N}$.

---

## 2. Main Theorem

**Theorem.** *For every fixed $k \in \mathbb{N}$,*
$$\lim_{n \to \infty} \frac{h'_{k,n}}{h''_{k,n}} = 1,$$
*and likewise*
$$\lim_{n \to \infty} \frac{h'_n}{h''_n} = 1.$$
*More precisely, $h'_{1,n}/h''_{1,n} = 1$ for all $n \ge 1$, and for every $k \in \{2, 3, \dots\} \cup \{\infty\}$ there exists a constant $B_k > 0$ such that for all sufficiently large $n$,*
$$1 - \frac{B_k (\log n)^2}{n} \le \frac{h'_{k,n}}{h''_{k,n}} \le 1.$$

(In Cameron–Prellberg–Stark's incidence-matrix notation, $h'_n = F_{0011}(n)$ and $h''_n = F_{0111}(n)$, so in particular $\lim_{n\to\infty} F_{0011}(n)/F_{0111}(n) = 1$.)

---

## 3. Elementary Inequalities

**Lemma 1.**
1. *For all integers $m \ge 0$, $b_m \le m!$.*
2. *For all integers $m \ge 1$, $b_m \le m \, b_{m-1}$. Consequently, $b_{m-r} \ge m^{-r} b_m$ for all integers $m \ge r \ge 0$.*
3. *For all integers $N \ge 100$ and $M = \lfloor N / (50 \log N) \rfloor$,*
   $$\sum_{r=1}^{M} S(N, r) \le 2 N \cdot 8^{-N} \, b_N.$$
4. *For all integers $n \ge 1$ and $0 \le w \le n$,*
   $$n^{\underline{w}} \ge \left(\frac{n}{e}\right)^w.$$

*Proof.*
1. For $m = 0$, $b_0 = 1 = 0!$. For $m \ge 1$, map each set partition $P$ of $[m]$ to the permutation in $\mathcal{S}_m$ whose disjoint cycles are the blocks of $P$, each written in increasing order. The underlying sets of the cycles uniquely recover $P$, so this map is injective and $b_m \le m!$.
2. Deleting the element $m$ from a set partition $P$ of $[m]$ yields a set partition $P'$ of $[m-1]$ with $|P'| \le m - 1$ blocks. Given $P'$, the element $m$ either formed a singleton block $\{m\}$ or belonged to one of the $|P'|$ blocks of $P'$, giving at most $|P'| + 1 \le m$ preimages. Thus $b_m \le m \, b_{m-1}$. Iterating $r$ times gives $b_m \le m(m-1)\cdots(m-r+1) b_{m-r} \le m^r b_{m-r}$.
3. Note that $e^4 < (2.72)^4 = 54.73632256 < 100 < 143.48907 = (2.7)^5 < e^5$, so $4 < \log 100 < 5$. The function $x \mapsto x / \log x$ has derivative $(\log x - 1)/(\log x)^2 > 0$ on $(e, \infty)$, so for all $N \ge 100$,
   $$\frac{N}{\log N} \ge \frac{100}{\log 100} > \frac{100}{5} = 20.$$
   Put $d = \lfloor N / \log N \rfloor$. Then $d \ge 20$, $d > \frac{N}{\log N} - 1 > \frac{N}{2\log N}$, and $\frac{N}{d} \ge \log N$. A function $f : [N] \to [d]$ fails to be surjective only if it omits some element of $[d]$; by the union bound and $1 - t \le e^{-t}$, the number of surjections $[N] \to [d]$ is at least
   $$d^N - d(d - 1)^N = d^N \left(1 - d\left(1 - \frac{1}{d}\right)^N\right) \ge d^N \left(1 - d \, e^{-N/d}\right) \ge d^N \left(1 - \frac{d}{N}\right).$$
   Since $d/N \le 1/\log N < 1/4 < 1/2$, this is at least $\frac{1}{2} d^N$. Every partition of $[N]$ into $d$ blocks gives exactly $d!$ surjections, so
   $$b_N \ge S(N, d) \ge \frac{d^N}{2 \, d!} \ge \frac{d^N}{2 \, d^d}.$$
   Since $d \le N / \log N < N$, we have $\log d < \log N$ and therefore $d \log d < \frac{N}{\log N} \log N = N$, i.e., $d^d < e^N$. Combined with $d > N/(2\log N)$, this yields
   $$b_N > \frac{1}{2}\left(\frac{d}{e}\right)^N > \frac{1}{2}\left(\frac{N}{2e \log N}\right)^N.$$
   On the other hand, for every $1 \le r \le M$, each partition of $[N]$ into $r$ blocks yields $r! \ge 1$ surjections $[N] \to [r]$, so $S(N, r) \le r^N / r! \le r^N \le M^N$. If $M = 0$ the claimed inequality is trivial. Otherwise $1 \le M \le N/(50\log N) < N$, so
   $$\sum_{r=1}^{M} S(N, r) \le M \cdot M^N \le N \left(\frac{N}{50 \log N}\right)^N < 2N \left(\frac{2e}{50}\right)^N b_N < 2N \cdot 8^{-N} b_N,$$
   since $e < 2.72 < 3.125 = 25/8$, hence $2e/50 = e/25 < 1/8$.
4. Define $f(w) = e^w n^{\underline{w}} / n^w$ for $w \in \{0, 1, \dots, n\}$. Then $f(0) = 1$, and $f(n) = e^n n! / n^n > 1$ because $e^n = \sum_{j=0}^{\infty} n^j / j! > n^n / n!$. For $0 \le w < n$, the consecutive ratio $f(w+1)/f(w) = e(n - w)/n$ is strictly decreasing in $w$. Letting $w^* \in \{0, \dots, n\}$ be the smallest index with $e(n - w^*)/n < 1$ (or $w^* = n$ if no such index exists), $f$ is nondecreasing on $\{0, \dots, w^*\}$ and nonincreasing on $\{w^*, \dots, n\}$. Hence $\min_{0 \le w \le n} f(w) = \min\{f(0), f(n)\} = 1$, giving $n^{\underline{w}} \ge (n/e)^w$. $\square$

---

## 4. Growth Lower Bound for $h'_{k,n}$

**Lemma 2.** *For every $k \in \{2, 3, \dots\} \cup \{\infty\}$, there exists a constant $C = C(k) \ge 1$ such that for all integers $n \ge 2$,*
$$h'_{k,n} \ge \frac{n}{C \log n} \, h'_{k,n-1}.$$

*Proof.* Set $K = k$ if $k < \infty$, and $K = 4$ if $k = \infty$. For $N \ge 100$, call a simple normalized set system $H \in \mathcal{M}_k(N)$ *good* if:
- (a) $|V(H)| \ge N / K$, and
- (b) $|H| \ge N / (50 \log N)$.

We show that for all sufficiently large $N$ (depending on $k$), at most $\frac{1}{4} h'_{k,N}$ elements of $\mathcal{M}_k(N)$ fail (a) and at most $\frac{1}{4} h'_{k,N}$ fail (b), so at least $\frac{1}{2} h'_{k,N}$ are good.

*Note on $i_{N,2}$ and $h'_N$ (used for $k = \infty$).* We have $i_{N,2} = [x^N](1 - x - x^2/2)^{-1}$. Factoring $1 - x - x^2/2 = (1 - \rho_+ x)(1 - \rho_- x)$ with $\rho_{\pm} = \frac{1 \pm \sqrt{3}}{2}$ gives the closed form (easily verified by initial values $i_{0,2} = i_{1,2} = 1$ and recurrence $i_{N,2} = i_{N-1,2} + \frac{1}{2} i_{N-2,2}$):
$$i_{N,2} = \frac{1}{\sqrt{3}}\left(\rho_+^{N+1} - \rho_-^{N+1}\right).$$
Since $\rho_+ > 4/3$ (as $3\sqrt{3} > 5 \iff 27 > 25$) and $|\rho_-| = (\sqrt{3} - 1)/2 < 1/2$ (as $\sqrt{3} < 2$), for every $N \ge 1$ we have $\left(\frac{1}{2}\right)^{N+1} = \frac{1}{2}\left(\frac{3}{8}\right)^N \left(\frac{4}{3}\right)^N \le \frac{3}{16}\left(\frac{4}{3}\right)^N$, so
$$i_{N,2} \ge \frac{1}{\sqrt{3}}\left(\frac{4}{3} - \frac{3}{16}\right)\left(\frac{4}{3}\right)^N = \frac{55}{48\sqrt{3}}\left(\frac{4}{3}\right)^N > \frac{1}{2}\left(\frac{4}{3}\right)^N$$
(since $110^2 = 12100 > 6912 = 48^2 \cdot 3$). By Propositions 2.4, 2.5, and 2.8 and Lemma 1(2), for all $N \ge 2$,
$$h'_N \ge h'_{2,N} \ge \frac{1}{2} h''_{2,N} \ge \frac{1}{2} i_{N,2} b_{N,2} = \frac{1}{2} i_{N,2} b_{N-1} \ge \frac{1}{2N} i_{N,2} b_N \ge \frac{1}{4N}\left(\frac{4}{3}\right)^N b_N. \tag{1}$$

*Bounding failures of (a).* If $k < \infty$, then $N = \sum_{v \in V(H)} \deg_H(v) \le k |V(H)|$, so every $H \in \mathcal{M}_k(N)$ satisfies (a). If $k = \infty$ ($K = 4$), by Propositions 2.1 and 2.2 each simple $H \in \mathcal{M}(N)$ with $m = |V(H)|$ corresponds to an equivalence class of exactly $a_1! \cdots a_m!$ orthogonal pairs $(Q, P) \in W(N)$ where $Q = (I_1 < \dots < I_m)$ has lengths $a_j = |I_j| \ge 1$ summing to $N$. Dropping orthogonality gives at most $b_N$ partitions $P$ per $Q$, hence
$$\#\{H \in \mathcal{M}(N) : |V(H)| < N/4\} \le b_N \sum_{1 \le m < N/4} \sum_{\substack{a_1+\dots+a_m = N \\ a_j \ge 1}} \frac{1}{a_1! \cdots a_m!}.$$
With $r = 1/4$, every term with $m < N/4$ satisfies $1 < r^{m - N/4}$, so the double sum is at most
$$r^{-N/4} [x^N] \sum_{m=0}^{\infty} r^m (e^x - 1)^m = 4^{N/4} [x^N] \frac{1}{1 - \frac{1}{4}(e^x - 1)}.$$
All Taylor coefficients of $\bigl(1 - \frac{1}{4}(e^x - 1)\bigr)^{-1}$ are nonnegative. At $x = 3/2$, since $e^3 < (2.72)^3 = 20.123648 < 20.25 = (9/2)^2$, we have $e^{3/2} < 9/2$ and thus $\frac{1}{4}(e^{3/2} - 1) < \frac{7}{8} < 1$. Therefore
$$[x^N] \frac{1}{1 - \frac{1}{4}(e^x - 1)} \le \frac{(3/2)^{-N}}{1 - 7/8} = 8 \left(\frac{2}{3}\right)^N.$$
Since $4^{1/4} \cdot \frac{2}{3} = \frac{2\sqrt{2}}{3} < 1$ (as $8 < 9$), we get $\#\{H \in \mathcal{M}(N) : |V(H)| < N/4\} \le 8 b_N$. Combining with (1), the fraction of $H \in \mathcal{M}(N)$ failing (a) is at most $32 N (3/4)^N \to 0$.

*Bounding failures of (b).* By Propositions 2.1 and 2.2 again, every simple $H \in \mathcal{M}_k(N)$ with $|H| = r$ corresponds to an equivalence class of exactly $a_1! \cdots a_m!$ pairs $(Q, P)$ with $|P| = r$ and all $|I_j| \le k$. Dropping orthogonality gives at most $S(N, r)$ partitions $P$ per $Q$, so by Lemma 1(3), with $M = \lfloor N/(50\log N) \rfloor$,
$$\#\{H \in \mathcal{M}_k(N) : |H| < N/(50\log N)\} \le i_{N,k} \sum_{r=1}^{M} S(N, r) \le 2 N \cdot 8^{-N} \, i_{N,k} b_N.$$
- If $k < \infty$: for $N \ge \max(100, k)$, Propositions 2.4, 2.5, and 2.8 and Lemma 1(2) yield $h'_{k,N} \ge \frac{1}{2} h''_{k,N} \ge \frac{1}{2} i_{N,k} b_{N-k+1} \ge \frac{1}{2N^{k-1}} i_{N,k} b_N$. Thus the fraction failing (b) is at most $4 N^k \cdot 8^{-N} \to 0$.
- If $k = \infty$: since $e^2 < (2.72)^2 = 7.3984 < 8 = 2^3$, we have $e^{2/3} < 2$. Evaluating $(2 - e^x)^{-1} = \sum_{m=0}^{\infty} (e^x - 1)^m$ (which has nonnegative coefficients) at $x = 2/3$ yields $i_N \le C_0 (3/2)^N$, where $C_0 = (2 - e^{2/3})^{-1} > 0$. Combining with (1), the fraction failing (b) is at most
  $$\frac{2N \cdot 8^{-N} C_0 (3/2)^N b_N}{\frac{1}{4N} (4/3)^N b_N} = 8 C_0 N^2 \left(\frac{9}{64}\right)^N \longrightarrow 0.$$

Hence there exists $N_0 = N_0(k) \ge 100$ such that for every $N \ge N_0$, at least $\frac{1}{2} h'_{k,N}$ elements of $\mathcal{M}_k(N)$ are good.

*Double counting.* Let $n \ge N_0 + 1$, so $N = n - 1 \ge N_0 \ge 100$. For each triple $(H, E, v)$ where $H \in \mathcal{M}_k(n-1)$ is good, $E \in H$, and $v \in [|V(H)| + 1]$, define $\Phi(H, E, v) = H'$ by incrementing every vertex label $x \in V(H)$ with $x \ge v$ to $x + 1$ (leaving $x < v$ unchanged), adding $v$ to the shifted copy of $E$, and leaving all other shifted edges unchanged.
- Then $V(H') = [|V(H)| + 1]$ (normalized), $w(H') = w(H) + 1 = n$, $\deg_{H'}(v) = 1 \le k$, and every other vertex keeps its degree in $H$ (so $\le k$).
- $H'$ is simple: the unique edge of $H'$ containing $v$ differs from all other edges (none of which contains $v$), and the remaining edges are images of the distinct edges $H \setminus \{E\}$ under an injective relabeling.
- Thus $H' \in \mathcal{M}_k(n)$.
- For any fixed $H' \in \mathcal{M}_k(n)$, knowing $v \in V(H')$ (at most $|V(H')| \le n$ choices) uniquely determines the entire triple $(H, E, v)$: since $\deg_{H'}(v) = 1$, there is a unique edge $F \in H'$ containing $v$; deleting $v$ from $F$ and decrementing every label $> v$ by $1$ recovers $E$ and $H$. Therefore $|\Phi^{-1}(H')| \le n$.

Since each good $H \in \mathcal{M}_k(n-1)$ has $|H| \ge \frac{n-1}{50\log(n-1)}$ and $|V(H)| + 1 > \frac{n-1}{K}$, double counting gives
$$n \, h'_{k,n} \ge \frac{1}{2} h'_{k,n-1} \cdot \frac{n-1}{50\log(n-1)} \cdot \frac{n-1}{K}.$$
For $n \ge 101$, we have $(n-1)^2/n = n - 2 + 1/n > n/2$ and $0 < \log(n-1) < \log n$, so
$$h'_{k,n} \ge \frac{n}{200 K \log n} \, h'_{k,n-1}.$$
Because $h'_{k,n} \ge 1$ for all $n \ge 1$, setting
$$C = C(k) := \max\left(\{1, \, 200 K\} \cup \left\{\frac{n \, h'_{k,n-1}}{h'_{k,n} \log n} : 2 \le n \le N_0\right\}\right)$$
establishes the inequality for all $n \ge 2$. $\square$

**Corollary.** *With $C = C(k) \ge 200K \ge 400$ from Lemma 2, for all integers $n \ge 2$ and all $1 \le w_1 \le n$,*
$$\frac{h'_{k,n-w_1}}{h'_{k,n}} \le \left(\frac{e C \log n}{n}\right)^{w_1}.$$

*Proof.* Since $C \ge 400$ and $n \ge 2$, we have $C \log n \ge 400 \log 2 > 200 > 1$ (as $2^2 = 4 > e$, so $\log 2 > 1/2$). For $1 \le w_1 \le n - 1$, iterating Lemma 2 and applying Lemma 1(4) gives
$$\frac{h'_{k,n-w_1}}{h'_{k,n}} = \prod_{j=0}^{w_1 - 1} \frac{h'_{k,n-j-1}}{h'_{k,n-j}} \le \prod_{j=0}^{w_1 - 1} \frac{C \log(n-j)}{n-j} \le \frac{(C \log n)^{w_1}}{n^{\underline{w_1}}} \le \left(\frac{e C \log n}{n}\right)^{w_1}.$$
For $w_1 = n$, since $h'_{k,0} = h'_{k,1} = 1$, $n^{\underline{n-1}} = n!$, and $n! > (n/e)^n$ (as $e^n > n^n/n!$), iterating Lemma 2 $n - 1$ times gives
$$\frac{h'_{k,0}}{h'_{k,n}} = \frac{h'_{k,1}}{h'_{k,n}} \le \frac{(C \log n)^{n-1}}{n^{\underline{n-1}}} = \frac{(C \log n)^{n-1}}{n!} < \frac{(C \log n)^{n-1}}{(n/e)^n} = \frac{1}{C \log n}\left(\frac{e C \log n}{n}\right)^n < \left(\frac{e C \log n}{n}\right)^n,$$
since $C \log n > 1$. $\square$

---

## 5. Proof of the Main Theorem

For $k = 1$, every vertex of $H \in \mathcal{L}_1(n)$ has degree $1$, so the edges of $H$ are pairwise disjoint nonempty sets; hence no edge can repeat, $\mathcal{N}_1(n) = \emptyset$, and $h'_{1,n}/h''_{1,n} = 1$ for all $n \ge 1$.

Now fix $k \in \{2, 3, \dots\} \cup \{\infty\}$, and let $C = C(k) \ge 1$ be the constant from Lemma 2. Since $h'_{k,n} \le h''_{k,n}$, it suffices to bound $h''_{k,n} - h'_{k,n} = |\mathcal{N}_k(n)|$ relative to $h'_{k,n}$.

For each non-simple normalized set system $H \in \mathcal{N}_k(n)$, decompose $H$ uniquely as a multiset disjoint union $H = H_0 \sqcup R$, where $R$ consists of all copies of every edge having multiplicity at least $2$ in $H$, and $H_0$ consists of all edges of multiplicity $1$ in $H$. Since $H$ is non-simple, $R$ is nonempty and every edge in $R$ appears at least twice, so $w_1 := w(R) \in \{2, \dots, n\}$. Removing edges preserves the degree bound, so $H_0$ is simple of weight $n - w_1$ with maximum degree at most $k$. Define:
- $m := |V(H)| \le n$, $S := V(R) \subseteq [m]$, $u := |S| \ge 1$, and $T := V(R) \setminus V(H_0) \subseteq S$;
- $\bar{H}_0 \in \mathcal{M}_k(n - w_1)$, the normalization of $H_0$ (with $\bar{H}_0 = \emptyset$ and $|V(\bar{H}_0)| = 0$ if $w_1 = n$);
- $\tilde{R}$, the normalized simple set system on $[u]$ obtained by retaining exactly one copy of each distinct edge of $R$ and applying the unique increasing bijection $S \to [u]$, with weight $\tilde{w} := w(\tilde{R})$ and $q := |\tilde{R}|$ edges $E_1, \dots, E_q$ (ordered lexicographically);
- $\mathbf{m} = (m_1, \dots, m_q) \in \mathbb{Z}_{\ge 2}^q$, the multiplicities in $R$ of the images of $E_1, \dots, E_q$.

Because every vertex of $[u]$ belongs to at least one edge of $\tilde{R}$, we have $u \le \tilde{w}$; because every $m_t \ge 2$, we have $2\tilde{w} = 2\sum_{t=1}^q |E_t| \le \sum_{t=1}^q m_t |E_t| = w_1$. Thus $1 \le u \le \tilde{w} \le \lfloor w_1 / 2 \rfloor$.

**Injectivity.** The map $H \mapsto (\bar{H}_0, S, T, \tilde{R}, \mathbf{m})$ is injective. Indeed, $V(H_0)$ and $T$ are disjoint with union $[m] = V(H_0) \cup V(R)$, so $m = |V(\bar{H}_0)| + |T|$ and $V(H_0) = [m] \setminus T$. Applying the unique increasing bijection $[|V(\bar{H}_0)|] \to V(H_0)$ to $\bar{H}_0$ recovers $H_0$ (or $\emptyset$ if $w_1 = n$), and applying the unique increasing bijection $[u] \to S$ to the edges of $\tilde{R}$ with multiplicities $\mathbf{m}$ recovers $R$, uniquely reconstructing $H = H_0 \sqcup R$.

**Counting upper bound.** For fixed integers $w_1, \tilde{w}, u$ with $2 \le w_1 \le n$ and $1 \le u \le \tilde{w} \le \lfloor w_1 / 2 \rfloor$:
1. The number of choices for $\bar{H}_0 \in \mathcal{M}_k(n - w_1)$ is $h'_{k, n - w_1}$.
2. Since $T \subseteq S \subseteq [n]$ with $|S| = u$, the number of choices for $(S, T)$ is at most
   $$\binom{n}{u} 2^u \le \frac{(2n)^u}{u!} \le \left(\frac{2en}{u}\right)^u,$$
   using $u! > (u/e)^u$ (from $e^u > u^u/u!$).
3. Each $\tilde{R}$ is a simple normalized set system on $[u]$ of weight $\tilde{w}$. By Propositions 2.1 and 2.2, $\tilde{R}$ corresponds to an equivalence class of exactly $a_1! \cdots a_u!$ orthogonal pairs $(Q, P) \in W(\tilde{w})$, where $Q = (I_1 < \dots < I_u)$ has lengths $a_j = |I_j| \ge 1$ summing to $\tilde{w}$. Dropping orthogonality gives at most $b_{\tilde{w}}$ partitions $P$ per $Q$, so by the multinomial theorem and Lemma 1(1),
   $$\#\{\tilde{R}\} \le \sum_{\substack{a_1+\dots+a_u = \tilde{w} \\ a_j \ge 1}} \frac{b_{\tilde{w}}}{a_1! \cdots a_u!} \le \frac{b_{\tilde{w}}}{\tilde{w}!} \sum_{\substack{a_1+\dots+a_u = \tilde{w} \\ a_j \ge 0}} \frac{\tilde{w}!}{a_1! \cdots a_u!} = \frac{b_{\tilde{w}}}{\tilde{w}!} \, u^{\tilde{w}} \le u^{\tilde{w}}.$$
4. Given $\tilde{R}$ (with $q$ nonempty edges $E_1, \dots, E_q$ of total weight $\tilde{w}$, so $q \le \tilde{w}$), write $r_t = m_t - 2 \in \mathbb{Z}_{\ge 0}$. Then $\sum_{t=1}^q r_t \le \sum_{t=1}^q r_t |E_t| = w_1 - 2\tilde{w}$. Introducing a slack variable $r_0 \ge 0$ to bring the sum to $w_1 - 2\tilde{w}$, the number of tuples $\mathbf{m}$ is at most
   $$\binom{w_1 - 2\tilde{w} + q}{q} \le 2^{w_1 - 2\tilde{w} + q} \le 2^{w_1 - \tilde{w}} \le 2^{w_1}.$$

Multiplying (1)–(4), summing over all valid $(w_1, \tilde{w}, u)$, dividing by $h'_{k,n}$, and applying the Corollary with $A_n := 2e C \log n$ gives (for all $n \ge 2$):
$$\frac{h''_{k,n} - h'_{k,n}}{h'_{k,n}} \le \sum_{w_1 = 2}^{n} \sum_{\tilde{w} = 1}^{\lfloor w_1 / 2 \rfloor} \sum_{u = 1}^{\tilde{w}} \left(\frac{2en}{u}\right)^u u^{\tilde{w}} \left(\frac{A_n}{n}\right)^{w_1} = \sum_{w_1 = 2}^{n} \sum_{\tilde{w} = 1}^{\lfloor w_1 / 2 \rfloor} \sum_{u = 1}^{\tilde{w}} (2e)^u \left(\frac{u}{n}\right)^{\tilde{w} - u} \frac{A_n^{w_1}}{n^{w_1 - \tilde{w}}}.$$

In every summand, $1 \le u \le \tilde{w} \le w_1 / 2 \le n / 2$, so:
- $(2e)^u \le (2e)^{w_1/2}$;
- $(u/n)^{\tilde{w} - u} \le (1/2)^{\tilde{w} - u} \le 1$;
- $n^{-(w_1 - \tilde{w})} \le n^{-w_1/2}$ (since $w_1 - \tilde{w} \ge w_1/2$);
- the number of pairs $(\tilde{w}, u)$ is at most $\lfloor w_1/2 \rfloor^2 \le w_1^2 \le 4^{w_1}$ (since $w_1 \le 2^{w_1}$ for all $w_1 \ge 1$).

Setting $\beta_n := 4\sqrt{2e} \, A_n / \sqrt{n} = 8 e \sqrt{2e} \, C \log n / \sqrt{n}$, we obtain
$$0 \le \frac{h''_{k,n} - h'_{k,n}}{h'_{k,n}} \le \sum_{w_1 = 2}^{n} \beta_n^{w_1}.$$
Since $\beta_n \to 0$ as $n \to \infty$, for all sufficiently large $n$ we have $\beta_n \le 1/2$, whence
$$0 \le \frac{h''_{k,n} - h'_{k,n}}{h'_{k,n}} \le \frac{\beta_n^2}{1 - \beta_n} \le 2 \beta_n^2 = \frac{256 e^3 C^2 (\log n)^2}{n}.$$
Putting $B_k := 256 e^3 C(k)^2$ and using $(1 + t)^{-1} \ge 1 - t$ for all $t \ge 0$ (since $(1 - t)(1 + t) = 1 - t^2 \le 1$), we conclude that for all sufficiently large $n$,
$$1 - \frac{B_k (\log n)^2}{n} \le \frac{1}{1 + B_k (\log n)^2 / n} \le \frac{h'_{k,n}}{h''_{k,n}} \le 1.$$
Therefore $\lim_{n \to \infty} h'_{k,n}/h''_{k,n} = 1$ for every fixed $k \in \mathbb{N}$ and $\lim_{n \to \infty} h'_n/h''_n = 1$. $\square$

---

## Scope and Non-Claims

- This proof settles only the second question at the end of Section 3 of Klazar (2005, p. 7), namely that $h'_{k,n}/h''_{k,n} \to 1$ for every fixed $k \in \mathbb{N}$ and $h'_n/h''_n \to 1$ as $n \to \infty$, with explicit rate $1 - O_k((\log n)^2/n)$.
- It does not determine the exact asymptotics of $h''_{k,n}$ or $h''_n$ (Klazar's first question), does not optimize $B_k$, and does not establish uniformity in $k$.
- This proof has not been externally peer-reviewed and has not been formalized in Lean 4.
