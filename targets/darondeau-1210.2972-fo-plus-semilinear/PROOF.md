# Proof: Undecidability of $\mathrm{MC}_{\mathrm{URG}}(\mathrm{FO}(\xrightarrow{+}))$ for Effectively Semilinear Petri Net Reachability Sets

This resolves **Table 1, row 2** of Darondeau, Demri, Meyer, and Morvan (*FSTTCS 2011*, *LIPIcs* **13**:140–151, p. 150; and *LMCS* **8**(4:9)2012, `arXiv:1210.2972v2`, §5 Table 1, line 3421 / VoR p. 26), which marks $\mathrm{MC}_{\mathrm{URG}}(\mathrm{FO}(\xrightarrow{+}))$ restricted to Petri nets with effectively semilinear reachability sets as **`open`**.

*(Note: Table 1 row 3 / Open Problem 5 for $\mathrm{FO}(\xrightarrow{*})$ is already resolved separately in `targets/darondeau-1210.2972-semilinear-fo-reach/`. This proof covers $\mathrm{FO}(\xrightarrow{+})$ strictly, using only $\xrightarrow{+}$.)*

## Theorem

$\mathrm{MC}_{\mathrm{URG}}(\mathrm{FO}(\xrightarrow{+}))$, restricted to the class of Petri nets whose reachability set is effectively semilinear, is **undecidable** — even for a single fixed sentence using only the strict reachability predicate $\xrightarrow{+}$ (no `=`, no `init`, no `->`, no `->*`).

Specifically, there is a computable transformation mapping every Petri net $N = (P, T, F, M_0)$ to a Petri net $\widehat{N} = (\widehat{P}, \widehat{T}, \widehat{F}, \widehat{M}_0)$ (with $|P| + 6$ places and $|T| + 3|P| + 11$ transitions) whose reachability set $\mathrm{Reach}(\widehat{N})$ is explicitly given as a union of $|P| + 6$ linear sets (computable in $O(|P|)$ time, independent of $T$ and $M_0$), together with a computable formula translation $\phi \mapsto \widehat{\phi}$ in $\mathrm{FO}(\xrightarrow{+})$ introducing neither `=`, nor `init`, nor `->`, nor `->*`, such that for every sentence $\phi \in \mathrm{FO}(\xrightarrow{+})$ (optionally with `=`),
$$
\mathrm{URG}(N) \models \phi \iff \mathrm{URG}(\widehat{N}) \models \widehat{\phi}.
$$
Combining this with undecidability of $\mathrm{MC}_{\mathrm{URG}}(\mathrm{FO}(\xrightarrow{+}))$ for a fixed sentence (*FSTTCS 2011* Prop. 4.1; *LMCS 2012* Corollary `corollary-undecibility-FOtransitive`) establishes undecidability for a fixed sentence $\widehat{\phi}$.

*(Recall from §2.1–2.2 of the paper that for a Petri net $N = (P, T, F, M_0)$, $\mathrm{URG}(N)$ has domain $\mathrm{Reach}(N)$, edge relation $M \to M'$ iff $\exists t \in T.\, M[t\rangle M'$, and strict reachability $\xrightarrow{+} = (\to)^+$. A transition $t$ is in self-loop with a place $p$ iff $F(p, t) = F(t, p) > 0$.)*

---

## 1. Construction of $\widehat{N}$

Let $N = (P, T, F, M_0)$ be an arbitrary Petri net with $P = \{q_1, \dots, q_n\}$ ($n \ge 0$). Introduce six fresh places $p'_0, p_s, r, p_0, p_1, p_2$ and set
$$
\widehat{P} = P \uplus \{p'_0, p_s, r, p_0, p_1, p_2\}.
$$
Write a marking of $\widehat{N}$ as $(m;\, a', s, \rho, a_0, a_1, a_2) \in \mathbb{N}^n \times \mathbb{N}^6$, where $m \in \mathbb{N}^n$ gives the token counts on $P$ and $(a', s, \rho, a_0, a_1, a_2)$ gives the token counts on $(p'_0, p_s, r, p_0, p_1, p_2)$.

The initial marking is
$$
\widehat{M}_0 = x_0 := (\vec{0};\, 1, 0, 0, 0, 0, 0).
$$
Also write $x_1 := (\vec{0};\, 0, 1, 0, 0, 1, 0)$ and $x_2 := (\vec{0};\, 0, 0, 0, 1, 1, 0)$.

The transition set $\widehat{T}$ consists of six groups (all unlisted arc weights are $0$):

1. **Initial branching:**
   - $t_1$: $\widehat{F}(p'_0, t_1) = 1$, $\widehat{F}(t_1, p_s) = 1$, $\widehat{F}(t_1, p_1) = 1$.
   - $t_2$: $\widehat{F}(p'_0, t_2) = 1$, $\widehat{F}(t_2, p_0) = 1$, $\widehat{F}(t_2, p_1) = 1$.
2. **Entry transition into $N$:**
   - $t_{\mathrm{start}}$: $\widehat{F}(p_s, t_{\mathrm{start}}) = 1$, $\widehat{F}(p_1, t_{\mathrm{start}}) = \widehat{F}(t_{\mathrm{start}}, p_1) = 1$, $\widehat{F}(t_{\mathrm{start}}, r) = 1$, and $\widehat{F}(t_{\mathrm{start}}, q_i) = M_0(q_i)$ for all $q_i \in P$.
3. **Simulated transitions of $N$:** for each $t \in T$, a transition $\hat{t}$ agreeing with $t$ on $P$ ($\widehat{F}(q, \hat{t}) = F(q, t)$ and $\widehat{F}(\hat{t}, q) = F(t, q)$ for all $q \in P$), in self-loop with both $p_1$ and $r$ ($\widehat{F}(p_1, \hat{t}) = \widehat{F}(\hat{t}, p_1) = 1$, $\widehat{F}(r, \hat{t}) = \widehat{F}(\hat{t}, r) = 1$).
4. **Brownian switches:**
   - $s_{12}$: $\widehat{F}(p_0, s_{12}) = \widehat{F}(s_{12}, p_0) = 1$, $\widehat{F}(p_1, s_{12}) = 1$, $\widehat{F}(s_{12}, p_2) = 1$.
   - $s_{21}$: $\widehat{F}(p_0, s_{21}) = \widehat{F}(s_{21}, p_0) = 1$, $\widehat{F}(p_2, s_{21}) = 1$, $\widehat{F}(s_{21}, p_1) = 1$.
5. **Brownian subnet $\mathrm{Br}$:** for each $q \in P \cup \{p_s, r\}$:
   - $\mathrm{inc}_q$: in self-loop with $p_2$ ($\widehat{F}(p_2, \mathrm{inc}_q) = \widehat{F}(\mathrm{inc}_q, p_2) = 1$), $\widehat{F}(\mathrm{inc}_q, q) = 1$.
   - $\mathrm{dec}_q$: in self-loop with $p_2$ ($\widehat{F}(p_2, \mathrm{dec}_q) = \widehat{F}(\mathrm{dec}_q, p_2) = 1$), $\widehat{F}(q, \mathrm{dec}_q) = 1$.
6. **Drop transitions from $B_1$ to $A$:**
   - For each $q \in P \cup \{r\}$: $d_q$ has $\widehat{F}(p_0, d_q) = 1$, $\widehat{F}(p_1, d_q) = \widehat{F}(d_q, p_1) = 1$, and $\widehat{F}(q, d_q) = \widehat{F}(d_q, q) = 1$.
   - $d_{p_s, 2}$ has $\widehat{F}(p_0, d_{p_s, 2}) = 1$, $\widehat{F}(p_1, d_{p_s, 2}) = \widehat{F}(d_{p_s, 2}, p_1) = 1$, and $\widehat{F}(p_s, d_{p_s, 2}) = \widehat{F}(d_{p_s, 2}, p_s) = 2$.

Clearly $|\widehat{P}| = n + 6$ and $|\widehat{T}| = 2 + 1 + |T| + 2 + 2(n+2) + (n+2) = |T| + 3n + 11$.

---

## 2. Exact Characterization and Effective Semilinearity of $\mathrm{Reach}(\widehat{N})$

Define the five pairwise disjoint sets:
\begin{align*}
S_0 &= \{x_0\} = \{(\vec{0};\, 1, 0, 0, 0, 0, 0)\}, \\
S_1 &= \{x_1\} = \{(\vec{0};\, 0, 1, 0, 0, 1, 0)\}, \\
B_1 &= \{(m;\, 0, s, \rho, 1, 1, 0) : m \in \mathbb{N}^n,\; s, \rho \in \mathbb{N}\}, \\
B_2 &= \{(m;\, 0, s, \rho, 1, 0, 1) : m \in \mathbb{N}^n,\; s, \rho \in \mathbb{N}\}, \\
A   &= \{(m;\, 0, s, \rho, 0, 1, 0) : m \in \mathbb{N}^n,\; s, \rho \in \mathbb{N},\; (m, s, \rho) \notin \{(\vec{0}, 0, 0),\, (\vec{0}, 1, 0)\}\}.
\end{align*}
Let $U := S_0 \cup S_1 \cup B_1 \cup B_2 \cup A$.

### Lemma 1 (Exact reachability set and effective semilinearity)

$\mathrm{Reach}(\widehat{N}) = U$, and $U$ is effectively semilinear.

*Proof.* **($\mathrm{Reach}(\widehat{N}) \subseteq U$.)** Clearly $x_0 \in S_0 \subseteq U$. We verify that $U$ is closed under every transition of $\widehat{N}$:
- From $x_0 \in S_0$: only $t_1$ (leading to $x_1 \in S_1$) and $t_2$ (leading to $x_2 \in B_1$) are enabled, since $p_s = r = p_0 = p_1 = p_2 = 0$.
- From $x_1 \in S_1$: since $p'_0 = r = p_0 = p_2 = 0$, the **only** enabled transition is $t_{\mathrm{start}}$, which fires to $y_0 := (M_0;\, 0, 0, 1, 0, 1, 0)$. Since $\rho = 1 \ge 1$, $(M_0, 0, 1) \notin \{(\vec{0}, 0, 0), (\vec{0}, 1, 0)\}$, so $y_0 \in A$.
- From $B_1$ (where $(a', a_0, a_1, a_2) = (0, 1, 1, 0)$): $t_1, t_2, s_{21}$, and all transitions in $\mathrm{Br}$ are disabled. Firing $t_{\mathrm{start}}$ or $\hat{t}$ preserves $(a', a_0, a_1, a_2) = (0, 1, 1, 0)$ and keeps $(m, s, \rho) \in \mathbb{N}^{n+2}$, staying in $B_1$. Firing $s_{12}$ yields $(0, 1, 0, 1)$, entering $B_2$. Firing $d_q$ ($q \in P \cup \{r\}$) changes $a_0$ from $1$ to $0$ while guaranteeing the resulting marking has value $\ge 1$ on $q$, so $(m, s, \rho) \notin \{(\vec{0}, 0, 0), (\vec{0}, 1, 0)\}$, entering $A$. Firing $d_{p_s, 2}$ changes $a_0$ from $1$ to $0$ while guaranteeing $s \ge 2$, entering $A$.
- From $B_2$ (where $(a', a_0, a_1, a_2) = (0, 1, 0, 1)$): only $s_{21}$ (entering $B_1$) and $\mathrm{Br}$ (preserving $(a', a_0, a_1, a_2) = (0, 1, 0, 1)$, staying in $B_2$) are enabled.
- From $A$ (where $(a', a_0, a_1, a_2) = (0, 0, 1, 0)$ and $(m, s, \rho) \notin \{(\vec{0}, 0, 0), (\vec{0}, 1, 0)\}$): only $t_{\mathrm{start}}$ (if $s \ge 1$) and $\hat{t}$ (if $\rho \ge 1$) may be enabled. Both preserve $(a', a_0, a_1, a_2) = (0, 0, 1, 0)$ and leave the resulting marking with $\rho' \ge 1$ ($t_{\mathrm{start}}$ adds $1$ to $r$, while $\hat{t}$ preserves $r$), so both stay in $A$.

Thus $\mathrm{Reach}(\widehat{N}) \subseteq U$. In particular, we have **phase monotonicity**:
$$
S_0 \text{ has no incoming edges;}\quad S_1 \text{ has only } x_0 \to x_1;\quad B_1 \cup B_2 \text{ cannot be reached from } S_1 \cup A;\quad A \text{ is forward-closed.}
$$

**($U \subseteq \mathrm{Reach}(\widehat{N})$.)**
- $x_0 \in \mathrm{Reach}(\widehat{N})$, $x_0 \xrightarrow{t_1} x_1$, and $x_0 \xrightarrow{t_2} x_2$.
- Any $(m;\, 0, s, \rho, 1, 0, 1) \in B_2$ is reached from $x_2$ by firing $s_{12}$, then $\mathrm{inc}_q$ exactly $m(q)$ times for each $q \in P$, $\mathrm{inc}_{p_s}$ exactly $s$ times, and $\mathrm{inc}_r$ exactly $\rho$ times.
- Any $(m;\, 0, s, \rho, 1, 1, 0) \in B_1$ is reached from $(m;\, 0, s, \rho, 1, 0, 1) \in B_2$ by firing $s_{21}$.
- Any $(m;\, 0, s, \rho, 0, 1, 0) \in A$ has $(m, s, \rho) \notin \{(\vec{0}, 0, 0), (\vec{0}, 1, 0)\}$, so either $m(q) \ge 1$ for some $q \in P$, or $\rho \ge 1$, or $s \ge 2$. Reach $(m;\, 0, s, \rho, 1, 1, 0) \in B_1$ and fire the corresponding $d_q$, $d_r$, or $d_{p_s, 2}$.

**($U$ is effectively semilinear.)** Writing $e_p \in \mathbb{N}^{\widehat{P}}$ for the unit vector at place $p$ and $K := \{e_q : q \in P \cup \{p_s, r\}\}$, we have the explicit finite union of $n + 6$ linear sets:
$$
U = (x_0 + \emptyset^*) \;\cup\; (x_1 + \emptyset^*) \;\cup\; (e_{p_0} + e_{p_1} + K^*) \;\cup\; (e_{p_0} + e_{p_2} + K^*) \;\cup\; \bigcup_{q \in P \cup \{r\}} (e_{p_1} + e_q + K^*) \;\cup\; (e_{p_1} + 2e_{p_s} + K^*).
$$
This representation is directly computable from $P$. $\square$

### Lemma 2 (Self-reachability in $B_1 \cup B_2$ and embedding of $\mathrm{URG}(N)$)

1. For every $b \in B_1 \cup B_2$, we have $b \xrightarrow{+}_{\widehat{N}} b$.
2. Define $\iota : \mathrm{Reach}(N) \to A$ by $\iota(m) := (m;\, 0, 0, 1, 0, 1, 0)$. Then:
   $$
   \{w \in \mathrm{Reach}(\widehat{N}) : x_1 \xrightarrow{+}_{\widehat{N}} w\} = \iota(\mathrm{Reach}(N)),
   $$
   and for all $m, m' \in \mathrm{Reach}(N)$, $m \xrightarrow{+}_N m' \iff \iota(m) \xrightarrow{+}_{\widehat{N}} \iota(m')$ and $m = m' \iff \iota(m) = \iota(m')$.

*Proof.*
1. If $b \in B_1$, fire $s_{12}; s_{21}$ (a 2-step cycle returning to $b$). If $b \in B_2$, fire $s_{21}; s_{12}$ (a 2-step cycle returning to $b$).
2. From $x_1$, the unique enabled transition is $t_{\mathrm{start}}$, leading to $\iota(M_0) = (M_0;\, 0, 0, 1, 0, 1, 0)$. From any marking of the form $(m;\, 0, 0, 1, 0, 1, 0)$, since $p'_0 = p_s = p_0 = p_2 = 0$ and $p_1 = r = 1$, the enabled transitions of $\widehat{N}$ are precisely $\{\hat{t} : t \in T,\; m[t\rangle_N\}$, each firing to $(m';\, 0, 0, 1, 0, 1, 0)$ where $m[t\rangle_N m'$. By induction on path length, $\{w : x_1 \xrightarrow{+}_{\widehat{N}} w\} = \iota(\mathrm{Reach}(N))$ (note $\iota(M_0)$ is included via the 1-step transition $x_1 \xrightarrow{t_{\mathrm{start}}} \iota(M_0)$, and $x_1$ is excluded because every successor of $x_1$ has $\rho = 1 \neq 0$). Since $\iota$ is injective and preserves and reflects single-step transitions on the forward-closed set $\iota(\mathrm{Reach}(N))$, $\iota$ preserves and reflects $\xrightarrow{+}$. $\square$

---

## 3. Undecidability of $\mathrm{MC}_{\mathrm{URG}}(\mathrm{FO}(\xrightarrow{+}))$ on Effectively Semilinear Nets

Given a sentence $\phi \in \mathrm{FO}(\xrightarrow{+})$ (optionally using `=`), define
$$
\widehat{\phi} \;\equiv\; \exists x_0\,\exists x_1\,\Bigl(\neg\exists w\,(w \xrightarrow{+} x_0) \;\land\; (x_0 \xrightarrow{+} x_1) \;\land\; \neg\exists z\,(x_0 \xrightarrow{+} z \land z \xrightarrow{+} x_1) \;\land\; \mathrm{rel}_{x_1}(\phi)\Bigr),
$$
where $\mathrm{rel}_{x_1}$ fixes atomic formulas ($u \xrightarrow{+} v$ and, if present, $u = v$), commutes with $\neg, \land, \lor$, and relativizes quantifiers via $\mathrm{rel}_{x_1}(\forall u\,\psi) = \forall u\,(x_1 \xrightarrow{+} u \Rightarrow \mathrm{rel}_{x_1}(\psi))$ and $\mathrm{rel}_{x_1}(\exists u\,\psi) = \exists u\,(x_1 \xrightarrow{+} u \land \mathrm{rel}_{x_1}(\psi))$ (renaming bound variables if needed to avoid capture of $x_1$).

### Lemma 3 (Correctness for $\mathrm{FO}(\xrightarrow{+})$)

$\mathrm{URG}(N) \models \phi \iff \mathrm{URG}(\widehat{N}) \models \widehat{\phi}$.

*Proof.* First determine all pairs $(a, b) \in U \times U$ satisfying
$$
\theta^+(a, b) \;\equiv\; \neg\exists w\,(w \xrightarrow{+} a) \;\land\; (a \xrightarrow{+} b) \;\land\; \neg\exists z\,(a \xrightarrow{+} z \land z \xrightarrow{+} b).
$$
- Since $x_0$ has no incoming edges while every $u \in U \setminus \{x_0\}$ satisfies $x_0 \xrightarrow{+} u$ (by Lemma 1), $\neg\exists w\,(w \xrightarrow{+} a)$ holds iff $a = x_0$.
- For $a = x_0$:
  - $b = x_0$ fails $x_0 \xrightarrow{+} x_0$ (since $x_0$ has no incoming edges).
  - $b = x_1$ satisfies $x_0 \xrightarrow{+} x_1$ (via $t_1$). By phase monotonicity (Lemma 1), the only marking in $U$ with an edge to $x_1$ is $x_0$, and no nonempty path leads from $x_0$ to $x_0$; hence no $z \in U$ satisfies $x_0 \xrightarrow{+} z \land z \xrightarrow{+} x_1$. So $\theta^+(x_0, x_1)$ holds.
  - $b \in B_1 \cup B_2$ satisfies $x_0 \xrightarrow{+} b$ and, by Lemma 2(1), $b \xrightarrow{+} b$; taking $z = b$ falsifies $\neg\exists z\,(x_0 \xrightarrow{+} z \land z \xrightarrow{+} b)$.
  - $b \in A$ is reached from some $z \in B_1$ by a single drop transition (proof of Lemma 1), so $x_0 \xrightarrow{+} z \land z \xrightarrow{+} b$ holds, falsifying $\theta^+(x_0, b)$.

Thus $(x_0, x_1)$ is the **unique** pair in $U \times U$ satisfying $\theta^+$. Since $\iota(\mathrm{Reach}(N)) = \{w \in U : x_1 \xrightarrow{+} w\}$ is isomorphic to $\mathrm{URG}(N)$ under $(\xrightarrow{+}, =)$ (Lemma 2(2)) and nonempty (it contains $\iota(M_0)$), structural induction shows that for any subformula $\psi$ of $\phi$ and any valuation $\nu$ mapping the free variables of $\psi$ into $\mathrm{Reach}(N)$, $\mathrm{URG}(\widehat{N}), [x_1 \mapsto x_1] \cup (\iota \circ \nu) \models \mathrm{rel}_{x_1}(\psi) \iff \mathrm{URG}(N), \nu \models \psi$. Hence $\mathrm{URG}(\widehat{N}) \models \widehat{\phi} \iff \mathrm{URG}(N) \models \phi$. $\square$

---

## 4. Conclusion

By Lemmas 1 and 3, $\mathrm{MC}_{\mathrm{URG}}(\mathrm{FO}(\xrightarrow{+}))$ on general Petri nets reduces computably to its restriction to Petri nets with effectively semilinear reachability sets (using only $\xrightarrow{+}$, with no `=`, `init`, `->`, or `->*`). By undecidability of the general problem for a fixed sentence (*FSTTCS 2011* Prop. 4.1; *LMCS 2012* Corollary `corollary-undecibility-FOtransitive`), $\mathrm{MC}_{\mathrm{URG}}(\mathrm{FO}(\xrightarrow{+}))$ restricted to effectively semilinear Petri net reachability sets is undecidable (even for a single fixed sentence). $\blacksquare$
