# Disproof of Question 2 of Fijalkow–Gimbert–Oualhadj (`arXiv:1104.3055v5`)

**Answer: NO.** The Markov monoid $\mathcal{M}$ of a probabilistic automaton whose transition probabilities are unspecified (only positivity is specified) does **not** in general contain a value-$1$ witness whenever the automaton has value $1$ for some choice of transition probabilities matching that positivity pattern.

Specifically, the paper's own 5-state, 2-letter example automaton $\mathcal{A}_0$ from `fig1.pdf` (Fig. `\ref{fig:x}` of `arXiv:1104.3055v5`, *LICS 2012*) is a direct counterexample:
- its Markov monoid $\mathcal{M}(\mathcal{A}_0)$ has size $19$ and contains **no** value-$1$ witness (proved conceptually by a 3-line graph-involution symmetry lemma and verified by exhaustive closure enumeration);
- yet for every choice of $(r, p, q) \in (0, 1)^3$ with $p > q$ matching the exact transition support of $\mathcal{A}_0$ — in particular the rational assignment $r = \frac{1}{2}$, $p = \frac{2}{3}$, $q = \frac{1}{3}$ (i.e., $x = \frac{2}{3}$ in Fig. `\ref{fig:x}`) — we have $\mathrm{val}(\mathcal{A}_0[\Delta]) = 1$.

The forward implication $(\Rightarrow)$ holds universally (by consistency of $\mathcal{M}$), so the equivalence fails specifically in the $(\Leftarrow)$ direction.

---

## 1. Verbatim Problem Statement & Definitions (`arXiv:1104.3055v5`)

From `main.tex` (`\section*{Conclusion}`, L134–148):
> *"A natural question is ``what does the Markov monoid say about a probabilistic automaton (leaktight or not)?''. Since the Markov monoid is independent of the actual values of transition probabilities (only positivity matters), this suggests the two following questions. Given a probabilistic automaton whose transition probabilities are unspecified (only positivity is specified),*
> *1. is it decidable whether the answer to the value $1$ problem is the same for any choice of transition probabilities?*
> *2. does the Markov monoid contain a value $1$ witness if and only if the automaton has value $1$ for some choice of transition probabilities?*
> *The first question, suggested by a referee of the present paper, is open, while the answer to the second question seems to be negative."*

Definitions from `2-decision.tex` (L55–137, L187–197):
- A **limit-word** is a Boolean matrix $\alpha : Q^2 \to \{0, 1\}$ with no dead-ends: $\forall s \in Q,\; \exists t \in Q,\; \alpha(s, t) = 1$.
- The **identity** limit-word is $\mathbf{1}(s, t) = 1 \iff s = t$.
- Each letter $a \in A$ induces $\widehat{a}(s, t) = 1 \iff M_a(s, t) > 0$.
- **Concatenation** is Boolean matrix multiplication: $(\alpha \cdot \beta)(s, t) = 1 \iff \exists q \in Q,\; \alpha(s, q) = 1 \land \beta(q, t) = 1$.
- For an **idempotent** limit-word ($\alpha \cdot \alpha = \alpha$), a state $s \in Q$ is **$\alpha$-recurrent** if $\forall t \in Q,\; (\alpha(s, t) = 1 \implies \alpha(t, s) = 1)$. The **iteration** $\alpha^\sharp$ is defined by
  $$\alpha^\sharp(s, t) = 1 \iff \alpha(s, t) = 1 \text{ and } t \text{ is } \alpha\text{-recurrent}.$$
- The **Markov monoid** $\mathcal{M}$ is the smallest set of limit-words containing $\{\widehat{a} \mid a \in A\} \cup \{\mathbf{1}\}$ and closed under concatenation and iteration of idempotents.
- A **value-$1$ witness** is a limit-word $\alpha \in \mathcal{M}$ such that $\forall s \in Q,\; (\alpha(i, s) = 1 \implies s \in F)$.

---

## 2. Automorphism Invariance of the Markov Monoid

**Lemma 1 (Equivariance).** *Let $\sigma : Q \to Q$ be a bijection. For any $\alpha : Q^2 \to \{0, 1\}$, define $(\sigma \cdot \alpha)(s, t) := \alpha(\sigma(s), \sigma(t))$. Then:*
1. *$\sigma \cdot \mathbf{1} = \mathbf{1}$.*
2. *$\sigma \cdot (\alpha \cdot \beta) = (\sigma \cdot \alpha) \cdot (\sigma \cdot \beta)$ for all $\alpha, \beta$.*
3. *If $\alpha$ is idempotent, then $\sigma \cdot \alpha$ is idempotent, a state $s$ is $(\sigma \cdot \alpha)$-recurrent iff $\sigma(s)$ is $\alpha$-recurrent, and $\sigma \cdot (\alpha^\sharp) = (\sigma \cdot \alpha)^\sharp$.*
4. *If $\sigma \cdot \widehat{a} = \widehat{a}$ for every $a \in A$, then $\sigma \cdot \alpha = \alpha$ for every $\alpha \in \mathcal{M}$.*

*Proof.*
1. Since $\sigma$ is a bijection, $\sigma(s) = \sigma(t) \iff s = t$, so $(\sigma \cdot \mathbf{1})(s, t) = \mathbf{1}(s, t)$.
2. For all $s, t \in Q$:
   $$(\sigma \cdot (\alpha \cdot \beta))(s, t) = 1 \iff \exists q \in Q,\; \alpha(\sigma(s), q) = \beta(q, \sigma(t)) = 1.$$
   Substituting $q = \sigma(q')$ (using bijectivity of $\sigma$) yields $\exists q' \in Q,\; (\sigma \cdot \alpha)(s, q') = (\sigma \cdot \beta)(q', t) = 1$, i.e., $((\sigma \cdot \alpha) \cdot (\sigma \cdot \beta))(s, t) = 1$.
3. By (2), $(\sigma \cdot \alpha) \cdot (\sigma \cdot \alpha) = \sigma \cdot (\alpha \cdot \alpha) = \sigma \cdot \alpha$, so $\sigma \cdot \alpha$ is idempotent. For any $s \in Q$,
   $$\forall t \in Q,\; \bigl((\sigma \cdot \alpha)(s, t) = 1 \implies (\sigma \cdot \alpha)(t, s) = 1\bigr) \iff \forall t' \in Q,\; \bigl(\alpha(\sigma(s), t') = 1 \implies \alpha(t', \sigma(s)) = 1\bigr)$$
   via $t' = \sigma(t)$. Hence $s$ is $(\sigma \cdot \alpha)$-recurrent iff $\sigma(s)$ is $\alpha$-recurrent. Therefore, for all $s, t \in Q$,
   $$(\sigma \cdot \alpha^\sharp)(s, t) = 1 \iff \alpha(\sigma(s), \sigma(t)) = 1 \land \sigma(t) \text{ is } \alpha\text{-recurrent} \iff (\sigma \cdot \alpha)(s, t) = 1 \land t \text{ is } (\sigma \cdot \alpha)\text{-recurrent} \iff (\sigma \cdot \alpha)^\sharp(s, t) = 1.$$
4. Let $\mathcal{S} = \{\alpha \in \mathcal{M} \mid \sigma \cdot \alpha = \alpha\}$. By (1) and the hypothesis, $\mathbf{1} \in \mathcal{S}$ and $\widehat{a} \in \mathcal{S}$ for all $a \in A$. By (2), $\mathcal{S}$ is closed under concatenation; by (3), if $\alpha \in \mathcal{S}$ is idempotent, then $\sigma \cdot (\alpha^\sharp) = (\sigma \cdot \alpha)^\sharp = \alpha^\sharp$, so $\alpha^\sharp \in \mathcal{S}$. By minimality of $\mathcal{M}$, $\mathcal{S} = \mathcal{M}$. $\square$

---

## 3. Counterexample Automaton $\mathcal{A}_0$ (`fig1.pdf` of `arXiv:1104.3055v5`)

Define the probabilistic automaton structure $\mathcal{A}_0 = (Q, A, i, F, \mathrm{supp})$ (matching `fig1.pdf`, Fig. `\ref{fig:x}` of `arXiv:1104.3055v5`):
- States: $Q = \{0, L, R, \top, \bot\}$, initial state $i = 0$, accepting states $F = \{\top\}$.
- Alphabet: $A = \{a, b\}$.
- Positivity matrices $\widehat{a}, \widehat{b}$:
  - $\widehat{a}$: $0 \mapsto \{0\}$, $L \mapsto \{L, 0\}$, $R \mapsto \{R, 0\}$, $\top \mapsto \{\top\}$, $\bot \mapsto \{\bot\}$.
  - $\widehat{b}$: $0 \mapsto \{L, R\}$, $L \mapsto \{\top\}$, $R \mapsto \{\bot\}$, $\top \mapsto \{\top\}$, $\bot \mapsto \{\bot\}$.

### Lemma 2 ($\mathcal{M}(\mathcal{A}_0)$ contains no value-$1$ witness)

Let $\sigma : Q \to Q$ be the involution $\sigma(0) = 0$, $\sigma(L) = R$, $\sigma(R) = L$, $\sigma(\top) = \bot$, $\sigma(\bot) = \top$. Direct inspection verifies $\sigma \cdot \widehat{a} = \widehat{a}$ and $\sigma \cdot \widehat{b} = \widehat{b}$:
- For $\widehat{a}$: $\sigma(0) = 0 \mapsto \{0\} = \sigma(\{0\})$; $\sigma(L) = R \mapsto \{R, 0\} = \sigma(\{L, 0\})$; $\sigma(R) = L \mapsto \{L, 0\} = \sigma(\{R, 0\})$; $\sigma(\top) = \bot \mapsto \{\bot\} = \sigma(\{\top\})$; $\sigma(\bot) = \top \mapsto \{\top\} = \sigma(\{\bot\})$.
- For $\widehat{b}$: $\sigma(0) = 0 \mapsto \{L, R\} = \sigma(\{L, R\})$; $\sigma(L) = R \mapsto \{\bot\} = \sigma(\{\top\})$; $\sigma(R) = L \mapsto \{\top\} = \sigma(\{\bot\})$; $\sigma(\top) = \bot \mapsto \{\bot\} = \sigma(\{\top\})$; $\sigma(\bot) = \top \mapsto \{\top\} = \sigma(\{\bot\})$.

By Lemma 1(4), every $\alpha \in \mathcal{M}(\mathcal{A}_0)$ satisfies $\alpha(0, \top) = \alpha(\sigma(0), \sigma(\top)) = \alpha(0, \bot)$.
Suppose for contradiction that some $\alpha \in \mathcal{M}(\mathcal{A}_0)$ is a value-$1$ witness: $\forall s \in Q,\; (\alpha(0, s) = 1 \implies s = \top)$. Because $\alpha$ is a limit-word, there exists $t \in Q$ with $\alpha(0, t) = 1$. The witness condition forces $t = \top$, so $\alpha(0, \top) = 1$. By $\sigma$-invariance, $\alpha(0, \bot) = 1$, contradicting $\bot \notin F = \{\top\}$. Hence $\mathcal{M}(\mathcal{A}_0)$ contains **no** value-$1$ witness. $\square$

*(In fact, exhaustive closure yields $|\mathcal{M}(\mathcal{A}_0)| = 19$, with all $19$ matrices $\sigma$-invariant and $0$ value-$1$ witnesses; verified by `verify.py`.)*

### Lemma 3 ($\mathrm{val}(\mathcal{A}_0[\Delta]) = 1$ for positive probabilities matching $\mathrm{supp}$)

For any $(r, p, q) \in (0, 1)^3$, define stochastic matrices $(M_a, M_b)$ with exact support $(\widehat{a}, \widehat{b})$:
- $M_a$: $0 \to 0\;(1)$, $L \to L\;(p),\; 0\;(1-p)$, $R \to R\;(q),\; 0\;(1-q)$, $\top \to \top\;(1)$, $\bot \to \bot\;(1)$.
- $M_b$: $0 \to L\;(r),\; R\;(1-r)$, $L \to \top\;(1)$, $R \to \bot\;(1)$, $\top \to \top\;(1)$, $\bot \to \bot\;(1)$.

All specified positive transitions lie in $(0, 1]$ (with $1$ forced on singleton-support rows, matching `fig1.pdf` exactly when $r = \frac{1}{2}$, $p = x$, $q = 1 - x$). Every row sums to $1$.

Fix integers $n \ge 1$ and $N \ge 1$, and set $p_n := r p^n > 0$, $q_n := (1 - r) q^n > 0$, and $d_n := 1 - p_n - q_n$. Since $p, q \in (0, 1)$, we have $0 < p_n + q_n < r + (1 - r) = 1$, so $d_n \in (0, 1)$.

Let $u_n := b a^n$. Direct matrix multiplication gives the transitions of $u_n$:
- $u_n(0, L) = r p^n = p_n$, $u_n(0, R) = (1 - r) q^n = q_n$, $u_n(0, 0) = r(1 - p^n) + (1 - r)(1 - q^n) = d_n$, $u_n(0, \top) = u_n(0, \bot) = 0$.
- $u_n(L, \top) = 1$, $u_n(R, \bot) = 1$, $u_n(\top, \top) = 1$, $u_n(\bot, \bot) = 1$.

(We verify $M_a^n(L, L) = p^n, M_a^n(L, 0) = 1 - p^n$ by trivial induction on $n \ge 1$: for $n=1$ by definition, and for $n \to n+1$, $M_a^{n+1}(L, L) = p^n \cdot p = p^{n+1}$ and $M_a^{n+1}(L, 0) = p^n(1-p) + (1-p^n)\cdot 1 = 1 - p^{n+1}$; analogously for $R$ with $q$.)

Now we prove by induction on $N \ge 1$ that the row $u_n^N(0, \cdot)$ equals:
$$u_n^N(0, 0) = d_n^N, \quad u_n^N(0, L) = d_n^{N-1} p_n, \quad u_n^N(0, R) = d_n^{N-1} q_n,$$
$$u_n^N(0, \top) = \sum_{k=1}^{N-1} d_n^{k-1} p_n, \quad u_n^N(0, \bot) = \sum_{k=1}^{N-1} d_n^{k-1} q_n.$$
- *Base case ($N = 1$):* matches the transitions of $u_n$ from $0$ above (empty sums $= 0$).
- *Inductive step ($N \to N + 1$):* multiplying $u_n^N(0, \cdot)$ on the right by $u_n$ gives:
  - $u_n^{N+1}(0, 0) = d_n^N \cdot d_n = d_n^{N+1}$,
  - $u_n^{N+1}(0, L) = d_n^N \cdot p_n$,
  - $u_n^{N+1}(0, R) = d_n^N \cdot q_n$,
  - $u_n^{N+1}(0, \top) = u_n^N(0, \top) \cdot 1 + u_n^N(0, L) \cdot 1 = \sum_{k=1}^{N-1} d_n^{k-1} p_n + d_n^{N-1} p_n = \sum_{k=1}^{N} d_n^{k-1} p_n$,
  - $u_n^{N+1}(0, \bot) = u_n^N(0, \bot) \cdot 1 + u_n^N(0, R) \cdot 1 = \sum_{k=1}^{N} d_n^{k-1} q_n$.

Appending one final letter $b$ (which maps $L \to \top$, $\top \to \top$, and $0, R, \bot$ to non-accepting states), the acceptance probability of $w_{n, N} := (b a^n)^N b$ is
$$\mathbb{P}_{\mathcal{A}_0[\Delta]}(w_{n, N}) = u_n^N(0, \top) + u_n^N(0, L) = \sum_{k=1}^{N} d_n^{k-1} p_n = \frac{p_n}{p_n + q_n}(1 - d_n^N) = \frac{1}{1 + \frac{1-r}{r}(q/p)^n}(1 - d_n^N).$$

Now specialize to the rational assignment $\Delta_0 = (\frac{1}{2}, \frac{2}{3}, \frac{1}{3})$ (equivalently Fig. `\ref{fig:x}` with $x = \frac{2}{3}$). Then $\frac{1-r}{r} = 1$ and $q/p = \frac{1}{2}$, so for every $\varepsilon \in (0, 1)$:
1. Choose $n \ge 1$ such that $2^{-n} \le \varepsilon/2$. Then $\frac{1}{1 + 2^{-n}} \ge 1 - 2^{-n} \ge 1 - \varepsilon/2$.
2. For this $n$, $\alpha_n := p_n + q_n \in (0, 1)$, so $d_n = 1 - \alpha_n \in (0, 1)$. Choose $N \ge 1$ such that $N \alpha_n \ge 2/\varepsilon$ (e.g., $N = \lceil 2/(\varepsilon \alpha_n) \rceil$). By Bernoulli's inequality, $(1 + \alpha_n)^N \ge 1 + N \alpha_n$, and since $1 - \alpha_n \le \frac{1}{1 + \alpha_n}$, we get
   $$d_n^N = (1 - \alpha_n)^N \le \frac{1}{(1 + \alpha_n)^N} \le \frac{1}{1 + N \alpha_n} < \frac{\varepsilon}{2}.$$
Hence
$$\mathbb{P}_{\mathcal{A}_0[\Delta_0]}(w_{n, N}) > \Bigl(1 - \frac{\varepsilon}{2}\Bigr)^2 = 1 - \varepsilon + \frac{\varepsilon^2}{4} > 1 - \varepsilon.$$
Since $\varepsilon \in (0, 1)$ was arbitrary and $\mathbb{P}_{\mathcal{A}_0[\Delta_0]}(w) \le 1$ for all $w$, we obtain $\mathrm{val}(\mathcal{A}_0[\Delta_0]) = 1$. (The identical argument shows $\mathrm{val}(\mathcal{A}_0[\Delta]) = 1$ for every $(r, p, q) \in (0, 1)^3$ with $p > q$.) $\square$

---

## 4. Main Result & Remark on the Forward Direction

**Theorem (Refutation of Question 2).** *There exists a probabilistic automaton structure $\mathcal{A}_0$ (5 states, 2 letters, matching `fig1.pdf` of `arXiv:1104.3055v5`) such that:*
1. *there exists a rational probability assignment $\Delta_0$ with the exact positivity pattern of $\mathcal{A}_0$ satisfying $\mathrm{val}(\mathcal{A}_0[\Delta_0]) = 1$ (Lemma 3); and*
2. *the Markov monoid $\mathcal{M}(\mathcal{A}_0)$ contains no value-$1$ witness (Lemma 2).*

*Consequently, the biconditional in Question 2 is **FALSE** (even if "some choice" is restricted to rational probabilities, or to the single-parameter family $x \in (0, 1)$ of Fig. `\ref{fig:x}`).*

**Remark (Forward direction holds universally).** By consistency of the Markov monoid (`def:consistency` / soundness lemma in `arXiv:1104.3055v5` `2-decision.tex`), if $\mathcal{M}(\mathcal{A})$ contains a value-$1$ witness $\alpha$, then for **every** probability assignment $\Delta$ matching the positivity pattern of $\mathcal{A}$ there exists a sequence $(u_n)_{n \in \mathbb{N}}$ of words such that $\lim_n u_n(i, t)$ exists for all $t \in Q$ and $\lim_n u_n(i, t) > 0 \iff \alpha(i, t) = 1$. Since $\alpha(i, s) = 0$ for all $s \notin F$, we have $\lim_n \sum_{s \notin F} u_n(i, s) = 0$, hence $\lim_n \mathbb{P}_{\mathcal{A}[\Delta]}(u_n) = 1$, so $\mathrm{val}(\mathcal{A}[\Delta]) = 1$ (for *all* $\Delta$, hence in particular for *some* $\Delta$). Therefore Question 2 fails specifically in the $(\Leftarrow)$ direction.

---

## 5. Scope, Transparency & Prior Context

- This disproves **Question 2** of `arXiv:1104.3055v5` (`main.tex` L143–144) — note the authors themselves remarked that it *"seems to be negative"* (`main.tex` L147–148), and in the journal version (`arXiv:1504.04136v3`, *LMCS* 2015) dropped both questions from `\section*{Conclusion}` while asserting without proof that *"one can show that the Markov monoid of the automaton represented in figure~\ref{fig:x} is not complete"*. Here we supply the complete, self-contained proof (including the explicit automorphism-invariance lemma and exact witness-absence verification) settling Q2 definitively.
- Question 1 is addressed separately in `targets/fijalkow-1104.3055-leaktight-prob-invar/`.
- This counterexample allows deterministic singleton-support transitions (e.g., $M_b(L, \top) = 1$), as permitted in `arXiv:1104.3055v5` (and present in Fig. `\ref{fig:x}` itself); it does not address a hypothetical restricted variant forbidding deterministic transitions ($|\mathrm{supp}(q, c)| \ge 2$ for every $(q, c)$).
- Not externally peer-reviewed; not formalized in Lean 4.
