# Disproof of the HCF Minimal-Founded Complexity Conjecture (`arXiv:cs/0312028`)

## Result

We **disprove** the conjecture of Furfaro, Greco, and Greco (*Theory and Practice of Logic Programming* 4(1–2):75–93, January 2004; `arXiv:cs/0312028v1`, `Tplp02.tex:L1211–1231`), which posits that for head-cycle-free (HCF) disjunctive logic programs without constraints forcing multiple head atoms from a disjunctive rule—explicitly formalized in `L1225–1229` as HCF programs having no recursive atom depending on itself through an odd number of negations after rewriting every denial `<- B(X)` as `p(X) <- B(X), not p(X)`—minimal founded semantics drops to the first level of the polynomial hierarchy (NP-complete brave reasoning, coNP-complete cautious reasoning, and polynomial-time model checking).

Specifically, we exhibit a **single fixed** 20-rule disjunctive Datalog program $P_{\mathrm{fixed}}$ that is:
- **constant-free** (zero constants in $P_{\mathrm{fixed}}$),
- **denial-free** (every rule has a nonempty head, so constraint rewriting adds zero rules),
- **strictly range-restricted / safe** (every variable in a head or negative body literal occurs in a positive EDB body literal),
- **strictly 2-stratum locally stratified** (in the exact sense of `Tplp02.tex:L480–494`, with stratum $0$ for EDB and $\{x_t, x_f, t_1, t_2, g, z_t, z_f\}$ and stratum $1$ for $\{p, u, v\}$—hence **zero negative cycles of any parity**, odd or even, and zero recursive atoms depending on themselves through any negation), and
- **strictly head-cycle-free (HCF)** even in the **full** (positive + negative) dependency graph over any domain $U$.

Yet in **data complexity** (hence also combined complexity for the grounding $P_D = P_{\mathrm{fixed}} \cup D$):
1. **Brave reasoning** $\mathrm{EPOSS}_{\mathcal{MF}}(\langle P_{\mathrm{fixed}}, g\rangle)$ (with positive 0-ary atom $g$) is **$\Sigma_2^P$-complete** (matching Theorem `theorem-possibility-power` for unrestricted programs; not in $\mathrm{NP}$ unless $\mathrm{NP} = \Sigma_2^P$).
2. **Cautious reasoning** $\mathrm{ECERT}_{\mathcal{MF}}(\langle P_{\mathrm{fixed}}, \neg g\rangle)$ (with ground literal $\neg g$, matching `Definition def-query`, `L888`, and `L1163, L1192`) is **$\Pi_2^P$-complete** (not in $\mathrm{coNP}$ unless $\mathrm{coNP} = \Pi_2^P$).
3. **Model checking** ("given $D$ and $M$, is $M \in \mathcal{MF}(P_D)$?") is **$\mathrm{coNP}$-complete** (not in $\mathrm{P}$ unless $\mathrm{P} = \mathrm{coNP}$).

Moreover, when $\exists X \forall Y\,\Phi(X,Y)$ holds, every witness model $M(X) \in \mathcal{MF}(P_D)$ is **not** a disjunctive stable model ($M(X) \notin \mathcal{SM}(P_D)$), showing that $\mathcal{SM}(P_D) \subsetneq \mathcal{MF}(P_D)$ even for 2-stratum locally stratified, denial-free, HCF disjunctive programs.

> **Remark on the non-forcing phrasing & `SM` vs `MF`:**
> - Under the explicit syntactic class in `L1225–1229`, $P_D$ contains zero denials and zero negative cycles of any parity, so it lies strictly inside the conjectured class.
> - Furthermore, no rule in $P_D$ forces both $t_1$ and $t_2$ to be selected from $t_1 \vee t_2 \leftarrow$ in every minimal founded model: there is always a minimal founded model containing $t_1$ and not $t_2$ (selecting $p$ instead), and whenever $\Psi(X,Y)$ is satisfiable for some $(X,Y)$, there is a minimal founded model containing $t_2$ and not $t_1$. Thus semantic minimality interactions alone—without denials, odd loops, head cycles, or unconditional multi-head forcing—raise complexity to the second level of $\mathrm{PH}$.
> - *(Note on model existence / computing one model:)* Because $P_D$ is stratified and HCF, $\mathcal{SM}(P_D) \neq \emptyset$ and $\mathcal{SM}(P_D) \subseteq \mathcal{MF}(P_D)$, so computing *some* model in $\mathcal{MF}(P_D)$ remains in $\mathrm{P}$ for stratified HCF programs; the refutation applies to brave reasoning, cautious reasoning, and model checking.
> - *(Note on positive-atom cautious queries:)* As a byproduct, we record a 3-line lemma showing that for **every** disjunctive program $P$ and every **positive** ground atom $a$, $\exists M \in \mathcal{MF}(P)$ with $a \notin M$ iff there exists a *founded* model $M$ of $P$ with $a \notin M$ (so positive-atom cautious queries are always in $\mathrm{coNP}$, explaining why `Theorem theorem-certainty-power` at `L1115–1166` uses the negative literal $\neg g$ at `L1163`).

---

## Construction: $P_{\mathrm{fixed}}$

**EDB predicates (10, none in any rule head):**
- `xvar/1`, `yvar/1`,
- `c_{s1 s2 s3}/4` for each sign triple $(s_1, s_2, s_3) \in \{t, f\}^3$ (8 predicates).

**IDB predicates (10):**
- Stratum $0$: `x_t/1`, `x_f/1`, `t1/0`, `t2/0`, `g/0`, `z_t/1`, `z_f/1`.
- Stratum $1$: `p/0`, `u/1`, `v/1`.

**Rules (20 total; all nonempty heads, zero constants, strictly range-restricted):**
$$\begin{array}{rll}
(1) & x_t(V) \vee x_f(V) \leftarrow \mathrm{xvar}(V) & \\
(2) & t_1 \vee t_2 \leftarrow & \\
(3) & p \leftarrow \neg t_2 & \\
(4) & g \leftarrow t_1,\, t_2 & \\
(5) & z_t(V) \leftarrow x_t(V) & \\
(6) & z_f(V) \leftarrow x_f(V) & \\
(7) & t_1 \leftarrow z_t(V),\, x_f(V) & \\
(8) & t_1 \leftarrow z_f(V),\, x_t(V) & \\
(9) & z_t(V) \leftarrow t_1,\, \mathrm{yvar}(V) & \\
(10) & z_f(V) \leftarrow t_1,\, \mathrm{yvar}(V) & \\
(11) & t_1 \leftarrow z_t(V),\, z_f(V) & \\
(12) & u(V) \leftarrow \mathrm{yvar}(V),\, \neg z_t(V),\, \neg z_f(V) & \\
(13\text{--}20) & v(C) \leftarrow c_{s_1 s_2 s_3}(C, V_1, V_2, V_3),\, \neg t_1,\, \neg z_{s_1}(V_1),\, \neg z_{s_2}(V_2),\, \neg z_{s_3}(V_3) & (s_1,s_2,s_3 \in \{t,f\}^3).
\end{array}$$

### Input Reduction from `QSAT_2`

A $\Sigma_2^P$-complete instance of 3-DNF $\mathrm{QSAT}_2$ has the form $\exists X\,\forall Y\,\Phi(X, Y)$, where $X$ and $Y$ are disjoint finite variable sets and $\Psi(X,Y) := \neg\Phi(X,Y) = \bigwedge_{c \in \mathcal{C}} \ell_{c,1} \vee \ell_{c,2} \vee \ell_{c,3}$ is a 3-CNF over $X \cup Y$ (with distinct clause identifiers $c \in \mathcal{C}$). Encode it as the polynomial-size EDB database $D$:
- $\mathrm{xvar}(x) \in D$ for all $x \in X$;
- $\mathrm{yvar}(y) \in D$ for all $y \in Y$;
- $c_{s_1 s_2 s_3}(c, v_1, v_2, v_3) \in D$ for each clause $c = (\ell_{c,1} \vee \ell_{c,2} \vee \ell_{c,3}) \in \mathcal{C}$, where $s_i = t$ if $\ell_{c,i} = v_i$ and $s_i = f$ if $\ell_{c,i} = \neg v_i$.

(Note: $P_D = P_{\mathrm{fixed}} \cup D$ has active Herbrand universe $U_{P_D} = X \cup Y \cup \mathcal{C}$, or $\{a_0\}$ if empty, and polynomial grounding size $O(|U_{P_D}|^4)$.)

---

## Proof

### Step 1: $P_D$ satisfies every syntactic restriction

1. **No denials / no constraints:** Every rule (1)–(20) has $|\mathrm{Head}(r)| \ge 1$. Rewriting denials $\leftarrow B$ as $q \leftarrow B, \neg q$ adds zero rules.
2. **Strict 2-stratum local stratification (hence zero negative cycles):** Define $\mathrm{stratum}(a) = 1$ for every ground atom with predicate in $\{p, u, v\}$, and $\mathrm{stratum}(a) = 0$ for all other ground atoms (EDB and $\{x_t, x_f, t_1, t_2, g, z_t, z_f\}$).
   - Rules (1), (2), (4)–(11) have all head and positive body atoms at stratum $0$ and no negative body literals.
   - Rules (3), (12), (13)–(20) have head at stratum $1$, positive body atoms (if any) at stratum $0 \le 1$, and negative body atoms at stratum $0 < 1$.
   Thus `Tplp02.tex:L480–494` holds strictly. Since every negative edge goes from stratum $0$ to stratum $1$ and stratum $1$ has out-degree $0$, **no** atom depends on itself through any negative edge (odd or even).
3. **Strict HCF (even in the full positive + negative dependency graph):** The only disjunctive rules in $\mathrm{ground}(P_D)$ are:
   - instances $x_t(a) \vee x_f(a) \leftarrow \mathrm{xvar}(a)$ of (1): the atoms $x_t(a), x_f(a)$ appear in the head of no other rule, and $\mathrm{xvar}(a)$ is an EDB predicate (in-degree $0$). Hence neither $x_t(a)$ nor $x_f(a)$ lies on any directed cycle.
   - rule (2) $t_1 \vee t_2 \leftarrow$: the atom $t_2$ appears in the head of no other rule, and rule (2) has empty body. Hence $t_2$ has in-degree $0$ and lies on no directed cycle.
   Therefore no directed cycle in the full dependency graph (and in particular no positive cycle) contains two distinct atoms from the head of any rule in $\mathrm{ground}(P_D)$.

### Step 2: Characterization of models $M \in \mathcal{MF}(P_D)$ with $g \in M$

For each truth assignment $\alpha : X \to \{t, f\}$, define the interpretation
$$M(\alpha) := D \cup \{t_1, t_2, g\} \cup \{x_{\alpha(x)}(x),\, z_{\alpha(x)}(x) : x \in X\} \cup \{z_t(y),\, z_f(y) : y \in Y\}.$$

**Claim 2.1 ($M(\alpha)$ is always a founded model of $P_D$).**
- *Model:* $M(\alpha)$ contains all EDB facts $D$. Rule (1) holds for each $x \in X$ via $x_{\alpha(x)}(x)$. Rule (2) holds via $t_1, t_2$. Rule (3) has false body ($t_2 \in M(\alpha)$). Rule (4) holds via $g$. Rules (5)–(6) hold for $x \in X$ via $z_{\alpha(x)}(x)$ (and have false bodies for $a \notin X$ or opposite polarity). Rules (7), (8), (11) hold via head $t_1 \in M(\alpha)$. Rules (9)–(10) hold for $y \in Y$ via $z_t(y), z_f(y)$ (and have false body for $a \notin Y$). Rule (12) has false body for $y \in Y$ ($z_t(y), z_f(y) \in M(\alpha)$) and for $a \notin Y$ ($\mathrm{yvar}(a) \notin D$). Rules (13)–(20) have false body ($t_1 \in M(\alpha)$).
- *Founded:* In the positive reduct $P_D / M(\alpha)$:
  - $D \subseteq S^1$ (EDB facts).
  - Rule (1) puts $x_t(x), x_f(x) \in S^1$ for all $x \in X$.
  - Rule (2) puts $t_1, t_2 \in S^1$.
  - Rules (4), (5)–(6), (9)–(10) then put $g$, $z_t(x), z_f(x)$ (for $x \in X$), and $z_t(y), z_f(y)$ (for $y \in Y$) into $S^2$.
  Hence $M(\alpha) \subseteq S_{P_D / M(\alpha)}^\omega(\emptyset)$.

**Claim 2.2 (Every $M \in \mathcal{MF}(P_D)$ with $g \in M$ equals $M(\alpha)$ for a unique $\alpha : X \to \{t,f\}$).**
Let $M \in \mathcal{MF}(P_D)$ with $g \in M$.
1. $D \subseteq M$ since EDB facts have empty bodies.
2. $g$ appears in the head only of rule (4) ($g \leftarrow t_1, t_2$) and in no rule body. If $t_1 \notin M$ or $t_2 \notin M$, then $M \setminus \{g\}$ is a strictly smaller model of $P_D$, contradicting minimality. Hence $t_1, t_2 \in M$.
3. Since $t_2 \in M$, rule (3) is deleted in $P_D / M$, so $p \notin S_{P_D / M}^\omega(\emptyset)$; by foundedness, $p \notin M$.
4. Since $t_1 \in M$, rules (9)–(10) force $z_t(y), z_f(y) \in M$ for every $y \in Y$. Consequently every ground instance of rule (12) either has $\mathrm{yvar}(a) \notin D$ or has $z_t(a), z_f(a) \in M$ (so it is deleted in $P_D / M$). Hence $u(a) \notin S_{P_D / M}^\omega(\emptyset)$, so $u(a) \notin M$ for all $a \in U_{P_D}$.
5. Since $t_1 \in M$, every ground instance of rules (13)–(20) is deleted in $P_D / M$, so $v(c) \notin M$ for all $c \in U_{P_D}$.
6. For any $a \notin X$, rule (1) has $\mathrm{xvar}(a) \notin D$, so $x_t(a), x_f(a) \notin S_{P_D / M}^\omega(\emptyset)$, hence $x_t(a), x_f(a) \notin M$.
7. For each $x \in X$, rule (1) forces at least one of $x_t(x), x_f(x) \in M$. Suppose both are in $M$. Then rules (5)–(6) force $z_t(x), z_f(x) \in M$. Consider $N := M \setminus \{x_t(x), z_t(x)\}$: rule (1) for $x$ holds via $x_f(x)$; rule (5) for $x$ has false body; rule (6) holds via $z_f(x)$; rules (7), (8), (11) hold via $t_1 \in N$; rules (9), (10), (12) for $x$ have false $\mathrm{yvar}(x)$ (since $X \cap Y = \emptyset$); rules (13)–(20) have false $\neg t_1$; all other rules are unaffected. Thus $N \subsetneq M$ is a model, contradicting minimality. Hence $M$ contains exactly one of $x_t(x), x_f(x)$ for each $x \in X$, defining a unique assignment $\alpha : X \to \{t, f\}$.
8. For each $x \in X$, if $\alpha(x) = t$ then rule (5) forces $z_t(x) \in M$; if $z_f(x) \in M$ then $M \setminus \{z_f(x)\}$ is a strictly smaller model (rule (6) has false body since $x_f(x) \notin M$, rules (7), (8), (11) hold via $t_1 \in M$, rules (9), (10), (12) have false $\mathrm{yvar}(x)$, and rules (13)–(20) have false $\neg t_1$). Symmetrically if $\alpha(x) = f$.
9. For each $a \notin X \cup Y$, neither $z_t(a)$ nor $z_f(a)$ can be in $M$, else dropping it preserves all rules (rules (5)–(6) have false bodies since $x_t(a), x_f(a) \notin M$; rules (9)–(10) have false $\mathrm{yvar}(a)$; rules (7), (8), (11) hold via $t_1 \in M$; rules (12)–(20) have false bodies).

Therefore $M = M(\alpha)$.

**Claim 2.3 (Exact minimality equivalence).** For every $\alpha : X \to \{t, f\}$,
$$M(\alpha) \in \mathcal{MF}(P_D) \iff \forall \beta : Y \to \{t, f\},\ \neg\Psi(\alpha, \beta).$$

*Proof.* By Claim 2.1, $M(\alpha)$ is a founded model of $P_D$, so $M(\alpha) \in \mathcal{MF}(P_D)$ iff no proper subset $N \subsetneq M(\alpha)$ is a model of $P_D$. Let $N \subseteq M(\alpha)$ be any model of $P_D$:
- $D \subseteq N$ (EDB facts).
- Since $p \notin M(\alpha)$, we have $p \notin N$, so rule (3) forces $t_2 \in N$.
- For each $x \in X$, $x_{\neg\alpha(x)}(x) \notin M(\alpha)$, so rule (1) forces $x_{\alpha(x)}(x) \in N$ (and $x_{\neg\alpha(x)}(x) \notin N$).
- **Case 1: $t_1 \in N$.** Then rule (4) forces $g \in N$, rules (5)–(6) force $z_{\alpha(x)}(x) \in N$ for all $x \in X$, and rules (9)–(10) force $z_t(y), z_f(y) \in N$ for all $y \in Y$. Hence $N = M(\alpha)$ (not a proper subset).
- **Case 2: $t_1 \notin N$.**
  - For each $x \in X$: rule (5) or (6) forces $z_{\alpha(x)}(x) \in N$, and $z_{\neg\alpha(x)}(x) \notin M(\alpha) \supseteq N$.
  - For each $y \in Y$: since $u(y) \notin M(\alpha)$, we have $u(y) \notin N$, so rule (12) forces at least one of $z_t(y), z_f(y) \in N$; since $t_1 \notin N$, rule (11) forbids both. Thus $N$ induces a unique assignment $\beta : Y \to \{t, f\}$ with $z_s(y) \in N \iff \beta(y) = s$.
  - For each clause $c = (\ell_{c,1} \vee \ell_{c,2} \vee \ell_{c,3}) \in \mathcal{C}$ encoded by $c_{s_1 s_2 s_3}(c, v_1, v_2, v_3) \in D$: since $v(c) \notin M(\alpha)$ (so $v(c) \notin N$) and $t_1 \notin N$, the corresponding rule among (13)–(20) forces at least one $z_{s_i}(v_i) \in N$, i.e. $(\alpha \cup \beta)$ satisfies clause $c$.
  - Conversely, given any $\beta : Y \to \{t, f\}$ satisfying $\Psi(\alpha, \beta)$, define
    $$N(\alpha, \beta) := D \cup \{t_2\} \cup \{x_{\alpha(x)}(x),\, z_{\alpha(x)}(x) : x \in X\} \cup \{z_{\beta(y)}(y) : y \in Y\}.$$
    Clearly $N(\alpha, \beta) \subsetneq M(\alpha)$ (it omits $t_1$ and $g$), and it satisfies all rules (1)–(20): (1) via $x_{\alpha(x)}(x)$; (2) via $t_2$; (3) false body ($t_2 \in N$); (4), (9), (10) false body ($t_1 \notin N$); (5)–(6) via $z_{\alpha(x)}(x)$; (7)–(8) false body (for each $x \in X$, $x_{\neg\alpha(x)}(x)$ and $z_{\neg\alpha(x)}(x)$ are absent); (11) false body (for each $x \in X$ only one $z_s(x)$ is present, and for each $y \in Y$ only $z_{\beta(y)}(y)$ is present); (12) false body ($z_{\beta(y)}(y) \in N$ for all $y \in Y$); (13)–(20) false body (every clause in $D$ has some $z_{s_i}(v_i) \in N$).

Thus a proper subset model $N \subsetneq M(\alpha)$ exists iff there exists $\beta : Y \to \{t,f\}$ satisfying $\Psi(\alpha, \beta)$. $\square$

### Step 3: Complexity lower bounds (and upper bounds)

Combining Claims 2.2 and 2.3:
1. **Brave reasoning:** $D \in \mathrm{EPOSS}_{\mathcal{MF}}(\langle P_{\mathrm{fixed}}, g\rangle) \iff \exists M \in \mathcal{MF}(P_D)$ with $g \in M \iff \exists \alpha\,\forall \beta\,\Phi(\alpha, \beta)$. Since $\mathrm{QSAT}_2$ is $\Sigma_2^P$-complete and membership in $\Sigma_2^P$ holds by `Theorem theorem-possibility-power` (`L1169`), $\mathrm{EPOSS}_{\mathcal{MF}}(\langle P_{\mathrm{fixed}}, g\rangle)$ is **$\Sigma_2^P$-complete**.
2. **Cautious reasoning:** $D \in \mathrm{ECERT}_{\mathcal{MF}}(\langle P_{\mathrm{fixed}}, \neg g\rangle) \iff \forall M \in \mathcal{MF}(P_D),\ g \notin M \iff \forall \alpha\,\exists \beta\,\Psi(\alpha, \beta)$, which is **$\Pi_2^P$-complete** (membership by `Theorem theorem-certainty-power`, `L1115`).
3. **Model checking:** Fixing $X = \emptyset$ (so $\alpha$ is the unique empty assignment and $\Psi(Y)$ is an arbitrary 3-CNF over $Y$), the input interpretation $M(\emptyset) = D \cup \{t_1, t_2, g\} \cup \{z_t(y), z_f(y) : y \in Y\}$ satisfies $M(\emptyset) \in \mathcal{MF}(P_D) \iff \Psi(Y)$ is unsatisfiable. Hence deciding $M \in \mathcal{MF}(P_D)$ is **$\mathrm{coNP}$-complete** (membership by `Theorem theorem-complexity1`, `L1091`).

### Step 4: Additional verifications

- **Strict separation from stable models:** Whenever $M(\alpha) \in \mathcal{MF}(P_D)$, the subset $N_0 := D \cup \{t_2\} \cup \{x_{\alpha(x)}(x), z_{\alpha(x)}(x) : x \in X\} \subsetneq M(\alpha)$ satisfies the reduct $P_D / M(\alpha)$ (rules (3), (12), (13)–(20) are deleted in $P_D / M(\alpha)$, and rules (4), (9), (10) have false $t_1$). Thus $M(\alpha) \notin \mathcal{SM}(P_D)$.
- **Non-forcing witness:** For any database $D$ and any $\alpha : X \to \{t,f\}$, $M_1 := D \cup \{t_1, p\} \cup \{x_{\alpha(x)}(x), z_{\alpha(x)}(x) : x \in X\} \cup \{z_t(y), z_f(y) : y \in Y\}$ is a minimal founded model with $t_1 \in M_1$ and $t_2 \notin M_1$ (rule (3) forces $p \in M_1$; dropping $t_1$ violates rule (2); dropping $x_{\alpha(x)}(x)$ violates rule (1); dropping $z_{\alpha(x)}(x)$ violates (5)–(6); dropping $z_s(y)$ violates (9)–(10)). And whenever some $\beta$ satisfies $\Psi(\alpha, \beta)$, any minimal model contained in $N(\alpha, \beta)$ is a minimal founded model containing $t_2$ and not $t_1$. Thus no rule unconditionally forces both $t_1$ and $t_2$.
- **Positive-atom cautious lemma:** For any disjunctive program $P$ and any positive ground atom $a$, $\exists M \in \mathcal{MF}(P)$ with $a \notin M$ iff there exists a *founded* model $M$ of $P$ with $a \notin M$. Proof: ($\Rightarrow$) is immediate; for ($\Leftarrow$), pick an inclusion-minimal model $N \subseteq M$ of $P$. Since $N \subseteq M$, every negative literal true in $M$ is true in $N$, so $P/M \subseteq P/N$, whence $N \subseteq M \subseteq S_{P/M}^\omega(\emptyset) \subseteq S_{P/N}^\omega(\emptyset)$. Thus $N \in \mathcal{MF}(P)$ and $a \notin N$. Consequently positive-atom cautious reasoning lies in $\mathrm{coNP}$ for *all* disjunctive programs.

## Machine Verification

`verify.py` (zero imports, zero floats, zero `/`, `//`, `**`, `%`) checks:
- The 20-rule schema $P_{\mathrm{fixed}}$ (0 denials, 0 constants, EDB disjoint from heads, strict range-restriction).
- On 14 test `QSAT_2` instances (including empty $X,Y$, empty CNF, extra unused constants in $U_{P_D}$, `no_x`, `no_y`, `1x1y`, `2x0y`, `1x2y`, and `2x1y`): strict 2-stratum local stratification, zero negative cycles, strict HCF in the full dependency graph (for $|\mathrm{dom}| \le 8$, checked over the entire $\mathrm{dom}^4$ grounding of rules (13)–(20) as well as all unary rules), exact equality $\{M \in \mathcal{MF}(P_D) : g \in M\} = \{M(\alpha) : \forall \beta\,\neg\Psi(\alpha, \beta)\}$, $M(\alpha) \notin \mathcal{SM}(P_D)$, brave/cautious query equivalence with `QSAT_2`, non-forcing $t_1$-only and $t_2$-only minimal founded witnesses, and the subset-foundedness lemma on `g, t1, t2, p`.

Command and output:
```
.venv/bin/python -B -W error -u targets/furfaro-cs0312028-hcf-mf/verify.py
PASS (14 cases verified)
```
AST audit: `IMPORTS: [] FLOATS: [] AST_BAD_OPS: [] AST_BAD_CALLS: []`.
