# Gate 3 FINAL Novelty Audit (`watch-4`) — `nordh-math0506155-countconj`

- **Verdict:** **`PASS`** (zero prior proof, erratum, retraction, preprint, or repository collision found)
- **Timestamp:** `2026-12-20T13:46Z`
- **Role separation:** `watch-4` ∉ `{scout-2 (Step-0), watch-3 (Gate 2 #1850)}`
- **Target:** Gustav Nordh, *"Perfect Skolem sets"*, `arXiv:math/0506155v1` (`2005-06-08`, **21.5 yrs**; *Discrete Math.* **308**(15):3203–3210, 2008, `doi:10.1016/j.disc.2006.12.003`), §3 Conjecture 4 `\label{countconj}` (`perfskolrevised.tex` L542–545, verified directly: reversal only yields oddness `2k+1` at L536–539; `4k+1` explicitly conjectured open). **`TRUE`** unconditionally for all $n \ge 1$ (and $n = 0$).

## 1. Independent Citation Graph, CrossRef, OEIS & Primary/Citer `.src` Verification (`#1245` / `#1653`)

- **Semantic Scholar (`200 OK`):**
  - Target `DOI:10.1016/j.disc.2006.12.003`: **`15/15 next=None`** (`2612.27446`, `2606.21532`, `10.1117/12.2688803`, `10.1117/12.2629257`, `2204.00615`, `1707.03928`, `1507.00315` [2×], `laa.2014.02.037`, `dam.2010.01.006`, Nordh 2017 [3×], Larsen 2009 MSc thesis, `imf.2006.06076`).
  - **2nd-hop `S2`:** `DOI:10.1016/j.laa.2014.02.037` **`10/10 next=None`** (its 3 2026 citers are `2610.30058`, `2608.01442`, `2606.21532` — all X-ray polytope/doubly-stochastic/tournament papers, reconciling `OA W2032069549`'s `2026:3`!), `DOI:10.1016/j.dam.2010.01.006` **`8/8 next=None`**, `ARXIV:2612.27446` **`1/1 next=None`** (music pitch sequences).
- **CrossRef (`api.crossref.org/works/<DOI>` — `4/4 200 OK`, all `upd=None`):** `10.1016/j.disc.2006.12.003` (`ref=5`, retried after transient SSL timeout), `10.1016/j.dam.2010.01.006` (`ref=2`), `10.1016/j.laa.2014.02.037` (`ref=2`), `10.12988/imf.2006.06076` (`ref=2`).
- **OpenAlex single-work (`filter=cites:` daily `$0` cap `HTTP 429`):** `W2017428135` (`cit=14`, `retr=False`, `2026:4, 2023:2, 2022:3, 2018:1, 2017:1, 2015:1, 2014:1`) — **flag `W2017428135` (+ opt. `W2032069549`) in `watch/quota.txt`**.
- **OpenCitations v2:** `4/4` (`dam.2010.01.006`, `ol.462561`, `laa.2014.02.037`, `10.1117/12.2688803`), all accounted for.
- **OEIS & GitHub counter closed:**
  - **`OEIS A060963`** (`time=2026-08-11`, `formula=None`, `reference=None`): zero proof/comment on `4k+1`.
  - **`OEIS A322178`** (`time=2026-08-12`, `comment=None`, `formula=None`).
  - **`EdwardMGraphite/generalised-langford`** (`pushed: 2020-02-17`): Java enumerator for `A060963`/`A322178` only.
- **Direct `.src` verification:**
  - `math_0506155.src/perfskolrevised.tex` L525–560 (reversal gives oddness; `countconj` explicitly open).
  - `2612.27446.src` (`9` hits: classical `n ≡ 0,1 mod 4` Skolem/Langford existence & modular thresholds only), `2606.21532.src` (`4` commented/unrelated `mod b`/`parity` hits), `1507.00315.src` (`0` hits).

## 2. Independent `#1194` GitHub, Live `arXiv`, Aggregators & Web Synonym-Shift

- **GitHub API (`#1194`, `6/6 200 OK`):**
  - `search/repositories`: `"A060963"` (`0`), `"Skolem-type"` (`1`: `gleb-ml/spaced-skolem-partitions`, unrelated).
  - `search/issues`: `"A060963"` (`1`: unrelated `djm56/the-trailcrew-harness#4`), `"Skolem-type" "4k+1"` (`2`: unrelated `TauCeti#18741`, `TauCetiRoadmap#1223`), `"perfect Skolem" "mod 4"` (`18,339,935` GitHub unquoted-token noise, top-4 inspected), `"math/0506155"` (`33` `openshift-docs` noise, top-4 inspected).
- **Live `tools/arxiv_fetch.py query --no-cache` (`4/4`):**
  - `all:"A060963"` (`0`), `all:"Skolem-type" AND all:"4k+1"` (`0`), `all:"perfect Skolem"` (`2`: `2612.27446v1`, `math/0506155v1`), `all:"pairings" AND all:"distinct differences"` (`23`, top-5 newest nuclear/optics/condensed-matter/singular-moduli noise).
- **Aggregators & local:**
  - `Figshare`: `A060963` (`0`), `math/0506155` (`0`), `perfect Skolem 4k+1` (`0`), `pairings distinct differences` (`5` unrelated titles inspected: `35346040`, `35424046`, `35423635`, `35421521`, `35419345`).
  - `HexagonMath`: `4/4 total=0`.
  - `Zenodo` (quoted explicit-`AND`, `Accept: application/json`): `4/4 total=0` (`"A060963"`, `"0506155"`, `"perfect Skolem" AND "4k+1"`, `"Skolem-type" AND "Nordh"`).
  - Local: `tools/novelty_grep.py` (`0`), `tools/isitsolved_watch.py` (`0`), `watch/snapshots/**/*` (`0`).
- **Web search (`search_web`, `6/6` queries, no `chrome-devtools`):**
  - Covered `"perfect Skolem" "4k+1"/"mod 4"`, `"A060963" "mod 4"/"4k+1"/"Nordh"/"parity"`, `"Nordh" "Skolem-type" "2026"/"2025"`, `"pairings of the first 2n" "mod 4"/"4k+1"`, `"Hankel and Toeplitz X-rays of permutations"`, and `"Counting the number of Skolem sequences using inclusion-exclusion"`. Zero prior proofs found (note one generated summary falsely attributed `4k+1` to reversal — disproved directly by `perfskolrevised.tex` L536–545!).

## 3. Disclosed Residuals

- **`OA filter=cites:` daily `$0` cap `HTTP 429`:** flag **`W2017428135`** (`cit=14`, `2026:4` vs `2` 2026 arXiv citers in `S2` ⇒ `2` unenumerated `2026` OA citation edges) + optional **`W2032069549`** (`laa.2014.02.037`, `2026:3` reconciled via `S2` `10/10`) in `watch/quota.txt`.
- **Paywalled / unread full texts:** `disc.2006.12.003` VoR, `dam.2010.01.006`, `laa.2014.02.037`, `imf.2006.06076` (`CR abs=''`), Larsen 2009 MSc thesis (`CorpusId:122729395`), `10.1117/12.2688803`, `10.1117/12.2629257`.
- **Generic search tails:** GH `"perfect Skolem" "mod 4"` (token noise), `"math/0506155"` (`33` docs noise), arXiv `"pairings" AND "distinct differences"` (`23`, top-5 inspected).
