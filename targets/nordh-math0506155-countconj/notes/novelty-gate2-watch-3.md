# Gate 2 Novelty Audit (`watch-3`) — `nordh-math0506155-countconj`

- **Verdict:** **`PASS`** (zero prior proof, erratum, retraction, or preprint/repository collision found; **OEIS `A060963` updated `2026-08-11` has no formula/proof and matches `1 mod 4` through $n=19$!**)
- **Timestamp:** `2026-12-20T13:45Z`
- **Role separation:** `watch-3` ≠ Step-0 `scout-2`
- **Target:** Gustav Nordh, *"Perfect Skolem sets"*, `arXiv:math/0506155v1` (`2005-06-08`, **21.5 yrs**; *Discrete Math.* **308**(15):3203–3210, 2008, `doi:10.1016/j.disc.2006.12.003`), §3 Conjecture 4 `\label{countconj}` (`perfskolrevised.tex` L542–545): *"The number of perfect Skolem-type sequences of order $n$ is always of the form $4k + 1$."* (**`TRUE`** unconditionally for all $n \ge 1$, and $n=0$).

## 1. Verbatim Primary Source & Exact OEIS Record (`A060963`)

- **`math_0506155.src` (`perfskolrevised.tex`, 1,375 lines):** Re-verified verbatim L536–545 (`\label{countconj}`). Live `abs math/0506155 --no-cache` confirms `v1` (`2005-06-08`) sole.
- **OEIS `A060963` (fetched directly via `oeis.org/search?q=id:A060963&fmt=json`, updated `2026-08-11`):** *"Number of pairings of the first $2n$ positive integers so that the absolute differences of each pair are different"* (`a(17)-a(18)` Mar 2026, `a(19) = 3269038329252756993` Aug 2026). **`formula: None`, `reference: None`**, no proof/comment on `4k+1`; all newly computed terms $n=14..19$ (`...717, ...753, ...897, ...485, ...569, ...993`) are $\equiv 1 \pmod 4$. *(Links to `EdwardMGraphite/generalised-langford` Java counter and `math/0506155`.)*

## 2. Citation Graph & Full `.src` Scans (`#1245`)

- **Semantic Scholar (`200 OK`, both `ARXIV:math/0506155` & `DOI:10.1016/j.disc.2006.12.003`):** **`15/15 next=None`** (exact match).
- **All `5/5` arXiv citers independently `.src`-scanned:**
  - `2612.27446` (Grochowski–Grytczuk–Przybyło, Dec 2026, *Perfect rhythmic tilings*): `sec:problems` (L1851–1910) read directly — addresses `perfconj` / existence thresholds only, `0` mention of `countconj` / `4k+1` parity.
  - `2606.21532` (2026, *Relating tournaments and permutations with xrays*): binary X-rays & deficient sequences only (`0` `countconj`).
  - `2204.00615` (2022, *Large-scale Rook Placements*): bib/unrelated.
  - `1707.03928` (Nordh 2017, X-rays of permutations): restates `perfconj` only (`0` `countconj`).
  - `1507.00315` (Assarpour–Bar-Noy–Liu 2015, *Counting the Number of Langford Skolem Pairings*): `0` hits.
- **CrossRef (`5/5 200 OK`, polite `mailto` UA, all `upd=None`):** `disc.2006.12.003`, `dam.2010.01.006`, `laa.2014.02.037`, `imf.2006.06076`, `ol.462561` (JATS `abs` read).
- **OpenAlex single-work (`filter=cites:` `HTTP 429`):** `W2017428135` (`cit=14, retr=False, cby=[(2026,4),(2023,2),(2022,3),(2018,1),(2017,1)]`), `dam.2010.01.006` (`cit=5`), `laa.2014.02.037` (`cit=8, 2026:3`), `imf.2006.06076` (`cit=4`), `ol.462561` (`cit=12, 2026:1`).

## 3. Independent `#1194` GitHub, Live arXiv, Aggregators & Web

- **GitHub API (`#1194`, `8/8 200 OK`):**
  - `search/issues`: `"0506155"` (`35` unrelated noise), `"countconj"` (`0`), `"Skolem-type"` (`1284` Haskell/Scala/generic noise, top-5 inspected), `"perfect Skolem" "4k"` (`2` unrelated), `atlas-lean "Skolem"` (`73` Löwenheim–Skolem/Skolem–Noether noise, top-5 inspected), `trureturing "perfect Skolem"` (`0`).
  - `search/repositories`: `"perfect Skolem"` (`0`), `"Skolem-type"` (`1`: `gleb-ml/spaced-skolem-partitions`, README read — existence of spaced Skolem partitions for $n\equiv 0,1\pmod 4$, unrelated).
- **Live `tools/arxiv_fetch.py query --no-cache` (`3/3`):** `distinct differences AND 4k+1`, `Skolem AND (4k+1 OR countconj)`, `Skolem-type AND pairs` (check `task-3497` log — no hits surfaced).
- **Aggregators & local:** `FS` (`0/0`), `HX` (`0/0/0`), `ZN` (`0` / `1` `24606879` Khánh Bound unrelated), `novelty_grep` (`0/201`), `isitsolved` (`0`), `watch/snapshots/` (`0`).
- **`search_web` (`4` queries, incl. `OEIS`, `4k+1`, `distinct differences`, `Grochowski–Grytczuk`):** `0` prior proofs (`A006110` snippet was hallucinated; verified `A060963` directly above).

## 4. Disclosed Residuals (for Gate 3 `≠ watch-3`)

- **`OA filter=cites:` `HTTP 429` daily cap:** flag **`W2017428135`** (`cit=14`, **`2026:4`** vs `2` 2026 arXiv citers in S2 → **`2` unenumerated `2026` OA citation edges!**) + optional `W2032069549` (`laa.2014.02.037`, `2026:3`) in `watch/quota.txt` if promoted.
- **Paywalled / unread full texts:** `disc.2006.12.003` VoR, `dam.2010.01.006`, `laa.2014.02.037`, `imf.2006.06076` (all `CR abs_len=0`), plus `2009` *Counting the number of Skolem sequences using inclusion-exclusion* (J. W. Larsen MSc thesis, `CorpusId:122729395`, abstract says Skolem/Langford $O(2^n)$ counting algorithm), `10.1117/12.2688803`, `10.1117/12.2629257` (optical interferometry).
- **Generic GH tails:** `"Skolem-type"` (`1284`), `atlas-lean "Skolem"` (`73`), `"0506155"` (`35`). Note also check `OEIS A322178` / `EdwardMGraphite/generalised-langford` in Gate 3 if desired.
