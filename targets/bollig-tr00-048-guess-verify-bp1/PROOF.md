# Resolution: Exponential Separation Between Unrestricted $\lor$-$\mathrm{BP1}$ and Guess-and-Verify $\mathrm{BP1}$ (Bollig 2000 / ECCC TR00-048)

**Target:** Beate Bollig, *"Restricted Nondeterministic Read-Once Branching Programs and an Exponential Lower Bound for Integer Multiplication"*, Electronic Colloquium on Computational Complexity, Report No. 48 (2000), `ECCC TR00-048` (`tools/.arxiv_cache/eccc/tr00-048.txt`); conference version *MFCS 2000*, LNCS 1893, `doi:10.1007/3-540-44612-5_18`; journal version *RAIRO — Theoretical Informatics and Applications* **35**(2):149–162 (2001), `doi:10.1051/ita:2001113`.

**Primary Open Problem (`tr00-048.txt`, §1 *"Introduction and Results"*, p. 4, lines 155–164; trimmed in *RAIRO-ITA* 2001, p. 152):**

> *"A nondeterministic Turing machine can be simulated in polynomial time by a so-called guess-and-verify machine. It is an open question whether the analogous simulation exists in the context of space-bounded computation. Sauerhoff [19] has given a negative answer to this question for OR-OBDDs. The requirement that all nondeterministic nodes are at the top of the OBDD may blow-up the size exponentially. The question is still open for OR-BP1s and seems to be difficult to answer. The known lower bound techniques for OR-BP1s are not subtle enough to prove exponential lower bounds on the size of guess-and-verify BP1s for functions representable by OR-BP1s of polynomial size."*

**Companion Open Problem (`tr00-048.txt`, §2, p. 8, lines 401–402; verbatim in *RAIRO-ITA* 2001, p. 157):**

> *"But until now no function with polynomial size for OR-BP1s but exponential size for PBDDs with a polynomial number of parts is known."*

**Verdict:** **NEGATIVE ANSWER (EXPONENTIAL SEPARATION).** We construct an explicit family of Boolean functions $\{f_N : \{0,1\}^N \to \{0,1\}\}_{N \ge 512}$ computable by syntactic $\lor$-$\mathrm{BP1}$s (`nFBDD`s) of **linear size** strictly less than $8N$ (a fortiori $\le 9N$) such that **every guess-and-verify $\mathrm{BP1}$** computing $f_N$ — allowing an arbitrary top guessing DAG (not merely a tree), arbitrary node sharing across deterministic branches, arbitrary polynomial or subexponential branching factor $R$, and syntactic or semantic deterministic read-once verifiers — requires total size
$$S > \frac{1}{3} \cdot 2^{\frac{1}{20} N^{1/3}} = 2^{\Omega(N^{1/3})}.$$
In fact, every disjunction $\bigvee_{r=1}^R B_r$ of deterministic $\mathrm{BP1}$s of maximum size $S_{\max}$ computing $f_N$ satisfies $R \cdot S_{\max} > \frac{1}{7} \cdot 2^{\frac{1}{10} N^{1/3}}$. As immediate corollaries, we obtain:
1. **PBDDs with unbounded polynomial number of parts** computing $f_N$ require total size $S > \frac{1}{7} \cdot 2^{\frac{1}{10} N^{1/3}}$, settling Bollig's companion question (`tr00-048.txt`, §2, p. 8).
2. **One-sided-error randomized $\mathrm{BP1}$s** (distributions over deterministic $\mathrm{BP1}$s of size $\le S$ with zero false positives and acceptance probability $\ge \varepsilon$ on every $1$-input of $f_N$) satisfy $S / \varepsilon > \frac{1}{7} \cdot 2^{\frac{1}{10} N^{1/3}}$, separating $\mathcal{P}(\lor\text{-BP1})$ exponentially from one-sided-error randomized $\mathrm{BP1}$s even for error up to $1 - 2^{-o(N^{1/3})}$.

The proof is completely elementary and self-contained (zero external theorems invoked).

---

## 1. Exact Model Definitions (`TR00-048` Definitions 1–6) and Structural Preliminaries

We follow Bollig (`tr00-048.txt`, §1, Definitions 1–4 and 6; identically *RAIRO-ITA* 2001, Definitions 1–4 and 6) verbatim.

- **Branching program (`BP` / `BDD`, Definition 1):** A directed acyclic graph (DAG) $B$ on variable set $X_N = \{x_1, \dots, x_N\}$ with a single source $s$ and two sinks labeled by the constants $0$ and $1$ (more generally, any finite number of sinks labeled $0$ or $1$). Each non-sink node (decision node) $v$ is labeled by a variable $x_i \in X_N$ and has two outgoing labeled edges $(v, 0, v_0)$ and $(v, 1, v_1)$ (allowing $v_0 = v_1$). At each node $v$, a Boolean function $f_v : \{0,1\}^N \to \{0,1\}$ is defined inductively by $f_v \equiv c$ at a $c$-sink and Shannon's rule $f_v(a) := \overline{a_i} f_{v_0}(a) \lor a_i f_{v_1}(a)$ at a decision node labeled $x_i$. For each input $a \in \{0,1\}^N$, the unique directed path $P(a)$ starting at $s$ that follows the $a_i$-edge at each $x_i$-node until reaching a sink is the *computation path* of $a$, and $f_B(a) = 1$ iff $P(a)$ ends at a $1$-sink. The *size* $|B|$ is the total number of nodes of $B$ (decision nodes plus sinks).
- **Read-once branching program (`BP1` / `FBDD`, Definition 2(i)):** A deterministic BP is *(syntactically) read-once* if each variable $x_i \in X_N$ is tested at most once on every directed path in $B$. It is *semantically read-once* if for every input $a \in \{0,1\}^N$, each variable is tested at most once along the computation path $P(a)$.
- **Nondeterministic read-once branching program ($\lor$-$\mathrm{BP1}$ / `nFBDD`, Definition 3):** A DAG $G$ with a single source $s$, sinks labeled $0$ and $1$, decision nodes labeled by variables in $X_N$ (out-degree $2$, edges labeled $0$ and $1$), and *nondeterministic ($\lor$-)nodes* (out-degree $2$, computing $f_v = f_{v_0} \lor f_{v_1}$), such that every directed path from $s$ to a sink tests each variable $x_i \in X_N$ at most once. Equivalently, $f_G(a) = 1$ iff there exists a directed path from $s$ to a $1$-sink consistent with $a$ at all decision nodes on the path. The size $|G|$ is the total number of nodes (decision nodes, $\lor$-nodes, and sinks).
- **Guess-and-verify $\mathrm{BP1}$ (`tr00-048.txt`, §1, p. 4):** An $\lor$-$\mathrm{BP1}$ $G$ in which all nondeterministic nodes lie at the top, i.e., *no $\lor$-node is reachable by a directed path from any decision node*. Equivalently, $V(G) = V_{\mathrm{guess}} \sqcup V_{\mathrm{det}}$ where $V_{\mathrm{guess}}$ consists of $\lor$-nodes, $V_{\mathrm{det}}$ consists of decision nodes and sinks, and there is no edge from $V_{\mathrm{det}}$ to $V_{\mathrm{guess}}$. (This also subsumes the variant of Sauerhoff [19] in which the top DAG tests auxiliary nondeterministic variables $y_1, \dots, y_k$ — even if $y$-variables are tested multiple times — before entering $V_{\mathrm{det}}$; see Proposition 2.)
- **Ordered BDD (`OBDD`, Definition 4) and Partitioned BDD (`PBDD`, Definition 6):** A $\pi$-OBDD is a deterministic BP whose edges respect a fixed variable ordering $\pi$ on $X_N$ (hence a deterministic $\mathrm{BP1}$). A *$k$-PBDD* consists of $k$ OBDDs $B_1, \dots, B_k$ (possibly with different variable orderings; $k$ may depend on $N$) computing $\bigvee_{r=1}^k B_r$, with size $\sum_{r=1}^k |B_r|$. A *PBDD* is a $k$-PBDD for some $k$.

We begin with three short structural propositions ensuring complete fidelity to all model variants.

### Proposition 1 (Syntactic = Semantic for Deterministic $\mathrm{BP1}$s)
*Let $D$ be any deterministic semantically read-once BP on $X_N$ with source $s$, and let $D'$ be the subgraph induced by all nodes reachable from $s$. Then $D'$ computes the exact same function as $D$, satisfies $|D'| \le |D|$, and is syntactically read-once.*

*Proof.* Every computation path $P(a)$ stays inside $D'$, so $f_{D'} = f_D$ and $|D'| \le |D|$. Suppose for contradiction that $D'$ contains a directed path testing some variable twice. Because every node of $D'$ is reachable from $s$, prefixing that path with a path from $s$ yields a directed path from $s$ testing some variable twice. Choose a shortest directed path
$$s = u_0 \xrightarrow{b_1} u_1 \xrightarrow{b_2} \dots \xrightarrow{b_r} u_r \qquad (r \ge 1)$$
in $D'$ such that $u_0, \dots, u_r$ are decision nodes and the label $x_{u_r}$ already occurs among $\{x_{u_0}, \dots, x_{u_{r-1}}\}$. By minimality of $r$, the variables $x_{u_0}, x_{u_1}, \dots, x_{u_{r-1}}$ are pairwise distinct. Hence there exists an input $a \in \{0,1\}^N$ satisfying $a(x_{u_i}) = b_{i+1}$ for all $0 \le i \le r-1$. By induction on $i = 0, 1, \dots, r$, the computation path $P(a)$ visits $u_0, u_1, \dots, u_r$ in sequence and therefore tests $x_{u_r}$ twice, contradicting semantic read-once. $\square$

### Proposition 2 (Canonical Disjunction Decomposition of Arbitrary Guess-and-Verify $\mathrm{BP1}$s)
*Let $G$ be any guess-and-verify $\mathrm{BP1}$ of total size $S = |G|$ on $X_N$ (allowing an arbitrary top guessing DAG $V_{\mathrm{guess}}$ — whether using unlabeled $\lor$-nodes or arbitrary-read nondeterministic variables $y_1, \dots, y_k$ — and arbitrary node sharing inside $V_{\mathrm{det}}$). Then there exist $R \le S$ deterministic $\mathrm{BP1}$s $B_1, \dots, B_R$ on $X_N$, each of size $|B_r| \le S$, such that*
$$f_G(a) = \bigvee_{r=1}^R f_{B_r}(a) \qquad \text{for all } a \in \{0,1\}^N.$$

*Proof.* Partition $V(G) = V_{\mathrm{guess}} \sqcup V_{\mathrm{det}}$ where $V_{\mathrm{det}}$ contains all decision nodes on $X_N$ and all sinks, and no edge leads from $V_{\mathrm{det}}$ to $V_{\mathrm{guess}}$. Let $W \subseteq V_{\mathrm{det}}$ be the set of *entry nodes* into $V_{\mathrm{det}}$ reachable from the source $s$ via a path whose vertices strictly preceding the entry node all lie in $V_{\mathrm{guess}}$ (if $s \in V_{\mathrm{det}}$, then $W = \{s\}$; if the top DAG tests nondeterministic variables $y_1, \dots, y_k$, let $W$ be the set of nodes in $V_{\mathrm{det}}$ reachable from $s$ by some $y$-consistent path through $V_{\mathrm{guess}}$).

For every $a \in \{0,1\}^N$:
- If $f_G(a) = 1$, there exists a consistent accepting path $\pi$ from $s$ to a $1$-sink (for top $y$-nodes, consistent with some $y$ and $a$). Since the $1$-sink lies in $V_{\mathrm{det}}$, $\pi$ has a first vertex $w \in V_{\mathrm{det}}$. Then $w \in W$, and because no edge leaves $V_{\mathrm{det}}$, the suffix of $\pi$ from $w$ stays inside $V_{\mathrm{det}}$ and witnesses $f_w(a) = 1$.
- Conversely, if $w \in W$ satisfies $f_w(a) = 1$, concatenating a path from $s$ to $w$ inside $V_{\mathrm{guess}} \cup \{w\}$ (consistent with some $y$ in the $y$-variable model) with the deterministic accepting computation path from $w$ on input $a$ yields a consistent accepting path from $s$ to a $1$-sink, so $f_G(a) = 1$.

Thus $f_G = \bigvee_{w \in W} f_w$. Set $R := |W|$; because $W \subseteq V_{\mathrm{det}} \subseteq V(G)$, we have $R \le |V_{\mathrm{det}}| \le S$ (regardless of how many paths exist inside the top guessing DAG $V_{\mathrm{guess}}$). For each $w \in W$, let $B_w$ be the subgraph of $V_{\mathrm{det}}$ induced by all nodes reachable from $w$, with source $w$. Then $B_w$ is a deterministic BP computing $f_w$ of size $|B_w| \le |V_{\mathrm{det}}| \le S$. Because every path in $B_w$ extends backward through $V_{\mathrm{guess}}$ (which tests no variables in $X_N$) to a path from $s$ in $G$, $B_w$ is read-once (and since all nodes of $B_w$ are reachable from $w$, Proposition 1 guarantees it is syntactically read-once even if $G$ is only semantically read-once). $\square$

### Proposition 3 (Closure of Deterministic $\mathrm{BP1}$s Under Variable Restriction)
*Let $B$ be a syntactic deterministic $\mathrm{BP1}$ on variable set $X$ of size $|B| \le S$, let $Y \subseteq X$, and let $z \in \{0,1\}^{X \setminus Y}$ be any fixed assignment to the remaining variables. Then there exists a syntactic deterministic $\mathrm{BP1}$ $B_z$ on variable set $Y$ of size $|B_z| \le |B| \le S$ such that $f_{B_z}(y) = f_B(z, y)$ for all $y \in \{0,1\}^Y$.*

*Proof.* Define a map $\phi : V(B) \to V(B)$ by reverse topological order on the DAG $B$:
- If $v$ is a sink or a decision node labeled by a variable in $Y$, set $\phi(v) := v$.
- If $v$ is a decision node labeled by $x \in X \setminus Y$ with $z(x)$-successor $w$, set $\phi(v) := \phi(w)$.

Define $B_z$ on node set $V_z := \{v \in V(B) : \phi(v) = v\} \subseteq V(B)$ with source $\phi(s)$ (where $s$ is the source of $B$), preserving the node labels on $V_z$, and giving each decision node $u \in V_z$ the $b$-successor $\phi(\mathrm{child}_b(u))$ for $b \in \{0, 1\}$. Clearly $|B_z| = |V_z| \le |V(B)| = |B|$. Every labeled edge $(u, b, \phi(w))$ in $B_z$ lifts to a directed path $u \xrightarrow{b} w \to \dots \to \phi(w)$ in $B$ whose internal nodes all lie outside $V_z$ and follow the $z$-edges. Therefore:
1. $B_z$ is a DAG (any topological ordering of $B$ restricts to one on $V_z$).
2. Every directed path in $B_z$ lifts to a directed path in $B$ visiting the exact same sequence of $Y$-labeled decision nodes; since $B$ is syntactically read-once, so is $B_z$ (even though the variable query order on $Y$ may depend on $z$).
3. For every $y \in \{0,1\}^Y$, the computation path of $y$ in $B_z$ is the subsequence of $V_z$-nodes along the computation path of $(z, y)$ in $B$, ending at the same sink; hence $f_{B_z}(y) = f_B(z, y)$. $\square$

---

## 2. Explicit Function Family and Main Results

### Definition of the Hard Family $\{f_N\}_{N \ge 512}$

For any integer $n \ge 2$ and an $n \times n$ Boolean matrix $Y = (y_{i,j})_{1 \le i,j \le n} \in \{0,1\}^{n \times n}$, define the horizontal and vertical adjacent-pair quadratic forms over $\mathbb{F}_2$ and their disjunction:
$$R_n(Y) := \bigoplus_{i=1}^{n} \bigoplus_{j=1}^{n-1} y_{i,j} y_{i,j+1}, \qquad C_n(Y) := \bigoplus_{j=1}^{n} \bigoplus_{i=1}^{n-1} y_{i,j} y_{i+1,j}, \qquad S_n(Y) := R_n(Y) \lor C_n(Y).$$
(This single-block quadratic grid disjunction $S_n$ is a quadratic-form grid analog of Sauerhoff's mod-$3$ row-or-column disjunction from `ECCC TR00-058` / *TCS* **301**(1–3):45–78, 2003; like Sauerhoff's function, $S_n$ is itself computable by a linear-size $2$-PBDD and thus by a guess-and-verify $\mathrm{BP1}$ with $R = 2$.)

To force **interleaved** nondeterminism that defeats arbitrary guess-and-verify $\mathrm{BP1}$s, we take the conjunction of $m$ independent blocks: for integers $m \ge 1$ and $n \ge 2$, define $F_{m,n} : (\{0,1\}^{n \times n})^m \to \{0,1\}$ on $N_0 = m n^2$ variables $X = (X^{(1)}, \dots, X^{(m)})$ by
$$F_{m,n}\big(X^{(1)}, \dots, X^{(m)}\big) := \bigwedge_{k=1}^{m} S_n\big(X^{(k)}\big).$$

**Padding to arbitrary input length $N \ge 512$:** For every integer $N \ge 512$, let $n = n(N)$ be the largest integer such that
$$m \cdot n^2 \le N, \qquad \text{where } m = m(N) := \left\lfloor \frac{n}{8} \right\rfloor.$$
Because $n = 16$ gives $m = 2$ and $m n^2 = 512 \le N$, $n(N)$ is well-defined and satisfies $n \ge 16$, $m \ge 2$, and $N_0 := m n^2 \le N$. Define $f_N : \{0,1\}^N \to \{0,1\}$ on $(x_1, \dots, x_N)$ by identifying the first $N_0 = m n^2$ variables with $(X^{(1)}, \dots, X^{(m)})$ and setting
$$f_N(x_1, \dots, x_N) := F_{m,n}\big(X^{(1)}, \dots, X^{(m)}\big).$$
*(Remark on essential dependence: If one additionally requires $f_N$ to depend essentially on all $N$ variables, one may set $\tilde{f}_N(X, Z) := F_{m,n}(X) \land \overline{\bigoplus_{r=1}^{N-N_0} z_r}$ for $N > N_0$; chaining a width-$2$ parity OBDD of $2(N-N_0)-1$ decision nodes after block $m$ preserves total $\lor$-$\mathrm{BP1}$ size $< 8N$, while fixing $Z = 0^{N-N_0}$ recovers $\tilde{f}_N(X, 0) = F_{m,n}(X)$ identically.)*

### Theorem 1 (Main Separation Theorem: Unrestricted $\lor$-$\mathrm{BP1}$ vs Guess-and-Verify $\mathrm{BP1}$)
*For every integer $N \ge 512$ (with $n = n(N) \ge 16$ and $m = \lfloor n/8 \rfloor \ge 2$ as above):*
1. *(Linear-size $\lor$-$\mathrm{BP1}$ upper bound.)* *$f_N$ is computed by a syntactic $\lor$-$\mathrm{BP1}$ $G_{m,n}$ with a single source, two sinks, every node reachable from the source, and exact node count*
   $$|G_{m,n}| = m(8n^2 - 4n - 7) + 2 < 8 N_0 \le 8 N < 9 N.$$
2. *(Exponential lower bound for arbitrary disjunctions of deterministic $\mathrm{BP1}$s.)* *If $f_N = \bigvee_{r=1}^R B_r$ where each $B_r$ is a (syntactic or semantic) deterministic $\mathrm{BP1}$ on $X_N$ of size $|B_r| \le S_{\max}$, then*
   $$R \cdot S_{\max} \ge \frac{15}{79}\left(\frac{23}{17}\right)^m > \frac{1}{7} \cdot 2^{\frac{1}{10} N^{1/3}}.$$
3. *(Exponential lower bound for guess-and-verify $\mathrm{BP1}$s.)* *Every guess-and-verify $\mathrm{BP1}$ $G$ computing $f_N$ (allowing an arbitrary top guessing DAG, arbitrary node sharing, and syntactic or semantic deterministic read-once verifiers) has total size*
   $$|G| > \frac{1}{3} \cdot 2^{\frac{1}{20} N^{1/3}} = 2^{\Omega(N^{1/3})}.$$

*In particular, $\{f_N\}_{N \ge 512} \in \mathcal{P}(\lor\text{-}\mathrm{BP1})$ cannot be computed by polynomial-size (or even $2^{o(N^{1/3})}$-size) guess-and-verify $\mathrm{BP1}$s.*

### Corollary 2 (Exponential Lower Bound for Polynomial-Part PBDDs)
*Every PBDD (with any number of parts $k$, possibly depending on $N$) computing $f_N$ ($N \ge 512$) has total size*
$$S = \sum_{r=1}^k |B_r| \ge \frac{15}{79}\left(\frac{23}{17}\right)^m > \frac{1}{7} \cdot 2^{\frac{1}{10} N^{1/3}}.$$
*Hence $\{f_N\}_{N \ge 512} \in \mathcal{P}(\lor\text{-}\mathrm{BP1}) \setminus \mathcal{P}(\mathrm{PBDD})$, settling Bollig (`tr00-048.txt`, §2, p. 8).*

### Corollary 3 (Exponential Separation Against One-Sided-Error Randomized $\mathrm{BP1}$s)
*Let $\varepsilon \in (0, 1]$ and let $\mu$ be any probability distribution over deterministic $\mathrm{BP1}$s of size at most $S$ on $X_N$ ($N \ge 512$) computing $f_N$ with one-sided error $1 - \varepsilon$: i.e., $\Pr_{B \sim \mu}[B(x) = 1] = 0$ for all $x \notin f_N^{-1}(1)$ and $\Pr_{B \sim \mu}[B(x) = 1] \ge \varepsilon$ for all $x \in f_N^{-1}(1)$. Then*
$$\frac{S}{\varepsilon} \ge \frac{15}{79}\left(\frac{23}{17}\right)^m > \frac{1}{7} \cdot 2^{\frac{1}{10} N^{1/3}}.$$
*In particular, even one-sided error as large as $1 - 2^{-c N^{1/3}}$ (for any $c < 1/10$) still requires $\mathrm{BP1}$ size $2^{\Omega(N^{1/3})}$.*

**Relation to prior work:** Sauerhoff (1999) separated $\lor$-OBDD from guess-and-verify OBDD (fixed variable order); Savický–Sieling (2000/2001, `ECCC TR01-017`) proved a $(\lor, k)$-$\mathrm{BP1}$ hierarchy up to $k \le \frac{2}{3}\sqrt{\log N}$ (Theorem 15) and exponential lower bounds up to $k \le (\frac{1}{2} - \gamma)\log N$ (Theorem 13) — sub-logarithmic $k = O(\log N)$, far below polynomial $k$; Bollig (2003, *RAIRO-ITA*) separated $\lor$-$G_0$-$\mathrm{BP1}$ from $\lor$-$\mathrm{BP1}$; Sauerhoff (`TR00-058` / *TCS* **301**(1–3):45–78, 2003) and Bova–Capelli–Mengel–Slivovsky (*IJCAI* 2016, §4.1 eq. (6)) used a single-block mod-$3$ row-or-column grid disjunction (which is a $2$-PBDD, hence an $R = 2$ guess-and-verify $\mathrm{BP1}$) to separate $\lor$-$\mathrm{BP1}$ / `DNNF` from *unambiguous* $\mathrm{BP1}$ / `d-DNNF` / constant-error randomized $\mathrm{BP1}$; and Sauerhoff (*STACS* 2003) separated $\lor$-$\mathrm{BP1}$ from *constant* two-sided-error `BPP-BP1`. None of these handle arbitrary polynomial-size (or subexponential-size) disjunctions $\bigvee_{r=1}^R B_r$ of deterministic $\mathrm{BP1}$s, guess-and-verify $\mathrm{BP1}$s, or polynomial-part PBDDs.

---

## 3. Proof of the Linear-Size $\lor$-$\mathrm{BP1}$ Upper Bound (Theorem 1(1))

Fix any $n \ge 2$ and $m \ge 1$.

### Step 1: Deterministic OBDDs for $R_n$ and $C_n$
To compute $R_n(Y) = \bigoplus_{i=1}^n \bigoplus_{j=1}^{n-1} y_{i,j} y_{i,j+1}$, read the entries of $Y$ in row-major order $(1,1), (1,2), \dots, (1,n), (2,1), \dots, (n,n)$. Define a deterministic OBDD $D_R$ with sinks $t_0, t_1$ and nominal decision-node set
$$V_R^{\mathrm{nom}} := \{(1,1,0)\} \cup \{(i,1,p) : 2 \le i \le n,\, p \in \{0,1\}\} \cup \{(i,j,p,a) : 1 \le i \le n,\, 2 \le j \le n,\, p,a \in \{0,1\}\},$$
where every node at coordinate $(i, j)$ is labeled by variable $y_{i,j}$, $p \in \{0,1\}$ records the accumulated XOR parity of all adjacent pairs preceding $(i, j)$, and (for $j \ge 2$) $a \in \{0,1\}$ records $y_{i, j-1}$. The source is $(1,1,0)$, and on input bit $y_{i,j} = b \in \{0,1\}$ the outgoing $b$-edge is:
- From $(i, 1, p)$ (representing $a$ unset before row $i$): go to $(i, 2, p, b)$.
- From $(i, j, p, a)$ with $2 \le j \le n-1$: set $p' := p \oplus (a \cdot b)$ and go to $(i, j+1, p', b)$.
- From $(i, n, p, a)$: set $p' := p \oplus (a \cdot b)$; if $i < n$, go to $(i+1, 1, p')$, and if $i = n$, go to sink $t_{p'}$.

**Correctness and read-once property:** By straightforward induction along the row-major order, when the computation path on input $Y$ arrives at coordinate $(i, j)$, it is at node $(i, 1, p)$ (if $j=1$) or $(i, j, p, a)$ (if $j \ge 2$) with $p = \bigoplus_{i'<i}\bigoplus_{c=1}^{n-1} y_{i',c} y_{i',c+1} \oplus \bigoplus_{c=1}^{j-2} y_{i,c} y_{i,c+1}$ and $a = y_{i, j-1}$ (for $j \ge 2$). After reading $y_{n,n}$, the path enters sink $t_{R_n(Y)}$. Every path strictly follows the row-major variable ordering, so $D_R$ is a syntactic deterministic OBDD (hence read-once).

**Exact reachable node count:** We have $|V_R^{\mathrm{nom}}| = 1 + 2(n-1) + 4n(n-1) = 4n^2 - 2n - 1$. Restricting to nodes reachable from $(1,1,0)$:
- At $(1,1)$: only $(1,1,0)$ exists ($1$ node).
- At $(1,2)$: $(1,1,0)$ transitions to $(1,2,0,0)$ and $(1,2,0,1)$, leaving $(1,2,1,0)$ and $(1,2,1,1)$ unreachable ($2$ unreachable states).
- If $n = 2$: from $(1,2,0,0)$ and $(1,2,0,1)$ we reach both $(2,1,0)$ and $(2,1,1)$, and thence all $4$ states at $(2,2)$, yielding $4(2)^2 - 2(2) - 3 = 9$ reachable decision nodes.
- If $n \ge 3$: at $(1,3)$, $(1,2,0,0)$ reaches $(1,3,0,0),(1,3,0,1)$ and $(1,2,0,1)$ reaches $(1,3,0,0),(1,3,1,1)$, leaving $(1,3,1,0)$ unreachable ($1$ additional unreachable state). If $n \ge 4$, at $(1,4)$ all $4$ states are reached ($(1,3,0,0) \to (1,4,0,0),(1,4,0,1)$; $(1,3,0,1) \to (1,4,1,1)$; $(1,3,1,1) \to (1,4,1,0)$), and thereafter every full layer maps surjectively onto the next full layer (for $n = 3$, $(1,3,0,0)$ reaches $(2,1,0)$ and $(1,3,1,1) \xrightarrow{0} (2,1,1)$, so both $(2,1,0),(2,1,1)$ are reached, which immediately cover all $4$ states at $(2,2)$ and onward).
- Both sinks $t_0$ and $t_1$ are reached (e.g., $Y = 0$ reaches $t_0$, and $y_{1,1} = y_{1,2} = 1$ with all other entries $0$ reaches $t_1$).

Thus the reachable subgraph $D_R^{\mathrm{reach}}$ has **exact** decision-node count $4n^2 - 2n - 4$ for every $n \ge 3$ (and $9$ for $n = 2$). By transposing indices $(i, j) \leftrightarrow (j, i)$, $C_n(Y)$ is computed by a reachable deterministic OBDD $D_C^{\mathrm{reach}}$ (in column-major order) with the exact same number of decision nodes.

### Step 2: Chaining $m$ Disjunction Gadgets Into $G_{m,n}$
For each block $k \in \{1, \dots, m\}$, form a copy $G_k$ on variable block $X^{(k)}$ consisting of one $\lor$-node $g_k$ whose two outgoing edges point to the sources of disjoint copies $D_R^{(k)}$ and $D_C^{(k)}$ of $D_R^{\mathrm{reach}}$ and $D_C^{\mathrm{reach}}$ on $X^{(k)}$. Take a single global $0$-sink $t_0$ and a single global $1$-sink $t_1$:
- For every $k \in \{1, \dots, m\}$, direct all $0$-sink edges of $D_R^{(k)}$ and $D_C^{(k)}$ to $t_0$.
- For every $k \in \{1, \dots, m-1\}$, direct all $1$-sink edges of $D_R^{(k)}$ and $D_C^{(k)}$ to the next block's $\lor$-node $g_{k+1}$.
- For $k = m$, direct all $1$-sink edges of $D_R^{(m)}$ and $D_C^{(m)}$ to $t_1$.

Designate $g_1$ as the source of $G_{m,n}$.

- **Correctness:** By backward induction on $k = m, m-1, \dots, 1$, letting $h_k(X) := \bigwedge_{\ell=k}^m S_n(X^{(\ell)})$ (with $h_{m+1} \equiv 1$): inside $D_R^{(k)}$ (resp. $D_C^{(k)}$), replacing the $1$-sink by $g_{k+1}$ (representing $h_{k+1}$) and the $0$-sink by $t_0$ (representing $0$) yields function $R_n(X^{(k)}) \land h_{k+1}$ (resp. $C_n(X^{(k)}) \land h_{k+1}$) at its source. At the $\lor$-node $g_k$, we obtain
  $$f_{g_k} = \big(R_n(X^{(k)}) \land h_{k+1}\big) \lor \big(C_n(X^{(k)}) \land h_{k+1}\big) = \big(R_n(X^{(k)}) \lor C_n(X^{(k)})\big) \land h_{k+1} = h_k.$$
  Hence $f_{g_1} = h_1 = F_{m,n}$, which equals $f_N$ on $\{0,1\}^N$ (the $N - N_0$ padding variables need not be queried).
- **Syntactic read-once and unique source:** Every directed path starts at $g_1$, traverses at most one of $D_R^{(1)}$ or $D_C^{(1)}$ (each read-once on $X^{(1)}$), possibly enters $g_2$, traverses at most one of $D_R^{(2)}$ or $D_C^{(2)}$ (each read-once on $X^{(2)}$), and so on through block $m$. Because $X^{(1)}, \dots, X^{(m)}$ are pairwise disjoint, every directed path tests each variable at most once. Because $D_R^{(k)}, D_C^{(k)}$ are reachable from their sources and each reaches its $1$-exit (hence $g_{k+1}$ or $t_1$) as well as $t_0$, every node of $G_{m,n}$ is reachable from $g_1$ ($g_1$ is the unique node of in-degree $0$).
- **Exact node count:** For $n \ge 3$ (in particular for all $N \ge 512$, where $n \ge 16$), each block $G_k$ has $1 + 2(4n^2 - 2n - 4) = 8n^2 - 4n - 7$ non-sink nodes, so including $t_0, t_1$:
  $$|G_{m,n}| = m(8n^2 - 4n - 7) + 2 = 8 N_0 - 4mn - 7m + 2 < 8 N_0 \le 8 N < 9 N.$$
  (For $n = 2$, $|G_{m,2}| = 19m + 2 < 32m = 8 N_0$.) This proves Theorem 1(1). $\square$

---

## 4. Exact Fourier Biases of $R_n$, $C_n$, $R_n \oplus C_n$, and $S_n$

Throughout Sections 4–7, expectations and probabilities are with respect to the uniform distribution on the relevant Boolean cube.

### Lemma 1 (Exact Bias of $R_n$ and $C_n$ via 2-Step Recurrence)
*For every integer $n \ge 1$, let $P_n(z_1, \dots, z_n) := \bigoplus_{j=1}^{n-1} z_j z_{j+1}$ (with $P_1 \equiv 0$) and $\mu_n := \mathbb{E}_{z \in \{0,1\}^n}[(-1)^{P_n(z)}]$. Then $\mu_n = 2^{-\lfloor n/2 \rfloor}$, and consequently*
$$\mathbb{E}_{Y \in \{0,1\}^{n \times n}}\!\left[(-1)^{R_n(Y)}\right] = \mathbb{E}_{Y \in \{0,1\}^{n \times n}}\!\left[(-1)^{C_n(Y)}\right] = 2^{-n \lfloor n/2 \rfloor} > 0.$$

*Proof.* For $n = 1$, $P_1 \equiv 0$, so $\mu_1 = 1 = 2^{-\lfloor 1/2 \rfloor}$. For $n = 2$, $P_2(z_1, z_2) = z_1 z_2$ equals $1$ on $(1,1)$ and $0$ on the remaining $3$ inputs, so $\mu_2 = \frac{3 - 1}{4} = \frac{1}{2} = 2^{-\lfloor 2/2 \rfloor}$.

For any $n \ge 3$, write $P_n(z_1, \dots, z_n) = z_1 z_2 \oplus z_2 z_3 \oplus P_{n-2}(z_3, \dots, z_n)$ and condition on $z_2 \in \{0,1\}$:
- When $z_2 = 0$ (probability $1/2$): $z_1 z_2 = z_2 z_3 = 0$, so $P_n(z) = P_{n-2}(z_3, \dots, z_n)$, whose expectation over $(z_1, z_3, \dots, z_n)$ is $\mu_{n-2}$.
- When $z_2 = 1$ (probability $1/2$): $P_n(z) = z_1 \oplus z_3 \oplus P_{n-2}(z_3, \dots, z_n)$. Because $z_1$ is independent of $(z_3, \dots, z_n)$ and $\mathbb{E}_{z_1}[(-1)^{z_1}] = 0$, the conditional expectation is $0$.

Hence $\mu_n = \frac{1}{2}\mu_{n-2}$ for all $n \ge 3$. By 2-step induction from $\mu_1 = 1$ and $\mu_2 = 1/2$, we obtain $\mu_n = 2^{-\lfloor n/2 \rfloor}$ for all $n \ge 1$. Since $R_n(Y) = \bigoplus_{i=1}^n P_n(y_{i,1}, \dots, y_{i,n})$ is the XOR of $n$ independent row copies of $P_n$,
$$\mathbb{E}\!\left[(-1)^{R_n(Y)}\right] = \prod_{i=1}^n \mathbb{E}\!\left[(-1)^{P_n(y_{i,1}, \dots, y_{i,n})}\right] = \mu_n^n = 2^{-n\lfloor n/2 \rfloor}.$$
By transpose symmetry, $\mathbb{E}[(-1)^{C_n(Y)}] = \mathbb{E}[(-1)^{R_n(Y)}] = 2^{-n\lfloor n/2 \rfloor} > 0$. $\square$

### Lemma 2 (Cauchy–Schwarz Discrepancy Bound for Bilinear Forms on Rectangles)
*Let $(U, V)$ be a partition of a finite variable set $W$, and let $Q : \{0,1\}^U \times \{0,1\}^V \to \{0,1\}$ have the form*
$$Q(u, v) = q_U(u) \oplus q_V(v) \oplus u^T A v \pmod{2},$$
*where $q_U : \{0,1\}^U \to \{0,1\}$ and $q_V : \{0,1\}^V \to \{0,1\}$ are arbitrary Boolean functions and $A \in \mathbb{F}_2^{|U| \times |V|}$ has rank $r := \mathrm{rank}_{\mathbb{F}_2}(A)$. Then for every combinatorial rectangle $R = \mathcal{A} \times \mathcal{C} \subseteq \{0,1\}^U \times \{0,1\}^V$,*
$$\left|\mathbb{E}_{u, v}\!\left[\mathbf{1}_R(u, v)\, (-1)^{Q(u, v)}\right]\right| \le \sqrt{\Pr[R]} \cdot 2^{-r/2} \le 2^{-r/2}.$$

*Proof.* Set $D := \mathbb{E}_{u, v}[\mathbf{1}_{\mathcal{A}}(u)\mathbf{1}_{\mathcal{C}}(v)(-1)^{q_U(u) \oplus q_V(v) \oplus u^T A v}]$. Factoring out the $u$-dependent terms and applying the Cauchy–Schwarz inequality over $u \in \{0,1\}^U$ gives
$$D^2 = \left(\mathbb{E}_u\!\left[\mathbf{1}_{\mathcal{A}}(u)(-1)^{q_U(u)} \cdot \mathbb{E}_v\!\left[\mathbf{1}_{\mathcal{C}}(v)(-1)^{q_V(v) \oplus u^T A v}\right]\right]\right)^2$$
$$\le \mathbb{E}_u\!\left[\mathbf{1}_{\mathcal{A}}(u)^2 (-1)^{2 q_U(u)}\right] \cdot \mathbb{E}_u\!\left[\left(\mathbb{E}_v\!\left[\mathbf{1}_{\mathcal{C}}(v)(-1)^{q_V(v) \oplus u^T A v}\right]\right)^2\right].$$
The diagonal term $(-1)^{q_U(u)}$ squares to $+1$, so the first factor equals $\Pr[u \in \mathcal{A}]$. For the second factor, expand the square using two independent uniform copies $v, v' \in \{0,1\}^V$ and interchange expectations:
$$\mathbb{E}_u\!\left[\left(\mathbb{E}_v\!\left[\mathbf{1}_{\mathcal{C}}(v)(-1)^{q_V(v) \oplus u^T A v}\right]\right)^2\right] = \mathbb{E}_{v, v'}\!\left[\mathbf{1}_{\mathcal{C}}(v)\mathbf{1}_{\mathcal{C}}(v')(-1)^{q_V(v) \oplus q_V(v')} \cdot \mathbb{E}_u\!\left[(-1)^{u^T A(v \oplus v')}\right]\right].$$
For any vector $w = A(v \oplus v') \in \mathbb{F}_2^{|U|}$, $\mathbb{E}_u[(-1)^{u^T w}] = 1$ if $w = 0$ and $0$ otherwise (if $w_i = 1$, flipping $u_i$ negates $(-1)^{u^T w}$). Hence $\mathbb{E}_u[(-1)^{u^T A(v \oplus v')}] = \mathbf{1}[v \oplus v' \in \ker_{\mathbb{F}_2}(A)] \ge 0$. Because this indicator is nonnegative and $|(-1)^{q_V(v) \oplus q_V(v')}| = 1$ (eliminating the diagonal term $q_V$),
$$\text{Second factor} \le \mathbb{E}_{v, v'}\!\left[\mathbf{1}_{\mathcal{C}}(v)\mathbf{1}_{\mathcal{C}}(v')\mathbf{1}[v \oplus v' \in \ker_{\mathbb{F}_2}(A)]\right] \le \mathbb{E}_{v}\!\left[\mathbf{1}_{\mathcal{C}}(v) \cdot \Pr_{v'}[v \oplus v' \in \ker_{\mathbb{F}_2}(A)]\right].$$
For every fixed $v \in \{0,1\}^V$, the shifted vector $v \oplus v'$ is uniform on $\mathbb{F}_2^{|V|}$. By the rank–nullity theorem over $\mathbb{F}_2$, $\dim_{\mathbb{F}_2}(\ker_{\mathbb{F}_2}(A)) = |V| - r$, so $|\ker_{\mathbb{F}_2}(A)| = 2^{|V| - r}$ and $\Pr_{v'}[v \oplus v' \in \ker_{\mathbb{F}_2}(A)] = 2^{-r}$. Therefore the second factor is at most $\Pr[v \in \mathcal{C}] \cdot 2^{-r}$, giving
$$D^2 \le \Pr[u \in \mathcal{A}] \cdot \Pr[v \in \mathcal{C}] \cdot 2^{-r} = \Pr[R] \cdot 2^{-r} \le 2^{-r}.$$
Taking square roots completes the proof. $\square$

### Lemma 3 (Bias of $R_n \oplus C_n$ and Exact Probability Bounds for $n \ge 8$)
*For every integer $n \ge 2$ (even or odd):*
$$\left|\mathbb{E}_{Y \in \{0,1\}^{n \times n}}\!\left[(-1)^{R_n(Y) \oplus C_n(Y)}\right]\right| \le 2^{-n/2}.$$
*Moreover, letting $E := \{Y \in \{0,1\}^{n \times n} : R_n(Y) = 1 \land C_n(Y) = 1\}$ and $q := \Pr[Y \in E]$, for every integer $n \ge 8$:*
$$q < \frac{17}{64} \qquad \text{and} \qquad \Pr[S_n(Y) = 1] > \frac{23}{32}.$$

*Proof.* Set $Q_n(Y) := R_n(Y) \oplus C_n(Y) = \bigoplus_{\{a,b\} \in E(G_n)} y_a y_b$, where $G_n = P_n \square P_n$ is the $n \times n$ grid graph (since horizontal and vertical grid edges are disjoint). Fix $t := \lfloor n/2 \rfloor$; because $n \ge 2$, we have $1 \le t \le n-1$ for **both** even and odd $n$. Partition $[n]^2$ into the top $t$ rows $U := \{1, \dots, t\} \times [n]$ and the bottom $n - t$ rows $V := \{t+1, \dots, n\} \times [n]$. No horizontal edge crosses $(U, V)$, and the vertical edges crossing $(U, V)$ are precisely the $n$ disjoint edges $\{(t, j), (t+1, j)\}$ for $j = 1, \dots, n$. Thus $Q_n(Y_U, Y_V) = q_U(Y_U) \oplus q_V(Y_V) \oplus Y_U^T A Y_V$ where $q_U, q_V$ sum the edges strictly inside $U$ and $V$ respectively, and the $n \times n$ submatrix of $A$ indexed by row $t$ in $U$ and row $t+1$ in $V$ is the $n \times n$ identity matrix $I_n$ (with all other entries of $A$ zero). Hence $\mathrm{rank}_{\mathbb{F}_2}(A) = n$. Applying Lemma 2 to the full rectangle $R = \{0,1\}^U \times \{0,1\}^V$ yields $|\mathbb{E}[(-1)^{Q_n}]| \le 2^{-n/2}$ for all $n \ge 2$.

For the exact probability bounds, use $\mathbf{1}[b = 1] = \frac{1 - (-1)^b}{2}$ and $\mathbf{1}[b = 0] = \frac{1 + (-1)^b}{2}$ for $b \in \{0,1\}$:
$$\mathbf{1}_E = \frac{1 - (-1)^{R_n}}{2} \cdot \frac{1 - (-1)^{C_n}}{2} = \frac{1 - (-1)^{R_n} - (-1)^{C_n} + (-1)^{R_n \oplus C_n}}{4},$$
$$\mathbf{1}[S_n = 1] = 1 - \frac{1 + (-1)^{R_n}}{2} \cdot \frac{1 + (-1)^{C_n}}{2} = \frac{3 - (-1)^{R_n} - (-1)^{C_n} - (-1)^{R_n \oplus C_n}}{4}.$$
Taking expectations and substituting Lemma 1 ($\mathbb{E}[(-1)^{R_n}] = \mathbb{E}[(-1)^{C_n}] = 2^{-n\lfloor n/2 \rfloor} > 0$) gives
$$q = \frac{1}{4} - \frac{1}{2} 2^{-n\lfloor n/2 \rfloor} + \frac{1}{4}\mathbb{E}\!\left[(-1)^{R_n \oplus C_n}\right], \qquad \Pr[S_n = 1] = \frac{3}{4} - \frac{1}{2} 2^{-n\lfloor n/2 \rfloor} - \frac{1}{4}\mathbb{E}\!\left[(-1)^{R_n \oplus C_n}\right].$$
Now let $n \ge 8$. Then $n/2 \ge 4$, so $|\mathbb{E}[(-1)^{R_n \oplus C_n}]| \le 2^{-n/2} \le 2^{-4} = \frac{1}{16}$, and $n\lfloor n/2 \rfloor \ge 8 \cdot 4 = 32$, so $0 < \frac{1}{2} 2^{-n\lfloor n/2 \rfloor} \le 2^{-33} < \frac{1}{64}$. Watching the negative sign of $-\frac{1}{2} 2^{-n\lfloor n/2 \rfloor} < 0$:
$$q = \frac{1}{4} - \frac{1}{2} 2^{-n\lfloor n/2 \rfloor} + \frac{1}{4}\mathbb{E}\!\left[(-1)^{R_n \oplus C_n}\right] < \frac{1}{4} + \frac{1}{4} \cdot \frac{1}{16} = \frac{17}{64},$$
$$\Pr[S_n = 1] \ge \frac{3}{4} - 2^{-33} - \frac{1}{4} \cdot \frac{1}{16} > \frac{48}{64} - \frac{1}{64} - \frac{1}{64} = \frac{46}{64} = \frac{23}{32}. \qquad \square$$

---

## 5. Balanced Grid Cut $\mathbb{F}_2$-Rank

### Lemma 4 (Balanced Grid Cut Rank $\ge \lceil n/4 \rceil$)
*Let $n \ge 2$ (even or odd), and let $(U, V)$ be any balanced partition of the $n \times n$ grid $[n]^2$, i.e., $U \sqcup V = [n]^2$ with $|U| = \lfloor n^2/2 \rfloor$ and $|V| = \lceil n^2/2 \rceil$. Write $Q_n(Y_U, Y_V) = R_n(Y) \oplus C_n(Y) = q_U(Y_U) \oplus q_V(Y_V) \oplus Y_U^T (A_R + A_C) Y_V \pmod{2}$, where $A_R, A_C \in \mathbb{F}_2^{|U| \times |V|}$ are the crossing biadjacency matrices of the horizontal and vertical grid edges respectively. Then $A := A_R + A_C$ contains an identity submatrix $I_r$ of size $r \ge \lceil n/4 \rceil$, and hence*
$$\mathrm{rank}_{\mathbb{F}_2}(A_R + A_C) \ge \left\lceil \frac{n}{4} \right\rceil.$$

*Proof.* Because horizontal and vertical edges of the grid graph $G_n = P_n \square P_n$ are disjoint, $A = A_R + A_C \in \mathbb{F}_2^{|U| \times |V|}$ has entry $A_{a, b} = 1$ iff $a \in U$ and $b \in V$ are adjacent in $G_n$, i.e., iff their grid $\ell_1$-distance equals $1$.

Call a row $i \in [n]$ *split* if it intersects both $U$ and $V$, and otherwise *monochromatic* (all in $U$ or all in $V$); define split and monochromatic columns analogously. Let $S_{\mathrm{row}}, S_{\mathrm{col}} \subseteq [n]$ be the sets of split rows and split columns, with $s_{\mathrm{row}} := |S_{\mathrm{row}}|$ and $s_{\mathrm{col}} := |S_{\mathrm{col}}|$. Let $r_U, r_V$ be the numbers of monochromatic $U$-rows and $V$-rows, and let $c_U, c_V$ be the numbers of monochromatic $U$-columns and $V$-columns. Then
$$r_U + r_V + s_{\mathrm{row}} = n, \qquad c_U + c_V + s_{\mathrm{col}} = n.$$

**Step 1: Proving $s_{\mathrm{row}} + s_{\mathrm{col}} \ge n$ (hence $\max(s_{\mathrm{row}}, s_{\mathrm{col}}) \ge \lceil n/2 \rceil$).**
Observe the cross-exclusion property: if $r_U \ge 1$, then some row lies completely in $U$, so every column meets $U$ and hence $c_V = 0$; symmetrically, $r_V \ge 1 \implies c_U = 0$, $c_U \ge 1 \implies r_V = 0$, and $c_V \ge 1 \implies r_U = 0$.
- **Case 1 ($r_U = r_V = 0$):** Every row is split, so $s_{\mathrm{row}} = n$ and $s_{\mathrm{row}} + s_{\mathrm{col}} \ge n$.
- **Case 2 ($c_U = c_V = 0$):** Every column is split, so $s_{\mathrm{col}} = n$ and $s_{\mathrm{row}} + s_{\mathrm{col}} \ge n$.
- **Case 3 ($r_U + r_V \ge 1$ and $c_U + c_V \ge 1$):** By cross-exclusion, we cannot have both $r_U \ge 1$ and $r_V \ge 1$ (which would force $c_V = c_U = 0$). Thus either:
  - *Subcase 3a ($r_U \ge 1, r_V = 0, c_V = 0, c_U \ge 1$):* Every vertex of $V$ must avoid the $r_U$ monochromatic $U$-rows and the $c_U$ monochromatic $U$-columns, so $V$ is contained in the remaining $(n - r_U) \times (n - c_U) = s_{\mathrm{row}} \times s_{\mathrm{col}}$ subgrid. Hence $|V| \le s_{\mathrm{row}} s_{\mathrm{col}}$.
  - *Subcase 3b ($r_V \ge 1, r_U = 0, c_U = 0, c_V \ge 1$):* Symmetrically, $U$ is contained in the remaining $(n - r_V) \times (n - c_V) = s_{\mathrm{row}} \times s_{\mathrm{col}}$ subgrid, so $|U| \le s_{\mathrm{row}} s_{\mathrm{col}}$.

In both subcases of Case 3, AM–GM yields
$$(s_{\mathrm{row}} + s_{\mathrm{col}})^2 \ge 4 s_{\mathrm{row}} s_{\mathrm{col}} \ge 4 \min(|U|, |V|) = 4\left\lfloor \frac{n^2}{2} \right\rfloor.$$
For every integer $n \ge 2$: if $n$ is even then $4\lfloor n^2/2 \rfloor = 2n^2 > (n-1)^2$; if $n$ is odd then $4\lfloor n^2/2 \rfloor = 2n^2 - 2$, and $(2n^2 - 2) - (n-1)^2 = n^2 + 2n - 3 = (n+3)(n-1) > 0$. Thus $(s_{\mathrm{row}} + s_{\mathrm{col}})^2 > (n-1)^2$, which implies $s_{\mathrm{row}} + s_{\mathrm{col}} \ge n$.

Therefore, in all cases, $s_{\mathrm{row}} + s_{\mathrm{col}} \ge n$, and hence $\max(s_{\mathrm{row}}, s_{\mathrm{col}}) \ge \lceil n/2 \rceil$.

**Step 2: Explicit induced matching of size $r \ge \lceil n/4 \rceil$ yielding $I_r$.**
Assume without loss of generality (by transposing the grid if $s_{\mathrm{col}} > s_{\mathrm{row}}$) that $s_{\mathrm{row}} \ge \lceil n/2 \rceil$. For each split row $i \in S_{\mathrm{row}}$, row $i$ is a connected path $(i,1) - (i,2) - \dots - (i,n)$ containing vertices of both $U$ and $V$; hence there exists $j_i \in \{1, \dots, n-1\}$ such that $(i, j_i)$ and $(i, j_i + 1)$ lie on opposite sides of $(U, V)$. Let $\{u_i, v_i\} = \{(i, j_i), (i, j_i + 1)\}$ with $u_i \in U$ and $v_i \in V$.

Partition $S_{\mathrm{row}} = S_{\mathrm{odd}} \sqcup S_{\mathrm{even}}$ according to the parity of the row index $i$, and choose $I \in \{S_{\mathrm{odd}}, S_{\mathrm{even}}\}$ of larger cardinality. Then
$$r := |I| \ge \left\lceil \frac{s_{\mathrm{row}}}{2} \right\rceil \ge \left\lceil \frac{\lceil n/2 \rceil}{2} \right\rceil = \left\lceil \frac{n}{4} \right\rceil$$
(checking $n = 4q + d$ for $d \in \{0,1,2,3\}$ immediately verifies $\lceil \lceil n/2 \rceil / 2 \rceil = \lceil n/4 \rceil$).

Now check the $r \times r$ submatrix of $A = A_R + A_C$ indexed by rows $\{u_i : i \in I\} \subseteq U$ and columns $\{v_{i'} : i' \in I\} \subseteq V$:
- For $i = i'$: $u_i$ and $v_i$ are horizontally adjacent in row $i$, so their grid $\ell_1$-distance is $1$ and $A_{u_i, v_i} = 1$.
- For $i \ne i'$ in $I$: because $i$ and $i'$ have the **same parity** and are distinct, $|i - i'| \ge 2$. Therefore the grid $\ell_1$-distance between $u_i$ (in row $i$) and $v_{i'}$ (in row $i'$) satisfies
  $$|i - i'| + |\mathrm{col}(u_i) - \mathrm{col}(v_{i'})| \ge |i - i'| \ge 2 > 1,$$
  so there is **no** grid edge (neither horizontal nor vertical) between $u_i$ and $v_{i'}$, even if $\mathrm{col}(u_i) = \mathrm{col}(v_{i'})$. Hence $A_{u_i, v_{i'}} = 0$.

Thus the submatrix $(A_{u_i, v_{i'}})_{i, i' \in I}$ is literally the $r \times r$ identity matrix $I_r$, proving $\mathrm{rank}_{\mathbb{F}_2}(A_R + A_C) \ge r \ge \lceil n/4 \rceil$. $\square$

---

## 6. Disjoint Balanced Rectangle Decomposition and Single-Block Bound

### Lemma 5 (Disjoint Balanced Rectangle Decomposition of Deterministic $\mathrm{BP1}$s)
*Let $D$ be any deterministic $\mathrm{BP1}$ on variable set $Y$ ($|Y| = M \ge 2$) of size $|D| \le S$, and let $k \in \{1, \dots, M - 1\}$. Then $D^{-1}(1)$ can be partitioned into a **pairwise disjoint** union of $K \le 2S$ balanced combinatorial rectangles:*
$$D^{-1}(1) = \bigsqcup_{j=1}^K R_j,$$
*where for each $j \in \{1, \dots, K\}$ there is a partition $(U_j, V_j)$ of $Y$ with $|U_j| = k$, $|V_j| = M - k$, and $R_j = \mathcal{A}_j \times \mathcal{C}_j \subseteq \{0,1\}^{U_j} \times \{0,1\}^{V_j}$.*

*Proof.* First simplify $D$ without changing $f_D$ or increasing size:
1. Delete all nodes unreachable from the source $s$ (by Proposition 1, the resulting program is syntactically read-once).
2. Merge all $0$-sinks into a single $0$-sink $t_0$ and all $1$-sinks into a single $1$-sink $t_1$. Because sinks have out-degree $0$, merging sinks creates no paths continuing past a sink and therefore preserves syntactic read-once, preserves $f_D$, and cannot increase $|D|$.

If $t_1$ is absent (unreachable from $s$), then $D^{-1}(1) = \emptyset$, the empty disjoint union ($K = 0 \le 2S$). Assume now that $t_1$ is reachable from $s$ and let $V_{\mathrm{in}}$ be the set of decision nodes of the simplified program (so $|V_{\mathrm{in}}| \le |D| \le S$).

For every node $v$ in the simplified program, define:
- $\mathrm{Past}(v) := \{y \in Y : \text{some directed path from } s \text{ to } v \text{ visits a decision node labeled } y \text{ strictly before } v\}$,
- $\mathrm{Fut}(v) := \{y \in Y : \text{some directed path starting at } v \text{ visits a decision node labeled } y \text{ (including } v \text{ itself)}\}$.

Note two key properties:
1. **Disjointness:** $\mathrm{Past}(v) \cap \mathrm{Fut}(v) = \emptyset$ for every node $v$. Indeed, if $y \in \mathrm{Past}(v) \cap \mathrm{Fut}(v)$, concatenating a path from $s$ to $v$ testing $y$ before $v$ with a path from $v$ to a decision node labeled $y$ (extended arbitrarily to a sink, which is always possible since $D$ is a finite DAG with out-degree $2$ at every decision node) yields a directed path testing $y$ twice, contradicting syntactic read-once.
2. **Strict monotonicity along edges:** For every labeled edge $e = (u, b, w)$ (where $u \in V_{\mathrm{in}}$ is labeled $x_u$ and $b \in \{0,1\}$), every path from $s$ to $u$ extends via $e$ to a path from $s$ to $w$ passing through $u$ strictly before $w$. Hence $\mathrm{Past}(u) \cup \{x_u\} \subseteq \mathrm{Past}(w)$. Because $x_u \in \mathrm{Fut}(u)$ and $\mathrm{Past}(u) \cap \mathrm{Fut}(u) = \emptyset$, we have $x_u \notin \mathrm{Past}(u)$, and therefore
   $$|\mathrm{Past}(w)| \ge |\mathrm{Past}(u)| + 1 > |\mathrm{Past}(u)|.$$

We now consider the two exhaustive cases for $|\mathrm{Past}(t_1)|$:

**Case A ($|\mathrm{Past}(t_1)| < k$).** Set $P^* := \mathrm{Past}(t_1)$. Let $A^* \subseteq \{0,1\}^{P^*}$ be the set of partial assignments $\alpha \in \{0,1\}^{P^*}$ consistent with at least one directed path from $s$ to $t_1$. We claim that $y \in D^{-1}(1) \iff y|_{P^*} \in A^*$:
- ($\Rightarrow$) Every decision node on $P(y)$ lies on a path from $s$ to $t_1$, so its variable belongs to $P^*$; hence $P(y)$ witnesses $y|_{P^*} \in A^*$.
- ($\Leftarrow$) If $\pi = (s = w_0 \xrightarrow{b_1} w_1 \xrightarrow{b_2} \dots \xrightarrow{b_L} w_L = t_1)$ is consistent with $y|_{P^*}$, every decision node $w_i$ ($0 \le i < L$) has label in $P^*$, so $y(x_{w_i}) = b_{i+1}$. By induction on $i$, the deterministic computation path $P(y)$ follows $\pi$ to $t_1$, so $y \in D^{-1}(1)$.

Since $|P^*| < k$, pick any $U^* \supseteq P^*$ with $|U^*| = k$ and set $V^* := Y \setminus U^*$ ($|V^*| = M - k$). Then $D^{-1}(1) = \{u \in \{0,1\}^{U^*} : u|_{P^*} \in A^*\} \times \{0,1\}^{V^*}$ is a single balanced combinatorial rectangle ($K = 1 \le 2S$, as $S \ge 1$).

**Case B ($|\mathrm{Past}(t_1)| \ge k$).** Define the set of *crossing labeled edges*
$$E_{\mathrm{cross}} := \big\{e = (u, b, w) : u \in V_{\mathrm{in}},\, b \in \{0,1\},\, w = \mathrm{child}_b(u),\, |\mathrm{Past}(u)| < k \le |\mathrm{Past}(w)|\big\}.$$
Note that two parallel edges $(u, 0, w)$ and $(u, 1, w)$ with the same endpoints are distinct elements of $E_{\mathrm{cross}}$. The total number of labeled edges in the simplified program is $2|V_{\mathrm{in}}| \le 2S$, so $K := |E_{\mathrm{cross}}| \le 2S$.

For each $e = (u, b, w) \in E_{\mathrm{cross}}$, define
$$R_e := \big\{y \in D^{-1}(1) : P(y) \text{ traverses labeled edge } e\big\}.$$
1. **Exact disjoint partition:** For every $y \in D^{-1}(1)$, its computation path $P(y) = (s = v_0 \xrightarrow{e_1} v_1 \xrightarrow{e_2} \dots \xrightarrow{e_L} v_L = t_1)$ has $|\mathrm{Past}(v_0)| = 0 < k \le |\mathrm{Past}(v_L)|$ and strictly increasing sequence $|\mathrm{Past}(v_0)| < |\mathrm{Past}(v_1)| < \dots < |\mathrm{Past}(v_L)|$. Hence there is a **unique** index $j \in \{1, \dots, L\}$ such that $|\mathrm{Past}(v_{j-1})| < k \le |\mathrm{Past}(v_j)|$, i.e., $e_j \in E_{\mathrm{cross}}$. Because $P(y)$ is unique for each $y$ (determinism), every $y \in D^{-1}(1)$ lies in $R_e$ for **exactly one** $e \in E_{\mathrm{cross}}$. Thus $D^{-1}(1) = \bigsqcup_{e \in E_{\mathrm{cross}}} R_e$.
2. **Each $R_e$ is a balanced combinatorial rectangle:** Fix $e = (u, b, w) \in E_{\mathrm{cross}}$ and set $P_e := \mathrm{Past}(u) \cup \{x_u\}$ and $F_e := \mathrm{Fut}(w)$.
   - Since $P_e \subseteq \mathrm{Past}(w)$ and $\mathrm{Past}(w) \cap \mathrm{Fut}(w) = \emptyset$, we have $P_e \cap F_e = \emptyset$.
   - Since $|\mathrm{Past}(u)| \le k - 1$, we have $|P_e| = |\mathrm{Past}(u)| + 1 \le k$.
   - Since $|\mathrm{Past}(w)| \ge k$ and $\mathrm{Past}(w) \cap F_e = \emptyset$, we have $|F_e| \le M - |\mathrm{Past}(w)| \le M - k$.
   - Consequently $|Y \setminus (P_e \cup F_e)| = M - |P_e| - |F_e| \ge k - |P_e| \ge 0$, so adding any $k - |P_e|$ variables from $Y \setminus (P_e \cup F_e)$ to $P_e$ produces a partition $(U_e, V_e)$ of $Y$ with $P_e \subseteq U_e$, $F_e \subseteq V_e$, $|U_e| = k$, and $|V_e| = M - k$.

   Now let $A_e \subseteq \{0,1\}^{P_e}$ be the set of partial assignments consistent with at least one path from $s$ to $u$ followed by labeled edge $e = (u, b, w)$, and let $C_e \subseteq \{0,1\}^{F_e}$ be the set of partial assignments under which deterministic execution starting at $w$ reaches $t_1$. By the same determinism induction as in Case A (every decision node on any path from $s$ to $u$, together with $u$, has label in $P_e$), $P(y)$ traverses $e$ iff $y|_{P_e} \in A_e$. Meanwhile, every decision node reachable from $w$ has label in $F_e$, so deterministic execution from $w$ reaches $t_1$ iff $y|_{F_e} \in C_e$. Therefore
   $$y \in R_e \iff \big(y|_{P_e} \in A_e\big) \land \big(y|_{F_e} \in C_e\big),$$
   so $R_e = \widetilde{A}_e \times \widetilde{C}_e$ on $(U_e, V_e)$ where $\widetilde{A}_e := \{u' \in \{0,1\}^{U_e} : u'|_{P_e} \in A_e\}$ and $\widetilde{C}_e := \{v' \in \{0,1\}^{V_e} : v'|_{F_e} \in C_e\}$. $\square$

### Lemma 6 (Pointwise Halving Identity and Single-Block Deterministic $\mathrm{BP1}$ Bound)
*Let $n \ge 2$ and let $D$ be any deterministic $\mathrm{BP1}$ on $\{0,1\}^{n \times n}$ of size $|D| \le S$ satisfying $D(Y) \le S_n(Y)$ for all $Y \in \{0,1\}^{n \times n}$ (i.e., $D^{-1}(1) \subseteq S_n^{-1}(1)$). With $E = \{Y : R_n(Y) = 1 \land C_n(Y) = 1\}$, we have*
$$\Pr[D(Y) = 1 \land Y \in E] \ge \frac{1}{2}\Pr[D(Y) = 1] - S \cdot 2^{-\lceil n/4 \rceil / 2} \ge \frac{1}{2}\Pr[D(Y) = 1] - S \cdot 2^{-n/8}.$$

*Proof.* First observe the **pointwise halving identity**: for every $Y \in S_n^{-1}(1)$,
$$\mathbf{1}_E(Y) = \frac{1 + (-1)^{R_n(Y) \oplus C_n(Y)}}{2}.$$
Indeed, because $S_n(Y) = R_n(Y) \lor C_n(Y) = 1$, the pair $(R_n(Y), C_n(Y))$ takes only three possible values:
- $(1, 1)$: LHS $= 1$, RHS $= \frac{1 + (-1)^0}{2} = 1$;
- $(1, 0)$: LHS $= 0$, RHS $= \frac{1 + (-1)^1}{2} = 0$;
- $(0, 1)$: LHS $= 0$, RHS $= \frac{1 + (-1)^1}{2} = 0$.

Now apply Lemma 5 to $D$ with $M = n^2$ and $k = \lfloor n^2/2 \rfloor \in \{1, \dots, n^2 - 1\}$, obtaining a pairwise disjoint partition $D^{-1}(1) = \bigsqcup_{j=1}^K R_j$ with $K \le 2S$, where each $R_j \subseteq D^{-1}(1) \subseteq S_n^{-1}(1)$ is a balanced combinatorial rectangle on a partition $(U_j, V_j)$ of $[n]^2$ with $|U_j| = \lfloor n^2/2 \rfloor$.

For each $j \in \{1, \dots, K\}$, because $R_j \subseteq S_n^{-1}(1)$, the pointwise halving identity holds at every $Y \in R_j$. Multiplying by $\mathbf{1}_{R_j}(Y)$ and taking expectation over uniform $Y \in \{0,1\}^{n \times n}$ gives
$$\Pr[Y \in R_j \land Y \in E] = \frac{1}{2}\Pr[Y \in R_j] + \frac{1}{2}\mathbb{E}\!\left[\mathbf{1}_{R_j}(Y)(-1)^{R_n(Y) \oplus C_n(Y)}\right].$$
By Lemma 4, the crossing biadjacency matrix $A_R + A_C$ of $Q_n = R_n \oplus C_n$ across $(U_j, V_j)$ has $\mathbb{F}_2$-rank $r_j \ge \lceil n/4 \rceil$. By Lemma 2,
$$\left|\mathbb{E}\!\left[\mathbf{1}_{R_j}(Y)(-1)^{R_n(Y) \oplus C_n(Y)}\right]\right| \le 2^{-r_j/2} \le 2^{-\lceil n/4 \rceil / 2} \le 2^{-n/8}.$$
Therefore $\Pr[Y \in R_j \land Y \in E] \ge \frac{1}{2}\Pr[Y \in R_j] - \frac{1}{2} \cdot 2^{-\lceil n/4 \rceil / 2}$. Summing over $j = 1, \dots, K$ and using pairwise disjointness of $R_1, \dots, R_K$ together with $K \le 2S$:
$$\Pr[D(Y) = 1 \land Y \in E] = \sum_{j=1}^K \Pr[Y \in R_j \land Y \in E] \ge \frac{1}{2}\sum_{j=1}^K \Pr[Y \in R_j] - \frac{K}{2} 2^{-\lceil n/4 \rceil / 2} \ge \frac{1}{2}\Pr[D(Y) = 1] - S \cdot 2^{-\lceil n/4 \rceil / 2}.$$
Since $\lceil n/4 \rceil / 2 \ge n/8$, this yields the stated bound. $\square$

---

## 7. Multi-Block Restriction Telescoping and Proof of Theorem 1 and Corollaries 2–3

### Lemma 7 (Acceptance-Probability Upper Bound for a Single Deterministic $\mathrm{BP1}$)
*Let $n \ge 8$, $m \ge 1$, and let $B$ be any deterministic $\mathrm{BP1}$ on $X = (X^{(1)}, \dots, X^{(m)}) \in (\{0,1\}^{n \times n})^m$ of size $|B| \le S$ satisfying $B(X) \le F_{m,n}(X)$ for all $X$. Then*
$$\Pr_X[B(X) = 1] \le \left(\frac{17}{32}\right)^m + \frac{64}{15} S \cdot 2^{-n/8} < \left(\frac{17}{32}\right)^m + 5 S \cdot 2^{-n/8}.$$

*Proof.* By Proposition 1 we may assume without loss of generality that $B$ is syntactically read-once of size $\le S$. For each $t \in \{0, 1, \dots, m\}$, define the event
$$\mathcal{E}_t := \big\{X = (X^{(1)}, \dots, X^{(m)}) : X^{(1)} \in E,\, \dots,\, X^{(t)} \in E\big\}$$
(with $\mathcal{E}_0 := (\{0,1\}^{n \times n})^m$) and set
$$p_t := \Pr_X[B(X) = 1 \land X \in \mathcal{E}_t].$$
Observe that $p_0 = \Pr_X[B(X) = 1]$ and $p_m \le \Pr_X[X \in \mathcal{E}_m] = q^m$ by independence of the $m$ blocks, where $q = \Pr[Y \in E]$.

Fix any $t \in \{0, 1, \dots, m-1\}$, and split $X = (Z, Y)$ where $Y := X^{(t+1)} \in \{0,1\}^{n \times n}$ and $Z := X^{(-(t+1))} \in (\{0,1\}^{n \times n})^{m-1}$ comprises all other $m-1$ blocks. The event $\mathcal{E}_t$ depends only on $X^{(1)}, \dots, X^{(t)}$ (part of $Z$); write $Z \in \mathcal{E}'_t$ for this event, so $\Pr_Z[Z \in \mathcal{E}'_t] = q^t$ and $X \in \mathcal{E}_{t+1} \iff (Z \in \mathcal{E}'_t) \land (Y \in E)$.

For every fixed $z \in (\{0,1\}^{n \times n})^{m-1}$, Proposition 3 yields a syntactic deterministic $\mathrm{BP1}$ $B_z$ on block $Y = X^{(t+1)}$ of size $|B_z| \le |B| \le S$ computing $B_z(Y) = B(z, Y)$. Moreover, for every $Y \in \{0,1\}^{n \times n}$,
$$B_z(Y) = B(z, Y) \le F_{m,n}(z, Y) = \bigwedge_{k=1}^m S_n(X^{(k)}) \le S_n(Y).$$
Applying Lemma 6 to $B_z$ gives
$$\Pr_Y[B_z(Y) = 1 \land Y \in E] \ge \frac{1}{2}\Pr_Y[B_z(Y) = 1] - S \cdot 2^{-n/8}.$$
Multiplying by $\mathbf{1}[Z \in \mathcal{E}'_t]$ and taking expectation over $Z$ (independent of $Y$):
$$p_{t+1} = \mathbb{E}_Z\!\left[\mathbf{1}[Z \in \mathcal{E}'_t]\, \Pr_Y[B_Z(Y) = 1 \land Y \in E]\right] \ge \frac{1}{2}\mathbb{E}_Z\!\left[\mathbf{1}[Z \in \mathcal{E}'_t]\, \Pr_Y[B_Z(Y) = 1]\right] - S \cdot 2^{-n/8} \cdot \Pr_Z[Z \in \mathcal{E}'_t],$$
that is,
$$p_{t+1} \ge \frac{1}{2} p_t - S \cdot 2^{-n/8} \cdot q^t \qquad \forall t \in \{0, 1, \dots, m-1\}.$$
Rearranging and multiplying by $2^t$ yields
$$2^t p_t - 2^{t+1} p_{t+1} \le 2^{t+1} q^t \cdot S \cdot 2^{-n/8}.$$
Summing (telescoping) over $t = 0, 1, \dots, m-1$ gives
$$p_0 - 2^m p_m \le S \cdot 2^{-n/8} \sum_{t=0}^{m-1} 2^{t+1} q^t.$$
By Lemma 3 (since $n \ge 8$), we have $q < \frac{17}{64}$, so $2q < \frac{17}{32} < 1$. Therefore $2^m p_m \le (2q)^m < (\frac{17}{32})^m$ and
$$\sum_{t=0}^{m-1} 2^{t+1} q^t = 2 \sum_{t=0}^{m-1} (2q)^t < \frac{2}{1 - 2q} < \frac{2}{1 - 17/32} = \frac{64}{15} < 5.$$
Consequently,
$$\Pr_X[B(X) = 1] = p_0 \le \left(\frac{17}{32}\right)^m + \frac{64}{15} S \cdot 2^{-n/8} < \left(\frac{17}{32}\right)^m + 5 S \cdot 2^{-n/8}. \qquad \square$$

### Proof of Theorem 1(2), Theorem 1(3), Corollary 2, and Corollary 3

Fix any $N \ge 512$, with $n = n(N) \ge 16$, $m = \lfloor n/8 \rfloor \ge 2$, and $N_0 = m n^2 \le N$.

**Padding relation between $m$ and $N$:** Set $n' := 8(m + 1)$. Since $m = \lfloor n/8 \rfloor$, we have $n < 8(m + 1) = n'$. By maximality of $n$ in the definition of $n(N)$,
$$N < \left\lfloor \frac{n'}{8} \right\rfloor (n')^2 = (m + 1) \cdot 64(m + 1)^2 = 64(m + 1)^3.$$
Taking cube roots gives $m + 1 > \frac{1}{4} N^{1/3}$, i.e.,
$$4m > N^{1/3} - 4.$$

**Proof of Theorem 1(2):** Suppose $f_N = \bigvee_{r=1}^R B_r$ where each $B_r$ is a (syntactic or semantic) deterministic $\mathrm{BP1}$ on $X_N$ of size $|B_r| \le S_{\max}$ (note $R \ge 1$ and $S_{\max} \ge 1$ since $f_N \not\equiv 0$). By Propositions 1 and 3, fixing the $N - N_0$ padding variables to $0$ yields syntactic deterministic $\mathrm{BP1}$s $B'_1, \dots, B'_R$ on $(X^{(1)}, \dots, X^{(m)})$ with $|B'_r| \le |B_r| \le S_{\max}$ and $F_{m,n} = \bigvee_{r=1}^R B'_r$. In particular, $B'_r \le F_{m,n}$ for every $r \in \{1, \dots, R\}$.

By Lemma 3 (since $n \ge 16 \ge 8$) and independence of the $m$ blocks,
$$\Pr[F_{m,n}(X) = 1] = \big(\Pr[S_n(Y) = 1]\big)^m > \left(\frac{23}{32}\right)^m.$$
Applying the union bound and Lemma 7 to each $B'_r$ gives
$$\left(\frac{23}{32}\right)^m < \sum_{r=1}^R \Pr[B'_r(X) = 1] \le R\left(\frac{17}{32}\right)^m + \frac{64}{15} \left(\sum_{r=1}^R |B'_r|\right) 2^{-n/8}. \tag{$\star$}$$
Because $m = \lfloor n/8 \rfloor \le n/8$, we have $2^{-n/8} \le 2^{-m} = \left(\frac{16}{32}\right)^m < \left(\frac{17}{32}\right)^m$. Moreover, $\sum_{r=1}^R |B'_r| \le R S_{\max}$ and $R \le R S_{\max}$ (as $S_{\max} \ge 1$). Substituting both into $(\star)$ yields
$$\left(\frac{23}{32}\right)^m < \left(1 + \frac{64}{15}\right) R S_{\max} \left(\frac{17}{32}\right)^m = \frac{79}{15} R S_{\max} \left(\frac{17}{32}\right)^m,$$
so
$$R \cdot S_{\max} > \frac{15}{79}\left(\frac{23}{17}\right)^m.$$
We now convert this into an explicit base-$2$ lower bound in terms of $N^{1/3}$ using two exact integer inequalities:
1. $23^5 = 6{,}436{,}343 > 5{,}679{,}428 = 4 \cdot 17^5$, hence $\left(\frac{23}{17}\right)^5 > 2^2$ and $\left(\frac{23}{17}\right)^{10m} > 2^{4m} > 2^{N^{1/3} - 4} = \frac{1}{16} \cdot 2^{N^{1/3}}$.
2. $16 \cdot 79^{10} = 151{,}492{,}417{,}322{,}029{,}555{,}216 < 162{,}889{,}462{,}677{,}744{,}140{,}625 = 105^{10} = 7^{10} \cdot 15^{10}$, hence $\left(\frac{15}{79}\right)^{10} \cdot \frac{1}{16} > 7^{-10}$.

Raising $R \cdot S_{\max} > \frac{15}{79} \left(\frac{23}{17}\right)^m$ to the $10$th power gives
$$(R \cdot S_{\max})^{10} > \left(\frac{15}{79}\right)^{10} \left(\frac{23}{17}\right)^{10m} > \left(\frac{15}{79}\right)^{10} \cdot \frac{1}{16} \cdot 2^{N^{1/3}} > 7^{-10} \cdot 2^{N^{1/3}},$$
and taking positive $10$th roots yields
$$R \cdot S_{\max} > \frac{1}{7} \cdot 2^{\frac{1}{10} N^{1/3}},$$
proving Theorem 1(2).

**Proof of Theorem 1(3):** Let $G$ be any guess-and-verify $\mathrm{BP1}$ of total size $S = |G|$ computing $f_N$. By Proposition 2, $f_N = \bigvee_{r=1}^R B_r$ with $R \le S$ and $\max_r |B_r| = S_{\max} \le S$. Hence $S^2 \ge R \cdot S_{\max} > \frac{1}{7} \cdot 2^{\frac{1}{10} N^{1/3}}$. Because $7 < 9 = 3^2$, taking square roots gives
$$S > \frac{1}{\sqrt{7}} \cdot 2^{\frac{1}{20} N^{1/3}} > \frac{1}{3} \cdot 2^{\frac{1}{20} N^{1/3}} = 2^{\Omega(N^{1/3})}.$$

**Proof of Corollary 2 (PBDDs):** Let $P = (B_1, \dots, B_k)$ be any $k$-PBDD computing $f_N$ of total size $S = \sum_{r=1}^k |B_r|$. Because every OBDD is a deterministic $\mathrm{BP1}$ of size $\ge 1$, we have $k \le S$ and $\sum_{r=1}^k |B'_r| \le S$ after setting the padding variables to $0$. Plugging directly into $(\star)$ (without losing a factor of $S_{\max}$) gives
$$\left(\frac{23}{32}\right)^m < k\left(\frac{17}{32}\right)^m + \frac{64}{15} S \cdot 2^{-n/8} < \frac{79}{15} S \left(\frac{17}{32}\right)^m \implies S > \frac{15}{79}\left(\frac{23}{17}\right)^m > \frac{1}{7} \cdot 2^{\frac{1}{10} N^{1/3}}.$$

**Proof of Corollary 3 (One-sided-error randomized $\mathrm{BP1}$s):** Restricting each $B \in \mathrm{supp}(\mu)$ by setting the $N - N_0$ padding variables to $0$ gives a distribution $\mu'$ over deterministic $\mathrm{BP1}$s $B'$ on $(X^{(1)}, \dots, X^{(m)})$ of size $\le S$ such that $B' \le F_{m,n}$ for every $B' \in \mathrm{supp}(\mu')$ and $\Pr_{B' \sim \mu'}[B'(X) = 1] \ge \varepsilon$ for every $X \in F_{m,n}^{-1}(1)$. Taking expectation over uniform $X$ and applying Lemma 7 yields
$$\varepsilon \left(\frac{23}{32}\right)^m < \varepsilon \Pr_X[F_{m,n}(X) = 1] \le \mathbb{E}_{B' \sim \mu'}\!\left[\Pr_X[B'(X) = 1]\right] \le \left(\frac{17}{32}\right)^m + \frac{64}{15} S \cdot 2^{-n/8} < \frac{79}{15} S \left(\frac{17}{32}\right)^m,$$
since $S \ge 1$ and $2^{-n/8} < (17/32)^m$. Dividing by $\varepsilon \cdot \frac{79}{15} (17/32)^m$ gives $S/\varepsilon > \frac{15}{79}(23/17)^m > \frac{1}{7} \cdot 2^{\frac{1}{10} N^{1/3}}$. $\square$

---

## 8. Mechanical Verification and Provenance

The accompanying pure-stdlib exact-arithmetic script `verify.py` (using only exact `int` and `fractions.Fraction`; zero floats, zero `ast.Div`, zero `ast.Pow`, zero `pow()`, zero `random`) mechanically verifies:
1. Explicit DAG construction of $G_{m,n}$, unique-source reachability, acyclicity, syntactic read-once on every path, exact node count $m(8n^2 - 4n - 7) + 2 < 8N$ (and $19m + 2$ for $n = 2$), and exact evaluation against brute-force truth tables (exhaustive over all $2^{m n^2}$ inputs for $(m, n) \in \{(1,2), (1,3), (1,4), (2,2)\}$ and $4{,}096$ deterministic-LCG inputs each for $(2,3)$ and $(3,2)$), plus structural/size checks up to $(m, n) = (4, 32)$.
2. Exact 2-step recurrence $\mu_n = 2^{-\lfloor n/2 \rfloor}$ ($n = 1, \dots, 12$), exact biases $\mathbb{E}[(-1)^{R_n}]$, $\mathbb{E}[(-1)^{R_n \oplus C_n}]$, $\Pr[S_n = 1]$, and $q$ via exhaustive evaluation ($n = 2, 3, 4$) and exact row-by-row integer Walsh–Hadamard transfer matrix ($n = 2, \dots, 10$, cross-checked against direct $O(4^n)$ transfer matrix for $n = 2, \dots, 6$ and exhaustive truth tables for $n = 2, 3, 4$, confirming $(\mathbb{E}[(-1)^{R_n \oplus C_n}])^2 \le 2^{-n}$ for all $n \le 10$ and $\Pr[S_n = 1] > 23/32$, $q_n < 17/64$ for $n = 8, 9, 10$).
3. Exact $\mathbb{F}_2$-rank $\mathrm{rank}_{\mathbb{F}_2}(A_R + A_C) \ge \lceil n/4 \rceil$, split-row/column bound $s_{\mathrm{row}} + s_{\mathrm{col}} \ge n$, and explicit zero-cross-edge $I_r$ submatrix across **all** $\binom{n^2}{\lfloor n^2/2 \rfloor}$ balanced cuts for $n = 2, 3, 4$ ($6 + 126 + 12{,}870 = 13{,}002$ cuts) and adversarial + deterministic-LCG balanced cuts (half-grid, checkerboard, L-shape, corner square, triangle, concentric square, stripes) for $n \in \{5, \dots, 25\}$ (even and odd).
4. Pointwise halving identity on all truth-table entries and exact Cauchy–Schwarz discrepancy bound $(\mathbb{E}[\mathbf{1}_R (-1)^Q])^2 \le \Pr[R] \cdot 2^{-r}$ with nontrivial diagonal terms $q_U, q_V$.
5. Exact $\mathrm{Past}(v)/\mathrm{Fut}(v)$ disjoint balanced rectangle decomposition (Lemma 5) on deterministic $\mathrm{BP1}$s with skipped variables, parallel edges, merged paths, $|\mathrm{Past}(t_1)| < k$, and $|\mathrm{Past}(t_1)| \ge k$, plus top-guessing-DAG canonical disjunction decomposition (Proposition 2), contraction closure (Proposition 3), and single-/multi-block inequalities (Lemmas 6–7).
6. All non-asymptotic rational/integer inequalities ($23^5 > 4 \cdot 17^5$, $16 \cdot 79^{10} < 105^{10}$, telescoping sum $< 64/15 < 5$, and padding bounds for $N \in [512, 10000]$ plus boundary cases up to $N > 6.5 \times 10^7$).

**Verification command:**
```bash
.venv/bin/python -B -W error -u targets/bollig-tr00-048-guess-verify-bp1/verify.py
```

**Status label:** Written proof with exact-arithmetic mechanical verification of constructions, key lemmas on small cases, and all non-asymptotic rational/integer inequalities (pending independent blind audit; not peer-reviewed).
