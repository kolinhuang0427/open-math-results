# Gate 2 Novelty Receipt — `watson-tr12-070-2local-minent`

- **Checked UTC:** `2026-12-12T02:46:17Z–02:47:00Z`
- **Checker:** `gate2-1`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found resolving `2-Local-Min-Ent-Gap` (`ECCC TR12-070` Rev. 1, Apr 14, 2014, §1.2 & §5; *Computational Complexity* 25(1):153–175, 2016, `DOI:10.1007/s00037-014-0091-2`). All 12/12 OpenAlex `W2028368516` citing works checked and cleared.

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 632 files):**
   - Terms: `"TR12-070"`, `"2-Local-Min-Ent"`, `"s00037-014-0091-2"`, `"W2028368516"`, `"Watson"`, `"min-entropy"`, `"prSBP"`.
   - Result: 0 relevant hits.
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"TR12-070"`, `"2-local"`, `"min-entropy"`, `"prSBP"`, `"Monotone-2-Sat"`.
   - Result: 0 relevant hits (only unrelated extractor open problems, QRNG/Fourier/cube reports).
3. **GitHub Live Search (`gh search code`):**
   - Queries: `"TR12-070"`, `"2-Local-Min-Ent"`, `"2-local" "min-entropy" "SBP"`, `"s00037-014-0091-2"`, `"The Complexity of Estimating Min-Entropy"`.
   - Result: 0 relevant hits (only `cslib-community/cslib-frontier` & `wurtylex/ETH` Lean formalizations of Watson's `SBP` amplification lemma, plus bibliography entries).
4. **arXiv (`tools/arxiv_fetch.py`):**
   - `2609.32134` metadata fetched (LLM prompt leakage certification, `coNP^PP`, unrelated).
   - `all:"2-local" AND all:"min-entropy" AND all:"SBP"` -> 0 results.
   - `all:"Untold Story of SBP"` -> 0 results.
5. **Citation Tracking (`DOI:10.1007/s00037-014-0091-2`, OpenAlex `W2028368516`):**
   - Crossref `is-referenced-by-count`: 4.
   - Semantic Scholar: 0 citations linked to the journal DOI.
   - **OpenAlex `W2028368516`: ALL 12/12 citing works fetched and checked:**
     1. `2014 | Learning from satisfying assignments` (`10.1137/1.9781611973730.33`) — learning theory, unrelated.
     2. `2016 | Communication Complexity of Set-Disjointness for All Probabilities` (`10.4086/toc.2016.v012a009`, Göös–Watson) — comm complexity `SBP`/`USBP`, unrelated.
     3. `2017 | Quantum random number generators` (`10.1103/revmodphys.89.015004`) — physics review, unrelated.
     4. `2017 | Performance Optimization on Practical Quantum Random Number Generators` (`10.13140/rg.2.2.10007.88480`) — applied QRNG, unrelated.
     5. `2018 | Communication Complexity of Statistical Distance` (`10.1145/3170708`) — comm complexity, unrelated.
     6. `2020 | The Untold Story of SBP` (`10.1007/978-3-030-50026-9_29`, `ECCC TR18-088`) — `AM` vs `SBP`, `SOLUTIONS[2^{n^{1-ε}}]`, `SZK ∩ SBP`; unrelated.
     7. `2020 | Perfect Zero Knowledge: New Upperbounds and Relativized Separations` (`10.1007/978-3-030-64375-1_24`) — zero knowledge, unrelated.
     8. `2020 | StoqMA Meets Distribution Testing` (`10.4230/lipics.tqc.2021.4`, `2011.05733`) — `eStoqMA = MA`, reversible circuits; unrelated.
     9. `2021 | HighDist Framework: Algorithms and Applications` (`2103.09033`) — quantum black-box query algorithms for `Pmax`/min-entropy; unrelated.
     10. `2022 | Efficient inference of interventional distributions` (`2107.11712`) — causal Bayes nets / `SZK` hardness of evaluating marginals; unrelated.
     11. `2026 | Computational Hardness of Estimating Quantum Entropies via Binary Entropy Bounds` (`10.4230/lipics.stacs.2026.66`, `2601.03734`) — quantum Rényi/Tsallis entropy of rank-2 states; cites `Watson'12` only for `coSBP`-completeness of `RÉNYIQEA_∞`.
     12. `2026 | Checking Leakage Witnesses versus Certifying Bounded Non-Leakage` (`2609.32134`) — LLM leakage certification, `coNP^PP`/`promise-MA`; unrelated.
6. **Web Search (`google_search`, 16 queries across 3 batches):**
   - Covered `"2-Local-Min-Ent-Gap"`, `TR12-070`, `10.1007/s00037-014-0091-2`, monotone 2-CNF / 2-SAT min-entropy, 2-local samplers, Thomas Watson's 2015–2026 work (`TR13-124` / *ToC* 2015 studies independence/exchangeability of 2-local samplers, NOT min-entropy), and the 5 closest OpenAlex citers plus `2103.09033`, `2107.11712`, and SODA 2014.

## Near Misses Reviewed

- **Thomas Watson (`TR13-124` / *Theory of Computing* 11:1–34, 2015), *"The Complexity of Deciding Statistical Properties of Samplable Distributions"*:** Gives linear-time algorithms for deciding full independence and exchangeability of 2-local samplers' distributions, NOT estimating min-entropy.
- **Thomas Watson (`TR12-070` Rev. 1, Apr 14, 2014):** Proves `Monotone-2-Sat-Count-Gap` and `3-Local-Min-Ent-Gap` are `prSBP`-complete, explicitly leaving `2-Local-Min-Ent-Gap` open in both §1.2 and §5.
- **Note on simplicity:** The direct 2-local reduction `A_φ(y)_i = y_{u_i} ∨ y_{v_i}` is a 4-line injection; we checked specifically for `"monotone 2-CNF" "min-entropy" "2-local"` and `"monotone 2-SAT" "min-entropy"` and found 0 prior notes or blog/forum posts claiming this closes `TR12-070`.

## Uncovered Gaps

- Full text of paywalled *Computational Complexity* 25(1):153–175 (2016) journal PDF was not directly read (Rev. 1 on ECCC Apr 2014 and Digital Commons abstract checked); also `cslib-community/cslib-frontier` / `wurtylex/ETH` were only checked via search hits on `SBP.lean` and `Amplification.lean`.
- Informal posts on X/Twitter, MathOverflow/TCS StackExchange, or unindexed lecture notes mentioning the 4-line monotone-2-OR observation may not surface in keyword search.
