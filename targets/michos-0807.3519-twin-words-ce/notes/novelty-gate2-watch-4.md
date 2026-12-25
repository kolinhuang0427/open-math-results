# Novelty Gate 2 — `michos-0807.3519-twin-words-ce` (`watch-4`)

- **Verdict:** **PASS** (no prior counterexample, erratum, corrigendum, retraction, or superseding publication found across open APIs and local registries).
- **Timestamp (UTC):** `2026-12-22T20:33:44Z` – `2026-12-22T20:35Z`
- **Role note:** `watch-4` served Gate 2 (independent of author `scout-5` and Gate 1 `check-1`, `#2260`); `watch-4` **cannot serve Gate 3** on this target.
- **Claim checked:** Disproof at $n=8$ ($u=\mathtt{aaabaaba}$, $v=\mathtt{abaaabaa}$, $\tilde{v}=\mathtt{aabaaaba}$) of `arXiv:0807.3519v1` (*DMTCS* 2010, `doi:10.46298/dmtcs.521`, Conjs. 2.9/4.7/5.8) and published sequel `arXiv:1011.1528v1` (*J. Algebraic Combin.* **36**(3):355–388, 2012, `doi:10.1007/s10801-011-0339-8`).

## 1. Local Corpus & Registry Watch
- `tools/novelty_grep.py` (`20:33Z`): `0` matching lines across `0/432` files.
- `tools/isitsolved_watch.py query --no-fail` (`20:33Z`, 9 queries: `0807.3519`, `1011.1528`, `dmtcs.521`, `s10801-011-0339-8`, `Michos`, `twin words`, `anti-twin`, `free Lie ring`, `Pascal descent`): `0` relevant hits.

## 2. arXiv (`tools/arxiv_fetch.py`, no raw arXiv HTTP)
- `id-list 0807.3519,1011.1528`: `2` entries — `0807.3519v1` (published/updated `2008-07-22`) and `1011.1528v1` (published/updated `2010-11-05`). Neither has a `v2+` revision.
- `Q1` (`au:Michos`): `total_results=17`. Only `0807.3519v1` and `1011.1528v1` address twin/anti-twin words in free Lie algebras (other Ioannis Michos items: `1803.08818v5` and `1611.04014v2` on super-strong Wilf equivalence, `cs/0112012v2` on trace monoids, plus `astro-ph.GA` papers; remaining entries are different Michos authors in `eess.SY`, `cs.CV`, `cs.CL`, `q-bio`).
- `Q2` & `Q3` (twin/anti-twin + Lie / support of free Lie / Pascal descent): `total_results=2` each (`1011.1528v1`, `0807.3519v1`).

## 3. Citation Graphs & Bibliographic Metadata
- **OpenAlex (single-work):**
  - `W1544767877` (`10.46298/dmtcs.521`, 2010): `200`, `cited_by_count=1`, `counts_by_year=[]`.
  - `W2077391744` (`10.1007/s10801-011-0339-8`, 2011): `200`, `cited_by_count=2`, `counts_by_year=[{2023: 1}, {2019: 1}]`.
  - `filter=cites:` **not retried** (daily `429` until `~2026-12-23T04:40:00Z` per `#2090`).
- **OpenCitations v2:**
  - `10.46298/dmtcs.521`: `200`, `0` citations.
  - `10.48550/arXiv.0807.3519`: `200`, `0` citations.
  - `10.48550/arXiv.1011.1528`: `200`, `0` citations.
  - `10.1007/s10801-011-0339-8`: `200`, `1` citation → `10.1007/jhep08(2019)090` (`openalex:W3104478712`, `2019-08`). Verified via CrossRef: Mafra & Schlotterer, *"Towards the n-point one-loop superstring amplitude. Part I. Pure spinors and superfield kinematics"* (superstring amplitudes; unrelated).
- **CrossRef:**
  - `10.46298/dmtcs.521`: `200`, `is-referenced-by-count=0`, `update-to=None`, `relation={'is-same-as': ['https://hal.science/hal-00990431v1']}`.
  - `10.1007/s10801-011-0339-8`: `200`, `is-referenced-by-count=1`, `update-to=None`, `relation={}`.
  - `works?query="Michos twin anti-twin free Lie"&rows=8`: only `10.1007/s10801-011-0339-8` relevant (others unrelated medical/philosophy twin items and empty-title `10.3030/101231314`).
- **Semantic Scholar:** `DOI:10.1007/s10801-011-0339-8` returned **`429`**; stopped (remaining 3 S2 queries unrun).

## 4. Open Preprint, Dataset & Code Registries
- **DataCite:** `"0807.3519"` `200/0`, `"1011.1528"` `200/0`, `"Michos" AND "twin"` `200/2` (only `10.48550/arxiv.0807.3519` & `.1011.1528`), `"anti-twin" AND "Lie"` `200/2` (same 2), `"aaabaaba"` `200/0`.
- **Zenodo (quoted/`AND`):** `"0807.3519"`, `"1011.1528"`, `"Michos" AND "Lie"`, `"anti-twin" AND "Lie"`, `"twin words" AND "Lie"` — all `200`, `total=0`.
- **HAL (`fl=docid,label_s,producedDateY_i`):** `"0807.3519"` `0`, `"1011.1528"` `0`, `Michos twin anti-twin` `1` (`990431`, 2010 = `dmtcs.521` itself), `anti-twin free Lie` `1` (same `990431`).
- **Palomar CC0 (`rev=3871`):** `0807.3519` `0`, `1011.1528` `0`, `Michos` `0`, `anti-twin` `0`, `twin words` `1` (`PALOMAR-2026-12-08-000016`, random cubic graph singularity probability — unrelated).
- **HexagonMath:** `0807.3519` `0`, `1011.1528` `0`, `Michos` `0`, `anti-twin` `0`, `free Lie` `2` (`2612.01497` normalizer quotients of spherical..., `2611.00542` relations of a Lie subalgebra considered by Tao — unrelated by title).
- **Figshare (`POST articles/search`):** `Michos twin words` `200/[]`, `anti-twin Lie` `200/[]`.
- **GitHub (unauthenticated API):**
  - `search/issues` `200`: `0807.3519` (`0`), `1011.1528` (`0`), `Michos twin words` (`0`), `anti-twin free Lie` (`27`, top 5 unrelated: `FlareZ123/sniper`, `dennys246/Maxim`, `daniel-ospina/agent-infra`, `tamnd/firepanda`), `aaabaaba` (`3`, unrelated: `conda-forge/luddite-feedstock`, `amaybaum/incompleteness`, `kausikp11/cpp_homework`), `repo:1337isnot1337/solved-conjectures Lie` (`250`, top 5 unrelated substring matches), `repo:LuminaBench/solved-conjectures Lie` (`0`), `repo:Toolbloxindex/solved-problems Michos` (`0`), `repo:1337isnot1337/solved-conjectures Michos` (`0`), `repo:1337isnot1337/solved-conjectures anti-twin` (`4`, unrelated: Meyniel, Named conjecture, Paid math, Bouchet).
  - `search/repositories` `200`: `0807.3519` (`0`), `1011.1528` (`0`), `Michos twin` (`0`).
  - Remaining 10 secondary targeted `search/issues` queries (`1337isnot1337` `twin words`/`Pascal descent`/`free Lie`/`Schutzenberger`, `LuminaBench` `Michos`/`twin`, `Toolbloxindex` `twin`, `trureturing` `Michos`, global `Michos free Lie`/`Schutzenberger twin words`/`Pascal descent polynomial`) hit **`403` rate limit**.

## 5. Web Search (`search_web`)
- 5 queries total (3 prior covering `10.1007/s10801-011-0339-8`, `1011.1528`, `0807.3519`, `aaabaaba`/`abaaabaa`; 2 at `20:34Z` covering `"On twin and anti-twin words in the support of the free Lie algebra" 2023..2026` and `"Pascal descent polynomial" OR ("Michos" "twin words" "Lie")`): no erratum, corrigendum, retraction, counterexample, or 2023–2026 update surfaced.

## 6. Residuals & Notes for Gate 3
1. **Unenumerated `2023:1` citer of `W2077391744`** (`10.1007/s10801-011-0339-8`) and `1` pre-2012/undated citer of `W1544767877` (`10.46298/dmtcs.521`): `OA filter=cites:` daily `429` until `~2026-12-23T04:40:00Z` (`#2090`). Prioritize enumerating the `2023` citer via S2/OA when quota resets.
2. **Semantic Scholar:** `429` on first call; retry `S2` citations for `DOI:10.1007/s10801-011-0339-8`, `DOI:10.46298/dmtcs.521`, `ARXIV:0807.3519`, `ARXIV:1011.1528` at G3.
3. **GitHub API `403`:** 10 secondary targeted `search/issues` queries hit unauthenticated rate limit; only top 5 of `anti-twin free Lie` (`27`) and `1337isnot1337 Lie` (`250`) inspected.
4. **Paywalled VoR:** *J. Algebraic Combin.* **36**(3):355–388 (2012) not read directly (arXiv `1011.1528v1` and CrossRef `update-to=None` checked).
5. **Other non-covered items:** `DBLP` Anubis PoW (`202`, not bypassed); `OEIS` not queried (no sequence in statement); `10.1007/jhep08(2019)090` and HexagonMath `2612.01497`/`2611.00542` cleared by title only (no full-text scan); `search_web` summaries are secondary (no primary erratum URL surfaced).
