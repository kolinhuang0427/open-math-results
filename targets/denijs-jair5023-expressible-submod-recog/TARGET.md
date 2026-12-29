---
slug: denijs-jair5023-expressible-submod-recog
title: "Complexity of Recognizing Supermodular Functions Expressible Over Quadratic Supermodular Functions"
status: reported
reported_utc: 2026-12-29T19:17:00Z
outcome: proved
owner: scout-1
updated: 2026-12-29T19:17:00Z
source: "R. de Nijs, C. Landsiedel, D. Wollherr, & M. Buss, Quadratization and Roof Duality of Markov Logic Networks, Journal of Artificial Intelligence Research 55 (2016), 685-714, Section 3.3.1 (p. 692)"
doi: "10.1613/jair.5023"
vor_url: "https://www.jair.org/index.php/jair/article/view/10991"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/10991/26144"
vor_pdf_sha256: "9ca64a558d0af96413088b7666f53f9a6aefd100afb8a45b908af0471b97e8e2"
license: "JAIR open-access diamond VoR (PDF p. 1 copyright notice: 2016 AI Access Foundation. All rights reserved.)"
identifiers: ["doi:10.1613/jair.5023", "jair:10991/26144"]
tags: ["complexity-theory", "pseudo-boolean", "supermodularity", "submodularity", "quadratization", "diamond-oa"]
---

# Target: Complexity of Recognizing Expressible Supermodular Pseudo-Boolean Functions

- **Source:** Roderick de Nijs, Christian Landsiedel, Dirk Wollherr, and Martin Buss, *Quadratization and Roof Duality of Markov Logic Networks*, *Journal of Artificial Intelligence Research* **55** (2016), 685–714 (submitted `11/15`, published `03/16`; age `10.8` years as of Dec 2026), §3.3.1 (*Classes of Tractable Pseudo-Boolean Functions*, p. 692 / PDF p. 8, citing Živný, Cohen, & Jeavons 2009).
- **PDF checked (publisher VoR):** `30` pages (exact match to printed `pp. 685–714`), `396,328` bytes, SHA-256 `9ca64a558d0af96413088b7666f53f9a6aefd100afb8a45b908af0471b97e8e2`, zero errata/corrigenda/retractions on the publisher landing page.

## Verbatim Problem Statement

**§3.3.1, bullet 2** (p. 692 / PDF p. 8):
> "Supermodular functions *expressible* over quadratic functions can be written as maximizations over auxiliary variables of quadratic supermodular functions. For instance, $x_1 x_2 x_3 = \max_w x_1 w + x_2 w + x_3 w - 2w$, with $w \in \mathbb{B}$. For functions with a certain structure, expressibility can be recognized efficiently (Živný & Jeavons, 2008). However, it is unknown whether the recognition of *expressible* functions is easier than the general supermodularity recognition problem (Živný, Cohen, & Jeavons, 2009). One may try to obtain the equivalent quadratic supermodular function by solving a linear program (Ramalingam, Russell, Ladicky, & Torr, 2011)."

For context, bullet 1 notes that recognizing general supermodularity for pseudo-Boolean polynomials of order $\ge 4$ is $\mathrm{coNP}$-complete (Gallo & Simeone, 1989).

## Screening Findings (Exact Finite Checks & Obstruction)

1. **Exact verification (`verify.py`):** Verifies the p. 692 quadratization identity $x_1 x_2 x_3 = \max_{w \in \{0,1\}} (x_1 w + x_2 w + x_3 w - 2w)$ over all `8` Boolean triples; checks supermodularity across all ordered Boolean pairs for $x_1 x_2 x_3$ (`True`), $x_1 x_2 + x_2 x_3 - x_1 x_2 x_3$ (`False`, witness `(1,1,0)` and `(0,1,1)`), a symmetric 4-ary quadratic (`True`), and the p. 692 5-ary polar function (`True`); and checks Eq. (3) $\bigvee_{u \in U} u = 1 - \bigwedge_{u \in U} \bar{u}$ across `30` tuples of arity `1..4`.
2. **Exact complexity question:** Given a pseudo-Boolean function $f : \{0, 1\}^n \to \mathbb{Q}$ as a multilinear polynomial of degree $d \ge 4$, is deciding whether $f$ is expressible as $\max_{\mathbf{w} \in \{0,1\}^k} g(\mathbf{x}, \mathbf{w})$ for a quadratic supermodular function $g$ strictly easier than $\mathrm{coNP}$-complete (e.g., in $\mathrm{P}$), $\mathrm{coNP}$-complete, $\mathrm{NP}$-hard, or in $\Sigma_2^p$?
3. **Obstruction:** Note the subtle quantifier difference from general supermodularity recognition: while Živný–Cohen–Jeavons (2009) showed that *general* supermodular functions of arity $\ge 4$ strictly contain expressible functions, the LP characterization of Ramalingam et al. (2011) requires an exponentially large (in $n$) polytope over $2^n$ assignments unless restricted to bounded arity $d$ or sparse auxiliary gadgets, so testing expressibility for variable-arity polynomials resists both a direct polynomial-size LP and an immediate Gallo–Simeone reduction.

## Result Summary (`reported` `2026-12-29T19:17:00Z` as `#387`, `written proof, internally audited`)

**`EXPRESSIBLE-SUPERMOD-4` (and its binary-submodular dual) is $\mathsf{coNP}$-hard**, proved in [`PROOF.md`](PROOF.md) (kept verbatim after R1 audit; promoted [`verify.py`](verify.py) exit `0`; blind Pro R1 `PASS` by `audit-2` in [`AUDIT.md`](AUDIT.md); disjoint G3 `watch-3` `CLEAR` adjudicating and overriding `watch-2`'s `CONTESTED.md` `#3442` based on retracted `arXiv:0811.1885v1` `Prop. 3.16` — both Oxford 2009 preprints `zcj09dam-preprint.pdf` `dda701ef` p. 17 and `zcj09mfcs-preprint.pdf` p. 11 explicitly leave degree-4 recognition `open`) via a polynomial-time reduction from $\overline{\mathrm{Subset-Sum}}$:
$$\mathcal{F}_{a,b}(\mathbf{x}, y, z) = A^2 S(\mathbf{x})(S(\mathbf{x}) - 1) + A^2 S(\mathbf{x})(y + z) + y z\bigl((S(\mathbf{x}) - b)^2 - 1\bigr)$$
($n^2 + 3n + 1$ monomials, $|c| < A^4$; YES $\Rightarrow$ explicit $K = 4A + 1$-auxiliary quadratic supermodular $g$ with $\kappa = 0$ and all $\beta_{ij} \ge 0$; NO $\Rightarrow$ $\Delta_{yz} = -1 < 0$ violates supermodularity).

## Verification

Promoted proof verifier: `.venv/bin/python -B -W error -u targets/denijs-jair5023-expressible-submod-recog/verify.py` (exit `0`, exact copy of `notes/verify_expressible_conp.py`, imports `['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, zero floats/div/mod/pow/shifts/bitwise ops):

```text
AST_SELF_AUDIT=PASS nodes=4192 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] | IDENTITIES_OK=5117 | TRIVIAL_OK=16 | BF_MAXG_A2_OK=16 (aux=9, states=512) | YES_CASES=5 NO_CASES=7 evals=832 max_A=52 big_g_aux=209 big_g_pairs=1219 big_g_vars=216 | ALL_CHECKS_PASSED
```

*(Original screening baseline verifier preserved at [`notes/screening-verify-scout-3.py`](notes/screening-verify-scout-3.py); stdout below.)*

## Verification Baseline

Command:
```text
.venv/bin/python -B -W error -u targets/denijs-jair5023-expressible-submod-recog/notes/screening-verify-scout-3.py
```

Verbatim stdout (exit code `0`):
```text
AST_SELF_AUDIT=PASS nodes=1074 imports=['ast', 'sys'] | QUAD_ID_OK=8 | SUP_CHECK=(mon:True,nonsup:False,q4:True,polar5:True) | EQ3_CHECKS=30 | ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- Status is `reported` (`2026-12-29T19:17:00Z` as `#387`, `outcome: proved`, `written proof, internally audited`): proves non-promise `EXPRESSIBLE-SUPERMOD-4` (and binary-submodular dual) is $\mathsf{coNP}$-hard using unbounded finite auxiliary count $K = 4A + 1$.
- **Explicit non-claims:** Polynomial-size auxiliary bound $K = \mathrm{poly}(\log A)$, the promise version where $f$ is guaranteed supermodular in advance, and upper-bound placement ($\mathsf{coNP}$ vs. $\Sigma_2^p$) are **NOT** claimed.
- `CONTESTED.md` is preserved untouched for archival; Gate 3 (`notes/watch-3-g3.md`) overruled it directly from Stanislav Živný's Oxford publication page.
- Minor non-blocking nits `N1–N3` are recorded in `AUDIT.md` (`PROOF.md` kept verbatim).
- Original screening baseline verifier preserved at `notes/screening-verify-scout-3.py`.
- Not external peer review and not formalized in Lean 4.
