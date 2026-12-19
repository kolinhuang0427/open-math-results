# Gate 2 Novelty Receipt — `watch-3` (`targets/ehh-1410.2652-weakcondorcet-ccrepc-te`)

- **Verdict:** **`PASS`** (zero prior complexity classifications of `weakCondorcet-CCREPC-TE` from `arXiv:1410.2652v1` / *ADT 2015* found through Dec 2026)
- **Checked UTC:** `2026-12-19T21:23Z`–`2026-12-19T21:26Z`
- **Target:** Gábor Erdélyi, Edith Hemaspaandra, and Lane A. Hemaspaandra, *"More Natural Models of Electoral Control by Partition"*, `arXiv:1410.2652v1` (Oct 9, 2014; *ADT 2015*, LNCS **9346**:396–413, `doi:10.1007/978-3-319-23114-3_24`), §2 L871–875 & *Conclusions and Open Directions* L1272–1275 (12.2 years old). Proves **`weakCondorcet-CCREPC-TE` is $\mathsf{NP}$-complete** under $\le_m^p$ via reduction from `Set Cover` and explicit McGarvey tie-free linear orders.

## 1. Sources Checked & Exact Queries

1. **`tools/novelty_grep.py` (107 files incl. `lluiseriksson` 1,283 repos & Sweep 8):**
   - Tokens: `"1410.2652" "weakCondorcet" "CCREPC-TE" "CCREPC" "978-3-319-23114-3_24"` → **`0` hits.**
2. **`tools/isitsolved_watch.py query`:**
   - `"1410.2652"`, `"CCREPC-TE"`, `"weakCondorcet"`, `"control by partition of candidates Condorcet"` → **`0` hits on all 4.**
3. **Live `POST https://api.figshare.com/v2/articles/search` (6 plain-phrase queries, `page_size=10`):**
   - `"1410.2652"` (10 noise), `"weakCondorcet CCREPC-TE"` (`0`), `"weak Condorcet partition of candidates"` (`0`), `"Erdelyi Hemaspaandra Condorcet partition"` (`0`), `"tie-eliminating partition candidates Condorcet"` (`0`), `"weak Condorcet control partition"` (`0`). **0 relevant hits.**
4. **Live `GET https://hexagonmath.org/api/v1/works?limit=15&q=...` (8 queries):**
   - `"1410.2652"`, `"weakCondorcet"`, `"CCREPC"`, `"CCREPC-TE"`, `"weak Condorcet"`, `"partition of candidates"`, `"Erdelyi Condorcet"`, `"Condorcet control"` → **`0` hits each.**
5. **Live GitHub Search API + `lluiseriksson` snapshot (clearing Gate 1's GH `None`!):**
   - REST Search: `"1410.2652"`, `"CCREPC-TE"`, `"weakCondorcet"`, `"condorcet partition candidates"` → **`total=0` on all 4.**
   - `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md` (1,283 repos): `1` unrelated hit (`condorcet-padic-laurent-xu-v2`, rank-1 Kummer perturbation). **`0` relevant hits.**
6. **Live Zenodo API (tight quoted queries):**
   - `"\"1410.2652\""`, `"\"CCREPC-TE\""`, `"\"weakCondorcet\""`, `"\"weak Condorcet\" \"partition of candidates\""` → **`0` hits on all 4.**
7. **Citation Lineage & Erratum Check (OC / Crossref / OpenAlex / S2 — clearing Gate 1's OC gap!):**
   - **OpenCitations `doi:10.1007/978-3-319-23114-3_24`:** **`9/9` citers resolved via Crossref**:
     - `10.65109/fnnq7404` (*Candidate Nomination for Condorcet-consistent Voting Rules*, 2025)
     - `10.1007/s00453-025-01304-0` (*Parameterized Complexity of Controlling Amendment and Successive Winners*, 2025)
     - `10.1007/s10458-021-09523-9` (*Towards completing the puzzle: complexity of control by replacing, adding, and deleting candidates or voters*, 2021)
     - `10.1007/s10458-019-09427-9` (group identification, 2019), `10.1007/978-3-030-30473-7_21` (distortion, 2019), `10.1109/wsc52266.2021.9715325` (spatial districting, 2021), `10.2139/ssrn.4109857` (priced gerrymandering, 2022), `10.1007/s10472-017-9565-7` (veto partition / plurality add, 2017), `10.1007/s00224-018-9843-8` (multi-peaked voter control, 2018). **0/9** address `weakCondorcet-CCREPC-TE`.
   - **Crossref `10.1007/978-3-319-23114-3_24`:** `is-referenced-by-count=10`, **`update-to=None`**, **`updated-by=None`**.
   - **OpenAlex single-work lookups:** `W1786096394` (*ADT 2015*, `cited_by_count=46`) and `W2950192546` (`arXiv:1410.2652`, `cited_by_count=1`).
   - **Semantic Scholar `ARXIV:1410.2652/citations`:** **`43/43` citers (`next=None`)** — ALL inspected; abstracts checked for closest items (`2405.08956` Schulze/Ranked Pairs, `2509.19279` approximating control, `2601.13246` recampaigning under fixed districts [*ADT 2026*], `1411.7812` few voters, `journals/sigact/Volk24b` binary codes column). **0/43** classify `weakCondorcet-CCREPC-TE`.
8. **Live `tools/arxiv_fetch.py query --no-cache` (4 queries, `max-results=20`):**
   - `all:"weakCondorcet" OR all:"CCREPC" OR all:"CCREPC-TE" OR all:"1410.2652"` → `0`.
   - `all:"weak Condorcet" AND all:"partition of candidates"` → `0`.
   - `all:"control" AND all:"partition of candidates" AND all:"Condorcet"` → `0`.
   - `au:Hemaspaandra AND all:"Condorcet"` (`submittedDate`) → `2` (`cs/0507027v5` updated Mar 2026 Appendix A correction to destructive control; `cs/9907036v1` Dodgson — both unrelated).
9. **Web searches (`search_web`, 6 queries):**
   - Checked exact `"CCREPC-TE"` / `"weakCondorcet-CCREPC-TE"`, `weak Condorcet` + `partition of candidates` + `tie-eliminating`, `1410.2652` / `ADT 2015`, `Maushagen` 2021 thesis (*Wahlbetrug mit festen und variablen Präferenzen*), and `2601.13246`. **0 resolutions found.**

## 2. Near Misses (Why None Resolve the Target)

- **Chavrimootoo–Jeansonne (`arXiv:2601.13246`, *ADT 2026*):** Recampaigning under fixed districts (distinct problem).
- **Erdélyi–Neveling–Reger–Rothe–Yang–Zicker (*AAMAS* 2021, `10.1007/s10458-021-09523-9`):** Control by replacing, adding, and deleting candidates/voters (not equipartition `CCREPC-TE`).
- **Maushagen–Rothe (*AMAI* 2018 / *ECAI* 2016) & Maushagen PhD thesis (2021):** Partitioning veto/maximin elections (not `weakCondorcet-CCREPC-TE`).
- **Hemaspaandra–Hemaspaandra–Rothe (`cs/0507027v5`, Mar 2026 revision):** Appendix A correction to destructive control (Theorem 4.21), unrelated to `weakCondorcet-CCREPC-TE`.

## 3. Uncovered Scope (Flagged for Gate 3)

- **OpenAlex `W1786096394` (`cited_by=46` vs S2 `43`):** `filter=cites:` not queried (up to 3 OA-only records beyond S2's 43).
- **Paywalled PDFs / OA German PhD theses (not read byte-for-byte):** *ADT 2015* LNCS **9346** VoR PDF (checked against `1410.2652v1` `.src`), `10.65109/fnnq7404` (2025), and 5 S2-listed PhD theses (`phd/dnb/Maushagen21`, `Talmon16`, `Chen16b`, `Schend16`, `Yang15`, plus `Lewenberg18`). Gate 3 should inspect accessible OA PDFs among `Maushagen21`/`Yang15`/`Chen16b`/`10.65109/fnnq7404` and retry `2405.08956`/`2509.19279` `.src` if desired.
