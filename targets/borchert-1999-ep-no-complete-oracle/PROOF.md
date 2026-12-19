# A Recursive Oracle Relative to Which $\mathrm{EP}$ (and Every Smooth Class $\mathrm{EP}_{\le B}$ and $\mathrm{FewP}$) Lacks $\le_m^p$-, $\le_{ctt}^p$-, and $\le_{dtt}^p$-Complete Sets

*(Relativized confirmation of Borchert, Hemaspaandra, and Rothe, `arXiv:cs/9907041v1` §5, ll. 2062–2064; journal LMS J. Comput. Math. 3:281–304, 2000.)*

## Main Theorem

For each integer $B \ge 1$, let $S_B := \{m \in \mathbb{N}^+ : \text{every prime factor of } m \text{ is } \le B\}$. Relative to an oracle $A \subseteq \{0,1\}^*$:
- $\mathrm{EP}_{\le B}^A$ is the class of languages $L$ accepted by a polynomial-time nondeterministic oracle Turing machine (NOTM) $N^A$ such that for every $y \in \{0,1\}^*$: $y \notin L \implies \#\mathrm{acc}_{N^A}(y) = 0$, and $y \in L \implies \#\mathrm{acc}_{N^A}(y) \in S_B$.
- Note that $\mathrm{EP}_{\le 1}^A = \mathrm{UP}^A$, $\mathrm{EP}_{\le 2}^A = \mathrm{EP}^A$ (exact match to `arXiv:cs/9907041v1` §2), and for every $k \ge 2$ the base-$k$ class $\mathrm{EP}_k^A$ (accepting counts $\{k^r : r \in \mathbb{N}\}$) satisfies $\mathrm{UP}^A \subseteq \mathrm{EP}_k^A \subseteq \mathrm{EP}_{\le k}^A$.
- $\mathrm{FewP}^A$ is the class of languages $L$ accepted by a polynomial-time NOTM $N^A$ for which there exists a polynomial $r$ such that for every $y \in \{0,1\}^*$: $\#\mathrm{acc}_{N^A}(y) \le r(|y|)$, and $y \in L \iff \#\mathrm{acc}_{N^A}(y) \ge 1$.

Recall that $L \le_{ctt}^{p,A} E$ (resp. $L \le_{dtt}^{p,A} E$) if a polynomial-time deterministic oracle transducer $F^A(x)$ outputs a tuple $(y_1, \dots, y_t)$ (possibly $t = 0$) such that $x \in L \iff \forall r \in [t],\, y_r \in E$ (resp. $\exists r \in [t],\, y_r \in E$). Both reductions include $\le_m^{p,A}$ as the special case $t = 1$.

**Theorem.** *There exists a recursive oracle $A \subseteq \{0,1\}^*$ such that:*
1. *For every integer $B \ge 1$, no language in $\mathrm{EP}_{\le B}^A$ is $\mathrm{UP}^A$-hard under $\le_{ctt}^{p,A}$ or $\le_{dtt}^{p,A}$ reductions.*
2. *No language in $\mathrm{FewP}^A$ is $\mathrm{UP}^A$-hard under $\le_{ctt}^{p,A}$ or $\le_{dtt}^{p,A}$ reductions.*

*In particular, relative to $A$, the classes $\mathrm{EP}^A$, $\mathrm{UP}^A$, $\mathrm{FewP}^A$, $\mathrm{EP}_{\le B}^A$ ($B \ge 1$), and $\mathrm{EP}_k^A$ ($k \ge 2$) all lack $\le_m^{p,A}$-, $\le_{ctt}^{p,A}$-, and $\le_{dtt}^{p,A}$-complete sets (and hence also lack $\le_m^p$-, $\le_{ctt}^p$-, and $\le_{dtt}^p$-complete sets).*

---

## 1. Key Combinatorial Lemma (Fermat mod-$p$ Degree Bound)

**Lemma 1.** *Let $M$ be a nondeterministic oracle Turing machine that halts on every computation path (so the computation tree is finite) and makes at most $q \ge 1$ oracle queries on every computation path on a fixed input $y$ relative to any oracle extending a fixed base oracle $B \subseteq \{0,1\}^{< n}$. Let $U \subseteq \{0,1\}^n$ be a finite set of strings, and write $c(S) := \#\mathrm{acc}_{M^{B \cup S}}(y)$ for $S \subseteq U$. Let $p$ be any prime, and suppose:*
1. *$c(\emptyset) = 0$,*
2. *$c(\{w\}) \ge 1$ for every $w \in U$, and*
3. *$|U| \ge (2q - 1)\bigl((p - 1)q + 1\bigr)$.*

*Then there exists a nonempty subset $S \subseteq U$ with $1 \le |S| \le (p - 1)q + 1$ such that $c(S) \ge 1$ and $p \mid c(S)$.*

*Proof.* For each $w \in U$, since $c(\{w\}) \ge 1$, fix one accepting computation path $\pi_w$ of $M^{B \cup \{w\}}(y)$, and let $Q(\pi_w) \subseteq U$ be the set of strings in $U$ queried along $\pi_w$. Because $c(\emptyset) = 0$, the path $\pi_w$ cannot behave identically on $B$ and on $B \cup \{w\}$, so $w \in Q(\pi_w)$. Since $\pi_w$ makes at most $q$ queries total, $|Q(\pi_w) \setminus \{w\}| \le q - 1$.

Consider the directed graph $G = (U, E)$ with arcs $(u, v)$ whenever $v \in Q(\pi_u) \setminus \{u\}$. Every vertex has out-degree at most $q - 1$, so the underlying simple undirected graph $G_{\mathrm{und}}$ on any nonempty induced subgraph $H \subseteq G$ has at most $|V(H)|(q - 1)$ edges, hence average degree at most $2(q - 1)$, hence a vertex of degree at most $2(q - 1)$. Repeatedly selecting a minimum-degree vertex in the remaining subgraph and deleting it together with its (at most $2q - 2$) neighbors produces an independent set $I \subseteq U$ of size at least
$$|I| \ge \left\lceil \frac{|U|}{2q - 1} \right\rceil \ge (p - 1)q + 1.$$
Discard extra vertices so that $|I| = m := (p - 1)q + 1$.

We claim that for *every* nonempty subset $S \subseteq I$, $c(S) \ge |S| \ge 1$. Indeed, for each $w \in S$, because $I$ is independent in $G_{\mathrm{und}}$, the path $\pi_w$ queries no element of $S \setminus \{w\}$ (and queries $w$, which lies in $B \cup S$), so every oracle query along $\pi_w$ receives the exact same answer from $B \cup S$ as from $B \cup \{w\}$. Thus $\pi_w$ is an accepting path of $M^{B \cup S}(y)$. Moreover, for distinct $u, v \in S$, path $\pi_u$ queries $u$ while $\pi_v$ does not, so the paths $\{\pi_w : w \in S\}$ are pairwise distinct. Hence $c(S) \ge |S| \ge 1$.

Now identify each $S \subseteq I$ with its indicator vector $x \in \{0,1\}^I$ ($x_w = 1 \iff w \in S$). Each computation path $\pi$ of $M(y)$ that is consistent with $B$ on all queries outside $I$ (and consistent with itself on repeated queries within $I$) specifies disjoint sets $P_\pi, N_\pi \subseteq I$ of positively and negatively queried strings in $I$, with $|P_\pi| + |N_\pi| \le q$. Therefore, for all $x \in \{0,1\}^I$,
$$c(x) = \sum_{\pi \text{ acc}} \left(\prod_{w \in P_\pi} x_w\right) \left(\prod_{w \in N_\pi} (1 - x_w)\right) \in \mathbb{Z}[x_w : w \in I],$$
a polynomial over $\mathbb{Z}$ of total degree at most $q$. (Paths querying strings of length $> n$ see answer $0$ because $B \cup S \subseteq \{0,1\}^{\le n}$, and repeated queries to the same $w \in I$ contribute the same literal $x_w$ or $1 - x_w$.)

Suppose for contradiction that $p \nmid c(S)$ for every nonempty $S \subseteq I$. By Fermat's little theorem, $c(x)^{p-1} \equiv 1 \pmod p$ for all $x \in \{0,1\}^I \setminus \{0^I\}$, while $c(0^I)^{p-1} = 0^{p-1} = 0 \pmod p$ (since $p - 1 \ge 1$). Reducing $c(x)^{p-1} \bmod p$ modulo the relations $x_w^2 - x_w = 0$ ($w \in I$) produces a multilinear polynomial $g \in \mathbb{F}_p[x_w : w \in I]$ of total degree at most $(p - 1)q$ that agrees with $\mathrm{OR}_m(x) = 1 - \prod_{w \in I} (1 - x_w)$ on all of $\{0,1\}^I$. However, $1 - \prod_{w \in I}(1 - x_w)$ is itself a multilinear polynomial over $\mathbb{F}_p$ whose unique top-degree monomial $\prod_{w \in I} x_w$ has coefficient $-(-1)^m = \pm 1 \not\equiv 0 \pmod p$, so its degree is $m = (p - 1)q + 1$. By uniqueness of multilinear polynomial representations of functions $\{0,1\}^I \to \mathbb{F}_p$, we obtain $(p - 1)q + 1 \le (p - 1)q$, a contradiction.

Hence there exists a nonempty $S \subseteq I$ (so $1 \le |S| \le m = (p - 1)q + 1$) with $c(S) \ge 1$ and $p \mid c(S)$. $\square$

*Note on the $\mathrm{EP}^A$ case ($B = 2, p = 3$):* Every positive power of $2$ satisfies $3 \nmid 2^r$, so any $S$ with $c(S) \ge 1$ and $3 \mid c(S)$ satisfies $c(S) \notin \{0\} \cup \{2^r : r \in \mathbb{N}\}$.

---

## 2. Disjoint Tower Levels and Diagonalization Setup

Define the tower function $e : \mathbb{N} \to \mathbb{N}$ by $e(0) = 2$ and $e(r + 1) = 2^{e(r)}$ (strictly increasing, as in `arXiv:2404.19104`). Let $\langle \cdot, \cdot, \cdot \rangle : \mathbb{N}^+ \times \mathbb{N}^+ \times \{0, 1\} \to \mathbb{N}^+$ be a standard computable bijection (e.g., $\langle b, i, \mu \rangle = 2 \cdot \mathrm{pair}(b, i) - \mu$ where $\mathrm{pair}(b, i) = \frac{(b+i-2)(b+i-1)}{2} + b \in \mathbb{N}^+$). Here the label $b \in \mathbb{N}^+$ indexes:
- $b = 1$: the class $\mathrm{FewP}^A$;
- $b = B + 1$ ($B \ge 1$): the smooth class $\mathrm{EP}_{\le B}^A$.

And $\mu \in \{0, 1\}$ indexes the reduction type:
- $\mu = 0$: $\le_{ctt}^{p,A}$ reductions;
- $\mu = 1$: $\le_{dtt}^{p,A}$ reductions.

For each triple $\alpha = (b, i, \mu) \in \mathbb{N}^+ \times \mathbb{N}^+ \times \{0, 1\}$, define the level set
$$H_\alpha := \bigl\{ e\bigl(2^{\langle b, i, \mu \rangle} \cdot 3^j\bigr) : j \in \mathbb{N}^+ \bigr\},$$
and the witness language
$$W_\alpha^A := \bigl\{ 0^n : n \in H_\alpha \text{ and } A \cap \{0,1\}^n \ne \emptyset \bigr\}.$$

**Basic properties:**
1. *Pairwise disjointness:* Because $e$ is strictly increasing and $2^a \cdot 3^j$ has unique prime factorization, $H_\alpha \cap H_{\alpha'} = \emptyset$ for all $\alpha \ne \alpha'$.
2. *Polynomial-time decidability:* Given $n$, repeatedly verify $n$ is a power of $2$ and replace $n \leftarrow \log_2 n$ until $n = 2$, counting steps $r$ (in time $O(\log n)$); then verify $r$ has the form $2^a \cdot 3^j$ with $j \ge 1$ and decode $(b, i, \mu)$ from $a$ (in time $O((\log r)^2) = O((\log\log n)^2)$). Thus $H_\alpha \in \mathrm{P}$ for every $\alpha$.
3. *$\mathrm{UP}^A$ containment:* Whenever $|A \cap \{0,1\}^n| \le 1$ for every $n \in H_\alpha$, we have $W_\alpha^A \in \mathrm{UP}^A$ (on input $x$, check $x = 0^n$ with $n \in H_\alpha$ in polynomial time, then nondeterministically guess $w \in \{0,1\}^n$ and accept iff $w \in A$). Notice $\mathrm{UP}^A \subseteq \mathrm{EP}_{\le B}^A$ for all $B \ge 1$ and $\mathrm{UP}^A \subseteq \mathrm{FewP}^A$.

---

## 3. Enumerations and Stage Construction

Let $\{N_i\}_{i \ge 1}$ be a standard effective enumeration of all polynomial-time NOTMs, where $N_i$ is clocked by $p_i(m) := m^i + i$ (each NOTM appears with infinitely many indices $i$, and every $\mathrm{FewP}^A$ machine with polynomial time bound $p_{a}$ and polynomial accepting-path bound $p_{c}$ appears at some index $i \ge \max(a, c)$ satisfying both runtime $\le p_i(m)$ and accepting-path count $\le p_i(m)$).

Let $\{F_j\}_{j \ge 1}$ be a standard effective enumeration of all polynomial-time deterministic oracle transducers outputting a finite tuple of strings $(y_1, \dots, y_t)$ (formatted with a trailing delimiter symbol terminating each $y_r$, so that $t \le \sum_{r=1}^t (|y_r| + 1) \le \text{runtime}$), where $F_j$ is clocked by $p_j(m) := m^j + j$. (Every transducer outputting a tuple in polynomial time appears at some index $j$.) Thus on input $0^n$, both the number of output strings $t$ and every length $|y_r|$ satisfy $t, |y_r| \le p_j(n)$, and hence every $N_i(y_r)$ runs in time at most $q := p_i(p_j(n))$ (since $p_i$ is nondecreasing on $\mathbb{N}$). Also $p_j(n) \le p_i(p_j(n)) = q$ because $i \ge 1$ and $p_j(n) \ge 1$.

For each $b \in \mathbb{N}^+$ and $q \ge 1$, define the prime $p(b, q)$ by:
- If $b = 1$ ($\mathrm{FewP}^A$): $p(1, q) :=$ the least prime strictly greater than $q$. (By Bertrand's postulate, $p(1, q) \le 2q$.)
- If $b = B + 1$ ($\mathrm{EP}_{\le B}^A$): $p(B+1, q) :=$ the least prime strictly greater than $B$. (Note $p(3, q) = 3$ for $\mathrm{EP}^A = \mathrm{EP}_{\le 2}^A$.)

Fix a computable bijection $k \mapsto (b_k, i_k, \mu_k, j_k)$ from $\mathbb{N}^+$ onto $\mathbb{N}^+ \times \mathbb{N}^+ \times \{0, 1\} \times \mathbb{N}^+$. Inductively define stage lengths $n_k = m(b_k, i_k, \mu_k, j_k) \in H_{(b_k, i_k, \mu_k)}$ as the least element $n \in H_{(b_k, i_k, \mu_k)}$ such that:
1. *(Isolation from earlier stages)* For every $1 \le s < k$, writing $q_s = p_{i_s}(p_{j_s}(n_s))$, we have $n > q_s$.
2. *(Size for Lemma 1)* Writing $q = p_{i_k}(p_{j_k}(n))$ and $p = p(b_k, q)$, we have
   $$2^n \ge 2 p q^3 + 2q.$$

Since $H_\alpha$ is infinite, $p(1, q) \le 2q$ (so $2 p q^3 + 2q \le 4 q^4 + 2q$), and $p(B+1, q)$ is constant in $n$, such an $n_k$ exists and is computable for every $k \ge 1$. Note that $n_1 < n_2 < n_3 < \cdots$ (since $q_s = p_{i_s}(p_{j_s}(n_s)) \ge n_s$), and the stage lengths are pairwise distinct.

Let $A_0 := \emptyset$. At stage $k \ge 1$, with $(b, i, \mu, j) = (b_k, i_k, \mu_k, j_k)$, $n = n_k$, $q = p_i(p_j(n))$, $p = p(b, q)$, and $A_{k-1} \subseteq \{0,1\}^{< n}$:
1. Simulate $F_j^{A_{k-1}}(0^n)$ to obtain the tuple $(y_1, \dots, y_t)$ ($0 \le t \le p_j(n) \le q$). Let $Q_F \subseteq \{0,1\}^n$ be the set of length-$n$ strings queried by $F_j^{A_{k-1}}(0^n)$ ($|Q_F| \le p_j(n) \le q$), and set $\mathrm{Free} := \{0,1\}^n \setminus Q_F$.
2. For each $r \in [t]$ and $S \subseteq \mathrm{Free}$, define $c_r(S) := \#\mathrm{acc}_{N_i^{A_{k-1} \cup S}}(y_r)$.
3. **If $\mu = 0$ ($\le_{ctt}^{p,A}$ reduction, $x \in L \iff \forall r \in [t],\, y_r \in E$):**
   - *Case 1 ($\forall r \in [t],\, c_r(\emptyset) \ge 1$, including $t = 0$):* Set $A_k := A_{k-1}$. (Then $0^n \notin W_\alpha^A$ while the conjunction is true.)
   - *Case 2 (otherwise, pick the least $r^* \in [t]$ with $c_{r^*}(\emptyset) = 0$; if $\exists w \in \mathrm{Free}$ with $c_{r^*}(\{w\}) = 0$):* Pick the lexicographically least such $w$ and set $A_k := A_{k-1} \cup \{w\}$. (Then $0^n \in W_\alpha^A$ while $y_{r^*} \notin L(N_i^A)$, so the conjunction is false.)
   - *Case 3 (otherwise, $c_{r^*}(\emptyset) = 0$ and $c_{r^*}(\{w\}) \ge 1$ for all $w \in \mathrm{Free}$):* Since $q \ge 1$, we have $|\mathrm{Free}| \ge 2^n - q \ge 2 p q^3 + q > 2 p q^2 > (2q - 1)((p - 1)q + 1)$ (using $2q > 2q - 1$ and $pq = (p - 1)q + q \ge (p - 1)q + 1$). Apply Lemma 1 to $M = N_i$, $y = y_{r^*}$, $U = \mathrm{Free}$, and prime $p$ to obtain the shortlex-least (on sorted lists) nonempty $S \subseteq \mathrm{Free}$ with $c_{r^*}(S) \ge 1$ and $p \mid c_{r^*}(S)$. Set $A_k := A_{k-1} \cup S$.
4. **If $\mu = 1$ ($\le_{dtt}^{p,A}$ reduction, $x \in L \iff \exists r \in [t],\, y_r \in E$):**
   - *Case 1 ($\exists r^* \in [t]$ with $c_{r^*}(\emptyset) \ge 1$):* Set $A_k := A_{k-1}$. (Then $0^n \notin W_\alpha^A$ while the disjunction is true.)
   - *Case 2 (otherwise, $\forall r \in [t],\, c_r(\emptyset) = 0$; if $\exists w \in \mathrm{Free}$ such that $\forall r \in [t],\, c_r(\{w\}) = 0$, including $t = 0$):* Pick the lexicographically least such $w$ (note $|\mathrm{Free}| \ge 2^n - q \ge 1$) and set $A_k := A_{k-1} \cup \{w\}$. (Then $0^n \in W_\alpha^A$ while the disjunction is false.)
   - *Case 3 (otherwise, $t \ge 1$, $\forall r \in [t],\, c_r(\emptyset) = 0$, and $\forall w \in \mathrm{Free},\, \exists r_w \in [t]$ with $c_{r_w}(\{w\}) \ge 1$):* By the pigeonhole principle, pick the least $r^* \in [t]$ such that $U := \{w \in \mathrm{Free} : c_{r^*}(\{w\}) \ge 1\}$ has size $|U| \ge |\mathrm{Free}| / t$. Since $t \le q$, $q \ge 1$, and $2^n \ge 2pq^3 + 2q$:
     $$|U| \ge \frac{2^n - q}{q} \ge \frac{2 p q^3 + q}{q} = 2 p q^2 + 1 > 2q \cdot pq > (2q - 1)\bigl((p - 1)q + 1\bigr).$$
     Apply Lemma 1 to $M = N_i$, $y = y_{r^*}$, $U$, and prime $p$ to obtain the shortlex-least (on sorted lists) nonempty $S \subseteq U$ with $c_{r^*}(S) \ge 1$ and $p \mid c_{r^*}(S)$. Set $A_k := A_{k-1} \cup S$.

Finally, define $A := \bigcup_{k=1}^\infty A_k$. Because stage $k$ only adds strings of length $n_k$ and $n_1 < n_2 < \cdots$ is computable, $A$ is **recursive** (to test $z \in A$, compute $k$ with $n_k = |z|$ if any, run stages $1, \dots, k$, and check $z \in A_k$).

---

## 4. Proof of Correctness

First, observe that for every stage $k$ (with $n = n_k$, $q = p_{i_k}(p_{j_k}(n))$, and $y_1, \dots, y_t$ produced by $F_{j_k}^{A_{k-1}}(0^n)$):
- Since $A_k \setminus A_{k-1} \subseteq \mathrm{Free} = \{0,1\}^n \setminus Q_F$, adding $A_k \setminus A_{k-1}$ does not alter any query of $F_{j_k}^{A_{k-1}}(0^n)$, so $F_{j_k}^{A_k}(0^n) = (y_1, \dots, y_t)$.
- By isolation property (1), every later stage $s > k$ adds only strings of length $n_s > q \ge \max(p_{j_k}(n), p_{i_k}(|y_r|))$ for all $r \in [t]$. Hence no query made by $F_{j_k}(0^n)$ or by any computation path of $N_{i_k}(y_r)$ ($r \in [t]$) ever reaches length $n_s$. Therefore:
  $$F_{j_k}^A(0^n) = (y_1, \dots, y_t) \quad \text{and} \quad \#\mathrm{acc}_{N_{i_k}^A}(y_r) = \#\mathrm{acc}_{N_{i_k}^{A_k}}(y_r) = c_r(A_k \setminus A_{k-1}) \quad (\forall r \in [t]).$$

Now fix any $b \in \mathbb{N}^+$, any $\mu \in \{0, 1\}$, and any language $E$ in $\mathrm{EP}_{\le B}^A$ (if $b = B + 1$) or $\mathrm{FewP}^A$ (if $b = 1$). Choose an index $i \ge 1$ such that $N_i^A$ witnesses $E$ (with runtime $\le p_i(m)$, and if $b = 1$ also accepting-path count $\le p_i(m)$ for all inputs of length $m$).

Set $\alpha = (b, i, \mu)$. We claim that **Case 3 never occurs** at any stage $k$ with $(b_k, i_k, \mu_k) = \alpha$. Indeed, if Case 3 occurred at such a stage $k$, then for $y_{r^*}$ (with $|y_{r^*}| \le p_{j_k}(n_k)$, so $p_i(|y_{r^*}|) \le q_k$) we would have $\#\mathrm{acc}_{N_i^A}(y_{r^*}) = c_{r^*}(S) \ge 1$ and $p(b, q_k) \mid \#\mathrm{acc}_{N_i^A}(y_{r^*})$:
- If $b = B + 1$, then $p(b, q_k) > B$, so $\#\mathrm{acc}_{N_i^A}(y_{r^*}) \notin \{0\} \cup S_B$, contradicting that $N_i^A$ is an $\mathrm{EP}_{\le B}^A$ machine.
- If $b = 1$, then $p(1, q_k) > q_k \ge p_i(|y_{r^*}|)$, so $\#\mathrm{acc}_{N_i^A}(y_{r^*}) \ge p(1, q_k) > p_i(|y_{r^*}|)$, contradicting the $\mathrm{FewP}^A$ count bound $p_i(|y_{r^*}|)$.

Therefore, at every stage $k$ with $(b_k, i_k, \mu_k) = \alpha$, only Case 1 (which adds $\emptyset$) or Case 2 (which adds a singleton $\{w\} \subseteq \{0,1\}^{n_k}$) occurs. Since $H_\alpha$ is disjoint from all other $H_{\alpha'}$, and no length $n \in H_\alpha \setminus \{m(b, i, \mu, j) : j \ge 1\}$ ever receives any string, we have $|A \cap \{0,1\}^n| \le 1$ for every $n \in H_\alpha$. Hence $W_\alpha^A \in \mathrm{UP}^A$.

Finally, for every $j \ge 1$, consider the unique stage $k$ with $(b_k, i_k, \mu_k, j_k) = (b, i, \mu, j)$ and $n = n_k$:
- If $\mu = 0$ ($\le_{ctt}^{p,A}$): In Case 1, $0^n \notin W_\alpha^A$ (since $A_k \cap \{0,1\}^n = \emptyset$ and stage lengths are distinct) while $\forall r \in [t],\, y_r \in L(N_i^A) = E$. In Case 2, $0^n \in W_\alpha^A$ while $y_{r^*} \notin L(N_i^A) = E$. Thus $F_j^A$ is not a $\le_{ctt}^{p,A}$ reduction from $W_\alpha^A$ to $E$.
- If $\mu = 1$ ($\le_{dtt}^{p,A}$): In Case 1, $0^n \notin W_\alpha^A$ while $y_{r^*} \in L(N_i^A) = E$. In Case 2, $0^n \in W_\alpha^A$ while $\forall r \in [t],\, y_r \notin L(N_i^A) = E$. Thus $F_j^A$ is not a $\le_{dtt}^{p,A}$ reduction from $W_\alpha^A$ to $E$.

Hence $W_\alpha^A \in \mathrm{UP}^A$ does not $\le_{ctt}^{p,A}$-reduce (for $\mu = 0$) or $\le_{dtt}^{p,A}$-reduce (for $\mu = 1$) to $E$. Since $E$ was arbitrary, no language in $\mathrm{EP}_{\le B}^A$ or $\mathrm{FewP}^A$ is $\mathrm{UP}^A$-hard under $\le_{ctt}^{p,A}$ or $\le_{dtt}^{p,A}$ reductions. $\square$

---

## 5. Remark on Unrelativized Complete Sets and $p$-Optimal Proof Systems

For $\mathrm{UP}$ and $\mathrm{FewP}$, Köbler–Messner–Torán (2003) show that the existence of $p$-optimal proof systems for $\mathrm{TAUT}$ implies the existence of many-one complete sets, because the machine promises $\#\mathrm{acc}_N(x) \le 1$ and $\#\mathrm{acc}_N(x) \le q(|x|)$ are $\mathrm{coNP}$ predicates (their negations can be witnessed by exhibiting $2$ or $q(|x|)+1$ distinct accepting paths). By contrast, the $\mathrm{EP}$ promise $\#\mathrm{acc}_N(x) \in \{0\} \cup \{2^r : r \in \mathbb{N}\}$ is not manifestly in $\mathrm{coNP}$ (no small witness set certifies that a count is not a power of $2$), so the same proof-system implication does not immediately yield $\mathrm{EP}$-complete sets.
