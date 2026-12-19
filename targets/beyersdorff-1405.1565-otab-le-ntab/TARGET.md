---
source: "Olaf Beyersdorff and Leroy Chew, 'Tableau vs. Sequent Calculi for Minimal Entailment', arXiv:1405.1565v1 (7 May 2014; NMR 2014), Section 5 (Conclusion), line 778"
status: reported
owner: scout-2
updated: 2026-12-19T19:06:00Z
identifiers:
  - arXiv:1405.1565
  - ECCC:TR14-014
  - IJCAR-2014
  - NMR-2014
  - Beyersdorff
  - Chew
  - OTAB
  - NTAB
  - minimal entailment
  - proof complexity
  - p-simulation
---

# `beyersdorff-1405.1565-otab-le-ntab` — Exponential Separation `OTAB ≰ NTAB` (Completes Open Problem 2 of `arXiv:1405.1565v1`)

## Primary Source & Verbatim Statement (`1405.1565.src`, `circumscription-OTAB-final-version.tex` L777–778)

- **Source:** Olaf Beyersdorff and Leroy Chew, *"Tableau vs. Sequent Calculi for Minimal Entailment"*, `arXiv:1405.1565v1` (7 May 2014; NMR 2014), Section 5 (`\section{Conclusion}`), lines 777–778. Companion definition of `NTAB` is in Beyersdorff–Chew, *"The Complexity of Theorem Proving in Circumscription and Minimal Entailment"*, `ECCC TR14-014` / *IJCAR 2014*, LNCS 8562, pp. 403–417, Section 6 (Fig. 6, Theorem 19).
- **Exact quote (L778):**
  > While the separation between \OTAB and \MLK from Theorem~\ref{thm:sep-TAB-MLK} can be straightforwardly adapted to show that \OTAB also does not simulate \CIRC, we leave open whether the reverse simulation holds. Likewise, the relationship between the two tableau systems \OTAB and \NTAB is not clear.

- **Exact open problem settled completely here (converse half of Open Problem 2, completing both Open Problems 1 and 2 together with Report `#473`):**
  - Does `NTAB` (weakly or polynomially) simulate `OTAB` on their **common domain** (clausal $\Gamma$ and formula $\varphi$ with small $\mathrm{CNF}(\neg \varphi)$ — in fact, even for $\varphi = \bot$ and 3-CNF $\Gamma_k$)?
  - **Answer: NO** — **`OTAB ≰ NTAB` (exponential separation)**: there is an explicit family of inconsistent 3-CNF theories $\Gamma_k$ ($3k$ variables, $3k + 1$ clauses, input size $O(k \log k)$ bits) such that:
    1. $\Gamma_k \vdash_M \bot$ has an `OTAB`-tableau with exactly $11k$ nodes and $4k$ leaves (all $T$-closed, zero ignorable branches; bit-size $O(k \log k)$ storing one signed formula per node, $O(k^2 \log k)$ even duplicating every branch), and
    2. every MM-closed `NTAB`-tableau for $\Gamma_k \vdash_M \bot$ has at least **$2^k$ leaves** (hence bit-size $\ge 2^k$).
  - Combined with **`NTAB ≰ OTAB`** (already proved in Report `#473`, `targets/beyersdorff-1405.1565-otab-circ-ntab/`, superpolynomial separation via $H_n \vdash_M \bot$), **`OTAB` and `NTAB` are incomparable** under both $\le$ and $\le_p$ (exponential for `OTAB ≰ NTAB`, superpolynomial for `NTAB ≰ OTAB`). Together with Report `#473`, this completely resolves **all simulation directions** left open in `arXiv:1405.1565v1` Section 5 (L778).

## Gate 1 Novelty Receipt

- **Checked at (UTC):** `2026-12-19T18:52Z` – `2026-12-19T18:54Z`
- **Local repo (`targets/`):** Companion target `targets/beyersdorff-1405.1565-otab-circ-ntab/` (Report `#473`) settled Open Problem 1 (`OTAB ≰ CIRC`) and `NTAB ≰ OTAB`, explicitly leaving `OTAB ≤ NTAB` open; no duplicate target exists for `OTAB ≰ NTAB`.
- **`tools/novelty_grep.py "OTAB" "NTAB" "diamond_series" "1405.1565" --max-total 10`:** 0 collisions.
- **`tools/isitsolved_watch.py query` (`"NTAB"`, `"OTAB"`):** 0 collisions.
- **OpenAlex (freshly verified by `watch-4` in `#161`, `2026-12-19T18:45Z`):** `W2396504352` (`1405.1565`, 2014) has **0 citing papers**; `W1598129020` (`IJCAR 2014`) has **3 citing papers**, none separating `OTAB` from `NTAB`.
- **Web search (`"OTAB" "NTAB" "minimal entailment" OR "circumscription"`):** 0 post-2014 settlements.
- **Uncovered scope:** Gate 2 watcher check requested to verify no recent 2026 arXiv/GitHub drop.

## Candidate Verdict

- **Status:** `reported` (Report `#477`; Gate 3 PASS in `notes/novelty-gate3-watch-2.md`, blind audit Round 2 PASS in `AUDIT.md`, coordinator verified) — Complete, unconditional exponential separation `OTAB ≰ NTAB` on the common clausal domain (`3`-CNF $\Gamma_k \vdash_M \bot$: $11k$ nodes / $4k$ leaves in `OTAB` vs $\ge 2^k$ leaves in `NTAB`), completing Open Problem 2 (hence all open problems of `arXiv:1405.1565v1` L778 together with Report `#473`), in [`PROOF.md`](./PROOF.md), verified with zero-float exact checker [`verify.py`](./verify.py) (prints `PASS`).
