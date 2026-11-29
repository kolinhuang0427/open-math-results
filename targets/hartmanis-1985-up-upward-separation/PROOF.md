# Oracle Defeating Upward Separation for $\mathrm{UP}$ at Every Super-Constant Sparsity

**Target:** `hartmanis-1985-up-upward-separation`  
**Primary Sources:**
- J. Hartmanis, N. Immerman, and V. Sewelson, *"Sparse sets in NP$-$P: EXPTIME versus NEXPTIME,"* *Information and Control* 65(2/3):159–181, 1985 (`HIS85`).
- E. Allender, *"Limitations of the upward separation technique,"* *Mathematical Systems Theory* 24(1):53–67, 1991 (`All91`, Theorem 13).
- R. Rao, J. Rothe, and O. Watanabe, *"Upward separation for FewP and related classes,"* *Information Processing Letters* 52(4):175–180, 1994 (`RRW94`; Corrigendum *IPL* 74(1–2):89, 2000).
- L. A. Hemaspaandra and S. Jha, *"Defying upward and downward separation,"* *Information and Computation* 121(1):1–13, 1995 (`HJ95`).
- L. A. Hemaspaandra and J. Rothe, *"Unambiguous Computation: Boolean Hierarchies and Sparse Turing-Complete Sets,"* *SIAM J. Comput.* 26(3):634–653, 1997, `arXiv:cs/9907033v1` (Section 1, ll. 521–529).
- L. A. Hemaspaandra and M. Ogihara, *The Complexity Theory Companion*, Springer, 2002 (Chapter 1, Section 1.5, pp. 28–29).

**Verbatim Open Problem (`arXiv:cs/9907033v1`, ll. 521–529):**
> *"NP displays upward separation (that is, $\mathrm{NP} - \mathrm{P}$ contains sparse sets if and only if $\mathrm{NE} \neq \mathrm{E}$) [HIS85], but it is not known whether UP does (see [HJ95] which shows that R and BPP do not robustly display upward separation, and [RRW94], which shows that FewP does possess upward separation)."*

*(Restated in Hemaspaandra & Ogihara 2002, p. 29: "For some classes, for example $\mathrm{UP}$, it remains an open question whether an analog of Theorem 1.18 can be obtained.")*

**Result:** **$\mathrm{UP}$ does not robustly (relativizably) display upward separation.** More sharply, we construct an oracle $A$ matching Allender's $O(1)$-sparse upward separation theorem (`All91`, Theorem 13) to the exact boundary: for *every* unbounded nondecreasing density bound $f(n) = \omega(1)$, there exists an oracle $A$ with $\mathrm{UE}^A = \mathrm{E}^A$ and a language $S_A \in (\mathrm{UP}^A - \mathrm{P}^A)$ satisfying $|S_A^{=n}| \le f(n)$ for all $n$. Consequently, no relativizing proof can establish $\mathrm{UE} = \mathrm{E} \implies (\mathrm{UP} - \mathrm{P}) \cap \mathrm{SPARSE} = \emptyset$, and relative to $A$ we simultaneously obtain $\mathrm{E}^A = \mathrm{UE}^A \subsetneq \mathrm{FewE}^A \subseteq \mathrm{NE}^A$.

*(Scope note: As with Hemaspaandra–Jha's oracles for $\mathrm{R}$ and $\mathrm{BPP}$ [HJ95], this settles the relativizing / robust upward separation question for $\mathrm{UP}$ in the negative; whether upward separation for $\mathrm{UP}$ holds in the unrelativized world remains open, since an unconditional refutation would immediately prove $\mathrm{UP} \neq \mathrm{P}$ and hence $\mathrm{P} \neq \mathrm{NP}$.)*

---

## 1. Main Theorem and Corollaries

**Theorem 1 (Sharp Oracle Defeating Upward Separation for $\mathrm{UP}$).**
*For every unbounded nondecreasing function $f : \mathbb{N} \to \mathbb{N}$, there exists an oracle $A \subseteq \{0,1\}^*$ such that:*
1. $\mathrm{UE}^A = \mathrm{E}^A$;
2. *the language $S_A := \{y \in \{0,1\}^* : \exists z \in \{0,1\}^{|y|},\; 0yz \in A\}$ belongs to $\mathrm{UP}^A \setminus \mathrm{P}^A$; and*
3. *for every $n \in \mathbb{N}$, $|S_A^{=n}| \le f(n)$ (and $S_A^{=n} = \emptyset$ outside a strictly increasing sequence $\{n_i\}_{i \ge 1}$).*

In particular, taking $f(n) = n$ (or any polynomial/logarithmic/iterated-logarithmic $f(n) = \omega(1)$):

**Corollary 1 (Failure of Robust Upward Separation for $\mathrm{UP}$ and Separation from $\mathrm{FewE}$).**
*There exists an oracle $A$ such that:*
1. $\mathrm{UE}^A = \mathrm{E}^A$ *while* $(\mathrm{UP}^A - \mathrm{P}^A) \cap \mathrm{SPARSE} \neq \emptyset$ *(in fact with $|S_A^{=n}| \le n$ and $|S_A^{\le n}| \le 2n$ for all $n$);*
2. $\mathrm{E}^A = \mathrm{UE}^A \subsetneq \mathrm{FewE}^A \subseteq \mathrm{NE}^A$.

*Proof of Corollary 1.* Part (1) is Theorem 1 with $f(n) = n$ (note that since $n_i > 2 n_{i-1}$ for all $i \ge 2$, $|S_A^{\le n}| \le \sum_{j : n_j \le n} n_j < 2n$). For Part (2), Rao, Rothe, and Watanabe (`RRW94`, Theorem 1) prove by a relativizing reduction (using Buhrman–Longpré–Spaan's conjunctive truth-table tally encoding of sparse sets) that for every oracle $A$, $\mathrm{FewE}^A = \mathrm{E}^A \iff (\mathrm{FewP}^A - \mathrm{P}^A) \cap \mathrm{SPARSE} = \emptyset$. Since $S_A \in (\mathrm{UP}^A - \mathrm{P}^A) \cap \mathrm{SPARSE} \subseteq (\mathrm{FewP}^A - \mathrm{P}^A) \cap \mathrm{SPARSE}$, we must have $\mathrm{FewE}^A \neq \mathrm{E}^A = \mathrm{UE}^A$. $\square$

*(Tightness relative to Allender 1991: By Allender `All91` Theorem 13, whose proof relativizes, $\mathrm{UE}^A = \mathrm{E}^A \implies (\mathrm{UP}^A - \mathrm{P}^A) \cap c\text{-SPARSE} = \emptyset$ for every constant $c \in \mathbb{N}$. Theorem 1 shows that $O(1)$-sparsity is the exact relativizing threshold: every unbounded $f(n) = \omega(1)$ breaks upward separation for $\mathrm{UP}$.)*

### Proof Overview (Quadratic Code Stratification + Bounded-Size $y$-Disjoint Turán Disqualification)
Naive attempts to code $\mathrm{UE}^A$ into $\mathrm{E}^A$ while diagonalizing against $\mathrm{P}^A$ at length $2n_i + 1$ fail because coding strings $c(e, x)$ placed at arbitrary lengths in $(2n_i + 1, p_i(n_i)]$ can form depth-$p_i(n_i)$ adaptive chains of self-queries, causing an exponential $2^{p_i(n_i)}$ blowup in witness-set sizes.

We resolve this completely via two interlocking ideas:
1. **Quadratic code lengths $L(e, x) = (T_e(x))^2$ with delayed activation $m_e$:** An $\mathrm{E}^A$ machine on input $x$ runs in time $2^{O(|x|)}$ and can therefore query a coding string $c(e, x)$ of length $L(e, x) = (T_e(x))^2 = 2^{2e|x| + 2e + 4}$. Because $M_e(x)$ has runtime $T_e(x) = \sqrt{L(e, x)}$, every recursive query $c(e', x')$ drops in length from $L$ to $\le \sqrt{L}$. Thus all coding strings below $p_i(n_i) = n_i^{i+2} + i + 2$ partition into only **$D = \lfloor \log_2(i + 2) \rfloor = O(\log i)$** nested strata of lengths $[(2n_i+1)^{2^d}, (2n_i+1)^{2^{d+1}})$! Moreover, activating machine $M_e$ only at lengths $L(e, x) > m_e := p_{e-1}(n_{e-1})$ leaves only finitely many exceptions per machine $e$ (absorbed into a finite lookup table in $\mathrm{E}^A$) while capping the number of active machines at Stage $i$ at **at most $i$** (independent of $n_i$!).
2. **Bottom-up strata stabilization with telescoping budgets $K_d = (2i + 1)^{D - d}$:** We process Strata $d = 1, 2, \dots, D$ in a single bottom-up pass (restarting only *within* the current stratum $d$, never revisiting lower strata). At Stratum $d$, we shrink a pool $U_{d-1} \to U_d$ of candidate witness pairs $(y, z) \in \{0,1\}^{n_i} \times \{0,1\}^{n_i}$ so that every surviving Stratum-$d$ query is **invariant** under adding *any* $y$-valid subset $S \subseteq U_d$ of size $|S| \le K_d$:
   - If $M_e(x)$ accepts on the current committed set $C$, we freeze the $\le T_e(x)$ length-$(2n_i+1)$ queries of one accepting path $p_0$, permanently guaranteeing acceptance on every $C \cup S$ ($S \subseteq U_d$).
   - If $M_e(x)$ rejects on $C$, we greedily extract $y$-disjoint, $y$-valid subsets $S_1, \dots, S_m \subseteq W$ of size $\le K_d$ causing acceptance. If $m = 2 T_e(x) + 2$, a **Turán Out-Degree Non-Interference Lemma** finds two non-interfering sets $S_a, S_b$ whose union $S_a \cup S_b$ (still $y$-valid and of size $\le 2 K_d$) produces two distinct accepting paths; we commit $S_a \cup S_b$ permanently to $C$, freeze their queries, permanently **disqualify** $e$ from $\mathrm{UE}^A$, and restart Stratum $d$. Otherwise $m \le 2 T_e(x) + 1$, and deleting all $y$-coordinates in $Y(S_1) \cup \dots \cup Y(S_m)$ from $W$ eliminates every accepting size-$\le K_d$ subset.
   - Because $1 + \sum_{m=d+1}^D 2i K_m = (2i+1)^{D-d} = K_d$, all commitments made *after* Stratum $d$ stay inside $U_d$ with total size $\le K_d$, guaranteeing that no surviving lower-stratum code ever flips, no disqualification is ever undone, and total sparsity satisfies $|S_A^{=n_i}| \le (2i+1)^D \le f(n_i)$.

---

## 2. Preliminaries, Machine Enumerations, and Coding Scheme

### 2.1 Complexity Classes
For any oracle $A \subseteq \{0,1\}^*$:
- $\mathrm{P}^A = \bigcup_{c \ge 1} \mathrm{DTIME}^A(n^c + c)$ and $\mathrm{E}^A = \bigcup_{c \ge 1} \mathrm{DTIME}^A(2^{cn + c})$.
- $\mathrm{UP}^A$ (resp. $\mathrm{UE}^A$) is the class of languages $L = L(M^A)$ accepted by a nondeterministic oracle Turing machine $M$ running in time $n^{O(1)}$ (resp. $2^{O(n)}$) that is **unambiguous relative to $A$**: on every input $x \in \{0,1\}^*$, $M^A(x)$ has at most one accepting computation path.
- $\mathrm{SPARSE} = \{S \subseteq \{0,1\}^* : \exists c \ge 1,\; \forall n,\; |S^{=n}| \le n^c + c\}$, where $S^{=n} := S \cap \{0,1\}^n$.

### 2.2 Effective Enumerations
1. **Deterministic polynomial-time oracle machines $\{D_i\}_{i \ge 1}$:** Fix a standard enumeration $\{D_i\}_{i \ge 1}$ of all deterministic oracle Turing machines (with each machine appearing infinitely often via padding) where $D_i$ on any input $y$ of length $n$ is clocked to halt within at most
   $$p_i(n) := n^{i + 2} + i + 2$$
   steps (hence making at most $p_i(n)$ oracle queries, each of length at most $p_i(n)$). Clearly every language in $\mathrm{P}^A$ is decided by $D_i^A$ for some $i \ge 1$.
2. **Nondeterministic linear-exponential-time oracle machines $\{M_e\}_{e \ge 1}$:** Fix a standard enumeration $\{N_m\}_{m \ge 0}$ of all nondeterministic oracle Turing machines, and pair $(m, c) \in \mathbb{N} \times \mathbb{Z}_{\ge 1}$ bijectively onto $\mathbb{Z}_{\ge 1}$ via $e = \langle m, c \rangle := \frac{(m+c-1)(m+c)}{2} + c \ge c$. Define $M_e$ on input $x \in \{0,1\}^*$ to simulate $N_m(x)$ for at most
   $$T_e(x) := 2^{e|x| + e + 2}$$
   steps (rejecting any branch that exceeds $T_e(x)$ steps). Since $e \ge c$ implies $T_e(x) \ge 2^{c|x| + c + 2} > 2^{c|x| + c}$, every language $L \in \mathrm{UE}^A$ is decided by some $M_e^A$ that is unambiguous on all inputs relative to $A$.

### 2.3 Quadratic Coding Strings and Disjointness
For every $e \ge 1$ and $x \in \{0,1\}^*$, define the coding length and coding string:
$$L(e, x) := (T_e(x))^2 = 2^{2e|x| + 2e + 4}, \qquad c(e, x) := 1\,0^e\,1\,x\,1\,0^{L(e, x) - (e + |x| + 3)}.$$

**Lemma 1 (Coding Well-Definedness, Injectivity, and Query Shrinkage).**
1. *For every $e \ge 1$ and $x \in \{0,1\}^*$, $L(e, x) > e + |x| + 3$, so $c(e, x) \in \{0,1\}^{L(e, x)}$ is well-defined.*
2. *The map $(e, x) \mapsto c(e, x)$ is injective, and every $c(e, x)$ begins with `1` and has even length (a power of $2$), whereas every diagonalizing string $0yz$ ($|y| = |z| = n$) begins with `0` and has odd length $2n + 1$.*
3. *Every query $q$ made by $M_e(x)$ along any computation path has length $|q| \le T_e(x) = \sqrt{L(e, x)} < L(e, x)$.*
4. *For any $i \ge 1$ and any $B \ge 8$, the number of pairs $(e, x)$ with $1 \le e \le i$ and $L(e, x) \le B$ is at most $\frac{i}{4}\sqrt{B}$.*

*Proof.*
(1) $L(e, x) = 2^{2e|x| + 2e + 4} \ge 16 \cdot 4^e \cdot 4^{|x|} > e + |x| + 3$ for all $e \ge 1, |x| \ge 0$.
(2) From $c(e, x)$, the run of `0`s between the first `1` and second `1` uniquely recovers $e$, and the substring strictly between the second `1` and the final `1` uniquely recovers $x$. Disjointness from $0yz$ is immediate from the leading bit.
(3) Immediate from the step clock $T_e(x)$ and $L(e, x) = (T_e(x))^2$ (with $T_e(x) \ge 16 > 1$).
(4) Fix $e \in \{1, \dots, i\}$. If $L(e, x) \le B$, then $2^{2|x| + 6} \le 2^{2e|x| + 2e + 4} \le B$, so $2^{|x|} \le \frac{1}{8}\sqrt{B}$. Letting $\ell_{\max} = \lfloor \log_2(\frac{1}{8}\sqrt{B}) \rfloor$, the number of binary strings $x$ of length at most $\ell_{\max}$ is $\sum_{\ell = 0}^{\ell_{\max}} 2^\ell = 2^{\ell_{\max} + 1} - 1 < 2 \cdot \frac{1}{8}\sqrt{B} = \frac{1}{4}\sqrt{B}$ (and $0$ if $\frac{1}{8}\sqrt{B} < 1$). Summing over $e \in \{1, \dots, i\}$ gives at most $\frac{i}{4}\sqrt{B}$. $\square$

---

## 3. Turán $y$-Disjoint Non-Interference Lemma

Fix a length $n \ge 1$, a base oracle $O \subseteq \{0,1\}^*$ containing no strings of the form $0yz$ ($y, z \in \{0,1\}^n$) outside a committed set $C \subseteq \{0,1\}^n \times \{0,1\}^n$, and a pool $W \subseteq (\{0,1\}^n \setminus Y(C)) \times \{0,1\}^n$, where for any set of pairs $S \subseteq \{0,1\}^n \times \{0,1\}^n$ we write:
$$Y(S) := \{y \in \{0,1\}^n : \exists z \in \{0,1\}^n,\; (y, z) \in S\}, \qquad \widehat{S} := \{0yz : (y, z) \in S\}.$$
Call a subset $S \subseteq \{0,1\}^n \times \{0,1\}^n$ **$y$-valid** if $|S| = |Y(S)|$ (every $y \in Y(S)$ has a unique witness $z$ in $S$). For an oracle $O$ and a set of pairs $S$ disjoint from $O$'s length-$(2n+1)$ strings, write $O \cup \widehat{S}$ for the oracle obtained by adding all strings in $\widehat{S}$ to $O$.

**Lemma 2 ($y$-Disjoint Turán Non-Interference Lemma).**
*Let $M$ be a nondeterministic oracle Turing machine running in time at most $T \ge 1$ on input $x$, and suppose $M^O(x)$ rejects. Suppose there exist $m = 2T + 2$ nonempty $y$-valid subsets $S_1, S_2, \dots, S_m \subseteq W$ with pairwise disjoint $y$-coordinate sets $Y(S_1), \dots, Y(S_m)$ such that $M^{O \cup \widehat{S}_j}(x)$ accepts for every $j \in \{1, \dots, m\}$. Then there exist distinct indices $a, b \in \{1, \dots, m\}$ and two **distinct** accepting computation paths $p_a \neq p_b$ of $M^{O \cup \widehat{S}_a \cup \widehat{S}_b}(x)$ such that:*
1. *$S_a \cup S_b$ is $y$-valid (and $Y(S_a \cup S_b)$ is disjoint from $Y(C)$);*
2. *the total number of length-$(2n+1)$ queries made along $p_a$ and $p_b$ combined is at most $2T$; and*
3. *both $p_a$ and $p_b$ remain valid accepting paths of $M^{O'}(x)$ for every oracle $O'$ agreeing with $O \cup \widehat{S}_a \cup \widehat{S}_b$ on all queries of length $\le T$ made along $p_a$ and $p_b$.*

*Proof.* For each $j \in \{1, \dots, m\}$, fix one accepting computation path $p_j$ of $M^{O \cup \widehat{S}_j}(x)$, and let $Q(p_j)$ denote the set of oracle queries made along $p_j$ (so $|Q(p_j)| \le T$). Define a directed graph $H$ on vertex set $\{1, \dots, m\}$ with a directed edge $j \to j'$ ($j \neq j'$) whenever $Q(p_j) \cap \widehat{S}_{j'} \neq \emptyset$.

Because $Y(S_1), \dots, Y(S_m)$ are pairwise disjoint, the string sets $\widehat{S}_1, \dots, \widehat{S}_m$ are pairwise disjoint. Therefore each query $q \in Q(p_j)$ belongs to $\widehat{S}_{j'}$ for at most one index $j'$, so every vertex $j$ of $H$ has out-degree at most $|Q(p_j)| \le T$. Hence the total number of directed edges in $H$ is at most $mT = (2T + 2)T = 2T^2 + 2T$, whereas the number of unordered pairs of distinct vertices is
$$\binom{m}{2} = \frac{(2T + 2)(2T + 1)}{2} = 2T^2 + 3T + 1 > 2T^2 + 2T.$$
By the pigeonhole principle, there exist distinct indices $a, b \in \{1, \dots, m\}$ with neither $a \to b$ nor $b \to a$ in $H$, i.e., $Q(p_a) \cap \widehat{S}_b = \emptyset$ and $Q(p_b) \cap \widehat{S}_a = \emptyset$.

Now consider the oracle $O_{a,b} := O \cup \widehat{S}_a \cup \widehat{S}_b$:
- Since $S_a, S_b \subseteq W$ are $y$-valid with $Y(S_a) \cap Y(S_b) = \emptyset$, their union $S_a \cup S_b$ is $y$-valid with $Y(S_a \cup S_b) \cap Y(C) = \emptyset$.
- Because $O_{a,b}$ differs from $O \cup \widehat{S}_a$ only on $\widehat{S}_b$, and $Q(p_a) \cap \widehat{S}_b = \emptyset$, every oracle query along $p_a$ receives the identical answer under $O_{a,b}$ as under $O \cup \widehat{S}_a$; thus $p_a$ is a valid accepting path of $M^{O_{a,b}}(x)$. Symmetrically, $Q(p_b) \cap \widehat{S}_a = \emptyset$ implies $p_b$ is a valid accepting path of $M^{O_{a,b}}(x)$.
- Finally, $p_a \neq p_b$: if $p_a = p_b$, then $Q(p_a) \cap \widehat{S}_a = Q(p_b) \cap \widehat{S}_a = \emptyset$, so every query along $p_a$ would receive the same answer under $O$ as under $O \cup \widehat{S}_a$, making $p_a$ an accepting path of $M^O(x)$, contradicting that $M^O(x)$ rejects.
- Claims (2) and (3) follow immediately from $|Q(p_a)|, |Q(p_b)| \le T$ and the determinism of each fixed computation path given its oracle answers. $\square$

---

## 4. Construction of the Oracle $A$

Fix any unbounded nondecreasing function $f : \mathbb{N} \to \mathbb{N}$. We construct $A \subseteq \{0,1\}^*$ in stages $i = 1, 2, \dots$, maintaining:
- a strictly increasing sequence of diagonalization lengths $n_1 < n_2 < \dots$, with stage horizons $p_i(n_i) = n_i^{i + 2} + i + 2$;
- activation thresholds $m_1 := 0$ and $m_e := p_{e - 1}(n_{e - 1})$ for $e \ge 2$ (a coding string $c(e, x)$ is called **active** iff $L(e, x) > m_e$; every inactive coding string and every non-coding string starting with `1` is permanently excluded from $A$);
- a growing set $\mathcal{D} \subseteq \mathbb{Z}_{\ge 1}$ of **permanently disqualified** machine indices (initially $\mathcal{D}_0 := \emptyset$).

All strings starting with `0` that do not have the form $0yz$ with $|y| = |z| = n_i$ for some $i \ge 1$ are permanently excluded from $A$.

### Stage $i$ ($i \ge 1$)

**Parameters and Choice of $n_i$.**
Set the number of strata and stratum budgets:
$$D := \lfloor \log_2(i + 2) \rfloor, \qquad K_d := (2i + 1)^{D - d} \quad (d = 0, 1, \dots, D).$$
Note that $D \ge 1$, $2^{D + 1} \ge i + 3$, $K_D = 1$, and $K_0 = (2i + 1)^D$. Choose an integer $n = n_i$ sufficiently large so that:
1. $n_1 \ge 16$, and for $i \ge 2$, $n_i > p_{i - 1}(n_{i - 1})$ (so $2n_i + 1 > p_{i - 1}(n_{i - 1})$);
2. $n_i \ge \max(6, i + 3)$ (so $(2n_i + 1)^2 < p_i(n_i) < (2n_i + 1)^{2^{D + 1}}$);
3. $f(n_i) \ge (2i + 1)^D = K_0$ (possible because $f$ is unbounded); and
4. $(i + 1) \cdot p_i(n_i) \cdot K_1 < 2^{n_i}$ (possible because $i, D, K_1$ are independent of $n_i$ and $p_i(n_i)$ is polynomial in $n_i$).

**Step 0 (Gap-Region Coding Before Stage $i$).**
Define the lower threshold $\ell_{\mathrm{prev}} := 0$ if $i = 1$, and $\ell_{\mathrm{prev}} := p_{i - 1}(n_{i - 1})$ if $i \ge 2$. Every string in $A$ of length $\le \ell_{\mathrm{prev}}$ has already been fixed in Stages $1, \dots, i - 1$. All non-coding strings of length in $(\ell_{\mathrm{prev}}, (2n_i + 1)^2) \setminus \{2n_i + 1\}$ (including all diagonalizing strings of odd length $\neq 2n_i + 1$) are set to $0$ in $A$.
Now consider all coding strings $c(e, x)$ of length $L(e, x) \in (\ell_{\mathrm{prev}}, (2n_i + 1)^2)$ in **nondecreasing order of length $L(e, x)$**:
- If $e > i$: because $n_i$ has been chosen with $p_i(n_i) > (2n_i + 1)^2$ and subsequent stages satisfy $n_1 < n_2 < \dots$, every $e > i$ will have activation threshold $m_e = p_{e - 1}(n_{e - 1}) \ge p_i(n_i) > (2n_i + 1)^2 > L(e, x)$, so $c(e, x)$ is inactive; set $A(c(e, x)) := 0$.
- If $1 \le e \le i$: note that $m_e \le \ell_{\mathrm{prev}} < L(e, x)$ (for $e = i$ when $i \ge 2$, $m_i = p_{i-1}(n_{i-1}) = \ell_{\mathrm{prev}}$; for $e = 1$, $m_1 = 0$), so $c(e, x)$ is active! Because $T_e(x) = \sqrt{L(e, x)} < 2n_i + 1$ and $T_e(x) < L(e, x)$, every query made by $M_e(x)$ has length strictly less than both $2n_i + 1$ and $L(e, x)$ (in particular, coding strings of the same length $L(e, x)$ cannot query one another), hence is already fixed in $A$. Set:
  $$A(c(e, x)) := \begin{cases} 1 & \text{if } M_e^A(x) \text{ accepts,} \\ 0 & \text{otherwise.} \end{cases}$$
Let $A_{< i}$ denote the resulting completely fixed oracle on all strings of length $< 2n_i + 1$ together with all coding strings of length $< (2n_i + 1)^2$ (Stratum $0$).

**Strata Partition for Stage $i$.**
For each $d \in \{1, 2, \dots, D\}$, define the active Stratum-$d$ coding set:
$$\mathcal{C}_d := \bigl\{ c(e, x) : 1 \le e \le i,\; (2n + 1)^{2^d} \le L(e, x) < (2n + 1)^{2^{d + 1}},\; L(e, x) \le p_i(n) \bigr\}.$$
Every coding string $c(e, x)$ of length in $[(2n+1)^2, p_i(n)]$ with $e > i$ has $L(e, x) \le p_i(n) \le m_e$ and is permanently fixed to $0$ in $A$. Every $c(e, x)$ with $1 \le e \le i$ and $L(e, x) \in [(2n+1)^2, p_i(n)]$ is active (since $m_e \le \ell_{\mathrm{prev}} < (2n+1)^2$) and belongs to a unique stratum $\mathcal{C}_d$ ($1 \le d \le D$), because $(2n+1)^{2^{D+1}} > p_i(n)$. Moreover, for every $c(e, x) \in \mathcal{C}_d$,
$$T_e(x) = \sqrt{L(e, x)} < \min\bigl((2n + 1)^{2^d},\; p_i(n)\bigr),$$
so every coding string queried by $M_e(x)$ lies in Stratum $0$ (already in $A_{< i}$) or in $\mathcal{C}_1 \cup \dots \cup \mathcal{C}_{d - 1}$ (or is inactive and fixed to $0$).

**Steps $1, \dots, D$ (Bottom-Up Strata Stabilization).**
Initialize:
$$C_0 := \emptyset, \qquad U_0 := \{0,1\}^n \times \{0,1\}^n, \qquad \mathcal{D} := \mathcal{D}_{i - 1}, \qquad \alpha_0 := \emptyset$$
(where $\alpha_d : \mathcal{C}_1 \cup \dots \cup \mathcal{C}_d \to \{0, 1\}$ will hold the permanently committed truth values for Strata $1, \dots, d$). For any $y$-valid $C \subseteq \{0,1\}^n \times \{0,1\}^n$ and table $\alpha_{d-1}$, let $O(C, \alpha_{d-1})$ denote the oracle that agrees with $A_{< i}$ below $2n + 1$ and on Stratum $0$, equals $\widehat{C}$ on length $2n + 1$, agrees with $\alpha_{d-1}$ on $\mathcal{C}_1 \cup \dots \cup \mathcal{C}_{d-1}$, and is $0$ everywhere else on lengths $\le p_i(n)$.

For $d = 1, 2, \dots, D$ in order:
1. Set $C := C_{d - 1}$ and $U := U_{d - 1}$.
2. **Pass loop (within Stratum $d$):** Initialize working pool $W := U$. Iterate over all $c(e, x) \in \mathcal{C}_d$ with $e \notin \mathcal{D}$ (in lexicographical order):
   - **Case A ($M_e^{O(C, \alpha_{d-1})}(x)$ accepts):**
     Fix one accepting path $p_0$ of $M_e^{O(C, \alpha_{d-1})}(x)$, and delete from $W$ all pairs $(y, z)$ such that $0yz \in Q(p_0)$ (at most $T_e(x)$ individual pairs).
   - **Case B ($M_e^{O(C, \alpha_{d-1})}(x)$ rejects):**
     Greedily construct a maximal sequence of nonempty $y$-valid subsets $S_1, S_2, \dots, S_m \subseteq W$ (stopping early if $m = 2 T_e(x) + 2$) such that each $|S_j| \le K_d$, the $y$-coordinate sets $Y(S_1), \dots, Y(S_m)$ are pairwise disjoint, and $M_e^{O(C \cup S_j, \alpha_{d-1})}(x)$ accepts for every $j \in \{1, \dots, m\}$.
     - **Subcase B1 ($m = 2 T_e(x) + 2$ — Permanent Disqualification):**
       Apply Lemma 2 (with $O = O(C, \alpha_{d-1})$ and $T = T_e(x)$) to obtain distinct $a, b$ and two distinct accepting paths $p_a \neq p_b$ of $M_e^{O(C \cup S_a \cup S_b, \alpha_{d-1})}(x)$. Permanently update:
       - $C \leftarrow C \cup S_a \cup S_b$;
       - $\mathcal{D} \leftarrow \mathcal{D} \cup \{e\}$;
       - remove from $U$ all pairs $(y, z)$ with $y \in Y(S_a \cup S_b)$ and all individual pairs $(y, z)$ with $0yz \in Q(p_a) \cup Q(p_b)$.

       **Abort the current pass and restart Step 2 of Stratum $d$** (with the updated $C, U, \mathcal{D}$).
     - **Subcase B2 ($m \le 2 T_e(x) + 1$ — Local Stabilization):**
       Remove from $W$ all pairs $(y, z)$ with $y \in Y(S_1) \cup \dots \cup Y(S_m)$ (at most $(2 T_e(x) + 1) K_d$ distinct $y$-coordinates).
3. When a full pass of Step 2 completes with **no** Subcase B1 disqualification, finalize Stratum $d$:
   - Set $C_d := C$ and $U_d := W$.
   - Extend $\alpha_{d-1}$ to $\alpha_d$ by setting, for every $c(e, x) \in \mathcal{C}_d$:
     $$\alpha_d(c(e, x)) := \begin{cases} 1 & \text{if } e \notin \mathcal{D} \text{ and } M_e^{O(C_d, \alpha_{d-1})}(x) \text{ accepts,} \\ 0 & \text{otherwise.} \end{cases}$$

**Step $D + 1$ (Diagonalizing Against $D_i$).**
Let $O_D := O(C_D, \alpha_D)$ (which fixes all bits of length $\le p_i(n)$). Pick any string $y^* \in \{0,1\}^n$ such that $y^*$ was never removed as a full $y$-coordinate from $U_D$ (we prove below that many such $y^*$ exist, each with $> p_i(n)$ witnesses $z$ having $(y^*, z) \in U_D$). Run $D_i^{O_D}(y^*)$:
- **If $D_i^{O_D}(y^*)$ accepts:** set $C_{\mathrm{final}}^{(i)} := C_D$ (so $y^* \notin Y(C_{\mathrm{final}}^{(i)})$).
- **If $D_i^{O_D}(y^*)$ rejects:** choose a witness $z^* \in \{0,1\}^n$ with $(y^*, z^*) \in U_D$ such that $D_i^{O_D}(y^*)$ does not query $0 y^* z^*$, and set $C_{\mathrm{final}}^{(i)} := C_D \cup \{(y^*, z^*)\}$.

Finally, permanently commit Stage $i$'s bits to $A$:
- At length $2n + 1$: $A \cap \{0,1\}^{2n+1} := \widehat{C_{\mathrm{final}}^{(i)}}$;
- At lengths in $(2n + 1, (2n + 1)^2)$: $A$ retains $A_{< i}$ (the Stratum-$0$ coding values fixed in Step 0, and $0$ on all other strings of these lengths);
- At lengths in $[(2n+1)^2, p_i(n)]$: $A(c(e, x)) := \alpha_D(c(e, x))$ for all $c(e, x) \in \mathcal{C}_1 \cup \dots \cup \mathcal{C}_D$, and $0$ on all other strings of length in $[(2n+1)^2, p_i(n)]$;
- Set $\mathcal{D}_i := \mathcal{D}$, and proceed to Stage $i + 1$.

---

## 5. Correctness Proof

We verify termination, pool non-emptiness, sparsity, $y$-validity (`UP^A`), diagonalization (`S_A \notin P^A`), and exact coding (`UE^A = E^A`). Fix any stage $i \ge 1$ with $n = n_i$.

### Lemma 3 (Termination, Exact Budget Telescoping, and Sparsity)
1. *Every Stratum $d \in \{1, \dots, D\}$ terminates after at most $i + 1$ passes, and the total number of disqualifications (Subcase B1 events) across all strata $1, \dots, D$ of Stage $i$ is at most $i$.*
2. *For every $d \in \{0, 1, \dots, D\}$, the total number of pairs committed after Stratum $d$ finishes satisfies*
   $$|C_{\mathrm{final}}^{(i)} \setminus C_d| \le 1 + \sum_{m = d + 1}^{D} 2i K_m = (2i + 1)^{D - d} = K_d.$$
   *In particular, $|S_A^{=n_i}| = |C_{\mathrm{final}}^{(i)}| \le K_0 = (2i + 1)^D \le f(n_i)$.*
3. *At every moment during Step 2 of Stratum $d \in \{1, \dots, D\}$ while testing an active machine $e \notin \mathcal{D}$, for every lower stratum $j \in \{1, \dots, d - 1\}$ and every $S_a, S_b \subseteq W$ of size $\le K_d$, we have:*
   $$|(C \setminus C_j) \cup S_a| \le |(C \setminus C_j) \cup S_a \cup S_b| < K_j.$$

*Proof.*
(1) Every Subcase B1 event adds a previously active index $e \in \{1, \dots, i\} \setminus \mathcal{D}$ permanently to $\mathcal{D}$. Since there are only $i$ indices in $\{1, \dots, i\}$, at most $i$ disqualifications can occur across all strata of Stage $i$ combined, so each Stratum $d$ executes at most $i$ aborted passes plus $1$ final pass.

(2) In each Stratum $m \in \{d+1, \dots, D\}$, at most $i$ disqualifications occur and each adds $|S_a \cup S_b| \le 2 K_m$ pairs to $C$; Step $D + 1$ adds at most $1$ pair $(y^*, z^*)$. Therefore:
$$|C_{\mathrm{final}}^{(i)} \setminus C_d| \le 1 + \sum_{m = d + 1}^{D} 2i K_m = 1 + 2i \sum_{r = 0}^{D - d - 1} (2i + 1)^r = 1 + \bigl((2i + 1)^{D - d} - 1\bigr) = (2i + 1)^{D - d} = K_d.$$
Setting $d = 0$ gives $|C_{\mathrm{final}}^{(i)}| \le K_0 = (2i + 1)^D \le f(n_i)$ by Condition (3) on $n_i$.

(3) While testing an active index $e \in \{1, \dots, i\} \setminus \mathcal{D}$ inside Stratum $d$, at most $i - 1$ disqualifications have occurred so far in Stratum $d$ (since $e \notin \mathcal{D}$), so $|C \setminus C_{d-1}| \le 2(i - 1) K_d$. Adding $S_a \cup S_b$ of size $\le 2 K_d$ gives $|(C \setminus C_{d-1}) \cup S_a \cup S_b| \le 2i K_d$. Including at most $2i K_m$ pairs from each Stratum $m \in \{j+1, \dots, d-1\}$ yields:
$$|(C \setminus C_j) \cup S_a \cup S_b| \le \sum_{m = j + 1}^{d} 2i (2i + 1)^{D - m} = (2i + 1)^{D - j} - (2i + 1)^{D - d} < K_j. \quad \square$$

### Lemma 4 (Pool Non-Emptiness, $y$-Validity, and Diagonalization)
1. *Every $C_d$ ($0 \le d \le D$) and $C_{\mathrm{final}}^{(i)}$ is $y$-valid (hence $S_A \in \mathrm{UP}^A$).*
2. *In Step $D + 1$, there exists a string $y^* \in \{0,1\}^n$ not among the full $y$-coordinates removed from $U_D$, and for every such $y^*$ there are strictly more than $p_i(n)$ witnesses $z \in \{0,1\}^n$ with $(y^*, z) \in U_D$. Hence Step $D + 1$ always succeeds.*
3. *Under the final oracle $A$, $D_i^A(y^*) \neq S_A(y^*)$ (hence $S_A \notin \mathrm{P}^A$).*

*Proof.*
(1) By induction across all commitments: $C_0 = \emptyset$ is $y$-valid and $Y(C_0)$ is disjoint from $Y(U_0)$. Whenever pairs $S$ are committed to $C$ (either $S_a \cup S_b$ in Subcase B1 or $\{(y^*, z^*)\}$ in Step $D+1$), $S \subseteq W \subseteq U$ is $y$-valid and hence $Y(S)$ is disjoint from $Y(C)$, and all pairs with $y \in Y(S)$ are immediately deleted from $U$ (hence from all subsequent $U_{d'}$). Thus $C_{\mathrm{final}}^{(i)}$ is $y$-valid. Since $S_A^{=n} = Y(C_{\mathrm{final}}^{(i)})$ for $n = n_i$ and $S_A^{=m} = \emptyset$ for $m \notin \{n_i\}$, the NTM guessing $z \in \{0,1\}^{|y|}$ and checking $0yz \in A$ has at most $1$ accepting path on every $y$, so $S_A \in \mathrm{UP}^A$.

(2) Notice that when Step 2 of Stratum $d$ aborts and restarts, the working pool $W$ is reset to $U$, so Case-A and Subcase-B2 deletions from aborted passes are discarded; only (i) permanent Subcase-B1 deletions from $U$ (at most $i$ events across the whole stage) and (ii) deletions from the single final pass of each Stratum $d \in \{1, \dots, D\}$ survive into $U_D$.

By Lemma 1(4) with $B = p_i(n) \ge 8$, the total number of active coding strings across Strata $1, \dots, D$ is $N_{\mathrm{tot}} := \sum_{d=1}^D |\mathcal{C}_d| \le \frac{i}{4}\sqrt{p_i(n)}$, and every $c(e, x) \in \mathcal{C}_1 \cup \dots \cup \mathcal{C}_D$ has $T_e(x) \le \sqrt{p_i(n)}$.
- **Full $y$-coordinates removed before $U_D$:** At most $i \cdot 2 K_1$ from Subcase-B1 commitments, plus at most $\sum_{d=1}^D |\mathcal{C}_d| \cdot (2\sqrt{p_i(n)} + 1) K_d \le N_{\mathrm{tot}} \cdot 3\sqrt{p_i(n)} K_1 \le \frac{3i}{4} p_i(n) K_1$ from Subcase-B2 in final passes. Total:
  $$Y_{\mathrm{del}} \le 2i K_1 + \frac{3i}{4} p_i(n) K_1 \le i \cdot p_i(n) \cdot K_1 < 2^n$$
  (using $p_i(n) \ge 8$ and Condition (4) on $n_i$). Hence at least one $y^* \in \{0,1\}^n$ survives untouched as a $y$-coordinate.
- **Individual pairs $(y, z)$ removed before $U_D$:** At most $i \cdot 2\sqrt{p_i(n)}$ from freezing $Q(p_a) \cup Q(p_b)$ in Subcase B1, plus at most $N_{\mathrm{tot}} \cdot \sqrt{p_i(n)} \le \frac{i}{4} p_i(n)$ from freezing $Q(p_0)$ in Case A of final passes. Total across all $y \in \{0,1\}^n$ combined:
  $$P_{\mathrm{del}} \le 2i\sqrt{p_i(n)} + \frac{i}{4} p_i(n) \le i \cdot p_i(n)$$
  (since $\sqrt{p_i(n)} \ge \sqrt{6^3 + 3} > 3 > \frac{8}{3}$). Thus for any surviving $y^*$, the number of witnesses $z$ with $(y^*, z) \in U_D$ is at least $2^n - P_{\mathrm{del}} \ge 2^n - i \cdot p_i(n) > p_i(n)$ by Condition (4) on $n_i$ (as $K_1 \ge 1$).

(3) Every query made by $D_i(y^*)$ has length at most $p_i(n)$. By construction, the final oracle $A$ agrees identically with $O_D = O(C_D, \alpha_D)$ on all strings of length $\le p_i(n)$ except possibly the single string $0 y^* z^*$ (when $D_i^{O_D}(y^*)$ rejects), which was explicitly chosen NOT to be queried by $D_i^{O_D}(y^*)$. No subsequent stage $j > i$ modifies any oracle bit of length $\le p_i(n)$ (since $2n_j + 1 > p_{j-1}(n_{j-1}) \ge p_i(n_i)$ and all Stage-$j$ coding strings have length $> p_i(n_i)$). Hence $D_i^A(y^*) = D_i^{O_D}(y^*) \neq S_A(y^*)$. Since every machine in $\mathrm{P}^A$ equals $D_i^A$ for some $i \ge 1$, $S_A \notin \mathrm{P}^A$. $\square$

### Lemma 5 (Strata Invariance, Permanent Disqualification, and $\mathrm{UE}^A = \mathrm{E}^A$)
1. *(Permanent disqualification soundness)* *If $e \in \mathcal{D}_i$ at the end of some Stage $i$, then there exists an input $x_e$ on which $M_e^A(x_e)$ has at least two distinct accepting paths (hence $M_e^A$ is not unambiguous relative to $A$).*
2. *(Exact coding for unambiguous machines)* *If $M_e^A$ is unambiguous on all inputs relative to $A$, then $e \notin \bigcup_{i \ge 1} \mathcal{D}_i$, and for every $x \in \{0,1\}^*$ with $L(e, x) > m_e$,*
   $$A(c(e, x)) = 1 \iff M_e^A(x) \text{ accepts.}$$
3. *Consequently, $\mathrm{UE}^A = \mathrm{E}^A$.*

*Proof.*
(1) Suppose $e$ is first added to $\mathcal{D}$ during Subcase B1 of Stratum $d \in \{1, \dots, D\}$ in some Stage $i$, on input $x_e$ with $c(e, x_e) \in \mathcal{C}_d$. By Lemma 2, $M_e^{O(C \cup S_a \cup S_b, \alpha_{d-1})}(x_e)$ has two distinct accepting paths $p_a \neq p_b$, and every query along $p_a$ and $p_b$ has length $\le T_e(x_e) < \min((2n_i + 1)^{2^d}, p_i(n_i))$. Let us check that the final oracle $A$ agrees with $O(C \cup S_a \cup S_b, \alpha_{d-1})$ on every query $q \in Q(p_a) \cup Q(p_b)$:
- If $|q| < 2n_i + 1$: $A(q) = A_{< i}(q)$ (never altered in Stages $\ge i$).
- If $|q| = 2n_i + 1$: if $q \in \widehat{C \cup S_a \cup S_b}$, then $q \in \widehat{C_{\mathrm{final}}^{(i)}} \subseteq A$ permanently; if $q \notin \widehat{C \cup S_a \cup S_b}$ and $q = 0yz$, then $(y, z)$ was immediately removed from $U$ (hence never added to $C_{\mathrm{final}}^{(i)}$), so $q \notin A$ permanently; if $q$ starts with `1`, it has odd length $2n_i + 1$ and is non-coding, so $q \notin A$ in both oracles.
- If $2n_i + 1 < |q| \le T_e(x_e)$: since $|q| < \min((2n_i + 1)^{2^d}, p_i(n_i))$, if $q$ is a Stratum-$0$ coding string then $A(q) = A_{< i}(q)$; if $q \in \mathcal{C}_1 \cup \dots \cup \mathcal{C}_{d-1}$ then $A(q) = \alpha_D(q) = \alpha_{d-1}(q)$ (since $\alpha$ is never overwritten once Stratum $d-1$ finishes); otherwise $q$ is non-coding or inactive, so $A(q) = 0$ in both oracles.
- No subsequent Stage $j > i$ modifies any bit at length $\le p_i(n_i)$.

Hence by Lemma 2(3), both $p_a$ and $p_b$ remain valid, distinct accepting paths of $M_e^A(x_e)$.

(2) Suppose $M_e^A$ is unambiguous on all inputs relative to $A$. By (1), $e \notin \mathcal{D}_i$ for every $i \ge 1$. Now let $x \in \{0,1\}^*$ satisfy $L(e, x) > m_e$. Because the intervals $(0, (2n_1+1)^2)$, $[(2n_i+1)^2, p_i(n_i)]$, and $(p_i(n_i), (2n_{i+1}+1)^2)$ partition $\mathbb{Z}_{\ge 1}$:
- **Gap case ($L(e, x) \in (\ell_{\mathrm{prev}}, (2n_i + 1)^2)$ for some $i \ge 1$):** Since $L(e, x) > m_e$ and $m_{e'} \ge p_i(n_i) > (2n_i + 1)^2$ for all $e' > i$, we have $1 \le e \le i$, so Step 0 of Stage $i$ directly evaluated $M_e^A(x)$ on the already-finalized prefix of $A$ below $\min(2n_i + 1, L(e, x))$ and set $A(c(e, x)) = 1 \iff M_e^A(x)$ accepts.
- **Stage-$i$ Stratum-$d$ case ($c(e, x) \in \mathcal{C}_d$ for some $i \ge 1, 1 \le d \le D$):** Note that $1 \le e \le i$ (since $L(e, x) > m_e$) and $e \notin \mathcal{D}_i$, so $c(e, x)$ was processed in the final (non-disqualifying) pass of Stratum $d$ at Stage $i$ and received bit $b := \alpha_d(c(e, x)) = A(c(e, x))$. Notice that every query made by $M_e(x)$ has length $\le T_e(x) < \min((2n_i + 1)^{2^d}, p_i(n_i))$, so on all queries of $M_e(x)$, the final oracle $A$ is **literally identical** to $O(C_{\mathrm{final}}^{(i)}, \alpha_{d-1})$. Let $S_{\mathrm{after}} := C_{\mathrm{final}}^{(i)} \setminus C_d$. By construction, every pair committed after Stratum $d$ comes from $U_d$, so $S_{\mathrm{after}} \subseteq U_d$ is $y$-valid (Lemma 4(1)), and by Lemma 3(2), $|S_{\mathrm{after}}| \le K_d$.
  - If $b = 1$: in Case A of Stratum $d$'s final pass, an accepting path $p_0$ of $M_e^{O(C_d, \alpha_{d-1})}(x)$ had all its length-$(2n_i+1)$ queries outside $\widehat{C_d}$ removed from $U_d$. Hence $Q(p_0) \cap \widehat{S_{\mathrm{after}}} = \emptyset$, so $p_0$ remains an accepting path of $M_e^{O(C_{\mathrm{final}}^{(i)}, \alpha_{d-1})}(x) = M_e^A(x)$, giving $M_e^A(x) = 1 = A(c(e, x))$.
  - If $b = 0$: in Subcase B2 of Stratum $d$'s final pass, we extracted a maximal $y$-disjoint family $S_1, \dots, S_m \subseteq W$ ($m \le 2 T_e(x) + 1$) of nonempty $y$-valid subsets of size $\le K_d$ causing acceptance, and deleted all pairs with $y \in Y(S_1) \cup \dots \cup Y(S_m)$ from $W$. Because $W$ only shrinks during the remainder of Stratum $d$'s final pass, the resulting pool satisfies $U_d \subseteq W_{\text{after } c(e, x)}$. By maximality, **no** nonempty $y$-valid subset $S \subseteq U_d$ of size $\le K_d$ makes $M_e^{O(C_d \cup S, \alpha_{d-1})}(x)$ accept (and for $S = \emptyset$, $M_e^{O(C_d, \alpha_{d-1})}(x)$ rejects by Case B). Since $S_{\mathrm{after}} \subseteq U_d$ is $y$-valid with $|S_{\mathrm{after}}| \le K_d$, $M_e^{O(C_{\mathrm{final}}^{(i)}, \alpha_{d-1})}(x) = M_e^A(x)$ rejects, giving $M_e^A(x) = 0 = A(c(e, x))$.

(3) $\mathrm{E}^A \subseteq \mathrm{UE}^A$ holds trivially for every oracle $A$. Conversely, let $L \in \mathrm{UE}^A$. By §2.2 there exists $e \ge 1$ such that $M_e^A$ is unambiguous on all inputs and $L = L(M_e^A)$. By (2), $A(c(e, x)) = 1 \iff x \in L$ for every $x$ with $L(e, x) > m_e$. Since $m_e$ is a fixed constant depending only on $e$, only finitely many inputs $x$ satisfy $L(e, x) \le m_e$; hardcoding $L$ on those finitely many inputs and querying $c(e, x)$ (computable in time $O(L(e, x)) = O(2^{2e|x|+2e+4}) = 2^{O(|x|)}$) for all remaining inputs decides $L$ in $\mathrm{E}^A$. Thus $\mathrm{UE}^A = \mathrm{E}^A$. $\square$

### Proof of Theorem 1
Combining Lemma 3(2) (sparsity $|S_A^{=n}| \le f(n)$), Lemma 4(1) ($S_A \in \mathrm{UP}^A$), Lemma 4(3) ($S_A \notin \mathrm{P}^A$), and Lemma 5(3) ($\mathrm{UE}^A = \mathrm{E}^A$) completes the proof of Theorem 1. $\square$

---

## 6. Verification Artifacts

The accompanying exact-arithmetic, zero-floating-point verification script `verify.py` verifies:
1. **Suite 1 (Pairing, Injectivity, and Coding Geometry):** Checks $e = \langle m, c \rangle \ge c$ (exact bijection on all $465$ values $1 \le e \le 465$), exact length $L(e, x) = (T_e(x))^2 > e + |x| + 3$, bijective encoding/decoding of $75$ concrete coding strings $c(e, x)$ up to length $2^{18}$, and disjointness from $0yz$.
2. **Suite 2 (Exact Telescoping Strata & Parameter Audit):** Verifies $D = \lfloor \log_2(i+2) \rfloor$, exact identity $1 + \sum_{m=d+1}^D 2i K_m = K_d$, intermediate bound $\sum_{m=j+1}^d 2i K_m < K_j$, exact active-string count $N_{\mathrm{tot}} \le \frac{i}{4}\sqrt{p_i(n)}$, pool inequalities in Lemma 4(2), and concrete stage lengths $n_1, \dots, n_4$ satisfying all four conditions for $f(n) = n$ and $\lfloor \log_2 n \rfloor$ (plus $n_1 = 256$ for $\lfloor \log_2 \log_2 n \rfloor$).
3. **Suite 3 ($y$-Disjoint Turán Non-Interference Lemma):** Verifies that every out-degree-$\le T$ digraph on $2T + 2$ vertices has an independent pair (and tightness at $2T + 1$ via regular tournaments) for $T = 1, \dots, 20$.
4. **Suite 4 (End-to-End Concrete 2-Stratum Adaptive Oracle Simulation):** Runs the exact Stage-$i$ bottom-up algorithm ($D = 2$, Stratum 1 + Stratum 2 + diagonalizer $D_i(y^*)$) on a concrete finite universe with adversarial nondeterministic Stratum-1 machines (including a pair-detector rejecting size $0, 1$ and accepting size $2$, a singleton detector, a Case-A acceptor, and a rare-singleton machine) and adaptive Stratum-2 machines querying Stratum-1 codes, confirming all five final invariants ($y$-validity, sparsity $\le K_0$, disqualification soundness $\ge 2$ paths on final $A$, exact coding accuracy for every surviving machine on final $A$, and $D_i^A(y^*) \neq S_A(y^*)$).
5. **Suite 5 (Allender 1991 Constant-Sparse Boundary Check):** Verifies the exact binomial transition $\binom{s}{k}$ underlying Allender's $O(1)$-sparse upward separation (`All91` Thm. 13) vs. our sharp super-constant counter-oracle.
