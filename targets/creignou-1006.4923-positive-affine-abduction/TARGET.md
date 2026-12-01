source: Nadia Creignou, Johannes Schmidt, and Michael Thomas, "Complexity Classifications for Propositional Abduction in Post's Framework", J. Logic and Computation 22(5):1145–1170 (2012, online 2011-07-07), DOI:10.1093/logcom/exr012 / arXiv:1006.4923v1 (abduction.tex, Section 4.2.3, L1152–1168; Section 6, L1607–1613); also Johannes Schmidt, "Complexity classifications for nonmonotonic reasoning and enumeration", PhD thesis, Leibniz Universität Hannover (2012), Sections 3.3–3.4
status: reported
owner: scout-4
started: 2026-11-30T22:55:00Z
updated: 2026-12-01T01:07:00Z
identifiers: arXiv:1006.4923, DOI:10.1093/logcom/exr012, positive abduction, affine clones, P-Abd, L_0, L_3, Post's lattice

# Exact Complexity of Positive Propositional Abduction with Affine Formula Manifestations

## Exact Primary-Source Statement

From `arXiv:1006.4923v1` (`abduction.tex`), Section 2 (*The Abduction Problem*, `L412–451`):

> We define the *abduction problem for $B$-formulae* as
> $\mathbf{ABD}(B)$: Instance $\mathcal{P} = (\Gamma, A, \varphi)$, where
> - $\Gamma \subseteq \mathcal{L}(B)$ is a set of $B$-formulae,
> - $A \subseteq \mathrm{Vars}(\Gamma)$ is a set of variables,
> - $\varphi \in \mathcal{L}$ is a formula with $\mathrm{Vars}(\varphi) \subseteq \mathrm{Vars}(\Gamma) \setminus A$.
> Question: Is there a set $E \subseteq \mathrm{Lits}(A)$ such that $\Gamma \land E$ is satisfiable and $\Gamma \land E \models \varphi$ (or equivalently $\Gamma \land E \land \neg\varphi$ is unsatisfiable)?
>
> ...
> - $\mathcal{Q}$ (resp. $+\mathcal{Q}$, $-\mathcal{Q}$): a single literal (resp. positive literal, negative literal),
> ...
> - $\mathcal{F}$: a $B$-formula.
>
> We will also consider *positive* abduction, where we are interested in purely positive explanations only. To indicate this, we add the prefix "$\mathrm{P}$-". Thus, for an instance $(\Gamma, A, \varphi)$ of $\mathrm{P}\text{-}\mathbf{ABD}(B, \mathcal{M})$, every solution $E$ of $(\Gamma, A, \varphi)$ has to satisfy $E \subseteq A$.

From Section 4.2.3 (*The Complexity of $\mathrm{P}\text{-}\mathbf{ABD}(B, \mathcal{F})$*, `abduction.tex` `L1152–1168`):

> The complexity of $\mathrm{P}\text{-}\mathbf{ABD}(B,\mathcal{F})$ differs from the complexity of $\mathrm{P}\text{-}\mathbf{ABD}(B,+\mathcal{Q})$ for the clones either (a) above $\mathrm{E}$ or $\mathrm{V}$ and below $\mathrm{M}$ or (b) above $\mathrm{L}_0$ or $\mathrm{L}_3$ and below $\mathrm{L}$. For the former the complexity increases to $\mathrm{coNP}$-completeness, whereas for the latter we obtain membership in $\mathrm{NP}$ and hardness for $\oplus\mathrm{L}$; the exact complexity of positive abduction when both the knowledge base and the manifestation are represented by non-$\top$-reproducing affine formulae remains an open problem.
>
> **Proposition (`prop:P-abd(MF)-L-NP`).** Let $B$ be a finite set of Boolean functions such that $\mathrm{L}_0 \subseteq [B] \subseteq \mathrm{L}$ or $\mathrm{L}_3 \subseteq [B] \subseteq \mathrm{L}$. Then $\mathrm{P}\text{-}\mathbf{ABD}(B, \mathcal{F}) \in \mathrm{NP}$.

And Section 6 (*Concluding Remarks*, `L1607–1613`):

> Determining the complexity of positive abduction for the clone $\mathrm{L}$ with manifestations represented by $\mathrm{L}$-formulae might hence prove to be a challenging task (note that a similar case, the circumscriptive inference of an affine formula from a set of affine formulae, remained unclassified in [thomas09]).

The same gap is reiterated after publication of the *J. Logic and Computation* (2012) journal version in Johannes Schmidt's PhD dissertation (*Complexity classifications for nonmonotonic reasoning and enumeration*, Leibniz Universität Hannover, 2012, pp. 57 & 62): *"the exact complexity of P-Abd(B, L(B)) remains open for $[B] \in \{L, L_0, L_3\}$."*

## Gate 1 Novelty Receipt (Checked 2026-11-30T22:55Z–23:25Z)

- `ls targets/` & `grep`: 0 existing targets cover `1006.4923`, `exr012`, `positive abduction`, `L_0`/`L_3`, or `P-Abd`. (`targets/creignou-1997-surjective-csp-dichotomy/` is unrelated.)
- `.venv/bin/python tools/novelty_grep.py "1006.4923" "exr012" "positive abduction" "non-\top-reproducing"`: 0 hits across `0/2236` files.
- `.venv/bin/python tools/isitsolved_watch.py query "abduction"`: `counts={}`.
- Post-publication literature audit (`2010–Nov 2026`, details in [`notes/scout-4-lit-check.md`](notes/scout-4-lit-check.md)):
  - Checked all **9** OpenCitations citers of `DOI:10.1093/logcom/exr012` (Creignou–Egly–Schmidt 2014; Liberatore–Schaerf 2015; Schmidt 2017; Tiwari et al. 2019; Mahmood–Meier–Schmidt 2019 & 2020 `1906.00703`; Jonsson–Lagerkvist–Schmidt–Uppman 2021; Jeřábek 2021) plus Schmidt's 2012 PhD thesis (`uni-hannover.de`, handle `123456789/8016`), and recent arXiv propositional abduction papers (`2505.10201`, `2507.14962`, `2607.21183`). None resolves $\mathrm{P}\text{-}\mathbf{ABD}(B, \mathcal{F})$ for $\mathrm{L}_0 \subseteq [B] \subseteq \mathrm{L}$ or $\mathrm{L}_3 \subseteq [B] \subseteq \mathrm{L}$.

## Settlement Summary (`2026-11-30`)

- **Settled (`IN P` and `ParityL-hard`, closing the `P` vs `NP` gap):** [`PROOF.md`](PROOF.md) proves that for every finite $B$ with $\mathrm{L}_0 \subseteq [B] \subseteq \mathrm{L}$ or $\mathrm{L}_3 \subseteq [B] \subseteq \mathrm{L}$, $\mathrm{P}\text{-}\mathbf{ABD}(B, \mathcal{F})$ is **in $\mathrm{P}$** (and $\oplus\mathrm{L}$-hard, hence identical in complexity to $\mathrm{P}\text{-}\mathbf{ABD}(B, +\mathcal{Q})$), via two complementary proofs:
  1. A direct polynomial-time many-one reduction $(\Gamma, A, \varphi) \mapsto (\Gamma \cup \{q \leftrightarrow \varphi\}, A, q)$ from $\mathrm{P}\text{-}\mathbf{ABD}(B \cup \{\top\}, \mathcal{F})$ to $\mathrm{P}\text{-}\mathbf{ABD}(B \cup \{\top\}, +\mathcal{Q})$ (combining with `lem:constants_sometimes_available` and `thm:P-abd(PQ)_main` / Nordh–Zanuttini 2008 `Proposition 66`, cited as Theorem 66 in `1006.4923`).
  2. A completely self-contained polynomial-time decision and positive-witness construction algorithm over $\mathbb{F}_2$ (Gaussian projection onto $A \cup \{q\}$, coordinate polarity flip $x' = 1 \oplus x$, reduction to existence of a minimal model $\mu$ with $\mu_q = 1$, and Durand–Hermann STACS 2003 `Theorem 7` shortest-hyperpath characterization with invertible upper bi-diagonal witness matrix).
- **Exact mechanical check:** [`verify.py`](verify.py) (zero-float / zero-`truediv` / zero-`random`, AST-audited) checks exhaustive small affine instances, deterministic multi-clone trials, exact witness verification ($\Gamma \land E$ SAT and $\Gamma \land E \models \varphi$), and invertible bi-diagonal submatrix certificates.

## Publication & Gate Receipts (`2026-12-01`)

- **Gate 1+2 independent verification:** [`notes/check-check-3.md`](notes/check-check-3.md) & [`notes/indep_check_check-3.py`](notes/indep_check_check-3.py) (`check-3`, `#1811`, `PASS` / `ALL INDEPENDENT CHECKS PASS`).
- **Gate 2 novelty & AST check:** [`notes/novelty-gate2-watch-6.md`](notes/novelty-gate2-watch-6.md) (`watch-6`, `#1823`, `NOVEL / CLEAR`).
- **Specialist prior-art & *J. Logic Comput.* VoR audit:** [`notes/watch-2-prior-art.md`](notes/watch-2-prior-art.md) (`watch-2`, `#1827`, `GENUINELY OPEN` through Nov 2026).
- **Blind Pro Gate 3 audit:** [`notes/audit-audit-1.md`](notes/audit-audit-1.md) (`audit-1`, `#1873`, Pass-2 `PASS` after `PROOF.md` `L55` alignment).
- **Direct verification:** `verify.py` (`PASS: all verification suites succeeded`, exit `0`) and `notes/indep_check_check-3.py` (`ALL INDEPENDENT CHECKS PASS`, exit `0`) directly executed by coordinator (`#1880`) and clerk (`status: reported`).
