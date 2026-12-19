# A Non-Semilinear Binary Commutative Language in `CREG`

**Target:** S. Crespi Reghizzi and P. San Pietro, *"Commutative Languages and their Composition by Consensual Methods"*, `arXiv:1405.5604v1` [cs.FL] / *EPTCS* **151**:216–230 (2014), `doi:10.4204/EPTCS.151.15`, *"Unanswered questions"* (p. 229):
> *"A different kind of problem is whether the only commutative languages that are in CREG are semilinear; for instance, the nonsemilinear non-commutative language $\{ba^1ba^2ba^3 \dots ba^k \mid k \ge 1\}$ is in CREG, but, for its commutative closure, we do not know of a consensually regular specification."*

We answer the main question in the **negative**: there is an explicit **binary** commutative language $L \in \mathbf{CREG}$ whose Parikh image is finite for each fixed $|w|_a = k \ge 1$ and achieves $\max\{|w|_b : w \in L, |w|_a = k\} = 12(2^k - 1) = \Theta(2^k)$.

---

## Definitions (from `1405.5604` §2.1, pp. 218–220)

Fix $\Sigma := \{a, b\}$, its dotted copy $\mathring{\Sigma} := \{\mathring{a}, \mathring{b}\}$, and $\tilde{\Sigma} := \Sigma \cup \mathring{\Sigma}$. The partial, commutative, associative match operator $@ : \tilde{\Sigma} \times \tilde{\Sigma} \to \tilde{\Sigma}$ satisfies $a @ \mathring{a} = \mathring{a} @ a = a$, $\mathring{a} @ \mathring{a} = \mathring{a}$, $b @ \mathring{b} = \mathring{b} @ b = b$, $\mathring{b} @ \mathring{b} = \mathring{b}$, and is undefined otherwise; it extends letter-by-letter to equal-length words (with $\epsilon @ \epsilon = \epsilon$). For a language $B \subseteq \tilde{\Sigma}^*$, $B^{0@} := B$, $B^{i@} := B^{(i-1)@} @ B$ for $i \ge 1$, $B^@ := \bigcup_{i \ge 0} B^{i@}$, and $C(B) := B^@ \cap \Sigma^*$. Thus $w \in C(B)$ iff there exist $m \ge 1$ and $w_1, \dots, w_m \in B$ of length $|w|$ such that $w_1 @ \cdots @ w_m = w$ — equivalently, at each position $p \in \{1, \dots, |w|\}$, **exactly one** word $w_h$ carries the undotted letter $w[p] \in \Sigma$, while every other word $w_j$ ($j \ne h$) carries the dotted copy $\mathring{w[p]} \in \mathring{\Sigma}$. A language $L$ is in $\mathbf{CREG}$ iff $L = C(B)$ for some regular language $B \subseteq \tilde{\Sigma}^+ \setminus \mathring{\Sigma}^+$.

Let $\pi_{\tilde{b}} : \tilde{\Sigma}^* \to \{b, \mathring{b}\}^*$ be the erasing homomorphism keeping $b, \mathring{b}$ and erasing $a, \mathring{a}$.

---

## Construction

Define the following regular languages over $\{b, \mathring{b}\}$ (using the six 4-letter block tokens
$$e_0 := \mathring{b}\mathring{b}\mathring{b}\mathring{b}, \quad p_1 := bb\mathring{b}\mathring{b}, \quad p_2 := b\mathring{b}bb, \quad y_w := \mathring{b}\mathring{b}b\mathring{b}, \quad z_w := \mathring{b}\mathring{b}\mathring{b}b, \quad w_y := \mathring{b}b\mathring{b}\mathring{b}$$
for clarity — note their undotted positions in a 4-letter block $\{0, 1, 2, 3\}$ are $\emptyset$, $\{0, 1\}$, $\{0, 2, 3\}$, $\{2\}$, $\{3\}$, $\{1\}$ respectively!):

$$R_C := e_0^*\, p_1^+\, p_2^+\, e_0^*,$$
$$R_{W\to} := \bigl(e_0 \cup w_y\, e_0^*\, y_w\bigr)^* \bigl(\epsilon \cup w_y\, e_0^*\bigr),$$
$$R_{\mathrm{seed}} := y_w\, R_{W\to}, \qquad R_Z := e_0^*\, z_w\, R_{W\to}.$$

Now define three languages over $\tilde{\Sigma}$:
- $B_C := \{u \in \tilde{\Sigma}^* : |u|_a = 1,\; |u|_{\mathring{a}} \ge 0,\; \pi_{\tilde{b}}(u) \in R_C\}$,
- $B_{\mathrm{seed}} := \{u \in \tilde{\Sigma}^* : |u|_a = 0,\; \pi_{\tilde{b}}(u) \in R_{\mathrm{seed}}\}$,
- $B_Z := \{u \in \tilde{\Sigma}^* : |u|_a = 0,\; \pi_{\tilde{b}}(u) \in R_Z\}$,

and set $B := B_C \cup B_{\mathrm{seed}} \cup B_Z$ and $L := C(B)$.

**Regularity & non-emptiness condition:** Each of $B_C, B_{\mathrm{seed}}, B_Z$ is the intersection of a regular counting condition on $|u|_a$ with the inverse homomorphic image $\pi_{\tilde{b}}^{-1}(\text{regular})$, hence is regular; thus $B$ is regular, so $L = C(B) \in \mathbf{CREG}$. Every word in $B_C$ contains one $a$, every word in $B_{\mathrm{seed}}$ contains $y_w$ (one $b$), and every word in $B_Z$ contains $z_w$ (one $b$), so $B \subseteq \tilde{\Sigma}^+ \setminus \mathring{\Sigma}^+$.

---

## Theorem 1

The language $L = C(B) \in \mathbf{CREG}$ satisfies:
1. $L$ is **commutative** (i.e., $w \in L$ depends only on $(|w|_a, |w|_b)$);
2. For all $k, M \in \mathbb{N}$, letting $N := M/4$ when $4 \mid M$,
   - If $k = 0$, then no word with $|w|_a = 0$ lies in $L$;
   - If $k \ge 1$ and $w \in L$ with $|w|_a = k, |w|_b = M$, then $4 \mid M$ and **$8k \le M \le 12(2^k - 1)$**;
   - Conversely, for **every** $k \ge 1$, **every** word $w \in \{a, b\}^*$ with $|w|_a = k$ and $|w|_b = 12(2^k - 1)$ lies in $L$.
3. $L$ is **not semilinear**.

### Proof

**Part 1 (Commutativity).** Suppose $w \in L$, witnessed by $w = u_1 @ \cdots @ u_m$ with $u_1, \dots, u_m \in B$. For each position $p \in \{1, \dots, |w|\}$, let $h(p) \in \{1, \dots, m\}$ be the unique owner index ($u_{h(p)}[p] = w[p] \in \Sigma$). Let $w'$ be any permutation of $w$ with $|w'|_a = |w|_a$ and $|w'|_b = |w|_b$. Construct $u_1', \dots, u_m'$ of length $|w|$ as follows:
- Map the $b$-positions of $w'$ in increasing order bijectively to the $b$-positions of $w$ in increasing order, and transfer each owner index $h(p)$ accordingly (preserving $\pi_{\tilde{b}}(u_j') = \pi_{\tilde{b}}(u_j)$ for every $j = 1, \dots, m$!).
- Map the $a$-positions of $w'$ bijectively to the $a$-positions of $w$, and transfer each owner index $h(p)$ accordingly (preserving $|u_j'|_a = |u_j|_a$ for every $j = 1, \dots, m$!).

Then each $u_j'$ belongs to the exact same component ($B_C, B_{\mathrm{seed}}$, or $B_Z$) as $u_j$, and at every position of $w'$ a unique $u_j'$ is undotted, so $w' = u_1' @ \cdots @ u_m' \in L$. Thus $L$ is commutative! $\square$

**Part 2a (Soundness: $k \ge 1$, $4 \mid M$, and $8k \le M \le 12(2^k - 1)$).** Suppose $w = u_1 @ \cdots @ u_m \in L$ with $k := |w|_a$ and $M := |w|_b$. Every $u_j \in B$ has $|\pi_{\tilde{b}}(u_j)| = M$ divisible by $4$ (since all block tokens have length $4$), so $M = 4N$ for some integer $N \ge 0$. Note $M > 0$ because: if $M = 0$, no $u_j$ can be in $B_{\mathrm{seed}}$ or $B_Z$ (both contain at least one $b$), nor in $B_C$ (all words in $R_C$ have length $\ge 8$), contradicting $m \ge 1$. So $N \ge 1$.

Now partition the $M = 4N$ positions of $\pi_{\tilde{b}}$ into $N$ consecutive 4-letter blocks $t = 0, 1, \dots, N-1$, with offsets $o \in \{0, 1, 2, 3\}$ inside each block. Inspect the undotted positions (offset $o$):
- **Offset $o = 0$:** Every block of $R_{\mathrm{seed}}$ and $R_Z$ has $\mathring{b}$ at offset $0$ (since $e_0, y_w, z_w, w_y$ all start with $\mathring{b}$!). Only blocks $p_1, p_2$ of $R_C$ have $b$ at offset $0$.
  - Because $u_1 @ \cdots @ u_m = w$ must have exactly one undotted $b$ at offset $0$ of every block $t \in \{0, \dots, N-1\}$, the number of $B_C$-threads (which equals $|w|_a = k$, since each $B_C$-thread owns one $a$ and $B_{\mathrm{seed}}, B_Z$ own zero $a$'s!) must satisfy $k \ge 1$, AND the active intervals $I_1, \dots, I_k \subseteq \{0, \dots, N-1\}$ (where each $B_C$-thread outputs $p_1^+ p_2^+$) must be **pairwise disjoint** and **partition $\{0, \dots, N-1\}$**!
  - Relabeling the $k$ threads of $B_C$ in left-to-right order of their intervals gives $k$ consecutive rounds $I_1, \dots, I_k$, where round $i$ consists of $r_i \ge 1$ consecutive $p_1$-blocks (phase $P_{i, 1}$) followed by $s_i \ge 1$ consecutive $p_2$-blocks (phase $P_{i, 2}$). In particular,
    $$N = \sum_{i=1}^k (r_i + s_i) \ge 2k \implies M = 4N \ge 8k.$$

- **Worker automaton interpretation:** Each thread in $B_{\mathrm{seed}} \cup B_Z$ executes a deterministic 3-state transition over blocks $t = 0, 1, \dots, N-1$ with states $\{Z, Y, W\}$:
  - In state $Z$: $e_0 \mapsto Z$, $z_w \mapsto W$.
  - In state $Y$: $e_0 \mapsto Y$, $y_w \mapsto W$.
  - In state $W$: $e_0 \mapsto W$, $w_y \mapsto Y$.
  (Observe that $R_{\mathrm{seed}}$ accepts exactly runs starting in $Y$ whose very first transition at block $t = 0$ is $y_w : Y \to W$, and $R_Z$ accepts exactly runs starting in $Z$ that take $z_w : Z \to W$ at some block $t \in \{0, \dots, N-1\}$; both accept in $\{Y, W\}$!)
  *(Check this claim! In $R_{W\to} = (e_0 \cup w_y e_0^* y_w)^* (\epsilon \cup w_y e_0^*)$: from state $W$, staying in $W$ reads $e_0$; taking $w_y$ enters $Y$; from $Y$, staying in $Y$ reads $e_0^*$; taking $y_w$ returns to $W$; ending in $W$ or $Y$ matches $\epsilon \cup w_y e_0^*$!)*

- **Offsets $o = 1, 2, 3$ in each block $t$:** Since $I_1, \dots, I_k$ partition $\{0, \dots, N-1\}$, at each block $t$ a unique coordinator thread outputs $p_1$ or $p_2$ while all other $B_C$-threads output $e_0$. Thus the unique undotted $b$ at offsets $o = 1, 2, 3$ must be supplied as follows:
  - **If block $t$ is in phase $P_{i, 1}$ ($p_1 = bb\mathring{b}\mathring{b}$):** Offset $1$ is already covered by $p_1$ (so **no** worker can fire $w_y : W \to Y$!). Offsets $2$ and $3$ are uncovered by $B_C$, so **exactly one** worker fires $y_w : Y \to W$ (at offset $2$) AND **exactly one** worker fires $z_w : Z \to W$ (at offset $3$)!
  - **If block $t$ is in phase $P_{i, 2}$ ($p_2 = b\mathring{b}bb$):** Offsets $2$ and $3$ are already covered by $p_2$ (so **no** worker can fire $y_w : Y \to W$ or $z_w : Z \to W$!). Offset $1$ is uncovered by $B_C$, so **exactly one** worker fires $w_y : W \to Y$ (at offset $1$)!

- **Exact block-by-block counting:** First examine block $t = 0$, which is the first block of $P_{1, 1}$ (since $r_1 \ge 1$). At block $0$, offset $2$ must be covered by a thread firing $y_w$ at $t = 0$. The **only** threads starting in state $Y$ are $B_{\mathrm{seed}}$-threads, and every $B_{\mathrm{seed}}$-thread **must** fire $y_w$ at $t = 0$! Hence there is **exactly one** $B_{\mathrm{seed}}$-thread in the decomposition!
  Let $(y(t), w(t)) \in \mathbb{N}^2$ denote the numbers of worker threads in states $Y$ and $W$, respectively, **after** block $t$ (with initial values $(y(-1), w(-1)) = (1, 0)$ before block $0$):
  - Across phase $P_{i, 1}$ ($r_i$ blocks): each block executes one $Y \to W$ and one $Z \to W$ (and no $W \to Y$), so letting $(y_{i-1}, w_{i-1})$ be the counts entering round $i$ (with $(y_0, w_0) = (1, 0)$):
    $$r_i \le y_{i-1}, \qquad y'_i = y_{i-1} - r_i, \qquad w'_i = w_{i-1} + 2r_i.$$
  - Across phase $P_{i, 2}$ ($s_i$ blocks): each block executes one $W \to Y$ (and no $Y \to W$ or $Z \to W$), so:
    $$s_i \le w'_i = w_{i-1} + 2r_i, \qquad y_i = y_{i-1} - r_i + s_i, \qquad w_i = w_{i-1} + 2r_i - s_i.$$

  Summing gives the invariant $y_i + w_i = y_{i-1} + w_{i-1} + r_i \le 2y_{i-1} + w_{i-1} \le 2(y_{i-1} + w_{i-1})$. By induction from $y_0 + w_0 = 1$, for every $i = 1, \dots, k$:
  $$y_i + w_i \le 2^i, \qquad r_i \le y_{i-1} \le 2^{i-1}, \qquad s_i \le w_{i-1} + 2r_i = (y_{i-1} + w_{i-1}) + r_i - y_{i-1} \le y_{i-1} + w_{i-1} + r_i \le 2^i.$$
  *(Double-check that algebra! $w_{i-1} + 2r_i \le w_{i-1} + 2y_{i-1} \le 2(y_{i-1} + w_{i-1}) \le 2^i$, even simpler!)*
  Summing over $i = 1, \dots, k$:
  $$N = \sum_{i=1}^k (r_i + s_i) \le \sum_{i=1}^k (2^{i-1} + 2^i) = (2^k - 1) + 2(2^k - 1) = 3(2^k - 1).$$
  Hence $M = 4N \le 12(2^k - 1)$!

**Part 2b (Exact achievability of $M = 12(2^k - 1)$ for every $k \ge 1$).**
Set $r_i := 2^{i-1}$ and $s_i := 2^i$ for all $i = 1, \dots, k$, giving $N = \sum_{i=1}^k (2^{i-1} + 2^i) = 3(2^k - 1)$ and $M = 4N = 12(2^k - 1)$.
- Take $k$ threads in $B_C$ (partitioning $\{0, \dots, N-1\}$ into consecutive intervals $I_1, \dots, I_k$ with $I_i = p_1^{r_i} p_2^{s_i}$), $1$ thread in $B_{\mathrm{seed}}$, and $\sum_{i=1}^k r_i = 2^k - 1$ threads in $B_Z$, for a total of $m = k + 2^k$ threads.
- Inductively, entering round $i$ we have exactly $2^{i-1}$ worker threads in state $Y$ and $0$ in state $W$ (base $i = 1$: the unique $B_{\mathrm{seed}}$-thread sits in $Y$):
  - In phase $P_{i, 1}$ ($r_i = 2^{i-1}$ blocks): assign each of the $2^{i-1}$ threads currently in $Y$ to fire $y_w$ in one distinct block of $P_{i, 1}$, and assign $2^{i-1}$ fresh $B_Z$-threads to fire $z_w$ one in each block of $P_{i, 1}$; all other workers emit $e_0$. After $P_{i, 1}$, there are $0$ workers in $Y$ and $2^i$ in $W$.
  - In phase $P_{i, 2}$ ($s_i = 2^i$ blocks): assign each of the $2^i$ threads currently in $W$ to fire $w_y$ in one distinct block of $P_{i, 2}$; all other workers emit $e_0$. After $P_{i, 2}$, there are $2^i$ workers in $Y$ and $0$ in $W$.
- At block $t = 0$ (first block of $P_{1, 1}$), the unique $B_{\mathrm{seed}}$-thread fires $y_w$ and thereafter alternates $W \to Y \to W \to \cdots$ ending in $Y$, matching $R_{\mathrm{seed}}$. Every one of the $2^k - 1$ $B_Z$-threads fires $z_w$ once in its assigned block of some $P_{i, 1}$ and thereafter stays in $\{Y, W\}$ ending in $Y$, matching $R_Z$. At every block $t$, offset $0$ is owned by the unique active $B_C$-thread, offsets $1$ (in $P_{i, 1}$) or $2, 3$ (in $P_{i, 2}$) by that same $B_C$-thread, and the remaining offsets ($2, 3$ in $P_{i, 1}$; $1$ in $P_{i, 2}$) each by a unique worker thread. Assigning the $k$ occurrences of $a$ one to each $B_C$-thread yields a valid strong match witnessing $w \in L$ (for any interleaving of the $k$ $a$'s and $M$ $b$'s, by Part 1)!

*(Computational note: `verify.py` also checks by exact DP that every integer $N \in [2k, 3(2^k - 1)]$ is attainable for $k = 1, 2, 3, 4$; Part 3 below uses only the proved bounds $8k \le M \le 12(2^k - 1)$ and the explicit witness $M = 12(2^k - 1)$.)*

**Part 3 (Non-semilinearity).** Suppose for contradiction that $L$ is semilinear, so its Parikh image $\Psi(L) = \{(|w|_a, |w|_b) : w \in L\} \subseteq \mathbb{N}^2$ is a finite union of linear sets:
$$\Psi(L) = \bigcup_{\alpha=1}^q \Bigl(\mathbf{u}_\alpha + \sum_{\beta=1}^{\ell_\alpha} \mathbb{N}\, \mathbf{p}_{\alpha, \beta}\Bigr), \qquad \mathbf{u}_\alpha, \mathbf{p}_{\alpha, \beta} \in \mathbb{N}^2.$$
Write $\mathbf{u}_\alpha = (u_{\alpha, 1}, u_{\alpha, 2})$ and $\mathbf{p}_{\alpha, \beta} = (a_{\alpha, \beta}, b_{\alpha, \beta})$.
- No period vector $\mathbf{p}_{\alpha, \beta}$ can have $a_{\alpha, \beta} = 0$ and $b_{\alpha, \beta} > 0$: otherwise $(u_{\alpha, 1}, u_{\alpha, 2} + t\, b_{\alpha, \beta}) \in \Psi(L)$ for all $t \in \mathbb{N}$, contradicting the finite upper bound $M \le 12(2^{u_{\alpha, 1}} - 1)$ (note $u_{\alpha, 1} \ge 1$ since no word in $L$ has $|w|_a = 0$).
- Hence every period vector with $b_{\alpha, \beta} > 0$ satisfies $a_{\alpha, \beta} \ge 1$. Let
  $$K := \max\bigl(\{0\} \cup \{b_{\alpha, \beta} : \alpha, \beta\}\bigr), \qquad D := \max_{1 \le \alpha \le q} u_{\alpha, 2}.$$
  Then for every $(k, M) = \mathbf{u}_\alpha + \sum_\beta t_\beta \mathbf{p}_{\alpha, \beta} \in \Psi(L)$,
  $$M = u_{\alpha, 2} + \sum_\beta t_\beta b_{\alpha, \beta} \le D + K \sum_{\beta : b_{\alpha, \beta} > 0} t_\beta a_{\alpha, \beta} \le D + K k.$$
  Choosing $k \ge 1$ large enough that $12(2^k - 1) > D + K k$ contradicts $(k, 12(2^k - 1)) \in \Psi(L)$ from Part 2b!

Therefore $L \in \mathbf{CREG}$ is a binary commutative language that is not semilinear. $\square$
