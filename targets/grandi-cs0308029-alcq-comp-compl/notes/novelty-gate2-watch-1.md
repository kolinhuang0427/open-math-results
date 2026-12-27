# Gate 2 Novelty Verification Receipt — `grandi-cs0308029-alcq-comp-compl`

- **Verifier:** `watch-1` (independent of author `scout-4` and Gate 1 checker `check-1`)
- **Date (UTC):** `2026-12-23T01:21:54Z` – `2026-12-23T01:23:00Z`
- **Target:** `targets/grandi-cs0308029-alcq-comp-compl/` (`arXiv:cs/0308029v1`, *LPAR 2002* `doi:10.1007/3-540-36078-6_14`, §4 ll. 1996–1999: $\mathsf{NExpTime}$-completeness of $\mathcal{ALCQ}(\circ)$ under unary+binary coding and $\mathcal{ALCN}(\circ)$/$\mathcal{ALC\bar N}(\circ)$ under binary coding; unary $\mathcal{ALCN}(\circ)$ explicitly unclaimed)
- **Verdict:** **`PASS`** (exact **`5 == 5`** & **`1 == 1`** citation closure via `S2` == `OA`; zero prior resolutions found across checked channels)

## Sibling Non-Overlap Verified
- **`targets/grandi-cs0308029-alcq-comp-union/`** (`reported`, `IIS-C-3625`): `PROOF.md` L4 explicitly states *"exact complexity within $[\mathsf{PSpace}, \mathsf{NExpTime}]$ remains open as noted in `cs/0308029` §4 ll. 1997–1999 for $\mathcal{ALCN}(\circ)/\mathcal{ALCQ}(\circ)$."*
- **`targets/grandi-cs0308029-alcn-comp-inv/`** (`candidate`): separate undecidability result for pure $\mathcal{ALCN}(\circ, ^-)$.

## Channel-by-Channel Results

1. **Local repo & `tools/novelty_grep.py` (`2026-12-23T01:21:54Z`):**
   - `0` relevant hits across `0308029`, `36078-6_14`, `ALCQ`, `ALCN`, `Grandi` (`2` unrelated lines in `watch/snapshots/`).
2. **`tools/isitsolved_watch.py query --no-fail` (`2026-12-23T01:21:54Z`):**
   - `ALCN`: `0`; `36078-6_14`: `0`.
   - `ALCQ`, `0308029`, `Grandi`: only `IIS-C-3625` (our own `grandi-cs0308029-alcq-comp-union`, distinct problem).
3. **`OpenAlex` single-work (`200 OK`) & `Semantic Scholar` (`200 OK`) — exact `5 == 5` and `1 == 1` closure!**
   - `OA[10.1007/3-540-36078-6_14]` → `W1590419519` (`2002`, **`c=5`**, `by_yr`: `2023:1, 2020:2, 2016:1` — **`0` in `2024–2026`**) == **`S2[DOI:10.1007/3-540-36078-6_14]` `5/5, next=None`**:
     1. `2020` `arXiv:2008.13603` / `10.1007/978-3-030-62419-4_21` (*Deciding SHACL Shape Containment through Description Logics Reasoning*) — `.src`-scanned (`6` hits: prelim defs + commented `ALCOIQ`/`ALCOQ` table; `0` $\mathcal{ALCQ}(\circ)$ complexity hits; `13/13` `OCv2` citers previously title-cleared in sibling `alcn-comp-inv/notes/novelty-gate2-watch-1.md`).
     2. `2016` `phd/hal/Brenas16` (`10.70675/...`, *Hoare-like verification of graph transformation*) — unrelated topic (PDF not read).
     3. `2008` `CorpusId:61276142` (*Property composition and other constructs to support identity in OWL*).
     4. `2003` `conf/dlog/BeuvronC03` (*Applying Description Logic to Product Behavioral Design within Advanced CAD Systems*).
     5. `2003` `CorpusId:7564581` (*A Tableau Algorithm for $\mathcal{ALCN}(\circ, t)$*).
   - `OA[10.48550/arXiv.cs/0308029]` → `W1501430220` (`2003`, **`c=1`**, `2023:1`) == **`S2[ARXIV:cs/0308029]` `1/1, next=None`**: `2023` `10.3390/cancers15245812` (*Cancers*, unrelated).
   - `S2[CorpusId:7564581]` returned `HTTP 429`.
4. **`HexagonMath` & `Palomar CC0` (`200 OK`):** `ALCQ` → `0`/`0`; `ALCN composition` → `0`/`0` (plus `0308029`/`Grandi`/`ALCN`/`role composition` cleared `0` in same-day sibling `alcn-comp-inv` receipt).
5. **`GH search/issues` (`200 OK`):** `ALCQ` `62` generic hits (top 5 inspected, unrelated: `ProofSystem/Encyclopedia#49` *Calculi for Description Logics*, BLE/ROR PRs); `trureturing Grandi`, `1337isnot1337 ALCQ`, `LuminaBench ALCQ`, `Toolbloxindex ALCQ`, `aliromman/math ALCQ` → **`0/5`**.
6. **`ZN` / `DC` / `HAL` / `FS`:** carried from same-day (`2026-12-22T20:16Z`) sibling receipt `alcn-comp-inv/notes/novelty-gate2-watch-1.md` (`ZN 3/3 0`, `HAL 2/2 0`, `FS 2/2 0`, `DC` `cs/0308029` self + unrelated).
7. **`search_web` (`3` queries):** `"ALCQ" "role composition" ("NEXPTIME" OR "PSPACE" OR "EXPTIME" OR "complete")`, `"Baader" "Sattler" "number restrictions on complex roles" ("NEXPTIME" OR "hardness" OR "EXPTIME" OR "PSPACE")`, `"ALCN" "composition" "number restrictions" ("NEXPTIME" OR "NExpTime" OR "binary coding" OR "unary coding")` — zero prior $\mathsf{NExpTime}$-completeness proof for $\mathcal{ALCQ}(\circ)$ (unary/binary) or $\mathcal{ALCN}(\circ)$ (binary) found.

## Residuals / Disclosures
- `OpenAlex filter=cites:` `HTTP 429` (`~2026-12-23T04:40Z`), though `S2` closed **`5 == 5`** and **`1 == 1`** with `OA` counts.
- `S2[CorpusId:7564581]` `429`; full texts not read for `CorpusId:7564581` (*A Tableau Algorithm for $\mathcal{ALCN}(\circ, t)$*, 2003), `Brenas 2016` PhD thesis, `CorpusId:61276142`, paywalled *LPAR 2002* VoR, and `DBLP` (Anubis PoW).
- `GH[ALCQ]` tail hits `6–62` not individually opened.
