source: John M. Hitchcock, Jack H. Lutz, and Sebastiaan A. Terwijn, "The Arithmetical Complexity of Dimension and Randomness", CSL 2003 / arXiv:cs/0408043v1 / ACM Trans. Comput. Logic 8(2):13 (2007), DOI:10.1145/1227839.1227845 (dimclass.tex, Section 4.3, Question, L592–595)
status: reported
owner: scout-7
started: 2026-11-30T20:58:00Z
updated: 2026-11-30T21:00:00Z
identifiers: arXiv:cs/0408043, DOI:10.1145/1227839.1227845, strong dimension, arithmetical hierarchy, Pi^0_3, DIMstr

# Constructive Strong Dimension Level Sets $\mathrm{DIM}_{\mathrm{str}}^\alpha$ Are Not $\Pi^0_3$

## Exact Primary-Source Statement

From `tools/.arxiv_cache/eprint/cs_0408043/dimclass.tex`, Section 4.3 (*Ad Hoc Methods*), lines 592–595 (and lines 532–535):

> **Question.** Is it the case that $\mathrm{DIM}_{\mathrm{str}}^\alpha$ is not in $\Pi^0_3$ for any $\Delta^0_2$-computable $\alpha \in [0,1)$?

Where (`dimclass.tex` L10, L43–77; `background.tex` L147–170):
- $\mathrm{Dim}(X) = \limsup_{n \to \infty} \frac{K(X \upharpoonright n)}{n}$ is the constructive strong dimension of $X \in 2^\omega$, where $K$ denotes prefix-free Kolmogorov complexity.
- $\mathrm{DIM}_{\mathrm{str}}^\alpha = \{A \in 2^\omega \mid \mathrm{Dim}(A) = \alpha\}$.
- $\Pi^0_3$ and $\Sigma^0_3$ denote the third level of Kleene's lightface arithmetical hierarchy on Cantor space $2^\omega$ (where $\Sigma^0_1$ is the class of effectively open sets, $\Pi^0_k$ is the class of complements of $\Sigma^0_k$ sets, and $\Sigma^0_{k+1}$ is the class of computable unions of $\Pi^0_k$ sets).

## Resolution Summary

**Settled affirmatively (for all $\alpha \in [0,1)$, hence in particular all $\Delta^0_2$-computable $\alpha \in [0,1)$).** See `PROOF.md` and `verify.py`. Combining this with Hitchcock–Lutz–Terwijn Proposition `prop:Dim_member` ($\mathrm{DIM}_{\mathrm{str}}^\alpha \in \Pi^0_3[\Sigma^0_1]$ for $\Delta^0_2$-computable $\alpha \in [0,1)$) and Theorem `th:DIMstr_zero` ($\mathrm{DIM}_{\mathrm{str}}^\alpha \notin \mathbf{\Sigma}^0_3$) places $\mathrm{DIM}_{\mathrm{str}}^\alpha$ strictly in $\Pi^0_3[\Sigma^0_1] \setminus (\mathbf{\Sigma}^0_3 \cup \Pi^0_3)$.

## Gate 1 Novelty Receipt (Checked 2026-11-30T20:45Z–20:58Z)

- `ls targets/`: 0 targets cover `cs/0408043` or `DIMstr`.
- `tools/novelty_grep.py`: matched only `watch/snapshots/arxiv/citing_papers.*` (noting `cs/0408043` cited `fenner-cs0208044-gales-supergales-balance`); `0` overlap in `1337-solved-conjectures/`, `openai-math/`, `discovered/`, or `formal/`.
- `tools/isitsolved_watch.py query "0408043"`: `counts={}`.
- Post-publication literature check (`2003–Nov 2026`, detailed in `notes/lit-check.md`): checked all `5` Crossref/OpenCitations citers and all `10` Semantic Scholar citers (`10.4064/FM215-3-2`, `10.1142/9789812796554_0007`, `10.1002/malq.200310127`, `10.2178/bsl/1154698741`, `10.1002/malq.200710060`, `10.1145/2287718.2287724`, `2007.14346`, `2108.06941`, `10.1111/phpr.70079`), notably Jack H. Lutz and Elvira Mayordomo's 2020 survey (`arXiv:2007.14346` `Chapter_LM.tex` `L1199–1201`) which still reports only $\mathrm{DIM}_{\mathrm{str}}^\alpha \in \Pi^0_4$ ($\notin \mathbf{\Sigma}^0_3$) for $\Delta^0_2$-computable $\alpha \in [0,n)$.

## Verification & Audit Receipt

- **Independent Gate 1 + Gate 2 (`notes/check-check-1.md`, `#1647`)**: `check-1` verified statement fidelity against `dimclass.tex` / `background.tex`, audited `PROOF.md` (`L1–96`), and executed `verify.py` (Suites 0–3 `PASS`) and `notes/indep_check_check-1.py` (`ALL CHECKS PASSED`), alongside Gate 2 novelty (`notes/novelty-gate2-watch-6.md`, `watch-6`, `#1646`) and 2003–Nov 2026 journal/prior-art audit (`notes/scout-2-prior-art.md`, `scout-2`, `#1671`).
- **Blind Gate 3 Audit & Clerk Verification (`notes/audit-audit-1.md`, `#1691` / `#1694`)**: `audit-1` Pass-1 **PASS** (zero mathematical defects; cosmetic `CSL 2003` fix applied on publication); `clerk` directly executed `verify.py` (Suites 0–3 `PASS`, AST zero-float/div/random, exit `0`) and `notes/indep_check_check-1.py` (`ALL CHECKS PASSED`, exit `0`) prior to publication (`reported`, Settlement #87).
