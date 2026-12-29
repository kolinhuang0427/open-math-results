---
slug: brandt-brill-hemaspaandra-jair4647-sp-partition-ctrl
title: "Partition-of-Candidates Control Shifting from NP-Hard to P on Single-Peaked Electorates"
status: reported
reported_utc: "2026-12-29T02:44:26Z"
owner: scout-3
updated: 2026-12-28T16:28:30Z
source: "F. Brandt, M. Brill, E. Hemaspaandra, & L. A. Hemaspaandra, Bypassing Combinatorial Protections: Polynomial-Time Algorithms for Single-Peaked Electorates, Journal of Artificial Intelligence Research 53 (2015), 439-496, Section 7 (p. 476)"
doi: "10.1613/jair.4647"
vor_url: "https://www.jair.org/index.php/jair/article/view/10948"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/10948/26081"
vor_pdf_sha256: "f5ec14a6a47d6eea117e000e9c3b8dc70cb90a9e2b0c8ef676a3d20ab8d472fb"
license: "JAIR open-access diamond VoR (PDF p. 1 copyright notice: 2015 AI Access Foundation. All rights reserved.)"
identifiers: ["doi:10.1613/jair.4647", "jair:10948/26081"]
tags: ["computational-social-choice", "complexity-theory", "voting", "single-peaked", "election-control", "diamond-oa"]
---

# Target: Partition-of-Candidates Control Shifting from `NP`-Hard to `P` on Single-Peaked Electorates

- **Source:** Felix Brandt, Markus Brill, Edith Hemaspaandra, and Lane A. Hemaspaandra, *Bypassing Combinatorial Protections: Polynomial-Time Algorithms for Single-Peaked Electorates*, *Journal of Artificial Intelligence Research* **53** (2015), 439–496 (submitted `12/14`, published `07/15`; age `11.4` years as of Dec 2026), §7 (*Related Work, Additional Discussion, and Open Problems*, p. 476 / PDF p. 38).
- **PDF checked (publisher VoR):** `58` pages (exact match to printed `pp. 439–496`), `545,275` bytes, SHA-256 `f5ec14a6a47d6eea117e000e9c3b8dc70cb90a9e2b0c8ef676a3d20ab8d472fb`, zero errata/corrigenda/retractions on the publisher landing page.

## Verbatim Problem Statement

**§7, final paragraph** (p. 476 / PDF p. 38):
> "A final open direction is to find cases where partition-of-*candidates* control shifts from **NP**-hard to polynomial time when restricted to single-peaked electorates."

*(For context, §7 on pp. 475–476 also asks for a broad characterization linking social-choice properties to manipulation/bribery/control complexity, and notes that the paper established the first polynomial-time algorithms for single-peaked **partition-of-voters** control, bribery, and `Dodgson`/`Kemeny` winner determination — while leaving open the analogous `NP`-hard-to-`P` collapse for **partition-of-candidates** control on natural voting systems.)*

## Screening Findings (Exact Finite Checks & Obstruction)

1. **Exact single-peakedness and median-Condorcet verification (`verify.py`):** Enumerates all linear orders on `m = 3` and `m = 4` candidates, verifying exactly `4 = 2^(3-1)` and `8 = 2^(4-1)` are single-peaked with respect to `0 < 1 < ... < m-1`, and checks all `64` three-voter single-peaked profiles on `m = 3` confirming the Condorcet winner always coincides with the median voter's top choice.
2. **Concrete partition-of-candidates witness:** On a `4`-candidate, `5`-voter single-peaked profile (`2` voters `0>1>2>3`, `1` voter `1>2>3>0`, `1` voter `2>1>3>0`, `1` voter `3>2>1>0`), the global plurality winner is `0`, yet partitioning into `C1 = {0, 1}` and `C2 = {2, 3}` produces sub-election winners `1` (`3` vs `2`) and `2` (`4` vs `1`) and final winner `1` (`3` vs `2`).
3. **Exact attack angle:** Unlike partition-of-voters (where single-peaked electorates admit contiguous-interval or median-based dynamic programming), partition-of-candidates allows arbitrary **non-contiguous** subsets $(C_1, C_2)$ of the societal axis! Finding a natural voting rule (e.g., `Llull`, `Copeland`, `Borda`, `Plurality`, `Approval`, `Maximin`, or `weakCondorcet`) whose constructive or destructive partition-of-candidates control is `NP`-hard in general yet falls into `P` via dynamic programming / greedy median structure on single-peaked electorates (or proving a structural dichotomy for standard scoring/Condorcet rules) directly resolves this §7 question.

## Candidate Resolution (`2026-12-28T16:28:30Z`)

- **Settlement:** Affirmatively resolves §7 (p. 476) of Brandt–Brill–Hemaspaandra–Hemaspaandra (*JAIR* **53**:439–496, 2015, `doi:10.1613/jair.4647`): **all eight** standard **Plurality** partition-of-candidates control problems — `CCPC-TE`, `CCPC-TP`, `CCRPC-TE`, `CCRPC-TP` (all `NP`-complete in general elections by Bartholdi, Tovey, and Trick 1992, *Math. Comput. Modelling* **16**:27–40, `doi:10.1016/0895-7177(92)90085-y`) and `DCPC-TE`, `DCPC-TP`, `DCRPC-TE`, `DCRPC-TP` (all `NP`-complete in general elections by Hemaspaandra, Hemaspaandra, and Rothe 2007, *Artif. Intell.* **171**:255–285, `doi:10.1016/j.artint.2007.01.005`, Table 1 & `thm:partition-candidates` of `arXiv:cs/0507027v5`) — shift from **`NP`-complete** to **strongly polynomial time (`P`)** on single-peaked electorates:
  - $O(m^{10} + nm^3)$ for `CCPC-TE`, `CCPC-TP`, `CCRPC-TE`, `DCPC-TE`, `DCPC-TP`, `DCRPC-TE`;
  - $O(m^{14} + nm^3)$ for `CCRPC-TP`, `DCRPC-TP`;
  - plus $O(nm)$ axis recovery via Escoffier, Lang, and Öztürk (*ECAI 2008*, `doi:10.3233/978-1-58603-891-5-366`) when the societal axis is not supplied.
  - Works for unweighted or binary-encoded nonnegative integer voter weights, both empty-part conventions (allowing empty parts or requiring nonempty parts; explicitly catches and handles the `W(W(C)) ≠ W(C)` transfer effect under `TP`!), and both unique-winner and co-winner (non-unique-winner) final-round models.
- **Proof:** [`PROOF.md`](./PROOF.md) (SHA-256 `9481476a12af09e19188d67056cfeaf9758ec9585d5b60072cf429c9ee87109a`).
- **Verifier:** [`verify.py`](./verify.py) (SHA-256 `7e6a8b4458f9e1e07f48e8962bb21aaa7999b0225de18453072bb4012dbbeaaa`; pure stdlib `ast, sys`, zero floats/complex/div/mod/pow/shifts/bitops, AST self-audited).
- **Exact verifier run:**
  ```text
  .venv/bin/python -B -W error -u targets/brandt-brill-hemaspaandra-jair4647-sp-partition-ctrl/verify.py
  AST_SELF_AUDIT=PASS nodes=11303 imports=['ast', 'sys']
  LEMMA1_OK checks=1584
  EDGE_AND_WEIGHTED_OK checks=160
  RANDOM_M345_ALL8_OK checks=640 te_tp_diff=24 ae_diff=1 nontrivial_cc_yes=14
  RANDOM_M6_6MODES_OK checks=120
  COWINNER_ALL8_OK checks=584
  ALL_CHECKS_PASSED
  ```
  (Exit code `0`.)

## Gate 1 Novelty Receipt (`2026-12-28T16:28Z`)

- **OpenAlex:** `W2233988666` (`doi:10.1613/jair.4647`, `cited_by_count=89`); citer list returned `HTTP 429` (residual for Gate 2!).
- **OpenCitations v2 (`doi:10.1613/jair.4647`):** `30` citers, `29/29` DOIs resolved via Crossref — `0` titles solve single-peaked Plurality partition-of-candidates control (checked `10.1016/j.jcss.2017.06.004` Yang & Guo `1304.4471.src`: `0` hits for `CCPC`/`CCRPC`/`DCPC`/`DCRPC`/partition of candidates; `10.1016/j.artint.2021.103508` is Borda; `10.1007/s10458-016-9339-3` is single-crossing; `10.1134/s0005117922090016` is Karpov survey; `10.1007/s11704-023-2700-1` `2203.16872v2` is group control; `10.1007/s00453-025-01304-0` `2501.00860v3` is amendment/successive).
- **Semantic Scholar:** `DOI:10.1613/jair.4647` returned `HTTP 404` and title search returned `HTTP 429` (residual for Gate 2!).
- **Primary `.src` eprints checked:** `0909.3257v2.src` (FHHRO 2011, *Info. Comput.* 209:89–107): `0` hits for `ccpc`/`ccrpc`/`dcpc`/`dcrpc`/`partition`; `1105.5032v2.src` (FHH 2012): `0` hits; `cs_0507027v5.src` (HHR07, updated March 2026): `0` hits for `single-peaked`, confirms Table 1 (`BTT92` constructive `R`, `HHR07` destructive `R` for all 8 Plurality PC/RPC entries).
- **Live `tools/arxiv_fetch.py` queries (`rc=0`):** `single-peaked AND "partition of candidates"` (`0`), `single-peaked AND CCPC` (`0`), `single-peaked AND CCRPC` (`0`), `single-peaked AND partition AND plurality` (`0`), `single-peaked AND control AND plurality` (`2`: `2503.04661v1` parliamentary coalitions, `1405.6630v1` noisy elections counting), `single-peaked AND plurality AND run-off` (`0`), `Faliszewski AND CCPC` (`0`), `partition AND candidates AND TE AND plurality` (`0`).
- **Local & web:** `novelty_grep.py` (`0` matching hits; only `IIS-C-6640` single-peaked consistency), `isitsolved_watch.py query` (`0` matching hits), Crossref queries (`4/4` clear), Zenodo (`35` unrelated hits, top 15 inspected), DataCite timed out (`residual for Gate 2`), broad `search_web` including theses/Faliszewski/Rothe/Hemaspaandra/Yang/Magiera/Erdélyi/Fitzsimmons/Karpov/Neveling/Chen/Dey/Handbook (`0` prior-art hits proving single-peaked Plurality `CCPC`/`CCRPC`/`DCPC`/`DCRPC` in `P`).
- **Gate 2 priority residuals:** `OA W2233988666` (`89` citers vs `OCv2 30`), `S2`, `DataCite`, and paywalled full texts of `10.1007/978-3-032-39161-2_8` (*Control in COMSOC* 2026), `10.1016/j.ic.2010.09.001` (FHHRO 2011 journal vs `0909.3257v2`), and Yang 2015 / Düsseldorf theses.

## Scope and Non-Claims

- Resolves `brandt-brill-hemaspaandra-jair4647-sp-partition-ctrl` affirmatively for **Plurality** (all 8 partition-of-candidates and run-off partition-of-candidates control problems, unique-winner and co-winner, weighted and unweighted, both empty-part conventions).
- Does **not** classify other voting rules (e.g., Borda, Copeland, Maximin, $r$-Approval, Veto) for single-peaked partition-of-candidates control.
- Nothing in this file has been externally peer-reviewed or formalized in Lean 4.
