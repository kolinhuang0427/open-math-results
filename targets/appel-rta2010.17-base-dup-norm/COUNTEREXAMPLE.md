# Counterexample: Normalisation Is Not Modular for Pattern STTRSs Allowing Duplication of Base-Type Variables

**Target:** Claus Appel, Vincent van Oostrom, and Jakob Grue Simonsen, *Higher-Order (Non-)Modularity*, *RTA 2010*, *LIPIcs* **6**:17–32, 2010 (`doi:10.4230/LIPIcs.RTA.2010.17`), **Remark 6.21** (p. 31):

> **Remark 6.21.** Since terms of base type are 'applicatively intert' [*sic*] it might be possible to lift the non-duplicatingness restriction on variables of base type in Theorem 6.19, by appropriately adapting the component-type size. We leave this to future research.

Here Theorem 6.19 states: *"Normalisation is modular for non-duplicating pattern STTRSs."* (Theorem 6.18 states the corresponding result for termination.)

---

## Theorem

**NO.** Normalisation is **not** modular for pattern STTRSs if the non-duplicatingness restriction (Definition 6.13, p. 29) is lifted on variables of base type—even when:
- every higher-order (non-base-type) variable occurs at most once on every right-hand side (in fact, exactly once on both sides);
- one of the two systems is strictly linear (does not duplicate even base-type variables);
- both systems are single-rule, pattern, left-linear, non-overlapping (hence orthogonal and confluent), non-collapsing, non-erasing, and **terminating** (strongly normalising, hence normalising);
- there is only a single base type $o$, and the non-normalisable witness term is closed and of base type $o$.

---

## 1. The Counterexample

Fix one base type $o$ and write $\to$ right-associatively for simple function types and application left-associatively. Define the second-order type
$$\tau_f \;:=\; o \to (o \to o \to o) \to o.$$

Define two disjoint simply typed applicative TRSs (STTRSs) $T_0 = (\Sigma_0, R_0)$ and $T_1 = (\Sigma_1, R_1)$:

- **System $T_0$ (white):**
  - Signature: $\Sigma_0 = \{\, f : \tau_f \,\}$ (with typed variables $x : o$ and $Z : o \to o \to o$).
  - Rule ($R_0$):
    $$f\,x\,Z \;\longrightarrow\; Z\,x\,x.$$

- **System $T_1$ (black):**
  - Signature: $\Sigma_1 = \{\, g : \tau_f \to o,\;\; h : o \to o \to o \,\}$ (with typed variables $F : \tau_f$ and $X : o$).
  - Rule ($R_1$):
    $$h\,(g\,F)\,X \;\longrightarrow\; F\,X\,h.$$

*(Optional non-empty ground signatures: one may adjoin inert constants $a : o \in \Sigma_0$ and $b : o \in \Sigma_1$ without altering any claim below.)*

---

## 2. Verification of All Hypotheses

1. **Disjoint signatures:** $\Sigma_0 \cap \Sigma_1 = \emptyset$ ($\Sigma_0 = \{f\}$, $\Sigma_1 = \{g, h\}$).

2. **Simple typability:**
   - In $R_0$: $x : o$ and $Z : o \to o \to o$, so $f\,x : (o \to o \to o) \to o$, $f\,x\,Z : o$, $Z\,x : o \to o$, and $Z\,x\,x : o$. Both sides have base type $o$.
   - In $R_1$: $F : \tau_f$ and $X : o$, so $g\,F : o$, $h\,(g\,F) : o \to o$, $h\,(g\,F)\,X : o$, $F\,X : (o \to o \to o) \to o$, and $F\,X\,h : o$. Both sides have base type $o$.

3. **Pattern STTRSs (Definition 1.1, p. 18):**
   - Subterms of $f\,x\,Z$ are $f, x, Z, f\,x, f\,x\,Z$; no variable occurs actively (no subterm has shape $V\,t$). Not a single variable.
   - Subterms of $h\,(g\,F)\,X$ are $h, g, F, X, g\,F, h\,(g\,F), h\,(g\,F)\,X$; no variable occurs actively. Not a single variable.

4. **Variable-occurrence / non-duplicatingness conditions (Definition 6.13, p. 29):**
   - In $R_0$: the sole higher-order variable $Z : o \to o \to o$ occurs $1$ time on the LHS and $1$ time on the RHS. Only the **base-type** variable $x : o$ is duplicated ($1$ time on the LHS, $2$ times on the RHS).
   - In $R_1$: $F : \tau_f$ occurs $1$ time on the LHS and $1$ time on the RHS; $X : o$ occurs $1$ time on the LHS and $1$ time on the RHS. Thus $T_1$ is strictly linear (non-duplicating even for base-type variables).
   - Both rules are left-linear, non-overlapping (each is a single rule whose head symbol occurs once in its LHS), hence orthogonal and confluent; both are also non-collapsing (neither RHS is a variable) and non-erasing ($\mathrm{FV}(\mathrm{LHS}) = \mathrm{FV}(\mathrm{RHS})$).

5. **$T_0$ is terminating (hence normalising) on all simply typed $\Sigma_0$-terms (including open terms with free variables of arbitrary simple types):**
   Define $\mu : \mathrm{Terms}(\Sigma_0, \mathcal{V}) \to \mathbb{N}_{>0}$ inductively by:
   - $\mu(v) = 1$ for every variable $v \in \mathcal{V}$ (of any type),
   - $\mu(f) = 1$ (and $\mu(a) = 1$ if an inert constant $a : o$ is adjoined),
   - $\mu(f\,t) = 2\mu(t) + 1$ for any term $t : o$,
   - $\mu(t_1\,t_2) = \mu(t_1) + \mu(t_2)$ for every application $t_1\,t_2$ with $t_1 \not\equiv f$.

   Note $\mu$ is well-defined and takes values in $\mathbb{N}_{>0}$. We show $\mu(t) > \mu(s)$ for every rewrite step $t \to_{R_0} s$ by induction on the rewrite position:
   - **Root step:** $t = (f\,\sigma(x))\,\sigma(Z)$ and $s = (\sigma(Z)\,\sigma(x))\,\sigma(x)$ for a well-typed substitution $\sigma$.
     - Since $f\,\sigma(x) \not\equiv f$, we have $\mu(t) = \mu(f\,\sigma(x)) + \mu(\sigma(Z)) = 2\mu(\sigma(x)) + \mu(\sigma(Z)) + 1$.
     - Since $\sigma(Z)\,\sigma(x)$ is an application, $\sigma(Z)\,\sigma(x) \not\equiv f$; and since $\mathrm{type}(\sigma(Z)) = o \to o \to o \ne o \to (o \to o \to o) \to o = \mathrm{type}(f)$, we also have $\sigma(Z) \not\equiv f$.
     - Therefore $\mu(s) = \mu(\sigma(Z)\,\sigma(x)) + \mu(\sigma(x)) = \mu(\sigma(Z)) + 2\mu(\sigma(x))$.
     - Hence $\mu(t) = \mu(s) + 1 > \mu(s)$.
   - **Right congruence ($t = t_1\,u \to_{R_0} t_1\,u' = s$ with $\mu(u) > \mu(u')$):**
     - If $t_1 \equiv f$, then $\mu(t) = 2\mu(u) + 1 > 2\mu(u') + 1 = \mu(s)$.
     - If $t_1 \not\equiv f$, then $\mu(t) = \mu(t_1) + \mu(u) > \mu(t_1) + \mu(u') = \mu(s)$.
   - **Left congruence ($t = u\,t_2 \to_{R_0} u'\,t_2 = s$ with $\mu(u) > \mu(u')$):**
     - Because $f$ is a single symbol with no proper subterms and cannot match $f\,x\,Z$, we have $u \not\equiv f$.
     - Because the RHS $Z\,x\,x$ is an application (never a single symbol), every reduct $u'$ of any term $u$ is an application, so $u' \not\equiv f$.
     - Therefore $\mu(t) = \mu(u) + \mu(t_2) > \mu(u') + \mu(t_2) = \mu(s)$.

   Since $\mathbb{N}_{>0}$ is well-founded, $T_0$ is terminating and therefore normalising.

6. **$T_1$ is terminating (hence normalising) on all simply typed $\Sigma_1$-terms (including open terms):**
   Let $\#_g(t) \in \mathbb{N}$ be the number of occurrences of $g$ in $t$. Clearly $\#_g(t_1\,t_2) = \#_g(t_1) + \#_g(t_2)$ is strictly monotone in both arguments. For any root step $h\,(g\,\sigma(F))\,\sigma(X) \to_{R_1} \sigma(F)\,\sigma(X)\,h$,
   $$\#_g(h\,(g\,\sigma(F))\,\sigma(X)) = 1 + \#_g(\sigma(F)) + \#_g(\sigma(X)) > \#_g(\sigma(F)) + \#_g(\sigma(X)) = \#_g(\sigma(F)\,\sigma(X)\,h).$$
   By strict monotonicity, $\#_g(t) > \#_g(s)$ for every step $t \to_{R_1} s$, so $T_1$ is terminating and therefore normalising.

---

## 3. Failure of Normalisation (and Termination) in $T_0 \oplus T_1$

Consider the two closed terms of base type $o$ over $\Sigma_0 \uplus \Sigma_1$:
$$M \;:=\; f\,(g\,f)\,h : o, \qquad N \;:=\; h\,(g\,f)\,(g\,f) : o.$$

- **Well-typedness:** $f : \tau_f$, so $g\,f : o$; $h : o \to o \to o$; thus $f\,(g\,f) : (o \to o \to o) \to o$, $M = f\,(g\,f)\,h : o$, $h\,(g\,f) : o \to o$, and $N = h\,(g\,f)\,(g\,f) : o$.
- **Reduction $M \to_{R_0} N$:** with $\sigma_0(x) = g\,f : o$ and $\sigma_0(Z) = h : o \to o \to o$,
  $$M = f\,(g\,f)\,h \;\xrightarrow{R_0}\; h\,(g\,f)\,(g\,f) = N.$$
- **Reduction $N \to_{R_1} M$:** with $\sigma_1(F) = f : \tau_f$ and $\sigma_1(X) = g\,f : o$,
  $$N = h\,(g\,f)\,(g\,f) \;\xrightarrow{R_1}\; f\,(g\,f)\,h = M.$$
- **Uniqueness of reducts (no normal form reachable from $M$):**
  - The proper subterms of $M = (f\,(g\,f))\,h$ are $f$, $g$, $g\,f$, $f\,(g\,f)$, and $h$. None matches $f\,x\,Z$ (requires root $f$ with $2$ arguments) or $h\,(g\,F)\,X$ (requires root $h$ with $2$ arguments). Hence the only redex in $M$ is $M$ itself (via $R_0$), so $N$ is the unique one-step reduct of $M$.
  - The proper subterms of $N = (h\,(g\,f))\,(g\,f)$ are $h$, $g$, $f$, $g\,f$, and $h\,(g\,f)$. None matches $f\,x\,Z$ or $h\,(g\,F)\,X$. Hence the only redex in $N$ is $N$ itself (via $R_1$), so $M$ is the unique one-step reduct of $N$.

Consequently, every reduction sequence starting from $M$ oscillates $M \to N \to M \to N \to \cdots$ forever and never reaches a normal form. Therefore $T_0 \oplus T_1$ is neither normalising nor terminating. $\square$

---

## 4. Why "Applicatively Inert" Fails & Verification

Although a term $t : o$ of base type cannot itself be applied as a function head, in a disjoint union a black constructor $g : \tau_f \to o$ can **encapsulate** a higher-order symbol $f : \tau_f$ inside a base-type term $g\,f : o$. A white rule ($f\,x\,Z \to Z\,x\,x$) can then duplicate $g\,f$ (using only a base-type variable $x : o$) and pass both copies to a black function $h$, which unwraps one copy via $h\,(g\,F)\,X \to F\,X\,h$ and reapplies it to the second copy. In particular, adapting Definition 6.7 (*RTA 2010*, p. 28) by setting $\#o = 0$ (so $\#(o \to o \to o) = 2$ and $\#\tau_f = 4$) strictly **increases** the component-type size across $M \to_{R_0} N$:
$$|M| = |f\,\text{\scriptsize$\blacksquare$}\,\text{\scriptsize$\blacksquare$}(g\,\text{\scriptsize$\square$}(f),\, h)| = (|g\,\text{\scriptsize$\square$}(f)|_0 + |h|_0,\; |g\,\text{\scriptsize$\square$}(f)|_0 + |h|_0) = (4 + 2, 4 + 2) = (6, 6),$$
$$|N| = |h\,(g\,\text{\scriptsize$\square$})\,(g\,\text{\scriptsize$\square$})(f, f)| = (|f|_1 + |f|_1,\; |f|_1 + |f|_1) = (4 + 4, 4 + 4) = (8, 8).$$
Thus $|M| = (6, 6) < (8, 8) = |N| > (6, 6) = |M|$.

**Non-claims:**
- This does not affect Theorem 6.18 or Theorem 6.19 (both require full non-duplicatingness including base-type variables).
- We make no claim about lifting base-type duplication when all symbols have order $\le 1$ (first-order TRSs, where normalisation is already modular by Middeldorp 1989) or order $\le 2$ (in our counterexample $\mathrm{ord}(f) = 2$ and $\mathrm{ord}(g) = 3$).
- We make no claim about Remark 5.2 (confluence of non-duplicating STTRSs) or the `?` entries for CRSs/PRSs in Table 1.

**Verification:** [verify.py](file:///Users/kolin/Documents/open-math/targets/appel-rta2010.17-base-dup-norm/verify.py) checks (pure exact integers/tuples, zero float/complex/div, Python 3.9 compatible, AST self-audited):
1. Simple type-checking of $R_0, R_1, M, N$, disjointness, pattern property, left-linearity, non-overlappingness, non-collapsingness, non-erasingness, exact variable occurrence counts (only $x : o$ duplicated in $R_0$; $R_1$ linear).
2. Exhaustive one-step rewriting of $M$ and $N$ (all subterm positions) confirming $\mathrm{reducts}(M) = \{N\}$ and $\mathrm{reducts}(N) = \{M\}$ (also with inert constants $a : o, b : o$ adjoined).
3. Exhaustive term enumeration verifying $\mu(t) > \mu(s)$ on every $R_0$-step (with base-type and higher-order free variables) and $\#_g(t) > \#_g(s)$ on every $R_1$-step, plus exact equality $\mu(l\sigma) = \mu(r\sigma) + 1$ over enumerated well-typed substitutions $\sigma$.
4. Sanity check on Appel–van Oostrom–Simonsen Counterexample 2.5 (`f a Z -> f (Z a) Z`, `g W -> W`) confirming the exact 2-cycle $f\,a\,g \leftrightarrow f\,(g\,a)\,g$.
