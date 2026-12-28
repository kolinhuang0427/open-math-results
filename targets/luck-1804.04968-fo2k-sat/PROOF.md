# Exact Complexity of Bounded-Quantifier-Rank Two-Variable Team Logic (`FO^2_k(~)`)

**Target:** Open question in Martin Lück, *"On the Complexity of Team Logic and its Two-Variable Fragment"*, `arXiv:1804.04968v1` / *MFCS 2018*, *LIPIcs* **117**:27:1–27:22 (`doi:10.4230/LIPIcs.MFCS.2018.27`; Conclusion, `main.tex` L1456–1463), and restated in Martin Lück, *"Canonical Models and the Complexity of Modal Team Logic"*, `arXiv:1709.05253v5` / *LMCS* **15**(2:2), 2019 (`doi:10.23638/LMCS-15(2:2)2019`, `main.tex` L2726–2728):
> In order to prove some of the lower bounds, we introduced a "standard translation" from $\mathrm{MTL}$ to $\mathrm{FO}^2(\sim)$ that extends the usual translation from $\mathrm{ML}$ to $\mathrm{FO}^2$, and also established $\mathrm{ATIME}\text{-}\mathrm{ALT}(\exp_{k+1})$-hardness of the satisfiability problem of $\mathrm{FO}^2_k(\sim)$. Here, the upper bound is still missing. In the modal setting, every satisfiable $\mathrm{MTL}_k$-formula has a $(k+1)$-fold exponential model. It would be interesting to learn whether $\mathrm{FO}^2_k(\sim)$ has a similar small model property. Together with Corollary~\ref{cor:mcfo2-upper1}, a positive answer would immediately yield a matching $\mathrm{ATIME}\text{-}\mathrm{ALT}(\exp_{k+1})$ upper bound.

**Main Theorem.** Let $\tau$ be a relational vocabulary (possibly containing relations of arbitrary unbounded arity; no function symbols or constants, equality `=` allowed) and let $k \ge 0$ be fixed. Under standard (lax) team semantics:
1. **($(k+1)$-fold exponential model property)** Every satisfiable $\varphi \in \tau\text{-}\mathrm{FO}^2_k(\sim)$ of size $n = |\varphi| \ge 1$ has a finite model $(\mathcal{B}, T')$ of domain size
   $$1 \le |\mathrm{dom}(\mathcal{B})| \le \exp_{k+1}(O(n))$$
   (explicitly, $\le 2^{4n+2}$ for $k = 0$, and $\le (m_1 + 2 m_0 m_1^2)(1 + m_w) + 3 m_0 m_1$ for $k \ge 1$, where $m_0 := |\mathbb{T}_0^2| \le 2^{4n+1}$, $m_1 := |\mathbb{T}_k^1| \le \exp_{k+1}((2k+1)(4n+1))$, and $m_w := m_0 |\mathbb{T}_{k-1}^1|$).
   In particular, $\mathrm{SAT}(\tau\text{-}\mathrm{FO}^2_k(\sim)) = \mathrm{FinSAT}(\tau\text{-}\mathrm{FO}^2_k(\sim))$.
2. **(Exact complexity)** For every fixed $k \ge 0$, $\mathrm{SAT}(\tau\text{-}\mathrm{FO}^2_k(\sim))$ and $\mathrm{VAL}(\tau\text{-}\mathrm{FO}^2_k(\sim))$ lie in **$\mathrm{ATIME}\text{-}\mathrm{ALT}(\exp_{k+1})$** for every relational vocabulary $\tau$, and are **$\mathrm{ATIME}\text{-}\mathrm{ALT}(\exp_{k+1})$-complete** (under logspace reductions) whenever $\tau$ contains at least one binary predicate and infinitely many unary predicates (matching the hypothesis of Lück's lower bound, `1804.04968v1` Theorem~\ref{thm:main-sat}).

*(Note: Lück's Corollary~\ref{cor:mcfo2-upper1} handles model checking in alternating polynomial time in $|\mathcal{B}| + |\varphi|$; we also give the direct self-contained alternating model checker for completeness so we do not even depend on `τ` having fixed maximum arity!)*

---

## 1. Preliminaries

Following Lück (`arXiv:1804.04968v1`, `main.tex` L650–695, L1152):
- Fix variables $V_2 = \{x, y\}$. Formulas of $\mathrm{FO}^2_k(\sim)$ over relational vocabulary $\tau$ are built from equality atoms $v_1 = v_2$ and relational atoms $R(v_1, \dots, v_r)$ ($R \in \tau$, $v_i \in \{x, y\}$), using classical connectives $\neg, \land, \lor$ and quantifiers $\exists v, \forall v$ ($v \in \{x, y\}$) inside $\mathrm{FO}^2$, and team connectives $\sim, \land, \lor$ (lax), $\exists v, \forall v$ ($v \in \{x, y\}$), with quantifier rank $\mathrm{qr}(\varphi) \le k$ (where $\mathrm{qr}$ counts nesting depth of $\exists, \forall$ only; $\sim, \neg, \land, \lor$ add $0$).
- Semantics on a $\tau$-structure $\mathcal{A}$ (with $\mathrm{dom}(\mathcal{A}) \neq \emptyset$) and a team $T$ of assignments $s : X \to \mathrm{dom}(\mathcal{A})$ ($X \supseteq \mathrm{Fr}(\varphi)$, $X \subseteq \{x, y\}$):
  - $(\mathcal{A}, T) \models \alpha$ ($\alpha \in \mathrm{FO}^2$) iff $\forall s \in T : (\mathcal{A}, s) \models \alpha$ (Tarski semantics; vacuously true on $T = \emptyset$);
  - $(\mathcal{A}, T) \models \sim \psi \iff (\mathcal{A}, T) \not\models \psi$;
  - $(\mathcal{A}, T) \models \psi \land \theta \iff (\mathcal{A}, T) \models \psi$ and $(\mathcal{A}, T) \models \theta$;
  - $(\mathcal{A}, T) \models \psi \lor \theta \iff \exists S, U \subseteq T : S \cup U = T,\; (\mathcal{A}, S) \models \psi,\; (\mathcal{A}, U) \models \theta$ (lax);
  - $(\mathcal{A}, T) \models \exists v\,\psi \iff (\mathcal{A}, T^v_f) \models \psi$ for some $f : T \to \mathcal{P}(\mathrm{dom}(\mathcal{A})) \setminus \{\emptyset\}$;
  - $(\mathcal{A}, T) \models \forall v\,\psi \iff (\mathcal{A}, T^v_{\mathrm{dom}(\mathcal{A})}) \models \psi$.
- By Locality (`prop:free-vars`, `main.tex` L688), we may restrict $T$ to $\mathrm{Fr}(\varphi) \subseteq \{x, y\}$. If $\mathrm{Fr}(\varphi) \subsetneq \{x, y\}$ and $T \neq \emptyset$, extending each $s \in T$ by $v \mapsto s(u)$ (or to $\{(a, a) \mid a \in \mathrm{dom}(\mathcal{A})\}$ if $\mathrm{Fr}(\varphi) = \emptyset$, picking any $a$) preserves satisfaction of $\varphi$ by Locality; hence without loss of generality $T$ has domain $\{x, y\}$ (identified with a subset of $\mathrm{dom}(\mathcal{A})^2$).
- **Note on arbitrary relational arity:** Let $\mathrm{atoms}(\varphi)$ be the set of atomic formulas occurring in $\varphi$ (at most $n := |\varphi|$ formulas). Close $\mathrm{atoms}(\varphi)$ under all $4$ variable maps $\sigma : \{x, y\} \to \{x, y\}$ (`id`, `swap`, `x,y -> x`, `x,y -> y`) and add `x = y`. Call this set $\Lambda(\varphi)$. Then $|\Lambda(\varphi)| \le 4n + 1$, even if predicates in $\tau$ have unbounded arity $r \le n$!
- **Note on `SAT` / `VAL` for empty teams:** If $T = \emptyset$, any 1-element $\tau$-structure $\mathcal{B}$ with $T' = \emptyset$ satisfies the exact same $\mathrm{FO}^2_k(\sim)$ formulas (by induction on $\varphi$: $\emptyset^v_f = \emptyset$, $\emptyset^v_B = \emptyset$, $\emptyset = \emptyset \cup \emptyset$). Thus $T = \emptyset$ trivially yields a model of size $1$.

---

## 2. Two-Variable $j$-Types and Team Invariance

Fix $\varphi \in \tau\text{-}\mathrm{FO}^2_k(\sim)$ with $n := |\varphi| \ge 1$ and $\Lambda := \Lambda(\varphi)$ ($|\Lambda| \le 4n + 1$).

- For any $\tau$-structure $\mathcal{A}$ and pair $(a, b) \in A^2$ ($A := \mathrm{dom}(\mathcal{A})$), its **$0$-type** $\mathrm{tp}_0^{\mathcal{A}}(a, b) \in \{0, 1\}^{\Lambda}$ records the truth value of every atom $\alpha(x, y) \in \Lambda$ on $(x \mapsto a, y \mapsto b)$. Let $\mathbb{T}_0^2 \subseteq \{0, 1\}^{\Lambda}$ be the set of all logically consistent $0$-types (i.e., `tp_0` tables realizable by some pair $(a, b)$ of elements; write $\mathrm{swap}(\pi) := \mathrm{tp}_0(b, a)$ when $\pi = \mathrm{tp}_0(a, b)$, and write $\mathrm{diag}(\pi) := \mathrm{tp}_0(a, a)$). Clearly $|\mathbb{T}_0^2| \le 2^{4n + 1} =: m_0$.
- Write $\mathrm{tp}_0^{\mathcal{A}}(a) := \mathrm{tp}_0^{\mathcal{A}}(a, a) \in \mathbb{T}_0^1$ (so $|\mathbb{T}_0^1| \le 2^{4n} \le m_0$).
- Inductively for $j \ge 1$, define the finite set $\mathbb{T}_j^1 := \mathbb{T}_0^1 \times \mathcal{P}(\mathbb{T}_0^2 \times \mathbb{T}_{j-1}^1)$ and, for $a \in A$, the **$j$-type**:
  $$\mathrm{tp}_j^{\mathcal{A}}(a) := \Bigl(\mathrm{tp}_0^{\mathcal{A}}(a),\; \bigl\{(\mathrm{tp}_0^{\mathcal{A}}(a, b),\, \mathrm{tp}_{j-1}^{\mathcal{A}}(b)) \mid b \in A\bigr\}\Bigr) \in \mathbb{T}_j^1.$$
  Write $\mathrm{lab}(t) \in \mathbb{T}_0^1$ for the first coordinate, $\mathrm{succ}(t) \subseteq \mathbb{T}_0^2 \times \mathbb{T}_{j-1}^1$ for the second, and define $\mathrm{drop} : \mathbb{T}_j^1 \to \mathbb{T}_{j-1}^1$ by $\mathrm{drop}((\ell, S)) := \ell$ ($j = 1$) and $\mathrm{drop}((\ell, S)) := (\ell, \{(\pi, \mathrm{drop}(s)) \mid (\pi, s) \in S\})$ ($j \ge 2$). By immediate induction, $\mathrm{drop}(\mathrm{tp}_j^{\mathcal{A}}(a)) = \mathrm{tp}_{j-1}^{\mathcal{A}}(a)$ for all $j \ge 1$ and $a \in A$.
- For $(a, b) \in A^2$ and $0 \le j \le k$, define the **$j$-triple**
  $$\mathrm{tri}_j^{\mathcal{A}}(a, b) := \bigl(\mathrm{tp}_0^{\mathcal{A}}(a, b),\, \mathrm{tp}_j^{\mathcal{A}}(a),\, \mathrm{tp}_j^{\mathcal{A}}(b)\bigr).$$
  For teams $T_1 \subseteq A^2$ and $T_2 \subseteq B^2$, write $(\mathcal{A}, T_1) \equiv_j^{\Lambda} (\mathcal{B}, T_2)$ if $\{\mathrm{tri}_j^{\mathcal{A}}(a, b) \mid (a, b) \in T_1\} = \{\mathrm{tri}_j^{\mathcal{B}}(u, v) \mid (u, v) \in T_2\}$.

**Lemma 1 (Cardinality bound).** Let $M := 4n + 1 \ge 5$ (for $n \ge 1$). Then for every $j \ge 0$, $|\mathbb{T}_j^1| \le \exp_{j+1}((2j + 1) M)$.

*Proof.* First note that $2^A \cdot \exp_r(B) \le \exp_r(A + B)$ for all integers $r \ge 1$, $A \ge 0$, and $B \ge 1$: for $r = 1$, $2^A \cdot 2^B = 2^{A+B}$; for $r \ge 2$, using $A + x \le 2^A x$ (for $A \ge 0, x \ge 1$) and the induction hypothesis gives $2^A \cdot \exp_r(B) = 2^{A + \exp_{r-1}(B)} \le 2^{2^A \cdot \exp_{r-1}(B)} \le 2^{\exp_{r-1}(A+B)} = \exp_r(A+B)$.

Now induct on $j \ge 0$:
- *Base $j = 0$:* $|\mathbb{T}_0^1| \le 2^{4n} \le 2^M = \exp_1(M)$.
- *Step $j \ge 1$:* By IH, $|\mathbb{T}_{j-1}^1| \le \exp_j((2j - 1) M)$. Since $M \le 2^M \le \exp_j((2j - 1) M)$ and $M + 1 \le 2M$ (as $M \ge 5$),
  $$M + m_0 \cdot |\mathbb{T}_{j-1}^1| \le M + 2^M \exp_j((2j - 1) M) \le (1 + 2^M)\exp_j((2j - 1) M) \le 2^{2M}\exp_j((2j - 1) M) \le \exp_j((2j + 1) M).$$
  Exponentiating yields $|\mathbb{T}_j^1| \le 2^{M + m_0 |\mathbb{T}_{j-1}^1|} \le 2^{\exp_j((2j + 1) M)} = \exp_{j+1}((2j + 1) M)$. $\square$

**Lemma 2 (Team invariance of $\mathrm{FO}^2_k(\sim)$).** Let $0 \le j \le k$, let $\psi \in \mathrm{FO}^2_j(\sim)$ have all atomic formulas in $\Lambda(\varphi)$ and $\mathrm{Fr}(\psi) \subseteq \{x, y\}$, and let $T_1 \subseteq A^2$, $T_2 \subseteq B^2$. If $(\mathcal{A}, T_1) \equiv_j^{\Lambda} (\mathcal{B}, T_2)$, then $(\mathcal{A}, T_1) \models \psi \iff (\mathcal{B}, T_2) \models \psi$.

*Proof.* First verify classical $j$-equivalence: if $\mathrm{tri}_j^{\mathcal{A}}(a, b) = \mathrm{tri}_j^{\mathcal{B}}(u, v)$, then $(\mathcal{A}, a, b) \models \alpha \iff (\mathcal{B}, u, v) \models \alpha$ for all $\alpha \in \mathrm{FO}^2_j$ with atoms in $\Lambda$. Induct on $\alpha$: atoms hold since $\mathrm{tp}_0^{\mathcal{A}}(a, b) = \mathrm{tp}_0^{\mathcal{B}}(u, v)$; $\neg, \land, \lor$ are immediate; for $\exists y\,\beta$ ($\mathrm{qr}(\beta) \le j - 1$), if $(\mathcal{A}, a, b') \models \beta$, then $(\mathrm{tp}_0^{\mathcal{A}}(a, b'), \mathrm{tp}_{j-1}^{\mathcal{A}}(b')) \in \mathrm{succ}(\mathrm{tp}_j^{\mathcal{A}}(a)) = \mathrm{succ}(\mathrm{tp}_j^{\mathcal{B}}(u))$, giving $v' \in B$ with $\mathrm{tp}_0^{\mathcal{B}}(u, v') = \mathrm{tp}_0^{\mathcal{A}}(a, b')$ and $\mathrm{tp}_{j-1}^{\mathcal{B}}(v') = \mathrm{tp}_{j-1}^{\mathcal{A}}(b')$. Since $\mathrm{tp}_{j-1}^{\mathcal{B}}(u) = \mathrm{tp}_{j-1}^{\mathcal{A}}(a)$ (by `drop`), $\mathrm{tri}_{j-1}^{\mathcal{B}}(u, v') = \mathrm{tri}_{j-1}^{\mathcal{A}}(a, b')$, so $(\mathcal{B}, u, v') \models \beta$ by IH. The $\exists x$ case is symmetric (using $\mathrm{swap}$ on $\mathrm{tp}_0$ and $\mathrm{tp}_j^{\mathcal{A}}(b) = \mathrm{tp}_j^{\mathcal{B}}(v)$), and $\forall$ is dual to $\exists$.

Now induct on the team formula $\psi$ (with $j = \mathrm{qr}(\psi)$ or any $j \ge \mathrm{qr}(\psi)$):
- $\psi \in \mathrm{FO}^2_j$: immediate from classical $j$-equivalence since every pair in $T_1$ matches some pair in $T_2$ on $\mathrm{tri}_j$ and vice versa.
- $\sim \theta$, $\theta_1 \land \theta_2$: immediate from IH.
- $\theta_1 \lor \theta_2$ (lax): if $T_1 = U_1 \cup V_1$ with $(\mathcal{A}, U_1) \models \theta_1$ and $(\mathcal{A}, V_1) \models \theta_2$, define $U_2 := \{(u, v) \in T_2 \mid \exists (a, b) \in U_1 : \mathrm{tri}_j^{\mathcal{B}}(u, v) = \mathrm{tri}_j^{\mathcal{A}}(a, b)\}$ and $V_2$ analogously. Then $T_2 = U_2 \cup V_2$ (lax allows overlap), $(\mathcal{A}, U_1) \equiv_j^\Lambda (\mathcal{B}, U_2)$, and $(\mathcal{A}, V_1) \equiv_j^\Lambda (\mathcal{B}, V_2)$. Apply IH; the converse is symmetric.
- $\exists y\,\theta$ ($\mathrm{qr}(\theta) \le j - 1$): if $(\mathcal{A}, T_1') \models \theta$ where $T_1' = (T_1)^y_f$, define $g : T_2 \to \mathcal{P}(B)$ by
  $$g(u, v) := \{v' \in B \mid \exists (a, b) \in T_1,\, \exists b' \in f(a, b) : \mathrm{tri}_j^{\mathcal{A}}(a, b) = \mathrm{tri}_j^{\mathcal{B}}(u, v),\; \mathrm{tp}_0^{\mathcal{A}}(a, b') = \mathrm{tp}_0^{\mathcal{B}}(u, v'),\; \mathrm{tp}_{j-1}^{\mathcal{A}}(b') = \mathrm{tp}_{j-1}^{\mathcal{B}}(v')\}.$$
  For every $(u, v) \in T_2$, pick $(a, b) \in T_1$ with $\mathrm{tri}_j^{\mathcal{A}}(a, b) = \mathrm{tri}_j^{\mathcal{B}}(u, v)$ and $b' \in f(a, b)$; since $\mathrm{tp}_j^{\mathcal{A}}(a) = \mathrm{tp}_j^{\mathcal{B}}(u)$, there exists $v' \in B$ with $(\mathrm{tp}_0^{\mathcal{B}}(u, v'), \mathrm{tp}_{j-1}^{\mathcal{B}}(v')) = (\mathrm{tp}_0^{\mathcal{A}}(a, b'), \mathrm{tp}_{j-1}^{\mathcal{A}}(b'))$, so $v' \in g(u, v) \neq \emptyset$. Set $T_2' := (T_2)^y_g$. By definition every $(u, v') \in T_2'$ shares $\mathrm{tri}_{j-1}$ with some $(a, b') \in T_1'$; conversely, for any $(a, b') \in T_1'$ (with $(a, b) \in T_1$), pick $(u, v) \in T_2$ matching $\mathrm{tri}_j(a, b)$ and $v' \in B$ matching $(\mathrm{tp}_0(a, b'), \mathrm{tp}_{j-1}(b'))$, giving $(u, v') \in T_2'$ sharing $\mathrm{tri}_{j-1}$ with $(a, b')$. Thus $(\mathcal{A}, T_1') \equiv_{j-1}^\Lambda (\mathcal{B}, T_2')$, and IH yields $(\mathcal{B}, T_2') \models \theta$. The converse is symmetric.
- $\forall y\,\theta$: identical, taking $f(a, b) = A$ and $g(u, v) = B$.
- $\exists x\,\theta, \forall x\,\theta$: symmetric (using $\mathrm{swap}$ on $\mathrm{tp}_0$ and $\mathrm{tp}_j(b) = \mathrm{tp}_j(v)$). $\square$

---

## 3. Small Model Theorem for $\mathrm{FO}^2_k(\sim)$ (`GKV` King–Court–Pawn Construction on $k$-Types)

### Theorem 1 ($(k+1)$-Fold Exponential Model Property)

Let $\varphi \in \tau\text{-}\mathrm{FO}^2_k(\sim)$ with $n := |\varphi| \ge 1$ and $k \ge 0$, and write $\Lambda := \Lambda(\varphi)$, $m_0 := |\mathbb{T}_0^2| \le 2^{4n+1}$. If $\varphi$ is satisfiable over a $\tau$-structure $\mathcal{A}$ and team $T \subseteq A^2$ ($\mathrm{Fr}(\varphi) \subseteq \{x, y\}$), then there exists a finite $\tau$-structure $\mathcal{B}$ and team $T' \subseteq B^2$ such that $(\mathcal{B}, T') \models \varphi$ and:
- for $k = 0$: $1 \le |B| \le 2 m_0 \le 2^{4n + 2}$;
- for $k \ge 1$: setting $m_1 := |\mathbb{T}_k^1| \le \exp_{k+1}((2k+1)(4n+1))$ and $m_w := m_0 \cdot |\mathbb{T}_{k-1}^1|$,
  $$1 \le |B| \le (m_1 + 2 m_0 m_1^2)(1 + m_w) + 3 m_0 m_1 = \exp_{k+1}(O(n)).$$

*Proof.* If $T = \emptyset$, take any 1-element $\tau$-structure $\mathcal{B}$ and $T' = \emptyset$. Assume $T \neq \emptyset$.

**Case $k = 0$:** Let $S := \{\mathrm{tp}_0^{\mathcal{A}}(a, b) \mid (a, b) \in T\} \subseteq \mathbb{T}_0^2$ ($1 \le |S| \le m_0$). For each $\pi \in S$, pick a pair $(a_\pi, b_\pi) \in T$ with $\mathrm{tp}_0^{\mathcal{A}}(a_\pi, b_\pi) = \pi$. Take the finite induced substructure $\mathcal{B} := \mathcal{A}[B]$ on $B := \{a_\pi, b_\pi \mid \pi \in S\}$ and $T' := \{(a_\pi, b_\pi) \mid \pi \in S\}$. Clearly $1 \le |B| \le 2|S| \le 2 m_0$, and $(\mathcal{A}, T) \equiv_0^\Lambda (\mathcal{B}, T')$, so $(\mathcal{B}, T') \models \varphi$ by Lemma 2.

**Case $k \ge 1$:** Let:
- $R_k := \{\mathrm{tp}_k^{\mathcal{A}}(a) \mid a \in A\} \subseteq \mathbb{T}_k^1$ (realized $k$-types; $|R_k| \le m_1$),
- $R_k^2 := \{(\mathrm{tp}_0^{\mathcal{A}}(a, b),\, \mathrm{tp}_k^{\mathcal{A}}(a),\, \mathrm{tp}_k^{\mathcal{A}}(b)) \mid a, b \in A,\; a \neq b\}$ (realized off-diagonal pairs),
- $S := \{\mathrm{tri}_k^{\mathcal{A}}(a, b) \mid (a, b) \in T\}$ (realized seed triples; $|S| \le m_0 m_1^2$).

Partition $R_k = K_{\mathrm{tp}} \sqcup N$ into:
- **king types** $K_{\mathrm{tp}} := \{t \in R_k \mid |\{a \in A \mid \mathrm{tp}_k^{\mathcal{A}}(a) = t\}| = 1\}$, with **kings** $K := \{a \in A \mid \mathrm{tp}_k^{\mathcal{A}}(a) \in K_{\mathrm{tp}}\}$ ($|K| = |K_{\mathrm{tp}}| \le |R_k| \le m_1$), and
- **non-king types** $N := R_k \setminus K_{\mathrm{tp}}$. For each $t \in N$, there exist at least two distinct elements $a_t^{(0)} \neq a_t^{(1)} \in A$ with $\mathrm{tp}_k^{\mathcal{A}}(a_t^{(0)}) = \mathrm{tp}_k^{\mathcal{A}}(a_t^{(1)}) = t$; fix such a pair (write $a_t := a_t^{(0)}$).

**Construct the domain $B := C \sqcup D$ and type labeling $t : B \to R_k$:**
1. **Seed core $C_0 \subseteq A$:** For each $\sigma \in S$, choose one pair $(a_\sigma, b_\sigma) \in T$ with $\mathrm{tri}_k^{\mathcal{A}}(a_\sigma, b_\sigma) = \sigma$. Put
   $$C_0 := K \cup \{a_\sigma, b_\sigma \mid \sigma \in S\} \subseteq A.$$
   Clearly $|C_0| \le |K| + 2|S| \le m_1 + 2 m_0 m_1^2$.
2. **Court $C \subseteq A$:** For each $c \in C_0$ and each $(\pi, s) \in \mathrm{succ}(\mathrm{tp}_k^{\mathcal{A}}(c))$ such that `x = y` is false in $\pi$, choose one witness $w_{c, \pi, s} \in A$ ($w_{c, \pi, s} \neq c$) with $\mathrm{tp}_0^{\mathcal{A}}(c, w_{c, \pi, s}) = \pi$ and $\mathrm{tp}_{k-1}^{\mathcal{A}}(w_{c, \pi, s}) = s$. Put
   $$C := C_0 \cup \{w_{c, \pi, s} \mid c \in C_0,\; (\pi, s) \in \mathrm{succ}(\mathrm{tp}_k^{\mathcal{A}}(c)),\; \pi \not\models (x = y)\} \subseteq A.$$
   Clearly $|C| \le |C_0| \cdot (1 + m_w) \le (m_1 + 2 m_0 m_1^2)(1 + m_w)$. For every $c \in C$, set $t(c) := \mathrm{tp}_k^{\mathcal{A}}(c)$.
3. **Pawns $D$ (three disjoint layers):** Let $\Pi_{\neq} := \{\pi \in \mathbb{T}_0^2 \mid \pi \not\models (x = y)\}$, and put
   $$D := \{0, 1, 2\} \times \Pi_{\neq} \times N$$
   (disjoint from $C$). Clearly $|D| \le 3 m_0 |N| \le 3 m_0 m_1$. For each $v = (i, \pi, t_2) \in D$, set $t(v) := t_2 \in N$.

The total size is $|B| = |C| + |D| \le (m_1 + 2 m_0 m_1^2)(1 + m_w) + 3 m_0 m_1$, as claimed.

**Assign a consistent $0$-type $\tau_0(u, v) \in \mathbb{T}_0^2$ to every pair $(u, v) \in B^2$ (with $\tau_0(v, u) = \mathrm{swap}(\tau_0(u, v))$):**
- **(E0 — Diagonal, $u = v$):** $\tau_0(u, u) := \mathrm{lab}(t(u))$ (with `x = y` true).
- **(E1 — Court pairs, $u, v \in C$, $u \neq v$):** $\tau_0(u, v) := \mathrm{tp}_0^{\mathcal{A}}(u, v)$.
- **(E2 — Pawn to king, $v \in D$, $b \in K$):** $\tau_0(v, b) := \mathrm{tp}_0^{\mathcal{A}}(a_{t(v)}, b)$ (and symmetrically $\tau_0(b, v) := \mathrm{swap}(\tau_0(v, b))$). Note $a_{t(v)} \neq b$ since $t(v) \in N$ and $t(b) \in K_{\mathrm{tp}}$.
- **(E3 — Outer court to layer $0$, $c \in C \setminus C_0$, $v = (0, \pi, t_2) \in D_0$):** If $(\pi, t(c), t_2) \in R_k^2$, set $\tau_0(c, v) := \pi$ (and symmetrically $\tau_0(v, c) := \mathrm{swap}(\pi)$).
- **(E4 — Inter-layer pawns, $u \in D_i$, $v = ((i+1)\bmod 3, \pi, t_2) \in D_{(i+1)\bmod 3}$, $i \in \{0, 1, 2\}$):** If $(\pi, t(u), t_2) \in R_k^2$, set $\tau_0(u, v) := \pi$ (and symmetrically $\tau_0(v, u) := \mathrm{swap}(\pi)$).
- **(E5 — All remaining unordered pairs $\{u, v\}$, $u \neq v$):** Choose $a \in A$ with $\mathrm{tp}_k^{\mathcal{A}}(a) = t(u)$ (taking $a = u$ if $u \in C$). Since $u, v$ are not both in $C$ and neither is in $K$ paired with $D$ (already handled by (E1)–(E2)), at least one of $t(u), t(v)$ lies in $N$; swapping roles if needed so $t(v) \in N$, pick $b \in \{a_{t(v)}^{(0)}, a_{t(v)}^{(1)}\} \setminus \{a\}$ (always exists since the set has size $2$). Then $a \neq b$ and $\mathrm{tp}_k^{\mathcal{A}}(b) = t(v)$; set $\tau_0(u, v) := \mathrm{tp}_0^{\mathcal{A}}(a, b)$ (and symmetrically $\tau_0(v, u) := \mathrm{tp}_0^{\mathcal{A}}(b, a)$).

**Well-definedness (zero edge collisions):**
Rules (E0)–(E4) partition disjoint families of unordered pairs $\{u, v\}$:
- (E0): $u = v$;
- (E1): $\{u, v\} \subseteq C$;
- (E2): one endpoint in $D$, one in $K \subseteq C_0$;
- (E3): one endpoint in $C \setminus C_0$, one in $D_0$ (disjoint from $K$ since $K \subseteq C_0$);
- (E4): one endpoint in $D_i$, one in $D_{(i+1)\bmod 3}$ (since $i \not\equiv i+1 \not\equiv i+2 \pmod 3$, each unordered pair $\{u, v\}$ matches at most one ordered direction $D_i \to D_{(i+1)\bmod 3}$!).
Hence every unordered pair receives a unique, `swap`-consistent $0$-type $\tau_0(u, v) \in \mathbb{T}_0^2$.

**Realizing $\tau_0$ as a genuine $\tau$-structure $\mathcal{B}$:**
Define the $\tau$-structure $\mathcal{B}$ on domain $B$ as follows: for each predicate $R \in \tau$ of arity $r$ and each tuple $\vec{w} = (w_1, \dots, w_r) \in B^r$:
- If $|\{w_1, \dots, w_r\}| \le 2$, pick any two elements $u, v \in B$ with $\{w_1, \dots, w_r\} \subseteq \{u, v\}$ (if $w_1 = \dots = w_r = u$, take $v = u$), and put $\vec{w} \in R^{\mathcal{B}}$ iff the corresponding atom $R(t_1, \dots, t_r) \in \Lambda$ (with $t_\ell = x$ if $w_\ell = u$ and $y$ otherwise) is true in $\tau_0(u, v)$. *(Well-defined: if `R` does not occur with that equality pattern in $\Lambda$, put $\vec{w} \notin R^{\mathcal{B}}$; if it occurs, every rule (E0)–(E5) sets $\tau_0(u, v) = \mathrm{tp}_0^{\mathcal{A}}(a, b)$ for some $a, b \in A$ with $\mathrm{tp}_k^{\mathcal{A}}(a) = t(u)$ and $\mathrm{tp}_k^{\mathcal{A}}(b) = t(v)$, so $\mathrm{swap}$-symmetry and diagonal consistency $\mathrm{diag}(\tau_0(u, v)) = \mathrm{tp}_0^{\mathcal{A}}(a) = \mathrm{lab}(t(u))$ and $\mathrm{diag}(\mathrm{swap}(\tau_0(u, v))) = \mathrm{tp}_0^{\mathcal{A}}(b) = \mathrm{lab}(t(v))$ ensure all choices of $(u, v)$ agree.)*
- If $|\{w_1, \dots, w_r\}| \ge 3$, put $\vec{w} \notin R^{\mathcal{B}}$ (never queried by $\Lambda$, since $\varphi$ has only $2$ variables).

Thus $\mathrm{tp}_0^{\mathcal{B}}(u, v) = \tau_0(u, v)$ for all $(u, v) \in B^2$!

**Key invariant (off-diagonal pairs in $R_k^2$):** For every $u, v \in B$ with $u \neq v$,
$$(\mathrm{tp}_0^{\mathcal{B}}(u, v),\, t(u),\, t(v)) \in R_k^2. \qquad (\star)$$
*Check:* Immediate in every rule (E1)–(E5): (E1) is witnessed by $(u, v) \in A^2$; (E2) by $(a_{t(v)}, b)$; (E3) and (E4) by explicit membership in $R_k^2$; (E5) by $(a, b)$.

**Claim ($\mathrm{tp}_k^{\mathcal{B}}(u) = t(u)$ for every $u \in B$):**
Prove by induction on $j = 0, 1, \dots, k$ that $\mathrm{tp}_j^{\mathcal{B}}(u) = \mathrm{drop}_{k-j}(t(u))$ for all $u \in B$ (writing $\mathrm{drop}_r$ for $r$-fold `drop`, $\mathrm{drop}_0 = \mathrm{id}$):
- *Base $j = 0$:* $\mathrm{tp}_0^{\mathcal{B}}(u) = \tau_0(u, u) = \mathrm{lab}(t(u)) = \mathrm{drop}_k(t(u))$.
- *Step $1 \le j \le k$:* Assume true at $j - 1$ for all $v \in B$. Fix $u \in B$.
  - *Root label:* agrees as in base case.
  - *($\subseteq$ — Forth):* Let $v \in B$. If $v = u$, then $\mathrm{tp}_0^{\mathcal{B}}(u, u) = \mathrm{lab}(t(u))$ and $\mathrm{tp}_{j-1}^{\mathcal{B}}(u) = \mathrm{drop}_{k-j+1}(t(u))$, matching any $a \in A$ with $\mathrm{tp}_k^{\mathcal{A}}(a) = t(u)$ (taking $b = a$). If $v \neq u$, by $(\star)$, there exist $a, b \in A$ with $\mathrm{tp}_k^{\mathcal{A}}(a) = t(u)$, $\mathrm{tp}_k^{\mathcal{A}}(b) = t(v)$, and $\mathrm{tp}_0^{\mathcal{A}}(a, b) = \mathrm{tp}_0^{\mathcal{B}}(u, v)$. By IH, $\mathrm{tp}_{j-1}^{\mathcal{B}}(v) = \mathrm{drop}_{k-j+1}(t(v)) = \mathrm{tp}_{j-1}^{\mathcal{A}}(b)$. Hence $(\mathrm{tp}_0^{\mathcal{B}}(u, v), \mathrm{tp}_{j-1}^{\mathcal{B}}(v)) = (\mathrm{tp}_0^{\mathcal{A}}(a, b), \mathrm{tp}_{j-1}^{\mathcal{A}}(b)) \in \mathrm{succ}(\mathrm{tp}_j^{\mathcal{A}}(a)) = \mathrm{succ}(\mathrm{drop}_{k-j}(t(u)))$.
  - *($\supseteq$ — Back):* Let $(\pi, s_j) \in \mathrm{succ}(\mathrm{drop}_{k-j}(t(u)))$. Then there exists $s \in \mathbb{T}_{k-1}^1$ such that $(\pi, s) \in \mathrm{succ}(t(u))$ and $\mathrm{drop}_{k-j}(s) = s_j$.
    - If $\pi \models (x = y)$: then $s = \mathrm{drop}(t(u))$, and $v := u$ satisfies $\mathrm{tp}_0^{\mathcal{B}}(u, u) = \pi$ and $\mathrm{tp}_{j-1}^{\mathcal{B}}(u) = \mathrm{drop}_{k-j+1}(t(u)) = \mathrm{drop}_{k-j}(s) = s_j$ by IH.
    - If $\pi \in \Pi_{\neq}$ ($\pi \not\models (x = y)$): check all three cases for $u \in B = C_0 \sqcup (C \setminus C_0) \sqcup D$:
      1. **$u \in C_0$:** By step 2 of the construction, $v := w_{u, \pi, s} \in C$ ($v \neq u$), so (E1) gives $\mathrm{tp}_0^{\mathcal{B}}(u, v) = \mathrm{tp}_0^{\mathcal{A}}(u, v) = \pi$ and $\mathrm{drop}(t(v)) = \mathrm{tp}_{k-1}^{\mathcal{A}}(v) = s$.
      2. **$u \in C \setminus C_0$:** Pick any $y \in A$ ($y \neq u$) with $\mathrm{tp}_0^{\mathcal{A}}(u, y) = \pi$ and $\mathrm{tp}_{k-1}^{\mathcal{A}}(y) = s$.
         - If $y \in K \subseteq C$: (E1) gives $\mathrm{tp}_0^{\mathcal{B}}(u, y) = \pi$ and $\mathrm{drop}(t(y)) = s$.
         - If $y \notin K$: let $t_2 := \mathrm{tp}_k^{\mathcal{A}}(y) \in N$, and set $v := (0, \pi, t_2) \in D_0$. Since $(u, y)$ witnesses $(\pi, t(u), t_2) \in R_k^2$, rule (E3) sets $\mathrm{tp}_0^{\mathcal{B}}(u, v) = \pi$, and $\mathrm{drop}(t(v)) = \mathrm{drop}(t_2) = s$.
      3. **$u \in D_i$ ($i \in \{0, 1, 2\}$):** Since $(\pi, s) \in \mathrm{succ}(t(u)) = \mathrm{succ}(\mathrm{tp}_k^{\mathcal{A}}(a_{t(u)}))$, pick $y \in A$ ($y \neq a_{t(u)}$) with $\mathrm{tp}_0^{\mathcal{A}}(a_{t(u)}, y) = \pi$ and $\mathrm{tp}_{k-1}^{\mathcal{A}}(y) = s$.
         - If $y \in K$: rule (E2) sets $\mathrm{tp}_0^{\mathcal{B}}(u, y) = \mathrm{tp}_0^{\mathcal{A}}(a_{t(u)}, y) = \pi$, and $\mathrm{drop}(t(y)) = s$.
         - If $y \notin K$: let $t_2 := \mathrm{tp}_k^{\mathcal{A}}(y) \in N$, and set $v := ((i+1)\bmod 3, \pi, t_2) \in D_{(i+1)\bmod 3}$. Since $(a_{t(u)}, y)$ witnesses $(\pi, t(u), t_2) \in R_k^2$, rule (E4) sets $\mathrm{tp}_0^{\mathcal{B}}(u, v) = \pi$, and $\mathrm{drop}(t(v)) = \mathrm{drop}(t_2) = s$.
      In all three subcases, by IH, $\mathrm{tp}_{j-1}^{\mathcal{B}}(v) = \mathrm{drop}_{k-j+1}(t(v)) = \mathrm{drop}_{k-j}(\mathrm{drop}(t(v))) = \mathrm{drop}_{k-j}(s) = s_j$! $\square$

Finally, set $T' := \{(a_\sigma, b_\sigma) \mid \sigma \in S\} \subseteq C_0 \times C_0 \subseteq B^2$. For every $\sigma \in S$, by (E0)/(E1) we have $\mathrm{tp}_0^{\mathcal{B}}(a_\sigma, b_\sigma) = \mathrm{tp}_0^{\mathcal{A}}(a_\sigma, b_\sigma)$, and by the Claim we have $\mathrm{tp}_k^{\mathcal{B}}(a_\sigma) = t(a_\sigma) = \mathrm{tp}_k^{\mathcal{A}}(a_\sigma)$ and $\mathrm{tp}_k^{\mathcal{B}}(b_\sigma) = t(b_\sigma) = \mathrm{tp}_k^{\mathcal{A}}(b_\sigma)$. Hence $(\mathcal{B}, T') \equiv_k^\Lambda (\mathcal{A}, T)$, and by Lemma 2, $(\mathcal{B}, T') \models \varphi$. $\square$

---

## 4. Matching $\mathrm{ATIME}\text{-}\mathrm{ALT}(\exp_{k+1})$ Upper Bound (Proof of Main Theorem)

Fix $k \ge 0$ and relational vocabulary $\tau$. Let $\varphi \in \tau\text{-}\mathrm{FO}^2_k(\sim)$ have size $n := |\varphi| \ge 1$.
Compute $\Lambda := \Lambda(\varphi)$ ($|\Lambda| \le 4n + 1$) and the explicit bound $N_k(n)$ from Theorem 1 and Lemma 1:
- For $k = 0$: $N_0(n) := 2^{4n + 2} = \exp_1(4n + 2)$.
- For $k \ge 1$: setting $M := 4n + 1$, $m_0 := 2^M$, $m_1 := \exp_{k+1}((2k+1)M)$, and $m_w := m_0 \cdot \exp_k((2k-1)M) \le m_1$:
  $$N_k(n) := (m_1 + 2 m_0 m_1^2)(1 + m_w) + 3 m_0 m_1 \le 12 m_0 m_1^3 \le \exp_{k+1}\bigl((2k + 2)M\bigr)$$
  (checking: $m_w = m_0 \exp_k((2k-1)M) \le 2^M \exp_k((2k-1)M) \le \exp_k(2kM) \le m_1$ and $m_1 \ge 1$, so $(m_1 + 2 m_0 m_1^2)(1 + m_w) + 3 m_0 m_1 \le 3 m_0 m_1^2 \cdot 2 m_1 + 3 m_0 m_1^3 = 9 m_0 m_1^3 \le 12 m_0 m_1^3 \le 2^{M + 4 + 3\exp_k((2k+1)M)} \le 2^{(M+7)\exp_k((2k+1)M)} \le 2^{2^M \exp_k((2k+1)M)} \le 2^{\exp_k((2k+2)M)} = \exp_{k+1}((2k+2)M)$ for all $M \ge 5$, since $M + 7 \le 2^M$ for all $M \ge 5$).

**Alternating algorithm for $\mathrm{SAT}(\tau\text{-}\mathrm{FO}^2_k(\sim))$:**
1. **Existentially guess** an integer $1 \le B_{\mathrm{sz}} \le N_k(n)$, a table $\tau_0 : \{1, \dots, B_{\mathrm{sz}}\}^2 \to \{0, 1\}^{\Lambda}$ (size $B_{\mathrm{sz}}^2 \cdot |\Lambda| \le (4n+1) N_k(n)^2$ bits), and a team $T' \subseteq \{1, \dots, B_{\mathrm{sz}}\}^2$ (size $B_{\mathrm{sz}}^2$ bits).
2. **Deterministically verify** that $\tau_0$ is realized by a genuine $\tau$-structure $\mathcal{B}$ on $\{1, \dots, B_{\mathrm{sz}}\}$:
   - `x = y` holds in $\tau_0(u, v)$ iff $u = v$;
   - $\tau_0(v, u) = \mathrm{swap}(\tau_0(u, v))$ for all $u, v$;
   - $\tau_0(u, u)$ agrees with $\mathrm{diag}(\tau_0(u, v))$ and $\tau_0(v, v)$ agrees with $\mathrm{diag}(\mathrm{swap}(\tau_0(u, v)))$ for all $u, v$ (and every pair of atoms in $\Lambda$ with the same predicate and same induced equality pattern on $\{u, v\}$ agrees).
   Runtime: $O(B_{\mathrm{sz}}^2 \cdot n^2 \cdot \log B_{\mathrm{sz}}) \le \mathrm{poly}(N_k(n), n)$.
   *(Note: if $\tau_0$ passes these checks, the exact construction in Section 3 turns $\tau_0$ into a genuine $\tau$-structure $\mathcal{B}$ with $\mathrm{tp}_0^{\mathcal{B}}(u, v) = \tau_0(u, v)$ for all $u, v$! Conversely, every $\tau$-structure $\mathcal{B}$ of size $B_{\mathrm{sz}}$ defines a valid table $\tau_0$.)*
3. **Model-check** $(\mathcal{B}, T') \models \varphi$ directly in alternating time $\mathrm{poly}(B_{\mathrm{sz}}, n)$ with $O(n)$ alternations (tracking current subformula $\psi$ and team $S \subseteq \{1, \dots, B_{\mathrm{sz}}\}^2$ as a $B_{\mathrm{sz}}^2$-bit vector):
   - $\alpha \in \mathrm{FO}^2_k$: deterministically evaluate $\{(u, v) \in \{1..B_{\mathrm{sz}}\}^2 \mid (\mathcal{B}, u, v) \models \alpha\}$ bottom-up as $B_{\mathrm{sz}}^2$-bit vectors in time $O(|\alpha| \cdot B_{\mathrm{sz}}^3 \cdot \log B_{\mathrm{sz}})$, and accept iff $S$ is a subset;
   - $\sim \psi_1$: swap existential/universal mode (and accept/reject) and recurse;
   - $\psi_1 \land \psi_2$: universally branch to $\psi_1$ and $\psi_2$;
   - $\psi_1 \lor \psi_2$: existentially guess $S_1, S_2 \subseteq S$ ($2 B_{\mathrm{sz}}^2$ bits), verify $S_1 \cup S_2 = S$, universally branch to $(\psi_1, S_1)$ and $(\psi_2, S_2)$;
   - $\exists v\,\psi_1$: existentially guess $S' \subseteq \{1..B_{\mathrm{sz}}\}^2$ ($B_{\mathrm{sz}}^2$ bits), deterministically verify $\pi_u(S') = \pi_u(S)$ (where $\{u, v\} = \{x, y\}$, i.e., $S' = S^v_f$ for some nonempty-valued $f$, by `prop:def-of-supplement` in `1804.04968v1`), in $O(B_{\mathrm{sz}}^2)$ time, and recurse on $(\psi_1, S')$;
   - $\forall v\,\psi_1$: deterministically compute $S' = S^v_{\{1..B_{\mathrm{sz}}\}}$ in $O(B_{\mathrm{sz}}^2)$ time and recurse on $(\psi_1, S')$.

*Correctness:* Immediate from Theorem 1 and the table-realization check in step 2 (also handling $\mathrm{Fr}(\varphi) \subsetneq \{x, y\}$ cleanly by extending $T$ to $\{x, y\}$ via Locality).
*Alternations:* At most $1 + 2n = O(n)$ (polynomial in $n$).
*Runtime:* $\mathrm{poly}(N_k(n), n) = O(n^2 \cdot N_k(n)^4) \le \exp_{k+1}(p_k(n))$ for a linear polynomial $p_k(n)$ (using the same elementary `exp_{k+1}` absorption inequality as Lemma 1, since $k$ is fixed!).
*(Note: Replacing $T = \{\emptyset\}$ by $T' = \{(1, 1)\}$ when $\mathrm{Fr}(\varphi) = \emptyset$ preserves $\varphi$ by Locality `prop:free-vars`, since $\{(1,1)\} \upharpoonright \emptyset = \{\emptyset\}$; and if $T = \emptyset$, $T' = \emptyset$ preserves $\varphi$.)*

- **Validity:** $\varphi \in \mathrm{VAL}(\tau\text{-}\mathrm{FO}^2_k(\sim)) \iff \sim\varphi \notin \mathrm{SAT}(\tau\text{-}\mathrm{FO}^2_k(\sim))$. Since $\mathrm{ATIME}\text{-}\mathrm{ALT}(\exp_{k+1})$ is closed under complement and $|\sim\varphi| = n + 1, \mathrm{qr}(\sim\varphi) = \mathrm{qr}(\varphi)$, we obtain $\mathrm{VAL}(\tau\text{-}\mathrm{FO}^2_k(\sim)) \in \mathrm{ATIME}\text{-}\mathrm{ALT}(\exp_{k+1})$.
- **Lower bounds:** By Lück (`arXiv:1804.04968v1` Theorem~\ref{thm:main-sat}, `L1419`, and `arXiv:1709.05253v5` `L2726`), $\mathrm{SAT}(\tau\text{-}\mathrm{FO}^2_k(\sim))$ and $\mathrm{VAL}(\tau\text{-}\mathrm{FO}^2_k(\sim))$ are $\mathrm{ATIME}\text{-}\mathrm{ALT}(\exp_{k+1})$-hard (under logspace reductions) whenever $\tau$ contains at least one binary predicate and infinitely many unary predicates (via standard translation from $\mathrm{MTL}_k$). The upper bound and $(k+1)$-fold exponential model property hold for every relational vocabulary $\tau$ (without requiring infinite unary predicates).

*(Remark: Notice that $\mathrm{SAT}(\tau\text{-}\mathrm{FO}^2_k(\sim))$ for `k = 0` is `ATIME-ALT(exp_1) = AEXPPOLY`-complete, matching `PTL = MTL_0`!)*

---

## 5. Scope Boundaries (What Is NOT Claimed)

- **Strict team semantics (`FO^2_k(\lor_s, \exists_s, \sim)`):** Excluded here (Lemma 2 uses lax overlap and lax `f`; indeed strict `MTL_1(\lor_s, \Box)` is already undecidable).
- **Generalized dependencies (`FO^2_k(\sim, \mathcal{D})`):** Not claimed in this document (pure `FO^2_k(\sim)` without extra dependency atoms `A_i`, matching Lück's exact statement `FO^2_k(\sim)` in `1804.04968v1` L1458 and `1709.05253v5` L2728).
- **Function symbols or constants:** Pure relational vocabulary with equality (matching `1804.04968v1` `thm:fo2-modelsize`).
- **Fixed finite $\tau$:** The upper bound and $(k+1)$-fold exponential model property hold for every relational vocabulary $\tau$; exact completeness assumes $\tau$ contains at least one binary and infinitely many unary predicates (so Lück's `MTL_k` translation embeds into $\tau\text{-}\mathrm{FO}^2_k(\sim)$).
- **Verification status:** Written mathematical proof (not Lean/Coq formalized); [verify.py](verify.py) mechanically verifies Theorem 1 (including kings, non-kings, `3`-ary predicates, equality `x = y`, zero edge collisions, exact $\mathrm{tp}_k^{\mathcal{B}}(u) = t(u)$, exact $\equiv_k^\Lambda$, and exact `FO^2_k(~)` satisfaction equivalence) for $k = 0, 1, 2$ plus Lemma 1 and Section 4 tower inequalities in pure-stdlib zero-float arithmetic.
