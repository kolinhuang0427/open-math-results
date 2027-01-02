# Counterexample: `(S)` and `(Dis)` Are Undefinable in Reflexive Halpern–Shoham Logic

**Answer: NO for both `(S)` and `(Dis)`.** Under reflexive Halpern–Shoham (HS) semantics (all 12 Allen relations, and even when augmented with the universal modality $[U]$), **neither** `(S)` (strictness) **nor** `(Dis)` (discreteness) is modally definable over the class of all reflexive HS frames. Consequently, neither is definable in any fragment of HS (including all Horn, Krom, and core fragments) either.

- **Theorem 1** gives an explicit surjective p-morphism $f_1 : I^-(\mathbb{Z} \times_{\mathrm{lex}} \mathbb{Q}) \twoheadrightarrow I^+(\mathbb{Z})$ refuting **`(S)`** (even if frames are required to be endpoint-free linear orders with infinitely ascending and descending chains).
- **Theorem 2** proves a general monotone-surjection lemma for non-strict reflexive interval frames $I^+$, yielding $f_2 : I^+(\mathbb{Z} + \mathbb{Z}) \twoheadrightarrow I^+(\mathbb{Z} + \mathbb{N})$ refuting **`(Dis)`** (even relativized to `(≤, Non-S)` and endpoint-free linear orders containing infinitely ascending and descending chains).
- **Prior art for `(Den)` (not claimed as new here):** Przemysław Andrzej Wałęga's June 2020 PhD thesis (*Sub-Propositional Fragments of Halpern-Shoham Logic: Between Expressiveness and Complexity*, University of Warsaw, **Theorem 3.13** & **Corollary 3.14**, pp. `57–58`) already proved that `(Den)` is not `HS`-definable with respect to reflexive frames nor with respect to `(≤, Non-S)` (via $\langle x, y \rangle \mapsto \langle \lceil x \rceil, \lceil y \rceil \rangle : I^+(\mathbb{Q}) \twoheadrightarrow I^+(\mathbb{Z})$), while keeping **`(S)` and `(Dis)` explicitly open (`?`)** in **Table 3.5** (p. `87`) and **Chapter 5, Open Problem 1** (p. `178`, asking about `(Dis)` even in `HS^i`).

*(Scope caveat: because $f_1$ leaves `(≤, S)` and $f_2$ acts inside `(≤, Non-S)`, definability of `(Dis)` — and `(Den)`, noted on thesis p. `58` — when the ambient class of frames is restricted strictly to `(≤, S)` is **not** claimed here, nor is undefinability of `(Dis)` in `HS^i` with nominals.)*

---

## 1. Exact Definitions from *TIME 2017* (pp. `22:4`, `22:6`)

A *temporal frame* is a linear order $\mathbb{D} = (D, \le)$ (reflexive, antisymmetric, transitive, total), with strict part $x < y \iff (x \le y \land x \neq y)$. Following VoR p. `22:3` (§2), the ambient class restricts to orderings containing *"an infinitely ascending and descending chains"*; every temporal frame used in Theorems 1 and 2 ($\mathbb{Z} \times_{\mathrm{lex}} \mathbb{Q}$, $\mathbb{Z}$, $\mathbb{Z} + \mathbb{Z}$, $\mathbb{Z} + \mathbb{N}$, and $\mathbb{Q}$) satisfies this condition and has no endpoints. An *HS-frame* pairs $\mathbb{D}$ with an interval set $I(\mathbb{D})$:
- **`(S)` (Strict):** $I^-(\mathbb{D}) := \{[x, y] \mid x, y \in D \text{ and } x < y\}$.
- **`(Non-S)` (Non-strict):** $I^+(\mathbb{D}) := \{[x, y] \mid x, y \in D \text{ and } x \le y\}$.
- **`(Dis)` (Discrete):** every $x \in D$ has an immediate $<$-successor and an immediate $<$-predecessor.
- **`(Den)` (Dense):** for all $x, y \in D$ with $x < y$, there exists $z \in D$ with $x < z < y$.

Under **reflexive (`≤`) semantics** (p. `22:4`, replacing every `<` with `≤`), for all $[x, y], [x', y'] \in I(\mathbb{D})$ the 12 binary Allen relations $\mathrm{rel}_R$ (plus the total universal relation $\mathrm{rel}_U = I(\mathbb{D}) \times I(\mathbb{D})$ for $[U]$) are:

| Relation $R$ | Condition for $[x, y] \,\mathrm{rel}_R\, [x', y']$ | Relation $R$ | Condition for $[x, y] \,\mathrm{rel}_R\, [x', y']$ |
| --- | --- | --- | --- |
| $L$ | $y \le x'$ | $\overline{L}$ | $y' \le x$ |
| $A$ | $y = x'$ (and $x' \le y'$) | $\overline{A}$ | $y' = x$ (and $x' \le y'$) |
| $O$ | $x \le x' \le y \le y'$ | $\overline{O}$ | $x' \le x \le y' \le y$ |
| $B$ | $x = x'$ and $y' \le y$ | $\overline{B}$ | $x = x'$ and $y \le y'$ |
| $D$ | $x \le x'$ and $y' \le y$ | $\overline{D}$ | $x' \le x$ and $y \le y'$ |
| $E$ | $x \le x'$ and $y = y'$ | $\overline{E}$ | $x' \le x$ and $y = y'$ |

*(All 12 relation clauses match the high-resolution compiled VoR PDF p. `22:4` and its accompanying diagram — in particular $\mathrm{rel}_E$ is $x \le x', y = y'$ and $\mathrm{rel}_{\overline{E}}$ is $x' \le x, y = y'$.)*

Notice that the modal language of HS (extended with $[U]$, p. `22:6`) evaluates formulas over Kripke models $\mathcal{M} = (\mathbb{D}, V)$ with world set $I(\mathbb{D})$ and accessibility relations $\{\mathrm{rel}_R \mid R \in \mathcal{R}\}$, where $\mathcal{R} = \{L, \overline{L}, A, \overline{A}, O, \overline{O}, B, \overline{B}, D, \overline{D}, E, \overline{E}, U\}$. Frame validity $\mathcal{F} \models \varphi$ means $\mathcal{M}, I \models \varphi$ for every valuation $V : \mathrm{PROP} \to \mathcal{P}(I(\mathbb{D}))$ and every $I \in I(\mathbb{D})$. A formula $\varphi$ *defines* `Sem` (p. `22:6`) iff for every reflexive HS-frame $\mathcal{F} = (\mathbb{D}, I(\mathbb{D}))$, $\mathcal{F} \models \varphi \iff \mathcal{F}$ satisfies `Sem`.

---

## 2. General Lemma: Surjective p-Morphisms Preserve Frame Validity

**Lemma 1.** Let $\mathcal{F}_1 = (W_1, \{R_i^1\}_{i \in \mathcal{R}})$ and $\mathcal{F}_2 = (W_2, \{R_i^2\}_{i \in \mathcal{R}})$ be multimodal Kripke frames, and let $f : W_1 \to W_2$ be a *surjective p-morphism* (bounded morphism):
1. *(Surjectivity)* For every $w_2 \in W_2$, there exists $w_1 \in W_1$ with $f(w_1) = w_2$.
2. *(Forth)* For every $i \in \mathcal{R}$ and all $w, w' \in W_1$, $w \,R_i^1\, w' \implies f(w) \,R_i^2\, f(w')$.
3. *(Back)* For every $i \in \mathcal{R}$, every $w \in W_1$, and every $v' \in W_2$, $f(w) \,R_i^2\, v' \implies \exists w' \in W_1$ such that $f(w') = v'$ and $w \,R_i^1\, w'$.

Then for every formula $\varphi$ in the multimodal language over $\mathcal{R}$ (with arbitrary Boolean connectives, $\langle R_i \rangle$, and $[R_i]$, including $[U]$), $\mathcal{F}_1 \models \varphi \implies \mathcal{F}_2 \models \varphi$.

*Proof.* Let $V_2 : \mathrm{PROP} \to \mathcal{P}(W_2)$ be any valuation on $\mathcal{F}_2$, and define the pulled-back valuation $V_1(p) := f^{-1}(V_2(p))$ on $\mathcal{F}_1$. Write $\mathcal{M}_k = (\mathcal{F}_k, V_k)$. By structural induction on $\varphi$, for every $w \in W_1$:
$$\mathcal{M}_1, w \models \varphi \iff \mathcal{M}_2, f(w) \models \varphi.$$
- *Propositional variables, $\top, \bot$, Booleans:* immediate from $w \in f^{-1}(V_2(p)) \iff f(w) \in V_2(p)$ and the inductive hypothesis.
- *Diamond $\langle R_i \rangle \psi$:* if $\mathcal{M}_1, w \models \langle R_i \rangle \psi$, choose $w'$ with $w \,R_i^1\, w'$ and $\mathcal{M}_1, w' \models \psi$; by Forth and IH, $f(w) \,R_i^2\, f(w')$ and $\mathcal{M}_2, f(w') \models \psi$. Conversely, if $\mathcal{M}_2, f(w) \models \langle R_i \rangle \psi$, choose $v'$ with $f(w) \,R_i^2\, v'$ and $\mathcal{M}_2, v' \models \psi$; by Back, choose $w'$ with $f(w') = v'$ and $w \,R_i^1\, w'$, and IH yields $\mathcal{M}_1, w' \models \psi$. (Boxes $[R_i]\psi \equiv \neg\langle R_i \rangle \neg\psi$ follow immediately.)

Now assume $\mathcal{F}_1 \models \varphi$. Given any valuation $V_2$ and any $v \in W_2$, by Surjectivity pick $w \in W_1$ with $f(w) = v$. Since $\mathcal{F}_1 \models \varphi$, we have $\mathcal{M}_1, w \models \varphi$, hence $\mathcal{M}_2, v \models \varphi$. Thus $\mathcal{F}_2 \models \varphi$. $\square$

*(Remark: for the total relation $U$, Forth is vacuous and Back reduces immediately to Surjectivity, so every surjective p-morphism for the 12 Allen relations automatically satisfies Forth and Back for $U$ as well.)*

---

## 3. Theorem 1: `(S)` Is Not Definable in Reflexive HS

**Theorem 1.** Under reflexive HS semantics (with all 12 Allen relations and $[U]$), `(S)` is not definable — even when restricted to endpoint-free linear orders containing infinitely ascending and descending chains.

*Proof.* Let $\mathbb{D}_1 = (\mathbb{Z} \times \mathbb{Q}, \le_{\mathrm{lex}})$, where $(m, q) \le_{\mathrm{lex}} (n, r)$ iff either $m < n$, or ($m = n$ and $q \le r$). Let $\mathbb{D}_2 = (\mathbb{Z}, \le)$ with the usual order. Clearly both are endpoint-free linear orders containing infinitely ascending and descending chains.
- $\mathcal{F}_1 := (\mathbb{D}_1, I^-(\mathbb{D}_1))$ satisfies **`(S)`** by definition (and is also dense, as noted in the remark below).
- $\mathcal{F}_2 := (\mathbb{D}_2, I^+(\mathbb{D}_2))$ violates **`(S)`** (since $[0, 0] \in I^+(\mathbb{D}_2)$).

Define $f_1 : I^-(\mathbb{D}_1) \to I^+(\mathbb{D}_2)$ by
$$f_1([(m, q), (n, r)]) := [m, n].$$

1. **Well-definedness.** If $(m, q) <_{\mathrm{lex}} (n, r)$, then $m \le n$, so $[m, n] \in I^+(\mathbb{D}_2)$.
2. **Surjectivity.** Given $[m, n] \in I^+(\mathbb{D}_2)$ ($m \le n$): if $m = n$, then $[(m, 0), (m, 1)] \in I^-(\mathbb{D}_1)$ maps to $[m, m]$; if $m < n$, then $[(m, 0), (n, 0)] \in I^-(\mathbb{D}_1)$ maps to $[m, n]$.
3. **Forth.** For any $a = (m, q)$ and $b = (n, r)$ in $\mathbb{D}_1$, we have $a \le_{\mathrm{lex}} b \implies m \le n$ and $a = b \implies m = n$. Since every reflexive relation $\mathrm{rel}_R$ ($R \in \mathcal{R} \setminus \{U\}$) is defined by a positive conjunction of endpoint inequalities `$\le$` and equalities `$=$`, we obtain $[(m, q), (n, r)] \,\mathrm{rel}_R\, [(m', q'), (n', r')] \implies [m, n] \,\mathrm{rel}_R\, [m', n']$. For $U$, Forth is trivial.
4. **Back.** Fix any $a = (m, q) <_{\mathrm{lex}} b = (n, r)$ in $\mathbb{D}_1$ (so $m \le n$, and if $m = n$ then $q < r$), any $[m', n'] \in I^+(\mathbb{D}_2)$ ($m' \le n'$), and any $R \in \mathcal{R}$ such that $[m, n] \,\mathrm{rel}_R\, [m', n']$. We exhibit $a' = (m', q')$ and $b' = (n', r')$ in $\mathbb{D}_1$ with $a' <_{\mathrm{lex}} b'$ (so $[a', b'] \in I^-(\mathbb{D}_1)$), $f_1([a', b']) = [m', n']$, and $[a, b] \,\mathrm{rel}_R\, [a', b']$:

   - **$R = U$:** By Surjectivity, pick $[a', b']$ with $f_1([a', b']) = [m', n']$.
   - **$R = A$** ($m' = n \le n'$): set $a' := b = (n, r)$, and set $b' := (n, r + 1)$ if $n' = n$, else $b' := (n', 0)$ (so $n < n'$). Then $a' <_{\mathrm{lex}} b'$ and $b = a'$.
   - **$R = \overline{A}$** ($m' \le n' = m$): set $b' := a = (m, q)$, and set $a' := (m, q - 1)$ if $m' = m$, else $a' := (m', 0)$ (so $m' < m$). Then $a' <_{\mathrm{lex}} b'$ and $b' = a$.
   - **$R = L$** ($n \le m' \le n'$):
     - if $m' = n = n'$: $(a', b') := (b, (n, r + 1))$;
     - if $m' = n < n'$: $(a', b') := (b, (n', 0))$;
     - if $n < m' = n'$: $(a', b') := ((m', 0), (m', 1))$;
     - if $n < m' < n'$: $(a', b') := ((m', 0), (n', 0))$.
     In all 4 cases, $b \le_{\mathrm{lex}} a' <_{\mathrm{lex}} b'$.
   - **$R = \overline{L}$** ($m' \le n' \le m$):
     - if $m' = n' = m$: $(a', b') := ((m, q - 1), a)$;
     - if $m' < n' = m$: $(a', b') := ((m', 0), a)$;
     - if $m' = n' < m$: $(a', b') := ((m', 0), (m', 1))$;
     - if $m' < n' < m$: $(a', b') := ((m', 0), (n', 0))$.
     In all 4 cases, $a' <_{\mathrm{lex}} b' \le_{\mathrm{lex}} a$.
   - **$R = B$** ($m' = m$, $m \le n' \le n$): set $a' := a$, and set:
     - $b' := b$ if $n' = n$ (here $a <_{\mathrm{lex}} b$ gives $a' <_{\mathrm{lex}} b' = b$);
     - $b' := (m, q + 1)$ if $n' = m < n$ (then $(m, q) <_{\mathrm{lex}} (m, q + 1) <_{\mathrm{lex}} (n, r)$);
     - $b' := (n', 0)$ if $m < n' < n$ (then $(m, q) <_{\mathrm{lex}} (n', 0) <_{\mathrm{lex}} (n, r)$).
     In all 3 cases, $a' = a$ and $a' <_{\mathrm{lex}} b' \le_{\mathrm{lex}} b$.
   - **$R = \overline{B}$** ($m' = m$, $n \le n'$): set $a' := a$, and set $b' := b$ if $n' = n$, else $b' := (n', 0)$ ($n < n'$). Then $a' = a$ and $a' <_{\mathrm{lex}} b \le_{\mathrm{lex}} b'$.
   - **$R = E$** ($m \le m' \le n$, $n' = n$): set $b' := b$, and set:
     - $a' := a$ if $m' = m$ (here $a <_{\mathrm{lex}} b$ gives $a = a' <_{\mathrm{lex}} b'$);
     - $a' := (n, r - 1)$ if $m < m' = n$ (then $(m, q) <_{\mathrm{lex}} (n, r - 1) <_{\mathrm{lex}} (n, r)$);
     - $a' := (m', 0)$ if $m < m' < n$ (then $(m, q) <_{\mathrm{lex}} (m', 0) <_{\mathrm{lex}} (n, r)$).
     In all 3 cases, $a \le_{\mathrm{lex}} a' <_{\mathrm{lex}} b' = b$.
   - **$R = \overline{E}$** ($m' \le m$, $n' = n$): set $b' := b$, and set $a' := a$ if $m' = m$, else $a' := (m', 0)$ ($m' < m$). Then $a' \le_{\mathrm{lex}} a <_{\mathrm{lex}} b = b'$.
   - **$R = D$** ($m \le m' \le n' \le n$):
     - if $m' < n'$: set $a' := a$ if $m' = m$ else $(m', 0)$, and $b' := b$ if $n' = n$ else $(n', 0)$ (since $m' < n'$, $a' <_{\mathrm{lex}} b'$; and $a \le_{\mathrm{lex}} a'$ because $m' = m \implies a' = a$ and $m' > m \implies (m, q) <_{\mathrm{lex}} (m', 0)$; symmetrically $b' \le_{\mathrm{lex}} b$);
     - if $m' = n'$ and $m = n$: $(a', b') := (a, b)$ ($a <_{\mathrm{lex}} b$);
     - if $m' = n' = m < n$: $(a', b') := (a, (m, q + 1))$ ($a <_{\mathrm{lex}} (m, q + 1) <_{\mathrm{lex}} b$);
     - if $m < m' = n' = n$: $(a', b') := ((n, r - 1), b)$ ($a <_{\mathrm{lex}} (n, r - 1) <_{\mathrm{lex}} b$);
     - if $m < m' = n' < n$: $(a', b') := ((m', 0), (m', 1))$ ($a <_{\mathrm{lex}} (m', 0) <_{\mathrm{lex}} (m', 1) <_{\mathrm{lex}} b$).
   - **$R = \overline{D}$** ($m' \le m \le n \le n'$): set $a' := a$ if $m' = m$ else $(m', 0)$, and $b' := b$ if $n' = n$ else $(n', 0)$. Then $a' \le_{\mathrm{lex}} a <_{\mathrm{lex}} b \le_{\mathrm{lex}} b'$.
   - **$R = O$** ($m \le m' \le n \le n'$):
     - if $m' = n'$ (forcing $m' = n = n'$): if $m = n$, take $(a', b') := (a, b)$; if $m < n$, take $(a', b') := ((n, r - 1), b)$ (since $(m, q) <_{\mathrm{lex}} (n, r - 1) <_{\mathrm{lex}} (n, r) \le_{\mathrm{lex}} (n, r)$);
     - if $m' < n'$: set $a' := a$ if $m' = m$, else $b$ if $m' = n$ (so $m < n$), else $(m', 0)$ ($m < m' < n$); set $b' := b$ if $n' = n$, else $(n', 0)$ ($n < n'$). Then $a \le_{\mathrm{lex}} a' \le_{\mathrm{lex}} b \le_{\mathrm{lex}} b'$, and $m' < n'$ guarantees $a' <_{\mathrm{lex}} b'$.
   - **$R = \overline{O}$** ($m' \le m \le n' \le n$):
     - if $m' = n'$ (forcing $m' = m = n'$): if $m = n$, take $(a', b') := (a, b)$; if $m < n$, take $(a', b') := (a, (m, q + 1))$ (since $(m, q) \le_{\mathrm{lex}} (m, q) <_{\mathrm{lex}} (m, q + 1) <_{\mathrm{lex}} (n, r)$);
     - if $m' < n'$: set $a' := a$ if $m' = m$, else $(m', 0)$ ($m' < m$); set $b' := b$ if $n' = n$, else $a$ if $n' = m$ (so $m < n$), else $(n', 0)$ ($m < n' < n$). Then $a' \le_{\mathrm{lex}} a \le_{\mathrm{lex}} b' \le_{\mathrm{lex}} b$, and $m' < n'$ guarantees $a' <_{\mathrm{lex}} b'$.

By Lemma 1, for every HS formula $\varphi$ (even with $[U]$), $\mathcal{F}_1 \models \varphi \implies \mathcal{F}_2 \models \varphi$. If $\varphi$ defined `(S)`, then $\mathcal{F}_1 \models \varphi$ would force $\mathcal{F}_2 \models \varphi$, contradicting that $\mathcal{F}_2$ violates `(S)`. $\square$

*(Remark: $\mathbb{D}_1 = \mathbb{Z} \times_{\mathrm{lex}} \mathbb{Q}$ is also dense while $\mathbb{Z}$ is not, so $f_1$ simultaneously witnesses undefinability of `(Den)` over reflexive frames; that result is **not** claimed as new here, having already been proved in Wałęga's June 2020 PhD thesis, Theorem 3.13, pp. `57–58`, using the simpler map $I^+(\mathbb{Q}) \twoheadrightarrow I^+(\mathbb{Z})$.)*

*(Consistency check with Theorem 3 of TIME 2017: Wałęga's formula $\varphi_{\le, \mathrm{Non\text{-}S}} := [E]p \to \langle A \rangle p$ is valid on the codomain $\mathcal{F}_2 = I^+(\mathbb{Z})$ and invalid on the domain $\mathcal{F}_1 = I^-(\mathbb{Z} \times_{\mathrm{lex}} \mathbb{Q})$. Because Lemma 1 transports validity strictly **forward** from domain to codomain, Theorem 3 is completely consistent with Theorem 1.)*

---

## 4. Theorem 2: `(Dis)` Is Undefinable in Reflexive HS (Even Within `(≤, Non-S)`)

We first prove a clean general lemma for non-strict reflexive interval frames $I^+$.

**Lemma 2 (Monotone-Surjection Lemma for $I^+$).** Let $g : \mathbb{D}_1 \twoheadrightarrow \mathbb{D}_2$ be any surjective monotone map between linear orders ($x \le_1 y \implies g(x) \le_2 g(y)$). Then $f : I^+(\mathbb{D}_1) \to I^+(\mathbb{D}_2)$ defined by $f([x, y]) := [g(x), g(y)]$ is a surjective p-morphism for all 12 reflexive Allen relations and $[U]$.

*Proof.* Note first that since $\mathbb{D}_1, \mathbb{D}_2$ are linear orders and $g$ is monotone, $g(u) <_2 g(v) \implies u <_1 v$ (contrapositive of $v \le_1 u \implies g(v) \le_2 g(u)$). Choose one representative $c_k \in g^{-1}(k)$ for each $k \in D_2$ (non-empty by surjectivity).
- **Well-definedness & Surjectivity:** $x \le_1 y \implies g(x) \le_2 g(y)$. For $[m, n] \in I^+(\mathbb{D}_2)$ ($m \le_2 n$), if $m = n$ then $f([c_m, c_m]) = [m, m]$; if $m <_2 n$ then $c_m <_1 c_n$ and $f([c_m, c_n]) = [m, n]$.
- **Forth:** $g$ preserves `$\le$` and `$=$`, so all 12 reflexive relations (and $U$) are preserved.
- **Back:** Fix $[x, y] \in I^+(\mathbb{D}_1)$ with $m := g(x) \le_2 n := g(y)$, any $[m', n'] \in I^+(\mathbb{D}_2)$ ($m' \le_2 n'$), and any $R \in \mathcal{R}$ with $[m, n] \,\mathrm{rel}_R\, [m', n']$. Define the helper endpoints (for $k \in D_2$):
  $$\mathrm{lo}(k) := \begin{cases} x & \text{if } k = m, \\ y & \text{if } k \neq m \text{ and } k = n, \\ c_k & \text{otherwise}, \end{cases} \qquad \mathrm{hi}(k) := \begin{cases} y & \text{if } k = n, \\ x & \text{if } k \neq n \text{ and } k = m, \\ c_k & \text{otherwise}. \end{cases}$$
  Notice $g(\mathrm{lo}(k)) = g(\mathrm{hi}(k)) = k$, and $\mathrm{lo}(m') \le_1 \mathrm{hi}(n')$ holds for all $m' \le_2 n'$: if $m' <_2 n'$ then $\mathrm{lo}(m') <_1 \mathrm{hi}(n')$; if $m' = n'$ and $m' = m = n$, then $\mathrm{lo}(m) = x \le_1 y = \mathrm{hi}(n)$; if $m' = n' = m <_2 n$, $\mathrm{lo}(m) = x = \mathrm{hi}(m)$; if $m' = n' = n >_2 m$, $\mathrm{lo}(n) = y = \mathrm{hi}(n)$; otherwise $\mathrm{lo}(m') = c_{m'} = \mathrm{hi}(m')$.
  We now give explicit $[a', b'] \in I^+(\mathbb{D}_1)$ with $f([a', b']) = [m', n']$ and $[x, y] \,\mathrm{rel}_R\, [a', b']$:
  - **$R = U$:** by Surjectivity.
  - **$R = A$** ($m' = n \le_2 n'$): $a' := y$, $b' := \mathrm{hi}(n')$. Check: $y = a' \le_1 b'$ (if $n' = n$ then $b' = y$; if $n' >_2 n$ then $g(b') = n' >_2 n = g(y) \implies y <_1 b'$).
  - **$R = \overline{A}$** ($m' \le_2 n' = m$): $a' := \mathrm{lo}(m')$, $b' := x$. Check: $a' \le_1 b' = x$.
  - **$R = L$** ($n \le_2 m' \le_2 n'$): $a' := y$ if $m' = n$ else $c_{m'}$; $b' := y$ if $n' = n$ else $c_{n'}$. Check: $y \le_1 a' \le_1 b'$ (strictness follows from $g(y) \le_2 g(a') \le_2 g(b')$ whenever indices strictly increase, and equality when indices coincide).
  - **$R = \overline{L}$** ($m' \le_2 n' \le_2 m$): $a' := x$ if $m' = m$ else $c_{m'}$; $b' := x$ if $n' = m$ else $c_{n'}$. Check: $a' \le_1 b' \le_1 x$.
  - **$R \in \{B, \overline{B}, E, \overline{E}, D, \overline{D}, O, \overline{O}\}$:** take $a' := \mathrm{lo}(m')$, $b' := \mathrm{hi}(n')$. Checking each condition directly:
    - For $B$ ($m' = m, n' \le_2 n$): $a' = \mathrm{lo}(m) = x$; $b' = \mathrm{hi}(n')$ satisfies $b' = y$ if $n' = n$, $x$ if $n' = m <_2 n$, or $c_{n'}$ if $m <_2 n' <_2 n$ — in all cases $a' = x$ and $b' \le_1 y$.
    - For $\overline{B}$ ($m' = m, n \le_2 n'$): $a' = \mathrm{lo}(m) = x$; $b' = \mathrm{hi}(n')$ satisfies $b' = y$ if $n' = n$, or $c_{n'}$ if $n' >_2 n$ — in all cases $a' = x$ and $y \le_1 b'$.
    - For $E$ ($m \le_2 m', n' = n$): $b' = \mathrm{hi}(n) = y$; $a' = \mathrm{lo}(m')$ satisfies $a' = x$ if $m' = m$, $y$ if $m <_2 m' = n$, or $c_{m'}$ if $m <_2 m' <_2 n$ — in all cases $x \le_1 a'$ and $b' = y$.
    - For $\overline{E}$ ($m' \le_2 m, n' = n$): $b' = \mathrm{hi}(n) = y$; $a' = \mathrm{lo}(m')$ satisfies $a' = x$ if $m' = m$, or $c_{m'}$ if $m' <_2 m$ — in all cases $a' \le_1 x$ and $b' = y$.
    - For $D$ ($m \le_2 m' \le_2 n' \le_2 n$): $x \le_1 \mathrm{lo}(m') \le_1 \mathrm{hi}(n') \le_1 y$ in every case (since $m' \ge_2 m \implies \mathrm{lo}(m') \ge_1 x$, and $n' \le_2 n \implies \mathrm{hi}(n') \le_1 y$).
    - For $\overline{D}$ ($m' \le_2 m \le_2 n \le_2 n'$): $\mathrm{lo}(m') \le_1 x \le_1 y \le_1 \mathrm{hi}(n')$ in every case.
    - For $O$ ($m \le_2 m' \le_2 n \le_2 n'$): $x \le_1 \mathrm{lo}(m')$ (since $m \le_2 m'$), $\mathrm{lo}(m') \le_1 y$ (since $m' = n \implies \mathrm{lo}(n) \in \{x, y\} \le_1 y$, and $m' <_2 n \implies g(\mathrm{lo}(m')) <_2 g(y)$), and $y \le_1 \mathrm{hi}(n')$ (since $n' = n \implies \mathrm{hi}(n) = y$, and $n' >_2 n \implies g(\mathrm{hi}(n')) >_2 g(y)$).
    - For $\overline{O}$ ($m' \le_2 m \le_2 n' \le_2 n$): $\mathrm{lo}(m') \le_1 x$ (since $m' \le_2 m$), $x \le_1 \mathrm{hi}(n')$ (since $n' = m \implies \mathrm{hi}(m) \in \{x, y\} \ge_1 x$, and $n' >_2 m \implies g(\mathrm{hi}(n')) >_2 g(x)$), and $\mathrm{hi}(n') \le_1 y$ (since $n' \le_2 n$).

Thus $f$ is a surjective p-morphism for all 12 reflexive Allen relations and $U$. $\square$

*(Note: in $O$, when $m' = m = n = n'$, $\mathrm{lo}(m) = x \le_1 y = \mathrm{hi}(n)$, which satisfies $x \le_1 x \le_1 y \le_1 y$; when $m' = n' = n >_2 m$, $\mathrm{lo}(n) = y = \mathrm{hi}(n)$, satisfying $x \le_1 y \le_1 y \le_1 y$. Every coincidence works uniformly. Moreover, $g_2$ in Theorem 2 (and $g_3$ in the remark below) admits an explicit canonical section $c_k$, so Theorem 2 does not require the Axiom of Choice.)*

**Theorem 2.** Under reflexive HS semantics (with all 12 Allen relations and $[U]$), restricted to endpoint-free linear orders containing infinitely ascending and descending chains, **`(Dis)` is not definable** — even relativized to `(≤, Non-S)`.

*Proof.* Write $\mathbb{N} := \{0, 1, 2, \dots\}$, $\mathbb{Z} + \mathbb{Z} := (\{0, 1\} \times \mathbb{Z}, \le_{\mathrm{lex}})$, and $\mathbb{Z} + \mathbb{N} := ((\{0\} \times \mathbb{Z}) \cup (\{1\} \times \mathbb{N}), \le_{\mathrm{lex}})$ (so every $(0, x)$ lies strictly below every $(1, y)$). Both orders have **no endpoints** and contain **both infinitely ascending and infinitely descending chains** (descending $\cdots < (0, -2) < (0, -1) < (0, 0)$ and ascending $(1, 0) < (1, 1) < (1, 2) < \cdots$). Moreover, $\mathbb{Z} + \mathbb{Z}$ satisfies **`(Dis)`** (every $(i, x)$ has immediate $<$-predecessor $(i, x - 1)$ and immediate $<$-successor $(i, x + 1)$), whereas $\mathbb{Z} + \mathbb{N}$ violates **`(Dis)`** at $(1, 0)$ because $\{(0, x) : x \in \mathbb{Z}\}$ has no maximum (for every $(0, x) < (1, 0)$ we have $(0, x) < (0, x + 1) < (1, 0)$). Define $g_2 : \mathbb{Z} + \mathbb{Z} \twoheadrightarrow \mathbb{Z} + \mathbb{N}$ by
$$g_2(0, x) := (0, x), \qquad g_2(1, x) := (1, \max(0, x)).$$
Clearly $g_2$ is monotone and surjective (with explicit section $c_{(i, k)} := (i, k)$). By Lemma 2, $f_2 : I^+(\mathbb{Z} + \mathbb{Z}) \twoheadrightarrow I^+(\mathbb{Z} + \mathbb{N})$ is a surjective p-morphism. By Lemma 1, no HS formula (even with $[U]$) can be valid on $I^+(\mathbb{Z} + \mathbb{Z})$ and invalid on $I^+(\mathbb{Z} + \mathbb{N})$. $\square$

*(Remark recovering Wałęga 2020, Theorem 3.13 & Corollary 3.14 — prior art, not claimed as new: applying Lemma 2 to $g_3 : (\mathbb{Q}, \le) \twoheadrightarrow (\mathbb{Z}, \le)$, $g_3(q) := \lfloor q \rfloor$, with explicit section $c_k := k$, gives a surjective p-morphism $f_3 : I^+(\mathbb{Q}) \twoheadrightarrow I^+(\mathbb{Z})$ from a dense non-strict frame to a discrete non-strict frame, recovering Wałęga's June 2020 PhD thesis result — Theorem 3.13 & Corollary 3.14, pp. `57–58`, which used $\lceil \cdot \rceil$ instead of $\lfloor \cdot \rfloor$. Likewise, the constant map $f_0 : I^-(\mathbb{Z}) \twoheadrightarrow I^+(\{0\})$ is a surjective p-morphism from a strict discrete frame to a non-strict frame, though its codomain $\{0\}$ lies outside the p. `22:3` ambient class because it has neither an infinitely ascending nor an infinitely descending chain; $f_1$ and $f_2$ satisfy the full p. `22:3` class.)*

---

## 5. Computational Verification Summary

[`verify.py`](verify.py) independently checks every finite component using pure integer arithmetic (`ast`, `signal`, `sys` only; `signal.alarm(30)`):
- Finite-window verification of the exact closed-form witness formulas of Theorem 1 for $f_1 : I^-(\{-2..2\} \times_{\mathrm{lex}} \{-1..2\}) \twoheadrightarrow I^+(\{-2..2\})$ (interior domain $q, r \in \{0, 1\}$ with boundary margin for $q \pm 1, r \pm 1$): Forth and Back verified for all 12 reflexive relations and $U$ with zero failures.
- Exhaustive verification of the exact closed-form witness formulas of Lemma 2 across **all** monotone surjections $g : \{0..a-1\} \twoheadrightarrow \{0..b-1\}$ for $1 \le b \le a \le 6$ (checking Forth and Back for all 12 reflexive relations and $U$).
- Concrete checks of $f_2$ (finite proxy $(\{0\} \times \{-2..2\}) \cup (\{1\} \times \{-2..2\}) \twoheadrightarrow (\{0\} \times \{-2..2\}) \cup (\{1\} \times \{0..2\})$ of $\mathbb{Z} + \mathbb{Z} \twoheadrightarrow \mathbb{Z} + \mathbb{N}$), $f_3$ (`floor`, $\{-2..2\} \times_{\mathrm{lex}} \{0, 1\} \twoheadrightarrow \{-2..2\}$), and $f_0 : I^-(\mathbb{Z}) \twoheadrightarrow I^+(\{0\})$.
- Frame-validity check of Wałęga's Theorem 3 formula $[E]p \to \langle A \rangle p$ (valid on $I^+(\{0, 1, 2\})$, falsified on $I^-(\{0, 1, 2\})$ at $[0, 1]$ by $V(p) = \{[z, 1] : z \ge 0\}$).
- Negative controls: (i) a non-monotone surjection fails Forth; (ii) replacing reflexive `≤` with irreflexive `<` breaks Forth for $f_1$ on $A$ (confirming reflexivity is essential).
