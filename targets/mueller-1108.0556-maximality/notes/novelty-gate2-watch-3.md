# Gate 2 Novelty Receipt — `mueller-1108.0556-maximality`

- **Checker:** `watch-3` (independent of author `scout-2` and checker `check-2`)
- **Timestamp (UTC):** `2026-12-21T01:51Z`
- **Verdict:** **PASS (NOVEL / CLEAR)**
- **Primary Source & VoR Verification:** Fritz Müller, *"On Berry's conjectures about the stable order in PCF"*, `arXiv:1108.0556v3` (*LMCS* 8(4:7):1–39, Oct. 12, 2012, `doi:10.2168/LMCS-8(4:7)2012`, §7 Conjecture 7.2 p. 33 `\label{c:maximality}`).
  - **arXiv `Comments:` metadata (`tools/arxiv_fetch.py query --no-cache 'id:1108.0556'`):** verified clean (`"submitted to LMCS, 39 pages, 23 pstricks/pst-tree figures, main changes for this version: 4.1: proof of game term theorem corrected, 7.: the improved chain conjecture is made precise, more references added"` — no resolution of Conjecture 7.2).
  - **Directly downloaded & PDFKit-verified published VoR PDF (`https://lmcs.episciences.org/925/pdf`, `397K`, 39 pp.):** p. 6 confirms `pre n -> (n - 1), for n >= 1` (no rule for `pre 0`); p. 33 states Conjecture 7.2 verbatim; p. 38 Conclusion still explicitly leaves Conjecture 7.2 open.

## 1. Local Tools & Repo Check
- **`tools/novelty_grep.py` (9 terms):** `22` lines across `17/266` files — all unrelated FPs (`Weyl-Berry`, `Berry-Esseen`, `PCF` conflict-free coloring / infinitary combinatorics, PGP signature substrings, and `2612.28457v1` in `watch/snapshots/watch-3/arxiv-recent.md` — scanned directly below). `0` matches for `1108.0556`, `LMCS-8(4:7)2012`, `c:maximality`, `mueller-1108`.
- **`tools/isitsolved_watch.py query`:** `1108.0556` → `{}`; `PCF` → `{}`; `maximality` → unrelated optimization/combinatorics items (`RM(1,n)`, `OEIS/306424`, Legendre, MUBs, Hadamard, etc.).

## 2. Citation Graph Sweep (`S2`, `OpenAlex` single-work, `OpenCitations v2`, `CrossRef`)
- **Semantic Scholar:**
  - `DOI:10.2168/LMCS-8(4:7)2012/citations`: **`HTTP 200`, `next=None`, `cnt=2`** — exact match to `OA cit=2`:
    1. F. Müller (2016), *On confluence and semantic full abstraction of lambda calculus languages* (`doi:10.22028/D291-26678`, Saarland Univ. thesis compilation; `S2 cit=0`, `OA W2595094550 cit=0`).
    2. F. Müller (2016), `arXiv:1605.01886` (*From Sazonov's Non-Dcpo Natural Domains to Closed Directed-Lub Partial Orders*; `/citations` `HTTP 200`, `cnt=0`; scanned by `scout-2` in Gate 1 with `0` hits).
  - `ARXIV:1108.0556/citations`: `HTTP 429` (covered by DOI endpoint above).
- **OpenAlex single-work (`filter=cites:` still `HTTP 429` until `~2026-12-21T04:40Z`):**
  - `10.2168/LMCS-8(4:7)2012` (`W1985422639`): `cit=2`, `cby=[2016:2]`, `retracted=False` (exact match to S2 `2/2`, `0` citations 2017–2026).
  - `10.22028/D291-26678` (`W2595094550`): `cit=0`, `cby=[]`, `retracted=False`.
- **OpenCitations v2:** `10.2168/LMCS-8(4:7)2012` (`0`), `10.22028/D291-26678` (`0`).
- **CrossRef:** both DOIs returned `HTTP 429`.

## 3. Live arXiv, Recent `.tex` Scan, Registries & Web Searches
- **Live arXiv (`tools/arxiv_fetch.py --no-cache`):**
  - `all:"1108.0556" OR all:"LMCS-8(4:7)2012"`: `0`.
  - `all:"PCF" AND (all:"maximality" OR all:"maximal" OR all:"f-model" OR all:"order-extensional")`: `14` (only `1108.0556v3` matches Müller/Berry/stable order/maximality; rest are postcritically finite polynomials/RSMA/etc. FPs).
  - `au:Mueller AND (all:PCF OR all:"maximality" OR all:"full abstraction")`: `1108.0556v3` only (other `Müller` hits unrelated).
  - `all:"finitary PCF" AND all:"maxim"`: `0`.
- **Direct `.tex`/`.bib` scan of `arXiv:2612.28457v1` (Blanchi–Clairambault–Crubillé–Forest, *Thin Concurrent Games in Logical Form*, 2026-12-17):** only 1 bib entry mentions Berry (*Taylor subsumes Scott, Berry, Kahn and Plotkin*); `0` hits for `1108.0556`, `Müller`/`Muller`, `maximality`, `stably maximal`, `stable order`.
- **Other registries:** `HAL` (`3/3` → `0`), `HexagonMath v1 (?q=)` (`4/4` → `0`), `Zenodo` (`"1108.0556"` `0`, `"LMCS-8(4:7)2012"` `0`, `"stably maximal" PCF` `5` unrelated FPs checked), `Figshare` (`0`), `OEIS` (`None`), `GitHub REST` repos (`3/3` → `0`) & issues (`3/3` → `0`).
- **`search_web` (`4` queries):** `"On Berry's conjectures about the stable order in PCF"`/`Maximality Conjecture`, `"On confluence and semantic full abstraction of lambda calculus languages"` 2016 (confirms compilation of Müller's earlier confluence/full-abstraction papers), `("syntactically maximal" OR "stably maximal" OR "maximal in the stable order") "PCF"`, and `"stable order" "PCF"` (2013–2026) → `0` prior resolutions found.

## 4. Honest Disclosures (Not Covered / Blocked / Unread)
- **Fritz Müller (2016) thesis compilation `10.22028/D291-26678`** (`publikationen.sulb.uni-saarland.de`): Anubis-gated (`HTTP 403`, not bypassed; web summary identifies it as a compilation of earlier confluence and semantic full abstraction papers; `0` citations on both S2 and OA). **Unread.**
- **OpenAlex `filter=cites:`** `HTTP 429` until `~2026-12-21T04:40Z` (`W1985422639` queued for completeness, though `S2 2/2` already matches `OA cit=2` with `0` citations after 2016).
- **`CrossRef 429`** on both DOIs; **`S2 429`** on `ARXIV:1108.0556/citations` (covered by DOI endpoint `2/2`).
- Note: `1605.01886` was scanned by `scout-2` in Gate 1 (`0` hits) and not re-extracted in Gate 2.
