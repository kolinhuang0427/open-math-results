---
slug: cohen-0910.1028-wka-simulation-complete
status: reported
owner: attack-1
source: arXiv:0910.1028v1 (cs.LO, 2009-10-06), wka.tex L81–102, L149–166, L288–295, L341–354 (also citing Takai–Furusawa 2006, doi:10.1007/11828563_27)
age_years: 17.2
problem_class: logic-in-cs / process-algebra / kleene-algebra / completeness
---

# Cohen (2009) / Takai–Furusawa (2006): Completeness of Weak Kleene Algebra for Simulation Equivalence

## Exact Primary Statement

From Ernie Cohen, *"Weak Kleene Algebra is Sound and (Possibly) Complete for Simulation"*, `arXiv:0910.1028v1` (`cs.LO`, 2009-10-06; `wka.tex` L81–102, L149–166, L288–295, L341–354):

> *"We show that the axioms of Weak Kleene Algebra (WKA) are sound and complete for the theory of regular expressions modulo simulation equivalence, assuming their completeness for monodic trees (as conjectured by Takai and Furusawa)."*
> *"Their completeness for monodic trees was claimed by Takai and Furusawa [MTKA], but later errors in their proof were discovered and have not yet been fixed."*

**Question:** Are the 13 axioms of **Weak Kleene Algebra (WKA)** (where $x \le y$ abbreviates $x + y = y$) **complete** for the equational theory of regular expressions modulo **simulation equivalence** $x \equiv_{\mathrm{sim}} y$? Equivalently (given Cohen's reduction `wka.tex` L297–354), is `WKA` complete for the equational theory of regular expressions interpreted as monodic regular tree languages?

**Axioms of WKA (`wka.tex` L152–166):**
1. `(x+y)+z = x+(y+z)`
2. `x+x = x`
3. `x+y = y+x`
4. `x+0 = x`
5. `1·x = x`
6. `x·1 = x`
7. `0·x = 0` *(no right-zero `x·0 = 0`)*
8. `(x·y)·z = x·(y·z)`
9. `(x+y)·z = x·z + y·z` *(right-distributivity)*
10. `x·y + x·z <= x·(y+z)` *(left-monotonicity only; no full left-distributivity)*
11. `x* = 1 + x·x*`
12. `y·x <= x  |-  y*·x <= x` *(left induction)*
13. `x·(y+1) <= x  |-  x·y* <= x` *(weak right induction)*

**Simulation semantics (`wka.tex` L124–139):**
- $\neg\checkmark 0$, $\checkmark 1$, $\neg\checkmark b$, $\checkmark(x+y) \iff \checkmark x \lor \checkmark y$, $\checkmark(x\cdot y) \iff \checkmark x \land \checkmark y$, $\checkmark x^*$.
- $\mathrm{Tr}(0, a) = \emptyset$, $\mathrm{Tr}(1, a) = \emptyset$, $\mathrm{Tr}(b, a) = \{1\}$ if $a=b$ else $\emptyset$, $\mathrm{Tr}(x+y, a) = \mathrm{Tr}(x, a) \cup \mathrm{Tr}(y, a)$ *(fixing minor typo `b` in `wka.tex` L128)*, $\mathrm{Tr}(x\cdot y, a) = \mathrm{Tr}(x, a)\cdot y \cup (\mathrm{Tr}(y, a)\text{ if }\checkmark x\text{ else }\emptyset)$, $\mathrm{Tr}(x^*, a) = \mathrm{Tr}(x, a)\cdot x^*$.
- Maximal simulation $\le_{\mathrm{sim}}$ satisfies $x \le_{\mathrm{sim}} y \implies (\checkmark x \implies \checkmark y) \land \forall a\,\forall x' \in \mathrm{Tr}(x, a)\,\exists y' \in \mathrm{Tr}(y, a)\, x' \le_{\mathrm{sim}} y'$; simulation equivalence is $x =_{\mathrm{sim}} y \iff x \le_{\mathrm{sim}} y \land y \le_{\mathrm{sim}} x$.

*(Note: distinct from the Horn axiomatization of bisimulation equivalence mentioned at L101–102, and distinct from concurrent Kleene algebra with parallel iteration.)*

## Resolution Summary (`#559`, DISPROVED `FALSE`)

Completely **disproved** in [PROOF.md](PROOF.md) (verified by [verify.py](verify.py), independently audited in [AUDIT.md](AUDIT.md)): over $\Sigma = \{a, c\}$, $e := a^* \cdot c$, $f := (c + a \cdot (c + a))^*$, $E := e + f$, and $F := f$ satisfy $E =_{\mathrm{sim}} F$ (Lemma 2.1) and $I(E) = I(F)$ for every monodic tree interpretation $I$ (Lemma 2.2), yet $\mathrm{WKA} + \{x \cdot 0 = 0\} \not\vdash E = F$ via the explicit non-continuous 1-bit extension $\mathcal{M}_G$ of the live-pruned simulation algebra $\mathcal{R}_0$ (Theorems 5.1 & 1.1).
