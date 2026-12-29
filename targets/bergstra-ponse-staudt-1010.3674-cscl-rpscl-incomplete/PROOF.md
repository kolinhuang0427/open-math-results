# Disproof: Incompleteness of Proposed Axiomatizations for CSCL and RPSCL

**Targets:**
1. J. A. Bergstra, A. Ponse, and D. J. C. Staudt, *Short-circuit logic*, `arXiv:1010.3674` [cs.LO, math.LO] (v1: 18 Oct 2010, **16.2 yrs**; v4: 12 Mar 2013, **13.8 yrs**), Section 4.4 (pp. 38–40) and Section 5 (p. 44).
2. L. L. Wortel, *Side Effects in Steering Fragments*, MSc thesis, University of Amsterdam, `arXiv:1109.2222v1` [cs.LO] (10 Sep 2011, **15.3 yrs**), Section 5.3 (p. 33).

**Exact Open Questions (verified from rendered page images of `1010.3674.pdf` pp. 14, 38–40 and text of `1109.2222.pdf` p. 43):**
- (`1010.3674v4`, p. 39; recalled p. 44): *"The question whether the extension of EqFSCL with the axiom schemes in Table 4 provides for closed terms an axiomatization of CSCL is left open."*
- (`1010.3674v4`, p. 40; recalled p. 44): *"We do not know whether the extension of EqFSCL with the axiom schemes in Table 5 provides for closed terms an axiomatization of RPSCL."*
- (`1109.2222v1`, p. 33): *"It is an open question whether the equations SCL1–SCL10 and the equation schemes RP1–RP12 axiomatize RPSCL."*

**Answer:** **No to all three.** For every set of atoms $A$ with $|A| \ge 2$, the 6-element benzene ortholattice $O_6$ simultaneously models `EqFSCL` (Table 2), `Table 4` (CSCL schemes (60)–(63)), `Table 5` (RPSCL schemes (64)–(71)), and `RP1`–`RP12` (even with the atom-indexed schemes holding universally on all six elements), yet refutes:
1. the closed `CSCL`-valid equation $a \mathbin{\wedge_\ell} (\neg a \mathbin{\vee_\ell} b) = a \mathbin{\wedge_\ell} b$, and
2. the closed `RPSCL`-valid equation $a \mathbin{\wedge_\ell} (\neg a \mathbin{\vee_\ell} b) = (a \mathbin{\wedge_\ell} a) \mathbin{\wedge_\ell} b$,

for any two distinct atoms $a, b \in A$.

---

## 1. Definitions

We follow `1010.3674v4`, §§2, 3.2, 4.4 (and `1109.2222v1`, §5.3):

- Let $A$ be a set of atoms with $|A| \ge 2$, and fix two distinct atoms $a, b \in A$.
- The signature of short-circuit logic is $\Sigma_{\mathrm{SCL}}(A) = \{T, \neg, \mathbin{\wedge_\ell}\} \cup A$, with defined abbreviations $F := \neg T$ (`SCL1`) and $x \mathbin{\vee_\ell} y := \neg(\neg x \mathbin{\wedge_\ell} \neg y)$ (`SCL2`).
- Proposition algebra `CP` over $\{T, F, \_\triangleleft\_\triangleright\_\} \cup A$ consists of:
  $$\text{(CP1)}\; x \triangleleft T \triangleright y = x, \qquad \text{(CP2)}\; x \triangleleft F \triangleright y = y, \qquad \text{(CP3)}\; T \triangleleft x \triangleright F = x,$$
  $$\text{(CP4)}\; x \triangleleft (y \triangleleft z \triangleright u) \triangleright v = (x \triangleleft y \triangleright v) \triangleleft z \triangleright (x \triangleleft u \triangleright v).$$
- `CPcr(A)` extends `CP` with the atom-indexed schemes ($c \in A$):
  $$\text{(CPcr1)}\; (x \triangleleft c \triangleright y) \triangleleft c \triangleright z = x \triangleleft c \triangleright z, \qquad \text{(CPcr2)}\; x \triangleleft c \triangleright (y \triangleleft c \triangleright z) = x \triangleleft c \triangleright z.$$
- `CPrp(A)` extends `CP` with the atom-indexed schemes ($c \in A$):
  $$\text{(CPrp1)}\; (x \triangleleft c \triangleright y) \triangleleft c \triangleright z = (x \triangleleft c \triangleright x) \triangleleft c \triangleright z, \qquad \text{(CPrp2)}\; x \triangleleft c \triangleright (y \triangleleft c \triangleright z) = x \triangleleft c \triangleright (z \triangleleft c \triangleright z).$$
- By Definitions 16 and 17 (`1010.3674v4`, pp. 38–39), `CSCL` (resp. `RPSCL`) consists of all identities over $\Sigma_{\mathrm{SCL}}(A)$ derivable from `CPcr(A)` (resp. `CPrp(A)`) extended with the defining equations $\neg x = F \triangleleft x \triangleright T$ and $x \mathbin{\wedge_\ell} y = y \triangleleft x \triangleright F$.
  Note that in both logics, the defining equations and `CP` yield $x \mathbin{\vee_\ell} y = T \triangleleft x \triangleright y$ (`1010.3674v4`, Eq. (5), p. 9):
  $$\neg(\neg x \mathbin{\wedge_\ell} \neg y) = F \triangleleft ((F \triangleleft y \triangleright T) \triangleleft (F \triangleleft x \triangleright T) \triangleright F) \triangleright T = T \triangleleft x \triangleright y.$$
- `EqFSCL` (Table 2, p. 14) consists of `SCL1`–`SCL10`:
  - `(SCL1)` $F = \neg T$
  - `(SCL2)` $x \mathbin{\vee_\ell} y = \neg(\neg x \mathbin{\wedge_\ell} \neg y)$
  - `(SCL3)` $\neg\neg x = x$
  - `(SCL4)` $T \mathbin{\wedge_\ell} x = x$
  - `(SCL5)` $x \mathbin{\wedge_\ell} T = x$
  - `(SCL6)` $F \mathbin{\wedge_\ell} x = F$
  - `(SCL7)` $(x \mathbin{\wedge_\ell} y) \mathbin{\wedge_\ell} z = x \mathbin{\wedge_\ell} (y \mathbin{\wedge_\ell} z)$
  - `(SCL8)` $x \mathbin{\wedge_\ell} F = \neg x \mathbin{\wedge_\ell} F$
  - `(SCL9)` $(x \mathbin{\wedge_\ell} F) \mathbin{\vee_\ell} y = (x \mathbin{\vee_\ell} T) \mathbin{\wedge_\ell} y$
  - `(SCL10)` $(x \mathbin{\wedge_\ell} y) \mathbin{\vee_\ell} (z \mathbin{\wedge_\ell} F) = (x \mathbin{\vee_\ell} (z \mathbin{\wedge_\ell} F)) \mathbin{\wedge_\ell} (y \mathbin{\vee_\ell} (z \mathbin{\wedge_\ell} F))$.
- **Table 4** (`1010.3674v4`, p. 38) consists of the schemes ($c \in A$):
  - `(60)` $c \mathbin{\wedge_\ell} (c \mathbin{\vee_\ell} x) = c$,
  - `(61)` $c \mathbin{\vee_\ell} (c \mathbin{\wedge_\ell} x) = c$,
  - `(62)` $c \mathbin{\vee_\ell} \neg c = c \mathbin{\vee_\ell} T$,
  - `(63)` $c \mathbin{\wedge_\ell} \neg c = c \mathbin{\wedge_\ell} F$.
- **Table 5** (`1010.3674v4`, p. 40) consists of the schemes ($c \in A$):
  - `(64)` $c \mathbin{\wedge_\ell} (c \mathbin{\vee_\ell} x) = c \mathbin{\wedge_\ell} c$,
  - `(65)` $c \mathbin{\vee_\ell} (c \mathbin{\wedge_\ell} x) = c \mathbin{\vee_\ell} c$,
  - `(66)` $(c \mathbin{\vee_\ell} \neg c) \mathbin{\wedge_\ell} x = (\neg c \mathbin{\wedge_\ell} c) \mathbin{\vee_\ell} x$,
  - `(67)` $(\neg c \mathbin{\vee_\ell} c) \mathbin{\wedge_\ell} x = (c \mathbin{\wedge_\ell} \neg c) \mathbin{\vee_\ell} x$,
  - `(68)` $(c \mathbin{\wedge_\ell} \neg c) \mathbin{\wedge_\ell} x = c \mathbin{\wedge_\ell} \neg c$,
  - `(69)` $(\neg c \mathbin{\wedge_\ell} c) \mathbin{\wedge_\ell} x = \neg c \mathbin{\wedge_\ell} c$,
  - `(70)` $(x \mathbin{\wedge_\ell} y) \mathbin{\vee_\ell} (c \mathbin{\wedge_\ell} \neg c) = (x \mathbin{\vee_\ell} (c \mathbin{\wedge_\ell} \neg c)) \mathbin{\wedge_\ell} (y \mathbin{\vee_\ell} (c \mathbin{\wedge_\ell} \neg c))$,
  - `(71)` $(x \mathbin{\wedge_\ell} y) \mathbin{\vee_\ell} (\neg c \mathbin{\wedge_\ell} c) = (x \mathbin{\vee_\ell} (\neg c \mathbin{\wedge_\ell} c)) \mathbin{\wedge_\ell} (y \mathbin{\vee_\ell} (\neg c \mathbin{\wedge_\ell} c))$.
- **`RP1`–`RP12`** (`1109.2222v1`, p. 33) extend `EqFSCL` with the schemes ($c \in A$):
  - `(RP1)` $c \mathbin{\wedge_\ell} (c \mathbin{\vee_\ell} x) = c \mathbin{\wedge_\ell} (c \mathbin{\vee_\ell} y)$,
  - `(RP2)` $c \mathbin{\vee_\ell} (c \mathbin{\wedge_\ell} x) = c \mathbin{\vee_\ell} (c \mathbin{\wedge_\ell} y)$,
  - `(RP3)` $(c \mathbin{\vee_\ell} \neg c) \mathbin{\wedge_\ell} x = (\neg c \mathbin{\wedge_\ell} c) \mathbin{\vee_\ell} x$,
  - `(RP4)` $(\neg c \mathbin{\vee_\ell} c) \mathbin{\wedge_\ell} x = (c \mathbin{\wedge_\ell} \neg c) \mathbin{\vee_\ell} x$,
  - `(RP5)` $(c \mathbin{\wedge_\ell} \neg c) \mathbin{\wedge_\ell} x = c \mathbin{\wedge_\ell} \neg c$,
  - `(RP6)` $(\neg c \mathbin{\wedge_\ell} c) \mathbin{\wedge_\ell} x = \neg c \mathbin{\wedge_\ell} c$,
  - `(RP7)` $(x \mathbin{\vee_\ell} y) \mathbin{\wedge_\ell} (c \mathbin{\wedge_\ell} \neg c) = (\neg x \mathbin{\vee_\ell} (c \mathbin{\wedge_\ell} \neg c)) \mathbin{\wedge_\ell} (y \mathbin{\wedge_\ell} (c \mathbin{\wedge_\ell} \neg c))$,
  - `(RP8)` $(x \mathbin{\vee_\ell} y) \mathbin{\wedge_\ell} (\neg c \mathbin{\wedge_\ell} c) = (\neg x \mathbin{\vee_\ell} (\neg c \mathbin{\wedge_\ell} c)) \mathbin{\wedge_\ell} (y \mathbin{\wedge_\ell} (\neg c \mathbin{\wedge_\ell} c))$,
  - `(RP9)` $(x \mathbin{\vee_\ell} y) \mathbin{\wedge_\ell} (c \mathbin{\vee_\ell} \neg c) = (x \mathbin{\wedge_\ell} (c \mathbin{\vee_\ell} \neg c)) \mathbin{\vee_\ell} (y \mathbin{\wedge_\ell} (c \mathbin{\vee_\ell} \neg c))$,
  - `(RP10)` $(x \mathbin{\vee_\ell} y) \mathbin{\wedge_\ell} (\neg c \mathbin{\vee_\ell} c) = (x \mathbin{\wedge_\ell} (\neg c \mathbin{\vee_\ell} c)) \mathbin{\vee_\ell} (y \mathbin{\wedge_\ell} (\neg c \mathbin{\vee_\ell} c))$,
  - `(RP11)` $((c \mathbin{\wedge_\ell} \neg c) \mathbin{\vee_\ell} y) \mathbin{\wedge_\ell} z = (c \mathbin{\wedge_\ell} \neg c) \mathbin{\vee_\ell} (y \mathbin{\wedge_\ell} z)$,
  - `(RP12)` $((\neg c \mathbin{\wedge_\ell} c) \mathbin{\vee_\ell} y) \mathbin{\wedge_\ell} z = (\neg c \mathbin{\wedge_\ell} c) \mathbin{\vee_\ell} (y \mathbin{\wedge_\ell} z)$.

---

## 2. Valid Closed Identities in CSCL and RPSCL

### Lemma 1 (Validity)
For any two atoms $a, b \in A$:
1. $\mathrm{CSCL} \vdash a \mathbin{\wedge_\ell} (\neg a \mathbin{\vee_\ell} b) = a \mathbin{\wedge_\ell} b$.
2. $\mathrm{RPSCL} \vdash a \mathbin{\wedge_\ell} (\neg a \mathbin{\vee_\ell} b) = (a \mathbin{\wedge_\ell} a) \mathbin{\wedge_\ell} b$.

**Proof.** First, in `CP` extended with the defining equations for $\neg, \mathbin{\wedge_\ell}, \mathbin{\vee_\ell}$:
$$\begin{aligned}
a \mathbin{\wedge_\ell} (\neg a \mathbin{\vee_\ell} b)
&= (T \triangleleft (F \triangleleft a \triangleright T) \triangleright b) \triangleleft a \triangleright F \\
&= \bigl((T \triangleleft F \triangleright b) \triangleleft a \triangleright (T \triangleleft T \triangleright b)\bigr) \triangleleft a \triangleright F && \text{(by CP4)} \\
&= (b \triangleleft a \triangleright T) \triangleleft a \triangleright F. && \text{(by CP2, CP1)}
\end{aligned}$$
1. In `CPcr(A)`, applying `(CPcr1)` with $(x, y, z) = (b, T, F)$ and $c = a$ gives:
   $$(b \triangleleft a \triangleright T) \triangleleft a \triangleright F = b \triangleleft a \triangleright F = a \mathbin{\wedge_\ell} b.$$
2. In `CPrp(A)`, applying `(CPrp1)` with $(x, y, z) = (b, T, F)$ and $c = a$ gives:
   $$(b \triangleleft a \triangleright T) \triangleleft a \triangleright F = (b \triangleleft a \triangleright b) \triangleleft a \triangleright F.$$
   On the other hand, expanding $(a \mathbin{\wedge_\ell} a) \mathbin{\wedge_\ell} b$:
   $$\begin{aligned}
   (a \mathbin{\wedge_\ell} a) \mathbin{\wedge_\ell} b
   &= b \triangleleft (a \triangleleft a \triangleright F) \triangleright F \\
   &= (b \triangleleft a \triangleright F) \triangleleft a \triangleright (b \triangleleft F \triangleright F) && \text{(by CP4)} \\
   &= (b \triangleleft a \triangleright F) \triangleleft a \triangleright F && \text{(by CP2)} \\
   &= (b \triangleleft a \triangleright b) \triangleleft a \triangleright F. && \text{(by CPrp1)}
   \end{aligned}$$
   Thus $\mathrm{RPSCL} \vdash a \mathbin{\wedge_\ell} (\neg a \mathbin{\vee_\ell} b) = (a \mathbin{\wedge_\ell} a) \mathbin{\wedge_\ell} b$. $\square$

---

## 3. The 6-Element Countermodel $O_6$

Define the $\Sigma_{\mathrm{SCL}}(A)$-algebra $O_6$ with carrier $\{0, 1, 2, 3, 4, 5\}$ (the 6-element benzene ortholattice, ordered by $1 < 3 < 2 < 0$ and $1 < 4 < 5 < 0$, with $0 = \top$ and $1 = \bot$):

- Constant interpretation: $\llbracket T \rrbracket := 0$ (hence $\llbracket F \rrbracket = \neg 0 = 1$).
- Atom interpretation: fix distinct $a, b \in A$ and set $\llbracket a \rrbracket := 2$ and $\llbracket c \rrbracket := 3$ for all $c \in A \setminus \{a\}$ (in particular $\llbracket b \rrbracket = 3$).
- Unary negation $\neg$:
  $$\neg 0 = 1, \quad \neg 1 = 0, \quad \neg 2 = 4, \quad \neg 3 = 5, \quad \neg 4 = 2, \quad \neg 5 = 3.$$
- Binary meet $\mathbin{\wedge_\ell}$ (the lattice meet of $O_6$):
  | $\mathbin{\wedge_\ell}$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ |
  |---|---|---|---|---|---|---|
  | **$0$** | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ |
  | **$1$** | $1$ | $1$ | $1$ | $1$ | $1$ | $1$ |
  | **$2$** | $2$ | $1$ | $2$ | $3$ | $1$ | $1$ |
  | **$3$** | $3$ | $1$ | $3$ | $3$ | $1$ | $1$ |
  | **$4$** | $4$ | $1$ | $1$ | $1$ | $4$ | $4$ |
  | **$5$** | $5$ | $1$ | $1$ | $1$ | $4$ | $5$ |

  (The derived join $x \mathbin{\vee_\ell} y := \neg(\neg x \mathbin{\wedge_\ell} \neg y)$ is the lattice join of $O_6$.)

### Lemma 2 (Soundness of $O_6$)
$O_6$ is a model of `EqFSCL`, `Table 4`, `Table 5`, and `RP1`–`RP12` — in fact, all atom-indexed schemes in `Table 4`, `Table 5`, and `RP1`–`RP12` hold for **every** element $c \in O_6$.

**Proof.** It suffices to observe the ortholattice properties of $O_6$ (each verified directly from the tables above and exhaustively by `verify.py`):
- $O_6$ is a bounded lattice with top $0$ and bottom $1$: $\mathbin{\wedge_\ell}$ is associative, commutative, idempotent, has identity $0$ and annihilator $1$; $\mathbin{\vee_\ell}$ is its De Morgan dual (with identity $1$, annihilator $0$), and absorption $x \mathbin{\wedge_\ell} (x \mathbin{\vee_\ell} y) = x$, $x \mathbin{\vee_\ell} (x \mathbin{\wedge_\ell} y) = x$ holds for all $x, y \in O_6$.
  (To check associativity/absorption by hand, note $O_6$ is the Hasse diagram with bottom $1$, top $0$, and two disjoint chains $1 < 3 < 2 < 0$ and $1 < 4 < 5 < 0$, which is indeed a finite lattice: every pair has a unique greatest lower bound given by the table and a unique least upper bound given by $\neg(\neg x \mathbin{\wedge_\ell} \neg y)$.)
- $\neg$ is an order-reversing involution ($\neg\neg x = x$, swapping $0 \leftrightarrow 1$, $2 \leftrightarrow 4$, $3 \leftrightarrow 5$) and satisfies complementation:
  $$c \mathbin{\wedge_\ell} \neg c = 1 = F \qquad \text{and} \qquad c \mathbin{\vee_\ell} \neg c = 0 = T \qquad \text{for all } c \in O_6.$$
  (Check the three pairs: $0 \wedge 1 = 1$, $2 \wedge 4 = 1$, $3 \wedge 5 = 1$; by duality $c \vee \neg c = \neg(\neg c \wedge c) = \neg 1 = 0$.)

Every single axiom now follows immediately for all $c, x, y, z \in O_6$:
- **`EqFSCL`:**
  - `(SCL1)`–`(SCL2)`: hold by definition ($F = \neg 0 = 1$, $x \vee y = \neg(\neg x \wedge \neg y)$).
  - `(SCL3)`–`(SCL7)`: involution, identity $0$, annihilator $1$, associativity.
  - `(SCL8)`: $x \wedge 1 = 1 = \neg x \wedge 1$.
  - `(SCL9)`: $(x \wedge 1) \vee y = 1 \vee y = y = 0 \wedge y = (x \vee 0) \wedge y$.
  - `(SCL10)`: $(x \wedge y) \vee (z \wedge 1) = (x \wedge y) \vee 1 = x \wedge y = (x \vee 1) \wedge (y \vee 1) = (x \vee (z \wedge 1)) \wedge (y \vee (z \wedge 1))$.
- **`Table 4` (`(60)`–`(63)`):**
  - `(60)`–`(61)`: absorption $c \wedge (c \vee x) = c$, $c \vee (c \wedge x) = c$.
  - `(62)`: $c \vee \neg c = 0 = c \vee 0 = c \vee T$.
  - `(63)`: $c \wedge \neg c = 1 = c \wedge 1 = c \wedge F$.
- **`Table 5` (`(64)`–`(71)`):**
  - `(64)`–`(65)`: by absorption and idempotence, $c \wedge (c \vee x) = c = c \wedge c$ and $c \vee (c \wedge x) = c = c \vee c$.
  - `(66)`–`(67)`: $0 \wedge x = x = 1 \vee x$.
  - `(68)`–`(69)`: $1 \wedge x = 1$.
  - `(70)`–`(71)`: $(x \wedge y) \vee 1 = x \wedge y = (x \vee 1) \wedge (y \vee 1)$.
- **`RP1`–`RP12` (`1109.2222v1`, p. 33):**
  - `(RP1)`–`(RP2)`: by absorption, $c \wedge (c \vee x) = c = c \wedge (c \vee y)$ and $c \vee (c \wedge x) = c = c \vee (c \wedge y)$.
  - `(RP3)`–`(RP6)`: same as `(66)`–`(69)`.
  - `(RP7)`–`(RP8)`: $(x \vee y) \wedge 1 = 1 = (\neg x \vee 1) \wedge (y \wedge 1)$.
  - `(RP9)`–`(RP10)`: $(x \vee y) \wedge 0 = x \vee y = (x \wedge 0) \vee (y \wedge 0)$.
  - `(RP11)`–`(RP12)`: $(1 \vee y) \wedge z = y \wedge z = 1 \vee (y \wedge z)$. $\square$

---

## 4. Main Theorem

### Theorem
For every set of atoms $A$ with $|A| \ge 2$:
1. `EqFSCL + Table 4` does **not** axiomatize the closed identities of `CSCL`: $\mathrm{CSCL} \vdash a \mathbin{\wedge_\ell} (\neg a \mathbin{\vee_\ell} b) = a \mathbin{\wedge_\ell} b$, whereas $\mathrm{EqFSCL} + \text{Table 4} \nvdash a \mathbin{\wedge_\ell} (\neg a \mathbin{\vee_\ell} b) = a \mathbin{\wedge_\ell} b$.
2. `EqFSCL + Table 5` (and even the stronger `EqFSCL + RP1–RP12`) does **not** axiomatize the closed identities of `RPSCL`: $\mathrm{RPSCL} \vdash a \mathbin{\wedge_\ell} (\neg a \mathbin{\vee_\ell} b) = (a \mathbin{\wedge_\ell} a) \mathbin{\wedge_\ell} b$, whereas neither $\mathrm{EqFSCL} + \text{Table 5}$ nor $\mathrm{EqFSCL} + \{\text{RP1}, \dots, \text{RP12}\}$ derives it.

**Proof.** Evaluate the three closed $\Sigma_{\mathrm{SCL}}(A)$-terms in $O_6$:
- $\llbracket \neg a \rrbracket = \neg 2 = 4$, $\llbracket \neg a \mathbin{\vee_\ell} b \rrbracket = \neg(\neg 4 \mathbin{\wedge_\ell} \neg 3) = \neg(2 \mathbin{\wedge_\ell} 5) = \neg 1 = 0$, hence
  $$\llbracket a \mathbin{\wedge_\ell} (\neg a \mathbin{\vee_\ell} b) \rrbracket = 2 \mathbin{\wedge_\ell} 0 = 2.$$
- $\llbracket a \mathbin{\wedge_\ell} b \rrbracket = 2 \mathbin{\wedge_\ell} 3 = 3$.
- $\llbracket (a \mathbin{\wedge_\ell} a) \mathbin{\wedge_\ell} b \rrbracket = (2 \mathbin{\wedge_\ell} 2) \mathbin{\wedge_\ell} 3 = 2 \mathbin{\wedge_\ell} 3 = 3$.

Since $2 \neq 3$, soundness of equational logic together with Lemma 2 implies that none of the three axiom systems derives the corresponding identity, while Lemma 1 shows that they hold in `CSCL` and `RPSCL`, respectively. $\square$

*(Remark: In fact, because $O_6$ is a commutative idempotent ortholattice satisfying $x \mathbin{\wedge_\ell} F = F$ and $x \mathbin{\vee_\ell} T = T$, even adding commutativity, idempotence, $x \mathbin{\wedge_\ell} F = F$, and replacing every atom $c \in A$ in `Table 4`, `Table 5`, and `RP1`–`RP12` by an arbitrary variable $x$ still fails to derive either identity. The failure is precisely the failure of the orthomodular law $a \mathbin{\wedge_\ell} (\neg a \mathbin{\vee_\ell} b) = b$ for $b \le a$ in the benzene ortholattice $O_6$.)*

---

## 5. Verification

The companion script [`verify.py`](./verify.py) (zero floats, zero bitwise operators, pure integer `+, -, *` only, AST-audited with `imports == {'ast', 'sys'}`) checks:
1. All 10 axioms of `EqFSCL` (Table 2, plus `(SCL8+10)` and Lemma 1 of `1010.3674v4`) exhaustively over all $6, 36, 216$ tuples in $O_6$.
2. All 4 schemes of `Table 4` (`(60)`–`(63)`), all 8 schemes of `Table 5` (`(64)`–`(71)`), and all 12 schemes `RP1`–`RP12` of `1109.2222v1` exhaustively for **all** $c \in \{0, 1, 2, 3, 4, 5\}$ and all $x, y, z \in O_6$.
3. All ortholattice axioms (commutativity, associativity, idempotence, absorption, involution, `c ∧ ¬c = F`, `c ∨ ¬c = T`, `x ∧ F = F`, `x ∨ T = T`) and the exact lattice Hasse order of $O_6$.
4. The exact evaluation in $O_6$: $\llbracket a \mathbin{\wedge_\ell} (\neg a \mathbin{\vee_\ell} b) \rrbracket = 2 \neq 3 = \llbracket a \mathbin{\wedge_\ell} b \rrbracket = \llbracket (a \mathbin{\wedge_\ell} a) \mathbin{\wedge_\ell} b \rrbracket$.
5. Formal step-by-step verification of the `CP`, `CPcr`, and `CPrp` derivations in Lemma 1 using exact evaluation trees (`se`), plus non-equivalence in `FSCL` (`se` trees distinct) and exact equivalence under `cr`- and `rp`-basic-form normalizers.
