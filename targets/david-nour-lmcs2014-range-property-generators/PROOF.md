# Affirmative Answer to Question (1): Every Weak Generator Is a Universal Generator (for Both $\beta$- and $\beta\Omega$-Reduction)

- **Target:** [TARGET.md](TARGET.md)
- **Paper:** René David and Karim Nour, *About the range property for $\mathcal{H}$*, *Logical Methods in Computer Science* **10**(1:3):1–18 (2014), `doi:10.2168/LMCS-10(1:3)2014`, `arXiv:1311.0363v3` (source file `range_final_version.tex`).
- **Outcome:** **YES (unconditional for both $\triangleright_\beta$ and full $\triangleright_{\beta\Omega}$).** For every (possibly open) $\lambda$-term $u$, if $u$ is a weak generator with respect to $\beta$-reduction $\triangleright_\beta$ (resp. full $\beta\Omega$-reduction $\triangleright_{\beta\Omega}$), then $u$ is a universal generator with respect to $\triangleright_\beta$ (resp. $\triangleright_{\beta\Omega}$), covering **all** closed $\lambda$-terms $t_0 \in \Lambda^\circ$ (including terms containing unsolvable subterms such as $\Omega$, $\Omega_3$, or $\lambda x.\, \Omega$).
- **Scope:** Question (2) of Section 5 (whether $F[A']$ being a universal generator implies $F[A]$ is a universal generator) is not addressed here and remains open.

---

## 1. Exact Statement and Definitions

In Section 5 (*The other assumption*, VoR p. 17, `range_final_version.tex:L1682–1706`), immediately following Proposition 5.1 (labeled `\label{6.1}`, which uses $\triangleright_{\beta\Omega}^*$), David and Nour define:

- **Universal generator** (`L1682–1684`): A $\lambda$-term $u$ is a *universal generator* if for every closed $\lambda$-term $t \in \Lambda^\circ$, there is a reduct $v$ of $u$ such that $t$ occurs as a sub-term of $v$ (up to $\alpha$-equivalence).
- **Question (1)** (`L1699–1702`):
  > Say that a term $u$ is a weak generator if for every closed $\lambda$-term $t$ one of its reducts occurs as a sub-term of a reduct of $u$. A universal generator is, trivially, a weak generator. Is the converse true ?

In Section 1 (Notation 1.1, `range_final_version.tex:L245–262`):
- $\Lambda^\circ$ is the set of closed $\lambda$-terms; $\mathbf{I} = \lambda w.\, w$, $\delta = \lambda x.\, x\, x$, and $\Omega = \delta\, \delta$.
- $\triangleright_\beta$ (written $\triangleright$ in the paper) is one-step $\beta$-reduction; $\triangleright_\Omega$ is one-step $\Omega$-reduction, defined by $M \triangleright_\Omega \Omega$ whenever $M$ is unsolvable (equivalently, by Barendregt's theorem, *The Lambda Calculus: Its Syntax and Semantics*, Theorem 8.3.14, whenever $M$ has no head normal form $\lambda x_1 \cdots x_m.\, y\, P_1 \cdots P_k$ with $m, k \ge 0$); and $\triangleright_{\beta\Omega} = \triangleright_\beta \cup \triangleright_\Omega$. We write $\triangleright_\beta^*$, $\triangleright_{\beta\Omega}^*$, and $\triangleright_\beta^+$ for their reflexive-transitive and transitive closures.
- Terms are identified up to $\alpha$-equivalence, and reduction is closed under one-hole contexts $C[\cdot]$: $M \triangleright_R M' \implies C[M] \triangleright_R C[M']$ for $R \in \{\beta, \beta\Omega\}$.

Because Barendregt's classic generator theory uses $\triangleright_\beta$ while Proposition 5.1 uses $\triangleright_{\beta\Omega}^*$, we prove the converse simultaneously for both reduction relations $R \in \{\beta, \beta\Omega\}$.

---

## 2. Theorem and Proof

**Theorem.** Let $R \in \{\beta, \beta\Omega\}$, and let $u$ be any (possibly open) $\lambda$-term. If $u$ is a weak generator with respect to $\triangleright_R$—meaning that for every $t \in \Lambda^\circ$ there exist terms $v$ and $s$ with $u \triangleright_R^* v$, $t \triangleright_R^* s$, and $s$ occurring as a sub-term of $v$—then $u$ is a universal generator with respect to $\triangleright_R$: for every $t_0 \in \Lambda^\circ$, there exists $v'$ with $u \triangleright_R^* v'$ such that $t_0$ occurs as a sub-term of $v'$.

*(Remark: Because $t$ is closed and both $\triangleright_\beta$ and $\triangleright_\Omega$ preserve closedness—note $\Omega = \delta\,\delta$ is closed—every $\triangleright_R$-reduct $s$ of $t$ is automatically closed.)*

Fix an arbitrary closed $\lambda$-term $t_0 \in \Lambda^\circ$.

### Step 1: Normal-form delayed thunk $F$

By $\alpha$-conversion, fix a fresh variable $z$ not occurring free or bound in $t_0$. Define the translation $\widehat{(\cdot)}$ recursively on $\lambda$-terms (for all subterms of $t_0$, so $z$ never occurs free or bound in the input):
$$\widehat{x} := x, \qquad \widehat{\lambda y.\, A} := \lambda y.\, \widehat{A}, \qquad \widehat{A\, B} := z\, \widehat{A}\, \widehat{B}.$$
Let $\mathbf{I} := \lambda w.\, w$ and $F := \lambda z.\, \widehat{t_0}$.

- **Lemma 1a (Closed, $\beta$-normal, and all subterms HNF).** Both $\mathbf{I}$ and $F$ belong to $\Lambda^\circ$, are in $\beta$-normal form, and **every** subterm of $\mathbf{I}$ and of $F$ is a head normal form (hence solvable), even if $t_0$ contains unsolvable subterms such as $\Omega$, $\Omega_3$, or $\lambda x.\, \Omega$.
  *Proof.* Since $\mathrm{FV}(t_0) = \emptyset$, structural induction gives $\mathrm{FV}(\widehat{M}) \subseteq \mathrm{FV}(M) \cup \{z\}$ for every subterm $M$ of $t_0$, so $\mathrm{FV}(F) = \emptyset$. By bottom-up structural induction on subterms $M$ of $t_0$, every $\widehat{M}$ is $\beta$-normal and a head normal form: a variable $x$ is a HNF; if $\widehat{A}$ is $\beta$-normal and a HNF then so is $\lambda y.\, \widehat{A}$ (prepending a $\lambda$ preserves both $\beta$-normality and HNF form); and $z\, \widehat{A}\, \widehat{B}$ (along with its intermediate subterm $z\, \widehat{A}$) has variable head $z$ and $\beta$-normal arguments, so neither is a $\beta$-redex and both are HNFs. (Equivalently, every pure $\beta$-normal $\lambda$-term is a HNF.) The abstraction $F = \lambda z.\, \widehat{t_0}$ is therefore $\beta$-normal and a HNF; the same holds trivially for $\mathbf{I} = \lambda w.\, w$ and its body $w$. $\square$

- **Lemma 1b (Pure-$\beta$ decoding).** $F\, \mathbf{I} \triangleright_\beta^+ t_0$.
  *Proof.* Let $\mathrm{apps}(M)$ denote the number of application nodes in $M$. First, $F\, \mathbf{I} \triangleright_\beta \widehat{t_0}[z := \mathbf{I}]$. We verify $\widehat{M}[z := \mathbf{I}] \triangleright_\beta^{\mathrm{apps}(M)} M$ by structural induction on subterms $M$ of $t_0$ (using that $z$ does not occur bound in $M$ and $\mathbf{I}$ is closed, so substitution is capture-free):
  - $M = x$ ($x \neq z$): $\widehat{x}[z := \mathbf{I}] = x$ ($0$ steps).
  - $M = \lambda y.\, A$ ($y \neq z$): $(\lambda y.\, \widehat{A})[z := \mathbf{I}] = \lambda y.\, (\widehat{A}[z := \mathbf{I}]) \triangleright_\beta^{\mathrm{apps}(A)} \lambda y.\, A$.
  - $M = A\, B$: $(z\, \widehat{A}\, \widehat{B})[z := \mathbf{I}] = \mathbf{I}\, (\widehat{A}[z := \mathbf{I}])\, (\widehat{B}[z := \mathbf{I}]) \triangleright_\beta (\widehat{A}[z := \mathbf{I}])\, (\widehat{B}[z := \mathbf{I}]) \triangleright_\beta^{\mathrm{apps}(A)+\mathrm{apps}(B)} A\, B$.
  Hence $F\, \mathbf{I} \triangleright_\beta^{\mathrm{apps}(t_0)+1} t_0$. $\square$

### Step 2: Normal-form self-reproducer $W$ and test term $t^*$

Pick four pairwise distinct variables $x, i, f, c$, and define
$$W := \lambda x.\, \lambda i.\, \lambda f.\, \lambda c.\; c\, (f\, i)\, (x\, x\, i\, f) \in \Lambda^\circ, \qquad t^* := W\, W\, \mathbf{I}\, F \in \Lambda^\circ.$$
Every subterm of $W$ is either an abstraction, a variable, or an application with a variable head ($c$, $f$, or $x$). Hence $W$ is closed, $\beta$-normal, and every subterm of $W$ is a HNF (hence solvable).

### Step 3: Inductive $\mathrm{Spine}$ invariant and closure under $\triangleright_\beta$ and $\triangleright_\Omega$

For any two disjoint finite sets of variables $V_i, V_f$, define $\mathrm{Spine}(V_i, V_f)$ inductively as the smallest set of $\lambda$-terms (considered up to $\alpha$-equivalence) closed under the four clauses below:

1. **(Clause 1)** $W\, W\, \alpha\, \beta \in \mathrm{Spine}(V_i, V_f)$ whenever $\alpha \in \{\mathbf{I}\} \cup V_i$ and $\beta \in \{F\} \cup V_f$.
2. **(Clause 2)** $(\lambda i'.\, \lambda f'.\, \lambda c'.\, c'\, L\, R)\, \alpha\, \beta \in \mathrm{Spine}(V_i, V_f)$ whenever $\alpha \in \{\mathbf{I}\} \cup V_i$, $\beta \in \{F\} \cup V_f$, $L$ is any $\lambda$-term, $i', f', c'$ are pairwise distinct variables not in $V_i \cup V_f$, $c' \notin \mathrm{FV}(R)$, and $R \in \mathrm{Spine}(V_i \cup \{i'\}, V_f \cup \{f'\})$.
3. **(Clause 3)** $(\lambda f'.\, \lambda c'.\, c'\, L\, R)\, \beta \in \mathrm{Spine}(V_i, V_f)$ whenever $\beta \in \{F\} \cup V_f$, $L$ is any $\lambda$-term, $f', c'$ are distinct variables not in $V_i \cup V_f$, $c' \notin \mathrm{FV}(R)$, and $R \in \mathrm{Spine}(V_i, V_f \cup \{f'\})$.
4. **(Clause 4)** $\lambda c'.\, c'\, L\, R \in \mathrm{Spine}(V_i, V_f)$ whenever $L$ is any $\lambda$-term, $c' \notin V_i \cup V_f$, $c' \notin \mathrm{FV}(R)$, and $R \in \mathrm{Spine}(V_i, V_f)$.

Note that in Clauses 2–4, $L$ is completely unconstrained (it may be arbitrary, unsolvable, or $\Omega$). Requiring the inner binders $i', f', c'$ to be disjoint from $V_i \cup V_f$ ensures all substitutions below are capture-free. *(In de Bruijn notation, the same definition eliminates all variable-name side conditions: $c'$ is index $0$, $R$ is shifted by $+1$ under $\lambda c'$, and $0 \notin \mathrm{FV}(R)$.)*

- **Lemma 3a (Substitution closure).**
  1. If $s \in \mathrm{Spine}(V_i \cup \{u\}, V_f)$ with $u \notin V_i \cup V_f$, and $\alpha \in \{\mathbf{I}\} \cup V_i$, then $s[u := \alpha] \in \mathrm{Spine}(V_i, V_f)$.
  2. If $s \in \mathrm{Spine}(V_i, V_f \cup \{u\})$ with $u \notin V_i \cup V_f$, and $\beta \in \{F\} \cup V_f$, then $s[u := \beta] \in \mathrm{Spine}(V_i, V_f)$.

  *Proof.* By structural induction on $s \in \mathrm{Spine}(V_i \cup \{u\}, V_f)$ for (1). By $\alpha$-equivalence of the clause binders, any inner binders $i', f', c'$ are chosen fresh relative to $V_i \cup V_f \cup \{u\}$ (and $\mathrm{FV}(\alpha) \subseteq V_i$, since $\mathbf{I}$ is closed), so substitution never captures $\alpha$, commutes past the binders, preserves $c' \notin \mathrm{FV}(R[u := \alpha])$ (as $c' \neq u$ and $c' \notin \mathrm{FV}(\alpha)$), maps every placeholder in $\{\mathbf{I}\} \cup V_i \cup \{u\}$ into $\{\mathbf{I}\} \cup V_i$, maps every placeholder in $\{F\} \cup V_f$ to itself (since $u \notin V_f$ and $F$ is closed), and transforms $L$ into $L[u := \alpha]$ (still an arbitrary term). In Clause 1, $W$ is closed so $(W\, W\, \alpha_0\, \beta_0)[u := \alpha] = W\, W\, (\alpha_0[u := \alpha])\, \beta_0 \in \mathrm{Spine}(V_i, V_f)$. In Clauses 2–4, the induction hypothesis applies directly to $R[u := \alpha]$ (since $i', f' \neq u$ and $i', f' \notin V_i \cup V_f$). Part (2) is completely symmetric, using that $F$ is closed and $u \notin V_i$. $\square$

- **Lemma 3b (One-step $\triangleright_\beta$ and $\triangleright_\Omega$ closure).** If $s \in \mathrm{Spine}(V_i, V_f)$ and $s \triangleright_R s'$ (for $R \in \{\beta, \beta\Omega\}$), then $s' \in \mathrm{Spine}(V_i, V_f)$.

  *Proof.* By structural induction on the derivation of $s \in \mathrm{Spine}(V_i, V_f)$. We check all $\triangleright_\beta$-steps and all $\triangleright_\Omega$-steps in each clause, noting that neither $\triangleright_\beta$ nor $\triangleright_\Omega$ introduces new free variables (as $\Omega = \delta\,\delta$ is closed), so $c' \notin \mathrm{FV}(R')$ is always preserved.

  - **Clause 1 ($s = W\, W\, \alpha\, \beta$):**
    - *$\triangleright_\beta$-steps:* Since $W$, $\mathbf{I}$, $F$, and variables are all $\beta$-normal (Lemma 1a and Step 2), the unique $\beta$-redex in $s$ is $W\, W$. Contracting it yields (picking fresh $i', f', c'$ disjoint from $V_i \cup V_f$):
      $$(\lambda i'.\, \lambda f'.\, \lambda c'.\, c'\, (f'\, i')\, (W\, W\, i'\, f'))\, \alpha\, \beta,$$
      which lies in $\mathrm{Spine}(V_i, V_f)$ by Clause 2 because $c' \notin \mathrm{FV}(W\, W\, i'\, f')$ and $W\, W\, i'\, f' \in \mathrm{Spine}(V_i \cup \{i'\}, V_f \cup \{f'\})$ by Clause 1.
    - *$\triangleright_\Omega$-steps:* None is possible. Every subterm of $W$, $\alpha$, or $\beta$ is a HNF (hence solvable). The remaining subterms satisfy:
      - $W\, W \triangleright_\beta \lambda i'.\, \lambda f'.\, \lambda c'.\, c'\, (f'\, i')\, (W\, W\, i'\, f')$ (a HNF),
      - $W\, W\, \alpha \triangleright_\beta^2 \lambda f'.\, \lambda c'.\, c'\, (f'\, \alpha)\, (W\, W\, \alpha\, f')$ (a HNF),
      - $W\, W\, \alpha\, \beta \triangleright_\beta^3 \lambda c'.\, c'\, (\beta\, \alpha)\, (W\, W\, \alpha\, \beta)$ (a HNF).
      Thus every subterm of $s$ is solvable.

  - **Clause 2 ($s = (\lambda i'.\, \lambda f'.\, \lambda c'.\, c'\, L\, R)\, \alpha\, \beta$):**
    - *$\triangleright_\beta$-steps:* Since $\alpha$ and $\beta$ are $\beta$-normal and $c'$ is a variable, every $\beta$-redex in $s$ is either (i) inside $L$ (yielding some $L'$, staying in Clause 2), (ii) inside $R$ (yielding $R' \in \mathrm{Spine}(V_i \cup \{i'\}, V_f \cup \{f'\})$ by IH with $c' \notin \mathrm{FV}(R')$, staying in Clause 2), or (iii) the outer redex $(\lambda i'.\, \lambda f'.\, \lambda c'.\, c'\, L\, R)\, \alpha$, which contracts to
      $$(\lambda f'.\, \lambda c'.\, c'\, L[i' := \alpha]\, R[i' := \alpha])\, \beta.$$
      By Lemma 3a(1), $R[i' := \alpha] \in \mathrm{Spine}(V_i, V_f \cup \{f'\})$ (since $f' \notin V_i \cup V_f$, $i' \notin V_i \cup V_f \cup \{f'\}$, and $\alpha \in \{\mathbf{I}\} \cup V_i$), and $c' \notin \mathrm{FV}(R[i' := \alpha])$ (as $c' \neq i'$ and $c' \notin \mathrm{FV}(\alpha)$). Thus the contractum lies in $\mathrm{Spine}(V_i, V_f)$ by Clause 3.
    - *$\triangleright_\Omega$-steps:* Every subterm of $\alpha$ or $\beta$ is a HNF. The subterms $c'$, $c'\, L$, $c'\, L\, R$, $\lambda c'.\, c'\, L\, R$, $\lambda f'.\, \lambda c'.\, c'\, L\, R$, and $\lambda i'.\, \lambda f'.\, \lambda c'.\, c'\, L\, R$ are all HNFs. The two remaining outer applications reduce by pure $\beta$-steps to HNFs:
      - $(\lambda i'.\, \lambda f'.\, \lambda c'.\, c'\, L\, R)\, \alpha \triangleright_\beta \lambda f'.\, \lambda c'.\, c'\, L[i' := \alpha]\, R[i' := \alpha]$,
      - $(\lambda i'.\, \lambda f'.\, \lambda c'.\, c'\, L\, R)\, \alpha\, \beta \triangleright_\beta^2 \lambda c'.\, c'\, L[i' := \alpha, f' := \beta]\, R[i' := \alpha, f' := \beta]$.
      Hence $\triangleright_\Omega$ can fire only within $L$ (at or inside $L$, yielding some $L'$, staying in Clause 2) or strictly inside $R$ (yielding $R' \in \mathrm{Spine}(V_i \cup \{i'\}, V_f \cup \{f'\})$ by IH with $c' \notin \mathrm{FV}(R')$, staying in Clause 2).

  - **Clause 3 ($s = (\lambda f'.\, \lambda c'.\, c'\, L\, R)\, \beta$):**
    - *$\triangleright_\beta$-steps:* Since $\beta$ is $\beta$-normal, a $\beta$-redex lies either inside $L$ (stays in Clause 3), inside $R$ (stays in Clause 3 by IH), or is the whole term contracting to $\lambda c'.\, c'\, L[f' := \beta]\, R[f' := \beta]$, which lies in $\mathrm{Spine}(V_i, V_f)$ by Clause 4 and Lemma 3a(2) (with $c' \notin \mathrm{FV}(R[f' := \beta])$).
    - *$\triangleright_\Omega$-steps:* All subterms of $\beta$, as well as $c'$, $c'\, L$, $c'\, L\, R$, $\lambda c'.\, c'\, L\, R$, and $\lambda f'.\, \lambda c'.\, c'\, L\, R$, are HNFs, and the whole term satisfies $(\lambda f'.\, \lambda c'.\, c'\, L\, R)\, \beta \triangleright_\beta \lambda c'.\, c'\, L[f' := \beta]\, R[f' := \beta]$ (a HNF). Thus $\triangleright_\Omega$ can fire only within $L$ (at or inside $L$, stays in Clause 3) or strictly inside $R$ (stays in Clause 3 by IH).

  - **Clause 4 ($s = \lambda c'.\, c'\, L\, R$):**
    - *$\triangleright_\beta$-steps:* Any $\beta$-redex lies inside $L$ or inside $R$, keeping $s'$ in Clause 4 (by IH when in $R$).
    - *$\triangleright_\Omega$-steps:* The nodes $c'$, $c'\, L$, $c'\, L\, R$, and $\lambda c'.\, c'\, L\, R$ are all HNFs, so $\triangleright_\Omega$ can fire only within $L$ (at or inside $L$) or strictly inside $R$, keeping $s'$ in Clause 4 (by IH when in $R$). $\square$

*(All terms throughout are pure $\lambda$-terms with $\Omega := \delta\,\delta$, matching David and Nour's Notation 1.1.)*

### Step 4: Pure-$\beta$ subterm extraction

- **Lemma 4.** For every $s \in \mathrm{Spine}(V_i, V_f)$ and every simultaneous substitution $\sigma$ mapping each $v \in V_i$ to $\mathbf{I}$ and each $v \in V_f$ to $F$, there exists a term $s'$ such that $s\sigma \triangleright_\beta^* s'$ and $t_0$ occurs as a sub-term of $s'$ (up to $\alpha$-equivalence).

  *Proof.* By structural induction on $s \in \mathrm{Spine}(V_i, V_f)$ (since $\mathbf{I}$ and $F$ are closed, $\sigma$ is capture-free and commutes past fresh binders $i', f', c' \notin V_i \cup V_f$):
  - **Clause 1:** $s\sigma = W\, W\, \mathbf{I}\, F \triangleright_\beta^3 \lambda c.\, c\, (F\, \mathbf{I})\, (W\, W\, \mathbf{I}\, F) \triangleright_\beta^+ \lambda c.\, c\, t_0\, (W\, W\, \mathbf{I}\, F)$ by Lemma 1b. Here $t_0$ occurs verbatim as a sub-term.
  - **Clause 2:** $s\sigma = (\lambda i'.\, \lambda f'.\, \lambda c'.\, c'\, (L\sigma)\, (R\sigma))\, \mathbf{I}\, F \triangleright_\beta^2 \lambda c'.\, c'\, (L\sigma')\, (R\sigma')$, where $\sigma' = \sigma[i' \mapsto \mathbf{I}, f' \mapsto F]$ (using $c' \notin \mathrm{FV}(R)$ and closedness of $\mathbf{I}, F$). By IH on $(R, \sigma')$, there exists $R'$ with $R\sigma' \triangleright_\beta^* R'$ and $t_0$ a sub-term of $R'$. By context closure of $\triangleright_\beta$, $s\sigma \triangleright_\beta^* \lambda c'.\, c'\, (L\sigma')\, R'$, which contains $t_0$ as a sub-term.
  - **Clause 3:** $s\sigma = (\lambda f'.\, \lambda c'.\, c'\, (L\sigma)\, (R\sigma))\, F \triangleright_\beta \lambda c'.\, c'\, (L\sigma')\, (R\sigma')$, where $\sigma' = \sigma[f' \mapsto F]$. Apply IH on $(R, \sigma')$.
  - **Clause 4:** $s\sigma = \lambda c'.\, c'\, (L\sigma)\, (R\sigma)$. Apply IH on $(R, \sigma)$. $\square$

### Step 5: Conclusion

Since $u$ is a weak generator with respect to $\triangleright_R$ and $t^* \in \Lambda^\circ$, there exist terms $v$ and $s \in \Lambda^\circ$ such that $u \triangleright_R^* v$, $t^* \triangleright_R^* s$, and $s$ occurs as a sub-term of $v$; that is, $v = C[s]$ for some one-hole context $C[\cdot]$.

Since $t^* = W\, W\, \mathbf{I}\, F \in \mathrm{Spine}(\emptyset, \emptyset)$ by Clause 1, repeated application of Lemma 3b yields $s \in \mathrm{Spine}(\emptyset, \emptyset)$. Applying Lemma 4 with the empty substitution $\sigma = \emptyset$ yields a **pure $\beta$-reduction** $s \triangleright_\beta^* s'$ such that $t_0$ occurs as a sub-term of $s'$ (up to $\alpha$-equivalence). Because $\triangleright_\beta \subseteq \triangleright_R$ for both $R = \beta$ and $R = \beta\Omega$, context closure gives
$$u \triangleright_R^* C[s] \triangleright_\beta^* C[s'],$$
so $u \triangleright_R^* C[s']$, and $t_0$ occurs as a sub-term of $C[s']$ (note that since $s$, $s'$, and $t_0$ are closed, no variable capture occurs inside $C[\cdot]$). Even if $R = \beta\Omega$ and an earlier $L$-slot (such as $F\, \mathbf{I}$) collapsed to $\Omega$ during $t^* \triangleright_{\beta\Omega}^* s$, the untouched $R$-slot still expands by pure $\beta$-steps without collapsing any unsolvable subterm of $t_0$.

As $t_0 \in \Lambda^\circ$ was arbitrary, $u$ is a universal generator with respect to $\triangleright_R$. $\square$

---

## 3. What Is Not Established

- **Question (2) of Section 5** (whether $F[A']$ being a universal generator implies $F[A]$ is a universal generator) is not addressed here and remains open.
- **Pure $\lambda$-calculus scope:** Extending $\Lambda^\circ$ with a primitive constant $\Omega$ (outside David and Nour's Notation 1.1, which defines $\Omega := \delta\,\delta$) is not claimed here and would require explicitly adjusting the translation clause for $\Omega$.
- **External verification & literature access:** No proof-assistant formalization (e.g., Lean 4) has been completed, and this proof has not been externally peer-reviewed. Also note that Polonsky (2012, *J. Symbolic Logic* **77**(4):1195–1210, `doi:10.2178/jsl.7704080`) and Barendregt & Manzonetto (*A Lambda Calculus Satellite*) were not consulted in full.
