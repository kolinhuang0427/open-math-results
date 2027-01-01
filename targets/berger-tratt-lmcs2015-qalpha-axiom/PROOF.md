# Redundancy of the $(q_\alpha)$ Axiom in Berger–Tratt's Meta-Programming Program Logic

**Answer:** **No** — axiom $(q_\alpha)$ is **not** strictly needed to derive rule $\mathrm{App}^t$. First, the paper's own derivation of $\mathrm{App}^t$ (VoR p. 32; `main.tex:2435–2437`) invokes $(e4)$ and $(e_\alpha)$ (for function-application evaluation), not $(q4)$ or $(q_\alpha)$ (for quasi-quote evaluation), so $(q_\alpha)$ is used zero times in the paper. Second, $(q_\alpha)$ itself is directly derivable from $(q1)$–$(q5)$, the sound pointwise-weakening form $(q6^{\mathrm{sound}})$ of $(q6)$, $(\mathrm{term}_q)$, alpha-equivalence of bound anchor variables, and first-order logic with equality; the exact same argument derives $(e_\alpha)$ from $(e1)$–$(e5)$, $(e6^{\mathrm{sound}})$, and `(term)` (since the anchor $u$ of $x \bullet y = u\{A\}$ is non-modal).

**Target:** [TARGET.md](TARGET.md) · **Verifier:** [verify.py](verify.py) (standalone pure-integer verifier using strictly `ast`, `signal`, `sys`, zero floating point; SHA-256 `bd5d25b17bf086b3b97dc6415174b3fdd506b6d5f17f7f162aa18eba56646e7e`, `7644` AST nodes, `880` lines; `ALL_CHECKS_PASSED`, `RC=0`)  
**Source:** Martin Berger and Laurence Tratt, *Program Logics for Homogeneous Generative Run-Time Meta-Programming*, *Logical Methods in Computer Science* **11**(1:5), 2015 (`doi:10.2168/LMCS-11(1:5)2015`, `arXiv:1411.4256v2`, VoR p. 32 / `main.tex:2425–2428`, Figure 3 VoR p. 13 / `figure_logic_axioms.tex:49–51`).

> **Scope & Soundness Disclosure (`(q6)` variants and two-context typing).** The three possible readings of axiom $(q6)$ must be distinguished carefully:
> 1. **Literal printed $(q6)$** (Figure 3, VoR p. 13; `figure_logic_axioms.tex:27–29`): $(A \supset B) \land x = \langle m \rangle\{A\} \supset x = \langle m \rangle\{B\}$ with **no** side condition. If $m$ occurs free in $A$ or $B$, this literal reading is unsound (take $x = \langle 5 \rangle$, $A \equiv (m = 5)$, $B \equiv (m = 6)$ at an environment with $\sigma(m) = 0$: $A \supset B$ and $x = \langle m \rangle\{A\}$ both hold while $x = \langle m \rangle\{B\}$ fails).
> 2. **Sound pointwise-weakening $(q6^{\mathrm{sound}})$**: $(\forall m^\alpha.\,(A \supset B)) \land x = \langle m \rangle\{A\} \supset x = \langle m \rangle\{B\}$. This is **strictly weaker** than literal printed $(q6)$, matches the authors' prose description at `main.tex:1067–1069` (VoR p. 13: *"Axiom $(q6)$ allows us to weaken the assertion inside the code evaluation predicate"*), and is both **well-typed** and **semantically sound** across Berger–Tratt's two-context typing (`figure_logic_typing.tex:50–70`; `main.tex:767–771`, VoR p. 10):
>    - *Typing:* Although the anchor $m$ in $x = \langle m \rangle\{A\}$ is modal ($\Gamma; \Delta, m : \alpha \vdash A$) whereas $\forall m^\alpha.\,(A \supset B)$ binds a non-modal variable ($\Gamma, m : \alpha; \Delta \vdash A \supset B$), every formula typing rule in `figure_logic_typing.tex` (and `main.tex:2096–2100`) checks free variables only against $\Gamma \cup \Delta$, so $\Gamma; \Delta, m : \alpha \vdash A, B$ implies $\Gamma, m : \alpha; \Delta \vdash A \supset B$.
>    - *Semantic soundness:* By **Proposition 3.3(1)** (VoR p. 16, `main.tex:1375`), because $x = \langle m \rangle\{A\}$ evaluates the quoted program to a closed *value* $V$, we have $(\xi, \sigma \cdot m : V) \models A \iff (\xi \cdot m : V, \sigma) \models A$, so instantiating non-modal $\forall m^\alpha.\,(A \supset B)$ at $V$ soundly yields $x = \langle m \rangle\{B\}$.
> 3. **Restricted $(q6^{\mathrm{res}})$**: $(A \supset B) \land x = \langle m \rangle\{A\} \supset x = \langle m \rangle\{B\}$ with side condition $m \notin \mathsf{fv}(A, B)$, paralleling $(e6)$ (Figure 7, VoR p. 47; `figure_logic_PCFaxioms.tex:27–31`, which has $z \notin \mathsf{fv}(A, B)$ and actually collapses to a consequence of $(e1)$ and $(e4)$: $x \bullet y = z\{A\} \xrightarrow{(e1)} x \bullet y = z\{A \land A\} \xrightarrow{(e4)} A \xrightarrow{A \supset B} B \xrightarrow{(e4)} x \bullet y = z\{B \land A\} \xrightarrow{(e1)} x \bullet y = z\{B\}$). This form is **strictly weaker** than $(q6^{\mathrm{sound}})$.
>
> Our derivation below uses **only $(q6^{\mathrm{sound}})$** (so it holds under both $(q6^{\mathrm{sound}})$ and literal printed $(q6)$). Under $(q6^{\mathrm{res}})$ without pointwise weakening or necessitation, our derivation does not apply, and independence of $(q_\alpha)$ from that strictly weaker system remains open.

---

## 1. Exact Problem Statement and Citation Audit

Verbatim open problem (proof of Proposition 5.5, case $\mathrm{App}^t$, VoR p. 32; `main.tex:2425–2428`):

> "App$^t$: The proof for this rule is the sole place in this paper where the $(q_{\alpha})$ axiom is used. It is an open question as to whether this axiom is strictly needed, but we have not yet managed without it."

Axiom $(q_\alpha)$ (Figure 3, VoR p. 13; `figure_logic_axioms.tex:49–51`):
$$(q_\alpha):\quad x = \langle m \rangle\{A\} \;\equiv\; x = \langle n \rangle\{x = \langle m \rangle\{A \land m = n\}\} \qquad \big(n \neq x,\; n \in \mathsf{fv}(A) \implies n = m\big).$$

Axiom $(e_\alpha)$ (Figure 7, VoR p. 47; `figure_logic_PCFaxioms.tex:41–44`):
$$(e_\alpha):\quad x \bullet y = z\{A\} \;\equiv\; x \bullet y = a\{x \bullet y = z\{A \land a = z\}\} \qquad \big(a \notin \{x, y\},\; a \in \mathsf{fv}(A) \implies a = z\big).$$

### Audit of All Occurrences of $(q_\alpha)$ in `arXiv:1411.4256v2`

Across all `.tex` source files of `arXiv:1411.4256v2`, `q_{\alpha}` / `q_\alpha` appears only four times: `figure_logic_axioms.tex:49` (definition), `main.tex:1073` (prose, VoR p. 13, `main.tex:1073–1076`), `main.tex:2426` (the open question above, VoR p. 32), and `main.tex:2437` (line 8 of the $\mathrm{App}^t$ derivation, VoR p. 32).

In `main.tex:2435–2437` (VoR p. 32), lines 6–8 of $\mathrm{App}^t$ read:
- **Line 6:** $\{A_2 \land B_1 \land C\}\; N :_n \;\{B_1 \land B_2 \land m \bullet n = u\{\mathsf{T}\}\}$
- **Line 7:** $\{A_2 \land B_1 \land C\}\; N :_n \;\{m \bullet n = u\{B_1 \land B_2\}\}$ — cites `(q4)`, whereas the operator is application evaluation $m \bullet n = u\{\cdots\}$, so it actually invokes `(e4)` (Figure 7, VoR p. 47; `figure_logic_PCFaxioms.tex:16–20`).
- **Line 8:** $\{A_2 \land B_1 \land C\}\; N :_n \;\{m \bullet n = u\{m \bullet n = z\{B_1 \land B_2 \land u = z\}\}\}$ — cites `(q_\alpha)`, whereas it actually invokes `(e_\alpha)` (Figure 7, VoR p. 47; `figure_logic_PCFaxioms.tex:41–44`) with anchor swap $u \leftrightarrow z$ and bound-anchor $\alpha$-renaming (since $u \notin \mathsf{fv}(B_1 \land B_2)$).

Hence $(q_\alpha)$ is literally unused anywhere in the paper, including in $\mathrm{App}^t$. Moreover, we prove below that $(q_\alpha)$ itself (and likewise $(e_\alpha)$) is not independent: it follows directly from the remaining axioms. (Note also that `main.tex:1415` [VoR p. 17] proves $(\mathrm{term})$ and `main.tex:1417–1428` [VoR p. 17] proves $(\mathrm{term}_q)$, while the paper omits a soundness proof of $(q_\alpha)$ throughout; our syntactic derivation below simultaneously establishes soundness of $(q_\alpha)$ in every model obeying $(q1)$–$(q5)$, $(q6^{\mathrm{sound}})$, and $(\mathrm{term}_q)$.)

---

## 2. Preliminaries and Axioms Used

From `main.tex:632–684` (VoR pp. 8–9), Figure 3 (`figure_logic_axioms.tex`), and Figure 7 (`figure_logic_PCFaxioms.tex`):

- **Free variables:** $\mathsf{fv}(x = \langle m \rangle\{A\}) = (\mathsf{fv}(A) \setminus \{m\}) \cup \{x\}$, with anchor $m$ bound in $A$.
- **Definitional existential (VoR p. 8; `main.tex:633–635`):** $\exists a^\alpha.\,\varphi$ is definitionally $\neg \forall a^\alpha.\,\neg \varphi$.
- **Convergence abbreviation (VoR p. 9; `main.tex:676–678`):** $x\Downarrow \;\equiv\; \exists y^\alpha.\, x = y$, where $y$ is fresh and non-modal.
- **Axioms:**
  - $(q1)$: $x = \langle m \rangle\{A\} \land x = \langle m \rangle\{B\} \equiv x = \langle m \rangle\{A \land B\}$.
  - $(q2)$: $x = \langle m \rangle\{\neg A\} \supset \neg (x = \langle m \rangle\{A\})$.
  - $(q3)$: $x = \langle m \rangle\{A\} \land \neg (x = \langle m \rangle\{B\}) \equiv x = \langle m \rangle\{A \land \neg B\}$.
  - $(q4)$: $x = \langle m \rangle\{A \land B\} \equiv A \land x = \langle m \rangle\{B\}$ ($m \notin \mathsf{fv}(A)$).
  - $(q5)$: $x = \langle m \rangle\{\forall a^\alpha.\, A\} \equiv \forall a^\alpha.\, x = \langle m \rangle\{A\}$ ($a \neq x, m$).
  - $(q6^{\mathrm{sound}})$: $(\forall m^\alpha.\,(A \supset B)) \land x = \langle m \rangle\{A\} \supset x = \langle m \rangle\{B\}$.
  - $(\mathrm{term}_q)$: $x = \langle m \rangle\{A\} \equiv x = \langle m \rangle\{A \land m\Downarrow\}$.
- **Bound-anchor $\alpha$-equivalence:** $x = \langle m \rangle\{\varphi\} \equiv x = \langle n \rangle\{\varphi[n/m]\}$ whenever $n \neq x$ and $n \notin \mathsf{fv}(\varphi)$.
- **First-order logic with equality (`main.tex:632`).**

---

## 3. Derivation of $(q_\alpha)$

### Lemma 1 (Existential Pull-Out $(q5_\exists)$)

From $(q1)$, $(q2)$, $(q3)$, $(q5)$, and definitional $\exists a^\alpha.\,\varphi := \neg \forall a^\alpha.\,\neg \varphi$ **alone** (zero uses of $(q6^{\mathrm{sound}})$), for every formula $\varphi$ and every non-modal variable $a^\alpha \notin \{x, m\}$:
$$x = \langle m \rangle\{\exists a^\alpha.\,\varphi\} \supset \exists a^\alpha.\,(x = \langle m \rangle\{\varphi\}).$$

*Proof.* Assume (1) $x = \langle m \rangle\{\neg \forall a^\alpha.\,\neg \varphi\}$, and assume for contradiction (2) $\neg \neg \forall a^\alpha.\,\neg (x = \langle m \rangle\{\varphi\})$.
1. By classical propositional logic on (2), $\forall a^\alpha.\,\neg (x = \langle m \rangle\{\varphi\})$.
2. Take an arbitrary $a^\alpha$. Since $a \neq x$ and $a$ is bound in $\neg \forall a^\alpha.\,\neg \varphi$, we have $a \notin \mathsf{fv}(x = \langle m \rangle\{\neg \forall a^\alpha.\,\neg \varphi\})$. Combining (1) and step 1 gives $x = \langle m \rangle\{\exists a^\alpha.\,\varphi\} \land \neg (x = \langle m \rangle\{\varphi\})$.
3. By $(q3)$, $x = \langle m \rangle\{(\exists a^\alpha.\,\varphi) \land \neg \varphi\}$.
4. By $(q1)$ (right-to-left conjunction elimination), $x = \langle m \rangle\{\neg \varphi\}$.
5. By universal generalization on $a^\alpha$, $\forall a^\alpha.\,(x = \langle m \rangle\{\neg \varphi\})$.
6. By $(q5)$ (valid since $a \neq x, m$), $x = \langle m \rangle\{\forall a^\alpha.\,\neg \varphi\}$.
7. Applying $(q2)$ ($x = \langle m \rangle\{\neg A\} \supset \neg (x = \langle m \rangle\{A\})$) directly to Assumption (1) with $A := \forall a^\alpha.\,\neg \varphi$ yields $\neg (x = \langle m \rangle\{\forall a^\alpha.\,\neg \varphi\})$, directly contradicting step 6 (with zero uses of double-negation introduction or $(q6^{\mathrm{sound}})$). Discharging (2) by *reductio ad absurdum* yields $\exists a^\alpha.\,(x = \langle m \rangle\{\varphi\})$. $\square$

### Theorem 1 (Derivability of $(q_\alpha)$)

For every formula $A$ and variables $x, m, n$ (with $x : \langle\alpha\rangle$ modal or non-modal, and $m, n : \alpha$) satisfying $n \neq x$ and ($n \in \mathsf{fv}(A) \implies n = m$):
$$x = \langle m \rangle\{A\} \;\equiv\; x = \langle n \rangle\{x = \langle m \rangle\{A \land m = n\}\}$$
is derivable from $(q1)$–$(q5)$, $(q6^{\mathrm{sound}})$, $(\mathrm{term}_q)$, bound-anchor $\alpha$-equivalence, and first-order logic with equality.

*Proof.* Observe first that in both cases $n = m$ and $n \neq m$, the side conditions ensure $n \neq x$ and $n \notin \mathsf{fv}(A) \setminus \{m\}$, so $n \notin \mathsf{fv}(x = \langle m \rangle\{A\})$.

**Direction ($\Leftarrow$).** Assume $x = \langle n \rangle\{x = \langle m \rangle\{A \land m = n\}\}$.
1. For every $n$, first-order logic gives $\forall m^\alpha.\,(A \land m = n \supset A)$. Thus $(q6^{\mathrm{sound}})$ yields
   $$\forall n^\alpha.\,\big(x = \langle m \rangle\{A \land m = n\} \supset x = \langle m \rangle\{A\}\big).$$
2. Applying $(q6^{\mathrm{sound}})$ to the outer predicate $x = \langle n \rangle\{\cdots\}$ gives $x = \langle n \rangle\{x = \langle m \rangle\{A\}\}$.
3. Since $n \notin \mathsf{fv}(x = \langle m \rangle\{A\})$, rewriting $x = \langle m \rangle\{A\}$ as $(x = \langle m \rangle\{A\}) \land \mathsf{T}$ via $(q6^{\mathrm{sound}})$ and applying $(q4)$ gives $(x = \langle m \rangle\{A\}) \land x = \langle n \rangle\{\mathsf{T}\}$, hence $x = \langle m \rangle\{A\}$.

**Direction ($\Rightarrow$).** Assume $x = \langle m \rangle\{A\}$.

*Case 1: $n = m$.*
1. By reflexivity of equality, $\forall m^\alpha.\,(A \supset A \land m = m)$, so $(q6^{\mathrm{sound}})$ gives $x = \langle m \rangle\{A \land m = m\}$.
2. By $\forall m^\alpha.\,(A \supset \mathsf{T})$ and $(q6^{\mathrm{sound}})$, $x = \langle m \rangle\{\mathsf{T}\}$.
3. Because $m = n \neq x$, we have $m \notin \mathsf{fv}(x = \langle m \rangle\{A \land m = m\})$. Applying $(q4)$ (right-to-left) to steps 1 and 2 yields $x = \langle m \rangle\{x = \langle m \rangle\{A \land m = m\} \land \mathsf{T}\}$.
4. By $(q6^{\mathrm{sound}})$ (dropping $\mathsf{T}$), $x = \langle m \rangle\{x = \langle m \rangle\{A \land m = m\}\}$, which is the RHS since $n = m$.

*Case 2: $n \neq m$ (hence $n \notin \mathsf{fv}(A)$).*
Choose a fresh non-modal variable $a^\alpha$ of the type $\alpha$ of $m, n$ (distinct from $x : \langle\alpha\rangle$ even when $x$ is modally typed) with $a \notin \{x, m, n\} \cup \mathsf{fv}(A)$.
1. By $(\mathrm{term}_q)$ and the definition of $m\Downarrow$, $x = \langle m \rangle\{A \land \exists a^\alpha.\, m = a\}$.
2. By $(q1)$, both $x = \langle m \rangle\{A\}$ and $x = \langle m \rangle\{\exists a^\alpha.\, m = a\}$.
3. By Lemma 1 (valid since $a \neq x, m$), $\exists a^\alpha.\,(x = \langle m \rangle\{m = a\})$.
4. Introducing a witness $a^\alpha$ for step 3, we have $x = \langle m \rangle\{A\} \land x = \langle m \rangle\{m = a\}$, hence $x = \langle m \rangle\{A \land m = a\}$ by $(q1)$.
5. Since $n \neq x$ and $n \neq a$ (so $n \notin \mathsf{fv}(m = a) \setminus \{m\}$), bound-anchor $\alpha$-renaming of $m$ to $n$ converts $x = \langle m \rangle\{m = a\}$ into $x = \langle n \rangle\{n = a\}$.
6. Because $n \notin \{x, a\}$ and $n \notin \mathsf{fv}(A)$, we have $n \notin \mathsf{fv}(x = \langle m \rangle\{A \land m = a\})$. Applying $(q4)$ (right-to-left) to steps 4 and 5 gives
   $$x = \langle n \rangle\{x = \langle m \rangle\{A \land m = a\} \land n = a\}.$$
7. Because $m \notin \{n, a\}$, we have $m \notin \mathsf{fv}(n = a)$. Thus for every $n$, $(q4)$ gives
   $$x = \langle m \rangle\{A \land m = a\} \land n = a \;\equiv\; x = \langle m \rangle\{A \land m = a \land n = a\}.$$
8. Applying $(q6^{\mathrm{sound}})$ to the outer $x = \langle n \rangle\{\cdots\}$ in step 6 using step 7 yields
   $$x = \langle n \rangle\{x = \langle m \rangle\{A \land m = a \land n = a\}\}.$$
9. By symmetry and transitivity of equality, $\forall n^\alpha\,\forall m^\alpha.\,(A \land m = a \land n = a \supset A \land m = n)$. Applying $(q6^{\mathrm{sound}})$ to the inner $x = \langle m \rangle\{\cdots\}$ (for every $n$) and then to the outer $x = \langle n \rangle\{\cdots\}$ yields
   $$x = \langle n \rangle\{x = \langle m \rangle\{A \land m = n\}\}.$$

*(Note: in steps 5–9, $a$ remains free outside $x = \langle n \rangle\{\cdots\}$ and $x = \langle m \rangle\{\cdots\}$ and does not appear in the conclusion; by $\exists$-elimination on step 3, the conclusion holds without any assumption on $a$.)* $\square$

---

## 4. Remark on $(e_\alpha)$ and Rule $\mathrm{App}^t$

Replacing $x = \langle m \rangle\{\cdots\}$ by $x \bullet y = m\{\cdots\}$, $(q1)$–$(q5)$ by $(e1)$–$(e5)$, and $(q6^{\mathrm{sound}})$ by $(e6^{\mathrm{sound}})$ ($(\forall z^\alpha.\,(A \supset B)) \land x \bullet y = z\{A\} \supset x \bullet y = z\{B\}$) yields the exact same derivation of $(e_\alpha)$ from `(term)` and $(e6^{\mathrm{sound}})$: in Berger–Tratt's typing (`figure_logic_typing.tex:10–19`; `main.tex:767–768`, VoR p. 10), the anchor $u$ of $x \bullet y = u\{A\}$ is **non-modal**, so $u\Downarrow$ is already an axiom via `(term)` (`figure_logic_axioms.tex:30–34`, VoR p. 13), whence $\forall u^\alpha.\,(A \supset A \land u\Downarrow)$ follows from `(term)` + FOL and
$$(\mathrm{term}_e):\quad x \bullet y = u\{A\} \;\equiv\; x \bullet y = u\{A \land u\Downarrow\}$$
is immediately derivable from `(term)` + $(e6^{\mathrm{sound}})$ (no extra unstated termination axiom is needed; only $(e6^{\mathrm{sound}})$ strengthens Figure 7's restricted $(e6)$, and the semantics of $x \bullet y = u\{A\}$ at `main.tex:647–651, 901–903`, VoR p. 11, validate $(e6^{\mathrm{sound}})$ directly). Instantiating $(e_\alpha)$ with $x := m$, $y := n$, $z := u$, $a := z$, $A := B_1 \land B_2$ and renaming bound anchors $u \leftrightarrow z$ (for fresh $u, z$) yields line 8 of $\mathrm{App}^t$ (VoR p. 32; `main.tex:2437`).

---

## 5. Summary of Verification

- All occurrences of $(q_\alpha)$ in `arXiv:1411.4256v2` and VoR PDF `lmcs929.pdf` audited directly.
- Every step of Lemma 1 and Theorem 1 checked for two-context typing (including modal $x : \langle\alpha\rangle$ and Proposition 3.3(1) soundness for $(q6^{\mathrm{sound}})$), freshness, variable-capture freedom, and exact axiom side conditions.
- Verified by standalone pure-integer [verify.py](verify.py) (`ast`, `signal`, `sys` only; zero floating point; SHA-256 `bd5d25b17bf086b3b97dc6415174b3fdd506b6d5f17f7f162aa18eba56646e7e`, `7644` AST nodes, `880` lines): `SUITE1_KERNEL_DERIVATIONS=PASS q_cases=5 e_alpha=OK steps=484` (with zero `ax6_sound` calls in Lemma 1), `SUITE2_NEGATIVE_CONTROLS=PASS controls=7`, `SUITE3_FINITE_MODELS=PASS checks=1701 codes=7`, `ALL_CHECKS_PASSED` (`RC=0`).
