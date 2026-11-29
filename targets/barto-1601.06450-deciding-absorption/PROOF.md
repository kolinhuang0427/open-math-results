# Proof: $\mathsf{NP}$-Completeness of Deciding Absorption in Relational Structures (and $\mathsf{DP}$-Completeness Without the Subuniverse Promise)

## 1. Problem Statement and Main Results

### 1.1 Primary Source and Verbatim Statement

**Primary source:** Libor Barto and Jakub Bulín, *"Deciding absorption in relational structures"*, `arXiv:1601.06450v1` (24 January 2016; published in *Algebra Universalis* **78**(1):3–18, 2017, `doi:10.1007/s00012-017-0440-5`), Section 1 (`absrelstr.tex`, lines 142–177) and Section *"The complexity of deciding absorption"* (`absrelstr.tex`, lines 631–658).

Let $\mathbb{A} = (A; R_1, \dots, R_m)$ be a finite relational structure (with each relation $R_i \subseteq A^{r_i}$ given explicitly as a list of tuples) and let $\mathbf{A} := \mathrm{Pol}(\mathbb{A})$ denote its polymorphism algebra on universe $A$. Recall from `absrelstr.tex` (lines 143–154):

> **Definitions (`absrelstr.tex`, L143–154):**
> - "A subuniverse $B$ or a subalgebra $\mathbf{B}$ of an algebra $\mathbf{A}$ is *absorbing*, written $B \trianglelefteq \mathbf{A}$, if $\mathbf{A}$ has an idempotent term $t$ (an *absorption term*) such that
>   $$t(B, B, \dots, B, A, B, \dots, B) \subseteq B$$
>   for every position of $A$."
> - "A subuniverse $B$ is called *Jónsson absorbing*, written $B \trianglelefteq_J \mathbf{A}$, if $\mathbf{A}$ has a sequence of (necessarily idempotent) terms $d_0, d_1, \dots, d_n$ (a *Jónsson absorption chain*) such that $d_i(B, A, B) \subseteq B$ for all $i \le n$, $d_i(x, y, y) \approx d_{i+1}(x, x, y)$ for all $i < n$, $d_0(x, y, z) \approx x$, and $d_n(x, y, z) \approx z$."

Barto and Bulín prove (`absrelstr.tex`, lines 169–177, 633):

> **Theorem 1.1 (`thm:main`).** *Let $B$ be a subuniverse of a finite, finitely related algebra $\mathbf{A}$. Then $B \trianglelefteq \mathbf{A}$ if and only if $B \trianglelefteq_J \mathbf{A}$.*
>
> **Theorem 1.2 (`thm:complexity`).** *The problem of deciding whether a given subuniverse of the polymorphism algebra of a given relational structure is (Jónsson) absorbing, is in $\mathsf{NP}$.*

In Section *"The complexity of deciding absorption"* (`absrelstr.tex`, L633–658), Barto and Bulín note that one may assume without loss of generality that $\mathbb{A}$ contains all singleton unary relations $\{a\}$ ($a \in A$), and establish $\mathsf{NP}$ membership via the local digraph characterization of Jónsson absorption (`thm:jabs_local`), leaving open the exact computational complexity of this problem ($\mathsf{NP}$-complete vs. $\mathsf{P}$), as well as the complexity when the promise "$B$ is a subuniverse of $\mathrm{Pol}(\mathbb{A})$" is dropped (where Barto–Bulín note Willard's $\mathsf{coNEXPTIME}$ bound for general subuniverse testing).

### 1.2 Main Results

We completely settle the computational complexity of Barto–Bulín's Theorem 1.2 decision problem, as well as the exact complexity of the unpromised singleton-absorption problem:

- **Theorem 1 ($\mathsf{NP}$-Completeness of Deciding Absorption in Relational Structures).**
  The decision problem of Barto–Bulín Theorem 1.2 — given a finite relational structure $\mathbb{A}$ (with relations given explicitly as lists of tuples) and a subuniverse $B \le \mathrm{Pol}(\mathbb{A})$, decide whether $B \trianglelefteq \mathrm{Pol}(\mathbb{A})$ (equivalently, $B \trianglelefteq_J \mathrm{Pol}(\mathbb{A})$) — is **$\mathsf{NP}$-complete**.
  Moreover, $\mathsf{NP}$-completeness holds even when restricted simultaneously to $|B| = 1$ (specifically $B = \{0\}$, automatically a subuniverse via the unary relation $U_0 = \{0\}$) and **arity at most $2$**, in **both** of the following regimes:
  1. *(fixed-signature regime, without extra singletons):* on a **fixed finite signature of $10$ relations** ($1$ unary relation $U_0 = \{0\}$ and $9$ binary relations $Q_1, \dots, Q_4, P_1, \dots, P_5$); and
  2. *(idempotent / all-singletons regime, matching Barto–Bulín's convention verbatim):* with the $9$ binary relations $Q_1, \dots, Q_4, P_1, \dots, P_5$ together with all $|A^{\mathrm{bin}}|$ singleton unary relations $\{a\}$ ($a \in A^{\mathrm{bin}}$).

- **Theorem 2 ($\mathsf{DP}$-Completeness Without the Subuniverse Promise for $|B| = 1$).**
  Consider the unpromised singleton-absorption problem: given a finite relational structure $\mathbb{A}$ (relations listed explicitly, without forcing singletons into the signature) and an arbitrary element $b \in A$, decide whether $B := \{b\}$ is an absorbing subuniverse of $\mathrm{Pol}(\mathbb{A})$ (i.e., both $\{b\} \le \mathrm{Pol}(\mathbb{A})$ and $\{b\} \trianglelefteq \mathrm{Pol}(\mathbb{A})$, equivalently $\{b\} \le \mathrm{Pol}(\mathbb{A})$ and $\{b\} \trianglelefteq_J \mathrm{Pol}(\mathbb{A})$). This problem is **$\mathsf{DP}$-complete** (where $\mathsf{DP} = \{L_1 \cap L_2 : L_1 \in \mathsf{NP},\; L_2 \in \mathsf{coNP}\}$), even restricted to **arity at most $2$** on a **fixed finite signature of $14$ relations** ($1$ unary relation and $13$ binary relations).

*(Remark on general unpromised $B$ of arbitrary size $|B|$: For arbitrary $|B|$, testing $B \le \mathrm{Pol}(\mathbb{A})$ is the unary case of Willard's expressibility problem, which lies in $\mathsf{coNEXPTIME}$ as noted in `absrelstr.tex` L633; Theorem 2 pins down the exact complexity for $|B| = 1$ as $\mathsf{DP}$-complete, sharply separating the promised $\mathsf{NP}$-complete regime from the unpromised singleton regime.)*

---

## 2. Preliminaries: Polymorphisms, PP-Definitions, and Direct Extraction Lemmas

For a relational structure $\mathbb{A} = (A; R_1, \dots, R_m)$, a $k$-ary operation $f : A^k \to A$ is a **polymorphism** of $\mathbb{A}$ (written $f \in \mathrm{Pol}_k(\mathbb{A})$) if for every relation $R \subseteq A^r$ of $\mathbb{A}$ and every $k$ tuples $t^{(1)}, \dots, t^{(k)} \in R$, the coordinatewise output tuple
$$f(t^{(1)}, \dots, t^{(k)}) \;:=\; \big(f(t^{(1)}_1, \dots, t^{(k)}_1),\; \dots,\; f(t^{(1)}_r, \dots, t^{(k)}_r)\big)$$
belongs to $R$. We write $\mathrm{Pol}(\mathbb{A}) := \bigcup_{k \ge 1} \mathrm{Pol}_k(\mathbb{A})$ and $\mathrm{End}(\mathbb{A}) := \mathrm{Pol}_1(\mathbb{A})$. An operation $f : A^k \to A$ is **idempotent** if $f(x, \dots, x) = x$ for all $x \in A$. A subset $B \subseteq A$ is a **subuniverse** of $\mathrm{Pol}(\mathbb{A})$ (written $B \le \mathrm{Pol}(\mathbb{A})$) if $f(B^k) \subseteq B$ for every $k \ge 1$ and every $f \in \mathrm{Pol}_k(\mathbb{A})$.

All graph instances $G = (V, E)$ in our reductions are finite simple undirected graphs (no self-loops, $|V| \ge 1$). We write $E_{\mathrm{sym}} := \{(u, w) \in V^2 : \{u, w\} \in E\}$ and, for a $3$-element color set $C = \{r, g, b\}$, $K_3(C) := \{(c_1, c_2) \in C^2 : c_1 \neq c_2\}$. A function $\chi : V \to C$ is a **proper $3$-coloring** of $G$ if $(\chi(u), \chi(w)) \in K_3(C)$ for every $(u, w) \in E_{\mathrm{sym}}$.

We record three elementary, completely self-contained lemmas used in Theorems 1 and 2.

**Lemma 2.1 (Incidence Projection Preservation).**
*Let $r \ge 1$, let $R \subseteq A^r$ be a finite $r$-ary relation on a set $A$, and let $D \supseteq A \sqcup R$ be a larger domain containing a disjoint copy of the tuple set $R$ (denoting by $\iota(t) \in D \setminus A$ the element of $D$ corresponding to $t \in R$). For each $i \in \{1, \dots, r\}$, define the binary incidence relation*
$$P_i \;:=\; \{(\iota(t), t_i) \mid t \in R\} \;\subseteq\; D^2.$$
*Then:*
1. *For every tuple $(x_1, \dots, x_r) \in D^r$, we have $(x_1, \dots, x_r) \in R$ if and only if there exists $e \in D$ such that $(e, x_i) \in P_i$ for all $i \in \{1, \dots, r\}$.*
2. *Every polymorphism $\psi \in \mathrm{Pol}_k(D; P_1, \dots, P_r)$ preserves $R$: if $t^{(1)}, \dots, t^{(k)} \in R$, then the coordinatewise $r$-tuple $\big(\psi(t^{(1)}_1, \dots, t^{(k)}_1), \dots, \psi(t^{(1)}_r, \dots, t^{(k)}_r)\big)$ belongs to $R$.*

*Proof.*
1. If $t = (x_1, \dots, x_r) \in R$, then $e := \iota(t) \in D$ satisfies $(e, x_i) = (\iota(t), t_i) \in P_i$ for all $i \in \{1, \dots, r\}$. Conversely, if $(e, x_i) \in P_i$ for all $i \in \{1, \dots, r\}$, then by definition of $P_1$ (since $r \ge 1$) we have $e = \iota(t)$ for a unique $t \in R$, and by definition of $P_i$ we have $x_i = t_i$ for every $i \in \{1, \dots, r\}$; hence $(x_1, \dots, x_r) = t \in R$.
2. Let $t^{(1)}, \dots, t^{(k)} \in R$. For each $j \in \{1, \dots, k\}$ and $i \in \{1, \dots, r\}$, $(\iota(t^{(j)}), t^{(j)}_i) \in P_i$. Since $\psi$ preserves $P_i$, applying $\psi$ coordinatewise yields
   $$\big(\psi(\iota(t^{(1)}), \dots, \iota(t^{(k)})),\; \psi(t^{(1)}_i, \dots, t^{(k)}_i)\big) \;\in\; P_i \qquad \forall i \in \{1, \dots, r\}.$$
   Taking the element $e := \psi(\iota(t^{(1)}), \dots, \iota(t^{(k)})) \in D$ in part (1) yields $\big(\psi(t^{(1)}_1, \dots, t^{(k)}_1), \dots, \psi(t^{(1)}_r, \dots, t^{(k)}_r)\big) \in R$. $\square$

**Lemma 2.2 (Direct Ternary Witness Extraction from Absorption or Jónsson Absorption).**
*Let $\mathbb{D}$ be a finite relational structure on domain $D$ containing distinct elements $0, 1, 2, 3 \in D$, and suppose $B = \{0\} \le \mathrm{Pol}(\mathbb{D})$. If either $B \trianglelefteq \mathrm{Pol}(\mathbb{D})$ or $B \trianglelefteq_J \mathrm{Pol}(\mathbb{D})$, then there exists a ternary polymorphism $\varphi \in \mathrm{Pol}_3(\mathbb{D})$ satisfying*
$$\varphi(0, 0, 1) = 0, \qquad \varphi(2, 3, 2) = 2, \qquad \varphi(2, 3, 3) = v^* \neq 2.$$

*Proof.*
- *Case 1 ($B \trianglelefteq \mathrm{Pol}(\mathbb{D})$):* Let $t \in \mathrm{Pol}_k(\mathbb{D})$ ($k \ge 1$) be an idempotent absorption term witnessing $\{0\} \trianglelefteq \mathrm{Pol}(\mathbb{D})$, so $t(x, \dots, x) = x$ for all $x \in D$ and $t(0, \dots, 0, x, 0, \dots, 0) = 0$ for every $x \in D$ and every position of $x$. For each $i \in \{0, 1, \dots, k\}$, define the tuple $\mathbf{w}^{(i)} \in \{2, 3\}^k$ consisting of $i$ copies of $3$ followed by $k - i$ copies of $2$:
  $$\mathbf{w}^{(i)} \;:=\; (\underbrace{3, \dots, 3}_{i},\; \underbrace{2, \dots, 2}_{k - i}).$$
  By idempotency of $t$, $t(\mathbf{w}^{(0)}) = t(2, \dots, 2) = 2$ and $t(\mathbf{w}^{(k)}) = t(3, \dots, 3) = 3 \neq 2$. Therefore there exists an index $j \in \{1, \dots, k\}$ such that $t(\mathbf{w}^{(j-1)}) = 2$ and $t(\mathbf{w}^{(j)}) = v^* \neq 2$. Define $\varphi : D^3 \to D$ by variable identification:
  $$\varphi(x, y, z) \;:=\; t(\underbrace{y, \dots, y}_{j - 1},\; z,\; \underbrace{x, \dots, x}_{k - j}).$$
  Since $\mathrm{Pol}(\mathbb{D})$ is closed under identifying/permuting coordinates (for any relation $R$ and $t^{(1)}, t^{(2)}, t^{(3)} \in R$, applying $t$ to $j - 1$ copies of $t^{(2)}$, one copy of $t^{(3)}$, and $k - j$ copies of $t^{(1)}$ stays in $R$), we have $\varphi \in \mathrm{Pol}_3(\mathbb{D})$. Evaluating $\varphi$ yields:
  - $\varphi(0, 0, 1) = t(0, \dots, 0, 1, 0, \dots, 0) = 0$ (by $\{0\}$-absorption of $t$ at position $j$);
  - $\varphi(2, 3, 2) = t(\mathbf{w}^{(j-1)}) = 2$;
  - $\varphi(2, 3, 3) = t(\mathbf{w}^{(j)}) = v^* \neq 2$.

- *Case 2 ($B \trianglelefteq_J \mathrm{Pol}(\mathbb{D})$):* Let $d_0, d_1, \dots, d_n \in \mathrm{Pol}_3(\mathbb{D})$ be a Jónsson absorption chain for $\{0\}$, so $d_i(0, D, 0) = \{0\}$ for all $0 \le i \le n$, $d_i(x, y, y) = d_{i+1}(x, x, y)$ for all $0 \le i < n$, $d_0(x, y, z) = x$, and $d_n(x, y, z) = z$. Consider the sequence of elements $s_0, s_1, \dots, s_{n+1} \in D$ given by $s_i := d_i(2, 2, 3)$ for $0 \le i \le n$ and $s_{n+1} := d_n(2, 3, 3)$. Because $d_i(2, 3, 3) = d_{i+1}(2, 2, 3) = s_{i+1}$ for all $0 \le i < n$, we have $s_0 = d_0(2, 2, 3) = 2$ and $s_{n+1} = d_n(2, 3, 3) = 3 \neq 2$. Hence there exists $j \in \{0, \dots, n\}$ with $d_j(2, 2, 3) = s_j = 2$ and $d_j(2, 3, 3) = s_{j+1} = v^* \neq 2$. Setting $\varphi(x, y, z) := d_j(x, z, y) \in \mathrm{Pol}_3(\mathbb{D})$ gives $\varphi(0, 0, 1) = d_j(0, 1, 0) = 0$, $\varphi(2, 3, 2) = d_j(2, 2, 3) = 2$, and $\varphi(2, 3, 3) = d_j(2, 3, 3) = v^* \neq 2$. $\square$

**Lemma 2.3 (Singleton Subuniverse Characterization via Endomorphisms).**
*For every finite relational structure $\mathbb{A}$ and every element $b \in A$,*
$$\{b\} \le \mathrm{Pol}(\mathbb{A}) \iff \forall g \in \mathrm{End}(\mathbb{A}),\; g(b) = b.$$

*Proof.* ($\Rightarrow$) Every endomorphism $g \in \mathrm{End}(\mathbb{A}) = \mathrm{Pol}_1(\mathbb{A})$ is a unary polymorphism, so $\{b\} \le \mathrm{Pol}(\mathbb{A})$ implies $g(b) \in \{b\}$, i.e. $g(b) = b$. ($\Leftarrow$) Suppose $\{b\} \not\le \mathrm{Pol}(\mathbb{A})$. Then there exist $k \ge 1$ and $f \in \mathrm{Pol}_k(\mathbb{A})$ such that $f(b, \dots, b) \neq b$. Define $g : A \to A$ by $g(x) := f(x, \dots, x)$. For every $r$-ary relation $R$ of $\mathbb{A}$ and every tuple $\bar{a} \in R$, applying $f$ to $k$ identical copies of $\bar{a}$ shows $g(\bar{a}) = f(\bar{a}, \dots, \bar{a}) \in R$, so $g \in \mathrm{End}(\mathbb{A})$ with $g(b) = f(b, \dots, b) \neq b$. $\square$

---

## 3. Proof of Theorem 1: $\mathsf{NP}$-Completeness of Deciding Absorption

Membership in $\mathsf{NP}$ is Barto–Bulín's Theorem 1.2 (`absrelstr.tex`, L175–177, L656–657). We prove $\mathsf{NP}$-hardness by a polynomial-time many-one reduction from the classical $\mathsf{NP}$-complete problem **$3$-Coloring** (`3COL`: given a finite simple graph $G = (V, E)$ with $|V| \ge 1$, decide whether $G$ admits a proper $3$-coloring $\chi : V \to \{r, g, b\}$).

### 3.1 The Compact Structure $\mathbb{A}_G$ and the Purely Binary Structure $\mathbb{A}_G^{\mathrm{bin}}$

Given a finite simple graph $G = (V, E)$ with $|V| = m \ge 1$, fix a $3$-element color set $C := \{r, g, b\}$ disjoint from $\{0, 1, 2, 3\}$ and $V$, and form the base domain:
$$A \;:=\; \{0, 1, 2, 3\} \;\sqcup\; V \;\sqcup\; C, \qquad |A| = m + 7, \qquad B := \{0\}.$$
Define two relations on $A$ — a $4$-ary relation $R_{\mathrm{dom}} \subseteq A^4$ and a $5$-ary relation $R_{\mathrm{edge}} \subseteq A^5$:
$$R_{\mathrm{dom}} \;:=\; \big(\{0, 1\} \times \{(2, 2, 2),\; (3, 3, 3)\}\big) \;\cup\; \big(\{0\} \times \{(2, 3)\} \times C\big) \;\cup\; \big(\{1\} \times \{(2, 3)\} \times (V \cup C)\big),$$
$$R_{\mathrm{edge}} \;:=\; \big(\{0, 1\} \times \{(2, 2, 2, 2),\; (3, 3, 3, 3)\}\big) \;\cup\; \big(\{0\} \times \{(2, 3)\} \times K_3(C)\big) \;\cup\; \big(\{1\} \times \{(2, 3)\} \times (E_{\mathrm{sym}} \cup K_3(C))\big).$$
Note that $|R_{\mathrm{dom}}| = 4 + 3 + (m + 3) = m + 10$ and $|R_{\mathrm{edge}}| = 4 + 6 + (2|E| + 6) = 2|E| + 16$.

Now form the **purely binary** relational structure $\mathbb{A}_G^{\mathrm{bin}}$ on the expanded domain
$$A^{\mathrm{bin}} \;:=\; A \;\sqcup\; R_{\mathrm{dom}} \;\sqcup\; R_{\mathrm{edge}}, \qquad |A^{\mathrm{bin}}| = 2m + 2|E| + 33,$$
with the **fixed finite signature of $10$ relations of arity at most $2$**:
- one unary relation $U_0 := \{0\}$;
- four binary relations $Q_i := \{(t, t_i) \mid t \in R_{\mathrm{dom}}\} \subseteq (A^{\mathrm{bin}})^2$ for $i \in \{1, 2, 3, 4\}$;
- five binary relations $P_j := \{(s, s_j) \mid s \in R_{\mathrm{edge}}\} \subseteq (A^{\mathrm{bin}})^2$ for $j \in \{1, 2, 3, 4, 5\}$.

Let $\mathbb{A}_G^{\mathrm{bin}, c}$ denote the expansion of $\mathbb{A}_G^{\mathrm{bin}}$ obtained by adding all $|A^{\mathrm{bin}}|$ singleton unary relations $\{a\}$ ($a \in A^{\mathrm{bin}}$). Clearly both $\mathbb{A}_G^{\mathrm{bin}}$ and $\mathbb{A}_G^{\mathrm{bin}, c}$ (as well as the compact structure $\mathbb{A}_G := (A; U_0, R_{\mathrm{dom}}, R_{\mathrm{edge}})$ and its singleton expansion $\mathbb{A}_G^c$) are computable from $G$ in time polynomial in $|V| + |E|$, with total tuple count $O(|V| + |E|)$.

Since $U_0 = \{0\}$ is a relation in every one of these structures, every polymorphism $f$ satisfies $f(0, \dots, 0) = 0$; hence **$B = \{0\}$ is automatically a subuniverse** of $\mathrm{Pol}(\mathbb{A}_G^{\mathrm{bin}})$, $\mathrm{Pol}(\mathbb{A}_G^{\mathrm{bin}, c})$, $\mathrm{Pol}(\mathbb{A}_G)$, and $\mathrm{Pol}(\mathbb{A}_G^c)$.

### 3.2 Completeness ($G$ is $3$-colorable $\implies$ $\{0\}$ absorbs)

**Proposition 3.1 (Completeness).**
*If $G$ admits a proper $3$-coloring $\chi : V \to C$, then there exists an idempotent ternary polymorphism $\widehat{\varphi}_\chi \in \mathrm{Pol}_3(\mathbb{A}_G^{\mathrm{bin}, c}) \subseteq \mathrm{Pol}_3(\mathbb{A}_G^{\mathrm{bin}})$ satisfying $\widehat{\varphi}_\chi(0, 0, x) = \widehat{\varphi}_\chi(0, x, 0) = \widehat{\varphi}_\chi(x, 0, 0) = 0$ for all $x \in A^{\mathrm{bin}}$. Consequently, $\{0\} \trianglelefteq \mathrm{Pol}(\mathbb{A}_G^{\mathrm{bin}, c})$ and $\{0\} \trianglelefteq \mathrm{Pol}(\mathbb{A}_G^{\mathrm{bin}})$ (and their restriction $\varphi_\chi := \widehat{\varphi}_\chi|_A$ witnesses $\{0\} \trianglelefteq \mathrm{Pol}(\mathbb{A}_G^c)$ and $\{0\} \trianglelefteq \mathrm{Pol}(\mathbb{A}_G)$).*

*Proof.* First define $\varphi_\chi : A^3 \to A$ on the base domain $A = \{0, 1, 2, 3\} \sqcup V \sqcup C$ by the following ordered priority rules for $(x_1, x_2, x_3) \in A^3$:
1. If at least two of $x_1, x_2, x_3$ equal $a$ for some $a \in \{0, 1, 2, 3\}$, output $a$. *(Since at most one value can appear at least twice among three arguments, this is unambiguous.)*
2. Otherwise, if $\{x_1, x_2, x_3\} = \{2, 3, u\}$ with $u \in V$, output $\chi(u) \in C$; if $\{x_1, x_2, x_3\} = \{2, 3, c\}$ with $c \in C$, output $c$.
3. Otherwise, if at least one $x_i$ belongs to $C$, output $x_{i^*}$ where $i^* := \min\{i \in \{1, 2, 3\} : x_i \in C\}$.
4. Otherwise, if at least one $x_i$ belongs to $V$, output $x_{j^*}$ where $j^* := \min\{i \in \{1, 2, 3\} : x_i \in V\}$.
5. Otherwise, output $x_1$.

We check the properties of $\varphi_\chi$ on $A$:
- *Idempotency:* For $x \in \{0, 1, 2, 3\}$, Rule 1 gives $\varphi_\chi(x, x, x) = x$. For $x \in C$, Rules 1–2 do not apply and Rule 3 outputs $x_1 = x$. For $x \in V$, Rules 1–3 do not apply and Rule 4 outputs $x_1 = x$.
- *$\{0\}$-absorption:* For every $x \in A$, Rule 1 gives $\varphi_\chi(0, 0, x) = \varphi_\chi(0, x, 0) = \varphi_\chi(x, 0, 0) = 0$.
- *Preservation of $R_{\mathrm{dom}}$ and $R_{\mathrm{edge}}$:* Let $R \in \{R_{\mathrm{dom}}, R_{\mathrm{edge}}\}$ (arity $r \in \{4, 5\}$) and let $t^{(1)}, t^{(2)}, t^{(3)} \in R$. Write $t^{(k)} = (a_k, b_k, c_k, \bar{x}^{(k)})$ where $\bar{x}^{(k)} \in A^{r - 3}$ (a single element for $R_{\mathrm{dom}}$, a pair for $R_{\mathrm{edge}}$), and let $(a, b, c, \bar{x}) := \varphi_\chi(t^{(1)}, t^{(2)}, t^{(3)})$. Observe that for every tuple $(a_k, b_k, c_k, \bar{x}^{(k)}) \in R$:
  - $a_k \in \{0, 1\}$ and $(b_k, c_k) \in \{(2, 2), (2, 3), (3, 3)\}$ (in particular $b_k \le c_k$ in $\{2, 3\}$);
  - $(b_k, c_k) = (2, 2) \iff \bar{x}^{(k)} = (2, \dots, 2)$, and $(b_k, c_k) = (3, 3) \iff \bar{x}^{(k)} = (3, \dots, 3)$;
  - $(b_k, c_k) = (2, 3) \iff \bar{x}^{(k)}$ belongs to $V \cup C$ (for $R_{\mathrm{dom}}$) or $E_{\mathrm{sym}} \cup K_3(C)$ (for $R_{\mathrm{edge}}$); moreover, if $a_k = 0$ and $(b_k, c_k) = (2, 3)$, then $\bar{x}^{(k)}$ lies in $C$ (resp. $K_3(C)$);
  - in every coordinate of $\bar{x}^{(k)}$, all entries lie simultaneously in $\{2\}$, simultaneously in $\{3\}$, simultaneously in $V$, or simultaneously in $C$.

  Since $a_k \in \{0, 1\}$ and $b_k, c_k \in \{2, 3\}$, Rule 1 computes $a, b, c$ by standard $2$-element majority; in particular $a \in \{0, 1\}$ and $(b, c) \in \{(2, 2), (2, 3), (3, 3)\}$ (because $b_k \le c_k$ for all $k$ implies $b \le c$). We check all three cases for $(b, c)$:
  1. *$(b, c) = (2, 2)$:* Since $\mathrm{maj}(c_1, c_2, c_3) = 2$, at least two indices $k$ satisfy $c_k = 2$, hence $(b_k, c_k) = (2, 2)$, hence $\bar{x}^{(k)} = (2, \dots, 2)$. Rule 1 therefore outputs $\bar{x} = (2, \dots, 2)$, giving $(a, 2, 2, 2, \dots, 2) \in R$.
  2. *$(b, c) = (3, 3)$:* Symmetrically, $\mathrm{maj}(b_1, b_2, b_3) = 3$ implies at least two indices $k$ satisfy $(b_k, c_k) = (3, 3)$ and $\bar{x}^{(k)} = (3, \dots, 3)$, so Rule 1 outputs $\bar{x} = (3, \dots, 3)$, giving $(a, 3, 3, 3, \dots, 3) \in R$.
  3. *$(b, c) = (2, 3)$:* Since $(b_k, c_k) \in \{(2, 2), (2, 3), (3, 3)\}$, neither $(2, 2)$ nor $(3, 3)$ can appear twice among the three tuples (otherwise $(b, c)$ would be $(2, 2)$ or $(3, 3)$). Thus at most one tuple has $\bar{x}^{(k)} = (2, \dots, 2)$ and at most one has $\bar{x}^{(k)} = (3, \dots, 3)$, so **Rule 1 never fires** on any coordinate of $\bar{x}$ (no value in $\{0, 1, 2, 3\}$ appears twice). There are two subcases:
     - *Subcase 3a: The multiset $\{(b_k, c_k)\}_{k=1}^3$ is $\{(2, 2), (3, 3), (2, 3)\}$.* Let $k^*$ be the unique index with $(b_{k^*}, c_{k^*}) = (2, 3)$. In every coordinate $s$ of $\bar{x}$, the triple of inputs has underlying set $\{2, 3, \bar{x}^{(k^*)}_s\}$, so **Rule 2 fires** on every coordinate $s$ simultaneously:
       - if $\bar{x}^{(k^*)} \in C$ (resp. $K_3(C)$), then $\bar{x} = \bar{x}^{(k^*)} \in C$ (resp. $K_3(C)$);
       - if $\bar{x}^{(k^*)} \in V$ (resp. $E_{\mathrm{sym}}$), then $\bar{x} = \chi(\bar{x}^{(k^*)})$, which lies in $C$ (resp. $K_3(C)$ because $\chi$ is a proper $3$-coloring of $G$!).
       In either case, $(a, 2, 3, \bar{x}) \in \{0, 1\} \times \{(2, 3)\} \times C$ (resp. $K_3(C)$), which is contained in $R$ for both $a = 0$ and $a = 1$.
     - *Subcase 3b: At least two indices $k$ satisfy $(b_k, c_k) = (2, 3)$.* Then at least two tuples have $\bar{x}^{(k)}$ in $V \cup C$ (resp. $E_{\mathrm{sym}} \cup K_3(C)$), so **Rule 2 never fires** on any coordinate of $\bar{x}$. Let $I_C := \{k \in \{1, 2, 3\} : \bar{x}^{(k)} \text{ has entries in } C\}$ and $I_V := \{k \in \{1, 2, 3\} : \bar{x}^{(k)} \text{ has entries in } V\}$. Because all entries of $\bar{x}^{(k)}$ lie simultaneously in the same block, $I_C$ and $I_V$ are identical across all coordinates of $\bar{x}$, and $I_C \cup I_V \neq \emptyset$:
       - If $I_C \neq \emptyset$, Rule 3 fires on every coordinate of $\bar{x}$ with the **same** index $i^* = \min I_C$, outputting $\bar{x} = \bar{x}^{(i^*)} \in C$ (resp. $K_3(C)$), so $(a, 2, 3, \bar{x}) \in R$ for both $a = 0$ and $a = 1$.
       - If $I_C = \emptyset$, then every index $k$ with $(b_k, c_k) = (2, 3)$ must have $\bar{x}^{(k)}$ in $V$ (resp. $E_{\mathrm{sym}}$), which forces $a_k = 1$ for every such $k$ (since the $a_k = 0$, $(b_k, c_k) = (2, 3)$ slice contains only $C$ / $K_3(C)$). Because there are at least two such indices, $a = \mathrm{maj}(a_1, a_2, a_3) = 1$. Rule 4 then fires on every coordinate of $\bar{x}$ with the **same** index $j^* = \min I_V$, outputting $\bar{x} = \bar{x}^{(j^*)} \in V$ (resp. $E_{\mathrm{sym}}$), so $(1, 2, 3, \bar{x}) \in R$.

  Hence $\varphi_\chi$ preserves both $R_{\mathrm{dom}}$ and $R_{\mathrm{edge}}$.

Now extend $\varphi_\chi$ to $\widehat{\varphi}_\chi : (A^{\mathrm{bin}})^3 \to A^{\mathrm{bin}}$ blockwise:
$$\widehat{\varphi}_\chi(x_1, x_2, x_3) \;:=\; \begin{cases}
\varphi_\chi(x_1, x_2, x_3) \in A & \text{if } x_1, x_2, x_3 \in A, \\
\varphi_\chi(x_1, x_2, x_3) \in R_{\mathrm{dom}} & \text{if } x_1, x_2, x_3 \in R_{\mathrm{dom}} \text{ (coordinatewise)}, \\
\varphi_\chi(x_1, x_2, x_3) \in R_{\mathrm{edge}} & \text{if } x_1, x_2, x_3 \in R_{\mathrm{edge}} \text{ (coordinatewise)}, \\
0 & \text{if mixed across blocks and at least two of } x_1, x_2, x_3 \text{ equal } 0, \\
x_1 & \text{otherwise.}
\end{cases}$$
Because $\varphi_\chi$ preserves $R_{\mathrm{dom}}$ and $R_{\mathrm{edge}}$, $\widehat{\varphi}_\chi$ is well-defined. It is idempotent on all of $A^{\mathrm{bin}}$ (since equal triples stay in a single block where $\varphi_\chi$ is idempotent), hence preserves every singleton unary relation $\{a\}$ ($a \in A^{\mathrm{bin}}$) including $U_0 = \{0\}$. It satisfies $\widehat{\varphi}_\chi(0, 0, x) = \widehat{\varphi}_\chi(0, x, 0) = \widehat{\varphi}_\chi(x, 0, 0) = 0$ for every $x \in A^{\mathrm{bin}}$ (from Rule 1 if $x \in A$, and the fourth case if $x \notin A$). Finally, for any $i \in \{1, 2, 3, 4\}$ and any three pairs $(t^{(1)}, t^{(1)}_i), (t^{(2)}, t^{(2)}_i), (t^{(3)}, t^{(3)}_i) \in Q_i$, we have $t^{(1)}, t^{(2)}, t^{(3)} \in R_{\mathrm{dom}}$ and $t^{(1)}_i, t^{(2)}_i, t^{(3)}_i \in A$, so
$$\widehat{\varphi}_\chi\big((t^{(1)}, t^{(1)}_i), (t^{(2)}, t^{(2)}_i), (t^{(3)}, t^{(3)}_i)\big) = \big(\varphi_\chi(t^{(1)}, t^{(2)}, t^{(3)}),\; \varphi_\chi(t^{(1)}_i, t^{(2)}_i, t^{(3)}_i)\big) = (t^*, t^*_i) \in Q_i,$$
where $t^* := \varphi_\chi(t^{(1)}, t^{(2)}, t^{(3)}) \in R_{\mathrm{dom}}$. Identically, $\widehat{\varphi}_\chi$ preserves $P_1, \dots, P_5$. Therefore $\widehat{\varphi}_\chi \in \mathrm{Pol}_3(\mathbb{A}_G^{\mathrm{bin}, c}) \subseteq \mathrm{Pol}_3(\mathbb{A}_G^{\mathrm{bin}})$ directly witnesses $\{0\} \trianglelefteq \mathrm{Pol}(\mathbb{A}_G^{\mathrm{bin}, c})$ and $\{0\} \trianglelefteq \mathrm{Pol}(\mathbb{A}_G^{\mathrm{bin}})$. (Moreover, setting $d_0(x, y, z) := x$, $d_1(x, y, z) := \widehat{\varphi}_\chi(x, x, y)$, $d_2(x, y, z) := \widehat{\varphi}_\chi(x, y, z)$, $d_3(x, y, z) := \widehat{\varphi}_\chi(y, z, z)$, and $d_4(x, y, z) := z$ yields an explicit Jónsson absorption chain witnessing $\{0\} \trianglelefteq_J \mathrm{Pol}(\mathbb{A}_G^{\mathrm{bin}, c}) \subseteq \mathrm{Pol}(\mathbb{A}_G^{\mathrm{bin}})$, since idempotency and $\{0\}$-absorption of $\widehat{\varphi}_\chi$ give $d_i(0, A^{\mathrm{bin}}, 0) = \{0\}$ for all $0 \le i \le 4$ and $d_0(x, y, y) = x = d_1(x, x, y)$, $d_1(x, y, y) = \widehat{\varphi}_\chi(x, x, y) = d_2(x, x, y)$, $d_2(x, y, y) = \widehat{\varphi}_\chi(x, y, y) = d_3(x, x, y)$, $d_3(x, y, y) = y = d_4(x, x, y)$.) $\square$

### 3.3 Soundness ($\{0\}$ absorbs $\implies$ $G$ is $3$-colorable)

**Proposition 3.2 (Soundness).**
*Let $\mathbb{D}$ be any one of $\mathbb{A}_G$, $\mathbb{A}_G^c$, $\mathbb{A}_G^{\mathrm{bin}}$, or $\mathbb{A}_G^{\mathrm{bin}, c}$, with universe $D$. If either $\{0\} \trianglelefteq \mathrm{Pol}(\mathbb{D})$ or $\{0\} \trianglelefteq_J \mathrm{Pol}(\mathbb{D})$, then $G$ is $3$-colorable.*

*Proof.* By Lemma 2.2, there exists a ternary polymorphism $\varphi \in \mathrm{Pol}_3(\mathbb{D})$ satisfying
$$\varphi(0, 0, 1) = 0, \qquad \varphi(2, 3, 2) = 2, \qquad \varphi(2, 3, 3) = v^* \neq 2.$$
If $\mathbb{D} \in \{\mathbb{A}_G, \mathbb{A}_G^c\}$, $\varphi$ directly preserves $R_{\mathrm{dom}}$ and $R_{\mathrm{edge}}$; if $\mathbb{D} \in \{\mathbb{A}_G^{\mathrm{bin}}, \mathbb{A}_G^{\mathrm{bin}, c}\}$, Lemma 2.1(2) ensures that $\varphi$ preserves both $R_{\mathrm{dom}}$ (via $Q_1, \dots, Q_4$) and $R_{\mathrm{edge}}$ (via $P_1, \dots, P_5$).

Define $\chi : V \to D$ by $\chi(v) := \varphi(2, 3, v)$ for every $v \in V$.
1. *Domain restriction ($v^* = 3$ and $\chi(v) \in C$):* For any $v \in V$, consider the three tuples
   $$t^{(1)} = (0, 2, 2, 2), \qquad t^{(2)} = (0, 3, 3, 3), \qquad t^{(3)} = (1, 2, 3, v) \;\in\; R_{\mathrm{dom}}.$$
   Since $\varphi$ preserves $R_{\mathrm{dom}}$,
   $$\varphi(t^{(1)}, t^{(2)}, t^{(3)}) \;=\; \big(\varphi(0, 0, 1),\; \varphi(2, 3, 2),\; \varphi(2, 3, 3),\; \varphi(2, 3, v)\big) \;=\; (0, 2, v^*, \chi(v)) \;\in\; R_{\mathrm{dom}}.$$
   By definition of $R_{\mathrm{dom}}$, the tuples in $R_{\mathrm{dom}}$ beginning with $(0, 2)$ are precisely $(0, 2, 2, 2)$ and $(0, 2, 3, c)$ for $c \in C$. Because $v^* \neq 2$ and $|V| \ge 1$, this forces $v^* = 3$ and $\chi(v) \in C$ for every $v \in V$.
2. *Proper edge coloring:* For any edge $\{u, w\} \in E$, we have $(u, w) \in E_{\mathrm{sym}}$, so the three tuples
   $$s^{(1)} = (0, 2, 2, 2, 2), \qquad s^{(2)} = (0, 3, 3, 3, 3), \qquad s^{(3)} = (1, 2, 3, u, w)$$
   all belong to $R_{\mathrm{edge}}$. Since $\varphi$ preserves $R_{\mathrm{edge}}$ and $v^* = 3$,
   $$\varphi(s^{(1)}, s^{(2)}, s^{(3)}) \;=\; \big(0, 2, 3, \chi(u), \chi(w)\big) \;\in\; R_{\mathrm{edge}}.$$
   By definition of $R_{\mathrm{edge}}$, the tuples in $R_{\mathrm{edge}}$ beginning with $(0, 2, 3)$ are precisely $(0, 2, 3, c_1, c_2)$ for $(c_1, c_2) \in K_3(C)$, so $(\chi(u), \chi(w)) \in K_3(C)$, i.e. $\chi(u) \neq \chi(w)$.

Hence $\chi : V \to C$ is a proper $3$-coloring of $G$. $\square$

Propositions 3.1 and 3.2 together with Barto–Bulín Theorem 1.2 complete the proof of **Theorem 1**. $\square$

---

## 4. Proof of Theorem 2: $\mathsf{DP}$-Completeness Without the Subuniverse Promise ($|B| = 1$)

### 4.1 Membership in $\mathsf{DP}$

**Proposition 4.1.** *The unpromised singleton-absorption problem (given a finite relational structure $\mathbb{A}$ and an element $b \in A$, decide whether $\{b\} \le \mathrm{Pol}(\mathbb{A})$ and $\{b\} \trianglelefteq \mathrm{Pol}(\mathbb{A})$, equivalently $\{b\} \le \mathrm{Pol}(\mathbb{A})$ and $\{b\} \trianglelefteq_J \mathrm{Pol}(\mathbb{A})$) belongs to $\mathsf{DP}$.*

*Proof.* Let $\mathbb{A}^c$ be the relational structure obtained from $\mathbb{A}$ in polynomial time by adding all $|A|$ singleton unary relations $\{a\}$ ($a \in A$). We claim that $\{b\}$ is an absorbing subuniverse of $\mathrm{Pol}(\mathbb{A})$ if and only if both:
- **(C1)** $\{b\} \le \mathrm{Pol}(\mathbb{A})$, and
- **(C2)** $\{b\} \trianglelefteq \mathrm{Pol}(\mathbb{A}^c)$.

Indeed, if $\{b\}$ is an absorbing subuniverse of $\mathrm{Pol}(\mathbb{A})$, then (C1) holds and any witnessing absorption term $t \in \mathrm{Pol}(\mathbb{A})$ is idempotent by definition, hence preserves every singleton $\{a\}$ and lies in $\mathrm{Pol}(\mathbb{A}^c)$, proving (C2). Conversely, if (C1) and (C2) hold, any absorption term $t \in \mathrm{Pol}(\mathbb{A}^c)$ witnessing (C2) also belongs to $\mathrm{Pol}(\mathbb{A}) \supseteq \mathrm{Pol}(\mathbb{A}^c)$, so together with (C1) it witnesses that $\{b\}$ is an absorbing subuniverse of $\mathrm{Pol}(\mathbb{A})$. (By Barto–Bulín Theorem 1.1, whenever (C1) holds, $\{b\} \trianglelefteq \mathrm{Pol}(\mathbb{A}) \iff \{b\} \trianglelefteq_J \mathrm{Pol}(\mathbb{A})$.)

By Lemma 2.3, (C1) fails if and only if there exists $g : A \to A$ with $g(b) \neq b$ preserving every relation of $\mathbb{A}$ — a condition verifiable in polynomial time given $g$ — so **(C1) $\in \mathsf{coNP}$**. On the other hand, $\{b\}$ is automatically a subuniverse of $\mathrm{Pol}(\mathbb{A}^c)$ (since $\{b\}$ is a relation of $\mathbb{A}^c$), so by Barto–Bulín Theorem 1.2, **(C2) $\in \mathsf{NP}$**. Therefore the conjunction $\text{(C1)} \wedge \text{(C2)}$ belongs to $\mathsf{DP}$. $\square$

### 4.2 $\mathsf{DP}$-Hardness on Arity $\le 2$ with Fixed Signature

We give a polynomial-time many-one reduction from the canonical $\mathsf{DP}$-complete problem **`3COL-NON3COL`**: given a pair of finite simple graphs $(G_1, G_2)$ with $G_1 = (V_1, E_1)$, $G_2 = (V_2, E_2)$ ($|V_1|, |V_2| \ge 1$), decide whether $G_1$ is $3$-colorable **and** $G_2$ is **not** $3$-colorable. (Since `3COL` is $\mathsf{NP}$-complete and $\overline{\text{3COL}}$ is $\mathsf{coNP}$-complete, any $L_1 \cap L_2 \in \mathsf{DP}$ reduces via $x \mapsto (G_1(x), G_2(x))$ to `3COL-NON3COL`.)

Fix disjoint $3$-element color sets $C_1 := \{r_1, g_1, b_1\}$ and $C_2 := \{r_2, g_2, b_2\}$, and disjoint sets $V_1, V_2$ and $\{0, 0', 1, 2, 3\}$. Form the base domain:
$$A_{1, 2} \;:=\; \{0, 0', 1, 2, 3\} \;\sqcup\; V_1 \;\sqcup\; C_1 \;\sqcup\; V_2 \;\sqcup\; C_2, \qquad B := \{0\}.$$
Define five relations on $A_{1, 2}$:
- $U_{0, 0'} := \{0, 0'\}$ (arity $1$);
- $R_{\mathrm{dom}}' := \big(\{0, 0', 1\} \times \{(2, 2, 2), (3, 3, 3)\}\big) \cup \big(\{0, 0'\} \times \{(2, 3)\} \times C_1\big) \cup \big(\{1\} \times \{(2, 3)\} \times (V_1 \cup C_1)\big)$ (arity $4$);
- $R_{\mathrm{edge}}' := \big(\{0, 0', 1\} \times \{(2, 2, 2, 2), (3, 3, 3, 3)\}\big) \cup \big(\{0, 0'\} \times \{(2, 3)\} \times K_3(C_1)\big) \cup \big(\{1\} \times \{(2, 3)\} \times (E_{1, \mathrm{sym}} \cup K_3(C_1))\big)$ (arity $5$);
- $D_2 := \big(\{0\} \times (V_2 \cup C_2)\big) \cup \big(\{0'\} \times C_2\big)$ (arity $2$);
- $E_2^{\mathrm{rel}} := \big(\{0\} \times (E_{2, \mathrm{sym}} \cup K_3(C_2))\big) \cup \big(\{0'\} \times K_3(C_2)\big)$ (arity $3$).

Now form the **purely binary** relational structure $\mathbb{A}_{G_1, G_2}^{\mathrm{bin}}$ on
$$A_{1, 2}^{\mathrm{bin}} \;:=\; A_{1, 2} \;\sqcup\; R_{\mathrm{dom}}' \;\sqcup\; R_{\mathrm{edge}}' \;\sqcup\; E_2^{\mathrm{rel}}$$
with the **fixed finite signature of $14$ relations of arity at most $2$**:
- $U_{0, 0'}$ (unary) and $D_2$ (binary);
- $Q_1, \dots, Q_4$ (incidence projections of $R_{\mathrm{dom}}'$, binary);
- $P_1, \dots, P_5$ (incidence projections of $R_{\mathrm{edge}}'$, binary);
- $S_1, S_2, S_3$ (incidence projections of $E_2^{\mathrm{rel}}$, binary).

Clearly $|A_{1, 2}| = |V_1| + |V_2| + 11$, $|R_{\mathrm{dom}}'| = |V_1| + 15$, $|R_{\mathrm{edge}}'| = 2|E_1| + 24$, $|D_2| = |V_2| + 6$, $|E_2^{\mathrm{rel}}| = 2|E_2| + 12$, and $|A_{1, 2}^{\mathrm{bin}}| = 2|V_1| + 2|E_1| + |V_2| + 2|E_2| + 62$, so $\mathbb{A}_{G_1, G_2}^{\mathrm{bin}}$ is constructed in polynomial time.

**Proposition 4.2 (Exact Characterization of Subuniverse and Absorption for $\mathbb{A}_{G_1, G_2}^{\mathrm{bin}}$).**
1. *$\{0\} \le \mathrm{Pol}(\mathbb{A}_{G_1, G_2}^{\mathrm{bin}}) \iff G_2$ is **not** $3$-colorable.*
2. *$\{0\} \trianglelefteq \mathrm{Pol}((\mathbb{A}_{G_1, G_2}^{\mathrm{bin}})^c) \iff G_1$ is $3$-colorable.*

*Consequently, $\{0\}$ is an absorbing (equivalently, Jónsson absorbing) subuniverse of $\mathrm{Pol}(\mathbb{A}_{G_1, G_2}^{\mathrm{bin}})$ if and only if $(G_1, G_2) \in \text{\upshape 3COL-NON3COL}$.*

*Proof.*
1. *Subuniverse equivalence:* By Lemma 2.3, $\{0\} \not\le \mathrm{Pol}(\mathbb{A}_{G_1, G_2}^{\mathrm{bin}})$ iff there exists $g \in \mathrm{End}(\mathbb{A}_{G_1, G_2}^{\mathrm{bin}})$ with $g(0) \neq 0$.
   - *($\exists g$ with $g(0) \neq 0 \implies G_2$ $3$-colorable):* Since $g$ preserves $U_{0, 0'} = \{0, 0'\}$ and $g(0) \neq 0$, we must have $g(0) = 0'$. Since $g$ preserves $D_2$, for every $v \in V_2$, $(0, v) \in D_2 \implies (0', g(v)) \in D_2 \implies g(v) \in C_2$. By Lemma 2.1(2), $g$ preserves $E_2^{\mathrm{rel}}$ (via $S_1, S_2, S_3$), so for every $\{u, w\} \in E_2$, $(0, u, w) \in E_2^{\mathrm{rel}} \implies (0', g(u), g(w)) \in E_2^{\mathrm{rel}} \implies (g(u), g(w)) \in K_3(C_2)$. Thus $g|_{V_2} : V_2 \to C_2$ is a proper $3$-coloring of $G_2$.
   - *($G_2$ $3$-colorable $\implies \exists g$ with $g(0) \neq 0$):* Given a proper $3$-coloring $\chi_2 : V_2 \to C_2$, define $g_0 : A_{1, 2} \to A_{1, 2}$ by $g_0(0) := 0'$, $g_0(v) := \chi_2(v)$ for $v \in V_2$, and $g_0(x) := x$ for all $x \in A_{1, 2} \setminus (\{0\} \cup V_2)$. Direct inspection shows $g_0$ preserves $U_{0, 0'}$ ($g_0(0) = g_0(0') = 0'$), $D_2$ ($(0, v) \mapsto (0', \chi_2(v))$; $(0, c), (0', c) \mapsto (0', c)$), $E_2^{\mathrm{rel}}$ ($(0, u, w) \mapsto (0', \chi_2(u), \chi_2(w)) \in \{0'\} \times K_3(C_2)$; $(0, c_1, c_2), (0', c_1, c_2) \mapsto (0', c_1, c_2)$), and both $R_{\mathrm{dom}}'$ and $R_{\mathrm{edge}}'$ (since $g_0$ fixes $\{1, 2, 3\} \cup V_1 \cup C_1$ pointwise and maps the $0$-slice identically onto the $0'$-slice). Extending $g_0$ coordinatewise to $R_{\mathrm{dom}}'$, $R_{\mathrm{edge}}'$, and $E_2^{\mathrm{rel}}$ yields $g \in \mathrm{End}(\mathbb{A}_{G_1, G_2}^{\mathrm{bin}})$ preserving $U_{0, 0'}, D_2, Q_1\dots Q_4, P_1\dots P_5, S_1\dots S_3$ with $g(0) = 0' \neq 0$.

2. *Absorption equivalence:*
   - *($\Rightarrow$):* If $\{0\} \trianglelefteq \mathrm{Pol}((\mathbb{A}_{G_1, G_2}^{\mathrm{bin}})^c)$, Lemma 2.2 yields $\varphi \in \mathrm{Pol}_3((\mathbb{A}_{G_1, G_2}^{\mathrm{bin}})^c) \subseteq \mathrm{Pol}_3(\mathbb{A}_{G_1, G_2}^{\mathrm{bin}})$ with $\varphi(0, 0, 1) = 0$, $\varphi(2, 3, 2) = 2$, and $\varphi(2, 3, 3) = v^* \neq 2$. By Lemma 2.1(2), $\varphi$ preserves $R_{\mathrm{dom}}'$ and $R_{\mathrm{edge}}'$. Because the tuples of $R_{\mathrm{dom}}'$ beginning with $(0, 2)$ are precisely $(0, 2, 2, 2)$ and $(0, 2, 3, c)$ for $c \in C_1$, and the tuples of $R_{\mathrm{edge}}'$ beginning with $(0, 2, 3)$ are precisely $(0, 2, 3, c_1, c_2)$ for $(c_1, c_2) \in K_3(C_1)$, the exact argument of Proposition 3.2 (with $|V_1| \ge 1$) forces $v^* = 3$ and shows $\chi_1(v) := \varphi(2, 3, v) \in C_1$ is a proper $3$-coloring of $G_1$.
   - *($\Leftarrow$):* Given a proper $3$-coloring $\chi_1 : V_1 \to C_1$, define $\varphi_{\chi_1} : A_{1, 2}^3 \to A_{1, 2}$ by the ordered rules for $(x_1, x_2, x_3) \in A_{1, 2}^3$:
     1. If at least two of $x_1, x_2, x_3$ equal $a$ for some $a \in \{0, 0', 1, 2, 3\}$, output $a$.
     2. Otherwise, if $\{x_1, x_2, x_3\} = \{0, 0', 1\}$, output $0$.
     3. Otherwise, if $\{x_1, x_2, x_3\} = \{2, 3, u\}$ with $u \in V_1$, output $\chi_1(u) \in C_1$; if $\{x_1, x_2, x_3\} = \{2, 3, c\}$ with $c \in C_1$, output $c$.
     4. Otherwise, if any $x_i \in C_1 \cup C_2$, output $x_{i^*}$ where $i^* := \min\{i : x_i \in C_1 \cup C_2\}$.
     5. Otherwise, if any $x_i \in V_1 \cup V_2$, output $x_{j^*}$ where $j^* := \min\{i : x_i \in V_1 \cup V_2\}$.
     6. Otherwise, output $x_1$.

     Clearly $\varphi_{\chi_1}$ is idempotent, satisfies $\varphi_{\chi_1}(0, 0, x) = \varphi_{\chi_1}(0, x, 0) = \varphi_{\chi_1}(x, 0, 0) = 0$ for all $x \in A_{1, 2}$, and preserves $U_{0, 0'}$ (by Rule 1, since any triple in $\{0, 0'\}^3$ has a majority). We verify preservation of the remaining four relations on $A_{1, 2}$:
     - *$R_{\mathrm{dom}}'$ and $R_{\mathrm{edge}}'$:* On coordinate 1 (taking values in $\{0, 0', 1\}$), Rules 1–2 output $1$ if and only if at least two inputs equal $1$, and output an element of $\{0, 0'\}$ if and only if at least two inputs lie in $\{0, 0'\}$. Because the $0$-slice and $0'$-slice of $R_{\mathrm{dom}}'$ (resp. $R_{\mathrm{edge}}'$) are identical, the exact case analysis of Proposition 3.1 (using Rules 1, 3, 4, 5 in place of Rules 1, 2, 3, 4) verifies that $\varphi_{\chi_1}$ preserves both $R_{\mathrm{dom}}'$ and $R_{\mathrm{edge}}'$.
     - *$D_2$ and $E_2^{\mathrm{rel}}$:* Let $t^{(1)}, t^{(2)}, t^{(3)} \in R \in \{D_2, E_2^{\mathrm{rel}}\}$, writing $t^{(k)} = (a_k, \bar{x}^{(k)})$ with $a_k \in \{0, 0'\}$ and $\bar{x}^{(k)}$ in $V_2 \cup C_2$ (resp. $E_{2, \mathrm{sym}} \cup K_3(C_2)$). Note that $a = \varphi_{\chi_1}(a_1, a_2, a_3)$ is the majority in $\{0, 0'\}$, and Rules 1–3 never fire on any coordinate of $\bar{x}$ (whose inputs lie exclusively in $V_2 \cup C_2$). Let $I_{C_2} := \{k : \bar{x}^{(k)} \text{ has entries in } C_2\}$ and $I_{V_2} := \{k : \bar{x}^{(k)} \text{ has entries in } V_2\}$.
       - If $a = 0'$, at least two indices satisfy $a_k = 0'$, hence lie in $I_{C_2} \neq \emptyset$. Rule 4 fires on every coordinate of $\bar{x}$ with the same index $i^* = \min I_{C_2}$, outputting $(0', \bar{x}^{(i^*)}) \in R$.
       - If $a = 0$, either $I_{C_2} \neq \emptyset$ (Rule 4 outputs $(0, \bar{x}^{(i^*)}) \in \{0\} \times C_2$ or $\{0\} \times K_3(C_2) \subseteq R$), or $I_{C_2} = \emptyset$ and $I_{V_2} = \{1, 2, 3\}$ (Rule 5 outputs $(0, \bar{x}^{(1)}) \in R$).

     Finally, extending $\varphi_{\chi_1}$ blockwise to $\widehat{\varphi}_{\chi_1} : (A_{1, 2}^{\mathrm{bin}})^3 \to A_{1, 2}^{\mathrm{bin}}$ (coordinatewise on $R_{\mathrm{dom}}'$, $R_{\mathrm{edge}}'$, and $E_2^{\mathrm{rel}}$; returning $0$ on mixed triples containing at least two $0$'s, and $x_1$ on all other mixed triples) yields an idempotent $\{0\}$-absorbing ternary polymorphism of $(\mathbb{A}_{G_1, G_2}^{\mathrm{bin}})^c$ preserving all $14$ relations $U_{0, 0'}, D_2, Q_1\dots Q_4, P_1\dots P_5, S_1\dots S_3$ and all singletons. $\square$

Propositions 4.1 and 4.2 complete the proof of **Theorem 2**. $\square$

---

## 5. Verification Summary

All constructions, completeness polymorphisms, explicit Jónsson chains, soundness obstructions, pp-definitions, and endomorphism tests in Theorems 1 and 2 are independently verified with exact finite-domain arithmetic (zero floating-point operations) in `verify.py`:
1. **Suite 1 (Theorem 1 Completeness — Compact & Purely Binary):** Exhaustive verification on YES graphs $K_1$ (no edges), $K_2$, $K_2 \sqcup K_1$ (isolated vertex), $P_3$, $K_3$, and $C_4$ checking exact domain/relation cardinalities, idempotency, $\{0\}$-absorption, the explicit $4$-step Jónsson absorption chain $d_0..d_4$, preservation of every relation of $\mathbb{A}_G^c$ and $\mathbb{A}_G^{\mathrm{bin}, c}$ across all triples of tuples, exact Lemma 2.1(1) pp-recovery, and witness extraction of a proper $3$-coloring.
2. **Suite 2 (Theorem 1 Soundness & Direct Extraction):** Exact Lemma 2.1(1) pp-recovery and exact backtracking refutation on non-$3$-colorable graphs $G = K_4$ and the odd wheel $W_5$ proving that NO partial ternary polymorphism values $(0, 0, 1) \mapsto 0$, $(2, 3, 2) \mapsto 2$, $(2, 3, 3) \mapsto v^* \neq 2$, $(2, 3, v) \mapsto \chi(v)$ satisfy the $R_{\mathrm{dom}}$ and $R_{\mathrm{edge}}$ constraints (while removing one edge from $K_4$ immediately yields a valid witness with $v^* = 3$), plus a concrete verification of Lemma 2.2's hybrid extraction on a $5$-ary absorption term for $K_3$.
3. **Suite 3 (Theorem 2 $\mathsf{DP}$-Completeness — All 4 Truth-Table Quadrants):** Full verification on all four pairs $(G_1, G_2) \in \{K_3, K_4\}^2$ for the $14$-relation binary structure $\mathbb{A}_{G_1, G_2}^{\mathrm{bin}}$: exact cardinality checks; exact Lemma 2.1(1) pp-recovery for $R_{\mathrm{dom}}', R_{\mathrm{edge}}', E_2^{\mathrm{rel}}$; exhaustive preservation check of $\widehat{\varphi}_{\chi_1}$ across ALL triples of ALL $14$ relations (plus idempotency and $\{0\}$-absorption) whenever $G_1 = K_3$; exact refutation of the critical ternary witness whenever $G_1 = K_4$; explicit endomorphism preservation check of $g_{\chi_2}$ (with $g_{\chi_2}(0) = 0' \neq 0$) across ALL $14$ relations whenever $G_2 = K_3$; and exact backtracking proof that no endomorphism $g \in \mathrm{End}(\mathbb{A}_{G_1, K_4}^{\mathrm{bin}})$ satisfies $g(0) \neq 0$ whenever $G_2 = K_4$.
4. **Suite 4 (Zero-Float AST Audit):** Parses `verify.py` via Python `ast` and verifies zero floating-point constants, `float()` calls, or true-division `/` operators.
