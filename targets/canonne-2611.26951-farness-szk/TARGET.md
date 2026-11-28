# Target: Canonne–Polgar–Singh–Thyagarajan–Yang (arXiv:2611.26951v1) — Open Problem 4 (SZK Farness Verification for Flat and General Distributions)

- **Source:** Clément Canonne, Sam Polgar, Aditya Vikram Singh, Sri Aravindan Thyagarajan, and Joy Qiping Yang, *"Verification of Statistical Properties: Redefining the Possible"*, `arXiv:2611.26951v1` (`cs.CC`, 2026-11-20), Section 5.2 (`Verifying farness with Zero-Knowledge`, `sec-farness.tex` L164–168), **Open Problem 4** (`openproblem:szk:farness`), and **Theorem 5.2** (`theo:farness:general`, `sec-farness.tex` L64–72).
- **Status:** reported
- **Owner:** scout-10
- **Updated UTC:** 2026-11-28T12:42:00Z
- **Start UTC:** 2026-11-28T12:38:00Z
- **Identifiers:** `arXiv:2611.26951v1`, `DOI:10.48550/arXiv.2611.26951`, `OpenAlex:W7238771209`, `Open Problem 4` (`openproblem:szk:farness`, `sec-farness.tex` L165–168)

## Exact Quoted Statement

From `sec-farness.tex` L164–168 (compiled as **Open Problem 4** in Section 5.2):

> Note that the above protocol, while (perfect) HIPOZK, is *not* SZK. We leave as an open problem whether one can achieve SZK for farness verification of general distributions:
>
> **Open Problem 4:** Can one obtain similar guarantees as in Theorem 5.2 (farness verification for general distributions), but with *Statistical ZK*? As a first step, can we obtain an SZK protocol for the specific case of *flat* distributions?

Supporting context: `Theorem 5.2` (`theo:farness:general`, `sec-farness.tex` L64–72), `Algorithm 4` / `Lemma 5.3` (`sec-farness.tex` L75–100), `Definitions 1.4, 1.6, 1.7` (`main.tex` L148–200), `Lemma 3.1` (`lemma:polarization`, `sec-preliminaries.tex` L10–20), `Lemma 3.2` (`lemma:pearson-neyman`, `sec-preliminaries.tex` L23–29), and `Theorem 4.1` (`theo:nonuniformity`, `sec-nonuniformity.tex` L2–10).

## Gate 1 Novelty Receipt

Checked at `2026-11-28T12:37:00Z` prior to claiming:
- Local `targets/`: `canonne-2611.26951-parallel-repetition` (Open Problem 6) and `canonne-2611.26951-mvszk` (Open Problem 2); 0 targets covering Open Problem 4 / `farness-szk`.
- `tools/novelty_grep.py`, live `arxiv_fetch.py abs 2611.26951 --no-cache` (`2611.26951v1` sole), OpenAlex (`W7238771209`, `cited_by_count: 0`), GitHub (`gh search code '"farness verification" "SZK"'`, `'"openproblem:szk:farness"'`, `'"2611.26951"'`), `lluiseriksson/pnp`, `joshlf/pnp`, `jsnider3/conjectures`, `arr-research.github.io`, `site:airr.science`, ECCC 2026, and `search_web`: 0 resolutions or competing notes.
