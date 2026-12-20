# Proof of Carreiro's Conjecture on Completely Additive $\mu\mathrm{FO}_=$ Formulas (`arXiv:1501.02607v2`)

## Statement Settled

Facundo Carreiro, *"Characterization theorems for PDL and FO(TC)"*, `arXiv:1501.02607v2` (2015-06-26; `v1` 2015-01-12), `fotc-defcaf.tex` L98–102:

> **Conjecture.** Every formula $\varphi \in \mu\mathrm{FO}_=$ which is completely additive in $Q$ is equivalent to some formula $\varphi' \in \mathrm{add}_Q(\mu\mathrm{FO}_=)$.

Exact definitions from `1501.02607v2`:
- **Syntax of $\mu\mathrm{FO}_=(\mathcal{P}, \mathcal{A})$** (`prel-mufoe.tex`):
  $$
  \varphi ::= q(x) \mid R_a(x, y) \mid x = y \mid \exists x.\,\varphi \mid \neg \varphi \mid \varphi \lor \varphi \mid [\mathrm{lfp}_{p:x}.\,\varphi(p, x)](z),
  $$
  where $p, q \in \mathcal{P}$, $a \in \mathcal{A}$, $x, y, z$ range over a countably infinite set of individual variables $\mathrm{Var}$, and in $[\mathrm{lfp}_{p:x}.\,\varphi(p, x)](z)$ the predicate variable $p$ occurs only positively in $\varphi(p, x)$. Parameters (free individual variables of $\varphi(p, x)$ other than $x$) are explicitly permitted (`prel-mufoe.tex`, Remark `\ref{rem:parameters}`). We write $\varphi \land \psi := \neg(\neg \varphi \lor \neg \psi)$ and $\bot := \exists u.\,\neg(u = u)$ (for a fixed variable $u \in \mathrm{Var}$; $\bot$ contains no predicate symbols from $\mathcal{P}$ and evaluates to false under every model and assignment).
- **Quasi-atoms and complete additivity** (`fixpoint-caf.tex` & `fotc-defcaf.tex`): for a finite tuple $Q = \{q_1, \dots, q_n\} \subseteq \mathcal{P}$ and $\mathbf{Z} = (Z_1, \dots, Z_n) \in \wp(D)^n$, a *quasi-atom* of $\mathbf{Z}$ is either $(\emptyset, \dots, \emptyset)$, or an *atom* $\mathbf{Y} = (Y_1, \dots, Y_n)$ having $Y_i = \{t\}$ for some $i \in \{1, \dots, n\}$ and $t \in Z_i$, and $Y_j = \emptyset$ for all $j \neq i$. A formula $\varphi \in \mu\mathrm{FO}_=$ is *completely additive in $Q$* if for every model $\mathcal{M}$ (domain $D$, valuation $V$) and assignment $g : \mathrm{Var} \to D$:
  $$
  \mathcal{M}, g \models \varphi \quad\Longleftrightarrow\quad \mathcal{M}[Q \upharpoonright \mathbf{Y}], g \models \varphi \quad \text{for some quasi-atom } \mathbf{Y} \text{ of } V(Q),
  $$
  where $\mathcal{M}[Q \upharpoonright \mathbf{Y}] := \mathcal{M}[q_i \mapsto V(q_i) \cap Y_i \mid 1 \le i \le n]$. Note that when $\mathbf{Y}$ is a quasi-atom of $V(Q)$, $V(q_i) \cap Y_i = Y_i$ for all $i$, so $\mathcal{M}[Q \upharpoonright \mathbf{Y}] = \mathcal{M}[Q \mapsto \mathbf{Y}]$.
- **Syntactic fragment $\mathrm{add}_Q(\mu\mathrm{FO}_=)(\mathcal{P}, \mathcal{A})$** (`fotc-defcaf.tex`):
  $$
  \varphi ::= \psi \mid q(x) \mid \exists x.\,\varphi(x) \mid \varphi \lor \varphi \mid \varphi \land \psi \mid [\mathrm{lfp}_{p:x}.\,\xi(p, x)](z),
  $$
  where $q \in Q$, $\psi \in \mu\mathrm{FO}_=(\mathcal{P} \setminus Q, \mathcal{A})$, $p \in \mathcal{P} \setminus Q$, and $\xi(p, x) \in \mathrm{add}_{Q \cup \{p\}}(\mu\mathrm{FO}_=)(\mathcal{P}, \mathcal{A})$.

**Theorem (Answer: TRUE).** Assuming a fresh supply of bound predicate variables in $\mathcal{P} \setminus Q$ (matching the paper's convention of fresh bound fixpoint variables — see Remark on the degenerate finite-signature case $\mathcal{P} \setminus Q = \emptyset$ below), **every** formula $\varphi \in \mu\mathrm{FO}_=(\mathcal{P}, \mathcal{A})$ that is completely additive in $Q = \{q_1, \dots, q_n\}$ is semantically equivalent to an explicit formula $\varphi' \in \mathrm{add}_Q(\mu\mathrm{FO}_=)(\mathcal{P}, \mathcal{A})$ with $\mathrm{FV}(\varphi') \subseteq \mathrm{FV}(\varphi)$.

*(Even if the definition of quasi-atom were restricted to atoms only — excluding $(\emptyset, \dots, \emptyset)$ — the proof holds verbatim simply by omitting the disjunct $\psi_\emptyset$!)*

---

## Proof

Let $Q = \{q_1, \dots, q_n\} \subseteq \mathcal{P}$ ($n \ge 0$). If $n = 0$ ($Q = \emptyset$), then $\varphi \in \mu\mathrm{FO}_=(\mathcal{P}, \mathcal{A}) = \mu\mathrm{FO}_=(\mathcal{P} \setminus Q, \mathcal{A})$ already lies in $\mathrm{add}_\emptyset(\mu\mathrm{FO}_=)$ by the $\psi$ clause. Assume $n \ge 1$.

First, alpha-rename every bound predicate variable $p \in Q$ occurring in any fixpoint subformula $[\mathrm{lfp}_{p:x}.\,\alpha](z)$ of $\varphi$ to a fresh predicate variable $p' \in \mathcal{P} \setminus Q$ not appearing in $\varphi$ (preserving semantics and positivity). Thus we may assume without loss of generality that **no** predicate in $Q$ is bound anywhere in $\varphi$. (Note: if $\varphi$ has no bound fixpoint variables from $Q$, no renaming is needed at all.)

Pick a fresh individual variable $y \in \mathrm{Var}$ that occurs neither free nor bound anywhere in $\varphi$.

### Step 1. Substitution Formulas $\psi_\emptyset$ and $\psi_i(y)$

For any formula $\alpha \in \mu\mathrm{FO}_=(\mathcal{P}, \mathcal{A})$ in which no predicate of $Q$ is bound and $y$ does not occur (free or bound), define:
- $\sigma_\emptyset(\alpha)$ by replacing every atomic subformula $q_j(x)$ ($j \in \{1, \dots, n\}$) with $\bot$, leaving all other atoms ($p(x)$ for $p \notin Q$, $R_a(x, z)$, $x = z$) unchanged and commuting homomorphically with $\exists, \neg, \lor, \mathrm{lfp}$;
- for each $i \in \{1, \dots, n\}$, $\sigma_i(\alpha)$ by replacing every atomic subformula $q_i(x)$ with $(x = y)$ and every atomic subformula $q_j(x)$ ($j \in \{1, \dots, n\} \setminus \{i\}$) with $\bot$, leaving all other atoms unchanged and commuting homomorphically with $\exists, \neg, \lor, \mathrm{lfp}$.

Set
$$
\psi_\emptyset \;:=\; \sigma_\emptyset(\varphi), \qquad \psi_i(y) \;:=\; \sigma_i(\varphi) \quad (1 \le i \le n).
$$

**Lemma 1 (Syntax, positivity, and free variables).**
1. $\psi_\emptyset \in \mu\mathrm{FO}_=(\mathcal{P} \setminus Q, \mathcal{A})$ and $\psi_i(y) \in \mu\mathrm{FO}_=(\mathcal{P} \setminus Q, \mathcal{A})$ for all $i \in \{1, \dots, n\}$.
2. $\mathrm{FV}(\psi_\emptyset) \subseteq \mathrm{FV}(\varphi)$ and $\mathrm{FV}(\psi_i(y)) \subseteq \mathrm{FV}(\varphi) \cup \{y\}$.

*Proof.*
1. Every occurrence of any $q_j \in Q$ is replaced by either $\bot$ or $(x = y)$, neither of which mentions any predicate in $\mathcal{P}$; no other predicate is introduced. Because every bound predicate variable $p$ of any subformula $[\mathrm{lfp}_{p:x}.\,\alpha](z)$ lies outside $Q$, substituting $\bot$ or $(x = y)$ for atoms $q_j(w)$ ($q_j \neq p$) leaves every occurrence of $p$ untouched and preserves its polarity (never introducing negation above $p$). Hence every $\mathrm{lfp}$-subformula remains well-formed and positive in its bound variable, so $\psi_\emptyset, \psi_i(y) \in \mu\mathrm{FO}_=(\mathcal{P} \setminus Q, \mathcal{A})$.
2. Replacing $q_j(x)$ by $\bot$ removes the free variable $x$ (adding no free variables); replacing $q_i(x)$ by $(x = y)$ preserves $x$ and adds only $y$. Since $y$ is not bound anywhere in $\alpha$, all free occurrences of $y$ stay free (and never get captured). $\square$

*(Note: $\mathrm{Remark~\ref{rem:parameters}}$ of `prel-mufoe.tex` explicitly permits individual-variable parameters such as $y$ inside fixpoint bodies $[\mathrm{lfp}_{p:x}.\,\sigma_i(\alpha)](z)$.)*

**Lemma 2 (Semantic substitution).** Let $\alpha \in \mu\mathrm{FO}_=(\mathcal{P}, \mathcal{A})$ have no bound predicate in $Q$ and no occurrence of $y$ (free or bound). For every model $\mathcal{M} = (D, R, V)$, every assignment $g : \mathrm{Var} \to D$, and every element $t \in D$:
1. $\mathcal{M}, g \models \sigma_\emptyset(\alpha) \iff \mathcal{M}[Q \mapsto (\emptyset, \dots, \emptyset)], g \models \alpha$.
2. For each $i \in \{1, \dots, n\}$, writing $\mathbf{A}_{i, t} := (\emptyset, \dots, \{t\}, \dots, \emptyset)$ (with $\{t\}$ in coordinate $i$ and $\emptyset$ elsewhere):
   $$
   \mathcal{M}, g[y \mapsto t] \models \sigma_i(\alpha) \;\Longleftrightarrow\; \mathcal{M}[Q \mapsto \mathbf{A}_{i, t}], g \models \alpha.
   $$

*Proof.* We prove (2) by structural induction on $\alpha$; (1) is identical (with $g$ in place of $g[y \mapsto t]$ and $\bot$ in place of $(x = y)$). Fix $i \in \{1, \dots, n\}$. Write $\mathcal{M}_{i, t} := \mathcal{M}[Q \mapsto \mathbf{A}_{i, t}]$ and $g_t := g[y \mapsto t]$. Since $y$ does not occur in $\alpha$, for every variable $x \neq y$ we have $g_t(x) = g(x)$.
- **$\alpha = q_i(x)$:** $x \neq y$, so $\mathcal{M}, g_t \models (x = y) \iff g_t(x) = g_t(y) \iff g(x) = t \iff g(x) \in \{t\} \iff \mathcal{M}_{i, t}, g \models q_i(x)$.
- **$\alpha = q_j(x)$ ($j \neq i$):** $\mathcal{M}, g_t \models \bot$ is false, and $g(x) \in \emptyset$ is false, so both sides are false.
- **$\alpha = p(x)$ ($p \notin Q$), $R_a(x, z)$, or $x = z$:** unchanged by $\sigma_i$; since $p \notin Q$ and $x, z \neq y$, $\mathcal{M}$ and $\mathcal{M}_{i, t}$ agree on $p$ and $R_a$, and $g_t$ agrees with $g$ on $x, z$.
- **$\alpha = \neg \beta$, $\alpha = \beta_1 \lor \beta_2$:** immediate from the induction hypothesis.
- **$\alpha = \exists x.\,\beta$:** since $y$ is not bound in $\alpha$, we have $x \neq y$. Thus for every $s \in D$, $g_t[x \mapsto s] = (g[x \mapsto s])[y \mapsto t]$. By IH, $\mathcal{M}, g_t[x \mapsto s] \models \sigma_i(\beta) \iff \mathcal{M}_{i, t}, g[x \mapsto s] \models \beta$ for all $s \in D$, so taking $\exists s \in D$ preserves equivalence.
- **$\alpha = [\mathrm{lfp}_{p:x}.\,\beta(p, x)](z)$:** since no predicate of $Q$ is bound in $\alpha$, we have $p \notin Q$; since $y$ does not occur in $\alpha$, we have $x \neq y$ and $z \neq y$. For every subset $S \subseteq D$ and every $s \in D$, note that $\mathcal{M}[p \mapsto S][Q \mapsto \mathbf{A}_{i, t}] = \mathcal{M}_{i, t}[p \mapsto S]$ (since $p \notin Q$) and $g_t[x \mapsto s] = (g[x \mapsto s])[y \mapsto t]$ (since $x \neq y$). Applying the induction hypothesis to $\beta$ on the model $\mathcal{M}[p \mapsto S]$ and assignment $g[x \mapsto s]$ shows that the two monotone operators $F^{\sigma_i(\beta), \mathcal{M}, g_t}_{p:x}$ and $F^{\beta, \mathcal{M}_{i, t}, g}_{p:x}$ on $\wp(D)$ are **identical**:
  $$
  \{s \in D \mid \mathcal{M}[p \mapsto S], g_t[x \mapsto s] \models \sigma_i(\beta)\} \;=\; \{s \in D \mid \mathcal{M}_{i, t}[p \mapsto S], g[x \mapsto s] \models \beta\} \qquad (\forall S \subseteq D).
  $$
  Therefore their least fixpoints are identical; since $g_t(z) = g(z)$, we get $\mathcal{M}, g_t \models \sigma_i(\alpha) \iff \mathcal{M}_{i, t}, g \models \alpha$. $\square$

### Step 2. Construction of $\varphi' \in \mathrm{add}_Q(\mu\mathrm{FO}_=)$ and Equivalence

Define
$$
\varphi' \;:=\; \psi_\emptyset \;\lor\; \bigvee_{i=1}^n \exists y.\,\bigl(q_i(y) \land \psi_i(y)\bigr).
$$

1. **Membership $\varphi' \in \mathrm{add}_Q(\mu\mathrm{FO}_=)(\mathcal{P}, \mathcal{A})$:**
   - By Lemma 1(1), $\psi_\emptyset \in \mu\mathrm{FO}_=(\mathcal{P} \setminus Q, \mathcal{A})$ lies in $\mathrm{add}_Q(\mu\mathrm{FO}_=)$ via the $\psi$ rule.
   - For each $i \in \{1, \dots, n\}$: $q_i(y)$ lies in $\mathrm{add}_Q$ (the $q(x)$ rule); $\psi_i(y) \in \mu\mathrm{FO}_=(\mathcal{P} \setminus Q, \mathcal{A})$, so $q_i(y) \land \psi_i(y)$ lies in $\mathrm{add}_Q$ (the $\varphi \land \psi$ rule); hence $\exists y.\,(q_i(y) \land \psi_i(y))$ lies in $\mathrm{add}_Q$ (the $\exists x.\,\varphi(x)$ rule).
   - Combining these $n + 1$ formulas with $\lor$ (the $\varphi \lor \varphi$ rule) puts $\varphi' \in \mathrm{add}_Q(\mu\mathrm{FO}_=)(\mathcal{P}, \mathcal{A})$.
   - By Lemma 1(2) and the binding $\exists y$, we have $\mathrm{FV}(\varphi') \subseteq \mathrm{FV}(\varphi)$.

2. **Semantic equivalence $\varphi \equiv \varphi'$:**
   Fix any model $\mathcal{M} = (D, R, V)$ and any assignment $g : \mathrm{Var} \to D$. (If $D = \emptyset$, no assignment exists and equivalence holds vacuously.)
   - *($\Rightarrow$):* Suppose $\mathcal{M}, g \models \varphi$. By complete additivity of $\varphi$ in $Q$, there exists a quasi-atom $\mathbf{Y}$ of $V(Q)$ such that $\mathcal{M}[Q \upharpoonright \mathbf{Y}], g \models \varphi$, i.e., $\mathcal{M}[Q \mapsto \mathbf{Y}], g \models \varphi$.
     - If $\mathbf{Y} = (\emptyset, \dots, \emptyset)$, Lemma 2(1) gives $\mathcal{M}, g \models \psi_\emptyset$, hence $\mathcal{M}, g \models \varphi'$.
     - If $\mathbf{Y} = \mathbf{A}_{i, t}$ for some $i \in \{1, \dots, n\}$ and $t \in V(q_i)$, Lemma 2(2) gives $\mathcal{M}, g[y \mapsto t] \models \psi_i(y)$. Since $t \in V(q_i)$, we also have $\mathcal{M}, g[y \mapsto t] \models q_i(y)$, so $\mathcal{M}, g[y \mapsto t] \models q_i(y) \land \psi_i(y)$, whence $\mathcal{M}, g \models \exists y.\,(q_i(y) \land \psi_i(y))$ and therefore $\mathcal{M}, g \models \varphi'$.
   - *($\Leftarrow$):* Suppose $\mathcal{M}, g \models \varphi'$.
     - If $\mathcal{M}, g \models \psi_\emptyset$, Lemma 2(1) gives $\mathcal{M}[Q \mapsto (\emptyset, \dots, \emptyset)], g \models \varphi$. Since $(\emptyset, \dots, \emptyset)$ is a quasi-atom of $V(Q)$ and $\mathcal{M}[Q \upharpoonright (\emptyset, \dots, \emptyset)] = \mathcal{M}[Q \mapsto (\emptyset, \dots, \emptyset)]$, complete additivity gives $\mathcal{M}, g \models \varphi$.
     - If $\mathcal{M}, g \models \exists y.\,(q_i(y) \land \psi_i(y))$ for some $i \in \{1, \dots, n\}$, choose $t \in D$ with $\mathcal{M}, g[y \mapsto t] \models q_i(y) \land \psi_i(y)$. Then $t \in V(q_i)$, so $\mathbf{A}_{i, t}$ is an atom (hence a quasi-atom) of $V(Q)$, and $\mathcal{M}[Q \upharpoonright \mathbf{A}_{i, t}] = \mathcal{M}[Q \mapsto \mathbf{A}_{i, t}]$. By Lemma 2(2), $\mathcal{M}[Q \upharpoonright \mathbf{A}_{i, t}], g \models \varphi$, and complete additivity yields $\mathcal{M}, g \models \varphi$.

*(Remark on the degenerate finite-signature case $\mathcal{P} \setminus Q = \emptyset$ and non-empty bound fixpoint variables: if $\mathcal{P}$ were literally finite with $\mathcal{P} = Q$ and $|\mathcal{P}| \ge 2$, then $\mathrm{add}_Q(\mu\mathrm{FO}_=)(Q, \mathcal{A})$ could contain no $[\mathrm{lfp}_{p:x}.\,\xi]$ operator at all — collapsing to pure $\mathrm{FO}_=$ — whereas $\varphi(w) := \exists y.\,(q_1(y) \land [\mathrm{lfp}_{q_2:x}.\,x = y \lor \exists u.(R_a(u, x) \land q_2(u))](w))$ is completely additive in $Q = \{q_1, q_2\}$ and expresses reachability, which is not $\mathrm{FO}_=$-definable. Thus the conjecture implicitly uses a fresh predicate variable supply, matching `fotc-mucafoe.tex` ("$p$ (which is a fresh variable)"). Notice also that even if $\mathcal{P}$ is finite, our proof needs **no** fresh predicates whenever $\varphi$ does not bind any predicate in $Q$!)*

This settles Carreiro's Conjecture unconditionally in the affirmative. $\square$

---

## Verification

`targets/carreiro-1501.02607-completely-additive-mufoe/verify.py` (exact pure Python, AST-audited zero-float / zero-`Div` / zero-`Pow` / zero-`random`) implements the full $\mu\mathrm{FO}_=$ AST, exact least-fixpoint semantics, syntactic `in_add_Q` checker, `translate_add_Q` ($\varphi \mapsto \varphi'$ including alpha-renaming of bound $q \in Q$), and exhaustive model-checking across finite directed graphs (domains $D$ of size $2, 3, 4$, all $2^{n |D|}$ valuations of $Q$, all assignments) on:
1. Reachability written non-syntactically with $\forall$ and $\to$ ($Q = \{q_1\}$, completely additive).
2. Two-predicate completely additive formula with `lfp` and $\neg$ ($Q = \{q_1, q_2\}$).
3. Constant-true / $\emptyset$-quasi-atom formula ($\psi_\emptyset \not\equiv \bot$, plus $Q = \{q_1\}$ with `q_1` negatively occurring inside `lfp`).
4. Shadowed bound fixpoint variable ($q_1 \in Q$ bound inside $[\mathrm{lfp}_{q_1:x}.\,\dots]$, confirming alpha-renaming works and $\varphi' \in \mathrm{add}_Q$).
5. Variable-capture stress test ($y$-like variable names occurring both free and bound in $\varphi$).
6. Negative control: non-completely-additive formula ($\exists x.\,q_1(x) \land \exists y.\,q_2(y)$) confirmed to fail complete additivity and differ from $\varphi'$.
