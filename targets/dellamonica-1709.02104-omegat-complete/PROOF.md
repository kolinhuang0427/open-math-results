# Counterexample to Expressive Completeness of $\omega T$-Regular Languages for Counter-Check Automata

- **Target:** `targets/dellamonica-1709.02104-omegat-complete/`
- **Source:** Dario Della Monica, Angelo Montanari, and Pietro Sala, *"Beyond $\omega$BS-regular Languages: $\omega$T-regular Expressions and Counter-Check Automata"*, `arXiv:1709.02104v1` (*GandALF 2017*, EPTCS 256:223–237, `doi:10.4204/EPTCS.256.16`), Abstract (`main.tex:60–61`).
- **Question:** Are $\omega T$-regular languages expressively complete with respect to counter-check automata (CCA)?
- **Answer:** **No.** The class of $\omega T$-regular languages is a **strict** subclass of the class of languages accepted by counter-check automata.
- **Scope note & novelty residual:**
  1. This proof settles the $\omega T$-regular vs. CCA question (the primary open problem in the Abstract of `1709.02104v1`). It does **not** address the analogous question for the stronger variant of $(\cdot)^T$ and counter-queue automata (CQA) mentioned in `conclusions.tex:12`, whose formal semantics is omitted from `1709.02104v1`.
  2. **Gate 2 literature residual:** As noted in `TARGET.md`, the journal extension Barozzini, de Frutos-Escrig, Della Monica, Montanari, and Sala (*Theoretical Computer Science* 813:270–304, 2020, `doi:10.1016/j.tcs.2019.12.029`) is paywalled and its full text could not be inspected directly; publicly accessible summaries and index metadata report only that CCA capture $\omega T$-regular languages (matching the *GandALF 2017* result). Prior-art searches across `arXiv`, `gh` (read-only), and the web surfaced no published proof settling expressive completeness for CCA.

---

## 1. The Separating Language

Fix the alphabet $\Sigma = \{a, b, c\}$ and define
$$
L_0 \;:=\; \Bigl\{\, w = \prod_{j=1}^{\infty} a^{x_j} c a^{y_j} b \;\in\; (a^* c a^* b)^\omega \;\Big|\; \exists^\omega n \in \mathbb{N}\;\; \exists^\omega j \in \mathbb{N}^+.\; (x_j + y_j = n) \,\Bigr\},
$$
where $\mathbb{N} = \{0, 1, 2, \dots\}$, $\mathbb{N}^+ = \{1, 2, \dots\}$, and $\exists^\omega$ denotes "there exist infinitely many".

**Theorem 1.** *$L_0$ is accepted by a deterministic, $\epsilon$-free, $2$-state, $1$-counter counter-check automaton, and $L_0$ is not $\omega T$-regular.*

(Intuitively, a single CCA counter can sum the two separated $a$-runs $x_j$ and $y_j$ across the intervening symbol $c$ before performing a single `check` at $b$. By contrast, in any $\omega T$-regular expression whose language lies in $(a^* c a^* b)^\omega$, every iterator's pure-$a^+$ items are locked to either the left ($b\text{-to-}c$) side or the right ($c\text{-to-}b$) side; because $(\cdot)^T$ imposes no correlation between distinct iterators and tolerates arbitrarily increasing the exponents of all chunks outside a sparse witness set, one can inflate $x_j$ and $y_j$ on disjoint sets of blocks so that $x_j + y_j \to \infty$ while preserving membership in the expression.)

---

## 2. $L_0$ Is Accepted by a Counter-Check Automaton

Following Definition 1 and the semantics in `automata.tex:35–95`, let $\mathcal{A} = (S, \Sigma, s_0, N, \Delta)$ with $S = \{q_0, q_1\}$, $\Sigma = \{a, b, c\}$, $s_0 = q_0$, $N = 1$, and
$$
\Delta \;=\; \bigl\{\, (q_0, a, q_0, (1, \mathit{inc})),\;\; (q_0, c, q_1, (1, \mathit{no\_op})),\;\; (q_1, a, q_1, (1, \mathit{inc})),\;\; (q_1, b, q_0, (1, \mathit{check})) \,\bigr\}.
$$
Every tuple with $\mathit{op} = \mathit{no\_op}$ uses counter index $k = 1$, so $\mathcal{A}$ is a valid CCA.

**Lemma 2.** *$\mathcal{L}(\mathcal{A}) = L_0$.*

*Proof.* Because $\Delta$ contains no $\epsilon$-transitions, any trace $f : \mathbb{N}^+ \to \mathbb{N}$ of a word $w \in \Sigma^\omega$ in a run $\pi = (s_0, v_0)(s_1, v_1)\dots$ satisfies $f(i) = i - 1$ for all $i \ge 1$. From each state–letter pair $(q, \sigma) \in S \times \Sigma$, $\Delta$ has at most one outgoing transition (none for $(q_0, b)$ or $(q_1, c)$). Hence a word $w \in \Sigma^\omega$ admits an infinite run on $\mathcal{A}$ (which is then unique) if and only if
$$
w \;\in\; (a^* c a^* b)^\omega \;\cup\; (a^* c a^* b)^* a^\omega \;\cup\; (a^* c a^* b)^* a^* c a^\omega.
$$

- If $w \in (a^* c a^* b)^* a^\omega \cup (a^* c a^* b)^* a^* c a^\omega$, then beyond some index $i_0$ every transition of $\pi$ reads $a$ and executes $\mathit{inc}$, so $v_{i+1}[1] = v_i[1] + 1 \ge 1$ for all $i \ge i_0$. Thus $\mathit{InfCheck}_\pi^1 = \emptyset$ and $\pi$ is not accepting.

- Suppose $w = \prod_{j=1}^\infty a^{x_j} c a^{y_j} b \in (a^* c a^* b)^\omega$. By induction on $j \ge 1$, the unique run $\pi$ enters each block $a^{x_j} c a^{y_j} b$ in configuration $(q_0, 0)$, reaches $(q_0, x_j)$ right before the $j$-th $c$, moves via $\mathit{no\_op}$ to $(q_1, x_j)$ on the $j$-th $c$, reaches $(q_1, x_j + y_j)$ right before the $j$-th $b$, and moves via $\mathit{check}$ to $(q_0, 0)$ on the $j$-th $b$. Recall (`automata.tex:59–61`)
  $$
  \mathit{InfCheck}_\pi^1 \;=\; \bigl\{\, n \in \mathbb{N} \mid \forall h \in \mathbb{N}\; \exists i > h.\; (v_i[1] = n \land v_{i+1}[1] = 0) \,\bigr\}.
  $$
  Inspecting every step $i \in \mathbb{N}$ of $\pi$:
  1. On an $a$-step, $v_{i+1}[1] = v_i[1] + 1 \ge 1 \ne 0$.
  2. On the $j$-th $c$-step, $v_i[1] = v_{i+1}[1] = x_j$, so $v_{i+1}[1] = 0$ holds iff $x_j = 0$, in which case $v_i[1] = 0$ (contributing at most the single value $n = 0$).
  3. On the $j$-th $b$-step, $v_i[1] = x_j + y_j$ and $v_{i+1}[1] = 0$.

  Therefore,
  $$
  \mathit{InfCheck}_\pi^1 \setminus \{0\} \;=\; \bigl\{\, n \in \mathbb{N}^+ \mid \exists^\omega j \in \mathbb{N}^+.\; (x_j + y_j = n) \,\bigr\}.
  $$
  (Under the informal reading that counts only $\mathit{check}$ transitions, $\mathit{InfCheck}_\pi^1 = \{n \in \mathbb{N} \mid \exists^\omega j.\; x_j + y_j = n\}$, which differs at most on $0$.) In either case, $|\mathit{InfCheck}_\pi^1| = +\infty$ holds if and only if infinitely many $n \in \mathbb{N}$ satisfy $x_j + y_j = n$ for infinitely many $j$, i.e., iff $w \in L_0$. $\square$

---

## 3. $L_0$ Is Not $\omega T$-Regular

Recall the syntax and semantics of $\omega T$-regular expressions (`languages.tex:360–400, 445–505`):
$$
E ::= E + E \mid R \cdot E \mid e^\omega, \qquad e ::= \emptyset \mid \sigma \mid e \cdot e \mid e + e \mid e^* \mid e^T \quad (\sigma \in \Sigma),
$$
with sequence languages $\mathcal{L}(e) \subseteq (\Sigma^*)^{\mathbb{N}^+}$ given by $\mathcal{L}(\emptyset) = \emptyset$, $\mathcal{L}(\sigma) = \{(\sigma, \sigma, \dots)\}$,
\begin{align*}
\mathcal{L}(e_1 \cdot e_2) &= \bigl\{\vec{w} \mid \forall i \in \mathbb{N}^+.\; w_i = u_i v_i,\; \vec{u} \in \mathcal{L}(e_1),\; \vec{v} \in \mathcal{L}(e_2)\bigr\},\\
\mathcal{L}(e_1 + e_2) &= \bigl\{\vec{w} \mid \forall i \in \mathbb{N}^+.\; w_i \in \{u_i, v_i\},\; \vec{u}, \vec{v} \in \mathcal{L}(e_1) \cup \mathcal{L}(e_2)\bigr\},\\
\mathcal{L}(e^{\mathit{op}}) &= \bigl\{(u_{f(0)}\cdots u_{f(1)-1},\; u_{f(1)}\cdots u_{f(2)-1},\; \dots) \mid \vec{u} \in \mathcal{L}(e),\; f \text{ admissible for } \mathit{op}\bigr\},
\end{align*}
where $f : \mathbb{N} \to \mathbb{N}^+$ is admissible for $*$ iff $f(0) = 1$ and $f$ is nondecreasing and unbounded (an empty product denotes $\varepsilon$), and admissible for $T$ iff in addition the set of exponents occurring infinitely often, $N_i(f) := \{n \in \mathbb{N} \mid \exists^\omega t \in \mathbb{N}^+.\; f(t) - f(t-1) = n\}$, is infinite.

### 3.1 Reindexing Closure

For a map $\rho : \mathbb{N}^+ \to \mathbb{N}^+$ and a word sequence $\vec{s} = (s_1, s_2, \dots) \in (\Sigma^*)^{\mathbb{N}^+}$, define $\rho^* \vec{s} := (s_{\rho(1)}, s_{\rho(2)}, \dots)$. Call $\rho$ **finite-to-one with cofinite range** if $|\rho^{-1}(m)| < \infty$ for all $m \in \mathbb{N}^+$ and $\{m \in \mathbb{N}^+ \mid \rho^{-1}(m) = \emptyset\}$ is finite.

**Lemma 3 (Reindexing Closure).** *If $\rho : \mathbb{N}^+ \to \mathbb{N}^+$ is finite-to-one with cofinite range, then for every $T$-regular expression $g$ and every $\vec{s} \in \mathcal{L}(g)$, we have $\rho^* \vec{s} \in \mathcal{L}(g)$.*

*Proof.* By structural induction on $g$.
- $g = \emptyset$: vacuous. $g = \sigma \in \Sigma$: trivial.
- $g = g_1 \cdot g_2$: if $s_i = u_i v_i$, then $(\rho^* \vec{s})_i = u_{\rho(i)} v_{\rho(i)} = (\rho^* \vec{u})_i (\rho^* \vec{v})_i$, and $\rho^* \vec{u} \in \mathcal{L}(g_1)$, $\rho^* \vec{v} \in \mathcal{L}(g_2)$ by IH.
- $g = g_1 + g_2$: if $s_i \in \{u_i, v_i\}$ with $\vec{u}, \vec{v} \in \mathcal{L}(g_1) \cup \mathcal{L}(g_2)$, then $(\rho^* \vec{s})_i = s_{\rho(i)} \in \{(\rho^* \vec{u})_i, (\rho^* \vec{v})_i\}$, and $\rho^* \vec{u}, \rho^* \vec{v} \in \mathcal{L}(g_1) \cup \mathcal{L}(g_2)$ by IH.
- $g = g_1^{\mathit{op}}$ with $\mathit{op} \in \{*, T\}$: write $s_m = \prod_{q \in C_m} u_q$ with $\vec{u} \in \mathcal{L}(g_1)$, admissible $f$, $C_m = \{f(m-1), \dots, f(m)-1\}$, and $L_m = f(m) - f(m-1) = |C_m|$. Define $\tilde{f} : \mathbb{N} \to \mathbb{N}^+$ by $\tilde{f}(0) = 1$ and $\tilde{f}(i) = \tilde{f}(i-1) + L_{\rho(i)}$ for $i \ge 1$. Clearly $\tilde{f}$ is nondecreasing. Because $f$ is unbounded, $L_m \ge 1$ holds for infinitely many $m$; since $\rho$ omits only finitely many $m$, $L_{\rho(i)} \ge 1$ holds for infinitely many $i$, so $\tilde{f}$ is unbounded. On each interval $\{\tilde{f}(i-1), \dots, \tilde{f}(i)-1\}$ (empty if $L_{\rho(i)} = 0$), set
  $$
  \tilde{\rho}(\tilde{f}(i-1) + d) \;:=\; f(\rho(i)-1) + d \qquad (0 \le d < L_{\rho(i)}).
  $$
  Since the finite sets $C_m$ partition $\mathbb{N}^+$, every $q \in \mathbb{N}^+$ lies in a unique $C_m$, and $|\tilde{\rho}^{-1}(q)| = |\rho^{-1}(m)|$. Hence $\tilde{\rho}$ is finite-to-one, and $\{q : \tilde{\rho}^{-1}(q) = \emptyset\} = \bigcup_{\rho^{-1}(m) = \emptyset} C_m$ is a finite union of finite sets. By IH, $\tilde{\rho}^* \vec{u} \in \mathcal{L}(g_1)$, and for every $i \ge 1$ the $i$-th chunk equals $\prod_{d=0}^{L_{\rho(i)}-1} u_{f(\rho(i)-1)+d} = s_{\rho(i)}$. Finally, if $\mathit{op} = T$, then for every $n \in N_i(f)$, infinitely many $m$ satisfy $L_m = n$; all but finitely many of those $m$ satisfy $|\rho^{-1}(m)| \ge 1$, giving infinitely many $i$ with $\tilde{f}(i) - \tilde{f}(i-1) = L_{\rho(i)} = n$. Thus $N_i(\tilde{f}) \supseteq N_i(f)$ is infinite, so $\rho^* \vec{s} \in \mathcal{L}(g_1^T)$. $\square$

### 3.2 Setup and Derivation-Schema Tree

Suppose for contradiction that there exists an $\omega T$-regular expression $E$ with $\mathcal{L}(E) = L_0$. Define expression sizes by $|\emptyset| = |\sigma| = 1$, $|e_1 \cdot e_2| = |e_1 + e_2| = 1 + |e_1| + |e_2|$, $|e_1^*| = |e_1^T| = 1 + |e_1|$, and $|e^\omega| = |e|$, $|E_1 + E_2| = |E_1| + |E_2|$, $|R \cdot E_1| = |E_1|$. Using distributivity of word concatenation over union, associativity, and $\varepsilon$-prefixes, expand $\mathcal{L}(E)$ as a finite union $\bigcup_{q=1}^M \mathcal{L}(R_q \cdot e_q^\omega)$, where each $R_q$ is a regular expression and each $e_q$ is a subexpression of $E$ (so $1 \le |e_q| \le |E|$).

Set
$$
K_0 \;:=\; 3^{2^{|E|}},
$$
and choose a sequence $(k_1, k_2, \dots)$ of integers with $k_j \ge K_0$ for all $j \ge 1$ in which every integer $k \ge K_0$ occurs infinitely often (e.g., concatenating $(K_0, K_0+1, \dots, K_0 + m)$ for $m = 0, 1, 2, \dots$). Define
$$
w_{\mathrm{diag}} \;:=\; \prod_{j=1}^{\infty} a^{k_j} c a^{k_j} b.
$$
Every even integer $2k \ge 2 K_0$ occurs infinitely often as $k_j + k_j$, so $w_{\mathrm{diag}} \in L_0 = \mathcal{L}(E)$. Fix a disjunct $R \cdot e^\omega$ with $w_{\mathrm{diag}} \in \mathcal{L}(R \cdot e^\omega)$ and $\mathcal{L}(R \cdot e^\omega) \subseteq L_0 \subseteq (a^* c a^* b)^\omega$, and write
$$
w_{\mathrm{diag}} \;=\; u_0 v_1 v_2 \dots \qquad \text{with } u_0 \in \mathcal{L}(R) \text{ and } \vec{v} \in \mathcal{L}(e).
$$

Build a finite rooted **derivation-schema tree** $\mathcal{T}$ witnessing $\vec{v} \in \mathcal{L}(e)$, where every node $\nu \in \mathcal{T}$ carries a $T$-regular expression label $g_\nu$ and a witnessing sequence $\vec{s}^{(\nu)} \in \mathcal{L}(g_\nu)$:
- The root $\nu_{\mathrm{root}}$ has $g_{\nu_{\mathrm{root}}} = e$ and $\vec{s}^{(\nu_{\mathrm{root}})} = \vec{v}$.
- If $g_\nu = \sigma \in \Sigma$, $\nu$ is a leaf with $s^{(\nu)}_i = \sigma$. (No node has $g_\nu = \emptyset$ since $\mathcal{L}(\emptyset) = \emptyset$.)
- If $g_\nu = e_1 \cdot e_2$, $\nu$ has two distinct children $\nu_1, \nu_2$ labeled $e_1, e_2$ with $s^{(\nu)}_i = s^{(\nu_1)}_i s^{(\nu_2)}_i$.
- If $g_\nu = e_1 + e_2$, pick witnesses $\vec{u}^{(1)} \in \mathcal{L}(e_{c_1})$ and $\vec{u}^{(2)} \in \mathcal{L}(e_{c_2})$ ($c_1, c_2 \in \{1, 2\}$) and a choice function $\chi^{(\nu)} : \mathbb{N}^+ \to \{1, 2\}$ with $s^{(\nu)}_i = u^{(\chi^{(\nu)}(i))}_i$; give $\nu$ two distinct children $\nu_1, \nu_2$ labeled $e_{c_1}, e_{c_2}$ with $\vec{s}^{(\nu_1)} = \vec{u}^{(1)}$ and $\vec{s}^{(\nu_2)} = \vec{u}^{(2)}$ (making $\nu_1, \nu_2$ distinct nodes avoids aliasing even if $\vec{u}^{(1)} = \vec{u}^{(2)}$).
- If $g_\nu = e_1^{\mathit{op}}$ ($\mathit{op} \in \{*, T\}$), $\nu$ has one child $\nu_1$ labeled $e_1$ and an admissible $f^{(\nu)} : \mathbb{N} \to \mathbb{N}^+$ such that $s^{(\nu)}_t = \prod_{r \in C^{(\nu)}_t} s^{(\nu_1)}_r$, where $C^{(\nu)}_t := \{f^{(\nu)}(t-1), \dots, f^{(\nu)}(t)-1\}$.

By induction on $|g_\nu|$, the subtree $\mathcal{T}_\nu$ rooted at $\nu$ has $|\mathcal{T}_\nu| \le 2^{|g_\nu|} - 1$ nodes; in particular $|\mathcal{T}| \le 2^{|e|} - 1 \le 2^{|E|} - 1$.

For uniformity, adjoin a super-root iterator $\nu_\omega$ above $\nu_{\mathrm{root}}$ with single chunk $C^{(\nu_\omega)}_1 = \mathbb{N}^+$. Define the set of **emitted** pairs $(\nu, i) \in \mathcal{T} \times \mathbb{N}^+$ and their half-open cut intervals $I(\nu, i) = [\alpha(\nu, i), \beta(\nu, i))$ (so the factor of $w_{\mathrm{diag}}$ at 1-based positions $\{\alpha+1, \dots, \beta\}$ is $s^{(\nu)}_i$) inductively top-down:
- Every $(\nu_{\mathrm{root}}, r)$ ($r \ge 1$) is emitted, partitioning $[|u_0|, \infty)$ consecutively: $\alpha(\nu_{\mathrm{root}}, 1) = |u_0|$, $\beta(\nu_{\mathrm{root}}, r) = \alpha(\nu_{\mathrm{root}}, r) + |v_r|$, $\alpha(\nu_{\mathrm{root}}, r+1) = \beta(\nu_{\mathrm{root}}, r)$.
- If $(\nu, i)$ is emitted:
  - for $g_\nu = e_1 \cdot e_2$: both $(\nu_1, i)$ and $(\nu_2, i)$ are emitted, splitting $I(\nu, i)$ consecutively at $\alpha(\nu, i) + |s^{(\nu_1)}_i|$;
  - for $g_\nu = e_1 + e_2$: only $(\nu_{\chi^{(\nu)}(i)}, i)$ is emitted, with the same interval $I(\nu, i)$;
  - for $g_\nu = e_1^{\mathit{op}}$: every $(\nu_1, r)$ with $r \in C^{(\nu)}_i$ is emitted, splitting $I(\nu, i)$ consecutively in order of $r$.

Notice that replacing $\vec{s}^{(\nu)}$ by any $\vec{s}' \in \mathcal{L}(g_\nu)$ differing from $\vec{s}^{(\nu)}$ only at a single index $i$ — while keeping all sequences outside $\mathcal{T}_\nu$, all $\chi$, and all $f$ unchanged — produces a valid word $w' \in \mathcal{L}(R \cdot e^\omega)$: if $(\nu, i)$ is emitted, $w'$ is obtained from $w_{\mathrm{diag}}$ solely by replacing the single factor $s^{(\nu)}_i$ on $I(\nu, i)$ with $s'_i$ (by immediate top-down induction on $\nu$).

### 3.3 Parity Uniqueness

Let $\pi_{\{b,c\}} : \Sigma^* \to \{b, c\}^*$ delete all occurrences of $a$, and set $p(z) := |\pi_{\{b,c\}}(z)| \bmod 2 \in \{0, 1\}$. For an emitted pair $(\nu, i)$, call $p(w_{\mathrm{diag}}[1..\alpha(\nu, i)])$ its **entering parity** and $p(w_{\mathrm{diag}}[1..\beta(\nu, i)])$ its **exiting parity** (where $w_{\mathrm{diag}}[1..0] = \varepsilon$).

**Lemma 4 (Unique Parity).** *Every node $\nu \in \mathcal{T}$ that has at least one emitted pair $(\nu, i)$ possesses constants $p_{\mathrm{in}}(\nu), p_{\mathrm{out}}(\nu) \in \{0, 1\}$ such that every emitted $(\nu, i)$ has entering parity $p_{\mathrm{in}}(\nu)$ and exiting parity $p_{\mathrm{out}}(\nu)$, and $p(s^{(\nu)}_r) = p_{\mathrm{in}}(\nu) \oplus p_{\mathrm{out}}(\nu)$ for **all** $r \in \mathbb{N}^+$ (emitted or not). Moreover, if $g_\nu = e_1^{\mathit{op}}$ ($\mathit{op} \in \{*, T\}$) and $\nu_1$ has at least one emitted pair, then $p_{\mathrm{in}}(\nu_1) = p_{\mathrm{out}}(\nu_1) = p_{\mathrm{in}}(\nu) = p_{\mathrm{out}}(\nu)$; likewise $p_{\mathrm{in}}(\nu_{\mathrm{root}}) = p_{\mathrm{out}}(\nu_{\mathrm{root}}) = p(u_0)$.*

*Proof.* First observe **constant parity-change**: if $(\nu, i_1)$ is emitted and $i_2 \in \mathbb{N}^+$ is arbitrary, apply Lemma 3 with $\rho(i_1) = i_2$ and $\rho(i) = i$ ($i \ne i_1$) to obtain $\vec{s}' = \rho^* \vec{s}^{(\nu)} \in \mathcal{L}(g_\nu)$. Writing $w_{\mathrm{diag}} = P \cdot s^{(\nu)}_{i_1} \cdot Q$ (with $P = w_{\mathrm{diag}}[1..\alpha(\nu, i_1)]$), the single-entry substitution gives $w' = P \cdot s^{(\nu)}_{i_2} \cdot Q \in \mathcal{L}(R \cdot e^\omega) \subseteq (a^* c a^* b)^\omega$. Since $\pi_{\{b,c\}}(w_{\mathrm{diag}}) = (cb)^\omega$ and $P s^{(\nu)}_{i_1}$ is finite, $Q$ contains a first $\{b, c\}$-letter $d$. Both $\pi_{\{b,c\}}(P s^{(\nu)}_{i_1}) d$ and $\pi_{\{b,c\}}(P s^{(\nu)}_{i_2}) d$ are prefixes of $(cb)^\omega$, where $c$ occurs at odd positions and $b$ at even positions; hence $|\pi_{\{b,c\}}(P s^{(\nu)}_{i_1})| \equiv |\pi_{\{b,c\}}(P s^{(\nu)}_{i_2})| \pmod 2$, so $p(s^{(\nu)}_{i_1}) = p(s^{(\nu)}_{i_2})$.

Next observe **non-doubling of odd-parity words**: if $P \cdot z \cdot Q \in (a^* c a^* b)^\omega$ and $P \cdot z \cdot z \cdot Q \in (a^* c a^* b)^\omega$ for finite $P, z$, then $p(z) = 0$. Otherwise $\pi_{\{b,c\}}(z)$ is nonempty; letting $d$ be its first letter, both $\pi_{\{b,c\}}(P) d$ and $\pi_{\{b,c\}}(P) \pi_{\{b,c\}}(z) d$ are prefixes of $(cb)^\omega$, forcing $|\pi_{\{b,c\}}(z)|$ to be even, a contradiction.

Now induct top-down on $\nu$:
- **Root $\nu_{\mathrm{root}}$:** Applying Lemma 3 to $\vec{v}$ with $\rho(1) = 1$ and $\rho(r) = r - 1$ ($r \ge 2$) yields $u_0 v_1 v_1 v_2 \dots \in \mathcal{L}(R \cdot e^\omega) \subseteq (a^* c a^* b)^\omega$. By non-doubling, $p(v_1) = 0$. By constant parity-change, $p(v_r) = 0$ for all $r \ge 1$. Hence every $(\nu_{\mathrm{root}}, r)$ enters and exits at parity $p(u_0)$.
- **$g_\nu = e_1 \cdot e_2$:** The emitted indices of $\nu_1$ and $\nu_2$ coincide with those of $\nu$. All emitted $(\nu_1, i)$ enter at $p_{\mathrm{in}}(\nu)$. By constant parity-change on $\nu_1$, $p(s^{(\nu_1)}_r) = \delta_1$ is constant over all $r \ge 1$, so $\nu_1$ exits at $q := p_{\mathrm{in}}(\nu) \oplus \delta_1$, and $\nu_2$ enters at $q$ and exits at $p_{\mathrm{out}}(\nu)$.
- **$g_\nu = e_1 + e_2$:** Each child $\nu_c$ having an emitted pair receives a subset of $\nu$'s emitted indices with the exact same intervals, hence inherits $p_{\mathrm{in}}(\nu_c) = p_{\mathrm{in}}(\nu)$ and $p_{\mathrm{out}}(\nu_c) = p_{\mathrm{out}}(\nu)$, and constant parity-change fixes $p(s^{(\nu_c)}_r)$ for all $r \ge 1$.
- **$g_\nu = e_1^{\mathit{op}}$ ($\mathit{op} \in \{*, T\}$):** Suppose $(\nu_1, r_0)$ is emitted, say $r_0 \in C^{(\nu)}_{t_0}$ with $(\nu, t_0)$ emitted. Apply Lemma 3 to $\vec{s}^{(\nu_1)}$ with $\rho(r) = r$ ($r \le r_0$), $\rho(r_0 + 1) = r_0$, $\rho(r) = r - 1$ ($r \ge r_0 + 2$), and define $f'(t) = f^{(\nu)}(t)$ for $t < t_0$ and $f'(t) = f^{(\nu)}(t) + 1$ for $t \ge t_0$. Then $f'$ is admissible for $\mathit{op}$ (since $f'(t) - f'(t-1) = f^{(\nu)}(t) - f^{(\nu)}(t-1)$ for all $t \ne t_0$), and the resulting sequence in $\mathcal{L}(g_\nu)$ differs from $\vec{s}^{(\nu)}$ only at index $t_0$, where the factor $s^{(\nu_1)}_{r_0}$ is replaced by $s^{(\nu_1)}_{r_0} s^{(\nu_1)}_{r_0}$. Thus $w_{\mathrm{diag}}$ with $s^{(\nu_1)}_{r_0}$ doubled lies in $(a^* c a^* b)^\omega$, so $p(s^{(\nu_1)}_{r_0}) = 0$ by non-doubling. By constant parity-change, $p(s^{(\nu_1)}_r) = 0$ for all $r \ge 1$. Therefore every emitted $(\nu_1, r)$ enters and exits at $p_{\mathrm{in}}(\nu)$, and $p_{\mathrm{out}}(\nu) = p_{\mathrm{in}}(\nu)$. $\square$

### 3.4 Extracting Complete Pure-$a^+$ Items

For $j \ge 1$, let $B_j$ be the interval of positions in $w_{\mathrm{diag}}$ occupied by the $j$-th block $a^{k_j} c a^{k_j} b$, split into $L_j$ (the first $a^{k_j}$, length $k_j$), the $j$-th $c$, $R_j$ (the second $a^{k_j}$, length $k_j$), and the $j$-th $b$. Fix $j_0 \ge 1$ such that $B_j \subseteq [|u_0|, \infty)$ for all $j \ge j_0$. Call a node $\mu \in \mathcal{T} \cup \{\nu_\omega\}$ an **iterator** if $\mu = \nu_\omega$ or $g_\mu = e_1^{\mathit{op}}$ ($\mathit{op} \in \{*, T\}$), and denote its unique child by $\mathrm{ch}(\mu)$.

**Lemma 5 (Pure-$a^+$ Witness Extraction).** *For every emitted $(\nu, i)$ with $\nu \in \mathcal{T}$ and every subinterval $A = [x, y) \subseteq I(\nu, i)$ with $y - x > 3^{|\mathcal{T}_\nu| - 1}$ and $w_{\mathrm{diag}}[x+1..y] \in a^+$, there exist an iterator $\mu \in \mathcal{T}_\nu$, an emitted chunk index $t$ of $\mu$, and $r \in C^{(\mu)}_t$ such that $s^{(\mathrm{ch}(\mu))}_r \in a^+$ and $I(\mathrm{ch}(\mu), r) \subseteq A$.*

*Proof.* By induction on $|\mathcal{T}_\nu|$. (Here $|[x, y)| := y - x$.)
- Leaf $\sigma$: $|A| \le |I(\nu, i)| = 1 = 3^0$, impossible.
- $g_\nu = e_1 + e_2$: $I(\nu, i) = I(\nu_{\chi^{(\nu)}(i)}, i)$ and $|\mathcal{T}_{\nu_{\chi^{(\nu)}(i)}}| \le |\mathcal{T}_\nu| - 1$; apply IH.
- $g_\nu = e_1 \cdot e_2$: splitting $A$ into $A_1 = A \cap I(\nu_1, i)$ and $A_2 = A \cap I(\nu_2, i)$, we have $|A_1| + |A_2| = |A| > 3^{|\mathcal{T}_{\nu_1}| + |\mathcal{T}_{\nu_2}|} > 3^{|\mathcal{T}_{\nu_1}| - 1} + 3^{|\mathcal{T}_{\nu_2}| - 1}$ (as $|\mathcal{T}_{\nu_1}|, |\mathcal{T}_{\nu_2}| \ge 1$), so IH applies to some $A_c$.
- $g_\nu = e_1^{\mathit{op}}$: $I(\nu, i)$ splits consecutively into $J_r = I(\nu_1, r)$ ($r \in C^{(\nu)}_i$). Let $r_{\min}$ and $r_{\max}$ be the smallest and largest $r \in C^{(\nu)}_i$ with $A \cap J_r \ne \emptyset$. If some $r$ with $r_{\min} < r < r_{\max}$ satisfies $J_r \ne \emptyset$, then $J_r \subseteq A$ and $s^{(\nu_1)}_r \in a^+$, so $(\mu, t, r) = (\nu, i, r)$ works. Otherwise $J_r = \emptyset$ for all $r \in (r_{\min}, r_{\max})$, so $|A| \le |A \cap J_{r_{\min}}| + |A \cap J_{r_{\max}}|$. Since $|A| > 3^{|\mathcal{T}_\nu| - 1} = 3 \cdot 3^{|\mathcal{T}_{\nu_1}| - 1} > 2 \cdot 3^{|\mathcal{T}_{\nu_1}| - 1}$, at least one of $|A \cap J_{r_{\min}}|$, $|A \cap J_{r_{\max}}|$ exceeds $3^{|\mathcal{T}_{\nu_1}| - 1}$, and IH applies. $\square$

For each $j \ge j_0$ and $A \in \{L_j, R_j\}$, we have $A \subseteq [|u_0|, \infty)$ and $|A| = k_j \ge K_0 = 3^{2^{|E|}} > 2 \cdot 3^{|\mathcal{T}| - 1}$. Applying the exact same boundary split to the intervals $I(\nu_{\mathrm{root}}, r)$ ($r \ge 1$) of $\nu_\omega$ — followed by Lemma 5 when a boundary intersection exceeds $3^{|\mathcal{T}| - 1}$ — yields triples $(\mu_L(j), t_L(j), r_L(j))$ and $(\mu_R(j), t_R(j), r_R(j))$ such that $\mu_L(j), \mu_R(j)$ are iterators in $\mathcal{T} \cup \{\nu_\omega\}$, $r_L(j) \in C^{(\mu_L(j))}_{t_L(j)}$ is emitted with $s^{(\mathrm{ch}(\mu_L(j)))}_{r_L(j)} \in a^+$ and $I(\mathrm{ch}(\mu_L(j)), r_L(j)) \subseteq L_j$, and symmetrically $r_R(j) \in C^{(\mu_R(j))}_{t_R(j)}$ is emitted with $s^{(\mathrm{ch}(\mu_R(j)))}_{r_R(j)} \in a^+$ and $I(\mathrm{ch}(\mu_R(j)), r_R(j)) \subseteq R_j$.

Partition the set of $T$-nodes of $\mathcal{T}$ whose child has at least one emitted pair into
$$
\mathcal{I}_L \;:=\; \bigl\{\tau \in \mathcal{T}_T \mid p_{\mathrm{in}}(\mathrm{ch}(\tau)) = 0\bigr\}, \qquad \mathcal{I}_R \;:=\; \bigl\{\tau \in \mathcal{T}_T \mid p_{\mathrm{in}}(\mathrm{ch}(\tau)) = 1\bigr\},
$$
where $\mathcal{T}_T$ is the set of nodes $\tau \in \mathcal{T}$ with $g_\tau$ of the form $e_1^T$. By Lemma 4, $\mathcal{I}_L \cap \mathcal{I}_R = \emptyset$. For every $j \ge j_0$:
- Every non-empty subinterval of $L_j$ is preceded by $j - 1$ copies of $c$ and $j - 1$ copies of $b$ (entering parity $0$), so if $\mu_L(j) \in \mathcal{T}_T$ then $\mu_L(j) \in \mathcal{I}_L$.
- Every non-empty subinterval of $R_j$ is preceded by $j$ copies of $c$ and $j - 1$ copies of $b$ (entering parity $1$), so if $\mu_R(j) \in \mathcal{T}_T$ then $\mu_R(j) \in \mathcal{I}_R$.

### 3.5 Disjoint Protection and Bottom-Up Inflation

For each $\tau \in \mathcal{I}_L$ and $t \in \mathbb{N}^+$, define $\mathrm{supp}(\tau, t) := \{j \ge j_0 \mid (\mu_L(j), t_L(j)) = (\tau, t)\}$; for each $\tau \in \mathcal{I}_R$ and $t \in \mathbb{N}^+$, define $\mathrm{supp}(\tau, t) := \{j \ge j_0 \mid (\mu_R(j), t_R(j)) = (\tau, t)\}$. Note two properties:
1. For every $(\tau, t)$, $\mathrm{supp}(\tau, t)$ is **finite**: if $(\tau, t)$ is not emitted it is empty; if $(\tau, t)$ is emitted, each $j \in \mathrm{supp}(\tau, t)$ has a nonempty subinterval of $B_j$ contained in the finite interval $I(\tau, t)$, and the $B_j$ are pairwise disjoint.
2. For every $\tau \in \mathcal{I}_L \cup \mathcal{I}_R$ and every $j \ge j_0$, $j$ belongs to $\mathrm{supp}(\tau, t)$ for **at most one** $t \in \mathbb{N}^+$.

Enumerate the countable set $\bigl\{(\tau, n, m) \mid \tau \in \mathcal{I}_L \cup \mathcal{I}_R,\; n \in N_i(f^{(\tau)}),\; m \in \mathbb{N}^+\bigr\}$ as $(\tau_1, n_1, m_1), (\tau_2, n_2, m_2), \dots$ (if $\mathcal{I}_L \cup \mathcal{I}_R = \emptyset$, take all $P_\tau = \emptyset$ and skip). Initialize finite sets $P_\tau := \emptyset$ and $F := \emptyset$. At step $s = 1, 2, \dots$: by property (2), only finitely many $t \in \mathbb{N}^+$ (at most $|F|$) satisfy $\mathrm{supp}(\tau_s, t) \cap F \ne \emptyset$. Since $n_s \in N_i(f^{(\tau_s)})$, infinitely many $t \in \mathbb{N}^+$ satisfy $f^{(\tau_s)}(t) - f^{(\tau_s)}(t-1) = n_s$. Pick one such $t_s \notin P_{\tau_s}$ with $\mathrm{supp}(\tau_s, t_s) \cap F = \emptyset$, and update $P_{\tau_s} \leftarrow P_{\tau_s} \cup \{t_s\}$ and $F \leftarrow F \cup \mathrm{supp}(\tau_s, t_s)$ (still finite by property (1)).

Let $P_\tau$ be the resulting union after all steps, and set
$$
S_L \;:=\; \bigcup_{\tau \in \mathcal{I}_L} \bigcup_{t \in P_\tau} \mathrm{supp}(\tau, t), \qquad S_R \;:=\; \bigcup_{\tau \in \mathcal{I}_R} \bigcup_{t \in P_\tau} \mathrm{supp}(\tau, t).
$$
By construction, $S_L \cap S_R = \emptyset$ (whenever a $t_s$ is added, its support is disjoint from $F$, which contains all supports added at earlier steps), and for every $\tau \in \mathcal{I}_L \cup \mathcal{I}_R$, every $n \in N_i(f^{(\tau)})$ occurs infinitely often as $f^{(\tau)}(t) - f^{(\tau)}(t-1)$ among $t \in P_\tau$.

Now, for each $j \ge j_0$, since $S_L \cap S_R = \emptyset$:
- if $j \notin S_L$, choose $(\mu_j, t_j, r_j) := (\mu_L(j), t_L(j), r_L(j))$;
- otherwise ($j \notin S_R$), choose $(\mu_j, t_j, r_j) := (\mu_R(j), t_R(j), r_R(j))$.

For distinct $j, j' \ge j_0$, the nonempty intervals $I(\mathrm{ch}(\mu_j), r_j) \subseteq B_j$ and $I(\mathrm{ch}(\mu_{j'}), r_{j'}) \subseteq B_{j'}$ are disjoint, so $(\mu_j, r_j) \ne (\mu_{j'}, r_{j'})$. Hence for every iterator $\mu \in \mathcal{T} \cup \{\nu_\omega\}$, the multiplicity function $\mathrm{mult}_\mu : \mathbb{N}^+ \to \mathbb{N}^+$ given by
$$
\mathrm{mult}_\mu(r) \;:=\; \begin{cases} j & \text{if } (\mu, r) = (\mu_j, r_j) \text{ for some } j \ge j_0, \\ 1 & \text{otherwise} \end{cases}
$$
is well-defined and takes values in $\mathbb{N}^+$.

Define modified sequences $\vec{\tilde{s}}^{(\nu)} \in \mathcal{L}(g_\nu)$ bottom-up for all $\nu \in \mathcal{T}$:
- Leaf $g_\nu = \sigma$: $\tilde{s}^{(\nu)}_i := \sigma$.
- $g_\nu = e_1 \cdot e_2$: $\tilde{s}^{(\nu)}_i := \tilde{s}^{(\nu_1)}_i \tilde{s}^{(\nu_2)}_i \in \Sigma^*$; by IH, $\vec{\tilde{s}}^{(\nu)} \in \mathcal{L}(e_1 \cdot e_2)$.
- $g_\nu = e_1 + e_2$: $\tilde{s}^{(\nu)}_i := \tilde{s}^{(\nu_{\chi^{(\nu)}(i)})}_i$; by IH, $\vec{\tilde{s}}^{(\nu)} \in \mathcal{L}(e_1 + e_2)$.
- Iterator $g_\nu = e_1^{\mathit{op}}$ ($\mathit{op} \in \{*, T\}$) with child $\nu_1$: set $h_\nu(0) = 1$, $h_\nu(r) = h_\nu(r-1) + \mathrm{mult}_\nu(r)$, and let $\rho_\nu : \mathbb{N}^+ \to \mathbb{N}^+$ map each $q \in \{h_\nu(r-1), \dots, h_\nu(r)-1\}$ to $r$. Since $\mathrm{mult}_\nu(r) \in \mathbb{N}^+$, $\rho_\nu$ is surjective and finite-to-one, so $\vec{z} := \rho_\nu^* \vec{\tilde{s}}^{(\nu_1)} \in \mathcal{L}(e_1)$ by Lemma 3 and IH. Set $\tilde{f}^{(\nu)}(t) := h_\nu(f^{(\nu)}(t) - 1)$ for $t \in \mathbb{N}$. Then $\tilde{f}^{(\nu)}(0) = 1$, $\tilde{f}^{(\nu)}$ is nondecreasing and unbounded (as $h_\nu$ is strictly increasing and $f^{(\nu)}$ is nondecreasing and unbounded), and its $t$-th chunk is
  $$
  \tilde{s}^{(\nu)}_t \;=\; \prod_{q = \tilde{f}^{(\nu)}(t-1)}^{\tilde{f}^{(\nu)}(t) - 1} z_q \;=\; \prod_{r \in C^{(\nu)}_t} \bigl(\tilde{s}^{(\nu_1)}_r\bigr)^{\mathrm{mult}_\nu(r)},
  $$
  with exponent $\tilde{f}^{(\nu)}(t) - \tilde{f}^{(\nu)}(t-1) = \sum_{r \in C^{(\nu)}_t} \mathrm{mult}_\nu(r)$. If $\mathit{op} = T$:
  - if $\nu \notin \mathcal{I}_L \cup \mathcal{I}_R$, then $\nu$ has no emitted child items, so $\mathrm{mult}_\nu \equiv 1$ and $\tilde{f}^{(\nu)} = f^{(\nu)}$;
  - if $\nu \in \mathcal{I}_L \cup \mathcal{I}_R$, then for every $t \in P_\nu$ no $r \in C^{(\nu)}_t$ equals $r_j$ with $\mu_j = \nu$ (since the chunks $C^{(\nu)}_{t'}$ partition $\mathbb{N}^+$, $r_j \in C^{(\nu)}_t$ forces $t_j = t$, hence $j \in \mathrm{supp}(\nu, t)$, contradicting $j \notin S_L$ if $\nu \in \mathcal{I}_L$ or $j \notin S_R$ if $\nu \in \mathcal{I}_R$). Thus $\tilde{f}^{(\nu)}(t) - \tilde{f}^{(\nu)}(t-1) = |C^{(\nu)}_t| = f^{(\nu)}(t) - f^{(\nu)}(t-1)$ for all $t \in P_\nu$, so $N_i(\tilde{f}^{(\nu)}) \supseteq N_i(f^{(\nu)})$ is infinite.

  Hence $\vec{\tilde{s}}^{(\nu)} \in \mathcal{L}(g_\nu)$ in all cases.

Finally, apply Lemma 3 to $\vec{\tilde{s}}^{(\nu_{\mathrm{root}})} \in \mathcal{L}(e)$ with the analogous surjective finite-to-one stuttering map $\rho_{\nu_\omega}$ induced by $\mathrm{mult}_{\nu_\omega}$ to obtain $\vec{\tilde{v}} \in \mathcal{L}(e)$, and set
$$
w' \;:=\; u_0 \cdot \prod_{r=1}^{\infty} \bigl(\tilde{s}^{(\nu_{\mathrm{root}})}_r\bigr)^{\mathrm{mult}_{\nu_\omega}(r)} \;\in\; \mathcal{L}(R \cdot e^\omega) \;\subseteq\; L_0.
$$

### 3.6 Contradiction: $w' \notin L_0$

For two finite words $w, \tilde{w} \in \Sigma^*$, write $w \preceq \tilde{w}$ if $w = a^{e_0} d_1 a^{e_1} \cdots d_m a^{e_m}$ and $\tilde{w} = a^{\tilde{e}_0} d_1 a^{\tilde{e}_1} \cdots d_m a^{\tilde{e}_m}$ for the same $m \ge 0$, the same letters $d_1, \dots, d_m \in \{b, c\}$, and integers $0 \le e_\ell \le \tilde{e}_\ell$ for all $0 \le \ell \le m$. Note that $\preceq$ is preserved by concatenation, and if $s \in a^*$ with $s \preceq \tilde{s}$, then $\tilde{s} \in a^{|\tilde{s}|}$ with $|\tilde{s}| \ge |s|$, so $s \preceq \tilde{s}^k$ for every $k \in \mathbb{N}^+$.

Since $\mathrm{mult}_\nu(r) > 1$ implies $s^{(\mathrm{ch}(\nu))}_r \in a^+$, immediate bottom-up induction on $\nu \in \mathcal{T}$ shows
$$
s^{(\nu)}_i \;\preceq\; \tilde{s}^{(\nu)}_i \qquad \text{for all } \nu \in \mathcal{T} \text{ and all } i \in \mathbb{N}^+.
$$
Therefore, at the root, $\pi_{\{b,c\}}\bigl((\tilde{s}^{(\nu_{\mathrm{root}})}_r)^{\mathrm{mult}_{\nu_\omega}(r)}\bigr) = \pi_{\{b,c\}}(v_r)$ for every $r \ge 1$. Because $\pi_{\{b,c\}}(w_{\mathrm{diag}}) = (cb)^\omega$, we obtain $w' = \prod_{j=1}^\infty a^{x'_j} c a^{y'_j} b$ with finite $a$-run lengths $x'_j, y'_j \in \mathbb{N}$ (each $\{b, c\}$-gap in $w_{\mathrm{diag}}$ intersects only finitely many $v_r$).

Number the consecutive $\{b, c\}$-gaps of $w_{\mathrm{diag}}$ as $0, 1, 2, \dots$ (so gap $2j - 2$ is $L_j$, contributing $x_j$ in $w_{\mathrm{diag}}$ and $x'_j$ in $w'$, and gap $2j - 1$ is $R_j$, contributing $y_j$ in $w_{\mathrm{diag}}$ and $y'_j$ in $w'$). For each emitted $(\nu, i)$, if $w_{\mathrm{diag}}[1..\alpha(\nu, i)]$ contains $M$ letters from $\{b, c\}$ and $\tilde{s}^{(\nu)}_i = a^{\tilde{e}_0} d_1 \cdots d_m a^{\tilde{e}_m}$ (with $s^{(\nu)}_i \preceq \tilde{s}^{(\nu)}_i$), write $\widetilde{\mathrm{gap}}(\nu, i; g) := \tilde{e}_{g - M}$ if $M \le g \le M + m$, and $0$ otherwise. By bottom-up inspection:
- $\widetilde{\mathrm{gap}}(\nu, i; g) = \widetilde{\mathrm{gap}}(\nu_1, i; g) + \widetilde{\mathrm{gap}}(\nu_2, i; g)$ for $g_\nu = e_1 \cdot e_2$;
- $\widetilde{\mathrm{gap}}(\nu, i; g) = \widetilde{\mathrm{gap}}(\nu_{\chi^{(\nu)}(i)}, i; g)$ for $g_\nu = e_1 + e_2$;
- $\widetilde{\mathrm{gap}}(\nu, i; g) = \sum_{r \in C^{(\nu)}_i} \mathrm{mult}_\nu(r) \cdot \widetilde{\mathrm{gap}}(\nu_1, r; g)$ for $g_\nu = e_1^{\mathit{op}}$ (whenever $\mathrm{mult}_\nu(r) > 1$, $\tilde{s}^{(\nu_1)}_r \in a^+$ spans only a single gap $g$, so raising it to $\mathrm{mult}_\nu(r)$ scales that single gap by $\mathrm{mult}_\nu(r)$);
- the length of gap $g$ in $w'$ is at least $\sum_{r=1}^\infty \mathrm{mult}_{\nu_\omega}(r) \cdot \widetilde{\mathrm{gap}}(\nu_{\mathrm{root}}, r; g)$.

Fix any $j \ge j_0$, and let $g_j := 2j - 2$ if $j \notin S_L$ (side $L$) and $g_j := 2j - 1$ otherwise (side $R$). Since $s^{(\mathrm{ch}(\mu_j))}_{r_j} \in a^+$ lies inside gap $g_j$ and $s^{(\mathrm{ch}(\mu_j))}_{r_j} \preceq \tilde{s}^{(\mathrm{ch}(\mu_j))}_{r_j}$, we have
$$
\widetilde{\mathrm{gap}}(\mathrm{ch}(\mu_j), r_j; g_j) \;\ge\; |s^{(\mathrm{ch}(\mu_j))}_{r_j}| \;\ge\; 1.
$$
Since $\mathrm{mult}_{\mu_j}(r_j) = j$, $\mathrm{mult}_\mu \ge 1$ everywhere, and all terms are nonnegative, walking up the unique path in $\mathcal{T} \cup \{\nu_\omega\}$ from $(\mathrm{ch}(\mu_j), r_j)$ to $\nu_\omega$ gives that the length of gap $g_j$ in $w'$ is at least $j$. Hence either $x'_j \ge j$ (if $g_j = 2j - 2$) or $y'_j \ge j$ (if $g_j = 2j - 1$), and in both cases
$$
x'_j + y'_j \;\ge\; j \qquad \text{for all } j \ge j_0.
$$
Consequently, for every $n \in \mathbb{N}$, at most $\max(j_0 - 1, n)$ indices $j \in \mathbb{N}^+$ satisfy $x'_j + y'_j = n$. Thus no integer occurs infinitely often in $(x'_j + y'_j)_{j \ge 1}$, so $w' \notin L_0$ — contradicting $w' \in \mathcal{L}(R \cdot e^\omega) \subseteq L_0$. $\square$

---

## 4. Computational Sanity Check

See [verify.py](verify.py) (zero-float, pure Python stdlib), which verifies:
1. The transition table, determinism, $\epsilon$-freeness, and $\mathit{no\_op}$ constraint of $\mathcal{A}$, plus exact `v_i[1]` / `InfCheck` (both formal `v_i[1]=n & v_{i+1}[1]=0` and `check`-only) traces on words in $L_0$, words with $x_j = 0$ infinitely often, words with $x_j + y_j \to \infty$, and words in $(a^* c a^* b)^* a^\omega \cup (a^* c a^* b)^* a^* c a^\omega$ or with forbidden transitions.
2. Lemma 3's chunk-lifting identity on randomized/exhaustive finite-to-one cofinite-range maps $\rho$ and arbitrary chunk functions $f$ (including empty chunks $L_m = 0$).
3. The greedy disjoint-protection + bottom-up inflation construction on concrete nested $T$-regular expressions (including $(a^T c a^T b)^\omega$, $((a + c a^T b)^T)^\omega$, and $(a^T c (a + b a^T c)^T a^T b)^\omega$), confirming that protected $T$-chunk exponents are preserved, $\pi_{\{b,c\}}$ is unchanged, and $x'_j + y'_j \ge j$ for all $j \ge j_0$.
