# Exact $\Pi_2^p$-Completeness for All Six Remaining Entries of Table 1 in `arXiv:cs/0207084v1`

**Source problem:** Philippe Besnard, Torsten Schaub, Hans Tompits, and Stefan Woltran, *"Paraconsistent Reasoning via Quantified Boolean Formulas, I: Axiomatising Signed Systems"*, `arXiv:cs/0207084v1 [cs.LO]` (25 Jul 2002; *PCL 2002* workshop version, 15 pp. declared / 16 pp. rendered — **verified primary source**; companion conference version in *JELIA 2002*, LNCS 2424, pp. 320–331, `doi:10.1007/3-540-45757-7_27`, paywalled VoR not inspected). Age: **24.4 yr**.

**Exact open entries (Table 1, p. 14; Theorem 10, p. 13):** *"all entries denote completeness results, except where a membership relation is explicitly stated."* Six entries of Table 1 record only upper bounds **`in Π_2^p`** without matching hardness proofs:
1. $T_0 = (D_\Sigma, W^\pm)$: **$\vdash_p^\pm$** and **$\vdash_{ph}^\pm$** (prudent signed consequence, ordinary and hierarchic);
2. $T_1 = (D_\Sigma^1, W_I^\pm)$: **$\vdash_p$** and **$\vdash_{ph}$** (prudent unsigned consequence, ordinary and hierarchic);
3. $T_2 = (D_\Sigma^2, W_I^\pm)$: **$\vdash_p$** and **$\vdash_{ph}$** (prudent unsigned consequence, ordinary and hierarchic).

---

## 1. Main Theorem

> **Theorem.** All six entries listed above — $\vdash_p^\pm$ and $\vdash_{ph}^\pm$ over $T_0 = (D_\Sigma, W^\pm)$, and $\vdash_p$, $\vdash_{ph}$ over $T_1 = (D_\Sigma^1, W_I^\pm)$ and $T_2 = (D_\Sigma^2, W_I^\pm)$ — are **$\Pi_2^p$-complete**, even when the query $\phi$ is a single propositional atom $g$. (For the hierarchic relations, hardness holds already under the constant ranking function $\varrho(v) = 1$ for all $v \in \Sigma$.)

Thus every non-dash cell of Table 1 in `arXiv:cs/0207084v1` is now a tight completeness result.

---

## 2. Preliminaries (Exact Definitions from `arXiv:cs/0207084v1`)

We recall the notation from Sections 2–4 of `cs/0207084v1`:
- For a formula $\alpha \in \mathcal{L}_\Sigma$, $\alpha^\pm \in \mathcal{L}_{\Sigma^\pm}$ replaces each positive occurrence of $v \in \Sigma$ by $v^+$ and each negative occurrence by $\neg v^-$. Equivalently, pushing $\neg$ inward to negation normal form (NNF), every positive literal $v$ becomes $v^+$ and every negative literal $\neg v$ becomes $v^-$. Thus $\alpha^\pm$ is monotone (positive) in all atoms of $\Sigma^\pm$.
- For a finite $W \subseteq \mathcal{L}_\Sigma$, the three finite default theories $T_r = (D_r, V_r) \in \mathcal{D}^*(W)$ ($r \in \{0, 1, 2\}$) are:
  - $T_0 = (D_W, W^\pm)$ where $D_W = \{\delta_v \mid v \in \mathrm{var}(W)\}$ and $\delta_v = \frac{: v^+ \equiv \neg v^-}{(v \equiv v^+) \wedge (\neg v \equiv v^-)}$.
  - For $T_1, T_2$, the fact base $W_I^\pm$ is obtained from $W^\pm$ by assigning distinct indices from $I$ to all occurrences of atoms in $W$ and replacing each $v^+$ (resp. $v^-$) by $v_i^+$ (resp. $v_i^-$) **provided that $v$ has complementary occurrences in $W$** (`cs/0207084v1`, p. 7); any atom $v$ occurring in only one polarity in $W$ remains **unindexed** ($v^+$ or $v^-$) across all its occurrences in $W_I^\pm$, even if it occurs multiple times in that polarity.
  - $T_1 = (D_W^1, W_I^\pm)$ with $\delta_v^{i,j} = \frac{: (v \equiv v_i^+) \wedge (\neg v \equiv v_j^-)}{(v \equiv v_i^+) \wedge (\neg v \equiv v_j^-)}$ (form (3)) for every pair of complementary occurrences $i$ (positive) and $j$ (negative) of $v$ in $W$, and $\delta_v$ (form (1)) if $v$ has only one polarity in $W$.
  - $T_2 = (D_W^2, W_I^\pm)$ with $\delta_v^{i+} = \frac{: v \equiv v_i^+}{v \equiv v_i^+}$ and $\delta_v^{j-} = \frac{: \neg v \equiv v_j^-}{\neg v \equiv v_j^-}$ (form (4)) for every positive occurrence $i$ and negative occurrence $j$ of $v$ when $v$ has complementary occurrences in $W$, and $\delta_v$ (form (1)) if $v$ has only one polarity in $W$.
- By Definition 2 (p. 5), Theorem 4 (p. 9), and Theorem 5 (p. 9), $\mathrm{Cn}(V_r \cup c(C))$ is an extension of $T_r$ iff $j(C)$ is a maximal subset of $j(D_r)$ consistent with $V_r$. Define
  $$\mathrm{Free}(T_r) := \bigcap_{\text{MCS } C \subseteq D_r} C,$$
  where the intersection ranges over all $C \subseteq D_r$ such that $j(C)$ is a maximal subset of $j(D_r)$ consistent with $V_r$. Note that:
  - For every default $\delta$ of form (3) or (4) (atoms with complementary occurrences in $T_1, T_2$), we have $c(\delta) = j(\delta)$ identically.
  - For every default $\delta_v = \frac{: v^+ \equiv \neg v^-}{(v \equiv v^+) \wedge (\neg v \equiv v^-)}$ of form (1) (all defaults in $T_0$, and the single default $\delta_v$ for each single-polarity atom $v$ in $T_1, T_2$), we have $c(\delta_v) \models j(\delta_v)$, and the unsigned atom $v$ occurs in no formula of $V_r$, $j(D_r)$, or $c(D_r \setminus \{\delta_v\})$. Hence any model of $V_r \cup j(C)$ extends/updates to a model of $V_r \cup c(C)$ by setting $v := v^+$ for each $\delta_v \in C$; conversely, since $c(\delta) \models j(\delta)$ for every $\delta \in D_r$, every model of $V_r \cup c(C)$ satisfies $V_r \cup j(C)$.
  Thus, for all $r \in \{0, 1, 2\}$ and all $C \subseteq D_r$, $V_r \cup j(C)$ is consistent iff $V_r \cup c(C)$ is consistent. Because $j$ and $c$ are injective on $D_r$, maximal consistent subsets of $j(D_r)$ match maximal consistent subsets of $D_r$, so $\delta \in \mathrm{Free}(T_r)$ iff for every $C \subseteq D_r$ with $V_r \cup c(C)$ consistent, $V_r \cup c(C \cup \{\delta\})$ is also consistent. (On the full theory $(D, V_r) \in \mathcal{D}(W)$, each extension $E = \mathrm{Cn}(V_r \cup c(C))$ has generating consequents $\Pi_E = c(C)$ with all defaults in $D \setminus D_r$ unconditionally included via Theorem 4 and eliminated by Lemma 1.)
- By Definitions 2–3 (pp. 5–6) and Lemma 1 (p. 9), for an unsigned query $\phi \in \mathcal{L}_\Sigma$:
  - $W \vdash_p \phi \iff \phi \in \mathrm{Cn}(V_r \cup c(\mathrm{Free}(T_r)))$;
  - $W \vdash_p^\pm \phi \iff \phi^\pm \in \mathrm{Cn}(V_0 \cup c(\mathrm{Free}(T_0)) \cup c(D_\phi))$ (where $D_\phi = \{\delta_v \mid v \in \mathrm{var}(\phi) \setminus \mathrm{var}(W)\}$).
  When $\phi = g \in \mathrm{var}(W)$ is a single atom appearing in $W$, we have $D_\phi = \emptyset$ and $\phi^\pm = g^+$.
- Under the constant ranking function $\varrho(v) = 1$ for all $v \in \Sigma$, on $(D, V_r) \in \mathcal{D}(W)$ Definition 4 (p. 8) sets $D_1 = D$ and $D_n = \emptyset$ for all $n \neq 1$. By Definition 5 (p. 8), $E_1 = V_r$, $E_2$ is an extension of $(D_1, V_r) = (D, V_r)$ (hence deductively closed), and $E_{n+1} = \mathrm{Cn}(E_n) = E_2$ for all $n \ge 2$; thus the hierarchic extensions coincide identically with the ordinary extensions, so $\vdash_{ph}$ coincides with $\vdash_p$ and $\vdash_{ph}^\pm$ coincides with $\vdash_p^\pm$.

---

## 3. Proof of the Main Theorem

**Membership in $\Pi_2^p$.** Already proved in Section 5 (p. 13, Table 1) of `cs/0207084v1`.

**$\Pi_2^p$-hardness.** We give a single uniform polynomial-time reduction that simultaneously establishes $\Pi_2^p$-hardness of all six entries.

Let $\Phi = \forall X \exists Y\,\theta(X, Y)$ be an instance of $\mathrm{QBF}_{2,\forall}$ (`cs/0207084v1`, Proposition 2, p. 13), where $X = \{x_1, \ldots, x_n\}$ ($n \ge 1$; if $n = 0$ add a dummy unused variable $x_1$ to $X$) and $Y = \{y_1, \ldots, y_m\}$ ($m \ge 0$) are disjoint sets of propositional variables and $\theta$ is a propositional formula over $X \cup Y$ using connectives $\{\neg, \wedge, \vee\}$ (in particular, 3-DNF suffices by Proposition 2; note `cs/0207084v1` §2.1 defines occurrence polarity over $\{\neg, \wedge, \vee\}$ and omits $\equiv$).

Introduce fresh, pairwise distinct atoms $s, z, g, p_1, \ldots, p_n, q_1, \ldots, q_n$ disjoint from $X \cup Y$, and define the finite set of formulas
$$W := \{\, s,\; \neg s \vee (\theta \wedge z \wedge g) \,\} \;\cup\; \{\, p_i,\; q_i,\; \neg p_i \vee x_i,\; \neg q_i \vee \neg x_i \mid 1 \le i \le n \,\},$$
with atomic query $\phi := g$ (and, for the hierarchic relations, the constant ranking $\varrho(v) = 1$ on $\mathrm{var}(W)$, likewise encoded in linear time). Clearly $(W, g)$ is constructible in polynomial time (in fact, linear time) from $\Phi$, and $g \in \mathrm{var}(W)$ occurs exactly once in $W$, positively (in $\neg s \vee (\theta \wedge z \wedge g)$). Similarly, $z$ occurs exactly once positively, and each of $s, p_1, \ldots, p_n, q_1, \ldots, q_n$ occurs exactly once positively and exactly once negatively in $W$.

For each $r \in \{0, 1, 2\}$, let $T_r = (D_r, V_r)$ be the corresponding finite default theory in $\mathcal{D}^*(W)$, and denote by $D_r[v] \subseteq D_r$ the set of defaults for atom $v$. Denote the unique positive occurrence variable of $s$ in $V_r$ by $s_a^+$ and the unique negative occurrence variable of $s$ by $s_b^-$ (for $r = 0$, omit the subscripts $a, b$). Because $g$ and $z$ each occur only once (positively), neither has complementary occurrences in $W$, so they remain **unindexed** as $g^+$ and $z^+$ in $V_r$ for all $r \in \{0, 1, 2\}$ (and likewise any mono-polarity $y_k \in Y$ stays unindexed as $y_k^+$ or $y_k^-$ across all its occurrences in $W_I^\pm$). Specifically:
- $D_0[s] = \{\delta_s\}$, $D_1[s] = \{\delta_s^{a,b}\}$, and $D_2[s] = \{\delta_s^{a+}, \delta_s^{b-}\}$.
- For $g$ (and $z$), since it occurs only once positively, $D_r[g] = \{\delta_g\}$ is a singleton (and $g^-$ never appears in $V_r$ or in any other default); hence $\delta_g \in \mathrm{Free}(T_r)$ unconditionally for all $r \in \{0, 1, 2\}$ (and symmetrically $\delta_z \in \mathrm{Free}(T_r)$).
  *(Indeed, given any consistent $C \subseteq D_r$ and model $M \models V_r \cup c(C)$: if $\delta_g \in C$ then $M$ already models $V_r \cup c(C \cup \{\delta_g\})$; if $\delta_g \notin C$ then no formula in $V_r \cup c(C)$ mentions $g$ or $g^-$, so reassigning $M(g) := M(g^+)$ and $M(g^-) := 1 - M(g^+)$ preserves satisfaction of $V_r \cup c(C)$ and satisfies $c(\delta_g)$.)*
- For each $i \in \{1, \ldots, n\}$, $x_i$ occurs at least once positively (in $\neg p_i \vee x_i$, call that signed variable $x_{i,u_i}^+$) and at least once negatively (in $\neg q_i \vee \neg x_i$, call that signed variable $x_{i,v_i}^-$); denote the unique positive and negative occurrence indices of $p_i$ by $a_{p_i}, b_{p_i}$ and of $q_i$ by $a_{q_i}, b_{q_i}$ (all indices pairwise distinct; omit subscripts for $r = 0$).

We prove that for every $r \in \{0, 1, 2\}$:
- $\Phi$ is valid $\implies$ $W \vdash_p g$ (over $T_r$) and $W \vdash_p^\pm g$ (over $T_0$);
- $\Phi$ is invalid $\implies$ $W \not\vdash_p g$ (over $T_r$) and $W \not\vdash_p^\pm g$ (over $T_0$).

---

### Direction ($\Rightarrow$): Suppose $\Phi = \forall X \exists Y\,\theta(X, Y)$ is valid.

We first show $D_r[s] \subseteq \mathrm{Free}(T_r)$. Let $C \subseteq D_r$ be any subset such that $V_r \cup c(C)$ is consistent, and fix a model $M \models V_r \cup c(C)$. (Identify truth values with $\{0, 1\}$.)

Define an assignment $\alpha : X \to \{0, 1\}$ by $\alpha(x_i) := M(x_i)$ for $1 \le i \le n$. Since $\Phi$ is valid, there exists $\beta : Y \to \{0, 1\}$ such that $\theta(\alpha, \beta) = 1$. Extend $\beta$ to $Y \cup \{z, g\}$ by $\beta(z) = \beta(g) = 1$.

Construct a new interpretation $M'$ as follows:
1. Set $M'(s) = 1$, $M'(s_a^+) = 1$, and $M'(s_b^-) = 0$.
2. For all $1 \le i \le n$, leave $p_i, q_i$ and all their signed variables unchanged from $M$ (so $M'(w) = M(w)$).
3. For all $v \in Y \cup \{z, g\}$, set $M'(v) = \beta(v)$, set every positive signed variable of $v$ to $\beta(v)$, and set every negative signed variable of $v$ to $1 - \beta(v)$.
4. For all $1 \le i \le n$, set $M'(x_i) = M(x_i) = \alpha(x_i)$:
   - **If $r = 0$:** if $\delta_{x_i} \in C$, leave $M'(x_i^+) = M(x_i^+)$ and $M'(x_i^-) = M(x_i^-)$; if $\delta_{x_i} \notin C$, set $M'(x_i^+) = M'(x_i^-) = 1$.
   - **If $r \in \{1, 2\}$:** for each signed occurrence $w$ of $x_i$ *inside $\theta$*, if $w$ is mentioned in some default of $C$ (which forces $M(w) = M(x_i) = \alpha(x_i)$ if positive and $M(w) = 1 - \alpha(x_i)$ if negative), leave $M'(w) = M(w)$; otherwise, set $M'(w) = \alpha(x_i)$ if positive and $M'(w) = 1 - \alpha(x_i)$ if negative. Leave $M'(x_{i,u_i}^+) = M(x_{i,u_i}^+)$ and $M'(x_{i,v_i}^-) = M(x_{i,v_i}^-)$ unchanged from $M$ (these occurrences do not appear in $\theta$).

We verify that $M' \models V_r \cup c(C) \cup c(D_r[s])$:
- **$s_a^+ \in V_r$:** $M'(s_a^+) = 1$.
- **$p_i^+, q_i^+ \in V_r$:** unchanged from $M$, hence $1$.
- **$p_i^- \vee x_{i,u_i}^+$ and $q_i^- \vee x_{i,v_i}^-$ in $V_r$:** for $r = 0$, either $\delta_{x_i} \in C$ (both literals unchanged from $M$) or $\delta_{x_i} \notin C$ ($M'(x_i^+) = M'(x_i^-) = 1$). For $r \in \{1, 2\}$, all literals $p_i^-, q_i^-, x_{i,u_i}^+, x_{i,v_i}^-$ are unchanged from $M$. Thus all these clauses remain satisfied.
- **$s_b^- \vee (\theta \wedge z \wedge g)^\pm \in V_r$** *(writing $\psi^\pm$ uniformly as shorthand for $\psi_I^\pm$ when $r \in \{1, 2\}$)*: For every signed variable $w$ occurring in $(\theta \wedge z \wedge g)^\pm$:
  - if $w$ is a positive (resp. negative) occurrence of $v \in Y \cup \{z, g\}$, then $M'(w) = \beta(v)$ (resp. $1 - \beta(v)$);
  - if $w$ is a positive (resp. negative) occurrence of $x_i \in X$, then $M'(w) \ge \alpha(x_i)$ (resp. $M'(w) \ge 1 - \alpha(x_i)$) — with equality whenever $r \in \{1, 2\}$ or $\delta_{x_i} \in C$, and value $1$ when $r = 0$ and $\delta_{x_i} \notin C$.
  Since $(\theta \wedge z \wedge g)^\pm$ is monotone (positive) in all signed variables and equals $\theta(\alpha, \beta) \wedge \beta(z) \wedge \beta(g) = 1$ when evaluated at the exact $\alpha, \beta$ values, we obtain $M'((\theta \wedge z \wedge g)^\pm) = 1$.
- **$c(C)$:**
  - Defaults for $p_i, q_i$: all atoms unchanged from $M$, hence satisfied.
  - Defaults for $x_i$ in $C$: for $r = 0$, $x_i, x_i^+, x_i^-$ are unchanged from $M$; for $r \in \{1, 2\}$, $x_i$ and every signed variable mentioned in $C$ are unchanged from $M$. Hence all satisfied.
  - Defaults for $Y \cup \{z, g\}$: $M'$ assigns every positive occurrence to $\beta(v) = M'(v)$ and every negative occurrence to $1 - \beta(v) = 1 - M'(v)$, so all defaults in $D_r[v]$ are satisfied.
  - Defaults in $C \cap D_r[s]$ (and all of $D_r[s]$): $M'(s) = M'(s_a^+) = 1$ and $M'(s_b^-) = 0$, satisfying $(s \equiv s_a^+) \wedge (\neg s \equiv s_b^-)$ (and both conjuncts separately for $r = 2$).

Thus $V_r \cup c(C \cup D_r[s])$ is consistent for every consistent $C \subseteq D_r$, proving $D_r[s] \subseteq \mathrm{Free}(T_r)$.

Now take any model $N \models V_r \cup c(\mathrm{Free}(T_r))$. Since $s_a^+ \in V_r$, we have $N(s_a^+) = 1$. Since $D_r[s] \subseteq \mathrm{Free}(T_r)$, we have $N(s) = N(s_a^+) = 1$ and $N(s_b^-) = 1 - N(s) = 0$. From $s_b^- \vee (\theta \wedge z \wedge g)^\pm \in V_r$ we get $N(g^+) = 1$ (proving $W \vdash_p^\pm g$ for $r = 0$!). Finally, since $\delta_g \in \mathrm{Free}(T_r)$, we have $N(g) = N(g^+) = 1$ (proving $W \vdash_p g$ for all $r \in \{0, 1, 2\}$!).

---

### Direction ($\Leftarrow$): Suppose $\Phi = \forall X \exists Y\,\theta(X, Y)$ is invalid.

Then there exists $\alpha^* : X \to \{0, 1\}$ such that $\theta(\alpha^*, \beta) = 0$ for every $\beta : Y \to \{0, 1\}$.

Define $C^* \subseteq D_r$ to consist of:
- all defaults in $D_r[x_i]$ for all $1 \le i \le n$;
- all defaults in $D_r[v]$ for all $v \in Y \cup \{z, g\}$;
- for each $1 \le i \le n$: if $\alpha^*(x_i) = 1$, all defaults in $D_r[p_i]$ (and none in $D_r[q_i]$); if $\alpha^*(x_i) = 0$, all defaults in $D_r[q_i]$ (and none in $D_r[p_i]$);
- for $r = 2$ only: also include $\delta_s^{a+}$, and for each $1 \le i \le n$, also include $\delta_{p_i}^{a_{p_i}+}$ (if $\alpha^*(x_i) = 0$) and $\delta_{q_i}^{a_{q_i}+}$ (if $\alpha^*(x_i) = 1$).

Note that $C^*$ omits:
- $\delta_s$ (for $r = 0$), $\delta_s^{a,b}$ (for $r = 1$), and $\delta_s^{b-}$ (for $r = 2$);
- for each $i$ with $\alpha^*(x_i) = 0$: $\delta_{p_i}$ ($r=0$), $\delta_{p_i}^{a_{p_i},b_{p_i}}$ ($r=1$), and $\delta_{p_i}^{b_{p_i}-}$ ($r=2$);
- for each $i$ with $\alpha^*(x_i) = 1$: $\delta_{q_i}$ ($r=0$), $\delta_{q_i}^{a_{q_i},b_{q_i}}$ ($r=1$), and $\delta_{q_i}^{b_{q_i}-}$ ($r=2$).

Let $\delta_s^* \in D_r[s] \setminus C^*$ denote the omitted $s$-default, and for each $i$ let $\delta_i^{\mathrm{opp}} \in D_r \setminus C^*$ denote the omitted $p_i$- or $q_i$-default listed above.

**Claim 1: $V_r \cup c(C^*)$ is consistent.**
Define a model $M_0$ by:
- $M_0(s) = 1$, $M_0(s_a^+) = 1$, and $M_0(s_b^-) = 1$;
- for all $v \in Y \cup \{z, g\}$: $M_0(v) = 0$, every positive signed variable of $v$ is $0$, and every negative signed variable of $v$ is $1$;
- for all $1 \le i \le n$: $M_0(x_i) = \alpha^*(x_i)$, every positive signed variable of $x_i$ is $\alpha^*(x_i)$, and every negative signed variable of $x_i$ is $1 - \alpha^*(x_i)$;
- for all $1 \le i \le n$: $M_0(p_i) = M_0(q_i) = 1$, every positive signed variable of $p_i, q_i$ is $1$, every negative signed variable of $p_i$ is $1 - \alpha^*(x_i)$, and every negative signed variable of $q_i$ is $\alpha^*(x_i)$.

Check $V_r$: $M_0(s_a^+) = 1$; $M_0(s_b^- \vee (\theta \wedge z \wedge g)^\pm) = 1$; $M_0(p_i^+) = M_0(q_i^+) = 1$; $M_0(p_i^- \vee x_{i,u_i}^+) = (1 - \alpha^*(x_i)) \vee \alpha^*(x_i) = 1$; $M_0(q_i^- \vee x_{i,v_i}^-) = \alpha^*(x_i) \vee (1 - \alpha^*(x_i)) = 1$.
Check $c(C^*)$: all $x_i, Y, z, g$ defaults agree classically with $M_0$; when $\alpha^*(x_i) = 1$, $M_0(p_i) = M_0(p_i^+) = 1, M_0(p_i^-) = 0$ (satisfying $D_r[p_i]$), and $M_0(q_i) = M_0(q_{i,a_{q_i}}^+) = 1$ (satisfying $\delta_{q_i}^{a_{q_i}+}$ when $r = 2$); symmetrically when $\alpha^*(x_i) = 0$ (satisfying $D_r[q_i]$, and $\delta_{p_i}^{a_{p_i}+}$ when $r = 2$); and for $r = 2$, $M_0(s) = M_0(s_a^+) = 1$ (satisfying $\delta_s^{a+}$). Thus $M_0 \models V_r \cup c(C^*)$.

**Claim 2: $V_r \cup c(C^* \cup \{\delta\})$ is unsatisfiable for every $\delta \in D_r \setminus C^*$.**
Note that $D_r \setminus C^* = \{\delta_s^*\} \cup \{\delta_i^{\mathrm{opp}} \mid 1 \le i \le n\}$. Take any model $M \models V_r \cup c(C^*)$:
- For every $1 \le i \le n$: since $D_r[x_i] \subseteq C^*$, we have $M(x_{i,u_i}^+) = M(x_i)$ and $M(x_{i,v_i}^-) = 1 - M(x_i)$.
  - If $\alpha^*(x_i) = 1$: since $D_r[p_i] \subseteq C^*$ and $p_i^+ \in V_r$, we get $M(p_i^-) = 0$, so $p_i^- \vee x_{i,u_i}^+ \in V_r$ forces $M(x_i) = 1$.
  - If $\alpha^*(x_i) = 0$: since $D_r[q_i] \subseteq C^*$ and $q_i^+ \in V_r$, we get $M(q_i^-) = 0$, so $q_i^- \vee x_{i,v_i}^- \in V_r$ forces $M(x_i) = 0$.
  Hence $M|_X = \alpha^*$.
- If $M \models c(\delta_i^{\mathrm{opp}})$ for some $i$ with $\alpha^*(x_i) = 1$: then $c(\delta_i^{\mathrm{opp}})$ together with $q_i^+ \in V_r$ forces $M(q_i^-) = 0$ (for $r \in \{0, 1\}$, $q_i = q_i^+ = 1 \implies q_i^- = 0$; for $r = 2$, $\delta_{q_i}^{a_{q_i}+} \in C^*$ gives $q_i = q_{i,a_{q_i}}^+ = 1$, and $\delta_{q_i}^{b_{q_i}-}$ gives $q_{i,b_{q_i}}^- = 1 - q_i = 0$!), so $q_i^- \vee x_{i,v_i}^- \in V_r$ forces $M(x_i) = 0$, contradicting $M(x_i) = \alpha^*(x_i) = 1$. Symmetrically, if $\alpha^*(x_i) = 0$, $M \models c(\delta_i^{\mathrm{opp}})$ forces $M(x_i) = 1$, contradicting $M(x_i) = 0$.
- If $M \models c(\delta_s^*)$: together with $s_a^+ \in V_r$ (and $\delta_s^{a+} \in C^*$ when $r = 2$), this forces $M(s_b^-) = 0$. Then $s_b^- \vee (\theta \wedge z \wedge g)^\pm \in V_r$ forces $M(\theta^\pm) = 1$. Because $D_r[v] \subseteq C^*$ for every $v \in X \cup Y$ (including any mono-polarity $y_k \in Y$, whose single default $\delta_{y_k}$ binds its unique unindexed variable $y_k^+$ or $y_k^-$ across all occurrences in $W_I^\pm$), every positive signed variable of $v$ equals $M(v)$ and every negative signed variable equals $1 - M(v)$; hence $M(\theta^\pm) = \theta(M|_X, M|_Y) = \theta(\alpha^*, M|_Y) = 1$, contradicting the choice of $\alpha^*$.

**Conclusion of ($\Leftarrow$).** By Claims 1 and 2, $C^*$ is a maximal subset of $D_r$ consistent with $V_r$. Therefore $\mathrm{Free}(T_r) \subseteq C^*$. Since $M_0 \models V_r \cup c(C^*)$, we have $M_0 \models V_r \cup c(\mathrm{Free}(T_r))$, and yet $M_0(g) = M_0(g^+) = 0$. Thus $W \not\vdash_p g$ (for all $r \in \{0, 1, 2\}$) and $W \not\vdash_p^\pm g$ (for $r = 0$).

This completes the proof for all six entries of Table 1. $\square$

---

## 4. Verification Summary

The self-contained, AST-audited pure-integer script [`verify.py`](verify.py) (imports strictly `{'ast', 'sys'}`, zero floats/complex constants, zero division, zero modulo, zero bitwise operations, forbidden builtin calls blocked) verifies the reduction end-to-end by exact enumeration of all truth assignments and all maximal consistent subsets of $D_r$ (without early exit, verifying exact equality of the MCS families under $j(C)$ and $c(C)$ on **all three** theories $T_0, T_1, T_2$, verifying $j(\delta) \neq c(\delta)$ for single-polarity defaults in $T_1, T_2$, confirming unindexed $g^+, z^+$ and mono-polarity $y^\pm$, confirming $\delta_g, \delta_z \in \mathrm{Free}(T_r)$, confirming $C^* \in \mathrm{MCS}$ and $\mathrm{Free}(T_r) \subseteq C^*$ on every invalid instance via Claims 1–2 under both $c$ and $j$, confirming $D_r[s] \subseteq \mathrm{Free}(T_r)$ iff valid, confirming exact entailment/non-entailment of $g$ and $g^+$, and verifying by direct Definition 5 iteration that hierarchic extensions under $\varrho \equiv 1$ coincide identically with ordinary extensions across all empty higher blocks):
- 1-variable-$X$ suite (9 formulas: `x ∧ y`, `x ≠ y`, literal `x` and `¬x` with unused `y`, `x ∨ ¬x`, `(x ∧ y) ∨ (¬x ∧ ¬y)`, mono-polarity `y ∨ y` and `x ∧ (¬y ∨ ¬y)`, and `m = 0` case `x` with $Y = \emptyset$): verified across all three theories $T_0, T_1, T_2$ (`27` cases, including 3-level $\varrho \equiv 1$ hierarchic equality).
- 2-variable-$X$ suite (2 formulas: `∀x1,x2 ∃y ((x1 ∨ x2 ∨ y) ∧ (¬x1 ∨ ¬x2 ∨ ¬y))` [TRUE] and `∀x1,x2 ∃y ((x1 ∨ ¬x2 ∨ y) ∧ (x1 ∨ ¬x2 ∨ ¬y))` [FALSE]): exact MCS and 2-level $\varrho \equiv 1$ hierarchic equality on $T_0$ (signed & unsigned), plus explicit verification of Claims 1–2 on $T_0, T_1, T_2$ for the FALSE case (`5` checks).
- Hierarchic sanity check: `29` theories verified equal under $\varrho \equiv 1$ (`27` from suite 1 + `2` from suite 2 on $T_0$), plus a non-trivial 2-level ranking ($\varrho(s) = 1$, $\varrho(\text{other}) = 2$) on invalid `x` confirmed to yield a strict subset of the ordinary MCS family.

*(Scope & non-claims: Not formalized in Lean. Only `arXiv:cs/0207084v1` [*PCL 2002*] was verified verbatim; paywalled *JELIA 2002* and subsequent Springer LNCS chapters were not inspected here. Hierarchic hardness assumes the ranking $\varrho$ is part of the input [setting $\varrho \equiv 1$]; $\theta$ is restricted to $\{\neg, \wedge, \vee\}$; the 12 `-` cells of Table 1 are outside scope.)*
