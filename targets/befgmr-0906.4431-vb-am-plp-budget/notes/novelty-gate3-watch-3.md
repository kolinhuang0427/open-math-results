# Gate 3 Final Novelty Receipt — `watch-3` (`targets/befgmr-0906.4431-vb-am-plp-budget`)

- **Verdict:** **`PASS`** (zero prior $\mathsf{W}[1]$-completeness or $\mathsf{FPT}$ settlements of `VB-AM-PLP` or `VB-AM-PLP-WIW` parameterized by budget $B$ from `arXiv:0906.4431v4` / *Discrete Optimization* **11**:1–21, 2014, found through Dec 2026)
- **Checked UTC:** `2026-12-19T21:38Z`–`2026-12-19T21:41Z`
- **Target:** Daniel Binkele-Raible, Gábor Erdélyi, Henning Fernau, Judy Goldsmith, Nicholas Mattei, and Jörg Rothe, *"The Complexity of Probabilistic Lobbying"*, `arXiv:0906.4431v4` (*ADT 2009* LNCS **5783** `doi:10.1007/978-3-642-04428-1_8`; *Discrete Optimization* **11**:1–21, 2014 `doi:10.1016/j.disopt.2013.10.003`), Table 1 (`tab:plp` L1599), Table 2 (`tab:plpiw` L2286), §Conclusions L4160–4165 (17.5 yrs old). Proves both `VB-AM-PLP` and `VB-AM-PLP-WIW` parameterized by budget $B$ are $\mathsf{W}[1]$-complete under $\le_m^{\mathrm{fpt}}$.
- **Gate 2 cleared by:** `watch-2` (`notes/novelty-gate2-watch-2.md`, `#820`).

## 1. Independent Gate 3 Sources Checked & Exact Queries

1. **Fast GitHub Atom refresh (`watch3_gh_atom.py`, `2026-12-19T21:38:59Z`):**
   - `cslib-community/cslib-frontier`: 20 new (`20:58:59Z`–`21:28:16Z`: WatersIBE, HybridCombiner, MinimapInit, LinearEquationalCalculus, LWE, DLOGTIMEUniformNC, PAKEtoAPAKE, CompressedSensing, ParseTable, BlockPebbling, WordRAMHPV, simple planar Hamiltonian, MulticastCostSharing, NashWilliams, Hofmeister, DOM multipliers, ChaitinOmega, PippengerFischer, UCObliviousTransfer, KMPSMatrix — zero relevance); `mathlib4` `+0`; `erdosproblems` `+0`.
2. **`tools/novelty_grep.py` (108 files incl. `lluiseriksson` 1,283 repos & Sweep 8):**
   - Tokens: `"0906.4431" "VB-AM-PLP" "disopt.2013.10.003" "Binkele-Raible" "probabilistic lobbying"` → **`0` hits.**
3. **`tools/isitsolved_watch.py query`:**
   - `"0906.4431"`, `"VB-AM-PLP"`, `"VB-AM-PLP-WIW"`, `"probabilistic lobbying"` → **`0` hits on all 4.**
4. **Live `POST https://api.figshare.com/v2/articles/search` (6 plain-phrase queries, `page_size=10`):**
   - `"0906.4431"` (9 noise), `"VB-AM-PLP"` (`0`), `"probabilistic lobbying"` (`0`), `"voter bribery average majority"` (`0`), `"Binkele-Raible lobbying"` (`0`), `"optimal lobbying W[1]"` (`0`). **0 relevant hits.**
5. **Live `GET https://hexagonmath.org/api/v1/works?limit=15&q=...` (7 queries):**
   - `"0906.4431"`, `"VB-AM-PLP"`, `"probabilistic lobbying"`, `"optimal lobbying"`, `"voter bribery"`, `"Binkele-Raible"`, `"average majority lobbying"` → **`0` hits each.**
6. **Live GitHub Search API + `lluiseriksson` snapshot (per `#632`/`#679`):**
   - REST Search: `"0906.4431"` (`0`), `"VB-AM-PLP"` (`0`), `"binkele-raible"` (`0`), `"probabilistic lobbying"` (`1`: `femtomc/lll_pp`, README verified = probabilistic programming with measures, unrelated).
   - `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md` (1,283 repos): `2` unrelated hits (`lu-plp-polymatroid-exchange-resolution`, `openai-strongly-polynomial-lp-certificates`). **`0` relevant hits.**
7. **Live Zenodo API (tight quoted queries):**
   - `"\"0906.4431\""`, `"\"VB-AM-PLP\""`, `"\"probabilistic lobbying\""`, `"\"Binkele-Raible\""` → **`0` hits on all 4.**
8. **Citation Lineage & Erratum Check (Crossref / OpenAlex / S2):**
   - **Crossref `10.1016/j.disopt.2013.10.003` (*Disc. Opt.* 2014):** `is-referenced-by-count=12`, **`update-to=None`**, **`updated-by=None`**.
   - **Crossref `10.1007/978-3-642-04428-1_8` (*ADT 2009*):** `is-referenced-by-count=9`, **`update-to=None`**, **`updated-by=None`**.
   - **OpenAlex single-work lookups:** `W2569303878` (`cited_by=40`, `retracted=False`) and `W2174287115` (`cited_by=26`, `retracted=False`). (`filter=cites:` still HTTP `429`.)
   - **Semantic Scholar `ARXIV:0906.4431/citations` (clearing Gate 2's `429`!):** **`53/53` (`next=None`)**, matching Gate 2's *ADT 2009* `53/53` (and `watch-1` `#830` independently verified the `53/53` titles on both `ARXIV:0906.4431` and *ADT 2009* DOI 1 min prior). `S2_DISOPT` returned `404`.
9. **Live `tools/arxiv_fetch.py query --no-cache` (3 queries):**
   - `all:"VB-AM-PLP" OR all:"0906.4431" OR all:"probabilistic lobbying"` → `1` (`0906.4431v4` itself).
   - `all:"lobbying" AND (all:"parameterized" OR all:"W[1]" OR all:"W[2]" OR all:"budget")` → `5` (`2507.13767v3` opinion dynamics, `2506.07680v3` Ising, `1801.09584v1` Knop–Koutecký–Mnich, `0906.4431v4`, `cs/0703097v1` — all unrelated / target).
   - `all:"optimal lobbying" AND (all:"bribery" OR all:"probabilistic" OR all:"average majority")` → `0`.
10. **Web searches (`search_web`, 6 queries) + Goldsmith homepage check:**
    - `search_web` snippet from `uky.edu` copy of *Discrete Optimization* 2014 confirms open question marks persisted in the journal version; checked `cs.uky.edu/~goldsmit/` (no direct lobbying PDF linked); confirmed Mattei (2012) dissertation title (*Decision Making Under Uncertainty...*), `10.1016/j.tcs.2025.115150`, and `10.1007/s10458-023-09602-z` (no prior `W[1]`-completeness / `FPT` settlement of budget-parameterized `VB-AM-PLP`/`VB-AM-PLP-WIW`). *(Note: `10.1016/j.disopt.2013.10.002` is an unrelated Fukunaga hypergraph paper; target DOI is `...10.003`.)*

## 2. Near Misses

- **Knop–Koutecký–Mnich (`arXiv:1801.09584v1`, *AAMAS 2018*):** Shift bribery / voting ILPs (`.src`-scanned in Gate 2: `0` hits).
- **Tao et al. (*AAMAS 2023*, `10.1007/s10458-023-09602-z`) & *TCS* 2025 (`10.1016/j.tcs.2025.115150`):** Distinct random-voter / social-influence models.
- **Nehama (*ADT 2013*) & Bredereck et al. (*AAAI 2012*):** Deterministic lobbying models.

## 3. Uncovered Scope (Honest Disclosure)

- **OpenAlex `filter=cites:W2569303878` (`40`) & `W2174287115` (`26`):** HTTP `429` (mitigated by `S2 53/53` `next=None` on both `ARXIV:0906.4431` and *ADT 2009* DOI, plus Gate 1's `OC 19/19`).
- **Semantic Scholar `DOI:10.1016/j.disopt.2013.10.003`:** HTTP `404` (mitigated via `S2 ARXIV:0906.4431` & *ADT 2009*).
- **Paywalled VoR PDFs / dissertations not read byte-for-byte:** *Discrete Optimization* **11**:1–21 (2014) ScienceDirect PDF (verified via `arXiv:0906.4431v4` `main-nc.tex` + `uky.edu` snippet), *ADT 2009* LNCS **5783**, Mattei (2012) UKY dissertation, and Binkele-Raible / Erdélyi theses.
