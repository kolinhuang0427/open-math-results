# Proof: Optimal $\Omega(n)$ Randomized Query Complexity for Bridgeless Matroids

**Label:** written proof with self-contained exact-arithmetic verification on finite matroids (passed Gate 2 novelty check; pending `audit-2` delta re-audit and Gate 3 novelty check).

**Target:** Raghav Kulkarni and Miklos Santha, *"Query complexity of matroids"*, ECCC `TR12-063` (17 May 2012); *CIAC 2013*, LNCS 7878, pp. 300–311, DOI: `10.1007/978-3-642-38233-8_25` — improving Theorem 3 from $R(f_{\mathcal{M}}) = \Omega(n / \log n)$ to the asymptotically optimal $R(f_{\mathcal{M}}) = \Theta(n)$ for every finite bridgeless matroid $\mathcal{M}$.

---

## Definitions

Let $\mathcal{M} = (E, \mathcal{I})$ be a finite matroid on ground set $E$ of size $n := |E|$, with rank function $\mathrm{rk}_{\mathcal{M}}(S) := \max\{|I| : I \subseteq S,\ I \in \mathcal{I}\}$ and total rank $r := \mathrm{rk}_{\mathcal{M}}(E)$. Recall the standard matroid axioms: $\emptyset \in \mathcal{I}$; downward closure ($I \in \mathcal{I}, J \subseteq I \implies J \in \mathcal{I}$); and submodularity of $\mathrm{rk}_{\mathcal{M}}$:
$$\mathrm{rk}_{\mathcal{M}}(A \cup B) + \mathrm{rk}_{\mathcal{M}}(A \cap B) \le \mathrm{rk}_{\mathcal{M}}(A) + \mathrm{rk}_{\mathcal{M}}(B) \qquad \forall A, B \subseteq E.$$

- A subset $C \subseteq E$ is a **circuit** if $C \notin \mathcal{I}$ and every proper subset of $C$ lies in $\mathcal{I}$; in particular $C \neq \emptyset$ and $\mathrm{rk}_{\mathcal{M}}(C) = |C| - 1$. (A circuit of size $1$ is a *loop*.)
- A subset $B \subseteq E$ is a **basis** if $B \in \mathcal{I}$ and $|B| = r$.
- An element $e \in E$ is a **bridge** (or **coloop**) if $\mathrm{rk}_{\mathcal{M}}(E \setminus \{e\}) = r - 1$. The matroid $\mathcal{M}$ is **bridgeless** if it has no bridge, i.e., $\mathrm{rk}_{\mathcal{M}}(E \setminus \{e\}) = r$ for every $e \in E$. (Loops are allowed; $\mathcal{M}$ need not be connected or representable.)
- For $A \subseteq E$, the **contraction** $\mathcal{M} / A$ is the matroid on ground set $E \setminus A$ with rank function
  $$\mathrm{rk}_{\mathcal{M}/A}(S) := \mathrm{rk}_{\mathcal{M}}(A \cup S) - \mathrm{rk}_{\mathcal{M}}(A) \qquad (S \subseteq E \setminus A),$$
  so $S \subseteq E \setminus A$ is independent in $\mathcal{M} / A$ if and only if $\mathrm{rk}_{\mathcal{M}}(A \cup S) = \mathrm{rk}_{\mathcal{M}}(A) + |S|$.
- Let $f_{\mathcal{M}} : \{0, 1\}^E \to \{0, 1\}$ denote the indicator function of $\mathcal{I}$: identifying $x \in \{0, 1\}^E$ with $S_x := \{e \in E : x_e = 1\}$, we set $f_{\mathcal{M}}(x) := 1$ iff $S_x \in \mathcal{I}$. *(Note: `TR12-063` abstract p. 1 uses this convention, while §2.1 p. 6 flips to $f_{\mathcal{M}}(x) = 0 \iff S_x \in \mathcal{I}$; negating $f_{\mathcal{M}}$ leaves $R_\varepsilon$ and $R_0$ unchanged and swaps $R_\varepsilon^1 \leftrightarrow R_\varepsilon^0$, both lower-bounded identically below.)*
- A **randomized decision tree** $\mathcal{T}$ is a probability distribution over deterministic decision trees $T$ on $\{0, 1\}^E$. (We allow $\mathcal{T}$ to query the same coordinate multiple times; $\mathrm{cost}(T, x)$ counts total queries made by $T$ on $x$ before outputting a bit $T(x) \in \{0, 1\}$.)
  - $R_\varepsilon(f)$ (two-sided error $\varepsilon \in [0, 1/2)$) is the minimum of $\max_{x \in \{0,1\}^E} \mathbb{E}_{T \sim \mathcal{T}}[\mathrm{cost}(T, x)]$ over all $\mathcal{T}$ satisfying $\Pr_{T \sim \mathcal{T}}[T(x) \neq f(x)] \le \varepsilon$ for all $x \in \{0, 1\}^E$. *(Any lower bound on this expected-cost complexity a fortiori lower-bounds worst-case depth $\max_{T \in \mathrm{supp}(\mathcal{T})} \mathrm{depth}(T)$, which is the definition in `TR12-063` §1.1 p. 2.)*
  - $R_\varepsilon^1(f)$ (resp. $R_\varepsilon^0(f)$) restricts further to $\mathcal{T}$ with zero error on all $1$-inputs (resp. all $0$-inputs) and error $\le \varepsilon$ on all remaining inputs.
  - $R_0(f)$ is the special case $\varepsilon = 0$ (zero-error / Las Vegas randomized decision trees).

*(Note: For any finite probability space, the deterministic decision trees on $\{0, 1\}^E$ with finite depth are effectively finite once redundant queries are ignored, or more generally we apply linearity of expectation directly over $\mathcal{T}$ — no minimax duality theorem is even required! To handle possibly infinite-support $\mathcal{T}$ with finite expected cost $\max_x \mathbb{E}_{T \sim \mathcal{T}}[\mathrm{cost}(T, x)] < \infty$, every random variable below is nonnegative and all sums over $i \in [t]$ and $x \in \{0,1\}^E$ are finite, so Tonelli's theorem justifies swapping $\mathbb{E}_{T \sim \mathcal{T}}$ and $\mathbb{E}_{x}$.)*

---

## Theorem

Let $\mathcal{M} = (E, \mathcal{I})$ be any finite bridgeless matroid with $n = |E|$, rank $r = \mathrm{rk}_{\mathcal{M}}(E)$, and corank $t = n - r$. Then:
1. For every $\varepsilon \in [0, 1/2)$,
   $$R_\varepsilon(f_{\mathcal{M}}) \ge \left(\frac{1}{2} - \varepsilon\right) n.$$
   In particular, $R_{1/3}(f_{\mathcal{M}}) \ge n / 6$ (hence $R_{1/3}(f_{\mathcal{M}}) = \Theta(n)$, since $R_{1/3}(f_{\mathcal{M}}) \le D(f_{\mathcal{M}}) \le n$).
2. For every $\varepsilon \in [0, 1)$,
   $$R_\varepsilon^1(f_{\mathcal{M}}) \ge \frac{1 - \varepsilon}{2} n \qquad \text{and} \qquad R_\varepsilon^0(f_{\mathcal{M}}) \ge \frac{1 - \varepsilon}{2} n.$$
3. For zero-error randomized decision trees,
   $$R_0(f_{\mathcal{M}}) \ge \frac{n + t}{2} = n - \frac{r}{2}.$$

---

## Proof

### Lemma 1 (Transversal-Complement Basis Partition)

Every finite bridgeless matroid $\mathcal{M} = (E, \mathcal{I})$ admits a partition $E = E_1 \sqcup E_2 \sqcup \dots \sqcup E_t$ into $t = |E| - \mathrm{rk}_{\mathcal{M}}(E)$ nonempty subsets such that for **every** choice $(e_1, \dots, e_t) \in E_1 \times \dots \times E_t$, the set $E \setminus \{e_1, \dots, e_t\}$ is a basis of $\mathcal{M}$. *(This existence statement is also proved in `TR12-063` Proposition 1, p. 7, via ear decompositions; we give a self-contained proof by circuit contraction and submodularity.)*

**Proof of Lemma 1.** By strong induction on $n = |E|$.

- **Base case ($n = 0$):** Here $E = \emptyset$, $\mathrm{rk}_{\mathcal{M}}(\emptyset) = 0$, and $t = 0$. The empty partition satisfies the claim vacuously since $\emptyset$ is the unique basis of $\mathcal{M}$.

- **Inductive step ($n \ge 1$):** Pick any $a \in E$. Because $\mathcal{M}$ is bridgeless, $\mathrm{rk}_{\mathcal{M}}(E) = \mathrm{rk}_{\mathcal{M}}(E \setminus \{a\}) \le n - 1 < n$, so $E$ is dependent ($E \notin \mathcal{I}$). Let $E_1 \subseteq E$ be an inclusion-minimal dependent subset, i.e., a circuit of $\mathcal{M}$. Then $E_1$ is nonempty and $\mathrm{rk}_{\mathcal{M}}(E_1) = |E_1| - 1$.

  Set $E' := E \setminus E_1$ and $\mathcal{M}' := \mathcal{M} / E_1$. Since $|E'| = n - |E_1| < n$, we check that $\mathcal{M}'$ is bridgeless: for any $f \in E'$, we have $E_1 \cup (E' \setminus \{f\}) = E \setminus \{f\}$, and because $f$ is not a bridge of $\mathcal{M}$,
  $$\mathrm{rk}_{\mathcal{M}'}(E' \setminus \{f\}) = \mathrm{rk}_{\mathcal{M}}(E \setminus \{f\}) - \mathrm{rk}_{\mathcal{M}}(E_1) = \mathrm{rk}_{\mathcal{M}}(E) - \mathrm{rk}_{\mathcal{M}}(E_1) = \mathrm{rk}_{\mathcal{M}'}(E').$$
  Thus $\mathcal{M}'$ has no bridge. By the induction hypothesis, $E'$ admits a partition $E' = E_2 \sqcup \dots \sqcup E_t$ into nonempty sets with
  $$t - 1 = |E'| - \mathrm{rk}_{\mathcal{M}'}(E') = (n - |E_1|) - \bigl(\mathrm{rk}_{\mathcal{M}}(E) - (|E_1| - 1)\bigr) = n - \mathrm{rk}_{\mathcal{M}}(E) - 1,$$
  so $t = n - \mathrm{rk}_{\mathcal{M}}(E)$, and $E = E_1 \sqcup E_2 \sqcup \dots \sqcup E_t$ is a partition of $E$ into $t$ nonempty sets.

  Finally, take any $(e_1, e_2, \dots, e_t) \in E_1 \times E_2 \times \dots \times E_t$, and let $B_1 := E_1 \setminus \{e_1\}$ and $B_2 := E' \setminus \{e_2, \dots, e_t\}$. Then $E \setminus \{e_1, \dots, e_t\} = B_1 \cup B_2$ with $B_1 \cap B_2 = \emptyset$. Since $E_1$ is a circuit, $B_1 \in \mathcal{I}$, so $|B_1| = \mathrm{rk}_{\mathcal{M}}(B_1) = |E_1| - 1 = \mathrm{rk}_{\mathcal{M}}(E_1)$. By the induction hypothesis, $B_2$ is a basis of $\mathcal{M}'$, so $|B_2| = \mathrm{rk}_{\mathcal{M}'}(B_2) = \mathrm{rk}_{\mathcal{M}'}(E') = \mathrm{rk}_{\mathcal{M}}(E) - \mathrm{rk}_{\mathcal{M}}(E_1)$. Applying submodularity to $E_1$ and $B_1 \cup B_2$ (whose union is $E_1 \cup B_2$ and whose intersection is $B_1$) gives
  $$\mathrm{rk}_{\mathcal{M}}(E_1 \cup B_2) + \mathrm{rk}_{\mathcal{M}}(B_1) \le \mathrm{rk}_{\mathcal{M}}(E_1) + \mathrm{rk}_{\mathcal{M}}(B_1 \cup B_2).$$
  Since $\mathrm{rk}_{\mathcal{M}}(B_1) = \mathrm{rk}_{\mathcal{M}}(E_1)$, it follows that $\mathrm{rk}_{\mathcal{M}}(B_1 \cup B_2) \ge \mathrm{rk}_{\mathcal{M}}(E_1 \cup B_2)$ (and hence equality holds by monotonicity). Therefore
  $$\mathrm{rk}_{\mathcal{M}}(B_1 \cup B_2) = \mathrm{rk}_{\mathcal{M}}(E_1 \cup B_2) = \mathrm{rk}_{\mathcal{M}}(E_1) + \mathrm{rk}_{\mathcal{M}'}(B_2) = |B_1| + |B_2| = |B_1 \cup B_2| = \mathrm{rk}_{\mathcal{M}}(E).$$
  Hence $B_1 \cup B_2 = E \setminus \{e_1, \dots, e_t\}$ is independent of size $\mathrm{rk}_{\mathcal{M}}(E)$, i.e., a basis of $\mathcal{M}$. $\square$

---

### Lemma 2 (Single-Part Single-Zero Bound)

Fix a finite nonempty set $E_i$ of size $k := |E_i| \ge 1$ and any deterministic decision tree $T$ on $\{0, 1\}^{E_i}$ (whose other coordinates, if any, are fixed). For each $e \in E_i$, let $x^{(e)} \in \{0, 1\}^{E_i}$ be the string with $x^{(e)}_e = 0$ and $x^{(e)}_{e'} = 1$ for all $e' \in E_i \setminus \{e\}$. Let $Q_i(x)$ denote the number of queries (counting multiplicities) made by $T$ to elements of $E_i$ on input $x$. Then:
1. For $e$ drawn uniformly from $E_i$,
   $$\mathbb{E}_{e \sim \mathrm{Unif}(E_i)}[Q_i(x^{(e)})] \ge \frac{k}{2} \cdot \Pr_{e \sim \mathrm{Unif}(E_i)}[T \text{ queries } e \text{ on } x^{(e)}].$$
2. If $T$ queries $e$ on $x^{(e)}$ for **every** $e \in E_i$, then
   $$\mathbb{E}_{e \sim \mathrm{Unif}(E_i)}[Q_i(x^{(e)})] \ge \frac{k + 1}{2}.$$

**Proof of Lemma 2.** Consider the all-ones input $y := 1^{E_i}$. If $T$ never halts on $y$, then $Q_i(y) = \infty$; in our application every deterministic tree in $\mathrm{supp}(\mathcal{T})$ has finite expected cost on all inputs, so we assume $T$ halts after finitely many queries on every input $x^{(e)}$ and on $y$ (indeed, if $T$ fails to halt on $y$ after querying $k$ distinct elements of $E_i$, then $s_1, \dots, s_k$ below are still defined and finite!).

Let $s_1, s_2, \dots, s_L \in E_i$ be the **distinct** elements of $E_i$ queried by $T$ along its execution on input $y$, ordered by the step at which each is first queried. Clearly $0 \le L \le k$.

- **Claim:** For every $e \in E_i$, $T$ queries $e$ on input $x^{(e)}$ if and only if $e \in \{s_1, \dots, s_L\}$.
  *Proof:* Since $x^{(e)}$ and $y$ agree on every coordinate in $E_i \setminus \{e\}$ (and on all fixed external coordinates), the execution of $T$ on $x^{(e)}$ is identical to its execution on $y$ up to (and including) the first query to $e$, if such a query occurs. If $e \notin \{s_1, \dots, s_L\}$, $T$ never queries $e$ on $y$, so its execution on $x^{(e)}$ is identical to that on $y$ and never queries $e$. If $e = s_j$ for some $j \in [L]$, then on $x^{(e)}$ the tree executes the exact same prefix of queries as on $y$ through the first query to $s_j$, hence queries $s_j = e$ (having first queried $s_1, \dots, s_{j-1}$ at earlier distinct steps).

Thus $\Pr_{e \sim \mathrm{Unif}(E_i)}[T \text{ queries } e \text{ on } x^{(e)}] = L / k$. Moreover:
- If $e \notin \{s_1, \dots, s_L\}$, the execution of $T$ on $x^{(e)}$ equals that on $y$ and queries all $L$ distinct elements $s_1, \dots, s_L$, so $Q_i(x^{(e)}) \ge L$.
- If $e = s_j$ ($j \in [L]$), then $T$ queries the $j$ distinct elements $s_1, \dots, s_j$ (possibly followed by further queries after reading $x^{(e)}_{s_j} = 0$), so $Q_i(x^{(e)}) \ge j$.

Averaging over all $k$ choices of $e \in E_i$ yields
$$\mathbb{E}_{e \sim \mathrm{Unif}(E_i)}[Q_i(x^{(e)})] \ge \frac{1}{k}\left((k - L) L + \sum_{j=1}^L j\right) = \frac{1}{k}\left(k L - L^2 + \frac{L(L + 1)}{2}\right) = \frac{L(2k - L + 1)}{2k}.$$
1. Since $L \le k$, we have $2k - L + 1 \ge k + 1 > k$, so $\frac{L(2k - L + 1)}{2k} \ge \frac{L}{2} = \frac{k}{2} \cdot \frac{L}{k}$.
2. If $T$ queries $e$ on $x^{(e)}$ for every $e \in E_i$, then $L = k$, so $\frac{L(2k - L + 1)}{2k} = \frac{k + 1}{2}$. $\square$

*(Sanity check: if $T$ fails to halt on $y$ after querying distinct elements $s_1, \dots, s_L \in E_i$ with $L < k$, then for every $e \notin \{s_1, \dots, s_L\}$ the execution on $x^{(e)}$ still executes all $L$ queries $s_1, \dots, s_L$ — possibly looping on coordinates outside $E_i$ — so $Q_i(x^{(e)}) \ge L$ still holds, making (1) hold unconditionally while (2) is vacuous. Thus Lemma 2 holds for every deterministic decision tree $T$ with arbitrary query counts in $\mathbb{Z}_{\ge 0} \cup \{\infty\}$.)*

---

### Completion of the Proof

If $n = 0$, all three inequalities read $R \ge 0$, which holds trivially. Assume $n \ge 1$.

By Lemma 1, partition $E = E_1 \sqcup \dots \sqcup E_t$ into $t = n - r \ge 1$ nonempty subsets (with $\sum_{i=1}^t |E_i| = n$) such that $E \setminus \{e_1, \dots, e_t\}$ is a basis of $\mathcal{M}$ for every $(e_1, \dots, e_t) \in E_1 \times \dots \times E_t$.

Define a coupled pair of random inputs $(X, X')$ in $\{0, 1\}^E$:
- Sample $(e_1, \dots, e_t)$ by drawing each $e_i \sim \mathrm{Unif}(E_i)$ independently. Set $X := \mathbf{1}_{E \setminus \{e_1, \dots, e_t\}}$, and let $\mu_1$ denote the distribution of $X$. By Lemma 1, $S_X$ is a basis of $\mathcal{M}$, so **$f_{\mathcal{M}}(X) = 1$ always**.
- Independently of $(e_1, \dots, e_t)$, sample $I \in [t]$ with $\Pr[I = i] = |E_i| / n$ (valid since $|E_i| \ge 1$ and $\sum_{i=1}^t |E_i| = n$). Set $X' := \mathbf{1}_{(E \setminus \{e_1, \dots, e_t\}) \cup \{e_I\}}$, and let $\mu_0$ denote the distribution of $X'$. Since $|S_{X'}| = |S_X| + 1 = r + 1 > \mathrm{rk}_{\mathcal{M}}(E)$, $S_{X'}$ is dependent, so **$f_{\mathcal{M}}(X') = 0$ always**.

Now let $\mathcal{T}$ be any randomized decision tree computing $f_{\mathcal{M}}$ with worst-case expected cost $d := \max_{x \in \{0,1\}^E} \mathbb{E}_{T \sim \mathcal{T}}[\mathrm{cost}(T, x)] < \infty$. For any deterministic tree $T$ and any $i \in [t]$, let $Q_i(T, x)$ be the number of queries (with multiplicity) made by $T$ to elements of $E_i$ on input $x$, so $\sum_{i=1}^t Q_i(T, x) = \mathrm{cost}(T, x)$ (as $E_1, \dots, E_t$ partition $E$).

**Key coupling inequality.** For any deterministic tree $T$:
- Because $X$ and $X'$ differ only at the single coordinate $e_I$, whenever $T$ does not query $e_I$ on input $X$, it follows the exact same execution path on $X'$ and outputs $T(X') = T(X)$.
- Hence
  $$\Pr_{X, I}[T(X) \neq T(X')] \le \Pr_{X, I}[T \text{ queries } e_I \text{ on } X] = \sum_{i=1}^t \frac{|E_i|}{n} \cdot \Pr_{(e_1,\dots,e_t)}[T \text{ queries } e_i \text{ on } X].$$
- For each fixed $i \in [t]$ and each fixed tuple $e_{-i} = (e_j)_{j \neq i} \in \prod_{j \neq i} E_j$, conditioning on $e_{-i}$ fixes all coordinates outside $E_i$ and leaves $e_i \sim \mathrm{Unif}(E_i)$ as the unique $0$ inside $E_i$. Applying Lemma 2(1) and then averaging over $e_{-i}$ yields
  $$\Pr_{(e_1,\dots,e_t)}[T \text{ queries } e_i \text{ on } X] \le \frac{2}{|E_i|} \cdot \mathbb{E}_{X \sim \mu_1}[Q_i(T, X)].$$
- Substituting into the sum cancels $|E_i|$ identically:
  $$\Pr_{X, I}[T(X) \neq T(X')] \le \sum_{i=1}^t \frac{|E_i|}{n} \cdot \frac{2}{|E_i|} \mathbb{E}_{X \sim \mu_1}[Q_i(T, X)] = \frac{2}{n} \mathbb{E}_{X \sim \mu_1}\left[\sum_{i=1}^t Q_i(T, X)\right] = \frac{2}{n} \mathbb{E}_{X \sim \mu_1}[\mathrm{cost}(T, X)]. \tag{$\star$}$$

Taking expectation over $T \sim \mathcal{T}$ (using Tonelli's theorem for the nonnegative cost):
$$\mathbb{E}_{T \sim \mathcal{T}}\Pr_{X, I}[T(X) \neq T(X')] \le \frac{2}{n} \mathbb{E}_{X \sim \mu_1}\mathbb{E}_{T \sim \mathcal{T}}[\mathrm{cost}(T, X)] \le \frac{2d}{n}. \tag{$\star\star$}$$

We now read off all three parts immediately:

1. **Two-sided error $\varepsilon \in [0, 1/2)$:** For every realization $(T, X, X')$, if $T(X) = T(X')$ then $T$ errs on exactly one of $X$ (where $f_{\mathcal{M}} = 1$) or $X'$ (where $f_{\mathcal{M}} = 0$), so $\mathbf{1}[T(X) = 0] + \mathbf{1}[T(X') = 1] \ge \mathbf{1}[T(X) = T(X')]$. Taking expectations over $T, X, I$:
   $$2\varepsilon \ge \mathbb{E}_{X \sim \mu_1}\Pr_T[T(X) = 0] + \mathbb{E}_{X' \sim \mu_0}\Pr_T[T(X') = 1] \ge \mathbb{E}_T\Pr_{X, I}[T(X) = T(X')] = 1 - \mathbb{E}_T\Pr_{X, I}[T(X) \neq T(X')] \ge 1 - \frac{2d}{n}.$$
   Rearranging gives $d \ge \left(\frac{1}{2} - \varepsilon\right) n$. At $\varepsilon = 1/3$, $R_{1/3}(f_{\mathcal{M}}) \ge n/6$.

2. **One-sided error $\varepsilon \in [0, 1)$:** If $\mathcal{T}$ has zero error on $1$-inputs (resp. $0$-inputs) and error $\le \varepsilon$ on $0$-inputs (resp. $1$-inputs), then $\mathbf{1}[T(X) = 0] + \mathbf{1}[T(X') = 1]$ has expectation $\le \varepsilon$ (instead of $\le 2\varepsilon$). Plugging into the same inequality gives $\varepsilon \ge 1 - \frac{2d}{n}$, hence $d \ge \frac{1 - \varepsilon}{2} n$.

3. **Zero-error (Las Vegas, $\varepsilon = 0$):** Every tree $T \in \mathrm{supp}(\mathcal{T})$ satisfies $T(x) = f_{\mathcal{M}}(x)$ for all $x \in \{0, 1\}^E$. In particular, for every $i \in [t]$, every fixed $e_{-i} \in \prod_{j \neq i} E_j$, and every $e \in E_i$, we have $T(x^{(e)}) = 1 \neq 0 = T(x^{(e)} \oplus \mathbf{1}_{\{e\}})$ (since $|S_{x^{(e)}} \cup \{e\}| = r + 1$), so $T$ must query $e$ on $x^{(e)}$. By Lemma 2(2), $\mathbb{E}_{e \sim \mathrm{Unif}(E_i)}[Q_i(T, x^{(e)})] \ge \frac{|E_i| + 1}{2}$. Averaging over $e_{-i}$, summing over $i \in [t]$, and averaging over $T \sim \mathcal{T}$ yields
   $$d \ge \mathbb{E}_{X \sim \mu_1}\mathbb{E}_{T \sim \mathcal{T}}[\mathrm{cost}(T, X)] \ge \sum_{i=1}^t \frac{|E_i| + 1}{2} = \frac{n + t}{2} = n - \frac{r}{2}. \qquad \square$$

---

## Remarks

1. **Tightness of the $\mu_1$-average lower bounds:** For the zero-error bound (3), the $\mu_1$-expected cost lower bound $n - r/2$ is exact on $U_{0, n}$ (all loops: $r = 0$, cost $n$), on $U_{n-1, n}$ (single $n$-circuit / $\mathrm{NAND}_n$: $r = n - 1$, $\mu_1$-cost $(n+1)/2$), and on $U_{1, 2}^{\oplus n/2}$ (disjoint parallel pairs: $r = n/2$, cost $3n/4$).
2. **Why sensitivity/block sensitivity failed in `TR12-063`:** For the graphic matroid of $k = n / \log_2 n$ disjoint cycles of length $\ell = \log_2 n$, $f_{\mathcal{M}} = \bigwedge_{i=1}^k \mathrm{NAND}_\ell$ is negated $\mathrm{TRIBES}$, which has $s(f_{\mathcal{M}}) = bs(f_{\mathcal{M}}) = C(f_{\mathcal{M}}) = O(n / \log n)$. The coupled transversal-complement basis distribution directly bypasses this barrier.
3. **Necessity of bridgelessness:** If $e \in E$ is a bridge (coloop), then $e$ belongs to no circuit, so $f_{\mathcal{M}}$ is independent of $x_e$; in particular, for the free matroid $U_{n, n}$, $f_{\mathcal{M}} \equiv 1$ and $R(f_{\mathcal{M}}) = 0$.
4. **What is NOT established:** This theorem concerns the indicator $f_{\mathcal{M}}$ of independent sets of a fixed known bridgeless matroid $\mathcal{M}$ (with queries to elements $e \in E$). It does not address matroid-property testing with an independence oracle (where $\mathcal{M}$ itself is unknown), nor does it improve the tight quantum bound $Q(f_{\mathcal{M}}) = \Omega(\sqrt{n})$ of `TR12-063`.
