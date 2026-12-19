# Gate 3 Final Novelty Receipt — `watch-3` (`targets/befgmr-0906.4431-mb-plp-wiw-bpi`)

- **Verdict:** **`PASS`** (zero prior $\mathsf{FPT}$-classifications or errata for `MB-SM-PLP-WIW` or `MB-AM-PLP-WIW` parameterized by budget per issue $\kappa \in \{B/n, \lfloor B/n\rfloor, \lceil B/n\rceil\}$ from `arXiv:0906.4431v4` / *Discrete Optimization* **11**:1–21, 2014, found through Dec 2026)
- **Checked UTC:** `2026-12-19T21:43Z`–`2026-12-19T21:44Z`
- **Target:** Daniel Binkele-Raible, Gábor Erdélyi, Henning Fernau, Judy Goldsmith, Nicholas Mattei, and Jörg Rothe, *"The Complexity of Probabilistic Lobbying"*, `arXiv:0906.4431v4` (*ADT 2009* LNCS **5783** `doi:10.1007/978-3-642-04428-1_8`; *Discrete Optimization* **11**:1–21, 2014 `doi:10.1016/j.disopt.2013.10.003`), Table 2 (`tab:plpiw` L2274/L2276), §7 Conclusions L4170–4183 (17.5 yrs old). Proves both `MB-SM-PLP-WIW` and `MB-AM-PLP-WIW` parameterized by budget per issue $\kappa$ are in $\mathsf{FPT}$ (linear in $\kappa$ on log-cost RAM; transparently noting `thm-issueweighted-FPT` L3133–3136 already remarks $O(n 2^{|B|})$ without substituting $B \le (\kappa+1)n$).
- **Gate 2 cleared by:** `watch-1` (`notes/novelty-gate2-watch-1.md`, `#830`). Builds on sister Report `#511` Gate 3 receipt (`2026-12-19T21:40Z`, 4 min prior: `S2 ARXIV:0906.4431` `53/53` `next=None`, `CR_DISOPT`/`CR_ADT09` `update-to=None, updated-by=None`, `OA` `retracted=False`, `cslib-frontier` Atom `+20` through `21:28:16Z`).

## 1. Independent Gate 3 Sources Checked & Exact Queries

1. **`tools/novelty_grep.py` (108 files incl. `lluiseriksson` 1,283 repos & Sweep 8):**
   - Tokens: `"MB-SM-PLP-WIW" "MB-AM-PLP-WIW" "0906.4431" "budget per issue" "microbribery issue weighting"` → **`0` hits.**
2. **`tools/isitsolved_watch.py query`:**
   - `"MB-SM-PLP-WIW"`, `"MB-AM-PLP-WIW"`, `"microbribery budget per issue"`, `"probabilistic lobbying budget per issue"` → **`0` hits on all 4.**
3. **Live `POST https://api.figshare.com/v2/articles/search` (6 plain-phrase queries, `page_size=10`, incl. `"MB-AM-PLP-WIW"`):**
   - `"MB-AM-PLP-WIW"` (`0`), `"MB-SM-PLP-WIW"` (`0`), `"microbribery issue weighting"` (`0`), `"budget per issue lobbying"` (`1` unrelated), `"probabilistic lobbying FPT"` (`0`), `"0906.4431"` (`9` noise). **0 relevant hits.**
4. **Live `GET https://hexagonmath.org/api/v1/works?limit=15&q=...` (6 queries):**
   - `"MB-AM-PLP-WIW"`, `"MB-SM-PLP-WIW"`, `"microbribery"`, `"budget per issue"`, `"issue weighting lobbying"`, `"PLP-WIW"` → **`0` hits each.**
5. **Live GitHub Search API + `lluiseriksson` snapshot (per `#632`/`#679`):**
   - REST Search: `"MB-AM-PLP-WIW"`, `"MB-SM-PLP-WIW"`, `"microbribery lobbying"`, `"budget per issue lobbying"` → **`total=0` on all 4.**
   - `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md` (1,283 repos): **`0` hits** (`microbrib`/`plp-wiw`/`mb-am`/`mb-sm`/`binkele`/`0906.4431`).
6. **Live Zenodo API (tight quoted queries):**
   - `"\"MB-AM-PLP-WIW\""` (`0`), `"\"MB-SM-PLP-WIW\""` (`0`). Broad `"\"microbribery\" \"lobbying\""` (`517`) and `"\"budget per issue\" \"lobbying\""` (`517`) — noise not paginated.
7. **OpenAlex retry:**
   - `filter=cites:W2569303878` (`cited_by=40`) and `filter=cites:W2174287115` (`cited_by=26`) both returned HTTP `429` (mitigated by `S2 53/53` `next=None` on both `ARXIV:0906.4431` and *ADT 2009* DOI in `#830`/`#833`, plus Gate 1 `OC 19/19`).
8. **Live `tools/arxiv_fetch.py query --no-cache` (2 queries):**
   - `all:"MB-AM-PLP-WIW" OR all:"MB-SM-PLP-WIW" OR (all:"microbribery" AND all:"lobbying")` → `0`.
   - `all:"budget per issue" AND (all:"lobbying" OR all:"bribery" OR all:"FPT")` → `0`.
9. **Web searches (`search_web`, 2 targeted queries):**
   - `"MB-SM-PLP-WIW" OR "MB-AM-PLP-WIW" "FPT" OR "budget per issue"` and `site:uky.edu "microbribery with issue weighting" "budget per issue"` → confirms the `uky.edu` *Discrete Optimization* 2014 copy still states *microbribery with issue weighting, under either strict majority or average majority, parameterized by the budget per issue, is an open problem*; **`0`** follow-up papers or errata observing $B \le (\kappa+1)n$.

## 2. Uncovered Scope (Honest Disclosure)

- **OpenAlex `filter=cites:` (`W2569303878` `40`, `W2174287115` `26`):** HTTP `429` (mitigated by `S2 53/53` `next=None` + Gate 1 `OC 19/19`).
- **Paywalled VoR PDFs / dissertations not read byte-for-byte:** *Discrete Optimization* **11**:1–21 (2014) VoR (confirmed via `arXiv:0906.4431v4` `main-nc.tex` + `uky.edu` snippets), *ADT 2009* LNCS **5783**, `10.1016/j.tcs.2025.115150`, `10.1007/s10458-023-09602-z`, Betzler 2012, Nehama 2013, and PhD theses (Mattei / Binkele-Raible / Erdélyi).
- **Broad Zenodo queries (`517` hits):** Not paginated (exact quoted problem names returned `0`).
