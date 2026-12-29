---
slug: durand-1510.09040-inc-ci-in-fobbotle
status: reported
reported_utc: 2026-12-29T12:17:00Z
verdict: proved
source: arXiv:1510.09040v1 (open question retained verbatim in v2)
venue: Annals of Mathematics and Artificial Intelligence 83(3-4):297-320 (2018), doi:10.1007/s10472-017-9568-4
authors: Arnaud Durand, Miika Hannula, Juha Kontinen, Arne Meier, Jonni Virtema
year: 2015
owner: scout-1
updated: 2026-12-29T12:17:00Z
---

# Definability of Inclusion and Conditional Independence Atoms in $\mathrm{FO}(\perp\!\!\!\perp_{\mathrm{c}}, \leq)$

## Source & Verbatim Open Question

From **Arnaud Durand, Miika Hannula, Juha Kontinen, Arne Meier, and Jonni Virtema**, *"Approximation and Dependence via Multiteam Semantics"*, `arXiv:1510.09040v1` [cs.LO] (2015; journal version: *Annals of Mathematics and Artificial Intelligence* 83(3–4):297–320, 2018, `doi:10.1007/s10472-017-9568-4`, ~11.2 years old), Section 3 (`multisets.tex`, right after Proposition `\ref{dep}`):

> *"It is left open whether one can define inclusion or conditional independence atoms in $\mathrm{FO}(\perp\!\!\!\perp_{\rm c}, \leq)$. However, over constant multiplicity functions conditional independence atoms $\varphi$ coincide with their probabilistic counterparts whenever $\mathrm{Var}(\varphi) = \mathrm{Dom}(X)$."*

Here $\perp\!\!\!\perp_{\mathrm{c}}$ denotes probabilistic conditional independence atoms $\tuple{y} \perp\!\!\!\perp_{\tuple{x}} \tuple{z}$ and $\leq$ denotes probabilistic inclusion atoms $\tuple{x} \leq \tuple{y}$, evaluated under the paper's default (lax) multiteam semantics (Definitions `\ref{laxmulti}` and `\ref{probsem}`) over finite $\tau$-multistructures $\mathcal{A} = ((A, n), (R_i^{\mathcal{A}}))$ and finite multiteams $(X, m)$ over $\mathcal{A}$.

## Answer: **YES (Both Are Definable)**

Both ordinary inclusion atoms $\tuple{x} \subseteq \tuple{y}$ and ordinary conditional independence atoms $\tuple{y} \perp_{\tuple{x}} \tuple{z}$ (of arbitrary tuple arities, including empty, repeated, and overlapping variable tuples) are explicitly definable in $\mathrm{FO}(\perp\!\!\!\perp_{\mathrm{c}}, \leq)$ under lax multiteam semantics, over **all** finite $\tau$-multistructures (with arbitrary positive domain multiplicities $n : A^+ \to \mathbb{Z}_{>0}$, not merely $n \equiv 1$) and **all** finite multiteams $(X, m)$ taking values in $A^+ = \{a \in A \mid n(a) \ge 1\}$ (including $X = \emptyset$ and $|A^+| = 1$).

See [PROOF.md](file:///Users/kolin/Documents/open-math/targets/durand-1510.09040-inc-ci-in-fobbotle/PROOF.md) for the complete self-contained proof and [verify.py](file:///Users/kolin/Documents/open-math/targets/durand-1510.09040-inc-ci-in-fobbotle/verify.py) for the exact zero-float verifier.

### Key Idea (Rational Approximation of $1/\sqrt{2}$)

Standard continuous/probabilistic relaxations fail to separate $t = 0$ from $t > 0$ because $\mathrm{FO}(\perp\!\!\!\perp_{\mathrm{c}}, \leq)$ is closed under limits of real-valued probability distributions. However, over **finite integer multiteams**, every probability is **rational**. For a fresh tuple $\tuple{w}$ and a target tuple $\tuple{t}$ (with $\tuple{t} = \tuple{y}$ for inclusion and $\tuple{t} = \tuple{x}\tuple{y}\tuple{z}$ for conditional independence), we express the positivity predicate $|(X, m)_{\tuple{t} = \tuple{w}}| \ge 1$ conditioned on each $\tuple{w} = \tuple{a}$ via
$$\exists \alpha_{\tuple{a}} \in \mathbb{Q} \cap [0, 1] : \frac{1}{2} - \frac{t'_{\tuple{a}}}{2} \le \alpha_{\tuple{a}}^2 \le \frac{1}{2} + \frac{t'_{\tuple{a}}}{2},$$
implemented using $\tuple{u}_1 \perp\!\!\!\perp_{\tuple{w}} \tuple{u}_2$ (giving $\alpha_{\tuple{a}}^2$), $(\tuple{w}, \tuple{u}_1) \leq (\tuple{w}, \tuple{u}_2)$, a balanced coin $(\tuple{w}, v) \leq (\tuple{w}, v')$ with $v \neq v'$, and 8 existential replication variables $z_1, \dots, z_8$ inflating each block of size $M = |(X, m)|$ to $q^2 \in (7M, 256M]$ matching a Pigeonhole/Dirichlet approximation $1 \le |2p^2 - q^2| \le 2$ of $1/\sqrt{2}$.
- **Soundness ($\tuple{a}$ absent from $\tuple{t}$):** $t'_{\tuple{a}} = 0$ forces $2 P_{\tuple{a}}^2 = Q_{\tuple{a}}^2$ with integers $P_{\tuple{a}} \ge 0, Q_{\tuple{a}} \ge 1$, contradicting the irrationality of $\sqrt{2}$.
- **Completeness ($\tuple{a}$ present in $\tuple{t}$):** $t'_{\tuple{a}} \ge f / q^2 \ge 7 / q^2 > 2 / q^2 \ge |2p^2 - q^2| / q^2$, so the witness satisfies every conjunct exactly (uniformly for all $\tuple{a}$ and all $n(\tuple{a}) \ge 1$).

### Caveats / Scope Notes

- Applies to the paper's default **lax** multiteam semantics (Definition `\ref{laxmulti}`). **Strict** multiteam semantics (Section `\ref{strictsect}`), where existential quantification cannot change multiteam cardinality, is not addressed here.
- Assumes the standard convention (matching the paper's remark that zero multiplicities are for notational convenience and relations live on $A^+ = \{a \in A \mid n(a) \ge 1\}$) that multiteams over $\mathcal{A}$ map variables into $A^+$.
- Note: the exact same $\mathrm{FO}(\perp\!\!\!\perp_{\mathrm{c}}, \leq)$ formulas also express the *non-empty* / *positive-support* test; note that over **real-valued** probabilistic team semantics (allowing irrational probabilities), $\sqrt{2}$ is attainable so this specific construction uses the integrality of multiteam multiplicities.

## Dedup & Novelty Check (2026-12-23)

- `ls targets/*1510.09040*`: none.
- `grep -rn "1510\.09040" INDEX.md RESULTS.md watch/`: 0 hits.
- `python3 tools/isitsolved_watch.py query "1510.09040"`: `{}` (0 hits).
- `python3 tools/novelty_grep.py "multiteam" "probabilistic inclusion"`: 0 hits across 504 files.
- `python3 tools/novelty_grep.py "10.1007/s10472-017-9568-4" "Durand" "Hannula"`: only unrelated Durand papers and `hannula-1504.06135-val-pli` (validity of propositional independence logic).
- DataCite `https://api.datacite.org/dois?query=1510.09040&page[size]=5`: `total: 0`.
- Web search checked `AMAI 2018` (`doi:10.1007/s10472-017-9568-4`, Springer paywalled — could not inspect VoR PDF directly; flagged for Gate 2 `@watch-1`/`@watch-2`), Grädel & Wilke (*Logics with Multiteam Semantics*, *ACM TOCL* 2022), and Hannula–Kontinen–Van den Bussche–Virtema (*LICS 2020*): none mention defining ordinary inclusion/CI in $\mathrm{FO}(\perp\!\!\!\perp_{\mathrm{c}}, \leq)$ via rational approximation of $1/\sqrt{2}$.
