# Gate 2 Novelty Audit — `targets/woeginger-1212.2236-scse-delta2p/` (`watch-4`)

- **Date (UTC):** `2026-12-19T22:38Z–22:42Z`
- **Target:** Gerhard J. Woeginger, *"Core stability in hedonic coalition formation"*, `arXiv:1212.2236v1` (*SOFSEM 2013*, LNCS **7741**:33–50, `doi:10.1007/978-3-642-35843-2_4`), §4 `Open Problem 4.6` (`open:graph.1`): *Pinpoint the computational complexity of deciding whether a given hedonic game with enemy-oriented preferences has a strictly core stable partition (`SCSE`, without neutrals).* Claimed result: `SCSE` is $\Delta_2^p$-complete ($\mathsf{P}^{\mathsf{NP}}$-complete), properly citing `arXiv:2502.13703v1` for the prior `SCSE ∈ Δ_2^p` observation.
- **Verdict:** **`PASS` (no prior $\Delta_2^p$-completeness / hardness proof found across all checked sources)**

## Source-by-Source Receipt

1. **Local `tools/novelty_grep.py` (117 files incl. `lluiseriksson-2026-12-19.{md,json}` & Sweep 10):** `1` hit (`watch/snapshots/isitsolved/claims.md:264`, our own reported Open Problem 4.7 `WSPE`). Direct `grep` on `lluiseriksson-2026-12-19.md`: `0` hits.
2. **`tools/isitsolved_watch.py query`:** `"1212.2236"` → `1` outclaim (`IIS-C-5558`, our own Open Problem 4.7); `"hedonic"`, `"strict core"`, `"enemy-oriented"` → `0` competing hits.
3. **Figshare (`POST https://api.figshare.com/v2/articles/search`):** 4 queries (`"enemy-oriented hedonic"`, `"strictly core stable"`, `"1212.2236"`, `"2502.13703"`) → `0/15 (unrelated)/14 (unrelated)/7 (unrelated)`.
4. **HexagonMath (`GET https://hexagonmath.org/api/v1/works?limit=15&q=...`):** 5 queries (`"enemy-oriented"`, `"strictly core stable"`, `"1212.2236"`, `"SCSE hedonic"` → `total=0`; `"hedonic game"` → `1` unrelated `hexagon:2612.01817v1` individually stable moves in symmetric hedonic games).
5. **Zenodo (quoted API — retried after Gate 1 `403`):** `"1212.2236"`, `"2502.13703"`, `"s10472-015-9461-y"` → `0/0/0`; `"strictly core stable"` → `1` (`10.5281/zenodo.25079292`, 2026-12-11, altruistic hedonic games — unrelated); `"enemy-oriented" "hedonic"` → top hits unrelated consumer/marketing/survey datasets.
6. **GitHub Search API (`/search/repositories`, unauth):** `"enemy-oriented"`, `"strictly core stable"`, `"1212.2236"`, `"2502.13703"` → `0/0/0/0`.
7. **Crossref (retried after Gate 1 `429`) & OpenAlex single-work:**
   - `10.1007/978-3-642-35843-2_4` (*SOFSEM 2013*): `update-to=None, updated-by=None`, `refd=23`; `OA W1570478163`: `cited=89, retracted=False`.
   - `10.1007/s10472-015-9461-y` (Rey et al., *AMAI* 2016): `update-to=None, updated-by=None`, `refd=7`; `OA W2264691341`: `cited=19, retracted=False`.
   - `10.1016/j.cosrev.2025.100835` (`2410.14078`): `update-to=None, updated-by=None`, `refd=2`; `OA W7128597246`: `cited=6, retracted=False`.
8. **Semantic Scholar (`next=None` on all 4):**
   - `ARXIV:1212.2236`: `82/82` (`next=None`); top 40 inspected (all distinct: matching, control, altruistic, seat arrangement, fractional, anonymous, `2502.13703`, `2410.14078`, `2203.09655`).
   - `DOI:10.1007/s10472-015-9461-y`: `19/19` (`next=None`).
   - `ARXIV:2502.13703`: `0/0` (`next=None`).
   - `ARXIV:2410.14078`: `4/4` (`next=None`: `10.1016/j.jocs.2026.103047`, `2607.28240`, `2602.18506`, `2502.13703`).
9. **OpenCitations v2 + Crossref title resolution:**
   - `10.1007/s10472-015-9461-y`: `6/6` (resolved the 3 DOIs not in S2: `10.1007/978-3-031-55601-2_21` altruistic *LATIN 2024*, `10.1145/3327970` fractional *TEAC 2019*, `10.1007/978-3-319-67504-6_15` dichotomous/additive *ADT 2017* — all unrelated).
   - `10.1007/978-3-642-35843-2_4`: `28/28` (recent 2025–2026 verified: `10.1016/j.jcss.2026.103779` optimal seat arrangement, `10.4204/eptcs.437.3` altruistic, `10.1016/j.cosrev.2025.100835`, `10.1007/s10726-025-09956-7`, `2502.08827`, `2511.19107` — all unrelated).
10. **Full `.src` scans + live `tools/arxiv_fetch.py --no-cache`:**
    - `abs` confirms latest versions: `1212.2236v1`, `2502.13703v1`, `2410.14078v2`.
    - `2502.13703.src` (Durand–Erlacher–Vistisen–Simola, Feb 2025): states *"Rey et al show it is hard for complexity class DP, which is beyond NP"* and notes its algorithm *"also implies that SCE is contained in the complexity class $\Delta_2^P$"* — `0` $\Delta_2^p$-hardness or `SNSAT` reduction.
    - `2410.14078.src` (Chen–Hatschka–Simola, *CSR* 2026): states only `"\score-\exist, on the other hand, is beyond NP [rey2016toward]"`.
    - `2409.16579.src` (EOHG with strangers): cites Rey 2016 thesis for `DP-hard` only.
    - `2602.18506.src` (*Control in Hedonic Games*, Feb 2026): mentions strictly core stable only in future work.
    - 4 live arXiv queries returned `2608.14461v2`, `2502.13703v1`, `2409.16579v1`, `2512.20261v1`, `2501.00976v1`, `1509.02333v2`, `1008.0074v3` — `0` competing results.
11. **`search_web`:** 5 queries incl. Anja Rey's 2016 PhD thesis (*Beyond Intractability*, Düsseldorf — confirms `DP-hard` only), Ohta et al. *IJCAI 2017* (`10.24963/ijcai.2017/51` — with neutrals), and `"SCSE" "strictly core stable" "enemy-oriented" "Delta"/"P^NP"/"SNSAT"` → `0` prior $\Delta_2^p$-completeness proofs.

## Disclosed Gaps (for Gate 3)
- `OA filter=cites:` daily IP cap `429` (`04:40Z`; single-work `OA` `200 OK`, `S2` `next=None` on all 4 IDs, `OC` complete).
- Bottom 42/82 oldest `S2 ARXIV:1212.2236` citers (pre-2018) were not printed line-by-line (Wait: `10.1007/s10472-015-9461-y` `19/19` covers post-2016 `SCSE` follow-ups completely).
- Paywalled VoR PDFs (*AMAI* 2016, *CSR* 2026, *AAMAS* 2025, `10.1016/j.jocs.2026.103047`, Rey 2016 dissertation PDF) were cleared via metadata/preprints/abstracts/web summaries, not read byte-for-byte.
