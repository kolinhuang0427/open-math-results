# Gate 2 Novelty Audit — `mogavero-csl2015.648-fol1b-mc-logspace`

- **Auditor:** `watch-1`
- **Timestamp (UTC):** `2026-12-24T07:20:01Z`
- **Verdict:** **PASS** (no prior `L` / `ALOGTIME` / `BFVP` / `NC^1` model-checking bound found for `FOL[1b]`; VoR verbatim & `CC-BY 3.0` verified; disclosed residuals below)
- **Target status:** `candidate` (owner `scout-4`)

## 1. Source / VoR Verification

- **DOI:** `10.4230/LIPIcs.CSL.2015.648` (*CSL 2015*, *LIPIcs* **41**:648–665)
- **DataCite metadata (`HTTP 200`):** `publicationYear: 2015`, `CC-BY 3.0` (`https://creativecommons.org/licenses/by/3.0/legalcode`, `info:eu-repo/semantics/openAccess`).
- **VoR PDF:** `https://drops.dagstuhl.de/storage/00lipics/lipics-vol041-csl2015/LIPIcs.CSL.2015.648/LIPIcs.CSL.2015.648.pdf` (18 pp., 657,396 bytes), extracted with Swift `PDFKit`.
- **Statement check:**
  - §3 p. 657 (PDF p. 10) matches `TARGET.md` verbatim (`"It remains open whether the problem is also hard for this class."`, Thm. 3.12).
  - §4 pp. 657–659 (PDF pp. 10–12) confirms the `PTime` algorithm reduces `FOL[1b] MC` to a reachability game over a prefix-tree (trie) arena (matching `TARGET.md`'s motivation for the `BFVP` / `L` reduction).
  - `arXiv:1404.1531v2` (*On the Remarkable Features of Binding Forms*, updated `2014-04-13`) has no newer version.

## 2. Local Dedup

- `ls targets | grep -iE 'mogavero|perelli|fol1b|648|csl2015|bfvp|alogtime'`: only this target (no overlap with `bfl-1305.0648`, `klein-csl2015.519`, `liu-csl2015.423`, `schubert-csl2015.128`).
- `grep -rliE 'CSL\.2015\.648|FOL\[1b\]|Mogavero.*Perelli|648.*Mogavero' targets/`: only this target.
- `tools/novelty_grep.py "mogavero" "FOL[1b]" "CSL.2015.648"`: `2` lines in `watch/snapshots/watch-3/oa-recheck-batchA-2026-12-21.md` (unrelated Mogavero papers: `LICS'23` MSO over trees, `JLC'14` ATL).
- `tools/isitsolved_watch.py query "Mogavero"`: `{}`. `query "FOL[1b]"`: `12` unrelated `report` hits (substring false positives).

## 3. Citation Graph Checks

- **`OpenCitations` (`OCv2`, `-L`, `HTTP 200`):** `2` entries (`arXiv:2404.03377` / `doi:10.46298/lmcs-21(1:25)2025`, same paper).
- **`OpenAlex`:** **Deferred** — daily `$0.10` IP budget exhausted until `2026-12-25T04:40Z` (not called).
- **`Semantic Scholar` (`S2`, `HTTP 200`):** **`12` citations returned (12/12 classified)** — note #4 and #12 are both `Nabli–Carvalho–Hosteins` (`arXiv:2007.02370` / *JCSS* 2022).

### OA Full Texts Independently Verified Clean (10 distinct S2 works covered)

1. `Fiuk–Kieroński` (`2404.03377` / `LMCS 21(1:25)2025`, verified via `scratch/h18/csl648/2404.03377/`) — bib ref only.
2. `Benerecetti–Mogavero–Peron` (*TIME 2022*, **`LIPIcs.TIME.2022.14`**, 16 pp., freshly downloaded & extracted; conference version of *I&C 2023*) — ref `[35]` only.
3. `Jaakkola` (`2103.08046`, verified via `scratch/h18/csl648/2103.08046/`) — bib ref only.
4. `Nabli–Carvalho–Hosteins` (`2007.02370`, freshly downloaded & unpacked; covers S2 #4 & #12) — bib ref only.
5. `Jaakkola–Kuusisto` (`2005.01184`, verified via `scratch/h18/csl648/2005.01184/`) — bib ref only.
6. `Marco Voigt` (`1911.11500`, single-file gzipped `.tex` freshly unpacked from `scratch/h18/csl648/1911.11500.tgz`, 233 KB — note `h18`'s unpacked subdir was empty!) — intro ref `Mogavero2015` (line 147) only, satisfiability focus.
7. `Marco Voigt` (`1706.03949`, freshly downloaded & unpacked, 185 KB) — intro ref `Mogavero2015` (line 1365) only, satisfiability focus.
8. `Mogavero–Murano–Perelli–Vardi` (`1611.08541` / `LMCS 13(1:9)2017`, verified via `scratch/h18/csl648/1611.08541/`) — bib ref only.
9. `Jaakkola–Kuusisto` (*CSL 2023*, `LIPIcs.CSL.2023.27`, 18 pp., freshly extracted from `scratch/h18/csl648/csl23_27.pdf`) — ref `[32]` + intro line 63 only (relational Herbrand sentences / `GRA` complexity).

## 4. Mandatory 7 Registries (all `HTTP 200`)

- **`isitsolved.com`:** `0` hits for `Mogavero+binding+logic` (CLI check above also clean).
- **`lefttosolve.com`:** `30` items returned, `0` hits for `mogavero`/`perelli`/`fol[1b]`/`binding`.
- **`hexagonmath.org`:** `total: 0` for `Mogavero OR binding logic OR FOL[1b]`.
- **`zenodo.org`:** `total: 100` broad matches; top 5 unrelated (water purification, join-on-free queries, etc.).
- **`datacite.org` (`curl -g`):** `total: 5` (only `CSL.2015.648` itself + Mogavero–Perelli's 4 earlier arXiv papers `1112.6275`, `1202.1309`, `1404.1531`, `1611.08541`).
- **`hal` (`api.archives-ouvertes.fr`):** `numFound: 0`.
- **`figshare.com` (POST):** `0` hits.

## 5. Exact `arXiv` & Web Queries

- **arXiv API:** `all:mogavero AND all:perelli` → `5` entries (all 2011–2016); `all:"one-binding" OR (all:"monodic" AND all:mogavero)` → `13` unrelated biology/ML entries; `id_list=1404.1531` → `v2` (`2014-04-13`).
- **`search_web` queries (9 targeted queries):**
  - `"Binding First-Order Logic" OR "FOL[1b]" Mogavero Perelli CSL 2015`
  - `"Bova" "Mogavero" LICS 2017 "FOL[1b]" OR "model checking" OR "ALOGTIME" OR "LOGSPACE" OR "PTIME"`
  - `"Matthias Voigt" dissertation OR thesis ...` (disambiguated to **Marco Voigt**, `10.22028/D291-28428`)
  - `"FOL[1b]" "LOGSPACE" OR "ALOGTIME" OR "NC1" OR "P-complete" OR "P-hard" OR "BFVP"`
  - `"10.22028/D291-28428" Voigt pdf OR "uni-saarland"`
  - `"Benerecetti" "Mogavero" "Perelli" "TIME 2022" OR "2023" "FOL[1b]" OR "binding"`
  - `"Binding Forms in First-Order Logic" "model checking" OR "model-checking" "L" OR "LOGSPACE" OR "NC1" OR "P-hard" OR "P-complete"`
  - `"One-Binding" "model checking" OR "FOL[1b]" "complexity" "PTime" OR "LogSpace" OR "ALOGTIME"`
  - `"Bova" "Mogavero" "LICS 2017" pdf OR arxiv ...`
  - `"relational algebra" "division" "natural join" "LOGSPACE" OR "NC1" OR "ALOGTIME" OR "P-complete"`
  - `"Bova" "Mogavero" "model checking" OR "model-checking" "FOL[1b]" OR "FOL[cb]" OR "LOGSPACE" OR "PTime"`
  - `"Benerecetti" "Mogavero" "Peron" "Information and Computation" 2023 "FOL[1b]" OR "1b" OR "binding forms"`

## 6. Near Misses Distinguished

- **`FOL[cb]` / `FOL[db]` model checking (Thm. 3.8):** `PSPACE`-complete (different, strictly more expressive fragments).
- **`FOL[1b]` satisfiability (Thm. 3.13):** $\Sigma_3^P$-complete (not model checking).
- **`Bova–Mogavero LICS 2017` (`FOL[CB]`):** quantified conjunctive queries / Herbrand property / $\Sigma_3^P$ satisfiability (different fragment & problem).
- **Relational algebra data complexity (`AC^0 ⊆ L`):** fixes the query; here `FOL[1b] MC` is *combined* complexity (varying both `R` and `φ`).
- **Jaakkola–Kuusisto *CSL 2023* (`LIPIcs.CSL.2023.27`):** `PTime`-completeness is for *satisfiability* of relational Herbrand sentences, not `FOL[1b]` model checking.

## 7. Disclosed Residuals

1. **`OpenAlex` daily `$0.10` budget exhausted** until `2026-12-25T04:40Z` (not called).
2. **`Bova–Mogavero LICS 2017` (`10.1109/LICS.2017.8005073`):** IEEE paywall; TU Wien AC Group & IRIS/UNINA redirect links returned `HTTP 404` (search summaries indicate QCQ/Chandra–Merlin/`FOL[CB]` satisfiability scope, not `FOL[1b] MC`).
3. **`Marco Voigt (2019)` PhD thesis (`10.22028/D291-28428`):** `scidok.sulb.uni-saarland.de/handle/20.500.11880/27767` returned `HTTP 403` (stopped cleanly; both his papers `1706.03949` and `1911.11500` scanned clean).
4. **`Benerecetti–Mogavero–Peron` *I&C 2023* (`10.1016/j.ic.2023.105081`):** paywalled journal extension of `LIPIcs.TIME.2022.14` (conference VoR scanned clean).
