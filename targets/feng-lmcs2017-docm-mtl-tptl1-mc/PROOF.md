# $\mathrm{MTL}$ and $\mathrm{TPTL}^1$ Model Checking over Binary-Encoded Deterministic One-Counter Machines is $\mathsf{PSPACE}$-Complete

- **Target problem:** [TARGET.md](TARGET.md) — Shiguang Feng, Markus Lohrey, and Karin Quaas, *Path Checking for MTL and TPTL over Data Words*, *Logical Methods in Computer Science* **13**(3:19), pp. 1–34, 2017 (`doi:10.23638/LMCS-13(3:19)2017`, `lmcs:2044`, `arXiv:1412.3644v6`, submitted `2014-12-11`, published `2017-09-04`; preliminary version in *DLT 2015*, *LNCS* **9168**, pp. 326–339, `doi:10.1007/978-3-319-21500-6_26`).
- **Source location:** Section 7 (*Summary and Open Problems*), VoR PDF p. 31 (`arXiv:1412.3644` `submission.tex`, line 2471).
- **Status:** Complete, self-contained proof (not externally peer-reviewed; not formalized in Lean 4). An independent standalone pure-integer verifier is at [verify.py](verify.py) (strictly `ast`, `signal`, `sys`, zero floating point, SHA-256 `89b77c8ed1b0ed4d1cfee8f6e8a0b3efdc1f119c84413fd8e7e1e1dfe5873a63`, `8668` AST nodes; checks `112` exhaustive `n = 1`, `38` edge, and `40` balanced LCG `QSS` instances, `10010` `MTL_b -> TPTL_b` equivalence checks across `22` intervals, and exact linear AST sizes `40n + 10` / `54n + 13`; finite checks illustrate instances only and do not substitute for the proof below).

---

## 1. Exact Problem Statement and Scope

From Section 7 (*Summary and Open Problems*), VoR PDF p. 31 (`submission.tex`, line 2471, verbatim):

> "We leave open the precise complexity of the model-checking problem for $\mathrm{MTL}$ and $\mathrm{TPTL}^1$ over DOCMs. Model checking $\mathrm{MTL}$ over data words that are represented by SLPs is $\mathsf{PSPACE}$-complete (and this even holds for $\mathrm{LTL}$, see [24]), but the SLPs that result from DOCMs have a very simple form (see the proof of Lemma 6.2). This may be helpful in proving a polynomial time upper bound."

*(Here `[24]` is Markey & Schnoebelen, CONCUR 2003.)*

### Scope Clarifications

1. **Binary-encoded vs. unary-encoded DOCMs.** The paper distinguishes unary-encoded and binary-encoded counter updates (`submission.tex`, line 2211). For *unary*-encoded DOCMs, **Theorem 6.5** (VoR PDF p. 31; `submission.tex`, lines 2430–2447) already shows logspace equivalence to path checking over infinite unary-encoded data words, where both $\mathrm{MTL}$ and $\mathrm{TPTL}^1_{\textup{b}}$ lie in $\mathsf{P}$ (**Theorem 4.12**, VoR PDF p. 14; see also Figure 7, p. 32). Immediately before the open problem, **Theorem 6.6** (VoR PDF p. 31; `submission.tex`, lines 2455–2457) proves $\mathsf{PSPACE}$-completeness of full $\mathrm{TPTL}$ over *binary*-encoded DOCMs using **Lemma 6.3** (VoR PDF p. 29; `submission.tex`, lines 2305–2316, `\label{lemma-doca-to-data-word-binary}`). Note that the printed reference `Lemma 6.2` `[sic: Lemma 6.3]` on VoR PDF p. 31 (`submission.tex`, line 2471) is an author typo for Lemma 6.3 (Lemma 6.2 on p. 28 handles *unary* DOCMs without SLPs), so the open problem unambiguously concerns **binary-encoded DOCMs**.
2. **Infinite and finite computations.** The hardness proof below works verbatim for infinite computations (with a self-loop $(\mathrm{end}, \mathsf{zero}, \mathrm{end})$) and equally for finite computations (omitting that self-loop).
3. **Propositions.** Following the paper's model-checking definition (`submission.tex`, lines 2201–2205 and 2444), control states $Q$ serve as atomic propositions in the computation data word.
4. **Companion question (out of scope).** Lines 2473–2484 of `submission.tex` pose a separate branching-time question — whether tree checking for the monotonic $\mathrm{CTL}$-variant $\mathrm{MCTL}$ belongs to $\mathrm{AC}^2(\mathrm{LogDCFL})$ (and similarly a $\mathrm{CTL}$-variant of one-variable $\mathrm{TPTL}$). That question is distinct and is not addressed here.

---

## 2. Preliminaries (`arXiv:1412.3644` Definitions)

All definitions below follow `submission.tex` verbatim.

- **Binary-encoded DOCM (`L2189–2211`).** A *one-counter machine* is $\mathcal{A} = (Q, q_0, E)$, where $Q$ is a finite set of control states, $q_0 \in Q$ is the initial state, and $E \subseteq Q \times \mathrm{Op} \times Q$ with $\mathrm{Op} = \{\mathsf{zero}\} \cup \{\mathsf{add}(a) \mid a \in \mathbb{Z}\}$. Configurations are pairs $(q, c) \in Q \times \mathbb{N}$. Transitions satisfy $(q, c) \to_{\mathcal{A}} (q', c')$ iff there is $(q, \mathrm{op}, q') \in E$ with either:
  - $\mathrm{op} = \mathsf{zero}$ and $c = c' = 0$, or
  - $\mathrm{op} = \mathsf{add}(a)$ and $c' = c + a \ge 0$.

  $\mathcal{A}$ is a *deterministic one-counter machine* (DOCM) if every configuration $(q, c)$ reachable from $(q_0, 0)$ has *at most one* configuration $(q', c')$ with $(q, c) \to_{\mathcal{A}} (q', c')$. Its unique (finite or infinite) maximal computation starting at $(q_0, 0)$ is denoted $\mathrm{comp}(\mathcal{A})$ and viewed as a data word $(P_0, d_0)(P_1, d_1)\cdots$ where $P_i = \{q_i\}$ and $d_i = c_i \in \mathbb{N}$. In a *binary-encoded* DOCM, each integer $a$ in $\mathsf{add}(a)$ is encoded in binary.

- **Metric Temporal Logic $\mathrm{MTL}$ (`L485–506`).** Formulas are generated by
  $$\varphi ::= \mathrm{true} \mid p \mid \neg \varphi \mid \varphi \wedge \varphi \mid \varphi \mathsf{U}_I \varphi,$$
  where $p$ ranges over atomic propositions and $I \subseteq \mathbb{Z}$ is an interval with endpoints in $\mathbb{Z} \cup \{-\infty, +\infty\}$. For a data word $w = (P_0, d_0)(P_1, d_1)\cdots$ and position $i$:
  - $(w, i) \models p \iff p \in P_i$,
  - $(w, i) \models \varphi_1 \mathsf{U}_I \varphi_2 \iff \exists j > i$ in $w$ such that $(w, j) \models \varphi_2$, $d_j - d_i \in I$, and $\forall k$ with $i < k < j$, $(w, k) \models \varphi_1$.

  A data word satisfies $\varphi$ (written $w \models \varphi$) iff $(w, 0) \models \varphi$. Standard abbreviations are $\mathrm{false} := \neg \mathrm{true}$, $\alpha \vee \beta := \neg(\neg \alpha \wedge \neg \beta)$, $\alpha \to \beta := \neg(\alpha \wedge \neg \beta)$, $\mathsf{F}_I \varphi := \mathrm{true} \mathsf{U}_I \varphi$, and $\mathsf{G}_I \varphi := \neg \mathsf{F}_I \neg \varphi$. An omitted interval annotation denotes $I = \mathbb{Z}$; subscript $=0$ denotes $I = [0, 0]$ (so $\mathsf{F}_{=0} \varphi = \mathsf{F}_{[0,0]} \varphi$ and $\mathsf{G}_{=0} \varphi = \mathsf{G}_{[0,0]} \varphi$). Note that $\mathsf{U}_I$ is **strict** ($j > i$).

- **Timed Propositional Temporal Logic $\mathrm{TPTL}$ and $\mathrm{TPTL}^1$ (`L531–565`).** Over a countable set $V$ of register variables, formulas are generated by
  $$\varphi ::= \mathrm{true} \mid p \mid x \sim c \mid \neg \varphi \mid \varphi \wedge \varphi \mid \varphi \mathsf{U} \varphi \mid x.\varphi,$$
  where $x \in V$, $c \in \mathbb{Z}$, and ${\sim} \in \{<, \le, =, \ge, >\}$. A register valuation is $\nu : V \to \mathbb{Z}$, and:
  - $(w, i, \nu) \models x \sim c \iff d_i - \nu(x) \sim c$,
  - $(w, i, \nu) \models x.\varphi \iff (w, i, \nu[x \mapsto d_i]) \models \varphi$,
  - $(w, i, \nu) \models \varphi_1 \mathsf{U} \varphi_2 \iff \exists j > i$ in $w$ such that $(w, j, \nu) \models \varphi_2$ and $\forall k \in (i, j)$, $(w, k, \nu) \models \varphi_1$.

  Satisfaction is $w \models \varphi \iff (w, 0, \mathbf{d_0}) \models \varphi$, where $\mathbf{d_0}$ maps every register variable to the initial data value $d_0$ (equal to $0$ for every DOCM computation). Abbreviations $\mathsf{F}\varphi := \mathrm{true} \mathsf{U} \varphi$ and $\mathsf{G}\varphi := \neg \mathsf{F} \neg \varphi$ are standard. The fragment $\mathrm{TPTL}^r$ allows at most $r$ distinct register variables; $\mathrm{FreezeLTL}$ restricts all atomic constraints $x \sim c$ to $x = 0$. We write $\mathrm{TPTL}^1_{=0} := \mathrm{FreezeLTL}^1$ for 1-register Freeze LTL, and subscripts $\textup{u}$ / $\textup{b}$ (`L570`) denote unary / binary encoding of numeric constants inside formulas.

- **Quantified Subset Sum (`QSS`, `L2054–2057`, Travers 2006).** Given binary-encoded integers $a_1, a_2, \dots, a_{2n}, b \in \mathbb{N}$ (with $n \ge 1$), decide whether
  $$\forall x_1 \in \{0, a_1\}\;\exists x_2 \in \{0, a_2\}\;\cdots\;\forall x_{2n-1} \in \{0, a_{2n-1}\}\;\exists x_{2n} \in \{0, a_{2n}\} : \sum_{j=1}^{2n} x_j = b.$$
  `QSS` is $\mathsf{PSPACE}$-complete.

---

## 3. Main Theorem

**Theorem.** *The model-checking problems for $\mathrm{MTL}$ and $\mathrm{TPTL}^1$ over binary-encoded DOCMs (both for infinite computations and for finite computations, and for both unary- and binary-encoded formula constants) are $\mathsf{PSPACE}$-complete. Hardness already holds without the next operator $\mathsf{X}$ and using only the constant $0$:*
1. *for $\mathrm{MTL}_{=0}$ (intervals limited to $\{[0, 0], \mathbb{Z}\}$, built from $\neg, \wedge, \mathsf{U}_{\mathbb{Z}}, \mathsf{U}_{[0,0]}$ and $\mathrm{true}$, with no nonzero or negative constants), and*
2. *for 1-register Freeze LTL $\mathrm{TPTL}^1_{=0} = \mathrm{FreezeLTL}^1$ (a single register $x$, constraints limited to $x = 0$, built from $\mathrm{true}, \neg, \wedge, \mathsf{U}, x.$).*

---

## 4. Proof

### Part A: $\mathsf{PSPACE}$ Upper Bound

We prove $\mathsf{PSPACE}$ membership even for binary-encoded formulas ($\mathrm{MTL}_{\textup{b}}$ and $\mathrm{TPTL}^1_{\textup{b}}$), which subsumes the unary-encoded formula variants.

Given a binary-encoded DOCM $\mathcal{A}$ and a formula $\varphi$:

1. **SLP compression of $\mathrm{comp}(\mathcal{A})$.** By **Lemma 6.3** (VoR PDF p. 29; `submission.tex`, lines 2305–2316), one decides in polynomial time whether $\mathrm{comp}(\mathcal{A})$ is finite or infinite and computes in polynomial time either:
   - a straight-line program (SLP) $\mathcal{G}$ with $\mathrm{val}(\mathcal{G}) = \mathrm{comp}(\mathcal{A})$ (finite case), or
   - two SLPs $\mathcal{G}_1, \mathcal{G}_2$ and a binary-encoded integer $k$ with $\mathrm{comp}(\mathcal{A}) = \mathrm{val}(\mathcal{G}_1)(\mathrm{val}(\mathcal{G}_2))^\omega_{+k}$ (infinite case).

2. **Upper bound for $\mathrm{TPTL}^1_{\textup{b}}$.** Since $\mathrm{TPTL}^1_{\textup{b}} \subseteq \mathrm{TPTL}_{\textup{b}}$, applying **Theorem 4.9** (VoR PDF p. 12; `submission.tex`, lines 979–981) to the SLP representation yields $\mathsf{PSPACE}$ membership (as also noted in **Theorem 6.6**, VoR PDF p. 31; `submission.tex`, lines 2451–2457).

3. **Logspace translation $\mathrm{MTL}_{\textup{b}} \to \mathrm{TPTL}_{\textup{b}}$.** Define $\mathcal{T}(\varphi)$ inductively by mapping $\mathrm{true}, p, \neg, \wedge$ homomorphically and translating each subformula $\psi = \varphi_1 \mathsf{U}_I \varphi_2$ occurring at input position (index) $r$ as follows:
   - If $I = \emptyset$ (i.e., over $\mathbb{Z}$: $[a, b]$ with $a > b$, $(a, b]$ or $[a, b)$ with $a \ge b$, or $(a, b)$ with $a \ge b - 1$), set $\mathcal{T}(\psi) := \mathrm{false}$.
   - If $I = \mathbb{Z} = (-\infty, +\infty)$, set $\mathcal{T}(\psi) := \mathcal{T}(\varphi_1) \mathsf{U} \mathcal{T}(\varphi_2)$ (no register needed).
   - Otherwise, $I \subseteq \mathbb{Z}$ is a non-empty proper interval with lower endpoint $\ell \in \mathbb{Z} \cup \{-\infty\}$ and upper endpoint $u \in \mathbb{Z} \cup \{+\infty\}$. Define the lower-bound guard $\lambda_\ell(x_r)$ as $\mathrm{true}$ if $\ell = -\infty$, $(x_r \ge \ell)$ if $\ell \in I$, and $(x_r > \ell)$ if $\ell \in \mathbb{Z} \setminus I$. Define the upper-bound guard $\mu_u(x_r)$ as $\mathrm{true}$ if $u = +\infty$, $(x_r \le u)$ if $u \in I$, and $(x_r < u)$ if $u \in \mathbb{Z} \setminus I$. Letting $\gamma_I(x_r)$ be the conjunction of the non-$\mathrm{true}$ guard(s) among $\lambda_\ell(x_r)$ and $\mu_u(x_r)$ (note that a closed singleton $[a, a]$ becomes $(x_r \ge a) \wedge (x_r \le a)$, or equivalently $x_r = a$), set
     $$\mathcal{T}(\psi) := x_r.\big(\mathcal{T}(\varphi_1) \mathsf{U} (\mathcal{T}(\varphi_2) \wedge \gamma_I(x_r))\big),$$
     using the fresh register variable $x_r$.

   *Correctness:* By structural induction, each $\mathcal{T}(\alpha)$ has no free register variables and satisfies $(w, i, \nu) \models \mathcal{T}(\alpha) \iff (w, i) \models \alpha$ for all positions $i$ and all valuations $\nu$. In the non-empty proper interval case, $(w, i, \nu) \models \mathcal{T}(\psi)$ holds iff $(w, i, \nu[x_r \mapsto d_i]) \models \mathcal{T}(\varphi_1) \mathsf{U} (\mathcal{T}(\varphi_2) \wedge \gamma_I(x_r))$, iff there exists $j > i$ such that $(w, j, \nu[x_r \mapsto d_i]) \models \mathcal{T}(\varphi_2)$, $(w, j, \nu[x_r \mapsto d_i]) \models \gamma_I(x_r)$ (equivalently $d_j - d_i \in I$, covering open, half-open, closed, and one-sided unbounded intervals since $d_j, d_i \in \mathbb{Z}$), and $(w, k, \nu[x_r \mapsto d_i]) \models \mathcal{T}(\varphi_1)$ for all $k \in (i, j)$. By the induction hypothesis (and since $x_r$ does not occur in $\mathcal{T}(\varphi_1)$ or $\mathcal{T}(\varphi_2)$), this is equivalent to $(w, i) \models \varphi_1 \mathsf{U}_I \varphi_2$. The cases $I = \emptyset$ and $I = \mathbb{Z}$ are immediate.

   *Size and complexity:* Each AST node of $\varphi$ contributes $O(1)$ AST nodes to $\mathcal{T}(\varphi)$, so the AST node count is $O(|\varphi|)$. Every binary endpoint of $I$ is copied verbatim at most once into $\gamma_I(x_r)$, while each fresh register identifier $x_r$ (encoded by its input offset $r$) uses $O(\log |\varphi|)$ bits. Hence the total bit-size of $\mathcal{T}(\varphi)$ is $O(|\varphi| \log |\varphi|)$, polynomial in $|\varphi|$, and $\mathcal{T}(\varphi)$ is computable in deterministic logarithmic space (when closing the right operand of an $\mathsf{U}_I$ node, the transducer locates the matching operator offset $r$ and interval $I$ in $O(\log |\varphi|)$ space via a parenthesis-depth counter). Applying **Theorem 4.9** (VoR PDF p. 12; `submission.tex`, lines 979–981) to the SLP representation of $\mathrm{comp}(\mathcal{A})$ and $\mathcal{T}(\varphi)$ places $\mathrm{MTL}_{\textup{b}}$ model checking over binary-encoded DOCMs in $\mathsf{PSPACE}$.

*(Note: composing a polynomial-time SLP construction with a $\mathsf{PSPACE}$ algorithm gives a $\mathsf{PSPACE}$ algorithm.)*

---

### Part B: $\mathsf{PSPACE}$-Hardness (Logspace Reduction from `QSS`)

Let $a_1, a_2, \dots, a_{2n}, b \in \mathbb{N}$ ($n \ge 1$) be a binary-encoded instance of `QSS`. (If the convention $n = 0$ were also permitted, $\sum_{j=1}^0 x_j = 0 = b$ is trivially decided in constant time.) Set
$$B := b + 2n \ge 2.$$
Notice that $B$ is computable from the binary input in deterministic logspace and has bit-length $O(\log(b + 2n))$.

#### 1. Construction of the Binary-Encoded DOCM $\mathcal{A}$

Define $\mathcal{A} = (Q, q_{\mathrm{init}}, E)$ with $4n + 4$ control states
$$Q := \{q_{\mathrm{init}}, h_0, g_1, \mathrm{end}\} \cup \{q_j, p_j : 1 \le j \le 2n\}$$
and $4n + 5$ transitions:
- $(q_{\mathrm{init}}, \mathsf{add}(B), h_0)$,
- $(h_0, \mathsf{zero}, \mathrm{end})$ and $(h_0, \mathsf{add}(-1), g_1)$,
- $(g_1, \mathsf{add}(1), q_1)$,
- for each $1 \le j \le 2n$: $(q_j, \mathsf{add}(a_j), p_j)$,
- for each $1 \le j \le 2n - 1$: $(p_j, \mathsf{add}(-a_j), q_{j+1})$,
- $(p_{2n}, \mathsf{add}(-a_{2n} - 1), h_0)$,
- $(\mathrm{end}, \mathsf{zero}, \mathrm{end})$.

*(Finite-trace variant: drop the last transition $(\mathrm{end}, \mathsf{zero}, \mathrm{end})$. Every step of the proof below holds identically.)*

**Determinism, size, and exact computation.** Every state in $Q \setminus \{h_0\}$ has out-degree $1$ (or $0$ for $\mathrm{end}$ in the finite variant). At $h_0$, the transition $(h_0, \mathsf{zero}, \mathrm{end})$ is enabled iff $c = 0$, whereas $(h_0, \mathsf{add}(-1), g_1)$ is enabled iff $c \ge 1$. Hence every reachable configuration has at most one successor (and exactly one in the infinite variant), so $\mathcal{A}$ is a valid DOCM. Its binary description has size linear in the `QSS` input and is computable in deterministic logspace.

For $t \in \{0, 1, \dots, B\}$, write $c_t := B - t$. For each $0 \le t \le B - 1$, we have $c_t \ge 1$, so $c_t - 1 \ge 0$ and $c_t + a_j \ge 1$ (since $a_j \ge 0$). Starting from $(h_0, c_t)$, $\mathcal{A}$ deterministically executes the block $u_t$ of length $4n + 2$:
$$u_t := (h_0, c_t)\,(g_1, c_t - 1)\,(q_1, c_t)\,(p_1, c_t + a_1)\,(q_2, c_t)\,(p_2, c_t + a_2)\,\cdots\,(q_{2n}, c_t)\,(p_{2n}, c_t + a_{2n}),$$
and from $(p_{2n}, c_t + a_{2n})$ the edge $\mathsf{add}(-a_{2n} - 1)$ lands at $(h_0, c_t - 1) = (h_0, c_{t+1})$. When $t = B$, $c_B = 0$, so $(h_0, 0)$ takes the $\mathsf{zero}$-edge to $(\mathrm{end}, 0)$ (and repeats $(\mathrm{end}, 0)$ indefinitely in the infinite variant, or terminates at $(\mathrm{end}, 0)$ in the finite variant). Therefore, the unique computation $w := \mathrm{comp}(\mathcal{A})$ is
$$w = (q_{\mathrm{init}}, 0)\,\Big(\prod_{t=0}^{B-1} u_t\Big)\,(h_0, 0)\,(\mathrm{end}, 0)^\omega$$
(with $(\mathrm{end}, 0)$ instead of $(\mathrm{end}, 0)^\omega$ in the finite variant).

**Exact position indices.** Indexing positions of $w$ from $0$:
- Position $0$ is $(q_{\mathrm{init}}, 0)$.
- For each $0 \le t \le B$, let $\pi_t := 1 + t(4n + 2)$. Then position $\pi_t$ carries $(h_0, B - t)$, and these are **all** positions of $w$ labeled $h_0$.
- For each $0 \le t' \le B - 1$ and each $1 \le j \le 2n$:
  - position $\pi_{t'} + 2j$ carries $(q_j, B - t')$, and these are **all** positions of $w$ labeled $q_j$;
  - position $\pi_{t'} + 2j + 1$ carries $(p_j, B - t' + a_j)$, and these are **all** positions of $w$ labeled $p_j$.
- Positions $r \ge \pi_B + 1 = 2 + B(4n + 2)$ (just $r = \pi_B + 1$ in the finite variant) carry $(\mathrm{end}, 0)$, and these are **all** positions of $w$ labeled $\mathrm{end}$. In particular, $\pi_B$ exists and is followed immediately by $(\mathrm{end}, 0)$.

#### 2. Construction of the $\mathrm{X}$-Free $\mathrm{MTL}_{=0}$ and $\mathrm{TPTL}^1_{=0}$ Formulas

Notice that both formulas depend **only on $n$** (not on $a_1, \dots, a_{2n}$ or $b$).

**$\mathrm{MTL}_{=0}$ formula $\Phi^{\mathrm{MTL}}_n$.** Define $\psi_{2n+1}, \psi_{2n}, \dots, \psi_1$ by downward recursion:
- **Base case:**
  $$\psi_{2n+1} := h_0 \wedge \mathsf{F}_{=0}\,\mathrm{end}.$$
- **Odd $j \in \{1, 3, \dots, 2n - 1\}$ ($\forall$):**
  $$\psi_j := \mathsf{G}_{=0}\Big((q_j \vee p_j) \to \big((\neg h_0)\mathsf{U}(h_0 \wedge \psi_{j+1})\big)\Big) \;\wedge\; \mathsf{F}_{=0} q_j \;\wedge\; \mathsf{F}_{=0} p_j.$$
- **Even $j \in \{2, 4, \dots, 2n\}$ ($\exists$):**
  $$\psi_j := \mathsf{F}_{=0}\Big((q_j \vee p_j) \wedge \big((\neg h_0)\mathsf{U}(h_0 \wedge \psi_{j+1})\big)\Big).$$
- **Top-level formula:**
  $$\Phi^{\mathrm{MTL}}_n := (\neg h_0)\mathsf{U}(h_0 \wedge \psi_1).$$

Every interval used in $\Phi^{\mathrm{MTL}}_n$ is either $[0, 0]$ (inside $\mathsf{F}_{=0}$ and $\mathsf{G}_{=0}$) or $\mathbb{Z}$ (on unannotated $\mathsf{U}$), and no $\mathsf{X}$ operator appears.

**$\mathrm{TPTL}^1_{=0}$ formula $\Phi^{\mathrm{TPTL}^1}_n$.** Using a single register variable $x$, define $\tilde{\psi}_{2n+1}, \dots, \tilde{\psi}_1$ by replacing every $\mathsf{F}_{=0}\alpha$ with $x.\mathsf{F}(x = 0 \wedge \alpha)$ and every $\mathsf{G}_{=0}\alpha$ with $x.\mathsf{G}(x = 0 \to \alpha)$:
- **Base case:**
  $$\tilde{\psi}_{2n+1} := h_0 \wedge x.\mathsf{F}(x = 0 \wedge \mathrm{end}).$$
- **Odd $j \in \{1, 3, \dots, 2n - 1\}$ ($\forall$):**
  $$\tilde{\psi}_j := x.\mathsf{G}\Big(x = 0 \to \Big((q_j \vee p_j) \to \big((\neg h_0)\mathsf{U}(h_0 \wedge \tilde{\psi}_{j+1})\big)\Big)\Big) \;\wedge\; x.\mathsf{F}(x = 0 \wedge q_j) \;\wedge\; x.\mathsf{F}(x = 0 \wedge p_j).$$
- **Even $j \in \{2, 4, \dots, 2n\}$ ($\exists$):**
  $$\tilde{\psi}_j := x.\mathsf{F}\Big(x = 0 \wedge (q_j \vee p_j) \wedge \big((\neg h_0)\mathsf{U}(h_0 \wedge \tilde{\psi}_{j+1})\big)\Big).$$
- **Top-level formula:**
  $$\Phi^{\mathrm{TPTL}^1}_n := (\neg h_0)\mathsf{U}(h_0 \wedge \tilde{\psi}_1).$$

**Formula size and logspace computability.** In both formulas, each $\psi_{j+1}$ (resp. $\tilde{\psi}_{j+1}$) occurs **exactly once** inside $\psi_j$ (resp. $\tilde{\psi}_j$), wrapped by a constant number of Boolean and temporal operators (there is no quantifier-expansion blowup). Thus the AST has $O(n)$ nodes, each state label $q_j, p_j$ uses $O(\log n)$ bits, and the total bit-size is $O(n \log n)$. Both formulas are straightforwardly generated in deterministic logspace by a single loop over $j = 1, \dots, 2n$ (opening prefixes), emitting the base case, and closing suffixes for $j = 2n, \dots, 1$.

**Equivalence of $\Phi^{\mathrm{MTL}}_n$ and $\Phi^{\mathrm{TPTL}^1}_n$.** By downward induction on $j$, every formula $\tilde{\psi}_j$ is *closed* with respect to register $x$ (every atomic constraint $x = 0$ is immediately bound by an enclosing $x.\mathsf{F}$ or $x.\mathsf{G}$ within $\tilde{\psi}_j$), so its truth value at any position $i$ is independent of the incoming register valuation $\nu$. In particular:
- $(w, i, \nu) \models x.\mathsf{F}(x = 0 \wedge \alpha) \iff \exists r > i$ such that $d_r - d_i = 0$ and $(w, r, \nu[x \mapsto d_i]) \models \alpha$;
- $(w, i, \nu) \models x.\mathsf{G}(x = 0 \to \alpha) \iff \forall r > i$, $d_r - d_i = 0$ implies $(w, r, \nu[x \mapsto d_i]) \models \alpha$.

Because the subformula $\tilde{\psi}_{j+1}$ ignores the incoming value of $x$ (re-binding $x$ to $d_{\pi}$ at its own outermost operators), outer guards $x = 0$ are evaluated strictly at the matching $(q_j \vee p_j)$ positions before descending into $\tilde{\psi}_{j+1}$, and inner re-bindings never interfere with them. Likewise, at the top level, the initial valuation $\mathbf{d_0}$ (mapping $x \mapsto d_0 = 0$) is passed across $(\neg h_0)\mathsf{U}(h_0 \wedge \tilde{\psi}_1)$ to $\pi_0 = 1$, where every conjunct of $\tilde{\psi}_1$ immediately overwrites $x$ with $d_{\pi_0} = B$ before evaluating any $x = 0$ constraint. Thus, by straightforward downward induction on $j$, for every position $i$ and every valuation $\nu$:
$$(w, i, \nu) \models \tilde{\psi}_j \iff (w, i) \models \psi_j,$$
and therefore $w \models \Phi^{\mathrm{TPTL}^1}_n \iff w \models \Phi^{\mathrm{MTL}}_n$. It suffices to prove correctness for $\Phi^{\mathrm{MTL}}_n$.

#### 3. Correctness Proof

Write $Q_j := \forall$ for odd $j$ and $Q_j := \exists$ for even $j$.

**Claim.** *For every $j \in \{1, 2, \dots, 2n + 1\}$ and every $t \in \{0, 1, \dots, B\}$,*
$$(w, \pi_t) \models \psi_j \iff Q_j x_j \in \{0, a_j\} \cdots Q_{2n} x_{2n} \in \{0, a_{2n}\} : t + \sum_{\ell=j}^{2n} (x_\ell + 1) = B.$$

*Proof by downward induction on $j$.*

- **Base case ($j = 2n + 1$).** The empty sum is $0$, so the right-hand side is $t = B$. On the left-hand side, $h_0$ holds at $\pi_t$ and $d_{\pi_t} = B - t$. Since $\mathrm{end}$ occurs exclusively at positions $r \ge \pi_B + 1$ and always carries data value $d_r = 0$:
  - if $t = B$, then $r = \pi_B + 1 > \pi_B$ satisfies $\mathrm{end} \in P_r$ and $d_r - d_{\pi_B} = 0$, so $(w, \pi_B) \models \psi_{2n+1}$;
  - if $t < B$, then $d_{\pi_t} = B - t \ge 1$, so no position $r$ satisfies $d_r - d_{\pi_t} = 0$ and $\mathrm{end} \in P_r$, hence $(w, \pi_t) \not\models \psi_{2n+1}$.

  (Notice this uses only the existence of $\pi_B$ and its immediate successor $(\mathrm{end}, 0)$, so it holds identically in the finite and infinite variants.)

- **Inductive step ($1 \le j \le 2n$).** Fix $t \in \{0, \dots, B\}$. Consider the sets of future positions $r > \pi_t$ carrying data value $d_r = d_{\pi_t} = B - t$ and label $q_j$, respectively label $p_j$:
  - **Matches for $q_j$:** Label $q_j$ occurs exactly at $\pi_{t'} + 2j$ ($0 \le t' \le B - 1$) with data value $B - t'$. The equality $B - t' = B - t$ holds uniquely at $t' = t$, which belongs to $\{0, \dots, B - 1\}$ iff $t \le B - 1$. When $t \le B - 1$, we have $\pi_t + 2j > \pi_t$ (since $2j \ge 2 > 0$). Thus a future $q_j$-match exists iff $t \le B - 1$, in which case it is unique: $r_q := \pi_t + 2j$.
  - **Matches for $p_j$:** Label $p_j$ occurs exactly at $\pi_{t'} + 2j + 1$ ($0 \le t' \le B - 1$) with data value $B - t' + a_j$. The equality $B - t' + a_j = B - t$ holds uniquely at $t' = t + a_j$. Since $t \ge 0$ and $a_j \ge 0$, we have $t + a_j \ge 0$, so $t' \in \{0, \dots, B - 1\}$ iff $t + a_j \le B - 1$. When $t + a_j \le B - 1$, we have $\pi_{t+a_j} + 2j + 1 \ge \pi_t + 2j + 1 > \pi_t$ (strictly after $\pi_t$ even when $a_j = 0$, since $2j + 1 \ge 3 > 0$). Thus a future $p_j$-match exists iff $t + a_j \le B - 1$, in which case it is unique: $r_p := \pi_{t+a_j} + 2j + 1$.

  *(Note that even when $a_j = 0$, the positions $r_q = \pi_t + 2j$ and $r_p = \pi_t + 2j + 1$ are distinct positions in $w$.)*

  Next, whenever $r_q = \pi_t + 2j$ exists (so $t + 1 \le B$), we have $r_q < \pi_{t+1} = \pi_t + 4n + 2$ (as $2j \le 4n < 4n + 2$), no position $k \in (r_q, \pi_{t+1})$ carries label $h_0$, and position $\pi_{t+1}$ carries label $h_0$. Therefore $\pi_{t+1}$ is the unique witness for $(\neg h_0)\mathsf{U}(h_0 \wedge \psi_{j+1})$ from $r_q$, giving
  $$(w, r_q) \models (\neg h_0)\mathsf{U}(h_0 \wedge \psi_{j+1}) \iff (w, \pi_{t+1}) \models \psi_{j+1}.$$
  Similarly, whenever $r_p = \pi_{t+a_j} + 2j + 1$ exists (so $t + a_j + 1 \le B$), we have $r_p < \pi_{t+a_j+1} = \pi_{t+a_j} + 4n + 2$ (as $2j + 1 \le 4n + 1 < 4n + 2$), no position $k \in (r_p, \pi_{t+a_j+1})$ carries label $h_0$, and $\pi_{t+a_j+1}$ carries $h_0$. Hence
  $$(w, r_p) \models (\neg h_0)\mathsf{U}(h_0 \wedge \psi_{j+1}) \iff (w, \pi_{t+a_j+1}) \models \psi_{j+1}.$$

  For brevity, let $R(j+1, s)$ denote the right-hand side of the claim for $(j+1, s)$ when $0 \le s \le B$. Because every term $x_\ell + 1$ is at least $1$, the condition $t + (x_j + 1) + \sum_{\ell=j+1}^{2n}(x_\ell + 1) = B$ implies $t + x_j + 1 \le B$, i.e., $t + x_j \le B - 1$. Hence, for each $x_j \in \{0, a_j\}$, the corresponding branch condition is equivalent to
  $$t + x_j \le B - 1 \;\wedge\; R(j + 1,\, t + x_j + 1).$$
  By the induction hypothesis and the match characterization above:
  - **Odd $j$ ($Q_j = \forall$):** The formula $\psi_j$ holds at $\pi_t$ iff (i) $\mathsf{F}_{=0} q_j$ holds (i.e., $t \le B - 1$), (ii) $\mathsf{F}_{=0} p_j$ holds (i.e., $t + a_j \le B - 1$), and (iii) every matching future $q_j$ or $p_j$ position satisfies $(\neg h_0)\mathsf{U}(h_0 \wedge \psi_{j+1})$ (i.e., both $(w, \pi_{t+1}) \models \psi_{j+1}$ and $(w, \pi_{t+a_j+1}) \models \psi_{j+1}$). Equivalently,
    $$\forall x_j \in \{0, a_j\} : \big(t + x_j \le B - 1 \;\wedge\; R(j + 1,\, t + x_j + 1)\big),$$
    which matches the right-hand side for $(j, t)$. (When $t = B$, or when $t \le B - 1 < t + a_j$, at least one of $\mathsf{F}_{=0} q_j$, $\mathsf{F}_{=0} p_j$ is false, and the corresponding branch $t + x_j + 1 > B$ is impossible, so both sides are false. When $a_j = 0$ and $t \le B - 1$, both matches lead to $\pi_{t+1}$ and both sides reduce to $R(j + 1, t + 1)$.)
  - **Even $j$ ($Q_j = \exists$):** The formula $\psi_j$ holds at $\pi_t$ iff there exists a future position $r > \pi_t$ with $d_r = B - t$, $(q_j \vee p_j) \in P_r$, and $(w, r) \models (\neg h_0)\mathsf{U}(h_0 \wedge \psi_{j+1})$. Since the set of such candidate positions is a subset of $\{r_q, r_p\}$ (containing $r_q$ iff $t \le B - 1$, and $r_p$ iff $t + a_j \le B - 1$), this holds iff
    $$\exists x_j \in \{0, a_j\} : \big(t + x_j \le B - 1 \;\wedge\; R(j + 1,\, t + x_j + 1)\big),$$
    which matches the right-hand side for $(j, t)$. (When $t = B$, both sides are false; when $t \le B - 1 < t + a_j$, only $r_q$ exists and only $x_j = 0$ is feasible, so both sides reduce to $R(j + 1, t + 1)$; when $a_j = 0$ and $t \le B - 1$, both $r_q$ and $r_p$ lead to $\pi_{t+1}$ and both sides reduce to $R(j + 1, t + 1)$.)

This completes the induction.

**Conclusion.** At position $0$ we have $(q_{\mathrm{init}}, 0)$ with $q_{\mathrm{init}} \neq h_0$, and position $\pi_0 = 1$ is the earliest position carrying $h_0$ (the open interval $(0, 1)$ is empty, so $\neg h_0$ holds vacuously on $(0, 1)$, while position $1$ blocks any $j' > 1$). Hence $\pi_0$ is the unique witness for $\Phi^{\mathrm{MTL}}_n = (\neg h_0)\mathsf{U}(h_0 \wedge \psi_1)$ from position $0$. Applying the claim at $(j, t) = (1, 0)$ yields
$$\begin{aligned}
w \models \Phi^{\mathrm{MTL}}_n
&\iff (w, \pi_0) \models \psi_1 \\
&\iff Q_1 x_1 \in \{0, a_1\} \cdots Q_{2n} x_{2n} \in \{0, a_{2n}\} : \sum_{\ell=1}^{2n} (x_\ell + 1) = B \\
&\iff Q_1 x_1 \in \{0, a_1\} \cdots Q_{2n} x_{2n} \in \{0, a_{2n}\} : \sum_{\ell=1}^{2n} x_\ell = b,
\end{aligned}$$
since $\sum_{\ell=1}^{2n} (x_\ell + 1) = \sum_{\ell=1}^{2n} x_\ell + 2n$ and $B = b + 2n$. The same equivalence holds for $\Phi^{\mathrm{TPTL}^1}_n$. $\square$

---

## 5. Remark on Strictly Positive Intervals

If one further restricts $\mathrm{MTL}$ to use only intervals in $\{[1, 1], \mathbb{Z}\}$ (strictly positive finite constraint $1$ instead of $0$), replace $(g_1, \mathsf{add}(1), q_1)$ with $(g_1, \mathsf{add}(2), q_1)$, replace $(p_{2n}, \mathsf{add}(-a_{2n}-1), h_0)$ with $(p_{2n}, \mathsf{add}(-a_{2n}-2), h_0)$, and replace the terminal self-loop $(\mathrm{end}, \mathsf{zero}, \mathrm{end})$ with $(\mathrm{end}, \mathsf{add}(1), \mathrm{end}_1)$ and $(\mathrm{end}_1, \mathsf{add}(0), \mathrm{end}_1)$ (omitting the last self-loop for finite computations). Then every $q_j$ carries data value $B - t' + 1$ (so $d_r - d_{\pi_t} = 1 \iff t' = t$), every $p_j$ carries $B - t' + 1 + a_j$ (so $d_r - d_{\pi_t} = 1 \iff t' = t + a_j$), and $\mathrm{end}_1$ carries data value $1$ (so $d_{\mathrm{end}_1} - d_{\pi_t} = 1 - (B - t) = 1 \iff t = B$), while all counter values remain $\ge 0$. Changing $=0$ to $=1$ everywhere and replacing $\mathrm{end}$ by $\mathrm{end}_1$ in $\psi_{2n+1}$ yields the identical $\mathsf{PSPACE}$-hardness proof without $\mathsf{X}$.

---

## 6. Relation to Prior Work

- **Demri, Lazić, and Sangnier (`arXiv:0810.5517`; *FOSSACS 2008* / *TCS* 2010).** Their $\mathsf{PSPACE}$-hardness proof for Freeze LTL ($\mathrm{FLTL}$) model checking over *unary*-encoded DOCAs uses an **unbounded** number ($2N + 1$) of registers (and notes explicitly that a bounded number of registers over unary DOCAs is solvable in polynomial time). It does not address $\mathrm{TPTL}^1$ or $\mathrm{MTL}$ over binary-encoded DOCMs.
- **Feng, Lohrey, and Quaas (*DLT 2015* / *LMCS* 2017, `arXiv:1412.3644`).** Settles unary DOCMs via reduction to unary path checking ($\mathsf{P}$-complete for $\mathrm{MTL}$ and $\mathrm{TPTL}^1$, Theorem 6.5, VoR PDF p. 31, `lines 2430–2447`) and full $\mathrm{TPTL}$ over binary DOCMs ($\mathsf{PSPACE}$-complete, Theorem 6.6, VoR PDF p. 31, `lines 2455–2457`), leaving $\mathrm{MTL}$ and $\mathrm{TPTL}^1$ over binary DOCMs open in Section 7 (VoR PDF p. 31, `line 2471`).
- **Feng, Carapelle, Fernández Gil, and Quaas (*ACM TOCL* 21(2):12, 2019/2020, `doi:10.1145/3372789`) and Bollig, Quaas, and Sangnier (*CONCUR 2017* / *LMCS* 15(3:33), 2019).** Study *nondeterministic* one-counter machines/automata (expressiveness, undecidability, and flat Freeze LTL), not deterministic binary-encoded DOCMs.

---

## 7. Links and Finite Verification Scope

- Target specification: [TARGET.md](TARGET.md)
- Standalone pure-integer verifier (`ast`, `signal`, `sys`, zero floating point, SHA-256 `89b77c8ed1b0ed4d1cfee8f6e8a0b3efdc1f119c84413fd8e7e1e1dfe5873a63`, `8668` AST nodes; `112` exhaustive `n = 1`, `38` edge, `40` balanced LCG `QSS` instances, `10010` `MTL_b -> TPTL_b` checks across `22` intervals, AST sizes `40n + 10` / `54n + 13`): [verify.py](verify.py)

Finite brute-force testing of the reduction on concrete `QSS` instances (checking DOCM determinism, non-negativity of counter values, exact trace lengths, AST evaluation of both $\mathrm{MTL}_{=0}$ and $\mathrm{TPTL}^1_{=0}$ against recursive `QSS`, and linear AST growth) serves purely as an empirical sanity check on the formulas and indexing above; the proof of the theorem rests solely on Section 4.
