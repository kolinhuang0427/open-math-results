# Disproof of the Section 9.2 Conjecture at $i = \omega_1$ for Countably Branching Systems

- **Target:** [TARGET.md](TARGET.md) — Paul Blain Levy, *"A Ghost at $\omega_1$"*, *Logical Methods in Computer Science*, Vol. 14(3:4), pp. 1–27, 2018 (submitted `2017-01-02`, published `2018-07-26`; `doi:10.23638/LMCS-14(3:4)2018`; VoR PDF SHA-256 `84784139a143ffffcc930174b1d8c1b3ef2df122f744851c0f89a64348a94b0a`).
- **Location:** **Section 9.2** (*Saturation*), **PDF p. 25** (immediately following Proposition 9.4 on PDF p. 24). (Note: `TARGET.md` records `"Section 9.2 / 9.3 boundary"`; in the compiled VoR PDF the conjecture concludes Section 9.2 on p. 25.)
- **Result:** **FALSE (disproof in ZFC, matching the paper's ambient foundations).** The saturation property of Proposition 9.4 **does** hold at $i = \omega_1$ for **every** $a \in \nu^{(\omega_1)}\mathcal{P}$ (in particular, every $a \in \nu^{(\omega_1)}\mathcal{P}_c$) and **every** countably branching pointed transition system $x$ — in fact, yielding a $\to_{\omega_1}$-successor $y$ of $a$ that is **fully bisimilar** to $x$ ($y \sim x$, and hence $y \sim_{\omega_1} x$). The same proof generalizes directly to every uncountable regular cardinal $\kappa$ and every $< \kappa$-branching pointed system $x$ (Corollary below).
- **Scope:** This refutes the Section 9.2 conjecture (p. 25) for all countably branching $x$ (and arbitrarily branching $a \in \nu^{(\omega_1)}\mathcal{P}$ or $a \in \nu^{(\omega_1)}\mathcal{P}_c$, with arbitrarily branching successors $y$). The unrestricted question of whether Proposition 9.4 holds at $i = \omega_1$ when **$x$ is uncountably branching** remains **open** and is not claimed here.

---

## 1. Exact Statement and Preliminaries

We work in ZFC (matching Levy's ambient set theory; cf. Proposition 8.18, p. 23) and recall the exact definitions from the paper:

- **Transition systems and subsystems (Section 2.1, p. 3):** An (unlabelled) transition system is a pair $M = (X, \to)$ where $X$ is a set and $\to \subseteq X \times X$; when $u \to v$, $v$ is a *successor* of $u$. A subset $U \subseteq X$ is a *subsystem* if $u \in U$ and $u \to v$ imply $v \in U$. A *pointed system* $(M, x)$ consists of a transition system $M = (X, \to)$ and $x \in X$ (often written simply as $x$).
- **Cardinals and branching (Section 2.2, pp. 3–4):** Cardinals are identified with their least ordinals ($\aleph_0 = \omega$, $\aleph_1 = \omega_1$). $\mathcal{P}_{<\kappa}$ sends a set to its $< \kappa$-sized subsets, with $\mathcal{P}_c = \mathcal{P}_{<\aleph_1}$ and $\mathcal{P} = \mathcal{P}_{<\infty}$. A pointed system $(M, x)$ is *$< \kappa$-branching* (*countably branching* when $\kappa = \aleph_1 = \omega_1$) if $x \to^* u$ implies $u$ has $< \kappa$-many successors.
- **Proposition 2.1 (p. 4):** For an infinite regular cardinal $\kappa$ and a $< \kappa$-sized set $A$, any decreasing sequence of subsets $(X_i)_{i < \kappa}$ is eventually constant.
- **Bisimilarity approximants (Section 2.3, p. 4):** The decreasing sequence $(\sim_i)_{i \in \mathrm{Ord}}$ of equivalence relations on pointed systems is defined by:
  - $u \sim_0 v$ always ($0$ is deemed a limit ordinal);
  - for a limit ordinal $i$, $u \sim_i v$ iff $u \sim_j v$ for all $j < i$;
  - for a successor ordinal $i + 1$, $u \sim_{i+1} v$ iff every $u \to u'$ has $v \to v'$ with $u' \sim_i v'$, and vice versa.
  Full *bisimilarity* is $u \sim v$ iff $u \sim_i v$ for all $i \in \mathrm{Ord}$. By **Proposition 2.4(1)** (p. 4), for $< \kappa$-branching $x$ and any $y$, $x \sim y$ iff $x \sim_i y$ for all $i < \kappa$. (In particular, for countably branching $x$, $y \sim_{\omega_1} x \iff y \sim x$.)
- **Final chain as a transition system (Definitions 4.1–4.2 and Propositions 4.4, 4.12, pp. 9, 11):** For any limit ordinal $i$, $\mathrm{pred}(i) = i$, so $(\nu^{(i)}\mathcal{P}, \to_i)$ is a set-sized transition system (with $a \to_i b$ iff $b_j \in a_{j+1}$ for all $j < i$). By **Proposition 4.4** (p. 9), if $a \in \nu^{(i)}\mathcal{P}_{<\kappa}$ and $a \to_i b$, then $b \in \nu^{(i)}\mathcal{P}_{<\kappa}$, so $(\nu^{(i)}\mathcal{P}_{<\kappa}, \to_i)$ is a subsystem of $(\nu^{(i)}\mathcal{P}, \to_i)$. (Note: by **Proposition 4.12**, p. 11, $\nu^{(\omega_1)}\mathcal{P}_c$ is not countably branching — an element $a \in \nu^{(\omega_1)}\mathcal{P}_c$ can have $\aleph_1$-many $\to_{\omega_1}$-successors.)

**Proposition 9.4** (PDF p. 24, verbatim):

> Let $i$ be a $\kappa$-extensible (e.g. countable) limit. For any $a \in \nu^{(i)}\mathcal{P}$ and pointed system $x$, if for all $j < i$, $a$ has a $\to_i$-successor $y$ such that $y \sim_j x$, then $a$ has a $\to_i$-successor $y$ such that $y \sim_i x$.

**Conjecture** (Section 9.2, PDF p. 25, verbatim):

> It is not known whether this property holds in the case $i = \omega_1$. We conjecture that it does not, even in the case where $a \in \nu^{(\omega_1)}\mathcal{P}_c$ and $x$ is countably branching.

*(Note: In the antecedent, the $\to_{\omega_1}$-successor $y$ may depend on $j < \omega_1$ and need not be countably branching. A dead ghost — an element with no $\to_{\omega_1}$-successors — satisfies the implication vacuously.)*

---

## 2. Theorem and Complete Proof

**Theorem.** In ZFC, let $a \in \nu^{(\omega_1)}\mathcal{P}$ (in particular, any $a \in \nu^{(\omega_1)}\mathcal{P}_c$) and let $(M, x)$ be any countably branching pointed transition system. If for every ordinal $j < \omega_1$ there exists a $\to_{\omega_1}$-successor $y$ of $a$ such that $y \sim_j x$, then there exists a $\to_{\omega_1}$-successor $y$ of $a$ such that $y \sim x$ (and hence $y \sim_{\omega_1} x$).

*(When $a \in \nu^{(\omega_1)}\mathcal{P}_c$, Proposition 4.4 guarantees that this $\to_{\omega_1}$-successor $y$ belongs to the subsystem $(\nu^{(\omega_1)}\mathcal{P}_c, \to_{\omega_1})$.)*

### Proof

#### Step 1: Countable reachable subsystem

Write $M = (X, \to)$. Define $R_0 := \{x\}$, $R_{n+1} := \{u' \in X \mid (\exists u \in R_n)\, u \to u'\}$ for $n \in \mathbb{N}_0$, and
$$R(x) := \bigcup_{n \in \mathbb{N}_0} R_n = \{u \in X \mid x \to^* u\}.$$
Every $u \in R(x)$ is reachable from $x$ and therefore has countably many (i.e., $< \aleph_1$) successors in $M$, since $(M, x)$ is countably branching. By induction on $n$ (using countable choice $\mathsf{AC}_\omega$, i.e., a countable union of countable sets is countable), each $R_n$ is countable, and one further application of $\mathsf{AC}_\omega$ yields that $R(x)$ is countable. Hence
$$A := R(x) \times R(x)$$
is countable, i.e., $|A| < \aleph_1 = \omega_1$.

Moreover, $R(x)$ is closed under $\to$ and is therefore a subsystem of $M$ (Section 2.1, p. 3). Consequently, the inclusion $R(x) \hookrightarrow M$ is an embedding of transition systems, so for every ordinal $k$ and all $u, v \in R(x)$, the relation $u \sim_k v$ holds in $R(x)$ if and only if it holds in $M$ (immediate by transfinite induction on $k$).

#### Step 2: Stabilization of $\sim_k$ on $A$ below $\omega_1$

For each ordinal $k$, define
$$E_k := \{(u, v) \in A \mid u \sim_k v\}.$$
Because $(\sim_k)_{k \in \mathrm{Ord}}$ is decreasing, $(E_k)_{k < \omega_1}$ is a decreasing sequence of subsets of the $< \omega_1$-sized set $A$. Since $\kappa = \omega_1$ is an infinite regular cardinal in ZFC, **Proposition 2.1** (p. 4) yields a countable ordinal $\gamma < \omega_1$ such that $E_k = E_\gamma$ for all ordinals $k$ with $\gamma \le k < \omega_1$. Since $\gamma + 1 < \omega_1$, we have in particular
$$E_{\gamma + 1} = E_\gamma.$$

#### Step 3: Critical index $j_0 = \gamma + \omega < \omega_1$

Define the ordinal sum $j_0 := \gamma + \omega$. Because both $\gamma$ and $\omega$ are countable, $j_0$ is a countable limit ordinal ($j_0 < \omega_1$), and $\gamma + m < j_0$ holds for every $m \in \mathbb{N}_0$.

#### Step 4: Single-index rigidity lemma

**Claim.** For **every** pointed transition system $(N, y)$ (of arbitrary cardinality and branching degree), if $y \sim_{\gamma + \omega} x$, then $y \sim x$.

*Proof of Claim.* Let $R(y) := \{w \in N \mid y \to^* w\}$ be the reachable subsystem of $N$ (again closed under $\to$, so $\sim_k$ agrees between $R(y)$ and $N$ for all ordinals $k$). Define the relation $S \subseteq R(x) \times R(y)$ by
$$u \mathrel{S} w \iff u \sim_\gamma w.$$
Because $\gamma < \gamma + \omega$ and $\gamma + \omega$ is a limit ordinal, $y \sim_{\gamma + \omega} x$ implies $y \sim_\gamma x$, so $(x, y) \in S$.

We first show that every pair $(u, w) \in S$ satisfies $u \sim_{\gamma + 1} w$. Fix $(u, w) \in S$. Since $w \in R(y)$, there exist $n \in \mathbb{N}_0$ and a finite directed path
$$y = w_0 \to w_1 \to \dots \to w_n = w$$
in $R(y)$. Because $\gamma + (n + 1) < \gamma + \omega$ and $\gamma + \omega$ is a limit ordinal, $y \sim_{\gamma + \omega} x$ implies $w_0 \sim_{\gamma + (n+1)} v_0$, where $v_0 := x \in R(x)$. We construct by finite induction on $t = 0, \dots, n$ elements $v_t \in R(x)$ such that
$$w_t \sim_{\gamma + (n + 1 - t)} v_t.$$
The base case $t = 0$ holds. For $0 \le t < n$, we have $n + 1 - t = (n - t) + 1$ with $n - t \in \mathbb{N}$, so $\gamma + (n + 1 - t) = (\gamma + (n - t)) + 1$ is a successor ordinal. Since $w_t \to w_{t+1}$ and $w_t \sim_{(\gamma + (n - t)) + 1} v_t$, the definition of $\sim_{(\gamma + (n - t)) + 1}$ yields some $v_{t+1}$ with $v_t \to v_{t+1}$ and $w_{t+1} \sim_{\gamma + (n - t)} v_{t+1}$. Because $R(x)$ is closed under $\to$, we have $v_{t+1} \in R(x)$. At $t = n$, this gives $v_n \in R(x)$ such that $w \sim_{\gamma + 1} v_n$.

Since $\sim_{\gamma + 1} \subseteq {\sim_\gamma}$, we have $w \sim_\gamma v_n$. Combined with $u \sim_\gamma w$ (as $(u, w) \in S$) and transitivity of $\sim_\gamma$, this yields $u \sim_\gamma v_n$. Because $u, v_n \in R(x)$, we have $(u, v_n) \in E_\gamma = E_{\gamma + 1}$ (Step 2), hence $u \sim_{\gamma + 1} v_n$. By symmetry and transitivity of $\sim_{\gamma + 1}$, we conclude $u \sim_{\gamma + 1} w$.

We now prove by transfinite induction on $\alpha \in \mathrm{Ord}$ that $u \sim_\alpha w$ for every $(u, w) \in S$:
- *Limit ordinal $\alpha$ (including $\alpha = 0$):* For every $\beta < \alpha$, the induction hypothesis gives $u \sim_\beta w$, hence $u \sim_\alpha w$.
- *Successor ordinal $\alpha = \beta + 1$:* Let $(u, w) \in S$. By the preceding paragraph, $u \sim_{\gamma + 1} w$.
  - For every successor $u \to u'$ (automatically $u' \in R(x)$), $u \sim_{\gamma + 1} w$ yields a successor $w \to w'$ (automatically $w' \in R(y)$) with $u' \sim_\gamma w'$, i.e., $(u', w') \in S$; the induction hypothesis then gives $u' \sim_\beta w'$.
  - Symmetrically, for every successor $w \to w'$ (automatically $w' \in R(y)$), $u \sim_{\gamma + 1} w$ yields a successor $u \to u'$ (automatically $u' \in R(x)$) with $u' \sim_\gamma w'$, i.e., $(u', w') \in S$; the induction hypothesis then gives $u' \sim_\beta w'$.
  Therefore $u \sim_{\beta + 1} w$.

Applying this to $(x, y) \in S$ yields $x \sim_\alpha y$ for every $\alpha \in \mathrm{Ord}$, i.e., $y \sim x$. *(Equivalently, $S$ is a bisimulation between $R(x)$ and $R(y)$ containing $(x, y)$.)* $\square$

#### Step 5: Conclusion

Applying the hypothesis of the Theorem at the single ordinal $j = j_0 = \gamma + \omega < \omega_1$ yields a $\to_{\omega_1}$-successor $y$ of $a$ in $(\nu^{(\omega_1)}\mathcal{P}, \to_{\omega_1})$ (and in $(\nu^{(\omega_1)}\mathcal{P}_c, \to_{\omega_1})$ whenever $a \in \nu^{(\omega_1)}\mathcal{P}_c$, by Proposition 4.4) such that $y \sim_{\gamma + \omega} x$. By Step 4, $y \sim x$, and in particular $y \sim_{\omega_1} x$. $\square$

*(Remark on the Choice used: Step 1 uses $\mathsf{AC}_\omega$, and Step 2 uses the regularity of $\omega_1$ via Proposition 2.1; Steps 3–5 use no Axiom of Choice at all — the pullback in Step 4 chooses only finitely many elements $v_1, \dots, v_n$ by ordinary induction, and Step 5 instantiates the hypothesis at a single ordinal $j_0$.)*

---

## 3. Remarks and Generalization

- **Generalization to uncountable regular cardinals:** The exact same proof establishes Proposition 9.4 at $i = \kappa$ for **every uncountable regular cardinal $\kappa$**, every $a \in \nu^{(\kappa)}\mathcal{P}$ (including $a \in \nu^{(\kappa)}\mathcal{P}_{<\kappa}$, with $y \in \nu^{(\kappa)}\mathcal{P}_{<\kappa}$ by Proposition 4.4), and every $< \kappa$-branching pointed system $x$:
  - since $\kappa$ is infinite and regular with $\mathrm{cf}(\kappa) = \kappa > \omega$, induction gives $|R_n| < \kappa$ for all $n \in \mathbb{N}_0$, hence $|R(x)| < \kappa$, and since $\kappa$ is an infinite cardinal, $|A| = |R(x) \times R(x)| < \kappa$;
  - Proposition 2.1 gives $\gamma < \kappa$ with $E_{\gamma + 1} = E_\gamma$;
  - $|\gamma + \omega| \le \max(|\gamma|, \aleph_0) < \kappa$, so $j_0 := \gamma + \omega < \kappa$;
  - Steps 4–5 apply verbatim, yielding a $\to_\kappa$-successor $y$ of $a$ with $y \sim x$ (and hence $y \sim_\kappa x$).
- **Necessity of the $+\omega$ shift:** No finite shift $\gamma + m$ ($m \in \mathbb{N}_0$) suffices in Step 4. For example, let $x$ be a $1$-cycle ($x \to x$), so $R(x) = \{x\}$ and $E_0 = E_1$, giving $\gamma = 0$. For any $m \in \mathbb{N}_0$, let $y_m$ be the initial vertex of a directed chain $w_0 \to w_1 \to \dots \to w_m$ of length $m$ ending at a deadlocked vertex $w_m$. Then $y_m \sim_m x$ holds (by induction, $w_t \sim_{m-t} x$ for $0 \le t \le m$), yet $y_m \not\sim_{m+1} x$ (since $w_m \not\sim_1 x$) and hence $y_m \not\sim x$. (For the deadlocked system $x = 0$, $\gamma = 0$ and $j_0 = \omega$ likewise works: $y \sim_\omega 0 \implies y \sim_1 0 \implies y$ has no successors $\implies y \sim 0$.)

---

## 4. Scope and Methodological Notes

- **What is disproved:** Levy's Section 9.2 conjecture (*LMCS* **14**(3:4), PDF p. 25) in ZFC, for every $a \in \nu^{(\omega_1)}\mathcal{P}$ (including $a \in \nu^{(\omega_1)}\mathcal{P}_c$) and every countably branching pointed system $x$, strengthening the conclusion to full bisimilarity $y \sim x$.
- **What remains open:** Whether Proposition 9.4 holds at $i = \omega_1$ for **uncountably branching** pointed systems $x$ (either for all $a \in \nu^{(\omega_1)}\mathcal{P}$ or restricted to $a \in \nu^{(\omega_1)}\mathcal{P}_c$) remains **open**.
- **Verification status:** This proof has not been formalized in a proof assistant (such as Lean 4) and has not undergone external peer review. Every definition and proposition invoked from Levy (Sections 2.1–2.3, Proposition 2.1, Proposition 2.4(1), Definitions 4.1–4.2, Proposition 4.4, Proposition 4.12, Proposition 8.18, Proposition 9.4, and Section 9.2) was checked directly against the compiled published VoR PDF of `doi:10.23638/LMCS-14(3:4)2018`. Background references cited in that paper (such as [ALM+15], [BM96], [FH89], [Jec03], and [LR96]) were not re-read in full here.
