# Proof: 2EXPTIME-Completeness of AE-LTL Planning for All Canonical Path Quantifiers Except $E$

## Main Theorem

Let $\alpha \in \{A,\, AE,\, EA,\, AEA,\, EAE,\, (AE)^\omega,\, (EA)^\omega\}$ be any of the seven canonical path quantifiers of Pistore & Vardi (2007, Theorem 9) other than $E$.

1. **(Upper bound, Lemma 19 of Pistore & Vardi 2007).** For every fixed planning domain $D$, deciding whether there exists a plan for $g = \alpha.\phi$ on $D$ is in `2EXPTIME` (time $2^{2^{O(|\phi|)}}$).
2. **(Lower bound).** There exists a fixed 6-state, 3-action planning domain $D'_{\mathrm{bin}}$ (over 3 atomic propositions $\{p_0, p_1, p_2\}$) such that, for every canonical $\alpha \ne E$, deciding whether there exists a plan for $g = \alpha.\psi$ on $D'_{\mathrm{bin}}$ is `2EXPTIME`-hard—even when $\psi$ is restricted to `Safety-LTL` ($\mathrm{LTL}[\mathbf{X}, \mathbf{R}]$ in NNF).

Moreover, the same reset construction reduces `Safety-LTL` realizability over infinite traces on any alphabet $\Sigma$ to planning for $\alpha.\psi$ on Theorem 20's domain $D$ augmented with one `reset` state, for all seven canonical $\alpha \ne E$ simultaneously.

---

## 1. Preliminaries and Syntax

We follow Definitions 4–16 of Pistore & Vardi (2007):

- An LTL formula over atomic propositions $\mathrm{Prop}$ is built from $q \in \mathrm{Prop}$, $\neg$, $\land$, $\mathbf{X}$, $\mathbf{U}$, with derived operators $\lor$, $\top$, $\bot$, $\mathbf{F}\,\varphi := \top\,\mathbf{U}\,\varphi$, $\mathbf{G}\,\varphi := \neg\mathbf{F}\,\neg\varphi$, and **release** $\varphi_1\,\mathbf{R}\,\varphi_2 := \neg(\neg\varphi_1\,\mathbf{U}\,\neg\varphi_2)$.
- **`coSafety-LTL`** ($\mathrm{LTL}[\mathbf{X}, \mathbf{U}]$) is the set of LTL formulas in negation normal form (NNF) built from $\{\top, \bot\} \cup \{q, \neg q : q \in \mathrm{Prop}\}$ using $\land, \lor, \mathbf{X}, \mathbf{U}$.
- **`Safety-LTL`** ($\mathrm{LTL}[\mathbf{X}, \mathbf{R}]$) is the set of LTL formulas in NNF built from $\{\top, \bot\} \cup \{q, \neg q : q \in \mathrm{Prop}\}$ using $\land, \lor, \mathbf{X}, \mathbf{R}$. Pushing $\neg$ to literals gives a linear-size bijection between `coSafety-LTL` and `Safety-LTL` (with $\neg(\varphi_1\,\mathbf{U}\,\varphi_2) \equiv \neg\varphi_1\,\mathbf{R}\,\neg\varphi_2$, $\neg\mathbf{X}\,\varphi \equiv \mathbf{X}\,\neg\varphi$, $\neg\top \equiv \bot$, $\neg\bot \equiv \top$).
- A set $L \subseteq (2^{\mathrm{Prop}})^\omega$ is a **safety language** if for every infinite word $w \notin L$, there exists a finite prefix $u = w[0, m]$ ($m \ge 0$) such that no infinite extension $u \cdot v$ ($v \in (2^{\mathrm{Prop}})^\omega$) belongs to $L$. Every formula in `Safety-LTL` defines a safety language (equivalently, every formula in `coSafety-LTL` defines a co-safety language: if $w \models \theta$, some finite prefix $w[0, m]$ forces $w[0, m] \cdot v \models \theta$ for all $v$). For completeness, we verify this directly for `coSafety-LTL` by structural induction:
  - $q, \neg q, \top, \bot$: $m = 0$ suffices.
  - $\theta_1 \land \theta_2$: take $m = \max(m_1, m_2)$; $\theta_1 \lor \theta_2$: take $m_1$ or $m_2$.
  - $\mathbf{X}\,\theta_1$: if $w, 0 \models \mathbf{X}\,\theta_1$, then $w[1..], 0 \models \theta_1$ has witness length $m_1 + 1$, so $m = m_1 + 1$ suffices.
  - $\theta_1\,\mathbf{U}\,\theta_2$: there is $j \ge 0$ with $w[j..], 0 \models \theta_2$ (prefix length $m_2 + 1$) and for each $0 \le k < j$, $w[k..], 0 \models \theta_1$ (prefix length $m^{(k)} + 1$); take $m = \max(\{j + m_2\} \cup \{k + m^{(k)} : 0 \le k < j\})$.
  Since $\phi \in \text{Safety-LTL}$ is equivalent to $\neg\theta$ for $\theta \in \text{coSafety-LTL}$, $L(\phi)$ is a safety language.
- A planning domain is $D = \langle \Sigma, \sigma_0, A, R \rangle$, and a plan $\pi : \Sigma^+ \rightharpoonup A$ yields a $(\Sigma \times A)$-labelled execution tree $\tau_\pi$ (Definitions 8–10). State propositions in $\phi$ are read from the $\Sigma$-component of $\tau_\pi$ (Definition 23).

---

## 2. Safety Collapse Lemma

**Lemma 1 (Safety Collapse).** *Let $\psi$ be an LTL formula whose infinite-word language $L(\psi)$ is a safety language (in particular, any $\psi \in \text{Safety-LTL}$). Then for every $\Sigma$-labelled tree $\tau$:*
$$\tau \models A.\psi \iff \tau \models AEA.\psi \iff \tau \models (AE)^\omega.\psi \iff \tau \models AE.\psi$$
*and*
$$\tau \models EA.\psi \iff \tau \models (EA)^\omega.\psi \iff \tau \models EAE.\psi,$$
*and moreover $\tau \models A.\psi \implies \tau \models EA.\psi$.*

**Proof.**
By Pistore & Vardi (2007, Theorem 9, Eq. (2)), for every LTL formula $\psi$ and every tree $\tau$:
- $A.\psi \implies AEA.\psi \implies (AE)^\omega.\psi \implies AE.\psi$;
- $EA.\psi \implies (EA)^\omega.\psi \implies EAE.\psi$;
- $A.\psi \implies EA.\psi$ (via $A \preceq AEA \preceq EA$, or directly by taking the empty prefix in Definition 13).

It therefore suffices to prove two reverse implications:

1. **($AE.\psi \implies A.\psi$).** Suppose $\tau \not\models A.\psi$. Then there is an infinite path $p$ of $\tau$ with $\tau(p) \not\models \psi$. Because $L(\psi)$ is a safety language, $p$ has a finite prefix $u$ such that no infinite extension $p'$ of $u$ satisfies $\tau(p') \models \psi$. Thus $u \not\models E.\psi$, so by Definition 13, $\tau \not\models AE.\psi$.
2. **($EAE.\psi \implies EA.\psi$).** Suppose $\tau \models EAE.\psi$. By Definition 13, there exists a finite path $u$ of $\tau$ such that $u \models AE.\psi$, i.e., every finite extension $u'$ of $u$ has an infinite extension $p'$ with $\tau(p') \models \psi$. We claim $u \models A.\psi$ (whence $\tau \models EA.\psi$). Suppose for contradiction that some infinite extension $p$ of $u$ satisfies $\tau(p) \not\models \psi$. Because $L(\psi)$ is a safety language, $p$ has a finite prefix $u_0$ such that no infinite extension of $u_0$ satisfies $\psi$. Since both $u$ and $u_0$ are finite prefixes of the same infinite path $p$, the longer of the two, $u' \in \{u, u_0\}$, is a finite extension of both $u$ and $u_0$. Every infinite extension of $u'$ extends $u_0$ and therefore violates $\psi$, contradicting $u' \models E.\psi$. $\square$

*(Remark: For $(AE)^\omega$ and $(EA)^\omega$ one can also see the collapse directly from Definition 16 without invoking Theorem 9: in $(AE)^\omega$, given any strategy $\xi$ for player $E$, if $\tau \not\models A.\psi$, player $A$ picks a finite bad prefix $u$ on move $p_1$, after which every outcome extends $u$ and violates $\psi$ regardless of $\xi$; in $(EA)^\omega$, given a winning strategy $\xi$, setting $u = \xi(\epsilon)$ forces $u \models A.\psi$, since if some infinite extension $p$ of $u$ had a bad prefix $u_0$, player $A$ would pick $p_2 = \max(u, u_0)$ and force every subsequent outcome to violate $\psi$.)*

---

## 3. Reset Transformation from `Safety-LTL` Planning to All Seven $\alpha \ne E$

Let $D = \langle \Sigma, \sigma_0, A, R \rangle$ be any turn-based planning domain of the form
$$\Sigma = \{\mathrm{init}\} \cup (\Gamma_0 \times \{p, e\}), \quad \sigma_0 = \mathrm{init}, \quad A = \Gamma_0 \cup \{e\},$$
with $|\Gamma_0| \ge 2$ and transitions (for all $\gamma, \gamma' \in \Gamma_0$):
- $R(\mathrm{init}, \gamma') = \{(\gamma', e)\}$, $R(\mathrm{init}, e) = \emptyset$;
- $R((\gamma, p), \gamma') = \{(\gamma', e)\}$, $R((\gamma, p), e) = \emptyset$;
- $R((\gamma, e), \gamma') = \emptyset$, $R((\gamma, e), e) = \{(\gamma', p) : \gamma' \in \Gamma_0\}$.

*(Note: This is precisely Theorem 20's domain of Pistore & Vardi 2007 with $\Gamma_0$ in place of their alphabet $\Sigma$; for $\Gamma_0 = \{0, 1\}$, it is the 5-state domain $D_{\mathrm{bin}}$.)*

Define the augmented domain $D' = \langle \Sigma', \mathrm{init}, A, R' \rangle$ by adding one fresh state $\mathrm{reset}$:
- $\Sigma' = \Sigma \cup \{\mathrm{reset}\}$, with a fresh atomic proposition $r$ that holds **only** at $\mathrm{reset}$ (and all propositions of $D$ are false at $\mathrm{reset}$, or arbitrary—they will be guarded by $\neg r$).
- $R'$ agrees with $R$ except that:
  - $R'((\gamma, e), e) = R((\gamma, e), e) \cup \{\mathrm{reset}\}$ for all $\gamma \in \Gamma_0$;
  - $R'(\mathrm{reset}, e) = \{\mathrm{init}\}$ and $R'(\mathrm{reset}, \gamma') = \emptyset$ for all $\gamma' \in \Gamma_0$.

For any `coSafety-LTL` formula $\theta$ (in NNF over $\mathrm{Prop}$, where $r \notin \mathrm{Prop}$), define the formula $b_r(\theta)$ recursively:
$$\begin{aligned}
b_r(\top) &= \neg r, & b_r(\bot) &= \bot, \\
b_r(q) &= \neg r \land q, & b_r(\neg q) &= \neg r \land \neg q \quad (q \in \mathrm{Prop}), \\
b_r(\theta_1 \land \theta_2) &= b_r(\theta_1) \land b_r(\theta_2), & b_r(\theta_1 \lor \theta_2) &= b_r(\theta_1) \lor b_r(\theta_2), \\
b_r(\mathbf{X}\,\theta_1) &= \neg r \land \mathbf{X}\,b_r(\theta_1), & b_r(\theta_1\,\mathbf{U}\,\theta_2) &= (\neg r \land b_r(\theta_1))\,\mathbf{U}\,(\neg r \land b_r(\theta_2)).
\end{aligned}$$

**Lemma 2 (Properties of $b_r$).** *For every `coSafety-LTL` formula $\theta$ over $\mathrm{Prop}$:*
1. *$b_r(\theta)$ is in `coSafety-LTL` over $\mathrm{Prop} \cup \{r\}$, and $|b_r(\theta)| \le 4|\theta| + 1$ (counting each NNF literal $\top, \bot, q, \neg q, \neg r$ as size $1$ and each connective $\land, \lor, \mathbf{X}, \mathbf{U}$ as size $1$; indeed $|b_r(\theta)| \le 4|\theta| - 1$).*
2. *(Exact agreement on $r$-free words).* *If $w \in (2^{\mathrm{Prop} \cup \{r\}})^\omega$ satisfies $r \notin w_j$ for all $j \ge i$, then $w, i \models b_r(\theta) \iff w, i \models \theta$.*
3. *(Strict witness before next $r$).* *Suppose $w \in (2^{\mathrm{Prop} \cup \{r\}})^\omega$ and $i \ge 0$, and let $R = \min(\{j \ge i : r \in w_j\} \cup \{\infty\})$. If $w, i \models b_r(\theta)$, then $R > i$ and for every infinite word $w' \in (2^{\mathrm{Prop} \cup \{r\}})^\omega$ such that $w'_j = w_j$ for all $i \le j < R$, we have $w', i \models \theta$.*

**Proof.**
(1) Immediate by structural induction: negations apply only to $r$ and atoms in $\mathrm{Prop}$, only $\land, \lor, \mathbf{X}, \mathbf{U}$ are introduced, and each constructor adds at most $4$ symbols ($\mathbf{U}$ adds two $\neg r \land$ guards).
(2) Immediate by structural induction, since $\neg r$ holds at every position $j \ge i$.
(3) By structural induction on $\theta$. Assume $w, i \models b_r(\theta)$ and let $w'$ agree with $w$ on $[i, R)$ (where $[i, \infty) = \{j \in \mathbb{N} : j \ge i\}$).
- $\theta = \bot$: vacuous.
- $\theta \in \{\top, q, \neg q\}$: $w, i \models \neg r$ implies $R > i$, so $w'_i = w_i$, hence $w', i \models \theta$.
- $\theta = \theta_1 \land \theta_2$ or $\theta_1 \lor \theta_2$: direct from the IH (both conjuncts/disjuncts share the same $i$ and $R$).
- $\theta = \mathbf{X}\,\theta_1$: $w, i \models \neg r \land \mathbf{X}\,b_r(\theta_1)$ gives $R > i$ and $w, i+1 \models b_r(\theta_1)$. Since $r \notin w_j$ for $i \le j < R$, the first $r$ at or after $i+1$ is still $R$. By IH applied at $i+1$, we get $R > i+1$ and $w', i+1 \models \theta_1$, hence $w', i \models \mathbf{X}\,\theta_1$.
- $\theta = \theta_1\,\mathbf{U}\,\theta_2$: there exists $j \ge i$ with $w, j \models \neg r \land b_r(\theta_2)$ and $w, k \models \neg r \land b_r(\theta_1)$ for all $i \le k < j$. Because $\neg r$ holds throughout $[i, j]$, we have $j < R$, so the first $r$ at or after every $t \in [i, j]$ is still $R$. Applying the IH at $j$ gives $w', j \models \theta_2$, and at each $i \le k < j$ gives $w', k \models \theta_1$. Thus $w', i \models \theta_1\,\mathbf{U}\,\theta_2$. $\square$

Now let $\phi \in \text{Safety-LTL}$ over $\mathrm{Prop}$, let $\theta \in \text{coSafety-LTL}$ be the NNF negation of $\phi$, and define:
$$\psi := \neg b_r(\theta) \land \mathbf{G}\bigl(r \to \mathbf{X}\,\neg b_r(\theta)\bigr),$$
written in NNF using $\mathbf{G}(\alpha) = \bot\,\mathbf{R}\,\alpha$, $r \to \beta = \neg r \lor \beta$, and the NNF negation of $b_r(\theta)$.

**Theorem 1 (Reset Reduction).** *For any domain $D$, augmented domain $D'$, $\phi \in \text{Safety-LTL}$, and $\psi$ as above:*
1. *$\psi \in \text{Safety-LTL}$ and $|\psi| = O(|\phi|)$.*
2. *For every canonical path quantifier $\alpha \in \{A, AE, EA, AEA, EAE, (AE)^\omega, (EA)^\omega\}$, there exists a plan for $(D, A.\phi)$ if and only if there exists a plan for $(D', \alpha.\psi)$.*

**Proof.**
(1) By Lemma 2(1), $b_r(\theta) \in \text{coSafety-LTL}$ has size $O(|\theta|) = O(|\phi|)$, so its NNF negation $\neg b_r(\theta)$ is in `Safety-LTL` of size $O(|\phi|)$, and hence $\psi = \neg b_r(\theta) \land (\bot\,\mathbf{R}\,(\neg r \lor \mathbf{X}\,\neg b_r(\theta)))$ is in `Safety-LTL` of size $O(|\phi|)$.

(2) By Lemma 1 (Safety Collapse), for any tree $\tau$ and any $\alpha \ne E$:
$$\tau \models A.\psi \implies \tau \models \alpha.\psi \implies \tau \models EA.\psi.$$
Thus it suffices to prove:
- **Forward:** $(D, A.\phi)$ has a plan $\implies (D', A.\psi)$ has a plan.
- **Backward:** $(D', EA.\psi)$ has a plan $\implies (D, A.\phi)$ has a plan.

*Forward direction.* Let $\pi$ be a winning plan for $(D, A.\phi)$. Define a plan $\pi'$ on $D'$ as follows: for any finite reachable history $h \in (\Sigma')^+$ starting at $\mathrm{init}$, if the last state of $h$ is $\mathrm{reset}$, set $\pi'(h) := e$ (whose unique successor is $\mathrm{init}$). Otherwise, let $\mathrm{suf}(h)$ be the suffix of $h$ strictly after the last occurrence of $\mathrm{reset}$ (or $\mathrm{suf}(h) = h$ if $\mathrm{reset}$ does not occur in $h$). By induction on $|h|$, $\mathrm{suf}(h)$ is a valid nonempty history of $D$ starting at $\mathrm{init}$ in $\mathrm{dom}(\pi)$, so we set $\pi'(h) := \pi(\mathrm{suf}(h))$. Note that at every state of $D$, the outgoing states under $R'$ are either identical to $R$ (at $\mathrm{init}$ and $(\gamma, p)$) or equal to $R(\sigma, e) \cup \{\mathrm{reset}\}$ (at $(\gamma, e)$), so $\pi'$ is a valid plan on $D'$ (Definition 9).

Let $w = \sigma_0 \sigma_1 \cdots$ be any infinite path of $\tau_{\pi'}$. To verify $w \models \psi$, consider any position $i \ge 0$ such that either $i = 0$ or $\sigma_{i-1} = \mathrm{reset}$. Notice $\sigma_i = \mathrm{init}$ (since $\sigma_0 = \mathrm{init}$ and $R'(\mathrm{reset}, e) = \{\mathrm{init}\}$). Let $R = \min(\{j > i : \sigma_j = \mathrm{reset}\} \cup \{\infty\})$ (so $R > i$ since $\sigma_i = \mathrm{init} \ne \mathrm{reset}$). By definition of $\pi'$, the segment $u = \sigma_i \sigma_{i+1} \cdots \sigma_{R-1}$ (if $R < \infty$) or infinite tail $u = \sigma_i \sigma_{i+1} \cdots$ (if $R = \infty$) is a path in $\tau_\pi$. If $R < \infty$, since every state of $D$ has at least one outgoing transition under $\pi$, extend $u$ to an infinite path $w'$ of $\tau_\pi$ (which contains no $\mathrm{reset}$, hence no $r$); if $R = \infty$, set $w' := u$. Suppose for contradiction that $w, i \models b_r(\theta)$. Applying Lemma 2(3) (when $R < \infty$) to $w, i$ and the concatenated word $w'' := w[0..i-1] \cdot w'$ (which agrees with $w$ on $[i, R)$), or Lemma 2(2) (when $R = \infty$) directly to $w, i$, we obtain $w', 0 \models \theta$, i.e., $w' \not\models \phi$, contradicting that $\pi$ solves $(D, A.\phi)$. Thus $w, i \not\models b_r(\theta)$ for every such $i$, proving $w \models \psi$. Hence $\tau_{\pi'} \models A.\psi$.

*Backward direction.* Let $\pi'$ be a winning plan for $(D', EA.\psi)$. By Definition 13, there exists a finite path $u$ in $\tau_{\pi'}$ such that every infinite extension of $u$ in $\tau_{\pi'}$ satisfies $\psi$. Let $s$ be the last state of $u$. We extend $u$ by at most $2$ steps within $\tau_{\pi'}$ to a finite path $u_r$ ending at $\mathrm{reset}$:
- If $s = \mathrm{reset}$, set $u_r := u$.
- If $s = (\gamma, e)$ for some $\gamma \in \Gamma_0$, then $\pi'(u) = e$ and $\mathrm{reset} \in R'(s, e)$, so set $u_r := u \cdot \mathrm{reset}$.
- If $s = \mathrm{init}$ or $s = (\gamma, p)$, then $\gamma' := \pi'(u) \in \Gamma_0$ has unique successor $(\gamma', e)$, where $\pi'(u \cdot (\gamma', e)) = e$ admits successor $\mathrm{reset}$; set $u_r := u \cdot (\gamma', e) \cdot \mathrm{reset}$.

In all cases, $u_r$ is a finite path of $\tau_{\pi'}$ extending $u$ and ending at $\mathrm{reset}$. Since $\pi'(u_r) = e$ and $R'(\mathrm{reset}, e) = \{\mathrm{init}\}$, the path $u_r \cdot \mathrm{init}$ lies in $\tau_{\pi'}$. Define $\pi$ on $D$ by setting $\pi(h) := \pi'(u_r \cdot h)$ for every nonempty $\mathrm{reset}$-free history $h$ of $D$ starting at $\mathrm{init}$ with $u_r \cdot h \in \mathrm{dom}(\pi')$. Check Definition 9:
- For $h = \mathrm{init}$, $u_r \cdot \mathrm{init} \in \mathrm{dom}(\pi')$ and $\pi'(u_r \cdot \mathrm{init}) \in \Gamma_0$ is valid in $D$.
- For any $h \cdot \sigma$ in $\mathrm{dom}(\pi)$ with $a = \pi(h \cdot \sigma) = \pi'(u_r \cdot h \cdot \sigma)$: if $\sigma \in \{\mathrm{init}\} \cup (\Gamma_0 \times \{p\})$ then $R'(\sigma, a) = R(\sigma, a)$; if $\sigma = (\gamma, e)$ then $a = e$ and $R(\sigma, e) = R'(\sigma, e) \setminus \{\mathrm{reset}\}$. In both cases, for every $\sigma' \in \Sigma$, we have $\sigma' \in R(\sigma, a) \iff (\sigma' \ne \mathrm{reset} \land \sigma' \in R'(\sigma, a)) \iff h \cdot \sigma \cdot \sigma' \in \mathrm{dom}(\pi)$.

Thus $\pi$ is a valid plan on $D$. For any infinite path $w = \sigma_0 \sigma_1 \cdots$ of $\tau_\pi$ (so $\sigma_0 = \mathrm{init}$ and $r$ never appears in $w$), the concatenated path $u_r \cdot w$ is an infinite path of $\tau_{\pi'}$ extending $u$, hence $u_r \cdot w \models \psi$. Let $i = |u_r| \ge 1$. Since the state at index $i - 1$ is $\mathrm{reset}$ (so $r$ holds there), the conjunct $\mathbf{G}(r \to \mathbf{X}\,\neg b_r(\theta))$ yields $u_r \cdot w, i \models \neg b_r(\theta)$, i.e., $w, 0 \not\models b_r(\theta)$. Because $w$ is $r$-free, Lemma 2(2) gives $w, 0 \not\models \theta$, hence $w, 0 \models \phi$. Therefore $\tau_\pi \models A.\phi$. $\square$

---

## 4. Self-Contained `2EXPTIME`-Hardness on a Fixed 6-State Domain $D'_{\mathrm{bin}}$

By Theorem 1 and the fact that `Safety-LTL` realizability over infinite traces is `2EXPTIME`-complete (Artale, Geatti, Gigante, Mazzullo & Montanari, AAAI 2023 / arXiv:2211.14913v2, Theorem 6), Theorem 1 immediately yields `2EXPTIME`-hardness on Theorem 20's domain $D$ augmented with `reset` (with $|\Gamma_0|$ depending on the number of propositions).

To make the proof **both** (a) completely self-contained (not relying on the erratum's tiling-game encoding of Saboteur moves) and (b) valid for a **single fixed domain $D'_{\mathrm{bin}}$** independent of the formula $\psi$, we give a direct polynomial-time reduction from `AEXPSPACE` (= `2EXPTIME`, Chandra–Kozen–Stockmeyer 1981) to $(D_{\mathrm{bin}}, A.\phi)$ with $\phi \in \text{Safety-LTL}$.

### 4.1 The Fixed Domains $D_{\mathrm{bin}}$ and $D'_{\mathrm{bin}}$

Take $\Gamma_0 = \{0, 1\}$, so $D_{\mathrm{bin}}$ has $5$ states and $D'_{\mathrm{bin}}$ has $6$ states over $\mathrm{Prop} = \{p_0, p_1, p_2\}$ with actions $A = \{0, 1, e\}$:

| State | $(p_0, p_1, p_2)$ | Actions & successors in $D'_{\mathrm{bin}}$ ($D_{\mathrm{bin}}$ omits `reset`) |
|---|---|---|
| $\mathrm{init}$ | $(0, 0, 0)$ | $0 \mapsto \{(0, e)\}$, $1 \mapsto \{(1, e)\}$ |
| $(0, p)$ | $(0, 0, 1)$ | $0 \mapsto \{(0, e)\}$, $1 \mapsto \{(1, e)\}$ |
| $(1, p)$ | $(0, 1, 1)$ | $0 \mapsto \{(0, e)\}$, $1 \mapsto \{(1, e)\}$ |
| $(0, e)$ | $(1, 0, 0)$ | $e \mapsto \{(0, p), (1, p), \mathrm{reset}\}$ |
| $(1, e)$ | $(1, 1, 0)$ | $e \mapsto \{(0, p), (1, p), \mathrm{reset}\}$ |
| $\mathrm{reset}$ | $(1, 0, 1)$ | $e \mapsto \{\mathrm{init}\}$ |

Define the propositional abbreviations:
$$\mathrm{is\_p} := \neg p_0 \land p_2, \qquad \mathrm{is\_e} := p_0 \land \neg p_2, \qquad \mathrm{bit} := p_1, \qquad r := p_0 \land \neg p_1 \land p_2.$$
Observe that on every $r$-free execution starting from $\mathrm{init}$:
- Step $0$ is $\mathrm{init}$.
- Every odd step $2t+1$ ($t \ge 0$) is a **$P$-state** $(b_t^P, e)$ (satisfying $\mathrm{is\_e}$), where the planner (`Saboteur`) chose $b_t^P \in \{0, 1\}$ (read by $\mathrm{bit}$).
- Every even step $2t+2$ ($t \ge 0$) is an **$E$-state** $(b_t^E, p)$ (satisfying $\mathrm{is\_p}$), where nondeterminism (`Constructor`) chose $b_t^E \in \{0, 1\}$ (read by $\mathrm{bit}$).

*(Note: $\mathrm{init}$ is used only at step $0$; inside $D_{\mathrm{bin}}$, `reset` never occurs, and `Theorem 1` adds $r$ for $D'_{\mathrm{bin}}$ as the constant-size 3-proposition Boolean formula $p_0 \land \neg p_1 \land p_2$, preserving Lemma 2(2)–(3) and linear size $|\psi_{M, x}| = O(|\theta_{M, x}|)$.)*

### 4.2 Alternating Turing Machine Setup

Fix a single-tape alternating Turing machine $M = (Q, Q_\exists, Q_\forall, q_0, q_{\mathrm{acc}}, q_{\mathrm{rej}}, \Gamma, \sqcup, \delta_0, \delta_1)$ deciding a fixed `AEXPSPACE`-complete (`2EXPTIME`-complete) language $L$ in space $2^{p(|x|)}$ for a polynomial $p$ (Chandra, Kozen & Stockmeyer 1981):
- $Q = Q_\exists \sqcup Q_\forall \sqcup \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$ with $q_0 \in Q_\exists \cup Q_\forall$.
- For each $q \in Q_\exists \cup Q_\forall$ and $a \in \Gamma$, there are two transitions $\delta_0(q, a), \delta_1(q, a) \in Q \times \Gamma \times \{-1, 0, +1\}$.
- Halting states $q_{\mathrm{acc}}, q_{\mathrm{rej}}$ self-loop without moving the head or changing the tape.
- Given input $x = x_0 \cdots x_{n-1}$ of length $n = |x|$, set $k := \max(p(n), \lceil \log_2 \max(n, 2) \rceil) \ge 1$ and $m := 2^k \ge \max(n, 2)$ (tape cells are indexed $0, \dots, m - 1$; attempting to move left from $0$ or right from $m - 1$ leaves the head in place).
- Standard game semantics: `Constructor` ($\exists$) moves on states in $Q_\exists$, `Saboteur` ($\forall$) moves on states in $Q_\forall$. `Constructor` wins iff the play reaches $q_{\mathrm{acc}}$ in finitely many steps; `Saboteur` wins iff $q_{\mathrm{acc}}$ is never reached. Because `AEXPSPACE` = `2EXPTIME` = `co-2EXPTIME`, deciding whether **`Saboteur` has a winning strategy** on $x$ is `2EXPTIME`-complete.

Let $\Sigma_{\mathrm{cell}} := \Gamma \cup (Q \times \Gamma)$ and $\Sigma_{\mathrm{cell}}^\bot := \Sigma_{\mathrm{cell}} \cup \{\bot\}$. Define the constant-size tile alphabet
$$T := \bigl(\Sigma_{\mathrm{cell}}^\bot \times \Sigma_{\mathrm{cell}} \times \Sigma_{\mathrm{cell}}^\bot\bigr) \times \{0, 1\} \times \{0, 1\} \times \{0, 1\},$$
writing a tile as $\tau = ((L, C, R), d, e, c_0)$:
- $(L, C, R)$ encodes the 3-cell window $(\text{cell } j-1, \text{cell } j, \text{cell } j+1)$ (with $\bot$ out of bounds);
- $d \in \{0, 1\}$ carries Saboteur's transition choice bit for the current column;
- $e \in \{0, 1\}$ carries Constructor's transition choice bit for the current column;
- $c_0 \in \{0, 1\}$ marks column $0$ ($c_0 = 1$ iff column index is $0$).

Define the vertical relation $V \subseteq T \times T$ by $(\tau_1, \tau_2) \in V$ iff:
$$\tau_1.R \ne \bot,\quad \tau_2.L \ne \bot,\quad \tau_2.L = \tau_1.C,\quad \tau_2.C = \tau_1.R,\quad \tau_2.d = \tau_1.d,\quad \tau_2.e = \tau_1.e,\quad \tau_2.c_0 = \tau_1.c_0.$$

For a tile $\tau = ((L, C, R), d, e, c_0)$ whose window $(L, C, R)$ contains at most one head (an element of $Q \times \Gamma$), let $\mathrm{step}(\tau) \in \Sigma_{\mathrm{cell}}$ be the unique next cell content:
- Let $b(q) := d$ if $q \in Q_\forall$, and $b(q) := e$ if $q \in Q_\exists$.
- If $C = (q, a)$ with $q \in \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$, $\mathrm{step}(\tau) = (q, a)$.
- If $C = (q, a)$ with $q \in Q_\exists \cup Q_\forall$ and $\delta_{b(q)}(q, a) = (q', a', \Delta)$: return $(q', a')$ if $\Delta = 0$, or ($\Delta = -1$ and $L = \bot$), or ($\Delta = +1$ and $R = \bot$); else return $a'$.
- If $C \in \Gamma$ and $L = (q, a)$ with $q \in Q_\exists \cup Q_\forall$ and $\delta_{b(q)}(q, a) = (q', a', +1)$: return $(q', C)$.
- If $C \in \Gamma$ and $R = (q, a)$ with $q \in Q_\exists \cup Q_\forall$ and $\delta_{b(q)}(q, a) = (q', a', -1)$: return $(q', C)$.
- Otherwise: return $C$.

Define the horizontal relation $H \subseteq T \times T$ by $(\tau_1, \tau_2) \in H$ iff $\tau_1$'s window $(L, C, R)$ contains at most one head, $\tau_2.c_0 = 0$, and $\tau_2.C = \mathrm{step}(\tau_1)$.

*(Notice: $T, V, H$ have constant size for fixed $M$, and polynomial size $O((|Q||\Gamma|)^6)$ even if $M$ is part of the input.)*

### 4.3 Manchester-Framed Serialization over $D_{\mathrm{bin}}$

Let $B_t := \lceil \log_2 |T| \rceil \ge 1$ and fix an injective encoding $\mathrm{enc} : T \to \{0, 1\}^{B_t}$. Each **frame** $f = 0, 1, 2, \dots$ represents grid cell $(\lfloor f / m \rfloor, f \bmod m)$ in column-major order and carries $M_{\mathrm{pay}} := 2 + k + B_t$ logical payload slots:
- $j = 0$: `mark` (played by `P`; challenges a horizontal violation ending at frame $f - 1$; ignored at $f = 0$);
- $j = 1$: `d` (played by `P`; Saboteur's transition choice bit for the column when $c = 0$);
- $j = 2, \dots, 1 + k$: counter $c \in \{0, \dots, m - 1\}$ in LSB-first binary (played by `P`);
- $j = 2 + k, \dots, M_{\mathrm{pay}} - 1$: dummy $0$ bits for `P`; in the corresponding $E$-states, `E` emits the $B_t$ bits of tile $\tau_f \in T$.

To make frame boundaries uniquely detectable in LTL with no extra proposition, `P`'s bit stream encodes each frame as:
1. the 5-bit delimiter `0 1 1 1 0` (at $P$-state offsets $0, 1, 2, 3, 4$), followed by
2. $M_{\mathrm{pay}}$ Manchester-encoded pairs (`01` for logical `0`, `10` for logical `1`) at $P$-state offsets $5 + 2j$ and $6 + 2j$ ($0 \le j < M_{\mathrm{pay}}$).

Each frame thus occupies $F := 2(5 + 2M_{\mathrm{pay}}) = 10 + 4M_{\mathrm{pay}}$ transitions in $D_{\mathrm{bin}}$ (starting at step $1 + fF$, a $P$-state).

**No-False-Start Property.** In any word of the form `01110` $\cdot \{01, 10\}^{M_{\mathrm{pay}}} \cdot$ `01110`, the substring `01110` occurs **only** at the start and end offsets ($0$ and $5 + 2M_{\mathrm{pay}}$). Indeed, inside $\{01, 10\}^*$ every `1` is adjacent to at least one `0`, so `111` never appears there; and the boundary `0` bits prevent `111` from straddling either delimiter boundary.

### 4.4 The `coSafety-LTL` Formula $\theta_{M, x}$

We build $\theta_{M, x} \in \mathrm{LTL}[\mathbf{X}, \mathbf{U}]$ (in NNF) so that **Constructor (`E`) wins $\theta_{M, x}$** iff either `Saboteur` (`P`) commits a framing/counter error, or `Constructor` constructs a valid finite accepting tableau prefix ending in $q_{\mathrm{acc}}$ respecting `Saboteur`'s $d$-bits. Then $\phi_{M, x}$ is the NNF negation of $\theta_{M, x}$ (`Safety-LTL`).

Using $\mathbf{X}^d$ for $d$ nested $\mathbf{X}$ operators, define the bounded pure-$\mathbf{X}$/Boolean macros (relative to a frame start):
- $p_1(s) := \mathbf{X}^{2s}(\mathrm{is\_e} \land \mathrm{bit})$, $p_0(s) := \mathbf{X}^{2s}(\mathrm{is\_e} \land \neg\mathrm{bit})$.
- $\mathrm{start} := p_0(0) \land p_1(1) \land p_1(2) \land p_1(3) \land p_0(4)$.
- $\mathrm{valid\_manch}(j) := (p_0(5+2j) \land p_1(6+2j)) \lor (p_1(5+2j) \land p_0(6+2j))$.
- $\mathrm{bit}_P(j) := p_1(5+2j)$ (with $\neg\mathrm{bit}_P(j) := p_0(5+2j)$); $\mathrm{mark} := \mathrm{bit}_P(0)$; $\mathrm{p\_d} := \mathrm{bit}_P(1)$; $c_q := \mathrm{bit}_P(2+q)$ ($0 \le q < k$).
- $\mathrm{bit}_E(q) := \mathbf{X}^{11 + 4(2+k+q)}(\mathrm{is\_p} \land \mathrm{bit})$ ($0 \le q < B_t$; its negation uses $\neg\mathrm{bit}$).
- $\mathrm{tile}(\tau)$ tests $\mathrm{bit}_E(0..B_t-1)$ against $\mathrm{enc}(\tau)$; $\mathrm{tile\_valid} := \bigvee_{\tau \in T} \mathrm{tile}(\tau)$.
- $c{=}v$ tests $c_0..c_{k-1}$ against the $k$-bit binary encoding of $v$; $c{\ge}n$ is the standard $O(k)$-size MSB-first comparison formula against $n$.
- $\mathrm{bad\_c\_inc}$ (NNF for $c' \ne (c + 1) \bmod 2^k$, where $a_q = c_q$, $b_q = \mathbf{X}^F c_q$):
  $$\mathrm{bad\_c\_inc} := \bigvee_{q=0}^{k-1} \Bigl(\bigl(b_q \land \mathrm{exp}_q^0\bigr) \lor \bigl(\neg b_q \land \mathrm{exp}_q^1\bigr)\Bigr),$$
  with $\mathrm{carry}_q := \bigwedge_{s<q} a_s$, $\mathrm{nocarry}_q := \bigvee_{s<q} \neg a_s$ ($\mathrm{carry}_0 = \top$, $\mathrm{nocarry}_0 = \bot$), $\mathrm{exp}_q^1 := (a_q \land \mathrm{nocarry}_q) \lor (\neg a_q \land \mathrm{carry}_q)$, $\mathrm{exp}_q^0 := (\neg a_q \land \mathrm{nocarry}_q) \lor (a_q \land \mathrm{carry}_q)$.

**Part A (`p_err` — Saboteur protocol error):**
$$\mathrm{p\_err\_here} := \neg\mathrm{start} \lor \bigvee_{j=0}^{M_{\mathrm{pay}}-1} \neg\mathrm{valid\_manch}(j) \lor \mathbf{X}^F(\neg\mathrm{start}) \lor \mathrm{bad\_c\_inc},$$
$$\mathrm{p\_err} := \mathbf{X}(\neg\mathrm{start} \lor \neg(c{=}0)) \lor \mathbf{F}(\mathrm{start} \land \mathrm{p\_err\_here}).$$
(All subformulas inside $\neg\cdots$ are pushed into NNF.)

*Check:* On any $r$-free infinite word from $\mathrm{init}$, if $\mathrm{p\_err}$ is **false**, then by induction using the No-False-Start Property, $\mathrm{start}$ holds at step $s \ge 1$ **if and only if** $s = 1 + fF$ for some $f \ge 0$, every frame is validly Manchester-encoded, and the counter at frame $f$ equals $f \bmod m$. Conversely, if `P` emits valid `01110` delimiters, valid Manchester pairs, and $c(f) = f \bmod m$ at every frame, then $\mathrm{p\_err}$ is **false** (and by the No-False-Start Property, $\mathrm{start}$ never triggers at any non-frame position).

**Part B (`e_wins` — Constructor reaches $q_{\mathrm{acc}}$ cleanly):**
Let $x_0' := x_0$ if $n \ge 1$ and $x_0' := \sqcup$ if $n = 0$. Define:
- $\mathrm{goal} := \mathrm{start} \land \mathrm{tile\_valid} \land (c_0{=}0) \land \bigvee_{\tau.\,C \in \{q_{\mathrm{acc}}\}\times\Gamma} \mathrm{tile}(\tau)$.
- $\mathrm{end\_here} := \mathrm{goal} \lor \bigl(\mathrm{start} \land \mathbf{X}^F(\mathrm{start} \land \mathrm{mark})\bigr)$.
- For any NNF $\mathrm{coSafety\text{-}LTL}$ formula $\alpha$, $\mathrm{first\_end}(\alpha) := (\neg\mathrm{start} \lor \neg\mathrm{end\_here})\,\mathbf{U}\,(\mathrm{start} \land \mathrm{end\_here} \land \alpha)$.
- $\mathrm{e\_init\_ok} := (L{=}\bot) \land (C{=}(q_0, x_0')) \land (c_0{=}1) \land (d \leftrightarrow \mathrm{p\_d})$.
- $\mathrm{e\_col0\_ok} := (c_0{=}0) \lor \Bigl((c{=}0 \to C{=}(q_0, x_0')) \land \bigwedge_{v=1}^{n-1} (c{=}v \to C{=}x_v) \land (c{\ge}\max(n, 1) \to C{=}\sqcup)\Bigr)$.
- $\mathrm{vert\_ok} := \bigl(\neg(c{=}0) \lor (L{=}\bot \land (d \leftrightarrow \mathrm{p\_d}))\bigr) \land \bigl(\neg(c{=}m{-}1) \lor R{=}\bot\bigr) \land \bigl((c{=}m{-}1) \lor \bigvee_{(\tau_1, \tau_2) \in V} (\mathrm{tile}(\tau_1) \land \mathbf{X}^F\mathrm{tile}(\tau_2))\bigr)$.
- $\mathrm{two\_resets} := (\neg\mathrm{start} \lor \neg\mathrm{end\_here})\,\mathbf{U}\,\bigl(\mathrm{start} \land \neg\mathrm{end\_here} \land \mathbf{X}^F(\mathrm{start} \land c{=}0 \land \bigl((\neg\mathrm{start} \lor \neg\mathrm{end\_here})\,\mathbf{U}\,(\mathrm{start} \land \neg\mathrm{end\_here} \land \mathbf{X}^F(\mathrm{start} \land c{=}0))\bigr))\bigr)$.
- $\mathrm{c\_diff} := \bigvee_{q=0}^{k-1} \bigl((c_q \land \mathrm{first\_end}(\neg c_q)) \lor (\neg c_q \land \mathrm{first\_end}(c_q))\bigr)$.
- $\mathrm{h\_match} := \bigvee_{(\tau_1, \tau_2) \in H} \bigl(\mathrm{tile}(\tau_1) \land \mathrm{first\_end}(\mathrm{tile}(\tau_2))\bigr)$.
- $\mathrm{horiz\_ok} := \mathrm{end\_here} \lor \mathrm{two\_resets} \lor \mathrm{c\_diff} \lor \mathrm{h\_match}$.
- $\mathrm{e\_wins} := \mathbf{X}\Bigl(\mathrm{start} \land \mathrm{e\_init\_ok} \land \bigl((\neg\mathrm{start} \lor (\mathrm{tile\_valid} \land \mathrm{e\_col0\_ok} \land \mathrm{vert\_ok} \land \mathrm{horiz\_ok}))\,\mathbf{U}\,\mathrm{goal}\bigr)\Bigr)$.

(All field predicates $L{=}\bot$, $C{=}\cdot$, $d \leftrightarrow \mathrm{p\_d}$, $c_0{=}0$, $c_0{=}1$, and implications are expanded as finite disjunctions/conjunctions of $\mathrm{tile}(\tau)$ and $\mathrm{p\_d}$ in NNF.)

Set $\theta_{M, x} := \mathrm{p\_err} \lor \mathrm{e\_wins}$, let $\phi_{M, x} \in \text{Safety-LTL}$ be the NNF negation of $\theta_{M, x}$, and let $\psi_{M, x} := \neg b_r(\theta_{M, x}) \land \mathbf{G}(r \to \mathbf{X}\,\neg b_r(\theta_{M, x}))$.

**Size bound.** We have $k = O(p(n))$, $B_t = O(\log |T|)$, $M_{\mathrm{pay}}, F = O(k + \log |T|)$. Every macro has polynomial size in $|T| + k + n$, and `h_match` has size $O(|H| \cdot (B_t F + F)) = \mathrm{poly}(|T|, k)$, while `e_col0_ok` has size $O(n \cdot k \cdot |T| B_t F)$. By Lemma 2(1), $|\psi_{M, x}| = O(|\theta_{M, x}|) = \mathrm{poly}(n)$ for fixed $M$ (and $\mathrm{poly}(|M|, n)$ in general), computable in polynomial time.

### 4.5 Correctness of the Reduction

**Claim.** *`Saboteur` has a winning strategy for $M$ on $x$ if and only if $(D_{\mathrm{bin}}, A.\phi_{M, x})$ has a winning plan.*

**Proof.**
*(Forward: `Saboteur` wins $\implies (D_{\mathrm{bin}}, A.\phi_{M, x})$ solvable.)*
Fix a winning strategy $z$ for `Saboteur` in the ATM game on $x$. Define a plan $\pi$ on $D_{\mathrm{bin}}$ as follows:
- At every frame $f = i \cdot m + j$ ($i \ge 0$, $0 \le j < m$), `P` emits delimiter `01110`, valid Manchester counter $c(f) = j$, and dummy `0` bits in the tile-padding slots.
- For the `d` bit: if $j = 0$, all previous frames $0, \dots, i m - 1$ have already been observed. If columns $0, \dots, i - 1$ form a valid tableau prefix consistent with $z$ (so column $i$'s configuration $C_i$ is uniquely determined), and $C_i$'s head state lies in $Q_\forall$, set $d_i := z(C_0, \dots, C_i) \in \{0, 1\}$; otherwise set $d_i := 0$. (For $j > 0$, emit $d = 0$.)
- For the `mark` bit at frame $f \ge 1$ (with `mark = 0` at $f = 0$): emit `mark = 1` if and only if frame $f - 1$ satisfies $f - 1 \ge m$, every earlier frame $0, \dots, f - 2$ was valid (valid tile codewords, obeying `e_init_ok`, `e_col0_ok`, `vert_ok`, and obeying $H$ with the frame $m$ steps earlier), **and** the pair $(\tau_{f-1-m}, \tau_{f-1})$ fails $H$ (either $\tau_{f-1}$ is an invalid codeword or $(\tau_{f-1-m}, \tau_{f-1}) \notin H$). Note that `P` observes all bits of frame $f - 1$ before choosing `mark` at frame $f$.

Let $w$ be any infinite path of $\tau_\pi$. By construction, `P` never violates framing, Manchester encoding, or the counter increment, so by the No-False-Start Property, $w \not\models \mathrm{p\_err}$. Suppose for contradiction that $w \models \mathrm{e\_wins}$, and let $g \ge 0$ be the **smallest** frame satisfying $\mathrm{goal}$. Then:
- $\mathrm{e\_init\_ok}$ holds at frame $0$, and $\mathrm{tile\_valid}$, $\mathrm{e\_col0\_ok}$, $\mathrm{vert\_ok}$, and $\mathrm{horiz\_ok}$ hold at all frames $f < g$;
- $\mathrm{tile\_valid}$, $c_0 = 0$, and $C(g) \in \{q_{\mathrm{acc}}\} \times \Gamma$ hold at frame $g$.

We claim that every pair $(\tau_{f-m}, \tau_f)$ with $m \le f \le g$ belongs to $H$. Suppose not, and let $i \in [m, g]$ be the **smallest** index such that $(\tau_{i-m}, \tau_i) \notin H$. Then $\pi$ emitted `mark = 0` at all frames $1, \dots, i$, and (if $i < g$) emitted `mark = 1` at frame $i + 1$. Because $g$ is the first frame satisfying $\mathrm{goal}$, $\mathrm{goal}$ is false on $[0, g - 1]$. Hence, starting from frame $j := i - m < g$, the **smallest** frame $k \ge j$ satisfying $\mathrm{end\_here}$ is precisely $k = i$ (via $\mathrm{goal}$ if $i = g$, or via $\mathbf{X}^F(\mathrm{start} \land \mathrm{mark})$ if $i < g$). Now inspect the four disjuncts of $\mathrm{horiz\_ok}$ at frame $j$:
- $\mathrm{end\_here}$ is false at $j$ (since $j < i = k$);
- $\mathrm{two\_resets}$ is false at $j$ (every witness requires two distinct frames $r_1 < r_2$ in $[j + 1, k] = [j + 1, j + m]$ with $c = 0$, impossible since $c(f) = f \bmod m$ takes the value $0$ only once in $m$ consecutive frames);
- $\mathrm{c\_diff}$ is false at $j$ (since $\mathrm{first\_end}$ uniquely lands at $k = i$ and $c(j) = j \bmod m = (j + m) \bmod m = c(i)$);
- $\mathrm{h\_match}$ is false at $j$ (since $\mathrm{first\_end}$ uniquely lands at $k = i$ and $(\tau_{i-m}, \tau_i) \notin H$).

This contradicts $\mathrm{horiz\_ok}$ at frame $j < g$. Therefore every pair $(\tau_{f-m}, \tau_f)$ with $m \le f \le g$ belongs to $H$.

Let $i_0 = \lfloor g / m \rfloor$ and $j_0 = g \bmod m$. Notice $i_0 \ge 1$: if $i_0 = 0$, then $\mathrm{e\_init\_ok}$ sets $c_0(0) = 1$ and $\mathrm{vert\_ok}$ propagates $c_0(f) = 1$ for all $f \le g$, contradicting $c_0(g) = 0$ in $\mathrm{goal}$. For every complete column $0 \le i < i_0$ and every row $0 \le j < m$, frame $f = i m + j < i_0 m \le g$ satisfies $\mathrm{vert\_ok}$ (forcing $L(0) = \bot$, $R(m-1) = \bot$, $L(j+1) = C(j)$, $R(j) = C(j+1)$, constant $d(j) = d(0) = d_i$, constant $e(j) = e(0)$, constant $c_0(j) = c_0(0)$). In column $0$, $\mathrm{e\_col0\_ok}$ forces $C(0) = (q_0, x_0')$, $C(v) = x_v$ for $1 \le v < n$, and $C(v) = \sqcup$ for $\max(n, 1) \le v < m$, so column $0$ encodes the initial configuration $C_0$ of $M$ on $x$ (with exactly one head). By induction on $i = 0, \dots, i_0 - 1$, $H$ forces column $i + 1$ (and in column $i_0$, cells $0, \dots, j_0$, since every frame of column $i_0 - 1$ satisfies $(i_0 - 1)m + j < i_0 m \le g$) to equal the exact successor configuration $C_{i+1}$ of $C_i$ using transition choice $d_i = z(C_0, \dots, C_i)$ if $C_i$'s state is in $Q_\forall$ and $e_i$ if in $Q_\exists$. Thus $C_0 \to C_1 \to \cdots \to C_{i_0}$ is a finite accepting play of $M$ on $x$ respecting $z$ (since $C(g) \in \{q_{\mathrm{acc}}\} \times \Gamma$), contradicting that $z$ wins for `Saboteur`. Hence $w \not\models \theta_{M, x}$, i.e., $w \models \phi_{M, x}$.

*(Backward: $(D_{\mathrm{bin}}, A.\phi_{M, x})$ solvable $\implies$ `Saboteur` wins.)*
Let $\pi$ be a winning plan for $(D_{\mathrm{bin}}, A.\phi_{M, x})$. We extract a strategy $z$ for `Saboteur` in the ATM game on $x$ by simulating $\pi$ on the unique Manchester-framed execution matching the ATM play:
- Suppose the ATM move history so far is $(b_0, \dots, b_{i-1}) \in \{0, 1\}^i$ (giving configurations $C_0, C_1, \dots, C_i$, using `π`'s emitted bit $d_{i'}$ in column $i'$ and canonicalizing $e_{i'} := 0$ whenever $C_{i'}$'s state is not in $Q_\exists$), determining a unique prefix of valid frames $0, \dots, i m - 1$ (with `E` playing the exact valid tiles $\tau_f = ((C_{f//m}[j-1], C_{f//m}[j], C_{f//m}[j+1]), d_{f//m}, e_{f//m}, \mathbf{1}[f//m = 0])$ where $j = f \bmod m$).
- At frame $i m$ (start of column $i$, row $0$), feed `E`'s dummy bits `0` through the `mark` and `d` slots so `P` emits its bit $d_i \in \{0, 1\}$ (since `P` plays before `E` at every round, $d_i$ is already fixed before `E` emits $\tau_{i m}$!). When $C_i$'s head state is in $Q_\forall$, define $z(b_0, \dots, b_{i-1}) := d_i$.
- For the rest of column $i$ ($j = 0, \dots, m - 1$), feed `E`'s tile bits encoding $\tau_{i m + j}$ using $d = d_i$ and $e = e_i$ (where $e_i$ is Constructor's choice if $C_i$'s state is in $Q_\exists$, and $0$ otherwise), and `0` in all non-tile $E$-slots.

Note that this simulation is strictly causal (each `E`-bit depends only on prior `P`-bits, including $d_i$ for $\tau_{i m}$, and on Constructor's ATM choices). Suppose for contradiction that Constructor beats $z$, producing a finite accepting play $C_0 \to C_1 \to \cdots \to C_{i_0}$ with $q_{\mathrm{acc}}$ at cell $j_0$ of column $i_0$ (note $i_0 \ge 1$ since $q_0 \ne q_{\mathrm{acc}}$). Continue the play infinitely via the self-loop on $q_{\mathrm{acc}}$ (with $e_i = 0$), yielding an infinite path $w$ of $\tau_\pi$.

Since $\pi$ wins $(D_{\mathrm{bin}}, A.\phi_{M, x})$, we have $w \not\models \theta_{M, x}$, hence $w \not\models \mathrm{p\_err}$ and $w \not\models \mathrm{e\_wins}$. From $w \not\models \mathrm{p\_err}$, $\mathrm{start}$ holds at steps $1 + fF$ ($f \ge 0$) and nowhere else, and $c(f) = f \bmod m$. By construction of the simulation, frame $g := i_0 m + j_0$ satisfies $\mathrm{goal}$ (with $c_0 = 0$ since $i_0 \ge 1$), frame $0$ satisfies $\mathrm{e\_init\_ok}$, and every frame $f < g$ satisfies $\mathrm{tile\_valid}$, $\mathrm{e\_col0\_ok}$, and $\mathrm{vert\_ok}$. We check $\mathrm{horiz\_ok}$ at every frame $j < g$: let $k \in [j, g]$ be the **smallest** frame $\ge j$ where $\mathrm{end\_here}$ holds (which exists because $\mathrm{goal}$ holds at $g$).
- If $k = j$, then $\mathrm{end\_here}$ holds at $j$.
- If $k > j$ and $c(j) \ne c(k)$, then $\mathrm{c\_diff}$ holds at $j$ (since $\mathrm{first\_end}$ uniquely lands at $k$).
- If $k > j$, $c(j) = c(k)$, and $k - j \ge 2m$, then $c(f) = f \bmod m$ equals $0$ at least once in $[j + 1, j + m]$ (say $r_1$) and at least once in $[j + m + 1, j + 2m] \subseteq [j + 1, k]$ (say $r_2 > r_1$). Since $\mathrm{end\_here}$ is false on $[j, k - 1]$ and $r_1 - 1, r_2 - 1 \in [j, k - 1]$, $\mathrm{two\_resets}$ holds at $j$.
- Otherwise, $k > j$, $c(j) = c(k)$, and $k - j < 2m$, which forces $k - j = m$. Since the simulated play obeys the ATM transition rule, $(\tau_j, \tau_k) \in H$, so $\mathrm{h\_match}$ holds at $j$ (via $\mathrm{first\_end}$ landing at $k$).

Thus $\mathrm{horiz\_ok}$ holds at every $j < g$, whence $w \models \mathrm{e\_wins}$, contradicting $w \not\models \mathrm{e\_wins}$. Therefore $z$ is a winning strategy for `Saboteur`. $\square$

---

## 5. Putting Everything Together

Combining Lemma 19 of Pistore & Vardi (2007), Theorem 1, and Section 4:
- For any fixed canonical path quantifier $\alpha \in \{A, AE, EA, AEA, EAE, (AE)^\omega, (EA)^\omega\}$:
  - **Membership in `2EXPTIME`:** Lemma 19 of Pistore & Vardi (2007) decides planning for $\alpha.\psi$ on any fixed domain (in particular $D'_{\mathrm{bin}}$) in time $2^{2^{O(|\psi|)}}$.
  - **`2EXPTIME`-hardness:** Given an instance $x$ of a fixed `AEXPSPACE`-complete (`2EXPTIME`-complete) language $L$ decided by $M$, construct $\psi_{M, x} \in \text{Safety-LTL}$ in polynomial time. By Section 4.5, `Saboteur` wins $M$ on $x$ iff $(D_{\mathrm{bin}}, A.\phi_{M, x})$ has a plan; by Theorem 1, this holds iff $(D'_{\mathrm{bin}}, \alpha.\psi_{M, x})$ has a plan.
- By contrast, for $\alpha = E$, Pistore & Vardi (2007, p. 127) show planning is `PSPACE`-complete (and Safety Collapse does not equate $E$ with $EA$ or $A$, as witnessed by the trees verified in `verify.py`).

This proves Pistore & Vardi's conjecture in full. $\blacksquare$

---

## Scope and Non-Claims

- In the convention of Lemma 19 and Theorem 20 of Pistore & Vardi (2007), the upper bound holds for every fixed domain $D$, and the matching `2EXPTIME`-hardness means there exists a fixed domain $D'$ (here the 6-state, 3-action domain $D'_{\mathrm{bin}}$, or Theorem 20's domain augmented with `reset` for any $|\Gamma_0| \ge 2$) on which planning for $\alpha.\psi$ is `2EXPTIME`-hard for every canonical $\alpha \ne E$. Degenerate domains (e.g., a 1-state deterministic self-loop) do not encode alternating games and collapse to `PSPACE`-complete or simpler, just as in Theorem 20 itself.
- The hardness holds for full LTL (and in fact for `Safety-LTL` = $\mathrm{LTL}[\mathbf{X}, \mathbf{R}]$ in NNF) as the inner formula; it does not apply to restricted inner-formula classes such as reachability $\mathbf{F}\,q$ or maintainability $\mathbf{G}\,q$ (Section 6 of the paper).
- The separate open question on the complexity of *model checking* $(AE)^\omega.\phi$ and $(EA)^\omega.\phi$ (Section 5.3, p. 127) is not addressed.
- The `AEXPSPACE` $\to$ `Safety-LTL` construction in Section 4 is completely self-contained and avoids any reliance on how Saboteur's illegal tile moves are handled in the erratum of Artale et al. (arXiv:2211.14913v2).

## References

- M. Pistore and M. Y. Vardi (2007). *The Planning Spectrum — One, Two, Three, Infinity*. Journal of Artificial Intelligence Research 30:101–132. `doi:10.1613/jair.1909`.
- A. Artale, L. Geatti, N. Gigante, A. Mazzullo, and A. Montanari (2023). *Complexity of Safety and coSafety Fragments of Linear Temporal Logic*. AAAI-23 / `arXiv:2211.14913v2` (Theorem 6).
- A. K. Chandra, D. C. Kozen, and L. J. Stockmeyer (1981). *Alternation*. Journal of the ACM 28(1):114–133.
