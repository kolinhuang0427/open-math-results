# Proof: `2-Local-Min-Ent-Gap` Is `prSBP`-Complete

**Label:** written proof with self-contained exact-arithmetic verification of all finite lemmas and reductions (not peer-reviewed; pending Gate 2 novelty check, independent check, blind adversarial audit, and Gate 3 novelty check).

**Target:** Thomas Watson, *"The Complexity of Estimating Min-Entropy"*, ECCC `TR12-070` (25 May 2012; Revision #1, 14 April 2014; *Computational Complexity* 25(1):153–175, 2016, DOI: `10.1007/s00037-014-0091-2`).

---

## Theorem

Under deterministic polynomial-time mapping reductions, **`2-Local-Min-Ent-Gap` is `prSBP`-complete**.

More strongly:
1. **(Membership)** `2-Local-Min-Ent-Gap` $\in \mathsf{prSBP}$ (for arbitrary 2-local Boolean samplers, where each output bit is an arbitrary Boolean function of at most two input bits).
2. **(Hardness)** `2-Local-Min-Ent-Gap` is `prSBP`-hard even when restricted to 2-local samplers $A : \{0,1\}^r \to \{0,1\}^m$ in which every output bit is the disjunction $y_p \lor y_q$ of **exactly two distinct unnegated input bits** (with no duplicate output bits, every input bit read by at least one output bit, and integer threshold $3 \le h \le r < m$). Moreover, the reduction satisfies strict inequalities on both sides: $H_\infty(A(U_r)) < h$ on YES instances and $H_\infty(A(U_r)) > h + 1$ on NO instances.

*(Equivalently, by complementing all inputs and outputs via De Morgan's law $\neg(y_p \lor y_q) = (\neg y_p) \land (\neg y_q)$, hardness holds for 2-local samplers where every output bit is the conjunction of two distinct unnegated input bits, or the NOR/NAND of two distinct unnegated input bits.)*

---

## Definitions Used

- **Min-entropy:** For a distribution $D$ over a finite set $S$, $H_\infty(D) = \min_{s \in S} \log_2(1/\Pr_D[s])$. For a function $A : \{0,1\}^r \to \{0,1\}^m$, $A(U_r)$ denotes the distribution of $A(y)$ for uniformly random $y \in \{0,1\}^r$, so
  $$H_\infty(A(U_r)) = r - \log_2 \max_{x \in \{0,1\}^m} |A^{-1}(x)|.$$
- **`2-Local-Min-Ent-Gap`:** Given a description of a 2-local sampler $A : \{0,1\}^r \to \{0,1\}^m$ (each of the $m$ output bits is a Boolean function of at most $2$ of the $r$ input bits, e.g., specified by up to $2$ input indices and a $4$-bit truth table) and an integer $h$ (input size $|(A, h)| = |A| + |h|$):
  - **YES:** $H_\infty(A(U_r)) \le h$ (equivalently, $\exists x \in \{0,1\}^m$ such that $|A^{-1}(x)| \ge 2^{r - h}$),
  - **NO:** $H_\infty(A(U_r)) > h + 1$ (equivalently, $\forall x \in \{0,1\}^m$, $|A^{-1}(x)| < 2^{r - h - 1}$).
- **`prSBP`:** A promise problem $\Pi = (\Pi_{\mathrm{YES}}, \Pi_{\mathrm{NO}})$ lies in $\mathsf{prSBP}$ if there exist deterministic polynomial-time algorithms $M$ (outputting a single bit) and $K$ (outputting a nonnegative integer) and a polynomial $p$ such that for all $w \in \{0,1\}^*$:
  - $w \in \Pi_{\mathrm{YES}} \implies |\{y \in \{0,1\}^{p(|w|)} : M(w, y) = 1\}| \ge K(w)$,
  - $w \in \Pi_{\mathrm{NO}} \implies |\{y \in \{0,1\}^{p(|w|)} : M(w, y) = 1\}| < K(w)/2$.

*(Note: For a fixed constant additive gap $g \ge 1$ replacing $h + 1$ with $h + g$, see Remark 1 at the end.)*

---

## Part 1: Membership (`2-Local-Min-Ent-Gap` $\in \mathsf{prSBP}$)

We give a self-contained proof (specializing Watson's Claim 6 to avoid any ambiguity about unused input bits or boundary values of $h$).

Given an input $z = (A, h)$ where $A : \{0,1\}^r \to \{0,1\}^m$ is a 2-local sampler and $h \in \mathbb{Z}$:

1. **Remove unread input bits.** Scan the $m$ output specifications of $A$ in deterministic polynomial time and let $S \subseteq [r]$ be the set of input indices referenced by at least one output bit. Set $r' := |S|$ and let $A' : \{0,1\}^{r'} \to \{0,1\}^m$ be $A$ restricted to the variables in $S$. Since each output bit depends on at most $2$ input bits, $r' \le 2m \le 2|z|$ (assuming each output specification occupies at least $1$ bit in the encoding of $A$). Every unread bit multiplies every fiber $|A^{-1}(x)|$ by $2$ and also multiplies $2^r$ by $2$, so $A'(U_{r'})$ has the exact same distribution as $A(U_r)$, hence $H_\infty(A'(U_{r'})) = H_\infty(A(U_r))$.

2. **Handle boundary values of $h$ and $m$:**
   - If $h < 0$: set $K_0(z) := 1$ and $M_0(z, \cdot) \equiv 0$. Since every probability is $\le 1$, $H_\infty(A'(U_{r'})) \ge 0 > h$, so $z$ cannot be a YES instance; on a NO instance, $|\{w : M_0(z, w) = 1\}| = 0 < 1/2 = K_0(z)/2$.
   - If $h \ge r'$ (which includes $r' = 0$ and $m = 0$ whenever $h \ge 0$): set $K_0(z) := 0$ and $M_0(z, \cdot) \equiv 0$. Since $\sum_{x \in \{0,1\}^m} |A'^{-1}(x)| = 2^{r'} \ge 1$ and at most $2^{r'}$ strings $x$ have nonzero preimage, there exists $x$ with $|A'^{-1}(x)| \ge 1$, so $\Pr[A'(U_{r'}) = x] \ge 2^{-r'}$ and $H_\infty(A'(U_{r'})) \le r' \le h$. Thus $z$ cannot be a NO instance; on a YES instance, $|\{w : M_0(z, w) = 1\}| = 0 \ge 0 = K_0(z)$.

3. **Main case ($0 \le h \le r' - 1$, $m \ge 1$, $r' \ge 1$).** Set $t := m + 1$, $q := m + t r'$, and note that
   $$q = m + (m+1) r' \le m + 2m(m+1) = 2m^2 + 3m \le p_0(|z|)$$
   for the fixed polynomial $p_0(n) := 2n^2 + 3n$.
   - Define $K_0(z) := 2^{(r' - h)(m + 1)}$. Since $r' - h \in [1, r']$ and $m + 1 \le |z| + 1$, the binary representation of $K_0(z)$ has length $(r' - h)(m + 1) + 1 \le 2|z|^2 + 2|z| + 1$, so $K_0(z)$ is computable in deterministic polynomial time.
   - Define $M_0(z, w)$ on $w \in \{0,1\}^{p_0(|z|)}$ as follows: parse the first $q$ bits of $w$ as $(x, y_1, \dots, y_t)$ with $x \in \{0,1\}^m$ and each $y_i \in \{0,1\}^{r'}$, and the remaining $p_0(|z|) - q$ bits as padding $v$. Output $1$ if and only if $v = 0^{p_0(|z|) - q}$ and $A'(y_i) = x$ for all $i \in [t]$. Clearly $M_0$ runs in deterministic polynomial time.

   The exact number of accepted witnesses is
   $$\#M_0(z) := |\{w \in \{0,1\}^{p_0(|z|)} : M_0(z, w) = 1\}| = \sum_{x \in \{0,1\}^m} |A'^{-1}(x)|^{m+1}.$$
   - **If $z$ is a YES instance** ($H_\infty(A'(U_{r'})) \le h$): there exists $x^* \in \{0,1\}^m$ with $\Pr[A'(U_{r'}) = x^*] \ge 2^{-h}$, i.e., $|A'^{-1}(x^*)| \ge 2^{r' - h}$. Therefore
     $$\#M_0(z) \ge |A'^{-1}(x^*)|^{m+1} \ge \bigl(2^{r' - h}\bigr)^{m+1} = K_0(z).$$
   - **If $z$ is a NO instance** ($H_\infty(A'(U_{r'})) > h + 1$): for every $x \in \{0,1\}^m$, $\Pr[A'(U_{r'}) = x] < 2^{-(h+1)}$, i.e., $|A'^{-1}(x)| < 2^{r' - h - 1}$. (Since $h \le r' - 1$, $r' - h - 1 \ge 0$, so $2^{r'-h-1} \ge 1$.) Therefore
     $$\#M_0(z) = \sum_{x \in \{0,1\}^m} |A'^{-1}(x)|^{m+1} < 2^m \cdot \bigl(2^{r' - h - 1}\bigr)^{m+1} = 2^{m - (m+1)} \cdot 2^{(r' - h)(m+1)} = \frac{K_0(z)}{2}.$$

This proves `2-Local-Min-Ent-Gap` $\in \mathsf{prSBP}$. $\square$

*(Remark on rational $h$: If Definition 1 allowed arbitrary $h \in \mathbb{Q}$, the same argument works by handling $h < 0$ and $h \ge r'$ as above, and for $0 \le h < r'$ taking $t = m + 3$ and setting $K_0(z) = \lceil 2^{(r' - h)t} \rceil$: YES gives $\sum_x |A'^{-1}(x)|^t \ge 2^{(r'-h)t}$ and since the sum is an integer, it is $\ge \lceil 2^{(r'-h)t} \rceil = K_0(z)$; NO gives $< 2^m \cdot 2^{(r'-h-1)t} = 2^{-3} \cdot 2^{(r'-h)t} \le K_0(z)/8 < K_0(z)/2$. Under the primary source's integer-$h$ formulation, $K_0(z) = 2^{(r'-h)(m+1)}$ is an exact power of $2$.)*

---

## Part 2: Key Lemma (Maximum-Fiber Dominance for Monotone 2-OR Samplers)

**Lemma 1 (Monotone 2-OR Fiber Dominance).** Let $G = (V, E)$ be any finite simple undirected graph (no self-loops, no parallel edges) with $r = |V|$ and $m = |E|$. Define the 2-local sampler $A_G : \{0,1\}^V \to \{0,1\}^E$ by
$$A_G(y)_e := y_p \lor y_q \qquad \text{for every } e = \{p, q\} \in E.$$
Then:
1. $|A_G^{-1}(1^E)| = |\mathrm{IS}(G)|$, the number of independent sets of $G$ (including $\emptyset$).
2. For every $x \in \{0,1\}^E$, $|A_G^{-1}(x)| \le |A_G^{-1}(1^E)|$.
3. Consequently,
   $$\max_{x \in \{0,1\}^E} \Pr_{y \sim U_V}[A_G(y) = x] = \Pr_{y \sim U_V}[A_G(y) = 1^E] = \frac{|\mathrm{IS}(G)|}{2^r}, \qquad H_\infty(A_G(U_V)) = r - \log_2 |\mathrm{IS}(G)|.$$

**Proof.**
1. The map $y \mapsto S_y := \{p \in V : y_p = 0\}$ is a bijection from $\{0,1\}^V$ to $2^V$. For each edge $e = \{p, q\} \in E$, we have $y_p \lor y_q = 1 \iff \neg(y_p = 0 \land y_q = 0) \iff e \not\subseteq S_y$. Thus $A_G(y) = 1^E$ if and only if $S_y$ is an independent set of $G$.

2. Fix any $x \in \{0,1\}^E$. Define the set of vertices forced to $0$:
   $$U(x) := \{p \in V : \exists e \in E \text{ such that } p \in e \text{ and } x_e = 0\}.$$
   Note that for every $y \in A_G^{-1}(x)$ and every $p \in U(x)$, there exists $e = \{p, q\} \in E$ with $y_p \lor y_q = x_e = 0$, which forces $y_p = 0$.

   Define $\Phi_x : A_G^{-1}(x) \to \{0,1\}^V$ by
   $$\Phi_x(y)_p := \begin{cases} 1 & \text{if } p \in U(x), \\ y_p & \text{if } p \notin U(x). \end{cases}$$

   - **Image lies in $A_G^{-1}(1^E)$:** Take any $y \in A_G^{-1}(x)$ and any edge $e = \{p, q\} \in E$.
     - If $p \in U(x)$ or $q \in U(x)$, then $\Phi_x(y)_p = 1$ or $\Phi_x(y)_q = 1$, so $\Phi_x(y)_p \lor \Phi_x(y)_q = 1$.
     - If $p \notin U(x)$ and $q \notin U(x)$, then by definition of $U(x)$ we must have $x_e = 1$, and therefore $\Phi_x(y)_p \lor \Phi_x(y)_q = y_p \lor y_q = x_e = 1$.
   - **Injectivity:** Suppose $y, y' \in A_G^{-1}(x)$ satisfy $\Phi_x(y) = \Phi_x(y')$. For every $p \notin U(x)$, $y_p = \Phi_x(y)_p = \Phi_x(y')_p = y'_p$. For every $p \in U(x)$, we showed $y_p = 0 = y'_p$. Hence $y = y'$.

   Therefore $|A_G^{-1}(x)| \le |A_G^{-1}(1^E)|$.

3. Immediate from (1) and (2), noting $|\mathrm{IS}(G)| \ge 1$ (since $\emptyset \in \mathrm{IS}(G)$, so $A_G^{-1}(1^E)$ is nonempty). $\square$

*(Remark: The same proof holds even for graphs with self-loops, where $e = \{p, p\}$ gives the 1-local output $y_p \lor y_p = y_p$. Our hardness reduction produces simple graphs with no self-loops and no isolated vertices, so every output bit is a disjunction of two distinct unnegated input bits.)*

---

## Part 3: `prSBP`-Hardness (Self-Contained Reduction)

Notice that Lemma 1 immediately gives a deterministic polynomial-time mapping reduction from `Monotone-2-Sat-Count-Gap` (proved `prSBP`-hard in Watson `TR12-070`, Claim 9) to `2-Local-Min-Ent-Gap`: given $(\phi, k)$, simply eliminate any unit clauses, take two disjoint copies to amplify the gap from $2$ to $4$, and output $(A_G, h)$. To make this proof completely self-contained and eliminate any dependence on unverified details of Claim 9 (such as exact clause widths, duplicate literals, isolated variables, or edge cases of $K$), we give the entire chain from an arbitrary $\Pi = (\Pi_{\mathrm{YES}}, \Pi_{\mathrm{NO}}) \in \mathsf{prSBP}$ to `2-Local-Min-Ent-Gap`.

Fix the two constant valid instances (each using only disjunctions of two distinct unnegated input bits, with no duplicates, every input bit read, and $3 \le h \le r < m$):
- $(A_{\mathrm{yes}}, h_{\mathrm{yes}}) := (A_{K_6}, 4)$: $r = 6, m = \binom{6}{2} = 15$, $h_{\mathrm{yes}} = 4$ (so $3 \le 4 \le 6 < 15$). Since $K_6$ is a complete graph, $\mathrm{IS}(K_6) = \{\emptyset\} \cup \{\{v\} : v \in V(K_6)\}$ has size $7$, so by Lemma 1, $\max_x \Pr[A_{K_6}(U_6) = x] = 7/64 > 4/64 = 2^{-4}$, hence $H_\infty(A_{K_6}(U_6)) < 4 = h_{\mathrm{yes}}$.
- $(A_{\mathrm{no}}, h_{\mathrm{no}}) := (A_{K_8}, 3)$: $r = 8, m = \binom{8}{2} = 28$, $h_{\mathrm{no}} = 3$ (so $3 \le 3 \le 8 < 28$). Since $|\mathrm{IS}(K_8)| = 9$, by Lemma 1, $\max_x \Pr[A_{K_8}(U_8) = x] = 9/256 < 16/256 = 2^{-4}$, hence $H_\infty(A_{K_8}(U_8)) > 4 = h_{\mathrm{no}} + 1$.

Let $\Pi = (\Pi_{\mathrm{YES}}, \Pi_{\mathrm{NO}}) \in \mathsf{prSBP}$ be witnessed by deterministic polynomial-time algorithms $M, K$ and a polynomial $p$. Given $w \in \{0,1\}^*$:

### Step 1: Boundary Cases and Gap Amplification

Compute $n_0 := p(|w|)$ and $K_0 := K(w) \in \mathbb{Z}_{\ge 0}$ in deterministic polynomial time.
- If $K_0 = 0$: since $|\{u \in \{0,1\}^{n_0} : M(w, u) = 1\}| \ge 0$ cannot be $< 0$, $w \notin \Pi_{\mathrm{NO}}$; output $(A_{\mathrm{yes}}, h_{\mathrm{yes}})$.
- If $K_0 > 2^{n_0}$: since $|\{u \in \{0,1\}^{n_0} : M(w, u) = 1\}| \le 2^{n_0} < K_0$, $w \notin \Pi_{\mathrm{YES}}$; output $(A_{\mathrm{no}}, h_{\mathrm{no}})$.
- If $n_0 = 0$: evaluate $b := M(w, \varepsilon) \in \{0,1\}$ directly; output $(A_{\mathrm{yes}}, h_{\mathrm{yes}})$ if $b \ge K_0$, and $(A_{\mathrm{no}}, h_{\mathrm{no}})$ otherwise.

Henceforth $n_0 \ge 1$ and $1 \le K_0 \le 2^{n_0}$. Define $N := 4n_0 + 1 \ge 5$, $K' := 2 K_0^4$, and define $M'(w, \cdot) : \{0,1\}^N \to \{0,1\}$ on input $y = (y_0, y^{(1)}, y^{(2)}, y^{(3)}, y^{(4)})$ (with $y_0 \in \{0,1\}$ and $y^{(j)} \in \{0,1\}^{n_0}$) by
$$M'(w, y) := \bigwedge_{j=1}^4 M(w, y^{(j)})$$
(ignoring the dummy bit $y_0$). Let $c := |\{u \in \{0,1\}^{n_0} : M(w, u) = 1\}|$. Then $|\{y \in \{0,1\}^N : M'(w, y) = 1\}| = 2 c^4$, and $2 \le K' \le 2 \cdot 2^{4n_0} = 2^N$. Moreover:
- $w \in \Pi_{\mathrm{YES}} \implies c \ge K_0 \implies 2c^4 \ge 2K_0^4 = K'$.
- $w \in \Pi_{\mathrm{NO}} \implies c < K_0 / 2 \implies 2c^4 < 2K_0^4 / 16 = K' / 16$.

Construct in deterministic $\mathrm{poly}(|w|)$ time a Boolean circuit $C_w : \{0,1\}^N \to \{0,1\}$ computing $M'(w, \cdot)$ with input wires $y_1, \dots, y_N$ and internal gates $g_1, \dots, g_t$ (topologically ordered, each one of: constant $0$, constant $1$, unary $\neg a$, binary $a \land b$, or binary $a \lor b$, referencing earlier wires; adding a dummy gate $g_{\mathrm{out}} = a \land a$ if needed so the output wire $g_t$ is an internal gate, hence $t \ge 1$). Thus $|\{y \in \{0,1\}^N : C_w(y) = 1\}| = 2c^4$.

### Step 2: Parsimonious Reduction from $C_w$ to Exact 3-CNF $\psi$

Construct a 3-CNF formula $\psi$ over the variable set
$$X := \{y_1, \dots, y_N\} \cup \{g_1, \dots, g_t\} \cup \{d_0, d_1, d_2\} \cup \{u_1, \dots, u_N\}$$
as follows (treating each clause as an unordered set of $3$ literals on $3$ distinct variables, and deduplicating identical clauses):

1. **Anchor clauses ($7$ clauses):** For every triple $(b_0, b_1, b_2) \in \{0,1\}^3 \setminus \{(0,0,0)\}$, add the exact 3-clause $(\ell_0 \lor \ell_1 \lor \ell_2)$ where $\ell_j = \neg d_j$ if $b_j = 1$ and $\ell_j = d_j$ if $b_j = 0$. These $7$ distinct clauses are simultaneously satisfied if and only if $(d_0, d_1, d_2) = (0, 0, 0)$.

2. **Padding helper:** Any clause of width $1$, say $(\ell)$, on a variable outside $\{d_0, d_1, d_2\}$ is padded to the exact 3-clause $(\ell \lor d_0 \lor d_1)$. Any clause of width $2$, say $(\ell_1 \lor \ell_2)$, on two distinct variables outside $\{d_0, d_1, d_2\}$ is padded to the exact 3-clause $(\ell_1 \lor \ell_2 \lor d_0)$. Under $d_0 = d_1 = d_2 = 0$, padded clauses are logically equivalent to the original clauses, and every padded clause has exactly $3$ distinct variables (with no complementary pair).

3. **Input-copy clauses ($2N$ clauses):** For each $j \in [N]$, add the padded clauses encoding $u_j \leftrightarrow y_j$: $(u_j \lor \neg y_j \lor d_0)$ and $(\neg u_j \lor y_j \lor d_0)$. These uniquely fix $u_j = y_j$ and ensure every $y_j$ and $u_j$ occurs in $\psi$.

4. **Gate clauses:** For each gate $g_i$ ($i \in [t]$), add the padded clauses encoding its exact truth table (since $g_i$ is fresh, its variable is distinct from its input wire(s)):
   - $g_i = 0$: $(\neg g_i \lor d_0 \lor d_1)$.
   - $g_i = 1$: $(g_i \lor d_0 \lor d_1)$.
   - $g_i = \neg a$: $(g_i \lor a \lor d_0) \land (\neg g_i \lor \neg a \lor d_0)$.
   - $g_i = a \land b$ with $a = b$, or $g_i = a \lor b$ with $a = b$: $(g_i \lor \neg a \lor d_0) \land (\neg g_i \lor a \lor d_0)$.
   - $g_i = a \land b$ with $a \neq b$: $(\neg g_i \lor a \lor d_0) \land (\neg g_i \lor b \lor d_0) \land (g_i \lor \neg a \lor \neg b)$.
   - $g_i = a \lor b$ with $a \neq b$: $(g_i \lor \neg a \lor d_0) \land (g_i \lor \neg b \lor d_0) \land (\neg g_i \lor a \lor b)$.

5. **Output clause:** Add $(g_t \lor d_0 \lor d_1)$.

Let $\psi = c_1 \land \dots \land c_M$ be the resulting deduplicated 3-CNF. We verify:
- Every clause $c_i$ is a disjunction of exactly $3$ literals on $3$ distinct variables (no tautologies, no duplicates).
- Every variable in $X$ appears in at least one clause of $\psi$ ($d_0, d_1, d_2$ in anchor clauses; $y_j, u_j$ in input-copy clauses; $g_i$ in its gate clauses).
- Each $y \in \{0,1\}^N$ has a **unique** extension to $(g, d, u)$ satisfying all anchor, input-copy, and gate clauses (namely $d_0=d_1=d_2=0$, $u_j = y_j$, and each $g_i$ equal to the value computed by gate $i$ on $y$), and this unique extension satisfies the output clause $(g_t \lor d_0 \lor d_1)$ iff $C_w(y) = 1$. Hence $|\mathrm{SAT}(\psi)| = |\{y \in \{0,1\}^N : C_w(y) = 1\}| = 2c^4$.
- The $7$ anchor clauses and the $2N$ input-copy clauses are pairwise distinct (they involve disjoint sets of variables outside $\{d_0, d_1, d_2\}$), so $M \ge 2N + 7 \ge 17$, and $M = O(N + t) = \mathrm{poly}(|w|)$.

### Step 3: FGLSS Reduction from Exact 3-CNF $\psi$ to Graph $G$

Construct a simple undirected graph $G = (V, E)$ as follows:
- For each clause $c_i$ ($i \in [M]$), let $\mathrm{var}(c_i) \subseteq X$ be its $3$ distinct variables. There are exactly $7$ partial assignments $\alpha : \mathrm{var}(c_i) \to \{0,1\}$ satisfying $c_i$. Let $V_i := \{(i, \alpha) : \alpha \text{ satisfies } c_i\}$, and set $V := \bigsqcup_{i=1}^M V_i$. Thus $|V| = 7M$.
- Place an undirected edge between two distinct vertices $(i, \alpha), (j, \beta) \in V$ if and only if there exists $v \in \mathrm{var}(c_i) \cap \mathrm{var}(c_j)$ with $\alpha(v) \neq \beta(v)$.

Let $\mathrm{IS}_s(G)$ denote the set of independent sets of $G$ of size exactly $s$. We verify:
1. $G$ is simple (no self-loops, no parallel edges), and each $V_i$ is a $7$-clique (distinct $\alpha, \beta$ on $\mathrm{var}(c_i)$ disagree on at least one variable in $\mathrm{var}(c_i)$). Hence every vertex in $G$ has degree $\ge 6$, and $|E| \ge \frac{6 \cdot 7M}{2} = 21M$.
2. For every $I \in \mathrm{IS}(G)$, $|I \cap V_i| \le 1$ for all $i \in [M]$, so $|I| \le M$ (i.e., $|\mathrm{IS}_s(G)| = 0$ for all $s > M$).
3. $|\mathrm{IS}_M(G)| = |\mathrm{SAT}(\psi)| = 2c^4$:
   - Map $\sigma \in \mathrm{SAT}(\psi)$ to $I_\sigma := \{(i, \sigma|_{\mathrm{var}(c_i)}) : i \in [M]\}$. Each $(i, \sigma|_{\mathrm{var}(c_i)}) \in V_i$, and no two vertices in $I_\sigma$ disagree on any shared variable, so $I_\sigma \in \mathrm{IS}_M(G)$.
   - Injectivity: since every variable $v \in X$ belongs to $\mathrm{var}(c_i)$ for some $i \in [M]$, $\sigma$ is uniquely determined by $I_\sigma$.
   - Surjectivity: if $I \in \mathrm{IS}_M(G)$, then $|I \cap V_i| = 1$ for every $i \in [M]$; write $I \cap V_i = \{(i, \alpha_i)\}$. Independence implies $\alpha_i$ and $\alpha_j$ agree on $\mathrm{var}(c_i) \cap \mathrm{var}(c_j)$ for all $i, j$. Since $\bigcup_{i=1}^M \mathrm{var}(c_i) = X$, the union of the $\alpha_i$ defines a unique total assignment $\sigma : X \to \{0,1\}$, which satisfies every $c_i$ (as $(i, \alpha_i) \in V_i$) and satisfies $I_\sigma = I$.

### Step 4: Cloud Blow-Up to $G'$

Set $B := 10M$ (so $B \ge 170$ as $M \ge 17$). Define the simple undirected graph $G' = (V', E')$ by:
- $V' := V \times [B]$, so $r := |V'| = 7MB = 70M^2$.
- $E' := \{\{(u, a), (v, b)\} : \{u, v\} \in E,\ a, b \in [B]\}$.

Since $G$ has no self-loops, $G'$ has no self-loops (or parallel edges). Every vertex $(v, a) \in V'$ has degree $B \cdot \deg_G(v) \ge 6B \ge 1020 \ge 1$. The number of edges is
$$m' := |E'| = B^2 |E| \ge 21 M B^2 = 3B \cdot (7MB) = 3Br > r.$$

For any subset $S \subseteq V'$, let $\pi(S) := \{v \in V : S \cap (\{v\} \times [B]) \neq \emptyset\}$. Then $S \in \mathrm{IS}(G')$ if and only if $\pi(S) \in \mathrm{IS}(G)$:
- If $S \notin \mathrm{IS}(G')$, there is an edge $\{(u, a), (v, b)\} \in E'$ with $(u, a), (v, b) \in S$, so $\{u, v\} \in E$ and $u, v \in \pi(S)$, hence $\pi(S) \notin \mathrm{IS}(G)$.
- If $\pi(S) \notin \mathrm{IS}(G)$, there is an edge $\{u, v\} \in E$ with $u, v \in \pi(S)$; picking $(u, a), (v, b) \in S$ gives $\{(u, a), (v, b)\} \in E'$, hence $S \notin \mathrm{IS}(G')$.

For each fixed $I \in \mathrm{IS}(G)$, a subset $S \subseteq V'$ satisfies $\pi(S) = I$ iff $S \cap (\{v\} \times [B])$ is a nonempty subset of $\{v\} \times [B]$ ($2^B - 1$ choices) for each $v \in I$, and empty ($1$ choice) for each $v \notin I$. Thus exactly $(2^B - 1)^{|I|}$ independent sets of $G'$ project to $I$. Summing over $I \in \mathrm{IS}(G)$ and using $|I| \le M$:
$$|\mathrm{IS}(G')| = \sum_{s=0}^{M} |\mathrm{IS}_s(G)| \cdot (2^B - 1)^s.$$

### Step 5: Output 2-Local Sampler $(A_{G'}, h)$ and Correctness

Output the 2-local sampler $A_{G'} : \{0,1\}^{V'} \to \{0,1\}^{E'}$ defined by $A_{G'}(y)_e := y_p \lor y_q$ for each edge $e = \{p, q\} \in E'$ (every output bit is the disjunction of exactly two distinct unnegated input bits, no duplicate output bits, and every input bit is read by at least $6B \ge 1$ output bits).

Define the integer
$$k' := K' \cdot (2^B - 1)^M.$$
We verify $2 \le k' < 2^{r-1}$:
- Since $K' \ge 2$ and $B \ge 170$, $k' \ge 2$.
- Since $M \ge 2N + 7 > N$ and $K' \le 2^N$, we have $K' < 2^M$, so
  $$k' < 2^M \cdot 2^{BM} = 2^{(B+1)M} < 2^{7BM - 1} = 2^{r - 1}$$
  because $(7BM - 1) - (B+1)M = (6B - 1)M - 1 \ge 1019 \cdot 17 - 1 > 0$.

Let $L := \lfloor \log_2 k' \rfloor$ (i.e., `k'.bit_length() - 1`), so $2^L \le k' < 2^{L+1}$ and $1 \le L \le r - 2$. Set the integer threshold
$$h := r - L + 1.$$
Then $3 \le h \le r < m'$, $2^{r - h + 1} = 2^L \le k'$, and $k' < 2^{L+1} = 2^{r - h + 2}$.

- **YES case ($w \in \Pi_{\mathrm{YES}}$):** We have $|\mathrm{IS}_M(G)| = 2c^4 \ge K'$. Since all summands in $|\mathrm{IS}(G')|$ are nonnegative,
  $$|\mathrm{IS}(G')| \ge |\mathrm{IS}_M(G)| \cdot (2^B - 1)^M \ge K' (2^B - 1)^M = k' \ge 2^{r - h + 1} > 2^{r - h}.$$
  By Lemma 1(1), $\Pr[A_{G'}(U_r) = 1^{E'}] = |\mathrm{IS}(G')|/2^r > 2^{-h}$, so $H_\infty(A_{G'}(U_r)) < h$ (hence $\le h$).

- **NO case ($w \in \Pi_{\mathrm{NO}}$):** We have $|\mathrm{IS}_M(G)| = 2c^4 < K'/16$. Also $\sum_{s=0}^{M-1} |\mathrm{IS}_s(G)| \le |2^V| = 2^{7M}$, and $(2^B - 1)^s \le (2^B - 1)^{M-1}$ for all $0 \le s \le M - 1$. Therefore
  $$|\mathrm{IS}(G')| < \frac{K'}{16} (2^B - 1)^M + 2^{7M} (2^B - 1)^{M-1} = \left(\frac{1}{16} + \frac{2^{7M}}{K'(2^B - 1)}\right) k'.$$
  Since $K' \ge 2$, $B = 10M$, $M \ge 17$, and $2^{10M} - 1 \ge 2^{10M - 1}$:
  $$\frac{2^{7M}}{K'(2^B - 1)} \le \frac{2^{7M}}{2 \cdot 2^{10M - 1}} = 2^{-3M} \le 2^{-51} < \frac{1}{16}.$$
  Hence
  $$|\mathrm{IS}(G')| < \left(\frac{1}{16} + \frac{1}{16}\right) k' = \frac{k'}{8} < \frac{2^{r - h + 2}}{8} = 2^{r - h - 1}.$$
  By Lemma 1(3), for every $x \in \{0,1\}^{E'}$,
  $$\Pr[A_{G'}(U_r) = x] \le \frac{|\mathrm{IS}(G')|}{2^r} < 2^{-(h + 1)},$$
  so $H_\infty(A_{G'}(U_r)) > h + 1$.

### Running Time

The circuit $C_w$ has size $s = \mathrm{poly}(|w|)$ and $N = 4p(|w|) + 1 = \mathrm{poly}(|w|)$ inputs. Thus $M = O(N + s) = \mathrm{poly}(|w|)$, $|V| = 7M$, $B = 10M$, $r = 70M^2$, and $m' \le B^2 \binom{7M}{2} = O(M^4) = \mathrm{poly}(|w|)$. The integer $k' = K'(2^B - 1)^M$ has bit-length $O(BM) = O(M^2) = \mathrm{poly}(|w|)$ and is computed by repeated squaring in $\mathrm{poly}(|w|)$ time, yielding $L = \lfloor \log_2 k' \rfloor$ and $h = r - L + 1$ in $\mathrm{poly}(|w|)$ time. The description of $A_{G'}$ (a list of $m'$ pairs of distinct indices in $[r]$) has size $O(m' \log r) = \mathrm{poly}(|w|)$. Hence the entire reduction runs in deterministic polynomial time. $\square$

---

## Remarks

1. **Arbitrary constant additive gap $g \ge 1$:** Replacing the gap-amplification exponent $4$ in Step 1 by any fixed integer $a \ge \lceil g \rceil + 3$ gives $K' = 2K_0^a$ with NO-case bound $2c^a < K'/2^a$. For the Step 1 boundary branches, retain $(A_{\mathrm{yes}}, h_{\mathrm{yes}}) = (A_{K_6}, 4)$ (still $H_\infty < 4$) and take $(A_{\mathrm{no}}, h_{\mathrm{no}}) := (A_{K_{r_0}}, 3)$ with $r_0 := 2\lceil g \rceil + 6$ and $m_0 := \binom{r_0}{2}$ (so $3 \le 3 \le r_0 < m_0$ and $|\mathrm{IS}(K_{r_0})| = r_0 + 1 = 2\lceil g \rceil + 7 < 8 \cdot 2^{\lceil g \rceil} = 2^{r_0 - 3 - \lceil g \rceil}$ for all $\lceil g \rceil \ge 1$, giving $H_\infty(A_{K_{r_0}}(U_{r_0})) > 3 + \lceil g \rceil \ge h_{\mathrm{no}} + g$). In the main branch, setting $h := r - L + 1$ still yields YES: $|\mathrm{IS}(G')| \ge 2^{r-h+1} > 2^{r-h}$ ($H_\infty < h$), and NO: $|\mathrm{IS}(G')| < (2^{-a} + 2^{-3M}) k' < 2^{-(a-1)} k' < 2^{r - h + 2 - (a - 1)} = 2^{r - (h + a - 3)} \le 2^{r - (h + g)}$ ($H_\infty > h + g$), since $M \ge 2N + 7 \ge 2a + 7 > a/3$. (Membership in $\mathsf{prSBP}$ also holds for every gap $g \ge 1$ since $H_\infty > h + g \implies H_\infty > h + 1$.)
2. **Sharpness of the locality threshold:** Combined with the fact that `1-Local-Min-Ent-Gap` is in $\mathsf{P}$ (Watson `TR12-070`), this completes the locality classification of `d-Local-Min-Ent-Gap`: polynomial-time solvable for $d = 1$ and $\mathsf{prSBP}$-complete for every constant $d \ge 2$ (even restricted to monotone 2-OR gates, or equivalently monotone 2-AND gates, 2-NOR gates, or 2-NAND gates). By contrast, if every output bit is a 2-local XOR (parity) gate, the output distribution is uniform over an affine subspace of $\mathbb{F}_2^m$, so its exact min-entropy equals the $\mathbb{F}_2$-rank of the generator matrix (in $\mathsf{P}$).
3. **Why monotonicity mattered:** Lemma 1 fails for general (non-monotone) 2-CNF formulas. For example, $(y_1 \lor y_2,\; \neg y_1 \lor y_3,\; \neg y_1 \lor \neg y_3,\; \neg y_2 \lor y_4,\; \neg y_2 \lor \neg y_4,\; y_3 \lor y_4)$ has $0$ preimages for $1^6$ (since the middle four clauses force $y_1 = y_2 = 0$, falsifying $y_1 \lor y_2$), while $(0, 1, 1, 1, 1, 1)$ has $3$ preimages (for $(y_3, y_4) \in \{(0,1),(1,0),(1,1)\}$). Reducing through monotone 2-CNF avoids Watson's extra auxiliary bit $z_j$ completely.
4. **What is NOT established:** This settles the complexity of `2-Local-Min-Ent-Gap` under Watson's exact definition (where each output bit depends on $\le 2$ input bits and input bits have unbounded fan-out). It does not address bounded-fan-out (read-$k$) samplers, Shannon entropy estimation for 2-local samplers, or separating $\mathsf{SBP}$ from $\mathsf{NP}$, $\mathsf{MA}$, or $\mathsf{AM}$.
