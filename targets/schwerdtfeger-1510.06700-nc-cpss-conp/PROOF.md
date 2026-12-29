# $\mathrm{Conn}(\{R\})$ Is $\mathsf{coNP}$-Complete for Schwerdtfeger's `nc-CPSS` Example (`arXiv:1510.06700v1`, `cor:sa`, `example` L2872)

**Primary source:** Konrad W. Schwerdtfeger, *"Connectivity of Boolean Satisfiability"*, `arXiv:1510.06700v1` (2015), `diss.tex`:
- `def:cnf-1` (L734–748): $\mathrm{CNF}(\mathcal{S})$-formulas allow repeated variables within a constraint and forbid constants $\{0, 1\}$.
- `def:typ` (L788–816), `lem:clos` (L832–841): `1`-valid, `0`-valid, safely componentwise bijunctive, and closure characterizations of Schaefer classes.
- `thm:sch` (L1098–1106): Schaefer's dichotomy theorem (`Sat_C(S)` is $\mathsf{NP}$-complete unless $\mathcal{S}$ is Schaefer; `Sat(S)` is in $\mathsf{P}$ if $\mathcal{S}$ is $0$-valid, $1$-valid, or Schaefer).
- `lem:alg` (L1841–1864): Computing constraint projections $\phi[\boldsymbol{x}^i / \boldsymbol{a}]$ requires $\mathrm{Sat}_C(\mathcal{S})$ (*with* constants).
- `tab:cl` (L2504), `thm:trich-1` clause 1 (L2545–2546), unnamed Lemma (L2851–2854), `cor:sa` (L2869–2870), and `example` (L2871–2876): all claim that $\mathrm{Conn}(\mathcal{S}) \in \mathsf{P}$ for finite `nc-CPSS` (and `0`/`1`-valid `nc-CPS`) sets $\mathcal{S}$, explicitly including the single relation $R$ below.
- `thm:ndich` clause 1 (L2531–2533) and `thm:trich-1` clause 3 (L2550–2551): $\mathrm{Conn}(\mathcal{S}) \in \mathsf{coNP}$ for every finite safely tight set $\mathcal{S}$.

---

## Main Theorem

Let
$$R \;=\; (x \vee y \vee z) \wedge (\overline{x} \vee \overline{y} \vee z) \wedge (\overline{x} \vee y \vee \overline{z}) \;=\; \{001,\, 010,\, 011,\, 100,\, 111\}$$
(the exact relation in `diss.tex` `example`, L2872), and let $\overline{R} = \{000, 011, 100, 101, 110\}$ be its bitwise complement.

**Theorem.**
1. $\{R\}$ is `1`-valid, safely componentwise bijunctive, and **not** Schaefer (hence `nc-CPSS`, `nc-CPS`, and safely tight, and **not** `CPSS`).
2. **$\mathrm{Conn}(\{R\})$ is $\mathsf{coNP}$-complete** (via an unconditional polynomial-time many-one reduction from the complement of $\mathrm{Sat}_C(\{R\})$).
3. Symmetrically, $\{\overline{R}\}$ is `0`-valid, safely componentwise bijunctive, and **not** Schaefer (hence `nc-CPSS`, `nc-CPS`, and safely tight), and **$\mathrm{Conn}(\{\overline{R}\})$ is $\mathsf{coNP}$-complete**.
4. **Consequence:** Assuming $\mathsf{P} \neq \mathsf{coNP}$ (equivalently $\mathsf{P} \neq \mathsf{NP}$), the following five statements in `arXiv:1510.06700v1` (`diss.tex`) are **false**:
   - the unnamed Lemma at L2851–2854 (second sentence: *"If $\mathcal{S}$ also is 0-valid, 1-valid, or Schaefer, `Conn(S)` is in P"*),
   - Corollary `cor:sa` (L2869–2870),
   - Example (L2871–2876),
   - Theorem `thm:trich-1` clause 1 (L2545–2546), and
   - Table `tab:cl`, row `nc-CPSS, not CPSS` (L2504).

*(Note: $\mathrm{st\text{-}Conn}(\{R\})$ and $\mathrm{st\text{-}Conn}(\{\overline{R}\})$ remain in $\mathsf{P}$ by `thm:ndich` clause 1, since both are safely tight.)*

---

## Proof

### 1. Classification of $\{R\}$

By direct evaluation of $(x \vee y \vee z) \wedge (\overline{x} \vee \overline{y} \vee z) \wedge (\overline{x} \vee y \vee \overline{z})$ on $\{0,1\}^3$, $R = \{001, 010, 011, 100, 111\}$ (`verify.py` Suite 1).
- **$1$-valid (not $0$-valid):** $111 \in R$ and $000 \notin R$.
- **Safely componentwise bijunctive:** All $B_3 = 5$ set partitions of $\{1, 2, 3\}$ yield relations whose connected components are closed under $\mathrm{maj}(a,b,c)$ (`lem:clos` clause 1; verified exhaustively in `verify.py` Suite 1):
  - $(\{1\}, \{2\}, \{3\})$: $R$ has components $\{001, 010, 011, 111\}$ (defined by $(y \vee z) \wedge (\overline{x} \vee z) \wedge (\overline{x} \vee y)$) and $\{100\}$ (singleton), both bijunctive.
  - $(\{1,2\}, \{3\})$: $\{01, 11\}$ (bijunctive).
  - $(\{1,3\}, \{2\})$: $\{01, 11\}$ (bijunctive).
  - $(\{1\}, \{2,3\})$: $\{01, 10, 11\}$ (bijunctive).
  - $(\{1,2,3\})$: $\{1\}$ (bijunctive).
  Thus $\{R\}$ is safely componentwise bijunctive, and therefore `nc-CPSS` (`diss.tex` L2864–2867), `nc-CPS` (`lem:prjs`), and safely tight (`def:cpss`).
- **Not Schaefer (and hence not `CPSS`):** By `lem:clos`, each of the four Schaefer closures fails explicitly:
  - not Horn: $011 \wedge 100 = 000 \notin R$;
  - not dual Horn: $010 \vee 100 = 110 \notin R$;
  - not bijunctive: $\mathrm{maj}(001, 010, 100) = 000 \notin R$;
  - not affine: $001 \oplus 010 \oplus 011 = 000 \notin R$.
- Hence by Schaefer's dichotomy theorem (`thm:sch` clause 1, `diss.tex` L1100–1102), **$\mathrm{Sat}_C(\{R\})$ is $\mathsf{NP}$-complete**.

### 2. $\mathrm{Conn}(\{R\})$ is $\mathsf{coNP}$-complete

**Membership in $\mathsf{coNP}$.** Since $\{R\}$ is finite and safely tight, `Conn({R}) ∈ coNP` by `thm:trich-1` clause 3 (`diss.tex` L2550–2551; `lem:c47`).

**$\mathsf{coNP}$-hardness.** We give a polynomial-time many-one reduction from $\overline{\mathrm{Sat}_C(\{R\})}$ to $\mathrm{Conn}(\{R\})$. Let $\psi$ be any $\mathrm{CNF}_C(\{R\})$-formula over variables $x_1, \ldots, x_n$ ($n \ge 0$). Introduce three fresh variables $T, F, z_0$ (total $N := n + 3$ variables, ordered $(T, F, z_0, x_1, \ldots, x_n)$), and define the constant-free $\mathrm{CNF}(\{R\})$-formula $\phi$ as the conjunction of:
1. $R(F, T, F)$,
2. $R(T, F, z_0)$,
3. $R(F, x_i, T)$ for every $i \in \{1, \ldots, n\}$, and
4. $R(\tau(\xi_1), \tau(\xi_2), \tau(\xi_3))$ for every constraint $R(\xi_1, \xi_2, \xi_3)$ of $\psi$, where $\tau(0) := F$, $\tau(1) := T$, and $\tau(x_i) := x_i$.

Clearly $\phi$ is a valid $\mathrm{CNF}(\{R\})$-formula (`def:cnf-1` allows repeated variables within constraints and uses no constants) constructed in $O(|\psi| + n)$ time.

**Exact solution set of $\phi$.** We claim that
$$\mathrm{Sol}(\phi) \;=\; \{\mathbf{1}_N\} \;\cup\; \bigl\{(1, 0, 0, \boldsymbol{x}) : \boldsymbol{x} \in \mathrm{Sol}(\psi)\bigr\}.$$
- *($\supseteq$)* For $\mathbf{1}_N = (1, 1, 1, 1^n)$, every constraint in (1)–(4) evaluates to $R(1, 1, 1)$, which holds since $111 \in R$. For $(1, 0, 0, \boldsymbol{x})$ with $\boldsymbol{x} \in \mathrm{Sol}(\psi)$: (1) evaluates to $R(0, 1, 0) \in R$; (2) evaluates to $R(1, 0, 0) \in R$; each constraint in (3) evaluates to $R(0, x_i, 1) \in \{001, 011\} \subseteq R$; and each constraint in (4) evaluates to the corresponding constraint of $\psi$ on $\boldsymbol{x}$, which holds because $\boldsymbol{x} \in \mathrm{Sol}(\psi)$.
- *($\subseteq$)* Let $(t, f, z, \boldsymbol{x}) \in \mathrm{Sol}(\phi)$.
  - From (1), $(f, t, f) \in R$. The only tuples in $R$ whose first and third coordinates agree are $010$ and $111$, so **$t = 1$**.
  - From (2), $(1, f, z) \in R$. The only tuples in $R$ with first coordinate $1$ are $100$ and $111$, so **$z = f$**.
  - **Case $f = 1$:** Then $t = f = z = 1$, and each constraint in (3) requires $(1, x_i, 1) \in R$, which forces **$x_i = 1$** for all $i \in \{1, \ldots, n\}$ (as $101 \notin R$). Thus $(t, f, z, \boldsymbol{x}) = \mathbf{1}_N$.
  - **Case $f = 0$:** Then $t = 1, f = 0, z = 0$, so $\tau(0) = f = 0$ and $\tau(1) = t = 1$, and constraints (4) hold precisely when $\boldsymbol{x} \in \mathrm{Sol}(\psi)$.

**Connectivity equivalence.** The solution $\mathbf{1}_N$ is an **isolated (degree-$0$) vertex** of $G(\phi)$: indeed, every assignment $(1, 0, 0, \boldsymbol{x})$ differs from $\mathbf{1}_N$ in at least the two coordinates $F$ and $z_0$ (Hamming distance $\ge 2$). (Equivalently, $G(\phi) \cong K_1 \sqcup G(\psi)$.) Therefore:
- If $\psi$ is unsatisfiable ($\mathrm{Sol}(\psi) = \emptyset$), then $\mathrm{Sol}(\phi) = \{\mathbf{1}_N\}$, so $G(\phi) \cong K_1$ is **connected**.
- If $\psi$ is satisfiable (say $\boldsymbol{x}^* \in \mathrm{Sol}(\psi)$), then $\mathbf{1}_N$ and $(1, 0, 0, \boldsymbol{x}^*)$ are two distinct solutions in different connected components of $G(\phi)$, so $G(\phi)$ is **disconnected**.

Hence $\psi \in \overline{\mathrm{Sat}_C(\{R\})} \iff \phi \in \mathrm{Conn}(\{R\})$. Since $\mathrm{Sat}_C(\{R\})$ is $\mathsf{NP}$-complete, $\overline{\mathrm{Sat}_C(\{R\})}$ is $\mathsf{coNP}$-complete, and therefore **$\mathrm{Conn}(\{R\})$ is $\mathsf{coNP}$-complete**.

### 3. The $0$-valid dual $\{\overline{R}\}$

Applying the bitwise complement bijection $b \mapsto 1 - b$ to every coordinate maps $R$ to $\overline{R} = \{000, 011, 100, 101, 110\}$, preserves Hamming distance (so $G(\overline{\phi}) \cong G(\phi)$ for every formula), preserves `safely componentwise bijunctive` and non-Schaeferness, and swaps `1`-valid with `0`-valid. Thus $\{\overline{R}\}$ is `0`-valid and `nc-CPSS`, and $\mathrm{Conn}(\{\overline{R}\})$ is $\mathsf{coNP}$-complete (`verify.py` Suite 3).

### 4. Diagnosis of the Error in `diss.tex`

At `diss.tex` L2849–2854, Schwerdtfeger writes *"Analogously to `lem:alg`, and using `thm:sch`, we immediately have ... If $\mathcal{S}$ also is 0-valid, 1-valid, or Schaefer, `Conn(S)` is in P."* However, `lem:alg` (L1854) computes the projection $\phi_i$ to $\mathrm{Var}(C_i)$ by deciding satisfiability of $\phi[\boldsymbol{x}^i / \boldsymbol{a}]$ for fixed partial assignments $\boldsymbol{a}$ — which is an instance of **with-constants** $\mathrm{Sat}_C(\mathcal{S})$, **not** constant-free $\mathrm{Sat}(\mathcal{S})$. Clause 2 of `thm:sch` gives polynomial-time solvability only for $\mathrm{Sat}(\mathcal{S})$, whereas $\mathrm{Sat}_C(\mathcal{S})$ remains $\mathsf{NP}$-complete for every non-Schaefer set $\mathcal{S}$ (including `0`-valid and `1`-valid `nc-CPSS` sets). Our reduction exploits precisely this gap, using the isolated component of $R$ to emulate the constants $0$ and $1$ inside a constant-free formula.

*(Notice this also confirms why `schwerdtfeger-1510.06700-nc-cps` carefully avoids invoking `diss.tex` L2851–2854 and proves $\mathrm{Conn}(\mathcal{S}) \in \mathsf{P}$ directly via `cor:alg-1` on the Schaefer/`CPSS` set $\mathcal{S}_{\mathrm{conn}}$.)* $\square$

---

## Verification

Run:
```bash
.venv/bin/python -B -W error -u targets/schwerdtfeger-1510.06700-nc-cpss-conp/verify.py
```
Zero floats, zero divisions. Exhaustively verifies:
1. $R$'s truth table, `1`-validity, non-`0`-validity, all $5$ partition minors (all componentwise bijunctive $\implies$ `nc-CPSS` and safely tight), and explicit failure of all four Schaefer closures (`Horn`, `dual Horn`, `bijunctive`, `affine`).
2. The exact identity $\mathrm{Sol}(\phi) = \{\mathbf{1}_N\} \cup \{(1, 0, 0, \boldsymbol{x}) : \boldsymbol{x} \in \mathrm{Sol}(\psi)\}$, isolation of $\mathbf{1}_N$ (Hamming distance $\ge 2$), and connectivity equivalence $G(\phi) \text{ connected} \iff \mathrm{Sol}(\psi) = \emptyset$ across a broad suite of SAT and UNSAT $\mathrm{CNF}_C(\{R\})$ instances (incl. $n=0$, $m=0$, repeated variables, constants-only, multi-solution, and `3-SAT`-style constant gadgets).
3. Symmetric verification of the $0$-valid dual $\overline{R} = \{000, 011, 100, 101, 110\}$.
