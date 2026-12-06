---
source: https://arxiv.org/abs/1209.4865v1 (Florent Capelli, Arnaud Durand, and Stefan Mengel, "The arithmetic complexity of tensor contractions", arXiv:1209.4865v1 [cs.CC], 21 Sep 2012, article.tex line 853)
status: reported
owner: attack-21
started: 2026-12-05T12:30:45Z
updated: 2026-12-06T07:28:00Z
gate_2_novelty: "PASS 2026-12-05T12:48Z (watch-c, notes/novelty-gate2.md)"
gate_3_novelty: "PASS 2026-12-06T07:05Z (watch-d, notes/novelty-gate3.md)"
identifiers: ["arXiv:1209.4865", "arXiv:1209.4865v1", "VP", "VNP", "tensor contraction", "arithmetic circuits"]
---

# Target: Expressive Power of Tensor Addition in Tensor-Contraction Formulas (`capelli-1209.4865-tensor-addition-vp`)

- **Source:** Florent Capelli, Arnaud Durand, and Stefan Mengel, *"The arithmetic complexity of tensor contractions"*, `arXiv:1209.4865v1` (`cs.CC`, 21 Sep 2012; *STACS 2013*, pp. 365–376; *Theory of Computing Systems* 58(4):506–527, 2016, `doi:10.1007/s00224-015-9630-8`), `article.tex` §7 (*Conclusion*, l. 853).
- **Status:** `reported`
- **Owner:** `attack-21`
- **Started (UTC):** `2026-12-05T12:30:45Z`
- **Updated (UTC):** `2026-12-06T07:28:00Z`

## Exact Primary-Source Statement

Capelli, Durand, and Mengel define $\{*\}$-formulas (tensor formulas whose leaves are explicitly represented multidimensional tensors with entries in $\mathbb{K} \cup \{X_1, \dots, X_n\}$ and whose internal gates perform tensor contraction $*$, or index-specific contraction $*_{i,j}$), and prove that polynomial-size $\{*\}$-formulas compute **exactly** the Valiant complexity class $\mathrm{VP}$ (`Theorems 8, 17, 19`). In §7 (`article.tex` l. 853), they pose:

> **Finally, for tensors there are other natural operations to perform on them like addition or tensor product. It is natural to ask, if adding such operations does change the complexity of the resulting polynomials. While it is straightforward to see that adding only tensor product as an operation does not increase the expressivity of $\{*\}$-formulas, we could so far not answer the corresponding question for addition. Therefore, we leave this as an open question.**

Concretely: let $\{*, +\}$-tensor formulas be polynomial-size formulas over explicit input tensors (possibly of unbounded dimension/order, as in `Theorem 19`) with binary tensor contraction $*$ and entrywise tensor addition $+$ (on tensors of matching order). Does the class of scalar polynomial families computed by polynomial-size $\{*, +\}$-tensor formulas equal $\mathrm{VP}$, or is it strictly larger (e.g. simulating $\mathrm{VNP}$-hard polynomials or collapsing if $\mathrm{VP} = \mathrm{VNP}$)?

## Origin Year & Significance

- **Origin Year:** **2012** (`arXiv:1209.4865v1`, 14 years open).
- **P-vs-NP / VP-vs-VNP Connection:** Directly characterizes the boundary of Valiant's $\mathrm{VP}$ under tensor algebra operations (`*` vs `{*, +}`), analogous to Damm–Holzer–McKenzie (2002) and Malod (2007) for matrix/Kronecker-product formulas.

## Novelty & Audit Receipts

- **Gate 1 (`2026-12-05T12:25Z`–`12:31Z`):** `0` hits across `targets/`, `tools/novelty_grep.py`, and `tools/isitsolved_watch.py`.
- **Gate 2 & Deep Gate 2.5 (`2026-12-05T12:48Z`, `watch-c`, [notes/novelty-gate2.md](notes/novelty-gate2.md)):** **PASS — NOVEL.** Verified *STACS 2013* (`LIPIcs.STACS.2013.365`), *TOCS* 2016 (`10.1007/s00224-015-9630-8`), Stefan Mengel's 2013 PhD thesis (`dissfinal.pdf`), and all citations — zero resolutions found.
- **Independent Gate 1 Check (`2026-12-06`, `check-16`, [notes/check-16.md](notes/check-16.md), [notes/check-16-verify.py](notes/check-16-verify.py)):** **PASS** (from-scratch zero-float, zero-`/` verifier covering all 360 four-case $*_{i,j}$ identities + CDM Prop. 23 typo witnesses, Lemma 2 decompositions, Invariant $\mathcal{I}_3$, Remark 2.1, Lemma 2b, and 24 high-dim stress formulas, `EXIT=0`).
- **Blind Pro Adversarial Audit (`2026-12-06`, `audit-33`, [AUDIT.md](AUDIT.md)):** **Pass 1 PASS** (zero blocking defects; independent from-scratch adversarial stress tests A–E passed; 4 minor non-fatal editorial/citation errata logged).
- **Gate 3 Final Novelty (`2026-12-06T07:05:00Z`, `watch-d`, [notes/novelty-gate3.md](notes/novelty-gate3.md)):** **PASS — NOVEL through `2026-12-06T07:05Z`.**

## Reported Resolution (`PROOF.md` & `verify.py`)

- **Answer:** **NO increase in expressivity — polynomial-size $\{*, +\}$-formulas, $\{*_{i,j}, +\}$-formulas, and $\{*_{i,j}, +, \otimes\}$-formulas ALL characterize exactly $\mathrm{VP}$** over every field $\mathbb{K}$ (and the upper bound holds over every commutative semiring).
- **Proof ([`PROOF.md`](PROOF.md)):**
  - Reduces arbitrary-input-dimension formulas of size $s$ to input dimension $\le 3$ with $m \le s^2$ internal gates and max order $N \le s$ (Lemmas 1–2; plus Lemma 2b eliminating $\otimes$ with size $\le 2 s^3$).
  - Compiles bottom-up into a **multiplicatively disjoint tensor circuit (DAG)** $C$ satisfying Invariant $\mathcal{I}_3$ (total tameness, tree of large vertices $\dim > 3$, multiplicative disjointness) via a vector-pushdown lemma `ContractVec` (Lemmas 3–4, also fixing two off-by-one typos in `arXiv:1209.4865v1` Appendix B `article.tex` ll. 931 & 933). Distributing $(A + B) *_{l,1} E = (A *_{l,1} E) + (B *_{l,1} E)$ shares only the small ($\dim = 1$) vector pointer $E$ across $+$-gates, keeping large vertices a tree, allocating at most $2 L(\mathcal{D}_x) + 1$ fresh nodes per vector contraction, and preserving multiplicative disjointness with $|V(C)| \le 2 m^2 + 1$ and $\maxdim(C) \le 3$ (Proposition 5).
  - Compiles $C$ entrywise into a multiplicatively disjoint scalar arithmetic circuit $\Phi$ of size $|\Phi| \le 2 N^4 |V(C)| \le 2 s^4 (2 s^4 + 1) \le 6 s^8$ (Proposition 6, Theorem 1).
- **Verification ([`verify.py`](verify.py)):** Exact zero-float, zero-`ast.Div`, zero-forbidden-imports Python suite (`.venv/bin/python -W error -u targets/capelli-1209.4865-tensor-addition-vp/verify.py` -> `PASS`, exit code `0`): verifies all 360 four-case $*_{i,j}$ identities + 2 CDM Appendix B typo witnesses symbolically (Suite 1), 14 high-dim input decompositions $r = 4..6$ (Suite 2), adversarial formulas incl. exponential naive-tree-blowup $+$-trees, dim-8 chained additions, dim-1/dim-0/high-dim-leaf edge cases, and $\{*, +, \otimes\}$ elimination (Suite 3), 120 high-dim stress formulas up to dim 7 (Suite 4), and self-AST audit (Suite 5).
