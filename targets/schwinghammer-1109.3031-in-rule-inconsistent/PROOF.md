# Proof: Rule `(In-T)` (and hence `(In)`) Model-Independently Derives $\{\mathrm{true}\}\,\text{`skip'}\,\{\mathrm{false}\}$

## 1. Definitions and Rules Used (Verbatim from LMCS 7(3:21), 2011)

We use only the following constructs and rules from Schwinghammer, Birkedal, Reus, and Yang (*LMCS* **7**(3:21):1–42, 2011, `doi:10.2168/LMCS-7(3:21)2011`, `arXiv:1109.3031v2`):

1. **Syntax (Fig. 1, p. 3):** `skip` $\in \mathsf{Com}$, `'skip'` $\in \mathsf{Exp}$, and $\mathsf{Assn}$ contains $\mathrm{false}$, $\mathrm{true}$, $\land$, $\Rightarrow$, $\{P\}\,e\,\{Q\}$, relation variables $X$, and recursive assertions $\mu X.\,P$. (We write $A \Leftrightarrow B$ as the standard abbreviation for $(A \Rightarrow B) \land (B \Rightarrow A)$.)
2. **Formal contractiveness (p. 5):** *"This means that $X$ can occur in $P$ only in subterms of the form $\{P'\}\,e\,\{Q'\}$ or $P'' \otimes R'$ where $P''$ is formally contractive in $X$."*
3. **Recursive unfolding Axiom (2.1) (p. 4):** For arity-0 recursive assertions,
   $$\Xi;\Gamma \vdash (\mu X.\,P) \Leftrightarrow P[X := \mu X.\,P].$$
4. **Consequence rule `(Conseq)` (Fig. 4, p. 8):**
   $$\frac{\Xi;\Gamma \vdash P' \Rightarrow P \qquad \Xi;\Gamma \vdash Q \Rightarrow Q'}{\Xi;\Gamma \vdash \{P\}\,e\,\{Q\} \Rightarrow \{P'\}\,e\,\{Q'\}}.$$
5. **Rules `(In-T)` and `(In)` (p. 29):**
   $$\text{In-T}\quad\frac{\Xi;\Gamma \vdash \{A\}\,d\,\{B\} \Rightarrow \{P\}\,e\,\{Q\}}{\Xi;\Gamma \vdash \{\{A\}\,d\,\{B\} \land P\}\,e\,\{Q\}}, \qquad \text{In}\quad\frac{\Xi;\Gamma \vdash \varphi \Rightarrow \{P\}\,e\,\{Q\}}{\Xi;\Gamma \vdash \{\varphi \land P\}\,e\,\{Q\}}\;(\varphi \text{ pseudo pure}).$$
   Since every Hoare triple $\{A\}\,d\,\{B\}$ is pseudo pure (Definition 5.2, p. 29), `(In-T)` is a special case of `(In)`.
6. **Intuitionistic propositional logic** (Fig. 1, p. 3: identity, modus ponens, conjunction introduction/elimination, weakening).

*(Note: we do **not** use `(⊗-Frame)`, `(∗-Frame)`, `(Eval)`, `(RUnique)`, `(Skip)`, classical logic, or any model-specific fact such as $\mathrm{emp} \Rightarrow R$.)*

---

## 2. Main Derivation: $\vdash \{\mathrm{true}\}\,\text{`skip'}\,\{\mathrm{false}\}$

Let $R$ abbreviate the closed recursive assertion
$$R := \mu X.\,\{X\}\,\text{`skip'}\,\{\mathrm{false}\}.$$
**Well-formedness and contractiveness.** $R$ is closed and syntactically in $\mathsf{Assn}$. The sole occurrence of $X$ in the body $\{X\}\,\text{`skip'}\,\{\mathrm{false}\}$ lies inside a Hoare triple $\{P'\}\,e\,\{Q'\}$, so the body is formally contractive in $X$ (p. 5). Thus Axiom (2.1) applies to $R$.

Write $T_R$ for the triple $\{R\}\,\text{`skip'}\,\{\mathrm{false}\}$. Working in empty contexts $\emptyset;\emptyset$ (written $\vdash$), we derive:

| Step | Formula | Justification |
|---:|---|---|
| 1 | $\vdash R \Leftrightarrow T_R$ | Axiom (2.1) for $R = \mu X.\,\{X\}\,\text{`skip'}\,\{\mathrm{false}\}$ |
| 2 | $\vdash R \Rightarrow T_R$ | $\land$-elimination on (1) |
| 3 | $\vdash T_R \Rightarrow R$ | $\land$-elimination on (1) |
| 4 | $\vdash T_R \Rightarrow T_R$ | Intuitionistic identity |
| 5 | $\vdash \{T_R \land R\}\,\text{`skip'}\,\{\mathrm{false}\}$ | **`(In-T)`** applied to (4) (with $A = P = R$, $d = e = \text{`skip'}$, $B = Q = \mathrm{false}$) |
| 6 | $\vdash R \Rightarrow R$ | Intuitionistic identity |
| 7 | $\vdash R \Rightarrow (T_R \land R)$ | $\land$-introduction / $\Rightarrow$-introduction from (2) and (6) |
| 8 | $\vdash \mathrm{false} \Rightarrow \mathrm{false}$ | Intuitionistic identity |
| 9 | $\vdash \{T_R \land R\}\,\text{`skip'}\,\{\mathrm{false}\} \Rightarrow T_R$ | **`(Conseq)`** applied to (7) and (8) |
| 10 | $\vdash T_R$ | Modus ponens on (5) and (9) |
| 11 | $\vdash R$ | Modus ponens on (10) and (3) |
| 12 | $\vdash \mathrm{true} \Rightarrow R$ | Intuitionistic weakening from (11) |
| 13 | $\vdash T_R \Rightarrow \{\mathrm{true}\}\,\text{`skip'}\,\{\mathrm{false}\}$ | **`(Conseq)`** applied to (12) and (8) |
| **14** | **$\vdash \{\mathrm{true}\}\,\text{`skip'}\,\{\mathrm{false}\}$** | **Modus ponens on (10) and (13)** |

### Immediate Consequences

**Theorem 1 (Model-independent unsoundness of `(In-T)` and `(In)`).** *Adding `(In-T)`—and a fortiori adding `(In)`—to the logic of LMCS 7(3:21) (2011) (in fact, even to just IPC + Axiom (2.1) + `(Conseq)`) derives $\vdash \{\mathrm{true}\}\,\text{`skip'}\,\{\mathrm{false}\}$.*

1. **Elimination of the model assumption in Proposition 5.2:** In Proposition 5.2 (p. 30), the authors derived step 10 ($\vdash \{R\}\,\text{`skip'}\,\{\mathrm{false}\}$) and then invoked the model-specific entailment $\mathrm{emp} \Rightarrow R$ (which holds in their rank-based model because $\mathrm{rnk}(\{\|\}) = 1$) to refute $\{\mathrm{emp}\}\,\text{`skip'}\,\{\mathrm{false}\}$. Steps 11–14 show that $\vdash R$ (and hence $\vdash \mathrm{true} \Rightarrow R$ and $\vdash \mathrm{emp} \Rightarrow R$) is already **provable syntactically**, requiring zero assumptions on the model!
2. **Exact match with Proposition 3.3:** Proposition 3.3 (p. 16) establishes inconsistency/unsoundness of `(⊗-Frame)` with classical logic by deriving the exact same triple $\vdash \{\mathrm{true}\}\,\text{`skip'}\,\{\mathrm{false}\}$.
3. **Failure of every operationally sound model:** In **any** partial-correctness model of `skip` having at least one non-divergent valid state/heap $h$ (e.g., the empty heap $\{\|\}$, in the domain-theoretic model of §4, a step-indexed model, or a flat-state model), `skip` terminates unchanged on $h$, $h$ satisfies $\mathrm{true}$, and $h$ does not satisfy $\mathrm{false}$ (nor does $h$ lie in $\mathrm{Ad}(\emptyset)$ when $h \neq \bot$). Hence $\vdash \{\mathrm{true}\}\,\text{`skip'}\,\{\mathrm{false}\}$ is false in every such model (and by `(Conseq)` also implies $\vdash \{P\}\,\text{`skip'}\,\{\mathrm{false}\}$ for every assertion $P$, including $\mathrm{emp}$).
4. **Comparison with the paper's `(In)` note on p. 31–32:** Our proof applies `(In-T)` directly to $T_R \Rightarrow T_R$, where the assumption $T_R$ is syntactically a Hoare triple (hence pseudo pure in *any* model of Definition 5.2, regardless of whether ranks or step indices are used). In particular, this confirms the authors' conjecture on p. 31 for `(In)` (and even the weaker `(In-T)`) independently of any choice of model, answering the open question noted in §6 (p. 32).

*(Remark on `(In)` with `P = true` vs. `P = R`: even if one only reads `(In-T)` with $A, d, B, P, e, Q$ arbitrary, all instantiations in step 5 are completely unconstrained. Note also that the conclusion's passing remark on p. 32 about `(♦In)` holding in the step-indexed model does not affect `(In)` or `(In-T)`, since `(♦In)` carries the shift modality $\lozenge$ and blocks step 5 unless $\vdash T_R \Rightarrow \lozenge T_R$ were also present—and indeed `♦E` on p. 30 is $\lozenge P \Rightarrow P$, the opposite direction!)*

---

## 3. Clarification: Purely Syntactic Non-Explosion ($\nvdash \mathrm{false}$) Without a Negative Triple Axiom

For complete precision, we record that if "inconsistent" were read strictly as *deriving $\vdash \mathrm{false}$* (rather than deriving the unsound triple $\vdash \{\mathrm{true}\}\,\text{`skip'}\,\{\mathrm{false}\}$ as in Proposition 3.3), then **no** rule listed in LMCS 7(3:21) (2011) eliminates a Hoare triple into $\mathrm{false}$, so $\vdash \mathrm{false}$ is **not** derivable.

**Proposition 2.** *In the complete two-element Heyting/BI algebra $L = \{\bot, \top\}$ ($\bot < \top$), define:*
- *$\llbracket \mathrm{false} \rrbracket := \bot$, $\llbracket \mathrm{true} \rrbracket := \top$, $\llbracket \mathrm{emp} \rrbracket := \top$, $\llbracket e_1 \to e_2 \rrbracket := \bot$,*
- *standard Boolean/Heyting connectives for $\land, \lor, \Rightarrow, \forall, \exists$ and standard integer truth values for $e_1 = e_2, e_1 \le e_2$,*
- *$\llbracket P * Q \rrbracket := \llbracket P \rrbracket \land \llbracket Q \rrbracket$ (the singleton-heap monoid),*
- *$\llbracket \{P\}\,e\,\{Q\} \rrbracket := \top$ for all $P, e, Q$,*
- *$\llbracket P \otimes R \rrbracket := \llbracket P \rrbracket$ and $\llbracket \lozenge P \rrbracket := \llbracket P \rrbracket$ for all $P, R$.*

*Then every formally contractive body $P[X]$ defines a **constant** map $L \to L$ (since every free occurrence of $X$ sits either inside a triple $\{\cdot\}\,e\,\{\cdot\}$ or inside the right-hand argument $R'$ of a tensor $P'' \otimes R'$ with $P''$ formally contractive in $X$, and both are independent of $X$ in $L$), so every recursive assertion $\mu X.\,P$ has a unique fixed point in $L$. Moreover, every axiom of Fig. 2, Axiom (2.1), every rule of Figs. 3, 4, and 6, `RUnique`, `(In)`, `(In-T)`, `(Out)`, `(Out-T)`, `(♦In)`, `(♦Out)`, `(♦E)`, and even classical double-negation elimination holds in $L$, while $\llbracket \mathrm{true} \rrbracket = \top \neq \bot = \llbracket \mathrm{false} \rrbracket$.*

*Proof.* Every axiom of Fig. 2 holds identically: `true, false, emp, e=e', e→e'` are invariant under $\otimes R$ by definition; $\{P\}\,e\,\{Q\} \otimes R = \top = \{P \circ R\}\,e\,\{Q \circ R\}$; $(P \otimes R') \otimes R = P = P \otimes (R' \circ R)$; and $\otimes R$ is the identity, hence commutes with $\Rightarrow, \land, \lor, *, \forall, \exists$. Every rule in Figs. 3, 4, 6, `(In)`, `(In-T)`, `(Out)`, `(Out-T)`, `(♦In)`, `(♦Out)` has conclusion either a triple (denoting $\top$), an implication into a triple (denoting $\top$), or $P \otimes R$ from premise $P$ (denoting $\llbracket P \rrbracket = \top$). Rule `(♦E)` is $\llbracket P \rrbracket \Rightarrow \llbracket P \rrbracket = \top$. Finally, if $P$ is formally contractive in $X$ (p. 5), structural induction shows every free occurrence of $X$ is erased in $L$—either by the constant triple operator ($\llbracket \{P'\}\,e\,\{Q'\} \rrbracket = \top$) or by the right-argument-ignoring tensor operator ($\llbracket P'' \otimes R' \rrbracket = \llbracket P'' \rrbracket$, which ignores $R'$ while $\llbracket P'' \rrbracket$ is independent of $X$ by the induction hypothesis)—so $\llbracket P[X := v] \rrbracket$ is independent of $v \in L$, validating both Axiom (2.1) and `RUnique`. (Note: in $L$, even $R = \mu X.\,\{X\}\,\text{`skip'}\,\{\mathrm{false}\}$ has denotation $\top$, and $\{\mathrm{true}\}\,\text{`skip'}\,\{\mathrm{false}\}$ has denotation $\top \neq \bot$.) $\square$

*(Remark: if one adjoins even the minimal operational sanity axiom $\neg\{\mathrm{emp}\}\,\text{`skip'}\,\{\mathrm{false}\}$, then Theorem 1 immediately yields $\vdash \mathrm{false}$, since $\vdash \mathrm{emp} \Rightarrow \mathrm{true}$ and `(Conseq)` convert step 14 into $\vdash \{\mathrm{emp}\}\,\text{`skip'}\,\{\mathrm{false}\}$!)*
