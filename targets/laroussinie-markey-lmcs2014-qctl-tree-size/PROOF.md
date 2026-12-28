# Proof: $\Delta_{k+1}^P[O(\log n)]$-Completeness of Standard Tree-Size $\mathrm{Q}^k\mathrm{CTL}$ Model Checking (Structure Semantics)

## Theorem

**Theorem.** *For every fixed integer $k \ge 1$, under the structure semantics, the formula complexity of $\mathrm{Q}^k\mathrm{CTL}$ model checking with **standard syntax-tree size** $|T_\phi|$ (no DAG sharing) is **$\Delta_{k+1}^P[O(\log n)]$-complete**. Hardness already holds under logarithmic-space many-one reductions ($\le_m^L$) over the fixed one-state self-loop Kripke structure $\mathcal{S} = (\{q\}, \{(q, q)\}, \ell)$ with $\ell(q) = \emptyset$. This holds both for the quantifier-depth definition of $\mathrm{Q}^k\mathrm{CTL}$ in §2.4 (p. 8) and for the quantifier-alternation variant noted on p. 8 of Laroussinie and Markey, Logical Methods in Computer Science **10**(4:17), 2014.*

This closes the gap left in Theorem 4.8 and Table 1, footnote 11 (p. 34) of the source paper, which established $\mathrm{BH}(\Sigma_k^P)$-hardness and $\Delta_{k+1}^P[O(\log n)]$ membership for standard tree size (while proving $\Delta_{k+1}^P[O(\log n)]$-completeness only for DAG size).

*(Remark for $k = 0$: $\mathrm{Q}^0\mathrm{CTL} = \mathrm{CTL}$, for which $\mathrm{BH}(\Sigma_0^P) = \mathrm{P} = \Delta_1^P[O(\log n)]$ already coincides, and model checking on a fixed one-state structure is trivial.)*

---

## Proof

### Why the Source Paper Used DAG Size

In Theorem 4.8 (p. 21), Laroussinie and Markey reduce $\mathrm{PARITY}(\Sigma_k^P)$ (given $m$ instances $\Psi_1, \dots, \Psi_m$ of $\Sigma_k^P\text{-SAT}$, is the number of positive instances even? — cited as $\Delta_{k+1}^P[O(\log n)]$-complete on p. 17 via Gottlob 1995) using the recursive parity formula $\alpha_1 = \neg\Psi_1$, $\alpha_{i+1} = (\neg\Psi_{i+1} \land \alpha_i) \lor (\Psi_{i+1} \land \neg\alpha_i)$. Because $\alpha_i$ appears twice inside $\alpha_{i+1}$, its syntax tree has exponential size $\Theta(2^m)$, whereas its DAG size is polynomial.

We eliminate subformula sharing entirely by encoding the exact number of true instances $r^* \in \{0, \dots, m\}$ using monotone subset guesses $y \le a$ combined with a polynomial-size carry DP circuit $\mathrm{Carry}_m(y, c)$ merged into a single $\Sigma_k$ prefix $\psi_r \in \mathrm{EQ}^k\mathrm{CTL}$, and then querying the threshold predicates $\psi_r$ non-adaptively at top level inside $\mathrm{CTL}[\mathrm{EQ}^k\mathrm{CTL}] \subseteq \mathrm{Q}^k\mathrm{CTL}$.

---

### Step 1. Membership in $\Delta_{k+1}^P[O(\log n)]$

Theorem 4.8 (p. 21) proves $\Delta_{k+1}^P[O(\log n)]$ membership for DAG-size $\mathrm{Q}^k\mathrm{CTL}$ formula complexity under structure semantics. Every syntax tree $T_\phi$ is itself an acyclic representation of $\phi$ with DAG size at most $|T_\phi|$, so standard tree-size model checking lies immediately in $\Delta_{k+1}^P[O(\log n)]$.

---

### Step 2. Syntactic Inclusion Lemma ($\mathrm{CTL}[\mathrm{EQ}^k\mathrm{CTL}] \subseteq \mathrm{Q}^k\mathrm{CTL}$)

We verify by induction on $k \ge 1$ that $\mathrm{EQ}^k\mathrm{CTL} \subseteq \mathrm{Q}^k\mathrm{CTL}$, $\mathrm{AQ}^k\mathrm{CTL} \subseteq \mathrm{Q}^k\mathrm{CTL}$, and $\mathrm{CTL}[\mathrm{EQ}^k\mathrm{CTL}] \subseteq \mathrm{Q}^k\mathrm{CTL}$ (for nonempty quantifier blocks, matching Definition 2.6, §2.4, and Remark 2.9 / Proposition 3.1, where $\forall p.\,\phi := \neg\exists p.\,\neg\phi$):

- **Base case $k = 1$:** By definition, $\mathrm{Q}^1\mathrm{CTL} = \mathrm{CTL}[\mathrm{EQ}^1\mathrm{CTL}]$. Clearly $\mathrm{EQ}^1\mathrm{CTL} \subseteq \mathrm{CTL}[\mathrm{EQ}^1\mathrm{CTL}]$ via the atomic formula $p$. For $\alpha = \forall p_1 \cdots \forall p_s.\,\phi \in \mathrm{AQ}^1\mathrm{CTL}$ ($\phi \in \mathrm{CTL}$), rewriting $\alpha = \neg\exists p_1 \cdots \exists p_s.\,\neg\phi$ (where adjacent $\forall p_i = \neg\exists p_i.\,\neg$ cancel double negations) expresses $\alpha = (\neg q)[q \mapsto \exists p_1 \cdots \exists p_s.\,\neg\phi] \in \mathrm{CTL}[\mathrm{EQ}^1\mathrm{CTL}] = \mathrm{Q}^1\mathrm{CTL}$.
- **Inductive step $k \to k + 1$:** Assume all three inclusions hold for $k$.
  - For any $e = \exists P.\,f \in \mathrm{EQ}^{k+1}\mathrm{CTL}$ with $P$ a nonempty block of existential quantifiers and $f \in \mathrm{AQ}^k\mathrm{CTL} \subseteq \mathrm{Q}^k\mathrm{CTL}$, choose a fresh proposition $q$ not in $P$; then $\exists P.\,q \in \mathrm{EQ}^1\mathrm{CTL} \subseteq \mathrm{Q}^1\mathrm{CTL}$ and $e = (\exists P.\,q)[q \mapsto f] \in \mathrm{Q}^1\mathrm{CTL}[\mathrm{Q}^k\mathrm{CTL}] = \mathrm{Q}^{k+1}\mathrm{CTL}$.
  - Similarly, for $\forall P.\,g \in \mathrm{AQ}^{k+1}\mathrm{CTL}$ with $g \in \mathrm{EQ}^k\mathrm{CTL} \subseteq \mathrm{Q}^k\mathrm{CTL}$, we have $\forall P.\,g = (\neg\exists P.\,\neg q)[q \mapsto g] \in \mathrm{Q}^1\mathrm{CTL}[\mathrm{Q}^k\mathrm{CTL}] = \mathrm{Q}^{k+1}\mathrm{CTL}$.
  - Finally, given $\Phi \in \mathrm{CTL}$ with free propositions $p_1, \dots, p_a$ and formulas $e_i = \exists P_i.\,f_i \in \mathrm{EQ}^{k+1}\mathrm{CTL}$ ($f_i \in \mathrm{AQ}^k\mathrm{CTL} \subseteq \mathrm{Q}^k\mathrm{CTL}$, $P_i$ nonempty), choose distinct fresh propositions $q_1, \dots, q_a$ not occurring anywhere in $\Phi$, any $P_i$, or any $f_j$. Then $\Phi' := \Phi[(p_i \mapsto \exists P_i.\,q_i)_i] \in \mathrm{CTL}[\mathrm{EQ}^1\mathrm{CTL}] = \mathrm{Q}^1\mathrm{CTL}$, and $\Phi'[(q_i \mapsto f_i)_i] = \Phi[(p_i \mapsto e_i)_i] \in \mathrm{Q}^1\mathrm{CTL}[\mathrm{Q}^k\mathrm{CTL}] = \mathrm{Q}^{k+1}\mathrm{CTL}$.

Note that the exact same inclusion holds under the quantifier-alternation variant of $\mathrm{Q}^k\mathrm{CTL}$ (p. 8), because no quantifier nests inside any distinct $e_i$ beyond the $k$ alternating blocks of $e_i$ itself.

---

### Step 3. Threshold Carry Encoding and Prenex-Merge Equivalence

Fix the one-state self-loop Kripke structure $\mathcal{S} = (\{q\}, \{(q, q)\}, \ell)$ with $\ell(q) = \emptyset$. Under structure semantics, each quantified proposition $p$ ranges over $\mathcal{P}(\{q\}) = \{\emptyset, \{q\}\} \cong \{0, 1\}$, so closed quantifier-and-Boolean $\mathrm{QCTL}$ formulas on $\mathcal{S}$ evaluate identically to closed QBFs.

For any integer $m \ge 1$, Boolean variables $y = (y_1, \dots, y_m)$, and $m(m+1)/2$ fresh carry variables $c = \{c_{j,t} : 1 \le t \le j \le m\}$, define the quantifier-free formula
$$\mathrm{Carry}_m(y, c) := (c_{1,1} \Leftrightarrow y_1) \;\land\; \bigwedge_{j=2}^m \Bigl[ (c_{j,1} \Leftrightarrow (c_{j-1,1} \lor y_j)) \;\land\; \bigwedge_{t=2}^{j-1} \bigl(c_{j,t} \Leftrightarrow (c_{j-1,t} \lor (c_{j-1,t-1} \land y_j))\bigr) \;\land\; (c_{j,j} \Leftrightarrow (c_{j-1,j-1} \land y_j)) \Bigr],$$
using the standard abbreviations $a \land b = \neg(\neg a \lor \neg b)$, $a \Rightarrow b = \neg a \lor b$, and $a \Leftrightarrow b = (a \Rightarrow b) \land (b \Rightarrow a)$.

By induction on $j \in \{1, \dots, m\}$, for every valuation $y \in \{0, 1\}^m$ there exists a **unique** valuation of $c$ satisfying $\mathrm{Carry}_m(y, c)$, and it obeys
$$c_{j,t} = 1 \iff \sum_{s=1}^j y_s \ge t \qquad \text{for all } 1 \le t \le j \le m.$$
The syntax tree of $\mathrm{Carry}_m(y, c)$ (with no DAG sharing) has $m(m+1)/2$ biconditional clauses and $O(m^2)$ nodes: counting unexpanded `{IFF, OR, AND}` clause trees (excluding the $m(m+1)/2 - 1$ joining conjunctions) gives exact count $(7m^2 - m)/2$, while expanding $\land, \Rightarrow, \Leftrightarrow$ into primitive $\{\neg, \lor\}$ via the abbreviations above yields $13m^2 - m$ nodes across the clauses ($12 + 38(m-1) + 26\binom{m-1}{2}$) and $15m^2 + m - 4$ nodes including the joining conjunctions ($4(\frac{m(m+1)}{2} - 1) = 2m^2 + 2m - 4$; $O(m^2)$ in either convention).

Now let $\Psi_1, \dots, \Psi_m$ be any $m \ge 1$ closed $\Sigma_k^P$ QBFs written in prenex form with exactly $k$ alternating quantifier blocks (inserting an unused dummy variable if any block is empty) and **pairwise disjoint** variable sets:
$$\Psi_j = Q_1 W_1^{(j)}\, Q_2 W_2^{(j)} \cdots Q_k W_k^{(j)}.\,\beta_j(W_1^{(j)}, \dots, W_k^{(j)}),$$
where $Q_s = \exists$ for odd $s$, $Q_s = \forall$ for even $s$, and $\beta_j$ is quantifier-free.

For any quantifier-free formula $\alpha(y, c, z)$ using fresh variables $y, c, z$ disjoint from all $W_s^{(j)}$, define the prenex $\Sigma_k$ formula (in $\mathrm{EQ}^k\mathrm{CTL}$):
$$\Phi[\alpha] := \exists y\, \exists c\, \exists z\, \exists \Bigl(\bigcup_{j=1}^m W_1^{(j)}\Bigr)\; Q_2 \Bigl(\bigcup_{j=1}^m W_2^{(j)}\Bigr) \cdots Q_k \Bigl(\bigcup_{j=1}^m W_k^{(j)}\Bigr).\; \Bigl(\alpha(y, c, z) \;\land\; \bigwedge_{j=1}^m \bigl(y_j \Rightarrow \beta_j(W_1^{(j)}, \dots, W_k^{(j)})\bigr)\Bigr).$$

**Claim (Prenex-Merge Equivalence).** *Over $\mathcal{S}$, $\Phi[\alpha]$ is equivalent to*
$$\exists y\, \exists c\, \exists z.\;\Bigl(\alpha(y, c, z) \;\land\; \bigwedge_{j=1}^m \bigl(y_j \Rightarrow \Psi_j\bigr)\Bigr).$$

*Proof of Claim.* Fix any valuation of $(y, c, z)$ and $W_1^{(1)}, \dots, W_1^{(m)}$. We prove by downward induction on $s = k + 1, k, \dots, 2$ that
$$Q_s \Bigl(\bigcup_{j=1}^m W_s^{(j)}\Bigr) \cdots Q_k \Bigl(\bigcup_{j=1}^m W_k^{(j)}\Bigr).\Bigl(\alpha \land \bigwedge_{j=1}^m (y_j \Rightarrow \beta_j)\Bigr) \;\equiv\; \alpha \land \bigwedge_{j=1}^m \bigl(y_j \Rightarrow Q_s W_s^{(j)} \cdots Q_k W_k^{(j)}.\,\beta_j\bigr).$$
- **Base $s = k + 1$:** Both sides are identical.
- **Step $s + 1 \to s$ ($s \ge 2$):** Apply the inductive hypothesis to the suffix $Q_{s+1} \cdots Q_k$. Let $\gamma_j := Q_{s+1} W_{s+1}^{(j)} \cdots Q_k W_k^{(j)}.\,\beta_j$.
  1. Since no variable of $\bigcup_{j=1}^m W_s^{(j)}$ occurs in $\alpha$ and the domain $\{0, 1\}$ is nonempty, $Q_s (\bigcup_j W_s^{(j)})$ pulls outside $\alpha \land (\cdot)$ (valid for both $\exists$ and $\forall$).
  2. Since $W_s^{(1)}, \dots, W_s^{(m)}$ are pairwise disjoint and $W_s^{(j)}$ occurs only in the $j$-th conjunct $(y_j \Rightarrow \gamma_j)$, both $\exists$ and $\forall$ distribute over $\bigwedge_{j=1}^m$ (using $\{0, 1\} \neq \emptyset$ for $\exists$ and independence of coordinates for both: $\exists(u, v).(A(u) \land B(v)) \equiv (\exists u. A(u)) \land (\exists v. B(v))$ and $\forall(u, v).(A(u) \land B(v)) \equiv (\forall u. A(u)) \land (\forall v. B(v))$).
  3. Since $W_s^{(j)}$ does not occur in $y_j$ and $\{0, 1\} \neq \emptyset$, $Q_s W_s^{(j)}.(y_j \Rightarrow \gamma_j) \equiv (y_j \Rightarrow Q_s W_s^{(j)}.\,\gamma_j)$ (if $y_j = 0$, both sides evaluate to $1$; if $y_j = 1$, both sides evaluate to $Q_s W_s^{(j)}.\,\gamma_j$).

Finally, at $s = 1$ ($Q_1 = \exists$), applying the same three steps to $\exists(\bigcup_{j=1}^m W_1^{(j)})$ yields $\exists y\, \exists c\, \exists z.\,(\alpha(y, c, z) \land \bigwedge_{j=1}^m (y_j \Rightarrow \Psi_j))$. $\square$

Let $a \in \{0, 1\}^m$ be the true answer vector ($a_j = 1 \iff \mathcal{S}, q \models_s \Psi_j$), and let $r^* := \sum_{j=1}^m a_j \in \{0, \dots, m\}$. For each $1 \le r \le m$, define
$$\psi_r := \Phi\bigl[\mathrm{Carry}_m(y, c) \land c_{m,r}\bigr] \in \mathrm{EQ}^k\mathrm{CTL}$$
(taking $z$ empty). By the Claim and the uniqueness of $\mathrm{Carry}_m$, $\mathcal{S}, q \models_s \psi_r$ holds iff there exists $y \in \{0, 1\}^m$ such that $y_j \le a_j$ for every $j \in \{1, \dots, m\}$ and $\sum_{j=1}^m y_j \ge r$. Clearly such a $y$ exists iff **$r \le r^*$** (take $y = a$ when $r \le r^*$; conversely $y \le a$ forces $\sum y_j \le \sum a_j = r^*$).

---

### Step 4a. Reduction from $\mathrm{PARITY}(\Sigma_k^P)$

Given an instance $(\Psi_1, \dots, \Psi_m)$ ($m \ge 1$) of $\mathrm{PARITY}(\Sigma_k^P)$ (complete for $\Delta_{k+1}^P[O(\log n)]$ by Gottlob 1995, cited on p. 17 of the paper), emit (using fresh bound variables in each copy of $\psi_r$):
- if $m = 1$: $\Theta_{\mathrm{parity}} := \neg\psi_1$;
- if $m \ge 2$:
$$\Theta_{\mathrm{parity}} := \neg\psi_1 \;\lor\; \bigvee_{\substack{2 \le r \le m-1 \\ r \text{ even}}} (\psi_r \land \neg\psi_{r+1}) \;\lor\; \begin{cases} \psi_m & \text{if } m \text{ is even,} \\ \bot & \text{if } m \text{ is odd.} \end{cases}$$

Because $\mathcal{S}, q \models_s \psi_r \iff r \le r^*$:
- $r^* = 0$ holds iff $\neg\psi_1$ holds;
- for $1 \le r \le m - 1$, $r^* = r$ holds iff $\psi_r \land \neg\psi_{r+1}$ holds;
- $r^* = m$ holds iff $\psi_m$ holds.

Hence $\mathcal{S}, q \models_s \Theta_{\mathrm{parity}}$ iff $r^*$ is even. Each $\psi_r$ lies in $\mathrm{EQ}^k\mathrm{CTL}$, so $\Theta_{\mathrm{parity}} \in \mathrm{CTL}[\mathrm{EQ}^k\mathrm{CTL}] \subseteq \mathrm{Q}^k\mathrm{CTL}$ by Step 2 (with both quantifier depth and alternation depth $k$). There is zero DAG sharing: $\Theta_{\mathrm{parity}}$ contains at most $m$ disjoint copies of $\psi_r$ (each $\psi_r$ for $1 \le r \le m$ occurs once), each of syntax-tree size $O(m^2 + \sum_{j=1}^m |\Psi_j|)$ (with proposition-name lengths adding at most an $O(\log |I|)$ factor), for total standard syntax-tree size $O(m^3 + m \sum_{j=1}^m |\Psi_j|) = \mathrm{poly}(|I|)$ (up to the $O(\log |I|)$ naming factor). Computing $\Theta_{\mathrm{parity}}$ uses only $O(\log |I|)$ worktape space (binary counters for $r, j, t$, prefixing bound variable names in each top-level copy of $\psi_r$ by `(`$r, j$`)` to keep all copies distinct).

---

### Step 4b. Fully Self-Contained Direct Reduction from Any $\Delta_{k+1}^P[O(\log n)]$ Machine

To avoid any reliance on Gottlob (1995), let $L \in \Delta_{k+1}^P[O(\log n)] = \mathrm{P}^{\Sigma_k^P[O(\log n)]}$ be decided by a deterministic polynomial-time oracle Turing machine $M$ running in time $p(n)$ and making at most $d(n) = \lfloor c \log_2 n \rfloor$ adaptive queries to an oracle $O \in \Sigma_k^P$ (for constants $c \ge 1$ and polynomial $p$). Inputs $x$ with $d(|x|) = 0$ (finitely many lengths) are mapped directly in $O(1)$ space to the fixed formula $p \lor \neg p$ (if $x \in L$) or $\neg(p \lor \neg p)$ (if $x \notin L$) for a fixed proposition $p$ (or their closed counterparts $\exists p.\,(p \lor \neg p)$ and $\exists p.\,\neg(p \lor \neg p)$). Assume now $d(n) \ge 1$.

Let $V(q, W_1, \dots, W_k)$ be a log-space-computable Tseitin 3-CNF encoding the polynomial-time verifier for $O$ on fixed-length (blank-padded) queries $q$ of length $p(n)$, so that
$$q \in O \iff Q_1 W_1\, Q_2 W_2 \cdots Q_k W_k.\,V(q, W_1, \dots, W_k)$$
(with $Q_s = \exists$ for odd $s$ and $\forall$ for even $s$, padding any empty block with an unused dummy variable).

Enumerate all binary oracle-answer histories $\sigma_1, \dots, \sigma_m \in \{0, 1\}^{< d(n)}$; there are
$$m = 2^{d(n)} - 1 < n^c = \mathrm{poly}(n)$$
histories. For each $u \in \{1, \dots, m\}$, let $\varphi_{M,u}(x, \sigma_u, t_u, h_u, q_u)$ be the log-space-computable Tseitin 3-CNF encoding the deterministic execution tableau $t_u$ of $M$ on input $x$ when its first $|\sigma_u|$ oracle queries receive the bits of $\sigma_u$ (hard-wired as constants $\top, \bot$), with flag $h_u = 1$ iff $M$ halts before making query $|\sigma_u| + 1$, and $q_u$ encoding the $(|\sigma_u| + 1)$-st query string otherwise (length $p(n)$, blank-padded). Define the closed $\Sigma_k$ formula (using pairwise disjoint variable sets across all $u$):
$$\Psi_u(x) := \exists (t_u, h_u, q_u, W_1^{(u)})\, Q_2 W_2^{(u)} \cdots Q_k W_k^{(u)}.\;\bigl(\varphi_{M,u}(x, \sigma_u, t_u, h_u, q_u) \land \neg h_u \land V(q_u, W_1^{(u)}, \dots, W_k^{(u)})\bigr).$$
Because $M$ is deterministic, $(t_u, h_u, q_u)$ is uniquely determined by $(x, \sigma_u)$ (and the Tseitin helper variables inside $t_u$ are uniquely determined as well). Thus $\mathcal{S}, q \models_s \Psi_u(x)$ iff $M$ actually issues query $|\sigma_u| + 1$ along history $\sigma_u$ and that query belongs to $O$. Write $a \in \{0, 1\}^m$ for the true vector ($a_u = 1 \iff \mathcal{S}, q \models_s \Psi_u(x)$) and $r^* := \sum_{u=1}^m a_u \in \{0, \dots, m\}$.

Next, let $\varphi_R(x, y, z)$ be the log-space-computable Tseitin 3-CNF encoding the deterministic simulation of $M$ on $x$ (in time $p(n)$) that maintains the current history index $u \in \{1, \dots, m\}$ (in $O(\log n)$ bits) and answers each query by looking up bit $y_u$ via the multiplexer $\bigwedge_{v=1}^m ((\mathrm{idx} = v) \Rightarrow (\mathrm{ans} \Leftrightarrow y_v))$ of size $O(m \log m)$, accepting iff $M$ enters an accepting state. (Take $z$ to be nonempty, including the tableau and Tseitin variables.) By determinism, for every $y \in \{0, 1\}^m$, $\exists z.\,\varphi_R(x, y, z)$ holds iff $M$ accepts $x$ when answered by vector $y$; in particular, for $y = a$, $\exists z.\,\varphi_R(x, a, z) \iff x \in L$.

Now define (with fresh bound variables in each formula, and fresh unused dummy propositions $d_2, \dots, d_k$ when $k \ge 2$ so that **every** $\tau_r$ lies uniformly in $\mathrm{EQ}^k\mathrm{CTL}$):
- For $r = 0$:
  $$\tau_0 := \begin{cases} \exists z.\,\varphi_R(x, 0^m, z) & \text{if } k = 1, \\ \exists z\, \forall d_2\, \exists d_3 \cdots Q_k d_k.\,\varphi_R(x, 0^m, z) & \text{if } k \ge 2; \end{cases}$$
- For $1 \le r \le m - 1$:
  $$\tau_r := \Phi\bigl[\mathrm{Carry}_m(y, c) \land c_{m,r} \land \neg c_{m,r+1} \land \varphi_R(x, y, z)\bigr] \in \mathrm{EQ}^k\mathrm{CTL};$$
- For $r = m$:
  $$\tau_m := \Phi\bigl[\mathrm{Carry}_m(y, c) \land c_{m,m} \land \varphi_R(x, y, z)\bigr] \in \mathrm{EQ}^k\mathrm{CTL}.$$

Here $\Phi[\cdot]$ uses the merged formula list $\Psi_1(x), \dots, \Psi_m(x)$ with $W_1'^{(u)} = (t_u, h_u, q_u, W_1^{(u)})$, and all variables $y, c, z$ are disjoint from the variables of every $\Psi_u(x)$.

Define the output formula (for $m = 1$, $\Theta(x) := (\neg\psi_1 \land \tau_0) \lor (\psi_1 \land \tau_1)$; for $m \ge 2$):
$$\Theta(x) := (\neg\psi_1 \land \tau_0) \;\lor\; \bigvee_{r=1}^{m-1} (\psi_r \land \neg\psi_{r+1} \land \tau_r) \;\lor\; (\psi_m \land \tau_m).$$

**Correctness.** By Step 3, $\psi_r$ holds on $\mathcal{S}$ iff $r \le r^*$. Hence exactly one guard among $\neg\psi_1$, $(\psi_r \land \neg\psi_{r+1})_{1 \le r \le m-1}$, and $\psi_m$ evaluates to true — namely the guard corresponding to $r = r^*$.
- If $r^* = 0$, then $a = 0^m$, and $\mathcal{S}, q \models_s \tau_0 \iff \exists z.\,\varphi_R(x, 0^m, z) \iff x \in L$.
- If $1 \le r^* \le m - 1$, then by the Claim and uniqueness of $\mathrm{Carry}_m$, $\mathcal{S}, q \models_s \tau_{r^*}$ holds iff there exist $y \in \{0, 1\}^m$ and $z$ such that $y_u \le a_u$ for all $u$, $\sum_{u=1}^m y_u = r^* = \sum_{u=1}^m a_u$, and $\varphi_R(x, y, z)$ holds. Because $y_u \le a_u$ for all $u$ and $\sum y_u = \sum a_u$, the **only** admissible vector is $y = a$. Thus $\mathcal{S}, q \models_s \tau_{r^*} \iff \exists z.\,\varphi_R(x, a, z) \iff x \in L$.
- If $r^* = m$, then $a = 1^m$, and $y \le a$ with $\sum y_u \ge m$ forces $y = 1^m = a$, so $\mathcal{S}, q \models_s \tau_m \iff \exists z.\,\varphi_R(x, a, z) \iff x \in L$.

Therefore $\mathcal{S}, q \models_s \Theta(x) \iff x \in L$.

**Class membership, tree size, and log-space computability.** Every $\psi_r$ ($1 \le r \le m$) and every $\tau_r$ ($0 \le r \le m$) lies uniformly in $\mathrm{EQ}^k\mathrm{CTL}$ (with nonempty quantifier blocks), so $\Theta(x) \in \mathrm{CTL}[\mathrm{EQ}^k\mathrm{CTL}] \subseteq \mathrm{Q}^k\mathrm{CTL}$ by Step 2 (and has quantifier depth $k$ and alternation depth $k$). There are $O(m) = \mathrm{poly}(n)$ disjoint subformulas $\psi_r, \tau_r$, each containing $m$ disjoint copies of $\Psi_u(x)$ (size $\mathrm{poly}(n)$), $\mathrm{Carry}_m(y, c)$ (size $O(m^2) = \mathrm{poly}(n)$), and (for $\tau_r$) $\varphi_R(x, y, z)$ (size $\mathrm{poly}(n)$). Hence the standard syntax-tree size $|T_{\Theta(x)}|$ (zero DAG sharing, even counting $O(\log n)$ bits per proposition name) is $\mathrm{poly}(n)$, and $\Theta(x)$ is computable from $x$ in logarithmic space by iterating over the $O(m)$ top-level disjuncts, binary indices $u \in [m]$, tableau coordinates $(i, j) \in [p(n)]^2$, and carry indices $(j, t)$ (prefixing bound variable names by `(`$\mathrm{copy\_id}, r, u$`)` to keep all copies distinct). $\blacksquare$

---

## Exact Pure-Integer Verification

Executed `.venv/bin/python -B -W error -u targets/laroussinie-markey-lmcs2014-qctl-tree-size/verify.py` (exit `0`).

**AST self-audit details:**
- `imports=['ast', 'sys']` (`ImportFrom` forbidden)
- `binops=['Add', 'Mult', 'Sub']`
- `augops=[]`
- `unops=['Not']` (code allows subset of `{'Not', 'USub'}`; only `Not` occurs)
- `fconsts=0` (zero float or complex constants)
- `open_calls=1` (solely `open(__file__, "r", encoding="utf-8")` inside `self_audit()`)
- `nodes=3561`
- String literals in `self_audit()`: `"r"`, `"utf-8"`, `"forbidden ImportFrom: "`, `"Add"`, `"Sub"`, `"Mult"`, `"forbidden binop: "`, `"Not"`, `"USub"`, `"forbidden unop: "`, `"open"`, `"ast"`, `"sys"`.

**Checks performed:**
1. `carry_vectors=126`: DP correctness of $\mathrm{Carry}_m(y, c)$ for all $y \in \{0, 1\}^m$, $m = 1 \dots 6$, plus exhaustive uniqueness over all $2^6 = 64$ assignments to $c$ for every $y \in \{0, 1\}^3$.
2. `parity_vectors=62`: exact equivalence of $\psi_r \equiv [\sum a_j \ge r]$ and $\Theta_{\mathrm{parity}} \equiv [\sum a_j \text{ even}]$ for all $a \in \{0, 1\}^m$, $m = 1 \dots 5$.
3. `direct_cases=24`: exact equivalence of $\Theta(x) \equiv R(a)$ across all $a \in \{0, 1\}^3$ for 3 predicates (depth-2 adaptive query tree ignoring the unasked branch, 3-bit XOR, and a mixed NAND-AND predicate).
4. `merge_k2_cases=2048`: exhaustive prenex-merge equivalence for $k = 2$ ($\exists x \forall u$) across all $16 \times 16 = 256$ pairs of 2-variable Boolean predicates $P_1, P_2$, all $(y_1, y_2) \in \{0, 1\}^2$, and both $\alpha \in \{0, 1\}$.
5. `size_checks=10`: exact syntax-tree node counts of $\mathrm{Carry}_m(y, c)$ for $m = 1 \dots 10$: unexpanded `{IFF, OR, AND}` clause trees (excluding the $m(m+1)/2 - 1$ joining conjunctions) satisfy $2 \cdot \text{num\_clauses} = m(m+1)$ and $2 \cdot \text{carry\_nodes} = 7m^2 - m$, and literal primitive $\{\neg, \lor, \mathrm{var}\}$ syntax trees satisfy `prim_clause_nodes == 13*m*m - m` and `prim_total_nodes == 15*m*m + m - 4`.
6. `source_checks=1`: Definition 2.4 & Example 2.7 (`selfloop`, `uniq(p)`, `EX_1(p)`) and Equation (2.1) from the source paper on finite 3-state and 4-state Kripke structures.

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not'] fconsts=0 open_calls=1 nodes=3561
CLEAN_LM14_QCTL_TREE_OK carry_vectors=126 parity_vectors=62 direct_cases=24 merge_k2_cases=2048 size_checks=10 source_checks=1
ALL_CHECKS_PASSED
```

---

## Scope and Non-Claims

- **Fixed $k \ge 1$:** The completeness result holds for every fixed integer $k \ge 1$. For $k = 0$, $\mathrm{Q}^0\mathrm{CTL} = \mathrm{CTL}$, where $\mathrm{BH}(\Sigma_0^P) = \mathrm{P} = \Delta_1^P[O(\log n)]$ already coincides (and model checking on a fixed one-state structure is trivial). The theorem does not address non-fixed (varying) $k$ as part of the input.
- **Syntax-tree size without DAG sharing:** Complexity is measured by standard syntax-tree size $|T_\phi|$ (with zero subformula sharing; proposition-name lengths add at most an $O(\log n)$ factor).
- **Both $\mathrm{Q}^k\mathrm{CTL}$ hierarchy definitions:** The proof covers both the quantifier-depth definition in §2.4 (p. 8) and the quantifier-alternation variant noted on p. 8 of Laroussinie and Markey (2014).
- **Structure semantics only:** The theorem resolves Table 1, footnote 11 (p. 34) under the **structure semantics** over the fixed one-state self-loop Kripke structure $\mathcal{S}$. It makes no claim about the tree semantics or any other table entry.
- **Finite verification only:** `verify.py` verifies small finite instances of $\mathrm{Carry}_m$, $\Theta_{\mathrm{parity}}$, $\Theta(x)$, the $k=2$ prenex-merge identity, exact clause-tree node counts, and §2.2–2.3 source formulas; it is not a machine-checked proof of the general asymptotic theorem.
- **Review status:** This proof is not externally peer-reviewed and is not formalized in Lean 4.
