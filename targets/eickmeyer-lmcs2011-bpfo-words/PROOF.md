# Negative Resolution: $\mathrm{BPFO}$ Cannot Be Derandomised on Ordered Word Models

## Main Result

We resolve in the **negative** the open problem of Kord Eickmeyer and Martin Grohe (*Randomisation and Derandomisation in Descriptive Complexity Theory*, *Logical Methods in Computer Science* **7**(3:14), 2011, §7, p. 23):

> *"A natural next step would be to prove whether BPFO can be derandomised on word models or not."*

Over every finite alphabet $\Sigma$ with $|\Sigma| \ge 2$ — and likewise on ordered binary word structures with a single unary predicate $\tau_{\mathrm{bin}} = \{\le, P\}$ — bounded-error random first-order logic $\mathrm{BPFO}$ **cannot** be derandomised to $\mathrm{FO}$. In fact, using only a **single ternary random relation** $R$, even the one-sided error fragments $\mathrm{RFO}$ and $\mathrm{co\text{-}RFO}$ escape monadic second-order logic $\mathrm{MSO}$ (all regular languages) and indeed the context-free languages:

- **Theorem 1 (Six-Letter Matrix Counter Separation).** Over $\Sigma_6 = \{0, 1, 2, 3, r, b\}$ with vocabulary $\tau_6 = \{\le, P_0, P_1, P_2, P_3, P_r, P_b\}$, there is an explicit base-$4$ matrix counter language $L_{\mathrm{mat}} \subseteq \Sigma_6^+$ and an explicit sentence $\phi_{\mathrm{mat}} \in \mathrm{FO}[\tau_6 \cup \{R\}]$ (with $R$ ternary) that has a $(0, 2/3]$-gap on all finite $\tau_6$-structures and defines $L_{\mathrm{mat}}$ on finite word models, while $L_{\mathrm{mat}}$ is neither regular nor context-free. Hence
  $$\mathrm{RFO}[\tau_6] \not\subseteq \mathrm{MSO}[\tau_6] \quad\text{and}\quad \mathrm{co\text{-}RFO}[\tau_6] \not\subseteq \mathrm{MSO}[\tau_6].$$
  In particular, $\mathrm{FO}[\tau_6] \subsetneq \mathrm{RFO}[\tau_6] \subseteq \mathrm{BPFO}[\tau_6]$ on finite word models.

- **Theorem 2 (Sharpness to Every Alphabet $|\Sigma| \ge 2$ and Single-Predicate Binary Words).** Via a star-free prefix-free encoding $\mathrm{enc} : \Sigma_6^+ \to \{0, 1\}^+$, the encoded language $L_{\mathrm{mat}}^{(2)} := \mathrm{enc}(L_{\mathrm{mat}}) \subseteq \{0, 1\}^+$ is definable in $\mathrm{RFO}$ (with a single ternary random relation $R$) both over $\tau_{\{0,1\}} = \{\le, P_0, P_1\}$ and over the single-predicate binary word vocabulary $\tau_{\mathrm{bin}} = \{\le, P\}$, while $L_{\mathrm{mat}}^{(2)}$ is neither regular nor context-free. Consequently, for every finite alphabet $\Sigma$ with $|\Sigma| \ge 2$,
  $$\mathrm{RFO}[\tau_\Sigma] \not\subseteq \mathrm{MSO}[\tau_\Sigma] \quad\text{and}\quad \mathrm{co\text{-}RFO}[\tau_\Sigma] \not\subseteq \mathrm{MSO}[\tau_\Sigma],$$
  so $\mathrm{BPFO}$ cannot be derandomised on ordered word models over $\Sigma$.

---

## 1. Preliminaries and Exact Definitions

We follow the exact definitions of Eickmeyer and Grohe (*LMCS* **7**(3:14), 2011, §§2–3).

1. **Structures and word models.** A *vocabulary* $\tau$ is a finite set of relation symbols of fixed arities. A finite $\tau$-structure $A$ consists of a finite universe $V(A)$ and an interpretation $S(A) \subseteq V(A)^k$ for each $k$-ary $S \in \tau$. For a finite alphabet $\Sigma$, let $\tau_\Sigma := \{\le\} \cup \{P_a : a \in \Sigma\}$, where $\le$ is binary and each $P_a$ is unary. A *(finite, nonempty) ordered word model* over $\Sigma$ representing a word $w = a_0 a_1 \cdots a_{n-1} \in \Sigma^+$ ($n \ge 1$) is the $\tau_\Sigma$-structure with universe $V(w) = \{0, 1, \dots, n - 1\}$, $\le(w) = \{(i, j) : 0 \le i \le j < n\}$, and $P_a(w) = \{i \in V(w) : a_i = a\}$ for each $a \in \Sigma$. On binary words $\{0, 1\}^+$, we also consider the single-predicate vocabulary $\tau_{\mathrm{bin}} = \{\le, P\}$, where $P(u) = \{i : u_i = 1\}$ and $V(u) \setminus P(u) = \{i : u_i = 0\}$.

2. **Randomised first-order logic ($\mathrm{RFO}$, $\mathrm{co\text{-}RFO}$, $\mathrm{BPFO}$).** Let $\tau$ and $\rho$ be disjoint relational vocabularies. For any finite $\tau$-structure $A$, let $\mathcal{X}(A, \rho)$ denote the set of all $(\tau \cup \rho)$-expansions of $A$, equipped with the uniform probability distribution: independently for each $k$-ary $R \in \rho$ and each tuple $\bar{a} \in V(A)^k$, we include $\bar{a} \in R(X)$ with probability $1/2$.
   For $0 \le \alpha \le \beta \le 1$, a sentence $\phi \in \mathrm{FO}[\tau \cup \rho]$ has an *$(\alpha, \beta]$-gap* if for every finite $\tau$-structure $A$,
   $$\Pr_{X \in \mathcal{X}(A, \rho)}(X \models \phi) \le \alpha \qquad\text{or}\qquad \Pr_{X \in \mathcal{X}(A, \rho)}(X \models \phi) > \beta,$$
   and it defines the Boolean query $Q_\phi := \{A : \Pr_{X \in \mathcal{X}(A, \rho)}(X \models \phi) > \beta\}$. Following Definition 3.1 of Eickmeyer and Grohe (2011),
   $$\mathrm{RFO} := \mathrm{P}_{(0, 2/3]}\mathrm{FO}, \qquad \mathrm{BPFO} := \mathrm{P}_{(1/3, 2/3]}\mathrm{FO}, \qquad \mathrm{co\text{-}RFO} := \mathrm{P}_{[1/3, 1)}\mathrm{FO},$$
   where $\mathrm{P}_{[1/3, 1)}\mathrm{FO}$ requires $\Pr(X \models \phi) < 1/3$ or $\Pr(X \models \phi) = 1$, and accepts when $\Pr(X \models \phi) = 1$. Clearly $\mathrm{RFO} \subseteq \mathrm{BPFO}$ and $\mathrm{co\text{-}RFO} \subseteq \mathrm{BPFO}$ (for $\neg\phi$ when $\phi \in \mathrm{RFO}$, $\Pr(X \models \neg\phi) = 1$ or $< 1/3$, so $\neg\phi \in \mathrm{co\text{-}RFO}$).

3. **Convention invariance.** In Eickmeyer and Grohe (§2.1), $\le$ is a built-in linear order on every $\tau_\Sigma$-structure. Because our formulas explicitly include a deterministic first-order guard $\psi_{\mathrm{word}}$ checking that $V(A) \neq \emptyset$, that $\le$ is a linear order, and that $(P_a)_{a \in \Sigma}$ partition $V(A)$, every sentence constructed below satisfies the $(0, 2/3]$-gap condition on **all** finite $\tau_\Sigma$-structures — whether $\le$ is built-in or an ordinary binary relation, whether $(P_a)$ are required to partition $V(A)$, and even if the empty structure is admitted.

4. **Classical word-model characterisations.** By the Büchi–Elgot–Trakhtenbrot theorem, a language $L \subseteq \Sigma^+$ is definable on word models in $\mathrm{MSO}[\tau_\Sigma]$ if and only if $L$ is regular. By McNaughton–Papert and Schützenberger, $\mathrm{FO}[\tau_\Sigma]$ defines precisely the star-free regular languages, so $\mathrm{FO}[\tau_\Sigma] \subsetneq \mathrm{MSO}[\tau_\Sigma] = \mathrm{REG}$.

---

## 2. The Base-4 Matrix Counter Language $L_{\mathrm{mat}}$

Let $\Sigma_6 := \{0, 1, 2, 3, r, b\}$, where $r$ is a *row separator* and $b$ is a *block separator*. For every integer $m \ge 1$, define a word $w_m \in \Sigma_6^+$ as follows:

- For each integer $t \in \{0, 1, \dots, 4^{m^2} - 1\}$, let $(d_{t, 0}, d_{t, 1}, \dots, d_{t, m^2 - 1}) \in \{0, 1, 2, 3\}^{m^2}$ be the unique $m^2$-digit base-$4$ representation of $t$ in **least-significant-digit-first** (left-to-right) order, so that
  $$t = \sum_{i=0}^{m^2 - 1} d_{t, i}\, 4^i.$$
- Partition these $m^2$ digits into $m$ consecutive rows of length $m$: for each $j \in \{0, \dots, m - 1\}$, set
  $$\mathrm{row}_{t, j} := d_{t, jm}\, d_{t, jm + 1} \cdots d_{t, jm + m - 1} \in \{0, 1, 2, 3\}^m,$$
  and form the $m \times m$ matrix block separated by $r$:
  $$M_t := \mathrm{row}_{t, 0} \, r \, \mathrm{row}_{t, 1} \, r \cdots r \, \mathrm{row}_{t, m-1} \in \{0, 1, 2, 3, r\}^{m^2 + m - 1}.$$
  (For $m = 1$, there are $m - 1 = 0$ occurrences of $r$, so $M_t = d_{t, 0} \in \{0, 1, 2, 3\}$.)
- Concatenate all $4^{m^2}$ blocks separated by $b$:
  $$w_m := M_0 \, b \, M_1 \, b \, M_2 \, b \cdots b \, M_{4^{m^2} - 1}.$$

Define the language
$$L_{\mathrm{mat}} := \{w_m : m \ge 1\} \subseteq \Sigma_6^+.$$

For example, for $m = 1$ we have $w_1 = \texttt{0b1b2b3}$ of length $7$, and for $m = 2$ we have $w_2 = \texttt{00r00b10r00b20r00b30r00b01r00b}\cdots\texttt{b33r33}$ consisting of $256$ blocks.

**Exact length of $w_m$.** Each of the $4^{m^2}$ blocks $M_t$ has $m^2$ digits and $m - 1$ row separators $r$, and there are $4^{m^2} - 1$ block separators $b$. Hence
$$n_m := |w_m| = 4^{m^2}(m^2 + m - 1) + (4^{m^2} - 1) = (m^2 + m)\, 4^{m^2} - 1.$$

Why base $4$ and $m \times m$ matrices? A single order-preserving bijection between two $m$-element sets is specified by $m^2$ random bits and therefore appears in a random slice $R(y, \cdot, \cdot)$ with probability $2^{-m^2}$. Because $w_m$ has length $n_m = \Theta(m^2 \cdot 4^{m^2}) = \Theta(m^2 \cdot 2^{2m^2}) \gg 2^{m^2}$, scanning over all $n_m$ positions $y \in V(w_m)$ gives exponentially many independent trials to witness every $m \times m$ row-matching and column-matching bijection needed to verify the entire base-$4$ counter.

### Lemma 1 (Sparse Length Gap Implies Non-Regularity and Non-Context-Freeness)

Let $L \subseteq \Sigma^+$ be any language whose length set $\Lambda(L) := \{|u| : u \in L\}$ is infinite and consists of strictly increasing integers $L_1 < L_2 < L_3 < \cdots$ satisfying $L_{m+1} > 2 L_m$ for every $m \ge 1$. Then $L$ is neither regular nor context-free.

In particular, $L_{\mathrm{mat}}$ is neither regular nor context-free, so $L_{\mathrm{mat}} \notin \mathrm{MSO}[\tau_6]$ and $L_{\mathrm{mat}} \notin \mathrm{FO}[\tau_6]$.

*Proof.* Suppose for contradiction that $L$ is context-free (which includes all regular languages). By the Pumping Lemma for context-free languages, there exists an integer $p \ge 1$ such that every word $u \in L$ with $|u| \ge p$ admits a decomposition $u = s v x y z$ with $|v y| \ge 1$, $|v x y| \le p$, and $s v^2 x y^2 z \in L$. Since $L_1 < L_2 < \cdots$ is strictly increasing, we may choose $m \ge 1$ with $L_m \ge p$ and pick a word $u \in L$ with $|u| = L_m$. Pumping gives $u' := s v^2 x y^2 z \in L$ of length
$$|u'| = L_m + |v y|.$$
Since $1 \le |v y| \le |v x y| \le p \le L_m$, we obtain
$$L_m < |u'| \le 2 L_m < L_{m+1},$$
contradicting that $\Lambda(L)$ contains no integer strictly between $L_m$ and $L_{m+1}$.

For $L_{\mathrm{mat}}$, $\Lambda(L_{\mathrm{mat}}) = \{n_m : m \ge 1\}$ is strictly increasing because for every $m \ge 1$,
$$\begin{aligned}
n_{m+1} &= \bigl((m+1)^2 + (m+1)\bigr)\, 4^{(m+1)^2} - 1 \\
&= \bigl((m+1)^2 + (m+1)\bigr)\, 4^{2m+1}\, 4^{m^2} - 1 \\
&> (m^2 + m) \cdot 64 \cdot 4^{m^2} - 1 \\
&> 2(m^2 + m)\, 4^{m^2} - 2 = 2 n_m,
\end{aligned}$$
using $4^{2m+1} \ge 4^3 = 64$. Thus $L_{\mathrm{mat}}$ is neither regular nor context-free. By the Büchi–Elgot–Trakhtenbrot theorem, $L_{\mathrm{mat}} \notin \mathrm{MSO}[\tau_6]$, and hence $L_{\mathrm{mat}} \notin \mathrm{FO}[\tau_6]$. $\square$

---

## 3. The $\mathrm{FO}[\tau_6 \cup \{R\}]$-Sentence $\phi_{\mathrm{mat}}$

Let $\rho = \{R\}$ consist of a single ternary relation symbol $R$. We construct a sentence $\phi_{\mathrm{mat}} \in \mathrm{FO}[\tau_6 \cup \{R\}]$ as a conjunction of four explicit first-order components:
$$\phi_{\mathrm{mat}} := \psi_{\mathrm{word}} \land \psi_{\mathrm{syn}} \land \psi_{\mathrm{init}} \land \psi_{\mathrm{step}}.$$

### 3.1. Word-Model Guard $\psi_{\mathrm{word}}$

$$\begin{aligned}
\psi_{\mathrm{word}} :=\; &\exists x\,(x = x) \;\land\; \forall x\,(x \le x) \;\land\; \forall x \forall y\,((x \le y \land y \le x) \to x = y) \\
&\land\; \forall x \forall y \forall z\,((x \le y \land y \le z) \to x \le z) \;\land\; \forall x \forall y\,(x \le y \lor y \le x) \\
&\land\; \forall x\,\bigvee_{a \in \Sigma_6} P_a(x) \;\land\; \forall x\,\bigwedge_{\substack{a, c \in \Sigma_6 \\ a \neq c}} \neg(P_a(x) \land P_c(x)).
\end{aligned}$$
A finite $\tau_6$-structure $A$ satisfies $\psi_{\mathrm{word}}$ if and only if $A$ is isomorphic to the ordered word model of a unique nonempty word $w \in \Sigma_6^+$.

### 3.2. First-Order Structural Abbreviations

Under $\psi_{\mathrm{word}}$, abbreviate $x < y := (x \le y \land x \neq y)$ and define the $\mathrm{FO}[\tau_6]$-formulas:
$$\begin{aligned}
\mathrm{Dig}(x) &:=\; P_0(x) \lor P_1(x) \lor P_2(x) \lor P_3(x), \\
\mathrm{Sep}(x) &:=\; P_r(x) \lor P_b(x), \\
\mathrm{Min}(x) &:=\; \forall z\,(x \le z), \qquad \mathrm{Max}(x) :=\; \forall z\,(z \le x), \\
\mathrm{Succ}(x, y) &:=\; (x < y) \land \neg\exists z\,(x < z \land z < y), \\
\mathrm{SameBlock}(x, y) &:=\; \neg P_b(x) \land \neg P_b(y) \land \neg\exists s\,\bigl(P_b(s) \land ((x < s \land s < y) \lor (y < s \land s < x))\bigr), \\
\mathrm{SameRow}(x, y) &:=\; \mathrm{Dig}(x) \land \mathrm{Dig}(y) \land \neg\exists s\,\bigl(\mathrm{Sep}(s) \land ((x < s \land s < y) \lor (y < s \land s < x))\bigr), \\
\mathrm{RowHead}(x) &:=\; \mathrm{Dig}(x) \land \bigl(\mathrm{Min}(x) \lor \exists s\,(\mathrm{Sep}(s) \land \mathrm{Succ}(s, x))\bigr), \\
\mathrm{RowHead}_u(x) &:=\; \mathrm{SameBlock}(u, x) \land \mathrm{RowHead}(x), \\
\mathrm{BlockHead}(x) &:=\; \mathrm{Dig}(x) \land \bigl(\mathrm{Min}(x) \lor \exists s\,(P_b(s) \land \mathrm{Succ}(s, x))\bigr), \\
\mathrm{NextBlock}(u, v) &:=\; \mathrm{BlockHead}(u) \land \mathrm{BlockHead}(v) \land (u < v) \\
&\qquad \land\; \exists s\,\Bigl(P_b(s) \land u < s \land s < v \land \neg\exists s'\,\bigl(P_b(s') \land u < s' \land s' < v \land s' \neq s\bigr)\Bigr), \\
\mathrm{CarryIn}(u, x) &:=\; \forall w\,\bigl((\mathrm{SameBlock}(u, w) \land \mathrm{Dig}(w) \land w < x) \to P_3(w)\bigr), \\
\mathrm{IncRule}(u, x, x') &:=\; \Bigl(\mathrm{CarryIn}(u, x) \to \bigl((P_0(x)\land P_1(x')) \lor (P_1(x)\land P_2(x')) \lor (P_2(x)\land P_3(x')) \lor (P_3(x)\land P_0(x'))\bigr)\Bigr) \\
&\qquad \land\; \Bigl(\neg\mathrm{CarryIn}(u, x) \to \bigl((P_0(x)\land P_0(x')) \lor (P_1(x)\land P_1(x')) \lor (P_2(x)\land P_2(x')) \lor (P_3(x)\land P_3(x'))\bigr)\Bigr).
\end{aligned}$$

### 3.3. Deterministic Syntax Guard $\psi_{\mathrm{syn}}$

Let $\psi_{\mathrm{syn}} \in \mathrm{FO}[\tau_6]$ be the conjunction of the following five sentences:
1. $\forall x\,(\mathrm{Min}(x) \to \mathrm{Dig}(x)) \land \forall x\,(\mathrm{Max}(x) \to \mathrm{Dig}(x))$ (word starts and ends with a digit);
2. $\forall x \forall y\,(\mathrm{Succ}(x, y) \to \neg(\mathrm{Sep}(x) \land \mathrm{Sep}(y)))$ (no two adjacent separators);
3. $\forall u \forall x\,((\mathrm{Min}(u) \land \mathrm{SameBlock}(u, x) \land \mathrm{Dig}(x)) \to P_0(x))$ (every digit in the first $b$-block is `0`);
4. $\forall v \forall x\,((\mathrm{Max}(v) \land \mathrm{SameBlock}(v, x) \land \mathrm{Dig}(x)) \to P_3(x))$ (every digit in the last $b$-block is `3`);
5. $\forall u\,\bigl((\mathrm{BlockHead}(u) \land \exists s\,(P_b(s) \land u < s)) \to \exists x\,(\mathrm{SameBlock}(u, x) \land \mathrm{Dig}(x) \land \neg P_3(x))\bigr)$ (every non-final $b$-block contains at least one digit different from `3`, preventing counter wrap-around).

### 3.4. Order-Preserving Bijection Macro $\mathrm{OPBij}$

For any two $\mathrm{FO}[\tau_6]$-formulas $\alpha(a)$ and $\beta(c)$ (possibly with free parameters) defining subsets $A, B \subseteq V(w)$, let $\mathrm{OPBij}(y; \alpha, \beta)$ be the $\mathrm{FO}[\tau_6 \cup \{R\}]$-formula asserting that the binary slice $R_y := \{(a, c) \in A \times B : R(y, a, c)\}$ is the graph of an order-preserving bijection from $(A, <)$ onto $(B, <)$:
$$\begin{aligned}
\mathrm{OPBij}(y; \alpha, \beta) :=\; &\forall a\,\Bigl(\alpha(a) \to \exists c\,\bigl(\beta(c) \land R(y, a, c) \land \forall c'\,((\beta(c') \land R(y, a, c')) \to c' = c)\bigr)\Bigr) \\
&\land\; \forall c\,\Bigl(\beta(c) \to \exists a\,\bigl(\alpha(a) \land R(y, a, c) \land \forall a'\,((\alpha(a') \land R(y, a', c)) \to a' = a)\bigr)\Bigr) \\
&\land\; \forall a_1 \forall a_2 \forall c_1 \forall c_2\,\Bigl(\bigl(\alpha(a_1) \land \alpha(a_2) \land \beta(c_1) \land \beta(c_2) \land a_1 < a_2 \land R(y, a_1, c_1) \land R(y, a_2, c_2)\bigr) \to c_1 < c_2\Bigr),
\end{aligned}$$
where $a, c, a', c', a_1, a_2, c_1, c_2$ are fresh variables.

### 3.5. Initial Square-Matrix Check $\psi_{\mathrm{init}}$ and Base-4 Increment Check $\psi_{\mathrm{step}}$

$$\begin{aligned}
\psi_{\mathrm{init}} :=\; \forall u_0\,\Bigl(\mathrm{Min}(u_0) \to \Bigl[&\exists y\,\mathrm{OPBij}\bigl(y;\, \mathrm{RowHead}_{u_0}(\cdot),\, \mathrm{SameRow}(u_0, \cdot)\bigr) \\
&\land\; \forall h\,\bigl((\mathrm{RowHead}_{u_0}(h) \land h \neq u_0) \to \exists z\,\mathrm{OPBij}(z;\, \mathrm{SameRow}(u_0, \cdot),\, \mathrm{SameRow}(h, \cdot))\bigr)\Bigr]\Bigr).
\end{aligned}$$

$$\begin{aligned}
\psi_{\mathrm{step}} :=\; \forall u \forall v\,\Bigl(\mathrm{NextBlock}(u, v) \to \exists y\,\Bigl[&\mathrm{OPBij}\bigl(y;\, \mathrm{RowHead}_u(\cdot),\, \mathrm{RowHead}_v(\cdot)\bigr) \\
&\land\; \forall h_1 \forall h_2\,\Bigl(\bigl(\mathrm{RowHead}_u(h_1) \land \mathrm{RowHead}_v(h_2) \land R(y, h_1, h_2)\bigr) \to \\
&\qquad \exists z\,\Bigl[\mathrm{OPBij}\bigl(z;\, \mathrm{SameRow}(h_1, \cdot),\, \mathrm{SameRow}(h_2, \cdot)\bigr) \\
&\qquad\quad \land\; \forall x \forall x'\,\bigl((\mathrm{SameRow}(h_1, x) \land \mathrm{SameRow}(h_2, x') \land R(z, x, x')) \to \mathrm{IncRule}(u, x, x')\bigr)\Bigr]\Bigr)\Bigr]\Bigr).
\end{aligned}$$

---

## 4. Proof of Theorem 1

### Lemma 2 (Zero-Error Soundness)

Let $A$ be any finite $\tau_6$-structure and let $R \subseteq V(A)^3$ be any ternary relation. If $(A, R) \models \phi_{\mathrm{mat}}$, then $A$ is isomorphic to $w_m$ for some integer $m \ge 1$. Consequently, for every finite $\tau_6$-structure $A$ not isomorphic to any $w_m \in L_{\mathrm{mat}}$,
$$\Pr_{X \in \mathcal{X}(A, \{R\})}(X \models \phi_{\mathrm{mat}}) = 0.$$

*Proof.* Assume $(A, R) \models \phi_{\mathrm{mat}}$. Since $A \models \psi_{\mathrm{word}}$, we may identify $A$ with the ordered word model of a nonempty word $w \in \Sigma_6^+$.

1. **Block and row decomposition.** By $\psi_{\mathrm{syn}}$(1)–(2), $w$ begins and ends with a digit and has no two adjacent separators. Hence $w = B_0 b B_1 b \cdots b B_{K-1}$ for a unique $K \ge 1$, where each $b$-free factor $B_t$ has the form $B_t = s_{t, 0} r s_{t, 1} r \cdots r s_{t, k_t - 1}$ with $k_t \ge 1$ nonempty digit strings $s_{t, j} \in \{0, 1, 2, 3\}^+$.
   - If $K = 1$, there is no $b$ in $w$, so $\mathrm{Min}$ and $\mathrm{Max}$ lie in the same block $B_0$; then $\psi_{\mathrm{syn}}$(3) gives $P_0(0)$ while $\psi_{\mathrm{syn}}$(4) gives $P_3(0)$, contradicting the disjointness of $P_0$ and $P_3$ in $\psi_{\mathrm{word}}$. Therefore $K \ge 2$.
   - Every maximal digit-run $s_{t, j}$ starts either at $\mathrm{Min}$ or immediately after a separator, and no non-initial position of $s_{t, j}$ does; thus $\mathrm{RowHead}(x)$ picks out precisely the leftmost position $h_{t, j}$ of each row $s_{t, j}$, and $\mathrm{SameRow}(h_{t, j}, \cdot)$ defines the exact set of positions of $s_{t, j}$.
   - Likewise, $\mathrm{BlockHead}(x)$ picks out precisely the leftmost position $u_t := h_{t, 0}$ of each block $B_t$, and $\mathrm{SameBlock}(u_t, \cdot)$ defines the exact set of positions of $B_t$. Between $u_i$ and $u_j$ ($i < j$) there are exactly $j - i$ occurrences of $b$, so $\mathrm{NextBlock}(u, v)$ holds if and only if $(u, v) = (u_t, u_{t+1})$ for some $0 \le t \le K - 2$.

2. **Initial block $B_0$ is an $m \times m$ zero matrix.** Let $m := |s_{0, 0}| \ge 1$. Because $(w, R) \models \psi_{\mathrm{init}}$:
   - There exists $y \in V(w)$ such that $R(y, \cdot, \cdot)$ restricts to a bijection between $\mathrm{RowHead}_{u_0} = \{h_{0, 0}, \dots, h_{0, k_0 - 1}\}$ and $\mathrm{SameRow}(u_0, \cdot) = s_{0, 0}$, forcing $k_0 = |s_{0, 0}| = m$.
   - For every $j \in \{1, \dots, m - 1\}$, there exists $z \in V(w)$ such that $R(z, \cdot, \cdot)$ restricts to a bijection between $s_{0, 0}$ and $s_{0, j}$, forcing $|s_{0, j}| = m$.
   - By $\psi_{\mathrm{syn}}$(3), every digit of $B_0$ is `0`. Thus $B_0 = M_0$, an $m \times m$ matrix with $\mathrm{val}_4(B_0) = 0$.

3. **Inductive preservation of $m \times m$ geometry and base-$4$ increment.** We prove by induction on $t \in \{0, 1, \dots, K - 1\}$ that $B_t$ consists of $m$ rows each of length $m$ and represents the integer $\mathrm{val}_4(B_t) = t$ (in particular $t \le 4^{m^2} - 1$). The base case $t = 0$ is established above.
   Assume the claim holds for $t < K - 1$. Since $\mathrm{NextBlock}(u_t, u_{t+1})$ holds and $(w, R) \models \psi_{\mathrm{step}}$, there exists $y \in V(w)$ witnessing $\mathrm{OPBij}(y; \mathrm{RowHead}_{u_t}, \mathrm{RowHead}_{u_{t+1}})$. Because a bijection exists, $k_{t+1} = k_t = m$; and because the unique order-preserving bijection between two $m$-element linearly ordered sets maps the $j$-th element to the $j$-th element, $R(y, h_{t, j}, h_{t+1, j})$ holds for every $j \in \{0, \dots, m - 1\}$.
   For each $j \in \{0, \dots, m - 1\}$, $\psi_{\mathrm{step}}$ then yields $z_j \in V(w)$ witnessing $\mathrm{OPBij}(z_j; s_{t, j}, s_{t+1, j})$, forcing $|s_{t+1, j}| = |s_{t, j}| = m$ and matching the $c$-th position $x_{t, j, c}$ of $s_{t, j}$ with the $c$-th position $x_{t+1, j, c}$ of $s_{t+1, j}$ for every $c \in \{0, \dots, m - 1\}$.
   Writing the $m^2$ digits of $B_t$ and $B_{t+1}$ in left-to-right order as $(d_0, \dots, d_{m^2 - 1})$ and $(d'_0, \dots, d'_{m^2 - 1})$ (with index $i = jm + c$), the position $x_{t, j, c}$ is the $i$-th digit of $B_t$, so $\mathrm{CarryIn}(u_t, x_{t, j, c})$ holds if and only if $d_0 = d_1 = \cdots = d_{i-1} = 3$ (vacuously true for $i = 0$). Since $B_t$ is a non-final block, $\psi_{\mathrm{syn}}$(5) guarantees that not all digits of $B_t$ equal `3`. Let $i_0 := \min\{i \in \{0, \dots, m^2 - 1\} : d_i \neq 3\}$. Then:
   - $\mathrm{CarryIn}(u_t, x)$ holds for $0 \le i \le i_0$, so $\mathrm{IncRule}$ forces $d'_i = 0$ for $0 \le i < i_0$ (since $d_i = 3$) and $d'_{i_0} = d_{i_0} + 1 \in \{1, 2, 3\}$;
   - $\mathrm{CarryIn}(u_t, x)$ fails for $i_0 < i < m^2$ (since $d_{i_0} \neq 3$), so $\mathrm{IncRule}$ forces $d'_i = d_i$ for $i > i_0$.

   Therefore
   $$\mathrm{val}_4(B_{t+1}) = \sum_{i=0}^{m^2 - 1} d'_i\, 4^i = (d_{i_0} + 1) 4^{i_0} + \sum_{i = i_0 + 1}^{m^2 - 1} d_i\, 4^i = \left(\sum_{i=0}^{i_0 - 1} 3 \cdot 4^i + 1\right) + d_{i_0} 4^{i_0} + \sum_{i = i_0 + 1}^{m^2 - 1} d_i\, 4^i = \mathrm{val}_4(B_t) + 1 = t + 1,$$
   completing the induction. In particular, $B_t = M_t$ for every $0 \le t \le K - 1$.

4. **Termination.** By $\psi_{\mathrm{syn}}$(4), every digit of the final block $B_{K-1}$ is `3`, so $K - 1 = \mathrm{val}_4(B_{K-1}) = \sum_{i=0}^{m^2 - 1} 3 \cdot 4^i = 4^{m^2} - 1$. Hence $K = 4^{m^2}$ and $w = M_0 b M_1 b \cdots b M_{4^{m^2} - 1} = w_m \in L_{\mathrm{mat}}$. $\square$

---

### Lemma 3 (Exact Single-Query Failure Probability)

Fix $m \ge 1$ and let $A, B \subseteq V(w_m)$ be any two subsets (not necessarily disjoint) of cardinality $|A| = |B| = m$. Under the uniform distribution on $R \subseteq V(w_m)^3$,
$$\Pr_{R}\Bigl[\neg\exists y \in V(w_m)\;\mathrm{OPBij}(y; A, B)\Bigr] = \bigl(1 - 2^{-m^2}\bigr)^{n_m}.$$

*Proof.* List the elements of $A$ and $B$ in increasing order as $a_0 < a_1 < \cdots < a_{m-1}$ and $c_0 < c_1 < \cdots < c_{m-1}$. For each fixed $y \in V(w_m)$, the formula $\mathrm{OPBij}(y; A, B)$ inspects only the truth values of the $m^2$ distinct ordered triples $\{(y, a, c) : a \in A,\; c \in B\} \subseteq V(w_m)^3$. (Note that even when $A \cap B \neq \emptyset$, ordered pairs $(a_i, c_j) \in A \times B$ are distinct for distinct index pairs $(i, j) \in \{0, \dots, m - 1\}^2$, so the $m^2$ triples $(y, a_i, c_j)$ are pairwise distinct.)

Because there is a unique order-preserving bijection from $(A, <)$ to $(B, <)$ — namely $a_i \mapsto c_i$ ($0 \le i < m$) — the event $\mathrm{OPBij}(y; A, B)$ holds if and only if
$$R(y, a_i, c_j) \text{ holds for } i = j \qquad\text{and}\qquad \neg R(y, a_i, c_j) \text{ holds for } i \neq j.$$
This prescribes exact truth values for all $m^2$ independent fair coin flips $\{R(y, a_i, c_j) : 0 \le i, j < m\}$, so
$$\Pr_R\bigl[\mathrm{OPBij}(y; A, B)\bigr] = 2^{-m^2}.$$
Moreover, for distinct $y_1 \neq y_2 \in V(w_m)$, the triple sets $\{(y_1, a, c) : (a, c) \in A \times B\}$ and $\{(y_2, a, c) : (a, c) \in A \times B\}$ are disjoint (they differ in their first coordinate). Thus the $n_m$ events $\{\mathrm{OPBij}(y; A, B)\}_{y \in V(w_m)}$ are mutually independent, yielding
$$\Pr_R\Bigl[\neg\exists y \in V(w_m)\;\mathrm{OPBij}(y; A, B)\Bigr] = \prod_{y \in V(w_m)} \bigl(1 - 2^{-m^2}\bigr) = \bigl(1 - 2^{-m^2}\bigr)^{n_m}. \qquad\square$$

---

### Lemma 4 (High-Probability Completeness for Every $m \ge 1$)

For every integer $m \ge 1$,
$$\Pr_{X \in \mathcal{X}(w_m, \{R\})}(X \models \phi_{\mathrm{mat}}) \ge \frac{121}{128} > \frac{2}{3}.$$

*Proof.* Fix $m \ge 1$. By construction of $w_m$, the deterministic conditions $\psi_{\mathrm{word}}$ and $\psi_{\mathrm{syn}}$ hold unconditionally. Let $h_{t, j}$ be the head of row $\mathrm{row}_{t, j}$ ($0 \le t < 4^{m^2}$, $0 \le j < m$), $u_t := h_{t, 0}$, and $H_t := \{h_{t, 0}, \dots, h_{t, m-1}\}$. Consider the following family $\mathcal{E}_m$ of bijection-existence events:
- $E^{\mathrm{init, dim}} := \{\exists y\,\mathrm{OPBij}(y; H_0, \mathrm{row}_{0, 0})\}$ ($1$ event);
- $E^{\mathrm{init, row}}_j := \{\exists z\,\mathrm{OPBij}(z; \mathrm{row}_{0, 0}, \mathrm{row}_{0, j})\}$ for $1 \le j \le m - 1$ ($m - 1$ events);
- $E^{\mathrm{row}}_t := \{\exists y\,\mathrm{OPBij}(y; H_t, H_{t+1})\}$ for $0 \le t \le 4^{m^2} - 2$ ($4^{m^2} - 1$ events);
- $E^{\mathrm{col}}_{t, j} := \{\exists z\,\mathrm{OPBij}(z; \mathrm{row}_{t, j}, \mathrm{row}_{t+1, j})\}$ for $0 \le t \le 4^{m^2} - 2$ and $0 \le j \le m - 1$ ($m(4^{m^2} - 1)$ events).

The total number of listed events is
$$Q_m := 1 + (m - 1) + (4^{m^2} - 1) + m(4^{m^2} - 1) = (m + 1)\, 4^{m^2} - 1.$$

**Equivalence with $\phi_{\mathrm{mat}}$.** We claim that $(w_m, R) \models \phi_{\mathrm{mat}}$ whenever all $Q_m$ events in $\mathcal{E}_m$ hold simultaneously. Indeed, $E^{\mathrm{init, dim}}$ and $\{E^{\mathrm{init, row}}_j\}_{j=1}^{m-1}$ directly give $(w_m, R) \models \psi_{\mathrm{init}}$. For each $0 \le t \le 4^{m^2} - 2$, let $y \in V(w_m)$ be any witness to $E^{\mathrm{row}}_t$. By uniqueness of the order-preserving bijection between $H_t$ and $H_{t+1}$, the pairs $(h_1, h_2) \in H_t \times H_{t+1}$ satisfying $R(y, h_1, h_2)$ are **precisely** $\{(h_{t, j}, h_{t+1, j}) : 0 \le j < m\}$, regardless of which witness $y$ is chosen. For each such $j$, let $z_j \in V(w_m)$ be any witness to $E^{\mathrm{col}}_{t, j}$. Again by uniqueness of the order-preserving bijection between $\mathrm{row}_{t, j}$ and $\mathrm{row}_{t+1, j}$, the pairs $(x, x') \in \mathrm{row}_{t, j} \times \mathrm{row}_{t+1, j}$ with $R(z_j, x, x')$ are precisely the matching digit positions $(x_{t, j, c}, x_{t+1, j, c})$ ($0 \le c < m$). Because $w_m$ is the exact base-$4$ counter with $\mathrm{val}_4(M_{t+1}) = \mathrm{val}_4(M_t) + 1$, the deterministic predicate $\mathrm{IncRule}(u_t, x_{t, j, c}, x_{t+1, j, c})$ holds for every $t, j, c$. Hence $(w_m, R) \models \psi_{\mathrm{step}}$, and therefore $(w_m, R) \models \phi_{\mathrm{mat}}$.

Every event $E \in \mathcal{E}_m$ has the form $\exists y\,\mathrm{OPBij}(y; A, B)$ with $|A| = |B| = m$. By Lemma 3 and the union bound (which requires no independence across distinct events in $\mathcal{E}_m$),
$$\Pr_R\bigl[(w_m, R) \not\models \phi_{\mathrm{mat}}\bigr] \le \sum_{E \in \mathcal{E}_m} \Pr_R[\neg E] = Q_m \cdot \bigl(1 - 2^{-m^2}\bigr)^{n_m}.$$

We now bound $Q_m (1 - 2^{-m^2})^{n_m}$ by purely elementary algebra:

- **Case $m = 1$.** Here $n_1 = 7$, $2^{1^2} = 2$, and $Q_1 = 2 \cdot 4 - 1 = 7$, so
  $$Q_1 \cdot \bigl(1 - 2^{-1}\bigr)^7 = \frac{7}{128} < \frac{1}{3},$$
  giving $\Pr_R[(w_1, R) \models \phi_{\mathrm{mat}}] \ge 121/128 > 2/3$. (In fact, for $m = 1$, $E^{\mathrm{row}}_t$ and $E^{\mathrm{col}}_{t, 0}$ coincide for $t \in \{0, 1, 2\}$, leaving only $4$ mutually independent events on $(0, 0), (0, 2), (2, 4), (4, 6)$ and exact acceptance probability $(127/128)^4 = 260{,}144{,}641 / 268{,}435{,}456 > 0.969$.)

- **Case $m \ge 2$.** Set $M := 2^{m^2}$; since $m \ge 2$, we have $m^2 \ge 4$ and $M \ge 16$.
  1. *Bernoulli's inequality:* For any real $x > 0$ and integer $k \ge 1$, $(1 + x)^k \ge 1 + kx$ (by induction on $k$: the base $k = 1$ is an equality, and $(1 + x)^{k+1} \ge (1 + kx)(1 + x) = 1 + (k + 1)x + kx^2 > 1 + (k + 1)x$). Applying this with $x = \frac{1}{M - 1} > 0$ and $k = M$ yields
     $$\left(\frac{M}{M - 1}\right)^M = \left(1 + \frac{1}{M - 1}\right)^M \ge 1 + \frac{M}{M - 1} = 2 + \frac{1}{M - 1} > 2.$$
     Taking reciprocals gives
     $$\left(1 - \frac{1}{M}\right)^M < \frac{1}{2}.$$
  2. *Lower bound on $n_m$:* Since $4^{m^2} = M^2$ and $m M^2 \ge 2 \cdot 256 > 1$,
     $$n_m = (m^2 + m)\, M^2 - 1 = m^2 M^2 + (m M^2 - 1) > m^2 M^2 = (m^2 M) \cdot M.$$
     Therefore
     $$\bigl(1 - 2^{-m^2}\bigr)^{n_m} = \left(1 - \frac{1}{M}\right)^{n_m} < \left[\left(1 - \frac{1}{M}\right)^M\right]^{m^2 M} < 2^{-m^2 M} \le 2^{-16 m^2}.$$
  3. *Upper bound on $Q_m$:* By induction on $m \ge 1$, $m + 1 \le 2^m \le 2^{m^2}$ (base $m = 1$: $2 \le 2$; step: $(m + 2) \le 2^m + 1 < 2^{m+1}$). Hence
     $$Q_m = (m + 1)\, 4^{m^2} - 1 < 2^{m^2} \cdot 2^{2m^2} = 2^{3m^2}.$$

  Multiplying the two bounds gives, for every $m \ge 2$,
  $$Q_m \cdot \bigl(1 - 2^{-m^2}\bigr)^{n_m} < 2^{3m^2} \cdot 2^{-16m^2} = 2^{-13m^2} \le 2^{-52} < \frac{7}{128} < \frac{1}{3}.$$

Combining $m = 1$ and $m \ge 2$, we obtain $\Pr_R[(w_m, R) \models \phi_{\mathrm{mat}}] \ge 121/128 > 2/3$ for every $m \ge 1$. $\square$

### Completion of Proof of Theorem 1

By Lemmas 2 and 4, $\phi_{\mathrm{mat}} \in \mathrm{FO}[\tau_6 \cup \{R\}]$ has a $(0, 2/3]$-gap on every finite $\tau_6$-structure, so $\phi_{\mathrm{mat}} \in \mathrm{RFO}[\tau_6] \subseteq \mathrm{BPFO}[\tau_6]$, and its restriction to word models is $L_{\mathrm{mat}}$. By Lemma 1, $L_{\mathrm{mat}} \notin \mathrm{MSO}[\tau_6]$, so $\mathrm{RFO}[\tau_6] \not\subseteq \mathrm{MSO}[\tau_6]$. Finally, $\neg\phi_{\mathrm{mat}} \in \mathrm{P}_{[1/3, 1)}\mathrm{FO}[\tau_6] = \mathrm{co\text{-}RFO}[\tau_6]$ defines the complement $\Sigma_6^+ \setminus L_{\mathrm{mat}}$ on word models; since regular languages are closed under complement, $\Sigma_6^+ \setminus L_{\mathrm{mat}} \notin \mathrm{MSO}[\tau_6]$, whence $\mathrm{co\text{-}RFO}[\tau_6] \not\subseteq \mathrm{MSO}[\tau_6]$. $\square$

---

## 5. Proof of Theorem 2 (Binary Alphabets and Every $|\Sigma| \ge 2$)

We reduce the alphabet from $\Sigma_6$ to $\Sigma_2 = \{0, 1\}$ with **exact** preservation of acceptance probabilities via a star-free first-order interpretation.

### 5.1. Prefix-Free Star-Free Encoding

Define the morphism $\mathrm{enc} : \Sigma_6^+ \to \{0, 1\}^+$ on letters by
$$\begin{aligned}
\mathrm{enc}(0) &= \texttt{01}, & \mathrm{enc}(1) &= \texttt{011}, & \mathrm{enc}(2) &= \texttt{0111}, \\
\mathrm{enc}(3) &= \texttt{01111}, & \mathrm{enc}(r) &= \texttt{011111}, & \mathrm{enc}(b) &= \texttt{0111111},
\end{aligned}$$
and let $L_{\mathrm{mat}}^{(2)} := \mathrm{enc}(L_{\mathrm{mat}}) = \{\mathrm{enc}(w_m) : m \ge 1\} \subseteq \{0, 1\}^+$.

Consider the binary word vocabulary $\tau_2 = \{\le, P_0, P_1\}$ (for the single-predicate vocabulary $\tau_{\mathrm{bin}} = \{\le, P\}$, substitute $P_1(x) \mapsto P(x)$ and $P_0(x) \mapsto \neg P(x)$ throughout). Let $\psi_{\mathrm{word}}^{(2)}$ assert that $V(A) \neq \emptyset$, $\le$ is a linear order, and $(P_0, P_1)$ partition $V(A)$ (for $\tau_{\mathrm{bin}}$, omit the partition conjuncts since $(V(A) \setminus P(A), P(A))$ is automatically a partition). Using the ambient $\mathrm{Min}$, $\mathrm{Max}$, and $\mathrm{Succ}$ on $(V(A), \le)$, define $\psi_{\mathrm{code}} \in \mathrm{FO}[\tau_2]$ as the conjunction of $\psi_{\mathrm{word}}^{(2)}$ with:
1. $\forall x\,(\mathrm{Min}(x) \to P_0(x))$ and $\forall x\,(\mathrm{Max}(x) \to P_1(x))$ (starts with `0`, ends with `1`);
2. $\forall x \forall y\,(\mathrm{Succ}(x, y) \to \neg(P_0(x) \land P_0(y)))$ (no factor `00`);
3. $\neg\exists x_1 x_2 x_3 x_4 x_5 x_6 x_7\,\bigl(\bigwedge_{i=1}^7 P_1(x_i) \land \bigwedge_{i=1}^6 \mathrm{Succ}(x_i, x_{i+1})\bigr)$ (no factor `1111111`).

**Bijectivity of $\mathrm{enc}$.** Every word $u = \mathrm{enc}(w)$ ($w \in \Sigma_6^+$) starts with `0`, ends with `1`, has no adjacent `0`s, and has every maximal run of `1`s of length in $\{1, \dots, 6\}$, so $u \models \psi_{\mathrm{code}}$. Conversely, if $u \in \{0, 1\}^+$ satisfies $\psi_{\mathrm{code}}$, splitting $u$ at its `0`-positions writes $u = 0 1^{k_0} 0 1^{k_1} \cdots 0 1^{k_{n-1}}$ for a unique $n \ge 1$ and unique integers $k_0, \dots, k_{n-1} \ge 0$; conditions (1)–(2) force $k_i \ge 1$ and condition (3) forces $k_i \le 6$ for every $i$, so $u = \mathrm{enc}(w)$ for a unique word $w \in \Sigma_6^+$ of length $n = |\{x \in V(u) : P_0(x)\}|$.

### 5.2. Relativised First-Order Interpretation

On any $u \models \psi_{\mathrm{code}}$, let $D(u) := \{x \in V(u) : P_0(x)\}$. For each $k \in \{1, 2, 3, 4, 5, 6\}$, define the $\mathrm{FO}[\tau_2]$-formula (using the **ambient**, unrelativised $\mathrm{Succ}$ and $\mathrm{Max}$ on $u$):
$$\mathrm{Run}_k(x) := P_0(x) \land \exists y_1 \cdots \exists y_k\,\Bigl(\mathrm{Succ}(x, y_1) \land \bigwedge_{i=1}^{k-1} \mathrm{Succ}(y_i, y_{i+1}) \land \bigwedge_{i=1}^{k} P_1(y_i) \land \bigl(\mathrm{Max}(y_k) \lor \exists z\,(\mathrm{Succ}(y_k, z) \land P_0(z))\bigr)\Bigr).$$
On $u = \mathrm{enc}(w)$, the $i$-th element of $D(u)$ (under $\le$) satisfies $\mathrm{Run}_k$ if and only if the $i$-th letter of $w$ is the $k$-th letter of $(0, 1, 2, 3, r, b)$. Thus the unique order-isomorphism $\iota : V(w) \xrightarrow{\sim} D(u)$ is an isomorphism of $\tau_6$-structures from $w$ onto $(D(u), \le|_{D(u)}, \mathrm{Run}_1, \dots, \mathrm{Run}_6)$.

Now define $\widetilde{\phi}_{\mathrm{mat}} \in \mathrm{FO}[\tau_2 \cup \{R\}]$ from $\phi_{\mathrm{mat}}$ by:
- replacing every atomic formula $P_0(x), P_1(x), P_2(x), P_3(x), P_r(x), P_b(x)$ with $\mathrm{Run}_1(x), \dots, \mathrm{Run}_6(x)$ respectively; and
- relativising every quantifier of $\phi_{\mathrm{mat}}$ (including the quantifiers inside $\mathrm{Min}, \mathrm{Max}, \mathrm{Succ}$ of $\phi_{\mathrm{mat}}$ and the witness quantifiers $\exists y, \exists z$, while leaving the quantifiers inside the substituted macros $\mathrm{Run}_k$ unrelativised) to $P_0(\cdot)$: $\forall v\,\theta \mapsto \forall v\,(P_0(v) \to \theta)$ and $\exists v\,\theta \mapsto \exists v\,(P_0(v) \land \theta)$.

Finally, set
$$\phi_{\mathrm{mat}}^{(2)} := \psi_{\mathrm{code}} \land \widetilde{\phi}_{\mathrm{mat}} \in \mathrm{FO}[\tau_2 \cup \{R\}].$$

### 5.3. Exact Probability Preservation and Non-Regularity

- **Non-codewords:** If a finite $\tau_2$-structure $A$ fails $\psi_{\mathrm{code}}$, then $\Pr_{X \in \mathcal{X}(A, \{R\})}(X \models \phi_{\mathrm{mat}}^{(2)}) = 0$.
- **Codewords:** Suppose $A = u = \mathrm{enc}(w)$ for $w \in \Sigma_6^+$. For any ternary relation $R \subseteq V(u)^3$, let $R' := \{(a, c, e) \in V(w)^3 : (\iota(a), \iota(c), \iota(e)) \in R\}$ be the pullback of $R|_{D(u)^3}$ along the isomorphism $\iota : V(w) \xrightarrow{\sim} D(u)$. Because every quantifier of $\widetilde{\phi}_{\mathrm{mat}}$ outside the deterministic $\mathrm{Run}_k$ macros ranges over $D(u)$ and every atom $R(v_1, v_2, v_3)$ occurs only on variables bound to $D(u)$, structural induction on subformulas of $\phi_{\mathrm{mat}}$ yields
  $$(u, R) \models \phi_{\mathrm{mat}}^{(2)} \iff (w, R') \models \phi_{\mathrm{mat}}.$$
  Because $\iota$ is injective, the restriction-and-pullback map $R \mapsto R'$ from $\{0, 1\}^{V(u)^3}$ onto $\{0, 1\}^{V(w)^3}$ is uniform: every relation $R' \subseteq V(w)^3$ has the exact same number $2^{|V(u)|^3 - |V(w)|^3}$ of preimages $R \subseteq V(u)^3$. Therefore, for every $w \in \Sigma_6^+$,
  $$\Pr_{R \in \mathcal{X}(\mathrm{enc}(w), \{R\})}\bigl[(\mathrm{enc}(w), R) \models \phi_{\mathrm{mat}}^{(2)}\bigr] \;=\; \Pr_{R' \in \mathcal{X}(w, \{R\})}\bigl[(w, R') \models \phi_{\mathrm{mat}}\bigr].$$

By Lemmas 2 and 4, this probability equals $0$ whenever $w \notin L_{\mathrm{mat}}$ and is $\ge 121/128 > 2/3$ whenever $w = w_m \in L_{\mathrm{mat}}$. Hence $\phi_{\mathrm{mat}}^{(2)} \in \mathrm{RFO}[\tau_2]$ defines $L_{\mathrm{mat}}^{(2)}$ (and substituting $P_1 \mapsto P$, $P_0 \mapsto \neg P$ gives $\phi_{\mathrm{mat}}^{\mathrm{bin}} \in \mathrm{RFO}[\tau_{\mathrm{bin}}]$ defining $L_{\mathrm{mat}}^{(2)}$).

**Exact length and sparse gap of $L_{\mathrm{mat}}^{(2)}$.** Let $\ell_m := |\mathrm{enc}(w_m)|$. Across the $4^{m^2}$ blocks of $w_m$, each of the $m^2$ digit positions takes each value in $\{0, 1, 2, 3\}$ exactly $4^{m^2 - 1}$ times, contributing code lengths $2 + 3 + 4 + 5 = 14$ per $4$-tuple; there are $(m - 1) 4^{m^2}$ symbols $r$ (length $6$) and $4^{m^2} - 1$ symbols $b$ (length $7$). Thus
$$\ell_m = 14 m^2 \cdot 4^{m^2 - 1} + 6(m - 1) 4^{m^2} + 7(4^{m^2} - 1) = 14 m^2 \cdot 4^{m^2 - 1} + (6m + 1) 4^{m^2} - 7.$$
Since every symbol of $\Sigma_6$ encodes to length between $2$ and $7$, we have $2 n_m \le \ell_m \le 7 n_m$ for all $m \ge 1$. In particular, for every $m \ge 1$:
$$\begin{aligned}
\ell_m &\le 7 n_m < 7(m^2 + m)\, 4^{m^2} \le 14 m^2\, 4^{m^2}, \\
\ell_{m+1} &\ge 2 n_{m+1} = 2\bigl((m+1)^2 + (m+1)\bigr)\, 4^{2m+1}\, 4^{m^2} - 2 \ge 128(m^2 + 3m + 2)\, 4^{m^2} - 2 > 28 m^2\, 4^{m^2} > 2 \ell_m.
\end{aligned}$$
By Lemma 1, $L_{\mathrm{mat}}^{(2)}$ is neither regular nor context-free, so $L_{\mathrm{mat}}^{(2)} \notin \mathrm{MSO}[\tau_2]$ (and $\notin \mathrm{MSO}[\tau_{\mathrm{bin}}]$).

### 5.4. Extension to Any Finite Alphabet $|\Sigma| \ge 2$

Given any finite alphabet $\Sigma$ with $|\Sigma| \ge 2$, choose two distinct letters $a_0, a_1 \in \Sigma$. Replace $P_0, P_1$ in $\phi_{\mathrm{mat}}^{(2)}$ by $P_{a_0}, P_{a_1}$, replace $\psi_{\mathrm{word}}^{(2)}$ by $\psi_{\mathrm{word}}^{(\Sigma)}$, and conjoin $\forall x\,\bigwedge_{c \in \Sigma \setminus \{a_0, a_1\}} \neg P_c(x)$. The resulting sentence $\phi_{\mathrm{mat}}^{(\Sigma)} \in \mathrm{RFO}[\tau_\Sigma]$ has a $(0, 2/3]$-gap on all finite $\tau_\Sigma$-structures and defines the copy of $L_{\mathrm{mat}}^{(2)}$ over $\{a_0, a_1\}^+ \subseteq \Sigma^+$, which is not regular and hence not in $\mathrm{MSO}[\tau_\Sigma]$. Taking $\neg\phi_{\mathrm{mat}}^{(\Sigma)}$ yields the corresponding separation for $\mathrm{co\text{-}RFO}[\tau_\Sigma]$. This completes the proof of Theorem 2. $\square$

---

## 6. Computational Verification

The standalone pure-integer script [verify.py](verify.py) (strictly integer `+`, `-`, `*`, unary `-`, and `not`, with built-in AST self-audit) mechanically checks:
1. Exact first-order evaluation of $\phi_{\mathrm{mat}}$ on $w_1 = \texttt{0b1b2b3}$ (both explicit witness satisfaction and exhaustive enumeration over all $2^7 = 128$ slice assignments per query, confirming exact probability $(127/128)^4$ and union bound $121/128 > 2/3$).
2. Exhaustive zero-error soundness rejection ($\exists R\,(A, R) \models \phi_{\mathrm{mat}}$ evaluates to `False`) across $19$ adversarial structures covering non-word structures (empty, non-linear order, invalid partition), $K = 1$, separator violations, non-zero start, non-all-`3` end, wrap-around (`0b1b2b3b0b1b2b3`), non-square $1 \times 2$ and $2 \times 1$ blocks, unequal row lengths, step-wise dimension drift, skipped/duplicated blocks, and single-digit carry errors within and across `r` row boundaries on $m = 2$.
3. Exact construction and complete deterministic transition verification of $w_2$ ($m = 2$, $n_2 = 1535$, $256$ blocks), plus exhaustive $2^{m^2}$ enumeration of $\mathrm{OPBij}$ for $m = 2$ ($16$ matrices) and $m = 3$ ($512$ matrices) on both disjoint and overlapping sets $A, B$.
4. Exact big-integer verification of Bernoulli's inequality $M^M > 2(M - 1)^M$, the exact completeness gap $3 Q_m (M - 1)^{n_m} < M^{n_m}$ for $m = 1$ and $m = 2$, and all algebraic bounds ($n_m > m^2 M^2$, $Q_m < 2^{3m^2}$, $n_{m+1} > 2 n_m$) for $1 \le m \le 8$.
5. Exact verification of the binary encoding $\mathrm{enc}$, syntax guard $\psi_{\mathrm{code}}$ (accepting valid codewords and rejecting malformed inputs), exact decoding bijectivity on $\mathrm{enc}(w_1)$ (length $35$) and $\mathrm{enc}(w_2)$ (length $6905$), and the sparse length gap $\ell_{m+1} > 2 \ell_m$.

---

## Scope and Non-Claims

- **What is proved:** On finite ordered word models with linear order $\le$ over every finite alphabet $\Sigma$ with $|\Sigma| \ge 2$ (and likewise on single-predicate ordered binary structures $\{\le, P\}$), $\mathrm{BPFO}$ cannot be derandomised to $\mathrm{FO}$: in fact $\mathrm{RFO} \not\subseteq \mathrm{MSO}$ and $\mathrm{co\text{-}RFO} \not\subseteq \mathrm{MSO}$ (and the witnessing language is not even context-free), using a single ternary random relation $R$. This settles the open question in Eickmeyer and Grohe (*LMCS* **7**(3:14), 2011, §7, p. 23) in the negative for ordered word models.
- **Successor-only word models not claimed:** This proof relies essentially on the linear order $\le$ (for $\mathrm{OPBij}$, $\mathrm{SameBlock}$, $\mathrm{SameRow}$, and $\mathrm{CarryIn}$). It makes **no** claim about successor-only word models $\mathrm{BPFO}[+1, (P_a)_{a \in \Sigma}]$ without built-in $\le$.
- **Unary alphabet ($|\Sigma| = 1$) not claimed:** The construction requires at least two distinct letters (or one non-trivial unary predicate $P$). No claim is made here about plain finite linear orders $(\{0, \dots, n - 1\}, \le)$ with $|\Sigma| = 1$.
- **Minimum random-relation arity:** Our separation uses a single ternary random relation ($k = 3$). We do not determine here whether a binary random relation ($k = 2$) suffices to separate $\mathrm{BPFO}[\le, (P_a)]$ from $\mathrm{FO}[\le, (P_a)]$ on word models.
- **Review and formalisation status:** This proof is not externally peer-reviewed and not formalized in Lean 4.
