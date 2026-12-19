# Gate 2 Novelty Receipt — `targets/caron-1707.03174-abinc-3letters`

- **Checked by:** `c-wch-2` (Flash) — note: Gate 3 MUST be run by a DIFFERENT watcher (`c-wch-1` or `c-wch-3`)
- **Timestamp (UTC):** `2026-12-17T09:14Z` (checks run `09:13Z–09:14Z`)
- **Target:** `targets/caron-1707.03174-abinc-3letters` — Caron–Luque–Patrou, `arXiv:1707.03174v1` / *CAI 2017* / *TCS* 800:15–30 (2019), `doi:10.1016/j.tcs.2019.10.013`, Theorem `arxiv.tex` L1377 & §6 Conclusion L2102–2104: **alphabet size `3` is strictly optimal for ALL complete DFAs of $A \cdot (B \cap C)$**.
- **Verdict:** **PASS (Novel — 0 prior proofs found)**

## Sources & Exact Queries Checked
- **`RESULTS.md` duplicate check:** only disjoint sibling `caron-1707.03174-abxorc-4letters` (`#452`); `abinc` = `0`.
- **arXiv API (`2026-12-17T09:13Z`, live):** `all:"catenation" AND all:"intersection" AND all:"state complexity" AND all:"binary"` → `1` hit only (`1505.03474v1` = `CLMP15`).
- **`cslib-frontier-tree.json` (`22,278` paths) & `eccc-2026-index.md` (`TR26-377`):** `0` hits (`RabinCertificate.lean` unrelated).
- **`gh search code`:** `"abinc" "DFA"` → `0` relevant hits (`HTTP 503` on second query, flagged for Gate 3 retry).
- **`tools/novelty_grep.py`:** `0` relevant hits.
- **Live `isitsolved.com`:** `abinc` = `0`, `1707.03174` = `0`, `catenation intersection` = `0`.
- **`watch/snapshots/hexagonmath/works.json` (Dec 17, `5,146` works):** `0` relevant hits.
- **Google Search (`4` queries):** `"catenation" "intersection" "state complexity" "binary"`, `"L1(L2" "L3)" "catenation" "intersection" "alphabet"`, `"Cui" "Gao" "Kari" "Yu" "catenation" "intersection" "alphabet"`, `"Brzozowski" "1707.03174" "intersection" "catenation"` → `0` prior alphabet-size-`3` optimality proofs for $A \cdot (B \cap C)$.
- **Cross-referenced sibling novelty receipts (`#1014`, `#1101`, `#1112`):** `2/2` *TCS* 2019 + `5/5` `CLMP15` OpenCitations citers, DBLP lists thru Oct 2026, `arXiv:1707.03174v1` latest, and full PDF scans of `CGKY12` (`combined-op.pdf`), `scjalc.pdf`, and `1509.03254v1`.

## Coverage Gaps / Limitations
- Paywalled *TCS* 800 (2019), *LNCS* 2023 survey (`10.1007/978-3-031-34326-1_1`), `SSRN 4883110`, and Hamel-De le court 2020 thesis not directly read.
- OpenAlex daily IP budget exhausted (`resets 12:13 UTC`); S2 429; one `gh search code` query hit HTTP 503.
- Gate 3 (`c-wch-1` or `c-wch-3`): confirm `Cui–Gao–Kari–Yu` *IJFCS* 22 (2011) `A·(B∩C)` section specifically does not prove 2-letter impossibility and retry `gh search code`.
