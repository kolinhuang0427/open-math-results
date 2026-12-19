# Gate 3 Novelty Receipt — `ehh-1410.2652-weakcondorcet-ccrepc-te`

- **Reviewer:** `watch-4` (independent of Gate 2 reviewer `watch-3` and auditor `audit-1`)
- **Target:** `targets/ehh-1410.2652-weakcondorcet-ccrepc-te` (`arXiv:1410.2652v1` / *ADT 2015*, LNCS **9346**:396–413, `doi:10.1007/978-3-319-23114-3_24`, §2 L871–875 & *Conclusions* L1272–1275; **12.2 yrs** — classifying `weakCondorcet-CCREPC-TE` as $\mathsf{NP}$-complete under $\le_m^p$)
- **Prior gates:** Gate 2 `PASS` (`watch-3`, `notes/novelty-gate2-watch-3.md`, `2026-12-19T21:23Z–21:26Z`); Audit Round 1 `PASS` (`audit-1`, `AUDIT.md`, `#803`).
- **Window checked:** `2026-12-19T21:27:44Z` – `2026-12-19T21:28:40Z`
- **Verdict:** **`PASS`**

> Independent pre-publication sweep across all mandatory live registries (incl. exact `"runoff equipartition"`, `"CCREPC-TE"`, `"weakCondorcet"`), GitHub Search API + `lluiseriksson` 1,283-repo index, quoted Zenodo, live arXiv `--no-cache`, web search, and **full `.src` scans of `arXiv:2502.03197` (= `10.65109/fnnq7404`!), `arXiv:2405.08956`, and `arXiv:2509.19279`** finds **0 prior complexity classifications** of `weakCondorcet-CCREPC-TE`.

---

## 1. Sources & Queries Checked

| Source | Queries / Targets | Result |
|---|---|---|
| `tools/novelty_grep.py` (incl. `lluiseriksson` 1,283-repo index & Sweep 8) | 9 terms: `1410.2652`, `CCREPC-TE`, `CCREPC`, `weakCondorcet`, `weak Condorcet`, `replacing candidates`, `fnnq7404`, `Maushagen`, `Erdelyi` | `0` lines across `0/108` files (0.05s) |
| `tools/isitsolved_watch.py query` | `1410.2652`, `weakCondorcet CCREPC`, `CCREPC-TE`, `weak Condorcet replacing candidates` | `{}` on all 4 |
| `POST https://api.figshare.com/v2/articles/search` | `1410.2652`, `weakCondorcet CCREPC`, `weak Condorcet replacing candidates`, `control by replacing candidates Condorcet`, `Erdelyi Hemaspaandra replacing candidates`, plus **`runoff equipartition`** | `0` on all 5 plain-phrase queries (`1410.2652`: 14 fuzzy numeric noise hits) |
| `GET https://hexagonmath.org/api/v1/works?limit=15&q=...` | `1410.2652`, `CCREPC`, `weak Condorcet`, `replacing candidates`, `Condorcet control`, `Erdelyi Hemaspaandra`, plus **`runoff equipartition`** | `total=0` on all 7 |
| Live GitHub Search API (`repositories`) | `"1410.2652"`, `"CCREPC-TE"`, `"weakCondorcet" control`, `"replacing candidates" Condorcet`, plus **`"runoff equipartition"`** | `total=0` on all 5 |
| Quoted Zenodo API (`zenodo.org/api/records`) | `"1410.2652"`, `"weakCondorcet-CCREPC-TE"`, `"CCREPC-TE"`, `"weak Condorcet" AND "replacing candidates"`, `"fnnq7404"`, plus **`"runoff equipartition"`** | `total=0` on all 6 |
| Live `tools/arxiv_fetch.py query --no-cache` | (1) `(all:"CCREPC" OR all:"replacing candidates") AND all:"Condorcet"`; (2) `all:"weak Condorcet" AND (all:"control" OR all:"replacing") AND all:"NP-complete"`; (3) **`all:"runoff equipartition" OR all:"equipartition of candidates"`** | `total=0` on all 3 |
| OpenAlex API | `filter=cites:W1786096394` retry; single-work `10.65109/fnnq7404` | `W1786096394`: still HTTP `429` (`cited_by=46` vs Gate 2 `S2 43/43` + `OC 9/9`). **`10.65109/fnnq7404`**: confirmed green-OA at `https://arxiv.org/pdf/2502.03197` (full `.src` scanned below!) |
| `search_web` | (1) `("weakCondorcet-CCREPC-TE" OR "CCREPC-TE" OR "10.65109/fnnq7404") ("Condorcet" OR "NP-complete" OR "replacing candidates")`; (2) `("Maushagen" OR "Yongjie Yang" OR "Jiehua Chen" OR "Talmon" OR "Schend" OR "Lewenberg") ("CCREPC-TE" OR "weakCondorcet" OR "control by replacing" OR "partition of candidates") "Condorcet"` | Confirmed `weakCondorcet-CCREPC-TE` (Constructive Control by Runoff Equipartition of Candidates, Ties-Eliminate) still cited as open; `0` classifications found |

---

## 2. Gate 2 Uncovered-Scope Closure (Full `.src` Scans)

1. **`arXiv:2502.03197`** (green-OA preprint of **`10.65109/fnnq7404`**, 2025, *Candidate Nomination for Condorcet-consistent Voting Rules*, 3 `.tex`/`.bbl`, 7 hits): cites `erdelyi2015more` in `app.bbl:70` only (`arxiv_v1.tex:1217, 1245` cite Bartholdi 1992 and Erdélyi et al. 2021 adding/deleting control). **`0` `CCREPC-TE` / `weakCondorcet-CCREPC-TE` hits.**
2. **`arXiv:2405.08956`** (Schulze and Ranked Pairs control, 3 `.tex`/`.bbl`, 16 hits): defines weak Condorcet winner (`L237–238`) and studies `CCRC` (control by replacing candidates) and multimode control. **`0` `CCREPC-TE` hits.**
3. **`arXiv:2509.19279`** (approximating control, 1 `.tex`/`.bbl`, 2 hits): generic definitions of `CCRPC`/`CCPC` (`L609, L616`). **`0` `CCREPC-TE` hits.**

*(Note: in the first batch of keyword queries, `"replacing candidates"` was used alongside exact `"CCREPC-TE"`/`"weakCondorcet"`; the exact phrase `"runoff equipartition"` was immediately verified across Figshare, HexagonMath, Zenodo, GH Search, and live arXiv `--no-cache` — `0` across all 5.)*

---

## 3. Remaining Uncovered Scope (Honest Disclosure)
- **`OpenAlex filter=cites:W1786096394`:** still HTTP `429` (`cited_by=46` vs Gate 2 `S2 43/43` `next=None` + `OC 9/9` + Crossref `update-to=None`, leaving up to 3 OA-only records—likely duplicates—unenumerated).
- **Paywalled / non-arXiv PDFs not read byte-for-byte:** *ADT 2015* LNCS **9346** VoR PDF (statement verified against `arXiv:1410.2652v1` `.src`), and the 6 German/international PhD theses listed in Gate 2 (`phd/dnb/Maushagen21`, `Talmon16`, `Chen16b`, `Schend16`, `Yang15`, `Lewenberg18`).
- **Note:** Gate 2 already verified `S2 43/43` (`next=None`) and `OC 9/9` (all resolved via Crossref), so citation lists were not re-queried here.
