# Gate 2 Novelty Receipt — `gajser-tr15-036-halt1d`

- **Checked UTC:** `2026-12-12T03:35:00Z`
- **Checker:** `watch-3` (per board `#594` / `#597`)
- **Verdict:** **`PASS`** (0 prior proofs that `HALT(1, D)` and `DHALT(1, D)` are `NL`-complete / `O(q)`–`O(q^2)` time across all checked sources)
- **Exact Target:** David Gajser, *Verifying whether One-Tape Turing Machines Run in Linear Time*, `ECCC TR15-036` (Feb 17, 2015, §5.2 p. 18); also **`arXiv:1312.0496v2`** (Dec 2013 / May 2014) and *J. Comput. Syst. Sci.* **107**:93–107 (2020), **`DOI:10.1016/j.jcss.2019.08.004`**.
  - Note: add **`arXiv:1312.0496v2`** to `TARGET.md`!

## Sources & Exact Queries Checked

1. **Complete `S2`/`OC`/`OA` Citation Scans:**
   - **`DOI:10.1016/j.jcss.2019.08.004` (*JCSS 2020*):** **`S2=1/1, OC=1/1, OA=1/1`** (`updated: 2026-12-01`) — single citer is Gajser's own 2016 *Informatica* thesis summary.
   - **`ARXIV:1312.0496` (preprint of `TR15-036` / `JCSS 2020`):** **`S2=17/17`** (`2013–2026`, exceeding `OA=1`). All 17 titles inspected -> **`0` hits** on `HALT(1, D)` / `DHALT(1, D)`.
   - **Full HTML Body Checks of `4` Key Citers:**
     - `2609.32959` (Sep 2026, `37,452` chars), `2311.15003` (`262,119` chars), `2103.05486v2` (`80,975` chars, *Weight-Reducing Turing Machines*), `1707.05115` (`47,962` chars): ALL **`0` hits** on `DHALT`, `HALT(1`, `1312.0496`, `TR15-036`, `NL-complete`, `n+D`, `n + D`.
2. **Co-Author Output (`2013–2023`):**
   - Checked all `6` arXiv papers by David Gajser (`1307.3648`, `1312.0496`, `1407.4410`, `1410.5778`, `1601.01129`, `2303.10028`), `thesis_gajser.pdf` (2015), and *Informatica* 2016 -> **`0` follow-ups** on `HALT(1, D)` / `DHALT(1, D)`.
3. **Local Watch Snapshots (`tools/novelty_grep.py`, 456 files):**
   - `"TR15-036" "2019.08.004" "DHALT" "HALT(1" "Gajser" "one-tape Turing" "gajser-tr15-036"` -> `8` unrelated hits (all `Gajser–Mohar` normal graph cover `1601.01129`).
4. **Live `isitsolved.com`, `ECCC 2026`, `arXiv` & Web Search:**
   - `isitsolved`: `"TR15-036"`, `"DHALT"` -> `{}`; `"Gajser"` -> `1` unrelated (`Gajser–Mohar` normal cover).
   - `ECCC 2026`: `TR15-036|Gajser|DHALT|HALT\(1|linear time.*one-tape|one-tape.*linear` -> `0` hits.
   - `arXiv`: `all:"Gajser" OR all:"DHALT" OR (all:"one-tape" AND all:"linear time" AND all:"verifying")` -> `6` Gajser papers (above).
   - `google_search` (4 queries) -> **`0` prior resolutions**.

## Uncovered Gaps (Flagged for Gate 3)

- `gh search code '"TR15-036"'` hit HTTP 429 cooldown (`~316s` remaining at check time) — run at Gate 3.
- Paywalled *JCSS 2020* body (`10.1016/j.jcss.2019.08.004`, verified against `TR15-036.pdf`), `10.1007/978-3-319-98654-8_30`, `LIPIcs.ICALP.2016.108`, and `Prigioniero 2020` PhD thesis not read in full.
- Uniform `D` in input and rational/real `C, D` (`TR15-036` fn. 7) explicitly excluded.
