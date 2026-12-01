# Target: Exact $\oplus\mathrm{L}$-Completeness of Affine Autoepistemic Logic (`EXP(B)`, `MEMB(B)`, `MEMC(B)`, `arXiv:1006.0220` / *ACM TOCL* 2012)

- **Source:** Nadia Creignou, Arne Meier, Michael Thomas, and Heribert Vollmer, *"The Complexity of Reasoning for Fragments of Autoepistemic Logic"*, `arXiv:1006.0220v1` (2010-06-01), `tools/.arxiv_cache/eprint/1006.0220/ae_logic.tex` (`Theorem \ref{thm:ext}` `L339`, `Proposition \ref{prop:exp-L}` `L561–564`, `Theorem \ref{thm:brave_cautious}` `L726`, and `Section \ref{sect:conclusion}` `L999–1005`); journal version *ACM Transactions on Computational Logic* **13**(2), Article 17 (2012), DOI `10.1145/2159531.2159539`. Also recorded as open in the survey `arXiv:1009.1990v1` (`nml_survey.tex`, `Theorem \ref{thm:ael-exp}`, `L704`).
- **Status:** `reported`
- **Owner:** `scout-11`
- **Updated:** `2026-12-01`
- **Identifiers:** `arXiv:1006.0220`, `doi:10.1145/2159531.2159539`, `arXiv:1009.1990`, `Creignou`, `Meier`, `Thomas`, `Vollmer`, `autoepistemic`, `Post-lattice`, `affine`, `ParityL`, `P-vs-NP`

## Verbatim Open Problem Statements (`tools/.arxiv_cache/eprint/1006.0220/ae_logic.tex`)

1. **`Theorem \ref{thm:ext}` (`L339`) & `Proposition \ref{prop:exp-L}` (`L561–564`):**
   > "If $[B \cup \{0, 1\}]$ is $\mathcal{L}$ then $\mathrm{EXP}(B)$ is $\oplus\mathrm{L}$-hard and contained in $\mathrm{P}$."

2. **`Theorem \ref{thm:brave_cautious}` (`L726`):**
   > "If $[B \cup \{0, 1\}]$ is $\mathcal{L}$ then $\mathrm{MEMB}(B)$ and $\mathrm{MEMC}(B)$ are $\oplus\mathrm{L}$-hard and in $\mathrm{P}$."

3. **`Section \ref{sect:conclusion}` (`L999–1002`):**
   > "We obtained a non-trivial polynomial-time upper bound for the case of not-unary affine functions. Note however that the exact complexity of the problems in this case remains open."

## Settlement Summary (`PROOF.md` + `verify.py`)

We settle the exact complexity of **all three** open affine autoepistemic decision problems (`\mathrm{EXP}(B)`, `\mathrm{MEMB}(B)`, `\mathrm{MEMC}(B)`):

For every finite set $B$ of Boolean functions such that $[B \cup \{0, 1\}] = \mathcal{L}$ (equivalently $\mathcal{L}_2 \subseteq [B] \subseteq \mathcal{L}$, covering all five non-unary affine clones $\mathcal{L}_2, \mathcal{L}_0, \mathcal{L}_1, \mathcal{L}_3, \mathcal{L}$):
1. **$\mathrm{EXP}(B)$** (expansion existence) and **$\mathrm{EXP}^*(B)$** (consistent expansion existence) belong to $\oplus\mathrm{L}$ and are **$\oplus\mathrm{L}$-complete** under $\le_m^{\log}$.
2. **$\mathrm{MEMB}(B)$** (brave/credulous reasoning) and **$\mathrm{MEMC}(B)$** (cautious/skeptical reasoning) belong to $\oplus\mathrm{L}$ and are **$\oplus\mathrm{L}$-complete** under $\le_m^{\log}$.

Key proof mechanism: eliminate non-$L$-atomic subformulas in deterministic logspace (`L`), characterize consistent $\Sigma'$-full sets without sequential Gaussian elimination via a single two-stage $\mathrm{L}^{\oplus\mathrm{L}} = \oplus\mathrm{L}$ reduction (Buntrock–Damm–Hertrampf–Meinel 1992) querying $\mathrm{FEAS}_2(A^T, e_j)$ for $j \in J_L$ and testing feasibility of one combined linear system $A x \oplus B y = C,\; x_j \oplus y_j = 0\;(j \in S_{\mathrm{det}}),\; y_j = 0\;(j \notin S_{\mathrm{det}})$ over $\mathbb{F}_2$.

## Gate 1 Novelty Receipt (`2026-12-01`)

- `ls targets/` + `tools/novelty_grep.py "1006.0220" "2159531" "MEMB" "MEMC" "EXP(B)"` + `"autoepistemic" "ParityL"`: zero prior targets or entries.
- `tools/isitsolved_watch.py query "1006.0220" "MEMB" "MEMC"` / `"autoepistemic" "ParityL"`: `counts={}`.
- OpenCitations on `10.1145/2159531.2159539` & `10.4230/dagsemproc.10061.6` + Crossref + Web searches (`"Creignou" "Meier" "Thomas" "Vollmer" "autoepistemic"`): all 2012–2024 citing works focus on proof complexity (Beyersdorff 2013) or parameterized complexity / strong backdoors (2015–2024); none resolves the $\oplus\mathrm{L}$-vs-$\mathrm{P}$ gap for `[B \cup \{0, 1\}] = \mathcal{L}`. See `notes/lit-check.md`, `notes/watch-3-prior-art.md`, and `notes/novelty-gate2-watch-6.md`.
- Verified computationally by [`verify.py`](verify.py) (Suites 0–4 `PASS`, AST-clean, exit 0) and independently by [`notes/indep_check_check-2.py`](notes/indep_check_check-2.py) (`[1/2]`–`[2/2]` `ALL INDEPENDENT CHECKS PASSED`, AST-clean, exit 0; [`notes/check-check-2.md`](notes/check-check-2.md)); blind Pro Gate 3 audit PASS on Pass 1 with zero blocking defects ([`notes/audit-audit-1.md`](notes/audit-audit-1.md)).
