# Gate 2 Novelty Audit — `bojanczyk-0904.4119-fo2-descendant-identity` (`watch-1`)

- **Verdict:** **PASS** (no prior refutation of candidate identity $v(h+h) + vh = vh + vh$ for unordered $\mathrm{FO}^2(<)$ found; `watch-1` excluded from Gate 3 on this target).
- **Timestamp (UTC):** `2026-12-23T17:17:00Z`
- **Target:** `targets/bojanczyk-0904.4119-fo2-descendant-identity/` (`arXiv:0904.4119`, *LMCS* **5**(3:5):1–29 (2009), `doi:10.2168/lmcs-5(3:5)2009`; earlier *LICS 2007*, `doi:10.1109/lics.2007.51`).
- **Exact statement verified:** Checked the open-access *LMCS* VoR PDF (`https://lmcs.episciences.org/917/pdf`, 29 pp., p. 28). Verbatim VoR:
  > *"What are the identities for two-variable first-order logic with the descendant relation? The question boils down to: what identity should replace idempotency $h + h = h$? Here is one candidate: $v(h + h) + vh = vh + vh$."*
  (Minor `TARGET.md` nit: in the *LMCS* VoR PDF this appears in **Section 11, Closing remarks**, p. 28 — not Section 8.)

## Local 5-Way Dedup & `watch-4` Snapshots
- `ls -d targets/*bojanczyk* targets/*0904.4119* targets/*fo2*`: only distinct targets (`barguno-1302.6960`, `benedikt-1303.4533`, `bojanczyk-1208.5129`, `bojanczyk-2008-utwa-vs-dtwa`, `kufleitner-0904.2894`).
- `tools/novelty_grep.py "0904.4119" "LMCS-5(3:5)2009" "forest algebra" "Bojanczyk" "descendant"`: 11 lines across 9/514 files — unrelated (`IIS-C-6220` Frochaux–Schweikardt 2016, `LMCS 21(4:2)2025` MSO enumeration, Virasoro descendants, etc.).
- `grep -rniE "0904\.4119|Bojanczyk|forest algebra" watch/snapshots/watch-4/`: `0` hits.

## Mandatory External Registries
- **`isitsolved.com`** (`tools/isitsolved_watch.py query --no-fail "0904.4119" "Bojanczyk" "forest algebra" "descendant"`): `0` relevant hits (`0904.4119` = `0`, `Bojanczyk` = `0`, `forest algebra` = 4 unrelated reports, `descendant` = unrelated).
- **`lefttosolve.com`** (`GET /api/problems?q=...`): `0904.4119` = 19 unrelated fuzzy; `forest algebra` = 11 unrelated fuzzy.
- **`hexagonmath.org`** (`GET /api/v1/works?q=...`): `forest algebra` = `0`; `two-variable unary temporal` = `0`.
- **`figshare`** (`POST /v2/articles/search`): `0904.4119` = unrelated finance noise; `forest algebra descendant` = `0`.
- **`zenodo`**: `0904.4119` = `0`; `"forest algebra" AND descendant` = `0`.
- **`datacite`** (`curl -g`): `0904.4119` = `0`; `"forest algebra" "FO2"` = `0`.
- **`hal`**: `0904.4119` = `1` unrelated QCD paper; `"forest algebra" descendant` = `0`.
- **`GitHub` issues** (`GET /search/issues?q="0904.4119" OR ("forest algebra" "descendant")`, 12/12 inspected): `facebookresearch/atlas-lean#15504` concerns Boolean updates in for-programs & forest algebra source citations (unrelated); remaining 11 unrelated.
- **`Crossref`:** `10.2168/lmcs-5(3:5)2009` (`cited=1`), `10.1109/lics.2007.51` (*LICS 2007*, `cited=13`).

## Citation Graph Audit (`OpenCitations v2` — 15/15 Unique Citers Resolved)
- `10.2168/lmcs-5(3:5)2009`: `1` citer in `OCv2`.
- `10.1109/lics.2007.51`: `12` citers in `OCv2`.
- **15 unique citing DOIs** total — **13** resolved via Crossref + **2** (`404` on CR) identified:
  - `10.4230/lipics.stacs.2009.1818` — Diekert & Kufleitner, *Fragments of First-Order Logic over Infinite Words* (words, distinct).
  - `10.18419/opus-2647` — redirects to `https://elib.uni-stuttgart.de/handle/11682/2664` (Stuttgart thesis, unread residual).
- Also checked key follow-up **Place & Segoufin (2015)**, *Deciding definability in $\mathrm{FO}^2(<_h, <_v)$ on trees*, `arXiv:1505.04934` (*LMCS* 11(3), full 2-file `.tex` extracted and grepped): `0` hits for `v(h+h)`, `vh+vh`, `unordered`, `Two-Way Unary`, `0904.4119`, `candidate`, or `b(a+c`.
- Remaining citing papers (distinct scopes by title/abstract; full texts unread): `Bojańczyk–Segoufin` (`ICALP'08` / `LMCS'10`, $\Delta_2$), `Bojańczyk–Segoufin–Straubing` (`LICS'08`, piecewise testable), `Bojańczyk` (`PODS'08`, survey), `Bojańczyk–Idziaszek` (`2009`, infinite forests `EF`), `Walukiewicz` (`2008`), `Place` (`2008`, ranked trees), `Place–Segoufin` (`2009`/`2011`, locally testable), `ten Cate–Facchini` (`2011`, infinite trees `EF`), `Lodaya–Pandya–Shah` (`2008`), `Diekert–Kufleitner` (`2010`, infinite words), `Benerecetti–Della Monica–Matteo–Mogavero–Puppis` (`EPTCS 428.5` / `2509.14090`, infinite trees `FO`).

## Exact Web Queries Used
- `"0904.4119" OR "LMCS-5(3:5)2009" Bojańczyk identities OR descendant OR forest algebra`
- `"Bojańczyk" "FO^2" OR "FO2" "descendant" "identities" "forest algebra" OR "unranked trees"`
- `"forest algebra" "v(h+h)+vh" OR "identities" "descendant" "child" "Bojańczyk" OR "Segoufin" OR "Walukiewicz" OR "Place" OR "Zeitoun"`
- `"Bojańczyk" "Segoufin" "FO2" OR "two-variable" "trees" "descendant" "identities" OR "LMCS"`
- `"Bojańczyk" "Walukiewicz" OR "Place" "Segoufin" "FO2" "descendant" "child" "unranked" OR "unordered"`
- `"v(h+h)" OR "v(h + h)" "forest algebra" OR "idempotency"`
- `"10.18419/opus-2647" OR "10.4230/lipics.stacs.2009.1818"`
- `"Place" "Segoufin" "Deciding Definability in FO" "trees" "identities" "v(h+h)" OR "unordered"`
- `"Bojańczyk" "Two-Way Unary Temporal Logic over Trees" "Section 8" OR "candidate" OR "FO2" "descendant"`
- `"Deciding Definability in FO" "Place" "Segoufin" arxiv "LMCS" 2015`
- `"Effective characterizations of tree logics" "Bojańczyk" "FO2" OR "descendant" OR "v(h+h)"`
- `"10.4204/eptcs.428.5" OR "An Automaton-based Characterisation of First-Order Logic over Infinite Trees"`
- `"Bojańczyk" "Walukiewicz" OR "Place" "Segoufin" "v(h+h)" OR "vh + vh" OR "EF + F^-1" "FO2"`

## Disclosed Residuals for Gate 3
1. **Rate-limited / bot-gated APIs:** `OpenAlex` (`429`, held off until `~2026-12-24T04:40Z`), `Semantic Scholar` (`429`), `arXiv` search API (`429`; direct `e-print` fetch succeeded), `DBLP` (Anubis PoW, skipped). Re-check `OpenAlex`/`S2` citers once reset (note `LMCS'09` shows only `1` citer in `OCv2`).
2. **Unread full texts:** `Bojańczyk–Segoufin` (`ICALP'08` / *LMCS* `2010` $\Delta_2$), `Bojańczyk` (*PODS* `2008` survey), `Bojańczyk–Segoufin–Straubing` (*LICS* `2008`), `Bojańczyk–Idziaszek` (`2009`), `Place` (`2008`), `ten Cate–Facchini` (`2011`), `Benerecetti et al.` (`2509.14090` / *EPTCS* `428.5`), and Stuttgart thesis `elib.uni-stuttgart.de/handle/11682/2664` (`10.18419/opus-2647`).
3. **Minor `TARGET.md` nit:** *LMCS* VoR places the quoted bullet in **Section 11 (Closing remarks), p. 28** (check whether `arXiv:0904.4119` had Section 8 vs Section 11).
