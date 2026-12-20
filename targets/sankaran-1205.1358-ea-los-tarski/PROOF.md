# Łoś–Tarski Preservation Theorem in the Finite for the Full $\exists^* \forall$ Fragment with Equality

**Target:** Abhisekh Sankaran, Bharat Adsul, Vivek Madan, Pritish Kamath, and Supratik Chakraborty, *"Preservation under Substructures modulo Bounded Cores"*, `arXiv:1205.1358` (*WoLLIC 2012*, LNCS 7456, `doi:10.1007/978-3-642-32621-9_22`), Section 6 (*Additional observations on Łoś–Tarski theorem over the class of all finite structures*, `Wollic12-techreport-v2.2.tex`, L1334, L1533–1541, item 1):

> *"This then leaves open only the following cases to investigate for ŁT in the finite for purely relational vocabularies.*
> *1. Full $\exists^*\forall$ fragment (in particular, the 'with-equality' case)"*

**Verdict:** **TRUE (completely proved, with an explicit finite quantifier bound $n(k, \tau)$).** For every finite purely relational vocabulary $\tau$ (arbitrary relation arities, equality permitted), every integer $k \ge 0$, and every sentence $\phi = \exists x_1 \cdots \exists x_k \forall y \, \psi(x_1, \dots, x_k, y)$ in $\mathrm{FO}(\tau)$ (with $\psi$ quantifier-free, arbitrary equality comparisons allowed), if $\phi$ is preserved under substructures over the class $\mathcal{F}$ of all finite $\tau$-structures, then $\phi$ is equivalent over $\mathcal{F}$ to the universal sentence
$$\varphi := \forall z_1 \cdots \forall z_n \, \phi|_{\{z_1, \dots, z_n\}},$$
where $n = n(k, \tau)$ is given explicitly by the finite recursion below. *(Moreover, the identical proof works over the class of all structures [finite and infinite], and extends to vocabularies with finitely many constants $C_\tau$ by initializing $U_{-1} := \{c^M : c \in C_\tau\}$, setting $A := U_{-1} \cup \{a_i : i \in I_R\}$, and relativizing to $\{z_1, \dots, z_n\} \cup C_\tau$; see Remark 1.)*

---

## 1. Preliminaries & Conventions

- Let $\tau$ be a finite purely relational vocabulary (no function symbols or constants; 0-ary relation symbols allowed). Let $\mathcal{F}$ be the class of all (nonempty) finite $\tau$-structures, following the standard finite-model-theory convention of `1205.1358` (L1351, L1370). *(Remark: if the empty structure $\emptyset$ is also permitted in $\mathcal{F}$: for $k = 0$, $\phi = \forall y \, \psi(y)$ is already universal; for $k \ge 1$, $\emptyset \not\models \exists x_1 \cdots$, so any $\phi \in \mathrm{PS}(\mathcal{F})$ has no nonempty finite models either [else $\emptyset \subseteq M \implies \emptyset \models \phi$, contradiction], making $\phi$ unsatisfiable over $\mathcal{F}$ and equivalent to the quantifier-free (0-quantifier universal) contradiction $\bot$.)*
- We write $N \subseteq M$ if $N$ is an induced substructure of $M$, and $M[X]$ for the substructure of $M$ induced by a nonempty subset $X \subseteq M$. (We abuse notation slightly by writing $M$ for both a structure and its universe.)
- For a sentence $\phi = \exists x_1 \cdots \exists x_k \forall y \, \psi(x_1, \dots, x_k, y)$ with $\psi$ quantifier-free (possibly using equality $=$ freely between any variables) and an integer $n \ge 1$, the relativized formula $\phi|_{\{z_1, \dots, z_n\}}$ is the quantifier-free formula obtained by replacing each $\exists x_i$ with $\bigvee_{\ell=1}^n [x_i \mapsto z_\ell]$ and $\forall y$ with $\bigwedge_{m=1}^n [y \mapsto z_m]$. Thus $\varphi := \forall z_1 \cdots \forall z_n \, \phi|_{\{z_1, \dots, z_n\}}$ is a universal sentence of $\mathrm{FO}(\tau)$, and for any $M \in \mathcal{F}$,
  $$M \models \varphi \iff \text{every nonempty subset } X \subseteq M \text{ with } |X| \le n \text{ satisfies } M[X] \models \phi.$$
- We write $\phi \in \mathrm{PS}(\mathcal{F})$ if whenever $M \in \mathcal{F}$, $N \subseteq M$, $N \in \mathcal{F}$, and $M \models \phi$, we also have $N \models \phi$.

---

## 2. Explicit Bound & Main Theorem

Define the recursive sequence of nonnegative integers $(u_j, S_j)_{j \ge 0}$ depending only on $k \ge 0$ and $\tau$:
$$u_{-1} := 0, \qquad S_j := 2^{\,\sum_{R \in \tau,\, \mathrm{ar}(R) \ge 1} (u_{j-1} + 1)^{\mathrm{ar}(R)}}, \qquad u_j := u_{j-1} + k S_j \quad (0 \le j \le k),$$
and set
$$n(k, \tau) := u_k + (k + 1) S_k.$$
*(For $k = 0$: $u_0 = 0$, $S_0 = 2^{|\{R \in \tau : \mathrm{ar}(R) \ge 1\}|}$, and $n(0, \tau) = S_0$, though $\phi = \forall y \, \psi(y)$ is already universal with 1 quantifier.)*

**Theorem.** *Let $\tau$ be a finite purely relational vocabulary, let $k \ge 0$, and let $\phi = \exists x_1 \cdots \exists x_k \forall y \, \psi(x_1, \dots, x_k, y) \in \mathrm{FO}(\tau)$ (with $\psi$ quantifier-free, equality permitted). If $\phi \in \mathrm{PS}(\mathcal{F})$, then $\phi$ is equivalent over $\mathcal{F}$ to the universal sentence $\varphi = \forall z_1 \cdots \forall z_n \, \phi|_{\{z_1, \dots, z_n\}}$, where $n := n(k, \tau)$.*

### Proof

If $k = 0$, then $\phi = \forall y \, \psi(y)$ is already universal (and $M \models \varphi \implies M \models \phi$ directly because every singleton $\{y\}$ satisfies $\psi(y)$). Assume now $k \ge 1$.

**Forward implication ($\phi \implies \varphi$):** Let $M \in \mathcal{F}$ with $M \models \phi$. Every nonempty subset $X \subseteq M$ with $|X| \le n$ induces a finite substructure $M[X] \subseteq M$ in $\mathcal{F}$; since $\phi \in \mathrm{PS}(\mathcal{F})$, $M[X] \models \phi$. Hence $M \models \varphi$.

**Reverse implication ($\varphi \implies \phi$):** Suppose for contradiction that there exists $M \in \mathcal{F}$ with $M \models \varphi$ and $M \not\models \phi$. In particular, $|M| > n$ (otherwise $M = M[M] \models \phi$).

#### Step 1: Stratified Rare/Common Hierarchy

We construct a chain of subsets $\emptyset = U_{-1} \subseteq U_0 \subseteq U_1 \subseteq \cdots \subseteq U_k \subseteq M$ inductively. For each $j \in \{0, 1, \dots, k\}$, given $U_{j-1} \subseteq M$, define an equivalence relation $\sim_{j-1}$ on $M$ as follows:
- Every $u \in U_{j-1}$ forms a singleton equivalence class $\{u\}$.
- Two elements $v, v' \in M \setminus U_{j-1}$ satisfy $v \sim_{j-1} v'$ if and only if for every relation symbol $R \in \tau$ of arity $r \ge 1$ and every tuple $\vec{w} \in (U_{j-1} \cup \{\star\})^r$ (where $\star$ is a fresh placeholder symbol not in $M$),
  $$M \models R(\vec{w}[\star \mapsto v]) \iff M \models R(\vec{w}[\star \mapsto v']),$$
  where $\vec{w}[\star \mapsto v]$ denotes the tuple in $M^r$ obtained by substituting $v$ for every occurrence of $\star$ in $\vec{w}$.

Notice immediately that $\sim_{j-1}$ is an equivalence relation on $M$. Call a $\sim_{j-1}$-equivalence class $E \subseteq M$ **rare** if $|E| \le k$, and **common** if $|E| \ge k + 1$. Define
$$U_j := \bigcup \{ E : E \text{ is a rare } \sim_{j-1}\text{-class} \}.$$
Since every $u \in U_{j-1}$ forms a singleton class $\{u\}$ of size $1 \le k$, we have $U_{j-1} \subseteq U_j$.

**Claim 1 (Size bounds).** *For every $j \in \{0, 1, \dots, k\}$, there are at most $S_j$ distinct $\sim_{j-1}$-classes contained in $M \setminus U_{j-1}$, and $|U_j| \le u_j$.*

*Proof.* By induction on $j$. Assuming $|U_{j-1}| \le u_{j-1}$ (trivial at $j = 0$ since $U_{-1} = \emptyset$ and $u_{-1} = 0$), the $\sim_{j-1}$-class of any $v \in M \setminus U_{j-1}$ is completely determined by the Boolean map
$$\bigsqcup_{R \in \tau,\, \mathrm{ar}(R) \ge 1} (U_{j-1} \cup \{\star\})^{\mathrm{ar}(R)} \longrightarrow \{0, 1\}, \qquad (R, \vec{w}) \longmapsto \mathbf{1}[M \models R(\vec{w}[\star \mapsto v])].$$
The domain has size $\sum_{R \in \tau, \mathrm{ar}(R) \ge 1} (|U_{j-1}| + 1)^{\mathrm{ar}(R)} \le \sum_{R \in \tau, \mathrm{ar}(R) \ge 1} (u_{j-1} + 1)^{\mathrm{ar}(R)}$, so there are at most $S_j$ classes contained in $M \setminus U_{j-1}$. Every rare class contained in $M \setminus U_{j-1}$ has size at most $k$, so $|U_j \setminus U_{j-1}| \le k S_j$, and hence $|U_j| = |U_{j-1}| + |U_j \setminus U_{j-1}| \le u_{j-1} + k S_j = u_j$. $\triangleleft$

Now construct a subset $M_k \subseteq M$ by taking **all** elements of $U_k$, together with **exactly $k + 1$** elements chosen from each common $\sim_{k-1}$-class $E \subseteq M \setminus U_k$. Note:
- $M_k$ is nonempty (since $M$ is nonempty and every $\sim_{k-1}$-class contributes at least one element to $M_k$).
- By Claim 1, $|M_k| \le |U_k| + (k + 1) S_k \le u_k + (k + 1) S_k = n(k, \tau) = n$.

**Claim 2 (Refinement).** *For every $j \in \{0, 1, \dots, k\}$ and every common $\sim_{j-1}$-class $E \subseteq M$, we have $|E \cap M_k| \ge k + 1$.*

*Proof.* Since $j \le k$, we have $U_{j-1} \subseteq U_{k-1}$. We first verify that $\sim_{k-1}$ refines $\sim_{j-1}$: suppose $v, v' \in M$ satisfy $v \sim_{k-1} v'$. If $v \in U_{k-1}$, then $v' = v$, so $v \sim_{j-1} v'$. If $v \in M \setminus U_{k-1}$, then $v' \in M \setminus U_{k-1}$ as well, so both $v, v' \in M \setminus U_{j-1}$; since $(U_{j-1} \cup \{\star\})^r \subseteq (U_{k-1} \cup \{\star\})^r$ for every arity $r \ge 1$, the defining equivalence for $v \sim_{k-1} v'$ implies $v \sim_{j-1} v'$.

Hence $E$ is a disjoint union of $\sim_{k-1}$-classes.
- If some constituent $\sim_{k-1}$-class $E' \subseteq E$ is common, then by construction $|E \cap M_k| \ge |E' \cap M_k| = k + 1$.
- Otherwise, every constituent $\sim_{k-1}$-class $E' \subseteq E$ is rare, so $E' \subseteq U_k \subseteq M_k$; thus $E \subseteq M_k$ and $|E \cap M_k| = |E| \ge k + 1$. $\triangleleft$

#### Step 2: Pigeonhole Layer & Witness Decomposition

Because $M_k$ is a nonempty subset of $M$ of size at most $n$ and $M \models \varphi$, we have $M_k \models \phi$. Fix a witness tuple $\vec{a} = (a_1, \dots, a_k) \in M_k^k$ such that
$$M_k \models \forall y \, \psi(a_1, \dots, a_k, y).$$
Consider the $k + 1$ pairwise disjoint sets
$$U_0 \setminus U_{-1}, \quad U_1 \setminus U_0, \quad U_2 \setminus U_1, \quad \dots, \quad U_k \setminus U_{k-1}.$$
Because the set $\{a_1, \dots, a_k\}$ has cardinality at most $k$, by the Pigeonhole Principle there exists an index $j \in \{0, 1, \dots, k\}$ such that
$$\{a_1, \dots, a_k\} \cap (U_j \setminus U_{j-1}) = \emptyset.$$
Fix such a $j$, and partition $\{1, \dots, k\} = I_R \sqcup I_C$, where
$$I_R := \{i \in \{1, \dots, k\} : a_i \in U_{j-1}\}, \qquad I_C := \{i \in \{1, \dots, k\} : a_i \in M_k \setminus U_j\}.$$
*(Since $U_{j-1} \subseteq U_j$ and no $a_i$ lies in $U_j \setminus U_{j-1}$, these two sets partition $\{1, \dots, k\}$.)*

Set $A := \{a_i : i \in I_R\} \subseteq U_{j-1} \subseteq M$, $A' := \{a_i : i \in I_C\} \subseteq M_k \setminus U_j$, and $B := M \setminus A$. Note that $A \cap A' = \emptyset$ (as $A \subseteq U_{j-1} \subseteq U_j$ while $A' \cap U_j = \emptyset$), and $M = A \sqcup B$.

#### Step 3: Finite Extension $\bar{M} \supseteq M$ with $\bar{M} \models \phi$

Introduce a finite set $F$ of fresh elements disjoint from $M$ with $|F| = |A'|$ (so $0 \le |F| \le k$), together with a bijection $f_0 : F \to A'$. Define the bijection
$$f : A \cup F \longrightarrow A \cup A' = \{a_1, \dots, a_k\}, \qquad f(x) := \begin{cases} x & \text{if } x \in A, \\ f_0(x) & \text{if } x \in F. \end{cases}$$
Set $z_i := f^{-1}(a_i) \in A \cup F$ for each $i \in \{1, \dots, k\}$ (so $z_i = a_i$ for $i \in I_R$ and $z_i \in F$ for $i \in I_C$, and $z_{i_1} = z_{i_2} \iff a_{i_1} = a_{i_2}$).

Next, define a map $g : B \to M_k \setminus (A \cup A')$ as follows: for each $y \in B = M \setminus A$,
- **Case (a) ($y \in U_j \setminus A$):** Set $g(y) := y$. Since $U_j \subseteq U_k \subseteq M_k$, we have $y \in M_k$; since $y \notin A$ and $A' \cap U_j = \emptyset$, we have $y \notin A \cup A'$.
- **Case (b) ($y \in M \setminus U_j$):** Let $E$ be the $\sim_{j-1}$-class of $y$. By definition of $U_j$, $E$ is common (and note $E \subseteq M \setminus U_{j-1}$ since $y \notin U_j \supseteq U_{j-1}$). By Claim 2, $|E \cap M_k| \ge k + 1$, whereas $|A \cup A'| = |\{a_1, \dots, a_k\}| \le k$. Choose any element $g(y) \in (E \cap M_k) \setminus (A \cup A')$. Note that $g(y) \sim_{j-1} y$ (and hence also $g(y) \in M \setminus U_{j-1}$).

Now define a finite $\tau$-structure $\bar{M}$ on the universe $M \cup F = A \sqcup B \sqcup F$ (size $|M| + |F| \le |M| + k$, so $\bar{M} \in \mathcal{F}$). Interpret every 0-ary relation symbol identically to $M$. For every relation symbol $R \in \tau$ of arity $r \ge 1$ and every tuple $\vec{t} = (t_1, \dots, t_r) \in \bar{M}^r$, classify $\vec{t}$ into four mutually exclusive cases:
1. **$\vec{t} \in M^r$** (no entry in $F$): define $\bar{M} \models R(\vec{t}) \iff M \models R(\vec{t})$.
2. **$\vec{t} \in (A \cup F)^r$ with at least one entry in $F$** (no entry in $B$): define $\bar{M} \models R(\vec{t}) \iff M_k \models R(f(\vec{t}))$.
3. **$\vec{t}$ contains at least one entry in $F$ and exactly one distinct element $y \in B$** (all remaining entries in $A$): define $\bar{M} \models R(\vec{t}) \iff M_k \models R(f_y(\vec{t}))$, where $f_y : A \cup F \cup \{y\} \to M_k$ extends $f$ by $f_y(y) := g(y)$.
4. **$\vec{t}$ contains at least one entry in $F$ and at least two distinct elements of $B$:** define $\bar{M} \not\models R(\vec{t})$.

*(Here $f(\vec{t})$ and $f_y(\vec{t})$ denote componentwise application.)*

These four cases partition $\bar{M}^r$ cleanly, so $\bar{M}$ is a well-defined finite $\tau$-structure. By rule (1), $M$ is an induced substructure of $\bar{M}$ ($M \subseteq \bar{M}$).

#### Step 4: Verification that $\bar{M} \models \psi(z_1, \dots, z_k, y)$ for Every $y \in \bar{M}$

First, for any 0-ary relation symbol $R \in \tau$, $\bar{M} \models R \iff M \models R \iff M_k \models R$ (as $M_k \subseteq M$). Next, fix any $y \in \bar{M}$:

- **Subcase 1 ($y \in A \cup F$):** Then $y = z_m$ for some $m \in \{1, \dots, k\}$. We check that the bijection $f : A \cup F \to A \cup A'$ is an isomorphism $\bar{M}[A \cup F] \cong M_k[A \cup A']$. For any $R \in \tau$ of arity $r \ge 1$ and $\vec{t} \in (A \cup F)^r$:
  - if $\vec{t}$ has an entry in $F$, rule (2) gives $\bar{M} \models R(\vec{t}) \iff M_k \models R(f(\vec{t}))$;
  - if $\vec{t} \in A^r$, then $f(\vec{t}) = \vec{t}$, and rule (1) together with $M_k \subseteq M$ gives $\bar{M} \models R(\vec{t}) \iff M \models R(\vec{t}) \iff M_k \models R(\vec{t})$.
  Since $f$ maps $(z_1, \dots, z_k, z_m) \mapsto (a_1, \dots, a_k, a_m)$ and preserves/reflects both equality and all relations of $\tau$, and $\psi$ is quantifier-free,
  $$\bar{M} \models \psi(z_1, \dots, z_k, z_m) \iff M_k \models \psi(a_1, \dots, a_k, a_m),$$
  which holds because $M_k \models \forall y \, \psi(a_1, \dots, a_k, y)$.

- **Subcase 2 ($y \in B$):** We check that $f_y : A \cup F \cup \{y\} \to M_k$ (extending $f$ by $f_y(y) := g(y)$) is an isomorphic embedding of $\bar{M}[A \cup F \cup \{y\}]$ into $M_k$.
  - *Injectivity:* $f$ maps $A \cup F$ bijectively onto $A \cup A'$, and $g(y) \in M_k \setminus (A \cup A')$, so $f_y$ is injective (hence preserves and reflects equality).
  - *Relations:* Let $R \in \tau$ have arity $r \ge 1$ and let $\vec{t} \in (A \cup F \cup \{y\})^r$.
    - If $\vec{t}$ contains an entry in $F$ and no $y$, rule (2) gives $\bar{M} \models R(\vec{t}) \iff M_k \models R(f(\vec{t})) \iff M_k \models R(f_y(\vec{t}))$.
    - If $\vec{t}$ contains an entry in $F$ and at least one occurrence of $y$, then $y$ is the unique element of $B$ in $\vec{t}$, so rule (3) gives $\bar{M} \models R(\vec{t}) \iff M_k \models R(f_y(\vec{t}))$.
    - If $\vec{t} \in (A \cup \{y\})^r$ (no entry in $F$), rule (1) gives $\bar{M} \models R(\vec{t}) \iff M \models R(\vec{t})$.
      - In Case (a) ($y \in U_j \setminus A$), $g(y) = y$, so $f_y(\vec{t}) = \vec{t}$, and since $A \cup \{y\} \subseteq M_k \subseteq M$, we have $M \models R(\vec{t}) \iff M_k \models R(f_y(\vec{t}))$.
      - In Case (b) ($y \in M \setminus U_j$), both $y, g(y) \in M \setminus U_{j-1}$ and $y \sim_{j-1} g(y)$. Since $A \subseteq U_{j-1}$, replacing every occurrence of $y$ in $\vec{t}$ by $\star$ produces a tuple $\vec{w} \in (U_{j-1} \cup \{\star\})^r$ with $\vec{w}[\star \mapsto y] = \vec{t}$ and $\vec{w}[\star \mapsto g(y)] = f_y(\vec{t})$. By definition of $y \sim_{j-1} g(y)$ and $M_k \subseteq M$,
        $$M \models R(\vec{t}) \iff M \models R(\vec{w}[\star \mapsto y]) \iff M \models R(\vec{w}[\star \mapsto g(y)]) \iff M_k \models R(f_y(\vec{t})).$$
  Therefore, because $\psi$ is quantifier-free and $f_y(z_1, \dots, z_k, y) = (a_1, \dots, a_k, g(y))$,
  $$\bar{M} \models \psi(z_1, \dots, z_k, y) \iff M_k \models \psi(a_1, \dots, a_k, g(y)),$$
  which holds because $g(y) \in M_k$ and $M_k \models \forall y \, \psi(a_1, \dots, a_k, y)$.

Hence $\bar{M} \models \forall y \, \psi(z_1, \dots, z_k, y)$, so $\bar{M} \models \phi$. Since $\bar{M} \in \mathcal{F}$, $M \subseteq \bar{M}$, and $M \not\models \phi$, this contradicts $\phi \in \mathrm{PS}(\mathcal{F})$.

Therefore $\varphi \implies \phi$ over $\mathcal{F}$, completing the proof that $\phi \equiv_{\mathcal{F}} \varphi$. $\square$

---

## 3. Remarks

1. **Vocabularies with constants:** The same proof applies if $\tau$ also contains finitely many constant symbols $C_\tau$: initialize $U_{-1} := \{c^M : c \in C_\tau\}$ (with $u_{-1} := |C_\tau|$), set $A := U_{-1} \cup \{a_i : i \in I_R\} \subseteq U_{j-1}$ (still disjoint from $A' \subseteq M_k \setminus U_j$, ensuring no constant interpretation lies in $B = M \setminus A$ and hence no tuple containing constants and $F$ hits Rule 4 with multiple $B$-entries), interpret each constant $c^{\bar{M}} := c^M$ (fixed by both $f$ and $f_y$, matching $c^{M_k} = c^M$), and relativize $\varphi := \forall z_1 \cdots \forall z_n \, \phi|_{\{z_1, \dots, z_n\} \cup C_\tau}$ (since $U_{-1} \subseteq U_k \subseteq M_k$, $M_k$ is a substructure of $M$ of size $\le n(k, \tau)$ generated by at most $n(k, \tau)$ elements together with $C_\tau$).
2. **Non-claims:** This resolves item (1) ($\exists^*\forall$ with equality) of `arXiv:1205.1358` L1533–1541. It does **not** resolve items (2)–(4) ($\exists^*\forall^2$, $\exists^*\forall^3$, or $\exists\forall^4$ without equality), nor does it optimize the bound $n(k, \tau)$ (at $k = 1$, Lemma `\ref{lemma:los-tarski-holds-for-EA}` of `1205.1358`, `Wollic12-techreport-v2.2.tex` L1348, already gives the tight bound $2^{|\tau|}$).
