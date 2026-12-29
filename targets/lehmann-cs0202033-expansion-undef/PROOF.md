# Theorem: Soundness of Property (E) Without Definability of Unions (`arXiv:cs/0202033v1`)

This settles the open question posed by Daniel Lehmann in *The logical meaning of Expansion*, `arXiv:cs/0202033v1` (August 6, 1999; submitted to arXiv Feb 2002), `main.tex:L183–184`:

> *"we shall assume that the union of two definable sets is definable. ... The question of whether the result holds without this assumption is open."*

**Answer: YES.** Theorem `the:sound` (`main.tex:L453–465`) holds **unconditionally without** assuming that the union of two definable sets of models is definable. Consequently, Theorem `the:completeness` (`L299–310`) and Theorem `the:sound` (`L453–465`) together give an exact equivalence without any definability-of-unions assumption.

We also record two companion structural facts:
- **Proposition 1 (Why Lehmann's proof got stuck):** Lehmann's intermediate lemma `le:dist` (Distributivity, `main.tex:L372–376`) **does fail** without definability of unions (both allowing $f(X) = \emptyset$ for $X \neq \emptyset$, as in our 5-model `Ex1`, and even if non-emptiness is required), as witnessed by an explicit 5-model system (`Ex1`). Our proof bypasses `le:dist` completely.
- **Proposition 2 (Exact role of `eq:incfhatbar`):** The hypothesis $f(X) \subseteq f(\widehat{\overline{X}})$ (`main.tex:L460`, `eq:incfhatbar`) **cannot** be dropped when definability of unions is omitted: an explicit 4-model strict partial order (`Ex2`) satisfies Contraction, Coherence, Local Monotonicity, Expansion, and Definability Preservation, yet violates property `(E)`.

---

## 1. Main Theorem (Strengthened Theorem `the:sound`)

Let $\cM$ be an arbitrary set of models, $\cL$ an arbitrary set of formulas, and $\models\;\subseteq \cM \times \cL$ an arbitrary satisfaction relation. For $A \subseteq \cL$ and $X \subseteq \cM$, write (following `cs/0202018:L213–215` and `cs/0202033`):
$$\widehat{A} = \mathrm{Mod}(A) := \{m \in \cM \mid \forall a \in A,\; m \models a\}, \qquad \overline{X} := \{a \in \cL \mid \forall m \in X,\; m \models a\}.$$
Note that $A \mapsto \widehat{A}$ and $X \mapsto \overline{X}$ form an antitone Galois connection:
$A \subseteq \overline{\widehat{A}}$, $X \subseteq \widehat{\overline{X}}$, $\widehat{A \cup B} = \widehat{A} \cap \widehat{B}$, $\overline{X \cup Y} = \overline{X} \cap \overline{Y}$, and both maps reverse inclusions (`cs/0202018:L221–238`).

Let $f : 2^{\cM} \to 2^{\cM}$ be a choice function (note `main.tex:L458` writes $f : \cM \longrightarrow \cM$ as a typographical shorthand for $f : 2^{\cM} \longrightarrow 2^{\cM}$, matching `cs/0202018:L604` and `main.tex:L460`) satisfying:
1. **Definability preservation:** for every $A \subseteq \cL$, $f(\widehat{A})$ is definable, i.e., $f(\widehat{A}) = \widehat{\overline{f(\widehat{A})}}$ (`cs/0202018:L1268–1272`).
2. **Contraction:** $f(X) \subseteq X$ for all $X \subseteq \cM$ (`cs/0202018:L645`).
3. **Coherence (Sen's $\alpha$):** $X \subseteq Y \Rightarrow X \cap f(Y) \subseteq f(X)$ for all $X, Y \subseteq \cM$ (`cs/0202018:L661`).
4. **Local Monotonicity (Aizerman):** $f(X) \subseteq Y \subseteq X \Rightarrow f(Y) \subseteq f(X)$ for all $X, Y \subseteq \cM$ (`cs/0202018:L692–693`).
5. **Expansion (Sen's $\gamma$):** $f(X) \cap f(Y) \subseteq f(X \cup Y)$ for all $X, Y \subseteq \cM$ (`main.tex:L140`).
6. **Closure monotonicity (`eq:incfhatbar`):** $f(X) \subseteq f(\widehat{\overline{X}})$ for all $X \subseteq \cM$ (`main.tex:L336, L460`).

Define $\cC : 2^{\cL} \to 2^{\cL}$ by $\cC(A) := \overline{f(\widehat{A})}$.

**Theorem.** *Without assuming that the union of two definable sets of models is definable (and without any finiteness, compactness, or non-emptiness assumption), $\cC$ satisfies Inclusion, Idempotence, Cautious Monotonicity, Conditional Monotonicity, Threshold Monotonicity, and property* **`(E)`**:
$$\forall A, B \subseteq \cL, \qquad \cC\!\left(\bigcap_{F \supseteq A \text{ or } F \supseteq B} \cC(F)\right) \subseteq \cC(\cC(A), \cC(B)).$$
*(Here $\cC(\cC(A), \cC(B))$ denotes $\cC(\cC(A) \cup \cC(B))$, matching `main.tex:L233, L443, L448`.)*

### Proof

**First five properties.** Definability preservation implies $f(\widehat{A}) = \widehat{\cC(A)}$ for all $A \subseteq \cL$ (`cs/0202018:L1264–1273`, `main.tex:L345`). As proved in `cs/0202018` Theorem `the:main` (`L1244–1334`), Contraction, Coherence, Local Monotonicity, and Definability Preservation alone imply Inclusion, Idempotence, Cautious Monotonicity, Conditional Monotonicity, and Threshold Monotonicity, with no assumption on unions of definable sets.

**Property `(E)`.** Fix arbitrary $A, B \subseteq \cL$, and set
$$K := \bigcap_{F \supseteq A \text{ or } F \supseteq B} \cC(F).$$
Note the index family $\{F \subseteq \cL \mid F \supseteq A \text{ or } F \supseteq B\}$ is non-empty (it contains $A$ and $B$). Define the subset of self-selected models
$$G := \{m \in \cM \mid m \in f(\{m\})\}$$
and set
$$X := (\widehat{A} \cup \widehat{B}) \cap G \;\subseteq\; \cM.$$

- **Step 1 ($f(Y) \subseteq G$ for every $Y \subseteq \cM$).** Let $m \in f(Y)$. By Contraction, $m \in Y$, so $\{m\} \subseteq Y$. By Coherence, $m \in \{m\} \cap f(Y) \subseteq f(\{m\})$, hence $m \in G$.

- **Step 2 ($\overline{X} = K$).**
  - *($\overline{X} \subseteq K$):* Take any $a \in \overline{X}$ and any $F \subseteq \cL$ with $F \supseteq A$ or $F \supseteq B$. By antitonicity of $\widehat{(\cdot)}$, we have $\widehat{F} \subseteq \widehat{A}$ or $\widehat{F} \subseteq \widehat{B}$, hence $\widehat{F} \subseteq \widehat{A} \cup \widehat{B}$. By Contraction and Step 1, $f(\widehat{F}) \subseteq \widehat{F} \cap G \subseteq (\widehat{A} \cup \widehat{B}) \cap G = X$. Since $a$ holds in every model of $X$, $a$ holds in every model of $f(\widehat{F})$, i.e., $a \in \overline{f(\widehat{F})} = \cC(F)$. As $F$ was arbitrary, $a \in K$.
  - *($K \subseteq \overline{X}$):* Take any $a \in K$ and any $m \in X$. Since $m \in \widehat{A} \cup \widehat{B}$, letting $F_m := \overline{\{m\}} \subseteq \cL$, we have either $A \subseteq F_m$ (if $m \in \widehat{A}$) or $B \subseteq F_m$ (if $m \in \widehat{B}$). Hence $a \in \cC(F_m) = \overline{f(\widehat{F_m})}$. On the other hand, since $m \in G$, we have $m \in f(\{m\})$, and applying (`eq:incfhatbar`) to $\{m\}$ yields $f(\{m\}) \subseteq f(\widehat{\overline{\{m\}}}) = f(\widehat{F_m})$. Thus $m \in f(\widehat{F_m})$, so $m \models a$. As $m \in X$ was arbitrary, $a \in \overline{X}$.

  Therefore $\overline{X} = K$, and in particular $\widehat{\overline{X}} = \widehat{K}$.

- **Step 3 ($f(\widehat{A} \cup \widehat{B}) \subseteq f(X)$).** By Contraction and Step 1, $f(\widehat{A} \cup \widehat{B}) \subseteq (\widehat{A} \cup \widehat{B}) \cap G = X$. Since $X \subseteq \widehat{A} \cup \widehat{B}$, Coherence yields
  $$f(\widehat{A} \cup \widehat{B}) = X \cap f(\widehat{A} \cup \widehat{B}) \subseteq f(X).$$

- **Step 4 (Final chain).** Using Definability Preservation (`L345`), $\widehat{\cC(A)} = f(\widehat{A})$ and $\widehat{\cC(B)} = f(\widehat{B})$, so
  $$\mathrm{Mod}(\cC(A) \cup \cC(B)) = \widehat{\cC(A)} \cap \widehat{\cC(B)} = f(\widehat{A}) \cap f(\widehat{B}).$$
  Chaining Contraction, Expansion, Step 3, (`eq:incfhatbar`) applied to $X$, and Step 2 gives:
  $$f\bigl(\mathrm{Mod}(\cC(A) \cup \cC(B))\bigr) \;\stackrel{\text{Contr.}}{\subseteq}\; f(\widehat{A}) \cap f(\widehat{B}) \;\stackrel{\text{Exp.}}{\subseteq}\; f(\widehat{A} \cup \widehat{B}) \;\stackrel{\text{Step 3}}{\subseteq}\; f(X) \;\stackrel{\text{(\ref{eq:incfhatbar})}}{\subseteq}\; f(\widehat{\overline{X}}) \;\stackrel{\text{Step 2}}{=}\; f(\widehat{K}).$$
  Since $\overline{(\cdot)}$ reverses inclusions, applying $\overline{(\cdot)}$ to both ends yields
  $$\cC(K) = \overline{f(\widehat{K})} \subseteq \overline{f\bigl(\mathrm{Mod}(\cC(A) \cup \cC(B))\bigr)} = \cC(\cC(A), \cC(B)).$$

*(Edge-case check: every step holds verbatim when $X = \emptyset$, $\cM = \emptyset$, $\cL = \emptyset$, or $f(\widehat{A}) = \emptyset$; in particular, $\overline{\emptyset} = \cL$ and $f(\emptyset) = \emptyset$ by Contraction. No Axiom of Choice is used.)*

*(Remark on non-emptiness: if one additionally assumes $f(Y) \neq \emptyset$ for all $Y \neq \emptyset$, then $G = \cM$ and $X = \widehat{A} \cup \widehat{B}$, so Step 2 gives $\overline{\widehat{A}} \cap \overline{\widehat{B}} = K$ directly; note, however, that `Lemma le:dist` can still fail even under non-emptiness — e.g., take $\cM = \{m_1, m_1', m_2, m_2', m_3\}$, $\cL = \{a, b, c, d, e\}$, $m_1 \models \{a,c,e\}$, $m_1' \models \{a,d\}$, $m_2 \models \{b,c,e\}$, $m_2' \models \{b,d\}$, $m_3 \models \{e\}$, with strict partial order $\{m_1, m_2, m_3\} \prec \{m_1', m_2'\}$, which satisfies all six axioms plus non-emptiness and `(E)`, yet has $c \in \cC(\{a\}) \cap \cC(\{b\}) = \{c, e\}$ and $c \notin \cC(\emptyset) = \{e\}$.)* $\square$

---

## 2. Companion Propositions (Why the Assumption Appeared)

### Proposition 1 (`Lemma le:dist` Fails Without Definability of Unions)

Take $\cM = \{m_1, m_1', m_2, m_2', m_3\}$, $\cL = \{a, b, c, d\}$, with satisfaction table:
- $m_1 \models \{a, c, d\}$, $\quad m_1' \models \{a\}$,
- $m_2 \models \{b, c, d\}$, $\quad m_2' \models \{b\}$,
- $m_3 \models \{d\}$.

Set $G := \{m_1, m_2, m_3\}$ and define $f(Y) := Y \cap G$ for all $Y \subseteq \cM$.
1. Contraction ($Y \cap G \subseteq Y$), Coherence ($Y_1 \subseteq Y_2 \Rightarrow Y_1 \cap (Y_2 \cap G) = Y_1 \cap G$), Local Monotonicity ($Y_1 \cap G \subseteq Y_2 \subseteq Y_1 \Rightarrow Y_2 \cap G = Y_1 \cap G$), Expansion ($(Y_1 \cap G) \cap (Y_2 \cap G) \subseteq (Y_1 \cup Y_2) \cap G$), and (`eq:incfhatbar`) ($Y \subseteq \widehat{\overline{Y}} \Rightarrow Y \cap G \subseteq \widehat{\overline{Y}} \cap G$) all hold trivially.
2. Definability preservation holds for every definable set (checked exhaustively over all $2^4 = 16$ subsets $A \subseteq \cL$ in [verify.py](verify.py)); e.g., $f(\widehat{\emptyset}) = G = \widehat{\{d\}}$, $f(\widehat{\{a\}}) = \{m_1\} = \widehat{\{a, c\}}$, $f(\widehat{\{b\}}) = \{m_2\} = \widehat{\{b, c\}}$.
3. Union of two definable sets is **not** definable: $\widehat{\{a\}} \cup \widehat{\{b\}} = \{m_1, m_1', m_2, m_2'\}$ satisfies $\overline{\{m_1, m_1', m_2, m_2'\}} = \emptyset$, whose model set is $\cM \ni m_3$.
4. **Distributivity (`Lemma le:dist`, `main.tex:L372–376`) fails** for $A = \{a\}, B = \{b\}$:
   $\cC(\{a\}) = \{a, c, d\}$ and $\cC(\{b\}) = \{b, c, d\}$, so $c \in \cC(\{a\}) \cap \cC(\{b\})$, whereas $\overline{\widehat{\{a\}}} \cap \overline{\widehat{\{b\}}} = \{a\} \cap \{b\} = \emptyset$ and $\cC(\emptyset) = \overline{G} = \{d\} \not\ni c$.
5. **Property `(E)` still holds** for all $16 \times 16 = 256$ pairs $(A, B)$ (in particular, for $A = \{a\}, B = \{b\}$, $K = \{c, d\}$, $\cC(K) = \{c, d\} \subseteq \cL = \cC(\cC(\{a\}), \cC(\{b\}))$).

### Proposition 2 (`eq:incfhatbar` Is Necessary Without Definability of Unions)

Take $\cM = \{m_1, m_2, m_3, m_4\}$, $\cL = \{a, b, c\}$, with:
- $m_1 \models \{a\}$, $\quad m_2 \models \{b\}$, $\quad m_3 \models \{a, b\}$, $\quad m_4 \models \{c\}$.

Define the strict partial order $\prec$ by $m_4 \prec m_1$, $m_4 \prec m_2$, $m_4 \prec m_3$ (no other pairs), and set $f(Y) := \min_{\prec}(Y)$ (note $f(Y) \neq \emptyset$ for all $Y \neq \emptyset$).
1. Since $\prec$ is a strict partial order on a finite set, $f$ satisfies Contraction, Coherence, Local Monotonicity, and Expansion.
2. Definability preservation holds: $f(\widehat{\emptyset}) = \{m_4\} = \widehat{\{c\}}$, and $f(\widehat{A}) = \widehat{A}$ for every non-empty $A \subseteq \cL$.
3. (`eq:incfhatbar`) fails for $Y = \{m_1, m_2, m_3\}$ since $f(Y) = Y$ while $\widehat{\overline{Y}} = \cM$ and $f(\cM) = \{m_4\}$.
4. **Property `(E)` fails** for $A = \{a\}, B = \{b\}$: $\cC(\{a\}) = \{a\}$ and $\cC(\{b\}) = \{b\}$, so $K = \bigcap_{F \supseteq \{a\} \text{ or } F \supseteq \{b\}} \cC(F) = \{a\} \cap \{b\} = \emptyset$ and $\cC(K) = \cC(\emptyset) = \{c\}$, whereas $\cC(\cC(\{a\}), \cC(\{b\})) = \cC(\{a, b\}) = \overline{\{m_3\}} = \{a, b\} \not\ni c$.

---

## 3. Verification

[verify.py](verify.py) is a zero-import, zero-float, zero-division exact verifier that checks:
1. Proposition 1 (`Ex1`): all 6 axioms hold over all $2^5 = 32$ subsets of $\cM$ and $2^4 = 16$ subsets of $\cL$, union-definability fails, `Lemma le:dist` fails, and all 5 base properties plus `(E)` hold for all 256 pairs $(A, B)$.
2. Proposition 2 (`Ex2`): Contraction, Coherence, Local Monotonicity, Expansion, Definability Preservation, and non-emptiness hold, `eq:incfhatbar` fails, and `(E)` fails at $A = \{a\}, B = \{b\}$.
3. Exhaustive check across all 20 (up to symmetry) 3-model, 2-formula satisfaction tables with all 8 subset-restriction choice functions $f_G(Y) = Y \cap G$ and all 19 strict partial orders (`total=540`, `valid_hyp=79`), confirming Steps 1–4, the 5 base properties, and property `(E)` hold on every valid instance with zero exceptions.
