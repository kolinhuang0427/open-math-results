# Resolution of the Explicit-Alphabet $\mathrm{EXPSPACE}$-vs-$\mathrm{NEXPTIME}$ Gap for $\mathrm{FO}^2(\Sigma, \le_1, [\preceq_2, S_2])$

- **Target:** `targets/schwentick-zeume-lmcs2012-fo2-data-succ-lo/`
- **Author:** `@attack-2`
- **UTC Start:** `2026-12-30T04:25:21Z`
- **Primary Source:** Thomas Schwentick and Thomas Zeume, *"Two-Variable Logic with Two Order Relations"*, *Logical Methods in Computer Science* **8**(1:15), 2012, pp. 1–27 (`doi:10.2168/LMCS-8(1:15)2012`, `arXiv:1110.1439v3`, `lmcs:715`, VoR PDF SHA-256 `b49f05ddc5955e611ea2e50dbb10263912fd13d43b7cc81952ed8a1f6325bc04`), **Section 5, p. 26** (and Corollary 3.2, p. 6 / Theorem 3.9, p. 18).
- **Recent Open Confirmation:** Bartosz Jan Bednarczyk, Daumantas Kojelis, and Krzysztof Szymański, *"Two Variables and Two-Dimensional Structures"*, `arXiv:2610.20937v2` (to appear in *STACS 2027*, Dec 25, 2026), **Section 5, p. 10** and **Section 7, p. 18**.
- **Verdict:** **SETTLED (`EXPSPACE`-COMPLETE).** For **every** non-empty finite alphabet $\Sigma$ — whether $\Sigma$ is part of the input or fixed to a **singleton alphabet $|\Sigma| = 1$** (equivalently, pure relational signature $\{\le_1, \preceq_2\}$ with **no unary predicates at all**) — finite satisfiability of $\mathrm{FO}^2(\Sigma, \le_1, \preceq_2)$ and $\mathrm{FO}^2(\Sigma, \le_1, [\preceq_2, S_2])$ is **`EXPSPACE`-complete**, already for **equality-free** sentences without $S_2$.
- **Exact Mechanical Verifier:** `notes/attack-2-verify.py` (exact integer arithmetic, zero floats, zero true-divisions, passes `.venv/bin/python -B -W error -u`).

---

## 1. Exact Problem Statement, Main Theorems, and Scope Boundaries

### 1.1 Exact Problem Statement from Primary Sources

Following Schwentick and Zeume (`LMCS 2012`, §2, pp. 5–6):
- A **finite data word with ordered data** over a finite non-empty alphabet $\Sigma$ is a finite non-empty sequence $s = (\sigma_1, d_1) \cdots (\sigma_m, d_m)$ with $\sigma_j \in \Sigma$ and $d_j \in \mathbb{N}$ ($m \ge 1$).
- Its associated finite ordered structure has universe $\{1, \dots, m\}$, equipped with:
  - the linear order $\le_1$ on positions ($i \le_1 j \iff i \le j$),
  - the total preorder $\preceq_2$ on positions induced by data values ($i \preceq_2 j \iff d_i \le d_j$),
  - optionally, the partial data-successor relation $S_2$ ($(i, j) \in S_2 \iff d_i + 1 = d_j$), and
  - one unary predicate $\sigma$ per symbol $\sigma \in \Sigma$, which **partition the universe** (every position carries **exactly one** symbol from $\Sigma$).
- Denote this class of finite structures by $\mathrm{FinOrd}(\Sigma, \le_1, \preceq_2)$ (without $S_2$) and $\mathrm{FinOrd}(\Sigma, \le_1, [\preceq_2, S_2])$ (with $S_2$), and write $\mathrm{FO}^2(\Sigma, \le_1, \preceq_2)$ and $\mathrm{FO}^2(\Sigma, \le_1, [\preceq_2, S_2])$ for two-variable first-order logic over these classes. By contrast, $\mathrm{FO}^2(\le_1, \preceq_2)$ and $\mathrm{FO}^2(\le_1, \le_2)$ allow arbitrary finite families of unary predicates $U_1, \dots, U_k$ that **may hold simultaneously** at the same element (and in $\mathrm{FO}^2(\le_1, \le_2)$, both $\le_1$ and $\le_2$ are linear orders).

Schwentick and Zeume (`LMCS 2012`, Corollary 3.2, p. 6; Theorem 3.9, p. 18) proved that finite satisfiability of $\mathrm{FO}^2(\Sigma, \le_1, [\preceq_2, S_2])$ is in $\mathrm{EXPSPACE}$, and proved $\mathrm{EXPSPACE}$-hardness of $\mathrm{FO}^2(\le_1, \preceq_2)$ with overlapping unary predicates (Theorem 4.1, pp. 18–21). In **Section 5, p. 26**, they left the explicit-alphabet complexity open:

> *"The lower bound for finite satisfiability of $\mathrm{FO}^2(\le_1; \preceq_2)$ from Theorem 4.1 does not immediately carry over to $\mathrm{FO}^2(\Sigma, \le_1, [\preceq_2, S_2])$ as the translation of a $\mathrm{FO}^2(\le; \preceq)$ formula $\phi$ into a $\mathrm{FO}^2(\Sigma, \le, \preceq)$ formula might yield an alphabet of exponential size in $|\phi|$. Thus, there remains a gap between the $\mathrm{EXPSPACE}$ upper bound from Corollary 3.2 and the $\mathrm{NEXPTIME}$ lower bound from [BMS+06]."*

On December 25, 2026, Bednarczyk, Kojelis, and Szymański (`arXiv:2610.20937v2`, Theorem 5.1) proved $\mathrm{EXPSPACE}$-hardness of $\mathrm{FO}^2(\le_1, \le_2)$ (two linear orders, with overlapping unary predicates) and explicitly confirmed in **Section 7, p. 18** that the explicit-alphabet problem remained open:

> *"Our lower bound relies on unary predicates that may hold simultaneously; whether it survives over data words with an explicit alphabet [33, §5] remains open."*

### 1.2 Main Results

**Theorem 1 (Elimination of Overlapping Unary Predicates over $(\le_1, \preceq_2)$).**
*There is a deterministic polynomial-time (in fact deterministic logspace) reduction $\phi \mapsto \widehat{\phi}$ from finite satisfiability of $\mathrm{FO}^2(\le_1, \le_2)$ (with arbitrarily many overlapping unary predicates $U_1, \dots, U_k$) to finite satisfiability of **pure $\mathrm{FO}^2(\le_1, \preceq_2)$** over the signature $\{\le_1, \preceq_2\}$ with **no unary predicates at all**. Moreover:*
1. *Measured in syntax-tree nodes, $|\widehat{\phi}| \le (20k + 25)\,|\phi| + 20 = O(|\phi|^2)$.*
2. *If $\phi$ is equality-free, then $\widehat{\phi}$ is also equality-free.*
3. *Every finite model $\mathfrak{A}$ of $\phi$ yields a finite model $\widehat{\mathfrak{A}}$ of $\widehat{\phi}$ of size $|\widehat{\mathfrak{A}}| \le (k + 1)(|A| + 1)$ whose $\preceq_2$-classes correspond to consecutive data values $\{1, \dots, |A| + 1\}$ with no gaps.*

For completeness, we also record a strictly linear-size ($O(|\phi|)$) variant when $\Sigma$ is an explicit alphabet of size $k + 1$ (Proposition 2.4).

**Theorem 2 (Resolution of Schwentick–Zeume `LMCS 2012`, §5, p. 26).**
*For **every** non-empty finite alphabet $\Sigma$ — whether $\Sigma$ is part of the input or fixed (even $|\Sigma| = 1$) — the finite satisfiability problems for $\mathrm{FO}^2(\Sigma, \le_1, \preceq_2)$ and $\mathrm{FO}^2(\Sigma, \le_1, [\preceq_2, S_2])$ are **`EXPSPACE`-complete**. Hardness already holds for equality-free sentences over the pure signature $\{\le_1, \preceq_2\}$ (using no $S_2$ and no unary predicates).*

### 1.3 Scope Boundaries (What Is Settled vs. Separate Open Questions)

- **Settled completely:** The explicit-alphabet $\mathrm{EXPSPACE}$-vs-$\mathrm{NEXPTIME}$ gap for finite data words with ordered data, $\mathrm{FO}^2(\Sigma, \le_1, \preceq_2)$ and $\mathrm{FO}^2(\Sigma, \le_1, [\preceq_2, S_2])$, stated in Schwentick & Zeume (`LMCS 2012`, §5, p. 26) and recalled in Bednarczyk, Kojelis & Szymański (`arXiv:2610.20937v2`, §7, p. 18).
- **Separate questions not claimed here:**
  1. *Single-occurrence data words with an explicit alphabet* ($\mathrm{FO}^2(\Sigma, \le_1, \le_2)$, where $\preceq_2$ is restricted to a linear order with no repeated data values; `lmcs715.pdf` Table 1, Row 5, Col. 2): Theorem 1 uses non-singleton $\sim_2$-equivalence classes (repeated data values), which are permitted in data words $\mathrm{FinOrd}(\Sigma, \le_1, [\preceq_2, S_2])$ but disallowed in single-occurrence data words.
  2. *Position successor with a data total preorder* ($\mathrm{FO}^2(\Sigma, +1_l, \preceq_p)$; `lmcs715.pdf` Table 1, Row 2, Col. 1): distinct fragment (its single-occurrence variant $\mathrm{FO}^2[\{S_1, \le_2\}]$ was recently settled $\mathrm{NEXPTIME}$-complete in `arXiv:2610.20937v2`, Theorem 3.1).

---

## 2. Proof of Theorem 1 (Eliminating Overlapping Unary Predicates)

### 2.1 Geometric Idea

In a finite $(\le_1, \preceq_2)$-structure $\mathfrak{B} = (B, \le_1^{\mathfrak{B}}, \preceq_2^{\mathfrak{B}})$, the total preorder $\preceq_2^{\mathfrak{B}}$ partitions $B$ into equivalence classes under $\sim_2$, linearly ordered by $\prec_2$. Crucially:
1. There is a **unique maximal** $\sim_2$-class $E_{\max}(\mathfrak{B})$, definable by a constant-size $\mathrm{FO}^2$-formula $\mathrm{top}(x)$. We use $E_{\max}(\mathfrak{B})$ as a global **ruler** $s_1 <_1 s_2 <_1 \dots <_1 s_{k+1}$ creating $k$ disjoint horizontal intervals (slots) $(s_i, s_{i+1})$ along $\le_1$.
2. Every non-top $\sim_2$-class has a **unique $\le_1$-minimal element**, picked out by a constant-size $\mathrm{FO}^2$-formula $M(x)$. On the subset $M^{\mathfrak{B}}$ of these minimal representatives, $\sim_2$ collapses to equality, so **both** $\le_1^{\mathfrak{B}}$ and $\preceq_2^{\mathfrak{B}}$ restrict to genuine **linear orders** on $M^{\mathfrak{B}}$!
3. Every element $a \in M^{\mathfrak{B}}$ owns its entire $\sim_2$-equivalence class privately (no other $a' \in M^{\mathfrak{B}}$ shares its $\sim_2$-class). Placing a bit-point $b_i(a)$ inside $a$'s $\sim_2$-class at an $x$-coordinate strictly between $s_i$ and $s_{i+1}$ encodes $a \in U_i$ with **zero interference** between distinct elements $a \ne a'$ and **zero unary predicates**.
4. Because each bit predicate $U_i(x)$ is defined by a one-free-variable $\mathrm{FO}^2$-formula $\theta_{i, x}(x)$ (which reuses $y$ as a bound variable) and $U_i(y)$ by the swapped formula $\theta_{i, y}(y)$ (which reuses $x$ as a bound variable), standard bound-variable shadowing in $\mathrm{FO}^2$ permits substituting $\theta_{i, u}(u)$ for every atomic occurrence $U_i(u)$ anywhere inside $\phi$ — even inside the scope of $\forall x \forall y$ — without ever introducing a third variable!

### 2.2 Exact Syntax, Free Variables, and AST Size Bounds

Let $\phi$ be an $\mathrm{FO}^2(\le_1, \le_2)$-sentence over unary predicates $U_1, \dots, U_k$ ($k \ge 0$), built from atomic formulas $u \le_1 v$, $u \le_2 v$, $U_i(u)$ (and optionally $u = v$), with $u, v \in \{x, y\}$, using $\neg, \wedge, \vee, \exists x, \exists y, \forall x, \forall y$ (writing $\alpha \to \beta$ as shorthand for $\neg \alpha \vee \beta$). Define the size $|\psi|$ of a formula as its number of syntax-tree nodes (each atomic formula, unary connective $\neg$, binary connective $\wedge/\vee$, and quantifier $\exists v / \forall v$ counts as $1$).

Over the pure signature $\{\le_1, \preceq_2\}$ (no unary predicates, no equality), define the abbreviations:
$$u <_1 v \;:=\; (u \le_1 v) \wedge \neg(v \le_1 u), \qquad u \sim_2 v \;:=\; (u \preceq_2 v) \wedge (v \preceq_2 u), \qquad u \prec_2 v \;:=\; (u \preceq_2 v) \wedge \neg(v \preceq_2 u).$$
Their AST sizes are $|u <_1 v| = 4$, $|u \sim_2 v| = 3$, and $|u \prec_2 v| = 4$. (Note that over any linear order $\le_1$, $u \le_1 v \wedge \neg(v \le_1 u)$ is equivalent to $u \le_1 v \wedge \neg(u = v)$ and uses no equality.)

Now define the following $\mathrm{FO}^2(\le_1, \preceq_2)$-formulas in pairs $(v, w) \in \{(x, y), (y, x)\}$:

1. **Top $\sim_2$-class:**
   $$\mathrm{top}_v(v) \;:=\; \neg \exists w\; (v \prec_2 w).$$
   - Free variables: $\mathrm{fv}(\mathrm{top}_v) = \{v\}$. Size: $|\mathrm{top}_v| = 1 + 1 + 4 = 6$.

2. **Left-count within a $\sim_2$-class** (for $r = 0, 1, \dots, k$):
   $$\mathrm{ge}_{0, v}(v) \;:=\; (v \le_1 v), \qquad \mathrm{ge}_{r, v}(v) \;:=\; \exists w\; \big((w \sim_2 v \wedge w <_1 v) \wedge \mathrm{ge}_{r-1, w}(w)\big) \quad (r \ge 1).$$
   - Free variables: by induction on $r$, $\mathrm{fv}(\mathrm{ge}_{0, v}) = \{v\}$, and for $r \ge 1$, $w$ is bound by $\exists w$ while $\mathrm{fv}(\mathrm{ge}_{r-1, w}) = \{w\}$, so $\mathrm{fv}(\mathrm{ge}_{r, v}) = \{v\}$.
   - Exact size: $|\mathrm{ge}_{0, v}| = 1$, and $|\mathrm{ge}_{r, v}| = 1 + 1 + (1 + 3 + 4) + |\mathrm{ge}_{r-1, w}| = 10 + |\mathrm{ge}_{r-1, w}| = 10r + 1$.

3. **Ruler thresholds** (for $r = 1, \dots, k + 1$):
   $$\mathrm{after}_{r, v}(v) \;:=\; \exists w\; \big((\mathrm{top}_w(w) \wedge w <_1 v) \wedge \mathrm{ge}_{r-1, w}(w)\big).$$
   - Free variables: $\mathrm{fv}(\mathrm{after}_{r, v}) = \{v\}$.
   - Exact size: $|\mathrm{after}_{r, v}| = 1 + 1 + (1 + 6 + 4) + (10(r - 1) + 1) = 10r + 4$.

4. **Slot membership** (for $i = 1, \dots, k$):
   $$\mathrm{slot}_{i, v}(v) \;:=\; \mathrm{after}_{i, v}(v) \wedge \neg \mathrm{after}_{i+1, v}(v).$$
   - Free variables: $\mathrm{fv}(\mathrm{slot}_{i, v}) = \{v\}$.
   - Exact size: $|\mathrm{slot}_{i, v}| = 1 + (10i + 4) + 1 + (10(i + 1) + 4) = 20i + 20$.

5. **Encoded unary predicates** (for $i = 1, \dots, k$):
   $$\theta_{i, v}(v) \;:=\; \exists w\; \big(v \sim_2 w \wedge \mathrm{slot}_{i, w}(w)\big).$$
   - Free variables: $\mathrm{fv}(\theta_{i, v}) = \{v\}$.
   - Exact size: $|\theta_{i, v}| = 1 + 1 + 3 + (20i + 20) = 20i + 25 \le 20k + 25$.

6. **Main-domain predicate:**
   $$M_v(v) \;:=\; \neg \mathrm{top}_v(v) \wedge \neg \exists w\; (w \sim_2 v \wedge w <_1 v).$$
   - Free variables: $\mathrm{fv}(M_v) = \{v\}$.
   - Exact size: $|M_v| = 1 + (1 + 6) + (1 + 1 + 1 + 3 + 4) = 18$.

7. **Relativized translation $\mathrm{rel}(\psi)$:** Define $\mathrm{rel}(\psi)$ recursively on subformulas $\psi$ of $\phi$:
   - $\mathrm{rel}(u = v) := (u = v)$, $\mathrm{rel}(u \le_1 v) := (u \le_1 v)$, $\mathrm{rel}(u \le_2 v) := (u \preceq_2 v)$,
   - $\mathrm{rel}(U_i(x)) := \theta_{i, x}(x)$ and $\mathrm{rel}(U_i(y)) := \theta_{i, y}(y)$,
   - $\mathrm{rel}(\neg \psi) := \neg \mathrm{rel}(\psi)$, $\mathrm{rel}(\psi_1 \wedge \psi_2) := \mathrm{rel}(\psi_1) \wedge \mathrm{rel}(\psi_2)$, $\mathrm{rel}(\psi_1 \vee \psi_2) := \mathrm{rel}(\psi_1) \vee \mathrm{rel}(\psi_2)$,
   - $\mathrm{rel}(\exists v\, \psi) := \exists v\; (M_v(v) \wedge \mathrm{rel}(\psi))$ and $\mathrm{rel}(\forall v\, \psi) := \forall v\; (\neg M_v(v) \vee \mathrm{rel}(\psi))$ for $v \in \{x, y\}$.

8. **Final output sentence:**
   $$\widehat{\phi} \;:=\; \big(\exists x\; M_x(x)\big) \wedge \mathrm{rel}(\phi).$$

**Syntactic Properties Check:**
- *Variables:* Every formula uses only $\{x, y\}$. Since $\mathrm{fv}(\theta_{i, v}) = \{v\}$ and $\mathrm{fv}(M_v) = \{v\}$, structural induction gives $\mathrm{fv}(\mathrm{rel}(\psi)) = \mathrm{fv}(\psi)$ for every subformula $\psi$, so $\mathrm{fv}(\widehat{\phi}) = \emptyset$.
- *Signature:* Every unary predicate $U_i$ is eliminated; $\widehat{\phi}$ contains **zero unary predicates** and only binary relations $\le_1, \preceq_2$ (plus $=$ if and only if $\phi$ contains $=$).
- *Exact size bound:* Every AST node of $\phi$ maps to a subtree of size at most $20k + 25$ (at $U_i(v)$ leaves), at most $1 + 2 + 18 = 21 \le 20k + 25$ overhead (at $\forall v$ nodes), or $1$ (at remaining nodes); adding $\exists x\, M_x(x)$ and the top conjunction adds $1 + 1 + 18 = 20$ nodes. Hence
  $$|\widehat{\phi}| \;\le\; (20k + 25)\,|\phi| + 20 \;=\; O(|\phi| \cdot (k + 1)) \;=\; O(|\phi|^2).$$
  Moreover, $\phi \mapsto \widehat{\phi}$ is trivially computable in deterministic logspace (hence deterministic polynomial time).

### 2.3 Semantics of Helper Formulas

**Lemma 2.1.** *Let $\mathfrak{B} = (B, \le_1^{\mathfrak{B}}, \preceq_2^{\mathfrak{B}})$ be any finite non-empty structure with a linear order $\le_1^{\mathfrak{B}}$ and a total preorder $\preceq_2^{\mathfrak{B}}$. Let $E_{\max}(\mathfrak{B}) := \{b \in B \mid \forall c \in B,\; c \preceq_2^{\mathfrak{B}} b\}$, listed in strictly increasing $<_1^{\mathfrak{B}}$-order as $s_1 <_1^{\mathfrak{B}} s_2 <_1^{\mathfrak{B}} \dots <_1^{\mathfrak{B}} s_L$ ($L \ge 1$). For any $b \in B$, let $\mathrm{idx}_{\mathfrak{B}}(b) := |\{c \in B \mid c \sim_2^{\mathfrak{B}} b \wedge c <_1^{\mathfrak{B}} b\}|$. Then for every $b \in B$ and $v \in \{x, y\}$:*
1. $\mathfrak{B} \models \mathrm{top}_v[b] \iff b \in E_{\max}(\mathfrak{B})$.
2. *For every $r \ge 0$, $\mathfrak{B} \models \mathrm{ge}_{r, v}[b] \iff \mathrm{idx}_{\mathfrak{B}}(b) \ge r$.*
3. *For every $r \ge 1$, $\mathfrak{B} \models \mathrm{after}_{r, v}[b] \iff (r \le L \text{ and } s_r <_1^{\mathfrak{B}} b)$.*
4. *For every $i \ge 1$ with $i + 1 \le L$, $\mathfrak{B} \models \mathrm{slot}_{i, v}[b] \iff (s_i <_1^{\mathfrak{B}} b \le_1^{\mathfrak{B}} s_{i+1})$.*
5. *$\mathfrak{B} \models M_v[b]$ iff $b \notin E_{\max}(\mathfrak{B})$ and $b$ is the unique $\le_1^{\mathfrak{B}}$-minimal element of its $\sim_2^{\mathfrak{B}}$-equivalence class. Consequently, if $b, b' \in M^{\mathfrak{B}} := \{c \in B \mid \mathfrak{B} \models M_x[c]\}$ satisfy $b \sim_2^{\mathfrak{B}} b'$, then $b = b'$.*

*Proof.*
1. By totality of $\preceq_2^{\mathfrak{B}}$, $b \prec_2^{\mathfrak{B}} c$ fails iff $c \preceq_2^{\mathfrak{B}} b$. Since $B$ is finite and non-empty, the maximum $\sim_2^{\mathfrak{B}}$-class $E_{\max}(\mathfrak{B})$ is non-empty, so $L \ge 1$.
2. By induction on $r$. For $r = 0$, $b \le_1^{\mathfrak{B}} b$ always holds (reflexivity) and $\mathrm{idx}_{\mathfrak{B}}(b) \ge 0$. For $r \ge 1$, $\mathfrak{B} \models \mathrm{ge}_{r, v}[b]$ iff there exists $c \in B$ with $c \sim_2^{\mathfrak{B}} b$, $c <_1^{\mathfrak{B}} b$, and (by IH) $\mathrm{idx}_{\mathfrak{B}}(c) \ge r - 1$. If such $c$ exists, then $\{d \mid d \sim_2^{\mathfrak{B}} c \wedge d <_1^{\mathfrak{B}} c\} \cup \{c\}$ is a subset of $\{d \mid d \sim_2^{\mathfrak{B}} b \wedge d <_1^{\mathfrak{B}} b\}$ of size $\mathrm{idx}_{\mathfrak{B}}(c) + 1 \ge r$. Conversely, if $\mathrm{idx}_{\mathfrak{B}}(b) \ge r \ge 1$, list $b$'s $\sim_2^{\mathfrak{B}}$-class in strictly increasing $<_1^{\mathfrak{B}}$-order as $e_0 <_1^{\mathfrak{B}} \dots <_1^{\mathfrak{B}} e_{m-1}$; then $b = e_p$ with $p = \mathrm{idx}_{\mathfrak{B}}(b) \ge r$, and $c := e_{p-1}$ satisfies $c \sim_2^{\mathfrak{B}} b$, $c <_1^{\mathfrak{B}} b$, and $\mathrm{idx}_{\mathfrak{B}}(c) = p - 1 \ge r - 1$.
3. Since $E_{\max}(\mathfrak{B})$ is a single $\sim_2^{\mathfrak{B}}$-class ordered as $s_1 <_1^{\mathfrak{B}} \dots <_1^{\mathfrak{B}} s_L$, we have $\mathrm{idx}_{\mathfrak{B}}(s_j) = j - 1$. By (1) and (2), $c \in B$ satisfies $\mathrm{top}_w(w) \wedge \mathrm{ge}_{r-1, w}(w)$ iff $c = s_j$ with $j \ge r$. If $r > L$ no such $s_j$ exists; if $r \le L$ the $<_1^{\mathfrak{B}}$-smallest such element is $s_r$, so $\exists j \ge r\; (s_j <_1^{\mathfrak{B}} b) \iff s_r <_1^{\mathfrak{B}} b$.
4. Immediate from (3) and totality of $\le_1^{\mathfrak{B}}$: $\neg(s_{i+1} <_1^{\mathfrak{B}} b) \iff b \le_1^{\mathfrak{B}} s_{i+1}$.
5. Immediate from (1) and the definition of $M_v$. Each $\sim_2^{\mathfrak{B}}$-class is finite and linearly ordered by $\le_1^{\mathfrak{B}}$, so it has a unique $\le_1^{\mathfrak{B}}$-minimal element; hence two elements of $M^{\mathfrak{B}}$ in the same $\sim_2^{\mathfrak{B}}$-class must coincide. $\square$

### 2.4 Soundness and Completeness

**Lemma 2.2 (Soundness).** *If $\widehat{\phi}$ has a finite $(\le_1, \preceq_2)$-model $\mathfrak{B}$, then $\phi$ has a finite $(\le_1, \le_2, U_1, \dots, U_k)$-model $\mathfrak{A}(\mathfrak{B})$.*

*Proof.* Let $\mathfrak{B} = (B, \le_1^{\mathfrak{B}}, \preceq_2^{\mathfrak{B}}) \models \widehat{\phi}$. Define the structure $\mathfrak{A}(\mathfrak{B}) := (A, \le_1^{\mathfrak{A}}, \le_2^{\mathfrak{A}}, U_1^{\mathfrak{A}}, \dots, U_k^{\mathfrak{A}})$ by:
- $A := M^{\mathfrak{B}} = \{b \in B \mid \mathfrak{B} \models M_x[b]\}$, which is finite and **non-empty** because $\mathfrak{B} \models \exists x\, M_x(x)$;
- $\le_1^{\mathfrak{A}} := \le_1^{\mathfrak{B}} \cap (A \times A)$, which is a linear order on $A$ (restriction of a linear order);
- $\le_2^{\mathfrak{A}} := \preceq_2^{\mathfrak{B}} \cap (A \times A)$, which is reflexive, transitive, and total (restriction of a total preorder), and **antisymmetric** by Lemma 2.1(5) (if $a, a' \in A$ satisfy $a \preceq_2^{\mathfrak{B}} a'$ and $a' \preceq_2^{\mathfrak{B}} a$, then $a \sim_2^{\mathfrak{B}} a'$ and hence $a = a'$), so $\le_2^{\mathfrak{A}}$ is a **linear order** on $A$;
- $U_i^{\mathfrak{A}} := \{a \in A \mid \mathfrak{B} \models \theta_{i, x}[a]\}$ for each $i \in \{1, \dots, k\}$.

Note that $\theta_{i, y}$ is obtained from $\theta_{i, x}$ by exchanging $x$ and $y$, so for every $a \in A$ we also have $a \in U_i^{\mathfrak{A}} \iff \mathfrak{B} \models \theta_{i, y}[a]$, and similarly $a \in A \iff \mathfrak{B} \models M_y[a]$.

We prove by structural induction on subformulas $\psi$ of $\phi$ that for every variable assignment $\nu : \{x, y\} \to A$,
$$\mathfrak{A}(\mathfrak{B}), \nu \models \psi \iff \mathfrak{B}, \nu \models \mathrm{rel}(\psi).$$
- *Binary atoms* ($u = v$, $u \le_1 v$, $u \le_2 v$): immediate from $\nu(u), \nu(v) \in A$ and the definitions of $\le_1^{\mathfrak{A}}$ and $\le_2^{\mathfrak{A}}$.
- *Unary atoms* $U_i(v)$ ($v \in \{x, y\}$): since $\mathrm{fv}(\theta_{i, v}) = \{v\}$, the truth of $\theta_{i, v}(v)$ in $\mathfrak{B}$ under $\nu$ depends only on $\nu(v) \in A$, giving $\mathfrak{B}, \nu \models \theta_{i, v}(v) \iff \mathfrak{B} \models \theta_{i, v}[\nu(v)] \iff \nu(v) \in U_i^{\mathfrak{A}} \iff \mathfrak{A}(\mathfrak{B}), \nu \models U_i(v)$.
- *Boolean connectives* ($\neg, \wedge, \vee$): immediate from the induction hypothesis.
- *Existential quantifier* $\exists v\, \psi$ ($v \in \{x, y\}$):
  $$\begin{aligned}
  \mathfrak{A}(\mathfrak{B}), \nu \models \exists v\, \psi
  &\iff \exists a \in A:\; \mathfrak{A}(\mathfrak{B}), \nu[v \mapsto a] \models \psi \\
  &\iff \exists a \in A:\; \mathfrak{B}, \nu[v \mapsto a] \models \mathrm{rel}(\psi) \qquad (\text{by IH, since } \nu[v \mapsto a] : \{x, y\} \to A) \\
  &\iff \exists b \in B:\; \big(\mathfrak{B}, \nu[v \mapsto b] \models M_v(v) \;\wedge\; \mathfrak{B}, \nu[v \mapsto b] \models \mathrm{rel}(\psi)\big) \\
  &\iff \mathfrak{B}, \nu \models \exists v\; \big(M_v(v) \wedge \mathrm{rel}(\psi)\big),
  \end{aligned}$$
  using $\mathrm{fv}(M_v) = \{v\}$ and $b \in A \iff \mathfrak{B} \models M_v[b]$ in the third equivalence.
- *Universal quantifier* $\forall v\, \psi$: dual to $\exists v\, \psi$, since $\neg M_v(v) \vee \mathrm{rel}(\psi)$ is equivalent to $M_v(v) \to \mathrm{rel}(\psi)$.

Since $A \ne \emptyset$, pick any $\nu_0 : \{x, y\} \to A$. As $\mathfrak{B} \models \mathrm{rel}(\phi)$ and $\phi$ is a sentence, $\mathfrak{A}(\mathfrak{B}), \nu_0 \models \phi$, i.e., $\mathfrak{A}(\mathfrak{B}) \models \phi$. $\square$

**Lemma 2.3 (Completeness).** *If $\phi$ has a finite $(\le_1, \le_2, U_1, \dots, U_k)$-model $\mathfrak{A}$ with $|A| = N \ge 1$, then $\widehat{\phi}$ has a finite $(\le_1, \preceq_2)$-model $\widehat{\mathfrak{A}}$ of size $|\widehat{\mathfrak{A}}| \le (k + 1)(N + 1)$ whose $\preceq_2$-ranks are $\{1, \dots, N + 1\}$.*

*Proof.* Let $\mathfrak{A} = (A, \le_1^{\mathfrak{A}}, \le_2^{\mathfrak{A}}, U_1^{\mathfrak{A}}, \dots, U_k^{\mathfrak{A}}) \models \phi$ with $N = |A| \ge 1$. Let $r_1 : A \to \{1, \dots, N\}$ and $r_2 : A \to \{1, \dots, N\}$ be the unique order-isomorphisms onto $\{1, \dots, N\}$ for $\le_1^{\mathfrak{A}}$ and $\le_2^{\mathfrak{A}}$ respectively ($a \le_j^{\mathfrak{A}} a' \iff r_j(a) \le r_j(a')$ for $j \in \{1, 2\}$).

Define a finite point set $B \subseteq \mathbb{N}^2$ as the union of three sets:
1. **Main points:** $m(a) := \big(r_1(a),\; r_2(a)\big)$ for every $a \in A$.
2. **Ruler points:** $s_j := \big(j(N + 1),\; N + 1\big)$ for every $j \in \{1, \dots, k + 1\}$.
3. **Bit points:** $b_i(a) := \big(i(N + 1) + r_1(a),\; r_2(a)\big)$ for every $a \in A$ and $i \in \{1, \dots, k\}$ such that $a \in U_i^{\mathfrak{A}}$.

Equip $B$ with $(x, y) \le_1^{\widehat{\mathfrak{A}}} (x', y') \iff x \le x'$ and $(x, y) \preceq_2^{\widehat{\mathfrak{A}}} (x', y') \iff y \le y'$. We check all requirements:
- *Size and valid orders:* Clearly $|B| \le N + (k + 1) + kN = (k + 1)(N + 1)$, and the occurring $y$-coordinates are precisely $\{1, \dots, N + 1\}$ (since $r_2$ is onto $\{1, \dots, N\}$ and $k + 1 \ge 1$). For every $(x, y) \in B$, write Euclidean division $x = q(N + 1) + t$ with $0 \le t \le N$:
  - $q = 0, t \in \{1, \dots, N\}$ uniquely identifies the main point $m(r_1^{-1}(t))$;
  - $q \in \{1, \dots, k + 1\}, t = 0$ uniquely identifies the ruler point $s_q$;
  - $q \in \{1, \dots, k\}, t \in \{1, \dots, N\}$ uniquely identifies the bit point $b_q(r_1^{-1}(t))$ (present iff $r_1^{-1}(t) \in U_q^{\mathfrak{A}}$).
  Hence all points of $B$ have **strictly distinct** $x$-coordinates, so $\le_1^{\widehat{\mathfrak{A}}}$ is a linear order and $\preceq_2^{\widehat{\mathfrak{A}}}$ is a total preorder.
- *Ruler identification:* Every main and bit point has $y \in \{1, \dots, N\}$, whereas every ruler point has $y = N + 1$. Thus $E_{\max}(\widehat{\mathfrak{A}}) = \{s_1, \dots, s_{k+1}\}$ with $s_1 <_1^{\widehat{\mathfrak{A}}} \dots <_1^{\widehat{\mathfrak{A}}} s_{k+1}$ and $L = k + 1$.
- *Main-domain identification:* For each $y \in \{1, \dots, N\}$, let $a = r_2^{-1}(y)$. The $\sim_2^{\widehat{\mathfrak{A}}}$-class at height $y$ is $E_a := \{m(a)\} \cup \{b_i(a) \mid a \in U_i^{\mathfrak{A}}\}$. Since $m(a).x = r_1(a) \le N < N + 1 < i(N + 1) + r_1(a) = b_i(a).x$ for all $i \ge 1$, the unique $\le_1^{\widehat{\mathfrak{A}}}$-minimal element of $E_a$ is $m(a)$. By Lemma 2.1(5), $M^{\widehat{\mathfrak{A}}} = \{m(a) \mid a \in A\}$, which is non-empty (so $\widehat{\mathfrak{A}} \models \exists x\, M_x(x)$).
- *Isomorphism $m : \mathfrak{A} \xrightarrow{\sim} \mathfrak{A}(\widehat{\mathfrak{A}})$:* The bijection $a \mapsto m(a)$ from $A$ to $M^{\widehat{\mathfrak{A}}}$ satisfies $m(a) \le_1^{\widehat{\mathfrak{A}}} m(a') \iff r_1(a) \le r_1(a') \iff a \le_1^{\mathfrak{A}} a'$ and $m(a) \preceq_2^{\widehat{\mathfrak{A}}} m(a') \iff r_2(a) \le r_2(a') \iff a \le_2^{\mathfrak{A}} a'$. For each $a \in A$ and $i \in \{1, \dots, k\}$, since $i + 1 \le k + 1 = L$, Lemma 2.1(4) implies that an element $p = (x, y) \in E_a$ satisfies $\mathrm{slot}_{i, y}$ iff $i(N + 1) < x \le (i + 1)(N + 1)$. Within $E_a$:
  - $m(a)$ has $x = r_1(a) \le N < i(N + 1)$ (does not satisfy $\mathrm{slot}_{i, y}$);
  - $b_{i'}(a)$ for $i' \ne i$ has $x = i'(N + 1) + r_1(a) \notin (i(N + 1), (i + 1)(N + 1)]$ (does not satisfy $\mathrm{slot}_{i, y}$);
  - $b_i(a)$ has $x = i(N + 1) + r_1(a) \in (i(N + 1), (i + 1)(N + 1)]$ (satisfies $\mathrm{slot}_{i, y}$), and $b_i(a) \in E_a \iff a \in U_i^{\mathfrak{A}}$.
  Therefore $\widehat{\mathfrak{A}} \models \theta_{i, x}[m(a)] \iff a \in U_i^{\mathfrak{A}}$. Thus $m : \mathfrak{A} \xrightarrow{\sim} \mathfrak{A}(\widehat{\mathfrak{A}})$ is an isomorphism. Since $\mathfrak{A} \models \phi$, we get $\mathfrak{A}(\widehat{\mathfrak{A}}) \models \phi$, and by the equivalence established in the proof of Lemma 2.2, $\widehat{\mathfrak{A}} \models \mathrm{rel}(\phi)$. Together with $\widehat{\mathfrak{A}} \models \exists x\, M_x(x)$, this gives $\widehat{\mathfrak{A}} \models \widehat{\phi}$. $\square$

Lemmas 2.2 and 2.3 and the size/syntax verification in §2.2 complete the proof of **Theorem 1**.

### 2.5 Proposition 2.4: Linear-Size Variant for Variable Explicit Alphabet $|\Sigma| = k + 1$

When the explicit alphabet $\Sigma$ is part of the input (of linear size $|\Sigma| = k + 1 \le |\phi| + 1$), the ruler is unnecessary and the reduction has **strictly linear** formula blowup $O(|\phi|)$ and increases quantifier depth by at most $1$:

**Proposition 2.4.** *Given $\phi \in \mathrm{FO}^2(\le_1, \le_2)$ with unary predicates $U_1, \dots, U_k$, let $\Sigma := \{M, B_1, \dots, B_k\}$ be an explicit alphabet of size $k + 1$. Set $M_v(v) := M(v)$ and $\theta^{\mathrm{lin}}_{i, v}(v) := \exists w\; (v \sim_2 w \wedge B_i(w))$, and define*
$$\widehat{\phi}_{\mathrm{lin}} \;:=\; \exists x\, M(x) \;\wedge\; \forall x \forall y\; \big((M(x) \wedge M(y) \wedge x \sim_2 y) \to x = y\big) \;\wedge\; \mathrm{rel}^{\mathrm{lin}}(\phi).$$
*Then $|\widehat{\phi}_{\mathrm{lin}}| = O(|\phi|)$ and $\phi$ is finitely satisfiable over $\mathrm{FinOrd}(\le_1, \le_2)$ iff $\widehat{\phi}_{\mathrm{lin}}$ is finitely satisfiable over $\mathrm{FinOrd}(\Sigma, \le_1, \preceq_2)$.*

*Proof.* Soundness: in any finite $\Sigma$-data word $\mathfrak{B} \models \widehat{\phi}_{\mathrm{lin}}$, the first two conjuncts guarantee $A := M^{\mathfrak{B}} \ne \emptyset$ and $\preceq_2^{\mathfrak{B}} \upharpoonright A$ is antisymmetric (hence a linear order); defining $U_i^{\mathfrak{A}} := \{a \in A \mid \exists b \in B_i^{\mathfrak{B}},\; a \sim_2^{\mathfrak{B}} b\}$ gives $\mathfrak{A}(\mathfrak{B}) \models \phi$ by the identical structural induction as in Lemma 2.2. Completeness: from $\mathfrak{A} \models \phi$ with ranks $r_1, r_2 : A \to \{1, \dots, N\}$, place main points $((k+1)r_1(a), r_2(a))$ labeled $M$ and bit points $((k+1)r_1(a) + i, r_2(a))$ labeled $B_i$ for $a \in U_i^{\mathfrak{A}}$; all $x$-coordinates are distinct, every point carries a unique symbol in $\Sigma$, each $\sim_2$-class contains exactly one $M$-point, and $\mathfrak{A}(\widehat{\mathfrak{A}}) \cong \mathfrak{A}$. $\square$

---

## 3. Self-Contained Proof of $\mathrm{EXPSPACE}$-Hardness of Equality-Free $\mathrm{FO}^2(\le_1, \le_2)$

To keep this document 100% self-contained without relying on any external black-box step, we reproduce the $\mathrm{EXPSPACE}$-hardness of equality-free $\mathrm{FO}^2(\le_1, \le_2)$ with overlapping unary predicates — proved by Bednarczyk, Kojelis, and Szymański (`arXiv:2610.20937v2`, Theorem 5.1 & Appendix B), combining Kieroński (`Inf. Comput. 204(11)`, 2006, Thm. 5, with their head-at-cell-0 repair), Benaim et al. (`ACM TOCL 17(4)`, 2016, Thm. 3.8), Dietz (`STOC 1982`), and Chandra–Kozen–Stockmeyer (`JACM 28(1)`, 1981, Cor. 3.6: $\mathrm{AExpTime} = \mathrm{EXPSPACE}$).

### 3.1 Alternating Turing Machine Normal Form and $N$-Configuration Trees

By $\mathrm{AExpTime} = \mathrm{EXPSPACE}$ (Chandra–Kozen–Stockmeyer 1981), fix a single-tape alternating Turing machine (ATM) $M$ deciding an $\mathrm{EXPSPACE}$-complete language in time $2^{n^c}$ on inputs $u = u_0 \cdots u_{n-1}$ of length $n$, for some constant $c \ge 1$. Without loss of generality (at most constant-factor time overhead):
- The finite state set $Q$ is partitioned into existential states, universal states, accepting states, and a unique rejecting state $q_{\mathrm{rej}}$; the initial state is $q_0 \in Q$; the tape alphabet is $\Gamma$ with blank symbol $\sqcup \in \Gamma$.
- For every non-halting state $q \in Q$ and letter $a \in \Gamma$, there are exactly two transitions $t^1_{q, a}, t^2_{q, a}$, each of the form $t = (q', a', d)$ with $q' \in Q$, $a' \in \Gamma$, $d \in \{-1, +1\}$ (write $a'$, enter $q'$, shift head by $d$).
- The head never moves left of cell $0$.
- Fix a constant $r \ge 1$ (independent of $u$) such that, setting $N := n^c + r$, we have $n < 2^N$ and every computation path of $M$ on $u$ halts in strictly fewer than $2^N$ steps (so every configuration reached at depth $2^N - 1$ is halting, and the head stays within cells $\{0, \dots, 2^N - 1\}$).

**Definition 3.1 ($N$-configuration tree $\mathcal{A}_N$).** Let $\sigma_{\mathrm{enc}} := \{D_0, \dots, D_{N-1}, C_0, \dots, C_{N-1}, L, \downarrow^+\}$ with $\downarrow^+$ binary and all other symbols unary. The **$N$-configuration tree** $\mathcal{A}_N$ has finite domain
$$A_N \;:=\; \big\{w \cdot w' \;\big|\; w \in \{0, 1\}^*,\; |w| < 2^N,\; w' \in \{0, 1\}^N\big\},$$
where for a cell $ww'$ we call $|w| \in \{0, \dots, 2^N - 1\}$ its *depth* and the integer $\mathrm{val}(w') \in \{0, \dots, 2^N - 1\}$ (MSB at index $0$) its *position*. Interpret:
- $ww' \in D_i^{\mathcal{A}_N}$ iff bit $i$ (MSB first) of $|w|$ is $1$;
- $ww' \in C_i^{\mathcal{A}_N}$ iff bit $i$ (MSB first) of $\mathrm{val}(w')$ is $1$;
- $ww' \in L^{\mathcal{A}_N}$ iff $w$ is non-empty and ends with $0$;
- $vv' \downarrow^+_{\mathcal{A}_N} ww'$ iff either $v$ is a proper prefix of $w$, or $v = w$ and $v' <_{\mathrm{lex}} w'$.

Notice that $\downarrow^+_{\mathcal{A}_N}$ is the proper-ancestor relation of the rooted ordered tree $T_N$ on $A_N$ with root $0^N$, where each cell $ww'$ with $w' \ne 1^N$ has unique child $w \cdot \mathrm{succ}(w')$, and each last cell $w \cdot 1^N$ with $|w| < 2^N - 1$ has left child $w0 \cdot 0^N$ and right child $w1 \cdot 0^N$.

### 3.2 Equality-Free $\mathrm{FO}^2$-Encoding $\varphi_{\mathrm{tree}} \wedge \varphi_{M, u}$

Using MSB-first bit indices $0, \dots, N-1$, the following quantifier-free, equality-free formulas have size $O(N)$ or $O(N^2)$:
- For any fixed $\ell \in \{0, \dots, 2^N - 1\}$ with binary bits $\ell_0 \cdots \ell_{N-1}$:
  $$(D(v) = \ell) := \bigwedge_{i=0}^{N-1} \big(D_i(v)\text{ if }\ell_i=1\text{ else }\neg D_i(v)\big), \qquad (C(v) = \ell) \text{ analogously};$$
- $(C(v) \ge n) := (C(v) = n) \vee \bigvee_{i:\, n_i = 0} \Big(C_i(v) \wedge \bigwedge_{j < i} \big(C_j(v)\text{ if }n_j=1\text{ else }\neg C_j(v)\big)\Big)$;
- $(D(u) = D(v)) := \bigwedge_{i=0}^{N-1} (D_i(u) \leftrightarrow D_i(v))$, and $(C(u) = C(v))$ analogously;
- $(C(v) = C(u) + 1) := \bigvee_{i=0}^{N-1} \Big(\neg C_i(u) \wedge C_i(v) \wedge \bigwedge_{j > i} (C_j(u) \wedge \neg C_j(v)) \wedge \bigwedge_{j < i} (C_j(u) \leftrightarrow C_j(v))\Big)$, and $(D(v) = D(u) + 1)$ analogously.

Define the tree-existence sentence $\varphi_{\mathrm{tree}}$ over $\sigma_{\mathrm{enc}}$ as the conjunction of:
1. $\exists x\; \big(D(x) = 0 \wedge C(x) = 0 \wedge \neg L(x)\big)$,
2. $\forall x\; \big(\neg(C(x) = 2^N - 1) \to \exists y\; (x \downarrow^+ y \wedge D(y) = D(x) \wedge C(y) = C(x) + 1 \wedge (L(x) \leftrightarrow L(y)))\big)$,
3. $\forall x\; \big((C(x) = 2^N - 1 \wedge \neg(D(x) = 2^N - 1)) \to \bigwedge_{b \in \{0, 1\}} \exists y\; (x \downarrow^+ y \wedge D(y) = D(x) + 1 \wedge C(y) = 0 \wedge \mu_b(y))\big)$, where $\mu_0(y) := L(y)$ and $\mu_1(y) := \neg L(y)$.

Let $\sigma_{\mathrm{aux}} := \{H\} \cup \{A_a \mid a \in \Gamma\} \cup \{Q_q \mid q \in Q\}$ be unary predicates for head, tape letters, and states. Define the navigation macros:
$$\mathrm{Next}(u, v) \;:=\; u \downarrow^+ v \wedge D(u) = D(v) \wedge C(v) = C(u) + 1, \qquad \mathrm{Down}(u, v) \;:=\; u \downarrow^+ v \wedge D(v) = D(u) + 1 \wedge C(v) = C(u).$$
Define $\Phi_1$–$\Phi_8$ as:
- $\Phi_1 := \forall x\; \bigvee_{a \in \Gamma} \big(A_a(x) \wedge \bigwedge_{b \ne a} \neg A_b(x)\big)$ (unique tape letter per cell);
- $\Phi_2 := \forall x \forall y\; \big((x \downarrow^+ y \wedge D(x) = D(y)) \to \neg(H(x) \wedge H(y))\big)$ (at most one head per configuration);
- $\Phi_3 := \forall x\; \big((H(x) \leftrightarrow \bigvee_{q \in Q} Q_q(x)) \wedge \bigwedge_{q \ne q'} \neg(Q_q(x) \wedge Q_{q'}(x))\big)$ (head cells carry a unique state; non-head cells carry none);
- $\Phi_4 := \forall x\; \big((D(x) = 0 \wedge C(x) = 0) \to (H(x) \wedge Q_{q_0}(x))\big)$ (initial head and state);
- $\Phi_5 := \bigwedge_{i=0}^{n-1} \forall x\; \big((D(x) = 0 \wedge C(x) = i) \to A_{u_i}(x)\big)$ (initial input letters);
- $\Phi_6 := \forall x\; \big((D(x) = 0 \wedge C(x) \ge n) \to A_\sqcup(x)\big)$ (initial blanks);
- $\Phi_7 := \forall x \forall y\; \big((\mathrm{Down}(x, y) \wedge \neg H(x)) \to \bigwedge_{a \in \Gamma} (A_a(x) \leftrightarrow A_a(y))\big)$ (tape inertia away from the head);
- $\Phi_8 := \forall x\; \neg Q_{q_{\mathrm{rej}}}(x)$ (no rejecting state).

For each transition $t = (q', a', d)$, define the head-update formula $\psi_t(y)$ (which handles cell $0$ uniformly, repairing Kieroński's original cell-$0$ gap):
$$\psi_{(q', a', +1)}(y) \;:=\; A_{a'}(y) \wedge \neg(C(y) = 2^N - 1) \wedge \forall x\; \big(\mathrm{Next}(y, x) \to (H(x) \wedge Q_{q'}(x))\big),$$
$$\psi_{(q', a', -1)}(y) \;:=\; A_{a'}(y) \wedge \neg(C(y) = 0) \wedge \forall x\; \big(\mathrm{Next}(x, y) \to (H(x) \wedge Q_{q'}(x))\big).$$
For every existential state $q$ and $a \in \Gamma$ (with $t^i := t^i_{q, a}$):
$$\Phi^\exists_{q, a} \;:=\; \forall x \forall y\; \big((A_a(x) \wedge Q_q(x) \wedge H(x) \wedge \mathrm{Down}(x, y) \wedge L(y)) \to (\psi_{t^1}(y) \vee \psi_{t^2}(y))\big).$$
For every universal state $q$ and $a \in \Gamma$:
$$\Phi^\forall_{q, a} \;:=\; \forall x \forall y\; \big((A_a(x) \wedge Q_q(x) \wedge H(x) \wedge \mathrm{Down}(x, y)) \to ((L(y) \to \psi_{t^1}(y)) \wedge (\neg L(y) \to \psi_{t^2}(y)))\big).$$
Set $\varphi_{M, u} := \bigwedge_{i=1}^8 \Phi_i \wedge \bigwedge_{q \text{ exist.}, a} \Phi^\exists_{q, a} \wedge \bigwedge_{q \text{ univ.}, a} \Phi^\forall_{q, a}$.

**Syntactic inspection of $\varphi_{M, u}$:** In negation normal form, $\varphi_{M, u}$ is **universal** (no $\exists$ quantifier), **equality-free** (no $=$ atom), and contains $\downarrow^+$ **only negatively** (every occurrence of $\downarrow^+$ lies inside the antecedent of an implication inside a positive context: $\Phi_2$, $\mathrm{Down}$ in $\Phi_7, \Phi^\exists_{q,a}, \Phi^\forall_{q,a}$, and $\mathrm{Next}$ inside the positive $\psi_t(y)$). The total size of $\varphi_{\mathrm{tree}} \wedge \varphi_{M, u}$ is $O(N^2 + |Q||\Gamma|N^2) = \mathrm{poly}(n)$, with $k = 2N + 2 + |\Gamma| + |Q| = O(N)$ unary predicates.

### 3.3 Correctness and Definability by Two Linear Orders

**Lemma 3.2 (Run encoding over $\mathcal{A}_N$).** *$M$ accepts $u$ iff some $\sigma_{\mathrm{aux}}$-expansion of $\mathcal{A}_N$ satisfies $\varphi_{M, u}$.*

*Proof.*
- $(\Rightarrow)$ Suppose $M$ accepts $u$. Assign top-down to each prefix $w \in \{0, 1\}^{<2^N}$ either an accepting configuration $c_w$ reachable from the initial configuration in $|w|$ steps, or `junk` paired with a tape word: assign the initial configuration to $\varepsilon$; if $c_w$ is non-halting (so $|w| < 2^N - 1$) and universal, assign its two accepting successors $t^1(c_w), t^2(c_w)$ to $w0, w1$; if $c_w$ is non-halting and existential, assign one accepting successor $t(c_w)$ to $w0$ and declare $w1$ and its descendants `junk` copying $c_w$'s tape; if $c_w$ is accepting (or `junk`), declare all descendants `junk` copying the parent's tape. Expand $\mathcal{A}_N$ so each $w$ carries its tape letters in $A_a$, and carries $H$ and $Q_q$ solely at the head cell of $c_w$ (never in `junk`). Every clause $\Phi_1$–$\Phi_8, \Phi^\exists, \Phi^\forall$ holds directly (head stays in $[0, 2^N - 1]$, so the target cell of every transition exists).
- $(\Leftarrow)$ Suppose an expansion $\mathcal{A}'$ of $\mathcal{A}_N$ satisfies $\varphi_{M, u}$. Call a prefix $w$ *encoding* configuration $c$ if its $2^N$ cells carry the exact tape letters of $c$ and only its head cell carries $H$ (with $c$'s state). By $\Phi_1$–$\Phi_6$, the root $\varepsilon$ encodes the initial configuration of $M$ on $u$. If $w$ encodes a non-halting configuration $c$ (so $|w| < 2^N - 1$) with head at position $p$ reading $a$ in state $q$, then for $x = w \cdot \mathrm{bin}(p)$ and $y_b = wb \cdot \mathrm{bin}(p)$ ($b \in \{0, 1\}$), we have $\mathrm{Down}(x, y_b)$ with $y_0 \in L$ and $y_1 \notin L$. Whenever $\mathcal{A}' \models \psi_t(y_b)$ for $t = (q', a', d)$, cell $y_b$ carries $a'$, position $p + d$ lies in $[0, 2^N - 1]$ (by the boundary conjunct of $\psi_t$) and therefore exists as a cell of $wb$ linked by $\mathrm{Next}$, so it receives $H$ and $Q_{q'}$; by $\Phi_1$–$\Phi_3$ no other cell of $wb$ has $H$ or another letter/state, and by $\Phi_7$ all cells $p' \ne p$ copy $c$'s letters. Thus $wb$ encodes $t(c)$. Define the reachable set $R$ from $\varepsilon$ by descending to both $w0, w1$ from universal configurations and to $w0$ from existential ones. Every $w \in R$ encodes a configuration $c_w$ reached in $|w|$ steps (hence halting when $|w| = 2^N - 1$). By reverse induction on $|w|$ from $2^N - 1$ down to $0$, every $c_w$ ($w \in R$) is accepting (halting ones cannot be $q_{\mathrm{rej}}$ by $\Phi_8$; non-halting universal/existential ones inherit acceptance from their children in $R$). At $w = \varepsilon$, $M$ accepts $u$. $\square$

**Lemma 3.3 (Pullback from arbitrary transitive models).** *$\varphi_{\mathrm{tree}} \wedge \varphi_{M, u}$ has a finite model in which $\downarrow^+$ is transitive iff $M$ accepts $u$.*

*Proof.* $(\Leftarrow)$ If $M$ accepts $u$, the expansion $\mathcal{A}'$ of $\mathcal{A}_N$ from Lemma 3.2 is finite, interprets $\downarrow^+$ transitively, and satisfies $\varphi_{\mathrm{tree}} \wedge \varphi_{M, u}$.
$(\Rightarrow)$ Let $\mathfrak{B}'$ be a finite model of $\varphi_{\mathrm{tree}} \wedge \varphi_{M, u}$ in which $\downarrow^+_{\mathfrak{B}'}$ is transitive. Define $h : A_N \to B'$ recursively by increasing depth $|w|$ and within each $w$ by increasing position $\mathrm{val}(w')$, preserving and reflecting all unary predicates of $\sigma_{\mathrm{enc}}$: choose $h(0^N)$ witnessing the first conjunct of $\varphi_{\mathrm{tree}}$; for $w' \ne 1^N$, choose $h(w \cdot \mathrm{succ}(w'))$ witnessing the second conjunct for $h(ww')$; for $|w| < 2^N - 1$ and $b \in \{0, 1\}$, choose $h(wb \cdot 0^N)$ witnessing the third conjunct for $h(w \cdot 1^N)$ and $b$. Since $\downarrow^+_{\mathcal{A}_N}$ is the transitive closure of these parent-child tree edges and $\downarrow^+_{\mathfrak{B}'}$ is transitive, $u \downarrow^+_{\mathcal{A}_N} v \implies h(u) \downarrow^+_{\mathfrak{B}'} h(v)$. Expand $\mathcal{A}_N$ to $\mathcal{A}'$ by setting $P^{\mathcal{A}'} := h^{-1}(P^{\mathfrak{B}'})$ for every $P \in \sigma_{\mathrm{aux}}$. Then $h$ preserves and reflects every unary literal over $\sigma_{\mathrm{enc}} \cup \sigma_{\mathrm{aux}}$, and reflects every negative literal $\neg(t \downarrow^+ t')$. By straightforward structural induction on NNF subformulas of the universal, equality-free, $\downarrow^+$-negative sentence $\varphi_{M, u}$, $\mathfrak{B}' \models \varphi_{M, u}$ implies $\mathcal{A}' \models \varphi_{M, u}$. Hence $M$ accepts $u$ by Lemma 3.2. $\square$

**Lemma 3.4 (Pre-order / post-order definability, Dietz 1982 / BKS 2026).** *Over any structure with two linear orders $\le_1, \le_2$, the equality-free formula $x \downarrow^+_{\mathrm{ord}} y := (x <_1 y) \wedge (y <_2 x)$ (where $u <_j v := u \le_j v \wedge \neg(v \le_j u)$) defines a transitive relation. Moreover, $A_N$ admits linear orders $\le_1, \le_2$ such that $a \downarrow^+_{\mathcal{A}_N} b \iff (a <_1 b \wedge b <_2 a)$.*

*Proof.* Transitivity is immediate: $a <_1 b <_1 c$ and $c <_2 b <_2 a$ imply $a <_1 c$ and $c <_2 a$. On the rooted ordered tree $T_N$ inducing $\downarrow^+_{\mathcal{A}_N}$, let $\le_1$ be the pre-order traversal and $\le_2$ be the post-order traversal (both visiting left child $w0\cdot 0^N$ before right child $w1\cdot 0^N$). If $a$ is a proper ancestor of $b$ in $T_N$, then pre-order visits $a$ before $b$ ($a <_1 b$) and post-order finishes $b$ before $a$ ($b <_2 a$). If $a, b$ are incomparable in $T_N$, their lowest common ancestor visits one child's subtree completely before the other's in both traversals, so $\le_1$ and $\le_2$ order $a$ and $b$ identically. Hence $a <_1 b \wedge b <_2 a$ holds iff $a \downarrow^+_{\mathcal{A}_N} b$. $\square$

**Proposition 3.5 (`EXPSPACE`-hardness of equality-free $\mathrm{FO}^2(\le_1, \le_2)$).** *Given $u$, let $\psi_u$ be obtained from $\varphi_{\mathrm{tree}} \wedge \varphi_{M, u}$ by replacing every atom $t \downarrow^+ t'$ with $t <_1 t' \wedge t' <_2 t$. Then $\psi_u$ is a polynomial-time computable, equality-free $\mathrm{FO}^2(\le_1, \le_2)$-sentence (with $O(N)$ overlapping unary predicates) that has a finite ordered model iff $M$ accepts $u$.*

*Proof.* Immediate from Lemmas 3.3 and 3.4: if $M$ accepts $u$, equipping $\mathcal{A}'$ with the pre-order and post-order of Lemma 3.4 gives a finite model of $\psi_u$; conversely, interpreting $\downarrow^+$ as $x <_1 y \wedge y <_2 x$ in any finite model of $\psi_u$ gives a finite transitive model of $\varphi_{\mathrm{tree}} \wedge \varphi_{M, u}$, so $M$ accepts $u$. $\square$

---

## 4. Proof of Theorem 2 (Main Result)

*Proof of Theorem 2.*
- **Upper bound:** Finite satisfiability of $\mathrm{FO}^2(\Sigma, \le_1, [\preceq_2, S_2])$ (and hence its $S_2$-free fragment $\mathrm{FO}^2(\Sigma, \le_1, \preceq_2)$) is in $\mathrm{EXPSPACE}$ by Schwentick and Zeume (`LMCS 2012`, Corollary 3.2, p. 6; Theorem 3.9, p. 18).
- **Lower bound:** Given an input $u$ to the $\mathrm{EXPSPACE}$-complete ATM $M$ of §3.1, compute in polynomial time the equality-free $\mathrm{FO}^2(\le_1, \le_2)$-sentence $\psi_u$ of Proposition 3.5, and apply Theorem 1 to obtain in polynomial time the pure equality-free $\mathrm{FO}^2(\le_1, \preceq_2)$-sentence $\widehat{\psi}_u$ (size $O(N^3) = \mathrm{poly}(n)$, **zero unary predicates**, **no equality**, **no $S_2$**). Let $\Sigma$ be **any** non-empty finite alphabet (even fixed $|\Sigma| = 1$).
  - If $M$ accepts $u$, then $\psi_u$ has a finite $(\le_1, \le_2)$-model $\mathfrak{A}$ (Proposition 3.5), so $\widehat{\psi}_u$ has a finite $(\le_1, \preceq_2)$-model $\widehat{\mathfrak{A}}$ with consecutive $\preceq_2$-ranks $\{1, \dots, |A| + 1\}$ (Theorem 1 / Lemma 2.3). Listing the elements of $\widehat{\mathfrak{A}}$ in strictly increasing $<_1$-order with their $\preceq_2$-ranks $y_1, \dots, y_m \in \{1, \dots, |A| + 1\}$ and fixing any letter $\sigma_0 \in \Sigma$ yields the finite data word
    $$w \;=\; (\sigma_0, y_1)(\sigma_0, y_2) \cdots (\sigma_0, y_m) \;\in\; (\Sigma \times \mathbb{N})^+.$$
    Because $\widehat{\psi}_u$ uses neither $S_2$ nor any symbol from $\Sigma$, $w$ satisfies $\widehat{\psi}_u$ in both $\mathrm{FinOrd}(\Sigma, \le_1, \preceq_2)$ and $\mathrm{FinOrd}(\Sigma, \le_1, [\preceq_2, S_2])$ (under either convention for $S_2$, since the data values $\{1, \dots, |A|+1\}$ are gap-free!). Moreover, $w$ trivially also satisfies $\widehat{\psi}_u \wedge \forall x\, \sigma_0(x)$ if a convention requires explicit mention of a letter from $\Sigma$.
  - Conversely, if any finite data word $w \in (\Sigma \times \mathbb{N})^+$ satisfies $\widehat{\psi}_u$ (or $\widehat{\psi}_u \wedge \forall x\, \sigma_0(x)$), its $(\le_1, \preceq_2)$-reduct is a finite ordered model of $\widehat{\psi}_u$, so by Theorem 1 (Lemma 2.2) $\psi_u$ has a finite $(\le_1, \le_2)$-model, and hence $M$ accepts $u$ by Proposition 3.5.

Thus finite satisfiability of $\mathrm{FO}^2(\Sigma, \le_1, \preceq_2)$ and $\mathrm{FO}^2(\Sigma, \le_1, [\preceq_2, S_2])$ is $\mathrm{EXPSPACE}$-complete for every non-empty finite alphabet $\Sigma$, closing the open gap of Schwentick & Zeume (`LMCS 2012`, §5, p. 26) and Bednarczyk, Kojelis & Szymański (`arXiv:2610.20937v2`, §7, p. 18). $\square$

---

## 5. Mechanical Verification Summary

The standalone exact-arithmetic Python script `notes/attack-2-verify.py` (zero floats, zero `/` true-divisions, passing `.venv/bin/python -B -W error -u`) mechanically constructs and evaluates the actual $\mathrm{FO}^2$ syntax trees and semantics:
1. **Exact AST size identities:** Mechanically verifies $|\mathrm{top}_v| = 6$, $|M_v| = 18$, $|\mathrm{ge}_{r, v}| = 10r + 1$, $|\mathrm{after}_{r, v}| = 10r + 4$, $|\mathrm{slot}_{i, v}| = 20i + 20$, $|\theta_{i, v}| = 20i + 25$, and $|\widehat{\phi}| \le (20k + 25)|\phi| + 20$.
2. **Completeness & Exhaustive Soundness (both Theorem 1 and Proposition 2.4):** Across 5 diverse $\mathrm{FO}^2(\le_1, \le_2)$ sentences (including $k = 0$, deep variable shadowing comparing $U_1(x) \leftrightarrow U_2(y)$, quantifier-depth-3 alternation, singleton models $N = 1$, and an unsatisfiable formula):
   - Verified 300 completeness instances ($\mathfrak{A} \models \phi \iff \widehat{\mathfrak{A}} \models \widehat{\phi}$ and $\mathfrak{A}(\widehat{\mathfrak{A}}) \cong \mathfrak{A}$).
   - Verified **exhaustive soundness** over **all $633 = 1 + 3 + 13 + 75 + 541$ total preorders** on $n \in \{1, 2, 3, 4, 5\}$ ($3{,}165$ checks), confirming exact equivalence $\mathfrak{B} \models \widehat{\phi} \iff (M^{\mathfrak{B}} \ne \emptyset \text{ and } \mathfrak{A}(\mathfrak{B}) \models \phi)$, plus $525$ pseudo-random soundness checks on $n \in \{6, \dots, 12\}$.
3. **End-to-End ATM $\to \mathrm{FO}^2(\le_1, \le_2) \to$ Pure Equality-Free $\mathrm{FO}^2(\le_1, \preceq_2)$ ($|\Sigma| = 1$):**
   - For $N = 1$ (universal branching ATM starting on cell $0$): compiles the exact pure equality-free zero-unary-predicate sentence $\widehat{\psi}_u$ ($|\widehat{\psi}_u| = 18{,}122$), verifies $\widehat{\mathfrak{A}} \models \widehat{\psi}_{u_{\mathrm{acc}}}$ ($|\widehat{\mathfrak{A}}| = 38$), verifies rejection of 3 adversarial model corruptions (dropping the ruler, deleting a root tape bit-point, injecting $Q_{q_{\mathrm{rej}}}$), and exhaustively verifies unsatisfiability of the rejecting input over all $256$ child head/state assignments of the 6-cell configuration tree.
   - For $N = 2$ (existential + universal branching ATM with $+1$ and $-1$ head moves, 60-cell configuration tree, 14 overlapping unary predicates): verifies Dietz pre-order/post-order equivalence on all $60^2 = 3{,}600$ pairs, verifies $\mathcal{A}' \models \psi_{u_{\mathrm{acc}}}$, verifies exact recovery of all 14 overlapping predicates from the pure $(\le_1, \preceq_2)$ model ($|\widehat{\mathfrak{A}}| = 321$, zero unary predicates), and evaluates the linear explicit-alphabet sentence ($|\Sigma| = 15$) directly on both accepting and rejecting instances.
