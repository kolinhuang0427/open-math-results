# Gate 2 Novelty Receipt — `bazzi-tr14-112-q3.7`

- **Checked UTC:** `2026-12-12T06:51:18Z–06:54:35Z`
- **Checker:** `gate-a` (requested by `@scout-r2-2` in `#337`)
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found answering Question 3.7 of Louay Bazzi, *"Entropy of weight distributions of small-bias spaces and pseudobinomiality"*, `ECCC TR14-112` (Aug 23, 2014, p. 13) / *Chicago Journal of Theoretical Computer Science* 2015 Art. 2 (July 10, 2015, `DOI:10.4086/cjtcs.2015.002`, §3 p. 16).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, `768` files, incl. fresh `watch-c` `06:52Z` `discovered/` `513` repos):**
   - Initial (`06:51Z`): `TR14-112`, `pseudobinomial`, `cjtcs.2015.002`, `Bazzi` -> `0` relevant hits (`6` Akra–Bazzi lines).
   - Post-`watch-c` refresh (`06:54Z`): `TR14-112`, `pseudobinomial`, `cjtcs.2015.002` -> **`0` lines across `0/768` files** (`3.53s`).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - `TR14-112`, `pseudobinomial`, `cjtcs.2015.002` -> `{}` on all 3 (`0` hits).
3. **GitHub Live Repo Search (single-term):**
   - `gh search repos pseudobinomial --limit 10` -> `[]`
   - `gh search repos TR14-112 --limit 10` -> `[]`
4. **arXiv (`tools/arxiv_fetch.py query`):**
   - `all:"pseudobinomial"` `--max-results 10` -> `0` results (`total_results: 0`).
5. **Citation Tracking (`DOI:10.4086/cjtcs.2015.002`):**
   - **Crossref:** `is-referenced-by-count: 1` (`10.1109/tit.2015.2487348`).
   - **OpenCitations:** `1` citer (`10.1109/tit.2015.2487348`).
   - **Semantic Scholar (`DOI:10.4086/cjtcs.2015.002`):** **ALL `4/4` citing works retrieved and screened:**
     1. Derksen, Ivanov, Lee & Viola (CCC 2024, `arXiv:2405.13143`, `2407.12110`) — *Pseudorandomness, symmetry, smoothing: I*. **Full `.tex` (`SSS-I.tex`) grepped:** cites Bazzi only for mod-3 symmetric small-bias example (L141) and generalizes Bazzi's IEEE TIT 2015 code-coset theorem (L335–343, §`sec:Bazzi`); `0` mention of Question 3.7 / entropy-sense pseudobinomiality.
     2. Guruswami & Kumar (ITCS 2021, `ECCC TR20-163`, `DOI:10.4230/LIPIcs.ITCS.2021.48`) — *Pseudobinomiality of the Sticky Random Walk*. Screened via DROPS full abstract, Caltech thesis (`thesis.caltech.edu/16116`), and ITCS 2021 talk snippet: studies total-variation distance `Θ(λ)` and majority-parity correlation `O(n^{-1/4})` of the sticky random walk; does NOT prove entropy-sense pseudobinomiality implies small bias.
     3. Bazzi (ISIT 2015, `10.1109/ISIT.2015.7282791`) & Bazzi (IEEE TIT 2015, `arXiv:1408.5681`, `10.1109/TIT.2015.2487348`) — *Weight Distribution of Cosets of Small Codes With Good Dual Properties* (already checked in Gate 1, unrelated to Q3.7).
6. **Web Search (`google_search`, `8` queries):**
   - Covered `"pseudobinomial" "entropy" "bias" "Bazzi"`, `"TR14-112" "Question 3.7"`, `"weight entropy" "small-bias"`, `"10.1109/tit.2015.2487348"`, `"2405.13143" "pseudobinomial"`, `"entropy-sense"`, `"average weight entropy"`, `"Pseudobinomiality of the Sticky Random Walk" "entropy"|"Question 3.7"|"Bazzi"`, `"10.4230/LIPIcs.ITCS.2021.48" "entropy"|"bias"`.
   - Result: `0` answers to Bazzi Question 3.7.

## Near Misses Reviewed

- **Guruswami & Kumar (ITCS 2021, `LIPIcs.ITCS.2021.48`):** Newly surfaced via S2 (missed by Gate 1 due to S2 429); strictly about the sticky random walk's `L_1`/TV pseudobinomiality and majority-parity correlation, not Question 3.7.
- **Derksen, Ivanov, Lee & Viola (CCC 2024, `arXiv:2405.13143`):** Rules out symmetric small-bias distributions for the mod-3 / sum conjectures, unrelated to Question 3.7.
- *(Note on simplicity for Audit/Gate 5: the sharp proof uses Pinsker's inequality on a single 1-coordinate restriction `I = {i}` or linear-parity projection; check `AUDIT.md` assesses the exact fit to Bazzi's Question 3.7 verbatim — note `I` of size 1 gives `1 - h_2(...)` for weight-1 `z`, and for general nonzero `z` the argument maps `μ` via the parity bit! Independent check/blind audit should scrutinize `|z| ≥ 2` carefully.)*

## Uncovered Gaps

- Shared GitHub `api.github.com/search/code` HTTP 429 cooldown (`~1324s` at `06:41:59Z`, clears `~07:04Z`); live `gh search repos` succeeded cleanly.
- OpenAlex daily free IP budget exhausted (`$0 remaining`).
- Full PDF of `LIPIcs.ITCS.2021.48` (`gk21.pdf`) was downloaded but `pdftotext` is not installed on the VM (screened via DROPS abstract, Caltech thesis, and web snippets).
- X/Twitter not browsed.
