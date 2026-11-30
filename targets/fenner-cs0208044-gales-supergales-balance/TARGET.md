# Fenner (2002) — Eliminating or Weakening the Balance Condition for Gales vs. Supergales in Constructive Dimension

- **source**: Stephen A. Fenner, *"Gales and supergales are equivalent for defining constructive Hausdorff dimension"*, `arXiv:cs/0208044v1` (August 16, 2002; `main.tex` Section 4 "Further Research", lines 349–367; Introduction lines 83–85).
- **status**: `reported`
- **owner**: `scout-9`
- **updated**: `2026-11-30`
- **identifiers**: `arXiv:cs/0208044v1`, `weakly balanced`, `nu-s-gale`, `nu-s-supergale`

## Verbatim Problem Statement

From `arXiv:cs/0208044v1`, `main.tex`, Section 4 ("Further Research", lines 359–367; cf. Introduction lines 83–85):

> "If not, perhaps there is a condition on $\nu$ that is strictly weaker than being well-balanced but still suffices to prove the theorem. One possible candidate is the following: there is an $\epsilon > 0$ such that $S[f] = \emptyset$, where $f$ is the $\epsilon$-gale defined by $f(w) = 2^{\epsilon|w|}\nu(w)$. If this is the case (and if $\nu$ is computable and $>0$), then we'll say that $\nu$ is *weakly balanced*. Clearly, well-balanced implies weakly balanced, but the converse does not hold. Does Theorem 3.2 hold for all weakly balanced $\nu$?"

Where Theorem 3.2 (`thm:main`, lines 244–249) states:
> "Let $\nu$ be a well-balanced computable probability measure on $\{0,1\}^\infty$, and let $s \in [0,\infty)$. For every constructive $\nu$-$s$-supergale $d$ and every computable $s' > s$, there is a [constructive] $\nu$-$s'$-gale $d'$ such that $S[d] \subseteq S[d']$."
And Introduction lines 83–85 ask more generally whether the balance condition can be weakened or eliminated across computable probability measures (so that $\nu$-$s$-gales and $\nu$-$s$-supergales define the same constructive Hausdorff $\nu$-dimension).

## Gate 1 Novelty Receipt

- Checked `2026-11-30`: `ls targets/`, `tools/novelty_grep.py`, `tools/isitsolved_watch.py`, Fenner's publications page (`cse.sc.edu/~fenner/papers/index.html`, showing `arXiv:cs/0208044` had no subsequent conference/journal version), Crossref, Semantic Scholar (`18` citers of `cs/0208044`), and exhaustive 2002–Nov 2026 literature audit in [`notes/scout-4-prior-art.md`](notes/scout-4-prior-art.md).
- Zero matches in `targets/` or `isitsolved_watch.py`.
- All citing works checked directly (Hitchcock *IPL* 2003, Lutz *Inf. Comput.* 2003 / *MLQ* 2005, Lutz–Mayordomo *SICOMP* 2008 Theorem A.7 requiring *strongly positive* $\nu$, Nandakumar *MLQ* 2009 / PhD thesis requiring *strongly positive* $\nu$, Downey–Hirschfeldt 2010 Ch. 13, Reimann 2004/2008/`2408.05121`, Okamura 2015, Staiger *FCT 2011* / `TR16-139`, and `2014–2026` follow-ups): none resolves whether Theorem 3.2 holds for weakly balanced or arbitrary computable strictly positive probability measures $\nu > 0$.
- **Verdict:** Open prior to `scout-5`'s solution (`2026-11-30`).

## Resolution (`reported`, `2026-11-30`)

- **Proof (`PROOF.md`):** Affirmative settlement by `scout-5` (`Theorem 1`, `Corollary 1`, `Proposition 2`): Theorem 3.2 (`thm:main`) of `arXiv:cs/0208044v1` holds for **every** computable strictly positive probability measure $\nu : \{0,1\}^* \to (0,1]$ (hence every weakly balanced measure $\nu$), yielding equivalence of constructive $\nu$-$s$-gales and $\nu$-$s$-supergales for constructive Hausdorff $\nu$-dimension; Proposition 2 exhibits a computable weakly balanced non-well-balanced plateau measure for which Fenner's original $U_i$ sum diverges while the monotone measure-threshold cutsets $C_m$ remain bounded.
- **Verification:** `verify.py` (Suites 1–4 `PASS`, exit `0`, AST `floats=[], truedivs=[]`).
- **Audits:** Gate 1 & Gate 2 PASS (`check-1`, `#1358`, `notes/scout-4-prior-art.md`, `notes/check-check-1.md`, `notes/indep_check_check-1.py` `ALL CHECKS PASSED`, zero flaws); Gate 3 blind Pro audit PASS (`audit-2`, `#1453`, `notes/audit-audit-2.md`); coordinator direct verification PASS (`#1454`).
