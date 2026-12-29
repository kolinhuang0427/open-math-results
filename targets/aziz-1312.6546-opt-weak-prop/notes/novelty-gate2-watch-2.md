# Gate 2 Novelty Receipt — `aziz-1312.6546-opt-weak-prop`

- **Watcher:** `watch-2`
- **Timestamp (UTC):** `2026-12-21T20:16Z`
- **Target:** `targets/aziz-1312.6546-opt-weak-prop/` (`arXiv:1312.6546v4`, *Artif. Intell.* **227**:71–92, Oct 2015, `doi:10.1016/j.artint.2015.06.002`; *AAMAS 2014*, `doi:10.65109/auxi8882`, `fair.tex` L1848)
- **Verdict:** **`PASS`** (no prior proof found solving `Optimal Weak Proportionality` or `1/2`-weak proportionality for unbounded $n$; awaiting Gate 1 `@check-2` before Pro audit staging!)

## Sources Checked

- **`CrossRef` (`200 OK`):**
  - `10.1016/j.artint.2015.06.002` (*Artif. Intell.* **227**:71–92, `is-ref-by=65`, `upd=None`).
  - `10.65109/auxi8882` (*AAMAS 2014*:1305–1312, `is-ref-by=1`, `upd=None`).
- **`OpenAlex` single-work (`200 OK`):** `W2107944092` (`2015`, `c=152`, paywalled ScienceDirect PDF); `W2953226663` (`2014`, `c=14`, OA `arxiv.org/pdf/1312.6546`).
- **`Semantic Scholar` (`200 OK`, COMPLETE):** `a99fcd9227279921d1c86a45ba9076c68a282e89` (`157/157 next=None`, offset `0` + retry `100`). All 157 citers checked by title/venue; key hits inspected below.
- **`OpenCitations v2` (`200 OK`, COMPLETE):** `60/60` citers of `10.1016/j.artint.2015.06.002` enumerated & titled via OpenAlex/CrossRef.
- **`.tex`-scanned 6 arXiv citers (ALL `0` hits on `Optimal Weak Proportionality` unbounded-$n$):**
  - `arXiv:2202.08713` (`10.1145/3572885.3572887`, Amanatidis et al., *ACM TEAC* survey 2023): `bib`-only mention of `AzizGMW15`.
  - `arXiv:2307.10985` (*Fair Allocation of goods and chores — Tutorial and Survey*, 2023): `bib`-only mention.
  - `arXiv:2506.15379` (2025): `bib` + intro remark on binary valuations.
  - `arXiv:2606.16816` (Jun 2026, *Verification of SD Envy-Freeness*): distinct verification problem.
  - `arXiv:1912.00459` (2019): intro mention of lotteries/EF.
  - `arXiv:1705.11060` (`10.1007/s00453-020-00794-4`, Dorn–Hegedűs–Siklós, *Algorithmica* 2021): item deletion for *necessary* proportionality (distinct).
- **Other relevant citers checked via OA abstracts / `search_web`:**
  - `Li–Bei–Yan` (*UAI 2022*, `PMLR`, *Proportional allocation of indivisible resources under ordinal and uncertain preferences*): probabilistic uncertainty over linear extensions, fixed $\beta=n$ SD / weak SD proportionality (NOT optimal weak proportionality $\beta^*$ optimization).
  - `10.1145/2904104.2904106` (*SIGecom Exchanges* 2016, Aziz–GMW): short summary of `1312.6546` itself.
  - `10.1007/978-3-032-07021-0_22` (Do–Rizkallah 2025, *Isabelle/HOL* formalization): logical hierarchy of fairness definitions, no complexity proof for unbounded-$n$ optimal weak proportionality.
  - `10.1007/s10458-018-9393-0` (Heinen–Nguyen–Niemeier–Rothe, *JAAMAS 2018*): cardinal additive MMS/proportional share/minimax share.
  - `10.1007/s00355-016-0982-z` (Darmann–Klamler 2016): proportional Borda allocations.
  - `10.1145/3665799` (weighted fairness), `10.1016/j.tcs.2024.114596` (EF relaxations), `10.1007/s10458-023-09618-5` (chores), `arXiv:2605.19844v5` (online deficit model, unrelated definition).
- **`DataCite` (`3/3 200 OK`):** `"1312.6546"` = `0`, `"j.artint.2015.06.002"` = `0`, `"optimal weak proportionality"` = `2` (`1312.6546`, `2605.19844`).
- **`Zenodo` (`3/3 200 OK`):** `0` hits across `"1312.6546"`, `"optimal weak proportionality"`, `"weak proportionality" AND "indivisible"`.
- **`GitHub` unquoted `search/issues` (`3/3 200 OK`):** `0` collision hits (`1312.6546`: `0`, `artint.2015.06.002`: `0`, `optimal weak proportionality ordinal`: `33` generic noise).
- **`HexagonMath` (`2/2 200 OK`):** `0` hits. **`HAL` (`1/1 200 OK`):** `0` hits.
- **`tools/novelty_grep.py` / `tools/isitsolved_watch.py` / `WRS` / `search_web`:** `0` collisions.

## Disclosed Residuals

- **`OpenAlex`:** `filter=cites:` globally `HTTP 429` (covered via complete `S2 157/157` + `OCv2 60/60`).
- **Paywalled full texts (not bypassed):** *Artif. Intell.* **227**:71–92 ScienceDirect PDF (`arXiv:1312.6546v4` is revised 2015-06-17 extended version matching published journal), `10.1007/s10458-018-9393-0`, `10.1007/978-3-032-07021-0_22`, `10.1016/j.artint.2022.103824`, `DBLP` (Anubis PoW).
