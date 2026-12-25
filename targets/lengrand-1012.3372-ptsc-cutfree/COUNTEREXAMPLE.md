# Counterexample: Modified $\Pi\mathsf{L}$ Rule Fails Cut-Free Completeness in Arbitrary PTSCs

**Target:** Conjecture in Lengrand, Dyckhoff, and McKinna, *A Focused Sequent Calculus Framework for Proof-Search in Pure Type Systems*, *LMCS* **7**(1:6):1–35 (2011), `doi:10.2168/LMCS-7(1:6)2011`, `arXiv:1012.3372v2`, Section 5 (p. 17).

> "We conjecture that if we modify rule $\Pi\mathsf{L}$ by now requiring in the stoup of its third premiss *a normal form* to which $\langle M/x\rangle B$ reduces, then any typable normal form can be typed with a cut-free derivation."

(Here $\langle M/x \rangle B$ is the paper's untyped explicit substitution from Definition 1.1, p. 5, reduction is the rewrite system $(\mathcal{B}, \mathsf{x}')$ of Figure 1, p. 7, and cut-free means omitting rules $\mathsf{Cut}_1, \mathsf{Cut}_2, \mathsf{Cut}_3, \mathsf{Cut}_4$ from Figure 6, p. 13.)

---

## Theorem (Refutation)

There exists a pure, functional, $s : s$-free Pure Type System $\lambda C_{U^-}$ (and likewise the 1-sort pure functional PTS $\lambda^*$), together with a well-formed environment $\Gamma$, a ground term $t$, and a type $q$ — **all in full $(\mathcal{B}, \mathsf{x}')$-normal form and containing no explicit cuts or substitutions** — such that:

1. $\Gamma \vdash t : q$ is derivable in the corresponding full $\mathrm{PTSC}$ (Figure 6, p. 13).
2. $\Gamma \vdash t : q$ has **no cut-free derivation** in the modified $\mathrm{PTSC}$ where rule $\Pi\mathsf{L}$ is replaced by:
   $$\frac{\Gamma \vdash \Pi x:A. B : s \quad \Gamma \vdash M : A \quad \Gamma; B' \vdash l : C}{\Gamma; \Pi x:A. B \vdash M \cdot l : C} (\Pi\mathsf{L}')$$
   with $B'$ required to be a $(\mathcal{B}, \mathsf{x}')$-normal form to which $\langle M/x \rangle B$ reduces.

(Remark on scope: The conjecture as stated in Section 5, p. 17, is parameterized over arbitrary $\mathrm{PTSC}$s without assuming strong normalisation. The status of the conjecture restricted to *strongly normalising* $\mathrm{PTSC}$s such as the $\lambda$-cube remains unaffected by this counterexample.)

---

## 1. The Pure Type Systems

We verify the counterexample in **both**:

1. **$\lambda^*$:** $\mathcal{S} = \{*\}$, $\mathcal{A} = \{(*,*)\}$, $\mathcal{R} = \{(*,*,*)\}$ (pure, functional, 1 sort).
2. **$\lambda C_{U^-}$:** $\mathcal{S} = \{*, \Box, \Delta\}$, $\mathcal{A} = \{(*,\Box), (\Box,\Delta)\}$,
   $$\mathcal{R} = \{(*,*,*),\, (*,\Box,\Box),\, (\Box,*,*),\, (\Box,\Box,\Box),\, (\Delta,\Box,\Box)\}.$$
   This is the Calculus of Constructions extended by a single universe $\Delta$ with $\Box : \Delta$ and $(\Delta, \Box, \Box)$ (equivalently, Barendregt's System $\lambda U^-$ plus the $\lambda P$ rule $(*,\Box,\Box)$). It is **pure**, **functional**, and **$s : s$-free** (no sort is its own type).

Let $\kappa = *$ for $\lambda^*$ and $\kappa = \Box$ for $\lambda C_{U^-}$.

---

## 2. Normal-Form Components of Hurkens' Paradox

Write $\bot := \Pi p:*.\, p$, $\neg A := A \to \bot$, and $\mathcal{P}(A) := A \to *$. Following Hurkens (1995), define in $\mathrm{PTSC}$ syntax (suppressing empty lists on variables, writing $M\,(N_1,\dots,N_k)$ for `ContM M [N_1,...,N_k]`, and `x N_1 ... N_k` for `ContV x [N_1,...,N_k]`):

- $U := \Pi X:\kappa.\, ((\mathcal{P}(\mathcal{P}(X)) \to X) \to \mathcal{P}(\mathcal{P}(X)))$
- $\tau := \lambda t:\mathcal{P}(\mathcal{P}(U)).\, \lambda X:\kappa.\, \lambda f:(\mathcal{P}(\mathcal{P}(X)) \to X).\, \lambda p:\mathcal{P}(X).\, t\,(\lambda x:U.\, p\,(f\,(x\;X\;f)))$
- $\sigma := \lambda s:U.\, s\;U\;\tau$
- $\delta := \mathrm{nf}_{\mathcal{B},\mathsf{x}'}\bigl(\lambda y:U.\, \neg\,\Pi p:\mathcal{P}(U).\, \sigma\;y\;p \to p\;(\tau\;(\sigma\;y))\bigr)$
- $\Omega := \mathrm{nf}_{\mathcal{B},\mathsf{x}'}\bigl(\tau\,(\lambda p:\mathcal{P}(U).\, \Pi x:U.\, \sigma\;x\;p \to p\;x)\bigr)$
- $M := \mathrm{nf}_{\mathcal{B},\mathsf{x}'}\bigl(\lambda p:\mathcal{P}(U).\, \lambda h:(\Pi x:U.\, \sigma\;x\;p \to p\;x).\, h\;\Omega\;(\lambda x:U.\, h\;(\tau\;(\sigma\;x)))\bigr)$
- $L_1 := \mathrm{nf}_{\mathcal{B},\mathsf{x}'}\bigl(\lambda x:U.\, \lambda h_2:\sigma\;x\;\delta.\, \lambda h_3:(\Pi p:\mathcal{P}(U).\, \sigma\;x\;p \to p\;(\tau\;(\sigma\;x))).\, h_3\;\delta\;h_2\;(\lambda p:\mathcal{P}(U).\, h_3\;(\lambda y:U.\, p\;(\tau\;(\sigma\;y))))\bigr)$
- $L_2 := \mathrm{nf}_{\mathcal{B},\mathsf{x}'}\bigl(\lambda p:\mathcal{P}(U).\, \lambda h_4:\sigma\;\Omega\;p.\, h_4\;\Omega\;(\lambda x:U.\, h_4\;(\tau\;(\sigma\;x)))\bigr)$

All of $U, \tau, \sigma, \delta, \Omega, M, L_1, L_2$ are closed, cut-free, $(\mathcal{B}, \mathsf{x}')$-normal forms. As verified rule-by-rule in [verify.py](file:///Users/kolin/Documents/open-math/targets/lengrand-1012.3372-ptsc-cutfree/verify.py), letting $T_M$ be the $(\mathcal{B}, \mathsf{x}')$-normal form of the inferred type of $M$:
- $\emptyset \vdash M : T_M$ with $\emptyset \vdash T_M : *$,
- $\emptyset \vdash \delta : T_\delta$, $\emptyset \vdash L_1 : T_{L_1}$, $\emptyset \vdash L_2 : T_{L_2}$, all normal and cut-free,
- $\mathrm{loop} := M\,(\delta \cdot L_1 \cdot L_2 \cdot [])$ is closed and satisfies $\emptyset \vdash \mathrm{loop} : \bot$.

(In `verify.py`, we have `|T_M| = 267` and `|B(loop)| = 2271` in $\lambda^*$ and identically sized terms in $\lambda C_{U^-}$.)

---

## 3. Lemma: $\mathrm{loop}\;q$ Has No $(\mathcal{B}, \mathsf{x}')$-Normal Form

Let $\mathcal{B}(-)$ (and $\mathcal{B}_y(-)$ on lists) be the translation from ground $\mathrm{PTSC}$ terms to $\mathrm{PTS}$ terms defined in Section 2, Figure 3 (p. 9), and let $\ell := \mathcal{B}(\mathrm{loop})$.

**Lemma 1.** In both $\lambda^*$ and $\lambda C_{U^-}$, there is no $\beta$-normal $\mathrm{PTS}$ term $u$ with $(q : *) \vdash_{\mathrm{PTS}} u : q$.

*Proof.* Suppose $(q : *) \vdash_{\mathrm{PTS}} u : q$ with $u$ in $\beta$-normal form. Consider the possible syntactic shapes of $u$ (and apply generation / inversion for $\mathrm{PTS}$ typing, Barendregt 1992, Lemma 5.2.13, together with Church–Rosser for $\beta$-reduction):

1. $u = s \in \mathcal{S}$: then $s : s'$ with $s' \in \mathcal{S}$ and $s' =_\beta q$, impossible since distinct normal forms $s'$ and $q$ are not $\beta$-convertible.
2. $u = \Pi x:A. B$: then its type is a sort $s \in \mathcal{S}$ with $s =_\beta q$, impossible.
3. $u = \lambda x:A. N$: then its type is $\Pi x:A. B$ with $\Pi x:A. B =_\beta q$, impossible.
4. $u = q$: then its type is $*$ with $* =_\beta q$, impossible.
5. $u = u_1\;u_2$ with $u_1$ in $\beta$-normal form and not a $\lambda$-abstraction: by induction on the spine head, $u$ must have the form $q\;v_1\;\cdots\;v_k$ with $k \ge 1$ (since $q$ is the only variable in $(q : *)$ and neither a sort $s$ nor a $\Pi$-type has a $\Pi$-type!). But typing $q\;v_1$ requires $q$'s type $*$ to be $\beta$-convertible to a $\Pi$-type $\Pi x:A. B$, impossible by Church–Rosser. $\square$

**Lemma 2.** The $\mathrm{PTS}$ term $\ell\;q$ has no $\beta$-normal form in either $\lambda^*$ or $\lambda C_{U^-}$.

*Proof.* By Theorem 4.4 (*Preservation of typing 2*, p. 15), $\emptyset \vdash_{\mathrm{PTS}} \ell : \bot$. By weakening, $(q : *) \vdash_{\mathrm{PTS}} \ell : \Pi p:*.\, p$, and by $\Pi$-elimination, $(q : *) \vdash_{\mathrm{PTS}} \ell\;q : q$. If $\ell\;q \twoheadrightarrow_\beta u$ for some $\beta$-normal $u$, then by Subject Reduction for $\mathrm{PTS}$s (Theorem 4.1(3), p. 14), $(q : *) \vdash_{\mathrm{PTS}} u : q$, contradicting Lemma 1. $\square$

---

## 4. The Counterexample $(\Gamma, t, q)$

Define the environment $\Gamma$, term $t$, and return type $q$ (with fresh variables $q, P, c, h, x$):
$$\begin{aligned}
\Gamma &:= \bigl(\, q : *,\; P : q \to *,\; c : \Pi x:T_M.\, (P\;(x\;\delta\;L_1\;L_2\;q) \to q),\; h : \Pi x:T_M.\, ((P\;(x\;\delta\;L_1\;L_2\;q) \to q) \to q) \,\bigr), \\
t &:= h\;(\, M \cdot (c\,(M \cdot [])) \cdot [] \,), \\
C &:= q.
\end{aligned}$$

### 4.1. All inputs are cut-free and $(\mathcal{B}, \mathsf{x}')$-normal

- Every type in $\Gamma$ is cut-free and $(\mathcal{B}, \mathsf{x}')$-normal: $T_M$ is normal; $x$ is a variable, so $x\;\delta\;L_1\;L_2\;q$ is normal (with normal arguments $\delta, L_1, L_2, q$); $P$ is a variable, so $P\;(x\;\delta\;L_1\;L_2\;q)$ is normal.
- $t$ is cut-free and $(\mathcal{B}, \mathsf{x}')$-normal: $h$ and $c$ are variables, and $M$ is normal.
- $C = q$ is cut-free and $(\mathcal{B}, \mathsf{x}')$-normal.

### 4.2. $\Gamma \vdash t : q$ is derivable in full $\mathrm{PTSC}$

Let $B_{\mathrm{body}} := (P\;(x\;\delta\;L_1\;L_2\;q) \to q) \to q$, $T_h := \Pi x:T_M.\, B_{\mathrm{body}}$, $T_c := \Pi x:T_M.\, (P\;(x\;\delta\;L_1\;L_2\;q) \to q)$, $\mathrm{loop}_q := M\,(\delta \cdot L_1 \cdot L_2 \cdot q \cdot [])$, $B_{\mathrm{unnorm}} := (P\;\mathrm{loop}_q \to q) \to q$, and $c_{\mathrm{unnorm}} := P\;\mathrm{loop}_q \to q$.

In the standard full $\mathrm{PTSC}$ (Figure 6, p. 13), all of the following hold (verified via explicit Figure 6 derivation trees in `verify.py`):
1. $\Gamma\;\mathsf{wf}$, $\Gamma \vdash T_h : *$, $\Gamma \vdash T_c : *$, $\Gamma \vdash q : *$, and $\Gamma \vdash M : T_M$ (using thinning from $\emptyset \vdash M : T_M$).
2. $\Gamma \vdash \mathrm{loop}_q : q$ (using $\mathsf{Cut}_3$ on $\Gamma \vdash M : T_M$ and the list derivation for $\delta \cdot L_1 \cdot L_2 \cdot q \cdot []$), hence $\Gamma \vdash P\;\mathrm{loop}_q : *$, $\Gamma \vdash c_{\mathrm{unnorm}} : *$, and $\Gamma \vdash B_{\mathrm{unnorm}} : *$.
3. By the $\mathsf{x}'$ rules, $\langle M/x \rangle (P\;(x\;\delta\;L_1\;L_2\;q) \to q) \twoheadrightarrow_{\mathsf{x}'} c_{\mathrm{unnorm}}$. By $\mathsf{Cut}_4$ (with $\Delta = \emptyset, \Delta' = \Gamma, C' = C = * \in \mathcal{S}$, from $\Gamma \vdash M : T_M$ and $\Gamma, (x : T_M) \vdash P\;(x\;\delta\;L_1\;L_2\;q) \to q : *$), we derive $\Gamma \vdash \langle M/x \rangle (P\;(x\;\delta\;L_1\;L_2\;q) \to q) : *$. Applying `axiom` (yielding $\Gamma; c_{\mathrm{unnorm}} \vdash [] : c_{\mathrm{unnorm}}$), $\mathsf{conv}_L$ (to target stoup $\langle M/x \rangle (P\;(x\;\delta\;L_1\;L_2\;q) \to q)$), $\Pi\mathsf{L}$, and $\mathrm{Select}_c$ yields:
   $$\Gamma \vdash c\,(M \cdot []) : c_{\mathrm{unnorm}}.$$
4. By `axiom` on $\Gamma \vdash q : *$, we have $\Gamma; q \vdash [] : q$. Picking a fresh variable $y$, $\mathsf{Cut}_4$ (from $\Gamma \vdash c\,(M \cdot []) : c_{\mathrm{unnorm}}$ and $\Gamma, (y : c_{\mathrm{unnorm}}) \vdash q : *$) gives $\Gamma \vdash \langle c\,(M \cdot []) / y \rangle q : *$. Since $q \leftrightarrow^* \langle c\,(M \cdot []) / y \rangle q$ (via $\mathsf{C}_3, \mathsf{D}_1$), $\mathsf{conv}_L$ yields $\Gamma; \langle c\,(M \cdot []) / y \rangle q \vdash [] : q$, and $\Pi\mathsf{L}$ (with $\Gamma \vdash B_{\mathrm{unnorm}} : *$ and $\Gamma \vdash c\,(M \cdot []) : c_{\mathrm{unnorm}}$) gives:
   $$\Gamma; B_{\mathrm{unnorm}} \vdash c\,(M \cdot []) \cdot [] : q.$$
5. By $\mathsf{Cut}_4$ (from $\Gamma \vdash M : T_M$ and $\Gamma, (x : T_M) \vdash B_{\mathrm{body}} : *$), we derive $\Gamma \vdash \langle M/x \rangle B_{\mathrm{body}} : *$. Since $B_{\mathrm{unnorm}} \leftrightarrow^* \langle M/x \rangle B_{\mathrm{body}}$ (by $\mathsf{x}'$), applying $\mathsf{conv}_L$ gives $\Gamma; \langle M/x \rangle B_{\mathrm{body}} \vdash c\,(M \cdot []) \cdot [] : q$.
6. Applying $\Pi\mathsf{L}$ with $\Gamma \vdash T_h : *$ and $\Gamma \vdash M : T_M$ yields $\Gamma; T_h \vdash M \cdot (c\,(M \cdot [])) \cdot [] : q$.
7. Applying $\mathrm{Select}_h$ yields $\Gamma \vdash t : q$.

*(Both $\mathsf{Cut}_3$ and $\mathsf{Cut}_4$ are used in the positive full-$\mathrm{PTSC}$ derivation: $\mathsf{Cut}_3$ in Step 2 and inside the components $M, \delta, L_1, L_2, \mathrm{loop}$; $\mathsf{Cut}_4$ in Steps 3–5 to type the target stoups of $\mathsf{conv}_L$ — necessarily so by Lemma 3.3(2), p. 14, and Generation Lemma 2(1)(d), p. 30 — as well as inside the $\Pi\mathsf{L}$ steps typing $M, \delta, L_1, L_2, \mathrm{loop}$.)*

### 4.3. No cut-free derivation of $\Gamma \vdash t : q$ exists under $\Pi\mathsf{L}'$

Suppose towards a contradiction that there exists a cut-free derivation $\mathcal{D}$ of $\Gamma \vdash t : q$ in $\mathrm{PTSC}$ with $\Pi\mathsf{L}$ replaced by $\Pi\mathsf{L}'$ (i.e., using only rules `empty`, `extend`, `sorted`, $\Pi\mathsf{wf}$, $\Pi\mathsf{R}$, $\mathrm{Select}_x$, `axiom`, $\Pi\mathsf{L}'$, $\mathsf{conv}_R$, $\mathsf{conv}'_R$, $\mathsf{conv}_L$).

1. The conclusion of $\mathcal{D}$ is $\Gamma \vdash h\,(M \cdot (c\,(M \cdot [])) \cdot []) : q$. The only cut-free rules matching a term of the form `ContV h l` are $\mathsf{conv}_R$ and $\mathrm{Select}_h$. Tracing upward through the (finite) stack of $\mathsf{conv}_R$ rules reaches an instance of $\mathrm{Select}_h$ whose premiss is
   $$\Gamma; T_h \vdash M \cdot (c\,(M \cdot [])) \cdot [] : A'$$
   for some $A' \equiv_{\mathcal{B},\mathsf{x}'} q$ (since $T_h$ is the unique type assigned to $h$ in $\Gamma$).

2. From a list judgement $\Gamma; D \vdash M \cdot (c\,(M \cdot [])) \cdot [] : C'$, the only cut-free rules matching a `Cons` list are $\mathsf{conv}'_R$, $\mathsf{conv}_L$, and $\Pi\mathsf{L}'$. Each $\mathsf{conv}'_R$ leaves $D$ unchanged and each $\mathsf{conv}_L$ preserves $D \equiv_{\mathcal{B},\mathsf{x}'}$. Tracing upward must therefore reach an instance of $\Pi\mathsf{L}'$ with conclusion
   $$\Gamma; \Pi x':A. B \vdash M \cdot (c\,(M \cdot [])) \cdot [] : C''$$
   where $\Pi x':A. B \equiv_{\mathcal{B},\mathsf{x}'} T_h = \Pi x:T_M.\, B_{\mathrm{body}}$.

3. By Section 4.1, Corollary 4.2 (p. 15; $\mathcal{B}(-)$ reflects and preserves conversion),
   $$\Pi x':\mathcal{B}(A).\,\mathcal{B}(B) =_\beta \Pi x:\mathcal{B}(T_M).\,\mathcal{B}(B_{\mathrm{body}}).$$
   By Church–Rosser for $\beta$-reduction and injectivity of $\Pi$, $\alpha$-renaming both $x'$ and $x$ to a fresh variable $z \notin \mathrm{FV}(B) \cup \mathrm{FV}(B_{\mathrm{body}}) \cup \{x, x'\}$ yields $\mathcal{B}(B)[z/x'] =_\beta \mathcal{B}(B_{\mathrm{body}})[z/x]$.

4. By the side-condition of $\Pi\mathsf{L}'$, the stoup $B'$ of its third premiss is a $(\mathcal{B}, \mathsf{x}')$-normal form such that $\langle M/x' \rangle B \twoheadrightarrow_{\mathcal{B},\mathsf{x}'} B'$.
   - Every ground $(\mathcal{B}, \mathsf{x}')$-normal form translates under $\mathcal{B}(-)$ to a $\beta$-normal $\mathrm{PTS}$ term! (Directly by Lemma 2.6(2) and Theorem 2.5, p. 10; note also that a ground $(\mathcal{B}, \mathsf{x}')$-normal form contains no explicit substitutions, no list appends, no `M · []`, no `(x l1) l2` or `(M l1) l2`, and no `(λx. N1) (N2 · l)`, while any `M l` with $M \in \{s, \Pi x^A. B\}$ translates with head $s$ or $\Pi$, never $\lambda$, so $\mathcal{B}(-)$ never introduces a $\beta$-redex.)
   - By Corollary 4.2 (p. 15) and $\alpha$-equivalence,
     $$\mathcal{B}(B') =_\beta \mathcal{B}(\langle M/x' \rangle B) =_\beta \mathcal{B}(B)[\mathcal{B}(M)/x'] =_\beta \mathcal{B}(B_{\mathrm{body}})[\mathcal{B}(M)/x] = (P\;(\ell\;q) \to q) \to q.$$

5. Since $\mathcal{B}(B')$ is in $\beta$-normal form, by Church–Rosser of $\beta$-reduction in $\mathrm{PTS}$s (Section 2, Corollary 2.9, p. 11),
   $$(P\;(\ell\;q) \to q) \to q \twoheadrightarrow_\beta \mathcal{B}(B').$$
   Because $P$ and $q$ are distinct variables and the arrows are $\Pi$-types with unused bound variables, any $\beta$-reduct of $(P\;(\ell\;q) \to q) \to q$ has the shape $(P\;u \to q) \to q$ with $\ell\;q \twoheadrightarrow_\beta u$. Since $(P\;u \to q) \to q = \mathcal{B}(B')$ is in $\beta$-normal form, $u$ must be in $\beta$-normal form.

6. This contradicts Lemma 2 ($\ell\;q$ has no $\beta$-normal form). $\square$

---

## Verification

Run from the repository root:

```sh
.venv/bin/python -B -W error -u targets/lengrand-1012.3372-ptsc-cutfree/verify.py
```

Outputs `[PASS]` for both `lambda*` and `lambda_C_U-` plus `[PASS] AST purity check` (exit 0).
