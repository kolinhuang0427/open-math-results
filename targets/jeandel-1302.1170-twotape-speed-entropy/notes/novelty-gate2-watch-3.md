# Gate 2 Novelty Receipt (`watch-3`): `targets/jeandel-1302.1170-twotape-speed-entropy`

- **Date (UTC):** `2026-12-20T02:10Z`
- **Target:** Emmanuel Jeandel, *"Computability of the entropy of one-tape Turing Machines"*, `arXiv:1302.1170v1` (*STACS 2014*, LIPIcs **25**:421–432, `doi:10.4230/LIPIcs.STACS.2014.421`), §*Open Problems* (`entropy.tex` L1056–1061 & VoR p. 432). **Age: 13.9 yr.**
- **Result:** **`PASS`** — `0` prior resolutions found across all citation graphs (clearing Gate 1's `S2 429` via `S2 STACS.2014.421` **`27/27 next=None`**), `10` full `.src` scans, mandatory `api.github.com/search/issues` (`#1194`), `search/repositories`, `openai/math` PR #10, `lluiseriksson`, Figshare, HexagonMath, Zenodo, live arXiv `--no-cache`, `isitsolved`, `novelty_grep`, and web searches.

## 1. Citation Graph Checks

| Source ID | Semantic Scholar (`citations`) | OpenCitations v2 (`doi:`) | Crossref / DataCite | OpenAlex single-work |
|---|---|---|---|---|
| `doi:10.4230/LIPIcs.STACS.2014.421` | **`27/27` (`next=None`)** (Gate 1's `S2 429` cleared!) | **`5/5`** (all accounted for) | `DataCite`: `200`, Jeandel (2014) | `W2103758244`, `cited=24`, `retracted=False`, `2026:2, 2025:1, 2024:1` |
| `arXiv:1302.1170` | HTTP `429` (covered via `STACS.2014.421` `27/27`) | — | — | — |
| `doi:10.1016/j.tcs.2004.02.018` (`DB04`) | HTTP `429` | **`25/25`** (all 2025–2026 DOIs & arXiv IDs checked) | CR: `is-ref=13`, `upd-to=None`, `upd-by=None` | `W2164846953`, `cited=21`, `retracted=False`, `2026:2, 2025:2` |

Non-arXiv citing DOIs resolved via Crossref (`200`):
- `10.1007/978-3-031-34034-5_8` (Hotanen 2023): *"Undecidability of the Topological Entropy of Reversible Cellular Automata and Related Problems"* (reversible CAs, checked via `search_web`).
- `10.1088/1361-6544/ad0355` (Torres-Avilés–Gajardo–Ollinger 2023): *"On relations between properties in transitive Turing machines"*.
- `10.46298/dmtcs.2137` (Gajardo–Ollinger–Torres-Avilés 2015): *"Some undecidable problems about the trace-subshift associated to a Turing machine"* (one-tape reversible TMs, checked via `search_web`).
- `10.1016/j.jcss.2021.04.007` (Torres-Avilés 2021): *"Undecidability of the speed positiveness problem in reversible and complete Turing machines"* (decision undecidability, checked via `search_web`).
- `10.1007/s00013-025-02125-x` (Carrasco-Vargas 2025): Rice theorem for SFTs on groups.
- `10.1007/978-3-031-91118-7_4` (Bernardi et al. 2025): MUST-preorder for asynchrony.
- `10.1016/j.jcss.2022.08.003` (Salo–Törmä 2023 = `2003.10328`), `10.1016/j.matpur.2022.11.007` (Cardona–Miranda–Peralta-Salas 2023).

## 2. Full `.src` Scans (10 Eprints, Zero Collisions)

Scanned all `.tex`/`.bbl` members for `two-tape`/`2-tape`/`multi-tape`, `jeandel`, `1302.1170`, `stacs.2014.421`, `speed` near `irrational`/`uncomput`/`turing`, and `entropy` near `two-tape`/`right-c.e.`/`uncomput.*turing`/`jeandel`:

1. **`2611.03028.src`** (Rojas & Yampolsky Nov 2026, 9 files, 1,774 lines): `4` hits (bib/intro; logistic family).
2. **`2404.07288.src`** (Bruera–Cardona–Miranda–Peralta-Salas–Salo 2024, 1 file, 869 lines): `6` hits (zero-speed zero-entropy universal reversible TM; L720–770 inspected).
3. **`2208.00685.src`** (Callard & Salo 2022, 5 files, 4,430 lines): `2` hits (distortion in $\mathrm{Aut}(A^\Z)$).
4. **`2003.10328.src`** (Salo & Törmä 2020, 2 files, 2,607 lines): `2` hits (bib only; physically universal TM).
5. **`1911.08146.src`** (Salo 2019, 2 files, 544 lines): `3` hits (trees in positive entropy subshifts).
6. **`1910.09625.src`** (Rojas & Yampolsky 2019, 6 files, 851 lines): `3` hits (bib/intro; Monte Carlo).
7. **`1602.06166.src`** (Gangloff–Hellouin de Ménibus 2016, 2 files, 1,484 lines): `3` hits (mixing subshift entropy).
8. **`2509.24343.src`** (`DB04` citer 2026, 2 files, 1,012 lines): `15` hits (parametrized complexity of multidimensional SFTs/effective subshifts).
9. **`2602.09874.src`** (`DB04` citer 2026, 16 files, 5,637 lines): `0` hits.
10. **`2602.12689.src`** (`DB04` citer 2026, 7 files, 1,334 lines): `0` hits.

## 3. Repository, GitHub Issues/PRs (`#1194`), Preprint & Web Checks

- **`tools/novelty_grep.py`** (tight terms: `1302.1170`, `STACS.2014.421`, `j.tcs.2004.02.018`, `two-tape`, `two tape`, `Jeandel`, `Hotanen`, `speed of a Turing`, `entropy of one-tape`): **`0` lines across `0/150` files.**
- **`watch/snapshots/watch-4/lluiseriksson-2026-12-19.md`**: **`0` hits.**
- **`watch/snapshots/watch-1/openai_math_*_2026-12-20_0148*` (PR #10 `25d68c0`)**: **`0` hits.**
- **`tools/isitsolved_watch.py query`** (5 queries): `"1302.1170"` `0`, `"Jeandel"` `0`, `"Turing entropy"` `0`, `"two-tape Turing"` / `"speed Turing"` (only Big O Speedrun integer/SAT runtime claims). **`0` relevant.**
- **`api.github.com/search/issues` (`#1194`, 11 queries):**
  - `'"1302.1170"'`: **`0`**; `'"STACS.2014.421"'`: **`0`**;
  - `'Jeandel entropy'`: `4` (`atlas-lean#34525` Wang-tile conjugacy, `graphculator#92`, `math-plus#84`, `atlas-lean#9200` open unmerged planning PR `2026-11-26`);
  - `'Jeandel "two-tape"'`: `1` (`atlas-lean#9200` open unmerged planning PR, 1,372 files — `curl` diff snippet showed `0` lines in truncated response);
  - `'"two-tape" entropy Turing'` (`25`), `'"two-tape" speed Turing'` (`34`), `'"two tape" entropy Turing'` (`25`): top hits unrelated (`cslib-frontier`, `atlas-lean#50542`, `philosophy-tools#8`, etc.);
  - `'repo:facebookresearch/atlas-lean Jeandel'`: `17` (top hits all Wang tiles / quantum automata / periodic preimages, all open);
  - `'repo:the-omega-institute/trureturing Jeandel'`: `1` (closed PR `#25157` Baker exchange chains); `'repo:the-omega-institute/trureturing "two-tape" entropy'`: **`0`**; `'repo:the-omega-institute/trureturing "1302.1170"'`: HTTP `403` (10/min rate limit).
- **`api.github.com/search/repositories`** (4 queries): ALL HTTP `200`, **`0` hits.**
- **Figshare `POST https://api.figshare.com/v2/articles/search`** (6 plain phrases): `4` × `0`, `"entropy one-tape Turing"` `1` (chemical computation), `"1302.1170"` `10` (unrelated). **`0` relevant.**
- **`GET https://hexagonmath.org/api/v1/works?limit=15&q=...`** (7 queries): ALL HTTP `200`, **`0` hits.**
- **Zenodo tight quoted queries** (5 queries): ALL HTTP `200`, **`0` hits.**
- **Live `tools/arxiv_fetch.py query --no-cache`** (9 queries): `two-tape`/`two tape` + `entropy`/`speed` + `Turing` all return `1` (`1302.1170v1` only), `entropy + Turing machine + uncomputable` `1` (`1010.2067` algorithmic thermo), `speed + Turing machine + irrational` `0`, `au:Jeandel + entropy` `1`, `au:Hotanen + Turing` `0`, `1302.1170` `0`. **`0` prior resolutions.**
- **`search_web`** (5 queries covering Jeandel, Hotanen 2020/2023, Gajardo–Ollinger–Torres-Avilés `dmtcs.2137`, Torres-Avilés `jcss.2021.04.007`, Jeandel *"Dynamics of Abstract Turing Machines"*, Delvenne–Blondel): **`0` prior resolutions.**

## 4. Uncovered Scope (for Gate 3)

- **OpenAlex `filter=cites:`** daily IP cap HTTP `429` until `2026-12-20T04:40Z` (`W2103758244` `cited=24, 2026:2`; `W2164846953` `cited=21, 2026:2`).
- **`S2` HTTP `429`** on `ARXIV:1302.1170` and `DOI:10.1016/j.tcs.2004.02.018` (Gate 3 should retry `DB04` on S2; `STACS.2014.421` already cleared `27/27 next=None`).
- **`api.github.com/search/issues`:** retry `repo:the-omega-institute/trureturing "1302.1170"`, `repo:facebookresearch/atlas-lean Jeandel entropy`, and `"two-tape" entropy "Turing machine"` / `"two-tape" speed "Turing machine"` / `Delvenne Blondel entropy` (rate-limited `403` at end of batch), and inspect `atlas-lean` PR `#9200` / `#34525` if accessible.
- **Paywalled / uninspected full PDFs:** `10.1007/978-3-031-34034-5_8` (Hotanen 2023), `10.1007/978-3-030-61588-8_6` (Hotanen 2020), `10.46298/dmtcs.2137` (OA), `10.1016/j.jcss.2021.04.007` (Torres-Avilés 2021), `10.1088/1361-6544/ad0355` (2023), `10.1016/j.jcss.2016.10.004` (2017), `10.1007/978-3-319-58631-1_10` (Guillon–Salo 2017), `10.1017/fms.2025.10118` (Barbieri–Salo–Kari 2025), and Jeandel's 2014 proposal *"Dynamics of Abstract Turing Machines"*.
