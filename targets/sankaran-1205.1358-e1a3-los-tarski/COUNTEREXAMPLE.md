# Disproof of Finite Łoś–Tarski for $\exists\forall^4$ Without Equality (Item 4 of `arXiv:1205.1358v3`, via Sharper Equality-Free $\exists\forall^3$)

**Target:** Abhisekh Sankaran, Bharat Adsul, Vivek Madan, Pritish Kamath, and Supratik Chakraborty, *"Preservation under Substructures modulo Bounded Cores"*, `arXiv:1205.1358v3` (*WoLLIC 2012*, LNCS 7456, pp. 291–305, `doi:10.1007/978-3-642-32621-9_22`), Section 6 (*Additional observations on Łoś–Tarski theorem over the class of all finite structures*, `Wollic12-techreport-v2.2.tex`, L1334, L1533–1541):

> *"This then leaves open only the following cases to investigate for ŁT in the finite for purely relational vocabularies.*
> *1. Full $\exists^*\forall$ fragment (in particular, the 'with-equality' case)*
> *2. $\exists^*\forall^2$*
> *3. $\exists^*\forall^3$*
> *4. $\exists \forall^4$ without equality"*

**Verdict:** **FALSE — Item (4) ($\exists\forall^4$ without equality) is refuted via an equality-free $\exists\forall^3$ sentence (also strengthening Item (3) from Chen & Flum's implicit $\exists^2\forall^3$ with equality).** Over the purely relational vocabulary $\tau = \{\le, S, U\}$ (two binary relation symbols $\le, S$; one unary relation symbol $U$; no constants, no function symbols), there exists an **equality-free** $\exists\forall^3$ sentence $\phi$ (hence, with one dummy universal quantifier, in $\exists\forall^4$ without equality, and also in $\exists^*\forall^3$) such that:
1. $\phi$ is preserved under induced substructures over the class $\mathcal{F}$ of all nonempty finite $\tau$-structures ($\phi \in \mathrm{PS}(\mathcal{F})$);
2. $\phi$ is **not** equivalent over $\mathcal{F}$ to any universal sentence $\forall w_1 \cdots \forall w_n \, \theta(w_1, \dots, w_n)$ — **even if equality `$=$` is permitted in $\theta$** (and hence a fortiori not equivalent to any equality-free universal sentence).

---

## 1. The Sentence $\phi$

Use the purely syntactic abbreviations (containing **no** equality symbol `$=$`):
$$a \prec b :\equiv (a \le b) \wedge \neg(b \le a), \qquad a \sim b :\equiv (a \le b) \wedge (b \le a).$$

Define the quantifier-free, equality-free formulas $\alpha_1, \alpha_2, \alpha_3$ over $\tau = \{\le, S, U\}$:
- **Total preorder axiom:**
  $$\alpha_1(x_1, x_2, y) :\equiv (x_1 \le x_1) \wedge \big((x_1 \le x_2) \vee (x_2 \le x_1)\big) \wedge \big(((x_1 \le x_2) \wedge (x_2 \le y)) \to (x_1 \le y)\big).$$
- **Immediate-successor and left $\sim$-invariance axiom:**
  $$\alpha_2(x_1, x_2, y) :\equiv \Big(S(x_1, x_2) \to \big((x_1 \prec x_2) \wedge ((x_1 \prec y) \to (x_2 \le y))\big)\Big) \wedge \Big(\big((x_1 \sim x_2) \wedge S(x_1, y)\big) \to S(x_2, y)\Big).$$
- **Witness condition:**
  $$\alpha_3(z, x_1, x_2, y) :\equiv \big(\neg U(x_1) \wedge \neg U(x_2) \wedge (x_1 \prec x_2)\big) \to \Big((x_1 \le z) \wedge (z \prec x_2) \wedge \big(((x_1 \prec y) \wedge (y \prec x_2)) \to U(y)\big) \wedge \big(((x_1 \prec y) \wedge (y \le x_2)) \to \neg S(z, y)\big)\Big).$$

Now set
$$\phi := \exists z \, \forall x_1 \, \forall x_2 \, \forall y \; \big(\alpha_1(x_1, x_2, y) \wedge \alpha_2(x_1, x_2, y) \wedge \alpha_3(z, x_1, x_2, y)\big).$$

Observe:
- $\phi$ is strictly in prenex normal form $\exists\forall^3$ (hence in $\exists^*\forall^3$), over the purely relational vocabulary $\tau = \{\le, S, U\}$, with **zero** occurrences of equality `$=$`, constants, or function symbols.
- Adding a vacuous universal quantifier $\forall w$ yields an equality-free $\exists\forall^4$ sentence logically equivalent to $\phi$ on all nonempty structures.

*(Origin note: This adapts the Gurevich–Alechina / `1205.1358` L1112–1144 sentence in two ways: (a) ordering $x_1 \prec x_2$ lets both conjuncts share the single variable $y$, collapsing $\exists\forall^4$ to $\exists\forall^3$; (b) replacing `$=$` with the preorder equivalence $\sim$ and adding the left $\sim$-invariance conjunct in $\alpha_2$ eliminates equality completely.)*

---

## 2. Proof that $\phi \in \mathrm{PS}(\mathcal{F})$

Let $M \in \mathcal{F}$ be a nonempty finite $\tau$-structure with $M \models \phi$, witnessed by some $z \in M$, and let $N \subseteq M$ be any nonempty finite induced substructure.

Because $\forall x_1 \forall x_2 \forall y \, (\alpha_1 \wedge \alpha_2)$ is a universal sentence true in $M$, it also holds in $N$. In particular, on both $M$ and $N$:
- $\le$ is a **total preorder** (reflexive, total, transitive), so $\sim$ is an equivalence relation, $\prec$ is a strict transitive relation satisfying trichotomy ($a \prec b$, $a \sim b$, or $b \prec a$), and $a \le b \prec c$ or $a \prec b \le c$ implies $a \prec c$;
- **(S1)** $S(u, v) \implies u \prec v$;
- **(S2)** $(S(u, v) \wedge u \prec w) \implies v \le w$;
- **(S3)** $(u \sim u' \wedge S(u, v)) \implies S(u', v)$.

We consider two cases for $N$:

- **Case 1:** There are no $x_1, x_2 \in N \setminus U$ with $x_1 \prec x_2$.
  Since $N$ is nonempty, pick any $z' \in N$. Then the antecedent of $\alpha_3(z', x_1, x_2, y)$ is false for all $x_1, x_2, y \in N$, so $N \models \forall x_1 \forall x_2 \forall y \, \alpha_3(z', x_1, x_2, y)$, hence $N \models \phi$.

- **Case 2:** There exist $a_1, a_2 \in N \setminus U$ with $a_1 \prec a_2$.
  First, we show that every pair $(x_1, x_2) \in (N \setminus U)^2$ with $x_1 \prec x_2$ satisfies $x_1 \sim a_1$ and $x_2 \sim a_2$:
  - Since $M \models \alpha_3(z, a_1, a_2, y)$ and $M \models \alpha_3(z, x_1, x_2, y)$ for all $y \in M$, we have both $a_1 \le z \prec a_2$ and $x_1 \le z \prec x_2$.
  - If $x_1 \prec a_1$, then since $a_1 \in M \setminus U$ and $M \models \alpha_3(z, x_1, x_2, a_1)$, we cannot have $a_1 \prec x_2$; hence $x_2 \le a_1$. Combining with $a_1 \le z \prec x_2$ yields $a_1 \prec x_2 \le a_1$, so $a_1 \prec a_1$, a contradiction. By symmetry, $a_1 \prec x_1$ is also impossible, so $x_1 \sim a_1$.
  - If $x_2 \prec a_2$, then $a_1 \sim x_1 \prec x_2 \prec a_2$ gives $a_1 \prec x_2 \prec a_2$, so $M \models \alpha_3(z, a_1, a_2, x_2)$ forces $U(x_2)$, contradicting $x_2 \in N \setminus U$. By symmetry, $a_2 \prec x_2$ is impossible, so $x_2 \sim a_2$.

  Because the truth of the consequent of $\alpha_3(z', x_1, x_2, y)$ depends on $(x_1, x_2)$ only through their $\sim$-classes, and $(a_1 \prec y \prec a_2) \to U(y)$ already holds for all $y \in N \subseteq M$, it suffices to choose $z' \in N$ satisfying:
  - **(i)** $a_1 \le z' \prec a_2$, and
  - **(ii)** $\neg S(z', y)$ for all $y \in N$ with $a_1 \prec y \le a_2$.

  We distinguish two subcases:
  - **Subcase 2a ($z \in N$):** Take $z' := z$. Since $M \models \alpha_3(z, a_1, a_2, y)$ for all $y \in M$ and $N \subseteq M$, both (i) and (ii) hold immediately.
  - **Subcase 2b ($z \notin N$):** Set $L := \{w \in N : w \le z\}$. Because $a_1 \in N$ and $a_1 \le z$, the set $L$ is finite and nonempty. Choose a $\le$-maximal element $z' \in L$ (i.e., no $w \in L$ satisfies $z' \prec w$).
    - For **(i)**: since $a_1 \in L$ and $\le$ is total, $\le$-maximality of $z'$ gives $a_1 \le z'$; since $z' \in L$, $z' \le z \prec a_2$ gives $z' \prec a_2$.
    - For **(ii)**: let $y \in N$ satisfy $a_1 \prec y \le a_2$, and suppose for contradiction that $N \models S(z', y)$, hence $M \models S(z', y)$. By (S1) on $M$, $z' \prec y$. Because $y \in N$ and $z'$ is $\le$-maximal in $L$, we have $y \notin L$, so $z \prec y$ (by totality of $\le$). Since $z' \le z$, either $z' \prec z$ or $z' \sim z$:
      - If $z' \prec z$, then (S2) on $M$ (applied to $S(z', y)$ and $z' \prec z$) yields $y \le z$, contradicting $z \prec y$.
      - If $z' \sim z$, then (S3) on $M$ (applied to $z' \sim z$ and $S(z', y)$) yields $M \models S(z, y)$, contradicting $M \models \alpha_3(z, a_1, a_2, y)$ (since $a_1 \prec y \le a_2$).
    Hence $N \models \neg S(z', y)$.

  Thus $N \models \forall x_1 \forall x_2 \forall y \, \alpha_3(z', x_1, x_2, y)$, so $N \models \phi$. Therefore $\phi \in \mathrm{PS}(\mathcal{F})$. $\square$

---

## 3. Proof that $\phi$ Is Not Equivalent to Any Universal Sentence on $\mathcal{F}$

Suppose for contradiction that $\phi$ is equivalent over $\mathcal{F}$ to a universal sentence $\psi = \forall w_1 \cdots \forall w_n \, \theta(w_1, \dots, w_n)$ with $n \ge 0$ and $\theta$ quantifier-free (**equality `$=$` permitted**). Let $m := \max(n, 2)$, and define the finite $\tau$-structure
$$M_m := (\{0, 1, \dots, m\}, \, \le, \, S, \, U)$$
where:
- $\le$ is the standard linear order on $\{0, 1, \dots, m\}$ (so $a \sim b \iff a = b$, and $a \prec b \iff a < b$),
- $S := \{(i, i + 1) : 0 \le i < m\}$ is the full successor relation,
- $U := \{1, 2, \dots, m - 1\}$ (so $M_m \setminus U = \{0, m\}$).

1. **$M_m$ satisfies $\alpha_1$ and $\alpha_2$:** $\le$ is a linear order (hence a total preorder, with trivial singleton $\sim$-classes making (S3) automatic), and every pair $(i, i+1) \in S$ satisfies $i < i+1$ and $(i < y \implies i+1 \le y)$.
2. **$M_m \not\models \phi$:** Take any candidate $z \in M_m$. For $x_1 := 0, x_2 := m$ (both in $M_m \setminus U$ with $0 < m$), if $z = m$ then $z \prec x_2$ fails; otherwise $0 \le z < m$, so $y := z + 1 \in M_m$ satisfies $0 < y \le m$ and $S(z, y)$, violating $\alpha_3(z, 0, m, y)$. Hence $M_m \not\models \phi$.
3. **Every nonempty proper induced substructure $N = M_m[X]$ ($X \subsetneq M_m$, $X \neq \emptyset$) satisfies $N \models \phi$:** Since $\alpha_1, \alpha_2$ are universal, they hold in $N$. If $\{0, m\} \not\subseteq X$, then $|X \setminus U| \le 1$, so $N \models \phi$ by choosing any $z' \in X$. If $\{0, m\} \subseteq X$, since $X \subsetneq M_m$, choose any $h \in M_m \setminus X$ (so $1 \le h \le m - 1$), and set $z' := \max\{w \in X : w < h\} \in X$ (well-defined as $0 \in X$). Then $0 \le z' < h < m$. Every $y \in X$ with $0 < y < m$ lies in $U$. For every $y \in X$ with $0 < y \le m$: if $y \le z'$, then $y \neq z' + 1$; if $y > z'$, then since $h \notin X$ and $z'$ is the maximum of $X$ below $h$, we have $y > h \ge z' + 1$, so again $y \neq z' + 1$. Thus $N \models \neg S(z', y)$ for all such $y$, proving $N \models \phi$.
4. **Contradiction:** Take any variable assignment $\sigma : \{w_1, \dots, w_n\} \to M_m$. (If $n = 0$, take $X := \{0\}$.) Otherwise let $X := \mathrm{im}(\sigma)$. Then $1 \le |X| \le n \le m < |M_m| = m + 1$, so $X$ is a nonempty proper subset of $M_m$. By (3), $M_m[X] \models \phi$, hence $M_m[X] \models \psi$. Instantiating $\psi$ at $\sigma$ gives $M_m[X] \models \theta(\sigma(w_1), \dots, \sigma(w_n))$. Since $\theta$ is quantifier-free (even with equality) and $M_m[X] \subseteq M_m$, we obtain $M_m \models \theta(\sigma(w_1), \dots, \sigma(w_n))$. As $\sigma$ was arbitrary, $M_m \models \psi$, hence $M_m \models \phi$, contradicting (2). $\square$

---

## 4. Scope & Non-Claims

- **Primary novel target resolved:** Item **(4)** ($\exists\forall^4$ without equality) of `arXiv:1205.1358v3` L1533–1541 — **FALSE** over purely relational vocabularies in the finite, via a sharper equality-free $\exists\forall^3$ sentence $\phi$ (with one vacuous universal quantifier). *(Prior-art credit for Item (3): Yijia Chen & Jörg Flum, *J. Symb. Logic* **89**(2):516–548, 2024, `doi:10.1017/jsl.2023.99` = `arXiv:2008.00420v1`, **§3** `sec:idea`, `thm:ltf` & `rem:sigma1`, L814–955, exhibit a purely relational sentence $\varphi_0 \wedge \neg\varphi_1$ with equality that rewrites over nonempty structures to $\exists^2\forall^3$, implicitly refuting Item (3) without stating the prefix count or citing `1205.1358`; our $\phi$ strengthens this to **$\exists\forall^3$ and equality-free**, settling Item (4) as well.)*
- **Not claimed:** Item **(2)** ($\exists^*\forall^2$) is **not** resolved here (all three axioms $\alpha_1, \alpha_2, \alpha_3$ use three universal quantifiers). *(Item (1) is pursued separately in `targets/sankaran-1205.1358-ea-los-tarski/`.)*
- **Empty structure convention:** Following `arXiv:1205.1358v3` (L175, L238–239, L1369–1370; Libkin's *Elements of Finite Model Theory*), $\mathcal{F}$ consists of nonempty finite $\tau$-structures.
