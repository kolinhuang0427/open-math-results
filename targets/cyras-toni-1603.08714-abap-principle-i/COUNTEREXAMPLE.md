# Counterexample to Čyras–Toni's Conjecture on Principle I for ABA$^+$ under Contraposition

## Conjecture Disproved

From Kristijonas Čyras and Francesca Toni, *"Properties of ABA+ for Non-Monotonic Reasoning"*, `arXiv:1603.08714` (*16th International Workshop on Non-Monotonic Reasoning, NMR 2016*), §4.2 *"Principle I"* (`ABA+__NMR_16__-_revised.tex:924–964`):

> **Definition (`principle:Preferences`).** "$\mathcal{F}_\leqslant$ fulfils **Principle I** for $<$-$\sigma$ semantics if for all $E, E' \subseteq \mathcal{A}$ such that $E = E_0 \cup \{\alpha\}$ and $E' = E_0 \cup \{\alpha'\}$ for some $E_0 \subseteq \mathcal{A}$, with $\alpha, \alpha' \notin E_0$ and $\alpha' < \alpha$, it holds that if $E$ is a $<$-$\sigma$ extension of $\mathcal{F}_\leqslant$, then $E'$ is not a $<$-$\sigma$ extension of $\mathcal{F}_\leqslant$."
>
> **Conjecture (line 963).** "Based on our investigations, we conjecture that assuming Contraposition, ABA+ frameworks fulfil the principle for the remaining semantics as well. Verifying this is left as future work."

Here `\semantics` is `{stable, complete, preferred, grounded, ideal}` (line 44). Since Proposition `proposition:<-stable satisfies Principle I` proves Principle I only for $<$-stable, the conjecture asserts Principle I under the Axiom of Contraposition for $<$-complete, $<$-preferred, $<$-grounded, and $<$-ideal.

We **disprove** the conjecture for **$<$-complete** semantics (for both a partial order and a **total** preorder $\leqslant$).

---

## Counterexample ($P_4$ with $a < d$, or total preorder $a \sim b < c \sim d$)

Define the flat ABA$^+$ framework $\mathcal{F}_\leqslant = (\mathcal{L}, \mathcal{R}, \mathcal{A}, \overline{\phantom{x}}, \leqslant)$ as follows:

- $\mathcal{A} = \{a, b, c, d\}$, $\mathcal{L} = \{a, b, c, d, \overline{a}, \overline{b}, \overline{c}, \overline{d}\}$ (8 distinct symbols), with contrary map $x \mapsto \overline{x}$ for each $x \in \mathcal{A}$.
- $\mathcal{R} = \{\overline{b} \leftarrow a,\; \overline{a} \leftarrow b,\; \overline{c} \leftarrow b,\; \overline{b} \leftarrow c,\; \overline{d} \leftarrow c,\; \overline{c} \leftarrow d\}$ (the symmetric conflict rules of the 4-vertex path $a - b - c - d$).
- Consider either preorder on $\mathcal{A}$ (recall Definition `definition:ABA+ framework` requires $\leqslant$ only to be reflexive and transitive; $\alpha < \beta \iff \alpha \leqslant \beta \land \beta \nleqslant \alpha$):
  1. **Partial order $\leqslant_1$:** reflexive closure of $\{(a, d)\}$, so its strict part is $<_1\; = \{(a, d)\}$.
  2. **Total preorder $\leqslant_2$:** $a \sim b < c \sim d$, i.e., $\leqslant_2\; = \{(x, y) \in \mathcal{A}^2 : (x, y) \notin \{c, d\} \times \{a, b\}\}$. It is reflexive, transitive, and **total**, and its strict part is $<_2\; = \{(a, c), (a, d), (b, c), (b, d)\}$.

*(Note that there are no rules deriving $\overline{x}$ from any non-adjacent pair, so the exact deductions $A \vdash^R \overline{\beta}$ for $A \subseteq \mathcal{A}$ and $\beta \in \mathcal{A}$ are precisely those where $A$ contains a neighbor of $\beta$ in the path $a - b - c - d$.)*

---

## Step-by-Step Verification

1. **Flatness:** Every rule head lies in $\{\overline{a}, \overline{b}, \overline{c}, \overline{d}\} = \mathcal{L} \setminus \mathcal{A}$, so no assumption is the head of any rule.

2. **Axiom of Contraposition:** Here, following standard ABA$^+$ usage (as in Example `example:fundamental`, `ABA+__NMR_16__-_revised.tex:548`, where adding $\overline{\alpha} \leftarrow \beta, \gamma$ and $\overline{\gamma} \leftarrow \alpha, \beta$ to $\overline{\beta} \leftarrow \alpha, \gamma$ is said to satisfy Contraposition), $A \vdash^R \overline{\beta}$ denotes a deduction whose **exact** set of assumption-leaves is $A$. *(Note: under the literal superset reading of `definition:Deduction` permitting unused elements in $A$, Axiom `axiom:Contraposition` would force every unrelated assumption $x \in \mathcal{A}$ to be attacked by any rule body plus $\beta$, collapsing virtually every nontrivial framework.)* Every exact-leaf deduction in $P_4$ has the form $\{u\} \vdash^{\{\overline{v} \leftarrow u\}} \overline{v}$ for an edge $\{u, v\}$ of $P_4$; replacing the unique element $u$ by $v$ gives $\{v\} \vdash^{\{\overline{u} \leftarrow v\}} \overline{u}$, which exists because $\mathcal{R}$ contains both orientations of every edge. Hence $\mathcal{F}_\leqslant$ satisfies the Axiom of Contraposition.

3. **Exact $<$-attack relation for $\leqslant_1$ ($a < d$) and $\leqslant_2$ ($a \sim b < c \sim d$):**
   For singletons $\{x\}, \{y\} \subseteq \mathcal{A}$, let us check every pair $(x, y)$:
   - **Under $\leqslant_1$ ($<_1 = \{(a, d)\}$):** Since no edge joins $a$ and $d$ in $P_4$, **no** rule is reversed! The $<_1$-attacks between sets are identical to the standard ABA attacks of $P_4$: $X \leadsto_{<_1} Y$ iff some $x \in X$ and $y \in Y$ are adjacent in $P_4$.
   - **Under $\leqslant_2$ ($a \sim b < c \sim d$):** The only edge between $\{a, b\}$ and $\{c, d\}$ is $b - c$ with $b <_2 c$:
     - $\overline{c} \leftarrow b$ with $b <_2 c$ is blocked as a normal attack and **reversed** to $\{c\} \leadsto_{<_2} \{b\}$;
     - $\overline{b} \leftarrow c$ with $c \not<_2 b$ remains a **normal** attack $\{c\} \leadsto_{<_2} \{b\}$.
     - All other edges ($a - b$ with $a \sim b$, and $c - d$ with $c \sim d$) stay symmetric normal attacks.
     - Therefore $X \leadsto_{<_2} Y$ iff $X$ and $Y$ contain an edge from $\{(a,b), (b,a), (c,b), (c,d), (d,c)\}$ (i.e., $b \to c$ is deleted, while $c \to b$, $a \leftrightarrow b$, and $c \leftrightarrow d$ remain!).

4. **Both $\{a\}$ and $\{d\}$ are $<$-complete extensions (for both $\leqslant_1$ and $\leqslant_2$):**
   - **Check $E' = \{a\}$:**
     - $<$-conflict-free: $a$ has no self-attack.
     - $<$-defends $\{a\}$: any $B$ with $B \leadsto_< \{a\}$ must contain $b$ (since only $b$ derives $\overline{a}$, and no $x$ has $a < x$ via a rule from $a$ except $\overline{b} \leftarrow a$ where $a \not< b$ in both $\leqslant_1$ and $\leqslant_2$). Since $\{a\} \leadsto_< \{b\}$ (normal attack), $\{a\} \leadsto_< B$. Thus $\{a\}$ is $<$-admissible.
     - Contains every assumption it $<$-defends:
       - $\{a\} \leadsto_< \{b\}$ and $\{a\} \not\leadsto_< \{a\}$, so $\{a\}$ does not $<$-defend $b$.
       - $\{d\} \leadsto_< \{c\}$ (normal in both $\leqslant_1$ and $\leqslant_2$), while $\{a\} \not\leadsto_< \{d\}$; so $\{a\}$ does not $<$-defend $c$.
       - $\{c\} \leadsto_< \{d\}$ (normal in both $\leqslant_1$ and $\leqslant_2$), while $\{a\} \not\leadsto_< \{c\}$; so $\{a\}$ does not $<$-defend $d$.
     - Hence $\{a\}$ is $<$-complete.
   - **Check $E = \{d\}$:**
     - $<$-conflict-free: $d$ has no self-attack.
     - $<$-defends $\{d\}$: any $B$ with $B \leadsto_< \{d\}$ must contain $c$ (in both $\leqslant_1$ and $\leqslant_2$, only $\overline{d} \leftarrow c$ derives $\overline{d}$, and $d$ is $<$-maximal so no reverse attack hits $\{d\}$). Since $\{d\} \leadsto_< \{c\}$ (normal), $\{d\} \leadsto_< B$. Thus $\{d\}$ is $<$-admissible.
     - Contains every assumption it $<$-defends:
       - $\{d\} \leadsto_< \{c\}$ and $\{d\} \not\leadsto_< \{d\}$, so $\{d\}$ does not $<$-defend $c$.
       - $\{a\} \leadsto_< \{b\}$ (normal in both $\leqslant_1$ and $\leqslant_2$), while $\{d\} \not\leadsto_< \{a\}$; so $\{d\}$ does not $<$-defend $b$.
       - $\{b\} \leadsto_< \{a\}$ (normal in both $\leqslant_1$ and $\leqslant_2$), while $\{d\} \not\leadsto_< \{b\}$; so $\{d\}$ does not $<$-defend $a$.
     - Hence $\{d\}$ is $<$-complete.

5. **Violation of Principle I:** Take $E_0 = \emptyset$, $\alpha = d$, and $\alpha' = a$. Then $E = E_0 \cup \{d\} = \{d\}$, $E' = E_0 \cup \{a\} = \{a\}$, $a, d \notin E_0$, $a < d$ (in both $<_1$ and $<_2$), and **both** $E$ and $E'$ are $<$-complete extensions. Thus $\mathcal{F}_\leqslant$ violates Principle I for $<$-complete semantics under both $\leqslant_1$ and $\leqslant_2$. $\square$

---

## Remarks on the Other Remaining Semantics
- **$<$-grounded:** Principle I holds trivially under Contraposition because $\mathcal{F}_\leqslant$ admits a unique $<$-grounded extension (Proposition `proposition:unique <-grounded`), whereas $E = E_0 \cup \{\alpha\}$ and $E' = E_0 \cup \{\alpha'\}$ with $\alpha' < \alpha$ are necessarily distinct (by irreflexivity of $<$).
- **$<$-preferred (and $<$-ideal):** Under binary symmetric rules (plain graphs) with any preorder $\leqslant$, Principle I holds for $<$-preferred (if $E = E_0 \cup \{\alpha\}$ and $E' = E_0 \cup \{\alpha'\}$ are both $<$-preferred with $\alpha' < \alpha$, then any edge $\{\alpha, \alpha'\}$ leaves $\alpha'$ undefended against $\{\alpha\}$ in $E'$, while absence of $\{\alpha, \alpha'\}$ makes $E \cup E' = E_0 \cup \{\alpha, \alpha'\}$ a strictly larger $<$-admissible set). Whether Principle I holds for $<$-preferred (and $<$-ideal) for general multi-assumption rules under Contraposition was not resolved here (no counterexample was found in our finite hypergraph searches on $n \le 5$).
- *(In $P_4$ with both $\leqslant_1$ and $\leqslant_2$, the $<$-complete extensions are $\{\emptyset, \{a\}, \{d\}, \{a,c\}, \{a,d\}, \{b,d\}\}$, the $<$-preferred and $<$-stable extensions are $\{\{a,c\}, \{a,d\}, \{b,d\}\}$, and the $<$-grounded and $<$-ideal extensions are $\emptyset$.)*

---

## Verification

Run:
```bash
.venv/bin/python -B -W error -u targets/cyras-toni-1603.08714-abap-principle-i/verify.py
```
Exact zero-float verification of flatness, Contraposition (for all exact-leaf deductions $A \vdash^R \overline{\beta}$), reflexivity/transitivity (and totality for $\leqslant_2$), the complete $<$-attack relation on all $2^4 \times 2^4$ pairs of subsets, all five semantics ($<$-stable, $<$-complete, $<$-preferred, $<$-grounded, $<$-ideal), and the explicit Principle I violation $E = \{d\}, E' = \{a\}$ with $a < d$. Exits `0` and prints `PASS`.
