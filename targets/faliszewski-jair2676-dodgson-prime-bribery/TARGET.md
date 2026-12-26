---
status: reported
outcome: disproved
owner: scout-3
updated: "2026-12-26T10:57:00Z"
title: "How Hard Is Bribery in Elections? — Dodgson' bribery conjecture"
authors: "Piotr Faliszewski, Edith Hemaspaandra, Lane A. Hemaspaandra"
venue: "Journal of Artificial Intelligence Research 35 (2009), pp. 485-532"
year: 2009
source: "Faliszewski, Hemaspaandra, & Hemaspaandra, JAIR 35 (2009), pp. 485-532, Sec. 5 p. 526"
identifiers: ["doi:10.1613/jair.2676", "jair:10614", "arXiv:cs/0608081"]
vor_url: "https://jair.org/index.php/jair/article/view/10614"
pdf_url: "https://jair.org/index.php/jair/article/download/10614/25385"
primary_sha256: "e12b3250cffd15a8be665641c2ebb586a8d3e48f1f7b14c50232bd22d70cd1be"
location: "Section 5, p. 526 (PDF p. 42); definition p. 525 (PDF p. 41)"
---

# `Dodgson'` Bribery Conjecture — Faliszewski, Hemaspaandra, & Hemaspaandra (*JAIR* 35, 2009)

## Problem Statement (Verbatim)

Definition of $\mathrm{Dodgson}'$ (*JAIR* **35**, 2009, §5, p. 525 / PDF p. 41):

> "Instead of counting how many switches are needed to make a given candidate the Condorcet winner, we count how many bribes (where each bribe is a complete overwrite, at unit cost, of one voter’s preference list) suffice to guarantee such an outcome. We call this election system Dodgson′."

Conjecture (*JAIR* **35**, 2009, §5, p. 526 / PDF p. 42):

> "Note that even though computing Dodgson′ winners for a fixed number of candidates is a polynomial-time procedure, this does not immediately imply that the bribery problem is easy for Dodgson′, and we conjecture that it is not."

## Result Summary

**Disproved.** Full proof in `PROOF.md`:

- **Theorem 1:** $\mathrm{Dodgson}'\text{-}\{\text{succinct}\}\text{-bribery}$ (both non-unique winner, $\delta = 1$, and unique winner, $\delta = 0$, with voter multiplicities and budget encoded in binary) is solvable in time $H(m) \cdot \mathrm{poly}(\log(S + 1))$ for a computable function $H$, where $m = |C|$ and $S$ is the total number of voters. In particular, it is in $\mathrm{FPT}$ parameterized by $m$, and in $\mathrm{P}$ for every fixed $m$, refuting the conjecture of Faliszewski, Hemaspaandra, and Hemaspaandra (2009, p. 526).
- **Method:** Monotonicity lets every overwritten ballot in $\mathrm{score}'(c, n)$ be redirected to a single fixed ranking $\pi_c^*$ with $c$ ranked first (Lemma 1), yielding a linear certificate $\mathrm{cert}'(c, n, y, t)$. Introducing a single existential threshold variable $t \in [0, S]$ reduces the bribery question to an $\exists\forall$ sentence in extended Presburger arithmetic with $n = (m!)^2 + 2(m!) + 1$ bounded variables, $\mathrm{poly}(m!)$ literals, variable coefficients in $\{-2, -1, 0, 1, 2\}$, and constants bounded by $S + 2$. A self-contained bounded Cooper quantifier elimination lemma (Lemma 2) decides this sentence in time $H(m) \cdot \mathrm{poly}(\log(S + 1))$, completely avoiding Kannan's Partitioning Theorem.
- **Corollary 1:** The exact same reduction puts both $\mathrm{Dodgson}\text{-}\{\text{succinct}\}\text{-bribery}$ and $\mathrm{Young}\text{-}\{\text{succinct}\}\text{-bribery}$ (non-unique and unique winner variants, including the $\mathrm{Young}$ score $\infty$ tie case) in $\mathrm{FPT}$ parameterized by $m$, and hence in $\mathrm{P}$ for every fixed $m$.
- **Remarks:** Remark 1 gives an independent fixed-$m$ $\mathrm{P}$ proof using Barvinok–Woods (2003, *J. Amer. Math. Soc.* **16**(4), pp. 957–979, Thms. 1.7, 2.6, 3.1, 3.6, Cor. 3.7). Remark 2 proves the elementary $m = 3$ closed form $\mathrm{score}'(c, n) = \max(d_a, d_b, d_a + d_b - B_c)$, yielding a direct finite disjunction of Lenstra ILPs at $m = 3$.

## Verification

Pure-integer, zero-float verifier (`verify.py`, AST-audited to forbid floats, `/`, `//`, `%`, `**`, `pow`, shifts, and bitwise ops):

```text
Command: .venv/bin/python -B -W error -u targets/faliszewski-jair2676-dodgson-prime-bribery/verify.py
Exit code: 0 (0.133s)
DODGSON_PRIME_OK arb3=81 closed_m3=900 mat_xcheck=9 quant3=306 arb4=8 score4=16
COOPER_OK form_a=56 form_b=42
COROLLARY1_OK dodgson_bfs=18 young_checks=18 young_inf_seen=3 young_logic=18
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- This proof has **not** been externally peer-reviewed and has **not** been formalized in Lean 4 or another proof assistant.
- Theorem 1 covers unweighted, unit-cost $\mathrm{Dodgson}'\text{-}\{\text{succinct}\}\text{-bribery}$ (both binary-multiplicity succinct and nonsuccinct representations, non-unique and unique winner). Nonsuccinct fixed-$m$ $\mathrm{Dodgson}'\text{-bribery}$ and $\mathrm{Dodgson}'\text{-\$bribery}$ also admit direct brute-force plus Theorem 5.7 algorithms analogously to FHH09 Theorem 5.6. Priced $\mathrm{Dodgson}'\text{-succinct-\$bribery}$ with unboundedly many distinct voter prices per preference order (and weighted variants) is outside the fixed-dimension formulation and is **not** claimed here.
- No polynomial dependence on the number of candidates $m$ is claimed; the computable prefactor $H(m)$ from repeated Cooper quantifier elimination grows faster than elementary-exponentially in $m$ (or doubly-to-triply-exponentially under refined elimination bounds), and the problem with unbounded $m$ is not addressed.
- Bounded Cooper quantifier elimination is classical (Cooper 1972; analyzed in Oppen 1978 and Koutecký–Talmon *AAAI 2021*, Theorem 2.2, whose Lemma 2.3 omits the $\mathrm{poly}(\log \beta)$ bit-complexity factor included explicitly in our Lemma 2). Barvinok–Woods (2003) provides an independent fixed-dimension $\mathrm{P}$ tool without KPT. Our contribution is applying these tools to settle the FHH09 (p. 526) $\mathrm{Dodgson}'$ bribery conjecture (and Corollary 1).
- The `verify.py` script checks small finite instances (`m = 3, 4`) and two-variable Cooper elimination steps; it is a sanity check and does not replace the general proof in `PROOF.md`.
