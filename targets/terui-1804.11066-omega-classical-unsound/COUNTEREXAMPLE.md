# Counterexample: `(Ω_0 left)` Is Not Sound in Full Boolean-Valued Structures

## Reference and Definitions

From Kazushige Terui, *"MacNeille Completion and Buchholz' Omega Rule for Parameter-Free Second Order Logics"*, *CSL 2018*, *LIPIcs* **119**:37:1–37:19 (`doi:10.4230/LIPIcs.CSL.2018.37`, `CC-BY 3.0`, `https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CSL.2018.37`), and extended preprint `arXiv:1804.11066v2` (no paywalled journal extension). Exact correspondence between the two versions:

| Item | Published *LIPIcs* **119** VoR (CSL 2018) | Extended `arXiv:1804.11066v2` (2019) |
|---|---|---|
| Language $\mathcal{L}$, $\mathrm{Tm}$, $\mathrm{FMP}_0$ | Sec. 3.2–3.3, pp. 37:5–37:6 | Sec. 2.2–2.3, pp. 6–8 |
| Naive $\Omega$-rule & index set | Sec. 4.1, p. 37:7: $(\Omega^\flat)$, $|\forall X.\,\phi|^\flat$ | Sec. 3.1, p. 11 & Sec. 3.2 Fig. 2, p. 13: $(\Omega_0\text{ left})$, $|\forall X.\,\phi|_0$ |
| Heyting-valued term structures & Soundness | Sec. 5, p. 37:10 (Lemma 9) | Sec. 4, pp. 15–16 (Lemma 4.1) |
| MacNeille completion $\iff$ $\Omega$-rule soundness | Sec. 5, p. 37:11 (Theorem 10) | Sec. 4, p. 16 (Theorem 4.2) |
| Heyting counterexample & open question | Sec. 5, p. 37:12 (Proposition 11) | Sec. 4, p. 18 (Proposition 4.4) |

Note that $(\Omega^\flat)$ and $(\Omega_0\text{ left})$ are the identical rule under the two versions' notations; below we write $(\Omega_0\text{ left})$ and $|\forall X.\,\phi|_0$.

- A language $\mathcal{L}$ consists of function symbols and predicate symbols of arbitrary finite arities (*LIPIcs* 119 Sec. 3.2 p. 37:5 / Sec. 5 p. 37:10; `arXiv:1804.11066v2` Sec. 4 p. 15).
- A **full Boolean-valued (term) structure** for $\mathcal{L}$ is $\mathcal{M} = \langle \mathbf{B}, \mathrm{Tm}, \mathbf{B}^{\mathrm{Tm}}, \mathcal{L} \rangle$, where $\mathbf{B}$ is a complete Boolean algebra (hence a complete Heyting algebra), $\mathrm{Tm}$ is the set of all $\mathcal{L}$-terms (variables plus function applications), $f^{\mathcal{M}}(\vec{t}) = f(\vec{t})$, and $p^{\mathcal{M}} : \mathrm{Tm}^n \to \mathbf{B}$ for each $n$-ary predicate $p \in \mathcal{L}$.
- A valuation $V : \mathrm{VAR} \to \mathbf{B}^{\mathrm{Tm}}$ evaluates formulas by:
  - $V(p(\vec{t})) = p^{\mathcal{M}}(\vec{t})$, $V(X(t)) = V(X)(t)$, $V(\bot) = \bot$,
  - $V(\phi \star \psi) = V(\phi) \star V(\psi)$ for $\star \in \{\land, \lor, \to\}$,
  - $V(\forall x.\,\phi(x)) = \bigwedge_{t \in \mathrm{Tm}} V(\phi(t))$, $V(\exists x.\,\phi(x)) = \bigvee_{t \in \mathrm{Tm}} V(\phi(t))$,
  - $V(\forall X.\,\phi(X)) = \bigwedge_{F \in \mathbf{B}^{\mathrm{Tm}}} V[F/X](\phi(X))$, $V(\exists X.\,\phi(X)) = \bigvee_{F \in \mathbf{B}^{\mathrm{Tm}}} V[F/X](\phi(X))$.
- For a parameter-free sentence $\forall X.\,\phi(X) \in \mathrm{FMP}_0$ (no free first-order variables, no free second-order variables other than $X$, no second-order quantifiers in $\phi$), define
  $$|\forall X.\,\phi(X)|_0^{\mathcal{S}} := \{ \Delta \subseteq_{\mathrm{fin}} \mathrm{Fm} : \mathcal{S} \vdash_{\mathrm{cf}} \Delta \Rightarrow \phi(Y) \text{ for some } Y \notin \mathrm{FV}(\Delta) \},$$
  where $\mathcal{S} = \mathbf{LI}$ in Terui's literal definition (p. 13, p. 18). To rule out any ambiguity in *"is the $\Omega$-rule classically sound?"*, we also consider $\mathcal{S} = \mathbf{LK}$ (classical sequent calculus) and $\mathcal{S} = \mathbf{LK}_\omega$ (classical sequent calculus with Schütte's $\omega$-rules for $\forall x$ right and $\exists x$ left, using the same term set $\mathrm{Tm}$).
- The rule $(\Omega_0\text{ left})$ is:
  $$\frac{\{\Delta \Rightarrow \bot\}_{\Delta \in |\forall X.\,\phi|_0^{\mathcal{S}}}}{\forall X.\,\phi \Rightarrow \bot}.$$
  It is **sound** in $(\mathcal{M}, V)$ if $V(\Delta) = 0$ for all $\Delta \in |\forall X.\,\phi|_0^{\mathcal{S}}$ implies $V(\forall X.\,\phi) = 0$.

## Main Counterexample (Works for $\mathcal{S} \in \{\mathbf{LI}, \mathbf{LK}, \mathbf{LK}_\omega\}$)

**Theorem.** There exists a full Boolean-valued term structure $\mathcal{M}$ over the two-element complete Boolean algebra $\mathbf{B} = \{0, 1\}$, a valuation $V$, and a sentence $\forall X.\,\phi(X) \in \mathrm{FMP}_0$ such that:
1. $V(\forall X.\,\phi(X)) = 1$, and
2. $V(\Delta) = 0$ for every $\Delta \in |\forall X.\,\phi(X)|_0^{\mathcal{S}}$, for all three systems $\mathcal{S} \in \{\mathbf{LI}, \mathbf{LK}, \mathbf{LK}_\omega\}$.

Hence every premise $\Delta \Rightarrow \bot$ is satisfied ($V(\Delta) \le V(\bot)$), while the conclusion $\forall X.\,\phi \Rightarrow \bot$ fails ($V(\forall X.\,\phi) = 1 \not\le 0 = V(\bot)$).

### Construction

- **Language:** $\mathcal{L} = \{<\}$, consisting of a single binary predicate symbol $<$ (no constants, no function symbols, no equality). Its term set is $\mathrm{Tm} = \mathrm{Var} = \{x_0, x_1, x_2, \dots\}$ (countably infinite).
- **Boolean algebra:** $\mathbf{B} = \{0, 1\}$ (complete Boolean algebra).
- **Structure:** $\mathcal{M} = \langle \{0, 1\}, \mathrm{Tm}, \{0, 1\}^{\mathrm{Tm}}, \{<\} \rangle$, with $x_i <^{\mathcal{M}} x_j = 1 \iff i < j$ (so $(\mathrm{Tm}, <^{\mathcal{M}}) \cong (\omega, <)$).
- **Valuation:** $V(X)(t) = 0$ for all $X \in \mathrm{VAR}$ and all $t \in \mathrm{Tm}$.
- **Formula:**
  $$\phi(X) \;:=\; (\exists x.\, X(x)) \;\to\; \exists x.\,\bigl(X(x) \land \forall y.\, (y < x \to (X(y) \to \bot))\bigr).$$
  Notice $\phi(X) \in \mathrm{Fm}$ contains no second-order quantifiers, no free first-order variables, and only the single free second-order variable $X$, so $\forall X.\,\phi(X) \in \mathrm{FMP}_0$.

### Proof

**Part 1: $V(\forall X.\,\phi(X)) = 1$.**
Take any $F \in \{0, 1\}^{\mathrm{Tm}}$. If $V[F/X](\exists x.\, X(x)) = 0$, then $V[F/X](\phi(X)) = 1$. Otherwise, the set $S = \{i \in \mathbb{N} : F(x_i) = 1\}$ is nonempty. Since $(\mathbb{N}, <)$ is well-ordered, $S$ has a least element $i_0 = \min S$. Then $F(x_{i_0}) = 1$, and for every $j \in \mathbb{N}$, if $x_j <^{\mathcal{M}} x_{i_0}$ (i.e., $j < i_0$), then $j \notin S$, so $F(x_j) = 0$ and thus $V[F/X](x_j < x_{i_0} \to (X(x_j) \to \bot)) = 1$. Hence $V[F/X](\exists x.\,(X(x) \land \forall y.\,(y < x \to (X(y) \to \bot)))) = 1$, so $V[F/X](\phi(X)) = 1$. Taking the infimum over all $F \in \{0, 1\}^{\mathrm{Tm}}$ gives $V(\forall X.\,\phi(X)) = 1$.

**Part 2: $V(\Delta) = 0$ for every $\Delta \in |\forall X.\,\phi(X)|_0^{\mathcal{S}}$ ($\mathcal{S} \in \{\mathbf{LI}, \mathbf{LK}, \mathbf{LK}_\omega\}$).**
Because $\mathbf{LI} \subseteq \mathbf{LK} \subseteq \mathbf{LK}_\omega$ (every cut-free proof in $\mathbf{LI}$ or $\mathbf{LK}$ yields one in $\mathbf{LK}_\omega$, using $(\forall x\text{ right})$ simulated by $(\omega\text{ right})$ with fresh variable substitution into terms, and dually for $(\exists x\text{ left})$), it suffices to prove the claim for $\mathcal{S} = \mathbf{LK}_\omega$ (with direct verification of $\mathbf{LK}$ included).

Let $\Delta \subseteq_{\mathrm{fin}} \mathrm{Fm}$ satisfy $\mathbf{LK}_\omega \vdash_{\mathrm{cf}} \Delta \Rightarrow \phi(Y)$ for some $Y \notin \mathrm{FV}(\Delta)$. (In fact we only need provability in $\mathbf{LK}_\omega$, cut-free or not.)

1. *Eliminating free second-order variables in $\Delta$:* Let $X_1, \dots, X_s$ be all free second-order variables occurring in $\Delta$ (all distinct from $Y$). Let $\Delta'$ be obtained from $\Delta$ by replacing every atomic formula $X_k(t)$ with $\bot$ ($1 \le k \le s$). Since $V(X_k)(t) = 0 = V(\bot)$, structural induction gives $V(\Delta') = V(\Delta)$. Because $Y \notin \{X_1, \dots, X_s\}$, applying the same substitution $\lambda t.\,\bot$ throughout the derivation of $\Delta \Rightarrow \phi(Y)$ preserves validity of all rules of $\mathbf{LK}_\omega$ (initial sequents $X_k(t) \Rightarrow X_k(t)$ become $\bot \Rightarrow \bot$, valid by $(\bot\text{ left})$, and quantifier/$\omega$ rules commute with the substitution because $\bot$ contains no variables). Thus $\mathbf{LK}_\omega \vdash \Delta' \Rightarrow \phi(Y)$, where $\Delta'$ is a finite set of pure first-order $\{<\}$-formulas.

2. *Elementary equivalence $(\omega, <) \equiv (\omega + \mathbb{Z}, <^*)$ with finite initial parameters:*
   Suppose for contradiction that $V(\Delta') = 1$. Since $\Delta'$ is finite, let $K \in \mathbb{N}$ be such that every free first-order variable occurring in $\Delta'$ lies in $\{x_0, x_1, \dots, x_K\}$.
   Let $\mathcal{A} = (\omega, <)$ and $\mathcal{B} = (\omega + \mathbb{Z}, <^*)$, where every element of $\omega$ precedes every element of $\mathbb{Z}$, and each copy carries its standard integer order. For $u \le v$ in $\mathcal{A}$ or $\mathcal{B}$, define the exact order distance
   $$d(u, v) = \begin{cases} v - u \in \mathbb{N} & \text{if } u, v \text{ lie in the same copy ($\omega$ or $\mathbb{Z}$)}, \\ \infty & \text{if } u \in \omega \text{ and } v \in \mathbb{Z}. \end{cases}$$

   **Lemma (Ehrenfeucht–Fraïssé strategy).** For every $r \in \mathbb{N}$, Duplicator has a winning strategy in the $r$-round Ehrenfeucht–Fraïssé game on $(\mathcal{A}, \mathcal{B})$ starting from the pebbled pairs $(0, 0), (1, 1), \dots, (K, K)$.

   *Proof of Lemma.* We maintain the invariant $\mathcal{I}_r$ (with $r$ rounds remaining) that the distinct pebbled pairs sorted in order are $(a_0, b_0), (a_1, b_1), \dots, (a_m, b_m)$ with $a_0 = b_0 = 0$, $a_0 < \dots < a_m$, $b_0 <^* \dots <^* b_m$, and for every $0 \le j < m$:
   - either $d(a_j, a_{j+1}) = d(b_j, b_{j+1}) \le 3^r$,
   - or both $d(a_j, a_{j+1}) > 3^r$ and $d(b_j, b_{j+1}) > 3^r$.

   Initially $(a_j, b_j) = (j, j)$ for $0 \le j \le K$, so every consecutive gap is $1 = 1 \le 3^r$, and $\mathcal{I}_r$ holds. When $r = 0$, $\mathcal{I}_0$ implies the pebbled map is a partial isomorphism of $\{<, =\}$-structures.

   For $r \ge 1$, set $h = 3^{r-1} \ge 1$ (so $3^r = 3h$). Suppose Spoiler picks a new element (picking an already pebbled element is answered by its mate, and $\mathcal{I}_r \implies \mathcal{I}_{r-1}$). Neither structure has an element below $0$, so either:
   - *Above the maximum pebble* ($u > a_m$ in $\mathcal{A}$; symmetric for $v >^* b_m$ in $\mathcal{B}$): if $d(a_m, u) \le h$, pick $v = b_m + d(a_m, u)$; otherwise ($d(a_m, u) > h$, including $\infty$ in the symmetric case) pick $v = b_m + (h + 1)$. Both copies ($\omega$ and $\mathbb{Z}$) are closed under adding positive integers, and the new gap either matches exactly ($\le h$) or is $> h$ on both sides.
   - *Strictly between consecutive pebbles* ($a_j < u < a_{j+1}$ in $\mathcal{A}$; symmetric for $b_j <^* v <^* b_{j+1}$ in $\mathcal{B}$):
     - If $d(a_j, a_{j+1}) = d(b_j, b_{j+1}) = D \le 3h$: pick $v = b_j + d(a_j, u)$, splitting both gaps into the exact same pair $(d(a_j, u), D - d(a_j, u))$, so $\mathcal{I}_{r-1}$ holds.
     - If both $d(a_j, a_{j+1}) > 3h$ and $d(b_j, b_{j+1}) > 3h$: let $\delta_L = d(a_j, u)$ and $\delta_R = d(u, a_{j+1})$. Note we cannot have both $\delta_L \le h$ and $\delta_R \le h$, since then $d(a_j, a_{j+1}) = \delta_L + \delta_R \le 2h < 3h$.
       - If $\delta_L \le h$: pick $v = b_j + \delta_L$. This lies in the same copy as $b_j$ with $b_j <^* v <^* b_{j+1}$ and $d(v, b_{j+1}) > h$ (either $\infty$, or $d(b_j, b_{j+1}) - \delta_L \ge (3h+1) - h = 2h + 1 > h$).
       - If $\delta_R \le h$: pick $v = b_{j+1} - \delta_R$. This lies in the same copy as $b_{j+1}$ (valid whether $b_{j+1} \in \mathbb{Z}$, or $b_{j+1} \in \omega$ where $b_j \in \omega$ and $b_{j+1} - b_j \ge 3h + 1 > h \ge \delta_R$) with $b_j <^* v <^* b_{j+1}$ and $d(b_j, v) > h$ (either $\infty$, or $d(b_j, b_{j+1}) - \delta_R \ge 2h + 1 > h$).
       - If $\delta_L > h$ and $\delta_R > h$: pick $v = b_j + (h + 1)$. Then $d(b_j, v) = h + 1 > h$, and $d(v, b_{j+1}) > h$ (either $\infty$, or $d(b_j, b_{j+1}) - (h + 1) \ge (3h + 1) - (h + 1) = 2h > h$).
     (In the symmetric case where Spoiler picks $v$ strictly between $b_j$ and $b_{j+1}$, every step applies identically because $\mathcal{A}$ has $a_{j+1} - \delta_R > a_j$ whenever $d(a_j, a_{j+1}) > 3h \ge h \ge \delta_R$.)
   Hence $\mathcal{I}_{r-1}$ holds in all cases. $\square$

   Choosing $r$ to be the maximum quantifier depth of formulas in $\Delta'$, the Lemma implies that $\Delta'$ holds in $\mathcal{B} = (\omega + \mathbb{Z}, <^*)$ under the assignment $x_i \mapsto i \in \omega$ ($0 \le i \le K$), because $V(\Delta') = 1$ means $\Delta'$ holds in $\mathcal{A} = (\omega, <)$ under $x_i \mapsto i$.

3. *Refuting $\mathbf{LK}_\omega \vdash \Delta' \Rightarrow \phi(Y)$:*
   Since $\omega + \mathbb{Z}$ is countably infinite, fix a bijection $\pi : \mathrm{Tm} \to \omega + \mathbb{Z}$ such that $\pi(x_i) = i \in \omega$ for all $0 \le i \le K$. Define the full Boolean-valued term structure $\mathcal{M}^* = \langle \{0, 1\}, \mathrm{Tm}, \{0, 1\}^{\mathrm{Tm}}, \{<\} \rangle$ by $t_1 <^{\mathcal{M}^*} t_2 = 1 \iff \pi(t_1) <^* \pi(t_2)$, and define a valuation $V^*$ by $V^*(Y)(t) = 1 \iff \pi(t) \in \mathbb{Z}$ (and $V^*(Z)(t) = 0$ for all $Z \neq Y$).

   Because $\pi : \mathrm{Tm} \to \omega + \mathbb{Z}$ is a bijection, structural induction shows that for every first-order formula $\psi(\vec{x})$ in $\{<, Y\}$, $V^*(\psi) = 1$ iff $(\omega + \mathbb{Z}, <^*, \mathbb{Z}) \models \psi[\vec{x} \mapsto \pi(\vec{x})]$.
   - Thus $V^*(\Delta') = 1$ (since $Y \notin \mathrm{FV}(\Delta')$ and $\pi(x_i) = i$ for $0 \le i \le K$).
   - Yet $V^*(\phi(Y)) = 0$: $\mathbb{Z}$ is nonempty (so $V^*(\exists x.\,Y(x)) = 1$), and for every $t \in \mathrm{Tm}$ with $\pi(t) = z \in \mathbb{Z}$, the element $t' = \pi^{-1}(z - 1) \in \mathrm{Tm}$ satisfies $t' <^{\mathcal{M}^*} t$ and $V^*(Y)(t') = 1$ (so $V^*(\exists x.\,(Y(x) \land \forall y.\,(y < x \to (Y(y) \to \bot)))) = 0$).
   - Finally, every inference rule of $\mathbf{LK}_\omega$ (including $(\omega\text{ left})$ and $(\omega\text{ right})$, since $\forall x, \exists x$ are evaluated as infima/suprema over $\mathrm{Tm}$ itself!) is sound in $(\mathcal{M}^*, V^*)$: if $\mathbf{LK}_\omega \vdash \Gamma \Rightarrow \Pi$, then $V^*(\bigwedge \Gamma) \le V^*(\bigvee \Pi)$. (For $\mathbf{LK}$, ordinary classical soundness applies directly, and every $\mathbf{LK}$ proof transforms to an $\mathbf{LK}_\omega$ proof.)

   Applying soundness to $\mathbf{LK}_\omega \vdash \Delta' \Rightarrow \phi(Y)$ yields $1 = V^*(\Delta') \le V^*(\phi(Y)) = 0$, contradiction!

Therefore $V(\Delta) = V(\Delta') = 0$ for every $\Delta \in |\forall X.\,\phi(X)|_0^{\mathcal{S}}$, whereas $V(\forall X.\,\phi(X)) = 1$. Hence $(\Omega_0\text{ left})$ is **not** sound in $(\mathcal{M}, V)$. $\square$

## Remarks on the Language $\mathcal{L} = \{*\}$ (Used in *LIPIcs* 119 Prop. 11 / `arXiv:1804.11066v2` Prop. 4.4)

1. **Literal $\mathbf{LI}$-based $|\forall X.\,\phi|^\flat$ / $|\forall X.\,\phi|_0$ on $\mathcal{L} = \{*\}$:** Even over Terui's exact language $\mathcal{L} = \{*\}$ (one constant, no predicates) and formula $\phi(X) := (X(*) \to \bot) \lor X(*)$, taking the two-element Boolean algebra $\mathbf{B} = \{0, 1\}$ gives $V(\forall X.\,\phi(X)) = 1$. For any $\Delta \in |\forall X.\,\phi|_0^{\mathbf{LI}}$ (i.e., $\mathbf{LI} \vdash_{\mathrm{cf}} \Delta \Rightarrow (Y(*) \to \bot) \lor Y(*)$ with $Y \notin \mathrm{FV}(\Delta)$), Craig interpolation for $\mathbf{LI}$ forces $\mathbf{LI} \vdash \Delta \Rightarrow \bot$ (since $\mathbf{LI} \not\vdash (Y(*) \to \bot) \lor Y(*)$), hence $V(\Delta) = 0$. Thus $(\Omega^\flat)$ / $(\Omega_0\text{ left})$ fails on $\mathcal{L} = \{*\}$ in $\mathbf{B} = \{0, 1\}$ as well!
2. **Classical $\mathbf{LK}$-based $|\forall X.\,\phi|_0^{\mathbf{LK}}$ on $\mathcal{L} = \{*\}$ (no predicates):** Conversely, if $\mathcal{L} = \{*\}$ has no predicate symbols at all and $\mathbf{B}$ is any complete Boolean algebra, then for any $\forall X.\,\phi(X) \in \mathrm{FMP}_0$, either $\mathbf{LK} \vdash \phi(Y)$ (in which case $\emptyset \in |\forall X.\,\phi|_0^{\mathbf{LK}}$ — as well as $\{\top\}$ — has value $1$, yielding soundness for every RHS $y \in \mathbf{B}$, including the trivial algebra $0 = 1$), or $\mathbf{LK} \not\vdash \phi(Y)$ (in which case there is a classical countermodel $(\mathcal{M}_0, Y_0)$ of cardinality $\le \aleph_0$, and pulling $Y_0$ back along a surjection $\sigma : \mathrm{Tm} \twoheadrightarrow M_0$ matching both $* \mapsto *^{\mathcal{M}_0}$ and the countermodel assignment on any finitely many free first-order variables $\mathrm{Fv}(\phi)$ — possible since $\mathrm{Tm}$ is countably infinite and all elements of $\{*\} \cup \mathrm{Fv}(\phi)$ are distinct terms — produces $F_0 \in \{0, 1\}^{\mathrm{Tm}} \subseteq \mathbf{B}^{\mathrm{Tm}}$ with $V[F_0/X](\phi(X)) = 0$, hence $V(\forall X.\,\phi) = 0$). Thus $(\Omega^\flat)$ / $(\Omega_0\text{ left})$ **is** classically sound on pure $\mathcal{L} = \{*\}$, and at least one predicate symbol is needed to refute classical $(\Omega_0\text{ left})$ (the same surjection-pullback argument extends to any predicate-free language via the free term algebra $\mathrm{Tm}(\mathcal{L})$), while a single binary predicate $<$ already suffices.

## Scope and Non-Claims

- **Settled:** Refutes soundness of $(\Omega^\flat)$ (*LIPIcs* 119, Sec. 4.1 p. 37:7) / $(\Omega_0\text{ left})$ (`arXiv:1804.11066v2`, Sec. 3.2 p. 13) in full two-element Boolean-valued term structures over $\mathcal{L} = \{<\}$ for all three index systems $\mathbf{LI}$, $\mathbf{LK}$, and $\mathbf{LK}_\omega$, and refutes the literal $\mathbf{LI}$-indexed rule over $\mathcal{L} = \{*\}$ in $\mathbf{B} = \{0, 1\}$.
- **Not claimed:** Classical $\mathbf{LK}$-based $(\Omega^\flat)$ / $(\Omega_0\text{ left})$ **is** sound on predicate-free languages such as $\mathcal{L} = \{*\}$; at least one predicate symbol is needed to refute it classically, and a single binary predicate $<$ already suffices (we do not claim a binary predicate is necessary over signatures with function symbols). The exact script [verify.py](verify.py) checks finite models and bounded-round Ehrenfeucht–Fraïssé game trees; it does not formalize the infinitary proof in Lean 4, and this is an internally audited result, not external peer review.
