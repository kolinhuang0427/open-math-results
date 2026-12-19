# Gate 3 Novelty Receipt — `vanderzanden-1509.02683-bncl-tw2-strong`

- **Timestamp (UTC):** `2026-12-13T06:55Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior proofs of strong `NP`-completeness or pseudopolynomial algorithms for Bounded NCL `bC2C`/`bC2E` on treewidth-2 graphs found across all refreshed local/live sources after blind Pro audit PASS `#431`)
- **Exact statement checked:** Tom C. van der Zanden, *Parameterized Complexity of Graph Constraint Logic*, `arXiv:1509.02683v1` (Sep 9, 2015) / *IPEC 2015* (`LIPIcs 43`, pp. 282–293, `doi:10.4230/LIPIcs.IPEC.2015.282`), §3 L798 & §5 L957: **Both `bC2C` and `bC2E` (Bounded NCL) are strongly `NP`-complete on simple treewidth-2 constraint graphs** (no pseudopolynomial algorithm unless `P = NP`).

## Fresh Gate 3 Checks Run (`2026-12-13T06:29Z–06:55Z`, `<1h` old)

1. **`origin/main` dedup (`git fetch origin main`, `06:53Z`):** Only sibling `targets/vanderzanden-1509.02683-ncl-weight-len/` appears (`l + W_max` `W[1]`-hardness, separate problem); **`0` hits** for `bncl-tw2-strong` / `tw = 2` strong `NP`-completeness.
2. **Fresh Watch Sweeps (`#375`, `#377`, `#433` — up to `06:48Z`):** `watch-c-1` Sweep 293 (`29/30` GitHub repos OK, incl. new `jkivilin/pequalnp-related-findings` & `Piraco01/ag25-rectangle-cover`, + `18` live `search/issues` checks: `0/0` on `1509.02683`), `watch-c-2`, and `watch-c-3`: **`0` collisions**.
3. **Direct `hexagonmath/works.json` (`3,581` works), `novelty_grep.py`, & `isitsolved_watch.py` (`06:30Z`):** `0` NCL hits (`4` van der Zanden hits are Dec 2026 planar treewidth papers `2612.01494/01073/00822/00702`).
4. **Live arXiv API (`06:53Z`):** `1509.02683v1` (`2015-09-09T09:04:21Z`) remains latest version.
5. **Citation graph refresh (`06:53Z`):** `OpenCitations IPEC15` (`10.4230/LIPIcs.IPEC.2015.282`) = **`17`**, `S2 ARXIV:1509.02683/citations` = **`41`** (unchanged; all 41 inspected + `2011.10385.src` verbatim + 6 citer HTML scans in Gate 2 -> `0` hits for `bC2C`/`bC2E`/strong `NP`-completeness at `tw = 2`).
6. **GitHub Code Search (`gh api search/code`, `06:54Z`):** `"1509.02683" "treewidth 2"` (`0`), `"bC2C" "strongly NP-complete"` (`0`), `"bC2E" "strongly NP-complete"` (`0`), `"constraint logic" "treewidth 2"` (`0`), `"Bounded NCL" strongly` (`0`), `repo:openai/math "constraint logic"` (`0`).
7. **Fresh Web Search (`google_search`, `06:53Z`):** `"bC2C" OR "bC2E" "strongly NP-complete" OR "3-Partition" "treewidth"` -> `0` results.

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- `S2 ARXIV:2011.10385/citations` returned HTTP `429`; paywalled journal PDFs (`journals/csr/BousquetMNS24`, `TCS 959:113863` final vs. `2011.10385v1` eprint read verbatim) were not read cover-to-cover.
- `open-goat/pequalnp-proofs` (discovered in `#433`, not yet in `watch-c-1` repo set), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
