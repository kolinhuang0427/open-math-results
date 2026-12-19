# Exact State Complexity of Unambiguous Operations on Unary UFAs

**Primary-source statement** (G. Jirásková and A. Okhotin, *"State Complexity of Unambiguous Operations on Deterministic Finite Automata"*, `hal-01905641v1`, 26 Oct 2018, Table 2 lines `740–794` and Section 6 lines `807–810`):

Let $\Sigma = \{a\}$, and let an NFA/UFA be defined as in `hal-01905641v1` lines `140–143`: a quintuple $A = (\{a\}, Q, Q_0, \delta, F)$ with $Q_0 \subseteq Q$ and $\delta : Q \times \{a\} \to 2^Q$ (possibly incomplete, no $\varepsilon$-transitions), having at most one accepting computation on each word $a^x$. Let $\mathrm{usc}_1(L)$ denote the minimum number of states in a unary UFA recognizing $L$. Table 2 lists the trivial upper bounds $\le m + n$ for disjoint union ($\sqcup$), $\le m + n$ for unambiguous concatenation ($\mathrm{unamb}\cdot$), and $\le n + 1$ for unambiguous Kleene star ($\mathrm{unamb}^*$), noting that for unary UFAs only these obvious upper bounds were known.

---

## Theorem

Let $K, L \subseteq \{a\}^*$ be unary regular languages with $\mathrm{usc}_1(K) = m \ge 1$ and $\mathrm{usc}_1(L) = n \ge 1$.

1. **Disjoint union:** If $K \cap L = \emptyset$, then $\mathrm{usc}_1(K \sqcup L) \le m + n$ for $\max(m, n) \ge 2$ and $\mathrm{usc}_1(K \sqcup L) \le 1$ for $m = n = 1$. Both bounds are **tight** (for all $m, n \ge 1$ with $\max(m, n) \ge 2$, realized by $K_m = \{a^{m-1}\}$ and $L_n = \{a^j : j \equiv m \pmod n\}$).
2. **Unambiguous concatenation:** If $KL$ is unambiguous, then $\mathrm{usc}_1(KL) \le m + n - 1$, and this bound is **tight for all $m, n \ge 1$** (realized by $K_m = \{a^{m-1}\}$ and $L_n = \{a^{n-1}\}$), strictly improving Table 2's $\le m + n$ by $1$.
3. **Unambiguous Kleene star:** If $L^*$ is unambiguous, then $\mathrm{usc}_1(L^*) \le n - 1$ for all $n \ge 2$ and $\mathrm{usc}_1(L^*) = 1$ for $n = 1$. Both bounds are **tight** (for all $n \ge 2$, realized by $L_n = \{a^{n-1}\}$), strictly improving Table 2's $\le n + 1$ by $2$.

*(Note: In Parts 1–3, the witness languages are even accepted by incomplete unary DFAs of sizes $m$ and $n$.)*

---

## 1. Preliminaries: Unary UFA Chrobak Normal Form

We use the classic normal form theorem (Jiang, McDowell, and Ravikumar, 1991; Okhotin, *"Unambiguous finite automata over a unary alphabet"*, *Inf. Comput.* 212 (2012), pp. 15–36):

> **Fact (Size-preserving Chrobak normal form for unary UFAs).** *Every $n$-state unary UFA $A$ can be transformed into an equivalent unary UFA $A'$ with at most $n$ states consisting of a simple directed path (the **tail**) of $t \ge 0$ states $p_0 \xrightarrow{a} p_1 \xrightarrow{a} \dots \xrightarrow{a} p_{t-1}$, followed by transitions from $p_{t-1}$ (or, if $t = 0$, initial states in $Q_0$) into the entry state $q_{i,0}$ of each of $r \ge 0$ pairwise disjoint directed cycles $C_1, \dots, C_r$ of lengths $c_1, \dots, c_r \ge 1$, such that $t + \sum_{i=1}^r c_i \le n$ and no integer $x \ge t$ is accepted by two distinct cycles (equivalently, the periodic residue classes accepted by $C_1, \dots, C_r$ are pairwise disjoint).*

We record one immediate consequence:

**Lemma 1 (Finite unary UFA bound).** *If $L \subseteq \{a\}^*$ is finite and accepted by an $m$-state unary UFA, then $L \subseteq \{a^0, \dots, a^{m-1}\}$.*

*Proof.* If $a^d \in L$ with $d \ge m$, an accepting computation on $a^d$ visits $d + 1 > m$ states, so by pigeonhole it repeats some state $q$, yielding a nonempty cycle $q \xrightarrow{a^c} q$ ($c \ge 1$). Pumping that cycle gives $a^{d + sc} \in L$ for all $s \ge 0$, contradicting finiteness. $\square$

Also note that for a single word $L = \{a^{k-1}\}$ ($k \ge 1$), the $k$-state chain $0 \xrightarrow{a} \dots \xrightarrow{a} k - 1$ ($Q_0 = \{0\}, F = \{k-1\}$) accepts $L$, while Lemma 1 forbids any $(k-1)$-state UFA from accepting $a^{k-1}$; hence $\mathrm{usc}_1(\{a^{k-1}\}) = k$.

---

## 2. Disjoint Union ($m + n$)

The upper bound $\mathrm{usc}_1(K \sqcup L) \le m + n$ is immediate from the disjoint union of the two UFAs (with $Q_0 = Q_{0,K} \cup Q_{0,L}$). (Previously, Czerwiński et al., *FSTTCS 2023* / `arXiv:2302.06435v3` Proposition 11(e), obtained a weaker $2n - 4$ lower bound for disjoint union of two $n$-state unary UFAs.) If $m = n = 1$, every nonempty $(\le 1)$-state unary UFA has $Q_0 = F = \{0\}$ and thus accepts $\varepsilon$, so two disjoint $1$-state UFA languages cannot both be nonempty; hence $\mathrm{usc}_1(K \sqcup L) \le 1$.

Now let $m, n \ge 1$ with $\max(m, n) \ge 2$. By symmetry, assume $n \ge 2$. Define:
- $K_m := \{a^{m-1}\}$, so $\mathrm{usc}_1(K_m) = m$.
- $L_n := \{a^j : j \ge 0,\ j \equiv m \pmod n\}$, accepted by an $n$-state cycle with $Q_0 = \{0\}$ and $F = \{m \bmod n\}$. Note $\mathrm{usc}_1(L_n) = n$, since the $n \times n$ Hankel matrix $H_{i, j} = \mathbf{1}[a^{i+j} \in L_n]$ ($0 \le i, j \le n - 1$) is a permutation matrix (for each $i$, there is a unique $j \in \{0,\dots,n-1\}$ with $i + j \equiv m \pmod n$), hence has $\mathbb{Q}$-rank $n$.

Because $n \ge 2$, we have $m - 1 \not\equiv m \pmod n$, so $K_m \cap L_n = \emptyset$.

Let $M$ be any unary UFA in Chrobak normal form accepting $K_m \sqcup L_n$, with tail length $t$ and disjoint cycles $C_1, \dots, C_r$ of lengths $c_1, \dots, c_r$.
1. **Tail bound $t \ge m$:** Since $a^{m-1} \in K_m \sqcup L_n$, suppose for contradiction that $t \le m - 1$. Then $a^{m-1}$ is accepted by some cycle $C_i$ of length $c_i \ge 1$, so $a^{m - 1 + n c_i} \in K_m \sqcup L_n$ as well. However, $m - 1 + n c_i > m - 1$ (so $\notin K_m$) and $m - 1 + n c_i \equiv m - 1 \not\equiv m \pmod n$ (so $\notin L_n$), contradiction! Hence $t \ge m$.
2. **Cycle bound $\sum_{i=1}^r c_i \ge n$:** For $x \ge t$, $a^x \in K_m \sqcup L_n \iff x \equiv m \pmod n$. Since this set is infinite, some cycle $C_i$ contains an accepting state, say accepting $a^x$ ($x \ge t$). Then $C_i$ also accepts $a^{x + c_i}$, so both $x$ and $x + c_i$ are congruent to $m \pmod n$, whence $n \mid c_i$ and thus $c_i \ge n$. Therefore $\sum_{i=1}^r c_i \ge c_i \ge n$.

Combining (1) and (2), $M$ has $t + \sum_{i=1}^r c_i \ge m + n$ states. By the Fact, $\mathrm{usc}_1(K_m \sqcup L_n) \ge m + n$, hence $\mathrm{usc}_1(K_m \sqcup L_n) = m + n$. $\square$

---

## 3. Unambiguous Concatenation ($m + n - 1$)

**Tightness (lower bound):** For any $m, n \ge 1$, take $K_m := \{a^{m-1}\}$ ($\mathrm{usc}_1(K_m) = m$) and $L_n := \{a^{n-1}\}$ ($\mathrm{usc}_1(L_n) = n$). Then $K_m L_n = \{a^{m+n-2}\}$ is trivially unambiguous, and $\mathrm{usc}_1(\{a^{m+n-2}\}) = m + n - 1$ by Lemma 1.

**Upper bound ($\mathrm{usc}_1(KL) \le m + n - 1$):** If $K = \emptyset$ or $L = \emptyset$, then $KL = \emptyset$ has $\mathrm{usc}_1(KL) = 1 \le m + n - 1$ (under the nonempty-$Q$ convention of `hal-01905641v1`, line 116). Assume $K, L$ are nonempty.

*Claim:* At least one of $K, L$ is finite.
*Proof of Claim:* Suppose both $K$ and $L$ are infinite. Since both are regular unary languages, by Chrobak normal form $K$ contains an arithmetic progression $\{a^{u_0 + sp} : s \ge 0\}$ ($p \ge 1$) and $L$ contains $\{a^{v_0 + sq} : s \ge 0\}$ ($q \ge 1$). Then $a^{u_0 + v_0 + pq} = a^{u_0 + pq} \cdot a^{v_0} = a^{u_0} \cdot a^{v_0 + pq}$ has two distinct factorizations in $KL$ (as $pq \ge 1$), contradicting unambiguity of $KL$. $\square$

By commutativity of concatenation on unary languages ($KL = LK$), assume without loss of generality that $K$ is finite. By Lemma 1, $K \subseteq \{a^0, \dots, a^{m-1}\}$; let $d := \max\{k : a^k \in K\} \le m - 1$.

- **Case 1: $L$ is also finite.** By Lemma 1, $L \subseteq \{a^0, \dots, a^{n-1}\}$, so $KL \subseteq \{a^0, \dots, a^{m+n-2}\}$. A chain of $m + n - 1$ states accepts $KL$ unambiguously.
- **Case 2: $L$ is infinite.** By the Fact, let $B$ be an $n$-state unary UFA for $L$ in Chrobak normal form, with tail length $t_L \ge 0$ and disjoint cycles $C_1, \dots, C_r$ ($r \ge 1$) of lengths $c_1, \dots, c_r \ge 1$ satisfying $t_L + \sum_{i=1}^r c_i \le n$. For each cycle $C_i$, let $R_i \subseteq \{0, \dots, c_i - 1\}$ be its set of accepting offsets, so that for every $y \ge t_L$, $a^y$ is accepted by $C_i$ iff $(y - t_L) \bmod c_i \in R_i$.

  Set $t' := t_L + d$, and construct a unary NFA $M$ with tail $p_0 \xrightarrow{a} \dots \xrightarrow{a} p_{t' - 1}$ of length $t'$ and disjoint cycles $C'_1, \dots, C'_r$ of lengths $c_1, \dots, c_r$ as follows:
  - If $t' > 0$, set $Q_0 := \{p_0\}$, mark $p_x \in F_M \iff a^x \in KL$ for $0 \le x < t'$, and add transitions $p_{t'-1} \xrightarrow{a} q'_{i, d \bmod c_i}$ for each $1 \le i \le r$ (where $q'_{i, 0}, \dots, q'_{i, c_i - 1}$ are the states of $C'_i$ in cyclic order).
  - If $t' = 0$ (so $t_L = d = 0$, hence $K = \{\varepsilon\}$ and $KL = L$), simply take $M = B$ (size $n \le m + n - 1$).
  - For each cycle $C'_i$, mark $q'_{i, s} \in F_M$ iff there exists $k \in K$ such that $(s - k) \bmod c_i \in R_i$.

  Check correctness and unambiguity for $t' > 0$:
  - For $0 \le x < t'$: $a^x$ has a unique computation in $M$ (ending at $p_x$), accepting iff $a^x \in KL$.
  - For $x \ge t'$: entering $C'_i$ at length $t' = t_L + d$ with offset $d \bmod c_i$, the computation of $a^x$ inside $C'_i$ ends at state $q'_{i, s}$ where $s = (x - t_L) \bmod c_i$. Thus $C'_i$ accepts $a^x$ iff there exists $k \in K$ such that $(x - k - t_L) \bmod c_i \in R_i$. Because $k \le d$ implies $x - k \ge t' - d = t_L$, this holds iff there exists $k \in K$ such that $C_i$ accepts $a^{x - k}$.
    - *Language equality:* $a^x \in L(M) \iff \exists i \in [r], \exists k \in K$ such that $C_i$ accepts $a^{x - k} \iff \exists k \in K$ with $a^{x - k} \in L \iff a^x \in KL$.
    - *Unambiguity:* If two distinct cycles $C'_{i_1}, C'_{i_2}$ ($i_1 \ne i_2$) both accept $a^x$, pick corresponding $k_1, k_2 \in K$ with $C_{i_1}$ accepting $a^{x - k_1}$ and $C_{i_2}$ accepting $a^{x - k_2}$. If $k_1 \ne k_2$, then $a^x = a^{k_1} a^{x - k_1} = a^{k_2} a^{x - k_2}$ gives two distinct factorizations in $KL$, contradicting unambiguity of $KL$. If $k_1 = k_2$, then $a^{x - k_1}$ has accepting runs in two distinct cycles $C_{i_1}, C_{i_2}$ of $B$, contradicting unambiguity of $B$.

  Finally, the number of states of $M$ is
  $$t' + \sum_{i=1}^r c_i = d + \Big(t_L + \sum_{i=1}^r c_i\Big) \le (m - 1) + n = m + n - 1.$$
  Thus $\mathrm{usc}_1(KL) \le m + n - 1$. $\square$

---

## 4. Unambiguous Kleene Star ($n - 1$)

Let $L \subseteq \{a\}^*$ with $\mathrm{usc}_1(L) = n \ge 1$ be such that $L^*$ is unambiguous.

**Upper bound:** We claim $|L \setminus \{\varepsilon\}| \le 1$. Indeed, if $L \setminus \{\varepsilon\}$ contained two distinct words $a^p, a^q$ with $1 \le p < q$, then $a^{p + q} = a^p a^q = a^q a^p$ would admit two distinct factorizations into $L \setminus \{\varepsilon\}$, contradicting unambiguity of $L^*$.

- If $L \setminus \{\varepsilon\} = \emptyset$, then $L^* = \{\varepsilon\}$, which is accepted by a 1-state unary UFA ($Q = Q_0 = F = \{0\}$, no transitions). Thus $\mathrm{usc}_1(L^*) = 1$ (which is $\le n - 1$ for all $n \ge 2$, and equals $1$ for $n = 1$).
- Otherwise $L \setminus \{\varepsilon\} = \{a^p\}$ for a single integer $p \ge 1$. Since $L \setminus \{\varepsilon\}$ is finite (or directly: if $p \ge n$, the $n$-state UFA accepting $L$ repeats a state on $a^p$, yielding $a^{p + c} \in L$ for some $c \ge 1$, contradicting $|L \setminus \{\varepsilon\}| = 1$!), we must have $1 \le p \le n - 1$. (In particular, this case cannot occur for $n = 1$.) Then $L^* = (a^p)^*$, which is accepted by a single $p$-state cycle ($Q_0 = F = \{0\}$). Hence $\mathrm{usc}_1(L^*) \le p \le n - 1$.

**Tightness (lower bound):** For $n = 1$, $L = \{\varepsilon\}$ (with $\mathrm{usc}_1(\{\varepsilon\}) = 1$) gives $L^* = \{\varepsilon\}$ with $\mathrm{usc}_1(L^*) = 1$. For every $n \ge 2$, let $L_n := \{a^{n-1}\}$; then $\mathrm{usc}_1(L_n) = n$, $L_n^* = (a^{n-1})^*$ is unambiguous (every $a^{k(n-1)}$ has a unique factorization into blocks of length $n - 1$), and its $(n - 1) \times (n - 1)$ Hankel matrix $H_{i, j} = \mathbf{1}[(n - 1) \mid (i + j)]$ ($0 \le i, j \le n - 2$) is a permutation matrix of $\mathbb{Q}$-rank $n - 1$. Thus $\mathrm{usc}_1(L_n^*) = n - 1$. $\square$

---

## 5. Verification

Run `.venv/bin/python -B -W error -u targets/jiraskova-okhotin-2018-unary-ufa-ops/verify.py` (pure Python stdlib, exact `Fraction` arithmetic, zero floats). It verifies:
1. Exact Chrobak-normal-form lower bounds for disjoint union ($K_m \sqcup L_n$) by exhaustive check over all CNF UFAs of size $\le m + n - 1$ for $1 \le m, n \le 6$ with $\max(m, n) \ge 2$ (and exact Hankel rank $n$ for $L_n$).
2. Exact construction and unambiguity of the $(m + n - 1)$-state CNF automaton $M$ from Section 3 across random/structured finite $K$ and multi-cycle CNF $L$ (checking path count $\in \{0, 1\}$ and exact equality with $KL$ up to length $40$), plus exact Hankel rank $m + n - 1$ for $K_m L_n$.
3. Exact Hankel rank $n - 1$ for $L_n^* = (a^{n-1})^*$ ($n = 2..12$), and exhaustive check that $|L \setminus \{\varepsilon\}| \le 1$ and $p \le n - 1$ for all $1 \le n \le 5$ unary UFAs with unambiguous star.
