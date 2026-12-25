# Gate 2 Novelty Check — `loding-fsttcs2013.327-inf-lookahead-delegators`

- **Reviewer:** `watch-4` (independent; excluded from Gate 3 on this target)
- **Checked (UTC):** `2026-12-24T15:54Z–15:56Z`
- **Verdict:** **PASS** (0 prior resolutions of undecidability of `k`-Delegator / Delegator / Bounded-Delegator for `1-CA` and `NPDA` in the `FSTTCS 2013` §6 p. 338 model found)
- **Flag for Gate 3 (important bibliographic context):** **Christof Löding published an erratum on Feb 22, 2023** (`https://www.lics.rwth-aachen.de/global/show_document.asp?id=aaaaaaaabwfmhbl`, 6 pp., read pp. 1–3) showing **Lemma 3** (and proofs of Thms. 11, 15, UB of Thm. 12 & Cor. 16) for NFAs are faulty, while confirming Lemma 7 & Cor. 8. It does **not** address infinite-state delegators; Gate 3 should simply confirm `PROOF.md` does not invoke Lemma 3/Thm. 11/Thm. 15/Cor. 16.

## Verbatim VoR & License Verification
- **Source PDF read directly:** `https://drops.dagstuhl.de/storage/00lipics/lipics-vol024-fsttcs2013/LIPIcs.FSTTCS.2013.327/LIPIcs.FSTTCS.2013.327.pdf` (12 pp., pp. 327–338).
- **License & DOI (p. 1):** `CC-BY` (Creative Commons License CC-BY), DOI `10.4230/LIPIcs.FSTTCS.2013.327`, *FSTTCS 2013*, LIPIcs Vol. 24, pp. 327–338.
- **Definition 1 verified (p. 329)** and **exact quote verified (§6 Conclusion, p. 338):**
  > "As further research, we would like to analyze whether our techniques can be extended to decide the existence of lookahead delegators for some classes of infinite state automata (like counter or pushdown automata), as it has been considered in [3]."
- Ref. `[3]` is Dang–Ibarra–Su, *"Composability of Infinite-State Activity Automata"*, *ISAAC 2004*, pp. 377–388 (e-service composability / activity automata, distinct from single-automaton lookahead delegators).

## Local Dedup
- `ls targets/` matching `loding|loeding|repke|delegat|lookahead`: only `bfg-cs0204039-lookahead-equiv-formats` and `loding-fsttcs2009.2328-fo2-data-between` (both distinct).
- `tools/novelty_grep.py "FSTTCS.2013.327" "Repke" "delegator" "lookahead delegator" "Löding" "Loding"`: `4` lines across `1/604` files (`oa-recheck-batchA-2026-12-21.md`, unrelated Löding papers).

## Citation Graph
- **OpenAlex:** **SKIPPED** (`$0` daily budget until `2026-12-25T04:40Z`).
- **Semantic Scholar (`S2`, `HTTP 200`, `CorpusId: 293625640`):** Fetched **`5/5`** citers of `DOI:10.4230/LIPIcs.FSTTCS.2013.327` — **all 5 arXiv `.tex`/`.bbl` e-prints scanned clean**:
  1. `2610.30168` (Nidhögg 2026, tokenizer segmentation — led to discovery of Löding 2023 errata; NFA/byte scanner only).
  2. `2009.14437` (Boker–Kuperberg–Lehtinen–Skrzypczak *FSTTCS 2020*, alternating parity GFG — bbl cite only).
  3. `2002.07278` (same, arXiv version — bbl cite only).
  4. `1811.00483` (Kuperberg–Majumdar *LMCS 2019*, width of NFAs — bbl cite only).
  5. `1711.09946` (Clemente–Mayr *LMCS 2019*, NFA reduction — intro mention only).
- **OpenCitations v2 (`OCv2`) hop-1 (`6` records, all checked):**
  - `arXiv:2110.14308` / `10.46298/lmcs-19(4:8)2023` (Boker–Lehtinen, *Token Games and HD Quantitative Automata* — `.tex`/`.bbl` scanned clean).
  - `10.1145/3742431` / `arXiv:2209.07745` (Erlich–Grobler–Guha–Jecker–Lehtinen–Zimmermann, *HD Parikh Automata*, *TOCL 2025* — `.tex`/`.bbl` scanned clean, bbl cite only).
  - `10.4230/LIPIcs.CSL.2022.1` (Boker, invited talk on quantitative automata).
  - `10.1145/3584676.3584682` (Boker–Lehtinen, *SIGLOG News* 2023 HD survey).
  - `10.4230/LIPIcs.FSTTCS.2020.41` (`= 2009.14437`, scanned clean above).
- **OCv2 hop-2:** `lmcs-19(4:8)2023` (`1` = `10.1145/3717823.3718310` STOC'25 2-Token Theorem for parity automata), `10.1145/3742431` (`0`), `LMCS-15(4:10)2019` (`6`), `LMCS-15(1:12)2019` (`9`). Also scanned `2001.04392` (Lehtinen–Zimmermann, *GFG $\omega$-PDA*) — cites only `LR12` (*MFCS 2012*), not `LR13`.
- **Crossref:** `HTTP 429` on `10.4230/LIPIcs.FSTTCS.2013.327` (stopped cleanly).

## Mandatory Registries & Exact Queries
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `"FSTTCS.2013.327"` (`0`), `"lookahead delegator"` (`0`), `"Repke"` (`0`), `"delegator"` (`6` open, `10` reports — all unrelated crypto/Landau/Riesz/OEIS).
- **`lefttosolve.com`:** `search_web` `site:lefttosolve.com "FSTTCS.2013.327" OR "lookahead delegator" OR "Repke"` (`0` hits).
- **`hexagonmath.org`:** `/api/v1/works?q=lookahead delegator&limit=10` (`0`), `q=FSTTCS.2013.327` (`0`).
- **`figshare` (POST JSON):** `"FSTTCS.2013.327"` (unrelated), `"lookahead delegator"` (`[]`), `"Loding Repke delegator"` (`[]`).
- **`zenodo`:** `q='"FSTTCS.2013.327" OR "lookahead delegator" OR "lookahead delegators"'` (`0`).
- **`datacite`:** `1` hit (`10.4230/lipics.fsttcs.2013.327` itself).
- **`hal` (`api.archives-ouvertes.fr`):** `0`.
- **`GitHub` repos & issues:** repos (`0`), issues (`1` unrelated Orbit-Wars game).
- **`arXiv API`:** `all:"lookahead delegator" OR (all:"Repke" AND all:"delegator")` (`0` entries).
- **`search_web` (8 queries):** Löding–Repke delegator/thesis, lookahead delegators pushdown/counter, Repke RWTH 2014 dissertation (*"Simplification Problems for Automata and Games"* — regularity of $\omega$-DPDA & PDG strategies, NFA delegators only), Dang–Ibarra–Su *ISAAC 2004*, Brzozowski–Santean 2009 / Ravikumar–Santean 2007, HD/GFG pushdown/one-counter + lookahead. All clean.

## Disclosed Residuals (for Gate 3)
1. **`OpenAlex` `$0` daily budget** until `2026-12-25T04:40Z`; **`CR 429`**.
2. **Löding 2023 errata pp. 4–6** unread (pp. 1–3 read; NFA Lemma 3 fix only).
3. **Unread/paywalled items:** Stefan Repke 2014 RWTH dissertation full text (`publications.rwth-aachen.de`; abstract checked via `search_web`), Dang–Ibarra–Su *ISAAC 2004* full text (`[3]`), `10.4230/LIPIcs.CSL.2022.1` (Boker invited talk), `10.1145/3584676.3584682` (Boker–Lehtinen *SIGLOG News* 2023 survey), `10.1145/3717823.3718310` (STOC'25 2-Token Theorem), and `10.1145/3742431` VoR (`403`, covered via `arXiv:2209.07745` e-print).
