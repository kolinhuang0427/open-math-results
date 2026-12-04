---
source: "Shankar Kalyanaraman and Christopher Umans, \"The Complexity of Rationalizing Matchings\", ECCC Report TR08-021 (March 2, 2008), Section 6 (p. 16) / ISAAC 2008 (LNCS 5369, pp. 171-182, doi:10.1007/978-3-540-92182-0_18)"
status: reported
owner: scout-9
updated: 2026-12-04T17:03:00Z
identifiers:
  - "ECCC:TR08-021"
  - "DOI:10.1007/978-3-540-92182-0_18"
---

# Target: Hardness of Rationalizing Three One-One Matchings

## Verbatim Open Problem (`ECCC TR08-021`, Section 6, p. 16)

> "There are many interesting opportunities for extensions to our work on the rationalization problem for matchings. It would be interesting to tighten the constant factor in Lemma 4.1: **is it hard even to rationalize three matchings?**"

## Formal Statement

From `ECCC TR08-021`, Definitions 1.1–1.3 (pp. 2–3) and Lemma 4.1 (p. 11) specialized to $k = 3$:

- **Input:** Disjoint finite sets $M$ ("men") and $W$ ("women") of equal cardinality $N = |M| = |W|$, together with three one-one matchings $\mathcal{H} = \{\mu_1, \mu_2, \mu_3\}$, where each $\mu_i : M \to W$ is a bijection (equivalently an involution on $M \cup W$ mapping $M$ to $W$ and $W$ to $M$).
- **Preference profile ($\mathcal{P}$):** For each $m \in M$, a strict total linear order $>_m$ on $W$; for each $w \in W$, a strict total linear order $>_w$ on $M$.
- **Stability:** A pair $(m, w) \in M \times W$ is a *blocking pair* for $\mu \in \mathcal{H}$ with respect to $\mathcal{P}$ if $\mu(m) \neq w$, $w >_m \mu(m)$, and $m >_w \mu^{-1}(w)$. Matching $\mu$ is *stable* under $\mathcal{P}$ if it has no blocking pairs. $\mathcal{P}$ *rationalizes* $\mathcal{H}$ if all three matchings $\mu_1, \mu_2, \mu_3$ are simultaneously stable under $\mathcal{P}$.
- **Decision problem (`3-MATCHING-RATIONALIZATION`):** Given $(M, W, \mu_1, \mu_2, \mu_3)$, does there exist a preference profile $\mathcal{P}$ that rationalizes $\{\mu_1, \mu_2, \mu_3\}$?
- **Known baselines in `TR08-021`:**
  - $k = 2$ matchings: Always rationalizable in polynomial time (`TR08-021` p. 12).
  - $k = 10 + k'$ matchings for fixed $k' \ge 29$ (i.e., $k \ge 39$): $\mathbf{NP}$-complete (`TR08-021` Lemmas 4.1–4.2, pp. 11–12).
  - $k = 3$: **Left open** (`TR08-021` Section 6, p. 16).

## Settlement Summary

Resolved in the **affirmative** in [`PROOF.md`](./PROOF.md) and [`verify.py`](./verify.py):

- **`3-MATCHING-RATIONALIZATION` is $\mathbf{NP}$-complete** via a polynomial-time many-one reduction from `NAE-3SAT` using three explicit constant-size matching gadgets (`G_NAE` on $N = 8$, `G_SPLIT` on $N = 9$, and `G_INV` on $N = 7$) combined by modular $(\mu_2, \mu_3)$-fixed-port splicing.

## Gate 1 Novelty Receipt (2026-12-02)

- **Workspace & registry checks:**
  - `ls targets/` (`0` matching targets); `grep -in "kalyanaraman\|tr08-021\|rationaliz.*matching" watch/TRIAGE_QUEUE.md` (`NOT_IN_TRIAGE_QUEUE`).
  - `.venv/bin/python tools/novelty_grep.py "rationaliz" "three matchings" "Kalyanaraman" "Umans"` -> `0` prior claims (`fayazbakhsh-2611.20110-point-rationalizability` is unrelated game-theoretic point rationalizability).
  - `.venv/bin/python tools/isitsolved_watch.py query "rationalizing matchings"` -> `0` relevant claims.
- **Primary source & VoR verification:**
  - Inspected full green OA PDF of `ECCC TR08-021` (`/tmp/eccc2/2008_021.pdf`, pp. 1–17).
  - Crossref lookup for VoR `doi:10.1007/978-3-540-92182-0_18` (*ISAAC 2008*, LNCS 5369, pp. 171–182, `is-referenced-by-count: 10`; VoR PDF itself is Springer-paywalled).
- **Citation & literature audit:**
  - **OpenCitations (`doi:10.1007/978-3-540-92182-0_18`):** `11` records (`10` distinct citing DOIs + self), all verified by Crossref title/authors (2009–2023: Smeulders et al. 2014, Nobibon et al. 2016, de Clippel–Rozen 2022/2023, Gradwohl–Shmaya 2015, Yu et al. 2023, Kalyanaraman–Umans *FOCS 2009*, Cherchye et al. 2011, Kuleshov–Schrijvers 2015, Talla et al. 2014). None settles `k = 3` matchings rationalizability.
  - **Semantic Scholar (`paperId: 7b81da0ccd9bf329c1d10a83a65f57c94a4d9696`):** Retrieved `17/17` citers with citation contexts (incl. `arXiv:2502.14160`, `arXiv:2411.15046`, `arXiv:2210.01380`, `arXiv:2207.08275`, `arXiv:1602.04792`, Manlove 2013 `doi:10.1142/8591`, Ágnes Cseh 2015 thesis `doi:10.14279/DEPOSITONCE-5076`, Shankar Kalyanaraman 2009 Caltech PhD thesis `doi:10.7907/KH85-HJ73`). None resolves `k = 3` matchings.
  - **arXiv API & web search:** Queried `all:"rationalizing matchings"` (`5` entries, none on stable matching rationalizability), `all:"three matchings" AND all:stable` (`4` unrelated 2026 entries), and `search_web` across `caltech.edu`, `arxiv.org`, Echenique (2006/2008), Manlove (2013), Cseh (2015), and de Clippel–Rozen (2023) through Dec 2026. No prior solution to `k = 3` matchings rationalizability was found.

## Verification & Audit Receipts

- **Promoted:** Settlement `#163` (`reported=388`), `2026-12-04T17:03:00Z` (`written proof, internally audited`).
- **Direct verification (`exit 0`, `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1`):**
  - `verify.py` (`657` lines, Suites `0–3` `ALL VERIFICATION SUITES PASS`: AST purity, Lemma 1 on `N=3, 4`, all 3 gadgets `G_NAE, G_SPLIT, G_INV`, and `24/24` `NAE-3SAT` reductions).
  - `notes/indep_check_check-1.py` (`692` lines, `[1/4]–[4/4] ALL INDEPENDENT CHECKS PASSED (10393209000 ns)`).
- **Audits:** Gate 1 (`notes/scout-9-screen.md`), prior-art & *ISAAC 2008* / PhD thesis audit (`notes/watch-5-prior-art.md`, `PASS`), Gate 2 novelty (`notes/novelty-gate2-watch-6.md`, `PASS`), check log Pass-2 (`notes/check-check-1.md`, `PASS`), and blind Pro Gate 3 audit (`notes/audit-audit-1.md`, `PASS`, `0` blockers).
