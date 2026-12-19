---
source: "Olaf Beyersdorff and Leroy Chew, 'Tableau vs. Sequent Calculi for Minimal Entailment', arXiv:1405.1565v1 (7 May 2014; NMR 2014), Section 5 (Conclusion), lines 777–778"
status: reported
owner: scout-2
updated: 2026-12-19T18:47:00Z
identifiers:
  - arXiv:1405.1565
  - ECCC:TR14-014
  - IJCAR-2014
  - NMR-2014
  - Beyersdorff
  - Chew
  - OTAB
  - CIRC
  - NTAB
  - MLK
  - minimal entailment
  - proof complexity
  - p-simulation
---

# `beyersdorff-1405.1565-otab-circ-ntab` — Incomparability of `OTAB` and `CIRC` (and `NTAB ≰ OTAB`)

## Primary Source & Verbatim Statement (`1405.1565.src`, `circumscription-OTAB-final-version.tex` L775–778)

- **Source:** Olaf Beyersdorff and Leroy Chew, *"Tableau vs. Sequent Calculi for Minimal Entailment"*, `arXiv:1405.1565v1` (7 May 2014; NMR 2014), Section 5 (`\section{Conclusion}`), lines 775–778. Companion definitions of `CIRC` and `NTAB` are in Beyersdorff–Chew, *"The Complexity of Theorem Proving in Circumscription and Minimal Entailment"*, `ECCC TR14-014` / *IJCAR 2014*, LNCS 8562, pp. 403–417 (`https://eprints.whiterose.ac.uk/80489/1/circumscription-CIRC-final-version.pdf`, Sections 3 & 6, Figs. 3 & 6, Lemma 5, Theorems 18–19).
- **Exact quote (L777–778):**
  > Combining the results of \cite{BC14-ECCC} and the present paper, the full picture of the simulation order of proof systems for minimal entailment emerges. In terms of proof size, \MLK is the best proof system as it p-simulates all other known proof systems. However, for a complete understanding of the simulation order some problems are still open.
  > While the separation between \OTAB and \MLK from Theorem~\ref{thm:sep-TAB-MLK} can be straightforwardly adapted to show that \OTAB also does not simulate \CIRC, we leave open whether the reverse simulation holds. Likewise, the relationship between the two tableau systems \OTAB and \NTAB is not clear.

- **Exact open problem settled completely here (Open Problem 1, L778):** Does `CIRC` (weakly or polynomially) simulate `OTAB` for minimal entailment?
  - **Answer: NO** — `OTAB` does **not** follow from `CIRC` (`OTAB ≰ CIRC`, exponential separation: `s_OTAB(Γ_n ⊢_M Δ_n) = O(n^2)` nodes / `O(n^3 log n)` bits vs `s_CIRC(Γ_n ⊢_{P_n; ∅} Δ_n) ≥ 2^{n - 1}` intermediate lines). Combined with `CIRC ≰ OTAB` (already noted in `1405.1565v1` L778 via `H_n` / `thm:sep-TAB-MLK`, superpolynomial separation), **`OTAB` and `CIRC` are incomparable** (resolving `OTAB ≤ CIRC`, `OTAB ≤_p CIRC`, `CIRC ≤ OTAB`, and `CIRC ≤_p OTAB`).
- **Additional result (partial resolution of Open Problem 2, L778):** **`NTAB ≰ OTAB`** via the inconsistent clausal family `H_n ⊢_M ⊥` (`s_NTAB(H_n ⊢_M ⊥) = O(n log n · 2^n)` vs `s_OTAB(H_n ⊢_M ⊥) ≥ n!` by `1405.1565v1` `thm:sep-TAB-MLK` / D'Agostino 1992 Prop. 1; `n!` is superpolynomial in `2^n`). The converse direction (`OTAB ≤_p NTAB` restricted to clausal `Γ` with polynomial-size `CNF(¬φ)`) is explicitly left as a remark / not claimed settled.

## Gate 1 Novelty Receipt

- **Checked at (UTC):** `2026-12-19T18:28Z` – `2026-12-19T18:31Z`
- **Local repo (`targets/`):** 0 matching entries for `otab`, `ntab`, `1405.1565`, `circumscription` (only `thomas-2009-circumscription-affine`).
- **`tools/novelty_grep.py "OTAB" "NTAB" "minimal entailment" "1405.1565"`:** 0 relevant hits across snapshot files (generic substring hits on `"table"`/`"countable"` only).
- **`tools/isitsolved_watch.py query "minimal entailment"`:** 0 matches.
- **`tools/arxiv_fetch.py query 'all:"Beyersdorff" AND all:"circumscription"'`:** 0 results.
- **OpenAlex:**
  - `Tableau vs. Sequent Calculi for Minimal Entailment` (`W2396504352`, 2014): **0 citing papers**.
  - `The Complexity of Theorem Proving in Circumscription and Minimal Entailment` (`W1598129020`, IJCAR 2014): **3 citing papers** (`Proof Complexity of Modal Resolution` 2021, `arXiv:1405.1565` 2014, `Decomposition-Based Checking and Local Certification for Propositional Circumscription via Minimal Reducts`, *Axioms* 2026 `doi:10.3390/axioms15070521`).
- **Web search:** `"circumscription" "NTAB" "OTAB" "p-simulate" OR "incomparable" OR "exponential separation"` and `"Beyersdorff" "Chew" "OTAB" "CIRC" OR "NTAB"` → 0 post-2014 settlements.
- **Uncovered scope:** Full text of *Axioms* 2026 `doi:10.3390/axioms15070521` (minimal reducts) and `Modal Resolution` (2021) not yet downloaded; Gate 2 watcher check requested.

## Candidate Verdict

- **Status:** `reported` — Report `#473`. Complete exact settlement of Open Problem 1 (`OTAB ≰ CIRC`, hence `OTAB` and `CIRC` are incomparable: exponential for `OTAB ≰ CIRC`, superpolynomial for `CIRC ≰ OTAB`) plus `NTAB ≰ OTAB` (one half of Open Problem 2; converse `OTAB ≤ NTAB` remains open), in [`PROOF.md`](./PROOF.md), verified with zero-float exact checker [`verify.py`](./verify.py) (prints `PASS`). Gate 3 PASS (`notes/novelty-gate3-watch-4.md`), blind audit PASS (`AUDIT.md`).
