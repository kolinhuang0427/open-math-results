# Non-Presburger Reachability Sets for $\mathbb{Z}\text{-}\mathrm{CFCG}_{\mathrm{R}}$ with Transfer Operations

**Target:** D. Chistikov, C. Haase, and S. Halfon, *"Context-Free Commutative Grammars with Integer Counters and Resets"*, `arXiv:1511.04893v2` [cs.FL] (June 24, 2016) / *Theoretical Computer Science* **735**:147–161 (July 2018), `doi:10.1016/j.tcs.2016.06.017`, Section 5 *"Conclusion"* (`conclusion.tex` ll. 28–31; author PDF `chh-18.pdf`, p. 29):
> *"As for future work, it would be interesting to investigate whether $\mathbb{Z}\text{-}\mathrm{CFCG}_{\mathrm{R}}$ can be extended with transfer operations while retaining definability of their reachability sets in Presburger arithmetic."*

We answer this question in the **negative**: there is an explicit 4-nonterminal, 5-counter, 5-rule grammar $\mathcal{G}$ using only elementary single-counter transfers $c_j \leftarrow c_j + c_i;\; c_i \leftarrow 0$ ($i \neq j$), no resets, and only $\{0, 1\}$-valued counter increments, whose reachability set $\mathit{reach}(\mathcal{G}, \vec{0})$ is **not** definable in Presburger arithmetic (equivalently, its slice $\mathcal{S} = \{(n, y) \in \mathbb{N}^2 : (0, 1, 0, n, y) \in \mathit{reach}(\mathcal{G}, \vec{0})\}$ is non-semilinear, satisfying $0 \le y \le 2^{n+1} - 2$ with exact attainment $y = 2^{n+1} - 2$ for every $n \ge 1$).

Intuitively, the branching rule $A \to B + B$ (absent in $\mathbb{Z}\text{-}\mathrm{VASS}$, whose transfer extension stays semilinear by Blondin–Haase–Mazowiecki 2018 / LMCS 2021) supplies exponential doubling, while the 2-counter transfer cycle $x_p \leftrightarrow x_q$ (absent in $\mathbb{Z}\text{-}\mathrm{CFCG}_{\mathrm{R}}$, which stays semilinear by Chistikov–Haase–Halfon) simulates a 1-bit control state enforcing strict phase alternation between $A \to B + B$ and $B \to A$.

---

## Definitions (from `1511.04893v2` §2.2, §2.4 / `chh-18.pdf` pp. 4–5, 8–9)

For a finite set of counters $C$ and distinct $i, j \in C$, the **single-counter transfer** $\mathrm{xfer}(i \to j) : \mathbb{Z}^C \to \mathbb{Z}^C$ maps $\vec{u} \mapsto \vec{u}'$ where
$$\vec{u}'(j) := \vec{u}(j) + \vec{u}(i), \qquad \vec{u}'(i) := 0, \qquad \vec{u}'(c) := \vec{u}(c) \;\text{ for all } c \in C \setminus \{i, j\}.$$
(Let $\mathrm{id}$ denote the identity map on $\mathbb{Z}^C$.)

A **context-free commutative grammar with integer counters and single-counter transfers** ($\mathbb{Z}\text{-}\mathrm{CFCG}_{\mathrm{T}}$, a subclass of $\mathbb{Z}\text{-}\mathrm{CFCG}_{\mathrm{R}}$ extended with transfer operations) is a quadruple $\mathcal{G} = (N, C, P, S)$ where $N$ is a finite set of non-terminals, $C$ is a finite set of counters, $S \in N$ is the axiom, and $P$ is a finite set of rules $p = (a_p, f_p, \vec{z}_p, w_p)$ with $a_p \in N$, $f_p \in \{\mathrm{id}\} \cup \{\mathrm{xfer}(i \to j) : i, j \in C,\; i \neq j\}$, $\vec{z}_p \in \mathbb{Z}^C$, and $w_p \in N^\odot$ (the free commutative monoid over $N$, i.e., multisets over $N$, written additively).

Configurations are $N^\odot \times \mathbb{Z}^C$. We write $(s, \vec{u}) \xrightarrow{p}_{\mathcal{G}} (t, \vec{v})$ if there exists $w \in N^\odot$ such that $s = w + a_p$, $t = w + w_p$, and $\vec{v} = f_p(\vec{u}) + \vec{z}_p$. Writing $\to^*_{\mathcal{G}}$ for the reflexive-transitive closure of $\to_{\mathcal{G}}$, the reachability set from $\vec{u} \in \mathbb{Z}^C$ is
$$\mathit{reach}(\mathcal{G}, \vec{u}) := \bigl\{\vec{v} \in \mathbb{Z}^C : (S, \vec{u}) \to^*_{\mathcal{G}} (t, \vec{v}) \text{ for some } t \in N^\odot\bigr\}.$$

Following `1511.04893v2` §2.2 (`prelim_new.tex` ll. 88–101), a set $M \subseteq \mathbb{Z}^d$ is **Presburger-definable** (PA-definable) iff there exists a first-order formula $\Phi(x_1, y_1, \dots, x_d, y_d)$ over $\langle \mathbb{N}, 0, 1, +, \ge \rangle$ such that
$$M = \bigl\{(x_1 - y_1, \dots, x_d - y_d) : (\vec{x}, \vec{y}) \in \mathbb{N}^{2d} \text{ and } \Phi(\vec{x}, \vec{y}) \text{ holds}\bigr\}.$$
By Ginsburg–Spanier (1966), a subset of $\mathbb{N}^k$ is PA-definable iff it is **semilinear**, i.e., a finite union of linear sets $\mathbf{u} + \{\sum_{\beta=1}^\ell t_\beta \mathbf{p}_\beta : t_\beta \in \mathbb{N}\}$ with $\mathbf{u}, \mathbf{p}_\beta \in \mathbb{N}^k$.

---

## Construction

Set $N := \{S, A, B, T\}$ (with axiom $S$), $C := \{x_p, x_q, b, n, y\}$ (ordered as $(x_p, x_q, b, n, y)$ when writing vectors in $\mathbb{Z}^5$), and define $P := \{r_0, r_1, r_2, r_{pq}, r_{qp}\}$:

| Rule | Consumes $a_p$ | Transfer $f_p$ | Increment $\vec{z}_p$ | Produces $w_p$ |
|---|---|---|---|---|
| $r_0$ | $S$ | $\mathrm{id}$ | $(1, 0, 0, 0, 0)$ | $A + T$ |
| $r_1$ | $A$ | $\mathrm{xfer}(x_q \to b)$ | $(0, 0, 0, 0, 0)$ | $B + B$ |
| $r_2$ | $B$ | $\mathrm{xfer}(x_p \to b)$ | $(0, 0, 0, 0, 1)$ | $A$ |
| $r_{pq}$ | $T$ | $\mathrm{xfer}(x_p \to x_q)$ | $(0, 0, 0, 1, 0)$ | $T$ |
| $r_{qp}$ | $T$ | $\mathrm{xfer}(x_q \to x_p)$ | $(0, 0, 0, 0, 0)$ | $T$ |

Every rule uses at most one elementary single-counter transfer between two distinct counters, zero resets, and non-negative increments in $\{0, 1\}^5$.

---

## Theorem 1

For the grammar $\mathcal{G}$ above, let
$$\mathcal{S} := \bigl\{(n, y) \in \mathbb{N}^2 : (0, 1, 0, n, y) \in \mathit{reach}(\mathcal{G}, \vec{0})\bigr\}.$$
Then:
1. Every reachable configuration $(t, \vec{v})$ from $(S, \vec{0})$ satisfies $\vec{v} \in \mathbb{N}^5$ (no counter ever becomes negative).
2. Every $(n, y) \in \mathcal{S}$ satisfies $n \ge 1$ and $0 \le y \le 2^{n+1} - 2$.
3. For **every** integer $n \ge 1$, $(n, 2^{n+1} - 2) \in \mathcal{S}$.
4. $\mathcal{S}$ is not semilinear, and $\mathit{reach}(\mathcal{G}, \vec{0}) \subseteq \mathbb{Z}^5$ is **not** definable in Presburger arithmetic.

### Proof

**Part 1 (Non-negativity and initial step).** Initially $(t, \vec{v}) = (S, (0, 0, 0, 0, 0))$, so $\vec{v} \in \mathbb{N}^5$. Every rule $p \in P$ maps $\mathbb{N}^5 \to \mathbb{N}^5$ because $\mathrm{id}$ and $\mathrm{xfer}(i \to j)$ preserve non-negativity and $\vec{z}_p \in \{0, 1\}^5 \subseteq \mathbb{N}^5$. Thus every reachable vector lies in $\mathbb{N}^5$.

For any run $\varrho : (S, \vec{0}) = c_0 \xrightarrow{p_1} c_1 \xrightarrow{p_2} \cdots \xrightarrow{p_L} c_L = (t, \vec{v})$:
- If $L = 0$, then $\vec{v} = (0, 0, 0, 0, 0)$, so $(x_p, x_q, b) \neq (0, 1, 0)$.
- If $L \ge 1$, the only rule enabled at $c_0 = (S, \vec{0})$ is $p_1 = r_0$, because $S$ is the sole non-terminal present and $r_1, r_2, r_{pq}, r_{qp}$ require $A, B, T$, respectively. Hence $c_1 = (A + T, (1, 0, 0, 0, 0))$. Because $S$ does not occur in $w_p$ for any $p \in P$, every subsequent step $p_2, \dots, p_L$ belongs to $\{r_1, r_2, r_{pq}, r_{qp}\}$.

**Lemma 1 (3-state phase discipline).** Define three triples in $\mathbb{N}^3$:
$$\mathbf{P} := (1, 0, 0), \qquad \mathbf{Q} := (0, 1, 0), \qquad \mathbf{\bot} := (0, 0, 1).$$
For every rule $p \in \{r_1, r_2, r_{pq}, r_{qp}\}$, the induced action on $(x_p, x_q, b)$ preserves $\{\mathbf{P}, \mathbf{Q}, \mathbf{\bot}\}$ and acts as follows:
- $r_1 : (x_p, x_q, b) \mapsto (x_p, 0, b + x_q)$ sends $\mathbf{P} \mapsto \mathbf{P}$, $\mathbf{Q} \mapsto \mathbf{\bot}$, $\mathbf{\bot} \mapsto \mathbf{\bot}$.
- $r_2 : (x_p, x_q, b) \mapsto (0, x_q, b + x_p)$ sends $\mathbf{P} \mapsto \mathbf{\bot}$, $\mathbf{Q} \mapsto \mathbf{Q}$, $\mathbf{\bot} \mapsto \mathbf{\bot}$.
- $r_{pq} : (x_p, x_q, b) \mapsto (0, x_p + x_q, b)$ sends $\mathbf{P} \mapsto \mathbf{Q}$, $\mathbf{Q} \mapsto \mathbf{Q}$, $\mathbf{\bot} \mapsto \mathbf{\bot}$.
- $r_{qp} : (x_p, x_q, b) \mapsto (x_p + x_q, 0, b)$ sends $\mathbf{P} \mapsto \mathbf{P}$, $\mathbf{Q} \mapsto \mathbf{P}$, $\mathbf{\bot} \mapsto \mathbf{\bot}$.

In particular, $\mathbf{\bot}$ is absorbing. Therefore, if a run ends with $(x_p, x_q, b) = \mathbf{Q} = (0, 1, 0)$, then $L \ge 1$, $p_1 = r_0$, and for **every** $s \in \{1, \dots, L\}$, the triple $(x_p, x_q, b)$ of $c_s$ belongs to $\{\mathbf{P}, \mathbf{Q}\}$ (never $\mathbf{\bot}$). Consequently, every $r_1$-step transitions $\mathbf{P} \to \mathbf{P}$, and every $r_2$-step transitions $\mathbf{Q} \to \mathbf{Q}$.

**Part 2 (Upper bound).** Let $c_0 \xrightarrow{p_1} \cdots \xrightarrow{p_L} c_L$ be any run ending with $(x_p, x_q, b) = \mathbf{Q}$ and counter values $(0, 1, 0, n, y)$. By Lemma 1, $L \ge 1$, $p_1 = r_0$, and every $c_s$ ($1 \le s \le L$) has phase $q_s := (x_p, x_q, b) \in \{\mathbf{P}, \mathbf{Q}\}$. Let $a_s := |t_s|_A \in \mathbb{N}$ and $b_s := |t_s|_B \in \mathbb{N}$ be the multiplicities of $A$ and $B$ in $c_s$, and let $n_s, y_s \in \mathbb{N}$ be the values of counters $n, y$ in $c_s$.

We prove by induction on $s \in \{1, \dots, L\}$ that:
- If $q_s = \mathbf{P}$, then
  $$2 a_s + b_s \le 2^{n_s + 1} \qquad \text{and} \qquad y_s \le 2^{n_s + 1} - 2.$$
- If $q_s = \mathbf{Q}$, then
  $$n_s \ge 1, \qquad a_s + b_s \le 2^{n_s}, \qquad \text{and} \qquad y_s + b_s \le 2^{n_s + 1} - 2.$$

*Base case ($s = 1$):* $c_1 = (A + T, (1, 0, 0, 0, 0))$, so $q_1 = \mathbf{P}$, $a_1 = 1$, $b_1 = 0$, $n_1 = 0$, $y_1 = 0$. We have $2(1) + 0 = 2 \le 2^1$ and $0 \le 2^1 - 2 = 0$.

*Inductive step ($s \to s + 1$, with $p_{s+1} \in \{r_1, r_2, r_{pq}, r_{qp}\}$ and $q_s, q_{s+1} \in \{\mathbf{P}, \mathbf{Q}\}$):*
- **$p_{s+1} = r_1$:** By Lemma 1, $q_s = q_{s+1} = \mathbf{P}$. Here $a_{s+1} = a_s - 1$, $b_{s+1} = b_s + 2$, $n_{s+1} = n_s$, $y_{s+1} = y_s$. Thus $2a_{s+1} + b_{s+1} = 2a_s + b_s \le 2^{n_{s+1}+1}$ and $y_{s+1} = y_s \le 2^{n_{s+1}+1} - 2$.
- **$p_{s+1} = r_2$:** By Lemma 1, $q_s = q_{s+1} = \mathbf{Q}$. Here $a_{s+1} = a_s + 1$, $b_{s+1} = b_s - 1$, $n_{s+1} = n_s$, $y_{s+1} = y_s + 1$. Thus $n_{s+1} = n_s \ge 1$, $a_{s+1} + b_{s+1} = a_s + b_s \le 2^{n_{s+1}}$, and $y_{s+1} + b_{s+1} = y_s + b_s \le 2^{n_{s+1}+1} - 2$.
- **$p_{s+1} = r_{pq}$:** By Lemma 1, $q_{s+1} = \mathbf{Q}$. Here $a_{s+1} = a_s$, $b_{s+1} = b_s$, $n_{s+1} = n_s + 1 \ge 1$, $y_{s+1} = y_s$.
  - If $q_s = \mathbf{P}$, then using $a_s \ge 0$:
    $$a_{s+1} + b_{s+1} = a_s + b_s \le 2a_s + b_s \le 2^{n_s + 1} = 2^{n_{s+1}},$$
    and using $b_s \le 2a_s + b_s \le 2^{n_s + 1}$:
    $$y_{s+1} + b_{s+1} = y_s + b_s \le (2^{n_s + 1} - 2) + 2^{n_s + 1} = 2^{n_s + 2} - 2 = 2^{n_{s+1} + 1} - 2.$$
  - If $q_s = \mathbf{Q}$, then $a_{s+1} + b_{s+1} = a_s + b_s \le 2^{n_s} \le 2^{n_{s+1}}$ and $y_{s+1} + b_{s+1} = y_s + b_s \le 2^{n_s + 1} - 2 \le 2^{n_{s+1} + 1} - 2$.
- **$p_{s+1} = r_{qp}$:** By Lemma 1, $q_{s+1} = \mathbf{P}$. Here $a_{s+1} = a_s$, $b_{s+1} = b_s$, $n_{s+1} = n_s$, $y_{s+1} = y_s$.
  - If $q_s = \mathbf{P}$, the inequalities are unchanged.
  - If $q_s = \mathbf{Q}$, then using $b_s \ge 0$:
    $$2a_{s+1} + b_{s+1} = 2a_s + b_s \le 2(a_s + b_s) \le 2 \cdot 2^{n_s} = 2^{n_{s+1} + 1},$$
    $$y_{s+1} = y_s \le y_s + b_s \le 2^{n_s + 1} - 2 = 2^{n_{s+1} + 1} - 2.$$

Evaluating at $s = L$ (where $q_L = \mathbf{Q}$, $n_L = n$, $y_L = y$, and $b_L \ge 0$) gives $n \ge 1$ and $0 \le y \le y + b_L \le 2^{n+1} - 2$.

**Part 3 (Exact attainment of $y = 2^{n+1} - 2$ for every $n \ge 1$).** We prove by induction on $n \ge 1$ that
$$(S, \vec{0}) \to^*_{\mathcal{G}} \bigl(2^n A + T,\; (0, 1, 0, n, 2^{n+1} - 2)\bigr)$$
(in exactly $3 \cdot 2^n + 2n - 3$ rule steps):
- *Base case ($n = 1$):*
  $$(S, (0,0,0,0,0)) \xrightarrow{r_0} (A + T, (1,0,0,0,0)) \xrightarrow{r_1} (2B + T, (1,0,0,0,0)) \xrightarrow{r_{pq}} (2B + T, (0,1,0,1,0)) \xrightarrow{r_2^2} (2A + T, (0,1,0,1,2)).$$
  Here $2^{1+1} - 2 = 2$ (and $5 = 3 \cdot 2^1 + 2(1) - 3$ steps).
- *Inductive step ($n \to n + 1$):* Starting from $(2^n A + T, (0, 1, 0, n, 2^{n+1} - 2))$, apply the valid word $r_{qp}\, r_1^{2^n}\, r_{pq}\, r_2^{2^{n+1}}$:
  \begin{align*}
  (2^n A + T,\; (0, 1, 0, n, 2^{n+1} - 2))
  &\xrightarrow{r_{qp}} (2^n A + T,\; (1, 0, 0, n, 2^{n+1} - 2)) \\
  &\xrightarrow{r_1^{2^n}} (2^{n+1} B + T,\; (1, 0, 0, n, 2^{n+1} - 2)) \\
  &\xrightarrow{r_{pq}} (2^{n+1} B + T,\; (0, 1, 0, n+1, 2^{n+1} - 2)) \\
  &\xrightarrow{r_2^{2^{n+1}}} (2^{n+1} A + T,\; (0, 1, 0, n+1, 2^{n+2} - 2)),
  \end{align*}
  using $(2^{n+1} - 2) + 2^{n+1} = 2^{n+2} - 2$. Each $r_1$ step consumes one $A$ while $(x_p, x_q, b) = \mathbf{P}$ (so $b$ stays $0$), and each $r_2$ step consumes one $B$ while $(x_p, x_q, b) = \mathbf{Q}$ (so $b$ stays $0$). (Step count: $(3 \cdot 2^n + 2n - 3) + (2 + 3 \cdot 2^n) = 3 \cdot 2^{n+1} + 2(n+1) - 3$.)

Hence $(n, 2^{n+1} - 2) \in \mathcal{S}$ for every $n \ge 1$.

**Part 4 (Non-semilinearity / non-Presburger-definability).** Suppose for contradiction that $\mathit{reach}(\mathcal{G}, \vec{0}) \subseteq \mathbb{Z}^5$ is defined by a PA-formula $\Phi(x_1, y_1, \dots, x_5, y_5)$ over $\langle \mathbb{N}, 0, 1, +, \ge \rangle$. Then the PA-formula
$$\Psi(n, y) := \exists x_1, y_1, \dots, x_5, y_5\; \bigl(\Phi(\vec{x}, \vec{y}) \land x_1 = y_1 \land x_2 = y_2 + 1 \land x_3 = y_3 \land x_4 = y_4 + n \land x_5 = y_5 + y\bigr)$$
defines precisely $\mathcal{S} \subseteq \mathbb{N}^2$ (for any $(n, y) \in \mathbb{N}^2$, $\Psi(n, y)$ holds iff there exists $(\vec{x}, \vec{y}) \in \mathbb{N}^{10}$ satisfying $\Phi$ with $(x_1 - y_1, \dots, x_5 - y_5) = (0, 1, 0, n, y)$, i.e., iff $(0, 1, 0, n, y) \in \mathit{reach}(\mathcal{G}, \vec{0})$).

By Ginsburg–Spanier (1966), $\mathcal{S}$ is semilinear:
$$\mathcal{S} = \bigcup_{\alpha=1}^q \Bigl(\mathbf{u}_\alpha + \sum_{\beta=1}^{\ell_\alpha} \mathbb{N}\, \mathbf{p}_{\alpha, \beta}\Bigr), \qquad \mathbf{u}_\alpha = (u_{\alpha, 1}, u_{\alpha, 2}),\; \mathbf{p}_{\alpha, \beta} = (a_{\alpha, \beta}, b_{\alpha, \beta}) \in \mathbb{N}^2.$$
Since $(1, 2) \in \mathcal{S}$ by Part 3, we have $q \ge 1$.
- No period vector $\mathbf{p}_{\alpha, \beta}$ can satisfy $a_{\alpha, \beta} = 0$ and $b_{\alpha, \beta} > 0$: otherwise $(u_{\alpha, 1}, u_{\alpha, 2} + t\, b_{\alpha, \beta}) \in \mathcal{S}$ for all $t \in \mathbb{N}$, contradicting the finite upper bound $y \le 2^{u_{\alpha, 1} + 1} - 2$ from Part 2.
- Thus every period vector with $b_{\alpha, \beta} > 0$ has $a_{\alpha, \beta} \ge 1$. Setting
  $$D := \max_{1 \le \alpha \le q} u_{\alpha, 2} \in \mathbb{N}, \qquad K := \max\bigl(\{0\} \cup \{b_{\alpha, \beta} : 1 \le \alpha \le q,\; 1 \le \beta \le \ell_\alpha\}\bigr) \in \mathbb{N},$$
  every $(n, y) = \mathbf{u}_\alpha + \sum_{\beta=1}^{\ell_\alpha} t_\beta \mathbf{p}_{\alpha, \beta} \in \mathcal{S}$ satisfies
  $$y = u_{\alpha, 2} + \sum_{\beta : b_{\alpha, \beta} > 0} t_\beta b_{\alpha, \beta} \le D + K \sum_{\beta : b_{\alpha, \beta} > 0} t_\beta a_{\alpha, \beta} \le D + K n.$$
- Take $n := D + K + 4 \ge 4$. Note that $2^n \ge n^2$ for all $n \ge 4$ (base $n = 4$: $16 = 16$; step $n \ge 4$: $2^{n+1} = 2 \cdot 2^n \ge 2n^2 = n^2 + n^2 \ge n^2 + 4n > (n+1)^2$). Since $D \le n - 4$ and $K \le n - 4$,
  $$D + K n \le (n - 4) + (n - 4) n = n^2 - 3n - 4 < n^2 < 2n^2 - 2 \le 2^{n+1} - 2,$$
  contradicting $(n, 2^{n+1} - 2) \in \mathcal{S}$ from Part 3!

Therefore $\mathit{reach}(\mathcal{G}, \vec{0})$ is not definable in Presburger arithmetic. $\square$

---

## Immediate Corollaries (covering all standard variants)

1. **$\mathbb{Z}\text{-}\mathrm{CFCG}_{\mathrm{R}}$ with single-counter transfers (4 counters):** Replacing $\mathrm{xfer}(x_q \to b)$ in $r_1$ by reset $R_{r_1} = \{x_q\}$ and $\mathrm{xfer}(x_p \to b)$ in $r_2$ by reset $R_{r_2} = \{x_p\}$ eliminates counter $b$ completely, yielding a 4-counter grammar $\mathcal{G}_4$ using only resets and the single transfer pair $x_p \leftrightarrow x_q$. On $(x_p, x_q)$, the state set $\{(1, 0), (0, 1), (0, 0)\}$ is invariant with $(0, 0)$ absorbing, so the identical proof shows that $\{(n, y) \in \mathbb{N}^2 : (0, 1, n, y) \in \mathit{reach}(\mathcal{G}_4, \vec{0})\}$ satisfies $n \ge 1$, $0 \le y \le 2^{n+1} - 2$, and attains $(n, 2^{n+1} - 2)$ for all $n \ge 1$.
2. **Non-negative communication-free Petri nets (`BPP` nets) with transfers:** By Part 1, every reachable vector of $\mathcal{G}$ (and $\mathcal{G}_4$) lies in $\mathbb{N}^5$ (resp. $\mathbb{N}^4$), so the same counterexample holds even if counters are constrained to $\mathbb{N}$.
3. **Empty-marking reachability $\mathit{reach}_\varepsilon(\mathcal{G}, \vec{0}) := \{\vec{v} \in \mathbb{Z}^C : (S, \vec{0}) \to^*_{\mathcal{G}} (\varepsilon, \vec{v})\}$:** Adding the three erasing rules $e_A = (A, \mathrm{id}, \vec{0}, \varepsilon)$, $e_B = (B, \mathrm{id}, \vec{0}, \varepsilon)$, $e_T = (T, \mathrm{id}, \vec{0}, \varepsilon)$ preserves Lemma 1 and the inductive invariant of Part 2 (decreasing $a_s$ or $b_s$ only shrinks $2a_s + b_s$, $a_s + b_s$, and $y_s + b_s$; erasing $T$ disables $r_{pq}, r_{qp}$ without affecting the inequalities). In Part 3, appending $e_A^{2^n} e_T$ (erasing the $2^n$ copies of $A$ and the single copy of $T$) reaches $(\varepsilon, (0, 1, 0, n, 2^{n+1} - 2))$ for all $n \ge 1$. Thus $\mathit{reach}_\varepsilon(\mathcal{G}_\varepsilon, \vec{0})$ is not Presburger-definable either.
4. **Non-destructive copy reading (`c_j <- c_j + c_i`):** If "transfer" in `1511.04893v2` `intro.tex` l. 67 is instead read as non-destructive copy (allowing $c_j \leftarrow c_j + c_i$ without zeroing $c_i$), the 2-nonterminal, 2-counter, 2-rule grammar $S_0 \xrightarrow{\mathrm{id},\, (0,1)} S$, $S \xrightarrow{(n,y)\mapsto(n,2y),\, (1,0)} S$ from $(0, 0)$ (using $y \leftarrow y + y$) has $\mathit{reach}(\mathcal{G}_{\mathrm{copy}}, \vec{0}) = \{(0, 0)\} \cup \{(n, 2^n) : n \ge 0\}$, which is not semilinear by the exact same argument (taking $n = D + K + 4$: $D + Kn < n^2 \le 2^n$). *(If non-destructive copy also requires distinct counters $i \neq j$, the 3-nonterminal, 3-counter, 3-rule grammar $S_0 \xrightarrow{\mathrm{id},\, (0,1,0)} S_1$, $S_1 \xrightarrow{y_2 \leftarrow y_2 + y_1} S_2$, $S_2 \xrightarrow{y_1 \leftarrow y_1 + y_2,\, n \mathrel{+}= 1} S_1$ produces $(n, F_{2n+1}, F_{2n})$, also growing exponentially.)*

*(All lemmas, invariant steps, exhaustive bounded BFS checks up to $n \le 4$ for $\mathcal{G}, \mathcal{G}_4$ and $n \le 3$ for $\mathcal{G}_\varepsilon$, and explicit witness executions up to $n = 10$ are mechanically verified with zero floats by `verify.py`.)*
