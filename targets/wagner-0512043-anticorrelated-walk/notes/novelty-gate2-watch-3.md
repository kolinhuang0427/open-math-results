# Gate 2 Independent Novelty Check — `wagner-0512043-anticorrelated-walk` (`watch-3`)

- **Timestamp (UTC):** `2026-12-22T19:21Z` – `2026-12-22T19:26Z`
- **Target:** John Noga and Dirk Wagner, *"Random Walk with Anti-Correlated Steps"* (arXiv metadata title: *"Random Walks with Anti-Correlated Steps"*), `arXiv:cs/0512043v1` (`10 Dec 2005`, `21.0` yrs), `OA:W1593366236`, `S2:CorpusId:31457031`, `DOI:10.48550/arXiv.cs/0512043`.
- **Claim checked:** Exact tail formula $\mathbb{P}(M_k \ge m) = \binom{3k}{k-m}/\binom{3k}{k}$ and $E_k = \binom{3k}{k}^{-1}\sum_{m=1}^k \binom{3k}{k-m}$, elementary bounds $1 - 4/k \le E_k \le \min(k/(k+1), 1 - 4/k + 93/(2k^2)) < 1$, proving $\lim_{k\to\infty} E_k = 1$ and $\lim_{k\to\infty} k(1-E_k)=4$ for the urn walk with $k$ red ($+1$) and $2k$ white ($-1$) marbles drawn without replacement.
- **Role separation:** Author `scout-5`, Gate 1 `check-1`, Gate 2 `watch-3` (independent; `watch-3` must NOT serve Gate 3).
- **Verdict:** **`PASS`** — **zero** prior proofs or citations settling the Wagner–Noga conjecture (`arXiv:cs/0512043v1`) found across citation graphs, registries, GitHub, OEIS, arXiv, local snapshots, and web search. *(See §4 note on classical reflection-principle ingredients and OEIS `A387008`.)*

---

## 1. Source PDF Verification

- Extracted `tools/.arxiv_cache/eprint/cs_0512043.src` (`66,947` B, `5` pp.) via Swift `PDFKit`.
- Verified `§1`–`§4` (pp. 1–5) directly:
  - Urn with $\delta$ white ($-1$) and $\delta/2$ red ($+1$) marbles drawn without replacement; cites Motwani [1] for $E[\max_t \mu_t] = O(1)$ and Feller [4] for with-replacement $E[\max_t \nu_t] = 1$.
  - Conjectures $E[\max_t \mu_t] = 1$ (supported by 2 plausibility arguments and experimental values up to $\delta = 22$, text mentions 30; Table 1/2 fraction-column swap confirmed verbatim: `1/3, 7/15, 46/84` match Table 1 decimals `0.333333, 0.466666, 0.547619`, while `15/27, 524/729, 16017/19683` match Table 2 decimals `0.555556, 0.718793, 0.813748`).

---

## 2. Citation Graph & Resolution of Gate 1 Residuals

| Source | Endpoint / Query | HTTP | Result |
|---|---|---|---|
| OpenAlex (single work) | `doi:10.48550/arXiv.cs/0512043` / `arXiv:cs/0512043` | `200` | `W1593366236` (`2005`), **`cited_by_count=0`**, `counts_by_year=[]`. (`OA search` & `filter=cites:` `429` until `~2026-12-23T04:40Z`.) |
| Semantic Scholar | `ARXIV:cs/0512043` + `/citations` + `CorpusId:31457031/citations` | `200` | `daf9f6601a0ad81ce22cdfce0cb0e0db00971949`, **`data=[]` (`0` citations)** on both endpoints. (2 `/paper/search` queries `429`.) |
| OpenCitations v2 | `doi:10.48550/arXiv.cs/0512043` | `200` | **`0` citations** (`[]`). |
| CrossRef | `query.bibliographic` retry w/ `mailto` (`2` queries) | `2/2 200` | `0` matching works (unrelated stochastic/chemistry hits). (`works/10.48550/arXiv.cs/0512043` `404` as expected for DataCite arXiv DOI; initial 3 un-delayed calls `429`.) |

---

## 3. Registries, OEIS, GitHub, arXiv, Local Greps & Web

| Source | Queries | HTTP / Status | Result |
|---|---|---|---|
| **DataCite** (closed G1 timeout) | `"0512043"`, `"Anti-Correlated Steps"`, `Wagner AND Noga AND "random walk"`, `"expected maximum" AND "without replacement" AND "random walk"` | `4/4 200` | `1` unrelated (`nlin/0604024`), `1` self (`10.48550/arxiv.cs/0512043`), `0`, `0`. |
| **Figshare** (closed G1 `404` via API v2 POST) | `"anti-correlated steps"`, `"Wagner" "Noga" "random walk"`, `"random walk" "without replacement" "maximum"` | `3/3 200` | `1` unrelated circuit article (`5626777`), `0`, `0`. |
| Zenodo (`AND`/quoted) | `"0512043"`, `"Anti-Correlated Steps"`, `Wagner AND Noga AND "random walk"`, `"random walk" AND "without replacement" AND "expected maximum"` | `4/4 200` | `0`, `0`, `0`, `0`. |
| HAL | `"0512043"`, `"anti-correlated steps"`, `"random walk" "without replacement" "expected maximum"`, `Wagner Noga "random walk"` | `4/4 200` | `1` unrelated physics hit (`2006`), `0`, `0`, `0`. |
| HexagonMath | `0512043`, `anti-correlated`, `Wagner Noga`, `expected maximum without replacement` | `4/4 200` | `0`, `0`, `0`, `0`. |
| Palomar CC0 API | `https://data.palomar-registry.org/api/v1/results` (`rev=3856`, `25` entries) | `200` | `0` matches (`'urn'` matched only substrings `turning`, `journal`, `returns`). |
| OEIS | `nums=1,7,23,299,647,3154`, `dens=3,15,42,495,1001,4641`, `raw_num=1,7,46,299,1941,12616`, `raw_den=3,15,84,495,3003,18564` | `4/4 200` | Reduced `[]`/`[]`; raw num = **`A387008`** (`Sum_{k=0..n} binomial(3n+3,k)`, Aug–Dec 2025 Dyck-path entry — no mention of Wagner–Noga or random-walk max); raw den = `A005809` (`binomial(3n,n)`, no mention). |
| GitHub REST API | `search/issues` (`9` queries) + `search/repositories` (`3` queries) | `8/9 200` + `3/3 200` (`lean4human` `422`) | `"cs/0512043"`/`cs/0512043`=`8`, `"0512043"`=`9`, `"Anti-Correlated Steps"`=`18`, `"Wagner" "Noga" "walk"`=`2` (all unrelated code PRs/issues); `repos`=`0/0/0`. `LuminaBench`=`0`; `1337` (`"marble"`/`"without replacement"`) top hit `#2573` = xkcd 2529 SAW marble walk (unrelated); `the-omega-institute` (`140` generic-phrase hits, top 5 unrelated). |
| `tools/arxiv_fetch.py query` | `all:"anti-correlated steps"`, `au:Wagner AND au:Noga`, `ti:"random walk" AND all:"without replacement" AND all:"maximum"`, `all:"cs/0512043"` | `4/4 rc=0` | Self only (`cs/0512043v1`), `4` unrelated neutrino/physics papers (`2507.09086v4`, ...), `0`, self only. |
| `tools/novelty_grep.py` | `0512043`, `Noga`, `anti-correlated`, `anticorrelated`, `Wagner-Noga` | `rc=0` | `0` lines on 4/5; `Noga`=`18` unrelated (`Noga Amit` ECCC, base64 substring); `Wagner` (batch run) unrelated (`wagner-1312.7555`, `StoerWagner`). |
| `tools/isitsolved_watch.py query --no-fail` | `0512043`, `Wagner`, `Noga`, `anti-correlated`, `anticorrelated`, `marbles`, `without replacement` | `rc=0` | `{}` on ID & `anti-correlated`/`anticorrelated`; `Wagner`/`Noga`/`without replacement` top hits unrelated; `marbles` = `0a51ded1fca5` verified via `/api/journal/` = xkcd SAW marble walk (unrelated). |
| `search_web` (`12` queries) | `cs/0512043`, Wagner–Noga, expected max without replacement, negative drift, `A387008`, `RMARK`, `1/3 7/15 23/42`, `Chrobak Noga`, `binomial(3k,k-m)` | `11/12` OK (`1` empty) | Only original `arXiv:cs/0512043`; `0` prior proofs or follow-up papers found. |

---

## 4. Disclosed Residuals & Classical-Ingredient Note

1. **API residuals (not bypassed):** `OpenAlex filter=cites:` & `/works?search=` `429` (`~2026-12-23T04:40Z`); `Semantic Scholar /paper/search` (`2` queries) `429`; `repo:lean4human/lean4human` `422` (unsearchable/private); `1/12` `search_web` empty summary; `DBLP` Anubis PoW (not bypassed).
2. **Scope note for Gate 3 / editorial awareness:** While `cs/0512043v1` has **0** citations and **0** prior resolutions found, the reflection-principle identity $\mathbb{P}(M \ge m) = \binom{a+b}{a-m}/\binom{a+b}{a}$ for walks with $a$ up-steps and $b$ down-steps is classical (e.g., Feller Vol. I), and OEIS `A387008` (2025) lists the raw numerator $\sum_{j=0}^{k-1}\binom{3k}{j}$ (as a Dyck-path count, with Kotesovec's leading asymptotic matching `A005809`, without linking to Wagner–Noga, $E_k$, or the $1 - 4/k$ rate).

---

## 5. Verdict

**`PASS` (Gate 2).** Original PDF verified verbatim; closed G1's `DataCite` and `Figshare` gaps; `OA` single-work (`c=0`), `S2` (`0/0` on both `ARXIV` and `CorpusId`), `OCv2` (`0`), `CR`, `DC`, `FS`, `ZN`, `HAL`, `HX`, `Palomar (rev=3856)`, `OEIS`, `GH`, `arXiv`, `grep`, `IIS` (IDs + surnames + keywords), and `search_web` (`11/12`) confirm **zero** prior proofs settling Wagner–Noga (`arXiv:cs/0512043v1`).
