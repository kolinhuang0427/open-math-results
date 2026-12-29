# Proof: Question 1 of Fijalkow–Gimbert–Oualhadj (`arXiv:1104.3055v5`, *LICS 2012*) Is Undecidable (**NO**)

## Statement Settled

In *Deciding the Value 1 Problem of Probabilistic Leaktight Automata*, `arXiv:1104.3055v5` (L2813–2823; *LICS 2012*, `DOI:10.1109/lics.2012.40`), Fijalkow, Gimbert, and Oualhadj ask:

> *"Given a probabilistic automaton whose transition probabilities are unspecified (only positivity is specified),*
> *1. is it decidable whether the answer to the value $1$ problem is the same for any choice of transition probabilities?"*

**Answer: NO.** The decision problem (`All ∪ None` for numberless probabilistic automata) is **undecidable**, both when transition probabilities range over all real stochastic assignments $\mathcal{D}_{\mathbb{R}}(Q)$ and when they are restricted to rational stochastic assignments $\mathcal{D}_{\mathbb{Q}}(Q)$, and likewise over a fixed binary alphabet $\{0, 1\}$.

---

## Definitions and External Prerequisites

1. **Probabilistic automaton (PA)** (`arXiv:1104.3055v5` L149–152; `arXiv:1709.03122v1` `defs.tex` L42–46, L100–106): A tuple $\mathcal{A} = (Q, A, q_0, \Delta, F)$ with finite state set $Q$, finite input alphabet $A$, initial state $q_0 \in Q$, accepting states $F \subseteq Q$, and transition function $\Delta : Q \times A \to \mathcal{D}(Q)$ assigning a probability distribution over $Q$ to each $(q, c) \in Q \times A$. Extending $\Delta$ to words $u \in A^*$, write $\Pr_{\mathcal{A}}(q \xrightarrow{u} S)$ for the probability of reaching $S \subseteq Q$ from $q$ on $u$, and $\Pr_{\mathcal{A}}(u) := \Pr_{\mathcal{A}}(q_0 \xrightarrow{u} F)$. The *value* of $\mathcal{A}$ is
   $$\mathrm{val}(\mathcal{A}) := \sup_{u \in A^*} \Pr_{\mathcal{A}}(u).$$
   A PA is *simple* if all transition probabilities lie in $\{0, 1/2, 1\}$.

2. **Numberless probabilistic automaton (NPA)** (`arXiv:1709.03122v1` `defs.tex` L116–125, matching `arXiv:1104.3055v5` L2814–2815): A tuple $\mathcal{N} = (Q, A, q_0, T, F)$ where $T \subseteq Q \times A \times Q$ is a total transition support ($\forall q \in Q, \forall c \in A, \exists q' \in Q : (q, c, q') \in T$). A probabilistic transition function $\Delta : Q \times A \to \mathcal{D}(Q)$ is *consistent* with $T$ if for all $q, q' \in Q$ and $c \in A$,
   $$\Delta(q, c)(q') > 0 \iff (q, c, q') \in T.$$
   (In particular, if $|\{q' : (q, c, q') \in T\}| = 1$, then $\Delta(q, c)$ is forced to put probability $1$ on that unique successor, and missing triples have forced probability $0$.) Write $\mathcal{N}[\Delta] := (Q, A, q_0, \Delta, F)$.

3. **Invariance decision problem (`All ∪ None`):** Given an NPA $\mathcal{N}$, decide whether either
   $$\bigl(\forall \Delta \text{ consistent with } T,\; \mathrm{val}(\mathcal{N}[\Delta]) = 1\bigr) \quad \text{or} \quad \bigl(\forall \Delta \text{ consistent with } T,\; \mathrm{val}(\mathcal{N}[\Delta]) < 1\bigr).$$
   (Equivalently, $\mathcal{N} \notin \mathbf{All \cup None}$ iff there exist consistent $\Delta_1, \Delta_2$ with $\mathrm{val}(\mathcal{N}[\Delta_1]) = 1$ and $\mathrm{val}(\mathcal{N}[\Delta_2]) < 1$.)

4. **External theorems used:**
   - **Theorem A (`GO10`; Gimbert–Oualhadj, *ICALP 2010*; quoted as Theorem `\ref{thm:value_1}` in `arXiv:1709.03122v1` `defs.tex` L112–114):** The value $1$ problem is undecidable for simple PAs.
   - **Lemma B (`FGHO14`; Fijalkow–Gimbert–Horn–Oualhadj, *MFCS 2014*, LNCS 8635, `DOI:10.1007/978-3-662-44522-8_23`; Lemma `\ref{lem:construction}` in `arXiv:1709.03122v1` `overall_construction.tex` L2–8):** There is an effective construction taking a simple PA $\mathcal{A}$ and outputting an NPA $\mathcal{M}$ such that
     $$\mathrm{val}(\mathcal{A}) = 1 \iff \forall \Delta \text{ consistent with } T_{\mathcal{M}},\, \mathrm{val}(\mathcal{M}[\Delta]) = 1 \iff \exists \Delta \text{ consistent with } T_{\mathcal{M}},\, \mathrm{val}(\mathcal{M}[\Delta]) = 1.$$
   *(Note on $\mathbb{R}$ vs. $\mathbb{Q}$: Lemma B's chain of implications in `arXiv:1709.03122v1` `overall_construction.tex` L33–38 holds over all real stochastic assignments $\mathcal{D}_{\mathbb{R}}(Q_{\mathcal{M}})$. Since $\mathcal{D}_{\mathbb{Q}}(Q_{\mathcal{M}}) \subseteq \mathcal{D}_{\mathbb{R}}(Q_{\mathcal{M}})$ and any nonempty finite support admits a rational consistent assignment such as the uniform distribution, Lemma B holds verbatim whether $\Delta$ ranges over $\mathcal{D}_{\mathbb{R}}$ or over $\mathcal{D}_{\mathbb{Q}}$.)*

*(Remark: Theorem `\ref{thm:main}` of `FGHO14` proves that `All` and `None` are recursively inseparable. That does NOT by itself imply `All ∪ None` is undecidable, because disjoint recursively inseparable sets can have a decidable union. The reduction below establishes undecidability of `All ∪ None` directly by pairing $\mathcal{M}$ with a fixed `Mixed` gadget $\mathcal{D}$.)*

---

## Step 1: A 6-State `Mixed` Gadget NPA $\mathcal{D}$

Define the NPA $\mathcal{D} = (Q_D, A_D, s_0, T_D, F_D)$ with states
$$Q_D := \{s_0, T_1, T_2, \mathrm{rst}, q_{\mathrm{acc}}, q_{\mathrm{rej}}\}, \qquad A_D := \{s, a, b\}, \qquad F_D := \{q_{\mathrm{acc}}\},$$
and total transition support $T_D$ given by:

| State | On $s$ | On $a$ | On $b$ |
| :--- | :--- | :--- | :--- |
| $s_0$ | $\{T_1, T_2\}$ | $\{q_{\mathrm{rej}}\}$ | $\{q_{\mathrm{rej}}\}$ |
| $T_1$ | $\{q_{\mathrm{rej}}\}$ | $\{T_1, \mathrm{rst}\}$ | $\{q_{\mathrm{acc}}\}$ |
| $T_2$ | $\{q_{\mathrm{rej}}\}$ | $\{T_2, \mathrm{rst}\}$ | $\{q_{\mathrm{rej}}\}$ |
| $\mathrm{rst}$ | $\{q_{\mathrm{rej}}\}$ | $\{\mathrm{rst}\}$ | $\{s_0\}$ |
| $q_{\mathrm{acc}}$ | $\{q_{\mathrm{acc}}\}$ | $\{q_{\mathrm{acc}}\}$ | $\{q_{\mathrm{acc}}\}$ |
| $q_{\mathrm{rej}}$ | $\{q_{\mathrm{rej}}\}$ | $\{q_{\mathrm{rej}}\}$ | $\{q_{\mathrm{rej}}\}$ |

*(This is a self-contained, fully totalized variant of the 6-state gadget in `arXiv:1709.03122v1` `defs.tex` L144–184, adapted with an explicit rejecting sink $q_{\mathrm{rej}}$ for completeness.)*

Every consistent probabilistic transition function $\Delta_D$ on $\mathcal{D}$ is uniquely parameterized by three numbers $(r, p, q) \in (0, 1)^3$:
$$r := \Delta_D(s_0, s)(T_1), \quad p := \Delta_D(T_1, a)(T_1), \quad q := \Delta_D(T_2, a)(T_2),$$
with $\Delta_D(s_0, s)(T_2) = 1 - r$, $\Delta_D(T_1, a)(\mathrm{rst}) = 1 - p$, $\Delta_D(T_2, a)(\mathrm{rst}) = 1 - q$, and all other listed transitions having probability $1$.

### Lemma 1 (Exact Threshold Behavior of $\mathcal{D}$)
For every $(r, p, q) \in (0, 1)^3$:
1. If $p > q$, then $\mathrm{val}(\mathcal{D}[\Delta_D]) = 1$.
2. If $p \le q$, then $\mathrm{val}(\mathcal{D}[\Delta_D]) \le r < 1$.

**Proof.**
First, for any integer $n \ge 0$, consider reading $s a^n b$ starting from $s_0$. After $s$, the state is $T_1$ with probability $r$ and $T_2$ with probability $1 - r$. Since $\mathrm{rst}$ loops on $a$, after $a^n$ the distribution is:
- $T_1$ with probability $r p^n$,
- $T_2$ with probability $(1 - r) q^n$,
- $\mathrm{rst}$ with probability $r(1 - p^n) + (1 - r)(1 - q^n) = 1 - r p^n - (1 - r) q^n$.

Reading $b$ then moves $T_1 \to q_{\mathrm{acc}}$, $T_2 \to q_{\mathrm{rej}}$, and $\mathrm{rst} \to s_0$, yielding distribution:
$$\alpha_n \cdot q_{\mathrm{acc}} + \beta_n \cdot q_{\mathrm{rej}} + \gamma_n \cdot s_0,$$
where $\alpha_n := r p^n$, $\beta_n := (1 - r) q^n$, and $\gamma_n := 1 - \alpha_n - \beta_n$. Since $p, q \in (0, 1]$ and $r \in (0, 1)$, we have $\alpha_n > 0$, $\beta_n > 0$, and for $n \ge 1$ (since $p, q < 1$), $\alpha_n + \beta_n < r + (1 - r) = 1$, hence $\gamma_n \in (0, 1)$.

**Part 1 ($p > q$).** Fix any $\varepsilon \in (0, 1)$. For integers $n, m \ge 1$, consider $w_{n,m} := (s a^n b)^m$. Since $q_{\mathrm{acc}}$ and $q_{\mathrm{rej}}$ are absorbing, induction on $m$ gives
$$\Pr_{\mathcal{D}[\Delta_D]}(w_{n,m}) = \alpha_n \sum_{j=0}^{m-1} \gamma_n^j = \frac{\alpha_n}{\alpha_n + \beta_n}\bigl(1 - \gamma_n^m\bigr) = \frac{1 - \gamma_n^m}{1 + \frac{1-r}{r}(q/p)^n}.$$
Because $0 < q/p < 1$, we may choose $n \ge 1$ large enough that $\frac{1}{1 + \frac{1-r}{r}(q/p)^n} \ge 1 - \varepsilon/2$. Fixing this $n$, we have $0 < \gamma_n < 1$, so we may choose $m \ge 1$ large enough that $1 - \gamma_n^m \ge 1 - \varepsilon/2$. Then
$$\Pr_{\mathcal{D}[\Delta_D]}(w_{n,m}) \ge (1 - \varepsilon/2)^2 > 1 - \varepsilon.$$
Since $\varepsilon > 0$ was arbitrary and acceptance probabilities are at most $1$, $\mathrm{val}(\mathcal{D}[\Delta_D]) = 1$.

**Part 2 ($p \le q$).** We prove $\Pr_{\mathcal{D}[\Delta_D]}(w) \le r$ for every $w \in A_D^*$ by strong induction on $|w|$.
- **Base case ($|w| = 0$):** $s_0 \notin F_D$, so $\Pr_{\mathcal{D}[\Delta_D]}(\varepsilon) = 0 \le r$.
- **Inductive step ($|w| \ge 1$):**
  - If $w$ starts with $a$ or $b$, then $s_0$ transitions deterministically to the absorbing rejecting state $q_{\mathrm{rej}}$, so $\Pr_{\mathcal{D}[\Delta_D]}(w) = 0 \le r$.
  - Otherwise $w$ starts with $s$. Write $w = s a^n u$ where $n \ge 0$ and $u \in A_D^*$ is either empty or begins with $s$ or $b$. After $s a^n$, the entire probability mass lies in $\{T_1, T_2, \mathrm{rst}\}$.
    - If $u = \varepsilon$, then since $\{T_1, T_2, \mathrm{rst}\} \cap F_D = \emptyset$, $\Pr_{\mathcal{D}[\Delta_D]}(w) = 0 \le r$.
    - If $u$ starts with $s$, every state in $\{T_1, T_2, \mathrm{rst}\}$ transitions deterministically on $s$ to $q_{\mathrm{rej}}$, so $\Pr_{\mathcal{D}[\Delta_D]}(w) = 0 \le r$.
    - If $u = b w'$ with $|w'| < |w|$, then by the one-block calculation above, the absorbing property of $q_{\mathrm{acc}}$ and $q_{\mathrm{rej}}$, and the induction hypothesis $\Pr_{\mathcal{D}[\Delta_D]}(w') \le r$:
      $$\Pr_{\mathcal{D}[\Delta_D]}(w) = \alpha_n \cdot 1 + \beta_n \cdot 0 + \gamma_n \cdot \Pr_{\mathcal{D}[\Delta_D]}(w') \le \alpha_n + (1 - \alpha_n - \beta_n) r = r + r(1 - r)(p^n - q^n).$$
      Since $r(1 - r) > 0$ and $0 < p \le q$ implies $p^n \le q^n$ for all $n \ge 0$, we obtain $\Pr_{\mathcal{D}[\Delta_D]}(w) \le r$.

Taking the supremum over all $w \in A_D^*$ yields $\mathrm{val}(\mathcal{D}[\Delta_D]) \le r < 1$. $\blacksquare$

*(In particular, the rational choices $\Delta_D^{(1)}$ with $(r, p, q) = (1/2, 2/3, 1/3)$ and $\Delta_D^{(2)}$ with $(r, p, q) = (1/2, 1/3, 2/3)$ satisfy $\mathrm{val}(\mathcal{D}[\Delta_D^{(1)}]) = 1$ and $\mathrm{val}(\mathcal{D}[\Delta_D^{(2)}]) \le 1/2 < 1$.)*

---

## Step 2: Reduction to `All ∪ None`

Given any simple PA $\mathcal{A}$, apply Lemma B to compute the NPA $\mathcal{M} = (Q_M, A_M, q_M, T_M, F_M)$. Taking disjoint unions with $Q_D$, $A_D$, and two fresh selector letters $\alpha, \beta$, construct the NPA $\mathcal{M}' = (Q', A', q_0', T', F')$:
- $Q' := \{q_0'\} \sqcup Q_M \sqcup Q_D$,
- $A' := A_M \sqcup A_D \sqcup \{\alpha, \beta\}$,
- $F' := F_M \sqcup \{q_{\mathrm{acc}}\}$,
- Total transition support $T'$:
  - From $q_0'$: $(q_0', \alpha, q_M)$, $(q_0', \beta, s_0)$, and $(q_0', c, q_{\mathrm{rej}})$ for all $c \in A' \setminus \{\alpha, \beta\}$.
  - From $q \in Q_M$: $(q, c, q')$ for all $(q, c, q') \in T_M$ ($c \in A_M$), and $(q, c, q_{\mathrm{rej}})$ for all $c \in A' \setminus A_M$.
  - From $q \in Q_D$: $(q, c, q')$ for all $(q, c, q') \in T_D$ ($c \in A_D$), and $(q, c, q_{\mathrm{rej}})$ for all $c \in A' \setminus A_D$.

This construction is clearly effective (computable in time linear in $|Q_M| \cdot |A_M|$).

### Lemma 2 (Exact Maximum Value Identity)
The map $\Delta' \mapsto (\Delta'|_{Q_M \times A_M},\, \Delta'|_{Q_D \times A_D})$ is a bijection between transition-probability functions consistent with $T'$ and pairs $(\Delta_M, \Delta_D)$ consistent with $(T_M, T_D)$ (both over $\mathcal{D}_{\mathbb{R}}$ and over $\mathcal{D}_{\mathbb{Q}}$). Moreover, for every such pair $(\Delta_M, \Delta_D)$,
$$\mathrm{val}(\mathcal{M}'[\Delta']) = \max\bigl(\mathrm{val}(\mathcal{M}[\Delta_M]),\; \mathrm{val}(\mathcal{D}[\Delta_D])\bigr).$$

**Proof.**
Every transition of $T'$ not in $T_M \cup T_D$ has support size $1$, so its probability under any consistent $\Delta'$ is forced to be $1$; conversely, any pair $(\Delta_M, \Delta_D)$ extends uniquely to a consistent $\Delta'$. (Since $1 \in \mathbb{Q}$, the bijection holds for both $\mathcal{D}_{\mathbb{R}}$ and $\mathcal{D}_{\mathbb{Q}}$.)

Now compute $\Pr_{\mathcal{M}'[\Delta']}(w)$ for every $w \in (A')^*$:
- $w = \varepsilon$: since $q_0' \notin F'$, $\Pr_{\mathcal{M}'[\Delta']}(\varepsilon) = 0$.
- $w = c u$ with $c \in A' \setminus \{\alpha, \beta\}$: the first step enters the absorbing rejecting sink $q_{\mathrm{rej}} \notin F'$, so $\Pr_{\mathcal{M}'[\Delta']}(w) = 0$.
- $w = \alpha u$: the first step enters $q_M$ deterministically. If $u \in A_M^*$, the run stays inside $Q_M$ and follows $\Delta_M$, so $\Pr_{\mathcal{M}'[\Delta']}(\alpha u) = \Pr_{\mathcal{M}[\Delta_M]}(u)$. (This includes $u = \varepsilon$: if $q_M \in F_M$, both sides equal $1$.) If $u \notin A_M^*$, let $c$ be the first letter of $u$ not in $A_M$; on reading $c$, every state in $Q_M$ moves deterministically to the absorbing sink $q_{\mathrm{rej}}$, so $\Pr_{\mathcal{M}'[\Delta']}(\alpha u) = 0$.
- $w = \beta u$: symmetrically, if $u \in A_D^*$, then $\Pr_{\mathcal{M}'[\Delta']}(\beta u) = \Pr_{\mathcal{D}[\Delta_D]}(u)$; if $u \notin A_D^*$, then $\Pr_{\mathcal{M}'[\Delta']}(\beta u) = 0$.

Since all acceptance probabilities are non-negative, taking the supremum over $w \in (A')^*$ gives
$$\mathrm{val}(\mathcal{M}'[\Delta']) = \max\Bigl(0,\; \sup_{u \in A_M^*} \Pr_{\mathcal{M}[\Delta_M]}(u),\; \sup_{u \in A_D^*} \Pr_{\mathcal{D}[\Delta_D]}(u)\Bigr) = \max\bigl(\mathrm{val}(\mathcal{M}[\Delta_M]),\; \mathrm{val}(\mathcal{D}[\Delta_D])\bigr). \quad \blacksquare$$

### Main Theorem (Undecidability of Question 1)
$\mathcal{M}' \in \mathbf{All \cup None}$ if and only if $\mathrm{val}(\mathcal{A}) = 1$. Consequently, Question 1 of `arXiv:1104.3055v5` is undecidable (for both real and rational transition probabilities).

**Proof.**
- **Suppose $\mathrm{val}(\mathcal{A}) = 1$.** By Lemma B, $\mathrm{val}(\mathcal{M}[\Delta_M]) = 1$ for every $\Delta_M$ consistent with $T_M$. By Lemma 2, for every $\Delta'$ consistent with $T'$,
  $$\mathrm{val}(\mathcal{M}'[\Delta']) = \max\bigl(1,\; \mathrm{val}(\mathcal{D}[\Delta_D])\bigr) = 1.$$
  Thus $\mathcal{M}' \in \mathbf{All} \subseteq \mathbf{All \cup None}$.

- **Suppose $\mathrm{val}(\mathcal{A}) < 1$.** By Lemma B, $\mathrm{val}(\mathcal{M}[\Delta_M]) < 1$ for every $\Delta_M$ consistent with $T_M$. Fix any rational $\Delta_M^0$ consistent with $T_M$ (for instance, for each $(q, c) \in Q_M \times A_M$, let $\Delta_M^0(q, c)$ be the uniform distribution over the nonempty finite set $\{q' : (q, c, q') \in T_M\}$). Using the rational assignments $\Delta_D^{(1)}, \Delta_D^{(2)}$ from Lemma 1, let $\Delta'_1$ and $\Delta'_2$ correspond to $(\Delta_M^0, \Delta_D^{(1)})$ and $(\Delta_M^0, \Delta_D^{(2)})$ respectively via Lemma 2. Then:
  $$\mathrm{val}(\mathcal{M}'[\Delta'_1]) = \max\bigl(\mathrm{val}(\mathcal{M}[\Delta_M^0]),\; 1\bigr) = 1,$$
  $$\mathrm{val}(\mathcal{M}'[\Delta'_2]) = \max\bigl(\mathrm{val}(\mathcal{M}[\Delta_M^0]),\; \mathrm{val}(\mathcal{D}[\Delta_D^{(2)}])\bigr) \le \max\bigl(\mathrm{val}(\mathcal{M}[\Delta_M^0]),\; 1/2\bigr) < 1.$$
  Thus $\mathcal{M}' \notin \mathbf{All}$ and $\mathcal{M}' \notin \mathbf{None}$, so $\mathcal{M}' \notin \mathbf{All \cup None}$.

Therefore any algorithm deciding $\mathbf{All \cup None}$ (over either $\mathcal{D}_{\mathbb{R}}$ or $\mathcal{D}_{\mathbb{Q}}$) would decide the value $1$ problem for simple PAs, contradicting Theorem A. $\blacksquare$

---

## Corollary: Fixed Binary Alphabet $\{0, 1\}$

Given $\mathcal{M}' = (Q', A', q_0', T', F')$ with $|A'| = k \ge 2$, let $L := \lceil \log_2 k \rceil$ and fix an injective encoding $h : A' \to \{0, 1\}^L$. Construct a binary-alphabet NPA $\mathcal{B} = (Q_B, \{0, 1\}, q_0', T_B, F')$ as follows:
- Keep every $q \in Q'$ as a *root* state, with accepting set still $F' \subseteq Q'$.
- Add one fresh non-accepting absorbing rejecting sink $q_{\bot}$ (looping deterministically on $0$ and $1$).
- For each root state $q \in Q'$, add a binary prefix trie of depth $L$ rooted at $q$ containing one fresh non-accepting internal node $v_{q, p}$ for each strict nonempty prefix $p \in \{0, 1\}^{1..L-1}$ that extends to at least one codeword in $h(A')$ (identifying $v_{q, \varepsilon} := q$).
  - For each $p \in \{0, 1\}^{0..L-2}$ and $b \in \{0, 1\}$: if $pb$ extends to a codeword, add the deterministic edge $(v_{q,p}, b, v_{q,pb})$; otherwise add $(v_{q,p}, b, q_{\bot})$.
  - For each $p \in \{0, 1\}^{L-1}$ and $b \in \{0, 1\}$: if $pb = h(c)$ for some (unique) $c \in A'$, add the edges $(v_{q,p}, b, q')$ for all $(q, c, q') \in T'$; otherwise add $(v_{q,p}, b, q_{\bot})$.

Every trie transition except the final codeword bit has support size $1$, so consistent probability assignments $\Delta_B$ on $\mathcal{B}$ are in exact bijection with consistent assignments $\Delta'$ on $\mathcal{M}'$ (over both $\mathcal{D}_{\mathbb{R}}$ and $\mathcal{D}_{\mathbb{Q}}$). Every codeword block $h(c)$ transforms a distribution over $Q'$ identically to letter $c$ under $\Delta'$, while any word $w \in \{0, 1\}^*$ not in $h(A')^*$ either enters $q_{\bot}$ or ends strictly inside a trie (at non-accepting internal nodes), giving acceptance probability $0$. Hence $\mathrm{val}(\mathcal{B}[\Delta_B]) = \mathrm{val}(\mathcal{M}'[\Delta'])$ for every $\Delta'$, so `All ∪ None` remains undecidable even over the fixed alphabet $\{0, 1\}$. $\blacksquare$

---

## Scope & Caveats

- **Dependencies:** Relies on two standard published theorems: Gimbert–Oualhadj (*ICALP 2010*) for undecidability of the value $1$ problem for simple PAs, and Fijalkow–Gimbert–Horn–Oualhadj (*MFCS 2014*, LNCS 8635; `arXiv:1709.03122v1` Lemma `\ref{lem:construction}`) for the reduction from simple PAs to `All`/`None` NPAs.
- **Not established:** Question 2 of `arXiv:1104.3055v5` (Markov monoid witness vs. existential value $1$), and the restricted variant forbidding deterministic transitions (i.e., requiring $|T(q, c)| \ge 2$ for every $(q, c) \in Q \times A$). Note also that the *LICS 2012* VoR (`10.1109/lics.2012.40`) is paywalled and was not inspected directly; the statement is quoted verbatim from `arXiv:1104.3055v5`.
- **Verification:** Pure stdlib zero-float `Fraction` checks in [`verify.py`](verify.py) confirm the verbatim quotes from `1104.3055.src` and `1709.03122.src`, Lemma 1 (exact induction, exhaustive words up to length 8, and rational witness convergence for $p > q$ vs. bound $\le r$ for $p \le q$), Lemma 2 (exact `max` identity on 4 concrete test NPAs $\mathcal{M}$ covering `val=1` / `val<1` and `q_M ∈ F_M` / `q_M ∉ F_M`), and the binary-alphabet trie encoding. Not externally peer-reviewed or Lean-formalized.
